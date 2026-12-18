# 6.5 ECU Power Supply, Regulation and Power Management
An ECU contains an internal power-management system that turns unstable vehicle power into the regulated voltages needed by microcontrollers, sensors, memory, communication interfaces and output drivers. It matters when diagnosing no-communication faults, intermittent resets, simultaneous sensor faults, low-voltage DTCs and battery-related electronic faults.
## 6.5.1 Supply architecture
!power Typical ECU power architecture; actual rails depend on the module. Schematic prepared for this handbook.
|ECU supply point|Representative voltage (not an OEM specification)
|Vehicle battery input (12 V system)|12–14.8 V nominal operating region
|Sensor reference circuit|5 V
|MCU digital supply|3.3 V
|Internal processor core|1.0–1.8 V
|Some communication circuits|3.3 V or 5 V
A microcontroller designed for 3.3 V would be destroyed by 12 V applied directly, so the supply must be converted and regulated. **Regulation** holds an output steady despite changes in input voltage, load, temperature and switching disturbances.
## 6.5.2 Linear regulators
A linear regulator drops voltage across a series transistor working in its linear region. The voltage difference is dissipated continuously as heat.
$$P_{loss}=(V_{in}-V_{out})\times I
Where P_loss = power lost as heat (W), V_in = input voltage (V), V_out = output voltage (V), I = load current (A).
### Worked calculation: regulator heat
Given: 12 V input, 5 V sensor rail, 0.25 A. Required: P_loss.
$$P_{loss}=(12-5)\times 0.25=7\times 0.25=1.75\ \mathrm{W}
Interpretation: the rail is a steady 5 V but 1.75 W becomes heat. Linear regulators therefore suit small loads and low-noise circuits more than high-current rails.
## 6.5.3 Switching regulators
A switching regulator (switching-mode power supply, SMPS) switches semiconductors rapidly on and off and uses inductors, capacitors and feedback. A **buck** steps down, a **boost** steps up and a **buck-boost** can do either, depending on topology. High efficiency makes them common in ECUs.
$$\eta=\frac{P_{out}}{P_{in}}\times 100\%
Where η = efficiency, P_out = output power (W), P_in = input power (W).
### Worked calculation: efficiency and loss
Given: input 20 W, output 17.6 W. Required: efficiency and loss.
$$\eta=\frac{17.6}{20}\times 100\%=88\%
$$P_{loss}=20-17.6=2.4\ \mathrm{W}
Interpretation: the 2.4 W loss must still be managed thermally.
## 6.5.4 Supply rails
|Rail|Typical loads and notes
|Sensor reference, typically 5 V|Pressure, position and pedal sensors. If it is unstable, several readings can be wrong at once
|Digital logic, typically 3.3 V|Microcontroller I/O, communication interfaces, digital sensors
|Processor core, often lower|Lower voltage reduces power and heat
|Driver supplies|Relays, solenoids, motors and valves; may be switched, monitored or protected separately
## 6.5.5 Input protection
- **Reverse polarity** (battery connected the wrong way): series or Schottky diode, MOSFET protection or ideal-diode circuit. A simple diode costs voltage drop and heat; MOSFET designs reduce both.
- **Overvoltage:** transient voltage suppressor (TVS) diodes, surge suppressors, input clamps and shutdown circuits limit or absorb abnormal voltage.
- **Transient suppression:** switching inductive loads, relays and motors create fast spikes that must be kept from sensitive circuits.
## 6.5.6 Undervoltage during cranking
A starter motor draws very high current and can pull the 12 V supply down, for example from 12.4 V to 7.8 V. This applies where the vehicle has a 12 V starter. The ECU may suffer regulator dropout, processor reset, communication interruption, loss of sensor supply and DTCs. By design it may ride through the dip, reduce functions, shut down temporarily, or reset and restart. Some designs use buck-boost conversion to hold critical rails.
> If several ECUs reset together during cranking, investigate the shared supply first: battery condition, terminals, main grounds, starter current and voltage drop, supply wiring and voltage stability.
## 6.5.7 Load dump
**Load dump** is a large overvoltage surge that can occur when the battery connection is lost while an alternator is charging. It can damage regulators, stress capacitors, break down semiconductors and destroy the ECU. Protection uses surge suppression, input clamps, protected regulators, filtering and overvoltage shutdown, designed for the vehicle's specified transient environment rather than just its normal voltage.
## 6.5.8 Power sequencing and power states
Startup is staged: supply applied, input protection and stabilisation, internal regulators on, reset circuit releases the MCU, firmware initialisation and self-checks, then normal operation (see 6.4.11). A **reset supervisor** watches the internal supply and holds the MCU in reset below a permitted threshold, preventing corrupted processing, unpredictable outputs, memory errors and communication instability.
|Power state|ECU condition
|Active|Full operation
|Idle|Operational with reduced activity
|Standby|Selected circuits active
|Sleep|Most internal circuits disabled
|Deep sleep|Very low quiescent current
|Wake-up|Reactivation after an authorised trigger
Wake sources include CAN or LIN activity, ignition or key signal, door or handle input, charging connection, timer, remote command and a dedicated wake line. With excessive parasitic drain, find out whether an ECU fails to sleep, wakes repeatedly, has a faulty regulator or wake input, or is held awake by network traffic.
## 6.5.9 Internal power failure symptoms
|Failure|Possible symptoms
|5 V reference|Multiple sensor DTCs, abnormal readings
|3.3 V regulator|MCU malfunction, communication loss
|Core voltage instability|Resets, erratic processing
|Input protection|ECU completely offline
|Damaged power capacitor|Ripple, intermittent resets
|Regulator overheating|Works cold, fails hot
|Ground circuit|Multiple DTCs, wrong voltage readings
|Wake-up circuit|Cannot wake, or stays awake
|Internal PCB damage|Intermittent communication, unpredictable operation
## 6.5.10 Supply diagnosis
+ **Confirm the complaint:** offline, intermittent, resetting, several sensor DTCs, fails under load or when hot.
+ **Full scan:** communication status, DTCs, freeze frames, voltage reported by modules, network DTCs. Record before erasing.
+ **External feeds:** from the OEM diagram check battery, ignition, wake-up, fuse, relay and ECU pins, **under the conditions in which the fault occurs**.
+ **Grounds:** voltage-drop test while operating; inspect terminals, splices, fasteners, corrosion and mating surfaces.
+ **5 V reference:** if several sensors are abnormal, check level, stability, loading and shorts. Do not short or disconnect shared circuits at random; follow OEM isolation.
+ **Ripple and dropouts:** a DMM average can hide them; use an oscilloscope where the OEM permits.
+ **Internal ECU:** only after supply, ground, connectors and network are proven. Use rail reporting, reset counters, supply DTCs, current draw or bench testing; open a module only where permitted.
## 6.5.11 Simulated case: several sensor DTCs (hybrid)
|DTC|Description
|P0107|MAP sensor circuit low
|P0113|Intake air temperature circuit high
|P0122|Throttle position circuit low
|P0642|Sensor reference voltage circuit low

