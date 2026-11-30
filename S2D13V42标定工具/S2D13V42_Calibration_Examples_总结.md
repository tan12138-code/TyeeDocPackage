# S2D13V42 Calibration Examples 文档总结

| 项目 | 内容 |
| --- | --- |
| 文档名称 | S2D13V42 Calibration Examples |
| 文档编号 | XC7A-G-003-00.7 |
| 版本 | Rev. 0.7 |
| 发布日期 | 2025-08-07（首次发行 2023-03，2025-08 修订） |
| 作者 | DM; RC; DRH |
| 出品方 | Seiko Epson Corporation |
| 配套脚本包 | `S2D13V42_Calibration_Examples_v1.6`（脚本修订到 V1.6，2025-08-07） |
| 相关规格书 | S2D13V42 Hardware Functional Specification，文档号 XC7A-A-001-xx |

本文档给出用 **S2D13V42** 给 HUD（抬头显示）做图像校正的示例流程。随包 Python 脚本用来生成多项式畸变系数。文档明确说明：这些脚本只是示例，**不要用在量产环境**。

文档反馈邮箱：`vdc-documentation@ea.epson.com`。

---

## 1. 文档在讲什么

S2D13V42 用多项式系数做图像 warp（几何校正）。HUD 把画面投到挡风玻璃上后，从驾驶员视角看会有畸变。本包用两种办法算出能把画面“拉正”的多项式系数，再写进芯片寄存器。

两种方法：

1. **相机标定（推荐）**：在挡风玻璃上投影点阵图，从驾驶员位置拍照，用照片自动算出校正系数。精度更高。
2. **手动标定**：不用相机。操作员在现场用剪切、缩放、平移、枕形等变换一点点调画面。精度较低，适合无法拍照的场合。

两条路径最后都落到同一件事：生成 S2D13V42 多项式 warp 系数，并同时重算 **Output Line Delay**、水平/垂直 I/O Sync Delay。系数变了却不重算这些延迟，画面会顶部被裁、底部出花，或者整体不居中。

---

## 2. 运行环境

### 硬件

- Epson S2D13V42 ECC 评估板
- Total Phase Aardvark I2C/SPI 适配器（配置成 SPI 模式）
- Windows PC，或 Raspberry Pi 3B 及更新型号

### 软件

- Windows 或 Raspberry Pi OS
- Total Phase Aardvark API（已验证可用版本 v5.60）  
  下载：https://www.totalphase.com/products/aardvark-software-api/
- Python 3.9.7 或更高
- Python 模块：`numpy`、`cv2`（OpenCV），用 pip 或 conda 安装

脚本通过 Aardvark SPI 适配器跟评估板通信。安装 API 后，把 `aardvark_py.py` 以及 `aardvark.dll`（Windows）或 `aardvark.so`（树莓派）拷到脚本同一目录。

### 术语

| 术语 | 含义 |
| --- | --- |
| Baseline | 用来初始化 S2D13V42 的初始寄存器序列 |
| Calibration Image | 带点阵的源图，用于标定 |
| Calibration Photo | 从驾驶员视角拍摄的 HUD 画面照片 |
| IDR | Input Display Region，输入显示区域 |
| ODR | Output Display Region，输出显示区域。经反射镜投到挡风玻璃上的那一块；其余区域到不了驾驶员眼睛。芯片本身不支持 ODR，脚本用 `baseline_settings.ini` 里的 ODR 参数来模拟 |
| Forward Map | 由标定照片生成的前向映射表，描述点从源图到实拍位置的对应关系 |
| Output Line Delay | 输出行延迟。芯片用行缓冲工作，这个值算错，输出就会异常 |

---

## 3. 方法一：相机标定

### 3.1 步骤

配置芯片让它能出图的细节不在本文范围内，见硬件功能规格书 XC7A-A-001-xx。标定本身分五步：

