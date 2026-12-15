# VLN

[← 全部分组](../archive.md) · 共 **21** 篇


<h2 id="m-2026-12">2026-12 · 21 篇</h2>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18284">TERN: Training-Free, Interaction-Efficient Reasoning and Execution for Agentic Navigation</a><details><summary>摘要</summary>针对免训练智能体视觉语言导航中模型与环境反复交互导致token开销大的问题，论文提出TERN系统，将语义推理与几何执行解耦，仅用单一通用视觉语言模型完成导航。<br>
◆ 方法上无需额外学习组件，通过多视角观察与图像空间目标选择，使模型单次交互即可获取周边上下文并直接以可见目的地表达导航意图，无需检测、分割或路点预测网络。<br>
◆ 底层执行器利用几何信息将目标落地为可行的可导航运动，而模型保留对观察时机、目标选择、离散调整与停止的控制权。<br>
◆ 在R2R-CE和RxR-CE完整val-unseen划分上成功率分别达87.8%和93.9%，较最强基线提升6.3和3.5个百分点。<br>
◆ 在R2R-CE rand100受控消融中，完整接口将成功率从77%提升至88%，同时工具调用减少62%、输入token减少43%。<br>
◆ 结果表明，直接视觉目标选择配合几何执行即可实现高效智能体导航，无需辅助学习感知模块。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18229">RPGNav: Reference-Route Progress Guidance for Online Topological Vision-Language Navigation</a><details><summary>摘要</summary>针对在线拓扑视觉语言导航中训练过度依赖逐步专家动作监督、未能充分利用参考轨迹顺序结构的问题，论文提出RPGNav框架，以节点级路线阶段监督增强在线拓扑规划。<br>
◆ RP-DAgger将参考轨迹的路线顺序转化为在线探索中新发现节点的辅助标签，与传统专家动作模仿形成互补监督。<br>
◆ RP-Planner学习指令条件表示，由辅助路线阶段预测与门控残差动作评分共享，使规划器内化路线排序线索以更明智地选择航点，且推理时无需参考轨迹。<br>
◆ 在R2R-CE和RxR-CE上的实验表明，导航成功率与参考路线保真度均持续提升，说明路线阶段监督不仅促进到达目标，还提升了对参考路线的忠实跟随。<br>
◆ 在Unitree G1人形机器人上的真实部署验证了RPGNav在顺序地标导航中的有效性，而基线方法在该场景下失败。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18219">ST2Nav: Learning Spatio-Temporal Relations for Topological Vision-and-Language Navigation</a><details><summary>摘要</summary>针对在线拓扑地图中首次发现顺序与最后观测顺序混杂、现有空间距离和步编码无法区分探索历史的问题，提出ST2Nav时空关系学习框架，将时序推理与拓扑规划相耦合。<br>
◆ 训练阶段引入掩码时序关系恢复（MTR），利用视觉-语言上下文重建被掩码节点对的离散化首次发现与最后观测间隔。<br>
◆ MTR不将时间戳视为静态查找索引，而是生成可微的软关系嵌入，与最短路径空间偏置一同注入时空图感知自注意力（ST-GASA）。<br>
◆ 该耦合使任务级导航梯度能在单次前向传播中直接正则化时序关系学习与上游节点表示。<br>
◆ 推理阶段绕过恢复头，直接查询已记录的关系，以可忽略的开销保留时空推理能力。<br>
◆ 在R2R-CE、RxR-CE及真实机器人实验中均较骨干方法取得一致性能提升。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18017">HeadFreeVLN: Bridging Actuation and Collision Gaps in Panoramic Vision-and-Language Navigation</a><details><summary>摘要</summary>HeadFreeVLN针对全景视觉语言导航在真实部署中因中途障碍和底盘转向漂移导致不可靠的问题，提出无需改架构或从头重训的避障框架。<br>
◆ 方法上，在参考路径上程序化放置障碍，利用现有导航网格合成历史一致的绕行轨迹，并对策略进行轻量后训练。<br>
◆ 部署时引入虚拟航向接口，循环平移360度全景以解耦策略航向与底盘偏航，实现零旋转直线运动。<br>
◆ 在留出障碍上，后训练将无碰撞成功率从39.6%提升至60.6%。<br>
◆ 在驱动噪声下，虚拟航向接口相比车体旋转提升无碰撞成功率11.0个百分点，并在噪声R2R-CE和RxR-CE上分别减少58%和56%的撞墙步数。<br>
◆ 在四轮转向机器人真实部署中，无碰撞成功率从0%提升至80%，车体旋转减少97.0%。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.17877">ViewFly: Semantic Viewpoint Goal Planning for Zero-Shot Aerial Vision-and-Language Navigation</a><details><summary>摘要</summary>本文针对零样本空中视觉语言导航中“到达目标不等于观察到目标”的问题，提出以语义视点目标为核心的ViewFly框架，将规划目标从物体位置转变为包含观察位置、终端朝向、观察距离和语言关系的视点。<br>
◆ 提出语义视点目标表示，在目标可见时采样关系条件视点并按几何评分，目标不可见时用同一表示生成搜索视点，从而兼顾“左前方”等空间关系约束。<br>
◆ 设计视点生命周期机制，锁定目标并仅在事件触发时调用视觉语言模型，每回合约调用6次，显著降低VLM调用开销。<br>
◆ 轻量规划器仅用仿真特权代价训练，无需语言数据、专家轨迹或人工标注，即可一次前向完成飞行到视点并对齐朝向。<br>
◆ 构建以关系为中心的基准ViewFly-Bench及视点感知评价指标，弥补现有评测忽视观察视角的不足。<br>
◆ 在ViewFly-Bench、UAV-ON和AerialVLN-S三个基准上均取得最佳成功率，验证了方法的零样本泛化能力。</details></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17522">What Does GPT-6-Astra Score When Nothing Is Tailored to a Benchmark?</a><details><summary>摘要</summary>论文针对通用模型在机器人仿真中的得分受工具链和模拟器状态访问影响的问题，提出将每个基准作为独立主机上的服务运行，以隔离硬件与工具差异并评估原生策略。<br>
◆ 构建了starRoboEval评估框架，将基准以服务形式部署在独立主机上，智能体仅接收任务指令、相机图像和机器人状态，由服务执行动作并判定成功。<br>
◆ 在14个仿真基准上测试Native GPT-6-Astra Policy，涵盖桌面操作、家务任务、全身控制和导航，全程使用相同提示与决策循环，无示范数据或基准特定调优。<br>
◆ 在12个有参考结果的基准中，该策略在11个上低于已发表参考值，如LIBERO为34.5%对99.9%，RoboDojo为20.0%对68.9%。<br>
◆ 导航是唯一例外，在VLN-CE上373条路线中成功314条（84.2%），高于已发表的83.0%。<br>
◆ 结果为在相同基准条件下衡量智能体工具链改动对性能的影响提供了基线。</details></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.16456">Adaptive Fast-Slow UAV Navigation with Scene Complexity Awareness</a><details><summary>摘要</summary>论文针对无人机视觉语言导航中统一使用复杂VLM推理带来不必要延迟与算力开销的问题，提出快慢分离的自适应导航框架。<br>
◆ 将导航解耦为慢系统高层航点决策与快系统低层飞行执行，慢系统按当前导航状态难度动态调整VLM推理预算。<br>
◆ 快系统负责航点间运动规划，将选定航点转化为安全可执行轨迹。<br>
◆ 引入场景复杂度评分来估计当前决策难度，据此协调快慢两系统的推理与执行。<br>
◆ 相比每步都做完整推理的慢系统基线，平均VLM推理时间减少49.4%，飞行时间减少65.2%。<br>
◆ 相比代表性先进方法，飞行速度达2.57倍且不牺牲导航成功率。</details></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13264">Height-Aware World Modeling for Continuous Vision-and-Language Navigation</a><details><summary>摘要</summary>论文针对连续环境视觉语言导航中相机高度变化导致视觉表征不一致和性能下降的问题，提出将高度变化建模为统一具身过渡空间中的垂直具身动作，并设计高度感知世界建模框架HAWM。<br>
◆ 构建R2R-CE上的七高度评测协议，系统量化相机高度变化对导航性能的影响。<br>
◆ 提出动作条件潜在动力学模型，预测环境和表征在平面与垂直具身动作下的演化。<br>
◆ 设计观测-想象世界状态构建机制，将真实与想象证据组织到统一世界状态接口中，且不假设两者同等可靠。<br>
◆ 推理时无需额外视觉输入，智能体即可基于已有观测和想象证据进行推理。<br>
◆ 七高度协议下实验表明跨相机高度鲁棒性显著提升，并在多个VLN-CE骨干上取得一致增益。</details></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13021">Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation</a><details><summary>摘要</summary>论文针对VLN中动作生成仅依赖静态历史摘要、 past观察与未来运动建模不足的问题，提出TriPNav时序框架，通过回顾、检查与前瞻三重时间视角增强VLM引导的轨迹策略。<br>
◆ 方法上不再简单缓存历史上下文，而是从过去记忆中检索与动作相关的证据，实现回顾性建模。<br>
◆ 同时基于任务先验预测未来表征，使策略能推理运动可能带来的感知后果，实现前瞻性建模。<br>
◆ 策略从过去、现在、未来三重时间视角联合生成动作，可恢复已不可见信息并生成时间上连贯的连续轨迹。<br>
◆ 在VLN-CE基准和真实环境部署中取得最优性能，并展现出良好的实际导航泛化能力。</details></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12981">AeroWAM: Progress-Aware World Action Model for Long-Horizon Aerial Vision-Language Navigation</a><details><summary>摘要</summary>AeroWAM针对现有无人机视觉语言导航方法在受限杂乱环境中难以执行长时程指令的问题，提出一种带进度感知的世界动作模型。<br>
◆ 方法上构建紧凑时序视觉记忆，将历史观测压缩为带时间编码的视觉token，与当前指令经交叉注意力共同条件化扩散Transformer，生成具备历史感知的动作。<br>
◆ 联合预测终止信号、飞行动作与未来状态，使终止决策同时考虑已完成进度与预期运动结果，显著提升子指令完成预测的可靠性。<br>
◆ 在IndoorUAV基准上大幅优于现有方法，未见环境中长时程成功率提升26.27个百分点。<br>
◆ 采用激活引导剪枝与潜变量引导蒸馏降低推理成本，在Jetson Orin NX上达到1.3 Hz推理速率。<br>
◆ 实现全机载推理，在受限环境中按长时程语言指令完成连续平滑的真实飞行。</details></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11683">STEMFly: Enhancing UAV Vision-Language Navigation via Sensor Grounding, Temporal Diversity and Episodic Memory</a><details><summary>摘要</summary>论文针对无人机视觉语言导航中仅依赖RGB输入、离散帧无法捕捉时序动态、缺乏情景记忆三大局限，提出统一框架STEMFly，通过传感器信号接地、时间多样性和情景记忆增强导航性能。<br>
◆ 引入多模态传感器线索并嵌入语义接地的语言表示，突破对纯RGB输入的依赖。<br>
◆ 基于视觉多样性选择信息量大的观测构建时间丰富序列，捕捉底层时序动态。<br>
◆ 引入情景记忆检索验证导航结果，产生更可靠的终止判断。<br>
◆ 修正OpenUAV基准的标注不一致问题并发布更新评测协议。<br>
◆ 在原始基准Test Unseen Object划分上成功率提升7.89%、SPL提升6.32%，导航误差降低9.25米，修正基准上同样验证一致提升。</details></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11564">GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation</a><details><summary>摘要</summary>GEAR-Nav针对视觉语言导航VLA模型依赖昂贵机器人演示、且野外视频缺乏动作与目标标注的问题，提出利用无标注自我中心视频适配预训练VLA进行目标导航的方法。<br>
◆ 通过离线三维重建与度量目标定位构建解析训练能量，涵盖避碰、间隙、到达目标、进度和运动平滑五项约束。<br>
◆ 训练预言机对候选路径的路径点求能量梯度，并用线搜索选择修正步，动作头学习这些路径点更新以迭代精化采样初始路径。<br>
◆ 采用迭代数据集聚合，在模型诱导的中间路径上收集几何监督，扩展轨迹生成全过程的训练覆盖。<br>
◆ 将几何目标中的空间推理蒸馏进动作头，推理时仅用RGB观测和导航目标，无需场景重建、距离图或能量监督。<br>
◆ 在300对帧—目标上，14步精化将中位终点距离从8.87米降至1.26米；Isaac Sim成功率89.0%，真实世界无接触无安全干预成功率86.7%，无碰撞试验中平均最小间隙比VEGA高6.7厘米。</details></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.10030">NeuroSafeNav: Scene-Adaptive Neuro-Symbolic Navigation with Cascade Caching and Spatial Memory</a><details><summary>摘要</summary>NeuroSafeNav针对VLA模型在语言引导导航中易误识别地标、难以从局部观测估计障碍距离与可通行空间、重复推理带来延迟以及场景变化导致引导过期和路线阻塞等问题，提出一种场景自适应神经符号导航框架。<br>
◆ 提出神经符号场景 grounding，利用度量场景几何辅助视觉语言模型定位障碍并识别可通行空间。<br>
◆ 设计多级缓存与空间记忆机制，复用运动规划与语义上下文以减少冗余推理，按需刷新引导并保留视野外几何信息。<br>
◆ 引入安全感知重规划，在已观测自由空间内计算绕行或安排等待，并用反射护盾在每条运动指令前检查间隙与停止可行性。<br>
◆ 在DynaNav上，NeuroSafeNav相比先前方法取得更高成功率、更高SPL和更低碰撞率，同时延迟更低。</details></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09913">HumanWay: Human-Centric Social Reasoning and Trajectory-Guided Planning for Zero-Shot Vision-and-Language Navigation in Dynamic Multi-Human Environments</a><details><summary>摘要</summary>论文针对动态多人类环境中零样本视觉语言导航需同时实现安全避障与人类语义-运动-导航决策一致关联的问题，提出HumanWay框架以统一人类理解、运动预测与导航执行。<br>
◆ 提出以人为中心的预测性社会推理模块PHSR，融合人类活动语义、空间关系与预期运动，形成可执行的人类相关路点供多模态大模型高层决策。<br>
◆ 提出轨迹引导的人类感知规划模块TG-HAP，将时序一致的人类运动预测与预测感知规划耦合，使机器人能预判人机冲突并调整局部导航行为。<br>
◆ 在HA-VLNCE数据集上验证，成功率提升20%。<br>
◆ 碰撞率降低65%，总碰撞率降低93%。</details></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09613">AeroPilot: Unifying Aerial Vision-Language Navigation through Skill Composition</a> · <a href="https://lz6years.github.io/AeroPilot-Docs/">代码</a><details><summary>摘要</summary>AeroPilot针对现有空中视觉语言导航方法需针对不同基准定制模型或流程的问题，提出基于可复用技能与共享执行机制的统一智能体框架。<br>
◆ 将知识、感知、物理操作与进度控制组织为共享技能库，由多模态大语言模型根据指令和交互上下文选择并组合工具，通用运行时负责执行调用并返回反馈。<br>
◆ 为支持长程导航，按时间顺序关联观测、测量运动、工具调用及结果，并通过历史压缩、近期交互保留和视觉证据选择构建决策上下文。<br>
◆ 在UAV-Flow和AerialVLN-S上仅用前向观测即分别提升成功率12.09-13.19和3.41-5.72个百分点。<br>
◆ 在TravelUAV上总体成功率仅比已训练基线低0.29个百分点。<br>
◆ 消融实验验证了交互历史组织与可复用技能的贡献。</details></td></tr>
<tr><td>2026.12.05</td><td><a href="https://arxiv.org/pdf/2612.08977">TRACE-J: Task-State Revision with Action-Conditioned Experience for Vision-and-Language Navigation</a><details><summary>摘要</summary>论文针对VLM基座视觉语言导航中候选路点选择存在的读出不可靠且耗时、任务状态错误持续传播、验证代价高三类耦合问题，提出TRACE-J框架，以动作条件化经验支持任务状态修订。<br>
◆ 提出顺序校准的Jev式决策（OC-Jev），通过首token打分与顺序校准聚合，缓解候选顺序偏差并降低推理延迟。<br>
◆ 构建可修订经验图（REG），将子任务状态与其支撑证据及前驱依赖关联，从而定位并修订受影响的任务状态。<br>
◆ 设计选择性完成验证（SCV），按需调度定向审查并在触发撤回前确认矛盾证据，降低全量复检开销。<br>
◆ 在R2R-CE全量val-unseen上达到54.2%成功率，较最强全量基线高5.3点，较最高子集基线高4.9点。<br>
◆ 在RxR-CE上达到44.79%成功率与56.60 nDTW，平均路点决策时间分别为0.43秒和0.45秒。</details></td></tr>
<tr><td>2026.12.05</td><td><a href="https://arxiv.org/pdf/2612.08956">LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation</a> · <a href="https://yangning-k.github.io/LoopVLN/">代码</a><details><summary>摘要</summary>针对现有agentic VLN将所有控制交给同一高层推理器、导致局部移动也需频繁调用昂贵模型的问题，论文提出LoopVLN双脑架构，将高层推理环与VLA执行环解耦耦合。<br>
◆ 内环由紧凑VLA策略在接收局部子目标后，基于实时观测自主预测短动作块并闭环调整运动，避免逐步调用大模型。<br>
◆ 为提升偏差鲁棒性，用扰动轨迹、专家重标注策略状态和显式完成监督构造子目标片段来训练内环策略。<br>
◆ 外环监控步级执行，在局部完成、中断或预算耗尽时接收执行报告，据此进行路线级重规划与回溯。<br>
◆ 在OpenNav-100上达到77.7%成功率，超最强基线6.0个百分点，同时高层VLM调用减少69.2%（3.2倍），中位回合时间缩短8.9倍。<br>
◆ 在R2R-CE val-unseen取得74.3% SR的SOTA，RxR-CE零样本SR达72.1%，并在Unitree G1人形机器人三个真实场景30次试验全部完成且无需真实世界微调。</details></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.07064">Which Errors Change the Stop? Exact Stopping Diagnostics for Vision-and-Language Navigation</a><details><summary>摘要</summary>论文针对视觉语言导航中机器人何时停止以及哪些误差会改变停止决策的问题，提出基于固定轨迹的逐回合账本审计方法，将停止失败精确分解为三类并给出可部署停止的精确诊断。<br>
◆ 提出逐回合失败分解账本，区分未进入成功区域、进入但停在区域外、以及行进过远后停在区域内三种失败，实现成功率与SPL损失的精确逐回合分解。<br>
◆ 发现终点检索瓶颈在检索协议而非指令措辞：终端子句和显式地标查询均无法改善端点检索。<br>
◆ 揭示单调距离误差不改变离线最优停止，而13%的尺度低估会使因果阈值从129个成功停止骤降至20个（同一154条轨迹）。<br>
◆ 刻画阈值正确停止的尺度区间为并集，非空当且仅当估计最优值落在成功区域内；六个闭环 rollout 的可接受带仅3-7%宽且互不相交，无全局尺度适用，逐场景校准下学习估计损失11个百分点。<br>
◆ 目标偏移ε使停止提前ε，可修复视界为0.29米而实测检索误差达12.9米，从而将排序保真与可部署停止区分开，为每个VLN回合的最后决策提供精确记账。</details></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.06975">How Far Can We Compress? On the Limits of KV Caching for Vision-and-Language Navigation</a><details><summary>摘要</summary>论文针对视觉语言导航智能体KV缓存压缩中“保留哪些条目”与“以何种精度存储”两个决策通常共用同一注意力重要性排序的假设，提出操作感知的压缩方法OpKV。<br>
◆ 发现条目可能删除代价高却能容忍低精度存储，注意力排名无法同时适配删除与量化两种不同操作。<br>
◆ 通过离线实验验证：将排序与具体操作匹配，可在相同操作数和字节数下将参考动作NLL降低2%至11%。<br>
◆ 提出免训练方法OpKV：用注意力分数指导删除，用基于模型已生成查询的注意力输出重建损失指导精度分配。<br>
◆ 在R2R-CE和RxR-CE共18,372次闭环执行中，三个框架上以约18倍名义视觉KV压缩率保留95.67%至101.97%的未压缩导航成功率。<br>
◆ 表明操作特定信号是超越共享注意力排名的KV缓存压缩互补维度。</details></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05553">World as Interface: Unlocking Frontier Agents for Embodied Navigation through Interactive 3D Worlds</a><details><summary>摘要</summary>论文针对具身智能体需从零散观测中在脑内重建空间布局的问题，提出将持久化重建的三维世界作为可交互接口，让预训练前沿智能体主动探查与行动，并构建了免训练的3DWorld-Nav导航系统。<br>
◆ 方法核心是把整合多视角观测的负担外移到外部三维世界表示，智能体可自主决定查看何处、移动到哪。<br>
◆ 智能体通过渲染视图中的指点操作控制虚拟视角并选择物理目标点，无需任何导航专用模型训练。<br>
◆ 同一接口在语言引导导航、物体目标导航、序列多目标导航和具身问答四类任务上均取得强结果。<br>
◆ 消融实验表明，重建的三维视图优于仅用相机观测，而智能体主动控制视角探查还能带来额外增益。<br>
◆ 结论指出，智能体如何与累积的空间信息交互，其重要性可与信息如何表示本身相提并论。</details></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05398">NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation</a><details><summary>摘要</summary>论文针对连续室内环境中的视觉语言导航问题，提出NavBrain-VLN系统，通过训练阶段的自进化学习与决策时的可选协同推理相结合来提升导航性能。<br>
◆ 训练采用难度引导的监督学习起步，利用策略执行识别并纠正错误，再以路线感知的在线强化学习重点攻克未解决的物理选择难题。<br>
◆ 系统在多源语料上训练，涵盖HM3D、MP3D、R2R、RxR和ScaleVLN共970,209条指令条件决策样本。<br>
◆ 推理时导航策略默认执行，并可请求冻结的通用VLM验证缓存提案或提供最多三个高层像素目标决策的有界修正。<br>
◆ 在R2R-CE val-unseen上，全景导航策略成功率达79.3%，协同推理提升至82.5%；在RxR-CE上分别为83.8%和87.7%。<br>
◆ 物理机器人测试中，仅用仿真训练、单前视图策略离线板载运行取得30次试验26次成功（86.7%），且未使用通用VLM辅助。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