|Measurement|Result
|Battery supply|12.3 V
|ECU main power|12.2 V
|ECU ground drop|0.04 V
|5 V reference|0.8 V
Supply and ground are reasonably stable but the reference is far below specification. Candidates are a sensor shorting the reference, harness damage, or the ECU's reference regulator. Map every sensor on that reference, inspect the wiring, isolate branches by the OEM procedure while watching the voltage, repair, recheck all signals, record then clear DTCs and function-test.
> Check P0113 separately. A "circuit high" code is not the obvious result of a collapsed reference; it depends on how this ECU feeds the temperature circuit. The source case does not explain it.
## 6.5.12 Common mistakes
- Replacing the ECU before proving external power, ground and wiring.
- Checking voltage without load, or only at the battery while internal rails are unstable.
- Ignoring a shared 5 V reference, or treating every communication fault as a bad ECU when it may be resetting.
- Overlooking sleep failure as a cause of drain, or relying only on a multimeter for intermittent faults.
# 6.6 ECU Grounding, Ground Distribution and Ground Faults
A ground is the electrical **return path** that lets current flow back to its source. Poor grounding affects ECU operation, sensor accuracy, networks and actuators, and can cause several unrelated DTCs. EVs and hybrids combine many ECUs, high-current motors, switching electronics, sensitive sensor circuits, fast networks and separate LV and HV systems.
## 6.6.1 Terms
|Term|Automotive meaning
|Electrical ground|Reference or return point of a circuit
|Battery negative|Negative terminal of the LV battery
|Chassis or body ground|Connection to the chassis or body structure
|ECU ground|Ground pin or pins of a control unit
|Sensor ground|Dedicated reference return for sensors
|Protective earth|Safety grounding concept of electrical installations
The chassis can carry return current but is not a perfect zero-volt conductor: every conductor has resistance, so current creates a voltage drop. Not every component grounds to the body locally; some ECUs and sensors use dedicated wires to specific points or ECU pins.
## 6.6.2 Grounding architecture
Typical ground locations are the battery ground (to body, sometimes also powertrain), engine or powertrain ground, distributed body grounds, ECU grounds and sensor grounds. A main ground strap links battery negative to the structure, from which shared points serve groups of circuits.
|ECU ground type|Purpose
|Power ground|Returns higher internal currents
|Logic ground|Reference for digital circuits
|Analog ground|Reference for sensitive measurement
|Sensor ground|Returns sensor signals to the intended reference
|Driver ground|Returns actuator driver currents
These may be separated, joined at controlled points or combined on the PCB. Separation matters: if motor current shares a conductor with a pressure sensor's reference, the drop along it shifts the sensor reading although the sensor is healthy. This is **ground offset** or ground shift.
## 6.6.3 Voltage drop and heating
$$V=I\times R\qquad P=I^{2}R
Where V = voltage drop across the ground path (V), I = current (A), R = resistance of that path (Ω), P = power dissipated at the resistance (W).
### Worked calculation: ECU load ground
Given: R = 0.08 Ω, I = 8 A. Required: V and P.
$$V=8\times 0.08=0.64\ \mathrm{V}
$$P=8^{2}\times 0.08=5.12\ \mathrm{W}
Interpretation: 0.64 V is lost to the load and 5.12 W heats the joint.
### Worked calculation: cooling-fan ground
Given: I = 30 A, R = 0.015 Ω.
$$V=30\times 0.015=0.45\ \mathrm{V}
$$P=30^{2}\times 0.015=13.5\ \mathrm{W}
Interpretation: serious local heating. Possible symptoms are low fan speed, a fan DTC, hot or melted terminals and intermittent operation. Heating is one reason loose or corroded joints get worse with time.
## 6.6.4 Ground offset and sensor grounds
If a sensor outputs 2.50 V above its own ground and that ground sits 0.20 V above battery negative:
$$2.50+0.20=2.70\ \mathrm{V}
the signal wire reads 2.70 V to battery negative. What the ECU sees depends on how its return and reference are connected. Offsets can cause wrong readings, plausibility DTCs, intermittent faults, wrong actuator commands and multiple sensor faults.
> A signal measured to chassis is not necessarily the same as the signal measured to its specified sensor ground.
A pressure sensor working over 0.5–4.5 V might read 2.00 V while its ground is raised 0.30 V; the ECU may then misread pressure with a healthy sensor and intact wiring. Verify supply, then ground, measure signal against the specified reference, compare live data with physical conditions and check wiring before condemning the sensor.
## 6.6.5 Shared ground points and fault types
A defective shared point can disturb many systems at once, for example interior lights, door-module communication, window motors, sensor readings and module resets. Use the OEM ground distribution diagram to see what shares it.
|Ground fault|Cause and effect
|Corrosion|Moisture, salt, oxidation, contamination, poor sealing raise contact resistance
|Loose connection|Low contact pressure; heating, resets, vibration-triggered faults
|Partly broken conductor|Insulation may look intact; passes small current but fails under load
|Contaminated ground point|Paint, dirt, sealant or corrosion between terminal and surface
|Poor repair|Bad crimp, undersized cable, wrong splice, no corrosion protection
|Overload|Added loads overheat a small-current ground
## 6.6.6 Voltage-drop testing
A ground can pass an ohmmeter continuity check, which uses very little test current, yet drop significant voltage in service.
!vdrop Ground voltage-drop test with the circuit operating. Schematic prepared for this handbook.
Set the DMM to DC volts, operate the circuit under normal load (where the OEM permits), connect red to the ground side of the load or specified point and black to battery negative. A healthy path reads low. There is **no universal limit**: use OEM specifications for the circuit, current and test condition.
|Circuit|What to look for
|ECU logic ground|Very low, stable drop
|Sensor ground|Stable reference; do not disturb sensitive circuits
|Motor ground|Test at operating current
|Lighting ground|Test at full load
|Main battery ground|Test during high current demand
|Communication module ground|Stability during operation and wake-up
## 6.6.7 Oscilloscope and network effects
A scope reveals spikes, momentary ground loss, ground bounce, switching noise and disturbances during actuator operation or wake-up. If an ECU loses communication only when the electric coolant pump starts, an average DMM reading may look fine while the scope shows disturbances in step with the pump: check shared ground, terminals, pump current, routing and interference.
CAN uses the difference between CAN-H and CAN-L, but transceivers also have limits relative to their ground and common-mode voltage. Communication DTCs may therefore come from supply instability, ground offset, a bad ground, repeated resets or noise, not only the bus wires.
## 6.6.8 EV and hybrid distinction
The 12 V system may use the chassis as a return for many loads. The **HV traction circuit is generally isolated from the chassis**: the body is not the normal return for traction current. An unintended HV-to-chassis path is an insulation fault that the insulation monitor may detect.
> Do not confuse an LV ground fault with an HV insulation fault. HV diagnosis needs the OEM isolation procedure, PPE, approved equipment and verified de-energisation where required. Never use the chassis as a substitute HV test reference.
## 6.6.9 Workflow
+ Confirm symptoms and affected systems.
+ Scan all ECUs and record DTCs and communication status.
+ Identify shared ground points from the wiring diagrams.
+ Inspect for corrosion, looseness, damage and contamination.
+ Voltage-drop test under load.
+ Isolate the bad connection, cable, splice or terminal.
+ Repair and repeat the measurement under the same conditions.
## 6.6.10 Simulated case: ECU ground offset (hybrid)
Complaint: several sensor plausibility faults and occasional loss of communication when the engine and electrical loads run. Scan: implausible sensor signal, throttle correlation fault, abnormal pressure reading, intermittent ECU offline.

