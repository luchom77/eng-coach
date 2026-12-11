"""Level 2 (Core principles), Mechanical: 60 questions in 12 subtopics.

Export for the phone:  python3 tools/build_bank.py --json question-packs/core-principles-120.json --batch core-principles
"""
import bank_src as b

b.BATCH = "core-principles"
q, M = b.q, b.M

# ---------------------------------------------------------------- statics
S = "Statics and equilibrium"
q(2, M, S, "A 50 kg crate hangs motionless from a single rope. What is the tension in the rope? (g = 9.81 m/s²)",
  ["490.5 N", "50 N", "981 N", "245 N"], 0,
  "The crate is in equilibrium, so the rope force balances the weight: T = m g = 50 × 9.81 = 490.5 N. "
  "50 is the mass in kg, not a force, and doubling or halving the weight has no basis here.",
  check=("50*9.81", 0.005))
q(2, M, S, "A uniform beam rests on two supports at its ends. A 200 N load acts exactly at midspan, and the beam's own weight is negligible. What is the reaction at each support?",
  ["100 N", "200 N", "50 N", "400 N"], 0,
  "By symmetry the supports share the load equally, and the vertical forces must sum to zero: "
  "R + R = 200 N, so each reaction is 100 N. Each support does not carry the full load.",
  check=("200/2", 0.005))
q(2, M, S, "A body is acted on by a 30 N force pointing east and a 40 N force pointing north. What single force, in magnitude, must be added to keep the body in equilibrium?",
  ["50 N", "70 N", "10 N", "35 N"], 0,
  "The two forces are perpendicular, so their resultant is √(30² + 40²) = 50 N. The balancing force has the "
  "same magnitude in the opposite direction. Adding the magnitudes (70 N) only works for forces in a line.",
  check=("(30**2+40**2)**0.5", 0.005))
q(2, M, S, "Which set of conditions must hold for a rigid body to be in static equilibrium in a plane?",
  ["The sum of forces in x is zero, the sum of forces in y is zero, and the sum of moments is zero",
   "The sum of forces in x and in y must both be zero, and no moment condition is needed",
   "The sum of moments about a single point must be zero, and the forces can be ignored",
   "The body must be free of every external force and every moment at the same time"], 0,
  "A planar rigid body needs both translational and rotational balance: ΣFx = 0, ΣFy = 0 and ΣM = 0 about any point. "
  "Zero net force alone still allows a spinning couple, and a body can be in equilibrium with several forces acting.")
q(2, M, S, "A 1000 N load is held by two identical cables, each at 30° above the horizontal, one on each side of the load. What is the tension in each cable?",
  ["1000 N", "500 N", "866 N", "2000 N"], 0,
  "Vertical balance: 2 T sin 30° = 1000, and sin 30° = 0.5, so T = 1000 N. The shallow angle makes each cable carry "
  "as much as the whole load. 500 N would be the answer for cables hanging at 90°, and 866 N uses cos 30° by mistake.",
  check=("1000/(2*0.5)", 0.005))

# ---------------------------------------------------------------- moments
S = "Moments and torque"
q(2, M, S, "A 0.3 m wrench is pulled with a 150 N force perpendicular to its handle. What torque is applied to the bolt?",
  ["45 N·m", "500 N·m", "450 N·m", "0.002 N·m"], 0,
  "Torque = force × perpendicular distance = 150 × 0.3 = 45 N·m. Dividing (500 or 0.002) gives the wrong quantity, "
  "and 450 N·m is a factor-of-ten slip.",
  check=("150*0.3", 0.005))
q(2, M, S, "The same 150 N force is applied to the 0.3 m wrench, but at 30° to the handle instead of 90°. What is the torque?",
  ["22.5 N·m", "45 N·m", "39 N·m", "90 N·m"], 0,
  "Only the component perpendicular to the handle makes torque: T = F r sin θ = 150 × 0.3 × sin 30° = 22.5 N·m. "
  "Using cos 30° gives 39 N·m, and ignoring the angle gives 45 N·m.",
  check=("150*0.3*0.5", 0.005))
q(2, M, S, "A 40 kg child sits 2 m from the pivot of a seesaw. How far from the pivot must a 25 kg child sit on the other side to balance it?",
  ["3.2 m", "1.25 m", "2.0 m", "1.6 m"], 0,
  "Balance needs equal moments: 40 × 2 = 25 × x, so x = 80 / 25 = 3.2 m. The lighter child has to sit further out. "
  "1.25 m results from dividing the wrong way round.",
  check=("40*2/25", 0.005))
