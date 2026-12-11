"""Level 2 (Core principles), Electrical, second set: 75 questions in 15 subtopics (batch core-principles-2)."""
import bank_src as b

b.BATCH = "core-principles-2"
q, E = b.q, b.E

# ---------------------------------------------------------------- Kirchhoff
S = "Kirchhoff's laws"
q(2, E, S, "At a node, 8 A flows in. Three wires carry current out: 3 A, 2 A and an unknown current I. What is I?",
  ["3 A", "13 A", "5 A", "9 A"], 0,
  "Current in equals current out: 8 = 3 + 2 + I, so I = 3 A. Adding all the numbers (13) mixes up the incoming and outgoing currents.",
  check=("8-3-2", 0.005))
q(2, E, S, "A 12 V source and a 5 V source are connected in series with opposing polarity, with a 7 Ω resistor in the loop. What current flows?",
  ["1 A", "2.4 A", "1.7 A", "0.71 A"], 0,
  "The net EMF is 12 − 5 = 7 V, so I = 7 / 7 = 1 A. Adding the sources gives 2.4 A, which is only right if they are connected aiding each other.",
  check=("(12-5)/7", 0.005))
q(2, E, S, "In which kind of circuit can the superposition principle be used to find the effect of several sources?",
  ["A linear circuit", "Only a circuit with diodes", "Only a circuit with no resistors", "Any circuit whatever its components"], 0,
  "Superposition requires a linear circuit: the response to several sources is the sum of the responses to each one alone. "
  "Diodes and transistors are nonlinear, so it does not apply directly to them.")
q(2, E, S, "A Wheatstone bridge has R1 = 100 Ω, R2 = 200 Ω and R3 = 150 Ω. The bridge is balanced when R1 / R2 = R3 / R4. What is R4?",
  ["300 Ω", "75 Ω", "100 Ω", "133 Ω"], 0,
  "From R1 / R2 = R3 / R4, R4 = R3 × R2 / R1 = 150 × 200 / 100 = 300 Ω. At balance, no current flows through the meter in the middle.",
  check=("150*200/100", 0.005))
q(2, E, S, "A 10 V source has an internal resistance of 2 Ω. It is connected to a 3 Ω load. What voltage appears across the load?",
  ["6 V", "10 V", "4 V", "3.3 V"], 0,
  "The source resistance and load form a divider: I = 10 / 5 = 2 A, so the load voltage is 2 × 3 = 6 V. The other 4 V is lost inside the source.",
  check=("10*3/(2+3)", 0.005))

# ---------------------------------------------------------------- dividers
S = "Resistor networks and dividers"
q(2, E, S, "A 10 kΩ potentiometer is connected across 5 V. The wiper is 30 % of the way up from the bottom. What is the unloaded output voltage?",
  ["1.5 V", "3.5 V", "0.3 V", "3 V"], 0,
  "The wiper divides the track in proportion to its position: 5 × 0.3 = 1.5 V. 3.5 V is the voltage across the remaining 70 % of the track.",
  check=("5*0.3", 0.005))
q(2, E, S, "Three resistors of 12 Ω, 6 Ω and 4 Ω are connected in parallel. What is the equivalent resistance?",
  ["2 Ω", "22 Ω", "4 Ω", "3 Ω"], 0,
  "1 / R = 1/12 + 1/6 + 1/4 = (1 + 2 + 3) / 12 = 0.5, so R = 2 Ω. It is smaller than the smallest resistor, which is a quick check for parallel results.",
  check=("1/(1/12+1/6+1/4)", 0.005))
q(2, E, S, "A 4 Ω and a 6 Ω resistor are in series across a 20 V source. How much power does the 6 Ω resistor dissipate?",
  ["24 W", "40 W", "60 W", "16 W"], 0,
  "The current is 20 / 10 = 2 A, so P = I² R = 4 × 6 = 24 W. 16 W is the power in the 4 Ω resistor.",
  check=("(20/10)**2*6", 0.005))
