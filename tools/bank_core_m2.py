"""Level 2 (Core principles), Mechanical, second set: 75 questions in 15 subtopics (batch core-principles-2)."""
import bank_src as b

b.BATCH = "core-principles-2"
q, M = b.q, b.M

# ---------------------------------------------------------------- statics
S = "Statics and equilibrium"
q(2, M, S, "A 600 N sign hangs from two equal cables. Each cable makes an angle of 60° with the horizontal. What is the tension in each cable?",
  ["346 N", "300 N", "520 N", "693 N"], 0,
  "Vertical balance: 2 T sin 60° = 600, with sin 60° = 0.866, so T = 600 / 1.732 ≈ 346 N. "
  "693 N forgets that two cables share the load, and 520 N multiplies by sin 60° instead of dividing.",
  check=("600/(2*0.8660254)", 0.005))
q(2, M, S, "A 6 m beam rests on supports at both ends. A 900 N load sits 2 m from the left support. What is the reaction at the left support?",
  ["600 N", "300 N", "450 N", "900 N"], 0,
  "Take moments about the right support: R_left × 6 = 900 × 4, so R_left = 600 N. The right support carries the other 300 N. "
  "The nearer support always carries the larger share.",
  check=("900*4/6", 0.005))
q(2, M, S, "A 3 m cantilever beam carries a 200 N load at its free end. What bending moment must the fixed support resist?",
  ["600 N·m", "200 N·m", "66.7 N·m", "1800 N·m"], 0,
  "The moment at the wall is the load times the distance to it: 200 × 3 = 600 N·m. Dividing the load by the length (66.7) is not a moment.",
  check=("200*3", 0.005))
q(2, M, S, "A light rod carries a 2 kg mass at x = 0 and a 6 kg mass at x = 4 m. Where is the centre of mass?",
  ["3 m", "2 m", "4 m", "2.5 m"], 0,
  "x = (2 × 0 + 6 × 4) / (2 + 6) = 24 / 8 = 3 m. The centre of mass lies closer to the heavier mass. The midpoint (2 m) would only be right for equal masses.",
  check=("(2*0+6*4)/(2+6)", 0.005))
q(2, M, S, "A pin-ended member has no loads applied between its two pins. What can be said about the force it carries?",
  ["It acts along the line joining the two pins (a two-force member)", "It must be perpendicular to the member, because the pins cannot resist sideways force",
   "It must be zero, since nothing is applied between the pins", "It can have any direction, because the pins are free to rotate"], 0,
  "With forces at only two points and equilibrium required, the two forces must be equal, opposite and collinear, so they lie along the line between the pins. "
  "That is why truss members carry pure tension or compression.")

# ---------------------------------------------------------------- moments
S = "Moments and torque"
q(2, M, S, "A winch drum of radius 0.25 m lifts a 400 kg load at a steady speed. What torque must the drum supply? (g = 9.81 m/s²)",
  ["981 N·m", "3924 N·m", "98.1 N·m", "1570 N·m"], 0,
  "The cable force equals the weight: 400 × 9.81 = 3924 N. Torque = force × radius = 3924 × 0.25 = 981 N·m. 3924 is the force, not the torque.",
  check=("400*9.81*0.25", 0.005))
q(2, M, S, "A crowbar lifts a 1200 N load placed 0.1 m from the fulcrum. The effort is applied 0.8 m from the fulcrum. What effort is needed?",
  ["150 N", "9600 N", "1200 N", "15 N"], 0,
  "Balance moments about the fulcrum: effort × 0.8 = 1200 × 0.1, so effort = 150 N. The long effort arm gives a mechanical advantage of 8.",
  check=("1200*0.1/0.8", 0.005))
q(2, M, S, "A bolt must be tightened to 80 N·m with a torque wrench that is 0.4 m long. What force is applied at the end of the wrench handle, at right angles to it?",
  ["200 N", "32 N", "20 N", "80 N"], 0,
  "Force = torque / lever length = 80 / 0.4 = 200 N. Multiplying the two (32) is the wrong operation.",
  check=("80/0.4", 0.005))
q(2, M, S, "A 400 N force acts on a body. Its line of action passes 1.2 m from a point O (the perpendicular distance). What is the moment of the force about O?",
  ["480 N·m", "800 N·m", "333 N·m", "1.5 N·m"], 0,
  "Moment = force × perpendicular distance from the line of action = 400 × 1.2 = 480 N·m. Only the perpendicular distance counts, not the distance along the line.",
  check=("400*1.2", 0.005))