1. **准备设置**  
   按目标硬件改 `baseline_settings.ini`。里面的值必须和初始化 S2D13V42 时实际写入的寄存器一致。后面每一步都依赖这份文件是对的。

2. **生成标定图**  
   跑 `generate_calibration_image.py`，得到两张图：一张有点、一张无点。同时生成显示这两张图时必须使用的多项式系数。  
   **注意**：换了新的多项式系数寄存器值后，必须重算 Output Line Delay 以及水平、垂直 I/O Sync Delay。

3. **拍两张标定照片**  
   用 S2D13V42 把标定图投到挡风玻璃上，从驾驶员视角各拍一张：有点的一张、无点的一张。无点照片用来在检点时扣掉背景亮度。

4. **生成 Forward Map**  
   跑 `generate_forward_map.py`。

5. **生成多项式系数**  
   跑 `generate_coefficients.py`。用新系数时同样要重算 Output Line Delay 和水平/垂直 I/O Sync Delay。

### 3.2 生成标定图

```text
py generate_calibration_image.py
```

脚本读 `baseline_settings.ini`，输出（示例分辨率 1024×576）：

- `cal1024x576_dots9x7x5.png`：带点阵的标定图（点阵规格写在文件名里，例如 9×7×5）
- `cal1024x576_nodots.png`：全黑无点图
- 多项式 warp 系数寄存器文件，用来把点对齐到 S2D13V42 的输出显示图像上

这些系数只保证点在**芯片输出画面**上对齐，还没有对齐到挡风玻璃上的实看效果。ODR 的尺寸和位置如果和 IDR 不同，系数会变。文档此处把芯片写成了 S1D13V42，按上下文应为 S2D13V42；并说明芯片不支持 ODR，由脚本按 ini 里的 ODR 设置模拟。

### 3.3 生成 Forward Map

```text
py generate_forward_map.py <withdots> [<nodots>] [debug]
```

| 参数 | 含义 |
| --- | --- |
| `withdots` | 有点的标定照片 |
| `nodots` | 无点照片，可选 |
| `debug` | 可选。额外生成诊断图，文件名以 `-debug.png` 结尾 |

示例（文档中提到亮度阈值 64 的用法，命令本身未把阈值写成参数）：

```text
py generate_forward_map.py with_dots.png without_dots.png
```

输出：`results/forward_map.csv`。

### 3.4 生成多项式系数

```text
py generate_coefficients.py <fmap>
```

示例：

```text
py generate_coefficients.py results/forward_map.csv
```

`baseline_settings.ini` 不正确时脚本无法工作。

对 **2 阶、3 阶、4 阶** 多项式各生成一套文件，后缀分别为 `_2ndOrder`、`_3rdOrder`、`_4thOrder`，都在 `results` 目录：

1. `coefficients_reg_values.csv`：寄存器格式，可直接用来初始化 S2D13V42
2. `coefficients.csv`：系数的实际数值
3. `coefficients_math.txt`：矩阵计算每一步的中间结果

脚本会做量程/错误检查，确认系数落在 S2D13V42 寄存器能表示的范围内。每个阶数打印一张检查表，`✓` 表示可写入，`X` 表示超范围。例如 4 阶系数里 B1 超范围时会显示：

```text
4th Order Coefficients -- Value Check
----------------------------------------------------------
A0  A1  A2  A3  A4  A5  A6  A7  A8  A9 A10 A11 A12 A13 A14
 ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓
B0  B1  B2  B3  B4  B5  B6  B7  B8  B9 B10 B11 B12 B13 B14
 ✓   X   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓   ✓

WARNING: Coefficient out of range!!!
```

这是 V1.6 / 文档 Rev. 0.7 新增的能力：支持 2/3/4 阶，并在生成阶段标出超范围系数。

---

## 4. 方法二：手动标定

不用相机。操作员选择变换类型（剪切 shear、缩放 scaling、平移 translation、枕形 pincushion 等），在该变换的最小和最大之间选一个百分比，脚本据此生成多项式系数。

