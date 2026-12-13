"""Module 7 Task 6: lessons 7.16-7.19 (Book 2 lessons 9.16-9.19, PDF pages 822-857)."""
from common import *
import common as C
from common import _canvas,_save
from task3 import H2,PS,BL,NUM,CASE,LAB,steps
from task4 import terms

C.LABELS.update({'HV battery and BMS','Inverter and traction motor','DC-DC converter','Charging system','Diagnostic evidence','Repair evidence',
    'Final verification','Electrical supply','Inverter control','Motor','Vehicle control','Electrical','Thermal','Mechanical','Software or control'})

B=load(822,857,'t6')

def base(n,nxt):
    L=lesson(B,n,nxt)
    for x in L:
        if x['t']!='table':
            x['text']=re.sub(r'^Master [Tt]echnician principle','Key principle',x['text'])
        else:
            x['rows']=[['0 A' if c=='0A' else c for c in r] for r in x['rows']]
    return tidy(L)
def cut(L,start,end,new):
    a=find(L,start); b=find(L,end,a)
    return L[:a]+new+L[b+1:]

def fig_correlation():
    fig,ax=_canvas(1.6)
    box(ax,1,60,24,26,'Command\n(what the ECU\nrequests)',fs=6.8,bold=True)
    box(ax,38,60,24,26,'Component\nresponds',fs=6.8)
    box(ax,75,60,24,26,'Feedback\n(what the ECU\nreports)',fs=6.8,bold=True)
    arrow(ax,(25,73),(38,73)); arrow(ax,(62,73),(75,73))
    box(ax,36,6,28,26,'Physical measurement\n(independent evidence)',fill='#FFF4E5',edge=O,fs=6.8,bold=True)
    arrow(ax,(50,32),(50,60),color=O)
    ax.plot([13,13,36],[60,19,19],color=G,lw=0.9,ls='--'); ax.plot([87,87,64],[60,19,19],color=G,lw=0.9,ls='--')
    ax.text(24,22,'compare',fontsize=6.4,ha='center'); ax.text(76,22,'compare',fontsize=6.4,ha='center')
    return _save(fig,'correlation')

# ---------------- 7.16 ----------------
def lesson716():
    L=base('9.16','9.17')
    a=find(L,'V_{'); b=find(L,'= number of monitored',a)
    L=L[:a]+[equation(['\\boxed{V_{pack}\\approx\\sum_{i=1}^{n}V_{i}}'],['<i>V</i><sub>pack</sub> = total pack voltage (V)','<i>V</i><sub>i</sub> = voltage of each monitored series group (V)','<i>n</i> = number of monitored groups'])]+L[b+1:]
    a=find(L,'3. Why the comparison matters') if any(x.get('text','').startswith('3. Why the comparison') for x in L) else find(L,'Why the comparison matters')
    L=L[:a]+[FIGURE(fig_correlation(),'Correlating command, reported feedback and physical measurement.')]+L[a:]
    return h1('7.16','Live Data and DTC Correlation')+render(L,'9.16','7.16')

# ---------------- 7.17 ----------------
def lesson717():
    L=base('9.17','9.18')
    a=find(L,'The basic relationship is'); b=find(L,'The correct test is to measure',a)
    L=L[:a]+[worked('Worked example — voltage drop across a connection',['Current <i>I</i> = 15 A','Connection resistance <i>R</i> = 0.10 Ω'],'voltage drop <i>V</i><sub>drop</sub>.','V_{drop}=I\\times R',
        ['V_{drop}=15\\times 0.10'],'V_{drop}=1.5\\ \\mathrm{V}','This may represent a significant voltage loss in a low-voltage supply circuit, depending on the OEM specification.')]+L[b:]
    L=steps(L)
    return h1('7.17','Advanced DTC Root-Cause Diagnosis')+render(L,'9.17','7.17')