q(2, M, S, "A wheel and axle has a wheel radius of 0.3 m and an axle radius of 0.05 m. What is its ideal mechanical advantage?",
  ["6", "0.17", "15", "0.35"], 0,
  "For a wheel and axle the ideal mechanical advantage is wheel radius / axle radius = 0.3 / 0.05 = 6. Effort on the wheel is multiplied six times, "
  "at the cost of moving six times as far.",
  check=("0.3/0.05", 0.005))

# ---------------------------------------------------------------- friction
S = "Friction"
q(2, M, S, "A 1200 kg car has a rolling resistance coefficient of 0.015. What force resists its motion on level ground? (g = 9.81 m/s²)",
  ["177 N", "11772 N", "79 N", "1.8 N"], 0,
  "Rolling resistance = Crr × weight = 0.015 × 1200 × 9.81 ≈ 177 N. Using only the mass and the coefficient without g gives a much smaller number. "
  "Rolling resistance is far smaller than sliding friction.",
  check=("0.015*1200*9.81", 0.005))
q(2, M, S, "A 30 kg crate slides across a floor with a kinetic friction coefficient of 0.3. What is the friction force? (g = 9.81 m/s²)",
  ["88.3 N", "294 N", "9 N", "29.4 N"], 0,
  "F = μk m g = 0.3 × 30 × 9.81 ≈ 88.3 N. 294 N is the crate's weight, which is the normal force, not the friction.",
  check=("0.3*30*9.81", 0.005))
q(2, M, S, "The crate is pushed at a steady 0.5 m/s against that 88.3 N friction. What power does the pusher supply?",
  ["44.1 W", "88.3 W", "176.6 W", "8.8 W"], 0,
  "Power = force × speed = 88.3 × 0.5 ≈ 44.1 W. At constant speed the pushing force equals the friction force, and all of the work becomes heat.",
  check=("0.3*30*9.81*0.5", 0.005))
q(2, M, S, "Why do anti-lock brakes (ABS) help a car stop and keep steering control?",
  ["A rolling tyre uses static friction, which is higher than the sliding friction of a locked wheel",
   "They increase the coefficient of friction between the tyres and the road surface",
   "They make the brake discs run cooler, so there is no friction loss",
   "They reduce the weight on the front wheels so that the tyres lock less often"], 0,
  "A locked, skidding wheel is limited to the lower kinetic friction and cannot steer. ABS pulses the brakes to keep each wheel rolling at the edge of grip, "
  "where the higher static friction acts.")
q(2, M, S, "A power screw is self-locking only if friction can hold the load. For a coefficient of friction of 0.15, what is the largest lead (thread) angle that is still self-locking?",
  ["8.5°", "15°", "0.15°", "81.5°"], 0,
  "The screw self-locks when tan(lead angle) ≤ μ, so the limit is arctan 0.15 ≈ 8.5°. The angle is not the same number as the coefficient.")

# ---------------------------------------------------------------- stress and strain
S = "Stress and strain"
q(2, M, S, "A steel rail 20 m long warms by 30 K. Its coefficient of thermal expansion is 12 × 10⁻⁶ per K. By how much does it lengthen if free to expand?",
  ["7.2 mm", "72 mm", "0.72 mm", "2.4 mm"], 0,
  "ΔL = α L ΔT = 12 × 10⁻⁶ × 20 × 30 = 0.0072 m = 7.2 mm. Check the unit conversion: metres to millimetres is a factor of 1000.",
  check=("20*12e-6*30*1000", 0.005))
q(2, M, S, "A steel bar (E = 200 GPa, α = 12 × 10⁻⁶ per K) is rigidly held at both ends and warmed by 50 K. What compressive stress develops?",
  ["120 MPa", "12 MPa", "240 MPa", "600 MPa"], 0,
  "When expansion is prevented, σ = E α ΔT = 200 × 10⁹ × 12 × 10⁻⁶ × 50 = 120 × 10⁶ Pa = 120 MPa. This is why rails and pipes need expansion joints.",
  check=("200e9*12e-6*50/1e6", 0.005))
q(2, M, S, "A solid shaft of 20 mm diameter transmits a torque of 50 N·m. What is the maximum shear stress? (τ = 16 T / (π d³))",
  ["31.8 MPa", "63.7 MPa", "15.9 MPa", "127 MPa"], 0,
  "τ = 16 × 50 / (π × 0.02³) = 800 / 2.51 × 10⁻⁵ ≈ 31.8 × 10⁶ Pa. The diameter is cubed, so a small change in diameter has a large effect on the stress.",
  check=("16*50/(pi*0.02**3)/1e6", 0.005))
