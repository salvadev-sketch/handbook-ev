# 6.44 Oscilloscope Diagnostics, Triggering and Waveform Analysis
A multimeter gives a momentary or average value. An **oscilloscope** shows voltage against time, so it can examine sensor and actuator signals, PWM, CAN and LIN, resolver signals, noise and intermittent faults.
> Never connect an ordinary grounded probe to an HV traction circuit or inverter phase output. HV measurement needs rated, isolated differential probes, approved procedures, equipment and training. Check voltage, common-mode, bandwidth and CAT ratings, and never defeat protective earth to make an instrument "isolated".
## 6.44.1 Controls
|Control|Function
|Volts/div, time/div|Vertical and horizontal scale
|Trigger level and slope|Voltage and edge at which capture starts
|Channel, coupling|Input, and AC or DC coupling
|Sample rate, record length|Samples per second and number stored
$$V=\mathrm{divisions}\times\mathrm{volts/div}
### Worked calculations
A trace 2.5 divisions high at 2 V per division:
$$V=2.5\times 2=5\ \mathrm{V}
A sensor waveform with period T = 2 ms = 0.002 s:
$$f=\frac{1}{T}=\frac{1}{0.002}=500\ \mathrm{Hz}
Where f = frequency (Hz) and T = period (s).
**DC coupling** shows the whole signal and is the normal starting point because the actual level matters. **AC coupling** removes the DC part, useful for small ripple or noise on a DC signal.
!img:p2555_0 A captured square wave (file title indicates a Hall-effect signal). Read level, period, duty cycle and missing or irregular pulses.
## 6.44.2 Triggering and capture
The trigger tells the instrument when to display or store, holding a repetitive wave still or catching a rare event.
|Trigger|Captures
|Rising or falling edge|Crossing a threshold in that direction
|Pulse width|Pulses too long or too short
|Glitch|Short unwanted pulses
|Pattern|A digital pattern
|Timeout|Missing transitions
For a pump that stops occasionally, a pulse-width trigger can catch a brief abnormal PWM pulse. **Single-shot**, **pre-trigger** and **post-trigger** recording and long logging keep what happened around the event; a 5 ms reference dropout during vibration is easily missed by a multimeter.
Sampling and Nyquist limits are in 6.25.3: an instrument sampling at 10 MS/s takes 10,000,000 samples each second. Analog bandwidth and probe bandwidth also matter.
## 6.44.3 Edges and two channels
**Rise time** is usually measured from 10% to 90% of the step, **fall time** from 90% to 10%. Slow edges can come from capacitance, termination, a weak driver, long or damaged wiring or probe loading; very fast edges can cause interference.
Capture related signals together, for example both pedal channels: smooth change, correct relationship, dropout or noise on one only. They need not show equal voltages. PWM duty cycle and CAN levels are covered in 6.2.9 and 6.13.
!img:p2554_1 A slowly changing analog signal rising, holding and falling smoothly. Dropouts or spikes during such a sweep are the faults to look for.
## 6.44.4 Simulated case: intermittent coolant pump
The pump runs when stationary but sometimes stops while driving; no permanent DTC and the commanded duty cycle looks normal. Identify supply, ground, control and feedback from the diagram, capture the low-voltage control signal with a suitable trigger and compare it with feedback.
|If|Investigate
|PWM disappears|ECU command, wiring, enable conditions
|PWM correct, pump stops|Supply, ground, motor and pump electronics
|Supply collapses|Power circuit and connections
# 6.45 Sensor Correlation, Substitution and Redundancy Testing
A sensor can produce a normal-looking signal and still report the wrong value; a wrong battery temperature can change the BMS power limits. Verify three things: **is it connected correctly, is its output accurate, and does it agree with related measurements?** Electrical and physical plausibility, redundant pedal channels and shared references are explained in 6.23 and 6.2.10.
## 6.45.1 Redundancy arrangements
|Architecture|Description
|Dual or triple channel|Two or three independent signals
|Diverse redundancy|Different technologies measure the same quantity
|Sensor plus model|Measurement compared with an ECU estimate
The illustrative pedal table is APP2 = 0.5 × APP1: 0.5/0.25 V at 0%, 1.5/0.75 V at 25%, 2.5/1.25 V at 50%, 3.5/1.75 V at 75% and 4.5/2.25 V at 100%. Some systems use inverse or differently scaled signals.
## 6.45.2 Sensor DTC categories
|Category|Meaning
|Circuit low / high|Signal below or above the expected electrical range
|Circuit malfunction, intermittent|Abnormal or unstable electrical behaviour
|Range / performance|Signal present but not behaving as expected
|Plausibility|Conflicts with another measurement
|Reference or ground fault|Supply or return abnormal
|Communication fault|Digital sensor data unavailable
A battery temperature shown as −40 °C may indicate an open or electrical fault in some designs rather than a real temperature.
## 6.45.3 Substitution and reference testing
|Method|How
|Known-good sensor|Identical verified part number; compare data, stability, DTCs and operation
|Approved simulation|Generate a specified input to separate sensor from wiring or ECU input
|Independent instrument|Compare with a calibrated probe, gauge or speed reference; often the safest first step
> Never inject an arbitrary voltage into an ECU input. Confirm circuit type, permitted range and procedure first.
Response also depends on sensor construction, thermal mass, inertia, filtering and sampling. Slow change alone is not a reason to replace a sensor.
## 6.45.4 Simulated cases
### Battery temperature disagreement
Charging power is restricted. Sensors read 26, 27 and **84 °C**; coolant inlet and outlet are 25 and 26 °C. Candidates are sensor 3, its wiring, terminals, reference or ground, or a **real local hot spot**. Establish first, by approved methods, whether the hot spot exists; then test the circuit against specification. If the temperature is real, investigate thermal management under HV safety procedure.
> Never bypass a battery temperature sensor or defeat BMS thermal protection to restore charging.
### Resolver dropouts
At 2,500 rpm the resolver position drops out intermittently and torque is restricted. Check excitation and output signals, connector and shielding, continuity, waveform quality, correlation of position and speed, inverter supply and ground, and freeze frames.
**Sequence:** identify the sensor and specifications, record data, compare with the physical condition, test electrically, correlate, substitute only by approved means, and confirm the repair under the original conditions.
# 6.46 Actuator Driver and Output-Stage Diagnosis
Actuator types, low-side, high-side and H-bridge drivers, PWM and feedback are covered in 6.3. This chapter separates **command**, **electrical output** and **physical response**.
!img:p2560_0 An ECU board with power and interface devices identified, including MOSFETs, IGBTs and EEPROM. Identification is board specific.
|Observation|Investigate
|No command|Enable conditions, ECU logic, DTC inhibition
|Command, no output|Driver, ECU supply, wiring
|Output, no current|Open circuit or disconnected load
|Excessive current|Short, overload, binding
|Normal current, no movement|Mechanical or internal actuator failure
|Movement incorrect|Feedback, calibration, obstruction
|Repeated shutdown|Driver protection or unstable supply
## 6.46.1 Current and power
$$I=\frac{V}{R}\qquad P=V\times I
Where I = current (A), V = voltage (V), R = resistance (Ω), P = power (W). The first applies to a simple resistive load; motors and solenoids are inductive, so their current changes with time.
### Worked calculations
Given: 12 V across 6 Ω; and an actuator drawing 3 A at 12 V.
$$I=\frac{12}{6}=2\ \mathrm{A}
$$P=12\times 3=36\ \mathrm{W}
In a current trace, a high start current that never falls suggests the motor is not accelerating or is overloaded. Compare with OEM waveforms where available.
## 6.46.2 Contactor driver sequence
+ The controller checks safety conditions and closes the precharge contactor according to the OEM sequence.
+ DC-link capacitor voltage rises and precharge completion is verified.
+ Main contactors close in the specified order and the precharge path opens.
The system includes main and precharge contactors, coil drivers, auxiliary feedback and voltage monitoring. Feedback that does not match the command may raise a performance fault. The exact closing order is OEM specific.
> Never energise contactor coils manually, bypass interlocks or probe HV contactor circuits without the approved isolation and test procedure. Keep coil-control diagnosis separate from HV contact diagnosis.
## 6.46.3 Simulated case: coolant pump not working
Command 75%, feedback 0 rpm, coolant 42 °C, intermittent DTC. Verify command and activation conditions, supply and ground under load, the control signal and current. No supply points to fuse, relay, wiring or driver; supply and command without current to an open winding or electronics; excess current to seizure or overload; current without flow to the pump's mechanics, air or blockage. Confirm circulation after repair.
# 6.47 Load Testing, Dynamic Voltage Drop and Driver Protection
A circuit can show normal voltage with no load and fail when current flows. A **static** test measures with the load inactive or stable; a **dynamic** test measures while the actuator operates.
|Condition|Voltage at the actuator (illustrative)
|No load|12.5 V
|Operating|9.2 V
|Difference|3.3 V
## 6.47.1 Drop and heat
### Worked calculation
Given: 5 A through 0.4 Ω of extra connector resistance.
$$V=I\times R=5\times 0.4=2\ \mathrm{V}
$$P=I^{2}R=5^{2}\times 0.4=10\ \mathrm{W}
Interpretation: 2 V is lost to the load and 10 W heats the connector.
Test **both sides** while operating: positive side from battery positive to the actuator feed, ground side from actuator ground to battery negative (method and figure in 6.6.6).
$$V_{wiring}=V_{positive}+V_{ground}=0.3+1.8=2.1\ \mathrm{V}
Interpretation: the ground side dominates; check terminals, fasteners, wiring and ECU or chassis ground. Use manufacturer limits.
## 6.47.2 Driver protection
Smart drivers may provide overcurrent, short-circuit, thermal, open-load, undervoltage lockout, overvoltage protection and current limiting. A driver that has switched off in response to an external fault is not defective. Fit a replacement ECU only after the external circuit is proven, or it may be damaged too.
## 6.47.3 Inductive loads
$$V=L\frac{di}{dt}
Where V = induced voltage (V), L = inductance (H), di/dt = rate of current change (A/s). Fast switch-off produces a high spike, suppressed by flyback or TVS diodes, active clamping, snubbers or driver-integrated protection (6.3.9).
> Do not add a flyback diode to an ECU-controlled circuit without checking the OEM design; it can alter switching or interfere with diagnostics.
## 6.47.4 Reading driver measurements
**High-side:** command on, supply 12.4 V, output 0 V and short-circuit protection active can mean a shorted wire, a shorted actuator, excessive current or a driver fault; check the external circuit first. **Low-side:** the output terminal is near ground when on and may rise towards supply through the load when off, so an off-state voltage is not necessarily a fault.
Watch output voltage on one channel and current on another with a suitable current probe: does current start with the output, become excessive, or does the supply collapse?
|Electrical input (12 V)|Power
|4 A, normal operation|48 W
|9 A, unexpected rise|Investigate binding, overload, supply or internal fault
## 6.47.5 Simulated case: cooling fan stops after 15 seconds
Command 80%, intermittent feedback, output overcurrent DTC, battery 12.5 V. Current is 6 A at first and 11 A after 10 seconds, then the output switches off. The load is rising: check bearings, obstruction, motor damage, the fan assembly, voltage drops and connections. After repair verify stable current, fan speed and no further protection events.
# 6.48 Shared Supplies, Grounds and Multiple-ECU Faults
One poor supply or ground connection can disturb several ECUs and sensors at once. Ground types, offsets and drop testing are in 6.6; reference failures in 6.5.11; brownout in 6.7.
## 6.48.1 Common dependencies
|Controller|Possible shared dependency
|VCU|Low-voltage distribution
|BMS|Battery controller supply
|Thermal ECU|Auxiliary supply distribution
|Brake ECU|Protected supply
|Gateway|Ignition or wake-up supply
Architectures differ. A poor joint at a fuse box, relay, distribution connector or ground point can produce several warnings, many communication DTCs, modules missing, loss of READY and resets during acceleration or load switching.
|Observation|Possible common cause
|Several ECUs reset together|Shared supply or ground
|Several lose communication|Network segment, gateway or supply
|Several sensors read low|Shared reference
|Faults start with the fan|Load-related supply or ground disturbance
|Only one ECU disappears|Its own supply, ground, connector or internal fault
The first fault in time is often more useful than the largest number of DTCs, allowing for timestamp and logging delays.
## 6.48.2 Measurement
### Worked calculations
Given: 0.05 Ω ground connection, 8 A.
$$V=8\times 0.05=0.4\ \mathrm{V}
Given: measured drop 0.25 V at 5 A; estimate the resistance.
$$R=\frac{V}{I}=\frac{0.25}{5}=0.05\ \mathrm{\Omega}
Interpretation: a simplified estimate; a real path may include several resistive and inductive elements.
|Shared 5 V reference (illustrative)|Voltage
|Normal|5.0 V
|Fault beginning|3.2 V
|Severe short|0.8 V
Find the sensors on the reference from the diagram, measure, isolate branches by OEM procedure, repair and confirm all signals recover. On a scope, watch ECU supply and ground and trigger on supply falling below a chosen level to see whether an interruption coincides with a motor starting.
## 6.48.3 Simulated case: intermittent loss of READY
The VCU records interrupted communication, the BMS undervoltage, the thermal ECU lost communication and the gateway an ECU timeout. Four reports do not mean four bad ECUs. Compare timing and reset records, find shared supply and ground points, monitor them under the reproducing load and inspect fuse-box terminals and connectors. A brief collapse at a common distribution connection when an auxiliary load activates shows a supply-path fault. Repair, then verify supply, ground, READY and communication.
# 6.49 Electromagnetic Interference and Signal Integrity
**EMI** is unwanted electromagnetic energy that disturbs a system. **EMC** is the ability to work in that environment without causing unacceptable interference. **Emissions** are what a device produces; **immunity** (or susceptibility) describes how it withstands disturbance. An EV must control both. Sources include inverters, DC-DC converters, on-board chargers, motors, contactors, switching supplies and poorly routed wiring.
## 6.49.1 Coupling
|Mechanism|How noise arrives
|Conducted|Along shared conductors: supply noise, ground disturbance, converter ripple
|Capacitive|A changing voltage injects current across stray capacitance
|Inductive|A changing current induces voltage in a nearby conductor
$$I=C\frac{dV}{dt}\qquad V=M\frac{di}{dt}
Where I = coupled current (A), C = mutual capacitance (F), dV/dt = rate of voltage change (V/s), V = induced voltage (V), M = mutual inductance (H), di/dt = rate of current change (A/s).
Inverters create high dv/dt and di/dt, harmonics, common-mode currents and fields. Faster silicon carbide switching can cut losses but makes EMC design harder. A fault that appears only under acceleration may be interference rather than a bad sensor.
## 6.49.2 Differential and common mode
|Feature|Differential mode|Common mode
|Noise appears|Between the two conductors|Equally on both, against chassis or ground
|Main concern|Signal interpretation|Transceiver common-mode limit
|Mitigation|Balanced wiring, filtering|Shielding, grounding, common-mode filtering
A **ground loop** arises where multiple ground paths let unwanted current circulate, giving reference differences, noise and correlated sensor errors. Do not add or move grounds experimentally.
## 6.49.3 Wiring protection and filtering
!img:p2564_0 A CAN twisted pair with a terminator at each end and short branch lines to the nodes. Twisting reduces loop area so noise affects both wires similarly.
**Shields** of braid or foil reduce coupling. They may be terminated at one end, both ends or through a specified network: **there is no universal one-end rule**; follow the OEM design.
|Filter part|Effect
|Capacitor|Path for selected high-frequency noise
|Inductor|Opposes current changes
|Common-mode choke|Impedes common-mode current with little effect on the wanted differential current
|Ferrite bead|Impedes high-frequency noise
|RC filter|Reduces unwanted signal frequencies (6.24.3)
!img:p366_0 A general filtering example at a USB/IEEE 1394 power input (not a vehicle circuit): common-mode chokes, a ferrite bead and a three-terminal capacitor.
!img:p2505_0 A typical on-board charger chain: an EMI filter at the AC input ahead of power factor correction and the isolated DC-DC converter.
## 6.49.4 Signal integrity and diagnosis
Reflections, noise, attenuation, crosstalk, poor termination, capacitance, wiring and connector damage cause overshoot, undershoot, ringing and slow edges, giving intermittent errors although the average voltage looks normal. CAN checks are in 6.13.
+ Reproduce the fault and note the operating condition.
+ Identify the affected signals, ECUs or networks.
+ Inspect routing, shielding, twisting and connectors.
+ Check supply and ground under the same condition.
+ Capture the signals and compare with known-good data.
+ Find the coupling path, repair and verify under the original conditions.
### Simulated case: faults only during heavy acceleration
No fault at rest or light load. Under heavy acceleration a sensor DTC and communication error appear, torque is briefly restricted, then recovery. Reproduce safely, check signal wiring against high-current conductors and OEM routing, capture sensor, network and supply together and find what coincides: shield, twisted pair, ground offset, conducted noise, connector, supply, sensor or ECU.
