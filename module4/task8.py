import os,sys,glob,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import task1 as T
import task2
from task1 import Doc
T.DIAG.update(flow=[('FIRST',['Confirm the/complaint','Scan all/ECUs','Identify the/power pathway','Compare live/data'],'>>>'),
                    ('THEN',['Isolate by/OEM tests','Repair the/root cause','Verify under the/same conditions'],'>>')])
if __name__=='__main__':
    T.FIG[0]=20
    subprocess.run(['pdfimages','-f','1625','-l','1679','-png',os.path.join(HERE,'..','sources','Book1_EV_Hybrid_Technician_Notes.pdf'),'img_t8'],check=True)
    from PIL import Image
    big=[f for f in sorted(glob.glob('img_t8-*.png')) if min(Image.open(f).size)>100 and Image.open(f).mode!='L']
    Image.open(big[0]).convert('RGB').save('img_stator.png')
    Doc(sys.argv[1]).build(T.parse(os.path.join(HERE,'task8.txt')))
    print('figures',T.FIG[0])