q(2, M, S, "A rectangular beam is 50 mm wide and 100 mm deep (100 mm vertical). It carries a bending moment of 2000 N·m. What is the maximum bending stress? (σ = M c / I, I = b h³ / 12)",
  ["24 MPa", "12 MPa", "48 MPa", "96 MPa"], 0,
  "I = 0.05 × 0.1³ / 12 = 4.17 × 10⁻⁶ m⁴ and c = 0.05 m, so σ = 2000 × 0.05 / 4.17 × 10⁻⁶ = 24 MPa. "
  "Turning the beam on its side (100 wide, 50 deep) would raise the stress to 48 MPa.",
  check=("2000*0.05/(0.05*0.1**3/12)/1e6", 0.005))
q(2, M, S, "A bar with Poisson's ratio 0.3 is stretched so that its axial strain is 0.001. What is the size of its lateral (sideways) strain?",
  ["0.0003", "0.003", "0.001", "0.0033"], 0,
  "Lateral strain = ν × axial strain = 0.3 × 0.001 = 0.0003, and it is a contraction. 0.0033 results from dividing by the ratio instead of multiplying.",
  check=("0.3*0.001", 0.005))

# ---------------------------------------------------------------- kinematics
S = "Kinematics: equations of motion"
q(2, M, S, "A ball is launched at 20 m/s at 45° above level ground. Ignoring air resistance, what is its range? (g = 9.81 m/s²)",
  ["40.8 m", "20.4 m", "81.5 m", "28.8 m"], 0,
  "Range = v² sin 2θ / g, and sin 90° = 1, so R = 400 / 9.81 ≈ 40.8 m. 45° gives the maximum range on level ground.",
  check=("20**2/9.81", 0.005))
q(2, M, S, "A car at 25 m/s brakes with a constant deceleration of 5 m/s². How far does it travel before stopping?",
  ["62.5 m", "125 m", "5 m", "31.3 m"], 0,
  "v² = 2 a s, so s = 625 / 10 = 62.5 m. The stopping time is only 5 s, but the distance depends on the square of the speed.",
  check=("25**2/(2*5)", 0.005))
q(2, M, S, "Two cars start 1000 m apart and drive toward each other at 20 m/s and 30 m/s. After how long do they meet?",
  ["20 s", "50 s", "33 s", "100 s"], 0,
  "They close the gap at the sum of their speeds, 50 m/s, so t = 1000 / 50 = 20 s.",
  check=("1000/(20+30)", 0.005))
q(2, M, S, "A wheel starts from rest and accelerates uniformly at 15 rad/s² for 8 s. How many revolutions does it turn in that time?",
  ["76.4 rev", "480 rev", "12.2 rev", "153 rev"], 0,
  "θ = ½ α t² = 0.5 × 15 × 64 = 480 rad. One revolution is 2π rad, so 480 / 6.283 ≈ 76.4 rev. 480 is the angle in radians, not revolutions.",
  check=("0.5*15*8**2/(2*pi)", 0.005))
q(2, M, S, "An object is dropped from rest. What is its speed after 3 s of free fall, ignoring air resistance? (g = 9.81 m/s²)",
  ["29.4 m/s", "44.1 m/s", "3.27 m/s", "88.3 m/s"], 0,
  "v = g t = 9.81 × 3 = 29.4 m/s. 44.1 is the distance fallen in metres (½ g t²), a different quantity.",
  check=("9.81*3", 0.005))

# ---------------------------------------------------------------- work and energy
S = "Work, energy and conservation"
q(2, M, S, "A spring with stiffness 500 N/m is compressed by 0.1 m. How much energy does it store?",
  ["2.5 J", "25 J", "50 J", "5 J"], 0,
  "E = ½ k x² = 0.5 × 500 × 0.01 = 2.5 J. The compression is squared. The force at that point is k x = 50 N, which is not an energy.",
  check=("0.5*500*0.1**2", 0.005))
q(2, M, S, "A spring extends by 20 mm when a force of 10 N is applied. What is its stiffness?",
  ["500 N/m", "0.2 N/m", "200 N/m", "50 N/m"], 0,
  "Hooke's law: k = F / x = 10 / 0.02 = 500 N/m. The extension must be in metres (0.02 m), not millimetres.",
  check=("10/0.02", 0.005))
q(2, M, S, "A crane lifts a 2000 kg load at a steady 0.5 m/s. What power is needed for the lift, ignoring losses? (g = 9.81 m/s²)",
  ["9.81 kW", "19.6 kW", "981 W", "4.9 kW"], 0,
  "Power = force × speed = 2000 × 9.81 × 0.5 = 9810 W = 9.81 kW. 19.6 kW is the result of forgetting the 0.5 and using 1 m/s.",
  check=("2000*9.81*0.5/1000", 0.005))
