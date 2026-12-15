# 6.44 Oscilloscope Diagnostics and Waveform Analysis
A multimeter shows a voltage at one moment or its average. An **oscilloscope** shows how a signal changes over time. It reveals faults that ordinary voltage readings miss: sensor and actuator signals, PWM, CAN and LIN, ignition and injection signals, position sensors, electrical noise and intermittent faults. In EV diagnosis it is most useful on low-voltage control circuits and communication networks.
> Never connect an ordinary grounded oscilloscope probe to an HV traction circuit or inverter phase output. HV measurements need appropriately rated, isolated differential probes, an OEM-approved procedure and trained, authorised staff.
## 6.44.1 Reading the screen
The vertical axis is voltage and the horizontal axis is time. From the trace you can read minimum and maximum voltage, frequency, period, duty cycle, rise and fall time, noise and distortion.
|Control|Function
|Volts/div|Vertical voltage scale
|Time/div|Horizontal time scale
|Trigger level|Voltage at which capture begins
|Trigger slope|Rising or falling edge
|Channel|Input being measured
|Coupling|AC or DC
|Sample rate|Samples acquired per second
|Record length|Number of stored samples
Amplitude is the number of divisions multiplied by the scale. At 2 V/div, a trace 2.5 divisions high is 5 V.
$$V=2.5\times 2\ \mathrm{V}=5\ \mathrm{V}
## 6.44.2 Period, frequency and sampling
The period T is the time of one complete cycle, and the frequency f is its reciprocal. A wheel-speed or motor-position signal with a 2 ms period has a frequency of 500 Hz.
$$f=\frac{1}{T}=\frac{1}{0.002\ \mathrm{s}}=500\ \mathrm{Hz}
The scope samples the signal at discrete instants. The sampling frequency is the reciprocal of the sample interval. For a band-limited signal, the sampling frequency must exceed twice the highest signal frequency to avoid aliasing.
$$f_s=\frac{1}{T_s}\qquad f_s>2f_{max}
In practice, short transients and edge details need a much higher rate. The analogue bandwidth of the scope, the probe and the acquisition settings also matter.
## 6.44.3 Triggering
Without proper triggering a repetitive waveform drifts across the screen. A **trigger** tells the scope when to start displaying or storing.
|Trigger|Purpose
|Rising edge|Capture when voltage rises through a threshold
|Falling edge|Capture when voltage falls through a threshold
|Pulse width|Capture pulses that are too long or too short
|Glitch|Detect short unwanted pulses
|Pattern|Capture a defined digital pattern
|Timeout|Detect a missing transition or signal
An EV coolant pump that stops only occasionally may be suffering from a missing PWM pulse. A pulse-width trigger captures that pulse; watching the screen and hoping to see it does not.
## 6.44.4 PWM duty cycle
Pulse width modulation (PWM) drives coolant pumps, fans, low-voltage actuators and some motor-control interfaces. The duty cycle D is the ON time as a fraction of the period.
$$D=\frac{T_{ON}}{T}\times 100\%=\frac{6}{10}\times 100\%=60\%
!duty PWM signal with a 10 ms period and 6 ms ON time. Schematic prepared for this handbook.
> Duty cycle does not always equal actuator speed or power. The relationship depends on the actuator and its control strategy.
## 6.44.5 CAN levels and differential voltage
High-speed CAN uses two wires. In the illustrative levels below, the differential voltage V_diff is the CAN-H voltage (V_H) minus the CAN-L voltage (V_L), which in the dominant state is 3.5 V − 1.5 V = 2 V. Real levels depend on the transceiver, the network and the measurement conditions.
|State|CAN-H|CAN-L
|Recessive|about 2.5 V|about 2.5 V
|Dominant|about 3.5 V|about 1.5 V
$$V_{diff}=V_{H}-V_{L}=3.5-1.5=2\ \mathrm{V}
A waveform can show an open CAN-H or CAN-L, a short to ground or to battery, noise, reflections from an impedance mismatch and distorted edges. A basic scan-tool communication test cannot fully characterise these physical-layer faults.
## 6.44.6 Rise and fall time, coupling and channels
**Rise time** is the time to move from a defined low level to a defined high level, commonly between 10 % and 90 %. **Fall time** is the corresponding transition from 90 % to 10 %. Slow transitions can come from excessive capacitance, incorrect termination, weak output drivers, long or damaged wiring or probe loading. Very fast edges can also cause electromagnetic interference (see 6.49).
- **DC coupling** shows the AC and DC parts of the signal and is the normal starting point for sensors, because the actual voltage level matters.
- **AC coupling** blocks the DC component and shows variations around it. Use it for small variations or noise superimposed on a DC signal.
- **Several channels** let you compare two signals, for example the two channels of an accelerator pedal sensor. Check that both change smoothly, that one does not drop out and that noise affects only one. Do not assume the channels have identical voltages; the manufacturer defines their relationship.
## 6.44.7 Intermittent faults
Some faults last only milliseconds. A multimeter may show a stable-looking average and miss them. Single-shot acquisition, pre-trigger and post-trigger recording, long-duration logging, glitch detection and automatic capture help. A VCU that loses its sensor reference for 5 ms during vibration is invisible to a multimeter but visible to a correctly configured scope.
### Simulated case: coolant pump stops while driving
The warning is intermittent. The pump works when stationary and sometimes stops while driving. No permanent pump DTC is stored and the commanded duty on the scan tool looks normal.
+ Use the OEM diagram to identify supply, ground, control and feedback wires.
+ Confirm the isolation and measurement procedure. Never probe an HV circuit with ordinary scope equipment.
+ Connect the probe to the approved low-voltage PWM control circuit.
+ Set a trigger that captures a missing or abnormal pulse.
+ Compare control and feedback: does the ECU command stay present when the pump stops?
+ If PWM disappears, investigate the ECU command, wiring and enable conditions. If PWM stays correct but the pump stops, investigate supply, ground, motor condition and pump electronics. If supply voltage collapses, investigate the power circuit and connections.
+ Validate with the OEM test procedure.
> HV measurement rules: use isolated differential equipment; check its voltage, common-mode, bandwidth and CAT ratings; follow OEM isolation and PPE procedures; never defeat a protective earth to make a scope look isolated; only trained and authorised staff measure HV waveforms.
# 6.45 Sensor Diagnostics, Signal Correlation and Redundancy
A sensor can give an electrical signal that looks normal and still report a wrong physical value, so the ECU makes wrong decisions. An inaccurate battery temperature sensor, for example, makes the BMS calculate a wrong charge or discharge power limit. Verify three things: the sensor is connected correctly, its electrical output is accurate and its value agrees with related measurements. The third check is the most important.
## 6.45.1 Signal correlation
**Signal correlation** compares related signals to see whether they agree. The ECU does this continuously. An accelerator pedal normally has two independent channels. In the illustrative values below, APP2 is half of APP1; a correlation fault appears if APP1 rises while APP2 stays constant.
|Pedal position|APP1|APP2
|0 %|0.5 V|0.25 V
|25 %|1.5 V|0.75 V
|50 %|2.5 V|1.25 V
|75 %|3.5 V|1.75 V
|100 %|4.5 V|2.25 V
$$APP2=0.5\times APP1
> These values are illustrative. Real APP sensors may use inverse or differently scaled signals. The relationship is defined by the manufacturer.
## 6.45.2 Electrical and physical plausibility
**Electrical plausibility** asks whether the signal lies in its expected electrical range: a 5 V-reference sensor giving 2.5 V may be plausible. **Physical plausibility** asks whether the value makes sense for the real condition: a vehicle parked overnight in the cold whose battery sensor reports 85 °C is electrically valid but physically suspicious. Not every wrong reading sets an electrical DTC.
|Sensor DTC type|Meaning
|Circuit low / high|Signal voltage below or above the expected range
|Circuit malfunction|Electrical behaviour abnormal
|Reference voltage fault|Problem with the reference supply
|Sensor ground fault|Return circuit abnormal
|Intermittent|Signal unstable or temporarily abnormal
|Range|Signal outside the permitted limits
|Performance|Signal present but not behaving as expected
|Plausibility|Signal conflicts with another measurement
A DTC that names a sensor does not prove the sensor has failed. The fault may lie in the wiring, supply, ground, connector, control circuit or the ECU.
## 6.45.3 Redundancy
Redundancy uses more than one channel to monitor the same or related conditions.
|Architecture|Description
|Dual channel|Two independent signal channels
|Triple channel|Three channels, for better fault detection
|Diverse redundancy|Different sensor technologies measure the same condition
|Sensor plus model|Physical sensor checked against an ECU-estimated value
A traction motor commonly uses a resolver for rotor position. The inverter uses it to control stator current and torque. If position data become unreliable, motor control may become unstable, so the controller compares position with estimated speed and other feedback.
## 6.45.4 Substitution testing
Sensor substitution decides whether a suspect sensor is responsible, but it must be done correctly.
- **Known-good sensor:** fit an identical, verified sensor of the correct part number, then compare live data, signal stability, DTC status and system operation.
- **Controlled signal simulation:** use an OEM-approved simulator or test equipment to generate a specified input. Never inject an arbitrary voltage into an ECU input; confirm the circuit type, permitted range and OEM procedure first.
- **Independent instrument:** compare the reading with a calibrated external instrument, such as a contact temperature probe, an approved pressure gauge or an independent speed reference. This is often the safest first approach.
## 6.45.5 NTC thermistor diagnosis
A common battery temperature sensor is an **NTC** (negative temperature coefficient) thermistor: resistance falls as temperature rises. The figures below are examples, not a thermistor specification. Always use the specified resistance-temperature table.
|Temperature|Resistance
|0 °C|10 kΩ
|25 °C|5 kΩ
|50 °C|2.5 kΩ
|75 °C|1.3 kΩ
If a cold battery produces an extremely high temperature reading, possible causes are wrong thermistor resistance, damaged wiring, connector corrosion, a short circuit, a wrong pull-up reference, an ECU analogue input fault or wrong calibration or scaling.
## 6.45.6 Response time and cross-sensor checks
A sensor does not respond instantly. Response depends on construction, thermal mass, mechanical inertia, electrical filtering, ECU sampling and software filtering. A battery temperature sensor naturally responds more slowly than an electronic current sensor. Distinguish a genuinely slow sensor, normal physical delay, excessive ECU filtering, a damaged sensor and communication delay. Replacing a sensor because its value changes slowly can give a wrong diagnosis.
|System|Signals compared
|Battery|Cell voltage, pack current, temperature
|Traction motor|Resolver position, motor speed, phase current
|Braking|Brake pressure, wheel speed, motor torque
|Thermal|Coolant temperature, pump command, flow feedback
|Accelerator|APP1, APP2, torque request
The ECU does not only ask whether a signal is in range; it asks whether it agrees with the rest of the system. A resolver with intermittent dropouts at 2,500 rpm and a temporarily restricted inverter torque calls for checks of excitation and output signals, connector condition and shielding, continuity per the OEM procedure, waveform quality, speed and position correlation, inverter supply and ground stability and stored DTCs with freeze-frame data.
## 6.45.7 Sensor diagnostic workflow
+ Identify the sensor: circuit, pinout, operating principle and OEM specifications.
+ Read the data: DTCs, freeze-frame and live data.
+ Verify the physical condition against the reported value.
+ Test electrical integrity: supply, ground, signal, connectors and wiring.
+ Compare correlated signals and redundant channels.
+ Use approved substitution if necessary.
+ Confirm the root cause and verify the repair under the original fault conditions.
### Simulated case: battery temperature sensors disagree
Charging power is restricted although the battery seems to be at a normal temperature.
|Parameter|Reading
|Battery temperature sensor 1|26 °C
|Battery temperature sensor 2|27 °C
|Battery temperature sensor 3|84 °C
|Coolant inlet temperature|25 °C
|Coolant outlet temperature|26 °C
Sensor 3 differs strongly from the others. It may be defective, its wiring may have high resistance or a short, its connector terminals may be damaged, its reference or ground may be unstable, or there may be a genuine localised hot spot. Do not replace the sensor immediately. First establish whether a hot spot is real, using approved methods and OEM procedures. If the battery is at a normal temperature but the sensor output is wrong, inspect the sensor and its circuit against the specification. If the temperature really is elevated, investigate battery thermal management and follow the HV safety procedure.
> Never bypass a battery temperature sensor or defeat BMS thermal protection to restore charging power.
# 6.46 Actuator Diagnostics, Driver Circuits and Feedback
A sensor gives information to an ECU. An **actuator** receives a command and produces a physical action. The VCU, BMS, inverter and thermal controllers all depend on actuators to carry out their commands.
|Actuator|Function
|Electric coolant pump|Circulates coolant
|Cooling fan|Moves air through heat exchangers
|Electronic coolant valve|Controls coolant flow
|HV contactor|Connects or disconnects HV circuits
|Electronic expansion valve|Controls refrigerant flow
|Electric compressor|Compresses refrigerant
|Electronic throttle actuator|Controls throttle position
|Brake actuator|Produces controlled braking force
An ECU command does not guarantee that the actuator operated. That distinction is central to actuator diagnosis.
## 6.46.1 Output stages and current
The **output stage** (driver circuit) switches the current to the actuator. It may use MOSFETs, IGBTs, smart high-side switches, low-side switches, H-bridge drivers or dedicated motor-driver ICs. Low-side and high-side arrangements are explained earlier in this module; the actual topology depends on the vehicle.
For a simple resistive load, current follows Ohm's law: a 12 V supply across 6 Ω gives 2 A.
$$I=\frac{V}{R}=\frac{12}{6}=2\ \mathrm{A}
This is only an estimate. Motors and solenoids are inductive, so their current changes over time. A motor draws extra current at start-up because it has little back EMF; as it accelerates, back EMF rises and current normally falls. Current waveform analysis can reveal binding, excessive friction, open or shorted windings, poor connections and abnormal start-up.
For a PWM-controlled actuator the duty cycle is calculated as in 6.44.4: a 20 ms period with 10 ms ON gives 50 %. Depending on the design, duty influences motor speed, solenoid force, valve position, fan speed or pump output.
> Some actuators contain their own electronic controller. Their PWM command may then be a communication or speed-request signal rather than direct motor-power switching.
## 6.46.2 H-bridge
An **H-bridge** uses four electronic switches to control a DC motor's direction, speed and braking.
|Switching combination|Motor behaviour
|Upper-left + lower-right|Rotation direction A
|Upper-right + lower-left|Rotation direction B
|All switches OFF|Coasting, depending on design
|Braking combination|Electrical braking, depending on topology
!hbridge H-bridge motor driver. Schematic prepared for this handbook.
**Shoot-through** occurs when the upper and lower switches of the same leg conduct together, almost shorting the supply. Drivers prevent it with **dead time**.
## 6.46.3 Feedback monitoring
Advanced actuators are monitored for the result, not only the command. The ECU calculates the required output, sends the command, the actuator operates, a feedback sensor reports the real position or condition, and the ECU compares commanded and actual values. This is closed-loop control.
|Electronic coolant valve|Reading
|Commanded position|70 %
|Actual position|25 %
|Difference|45 percentage points
If the difference exceeds calibrated limits for the calibrated time, the ECU may set a position-correlation fault. Causes include a stuck valve, motor failure, a damaged position sensor, a driver failure, a wiring fault or insufficient supply voltage.
## 6.46.4 Smart drivers and protection
Smart power switches may include overcurrent protection, thermal shutdown, short-circuit and open-load detection, undervoltage and overvoltage protection and diagnostic feedback. A shorted actuator may make the driver switch the output off and the ECU store a DTC. A technician must distinguish a defective actuator from a driver that has correctly shut down because of an external fault.
## 6.46.5 Current waveforms
|Waveform behaviour|Possible interpretation
|No current|Open circuit, no command or disabled driver
|Excessive current|Short circuit, binding or overload
|Unstable current|Intermittent connection or mechanical problem
|High start-up current that never decreases|Motor not accelerating, or excessive load
|Normal current, no movement|Mechanical coupling or mechanism failure
|Repeated current shutdown|Driver protection or supply instability
These are clues, not conclusions. Compare with the OEM waveform or specification where available.
## 6.46.6 Three areas of output-stage diagnosis
Separate the fault into **A, ECU command** (is the ECU requesting operation?), **B, electrical output** (does the driver produce the correct voltage and current?) and **C, actuator response** (does it move as commanded?).
|Observation|Likely investigation
|No command|Enable conditions, ECU logic, DTC inhibition
|Command present, no output|Driver stage, ECU supply, wiring
|Output present, no current|Open circuit or disconnected load
|Excessive current|Short circuit, overload, binding
|Current normal, no movement|Mechanical failure or internal actuator problem
|Movement incorrect|Feedback circuit, calibration or obstruction
## 6.46.7 Contactor drivers
The BMS or battery controller commands the coils of the HV contactors through a driver. The system may include positive and negative main contactors, a precharge contactor, a coil driver, auxiliary contact feedback and voltage monitoring. In the simplified sequence the controller checks the safety conditions, closes the precharge contactor, lets the DC-link voltage rise, verifies precharge completion, closes the main contactors in the OEM order and disconnects the precharge path. If the feedback does not confirm the commanded state, a contactor-performance fault may be set.
> Never energise contactor coils manually, bypass interlocks or probe HV contactor circuits without the OEM-approved isolation and test procedure. Coil-control diagnosis must be kept separate from HV power-contact diagnosis.
### Simulated case: coolant pump does not operate
The battery cooling warning is shown. The pump command is 75 %, the feedback 0 rpm, the coolant temperature 42 °C and the pump DTC is stored intermittently.
+ Verify that the ECU requests operation and all activation conditions are met.
+ Check the pump supply and ground under load, using the wiring diagram and approved method.
+ Inspect the PWM signal or communication command with a suitable scope.
+ Measure current with a suitable current clamp.
+ Interpret: no command means enable conditions or logic; command but no supply means fuse, relay, wiring or driver; supply and command but no current means an open motor winding or internal electronics; excessive current means seizure or overload; current but no flow means mechanical failure, an airlock or a blockage.
+ Verify actual coolant circulation, pump feedback and thermal performance with the manufacturer's procedure.
> Use the correct wiring diagram and OEM procedures. Never apply battery voltage directly to an ECU output pin without explicit manufacturer authorisation. Use current-limited test equipment where specified, observe polarity and flyback protection, and keep hands and tools away from rotating fans and pumps. Never bypass HV contactor controls or battery interlocks.
# 6.47 ECU Power Output Diagnostics and Dynamic Voltage Drop
An ECU may command an actuator correctly, yet the circuit may be unable to deliver the power under operating conditions. A circuit can show normal voltage with no load and still fail when current flows. Professional technicians therefore test dynamically.
An ECU output circuit must receive the instruction, deliver the power and monitor the output for abnormal conditions. The path contains the ECU supply, driver IC or transistor, output terminal, harness, load, ground return and diagnostic feedback. A fault anywhere in it can stop the actuator.
## 6.47.1 Static and dynamic testing
**Static testing** measures a circuit while the load is inactive. **Dynamic testing** measures it while the actuator operates. A corroded connection may look almost correct with no current and fail when the actuator draws current.
|Test condition|Result
|No load|12.5 V
|Actuator operating|9.2 V
|Difference|3.3 V
Measure voltage under the conditions in which the circuit is expected to work.
## 6.47.2 Voltage drop and heat
Voltage drop is the potential lost across resistance. A 5 A actuator with a damaged connector adding 0.4 Ω loses 2 V, so the actuator receives less voltage than intended. The same connector also heats.
$$V=I\times R=5\times 0.4=2\ \mathrm{V}
$$P=I^{2}R=5^{2}\times 0.4=10\ \mathrm{W}
A small unwanted resistance can create a serious thermal problem.
## 6.47.3 Positive-side and ground-side tests
Measure the positive side between battery positive and the actuator's positive terminal, and the ground side between the actuator ground terminal and battery negative, with the actuator running (the ground-side test circuit is shown earlier in this module).
|Measurement|Result
|Positive-side drop|0.3 V
|Ground-side drop|1.8 V
|Total wiring drop|2.1 V
The ground side is far higher. Investigate ground terminal corrosion, loose fasteners, damaged ground wiring and poor ECU or chassis ground connections. These values are illustrative; always use the manufacturer's limits for that circuit.
## 6.47.4 Driver protection
|Protection|Function
|Overcurrent|Detects excessive output current
|Short circuit|Detects abnormal shorts
|Thermal|Prevents excessive driver temperature
|Open load|Detects a disconnected load
|Undervoltage lockout|Prevents operation below an acceptable supply voltage
|Overvoltage|Protects against excessive voltage
|Current limiting|Restricts output current
If an actuator seizes and draws excessive current, the driver switches off and the ECU may store an actuator-circuit overcurrent DTC. Establish whether the cause is the actuator, the wiring, a short circuit, a mechanical obstruction or the driver itself. Replacing the ECU without investigating the external circuit can damage the replacement.
## 6.47.5 Inductive loads
Relays, solenoids, contactors and motors store energy in a magnetic field. When current is interrupted rapidly, the field collapses and generates a voltage spike.
$$V=L\,\frac{di}{dt}
Here V is the induced voltage, L the inductance and di/dt the rate of current change. Protection includes flyback diodes, TVS diodes, active clamping, snubbers and driver-integrated protection. Do not add an ordinary flyback diode to an ECU-controlled circuit without checking the OEM circuit; it can alter switching behaviour or interfere with diagnostics.
## 6.47.6 High-side and low-side driver diagnosis
A **high-side driver** controls the positive supply. If a coolant valve does not operate while the ECU command is ON, the battery supply is 12.4 V, the output is 0 V and a short-circuit protection DTC is active, then the output wire may be shorted to ground, the actuator may have an internal short, the driver may have detected excessive current or the driver may have a supply or internal fault. Check the external circuit first, by the manufacturer's procedure.
A **low-side driver** controls the ground connection. When the transistor is ON the output approaches ground potential. When it is OFF the output may rise toward supply voltage through the actuator. An OFF-state voltage reading therefore does not necessarily show a short or a defective ECU. Understand the topology before interpreting the measurement.
## 6.47.7 Current and dynamic scope diagnosis
A current clamp measures current without opening the circuit. Observe the inrush current, the operating current, fluctuations, interruptions and the current during movement. An actuator at 12 V and 4 A draws 48 W; if the current rises to 9 A, investigate overload, binding, wrong supply conditions or an internal fault. Higher current does not automatically mean a short circuit.
$$P=V\times I=12\times 4=48\ \mathrm{W}
Monitoring ECU output voltage on one channel and actuator current on another shows whether the output switches correctly, current starts on activation, current becomes excessive, the driver shuts down or the supply collapses. This separates a driver fault from an external load fault.
### Simulated case: cooling fan switches off repeatedly
The fan starts normally and stops after about 15 s. The fan command is 80 %, the feedback intermittent, the ECU stored an output overcurrent DTC and the battery voltage is 12.5 V.
+ Verify that the ECU keeps requesting fan operation when the fan stops.
+ Inspect connectors, wiring, terminals and ground connections.
+ Measure start-up and operating current with a suitable clamp.
+ Measure positive and ground voltage drop while the fan runs.
+ Interpret. The fan current starts at 6 A, reaches 11 A after 10 s and the output then switches off, so the load is increasing abnormally: bearing friction, an obstruction, internal motor damage, a wrong fan assembly or a supply or driver abnormality.
+ Inspect the fan mechanically and compare the measurements with OEM specifications; after repair verify stable current, correct speed and no repeated protection events.
|Finding|Diagnostic direction
|Correct command, no output|ECU driver, supply or output wiring
|Output present, no load current|Open circuit or disconnected actuator
|Excessive voltage drop|High-resistance connection
|Excessive current|Overload, short or mechanical binding
|Driver thermal shutdown|Excessive temperature or load
|Output switches off repeatedly|Protection activation or intermittent fault
|Correct voltage and current, no movement|Mechanical or internal actuator failure
A scan-tool DTC identifies a detected condition, not necessarily the failed component.
# 6.48 Grounding, Shared Supplies and Multiple-ECU Faults
In modern EVs several ECUs share supply distribution, reference supplies and ground networks. One defective connection can cause several ECUs and sensors to fail at once.
## 6.48.1 Grounding architecture
Ground is a designed part of the electrical architecture, not simply a connection to the body.
|Ground type|Function
|Chassis ground|Vehicle body structure as return path
|Battery ground|Return connection to battery negative
|ECU ground|ECU electrical reference and return
|Sensor ground|Reference for sensor measurements
|Power ground|Carries relatively high operating current
|Signal ground|Low-noise reference for electronic signals
> Signal ground and power ground may be joined internally or externally according to the manufacturer's design. Never assume they can be joined at any convenient point.
A high-current actuator sharing an inadequate return path with sensitive sensor electronics can disturb sensor readings (ground offset and ground noise).
## 6.48.2 Ground offset
A ground connection has resistance and inductance. A resistance of 0.05 Ω carrying 8 A develops 0.4 V.
$$V=I\times R=8\times 0.05=0.4\ \mathrm{V}
If a sensor produces 2.5 V relative to its own ground and the ECU ground is 0.4 V above it, the ECU may interpret a different signal voltage, depending on the circuit. Results can be wrong sensor values, implausibility DTCs, unstable actuator operation, communication disturbances and intermittent ECU resets.
## 6.48.3 Shared 5 V reference
Many sensors take a regulated 5 V reference from an ECU. If one sensor or branch shorts, it can pull the shared reference down.
!sharedref Shared 5 V reference: one shorted branch disturbs every sensor on the line. Schematic prepared for this handbook.
|Condition|Reference voltage
|Normal|5.0 V
|Fault begins|3.2 V
|Severe short|0.8 V
These values are illustrative. Several sensors may report faults at once, yet the root cause can be one damaged wire.
+ Use the wiring diagram to identify which sensors share the reference.
+ Check for several sensor circuit faults stored at about the same time.
+ Measure the reference with a high-impedance digital multimeter and the OEM test procedure.
+ Find the disturbing branch by following the manufacturer's isolation procedure.
+ Inspect for damaged insulation, water intrusion, connector contamination, short circuits and incorrect earlier repairs.
+ After repair verify that the reference and all sensor signals are back in their specified ranges.
> Never disconnect sensors randomly while the circuit is powered. Follow OEM procedures to avoid damaging ECU inputs or generating misleading faults.
## 6.48.4 Shared supplies and brownout
|Controller|Possible shared supply dependency
|VCU|Low-voltage distribution
|BMS|Battery controller supply
|Thermal ECU|Auxiliary supply distribution
|Brake ECU|Protected low-voltage supply
|Gateway|Ignition or wake-up supply
The architecture differs between manufacturers. A poor connection at a common fuse box, relay, distribution connector or ground point can make several controllers lose power or reset. Symptoms are several warning lights together, several communication DTCs, ECUs disappearing from the diagnostic network, intermittent loss of READY and module resets during acceleration or when an auxiliary load starts.
A **brownout** occurs when the supply falls below an ECU's operating threshold. If a 12.5 V supply briefly falls to 7.5 V during a load event, the ECU may reset if it stays below its specified threshold for long enough. Exact thresholds and response times depend on the ECU. Consequences are communication loss, watchdog or reset events, temporary loss of actuator control, undervoltage DTCs and loss of READY authorisation. Brownout and reset behaviour are covered earlier in this module.
## 6.48.5 Ground drop across several ECUs
When several ECUs show similar symptoms, test their shared grounds. Identify the ECU ground terminal from the diagram, select the OEM-approved operating condition, connect the equipment as specified, activate the load and measure the voltage between the ECU ground and the specified battery-negative reference. Compare with manufacturer limits; there is no universal acceptable value. A 0.25 V ground drop at 5 A gives an estimated 0.05 Ω, a simplified figure, because the real circuit also contains other resistive and inductive elements.
$$R=\frac{V}{I}=\frac{0.25}{5}=0.05\ \Omega
## 6.48.6 Multiple-ECU fault correlation
If the VCU, BMS and thermal controller all report communication errors, do not replace three controllers. First establish whether they share a power supply, a ground point, a network, a wake-up signal or a gateway dependency.
|Observation|Possible common cause
|Several ECUs reset together|Shared supply or ground
|Several ECUs lose communication|Network segment, gateway or power supply
|Multiple sensors show low voltage|Shared reference fault
|Faults occur when a fan starts|Load-related supply or ground disturbance
|Only one ECU disappears|Local ECU supply, ground, connector or internal fault
The first fault in time is often more useful than the number of stored DTCs, but timestamp accuracy and logging delay must be considered. A scope monitoring ECU supply (trigger: supply below a chosen threshold) and ECU ground against the approved reference can show an interruption that occurs exactly when an auxiliary motor starts. Use automotive-rated equipment and never connect ordinary grounded probes to traction circuits.
### Simulated case: EV intermittently loses READY
The vehicle sometimes refuses to enter READY and several warnings appear together. The VCU stores a communication interruption, the BMS an undervoltage event, the thermal ECU a communication loss and the gateway an ECU timeout. Four ECUs reporting faults does not prove four defective ECUs.
+ Establish the fault timing from freeze-frame data, event records and reset histories.
+ Check the shared low-voltage supply and ground points in the wiring diagram.
+ Test under load while the vehicle repeats the sequence that reproduces the fault.
+ Inspect fuse-box terminals, ground connections and connectors.
+ If a brief voltage collapse appears at a common distribution connection when an auxiliary load activates, that is evidence of a supply-path problem, not of internal ECU defects.
+ Repair by the manufacturer's procedure and verify stable supply and ground, successful READY, normal communication and no recurrence.
|Fault pattern|First diagnostic priority
|Multiple sensor voltage faults|Shared 5 V reference and sensor ground
|Multiple ECU undervoltage faults|Shared low-voltage supply
|Multiple ECU resets|Power stability and common grounds
|Multiple communication losses|Network segment and ECU supply
|Faults only during high electrical load|Dynamic voltage-drop testing
|One ECU repeatedly resets|Local supply, ground and ECU integrity
Find the common electrical cause before replacing individual components.
# 6.49 EMI and Signal Integrity in EV Systems
An EV contains powerful switching systems next to sensitive electronics. The inverter switches large currents at high speed while sensors, ECUs and networks must stay reliable. **EMI** (electromagnetic interference) is unwanted electromagnetic energy that disturbs a system. It can affect sensor signals, CAN and LIN, analogue ECU inputs, resolver signals, low-voltage supplies, radio systems and motor-control electronics. Common EV sources are traction inverters, DC-DC converters, onboard chargers, HV switching circuits, motors, contactors, switching power supplies and poorly routed wiring. EMI need not damage a component; it may only disturb a signal.
|Term|Meaning
|EMI|Electromagnetic interference affecting a system
|EMC|Electromagnetic compatibility: operating correctly in its environment without creating unacceptable interference
An EV must not produce excessive emissions (EMI sent out) and must have sufficient immunity (EMS) to external disturbances. An ECU that works well in the workshop can still show sensor or communication problems under particular electrical disturbances.
## 6.49.1 Coupling mechanisms
!emipath Three ways interference reaches another circuit. Schematic prepared for this handbook.
- **Conducted interference:** noise travels along a shared conductor, for example noise on a 12 V supply, a disturbance on ECU ground, switching noise through a shared distribution connection or ripple from a DC-DC converter.
- **Capacitive coupling:** two conductors separated by insulation form an unintended capacitance. A rapidly changing voltage on one injects a disturbance into the other.
- **Inductive coupling:** a changing current creates a changing magnetic field that induces voltage in a nearby conductor. It matters near inverter phase conductors, motor cables and switching power circuits.
$$I=C\,\frac{dV}{dt}\qquad V=M\,\frac{di}{dt}
C is the mutual capacitance and M the mutual inductance. The faster the change, the greater the potential interference.
## 6.49.2 Why inverters are strong sources
Rapid switching produces high dv/dt, high di/dt, switching harmonics, common-mode currents and electromagnetic fields. The faster the edges, the more parasitic capacitance and inductance matter. Faster SiC (silicon carbide) switching reduces losses but makes EMC harder.
An intermittent sensor fault only during acceleration may therefore come from inverter switching disturbing the sensor or its wiring, not from a defective sensor.
## 6.49.3 Common-mode and differential-mode noise
|Characteristic|Differential mode|Common mode
|Disturbance|Between the conductors|Same direction on both conductors
|Main concern|Signal interpretation|Transceiver common-mode limits
|Typical mitigation|Balanced wiring, filtering|Shielding, grounding, common-mode filtering
Differential noise appears between CAN-H and CAN-L; common-mode noise shifts both relative to chassis. A differential receiver rejects only some common-mode noise, within the limits of the transceiver, wiring balance and noise amplitude.
## 6.49.4 Ground loops
A **ground loop** exists when a circuit has several ground paths that let unwanted current circulate. It can cause voltage differences, noise, sensor errors and communication disturbances. Clues: a fault that appears when another load operates, a signal that changes with the grounding arrangement, visible noise on a reference line and correlated disturbances on several sensors.
> Do not add, remove or relocate vehicle grounds experimentally without understanding the OEM grounding design. It can create new faults or safety issues.
## 6.49.5 Twisted pairs and shielding
- **Twisted pair:** twisting two conductors reduces the effective loop area and exposes both to similar external interference. CAN networks commonly use twisted pairs.
- **Shielding:** a conductive shield (copper braid, aluminium foil or conductive layers) controls electromagnetic coupling.
- **Shield termination** is part of the engineered system. A shield may be connected at one end, at both ends or through a specified arrangement. There is no universal one-end rule; follow the OEM wiring and EMC design.
## 6.49.6 Signal integrity
**Signal integrity** is how well a signal keeps its intended characteristics as it travels. Reflections, noise, attenuation, crosstalk, poor termination, excessive capacitance and connector damage distort it, giving overshoot, undershoot, ringing, slow edges or excessive noise. These can cause intermittent communication errors even when the average voltage looks normal.
High-speed CAN depends on reliable differential signalling. Poor twisted-pair condition, incorrect termination, damaged connectors, excessive branch length, EMI coupling, ground offset or shorts between conductors can disturb it. If errors occur only when motor torque increases, inspect the wiring and twisted pair, verify termination by the OEM procedure, capture CAN waveforms during the fault and check for correlated inverter or supply disturbances. The operating condition is a clue, not proof of the root cause.
## 6.49.7 Filtering
|Component|Function
|Capacitor|Provides a path for selected high-frequency components
|Inductor|Impedes changes in current and selected frequency components
|Common-mode choke|Attenuates common-mode currents
|Ferrite bead|Impedes high-frequency interference
|RC filter|Reduces unwanted signal-frequency components
A common-mode choke impedes common-mode current but passes the intended differential current with little impedance; its effectiveness depends on frequency, current and circuit design.
## 6.49.8 EMI diagnostic workflow
+ Reproduce the fault and identify the operating condition.
+ Determine which signals, ECUs or networks are affected.
+ Inspect wiring routing, shielding, twisting and connectors.
+ Check supply and ground stability under the same conditions.
+ Capture the affected signals with suitable scope equipment.
+ Compare them with known-good data or OEM specifications.
+ Identify the interference path and verify the repair.
Identify the coupling mechanism; do not just replace the component whose signal is disturbed.
### Simulated case: heavy acceleration causes sensor and communication faults
The EV is normal at rest and under light acceleration. Under heavy acceleration an intermittent sensor DTC and a communication error are stored and torque is briefly restricted; the fault disappears after slowing down.
+ Reproduce the fault under safe, controlled conditions and check whether sensitive wiring is damaged, badly routed or close to high-current switching conductors contrary to OEM design.
+ Capture the sensor signal and, where applicable, the communication signals, and see whether the fault coincides with a sensor voltage disturbance, a network waveform abnormality or a supply fluctuation.
+ Identify the mechanism: poor shield connection, damaged twisted pair, ground offset, conducted interference, connector damage, supply instability or a faulty sensor or ECU.
+ Verify that the original conditions no longer produce the symptom.