q(2, M, S, "Two equal and opposite parallel forces of 50 N act 0.2 m apart (a couple). What is the moment of the couple?",
  ["10 N·m", "100 N·m", "0 N·m", "5 N·m"], 0,
  "The moment of a couple is one force times the perpendicular distance between them: 50 × 0.2 = 10 N·m. "
  "Their net force is zero, but the net moment is not, and it is the same about every point.",
  check=("50*0.2", 0.005))
q(2, M, S, "A motor delivers 20 N·m of torque at an angular speed of 150 rad/s. What mechanical power does it deliver?",
  ["3000 W", "7.5 W", "170 W", "3 W"], 0,
  "Rotational power is torque times angular speed: P = T ω = 20 × 150 = 3000 W (3 kW). "
  "Adding the two numbers or dividing them does not give a power.",
  check=("20*150", 0.005))

# ---------------------------------------------------------------- friction
S = "Friction"
q(2, M, S, "A 20 kg block rests on a horizontal floor. The coefficient of static friction is 0.4. What is the smallest horizontal force that will start it moving? (g = 9.81 m/s²)",
  ["78.5 N", "196.2 N", "8 N", "49.1 N"], 0,
  "Maximum static friction = μs N, and on a horizontal floor N = m g = 20 × 9.81 = 196.2 N, so the force is 0.4 × 196.2 ≈ 78.5 N. "
  "196.2 N is the weight itself, and 8 is just μ × mass without g.",
  check=("0.4*20*9.81", 0.005))
q(2, M, S, "How does the kinetic friction force on a sliding block usually compare with the maximum static friction force for the same surfaces?",
  ["Kinetic friction is usually slightly lower", "Kinetic friction is usually far higher than static", "They are always exactly equal in size",
   "Kinetic friction drops to zero once sliding starts"], 0,
  "Once surfaces slip, the friction force typically drops a little, which is why it takes more effort to start a heavy box moving "
  "than to keep it moving. The two are not equal in general, and sliding friction is not zero.")
q(2, M, S, "A block rests on an inclined plane. The coefficient of static friction is 0.5. At roughly what incline angle does the block begin to slip?",
  ["26.6°", "30.0°", "0.5°", "63.4°"], 0,
  "At the point of slipping, tan θ = μs, so θ = arctan 0.5 ≈ 26.6°. The mass does not matter. "
  "63.4° is the complementary angle (arctan 2), which would apply if the ratio were inverted.")
q(2, M, S, "In the simple Coulomb model of dry friction, how does the friction force depend on the contact area between the two surfaces?",
  ["It does not depend on the contact area, only on the normal force and the coefficient",
   "It is directly proportional to the contact area, so larger faces give more friction", "It is inversely proportional to the contact area, so larger faces give less friction",
   "It depends only on the speed of sliding and not on the load"], 0,
  "Coulomb friction is F = μ N: more contact area means the load is spread over more points, so the total friction is unchanged. "
  "That is why a brick has about the same friction on its large and small faces.")
q(2, M, S, "A car brakes with all wheels locked on a road where the friction coefficient is 0.8. It travels at 20 m/s. About how far does it skid before stopping? (g = 9.81 m/s²)",
  ["25.5 m", "51.0 m", "20.4 m", "12.7 m"], 0,
  "Deceleration = μ g = 7.85 m/s². From v² = 2 a d, d = v² / (2 μ g) = 400 / 15.7 ≈ 25.5 m. "
  "Leaving out the factor 2 doubles the distance, and halving it gives 12.7 m.",
  check=("20**2/(2*0.8*9.81)", 0.005))

# ---------------------------------------------------------------- stress and strain
S = "Stress and strain"
q(2, M, S, "A round steel rod of 10 mm diameter carries a tensile force of 7854 N. What is the tensile stress?",
  ["100 MPa", "25 MPa", "78.5 MPa", "400 MPa"], 0,
  "Area = π d² / 4 = π × 0.005² ≈ 7.854 × 10⁻⁵ m². Stress = F / A = 7854 / 7.854 × 10⁻⁵ = 100 × 10⁶ Pa = 100 MPa. "
  "Using the diameter as if it were the radius gives 25 MPa.",
  check=("7854/(pi*0.005**2)/1e6", 0.005))
