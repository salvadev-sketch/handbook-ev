from lib3 import *

def lesson_3_1():
    F=h1('3.1','Introduction to EV Power Electronics')
    F.append(fig('m3_hv_systems','The main HV energy paths in an EV: the battery feeds the inverter, DC-DC converter and auxiliaries through the distribution system, while the onboard charger brings external AC power in as DC.',maxh=190))
    F.append(p('This lesson establishes how electrical energy is converted, controlled and distributed between the high-voltage battery, traction inverter, electric motor and auxiliary electrical systems. A technician must understand the complete energy path before diagnosing an inverter, DC-DC converter or electric motor fault.'))
    F.append(h2('3.1.1  Purpose of power electronics'))
    F.append(h3('What power electronics are'))
    F.append(p('Power electronics is the engineering discipline concerned with converting, controlling and regulating electrical power using semiconductor switching devices. In an EV, it controls how energy moves between different electrical systems. The main functions are:'))
    F+=bl(['Convert battery DC into controlled AC for the traction motor.',
           'Convert motor-generated AC back into DC during regenerative braking.',
           'Convert high-voltage DC into low-voltage DC for auxiliary systems.',
           'Control electrical power supplied to charging and other vehicle systems.',
           'Regulate voltage, current, frequency and power according to vehicle operating requirements.'])
    F.append(h3('Why an EV needs power electronics'))
    F.append(p('The traction battery stores energy as DC. Many EV traction motors, however, require controlled three-phase AC, so battery and motor cannot simply be connected together. An inverter performs the conversion and controls the electrical output supplied to the motor. Other power-electronic systems perform different conversion tasks:'))
    F+=table([('Component','Main function'),('Traction inverter','Converts battery DC into controlled AC (and AC back to DC in regeneration)'),
        ('DC-DC converter','Converts one DC voltage level into another'),('Onboard charger (OBC)','Converts external AC charging power into DC'),
        ('Power distribution unit (PDU)','Distributes and protects HV electrical power'),('Integrated power-electronics unit','Combines several conversion functions in one assembly')],[(CW-4)*0.38,(CW-4)*0.62])
    F.append(h3('Semiconductor switching'))
    F.append(p('Power-electronic converters use semiconductor devices as electronically controlled switches. The common devices are the IGBT (insulated-gate bipolar transistor), the MOSFET (metal-oxide-semiconductor field-effect transistor) and the SiC MOSFET (silicon carbide MOSFET). They switch current at controlled times to regulate power transfer, and electronic gate-drive circuits control the switching. An inverter, for example, uses several switches to create a controlled three-phase output from the battery DC supply. Lesson 3.3 describes the devices in detail.'))
    F+=box('Important distinction: the semiconductor switches do not simply reduce battery voltage. Their coordinated switching creates the required output voltage and current waveforms.')
    F.append(h2('3.1.2  HV power distribution'))
    F.append(h3('High-voltage energy path'))
    F.append(p('The HV battery supplies the vehicle’s high-voltage distribution network. In simplified form, power passes from the traction battery through the main contactors and protection devices to the HV distribution system, which routes it to the traction inverter (DC to AC), the DC-DC converter (HV DC to LV DC), the OBC (AC charging to DC) and HV auxiliaries such as the cabin heater and compressor. The exact architecture varies by manufacturer and platform.'))
    F.append(h3('Main HV distribution components'))
    F+=nl(['<b>Battery contactors</b> connect or disconnect the traction battery from the HV network under BMS and vehicle-control supervision. They are not ordinary low-voltage relays: they are designed to switch high-voltage DC under specified conditions.',
           '<b>Precharge circuit</b> limits the initial charging current into the inverter’s DC-link capacitors before the main HV connection is fully established. Without suitable precharge, capacitor inrush current can damage contactors or other components.',
           '<b>HV busbars and cables</b> carry power between the battery, distribution unit and power-electronic components. Their current capability depends on conductor design, insulation, temperature, connection quality and OEM specification.',
           '<b>Fuses and pyrotechnic disconnects</b> protect against specified overcurrent or crash-related conditions, depending on the design.',
           '<b>HV distribution unit</b> (PDU or equivalent) routes power to the designated HV loads.'])
    F.append(h3('DC-link voltage and input power'))
    F.append(p('The inverter normally contains a DC-link circuit between the battery input and the semiconductor switching bridge. Its capacitors stabilise the DC supply and support transient power demand. The electrical power drawn from the DC link is:'))
    F+=calc('inverter input power','DC-link voltage 400 V; current 150 A.','Electrical input power P.',
            [r'P=V\times I'],[r'P=400\times150',r'P=60\,000\ \mathrm{W}'],r'\boxed{P=60\ \mathrm{kW}}',
            'This is the electrical input power under the simplified conditions. It is not the mechanical power at the motor shaft, because conversion losses occur.',where=['<i>P</i> = electrical power in watts (W).', '<i>V</i> = DC-link voltage in volts (V).', '<i>I</i> = current in amperes (A).'])
    F+=box('Workshop note: DC-link capacitors can retain dangerous voltage after HV isolation. Always follow the manufacturer’s discharge and absence-of-voltage verification procedure.','safety')
    F.append(h2('3.1.3  The power-conversion systems'))
    F.append(h3('Traction inverter'))
    F.append(p('The traction inverter controls the electrical power supplied to the traction motor. Its functions include DC-to-three-phase-AC conversion, motor torque control through current regulation, motor speed control through electrical frequency, regenerative energy conversion, and protection against abnormal electrical conditions. Lesson 3.2 covers it in detail.'))
    F.append(h3('DC-DC converter'))
    F.append(p('The DC-DC converter changes one DC voltage level into another. A common EV application converts the traction battery’s high-voltage DC into a lower voltage, commonly around the 12 V or 48 V system level depending on vehicle architecture. It supplies the low-voltage loads and maintains the auxiliary battery charge.'))
    F.append(h3('Onboard charger'))
    F.append(p('The OBC converts external AC charging power into DC suitable for charging the traction battery (AC supply → OBC → DC battery). Depending on its design it typically includes power-factor correction and isolated or non-isolated DC conversion stages.'))
    F.append(h3('Power distribution unit'))
    F.append(p('The PDU distributes HV power to the designated systems. It may incorporate HV fuses, contactors, current or voltage sensing, busbars, and protection and monitoring functions. Some vehicles integrate distribution, charging and conversion functions into a single assembly.'))
    F.append(h3('How the systems work together'))
    F.append(p('Consider an EV accelerating from rest:'))
    F+=nl(['The driver requests torque through the accelerator pedal.','The vehicle control system calculates the required motor torque.','The inverter receives the torque and operating commands.',
           'The battery supplies DC power through the HV distribution system.','The inverter’s semiconductor switches regulate the three-phase motor currents.','The motor produces mechanical torque and the vehicle accelerates.'])
    F.append(p('During this process the DC-DC converter supplies the low-voltage network.'))
    F.append(h3('Control and feedback'))
    F.append(p('Power electronics do not operate independently. Their controllers receive information from sensors and other ECUs: DC-link voltage, phase current, semiconductor temperature, coolant temperature, motor speed, rotor position, motor temperature and insulation-monitoring status. The controller uses these signals to regulate power and protect components. If inverter temperature becomes excessive, for example, the control system may reduce the permitted motor power or disable operation.'))
    F.append(h3('Technician diagnostic perspective'))
    F.append(p('When diagnosing a power-electronics fault, do not immediately condemn the inverter. Investigate the complete operating system:'))
    F+=table([('Area','Diagnostic consideration'),('HV supply','Battery voltage, contactor status and supply integrity'),('Precharge','DC-link voltage rise and precharge completion'),
        ('Low-voltage supply','ECU supply and ground integrity'),('Communication','CAN communication and command availability'),('Cooling','Pump operation, coolant flow and temperature'),
        ('Motor circuit','Phase connections and motor condition'),('Sensors','Current, voltage, position and temperature feedback'),('Software','DTCs, calibration and manufacturer procedures')],[(CW-4)*0.3,(CW-4)*0.7])
    F.append(p('A fault reported by the inverter may be caused by an external supply, cooling, motor or communication problem.'))
    F.append(h2('3.1.4  Efficiency and losses'))
    F.append(p('Efficiency describes how much input power is converted into useful output power. The difference between input and output power represents losses.'))
    F+=calc('inverter efficiency','DC input power 60 kW; AC output power 57 kW (simulated).','Efficiency η and power loss P_loss.',
            [r'\eta=\frac{P_{out}}{P_{in}}\times100\%',r'P_{loss}=P_{in}-P_{out}'],
            [r'\eta=\frac{57}{60}\times100',r'\eta=95\%',r'P_{loss}=60-57'],r'\boxed{P_{loss}=3\ \mathrm{kW}}',
            'The inverter loses 3 kW as heat and other losses under these simulated conditions. This is not an OEM efficiency specification.',where=['<i>η</i> = efficiency (%).', '<i>P</i><sub>out</sub> = useful output power.', '<i>P</i><sub>in</sub> = input power.', '<i>P</i><sub>loss</sub> = power lost, mainly as heat.'])
    F.append(h3('Main sources of loss'))
    F+=nl(['<b>Conduction losses.</b> A conducting device has a voltage drop or ON-state resistance, and the resulting dissipation produces heat. For a simplified resistive path, P = I²R.',
           '<b>Switching losses.</b> Devices do not change state instantly; voltage and current overlap during transitions and dissipate energy. They depend on switching frequency, DC-link voltage, current, device characteristics, gate-drive performance and junction temperature.',
           '<b>Magnetic losses.</b> Inductors and transformers experience core hysteresis loss, eddy-current loss and winding copper loss.',
           '<b>Capacitor losses.</b> Equivalent series resistance (ESR) heats a capacitor when ripple current flows: P_ESR = I_ripple² × ESR.',
           '<b>Cooling-system losses.</b> Pumps, fans and other cooling components consume electrical power.'])
    F+=calc('conduction loss','Equivalent resistance 0.01 Ω; current 100 A.','Conduction loss P.',[r'P=I^2R'],[r'P=100^2\times0.01',r'P=10\,000\times0.01'],r'\boxed{P=100\ \mathrm{W}}',
            'Even a small resistance dissipates substantial heat at traction currents, which is why connection quality and cooling matter.',where=['<i>P</i> = power loss in watts (W).', '<i>I</i> = current in amperes (A).', '<i>R</i> = equivalent resistance in ohms (Ω).'])
    F.append(h3('Why cooling is essential'))
    F.append(p('Power-electronic devices have maximum allowable operating temperatures. Excessive heat can cause increased semiconductor leakage, reduced component life, thermal stress, bond-wire or solder degradation, reduced switching performance, protective power derating and component failure. Many traction inverters use liquid cooling through a cold plate or integrated cooling channel (see Lesson 3.2).'))
    F.append(h3('Diagnosing an overtemperature report'))
    F.append(p('When an inverter reports an overtemperature fault, investigate the actual inverter temperature, coolant temperature, pump command and feedback, coolant level and leakage, flow restriction, radiator or heat-exchanger condition, temperature-sensor plausibility, electrical loading, and the relevant DTCs and freeze-frame data. Do not replace the inverter solely because an overtemperature DTC is present: a cooling-system fault or an incorrect temperature signal may be responsible.'))
    F.append(h2('3.1.5  Workshop case: EV will not enter READY'))
    F.append(p('The readings below are simulated for training. They are not actual vehicle diagnostic evidence.'))
    F+=case('no READY mode','The vehicle powers up but READY mode is unavailable.',
        [('Parameter','Simulated reading'),('Inverter DC-link voltage','0 V'),('Battery voltage','360 V'),('BMS communication','Available'),('HV contactor status','Open'),('Inverter communication','Available'),('Precharge status','Not completed')],
        ['The inverter has no measured DC-link voltage even though the BMS reports battery voltage.','This does not automatically mean the inverter is defective.',
         'Possible causes: main contactors not closing, precharge circuit failure, HV distribution interruption, HV interlock fault, a protective shutdown command, or incorrect voltage measurement or reporting.'],
        ['Confirm the exact DTCs and freeze-frame information.','Review BMS contactor and precharge data.','Check HVIL and relevant protective conditions through the scan tool.','Review the OEM HV power-distribution diagram.',
         'Follow the OEM-approved isolation and testing procedure before physical electrical testing.','Confirm the root cause before replacing any component.'],
        'Never bypass the contactors, precharge circuit or HVIL to force the vehicle into READY mode.')
    F.append(h3('Key formulas of this lesson'))
    F+=mtable(('Quantity','Formula'),[('Electrical power',r'P=V\times I'),('Resistive power loss',r'P=I^2R'),('Conversion efficiency',r'\eta=\frac{P_{out}}{P_{in}}\times100\%'),('Power loss',r'P_{loss}=P_{in}-P_{out}'),('Capacitor ESR loss',r'P_{ESR}=I_{ripple}^2\times ESR')])
    F.append(h3('Key points'))
    F+=bl(['The traction battery supplies DC; the inverter converts it into controlled three-phase AC, and regeneration converts motor-generated energy back into DC.',
           'The DC-DC converter supplies the low-voltage network; the onboard charger converts external AC into DC.',
           'The DC-link capacitor stabilises the inverter supply and can remain charged after battery isolation.',
           'Semiconductor switching produces heat and needs effective thermal management.',
           'A power-electronics DTC does not automatically prove the inverter has failed.'])
    return F