|Measurement|Result
|Battery voltage|13.9 V
|ECU supply|13.8 V
|ECU ground drop under load|0.42 V
|Sensor ground offset|0.31 V
Supply is reasonable but the ground drop is excessive for the assumed test conditions. The wiring diagram leads to the chassis ground point, where a deteriorated terminal is found. Repair to OEM requirements including hardware, surface and corrosion protection; then confirm a stable ground, correct readings, reliable communication, no recurrence and a passed function test. **Root cause: resistance at the ECU ground connection.**
## 6.6.11 Quick reference
|Symptom|Investigate first
|Several sensors wrong|Shared sensor ground or reference
|Resets when a load starts|ECU ground, supply and load interaction
|Communication faults on several modules|Shared power and ground, then network
|Slow motor|Supply and ground drop under load
|Hot ground terminal|Excess current, resistance, poor contact
|Faults with vibration|Loose terminal, damaged conductor or joint
|Parked battery drain|Module wake-up and parasitic current
|ECU offline|Power, ground, wake-up, communication
|CAN faults when an actuator runs|Offset, interference, supply instability
# 6.7 ECU Reset, Watchdog, Brownout and Fault Recovery
ECUs detect abnormal conditions and can recover from some without a battery disconnect or replacement. Resets explain some intermittent communication loss, rebooting while driving, bursts of DTCs, dropouts during cranking, freezes and outputs that suddenly vanish.
## 6.7.1 What a reset is
A reset returns the microcontroller to a defined startup state: execution stops, internal state is reset, hardware and software are initialised and checked, and control resumes when conditions permit. It **does not necessarily erase** software, learned values or DTCs. Duration depends on the design.
|Reset type|Trigger
|Power-on reset (POR)|Supply applied or rising to a startable level: battery connection, activation, wake-up, recovery from power loss
|Hardware reset|Electrical signal from a supervisor, reset pin, voltage monitor or protection logic, independent of software
|Software reset|Firmware request after a critical error, failed initialisation, inconsistency, update or mode change
|Watchdog reset|Software not executing as expected
|Brownout reset|Supply too low for reliable execution: cranking, weak battery, DC-DC fault, overload, poor power or ground
## 6.7.2 Watchdog timer
A **watchdog timer (WDT)** is a hardware or hardware-assisted monitor. Healthy software services ("feeds") it within the permitted time. Loops, stuck or unfinished tasks, deadlocks and excessive delays stop that, and the watchdog resets the ECU or takes another defined action.
!img:p2694_1 Watchdog principle: the clock counts the timer down; if software does not refresh it before zero, the watchdog resets the CPU.
!watchdog Watchdog with an illustrative 100 ms timeout: last valid refresh at 30 ms, so it expires at 130 ms. Schematic prepared for this handbook.
Watchdog service should reflect real software health. A poor design can keep refreshing it while a critical task has failed, so advanced schemes also require a correct sequence, a timing window, completed tasks and valid status. External watchdogs give more independent supervision.
## 6.7.3 Windowed watchdog
A windowed watchdog accepts service only inside a time window, for example:
$$20\ \mathrm{ms}\leq T_{service}\leq 100\ \mathrm{ms}
Where T_service = time at which the watchdog is serviced. **Early** service suggests wrong timing, a loop running too fast or bypassed control logic. **Late** service suggests blockage, long execution, deadlock, scheduling failure or overload.
## 6.7.4 Brownout detection and hysteresis
An ECU may have separate thresholds for normal operation, undervoltage warning, brownout, reset and recovery. Illustrative values only:
!brownout Brownout with hysteresis using the illustrative thresholds. The time axis is schematic. Prepared for this handbook.
Falling to 6.0 V resets the ECU. At 7.2 V it may stay in reset; initialisation restarts only above 8.0 V. This **hysteresis** stops chattering, repeated startup and shutdown when voltage hovers near one threshold. Take real thresholds from the ECU specification.
|Feature|Brownout reset|Watchdog reset
|Trigger|Supply too low|Software execution abnormality
|Monitor|Voltage supervisor|Watchdog timer
|Typical cause|Battery, supply, ground, DC-DC|Software lockup, timing failure
|Symptom|Reset during a voltage dip|Reset while supply may be stable
|Diagnostic focus|Power and ground|Execution, task timing, reset records
|Oscilloscope value|High, shows dips|Correlates reset with supply stability
A supply-induced reset can look like a software crash. Prove power and ground stable before blaming firmware.
## 6.7.5 Reset records and recovery
An MCU may keep the last reset cause: power-on, external, watchdog, brownout, software, clock failure or safety related. It may appear as DTCs, status data, reset counters, event logs, freeze frames or OEM tools; not every ECU exposes it to a generic scan tool. Watchdog records and undervoltage records point in different directions.
|Recovery strategy|Behaviour
|Automatic restart|Reset and resume, for some non-permanent faults
|Safe state|Disable outputs, limit torque or use a fallback mode
|Limp-home / degraded|Limited torque, speed, engine power, charging or regeneration
|Shutdown|Operation prevented until diagnosed and reset, for example some HV or powertrain faults

