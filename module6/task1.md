# 6.1 Automotive Electronic Systems Fundamentals
Modern vehicles are electronic control systems built around mechanical, electrical and software-controlled components. In EVs and hybrids, electronics control high-voltage battery management, motor torque, inverter switching, DC-DC conversion, charging, thermal management, ABS and stability control, steering, airbags, driver assistance and communication between control modules.
A vehicle can contain dozens of electronic control units (ECUs). Each has its own functions but works as part of an interconnected system.
## 6.1.1 The ECU and its operating cycle
An **Electronic Control Unit (ECU)** is an embedded electronic module that receives inputs, processes them according to programmed logic and controls outputs. It must do this reliably despite electrical, thermal, mechanical and electromagnetic disturbances.
|Stage|What happens
|1. Input|Sensor signals and network messages arrive
|2. Processing|Microcontroller and control software interpret them
|3. Decision|Control logic and calculations determine the response
|4. Output|Actuators and control commands act on the vehicle
### Example: battery cooling control
+ The battery temperature sensors send measurements to the Battery Management System (BMS), which reads the sensor voltage or digital data.
+ Software evaluates temperature against calibrated thresholds and calculates the cooling response.
+ The BMS requests cooling or coolant circulation from the thermal management controller.
+ The coolant pump or cooling valve operates and battery temperature begins to fall.
+ The BMS monitors the response and adjusts its command.
## 6.1.2 Open-loop and closed-loop control
|Open-loop control|Closed-loop control
|The controller commands an action without using feedback to correct the output|The controller measures the result and adjusts the command using feedback
The battery cooling example is closed-loop. An electric coolant pump may return speed feedback, or the ECU may monitor the system response. If actual operation does not match the request, the ECU may increase the command, limit the request, detect a fault, set a DTC or enter a protection strategy. **The difference between commanded and actual operation is often extremely valuable in diagnosis.**
## 6.1.3 Five fault categories
When diagnosing an electronic fault, always separate these possibilities:
+ Power supply failure
+ Ground or reference failure
+ Input or sensor failure
+ Communication or software problem
+ Output circuit or actuator failure
> An ECU can appear completely defective when the real cause is low battery voltage, a missing ignition supply, a poor ground, excessive voltage drop, a blown fuse or a failed supply circuit. The full ECU diagnostic sequence is in 6.4.14.
# 6.2 Automotive Sensors and Signal Diagnosis
Sensors are the input devices of electronic control. They measure physical conditions and convert them into electrical signals that an ECU can interpret. A sensor fault can leave an ECU without accurate information, so it may activate a protective strategy, reduce power, disable a feature or store a DTC.
EVs and hybrids depend on sensors for battery temperature and voltage, motor speed and rotor position, inverter current, accelerator position, brake pressure and pedal position, coolant temperature, wheel speed, steering angle, acceleration and yaw, charging, and insulation or leakage monitoring.
## 6.2.1 Classification
Identify both **what** a sensor measures and **how** it generates its signal before diagnosing it.
|Measured quantity|Sensor examples
|Temperature|NTC thermistor, RTD
|Position|Potentiometer, Hall sensor, inductive sensor
|Speed|Hall sensor, inductive sensor, encoder
|Pressure|Piezoresistive pressure sensor
|Current|Hall-effect current sensor, shunt resistor
|Acceleration|MEMS accelerometer
|Angular movement|Gyroscope
|Magnetic field|Hall-effect or magnetoresistive sensor
|Chemical concentration|Oxygen, NOx and gas sensors
**Passive sensors** generate a signal from a physical phenomenon without the external power supply that an active sensor needs. **Active sensors** require power and use internal electronics to generate or condition their output. The distinction decides how supply and signal circuits are tested.
## 6.2.2 Temperature sensors: NTC and PTC
An **NTC (Negative Temperature Coefficient) thermistor** falls in resistance as temperature rises. It is common for battery, coolant, motor, inverter, cabin and charging-system temperature. In a common arrangement the ECU supplies a pull-up resistor, and the signal voltage falls as temperature rises. Other circuit designs and integrated sensors exist.
!ntc Voltage-divider NTC input. Schematic prepared for this handbook.
|Temperature|NTC resistance (illustrative only)
|−10 °C|9.5 kΩ
|0 °C|5.9 kΩ
|25 °C|2.5 kΩ
|50 °C|1.0 kΩ
|80 °C|330 Ω
Real values depend on the thermistor's characteristic curve. An illustrative signal might read 4.0 V at a low temperature, 2.5 V at a moderate one and 1.0 V at a higher one. The relationship is not necessarily linear.
- **Extremely high resistance or open circuit:** the ECU may read a very low temperature.
- **Very low resistance or short circuit:** the ECU may read a very high temperature.
- **Unstable resistance:** possible sensor, connector, terminal or wiring intermittency.
Never assume what voltage a DTC corresponds to without checking the circuit design.
A **PTC (Positive Temperature Coefficient) thermistor** generally rises in resistance with temperature. Uses include overtemperature and thermal protection, heating elements, current limiting and some temperature detection.
|Characteristic|NTC|PTC
|As temperature rises|Resistance falls|Resistance rises
|Typical use|Temperature measurement|Temperature detection and protection
|ECU interpretation|Depends on circuit|Depends on circuit
## 6.2.3 Potentiometric position sensors
A potentiometric sensor uses a resistive track, a moving wiper, a reference voltage, a ground and a signal output. As the mechanism moves, the wiper changes the output voltage.
An accelerator pedal sensor may use two independent tracks for plausibility monitoring. Illustratively, Track 1 moves from 0.7 V to 4.2 V while Track 2 moves from 0.35 V to 2.1 V. Actual relationships vary by manufacturer. The ECU monitors signal range, continuity, rate of change, correlation between tracks, short circuits and reference faults. If the tracks disagree beyond calibrated limits, it may reduce torque or enter a fail-safe mode.
## 6.2.4 Hall-effect sensors
When current flows through a semiconductor in a perpendicular magnetic field, a transverse **Hall voltage** develops. Internal electronics turn this into a switching, square-wave, PWM, frequency or serial output. Hall sensors are used for wheel speed, rotor position, motor speed, gear, camshaft and crankshaft position, and current. Depending on design, they can give a usable output at very low speeds, including near zero.
Typical operation: the circuit supplies power, the magnetic field acts on the element, the electronics detect it, the output switches or modulates, and the ECU interprets it.
Faults include missing supply or ground, signal short to ground or supply, a damaged sensor, incorrect air gap, a missing or damaged magnetic target, wiring damage and excessive electromagnetic interference.
## 6.2.5 Inductive speed sensors
An inductive sensor has a permanent magnet, coil, magnetic core and sensor tip facing a ferromagnetic toothed target. Passing teeth change the magnetic reluctance and flux, which induces an alternating voltage in the coil. Amplitude often increases with speed, depending on construction, air gap and target geometry. A powered Hall sensor, by contrast, gives an electronically conditioned signal whose amplitude is set mainly by its supply and output circuit.
### Worked calculation: pulse frequency
Given: a 60-tooth target at 1,000 rpm. Required: signal frequency f.
$$f=\frac{N\times n}{60}
Where f = pulse frequency (Hz), N = number of teeth, n = rotational speed (rpm), and 60 converts minutes to seconds.
$$f=\frac{60\times 1000}{60}=1000\ \mathrm{Hz}
Interpretation: about 1,000 signal cycles per second for this assumed target. Real waveform shape and pulse count depend on the target design.
## 6.2.6 Pressure sensors
Uses include refrigerant, coolant, hydraulic brake, transmission, fuel (hybrids) and pneumatic pressure. Many use a piezoresistive element: pressure deforms a diaphragm, the strained element changes electrically, and internal electronics output an analog, ratiometric, frequency or digital signal.
A **ratiometric** output is proportional to the supply or reference voltage, often 5 V. If the reference changes, the signal may change with it, so check **both** signal and reference when a reading is abnormal.
## 6.2.7 Current sensors
Current is monitored for battery charge and discharge, motor torque, inverter and DC-DC operation, energy use, regenerative braking and protection.
**Hall-effect current sensor:** current in a conductor or busbar creates a magnetic field, which the Hall element converts into a signal giving magnitude and, in some designs, direction. It can offer electrical isolation, AC and DC measurement, low insertion resistance and non-contact measurement.
**Shunt sensor:** a precision low resistance sits in the current path and the ECU measures the voltage across it.
$$V=I\times R\qquad\mathrm{so}\qquad I=\frac{V}{R}
Where V = voltage across the shunt (V), I = current (A), R = shunt resistance (Ω).
### Worked calculation: shunt current
Given: R = 0.0005 Ω, V = 0.020 V. Required: I.
$$I=\frac{0.020}{0.0005}=40\ \mathrm{A}
Interpretation: a very small voltage can represent a substantial current because the shunt resistance is extremely low.
> Never measure traction-battery current by inserting an ordinary multimeter into the HV circuit. Use the OEM-approved method and correctly rated equipment.
## 6.2.8 MEMS inertial sensors
MEMS (Micro-Electro-Mechanical Systems) devices combine very small mechanical structures with electronics. An **accelerometer** measures acceleration on one or more axes (acceleration, deceleration, body movement, crash detection, pitch and roll, stability control). A **gyroscope** measures angular velocity (yaw rate, rotation, motion detection, stability control, ADAS). Some modules combine three axes of each.
In Electronic Stability Control, the controller compares steering angle, wheel speeds, yaw rate and lateral acceleration to judge the driver's intended path against actual movement. Excessive deviation can trigger selective braking and/or torque reduction.
## 6.2.9 Output signal types
|Type|Behaviour and examples
|Analog voltage|Changes continuously: temperature, pedal position, pressure
|Frequency|Rate changes with the measured quantity: speed and rotational sensors
|PWM|Repeating waveform with variable duty cycle or pulse characteristics
|Digital communication|Encoded data that the ECU must decode by protocol
The duty cycle of a PWM signal is:
$$D=\frac{T_{on}}{T_{period}}\times 100\%
Where D = duty cycle (%), T_on = ON time and T_period = total period, in the same time unit. For 4 ms ON in a 10 ms period, D = 40%.
A multimeter on a digital line may show an average or apparently stable voltage that reveals nothing about the data being sent.
## 6.2.10 Sensor circuits and shared references
|Wire (common three-wire sensor)|Function
|Reference supply|Powers the sensor, commonly 5 V
|Sensor ground|Electrical return
|Signal|Carries the measurement to the ECU
Some sensors use two or four wires, several signal tracks, integrated communication or dedicated supplies.
!img:p2429_0 A three-wire pressure sensor with its example pinout: 5 V supply, signal and ground. Confirm pin numbers from the OEM diagram.
A short on a **shared 5 V reference** can affect several sensors at once: an abnormal pressure reading, an implausible accelerator signal, another low-voltage fault and several DTCs together. One shorted sensor or damaged wire may be the single root cause.
> If several sensors fail together, investigate shared reference supplies, grounds and wiring before replacing sensors one by one.
## 6.2.11 Multimeter checks
+ **Reference supply:** compare level and stability with specification under the required conditions.
+ **Ground:** prefer a voltage-drop test under operating conditions to an unloaded resistance check.
+ **Signal:** back-probe correctly and confirm the output changes with the physical condition.
+ **Circuit integrity:** check for opens, shorts to ground or supply, high resistance, terminal damage and intermittent connections.
Do not force probes into sealed terminals. Use breakout leads or approved back-probing methods.
## 6.2.12 Oscilloscope checks
A digital storage oscilloscope (DSO) shows signal behaviour over time and finds faults a multimeter cannot reliably identify.
|Parameter|What it reveals
|Amplitude|Signal voltage range
|Frequency|Speed or event rate
|Duty cycle|PWM characteristics
|Waveform shape|Sensor operation and signal integrity
|Missing pulses|Possible sensor or target fault
|Noise|Interference, wiring or grounding problem
|Dropouts|Intermittent signal loss
|Distortion|Loading, wiring, sensor or circuit problem
A healthy active wheel-speed sensor may give a consistent digital waveform as the wheel turns. Faults show as missing pulses, irregular shape, dropouts, abnormal switching or a frequency inconsistent with other wheels. Not all wheel-speed sensors produce the same waveform.
## 6.2.13 Scan-tool live data
Live data shows how the ECU **interprets** a signal: raw voltage where available, temperature, pressure, wheel and motor speed, pedal position, current, signal status and plausibility.
- **Compare related sensors.** If three wheel speeds agree and one reads zero or is unstable, investigate that circuit, signal and target.
- **Compare actual with expected.** One unrealistic battery temperature may mean a sensor, wiring, connector, reference or thermal-placement problem. Battery temperatures can legitimately differ with location and coolant flow.
## 6.2.14 Common failure modes
|Failure|Possible behaviour|Diagnostic clue
|Open circuit|Signal may go to a default or high value|Fixed or implausible reading
|Short to ground|Signal pulled low|Low-signal DTC
|Short to supply|Signal pulled high|High-signal DTC
|Increased resistance|Signal error or intermittent behaviour|Temperature- or load-related fault
|Poor ground|Offset or unstable signal|Multiple sensors affected
|Internal sensor failure|Incorrect or missing output|Supply and ground good, signal abnormal
|Connector corrosion|Intermittent or biased signal|Moisture, corrosion, terminal resistance
|Target damage|Irregular pulses|Signal changes with rotation
|Electromagnetic interference|Noise or false pulses|Depends on operating conditions
|Misalignment|Weak or incorrect signal|Air-gap or mounting problem
A sensor DTC identifies a detected circuit or plausibility problem. It does **not** prove that the sensor is defective.
## 6.2.15 Diagnostic workflow and case
+ Confirm the complaint, the affected function and the operating conditions.
+ Read DTCs and live data: sensor, fault type, status, affected modules.
+ Identify sensor type, pinout, supply, ground, signal and communication method.
+ Verify supply, ground, wiring, connectors and terminals.
+ Measure the signal with a DMM, oscilloscope or scan tool.
+ Check sensor, target, alignment and air gap.
+ Confirm the repair under the original conditions.
### Illustrative case: motor speed signal implausible
Complaint: reduced-power mode during acceleration. Scan data: motor speed intermittently unavailable, inverter communication active, torque limited.
Check DTC status and freeze-frame data, live motor speed, sensor supply where applicable, signal integrity and wiring, the sensor or resolver connector, mechanical alignment, inverter and motor-control faults, and OEM tests. Rotor position and speed may come from a resolver, encoder, Hall sensors or another architecture.
> Motor position sensor diagnosis can involve proximity to hazardous HV parts. Follow the OEM isolation procedure before reaching circuits that require de-energisation.
## 6.2.16 Summary
|Sensor|Operating principle|Typical tools
|NTC thermistor|Resistance falls as temperature rises|DMM, scan tool
|PTC thermistor|Resistance rises with temperature|DMM
|Potentiometer|Variable voltage divider|DMM, oscilloscope
|Hall sensor|Magnetic sensing, electronic output|DMM, oscilloscope
|Inductive sensor|Electromagnetic induction|Oscilloscope, DMM
|Pressure sensor|Strain converted to a signal|Scan tool, DMM
|Hall current sensor|Magnetic field of the current|Scan tool, approved current measurement
|Shunt|Voltage drop across precision resistance|DMM, scan tool
|Accelerometer|MEMS acceleration|Scan tool, specialised testing
|Gyroscope|MEMS angular velocity|Scan tool, specialised testing
# 6.3 Actuators, Driver Circuits and Diagnosis
An **actuator** converts an electrical command into physical action. A sensor measures a condition and sends information to the ECU. An actuator receives a command and produces movement, flow, pressure, torque, heating, cooling or switching.
The control chain is: sensor, ECU calculation, driver circuit, actuator, physical result. EV and hybrid examples include coolant pumps, fans, coolant valves, HV contactors, electronic braking, motor torque, steering assistance, compressors, charging control and battery thermal management.
|Actuator|Principle|Application
|DC motor|Electromagnetic torque|Pumps, fans, windows
|Brushless motor|Electronic commutation|Coolant pumps, compressors
|Solenoid|Magnetic linear movement|Valves, locks, contactors
|Relay|Electromagnetic switching|Power circuits
|Stepper motor|Incremental rotation|Position control
|Servo|Feedback-controlled position|Throttle, flap, valve movement
|Piezoelectric|Deformation in an electric field|Precision control
|Electrohydraulic|Electrical control of hydraulic force|Brake and transmission systems
## 6.3.1 Brushed DC motors
Current in the windings produces a magnetic field that interacts with a second field to create torque. Components include stator magnets, rotor or armature, windings, commutator and brushes where fitted, shaft and bearings. Uses include coolant pumps, radiator and blower fans, window regulators, seat motors and washer pumps.
Faults include open or shorted windings, brush wear, seizure, bearing failure, excessive current, poor supply or ground and connector damage. A motor that does not run is not automatically defective: first establish that it receives the correct supply and command.
## 6.3.2 Brushless DC (BLDC) actuators
BLDC motors replace brushes and commutator with electronic switching of the stator windings, synchronised to rotor position from a sensor or a sensorless estimate. The rotating stator field drives a permanent-magnet rotor. They offer high efficiency, low wear, precise speed control, good power density and less maintenance, and are used in coolant pumps, refrigerant compressors, fans and auxiliary motors.
An actuator may carry its own control module. You may then be diagnosing two systems: the vehicle ECU's command and communication, and the actuator's internal electronics and motor. A valid command does not guarantee operation.
## 6.3.3 Solenoids and relays
A **solenoid** has a coil, core, movable plunger, return spring and housing. Current creates a field that pulls the plunger against the spring to work a valve, lock or mechanism. Uses include coolant and refrigerant valves, transmission and hydraulic valves, lock actuators and contactor mechanisms.
!img:p2113_0 An electric locking actuator. The terminals and moving lever show the electrical and mechanical halves that both need testing.
Symptoms include a stuck or inoperative valve, excessive, open or shorted coil current and incorrect flow. Test coil resistance, supply, driver command, current waveform, switching and mechanical response. **Resistance alone cannot prove that a solenoid moves under operating conditions.**
A **relay** lets a low-power coil circuit switch a separate load. Its parts are coil, core, armature, contacts, return spring and terminals.
|Terminal (conventional relay)|Typical function
|30|Contact supply
|87|Normally open output
|87a|Normally closed output, where fitted
|85 and 86|Coil terminals
Verify terminals from the relay diagram. Check coil supply, coil ground or control, coil resistance where appropriate, contact voltage drop, switching, load operation and socket condition. **A relay can click while its contacts are burnt or resistive.**
## 6.3.4 Stepper and servo actuators
A **stepper motor** moves in angular increments as the ECU energises its phases in sequence. It is used for HVAC flaps, valves and precision positioning. Faults include open or shorted windings, phase wiring faults, jamming, lost position and backlash. Some have no feedback and position is estimated by counting steps, so an obstruction can cause a position error without any position-sensor DTC.
A **servo actuator** combines motor, gear reduction, position sensor, controller and driver to control position, speed or torque with feedback.
!img:p2110_0 An opened geared actuator: DC motor, gear train, position switches and circuit board in one housing.
$$\mathrm{Error}=\mathrm{Target}-\mathrm{Actual}
Example: an HVAC flap is requested at 80% and reports 55%, so the error is 25 percentage points. The controller may keep driving toward the target if its logic allows. If the request changes but actual position does not, check power and ground, control signals, position feedback, linkage, jamming and then the actuator itself.
## 6.3.5 PWM control
An ECU switches an output rapidly and varies the duty cycle (formula in 6.2.9) to control motor or fan speed, solenoid force, valve and pump operation or heating power. This wastes less power than resistive control.
!img:p2693_0 PWM at 25%, 60%, 75% and 100% duty cycle on a 5 V logic signal.
### Worked calculation: duty cycle
Given: period 10 ms, ON time 3 ms.
$$D=\frac{3}{10}\times 100\%=30\%
Interpretation: the output is ON for 30% of each cycle. This does **not** mean 30% of rated power or speed; load, driver, actuator electronics, supply voltage, frequency and control strategy all affect the response.
## 6.3.6 Low-side and high-side drivers
A **low-side driver** switches the ground side of the load: the load has battery feed, and the ECU's transistor connects it to ground. A **high-side driver** switches the positive feed: the ECU connects the supply to a load that has a separate ground. Both are common.
!drivers Low-side and high-side switching. Schematic prepared for this handbook.
Identify which side is switched. Wrong assumptions lead to false short-circuit conclusions, misread connector voltages and damaged drivers. Voltage at a connector does not prove there is an effective current path.
## 6.3.7 H-bridge control
An H-bridge uses four switches. One diagonal pair drives the motor forward; the other reverses the polarity. It provides reversing, PWM speed control and, in some designs, braking. Uses include steering mechanisms, window and seat motors, valves and flaps.
> Both switches in one leg of an H-bridge must never conduct together. This "shoot-through" shorts the supply and damages the driver stage.
## 6.3.8 Current monitoring
Current monitoring can reveal opens, shorts, mechanical overload, stall, high resistance and abnormal behaviour. A DC motor draws a high starting current because back EMF is initially low; as speed rises, back EMF rises and current falls. A blocked motor may stay at excessive current, depending on the control system.
$$I=\frac{V-E}{R}
Where I = motor current (A), V = applied voltage (V), E = back EMF (V), R = effective winding resistance (Ω). This is a simplified steady-state model. At start-up E ≈ 0, so:
$$I\approx\frac{V}{R}
## 6.3.9 Flyback voltage and protection
Solenoids, relays and motors are inductive. Inductance resists a change of current, so switching a coil off suddenly produces a high transient voltage (flyback or inductive kickback) that can damage transistors and electronics. Protection may use a flyback diode, TVS diode, Zener clamp, active clamping or integrated driver protection.
!flyback Flyback diode across a coil. Schematic prepared for this handbook.
A simple flyback diode is reverse-biased in normal operation. At switch-off the induced voltage reverses polarity, the diode conducts and the coil current circulates through it, limiting the transient. It also slows field collapse and so can lengthen release time. Where fast response matters, other suppression is used.
## 6.3.10 Feedback and plausibility
Actuators may report position, speed, current, temperature, operating or fault status. The ECU compares request with result and may set a fault if a difference persists beyond calibrated conditions.
|Coolant valve|ECU request|Feedback
|Position|70%|20%
|State|Open|Partially open
|Expected flow|Increased|Low
Possible causes: obstruction, sticking, actuator or position-sensor failure, power supply or control problem.
## 6.3.11 Common failure modes
|Fault|Electrical or mechanical behaviour|Possible symptom
|Open circuit|No current|Actuator inactive
|Short circuit|Excessive current|Fuse or driver protection operates
|High resistance|Reduced current or voltage|Weak or slow operation
|Mechanical seizure|Motor cannot rotate|High current, no movement
|Worn brushes|Intermittent current|Intermittent operation
|Winding failure|Abnormal resistance or current|Weak or failed actuator
|Driver failure|No control output|No operation despite valid command
|Feedback fault|Position unknown or implausible|DTC or limited operation
|Connector corrosion|Intermittent supply or signal|Unstable operation
|Linkage damage|Motor runs, mechanism does not|No functional movement
## 6.3.12 Actuator diagnostic procedure
+ Confirm the complaint: which function fails?
+ Scan: DTCs, commanded state, feedback, ECU status, supply voltage, related faults.
+ Check the actuator supply under load.
+ Check ground or return integrity and voltage drop during operation.
+ Check the ECU command. It may be inhibited because another condition is not met.
+ Test the driver: low-side, high-side, PWM, H-bridge, dedicated controller or network control.
+ Where permitted, measure current with an approved clamp or monitoring function and compare with specification or known-good.
+ Inspect for binding, seized bearings, blocked flow, damaged gears, broken linkage or contamination.
+ Compare requested and actual position, speed or state.
+ Confirm the repair under the original conditions and check for DTC return.
!img:p2117_0 Charge-port locking actuator: healthy (pin retracted) compared with failed (pin left extended). Observe the mechanical result, not only the electrical command.
### Simulated case: electric coolant pump not running
Complaint: battery temperature rises during repeated acceleration and power is limited.
|Parameter|Reading
|Pump command|85%
|Pump feedback|0 rpm
|Battery temperature|Rising
|Pump communication|Available
|DTC|Pump performance fault
The ECU requests operation but feedback shows no rotation. This does not yet condemn the pump. Verify command and fault status, inspect connector and harness, verify power and ground, measure current, look for obstruction or coolant-system faults, evaluate the pump electronics, then confirm flow and feedback after repair.
> A command of 85% does not mean 85% electrical power or 85% speed. Command, electrical input, actual speed and coolant flow are four different quantities.
## 6.3.13 HV contactors
HV contactors connect and isolate the traction battery, support controlled energisation and precharge, and open on specified faults. A coil operates the contacts, but the system also involves precharge, HV interlock, contactor feedback, weld detection, isolation monitoring and BMS logic. The controlling system must verify the required conditions before connecting.
> HV contactors must never be bypassed or force-operated to defeat battery protection. Follow the vehicle-specific HV isolation and OEM procedures.
## 6.3.14 Summary
|Actuator|Control method|Diagnostic focus
|DC motor|Voltage, polarity, PWM|Supply, current, load
|BLDC motor|Electronic commutation|Controller, phases, feedback
|Solenoid|Coil energisation|Coil, driver, movement
|Relay|Coil and contacts|Coil command, contact resistance
|Stepper|Sequential phases|Phase integrity, movement
|Servo|Closed-loop position|Command, feedback, error
|PWM actuator|Duty cycle|Frequency, duty, response
|H-bridge motor|Reversible switching|Logic, current, direction
|HV contactor|Coil-operated HV switching|Interlocks, precharge, feedback, safety
**Five principles:** a command is not proof of operation; unloaded voltage does not prove current can be delivered; test electrically and mechanically; compare feedback with command; and a driver can fail while the ECU still communicates.
# 6.4 ECU Architecture, Internal Hardware and Operation
An ECU is not just a microcontroller. It integrates power supply, signal conditioning, processing, memory, communication, output drivers, protection and software. Understanding these sections helps separate external wiring, sensor, communication, supply, driver, internal hardware and software faults.
|Section|Contents
|1. Power input and protection|Battery feed, polarity and transient protection, regulation
|2. Input conditioning|Sensor signals, filtering, conversion, protection
|3. Processing|MCU, CPU, ADC, timers, peripherals, software
|4. Output|Drivers, switches, actuator control, current monitoring
|5. Communication and diagnostics|CAN, LIN, Ethernet, status and fault reporting
A failure in one section can stop the whole ECU even when the processor is healthy.
!img:p2121_1 Example architecture of a charger electronic system: control units with MCU, memory and bus transceivers, supported by protected power management. Layouts differ between products.
## 6.4.1 Circuit board and enclosure
The printed circuit board supports and connects components through copper tracks, ground planes, power layers, pads and signal routing, with thermal areas. It must tolerate vibration, temperature change, humidity and electrical interference. The enclosure can provide dust and moisture protection, electromagnetic shielding, mechanical protection, heat conduction and connector sealing. High-power controllers such as inverters need substantial thermal management.
!img:p2125_0 Power electronics assembly with inductors, capacitors and a control board carrying integrated circuits. Treat exposed assemblies as ESD-sensitive.
## 6.4.2 Power supply and protection
The module may be fed from a 12 V or 24 V system. The supply is filtered, protected and converted into regulated internal rails. An unstable supply can cause resets, communication interruptions and multiple DTCs. Rails, regulators, protection and supply diagnosis are covered in 6.5.
## 6.4.3 Input circuits
Vehicle signals can carry noise, spikes, switching interference, ground offsets, distortion and abnormal levels.
|Component|Function
|Resistors|Current limiting, biasing, voltage division
|Capacitors|Filtering and transient suppression
|Diodes|Clamping and protection
|TVS diodes|Transient suppression
|Operational amplifiers|Amplification and conditioning
|Comparators|Threshold detection
|ADC|Analog-to-digital conversion
|Digital filters|Noise reduction
A temperature signal typically passes through protection, filtering, ADC conversion, scaling, temperature calculation, plausibility check and control logic. **Digital inputs** detect discrete states (switch, logic level, enable, interlock), with thresholds set by the ECU design.
## 6.4.4 Analog-to-digital conversion
An ADC converts an analog voltage into a number. An ideal 12-bit ADC has:
$$2^{12}=4096
levels, numbered 0 to 4095. With a 5.0 V reference, the ideal step size is:
$$\mathrm{Resolution}=\frac{5.0}{4096}\approx 0.00122\ \mathrm{V}=1.22\ \mathrm{mV\ per\ count}
### Worked calculation: ADC reading
Given: input 2.50 V, reference 5.0 V, 12-bit converter. Required: digital count.
$$\mathrm{Count}=\frac{V_{in}}{V_{ref}}\times 4095=\frac{2.50}{5.0}\times 4095=2047.5\approx 2048
Where V_in = input voltage and V_ref = reference voltage. Conventions differ on whether the scaling factor is 4095 or 4096 (which gives exactly 2048). Actual resolution, reference, conditioning and accuracy vary; noise and reference stability matter.
## 6.4.5 Microcontrollers and processors
The **microcontroller (MCU)** executes the control software. Its CPU repeatedly fetches, decodes and executes instructions and stores or transfers results.
!img:p2658_0 The fetch, decode, execute and store cycle: control unit and arithmetic logic unit work through main memory and registers.
|Block|Function
|CPU core|Executes instructions
|RAM|Temporary variables and working data
|Flash|Program code and persistent data
|EEPROM or emulation|Adaptations, configuration and similar data
|ADC|Converts analog inputs
|Timers|Generate timing and measure events
|PWM peripherals|Generate control signals
|Interrupt controller|Prioritises hardware and software events
|Communication peripherals|CAN, SPI, UART, LIN, Ethernet-related, depending on MCU
|Watchdog|Detects certain execution failures
|Clock system|Timing references
|Microcontroller|Application processor
|Embedded, real-time control|More complex computing
|Integrated peripherals|May rely on external peripherals
|Often deterministic functions|May run complex operating systems
|Often limited memory|Often larger memory; used in infotainment and advanced computing
A real-time system must take input, process it and act **within a required time window**. A correct result delivered too late can be as unacceptable as a wrong one. Key ideas are sampling frequency, interrupt latency, processing cycle, task scheduling, execution time and deadlines.
An inverter controller, for example, reads rotor position, phase currents and DC-link voltage, runs torque control, generates PWM, monitors temperature and protection, and communicates status.
## 6.4.6 Memory
An ECU uses RAM for working values and nonvolatile memory (flash, EEPROM or emulated EEPROM, ROM) for software, calibration, learned values and diagnostic records. Memory types, data integrity and memory faults are covered in 6.9.
## 6.4.7 Clock and timing
Crystal oscillators, ceramic resonators, internal oscillators, clock generators and phase-locked loops (PLLs) time instruction execution, communication, timers, PWM, ADC conversion and task scheduling. A clock fault can cause malfunction, communication errors, wrong timing, failure to start or instability, even with correct power.
## 6.4.8 Communication hardware
|CAN path|Role
|Microcontroller|Creates and processes data
|CAN controller|Frames, arbitration, error handling, protocol
|CAN transceiver|Converts logic levels to and from differential bus signals; may include protection and fault handling
|CAN-H and CAN-L|Physical network
A module may be silent because of a transceiver or MCU peripheral failure, missing power, poor ground, wiring fault, shorted CAN-H or CAN-L, wrong software configuration or bus-off. **Offline does not mean the microcontroller has failed.** Networks are covered in 6.10 onward.
## 6.4.9 Output stage
The MCU cannot usually supply actuator current, so it commands driver circuits: MOSFETs, IGBTs, smart power switches, and relay, solenoid, H-bridge, high-side and low-side drivers (see 6.3). **Smart drivers** may add overcurrent, overtemperature, short-circuit and open-load detection, current sensing and diagnostic feedback. On excessive fan current, for example, the driver may limit or shut off the output, report to the MCU, set a DTC and enter a protective strategy. The fan is then off because the driver deliberately stopped it.
## 6.4.10 Mixed-signal design and protection
Analog circuits handle measurement, conditioning, current sensing, amplification, filtering and references. Digital circuits handle logic, software, communication, timing, control and storage. Sharing a board creates noise coupling, grounding, signal integrity, EMC and supply-stability challenges; a driver can disturb a sensitive sensor input. Layout, filtering, shielding and grounding matter.
|Protection|Purpose
|Reverse polarity|Prevents damage from wrong polarity
|Overvoltage / undervoltage|Protects against or detects abnormal supply
|Overcurrent and short circuit|Limits abnormal current and output faults
|Thermal|Prevents excessive component temperature
|Watchdog|Detects certain software execution failures
|Communication timeout|Detects missing messages
A **watchdog** expects to be refreshed in the correct program sequence. If execution stalls, it times out and the ECU may reset or enter a defined safe state. Protective responses include switching off an output, resetting, isolating a subsystem, storing a DTC, sending a fault message, derating or degraded mode. Protection acting is not proof of a defective ECU.
## 6.4.11 Startup, wake-up and sleep
|Boot step|What happens
|1. Power applied|Internal supplies begin operating
|2. Stabilisation|Regulated supplies and hardware become ready
|3. Reset release|Processor may begin execution
|4. Initialisation|Software, memory and peripherals are initialised
|5. Self-checks|Required conditions are checked
|6. Normal operation|Inputs, control, outputs and communication
If boot does not complete, suspect supply, ground, internal regulator, processor, clock, reset circuit, memory, software or internal damage. The module may appear completely offline.
Many ECUs sleep or stand by, with partial and full wake states, to limit 12 V drain. Wake sources can include door opening, key detection, charging connection, network activity, remote command, timer or a sensor event. An ECU that fails to sleep can discharge the battery; one that fails to wake may appear defective. Distinguish **dead, asleep, not receiving a wake request, waking then shutting down, and repeatedly resetting**.
## 6.4.12 Internal failure modes
|Area|Possible causes|Symptoms
|Power supply|Failed regulator, damaged protection, shorted capacitor, broken track, overload|Offline, resets, wrong sensor supply
|Processor or memory|MCU or memory damage, corrupted program, internal communication|No boot, resets, internal DTCs
|Communication|Failed CAN transceiver or Ethernet interface|No or intermittent communication; others report missing messages
|Output driver|Overcurrent, shorted actuator, thermal or semiconductor damage|Output stuck on or dead, circuit DTC, protection active
|Connector and PCB|Water, corrosion, vibration, thermal cycling, terminals, solder cracks|Intermittent faults, resets, output failures
## 6.4.13 Hardware or software?
|Hardware fault|Software or configuration fault
|Damaged component|Corrupted or incorrect software
|Failed regulator|Incorrect calibration
|Failed transceiver|Software incompatibility
|Damaged output driver|Incorrect coding or configuration
|Broken PCB track|Failed programming
|Processor failure|Incorrect adaptation or initialisation
Symptoms overlap. A pump that is not controlled could mean a damaged driver, wrong coding, a protection state, missing input information or a software issue.
## 6.4.14 ECU diagnostic sequence
+ **Confirm the complaint** and whether it is permanent or intermittent.
+ **Scan all relevant modules:** DTCs, communication status, freeze frames and faults reported by others.
+ **Verify power:** battery, ignition and wake-up feeds, fuses and stability, including during start-up.
+ **Verify grounds** with loaded voltage-drop tests.
+ **Verify the network** with the correct procedures.
+ **Verify inputs:** supplies, signals, returns and plausibility.
+ **Verify outputs:** commands, driver activity, current and load response.
+ **Evaluate the ECU** last, only when supporting evidence exists.
## 6.4.15 Simulated cases
### Cooling pump requested but not running
The ECU communicates and requests the pump, but there is no feedback or flow. This shows that at least part of its software is running; it does not show the pump is operating. Check supply, ground, driver output, connector, current and mechanical function.
### BMS not communicating, no READY
Scan: BMS unavailable, other ECUs communicating, a stored low-voltage battery event, contactors open. Possible causes are BMS supply, ground, wake-up, CAN wiring, transceiver or internal failure. Check the low-voltage battery, identify and verify BMS feeds and grounds from OEM information, check the network, determine whether the module is asleep, offline or resetting, then follow OEM diagnosis.
> Never energise the traction battery or force contactors closed to make the BMS communicate.
### Several modules intermittently disappearing
Scan: unstable low-voltage supply, several communication DTCs, no obvious wiring damage. Test the low-voltage battery, log supply voltage during the fault, voltage-drop test feeds and grounds, check fuses and connections, watch the network and confirm which ECUs actually reset. Do not replace several ECUs because several communication DTCs appear together.
## 6.4.16 Workshop precautions
- Use OEM wiring diagrams to identify power, ground and signal pins.
- Never apply external voltage to an ECU pin without an approved procedure.
- Use breakout leads and back-probing; avoid shorting adjacent terminals.
- Do not use a test lamp on sensitive circuits unless the OEM permits it.
- Observe ESD precautions, follow HV isolation procedures and never flash an ECU on an unstable supply.
## 6.4.17 Key terms
|Term|Meaning
|ECU / MCU|Electronic control unit / microcontroller unit
|PCB|Printed circuit board
|ADC|Analog-to-digital converter
|RAM / Flash / EEPROM|Volatile working memory / nonvolatile memory / electrically erasable nonvolatile memory
|PWM|Pulse width modulation
|CAN transceiver|Physical interface between CAN controller and bus
|Watchdog|Monitors certain software execution failures
|Boot / wake-up|Startup sequence / transition from sleep to active
|Driver stage|Circuit switching an electrical load
|Signal conditioning|Filtering, protecting and converting inputs
|Firmware / calibration|Embedded software / parameters defining its behaviour
