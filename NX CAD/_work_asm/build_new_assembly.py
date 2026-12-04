import NXOpen, NXOpen.UF, traceback, os
ROOT=r"D:\Robot-Arm-3DOF\NX CAD\robot_arm"; WORK=r"D:\Robot-Arm-3DOF\NX CAD\_work_asm"; LOG=os.path.join(WORK,'new_assembly.log'); L=[]
s=NXOpen.Session.GetSession(); uf=NXOpen.UF.UFSession.GetUFSession()
def I():
    m=NXOpen.Matrix3x3(); m.Xx=1.;m.Xy=0.;m.Xz=0.;m.Yx=0.;m.Yy=1.;m.Yz=0.;m.Zx=0.;m.Zy=0.;m.Zz=1.; return m
def R():
    m=NXOpen.Matrix3x3(); m.Xx=1.;m.Xy=0.;m.Xz=0.;m.Yx=0.;m.Yy=0.;m.Yz=-1.;m.Zx=0.;m.Zy=1.;m.Zz=0.; return m
try:
    pth=os.path.join(ROOT,"05_Assembly","Robot_Arm_Assembly_Final.prt")
    if os.path.exists(pth): os.remove(pth)
    p=s.Parts.NewDisplay(pth,NXOpen.Part.Units.Millimeters); a=p.ComponentAssembly; m=I(); r=R()
    def add(fn,name,pt,mat):
        c,st=a.AddComponent(os.path.join(ROOT,fn),"MODEL",name,NXOpen.Point3d(float(pt[0]),float(pt[1]),float(pt[2])),mat,1)
        L.append(name+" loaded")
    add(r"02_Base\Base_Plate.prt","BASE",(0,0,0),m)
    add(r"02_Base\J1_Servo_Bracket.prt","J1_BRACKET",(0,0,5.),m)
    add(r"01_Servo\SG90.prt","SG90_J1",(-5.4,0,5.),m)
    add(r"01_Servo\SG90_Horn.prt","HORN_J1",(0,0,32.1),m)
    add(r"03_Arm\J1_Rotating_Platform.prt","PLATFORM",(0,0,36.3),m)
    add(r"03_Arm\J2_Servo_Mount.prt","J2_MOUNT",(0,0,41.3),m)
    add(r"01_Servo\SG90.prt","SG90_J2",(-5.4,-22.7,70.),r)
    add(r"01_Servo\SG90_Horn.prt","HORN_J2",(0,4.4,70.),r)
    add(r"03_Arm\J2_Bracket.prt","J2_BRACKET",(0,0,70.),m)
    add(r"03_Arm\Upper_Arm.prt","UPPER_ARM",(0,0,70.),m)
    add(r"03_Arm\J3_Bracket.prt","J3_BRACKET",(80,0,70.),m)
    add(r"01_Servo\SG90.prt","SG90_J3",(74.6,27.3,70.),r)
    add(r"01_Servo\SG90_Horn.prt","HORN_J3",(80,54.4,70.),r)
    add(r"03_Arm\Forearm.prt","FOREARM",(80,0,70.),m)
    add(r"04_Gripper\Gripper_Base.prt","GRIPPER_BASE",(0,0,0),m)
    add(r"04_Gripper\Left_Finger.prt","LEFT_FINGER",(0,0,0),m)
    add(r"04_Gripper\Right_Finger.prt","RIGHT_FINGER",(0,0,0),m)
    add(r"01_Servo\SG90.prt","SG90_J4",(181.6,62.,52.9),m)
    add(r"01_Servo\SG90_Horn.prt","HORN_J4",(187.,62.,80.),m)
    p.Save(NXOpen.BasePart.SaveComponents.TrueValue,NXOpen.BasePart.CloseAfterSave.FalseValue)
    root=p.ComponentAssembly.RootComponent
    L.append("saved children="+str(len(root.GetChildren())))
    for c in root.GetChildren():
        dat=uf.Assem.AskComponentData(c.Tag); L.append("  "+c.DisplayName+" origin="+repr(dat[3]))
except Exception:
    L.append(traceback.format_exc())
open(LOG,"w",encoding="utf-8").write("\n".join(L))