q(2, M, S, "A 2 m long bar stretches by 1 mm under load. What is the strain?",
  ["0.0005", "0.5", "0.002", "2"], 0,
  "Strain = extension / original length = 0.001 m / 2 m = 0.0005. It is dimensionless. "
  "Multiplying instead of dividing gives 0.002, and leaving the units mixed gives 0.5 or 2.",
  check=("0.001/2", 0.005))
q(2, M, S, "Steel has a Young's modulus of 200 GPa. A steel bar is stressed to 150 MPa, within its elastic range. What strain does this cause?",
  ["0.00075", "0.0075", "0.075", "1333"], 0,
  "Hooke's law: strain = stress / E = 150 × 10⁶ / 200 × 10⁹ = 0.00075. "
  "1333 is E divided by stress, which is the inverted ratio, and the other values are decimal-place slips.",
  check=("150e6/200e9", 0.005))
q(2, M, S, "A material yields at 250 MPa. In service the working stress is 100 MPa. What is the factor of safety against yielding?",
  ["2.5", "0.4", "150", "25"], 0,
  "Factor of safety = yield strength / working stress = 250 / 100 = 2.5. A value below 1 (like 0.4) would mean the part "
  "has already failed, and 150 is just the difference between the two stresses.",
  check=("250/100", 0.005))
q(2, M, S, "A 12 mm diameter bolt in single shear carries a shear force of 5000 N. What is the average shear stress in the bolt?",
  ["44.2 MPa", "11.1 MPa", "34.7 MPa", "88.4 MPa"], 0,
  "Shear area = π d² / 4 = π × 0.006² ≈ 1.131 × 10⁻⁴ m². Stress = 5000 / 1.131 × 10⁻⁴ ≈ 44.2 MPa. "
  "88.4 MPa results from using only half the area, and 34.7 MPa comes from using d² instead of the circle's area.",
  check=("5000/(pi*0.006**2)/1e6", 0.005))

# ---------------------------------------------------------------- kinematics
S = "Kinematics: equations of motion"
q(2, M, S, "A car starts from rest and accelerates uniformly at 3 m/s² for 5 s. How far does it travel in that time?",
  ["37.5 m", "75 m", "15 m", "18.75 m"], 0,
  "With constant acceleration from rest, s = ½ a t² = 0.5 × 3 × 25 = 37.5 m. 15 m is the final speed, not a distance, "
  "and 75 m forgets the factor ½.",
  check=("0.5*3*5**2", 0.005))
q(2, M, S, "A stone is dropped from rest and falls 20 m. How long does the fall take, ignoring air resistance? (g = 9.81 m/s²)",
  ["2.02 s", "4.08 s", "1.43 s", "10.2 s"], 0,
  "From s = ½ g t², t = √(2 s / g) = √(40 / 9.81) ≈ 2.02 s. "
  "4.08 is the value before taking the square root, and 1.43 forgets the factor 2 inside the root.",
  check=("(2*20/9.81)**0.5", 0.005))
q(2, M, S, "A ball is thrown straight up at 20 m/s. What maximum height does it reach, ignoring air resistance? (g = 9.81 m/s²)",
  ["20.4 m", "40.7 m", "2.04 m", "10.2 m"], 0,
  "At the top the speed is zero, so v² = 2 g h and h = v² / (2 g) = 400 / 19.62 ≈ 20.4 m. "
  "40.7 m forgets the 2 in the denominator, and 2.04 m divides by 10 g by mistake.",
  check=("400/(2*9.81)", 0.005))
q(2, M, S, "A train travelling at 30 m/s brakes uniformly and stops in 300 m. What is its deceleration?",
  ["1.5 m/s²", "0.1 m/s²", "3.0 m/s²", "0.5 m/s²"], 0,
  "From v² = 2 a s, a = v² / (2 s) = 900 / 600 = 1.5 m/s². Without the factor 2 you would get 3.0 m/s², "
  "and 0.1 is simply the ratio of distance to speed, which is a time.",
  check=("30**2/(2*300)", 0.005))
q(2, M, S, "A vehicle drives 60 km at 30 km/h, then another 60 km at 60 km/h. What is its average speed for the whole 120 km?",
  ["40 km/h", "45 km/h", "50 km/h", "30 km/h"], 0,
  "Average speed is total distance over total time. The times are 2 h and 1 h, so 120 km / 3 h = 40 km/h. "
  "The simple mean of the two speeds (45 km/h) is wrong because more time is spent at the slower speed.",
  check=("120/3", 0.005))

