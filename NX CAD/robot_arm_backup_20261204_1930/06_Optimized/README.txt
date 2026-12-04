J1 / J2 机械臂优化件（NX 2406，单位 mm）
原始文件未覆盖，本目录全部为 _OPT 版本。

文件
00_Assembly\SG90_Assembly_OPT.prt        SG90 + 长条舵盘装配
00_Assembly\J1_Station_Assembly_OPT.prt  完整 J1 站装配（含 J2 座和 J2 SG90）
01_Servo\SG90_OPT.prt                    按 TowerPro 官方 A–F 图重建的 SG90
01_Servo\SG90_Horn_OPT.prt               35×6 长条舵盘，Ø4.9 夹紧轮毂
02_Base\Base_Plate_OPT.prt               100×100×5 底板，R2
02_Base\J1_Servo_Bracket_OPT.prt         重做的 J1 竖装支架
03_Arm\J1_Rotating_Platform_OPT.prt      60×60 旋转平台
03_Arm\J2_Servo_Mount_OPT.prt            输出轴居中的 J2 座

关键基准（官方/来源冲突见 PDF 第 1 页）
SG90：B 22.7、D 12.2、C 27.1、A 30.3、E 32.3、F 17.1；耳孔 Ø2.2；
耳孔距官方未发布 → 28.0 名义，支架做 2.2×3.6 长槽 + 滑动方螺母，兼容约 27.2–28.8。
输出轴相对机身偏 +5.4；花键 21T / Ø4.8。
J2 轴：X=0，Y=0，Z=70；轴向 +Y；J1/J2 轴在平台中心相交。

硬件
4×M3×16 + M3 螺母/垫片（底板→支架）
4×M3×12 + M3 螺母/垫片（平台→J2 座）
4×M2×8 + 4×M2 方形螺母（J1/J2 舵机安装耳）
4×M2×8（平台→长条舵盘）
1×M2×5 自攻（舵盘中心）+ 1×M2×4 顶丝（舵盘夹紧）

注意
1. 舵盘采用 Ø4.9 过盈孔 + M2 顶丝，未直接打印 21T 内花键；这是为了 FDM 可打印性。
2. 不同批次/仿制 SG90 耳孔距、耳厚有差异；首件先试装舵机与耳座。
3. 原始 00–03 目录中的 .prt 全部保留，未覆盖。
4. 详细尺寸、装配顺序、检查结果和来源见 J1_Optimized_Design_Notes.pdf。
