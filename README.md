# BAi · Baseball Hitting AI Coach

面向棒球挥棒训练的多模态分析项目：结合视频中的动作信息与安装在球棒 Bat Knob 内的惯性传感器数据，逐步建立从采集、处理到训练反馈的完整流程。

当前仓库包含 **Python 视频处理基础模块**和 **BAi V1 A01 硬件工程**。两部分采用同一仓库管理，视频与 IMU 的时间同步、融合分析及训练反馈属于后续开发内容。

## 当前进度

| 模块 | 已有内容 | 当前边界 |
|---|---|---|
| 视频信息读取 | FPS、帧数、分辨率、估算时长；命令行导出 JSON | `analyze_video()` 当前仅组织视频元数据 |
| 视频帧处理 | 单帧读取、逐帧流式解码、每 N 帧采样；帧索引与时间戳 | 已提供 Python API，尚未接入命令行分析流程 |
| 视觉分析 | 已建立视频输入与结果序列化基础 | 尚未实现人体姿态、球棒检测、挥棒阶段识别或动作评分 |
| 采集链路 | 项目原型已完成 QSPI Flash、BLE→手机、IMU→RAM→Flash→BLE 三项验证 | 依据前期原型验证记录；本仓库尚未包含对应固件和手机接收端 |
| 自定义 PCB | V1 A01 可编辑 KiCad 工程、BOM、制造输出、检查记录和阅读指南 | 首板实物装配、供电、装壳无线与冲击验证待完成 |
| 多模态融合 | 已确定视频 + 球棒 IMU 的项目方向 | 尚未实现统一数据格式、时间对齐、融合指标和训练建议 |

## 快速开始：视频模块

需要 **Python 3.12** 和 **uv**。依赖版本由 `uv.lock` 固定；OpenCV 负责视频读取，pytest 用于现有测试。

```bash
git clone https://github.com/JacobTang-handsome/baseball-hitting-AI-Coach.git
cd baseball-hitting-AI-Coach
uv sync --locked
```

仓库为私有时，克隆需要具有访问权限的 GitHub 账号。安装完成后，在仓库根目录运行：

```bash
uv run baseball-ai data/samples/swing.mov --output data/outputs/analysis.json
```

也可将视频路径替换为自己的文件。省略 `--output` 时，默认写入 `data/outputs/analysis.json`；输出目录会自动创建。运行生成的数据位于 Git 忽略目录中。

JSON 字段如下：

| 字段 | 含义 |
|---|---|
| `source_video` | 输入视频路径 |
| `metadata.fps` | 解码器报告的帧率 |
| `metadata.frame_count` | 解码器报告的总帧数 |
| `metadata.width` / `metadata.height` | 图像宽、高，单位为像素 |
| `metadata.duration_seconds` | 根据帧数 / FPS 估算的时长 |
| `status` | 当前服务的完成状态；成功时为 `success` |

这里的 `success` 表示视频元数据读取和结果构造成功，尚不代表已完成挥棒动作分析。

### 在 Python 中抽帧

以下示例以流式方式读取视频，每 10 帧保留一帧，并打印前 5 个采样帧的信息。在仓库根目录执行：

```bash
uv run python - <<'PY'
from itertools import islice
from pathlib import Path

from baseball_ai.video.frames import iter_video_frames
from baseball_ai.video.sampling import sample_every_n_frames

frames = iter_video_frames(Path("data/samples/swing.mov"))
try:
    sampled = sample_every_n_frames(frames, step=10)
    for frame in islice(sampled, 5):
        print(frame.index, frame.timestamp_seconds, frame.image.shape)
finally:
    frames.close()
PY
```

`VideoFrame` 包含从 0 开始的 `index`、`timestamp_seconds` 和 OpenCV 的 BGR 图像数组。间隔采样按 `index % step == 0` 选择帧，`step` 必须为正整数。时间戳目前按 `index / fps` 计算；可变帧率视频和未来的 IMU 同步需要更精确的时间处理。

需要随机读取某一帧时，使用 `baseball_ai.video.frame_extractor.extract_frame(video_path, frame_index)`。当前抽帧 API 返回内存中的图像，不会自动保存图片。

### 运行测试

```bash
uv run pytest
```

现有测试覆盖元数据结构、正常与异常视频读取、连续帧索引、递增时间戳及间隔采样。涉及真实视频的测试使用仓库中的 `data/samples/swing.mov`。

2026-12-03 按锁定依赖验证：**9 项测试通过**，上面的命令行 JSON 导出及抽帧示例运行成功。

## BAi V1 A01 硬件

