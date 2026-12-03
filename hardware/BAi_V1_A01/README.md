# BAi V1 · Bat Knob 主板 · A01

**29.30 × 37.60 mm，双层、1.60 mm FR-4，正面装配。** 使用 KiCad 10.0.6 打开 `BAi_V1_A01.kicad_pro`。工程目录内提供可编辑原理图、PCB、自定义符号与封装，以及 3D 模型。制造文件基于同一版已铺铜的 PCB。KiCad ERC、DRC 和原理图／PCB 一致性检查均通过，0 错误、0 警告、0 未连焊盘，未设置项目级排除项。报告位于 `checks/`。

## 打样与装配

| 用途 | 文件 |
|---|---|
| 裸板制板 | `manufacturing/fabrication/`。7 个 Gerber 层、PTH／NPTH Excellon 钻孔、Gerber job 和 IPC-D-356 电测网表 |
| 载板贴片 | `manufacturing/assembly/`。BOM、顶面贴片坐标、F.Paste 钢网、装配图和引脚表 |
| XIAO 上板 | `Placement_Module_U1.csv` 给出 U1 中心与朝向。主钢网和载板贴片坐标覆盖 11 个器件，U1 用独立的模块后装工序 |
| 外壳建模 | `BAi_V1_A01-Outline.dxf` 为板边轮廓。机械 STEP 含 PCB、XIAO、开关及有可用模型的器件。J1 在 STEP 和 3D 预览中以焊盘位置表示，外壳按下方 J1 尺寸留位 |
| 图纸预览 | `preview/` 内有原理图、顶／底层布局和 KiCad 3D 渲染 |

裸板可按 1 oz 外层铜、ENIG、双面阻焊、双面盖油过孔报价。最小走线／净距 0.20 / 0.20 mm，普通过孔 0.60 / 0.30 mm。钻孔文件另含两个 Ø2.20 mm 安装孔与两个开关定位孔。Gerber、钻孔、贴片坐标使用同一制造原点，顶视左上包络角为 (0, 0)，X 向右，制造 Y 向上。下文的结构定位按更便于读图的 Y 向下标注。

