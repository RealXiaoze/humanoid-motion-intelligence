# Ego第一人称采集设备与数据平台

> 汇总第一人称视觉设备、动作采集系统与数据平台，按采集内容和用途整理。

## 研究系统与工具

| 系统 | 采集或输出 | 主要用途 |
|---|---|---|
| [Project Aria Gen 2 Pilot](https://explorer.projectaria.com/gen2pilot/play_0) | RGB、VRS记录、相机标定、设备轨迹、手跟踪、深度与场景派生数据 | 第一视角感知、手物交互、定位与多传感器研究 |
| [EgoKit](https://www.chuange.org/papers/EgoKit.html) | 手机、平板、智能眼镜与XR设备的统一录制和日志；可接腕部相机，XR端提供头部与手部跟踪 | 用多种消费级设备采集第一视角与腕部视觉数据 |
| [DexCap（学术系统）](https://github.com/j96w/DexCap) | 胸前RGB-D、胸部及双手位姿、手部关节；提供处理、数据构建和策略训练代码 | 将可穿戴动作采集接入灵巧手重定向与Diffusion Policy训练 |
| [Tobii Pro Glasses 3](https://www.tobii.com/products/eye-trackers/wearables/tobii-pro-glasses-3) | 第一视角场景视频、眼动及时间对齐接口 | 分析注意力、视线目标与人类操作过程 |

## 设备记录、算法重建与时间同步

相机记录图像，IMU记录角速度与加速度，编码器记录夹爪开口；世界坐标轨迹、MANO手姿、人体骨架和语义通常还经过定位、拟合或标注。下表按官方文件区分这些信号的来源。同步解决多路记录的时间对应，位姿是否有外部真值是另一个问题。

| 系统或数据 | 设备直接记录 | 算法或后处理输出 | 时间对应与真值来源 |
|---|---|---|---|
| Aria Gen 2 Pilot | `video.vrs`中的图像、IMU等传感器流 | MPS设备轨迹、手跟踪；Foundation Stereo深度与场景重建 | 单设备按设备时钟查询；多眼镜经SubGHz时间域映射对齐，深度属于算法结果。[格式](https://facebookresearch.github.io/projectaria_tools/gen2/research-tools/dataset/pilot/format) · [算法输出](https://facebookresearch.github.io/projectaria_tools/gen2/research-tools/dataset/pilot/tutorials/algorithm_loading) · [时钟映射](https://facebookresearch.github.io/projectaria_tools/gen2/research-tools/dataset/pilot/tutorials/multi_sequences_timestamp_alignment) |
| EgoKit | 第一视角及最多两路腕部视频、统一录制日志 | XR版本另记录设备SDK估计的头部位姿和OpenXR 26关节手跟踪 | 官方说明视频与XR跟踪对齐；普通手机版本不能由此推定也有三维手姿，项目页未给统一同步误差。[采集说明](https://www.chuange.org/papers/EgoKit.html) |
| DexCap（学术系统） | 胸前RGB-D图像 | 手套输出的掌坐标系三维关节、胸部与双手SLAM位姿；后处理再校正漂移并对齐机器人桌面坐标 | 官方按`frame_n`保存图像、`pose*.txt`和手部文件，README未给硬件同步误差；记录的位姿不能等同外部光学动捕真值。[文件结构与校准](https://github.com/j96w/DexCap#data-collection) |
| Open-AoE | 手机原始视频、设备及相机参数 | 视觉SLAM相机轨迹、MANO重建、原子动作与有效性掩码 | 处理结果按同一视频帧数T对齐，没有外部动捕真值这一层。字段见[Open-AoE数据页](Open-AoE.md)。 |
| GenDAS / RealOmni-Open | 鱼眼视频、IMU、磁编码器开口量；附加模态随批次变化 | `/vio/eef_pose`为视觉惯性定位的末端位姿 | 各topic保存时间戳；Stage 3数据卡标称帧级对齐小于1ms，属于发布方说明。采集器位姿和机器人关节命令分开看，见[RealOmni-Open字段](RealOmni-Open.md)。 |
| HOT3D | Aria或Quest 3的同步多相机图像 | 手与物体的三维姿态、模型，另有Aria SLAM点云 | 手物位姿由带光学标记的专业动捕系统提供，模型来自三维扫描；这类外部监督不同于仅从同一视频估计手姿。[官方采集说明](https://facebookresearch.github.io/hot3d/#dataset-properties) · [库内数据卡](README.md#d059) |

## 第一人称采集设备

| 产品 | 采集或输出 | 主要用途 |
|---|---|---|
| [奥比中光 EGO RGB-D](https://www.orbbec.com.cn/index/News/info.html?cate=31&id=377) | 同步RGB、深度与IMU，提供公制深度与空间对齐 | 记录操作场景几何与手物交互 |
| [五一视界 AperEgo 4](https://www.51world.com.cn/aperdata) | 四目全景头戴采集，记录视频、IMU、时间戳、音频与标定参数 | 采集第一视角人类示范，接入AperData数据处理流程 |
| [简智机器人 DAS Ego](https://cn.genrobot.com/products/ego) | 6路RGB、六轴IMU、空间轨迹与音频 | 采集大视场第一视角视频、惯性与运动轨迹 |
| [鹿明机器人 FastUMI Ego](https://www.news.cn/tech/20260314/e81f7585b7c94e1281f94cd4eb59202e/c.html) | RGB、IMU、ToF、世界坐标定位与双手跟踪，可配合FastUMI操作端 | 同时记录环境、操作者与手部操作轨迹 |
| [Kinetix AI Kai Halo](https://www.kinetixai.tech/zh/KaiEgo) | 多路鱼眼图像，以及场景重建、手部跟踪、全身姿态与动作语义处理 | 构建第一视角人体动作与手物交互数据 |
| [觅蜂科技 MEgo View](https://www.maniformer.net/mego) | 头戴及腕部共7摄RGB、深度、IMU、空间轨迹、音频与人体位姿信息 | 采集多视角人类操作，用于动作重建与操作学习 |
| [OmniEgo](https://www.omniego.com/) | 头戴双目、三维手姿、点云、SLAM轨迹及清洗标注工具 | 将第一视角采集连接到三维重建与数据处理 |
| [TOBI E2/E6/E8](https://www.tobi.cn/products.html) | RGB、IMU、时间戳、相机内外参与音频，配置按型号区分 | 采集多视角观察与传感器原始数据 |
| [松灵 Pika Pro Ego-centric](https://www.agilex.ai/products/pika) | Pika Ego、移动计算单元与操作端协同记录视觉、深度、位姿和操作信息 | 采集第一视角与手部示范，连接标注和训练流程 |
| [PIA Primus Ego](https://cn.piagroup.com/news/company2/538.html) | 工业场景第一视角操作记录 | 采集工业任务中的人类操作示范 |
| [京东 JoyEgoCam](https://finance.people.com.cn/n1/2026/0417/c1004-40703454.html) | 第一视角采集终端，接入京东数据处理平台 | 连接数据采集、存储、标注、训练与评测 |

## 动作采集与数据平台

| 产品或平台 | 采集或处理内容 | 主要用途 |
|---|---|---|
| [觅蜂科技 MEgo Gripper](https://www.maniformer.net/mego) | 二指夹爪采集RGB、深度、IMU、空间轨迹、音频、触觉、夹爪角度与开口距离 | 记录抓取和接触操作示范 |
| [觅蜂科技 MEgo Engine](https://www.maniformer.net/mego) | 云端轨迹重建、人体位姿提取、质量检测与智能标注 | 将采集记录处理成结构化操作数据 |
| [觅蜂派](https://www.maniformer.net/mifengpai) | 采集任务分发、设备申领、录制上传、脱敏与有效时长核定 | 组织分布式人类操作数据采集 |
| [Lightwheel EgoSuite](https://lightwheel.ai/egosuite) | 组合VR、外骨骼与UMI式夹爪，处理RGB-D、手臂姿态、触觉、三维轨迹和语义 | 建设多设备协同采集与操作数据处理流程 |
| [五一视界 AperOS](https://www.51world.com.cn/aperdata) | 采集任务管理、数据同步、质量检查、解算、评测与数据集交付 | 将AperEgo等设备记录组织为可用于训练的数据资产 |
| [DexRobot DexCap（商业外骨骼）](https://www.dex-robot.com/dexCap) | 全身外骨骼记录手、手臂、腰部等动作，提供C++、Python与ROS接口 | 采集全身动作示范，接入遥操作与重定向 |
| [Sunday Robotics Skill Capture Glove](https://www.sunday.ai/) | 手套采集家庭操作示范，供Memo技能学习使用 | 从人类示范学习家庭任务 |

## 相关数据资源

| 资源 | 数据内容与用途 |
|---|---|
| [KAI Ego Data Minibatch](README.md#d039) | 约3小时第一视角交互样例，含相机参数、跟踪与语义分段，用于手物交互和数据处理实验 |
| [RealOmni-Open](RealOmni-Open.md) | 双手操作视频、末端位姿与夹爪状态，用于人类示范学习与本体动作映射 |
| [Open-AoE](Open-AoE.md) | 手机第一视角视频、手部和相机轨迹、动作标注，用于操作表征与机器人学习 |

[数据集总览](README.md) · [训练数据来源与本体适配](具身训练数据来源与本体依赖.md) · [动作数据与重定向](../技术与研究/01_动作数据与重定向.md)