多项式系数涉及大量矩阵运算，车载这类小内存设备上不适合现场算。所以拆成两段：

- `manual_calibration_setup.py`：在 PC 上跑一次（很慢），为每种变换的 min/max 预先算出系数文件。
- `manual_calibration.py`：在目标设备上跑。用预计算文件做线性插值，实时下发系数。

脚本演示的是 **软件变换（software transformations）**，没有演示芯片内建的硬件变换（旋转、缩放、斜切、平移）。内建变换只是软件变换的一个子集，而且软件变换可以控制施加顺序，硬件变换插进去后顺序不可控。文档建议：**不要同时使用芯片内建变换**。

### 4.1 步骤

1. **准备配置文件**（包内有可改的示例）

   | 文件 | 作用 |
   | --- | --- |
   | `baseline_init_sequence.csv` | 初始化 S2D13V42 的寄存器序列 |
   | `baseline_coefficients.csv` | 与初始化序列里同一套多项式系数，但是数值格式，不是寄存器格式 |
   | `baseline_settings.ini` | 便于脚本读取的参数。必须和 `baseline_init_sequence.csv` 里的寄存器值一致 |

   如果系数要从 forward map 来，先用 `generate_coefficients.py`（见 3.4 节）。

2. **建立手动标定数据**：跑 `manual_calibration_setup.py`。
3. **现场手动标定**：跑 `manual_calibration.py`。

### 4.2 预计算

```text
py manual_calibration_setup.py
```

为每种变换在 `results` 目录生成系数文件。耗时较长。

### 4.3 现场调整

```text
py manual_calibration.py
```

启动后显示变换列表。屏幕底部命令可以添加、编辑、重排、删除当前生效的变换。调整某个变换时：

- 按 Enter，直接输入新数值
- 输入 `+`，按一步增大
- 输入 `-`，按一步减小

每次调整都会实时更新 S2D13V42。

### 4.4 变换参数

**变换因子（-100% ~ 100%）**

百分比是该变换从最小形态到最大形态的位置。以 smile（微笑弯曲）为例：

- `-100%`：完全朝 frown（皱眉，即 smile 的最小方向）
- `0%`：不施加该变换
- 正百分比：朝 smile 方向推进

存在 `Settings` 类的 `transform_value[]` 里。

**变换顺序**

生成系数时按生效列表从上到下依次施加。顺序存在 `Settings.transform_order[]`。具体算法在 `manual_calibration.py` 的 `send_transforms()` 里 “Apply each transform” 一段。

**步进百分比**

`core_functions.py` 的 `step_percent[]` 决定按 `+` / `-` 时走多大一步。默认每步 1%。

**最大移动比例**

`max_percent_movement[]` 决定 min/max 变换能移动多远。例如 Horizontal Shear 因子为 10.0，表示上下边最多各移动画面宽度的 10%。宽度 800 像素时，顶行和底行最多各偏 80 像素。可按需要修改。

### 4.5 Output Line Delay（关键）

S2D13V42 工作时使用行缓冲，Output Line Delay 必须算对，否则输出不符合预期。

脚本对每种变换的极端情况（max 和 min）都算了 Output Line Delay。生成新系数时，系数和 Output Line Delay **一起做插值**。

Baseline 下发之后（`baseline_init_sequence.csv` 已写到硬件），合法的 Output Line Delay 范围由 baseline 系数对应的最大、最小 Output Line Delay 决定。手动调到很极端时，新的 Output Line Delay 可能跑出这个范围；这种系数如果直接写进去，输出会不正常。

Output Line Delay 寄存器**不能在线改**，在线改会破坏输出。脚本因此分两种情况：

| 条件 | 做法 | 画面表现 |
| --- | --- | --- |
| 新的 Output Line Delay 仍在 baseline 的最大/最小范围内 | 把系数写入另一块系数缓冲，再切换缓冲 | 快速、无缝 |
| 超出合法范围 | 必须重写 Output Line Delay。脚本做软复位，重发完整 baseline 初始化序列，再发新系数和新的 Output Line Delay，最后 trigger | 这段时间画面会黑一下，每次调整都会闪黑 |