q(2, M, S, "A 1200 kg car speeds up from 10 m/s to 20 m/s. How much kinetic energy does it gain?",
  ["180 kJ", "60 kJ", "240 kJ", "360 kJ"], 0,
  "ΔKE = ½ m (v2² − v1²) = 0.5 × 1200 × (400 − 100) = 180 000 J = 180 kJ. 60 kJ comes from squaring the difference of speeds, which is wrong.",
  check=("0.5*1200*(20**2-10**2)/1000", 0.005))
q(2, M, S, "A pump lifts 30 L/s of water through 20 m. Its overall efficiency is 70 %. What shaft power does it need? (g = 9.81 m/s²)",
  ["8.41 kW", "5.89 kW", "4.12 kW", "12.0 kW"], 0,
  "Hydraulic power = ρ g Q H = 1000 × 9.81 × 0.03 × 20 = 5886 W. Dividing by the efficiency gives the shaft power: 5886 / 0.7 ≈ 8.41 kW. "
  "Multiplying by 0.7 (4.12 kW) would be a mistake: the input must be larger than the output.",
  check=("1000*9.81*0.03*20/0.7/1000", 0.005))

# ---------------------------------------------------------------- momentum
S = "Momentum and impulse"
q(2, M, S, "A 1500 kg car moving at 20 m/s hits a stationary 1000 kg car and the two lock together. What is their speed just after the impact?",
  ["12 m/s", "8 m/s", "10 m/s", "20 m/s"], 0,
  "Momentum is conserved: 1500 × 20 = (1500 + 1000) v, so v = 30000 / 2500 = 12 m/s.",
  check=("1500*20/2500", 0.005))
q(2, M, S, "A 4 kg gun fires a 0.02 kg bullet at 400 m/s. Ignoring any restraint, what is the gun's recoil speed?",
  ["2 m/s", "100 m/s", "8 m/s", "0.5 m/s"], 0,
  "The total momentum stays at zero, so 4 v = 0.02 × 400 = 8 kg·m/s and v = 2 m/s, in the opposite direction. The heavy gun moves slowly.",
  check=("0.02*400/4", 0.005))
q(2, M, S, "A 0.2 kg ball hits a wall at 10 m/s and rebounds at 8 m/s in the opposite direction. What impulse does the wall give it?",
  ["3.6 N·s", "0.4 N·s", "2.0 N·s", "1.6 N·s"], 0,
  "The velocity changes from +10 to −8 m/s, a change of 18 m/s. Impulse = m Δv = 0.2 × 18 = 3.6 N·s. "
  "Subtracting the speeds (2 m/s) ignores that the direction reversed.",
  check=("0.2*(10+8)", 0.005))
q(2, M, S, "A jet engine on a test stand takes in 20 kg of air per second from rest and expels it at 300 m/s relative to the engine. Ignoring the fuel mass, what is the thrust?",
  ["6000 N", "300 N", "15 N", "60000 N"], 0,
  "Thrust = mass flow rate × change of speed = 20 × 300 = 6000 N. It is the rate at which the engine adds momentum to the air.",
  check=("20*300", 0.005))
q(2, M, S, "Two equal masses collide head-on in a perfectly elastic collision along a line. What happens?",
  ["They exchange velocities", "They stick together and stop", "They both rebound at half the original speed",
   "Both lose all their kinetic energy as heat"], 0,
  "With equal masses, conserving both momentum and kinetic energy has exactly one solution: each body leaves with the other's original velocity. "
  "Sticking together would be a perfectly inelastic collision.")

# ---------------------------------------------------------------- fluids
S = "Fluid flow: continuity and Bernoulli"
q(2, M, S, "What is the gauge pressure at a depth of 12 m in fresh water? (ρ = 1000 kg/m³, g = 9.81 m/s²)",
  ["118 kPa", "12 kPa", "219 kPa", "1177 kPa"], 0,
  "P = ρ g h = 1000 × 9.81 × 12 = 117 720 Pa ≈ 118 kPa gauge. The absolute pressure would add the atmosphere (about 101 kPa), giving about 219 kPa.",
  check=("1000*9.81*12/1000", 0.005))
q(2, M, S, "In a hydraulic press, the small piston is 20 mm in diameter and is pushed with 300 N. The large piston is 200 mm in diameter. What force does it produce?",
  ["30 kN", "3 kN", "300 kN", "6 kN"], 0,
  "The areas scale with the square of the diameters: (200 / 20)² = 100. The force is multiplied by 100: 300 × 100 = 30 000 N = 30 kN.",
  check=("300*(200/20)**2/1000", 0.005))
