# RealOmni-Open：真实家庭双手操作数据

> 简智机器人使用GenDAS双手采集设备记录家庭操作示范，将视觉、末端运动和夹爪状态用于机器人操作模仿、VLA预训练与双手协作研究。

## 数据内容

| 内容 | 可读取字段与来源 |
|---|---|
| 视觉与标定 | `/robot0/sensor/camera0/compressed`为采集的H.264鱼眼画面；`camera_info`保存内外参 |
| 惯性与定位 | `/sensor/imu`记录三轴角速度及三轴加速度；`/vio/eef_pose`为VIO估计的末端位置与四元数，不能当作外部定位真值 |
| 操作状态 | `/sensor/magnetic_encoder`来自磁编码器，记录采集端夹爪开口量，不是机器人执行器控制指令 |
| 深度与触觉 | 部分批次有附加topic；工具支持读取不代表每个历史回合都含这些模态 |
| 回合与任务 | 按多模态时间序列和任务组织，`robot0`与`robot1`分别表示左右GenDAS采集端 |

## 主要用途

| 训练方向 | 数据怎样使用 |
|---|---|
| 操作表征预训练 | 联合学习家庭场景视频与末端动作 |
| 模仿学习与VLA | 构建视觉、任务与动作序列样本 |
| 双手协作与长时任务 | 学习双手配合、连续操作和家庭任务过程 |
| 跨本体动作适配 | 将采集端的末端轨迹和夹爪状态映射到目标机器人 |

## 规模与格式

| 项目 | 说明 |
|---|---|
| Stage 3总量口径 | 数据卡Stage 3更新说明累计13000+小时、500万+ clips，采集平台为GenDAS Gripper；该总量不等于下列两批之和，也不等于500万条完整长回合 |
| Stage 1 | 950小时、39761段、3.45 TB，覆盖4类场景任务中的12项技能 |
| Stage 2 | 653小时、36267段、1.92 TB，主要为家庭杂物整理；此处“段”沿用该批clips计数 |
| 原始格式 | MCAP内保存Protobuf topic与时间戳，数据卡列出1600×1296、30fps鱼眼图像和六轴IMU |
| 处理工具 | das-datakit支持数据读取和MCAP转H5 |
| 数据入口 | [官方数据卡与分批文件](https://huggingface.co/datasets/genrobot2025/10Kh-RealOmin-OpenData) |

原始数据中的位姿先经VIO/SLAM求得，`das-datakit`的H5格式将`observations/eef_pos`写成八列：位置xyz、四元数xyzw、夹爪宽度。README说明`action`镜像该末端序列；这是转换器给出的动作表示，不是另外采集的一组电机命令。[官方topic与H5定义](https://github.com/genrobot-ai/das-datakit#-data-format)

## 工具与官方链接

| 入口 | 用途 |
|---|---|
| [简智机器人官方页面](https://cn.genrobot.com/data/open-dataset) | 数据介绍与发布信息 |
| [Hugging Face](https://huggingface.co/datasets/genrobot2025/10Kh-RealOmin-OpenData) | 数据卡与文件访问 |
| [ModelScope](https://modelscope.cn/datasets/GenRobot.AI/10Kh-RealOmin-OpenData) | 数据分发 |
| [das-datakit](https://github.com/genrobot-ai/das-datakit) | 读取相机、深度、触觉与设备状态，转换训练文件 |
| [单个MCAP读取样例](https://github.com/genrobot-ai/das-datakit/blob/main/mcap_decoder.py) | 官方脚本用`McapLoader`读取指定相机topic及VIO位姿；逐消息访问`decode_data`与`data.header.timestamp`，无需先把整批转H5 |
| [百度百舸](https://cloud.baidu.com/doc/AIHC/s/xmk22jsl8) | 数据挂载与云端训练说明 |
| [LoongForge](https://github.com/baidu-baige/LoongForge) | 配套参考：VLA等模型的分布式训练框架 |

[返回具身智能数据集](README.md) · [Open-AoE手机操作数据](Open-AoE.md) · [Ego采集设备与数据平台](Ego第一人称数据采集设备选型.md) · [训练数据来源与本体适配](具身训练数据来源与本体依赖.md)
