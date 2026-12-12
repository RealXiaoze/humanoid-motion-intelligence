# 具身智能数据集

> 汇总具身智能训练与评测相关的数据集、训练数据配方及仿真资产，涵盖人体动作、人类操作视频、机器人示范、重定向轨迹与合成数据，按数据来源与内容整理。

当前收录：**59项数据集与相关数据资源**。

## 分类导航

[人体动作与语言](#human-motion) · [人类视频与操作示范](#human-demonstration) · [重定向与目标本体动作](#retargeted-motion) · [真实机器人示范与运行数据](#robot-demonstration) · [仿真合成与生成式数据](#synthetic-data) · [跨来源训练集合与配方](#training-mixtures) · [数字资产与感知评测资源](#assets-perception)

<a id="human-motion"></a>

## 人体动作与语言

**11 项资源**

| 数据集 | 数据内容 | 本体／对象 | 训练用途 |
| --- | --- | --- | --- |
| <a id="d001"></a>[AMASS](https://amass.is.tue.mpg.de/) | 统一格式的人体运动捕捉与SMPL动作 | 人体 | 恢复、重定向人体动作，构建机器人动作跟踪参考 |
| <a id="d002"></a>[CMU Motion Capture Database](http://mocap.cs.cmu.edu/) | 多类人体运动捕捉序列 | 人体 | 建立动作参考库，研究动作跟踪与动画生成 |
| <a id="d003"></a>[HumanML3D](https://github.com/EricGuo5513/HumanML3D) | 文本与三维人体动作配对 | 人体 | 训练文本到动作生成，研究语言驱动的动作接口 |
| <a id="d004"></a>[KIT Motion-Language Dataset](https://motion-annotation.humanoids.kit.edu/) | 文本描述与运动捕捉动作配对 | 人体 | 训练语言条件动作生成 |
| <a id="d005"></a>[AIST++](https://google.github.io/aistplusplus_dataset/) | 舞蹈视频、三维动作与音乐 | 人体 | 研究音乐条件动作生成与动作跟踪 |
| <a id="d006"></a>[Motion-X](https://motion-x-dataset.github.io/) | 全身三维动作与文本描述 | 人体 | 训练全身动作生成，构建动作跟踪参考 |
| <a id="d008"></a>[Human3.6M](http://vision.imar.ro/human3.6m/description.php) | 室内人体视频与三维姿态 | 人体 | 训练姿态估计，为动作重定向提供人体表示 |
| <a id="d009"></a>[LaFAN1](https://github.com/ubisoft/ubisoft-laforge-animation-dataset) | 运动捕捉序列与动作过渡片段 | 人体 | 研究动作补间、动作生成与跟踪参考 |
| <a id="d023"></a>[OMOMO](https://github.com/lijiaman/omomo_release) | 人体与物体动作、物体三维几何 | 人体／物体 | 学习人-物交互动作，研究重定向与移动操作 |
| <a id="d049"></a>[HiPHI](https://huggingface.co/datasets/noitomrobotics/HiPHI) · [解读](../技术与研究/论文逐篇解读/P404.md) | 光学动捕人体BVH动作，交互子集含同步物体轨迹与OBJ网格 | 132名表演者；人体与40种交互物体 | 支持人形动作跟踪、重定向、全身控制与人体-物体交互建模。 |
| <a id="d056"></a>[MotionDecode](https://huggingface.co/datasets/CMRobot/MotionDecode) | 青瞳视觉与 EnDecodeX 的人体动捕资源，包含骨架、手指运动与物体位姿等；数据仓库另列 G1 重定向 CSV。 | 人体光学动捕；Unitree G1 重定向轨迹 | 用于动作重定向、全身动作跟踪和模仿学习。[项目页](https://chingmudata.github.io/MotionDecode/)介绍多模态数据；[轨迹目录](https://huggingface.co/datasets/CMRobot/MotionDecode/tree/main/samples)列出 G1 CSV；原始多模态资源的获取以[青瞳视觉说明](https://www.chingmu.com/company-news/newsdetail_100023.shtml)及数据卡为准。 |

<details>
<summary>规模、格式与官方来源</summary>

### AMASS

- **规模**：多数据集统一，规模见官网
- **模态与格式**：MoCap/SMPL
- **具体本体／对象**：Human
- **官方来源**：[数据卡／项目来源](https://amass.is.tue.mpg.de/)

### CMU Motion Capture Database

- **规模**：多类动作序列
- **模态与格式**：MoCap
- **具体本体／对象**：Human
- **官方来源**：[数据卡／项目来源](http://mocap.cs.cmu.edu/)

### HumanML3D

- **规模**：文本动作对
- **模态与格式**：Text + Motion
- **具体本体／对象**：Human
- **官方来源**：[数据卡／项目来源](https://github.com/EricGuo5513/HumanML3D)

### KIT Motion-Language Dataset

- **规模**：3,911条动作、6,353条文本标注（2017-06-22发布版）
- **模态与格式**：Text + MoCap
- **具体本体／对象**：Human
- **官方来源**：[数据卡／项目来源](https://motion-annotation.humanoids.kit.edu/)

### AIST++

- **规模**：舞蹈动作
- **模态与格式**：Video + 3D Motion + Music
- **具体本体／对象**：Human
- **官方来源**：[数据卡／项目来源](https://google.github.io/aistplusplus_dataset/)

### Motion-X

- **规模**：大规模全身动作
- **模态与格式**：3D Motion + Text
- **具体本体／对象**：Human
- **官方来源**：[数据卡／项目来源](https://motion-x-dataset.github.io/)

### Human3.6M

- **规模**：室内动作
- **模态与格式**：Video + 3D Pose
- **具体本体／对象**：Human
- **官方来源**：[数据卡／项目来源](http://vision.imar.ro/human3.6m/description.php)

### LaFAN1

- **规模**：动作过渡片段
- **模态与格式**：Motion Sequences
- **具体本体／对象**：Human
- **官方来源**：[数据卡／项目来源](https://github.com/ubisoft/ubisoft-laforge-animation-dataset)

### OMOMO

- **规模**：15种物体，约10小时人-物交互动作
- **模态与格式**：3D Object Geometry;Object Motion;Human Motion
- **具体本体／对象**：Human;Object
- **官方来源**：[数据卡／项目来源](https://github.com/lijiaman/omomo_release)

### HiPHI

- **规模**：原始采集308.7小时；镜像扩增后617.5小时/200.1M帧；132名表演者；90 Hz；371.8小时身体动作+245.7小时HOI
- **模态与格式**：光学MoCap；55关节BVH；物体6D轨迹与OBJ网格；文本与Frame-LU标签
- **具体本体／对象**：人体；40种交互物体/12类别
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/noitomrobotics/HiPHI)

### MotionDecode

- **规模**：项目介绍首期约1,000小时；数据卡标注约1,000小时G1重定向轨迹，samples目录约148 GB
- **模态与格式**：人体骨架；手指动作；物体6D位姿；多视角视频与任务标签；数据仓库列有G1重定向CSV
- **具体本体／对象**：人体光学动捕；Unitree G1重定向
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/CMRobot/MotionDecode)

</details>

[返回分类导航](#分类导航)

<a id="human-demonstration"></a>

## 人类视频与操作示范

**11 项资源**

| 数据集 | 数据内容 | 本体／对象 | 训练用途 |
| --- | --- | --- | --- |
| <a id="d007"></a>[Ego-Exo4D](https://ego-exo4d-data.org/) | 第一／第三视角视频、姿态与音频 | 人体 | 学习第一视角技能表征，研究视频模仿 |
| <a id="d035"></a>[RealOmni-Open](https://cn.genrobot.com/data/open-dataset) | 双手操作影像、末端位姿与夹爪状态 | 人体＋GenDAS采集器 | 预训练操作表征，经本体映射构建机器人示范 |
| <a id="d036"></a>[Open-AoE-2000H](https://github.com/ant-research/Open-AoE) · [解读](../技术与研究/论文逐篇解读/P183.md) | 手机视频、手部与相机轨迹、动作标注 | 人体＋手机 | 研究人类操作预训练、跨本体重定向与VLA/WAM |
| <a id="d038"></a>[World In Your Hands](https://wiyh.tars-ai.com/) · [解读](../技术与研究/论文逐篇解读/P190.md) | 多视角、手部动作及部分触觉与语义 | 人体／灵巧操作 | 研究跨本体操作预训练、重定向与世界建模 |
| <a id="d039"></a>[KAI Ego Data Minibatch](https://huggingface.co/datasets/Kinetix-AI/kai-data-minibatch) | 第一视角视频、相机参数与跟踪标注 | 人体 | 评估第一视角手物交互数据与机器人学习管线 |
| <a id="d041"></a>[EgoHTR](https://huggingface.co/datasets/leggedrobotics/egohtr) · [解读](../技术与研究/论文逐篇解读/P230.md) | 复杂地形中的场景对齐4D人体运动序列，包含SMPL-X人体模型、第一视角视频与SLAM轨迹、原始IMU、三维场景网格和点云；部分片段还提供第二视角、固定相机和动捕真值。 | 8名人类被试；下游示范与控制验证包含Unitree G1 | 评测第一视角人体姿态与人体-场景4D重建；为复杂地形人体动作分析、参考动作重定向和基于场景几何的人形感知Locomotion训练提供数据。论文以重定向后的参考动作训练G1专家策略，并测试接触奖励与参考位置误差的影响。 |
| <a id="d051"></a>[OmniEgo](https://huggingface.co/datasets/Delta-Intelligence/OmniEgo) | 第一视角多目视频、24关节骨架、头显姿态与运动状态及动作片段标注 | 人体＋Delta D1头戴式采集设备 | 为人形机器人动作理解、模仿学习与人体动作重定向提供同步全身示范。 |
| <a id="d053"></a>[TacClaw-Infinity](https://huggingface.co/datasets/daimonrobotics/Daimon-Infinity) · [解读](../技术与研究/论文逐篇解读/P499.md) | 手持夹爪视觉、指尖触觉、末端轨迹，以及接触阶段、子任务和物体空间标注 | 人工单手/双手示范；三类异构机器人验证 | 训练接触感知VLA、研究跨本体操作与结构化接触监督。详见[论文解读](../技术与研究/论文逐篇解读/P499.md)。 |
| <a id="d054"></a>[TouchScale](https://touch-scale.github.io/) · [解读](../技术与研究/论文逐篇解读/P500.md) | 同步第一视角RGB-D、双腕RGB、双手密集压力、任务语言与物体模型 | 人体双手；统一穿戴式视觉与触觉采集 | 学习接触预测与视觉表示，为机器人接触操作提供中间训练监督。详见[论文解读](../技术与研究/论文逐篇解读/P500.md)。 |
| <a id="d055"></a>[Ropedia Xperience 2](https://huggingface.co/datasets/ropedia-ai/Ropedia-Xperience-2) · [解读](../技术与研究/论文逐篇解读/P549.md) | 公制三维环境扫描、第一视角任务记录、人体与手部动作及同步惯性数据 | 人体与 HOMIE Gen 2 头戴设备；配套机器人轨迹示例 | 支持三维空间理解评测、真实场景仿真化与人体操作示范迁移。详见[论文解读](../技术与研究/论文逐篇解读/P549.md)。 |
| <a id="d058"></a>[HumanCOIN](https://flagopen.github.io/HumanCOIN/) · [解读](../技术与研究/论文逐篇解读/P592.md) | 第一视角操作、头腕位姿与步骤级标注，按采集层级配关注目标、表面肌电和头皮脑电 | 人类；自然操作与受控采集场景 | 用于研究动作发起前的关注目标、用力变化与任务决策，并比较不同信号对操作理解的帮助。[论文解读](../技术与研究/论文逐篇解读/P592.md)。 |

<details>
<summary>规模、格式与官方来源</summary>

### Ego-Exo4D

- **规模**：多视角技能视频
- **模态与格式**：Ego/Exo Video + Pose + Audio
- **具体本体／对象**：Human
- **官方来源**：[数据卡／项目来源](https://ego-exo4d-data.org/)

### RealOmni-Open

- **规模**：发布方报告13000+小时与500万+片段；Hugging Face当前展示约36.9 TB
- **模态与格式**：Fisheye RGB;Camera Calibration;IMU;End-Effector Pose;Gripper State;Optional Depth;Optional Tactile
- **具体本体／对象**：Human + GenDAS Gripper;No Target Robot
- **官方来源**：[数据卡／项目来源](https://cn.genrobot.com/data/open-dataset)

### Open-AoE-2000H

- **规模**：约2000小时；500+采集者；400+智能手机
- **模态与格式**：Calibrated RGB;MANO Hand Pose;Camera Trajectory;Validity Mask;Bilingual Atomic Action
- **具体本体／对象**：Human + Consumer Smartphone;No Target Robot
- **官方来源**：[数据卡／项目来源](https://github.com/ant-research/Open-AoE)

### World In Your Hands

- **规模**：1045小时RGB与标定；800小时深度；500小时动作；400小时指令；320小时推理；240小时掩码；10小时触觉
- **模态与格式**：Multi-View RGB;Calibration;Depth;3D Wrist Pose;Hand Skeleton;Tactile;Mask;Instruction;Reasoning
- **具体本体／对象**：Human;Cross-Embodiment;Dexterous Hand
- **官方来源**：[数据卡／项目来源](https://wiyh.tars-ai.com/)

### KAI Ego Data Minibatch

- **规模**：约3小时完整处理数据包
- **模态与格式**：Ego Video;Camera Parameters;Tracking;Semantic Segments;Quality Inspection
- **具体本体／对象**：Human;No Target Robot
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/Kinetix-AI/kai-data-minibatch)

### EgoHTR

- **规模**：7个场景；55段序列；约1.37小时、约15万帧@30fps；36段多视角序列约0.88小时；约0.7小时动捕真值测试子集
- **模态与格式**：Ego RGB; SLAM trajectory; IMU; SMPL-X; Scene mesh; Point cloud; Optional exocentric video; MoCap ground truth subset
- **具体本体／对象**：8名人类被试；下游示范与控制验证包含Unitree G1
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/leggedrobotics/egohtr)

### OmniEgo

- **规模**：552个episode；133,246主帧；4,441.533秒（约1.23小时，约1小时14分）；HF仓库504 GB
- **模态与格式**：多视角RGB视频；24关节SMPL-style骨架；头显位姿、速度与加速度；动作片段文本标注
- **具体本体／对象**：Human;Delta D1头戴式采集设备
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/Delta-Intelligence/OmniEgo)

### TacClaw-Infinity

- **规模**：论文报告超过10,000小时、100万回合、10亿帧、1,000类任务
- **模态与格式**：同步腕部RGB；第一视角图像；指尖变形、剪切与深度；末端轨迹；夹爪状态；接触阶段、子任务语言与空间标注
- **具体本体／对象**：TacClaw单手/双手人工示范；下游Tianji Marvin M6S Lite、RealMan RM75-b与DM-Sparky One
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/daimonrobotics/Daimon-Infinity)

### TouchScale

- **规模**：论文总量500小时、约87,000回合；当前数据卡子集100小时、15,324回合、929项任务
- **模态与格式**：第一视角RGB-D；双腕RGB；双手密集法向压力；任务语言；重建物体
- **具体本体／对象**：人体双手；统一手套每手880个压力测点
- **官方来源**：[数据卡／项目来源](https://touch-scale.github.io/)

### Ropedia Xperience 2

- **规模**：论文统计1,589份三维扫描、4,230段第一视角记录、74种任务、131小时；Hugging Face首批126个场景，约1.07 TB
- **模态与格式**：公制三维扫描；第一视角记录；IMU；人体和手部动作数据
- **具体本体／对象**：人类；HOMIE Gen 2头戴设备；配套仿真机器人轨迹示例
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/ropedia-ai/Ropedia-Xperience-2)

### HumanCOIN

- **规模**：论文总计 12,500 小时：注意力层 10,000 小时、肌电层 2,000 小时、脑电层 500 小时
- **模态与格式**：多视角RGB；头腕位姿；深度与点云；动作步骤与物体标注；分层的关注目标与肌电和脑电信号
- **具体本体／对象**：人类；自然操作与受控采集场景
- **官方来源**：[数据卡／项目来源](https://flagopen.github.io/HumanCOIN/)

</details>

[返回分类导航](#分类导航)

<a id="retargeted-motion"></a>

## 重定向与目标本体动作

**9 项资源**

| 数据集 | 数据内容 | 本体／对象 | 训练用途 |
| --- | --- | --- | --- |
| <a id="d010"></a>[Humanoid-X](https://huggingface.co/datasets/USC-PSI-Lab/Humanoid-X) | 人类视频与人形动作数据 | 人体／人形机器人 | 研究视频模仿及人体到机器人动作转换 |
| <a id="d011"></a>[PHUMA](https://github.com/DAVIAN-Robotics/PHUMA) | 人体动作与目标机器人重定向动作 | G1、H1-2等 | 构建物理可行动作参考，研究重定向与动作跟踪 |
| <a id="d026"></a>[OmniContact Dataset](https://huggingface.co/datasets/lightcone02/OmniContact-Dataset) · [解读](../技术与研究/论文逐篇解读/P138.md) | 人体-物体动作、G1轨迹与接触标签 | 人体／G1／物体 | 学习接触感知参考与全身移动操作 |
| <a id="d031"></a>[LAFAN1 Retargeting Dataset](https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset) | 由LaFAN1转换的关节与根节点轨迹 | H1、H1-2、G1 | 训练目标本体动作跟踪与运动模仿 |
| <a id="d040"></a>[AMS Synthetic Balance Motions](https://github.com/OpenDriveLab/AMS/blob/main/MotionGen/README.md) | 目标本体根节点、关节与支撑腿参考 | G1 29自由度 | 扩展平衡动作参考，研究动作跟踪与参考质量 |
| <a id="d042"></a>[Weave reference motions and simulation rollouts](https://huggingface.co/datasets/appolyn/Weave) · [解读](../技术与研究/论文逐篇解读/P223.md) | 保留人—物交互的机器人参考动作、策略仿真执行轨迹与九种物体资产，包含身体、手部、物体状态及接触标签。 | Unitree G1与双Inspire灵巧手；人—物交互 | 用于人形全身移动操作策略学习、评测，以及带物理接触标注的人—物交互动作建模。 |
| <a id="d043"></a>[HOI-Retarget Kinematic Robot-HOI References](https://huggingface.co/datasets/leggedrobotics/hoi-retarget) · [解读](../技术与研究/论文逐篇解读/P315.md) | SMPL-X人体姿态;物体网格与位姿轨迹;物体坐标系接触目标;机器人根姿态与关节位置;逐链接接触和足支撑标记;视频 | Unitree G1 29-DoF;Unitree H2 31-DoF;含同步双机器人协作片段 | 用于接触保持的人体到人形动作重定向、物体尺度扩增和跨物体交互参考构建；运动学轨迹可供下游模仿策略及动态精化使用。 |
| <a id="d052"></a>[OpenLET 小脑动作数据集（LET-HumanMotion-Roban2）](https://openlet.openatom.tech/data/let-humanmotion-roban2) | 已重定向到鲁班机型并按120 fps重采样的全身动作，覆盖非交互、环境交互、物体交互、武术与舞蹈 | Roban鲁班人形机器人 | 用于全身动作跟踪、运控策略训练与运动能力评测。 |
| <a id="d057"></a>[BONES-SEED](https://huggingface.co/datasets/bones-studio/seed) | 人体动捕和 G1 全身重定向轨迹，配自然语言描述与动作时间分段 | NVIDIA SOMA 人体骨架；Unitree G1 | G1 轨迹可直接作为全身动作跟踪与模仿学习的参考；人体轨迹和文本标注可用于动作重定向、文本到动作生成与检索。该数据集是 [SONIC 的训练数据来源之一](https://github.com/NVlabs/GR00T-WholeBodyControl/blob/main/docs/source/user_guide/training_data.md)。 |

<details>
<summary>规模、格式与官方来源</summary>

### Humanoid-X

- **规模**：176,674条记录；约41.3GB（数据仓库统计）
- **模态与格式**：Text + Humanoid Keypoints/Actions + Partial Human Poses
- **具体本体／对象**：Human/Humanoid
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/USC-PSI-Lab/Humanoid-X)

### PHUMA

- **规模**：预构建G1/H1-2动作库，规模见官方数据卡
- **模态与格式**：SMPL-X Human Motion;Retargeted Robot Motion
- **具体本体／对象**：Unitree G1;Unitree H1-2;Custom Humanoid
- **官方来源**：[数据卡／项目来源](https://github.com/DAVIAN-Robotics/PHUMA)

### OmniContact Dataset

- **规模**：当前数据卡列出690条处理轨迹、2231个轨迹片段；项目页另汇总1274条有效序列与22.29小时配对采集
- **模态与格式**：BVH;G1 Joint Trajectory;Object Pose;Contact Label
- **具体本体／对象**：Human;Unitree G1;Object
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/lightcone02/OmniContact-Dataset)

### LAFAN1 Retargeting Dataset

- **规模**：314 MB；由LAFAN1逐帧重定向到3种人形本体
- **模态与格式**：Root Pose;Joint Configuration;30 FPS
- **具体本体／对象**：Unitree H1;H1_2;G1
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/lvhaidong/LAFAN1_Retargeting_Dataset)

### AMS Synthetic Balance Motions

- **规模**：约10000条合成平衡序列
- **模态与格式**：Root Position;Quaternion;Joint Position;Axis-Angle Pose;FPS;Stance Leg
- **具体本体／对象**：Unitree G1 29-DoF
- **官方来源**：[数据卡／项目来源](https://github.com/OpenDriveLab/AMS/blob/main/MotionGen/README.md)

### Weave reference motions and simulation rollouts

- **规模**：参考动作9,474段、23.2小时；仿真执行轨迹8,699段、21.2小时；物体资产9种。
- **模态与格式**：50 Hz关节与刚体状态、物体位姿与速度、接触标签；网格、USD、SDF与表面点
- **具体本体／对象**：Unitree G1与双Inspire灵巧手；人—物交互
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/appolyn/Weave)

### HOI-Retarget Kinematic Robot-HOI References

- **规模**：6952段机器人HOI参考轨迹；13.8小时；75个物体；5个来源数据集
- **模态与格式**：SMPL-X人体姿态;物体网格与位姿轨迹;物体坐标系接触目标;机器人根姿态与关节位置;逐链接接触和足支撑标记;视频
- **具体本体／对象**：Unitree G1 29-DoF;Unitree H2 31-DoF;含同步双机器人协作片段
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/leggedrobotics/hoi-retarget)

### OpenLET 小脑动作数据集（LET-HumanMotion-Roban2）

- **规模**：非交互、环境交互、物体交互、武术与舞蹈五类动作
- **模态与格式**：重定向全身动作轨迹；120 fps重采样
- **具体本体／对象**：Roban鲁班人形机器人
- **官方来源**：[数据卡／项目来源](https://openlet.openatom.tech/data/let-humanmotion-roban2)

### BONES-SEED

- **规模**：142,220 段（含镜像），约 288 小时，120 fps，522 名表演者
- **模态与格式**：SOMA Uniform／Proportional BVH；兼容 MuJoCo 的 G1 CSV；JSON 动作描述与时间分段
- **具体本体／对象**：NVIDIA SOMA 人体骨架；Unitree G1
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/bones-studio/seed)

</details>

[返回分类导航](#分类导航)

<a id="robot-demonstration"></a>

## 真实机器人示范与运行数据

**10 项资源**

| 数据集 | 数据内容 | 本体／对象 | 训练用途 |
| --- | --- | --- | --- |
| <a id="d013"></a>[DROID](https://droid-dataset.github.io/) | 多视角操作视频、本体状态与动作 | 机械臂 | 训练视觉模仿学习与VLA操作策略 |
| <a id="d014"></a>[BridgeData V2](https://rail-berkeley.github.io/bridgedata/) | 操作视频、动作与语言 | 机械臂 | 训练语言条件操作策略，进行模仿学习实验 |
| <a id="d015"></a>[RoboNet](https://www.robonet.wiki/) | 跨机器人操作视频与动作 | 多种机械臂 | 研究动作条件视频预测与跨机器人策略学习 |
| <a id="d016"></a>[RH20T](https://rh20t.github.io/) | 多模态传感器记录与操作动作 | 多种机械臂 | 训练多模态操作策略与示范模仿 |
| <a id="d017"></a>[RoboMIND](https://huggingface.co/datasets/x-humanoid-robomind/RoboMIND) | 多视角、状态、语言及部分触觉数据 | 多种机器人／人形 | 训练通用操作策略，研究跨本体与触觉融合 |
| <a id="d018"></a>[AGIBOT WORLD 2026](https://huggingface.co/datasets/agibot-world/AgiBotWorld2026) | 全身操作、多模态交互及策略运行记录 | G2及配套末端 | 研究模仿学习、世界模型、真机RL与失败恢复 |
| <a id="d024"></a>[Humanoid Everyday](https://humanoideveryday.github.io/) · [解读](../技术与研究/论文逐篇解读/P120.md) | 真机多传感器、关节动作与任务语言 | G1、H1 | 训练全身操作策略，评测开放世界任务 |
| <a id="d027"></a>[OpenHLM-data](https://huggingface.co/datasets/OpenHLM/OpenHLM-data) | 相机、语言与全身关节动作 | 人形机器人 | 训练全身VLA与移动操作策略 |
| <a id="d044"></a>[ABC-130K](https://huggingface.co/datasets/XDOF/ABC-130k) · [解读](../技术与研究/论文逐篇解读/P321.md) | 顶部与双腕RGB、14维本体状态、关节位置动作、夹爪状态、任务语言与子任务标注；MCAP格式 | 双YAM六自由度机械臂与平行夹爪 | 训练双臂行为克隆、VLA与扩散策略，研究数据规模、模型架构及仿真到真机评测。 |
| <a id="d045"></a>[OpenNeoData](https://huggingface.co/datasets/NeoteAIEmbodied/OpenNeoData) · [解读](../技术与研究/论文逐篇解读/P322.md) | 同步RGB、腕部视触觉图像、本体状态、动作与任务／子任务标签 | ALOHA (dual-arm);ARX-5 (dual-arm/single-arm);Flexiv Rizon 4s;UR5e/UR7e;UMI (dual-hand/single-hand) | 学习视觉与触觉联合表征，训练接触丰富操作、力控及柔性物体操作策略。 |

<details>
<summary>规模、格式与官方来源</summary>

### DROID

- **规模**：论文报告76,000条示范、350小时、564个场景、86项任务
- **模态与格式**：Multi-view Video + Proprioception + Actions
- **具体本体／对象**：Franka Panda 7-DoF单臂
- **官方来源**：[数据卡／项目来源](https://droid-dataset.github.io/)

### BridgeData V2

- **规模**：60,096条轨迹，24个环境、13项技能
- **模态与格式**：Video + Actions + Language
- **具体本体／对象**：WidowX 250
- **官方来源**：[数据卡／项目来源](https://rail-berkeley.github.io/bridgedata/)

### RoboNet

- **规模**：规模见项目页
- **模态与格式**：Video + Actions
- **具体本体／对象**：多机械臂
- **官方来源**：[数据卡／项目来源](https://www.robonet.wiki/)

### RH20T

- **规模**：官方报告超过110,000条接触丰富操作序列
- **模态与格式**：RGB-D;IR;Joint State;Force/Torque;Audio;Actions;Tactile（Cfg.7）
- **具体本体／对象**：多机械臂
- **官方来源**：[数据卡／项目来源](https://rh20t.github.io/)

### RoboMIND

- **规模**：V1.2：107k轨迹、479任务、96物体类、4本体；V2.0官方集合报告至多310k轨迹、超过1000小时、6本体，含12k触觉增强序列和20k移动操作轨迹
- **模态与格式**：Multi-view + Proprioception + Language + Tactile
- **具体本体／对象**：多机器人/人形
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/x-humanoid-robomind/RoboMIND)

### AGIBOT WORLD 2026

- **规模**：持续分主题发布；当前覆盖模仿学习、物理交互与世界模型、真机强化学习数据，具体规模按各期数据卡
- **模态与格式**：RGB;Depth;Tactile;LiDAR;IMU;Whole-Body State;Force/Torque;Language;Policy Rollout;Human Intervention
- **具体本体／对象**：AGIBOT G2;OmniPicker;OmniHand
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/agibot-world/AgiBotWorld2026)

### Humanoid Everyday

- **规模**：10.3k轨迹；300万余帧；260任务；7类别；30 Hz
- **模态与格式**：RGB;Depth;LiDAR;Tactile;IMU;Joint State;Action;Language
- **具体本体／对象**：Unitree G1;Unitree H1
- **官方来源**：[数据卡／项目来源](https://humanoideveryday.github.io/)

### OpenHLM-data

- **规模**：约298 GB
- **模态与格式**：Head/Wrist Camera;Robot State;Whole-Body Action
- **具体本体／对象**：Humanoid
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/OpenHLM/OpenHLM-data)

### ABC-130K

- **规模**：当前数据卡：130,703段回合、3,590.7小时，42,980段带标注；论文统计：134,806段回合、3,553小时、195项任务。
- **模态与格式**：顶部与双腕RGB、14维本体状态、关节位置动作、夹爪状态、任务语言与子任务标注；MCAP格式
- **具体本体／对象**：双YAM六自由度机械臂与平行夹爪
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/XDOF/ABC-130k)

### OpenNeoData

- **规模**：当前数据卡：20万余条轨迹、5,000余小时、257类任务，覆盖固定机械臂及单／双手UMI设备；论文描述：5,000小时、250余任务、200余技能。
- **模态与格式**：同步RGB、腕部视触觉图像、本体状态、动作与任务／子任务标签
- **具体本体／对象**：ALOHA (dual-arm);ARX-5 (dual-arm/single-arm);Flexiv Rizon 4s;UR5e/UR7e;UMI (dual-hand/single-hand)
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/NeoteAIEmbodied/OpenNeoData)

</details>

[返回分类导航](#分类导航)

<a id="synthetic-data"></a>

## 仿真合成与生成式数据

**8 项资源**

| 数据集 | 数据内容 | 本体／对象 | 训练用途 |
| --- | --- | --- | --- |
| <a id="d020"></a>[RoboCasa365](https://robocasa.ai/) | 厨房仿真任务、示范与场景资产 | 机械臂／移动操作 | 生成家庭操作示范，训练和评测操作策略 |
| <a id="d021"></a>[MimicGen Datasets](https://mimicgen.github.io/) | 仿真生成的多任务操作示范 | 机械臂 | 扩展示范数据，训练模仿学习策略 |
| <a id="d022"></a>[DexMimicGen Datasets](https://dexmimicgen.github.io/) | 双臂与灵巧操作仿真示范 | 双臂／灵巧手 | 训练灵巧操作和长程模仿策略 |
| <a id="d025"></a>[GRAIL Generated Loco-Manipulation Dataset](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Locomanipulation-GRAIL) · [解读](../技术与研究/论文逐篇解读/P118.md) | 合成视频、人-物交互与G1轨迹 | G1／人体／物体 | 构建移动操作参考，研究动作跟踪与仿真迁移 |
| <a id="d030"></a>[NVIDIA GR00T X-Embodiment Sim](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim) | 跨本体仿真操作轨迹 | Panda、GR1、G1 | 生成操作训练数据，开展GR00T后训练 |
| <a id="d037"></a>[HumanGen](https://huggingface.co/datasets/Robbyant-Research/HumanGen) | 生成式人机视频、动作及任务配对 | 人体＋多种机器人 | 研究上下文机器人学习与跨任务泛化 |
| <a id="d046"></a>[TableVerse-100K](https://huggingface.co/datasets/ByteDance/TableVerse) · [解读](../技术与研究/论文逐篇解读/P323.md) | 任务指令、物体网格、公制场景点云、MJCF、仿真图像与关节空间轨迹 | MuJoCo桌面操作机器人与重建场景 | 构建Real2Sim桌面环境、生成操作轨迹与视觉示范，用于操作策略及VLA预训练。 |
| <a id="d050"></a>[RoboTidy](https://arxiv.org/abs/2511.14161) · [解读](../技术与研究/论文逐篇解读/P431.md) | 3DGS家庭场景、对象与容器、操作示范及跨房间导航轨迹 | Isaac Sim家庭场景；真实迁移平台为Cobot-Magic与Piper机械臂 | 训练和评测偏好条件家庭整理、移动操作与语言导航。 |

<details>
<summary>规模、格式与官方来源</summary>

### RoboCasa365

- **规模**：365类任务/多厨房
- **模态与格式**：Simulation + Demonstrations + Assets
- **具体本体／对象**：机械臂/移动操作
- **官方来源**：[数据卡／项目来源](https://robocasa.ai/)

### MimicGen Datasets

- **规模**：发布数据48,000余条示范、12项任务；论文系统实验50,000余条、18项任务
- **模态与格式**：Simulation Demonstrations
- **具体本体／对象**：机械臂
- **官方来源**：[数据卡／项目来源](https://mimicgen.github.io/)

### DexMimicGen Datasets

- **规模**：规模见项目页
- **模态与格式**：Simulation Demonstrations
- **具体本体／对象**：双臂/灵巧手
- **官方来源**：[数据卡／项目来源](https://dexmimicgen.github.io/)

### GRAIL Generated Loco-Manipulation Dataset

- **规模**：官方数据卡六类动作合计22,312条；平台文件总大小约224 GB（核验时快照）
- **模态与格式**：Synthetic Video;4D HOI;G1 Trajectory;Object 6DoF;USD Asset
- **具体本体／对象**：Unitree G1;SMPL-X;Object
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Locomanipulation-GRAIL)

### NVIDIA GR00T X-Embodiment Sim

- **规模**：跨本体双臂9k轨迹；GR1人形桌面操作240k轨迹；另有单臂与G1 LocoManip子集
- **模态与格式**：Simulation Trajectory;Robot State;Action;Task
- **具体本体／对象**：Panda Gripper/Hand;Fourier GR1;Unitree G1
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim)

### HumanGen

- **规模**：论文报告：7.42万对人机上下文样本；8600个任务
- **模态与格式**：Generated Human Video;Robot Video;Executable Action;Language;Task Metadata
- **具体本体／对象**：Human + 45+ Robot Embodiments
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/Robbyant-Research/HumanGen)

### TableVerse-100K

- **规模**：100,000个场景，近100万物体实例，35,000余语义类别，配套连续操作轨迹。
- **模态与格式**：任务指令、物体网格、公制场景点云、MJCF、仿真图像与关节空间轨迹
- **具体本体／对象**：MuJoCo桌面操作机器人与重建场景
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/ByteDance/TableVerse)

### RoboTidy

- **规模**：500套家庭场景（覆盖500个对象与容器）；摘要报告6.4k条操作演示，第4.1节报告6k条；400条真实操作演示；1.5k条导航轨迹
- **模态与格式**：3DGS室内场景；碰撞网格；多视角RGB/RGB-D/LiDAR；关节、夹爪及动作轨迹；任务语言
- **具体本体／对象**：Isaac Sim家庭场景；Cobot-Magic双臂移动平台与4台Piper机械臂
- **官方来源**：[数据卡／项目来源](https://arxiv.org/abs/2511.14161)

</details>

[返回分类导航](#分类导航)

<a id="training-mixtures"></a>

## 跨来源训练集合与配方

**6 项资源**

| 数据集 | 数据内容 | 本体／对象 | 训练用途 |
| --- | --- | --- | --- |
| <a id="d012"></a>[Open X-Embodiment](https://robotics-transformer-x.github.io/) · [解读](../技术与研究/论文逐篇解读/P055.md) | 跨机构、跨机器人的操作数据合集 | 多种机器人 | 统一观测与动作字段，训练跨本体通用策略 |
| <a id="d028"></a>[MolmoAct Dataset与训练数据配方](https://github.com/allenai/molmoact) | 自采示范与多源动作推理训练配方 | Franka、WidowX等 | 开展VLA预训练、中期训练与动作推理学习 |
| <a id="d029"></a>[MolmoAct2训练集合与策略Rollout](https://github.com/allenai/molmoact2) | 跨本体训练集合与策略执行轨迹 | SO-100/101、Franka等 | 研究VLA微调、失败标注及奖励建模 |
| <a id="d033"></a>[ARIO Dataset](https://imaei.github.io/project_pages/ario/) | 统一格式的真实、仿真及转换数据 | 多种机器人 | 统一多源数据，研究跨机器人操作与导航 |
| <a id="d047"></a>[MiGA](https://huggingface.co/datasets/GVLA/MiGA-Dataset) · [解读](../技术与研究/论文逐篇解读/P326.md) | 多视角RGB-D、本体状态、动作轨迹、夹爪策略标注与任务语言 | Franka、UR10、xArm7、UR5；平行夹爪、三指夹爪、软夹爪、吸盘与五指灵巧手 | 学习随夹爪形态变化的抓取与操作策略，用于跨夹爪动作学习、策略分析及少样本适配。 |
| <a id="d048"></a>[LARYBench](https://huggingface.co/datasets/meituan-longcat/LARYBench) · [解读](../技术与研究/论文逐篇解读/P417.md) | 人类与机器人视频、图像对及对应动作轨迹 | 人类与11种机器人本体 | 比较潜在动作表征的语义识别能力与低层机器人动作回归表现。 |

<details>
<summary>规模、格式与官方来源</summary>

### Open X-Embodiment

- **规模**：跨机构数据集合集
- **模态与格式**：Images + States + Actions + Language
- **具体本体／对象**：多机器人
- **官方来源**：[数据卡／项目来源](https://robotics-transformer-x.github.io/)

### MolmoAct Dataset与训练数据配方

- **规模**：自采约10k轨迹/93任务；原始表约111万帧行；论文预训练混合约2630万样本
- **模态与格式**：Multi-View RGB;Robot State;Action;Language;训练派生Depth Token/Visual Trace
- **具体本体／对象**：Franka;Google Robot;WidowX;Mixed
- **官方来源**：[数据卡／项目来源](https://github.com/allenai/molmoact)

### MolmoAct2训练集合与策略Rollout

- **规模**：多个训练集合；评测Rollout覆盖多任务与ID/OOD设置，规模按子数据卡
- **模态与格式**：LeRobot v3.0;RGB;Robot State;Action;Language;Policy Rollout
- **具体本体／对象**：SO-100/101;Franka;Bimanual YAM;Mixed
- **官方来源**：[数据卡／项目来源](https://github.com/allenai/molmoact2)

### ARIO Dataset

- **规模**：项目页报告约300万回合、258个系列和321064项任务
- **模态与格式**：Real;Simulation;Multi-Modal;Robot State;Action
- **具体本体／对象**：Multi-Robot;Manipulation;Navigation
- **官方来源**：[数据卡／项目来源](https://imaei.github.io/project_pages/ario/)

### MiGA

- **规模**：论文报告103,000条示范、36项任务、5类夹爪，包含约5%的失败示范；当前发布数据按真实与仿真子集组织。
- **模态与格式**：论文采集：多视角RGB-D、本体状态与夹爪策略标注；当前数据卡字段：第三视角/腕部RGB、8维末端状态、7维动作及夹爪/任务索引
- **具体本体／对象**：Franka、UR10、xArm7、UR5；平行夹爪、三指夹爪、软夹爪、吸盘与五指灵巧手
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/GVLA/MiGA-Dataset)

### LARYBench

- **规模**：超过1.2M短视频/1,000小时；620K图像对；595,237条轨迹；151个动作类别；11种机器人本体；HF仓库1.11 TB
- **模态与格式**：短视频；图像对；机器人运动轨迹
- **具体本体／对象**：人类与11种机器人本体
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/meituan-longcat/LARYBench)

</details>

[返回分类导航](#分类导航)

<a id="assets-perception"></a>

## 数字资产与感知评测资源

**4 项资源**

| 数据集 | 数据内容 | 本体／对象 | 训练用途 |
| --- | --- | --- | --- |
| <a id="d019"></a>[BEHAVIOR-1K](https://behavior.stanford.edu/) | 日常任务定义、场景资产与示范资源 | 家庭移动操作 | 构建长程家庭任务和训练评测环境 |
| <a id="d032"></a>[ArtVIP](https://huggingface.co/datasets/X-Humanoid/ArtVIP) | 关节物体、场景及物理属性资产 | 仿真物体／场景 | 搭建交互场景，生成操作示范与合成数据 |
| <a id="d034"></a>[GrandTour Dataset](https://grandtour.leggedrobotics.com/) | 雷达、图像、IMU及本体感知记录 | ANYmal D | 研究状态估计、定位与复杂环境感知 |
| <a id="d059"></a>[HOT3D](https://facebookresearch.github.io/hot3d/) | Project Aria 和 Quest 3 采集的同步多相机图像；外部光学动捕标注的手与物体三维位姿；手部模型和刚体网格 | 19 名参与者；33 种刚体物体 | 用动捕真值评估第一视角手部位姿估计、物体六自由度跟踪与手物交互重建。[CVPR 2025 论文](https://openaccess.thecvf.com/content/CVPR2025/html/Banerjee_HOT3D_Hand_and_Object_Tracking_in_3D_from_Egocentric_Multi-View_CVPR_2025_paper.html) · [官方工具](https://github.com/facebookresearch/hot3d) · [Ego2X 使用示例](../技术与研究/论文逐篇解读/P588.md) |

<details>
<summary>规模、格式与官方来源</summary>

### BEHAVIOR-1K

- **规模**：1000项日常任务定义；2026 Challenge另提供100任务、20,000条遥操作示范
- **模态与格式**：Task Definitions + Assets + Demonstrations
- **具体本体／对象**：移动操作
- **官方来源**：[数据卡／项目来源](https://behavior.stanford.edu/)

### ArtVIP

- **规模**：476个关节物体；6个预配置交互场景；6个用户场景；约9.69 GB
- **模态与格式**：USD;3D Geometry;PBR Texture;Physical Parameter;Affordance
- **具体本体／对象**：Simulation;Articulated Object
- **官方来源**：[数据卡／项目来源](https://huggingface.co/datasets/X-Humanoid/ArtVIP)

### GrandTour Dataset

- **规模**：49+环境；5万步；15万图像；4万LiDAR点云
- **模态与格式**：LiDAR;RGB;Depth;IMU;Proprioception;RTK-GPS
- **具体本体／对象**：ANYmal D
- **官方来源**：[数据卡／项目来源](https://grandtour.leggedrobotics.com/)

### HOT3D

- **规模**：833 分钟；150 万组多视角帧（超过 370 万张图像）；HOT3D-Clips 为 3,832 个 150 帧片段
- **模态与格式**：头戴多相机同步图像；动捕标注的手与物体三维位姿；手部模型与刚体网格
- **具体本体／对象**：19 名参与者；33 种刚体物体；Project Aria 与 Quest 3
- **官方来源**：[数据卡／项目来源](https://facebookresearch.github.io/hot3d/)

</details>

[返回分类导航](#分类导航)

## 专题阅读

| 专题 | 内容 |
| --- | --- |
| [具身训练数据来源与用途](具身训练数据来源与本体依赖.md) | 人类视频、动捕、机器人示范与仿真数据的内容和训练用途 |
| [Ego第一人称采集设备与数据平台](Ego第一人称数据采集设备选型.md) | 设备采集哪些信号、平台处理什么数据、用于哪些任务 |
| [RealOmni-Open](RealOmni-Open.md) | 从采集设备、记录格式与解析工具到数据分发和训练 |
| [Open-AoE](Open-AoE.md) | 从手机视频、手部恢复与动作标注到机器人训练转换 |
