# BAi 硬件

BAi V1 A01 是 Bat Knob 采集主板的第一版设计，基于 XIAO nRF52840 Sense、LSM6DSV320XTR、板载 QSPI Flash 和单节 LiPo。板框为 29.30 × 37.60 mm，双层、1.60 mm。

| 内容 | 入口 |
|---|---|
| KiCad 工程 | [BAi_V1_A01.kicad_pro](BAi_V1_A01/BAi_V1_A01.kicad_pro) |
| 设计、供电、封装与装配说明 | [A01 README](BAi_V1_A01/README.md) |
| 原理图 | [PDF](BAi_V1_A01/preview/Schematic.pdf) |
| 制造文件与 BOM | [manufacturing](BAi_V1_A01/manufacturing) |
| ERC、DRC 和制造文件核对记录 | [checks](BAi_V1_A01/checks) |
| 学习指南 | [PCB 阅读指南](learning/BAi_V1_A01_PCB_阅读指南.md) |
| 制板下载包 | [Gerber 和钻孔 ZIP](releases/BAi_V1_A01/BAi_V1_A01_Gerber_Drill.zip) |
| 完整工程下载包 | [KiCad 和制造 ZIP](releases/BAi_V1_A01/BAi_V1_A01_KiCad_and_Manufacturing.zip) |

![BAi V1 A01 预览](BAi_V1_A01/preview/PCB-3D.png)

设计文件和检查报告生成于 2026-11-14，阅读指南编写于 2026-11-16。本版于 2026-12-03 首次归档到本仓库，版本标签为 `bai-hardware-v1-a01`。既有 ERC、DRC 记录均为零错误、零警告，完整报告随工程保存。

首板采用 XIAO 后装工序，底面的电池和调试焊盘需要实际焊接。板框采用首版原型尺寸，Bat Knob 实物配合、充电温升、装壳后的 BLE 与挥棒冲击留待首板验证。JST 电池座在三维输出中通过焊盘标出位置，结构尺寸见 A01 装配说明。

载板通过 D4/D5 使用 I²C 0x6A，INT1 接 D2。电池开关接通时可运行及充电，USB 在开关两档均可供电。源文件版本是后续修改的起点，每次送厂使用同版导出的制造文件。

自定义库和模型的来源与许可证见 [A01 库来源](BAi_V1_A01/README.md#库来源)。
