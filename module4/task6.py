import os,sys,glob,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import task1 as T
import task2
from task1 import Doc
T.DIAG.update(
 boost=[('TWO-WAY POWER PATH (propulsion and regeneration)',['HV battery','Boost/converter','DC link','Inverter','Motor-/generator'],'====')],
 dcdc=[('HV TO 12 V',['HV battery','Contactors and/HV distribution','DC-DC/converter','12 V network/and loads'],'>>>'),
       ('AUXILIARY BATTERY ON THE 12 V NETWORK',['12 V battery','12 V network/and loads'],'=')])
if __name__=='__main__':
    T.FIG[0]=14
    subprocess.run(['pdfimages','-f','1547','-l','1575','-png',os.path.join(HERE,'..','sources','Book1_EV_Hybrid_Technician_Notes.pdf'),'img_t6'],check=True)
    from PIL import Image
    big=[f for f in sorted(glob.glob('img_t6-*.png')) if min(Image.open(f).size)>100 and Image.open(f).mode!='L']
    Image.open(big[5]).convert('RGB').crop((0,22,1200,630)).save('img_motor_cool.png')
    Doc(sys.argv[1]).build(T.parse(os.path.join(HERE,'task6.txt')))
    print('figures',T.FIG[0])
