# 6.17 ECU Communication Loss and Fault Isolation
This chapter covers modules that vanish from the network, communication DTCs and multiple-module failures. The aim is to find where communication loss **originates** without replacing modules unnecessarily. CAN levels, termination and wiring faults are in 6.13.
ECU communication loss means a module cannot exchange required messages with another ECU, a gateway, the scan tool or a segment. It can occur while its hardware works, its supply is present, the wiring is intact and other ECUs run normally. Causes may be electrical, hardware, software, configuration or network related.
**Typical symptoms:** module missing from the scan, U-codes, several warnings (ABS, powertrain, battery, ADAS), reduced power, lost functions, intermittent dropouts or resets and missing live-data values.
## 6.17.1 U-codes
|DTC|General meaning
|U0100|Lost communication with ECM/PCM
|U0101|Lost communication with TCM
|U0121|Lost communication with ABS control module
|U0140|Lost communication with body control module
|U0155|Lost communication with instrument cluster
|U0293|Lost communication with hybrid powertrain control module
Definitions and applicability vary; confirm in OEM information. A U-code usually means a module expected a message and did not receive it correctly in time. It **does not identify the failed part**. U0100 could result from ECM supply or ground, a CAN circuit, gateway, short, ECM internal fault, software or configuration, or another ECU disrupting the bus. CAN-related codes also report electrical faults, invalid signals, bus-off, timeouts and transceiver faults.
## 6.17.2 Classify first
|Failure pattern|Investigate first
|A: one ECU offline|Its power, ground, wake-up, connector and local wiring
|B: several on one network or branch|Shared bus, branch, splice or supply
|C: several networks affected|Gateway, backbone, shared supply or wake-up
|D: intermittent dropout|Vibration, temperature, terminals, supply
|ECU online but data missing|Signal source, routing, message validity, software
For example, if only the on-board charger (OBC) is offline while VCU, BMS, ABS, inverter and gateway are online, check the OBC before suspecting a complete bus failure.
## 6.17.3 Isolation sequence
+ **Full scan:** current and history DTCs, communication status, freeze frames, occurrence counters, conditions and timestamps. Record before clearing.
+ **Name the missing ECU:** permanent or intermittent, direct or behind a gateway, and who reports it.
+ **Map the network** from OEM topology: type, ECU locations, gateways, branches, splices and terminations.
+ **Power and ground:** battery and ignition feeds, wake-up, fuse, ground drop and stability during activation.
+ **Physical circuits:** opens, shorts, corrosion, water, loose or backed-out terminals, crushed harness, bad repairs, long branches.
+ **Measurements:** multimeter, oscilloscope, scan tool or OEM network analyser by OEM procedure.
+ **Isolate:** wiring, one ECU, transceiver, gateway or configuration.
+ **Verify:** all modules reply, signals valid, no codes return, functions work.
## 6.17.4 Power fault or network fault?
|Check|ECU power fault|Network fault
|ECU supply|May be missing or unstable|Usually present
|ECU ground|May be defective|Usually normal
|Scan response|Often absent|May be absent
|Network waveform|May remain normal|May be abnormal
|Other ECUs|May report it offline|May report network faults
|Root cause|Power circuit|Communication path or interface
A missing module does **not** prove the CAN bus is defective. A network can also keep working with a defect: a partial open may isolate one branch, damaged termination reflects, a high resistance connection is intermittent and a bad transceiver disturbs without stopping traffic.
## 6.17.5 Intermittent and high-resistance faults
They may appear only with vibration, harness movement, heat, moisture, higher current or a certain operating state. Common locations are ECU terminals, splices, bends, engine bay, heat sources, underbody connectors and earlier repairs.
|Technique|Purpose
|Harness movement test|Reproduce vibration faults
|Controlled temperature testing|Temperature faults
|Oscilloscope monitoring|Catch interruptions
|DTC counters and live data|Show repeats and dropouts
|Terminal inspection|Poor contact or lost tension
Do not force or stretch wiring; follow the OEM manipulation procedure.
## 6.17.6 Gateway-related loss
A gateway routes between segments such as powertrain, body, chassis, infotainment, ADAS, charging and diagnostics. It may also translate protocols, route diagnostics, manage wake-up, filter for security and monitor traffic, though not every gateway does all of these. If one interface fails, ECUs may still work locally while information stops crossing.
|Gateway fault category|Possible cause
|Internal fault|Controller problem
|Communication failure|Network interface fault
|Routing error|Abnormal message routing
|Configuration fault|Incorrect configuration
|Initialisation fault|Network startup problem
|Timeout|Expected message not received
|Power supply fault|Supply interruption
Check gateway power and ground, scan access, network status, affected interfaces, routing, software and configuration and physical connections. Symptoms such as multiple warnings, sleep problems or scan access failures can also come from a failed supply to one segment.
### Simulated case: ADAS network interrupted
Powertrain, body and chassis CAN are normal and the gateway answers, but the ADAS network is silent. Possible causes are its supply, wiring, termination, a node pulling it down or the gateway port or routing. Do not replace the gateway before verifying power, configuration and connections.
## 6.17.7 Multiple communication codes
|Reporting ECU|Example simulated code
|VCU|Lost communication with BMS
|ABS|Lost communication with VCU
|Gateway|Powertrain network communication fault
|Inverter|Lost communication with VCU
|OBC|Lost communication with BMS
|HVAC|Missing vehicle-status message
These are often secondary effects of one primary fault. Compare timestamps, find shared network membership, check which modules are offline, prove their power and wake state, check wiring and gateway routing, then restore communication and rescan.
## 6.17.8 Fault tree and cases
|Branch|Candidates
|Power failure|Supply, fuse, ground, wake-up
|Network failure|Open, short, high resistance, disturbance
|ECU failure|Transceiver, internal hardware, reset
|Configuration|Software, coding, network settings
### Simulated case: three ECUs offline (EV)
ABS and powertrain warnings and restricted operation. VCU, ABS and steering are offline; BMS, gateway and cluster respond. Topology shows the three share a branch, their power and ground are within specification, and the branch has a wiring defect. Isolate, repair to OEM standard, then confirm all three return, clear codes and test functions.
### Simulated case: BMS conductor damaged (electric SUV)
No READY. The BMS is offline; VCU and inverter report missing battery information. BMS power and ground are good and a CAN conductor is damaged. After repair the BMS returns and the related codes can be reassessed. One conductor produced DTCs in several ECUs.
# 6.18 CAN Errors, Bus-Off and Network Recovery
CAN runs among motors, inverters, DC-DC converters, relays, solenoids, ignition systems, long harnesses, poor grounds and electromagnetic interference. Error detection stops corrupted messages being accepted and limits the damage a faulty node can do.
## 6.18.1 Five error types
|Error|Detected when|Notes and causes
|Bit|The level read differs from the level sent|Normal exceptions include arbitration and the ACK slot. Noise, short, distortion, transceiver
|Stuff|Bit stuffing is violated|After five identical bits a complementary bit is inserted in the relevant region
|CRC|Received and calculated CRC differ|Noise, distortion, wiring, transceiver
|Form|A fixed-format bit is invalid|Corruption, timing, severe distortion, hardware
|ACK|No dominant acknowledgement is seen|No powered or connected receiver, wrong timing or isolated sender
An ACK error does not necessarily mean the frame was bad; possibly nobody acknowledged it.
## 6.18.2 Error frames and counters
A node that detects an error signals it. An **error-active** node sends an active flag of six dominant bits, which destroys the frame. An **error-passive** node sends six recessive bits and no longer disrupts the bus in the same way. The sender may retry, and the counters are updated. Each controller keeps a **transmit error counter (TEC)** and a **receive error counter (REC)**.
!errstate CAN error-confinement states. Schematic prepared for this handbook.
|State|Condition|Behaviour
|Error active|TEC and REC below 128|Normal, active error flags
|Error passive|TEC or REC 128 or higher|Communicates with restrictions
|Bus-off|TEC 256 or higher|Stops transmitting
## 6.18.3 Bus-off and recovery
Bus-off protects the network from a node with severe **transmit** errors. It is a symptom, not a component diagnosis: an ECU in bus-off may be protecting the network rather than breaking it.
|Possible cause|Mechanism
|CAN wiring defect or short|Invalid levels
|Defective transceiver|Cannot send or monitor correctly
|Wrong termination|Reflections
|Poor contact|Intermittent connection
|EMI|Corrupted transmission
|Wrong bit timing|Unreliable sampling
|Another defective node|Disturbance or loading
In classical CAN, protocol recovery requires 128 occurrences of 11 consecutive recessive bits. Actual behaviour also depends on controller, firmware, OEM network management, whether automatic recovery is enabled and whether the fault persists.
|Recovery method|Description
|Automatic protocol recovery|Controller recovers as supported
|ECU reset or ignition cycle|Restarts the controller or module
|Software command|OEM procedure may request it
|Fault repair|Removes the cause
Repeated resets without diagnosis hide the fault temporarily.
## 6.18.4 One node affecting others
A defective transceiver can hold the bus dominant, distort levels and generate errors, so VCU, BMS, ABS and gateway all log faults although only, say, the steering controller is defective. Look for a single disrupting node before replacing modules.
|Waveform observation|Possible interpretation
|Normal activity|Electrically active; protocol faults may remain
|Both lines near ground|Short, power or ground issue, transceiver
|Held dominant|Short or defective node
|No activity|Asleep, disconnected or nothing transmitting
|Ringing|Impedance, termination, wiring
|Distorted edges|Loading, wiring, transceiver
|Intermittent loss|Loose terminal, intermittent short or open, power
A normal-looking trace does not prove correct communication: timing, CRC, ACK, identifiers, missing messages or configuration may still be wrong. A trace from one point does not prove the whole network healthy.
## 6.18.5 Network performance
|Performance condition|Meaning
|Bus-off or error passive|Error thresholds reached
|Communication timeout|Message missing or late
|High bus load|Traffic above the design expectation
|Message counter error|Sequence information invalid
|Signal plausibility|Value outside the expected relationship
|Synchronisation fault|Abnormal timing relationship
High load alone does not prove a faulty network; expected loading depends on design and schedule. Review error counters where supported and test under the conditions that produced the fault.
## 6.18.6 Checklist and case
Record DTCs and freeze frames, identify the bus-off node, see who else is affected, check power, ground, wiring, topology, specified termination, waveforms, shorts and transceivers, then timing and configuration. Repair and confirm stability.
### Simulated case: repeated bus-off (EV)
Warnings appear while driving and clear on restart. Several U-codes, gateway network errors and an intermittently missing VCU; supply is good. Scope monitoring shows disturbance, the harness is examined and a poor connection on a branch is isolated and repaired. Verify no bus-off events, clear codes and road-test where permitted. Bus-off was the response, not the root cause.
# 6.19 CAN FD and Advanced CAN Diagnosis
Sensors, controllers, battery data, software and diagnostics outgrow classical CAN's 8-byte payload. **CAN FD** (flexible data-rate) keeps the CAN concept but allows up to 64 bytes and a faster data phase.
!img:p357_0 A shielded cable marked for CAN FD bus use, showing braid screen and twisted cores. Construction varies; follow the vehicle specification.
|Feature|Classical CAN|CAN FD
|Maximum payload|8 bytes|64 bytes
|Arbitration phase|Nominal bit rate|Nominal bit rate
|Data phase|Nominal bit rate|Optional higher rate
|CRC|Classical CRC|Enhanced, FD-specific
|Large transfers|More frames|Fewer frames
|Nodes|Classical controllers|FD-capable nodes needed for FD frames
Classical nodes generally cannot correctly handle FD frames on a network where they are sent. Compatibility depends on controllers, transceivers, configuration and operating mode.
## 6.19.1 Frame
!fdframe CAN FD frame with bit-rate switching. Schematic prepared for this handbook.
|Field|Function
|SOF, arbitration|Start; identifier and arbitration
|FDF|Marks an FD-format frame
|BRS (bit rate switch)|Set: data phase uses the faster rate. Clear: stays nominal
|ESI (error state indicator)|Shows sender is error active or passive
|DLC (data length code)|Encodes payload length
|Data, CRC, ACK, EOF|Payload, check, acknowledgement, end
With nominal 500 kbit/s and data 2 Mbit/s, arbitration and control run at 500 kbit/s so that competing nodes resolve priority reliably; the data phase then speeds up and returns to nominal to finish.
!img:p2645_0 CAN FD control field: the bit-rate switch (BRS) bit marks where the data phase can change speed.
|DLC|Bytes|DLC|Bytes
|0 to 8|0 to 8|12|24
|9|12|13|32
|10|16|14|48
|11|20|15|64
So DLC 13 means **32 bytes**, not 13. This matters when reading raw captures.
## 6.19.2 Payload and bit-time calculations
$$N=\mathrm{round\,up}\left(\frac{B}{P}\right)
Where N = minimum number of frames, B = bytes to send, P = maximum payload per frame, and round up means take the next whole number.
### Worked calculation: 48 bytes
Classical CAN:
$$N=\mathrm{round\,up}\left(\frac{48}{8}\right)=6\ \mathrm{frames}
CAN FD:
$$N=\mathrm{round\,up}\left(\frac{48}{64}\right)=1\ \mathrm{frame}
Interpretation: fewer frames means less overhead, but transfer time also depends on bit rates, frame format, arbitration and stuffing. It is not a fixed speed multiple.
$$T_{bit}=\frac{1}{\mathrm{bit\ rate}}
Where T_bit = bit duration in seconds and bit rate is in bit/s.
$$T_{bit}=\frac{1}{500000}=2\ \mathrm{\mu s}\qquad T_{bit}=\frac{1}{2000000}=0.5\ \mathrm{\mu s}
Interpretation: at 2 Mbit/s reflections, edge distortion, propagation delay and timing margins matter much more.
## 6.19.3 Physical layer and tools
CAN FD needs capable transceivers, correct nominal and data timing, suitable topology, controlled lengths and branches, correct termination, signal integrity and EMC. An older interface may read some modules only, fail to decode FD traffic, raise errors or offer limited functions; confirm it supports the vehicle's network and data rate.
## 6.19.4 Faults
|Fault|Possible cause|Clue
|FD communication failure|Timing mismatch|Communication DTCs
|Data-phase errors|Signal integrity|Errors at the faster rate
|Classical works, FD fails|FD configuration or hardware|Partial communication
|Intermittent errors|Noise or wiring|Condition dependent
|ECU not responding|Supply, transceiver, network|Missing from scan
|CRC errors|Corrupted data|Physical layer
|Bus-off|Excess transmit errors|Node stops transmitting
If slower traffic works but FD data fails, check data timing, transceivers, topology, reflections, stubs, termination and EMI. It is a clue, not proof.
### Simulated case: failure during fast data transfer
Basic scanning works and supplies are good, but errors occur during a high-speed software operation. Verify configuration, interface and both bit rates, inspect wiring and termination, and monitor the waveform. A damaged connection is found whose effect grows at the higher rate. Verify both basic and FD communication, completion of the transfer and no returning codes.
# 6.20 Powertrain CAN and Torque Arbitration
Powertrain CAN carries information and control requests so that several ECUs can produce torque safely. Messages may pass through gateways or integrated controllers.
|Module|Responsibility|Important data
|VCU|Torque and operating coordination|Torque request, mode
|BMS|Battery safety and capability|Power limits, state of charge
|Inverter or motor controller|Torque and speed control|Actual torque, speed, status
|ABS/ESC|Traction and stability|Wheel speeds, intervention
|Brake ECU|Brake demand and coordination|Pressure, brake request
|OBC|AC charging|Charging and AC status
|DC-DC converter|HV to LV conversion|Output voltage, status
Names, signal ownership and routes differ between manufacturers.
!torque Conceptual torque command path; not necessarily the actual message routing. Prepared for this handbook.
The pedal does not feed the motor directly. Its signal is interpreted, limited and then executed.
## 6.20.1 Requested, permitted and actual torque
|Quantity|Meaning
|Driver request|Torque demanded by the driver
|VCU command|Torque calculated and approved
|Maximum permitted|Limit from battery, inverter, traction or temperature
|Actual|Torque the motor is producing
A driver may request 250 Nm while a cold battery leads the VCU to permit 140 Nm. High request with low actual torque does not condemn the motor: find which controller limits it and why.
## 6.20.2 Arbitration
Accelerator, brake or regeneration, cruise control, traction and stability control, BMS and inverter all request or limit torque. A simplified model takes the smallest limit:
$$T_{allowed}=\min(220,\,180,\,200,\,150)=150\ \mathrm{Nm}
Where 220 Nm is the driver request, 180 Nm the BMS limit, 200 Nm the inverter limit and 150 Nm the traction-control limit. Real systems also use gradients, axle distribution, margins and priority rules.
|Signal|Diagnostic use
|Pedal position (%)|Confirms driver input
|Driver request and VCU command (Nm)|Demand against arbitration
|BMS discharge limit (kW)|Battery restriction
|Actual torque (Nm) and speed (rpm)|Response
|DC bus voltage and current|Supply and power demand
|Inverter and motor temperature|Thermal limiting
|Traction intervention|Slip or stability reduction
## 6.20.3 Message validity
A received message is not automatically valid. The ECU may check **timeout** (arrived in time), **alive counter** (still updating), **checksum or CRC** (integrity), **plausibility** and **operating state** (READY, contactors closed, immobiliser released, inverter enabled, interlocks met). If inverter feedback is missing, the vehicle may reduce or disable torque, restrict operation, warn and store a DTC by OEM safety strategy.
For example, 8,000 rpm, 200 Nm commanded, 0 Nm actual and 0 A HV current may indicate a torque-production fault, an inverter disable, invalid feedback or a decoding error. It does not prove a failed motor.
## 6.20.4 Workflow
+ Define the complaint: no drive, reduced power, delay or intermittent loss.
+ Scan VCU, BMS, inverter, ABS/ESC and gateway; check for missing modules, bus-off and invalid messages.
+ Compare demand, command, limits, actual torque, speed and temperatures.
+ Identify the limiting controller, test its circuits, repair and verify agreement of request and feedback.
## 6.20.5 Simulated case: weak acceleration
|Parameter|Reading
|Pedal position|85%
|Driver torque request|240 Nm
|VCU command|120 Nm
|Motor actual torque|118 Nm
|BMS discharge limit|Reduced
|Motor speed|2,450 rpm
|Inverter / motor temperature|42 °C / 38 °C
|Communication|Normal
The pedal is read, the network is normal and actual torque follows the command, so motor and inverter appear to be obeying a reduced command. Investigate why the BMS limits discharge: temperature, low voltage, cell deviation, internal resistance, current limit or another protection.
> Never confuse **requested** (240 Nm), **commanded** (120 Nm) and **actual** (118 Nm) torque.