# ---------------------------------------------------------------- work and energy
S = "Work, energy and conservation"
q(2, M, S, "A 1000 kg car travels at 20 m/s. What is its kinetic energy?",
  ["200 kJ", "400 kJ", "20 kJ", "2000 kJ"], 0,
  "Kinetic energy = ½ m v² = 0.5 × 1000 × 400 = 200 000 J = 200 kJ. Forgetting the ½ doubles the answer to 400 kJ, "
  "and speed is squared, not just multiplied.",
  check=("0.5*1000*20**2/1000", 0.005))
q(2, M, S, "How much gravitational potential energy does a 5 kg mass gain when it is lifted 8 m? (g = 9.81 m/s²)",
  ["392 J", "40 J", "78.5 J", "3.9 kJ"], 0,
  "Potential energy gain = m g h = 5 × 9.81 × 8 ≈ 392 J. 40 J forgets g, and 78.5 J forgets the mass.",
  check=("5*9.81*8", 0.005))
q(2, M, S, "A ball is dropped from a height of 5 m. Ignoring air resistance, what is its speed just before it hits the ground? (g = 9.81 m/s²)",
  ["9.9 m/s", "49 m/s", "4.95 m/s", "98 m/s"], 0,
  "Energy conservation gives ½ m v² = m g h, so v = √(2 g h) = √(98.1) ≈ 9.9 m/s. The mass cancels. "
  "49 m/s is g × h without the square root.",
  check=("(2*9.81*5)**0.5", 0.005))
q(2, M, S, "A 100 N force pulls a sled along the ground through a rope at 60° above the horizontal. The sled moves 10 m. How much work does the force do?",
  ["500 J", "1000 J", "866 J", "1732 J"], 0,
  "Work = F d cos θ = 100 × 10 × 0.5 = 500 J, because only the horizontal component of the pull acts along the motion. "
  "866 J would come from using sin 60° on the wrong component.",
  check=("100*10*0.5", 0.005))
q(2, M, S, "A motor takes in 1500 W of electrical power and delivers 1200 W of mechanical power. What is its efficiency?",
  ["80 %", "125 %", "20 %", "90 %"], 0,
  "Efficiency = useful output / input = 1200 / 1500 = 0.8, or 80 %. 125 % is the inverted ratio, which can never be right for a machine, "
  "and 20 % is the fraction lost as heat.",
  check=("1200/1500*100", 0.005))

# ---------------------------------------------------------------- momentum
S = "Momentum and impulse"
q(2, M, S, "A 2000 kg car moves at 15 m/s. What is its momentum?",
  ["30000 kg·m/s", "15000 kg·m/s", "133 kg·m/s", "300000 kg·m/s"], 0,
  "Momentum is mass × velocity: 2000 × 15 = 30 000 kg·m/s. 133 comes from dividing the mass by the speed.",
  check=("2000*15", 0.005))
q(2, M, S, "A 0.5 kg ball is struck so that its speed changes from 0 to 20 m/s in a contact time of 0.01 s. What is the average force on the ball?",
  ["1000 N", "10 N", "100 N", "10000 N"], 0,
  "Impulse = change in momentum: F Δt = m Δv = 0.5 × 20 = 10 N·s. So F = 10 / 0.01 = 1000 N. "
  "10 N is the impulse itself, which has not yet been divided by the contact time.",
  check=("0.5*20/0.01", 0.005))
q(2, M, S, "A 3 kg cart moving at 4 m/s hits a stationary 1 kg cart and they stick together. What is their common speed afterwards?",
  ["3 m/s", "4 m/s", "1 m/s", "2 m/s"], 0,
  "Momentum is conserved: 3 × 4 = (3 + 1) v, so v = 12 / 4 = 3 m/s. The speed is lower than 4 m/s because the same momentum "
  "now has to move more mass.",
  check=("3*4/(3+1)", 0.005))
q(2, M, S, "In a perfectly inelastic collision, where the two bodies stick together, what is conserved?",
  ["Momentum, but not kinetic energy", "Kinetic energy is conserved, but momentum is not conserved", "Both momentum and kinetic energy are conserved",
   "Neither momentum nor kinetic energy is conserved"], 0,
  "Momentum is conserved in every collision with no external force. In a perfectly inelastic collision the maximum amount of "
  "kinetic energy is converted into heat, sound and deformation, so kinetic energy is not conserved.")
