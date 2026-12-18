# 6.54 Automotive Cybersecurity Fundamentals
Modern EVs and hybrids are distributed computers on CAN, LIN, Automotive Ethernet and wireless links, connected to mobile apps, cloud services and charging infrastructure. **Automotive cybersecurity** protects vehicle ECUs, software, networks, diagnostic access, data and connected services from unauthorised access, manipulation, disruption or misuse.
Electrical diagnosis asks whether a signal is correct. Cybersecurity also asks whether it is **legitimate, authentic and trustworthy**: a CAN message can have perfect voltage levels and timing and still carry manipulated data or come from an unauthorised source.
## 6.54.1 Confidentiality, integrity and availability
|Objective|Meaning|Automotive example
|Confidentiality|Information is not accessible to unauthorised parties|Owner data, location history, driving data, credentials
|Integrity|Data, software and commands are not improperly altered|ECU firmware, calibration, BMS parameters, torque commands
|Availability|Systems and services work when needed|ECU communication, vehicle start-up, charging, diagnostics, safety functions
One incident can touch all three: private data accessed (confidentiality), ECU software altered (integrity), services disrupted (availability).
## 6.54.2 Layered architecture and attack surface
Security is built into several layers; the exact design varies by manufacturer, platform and model year.
|Layer|Examples
|External interfaces|Mobile apps, cellular, Wi-Fi, Bluetooth, charging
|Telematics and connectivity|TCU, remote services, update management
|Secure gateway|Filtering, access control, segmentation
|Vehicle networks|CAN, CAN FD, LIN, Automotive Ethernet
|Controllers|VCU, BMS, inverter, ABS, ADAS, BCM
An **attack surface** is the set of interfaces and functions through which a system could be reached or influenced. More connections mean more interfaces to protect; that does not mean every connected system is vulnerable.
!img:p558_0 Interfaces and entry points commonly considered part of a connected vehicle's attack surface.
|Interface|Security concern
|OBD diagnostic connector|Unauthorised diagnostic access
|USB|Untrusted media or data
|Bluetooth, Wi-Fi|Unauthorised pairing or network access
|Cellular connection (TCU)|Remote connectivity security
|Mobile application|Authentication and account security
|Charging interface|Communication with connected infrastructure
|Software updates, OTA|Integrity and authenticity of software
|Automotive Ethernet|Network access and communication security
|Wireless key systems|Authentication and access security
The diagnostic port is an **access interface** to vehicle electronic systems, not merely a place to plug in a scan tool.
## 6.54.3 Gateway, authentication and authorisation
A secure gateway manages communication between networks (6.16): routing, segmentation, diagnostic access control, authentication, filtering, monitoring and rate limiting. Segmentation stops an issue in infotainment or telematics from reaching powertrain functions. This follows **least privilege**: an ECU should receive only the communication and access it needs. A gateway does not guarantee security; it must be correctly configured, updated and monitored.
|Authentication|Authorisation
|Who are you? Technician login, certificate, tool identity, cryptographic identity|What may you do? Read DTCs, run actuator tests, configure, program, perform security-sensitive functions
A technician can be authenticated yet not authorised for a given operation. Permissions vary between manufacturers.
## 6.54.4 Cryptography in outline
|Technique|Purpose
|Hash|Fixed-length fingerprint of data; a change normally changes the hash. It does not show who created the data or whether it is authorised
|Digital signature|Verifies the signer's identity and that signed data is unmodified
|Encryption|Keeps data unreadable by unauthorised parties (vehicle to cloud, app to vehicle, charging services)
|Keys|Values the algorithms use to establish identity, encrypt or verify
Encryption protects confidentiality; authentication establishes identity or trust. Signature checks, secure boot and key management are expanded in 6.57.
## 6.54.5 Secure boot and secure updates
**Secure boot** verifies software during start-up before it runs: power on, bootloader starts, authenticity or integrity is checked, then valid software proceeds and invalid software is blocked or recovery mode starts, depending on design. The chain of trust may start in immutable hardware or protected ROM and extend through the bootloader to the application.
A secure update process (workshop or over the air, 6.39A) needs a confirmed authorised source, integrity verification, compatibility checking, protected transport, stable power, version control and, where designed, recovery. Not every ECU can be updated over the air: hardware limits, security restrictions, safety requirements, dependencies or recovery procedures may require workshop programming. Programming steps are in 6.31.
## 6.54.6 CAN and diagnostic security
Standard CAN frames do not inherently provide cryptographic sender authentication, so correct waveforms alone do not prove the information is trustworthy. Additional protections depend on the vehicle: secure gateways, segmentation, message authentication, secure diagnostic access, intrusion detection, protected software and secure protocols.
|Physical and network diagnosis|Security diagnosis
|Bus voltage, termination, wiring, signal integrity, ECU power|Authorisation, software authenticity, access restrictions, security events, configuration integrity
A communication failure may be electrical, software related, configuration related or security related. UDS services (6.34) include sessions and security-protected functions; a refused request is not necessarily a malfunction. If a tool reports access denied, verify tool authorisation, account permissions, vehicle identification, diagnostic session, software compatibility and OEM security prerequisites. **Do not attempt to bypass the protection.**
### Simulated case: update refused
|Possibility|Check
|Wrong software package|OEM application and ECU part number
|Incompatibility|Vehicle configuration and ECU version
|Authorisation problem|Valid diagnostic access
|Package integrity failure|OEM verification procedure
|Interrupted programming|Programming history and recovery instructions
|ECU hardware fault|Only after the rest
> A security-related error is **not** evidence of a cyberattack. Technical faults, incompatible software, configuration issues and wrong procedures also trigger them.
## 6.54.7 Batteries, functional safety and workshop practice
The BMS relies on valid software and trustworthy inputs to decide whether the battery can charge, discharge, supply traction power and operate contactors. Protected battery software and safety parameters must not be altered outside authorised procedures.
|Cybersecurity|Functional safety
|Protects against unauthorised or malicious actions|Protects against hazards from malfunctioning systems
|Threats and vulnerabilities|Hazards and risks
|Example: unauthorised ECU programming|Example: torque shutdown after a dangerous internal fault
Both are needed, with different methods (functional safety: 6.42).
**Workshop practice:** use authorised equipment and software; verify vehicle and ECU before programming; protect accounts and credentials; never install unknown software on diagnostic equipment; verify package identity; follow OEM programming and recovery procedures with required power support; do not bypass security restrictions or alter safety-critical software; record software versions and programming work; protect customer and vehicle data; report suspicious or unexplained security events through the proper channel.
# 6.55 Threats, Vulnerabilities, Threat Modelling and Risk Assessment
This chapter explains, from a defensive engineering view, how security threats are described and how risk is judged.
## 6.55.1 Terms
|Term|Meaning
|Asset|Something of value to protect: hardware, software, data, a function or a service
|Threat|A potential event or actor that could cause harm
|Vulnerability|A weakness that could let a threat affect a system
|Exploit|A method or action that takes advantage of a vulnerability
|Risk|The potential consequences and likelihood of a harmful event
|Residual risk|Risk remaining after security controls are applied

