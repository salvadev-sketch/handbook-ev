# 6.34 ECU Diagnostics Through UDS
**UDS (Unified Diagnostic Services, ISO 14229)** defines how a diagnostic tester talks to an ECU: reading and clearing DTCs, reading data, running routines, entering programming sessions, security access and controlling functions. It defines services, not the wires: it runs over CAN, CAN FD or Automotive Ethernet (DoIP). The tester sends a request and the ECU answers if the service is supported and permitted.
## 6.34.1 Services
Each request starts with a **service identifier (SID)**. ECUs support different subsets.
|SID|Service|Workshop use
|0x10|DiagnosticSessionControl|Change session
|0x11|ECUReset|Request a reset
|0x14|ClearDiagnosticInformation|Clear DTCs
|0x19|ReadDTCInformation|Retrieve DTCs
|0x22|ReadDataByIdentifier|Read ECU data
|0x27|SecurityAccess|Protected functions
|0x28|CommunicationControl|Control specified communication
|0x2E|WriteDataByIdentifier|Write ECU data
|0x2F|InputOutputControlByIdentifier|Control inputs and outputs
|0x31|RoutineControl|Run ECU routines
|0x34, 0x36, 0x37|Download, transfer, exit|Programming (see 6.31.3)
|0x3E|TesterPresent|Keep the session alive
## 6.34.2 Sessions and responses
|Session|Sub-function|Purpose
|Default|0x01|Normal diagnostics
|Programming|0x02|Software programming
|Extended|0x03|Additional functions
The request **10 03** asks for the extended session. A positive response usually begins **50 03**: the response SID is the request SID plus 0x40.
$$\mathrm{0x10}+\mathrm{0x40}=\mathrm{0x50}
A negative response is **7F, SID, NRC** (negative response code).
|NRC|Meaning
|0x11|Service not supported
|0x12|Sub-function not supported
|0x13|Incorrect length or format
|0x22|Conditions not correct
|0x31|Request out of range
|0x33|Security access denied
|0x35|Invalid key
|0x36|Exceeded number of attempts
|0x37|Required time delay not expired
|0x78|Response pending
So **7F 31 22** means RoutineControl was rejected because conditions were not met: check the enable conditions rather than resending.
## 6.34.3 Main requests
|Request|Meaning
|11 01 / 11 02 / 11 03|Hard reset / key off-on reset / soft reset
|19 02|Read DTC information by status; positive response 59 02
|22 F1 90|Read data identifier F190, commonly the VIN; response 62 F1 90
|2E F1 90|Request to write that identifier
|3E 00|Tester present; response 7E 00
A **DID** is a two-byte data identifier. Not every DID is writable; writing may need a particular session, authorisation, conditions and format. Never experiment with unknown writable DIDs. A reset can interrupt functions or an operation in progress, so check the procedure first.
**SecurityAccess** classically runs: request a seed, the ECU returns it, the authorised tool calculates a key, sends it, and the ECU grants or rejects access. Algorithms and levels are manufacturer specific and newer ECUs may use stronger authentication. It is not permission to bypass manufacturer authorisation. **TesterPresent** stops a session timing out; timing is ECU specific.
### Simulated case: battery temperature unavailable
The tester sends 22 F4 10 to the BMS and receives 7F 22 31. The identifier is out of range or not valid for that ECU. Confirm the ECU selected, the DID in OEM documentation, the software variant and the session. One unreadable DID does not make the BMS defective.
# 6.35 Live Data, Scaling and Data Records
Scan-tool values come from raw bytes that must be decoded: convert from hexadecimal, apply signed or unsigned interpretation, byte order, scale, offset and unit.
$$P=(R\times S)+O
Where P = physical value, R = raw number, S = scale, O = offset. The data definition comes from the OEM. Commonly seen identifiers are F190 (VIN) and, where implemented, F187 (spare part number), F188 (ECU software number) and F189 (software version); many others are OEM specific.
## 6.35.1 Signed values
|Width|Unsigned|Signed (two's complement)
|8 bit|0 to 255|−128 to +127
|16 bit|0 to 65,535|−32,768 to +32,767
|32 bit|0 to 4,294,967,295|−2,147,483,648 to +2,147,483,647
$$\mathrm{Signed}=R\quad\mathrm{when}\ R<2^{n-1}
$$\mathrm{Signed}=R-2^{n}\quad\mathrm{when}\ R\geq 2^{n-1}
Where R = unsigned raw value and n = number of bits.
## 6.35.2 Worked examples
### Battery voltage
Given: bytes 0B B8, scale 0.1 V, offset 0.
$$\mathrm{0x0BB8}=3000
$$V=3000\times 0.1=300\ \mathrm{V}
### Battery current
Given: bytes FE 0C, signed 16-bit, big-endian, scale 0.1 A, offset 0.
$$\mathrm{0xFE0C}=65036
$$65036-65536=-500
$$I=-500\times 0.1=-50\ \mathrm{A}
Interpretation: the sign follows the OEM convention; it may mean charging. A tool showing +50 A while the battery charges points first to sign handling. Confirm the DID, bytes, order, signedness, scale and convention, then compare with an approved independent measurement before suspecting the sensor.
### Temperature
Given: bytes 01 2C, scale 0.1 °C, offset −40 °C.
$$\mathrm{0x012C}=300
$$T=(300\times 0.1)-40=-10\ \mathrm{^{\circ}C}
## 6.35.3 Byte order
**Big-endian** sends the most significant byte first; **little-endian** the least significant. Bytes 0B B8 read as 3000 big-endian; in reverse order B8 0B read as a number is 47,115. Follow each DID's definition.
## 6.35.4 Records, freeze frames and validity
|Record parameter (illustrative)|Value
|Pack voltage / current|360 V / −20 A
|Cell voltage, maximum / minimum|4.08 V / 4.02 V
|Temperature, maximum / minimum|31 °C / 28 °C
Compare measurements taken under the same conditions. **Live data** shows current values; a **freeze frame** stores selected conditions at a fault, for example temperature, speed, current, state of charge, pump command and operating state.
!img:p381_0 A generic scan-tool freeze-frame screen: the stored code heads the list of conditions captured with it.
An inverter may update a control variable every 1 ms (1,000 Hz) while the tool shows it 5 times a second:
$$T=\frac{1}{5}=0.2\ \mathrm{s}
Short transients can be missed, so fast faults need an oscilloscope. A plausible number can still be invalid: a temperature of 25 °C flagged "invalid" or "not available" is not a measurement. Check validity flags, signal quality, timeouts, substitute or default values, sensor status and data age.
# 6.36 Input and Output Control and Actuator Testing
**Bidirectional diagnostics** lets the tool command functions as well as read them: pumps, fans, valves, relays, positioners. The ECU decides whether the request is permitted.
|ECU input|Related output
|Battery or coolant temperature|Pump or fan command
|Accelerator pedal|Inverter torque command
|Brake pressure|Regeneration command
|Battery current|Charge and discharge limit
## 6.36.1 Active tests
An active test might command a coolant pump to off, 25, 50, 75 and 100% (actual ranges depend on the ECU) while you watch command, current, speed, flow, temperature and DTCs.
|Value|Meaning
|Target|Desired operating condition
|Commanded|What the ECU requests
|Actual|What the component or sensor reports
|Feedback|Signal returned to the ECU
Commanded 4,000 rpm with 0 rpm actual may mean motor, supply, open circuit, driver, seizure, missing enable condition or feedback fault.
|Measurement (illustrative)|Result
|Supply voltage|12.4 V
|Pump command|100%
|Pump current / speed|0 A / 0 rpm
No current flows: check the power circuit, connector, winding or electronics, ground return and driver using the wiring diagram. An unloaded 12 V reading does not prove the circuit can deliver current. PWM duty cycle (6.2.9) does not equal actuator speed; 5 ms ON in 10 ms is 50% duty.
## 6.36.2 RoutineControl and I/O control
**RoutineControl (0x31)** runs manufacturer routines such as contactor diagnostics, actuator tests, sensor calibration, memory verification and initialisation. Sub-functions are 0x01 start, 0x02 stop and 0x03 results; **31 01 XX XX** starts the OEM routine XX XX.
**InputOutputControlByIdentifier (0x2F)** takes a DID, a control parameter and data: 0x00 return control to the ECU, 0x01 reset to default, 0x02 freeze current state, 0x03 short-term adjustment. Do not confuse it with 0x2E, which writes data. Not every active test uses either service.
## 6.36.3 Case and safety
### Simulated case: poor battery cooling
Battery 42 °C, fan command 90%, actual speed 0, fan DTC present. Confirm the request, run the approved active test, verify power and ground under load, check the control signal, observe rotation and feedback. Condemn the fan only when power, ground and control are correct and it still does not run.
> Keep hands and tools clear of fans. Never command HV contactors outside an approved procedure or bypass HVIL and interlocks. An active test is not permission to override a safety system.
Common mistakes are assuming a command equals operation, ignoring enable conditions or feedback, testing without checking supply, and replacing the actuator first.
# 6.37 Software Faults, Reset Analysis and Internal ECU Faults
An ECU with good power, wiring and communication can still malfunction because its software does not execute correctly, or because something inside it has failed. Reset types, watchdogs and brownout are explained in 6.7; task overruns in 6.41.
## 6.37.1 Software faults and watchdog causes
|Cause|Explanation
|Deadlock or infinite loop|Software waits or loops and a task never completes
|Task overrun, CPU overload|Deadlines missed
|Memory corruption|Data or instructions invalid
|Interrupt failure|Expected interrupt not processed
|Software defect, bad calibration, incompatibility|Fails under certain conditions
**Exceptions** include invalid memory access, illegal instruction, division by zero, stack overflow and memory protection violation. The ECU may record it, keep diagnostic data, disable functions, enter a safe state and restart if its safety design permits.
## 6.37.2 Reset records and recovery
|Record (illustrative)|Count
|Total resets|18
|Watchdog / brownout / software|12 / 2 / 4
Mostly watchdog resets point to execution, scheduling and internal records; mostly brownout resets to supply and ground.
|Recovery mechanism|Purpose
|Task restart|Restart one task
|ECU reset, application recovery|Restore normal execution
|Bootloader recovery|Allow reprogramming
|Alternative software partition|Fall back to a valid image, where fitted
|Safe state|Restrict functions to reduce risk
### Simulated case: VCU resets during acceleration
Propulsion is lost briefly, VCU communication disappears, the reset counter rises with watchdog events, and 12 V looks normal at standstill. Preserve records; reproduce safely by the approved procedure; test supply, ground and connectors under load, heat and vibration; then examine watchdog, overrun and exception records, software compatibility and bulletins. Confirm the counter stops rising.
## 6.37.3 Internal fault DTCs
An internal DTC shows that an ECU detected an abnormal condition. It is **not** automatic proof that the ECU must be replaced.
|Generic code (example)|Description
|P0601|Internal control module memory checksum error
|P0602|Control module programming error
|P0606|Control module processor fault
|P0607|Control module performance
Confirm the definition and procedure for the actual vehicle.
|Area|Typical categories
|Hardware and self-test|Processor, internal voltage, temperature, self-test failure
|Processor and memory|Watchdog, clock, timeout, read or write failure, checksum, invalid configuration
|Software integrity|Checksum, programming, wrong version, calibration mismatch, authentication, bootloader
|Internal communication|Processor-to-processor or memory interface, internal disagreement, monitoring or subsystem timeout
Causes include damaged components, board damage, heat, water, corrosion, vibration, electrical overstress, unstable supply, an incorrect jump start, interrupted programming and corrupted or incompatible firmware.
**Internal communication is not CAN communication.** An inverter can talk normally on the network while its internal gate-driver link has failed, denying enable and torque.
> Do not probe energised gate-driver or HV circuits unless the OEM procedure authorises it and you have the equipment and qualification.
## 6.37.4 Replacement decisions
|Finding|Direction
|Low supply or excessive ground drop|Repair the external circuit
|Wrong software, incomplete programming|OEM programming or recovery
|Wrong configuration|Coding or configuration
|Confirmed memory, processor or internal link failure|OEM repair or replacement procedure
Before replacing, confirm external power, ground, wiring, network, software, history and bulletins, then part number, hardware revision, pinout, software and calibration dependencies, immobiliser, gateway or component-protection authorisation and required coding and calibration. Afterwards program, configure, scan and verify real operation. Follow HV isolation, waiting time and absence-of-voltage checks for inverter replacement.
### Simulated case: internal fault or external supply?
|Test (BEV, illustrative)|Result
|Auxiliary battery|12.2 V
|VCU supply during wake-up|10.7 V
|VCU ground drop|0.75 V
|VCU communication, gateway|Available, normal
|Internal fault DTC|Active
Supply and ground are abnormal. Repair the battery, supply and ground causes, repeat the measurements and recheck the code before following the internal fault procedure.
# 6.43 Multi-Controller Fault Isolation and Root Cause
One fault can raise DTCs in several controllers. The task is to find the component, circuit, controller or path responsible: diagnose the system that produced the fault, not simply the controller that reported it. The **root cause** is the original condition; **secondary faults** follow from it (see 6.29).
## 6.43.1 Relationships and time
|ECU|Code|Source description
|BMS|P0562|System voltage low
|VCU|U0293|Communication with HV battery control lost
|Inverter|U0100|Lost communication with ECM/PCM
|Cluster|U0155|Lost communication with instrument cluster
> These source examples need checking. In 6.17.1, U0293 is hybrid powertrain control module communication and U0155 is communication **with** the instrument cluster, which a cluster would not normally report about itself. Use the OEM definition.
|Time (illustrative)|Event
|10:15:20|BMS supply drops
|10:15:21|BMS stops communicating; VCU records missing message
|10:15:22|Inverter limits torque
|10:15:23|Cluster warning
Ask which appeared first, which ECU lost power or communication, whether codes are current, and who else reports the same message. ECU clocks and sampling differ, so the first recorded code is not always the first physical fault.
## 6.43.2 Isolation and measurements
Identify who communicates and who is offline, then look for a shared supply, ground, branch or gateway (6.17).
|Observation|Direction
|ECU completely offline|Supply, ground, wake-up, network
|Intermittent communication|Voltage stability, connectors
|Several offline together|Shared power or network
|Online but implausible data|Sensors, scaling, software
|Repeated resets|Supply, watchdog, internal records

|Measurement|Purpose
|Supply and ground drop|Power integrity
|CAN waveform and resistance|Signal and termination (6.13)
|Sensor reference and signal|Sensor circuits
|Current|Abnormal load
## 6.43.3 Live-data correlation
|Parameter|BMS|VCU|Inverter
|Battery voltage|Measured|Received|Received
|Discharge limit|Calculated|Received|Applied
|Torque request|–|Calculated|Received
|Actual torque|–|Feedback|Measured or estimated
If the BMS offers 80 kW, the VCU receives 0 kW and the inverter permits 0 Nm, the VCU is not receiving or accepting battery permission: check validity, timeouts, scaling and records.
## 6.43.4 Root-cause methods
- **Five whys:** READY lost, because BMS communication vanished, because the BMS reset, because its supply dropped, because a connection had high resistance, because a terminal had lost contact pressure.
- **Fault tree analysis:** break the unwanted event into contributing faults with logical relationships.
- **Cause and effect:** sort causes into supply, ground, wiring, sensors, actuators, communication, software and mechanical.
!img:p522_0 A generic starting flowchart for electrical fault diagnosis. It does not replace the OEM fault tree.
## 6.43.5 Sequence and case
+ Confirm complaint and conditions; scan everything and save.
+ Find the earliest credible event and the affected and unaffected ECUs.
+ Check shared power, ground and network; compare live data.
+ Take targeted measurements and prove the cause before replacing parts.
+ Repair and validate completely.
### Simulated case: EV cannot enter READY
The BMS records an internal supply reset, the VCU a BMS timeout, the inverter no torque authorisation and the gateway intermittent BMS communication. The 12 V battery passes a static test and communication returns on restart. Preserve evidence, order the events, check fuses, feeds, grounds and connectors **under load**, then the network and gateway records. Validate that READY succeeds and nothing returns.
> Avoid replacing every module with a U-code, clearing before recording, assuming CAN wiring, or reprogramming without evidence.