q(2, M, S, "A block of volume 0.02 m³ is held fully under water. What is the buoyant force on it? (ρ = 1000 kg/m³, g = 9.81 m/s²)",
  ["196 N", "19.6 N", "1962 N", "98.1 N"], 0,
  "Archimedes: buoyant force = weight of displaced fluid = ρ g V = 1000 × 9.81 × 0.02 = 196.2 N. It does not depend on the block's own weight or material.",
  check=("1000*9.81*0.02", 0.005))
q(2, M, S, "Water (ρ = 1000 kg/m³) flows at 2 m/s through 50 m of pipe with a 0.05 m inside diameter. The friction factor is 0.02. What is the pressure drop? (Δp = f (L/D) ρ v² / 2)",
  ["40 kPa", "2 kPa", "80 kPa", "400 kPa"], 0,
  "L/D = 50 / 0.05 = 1000, and ρ v² / 2 = 1000 × 4 / 2 = 2000 Pa. Δp = 0.02 × 1000 × 2000 = 40 000 Pa = 40 kPa. Doubling the speed would quadruple the loss.",
  check=("0.02*(50/0.05)*1000*2**2/2/1000", 0.005))
q(2, M, S, "Water is pushed through a nozzle by a 200 kPa gauge pressure upstream, where the speed is negligible. Ignoring losses, what is the jet speed? (ρ = 1000 kg/m³)",
  ["20 m/s", "400 m/s", "10 m/s", "63 m/s"], 0,
  "Bernoulli: Δp = ½ ρ v², so v = √(2 Δp / ρ) = √(2 × 200 000 / 1000) = √400 = 20 m/s. 400 is the value before taking the square root.",
  check=("(2*200000/1000)**0.5", 0.005))

# ---------------------------------------------------------------- thermodynamics
S = "Thermodynamics: first law and ideal gas"
q(2, M, S, "An ideal gas occupies 1 m³ at 300 K. It is heated to 450 K at constant pressure. What is its new volume?",
  ["1.5 m³", "0.67 m³", "2.25 m³", "1.15 m³"], 0,
  "At constant pressure V / T is constant (Charles's law): V = 1 × 450 / 300 = 1.5 m³. The temperatures must be absolute, in kelvin.",
  check=("1*450/300", 0.005))
q(2, M, S, "A gas at a constant 200 kPa expands from 0.1 m³ to 0.3 m³. How much work does it do?",
  ["40 kJ", "60 kJ", "20 kJ", "120 kJ"], 0,
  "At constant pressure, W = P ΔV = 200 kPa × 0.2 m³ = 40 kJ. 60 kJ would use the final volume rather than the change.",
  check=("200*(0.3-0.1)", 0.005))
q(2, M, S, "How much heat is needed to melt 0.5 kg of ice at 0 °C? (latent heat of fusion 334 kJ/kg)",
  ["167 kJ", "668 kJ", "334 kJ", "0.7 kJ"], 0,
  "Q = m L = 0.5 × 334 = 167 kJ. The temperature stays at 0 °C during melting, so no specific-heat term is needed.",
  check=("0.5*334", 0.005))
q(2, M, S, "A refrigerator removes 6 kW of heat from its cold space while using 2 kW of electrical power. What is its coefficient of performance (COP)?",
  ["3", "0.33", "4", "8"], 0,
  "COP = heat removed / work input = 6 / 2 = 3. A COP above 1 is normal for refrigerators and heat pumps. It rejects 8 kW to the room.",
  check=("6/2", 0.005))
q(2, M, S, "1 kg of water at 80 °C is mixed with 3 kg of water at 20 °C in an insulated container. What is the final temperature?",
  ["35 °C", "50 °C", "40 °C", "60 °C"], 0,
  "The heat lost equals the heat gained: the final temperature is the mass-weighted average, (1 × 80 + 3 × 20) / 4 = 35 °C. The simple mean (50 °C) ignores the different masses.",
  check=("(1*80+3*20)/4", 0.005))

# ---------------------------------------------------------------- heat transfer
S = "Heat transfer"
q(2, M, S, "A 15 m² window has a U-value of 2.8 W/(m²·K). The inside is 18 K warmer than the outside. How much heat flows through the window?",
  ["756 W", "42 W", "270 W", "1512 W"], 0,
  "Q = U A ΔT = 2.8 × 15 × 18 = 756 W. The U-value already combines conduction and the surface films, so it is used directly.",
  check=("2.8*15*18", 0.005))
q(2, M, S, "Water flows at 0.5 kg/s through a heat exchanger and is heated from 20 °C to 60 °C. How much heat does it absorb? (c = 4186 J/(kg·K))",
  ["83.7 kW", "41.9 kW", "2.1 kW", "167 kW"], 0,
  "Q = ṁ c ΔT = 0.5 × 4186 × 40 = 83 720 W ≈ 83.7 kW. The temperature rise is 40 K, not the final temperature.",
  check=("0.5*4186*40/1000", 0.005))
