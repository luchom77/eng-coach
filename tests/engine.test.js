'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const E = require('../engine.js');

const bankSrc = fs.readFileSync(path.join(__dirname, '..', 'data', 'bank.js'), 'utf8');
const BANK = JSON.parse(bankSrc.slice(bankSrc.indexOf('['), bankSrc.lastIndexOf(']') + 1));
const START = '2026-11-22'; // a Sunday

function seeded(seed) { // small deterministic RNG so tests are repeatable
  let s = seed >>> 0;
  return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
}
function addDays(iso, n) { const d = new Date(iso + 'T00:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); }

// ---- the shipped bank ------------------------------------------------------------
test('shipped bank is valid and covers month 1 for both topics', () => {
  const { valid, errors } = E.validateBank(BANK);
  assert.deepEqual(errors, []);
  assert.equal(valid.length, BANK.length);
  const s = E.bankSummary(BANK);
  assert.ok(s['1|Mechanical'] >= 16 && s['1|Electrical'] >= 16);
});

// ---- curriculum (same expectations as the Telegram version's Python tests) --------
test('topic alternates weekly starting with Mechanical', () => {
  assert.equal(E.topicFor('2026-11-22', START), 'Mechanical');
  assert.equal(E.topicFor('2026-11-23', START), 'Electrical');
  assert.equal(E.topicFor('2026-11-29', START), 'Electrical');
  assert.equal(E.topicFor('2026-11-30', START), 'Mechanical');
  assert.equal(E.topicFor('2026-12-07', START), 'Electrical');
  assert.equal(E.topicFor('2026-11-20', START), 'Mechanical'); // Friday of the start week (Mon 16 - Sun 22 Nov)
  assert.equal(E.topicFor('2026-11-15', START), 'Electrical');  // week before the start: parity still consistent
});

test('level rises monthly and caps at the top', () => {
  assert.equal(E.levelFor(START, START), 1);
  assert.equal(E.levelFor('2026-12-21', START), 1);
  assert.equal(E.levelFor('2026-12-22', START), 2);
  assert.equal(E.levelFor('2027-03-22', START), 5);
  assert.equal(E.levelFor('2031-01-01', START), E.MAX_LEVEL);
  assert.equal(E.monthNumber('2026-12-22', START), 2);
});

// ---- choosing and answering -----------------------------------------------------
test('a day is assigned once and keeps its question', () => {
  const st = E.newState(START); st.perDay = 1;
  const a = E.assignToday(st, BANK, START, seeded(1));
  const b = E.assignToday(st, BANK, START, seeded(99));
  assert.equal(a.created, true);
  assert.equal(b.created, false);
  assert.equal(a.day.qid, b.day.qid);
  assert.equal(a.day.topic, 'Mechanical');
  assert.equal(a.day.level, 1);
});

test('shuffled options keep the right answer attached to the right text', () => {
  for (let seed = 1; seed <= 60; seed++) {
    const st = E.newState(START); st.perDay = 1;
    const { day } = E.assignToday(st, BANK, START, seeded(seed));
    const src = BANK.find(q => q.id === day.qid);
    const truth = src.options[src.correct_index];
    assert.equal(day.options[E.LETTERS.indexOf(day.correct)], truth);
    assert.deepEqual([...day.options].sort(), [...src.options].sort());
  }
});

test('a month of daily questions never repeats and alternates topic by week', () => {
  const st = E.newState(START); st.perDay = 1;
  const rng = seeded(7);
  const seen = new Set();
  for (let i = 0; i < 30; i++) {
    const date = addDays(START, i);
    const { day, notice } = E.assignToday(st, BANK, date, rng);
    assert.ok(day, 'question for ' + date);
    assert.equal(day.topic, E.topicFor(date, START));
    assert.equal(notice, null, 'no fallback notice on ' + date);
    assert.ok(!seen.has(day.qid), 'repeat on ' + date);
    seen.add(day.qid);
  }
  assert.equal(seen.size, 30);
});

test('when the bank lacks the wanted level it falls back, with a notice', () => {
  const st = E.newState(START); st.perDay = 1;
  const { day, notice } = E.assignToday(st, BANK, '2027-01-23', seeded(3)); // month 3 wants level 3
  assert.equal(day.level, 2);
  assert.equal(day.wantedLevel, 3);
  assert.match(notice, /level 3/);
});

test('uses a higher-level question as soon as one is imported', () => {
  const extra = ['Mechanical', 'Electrical'].map((topic, i) => ({ id: 'X-' + i, level: 3, topic, subtopic: 'Test subtopic', question: 'Q?',
    options: ['a', 'b', 'c', 'd'], correct_index: 0, explanation: 'because' }));
  const bank = E.mergeBanks(BANK, extra);
  const st = E.newState(START); st.perDay = 1;
  const { day, notice } = E.assignToday(st, bank, '2027-01-23', seeded(3)); // month 3 wants level 3
  assert.ok(day.qid.startsWith('X-'));
  assert.equal(day.level, 3);
  assert.equal(notice, null);
});

test('repeats the least recently seen question once everything has been used', () => {
  const st = E.newState(START); st.perDay = 1;
  const rng = seeded(11);
  const L1 = BANK.filter(q => q.level === 1);
  const mech = L1.filter(q => q.topic === 'Mechanical').length;
  let date = START, usedMech = 0, last;
  // walk day by day until every level-1 Mechanical question has been shown once
  for (let i = 0; i < 400 && usedMech < mech; i++) {
    date = addDays(START, i);
    if (E.topicFor(date, START) !== 'Mechanical') continue;
    last = E.assignToday(st, L1, date, rng); usedMech += 1;
  }
  assert.equal(usedMech, mech);
  let next = addDays(date, 1);
  while (E.topicFor(next, START) !== 'Mechanical') next = addDays(next, 1);
  const again = E.assignToday(st, L1, next, rng);
  assert.match(again.notice, /repeat/);
  const first = Object.values(st.days).filter(d => d.topic === 'Mechanical').sort((a, b) => (a.date < b.date ? -1 : 1))[0];
  assert.equal(again.day.qid, first.qid); // the one seen longest ago
});

test('empty bank gives a helpful message instead of crashing', () => {
  const st = E.newState(START); st.perDay = 1;
  const r = E.assignToday(st, [], START, seeded(1));
  assert.equal(r.day, null);
  assert.match(r.notice, /Import/);
});

test('answers are graded once and cannot be changed', () => {
  const st = E.newState(START); st.perDay = 1;
  const { day } = E.assignToday(st, BANK, START, seeded(5));
  const wrong = E.LETTERS.find(l => l !== day.correct);
  const r1 = E.answerDay(st, START, wrong, '2026-11-22T09:00:00Z');
  assert.equal(r1.ok, true); assert.equal(r1.isCorrect, false);
  const r2 = E.answerDay(st, START, day.correct);
  assert.equal(r2.ok, false); assert.equal(r2.reason, 'already-answered');
  assert.equal(st.days[START].answer, wrong);
  assert.equal(E.answerDay(st, '2030-01-01', 'A').reason, 'no-question');
  assert.equal(E.answerDay(E.newState(START), START, 'Z').reason, 'no-question');
});

// ---- report ----------------------------------------------------------------------
function playedState() {
  const st = E.newState(START); st.perDay = 1;
  const rng = seeded(21);
  const plan = { 0: true, 1: false, 2: false, 3: true, 4: null }; // days 0-4 of the program
  for (let i = 0; i < 5; i++) {
    const date = addDays(START, i);
    const { day } = E.assignToday(st, BANK, date, rng);
    const want = plan[i];
    if (want === null) continue; // skipped
    const letter = want ? day.correct : E.LETTERS.find(l => l !== day.correct);
    E.answerDay(st, date, letter, date + 'T09:00:00Z');
  }
  return st;
}

test('monthly stats count right, wrong, skipped and days never opened', () => {
  const st = playedState();
  const s = E.monthStats(st, 2026, 11, '2026-11-30'); // days 5.. of the month (Nov 27-29) never opened
  assert.equal(s.total, 5);
  assert.equal(s.answered.length, 4);
  assert.equal(s.right, 2);
  assert.equal(s.wrong.length, 2);
  assert.equal(s.skipped.length, 1);
  assert.equal(s.missedDays, 3); // 27, 28, 29 Nov
  assert.equal(s.byTopic.Mechanical.total + s.byTopic.Electrical.total, 4);
  assert.equal(E.monthStats(st, 2026, 10, '2026-11-30').total, 0);
  assert.equal(E.monthStats(st, 2026, 10, '2026-11-30').missedDays, 0); // before the program started
});

test('report text lists wrong answers with the correct answer and explanation', () => {
  const st = playedState();
  const text = E.reportText(st, 2026, 11, '2026-11-30');
  assert.match(text, /Monthly report - November 2026/);
  assert.match(text, /Questions: 5 \| Answered: 4 \| Correct: 2 \(50%\) \| Wrong: 2 \| Unanswered: 1 \| Days not opened: 3/);
  assert.match(text, /QUESTIONS YOU GOT WRONG \(2\)/);
  assert.match(text, /UNANSWERED \(1\)/);
  const wrong = E.monthStats(st, 2026, 11, '2026-11-30').wrong[0];
  assert.ok(text.includes('Your answer: ' + wrong.answer + ') '));
  assert.ok(text.includes('Correct answer: ' + wrong.correct + ') ' + wrong.options['ABCD'.indexOf(wrong.correct)]));
  assert.ok(text.includes('Why: ' + wrong.explanation));
  assert.match(E.reportText(st, 2026, 10, '2026-11-30'), /No questions this month/);
});

test('wrong answers are grouped by level, lowest level first, oldest first inside a level', () => {
  const mk = (date, slot, level, topic) => ({
    date, slot, topic, subtopic: 'Sub ' + level, level, question: 'Q ' + date + ' ' + level,
    options: ['a', 'b', 'c', 'd'], correct: 'A', answer: 'B', isCorrect: false, explanation: 'Because ' + level
  });
  const st = E.newState('2026-11-22');
  st.days['2026-11-22'] = mk('2026-11-22', 1, 2, 'Mechanical');
  st.days['2026-11-23'] = mk('2026-11-23', 1, 1, 'Electrical');
  st.days['2026-11-24'] = mk('2026-11-24', 1, 2, 'Electrical');
  st.days['2026-11-24#2'] = mk('2026-11-24', 2, 1, 'Mechanical');
  const groups = E.groupByLevel(E.monthStats(st, 2026, 11, '2026-11-30').wrong);
  assert.deepEqual(groups.map(g => g.level), [1, 2]);
  assert.deepEqual(groups[0].items.map(d => d.date + '#' + d.slot), ['2026-11-23#1', '2026-11-24#2']);
  assert.deepEqual(groups[1].items.map(d => d.date + '#' + d.slot), ['2026-11-22#1', '2026-11-24#1']);
  const text = E.reportText(st, 2026, 11, '2026-11-30');
  const i1 = text.indexOf('--- LEVEL 1 (2 wrong) ---'), i2 = text.indexOf('--- LEVEL 2 (2 wrong) ---');
  assert.ok(i1 > 0 && i2 > i1);
  assert.ok(text.indexOf('Q 2026-11-24 2') > i2); // a level-2 question sits under the level-2 heading
  assert.ok(text.indexOf('Q 2026-11-23 1') > i1 && text.indexOf('Q 2026-11-23 1') < i2); // a level-1 question sits under level 1
  assert.match(text, /\n1\. \[2026-11-23 Q1 \| Electrical \| Sub 1\]/); // numbering runs 1..4 across the levels
  assert.match(text, /\n4\. \[2026-11-24 Q1 \| Electrical \| Sub 2\]/);
  assert.deepEqual(E.groupByLevel([]), []);
});

test('report stays correct even if the bank is later replaced', () => {
  const st = playedState();
  const before = E.reportText(st, 2026, 11, '2026-11-30');
  E.assignToday(st, [], '2026-12-01', seeded(1)); // bank changes/empties: old snapshots unaffected
  assert.equal(E.reportText(st, 2026, 11, '2026-11-30'), before);
});

test('availableMonths lists months with data, newest first', () => {
  const st = playedState();
  st.days['2026-12-02'] = Object.assign({}, st.days[START], { date: '2026-12-02' });
  assert.deepEqual(E.availableMonths(st), [{ year: 2026, month: 12 }, { year: 2026, month: 11 }]);
});

// ---- bank import validation ------------------------------------------------------
test('validateBank rejects malformed questions and keeps good ones', () => {
  const good = Object.assign({}, BANK[0], { id: 'NEW-1' });
  const dupOptions = Object.assign({}, BANK[0], { id: 'NEW-2', options: ['a', 'a', 'b', 'c'] });
  const badLevel = Object.assign({}, BANK[0], { id: 'NEW-3', level: 9 });
  const badIdx = Object.assign({}, BANK[0], { id: 'NEW-4', correct_index: 4 });
  const dupId = Object.assign({}, BANK[0], { id: 'NEW-1' });
  const r = E.validateBank([good, dupOptions, badLevel, badIdx, dupId, 'junk', null]);
  assert.equal(r.valid.length, 1);
  assert.equal(r.errors.length, 6);
  assert.equal(E.validateBank({}).valid.length, 0);
});

test('mergeBanks: imported questions add to and override by id', () => {
  const override = Object.assign({}, BANK[0], { question: 'changed' });
  const merged = E.mergeBanks(BANK, [override, Object.assign({}, BANK[1], { id: 'brand-new' })]);
  assert.equal(merged.length, BANK.length + 1);
  assert.equal(merged.find(q => q.id === BANK[0].id).question, 'changed');
});

// ---- reminder file ---------------------------------------------------------------
test('calendar reminder is a daily repeating event with an alarm at the chosen time', () => {
  const ics = E.makeIcs('07:45', '2026-11-23', '2026-11-22T10:41:00.000Z');
  assert.ok(ics.includes('\r\n') && !/[^\r]\n/.test(ics), 'CRLF line endings');
  for (const line of ['BEGIN:VCALENDAR', 'RRULE:FREQ=DAILY', 'DTSTART:20261123T074500', 'DTSTAMP:20261122T104100Z',
    'BEGIN:VALARM', 'TRIGGER:PT0M', 'END:VCALENDAR']) assert.ok(ics.includes(line), line);
  assert.ok(E.isState(E.newState(START)) && !E.isState({}) && !E.isState(null));
});

// ---- several questions per day ----
test('perDayOf defaults to 3 and clamps to 1-5', () => {
  assert.equal(E.perDayOf({}), 3);
  assert.equal(E.perDayOf({ perDay: null }), 3);
  assert.equal(E.perDayOf({ perDay: 'x' }), 3);
  assert.equal(E.perDayOf({ perDay: 0 }), 1);
  assert.equal(E.perDayOf({ perDay: 99 }), 5);
  assert.equal(E.perDayOf({ perDay: 2.4 }), 2);
  assert.equal(E.newState(START).perDay, 3);
});

test('three per day: distinct questions, same topic and level, stable on repeat calls', () => {
  const st = E.newState(START);
  const r = E.assignToday(st, BANK, START, () => 0.3);
  assert.equal(r.days.length, 3);
  assert.equal(new Set(r.days.map((d) => d.qid)).size, 3);
  assert.equal(new Set(r.days.map((d) => d.topic)).size, 1);
  assert.deepEqual(r.days.map((d) => d.slot), [1, 2, 3]);
  assert.ok(Object.keys(st.days).includes(START + '#2'));
  const again = E.assignToday(st, BANK, START, () => 0.9);
  assert.equal(again.created, false);
  assert.deepEqual(again.days.map((d) => d.qid), r.days.map((d) => d.qid));
});

test('three per day over a month never repeats while the bank lasts', () => {
  const st = E.newState(START);
  const seen = new Set();
  for (let i = 0; i < 30; i++) {
    const date = E.localISO(new Date(Date.parse(START + 'T12:00:00') + i * 86400000));
    E.assignToday(st, BANK, date, Math.random).days.forEach((d) => {
      if (d.level === 1) { assert.ok(!seen.has(d.qid), 'repeat ' + d.qid); seen.add(d.qid); }
    });
  }
});

test('raising per-day adds questions without touching existing ones; lowering keeps them', () => {
  const st = E.newState(START); st.perDay = 1;
  const first = E.assignToday(st, BANK, START).days[0].qid;
  st.perDay = 3;
  const r = E.assignToday(st, BANK, START);
  assert.equal(r.days.length, 3);
  assert.equal(r.days[0].qid, first);
  st.perDay = 1;
  assert.equal(E.assignToday(st, BANK, START).days.length, 3);
});

test('legacy state without slot or perDay still reads as one question', () => {
  const st = E.newState(START); st.perDay = 1;
  E.assignToday(st, BANK, START);
  delete st.days[START].slot; delete st.perDay;
  const ds = E.dayQuestions(st, START);
  assert.equal(ds.length, 1);
  assert.equal(ds[0].slot, 1);
});

test('dayScore and report labels use slots', () => {
  const st = E.newState(START);
  const r = E.assignToday(st, BANK, START);
  const wrong = r.days[1].correct === 'A' ? 'B' : 'A';
  E.answerDay(st, START + '#2', wrong, START + 'T09:00:00');
  assert.deepEqual(E.dayScore(st, START), { total: 3, answered: 1, right: 0 });
  assert.match(E.reportText(st, 2026, 11, START), new RegExp(START + ' Q2'));
});

test('month 2 uses the bundled level-2 questions, with no fallback notice', () => {
  const st = E.newState(START);
  for (const date of ['2026-12-22', '2026-12-23', '2026-12-24']) {
    const r = E.assignToday(st, BANK, date, seeded(7));
    r.days.forEach((d) => { assert.equal(d.level, 2); assert.equal(d.notice, null); });
  }
});

test('a full month of level 2 at 3 a day never repeats a question', () => {
  const st = E.newState('2026-12-01');
  const seen = new Set();
  for (let i = 0; i < 31; i++) {
    const date = addDays('2027-01-01', i);
    E.assignToday(st, BANK, date, Math.random).days.forEach((d) => {
      assert.equal(d.level, 2);
      assert.ok(!seen.has(d.qid), 'repeat ' + d.qid);
      seen.add(d.qid);
    });
  }
  assert.equal(seen.size, 93);
});

test('levelCapOf: unset means no cap, otherwise clamped to 1-5', () => {
  assert.equal(E.levelCapOf({}), 5);
  assert.equal(E.levelCapOf({ maxLevel: null }), 5);
  assert.equal(E.levelCapOf({ maxLevel: 'x' }), 5);
  assert.equal(E.levelCapOf({ maxLevel: 2 }), 2);
  assert.equal(E.levelCapOf({ maxLevel: 0 }), 1);
  assert.equal(E.levelCapOf({ maxLevel: 9 }), 5);
});

test('with the level held at 2, January to March (90 days at 3 a day) use 270 different level-2 questions', () => {
  const st = E.newState('2026-12-01'); st.maxLevel = 2;
  const seen = new Set();
  for (let i = 0; i < 90; i++) {
    const date = addDays('2027-01-01', i);
    E.assignToday(st, BANK, date, Math.random).days.forEach((d) => {
      assert.equal(d.level, 2);
      assert.equal(d.notice, null);
      assert.ok(!seen.has(d.qid), 'repeat ' + d.qid + ' on ' + date);
      seen.add(d.qid);
    });
  }
  assert.equal(seen.size, 270);
});

test('without the cap, February wants level 3 and falls back to level 2 with a notice', () => {
  const st = E.newState('2026-12-01');
  const r = E.assignToday(st, BANK, '2027-02-10', seeded(2));
  assert.equal(r.day.level, 2);
  assert.equal(r.day.wantedLevel, 3);
  assert.match(r.notice, /level 3/);
});