q(2, E, S, "A 24 V source is connected across an 8 Ω and a 12 Ω resistor in parallel. What total current does it supply?",
  ["5 A", "2 A", "1.2 A", "20 A"], 0,
  "The branch currents are 24 / 8 = 3 A and 24 / 12 = 2 A. They add: 5 A. 1.2 A is the current if the resistors were wrongly treated as in series (24 / 20).",
  check=("24/8+24/12", 0.005))
q(2, E, S, "A 10 V divider is made of two 10 kΩ resistors. A voltmeter of 10 kΩ input resistance is connected across the lower one. What does it read?",
  ["3.33 V", "5 V", "2.5 V", "6.67 V"], 0,
  "The meter in parallel with the lower resistor gives 5 kΩ. The divider is then 10 × 5 / (10 + 5) = 3.33 V instead of the 5 V it would show with an ideal meter. "
  "This is the loading effect of a meter.",
  check=("10*5/(10+5)", 0.005))

# ---------------------------------------------------------------- power
S = "Electrical power and energy"
q(2, E, S, "A 100 W lamp is connected to a 230 V supply. What current does it draw?",
  ["0.435 A", "2.3 A", "0.0043 A", "4.3 A"], 0,
  "I = P / V = 100 / 230 ≈ 0.435 A. The current is smaller than 1 A because the voltage is high.",
  check=("100/230", 0.005))
q(2, E, S, "What is the hot resistance of a 100 W, 230 V lamp?",
  ["529 Ω", "2.3 Ω", "23000 Ω", "132 Ω"], 0,
  "R = V² / P = 230² / 100 = 529 Ω. This is the resistance at working temperature. A cold filament has a much lower resistance.",
  check=("230**2/100", 0.005))
q(2, E, S, "A 1500 W kettle runs for 6 minutes a day for 30 days. Electricity costs 0.28 per kWh. What does this cost?",
  ["1.26", "12.6", "0.126", "4.5"], 0,
  "Energy = 1.5 kW × 0.1 h × 30 days = 4.5 kWh. Cost = 4.5 × 0.28 = 1.26. The 4.5 is the energy in kWh, not the cost.",
  check=("1.5*0.1*30*0.28", 0.005))
q(2, E, S, "A 20 A load is fed through a pair of cables whose total conductor length is 30 m. The cable has 0.012 Ω per metre. What voltage is lost in the cables?",
  ["7.2 V", "3.6 V", "0.36 V", "72 V"], 0,
  "The total resistance is 30 × 0.012 = 0.36 Ω. The drop is I R = 20 × 0.36 = 7.2 V. The current goes out and back, so both conductors count.",
  check=("20*30*0.012", 0.005))
q(2, E, S, "A power supply takes 120 W from the mains and delivers 96 W to its load. How much power is lost as heat inside it?",
  ["24 W", "96 W", "120 W", "216 W"], 0,
  "The loss is input minus output: 120 − 96 = 24 W, so the efficiency is 80 %. That heat is why power supplies need ventilation.",
  check=("120-96", 0.005))

# ---------------------------------------------------------------- capacitors
S = "Capacitors and RC circuits"
q(2, E, S, "A 47 µF and a 22 µF capacitor are connected in parallel. What is the total capacitance?",
  ["69 µF", "15 µF", "1034 µF", "25 µF"], 0,
  "Capacitors in parallel simply add: 47 + 22 = 69 µF, because the plate areas add. 15 µF is the series value.",
  check=("47+22", 0.005))
q(2, E, S, "An RC circuit has a time constant of 2 s. About how long does the capacitor take to charge to over 99 % of the supply voltage?",
  ["10 s", "2 s", "5 s", "63 s"], 0,
  "After five time constants the capacitor reaches 99.3 % of the final voltage: 5 × 2 = 10 s. After one time constant it is only at 63 %.",
  check=("5*2", 0.005))
q(2, E, S, "The voltage across a 10 µF capacitor ramps up at 5 V per millisecond. What current flows? (I = C dV/dt)",
  ["50 mA", "0.5 mA", "5 mA", "500 mA"], 0,
  "dV/dt = 5 V/ms = 5000 V/s, so I = 10 × 10⁻⁶ × 5000 = 0.05 A = 50 mA. Check the milli- and micro- prefixes carefully.",
  check=("10e-6*5000*1000", 0.005))