第一版采用 **Seeed Studio XIAO nRF52840 Sense + 裸 LSM6DSV320XTR 高量程 IMU**，面向紧凑 Bat Knob 采集原型。PCB 尺寸为 **29.30 × 37.60 mm**，双层、厚 **1.60 mm**。

![BAi V1 A01 PCB 三维预览](hardware/BAi_V1_A01/preview/PCB-3D.png)

| 项目 | V1 A01 设计 |
|---|---|
| 主控与通信 | XIAO nRF52840 Sense，复用模块上的 MCU、BLE 天线和 USB-C |
| 本地存储 | 复用 XIAO 板载 QSPI Flash |
| 外部 IMU | LSM6DSV320XTR，I²C 7 位地址 `0x6A` |
| 主机接口 | D4 → SDA，D5 → SCL，D2 ← INT1 |
| 供电 | 单节、标称 3.7 V / 充电上限 4.20 V 的受保护 LiPo；复用 XIAO 充电与电源功能 |
| 装配与调试 | 电池连接、开关、保护与去耦、测试点、SWD、固定孔和天线 keepout |

### 工程与制造文件入口

| 内容 | 文件 |
|---|---|
| 硬件总览 | [hardware/README.md](hardware/README.md) |
| KiCad 工程（使用 KiCad 10.0.6） | [BAi_V1_A01.kicad_pro](hardware/BAi_V1_A01/BAi_V1_A01.kicad_pro) |
| 原理图、供电、引脚、装配与机械说明 | [A01 设计说明](hardware/BAi_V1_A01/README.md) |
| 原理图预览 | [Schematic.pdf](hardware/BAi_V1_A01/preview/Schematic.pdf) |
| BOM、贴片坐标和接口说明 | [manufacturing/assembly](hardware/BAi_V1_A01/manufacturing/assembly) |
| Gerber、钻孔与电测网表 | [manufacturing/fabrication](hardware/BAi_V1_A01/manufacturing/fabrication) |
| ERC / DRC 及制造文件检查记录 | [checks](hardware/BAi_V1_A01/checks) |
| PCB 阅读与学习指南 | [阅读指南](hardware/learning/BAi_V1_A01_PCB_阅读指南.md) |
| 完整工程与制板 ZIP | [V1 A01 下载目录](hardware/releases/BAi_V1_A01) |

硬件首版标签为 [`bai-hardware-v1-a01`](https://github.com/JacobTang-handsome/baseball-hitting-AI-Coach/tree/bai-hardware-v1-a01/hardware)。送厂文件应从同一版本取用，并向装配方提供 A01 设计说明。

随工程保存的 **2026-11-14** ERC / DRC 记录为零错误、零警告，原理图 / PCB 一致性及未连焊盘检查通过。这些结果描述 CAD 检查状态。首板仍需验证 XIAO 底部隐藏焊点、USB / 电池切换、低电量写入、充电温升，以及装壳后的 BLE 和挥棒冲击表现。PCB 外形基于首版原型假定，尚未按实物外壳内腔定型。

## 仓库结构

```text
.
├── src/baseball_ai/
│   ├── main.py                 # 命令行入口
│   ├── video/                  # 视频信息、帧读取与采样
│   └── analysis/               # 当前分析服务、结果结构与 JSON 保存
├── tests/                      # 视频模块测试
├── data/samples/swing.mov      # 示例视频
├── docs/decisions/ADR_001.md    # 使用单仓库的决策记录
├── hardware/
│   ├── BAi_V1_A01/             # 可编辑 CAD、库、预览和制造输出
│   ├── learning/               # 工程阅读指南
│   └── releases/BAi_V1_A01/    # 首版工程和制板归档包
├── pyproject.toml              # Python 包、依赖与命令入口
└── uv.lock                     # 依赖版本锁定
```

## 下一步

- **视频链路**：将抽帧接入分析服务，定义姿态 / 球棒检测的输入输出，再建立可验证的挥棒阶段与动作指标。
- **采集与硬件**：归档经过验证的固件、BLE 协议和通道配置；完成 A01 制造、装配与首板验收。
- **数据对齐**：定义视频、low-g / high-g 加速度和陀螺仪的统一记录格式，明确单位、坐标系、量程、时间基准与丢样标记。
- **融合与训练反馈**：在同步采集数据上验证指标，再形成可解释的训练建议；每项指标需要记录计算方法和误差边界。

## 来源与许可

硬件工程中的第三方封装、模型来源及许可见 [A01 库来源](hardware/BAi_V1_A01/README.md#库来源)。仓库当前未声明统一的项目许可证；第三方资料遵循其各自许可证。
