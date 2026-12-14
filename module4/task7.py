import os,sys,glob,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import task1 as T
import task2
from task1 import Doc
T.DIAG.update(ntc=[('ECU REFERENCE TO GROUND (the ECU reads the voltage at the signal node)',['ECU reference/voltage','Internal/resistor','Signal node/to ADC','NTC/thermistor','Ground'],'>>>>')])
if __name__=='__main__':
    T.FIG[0]=17
    subprocess.run(['pdfimages','-f','1589','-l','1625','-png',os.path.join(HERE,'..','sources','Book1_EV_Hybrid_Technician_Notes.pdf'),'img_t7'],check=True)
    from PIL import Image
    big=[f for f in sorted(glob.glob('img_t7-*.png')) if min(Image.open(f).size)>100 and Image.open(f).mode!='L']
    Image.open(big[1]).convert('RGB').save('img_resolver.png'); Image.open(big[2]).convert('RGB').save('img_resolver_wave.png')
    Doc(sys.argv[1]).build(T.parse(os.path.join(HERE,'task7.txt')))
    print('figures',T.FIG[0])