q(2, M, S, "A rocket expels 50 kg of exhaust gas every second at a speed of 2000 m/s relative to the rocket. What thrust does this produce?",
  ["100 kN", "25 kN", "1 MN", "10 kN"], 0,
  "Thrust = mass flow rate × exhaust speed = 50 × 2000 = 100 000 N = 100 kN. This is the rate of change of momentum of the exhaust.",
  check=("50*2000/1000", 0.005))

# ---------------------------------------------------------------- fluids
S = "Fluid flow: continuity and Bernoulli"
q(2, M, S, "Water flows at 2 m/s in a 100 mm diameter pipe that narrows to 50 mm diameter. What is the speed in the narrow section?",
  ["8 m/s", "4 m/s", "1 m/s", "16 m/s"], 0,
  "Continuity: A1 v1 = A2 v2. Halving the diameter cuts the area to a quarter, so the speed rises four times: 2 × 4 = 8 m/s. "
  "4 m/s forgets that area depends on the square of the diameter.",
  check=("2*(100/50)**2", 0.005))
q(2, M, S, "Water flows at 3 m/s through a pipe with an inside diameter of 0.1 m. What is the volume flow rate?",
  ["23.6 L/s", "94.2 L/s", "30.0 L/s", "47.1 L/s"], 0,
  "Q = A v, with A = π d² / 4 = π × 0.05² = 7.85 × 10⁻³ m². Q = 7.85 × 10⁻³ × 3 = 0.0236 m³/s = 23.6 L/s. "
  "94.2 L/s comes from using the diameter as the radius.",
  check=("pi*0.05**2*3*1000", 0.005))
q(2, M, S, "Water in a horizontal pipe speeds up from 2 m/s to 8 m/s as the pipe narrows. By how much does the static pressure fall? (water density 1000 kg/m³)",
  ["30 kPa", "32 kPa", "60 kPa", "3 kPa"], 0,
  "Bernoulli for horizontal flow: Δp = ½ ρ (v2² − v1²) = 0.5 × 1000 × (64 − 4) = 30 000 Pa = 30 kPa. "
  "32 kPa forgets to subtract the starting speed term.",
  check=("0.5*1000*(8**2-2**2)/1000", 0.005))
q(2, M, S, "Water leaves a small hole at the bottom of an open tank, 3.2 m below the free surface. Neglecting losses, what is the exit speed? (g = 9.81 m/s²)",
  ["7.9 m/s", "3.96 m/s", "62.8 m/s", "31.4 m/s"], 0,
  "Torricelli's law: v = √(2 g h) = √(2 × 9.81 × 3.2) ≈ 7.9 m/s. "
  "62.8 and 31.4 are the values of 2 g h and g h before taking the square root.",
  check=("(2*9.81*3.2)**0.5", 0.005))
q(2, M, S, "Water (density 1000 kg/m³, viscosity 0.001 Pa·s) flows at 0.1 m/s in a 50 mm diameter pipe. What is the Reynolds number, Re = ρ v D / μ?",
  ["5000", "50", "500000", "0.05"], 0,
  "Re = 1000 × 0.1 × 0.05 / 0.001 = 5000. Pipe flow above roughly 4000 is turbulent, so this flow is turbulent even though the speed is low.",
  check=("1000*0.1*0.05/0.001", 0.005))

# ---------------------------------------------------------------- thermodynamics
S = "Thermodynamics: first law and ideal gas"
q(2, M, S, "What is the pressure of 2 mol of an ideal gas at 300 K in a 0.05 m³ container? (R = 8.314 J/(mol·K))",
  ["99.8 kPa", "49.9 kPa", "199.6 kPa", "8.3 kPa"], 0,
  "P = n R T / V = 2 × 8.314 × 300 / 0.05 ≈ 99 770 Pa ≈ 99.8 kPa. Forgetting the number of moles halves the answer.",
  check=("2*8.314*300/0.05/1000", 0.005))
q(2, M, S, "A gas absorbs 500 J of heat and does 200 J of work on its surroundings. What is the change in its internal energy?",
  ["300 J", "700 J", "100 J", "200 J"], 0,
  "First law: ΔU = Q − W = 500 − 200 = 300 J, using the convention that W is work done by the gas. 700 J adds the work instead of subtracting it.",
  check=("500-200", 0.005))
