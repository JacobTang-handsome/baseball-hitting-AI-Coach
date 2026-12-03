# 用 BAi V1 A01 学会读一套 PCB 工程

把这块板想成 ECE 实验台上的一套接线，做成了可以重复制造和装配的实物。**原理图说明谁接谁，PCB 说明在哪里接，制造文件告诉工厂怎么做。**

第一次可以花 **45 分钟**。用 5 分钟认零件，15 分钟读原理图，15 分钟在 KiCad 追 SDA，最后 10 分钟对照制造文件。以下都以 BAi V1 A01 为例。

## 1. 先认板上的器件

对照 [3D 预览](../BAi_V1_A01/preview/PCB-3D.png) 和 [单页原理图](../BAi_V1_A01/preview/Schematic.pdf)。U1、U2、R1 叫 **位号（reference designator）**，同一个位号可以在原理图、PCB、BOM 和装配图里找到。

| 在图上找 | 它做什么 |
|---|---|
| U1 · XIAO nRF52840 Sense | 已做好的模块，内部有 MCU、USB-C、BLE、Flash 和电源电路。载板原理图把它画成一个带引脚的方框 |
| U2 · LSM6DSV320XTR | 外置惯性传感器，直接焊在载板上。I²C 把它接到 U1 |
| J1、F1、SW1 | 电池插座、可恢复保险丝、电池拨动开关。沿原理图左下角读过去 |
| R1/R2、C1/C2 | 两只 I²C 上拉电阻、两只靠近 U2 电源脚的去耦电容 |
| TP1–TP12、H1/H2 | TP 是测量／调试焊盘，H1/H2 是外壳固定孔 |

## 2. 用 ECE 的知识读原理图

### 从数字电平读 SDA 和 SCL

在原理图左上的 U1 找 D4，再到右上的 U2 找 SDA。两处短线都标为 `IMU_SDA`。**同一张原理图上同名的网络标签表示电气相连**，跨画面的长线可以省掉。用同样的方法找到 R1 和 TP5。

| 端点 | 在这条网上的作用 |
|---|---|
| U1 焊盘 5，模块名 D4，MCU 引脚 P0.04 | XIAO 的 SDA |
| U2 焊盘 14 | 外置 IMU 的 SDA |
| R1 焊盘 2 | 上拉电阻的总线端。R1.1 接 `3V3_SYS` |
| TP5 | 示波器或逻辑分析仪的探点 |