q(2, E, S, "A smoothing capacitor of 2200 µF supplies a 0.5 A load from a full-wave rectifier on 50 Hz mains (100 Hz ripple). Roughly what is the ripple voltage? (ΔV = I / (f C))",
  ["2.27 V", "1.14 V", "4.55 V", "0.23 V"], 0,
  "ΔV = 0.5 / (100 × 2200 × 10⁻⁶) = 0.5 / 0.22 ≈ 2.27 V. A half-wave rectifier ripples at 50 Hz instead, giving twice the ripple (4.55 V).",
  check=("0.5/(100*2200e-6)", 0.005))
q(2, E, S, "A capacitor charged to 12 V discharges through a resistor. What is its voltage after two time constants?",
  ["1.62 V", "10.4 V", "4.4 V", "8.0 V"], 0,
  "During discharge V = V0 e^(−t/τ) = 12 × e^(−2) = 12 × 0.135 ≈ 1.62 V. 10.4 V is the voltage a charging capacitor would reach after two time constants.",
  check=("12*2.718281828**-2", 0.005))

# ---------------------------------------------------------------- inductors
S = "Inductors and RL circuits"
q(2, E, S, "Two inductors of 6 mH and 3 mH are connected in parallel, with no coupling between them. What is the total inductance?",
  ["2 mH", "9 mH", "4.5 mH", "18 mH"], 0,
  "Inductors combine like resistors: in parallel L = L1 L2 / (L1 + L2) = 18 / 9 = 2 mH. In series they would add to 9 mH.",
  check=("6*3/(6+3)", 0.005))
q(2, E, S, "A 24 V source is suddenly connected across an ideal 0.2 H inductor. How fast does the current rise? (V = L di/dt)",
  ["120 A/s", "4.8 A/s", "12 A/s", "0.0083 A/s"], 0,
  "di/dt = V / L = 24 / 0.2 = 120 A/s. A real inductor also has resistance, which limits the final current.",
  check=("24/0.2", 0.005))
q(2, E, S, "A 0.2 H inductor in series with an 8 Ω resistor is connected to 24 V and the current reaches its steady value. How much energy is stored in the inductor?",
  ["0.9 J", "0.6 J", "1.8 J", "7.2 J"], 0,
  "In the steady state I = 24 / 8 = 3 A, so E = ½ L I² = 0.5 × 0.2 × 9 = 0.9 J.",
  check=("0.5*0.2*3**2", 0.005))
q(2, E, S, "How long does it take for the current in the 0.2 H, 8 Ω series circuit to reach 63 % of its final value?",
  ["25 ms", "40 ms", "250 ms", "2.5 ms"], 0,
  "The time constant is L / R = 0.2 / 8 = 0.025 s = 25 ms. 40 ms is the inverse, R / L = 40 per second, which is a rate and not a time.",
  check=("0.2/8*1000", 0.005))
q(2, E, S, "What cannot change instantly in an ideal inductor?",
  ["The current through it", "The voltage across it", "The resistance of the wire", "The frequency of the supply"], 0,
  "The energy stored is ½ L I², and energy cannot jump, so the current is continuous. The voltage can change instantly. "
  "For a capacitor it is the voltage that is continuous.")

# ---------------------------------------------------------------- AC basics
S = "AC fundamentals"
q(2, E, S, "A sine wave has an RMS value of 12 V. What is its peak-to-peak voltage?",
  ["33.9 V", "17.0 V", "24 V", "12 V"], 0,
  "The peak is 12 × √2 ≈ 17 V, and the peak-to-peak is twice that: 33.9 V. This is the figure an oscilloscope shows from the top to the bottom of the wave.",
  check=("2*12*2**0.5", 0.005))
q(2, E, S, "A sinusoidal current of 5 A peak flows in a 10 Ω resistor. What average power is dissipated?",
  ["125 W", "250 W", "500 W", "62.5 W"], 0,
  "The RMS current is 5 / √2 = 3.54 A, so P = I² R = 12.5 × 10 = 125 W. 250 W uses the peak current directly, which overstates the average.",
  check=("(5/2**0.5)**2*10", 0.005))