q(2, M, S, "An ideal gas expands in an isothermal process. What is true about its internal energy and the heat flow?",
  ["Internal energy is unchanged, so the heat absorbed equals the work done by the gas",
   "Internal energy rises, and no heat flows", "Internal energy falls, and no heat flows",
   "The gas does no work because the temperature is constant"], 0,
  "Internal energy of an ideal gas depends only on temperature, so it is unchanged when T is constant. The first law then gives Q = W: "
  "heat must flow in to pay for the work done as the gas expands.")
q(2, M, S, "A heat engine works between a hot reservoir at 600 K and a cold reservoir at 300 K. What is its maximum (Carnot) efficiency?",
  ["50 %", "100 %", "25 %", "200 %"], 0,
  "Carnot efficiency = 1 − Tc / Th = 1 − 300 / 600 = 0.5, or 50 %. Temperatures must be absolute (kelvin). "
  "No heat engine can reach 100 %.",
  check=("(1-300/600)*100", 0.005))
q(2, M, S, "How much heat is needed to warm 2 kg of water by 30 K? (specific heat of water 4186 J/(kg·K))",
  ["251 kJ", "502 kJ", "126 kJ", "8.4 kJ"], 0,
  "Q = m c ΔT = 2 × 4186 × 30 ≈ 251 160 J ≈ 251 kJ. 8.4 kJ comes from leaving out the temperature rise.",
  check=("2*4186*30/1000", 0.005))

# ---------------------------------------------------------------- heat transfer
S = "Heat transfer"
q(2, M, S, "A wall of area 10 m² and thickness 0.2 m has a thermal conductivity of 0.8 W/(m·K). The temperature difference across it is 20 K. How much heat flows through by conduction?",
  ["800 W", "32 W", "160 W", "8000 W"], 0,
  "Fourier's law: Q = k A ΔT / L = 0.8 × 10 × 20 / 0.2 = 800 W. Multiplying by the thickness instead of dividing gives 32 W, "
  "and leaving out the division gives 160 W.",
  check=("0.8*10*20/0.2", 0.005))
q(2, M, S, "A 2 m² surface at 40 K above the surrounding air has a convection coefficient of 25 W/(m²·K). How much heat does it lose by convection?",
  ["2000 W", "1000 W", "50 W", "200 W"], 0,
  "Newton's law of cooling: Q = h A ΔT = 25 × 2 × 40 = 2000 W.",
  check=("25*2*40", 0.005))
q(2, M, S, "A black surface (emissivity 1) of 1 m² is at 500 K. How much heat does it radiate? (σ = 5.67 × 10⁻⁸ W/(m²·K⁴))",
  ["3544 W", "150 W", "7088 W", "709 W"], 0,
  "Stefan-Boltzmann: Q = ε σ A T⁴ = 5.67 × 10⁻⁸ × 500⁴ ≈ 3544 W. Radiation needs absolute temperature: "
  "using 227 °C directly gives only about 150 W.",
  check=("5.67e-8*500**4", 0.005))
q(2, M, S, "A wall has two layers in series with thermal resistances of 0.5 and 1.5 m²·K/W. The temperature difference across the whole wall is 20 K. What is the heat flow per square metre?",
  ["10 W/m²", "40 W/m²", "13.3 W/m²", "2 W/m²"], 0,
  "Resistances in series add: 0.5 + 1.5 = 2 m²·K/W, so q = ΔT / R = 20 / 2 = 10 W/m². "
  "Using only one layer's resistance (40 or 13.3) ignores the other layer.",
  check=("20/(0.5+1.5)", 0.005))
q(2, M, S, "Why does a metal handle feel colder to the touch than a wooden one at the same room temperature?",
  ["Metal conducts heat away from the hand much faster", "Metal is actually at a lower temperature",
   "Wood produces its own heat", "Metal has a lower specific heat than any other material"], 0,
  "Both objects are at the same temperature. Metal has a high thermal conductivity, so it draws heat out of your skin quickly and feels cold. "
  "Wood is a poor conductor, so the skin surface stays warm.")

# ---------------------------------------------------------------- gears and belts
S = "Gears, belts and power transmission"
q(2, M, S, "A 20-tooth drive gear meshes with a 60-tooth driven gear. The drive gear turns at 900 rpm. What is the speed of the driven gear?",
  ["300 rpm", "2700 rpm", "900 rpm", "45 rpm"], 0,
  "Speeds are inversely proportional to tooth counts: 900 × 20 / 60 = 300 rpm. The larger gear turns more slowly.",
  check=("900*20/60", 0.005))
