# 6.27 Control Algorithms and Closed-Loop Regulation
Open-loop and closed-loop control were introduced in 6.1.2. An open-loop pump command of 50% duty cycle expects a certain flow but cannot correct it if the pump is worn or obstructed. A closed loop measures the result and modifies the command: motor speed, battery temperature, DC-DC voltage, pump speed, charging current, torque and cabin temperature.
!loop Closed-loop control. Schematic prepared for this handbook.
## 6.27.1 Setpoint, feedback and error
$$e(t)=r(t)-y(t)
Where e = control error, r = setpoint (desired value), y = measured output (feedback).
### Worked calculation
Given: battery target 30 °C, actual 38 °C.
$$e=30-38=-8\ \mathrm{^{\circ}C}
Interpretation: with this sign convention a negative error means too hot, so cooling demand rises. The size of the error falls as temperature approaches target.
## 6.27.2 PID control
$$u(t)=K_{p}e(t)+K_{i}\int e(t)\,dt+K_{d}\frac{de(t)}{dt}
Where u = controller output, e = error, K_p, K_i, K_d = proportional, integral and derivative gains, t = time.
|Action|Responds to|Main advantage|Main risk
|P|Present error|Fast correction|Steady-state error or oscillation
|I|Accumulated error|Removes persistent error|Windup, slow recovery
|D|Rate of change|Damping, anticipation|Amplifies noise
- **Proportional:** more gain reacts faster but too much oscillates; too little is slow and weak. With K_p = 5, a 10 °C error magnitude gives 5 × 10 = 50 control units and 4 °C gives 20.
- **Integral:** a DC-DC output stuck at 13.5 V against a 14.0 V target accumulates the 0.5 V error until the command corrects it. It helps with persistent voltage, speed, temperature or charging-current shortfalls.
- **Derivative:** with temperature falling 45, 42, 39, 36 °C at one-second steps, it can ease the command before overshoot. It needs filtering, and many automotive loops use PI, modified PID, feedforward or other strategies.
### Worked calculation: controller output
Given: e = 4, K_p = 3, integral contribution I = 5, derivative contribution D = −2.
$$P=K_{p}\times e=3\times 4=12
$$u=P+I+D=12+5-2=15
Interpretation: 15 control units before limits and scaling.
## 6.27.3 Integral windup
If a coolant pump is already at 100% and the battery is still at 50 °C against 30 °C, a controller that keeps integrating builds a huge integral term. It then holds maximum cooling long after temperature falls: overshoot, delay, oscillation and wasted energy. **Anti-windup** methods include clamping, conditional integration, back-calculation and limiting or resetting the integrator.
## 6.27.4 Speed loops, loop rate and stability
$$e=\omega_{target}-\omega_{actual}
Where ω = motor speed (rpm). A 4,000 rpm target with 3,500 rpm actual gives 500 rpm. The resulting torque command is still subject to battery, motor, current, temperature, traction and operating limits. Traction inverters use layered control such as field-oriented control with current and speed loops.
|Function (illustrative)|Relative loop speed
|Cabin temperature|Slow
|Battery thermal|Slow to moderate
|Vehicle torque coordination|Moderate to fast
|Motor speed|Fast
|Inverter current|Very fast
|Hardware overcurrent protection|Extremely fast
Too slow a loop misses disturbances; needlessly fast wastes processor time and passes noise. An aggressive pump loop can swing coolant 32, 27, 33 °C around a 30 °C target. Causes include excess gain, delayed or badly placed feedback, thermal inertia, over-filtering, wrong timing or faulty actuator feedback.
## 6.27.5 Simulated case: pump warning during fast charging
|Parameter|Reading
|Battery temperature / target|39 °C / 30 °C
|Pump command|95%
|Pump feedback|48%
|Coolant temperature|37 °C
The error is −9 °C, the command is near its limit and the pump is not following. Check command, feedback, supply, ground and voltage drop, coolant level, flow, restriction and air, then the pump driver, speed feedback and any protective limit. A command is not proof of physical action.
# 6.28 Operating Modes, State Machines and Fail-Safe
An ECU behaves differently according to ignition, sensors, HV status, communication, temperature, faults and safety requirements. **Modes** reduce standby current, protect components, sequence activation, permit functions only when valid and shut down safely.
|BMS mode (example)|Function
|Sleep, standby|Minimum energy, waiting
|Wake-up|Initial checks
|Normal, drive, charging|Monitoring, limits, control
|Fault|Manage abnormalities
|Shutdown|Controlled deactivation
## 6.28.1 State machines
A state machine defines states, entry and exit conditions, transitions and actions. Transitions happen only when programmed logic permits them.
!states Simplified BMS state machine; real machines add charging, precharge, contactor, balancing and isolation states. Prepared for this handbook.
A wake-up request does **not** authorise operation: the ECU may check itself and remain in standby. Entering normal operation may need completed initialisation, valid voltage and sensors, communication and no blocking fault. Active returns to sleep or shutdown when a shutdown is requested and safe conditions are met; a recovered fault may lead to ready or restricted operation.
## 6.28.2 Enable conditions and interlocks
An **enable condition** is a software requirement that must be true before a function operates. An **interlock** prevents operation when a safety condition is not met, by electrical, mechanical or software means.
|Inverter enable condition (illustrative)|Required
|Start authorisation|Valid
|HV battery and DC bus voltage|Available, in range
|HV interlock (HVIL) and isolation|Valid and acceptable
|Communication and position signal|Valid
|Critical inverter faults|None
|Torque request|Valid
A torque request alone will not be executed without these. Interlock examples are HVIL interruption blocking HV, brake and accelerator logic preventing unintended torque and charge-connector locking.
## 6.28.3 Fail-safe, fail-operational and degraded modes
**Fail-safe** moves toward a defined safer condition. **Fail-operational** keeps an essential function despite a fault through redundancy, for example in steering, braking or automated driving. **Degraded mode** continues with reduced capability and is not automatically safe in every situation.
!img:p2656_1 A fail-operational unit built from two fail-silent units, each with its own supply, supervisor (system basis chip) and microcontroller.
|Response|Effect
|Torque or power limitation|Less motor torque, discharge or charge power
|Function inhibition|One function disabled
|Thermal protection|Output reduced
|Communication fallback|Valid alternative or restricted strategy
|Controlled shutdown, HV isolation|Deactivate; disconnect HV where required
- **Battery overheating:** reduce charge and discharge power, cool, request less vehicle power, shut down HV if severity requires.
- **Inverter overtemperature:** reduce torque and switching capability; disable if necessary.
- **Critical sensor failure:** reject bad data, use a valid redundant or conservative value if permitted, otherwise disable the function.
|Fault level (illustrative)|Reaction
|1: minor|Record or warn; normal operation may continue
|2: functional limitation|Restrict power, charging, cooling or functions
|3: critical|Immediate inhibition or controlled shutdown
The reaction also depends on duration, frequency, operating state, validity, redundancy, speed, temperature and whether the fault is intermittent.
## 6.28.4 Recovery, sleep and wake
A fault disappearing need not restore normal operation. Recovery may need valid data, restored communication, temperature below a recovery threshold, stable voltage, a fault-free period, an ignition cycle or a service procedure. An inverter that limited torque at 105 °C may, at 85 °C, confirm sensor validity and other faults before restoring torque gradually.
Sleep and wake-up sources are covered in 6.4.11 and 6.5.8. Failure to sleep may come from repeated waking, network traffic, a door or hood signal, a module staying active, software or hardware; identify which ECU is responsible.
## 6.28.5 Diagnosis and case
Identify the **current state**, the **requested state**, the missing enable condition and why the transition fails; then test that circuit, signal or software condition and validate the transition.
### Simulated case: EV will not enter READY
LV supply, VCU and BMS communication, HV voltage, isolation and HVIL are acceptable, but contactor feedback does not match and drive authorisation is withheld. The sequence stops during HV activation. Causes include a contactor not closing, coil, feedback or driver fault, welded-contact detection, sequence or precharge failure. Compare command with feedback and review precharge data.
> Never force contactors, bypass the HVIL or force READY. The refused transition may be a critical protection.
# 6.29 Fault Dependency Analysis and Revalidation
Do not treat every DTC as independent. Work out which systems depend on which, for example BMS, then VCU, inverter and motor. If the BMS stops granting discharge permission, the VCU limits torque and the inverter may report a restriction. Those are consequences.
Ask: which fault came first; which ECU detected the original condition; who depends on its data; which faults are causes and which consequences; and what single test separates the likely causes?
## 6.29.1 Simulated case: READY not available
|ECU|DTC
|VCU|BMS communication failure
|BMS|Low-voltage supply abnormal
|Inverter|Torque enable unavailable
|Gateway|Communication loss with powertrain ECU
The VCU needs BMS status, discharge permission, readiness, voltage, current and protection state. Testing the 12 V battery, supply during wake-up, ground drop, fuses and BMS connector shows the supply collapsing through a high-resistance connection. After repair confirm stable voltage under load, communication, BMS status, enable conditions, READY and absence of DTCs.
## 6.29.2 Correct sequence
+ Scan and save all DTCs, status, freeze frames and live data.
+ Find the primary fault, prioritising safety and system impact, and repair it.
+ Clear codes only as the OEM procedure allows.
+ Run the required tests and operating cycles, confirm no return and record the repair.
A code may return because the fault remains, the repair missed the cause, an adaptation is incomplete, another fault triggers it or verification has not finished.
# 6.30 Software Architecture and Firmware
**Embedded software** runs inside a dedicated device under strict timing, electrical, thermal and safety requirements: BMS, VCU, motor control, inverter, on-board charger, DC-DC, ABS/ESC and thermal control.
|Layer|Role
|Input drivers|Sensors and network messages
|Application software|Control logic, calculations, fault monitoring
|Microcontroller|CPU, RAM, flash execute the code
|Output drivers|Pumps, relays, contactors, motors

