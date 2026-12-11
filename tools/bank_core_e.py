"""Level 2 (Core principles), Electrical: 60 questions in 12 subtopics."""
import bank_src as b

b.BATCH = "core-principles"
q, E = b.q, b.E

# ---------------------------------------------------------------- Kirchhoff
S = "Kirchhoff's laws"
q(2, E, S, "At a circuit node, currents of 5 A and 3 A flow in. One current of 2 A flows out through one wire, and an unknown current I flows out through another. What is I?",
  ["6 A", "10 A", "4 A", "0 A"], 0,
  "Kirchhoff's current law: current in equals current out. 5 + 3 = 2 + I, so I = 6 A. "
  "10 A forgets the 2 A that already leaves the node.",
  check=("5+3-2", 0.005))
q(2, E, S, "A 24 V source drives a series loop. One resistor drops 10 V. What voltage is dropped across the rest of the loop?",
  ["14 V", "34 V", "240 V", "10 V"], 0,
  "Kirchhoff's voltage law: the voltage drops around a loop add up to the source voltage. 24 − 10 = 14 V remains for the other elements.",
  check=("24-10", 0.005))
q(2, E, S, "A 12 V source is connected to a 4 Ω and a 2 Ω resistor in series. What current flows?",
  ["2 A", "3 A", "6 A", "0.5 A"], 0,
  "In series the resistances add: 4 + 2 = 6 Ω, so I = V / R = 12 / 6 = 2 A. "
  "3 A and 6 A are what you would get with only one of the resistors in the circuit.",
  check=("12/(4+2)", 0.005))
q(2, E, S, "A 12 V source is connected across a 6 Ω resistor and a 3 Ω resistor in parallel. What total current does the source supply?",
  ["6 A", "1.33 A", "3 A", "18 A"], 0,
  "Each branch sees the full 12 V: 12/6 = 2 A and 12/3 = 4 A. Branch currents add: 2 + 4 = 6 A. "
  "1.33 A is what you would get if you wrongly treated the resistors as being in series.",
  check=("12/6+12/3", 0.005))
q(2, E, S, "What physical principle does Kirchhoff's current law express?",
  ["Conservation of electric charge", "Conservation of energy around a loop", "Ohm's law for a resistor",
   "The inverse square law of electric force"], 0,
  "Charge cannot pile up at a node, so the current flowing in must equal the current flowing out. The voltage law around a loop "
  "is the one that expresses conservation of energy.")

# ---------------------------------------------------------------- dividers
S = "Resistor networks and dividers"
q(2, E, S, "A 12 V source is connected across a 3 kΩ and a 1 kΩ resistor in series. What is the voltage across the 1 kΩ resistor?",
  ["3 V", "9 V", "4 V", "1 V"], 0,
  "Voltage divider: V = 12 × 1 / (3 + 1) = 3 V. The larger resistor takes the larger share (9 V).",
  check=("12*1/(3+1)", 0.005))
q(2, E, S, "What is the equivalent resistance of 6 Ω and 3 Ω connected in parallel?",
  ["2 Ω", "9 Ω", "4.5 Ω", "18 Ω"], 0,
  "For two resistors in parallel, R = R1 R2 / (R1 + R2) = 18 / 9 = 2 Ω. The result is always smaller than the smallest resistor.",
  check=("6*3/(6+3)", 0.005))
q(2, E, S, "A total current of 12 A splits between a 2 Ω and a 4 Ω resistor in parallel. How much current flows through the 2 Ω resistor?",
  ["8 A", "4 A", "6 A", "2 A"], 0,
  "Current divider: the smaller resistance takes the larger share. I = 12 × 4 / (2 + 4) = 8 A, and the other branch carries 4 A.",
  check=("12*4/(2+4)", 0.005))
q(2, E, S, "A 10 Ω resistor is in series with two 20 Ω resistors that are connected in parallel with each other. What is the total resistance?",
  ["20 Ω", "50 Ω", "40 Ω", "30 Ω"], 0,
  "The parallel pair is 20 × 20 / 40 = 10 Ω. In series with the 10 Ω resistor, the total is 10 + 10 = 20 Ω.",
  check=("10+20*20/(20+20)", 0.005))