q(2, E, S, "A 60 Hz supply is used in many countries. What is the period of one cycle?",
  ["16.7 ms", "60 ms", "8.3 ms", "1.67 ms"], 0,
  "T = 1 / f = 1 / 60 ≈ 0.0167 s = 16.7 ms. Compare with 20 ms for 50 Hz.",
  check=("1/60*1000", 0.005))
q(2, E, S, "A 50 Hz current waveform is delayed by 2.5 ms relative to a voltage waveform. What is the phase difference?",
  ["45°", "90°", "25°", "180°"], 0,
  "One cycle is 20 ms and 360°, so 2.5 ms is 2.5 / 20 × 360 = 45°. The same time delay would be a larger angle at a higher frequency.",
  check=("2.5/20*360", 0.005))
q(2, E, S, "A resistor is heated by a 10 V DC source or by a 10 V RMS sine wave. How do the heating effects compare?",
  ["They are the same", "The DC source heats twice as much", "The AC source heats twice as much", "The AC source does not heat at all"], 0,
  "The RMS value is defined as the DC value that gives the same heating in a resistor. So 10 V RMS produces exactly the same power as 10 V DC.")

# ---------------------------------------------------------------- impedance
S = "Reactance and impedance"
q(2, E, S, "What is the reactance of a 5 mH inductor at 400 Hz?",
  ["12.6 Ω", "2.0 Ω", "0.08 Ω", "126 Ω"], 0,
  "X_L = 2π f L = 2π × 400 × 0.005 ≈ 12.6 Ω. Use henries (0.005 H), not millihenries, in the formula.",
  check=("2*pi*400*5e-3", 0.005))
q(2, E, S, "What is the reactance of a 1 µF capacitor at 1 kHz?",
  ["159 Ω", "6.28 Ω", "0.159 Ω", "1000 Ω"], 0,
  "X_C = 1 / (2π f C), which is 1 / (2π × 1000 × 10⁻⁶) ≈ 159 Ω. At a higher frequency it would be lower.",
  check=("1/(2*pi*1000*1e-6)", 0.005))
q(2, E, S, "A series RC circuit has R = 60 Ω and a capacitive reactance of 80 Ω. What is the magnitude of the impedance?",
  ["100 Ω", "140 Ω", "20 Ω", "70 Ω"], 0,
  "Resistance and reactance are at 90°, so Z = √(60² + 80²) = √10 000 = 100 Ω. Just adding them (140 Ω) is wrong.",
  check=("(60**2+80**2)**0.5", 0.005))
q(2, E, S, "A series circuit has R = 30 Ω and X_L = 40 Ω. What is the phase angle by which the current lags the voltage?",
  ["53.1°", "36.9°", "45°", "75°"], 0,
  "tan φ = X / R = 40 / 30 = 1.333, so φ = arctan 1.333 ≈ 53.1°. 36.9° results from inverting the ratio.")
q(2, E, S, "A series RLC circuit is at resonance. R = 5 Ω and it is connected to 230 V. What current flows?",
  ["46 A", "4.6 A", "230 A", "0 A"], 0,
  "At resonance X_L cancels X_C, so the impedance is only R and I = 230 / 5 = 46 A. The current can be very large, which is why resonance needs care.",
  check=("230/5", 0.005))

# ---------------------------------------------------------------- power factor
S = "AC power and power factor"
q(2, E, S, "A 2.2 kW single-phase motor works at 230 V with a power factor of 0.85. What line current does it draw?",
  ["11.3 A", "9.6 A", "8.1 A", "13.3 A"], 0,
  "I = P / (V cos φ) = 2200 / (230 × 0.85) ≈ 11.3 A. Ignoring the power factor gives 9.6 A, which underestimates the current the cable must carry.",
  check=("2200/(230*0.85)", 0.005))
q(2, E, S, "A 10 kW load has a lagging power factor of 0.8 (tan φ = 0.75). What reactive power does it draw?",
  ["7.5 kvar", "8 kvar", "12.5 kvar", "6 kvar"], 0,
  "Q = P tan φ = 10 × 0.75 = 7.5 kvar. Fitting capacitors that supply this much reactive power would bring the power factor to 1.",
  check=("10*0.75", 0.005))
