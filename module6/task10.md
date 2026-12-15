# 6.50 Data Logging, Event Records and Fault Reproduction
Sometimes a vehicle loses power for two seconds, resets an ECU, drops CAN communication, restricts torque, stops charging or shows a warning, and by the time the tool is connected the fault has gone. The task is not only to read a DTC but to capture what the vehicle was doing before, during and after the failure.
**Data logging** records several parameters together so that their behaviour can be analysed later. During an acceleration event you might record battery voltage and current, pedal position, requested and actual torque, motor speed, inverter temperature, BMS power limit and VCU state. The aim is to see how they relate and which one changes first.
## 6.50.1 Kinds of diagnostic data
|Data type|Description
|Live data|Current operating values
|Freeze-frame|Parameters captured around a DTC event
|Event log|Recorded event history
|DTC history|Previous stored faults
|Data logger|Continuous or sampled recording
|Snapshot|Capture of one moment
|Trend data|Parameter behaviour over time
|Reset history|ECU reset records
Live data show what the vehicle is doing now. Recorded data show how values changed. Battery voltage that fell sharply 300 ms before a VCU reset is often worth more than the DTC itself. A professional combines these sources.
## 6.50.2 Freeze-frame data
Freeze-frame data are a snapshot of selected conditions stored when the ECU detects a fault.
|Parameter|Freeze-frame value
|Vehicle speed|86 km/h
|Accelerator position|74 %
|Battery voltage|348 V
|Motor speed|6,250 rpm
|Requested torque|220 Nm
|Actual torque|115 Nm
|Battery temperature|39 °C
|ECU operating state|Torque limitation
The driver asked for substantial acceleration at relatively high speed but actual torque was far below the request, which suggests a torque limitation. Freeze-frame data do not identify the cause. It may be a BMS power limit, inverter protection, motor temperature limit, communication interruption, HV battery voltage limit or a traction or stability intervention, so the related controllers must be examined.
## 6.50.3 Event records and timestamps
Some ECUs keep event records beyond ordinary DTC storage: resets, watchdog timeouts, communication loss, voltage interruptions, thermal protection, contactor operation, crash signals, software faults and sensor plausibility failures. They may carry counters, timestamps, operating states, voltage readings, related DTCs and reset reasons.
The **order** of events is more informative than the number of faults. Undervoltage, then VCU reset, then CAN communication loss, then torque restriction suggests that the undervoltage caused the rest (the numbers are illustrative).
A timestamp may come from a real-time clock, the ignition cycle, ECU operating time, an event counter, time since start-up or network time. Not every ECU has an accurate real-time clock, and timestamps from different ECUs may not be perfectly synchronised.
|Time|Event
|14:22:10.000|Vehicle operating normally
|14:22:10.120|Battery supply begins dropping
|14:22:10.160|VCU reset detected
|14:22:10.210|Communication timeout
|14:22:10.350|Torque restriction activated
This points to a supply disturbance preceding the communication and torque problems. The key question is which event occurred first and which may be consequences.
## 6.50.4 Choosing parameters and logging rate
Recording too many parameters slows the refresh rate. Recording 80 parameters may give slow updates, while 6 to 10 well-chosen ones give better time resolution. Choose parameters from the suspected mechanism. For intermittent torque loss: accelerator position (driver demand), requested torque (VCU command), actual torque (delivered), BMS discharge power limit, inverter temperature, motor speed (context), HV battery voltage and VCU state.
The logging interval is the reciprocal of the logging frequency.
$$T=\frac{1}{f}=\frac{1}{10\ \mathrm{Hz}}=0.1\ \mathrm{s}=100\ \mathrm{ms}
|Frequency|Interval
|1 Hz|1 s
|5 Hz|200 ms
|10 Hz|100 ms
|50 Hz|20 ms
|100 Hz|10 ms
At 10 Hz a 5 ms supply interruption can be missed completely. Scan-tool logging and oscilloscope capture complement each other.
|Tool|Best application
|Scan tool|ECU parameters, DTCs, operating states
|Oscilloscope|Fast transients, waveforms, dropouts
|Current clamp|Current behaviour under operating conditions
|Multimeter|Static and dynamic voltage, resistance, continuity
|ECU event log|Historical events, resets, protection activations
|Data logger|Parameter relationships and trends
A scan tool shows the VCU reset, a scope captures a 6 ms supply dip and the event log confirms a reset from supply instability. Together they are stronger evidence than any single instrument.
## 6.50.5 Fault reproduction
**Fault reproduction** deliberately recreates the conditions of the complaint. Intermittent faults may depend on speed, acceleration, temperature, SoC, vibration, steering movement, electrical load, charging conditions or time since start-up. If a charging fault appears only above 35 °C, below 40 % SoC and after 20 minutes of DC fast charging, a test on a cold, full battery may pass without proving the repair.
|Variable|Test condition
|Temperature|Cold, normal, hot
|Vehicle speed|Low, medium, high, where safe
|Load|Low, moderate, high
|Battery SoC|Relevant operating range
|Time|Start-up, continuous operation, after heating
|Vibration|Smooth road versus relevant vibration
|Electrical load|Auxiliary systems on and off, where appropriate
Change one relevant variable at a time when practical. For safety-related faults, reproduce only under an approved, controlled test procedure.
## 6.50.6 Correlation, pre-trigger and post-trigger
Data correlation compares parameters to see how one event relates to another. In a torque-reduction event the accelerator position and requested torque stay steady while actual torque and the BMS power limit fall.
|Parameter|Before fault|During fault
|Accelerator position|65 %|65 %
|Requested torque|180 Nm|180 Nm
|Actual torque|178 Nm|70 Nm
|BMS power limit|150 kW|35 kW
|Battery voltage|360 V|354 V
|Inverter temperature|48 °C|49 °C
The VCU may be reducing torque because of a battery power limit. The next question is why the BMS reduced power: battery temperature, low SoC, cell voltage limits, imbalance, current limits or protection conditions. The data point to the next branch; they do not prove the root cause.
!prepost Retaining 5 s before and 10 s after a trigger (example settings). Schematic prepared for this handbook.
**Pre-trigger** recording shows what the vehicle was doing before the fault: whether voltage began to fall first, whether a signal was already unstable, whether communication errors began before the DTC. **Post-trigger** recording shows whether the ECU reset, the signal recovered, the actuator shut down or the system entered a degraded mode.
## 6.50.7 Limits of recorded data
Recorded data can have missing samples, slow updates, different sampling rates per parameter, unsynchronised ECU clocks, transmission delays, wrong scaling, interrupted logging, limited duration and ECU filtering. A graph can make two values look simultaneous when they were measured at slightly different times. Do not assume every parameter has the same sampling rate or timestamp accuracy.
### Simulated case: intermittent torque loss on a hill
The vehicle occasionally loses power on a hill and recovers; no permanent DTC is present at inspection.
|Parameter|Normal|During fault
|Accelerator position|72 %|72 %
|Requested motor torque|210 Nm|210 Nm
|Actual motor torque|208 Nm|82 Nm
|Battery discharge limit|160 kW|42 kW
|Motor temperature|65 °C|67 °C
|Battery temperature|31 °C|32 °C
The driver demand is unchanged and requested torque stays high, so the vehicle is not delivering what was requested. The BMS discharge limit fell from 160 kW to 42 kW, an important clue. Record cell voltages (minimum and maximum), battery current, SoC, cell temperature distribution, discharge limit, protection status and battery DTCs. If the minimum cell voltage reaches its calibrated discharge-limitation threshold under load, the BMS reduces the permitted power and the VCU restricts torque. Then investigate the affected cell group by the OEM battery procedure; the cause may be a weak cell, raised internal resistance or a connection fault. The torque loss is a downstream symptom, and replacing the inverter or VCU would not correct it.
## 6.50.8 Logging workflow
+ Document the complaint exactly: symptoms and conditions.
+ Scan all relevant ECUs for DTCs, histories and freeze-frame data before clearing anything.
+ Identify the suspected system: electrical, electronic, mechanical, thermal or communication.
+ Select the relevant parameters only.
+ Configure the recording: sampling rate, trigger, duration, parameters.
+ Reproduce the fault under controlled, safe conditions.
+ Analyse what changed before, during and after the fault.
+ Determine the root cause from the evidence, not from DTCs alone.
+ Validate by repeating the original operating conditions.
# 6.51 Decision Trees, Evidence and Root Cause Confirmation
A technician may face ten DTCs, five ECUs reporting faults and several possible causes. The task is to decide which fault is primary, which are secondary and which test comes next.
## 6.51.1 Decision trees
A **diagnostic decision tree** is a structured sequence of tests in which each result decides the next step. For lost ECU communication, first check the ECU supply and ground; only if they pass is the communication circuit worth testing. This avoids testing the CAN bus when the ECU has lost power.
!dectree Decision tree for lost ECU communication. Schematic prepared for this handbook.
A useful tree has four elements: the initial condition (the complaint or DTC), a test, a decision (pass or fail) and the next action. For a sensor signal out-of-range DTC the tree inspects supply and ground, then measures the reference, then evaluates the signal. It must not assume the sensor is defective: the reference may be wrong, a ground offset may exist, the wiring may be open or shorted, another sensor on the same reference may be disturbing it or the ECU input may be faulty.
## 6.51.2 Symptom, fault and root cause
|Level|Meaning|Example
|Symptom|What the driver or technician observes|Vehicle loses power
|Fault|What is malfunctioning|BMS limits discharge power
|Root cause|Why the fault occurred|Cell voltage collapses under load because of excessive internal resistance
Do not stop at the first controller that reports a fault; trace it back to its origin. A **primary fault** starts the failure chain and **secondary faults** follow from it. A brief 12 V drop can reset an ECU, interrupt CAN communication and make several ECUs store communication DTCs, with warning lamps and fail-safe operation as secondary effects. Repairing the network without investigating the 12 V supply would leave the real fault.
When several ECUs report faults together, investigate shared systems first: the shared 12 V supply, a common ground, the wake-up circuit, the gateway, the CAN backbone and any connector or harness shared by several ECUs.
## 6.51.3 Priority and probability
**Fault probability** is an estimate of how likely a cause is, given the evidence. Prioritise by supporting evidence, contradicting evidence, frequency of the failure, known patterns, test accessibility, diagnostic risk, and cost and time to verify.
|Possible cause|Evidence|Priority
|Loose 12 V connection|Voltage drops during the event|High
|ECU internal failure|No direct supporting evidence|Low
|CAN wiring fault|No bus physical fault found yet|Medium
|Battery power limitation|BMS limit changes during the event|High
This is a working priority, not a confirmed probability or a parts-replacement ranking.
**Bayesian reasoning** updates the likelihood of a hypothesis as evidence arrives.
$$P(H\mid E)=\frac{P(E\mid H)\,P(H)}{P(E)}
P(H | E) is the probability of the hypothesis given the evidence, P(E | H) the probability of the evidence if the hypothesis is true, P(H) the prior probability and P(E) the probability of the evidence. If the ECU supply drops just before a reset, a loose supply connection becomes more likely; but a weak battery, excessive circuit resistance, a failing DC-DC converter, a heavy load, another faulty connection or a measurement error could also cause it. Evidence raises or lowers likelihood; it does not automatically prove a cause.
## 6.51.4 Evidence-based diagnosis
Every conclusion must rest on an observation, measurement or verified test. Keep three categories apart.
|Category|Example
|Fact|ECU supply measured at 8.9 V during the reset
|Interpretation|The ECU may have reset because of undervoltage
|Hypothesis|High resistance exists in the ECU supply circuit
Weak: "The ECU is defective because the communication fault is present." Strong: "Communication loss coincides with an ECU reset. Supply voltage at the ECU falls below its operating range during the event. The supply circuit is being checked for excessive voltage drop before the ECU is condemned."
## 6.51.5 Choosing the next test
The best test is not the easiest but the one that gives the most useful information safely: it distinguishes competing hypotheses, is reliable, minimally invasive, avoids unnecessary removal or replacement and is relevant to the fault conditions.
|Test|Loose power connection|CAN wiring fault
|Inspect ECU power connection|May reveal the fault|May be normal
|Dynamic voltage measurement|May reveal a voltage drop|May stay stable
|CAN waveform inspection|May be normal|May reveal distortion or interruption
|ECU communication test|May fail|May fail
The communication test fails under both hypotheses, so it does not separate them. Avoid repeating tests that only confirm the symptom. If the supply is stable during the communication failure, the supply hypothesis becomes less likely and attention moves to the network or the ECU.
## 6.51.6 Confirming the root cause
Finding a suspicious component is not enough. The sequence is: identify the complaint, reproduce the fault if possible, collect evidence, identify the failed mechanism, locate the physical or electronic cause, repair it by the approved procedure, repeat the original conditions and verify normal operation without recurrence.
These are **not** confirmation: clearing DTCs and seeing them disappear; replacing a part and assuming success without testing; a short road test when the fault appears after prolonged operation; a warning lamp going off; finding a damaged-looking component without showing it caused the complaint. Stronger confirmation means the fault was measured or reproduced, the mechanism explains the symptoms, the repair addresses that mechanism, the original conditions were repeated, the fault no longer occurs and related measurements are back to expected values.
### Simulated case: multiple DTCs, one root cause
The EV sometimes shows several warnings, loses motor torque and briefly loses communication with several ECUs; a restart restores normal operation. The scan shows a VCU communication interruption, an inverter CAN timeout, a BMS communication event, missing powertrain data in the ABS/ESC and warning messages in the cluster. Do not replace any ECU yet.
|Hypothesis|Possible mechanism
|H1: 12 V supply instability|Several controllers reset
|H2: CAN backbone fault|Controllers lose communication
|H3: Gateway failure|Network communication disrupted
|H4: VCU internal failure|Powertrain coordination lost
!eventline Event log of the case, relative to the supply drop. Schematic prepared for this handbook.
The supply disturbance comes first, which makes H1 more likely but still needs physical confirmation. Recording battery voltage, ECU supply, DC-DC output, the reset event and CAN state shows the voltage at the ECU falling while the DC-DC output stays stable. The fault therefore lies between the converter output and the ECU supply point: a connection, fuse, splice, relay or ground path. Targeted tests under OEM conditions find excessive resistance at a low-voltage connector terminal that drops too much voltage under load. After repair by the OEM procedure: recheck the terminal and connector, perform voltage-drop tests, clear DTCs after recording the original evidence, repeat the original conditions, monitor ECU supply and communication and confirm no resets recur. Five fault reports did not mean five defective components.
## 6.51.7 Master strategy
+ Define the symptom: what exactly is the vehicle doing?
+ Collect evidence: DTCs, freeze-frame, live data, event logs, measurements.
+ Generate technically plausible hypotheses.
+ Select the most discriminating test.
+ Isolate the failed mechanism with measurements and circuit logic.
+ Repair the root cause by the OEM procedure.
+ Validate under the original operating conditions.
A master technician asks not only which component failed but what the evidence is, which fault explains all symptoms, which ECU reports and which may have caused the fault, which test separates the hypotheses, whether the mechanism can be confirmed physically or electrically and whether the repair solved the original complaint.
# 6.52 Intermittent Faults: Thermal, Vibration and Harness Movement
A vehicle may pass every static test and still be defective. The complaint may be sudden power loss, intermittent warnings, communication loss, charging interruptions, ECU resets, a fault on rough roads only or a fault when hot.
|Permanent fault|Intermittent fault
|Exists continuously|Appears temporarily
|Easier to measure|Difficult to capture
|Fault condition is repeatable|May need specific conditions
|Circuit stays open or shorted|Circuit condition changes dynamically
|Easier isolation|Needs recording and reproduction strategies
## 6.52.1 Mechanisms
- **Terminal contact instability:** lost contact force from terminal relaxation, wrong insertion, poor earlier repair, connector locking failure, wear, corrosion or contamination. Contact may return when the connector moves.
- **Conductor fatigue:** repeated bending can break copper inside intact insulation, especially near connector backshells, harness bends, hinges, motor or engine movement zones and moving suspension sections.
- **Corrosion:** raises contact resistance; a connection may pass enough current at low load and fail when demand increases.
- **Insulation damage:** intermittent contact with the chassis, adjacent conductors, brackets or other circuits.
- **Connector movement:** vibration, harness tension or poor support changes the contact condition.
## 6.52.2 Temperature-dependent faults
Heating expands conductors and connector materials at different rates, changes contact pressure, increases semiconductor leakage, makes component characteristics drift, can open cracked solder joints and can raise the resistance of damaged connections. A conductor's resistance changes approximately as follows.
$$R_T=R_0\left[1+\alpha\,(T-T_0)\right]
Here R(T) is the resistance at temperature T, R₀ the resistance at the reference temperature T₀ and α the temperature coefficient; for copper near room temperature α ≈ 0.00393 per °C. A copper conductor of 0.20 Ω at 20 °C heated to 80 °C has the following resistance, 23.6 % higher.
$$R_{80}=0.20\left[1+0.00393\times(80-20)\right]=0.247\ \Omega
This is normal copper behaviour; in a damaged connection the contact interface is unstable and the increase can be far larger.
|Complaint|Possible mechanism
|Works cold, fails hot|Terminal resistance, electronic drift, cracked joint
|Charging stops after a period|Connector heating, thermal protection, temperature sensor
|Motor power reduced after driving|Thermal limitation or a temperature-related circuit fault
|ECU resets after cabin heating|Supply instability or component heating
|Fault disappears after cooling|Temperature-sensitive component or connection
## 6.52.3 Vibration and the harness movement test
Vibration comes from the road surface, motor torque, suspension, wheel rotation, engine (in hybrids), compressors, fans and resonance. It can make a loose terminal lose contact, move a broken conductor inside its insulation, cause arcing at a weak connection, rub a harness on a metal edge, disturb an unsecured connector or stress a cracked solder joint or PCB connection. An intermittent wheel-speed signal that disappears only on rough roads points to connector instability, a broken conductor near the connector, harness damage, wrong routing, a mounting problem or, depending on the sensor, excessive sensor-to-target variation.
The **harness movement (wiggle) test** finds faults that change when wiring or connectors move. Identify the circuit, consult the wiring diagram and OEM procedure, connect suitable measurement equipment, monitor the signal, voltage, resistance (with the circuit de-energised and isolated as required) or communication status, move accessible wiring and connectors gently, narrow the movement to a section, repair the damage and repeat the test. Monitor component voltage, sensor signal, reference voltage, ground voltage drop, continuity, ECU live data, CAN or LIN status or a scope waveform.
> Do not pull, bend or shake HV cables or HV connectors. HV harness inspection must follow the vehicle-specific isolation, PPE and service procedures.
## 6.52.4 Capturing the event
A multimeter updates too slowly for a brief interruption. A 12 V ECU supply that falls to 7.1 V for 8 ms, from a normal 13.8 V, may be invisible to a meter yet may reset the ECU depending on its undervoltage threshold. A scope setup for this uses DC coupling (to see the complete supply), a trigger below normal voltage, pre-trigger recording, single-shot mode, long memory and an appropriate probe. Match settings to the expected signal and the instrument.
|Fault|Possible trigger
|ECU supply dropout|Falling voltage threshold
|Sensor signal interruption|Signal below or above a threshold
|PWM failure|Missing pulses or pulse-width deviation
|Communication disturbance|Suitable waveform abnormality, if supported
|Excessive current|Current threshold crossing
|Temperature-related event|Temperature threshold with a suitable logger
A trigger lets the instrument capture the event automatically. Set the level so that normal variation does not cause many false captures.
## 6.52.5 Thermal reproduction
Useful equipment is an infrared thermometer, thermal camera, scan tool, scope, thermocouples and OEM-approved test equipment. Establish the normal range, record the fault when cold, monitor temperatures in normal operation, find the temperature associated with the fault, compare components and connections, observe the electrical signals as temperature changes and inspect the suspect part afterwards. A thermal camera shows surface temperature, not necessarily the internal contact temperature, so thermal images support circuit measurements and do not replace them.
> Never use an open flame or uncontrolled heating to reproduce a fault. Use controlled, OEM-approved methods and avoid overheating batteries, modules, wiring, connectors or seals.
## 6.52.6 Resistance that appears only under load
A connection can pass a continuity test and still fail under load. At 15 A, a defective connection of 0.18 Ω drops 2.7 V and dissipates 40.5 W, a lot of localised heat for a small terminal.
$$V=I\times R=15\times 0.18=2.7\ \mathrm{V}\qquad P=I^{2}R=15^{2}\times 0.18=40.5\ \mathrm{W}
The heat can overheat the connector, deform the terminal, damage insulation and raise the resistance further: increased resistance causes localised heating, the contact degrades and the resistance rises again.
|Environmental factor|Possible electrical effect
|Moisture|Leakage current, corrosion
|Dust|Contamination, connector degradation
|Salt|Accelerated corrosion
|Temperature cycling|Expansion and contraction
|Vibration|Contact instability, conductor fatigue
|Chemical exposure|Insulation or seal degradation
|Condensation|Moisture inside assemblies
A sensor plausibility DTC that appears after heavy rain and disappears on drying suggests water in a connector, moisture bridging terminals, corrosion, damaged seals or harness insulation damage: inspect sealing, terminals, routing and the actual signal during the fault.
For an intermittent ECU reset, record ECU supply voltage, ground voltage drop, reset status, ECU operating state, CAN status, battery voltage, current demand, temperature and fault timestamps, and use independent instruments for fast events the scan tool cannot resolve.
### Simulated case: fault only on rough roads
On smooth roads the car is normal. On rough roads a warning appears and torque is briefly restricted; after a restart no fault is present. DTCs: a temporary VCU communication fault, an inverter torque-request interruption and a powertrain warning in the cluster. The pattern suggests vibration or movement, which makes a loose connector, harness damage, terminal instability, a ground connection, network wiring or ECU connector retention worth investigating, but does not yet prove a harness fault.
|Parameter|Normal|During fault
|VCU supply|13.7 V|13.6 V
|VCU state|Normal|Normal
|CAN communication|Normal|Interrupted
|Torque request|160 Nm|160 Nm
|Actual torque|158 Nm|0 Nm
|Inverter status|Ready|Temporary communication loss
The VCU supply stays stable, so a supply dropout is less likely and attention goes to the communication path or the receiving controller. Review the CAN topology, gateway connections, harness routing, connector retention, termination and the waveform quality during the event. Do not replace the inverter on a communication DTC alone. A controlled movement test of accessible low-voltage harness sections reproduces the interruption at one section, which is routed too close to a bracket with abrasion damaging the communication wiring. After repair, rerouting and securing by the repair procedure, inspect the repair, check clearance and retention, check the network, reproduce the road conditions safely and confirm that the warning and interruption no longer occur. Vibration on damaged wiring caused the communication fault; the warning and torque restriction were secondary.
## 6.52.7 Workflow
+ Confirm when, where and under what conditions the fault occurs.
+ Scan and preserve evidence (DTCs, freeze-frame, event history) before clearing.
+ Identify dependencies: temperature, vibration, moisture, load, speed, time.
+ Select the measurement strategy: scan tool, scope, multimeter, current clamp or logger.
+ Configure capture: trigger, sampling rate, pre-trigger and post-trigger recording.
+ Reproduce the fault safely by OEM-approved procedures.
+ Isolate the affected circuit or component with targeted tests.
+ Confirm the physical or electrical mechanism.
+ Repair and validate under the original fault conditions.
An intermittent fault cannot be diagnosed reliably with static measurements alone: ask what changes when it occurs, whether it depends on temperature or vibration, whether the connection is stable under load and whether the event can be captured and reproduced.
# 6.53 Fault Signature Analysis and Pattern Recognition
A **fault signature** is a recognisable electrical pattern associated with a fault: changes in voltage, current, waveform, frequency, noise, ripple, timing or transients. A signature is not proof of a failed component; it is evidence that narrows the investigation.
|Fault mechanism|Possible signature
|High-resistance connection|Excessive voltage drop under load
|Open circuit|Signal or current disappears
|Short to ground|Signal voltage pulled toward ground
|Short to supply|Signal voltage forced toward supply
|Sensor degradation|Drift, noise or unstable output
|EMI|Superimposed noise or transients
|ECU supply instability|Voltage dips, resets or output interruption
|Motor winding fault|Abnormal current pattern or phase imbalance
## 6.53.1 Voltage, open and short signatures
A high-resistance connection gives a drop that grows with current. At 8 A through 0.35 Ω the drop is 2.8 V, which can cause severe malfunction in a low-voltage circuit. The voltage before the connection stays normal, the voltage after it falls, the difference grows under load and the component may become unstable or stop. This is why a voltage-drop test under load is more meaningful than continuity (see 6.47).
$$V_{drop}=I\times R=8\times 0.35=2.8\ \mathrm{V}
An **open circuit** interrupts the path. A sensor signal that normally varies from 0.5 V to 4.5 V may leave its range, float, move toward a pull-up or pull-down voltage, become noisy or be replaced by the ECU with a default value.
|Measurement|Possible behaviour
|Sensor signal|Flatline, floating or abnormal voltage
|Current|Drops toward zero
|ECU live data|Fixed, implausible or substituted value
|Actuator|No operation
|DTC|Circuit open, signal invalid or plausibility fault
A flatline does not prove an open wire: a defective sensor, missing supply, missing ground or an ECU input problem can look the same.
A **short circuit** joins a conductor to another potential. A short to ground holds the signal near 0 V, so the ECU reports low and the sensor cannot rise; protection may activate. A short to supply holds it near the supply voltage, so the ECU reports high and the sensor no longer responds. A short between two signal wires gives cross-correlated values, unexpected voltage, multiple DTCs and signals that change when another circuit operates. Follow the actual circuit topology and OEM specification.
## 6.53.2 Sensor waveform signatures
- **Analogue sensors** (temperature, pressure, position) give a smooth voltage following the physical input. Faults: dropout, sudden jumps, excessive noise, a stuck voltage, slow response or drift.
- **Hall-effect sensors** may give a digital square wave with defined HIGH and LOW levels, consistent transitions and a frequency proportional to speed, or an analogue output. Faults: missing pulses, wrong amplitude, irregular duty cycle, unstable transitions or interruption.
- **Inductive sensors** give an AC waveform whose amplitude and frequency vary with speed and sensor-target interaction. Faults: reduced amplitude, missing pulses, distortion, irregular spacing, air-gap effects or noise. Consider speed, air gap, target condition, sensor position and wiring before condemning the sensor.
## 6.53.3 Ground and supply signatures
A ground path is not necessarily at exactly 0 V in operation. At 12 A through 0.12 Ω it develops 1.44 V, which can disturb a controller or sensor depending on its circuit (compare 6.48).
$$V_{ground}=I\times R=12\times 0.12=1.44\ \mathrm{V}
|Signature|Possible cause
|Sensor values shift together|Shared ground disturbance
|ECU resets during load|Ground-path voltage rise
|Signal changes when another actuator operates|Shared ground or supply interaction
|Multiple DTCs appear together|Common electrical reference affected
|ECU-to-battery-negative voltage rises under load|Excessive ground-path voltage drop
If several sensors fail together and share a ground or reference, investigate the shared circuit before replacing sensors.
Supply faults include undervoltage, overvoltage, excessive ripple, transient spikes, interruptions, slow recovery and excessive drop under load. A dip from 13.8 V to 9.2 V is a decrease of 4.6 V, substantial in a nominal 12 V system, and depending on ECU thresholds may cause a reset, communication loss, actuator shutdown, DTCs or fail-safe operation.
$$\Delta V=13.8-9.2=4.6\ \mathrm{V}
**Ripple** is an unwanted periodic component on a DC supply. Abnormal ripple suggests checking DC-DC converter operation, filtering components, capacitors, load interaction and switching interference, interpreted against the manufacturer's specification with a proper measurement setup.
## 6.53.4 PWM and CAN signatures
A PWM signal is characterised by frequency, period, duty cycle, amplitude, rise time and fall time. An ON time of 4 ms in a 10 ms period is a 40 % duty cycle (see 6.44).
$$D=\frac{t_{ON}}{T}\times 100\%=\frac{4}{10}\times 100\%=40\%
|Waveform condition|Possible interpretation
|Correct frequency, wrong duty|Control command or operating condition abnormal
|Missing pulses|Circuit interruption, control failure or shutdown
|Low amplitude|Supply, driver or loading problem
|Rounded edges|Circuit loading, capacitance or bandwidth limitation
|Irregular pulse spacing|Timing instability or interference
|Stuck HIGH|Driver, wiring or control fault
|Stuck LOW|Open circuit, short to ground or driver fault
Always distinguish the commanded PWM from the actual actuator response; a correct duty can still meet an actuator that fails mechanically or electrically.
|CAN signature|Possible cause
|CAN-H stuck low|Short to ground or transceiver fault
|CAN-L stuck high|Short to supply or transceiver fault
|Both lines near the same voltage continuously|Recessive state, shorting condition or inactive bus, depending on context
|Distorted edges|Excessive loading, wiring or termination issues
|Ringing|Impedance mismatch, reflections or topology issue
|Waveform disappears intermittently|Connection, supply, controller or network interruption
|Increased error frames|Signal integrity, timing or node fault
A communication DTC does not mean the CAN wiring is defective. Separate physical-layer faults, ECU power or ground failure, controller reset, transceiver failure, network overload, termination problems, wrong configuration, missing messages and gateway interruption, and correlate waveforms with ECU power, reset events and network diagnostics.
## 6.53.5 Motor and inverter signatures
Motor and inverter faults appear in the relationship between commanded torque, phase current, DC-link voltage, speed, temperature and operating state.
|Observation|Possible investigation
|Torque command present, phase current abnormal|Inverter, motor, current sensing or control
|Current imbalance|Phase circuit, winding or measurement issue
|Torque reduction with thermal limit active|Thermal protection strategy
|DC-link voltage abnormal|HV supply, battery or DC-link circuit
|Resolver signal abnormal|Position sensing, wiring, signal conditioning
|Current spikes|Switching, transient, load or fault event
> Phase-current and HV DC-link waveform measurements need equipment rated for the circuit and measurement category, isolated differential probes and OEM-approved procedures. Never connect an ordinary grounded scope probe to HV traction circuits.
## 6.53.6 Pattern recognition and the signature matrix
Pattern recognition comes from repeated measurements, comparison with known-good waveforms, knowledge of circuit architecture, review of earlier cases and experience of how faults behave under load and temperature. If wheels 1, 2 and 4 show a stable pulse pattern and wheel 3 shows occasional missing pulses, wheel 3 is the priority: check the sensor installation, connector, wiring, target ring, air gap, waveform and ECU input interpretation. Pattern recognition directs the investigation; measurements confirm the fault.
|Fault|Voltage|Current|Signal
|Open circuit|May be pulled high, low or float|Usually reduced or zero|Missing or abnormal
|Short to ground|Near 0 V|May increase, or protection activates|Stuck LOW
|Short to supply|Forced toward supply|Depends on circuit|Stuck HIGH
|High resistance|Load-dependent drop|May decrease under load|Unstable or reduced
|Poor ground|Ground potential rises|May vary|Multiple signals distorted
|Vibration fault|Intermittent|Intermittent|Dropout or noise
|ECU reset|Supply may dip|Outputs may stop|Communication interruption
|EMI|Often transient|May show spikes|Noise or glitches
|Thermal fault|Changes with temperature|May change with load|Drift or dropout
|CAN physical fault|Bus voltages abnormal|Network dependent|Distortion, error frames
## 6.53.7 Predictive diagnosis
**Predictive diagnosis** recognises abnormal behaviour before total failure: rising contact resistance, rising voltage drop, more frequent dropouts, rising noise, sensor drift, abnormal current, more frequent ECU resets, growing CAN error counters, rising connector temperature or changing actuator response time.
|Week|Connection resistance
|1|12 mΩ
|2|17 mΩ
|3|26 mΩ
|4|41 mΩ
|5|68 mΩ
This trend is illustrative only, not OEM limits or real test data. A rising trend under comparable conditions may indicate degradation, but repeatability is essential: control temperature, current, measurement technique, probe contact and circuit configuration.
## 6.53.8 Signature method and case
+ Observe: capture the abnormal behaviour.
+ Classify it as a supply, ground, signal, communication, thermal or load fault.
+ Compare with known-good behaviour or the specification.
+ Correlate related parameters and operating conditions.
+ Hypothesise plausible mechanisms.
+ Test with a measurement that separates the hypotheses.
+ Confirm the physical or electrical mechanism.
A signature should guide the next test, not replace it.
### Simulated case: intermittent sensor signal
A hybrid sometimes shows a powertrain warning and enters reduced power, more often after long driving, when hot and on rough roads; restarting clears it. The DTC is sensor signal intermittent or implausible. A scope on the sensor signal under the complaint conditions shows a normal signal with a sudden dropout that recovers without restarting the sensor and occurs during vibration. That makes an intermittent circuit problem a reasonable hypothesis.
|Hypothesis|Reason
|H1: Defective sensor|May fail intermittently
|H2: Connector contact problem|Contact may change with movement or heat
|H3: Harness conductor damage|Conductor may open intermittently
|H4: ECU input problem|ECU may misinterpret or lose the signal
Recording supply, ground and signal together shows a stable supply, a ground within limits and a signal that occasionally disappears, which makes a supply or ground fault less likely. Inspect terminal contact force, connector locking, terminal deformation, corrosion, wire fatigue, routing and strain; tiny relative movement between contacts can cause fretting corrosion and raise resistance under vibration and thermal cycling. Moving one low-voltage harness section under controlled conditions makes the signal drop, while the sensor itself tests normal. After repair by the OEM procedure, repeat the original conditions and verify signal stability, correct sensor response, no dropout, no recurrence of the warning and no related DTCs. The waveform gave the first evidence, circuit tests isolated the area, inspection confirmed the mechanism and the repair was validated under the original fault conditions.