|Software element|Meaning
|Firmware|Stored code for low-level hardware operation: initialisation, boot, peripherals, drivers
|Bootloader|Starts the ECU and supports programming
|Application software|Vehicle functions such as state of charge, torque, regeneration, charge limits, pumps
|Calibration data|Thresholds, torque and charge limits, scaling, control parameters
|Diagnostic software|Fault detection and communication
Divisions vary between manufacturers. A calibration change can alter behaviour without replacing the program. The CPU repeatedly **fetches, decodes, executes and stores** instructions (6.4.5). Bootloader and startup are described in 6.9.2; programming follows in 6.31.
## 6.30.1 Platforms
**Bare-metal** software runs a main loop directly on the microcontroller: initialise, read, calculate, output, check faults, repeat. Complex controllers use a real-time operating system (6.41). **AUTOSAR Classic** serves deeply embedded real-time systems and **AUTOSAR Adaptive** more powerful, service-oriented computing platforms. AUTOSAR is a standardised architecture, not itself an operating system.
!img:p2701_1 Layered AUTOSAR Classic software architecture above the ECU hardware.
|Timing term|Meaning
|Latency|Time from event to response
|Execution time|Time to complete a task
|Sampling interval|Time between measurements
|Deadline|Latest permitted completion
|Determinism|Predictability of timing
## 6.30.2 Versions and compatibility
Record ECU part number, hardware and software versions, calibration ID, programming date where available and configuration. Controllers may require a particular software combination.
|ECU (illustrative only)|Installed|Required
|BMS|2.1|2.3
|Inverter|4.0|4.0
|Vehicle controller|3.2|3.4
|Charging controller|1.8|1.9
An available update does not by itself mean reprogramming is needed; confirm the vehicle-specific requirement.
## 6.30.3 Software failures
|Failure|Possible symptom
|Application crash|Function stops
|Wrong calibration|Incorrect response
|Memory corruption|Startup failure
|Communication task failure|Missing or late messages
|Task overrun|Missed deadlines
|Watchdog reset|Repeated restarts
|Incompatible firmware|Communication or function errors
|Interrupted programming|No normal start
### Simulated case: intermittent loss of READY
VCU communication drops, 12 V is stable, CAN wiring and termination pass and the VCU shows repeated resets. Check supply and ground under load, reset cause and watchdog records, software faults, version compatibility, CAN around the event and OEM bulletins. Do not flash merely because a module resets.
### Simulated case: replacement inverter ECU
No traction after replacement. The inverter communicates but its software differs from the expected configuration and a configuration DTC is stored. Record part and hardware numbers, read software and calibration IDs, check OEM compatibility, complete required coding and adaptation, then verify. A mismatch does not prove that programming alone will cure the fault.
# 6.41 Real-Time Operating Systems, Tasks and Interrupts
A controller reads signals, computes torque, communicates, monitors safety and drives outputs within time limits. A **real-time operating system (RTOS)** organises this predictably. Real time means meeting the deadline, not merely being fast.
## 6.41.1 Tasks and scheduling
|Task (illustrative)|Priority|Period
|Safety monitoring|Very high|1 ms
|Motor torque control|High|1 ms
|Battery limit processing|High|10 ms
|CAN message processing|Medium|10 ms
|Diagnostics|Low|100 ms
Thermal monitoring may run every 100 ms. A higher-priority task can pre-empt a lower one if configured.
$$f=\frac{1}{T}
Where f = execution frequency (Hz), T = period (s).
### Worked calculation
Given: T = 1 ms = 0.001 s.
$$f=\frac{1}{0.001}=1000\ \mathrm{Hz}
**Period** is the time between releases, **execution time** the processor time needed, **deadline** the latest completion and **response time** release to completion. A task released every 5 ms with a 4 ms deadline and 2 ms execution, running at once, leaves 2 ms margin.
## 6.41.2 Interrupts and context switches
An **interrupt** redirects the processor to an event; its handler is the interrupt service routine (ISR). Sources include timers, ADC completion, CAN, overcurrent and hardware faults. Priority typically runs from critical hardware fault, motor timer and ADC down to CAN and diagnostics. Critical protection may also use independent hardware. Too many interrupts consume processor time.
!img:p2703_0 Interrupt handling: detection, saving registers, the service routine and return to the main program.
A single core runs one instruction stream; a **context switch** saves one task's registers, program counter, stack pointer and status and restores another's. Switching costs time. Some controllers use several cores.
## 6.41.3 Overrun and shared resources
If a task budgeted at 1 ms takes 1.8 ms it overruns: late torque updates, missed deadlines, communication delay, watchdog events or degraded mode. Causes include heavy calculation, loops, interrupt load, processor overload, resource contention and defects.
|Mechanism|Purpose
|Mutex|Exclusive access to a resource
|Semaphore, event flag|Coordinate or signal events
|Queue|Pass messages between tasks
|Critical section|Protect a short code section
Without synchronisation a task may read data while another changes it. **Priority inversion** delays a high-priority task behind a low-priority resource holder (priority inheritance can help). **Deadlock** leaves tasks waiting on each other and can end in a watchdog timeout.
## 6.41.4 Simulated case: brief loss of torque
Battery voltage and inverter are normal, no lasting CAN fault, but the VCU stores watchdog and task-overrun events. Check supply and ground, match the event times to the interruption, check for late messages, review software version and OEM information, apply the approved correction and validate. A watchdog event alone does not prove the RTOS defective.
# 6.42 Functional Safety and ASIL
**Functional safety** is the part of safety that depends on electrical and electronic systems behaving correctly, or responding appropriately, when faults occur. **ISO 26262** covers the lifecycle from concept and hazard analysis through hardware, software, validation, production, operation, service and decommissioning. It does not assume faults never happen.
|System|Possible hazard
|VCU, inverter|Unintended or uncontrolled torque
|BMS|Unsafe battery condition undetected
|Charging|Unsafe charging
|Brakes, steering|Reduced braking; unintended steering torque
|Thermal|No response to excess temperature
## 6.42.1 HARA and ASIL
Hazard analysis and risk assessment (HARA) rates each hazardous event.
|Class|0|1|2|3|4
|Severity S|No injuries|Light or moderate|Severe, survival possible|Life-threatening or fatal|–
|Exposure E|Incredible|Very low|Low|Medium|High
|Controllability C|Controllable in general|Simply|Normally|Difficult or uncontrollable|–
The result is QM (normal quality management, no ASIL required) or ASIL A, B, C or D, with D the most stringent. ASIL belongs to **safety goals**, whose requirements are then allocated to the architecture; it is not a quality grade for an ECU. Example goals: prevent unintended propulsion or steering torque, detect loss of valid brake pressure, prevent unsafe HV activation. An ASIL cannot be assigned from a short example without a complete HARA.
## 6.42.2 Fault, error, failure
!chain How a fault can lead to a failure. Schematic prepared for this handbook.
A fault need not cause a failure: monitoring may catch it first.
## 6.42.3 Safety mechanisms
|Mechanism|Purpose
|Watchdog|Abnormal execution
|Voltage and clock monitoring|Supply and clock faults
|ECC|Detect or correct some memory errors
|CPU lockstep|Compare two execution paths for processor faults
|Range, plausibility, rationality|Bad or inconsistent signals
|Timeout monitoring|Missing messages
|Output monitoring|Abnormal actuator behaviour
|Redundant and independent channels|Separate monitoring or control
Lockstep does not catch every software or system failure. Redundancy does not guarantee safety: common-cause faults can defeat both channels.
Safety components span sensors (pedal, brake pressure, wheel, rotor, battery temperature, HV voltage), ECUs (VCU, BMS, motor, brake, steering, airbag) and actuators (inverter, brake hydraulics, steering motor, contactors, pumps). Contactor monitoring may use command, feedback, voltage on both sides, precharge and weld detection; never diagnose a welded contactor from one reading.
## 6.42.4 Safe state
A **safe state** prevents or reduces hazard: disable unsafe torque, stop charging, inhibit or open contactors, shut off an output. A recoverable battery fault may permit limited power; a critical one initiates the protective response. The BMS sets limits, the VCU coordinates torque and safety response and the inverter executes within limits.
|Functional safety|Reliability
|Prevents unacceptable risk from malfunctions|How consistently a system performs over time
|Safety analysis and requirements|Failure rates, durability, testing
A reliable ECU can still contain a dangerous design fault.
## 6.42.5 Cases and verification
### Simulated case: unexpected torque behaviour
APP channels disagree, the VCU stores a plausibility fault and limits torque. **Do not road-test.** Preserve codes and freeze frames, compare channels, pedal value and torque request, check reference, ground, signals and terminals, repair, and validate correlation and torque behaviour. Never bypass plausibility monitoring or force a torque command.
### Simulated case: pedal connector repair
Channel 1 reads 1.10 V, channel 2 0.85 V (illustrative), correlation failed. A damaged terminal is repaired; supply, ground and both channels are verified and the functional test passes.
After any safety-related repair: confirm the complaint, keep the original data, follow the OEM procedure, complete calibration or initialisation, test the function, recheck data and DTCs, and record vehicle identity and mileage, complaint, initial scan, evidence, root cause, repair, calibration, tests and final status.