|Element|Example: connected telematics ECU
|Asset|Vehicle control system
|Threat|Unauthorised access
|Vulnerability|Insufficient access restriction
|Consequence|Loss of control, data exposure or service disruption, depending on the function
A vulnerability does not mean an attack has happened. It may exist for years unexploited; risk becomes significant when it is exposed, reachable, exploitable and able to cause meaningful impact.
## 6.55.2 Assets and threat actors
|Asset|Why it matters
|BMS|Battery monitoring and protection
|VCU|Powertrain coordination
|Inverter controller|Motor torque and electrical power control
|ABS/ESC|Braking and stability
|ADAS ECU|Driver assistance functions
|ECU firmware|Controller functionality and integrity
|Vehicle network|Exchange of control information
|Charging system|Controlled charging
|Vehicle identity and keys|Access and authorisation
|Customer data|Privacy and confidentiality
Engineers identify what needs protection before assessing threats. A **threat actor** may act deliberately or by accident:
|Threat actor|Motivation or circumstance
|Cybercriminal|Financial gain
|Malicious insider|Abuse of legitimate access
|Unauthorised third party|Access without permission
|Researcher|Investigating weaknesses
|Organised threat group|Targeted disruption or exploitation
|Accidental user|Unintentionally introduces risk
|Compromised supplier|Weakness from third-party systems
Not every incident comes from a sophisticated attacker: a wrong software package, compromised technician account, unsafe USB device or misconfigured system can introduce risk.
## 6.55.3 Threat categories
|Category|Meaning and automotive examples|Technician's question
|Spoofing|A source appears legitimate when it is not: forged identity, misleading positioning data|Does the information really come from the expected source?
|Tampering|Unauthorised modification: altered calibration, configuration or diagnostic records|Can software and configuration be verified as original and approved?
|Repudiation|An action cannot be reliably attributed: missing programming records or authorisation logs|Can the workshop show who programmed what, when, and which software?
|Information disclosure|Protected data exposed: customer data, vehicle location, credentials, usage data|Is customer data handled and stored properly?
|Denial of service|A system or service is made unavailable: network disruption, loss of connected services|Is it an electrical fault, software failure, network overload or a security event?
|Elevation of privilege|Access beyond the permitted level|Are ECU permissions and diagnostic access levels restricted?