用 **ECE2050** 里的数字电平视角看，I²C 的 **开漏（open-drain）** 输出能拉低线路。设备释放线路后，由 R1 把 SDA 拉高。用 **ECE2810** 的实验测量视角看，拉低时通过 4.7 kΩ 的电流约为 3.3 V ÷ 4.7 kΩ ≈ 0.70 mA。释放后，R1 给总线的寄生电容充电，所以示波器看到的上升沿有斜率。SCL 的 R2 同理。INT1 则是 U2 通知 U1 的独立信号。 [ST DS14623 §5.1、§7.1](https://www.st.com/resource/en/datasheet/lsm6dsv320x.pdf)

顺手区分四个经常混淆的名字。**D4** 是 XIAO 的引脚名。CS 接高、TA0 接地后，外置器件用 **7 位地址 `0x6A`**。固件对它读 **寄存器 `0x0F`**，预期得到 **识别值 `0x73`**。切换 low-g 或 high-g 采集要设置相应寄存器，两路都经这条 I²C 总线访问。 [ST DS14623 §5.1、WHO_AM_I 和 CTRL1_XL_HG](https://www.st.com/resource/en/datasheet/lsm6dsv320x.pdf)

### 从电流回路读电源和去耦

在图上走一遍 **J1.1 → F1 → SW1.2 → SW1.1 → U1 的 BAT+**，结合 J1.2 和 U1 的 GND 补全电流回路。SW1 控制电池支路。断开电池而 USB 插入时，U1 还能由 USB 供电，U2 仍然从 U1 的 `3V3_SYS` 取电。USB 电压看 TP1，系统电压用 TP3 对 TP4 测。理解 U1 内部切换时，翻到 Seeed 原理图第 3 页的 `Battery charge` 和 `System 3.3V`。 [A01 电源状态表](../BAi_V1_A01/README.md#电池与-usb-电源路径) · [Seeed 原理图](https://files.seeedstudio.com/wiki/XIAO-BLE/Seeed_Studio_XIAO_nRF52840_PDF.pdf)

U2 的 **VDD 供内部电路，VDDIO 供接口电路**。A01 共用同一条 3.3 V 供电，分别用 C2、C1 做局部去耦。原理图能告诉你电容接在哪个网络。看到 PCB 后，还要观察它靠近哪个电源脚，以及回到地的路径。走线越长，寄生电感越可能影响高频瞬态下的去耦效果。C3 提供传感器周围的额外局部储能。 [ST DS14623 §7.1](https://www.st.com/resource/en/datasheet/lsm6dsv320x.pdf)

## 3. 在 KiCad 追出真实走线

1. 打开 [KiCad 工程](../BAi_V1_A01/BAi_V1_A01.kicad_pro)，从项目管理器进入原理图和 PCB 编辑器。想移动元件练手时，用一份单独解压的工程副本。
2. 在 PCB 编辑器右侧 **外观 → 网络（Appearance → Nets）** 里找到 `IMU_SDA` 或 `/IMU_SDA`，右键 **高亮（Highlight）**。分别开关 `F.Cu`、`B.Cu`，观察顶层、底层各画了哪一段。 [KiCad 网络高亮操作](https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html#net-highlighting)
3. 从 U1.5 顺着板左侧走到 U2.14，中途找出 **3 个过孔**，并指出 TP5 与 R1.2 在哪里接入。图中橙色是顶层，蓝色是底层。两层均从正面投影，便于对齐。

![从 A01 PCB 提取的 SDA 顶层、底层与过孔](BAi_A01_SDA_走线.png)

**符号（symbol）** 提供引脚名称和编号，**封装（footprint）** 定义实物焊盘的位置和形状，**3D 模型** 用来核对高度与外壳。放大 U2，找 Pin 1 三角、0.50 mm 节距和 14 个焊盘，再看 ST 的顶视和底视图。A01 的 U2.10 和 U2.11 有焊盘并要焊接，电气上按模式要求悬空。 [ST DS14623 §7.1 和 §19](https://www.st.com/resource/en/datasheet/lsm6dsv320x.pdf)

把 SDA 取消高亮，再找两层的 GND 铺铜、天线下的双层禁铜区（keepout）、H1/H2 非镀通孔（NPTH）。信号过孔的孔壁镀铜来跨层连接，安装孔主要用于固定。3D 预览可核对 USB 开口朝向，J1 电池座的壳体空间要用装配说明里的尺寸。 [A01 机械与天线约束](../BAi_V1_A01/README.md#bat-knob-装配尺寸与开放项)

## 4. 文件地图与制造顺序

**设计顺序**可以沿着文件倒推。先查供应商资料确定引脚、供电和封装，再画原理图并跑 ERC。把每个符号配上正确的 PCB 封装，用 **从原理图更新 PCB（Update PCB from Schematic）** 把元件和网络带入板编辑器。接着定板框、摆件、布线和铺铜，跑 DRC 后导出制造文件。每次改版后，从更新过的源文件重出受影响的图层和坐标。 [KiCad 入门流程](https://docs.kicad.org/10.0/en/getting_started_in_kicad/getting_started_in_kicad.html)

| 文件 | 谁用、用来做什么 |
|---|---|
| `.kicad_pro` | KiCad 工程入口，保存项目配置和设计规则 |
| `.kicad_sch` | 原理图源文件，编辑符号、引脚和网络 |
| `.kicad_pcb` | PCB 源文件，编辑板框、位置、铜线、过孔、铺铜和禁布区 |
| `BAi.kicad_sym`、`BAi.pretty/*.kicad_mod`、两个 `*-lib-table` | 自定义符号库、封装文件、库表。复制工程时一起带走 |
| `.kicad_prl`、`~*.lck`（如出现） | KiCad 自动生成的个人查看设置和打开状态标记 |
| `preview/` 的 PDF、PNG、SVG | 给人读图和评审。PDF 用来查接线，PNG/SVG 用来定位 |
| `F_Cu.gtl / B_Cu.gbl` | 裸板厂制作顶／底铜，包含铜线、铜盘、铜面 |
| `F_Mask.gts / B_Mask.gbs` | 裸板厂制作阻焊层，焊盘或探点处留开窗 |
| `F_Silkscreen.gto / B_Silkscreen.gbo` | 裸板厂印正反面丝印，比如 SDA 标签、位号和方向标记 |
| `Edge_Cuts.gm1`、两份 `.drl` | 板厂成型和钻孔。PTH 指镀通孔，NPTH 指非镀通孔 |
| `.gbrjob`、`.ipc` | 板厂核对制造文件和图层属性。后者是 IPC-D-356 电测网表 |
| `BOM.csv` | 采购和贴片厂备料，给出位号、制造商料号、数量和装配工序 |
| `Placement_Carrier_Top.csv`、`Assembly_Top.svg` | 贴片坐标给机器零件的位置、旋转和板面。装配图给人核对位号和朝向 |
| `BAi_V1_A01-Carrier_Stencil.gtp` | 钢网的锡膏开口。**Mask 开窗决定哪些铜露出来，Paste 开口决定哪些位置由钢网印锡膏** |
| `Placement_Module_U1.csv` | U1 单独后装的中心坐标与朝向。载板首道回流装 11 个器件，后装 U1 时还要焊接它底面的 BAT 和 SWD 焊盘 |
| `Interface_Pinout.csv` | 硬件和固件人员对照连线，查 D4、INT1 或 TP5 对应哪条网 |
| `models/*.step`、机械 `.step`、`.dxf` | 分别用于元件几何、装配几何和二维板边。外壳用这些约束开口、支柱和内部空间 |
| `ERC.rpt`、`DRC.rpt`、`Drill.rpt`、`Manufacturing_Verification.txt` | 分别记录电气规则、布板规则、钻孔统计和制造文件核对结果 |

**裸板 → 贴片 → 首次上电。** 裸板厂按 Gerber 和钻孔文件制作铜层、孔和板形。贴片厂用钢网印锡膏，从 BOM 取料，按坐标放件，再回流焊接。只做裸板时使用 [Gerber+Drill ZIP](../releases/BAi_V1_A01/BAi_V1_A01_Gerber_Drill.zip)。做组装板（PCBA）时，再给 BOM、贴片坐标、钢网和装配说明。 [KiCad 制造输出](https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html#fabrication-outputs)

**GerbView 练习。** 先载入板框和顶层铜，再叠加顶层阻焊与两份钻孔，看看孔和焊盘是否对齐。最后载入顶层钢网，比较 U2 和 U1。U2 对应钢网开口，U1 的铜焊盘出现在顶铜，锡膏由后装工序处理。

## 5. 规则检查与自测

**ERC** 看原理图上的引脚类型和连接，例如电源输入有无来源。**DRC** 看 PCB 上的几何与互连，例如铜间距和漏布的网络。开启 PCB／原理图一致性检查，还会核对两份设计源文件。A01 的 ERC 和 DRC 均为 **0 错误、0 警告**，0 未连焊盘。首板上电可先看 TP1、TP3 和 TP4 的供电，再观察 TP5/TP6 的波形和器件识别值。热插拔瞬态、隐藏焊点质量、装壳后的 BLE 和挥棒冲击也需要实物验证。 [A01 ERC](../BAi_V1_A01/checks/ERC.rpt) · [A01 DRC](../BAi_V1_A01/checks/DRC.rpt) · [KiCad ERC](https://docs.kicad.org/10.0/en/eeschema/eeschema.html#electrical-rules-checking)

1. 不看图，写出 SDA 的四个端点。示波器的探针和地夹各接哪里？
2. 只插 USB，SW1 断开。TP1 和 TP3 分别是多少伏？如果 J1 已插电池，此时会充电吗？
3. 只移动 TP5，要改哪份源文件，重跑什么检查？若把 TP5 改接 SCL，应该从哪里开始？

**核对答案。** ① U1.5、U2.14、R1.2、TP5。探针接 TP5，地夹接 TP4。② TP1 约 5 V，TP3 约 3.3 V，电池支路断开。③ 移位置在 PCB 编辑器调整焊盘位置和铜线，更新铺铜，跑 DRC，重新导出受影响的制造文件。改接 SCL 时，先改原理图并跑 ERC，再同步到 PCB、改线并跑 DRC。