q(2, E, S, "A single-phase load draws 15 A from a 230 V supply. What is its apparent power?",
  ["3450 VA", "2760 VA", "4313 VA", "15 VA"], 0,
  "Apparent power = V × I = 230 × 15 = 3450 VA. The real power in watts is this value times the power factor, so it is never larger.",
  check=("230*15", 0.005))
q(2, E, S, "A 12 Ω resistive-inductive load carries 5 A. How much real power does it consume?",
  ["300 W", "60 W", "1500 W", "75 W"], 0,
  "Only the resistance consumes real power: P = I² R = 25 × 12 = 300 W. The inductance stores and returns energy and uses none on average.",
  check=("5**2*12", 0.005))
q(2, E, S, "Why are some industrial customers charged for apparent power (kVA) or a poor power factor rather than just for kWh?",
  ["The cables and transformers must carry the full apparent current, even though part of it does no work",
   "Reactive power consumes extra fuel at the power station, which is billed separately", "Low power factor makes the supply voltage at the customer rise above normal",
   "Ordinary meters cannot measure watts, only volt-amperes"], 0,
  "The reactive current heats the lines and uses up capacity, so supplying it costs money even though it is not billed as energy. Power factor correction removes the charge.")

# ---------------------------------------------------------------- transformers
S = "Transformers"
q(2, E, S, "A 20:1 step-down transformer delivers 4 A from its secondary. Ignoring losses, what is the primary current?",
  ["0.2 A", "80 A", "4 A", "24 A"], 0,
  "Current is inversely proportional to the voltage ratio: 4 / 20 = 0.2 A. The high-voltage side carries the small current.",
  check=("4/20", 0.005))
q(2, E, S, "A transformer has copper losses of 400 W at full load. What are its copper losses at half load?",
  ["100 W", "200 W", "50 W", "800 W"], 0,
  "Copper loss is I² R, so it varies with the square of the load: 400 × 0.5² = 100 W. The core loss stays the same at any load.",
  check=("400*0.5**2", 0.005))
q(2, E, S, "At what load is a transformer's efficiency at its maximum?",
  ["When the copper loss equals the core (iron) loss", "At no load, when the current is zero", "When the copper loss is zero, whatever the load", "When the core loss is zero, whatever the load"], 0,
  "The core loss is fixed and the copper loss rises with the square of the current. The efficiency peaks where the two are equal.")
q(2, E, S, "A load of 8 Ω is connected to the secondary of a 10:1 step-down transformer. What resistance does the primary supply see? (Z_primary = a² Z_secondary)",
  ["800 Ω", "80 Ω", "8000 Ω", "0.08 Ω"], 0,
  "The impedance seen on the primary is multiplied by the square of the turns ratio: 8 × 10² = 800 Ω. This is how transformers are used for impedance matching.",
  check=("8*10**2", 0.005))
q(2, E, S, "What is the main purpose of an isolation transformer?",
  ["To separate the load electrically from the supply, with no direct connection between the windings",
   "To raise the supply voltage so that long cables lose less", "To correct the power factor of motors and other inductive loads", "To convert the AC supply into smooth DC for electronics"], 0,
  "The two windings are linked only magnetically, so a person touching the secondary side cannot complete a circuit back to the mains earth through the load. "
  "It is used for safety and for breaking earth loops.")

# ---------------------------------------------------------------- three-phase
S = "Three-phase systems"
q(2, E, S, "A star-connected system has a line-to-line voltage of 415 V. What is the voltage across each phase (line to neutral)?",
  ["240 V", "415 V", "718 V", "138 V"], 0,
  "V_phase = V_line / √3 = 415 / 1.732 ≈ 240 V. 718 V results from multiplying by √3 instead of dividing.",
  check=("415/3**0.5", 0.005))
q(2, E, S, "Three 20 Ω resistive loads are connected in delta to a 400 V three-phase supply. What total power do they consume?",
  ["24 kW", "8 kW", "41.6 kW", "13.9 kW"], 0,
  "Each phase has the full 400 V across it: P = V² / R = 160 000 / 20 = 8000 W. Three phases give 24 kW. 8 kW is a single phase only.",
  check=("3*400**2/20/1000", 0.005))