q(2, E, S, "A voltage divider made of two 1 kΩ resistors is supplied with 12 V (unloaded, it gives 6 V). A 1 kΩ load is connected across the lower resistor. What is the output voltage now?",
  ["4 V", "6 V", "3 V", "2 V"], 0,
  "The load in parallel with the lower resistor gives 1 kΩ ∥ 1 kΩ = 500 Ω. The divider is then 12 × 500 / (1000 + 500) = 4 V. "
  "Connecting a load always pulls the output of a divider down.",
  check=("12*500/(1000+500)", 0.005))

# ---------------------------------------------------------------- power and energy
S = "Electrical power and energy"
q(2, E, S, "A 100 Ω resistor is connected across 12 V. How much power does it dissipate?",
  ["1.44 W", "0.12 W", "1200 W", "8.33 W"], 0,
  "P = V² / R = 144 / 100 = 1.44 W. 0.12 is the current in amperes, not a power.",
  check=("12**2/100", 0.005))
q(2, E, S, "A cable has a resistance of 0.05 Ω and carries 10 A. How much power is lost as heat in the cable?",
  ["5 W", "0.5 W", "500 W", "50 W"], 0,
  "P = I² R = 100 × 0.05 = 5 W. The loss grows with the square of the current, which is why power lines use high voltage and low current.",
  check=("10**2*0.05", 0.005))
q(2, E, S, "A 12 V battery is rated 7 Ah. About how much energy can it store?",
  ["84 Wh", "0.58 Wh", "19 Wh", "5 Wh"], 0,
  "Energy = voltage × charge capacity = 12 V × 7 Ah = 84 Wh. 0.58 comes from dividing the two figures.",
  check=("12*7", 0.005))
q(2, E, S, "A 2 kW heater runs for 5 hours. Electricity costs 0.30 per kWh. What does it cost?",
  ["3.00", "10.00", "0.30", "1.50"], 0,
  "Energy = 2 kW × 5 h = 10 kWh. Cost = 10 × 0.30 = 3.00. The figure 10.00 is the energy in kWh, not the cost.",
  check=("2*5*0.30", 0.005))
q(2, E, S, "A source has an internal resistance of 4 Ω. What load resistance extracts the maximum power from it?",
  ["4 Ω", "0 Ω", "2 Ω", "Very large (open circuit)"], 0,
  "The maximum power transfer theorem says the load should match the source resistance. At 0 Ω the current is high but nothing is dissipated in the load, "
  "and with a huge load the current is nearly zero, so the power is small in both extremes.")

# ---------------------------------------------------------------- capacitors
S = "Capacitors and RC circuits"
q(2, E, S, "How much charge does a 100 µF capacitor hold at 12 V?",
  ["1.2 mC", "8.3 mC", "1200 mC", "0.12 mC"], 0,
  "Q = C V = 100 × 10⁻⁶ × 12 = 1.2 × 10⁻³ C = 1.2 mC.",
  check=("100e-6*12*1000", 0.005))
q(2, E, S, "How much energy is stored in a 100 µF capacitor charged to 12 V?",
  ["7.2 mJ", "14.4 mJ", "1.2 mJ", "0.72 mJ"], 0,
  "E = ½ C V² = 0.5 × 100 × 10⁻⁶ × 144 = 7.2 × 10⁻³ J = 7.2 mJ. Leaving out the ½ gives 14.4 mJ.",
  check=("0.5*100e-6*12**2*1000", 0.005))
q(2, E, S, "Two 10 µF capacitors are connected in series. What is the equivalent capacitance?",
  ["5 µF", "20 µF", "10 µF", "2.5 µF"], 0,
  "Capacitors in series combine like resistors in parallel: C = C1 C2 / (C1 + C2) = 100 / 20 = 5 µF. Capacitors in parallel would simply add (20 µF).",
  check=("10*10/(10+10)", 0.005))
q(2, E, S, "A 10 kΩ resistor charges a 100 µF capacitor. What is the RC time constant?",
  ["1 s", "1000 s", "10 s", "0.1 s"], 0,
  "τ = R C = 10 000 × 100 × 10⁻⁶ = 1 s. This is the time for the capacitor to reach about 63 % of the supply voltage.",
  check=("10e3*100e-6", 0.005))
q(2, E, S, "A capacitor charges from 0 V through a resistor from a 12 V supply. About what voltage has it reached after one time constant?",
  ["7.6 V", "12 V", "4.4 V", "6 V"], 0,
  "The charging curve is V = Vs (1 − e^(−t/τ)). At t = τ that is 12 × 0.632 ≈ 7.6 V. "
  "4.4 V is the voltage left (12 × 0.368), which would be the value during discharge.",
  check=("12*(1-2.718281828**-1)", 0.005))

