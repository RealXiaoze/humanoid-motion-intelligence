# Open-AoE：手机采集的人类操作数据与训练工具

> 用普通智能手机采集第一视角操作视频，恢复相机与手部运动，为机器人操作策略、VLA和世界模型提供预训练数据及配套工具。

## 数据内容

| 文件或字段 | 来源 | 可读取内容与监督含义 |
|---|---|---|
| `raw_video.mp4`、`video_info.json` | 原始采集及设备/标定元数据 | 第一视角画面；`deviceInfo`和`cameraParams`记录设备、分辨率及含畸变内参 |
| `raw_video_undistorted.mp4`、`undistorted_video_info.json` | 去畸变后处理 | 与重建坐标配套的画面、重算内参及`fps`，不同于原始相机内参 |
| `camera_traj.npz` | 视觉SLAM估计 | `cam_c2w`为`(T,4,4)`相机到世界变换，`intrinsic`为`(3,3)`去畸变内参；此版本不含`depths` |
| `hands.npz`中的`pred_trans`、`pred_rot` | MANO重建后转到世界坐标 | 左右手腕平移和轴角旋转，均为`(2,T,3)`，平移单位米、角度单位弧度 |
| `pred_hand_pose`、`pred_betas` | MANO参数拟合 | 分别为`(2,T,45)`手指关节姿态和`(2,T,10)`形状参数，尚非机器人关节命令 |
| `pred_valid` | 检测/重建有效性输出 | `(2,T)`浮点0/1掩码，索引0左手、1右手；无效帧的其他手部数值不作为监督 |
| `ego_action_annotation.json` | 自动识别与时段切分 | `start_ts/end_ts`、`start_frame/end_frame`、`scene`及`atomic_action`中的动作、物体、用手侧和描述；时间与帧号以字符串保存 |

文件路径及字段依据[官方数据规范](https://github.com/ant-research/Open-AoE/blob/main/open-aoe-2000h/README.md)与[Hugging Face数据卡](https://huggingface.co/datasets/inclusionAI/OpenAoE-2000h)。两份NPZ位于`ego_process/ego_hands_reconstruction/`；`T`按视频帧对齐，表示后处理结果与画面的对应，不代表手机直接测得了外部真值。投影手部与轨迹使用去畸变内参。

项目披露约 **2000小时**，来自 **500多名采集者、400多部消费级智能手机**。数据卡将约3小时nano、约100小时tiny与2000小时full分开列出，并在2026年10月17日记录full批次上传完成；早期100小时批次不能代替全量规模。

## 主要用途

| 训练方向 | 数据怎样使用 |
|---|---|
| 视觉与操作语义预训练 | 学习物体、场景、任务指令与人类操作过程的关联 |
| 机器人操作模仿 | 将手部与相机轨迹转换为目标机器人的末端或手部参考 |
| VLA与动作生成 | 用视频、指令和动作表示构建策略训练样本 |
| 视频动作模型与世界模型 | 学习操作过程中的运动及场景变化 |

## 配套工具

| 工具环节 | 提供的功能 |
|---|---|
| [数据查看与处理](https://github.com/ant-research/Open-AoE/tree/main/aoe-visualization) | 读取上述视频、NPZ和动作JSON，生成手部叠加、轨迹与动作标注的可视化；显示结果沿用输入的估计值 |
| [动作转换](https://github.com/ant-research/Open-AoE/tree/main/aoe-reconstruct-retarget) | 将手部重建经IK、灵巧手或夹爪映射形成目标本体动作，再仿真或机器人回放；转换结果属于新增动作表示 |
| [训练接入](https://github.com/ant-research/Open-AoE/tree/main/aoe-training-ready) | 将视频、指令与转换后的动作组织成LeRobot、GR00T、H-RDT、VITRA及世界模型配方所需样本 |

数据以视频和配套结构化字段组织；不同训练配方负责转换为对应模型的输入格式。

数据集采用Open-AoE Dataset License v1.0；MANO衍生文件另附许可条件，项目原创代码采用Apache-2.0。[数据卡与许可文件](https://huggingface.co/datasets/inclusionAI/OpenAoE-2000h) · [代码仓库说明](https://github.com/ant-research/Open-AoE/blob/main/LEGAL.md)

## 资料入口

- [官方仓库与数据、工具入口](https://github.com/ant-research/Open-AoE)
- [Open-AoE技术报告](https://arxiv.org/abs/2607.14183)
- [AoE采集系统论文](https://arxiv.org/abs/2602.23893)
- [Open-AoE技术解读](../技术与研究/论文逐篇解读/P183.md)

[返回具身智能数据集](README.md) · [RealOmni-Open双手操作数据](RealOmni-Open.md) · [Ego采集设备](Ego第一人称数据采集设备选型.md) · [训练数据来源与本体适配](具身训练数据来源与本体依赖.md)