q(2, E, S, "What effect does starting a three-phase motor in star and then switching to delta have?",
  ["It cuts the starting current to one third", "It doubles the starting torque of the motor", "It reverses the rotation of the motor shaft", "It raises the supply frequency seen by the motor"], 0,
  "In star each winding gets 1 / √3 of the line voltage, so the starting line current is one third of the direct-on-line value (and the torque also falls to one third). "
  "The motor then runs in delta at full voltage.")
q(2, E, S, "A balanced 9 kW three-phase resistive heater is supplied at 400 V line voltage. What is the line current?",
  ["13 A", "22.5 A", "39 A", "7.5 A"], 0,
  "I = P / (√3 × V) = 9000 / (1.732 × 400) ≈ 13 A. Dividing by 400 alone gives 22.5 A, which ignores that the power is shared among three phases.",
  check=("9000/(3**0.5*400)", 0.005))
q(2, E, S, "In a delta-connected load, how does the voltage across each phase winding compare with the line-to-line voltage?",
  ["They are equal", "The phase voltage is √3 times larger", "The phase voltage is √3 times smaller", "The phase voltage is zero"], 0,
  "Each delta winding is connected directly between two lines, so the phase voltage equals the line voltage. In a delta it is the current that differs by a factor of √3.")

# ---------------------------------------------------------------- semiconductors
S = "Semiconductors: diodes, transistors, op-amps"
q(2, E, S, "A 9.1 V Zener diode regulates a 15 V supply. The load takes 20 mA and the Zener needs at least 10 mA to stay in regulation. What series resistor value is needed?",
  ["197 Ω", "295 Ω", "455 Ω", "750 Ω"], 0,
  "The resistor carries both currents (30 mA) and drops 15 − 9.1 = 5.9 V, so R = 5.9 / 0.03 ≈ 197 Ω. 295 Ω counts only the load current.",
  check=("(15-9.1)/0.03", 0.005))
q(2, E, S, "A full-wave bridge rectifier is fed from an 18 V RMS secondary. Two silicon diodes conduct at any time (0.7 V each). What is the peak output voltage?",
  ["24.1 V", "25.5 V", "18 V", "17.3 V"], 0,
  "The peak of the secondary is 18 × √2 = 25.5 V, minus two diode drops of 0.7 V each: 25.5 − 1.4 ≈ 24.1 V.",
  check=("18*2**0.5-1.4", 0.005))
q(2, E, S, "A transistor is used as a switch to drive a 100 mA load. To make sure it is saturated, the base current is set at one tenth of the collector current. What base current is needed?",
  ["10 mA", "1 mA", "100 mA", "0.1 mA"], 0,
  "With a forced gain of 10, Ib = Ic / 10 = 100 / 10 = 10 mA. This is much more than Ic / β would give, so the transistor is fully on with a low voltage drop.",
  check=("100/10", 0.005))
q(2, E, S, "A non-inverting op-amp amplifier has Rf = 47 kΩ and Rg = 10 kΩ. The input is 0.2 V. What is the output voltage? (gain = 1 + Rf / Rg)",
  ["1.14 V", "0.94 V", "1.0 V", "5.7 V"], 0,
  "The gain is 1 + 47 / 10 = 5.7, so the output is 5.7 × 0.2 = 1.14 V. 0.94 V results from forgetting the 1 in the gain formula.",
  check=("(1+47/10)*0.2", 0.005))
q(2, E, S, "A transistor has 5 V between collector and emitter and carries 0.2 A. How much power does it dissipate?",
  ["1 W", "25 W", "0.04 W", "1000 W"], 0,
  "P = V_CE × I_C = 5 × 0.2 = 1 W, and this has to be removed as heat, so the transistor may need a heat sink.",
  check=("5*0.2", 0.005))

# ---------------------------------------------------------------- motors
S = "Motors and generators"
q(2, E, S, "A DC motor turns at about 1000 rpm on 12 V with a constant load. About what speed does it reach on 24 V?",
  ["2000 rpm", "1000 rpm", "500 rpm", "4000 rpm"], 0,
  "The speed of a DC motor is roughly proportional to the voltage across the armature, so 24 V gives about twice the speed.",
  check=("1000*24/12", 0.005))