# ---------------------------------------------------------------- inductors
S = "Inductors and RL circuits"
q(2, E, S, "An inductor of 0.5 H carries 2 A. How much energy is stored in its magnetic field?",
  ["1 J", "2 J", "0.5 J", "4 J"], 0,
  "E = ½ L I² = 0.5 × 0.5 × 4 = 1 J.",
  check=("0.5*0.5*2**2", 0.005))
q(2, E, S, "A 0.5 H inductor is in series with a 10 Ω resistor. What is the time constant of this circuit?",
  ["50 ms", "20 ms", "500 ms", "5 ms"], 0,
  "For an RL circuit τ = L / R = 0.5 / 10 = 0.05 s = 50 ms. R / L would give 20, which is a rate, not a time.",
  check=("0.5/10*1000", 0.005))
q(2, E, S, "The current through a 2 H inductor rises steadily by 3 A in 0.5 s. What voltage appears across it?",
  ["12 V", "3 V", "0.75 V", "1.5 V"], 0,
  "V = L di/dt = 2 × (3 / 0.5) = 12 V. An inductor's voltage depends on how fast the current changes, not on the current itself.",
  check=("2*3/0.5", 0.005))
q(2, E, S, "A DC voltage is suddenly applied to an inductor in series with a resistor. What does the inductor behave like at the first instant and after a long time?",
  ["At first like an open circuit, later like a plain wire (short circuit)",
   "At first like a short circuit, later like an open circuit",
   "Like an open circuit at both times, whatever the duration", "Like a short circuit at both times, whatever the duration"], 0,
  "An inductor opposes any sudden change of current, so at the instant of switching no current flows (open circuit). "
  "Once the current is steady, di/dt is zero, so there is no voltage across it and it acts like a wire.")
q(2, E, S, "Why is a diode often connected across the coil of a relay?",
  ["To absorb the voltage spike produced when the coil current is switched off",
   "To increase the coil's inductance so the relay holds longer", "To convert the coil current into AC for the contacts", "To make the relay switch faster by raising the supply voltage"], 0,
  "Cutting the current in a coil makes its magnetic field collapse and induces a large voltage (V = L di/dt) that could damage the switch or the electronics. "
  "The diode gives that current a safe path to decay.")

# ---------------------------------------------------------------- AC basics
S = "AC fundamentals"
q(2, E, S, "A mains sine wave has a peak voltage of 325 V. What is its RMS voltage?",
  ["230 V", "325 V", "460 V", "207 V"], 0,
  "V_rms = V_peak / √2 = 325 / 1.414 ≈ 230 V. The RMS value is the DC voltage that would heat a resistor equally. "
  "207 V is the average of the rectified wave (peak × 0.637), which is a different quantity.",
  check=("325/2**0.5", 0.005))
q(2, E, S, "An AC waveform repeats every 20 ms. What is its frequency?",
  ["50 Hz", "20 Hz", "0.02 Hz", "200 Hz"], 0,
  "Frequency is the inverse of the period: f = 1 / T = 1 / 0.02 s = 50 Hz.",
  check=("1/0.02", 0.005))
q(2, E, S, "What is the angular frequency ω of a 50 Hz supply?",
  ["314 rad/s", "50 rad/s", "157 rad/s", "7.96 rad/s"], 0,
  "ω = 2π f = 2π × 50 ≈ 314 rad/s. 7.96 is f / 2π, the inverse operation.",
  check=("2*pi*50", 0.005))
q(2, E, S, "A 100 Ω resistive heater is connected to a 230 V RMS AC supply. What power does it dissipate?",
  ["529 W", "2.3 W", "1056 W", "23000 W"], 0,
  "With RMS values, the AC power in a resistor is P = V² / R = 230² / 100 = 529 W. "
  "1056 W results from wrongly using the peak voltage (325 V).",
  check=("230**2/100", 0.005))
q(2, E, S, "In a purely inductive AC circuit, what is the phase relationship between current and voltage?",
  ["The current lags the voltage by 90°", "The current leads the voltage by 90°", "They are in phase",
   "They are 180° out of phase"], 0,
  "An inductor opposes changes in current, so the current peaks a quarter cycle after the voltage: it lags by 90°. "
  "In a capacitor the opposite happens, and the current leads.")