def lesson_3_2():
    F=h1('3.2','Traction Inverter Architecture and Operation')
    F.append(fig('m3_power_path','The electric drive power path. Energy flows to the wheels during acceleration (solid) and back to the battery during regenerative braking (dashed); the inverter handles both directions.',maxh=120))
    F.append(h2('3.2.1  What an EV inverter is'))
    F.append(p('An inverter is a power-electronic device that converts direct current (DC) from the high-voltage battery into controlled alternating current (AC) for the traction motor. Many traction motors, particularly permanent-magnet synchronous motors (PMSM) and induction motors, require controlled multiphase AC. The inverter performs the conversion while controlling the electrical frequency, voltage and current supplied to the motor, so it directly affects motor torque, motor speed, acceleration, regenerative braking, electrical efficiency and thermal performance. It is one of the most important power-electronic assemblies in an electric drivetrain.'))
    F.append(p('In the power path shown in Figure 2, the HV battery supplies DC through the HV contactors and DC-link circuit to the traction inverter. The inverter feeds the three-phase traction motor, which drives the wheels through the reduction gearbox and differential. The exact arrangement depends on the manufacturer; some vehicles integrate the inverter, motor and reduction gearbox into one drive unit.'))
    F.append(h2('3.2.2  Inverter construction'))
    F.append(p('A typical traction inverter contains the assemblies below. The arrangement varies with manufacturer, power rating, semiconductor technology and whether the inverter is integrated with other drivetrain components. The housing, seals and electrical insulation complete the assembly.'))
    F.append(fig('m3_inverter_blocks','The main assemblies of a traction inverter. The controller commands the gate drivers; sensors return current, voltage and temperature feedback; the cooling plate removes heat from the power module.',maxh=150))
    F+=table([('Component','Function'),('DC input terminals','Receive HV battery DC power'),('DC-link capacitors','Stabilise DC-link voltage and support transient current'),('Power semiconductor module','Performs high-speed switching'),
        ('Gate-driver circuit','Controls semiconductor switching'),('Control board','Executes motor-control algorithms'),('Current sensors','Measure phase or DC current'),('Voltage sensors','Monitor DC-link and phase-related voltages'),
        ('Cooling plate','Removes heat from the power electronics'),('AC output terminals','Connect the inverter to the motor phases')],[(CW-4)*0.38,(CW-4)*0.62])
    F.append(h3('DC input terminals'))
    F.append(p('The inverter receives HV DC through two connections, HV positive (DC+) and HV negative (DC−), which carry substantial current during acceleration and regenerative braking. The terminals must provide low resistance, secure mechanical connection, adequate insulation, appropriate creepage and clearance distances, and thermal stability under operating current. A loose or degraded connection produces localised heating, with power dissipation P = I²R.'))
    F+=calc('connection heating','Connection resistance 0.002 Ω; current 200 A.','Power dissipated in the connection.',[r'P=I^2R'],[r'P=200^2\times0.002',r'P=40\,000\times0.002'],r'\boxed{P=80\ \mathrm{W}}',
            'An 80 W localised heat source can create serious thermal stress inside an inverter connection.',where=['<i>P</i> = power dissipated in the connection in watts (W).', '<i>I</i> = current in amperes (A).', '<i>R</i> = connection resistance in ohms (Ω).'])
    F.append(h3('DC-link capacitor assembly'))
    F.append(p('The DC-link capacitor bank is connected across the inverter’s positive and negative DC rails. Its purposes are to reduce DC-bus voltage ripple, to supply short-duration transient current, to provide a low-impedance path for high-frequency switching current, to support the switching stage, and to reduce electrical stress on the battery-side supply. A capacitor stores energy:'))
    F+=calc('DC-link stored energy','Capacitance 2,000 µF; operating voltage 400 V.','Stored energy E.',[r'E=\frac{1}{2}CV^2'],[r'2000\ \mu\mathrm{F}=0.002\ \mathrm{F}',r'E=\frac{1}{2}\times0.002\times400^2',r'E=0.001\times160\,000'],r'\boxed{E=160\ \mathrm{J}}',
            'The capacitor retains 160 J, which is why an inverter can remain electrically dangerous after the battery contactors have opened.',where=['<i>E</i> = stored energy in joules (J).', '<i>C</i> = capacitance in farads (F).', '<i>V</i> = capacitor voltage in volts (V).'])
    F+=box('Workshop safety: never assume that opening the HV contactors, or switching the vehicle off, makes an inverter safe to touch. Follow the OEM discharge waiting period and verify absence of voltage with the specified procedure and approved equipment.','safety')
    F.append(h3('Power module, gate drivers and control electronics'))
    F.append(p('The <b>semiconductor power module</b> contains the main switching devices: in a conventional three-phase inverter, six controlled switching positions arranged as three half-bridges, using IGBT chips, silicon MOSFETs or SiC MOSFETs. The chips sit on conductive substrates and thermal structures that carry heat towards the cooling system.'))
    F.append(p('The <b>gate driver</b> supplies the electrical signals that switch the power semiconductors: it applies the gate voltage, controls switching transitions, provides electrical isolation where required, monitors certain switching faults and implements protection. It is critical because the vehicle control processor cannot normally drive the power gates directly (see Lesson 3.3).'))
    F.append(p('The <b>control board</b> receives the torque request, motor speed, rotor position, phase current, DC-link voltage, semiconductor temperature and fault status, calculates the required switching commands and sends them to the gate drivers.'))
    F.append(h3('Current and voltage sensors'))
    F+=table([('Measurement','Diagnostic purpose'),('DC-link voltage','Confirms DC supply conditions'),('DC input current','Monitors power transfer'),('Phase current','Supports motor torque control'),('Temperature','Protects semiconductor components'),('Motor position and speed','Supports the motor-control strategy')],[(CW-4)*0.38,(CW-4)*0.62])
    F.append(p('Sensor technology varies and can include Hall-effect sensors, shunts, current transformers in suitable applications, and voltage-divider circuits.'))
    F.append(h2('3.2.3  Main inverter functions'))
    F.append(h3('DC-to-AC conversion and DC input / AC output'))
    F.append(p('The battery provides DC of fixed polarity. For a voltage-source traction inverter the DC supply is the difference between the two rails:'))
    F.append(eq(r'V_{DC}=V_{DC+}-V_{DC-}'))
    F.append(p('The inverter switches semiconductor devices in a controlled sequence to produce three-phase AC on three outputs, phases U, V and W, which feed the corresponding motor windings. The output at the switching terminals is not a perfect sine wave: the inverter generates high-frequency switched voltage pulses, and the motor’s inductance and the control strategy shape the resulting phase currents. The inverter controls four things: the output frequency (rotating-field speed), the fundamental output voltage (set by DC-link voltage and modulation strategy), the phase current (central to torque production), and the phase relationship between current and rotor magnetic position (which determines torque and efficiency).'))
    F.append(h3('Motor speed control'))
    F.append(p('Motor speed is strongly related to the frequency of the electrical supply and the motor’s electromagnetic characteristics. For a synchronous motor, synchronous speed is:'))
    F.append(eq(r'\boxed{N_s=\frac{120f}{P}}'))
    F+=where(['<i>N</i><sub>s</sub> = synchronous speed in rpm.','<i>f</i> = electrical frequency in Hz.','<i>P</i> = number of magnetic poles.'])
    F.append(p('Expressed with pole pairs <i>p</i> (P = 2p), the same relationship is N<sub>s</sub> = 60f / p; the two forms are equivalent. Take care to note whether a source states poles or pole pairs.'))
    F+=calc('synchronous speed','Four-pole synchronous motor; electrical frequency 200 Hz.','Synchronous speed N_s.',[r'N_s=\frac{120f}{P}'],[r'N_s=\frac{120\times200}{4}',r'N_s=\frac{24\,000}{4}'],r'\boxed{N_s=6000\ \mathrm{rpm}}',
            'A PMSM rotor follows the rotating stator field when operating synchronously. An induction motor has slip, so its rotor speed is slightly below synchronous speed during motoring.',where=['<i>N</i><sub>s</sub> = synchronous speed in rpm.', '<i>f</i> = electrical frequency in Hz.', '<i>P</i> = number of magnetic poles.'])
    F.append(h3('Motor torque control'))
    F.append(p('The inverter controls motor current to produce the required electromagnetic torque. For a PMSM, torque control is commonly achieved with field-oriented control (FOC), which separates current into two components: the direct-axis current I<sub>d</sub> and the quadrature-axis current I<sub>q</sub>. In simplified terms, I<sub>q</sub> primarily controls torque, while I<sub>d</sub> influences magnetic flux and can support field weakening at high speed. The actual strategy depends on motor design and operating conditions.'))
    F.append(h2('3.2.4  How the inverter produces AC from DC'))
    F.append(p('The inverter does not mechanically convert DC into AC. It uses rapid semiconductor switching, changing the switching pattern to generate three-phase output voltages of the required frequency and effective amplitude. A widely used technique is pulse width modulation (PWM), which controls the duration for which a switch is ON during each switching period. The ratio of ON time to total switching period is the duty cycle:'))
    F.append(eq(r'D=\frac{T_{ON}}{T}'))
    F+=where(['<i>D</i> = duty cycle.','<i>T</i><sub>ON</sub> = switch ON time.','<i>T</i> = total switching period.'])
    F.append(p('A switch that is ON for 40 % of the period has D = 0.40. PWM strategies are developed fully in the lesson on PWM and motor control. A simplified description of the sequence is:'))
    F+=nl(['The controller determines the required motor torque and speed.','It calculates the necessary phase-current references.','The control algorithm determines the switching commands.','Gate drivers operate the power semiconductors.','The resulting phase currents create the rotating magnetic field.','The motor produces the requested torque.'])
    F.append(p('The motor windings have inductance, so their current does not follow every individual switching pulse; the motor’s electrical characteristics help produce a controlled current waveform.'))
    F.append(h2('3.2.5  Bidirectional operation and regeneration'))
    F.append(p('The inverter is bidirectional in a typical regenerative-capable drivetrain. During acceleration, energy flows from battery DC through the inverter to the motor. During regenerative braking it flows from motor through the inverter to the battery:'))
    F+=nl(['The wheels drive the traction motor mechanically.','The motor operates as a generator and produces three-phase electrical power.','The inverter controls the generated current.','Power is transferred through the DC link.','The battery receives DC charging current, subject to BMS limits.'])
    F.append(p('Regeneration is not always available at full strength: battery state of charge, cell temperature, voltage limits, traction conditions and BMS charge-power limits can reduce it.'))
    F+=box('The inverter is not simply a one-way DC-to-AC device. Its semiconductor bridge supports controlled bidirectional power flow.','note')
    F.append(h2('3.2.6  Inverter efficiency and heat'))
    F.append(p('Power conversion is not 100 % efficient. Losses occur in semiconductor conduction, semiconductor switching, busbars and connections, DC-link capacitors, and the gate-driver and control electronics. Efficiency is η = P<sub>out</sub> / P<sub>in</sub> × 100 % (Lesson 3.1).'))
    F+=calc('inverter efficiency and loss','Inverter receives 100 kW on the DC side and supplies 97 kW to the motor.','Efficiency η and power loss.',[r'\eta=\frac{P_{out}}{P_{in}}\times100\%',r'P_{loss}=P_{in}-P_{out}'],[r'\eta=\frac{97}{100}\times100=97\%',r'P_{loss}=100-97'],r'\boxed{P_{loss}=3\ \mathrm{kW}}',
            'The cooling system must remove the heat associated with these losses. A cooling-system failure can therefore cause thermal derating or inverter shutdown.',where=['<i>η</i> = efficiency (%).', '<i>P</i><sub>out</sub> = power delivered to the motor.', '<i>P</i><sub>in</sub> = power received on the DC side.', '<i>P</i><sub>loss</sub> = power lost as heat and other losses.'])
    F.append(h3('Inverter cooling'))
    F.append(fig('m3_heat_path','Heat-transfer path in a liquid-cooled inverter, from the semiconductor junction to the heat exchanger.',maxh=95))
    F.append(p('Excessive junction temperature increases electrical losses, reduces semiconductor reliability, causes thermal fatigue, degrades bond wires, solder and substrates, triggers protective power derating and can cause permanent failure. Many traction inverters use a liquid-cooled baseplate or cold plate. Depending on the vehicle, the cooling circuit may include an electric coolant pump, pipes and hoses, cooling channels, a heat exchanger or radiator, a coolant reservoir, temperature sensors, control valves and a cooling-system controller; coolant circuits may be shared with other powertrain components or separate.'))
    F.append(p('The heat carried by a flowing coolant can be estimated from:'))
    F+=calc('heat carried by the coolant','Mass flow 0.10 kg/s; specific heat capacity 3,800 J/(kg·K); coolant temperature rise 5 K (assumed).','Heat transfer rate Q.',[r'Q=\dot{m}c_p\Delta T'],[r'Q=0.10\times3800\times5'],r'\boxed{Q=1900\ \mathrm{W}}',
            'Under these assumed conditions the coolant carries about 1.9 kW of heat away from the inverter.',where=['<i>Q</i> = heat transfer rate in watts (W).', '<i>ṁ</i> = coolant mass flow rate in kg/s.', '<i>c</i><sub>p</sub> = specific heat capacity in J/(kg·K).', 'Δ<i>T</i> = coolant temperature rise in K.'])
    F+=table([('Cooling fault','Possible consequence'),('Pump failure','Reduced or absent coolant circulation'),('Low coolant level','Poor heat-transfer performance'),('Air trapped in circuit','Reduced coolant flow'),('Restricted channel','Localised overheating'),
        ('Coolant leakage','Loss of cooling capacity'),('Faulty temperature sensor','Incorrect thermal control'),('Heat-exchanger restriction','Poor heat rejection')],[(CW-4)*0.4,(CW-4)*0.6])
    F.append(h2('3.2.7  Common inverter faults'))
    F+=table([('Fault','Possible symptoms','Diagnostic direction'),('Power semiconductor failure','No drive, inverter DTC','OEM power-stage diagnostic procedure'),('DC-link capacitor deterioration','DC-link instability or ripple','Approved voltage and ripple analysis'),
        ('Gate-driver fault','Switching fault or shutdown','Driver supply, control and fault feedback'),('Phase-current sensor fault','Torque limitation or current-plausibility DTC','Compare current measurements and sensor circuits'),
        ('DC-link voltage sensor fault','Incorrect voltage reporting','Compare approved independent measurements'),('Cooling-system fault','Inverter overheating and derating','Pump, coolant flow and temperature'),
        ('HV connection fault','Power interruption or heating','Connector and connection inspection'),('Internal insulation fault','Isolation warning','OEM isolation diagnostic procedure')],[(CW-4)*0.3,(CW-4)*0.34,(CW-4)*0.36])
    F+=box('A DTC identifies a detected condition, not necessarily the failed component. Diagnosis must establish the underlying cause.')
    F.append(h2('3.2.8  Workshop case: reduced torque with high inverter temperature'))
    F.append(p('Simulated training case. The vehicle enters READY mode but loses propulsion power under acceleration. The initial scan-tool information is:'))
    F+=table([('Parameter','Reading'),('HV battery voltage','390 V'),('DC-link voltage','386 V'),('Inverter temperature','92 °C'),('Motor speed','2,500 rpm'),('Requested torque','180 Nm'),('Actual torque','95 Nm'),('Inverter cooling pump command','95 %')],[(CW-4)*0.6,(CW-4)*0.4])
    F.append(lab('Diagnostic interpretation'))
    F+=bl(['The battery voltage is available.','The inverter reports a high operating temperature.','Actual motor torque is substantially below requested torque.','The cooling pump command is high.'])
    F.append(p('These readings suggest possible inverter thermal derating but do not yet establish the cause. Next steps:'))
    F+=nl(['Retrieve all inverter and thermal-management DTCs.','Record freeze-frame data.','Compare inverter temperature sensors for plausibility.','Check coolant temperature (inlet against outlet) and available flow data.',
           'Compare the pump command with pump feedback: a commanded pump is not proof of circulation.','Follow the OEM procedure to assess pump operation, valves and cooling passages.','Verify that inverter temperature falls after the confirmed defect is corrected, and that torque is restored under appropriate operating conditions.'])
    F+=box('Simulated root cause: restricted inverter coolant circulation. Diagnostic conclusion: thermal derating caused by inadequate inverter cooling. The technician must investigate the complete thermal circuit rather than immediately replacing the inverter.')
    F.append(h2('3.2.9  Essential workshop safety'))
    F.append(p('Inverter assemblies contain hazardous HV DC and potentially hazardous stored energy. Before any physical inspection or repair:'))
    F+=bl(['Follow the vehicle-specific HV de-energisation procedure.','Use the specified PPE and insulated tools.','Apply lockout/tagout controls.','Observe the manufacturer’s DC-link discharge waiting time.','Verify absence of voltage using the approved test method.',
           'Do not disconnect or reconnect HV terminals while energised.','Do not probe gate-driver or power-semiconductor circuits unless the OEM procedure explicitly permits it.','Do not use a grounded oscilloscope probe on an HV switching node.','Never bypass inverter protection circuits.'])
    F+=box('A scan-tool indication that the contactors are open is not proof of electrical safety.','safety')
    F.append(h3('Key points'))
    F+=nl(['The traction inverter converts battery DC into controlled three-phase AC.','Six main switching devices commonly form a three-phase bridge.','PWM controls the switching pattern and effective output voltage.','Pole count and electrical frequency determine synchronous speed.',
           'Field-oriented control separates direct-axis and quadrature-axis current.','The DC-link capacitor stabilises the DC supply and stores dangerous energy.','The inverter operates bidirectionally during regenerative braking.','Semiconductor losses generate heat that effective thermal management must remove.','Inverter DTCs must be supported by live-data analysis and targeted testing.'])
    return F
