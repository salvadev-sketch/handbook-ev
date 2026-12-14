import os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import task1 as T
import task2
from task1 import Doc
T.DIAG.update(
 start=[('CRANKING PATH',['HV battery','Inverter','MG1/(motoring)','Planetary/gearset','Engine/crankshaft'],'>>>>')],
 cruise=[('MECHANICAL PATH',['Engine','Planetary/power split','Final drive','Wheels'],'>>>'),
         ('ELECTRICAL PATH',['Planetary/power split','MG1','Inverter','MG2','Final drive'],'>>>>'),
         ('BATTERY SUPPLIES OR ABSORBS THE DIFFERENCE',['Inverter','HV battery'],'=')])
if __name__=='__main__':
    T.FIG[0]=10
    Doc(sys.argv[1]).build(T.parse(os.path.join(HERE,'task4.txt')))
    print('figures',T.FIG[0])