|Concept|Meaning
|Fail-safe|Move to a condition intended to minimise risk
|Fail-silent|Faulty ECU stops transmitting or driving outputs that could interfere
|Fail-operational|Defined function continues, using redundancy, alternate paths or degradation
The choice depends on function, safety requirements, architecture and risk analysis.
## 6.7.6 Effect on the network
A resetting ECU stops transmitting; others see missing messages, count timeouts, store DTCs and may use fallbacks until it returns. A resetting hybrid control ECU can leave lost-communication, missing-torque and timeout faults in many modules. Find the **original** source; modules reporting a missing message are not necessarily faulty.
## 6.7.7 Diagnosing intermittent resets
|Scan item|Why it matters
|Supply voltage and undervoltage DTCs|Show supply events
|Communication status and network DTCs|Show dropouts
|Reset counter and watchdog records|Show repeat restarts and software supervision
|Freeze frames and ECU temperature|Give conditions, including heat
|Operating state|Initialising, active, standby or degraded
Establish when it happens: cranking, a high-current load, heat, acceleration, charging, heavy network traffic or randomly at rest. Scope supply, ground drop, wake line, the reset line if safely accessible, communication and the related actuator signal.
|Waveform observation|Possible interpretation
|Supply suddenly drops|Battery, power connection or overload
|Ground rises under load|Ground resistance or connection
|Communication stops, supply stable|Reset, internal fault or network
|Communication and supply stop together|Power interruption likely
|Repeated startup patterns|ECU repeatedly restarting
|Fault when a pump switches on|Load-related supply, ground or interference
> Use correct probes, grounding and category ratings. A scope ground clip on an arbitrary point can create an unintended connection.
## 6.7.8 Simulated case: BMS keeps restarting (EV)
Complaint: intermittent loss of BMS communication and a brief powertrain warning. Gateway, motor controller and cluster store BMS-related communication faults; the BMS stores a restart event.