|Threat|Meaning|Possible impact
|Malware|Malicious software|ECU or connected-system disruption
|Replay attack|Reuse of earlier captured communication|Attempts to imitate valid communication
|Credential theft|Theft of authentication information|Unauthorised access to protected functions
|Software tampering|Modification of firmware|Incorrect or malicious ECU operation
These are understood in order to defend; never attempt unauthorised access or bypass vehicle security.
## 6.55.4 Vulnerability types
|Category|Vehicle example
|Software|ECU software defect
|Authentication|Weak access protection
|Configuration|Excessive diagnostic permissions
|Communication|Messages not adequately authenticated
|Hardware|Inadequately protected debug interface
|Update process|Inadequate update verification
|Human factor|Technician using an untrusted file
|Supply chain|Weakness in a third-party component or software
## 6.55.5 Threat modelling and trust boundaries
**Threat modelling** is a systematic process, repeated when software, architecture or interfaces change: identify assets, system architecture, trust boundaries, threats and vulnerabilities; assess risk; apply security controls; validate and reassess.
A **trust boundary** is where information or control passes between systems of different trust: phone to vehicle, cellular network to TCU, telematics to secure gateway, infotainment to vehicle network, diagnostic tool to ECU, charging station to vehicle, OEM server to vehicle update system. At each, engineers ask who is communicating, whether the source is authenticated and authorised, whether data can be modified or protected, and whether malformed or excessive traffic is handled safely. Data should not be trusted merely because it reached the vehicle.
## 6.55.6 Risk assessment
Factors include impact, likelihood, exposure, exploitability, existing controls and safety consequences.
|Likelihood \ Impact|Low|Medium|High
|Low|Low|Low|Medium
|Medium|Low|Medium|High
|High|Medium|High|Critical
This matrix and the formula below are an illustrative model, not an OEM scoring standard.
$$\mathrm{Risk\ score}=\mathrm{Likelihood}\times\mathrm{Impact}
Where likelihood and impact are each rated here on a 1 to 5 scale.
### Worked calculation
Given: likelihood 4, impact 5.
$$\mathrm{Risk\ score}=4\times 5=20\ \mathrm{(out\ of\ 25)}
Interpretation: high priority in this illustrative model. Real automotive assessments use structured methods and fuller criteria, especially where safety is affected. Controls (authentication, segmentation, monitoring) reduce the risk but leave a residual risk that is evaluated and accepted or treated.
## 6.55.7 Attack paths and defence in depth
An **attack path** is the sequence of conditions or connections by which a threat could reach an asset: external interface, connectivity ECU, gateway, internal network, protected asset. Studied defensively, it shows where protection belongs. **Defence in depth** uses several layers so that one failure does not expose everything: secure authentication, restricted permissions, network segmentation, gateway filtering, software integrity verification, security monitoring and safe failure behaviour.
## 6.55.8 Workshop evidence
|Observation|Investigate
|ECU access denied|Authorisation and diagnostic session
|Software version mismatch|Module identity and OEM software
|Unexpected configuration|Coding and configuration records
|ECU offline|Power, ground, network and module state
|Security event recorded|OEM security diagnostic procedure
|Update rejected|Package, compatibility, integrity and permissions
> Do not classify an electrical fault or diagnostic access failure as a cyberattack without evidence. Establish what the vehicle reports, confirm it and follow the OEM process.
## 6.55.9 Standards and regulation
**ISO/SAE 21434**, "Road vehicles: Cybersecurity engineering", covers cybersecurity across the vehicle lifecycle: risk assessment, threat analysis, goals and requirements, development, verification and validation, and management. **UN Regulation No. 155 (UN R155)** concerns vehicle cybersecurity and cybersecurity management systems (CSMS) for applicable vehicle types and approvals, requiring manufacturers to address cybersecurity risks across relevant lifecycle activities. Both treat cybersecurity as continuing management, not a one-time software task. **UN R156** covers software update management (6.58.5). In ISO/SAE 21434 terms, a charging-control ECU gives an illustrative assessment: asset, charging control ECU; threat, unauthorised manipulation of charging communication; vulnerability, inadequate authentication or message validation; impact, charging interruption or an unsafe operating condition; mitigation, authentication, message validation, secure software and monitoring. This is not an actual OEM assessment. Clause-level detail is not reproduced here; consult the standards and regulations themselves.
# 6.57 Secure Boot, Hardware Security Modules, Cryptographic Keys and ECU Trust
An ECU must not simply run whatever software is in its memory. **ECU trust architecture** is the set of hardware and software mechanisms that establish and maintain confidence in a controller. Trust should be established by verifiable mechanisms, not assumed because a controller is fitted to the vehicle. The ECU needs to determine, as appropriate, whether software is authorised and unmodified, whether a diagnostic request is authorised, whether keys are protected and whether it is operating within its security design.
## 6.57.1 Hardware security module
A **Hardware Security Module (HSM)** is a hardware security subsystem that performs and protects sensitive cryptographic operations. Depending on the design it may provide cryptographic calculations, protected key storage, signature verification, authentication, secure boot support, message authentication and hardware isolation of security functions. It is not necessarily a separate chip; it is often inside the same microcontroller silicon, and secure elements, security engines and similar blocks differ by manufacturer.
|Function|Main processor|HSM
|Motor control, sensor processing, vehicle logic|Yes, if assigned|Not its purpose
|Cryptographic calculations|Software or hardware assisted|Security-focused hardware
|Key protection|Depends on architecture|Protected key handling
|Signature verification|May perform or request it|Often performs or accelerates it
|Isolation|Depends on implementation|Designed to isolate sensitive operations
Keys in ordinary memory could be exposed by a software vulnerability. With an HSM the application requests an operation, the HSM uses the protected key inside secure hardware, and only the result is returned. This reduces exposure of key material, and the hardware can work independently of some application tasks.
## 6.57.2 Root of trust and chain of trust
The **root of trust** is the foundation from which verification starts: immutable ROM, hardware-protected boot code, secure boot logic, protected keys or hardware security features. If the starting mechanism cannot be trusted, later checks are unreliable. In a **chain of trust** each stage verifies the next before it runs: hardware root of trust, boot ROM or initial stage, bootloader, application. Some designs add stages, a secure operating system or protected partitions.
## 6.57.3 Secure boot in detail
+ **Power-up:** the microcontroller enters its reset and start-up sequence.
+ **Initial trusted code** runs before the main application.
+ **Verification** of the next software stage by a digital signature, a hash with a trusted key, or another OEM mechanism.
+ **Decision:** on success boot continues; on failure the ECU may block the software, enter recovery, run an approved recovery image, report a security fault or stay in a restricted state.
+ **Application start-up** once the required checks pass.
Secure boot verifies software according to the ECU's trust policy. It does not prove the software is free from bugs or that every function is safe.
!img:p606_0 Signing and boot-time verification of a bootloader: the hash is encrypted with the private key when signing; at boot the signature is decrypted with the public key and compared with a newly calculated hash.
## 6.57.4 Cryptographic keys
A key is a value used by an algorithm for a security operation.
|Type|Use|Challenge
|Symmetric|The same secret key for the operation and its verification or reversal, depending on the algorithm. Often efficient and useful for protecting communication|Securely managing and distributing the secret
|Asymmetric|A mathematically related key pair. The **public key** can be distributed for supported verification or encryption. The **private key** must be protected and used only by its owner|Protecting the private key
Asymmetric cryptography supports software authenticity checks, digital signatures, ECU authentication, secure communication and trust establishment. An ECU may verify a package with an OEM public key while the OEM protects the signing private key, which must not reach ordinary diagnostic software.
## 6.57.5 Digital signatures
+ The OEM prepares approved firmware and signs it, with the signing key securely controlled.
+ The software reaches the vehicle by workshop programming or a supported remote update.
+ The ECU verifies the signature with the appropriate trusted key.
+ A valid signature means the software is accepted according to the verification policy; an invalid one means rejection or recovery.
|Mechanism|Main purpose
|Checksum, CRC|Detect data errors and accidental corruption
|Cryptographic hash|Digital fingerprint of data
|Digital signature|Authenticity and integrity using keys
A checksum can detect a corrupted file but cannot show the file came from an authorised manufacturer.
In a signature scheme the private key creates the signature and the public key verifies it. A signature verifies authenticity and integrity; encryption protects confidentiality; a hash is a digest used to detect changes.
!img:p605_0 Signature check at boot: the firmware hash is calculated, the stored signature is decrypted with the public key and the two values are compared. A match allows boot; a mismatch aborts it.
## 6.57.6 Key lifecycle and storage
|Stage|Meaning
|Generation|Creating the key
|Provisioning|Secure assignment or delivery to the intended ECU
|Storage|Protected retention
|Use|Authorised cryptographic operations
|Rotation|Replacing a key with another
|Revocation|Removing trust from a compromised or no-longer-valid key
|Retirement|Ending authorised use
Storage protection may include hardware-protected storage, restricted access, protection against extraction and secure deletion where supported. An ECU may receive credentials in manufacturing or authorised provisioning; if a key is compromised the manufacturer may revoke trust, replace keys or update affected systems. Key management is a lifecycle process, not a password stored in an ECU.
## 6.57.7 Secure communication, updates and debug access
Security hardware can support message authentication, authentication tags, verification of received data, key management and secure protocols. A receiver may check message format and context, sender authorisation and authenticity, and data plausibility. Cryptographic authentication does not replace physical signal checks, plausibility or functional safety logic.
A secure programming architecture may validate ECU identity, compatibility, authenticity, integrity, authorisation, credentials, installation status and recovery state, so a file can be refused although its format looks correct. Flashing may involve bootloader security, software signing, authentication, keys, flash permissions, programming-session restrictions and rollback protection. ITU-T Recommendation X.1373 describes secure over-the-air update procedures for vehicle communication devices.
Microcontrollers may offer debug and factory interfaces (JTAG, SWD, on-chip debugging) that are valuable in development but could expose sensitive functions. Production ECUs may use access restrictions, authentication, interface locking and lifecycle-based permissions.
|Lifecycle stage|Typical purpose
|Development|Software engineering and debugging
|Manufacturing|Assembly, provisioning and testing
|Production|Restricted operational configuration
|Service|Authorised maintenance and repair
|Decommissioning|Controlled retirement
> Never try to defeat production security restrictions or unlock protected debug interfaces without explicit OEM authorisation and an approved procedure.
|Controller|Why its trust matters
|BMS|Integrity of battery control software and data
|VCU|Torque coordination and vehicle control logic
|Inverter controller|Motor control software and configuration
|OBC, DC-DC|Charging and low-voltage conversion control
|ABS/ESC|Safety-related braking and stability control
|Gateway|Communication between network domains
|TCU|External connectivity and remote access
Implementations differ with hardware, OEM architecture and software design.
## 6.57.8 When trust fails: ECU will not boot after an update
|Cause|Explanation
|Interrupted programming|Installation incomplete
|Incorrect software|Wrong or incompatible package
|Signature verification failure|Software failed the required verification
|Flash memory issue|Storage or memory operation failure
|Power interruption|Unstable supply during programming
|Bootloader problem|Start-up or recovery software issue
|ECU hardware fault|Processor, memory or supply problem
+ Verify vehicle and ECU identity.
+ Record DTCs and any security events.
+ Check the 12 V supply and relevant grounds.
+ Confirm programming history and the OEM package and compatibility.
+ Follow the authorised recovery procedure, then recheck communication, software identity and the affected function.
A verification error is not proof of malicious software; an interrupted update, incompatible package or corruption can cause it.
# 6.58 Secure Software Updates, OTA Security and Recovery Architecture
Updating an ECU is not just writing data to flash. The ECU must be sure the software is authorised, authentic, compatible, correctly installed and recoverable if the update fails. Unauthorised, corrupted or incompatible software can stop an ECU booting, lose communication, make it operate incorrectly or reject signals, enter a degraded mode, set DTCs, disable a function or require recovery programming. Programming steps are in 6.31, bootloaders in 6.38, versions in 6.39 and over-the-air delivery in 6.39A; this chapter adds the security view.
|Update component|Function
|Update source|Supplies the approved package
|Diagnostic tool or update manager|Starts and manages programming
|Communication interface|Transfers the software
|Bootloader|Controls start-up and programming
|Flash memory|Stores firmware
|Security mechanism|Verifies authenticity and integrity
|Recovery mechanism|Restores operation after some failures
Details vary with OEM, ECU, architecture and method.
## 6.58.1 Firmware, calibration, configuration
|Element|Meaning|Example
|Firmware|Executable embedded software|Control algorithms, diagnostics, communication, fault management
|Calibration|Tunable parameters, changing behaviour without replacing the program|Torque maps, thresholds, sensor scaling, charging limits
|Configuration|Vehicle-specific set-up|Variant, installed equipment, network and regional settings
A vehicle can have the correct ECU hardware but the wrong firmware, calibration or configuration; these are separate diagnostic possibilities.
## 6.58.2 Integrity and authenticity
A **hash** gives a fingerprint of the package; if the software changes the hash normally changes, so comparing it with a trusted reference helps detect alteration. A hash alone does not prove the software came from an authorised manufacturer; for that a **digital signature** is used (6.57.5). A valid signature is not the only requirement: the system also checks compatibility, dependencies and installation conditions.
During programming the ECU may stay in the bootloader or a dedicated update state instead of running its application. Flash holds the bootloader, application, calibration, configuration and some diagnostic data (memory types: 6.9.1).
## 6.58.3 A/B (dual-bank) updates
+ The ECU runs from bank A, the active software.
+ New software is written to bank B.
+ Bank B is verified.
+ The ECU switches to bank B by its update logic.
+ It checks that the new software starts and runs correctly.
+ If validation fails, the system may revert to bank A.
This can stop an interrupted update leaving no usable application, because the old software stays available. Not every ECU uses A/B; others rely on different recovery designs (6.38.1).
## 6.58.4 Dependencies and failures
Several ECUs may depend on compatible versions (VCU, BMS, inverter, ABS/ESC, gateway; see 6.39.2). An update may need a specific ECU version, calibration, matching configuration, a minimum version in another ECU or a specific sequence. Wrong versions cause communication DTCs, misread data, feature incompatibility, failed initialisation, ECU rejection or vehicle restrictions.
|Failure|Possible cause
|Programming interrupted|Power interruption or communication loss
|Package rejected|Mismatch or verification failure
|ECU no longer communicates|Still in update mode or bootloader
|Flash verification error|Programming or memory issue
|Initialisation failure|Software or configuration mismatch
|Repeated resets|Application, supply or internal fault
Recovery options depend on the architecture: bootloader recovery mode, reprogramming with an authorised service tool, software rollback, an alternate flash bank or recovery partition, or an OEM-supported replacement procedure. A failed update is not proof of permanent ECU damage.
## 6.58.5 Workflow and standards
**Before:** verify vehicle and target ECU; record software and hardware identifiers; check the OEM bulletin; verify package and compatibility; confirm diagnostic authorisation; prepare power as the OEM requires. **During:** approved equipment, no interruption, communication kept, voltage maintained. **After:** confirm completion and software identity, run initialisation or adaptations, check communication and DTCs, verify related systems, functional checks and document the result.
Secure updates belong to the vehicle cybersecurity lifecycle: **ISO/SAE 21434** covers cybersecurity engineering, **UN R155** cybersecurity management systems and **UN R156** software update management systems, each for applicable regulated vehicle categories.
### Simulated case: failed update
The vehicle shows a system fault, communication is intermittent and the target ECU is not responding normally after an attempted update. Check the 12 V supply, identify the ECU, review programming history, find whether the application or only the bootloader responds, verify package compatibility, follow the OEM recovery instructions, recover or reprogram if authorised, then verify communication, DTCs and operation. The ECU may be in bootloader mode, have a communication problem, run incompatible software, be recoverable by an authorised procedure or have a real hardware or memory fault.
# 6.59 Automotive Cryptography, PKI, Certificates and ECU Authentication
A vehicle talks to ECUs, diagnostic tools, OEM servers, mobile apps, charging infrastructure and update servers that are not part of the same electronic unit. The receiver must establish that a communication or software package comes from an authorised source. Cryptography supports identity verification, authentication, confidentiality, integrity, signatures, secure communication and software authorisation.
|Concept|Purpose
|Encryption|Protects data from unauthorised reading
|Hashing|Digital fingerprint to detect changes
|Digital signature|Verifies authenticity and integrity
|Authentication|Verifies identity or trust
These are related but not interchangeable. Keys, signatures and the key lifecycle are introduced in 6.57.
## 6.59.1 Symmetric and asymmetric cryptography
**Symmetric** cryptography uses the same secret key to encrypt and decrypt; a common algorithm is AES (Advanced Encryption Standard). It is fast, efficient and practical for embedded systems and large amounts of data, but both parties must obtain and protect the key securely.
**Asymmetric** cryptography uses a related key pair. The public key can be shared under the system's rules; the private key must be protected. Depending on the algorithm the pair serves encryption, signatures or key establishment. It does not always mean "encrypt with the public key, decrypt with the private key": for signatures the private key signs and the public key verifies, and some key-establishment methods let both parties derive a shared secret instead of encrypting a large file.
## 6.59.2 PKI, certificates and the chain of trust
**Public Key Infrastructure (PKI)** is the technology, policy and process for establishing, managing and verifying digital identities with public-key cryptography. It may include certificate authorities, root and intermediate certificates, certificates, key pairs, validation and revocation. It can help a vehicle verify that a server is trusted, a package is authorised, a communication partner has a valid identity and a service system is recognised.
A **digital certificate** binds an identity to a public key and is signed by a trusted issuer, normally a **Certificate Authority (CA)**.
|Certificate field|Purpose
|Subject|Identity the certificate refers to
|Public key|The public cryptographic key
|Issuer|Who issued it
|Validity period|Start and expiry
|Serial number|Unique identifier
|Signature|The issuer's cryptographic signature
|Extensions|Additional identity and usage information
|Level|Role
|Root CA|Trust anchor of the certificate system
|Intermediate CA|Receives authority from a higher CA and issues under defined policies
|End-entity certificate|Identifies a specific ECU, server, tool or service
A certificate alone does not make an operation trusted: the system must confirm it is valid, suitable for the purpose and linked to a trusted chain. **Chain validation:** receive the certificate, check its signature, identify the issuer, validate the issuer's certificate and continue to a trusted root, check validity dates, restrictions and intended usage, check revocation where supported and required, then decide. An invalid, expired, revoked or incomplete chain may lead to rejection of the connection or operation.
## 6.59.3 Key types and management
|Key type|Role
|Symmetric key|Encryption, decryption or authentication
|Public key|Verification, encryption or key establishment, depending on algorithm
|Private key|Signing, decryption or key establishment, depending on algorithm
|Session key|Temporary key for one communication session
|Root key|High-level key that establishes or protects other keys
Strong algorithms can still fail if keys are exposed, copied without authorisation, poorly generated, improperly stored, used beyond their purpose, or not rotated or revoked when required. Key management is often as important as the algorithm. The key lifecycle also includes destruction of key material when required. Rotation limits the consequence of a compromise and revocation stops continued trust in a compromised or invalid key; both must be designed carefully because vehicles stay in service for many years and may not be continuously connected. An HSM (6.57.1) can use a key internally without letting ordinary software or the technician read it, but it does not make an ECU invulnerable.
## 6.59.4 ECU authentication
**ECU authentication** verifies an ECU's or device's identity before a defined interaction. It may use certificates, keys, challenge-response procedures, message authentication codes or secure protocols.
+ ECU A requests authentication.
+ ECU B issues a challenge.
+ ECU A produces a valid cryptographic response.
+ ECU B verifies it, and accepts the identity if verification succeeds.
Challenge-response shows possession of a secret without transmitting it. In **mutual authentication** both sides verify each other, for example vehicle and OEM service, which helps against unauthorised systems posing as vehicles or servers.
## 6.59.5 Message authentication codes and TLS
A **Message Authentication Code (MAC)** is computed from a message and a shared secret key. The sender transmits message and MAC; the receiver recomputes the MAC with the same key and compares. A modified message should fail verification.
|MAC|Digital signature
|Shared secret key; both parties hold it|Private and public key pair; only the signer holds the private key
|Efficient for authenticating messages between trusted controllers|Verification without sharing the signing key
|No inherent public verifiability|Anyone with the public key can verify
**TLS (Transport Layer Security)** protects communication over networks, providing authentication, confidentiality and integrity. A vehicle or TCU and an OEM server perform a secure handshake (identity validation, key establishment, negotiation) and then use an encrypted channel. TLS is not the same as CAN message authentication; internal networks use other mechanisms (6.60).
## 6.59.6 When authentication fails
|Symptom|Possible cause
|Certificate rejected|Expired, invalid, untrusted or incompatible certificate
|Authentication failure|Identity verification unsuccessful
|ECU programming rejected|Authorisation, package or compatibility issue
|Secure connection fails|Communication, certificate or protocol issue
|Message verification fails|Invalid authentication data or altered message
|Key-related error|Security configuration, key state or hardware issue
These are possible causes, not conclusions; verify with OEM procedures.
### Simulated case: replacement ECU, programming rejected
The tool communicates with the new ECU but programming is refused with a security authorisation error. Verify the ECU part number and identification, the tool's access authorisation, programming prerequisites, the OEM package and whether module commissioning needs further OEM steps; then complete the legitimate authorisation, reprogram and verify. The ECU may work physically but not yet be commissioned, configured, authenticated or authorised for the vehicle. Separate a hardware defect from a security, compatibility or commissioning problem.
# 6.60 Secure In-Vehicle Communication: SecOC, Message Authentication and Replay Protection
Trusting a device's identity (6.59) is different from trusting each **message**. A legitimate ECU on the network does not guarantee that every message it receives is authentic, unmodified or recent. A receiving ECU needs to decide: is it from an authorised sender, has it been modified, is it a replay of an earlier message, is it fresh enough, and should it be accepted or rejected?
## 6.60.1 Why ordinary CAN is not enough
|Mechanism|What it provides
|CAN CRC|Detects certain transmission errors
|Message ID|Identifies message type and arbitration priority
|MAC|Authenticates a message and protects its integrity
|Counter|Shows message progression and helps detect replayed or stale messages
|ECU authentication|Establishes identity or trust in a communicating ECU
A CAN message with a correct CRC can still be unauthorised: a message that is electrically valid is not automatically security valid. CAN CRC and MAC do different jobs: the CRC detects communication errors, the MAC is cryptographic authentication, and a frame can pass its CAN CRC yet fail its MAC.
## 6.60.2 SecOC
**SecOC (Secure Onboard Communication)** is a mechanism within the AUTOSAR ecosystem that helps protect in-vehicle communication, integrated in the ECU communication stack. It supports message authenticity, message integrity and replay protection through freshness. It does not necessarily encrypt the payload.
|Sender|Receiver
|Application produces the data|Receives the protected message and extracts the data
|Freshness information is obtained or maintained|Reconstructs or obtains the freshness information
|MAC is calculated|Calculates and verifies the MAC
|Protected message is transmitted|Checks freshness by the configured rules, then accepts or rejects
A protected message conceptually holds the payload (vehicle data), freshness information (counter, timestamp or other) and the MAC. Field layout, MAC length, freshness design and verification rules depend on the OEM and configuration. Depending on design, freshness and MAC may be in the same frame, in a separate frame or represented otherwise; room is limited (8 bytes in classical CAN, up to 64 in CAN FD, 6.19).
## 6.60.3 MAC and freshness
$$\mathrm{MAC}=f(K,\mathrm{Data},\mathrm{Freshness})
Where K = cryptographic key, Data = the message data selected for authentication, Freshness = the freshness information, f = the cryptographic MAC algorithm. The receiver independently calculates the expected MAC with the appropriate key and compares it with the one received. A match passes the check; a mismatch means the message is rejected or treated as a security fault. A match is meaningful only if the receiver uses the correct key, verification data, freshness state and configuration. Message authentication codes are introduced in 6.59.5.
A message that was valid when generated, for example a torque request of 80 Nm, may be accepted again later and cause the receiver to act on stale information. That is the **replay problem**: a **replay attack** retransmits previously captured communication so that a receiver accepts old data. Freshness (counters, timestamps, nonces, session-dependent values) lets the receiver judge whether a message is current.
|Message|Counter (example)
|1|100
|2|101
|3|102
|4|103
|5|104
A receiver may reject an old message whose counter is no longer acceptable. Real systems cannot just demand "the next number": frames can be lost, delays are permitted and counters have limited bit width, so verification may use counter windows, rollover handling, synchronisation procedures, persistence across resets, tolerance for lost messages and OEM-specific rules.
|MAC|Freshness
|Authenticity and integrity of the authenticated data|Helps detect stale or replayed messages
A MAC alone does not necessarily stop replay, and freshness alone does not prove authenticity; together they complement each other.
## 6.60.4 Truncated MAC
A full MAC can take more bandwidth than the network can spare, so some configurations transmit only part of it (for example part of a 128-bit result). That reduces overhead but also the margin against a guessed match. For an ideal n-bit truncated MAC the chance that a random guess matches is about:
$$P\approx\frac{1}{2^{n}}
Where P = probability that a random guess matches and n = number of transmitted MAC bits.
### Worked calculations (illustrative values)
Given: n = 8 and n = 32.
$$P\approx\frac{1}{2^{8}}=\frac{1}{256}\approx 0.0039
$$P\approx\frac{1}{2^{32}}=\frac{1}{4294967296}\approx 2.3\times 10^{-10}
Interpretation: a shorter MAC gives a smaller margin against guessing, all else equal, so MAC length, message frequency, key protection and threat model must be considered together. These n values are examples, not the lengths any manufacturer uses.
## 6.60.5 Verification flow and failure handling
+ Receive the frame.
+ Validate the frame and expected message format.
+ Obtain freshness information.
+ Verify the MAC.
+ Evaluate freshness.
+ Accept, reject or invoke the defined fault handling.
Order and implementation vary. On failure the ECU may discard the message, keep the last accepted value for a limited time, enter a degraded mode, record a security event, set a fault or apply a safety fallback; the response must suit the function protected.
For EV powertrain messages (torque requests, motor speed, operating modes, regenerative braking, brake coordination, battery limits, drive enable, status), protection may be applied to selected critical messages according to the threat analysis. A motor controller should not accept a torque request just because it appears on CAN. It may evaluate format and timing, signal validity, MAC, freshness, plausibility for the operating state, torque and power limits and safety enable conditions. A validly authenticated message is not necessarily a safe command: authentication shows the communication is trusted, and functional safety (6.42) still decides whether the operation is physically permissible.
|Feature|SecOC|TLS
|Environment|In-vehicle, ECU to ECU|Network communication, vehicle to server
|Protection|Message-level MAC|Connection-level authentication and protected transport
|Freshness or replay|Freshness mechanisms|Protocol and session protections
|Encryption|Not its primary purpose|Provides confidentiality
|Architecture|Embedded automotive networks|IP-based networks
A vehicle may use both, for example SecOC between internal ECUs and TLS between the telematics unit and the OEM backend; they complement each other.
## 6.60.6 Diagnosing secure-communication faults
A security fault can occur without any wiring problem: an ECU rejects a message, a communication-dependent function disappears, signals time out although the CAN physical layer looks normal, or a security DTC or invalid-authentication report appears.
|Layer|Investigate
|Physical|CAN-H and CAN-L, termination, wiring, shorts, noise (6.13)
|Data link|Frame integrity, bus errors, frame reception (6.18)
|Communication|Message timing, expected IDs, network state
|Security|MAC, key configuration, freshness, authentication
|Application|Signal plausibility, operating conditions, control logic
Work through the layers so that a CAN transceiver is not replaced when the cause is an authentication or freshness configuration problem.
### Simulated case: reduced power with protected messages rejected
A BEV enters reduced-power mode, with no obvious CAN damage, several communication faults and one controller reporting invalid protected messages.
+ Establish the pattern: one ECU or several, permanent or intermittent, at start-up, driving, charging or reset.
+ Check the physical network: wiring, terminals, termination, supply, grounds, signal quality and error statistics. Do not assume a cybersecurity fault merely because a message is rejected.
+ Identify the reported failure: MAC, freshness, unexpected counter progression, timeout, invalid format or configuration inconsistency.
+ See whether an authorised ECU replacement, update, reset or commissioning affected synchronisation or configuration.
+ Review DTCs, event records, timestamps, communication status, software versions and security status.
+ Repair or restore by the approved procedure, then verify that communication has recovered, the security faults do not return and the vehicle no longer limits power.
# 6.64 Security Architecture, Segmentation, Isolation and Containment
The challenge is not only to secure each ECU but to stop a compromise of one component spreading to systems that control other functions. **Automotive security architecture** is the arrangement of hardware, software, networks, security mechanisms and trust relationships that defines which ECUs may communicate, which networks are separated, where authentication is required, how messages are validated, where monitoring occurs, how unauthorised access is restricted and how compromised systems are contained. Trust boundaries and the idea of defence in depth were introduced in 6.55; gateway routing in 6.16.
|Domain (simplified)|Typical systems|Security purpose
|Infotainment|Display, multimedia, connected services|Isolate external-facing functions
|Powertrain|VCU, inverter, battery control|Protect propulsion and energy control
|Chassis|ABS, ESC, steering|Protect vehicle dynamics
|Body|Doors, lighting, seats|Protect body control
|ADAS|Cameras, radar, processing units|Protect assistance functions and data
|Diagnostics|Service communication|Control maintenance access
Real topology, domain allocation and controls vary by OEM.
## 6.64.1 Defence in depth and trust boundaries
|Layer|Protects
|1 External protection|Wireless connectivity, charging interface, diagnostic entry points
|2 Authentication|Identity of authorised ECUs, users, tools and software
|3 Access control|Diagnostic services, programming, privileged functions
|4 Network separation|Communication between domains
|5 Message protection|Integrity, authenticity and freshness of selected messages (6.60)
|6 ECU protection|Secure boot, memory protection, protected keys, integrity, privilege control (6.57)
|7 Detection and recovery|Suspicious behaviour, event logs, containment, restoring trusted operation
A secure diagnostic gateway is valuable but is one layer, not a substitute for the rest. At a trust boundary (cloud and vehicle, app and vehicle, infotainment and powertrain, diagnostic tool and ECU, supplier ECU and OEM systems, low-privilege and privileged software, bootloader and application) the receiver should not trust incoming data automatically. Depending on risk it may validate the source, authenticate the sender, check integrity and format, check that the command or service is permitted, verify operating conditions, enforce authorisation and reject invalid requests. The boundary is logical and privilege based, not only electrical: a tool may read parameters without permission to code, adapt or program an ECU.
## 6.64.2 Security gateway
|Traditional gateway|Security-capable gateway
|Routes messages, translates protocols|Also applies security policies
|Connects networks, manages traffic|Enforces communication boundaries, may filter unauthorised traffic
|Access may be broadly configured|Access limited by source, destination, service or policy
Possible functions: network filtering, allowlists, source and destination validation, routing restrictions, diagnostic access limits, rate limiting, firewall policies, event logging, anomaly detection and domain isolation. Not every gateway has all of them.
!img:p568_0 An illustrative security architecture: sub-networks joined through an advanced gateway that includes intrusion detection, certificate authority functions, SecOC key distribution and network segmentation. Real designs differ.
## 6.64.3 Segmentation and ECU isolation
**Segmentation** divides communication into separate logical or physical regions to limit unnecessary traffic and the spread of a compromise. It can use separate physical networks, Ethernet VLANs, gateway routing policies, ECU-level restrictions, firewall rules and application-level authorisation. It is not automatically secure: a gateway permitting excessive traffic, poorly controlled ECU privileges or weak trust relationships reduce its value.
|Isolation|Examples
|Physical|Separate buses, dedicated interfaces, separate controllers for critical functions
|Network|Gateway rules, firewall policies, topology
|Software|Operating-system privileges, memory protection, process isolation, MPU and MMU where applicable, hypervisors, secure partitions
|Privilege|Each component gets only the access it needs (least privilege)
A multimedia application needs audio and display resources; it should not automatically be able to program powertrain ECUs, change battery protection settings, disable braking-related safety functions or alter security configuration. Software privilege separation matters as much as network separation.
## 6.64.4 Communication protection, fail-secure and fail-safe
|Mechanism|Purpose
|Authentication|Who or what is communicating
|Integrity|Detect unauthorised alteration
|Freshness|Detect replayed or stale messages
|Authorisation|What a sender may do
|Encryption|Confidentiality where required
|Rate limiting|Limit excessive communication
|Intrusion detection (IDS)|Detect abnormal or suspicious communication
They are not interchangeable. Encryption does not necessarily authenticate every sender; CAN CRC detects errors, not malicious senders; authentication does not make a command safe for the current operating state; a valid ECU can still produce faulty data. Secure communication needs security validation and functional plausibility checks.
|Fail-secure|Fail-safe
|Focus on security protection|Focus on safety protection
|May deny access|May restrict vehicle functionality
|Example: reject an unauthenticated programming request|Example: controlled torque limitation
They can conflict if applied carelessly: shutting the vehicle down because an authentication service is unavailable may be unsafe while it is moving. The right response may differ between parked, charging, driving and maintenance states. Fail-operational and fail-safe concepts are in 6.28 and 6.42.
## 6.64.5 Containment and workshop interpretation
**Containment** stops a local security incident from affecting other systems: if an infotainment ECU behaves suspiciously it should be hard for that to compromise battery protection, motor torque, braking or steering. Mechanisms: gateway filtering, segmentation, ECU isolation, restricted privileges, authentication, allowlists, monitoring, defined degraded modes and OEM-approved recovery.
If one ECU behaves abnormally, do not assume all are compromised. Ask which ECU is affected, which networks it uses, what communication is permitted, whether others show related anomalies, whether the gateway logs abnormal traffic, whether software or configuration changed, and whether the issue is isolated or systemic. Fault isolation and incident containment use similar system-level reasoning.
### Simulated case: connected ECU with abnormal network behaviour
Complaint: intermittent communication DTCs, infotainment resets, unusual network activity in the logs, powertrain communication interruptions and inconsistent READY.
+ **Condition:** confirm the complaint, check the vehicle is safe to handle and follow HV safety if HV work is needed.
+ **Preserve evidence** before clearing or reprogramming: scan all ECUs, record DTCs and status, freeze frames, software and calibration identifiers, gateway and security logs, time and conditions.
+ **Affected domain:** infotainment, telematics, gateway, powertrain network, low-voltage supply, wiring or physical network, or a software or configuration mismatch.
+ **Boundaries:** which ECU communicates abnormally, which networks, whether messages are blocked, whether traffic is outside expected behaviour, whether faults correlate with resets, whether the gateway records events.
+ **Containment:** verify by approved procedures that abnormal communication is restricted and protected domains remain isolated. Never bypass gateway protections or disable security functions to restore communication.
+ **Repair and verify:** correct supply problems, repair wiring or communication faults, perform approved software recovery, restore verified configuration, complete OEM initialisation, confirm network integrity, READY operation, and that no security or communication faults remain.
> Abnormal network activity is evidence to investigate, not automatic proof of a cyberattack.
# 6.64A Immobilisers, Electronic Keys and Security Diagnosis
An **immobiliser** is an electronic security system that prevents unauthorised starting or propulsion. It verifies that the key or electronic credential presented is authorised before the relevant control systems enable operation. In EVs and hybrids several ECUs and security modules can be involved, and a vehicle may power up yet refuse to enter READY because authorisation failed. A vehicle that will not go READY does not automatically have a high-voltage battery or inverter fault; security authorisation must be considered too.
## 6.64A.1 Architecture and authorisation sequence
|Component|Function
|Transponder or smart key|Holds the electronic credential
|Antenna coil or key reader|Communicates with the key
|Smart key ECU|Manages electronic key recognition
|Immobiliser ECU|Validates authorisation
|BCM|Coordinates body and security functions
|ECM (engine, hybrid)|Authorises the engine
|VCU (EV)|Authorises propulsion
|Gateway|Routes communication between networks
The arrangement depends on the manufacturer; immobiliser functions may sit in the BCM, smart key ECU, instrument cluster or another module. Simplified sequence: the driver presents the key; the vehicle detects it; reader and key exchange identification and authentication information; the immobiliser validates the credential; the security system tells the relevant modules; the vehicle permits start or propulsion if all other conditions are met. On failure the vehicle may refuse to start, refuse READY or propulsion, show a key-not-detected or security warning, store immobiliser DTCs or restrict functions.
## 6.64A.2 Key recognition
A transponder key holds a small chip; the reader's field can energise a passive transponder, which returns its identification and authentication response. Some systems use cryptographic **challenge-response** rather than a fixed ID (6.59.4): the vehicle sends a challenge, the key calculates a response with its protected credential, and the vehicle checks it. The secret is not exposed in normal communication, which helps against simple copying of a key's ID.
|Condition|Meaning
|Key detected|The vehicle can receive a key signal
|Key identified|The system recognises the key identity
|Key authenticated|Security validation succeeds
|Immobiliser authorised|Security permission is granted
|Start or READY authorised|Other required operating conditions are also met
A scan tool showing Key Detected = YES does not prove authentication succeeded. Common faults: weak fob battery, damaged transponder, faulty antenna or reader, smart key ECU power or ground fault, radio interference, wiring or connector damage, communication failure between security modules, and incorrect or incomplete key registration.
## 6.64A.3 Passive entry, push-button start and READY
Passive entry detects an authorised key within detection zones, using low-frequency antennas for proximity and radio-frequency communication for responses. On START the vehicle checks for an authorised key, brake pedal status where required, selector position, adequate 12 V supply and successful immobiliser checks. Some manufacturers offer a backup when the fob battery is weak (a backup reader or slot, or an emergency mechanical key for the door); the location and method come from OEM service information. In an EV, the key is one condition among others: brake status, selector position, no blocking HV interlock fault, successful battery and inverter checks and valid VCU authorisation. A valid key does not guarantee READY.
## 6.64A.4 Authorised key programming
**Key programming** registers a new or replacement key with the security system. It is a security-critical operation and must be done only with legitimate ownership or documented authorisation, using OEM-approved procedure and equipment. It may follow a lost or damaged key, an added key, replacement of an immobiliser or smart key ECU or BCM when the OEM requires security initialisation, or an authorised all-keys-lost repair.
Verify the VIN and exact variant, key part number and frequency, compatibility with the installed system, replacement module and software compatibility, OEM programming requirements, stable 12 V supply (a workshop battery support unit if required; not every charger suits) and the security authorisation and diagnostic access needed. Afterwards confirm key registration and authorised-key status through supported data, test the new key's functions, check how other keys behave as the OEM specifies, check immobiliser DTCs, verify start or READY and complete any security synchronisation. Replacing a key or ECU does not automatically transfer earlier credentials.
## 6.64A.5 Security diagnostic faults
|Fault category|Possible cause
|Key not detected|Key battery, antenna, reader, interference
|Key authentication failure|Wrong key, damaged credential, security mismatch
|Immobiliser communication fault|CAN network, wiring, power or ECU problem
|Start authorisation denied|Failed security validation or another required condition
|Module replacement mismatch|Incomplete initialisation or incorrect configuration
|Low-voltage security fault|Unstable 12 V supply or module reset
These are categories, not proof that a part has failed.
+ Confirm the complaint: key not recognised; recognised but start refused; powers up without READY; immobiliser warning; intermittent.
+ Check the 12 V supply, power and ground circuits.
+ Scan all relevant modules (BCM, immobiliser, smart key, gateway, ECM, VCU) and record DTCs before clearing.
+ Examine live data where supported: key detected, key identified, authentication status, immobiliser status, start authorisation, module communication.
+ Investigate the failed stage: key not detected points to key, reader, antennas and supply; detected but failing authentication points to key compatibility, registration and security-module faults via OEM procedures; authenticated but propulsion denied points to the remaining authorisation conditions, not immobiliser parts.
+ Verify by repeating the authorisation and rescanning.
### Simulated case: powers up, no READY
|Parameter|Simulated result
|12 V supply|12.5 V
|Smart key detected|Yes
|Key identification|Yes
|Key authentication|**Failed**
|Immobiliser authorisation|**Denied**
|VCU communication|Normal
|READY|Not available
The key is detected and identified but authentication fails. That points to the authentication process, key registration or security-module synchronisation, not the traction battery, inverter or VCU. Follow the authorised OEM security diagnostic procedure, find the exact failed stage and verify after repair. Separate detection, identification, authentication, ECU communication and final propulsion authorisation.