**U1 为 Seeed 102010469，无预焊排针、非 Plus 的 Sense。** 载板先回流 U2 及普通 SMT。后装 U1 的 14 个侧边焊盘和 6 个背面焊盘，其中 BAT+/GND 位于模块底部。交给装配方确定二次焊接温度、点膏量及工艺。背面焊盘需实际焊接，单独补侧边焊缝无法接通 BAT+ 和 SWD。优先查模块实物背面焊盘及 USB 壳固定脚突出量，做干装，校正共面性。可用 X 光或装后电测检查隐藏焊点。U1 USB 朝板上沿。U2 顶视 Pin 1 在左上方，对准板上白色三角标记。ST 参考图中的底视图须镜像理解。U2 的 10、11 两脚保留等尺寸焊盘和钢网开口，焊接后电气悬空。[Seeed 载板封装](https://github.com/Seeed-Studio/OPL_Kicad_Library/blob/master/Seeed%20Studio%20XIAO%20Series%20Library/XIAO-nRF52840-SMD.kicad_mod) · [ST DS14623 §3、§7、§19](https://www.st.com/resource/en/datasheet/lsm6dsv320x.pdf) · [ST TN0018 §3.7–3.12](https://www.st.com/resource/en/technical_note/tn0018-surface-mounting-guidelines-for-mems-sensors--in-an-lga-package--stmicroelectronics.pdf)

U2 依 ST LGA-14L 建封装，3.00 mm 横向 × 2.50 mm 纵向，厚 0.83 mm，节距 0.50 mm。焊盘为 0.575 × 0.30 mm，SMD 铜为非阻焊定义，单边开窗 0.04 mm，最小相邻阻焊桥约 0.12 mm。外扇出过孔位于封装外，封装内部无穿越信号、无过孔，底铜层承载地参考。装配时保持 14 个焊点的锡量一致，钢网厚度由板厂结合 0402 与 LGA 选定，可从 100 µm 协商。量产前可核对器件卷盘标签的完整 MPN；按 Pin 1 圆点定向。[ST 封装图、卷带图](https://www.st.com/resource/en/datasheet/lsm6dsv320x.pdf) · [STEVAL-MKI251A 原理图](https://www.st.com/resource/en/schematic_pack/steval-mki251a-schematic.pdf)

## 电池与 USB 电源路径

`J1.1 BAT+ → F1 PPTC → SW1 公共端 2 → 端 1 → U1 BAT+`。J1.2 与 U1 BAT− 接系统地。J1 为侧插 JST PH 2.0 mm，1 脚正、2 脚负，实际线束用万用表核对极性。使用有过充、过放及短路保护的单节 **3.7 V 标称、4.20 V 充电规格** LiPo，电芯资料须允许至少 50 mA 标称充电并容纳电流公差。容量和外形随外壳确定。F1 为 0.35 A 保持电流的自恢复保护，D1 为电池入口 ESD，D2 为 USB VBUS ESD。USB D+/D− 均在 U1 模块内，载板没有对这对信号并联器件。电池保护板、正确极性和机械限位由电池／线束方案落实。[Seeed 原理图第 3 页](https://files.seeedstudio.com/wiki/XIAO-BLE/Seeed_Studio_XIAO_nRF52840_PDF.pdf) · [TI BQ25101](https://www.ti.com/lit/ds/symlink/bq25101.pdf) · [JST PH](https://www.jst-mfg.com/product/pdf/eng/ePH.pdf) · [TI VBUS TVS](https://www.ti.com/product/TPD1E10B06)

| USB 5 V | SW1 | 系统行为 |
|---|---|---|
| 拔掉 | BAT 断开，2–3 | 电池隔离，主板无输入电源 |
| 拔掉 | BAT 接通，1–2 | 电池经模块上的 P-MOS 和 LDO 供电 |
| 接入 | BAT 断开，2–3 | USB 经模块上的肖特基和 LDO 供电，可烧录。电池断开 |
| 接入 | BAT 接通，1–2 | 正常 5 V USB 优先向 LDO 供电，BQ25101 同时给电池充电 |

XIAO 通过 VBUS 控制电池侧 P-MOS，板上 BQ25101 接电池支路，SGM2040 提供 3.3 V 标称输出。电池电压低到接近 3.3 V 时，3V3 会随电池端电压和负载下降。把模块版次、充电终止、低电量下 Flash 写入余量与 USB 热插拔掉电情况列入首板验收。固件默认保持 P0.13 高阻无上下拉，选约 50 mA。拉低会切到约 100 mA。Seeed 电路用固定 10 kΩ 连接充电芯片 TS，电芯温度由产品装配和使用条件管理。读电池 ADC 时使用 P0.14 下拉使能，遵循 Seeed 的充电期要求，避免 P0.14 驱高。录制中断开 SW1 会立即断电，录制结束并写盘后再断开。[Seeed 充电电流与电池读取说明](https://wiki.seeedstudio.com/XIAO_BLE/) · [SGM2040](https://www.sg-micro.com/product/SGM2040) · [P25Q16H 供电](https://files.seeedstudio.com/wiki/github_weiruanexample/Flash_P25Q16H-UXH-IR_Datasheet.pdf)

公开参考图曾把 U7 Flash 标为 DNP，而 Seeed 的 Sense 产品资料列明 2 MB 板载 Flash。V1 采购与组装应使用与已通过 QSPI 测试的模块一致的 Sense 料号与批次，来料核对模块标识，保留原型验证时的 JEDEC ID 作对照。[Seeed 产品页](https://www.seeedstudio.com/Seeed-XIAO-BLE-Sense-nRF52840-p-5253.html) · [Seeed 参考图](https://files.seeedstudio.com/wiki/XIAO-BLE/Seeed_Studio_XIAO_nRF52840_PDF.pdf)

## IMU 接口与数据通道

U1 D4/P0.04 → SDA，D5/P0.05 → SCL，D2/P0.28 ← INT1。外部 I²C 为 **7 位地址 0x6A**，寄存器 0x0F 的 WHO_AM_I 预期读回 0x73。TA0、SDx、SCx 接地，CS 接 VDDIO 所用的 3V3_SYS。XIAO 板载 LSM6DS3TR-C 使用独立的内部 I²C 控制线路。保留两只 4.7 kΩ 上拉，正常 3.3 V 时每路约 0.7 mA 下拉电流。以 400 kHz 使用时，首板在 TP5/TP6 看上升沿，4.7 kΩ 对应约 75 pF 的 300 ns 上升时间预算。INT1 默认使用芯片推挽方式，配置为开漏时需要另安排上拉。TP8–12 位于背面，提供 SWDIO、SWCLK、RST、GND、VTREF；调试器使用目标板电压作为电平参考。[Seeed 外部引脚及内部原理图](https://wiki.seeedstudio.com/XIAO_BLE/) · [ST DS14623 §4–5、§7](https://www.st.com/resource/en/datasheet/lsm6dsv320x.pdf)

VDD 和 VDDIO 分别接去耦 C2/C1，二者共用标称 3.3 V。VDD 工作范围 1.71–3.6 V，VDDIO 在 I²C 模式为 1.62–3.6 V。加速度两路都经同一个主机 I²C 访问。Low-g 可配置 ±2/4/8/16 g，high-g 可配置 ±32/64/128/256/320 g，陀螺仪可配到 ±4000 dps。High-g 由 `CTRL1_XL_HG (0x4E)` 配置。直接读取需使能 `XL_HG_REGOUT_EN`，读 0x34–0x39。FIFO 采集需置位 `COUNTER_BDR_REG1.XL_HG_BATCH_EN` 并按标签解码。沿用旧的 12 字节 low-g 加陀螺仪读法时，记录只覆盖这两路。首板固件需保留各通道量程、量化系数与样本标签，记录丢样和削顶情况。[ST DS14623 表 3、§9.53](https://www.st.com/resource/en/datasheet/lsm6dsv320x.pdf) · [ST AN6119 §9](https://www.st.com/resource/en/application_note/DM01076787.pdf)

## Bat Knob 装配尺寸与开放项

| 顶视坐标，左上起算，单位 mm | 位置与要求 |
|---|---|
| H1 (25.55, 7.70)，H2 (3.15, 33.10) | Ø2.20 NPTH，中心距约 33.87 mm。铜避让区直径约 4.30 mm。装配用 M2 支柱并控制螺钉长度 |
| USB-C 中心 x≈13.49，朝 y<0 | 参考模型端面略越过板边，外壳须给插头壳和应力缓冲段留空间，也给模块 Reset 按钮留可达路径 |
| SW1 (25.25, 26.35)，朝 +X 操作 | 外壳要给拨杆的两档行程留空间。A01 丝印标 BAT，外壳 ON/OFF 档位以测得的 1–2 导通位置为准 |
| J1 (18.00, 32.00)，朝 +Y 出线 | 壳体宽约 7.9 mm、离板高约 5.5 mm，端面在 y≈36.4。给 PHR-2 插头与导线弯折留空间 |
| U2 (9.00, 26.70) | Pin 1 左上。板上 +X 向右、+Y 向下、按右手系 +Z 入板。这是载板装配坐标，传感器原生轴按 ST 图 5 与静置翻转数据映射 |
| 天线禁铜 x=7.30–18.50、y=17.85–22.10 | 依据 Seeed 参考 PCB 的天线位置布置两层禁铜、过孔、走线与焊盘。一阶原型保留此区上下无金属，锂电池铝塑袋、螺丝、球棒金属和线束避开此区，外壳在该方向用塑料 |

板框来自首版紧凑载板的假定尺寸，尚无实物 Bat Knob 内腔尺寸。外壳设计应以 DXF 和本表核对板、开关、插头、螺柱和电池叠厚。电池、板与线束分别固定和消除窜动，MEMS 附近避免壳体硬压和螺柱应力。首板装壳后验证 BLE 距离、采样零偏、实挥冲击及电池／模块焊点机械固定。充电温度、低电量边界和 ESD 等级仍需实测。此前已通过的 QSPI、BLE 和 IMU→RAM→Flash→BLE 用作本版设计输入。[Seeed 硬件资源](https://wiki.seeedstudio.com/XIAO_BLE/#resources) · [ST MEMS 装配说明](https://www.st.com/resource/en/technical_note/tn0018-surface-mounting-guidelines-for-mems-sensors--in-an-lga-package--stmicroelectronics.pdf)

## 库来源

`BAi.pretty/XIAO_nRF52840_Sense_SMT.kicad_mod` 派生自 [Seeed Studio OPL XIAO-nRF52840-SMD](https://github.com/Seeed-Studio/OPL_Kicad_Library/blob/master/Seeed%20Studio%20XIAO%20Series%20Library/XIAO-nRF52840-SMD.kicad_mod)，按 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 提供此派生封装。修改了原点、背部焊盘几何、钢网设置、丝印与 3D 姿态，去掉未使用的 NFC 焊盘。XIAO STEP 来自 Seeed Wiki。LGA、探针焊盘、开关封装及通用 LGA STEP 使用或改自 [KiCad 库](https://www.kicad.org/libraries/license/)；其原项目许可证保留。相对路径 `${KIPRJMOD}` 用于工程内的自定义库和模型。