q(2, M, S, "Why do heat sinks for electronics have many thin fins?",
  ["Fins increase the surface area that exchanges heat with the air", "Fins make the metal lighter without any other effect",
   "Fins reduce the thermal conductivity of the metal", "Fins stop radiation completely"], 0,
  "Convective heat loss is Q = h A ΔT, so a bigger surface area A means more heat leaves for the same temperature difference. "
  "The base conducts heat into the fins, which carry it out to the air.")
q(2, M, S, "A 0.05 m thick insulation layer has a thermal conductivity of 0.04 W/(m·K). What is its thermal resistance per square metre?",
  ["1.25 m²K/W", "0.8 m²K/W", "0.002 m²K/W", "2.0 m²K/W"], 0,
  "R = thickness / conductivity = 0.05 / 0.04 = 1.25 m²K/W. The reciprocal (0.8) is the conductance, and a higher R means better insulation.",
  check=("0.05/0.04", 0.005))
q(2, M, S, "Why is shiny aluminium foil used in emergency thermal blankets?",
  ["Its low emissivity reflects radiated heat back toward the body", "It is a very good conductor, so it spreads the heat away",
   "It absorbs the heat from the body and stores it inside the foil", "It generates extra heat from friction when it is folded and crumpled"], 0,
  "A shiny surface has low emissivity, so it radiates little heat and reflects most of the radiation that reaches it. "
  "The blanket mainly cuts radiation loss, even though it is a good conductor.")

# ---------------------------------------------------------------- gears
S = "Gears, belts and power transmission"
q(2, M, S, "A gear train has two stages: 20 teeth driving 40 teeth, then 15 teeth driving 60 teeth. The input turns at 1600 rpm. What is the output speed?",
  ["200 rpm", "800 rpm", "400 rpm", "3200 rpm"], 0,
  "The stage ratios multiply: (20 / 40) × (15 / 60) = 0.5 × 0.25 = 0.125, so the output is 1600 × 0.125 = 200 rpm. "
  "800 rpm would be the speed after only the first stage.",
  check=("1600*20/40*15/60", 0.005))
q(2, M, S, "A chain drive has an 18-tooth driving sprocket and a 54-tooth driven sprocket. The input torque is 12 N·m. Ignoring losses, what is the output torque?",
  ["36 N·m", "4 N·m", "12 N·m", "648 N·m"], 0,
  "Torque rises by the tooth ratio: 12 × 54 / 18 = 36 N·m, while the speed falls to a third. Power stays constant.",
  check=("12*54/18", 0.005))
q(2, M, S, "A belt at 10 m/s has a tight-side tension of 600 N and a slack-side tension of 200 N. What power does it transmit?",
  ["4 kW", "8 kW", "6 kW", "2 kW"], 0,
  "Power = (T1 − T2) × v = (600 − 200) × 10 = 4000 W = 4 kW. Only the difference of the tensions does useful work, not their sum.",
  check=("(600-200)*10/1000", 0.005))
q(2, M, S, "A tyre has a rolling radius of 0.32 m. What is the car's speed when the wheel turns at 600 rpm?",
  ["20.1 m/s", "192 m/s", "3.2 m/s", "62.8 m/s"], 0,
  "Convert to rad/s: 600 × 2π / 60 ≈ 62.8 rad/s. Speed = ω r = 62.8 × 0.32 ≈ 20.1 m/s (72 km/h). 62.8 is the angular speed itself.",
  check=("600*2*pi/60*0.32", 0.005))
q(2, M, S, "A worm gear can hold a load without being back-driven (it is self-locking). What does this usually say about its efficiency?",
  ["It is below 50 %", "It is about 98 %", "It is exactly 100 %", "It is always above 90 %"], 0,
  "Self-locking means friction is high enough to stop the load driving the gear backwards, which implies that more than half of the input power is lost to friction. "
  "Very efficient worm gears are not self-locking.")

# ---------------------------------------------------------------- rotation
S = "Rotational motion"
q(2, M, S, "A solid cylinder rolls without slipping down a ramp from a height of 1.5 m, starting at rest. What is its speed at the bottom? (v = √(4 g h / 3), g = 9.81 m/s²)",
  ["4.43 m/s", "5.42 m/s", "3.13 m/s", "9.81 m/s"], 0,
  "v = √(4 × 9.81 × 1.5 / 3) = √19.62 ≈ 4.43 m/s. A block that slides without friction would reach √(2 g h) = 5.42 m/s, because a rolling cylinder also needs rotational energy.",
  check=("(4*9.81*1.5/3)**0.5", 0.005))