# ---------------- 7.18 (hand transcription: the source is raw markup) ----------------
def lesson718():
    wf=chain('oemflow',[('Confirm vehicle identity','VIN, model year, powertrain, battery type, ECU configuration'),('Perform a complete scan','All DTCs, reporting ECUs and fault status'),
        ('Check technical prerequisites','12 V supply, operating state, required system conditions'),('Review the OEM diagnostic tree','Follow the specified decision sequence'),
        ('Perform prescribed measurements','Specified equipment, test points and limits'),('Identify the root cause','Component, circuit, software or operating-condition restriction'),
        ('Complete the approved repair','Replacement, programming, calibration and safety instructions'),('Verify the repair','DTCs, live data and operation under the required conditions')],3.8)
    L=[*PS('Manufacturer-specific DTC analysis is essential when diagnosing modern electric and hybrid vehicles because generic OBD-II information often does not provide enough detail to identify the actual failure.',
        'Different manufacturers may use their own:'),
    *BL('DTC descriptions.','Failure subcodes.','Diagnostic information numbers.','ECU-specific fault classifications.','Test procedures.','Technical service information.'),
    PA('A professional technician must understand how to interpret manufacturer-specific information without assuming that a generic scanner description tells the complete story.'),
    NOTE('OEM-specific material: the code wordings, information numbers and procedures named in this lesson are illustrations. Their meaning and use must be taken from the information for the vehicle concerned.'),

    H2('9.18.1 OEM Descriptions'),H3('What is an OEM-specific DTC description?'),
    PA('OEM means Original Equipment Manufacturer. A manufacturer-specific DTC description is the detailed interpretation supplied by the vehicle manufacturer for a particular diagnostic code.'),
    PA('A generic scanner may display: P0A80 — Replace Hybrid Battery Pack. However, the OEM diagnostic information may provide additional details about:'),
    *BL('Which battery monitoring condition triggered the code.','Which battery block or monitoring circuit is involved.','The operating conditions when the fault occurred.','The conditions required to confirm the fault.','The recommended diagnostic procedure.'),
    PA('Important: A DTC description is not automatically a replacement instruction. Even a description containing the word “replace” must be interpreted through the applicable OEM diagnostic procedure.'),
    H3('Generic versus manufacturer-specific information'),
    T(('Generic diagnostic information','OEM diagnostic information'),('Standardized code description where applicable','Manufacturer’s detailed description'),('General fault category','Vehicle-specific fault interpretation'),('Limited diagnostic information','Additional operating conditions'),('General system identification','Specific ECU and circuit information'),('Generic repair direction','Manufacturer-approved test procedure')),
    H3('Why scanner differences occur'),PA('Different diagnostic tools may display different descriptions for the same fault because of:'),
    *BL('Different diagnostic databases.','Different software versions.','Incomplete OEM coverage.','Incorrect vehicle identification.','Unsupported manufacturer extensions.','Different translations or terminology.'),
    PA('The actual DTC reported by the ECU should be distinguished from the scanner’s text interpretation.'),
    H3('Professional interpretation method'),PA('When a manufacturer-specific DTC appears:'),
    *NUM('Confirm the VIN and vehicle configuration.','Identify the ECU reporting the code.','Record the exact DTC.','Record the complete OEM description.','Retrieve available failure information.','Identify the monitored condition.','Follow the manufacturer diagnostic procedure.'),
    H3('Example: EV battery DTC'),CASE('Illustrative example — not an actual OEM code definition'),
    PA('A scanner displays: P0A80 — Battery Pack Deterioration. A technician should not immediately replace the battery pack.'),
    PA('The source words P0A80 in two different ways in this lesson; the text shown depends on the scan tool and the manufacturer.'),
    PA('The OEM procedure may require investigation of:'),
    *BL('Battery block voltage differences.','Internal resistance or performance estimates.','Temperature sensor readings.','Battery current.','Battery cooling operation.','Monitoring ECU communication.'),
    PA('The final repair decision must be based on the actual test results and applicable manufacturer instructions.'),

    H2('9.18.2 Manufacturer Subcodes'),H3('What is a manufacturer subcode?'),
    PA('A manufacturer subcode provides additional information associated with a primary DTC. Depending on the manufacturer and diagnostic system, it may identify:'),
    *BL('A specific failure condition.','A particular circuit.','A monitoring channel.','A failed operating test.','An internal ECU diagnostic result.'),
    PA('A primary DTC may therefore have more than one possible failure explanation.'),
    H3('Why subcodes matter'),
    PA('Consider a hypothetical inverter DTC. The primary code indicates a DC-link performance problem, but a manufacturer subcode may distinguish between:'),
    *BL('DC-link voltage too high.','DC-link voltage too low.','DC-link voltage measurement disagreement.','DC-link precharge performance abnormal.','DC-link discharge performance abnormal.'),
    PA('These conditions require different diagnostic approaches.'),
    H3('Subcode interpretation'),CASE('Illustrative example — fictional subcodes'),
    T(('Primary DTC','Illustrative subcode','Possible meaning'),('Inverter voltage fault','01','Voltage too high'),('Inverter voltage fault','02','Voltage too low'),('Inverter voltage fault','03','Measurement disagreement'),('Inverter voltage fault','04','Precharge performance abnormal'),fr=[0.37,0.23,0.4]),
    PA('These are teaching examples, not standardized or verified OEM definitions.'),
    H3('Subcodes and scan-tool coverage'),
    PA('Some scan tools display the primary DTC but omit additional failure information. A more capable manufacturer-enhanced diagnostic tool may display:'),
    *BL('Failure type.','Symptom byte.','Failure record.','Occurrence counter.','ECU-specific diagnostic information.'),
    PA('The availability depends on the vehicle, protocol and diagnostic tool.'),
    H3('Professional procedure'),
    *NUM('Record the primary DTC.','Record every available subcode.','Identify the manufacturer-specific meaning.','Check the applicable ECU diagnostic information.','Match the subcode to the correct test procedure.','Avoid interpreting a subcode using an unrelated manufacturer’s database.'),
    PA('Technician principle: Never assume that the same subcode has the same meaning across different manufacturers.'),

    H2('9.18.3 INF and Failure-Type Information'),H3('What is an INF code?'),
    PA('INF is a term used in some manufacturer diagnostic systems, particularly Toyota/Lexus diagnostic information, to provide additional detail associated with a DTC.'),
    NOTE('OEM-specific material: INF codes are manufacturer-specific. They are not universal OBD-II codes.'),
    PA('An INF code can help identify the particular condition detected by an ECU. It may narrow the investigation to:'),
    *BL('A specific electrical condition.','A particular monitoring circuit.','A system operating condition.','A specific failure-detection result.'),
    H3('DTC versus INF information'),
    T(('Diagnostic information','Purpose'),('Main DTC','Identifies the general fault'),('INF code','Adds manufacturer-specific diagnostic detail'),('Freeze-frame data','Records operating conditions'),('Live data','Shows current or updated operating information'),('Diagnostic test result','Helps establish whether the monitored condition is present')),
    PA('The main DTC and INF information should be interpreted together.'),
    H3('Failure-type information'),
    PA('Some diagnostic systems provide a failure-type byte or additional failure information. In UDS-based diagnostic systems, a DTC may be accompanied by a failure-type byte that further identifies the nature of the fault.'),
    PA('For example, standardized failure-type descriptions can distinguish conditions such as:'),
    *BL('Short circuit to ground.','Short circuit to battery voltage.','Open circuit.','Signal below threshold.','Signal above threshold.','Mechanical malfunction.','Incorrect signal or plausibility.'),
    PA('The exact interpretation must be taken from the applicable standard and OEM diagnostic information.'),
    H3('Example: Temperature sensor fault'),CASE('Simulated diagnostic example'),
    PA('A battery temperature sensor DTC is stored. Additional diagnostic information indicates an open-circuit condition. The technician should investigate:'),
    *NUM('Sensor connector.','Sensor wiring.','Terminal tension and corrosion.','Harness continuity, using the correct isolation procedure.','ECU input circuit, if the external circuit is verified.'),
    PA('This is different from a temperature reading that is genuinely too high.'),
    H3('Why additional failure information matters'),PA('Compare these two hypothetical faults:'),
    T(('Diagnostic condition','Likely investigation'),('Temperature signal open circuit','Wiring, connector, sensor and ECU input'),('Temperature genuinely excessive','Battery temperature, cooling flow, thermal sensors and operating conditions')),
    PA('Replacing the sensor for every temperature-related DTC would be poor diagnostic practice.'),
    H3('Important distinction'),LAB('Do not confuse:'),
    *BL('An INF code.','A UDS failure-type byte.','A DTC status byte.','A freeze-frame record.','A manufacturer symptom code.'),
    PA('They are different types of diagnostic information and may be presented together by an enhanced scanner.'),

    H2('9.18.4 OEM Test Procedures'),H3('What is an OEM test procedure?'),
    PA('An OEM test procedure is the manufacturer’s prescribed method for diagnosing a particular fault. It may include:'),
    *BL('Required diagnostic equipment.','Preliminary inspections.','DTC confirmation conditions.','Wiring diagrams.','Connector and pin identification.','Voltage and resistance tests.','Live-data checks.','Active tests.','Component testing.','Repair instructions.','Post-repair verification.'),
    PA('The OEM procedure takes priority over generic assumptions about how a particular vehicle system operates.'),
    H3('Why OEM procedures are important'),
    PA('Two vehicles may use similar components but different electrical architectures. For example, electric coolant pumps may use:'),
    *BL('Two-wire power control.','Three-wire control and feedback.','LIN communication.','PWM control.','Integrated electronic control modules.'),
    PA('A test procedure designed for one architecture may damage another system if applied incorrectly.'),
    H3('Typical OEM diagnostic workflow'),FIGURE(wf,'Typical OEM diagnostic workflow.'),
    H3('Example: HV battery isolation fault'),NOTE('High-voltage safety critical: only qualified personnel should perform these procedures after following the specified HV de-energization and verification process.'),
    PA('A vehicle reports a battery isolation fault. The OEM procedure may require:'),
    *BL('Full DTC and freeze-frame review.','Isolation monitoring data.','HV system architecture identification.','Inspection of approved external HV components.','Isolation testing using specified equipment and test voltages.','Isolation of individual circuit sections according to OEM instructions.'),
    PA('The technician must not simply connect a megohmmeter across the complete HV system. Electronic modules, inverters, compressors and other connected equipment can be damaged by inappropriate insulation-test voltage.'),
    H3('Why the exact test conditions matter'),
    PA('A resistance value, voltage or temperature reading is meaningful only when the test conditions are known. For example:'),
    *BL('Is the ECU connected or disconnected?','Is the circuit energized?','Is the component hot or cold?','Is the vehicle asleep or awake?','Is the measurement taken under load?','Is the specified connector pin being tested?'),
    PA('A measurement taken under incorrect conditions may produce a misleading conclusion.'),
    PA('Professional rule: Never substitute a generic test procedure for a vehicle-specific OEM procedure when the manufacturer provides one, particularly for HV systems, safety circuits, ECU programming and calibration.'),

    H2('9.18.5 Technical Service Information'),H3('What is technical service information?'),
    PA('Technical service information is the manufacturer’s technical documentation used to maintain, diagnose and repair vehicles. It may include:'),
    *BL('Workshop repair manuals.','Electrical wiring diagrams.','Technical Service Bulletins (TSBs).','Diagnostic trouble-code information.','Service campaigns.','Software update instructions.','Component replacement procedures.','Calibration instructions.','Safety and HV procedures.'),
    H3('Technical Service Bulletins'),
    PA('A Technical Service Bulletin is manufacturer-issued information describing a known technical condition and an approved diagnostic or repair approach. A TSB may address:'),
    *BL('Repeated DTCs.','Software calibration problems.','Communication faults.','Incorrect sensor readings.','Charging problems.','Thermal management issues.','Component design or production changes.'),
    PA('A TSB is not automatically a recall. A recall is a separate safety or regulatory action with its own requirements.'),
    H3('Example: Repeated inverter communication DTC'),CASE('Illustrative workshop scenario'),
    PA('Customer complaint: Vehicle intermittently displays a powertrain warning. Initial findings:'),
    *BL('Inverter communication DTC.','Gateway communication DTC.','No obvious wiring damage.','Fault occurs intermittently during vehicle startup.'),
    PA('The technician checks the manufacturer’s technical information and finds a bulletin applicable to the specific vehicle configuration. The bulletin identifies a software compatibility condition and provides an approved update procedure. The technician must verify:'),
    *BL('Exact vehicle applicability.','ECU hardware and software identification.','Required update sequence.','Stable low-voltage power supply.','OEM programming procedure.','Post-update communication and function.'),
    PA('The bulletin does not justify updating every similar vehicle. Applicability must be confirmed.'),
    H3('Types of technical information'),
    T(('Document','Main purpose'),('Workshop manual','Repair and diagnostic instructions'),('Wiring diagram','Circuit architecture and connections'),('TSB','Known technical condition and recommended action'),('Service campaign','Manufacturer-directed service action'),('Software release information','ECU software changes and compatibility'),('Calibration procedure','Required sensor or system calibration'),('Parts information','Correct replacement part and revision')),
    H3('How to use technical service information professionally'),
    *NUM('Identify the exact vehicle and VIN.','Confirm model year and powertrain variant.','Search for the exact DTC and complaint.','Check for applicable TSBs and service campaigns.','Confirm software and hardware applicability.','Follow the complete diagnostic or repair instructions.','Record the document reference and revision.','Verify the repair.'),
    H3('Important technical documentation rule'),
    PA('A bulletin must not be applied simply because its title resembles the customer’s complaint.'),LAB('Check:'),
    *BL('Vehicle production range.','VIN applicability.','ECU part number.','Software version.','Relevant DTCs.','Required operating conditions.'),
    PA('A bulletin for one battery configuration or ECU revision may not apply to another.'),

    H3('Integrated workshop case — Manufacturer-specific DTC interpretation'),CASE('Simulated case — not actual OEM data'),
    PA('Vehicle complaint: EV displays a hybrid/EV system warning and intermittently loses propulsion.'),
    T(('Diagnostic item','Result'),('Reporting ECU','Battery Control ECU'),('Main DTC','Battery performance fault'),('Manufacturer subcode','Additional failure information available'),('INF information','Battery block monitoring condition'),('Freeze-frame','Fault recorded during acceleration'),('Live data','One battery block shows abnormal voltage behaviour under load')),
    H3('Diagnostic investigation'),
    *NUM('Confirm vehicle identity and exact battery configuration.','Retrieve the full manufacturer-specific DTC information.','Interpret the main code and additional failure information together.','Review freeze-frame data.','Compare individual battery block voltages under the relevant operating conditions.','Check temperature readings and battery current.','Follow the OEM battery diagnostic procedure.','Confirm the actual defect before recommending repair.'),
    PA('Engineering conclusion: The main DTC identifies the general battery performance problem. The manufacturer-specific information helps narrow the investigation. Live data and physical testing establish whether the cause is a cell-group problem, monitoring circuit fault, wiring defect or another condition.'),
    H3('Diagnostic focus by section'),
    T(('Section','Main competency'),('7.18.1 OEM descriptions','Interpret manufacturer-specific DTC descriptions'),('7.18.2 Manufacturer subcodes','Understand additional failure information'),('7.18.3 INF and failure-type information','Interpret detailed fault classifications'),('7.18.4 OEM test procedures','Follow manufacturer diagnostic methods'),('7.18.5 Technical service information','Apply relevant service documentation'),fr=[0.45,0.55]),
    H3('Final professional principles'),
    *NUM('Never rely exclusively on generic scanner descriptions.','Record all available manufacturer-specific information.','Understand the difference between DTCs, subcodes, INF information and failure-type data.','Use the correct vehicle-specific diagnostic procedure.','Verify TSB and software-update applicability before performing repairs.','Confirm the root cause through measurements and testing.')]
    return h1('7.18','Manufacturer-Specific DTC Analysis')+render(L,'9.18','7.18')

