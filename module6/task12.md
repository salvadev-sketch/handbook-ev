# 6.56 Intrusion Detection, Security Event Logging and Incident Response
Risk assessment (6.55) predicts what could go wrong; this chapter covers how a vehicle detects abnormal activity, records security events and responds. An **Intrusion Detection System (IDS)** monitors a system or network for suspicious activity, abnormal communication or potential security violations. In a vehicle it may watch CAN and CAN FD, Automotive Ethernet, ECU message patterns, traffic frequency, diagnostic access, communication anomalies and unexpected behaviour. Its primary role is **detection and reporting**, not necessarily stopping anything.
|System|Function
|IDS (Intrusion Detection System)|Detects suspicious activity: alerts, records events, notifies another controller, stores diagnostic information
|IPS (Intrusion Prevention System)|Detects and can actively block or restrict activity: rejecting invalid traffic, enforcing access-control policies
|Firewall|Enforces communication rules
|Secure gateway|Controls communication between vehicle networks
|Authentication, encryption, secure boot|Verify identity, protect data, verify software at start-up
|Event logging|Records security-related events
These complement one another; detection alone does not stop an intrusion. An ECU must not indiscriminately block messages needed for vehicle operation, so response authority is carefully designed.
## 6.56.1 IDS architecture
Monitoring points on the networks feed intrusion-detection logic (rules, behaviour, timing, anomaly analysis), which feeds security event management (recording, alerts, correlation) and a response mechanism (notification, restricted operation, an approved protective action). The IDS may sit in a secure gateway, a dedicated security ECU, the telematics unit, a central computer or a monitoring service; the arrangement depends on the manufacturer.
|Detection method|How it works|Advantages|Limitations
|Rule-based|Compares communication with predefined rules, for example unexpected sender, invalid format, a message outside its permitted conditions|Predictable, clear alerts, suits known conditions|Cannot catch every unknown behaviour; rules need maintenance; operating conditions change expected traffic
|Signature-based|Looks for patterns of known threats|Precise for known patterns|New or modified threats may not match; databases need maintenance
|Anomaly-based|Learns a baseline (message frequency, load, timing, data changes) and flags deviations|Can reveal unexpected behaviour|A deviation is not automatically malicious: an update, ECU reset, network fault or legitimate operating condition can cause one
## 6.56.2 What can be monitored on CAN
|Parameter|What the system may monitor
|CAN ID|Message identifier
|Periodicity|Time between messages
|Frequency|Number of messages over time
|Payload|Data pattern or permitted values
|Bus utilisation|Network loading
|ECU communication|Expected controller activity
|Operating state|Whether messages suit the vehicle state
An abnormal pattern may come from a faulty ECU, wiring problem, poor ground, interference, wrong software, configuration issue or a security event. **IDS data is a diagnostic source, not proof of an attack.** The IDS evaluates communication behaviour, not electrical signal quality.
## 6.56.3 Security event logs, DTCs and severity
A security event log may hold a timestamp, the ECU involved, the event type and severity, software version, diagnostic access or update events, communication anomalies and event status (active, pending, resolved). Not every field is available in every ECU.
|DTC|Security event
|Records a diagnosed system fault|Records a security-related observation
|May indicate an electrical, mechanical or software malfunction|May indicate suspicious access or abnormal activity
|Follows diagnostic fault logic and usual diagnostic services|May follow monitoring logic and use specialised logs or OEM tools
Some security events also create DTCs; others appear only in security logs, OEM tools or connected monitoring. An ECU that records an unauthorised access attempt may log it, count it, reject the request, restrict access or notify another system without lighting any warning lamp.
|Severity (illustrative classification)|Example
|Informational|Routine security state change
|Low|Unusual but low-impact event
|Medium|Repeated unusual access attempts
|High|Confirmed unauthorised software or configuration change
|Critical|Confirmed compromise affecting critical vehicle functions
Actual OEM categories differ. **Do not clear security records before documenting and understanding them.**
## 6.56.4 False positives and correlation
A **false positive** is an alert about activity that is in fact legitimate: software updates, module replacement, configuration changes, diagnostic procedures, ECU initialisation, network start-up or shutdown, temporary disturbances, wrong IDS rules or unusual operating conditions. After a controller replacement, the new ECU may transmit at a different rate because its software or configuration differs, without any incident. Correlation beats interpreting one alert alone.
|Data source|What it can reveal
|DTC memory|System faults
|Live data|Current ECU operation
|CAN recordings|Communication behaviour
|ECU event logs, security logs|Controller events; security observations
|Software versions, repair history|Compatibility, integrity context, recent changes
|OEM service information|Expected behaviour and procedures
## 6.56.5 Incident response in the workshop
Incident response is the organised handling of a suspected or confirmed incident:
|Phase|Purpose
|1 Detect|Identify the suspicious activity or event
|2 Analyse|Establish what happened and assess evidence
|3 Contain|Limit exposure by approved measures
|4 Eradicate|Address the identified cause
|5 Recover|Restore by approved recovery procedures
|6 Verify and learn|Confirm integrity and document
For a vehicle arriving with several communication complaints, unexpected software versions, a gateway security event and connected services failing: **preserve evidence** first (vehicle identity, complaint, DTCs, security events, software versions); establish whether the vehicle is safe and which systems are affected; do the **normal technical checks** (supplies, grounds, network wiring, communication integrity, module installation, software compatibility); review the security evidence by authorised OEM procedures (normal access restriction, configuration issue, programming problem, communication fault, or a suspicious or confirmed incident); escalate through the OEM or organisation's designated process if an incident is indicated; then recover and verify. If a safety-critical controller is involved, do not experiment with software, disable security controls or attempt unauthorised recovery.
### Simulated case: unexplained gateway event
EV with intermittent communication complaints, several communication DTCs, connected services intermittently unavailable and an abnormal gateway log entry; otherwise the vehicle runs normally. Scan all ECUs to see whether faults are isolated or network-wide, record the gateway event and timestamp, check 12 V supply and network condition, review repair and update history, compare software versions, review security records, verify the cause and repair or escalate. Candidate causes include a weak 12 V battery, poor ground, network wiring fault, software mismatch, wrong configuration, gateway fault or a security-related event. Establish the cause from evidence, then confirm operation by re-scanning.
# 6.61 Diagnostic Access Control: UDS Sessions, Authentication and Protected Services
A scan tool may communicate with an ECU, read its identification and retrieve DTCs, yet not be permitted to perform every operation. UDS (ISO 14229; services in 6.34) does not mean unrestricted access. An ECU can require a diagnostic session, security authorisation, operating-state conditions, a voltage level, vehicle speed limits, OEM permissions or component-specific prerequisites. That is why a tool can talk to an ECU and still be denied a specific service.
## 6.61.1 Access categories and what decides permission
|Category (conceptual)|Example capability
|Basic diagnostic|Read ECU identification and basic faults
|Extended diagnostic|Additional measurements and diagnostic functions
|Authorised service|Selected restricted service functions
|Programming|Reprogram software when authorised
|OEM-specific protected|Controlled functions needing extra permission
These are not a universal hierarchy. Permission may depend on more than a password: technician authorisation, tool identity, vehicle and ECU identity, credentials, backend authorisation, service subscription, session state and operating conditions.
## 6.61.2 Session is not authorisation
Service 0x10 changes the session (default 0x01, programming 0x02, extended 0x03; others may exist). A session changes which services the ECU exposes; it does **not** prove who the technician is or grant authorisation.
|Diagnostic session|Security authorisation
|Sets the ECU's diagnostic operating mode|Decides access to protected operations
|Requested with DiagnosticSessionControl|Obtained through configured authorisation mechanisms
|Enables additional services|May use credentials, cryptographic authentication or OEM systems
Extended session does not mean an unlocked ECU, and programming session is not authorisation to reprogram: both session state and authorisation conditions must be met.
## 6.61.3 SecurityAccess (0x27) and Authentication (0x29)
SecurityAccess has historically used a seed-and-key challenge-response: the tool requests a security operation, the ECU provides challenge information, an authorised system answers by its approved mechanism and the ECU decides. Modern systems may instead use stronger cryptographic authentication, backend-issued credentials or tool identity validation. SecurityAccess may be required before certain functions but not for every protected operation.
**Authentication** establishes who you are; **authorisation** decides what you may do. A technician may authenticate to an OEM service platform yet be authorised only to read diagnostic information, perform maintenance, program certain ECU families or work on certain models. Service 0x29 supports authentication within UDS (tester identity, certificates, cryptographic credentials, challenge-response, OEM authorisation infrastructure) but is not implemented identically in all ECUs.
## 6.61.4 Protected services and negative responses
The ECU's configuration decides which services need permission, and an OEM can restrict, condition or disable any of them. Services that change ECU behaviour include WriteDataByIdentifier 0x2E, InputOutputControlByIdentifier 0x2F, RoutineControl 0x31 (initialisation, calibration, component checks, functional tests, service procedures) and the download services 0x34, 0x36 and 0x37, which normally carry strict prerequisites and recovery requirements. Negative response codes are listed in 6.34.2 and are evidence:
- **0x22** does not by itself mean a failed ECU; a required condition may be missing.
- **0x33** means access was denied for security reasons.
- **0x35** means a security response was invalid (in a supported security procedure).
- **0x36** means the attempt limit was exceeded.
- **0x37** means a required delay has not expired. Find the service, conditions and OEM procedure instead of resending.
## 6.61.5 Lockout and operating conditions
ECUs protect against repeated failed attempts with counters, time delays, temporary restrictions, session limits and security logging. Repeated incorrect requests can trigger lockout, lengthen delays, complicate legitimate service, create more security events or interrupt a service operation. **Record the exact response, service and ECU context; do not guess credentials or retry repeatedly.**
A service can be denied even after successful authentication when conditions are not met:
|Condition|Why it matters
|Stable 12 V supply|Avoids resets and interrupted operations
|Vehicle stationary|Prevents unsafe execution while moving
|Ignition state|Determines ECU operating mode
|HV system state|Affects safety and procedure
|Temperature|Protects components in certain routines
|Network availability|Needed for coordinated operations
|Brake or gear state|Required for some functions
|ECU session; authorisation state|Available services; permission for protected functions
## 6.61.6 Secure diagnostic architecture, workflow and case
A tester (tool identity, credentials, request) reaches a vehicle gateway (routing, access policy, security filtering) and then the target ECU (session control, authentication, service permissions, operating conditions) before a protected function runs. A remote OEM backend may issue an authorisation token or credential that governs access by technician, workshop, tool, vehicle, service type and policy.
**Workflow:** identify the ECU (name, part, hardware, software and calibration identifiers, VIN association); establish stable communication and power; read faults, freeze frames and security information **before changing anything**; identify the service needed (standard, extended session, programming, authentication, security authorisation); verify prerequisites; use approved authorisation; perform only the intended operation without altering unrelated coding or calibration; verify that the operation was accepted, data changed, no new DTCs appeared and communication stays stable.
### Simulated case: programming rejected after controller replacement
The tool communicates with the replacement ECU and reads its identification, but programming is rejected with a security-related response and no network fault is found. Confirm compatibility, software requirements and prerequisites, determine the required session, confirm tool and technician authorisation, follow the OEM commissioning or programming procedure and verify configuration and function. A controller can be operational and communicating yet refuse programming because the service is not authorised; that is not automatically a hardware failure.
# 6.62 Incident Analysis, Indicators of Compromise and Vehicle Recovery
A cybersecurity investigation should never begin by assuming every unusual ECU behaviour is an attack. A low-voltage problem, network fault, corrupted configuration, software defect, communication timeout or failed component can look suspicious. A **cybersecurity incident** is an event that compromises, or may compromise, the confidentiality, integrity, availability or authorised operation of a vehicle system: unauthorised diagnostic access, suspicious ECU software or configuration changes, unexpected network communication, compromised connected services, invalid firmware, repeated authentication failures or detected altered messages. It may be an attempted attack, a detected policy violation or a suspected compromise, not necessarily a successful physical attack.
|Objective|Example of a potential incident
|Confidentiality|Unauthorised access to protected vehicle data
|Integrity|Unapproved modification of ECU configuration
|Availability|A communication service becomes unavailable
|Authenticity|An ECU receives communication from an untrusted source
## 6.62.1 Indicators of compromise
An **indicator of compromise (IoC)** is evidence that may indicate a compromise. Distinguish a *confirmed compromise* (validated evidence), *suspicious activity* (needs investigation) and a *normal fault* (explained by an electrical, mechanical, communication or software defect). None of the following proves a vehicle was hacked:
|Observation|Why it deserves investigation
|Unexpected software version|Software may have been changed or updated
|Unapproved calibration changes|Configuration integrity may be affected
|Repeated authentication failures|Possible unauthorised access attempts
|Unexpected ECU resets|Disruption, software faults or power issues
|Unexplained communication traffic|Abnormal network activity
|Security-related DTCs|A security control detected an event
|Unexpected ECU configuration|Unauthorised change or incorrect commissioning
|Diagnostic access outside normal service|Access-log investigation
|Software integrity verification failure|Corruption or modification
|Several ECUs abnormal at once|Shared network, power or security issue
## 6.62.2 Electrical fault or security incident?
|Symptom|Electrical or software possibility|Security possibility
|ECU resets|Low voltage, ground fault, watchdog|Deliberate disruption or malicious software
|CAN communication loss|Wiring, termination, transceiver failure|Unauthorised network disruption
|Authentication failure on a message|Noise, corrupted frame, software bug|Tampered message
|Unexpected configuration|Incorrect coding or service error|Unauthorised modification
|Programming failure|Low voltage, wrong file, incompatible software|Unauthorised package rejected by security policy
|Security access failure|Wrong credentials, tool issue, ECU state|Unauthorised access attempt
|Unusual network traffic|Normal diagnostics or malfunctioning ECU|Potential malicious activity
First establish that the symptom is repeatable or documented, supply and ground are acceptable, physical communication works, ECU software and configuration are identified, relevant fault records are collected, and only then evaluate the security evidence. This avoids false diagnoses and needless replacement.
## 6.62.3 Forensic logging and evidence preservation
**Digital forensics** is the systematic collection, preservation, examination and interpretation of digital evidence. Evidence may exist in ECU diagnostic memory, gateway logs, the telematics unit, infotainment, vehicle event records, OEM backend systems, tool records, software version histories and security monitoring. Availability, retention, time accuracy and access depend on the ECU, OEM, platform and configuration.
|Evidence|What it may reveal
|DTC records, freeze-frame data|Fault conditions and reactions
|Event logs, time stamps|Sequence and timing
|ECU software and calibration identifiers, programming records|Installed versions and update history
|Network and security logs, backend records|Communication events; authentication or security failures; remote service activity
**Preserve evidence:** record the original condition (vehicle and ECU identification, software and calibration versions, DTCs and status, relevant event records, date and time, tool used, customer symptoms); preserve diagnostic reports, logs and screenshots in original form; avoid clearing faults, resetting modules, reprogramming or changing configuration before capture unless safety demands it; record every action (who, what, tool, when, why, result); and keep a **chain of custody** (who collected, accessed and transferred the evidence, where it is stored, whether integrity was maintained). Follow OEM, organisational and legal procedures.
## 6.62.4 Timelines
|Time (example)|Event
|09:14:02|ECU communication normal
|09:14:07|Diagnostic session initiated
|09:14:09|Security-related event recorded
|09:14:12|Communication timeout
|09:14:15|ECU reset
|09:14:40|Vehicle enters reduced-function mode
Timestamps need care: different ECUs can have different clock sources, accuracy, drift, wrong time after power loss, unsynchronised counters, time representations and log retention. A timestamp alone does not prove causation; compare ECU event records, fault timestamps, operating conditions, network events, programming history, supply measurements, security logs and backend records to reconstruct the most defensible sequence. Detection methods (rules, signatures, frequency, statistics, behaviour, specification) are covered in 6.56; an IDS alert is a clue to correlate, not a root cause.
## 6.62.5 Response lifecycle and recovery
|Phase|Content
|Identification|Customer complaint, security alert, DTC, event log, abnormal network behaviour, integrity warning, OEM notification
|Analysis|Which ECUs and functions; electrical, software, network or security cause; evidence of unauthorised access; is the vehicle safe to operate?
|Containment|Restrict affected functionality, isolate a system by approved procedure, disable a compromised service by an OEM-supported method, prevent further access, keep the vehicle out of service. **No improvised network disconnection or bypassing of safety-critical systems**
|Remediation|Approved software restoration or updates, correct configuration, OEM credential or key lifecycle actions, component replacement, network or supply repair
|Recovery|Verified software integrity, communication, configuration, no relevant active faults, correct function, vehicle safety, required commissioning and authorisation
|Lessons learned|Root cause, affected systems, timeline, repair, verification, preventive recommendations
**Recovery is not clearing fault codes.**
|Verification|Purpose
|ECU identification|Correct modules
|Software integrity; calibration; configuration|Approved state
|Network communication; DTC review|Normal communication; remaining faults
|Security status|Applicable controls working
|Functional tests; safety assessment|Repaired functions; safe for intended operation
|Repair documentation|Work and results recorded
If a compromise is confirmed or suspected, follow the OEM's incident and recovery procedures; key replacement, certificate revocation or credential re-provisioning may need OEM-controlled processes. Standards: ISO/SAE 21434 (lifecycle cybersecurity engineering), UNECE R155 (cybersecurity management and type approval), R156 (software update management), ISO 14229 (UDS), AUTOSAR SecOC (6.60).
### Simulated case: unexpected reduced power
Intermittent reduced power, several communication DTCs, a recent software update and a security event in the diagnostic report. Reduced power may be self-protection. First decide whether the vehicle is safe to drive; then check the 12 V battery, ECU supply, ground drop, fuses, connectors and network; collect DTCs, ECU identification, software and calibration data, freeze frames, event records and communication faults; build a timeline of update, first symptoms, communication faults, resets and security events; consider a low-voltage event causing resets, network wiring fault, incomplete or incompatible update, wrong configuration, or a confirmed security event; repair and verify. **A cybersecurity event is diagnosed with the same discipline as an electrical fault: evidence, affected system, competing explanations, root cause, repair, verification.** Do not declare an attack without supporting evidence.
# 6.63 Threat Analysis and Risk Assessment (TARA), Attack Trees and Security Goals
Detection (6.56) works after something happens; **TARA (Threat Analysis and Risk Assessment)** works before a system is designed, deployed or compromised. Instead of asking "how do we secure this ECU?", the engineer asks: what must be protected, what could go wrong, who or what could cause it, how could it happen, what would the consequences be, how feasible is it and which protections are needed? TARA is the structured method used under ISO/SAE 21434. It lets engineers prioritise protection by risk instead of adding every feature everywhere. Terms such as asset, threat, vulnerability and the simple likelihood-by-impact score are in 6.55; this chapter shows the fuller engineering workflow.
## 6.63.1 Workflow
|Step|Question
|1 Identify assets|What needs protection?
|2 Identify damage scenarios|What undesirable outcome could occur?
|3 Identify threat scenarios and attack paths|How could the damage happen?
|4 Assess impact and attack feasibility|How severe, and how achievable?
|5 Determine cybersecurity risk|Which risks have priority?
|6 Define goals, requirements and treatments|What protection is required, and how is it verified?
TARA is an engineering analysis that links possible attacks and their consequences to security requirements; it is not a checklist.
## 6.63.2 Assets and damage scenarios
Assets include data, functions, software, credentials, communications and vehicle behaviour, not only parts. Engineers classify them by safety relevance, operational importance, financial value, privacy sensitivity and availability, integrity and confidentiality needs.
|Asset|Why it matters
|HV battery control functions|Battery limits and safe operation
|Torque-control functions|Requested propulsion torque
|Brake-control functions|Braking and stability coordination
|ECU software; configuration|Controller behaviour; operating parameters
|Diagnostic credentials|Access to restricted services
|Communication messages|Control and status information
|Charging control|Safe charging
|Vehicle identity data; OTA update system|Identity and associations; software throughout the lifecycle
A motor torque command, for example, has a high integrity requirement. A **damage scenario** is the undesirable outcome for an asset, stated without yet naming the method:
|Asset|Potential damage scenario
|Motor torque control|Unauthorised torque behaviour
|Battery management function|Incorrect battery control information
|Charging system|Disruption or unsafe charging operation
|ECU software|Unauthorised modification or loss of integrity
|Vehicle communication|Loss of availability or trust
|Telematics data|Unauthorised access to sensitive information
|Gateway|Loss of communication isolation or routing control
Damage is not a threat: asset (torque control) leads to damage scenario (unauthorised or incorrect torque behaviour) with potential impact on vehicle safety and controllability.
## 6.63.3 Threat scenarios, attack paths and attack trees
A **threat scenario** describes how a threat could lead to a damage scenario: unauthorised access, malicious software, compromised credentials, manipulated communication, software integrity failure, denial of service, misuse of diagnostic functions or exploitation of an external interface. Example for a gateway: asset, the vehicle gateway; damage, unauthorised communication reaches a protected network; threat, an external interface or compromised component undermines network access controls; impact, unauthorised access to functions or loss of communication integrity.
An **attack path** (6.55.7) runs from an external interface through a connected ECU and the gateway to the protected function. At each boundary engineers ask what access is permitted, what is authenticated, validated, isolated and monitored, and what happens when a check fails. No single mechanism should protect the whole vehicle.
!img:p581_0 An example system context for attack-path analysis: paths A, B and C reach a protected airbag ECU through Wi-Fi or Bluetooth and the infotainment unit and gateway, through a Wi-Fi OBD adapter, and through a vehicle speed sensor input.
An **attack tree** breaks a high-level objective into smaller conditions or subgoals. For a software update the root objective is to **prevent unauthorised software installation**, supported by branches for software authenticity (untrusted packages not accepted, installation restricted to authorised operations), ECU integrity (boot and software validation) and recovery (restoring trusted software after failure). Validating a package signature alone may not be enough if the ECU also lacks access control, secure boot, version control or recovery protection. Trees reveal missing controls, single points of failure, weak trust boundaries, several paths to the same damage and controls that depend on other controls.
## 6.63.4 Impact, feasibility and risk
|Impact category|Example
|Safety|Effect on occupants or road users
|Operational|Vehicle function unavailable
|Financial|Repair, warranty or economic loss
|Privacy|Unauthorised access to personal or vehicle data
|Reputation|Loss of customer or public confidence
|Legal and regulatory|Compliance or liability
The assessment depends on the real architecture, separation mechanisms, privileges and safety functions, not on the ECU's name: a compromised infotainment function matters only through whatever interaction the architecture allows with other systems.
**Attack feasibility** estimates how difficult the threat scenario would be, from the required knowledge, equipment, time, vehicle access, privileges, opportunity, exposure, existing protections and repeatability. It is not a guess about how clever an attacker is. Illustrative levels: low (significant barriers), medium (possible with moderate resources), high (comparatively achievable), very high (few barriers); formal methods define criteria and scoring.
Risk combines impact and feasibility through a defined method. The 6.55 multiplication is a simplified teaching device; a formal TARA does not simply multiply two arbitrary numbers.
|Impact \ Feasibility|Low|Medium|High
|Low impact|Low|Low|Medium
|Medium impact|Low|Medium|High
|High impact|Medium|High|High
This matrix is a simplified teaching example, not an ISO/SAE matrix. A severe impact does not make an attack highly feasible, and an easy attack with trivial impact stays low risk; both must be assessed.
## 6.63.5 Goals, requirements and controls
A **cybersecurity goal** states what must be achieved; a **requirement** turns it into something implementable, testable and verifiable.
|Risk|Cybersecurity goal
|Unauthorised diagnostic access|Restrict diagnostic services to authorised entities
|Untrusted software installation|Ensure only approved software can be installed
|Message manipulation|Protect integrity and authenticity of critical communication
|Unauthorised configuration|Prevent modification of protected configuration
|Communication disruption|Detect and manage abnormal communication
|Sensitive data exposure|Protect sensitive vehicle information from disclosure
For the goal "prevent unauthorised ECU software installation" the requirements might be: the ECU verifies software authenticity and integrity before installation, programming access is restricted, compatibility is validated, installation failure has a defined recovery mechanism and security events are recorded when required.
|Control|Protection purpose
|Secure boot; digital signatures|Verify software at start-up; verify authenticity
|HSM|Protect cryptographic operations and keys
|Secure diagnostic access|Restrict protected services (6.61)
|SecOC|Authenticate selected messages (6.60)
|Gateway filtering; IDS|Control traffic between networks; detect suspicious activity (6.56)
|Encryption; access control; software recovery|Confidentiality; restrict functions and resources; restore a trusted state
Controls are chosen from the threat analysis, architecture and risk, not simply because they are available.
## 6.63.6 Safety and security together, with a charging example
|Functional safety|Cybersecurity
|Prevents unreasonable risk from malfunctioning behaviour|Prevents or manages risk from malicious or unauthorised behaviour
|Hazards and safety analysis; may define safe states|Threats, attacks, vulnerabilities; TARA; protection, containment and recovery
|ISO 26262|ISO/SAE 21434
For motor torque control, safety may require that a malfunction is detected and handled safely, while security requires that unauthorised messages cannot influence torque. A system can be functionally safe against accidental faults yet vulnerable to malicious activity, and the reverse; both analyses are needed (6.42, 6.64).
|TARA element|Example: EV charging system (inlet, EVSE interface, OBC, BMS, control modules)
|Asset|Charging control and battery charging limits
|Damage scenario|Charging becomes unauthorised or improperly controlled
|Threat scenario|A compromised or untrusted communication source influences a protected charging function
|Impact|Possible charging disruption, equipment damage or safety consequences, depending on the failure
|Attack feasibility|Evaluated from access, exposure, required capability and existing controls
|Risk determination|By the project's defined methodology
|Goal|Prevent unauthorised influence on charging control
|Requirements|Authenticate relevant communication, validate charging parameters, enforce operating limits, detect abnormal conditions
|Verification|Test authentication, integrity checks, parameter limits, fault handling and recovery
The aim is not to assume the charging system is vulnerable but to examine systematically how a threat could affect it, identify the protections and verify them by testing. The frameworks involved are ISO/SAE 21434, ISO 26262, UNECE R155 and R156, ISO 14229 and AUTOSAR.
# 6.65 Network Anomaly Detection, CAN Traffic Monitoring and Event Correlation
The basics of IDS, IPS, detection methods, event logs and the IDS-versus-DTC distinction are in 6.56. This chapter adds the monitoring methods themselves. A network can be electrically healthy while something abnormal happens logically, with messages arriving, ECUs online and no conventional DTC stored.
|Diagnostic layer|Technician asks
|Electrical|Is the physical bus operating correctly (levels, termination, waveform; 6.13)?
|Communication|Are frames transmitted and received correctly (error frames, bus-off; 6.18)?
|Cybersecurity|Is the communication expected, authentic, authorised and behaving normally?
A message can have a valid waveform, bit timing, frame structure and CRC and still be suspicious: sent by an unexpected source, at an abnormal rate, with an unexpected value or in an inappropriate operating state. These layers must not be confused. **Classical CAN and CAN FD do not identify the transmitting ECU by a cryptographically authenticated identity; a CAN ID is not proof of who sent the frame.** That is one reason SecOC (6.60) is used where injection or modification must be prevented.
## 6.65.1 What a CAN monitor observes
|Parameter|What it tells the engineer
|CAN ID|Message identifier and arbitration priority
|Timestamp; inter-arrival time|When a message arrived; time between successive messages
|Data bytes; DLC|Payload values; length
|Bus load; error frames; message count|Network utilisation; error activity; frequency and volume
|Source attribution|May be inferred from architecture, but the ID alone does not authenticate the sender
## 6.65.2 Frequency and timing
Each ECU sends messages on a schedule or on events, so expected timing can be learned or defined. A message normally sent every 20 ms that suddenly arrives at 2 ms, 1 ms, 2 ms intervals is flagged. Possible causes: incorrect ECU software, faulty ECU behaviour, wrong configuration, network overload, an unexpected operating mode, diagnostic activity or a security event; the IDS identifies the anomaly and investigation finds the cause.
$$\Delta t=t_{n}-t_{n-1}
Where Δt = time between messages, t_n = current message timestamp, t_(n−1) = previous timestamp.
### Worked example
Given: messages at 100.000, 120.000, 140.000 and 160.000 ms.
$$\Delta t=120-100=20\ \mathrm{ms}
and likewise 20 ms for each following pair: a consistent periodic interval. Irregular intervals may be flagged. Abnormal timing can come from software scheduling problems, congestion, bus faults, gateway delays, wrong configuration, event-driven traffic or malicious activity. Timing is valuable because some abnormal behaviour shows in timing although the payload looks normal.
## 6.65.3 Signal values, plausibility and behaviour
An IDS can also check values and relationships: vehicle speed, motor speed, accelerator position, brake status, steering angle, battery temperature, state of charge, requested and actual torque. If speed says stationary while motor data shows sustained rotation inconsistent with the state, a plausibility anomaly results, caused equally by a sensor fault, wrong scaling, corrupt data, calibration issue, ECU malfunction, communication problem or a security event.
|Plausibility diagnosis|Cybersecurity monitoring
|Is the value physically reasonable?|Is the value or message behaviour suspicious from a security view?
|Finds sensor and control inconsistencies using physical relationships|Finds possible unauthorised or abnormal behaviour using security rules, patterns and context
|May detect mechanical or electrical faults|May detect manipulation or abnormal access
**ECU behavioural analysis** compares behaviour with an expected profile: defined start-up sequence, operating modes, expected communication partners, known diagnostic services, message timing, software version, state transitions, limited privileges and approved outputs. A gateway normally receives approved traffic, forwards permitted messages, rejects unauthorised diagnostic requests and records defined events; unexpected diagnostic attempts, repeated authentication failures, unusual traffic, unexpected state changes, abnormal resource use or repeated resets lead the engineer to ask whether the cause is a malfunction, misconfiguration, maintenance activity or a security incident.
## 6.65.4 Detection methods in more detail
|Method|Notes
|Rule-based|A message outside an approved condition, a denied protected request, a frequency above a threshold, an unexpected ECU state. Simple and predictable but cannot catch every anomaly; rules may be too strict or too loose
|Statistical|Monitors mean frequency, distributions, timing variation, load, trends; limited because normal behaviour depends on state (stationary, accelerating, charging, regenerating)
|Behavioural|Judges behaviour over time against vehicle state, ECU mode, communication relationships and sequences; a workshop programming session is normal in the workshop and unexpected while driving
|Machine learning|Classification, clustering, anomaly scoring, time-series analysis; can find patterns rules miss but brings false positives and negatives, training-data quality, operating-state variation, model drift, limited resources, explainability and validation issues. It must not replace deterministic safety mechanisms or trusted security controls
$$\mu=\frac{1}{N}\sum_{i=1}^{N}x_{i}\qquad\sigma=\sqrt{\frac{1}{N}\sum_{i=1}^{N}\left(x_{i}-\mu\right)^{2}}
Where μ = mean, σ = standard deviation, x_i = the i-th observation (for example one message interval) and N = number of observations. They describe normal data, but a single baseline is rarely enough.
## 6.65.5 False results, correlation and operating state
|False positive|False negative
|Legitimate behaviour flagged (for example an update changes the traffic pattern)|A real incident is not detected
|Alarm triggered; the incident does not exist|No alarm; the incident exists
|Wasted time, possible unnecessary action|Threat undetected, continued exposure
False negatives arise when the behaviour resembles normal traffic, a rule is incomplete, the anomaly is subtle, coverage is limited, the event is not recorded or the model does not recognise it. Too many false alerts erode trust; too many misses reduce value.
**Correlation** combines events: repeated authentication failures, a denied diagnostic request, unusual gateway traffic, an unexpected ECU reset and a network DTC within seconds mean more together than separately, and the combined assessment decides between a security incident, electrical fault, software issue or another cause.
|Vehicle state|Potentially normal activity
|Parked|Sleep transitions, background telematics communication
|READY|Powertrain communication and control
|Charging|Charging communication and energy management
|Workshop|Diagnostic sessions and authorised testing
|Software update|Programming traffic and controller resets
|Recovery|Restricted functionality and recovery procedures
State-aware monitoring avoids misreading normal activity as suspicious.
## 6.65.6 Where the IDS sits, and the workshop procedure
|Location|Benefits|Limits
|In an ECU|Access to internal events, fast local detection|Limited processing, limited view of other networks
|Gateway|Visibility across segments, central correlation|May not see internal ECU activity; needs capacity; a central monitoring dependency
|Distributed|Powertrain, gateway and connectivity monitors with central analysis|Needs secure communication, synchronised events and a clear response architecture
Alerts and DTCs differ: a vehicle can have a cybersecurity alert without a DTC, a DTC without any incident, a communication DTC proves no attack, and the absence of an alert does not prove the vehicle is secure.
**Investigating an IDS alert:** confirm the vehicle condition (parked, charging, READY, driving, maintenance); record the alert identifier, ECU, timestamp, severity, details and triggering conditions; preserve DTCs, freeze frames, ECU identifiers, software versions, network logs and security records before clearing or resetting; check supply, grounds, wiring, connectors and signals; correlate alerts with resets, diagnostic activity, communication faults, updates and operating state; decide the likely cause (electrical, software, configuration, network, operational or security); apply approved corrective action by OEM procedures; verify network behaviour, operation, DTC status, security state and function.
### Simulated case: abnormal CAN traffic, no network failure
The waveform looks normal, no bus-off exists, several ECUs stay online, the IDS reports abnormal timing, the gateway records unexpected traffic and a powertrain communication warning appears occasionally. The normal waveform reduces the likelihood of some physical faults without excluding intermittent wiring, termination, supply or ground problems; the timing anomaly may come from scheduling, congestion or configuration; resets may be internal faults, supply instability or a watchdog. Correlate supply and ground, reset reasons, network load and error statistics, message timing, software and configuration compatibility, gateway logs, diagnostic activity and IDS timing. **A normal CAN waveform does not prove normal network behaviour, and an IDS alert does not prove an attack.**
# 6.66 Forensic Data Acquisition, Trace Analysis and Evidence Integrity
When something abnormal happens, the aim is to reconstruct the sequence of events, preserve evidence without destroying it and report facts separately from interpretation. Evidence handling principles, chain of custody and event timelines are introduced in 6.62.
|Evidence source|Information potentially available
|DTC memory; freeze frames|Fault status; parameters at the fault
|ECU event logs; gateway logs; IDS logs|Resets and state transitions; routing events; alerts
|Diagnostic logs; software identifiers; programming records|Session activity; versions; update history
|CAN or CAN FD trace; Ethernet trace|Timestamped frames; packets and sessions
|BMS records; telematics and cloud records; workshop records|Battery protection events; remote service and update events; repairs and ECU replacements
Availability, retention and access depend on the OEM, ECU, model, software and connected-service architecture. Different record types do different jobs:
|Record type|Primary purpose|Typical content
|DTC memory|Fault reporting|Fault codes, status, occurrence
|ECU event log|System event recording|Resets, transitions, initialisation
|Security log|Security monitoring|Authentication failures, access events, integrity alerts
For intermittent VCU communication loss the DTC memory may show a network communication fault, the ECU event log a VCU reset and the security log unusual diagnostic access just before the reset; together they say more than any one.
## 6.66.1 Acquisition methods and volatile data
Evidence can be obtained through the diagnostic tool, a CAN or CAN FD logger, an Automotive Ethernet capture, OEM diagnostic or engineering tools (internal event records, programming history, security records, reset information) and connected-vehicle or backend records (remote commands, OTA history, service events, server-side timestamps, account events), depending on authorisation.
|Volatile data|Non-volatile data
|RAM; may be lost when power is removed|Flash, EEPROM; generally retained
|Runtime operation; can disappear rapidly|Persistent records and configuration; may survive power cycles
Power interruptions can destroy volatile evidence, so decide what to capture before disconnecting power, within the safety and OEM requirements.
## 6.66.2 Trace analysis
A trace lists frames with timestamp, CAN ID, DLC and data bytes. Raw bytes must be decoded into signals (speed in km/h, motor speed in rpm, torque in Nm, state) using the correct message definition and conventions (6.35). The source's illustrative trace does not match its example decoded values, which is itself the lesson: an incorrect ID, message definition, byte order, scaling or offset produces false conclusions.
## 6.66.3 Timestamp synchronisation
Records from different sources may not share a clock: ECUs start at different times, use different sources, drift, may lose time on reset or have no real-time clock, some record only elapsed time, tools and ECUs differ, and backend records may use UTC while the vehicle uses local time.
$$\Delta t=t_{A}-t_{B}
Where Δt = clock offset between sources A and B at a given time.
### Worked example
Given: gateway 10:15:20.500, VCU 10:15:18.200.
$$\Delta t=20.500-18.200=2.300\ \mathrm{s}
The gateway is 2.3 s ahead of the VCU, so the order of the raw times may not be the real order of events. Rebuild a timeline by collecting records, identifying each clock reference, determining offsets where possible, evaluating drift, noting resets that affect timestamps and converting everything to one reference.
|Corrected time (illustrative)|Source|Event
|14:32:00.000|Gateway|Vehicle network active
|14:32:00.150|VCU|Powertrain communication established
|14:32:05.400|Gateway|Unusual communication activity
|14:32:05.650|IDS|Timing anomaly detected
|14:32:06.100|VCU|Reset event
|14:32:06.900|Diagnostic tool|Communication DTC retrieved
## 6.66.4 Evidence integrity and chain of custody
A cryptographic hash of an evidence file changes if the file changes; recording it at acquisition lets anyone verify later that it is unchanged. Workflow: acquire by an authorised method, preserve the original, calculate and record the hash, analyse a working copy and verify integrity.
|Custody record field|Information recorded
|Evidence ID; vehicle reference|Unique reference; authorised identification
|Description; acquisition date and time; collector|Type of data; when and by whom
|Acquisition method; source|Tool and procedure; ECU, gateway, tool or server
|Hash value; storage location|Integrity check; controlled storage
|Transfer and access history; notes|Who received, who accessed; limitations
Without it, it may be hard to show whether data was altered, the wrong file analysed, evidence incomplete, records mixed between vehicles or the data reliable. Treat digital evidence like physical evidence. Do not clear memory, reset modules, reprogram, change configuration or overwrite logs before capture, except for an immediate safety need.
## 6.66.5 Investigation sequence and report
+ Identify the abnormality and vehicle condition.
+ Assess safety, including HV precautions.
+ Preserve evidence against unnecessary changes.
+ Acquire authorised ECU records, DTCs, traces and security logs.
+ Record acquisition details, hashes and custody.
+ Analyse sequences, communication, software identifiers, timing and physical measurements.
+ Correlate across ECUs, networks, tools and relevant backend records.
+ Determine the most strongly supported cause, documenting uncertainty and alternatives.
+ Apply authorised repair or security recovery and verify.
+ Write the final report with findings, evidence, limitations, actions, results and recommendations.
A report should clearly separate measured facts from interpretation. Sections: vehicle information; customer complaint; initial condition; evidence acquired; evidence integrity; technical analysis (network, ECU behaviour, electrical measurements, timestamps, software and configuration); findings (confirmed observations, supporting evidence, alternative explanations, limitations); root cause or assessment (confirmed, probable, unresolved); corrective actions; final verification (DTC, network and security status, vehicle function); conclusion. **A report must never state that a vehicle was hacked unless the evidence supports it.**
### Simulated case: evidence correlation
The DTC scan shows a communication fault between controllers, the VCU log an unexpected reset, the gateway log a communication anomaly, the CAN trace messages interrupted around the event, a low-voltage measurement a brief supply drop and the software record no confirmed unauthorised change. The interruption may have been caused by the supply disturbance and ECU reset, and the gateway anomaly may be a consequence of the disrupted communication rather than an attack. Investigate the low-voltage supply, reset mechanism, network recovery and gateway event logic before concluding there was an incident.
# 6.67 Vulnerability Management, CVE, CVSS and Security Patching
A **vulnerability** is a weakness that could be exploited; it exists whether or not anything has happened. It may affect ECU firmware, operating systems, communication protocols, diagnostic services, connected applications, telematics modules, Bluetooth or Wi-Fi interfaces, Automotive Ethernet, USB, cloud services, OTA systems or cryptographic implementations. A telematics ECU with a vulnerable software library may start normally, communicate on CAN, store no DTC and perform every normal function while the weakness exists.
|Term|Meaning
|Fault|A system fails to operate as intended
|Vulnerability|A weakness that could be exploited
|Exploit|A technique or code that takes advantage of the weakness
|Compromise|Security has actually been violated
A vulnerable ECU is not necessarily compromised, and a compromised ECU does not necessarily show a conventional electrical fault.
## 6.67.1 CVE and CVSS
**CVE (Common Vulnerabilities and Exposures)** is a standard system of identifiers for publicly known vulnerabilities, so engineers, manufacturers and researchers can refer to the same weakness without ambiguity. A record holds an identifier, description, affected software and versions, references and publication details (the example identifier CVE-2025-12345 is illustrative, not real). A CVE does not repair anything and does not say whether a particular vehicle is affected.
**CVSS (Common Vulnerability Scoring System)** rates technical severity from 0.0 to 10.0. The usual CVSS v3.1 bands are:
|Score|Severity
|0.0|None
|0.1–3.9|Low
|4.0–6.9|Medium
|7.0–8.9|High
|9.0–10.0|Critical
CVSS v4.0 uses different boundaries for some categories, so always identify the version. Factors include attack vector, complexity, required privileges, user interaction, scope and the confidentiality, integrity and availability impacts.
## 6.67.2 Severity is not vehicle risk
|Vulnerability severity|Vehicle-specific risk
|Technical seriousness of a weakness; standardised metrics; reusable across products|Risk in a particular configuration; needs architecture and operating context; depends on ECU, software, exposure and controls
|Helps prioritise analysis|Helps prioritise mitigation and remediation
Before acting on a vulnerable library in a telematics ECU, establish: is the library installed, is the affected version present, is the vulnerable feature enabled, is the interface reachable, what privileges are required, are other controls effective, can the weakness reach another vehicle domain and what could result. **A high CVSS score demands attention; it is not a complete vehicle risk assessment.**
The **attack surface** (6.54.2) is the set of exposed interfaces, services and pathways (cellular telematics, Wi-Fi, Bluetooth, USB, OBD, Automotive Ethernet, CAN and CAN FD, the OTA system, the mobile application and the cloud backend). An interface existing does not make it vulnerable: judge it with its authentication, authorisation, isolation, encryption, input validation, monitoring, software version, configuration and exposure conditions.
## 6.67.3 Software inventory and applicability
You need a reliable inventory before deciding whether an ECU is affected: ECU name, hardware part number, software part number and version, calibration ID, bootloader version, supplier, manufacturing information and vehicle configuration. If a weakness affects software versions 2.0 to 2.7 and a vehicle has ECU A at 2.3, ECU B at 2.8 and ECU C with a different hardware variant and software branch, only ECU A is shown to be affected; similar names and functions prove nothing. Check applicability against the affected product, version, hardware variant and conditions stated in the vulnerability information.
## 6.67.4 Patching an ECU
A security patch may arrive by OTA, dealer or workshop programming, ECU replacement with approved programming or a coordinated multi-ECU package (6.31, 6.39A, 6.58). An ECU is not a PC: it may interact with battery management, inverter torque, braking, charging, thermal control and networks, so a patch must suit the architecture and be validated. One that fixes a weakness can introduce a new problem if compatibility or validation is inadequate.
|Lifecycle step|Content
|1 Discovery|Research, reports, testing or monitoring
|2 Identification|Affected component, versions, conditions
|3 Risk assessment|Severity, exposure, vehicle impact, controls
|4 Remediation planning|Patch, configuration change, mitigation or other action
|5 Validation|Security, compatibility, safety and function
|6 Deployment|Approved delivery
|7 Verification|Installation, software identity, operation
|8 Monitoring|Remaining exposure, effectiveness, new events
The process is continuous because new weaknesses appear after software is in service.
|Validation|Content
|Integrity and source|Signature, secure package validation, version, integrity checks, approved source
|Compatibility|ECU hardware, vehicle model, dependencies, other ECU versions, network and configuration
|Function|For an EV, as relevant: READY transition, charging, torque request and delivery, regenerative braking, thermal control, inter-controller communication, diagnostics
|Safety|No unintended behaviour in safety-related functions
|Recovery|OEM recovery available; failure handling appropriate
|Post-update|Software identity, calibration, communication, DTC status, initialisation, function, security status
**A successful flash is not a validated repair**: it shows only that programming finished.
## 6.67.5 Remediation, prioritisation and rollback
|Strategy|Description
|Software patch; firmware update|Correct the underlying weakness; replace or modify firmware
|Configuration change; access restriction; network isolation|Restrict affected functionality; limit access to the interface; reduce exposure
|Service mitigation; monitoring enhancement|Approved temporary control; extra monitoring of the condition
|Component replacement|Replace hardware when required
A **permanent fix** removes the underlying vulnerability or the vulnerable condition; a **temporary mitigation** reduces risk meanwhile and is not equivalent to a patch, since the weakness may remain.
Prioritisation uses more than CVSS: severity, exploit availability, exploitation in the wild, exposure, affected vehicle population, vehicle function, safety impact, existing controls, patch availability and deployment feasibility. Illustrative categories (not an OEM system): A urgent (confirmed, highly exposed, credible exploitation, significant impact), B high (serious with relevant exposure but effective partial mitigation or limited applicability), C planned (limited exposure, low impact or not applicable).
**Rollback** returns software to a previous approved version, for example after a defect, incompatibility, failed initialisation, a rejected package or recovery. It carries security implications: an older version may contain the original vulnerability, lack newer controls, be incompatible with other ECUs, violate dependencies or be rejected by version control. Secure designs use version control, signed packages, integrity verification, **anti-rollback** mechanisms (blocking an older version that is no longer approved), recovery partitions, controlled fallback images and secure boot. Roll back only by approved OEM procedure, never by installing whatever previous firmware is available.
## 6.67.6 Lifecycle
|Stage|Security activity
|Development|Threat analysis, vulnerability testing, secure design
|Manufacturing|Secure provisioning, software installation, identity setup
|Delivery|Configuration verification, software status
|Operation|Monitoring, vulnerability assessment, updates
|Maintenance|Authorised diagnostics, ECU replacement, software repair
|Update lifecycle|Patch validation, deployment, verification
|End of service|Data protection, credential retirement, secure decommissioning
A vehicle stays in service for many years, during which new vulnerabilities appear, software ages, suppliers change and threats evolve, so security must be maintained throughout.
# 6.68 Risk-Based Remediation and Security Validation
A vehicle holds hundreds of software components across many ECUs, and not every weakness is equally urgent. A flaw in an isolated infotainment function has a different profile from one that could affect gateways, powertrain, battery management, braking, steering, remote access, diagnostic services or the OTA infrastructure. Do not treat every vulnerability as equally urgent; severity scoring and the general patch lifecycle are in 6.67.
## 6.68.1 Vulnerability, exposure and risk
|Term|Meaning|Example
|Vulnerability|A weakness in software, hardware or configuration|ECU software with a memory-handling flaw
|Exposure|The vulnerable component can be reached under certain conditions|A service accessible through a connected interface
|Exploitability|Practical ability to use the weakness|Needs a reachable service and specific conditions
|Impact|Consequence if exploitation succeeds|Unauthorised diagnostic access or ECU disruption
|Risk|Likelihood combined with consequence|A reachable gateway weakness with possible vehicle-wide effects
**A vulnerability identified is not a vehicle confirmed vulnerable, and neither is a successful exploitation demonstrated.** A family-wide flaw may not apply because the vehicle uses another software version, has the vulnerable service disabled, restricts access through a gateway, uses another hardware revision or has compensating controls. Confirm applicability from exact hardware, software, calibration, bootloader, supplier, component and configuration data: for instance a central gateway (revision C, software 4.12, connected telematics enabled) is compared with the advisory's affected range and corrected version, never with its name alone.
## 6.68.2 Risk factors and a simple matrix
|Factor|Engineering question
|Attack vector|Reachable remotely, locally, physically or through another interface?
|Attack complexity; privileges required; user interaction|Unusual conditions? Authenticated or privileged account? Does someone need to act?
|Scope|One ECU, or across security boundaries?
|Confidentiality, integrity, availability|Data exposed? Software, configuration or data altered? Functions disrupted?
|Safety impact|Could a safety-related function be affected indirectly?