q(2, M, S, "A rotor with a moment of inertia of 0.8 kg·m² must reach 100 rad/s from rest in 4 s. What constant torque is needed?",
  ["20 N·m", "0.032 N·m", "8 N·m", "200 N·m"], 0,
  "α = 100 / 4 = 25 rad/s², and T = I α = 0.8 × 25 = 20 N·m.",
  check=("0.8*100/4", 0.005))
q(2, M, S, "A skater spins at 2 rad/s with a moment of inertia of 4 kg·m². She pulls in her arms so that her moment of inertia becomes 1.6 kg·m². What is her new angular speed?",
  ["5 rad/s", "0.8 rad/s", "3.2 rad/s", "8 rad/s"], 0,
  "Angular momentum is conserved: I1 ω1 = I2 ω2, so ω2 = 4 × 2 / 1.6 = 5 rad/s. Less inertia means faster rotation.",
  check=("2*4/1.6", 0.005))
q(2, M, S, "A 0.5 kg mass on a string moves in a horizontal circle of radius 0.8 m at 3 revolutions per second. What tension does the string carry?",
  ["142 N", "3.6 N", "7.5 N", "895 N"], 0,
  "Convert first: 3 rev/s = 18.85 rad/s. T = m ω² r = 0.5 × 355 × 0.8 ≈ 142 N. Using 3 as if it were rad/s gives only 3.6 N.",
  check=("0.5*(3*2*pi)**2*0.8", 0.005))
q(2, M, S, "Why does a rotating shaft vibrate violently if it is run at its critical speed?",
  ["Its rotation frequency matches a natural frequency, causing resonance",
   "The bearings stop supporting the shaft above that speed", "Centrifugal force becomes larger than the weight of the shaft",
   "The shaft material loses most of its stiffness at that speed"], 0,
  "At the critical speed the forcing from unbalance matches the shaft's lateral natural frequency, and the amplitude grows until damping limits it. "
  "Machines are designed to run well away from critical speeds or to pass through them quickly.")

# ---------------------------------------------------------------- beams (new)
S = "Beams and bending"
q(2, M, S, "A simply supported beam of 3 m span carries a 2000 N point load at midspan. What is the maximum bending moment? (M = P L / 4)",
  ["1500 N·m", "6000 N·m", "3000 N·m", "750 N·m"], 0,
  "M = P L / 4 = 2000 × 3 / 4 = 1500 N·m, at the load. Each support reacts with 1000 N, and 1000 × 1.5 m gives the same moment.",
  check=("2000*3/4", 0.005))
q(2, M, S, "A simply supported beam of 4 m span carries a uniformly distributed load of 1.5 kN/m. What is the maximum bending moment? (M = w L² / 8)",
  ["3 kN·m", "6 kN·m", "1.5 kN·m", "12 kN·m"], 0,
  "M = w L² / 8 = 1.5 × 16 / 8 = 3 kN·m at midspan. The total load is 6 kN, and each support carries half of it.",
  check=("1.5*4**2/8", 0.005))
q(2, M, S, "A 3 m cantilever carries a uniformly distributed load of 2 kN/m over its whole length. What is the bending moment at the fixed end? (M = w L² / 2)",
  ["9 kN·m", "18 kN·m", "4.5 kN·m", "6 kN·m"], 0,
  "M = w L² / 2 = 2 × 9 / 2 = 9 kN·m. The total load of 6 kN acts at the midpoint, 1.5 m from the wall, which gives 6 × 1.5 = 9 kN·m as well.",
  check=("2*3**2/2", 0.005))
q(2, M, S, "A rectangular section is 40 mm wide (b) and 60 mm deep (h), with the 60 mm side vertical. What is its second moment of area about the horizontal centroidal axis? (I = b h³ / 12)",
  ["720000 mm⁴", "320000 mm⁴", "1080000 mm⁴", "1440000 mm⁴"], 0,
  "I = 40 × 60³ / 12 = 40 × 216 000 / 12 = 720 000 mm⁴. Swapping the sides (320 000) is the section standing on its narrow face, which is much less stiff in bending.",
  check=("40*60**3/12", 0.005))
q(2, M, S, "In a beam that bends under load, where is the bending stress zero and where is it largest?",
  ["Zero at the neutral axis, largest at the outer top and bottom fibres", "Largest at the neutral axis, zero at the outer fibres",
   "The same everywhere across the section", "Zero at the outer fibres and at the supports only"], 0,
  "Bending stress grows linearly with distance from the neutral axis (σ = M y / I). That is why I-beams put most material in the flanges, far from the axis.")

