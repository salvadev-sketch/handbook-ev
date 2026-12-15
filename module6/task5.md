# 6.21 Regenerative Braking Communication and Torque Coordination
An EV slows with two mechanisms. **Regenerative braking** runs the traction motor as a generator and returns energy to the battery. **Friction braking** turns kinetic energy into heat at the brakes. Both must be coordinated by the brake controller, VCU, inverter, BMS and ABS/ESC so that deceleration stays smooth, predictable and safe.
!regen Regenerative energy path. Schematic prepared for this handbook.
When the driver lifts off or brakes, negative motor torque may be requested. The inverter sets it by controlling phase currents; the energy goes to the DC bus and into the battery only if the battery can accept it.
|Module|Role in regeneration
|Brake ECU (here not the body control module)|Interprets pedal and braking demand
|VCU|Coordinates braking and torque requests
|BMS|Calculates allowable charging current and power
|Inverter|Controls negative motor torque
|ABS/ESC|Manages slip and stability
|Contactor system|Connects the HV system as conditions allow
Module integration varies; brake ECU and ABS/ESC are sometimes combined.
## 6.21.1 Brake inputs and signals
Redundant brake sensing may provide pedal position, travel or force, pressure, switch status, requested deceleration and regeneration and friction demands.
|Signal|From|Used by
|Pedal position, requested deceleration|Brake ECU|VCU
|Brake pressure|Brake ECU|VCU, ABS
|Regeneration torque request|VCU or brake controller|Inverter
|Actual motor torque|Inverter|VCU, brake controller
|Charge power and current limits|BMS|VCU
|Wheel speed|ABS/ESC|VCU, brake ECU
|ABS intervention|ABS/ESC|VCU, inverter
|Vehicle speed|Various|Braking coordination
|Blending status|Brake ECU or VCU|Related controllers
These may travel over several CAN or CAN FD networks and gateways.
## 6.21.2 Brake blending
Blending combines both systems to give the requested deceleration, ideally with a consistent pedal feel however much regeneration the battery can accept.
$$T_{friction}=T_{total}-T_{regen}
Where T_total = braking torque required at the driven wheels, T_regen = regenerative share, T_friction = friction share, all in Nm.
### Worked calculation
Given: the vehicle calculates 600 Nm required (for a 0.30 g request) and regeneration can supply 400 Nm.
$$T_{friction}=600-400=200\ \mathrm{Nm}
Interpretation: a simplified illustration. Real blending also depends on axle distribution, wheel speed, grip, hydraulic pressure, motor speed and control strategy.
## 6.21.3 Battery limits
The BMS limits charging power as well as discharging power.
|Condition|Effect on regeneration
|High state of charge|Reduced charging capability
|Low battery temperature|Reduced charge current
|High battery temperature|Charge power restricted
|Cell voltage near maximum|Reduced or disabled
|Cell imbalance|Possible restriction
|Battery fault|Reduced or disabled
|HV system fault|May be prohibited
For example, 350 Nm of regeneration may be requested while the BMS limit allows the VCU only 120 Nm; friction braking supplies what is still needed. Weak regeneration with a cold or nearly full battery can be normal.
## 6.21.4 ABS and ESC intervention
Negative torque on driven wheels can cause slip on slippery surfaces. A wheel-speed sensor shows excessive deceleration, ABS/ESC requests less regenerative torque from the VCU or inverter, and hydraulic ABS modulates friction pressure as needed. A sudden drop in regeneration on a slippery road may therefore be intentional. Compare wheel speeds, ABS and traction status, torque command, actual torque and brake pressure.
## 6.21.5 Live data
|Parameter|Example reading
|Vehicle speed|72 km/h
|Brake pedal position|38%
|Requested deceleration|1.8 m/s²
|Regeneration torque request|−160 Nm
|Actual motor torque|−152 Nm
|Battery charge power limit|28 kW
|Battery temperature|11 °C
|ABS intervention|No
|Friction brake pressure|Moderate
|Blending status|Active
The pedal is recognised, the motor follows the request, the BMS is limiting charge power and friction braking supplements. A 28 kW limit does not necessarily mean a defective battery; find why it is active.
## 6.21.6 Faults
|Fault|Symptoms|Possible causes
|Brake pedal signal not received|No or inconsistent regeneration, brake DTCs|Sensor circuit, connector, supply, network, plausibility
|BMS charge limit message missing|Regeneration disabled or restricted|CAN, BMS, gateway, counter or CRC, supply
|Actual torque does not follow request|Weak regeneration, more friction braking|Inverter limit, speed, HV voltage, thermal, invalid command or feedback
|ABS/ESC intervention stays active|Regeneration restricted, odd blending|Wheel-speed fault or implausibility, ABS fault, communication, misread status
## 6.21.7 Procedure and case
+ Define whether regeneration is weak, absent, intermittent or inconsistent.
+ Scan VCU, BMS, inverter, ABS/ESC and brake ECU.
+ Verify pedal, pressure and redundant sensor agreement.
+ Check charge limits, cell voltages, state of charge and temperature.
+ Compare requested, commanded and actual torque, then ABS status.
+ Diagnose missing or invalid signals by OEM procedure and verify the repair.
> Brake faults are safety critical. Never road-test a suspected braking defect unless the vehicle is confirmed safe and the workshop procedure allows it.
### Simulated case: regeneration much weaker
Request −180 Nm, actual −65 Nm, charge limit 9 kW, battery 4 °C, state of charge 91%, 60 km/h, brake input and CAN normal, no ABS intervention. Cold and a high state of charge can both restrict charging. Read the BMS limit reason and confirm that VCU and inverter respond correctly to it.
# 6.22 Vehicle, Wheel and Motor Speed Correlation
Modules share several speeds: each wheel, vehicle reference speed, motor speed, transmission input and output speed, calculated speed and sometimes GPS speed. They need not be identical and must be correlated through gear ratio, wheel circumference, slip and processing. A discrepancy may come from a sensor, wiring, communication, calculation, real slip or calibration.
## 6.22.1 Wheel speed sensors
Wheel speeds serve ABS, traction and stability control, reference speed, regeneration, torque intervention and driver assistance. Most modern sensors are active Hall or magnetoresistive types reading a magnetic encoder, with digital, current-modulated or protocol outputs (see 6.2).
$$n=\frac{f}{N}\qquad RPM=n\times 60
Where n = wheel speed (rev/s), f = signal frequency (Hz), N = detected features per revolution. Some sensors count or decode differently.
### Worked calculation
Given: 48 features, wheel at 10 rev/s, then convert back to rpm.
$$f=48\times 10=480\ \mathrm{Hz}
$$RPM=\frac{480}{48}\times 60=600
## 6.22.2 Vehicle speed
$$v=\frac{n_{wheel}\times C}{60}\qquad v_{km/h}=v\times 3.6
Where v = speed (m/s), n_wheel = wheel speed (rpm), C = effective rolling circumference (m), v_km/h = speed in km/h.
### Worked calculation
Given: 600 rpm, C = 2.10 m.
$$v=\frac{600\times 2.10}{60}=21\ \mathrm{m/s}
$$21\times 3.6=75.6\ \mathrm{km/h}
Interpretation: theoretical speed without significant slip.
## 6.22.3 Four wheels and reference speed
Speeds of 72, 72, 71 and 72 km/h are consistent with straight driving. A rear-right reading of 9 km/h against 72 km/h is suspect: sensor, encoder ring, air gap, wheel bearing, wiring, connector, dropout or real slip. Establish whether the wheel or only the signal is different.
The **reference speed** is an estimate, not necessarily the four-wheel average. ABS/ESC may use wheel speeds and accelerations, yaw rate, longitudinal acceleration, steering angle and slip. In a left turn the right wheels travel farther and may read higher.
## 6.22.4 Motor and wheel speed
$$n_{wheel}=\frac{n_{motor}}{i}
Where n_motor = motor speed (rpm) and i = reduction ratio.
### Worked calculation
Given: 9,000 rpm, ratio 9:1, C = 2.10 m.
$$n_{wheel}=\frac{9000}{9}=1000\ \mathrm{rpm}
$$v=\frac{1000\times 2.10}{60}\times 3.6=126\ \mathrm{km/h}
Interpretation: assumes no slip and that the ratio applies directly. If motor speed rises without the expected vehicle speed, consider the signal, slip, drivetrain, reduction gear, ratio data, sensor or communication.
## 6.22.5 Distribution and plausibility
Typically wheel sensors feed ABS/ESC, which derives slip and reference speed; the network passes these to VCU, cluster, inverter and ADAS controllers. Architectures vary.
|Comparison|Expected
|Wheel and vehicle speed|Close in straight driving
|Motor and wheel speed|Match the reduction ratio
|Left and right wheels|Reasonable for road and corner
|Speed and acceleration|Physically plausible change
|Speed and transmission state|Consistent
|Speed with yaw and steering|Reasonable in corners
80 km/h with 0 rpm motor speed, READY and 100 Nm motor torque may be inconsistent: a missing signal, wrong parameter, scan interpretation, inverter communication, special mode or a real fault. Verify the signal source first.
|Fault|Symptoms|Direction
|Open circuit|Zero or missing speed|Wiring, sensor, connector
|Short circuit|Invalid signal, DTC|Circuit and sensor tests
|Encoder ring damage|Erratic or periodic dropout|Encoder and bearing
|Contamination or damage|Wrong speed|Sensor and target
|Electrical noise|Unstable signal|Oscilloscope and wiring
|CAN loss|No speed data|Network and gateway
|Wrong tyre size|Speed discrepancy|Circumference and configuration
|Mechanical slip|Real difference|Traction and road conditions
## 6.22.6 Procedure and case
Define the affected function, scan the related modules, compare all four wheels stationary and moving, calculate the expected motor relationship, locate the abnormal source, test the circuit by OEM procedure and verify.
### Simulated case: one wheel disagrees
ABS lamp and occasional weak regeneration. Wheels read 54, 54, 53 and **11** km/h (rear right), reference 53 km/h, motor 3,860 rpm, ABS intervening intermittently, CAN normal. ABS may be rejecting the bad signal, and its intervention may make the VCU reduce regeneration. Inspect the rear-right circuit, encoder, bearing, connector, harness and installation.
# 6.23 Sensor Validation, Redundancy and Plausibility
A controller does not blindly trust a voltage, frequency or message. It asks whether the data is electrically valid, in range, physically realistic, consistent with other data and the operating state, and reliable enough to use.
|Level|Question and examples
|1. Electrical|Voltage too high or low, open, short, stuck
|2. Range|Battery at 250 °C, pedal at 145%
|3. Plausibility|80 km/h with all wheels at 0; brake applied with resting pressure; charging current when none is expected
Passing one level does not guarantee the next. A coolant sensor may give a normal 2.45 V and report 20 °C while the coolant is at 95 °C: drift, wrong characteristic, poor thermal contact, wrong position, reference problem or wrong conversion table.
> A sensor signal can be electrically healthy and still be diagnostically wrong.
## 6.23.1 Redundancy and channel correlation
|Pedal (illustrative)|Channel A|Channel B
|Released|0.50 V|0.25 V
|50%|2.50 V|1.25 V
|100%|4.50 V|2.25 V
$$V_{B}=0.5\times V_{A}
Where V_A and V_B = channel voltages (V) in this example only.
### Worked calculation
Given: V_A = 3.0 V.
$$V_{B}=0.5\times 3.0=1.5\ \mathrm{V}
Interpretation: 1.48 V correlates closely; 2.8 V does not and may set a correlation fault and limit torque. Real pedals may use other slopes, offsets, inverse outputs or digital interfaces. Redundancy detects faults and supports a safety response; it does not mean the vehicle carries on normally with one channel.
## 6.23.2 Cross-sensor checks
|Signal|Correlated with|Detects
|Pack voltage|Cell voltages|Measurement disagreement
|Battery current|Power and voltage|Power behaviour
|Battery temperature|Cooling state and load|Abnormal thermal behaviour
|Motor speed|Wheel speed and ratio|Speed discrepancy
|Motor torque|Current and conditions|Torque production
|Accelerator pedal|Torque request|Pedal disagreement
|Brake pedal|Pressure and deceleration|Braking inconsistency
|Wheel speed|Reference speed|Wheel sensor fault
A motor temperature of 18 °C after 20 minutes of high load, with inverter at 68 °C and coolant at 65 °C, is suspicious but not proof: cooling layout, placement and thermal mass differ. Check the signal, trends, OEM logic, connectors and cooling system.
### Worked calculation: pack voltage
Given: 96 series cells, average 3.75 V.
$$V_{pack}=96\times 3.75=360\ \mathrm{V}
Where V_pack = pack voltage estimated from the cells (V). If cells sum to 330 V while 360 V is measured, investigate cell monitoring, pack sensing, data communication, configured cell count, timing and scan interpretation. Tolerance comes from OEM information.
## 6.23.3 Valid message, implausible value
Communication checks cover CRC or checksum, alive counter, timeout and format. Plausibility checks cover range, rate, cross-sensor and state. A message every 10 ms with correct counter and CRC can still say 250 km/h while all wheels read 0.
|Method|Checks
|Threshold|Value inside limits
|Rate of change|Credible speed of change
|Channel comparison|Redundant channels
|Cross-sensor|Related sensors
|Operating state|Value suits the state, e.g. torque request with inverter not enabled
|Model based|Measured against predicted, e.g. motor speed from wheel speed and ratio
## 6.23.4 Rate of change
$$\frac{dx}{dt}\approx\frac{x[n]-x[n-1]}{\Delta t}
Where x[n] = present sample, x[n−1] = previous sample, Δt = time between them (s).
### Worked calculation
Given: battery temperature 29 °C at 0 s, 29.2 at 1 s, 29.1 at 2 s, 92 at 3 s.
$$\frac{92-29.1}{1}=62.9\ \mathrm{^{\circ}C/s}
Interpretation: not credible as real heating in most conditions; suspect connection, short or open, sensor, interference or conversion. A second example, 30 °C to 42 °C in 2 s, is 6 °C/s and may also trigger checks, or may be a real thermal event.
## 6.23.5 Case and workflow
### Simulated case: pedal channels disagree
Limited acceleration. Channel A 72%, channel B 31%, torque restricted, CAN normal, plausibility failed. The network works; the values do not agree. Check pedal assembly, channel outputs, supply and ground, terminals, wiring and OEM correlation limits during a controlled pedal sweep.
**Workflow:** read DTCs and freeze frames; identify the related signals; prove supply, ground, signal and wiring; check range and behaviour (jumps, dropouts, frozen values); compare correlated data; separate sensor, wiring, mechanical, communication, calibration and ECU causes; verify.
# 6.24 Signal Noise, Filtering, Drift and Accuracy
A working sensor is not necessarily stable or accurate. Signals carry noise, interference, drift, offset, spikes and ground disturbance, so ECUs condition, filter, calibrate and monitor them.
## 6.24.1 Noise
A steady 2.50 V temperature signal may arrive as 2.47, 2.53, 2.49, 2.56 and 2.44 V. A real temperature rise is gradual (25, 26, 27, 28 °C); noise jumps (25.0, 25.8, 24.4, 25.6, 24.9 °C).
|Noise source|Mechanism
|Inverter, PWM circuits|Fast voltage and current transitions
|DC-DC converter|Switching noise coupling
|Electromagnetic fields|Inductive or capacitive coupling
|Poor grounding|Moving ground reference
|Damaged shielding or bad routing|More pickup from power wiring
|Connector resistance, poor contact|Unstable or intermittent signal
Noisy current data can disturb power calculation, torque estimation, motor and charging control, thermal management and fault detection.
## 6.24.2 Filter types
|Filter|Function and use
|Low-pass|Reduces high-frequency noise: temperature and sensor signals
|High-pass|Reduces DC and slow components: specialised processing
|Band-pass|Passes one band: communication and analysis
|Notch|Suppresses one frequency: targeted interference
|Moving average, IIR or FIR|Software filtering in the ECU
A filter improves stability but adds delay and may hide real fast changes. A higher cutoff responds faster and smooths less; a lower cutoff smooths more and responds slower. A thermal signal tolerates heavy smoothing; motor current does not.
## 6.24.3 RC low-pass filter
$$f_{c}=\frac{1}{2\pi RC}
Where f_c = cutoff frequency (Hz), R = resistance (Ω), C = capacitance (F).
### Worked calculation
Given: R = 1,000 Ω, C = 10 µF = 10 × 10⁻⁶ F.
$$f_{c}=\frac{1}{2\pi\times 1000\times 10\times 10^{-6}}\approx 15.9\ \mathrm{Hz}
Interpretation: at f_c a first-order filter passes about 70.7% of the passband amplitude (−3 dB); attenuation grows progressively above it.
## 6.24.4 Moving-average filter
$$y[n]=\frac{1}{N}\sum_{k=0}^{N-1}x[n-k]
Where y[n] = output, x = input samples, N = number of samples averaged.
### Worked calculations
Five current samples 20, 22, 19, 21 and 48 A, with a possible spike:
$$y=\frac{20+22+19+21+48}{5}=26\ \mathrm{A}
Four samples 10, 12, 8 and 14 A:
$$y=\frac{10+12+8+14}{4}=11\ \mathrm{A}
Interpretation: simple and smooth, but delayed, and a genuine fast current rise can be hidden.
## 6.24.5 Exponential filter
It smooths without storing many samples.
$$y[n]=\alpha x[n]+(1-\alpha)y[n-1]
Where x[n] = new raw value, y[n] = new output, y[n−1] = previous output, α = coefficient from 0 to 1. Small α smooths more; large α responds faster.
### Worked calculation
Given: previous output 10 A, raw value steps to 20 A, α = 0.25.
$$y=0.25\times 20+0.75\times 10=12.5\ \mathrm{A}
Next sample, still 20 A:
$$y=0.25\times 20+0.75\times 12.5=14.375\ \mathrm{A}
!expfilter Exponential filter with α = 0.25 approaching a 20 A step. Prepared for this handbook.
## 6.24.6 Drift, offset and gain errors
**Drift** is a gradual departure from the true value caused by ageing, thermal stress, moisture, chemicals, mechanical stress, reference degradation, material change or circuit resistance.
$$E=V_{measured}-V_{actual}\qquad E_{\%}=\frac{E}{V_{actual}}\times 100
Where E = error (V) and E_% = percentage error.
### Worked calculation
Given: actual bus 360 V, measured 368 V.
$$E=368-360=8\ \mathrm{V}
$$E_{\%}=\frac{8}{360}\times 100\approx 2.22\%
Interpretation: if outside the permitted accuracy it affects power calculation, bus monitoring, charging, inverter operation and diagnostic thresholds.
!errors Offset and gain errors compared with an ideal reading; exaggerated for clarity. Prepared for this handbook.
|Actual|Offset error (+5 V)|Gain error (+2%)
|100 V|105 V|102 V
|200 V|205 V|204 V
|300 V|305 V|306 V
Offset suggests looking at zero reference, bias, ground or calibration; gain suggests scaling, calibration, reference stability and conversion. These are possibilities, not conclusions.
## 6.24.7 EMI
Sources include inverter switching, PWM motor control, DC-DC converters, on-board chargers, HV cables, switching supplies and contactors. Noise couples **inductively** (changing current), **capacitively** (changing voltage), by **conduction** along shared paths or through **ground disturbance**.
|Symptom|Possible cause
|Fluctuation during acceleration|Switching interference or ground
|Fault only with inverter active|Condition-dependent noise
|Spikes on the oscilloscope|Coupling or switching
|Intermittent communication|Signal integrity or wiring
|Fault returns after harness repair|Routing, shielding, grounding, connector
Find the source, path and affected circuit instead of swapping sensors.
## 6.24.8 Measurement tools and case
|Tool|Shows|Consider
|Multimeter|Voltage, resistance, current|Accuracy, resolution, sampling
|Oscilloscope|Change over time|Bandwidth, probe ground, sampling
|Scan tool|ECU-interpreted data|Scaling, filtering, update rate
|Clamp meter|Current|Range, accuracy, position
|Temperature instrument|Physical temperature|Contact, calibration, response
A scan tool's steady 25.0 °C is a filtered, scaled and rounded value; an oscilloscope may show noise, spikes or dropouts beneath it.
### Simulated case: temperature jumps under acceleration
Battery temperature reads 31, 47, 29 then 52 °C at 180 A, while inverter and motor temperatures and CAN are normal; at 24 A it is stable at 31 °C. Reproduce, inspect harness and terminals near power cables, compare with a physical measurement, examine the signal and check reference and coupling. Verify under the original load.
> A smooth signal is not automatically a correct one: drift, calibration, ground or conversion faults can give stable wrong values.
# 6.25 Sampling, ADC Resolution and Data Acquisition
An ECU turns temperature, pressure, voltage, current, speed or torque into digital data: **data acquisition**.
!daq Signal acquisition chain. Schematic prepared for this handbook.
An analog signal varies continuously (sensor voltage, resolver sine and cosine); a digital value is discrete. Conversion has three stages: **sampling** at set instants, **quantisation** to the nearest level (the remainder is quantisation error) and **encoding** as a binary number.
!img:p2557_0 A 3-bit example: samples of a sine wave are rounded to eight quantisation levels. Real converters use far more levels. Its step label divides by 2^N; see the convention note in 6.25.1.
## 6.25.1 Resolution
An n-bit converter has 2ⁿ levels.
|Bits|Levels|Step at 5 V
|8|256|19.61 mV
|10|1,024|4.89 mV
|12|4,096|1.22 mV
|14|16,384|0.305 mV
|16|65,536|76.3 µV
$$\Delta V=\frac{V_{ref}}{2^{n}-1}
Where ΔV = voltage per code step, V_ref = reference voltage, n = number of bits. For 12 bits, 5/4095 ≈ 1.221 mV; 6.4.4 explains the 4096 convention. More bits do not guarantee accuracy: reference, noise, sensor, linearity, temperature and design also count.
$$\mathrm{Code}=\frac{V_{in}}{V_{ref}}\times(2^{n}-1)
### Worked calculation: temperature channel
Given: 2.80 V input, 5.00 V reference, 12 bits.
$$\mathrm{Code}=\frac{2.80}{5.00}\times 4095\approx 2293
Interpretation: the code is not yet a temperature. A lookup table, equation, linear scaling or polynomial applies the calibration; an NTC is nonlinear. An illustrative curve: 4.20 V at 0 °C, 3.00 V at 25 °C, 1.80 V at 50 °C, 0.90 V at 75 °C, 0.45 V at 100 °C.
## 6.25.2 Reference errors
### Worked calculation
Given: sensor 2.50 V; reference should be 5.00 V but is 4.80 V.
$$\frac{2.50}{5.00}\times 4095\approx 2048\qquad\frac{2.50}{4.80}\times 4095\approx 2133
Interpretation: the reading changes although the sensor does not. A shared reference fault can affect several sensors.
## 6.25.3 Sampling rate and aliasing
$$f_{s}=\frac{1}{T_{s}}
Where f_s = sampling frequency (Hz), T_s = time between samples (s). Sampling every 0.001 s gives 1,000 Hz. Likewise 10 Hz is 100 ms, 100 Hz is 10 ms, 500 Hz is 2 ms and 10,000 Hz is 100 µs.
$$f_{s}>2f_{max}
Where f_max = highest frequency in a band-limited signal (Hz). For 500 Hz the theoretical requirement is above 1,000 Hz; practical systems need margin and an analog anti-alias filter. **Aliasing** makes undersampled fast content appear as a false lower frequency, misleading ECUs and instruments about PWM, current ripple, switching noise, transients and oscillations.
|Signal (illustrative demand)|Processing need
|Cabin, coolant temperature|Slow
|Battery temperature|Slow to moderate
|Accelerator pedal|Moderate to fast
|Wheel speed|Fast event processing
|Phase current, PWM monitoring|Very fast
|Inverter protection|Extremely fast, may use hardware comparators
## 6.25.4 Multiplexed channels
One ADC often reads several channels through a multiplexer (battery and coolant temperature, pedal, bus voltage, pressure). Each switch needs **acquisition and settling time**. High source impedance, large capacitance or too short a time cause wrong values and crosstalk between channels.
## 6.25.5 Battery acquisition and scan data
Cell voltages pass through a cell-monitoring IC (analog front end) that filters, multiplexes and converts; the BMS microcontroller compares cells, detects faults and sets limits, and reports state of charge, state of health, limits and faults on the network. It also acquires pack current, temperatures, isolation status, contactor feedback and bus voltage.
Scan data has passed conversion, calibration, filtering, plausibility, averaging, scaling and transmission. An inverter showing 185 A at 10 Hz on the scan tool may control current far faster.
## 6.25.6 Simulated case: current spikes
Intermittent reduced power; pedal, motor speed, bus voltage and temperature normal; motor current shows spikes. Compare with an approved independent measurement, look for noise, missing samples, offset or an unstable reference, inspect supply, ground, wiring and shielding, and use a rated oscilloscope to separate real current from disturbance. Causes range from real overcurrent to sensor, reference, EMI, wiring, acquisition or calibration.
# 6.26 Digital Signal Processing and Real-Time Behaviour
After conversion the ECU removes noise, detects abnormal change, computes trends, estimates quantities and protects control from bad data: **digital signal processing**. Filter types and calculations are in 6.24.
Pump current samples of 8.1, 8.5, 7.9, 8.3, 8.0, 8.6 and 8.2 A may be processed to a steady 8.2 A. Processing improves usability, not the sensor's accuracy.
## 6.26.1 Filter delay
|Time|Actual|Filtered (illustrative)
|0 ms|50 °C|50 °C
|100 ms|80 °C|58 °C
|200 ms|80 °C|64 °C
|300 ms|80 °C|68 °C
|400 ms|80 °C|71 °C
|500 ms|80 °C|73 °C
Smoothing helps thermal control, but too much delay in overcurrent protection is dangerous, so safety protection often has a separate fast path.
## 6.26.2 Integration
$$Q=\int I(t)\,dt\qquad Q\approx\sum I_{k}\Delta t
Where Q = charge (C), I = current (A), I_k = current sample, Δt = sample interval (s); 1 Ah = 3,600 C.
### Worked calculation
Given: average 20 A charging for 30 minutes (0.5 h).
$$Q=20\times 0.5=10\ \mathrm{Ah}
Interpretation: the basis of BMS Coulomb counting, subject to correction, measurement error, calibration and limits. Rate of change, the opposite operation, is in 6.23.4.
## 6.26.3 Where it is used
|System|Processing
|BMS|Cell filtering, current integration, state-of-charge estimation
|VCU|Pedal filtering, torque request
|Inverter|Phase current, motor control, position
|ABS/ESC|Wheel speed, slip detection
|Thermal controller|Temperature filtering, flow calculation
|DC-DC converter|Regulation, ripple monitoring
|On-board charger|Charging current and voltage
The real-time loop repeats: acquire, convert, validate, filter, calculate, command, monitor. A coolant controller with battery 38 °C, coolant 34 °C, pump 1,800 rpm and target 30 °C raises pump speed, watches current, speed and temperature and flags an inadequate response. Control algorithms follow in 6.27.
## 6.26.4 Simulated case: unstable battery current
Unstable power and occasional weak acceleration without a permanent warning. Current reads 45, 120, 68, 140, 75 A while voltage, temperature and pedal are steady. Candidates: sensor interference, connector resistance, ground or reference, sensor, data decoding, processing or a real load change. Compare raw and processed values, check the signal and circuit, then the ECU processing.
> Do not probe exposed HV circuits with ordinary oscilloscope grounds or leads. Use OEM procedures, rated isolated instruments and HV safety controls.
