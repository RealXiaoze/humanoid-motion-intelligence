# Locomotion与运动先验

<!-- direction-links:start -->
研究方向入口：[运动控制与全身行为](研究方向_运动控制与全身行为.md)

相关专题：[人形机器人运控基模与调用路线](专题_运控基模与调用路线.md) · [人形机器人视觉运控与场景交互](专题_视觉运控与场景交互.md) · [JEPA：从预测表征到机器人运动控制](专题_JEPA与机器人运动控制.md)
<!-- direction-links:end -->

> 自主移动、地形适应与运动先验，汇总相关论文、方法与项目。

当前收录 **92** 篇论文／技术报告、**84** 个项目、**1** 门课程。

## 本页导航

[基础行走与自然步态](#基础行走与自然步态) · [视觉与地形感知运控](#视觉与地形感知运控) · [技能表示与行为基座](#技能表示与行为基座) · [抗扰与保护性控制](#抗扰与保护性控制) · [训练框架与本体适配](#训练框架与本体适配) · [相关资料](#相关资料)

[运控基模与调用路线](专题_运控基模与调用路线.md) · [接触、柔顺与物体状态](研究方向_物体交互与全身操作.md#route-dynamic-adaptation-prediction)

## 基础行走与自然步态

平衡、速度跟踪、走跑与运动适应，以及利用示范和运动先验学习自然步态。

**20** 篇论文／报告 · **9** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [Driving the Style：用速度指令驱动示范中的全身风格](论文逐篇解读/P566.md) | 以全身跟踪奖励训练速度条件策略并在执行时复现示范风格。 | [原文](https://arxiv.org/abs/2611.20888v1) |
| [GaitSpan：从冻结行走策略扩展连续走跑能力](论文逐篇解读/P147.md) | 冻结行走策略并以动作波、SLIP事件塑形和残差策略扩展人形慢跑、跑步与地形移动。 | [原文](https://arxiv.org/abs/2607.12114) · [项目页](https://gaitspan2026.github.io/) |
| [Fly-Inspired Recurrent Controller：飞虫启发循环网络的人形机器人行走分析](论文逐篇解读/P339.md) | 论文分析固定T_graph检查点的神经状态—身体闭环：82维身体与命令输入经投影进入3,609维循环核心，由135个电机神经元标记状态读出15个关节目标，在MuJoCo G1上以50 Hz运行。控制器完成63项地形、速度和初始偏航组合中的61项；重置循环状态后标称偏航成功从19/21降为0/21。 | [原文](https://arxiv.org/abs/2609.27001) |
| [HuMBLE：人类动作驱动的具身行走行为学习](论文逐篇解读/P492.md) | 将全参考教师蒸馏为仅依赖本体状态和速度指令的学生，再以模仿与随机指令任务联合微调，实现自然步态和可操控Locomotion。 | [原文](https://arxiv.org/abs/2610.10489) |
| [PDM：并行训练跟踪与任务策略，让在线动作成为模仿示范](论文逐篇解读/P632.md) | 并行训练动作跟踪与下游任务策略，以跟踪器在线产生的随机轨迹训练判别器，改善足式机器人对抗模仿。 | [原文](https://arxiv.org/abs/2611.37622) |
| [State-Dependent AMP：基于状态相关对抗运动先验的统一行走、跑步与恢复](论文逐篇解读/P106.md) | 用状态门控选择走、跑和恢复运动先验，由同一PPO策略完成速度跟踪与人形真机控制。 | [原文](https://arxiv.org/abs/2605.18611) |
| [DBHL：基于ZMP奖励的无外部感知窄地形全身运动](论文逐篇解读/P129.md) | 将ZMP与角动量约束写入PPO奖励，以本体历史控制人形窄路、障碍和负载行走。 | [原文](https://arxiv.org/abs/2502.17219) · [项目页](https://whole-body-loco.github.io/) |
| [GMP：用生成式运动先验监督自然人形行走](论文逐篇解读/P136.md) | 由条件VAE生成未来动作参考并转为监督信号，训练可调速度的人形行走策略。 | [原文](https://arxiv.org/abs/2503.09015) · [项目页](https://sites.google.com/view/humanoid-gmp) |
| [SMP：把动作扩散模型变成可复用的运动奖励](论文逐篇解读/P137.md) | 复用冻结扩散模型的运动分数作为SDS奖励，训练物理角色移动与风格控制技能。 | [原文](https://arxiv.org/abs/2512.03028) · [代码](https://github.com/xbpeng/MimicKit) · [项目页](https://yxmu.foo/smp-page/) |
| [Denoising World Model Locomotion：基于去噪世界模型的复杂地形人形运动控制](论文逐篇解读/P017.md) | 循环编码器以特权真值重建去噪潜状态，供PPO直接输出关节目标，用于人形地形行走。 | [原文](https://arxiv.org/abs/2408.14472) |
| [Real-World Humanoid Locomotion：基于强化学习的真实世界人形运动控制](论文逐篇解读/P014.md) | 以特权教师训练、历史Transformer学生适配Digit本体观测，输出关节PD目标用于真机行走与恢复。 | [原文](https://doi.org/10.1126/scirobotics.adi9579) · [项目页](https://learning-humanoid-locomotion.github.io/) |
| [DreamWaQ：基于隐式地形想象的鲁棒四足运动控制](论文逐篇解读/P125.md) | 从本体历史估计四足速度和地形潜变量，以PPO学习粗糙地面、台阶及户外行走。 | [原文](https://arxiv.org/abs/2301.10602) · [代码](https://github.com/Manaro-Alpha/DreamWaQ) · [项目页](https://sites.google.com/view/dreamwaq) |
| [AMP Locomotion：以对抗运动先验替代复杂奖励函数的四足运动控制](论文逐篇解读/P023.md) | 用对抗运动先验提供四足步态风格奖励，并以显式速度任务奖励训练移动策略。 | [原文](https://arxiv.org/abs/2203.15103) |
| [Rapid Locomotion：基于强化学习的高速运动控制](论文逐篇解读/P011.md) | 以二维命令课程扩展高速走跑范围，并从历史状态动作估计动力学潜变量用于真机控制。 | [原文](https://arxiv.org/abs/2205.02824) · [项目页](https://agility.csail.mit.edu/) |
| [AMP：面向风格化物理角色控制的对抗运动先验](论文逐篇解读/P022.md) | 以对抗判别器从动作数据学习短时运动先验，配合PPO控制物理角色的动作风格与移动。 | [原文](https://arxiv.org/abs/2104.02180) · [代码](https://github.com/nv-tlabs/ASE) · [项目页](https://xbpeng.github.io/projects/AMP/) |
| [Learning to Walk in Minutes：基于大规模并行深度强化学习的快速行走训练](论文逐篇解读/P010.md) | 用GPU并行PPO和渐进地形课程训练四足行走、越障与复杂地形适应策略。 | [原文](https://arxiv.org/abs/2109.11978) · [代码](https://github.com/leggedrobotics/legged_gym) |
| [RMA：面向腿式机器人的快速运动适应](论文逐篇解读/P009.md) | 从状态动作历史估计动力学潜变量，使腿式行走策略在部署时快速适应负载与地面变化。 | [原文](https://arxiv.org/abs/2107.04034) · [项目页](https://ashish-kmr.github.io/rma-legged-robots/) |
| [Challenging Terrain Locomotion：复杂地形四足运动控制学习](论文逐篇解读/P008.md) | 以特权教师和本体历史学生学习四足地形行走策略，通过接触反馈适应复杂地面。 | [原文](https://doi.org/10.1126/scirobotics.abc5986) |
| [Agile Motor Skills：面向腿式机器人的敏捷动态运动技能学习](论文逐篇解读/P007.md) | 结合执行器网络与域随机化训练腿式行走、跑步和恢复策略，并处理仿真到真机差异。 | [原文](https://doi.org/10.1126/scirobotics.aau5872) |
| [Sim-to-Real 2018：用执行器辨识与随机化跨越四足仿真差距](论文逐篇解读/P144.md) | 结合直流电机模型、延迟仿真、系统辨识和域随机化，训练四足走跑的Sim2Real策略。 | [原文](https://arxiv.org/abs/1804.10332) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [AMP_mjlab](https://github.com/ccrpRepo/AMP_mjlab) | AMP人形控制实现 | 在MJLab提供G1地形AMP任务、动作转换、行走跑步与跌倒恢复训练及ONNX导出；实机状态由外部仓库接入。 |
| [DBHL窄地形全身运动](https://whole-body-loco.github.io/) | 本体感知复杂地形运动 | 仅依赖本体感觉在狭窄未知地形行走，以扩展ZMP和全身任务奖励约束落脚、躯干与摆臂。 · [解读](论文逐篇解读/P129.md) |
| [DreamWaQ（社区实现）](https://github.com/Manaro-Alpha/DreamWaQ) | 感知运动复现 | 社区实现在Isaac Gym与legged_gym中加入本体历史编码、速度估计和潜变量辅助学习，与PPO联合训练Go1运动策略。部署脚本用历史编码器与actor推理动作，通过LCM硬件接口构成Go1控制闭环。 · [解读](论文逐篇解读/P125.md) |
| [Fly-Inspired Recurrent Controller](https://arxiv.org/abs/2609.27001) | 基础行走与自然步态 | 论文分析固定T_graph检查点的神经状态—身体闭环：82维身体与命令输入经投影进入3,609维循环核心，由135个电机神经元标记状态读出15个关节目标，在MuJoCo G1上以50 Hz运行。控制器完成63项地形、速度和初始偏航组合中的61项；重置循环状态后标称偏航成功从19/21降为0/21。 · [解读](论文逐篇解读/P339.md) |
| [Generative Motion Prior](https://sites.google.com/view/humanoid-gmp) | 生成式自然行走参考 | 以条件VAE在线生成重定向后的机器人未来参考，并训练速度策略跟踪，用于生成式自然行走控制。 · [解读](论文逐篇解读/P136.md) |
| [Legged Lab DWAQ（Unitree G1）](https://gitee.com/chaomingsanhua/legged_lab) | 感知运动复现 | 在Legged Lab为G1复现DreamWaQ式历史VAE速度与环境潜变量估计并训练PPO盲走策略；缺少AdaBoot和实机通信链路。 |
| [ModelBasedFootstepPlanning-IROS2024](https://github.com/hojae-io/ModelBasedFootstepPlanning-IROS2024) | 模型落脚规划与无模型策略结合实现 | 线性倒立摆模型根据质心、速度和脚状态规划目标落脚点，PPO策略接收本体状态、落脚目标和速度命令，输出残差关节PD目标。仓库提供LIPM分析、MIT Humanoid训练、策略回放和ONNX导出。 |
| [motion_imitation](https://github.com/erwincoumans/motion_imitation) | 四足参考动作模仿经典实现 | 将动物参考动作重定向到四足本体，以任务状态、动作相位和跟踪奖励学习步态与动态技能。 |
| [rl_amp](https://github.com/fan-ziqi/rl_amp) | legged_gym最小改动AMP实现 | 在legged_gym与rsl_rl中加入专家动作、AMP观测、判别器和先验奖励，构成最小改动的AMP实现。 |

[返回本页导航](#本页导航)

## 视觉与地形感知运控

利用视觉与地形信息调整运动，涵盖落脚、越障、跑酷和目标驱动移动。

**35** 篇论文／报告 · **20** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [Ada-BFM：让行为基座感知地形与物体](论文逐篇解读/P605.md) | 在冻结的行为基座上训练深度编码及轻量适配器，复用原有动作完成地形和物体交互。 | [原文](https://arxiv.org/abs/2611.31863v1) · [项目页](https://ada-bfm.github.io/) |
| [AFP：让全身接触力先验指导人形跑酷](论文逐篇解读/P674.md) | 从单段跑酷仿真执行取得力与加速度，双判别器指导深度策略自主翻越；部署不读参考或力，四边界条件实机共19/20成功。 | [原文](https://arxiv.org/abs/2612.07133) |
| [DAVIS：深度视觉驱动的人形足球技能](论文逐篇解读/P218.md) | 以头部深度图和本体历史端到端输出全身PD目标，使用可见性几何监督、真值渐进替换与AMP先验训练射门和盘带。 | [原文](https://arxiv.org/abs/2609.28175) · [项目页](https://thusi-lab.github.io/DAVIS/) |
| [Deep Whole-Body Parkour：基于深度强化学习的全身跑酷控制](论文逐篇解读/P020.md) | 将场景扫描与人体示范配对，以参考、本体历史和深度输入修正人形跑酷中的多接触时机。 | [原文](https://arxiv.org/abs/2601.07701) · [代码](https://github.com/project-instinct/InstinctLab/blob/main/source/instinctlab/instinctlab/tasks/shadowing/README.md) · [项目页](https://project-instinct.github.io/deep-whole-body-parkour/) |
| [DODGER：面向动态障碍导航的安全引导强化学习](论文逐篇解读/P367.md) | 训练阶段将动态抛物控制屏障函数（DPCBF）安全约束转为策略引导回报，策略依自身动作采样学习并输出导航命令供低层控制器跟踪；MuJoCo全身仿真和Unitree G1激光雷达实机验证动态避障。 | [原文](https://arxiv.org/abs/2609.38873) · [代码](https://github.com/psh0823/dodger) · [项目页](https://psh0823.github.io/dodger-homepage/) |
| [FootQuery：未来落脚点引导的深度历史检索](论文逐篇解读/P216.md) | 根据本体状态预测每只脚的下一触地点，并从深度历史中检索相关区域，与全局视觉记忆融合生成关节动作。 | [原文](https://arxiv.org/abs/2609.21447) |
| [Generate, Track, Improve：强化学习微调的感知多技能人形运动](论文逐篇解读/P215.md) | 以深度条件流匹配生成全身参考、CLF-RL跟踪器执行，并用结构化搜索与AWR微调生成器，改善未见地形通过和技能选择。 | [原文](https://arxiv.org/abs/2609.31577) · [项目页](https://zolkin1.github.io/generate-track-improve/) |
| [Hiking in the Wild：面向真实复杂地形的可扩展感知跑酷](论文逐篇解读/P132.md) | 从深度检测地形边缘并约束足部落点，训练人形在台阶、空隙等复杂地形自主行走。 | [原文](https://arxiv.org/abs/2601.07718) · [代码](https://github.com/project-instinct/InstinctLab/blob/main/source/instinctlab/instinctlab/tasks/parkour/README.md) · [项目页](https://project-instinct.github.io/hiking-in-the-wild/) |
| [ACP：基于接触规划的人形全身运动](论文逐篇解读/P514.md) | 通过机载感知预测身体与环境的未来接触，由接触条件控制器执行全身运动。 | [原文](https://arxiv.org/abs/2610.31608) |
| [JEPLO：融合激光雷达与本体历史的四足地形控制](论文逐篇解读/P727.md) | 联合预测深度与本体特征，用循环状态记住地形和身体的相对变化。机载以 10 Hz 刷新感知，策略以 50 Hz 输出关节目标。 | [原文](https://arxiv.org/abs/2609.15770) · [代码](https://github.com/ASIG-X/JEPLO) · [项目页](https://asig-x.github.io/jeplo_web/) |
| [稀疏三维结构穿越：利用激光点云完成起跳、臂荡与落地](论文逐篇解读/P650.md) | 通过原始激光雷达点云和分阶段多教师蒸馏，让人形机器人感知细杆并连续完成跳起、臂荡和落地。 | [原文](https://arxiv.org/abs/2608.29769) · [项目页](https://nemantor.github.io/sparse-3d-traversal-website/) |
| [Light-Loco-Parkour：多专家蒸馏与无标签切换的视觉全身跑酷](论文逐篇解读/P150.md) | 以多技能专家、DAgger蒸馏和奖励微调训练人形依据深度与速度切换跳跃攀爬动作。 | [原文](https://arxiv.org/abs/2608.02653) · [项目页](https://light-loco-parkour.github.io/) |
| [NEXUS：让人体参考动作适应机器人所在的地形](论文逐篇解读/P362.md) | 生成地形适应参考训练特权教师，再把控制能力蒸馏到读取深度、本体历史与原始人体参考的学生；输出关节位置目标，在G1上执行楼梯、斜坡及全身遥操作。 | [原文](https://arxiv.org/abs/2609.39000) · [项目页](https://nexus-humanoid.github.io/) |
| [PASSAGE：场景对齐动作生成驱动的人形障碍穿越](论文逐篇解读/P465.md) | 以场景对齐VR动捕训练三层高度图条件流匹配规划器，结合感知全身跟踪、RTC和冻结跟踪器下的规划RL，实现G1机载跨越、俯身与侧身穿越；仿真750回合无接触成功70.27%，50个实体布局完成50次、无接触45次。 | [原文](https://arxiv.org/abs/2609.18732) · [项目页](https://galaxygeneralrobotics.github.io/PASSAGE/) |
| [Perceptive BFM：面向机器人中心地形的人体运动先验适配](论文逐篇解读/P038.md) | 离线生成适应地形的示范，训练教师，再把关节目标换算到原始参考下蒸馏给学生。执行时根据局部高程修正脚步，上层仍发送原动作。 | [原文](https://arxiv.org/abs/2606.08059) · [代码](https://github.com/Mondo-Robotics/PMT) · [项目页](https://acodedog.github.io/perceptive-bfm/) |
| [PHP：基于运动匹配与多教师蒸馏的感知人形跑酷](论文逐篇解读/P133.md) | 以运动匹配拼接人类跑酷技能并蒸馏跟踪专家，按深度和速度命令衔接障碍动作。 | [原文](https://arxiv.org/abs/2602.15827) · [项目页](https://php-parkour.github.io/) |
| [Perceptive SONIC：在冻结动作先验上学习地形修正](论文逐篇解读/P622.md) | 冻结预训练全身动作先验，通过接触意图监督训练地形残差并蒸馏为深度观测策略以适应复杂地形。 | [原文](https://arxiv.org/abs/2611.35752) · [项目页](https://perceptive-sonic.github.io/) |
| [RIPPLE：让人形机器人适应会回弹的支撑面](论文逐篇解读/P606.md) | 在可形变弹性地面上学习平衡和起跳，让控制器适应足端接触引起的空间耦合和回弹。 | [原文](https://arxiv.org/abs/2611.34569v1) · [项目页](https://fly-pigTH.github.io/wave_rider/) |
| [SeeBFM：用局部地形调整步态，沿用平地上的行为指令](论文逐篇解读/P730.md) | 让策略根据局部高度调整步态，同时沿用平地上推断的行为指令。用地形与动作配对的示范微调基座，另训深度到高度的估计器。 | [原文](https://arxiv.org/abs/2612.20633) · [项目页](https://capfab.github.io/seebfm-media/) |
| [SHADOW：用平地动作学走楼梯，让接触反馈修正落脚前的动作](论文逐篇解读/P749.md) | 从平地示范学习跨地形跟踪，把足底支撑与台阶边缘的误差传回落地前的动作。部署时由深度观测和动作参考共同调整落脚。 | [原文](https://arxiv.org/abs/2612.18505) · [项目页](https://shadow-humanoid.github.io/) |
| [SOLO：稳定长时全地形感知人形运动](论文逐篇解读/P238.md) | 以查询式地形重建保留落脚相关细节，并用带未来状态分歧信用分配的蒸馏奖励训练仅依赖深度与本体感知的长时运动策略。 | [原文](https://arxiv.org/abs/2608.26583) · [项目页](https://sunpihai-up.github.io/solo/) |
| [SwingBot：用关键帧引导人形机器人连续换手臂荡](论文逐篇解读/P651.md) | 用逐渐退出的仿生关键帧引导探索，并从本体历史估计换手状态，使人形机器人学会连续横杆臂荡。 | [原文](https://arxiv.org/abs/2609.10283) · [项目页](https://ttbray.github.io/SwingBot/) |
| [TGI：让世界模型借助已知地形训练足式运动](论文逐篇解读/P628.md) | 在已知仿真地形上查询可微几何，让世界模型只学习机器人对地形的动力学响应并训练感知足式运动策略。 | [原文](https://arxiv.org/abs/2611.41771) · [代码](https://github.com/leggedrobotics/terrain-grounded-imagination) |
| [WM-LOCO：世界模型增强的受限落足地形运动](论文逐篇解读/P217.md) | 将RSSM循环世界模型与PPO联合训练，以历史状态、动作和深度预测形成供人形运动策略使用的记忆特征。 | [原文](https://arxiv.org/abs/2609.02542) · [项目页](https://m0puppet.github.io/wm-loco/) |
| [X-Loco：基于协同策略蒸馏的视觉通用人形运动控制](论文逐篇解读/P128.md) | 分别训练移动、恢复和协调专家并按场景蒸馏，形成视觉速度条件的人形移动策略。 | [原文](https://arxiv.org/abs/2603.03733) · [项目页](https://x-loco-humanoid.github.io/) |
| [DPL：以跨模态地形重建驱动深度感知人形运动](论文逐篇解读/P149.md) | 以深度合成、跨注意力地形重建和教师学生蒸馏，将深度输入映射为人形地形行走动作。 | [原文](https://arxiv.org/abs/2510.07152) |
| [DreamPolicy：面向可扩展人形运动控制的统一世界模型策略](论文逐篇解读/P018.md) | 用地形条件扩散模型生成未来身体状态，并由统一策略跟踪以执行人形行走和地形适应。 | [原文](https://arxiv.org/abs/2505.18780) · [项目页](https://dreampolicy.github.io/) |
| [Vision-Driven Soccer：把不可靠视觉接入人形机器人反应式全身控制](论文逐篇解读/P182.md) | 将对象中心视觉、本体历史估计和关节控制合入强化学习策略，在仿真训练人形足球技能。 | [原文](https://arxiv.org/abs/2511.03996) · [代码](https://doi.org/10.5281/zenodo.21620490) · [项目页](https://humanoid-kick.github.io/) |
| [LEGO-H：面向复杂山径的人形机器人一体化技能学习](论文逐篇解读/P019.md) | 结合时序局部目标、特权运动教师和视觉学生，联合学习复杂山径导航与人形行走技能。 | [原文](https://arxiv.org/abs/2505.06218) · [项目页](https://lego-h-humanoidrobothiking.github.io/) |
| [MoRE：面向复杂地形拟人步态切换的残差专家混合策略](论文逐篇解读/P126.md) | 以基础地形策略配合残差专家和运动判别器，组合复杂地形通行与拟人步态控制策略。 | [原文](https://arxiv.org/abs/2506.08840) · [代码](https://github.com/TeleHuman/MoRE) · [项目页](https://more-humanoid.github.io/) |
| [Skild Vision Locomotion：视觉反馈驱动的端到端地形运动](论文逐篇解读/P397.md) | Skild Brain低层控制策略把在线原始视觉与关节反馈直接映射为电机命令，在未知楼梯、间隙、障碍和负载地形中连续调整步态而不依赖地图或模式切换。 | [原文](https://www.skild.ai/blogs/one-policy-all-scenarios) |
| [Humanoid Parkour：人形机器人跑酷技能学习](论文逐篇解读/P016.md) | 以特权全身策略和DAgger视觉学生串联深度感知，用于人形多障碍跑酷。 | [原文](https://arxiv.org/abs/2406.10759) · [代码](https://github.com/ZiwenZhuang/parkour) · [项目页](https://humanoid4parkour.github.io/) |
| [Extreme Parkour：面向腿式机器人的极限跑酷控制](论文逐篇解读/P013.md) | 先用特权教师学习四足跑酷，再以深度视觉学生控制跨越、攀爬等复杂障碍动作技能。 | [原文](https://arxiv.org/abs/2309.14341) · [项目页](https://extreme-parkour.github.io/) |
| [Robot Parkour：基于软硬动力学约束课程的视觉跑酷学习](论文逐篇解读/P130.md) | 以软到硬动力学课程训练四足跑酷专家，再蒸馏为接收深度的多技能视觉策略。 | [原文](https://arxiv.org/abs/2309.05665) · [代码](https://github.com/ZiwenZhuang/parkour) · [项目页](https://robot-parkour.github.io/) |
| [Robust Perceptive Locomotion：面向野外四足机器人的鲁棒感知运动控制](论文逐篇解读/P012.md) | 融合带噪地形图与本体历史的循环策略，用于野外四足感知行走及感知失效时的反馈控制。 | [原文](https://arxiv.org/abs/2201.08117) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [Click-and-Traverse](https://github.com/GalaxyGeneralRobotics/Click-and-Traverse) | 点击目标驱动的人形复杂地形移动 | 用户在网格地图上点击目标；HumanoidPF将目标与障碍关系编码为多个身体部位的方向观测和避碰奖励，结合真实场景裁剪与程序化障碍训练全身遍历策略。实机使用激光雷达惯性SLAM与OctoMap更新环境地图，使G1绕行、侧身、下蹲和跨越障碍。 |
| [DAVIS](https://thusi-lab.github.io/DAVIS/) | 视觉与地形感知运控 | 以头部深度图和本体历史端到端输出全身PD目标，使用可见性几何监督、真值渐进替换与AMP先验训练射门和盘带。 · [解读](论文逐篇解读/P218.md) |
| [Deep Whole-Body Parkour](https://project-instinct.github.io/deep-whole-body-parkour/) | 感知全身动作跟踪 | 将地形感知接入参考动作跟踪，以动作地形配对、深度修正和影子跟踪训练G1全身跑酷策略。 · [解读](论文逐篇解读/P020.md) |
| [DODGER](https://github.com/psh0823/dodger) | 视觉与地形感知运控 | 训练阶段将动态抛物控制屏障函数（DPCBF）安全约束转为策略引导回报，策略依自身动作采样学习并输出导航命令供低层控制器跟踪；MuJoCo全身仿真和Unitree G1激光雷达实机验证动态避障。 · [解读](论文逐篇解读/P367.md) |
| [Generate, Track, Improve](https://zolkin1.github.io/generate-track-improve/) | 视觉与地形感知运控 | 以深度条件流匹配生成全身参考、CLF-RL跟踪器执行，并用结构化搜索与AWR微调生成器，改善未见地形通过和技能选择。 · [解读](论文逐篇解读/P215.md) |
| [GeoBFM](https://github.com/sheepice/GeoBFM) | 视觉适配 | 用本体反馈和速度命令从两帧单目 RGB 图像提取落脚区域的几何特征，通过低秩适配器调节冻结的 SONIC。训练时另用局部地形高度监督视觉分支。 [项目页](https://sheepice.github.io/GeoBFM/) · [许可说明](https://github.com/sheepice/GeoBFM/blob/main/LICENSE.md)：原始代码尚未授予开源许可。 |
| [Hiking in the Wild](https://project-instinct.github.io/hiking-in-the-wild/) | 感知人形徒步 | 从原始深度生成G1动作，并以地形边缘、足部安全约束和平坦落脚区采样处理野外徒步。 · [解读](论文逐篇解读/P132.md) |
| [Humanoid Parkour Learning](https://humanoid4parkour.github.io/) | 人形感知跑酷 | 以深度图和全身关节动作策略控制人形机器人跨越连续障碍，提供跑酷任务与对照实现。 · [解读](论文逐篇解读/P016.md) |
| [JEPLO](https://github.com/ASIG-X/JEPLO) | 感知运动控制 | 将雷达点云投成深度图，用本体历史补足两次感知更新之间的状态变化。提供 Go2 策略训练、MuJoCo 验证与机载部署代码。 · [解读](论文逐篇解读/P727.md) |
| [MoRE](https://github.com/TeleHuman/MoRE) | 感知拟人Locomotion | 先以深度相机观测训练复杂地形基础运动策略，再添加潜在残差专家混合模块，用步态命令和多判别器学习走、跑、蹲行与高抬腿等拟人步态。残差作用于基础策略的隐藏层，支持复杂地形上的步态切换。 · [解读](论文逐篇解读/P126.md) |
| [NEXUS](https://nexus-humanoid.github.io/) | 视觉与地形感知运控 | 生成地形适应参考训练特权教师，再把控制能力蒸馏到读取深度、本体历史与原始人体参考的学生；输出关节位置目标，在G1上执行楼梯、斜坡及全身遥操作。 · [解读](论文逐篇解读/P362.md) |
| [P-BFM](https://github.com/Roboparty/P-BFM) | 机器人开发与研究 | 把动作参考、目标状态与奖励映射到共享意图空间，再结合深度感知及朝向、速度指令，让同一策略执行地形适应的全身动作。<br>[G1 部署分支](https://github.com/Roboparty/P-BFM/tree/deploy) · [ONNX 模型](https://huggingface.co/xuewang/P-BFM) · [解读](论文逐篇解读/P497.md) |
| [PASSAGE](https://galaxygeneralrobotics.github.io/PASSAGE/) | 复杂场景人形穿越规划系统 | 以场景对齐动捕训练高度图条件流匹配规划器，由50Hz感知全身跟踪器执行并在冻结跟踪器上进行规划强化学习；面向杂乱场景的无接触人形穿越。 · [解读](论文逐篇解读/P465.md) |
| [Perceptive Humanoid Parkour](https://php-parkour.github.io/) | 长时感知跑酷 | 拼接长程跑酷参考并训练多个跟踪专家，再蒸馏为接收深度和速度指令的G1策略。 · [解读](论文逐篇解读/P133.md) |
| [Robot Parkour Learning](https://robot-parkour.github.io/) | 四足感知跑酷 | 以直接配点启发的软动力学约束构建强化学习课程，逐步收紧为硬约束，先训练跑酷专家再蒸馏为深度视觉策略。仓库提供A1/Go2仿真训练配置，以及Go1/Go2板载部署示例，可作感知运动控制参考。 · [解读](论文逐篇解读/P130.md) |
| [SOLO](https://sunpihai-up.github.io/solo/) | 视觉与地形感知运控 | 以查询式地形重建保留落脚相关细节，并用带未来状态分歧信用分配的蒸馏奖励训练仅依赖深度与本体感知的长时运动策略。 · [SOLO 地形感知解读](论文逐篇解读/P238.md) |
| [Vision-Driven Reactive Soccer Skills code and data](https://doi.org/10.5281/zenodo.21620490) | 论文复现代码与实验数据 | 以视觉驱动机器人足球技能，处理遮挡与球状态估计并生成关节轨迹。 · [解读](论文逐篇解读/P182.md) |
| [VR-M3 视觉感知爬楼梯](https://vinrobotics.net/blog/perceptive-stair-locomotion) | 视觉运控实机案例 | 利用机载单摄像头感知前方地形、评估落脚点并调整步态；官方演示约60 kg人形携带5 kg载荷攀爬陌生楼梯，报告速度0.6 m/s和零样本仿真迁移。 |
| [WM-LOCO](https://m0puppet.github.io/wm-loco/) | 视觉与地形感知运控 | 将RSSM循环世界模型与PPO联合训练，以历史状态、动作和深度预测形成供人形运动策略使用的记忆特征。 · [解读](论文逐篇解读/P217.md) |
| [X-Loco](https://x-loco-humanoid.github.io/) | 通用人形Locomotion | 分别训练直立运动、跌倒恢复和全身协调三类特权专家，再以案例自适应教师选择、协同蒸馏和跌倒扰动训练单个视觉策略。G1依据深度、本体状态与速度命令完成地形穿越、恢复和协调动作。 · [解读](论文逐篇解读/P128.md) |

[返回本页导航](#本页导航)

## 技能表示与行为基座

学习可复用的运动表示，通过潜变量、目标或提示调用与组合行为。

**27** 篇论文／报告 · **9** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [AdaBFM：用无奖励交互让行为基座适应动力学变化](论文逐篇解读/P736.md) | 固定目标任务向量，根据新环境的状态转移调整各预测器的权重。收集无奖励交互后，还可以继续训练预测器与策略，适应动力学变化。 | [原文](https://arxiv.org/abs/2612.13513) · [项目页](https://aku02.github.io/projects/adabfm/) |
| [BeJEPA：用行为世界模型同时追踪姿态和世界位姿](论文逐篇解读/P521.md) | 一起学习动作引起的一步身体变化和目标策略的长期后继表征，兼顾姿态、位置和朝向；可在执行前额外优化动作残差。 | [原文](https://arxiv.org/abs/2610.23127) · [代码](https://github.com/ylyem9x/BeJEPA-project) · [项目页](https://ylyem9x.github.io/BeJEPA-project/) |
| [CrossBFM：复用行为潜空间，为不同人形机器人训练执行器](论文逐篇解读/P542.md) | 把不同人形本体的行为模型蒸馏到共享潜在空间，让相同的行为指令可接入不同身体的控制器。 | [原文](https://arxiv.org/abs/2609.38087) · [代码](https://github.com/dotandung/crossbfm_code) · [项目页](https://dotandung.github.io/crossbfm/) |
| [GPC：以离散运动Token预训练可适配的生成式控制器](论文逐篇解读/P159.md) | 将参考动作压成离散Token并训练自回归运动先验，支持角色控制、目标到达和轨迹跟随。 | [原文](https://arxiv.org/abs/2606.29148) · [代码](https://github.com/NVlabs/ProtoMotions) · [项目页](https://yi-shi94.github.io/gpc-page/) |
| [LatentBFM：用共享参考度量把姿态、动作和奖励换算成全身控制指令](论文逐篇解读/P751.md) | 用时序差分预测未来隐特征，训练和调用共用一套任务度量。冻结全身策略后，同一接口能接收姿态目标、参考动作和状态奖励。 | [原文](https://arxiv.org/abs/2612.39159) |
| [LATENT：从不完整人体动作片段学习人形网球技能](论文逐篇解读/P376.md) | 五小时不完整网球动捕片段学习可纠正潜动作，由PPO高层策略组合步法、击球和腕部修正；G1在随机来球仿真及动捕支持的真机对打中完成回球，并分别评估正反手与前后场表现。 | [原文](https://arxiv.org/abs/2603.12686) · [代码](https://github.com/GalaxyGeneralRobotics/LATENT) · [项目页](https://zzk273.github.io/LATENT/) |
| [Locomotion-Grounded Humanoid Soccer：任务门控的多向人形踢球技能库](论文逐篇解读/P368.md) | 先训练全向Locomotion基座，再用任务模式门控七个视频重定向踢球技能并蒸馏为单策略；Unitree G1实机验证部分方向，仿真显示多方向覆盖与合并负迁移。 | [原文](https://arxiv.org/abs/2609.38852) |
| [MetaBFM：从动作反馈辨认动力学，从奖励变化推断新任务](论文逐篇解读/P738.md) | 根据状态和动作历史识别环境变化，用试走得到的奖励更新任务向量。分别控制何时探索、何时按已推断的目标行动。 | [原文](https://arxiv.org/abs/2611.10553) · [代码](https://github.com/UT-Austin-RPL/metabfm) |
| [P-BFM：基于无监督强化学习的感知行为基座模型](论文逐篇解读/P497.md) | 将跟踪、目标到达和奖励条件编码为地形无关意图，并由深度感知策略通过无监督交互适配地形执行。 | [原文](https://arxiv.org/abs/2610.15833) · [代码](https://github.com/Roboparty/P-BFM) · [项目页](https://roboparty.github.io/P-BFM/) |
| [Physical Self-Play：足球自我对弈策略](论文逐篇解读/P391.md) | Skild AI在Isaac Sim中以得分为目标训练近期策略版本相互竞赛，让足球策略通过自我对弈形成盘带、护球和抢球行为，再迁移至人形机器人展示。 | [原文](https://skild.ai/blogs/physical-self-play) |
| [Text2BFM：把长文本拆成可连续执行的行为指令](论文逐篇解读/P740.md) | 将动作示范压缩为与文本对齐的行为计划。分句生成指令，在相邻阶段的重叠区混合，再由同一个冻结策略连续执行。 | [原文](https://arxiv.org/abs/2605.29906v2) · [代码](https://github.com/Niko-shvets/Text2BFM) |
| [P³：把边缘策略概率接回VAE与PPO之间](论文逐篇解读/P160.md) | 用矩匹配和潜变量采样估计VAE边缘策略概率，稳定PPO潜变量策略的具身行走训练。 | [原文](https://arxiv.org/abs/2607.25541) · [代码](https://github.com/ylyem9x/P3_Open) |
| [S-BFM：从稀疏时空目标生成全身过渡](论文逐篇解读/P602.md) | 从目标姿态、世界位置、朝向和到达时间生成自然的全身过渡。 | [原文](https://arxiv.org/abs/2611.27552v1) |
| [SkillX：人形足球统一多技能策略](论文逐篇解读/P219.md) | 以单一命令条件Actor配合技能专属对抗先验、价值头和球物体时序编码器，学习带球、停球、射门及其转换。 | [原文](https://arxiv.org/abs/2609.06718) · [项目页](https://yzc0731.github.io/SkillX/) |
| [SoLO：用单个前视目标驱动潜空间中的路径跟随](论文逐篇解读/P667.md) | 用单个前视位置调用冻结的 PULSE 先验。1,300 条球员轨迹的仿真走廊内完成率首次为 53.7%，允许降速、总计最多尝试 6 次后为 96.1%。 | [原文](https://arxiv.org/abs/2612.14127) · [项目页](https://yhc-1.github.io/SoLO/) |
| [SphLA：沿球面生成全身控制器的行为指令](论文逐篇解读/P739.md) | 把示范编码成定长行为向量，在球面上生成连续控制指令。文本和视觉语言生成器共用冻结的全身策略，执行时保留身体反馈。 | [原文](https://openreview.net/forum?id=tlx2Fgld7U) · [项目页](https://anonymous.4open.science/r/Anonymous-12F0/index.html) |
| [BLS：在测试时用奖励排序校正行为基座的任务向量](论文逐篇解读/P735.md) | 用已有样本的奖励排序校正最小二乘求出的任务向量，拉开高低分状态的预测差距，并限制重建奖励偏离初值的幅度。策略权重保持不变。 | [原文](https://arxiv.org/abs/2610.05350) · [代码](https://github.com/EmbodiedAI-NTU/BLS) · [项目页](https://embodiedai-ntu.github.io/BLS/) |
| [BFM Survey：面向下一代人形全身控制的行为基座模型综述](论文逐篇解读/P070.md) | 按预训练监督、统一接口、适配方式和下游任务梳理人形行为基础模型与全身控制路线。 | [原文](https://arxiv.org/abs/2506.20487) |
| [BFM：人形机器人行为基座模型](论文逐篇解读/P036.md) | 以物理代理生成行为数据，再用掩码CVAE与在线蒸馏学习多种目标接口下的人形全身动作。 | [原文](https://arxiv.org/abs/2509.13780) · [项目页](https://bfm4humanoid.github.io/) |
| [BFM-Zero：基于无监督强化学习的可提示人形行为基座模型](论文逐篇解读/P080.md) | 以无监督强化学习构建共享行为潜空间，并用提示和条件运动先验连接跟踪、目标与奖励任务。 | [原文](https://arxiv.org/abs/2511.04131) · [代码](https://github.com/LeCAR-Lab/BFM-Zero) · [项目页](https://lecar-lab.github.io/BFM-Zero/) |
| [ReLA 与 LoLA：用在线交互改进行为基模的零样本策略](论文逐篇解读/P731.md) | 已知任务奖励时，从零样本向量出发，利用新回报学习价值残差，或从同一状态比较多个短轨迹，调整固定策略接收的行为指令。 | [原文](https://arxiv.org/abs/2504.07896) |
| [LocoFormer：长上下文通用运动控制](论文逐篇解读/P392.md) | LocoFormer用共享关节空间和Transformer-XL长历史上下文，在PPO仿真训练中适应程序化变化的机器人形态，并以在线本体反馈实现零样本或短时适应运动。 | [原文](https://generalist-locomotion.github.io/) |
| [OpTI-BFM：从逐步奖励推断任务并选择行为](论文逐篇解读/P732.md) | 任务只在执行后给出奖励时，逐步缩小可能的奖励权重范围。估计各候选行为的长期回报上界，每步选择一条指令交给冻结的策略。 | [原文](https://arxiv.org/abs/2510.20264) · [代码](https://github.com/ThomasRupf/opti-bfm) |
| [Meta Motivo：用同一套全身策略响应奖励、目标姿态和参考动作](论文逐篇解读/P729.md) | 在仿真交互中学习动作对后续状态的影响，用动捕示范约束行为。把状态奖励、目标姿态或参考动作转成同一策略可以执行的向量。 | [原文](https://arxiv.org/abs/2504.11054) · [代码](https://github.com/facebookresearch/metamotivo) · [项目页](https://metamotivo.metademolab.com/) |
| [CALM：面向可控虚拟角色的条件对抗潜变量模型](论文逐篇解读/P025.md) | 从动作片段学习条件潜变量模型，让虚拟角色按示范运动分布选择并组合动作。 | [原文](https://arxiv.org/abs/2305.02195) · [项目页](https://research.nvidia.com/labs/par/calm/) |
| [PULSE：面向物理控制的通用人形运动表征](论文逐篇解读/P027.md) | 将多个SMPL仿真人跟踪教师蒸馏为状态条件潜策略，供下游复用动作技能。 | [原文](https://arxiv.org/abs/2310.04582) · [代码](https://github.com/ZhengyiLuo/PULSE) · [项目页](https://zhengyiluo.github.io/PULSE-Site/) |
| [ASE：面向物理仿真角色的大规模可复用对抗技能嵌入](论文逐篇解读/P024.md) | 以对抗判别器和潜变量学习可区分的物理角色技能嵌入，供动作跟踪与下游技能组合使用。 | [原文](https://arxiv.org/abs/2205.01906) · [项目页](https://xbpeng.github.io/projects/ASE/) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [BFM-Zero](https://github.com/LeCAR-Lab/BFM-Zero) | 可提示行为基座 | 从仿真交互中学习状态与行为的长期关系，用动作示范约束姿态。参考运动、目标状态和奖励都能转换为行为指令，还可通过少量试跑修正指令。<br>[独立复测](https://github.com/MotionChallenge-Project/MotionChallenge-bfm-zero) · [解读](论文逐篇解读/P080.md) |
| [Extreme BFM](https://zhuochw.github.io/Extreme-BFM/) | 行为基座 | 浙江大学与镜识科技用仿真中记录的状态转移学习行为表征与动力学模型。在冻结的模型中展开 32 步，同时用逐帧跟踪和固定目标的回报训练一个全身策略，执行时从本体历史与任务向量输出关节目标。 [项目材料](https://github.com/zhuochw/Extreme-BFM) |
| [FLD](https://github.com/mit-biomimetics/fld) | 傅里叶潜在动力学运动表示实现 | 用傅里叶潜变量表示周期动作的频率、幅值和相位，再通过潜变量采样构造策略任务并生成运动。 |
| [LATENT](https://github.com/GalaxyGeneralRobotics/LATENT) | 技能表示与行为基座 | 五小时不完整网球动捕片段学习可纠正潜动作，由PPO高层策略组合步法、击球和腕部修正；G1在随机来球仿真及动捕支持的真机对打中完成回球，并分别评估正反手与前后场表现。 · [解读](论文逐篇解读/P376.md) |
| [Locomotion-Grounded Humanoid Soccer](https://arxiv.org/abs/2609.38852) | 技能表示与行为基座 | 先训练全向Locomotion基座，再用任务模式门控七个视频重定向踢球技能并蒸馏为单策略；Unitree G1实机验证部分方向，仿真显示多方向覆盖与合并负迁移。 · [解读](论文逐篇解读/P368.md) |
| [Meta Motivo](https://github.com/facebookresearch/metamotivo) | 可提示行为基座 | 在 HumEnv 中用动捕姿态和仿真交互训练 FB-CPR 策略。共享策略可按姿态、参考序列或状态奖励执行动作，配有训练代码、预训练权重和推理示例。 · [解读](论文逐篇解读/P729.md) |
| [PULSE](https://github.com/ZhengyiLuo/PULSE) | 生成式潜空间动作表示与层级控制 | 通过变分信息瓶颈，将运动模仿控制器编码为32维动作潜空间，并学习本体感知条件先验；高层强化学习策略输出潜变量，由低层控制器执行任务。 · [解读](论文逐篇解读/P027.md) |
| [SkillX](https://yzc0731.github.io/SkillX/) | 技能表示与行为基座 | 以单一命令条件Actor配合技能专属对抗先验、价值头和球物体时序编码器，学习带球、停球、射门及其转换。 · [解读](论文逐篇解读/P219.md) |
| [UFO](https://github.com/Roboparty/UFO) | 无监督人形行为框架 | 在 mjlab 中训练可按跟踪、目标或奖励调用的全身策略。G1、RP1.3 提供 FB-CPR-Aux 与 TeCH 配置，RPO 的基线采用 FB-CPR-Aux。<br>[动作数据](https://huggingface.co/datasets/xuewang/UFO-MotionData) · [G1 策略](https://huggingface.co/xuewang/ufo-g1-policy) · [RPO 策略](https://huggingface.co/xuewang/ufo-rpo-policy) |

[返回本页导航](#本页导航)

## 抗扰与保护性控制

围绕抗扰稳定、失衡处理和保护性跌倒设计控制方法。

**8** 篇论文／报告 · **4** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [DDC：支撑脚相对动态质心驱动的人形单腿平衡](论文逐篇解读/P335.md) | DDC 将质心位置与速度变换为支撑脚相对动态 CoM 观测，配合人体姿势控制奖励和 FastSAC 直接训练单腿平衡策略，并通过跨仿真评测选择部署检查点。 | [原文](https://arxiv.org/abs/2608.00500) · [项目页](https://estoil.github.io/DDC/) |
| [ADP：以对抗动力学分布训练人形抗扰运动](论文逐篇解读/P148.md) | 以轨迹优化生成的动力学窗口训练对抗判别器并形成动力学先验，提升人形速度跟踪与推扰恢复能力。 | [原文](https://arxiv.org/abs/2607.03454) · [项目页](https://seokju-lee.github.io/adp/) |
| [Safe-Stop：根据实时停止概率与风险切换人形机器人制动策略](论文逐篇解读/P646.md) | 依据机器人本体状态估计停止成功概率与到达规避风险，判断人形机器人能否站稳停止并切换阻尼后备。 | [原文](https://arxiv.org/abs/2609.02358) · [项目页](https://junfeng-long.github.io/safestop/) |
| [Light REACT：让受扰与受损的人形机器人继续行动](论文逐篇解读/P425.md) | 执行器损失、关节锁定和膝部活动限制会改变动力学；需要依靠身体交互历史在恢复、直立移动和爬行间切换。 | [原文](https://www.lightorigins.com/blog/light-react) |
| [LocoWM：世界模型引导的高精度运动残差适应](论文逐篇解读/P365.md) | 动作条件世界模型根据本体历史与基策略动作预测任务状态序列，残差适配器提前修正；Go2-W完成地形调平、加速补偿与抗推实机演示，G1搬盘验证仅在仿真。 | [原文](https://arxiv.org/abs/2609.39179) · [代码](https://github.com/zhaozijie2022/LocoWM) · [项目页](https://zhaozijie2022.github.io/locowm/) |
| [PAC-MAN：感知约束下的人形全身安全躲避](论文逐篇解读/P336.md) | PAC-MAN 以分割掩码深度和本体状态驱动全身躲球策略，在训练期用逐连杆 CBF 安全奖励塑形，并以 AMP 人体躲避动作先验协调关节响应。 | [原文](https://arxiv.org/abs/2607.28623) · [代码](https://github.com/lzyang2000/perceptive_cbf_rl) · [项目页](https://lzyang2000.github.io/perceptive_cbf_rl/) |
| [ReLoco：统一人形行走、起身与运动恢复](论文逐篇解读/P586.md) | 为直立和非直立样本分配不同的专家示范与奖励，使单一策略习得行走和跌倒后恢复指令。 | [原文](https://arxiv.org/abs/2611.23916v1) · [项目页](https://lequn-f.github.io/ReLoco/) |
| [SafeFall：人形机器人的保护性跌倒控制学习](论文逐篇解读/P108.md) | 仿真训练中屏蔽模糊片段，用二分类预测器触发保护策略；分别测量仿真峰值载荷和 G1 触地冲量。 | [原文](https://arxiv.org/abs/2511.18509) · [项目页](https://safefall.github.io/) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [DDC](https://estoil.github.io/DDC/) | 抗扰与保护性控制 | DDC 将质心位置与速度变换为支撑脚相对动态 CoM 观测，配合人体姿势控制奖励和 FastSAC 直接训练单腿平衡策略，并通过跨仿真评测选择部署检查点。 · [解读](论文逐篇解读/P335.md) |
| [LocoWM](https://github.com/zhaozijie2022/LocoWM) | 抗扰与保护性控制 | 动作条件世界模型根据本体历史与基策略动作预测任务状态序列，残差适配器提前修正；Go2-W完成地形调平、加速补偿与抗推实机演示，G1搬盘验证仅在仿真。 · [解读](论文逐篇解读/P365.md) |
| [PAC-MAN](https://github.com/lzyang2000/perceptive_cbf_rl) | 抗扰与保护性控制 | PAC-MAN 以分割掩码深度和本体状态驱动全身躲球策略，在训练期用逐连杆 CBF 安全奖励塑形，并以 AMP 人体躲避动作先验协调关节响应。 · [解读](论文逐篇解读/P336.md) |
| [SafeFall](https://safefall.github.io/) | 保护性跌倒项目 | 用GRU判断跌倒是否不可避免，仅在触发后切换损伤缓解策略。 · [解读](论文逐篇解读/P108.md) |

[返回本页导航](#本页导航)

## 训练框架与本体适配

各厂商与社区的训练实现，涵盖人形、四足、双轮足及多本体任务配置。

**2** 篇论文／报告 · **42** 个项目

#### 论文与技术报告

| 论文／报告 | 主要方法与用途 | 原文／代码 |
| --- | --- | --- |
| [Booster Gym：端到端人形强化学习与仿真迁移框架](论文逐篇解读/P413.md) | 以 Isaac Gym + PPO 训练人形速度跟踪策略，通过机器人、执行器、地形、观测和时延随机化，导出至 T1 的 50 Hz 机载策略与电机 PD 链；在 MuJoCo、Webots 和 T1 实机验证全向行走、扰动恢复及多地面迁移。 | [原文](https://arxiv.org/abs/2506.15132) · [代码](https://github.com/BoosterRobotics/booster_gym) · [项目页](https://www.booster.tech/open-source/) |
| [Humanoid-Gym：面向人形机器人的零样本Sim2Real强化学习框架](论文逐篇解读/P015.md) | 整合PPO、域随机化、Isaac Gym训练、MuJoCo验证和XBot部署，面向人形行走Sim2Real。 | [原文](https://arxiv.org/abs/2404.05695) · [代码](https://github.com/roboterax/humanoid-gym) · [项目页](https://sites.google.com/view/humanoid-gym/) |

#### 相关项目

| 项目 | 主要用途 | 功能与特点 |
| --- | --- | --- |
| [agibot_x1_train](https://github.com/AgibotTech/agibot_x1_train) | 强化学习训练框架 | 面向AgiBot X1的Isaac Gym强化学习训练代码，以前后/侧向速度、转向命令和本体历史观测训练站立与行走策略，输出12维下肢关节位置偏移，按q_target=q_default+0.5*a形成目标后由PD计算限幅力矩。策略可导出JIT/ONNX，在MuJoCo做sim2sim，真机行走还需接入X1配套推理软件。 |
| [AgileX Robot Lab](https://github.com/agilexrobotics/robot_lab) | 强化学习训练框架 | 在Isaac Lab中为Piper六轴机械臂提供到达、抬升和开柜任务，策略可输出6维关节位置偏移，或输出末端绝对/相对位姿经微分IK转换为关节目标；OSC分支用末端位姿与可变刚度计算关节力矩，抓取任务另有二值夹爪动作。仓库还保留Piper-Go2以及G1、H1、GR1等多本体locomotion配置，Gazebo与真机部署说明指向外部rl_sar工具链。 |
| [atom-locomotion-training](https://github.com/embodied-dobot/atom-locomotion-training) | 强化学习训练框架 | 提供ATOM人形机器人的Locomotion强化学习训练环境、任务配置与策略训练入口。 |
| [Booster Gym](https://github.com/BoosterRobotics/booster_gym) | 人形RL训练与部署 | Booster T1与K1的训练部署项目，连接Isaac Gym或Isaac Lab、MuJoCo、Webots及机器人接口。 · [解读](论文逐篇解读/P413.md) |
| [booster_train](https://github.com/BoosterRobotics/booster_train) | 强化学习训练框架 | 基于Isaac Lab为Booster T2、T1、K1训练强化学习任务，仓库集成适配这些机器人动作跟踪的BeyondMimic框架，并提供训练、策略播放和TorchScript/ONNX导出，供booster_deploy在MuJoCo或真机运行。 |
| [Cyclotron](https://github.com/asimovinc/cyclotron) | Asimov人形行走训练基线 | 原名 isaac_asimov。用 Isaac Lab 训练 Asimov 1 的 PPO 或 AMP 速度跟踪策略，支持单卡与分布式训练、导出 ONNX、回放及基准测试。 |
| [DeepRobotics RL Training](https://github.com/DeepRoboticsLab/RL_Training) | 云深处多本体强化学习训练框架 | 在Isaac Lab为Lite3、M20和DR02配置速度跟踪或AMP任务，统一RSL-RL训练、回放与多GPU入口。 |
| [engineai_amp](https://github.com/engineai-robotics/engineai_amp) | 强化学习训练框架 | 当前EngineAI-Lab面向PM01提供Isaac Lab平地速度跟踪和AMP动作模仿训练，策略按固定关节顺序输出23维位置动作，经分关节缩放、默认姿态偏置和带延迟PD执行器作用于双腿、腰及双臂。AMP判别器用动作数据提供训练期风格奖励，部署策略沿ONNX转MNN路径接入EngineAI硬件SDK。 |
| [fourier_lab](https://github.com/FFTAI/fourier_lab) | 强化学习训练框架 | 基于Isaac Lab为Fourier GR2T2V2与GR3v2_1_1/PPV系列人形资产提供速度跟踪和全身控制训练任务，含lower/full WBC配置、地形/奖励/随机化环境以及rsl_rl训练和play入口。 |
| [Humanoid-Gym](https://github.com/roboterax/humanoid-gym) | 人形RL | 基于Isaac Gym训练人形速度跟踪策略，并提供MuJoCo仿真迁移与XBot实机接口，覆盖观测、奖励和随机化配置。 · [解读](论文逐篇解读/P015.md) |
| [humanoid-lab](https://github.com/roboterax/humanoid-lab) | 强化学习训练框架 | 基于Isaac Lab为RobotEra L7的29关节、固定颈部模型训练速度跟踪或单条动作跟踪策略，分别以速度命令或参考运动结合本体状态为输入，输出关节位置偏移，由带延迟的PD执行器跟踪。动作数据经GMR重定向与正向运动学整理为NPZ，策略导出ONNX后通过ROS 2控制节点进入MuJoCo或实机接口。 |
| [humanoid-rl-isaaclab](https://github.com/limxdynamics/humanoid-rl-isaaclab) | Oli速度控制PPO训练 | 基于Isaac Lab为LimX Oli提供RSL-RL PPO速度控制训练环境与train/play脚本；已读任务为LimX-Oli-31dof-Velocity，配置机器人资产、速度命令、地形、观测与奖励。 |
| [InternRobotics运动控制开源生态](https://github.com/InternRobotics) | 研究生态/项目合集 | 汇集InternRobotics组织下的运动控制项目：HIMLoco提供Hybrid Internal Model及H-Infinity学习式行走控制，OpenHomie提供同构外骨骼cockpit驱动的人形遥操作与强化学习系统。各项目分别组织训练、控制和部署流程。 |
| [Isaac-RL-Two-wheel-Legged-Bot](https://github.com/jaykorea/Isaac-RL-Two-wheel-Legged-Bot) | 双轮足强化学习训练 | 为Flamingo双轮足提供Isaac Lab速度跟踪、PPO与CoRL训练及约束终止管理，可导出ONNX并进行MuJoCo仿真迁移。 |
| [legged_gym](https://github.com/leggedrobotics/legged_gym) | 腿式RL | 经典腿式强化学习基线，以并行地形、速度指令和关节位置动作训练步态，并结合噪声与动力学随机化覆盖Sim2Real差异。 · [解读](论文逐篇解读/P010.md) |
| [LejuLab-Train](https://github.com/LejuRobotics/LejuLab-Train) | 强化学习训练框架 | 以Isaac Lab构建仿真机器人任务，将观测、奖励和随机化配置接入强化学习训练与策略回放。 |
| [livelybot_pi_rl_baseline](https://github.com/HighTorque-Robotics/livelybot_pi_rl_baseline) | 强化学习训练框架 | 原livelybot_pi_rl_baseline链接现跳转至Mini_Pi_RL_Baseline，当前配置使用高擎Pi的pi_12dof_release_v1模型，在Isaac Gym中以速度/航向命令、本体状态与历史观测训练PPO行走策略。12维动作按0.25缩放并加默认关节角，由PD转换为限幅力矩，仓库提供JIT导出与MuJoCo sim2sim入口。 |
| [magiclab_rl_lab](https://github.com/MagiclabRobotics/magiclab_rl_lab) | 强化学习训练框架 | 为魔法原子机器人提供基于Isaac Lab的强化学习训练环境与任务配置。 |
| [Mini Pi Plus AMP](https://github.com/HighTorque-Robotics/Mini-Pi-Plus_AMP) | AMP运动训练框架 | 面向高擎Mini Pi Plus的AMP训练与仿真，连接Isaac Lab训练、MuJoCo验证和策略回放，用于运动策略研究。 |
| [mirrorme_rl_train](https://github.com/mirrormerobotics/mirrorme_rl_train) | 强化学习训练框架 | 为Mirror Me BPX四足机器人提供Isaac Lab Manager-Based训练任务，以RSL-RL PPO训练平地全向速度跟踪策略，并提供评估及TorchScript/ONNX导出；示例随机化地面摩擦、质量、质心和外力。 |
| [Noetix Bumi Lab](https://github.com/Noetix-Robotics/noetix_bumi_lab) | 人形机器人运动强化学习框架 | 在Isaac Lab中组织Bumi机器人的运动强化学习任务、仿真资产和训练配置，作为Bumi控制策略研发的训练入口。 |
| [noetix_e1_lab](https://github.com/Noetix-Robotics/noetix_e1_lab) | 强化学习训练框架 | 为E1人形提供Isaac Lab强化学习环境、任务配置和策略训练入口，覆盖仿真运动实验。 |
| [noetix_n2_gym](https://github.com/Noetix-Robotics/noetix_n2_gym) | 强化学习训练框架 | 为N2人形提供Isaac Gym训练环境、动作加载、AMP训练和Sim2Sim工具。 |
| [OpenLoong-Gymloong](https://github.com/loongOpen/OpenLoong-Gymloong) | 强化学习训练框架 | 提供青龙人形Isaac Gym训练环境和任务配置，用于Locomotion策略训练与Sim2Sim验证。 |
| [Project Instinct](https://project-instinct.github.io/) | 全身控制研究生态 | 由环境任务、PPO/AMP训练、G1板载推理和动作编辑工具组成的全身控制研究生态。 |
| [roboparty_train](https://github.com/Roboparty/roboparty_train) | 人形运动训练工作区 | 以子模块串联GMR动作准备、AMP与BeyondMimic训练、跑酷任务、ONNX导出及MuJoCo仿真验证。 |
| [RP1 SMP](https://github.com/Roboparty/robolab/blob/master/scripts/smp/pretrain.py) | 步态先验与部署 | 把重定向动作切成 20 帧窗口，预训练扩散先验，为 RP1 的全向行走提供初始动作与风格奖励。推理只调用训练好的行走策略。 [推理配置](https://github.com/Roboparty/roboparty_inference/blob/master/robots/rp1_24dof/configs/smp.yaml) · [ONNX 策略](https://github.com/Roboparty/roboparty_inference/blob/master/robots/rp1_24dof/models/policy_smp.onnx) · [SMP解读](论文逐篇解读/P137.md) |
| [TienKung-Lab](https://github.com/Open-X-Humanoid/TienKung-Lab) | 天工运动训练与部署框架 | 连接SMPL-X重定向、动作专家数据、Isaac Lab AMP训练、MuJoCo验证及天工ROS 2实机部署。 |
| [TITA RL](https://github.com/DDTRobot/tita_rl) | TITA强化学习训练与部署链 | 在Isaac Gym中训练TITA双轮足运动策略，提供训练、策略回放及ONNX到TensorRT转换。README另行链接TITATIT四足、四轮足训练仓库，以及使用Webots与ROS 2的sim2sim2real工作区。 |
| [topstar_rl_lab](https://github.com/MatrixZTlab/topstar_rl_lab) | H2自然步态AMP训练 | 以Isaac Lab和AMP训练H2自然步态，提供动作重定向、训练回放与诊断脚本。 |
| [TRON1 RL Isaac Gym](https://github.com/limxdynamics/tron1-rl-isaacgym) | 逐际动力TRON1强化学习训练框架 | 在legged_gym结构中配置TRON1点足、轮足和双足环境，训练PPO策略并导出模型。 |
| [tron2_rl_lab](https://github.com/limxdynamics/tron2_rl_lab) | 强化学习训练框架 | 基于Isaac Lab与RSL-RL PPO训练TRON2A平地速度跟踪策略：SF足底版输出10维关节位置偏移，WF轮足版输出8个腿部位置偏移与2个轮速目标，分别交给位置PD和轮速反馈执行。DASF双臂全身版在26个物理关节中学习20维位置动作，其中下肢、上肢各10维，其余4个腕部关节和2个头部关节保持PD目标。 |
| [Unitree RL Gym](https://github.com/unitreerobotics/unitree_rl_gym) | 人形/腿式RL | Unitree官方Isaac Gym时代的人形与腿式训练链，包含本体配置、PPO、MuJoCo验证和实机入口。 |
| [Unitree RL Lab](https://github.com/unitreerobotics/unitree_rl_lab) | 人形/腿式RL | 面向宇树Go2、H1和G1，连接Isaac Lab任务、策略导出、MuJoCo验证及实机SDK，贯通训练与部署流程。 |
| [Unitree RL Mjlab](https://github.com/unitreerobotics/unitree_rl_mjlab) | 人形/腿式RL | 基于MJLab和MuJoCo的轻量训练路线，覆盖速度行走、动作模仿、策略回放与真机接口。 |
| [VinRobotics mjlab](https://github.com/VinRobotics/vinrobotics_mjlab) | 厂商训练与部署 | 基于mjlab、MuJoCo Warp与RSL-RL训练M3.1速度跟踪策略，提供全身及12自由度下肢的平地/粗糙地形任务、多GPU训练、策略回放与ONNX导出。 |
| [VinRobotics mjlab deploy](https://github.com/VinRobotics/vinrobotics_mjlab_deploy) | 厂商训练与部署 | 在MuJoCo中加载M3.1模型与ONNX运动策略，通过Vinverse Connector接入运行流程，提供站立、行走和前后、侧向、转向命令的Sim2Sim验证。 |
| [Wheel-Legged-Gym](https://github.com/clearlab-sustech/Wheel-Legged-Gym) | 双轮足强化学习训练 | 基于legged_gym和rsl_rl训练双轮足，并以VMC适配开链或闭链机构，支持平地与粗糙地形任务。 |
| [Wheel-Legged-Lab](https://github.com/zyicome/Wheel-Legged-Lab) | 双轮足强化学习训练 | 以策略生成虚拟腿角度、腿长和轮速参考，再由VMC转为关节力矩，训练双轮足跳跃、落地与越障。 |
| [wheel_legged_genesis](https://github.com/Albusgive/wheel_legged_genesis) | 双轮足强化学习训练 | 在Genesis训练双轮足速度、转向、腿长和姿态策略，加入地形课程与随机化并提供MuJoCo回放。 |
| [wheelDog_RL](https://github.com/seer-robotics/wheelDog_RL) | 强化学习训练框架 | 仙工智能第一阶段轮足机器人强化学习项目，为轮足平台提供训练环境与策略实验入口。 |
| [Wiki-GRx-Gym](https://github.com/FFTAI/Wiki-GRx-Gym/tree/FourierN1) | 强化学习训练框架 | 基于Isaac Gym、legged_gym和rsl_rl，以PPO训练Fourier N1复杂地形行走策略，支持训练、单环境演示和导出policy_jit.pt供后续部署。 |

[返回本页导航](#本页导航)

## 相关资料

- [双轮足机器人训练开源方案表](双轮足机器人训练开源方案表.md)：训练框架、控制方式与任务能力。
- [Hugging Face Robotics Course](https://github.com/huggingface/robotics-course)：机器人学习课程与实践资料。
- [技术与研究](README.md) · [书籍与课程](../强化学习开发者必备开源资料/书籍与课程.md)