# ---------------------------------------------------------------- impedance
S = "Reactance and impedance"
q(2, E, S, "What is the inductive reactance of a 0.1 H coil at 50 Hz?",
  ["31.4 Ω", "0.5 Ω", "5 Ω", "314 Ω"], 0,
  "X_L = 2π f L = 2π × 50 × 0.1 ≈ 31.4 Ω. Reactance rises with frequency, so the coil passes low frequencies more easily.",
  check=("2*pi*50*0.1", 0.005))
q(2, E, S, "What is the capacitive reactance of a 100 µF capacitor at 50 Hz?",
  ["31.8 Ω", "0.031 Ω", "3.18 Ω", "318 Ω"], 0,
  "X_C = 1 / (2π f C), which is 1 / (2π × 50 × 100 × 10⁻⁶) ≈ 31.8 Ω. Unlike an inductor, a capacitor's reactance falls as the frequency rises.",
  check=("1/(2*pi*50*100e-6)", 0.005))
q(2, E, S, "A series circuit has a resistance of 30 Ω and an inductive reactance of 40 Ω. What is the magnitude of its impedance?",
  ["50 Ω", "70 Ω", "10 Ω", "35 Ω"], 0,
  "Resistance and reactance are 90° apart, so they add as vectors: Z = √(30² + 40²) = 50 Ω. Simply adding them (70 Ω) is wrong.",
  check=("(30**2+40**2)**0.5", 0.005))
q(2, E, S, "The 50 Ω series RL circuit is connected to 230 V AC. What current flows?",
  ["4.6 A", "11.5 A", "0.22 A", "7.7 A"], 0,
  "Ohm's law with impedance: I = V / Z = 230 / 50 = 4.6 A. 7.7 A would come from dividing by only the 30 Ω resistance.",
  check=("230/50", 0.005))
q(2, E, S, "A circuit has an inductance of 10 mH and a capacitance of 10 µF. At what frequency does it resonate? (f = 1 / (2π√(LC)))",
  ["503 Hz", "80 Hz", "3162 Hz", "5033 Hz"], 0,
  "√(LC) = √(10⁻² × 10⁻⁵) = √(10⁻⁷) ≈ 3.16 × 10⁻⁴ s, so f = 1 / (2π × 3.16 × 10⁻⁴) ≈ 503 Hz. "
  "3162 is the angular frequency in rad/s, which is not in hertz.",
  check=("1/(2*pi*(10e-3*10e-6)**0.5)", 0.005))

# ---------------------------------------------------------------- power factor
S = "AC power and power factor"
q(2, E, S, "A single-phase load draws 10 A at 230 V with a power factor of 0.8. What is the real power?",
  ["1840 W", "2300 W", "2875 W", "1380 W"], 0,
  "Real power P = V I cos φ = 230 × 10 × 0.8 = 1840 W. The apparent power (2300 VA) is what the supply must deliver, but part of it is reactive.",
  check=("230*10*0.8", 0.005))
q(2, E, S, "A load draws 6 kW of real power and 10 kVA of apparent power. What is its power factor?",
  ["0.6", "1.67", "0.8", "0.4"], 0,
  "Power factor = real power / apparent power = 6 / 10 = 0.6. It can never exceed 1, so 1.67 is the inverted ratio.",
  check=("6/10", 0.005))
q(2, E, S, "For the same load (6 kW, 10 kVA), what is the reactive power?",
  ["8 kvar", "4 kvar", "16 kvar", "64 kvar"], 0,
  "The three powers form a right triangle: S² = P² + Q². Q = √(100 − 36) = 8 kvar. Subtracting directly (10 − 6 = 4) ignores the right angle.",
  check=("(10**2-6**2)**0.5", 0.005))
q(2, E, S, "Why is a low power factor undesirable for the supplier and the installation?",
  ["The same real power needs more current, causing more cable loss and larger equipment",
   "It makes the supply voltage rise well above its normal value", "It makes the real power drop to zero for every load", "It only affects the brightness and colour of lamps"], 0,
  "At a low power factor the current has a large reactive part that does no useful work but still flows through cables and transformers. "
  "The losses I²R and the required ratings go up for the same useful power.")
q(2, E, S, "A single-phase load takes 4600 W at 230 V with a power factor of 0.5. What current does it draw?",
  ["40 A", "10 A", "20 A", "80 A"], 0,
  "I = P / (V cos φ) = 4600 / (230 × 0.5) = 40 A. With a power factor of 1 the same power would need only 20 A.",
  check=("4600/(230*0.5)", 0.005))