补充限制：本示例假定只做软件变换。如果改了芯片内建的硬件变换（rotation、scale、skew、translation），Output Line Delay 的计算会受影响。改了 S2D13V42 的 Global Transform 或 Local Transform 时，必须同步修改 `core_functions.py` 里 `create_backward_map()` 使用的 `settings.gt` 和 `settings.lt`。

---

## 5. 两条流程对照

```text
相机标定（推荐，自动）
  改 baseline_settings.ini
    -> generate_calibration_image.py     点阵图 + 无点图 + 显示用系数
    -> 投影到挡风玻璃，驾驶员视角拍两张
    -> generate_forward_map.py           results/forward_map.csv
    -> generate_coefficients.py          2/3/4 阶系数 + 量程检查
    -> 重算 Output Line Delay 与 H/V I/O Sync Delay 后写入芯片

手动标定（无相机，精度较低）
  准备 baseline_init_sequence.csv
       baseline_coefficients.csv
       baseline_settings.ini
    -> manual_calibration_setup.py       各变换 min/max 系数（PC 上预计算，较慢）
    -> manual_calibration.py             文本界面插值，实时下发
    -> Output Line Delay 在范围内则切缓冲；超出则软复位重初始化
```

---

## 6. 使用时要注意的点

- 脚本是工程示例，不是量产代码。
- `baseline_settings.ini` 必须和实际初始化寄存器一致，否则 forward map 和系数都会错。
- 每次更换多项式系数，都要重算 Output Line Delay、水平 I/O Sync Delay、垂直 I/O Sync Delay。
- 优先用相机标定。手动标定是在无法拍照时的替代方案。
- 手动标定只用软件变换，不要再叠芯片内建的旋转/缩放/斜切/平移，否则变换顺序和 Output Line Delay 都不可控。
- 系数生成会检查 2/3/4 阶是否超出寄存器范围，出现 `X` 和 `WARNING: Coefficient out of range!!!` 时该阶系数不能直接烧进芯片。
- ODR 是挡风玻璃上真正能被看到的区域。脚本可以模拟 ODR 与 IDR 不一致的情况，芯片本身不提供 ODR。
- 评估板和开发工具只用于工程评估、演示和开发，不是成品设计。

---

## 7. 文档修订记录

| 版本 | 日期 | 变更 |
| --- | --- | --- |
| 0.7 | 2025-08-07 | 2.4 节：系数改为由 2/3/4 阶多项式生成；生成阶段增加错误/量程检查并标出超范围项；修正若干笔误 |
| 0.6 | 2023-11-16 | 手动标定改为文本界面，可调整生效变换列表的顺序 |
| 0.5 | 2023-09-07 | 全部脚本改为使用 `baseline_settings.ini`，大多数脚本参数减少；步骤顺序相应调整 |
| 0.4 | 2023-05-11 | 相机标定增加一步（第 4 步）；修正 2.2、2.4 节描述 |
| 0.3 | 2023-04-03 | 增加文档编号 |
| 0.2 | 2023-03-29 | 引言里把硬件/软件需求写清楚；讨论后调整标定步骤；格式与文字修订 |
| 0.1 | 2023-03-29 | 首版 |

脚本包 README 的对应修订（与文档 0.7 同期）：

- V1.6（2025-08-07）：系数生成支持 2/3/4 阶；增加量程检查，保证生成值能写入 S2D13V42 寄存器。
- V1.5（2023-11-17）：`manual_calibration.py` 增加文本界面以调整变换顺序；多数变换的 min/max 方向对调；生效变换列表改存到 `baseline_settings.ini`；OpenLDI Rx/Tx 格式改为 JEIDA。
- V1.4（2023-09-08）：支持只标定输出显示上的 ODR 子区域。
