import os,sys,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import task1 as T
import task2
from task1 import Doc
T.DIAG.update(transaxle=[('INPUTS TO THE GEARSET',['Engine and/or machines','Hybrid/gearset','Reduction gear/and differential','Drive axles','Wheels'],'>>>>')])
if __name__=='__main__':
    T.FIG[0]=8
    subprocess.run(['pdfimages','-f','1415','-l','1461','-png',os.path.join(HERE,'..','sources','Book1_EV_Hybrid_Technician_Notes.pdf'),'img_t3'],check=True)
    import glob; from PIL import Image
    big=[f for f in sorted(glob.glob('img_t3-*.png')) if min(Image.open(f).size)>100 and Image.open(f).mode!='L']
    Image.open(big[1]).convert('RGB').save('img_foc.png')
    print(Image.open('img_foc.png').size)
    Doc(sys.argv[1]).build(T.parse(os.path.join(HERE,'task3.txt')))
    print('figures',T.FIG[0])