# ---------------------------------------------------------------- transformers
S = "Transformers"
q(2, E, S, "A transformer has 1150 turns on the 230 V primary. How many secondary turns give 12 V?",
  ["60", "230", "6000", "12"], 0,
  "The voltage ratio equals the turns ratio: Ns = Np × Vs / Vp = 1150 × 12 / 230 = 60 turns.",
  check=("1150*12/230", 0.005))
q(2, E, S, "An ideal transformer feeds a 60 W load from its 12 V secondary. The primary is on 230 V. What primary current flows?",
  ["0.26 A", "5 A", "0.052 A", "13.8 A"], 0,
  "In an ideal transformer, input power equals output power: 60 W. So I = 60 / 230 ≈ 0.26 A. "
  "5 A is the secondary current, which is much larger because the voltage is lower.",
  check=("60/230", 0.005))
q(2, E, S, "A transformer has 100 primary turns and 500 secondary turns. The primary is connected to 24 V AC. What is the secondary voltage?",
  ["120 V", "4.8 V", "24 V", "12 V"], 0,
  "Vs = Vp × Ns / Np = 24 × 500 / 100 = 120 V. This is a step-up transformer, so the secondary current will be correspondingly lower.",
  check=("24*500/100", 0.005))
q(2, E, S, "What happens if a mains transformer's primary is connected to a steady DC supply of its rated voltage?",
  ["There is no lasting voltage on the secondary, and the primary can overheat and burn out",
   "The secondary gives exactly the same voltage as it does with AC", "The secondary gives a smoother and cleaner DC output voltage",
   "Nothing happens, because DC and AC heat the winding the same way"], 0,
  "A transformer works only because the flux changes. With DC the flux is steady, so no voltage is induced in the secondary, "
  "and the primary winding has only its small resistance to limit the current, so it overheats.")
q(2, E, S, "A transformer takes 1000 W from the supply and delivers 950 W to its load. What is its efficiency?",
  ["95 %", "105 %", "50 %", "5 %"], 0,
  "Efficiency = output / input = 950 / 1000 = 95 %. The other 50 W is lost as heat in the windings and the core.",
  check=("950/1000*100", 0.005))

# ---------------------------------------------------------------- three-phase
S = "Three-phase systems"
q(2, E, S, "In a star-connected system the voltage across each phase is 230 V. What is the line-to-line voltage?",
  ["398 V", "230 V", "690 V", "133 V"], 0,
  "In a star connection V_line = √3 × V_phase = 1.732 × 230 ≈ 398 V (the familiar 400 V supply). "
  "690 V would be 3 × 230, which uses the wrong factor.",
  check=("230*3**0.5", 0.005))
q(2, E, S, "A balanced three-phase load takes 10 A line current at 400 V line voltage with a power factor of 0.9. What is its total real power?",
  ["6.24 kW", "3.60 kW", "10.8 kW", "4.0 kW"], 0,
  "P = √3 × V_line × I_line × cos φ = 1.732 × 400 × 10 × 0.9 ≈ 6235 W = 6.24 kW. "
  "10.8 kW uses 3 instead of √3.",
  check=("3**0.5*400*10*0.9/1000", 0.005))
q(2, E, S, "What is the current in the neutral wire of a perfectly balanced three-phase star system?",
  ["Zero", "Three times the phase current", "Equal to one phase current", "Equal to the line voltage divided by 3"], 0,
  "The three phase currents are equal in size and 120° apart, so their vector sum is zero. The neutral only carries the imbalance between phases.")
q(2, E, S, "How can you reverse the direction of rotation of a three-phase induction motor?",
  ["Swap any two of the three supply connections", "Swap the neutral and the earth connections", "Reduce the supply voltage to half its rated value",
   "Connect it to a single phase of the supply only"], 0,
  "Swapping two phases reverses the phase sequence, so the rotating magnetic field turns the other way and the rotor follows.")
q(2, E, S, "In a delta-connected load, each phase carries 10 A. What is the line current?",
  ["17.3 A", "10 A", "30 A", "5.8 A"], 0,
  "In a delta connection I_line = √3 × I_phase = 1.732 × 10 ≈ 17.3 A. In a star connection, by contrast, the line and phase currents are equal.",
  check=("10*3**0.5", 0.005))