q(2, M, S, "In the same gear pair (20 teeth driving 60 teeth), the input torque is 10 N·m. Ignoring losses, what is the output torque?",
  ["30 N·m", "3.3 N·m", "10 N·m", "600 N·m"], 0,
  "A speed reduction multiplies torque by the same ratio: 10 × 60 / 20 = 30 N·m. Power (torque × speed) stays the same, "
  "so torque rises as speed falls.",
  check=("10*60/20", 0.005))
q(2, M, S, "A belt drive has a 100 mm driving pulley turning at 1500 rpm and a 250 mm driven pulley. What is the driven pulley speed, ignoring slip?",
  ["600 rpm", "3750 rpm", "1500 rpm", "240 rpm"], 0,
  "The belt moves at the same surface speed on both pulleys, so speed is inversely proportional to diameter: 1500 × 100 / 250 = 600 rpm.",
  check=("1500*100/250", 0.005))
q(2, M, S, "A shaft transmits 50 N·m of torque at 3000 rpm. What power is transmitted?",
  ["15.7 kW", "150 kW", "2.5 kW", "942 kW"], 0,
  "Convert speed first: 3000 rpm = 3000 × 2π / 60 ≈ 314 rad/s. Power = T ω = 50 × 314 ≈ 15 700 W = 15.7 kW. "
  "Using rpm directly, without converting to rad/s, gives a wrong answer by a large factor.",
  check=("50*3000*2*pi/60/1000", 0.005))
q(2, M, S, "A gear train has two stages, each with 95 % efficiency. What is the overall efficiency?",
  ["90.3 %", "95.0 %", "97.5 %", "85.0 %"], 0,
  "Efficiencies of stages in series multiply: 0.95 × 0.95 = 0.9025, about 90.3 %. Every extra stage loses a little more, "
  "so the total is always below that of a single stage.",
  check=("0.95*0.95*100", 0.005))

# ---------------------------------------------------------------- rotation
S = "Rotational motion"
q(2, M, S, "What is the moment of inertia of a solid disc of mass 4 kg and radius 0.5 m about its central axis?",
  ["0.5 kg·m²", "1.0 kg·m²", "2.0 kg·m²", "0.25 kg·m²"], 0,
  "For a solid disc I = ½ m r² = 0.5 × 4 × 0.25 = 0.5 kg·m². The value 1.0 is m r², which belongs to a thin ring with all its mass at the rim.",
  check=("0.5*4*0.5**2", 0.005))
q(2, M, S, "A net torque of 10 N·m acts on a flywheel with a moment of inertia of 2 kg·m². What is its angular acceleration?",
  ["5 rad/s²", "20 rad/s²", "0.2 rad/s²", "12 rad/s²"], 0,
  "The rotational form of Newton's second law is T = I α, so α = T / I = 10 / 2 = 5 rad/s².",
  check=("10/2", 0.005))
q(2, M, S, "A flywheel with a moment of inertia of 2 kg·m² spins at 10 rad/s. How much kinetic energy does it store?",
  ["100 J", "200 J", "20 J", "1000 J"], 0,
  "Rotational kinetic energy = ½ I ω² = 0.5 × 2 × 100 = 100 J. The angular speed is squared, so 20 J (I × ω) is wrong.",
  check=("0.5*2*10**2", 0.005))
q(2, M, S, "A 1000 kg car takes a curve of radius 50 m at 20 m/s. What centripetal force must the tyres provide?",
  ["8000 N", "400 N", "20000 N", "160000 N"], 0,
  "F = m v² / r = 1000 × 400 / 50 = 8000 N. The speed is squared, so doubling the speed would quadruple the required friction force.",
  check=("1000*20**2/50", 0.005))
q(2, M, S, "A car takes a flat curve of radius 40 m. The tyre friction coefficient is 0.6. What is the maximum speed before it skids? (g = 9.81 m/s²)",
  ["15.3 m/s", "235 m/s", "7.7 m/s", "24 m/s"], 0,
  "At the limit, friction supplies the centripetal force: μ m g = m v² / r, so v = √(μ g r) = √(0.6 × 9.81 × 40) ≈ 15.3 m/s. "
  "The mass cancels. 235 is the value before the square root.",
  check=("(0.6*9.81*40)**0.5", 0.005))