|Likelihood|Impact|Priority (illustrative)
|Low|Low|Low
|Medium|Low|Moderate
|High|Low|Moderate
|Low|High|Moderate or high
|Medium|High|High
|High|High|Critical
Cybersecurity severity and functional safety severity are not identical; a security weakness could create a hazard, but that must be evaluated through a vehicle-level safety analysis (6.42).
## 6.68.3 Choosing the remediation
|Option|Description
|Software patch|Correct the vulnerable code, minimising changes elsewhere
|Firmware upgrade|Replace ECU software with a validated release containing the correction
|Configuration change|Disable or restrict an exposed feature where the OEM approves
|Network segmentation|Restrict communication between networks or domains
|Access-control improvement|Strengthen authentication, authorisation, credentials or diagnostic access
|Hardware replacement|When no approved software or configuration update can correct it
The choice must suit the ECU hardware, dependencies, vehicle configuration and OEM release requirements.
## 6.68.4 Verification after a security update
Programming completion is not completion of the patch. Verify four independent things:
|Check|Content
|Software identification|Correct ECU, correct version, calibration or coding retained where required, programming session completed
|ECU communication|Normal response, no unexpected communication DTCs, stable network, normal gateway communication
|Functional operation|Relevant systems still work; for a gateway update, diagnostic communication, restored ECU communication, normal wake-up and sleep, unaffected charging communication, operational powertrain communication
|Security status|Where OEM procedures and tools permit: correct security configuration, secure update status, authentication functions, version and integrity information, no unexpected security faults
**Regression testing** checks that previously working systems still work after a change; a fix for one problem can create another, especially where ECUs share communication paths, dependencies, diagnostic services or software components.
|System|Verification example
|Gateway|ECU communication routes correctly
|BMS|Battery data remains available
|VCU|Powertrain communication stays stable
|ABS/ESC|Required network communication is normal
|OBC|Charging coordination works
|DC-DC converter|LV supply and communication normal
|Telematics|Remote connectivity works
|Diagnostic system|Required services remain available
## 6.68.5 Secure OTA patching
The vehicle receives the package, checks authenticity and the digital signature of the authorised source, checks compatibility and installation conditions, installs, reboots or transitions under control, checks software status, reports success or failure and has a recovery mechanism if installation fails. Controls: signature verification, secure boot, anti-rollback where required, update authorisation, integrity checks, protected credentials, fail-safe recovery and controlled sequencing. **A vehicle must never install a package simply because it arrived over a network.**
### Simulated case: gateway advisory, no symptoms
The customer receives a manufacturer notice recommending a security update; the connected BEV has a central gateway with software in the affected range, no relevant DTCs, normal communication and an OEM-approved correction available. Identify the vehicle (VIN through the approved workshop system, configuration, ECU identification); confirm applicability against the advisory; check programming prerequisites, battery support, dependencies, campaign instructions and recovery; prepare the vehicle and stable low-voltage power by the OEM procedure; install the approved software with authorised equipment; verify identification, completion, communication stability and security status; run regression checks on gateway, powertrain, charging and diagnostic communication; and record the old and new versions, result, checks and any faults.
|Before updating|After updating
|Confirm vehicle and ECU identification|Confirm programming completed
|Confirm vulnerability applicability|Verify new software identification
|Verify the approved correction and version|Check ECU communication
|Review OEM prerequisites and recovery instructions|Scan for current relevant DTCs
|Confirm low-voltage support|Perform specified functional checks; verify security status where supported; record the result
# 6.68A Automotive Security Testing: Scope, Test Planning and Retesting
Security testing evaluates whether the security controls of an ECU, gateway or vehicle system behave as designed. It is performed only with authorisation, in a controlled test environment, with approved equipment and defined boundaries. This chapter covers how such testing is planned, recorded and verified; it does not describe ways of defeating protections. Typical questions: can an unauthorised device reach a vehicle network, are diagnostic functions protected, does the gateway enforce its restrictions, can an ECU detect invalid communication, is firmware integrity protected, are updates authenticated, are credentials protected, does the vehicle respond safely to abnormal communication and can a compromised component affect other domains?
|Automotive diagnosis|Security testing
|Finds electrical or mechanical faults|Evaluates security weaknesses
|Measures voltage, current, resistance|Examines security controls and attack surfaces
|Checks DTCs and live data|Tests authorised security scenarios
|Identifies failed components|Identifies exploitable weaknesses
|Restores normal function; confirms the repair|Evaluates resilience; confirms controls and remediation
Both use diagnostic tools, network data, ECU information and test benches, but their objectives differ. The attack surface is as in 6.54.2 and 6.67.2, with keyless entry and GNSS (position and timing integrity) as further entries; an interface is a vulnerability only if its authentication, authorisation, input validation, isolation, secure communication, monitoring, rate limiting and fault handling are inadequate.
## 6.68A.1 Scope, authorisation and safety
The scope names the systems permitted for testing (ECU or subsystem, network segments, interfaces, software versions, test vehicle or bench), authorised methods, duration and responsible people, and lists exclusions: production vehicles not designated for testing, public-road testing without authorisation, unapproved HV powertrain manipulation, safety-critical actuator commands outside an approved laboratory setup, unapproved changes to vehicle security systems and interference with customer or third-party systems. Testing must never endanger occupants, technicians, the public or unrelated network infrastructure.
> Network interfaces and ordinary bench instruments are not safe for direct connection to high-voltage traction circuits. Security testing never overrides HV safety requirements.
A bench with controlled power, simulated networks and repeatable conditions is preferred to a vehicle: on a vehicle an ECU may be linked to torque production, contactor control, braking, steering assistance, thermal management and motion, so a test harmless on a simulator could be dangerous. Equipment includes diagnostic tools, CAN and CAN FD and Ethernet interfaces, oscilloscopes, logic analysers, ECU test benches, hardware-in-the-loop (HIL) simulators, approved programming tools, network analysers and an engineering workstation for documentation.
## 6.68A.2 Planning and the test sequence
|Planning stage|Activity
|1–3|Define the objective; identify the target system; identify interfaces and trust boundaries
|4–5|Review architecture and documentation; identify relevant threats
|6–8|Define test cases; establish safety controls; define pass or fail criteria
|9–10|Execute approved testing; record evidence
|11–12|Evaluate findings; validate remediation
A good objective is specific: "evaluate whether a vehicle gateway enforces its authorised communication policy between infotainment and powertrain network domains". The assessment moves through six phases: reconnaissance from authorised sources (ECU inventory, identifiers, architecture, diagnostic documentation, security specifications, bench documentation); attack-surface mapping (entry points, trust boundaries, dependencies); threat analysis (what asset, who could attempt access, through which interface, which control should prevent it, what happens if it fails, could safety-related functions be affected); controlled testing; evidence analysis against the expected behaviour; and reporting and remediation.
|Interface|Asset|Control to evaluate
|Diagnostic|ECU functions|Authentication and service authorisation
|Gateway|Network domains|Filtering and communication policy
|Wireless|Connectivity ECU|Identity and access control
|OTA|ECU firmware|Signature and integrity verification
|USB|Infotainment|Input handling and isolation
## 6.68A.3 What is verified
Testing verifies that the expected control behaves correctly; it is not just trying to make something fail. Areas: hardware security (HSM use, key storage, debug-interface access control, hardware identity, memory protection, physical access, tamper controls where implemented); software security (secure boot, firmware integrity, input validation, error handling, memory protection, dependency management, update authorisation, recovery); network security (gateway filtering, segmentation, communication authorisation, message validation, abnormal-communication detection, availability); diagnostic security (authentication, privileges, protected services, session management, logging, handling of unauthorised access).
|Test ID (example)|Objective|Expected behaviour
|SEC-01|Verify ECU identification|Authorised identification data is returned
|SEC-02|Restricted diagnostic access|Protected functions stay inaccessible without authorisation
|SEC-03|Gateway policy|Unauthorised cross-domain communication is rejected
|SEC-04|Update authenticity|Invalid or untrusted packages are rejected
|SEC-05|Firmware integrity|Unexpected integrity changes are detected
|SEC-06|Authentication handling|Invalid authentication is handled securely
|SEC-07|Security logging|Relevant events are recorded where required
|SEC-08|Network anomaly response|Unexpected behaviour is handled as designed
|SEC-09|Recovery behaviour|The ECU recovers safely from approved fault conditions
|SEC-10|Security configuration|Required settings remain active
Each test must check a defined requirement, expected behaviour and measurable result. For a **gateway** test the bench uses a laboratory gateway with simulated networks and documented policy; authorised communication must follow policy, unauthorised communication must be rejected, relevant behaviour logged, the gateway stay stable and no unintended function be affected. Record the test configuration, ECU and gateway software versions, network setup, test case ID, expected and observed results, evidence, pass or fail and logs.
For **diagnostic security**, verify session handling, enforced authentication, limited authorisation, protected restricted operations, timeouts so privileges do not persist, logging and safe handling of invalid requests, with authorised credentials and manufacturer-approved procedures (6.61). **Secure boot** tests confirm trusted software is accepted, invalid software is not, integrity verification runs, the chain is not silently skipped, failures follow the ECU design and recovery creates no unsafe condition; the purpose is to validate the mechanism, not defeat it on a production vehicle (6.57). **OTA** tests verify package authenticity, signature checking, integrity, compatibility, authorisation, downgrade restriction, interrupted-update recovery, true installation status and the recovery process (6.58, 6.67). The vehicle must not return to service just because an update shows a success message.
A resilient ECU handles invalid communication, unexpected input, lost communication, authentication or integrity failure, restarts, update interruption, congestion and unexpected diagnostic activity safely. The vehicle must remain secure without becoming unsafe: a gateway blocking unauthorised traffic must still pass the legitimate traffic that safe operation needs.
## 6.68A.4 Findings and retesting
|Finding severity (example)|Interpretation
|Critical|Severe compromise potential with major system impact
|High|Significant weakness with meaningful impact
|Medium|Limited exploitability or impact but needs remediation
|Low|Minor weakness
|Informational|Observation or improvement opportunity
Severity must rest on evidence, risk assessment and the manufacturer's methodology, not the tester's assumptions. A report entry holds the finding ID, component, test area, observation, security concern, potential impact, severity (possibly "pending engineering risk assessment"), recommended action and verification. It must distinguish a confirmed vulnerability, a potential weakness, unexpected behaviour, a configuration error, a test limitation and a false positive.
Retest by identifying the original finding, reviewing the corrective action, confirming the updated hardware, software or configuration, reproducing the original conditions, repeating the test, confirming the requirement now passes, checking regression, reviewing logs and evidence, updating the status and closing the finding only when the evidence is satisfactory. The finding lifecycle is OPEN (identified), ASSIGNED (owner and corrective action), FIXED (implemented), RETESTED (verification passed) and CLOSED (evidence reviewed).
### Simulated case: gateway policy validation in the laboratory
A bench has an infotainment ECU, central gateway, VCU, BMS, a simulated powertrain network and a diagnostic interface; the aim is to confirm that the gateway stops unauthorised communication from the infotainment domain reaching protected control domains. Result: authorised communication allowed, the unauthorised case rejected, gateway stable, security events recorded as specified, normal ECU communication and no relevant DTCs. **The conclusion holds only for the test cases performed; it does not prove the vehicle is immune to attack.** Testing belongs to the wider lifecycle processes of ISO/SAE 21434: risk assessment, threat analysis, requirements, verification and validation, vulnerability management, monitoring and incident response.
# 6.69 Cybersecurity Compliance, UNECE R155, ISO/SAE 21434 and Lifecycle Responsibilities
Vehicles are connected platforms with dozens of ECUs, CAN, CAN FD and Ethernet networks, wireless links, mobile apps, cloud services, OTA updates, diagnostic interfaces, ADAS and battery and powertrain control. These risks cannot be controlled by a technician repairing one ECU. Manufacturers must identify risks, design protective measures, verify requirements, monitor vulnerabilities, respond to incidents, manage updates and maintain security through the vehicle's operating life. **Compliance** is the structured framework for demonstrating that these activities are managed. Cybersecurity is a continuing management and engineering responsibility, not a one-time update or test.
## 6.69.1 UNECE R155 and R156
**UN Regulation No. 155** addresses vehicle cybersecurity and cybersecurity management systems for manufacturers within its applicable framework and is associated with type-approval requirements. At a high level the manufacturer must show a structured capability:
|Area|Manufacturer responsibility
|Governance|Establish responsibilities and organisational processes
|Risk management; threat identification|Identify and evaluate risks; understand threats and attack paths
|Security measures; verification|Implement appropriate controls; show they work
|Monitoring; incident response|Find new vulnerabilities and threats; manage incidents
|Lifecycle management|Address security throughout the vehicle's life
It is not a question of whether the car has an antivirus or a firewall, but whether the manufacturer has a systematic, effective process.
**UN R156** addresses software update management and the **Software Update Management System (SUMS)**. R155 covers cybersecurity management; R156 covers how software updates are managed. They are related but different, and they meet at updates, which can fix ECU bugs, communication faults, calibration issues, performance problems and vulnerabilities but must themselves be managed securely and verified (6.58, 6.67).
|Regulation|Main focus
|UN R155|Cybersecurity and the CSMS
|UN R156|Software update management and SUMS
## 6.69.2 The cybersecurity management system (CSMS)
A **CSMS** is the manufacturer's organisational framework for vehicle cybersecurity: processes, responsibilities, resources, policies and engineering activities. It runs as a continuing system, not a one-time project.
|Layer|Content
|Governance|Policies, responsibilities, resources
|Risk management|Threats, vulnerabilities, risk evaluation (TARA; 6.63)
|Engineering controls|Security architecture, requirements, implementation
|Verification|Testing, validation, evidence (6.68A)
|Monitoring and response|Vulnerabilities, incidents, corrective action (6.62, 6.67)
## 6.69.3 ISO/SAE 21434
**ISO/SAE 21434** is an engineering framework for managing cybersecurity risk across the lifecycle of road-vehicle electrical and electronic systems: concept, product development, system design, hardware and software engineering, production, operation, maintenance and decommissioning. Clause-level requirements are not reproduced here.
|Lifecycle stage|Cybersecurity activity
|Concept|Identify assets, threats and cybersecurity goals
|Development|Design and implement security requirements
|Verification|Validate that controls meet requirements
|Production|Maintain secure manufacturing and configuration processes
|Operation|Monitor vulnerabilities and emerging threats
|Maintenance|Apply approved updates and corrective actions
|End of life|Manage remaining risks and services
|Standard|Primary focus
|ISO/SAE 21434|Cybersecurity risk management
|ISO 26262|Functional safety of electrical and electronic systems
Cybersecurity protects against malicious or unauthorised actions, and functional safety addresses hazards from malfunction; a modern EV needs both (6.42, 6.63.6). The TARA workflow, with its example of a gateway, is in 6.63; it is how engineering teams justify why particular controls are needed.
## 6.69.4 OEM, supplier and workshop responsibilities
|OEM responsibility|Description
|Governance; threat management; risk assessment|Policies and accountability; threats and attack scenarios; risk evaluation
|Secure architecture; software security; ECU protection|Protective design; secure development and maintenance; ECU-level controls
|Supplier management; testing|Coordination with suppliers; verification and validation
|Vulnerability monitoring; incident response; updates|Track new weaknesses; investigate events; manage corrective updates
|Documentation|Evidence and cybersecurity records
These do not end when the vehicle is sold: connected vehicles stay in service for years and vulnerabilities appear after production. A vehicle is built from parts from many organisations (OEM, tier 1 and 2 suppliers, semiconductor and software providers, cloud and connectivity providers). A gateway, for example, combines MCU hardware security, an operating system, a communication stack, diagnostic software, a bootloader, a cryptographic library and application software, each with a supplier responsibility. A vulnerability in a third-party library can affect several ECU products, so supply-chain coordination, vulnerability reporting, software identification and controlled remediation are required.
**Vulnerability information** comes from software and semiconductor suppliers, libraries, research, databases, manufacturer advisories, incident reports, fleet monitoring and internal testing. The response runs from receiving the information through determining affected components and versions, assessing exploitability and impact, prioritising, developing and validating a correction and deploying and monitoring it (6.67).
**Incident response** at OEM level follows detection, analysis, containment, remediation, recovery and lessons learned (6.62). A workshop technician may need to preserve diagnostic information, record ECU software identification, document DTCs, follow OEM incident instructions, avoid unnecessary resets or software changes, perform authorised updates, verify post-repair operation and escalate suspicious behaviour. **A technician should not label a vehicle as hacked merely because there are communication faults or unusual DTCs.**
|Role|Primary responsibility
|OEM cybersecurity manager|CSMS governance and lifecycle management
|Cybersecurity engineer|Risk assessment and security architecture
|ECU software engineer; hardware engineer|Secure software development; hardware security
|Network engineer|Communication architecture and segmentation
|Penetration tester; validation engineer|Authorised security assessment; security and functional verification
|Supplier|Component cybersecurity and vulnerability support
|Service technician|Approved updates, diagnostics, verification and reporting
|Incident response team|Investigation and coordination
## 6.69.5 Evidence and traceability
Compliance rests on documented evidence, not statements that testing was done.
|Evidence|Purpose
|Cybersecurity policy; CSMS process documentation|Organisational commitment; defined management processes
|TARA records; security requirements|Threat and risk analysis; required protections
|Architecture documents|Security boundaries and controls
|Test reports; penetration test reports|Verification; security assessment results
|Vulnerability records; software records|Tracking weaknesses; component and version identification
|Incident, remediation and validation reports|Response, corrective actions, confirmation
Each requirement should be **traceable** from threat scenario through risk assessment, cybersecurity goal and security requirement to implementation and verification evidence. If a requirement cannot be traced to an implementation, a test, a result and a record, its verification may be hard to demonstrate.
|Traceability element|Example
|Threat|Unauthorised access to a protected ECU
|Risk|Unauthorised modification of ECU functions
|Security goal|Protect ECU functions against unauthorised access
|Requirement|The ECU must enforce appropriate access authorisation
|Implementation; test; evidence|ECU access-control mechanism; authorised security validation; a test report with expected and observed results
### Simulated case: a gateway vulnerability found after production
A supplier finds a flaw in a gateway software component used in several EV models and reports it to the manufacturer. The manufacturer identifies the affected vehicles and software versions, analyses the attack pathway, exposure, configuration and consequences, develops a corrected release or approved mitigation, validates it in a controlled environment including security and regression testing and makes it available through an approved update process. The workshop identifies affected vehicles, performs the update and verifies the result while the manufacturer keeps monitoring. The technician's duty is not merely to flash an ECU: identify the correct vehicle, install the correct software, follow the OEM procedure, verify the programming result, check relevant vehicle functions and document the repair.