|Measurement|Result
|LV battery|12.6 V
|BMS supply at rest|12.5 V
|BMS supply during event|12.1 V
|BMS ground drop|Within assumed specification
The supply stays stable, so an external interruption is less likely, though all feeds still need verification. The BMS records repeated watchdog resets, redirecting attention to software, task supervision, temperature, network load, hardware and OEM bulletins. Logging shows the fault under a particular high-load condition, and in this simulation the manufacturer has identified a software defect in a BMS task. Verify vehicle, ECU and software identification, the campaign, prerequisites and LV support; program by the approved method; then check reset records, communication, DTCs and required system checks, and road-test under the original conditions.
## 6.7.9 Common mistakes
- Replacing or repeatedly resetting an ECU without finding why it resets.
- Clearing DTCs or ignoring reset counters before recording them.
- Assuming a watchdog reset always means bad firmware; hardware, timing or peripherals can trigger it.
- Checking supply only at rest, ignoring battery and ground, or reprogramming without verified OEM grounds.
# 6.9 ECU Memory, Data Storage and Data Integrity
An ECU stores software, calibration, adaptations, diagnostic records, configuration, security data and software identification, and must recover it after power loss. Memory faults can look like sensor, wiring, communication or mechanical faults.
## 6.9.1 Memory types
|Memory|Function|Retention
|RAM|Temporary processing data|Usually lost without power
|Flash|Firmware, bootloader, software, calibration by design|Non-volatile
|EEPROM|Persistent parameters and records|Non-volatile
|Emulated EEPROM|Persistent data kept in flash|Non-volatile
|ROM|Fixed or permanent code and data|Non-volatile
The architecture varies with the microcontroller, external devices, software and OEM.
- **RAM** holds fast-changing values such as sensor readings, motor speed, rotor position, phase currents, DC-link voltage, calculated torque, timers and task data. A RAM fault may cause crashes, resets, wrong calculations or unstable communication; it is found by internal diagnostics or approved bench testing, not by probing the chip.
- **Flash** holds firmware, such as engine functions (injection, ignition, torque, emissions) or motor-control functions (torque, position, current, PWM, regeneration, protection). Corruption can stop booting, force recovery mode or raise software faults.
- **EEPROM** or an equivalent holds learned adaptations, configuration, vehicle identification data, operating parameters and persistent faults. A separate chip is not always fitted.
- **ROM** holds fixed code or tables; many modern MCUs use flash instead.
## 6.9.2 Bootloader
The **bootloader** manages startup and may provide controlled programming through diagnostic communication, dedicated interfaces, factory connections or recovery mechanisms. After reset and hardware initialisation it checks the application. A valid application starts; an invalid or missing one leads to a recovery or programming state, **if supported**. Options and security are manufacturer specific.
## 6.9.3 Firmware, calibration and adaptation
|Firmware|Calibration
|Defines control logic and algorithms|Supplies values the algorithms use
|Updated by software programming|Updated by calibration or parameter procedures
Calibration includes sensor scaling, limits, thresholds, gains, timing and efficiency maps. A module can have correct firmware but wrong calibration or configuration, which matters after programming or replacement.
**Adaptation data** is learned over time: idle, fuel, transmission, throttle and battery parameters, sensor offsets and wear compensation. Resetting it can temporarily change idle, shifting, throttle response or fuelling while the system relearns.
> Clearing learned values is not a harmless diagnostic step. Do it only when the OEM procedure requires it.
## 6.9.4 Diagnostic memory
Diagnostic memory can hold DTCs, freeze frames, event records (overtemperature, over or undervoltage, communication loss, reset, safety events), occurrence counters and operating or event time.
|Freeze-frame parameter|Simulated value
|Vehicle speed|82 km/h
|Battery temperature|46 °C
|Ambient temperature|31 °C
|Battery current|145 A
|DC bus voltage|365 V
|Fault status|Present during event
This context shows whether a fault arose under load, heat, charging, speed or a transient. Record it before clearing.
## 6.9.5 Data integrity
- **Checksum:** a value calculated from a data block, later recalculated and compared. A mismatch indicates possible corruption.
- **Cyclic redundancy check (CRC):** a widely used algorithmic check value. Real implementations define the polynomial, data length and other parameters.
- **Redundant storage:** duplicate or complementary copies are compared; the ECU may use the valid copy, restore data, record a fault, degrade or stop.
- **Error-correcting code (ECC):** detects certain memory errors and, depending on design, corrects some.
## 6.9.6 Memory faults
|Memory fault|Possible symptoms
|Flash corruption|ECU or application fails to start
|RAM fault|Processor instability
|Persistent data corruption|Lost adaptations, configuration errors
|Calibration mismatch|Incorrect behaviour
|Checksum failure|Integrity DTC or startup failure
|ECC error|Memory warning or internal fault
|Interrupted programming|Recovery mode or no boot
|Wrong configuration|Missing features, communication mismatch
A memory DTC does **not** automatically mean a bad chip. Consider low-voltage interruption, hardware failure, software corruption, wrong programming, configuration mismatch and processor or memory-controller faults.
## 6.9.7 Programming safeguards
Before programming, verify vehicle identification, ECU part number, software and calibration identity, the approved procedure, equipment, connection, stable low-voltage support, prerequisites and any immobiliser or security requirement. A typical sequence is: programming mode, security access, erase, write, verify, integrity check, restart, initialisation. Losing power at a critical stage can leave incomplete software, no startup, no communication or a need for recovery programming. Never interrupt programming or try undocumented memory operations.
## 6.9.8 Simulated case: software integrity fault (EV)
Complaint: no READY after a discharged 12 V battery. The affected module communicates intermittently and reports an internal software integrity fault; several ECUs had been offline; initial wiring checks are clear.
+ Save DTCs, ECU identification, software version, freeze frames and communication status.
+ Verify supply and ground so no continuing power fault interferes.
+ Check OEM information for a recovery, reprogramming or initialisation procedure; here programming is approved.
+ Program with stable voltage support and correct software.
+ Confirm communication and software identity, check DTCs, initialise, and verify READY and the original complaint.
**Root cause in this simulation:** a software integrity problem associated with the low-voltage event.
## 6.9.9 Common mistakes and diagnostic order
- Clearing DTCs or resetting adaptations without reason.
- Treating every memory fault as a bad ECU, or ignoring integrity DTCs.
- Programming without stable power or correct identification, confusing firmware with calibration, or replacing a module without configuring it.
**Order of thinking:** electrical stability, ECU identification, fault records, software integrity, calibration and configuration, programming or recovery, then hardware.