q(2, E, S, "A 3 kW induction motor runs at 1450 rpm. What torque does it deliver at the shaft?",
  ["19.8 N·m", "2.07 N·m", "0.5 N·m", "4350 N·m"], 0,
  "ω = 1450 × 2π / 60 ≈ 151.8 rad/s. T = P / ω = 3000 / 151.8 ≈ 19.8 N·m. Dividing by the rpm value directly (2.07) skips the unit conversion.",
  check=("3000/(1450*2*pi/60)", 0.005))
q(2, E, S, "An induction motor takes 5 kW from the supply and delivers 4.3 kW at its shaft. What is its efficiency?",
  ["86 %", "116 %", "14 %", "91 %"], 0,
  "Efficiency = output / input = 4.3 / 5 = 0.86. The 14 % difference (0.7 kW) is lost as heat in the windings, core and bearings.",
  check=("4.3/5*100", 0.005))
q(2, E, S, "A 4-pole alternator turns at 1500 rpm. What frequency does it produce? (f = p n / 120)",
  ["50 Hz", "25 Hz", "100 Hz", "60 Hz"], 0,
  "f = 4 × 1500 / 120 = 50 Hz. The frequency depends on the speed and the number of poles, which is why power station generators run at fixed speeds.",
  check=("4*1500/120", 0.005))
q(2, E, S, "A stepper motor has a step angle of 1.8° and is run at 600 rpm. How many steps per second does the driver have to send?",
  ["2000 steps/s", "200 steps/s", "1200 steps/s", "360 steps/s"], 0,
  "The motor has 360 / 1.8 = 200 steps per revolution. At 600 rpm = 10 rev/s, that is 2000 steps/s.",
  check=("360/1.8*600/60", 0.005))

# ---------------------------------------------------------------- batteries (new)
S = "Batteries and power supplies"
q(2, E, S, "A battery reads 12.6 V with no load and 12.1 V while it supplies 10 A. What is its internal resistance?",
  ["0.05 Ω", "0.5 Ω", "1.21 Ω", "0.005 Ω"], 0,
  "The lost voltage is 12.6 − 12.1 = 0.5 V at 10 A, so r = 0.5 / 10 = 0.05 Ω. This resistance also limits the battery's maximum current.",
  check=("(12.6-12.1)/10", 0.005))
q(2, E, S, "An ideal 60 Ah battery supplies a steady 5 A. How long does it last?",
  ["12 h", "300 h", "1.2 h", "0.083 h"], 0,
  "Time = capacity / current = 60 / 5 = 12 h. Real batteries give less at high currents and in the cold.",
  check=("60/5", 0.005))
q(2, E, S, "Two identical 12 V, 50 Ah batteries are connected in parallel. What is the combination?",
  ["12 V and 100 Ah", "24 V and 50 Ah", "24 V and 100 Ah", "12 V and 50 Ah"], 0,
  "Parallel connection keeps the voltage and adds the capacity. A series connection would give 24 V and keep 50 Ah.")
q(2, E, S, "A linear regulator drops a 12 V input to 5 V and supplies 0.5 A. How much power does the regulator dissipate as heat?",
  ["3.5 W", "2.5 W", "6 W", "8.5 W"], 0,
  "The regulator drops 12 − 5 = 7 V at 0.5 A, so P = 7 × 0.5 = 3.5 W. 2.5 W is just the output power delivered to the load.",
  check=("(12-5)*0.5", 0.005))
q(2, E, S, "An ideal buck (step-down) switching converter changes 12 V to 5 V. What duty cycle does it need?",
  ["41.7 %", "58.3 %", "240 %", "7 %"], 0,
  "For an ideal buck converter Vout = D × Vin, so D = 5 / 12 ≈ 41.7 %. A duty cycle can never exceed 100 %.",
  check=("5/12*100", 0.005))

# ---------------------------------------------------------------- filters (new)
S = "Filters and frequency response"
q(2, E, S, "An RC low-pass filter has R = 1.6 kΩ and C = 0.1 µF. What is its cutoff frequency? (fc = 1 / (2π R C))",
  ["995 Hz", "6250 Hz", "159 Hz", "1.6 kHz"], 0,
  "RC = 1600 × 10⁻⁷ = 1.6 × 10⁻⁴ s, so fc = 1 / (2π × 1.6 × 10⁻⁴) ≈ 995 Hz. At this frequency the output is down by 3 dB.",
  check=("1/(2*pi*1600*0.1e-6)", 0.005))