# ---------------- 7.19 ----------------
def lesson719():
    L=B[find(B,'9.19 —'):]
    for x in L:
        if x['t']!='table': x['text']=x['text'].replace('throughout Module 9','throughout this module')
    L=tidy(L[1:])
    # module-closing front matter: keep the workflow and the closing statement only
    a=find(L,'Module 9 completion summary'); b=find(L,'The most important professional skill',a)
    closing=L[b]
    L=L[:a]+[H3('Module summary'),closing]
    a=find(L,'Complete Module 9 diagnostic workflow')
    wf=chain('fullflow',[('Confirm the customer complaint','Symptoms, warning messages and operating conditions'),('Perform a complete vehicle scan','DTCs from all accessible ECUs'),
        ('Preserve diagnostic evidence','Freeze-frame data, DTC status and occurrence history'),('Identify relationships','Primary faults versus dependent or secondary DTCs'),
        ('Analyse live data','Sensor readings, commanded values and actual responses'),('Perform physical tests','DMM, oscilloscope, current clamp, approved equipment'),
        ('Confirm the root cause','Component, circuit, network, mechanical or control strategy'),('Repair and verify','OEM procedures; repeat the original conditions'),('Document the result','Findings, measurements, actions, final verification')],4.2)
    b=find(L,'Module summary',a)
    L=L[:a]+[H3('Complete vehicle DTC diagnostic workflow'),FIGURE(wf,'The key diagnostic stages brought together.')]+L[b:]
    a=find(L,'The voltage difference is'); b=find(L,'4. Diagnostic interpretation',a)
    L=L[:a]+[worked('Worked example — cell-group voltage difference',['Highest cell-group voltage <i>V</i><sub>max</sub> = 3.72 V','Lowest cell-group voltage <i>V</i><sub>min</sub> = 3.35 V'],
        'voltage difference Δ<i>V</i>.','\\Delta V=V_{max}-V_{min}',['\\Delta V=3.72-3.35'],'\\Delta V=0.37\\ \\mathrm{V}',
        'A significant difference in this illustrative scenario. The permissible deviation depends on battery chemistry, SoC, temperature, load and OEM limits.')]+L[b:]
    a=find(L,'For a conventional high-speed CAN'); b=find(L,'A reading around 60',a)
    L=L[:a]+[PA('For a conventional high-speed CAN network with two 120 Ω terminating resistors in parallel, the equivalent resistance is 60 Ω (see the worked example in 7.9.1).')]+L[b:]
    a=find(L,'The relationship between mechanical')+1; b=find(L,'= number of pole pairs',a)
    L=L[:a]+[equation(['\\boxed{\\theta_e=p\\,\\theta_m}'],['<i>θ</i><sub>e</sub> = electrical angle','<i>θ</i><sub>m</sub> = mechanical angle (same angle unit as <i>θ</i><sub>e</sub>)','<i>p</i> = number of pole pairs'])]+L[b+1:]
    out=[]
    for x in L:
        t=x.get('text','')
        if re.match(r'^(Step \d|First:|Second:|Third:|Fourth:)',t): out.append(raw(P(esc(t),'lab')))
        else: out.append(x)
    return h1('7.19','Complete Vehicle DTC Diagnostic Cases')+render(out,'9.19','7.19')

def build_task6():
    return lesson716()+[PageBreak()]+lesson717()+[PageBreak()]+lesson718()+[PageBreak()]+lesson719()
if __name__=='__main__':
    FIG[0]=20
    out=os.path.join(BUILD,'m7_task6.pdf'); write(build_task6(),out); print('figures',FIG[0])