# ---------------------------------------------------------------- vibrations (new)
S = "Vibrations"
q(2, M, S, "A 2 kg mass hangs on a spring of stiffness 800 N/m. What is its natural frequency in hertz?",
  ["3.18 Hz", "20 Hz", "0.31 Hz", "126 Hz"], 0,
  "ω = √(k / m) = √400 = 20 rad/s, and f = ω / 2π ≈ 3.18 Hz. 20 is the angular frequency in rad/s, not hertz.",
  check=("(800/2)**0.5/(2*pi)", 0.005))
q(2, M, S, "What is the period of a simple pendulum 1 m long? (T = 2π √(L / g), g = 9.81 m/s²)",
  ["2.01 s", "1.0 s", "6.28 s", "0.5 s"], 0,
  "T = 2π √(1 / 9.81) ≈ 2.01 s. The period does not depend on the mass, and for small swings not on the amplitude either.",
  check=("2*pi*(1/9.81)**0.5", 0.005))
q(2, M, S, "A mass hanging on a spring stretches it by 0.01 m at rest. What is the natural frequency of the system, f = (1 / 2π) √(g / δ)?",
  ["4.98 Hz", "31.3 Hz", "0.2 Hz", "15.6 Hz"], 0,
  "ω = √(9.81 / 0.01) ≈ 31.3 rad/s, so f = 31.3 / 2π ≈ 4.98 Hz. A bigger static deflection means a softer spring and a lower frequency.",
  check=("(9.81/0.01)**0.5/(2*pi)", 0.005))
q(2, M, S, "What happens when a machine is driven at a frequency equal to the natural frequency of its structure?",
  ["Resonance: the vibration amplitude grows until damping limits it", "The vibration disappears completely because the forces cancel",
   "The frequency doubles because of the extra energy", "The structure becomes perfectly rigid and stops moving"], 0,
  "At resonance every cycle of forcing adds energy in step with the motion, so the response is large and only limited by damping. "
  "This is why bridges, shafts and buildings are designed to keep natural frequencies away from the excitations.")
q(2, M, S, "A 2 kg mass is on a spring of stiffness 800 N/m. What damping coefficient gives critical damping? (c_c = 2 √(k m))",
  ["80 N·s/m", "40 N·s/m", "1600 N·s/m", "20 N·s/m"], 0,
  "c_c = 2 √(800 × 2) = 2 × 40 = 80 N·s/m. At this value the mass returns to rest as fast as possible without oscillating.",
  check=("2*(800*2)**0.5", 0.005))

# ---------------------------------------------------------------- machine elements (new)
S = "Machine elements"
q(2, M, S, "Two springs of stiffness 400 N/m and 600 N/m are connected in series. What is the combined stiffness?",
  ["240 N/m", "1000 N/m", "500 N/m", "120 N/m"], 0,
  "Springs in series combine like resistors in parallel: k = k1 k2 / (k1 + k2) = 240 000 / 1000 = 240 N/m. The result is softer than either spring alone.",
  check=("400*600/(400+600)", 0.005))
q(2, M, S, "The same two springs (400 N/m and 600 N/m) are connected side by side so they share the load. How far does a 50 N load deflect them?",
  ["0.05 m", "0.21 m", "0.125 m", "0.5 m"], 0,
  "In parallel the stiffnesses add: 400 + 600 = 1000 N/m. Deflection = F / k = 50 / 1000 = 0.05 m. The series value (240 N/m) would give 0.21 m.",
  check=("50/(400+600)", 0.005))
q(2, M, S, "A bolt of 12 mm diameter is to be preloaded to 20 kN. With a torque coefficient K = 0.2, what tightening torque is needed? (T = K F d)",
  ["48 N·m", "240 N·m", "4.8 N·m", "480 N·m"], 0,
  "T = 0.2 × 20 000 N × 0.012 m = 48 N·m. Most of the torque is lost to friction in the threads and under the head, which is why K is only roughly known.",
  check=("0.2*20000*0.012", 0.005))
q(2, M, S, "A bearing has a dynamic load rating C of 20 kN and carries an equivalent load P of 10 kN. What is its rated life L10 = (C / P)³?",
  ["8 million revolutions", "2 million revolutions", "4 million revolutions", "6 million revolutions"], 0,
  "L10 = (20 / 10)³ = 8 million revolutions. The cube means a small increase in load shortens the life sharply: doubling the load cuts the life to one eighth.",
  check=("(20/10)**3", 0.005))
q(2, M, S, "Why are lock washers or thread-locking compounds used on bolts in machinery?",
  ["To stop vibration from slowly loosening the nut or bolt", "To increase the strength of the bolt material",
   "To reduce the friction when tightening", "To let the bolt rotate freely after tightening"], 0,
  "Vibration can make the joint slip slightly each cycle so the nut slowly unscrews. A locking device raises the friction or physically stops the rotation.")