q(2, E, S, "A 10 V sine wave is applied to an RC low-pass filter at its cutoff frequency. What is the output amplitude?",
  ["7.07 V", "5 V", "10 V", "3.16 V"], 0,
  "At the cutoff frequency the gain is 1 / √2 = 0.707, so the output is 10 × 0.707 = 7.07 V. This is the −3 dB point, where the power is half.",
  check=("10/2**0.5", 0.005))
q(2, E, S, "An amplifier has a voltage gain of 100. What is this in decibels? (dB = 20 log10 of the voltage ratio)",
  ["40 dB", "20 dB", "100 dB", "10 dB"], 0,
  "log10(100) = 2, so the gain is 20 × 2 = 40 dB. For power ratios the factor is 10 instead of 20, which is why 100 in voltage is 40 dB but 100 in power is 20 dB.",
  check=("20*2", 0.005))
q(2, E, S, "How fast does the output of a simple first-order RC filter fall above its cutoff frequency?",
  ["20 dB per decade", "6 dB per decade", "40 dB per decade", "It does not fall"], 0,
  "A first-order filter's gain falls 20 dB for every tenfold increase in frequency (about 6 dB per octave). Two cascaded sections would give 40 dB per decade.")
q(2, E, S, "A resonant circuit has a centre frequency of 1 MHz and a bandwidth of 10 kHz. What is its quality factor Q = f0 / BW?",
  ["100", "0.01", "10000", "10"], 0,
  "Q = 1000 kHz / 10 kHz = 100. A higher Q means a narrower, more selective response.",
  check=("1000/10", 0.005))

# ---------------------------------------------------------------- measurement (new)
S = "Measurement and safety"
q(2, E, S, "How should a multimeter be connected to measure the current in a circuit?",
  ["In series, so the circuit current flows through the meter", "In parallel with the load, as for a voltage reading",
   "Across the supply terminals, leaving the circuit unchanged", "It does not matter, because the meter works either way"], 0,
  "An ammeter has a very low resistance and must carry the current to measure it, so the circuit has to be opened and the meter placed in the path. "
  "Connected in parallel it would act as a short circuit.")
q(2, E, S, "A 2.3 kW heater is connected to a 230 V supply. What current does it draw?",
  ["10 A", "2.3 A", "529 A", "0.1 A"], 0,
  "I = P / V = 2300 / 230 = 10 A. A fuse or breaker must be rated above this running current, but low enough to protect the cable.",
  check=("2300/230", 0.005))
q(2, E, S, "What does a residual-current device (RCD) detect in order to trip?",
  ["A difference between the live and neutral currents", "A high voltage on the live wire above the rated value",
   "A low power factor in the connected load", "A high temperature in the socket"], 0,
  "In a healthy circuit the live and neutral currents are equal. A difference means some current is leaking to earth, perhaps through a person, and the RCD cuts the supply within milliseconds.")
q(2, E, S, "What is the resistance of 50 m of copper wire with a cross-section of 2.5 mm²? (ρ = 1.7 × 10⁻⁸ Ω·m, R = ρ L / A)",
  ["0.34 Ω", "0.68 Ω", "0.17 Ω", "3.4 Ω"], 0,
  "R = 1.7 × 10⁻⁸ × 50 / 2.5 × 10⁻⁶ = 0.34 Ω. The area must be converted to square metres (2.5 × 10⁻⁶ m²). A pair of wires (go and return) would double it.",
  check=("1.7e-8*50/2.5e-6", 0.005))
q(2, E, S, "On an oscilloscope set to 2 ms per division, one complete cycle of a signal spans 5 divisions. What is the signal frequency?",
  ["100 Hz", "10 Hz", "500 Hz", "25 Hz"], 0,
  "The period is 5 × 2 ms = 10 ms, so f = 1 / 0.01 = 100 Hz.",
  check=("1/(5*2e-3)", 0.005))