# ---------------------------------------------------------------- semiconductors
S = "Semiconductors: diodes, transistors, op-amps"
q(2, E, S, "An LED needs 20 mA and drops about 2 V. It is run from a 12 V supply with a series resistor. What resistor value is needed?",
  ["500 Ω", "600 Ω", "50 Ω", "100 Ω"], 0,
  "The resistor must drop the remaining 12 − 2 = 10 V at 20 mA: R = 10 / 0.02 = 500 Ω. "
  "600 Ω comes from forgetting that the LED itself drops 2 V.",
  check=("(12-2)/0.02", 0.005))
q(2, E, S, "A half-wave rectifier is fed from a sine wave of 12 V RMS through a silicon diode (0.7 V drop). What peak voltage appears at the output?",
  ["16.3 V", "12 V", "11.3 V", "17.0 V"], 0,
  "The peak of the supply is 12 × √2 ≈ 17 V. The diode drops about 0.7 V, so the output peak is about 16.3 V.",
  check=("12*2**0.5-0.7", 0.005))
q(2, E, S, "A transistor with a current gain β of 100 has a base current of 0.1 mA. What is the collector current in the active region?",
  ["10 mA", "1 mA", "100 mA", "0.1 mA"], 0,
  "Ic = β × Ib = 100 × 0.1 mA = 10 mA. A small base current controls a current 100 times larger, which is why the transistor amplifies.",
  check=("100*0.1", 0.005))
q(2, E, S, "An ideal inverting op-amp has Rin = 10 kΩ and Rf = 100 kΩ. The input is +0.5 V. What is the output voltage?",
  ["-5 V", "5 V", "-0.05 V", "-50 V"], 0,
  "The gain of an inverting amplifier is −Rf / Rin = −10, so the output is −10 × 0.5 = −5 V. The minus sign matters: the output is inverted.",
  check=("-100/10*0.5", 0.005))
q(2, E, S, "Which type of diode has the lowest forward voltage drop, typically about 0.3 V?",
  ["Schottky diode", "Silicon rectifier diode", "Zener diode", "Red LED"], 0,
  "A Schottky diode uses a metal-semiconductor junction, giving a drop of about 0.2-0.4 V and fast switching. A normal silicon diode drops about 0.7 V.")

# ---------------------------------------------------------------- motors and generators
S = "Motors and generators"
q(2, E, S, "A DC motor on a 24 V supply has an armature resistance of 0.5 Ω and draws 10 A. What is its back EMF?",
  ["19 V", "24 V", "29 V", "5 V"], 0,
  "The supply voltage equals the back EMF plus the drop across the armature: 24 = E + 10 × 0.5, so E = 19 V. 5 V is only the resistive drop.",
  check=("24-10*0.5", 0.005))
q(2, E, S, "What is the synchronous speed of a 4-pole motor on a 50 Hz supply?",
  ["1500 rpm", "3000 rpm", "750 rpm", "1000 rpm"], 0,
  "N = 120 f / p = 120 × 50 / 4 = 1500 rpm. A 2-pole machine would run at 3000 rpm.",
  check=("120*50/4", 0.005))
q(2, E, S, "An induction motor on a 50 Hz supply has a synchronous speed of 1500 rpm and runs at 1440 rpm. What is its slip?",
  ["4 %", "60 %", "96 %", "0.4 %"], 0,
  "Slip = (Ns − N) / Ns = (1500 − 1440) / 1500 = 0.04, or 4 %. The rotor must run slightly slower than the field to have torque.",
  check=("(1500-1440)/1500*100", 0.005))
q(2, E, S, "A 0.4 m conductor moves at 10 m/s at right angles to a magnetic field of 0.5 T. What EMF is induced across its ends?",
  ["2 V", "20 V", "0.2 V", "5 V"], 0,
  "EMF = B l v = 0.5 × 0.4 × 10 = 2 V. This is the principle behind generators.",
  check=("0.5*0.4*10", 0.005))
q(2, E, S, "A motor takes 2 kW of electrical power and is 85 % efficient. What mechanical power does it deliver?",
  ["1.7 kW", "2.35 kW", "0.3 kW", "1.15 kW"], 0,
  "Output = efficiency × input = 0.85 × 2 kW = 1.7 kW. The remaining 0.3 kW is lost as heat. A motor cannot deliver more power than it takes in.",
  check=("2*0.85", 0.005))
