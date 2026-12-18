# 6.31 ECU Programming and Firmware Flashing
**Flashing** writes software data into an ECU's nonvolatile (usually flash) memory to correct a defect or a cybersecurity weakness, improve a function or a control strategy, resolve communication problems, support a replacement module or add approved features. It does **not** repair wiring, sensors or hardware.
## 6.31.1 Five different operations
|Operation|What changes|Example
|Programming (flashing)|Executable software|Updating VCU firmware
|Coding or configuration|Vehicle-specific options|Selecting a battery variant
|Adaptation|Learned or adjustable values|Actuator relearning
|Calibration|Control parameters or reference values|Resolver offset
|Initialisation|Initial reference or state|Steering angle
Manufacturers use these terms differently and one job may need several of them. Calibration data may share flash with the program or sit in a separate area.
## 6.31.2 Programming set-up
|Element|Requirement
|Vehicle and target ECU|Correctly identified
|Software and tool|OEM-approved package, diagnostic software and interface
|Power|Stable, regulated low-voltage support
|Network|CAN, CAN FD, Automotive Ethernet or OEM transport
UDS (Unified Diagnostic Services, ISO 14229) is widely used; DoIP carries diagnostics over IP.
|Format|Purpose
|BIN|Raw binary data
|Intel HEX, S-record|Text form of data with memory addresses
|OEM package|Manufacturer-specific container
A package may hold code, calibration, identification, addresses, integrity data, metadata and signatures. A matching file extension does **not** mean a file suits the ECU. Check hardware part number and revision, vehicle model and variant, software part number, calibration compatibility, applicability and prerequisite versions.
## 6.31.3 UDS services
|Service (representative order)|ID|Purpose
|DiagnosticSessionControl|0x10|Enter programming session
|SecurityAccess|0x27|Authorisation where required
|CommunicationControl|0x28|Manage specified communication
|RequestDownload|0x34|Prepare to receive data
|TransferData|0x36|Send data blocks
|RequestTransferExit|0x37|End the transfer
|RoutineControl|0x31|Run verification or programming routines
|ECUReset|0x11|Restart the ECU
|TesterPresent|0x3E|Keep the session active
This is not a universal sequence. Services, security and routines depend on the ECU.
## 6.31.4 Sequence and block transfer
+ Identify vehicle, ECU and software.
+ Verify package compatibility.
+ Obtain authorisation and enter programming mode.
+ Erase the required areas and transfer blocks.
+ Verify integrity and, where used, the digital signature.
+ Restart, then carry out post-programming checks.
$$N=\frac{D}{B}
Where N = number of blocks, D = total data (bytes), B = block size (bytes).
### Worked calculations
Given: D = 2,000,000 bytes (2 MB), B = 1,000 bytes.
$$N=\frac{2000000}{1000}=2000\ \mathrm{blocks}
Given: a 2 MiB image in 256-byte blocks.
$$D=2\times 1024\times 1024=2097152\ \mathrm{bytes}
$$N=\frac{2097152}{256}=8192\ \mathrm{blocks}
Interpretation: MB and MiB differ. Real transfers add headers, padding and metadata.
## 6.31.5 Power and safety
A supply drop can reset the ECU, stop the transfer, leave flash partly written and require recovery. Programming keeps modules awake and raises current draw.
> Never start programming without the OEM voltage requirement and approved power support. An ordinary battery charger is not necessarily suitable.
Check vehicle, ECU, package, supply and communication; set ignition and operating state as instructed; reduce loads as specified; never disconnect or interrupt. Programming does not normally require opening HV equipment, but BMS or inverter programming can involve interlocks and operating states. Never bypass HVIL or contactor protection.
## 6.31.6 Verification and records
Progress at 100% is not proof. Confirm part, hardware, software and calibration identification and programming status; scan the whole vehicle, recording codes before clearing; complete required coding, initialisation or immobiliser steps; then test the function.
|ECU|Functional checks
|Inverter|Communication, motor position, current and voltage, no faults, torque under approved test
|BMS|Cell voltages, temperatures, current, status, charge permission, related communication
Record complaint, reason for programming, old and new versions, result and DTCs before and after.
|Failure|Possible consequence
|Wrong package|Rejection or incompatibility
|Low voltage, lost communication|Incomplete programming
|Wrong authorisation|Access denied
|Corrupted file|Integrity failure
|Wrong configuration|Functions not working
|Failed post-routine|ECU unavailable or faulty
### Simulated case: VCU update for inverter communication
An approved update addresses a documented loss of communication. Confirm vehicle, VCU part number, current version and applicability; record codes and configuration; provide power support. Afterwards confirm the version, communication, coding, VCU-to-inverter operation and the OEM functional test.
# 6.32 Coding, Configuration and Variant Programming
Correct firmware still behaves wrongly if the configuration does not match the vehicle. **Coding** sets values that tell an ECU which equipment is installed: single or dual motor, battery and inverter variant, charger, brake and regeneration system, heat pump, driver-assistance features, market options and communications.
|ECU|Example configuration
|BMS|Battery chemistry, pack and cell-monitoring arrangement, temperature sensors, current sensor, battery identity
|VCU|Drivetrain architecture
|Inverter|Motor and inverter variant
|OBC|Charging hardware
|Thermal|Heat pump and coolant layout
|ABS/ESC|Brake and vehicle dynamics
|Gateway|Installed nodes and communications
Data may sit in EEPROM, emulated EEPROM, flash sectors, protected partitions or a central vehicle configuration distributed to several ECUs.
## 6.32.1 Replacement modules
+ Confirm part numbers, hardware and firmware compatibility.
+ Save the original configuration where possible.
+ Program if required, with stable supply.
+ Apply the vehicle-specific coding by the approved (possibly online or guided) method.
+ Complete security or component-protection authorisation and adaptations.
+ Read back, scan and function-test.
**VIN association** ties a module to a vehicle. **Component protection** restricts unauthorised replacement modules, for example gateways, infotainment, powertrain and battery controllers. They are not the same thing.
> Never copy coding from another car just because the model name matches, or change values experimentally to silence a warning.
|Configuration error|Possible symptom
|Wrong motor or drivetrain|Torque faults, missing function
|Wrong battery variant|Battery system misconfigured
|Wrong thermal setting|No heating or cooling function
|Wrong gateway list|Missing communication
|Wrong brake setting|Poor regeneration coordination
|Incomplete commissioning|No READY
### Simulated case: replacement VCU, dual-motor car
The VCU communicates and was programmed, the front inverter is recognised, the rear is not and drive is unavailable. Check hardware, firmware, variant coding, rear inverter network identity, commissioning and authorisations before suspecting the inverter. The variant setting is found wrong and corrected.
# 6.33 Adaptation, Initialisation and Calibration
**Adaptation** learns or updates operating values; **initialisation** establishes a first reference; **calibration** relates a physical condition to the value the electronics interpret. They may be needed after component or ECU replacement, mechanical repair, software update or loss of learned data.
|Replaced or serviced|Possible procedure
|Accelerator pedal|Range or plausibility initialisation
|Motor or resolver|Position calibration
|Current sensor|Zero-offset learning
|Steering angle sensor, steering|Angle or position learning
|Brake pressure sensor, actuator|Zero-point calibration, initialisation
|Coolant valve, pump|Position learning, pump test, filling and bleeding
|HVAC flap actuator|End-stop learning
|Battery module or pack|OEM BMS commissioning
## 6.33.1 Offset learning
$$I_{corr}=I_{meas}-I_{offset}
Where I_corr = corrected current, I_meas = measured current, I_offset = learned zero error (A).
### Worked calculation
Given: true current 0 A, indication +0.4 A, so the offset is 0.4 A.
$$I_{corr}=0.4-0.4=0\ \mathrm{A}
Why it matters: coulomb counting accumulates current error.
$$SoC_{new}=SoC_{old}+\frac{I\,\Delta t}{C}\times 100
Where SoC = state of charge (%), I = current (A) with the defined sign convention, Δt = time (h), C = usable capacity (Ah). See also 6.26.2.
## 6.33.2 Accelerator pedal
The source lists illustrative channel pairs of 0.50 and 0.25 V released, 1.50 and 0.75 V half pressed and 4.50 and 2.25 V fully pressed. The 2:1 channel ratio is consistent. Note that 1.50 V is not midway between 0.50 and 4.50 V, unlike the linear example in 6.23.1, so do not assume where "half pedal" lies. Adaptation cannot repair a damaged sensor or open circuit.
## 6.33.3 Resolver calibration
A resolver gives sine and cosine signals from which the inverter finds rotor angle and orients the stator current.
$$\theta_{e}=p\,\theta_{m}
$$\theta_{control}=p\,\theta_{m}+\theta_{offset}
Where θ_e = electrical angle, θ_m = mechanical angle, p = number of pole pairs, θ_offset = calibrated offset. Conventions differ between motors.
A wrong angle can cause reduced torque, high current, poor efficiency, vibration, DTCs or no propulsion. Calibration changes a parameter and may leave the software version unchanged.
## 6.33.4 HVAC flap and battery learning
To learn a flap, the controller drives to one end, sets the reference, drives to the other, stores the range and confirms movement. Some BMSs update capacity or resistance estimates from cell voltage, current, temperature and history; not all need a technician routine. Resetting a state-of-health figure does not repair degradation, and battery-health data must never be manipulated to hide it.
## 6.33.5 Procedure, memory wear and cases
Check installation, connectors, supply and signals; meet the OEM operating conditions; run the correct routine for that variant; confirm completion; check live data and DTCs; test. Never invent calibration values. Learned values are held in nonvolatile memory, protected by checksums, redundancy, wear management and validation. Its write endurance is finite, so do not reset or rewrite without reason.
### Simulated case: limited power after motor replacement
READY is available, communication and temperature are normal, a motor-position code is stored and resolver calibration was never done. Verify motor compatibility, resolver wiring and signals and configuration, then calibrate and validate torque. Calibration cannot fix a damaged resolver circuit.
### Simulated case: replacement inverter, no traction
Communication, hardware and firmware are correct; configuration is incomplete and position calibration not done. Complete both by the authorised procedure and verify. The findings do not show failed hardware.
# 6.38 Bootloaders, Flash Architecture and Recovery
The **bootloader** runs before the application (see 6.9.2). It initialises essential hardware, checks image integrity, selects a valid application, supports authorised programming and recovers from interrupted updates.
|Boot step|Action
|1. Power applied, reset|Controller starts from reset
|2. Bootloader runs|Essential initialisation
|3. Check|Integrity and security mechanisms
|4. Select and start|Valid application runs
|5. Initialise|Communication, sensors, actuators, diagnostics
!img:p604_0 One programming arrangement: the primary bootloader (PBL) loads a secondary bootloader (SBL) into RAM to erase and download program code. Designs differ.
## 6.38.1 Flash memory
|Region|Contents
|Bootloader|Startup and programming
|Application|Main control program
|Calibration|Maps and parameters
|Data|Configuration and persistent information
|Reserved|Manufacturer specific
Flash is programmed by **erase, program, verify**. It cannot generally overwrite arbitrary bits as RAM can; erasing works on sectors or blocks. A torque-control program sits in flash while the present torque request and readings sit in RAM.
|Single bank|Dual bank
|One main application area|Active image plus a second area
|Update may erase the running program first|New image written and validated before activation
|Recovery relies on a protected bootloader|May return to the previous image if the boot manager supports it
Dual bank improves recovery but does not guarantee rollback.
## 6.38.2 Integrity and authenticity
|Mechanism|Purpose
|Checksum, CRC|Detect accidental corruption
|Hash|Digest of the data
|Digital signature|Establish authenticity and integrity
|Secure boot|Verify before execution
|Anti-rollback|Block unauthorised older software where implemented
A CRC cannot show that software came from the manufacturer.
!img:p602_c Updating the flash bootloader itself (one supplier's concept): a temporary updater replaces it, after which the application is downloaded again. FBL = flash bootloader.
## 6.38.3 Interrupted programming
The old application may be erased and the new one incomplete, unverified or not activated. Symptoms: no normal communication, bootloader-only response, application-invalid or integrity errors, no READY. Causes include low 12 V, a disconnected cable, network or computer failure, a wrong package or an internal fault.
+ Identify part and hardware revision; record accessible identification and fault records.
+ Stabilise the supply and confirm interface and network route.
+ Establish whether the ECU is in application, bootloader or recovery mode.
+ Obtain the correct approved firmware and follow the OEM recovery method uninterrupted.
+ Code and initialise, then verify communication, DTCs and operation.
If the bootloader is damaged or silent, specialist equipment or replacement may be needed. Never try unofficial memory writing on a safety-critical ECU.
### Simulated case: VCU will not start after an update
Communication was interrupted during a BEV update. The application is silent, the bootloader responds and 12 V is stable. The application is probably invalid or inactive; this does not show failed hardware. Recover through the bootloader and validate READY and powertrain communication.
# 6.39 Software Compatibility, Versions and Calibration Data
A module can communicate and hold valid firmware yet be incompatible with its hardware, vehicle or partner ECUs. Two identical-looking VCUs may differ.
|Identifier|Meaning
|ECU part number|Controller assembly
|Hardware number and revision|Electronics generation
|Software part number and version|Installed package and release
|Bootloader version|Startup software
|Calibration ID|Dataset
|VIN association|Assigned vehicle where applicable
UDS service 0x22, ReadDataByIdentifier, can read manufacturer-defined identification.
## 6.39.1 Firmware and calibration
Firmware holds algorithms (torque control, battery monitoring, contactor logic); calibration holds limits, thresholds, scaling, gains and maps.
|Battery temperature (hypothetical)|SoC|Permitted discharge power
|−10 °C|50%|20 kW
|10 °C|50%|80 kW
|25 °C|50%|120 kW
|45 °C|50%|70 kW
Actual limits also depend on cell voltage, current, thermal state and hardware.
$$I_{calc}=R\times k
Where I_calc = calculated current (A), R = raw count, k = scale factor (A per count).
### Worked calculation: scaling error
Given: R = 1,000; correct k = 0.1 A per count; wrong k = 0.12.
$$I_{calc}=1000\times 0.1=100\ \mathrm{A}
$$I_{calc}=1000\times 0.12=120\ \mathrm{A}
Interpretation: a 20% error affects power calculation, protection and energy management. Wrong limits, thresholds, motor parameters, offsets or charging values cause similar faults.
## 6.39.2 Dependencies
An update to one controller can require updates to others. If BMS message format or interpretation changes, an older VCU may misread it: codes, charging or torque restriction, or no propulsion. Similar version numbers prove nothing; use the OEM compatibility matrix, follow the specified order and install coordinated packages together (example table in 6.30.2).
|Record|Before|After
|VCU software (illustrative)|3.2.1|3.4.0
|Calibration|CAL-120|CAL-125
|Bootloader|BL-2.0|BL-2.0
|Hardware|HW-B|HW-B
## 6.39.3 Validation
|Layer|Question
|Integrity|Complete and uncorrupted?
|Authenticity|Authorised package?
|Hardware|Made for this ECU?
|Version|Approved with the other ECUs?
|Configuration|Correct variant and calibration?
|Function|Does the vehicle work correctly?
> Never install unofficial calibration or alter battery, motor or inverter safety limits to get round a fault.
### Simulated case: reduced propulsion after VCU replacement
READY, CAN, BMS and torque request are normal, but power is low and VCU identification differs from the original. Check hardware, software and calibration IDs and variant coding; compare driver request, permitted torque, BMS limit, inverter limit and actual torque; correct by the approved method. **READY does not prove correct configuration.**
# 6.39A Over-the-Air (OTA) Software Updates
**OTA** delivers software through cellular networks, Wi-Fi, a connected app or manufacturer services. A package may change firmware, application, calibration or configuration.
|Component|Function
|OEM update server|Holds approved packages
|Telematics control unit|Wireless connection
|Gateway or update manager|Routes and coordinates
|Target ECU|Validates and installs
|Diagnostic system|Status and fault investigation
Before installation a system may check applicability, ECU identity, integrity, signature, compatibility, dependencies, memory and conditions. Some use **A/B partitions**: write the inactive one, check it, then select it. This is not universal.
|Download failure|Installation failure
|Package not fully received|Programming started but did not succeed
|Existing software may be unchanged|ECU may keep old software, enter recovery, stay in programming mode or be unavailable

|Failure cause|Consequence
|Weak connection|Incomplete download
|Corrupt package|Integrity check fails
|Low 12 V|Reset or failed installation
|Insufficient memory|Cannot proceed
|Incompatibility|Rejected
|Network or ECU fault|Transfer, installation or startup failure
**Recovery:** record message and vehicle status; identify the ECU and the stage reached; check supply, telematics and network; read update-manager and ECU faults and current software; use the approved retry or recovery; verify. Do not restart repeatedly, disconnect the battery as a fix or install unofficial files.
**Verification:** vehicle and applicability, versions before and after, dependencies, authenticity, supply, connectivity, status messages, ECU restart, calibration ID, full scan, live data, function and a written record. After an on-board charger update, check AC charging communication, permission, status, limits and termination; check DC charging where relevant without assuming it changed.
### Simulated case: charging controller silent after OTA
Download complete, installation interrupted, charging ECU silent, gateway responding, supply stable. Read the failed stage, see whether the bootloader or recovery environment answers, confirm package and dependencies, recover by the OEM method and validate charging. Permanent damage is not proven.
# 6.40 Data Integrity, CRC, Checksums and Memory Corruption
**Data integrity** means data stays accurate and complete in storage, processing and transmission except for authorised change. It matters for voltage, current, torque, temperature, calibration, firmware, DTCs and configuration.
|Cause of corruption|Mechanism
|EMI|Disturbs communication
|Unstable supply|Interrupts memory operations
|Wear|Repeated programming degrades cells
|Software defects|Wrong writes, pointer errors
|Hardware or communication faults|Bits changed or lost
|Radiation effects|Bit disturbance
## 6.40.1 Checksum
The value is calculated from the data, stored or sent with it and recalculated on receipt. A mismatch shows a difference but not necessarily which bit.
### Worked calculation: simple 8-bit additive checksum
Given: bytes 10, 20, 30, 40.
$$10+20+30+40=100
If 30 changes to 35:
$$10+20+35+40=105
Interpretation: 105 does not match 100. Teaching example only; vehicle algorithms vary.
## 6.40.2 CRC and rolling counters
A **CRC** treats data as a polynomial and divides by a defined generator polynomial. It is generally stronger than a simple checksum, depending on polynomial, length and error pattern, and catches not every possible error. CAN's protocol CRC is separate from any application-level checksum or counter.
!img:p2699_1 CRC principle: the sender appends the remainder of a division; the receiver repeats it and accepts the data only if the check passes.
A **rolling counter** steps with each message, for example 0 to 7 and back to 0, exposing repeated, missing or out-of-order messages. It does not prove the value is right.
## 6.40.3 Memory corruption and ECC
|Type|Meaning
|Bit flip|A bit changes, for example 10110010 becomes 10110110
|Overwrite|Software writes to the wrong location
|Stack overflow|Stack exceeds its space and damages memory
|Flash corruption|Interrupted or failed write
|EEPROM corruption|Bad adaptation or configuration
**ECC** adds redundancy so that some errors can be corrected (often a single bit) and others only detected. It cannot correct every fault.
!img:p2701_0 ECC memory: a single flipped bit is located and corrected on reading; double-bit errors are detected.
A BMS can layer range and plausibility checks, CRC, counters, memory checks, redundant measurement and safe-state response.
## 6.40.4 Simulated case and verification
### Simulated case: inconsistent battery current
Current jumps, pack voltage is stable, communication and data-integrity codes are stored. Preserve evidence; compare with an approved independent measurement; examine messages, CRC errors, counters and timing; check supply and ground; test memory and calibration validity with OEM functions; repair and validate. Do not replace the BMS on the code alone.
|After programming, verify|Establishes
|CRC or checksum|No detected corruption
|Software and calibration ID|Intended version and dataset
|Communication|Diagnostic access
|DTCs|Current and stored faults
|Live data|Plausibility
|Functional test|Required operation
