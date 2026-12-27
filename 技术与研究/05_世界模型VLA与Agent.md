# 世界模型、VLA与Agent

<!-- direction-links:start -->
研究方向入口：[世界模型与通用动作策略](研究方向_世界模型与通用动作策略.md) · [任务规划与长程自主执行](研究方向_任务规划与长程自主执行.md)

相关专题：[人形机器人运控基模与调用路线](专题_运控基模与调用路线.md) · [从人类第一视角视频到机器人策略](专题_人类第一视角视频与机器人策略.md) · [世界模型、VLA 与 WAM 的训练及执行范式](专题_世界模型VLA与WAM.md) · [JEPA：从预测表征到机器人运动控制](专题_JEPA与机器人运动控制.md) · [Robot-Use Agent（RUA）与机器人自主执行](专题_RUA与机器人自主执行.md) · [具身模型后训练与强化学习](专题_具身模型后训练与强化学习.md)
<!-- direction-links:end -->

> 视觉语言理解、未来预测与任务决策，汇总相关论文、方法与项目。

当前收录 **327** 篇论文／技术报告、**207** 个项目。

## 本页导航

[三种核心范式](#三种核心范式) · [世界模型与未来预测](#世界模型与未来预测) · [预测式表征学习](#预测式表征学习) · [VLA与通用操作策略](#vla与通用操作策略) · [世界动作模型（WAM）](#世界动作模型wam) · [仿真生成与数据引擎](#仿真生成与数据引擎) · [具身理解与Agent规划](#具身理解与agent规划) · [训练、部署与评测工具](#训练部署与评测工具) · [相关资料](#相关资料)

[运控基模与调用路线](专题_运控基模与调用路线.md) · [接触、柔顺与物体状态](研究方向_物体交互与全身操作.md#route-dynamic-adaptation-prediction)

## 三种核心范式

| 范式 | 输入 → 输出 | 用途与代表方法 |
| --- | --- | --- |
| **世界模型** | 观测／状态、历史、候选动作 → 未来状态、视频或奖励 | 预测执行动作后的环境变化；Dreamer、Ctrl-World、Cosmos Predict、Qwen-RobotWorld |
| **VLA / 操作策略** | 观测、任务指令，可选本体状态 → 动作、动作块或末端目标 | 根据任务与当前环境决定动作；π0.5、OpenVLA、GR00T、Qwen-RobotManip |
| **世界动作模型（WAM）** | 观测与任务条件，可选本体状态 → 动作及对应未来世界；未来分支可只在训练中使用 | 联合学习动作与环境演化；DreamZero、LingBot-VA、Cosmos Policy |

分类围绕模型学习什么、输出什么及怎样参与执行。语言可以描述世界模型的动作条件；视频主干也可以服务直接动作策略。WAM的未来分支可能只在训练中提供监督，部署时输出动作即可。具身理解、仿真生成和工程工具另设入口。

### 未来信息怎样进入动作学习

| 路径 | 训练与执行流程 | 阅读重点 |
| --- | --- | --- |
| 视频规划与逆动力学 | 生成目标视频，再由逆动力学恢复动作 | 视频计划怎样变成可执行控制量 |
| 未来预测辅助动作学习 | 用未来视觉或隐表示提供训练信号，动作头在部署时直接输出动作 | 哪些模块参与训练，哪些模块参与实际执行 |
| 视觉与动作联合建模 | 联合学习未来世界与动作，按条件生成动作、视觉或二者 | 动作与视觉的信息交互、去噪方式及闭环反馈 |
| 隐空间未来学习 | 训练时利用未来观测形成监督，执行时从当前上下文推断隐表示 | 未来信息怎样被压缩进当前决策 |

判断未来信息如何参与控制，先看部署时是否还计算未来表征，再看动作头是否读取它。[Fast-WAM](论文逐篇解读/P198.md) 保留训练期视频监督，[MotionWAM](论文逐篇解读/P081.md) 输出运动码和独立手部指令，[Latent Foresight](论文逐篇解读/P684.md) 用预测结果筛选命令。模型推理频率与底层关节执行频率需要分别报告。

建议按[UniPi](论文逐篇解读/P316.md)、[GR-1](论文逐篇解读/P317.md)、[VPP](论文逐篇解读/P318.md)、[UWM](论文逐篇解读/P319.md)、[DreamZero](论文逐篇解读/P113.md)串联方法演进，再比较[Being-H0.7](论文逐篇解读/P314.md)与[FastWAM](论文逐篇解读/P198.md)怎样组织训练期未来信息和执行期动作计算。

## 世界模型与未来预测

根据观测、历史和动作条件预测未来状态、视频或奖励，用于想象学习、规划和策略评估。动作条件也可用语言或潜变量表达。

**45** 篇论文／报告 · **25** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [ABot-PhysWorld：物理对齐的可控操控世界模型](论文逐篇解读/P279.md) | 以Wan2.1-I2V-14B为视频扩散主干，用物理检查表偏好与Diffusion-DPO强化接触及状态变化真实性，并把结构化机械臂动作投影成空间动作图，经并行上下文分支控制未来视频。 | [原文](https://arxiv.org/abs/2603.23376) · [代码](https://github.com/amap-cvlab/ABot-PhysWorld) |
| [ABot-World-0：以键盘动作驱动桌面实时交互世界](论文逐篇解读/P272.md) | ABot-World-0把历史视频、多模态提示和逐帧8维键盘动作映射为因果未来视频rollout；Wan2.2双向教师、因果学生蒸馏与LongForcing提升动作可控及长程稳定，叠加轻量解码与低比特推理在单张RTX5090实现高分辨率交互。 | [原文](https://arxiv.org/abs/2607.19191) · [代码](https://github.com/amap-cvlab/ABot-World) · [项目页](https://amap-cvlab.github.io/ABot-World/) |
| [AD-WM：用动作恢复监督区分候选轨迹](论文逐篇解读/P719.md) | 预测动作引起的特征增量，训练时从预测转移中还原动作。规划时移除辅助头，按候选终点筛选控制序列。 | [原文](https://arxiv.org/abs/2609.30264) · [代码](https://github.com/ad-wm/ad-wm-code) · [项目页](https://ad-wm.github.io/) |
| [LingBot-World 1.0：可交互的长时程视频世界模型](论文逐篇解读/P297.md) | LingBot-World 根据初始视频、相机轨迹及离散/连续用户控制自回归生成交互式未来画面，以空间记忆、动作条件扩散和因果分块推理支持长时程视觉模拟。 | [原文](https://arxiv.org/abs/2601.20540) · [代码](https://github.com/robbyant/lingbot-world) |
| [CLAW：少量交互下的世界模型低秩适配](论文逐篇解读/P345.md) | CLAW用少量测试转移生成覆盖世界模型各层的低秩适配器，并与TD-MPC2基础模型联合预训练；在运动和操作仿真环境家族中比较在线适配、数据稀缺和上下文条件化。 | [原文](https://arxiv.org/abs/2609.12278) |
| [HF-WM：以稳定点流迁移人类交互并预测失败动作后果](论文逐篇解读/P503.md) | OSCAR骨架对齐人类与机器人动作，稳定点流分支抑制人类视频相机运动，再以动作对齐和物理合理性双奖励的GRPO学习扰动动作未来；六种策略的预测成功率与真实表现相关系数为0.983。 | [原文](https://arxiv.org/abs/2610.13522) · [项目页](https://peiyantu.github.io/HF-WM/) |
| [Cosmos 3：统一理解、预测与动作生成的全模态世界模型](论文逐篇解读/P253.md) | 通过共享跨模态MoT支持多模态理解、内容生成、动作条件视觉动力学、逆动力学和机器人策略接口。 | [原文](https://research.nvidia.com/labs/cosmos-lab/cosmos3/technical-report.pdf) · [代码](https://github.com/NVIDIA/cosmos) · [项目页](https://research.nvidia.com/labs/cosmos-lab/cosmos3/) |
| [Counterfactual WM：利用实测结果推断同一扰动下的替代动作后果](论文逐篇解读/P721.md) | 从已观测的动作结果出发，加上替代动作和原动作的预测差，估计相同扰动下换一个动作会发生什么。 | [原文](https://arxiv.org/abs/2611.24778) · [代码](https://github.com/galilai-group/counterfactual-WM) |
| [DexTouch-WM：用人手示范预测灵巧手动作后的画面与压力分布](论文逐篇解读/P711.md) | 将人手和机械手的压力图与动作坐标对齐，给定动作预测未来图像和接触压力，用于评估策略与合成示范。 | [原文](https://arxiv.org/abs/2609.20649) |
| [DreamDojo：基于大规模人类视频的通用机器人世界模型](论文逐篇解读/P114.md) | 从大规模人类视频学习潜在交互动力学，再经机器人后训练与蒸馏用于操作预测和规划。 | [原文](https://arxiv.org/abs/2602.06949) · [代码](https://github.com/NVIDIA/DreamDojo) · [项目页](https://dreamdojo-world.github.io/) |
| [VLOA：物体中心世界模型与通用操作大模型](论文逐篇解读/P410.md) | 将RoboScience两篇VLOA公司技术报告合并为同一系统条目：Part 1以物体中心点云、位姿和带置信度的未来轨迹描述世界模型；Part 2根据预测状态生成接触、力控与关节动作，并用视觉/触觉/力觉反馈闭环。报告提供公司展示和曲线类别，未构成标准化基线对照。 | [第一篇：世界模型](https://www.robosci.com/en/vloa-part-1/) · [第二篇：操作模型](https://www.robosci.com/en/vloa-part-2/) |
| [MatNWM：导航规划不必按生成逼真视频的成本采样](论文逐篇解读/P641.md) | 针对导航世界模型逐候选生成未来成本高且评分受采样噪声影响的问题，用嵌套子模型和少步采样进行路线排序。 | [原文](https://arxiv.org/abs/2611.36153) |
| [DR-WM：由真实动作响应校准地形物理的四足动作后果模型](论文逐篇解读/P502.md) | PhyMap从图像重建几何并预测摩擦、粗糙度、刚度先验，经实机响应校准为Genesis可执行接触参数，再由仿真轨迹条件化视频模型滚动预测地形相关动作后果；Full PhyMap机身轨迹ATE为0.1380米。 | [原文](https://arxiv.org/abs/2610.17630) · [项目页](https://developer.deeprobotics.cn/research/articles/dr-wm/index.html) |
| [GE-Sim 2.0：让动作条件视频预测接入操作闭环](论文逐篇解读/P261.md) | 以双臂末端动作条件预测多视角未来视频，并联合预测关节状态与逐帧任务成功信号，形成可闭环评估和筛选策略轨迹的世界模型。 | [原文](https://arxiv.org/abs/2605.27491) · [代码](https://github.com/AgibotTech/GE-Sim-V2) · [项目页](https://ge-sim-v2.github.io/) |
| [GigaWorld-1：以动作条件长程预测支持策略评测](论文逐篇解读/P271.md) | GigaWorld-1以历史观测、显式空间动作控制和任务条件自回归预测未来多视角视频；Wan初始化、层级历史记忆、相机几何控制和DMD2蒸馏服务长程rollout，并由WMBench评估其与真实策略结果的对齐。 | [原文](https://arxiv.org/abs/2607.02642) · [代码](https://github.com/open-gigaai/giga-world-1) · [项目页](https://open-gigaai.github.io/giga-world-1/) |
| [LingBot-World 2.0：以相机与事件指令驱动长时程交互世界](论文逐篇解读/P266.md) | LingBot-World 2.0以初始画面、相机位姿和分块文本事件作为条件，自回归预测未来交互视频；MoBA因果注意力、少步蒸馏及Pilot/Director调度支持长时程实时世界交互。 | [原文](https://arxiv.org/abs/2607.07534) · [代码](https://github.com/Robbyant/lingbot-world-v2) · [项目页](https://technology.robbyant.com/lingbot-world-v2) |
| [JEPA4R：从三维点云预测到机械臂控制](论文逐篇解读/P722.md) | 用单台深度相机的点云学习三维场景随动作的变化。在仿真里比较候选终点，也可冻结编码器，让策略头直接控制机械臂。 | [原文](https://arxiv.org/abs/2611.19771) · [代码](https://github.com/AIGeeksGroup/JEPA4R) · [项目页](https://aigeeksgroup.github.io/JEPA4R/) |
| [LeMémoire：用跨回合交互记忆适应动力学变化](论文逐篇解读/P720.md) | 跨回合保存同一环境里的动作、实际结果与预测偏差，由记忆推断隐含动力学，保持网络权重不变，调整下一轮预测和规划。 | [原文](https://arxiv.org/abs/2611.38780) · [项目页](https://sadmanpinon.github.io/lememoire/) |
| [LeWM：从像素学习动作后果与目标图规划](论文逐篇解读/P717.md) | 从像素联合训练编码器与动作条件预测器，用下一状态预测和分布约束学习紧凑表征，再搜索预测终点最接近目标图的动作。 | [原文](https://arxiv.org/abs/2603.19312) · [代码](https://github.com/lucas-maes/le-wm) · [项目页](https://le-wm.github.io/) |
| [O2LaF：用同一视频扩散先验学习潜动作与未来预测](论文逐篇解读/P598.md) | 从无动作标签视频学习可迁移的潜动作，以同一视频 DiT 先验分别适配逆动力学编码器和动作条件前向模型。 | [原文](https://arxiv.org/abs/2611.26617v1) · [代码](https://github.com/showlab/o2laf) · [项目页](https://showlab.github.io/o2laf/) |
| [Pelican-Sim 1.0：用机器人动作预测未来画面的世界模型](论文逐篇解读/P657.md) | 融合统一动作数值与按机器人结构渲染的动作视频，预测未来视觉观测，支持生成数据和评估机器人策略。 | [原文](https://arxiv.org/abs/2609.12036) · [代码](https://github.com/Open-X-Humanoid/Pelican-Sim1.0) · [项目页](https://zoushilong1024.github.io/Pelican-Sim1.0/) |
| [Qwen-RobotWorld：语言条件的具身未来视频预测](论文逐篇解读/P259.md) | 以自然语言动作意图统一描述不同机器人操作，并预测对应的未来视频状态，供生成评测与下游世界模型研究使用。 | [原文](https://arxiv.org/abs/2606.17030) · [项目页](https://qwen.ai/blog?id=qwen-robotworld) |
| [RoboJEPA：跨本体视觉预测与多步动作规划](论文逐篇解读/P718.md) | 冻结视频编码器，用十二种机器人平台的轨迹训练多视角预测器。规划器从一张终点图出发，比较多步候选动作的视觉结果。 | [原文](https://arxiv.org/abs/2610.10515) · [代码](https://github.com/facebookresearch/robo_jepa) · [项目页](https://robojepa.github.io/) |
| [Rollback：在世界模型中回溯决策并改进机器人策略](论文逐篇解读/P576.md) | 在可恢复的世界模型上下文中比较同一决策点的动作分支并以相对价值监督策略。 | [原文](https://arxiv.org/abs/2610.36068v1) · [项目页](https://rollback-wm.github.io/) |
| [RynnWorld-4D：协同预测外观、几何与运动的具身世界模型](论文逐篇解读/P281.md) | 从RGB-D观察与任务文本协同生成未来RGB、深度和光流，通过逐帧跨模态注意力形成可还原3D场景流的4D表征；独立训练的RynnWorld-4D-Policy再用冻结预测表征产生动作。 | [原文](https://arxiv.org/abs/2607.06559) · [代码](https://github.com/alibaba-damo-academy/RynnWorld-4D) · [项目页](https://alibaba-damo-academy.github.io/RynnWorld-4D.github.io) |
| [RynnWorld-Latent：让不同本体共用动作条件预测视频](论文逐篇解读/P539.md) | 用统一三维潜动作条件化未来视频生成，并构造可用于下游训练的动作视频数据。 | [原文](https://arxiv.org/abs/2610.36791) |
| [STANCE：在可微世界模型中逐点预测地面反力，耦合骨盆运动与支撑腿受力](论文逐篇解读/P764.md) | 让预测的地面反力通过接触部位同时改变全身动量和关节受力，约束模型能够产生的运动。策略沿模型预测的轨迹优化，再回到独立物理仿真器中接受扰动测试。 | [原文](https://arxiv.org/abs/2612.30257) |
| [Flip Test：用物理边界检验视频世界模型](论文逐篇解读/P577.md) | 以最小图像对和边界扫描检验生成结果是否随决定性物理状态变化。 | [原文](https://arxiv.org/abs/2611.19822v1) · [项目页](https://flip-test.github.io/) |
| [GAWM：物理状态对齐的目标条件规划世界模型](论文逐篇解读/P437.md) | 以逆动力学和相邻潜变量到物理状态的对齐监督约束JEPA表示，在部署时用图像编码、动作条件潜动力学和CEM进行目标条件规划；四个仿真任务中状态对齐均优于仅逆动力学消融。 | [原文](https://arxiv.org/abs/2609.03565) · [代码](https://github.com/zsibot/gawm) |
| [WALL-SS：让动作条件世界模型持续推演，并用于筛选机器人策略](论文逐篇解读/P187.md) | 以尺度对齐动作条件和时间尺度记忆进行长程视频推演，评估机器人世界模型及策略。 | [原文](https://arxiv.org/abs/2608.26239) · [代码](https://github.com/X-Square-Robot/wall-ss) |
| [WEVO：用视频世界模型后训练人形全身策略](论文逐篇解读/P589.md) | 以仿真示范初始化人形策略并用自主真机轨迹适配动作条件视频模型，再用闭环生成轨迹和密集进度奖励改进策略。 | [原文](https://arxiv.org/abs/2611.25251v1) · [项目页](https://qianzhong-chen.github.io/wevo.github.io/) |
| [WorldOracle：用同一串动作对照预测与真实执行](论文逐篇解读/P522.md) | 固定初始观测和低层动作序列，对比模型预测与真实机器人执行。 | [原文](https://arxiv.org/abs/2610.18826v4) |
| [μ₀：以三维交互轨迹学习可迁移运动先验](论文逐篇解读/P382.md) | 从人类与机器人视频提取三维交互轨迹，以视觉、语言目标和查询点预测未来运动；冻结轨迹模型后训练目标机器人动作专家，将交互运动先验用于真实操作。 | [原文](https://arxiv.org/abs/2606.13769) · [代码](https://github.com/Yoonkyo/mu0) · [项目页](https://mu0-wm.github.io/) |
| [Embodied World Model Survey：具身智能世界模型综合综述](论文逐篇解读/P072.md) | 从功能、时间建模和空间表示整理具身世界模型，涵盖状态估计、预测、生成与规划。 | [原文](https://arxiv.org/abs/2510.16732) · [代码](https://github.com/Li-Zn-H/AwesomeWorldModels) |
| [Cosmos平台：面向Physical AI的视频世界基础模型](论文逐篇解读/P252.md) | 从通用视频生成先验构建物理AI世界模型平台，覆盖视频数据处理、未来状态生成、目标领域后训练和条件安全评估。 | [原文](https://arxiv.org/pdf/2501.03575) · [代码](https://github.com/nvidia-cosmos/cosmos-predict1) · [项目页](https://research.nvidia.com/labs/dir/cosmos1/) |
| [Ctrl-World：动作条件世界预测与策略评估](论文逐篇解读/P257.md) | 根据外部策略动作生成后续相机视觉状态，为候选操作策略的闭环评测和合成轨迹筛选提供可控视频环境。 | [原文](https://arxiv.org/abs/2510.10125) · [代码](https://github.com/Robert-gyj/Ctrl-World) · [项目页](https://ctrl-world.github.io/) |
| [EnerVerse-AC：动作条件的多视角未来视频模型](论文逐篇解读/P284.md) | 以末端位姿动作图、Delta Action Attention和多视角ray-map条件控制潜空间视频扩散，输入历史观察与外部动作轨迹并生成未来RGB观察；用生成视频做策略评估和示范轨迹数据扩增。 | [原文](https://arxiv.org/abs/2505.09723) · [代码](https://github.com/AgibotTech/EnerVerse-AC) · [项目页](https://annaj2178.github.io/EnerverseAC.github.io) |
| [GVF-TAPE：未来RGB-D预测与独立位姿估计驱动的桌面操作](论文逐篇解读/P470.md) | 从侧视RGB和语言生成未来RGB-D，独立位姿网络由随机探索监督读出末端姿态与夹爪状态，再经逆运动学闭环执行；LIBERO三套均值83%，五项真机任务各10次，人手视频预训练使均值56%到86%。 | [原文](https://arxiv.org/abs/2509.00361) · [代码](https://github.com/Xiaoxiongzzzz/GVF-TAPE) · [项目页](https://clearlab-sustech.github.io/gvf-tape/) |
| [Genie Envisioner：视频世界模型、动作策略与闭环仿真平台](论文逐篇解读/P283.md) | 以GE-Base生成语言条件多视角未来视频，GE-Act从视觉潜变量生成动作轨迹，GE-Sim以外部动作条件合成执行后视频并反馈策略闭环评测，EWMBench统一测量视频世界模型与动作对齐。 | [原文](https://arxiv.org/abs/2508.05635) · [代码](https://github.com/AgibotTech/Genie-Envisioner-V1) · [项目页](https://genie-envisioner.github.io) |
| [V-JEPA 2：面向理解、预测与规划的自监督视频模型](论文逐篇解读/P067.md) | 先以掩码潜在预测学习视频表征，再用少量机器人数据训练动作条件世界模型和操控规划。 | [原文](https://arxiv.org/abs/2506.09985) · [代码](https://github.com/facebookresearch/vjepa2) · [项目页](https://ai.meta.com/vjepa/) |
| [VideoWorld：从无动作标注视频学习动态与规划](论文逐篇解读/P295.md) | 以VQ-VAE视频自回归生成和LDM多步视觉变化压缩学习任务动态，再由逆动力学模块从生成帧与潜代码恢复动作，在围棋、CALVIN和RLBench验证规划能力。 | [原文](https://arxiv.org/abs/2501.09781) · [代码](https://github.com/ByteDance-Seed/VideoWorld) · [项目页](https://seed.bytedance.com/en/public_papers/videoworld) |
| [UniSim：交互式真实世界模拟器学习](论文逐篇解读/P066.md) | 融合机器人、驾驶和互联网视频训练动作条件生成模型，用于交互式未来画面模拟与规划研究。 | [原文](https://arxiv.org/abs/2310.06114) · [项目页](https://universal-simulator.github.io/) |
| [DreamerV3：基于世界模型的跨领域通用控制](论文逐篇解读/P065.md) | 以离散潜变量、symlog和two-hot回归统一世界模型训练尺度，用于多域控制与泛化。 | [原文](https://arxiv.org/abs/2301.04104) · [代码](https://github.com/danijar/dreamerv3) |
| [Dreamer：基于潜在想象的行为学习](论文逐篇解读/P064.md) | 从交互数据学习潜在世界模型，在想象轨迹中训练Actor-Critic，再回到真实观测闭环控制。 | [原文](https://arxiv.org/abs/1912.01603) · [代码](https://github.com/danijar/dreamer) · [项目页](https://dreamrl.github.io/) |
| [PlaNet：基于像素输入的潜在动力学规划](论文逐篇解读/P063.md) | 以RSSM从像素学习潜在动力学，并用CEM搜索动作序列执行基于模型的控制与规划。 | [原文](https://arxiv.org/abs/1811.04551) · [项目页](https://planetrl.github.io/) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [1xgpt](https://github.com/1x-technologies/1xgpt) | 世界模型与仿真生成 | 提供EVE第一人称图像token与原始动作序列、GENIE式视频预测基线和MAGVIT2图像编解码器。当前基线从视频序列学习未来图像token，可用于时序压缩和视频生成实验；数据内的动作并未作为该基线的训练条件。 |
| [ABot-PhysWorld](https://github.com/amap-cvlab/ABot-PhysWorld) | 世界模型与未来预测 | 以Wan2.1-I2V-14B为视频扩散主干，用物理检查表偏好与Diffusion-DPO强化接触及状态变化真实性，并把结构化机械臂动作投影成空间动作图，经并行上下文分支控制未来视频。 · [解读](论文逐篇解读/P279.md) |
| [ABot-World](https://github.com/amap-cvlab/ABot-World) | 世界模型与未来预测 | ABot-World-0把历史视频、多模态提示和逐帧8维键盘动作映射为因果未来视频rollout；Wan2.2双向教师、因果学生蒸馏与LongForcing提升动作可控及长程稳定，叠加轻量解码与低比特推理在单张RTX5090实现高分辨率交互。 · [解读](论文逐篇解读/P272.md) |
| [AgiBotWorldChallengeICRA2026-WorldModelBaseline](https://github.com/AgibotTech/AgiBotWorldChallengeICRA2026-WorldModelBaseline) | 世界模型与仿真生成 | 根据当前观测和动作条件预测未来状态或视频，为策略训练、评测及规划提供世界模型基线。 |
| [CLAW](https://arxiv.org/abs/2609.12278) | 世界模型与未来预测 | CLAW用少量测试转移生成覆盖世界模型各层的低秩适配器，并与TD-MPC2基础模型联合预训练；在运动和操作仿真环境家族中比较在线适配、数据稀缺和上下文条件化。 · [解读](论文逐篇解读/P345.md) |
| [Cosmos 3](https://research.nvidia.com/labs/cosmos-lab/cosmos3/) | 多模态物理AI模型家族 | 通过共享跨模态MoT支持多模态理解、内容生成、动作条件视觉动力学、逆动力学和机器人策略接口。 · [解读](论文逐篇解读/P253.md) |
| [Cosmos Predict1](https://github.com/nvidia-cosmos/cosmos-predict1) | 世界基础模型平台 | 从通用视频生成先验构建物理AI世界模型平台，覆盖视频数据处理、未来状态生成、目标领域后训练和条件安全评估。 · [解读](论文逐篇解读/P252.md) |
| [Ctrl-World](https://github.com/Robert-gyj/Ctrl-World) | 操作世界模型与策略数据引擎 | 根据外部策略动作生成后续相机视觉状态，为候选操作策略的闭环评测和合成轨迹筛选提供可控视频环境。 · [解读](论文逐篇解读/P257.md) |
| [DreamDojo](https://github.com/NVIDIA/DreamDojo) | 机器人世界模型项目 | 以人类第一视角视频预训练，再用机器人数据后训练和蒸馏，使世界模型根据动作条件实时生成后续视频。 · [解读](论文逐篇解读/P114.md) |
| [EnerVerse-AC](https://github.com/AgibotTech/EnerVerse-AC) | 世界模型与未来预测 | 以末端位姿动作图、Delta Action Attention和多视角ray-map条件控制潜空间视频扩散，输入历史观察与外部动作轨迹并生成未来RGB观察；用生成视频做策略评估和示范轨迹数据扩增。 · [解读](论文逐篇解读/P284.md) |
| [GAWM](https://github.com/zsibot/gawm) | 世界模型与潜在动作规划 | 以物理状态预测和逆动力学对齐几何相关视觉潜表示，学习动作条件视觉动态；推理时按潜在空间代价用CEM优化动作序列，仓库提供Cube、PushT、Reacher和TwoRoom任务的训练与评测配置。 · [解读](论文逐篇解读/P437.md) |
| [GE-Sim 2.0](https://github.com/AgibotTech/GE-Sim-V2) | 世界模型与未来预测 | 以双臂末端动作条件预测多视角未来视频，并联合预测关节状态与逐帧任务成功信号，形成可闭环评估和筛选策略轨迹的世界模型。 · [解读](论文逐篇解读/P261.md) |
| [Genie-Envisioner-V1](https://github.com/AgibotTech/Genie-Envisioner-V1) | 世界模型与未来预测 | 以GE-Base生成语言条件多视角未来视频，GE-Act从视觉潜变量生成动作轨迹，GE-Sim以外部动作条件合成执行后视频并反馈策略闭环评测，EWMBench统一测量视频世界模型与动作对齐。 · [解读](论文逐篇解读/P283.md) |
| [GigaWorld-1](https://github.com/open-gigaai/giga-world-1) | 世界模型与未来预测 | GigaWorld-1以历史观测、显式空间动作控制和任务条件自回归预测未来多视角视频；Wan初始化、层级历史记忆、相机几何控制和DMD2蒸馏服务长程rollout，并由WMBench评估其与真实策略结果的对齐。 · [解读](论文逐篇解读/P271.md) |
| [GVF-TAPE](https://github.com/Xiaoxiongzzzz/GVF-TAPE) | 生成视觉前瞻与位姿估计系统 | 由视觉生成模型根据当前场景和任务预测未来RGB-D，再由任务无关位姿估计读取可执行末端状态并闭环完成桌面操作。 · [解读](论文逐篇解读/P470.md) |
| [KOM 3.0](https://www.keenon.com/en/news/keenon-robotics-showcases-kom-3-at-the-2026-world-robot-conference-enabling-robots-to-think-before-they-act) | 具身服务机器人技术系统 | KOM 3.0将VLA的指令理解与执行和隐空间世界模型的动作后果预测结合，用于多步骤服务操作中的物理结果预判与失败规避；公司在咖啡、零售、洗衣场景展示长程任务及人形机器人与配送、清洁机器人的协同调度。 |
| [LimX VGM (VideoGenMotion)](https://www.limxdynamics.com/en/news/BK000042) | 视频生成驱动的操作方法 | 基于场景图像和任务指令生成未来RGB-D视觉结果，并将预测内容映射为机器人动作以支持多个操作本体。 |
| [LingBot-World 1.0](https://github.com/Robbyant/lingbot-world) | 世界模型与未来预测 | LingBot-World 根据初始视频、相机轨迹及离散/连续用户控制自回归生成交互式未来画面，以空间记忆、动作条件扩散和因果分块推理支持长时程视觉模拟。 · [解读](论文逐篇解读/P297.md) |
| [LingBot-World 2.0](https://github.com/Robbyant/lingbot-world-v2) | 世界模型与未来预测 | LingBot-World 2.0以初始画面、相机位姿和分块文本事件作为条件，自回归预测未来交互视频；MoBA因果注意力、少步蒸馏及Pilot/Director调度支持长时程实时世界交互。 · [解读](论文逐篇解读/P266.md) |
| [Qwen-RobotWorld](https://qwen.ai/blog?id=qwen-robotworld) | 语言条件视频世界模型 | 以自然语言动作意图统一描述不同机器人操作，并预测对应的未来视频状态，供生成评测与下游世界模型研究使用。 · [解读](论文逐篇解读/P259.md) |
| [RoboJEPA](https://github.com/facebookresearch/robo_jepa) | 动作条件世界模型 | 在冻结的视频特征上训练多本体动作预测器，提供多种规模的权重和规划示例，可比较计算预算、滚动长度与目标图控制。 · [解读](论文逐篇解读/P718.md) |
| [RynnWorld-4D](https://github.com/alibaba-damo-academy/RynnWorld-4D) | 世界模型与未来预测 | 从RGB-D观察与任务文本协同生成未来RGB、深度和光流，通过逐帧跨模态注意力形成可还原3D场景流的4D表征；独立训练的RynnWorld-4D-Policy再用冻结预测表征产生动作。 · [解读](论文逐篇解读/P281.md) |
| [VideoWorld](https://github.com/ByteDance-Seed/VideoWorld) | 世界模型与仿真生成 | 通过自回归视频生成和Latent Dynamics Model建模多步视觉变化的世界模型，并在游戏与机器人操控任务上评测。 · [解读](论文逐篇解读/P295.md) |
| [WALL-SS](https://github.com/X-Square-Robot/wall-ss) | 长时世界模型项目页 | 以长时世界模型对齐动作与视觉动态，并利用记忆和视觉动力学奖励评估机器人策略。 · [解读](论文逐篇解读/P187.md) |
| [μ₀](https://github.com/Yoonkyo/mu0) | 世界模型与未来预测 | 从人类与机器人视频提取三维交互轨迹，以视觉、语言目标和查询点预测未来运动；冻结轨迹模型后训练目标机器人动作专家，将交互运动先验用于真实操作。 · [解读](论文逐篇解读/P382.md) |

[返回本页导航](#本页导航)

## 预测式表征学习

从局部观测预测目标特征，学习可用于视觉理解、动作条件建模与规划的表示。

**2** 篇论文／报告 · **2** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [V-JEPA 2.1：用多层空间监督保留视频中的局部几何](论文逐篇解读/P715.md) | 同时对齐可见区域与遮挡区域的多层视频特征，保留物体局部几何。冻结编码器后，另训动作条件预测器来选择末端动作。 | [原文](https://arxiv.org/abs/2603.14482) · [代码](https://github.com/facebookresearch/vjepa2) |
| [LeJEPA：用随机投影约束自监督表征的分布](论文逐篇解读/P716.md) | 同一图像的不同视图向共享表示靠拢，再用随机一维投影检验整批特征的分布，减少不同输入挤到同一位置的风险。 | [原文](https://arxiv.org/abs/2511.08544) · [代码](https://github.com/galilai-group/lejepa) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [EB-JEPA](https://github.com/facebookresearch/eb_jepa) | 预测式表征训练工具 | 从遮挡图像与视频特征预测入手，在双房间环境中接入动作条件和目标代价，逐步运行表征学习与规划示例。 |
| [JEPA-WMs](https://github.com/facebookresearch/jepa-wms) | 世界模型规划评测 | 用配套轨迹、模型权重和任务配置对照不同编码器、预测目标与规划器。潜在轨迹解码可用于查看结果，规划本身不依赖解码画面。 |

[返回本页导航](#本页导航)

## VLA与通用操作策略

根据观测与任务条件生成可执行动作或动作块；具体接口可增加本体状态，涵盖VLA、视觉运动模仿学习、跨本体策略与后训练。

**119** 篇论文／报告 · **76** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [LingBot-VLA 1.0：以大规模真实数据训练跨本体动作策略](论文逐篇解读/P268.md) | LingBot-VLA 1.0基于约2万小时、9种双臂机器人构型的真实遥操作数据，使用Qwen2.5-VL与连续动作专家联合预测50步动作块，并通过深度表征蒸馏提升空间操作。 | [原文](https://arxiv.org/abs/2601.18692v4) · [代码](https://github.com/Robbyant/lingbot-vla) · [项目页](https://technology.robbyant.com/lingbot-vla) |
| [ABot-M0：以动作流形学习强化操作VLA](论文逐篇解读/P276.md) | 将六个公开数据源清洗统一为双臂末端增量动作接口，以Qwen3-VL视觉语言主干、DiT直接动作预测AML和可插拔3D特征构建多任务VLA。 | [原文](https://arxiv.org/abs/2602.11236) · [代码](https://github.com/amap-cvlab/ABot-Manipulation) · [项目页](https://amap-cvlab.github.io/ABot-Manipulation) |
| [ABot-N1：慢速推理与快速控制的通用导航策略](论文逐篇解读/P280.md) | 把点目标、语言指令、物体目标、POI与行人跟随统一为自然语言条件导航；慢速Qwen视觉语言推理输出CoT及可通行/目标像素，快速动作专家解码连续SE(2)航点并异步闭环执行。 | [原文](https://arxiv.org/abs/2607.10383) · [代码](https://github.com/amap-cvlab/ABot-Navigation) · [项目页](https://amap-cvlab.github.io/ABot-Navigation) |
| [ACoT-VLA：动作链式思维引导的视觉语言动作模型](论文逐篇解读/P304.md) | 以显式粗参考轨迹和VLM层内隐式动作先验构成动作链式推理，条件化flow-matching动作头，提升长时程操作及扰动迁移表现。 | [原文](https://arxiv.org/abs/2601.11404) · [代码](https://github.com/AgibotTech/ACoT-VLA) |
| [ALOE：混合轨迹中的动作级离策略评估](论文逐篇解读/P185.md) | 以动作块为单位进行离策略价值估计，为稀疏奖励下的视觉语言动作模型后训练提供评估。 | [原文](https://arxiv.org/abs/2602.12691) · [项目页](https://github.com/AgibotTech/aloe) |
| [AtomVLA：原子子任务引导的世界模型后训练](论文逐篇解读/P427.md) | 以GPT-4o把示范切分为原子子任务，用Qwen3-VL与flow-matching动作头监督微调，再以V-JEPA2潜在动力学对齐子目标和终点、离线GRPO优化候选动作块。 | [原文](https://arxiv.org/abs/2603.08519) · [项目页](https://www.infiforce.cn/news-detail?id=2043255180308496386) |
| [Awaken-HI：用人类全身示范预训练移动操作](论文逐篇解读/P587.md) | 将同步第一视角视频与人体全身运动用于移动操作预训练；由共享动作专家联合学习人体动作和重定向动作，再适配 T800。 | [原文](https://arxiv.org/abs/2611.26420v1) · [代码](https://github.com/engineai-robotics/Awaken-HI) · [项目页](https://engineai-robotics.github.io/Awaken-HI/) |
| [Being-H0.5：用共享动作语言连接人手与不同机器人本体](论文逐篇解读/P166.md) | 以统一动作槽位和分路专家共训人类与多种机器人数据，保留跨本体操作输出差异。 | [原文](https://arxiv.org/abs/2601.12993) · [代码](https://github.com/BeingBeyond/Being-H) · [项目页](https://research.beingbeyond.com/being-h05) |
| [VLAct：用多动作头把机器人经验写进可迁移的视觉语言骨干](论文逐篇解读/P656.md) | 通过视觉语言先验保护、多个连续动作头联合监督和跨本体动作对齐，学习可适配不同机器人任务的骨干表征。 | [原文](https://arxiv.org/abs/2608.27550) · [代码](https://github.com/starVLA/VLAct) · [项目页](https://starvla.github.io/VLAct/) |
| [HumiAct：用同一个全身策略连接导航与操作](论文逐篇解读/P633.md) | 以共享视觉语言动作策略连接人形导航与物体操作，并蒸馏跨本体动作条件视觉先验以改善场景泛化。 | [原文](https://arxiv.org/abs/2611.37799) |
| [BridgeVLA++：让三维操作策略记住已经发生的交互](论文逐篇解读/P204.md) | 以二维热图生成粗到细动作，并用时间和空间记忆恢复遮挡目标几何以完成三维操作。 | [原文](https://arxiv.org/abs/2608.05042) · [代码](https://github.com/npucvr/BridgeVLA-Seq) · [项目页](https://bridgevla-plus.github.io/) |
| [CLIFT：用真机奖励闭环适配人形 VLA](论文逐篇解读/P242.md) | 把部署后的真机轨迹转成优势标注的监督样本，经托管SFT接口迭代VLA，缓解权重封闭模型在接触操作中的任务适配不足。 | [原文](https://arxiv.org/abs/2607.29172) · [项目页](https://thomaschen98.github.io/clift/) |
| [POT-VLA：用持久三维物体Token闭环验证人形移动操作](论文逐篇解读/P241.md) | 将RGB-D观测更新为带任务角色的持久三维物体记录，把同一物体记忆用于VLA动作条件和动作后几何谓词验证，支持失败后的局部恢复。 | [原文](https://arxiv.org/abs/2607.18016) |
| [CoBoVLA：用离散编码分离指令理解与机器人动作](论文逐篇解读/P580.md) | 将指令步骤码与动作码分离，使语言理解、视觉规划和动作执行可分别诊断。 | [原文](https://arxiv.org/abs/2611.22395v1) |
| [DriftingVLA：按动作维度漂移的原生单步 VLA](论文逐篇解读/P325.md) | 从噪声一次生成完整动作块，以PDTD对每个动作维的完整时序轨迹分别建立漂移几何，保留联合动作输出，在LIBERO、RoboTwin与双UR5真机验证精度和时延。 | [原文](https://arxiv.org/abs/2608.29749) |
| [EATR-Stereo：让人形VLA按身体状态使用双目辅助证据](论文逐篇解读/P181.md) | 保留主视角Token并路由双目辅助特征，按身体历史调节视觉证据以支持遮挡下长程操作。 | [原文](https://arxiv.org/abs/2608.17453) |
| [Ego Guidance：让无动作标注的人类视频改善机器人策略](论文逐篇解读/P615.md) | 用人类视频预测未来视觉特征，用机器人示范学习动作，在共享骨干中将视频信号传给策略。 | [原文](https://arxiv.org/abs/2611.13685v1) · [项目页](https://llong-cs.github.io/EgoGuidance/) |
| [Ego-CEVR：分别学习任务进度与局部接触线索](论文逐篇解读/P538.md) | 将全局视频预测与腕部交互监督分开训练，再共同为机器人策略提供视觉特征。 | [原文](https://arxiv.org/abs/2610.37509v2) |
| [EgoJEPA：从人手运动与视觉变化迁移到灵巧手和夹爪](论文逐篇解读/P725.md) | 用人手运动差分预测画面变化，再联合生成潜在动作与未来特征。用各本体的机器人示范微调，输出灵巧手或夹爪的相对动作。 | [原文](https://arxiv.org/abs/2610.20904) · [项目页](https://mengcaopku.github.io/EgoJEPA/) |
| [EgoScale：用带动作标注的人类第一视角视频预训练灵巧操作](论文逐篇解读/P614.md) | 把大规模第一视角视频重建为相对腕部与灵巧手动作监督，再通过对齐的人类和机器人示范适配机器人控制。 | [原文](https://arxiv.org/abs/2602.16710v1) · [项目页](https://research.nvidia.com/labs/gear/egoscale/) |
| [LingBot-VLA 2.0：扩展本体覆盖并引入未来特征蒸馏](论文逐篇解读/P265.md) | LingBot-VLA 2.0以跨本体稀疏MoE、55维全身统一动作接口和当前/未来几何及因果视频特征蒸馏，训练生成机器人动作的VLA策略。 | [原文](https://arxiv.org/abs/2607.06403) · [代码](https://github.com/Robbyant/lingbot-vla-v2) · [项目页](https://technology.robbyant.com/lingbot-vla-v2) |
| [G0.5：让推理与动作回到同一条自回归序列](论文逐篇解读/P162.md) | 以ActionCodec压缩异构动作，让单一自回归模型从视觉语言推理直接生成机器人动作token。 | [原文](https://arxiv.org/abs/2608.11739) · [代码](https://github.com/OpenGalaxea/GalaxeaVLA) · [项目页](https://opengalaxea.github.io/G05/) |
| [GEN-1.5：把示范放入上下文即可学习操作任务](论文逐篇解读/P384.md) | 以感知动作示范作为上下文提示，在固定权重下执行新操作任务，并比较少步微调适配。 | [原文](https://generalistai.com/blog/gen-1.5) |
| [GEN-1：以人类交互预训练提升机器人操作可靠性与速度](论文逐篇解读/P383.md) | 以人类物理交互预训练、机器人后训练及异步感知动作推理提升操作可靠性、速度和恢复能力。 | [原文](https://generalistai.com/blog/gen-1) |
| [GigaBrain-0.5M*：世界模型强化学习后训练](论文逐篇解读/P434.md) | RAMP以联合预测未来状态和值的世界模型条件化GigaBrain-0.5策略，通过自主执行、专家纠正和持续训练形成迭代强化学习闭环。 | [原文](https://arxiv.org/abs/2602.12099) · [代码](https://github.com/open-gigaai/giga-brain-0) · [项目页](https://gigabrain05m.github.io/) |
| [GigaBrain-0.7：以三系统协同生成跨本体机器人动作](论文逐篇解读/P269.md) | GigaBrain-0.7以VLA为最终动作策略，将场景理解与子任务规划、未来视频/进度预测、MoT连续动作生成协同起来，使用异构轨迹和VLM数据预训练，并支持世界模型条件微调及经验强化。 | [原文](https://arxiv.org/abs/2608.15875) · [代码](https://github.com/open-gigaai/giga-brain-0) · [项目页](https://gigaai.cc/blog/gigabrain07) |
| [GVLA：夹爪条件化的视觉语言动作策略](论文逐篇解读/P326.md) | MiGA覆盖五类夹爪的多视角示范与策略标签，GVLA以三级夹爪提示和平台/夹爪双MoA条件化π0.5动作生成，提升四类抓取表现并支持UR5少样本迁移。 | [原文](https://arxiv.org/abs/2608.24603) · [项目页](https://airvlab.github.io/G-VLA/) |
| [HEX：以预测本体动力学支撑人形全身操作](论文逐篇解读/P262.md) | HEX 用规范身体部位状态和形态感知 MoE 跨本体预测未来本体动力学，再以视觉语言条件和预测状态生成高层全身操作动作，由低层强化学习控制器保持平衡。 | [原文](https://arxiv.org/abs/2604.07993) · [代码](https://github.com/Open-X-Humanoid/HEX) · [项目页](https://hex-humanoid.github.io/) |
| [HoloBrain-0.5：用标准化运动学图连接不同机器人动作](论文逐篇解读/P613.md) | 把机器人状态、运动学图和校准相机观测融合，在共享动作空间内学习跨本体操作。 | [原文](https://arxiv.org/abs/2611.34449v1) · [代码](https://github.com/HorizonRobotics/RoboOrchardLab/tree/master/projects/holobrain_0_5) · [项目页](https://horizonrobotics.github.io/holobrain-0.5-homepage/) |
| [HuGe：把第一视角经验接到人形全身控制](论文逐篇解读/P526.md) | 用第一视角预训练与本体适配学习全身运动 token 和手部命令。 | [原文](https://arxiv.org/abs/2610.34186) |
| [HumanEgo：从数分钟人类第一视角视频学习双臂操作策略](论文逐篇解读/P378.md) | 从人类第一视角视频恢复手物交互几何，以流匹配预测双臂末端动作块，并用三类未来状态目标强化少样本学习；四项WidowX实机任务平均成功率为92.5%，并测试跨相机与机械臂迁移。 | [原文](https://arxiv.org/abs/2605.24934) · [代码](https://github.com/TX-Leo/HumanEgo) · [项目页](https://humanego-ai.github.io/) |
| [Hy-Embodied-0.5-VLA：从VLA策略到真机学习执行栈](论文逐篇解读/P291.md) | 以Hy-Embodied MoT骨干和连续流匹配Action Expert输出相对末端delta动作块，结合10K小时UMI预训练、跨本体部署、异步轨迹拼接及FlowPRO真实失败偏好优化。 | [原文](https://arxiv.org/abs/2606.14409) · [代码](https://github.com/Tencent-Hunyuan/Hy-Embodied-0.5-VLA) |
| [Fe₀：跨本体数据具身策略模型](论文逐篇解读/P453.md) | 官方研究文章以约3小时IRON取放示范为目标本体锚点，对照超过300倍episode、超过1500倍时长的跨本体池，并用L1–L5开环MSE与真实IRON闭环试验分层分析迁移。 | [原文](https://xpeng-robotics.github.io/fe0/) |
| [COSA 0.5：快慢VLA与全身跟踪协同的人形移动操作](论文逐篇解读/P469.md) | 在43自由度Oli上以低于5Hz的语义慢系统、50Hz流匹配动作快系统及LimX-WBT执行层协同移动操作，并用全身接管、reward model与优势条件更新真机策略；公司报告篮筐收纳18.01%到74.00%及连续居室整理演示。 | [原文](https://www.limxdynamics.com/cosa05v3/) |
| [S1：视频上下文驱动的机器人任务学习](论文逐篇解读/P390.md) | Skild AI把任务示范视频作为运行时上下文，并以多源预训练策略完成长程操作，在公司内部对照中比较其随预训练规模增长的未见任务表现。 | [原文](https://www.skild.ai/blogs/s1) |
| [IronMind：以第一视角预训练扩展人形灵巧操作](论文逐篇解读/P366.md) | 以相机坐标动作统一第一视角人类与异构机器人示范，预训练可共同优化动作流匹配及深度、语义、未来帧目标；推理仅输出动作，在IRON-R01上开展闭环实机评测。 | [原文](https://arxiv.org/abs/2609.39403) · [项目页](https://xpeng-robotics.github.io/ironmind/) |
| [JALA：联合对齐潜动作的开放域 VLA 预训练](论文逐篇解读/P307.md) | 以起止帧逆动力学提取latent action，与VLA遮蔽动作块的预测嵌入联合对齐，使7.5M实验室及野外人类视频参与动作预训练。 | [原文](https://arxiv.org/abs/2602.21736) · [代码](https://github.com/BeingBeyond/JALA) · [项目页](https://research.beingbeyond.com/jala) |
| [LayerRoute：面向视觉语言动作策略的动作条件多层路由](论文逐篇解读/P359.md) | LayerRoute按当前动作token状态对多个视觉语言主干层的特征动态加权，并令后续动作块直接读取早期动作表示；系统集成到StarVLA-π与π0.5。在LIBERO Long上分别提升7.2和3.6个百分点，Franka三项任务亦报告成功率提升。 | [原文](https://arxiv.org/abs/2609.06079) |
| [Learning by Watching：人类视频驱动的技能迁移](论文逐篇解读/P398.md) | Skild AI以人类操作视频作为新技能微调的主要示范来源，并以少于一小时机器人数据进行本体适配，尝试弥补实时遥操作的规模与环境多样性瓶颈。 | [原文](https://skild.ai/blogs/learning-by-watching) |
| [Learning While Deploying：用机器人车队在线改进通用策略](论文逐篇解读/P443.md) | LWD在16台G1构成的车队上闭环进行离线到在线强化学习，以DIVL学习回报分布、以QAM更新流式VLA；四小时在线预算、八项实机任务下平均得分0.95，长程子步骤平均0.91。 | [原文](https://arxiv.org/abs/2605.00416) · [项目页](https://learning-while-deploying.github.io/) |
| [Light-O1：从互联网人类视频学习可迁移的全身动作先验](论文逐篇解读/P424.md) | 机器人本体示范覆盖窄，难以从长尾人类行为中获得广泛动作先验并迁移到机器人动作空间。 | [原文](https://www.lightorigins.com/en/blog/light-o1) · [代码](https://github.com/lightorigins/Light-O1) |
| [LM-X：把进度、下一事件和动作不确定性接入操作策略](论文逐篇解读/P653.md) | 联合预测任务剩余回报、到下一语义事件的动作和局部不确定性，为机器人动作生成提供可观察的执行信号。 | [原文](https://arxiv.org/abs/2608.25757) · [代码](https://github.com/loongOpen/LoongWu-LM-X-VLA) |
| [Meituan-Robotics-0：桌面操作的跨本体策略与事件记忆](论文逐篇解读/P528.md) | 跨本体统一末端表示，并以事件跟踪调整桌面操作流程。 | [原文](https://arxiv.org/abs/2611.08577v3) |
| [Mind-0：从人类数据学习、服务多种机器人的统一智能](论文逐篇解读/P411.md) | MindOn官方技术文章介绍跨本体人类示范管线、全身动作基础模型、少量实机数据训练的执行补偿和高低层分层协调；展示人形及双臂机器人工作流，并报告末端跟踪低于3cm、G1操作精度低于1cm的公司指标。 | [原文](https://www.mindon.tech/blog/mind-0/) |
| [N0-Foundation：面向触觉智能的视触觉操作基座](论文逐篇解读/P322.md) | N0-Foundation将视触觉采集、力场标定、OpenNeoData、NeoForce时序表征与NeoReal/NeoSim评测连接起来，使操作策略能够使用跨传感器一致的三轴接触力信息。 | [原文](https://arxiv.org/abs/2608.29601) · [代码](https://github.com/neoteai/N0-Foundation) · [项目页](https://research.neoteai.com/n0-foundation/) |
| [UCAG-P：相机中心动作几何统一异构操作策略](论文逐篇解读/P324.md) | 以相机坐标中的腕部/末端和抓取中心轨迹作为跨本体共享动作，再结合标定、Jacobian和本体状态翻译为执行命令，统一训练人类、单臂、双臂和人形数据。 | [原文](https://arxiv.org/abs/2608.26058) · [代码](https://github.com/Public-BOTs/ucag-p) · [项目页](https://public-bots.github.io/UCAG-P/) |
| [Pelican-VLA 0.5：以动作前的视觉瓶颈形成任务相关注意](论文逐篇解读/P264.md) | 单一Qwen3-VL主干以BotTokens作为感知到动作的窄接口，并联合预测动作、未来图像潜变量和语言任务表示；动作输出是策略目标，未来帧为训练辅助监督。 | [原文](https://arxiv.org/abs/2607.06655) · [代码](https://github.com/Open-X-Humanoid/Pelican-VLA05) |
| [Qwen-RobotManip：对齐异构数据的操作基础模型](论文逐篇解读/P258.md) | 对齐异构本体的状态动作接口和示范数据，训练视觉语言条件连续动作块策略并迁移人类第一视角操作信息。 | [原文](https://arxiv.org/abs/2606.17846) · [代码](https://github.com/QwenLM/Qwen-RobotManip) · [项目页](https://qwen.ai/blog?id=qwen-robotmanip) |
| [Qwen-RobotNav：面向Agent导航的可配置航点策略](论文逐篇解读/P260.md) | 从图像历史和自然语言目标预测移动机器人航点，并由上层导航Agent组织记忆、子目标和执行循环。 | [原文](https://arxiv.org/abs/2606.18112) · [代码](https://github.com/QwenLM/Qwen-RobotNav) · [项目页](https://qwen.ai/blog?id=qwen-robotnav) |
| [Rethink-VLA：异构机器人数据缩放中的物理对齐与训练实证](论文逐篇解读/P308.md) | 以受控MoT与flow-matching VLA实验比较四类末端坐标、异构本体数据累积配比、感觉dropout和分阶段优化，并提出真机匿名盲测协议。 | [原文](https://arxiv.org/abs/2602.09722) · [代码](https://github.com/BeingBeyond/Rethink_VLA) · [项目页](https://research.beingbeyond.com/rethink_vla) |
| [RL Token：以VLA表征启动在线强化学习](论文逐篇解读/P401.md) | 用重构瓶颈从π0.6内部表征提取RL Token并冻结大模型，再训练小型off-policy actor-critic以参考动作块为基准细化策略；针对四类高精度真机操作，以数百至千回合在线练习提高关键接触阶段的成功率与吞吐量。 | [原文](https://arxiv.org/abs/2604.23073) · [项目页](https://pi.website/research/rlt) |
| [Robo-ValueRL：历史价值评估驱动的离线预训练与在线策略修正](论文逐篇解读/P468.md) | 历史条件价值估计把经验转为动作质量提示，训练单步去噪一致性VLA，再冻结基础策略并以价值筛选在线片段训练门控残差；芯片插入三轮更新由46%到86%，积木拆解宽松筛选一轮达到84%。 | [原文](https://arxiv.org/abs/2607.09866) · [代码](https://github.com/Open-X-Humanoid/Robo-ValueRL) · [项目页](https://gewu-lab.github.io/Robo-ValueRL/) |
| [ROVE：结合人类干预的 VLA 强化学习](论文逐篇解读/P451.md) | 按rollout、接管适应和恢复阶段标注人类干预，以OVE状态价值和优势条件训练更新人形VLA；IRON实测三轮后擦白板成功率45%至80%，面包入吐司机56.7%至86.7%。 | [原文](https://arxiv.org/abs/2606.17011) · [项目页](https://xpeng-robotics.github.io/rove/) |
| [RynnBrain 1.1：增强具身理解与跨本体动作策略](论文逐篇解读/P275.md) | 在具身时空基础模型中加入显式3D物体框和接触点监督，并以81维分组遮罩与RTC构建G1、Astribot、Tianji-Wuji跨本体flow-matching动作策略。 | [原文](https://arxiv.org/abs/2607.17977) · [代码](https://github.com/alibaba-damo-academy/RynnBrain) · [项目页](https://alibaba-damo-academy.github.io/RynnBrain.github.io) |
| [SALA：用语义对齐的潜动作训练视觉语言动作策略](论文逐篇解读/P548.md) | 以真实机器人动作信号锚定人机潜动作的语义，使大规模第一视角视频可参与跨本体策略预训练。 | [原文](https://arxiv.org/abs/2611.17110) · [项目页](https://sala-vla.github.io/) |
| [SAM3D-VLA：对象中心三维表征对齐](论文逐篇解读/P429.md) | 用子任务指令定位目标并通过SAM2掩码提取冻结SAM3D对象三维特征，训练时对齐π0中间视觉表征与对象形状/布局先验，部署保留原RGB语言到动作路径。 | [原文](https://arxiv.org/abs/2607.25912) |
| [ABC：开放数据驱动的规模化行为克隆](论文逐篇解读/P321.md) | ABC发布双臂YAM的ABC-130K真实操作数据，并配套扩散Transformer与VLM扩散动作头、H200训练流程、MuJoCo遥操作及真机任务评估，形成规模化行为克隆实验栈。 | [原文](https://arxiv.org/abs/2606.27375) · [代码](https://github.com/amazon-far/abc) · [项目页](https://abc.bot/) |
| [ScaleVLA：将大规模视觉语言表征接入机器人动作生成](论文逐篇解读/P579.md) | 将冻结的大规模视觉语言表征映射到连续动作块并比较数据效率和泛化。 | [原文](https://arxiv.org/abs/2611.21607v1) · [代码](https://github.com/GalaxyGeneralRobotics/ScaleVLA) · [项目页](https://galaxygeneralrobotics.github.io/scalevla/) |
| [SHAPE：用人类动作词元监督双路灵巧控制](论文逐篇解读/P597.md) | 以共享末端动作词元监督视觉语言骨干并提供可独立部署的末端流和关节流。 | [原文](https://arxiv.org/abs/2611.24585v1) · [项目页](https://li-yaping.github.io/SHAPE/) |
| [STVLA：在视觉语言动作策略中联合检索空间与历史](论文逐篇解读/P551.md) | 用显式场景空间表征检索与当前决策相关的历史观察，为视觉语言动作策略提供时序上下文。 | [原文](https://arxiv.org/abs/2611.16589v1) · [项目页](https://stvla.github.io/) |
| [TANGO：从语言和第一视角图像预测人形全身导航动作](论文逐篇解读/P228.md) | 以仿真Plan–Edit–Track数据训练全身导航VLA，从语言和RGB历史预测人形关节动作，零样本部署到G1。 | [原文](https://arxiv.org/abs/2609.09158) |
| [TemporalFlow-VLA：用物理时序监督学习长时操作历史](论文逐篇解读/P240.md) | 从机器人状态和几何构造仅用于训练的表面时序流监督，以短、长时间查询压缩执行历史并送入VLA动作专家，部署时无需几何重建。 | [原文](https://arxiv.org/abs/2608.26821) |
| [The Gaussian Is Enough：大行为模型微调中的动作先验比较](论文逐篇解读/P351.md) | 该研究对七种动作先验、五档微调数据比例和三个行为模型开展仿真与硬件对照，发现通常高斯先验已足够，约5%示教数据时嵌入扰动先验可提高成功率。 | [原文](https://arxiv.org/abs/2609.27070) · [项目页](https://cxu-tri.github.io/non_gaussian_FT/) |
| [GEN-1 Many Hands：通过多末端交互经验学习工具适配](论文逐篇解读/P412.md) | 以多末端交互预训练、工具微调和运行时视觉反馈适配不同夹爪、灵巧手及操作工具。 | [原文](https://generalistai.com/blog/towards-machines-with-a-thousand-hands) |
| [TurboVLA：把视觉语言直接送入低延迟动作解码器](论文逐篇解读/P208.md) | 以紧凑视觉语言编码和动作解码器直接从视觉、语言与本体状态生成低延迟操作动作。 | [原文](https://arxiv.org/abs/2607.27205) · [代码](https://github.com/H-EmbodVis/TurboVLA) · [项目页](https://h-embodvis.github.io/TurboVLA/) |
| [VINE：生成式控制策略的价值梯度后训练](论文逐篇解读/P184.md) | 重构流匹配去噪插值状态，使价值梯度可稳定优化生成策略，用于离线强化学习后训练。 | [原文](https://arxiv.org/abs/2607.10369) · [代码](https://github.com/AgibotTech/vine-code) · [项目页](https://github.com/AgibotTech/vine) |
| [VLA-JEPA：用未来视觉特征监督潜在动作学习](论文逐篇解读/P723.md) | 从当前观测和指令推断潜在动作，以未来画面特征作为训练目标，再用机器人的动作标签学会输出末端增量和夹爪指令。 | [原文](https://arxiv.org/abs/2602.10098) · [代码](https://github.com/ginwind/VLA-JEPA) · [项目页](https://ginwind.github.io/VLA-JEPA/) |
| [Wall-OSS-0.5：梯度桥接预训练的多本体部署VLA](论文逐篇解读/P299.md) | 以 Mixture-of-Transformers 路由视觉语言与动作专家，通过离散动作 token 梯度桥接预训练主干，再用连续流匹配动作专家形成多本体部署策略。 | [原文](https://arxiv.org/abs/2605.30877) · [代码](https://github.com/X-Square-Robot/wall-x) · [项目页](https://x2robot.com/en/oss) |
| [Native LAM：从视频世界模型提取动作表征，预训练机器人策略](论文逐篇解读/P638.md) | 针对跨本体视频缺乏统一动作标签的问题，从预训练世界模型提取潜在动作，以冻结教师信号预训练机器人策略。 | [原文](https://arxiv.org/abs/2611.30898) · [项目页](https://pawteam-eai.github.io/native-lam/) |
| [X-Tokenizer：将动作语义接入VLA预训练的分层编码器](论文逐篇解读/P293.md) | 用语义残差量化将跨本体连续delta动作分层为离散意图码和执行残差，并以动作掩码预测、冻结VLM对齐和下一帧特征预测塑造VLA表征。 | [原文](https://arxiv.org/abs/2606.14752) · [代码](https://github.com/X-Square-Robot/X-Tokenizer) · [项目页](https://x-square-robot.github.io/X-Tokenizer_projectPage/) |
| [Xiaomi-Robotics-0：面向实时执行的双臂操作VLA](论文逐篇解读/P286.md) | 从图像、语言和本体状态生成双臂连续动作块，以流匹配和延迟前缀条件的异步拼接维持实时执行，并在仿真及LEGO分拣、毛巾折叠真机任务评测。 | [原文](https://arxiv.org/abs/2602.12684) · [代码](https://github.com/XiaomiRobotics/Xiaomi-Robotics-0) · [项目页](https://xiaomi-robotics-0.github.io/) |
| [Xiaomi-Robotics-1：以十万小时真实轨迹扩展VLA](论文逐篇解读/P287.md) | 以超过10万小时UMI第一视角真实操作轨迹和自动状态变化标注预训练VLM—DiT连续动作策略，再通过跨本体后训练适配机器人操作。 | [原文](https://arxiv.org/abs/2607.15330) · [代码](https://github.com/XiaomiRobotics/Xiaomi-Robotics-1) · [项目页](https://robotics.xiaomi.com/xiaomi-robotics-1.html) |
| [零样本组合泛化：用几何监督连接不同机器人与技能](论文逐篇解读/P584.md) | 利用可达性筛选与末端几何监督，将已知技能组合到缺少该技能示范的已知机器人。 | [原文](https://arxiv.org/abs/2611.22797v1) |
| [π0.7：多模态上下文驱动的通用机器人策略](论文逐篇解读/P399.md) | 约5B参数的通用VLA通过任务/子任务文字、速度与质量元数据、控制模式和多视角子目标图像进行多模态上下文调节，以吸收不同机器人、混合质量自主数据和非机器人数据；在未见环境指令跟随与跨本体操作评测中展示组合泛化。 | [原文](https://arxiv.org/abs/2604.15483) · [项目页](https://pi.website/pi07) |
| [τ₀-VLA：用世界模型搜索组织长任务与低层动作](论文逐篇解读/P201.md) | 结合执行记忆、世界模型引导测试时搜索和反思策略，处理长程家庭移动操作任务。 | [原文](https://arxiv.org/abs/2608.16885) · [代码](https://github.com/sii-research/tau-0-vla) · [项目页](https://tau0-vla.github.io/) |
| [χ₀：驯服分布不一致性的资源感知鲁棒操作](论文逐篇解读/P407.md) | 为长时序衣物操作提出Model Arithmetic、人工阶段标注驱动的Stage Advantage及Train-Deploy Alignment，评测双臂衣物操作与延迟/实机执行。Kinetix AI官方研究页列出项目，论文与代码涉及HKU MMLab/OpenDriveLab合作；代码由OpenDriveLab维护。 | [原文](https://arxiv.org/abs/2602.09021) · [代码](https://github.com/OpenDriveLab/kai0) · [项目页](https://www.kinetixai.tech/en/research) |
| [Act2Goal：把视觉目标转成可跟随的中间状态与动作](论文逐篇解读/P441.md) | 从当前观测和目标图像生成中间视觉轨迹，以多尺度时序哈希结合近端密集反馈、远端稀疏目标锚点，并由交叉注意力连接动作生成；AgiBot Genie-01写词、摆盘、插接域内成功率为0.93/0.75/0.45，域外为0.90/0.48/0.30。 | [原文](https://arxiv.org/abs/2512.23541) · [项目页](https://act2goal.github.io/) |
| [Being-H0：以第一视角人类视频预训练视觉语言动作表征](论文逐篇解读/P165.md) | 先从人类视频预训练视觉、语言与手部运动表征，再用机器人示范适配灵巧操作动作空间。 | [原文](https://arxiv.org/abs/2507.15597) · [代码](https://github.com/BeingBeyond/Being-H) · [项目页](https://research.beingbeyond.com/being-h0) |
| [DeepThinkVLA：因果对齐推理与并行动作解码的 VLA](论文逐篇解读/P306.md) | 因果自回归生成具身CoT，再以双向并行动作槽输出动作块，并用任务成败稀疏奖励强化思维链与执行结果的因果联系。 | [原文](https://arxiv.org/abs/2511.15669) · [代码](https://github.com/OpenBMB/DeepThinkVLA) |
| [DYNA-1：奖励驱动的长时灵巧操作](论文逐篇解读/P393.md) | DYNA-1以任务进度奖励模型支持连续操作的自主探索、恢复和数据筛选，并结合预训练迁移与DYNA-1i开放环境后训练展示长时灵巧操作。 | [原文](https://www.dyna.co/research/dyna-1) |
| [EgoVLA：用手腕位姿和MANO手部参数连接人类视频与机器人动作](论文逐篇解读/P168.md) | 将第一视角人手恢复为腕部与MANO动作并结合机器人样本训练跨域操作模型。 | [原文](https://arxiv.org/abs/2507.12440) · [代码](https://github.com/catburgg/EgoVLA) · [项目页](https://rchalyang.github.io/EgoVLA/) |
| [Human-to-Robot Transfer：基于多样机器人预训练的人类示范迁移](论文逐篇解读/P388.md) | 把三维人手轨迹与子任务文本接入VLA微调，研究机器人预训练多样性对人类技能迁移的影响。 | [原文](https://arxiv.org/abs/2512.22414) |
| [Fast-in-Slow：双系统异步高频操作](论文逐篇解读/P432.md) | 将VLM末端Transformer层复用为高频System 1动作模块，System 2低频生成语义潜变量；通过点云、视觉和本体状态条件化扩散动作，并联合自回归目标训练两系统。 | [原文](https://arxiv.org/abs/2506.01953) · [代码](https://github.com/CHEN-H01/Fast-in-Slow) · [项目页](https://fast-in-slow.github.io/) |
| [FAST：以频域压缩提高动作Token学习效率](论文逐篇解读/P385.md) | 以DCT、系数量化及BPE压缩连续动作块，提高自回归VLA动作学习效率。 | [原文](https://arxiv.org/abs/2501.09747) · [代码](https://github.com/Physical-Intelligence/openpi) · [项目页](https://huggingface.co/physical-intelligence/fast) |
| [OpenVLA-OFT：以并行解码优化 VLA 微调与控制](论文逐篇解读/P302.md) | 通过并行解码、动作分块、连续动作L1回归及可选腕部图像/本体状态微调OpenVLA，并在ALOHA扩展FiLM语言调制，使策略兼顾LIBERO成功率、动作生成吞吐与双臂实机执行。 | [原文](https://arxiv.org/abs/2502.19645) · [代码](https://github.com/moojink/openvla-oft) · [项目页](https://openvla-oft.github.io/) |
| [Gemini Robotics：面向物理世界的通用机器人智能模型](论文逐篇解读/P061.md) | 将具身推理与视觉动作模型分级运行，并以少量本体数据适配机器人操作、规划和工具使用。 | [原文](https://arxiv.org/abs/2503.20020) · [项目页](https://deepmind.google/models/gemini-robotics/) |
| [GEN-0：从人类物理交互预训练到机器人操作适配](论文逐篇解读/P172.md) | 以人类物理交互记录预训练，再用机器人任务数据后训练，研究通用操作策略的规模收益。 | [原文](https://generalistai.com/blog/gen-0) |
| [GigaBrain-0：世界模型合成数据驱动的VLA](论文逐篇解读/P433.md) | 以GigaWorld的真实到真实、仿真到真实、人类视频和视角迁移扩展训练数据，结合RGB-D与具身CoT监督、PaliGemma2和flow-matching动作专家训练通用VLA。 | [原文](https://arxiv.org/abs/2510.19430) · [代码](https://github.com/open-gigaai/giga-brain-0) · [项目页](https://gigabrain0.github.io/) |
| [GR-3：多模态协同训练的双臂移动操作模型](论文逐篇解读/P414.md) | 约 4B 的 MoT 双臂移动机器人 VLA，将视觉语言骨干与 flow-matching DiT 联训；通过机器人轨迹、网页视觉语言数据和少量 VR 人类示范提高指令泛化及新物体适配，并在 ByteMini 上评估长程清理、双臂柔性操作和取放。 | [原文](https://arxiv.org/abs/2507.15493) · [项目页](https://seed.bytedance.com/GR3) |
| [GR-Dexter：面向双灵巧手长程任务的VLA](论文逐篇解读/P461.md) | 以21自由度触觉ByteDexter V2、双FR3遥操作、跨本体动作与视觉语言数据共训练4B VLA；化妆台五种未见布局成功率从纯机器人VLA的0.64升至0.89。 | [原文](https://arxiv.org/abs/2512.24210) · [项目页](https://byte-dexter.github.io/gr-dexter/) |
| [GR-RL：以任务进展奖励专化长程精细操作](论文逐篇解读/P455.md) | 以分布式Critic从稀疏成功奖励估计任务进展并筛除退步示范，叠加双臂镜像增强与扩散噪声潜变量在线强化学习，将鞋带穿眼真机成功率由GR-3的45.7%提升至83.3%。 | [原文](https://arxiv.org/abs/2512.01801) · [项目页](https://seed.bytedance.com/en/gr_rl) |
| [GR00T N1：面向通用人形机器人的基础模型](论文逐篇解读/P060.md) | 以视觉语言主干和扩散动作Transformer整合异构人形数据，并用本体专用编码接入身体控制接口。 | [原文](https://arxiv.org/abs/2503.14734) · [代码](https://github.com/NVIDIA/Isaac-GR00T) · [项目页](https://developer.nvidia.com/isaac/gr00t) |
| [GraspVLA：十亿帧合成数据驱动的开放类别抓取](论文逐篇解读/P301.md) | 在SynGrasp-1B合成抓取轨迹与互联网目标定位数据上联合训练VLM和流匹配动作专家，以PAG逐步预测二维目标框、三维抓取姿态和连续末端动作，并验证真机开放类别抓取及LIBERO零样本迁移。 | [原文](https://arxiv.org/abs/2505.03233) · [代码](https://github.com/PKU-EPIC/GraspVLA) |
| [WALL-X：从视觉语言理解到连续机器人操作](论文逐篇解读/P298.md) | 基于 Qwen2.5-VL-3B 以具身问答、FAST 离散动作和连续流匹配动作分阶段训练，将场景理解、子任务推理与机器人操作策略接入统一模型。 | [原文](https://arxiv.org/abs/2509.11766) · [代码](https://github.com/X-Square-Robot/wall-x) · [项目页](https://x2robot.com/en/oss) |
| [Knowledge Insulation：分离动作梯度并保留视觉语言能力](论文逐篇解读/P386.md) | 联合离散动作、连续流匹配与视觉语言监督，以梯度隔离协调表征学习和动作生成。 | [原文](https://arxiv.org/abs/2505.23705) |
| [LeVERB：基于潜在视觉语言指令的人形全身控制](论文逐篇解读/P062.md) | 从视频与动作学习视觉语言潜指令，由高层选取技能并让冻结低层策略执行人形全身动作。 | [原文](https://arxiv.org/abs/2506.13751) |
| [Phantom：先把人类示范改造成目标机器人看到的训练画面](论文逐篇解读/P169.md) | 将人手动作重定向至机器人并替换训练图像中的人臂外观，用于无机器人操作数据训练。 | [原文](https://arxiv.org/abs/2503.00779) · [代码](https://github.com/MarionLepert/phantom) · [项目页](https://phantom-human-videos.github.io/) |
| [RynnVLA-001：人类演示预训练的机器人操作VLA](论文逐篇解读/P296.md) | 将第一视角人类操作视频的未来帧预测、手腕轨迹与机器人动作潜码逐阶段对齐，最终由视觉语言策略生成 ActionVAE 解码的连续机器人动作块。 | [原文](https://arxiv.org/abs/2509.15212) · [代码](https://github.com/alibaba-damo-academy/RynnVLA-001) |
| [VITRA：把无标注人类活动视频加工成VLA预训练片段](论文逐篇解读/P167.md) | 从日常视频提取手物运动轨迹作为中间表示，再用机器人数据适配操作动作空间。 | [原文](https://arxiv.org/abs/2510.21571) · [代码](https://github.com/microsoft/VITRA) |
| [SmolVLA：轻量视觉语言动作模型与异步执行](论文逐篇解读/P303.md) | 以SmolVLM2和流匹配Action Expert构建0.45B轻量VLA，在481个社区数据集上预训练，通过视觉token压缩、层跳过和异步动作队列降低推理等待，并评估LIBERO、Meta-World及SO100/SO101真机任务。 | [原文](https://arxiv.org/abs/2506.01844) · [代码](https://github.com/huggingface/lerobot) · [项目页](https://huggingface.co/blog/smolvla) |
| [VIPA-VLA：人类视频视觉—物理对齐的空间感知 VLA 预训练](论文逐篇解读/P309.md) | 用人手与物体米制空间标注、三维关系问答及离散腕部轨迹预训练双编码器VLA，再以flow-matching DiT适配机器人动作块。 | [原文](https://arxiv.org/abs/2512.13080) · [代码](https://github.com/BeingBeyond/VIPA-VLA) · [项目页](https://beingbeyond.github.io/VIPA-VLA) |
| [GenieReasoner：用FACT离散动作码衔接具身推理与精细控制](论文逐篇解读/P442.md) | 当前v3正式题名为Unified Embodied VLM Reasoning with Robotic Action via Autoregressive Discretized Pre-training，系统名为GenieReasoner。ERIQ评测具身推理，FACT将自回归离散动作码流匹配解码为连续控制；G1实机与训练配方消融验证推理—动作联合后训练。 | [原文](https://arxiv.org/abs/2512.24125) · [项目页](https://geniereasoner.github.io/GenieReasoner/) |
| [WholeBodyVLA：面向全身移动操作控制的统一潜在VLA](论文逐篇解读/P097.md) | 从第一视角视频学习潜在动作token，由VLA预测双臂动作和移动命令，低层策略负责平衡执行。 | [原文](https://arxiv.org/abs/2512.11047) · [项目页](https://opendrivelab.com/WholeBodyVLA/) |
| [XR-1：用统一视觉—运动码支撑跨本体动作策略](论文逐篇解读/P263.md) | 以视觉动态分支和机器人运动分支联合训练离散 UVMC，再将联合码作为 VLA 辅助预测目标，分三阶段完成跨本体预训练、动作学习和目标任务微调。 | [原文](https://arxiv.org/abs/2511.02776) · [代码](https://github.com/Open-X-Humanoid/XR-1) · [项目页](https://xr-1-vla.github.io/) |
| [π*0.6与RECAP：从自主执行和人工纠正中改善操作策略](论文逐篇解读/P387.md) | RECAP以自主试验、成功反馈和人工纠正训练价值函数及优势条件VLA，改善真实操作。 | [原文](https://arxiv.org/abs/2511.14759) |
| [π0.5：具备开放世界泛化能力的视觉语言动作模型](论文逐篇解读/P059.md) | 分阶段对齐网页语义、多源机器人数据与长程移动操作，再训练连续动作头用于开放家庭任务。 | [原文](https://arxiv.org/abs/2504.16054) · [代码](https://github.com/Physical-Intelligence/openpi) · [项目页](https://www.physicalintelligence.company/blog/pi05) |
| [VLA Survey：具身智能视觉语言动作模型综述](论文逐篇解读/P071.md) | 按感知编码、语言推理、动作表示和部署组件分类视觉语言动作模型及其操作规划任务。 | [原文](https://arxiv.org/abs/2405.14093) |
| [EgoMimic：以共享姿态监督联合人类视频与机器人示范](论文逐篇解读/P170.md) | 人类和机器人数据共享姿态预测，仅在机器人样本训练动作头以扩展模仿学习和真机操作。 | [原文](https://arxiv.org/abs/2410.24221) · [代码](https://github.com/SimarKareer/EgoMimic) · [项目页](https://egomimic.github.io/) |
| [Octo：通用机器人策略](论文逐篇解读/P056.md) | 用块状注意力Transformer学习通用操作表示，以独立读出头适配新机器人的观测和动作。 | [原文](https://arxiv.org/abs/2405.12213) · [代码](https://github.com/octo-models/octo) · [项目页](https://octo-models.github.io/) |
| [OpenVLA：视觉语言动作模型](论文逐篇解读/P057.md) | 以双视觉编码器、离散动作token和LoRA微调构建视觉语言动作操作模型。 | [原文](https://arxiv.org/abs/2406.09246) · [代码](https://github.com/openvla/openvla) · [项目页](https://openvla.github.io/) |
| [VPP：从视频预测表征直接生成通用机器人动作](论文逐篇解读/P318.md) | 冻结视频预测主干提取预测中间特征，由VideoFormer和扩散动作头直接生成动作块；评测覆盖CALVIN、Meta-World、Franka与灵巧手。 | [原文](https://arxiv.org/abs/2412.14803) · [代码](https://github.com/roboterax/video-prediction-policy) · [项目页](https://video-prediction-policy.github.io/) |
| [π0：面向通用机器人控制的视觉语言动作流模型](论文逐篇解读/P058.md) | 由视觉语言主干提供语义条件、Flow Matching动作专家生成连续动作块，面向跨本体机器人操作。 | [原文](https://arxiv.org/abs/2410.24164) · [代码](https://github.com/Physical-Intelligence/openpi) · [项目页](https://www.physicalintelligence.company/blog/pi0) |
| [Diffusion Policy：基于动作扩散的视觉运动策略学习](论文逐篇解读/P050.md) | 以条件扩散生成连续操作动作块，滚动执行前缀并根据新视觉观测重规划，构成操作闭环。 | [原文](https://arxiv.org/abs/2303.04137) · [代码](https://github.com/real-stanford/diffusion_policy) · [项目页](https://diffusion-policy.cs.columbia.edu/) |
| [ACT / ALOHA：基于低成本硬件的精细双臂操作学习](论文逐篇解读/P051.md) | 用条件VAE与Transformer生成双臂操作动作块，并以时间集成平滑重叠预测。 | [原文](https://arxiv.org/abs/2304.13705) · [代码](https://github.com/tonyzhaozh/act) · [项目页](https://tonyzhaozh.github.io/aloha/) |
| [UniPi：用文本引导视频生成构造通用操作计划](论文逐篇解读/P316.md) | 由任务文本和当前帧生成未来视觉计划，再以独立逆动力学模型将计划帧变化解码为动作；评测覆盖模拟操作与Bridge计划视频迁移。 | [原文](https://arxiv.org/abs/2302.00111) · [项目页](https://universal-policy.github.io/) |
| [Open X-Embodiment：跨本体机器人学习数据集与RT-X模型](论文逐篇解读/P055.md) | 以统一协议保留本体差异并混合多机器人轨迹，训练和评估跨本体机器人操作策略。 | [原文](https://arxiv.org/abs/2310.08864) · [代码](https://github.com/google-deepmind/open_x_embodiment) · [项目页](https://robotics-transformer-x.github.io/) |
| [RT-2：将网络知识迁移到机器人控制的视觉语言动作模型](论文逐篇解读/P054.md) | 共同微调视觉语言任务与机器人轨迹，并将连续控制离散为动作token以研究语义迁移操作。 | [原文](https://arxiv.org/abs/2307.15818) · [项目页](https://robotics-transformer2.github.io/) |
| [GR-1：以大规模视频生成预训练增强视觉机器人操作](论文逐篇解读/P317.md) | 以Ego4D下一帧预测预训练共享时序模型，联合监督动作和未来图像，在CALVIN长程操作及Kinova Gen2真机上评测。 | [原文](https://arxiv.org/abs/2312.13139) · [代码](https://github.com/bytedance/GR-1) · [项目页](https://gr1-manipulation.github.io/) |
| [RT-1：面向大规模真实世界控制的机器人Transformer](论文逐篇解读/P052.md) | 语言调制视觉特征，TokenLearner 压缩六帧历史，带时间掩码的 Transformer 并行预测同一步的离散动作各维。 | [原文](https://arxiv.org/abs/2212.06817) · [项目页](https://robotics-transformer1.github.io/) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [ABC](https://github.com/amazon-far/abc) | VLA与通用操作策略 | ABC发布双臂YAM的ABC-130K真实操作数据，并配套扩散Transformer与VLM扩散动作头、H200训练流程、MuJoCo遥操作及真机任务评估，形成规模化行为克隆实验栈。 · [解读](论文逐篇解读/P321.md) |
| [ABot-Navigation](https://github.com/amap-cvlab/ABot-Navigation) | VLA与通用操作策略 | 把点目标、语言指令、物体目标、POI与行人跟随统一为自然语言条件导航；慢速Qwen视觉语言推理输出CoT及可通行/目标像素，快速动作专家解码连续SE(2)航点并异步闭环执行。 · [解读](论文逐篇解读/P280.md) |
| [ACoT-VLA](https://github.com/AgibotTech/ACoT-VLA) | VLA与通用操作策略 | 以显式粗参考轨迹和VLM层内隐式动作先验构成动作链式推理，条件化flow-matching动作头，提升长时程操作及扰动迁移表现。 · [解读](论文逐篇解读/P304.md) |
| [ACT](https://github.com/tonyzhaozh/act) | 模仿学习 | 以条件VAE和Transformer预测动作块，并通过时间集成平滑控制，连接双臂示范采集与策略部署流程。 · [解读](论文逐篇解读/P051.md) |
| [Act2Goal](https://finch.agibot.com/research/act-2-goal) | 目标图像条件机器人策略 | 用多尺度时间哈希组织近端稠密与远端稀疏未来状态并生成目标条件视频计划，再训练跨任务目标条件策略；官方展示仿真基准及真机在线适配任务。 · [解读](论文逐篇解读/P441.md) |
| [Being-H0](https://github.com/BeingBeyond/Being-H0) | VLA训练与部署 | 将相机、语言和机器人状态输入策略生成动作块，再连接本体接口执行并回收任务结果。 · [解读](论文逐篇解读/P165.md) |
| [BridgeVLA++](https://github.com/npucvr/BridgeVLA-Seq) | 带时空双记忆的操作策略 | 为BridgeVLA加入空间信息和时间记忆，提供预训练、真实机器人微调与评测，用于历史状态条件下的操作策略。 · [解读](论文逐篇解读/P204.md) |
| [CLIFT](https://thomaschen98.github.io/clift/) | VLA与通用操作策略 | 把部署后的真机轨迹转成优势标注的监督样本，经托管SFT接口迭代VLA，缓解权重封闭模型在接触操作中的任务适配不足。 · [解读](论文逐篇解读/P242.md) |
| [COSA 0.5](https://www.limxdynamics.com/cosa05v3/) | 人形机器人全身VLA系统 | 在43自由度Oli平台以低频语义系统和50Hz流匹配动作系统协同生成全身行为，并接入LimX-WBT执行及人类接管后的真机强化学习。 · [解读](论文逐篇解读/P469.md) |
| [DeepThinkVLA](https://github.com/OpenBMB/DeepThinkVLA) | VLA与通用操作策略 | 因果自回归生成具身CoT，再以双向并行动作槽输出动作块，并用任务成败稀疏奖励强化思维链与执行结果的因果联系。 · [解读](论文逐篇解读/P306.md) |
| [Diffusion Policy](https://github.com/real-stanford/diffusion_policy) | 机器人策略 | 以条件扩散生成未来动作轨迹，由视觉和本体观测引导去噪，并通过滚动动作窗口执行闭环控制。 · [解读](论文逐篇解读/P050.md) |
| [DriftingVLA](https://arxiv.org/abs/2608.29749) | VLA与通用操作策略 | 从噪声一次生成完整动作块，以PDTD对每个动作维的完整时序轨迹分别建立漂移几何，保留联合动作输出，在LIBERO、RoboTwin与双UR5真机验证精度和时延。 · [解读](论文逐篇解读/P325.md) |
| [DualManip](https://lichengxi1.github.io/Dualmanip) | VLA与通用操作策略 | DualManip用较慢的语义路径拆解任务并初始化交互点，再用实时RGB-D几何路径在物体移动或形变时更新模板对应关系和抓取接触位置；信息交互模块校验几何更新，必要时触发语义重规划。论文在六项真实操作任务中评估静态、单次变化和连续变化场景。 · [解读](论文逐篇解读/P355.md) |
| [DYNA-1](https://www.dyna.co/research/dyna-1) | 进展奖励驱动的操作系统 | 以任务进展评分模型辨别有效操作进度并驱动自主探索、错误恢复和训练数据筛选；将连续采集流切分为片段并标注子任务与进展状态。 · [解读](论文逐篇解读/P393.md) |
| [Fast-in-Slow](https://github.com/CHEN-H01/Fast-in-Slow) | VLA与机器人策略 | 以慢速系统规划任务并由快速策略执行操作，研究长时决策与实时动作的分层接口。 · [解读](论文逐篇解读/P432.md) |
| [Focus-VLWA](https://github.com/MachEmbodied/Focus-VLWA) | 模型与研究资源 | 结合视觉历史、未来世界状态与动作学习，提供双臂操作的数据处理、后训练和本地推理入口。 |
| [GalaxeaDP](https://github.com/OpenGalaxea/GalaxeaDP) | 星海图双臂移动操作扩散策略 | 以相机观测、机器人状态和任务条件生成连续动作块，提供双臂及移动操作扩散策略。 |
| [GalaxeaVLA](https://github.com/OpenGalaxea/GalaxeaVLA) | 星海图移动操作视觉语言动作模型 | 将视觉、语言和本体状态转为Galaxea机器人动作，并以Action Codec连接自回归推理与连续控制。 · [G0.5解读](论文逐篇解读/P162.md) |
| [GEN-0](https://generalistai.com/blog/gen-0) | 物理交互基础模型 | 以Harmonic Reasoning处理异步连续时间的感知与动作token并将视觉观察和身体动作统一到通用操作模型中；公司展示长程真实操作任务。 · [解读](论文逐篇解读/P172.md) |
| [GEN-1](https://generalistai.com/blog/gen-1) | 通用机器人动作模型 | 在GEN-0基础上扩展多模态实时动作生成；官方称基础预训练使用人类穿戴视角数据且不含机器人数据，之后按任务用约一小时机器人数据后训练。 · [解读](论文逐篇解读/P383.md) |
| [GEN-1.5](https://generalistai.com/blog/gen-1.5) | 物理提示条件的少样本动作模型 | 以30秒多模态上下文和100Hz动作轨迹支持单次物理提示及少样本任务适配；官方实验在10项短时操作任务上比较单提示零样本与约50条演示、10步梯度更新的少样本设置。 · [解读](论文逐篇解读/P384.md) |
| [GenieReasoner (UniFact)](https://geniereasoner.github.io/GenieReasoner/) | 具身推理与机器人动作统一模型 | 将视觉语言推理与机器人动作映射到共享离散空间联合预训练；FACT以流匹配解码离散动作token为高精度连续轨迹，ERIQ以6K以上问答样本评测具身推理。 · [解读](论文逐篇解读/P442.md) |
| [GigaBrain-0](https://github.com/open-gigaai/giga-brain-0) | VLA与通用操作策略 | GigaBrain-0.7以VLA为最终动作策略，将场景理解与子任务规划、未来视频/进度预测、MoT连续动作生成协同起来，使用异构轨迹和VLM数据预训练，并支持世界模型条件微调及经验强化。 · [解读](论文逐篇解读/P433.md) |
| [GR-1](https://github.com/bytedance/GR-1) | 视频生成预训练与多任务机器人操作 | 使用大规模第一人称视频预训练，并以联合动作与未来帧监督学习CALVIN及Kinova操作策略。 · [解读](论文逐篇解读/P317.md) |
| [GR-3](https://seed.bytedance.com/GR3) | 双臂移动机器人VLA | ByteDance Seed的GR-3以多模态协同架构联训视觉语言主干与Flow-Matching动作生成模块，部署于ByteMini移动双臂平台；技术报告覆盖新物体与新场景泛化、双臂柔性物体操作及长时程任务。 · [解读](论文逐篇解读/P414.md) |
| [GR-Dexter](https://byte-dexter.github.io/gr-dexter/) | 灵巧手遥操作与训练系统 | 以4B混合Transformer统一跨来源数据与双臂灵巧动作表示，生成双Franka FR3与21自由度灵巧手的操作动作。 · [解读](论文逐篇解读/P461.md) |
| [GR-RL](https://seed.bytedance.com/en/gr_rl) | 长时程灵巧操作策略 | 以进度价值筛选和多阶段强化学习推进长时程灵巧操作，并结合形态对称数据与在线RL训练通用策略。 · [解读](论文逐篇解读/P455.md) |
| [GraspVLA](https://github.com/PKU-EPIC/GraspVLA) | VLA与通用操作策略 | 在SynGrasp-1B合成抓取轨迹与互联网目标定位数据上联合训练VLM和流匹配动作专家，以PAG逐步预测二维目标框、三维抓取姿态和连续末端动作。评测包括真机开放类别抓取，以及改造后的LIBERO抓取子任务零样本测试。 · [解读](论文逐篇解读/P301.md) |
| [GVLA](https://airvlab.github.io/G-VLA/) | VLA与通用操作策略 | MiGA覆盖五类夹爪的多视角示范与策略标签，GVLA以三级夹爪提示和平台/夹爪双MoA条件化π0.5动作生成，提升四类抓取表现并支持UR5少样本迁移。 · [解读](论文逐篇解读/P326.md) |
| [HEX](https://github.com/Open-X-Humanoid/HEX) | VLA与通用操作策略 | HEX 用规范身体部位状态和形态感知 MoE 跨本体预测未来本体动力学，再以视觉语言条件和预测状态生成高层全身操作动作，由低层强化学习控制器保持平衡。 · [解读](论文逐篇解读/P262.md) |
| [HumanEgo](https://github.com/TX-Leo/HumanEgo) | VLA与通用操作策略 | 从人类第一视角视频恢复手物交互几何，以流匹配预测双臂末端动作块，并用三类未来状态目标强化少样本学习；四项WidowX实机任务平均成功率为92.5%，并测试跨相机与机械臂迁移。 · [解读](论文逐篇解读/P378.md) |
| [HY-Embodied-0.5-VLA](https://github.com/Tencent-Hunyuan/Hy-Embodied-0.5-VLA) | VLA与通用操作策略 | 以Hy-Embodied MoT骨干和连续流匹配Action Expert输出相对末端delta动作块，结合10K小时UMI预训练、跨本体部署、异步轨迹拼接及FlowPRO真实失败偏好优化。 · [解读](论文逐篇解读/P291.md) |
| [IronMind](https://xpeng-robotics.github.io/ironmind/) | VLA与通用操作策略 | 以相机坐标动作统一第一视角人类与异构机器人示范，预训练可共同优化动作流匹配及深度、语义、未来帧目标；推理仅输出动作，在IRON-R01上开展闭环实机评测。 · [解读](论文逐篇解读/P366.md) |
| [Isaac-GR00T / GR00T N1.7](https://github.com/NVIDIA/Isaac-GR00T) | 人形基础模型 | GR00T N1.7以视觉语言主干和扩散动作头生成机器人动作，提供LeRobot后训练、推理及ONNX/TensorRT导出。 · [GR00T N1 与 N1.7解读](论文逐篇解读/P060.md) |
| [JALA](https://github.com/BeingBeyond/JALA) | VLA与通用操作策略 | 以起止帧逆动力学提取latent action，与VLA遮蔽动作块的预测嵌入联合对齐，使7.5M实验室及野外人类视频参与动作预训练。 · [解读](论文逐篇解读/P307.md) |
| [LayerRoute](https://arxiv.org/abs/2609.06079) | VLA与通用操作策略 | LayerRoute按当前动作token状态对多个视觉语言主干层的特征动态加权，并令后续动作块直接读取早期动作表示；系统集成到StarVLA-π与π0.5。在LIBERO Long上分别提升7.2和3.6个百分点，Franka三项任务亦报告成功率提升。 · [解读](论文逐篇解读/P359.md) |
| [Light-O1](https://github.com/lightorigins/Light-O1) | 文本条件动作生成模型 | 公开预览仓库将文本指令映射为20 FPS的动作序列，单次输出按视频帧生成138维动作；GEAR-SONIC示例在MuJoCo中驱动G1。 · [解读](论文逐篇解读/P424.md) |
| [LingBot-VLA 1.0](https://github.com/Robbyant/lingbot-vla) | VLA与通用操作策略 | LingBot-VLA 1.0基于约2万小时、9种双臂机器人构型的真实遥操作数据，使用Qwen2.5-VL与连续动作专家联合预测50步动作块，并通过深度表征蒸馏提升空间操作。 · [解读](论文逐篇解读/P268.md) |
| [LingBot-VLA 2.0](https://github.com/Robbyant/lingbot-vla-v2) | VLA与通用操作策略 | LingBot-VLA 2.0以跨本体稀疏MoE、55维全身统一动作接口和当前/未来几何及因果视频特征蒸馏，训练生成机器人动作的VLA策略。 · [解读](论文逐篇解读/P265.md) |
| [Mind-1](https://www.mindon.tech/blog/mind-1/index.html) | 跨本体高速操作模型 | 以人类自然速度示范、分层多模态策略、连续动作意图和全身控制完成跨本体高速操作；官方报告推理32 ms、端到端77.5 ms，打包/分拣各3秒、叠衣服25秒。 |
| [N0-Foundation](https://github.com/neoteai/N0-Foundation) | VLA与通用操作策略 | N0-Foundation将视触觉采集、力场标定、OpenNeoData、NeoForce时序表征与NeoReal/NeoSim评测连接起来，使操作策略能够使用跨传感器一致的三轴接触力信息。 · [解读](论文逐篇解读/P322.md) |
| [Octo](https://github.com/octo-models/octo) | 通用策略 | 以Transformer和扩散动作头从多机器人数据学习通用策略，支持图像、语言、目标图像和模块化观测。 · [解读](论文逐篇解读/P056.md) |
| [OpenDM](https://github.com/dexmal/opendm) | 开放世界机器人控制VLA | 根据语言、图像和机器人状态生成动作序列，支持开放指令、长时操作与动态干扰，并适配仿真和指定本体后训练。 |
| [openpi](https://github.com/Physical-Intelligence/openpi) | VLA | 提供流匹配π0、快速自回归π0-FAST和π0.5的检查点、数据配置、微调与推理服务。 |
| [OpenVLA](https://github.com/openvla/openvla) | VLA | 视觉语言模型根据图像和指令生成机器人动作，并连接RLDS数据混合、策略微调、推理与部署流程。 · [解读](论文逐篇解读/P057.md) |
| [OpenVLA-OFT](https://github.com/moojink/openvla-oft) | VLA与通用操作策略 | 通过并行解码、动作分块、连续动作L1回归及可选腕部图像/本体状态微调OpenVLA，并在ALOHA扩展FiLM语言调制，使策略兼顾LIBERO成功率、动作生成吞吐与双臂实机执行。 · [解读](论文逐篇解读/P302.md) |
| [Pelican-VLA 0.5](https://github.com/Open-X-Humanoid/Pelican-VLA05) | VLA与通用操作策略 | 单一Qwen3-VL主干以BotTokens作为感知到动作的窄接口，并联合预测动作、未来图像潜变量和语言任务表示；动作输出是策略目标，未来帧为训练辅助监督。 · [解读](论文逐篇解读/P264.md) |
| [Qwen-RobotManip](https://github.com/QwenLM/Qwen-RobotManip) | 机器人操作基础模型 | 对齐异构本体的状态动作接口和示范数据，训练视觉语言条件连续动作块策略并迁移人类第一视角操作信息。 · [解读](论文逐篇解读/P258.md) |
| [Qwen-RobotNav](https://github.com/QwenLM/Qwen-RobotNav) | 具身导航策略模型 | 从图像历史和自然语言目标预测移动机器人航点，并由上层导航Agent组织记忆、子目标和执行循环。 · [解读](论文逐篇解读/P260.md) |
| [Rethink_VLA](https://github.com/BeingBeyond/Rethink_VLA) | VLA与通用操作策略 | 以受控MoT与flow-matching VLA实验比较四类末端坐标、异构本体数据累积配比、感觉dropout和分阶段优化，并提出真机匿名盲测协议。 · [解读](论文逐篇解读/P308.md) |
| [Robo-ValueRL](https://github.com/Open-X-Humanoid/Robo-ValueRL) | 操作强化学习框架 | 以历史条件价值模型估计任务进度，将进度转为动作质量标签，用质量条件一致性策略完成离线预训练，再通过带人工介入的真机回放与在线残差适配改进操作策略。 · [解读](论文逐篇解读/P468.md) |
| [ROVE](https://xpeng-robotics.github.io/rove/) | 人类干预增强的人形操作策略 | 将人类在机器人执行过程中的干预轨迹纳入强化学习训练，以改进人形机器人的操作策略和任务恢复能力。 · [解读](论文逐篇解读/P451.md) |
| [RynnBrain](https://github.com/alibaba-damo-academy/RynnBrain) | VLA与通用操作策略 | 在具身时空基础模型中加入显式3D物体框和接触点监督，并以81维分组遮罩与RTC构建G1、Astribot、Tianji-Wuji跨本体flow-matching动作策略。 · [解读](论文逐篇解读/P274.md) |
| [RynnVLA-001](https://github.com/alibaba-damo-academy/RynnVLA-001) | VLA与通用操作策略 | 在人类第一视角操作视频上联合学习未来帧与人体关键点轨迹，再以机器人示范训练动作块潜码预测。部署时由视觉语言模型生成潜码，经过机器人域ActionVAE解码为连续机器人动作序列。 · [解读](论文逐篇解读/P296.md) |
| [S1](https://skild.ai/blogs/s1) | 视频示范条件操作模型 | 将人类视频示范作为任务条件并从多来源情景数据预训练；推理时输入演示而不更新模型权重，借助示范上下文将目标动作迁移到机器人执行。 · [解读](论文逐篇解读/P390.md) |
| [ScaleNav](https://github.com/MachEmbodied/ScaleNav) | 模型与研究资源 | 先用无动作标注的互联网视频预训练导航先验，再以动作数据后训练，生成语言条件的局部导航动作；由理想汽车与高校团队合作研究。 |
| [Skild Brain](https://www.skild.ai/blogs/omni-bodied) | 跨本体通用机器人策略 | 在大量不同机器人形态与长时仿真交互上训练单一策略，并测试训练中未出现本体的零样本执行；失败轨迹可作为上下文提示加入后续尝试。 |
| [SmolVLA](https://huggingface.co/blog/smolvla) | VLA与通用操作策略 | 以SmolVLM2和流匹配Action Expert构建0.45B轻量VLA，在481个社区数据集上预训练，通过视觉token压缩、层跳过和异步动作队列降低推理等待，并评估LIBERO、Meta-World及SO100/SO101真机任务。 · [解读](论文逐篇解读/P303.md) |
| [Spirit-v1.5](https://github.com/Spirit-AI-Team/spirit-v1.5) | 千寻智能具身操作基础模型 | 根据视觉、语言和机器人状态生成操作动作，面向多任务及真实场景泛化研究。 |
| [The Gaussian Is Enough](https://cxu-tri.github.io/non_gaussian_FT/) | VLA与通用操作策略 | 该研究对七种动作先验、五档微调数据比例和三个行为模型开展仿真与硬件对照，发现通常高斯先验已足够，约5%示教数据时嵌入扰动先验可提高成功率。 · [解读](论文逐篇解读/P351.md) |
| [TurboVLA](https://github.com/H-EmbodVis/TurboVLA) | 不经大型语言模型中枢的动作生成 | 将视觉语言条件直接连接轻量动作策略，提供训练、评测和模型入口，面向无需大型语言模型中枢的动作生成。 · [解读](论文逐篇解读/P208.md) |
| [UCAG-P](https://github.com/Public-BOTs/ucag-p) | VLA与通用操作策略 | 以相机坐标中的腕部/末端和抓取中心轨迹作为跨本体共享动作，再结合标定、Jacobian和本体状态翻译为执行命令，统一训练人类、单臂、双臂和人形数据。 · [解读](论文逐篇解读/P324.md) |
| [UnifoLM-VLA-0](https://github.com/unitreerobotics/unifolm-vla) | 宇树视觉语言动作训练与部署框架 | 将LeRobot数据转换为HDF5和RLDS，连接多数据集训练、LIBERO评测、服务推理与G1部署。 |
| [UnifoLM-WLA-1.0](https://github.com/unitreerobotics/unifolm-wla) | 人形机器人基础模型 | Unitree仓库公开约6B参数的人形机器人基础模型，以多模态交互式世界建模支持桌面与全身操作；官方介绍使用约2500小时实机数据并覆盖64项任务，同时提供动作专家训练、模型服务和微调入口。 |
| [UniPi](https://universal-policy.github.io/) | 文本引导视频规划与动作解码 | 从任务语言与当前图像生成未来视觉计划，再由独立逆动力学模型解码可执行动作。 · [解读](论文逐篇解读/P316.md) |
| [video-prediction-policy](https://github.com/roboterax/video-prediction-policy) | 视频预测表征机器人策略 | 先将视频扩散模型微调为图像与语言条件的操作视频预测模型，再以其预测性视觉表征为条件学习隐式逆动力学，通过扩散Transformer策略生成动作序列。仓库提供视频模型、动作模型训练及CALVIN评测流程。 · [解读](论文逐篇解读/P318.md) |
| [VINE](https://github.com/AgibotTech/vine-code) | 模型与研究资源 | 重构流匹配策略的插值状态，使价值梯度稳定参与生成式控制策略后训练；代码连接生成策略与离线强化学习优化。 · [解读](论文逐篇解读/P184.md) |
| [VIPA-VLA](https://github.com/BeingBeyond/VIPA-VLA) | VLA与通用操作策略 | 用人手与物体米制空间标注、三维关系问答及离散腕部轨迹预训练双编码器VLA，再以flow-matching DiT适配机器人动作块。 · [解读](论文逐篇解读/P309.md) |
| [WALL-X](https://github.com/X-Square-Robot/WALL-X) | VLA与通用操作策略 | 以 Mixture-of-Transformers 路由视觉语言与动作专家，通过离散动作 token 梯度桥接预训练主干，再用连续流匹配动作专家形成多本体部署策略。 · [解读](论文逐篇解读/P298.md) |
| [WholeBodyVLA](https://github.com/OpenDriveLab/WholebodyVLA) | 人形VLA | 从无动作标注的第一视角视频学习潜在动作，将视觉语言条件解码为双臂动作和运动命令，用于视频驱动的机器人动作生成。 · [解读](论文逐篇解读/P097.md) |
| [X-Tokenizer](https://github.com/X-Square-Robot/X-Tokenizer) | VLA与通用操作策略 | 用语义残差量化将跨本体连续delta动作分层为离散意图码和执行残差，并以动作掩码预测、冻结VLM对齐和下一帧特征预测塑造VLA表征。 · [解读](论文逐篇解读/P293.md) |
| [X-TouchMind V1](https://xenserobotics.com/article/387/detail/25) | 触觉具身基础模型 | 将视觉、语言、触觉、动作和本体状态统一建模：System 2理解任务语义，System 1生成动作与轨迹，System 0以触觉和本体反馈高频修正接触执行；配套TacVerse 1k数据生产体系。 |
| [Xiaomi-Robotics-0](https://github.com/XiaomiRobotics/Xiaomi-Robotics-0) | VLA与通用操作策略 | 从图像、语言和本体状态生成双臂连续动作块，以流匹配和延迟前缀条件的异步拼接维持实时执行，并在仿真及LEGO分拣、毛巾折叠真机任务评测。 · [解读](论文逐篇解读/P286.md) |
| [Xiaomi-Robotics-1](https://github.com/XiaomiRobotics/Xiaomi-Robotics-1) | VLA与通用操作策略 | 以超过10万小时UMI第一视角真实操作轨迹和自动状态变化标注预训练VLM—DiT连续动作策略，再通过跨本体后训练适配机器人操作。 · [解读](论文逐篇解读/P287.md) |
| [XR-1](https://github.com/Open-X-Humanoid/XR-1) | VLA与通用操作策略 | 以视觉动态分支和机器人运动分支联合训练离散 UVMC，再将联合码作为 VLA 辅助预测目标，分三阶段完成跨本体预训练、动作学习和目标任务微调。 · [解读](论文逐篇解读/P263.md) |
| [τ0-VLA](https://github.com/sii-research/tau-0-vla) | 分层VLA与世界模型 | 高层Proposal根据三视角观察与任务记忆预测下一子任务，World Model根据当前观察和子任务生成目标图像，低层VLA输出机器人动作。仓库包含高层组件使用示例、低层训练与推理、LIBERO后训练及评测流程。 · [解读](论文逐篇解读/P201.md) |

[返回本页导航](#本页导航)

## 世界动作模型（WAM）

在观测和任务条件下联合学习动作与未来世界，通过世界预测支持动作生成、候选评估或闭环规划；部分方法部署时仅运行动作分支。

**76** 篇论文／报告 · **43** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [N₀-TWAM：用视触觉预测与实时指尖反馈生成动作](论文逐篇解读/P712.md) | 把未来接触预测与当前指尖力图分两路送入动作生成，输出末端目标和夹爪指令，并依据接触变化切换操作阶段。 | [原文](https://arxiv.org/abs/2607.23783) · [代码](https://github.com/neoteai/N0-TWAM) · [项目页](https://research.neoteai.com/n0-twam/) |
| [ABot-M0.5：统一移动与操作的世界动作模型](论文逐篇解读/P277.md) | 以未来视频潜变量、帧级视觉latent action、移动/操作可执行动作构成三级WAM级联；双层MoT解耦模态与异构动作，Dream Forcing使用模型自生成未来训练逆动力学。 | [原文](https://arxiv.org/abs/2607.00678) · [代码](https://github.com/amap-cvlab/ABot-Manipulation) |
| [AIM：空间价值图引导的世界动作建模](论文逐篇解读/P430.md) | 基于Wan2.2联合预测未来视频、对齐的空间价值图和连续动作，以意图因果注意力限制动作通过价值图读取未来信息，并冻结世界分支以价值投影奖励GRPO后训练动作头。 | [原文](https://arxiv.org/abs/2604.11135) · [代码](https://github.com/Agentic-Intelligence-Lab/AIM) |
| [AR-WAM：视觉条件与Agent协作的世界动作策略](论文逐篇解读/P349.md) | AR-WAM以目标框和原子操作token取代策略端自然语言，联合输出可监督的目标理解、压缩未来场景latent与动作块；Agent通过detect/execute/query接口提供高层指令并管理长程记忆。 | [原文](https://arxiv.org/abs/2609.23578) |
| [Being-H0.7：第一视角视频预训练的潜在世界动作模型](论文逐篇解读/P314.md) | 通过训练期未来观测后验与当前上下文先验的潜在表示对齐，学习未来感知动作推理；部署时先验分支直接生成动作块，支持多本体操作。 | [原文](https://arxiv.org/abs/2605.00078) · [代码](https://github.com/BeingBeyond/Being-H) · [项目页](https://research.beingbeyond.com/being-h07) |
| [LingBot-VA 1.0：因果视频—动作联合建模与机器人控制](论文逐篇解读/P255.md) | 视频潜变量流与机器人动作流在双流Transformer中交替建模，模型既预测动作也预测动作条件下的未来画面；仓库开放权重、RoboTwin与LIBERO后训练数据、训练和推理脚本，可检查世界预测怎样与策略输出共享表示但保持独立输出。 | [原文](https://arxiv.org/abs/2601.21998) · [代码](https://github.com/Robbyant/lingbot-va) · [项目页](https://technology.robbyant.com/lingbot-va) |
| [CloudRobo-WM：联合预测视觉、几何与机器人动作](论文逐篇解读/P561.md) | 用共享模型学习未来画面、几何和语义及本体动作，并通过有效性掩码兼容视角与标注不完整的训练数据。 | [原文](https://github.com/Barry-Liang/CloudRobo-WM/blob/main/Cloudrobo_WM_20261113.pdf) · [代码](https://github.com/Barry-Liang/CloudRobo-WM) · [项目页](https://www.huaweicloud.com/product/cloudrobo.html) |
| [Contact-WAM：同时预测插接几何、触觉与动作](论文逐篇解读/P682.md) | 以独立触觉专家联合建模外观、点图、语义、触觉与动作，单次前向ODE解码动作块；UR5e插USB和网线分别成功27/30、24/30，无触觉降至9/30、8/30。 | [原文](https://arxiv.org/abs/2612.01086) · [项目页](https://roboforce-ai.github.io/contact-wam/) |
| [Latent Foresight：用潜在状态预测筛选兼顾任务进度与抓握稳定的动作](论文逐篇解读/P684.md) | 用动作条件端点预测评估视觉进度，联合身体与手部时序先验筛选候选块；SIMPLE十任务成功率89.7%，G1标准与未见配置分别为60/70、46/70。 | [原文](https://arxiv.org/abs/2611.04839) · [项目页](https://ju6276.github.io/Action-Grounded-Foresight/) |
| [Cosmos Policy：基于视频扩散的机器人策略与规划](论文逐篇解读/P254.md) | 将Cosmos视频生成主干后训练为 visuomotor policy，并扩展未来观测和值预测以支持候选动作规划。 | [原文](https://arxiv.org/pdf/2601.16163) · [代码](https://github.com/NVlabs/cosmos-policy) · [项目页](https://research.nvidia.com/labs/dir/cosmos-policy/) |
| [CoT-WAM：用连续计划潜变量连接语义规划与世界动作模型](论文逐篇解读/P575.md) | 以受文本和目标图像监督的连续意图连接视觉语言模型与世界动作模型。 | [原文](https://arxiv.org/abs/2611.23803v1) |
| [CoTacWAM：让腕部视觉与触觉共用接触语义](论文逐篇解读/P607.md) | 联合建模腕部图像和指端触觉的共享接触语义，将表征用于动作预测、缺失模态执行与失败重试。 | [原文](https://arxiv.org/abs/2611.34117v1) |
| [DELE-w0.5：用未来状态辅助训练，部署时直接生成动作](论文逐篇解读/P193.md) | 训练时联合动作与未来视觉潜变量，部署时移除未来分支以直接生成双臂操作动作。 | [原文](https://arxiv.org/abs/2608.22067) · [项目页](https://deepleap-x.com/research/dele-w0.5) |
| [Delta-0：世界动作模型驱动的全身移动操作](论文逐篇解读/P249.md) | 将潜在世界动作模型与学习型全身控制器连接，以人体数据预训练、仿真评测和实机RL后训练完成家庭移动操作。 | [原文](https://deltai.com/en/blog/delta-0) |
| [DexWorldModel：以因果潜变量世界模型自动学习具身任务](论文逐篇解读/P406.md) | 用DINOv3潜视觉状态与共享Mixture-of-Transformers联合生成未来状态和动作，以双态测试时记忆隔离真实历史与想象分支，并用SAI将部分去噪与实机执行重叠。EmbodiChain是配套仿真数据与场景生成项目；论文在RoboTwin仿真和四类零样本Sim2Real操作任务评测DexWorldModel。 | [原文](https://arxiv.org/abs/2604.16484) · [项目页](https://en.dexforce.com/core.html) |
| [DIAL：潜在世界建模解耦意图与动作](论文逐篇解读/P310.md) | System-2以VLM query预测未来ViT视觉latent，System-1以当前-未来latent差异和本体状态驱动DiT flow matching生成动作，并经warmup后端到端联合优化。 | [原文](https://arxiv.org/abs/2603.29844) · [代码](https://github.com/xpeng-robotics/DIAL) · [项目页](https://xpeng-robotics.github.io/dial) |
| [DiT4DiT：联合视频动力学与动作生成的泛化机器人控制](论文逐篇解读/P313.md) | 联合flow matching生成未来视频latent与机器人动作，并抽取视频DiT去噪中间特征条件化动作DiT，在LIBERO、RoboCasa-GR1和Unitree G1评测空间操作及分布变化泛化。 | [原文](https://arxiv.org/abs/2603.10448) · [代码](https://github.com/Mondo-Robotics/DiT4DiT) |
| [DualWAM：异步全局规划与局部闭环修正](论文逐篇解读/P346.md) | DualWAM用高噪声System 2异步生成长时程全局世界动作计划，并让低噪声腕部System 1基于新观测精修时间对齐局部视频与动作窗口，在真实双本体任务上评测成功率和时延。 | [原文](https://arxiv.org/abs/2609.24868) · [项目页](https://steveouo.github.io/DualWAM-Web/) |
| [Dyna-2：百万小时人类视频预训练的世界动作模型](论文逐篇解读/P361.md) | 以百万小时第一视角人类视频共同训练未来视频与动作预测，研究数据规模对跨本体迁移的影响；动作策略经机器人示范后训练执行双臂、灵巧手和半人形操作。 | [原文](https://www.dyna.co/dyna-2) |
| [Fast-WAM：保留视频共训练，部署时跳过未来想象](论文逐篇解读/P198.md) | 保留训练期视频动作共训并在测试时跳过未来视频生成，比较世界动作模型直接控制与想象推演。 | [原文](https://arxiv.org/abs/2603.16666) · [代码](https://github.com/yuantianyuan01/FastWAM) · [项目页](https://yuantianyuan01.github.io/FastWAM/) |
| [Flex-π：让同一个世界动作模型按计算预算选择输出流](论文逐篇解读/P206.md) | 联合去噪RGB、三维、语义和动作流，并以流丢弃支持不同计算配置下的机器人操作推理。 | [原文](https://arxiv.org/abs/2608.10860) · [代码](https://github.com/geyan21/flex-pi) · [项目页](https://flex-pi.github.io/) |
| [G0.7：用长时视觉上下文和快速动作解码执行操作](论文逐篇解读/P600.md) | 用长历史和人类第一视角视频扩展 Fast-WAM，在部署时直接解码动作块。 | [原文](https://arxiv.org/abs/2611.31822v2) · [项目页](https://www.galaxea-ai.com/model-g07.html) |
| [GE-Act 2.0：用单步未来状态和行为兼容性训练WAM](论文逐篇解读/P195.md) | 结合控制导向表征、未来视觉规划和逆动力学利用异构数据，研究世界动作模型预训练与规模化。 | [原文](https://arxiv.org/abs/2609.05588) · [项目页](https://ge-act-v2.github.io/) |
| [GigaWorld-Policy-0.5：将未来视觉监督留在训练、动作留给部署](论文逐篇解读/P270.md) | GigaWorld-Policy-0.5在训练期以动作块和动作条件未来视觉联合学习WAM，在推理期仅解码动作；MoT拆分视觉专家和轻量动作专家，配合KV缓存、编译运行时与AutoResearch优化延迟和训练配置。 | [原文](https://arxiv.org/abs/2607.13960) · [代码](https://github.com/open-gigaai/giga-world-policy) · [项目页](https://open-gigaai.github.io/giga-world-policy/) |
| [GR00T 2：从未来视频与动作共预测到人形全身执行](论文逐篇解读/P511.md) | 联合预测未来视频与动作；Turbo在G1机载生成全身运动token，由SONIC转换为关节目标。 | [技术报告](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf) · [项目页](https://research.nvidia.com/labs/gear/gr00t-2/) |
| [HiMem-WAM：记忆门控的分层世界动作模型](论文逐篇解读/P428.md) | 以光流和变分tokenizer学习低层动作潜变量，再按技能边界形成高层潜变量；Qwen3-VL规划器通过边界门控读写任务记忆，并由执行器将技能展开为机器人动作块。论文作者机构含INFIFORCE。 | [原文](https://arxiv.org/abs/2606.10363) · [代码](https://github.com/Agentic-Intelligence-Lab/HiMem-WAM) |
| [Hydra-0：以图像动作流连接世界预测与机器人控制](论文逐篇解读/P202.md) | 以Action Flow连接视频预测与控制，并对齐人手、夹爪和不同机器人本体的视觉运动接口。 | [原文](https://arxiv.org/abs/2608.18077) · [代码](https://github.com/nvidia-isaac/video_to_data) · [项目页](https://nvidia-isaac.github.io/video_to_data/hydra-0/) |
| [Innata-0：让世界动作模型与智能体共用任务状态](论文逐篇解读/P639.md) | 针对长程操作中模型动作与任务进度脱节的问题，共同设计世界动作模型和智能体，以状态验证与恢复协调执行。 | [原文](https://arxiv.org/abs/2611.30254) · [代码](https://github.com/baai-eai/innata-framework-inference) · [项目页](https://baai-eai.github.io/innata-0/) |
| [INTACT：从当前画面和目标画面直接求出动作](论文逐篇解读/P408.md) | 用同一段动作同时监督局部状态变化和较远目标对应的动作。直接模式从当前图与目标图生成动作块，真机每执行一块就重新观察。 | [原文](https://arxiv.org/abs/2607.26056) · [代码](https://github.com/zju3dv/INTACT-JEPA) · [项目页](https://lab.roboparty.com/projects/intact) |
| [JEPA-WAM：用操作前后的联合表征监督动作生成](论文逐篇解读/P724.md) | 将操作前后的画面编码成保留局部对应关系的训练目标，让转移预测改善动作特征。真机执行时只走动作生成路径。 | [原文](https://arxiv.org/abs/2608.09381) · [代码](https://github.com/SpriteWithoutIce/JEPA_WAM) · [项目页](https://spritewithoutice.github.io/JEPA_WAM/) |
| [Kairos 3.2：让世界动作模型按不同粒度指令执行](论文逐篇解读/P685.md) | 以指令树和Latent2Real联合32维latent与256维物理动作监督；第一视角预训练从5万扩至20万小时后，G1十任务少样本成功率由46.4%升至75.0%。 | [原文](https://arxiv.org/abs/2612.00978) · [代码](https://github.com/kairos-agi/kairos32) · [项目页](https://kairos-agi.github.io/kairos32_website/) |
| [Kairos：面向物理AI的遗憾感知世界动作栈](论文逐篇解读/P285.md) | 以控制充分状态统一VLM理解、未来视频生成和动作轨迹预测，并用局部/中程/全局混合时间记忆与分阶段人类、机器人数据训练世界动作策略。 | [原文](https://arxiv.org/abs/2606.16533) · [代码](https://github.com/DAXIAORobotics/kairos) |
| [Language-Forcing：让未来视觉特征对齐任务进展](论文逐篇解读/P620.md) | 以当前和真实未来画面的任务进展描述监督世界动作模型，使未来视觉特征更关注任务相关变化。 | [原文](https://arxiv.org/abs/2610.23894) |
| [LDA-1B：让不同质量的具身数据共同训练视觉预测与机器人动作](论文逐篇解读/P174.md) | 按数据监督字段组合策略、正逆动力学和视觉预测任务，学习潜在动力学并生成机器人动作块。 | [原文](https://arxiv.org/abs/2602.12215) · [代码](https://github.com/jiangranlv/LDA-1B) · [项目页](https://pku-epic.github.io/LDA/) |
| [LeWAM：联合学习动作分布与状态转移](论文逐篇解读/P726.md) | 联合训练动作分布和状态转移。给目标图时可用预测终点优化多条候选；实机模仿任务直接输出关节目标，每次执行半段。 | [原文](https://arxiv.org/abs/2610.12818) · [代码](https://github.com/MinghaoFu/lewam) · [项目页](https://le-wam.github.io/) |
| [Liber-0：用手套实测动作和视觉预测迁移人类操作](论文逐篇解读/P617.md) | 先用人类视频学习视觉演化，再用手套实测动作与机器人示范共同训练动作和未来画面。 | [原文](https://www.liberai.com/blog/liber0/) |
| [Long-WAM：扩展世界动作模型的历史上下文](论文逐篇解读/P493.md) | 以长历史自回归未来视觉表征条件化动作专家，并通过流式编码、缓存和异步执行支持低延迟世界动作推理。 | [原文](https://arxiv.org/abs/2610.10528) · [代码](https://github.com/NVlabs/LongLive/tree/main/Long-WAM) · [项目页](https://nvlabs.github.io/LongLive/Long-WAM/) |
| [MachEmbodied-U0：协同任务理解、未来预测与动作生成](论文逐篇解读/P233.md) | ME-U0以理解专家预测子任务和交互区域，再与生成专家联合预测未来视觉状态及机器人动作，用多模态预训练支持操作策略。 | [原文](https://arxiv.org/abs/2609.25627) · [代码](https://github.com/MachEmbodied/ME-U0) · [项目页](https://machembodied.com/ME-U/ME-U0.html) |
| [AGRA：让世界模型表征服务机器人动作](论文逐篇解读/P452.md) | 将语义特征与视频生成表示对齐；在实机取放与蒸锅操作中，分别对照语义、实例和属性泛化成功率。 | [原文](https://arxiv.org/abs/2606.12217) · [项目页](https://xpeng-robotics.github.io/agra/) |
| [MAWAM：联合预测多机器人动作与未来视角](论文逐篇解读/P595.md) | 用跨机器人注意力联合生成动作块与未来视角，并保留独立控制接口。 | [原文](https://arxiv.org/abs/2611.25105v1) · [项目页](https://research.nvidia.com/labs/lpr/mawam/) |
| [ME-Dex 1.0：让世界动作模型联合预测视觉、触觉与动作](论文逐篇解读/P234.md) | ME-Dex把异构触觉映射到统一手部表示，并用视频、触觉和动作专家联合预测未来接触与动作，扩展世界动作模型的物理反馈。 | [原文](https://arxiv.org/abs/2609.21449) · [代码](https://github.com/MachEmbodied/ME-Dex-1.0) · [项目页](https://machembodied.com/ME-Dex/ME-Dex1.0.html) |
| [MotionWAM：面向实时人形移动操作的基座世界动作模型](论文逐篇解读/P081.md) | 以双DiT联合建模未来视觉和全身动作序列，面向实时人形移动操作与长程控制。 | [原文](https://arxiv.org/abs/2606.09215) |
| [MotuBrain：联合预测未来视觉与机器人动作](论文逐篇解读/P250.md) | 用三流Transformer联合生成未来视觉与相对末端动作，经异构数据预训练和异步动作块执行完成跨本体及长程操作。 | [原文](https://arxiv.org/abs/2604.27792) · [项目页](https://www.genspi.com/en/motubrain/) |
| [Motus2：把策略、动作条件世界模型和价值评估放进一个闭环](论文逐篇解读/P197.md) | 共享策略、视觉模拟器和评估器，利用成功与失败交互支持灵巧操作候选规划和模型式学习。 | [原文](https://arxiv.org/abs/2608.30237v2) · [项目页](https://motus-robotics.github.io/motus2/) |
| [LingBot-VA 2.0：原生因果视频—动作预训练](论文逐篇解读/P256.md) | 以原生因果视频—动作预训练和高层任务规划处理跨本体机器人操作，通过异步动作块执行提升闭环响应。 | [原文](https://arxiv.org/abs/2607.08639) · [代码](https://github.com/Robbyant/lingbot-va) · [项目页](https://technology.robbyant.com/lingbot-va-v2) |
| [Natura-1：从人类视频重建手部动作到灵巧操作](论文逐篇解读/P616.md) | 把视频重建的手与身体运动和语言、视觉组织成长轨迹，联合学习未来图像与动作，再用机器人数据适配灵巧操作。 | [原文](https://www.naturewill.ai/blog/natura-1/report) · [项目页](https://www.naturewill.com/blog/natura-1?lang=zh-CN) |
| [Open-HumanWAM：把第一视角人类经验扩展到五万小时](论文逐篇解读/P512.md) | 对齐五万小时第一视角人类视频的双手动作和语言，比较纯人类预训练、机器人后训练和混合数据配方。 | [原文](https://arxiv.org/abs/2611.06817v3) |
| [OpenWAM：把世界动作模型拆成可控的预训练实验](论文逐篇解读/P194.md) | 将视频骨干、动作专家、注意力和数据配方模块化，系统比较跨本体世界动作模型预训练设计。 | [原文](https://arxiv.org/abs/2609.07398) · [代码](https://github.com/OpenWAM-Official/OpenWAM) · [项目页](https://openwam-official.github.io/) |
| [TempoWAM：按任务进度调整动作块执行](论文逐篇解读/P347.md) | 每个动作块先执行短前缀，再预测下一段的进度增量，决定继续执行或提前重规划；主干参数保持冻结。 | [原文](https://arxiv.org/abs/2608.09492) |
| [Riemann-1.0：在同一因果模型中学习机器人动作与未来视觉](论文逐篇解读/P177.md) | 以因果Action/Video DiT共同建模未来视觉与机器人动作，并用本体专属头执行长程操作。 | [原文](https://arxiv.org/pdf/2608.27033) · [项目页](https://riemann-dynamics.github.io/Riemann-1.0-Website/) |
| [Rolling-WAM：跨重规划周期滚动细化世界与动作预测](论文逐篇解读/P227.md) | 在滑动窗口内跨重规划周期复用视频—动作去噪状态，以滚动想象降低WAM推理延迟并保持闭环操作表现。 | [原文](https://arxiv.org/abs/2609.30247) · [代码](https://github.com/zyinghua/Rolling-WAM) · [项目页](https://rolling-wam.github.io/) |
| [SimpleWAM：面向端侧部署的时序世界动作模型](论文逐篇解读/P251.md) | 用训练期未来RGB、深度和语义监督增强表征，以早期历史融合、目标定位和进度感知动作块执行实现两步去噪的端侧机器人控制。 | [官方发布原文](https://mp.weixin.qq.com/s/QSq8s1sAYY-8peBm1z9YSQ) · [项目仓库](https://github.com/S-RobotsHub/SimpleWAM) |
| [Thinker-WM：共享RGB、度量深度与动作的统一具身世界模型](论文逐篇解读/P501.md) | 以共享UDT联合建模RGB、度量深度与20维相对末端动作，通过分阶段训练支持视频动作联合生成、未来预测、策略推理及跨模态条件生成；EWMBench总体4.66，RoboTwin turn_switch双向深度仿真成功率75.0%。 | [原文](https://arxiv.org/abs/2610.18447) · [代码](https://github.com/UBTECH-Robot/Thinker-WM) · [项目页](https://thinkercosmos.ubtrobot.com/thinker-wm) |
| [TouchWAM：统一不同灵巧手的触觉与动作，用接触预测纠正抓取偏差](论文逐篇解读/P710.md) | 对齐不同灵巧手的触觉区域与动作坐标，联合预测视频、触觉和动作。真机评测触觉输入，仿真检验受扰后的快速纠偏。 | [原文](https://arxiv.org/abs/2612.09653) · [代码](https://github.com/PhanesAI/TouchWAM) · [项目页](https://touchwam.phanes-ai.com/) |
| [Lumo-2：对齐潜在世界动力学与机器人动作](论文逐篇解读/P328.md) | Lumo-2 通过三阶段训练将潜在世界动力学、视觉语言语义与机器人动作逐步对齐，在统一多模态Transformer中基于历史观测生成未来条件化动作块。 | [原文](https://arxiv.org/abs/2607.11270) · [项目页](https://www.astribot.com/research/Lumo2) |
| [X-WAM：异步去噪的统一四维世界动作建模](论文逐篇解读/P305.md) | 以Wan2.2视频先验联合生成多视角未来RGB、深度、状态与动作，并用轻量深度支路和异步噪声采样兼顾几何精度与动作响应速度。 | [原文](https://arxiv.org/abs/2604.26694) · [代码](https://github.com/sharinka0715/X-WAM) · [项目页](https://sharinka0715.github.io/X-WAM/) |
| [UniT：跨本体统一物理语言与世界建模](论文逐篇解读/P311.md) | 以共享RQ-VAE离散动作词汇对齐人类与机器人，通过跨重建支撑VLA动作生成和动作条件未来视频预测，并在RoboCasa、DROID及IRON人形机器人评测迁移效果。 | [原文](https://arxiv.org/abs/2604.19734) · [代码](https://github.com/xpeng-robotics/UniT) · [项目页](https://xpeng-robotics.github.io/unit/) |
| [WALL-WM：事件对齐的视频—动作世界模型](论文逐篇解读/P300.md) | 以可变时长语义事件为单位联合去噪生成多视角未来视频与末端动作，通过Wan视频塔、动作DiT、跨视角几何交互及Staircase潜在推理支持事件式和定长VLA两种执行，并在双臂真机与RoboTwin评测。 | [原文](https://arxiv.org/abs/2606.01955) · [代码](https://github.com/X-Square-Robot/wall-wm) · [项目页](https://github.com/X-Square-Robot/WALL-X) |
| [IF1001：用任务进度路由家庭操作策略](论文逐篇解读/P529.md) | 用视觉历史和进度估计选择 Cosmos 3 的任务组或技能适配器。 | [原文](https://arxiv.org/abs/2611.13818) |
| [WAM-TTT：用无标注人类视频在部署前调整世界动作模型](论文逐篇解读/P173.md) | 通过观看无标注人类视频更新轻量快速记忆，条件化冻结世界动作模型执行跨本体操作。 | [原文](https://arxiv.org/abs/2607.06988) |
| [R2-WAM：系统比较世界动作模型的视觉表征与融合方式](论文逐篇解读/P504.md) | 在统一协议下比较13种视觉编码器和REPA、门控交叉注意力、通道拼接、Token拼接、独立Feature Expert五种融合方式；DINOv3+UniTok+V-JEPA 2.1通道拼接配方在RoboCasa达84.7%、RoboTwin达92.8%，并提升Galbot G1真机任务表现。 | [原文](https://arxiv.org/abs/2610.13024) · [项目页](https://kailiu18.github.io/R-2WAM.github.io/) |
| [WholeBodyWAM：以统一全身控制语义扩展世界动作模型](论文逐篇解读/P226.md) | 保留预训练WAM视觉—操作先验，以56维统一全身控制语义和可操作性门控协调不同人形全身控制器。 | [原文](https://arxiv.org/abs/2609.16644) · [项目页](https://wholebodywam.github.io/) |
| [DreamZero：作为零样本策略的世界动作模型](论文逐篇解读/P113.md) | 联合自回归生成未来视觉与机器人动作，并以新观测滚动校正，用作零样本操作策略。 | [原文](https://arxiv.org/abs/2602.15922) · [代码](https://github.com/dreamzero0/dreamzero) · [项目页](https://dreamzero0.github.io/) |
| [World-Action Models 综述：从预测世界到生成可执行动作](论文逐篇解读/P211.md) | 从表示、转移建模、动作接口、架构、训练、数据和规模化整理机器人世界动作模型研究。 | [原文](https://arxiv.org/abs/2609.16074) · [项目页](https://rcl-robotics.github.io/Awesome-World-Action-Models/) |
| [WorldBridge：通过视频与动作联合建模提升任务泛化](论文逐篇解读/P560.md) | 分开检验新任务的视频预测泛化和动作执行泛化，用视频与动作联合建模研究两者之间的转换。 | [原文](https://arxiv.org/abs/2610.40748v1) · [项目页](https://worldbridge-jd.github.io/) |
| [XPACE：联合动作与未来世界建模](论文逐篇解读/P448.md) | 共享视频骨干联合预测机器人动作和未来视频，并作为动作条件模拟器合成偏离—恢复经验；IRON三项实机任务各20次，平均成功率68.3%、进度0.84。 | [原文](https://arxiv.org/abs/2609.17372) · [项目页](https://xpeng-robotics.github.io/xpace/) |
| [Z-sight：在原生视觉潜空间联合生成未来与动作](论文逐篇解读/P596.md) | 在策略视觉编码器的空间令牌域联合去噪未来特征与连续动作，无需像素解码。 | [原文](https://arxiv.org/abs/2611.24940v1) · [项目页](https://junjieye.com/Z-sight/) |
| [ZERITH V2.5：让视频预测表征服务机器人动作学习](论文逐篇解读/P574.md) | 用多噪声水平的预测任务适配视频模型，再联合训练动作策略，检验视频预训练对控制的收益。 | [原文](https://arxiv.org/abs/2611.23746v1) · [代码](https://github.com/ZERITH-ZLab/ZERITH-V2.5) · [项目页](https://www.zerith.com/blog/zerith-2-5/) |
| [Zero-WAM：让人类视频成为未见任务的上下文指令](论文逐篇解读/P186.md) | 把人类示范视频作为上下文任务条件，联合预测机器人未来视觉与动作而不更新模型参数。 | [原文](https://arxiv.org/abs/2608.26103) · [项目页](https://robbyant-research.github.io/Zero-WAM/) |
| [ZimaBlue：让大规模无动作视频进入可部署的WAM](论文逐篇解读/P196.md) | 以因果视频预训练、视频动作中训练和目标机器人后训练，把第一视角视频用于通用操作策略。 | [原文](https://arxiv.org/abs/2609.00188) · [项目页](https://github.com/ZimaBlue-WAM/ZimaBlue) |
| [τ0-WM：联合生成动作、预测未来并在执行前评估候选](论文逐篇解读/P445.md) | 共享视频扩散骨干提供动作与未来联合预测、候选动作条件模拟器及任务进展估计；约27,300小时异构数据训练，并用RCS筛选和LAR重生成改进测试时动作。在不允许重试的纸巾/笔入盒评测中，RCS+LAR平均成功率0.60。 | [原文](https://arxiv.org/abs/2606.01027) · [代码](https://github.com/sii-research/tau-0-wm) · [项目页](https://finch.agibot.com/research/tau0-wm) |
| [ω-0：以潜在未来表征驱动人形全身移动操作](论文逐篇解读/P327.md) | ω-0 以任务语言、视觉和本体状态为条件，联合预测动作潜变量及未来观测嵌入，输出 SONIC 兼容的全身动作块用于人形机器人同步移动与操作。 | [原文](https://arxiv.org/abs/2608.06375) · [代码](https://github.com/gentlefress/Omega-0) · [项目页](https://gentlefress.github.io/OMEGA-0_page/) |
| [Motus：以视觉运动潜变量统一世界模型与机器人动作](论文逐篇解读/P294.md) | 以MoT专家和统一扩散调度共同建模VLA、世界预测、逆动力学与视频生成，并从互联网/人类视频光流压缩潜动作以预训练跨本体运动先验。 | [原文](https://arxiv.org/abs/2512.13030) · [代码](https://github.com/thu-ml/Motus) |
| [RynnVLA-002：统一视觉语言动作与世界模型](论文逐篇解读/P273.md) | 共享自回归多模态主干分别支持任务条件动作块生成与图像—动作条件下一帧预测，并用连续Action Transformer改善真机轨迹平滑度。 | [原文](https://arxiv.org/abs/2511.17502) · [代码](https://github.com/alibaba-damo-academy/RynnVLA-002) |
| [UWM：耦合视频与动作扩散的统一世界模型](论文逐篇解读/P319.md) | 联合扩散动作块和未来观察，支持动作条件预测、策略与视频-only预训练；在LIBERO和Franka真机任务验证。 | [原文](https://arxiv.org/abs/2504.02792) · [代码](https://github.com/WEIRDLabUW/unified-world-model) · [项目页](https://weirdlabuw.github.io/uwm/) |
| [GR-2：以未来视频预测支撑通用机器人操作](论文逐篇解读/P458.md) | 先以3,800万互联网视频进行语言条件未来帧自回归预训练，再用机器人数据共同预测未来多视角图像和cVAE动作轨迹；105项真机桌面任务标准设置成功率97.7%。 | [原文](https://arxiv.org/abs/2410.06158) · [项目页](https://gr2-manipulation.github.io/) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [ABot-Manipulation](https://github.com/amap-cvlab/ABot-Manipulation) | 世界动作模型（WAM） | 以未来视频潜变量、帧级视觉latent action、移动/操作可执行动作构成三级WAM级联；双层MoT解耦模态与异构动作，Dream Forcing使用模型自生成未来训练逆动力学。 |
| [AGRA](https://xpeng-robotics.github.io/agra/) | 可执行前瞻的世界动作模型 | 将视频扩散世界动作模型的隐空间表征对齐至冻结视觉编码器，使预测的未来表征可用于动作决策；官方页报告RoboCasa GR-1任务评测。 · [解读](论文逐篇解读/P452.md) |
| [AR-WAM](https://arxiv.org/abs/2609.23578) | 世界动作模型（WAM） | AR-WAM以目标框和原子操作token取代策略端自然语言，联合输出可监督的目标理解、压缩未来场景latent与动作块；Agent通过detect/execute/query接口提供高层指令并管理长程记忆。 · [解读](论文逐篇解读/P349.md) |
| [Bagel-Robotics-1](https://github.com/bageldotcom/Bagel-Robotics-1) | 世界动作模型 | 基于 VPP2 双臂策略裁剪并再训练视频专家，保留动作专家，配套 RoboDojo-Sim 复现配置和[模型权重](https://huggingface.co/bageldotcom/Bagel-Robotics-1)。 |
| [Being-H0.7](https://research.beingbeyond.com/being-h07) | 潜变量世界动作模型 | 通过训练期未来观测后验与当前上下文先验的潜在表示对齐，学习未来感知动作推理；部署时先验分支直接生成动作块，支持多本体操作。 · [解读](论文逐篇解读/P314.md) |
| [Cosmos Policy](https://github.com/NVlabs/cosmos-policy) | 视频模型机器人策略后训练 | 将Cosmos视频生成主干后训练为 visuomotor policy，并扩展未来观测和值预测以支持候选动作规划。 · [解读](论文逐篇解读/P254.md) |
| [DIAL](https://github.com/xpeng-robotics/DIAL) | 世界动作模型（WAM） | System-2以VLM query预测未来ViT视觉latent，System-1以当前-未来latent差异和本体状态驱动DiT flow matching生成动作，并经warmup后端到端联合优化。 · [解读](论文逐篇解读/P310.md) |
| [DiT4DiT](https://github.com/Mondo-Robotics/DiT4DiT) | 世界动作模型（WAM） | 联合flow matching生成未来视频latent与机器人动作，并抽取视频DiT去噪中间特征条件化动作DiT，在LIBERO、RoboCasa-GR1和Unitree G1评测空间操作及分布变化泛化。 · [解读](论文逐篇解读/P313.md) |
| [DreamZero](https://github.com/dreamzero0/dreamzero) | 世界动作模型项目 | 联合预测未来视觉和机器人动作，结合DROID与AgiBot数据进行训练和后训练，并通过WebSocket服务执行推理。 · [解读](论文逐篇解读/P113.md) |
| [DualWAM](https://steveouo.github.io/DualWAM-Web/) | 世界动作模型（WAM） | DualWAM用高噪声System 2异步生成长时程全局世界动作计划，并让低噪声腕部System 1基于新观测精修时间对齐局部视频与动作窗口，在真实双本体任务上评测成功率和时延。 · [解读](论文逐篇解读/P346.md) |
| [Dyna-2](https://www.dyna.co/dyna-2) | 世界动作模型（WAM） | 以百万小时第一视角人类视频共同训练未来视频与动作预测，研究数据规模对跨本体迁移的影响；动作策略经机器人示范后训练执行双臂、灵巧手和半人形操作。 · [解读](论文逐篇解读/P361.md) |
| [Fast-WAM](https://github.com/yuantianyuan01/FastWAM) | 视频先验迁移的动作模型训练 | 训练时联合视频与动作，推理时直接输出动作块；提供数据准备、训练脚本、模型及LIBERO和RoboTwin评测。 · [解读](论文逐篇解读/P198.md) |
| [Flex-π](https://github.com/geyan21/flex-pi) | 支持多种观测组合的操作策略 | 组合RGB、几何和语义观测，通过冻结视频编码器与模态训练策略生成动作，提供训练、评测和部署实现。 · [解读](论文逐篇解读/P206.md) |
| [GigaWorld-Policy](https://github.com/open-gigaai/giga-world-policy) | 世界动作模型（WAM） | GigaWorld-Policy-0.5在训练期以动作块和动作条件未来视觉联合学习WAM，在推理期仅解码动作；MoT拆分视觉专家和轻量动作专家，配合KV缓存、编译运行时与AutoResearch优化延迟和训练配置。 · [GigaWorld-Policy-0.5解读](论文逐篇解读/P270.md) |
| [GR-2](https://gr2-manipulation.github.io/) | 视频语言动作操作模型 | 先以互联网视频和语言预训练，再用机器人视频与动作微调，将网络规模视觉知识迁移至多类机器人操作任务。 · [解读](论文逐篇解读/P458.md) |
| [Kairos](https://github.com/DAXIAORobotics/kairos) | 世界动作模型（WAM） | 以控制充分状态统一VLM理解、未来视频生成和动作轨迹预测，并用局部/中程/全局混合时间记忆与分阶段人类、机器人数据训练世界动作策略。 · [解读](论文逐篇解读/P285.md) |
| [LDA-1B](https://github.com/jiangranlv/LDA-1B) | 世界动作模型官方实现 | 以多模态扩散Transformer联合建模动作块与未来视觉潜变量，用于动作生成和视觉预测评测。 · [解读](论文逐篇解读/P174.md) |
| [LingBot-VA 1.0](https://github.com/Robbyant/lingbot-va) | 视频与动作联合世界模型 | 视频潜变量流与机器人动作流在双流Transformer中交替建模，模型既预测动作也预测动作条件下的未来画面；仓库开放权重、RoboTwin与LIBERO后训练数据、训练和推理脚本，可检查世界预测怎样与策略输出共享表示但保持独立输出。 · [解读](论文逐篇解读/P255.md) |
| [LingBot-VA 2.0](https://technology.robbyant.com/lingbot-va-v2) | 视频—动作机器人控制模型 | 以原生因果视频—动作预训练和高层任务规划处理跨本体机器人操作，通过异步动作块执行提升闭环响应。 · [解读](论文逐篇解读/P256.md) |
| [Lumo-2](https://www.astribot.com/research/Lumo2) | 世界动作模型（WAM） | Lumo-2 通过三阶段训练将潜在世界动力学、视觉语言语义与机器人动作逐步对齐，在统一多模态Transformer中基于历史观测生成未来条件化动作块。 · [解读](论文逐篇解读/P328.md) |
| [MachEmbodied-U0 (ME-U0)](https://github.com/MachEmbodied/ME-U0) | 世界动作模型（WAM） | ME-U0以理解专家预测子任务和交互区域，再与生成专家联合预测未来视觉状态及机器人动作，用多模态预训练支持操作策略。 · [解读](论文逐篇解读/P233.md) |
| [ME-Dex 1.0](https://github.com/MachEmbodied/ME-Dex-1.0) | 世界动作模型（WAM） | ME-Dex把异构触觉映射到统一手部表示，并用视频、触觉和动作专家联合预测未来接触与动作，扩展世界动作模型的物理反馈。 · [解读](论文逐篇解读/P234.md) |
| [MotuBrain](https://github.com/shengshu-ai/MotuBrain) | 面向真实机器人的世界动作模型技术报告 | 以视频、动作和语言联合建模，面向多本体适配、长程机器人任务与实时闭环控制。 · [解读](论文逐篇解读/P250.md) |
| [Motus](https://github.com/thu-ml/Motus) | 世界动作模型（WAM） | 以MoT专家和统一扩散调度共同建模VLA、世界预测、逆动力学与视频生成，并从互联网/人类视频光流压缩潜动作以预训练跨本体运动先验。 · [解读](论文逐篇解读/P294.md) |
| [OpenDW](https://github.com/dexmal/opendw) | 世界动作模型（WAM） | DW0.5以语言、图像或视频、机器人类型、状态和动作作为条件，通过Wan骨干与MoT视频、动作专家建模未来视觉变化和机器人动作，提供动作条件回放及RoboTwin式数据接口。架构另规划价值专家，当前推理组件为视频与动作分支。 |
| [OpenWAM](https://github.com/OpenWAM-Official/OpenWAM) | 可配置的世界动作模型训练框架 | 以共享配置比较视觉编码、动作表示、注意力掩码和联合预测任务，提供世界动作模型训练、微调与部署入口。 · [解读](论文逐篇解读/P194.md) |
| [Riemann-1.0](https://riemann-dynamics.github.io/Riemann-1.0-Website/) | 机器人世界动作模型技术报告与演示 | 在策略模式下由视觉和本体状态生成动作，在模拟模式下预测动作条件未来视觉，逐阶段对齐视频与机器人数据。 · [解读](论文逐篇解读/P177.md) |
| [Rolling-WAM](https://github.com/zyinghua/Rolling-WAM) | 世界动作模型（WAM） | 在滑动窗口内跨重规划周期复用视频—动作去噪状态，以滚动想象降低WAM推理延迟并保持闭环操作表现。 · [解读](论文逐篇解读/P227.md) |
| [RynnVLA-002](https://github.com/alibaba-damo-academy/RynnVLA-002) | 世界动作模型（WAM） | 共享自回归多模态主干分别支持任务条件动作块生成与图像—动作条件下一帧预测，并用连续Action Transformer改善真机轨迹平滑度。 · [解读](论文逐篇解读/P273.md) |
| [SimpleWAM](https://github.com/S-RobotsHub/SimpleWAM) | 世界动作模型（WAM） | 用训练期未来RGB、深度和语义监督增强表征，以早期历史融合、目标定位和进度感知动作块执行实现两步去噪的端侧机器人控制。 · [解读](论文逐篇解读/P251.md) |
| [TempoWAM](https://arxiv.org/abs/2608.09492) | 世界动作模型（WAM） | TempoWAM以轻量GRU监测器估计动作前缀带来的任务进度，并比较当前与所需进度速率，在线决定继续执行或提前重规划；冻结主干，在模拟基准及真实双臂任务评测效率和成功率。 · [解读](论文逐篇解读/P347.md) |
| [Unified World Models (UWM)](https://github.com/WEIRDLabUW/unified-world-model) | 动作条件世界建模与机器人策略预训练 | 在同一扩散模型中学习动作块及其未来视觉后果，为策略、前向动力学、逆动力学和视频-only训练提供接口。 · [解读](论文逐篇解读/P319.md) |
| [UnifoLM-WMA-0](https://github.com/unitreerobotics/unifolm-world-model-action) | 宇树世界模型与动作框架 | 联合预测未来状态与动作序列，连接数据处理、训练、推理流程并适配G1部署。 |
| [UniT](https://github.com/xpeng-robotics/UniT) | 世界动作模型（WAM） | 以共享RQ-VAE码本将视觉、动作和融合分支编码为跨本体离散潜码，通过跨重建连接VLA动作策略与动作条件世界模型。策略实验包括RoboCasa-GR1和IRON-R01实机，DROID则用于动作条件未来视频预测评测。 · [解读](论文逐篇解读/P311.md) |
| [UNITAS](https://github.com/DexForce/UNITAS) | 模型与研究资源 | 在统一的度量三维坐标系中表示观测、动作轨迹与场景动态，支持机器人动作生成和动作条件场景预测；由跨维智能与高校团队合作提出。 |
| [VPP-2](https://github.com/roboterax/video-prediction-policy-2) | 模型与研究资源 | 通过事件级视频预训练、单步视觉规划后训练与蒸馏，以及混合Transformer动作学习，将未来视觉预测与机器人动作生成连接起来。 |
| [WALL-WM](https://github.com/X-Square-Robot/WALL-WM) | 世界动作模型（WAM） | 以可变时长语义事件为单位联合去噪生成多视角未来视频与末端动作，通过Wan视频塔、动作DiT、跨视角几何交互及Staircase潜在推理支持事件式和定长VLA两种执行，并在双臂真机与RoboTwin评测。 · [解读](论文逐篇解读/P300.md) |
| [WholeBodyWAM](https://wholebodywam.github.io/) | 世界动作模型（WAM） | 保留预训练WAM视觉—操作先验，以56维统一全身控制语义和可操作性门控协调不同人形全身控制器。 · [解读](论文逐篇解读/P226.md) |
| [X-WAM](https://github.com/sharinka0715/X-WAM) | 世界动作模型（WAM） | 以Wan2.2视频先验联合生成多视角未来RGB、深度、状态与动作，并用轻量深度支路和异步噪声采样兼顾几何精度与动作响应速度。 · [解读](论文逐篇解读/P305.md) |
| [XPACE](https://xpeng-robotics.github.io/xpace/) | 世界动作联合建模系统 | 从异构机器人经验联合学习未来视频与动作，并用动作条件视频模拟器生成恢复经验；官方报告在人形IRON平台展示真实操作任务。 · [解读](论文逐篇解读/P448.md) |
| [Zero-WAM](https://github.com/robbyant-research/Zero-WAM) | 上下文条件世界动作模型 | 以人类演示视频或语言指定任务，因果视频动作策略联合预测未来机器人观察与连续动作。HumanGen将机器人轨迹配对为人类视频提示，支持任务采样、上下文未来块训练及RoboTwin未见任务评测。 · [解读](论文逐篇解读/P186.md) |
| [τ0-WM](https://github.com/sii-research/tau-0-wm) | 视频动作统一世界模型 | 共享视频扩散表征联合预测未来视觉和连续动作块，并以动作条件视频模拟器预测多视角结果与任务进度；推理时通过提议、评估和修订选择并细化动作。 · [解读](论文逐篇解读/P445.md) |
| [ω-0](https://github.com/gentlefress/Omega-0) | 世界动作模型（WAM） | ω-0 以任务语言、视觉和本体状态为条件，联合预测动作潜变量及未来观测嵌入，输出 SONIC 兼容的全身动作块用于人形机器人同步移动与操作。 · [解读](论文逐篇解读/P327.md) |

[返回本页导航](#本页导航)

## 仿真生成与数据引擎

生成、编辑或扩增交互视频、场景与训练轨迹，连接动作恢复、数据合成和虚拟评测环境。

**7** 篇论文／报告 · **7** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [Matrix-Game 3.5：用三维Patch记忆维持长时交互视频的一致性](论文逐篇解读/P178.md) | 以三维回投历史Patch和参考Token维持相机可控视频生成中的场景记忆与动态主体。 | [原文](https://matrix-game-v3-5.github.io/paper/Matrix-Game-3.5.pdf) · [代码](https://github.com/Riemann-Dynamics/Matrix-Game-3.5) · [项目页](https://matrix-game-v3-5.github.io/) |
| [LingBot-Video：以稀疏专家视频预训练承载具身物理先验](论文逐篇解读/P267.md) | LingBot-Video以文字、图像和视频条件生成图像或视频，通过稀疏MoE扩展单流扩散骨干、具身视频剖析与多阶段训练构建面向机器人数据扩增的生成基础模型；另以GR-1轨迹后训练动作条件A2V分支预测未来视频。 | [原文](https://arxiv.org/abs/2607.07675) · [代码](https://github.com/Robbyant/lingbot-video) · [项目页](https://technology.robbyant.com/lingbot-video) |
| [TableVerse：从真实桌面图像生成可操作仿真数据](论文逐篇解读/P323.md) | TableVerse从真实单视图桌面照片重建带米制尺度、碰撞校正和物理稳定性的MuJoCo场景，再按语言任务生成无碰撞抓取放置轨迹，构成TableVerse-100K仿真训练数据。 | [原文](https://arxiv.org/abs/2607.21017) · [代码](https://github.com/bytedance/TableVerse) · [项目页](https://bytedance.github.io/TableVerse/) |
| [Uranus：动作条件自回归机器人视频仿真](论文逐篇解读/P348.md) | Uranus接收相机参考帧、标定和在线未来关节位置，以因果自回归扩散生成多视角RGB后果；使用逾3382小时真实机器人轨迹训练，并评估WorldOlympiad、真实轨迹一致性和闭环策略排序。 | [原文](https://arxiv.org/abs/2609.24815) · [代码](https://github.com/D-Robotics-AI-Lab/Uranus-OSS) · [项目页](https://d-robotics-ai-lab.github.io/large-model-team/blog/uranus/) |
| [Xiaomi-Robotics-U0：统一具身合成世界模型与数据引擎](论文逐篇解读/P288.md) | 以动作渲染机器人掩码、场景文本和观察为条件合成具身场景及未来交互视频，并生成跨视角数据扩充专家演示；模型输出视觉内容供下游策略训练。 | [原文](https://arxiv.org/abs/2607.11643) · [代码](https://github.com/XiaomiRobotics/Xiaomi-Robotics-U0) · [项目页](https://robotics.xiaomi.com/xiaomi-robotics-u0.html) |
| [GigaWorld-0：作为具身智能数据引擎的世界模型](论文逐篇解读/P115.md) | 结合视频生成、三维场景、视角迁移和物理验证，构建具身合成轨迹及VLA训练数据。 | [原文](https://arxiv.org/abs/2511.19861) · [代码](https://github.com/open-gigaai/giga-world-0) · [项目页](https://giga-world-0.github.io/) |
| [GR00T-Dreams：面向人形机器人学习的合成轨迹生成](论文逐篇解读/P068.md) | 生成任务变化与未来视觉，再用逆动力学补充动作并经仿真或策略筛选人形合成轨迹。 | [原文](https://developer.nvidia.com/blog/enhance-robot-learning-with-synthetic-trajectory-data-generated-by-world-foundation-models/) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [GigaWorld-0](https://github.com/open-gigaai/giga-world-0) | 合成数据引擎项目 | 结合视频生成、三维高斯场景、系统辨识和规划模块，构建用于VLA训练的数据生成引擎。 · [解读](论文逐篇解读/P115.md) |
| [LingBot-Video](https://github.com/Robbyant/lingbot-video) | 仿真生成与数据引擎 | 通过稀疏MoE单流扩散骨干统一文字生成图像（T2I）、文字生成视频（T2V）及文字加首帧图像生成视频（TI2V），并以具身视频剖析和多阶段训练学习机器人场景动态。另用GR-1轨迹后训练A2V分支，以初始图像或状态和机器人动作预测未来视觉rollout。 · [解读](论文逐篇解读/P267.md) |
| [Matrix-Game 3.5](https://github.com/Riemann-Dynamics/Matrix-Game-3.5) | 相机可控长时交互视频世界模型 | 根据文本、初始画面、主体参考图和相机轨迹生成长时交互视频，结合场景记忆与渐进蒸馏。 · [解读](论文逐篇解读/P178.md) |
| [RoboTransfer](https://github.com/HorizonRobotics/RoboTransfer) | 几何一致操作视频数据增强 | 将仿真或ALOHA-AgileX操作视频转为几何条件合成数据，以跨视角特征交互和深度/法线条件生成视角一致的视频，支持背景编辑及物体替换，为操作策略训练扩增视觉场景。 |
| [TableVerse](https://github.com/bytedance/TableVerse) | 仿真生成与数据引擎 | TableVerse从真实单视图桌面照片重建带米制尺度、碰撞校正和物理稳定性的MuJoCo场景，再按语言任务生成无碰撞抓取放置轨迹，构成TableVerse-100K仿真训练数据。 · [解读](论文逐篇解读/P323.md) |
| [Uranus](https://github.com/D-Robotics-AI-Lab/Uranus-OSS) | 仿真生成与数据引擎 | Uranus接收相机参考帧、标定和在线未来关节位置，以因果自回归扩散生成多视角RGB后果；使用逾3382小时真实机器人轨迹训练，并评估WorldOlympiad、真实轨迹一致性和闭环策略排序。 · [解读](论文逐篇解读/P348.md) |
| [Xiaomi-Robotics-U0](https://github.com/XiaomiRobotics/Xiaomi-Robotics-U0) | 仿真生成与数据引擎 | 以动作渲染机器人掩码、场景文本和观察为条件合成具身场景及未来交互视频，并生成跨视角数据扩充专家演示；模型输出视觉内容供下游策略训练。 · [解读](论文逐篇解读/P288.md) |

[返回本页导航](#本页导航)

## 具身理解与Agent规划

结合场景理解、程序生成与技能调用执行任务。机器人使用智能体（RUA）通过控制接口读回观测、核对执行结果和调整后续步骤。

**64** 篇论文／报告 · **34** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [ASENA：通过可复用程序与技能积累导航经验的具身Agent](论文逐篇解读/P373.md) | 编码Agent从执行记录中修订笔记和程序技能，固定模型权重下重复任务表现提升；可选4B单目导航器输出机体航点，并在受监督G1任务中支持无预建地图的搜索与交互。 | [原文](https://arxiv.org/abs/2609.39207) · [项目页](https://asena-bot.github.io/) |
| [CoMind：交换与任务进度相关的多机观测](论文逐篇解读/P524.md) | 机器人交换压缩任务上下文，并把对方信息与自身观测共同送入策略。 | [原文](https://arxiv.org/abs/2611.12295) |
| [Body-of-Thought：用真机反馈修正全身技能的退出和重试条件](论文逐篇解读/P763.md) | 让智能体编写和调试全身控制程序，按技能的启动、结束条件交接控制权，再检查物体状态决定下一步。对比直接调用、轨迹规划与专项策略训练各自能解决的问题。 | [原文](https://arxiv.org/abs/2612.37604) · [项目页](https://jaraxxus-me.github.io/BoTBench/) |
| [BodyHarness：用视觉语言模型调度全身技能，在抓取前预演关节动作](论文逐篇解读/P708.md) | 用视觉语言模型调度共享全身控制器的技能，在可微世界模型中预演和修订离散动作编码，再执行通过检查的前段动作。 | [原文](https://arxiv.org/abs/2612.16041) |
| [BrickCraft-Duo：双臂积木组装的技能学习与长程组合](论文逐篇解读/P354.md) | BrickCraft-Duo先用装配约束组织长程积木任务，再学习可复用单臂与双臂扩散技能，并通过双臂对称映射共享示范。系统把技能组合用于最多九步的真实装配，并以人在回路的针对性修正提高困难结构完成率。 | [原文](https://arxiv.org/abs/2609.28281) · [项目页](https://jichuan-yu.github.io/BrickCraft-Duo/) |
| [CaP-X：用机器人操作结果评测和训练编程智能体](论文逐篇解读/P707.md) | 按工具粒度和可见信息评测机器人控制程序，用仿真执行结果优化代码生成，并检验策略向真实机械臂的迁移。 | [原文](https://arxiv.org/abs/2603.22435) · [代码](https://github.com/capgym/cap-x) · [项目页](https://capgym.github.io/) |
| [Capek 0.5：面向执行的具身视觉语言模型](论文逐篇解读/P449.md) | 把空间、时间、动作引导和状态核验专家经TIES与路由式多教师蒸馏整合；35B-A3B版本相对匹配的Qwen3.6基座在34项对照中28项提升，并评测模拟具身任务。 | [原文](https://arxiv.org/abs/2608.06756) · [项目页](https://xpeng-robotics.github.io/capek-0.5/) |
| [uni-robot-agent：让不同模型用同一套工具定位目标、控制双臂和检查动作结果](论文逐篇解读/P706.md) | 统一相机标定、目标定位、双臂运动与误差反馈接口，对照几何输入变化对仿真表现及真机操作的影响。 | [原文](https://arxiv.org/abs/2611.01560) · [代码](https://github.com/Open-RUA/uni-robot-agent) · [项目页](https://uni-robot-agent.com/) |
| [SIMON：对照全身参考与实际轨迹，把跟踪误差写回动作程序](论文逐篇解读/P762.md) | 让智能体从多次失败的跟踪记录中找出共同原因，修改生成参考动作的程序。验证后的轨迹还能用于训练视觉规划器，使机器人在新观测下闭环更新身体目标。 | [原文](https://arxiv.org/abs/2612.35514) · [项目页](https://simon-agentic-humanoid.github.io/) |
| [DualManip：语义推理与几何适应协同的动态操作](论文逐篇解读/P355.md) | 视觉语言模型制定阶段目标，点云对应更新接触位姿，几何检查失败时再调用语义重规划。 | [原文](https://arxiv.org/abs/2609.31112) · [项目页](https://lichengxi1.github.io/Dualmanip) |
| [Dyna-2.1：分层控制的端到端工作流](论文逐篇解读/P394.md) | Dyna-2.1以VLM工作流编排、Dyna-2世界动作模型和100Hz强化学习全身控制器分层执行任务，通过URR轨迹接口连接通用动作与Taku本体控制。 | [原文](https://www.dyna.co/dyna-2.1) |
| [e2RUA：对照同一场景的问答和双臂操作，追查模型为何答对却做错](论文逐篇解读/P704.md) | 在相同场景对照问答、任务执行与失败恢复，通过离线检查轨迹修订工具接口；整个对照固定执行模型权重。 | [原文](https://arxiv.org/abs/2612.10501) · [代码](https://github.com/roboquiz/roboquiz) · [项目页](https://bbbbhua1.github.io/e2RUA-page/) |
| [Embodied-Harness：用执行证据迭代机器人操作指导](论文逐篇解读/P603.md) | 用执行者与反思者分工，把操作过程和失败证据转成可复用的操作指导。 | [原文](https://arxiv.org/abs/2611.27689v2) · [项目页](https://embodied-harness.github.io/) |
| [Agentic Robotics：具身系统的任务编排与持续自主](论文逐篇解读/P555.md) | 梳理通用模型驱动的机器人任务执行，讨论从系统接口、长程评测到持续改进的研究路线。 | [原文](https://arxiv.org/abs/2611.18359) · [项目页](https://grid-robotics-official.github.io/agentic-robotics-roadmap) |
| [ERA：利用可修订地图与主动观察的物体导航](论文逐篇解读/P553.md) | 让单目预测深度以带误差的观测参与地图和探索更新，减少错误几何让物体搜索提前终止的问题。 | [原文](https://arxiv.org/abs/2611.17730) |
| [Fast-RUA：把三维测量交给工具，训练模型在一秒内发出下一组调用](论文逐篇解读/P700.md) | 把三维测量封装成工具，用成功示范和整回合奖励缩短模型决策。单轮推理耗时与工具执行、机械臂运动耗时分开统计。 | [原文](https://arxiv.org/abs/2612.06021) · [代码](https://github.com/roboterax/Fast-RUA) · [项目页](https://roboterax.github.io/Fast-RUA/) |
| [Genie Master-Harness：多机器人任务调度、进度检测与中断恢复](论文逐篇解读/P709.md) | 用双向执行协议连接编程智能体与各机器人的策略，按反馈中断、接续和重新分配任务，并跨轮保留操作经验。 | [原文](https://arxiv.org/abs/2612.06958) |
| [GLOW：把多模态生成接到机器人闭环执行](论文逐篇解读/P536.md) | 以真实和合成交互经验训练多模态自回归系统，并把输出接到动作执行。 | [原文](https://www.knowinai.com/tech.html) |
| [Astra 具身评估：比较直接控制与分层协作](论文逐篇解读/P535.md) | 评估通用模型独立操作、调用低层策略和适应实机限制的表现。 | [原文](https://arxiv.org/abs/2610.22471) |
| [HEIR：结合人类视角与注视线索理解交互意图](论文逐篇解读/P550.md) | 利用第一视角中的视线等可观测线索理解人的交互意图，评估对目标指代等任务的影响。 | [原文](https://arxiv.org/abs/2611.17238v1) · [项目页](https://heir-project.github.io/) |
| [HoloAgent-0：具备三维空间记忆的统一具身智能体框架](论文逐篇解读/P082.md) | 以三维空间记忆、技能图和运行监控组织搜索、导航与移动操作，不直接控制关节。 | [原文](https://arxiv.org/abs/2606.23565) · [代码](https://github.com/HorizonRobotics/HoloAgent) · [项目页](https://horizonrobotics.github.io/robot_lab/holoagent) |
| [HY-Embodied-0.5：面向具身任务的空间理解底座](论文逐篇解读/P289.md) | 以模态自适应MoT及视觉潜变量token构建空间感知VLM，训练覆盖定位、深度、分割和具身推理，并在扩展Action Expert的下游版本上验证双臂真机操作。 | [原文](https://arxiv.org/abs/2604.07430) · [代码](https://github.com/Tencent-Hunyuan/HY-Embodied) |
| [Hy-Embodied-VLM-1.0：面向物理环境任务的视觉语言Agent](论文逐篇解读/P290.md) | 沿用HY-Embodied VLM骨干并按状态理解、状态转移、序列自适应推理组织监督，以可验证推理后训练驱动视觉语言导航和仿真Agent决策。 | [原文](https://arxiv.org/abs/2607.12894) · [代码](https://github.com/Tencent-Hunyuan/HY-Embodied) |
| [LAW：用子任务进展连接语言规划和世界动作模型](论文逐篇解读/P534.md) | 语言模型规划剩余子任务，评价并融合世界动作模型提出的动作。 | [原文](https://arxiv.org/abs/2610.23334) |
| [LHNav：用异步任务调度和全身动作编码实现长程导航](论文逐篇解读/P562.md) | 以多频率的任务规划、视觉语言导航和全身控制连接长程人形导航，并构建受物理执行约束的动作训练数据。 | [原文](https://arxiv.org/abs/2611.12136v1) · [项目页](https://robbyant-research.github.io/LHNav/) |
| [LightNav-0：以真实场景合成扩展零样本通用导航](论文逐篇解读/P426.md) | 真实导航数据采集成本高，场景和平台变化大，需要通过真实场景仿真扩展可训练经验，并在执行时把视觉语言理解转化为路径动作。 | [原文](https://lightorigins.cn/blog/lightnav-0) · [代码](https://github.com/lightorigins/LightNav-0) |
| [DISCO：把连续动作树搜索蒸馏进整理策略](论文逐篇解读/P533.md) | 在仿真中搜索长程整理计划，再把搜索结果蒸馏到可直接部署的策略。 | [原文](https://arxiv.org/abs/2610.25785) |
| [LT-Mem：为反复访问的场景保存对象状态与变化历史](论文逐篇解读/P375.md) | 将多次单目观察对齐到统一三维场景，以对象身份和变化频率维护当前状态、事件历史与统计记忆，支持物品移动、出现和消失等时序场景问答。 | [原文](https://arxiv.org/abs/2608.19059) · [项目页](https://lt-mem.github.io/) |
| [ME-Brain 1.0：用记忆、认知与动作积累可复用经验](论文逐篇解读/P231.md) | ME-Brain把机器人执行记录整理为分层记忆，由认知核心抽取可迁移技能，并让动作模型按事件检索经验完成后续操作。 | [原文](https://arxiv.org/abs/2609.24271) · [代码](https://github.com/MachEmbodied/ME-Brain-1.0) · [项目页](https://machembodied.com/ME-Brain/ME-Brain-1.0.html) |
| [ME-VLM：统一具身认知与多模态Agent协作](论文逐篇解读/P232.md) | ME-VLM把物理场景理解、空间与时序推理、Agent任务规划和执行结果检查统一训练，并提供适配端侧部署的4B版本。 | [原文](https://arxiv.org/abs/2609.24526) · [代码](https://github.com/MachEmbodied/ME-VLM) · [项目页](https://machembodied.com/ME-Brain/ME-VLM.html) |
| [MEM：具身策略的长短期多尺度记忆](论文逐篇解读/P400.md) | MEM组合递归更新的语言事件记忆与压缩短时视频记忆：高层策略维护任务进度并选择子任务，低层VLA依据近期观测生成动作，使策略可处理最长约15分钟的操作、局部遮挡和根据先前失败调整手法。 | [原文](https://arxiv.org/abs/2603.03596) · [项目页](https://pi.website/research/memory) |
| [Counterfactual Memory Audit：反事实检验历史是否引导决策](论文逐篇解读/P350.md) | CMA把不同任务历史配对到相同当前输入，用同随机数查询冻结策略并将保存动作交叉放入两种评估世界，分别统计记忆敏感性、正确分支、匹配世界价值和配对可靠性。 | [原文](https://arxiv.org/abs/2609.27247) |
| [NavProbe：基于主动记忆检索的证据约束零样本导航](论文逐篇解读/P360.md) | NavProbe以动态子目标议程、拓扑情景记忆和实体索引管理导航历史，在推理缺少证据时按需检索图像或几何记录，核实后修订议程并输出航点、垂直移动、回退或停止技能。论文在R2R-CE、RxR-CE、HM3D-v2上报告仿真结果，并展示Galaxea R1Pro实机部署流程。 | [原文](https://arxiv.org/abs/2609.27526) |
| [iFlax：面向长程任务的规划反馈式对象重要性学习](论文逐篇解读/P380.md) | 以PDDL任务关系图预测对象重要性，令规划器在逐步扩张的裁剪空间中搜索，并用所得计划生成训练伪标签；3R并行恢复补回关键对象、重建精简集合或谨慎回退扩张，输出高层计划并在Spot上调用技能执行。 | [原文](https://arxiv.org/abs/2606.06877) · [项目页](https://sairlab.org/iflax/) |
| [AMP1：通用模型通过代码闭环操作机器人](论文逐篇解读/P523.md) | 将通用模型接入机械臂观测与控制接口，逐次读取执行结果并调整。 | [原文](https://arxiv.org/abs/2611.09892) |
| [OpenRUA：让编程智能体通过 ROS 2 读取观测，现场编写抓取和纠偏程序](论文逐篇解读/P699.md) | 让编程智能体通过 ROS 2 读取相机与关节状态，现场编写、执行和修改操作程序；对照程序内部纠偏与跨轮重试。 | [原文](https://arxiv.org/abs/2610.02459) · [代码](https://github.com/terminalworld/OpenRUA) · [项目页](https://openrua.sh/) |
| [HALO：用仿真数据训练能读指令、看环境的全身控制系统](论文逐篇解读/P508.md) | 在程序生成的室内场景中合成视觉、语言与运动数据，连接高层任务拆解、滚动运动生成和深度感知跟踪，在未见真实环境测试G1全身技能。 | [原文](https://arxiv.org/abs/2611.06908) · [代码](https://github.com/apple-aiml-research/ml-halo) · [项目页](https://apple-aiml-research.github.io/ml-halo/) |
| [PGX：用物理谓词与世界坐标组织人形移动操作](论文逐篇解读/P594.md) | 用物理谓词推进长程任务并在世界坐标中稳定站位和精细接触目标。 | [原文](https://arxiv.org/abs/2611.26596v1) · [项目页](https://kl-research.github.io/pgx/) |
| [PyRUA-Coder 1.0：把多步操作写成 Python，用行内注释减少无效重试](论文逐篇解读/P702.md) | 一次生成多条可执行的 Python 指令，用行内注释保留后续重试需要的上下文；在仿真训练后迁移到双臂真机。 | [原文](https://arxiv.org/abs/2612.17172) · [代码](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Coder) · [项目页](https://dagroup-pku.github.io/PyRUA-Lean/coder/) |
| [ReWeave：从失败轨迹重建物理前提，改进智能体执行流程](论文逐篇解读/P640.md) | 针对失败轨迹只按成败统计而遗漏有效进展的问题，迭代重建物理前提并据此优化和跨任务复用执行流程。 | [原文](https://arxiv.org/abs/2611.31053) · [代码](https://github.com/xuyicheng-zju/ReWeave) · [项目页](https://xuyicheng-zju.github.io/ReWeave/) |
| [Robo-Harness K1：让模型自己量距离、选抓姿，再看物体是否跟着夹爪移动](论文逐篇解读/P705.md) | 让模型按需定位区域、测量三维位置和选择抓姿，结合夹爪与物体的相对运动验证抓取。 | [原文](https://arxiv.org/abs/2609.29389) · [代码](https://github.com/Robo-Harness/k1) · [项目页](https://robo-harness.github.io/k1/) |
| [RoboAssist：长程手术辅助中的人形机器人交互规划](论文逐篇解读/P371.md) | 把人的部分可观测流程与机器人技能任务分轨维护，以证据门控和仅重规划受影响后缀应对请求变化，并用导航、交接与运行时监督三层机制约束G1执行；实验为非临床模拟手术辅助流程。 | [原文](https://arxiv.org/abs/2609.39384) · [项目页](https://roboassist.github.io/) |
| [RoboClaw：把数据采集、技能学习与长任务执行接入同一Agent](论文逐篇解读/P440.md) | 以VLM Agent和结构化记忆统一机器人数据采集、技能学习与长程任务执行；前向策略与反向恢复策略组成EAP自复位闭环，部署轨迹可回流训练。G01实机报告长程成功率较基线提高25%、人工时间减少53.7%。 | [原文](https://arxiv.org/abs/2603.11558) · [代码](https://github.com/RoboClaw-Robotics/RoboClaw) · [项目页](https://roboclaw-agibot.github.io/) |
| [VAP-TAMP：以主动视觉核验恢复动态环境中的机器人任务执行](论文逐篇解读/P381.md) | 从RGB-D和语言目标构建动态场景图及PDDL问题，以动作前提和效果组成VLM谓词核验；问法分歧或视野不足时主动换视角，确认状态偏差后更新场景图并重规划，输出由参数化运动技能执行的任务计划。 | [原文](https://arxiv.org/abs/2604.26988) · [代码](https://github.com/aoloo-r/VAP-TAMP) · [项目页](https://vap-tamp.github.io/vap-tamp/) |
| [RoboTTT：用快速权重压缩长操作历史](论文逐篇解读/P530.md) | 把历史写入推理期更新的快速权重，在固定大小的循环状态中保留上下文。 | [原文](https://arxiv.org/abs/2607.15275) |
| [RxBrain：联合语言推理与视觉想象的具身认知模型](论文逐篇解读/P292.md) | 以交错语言推理和图像子目标表达具身计划，通过视频状态预测、联合子目标想象与自动任务视频标注训练认知模型，并扩展连续动作头完成真机操作。 | [原文](https://arxiv.org/abs/2607.14187) · [代码](https://github.com/Tencent-Hunyuan/Hy-Embodied-RxBrain-1.0) · [项目页](https://huggingface.co/tencent/Hy-Embodied-RxBrain-1.0) |
| [RynnBrain：面向具身任务的时空基础模型](论文逐篇解读/P274.md) | 以Qwen3-VL为底座进行时空具身预训练，再分别后训练CoP空间推理、Nav导航、Plan高层规划与VLA动作策略分支。 | [原文](https://arxiv.org/abs/2602.14979v1) · [代码](https://github.com/alibaba-damo-academy/RynnBrain) · [项目页](https://alibaba-damo-academy.github.io/RynnBrain.github.io) |
| [RynnValue：以时间距离学习机器人任务价值](论文逐篇解读/P282.md) | 以任务语言、本体元数据和多帧观察估计逐帧剩余完成时间及相邻帧有符号时间位移，并辅助输出任务描述/匹配/成功判断；将时间距离势函数接入在线离线RL、价值筛选和冻结策略候选动作重排。 | [原文](https://arxiv.org/abs/2608.09853) · [代码](https://github.com/alibaba-damo-academy/RynnValue) · [项目页](https://alibaba-damo-academy.github.io/RynnValue.github.io) |
| [LingBot-Navi：用空间记忆定位目标并生成导航路线](论文逐篇解读/P612.md) | 用同一份带三维位置的视觉记忆定位机器人和目标，并在目标站位与局部感知之间生成可执行路线。 | [原文](https://github.com/Robbyant/lingbot-navi/blob/main/tech_report/Scene-aware%20Navigation%20with%20Spatial%20Memory.pdf) · [代码](https://github.com/Robbyant/lingbot-navi) · [项目页](https://technology.robbyant.com/lingbot-navi) |
| [Show-Harness：用语义动作接口让 VLM 闭环操作机械臂](论文逐篇解读/P210.md) | 以离散语义动作连接视觉语言模型和本体专用解释器，执行跨任务机械臂抓取放置。 | [原文](https://arxiv.org/abs/2609.10522) · [代码](https://github.com/showlab/Show-Harness) · [项目页](https://showlab.github.io/Show-Harness/) |
| [Si₀：空间智能与具身推理模型](论文逐篇解读/P450.md) | 官方研究报告用受控消融分析空间感知与具身推理向VLA策略的迁移；RoboCasa模拟24任务各50 episodes，并在IRON原生传感器基准及五维开环动作MSE上验证轻量传感器适配。 | [原文](https://xpeng-robotics.github.io/si0/) |
| [PEAR：只用仿真成败信号训练推理模型操纵真实双臂](论文逐篇解读/P703.md) | 用仿真任务成败训练推理模型输出末端位姿增量和夹爪指令，再将交互协议迁移到真实双臂。 | [原文](https://arxiv.org/abs/2611.18562) · [代码](https://github.com/mit-han-lab/pear) · [项目页](https://mit-han-lab.github.io/pear-blog/) |
| [Unified-RUA：用同一个语言输出头回答问题、调用工具和生成末端轨迹](论文逐篇解读/P701.md) | 同一个模型按需输出文字、工具调用或短时轨迹，用并行查询预测连续动作系数；在闭环仿真中检验主动查询与纠错。 | [原文](https://arxiv.org/abs/2612.16356) |
| [VGE：一句话可能指向多个物体，也可能一个都没有](论文逐篇解读/P659.md) | 将冻结视觉语言模型与可训练定位专家逐层连接，根据整句指令输出零个、一个或多个目标框，鲁棒处理指令改写。 | [原文](https://arxiv.org/abs/2611.22625) |
| [WBC-Agent：按需指定身体部位的跟踪目标，用仿真反馈扩充技能库](论文逐篇解读/P761.md) | 让智能体编写可选身体部位的目标程序，由冻结的控制器执行。按仿真反馈修订和积累技能，再把依赖真值的调用改为感知输入或蒸馏成策略。 | [原文](https://arxiv.org/abs/2612.32725) · [项目页](https://wbc-agent.github.io/) |
| [3DWorld-Nav：在重建世界里主动看，再点选导航目的地](论文逐篇解读/P686.md) | 将RGB-D累积重建成可渲染三维世界，Agent主动调视角并点选三维导航目标；Habitat的1000回合ObjectNav成功率89.70%，自由视角较固定视图再提升1.60点。 | [原文](https://arxiv.org/abs/2612.05553) · [项目页](https://alexhf825.github.io/world-as-interface/) |
| [X-Nav：人形机器人室内外长程导航的数据与执行系统](论文逐篇解读/P552.md) | 将长程目标和室内外环境观察接入人形导航系统，在灵犀 X2 上验证跨空间的导航执行。 | [原文](https://arxiv.org/abs/2611.17598v1) |
| [X-Planner：面向具身操作的事件结构规划](论文逐篇解读/P415.md) | 以 Task/Subtask/Action/Segment 层次组织具身轨迹，监督可读事件状态和带失败识别的滚动计划，并通过 Staircase 解码提供连续潜在 CoT；作为规划前端将事件条件传给固定 World-Action 模型，在双臂桌面机器人上以 Task Progress 评估。 | [原文](https://arxiv.org/abs/2609.25187) · [代码](https://github.com/X-Square-Robot/Xplanner) |
| [XBot-Omni：联合语音、手势与表情的具身交互](论文逐篇解读/P556.md) | 以 Thinker–Talker–Actor 结合多模态理解、语音与机器人身体和面部表达，用于具身交互。 | [原文](https://arxiv.org/abs/2611.17160) · [项目页](https://xbot-omni.github.io/) |
| [Astra：分层多模态移动机器人导航](论文逐篇解读/P456.md) | 以Astra-Global多模态地图定位和Astra-Local 4D体素规划/多传感器里程计组成分层移动导航系统；仓库训练后家庭零样本定位达81.8%，真实仓库与办公室任务成功率分别为84.2%和99.1%。 | [原文](https://arxiv.org/abs/2506.06205) · [项目页](https://astra-mobility.github.io/) |
| [Hi Robot：层级化开放指令跟随](论文逐篇解读/P402.md) | 层级策略由高层VLM将开放式任务和途中用户反馈转为场景接地的低层语言子任务，再由π0 VLA输出动作块；高层以合成对话和标注技能监督，低层以流匹配学习动作，在桌面清理、三明治制作和杂货收纳上改善指令准确率及任务进度。 | [原文](https://arxiv.org/abs/2502.19417) · [项目页](https://pi.website/research/hirobot) |
| [Robix：统一人机交互、推理与任务规划](论文逐篇解读/P457.md) | 以持续预训练、统一推理—动作序列监督微调和强化学习训练高层具身Agent，循环读取相机观察与用户话语并向低层VLA发原子指令；ByteMini实机平均任务进度92.5%。 | [原文](https://arxiv.org/abs/2509.01106) · [项目页](https://robix-seed.github.io/robix/) |
| [RynnEC：面向具身视频的区域认知模型](论文逐篇解读/P278.md) | 以视频区域编码器和SAM2掩码解码器增强具身视频认知，输入第一人称视频、问题及可选区域提示，输出物体/空间文字答案或跨帧实例掩码，并以四阶段训练整合对象、空间与指代分割能力。 | [原文](https://arxiv.org/abs/2508.14160) · [代码](https://github.com/alibaba-damo-academy/RynnEC) |
| [PaLM-E：具身多模态语言模型](论文逐篇解读/P053.md) | 将视觉与机器人状态嵌入语言模型上下文，用于具身规划、操作和导航，输出仍为语言层。 | [原文](https://arxiv.org/abs/2303.03378) · [项目页](https://palm-e.github.io/) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [ASENA](https://asena-bot.github.io/) | 具身理解与Agent规划 | 编码Agent从执行记录中修订笔记和程序技能，固定模型权重下重复任务表现提升；可选4B单目导航器输出机体航点，并在受监督G1任务中支持无预建地图的搜索与交互。 · [解读](论文逐篇解读/P373.md) |
| [Astra](https://astra-mobility.github.io/) | 层级多模态移动机器人系统 | 全局层融合视觉语言与拓扑语义定位，局部层学习自监督4D表征并用流匹配生成轨迹计划，同时估计里程计以支持移动机器人执行。 · [解读](论文逐篇解读/P456.md) |
| [BrickCraft-Duo](https://jichuan-yu.github.io/BrickCraft-Duo/) | 具身理解与Agent规划 | BrickCraft-Duo先用装配约束组织长程积木任务，再学习可复用单臂与双臂扩散技能，并通过双臂对称映射共享示范。系统把技能组合用于最多九步的真实装配，并以人在回路的针对性修正提高困难结构完成率。 · [解读](论文逐篇解读/P354.md) |
| [Capek 0.5](https://xpeng-robotics.github.io/capek-0.5/) | 执行中心视觉语言模型 | 将空间理解、时间推理、动作引导和状态核验拆分为专项能力训练后整合，使视觉语言模型面向具身指令执行和结果确认。 · [解读](论文逐篇解读/P449.md) |
| [Counterfactual Memory Audit](https://arxiv.org/abs/2609.27247) | 具身理解与Agent规划 | CMA把不同任务历史配对到相同当前输入，用同随机数查询冻结策略并将保存动作交叉放入两种评估世界，分别统计记忆敏感性、正确分支、匹配世界价值和配对可靠性。 · [解读](论文逐篇解读/P350.md) |
| [Dyna-2.1](https://www.dyna.co/dyna-2.1) | 全栈物理Agent | 由VLM工作流编排器拆解任务，DYNA-2世界动作模型在统一机器人表示中预测全身轨迹，模拟强化学习控制器再将手腕、肘部、胸部和足迹目标跟踪为关节与轮速命令。 · [解读](论文逐篇解读/P394.md) |
| [genisom_vln](https://github.com/zsibot/genisom_vln) | 视觉语言导航框架与基线 | 以MATRiX为环境组织视觉语言导航实验，含UniGoal零样本基线。RGB、深度和位姿用于构建占据图与前沿，VLM场景图辅助选取文本或图像目标，FMM规划路径后执行转向与前进；ROS 2/ZMQ桥连接感知和控制。 |
| [GO-2](https://www.agibot.com/article/231/detail/56.html) | 具身规划与执行模型 | 以Action CoT生成宏观动作意图，再由低频语义规划和高频动作跟随器逐级细化执行。 |
| [Hebbian RUA](https://github.com/Hebbian-Robotics/rua) | 机器人控制接口 | 为 SO-101 提供观测和结构化作业接口，服务端检查指令并结合实测关节状态逐步执行，返回作业结果和可回看的轨迹。 |
| [HoloAgent](https://github.com/HorizonRobotics/HoloAgent) | 具身Agent与机器人系统栈 | 以AgentOS技能图、空间记忆和执行反馈组织机器人任务，并通过ROS 2连接导航、感知节点及多本体适配工具。 · [解读](论文逐篇解读/P082.md) |
| [HY-Embodied](https://github.com/Tencent-Hunyuan/HY-Embodied) | 具身理解与Agent规划 | 沿用HY-Embodied VLM骨干并按状态理解、状态转移、序列自适应推理组织监督，以可验证推理后训练驱动视觉语言导航和仿真Agent决策。 |
| [HY-Embodied-0.5-X](https://github.com/Tencent-Hunyuan/HY-Embodied-0.5-X) | 具身多模态理解与推理模型 | 以图像或视频及文本对话为输入，执行空间理解、任务规划、动作预测、风险判断和失败反思。输出为推理文本及答案，可包含归一化点、目标框或二维轨迹，用于机器人场景理解与决策。 |
| [iFlax](https://sairlab.org/iflax/) | 具身理解与Agent规划 | 以PDDL任务关系图预测对象重要性，令规划器在逐步扩张的裁剪空间中搜索，并用所得计划生成训练伪标签；3R并行恢复补回关键对象、重建精简集合或谨慎回退扩张，输出高层计划并在Spot上调用技能执行。 · [解读](论文逐篇解读/P380.md) |
| [LightNav-0](https://github.com/lightorigins/LightNav-0) | 多本体视觉语言导航策略 | 以Qwen3-VL-4B和双通道指向token编码导航动作，通过RVQ动作token解码未来SE(2)航点并以近期历史压缩保持观察上下文；仓库提供部署服务与WebSocket机器人客户端。 · [解读](论文逐篇解读/P426.md) |
| [LT-Mem](https://lt-mem.github.io/) | 具身理解与Agent规划 | 将多次单目观察对齐到统一三维场景，以对象身份和变化频率维护当前状态、事件历史与统计记忆，支持物品移动、出现和消失等时序场景问答。 · [解读](论文逐篇解读/P375.md) |
| [ME-Brain 1.0](https://github.com/MachEmbodied/ME-Brain-1.0) | 具身理解与Agent规划 | ME-Brain把机器人执行记录整理为分层记忆，由认知核心抽取可迁移技能，并让动作模型按事件检索经验完成后续操作。 · [解读](论文逐篇解读/P231.md) |
| [ME-VLM](https://github.com/MachEmbodied/ME-VLM) | 具身理解与Agent规划 | ME-VLM把物理场景理解、空间与时序推理、Agent任务规划和执行结果检查统一训练，并提供适配端侧部署的4B版本。 · [解读](论文逐篇解读/P232.md) |
| [Mibot-RUA-Preview](https://github.com/ffanyt/Mibot-RUA-Preview) | 机器人使用智能体 | 在 RoboDojo 中读取三路 RGB 与双臂状态，编写和运行 Python 程序。将练习中验证过的经验和工具保存为快照，在其他布局测试时冻结使用。 |
| [MiniCPM-Robot](https://github.com/OpenBMB/MiniCPM-Robot) | 端侧机器人感知与决策工具集 | 提供端侧多模态模型的视觉跟踪、目标理解和动作决策接口，支持Jetson、ROS 2及机器人SDK集成。 |
| [NavProbe](https://arxiv.org/abs/2609.27526) | 具身理解与Agent规划 | NavProbe以动态子目标议程、拓扑情景记忆和实体索引管理导航历史，在推理缺少证据时按需检索图像或几何记录，核实后修订议程并输出航点、垂直移动、回退或停止技能。论文在R2R-CE、RxR-CE、HM3D-v2上报告仿真结果，并展示Galaxea R1Pro实机部署流程。 · [解读](论文逐篇解读/P360.md) |
| [OpenLoong-Brain](https://github.com/loongOpen/OpenLoong-Brain) | 任务规划与技能系统 | 将人形任务指令映射到可执行技能和机器人接口，提供技能调度、调用与执行框架。 |
| [Pelican-VL](https://github.com/Open-X-Humanoid/pelican-vl) | 人形机器人多模态具身大脑 | 从视觉语言输入形成空间理解、任务推理和高层动作目标，为下层策略或运动控制提供计划。 |
| [Robix](https://robix-seed.github.io/robix/) | 机器人交互推理与规划模型 | 通过持续预训练、监督微调和强化学习构建交互推理模型，并将高层通用模型与低层控制器组合执行长程任务。 · [解读](论文逐篇解读/P457.md) |
| [RoboAssist](https://roboassist.github.io/) | 具身理解与Agent规划 | 把人的部分可观测流程与机器人技能任务分轨维护，以证据门控和仅重规划受影响后缀应对请求变化，并用导航、交接与运行时监督三层机制约束G1执行；实验为非临床模拟手术辅助流程。 · [解读](论文逐篇解读/P371.md) |
| [RoboClaw](https://github.com/RoboClaw-Robotics/RoboClaw) | VLM驱动的长时程机器人Agent框架 | 以VLM Agent循环组织长时程任务并连接数据采集、策略训练和部署；EAP动作序列用于继续任务或从执行偏差中恢复。 · [解读](论文逐篇解读/P440.md) |
| [robocup_demo](https://github.com/BoosterRobotics/robocup_demo) | RoboCup比赛感知与决策 | 面向Booster K1/T1的RoboCup足球机器人应用：YOLOv8视觉程序检测机器人、球和场地并估计机器人坐标系位置，brain结合视觉与裁判GameController状态作比赛决策和动作控制，game_controller将裁判广播转成ROS2消息。 |
| [RxBrain-1.0](https://github.com/Tencent-Hunyuan/Hy-Embodied-RxBrain-1.0) | 具身理解与Agent规划 | 以交错语言推理和图像子目标表达具身计划，通过视频状态预测、联合子目标想象与自动任务视频标注训练认知模型，并扩展连续动作头完成真机操作。 · [解读](论文逐篇解读/P292.md) |
| [RynnEC](https://github.com/alibaba-damo-academy/RynnEC) | 具身理解与Agent规划 | 以视频区域编码器和SAM2掩码解码器增强具身视频认知，输入第一人称视频、问题及可选区域提示，输出物体/空间文字答案或跨帧实例掩码，并以四阶段训练整合对象、空间与指代分割能力。 · [解读](论文逐篇解读/P278.md) |
| [RynnValue](https://github.com/alibaba-damo-academy/RynnValue) | 具身理解与Agent规划 | 以任务语言、本体元数据和多帧观察估计逐帧剩余完成时间及相邻帧有符号时间位移，并辅助输出任务描述/匹配/成功判断；将时间距离势函数接入在线离线RL、价值筛选和冻结策略候选动作重排。 · [解读](论文逐篇解读/P282.md) |
| [Self-Refining VLM for Robotic Failure Detection](https://www.amazon.science/publications/self-refining-vision-language-model-for-robotic-failure-detection-and-reasoning) | 模型与研究资源 | 论文提出自我精炼视觉语言模型，迭代预测机器人操作成功或失败及自然语言原因；未展示自动恢复执行。 |
| [tron1-agent](https://github.com/limxdynamics/tron1-agent) | 语音交互与动作工具调用 | TRON机器人实时语音Agent：FunASR语音识别、silero-vad过滤、LLM生成对话并经TTS播报；支持中断、会话记忆、工具/任务管理及TRON硬件动作调用。 |
| [UrbanVLA](https://github.com/GalaxyGeneralRobotics/UrbanVLA) | 城市开放环境视觉语言导航模型 | 输入结构化路线说明（含路线点和下一转向信息）与多摄像头RGB观察，预测当前自我坐标系下的SE(2)局部轨迹航点。先用仿真示范与网络导航视频监督微调，再通过仿真和真实数据上的IQL离线强化微调，学习城市微出行的路线跟随、避障与行人交互。 |
| [VAP-TAMP](https://github.com/aoloo-r/VAP-TAMP) | 具身理解与Agent规划 | 从RGB-D和语言目标构建动态场景图及PDDL问题，以动作前提和效果组成VLM谓词核验；问法分歧或视野不足时主动换视角，确认状态偏差后更新场景图并重规划，输出由参数化运动技能执行的任务计划。 · [解读](论文逐篇解读/P381.md) |
| [X-Planner](https://github.com/X-Square-Robot/Xplanner) | 事件结构化具身规划 | X-Planner将长程操作拆为Task、Subtask、Action、Segment事件并输出结构化状态和滚动计划；可选择可读事件计划或Staircase Decoding潜在规划，再把计划交给下游World-Action模型执行。 · [解读](论文逐篇解读/P415.md) |

[返回本页导航](#本页导航)

## 训练、部署与评测工具

综合训练平台、本体适配、推理部署、数据处理与模型评测工具。

**14** 篇论文／报告 · **20** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [VIGIL：具身智能体终止判断评测](论文逐篇解读/P454.md) | VIGIL将隐藏世界状态完成W与正确终止报告基准成功B分开评分；在八族冻结1000个episode和20个模型上，比较相似W系统的B最多相差19.7个百分点。 | [原文](https://arxiv.org/abs/2605.08747) · [项目页](https://xpeng-robotics.github.io/vigil/) |
| [FoldQuantVLA：一致折叠驱动的视觉语言动作模型原生低比特量化](论文逐篇解读/P357.md) | FoldQuantVLA在无需策略再训练的后训练量化中，为共享激活位置固定一致变换坐标，将其逆变换折叠进各消费者权重，并在原生整数路径执行W4A4；对语言主干敏感输出投影可采用选择性W8A8。Orin实机评估显示四项任务合计成功率为92.5%，均匀W4A4为80.0%。 | [原文](https://arxiv.org/abs/2609.24433) · [代码](https://github.com/cair-vinuni/FoldQuantVLA) · [项目页](https://review-artifact-27f4.github.io/foldquantvla/) |
| [GAUGE：用真实测量诊断仿真与视频世界模型](论文逐篇解读/P320.md) | GAUGE以22类真实运动捕捉实验、校准物理参数和重复试验误差为共同参照，分别比较数值物理引擎的轨迹保真度与视频世界模型的物理定律拟合、参数准确度。 | [原文](https://arxiv.org/abs/2608.05948) · [代码](https://github.com/InternRobotics/GAUGE) · [项目页](https://internrobotics.github.io/GAUGE/) |
| [HIL-UMI：在UMI示教流上进行人机协同VLA后训练](论文逐篇解读/P352.md) | HIL-UMI在UMI人类演示流中并行比较π0.5动作分布并采集策略盲区，另以低优势进度片段修正价值估计，再用混合历史/新增数据做优势条件克隆。 | [原文](https://arxiv.org/abs/2609.20659) · [项目页](https://hil-umi.github.io/) |
| [Action-JND：按动作可容忍扰动压缩视觉语言动作模型 Token](论文逐篇解读/P358.md) | Action-JND训练轻量逐Token容忍度估计器，预测视觉特征扰动在多大程度内仍能维持VLA动作响应；推理时将容忍度分数用于时序KV复用或直接剪枝。LIBERO上的OpenVLA实验在87.5%剪枝时报告42.00%平均成功率与30.16 ms延迟。 | [原文](https://arxiv.org/abs/2608.21247) |
| [RTR：潜空间高频连续动作块与异步执行连续性](论文逐篇解读/P312.md) | 以连续VAE压缩60Hz高频动作块，并用Reuse-then-Refine重整异步推理后的拼接轨迹，改善xArm接触操作的动作平滑性、块间连续和执行时长。 | [原文](https://arxiv.org/abs/2605.24931) · [代码](https://github.com/tars-robotics/RTR) |
| [PhysCapBench：评测视频描述中的物理过程](论文逐篇解读/P554.md) | 用接触、形变和因果等物理维度评估视频描述的质量，研究描述作为物理学习监督时保留了哪些信息。 | [原文](https://arxiv.org/abs/2611.16424) · [代码](https://github.com/hfwang2001/PhysCapBench) · [项目页](https://hfwang2001.github.io/physcapbench-site/) |
| [SOP：把多机器人在线采集和VLA后训练连成系统](论文逐篇解读/P444.md) | SOP是多机器人在线后训练系统：并行actor将自主轨迹和人工介入上传在线缓冲区，云端learner混合离线数据更新共享VLA并异步分发；HG-DAgger与RECAP实机验证中，四actor配置在180分钟达到0.925成功率，达到0.8用时71.7分钟。 | [原文](https://arxiv.org/abs/2601.03044) · [项目页](https://finch.agibot.com/research/sop) |
| [GPT-as-Policy：大模型数值动作能力的六域评测](论文逐篇解读/P374.md) | 在夹爪、灵巧手、移动操作、导航、行走和人形移动操作六域评估GPT-6 Astra直接数值动作控制及与低层策略或全身控制器协作的接口和效果；人形实验中13/30项任务的回报超过已发表基线。 | [原文](https://arxiv.org/abs/2609.38537) · [代码](https://github.com/anonymous-report-421/GPT-as-Policy) · [项目页](https://galaxygeneralrobotics.github.io/astra-policy/) |
| [EffVLA：由动作头初始化、规模与延迟共同决定的高效 VLA](论文逐篇解读/P356.md) | EffVLA固定SigLIP2/Qwen2.5骨干与训练流程，系统比较动作头结构、损失、初始化、规模和推理轮数，并配对测量设备延迟。论文发现从语言主干复制末层初始化是跨规模最稳定的性能因素，并在LIBERO扰动集和SO-ARM101分拣任务验证迁移。 | [原文](https://arxiv.org/abs/2609.13984) · [代码](https://github.com/MindVLA-Team/EFFVLA) · [项目页](https://mindvla-team.github.io/EFFVLA) |
| [WAM 实时执行：异步动作块衔接与控制平滑](论文逐篇解读/P439.md) | 比较世界动作模型的同步与异步动作块执行及四种衔接策略；在10 Hz双臂平台的三类任务实测中，时序对齐是前提，训练时前缀条件化整体兼顾精度、平滑度与耗时。 | [原文](https://arxiv.org/abs/2608.01880) · [代码](https://github.com/shengshu-ai/Motubrain) · [项目页](https://www.motubrain.cn/en/blog/beyond-stalls-deploying-world-action-models/) |
| [WorldArena：具身世界模型感知与功能效用统一评测基准](论文逐篇解读/P116.md) | 以视觉指标和数据生成、策略评价、动作规划任务共同评估具身世界模型的感知与功能效用。 | [原文](https://arxiv.org/abs/2602.08971) · [代码](https://github.com/tsinghua-fib-lab/WorldArena) · [项目页](https://world-arena.ai/) |
| [Real-Time Chunking：在动作执行期间异步生成连续动作块](论文逐篇解读/P389.md) | 异步生成动作块，以固定执行前缀和软掩码动作补全协调推理延迟及跨块连续性。 | [原文](https://arxiv.org/abs/2506.07339) · [代码](https://github.com/Physical-Intelligence/real-time-chunking-kinetix) |
| [Training-Time Action Conditioning：训练期动作前缀条件化](论文逐篇解读/P403.md) | 训练阶段随机模拟推理延迟，把已提交动作前缀作为干净条件并仅对动作后缀计算流匹配损失，从而将RTC前缀补全能力前移至训练；Dynamic Kinetix高延迟评测优于推理期RTC，π0.6箱体组装与意式咖啡真机任务维持相近表现且降低推理延迟。 | [原文](https://arxiv.org/abs/2512.05964) · [代码](https://github.com/Physical-Intelligence/real-time-chunking-kinetix) · [项目页](https://pi.website/research/real_time_chunking) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [Action-JND](https://arxiv.org/abs/2608.21247) | 训练、部署与评测工具 | Action-JND训练轻量逐Token容忍度估计器，预测视觉特征扰动在多大程度内仍能维持VLA动作响应；推理时将容忍度分数用于时序KV复用或直接剪枝。LIBERO上的OpenVLA实验在87.5%剪枝时报告42.00%平均成功率与30.16 ms延迟。 · [解读](论文逐篇解读/P358.md) |
| [DROID Policy Learning](https://github.com/droid-dataset/droid_policy_learning) | 真实数据学习 | 在robomimic上扩展DROID的RLDS数据读取、策略训练和评测流程，并提供可选真实机器人控制接口。 |
| [EffVLA](https://github.com/MindVLA-Team/EFFVLA) | 训练、部署与评测工具 | EffVLA固定SigLIP2/Qwen2.5骨干与训练流程，系统比较动作头结构、损失、初始化、规模和推理轮数，并配对测量设备延迟。论文发现从语言主干复制末层初始化是跨规模最稳定的性能因素，并在LIBERO扰动集和SO-ARM101分拣任务验证迁移。 · [解读](论文逐篇解读/P356.md) |
| [flexiv_trainer](https://github.com/flexivrobotics/flexiv_trainer) | 机器人学习训练平台 | 面向非夕机器人组织数据、训练与Physical AI技能开发流程，连接硬件接口和策略验证。 |
| [FluxVLA Engine](https://github.com/FluxVLA/FluxVLA) | VLA全链路工程平台 | 以统一配置连接LeRobot数据、策略训练、仿真评测和机器人接口；集成Fast-WAM、DiT4DiT、GR00T N1.7及RoboCasa配方。Oli全身推理接口处理关节目标、底座位姿和手部开合，默认使用33维状态与42维动作。 · [解读](论文逐篇解读/P212.md) |
| [FoldQuantVLA](https://github.com/cair-vinuni/FoldQuantVLA) | 训练、部署与评测工具 | FoldQuantVLA在无需策略再训练的后训练量化中，为共享激活位置固定一致变换坐标，将其逆变换折叠进各消费者权重，并在原生整数路径执行W4A4；对语言主干敏感输出投影可采用选择性W8A8。Orin实机评估显示四项任务合计成功率为92.5%，均匀W4A4为80.0%。 · [解读](论文逐篇解读/P357.md) |
| [fourier-lerobot](https://github.com/FFTAI/fourier-lerobot) | VLA训练与部署 | 将相机、语言和机器人状态输入策略生成动作块，再连接本体接口执行并回收任务结果。 |
| [GAUGE](https://github.com/InternRobotics/GAUGE) | 训练、部署与评测工具 | GAUGE以22类真实运动捕捉实验、校准物理参数和重复试验误差为共同参照，分别比较数值物理引擎的轨迹保真度与视频世界模型的物理定律拟合、参数准确度。 · [解读](论文逐篇解读/P320.md) |
| [GPT-as-Policy](https://github.com/anonymous-report-421/GPT-as-Policy) | 训练、部署与评测工具 | 在夹爪、灵巧手、移动操作、导航、行走和人形移动操作六域评估GPT-6 Astra直接数值动作控制及与低层策略或全身控制器协作的接口和效果；人形实验中13/30项任务的回报超过已发表基线。 · [解读](论文逐篇解读/P374.md) |
| [gr00t-agilex](https://github.com/agilexrobotics/gr00t-agilex) | VLA训练与部署 | 将相机、语言和机器人状态输入策略生成动作块，再连接本体接口执行并回收任务结果。 |
| [HIL-UMI](https://hil-umi.github.io/) | 训练、部署与评测工具 | HIL-UMI在UMI人类演示流中并行比较π0.5动作分布并采集策略盲区，另以低优势进度片段修正价值估计，再用混合历史/新增数据做优势条件克隆。 · [解读](论文逐篇解读/P352.md) |
| [lerobot-agilex](https://github.com/agilexrobotics/lerobot-agilex) | VLA训练与部署 | 将相机、语言和机器人状态输入策略生成动作块，再连接本体接口执行并回收任务结果。 |
| [magicbot-gen1_pi0_demo](https://github.com/MagiclabRobotics/magicbot-gen1_pi0_demo) | VLA与机器人策略 | 展示pi0类视觉语言策略接入MagicBot Gen1的模型、观测和机器人执行接口。 |
| [openpi-agilex](https://github.com/agilexrobotics/openpi-agilex) | VLA训练与部署 | 将相机、语言和机器人状态输入策略生成动作块，再连接本体接口执行并回收任务结果。 |
| [real-time-chunking-kinetix](https://github.com/Physical-Intelligence/real-time-chunking-kinetix) | 论文复现代码与实验数据 | 复现实时动作分块研究的Kinetix仿真实验代码，包含专家数据生成、模仿训练和仿真评估。 |
| [robotera_vla](https://github.com/roboterax/robotera_vla) | VLA训练与部署 | 将相机、语言和机器人状态输入策略生成动作块，再连接本体接口执行并回收任务结果。 |
| [RTR](https://github.com/tars-robotics/RTR) | 训练、部署与评测工具 | 以连续VAE压缩60Hz高频动作块，并用Reuse-then-Refine重整异步推理后的拼接轨迹，改善xArm接触操作的动作平滑性、块间连续和执行时长。 · [解读](论文逐篇解读/P312.md) |
| [tron2_openpi](https://github.com/limxdynamics/tron2_openpi) | VLA训练与部署 | 将相机、语言和机器人状态输入策略生成动作块，再连接本体接口执行并回收任务结果。 |
| [WorldArena](https://github.com/tsinghua-fib-lab/WorldArena) | 世界模型功能评测 | 以感知指标和任务评测衡量世界模型能力，并在仿真与真实机器人上检查视频质量能否转化为策略收益。 · [解读](论文逐篇解读/P116.md) |
| [wuji-openpi](https://github.com/wuji-technology/wuji-openpi) | VLA训练与部署 | 扩展OpenPI以支持双臂和双Wuji Hand，连接ROS 2示范、LeRobot转换、微调、策略服务及真机推理。 |

[返回本页导航](#本页导航)

## 相关资料

- [技术与研究](README.md) · [书籍与课程](../强化学习开发者必备开源资料/书籍与课程.md)
