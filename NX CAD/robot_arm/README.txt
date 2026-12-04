3-DOF 桌面机械臂 · NX 2406 完整 CAD 套件
路径：D:\Robot-Arm-3DOF\NX CAD\robot_arm
单位：mm。原始文件已备份到 ..\robot_arm_backup_20261204_1930。

文件结构（按前序 GPT 方案）
00_Layout\Robot_Layout.prt
01_Servo\SG90.prt / SG90_Horn.prt / SG90_Assembly.prt
02_Base\Base_Plate.prt / J1_Servo_Bracket.prt
03_Arm\J1_Rotating_Platform.prt / J2_Servo_Mount.prt / J2_Bracket.prt / Upper_Arm.prt / J3_Bracket.prt / Forearm.prt
04_Gripper\Gripper_Base.prt / Left_Finger.prt / Right_Finger.prt
05_Assembly\Robot_Arm_Assembly.prt
05_Assembly\Robot_Arm_Assembly_Final.prt（本次新建的完整装配文件）

运动链
J1：绕 Z 旋转（0,0），SG90 竖装，舵盘带动平台
J2：水平 Y 轴俯仰，轴心 (0,0,70)，80 mm 上臂
J3：水平 Y 轴俯仰，轴心 (80,0,70)，80 mm 前臂
G1：第四只 SG90 竖装于 Gripper_Base，双指夹爪，开口约 16 mm
末端参考点：(160,0,70)

关键接口
- Base_Plate：100×100×5，4×M3 @40×40。
- J1 支架/平台：沿用上一轮优化件；平台 60×60×5，4×M3 @40×40。
- J2_Servo_Mount：56×56×5 四点安装环，中心 Ø34 避空平台凸台/舵盘，不再做第二块完整 60×60 底板；J2 轴线 Z=70。
- J2_Bracket：44×30×5，4×M2 接长条舵盘，4×M3 接上臂。
- Upper_Arm：80×26×8，带减重孔；末端 J3 法兰 4×M3。
- J3_Bracket：39×40.4×20，SG90 卧装腔；M3 法兰接上臂，2×M2 侧夹耳片。
- Forearm：100×26×8（含 20 mm 后端安装段，有效 J3→末端 80），4×M2 接 J3 舵盘，4×M3 接夹爪座。
- Gripper_Base：52×36×37；第四只 SG90 从底部装入，2×M2 上压耳片；左指固定、右指滑动，舵盘销进入右指长槽。

硬件建议
M3×16×4 底板→J1 支架；M3×12×4 平台→J2 座；M3×12×4 J2_Bracket→上臂；M3×16×4 J3_Bracket→上臂；M3×16×4 夹爪座→前臂；M3×12×2 左指→夹爪台面。
M2×8×2 J1 耳、×2 J2 耳、×2 J3 侧夹、×2 J4 压耳；M2×8×4 平台→舵盘、×4 J2_Bracket→舵盘、×4 前臂→J3 舵盘；各舵盘中心 M2 自攻；J4 舵盘销/顶丝。
M2 方形螺母用于 J1/J2 耳座；M3 建议热熔铜螺母或自攻。

打印
PETG 或 PLA+；0.4 喷嘴，0.2 层高，3 圈壁，25% 填充。J1 支架、J3 座、夹爪座需要少量支撑；M2/M3 孔打印后清理，先试装舵机。

检查
- 13 个零件均为单一实体，NX 实体一致性 0 错误。
- STL 网格全部 watertight；0.45 mm 体素干涉检查 0 重叠。
- 完整装配 19 个组件；J2/J3 轴平行，J1/J2/J3 轴线按上表。
- 这是静态装配验证；J2/J3 转动范围、舵机力矩和线缆走向还需运动仿真确认。

注意
1) J2_Servo_Mount 是四点安装环，中心 Ø34 让开平台凸台和舵盘，符合“不要重复 60×60 底板”的方向。
2) 第四只舵机由 2×M2 从上往下压住耳片；J3 舵机由 2×M2 侧夹。
3) 原始 00–05 旧文件在备份目录中；当前标准文件名已替换为最终版。
4) 详细说明见 Robot_Arm_3DOF_Design_Notes.pdf。
