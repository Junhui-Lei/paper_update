# 计算机视觉领域最新论文 (2026.12.12)

> 每日自动更新计算机视觉领域的最新arXiv论文

> 使用说明: [点击查看](./docs/README.md#usage)

<details>
<summary>分类目录</summary>
<ol>
<li><a href='#slam'>SLAM</a></li>
<li><a href='#几何退化与可观测性'>几何退化与可观测性</a></li>
<li><a href='#气压辅助导航与高度估计'>气压辅助导航与高度估计</a></li>
<li><a href='#滤波一致性与过度自信'>滤波一致性与过度自信</a></li>
<li><a href='#vln'>VLN</a></li>
<li><a href='#空间智能'>空间智能</a></li>
</ol>
</details>

<h2 id='slam'>SLAM</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>Quantised GBP: Information Theoretic Compression For Multi-Robot Communication<br><a href='http://arxiv.org/pdf/2612.17096'>论文</a></td><td>论文针对高斯置信传播中连续消息高度相关导致通信冗余的问题，提出一种仅依赖本地信息的在线量化方案。其核心贡献是在多机器人GBP通信中实现高效压缩，并在几乎不损失精度的前提下显著减少传输比特。
◆利用预测分布对下一条消息进行建模，使发送比特能够逐步细化消息预测。
◆引入参数白化技术，降低消息参数间的相关性，提高量化效率。
◆设计比特分配与逐比特渐进细化机制，实现对量化误差的细粒度控制。
在合成多机器人定位问题和公开二维位姿图优化数据集上，该方法相对标准GBP减少98%的传输比特，且精度损失很小。</td></tr>
<tr><td>2026-12-09</td><td>SCALE: Correcting Scale Drift with Contamination-Agnostic Loop Closure in Geometric Foundation-Model SLAM<br><a href='http://arxiv.org/pdf/2612.14392'>论文</a></td><td>本文针对几何基础模型SLAM中的尺度漂移，指出现有闭环方法因拒绝不可信闭环而在大范围重复环境中易失效，并发现假闭环存在尺度-位姿不对称性。基于该不对称性，作者提出免训练的SCALE框架：先对所有闭环候选闭式校正尺度漂移，再将污染偏差限制在有界范围。随后SCALE仅用与校正尺度一致的候选进行位姿图校正，从而在不预先过滤假闭环的情况下同时修复尺度和位姿。
◆ 揭示并利用假闭环的尺度-位姿不对称性，将尺度校正与位姿校正解耦。
◆ 提出对全部闭环候选的闭式尺度漂移校正，无需训练且具有有界污染偏差。
◆ 设计尺度一致性候选筛选与位姿图优化机制，在七个基准上取得最先进精度并唯一完成全部77个序列。</td></tr>
<tr><td>2026-12-09</td><td>MobileRUA: An Agent Framework for Household Mobile Manipulation<br><a href='http://arxiv.org/pdf/2612.14377'>论文</a></td><td>MobileRUA面向家庭移动操作中跨房间搜索与双臂操作交替的问题，提出通用机器人使用智能体框架，缓解第一视角可达性受限、推理慢难高频控制和局部视野缺失房间上下文三大障碍。
◆将单臂可达性掩码投影到头部视角，辅助站位与操作臂选择，并在线构建TSDF地图增强空间提示。
◆结合离线语言先验与目标级、运动级两层原语，在减少M-LLM查询的同时保留底层控制能力。
◆无需逐任务训练或路由，即可统一驱动搜索与操作循环。
在BEHAVIOR-1K的100项任务上，MobileRUA（GPT-6.2-sol）取得0.5485 Q-score和42.00%成功率，超过RoboHarness V2的0.4572和26.00%。
在RobotAgentBench的37项任务上取得70.5五维平均分，超过Codex/Astra 6.2的62.3。</td></tr>
<tr><td>2026-12-09</td><td>EgoMax3D: Evidence-Guided Correction of High-Uncertainty Joints for Egocentric Full-Body 3D Reconstruction<br><a href='http://arxiv.org/pdf/2612.09386'>论文</a></td><td>EgoMax3D面向头戴多视角鱼眼相机的第一视角全身三维重建，旨在解决严重自遮挡、强透视缩短及罕见姿态欠表示等难题。  
◆提出由粗到细的纠错框架，先回归全身姿态、姿态类别和逐关节不确定性，再集中修正高不确定性关节。  
◆设计姿态感知重采样以强化罕见姿态学习，并利用流匹配先验和二维关节检测、SLAM重力对齐地面进行证据引导重采样，同时用保持项保护已准确部分。  
◆构建MaxFullBody真实第一视角数据集，含289万帧、两类头戴设备、十类姿态标签、动捕SMPL-X真值及零地面SLAM。  
实验表明该方法在MaxFullBody多指标上稳定优于现有方法，并在EMHI上验证了设计有效性。</td></tr>
<tr><td>2026-12-08</td><td>Tartan*: Scaling Multimodal Perception with 100h of Radar, Thermal, and Event Data<br><a href='http://arxiv.org/pdf/2612.14077'>论文</a></td><td>本文提出Tartan*，一个109小时的多模态感知数据集，旨在推动毫米波雷达、热成像和事件相机等未充分探索传感器的大规模数据扩展研究。
◆首次将激光雷达、双目RGB、原始时域毫米波雷达、双目热成像和双目事件相机联合采集，填补了多模态组合空白。
◆采用紧凑轻量手持系统，覆盖室内、室外和越野环境及昼夜条件，包括车辆和机器人难以进入的空间。
◆为三种相机模态均提供立体图像对，并实现传感器间硬件时间同步、精确跨模态标定和高保真大规模SLAM重建。
◆数据集在环境与条件覆盖上具有多样性，可支持多模态基础模型训练、感知鲁棒性评估和跨模态学习。
总体而言，Tartan*以规模化、同步化和标定完备的数据资源，为多传感器多模态感知研究提供了重要基准与推动力。</td></tr>
<tr><td>2026-12-08</td><td>C-WARP: Confidence-Aware World-Action-Reward Prediction for Long-Range Visual Servoing on Nonholonomic Robots<br><a href='http://arxiv.org/pdf/2612.13812'>论文</a></td><td>本文提出C-WARP，一种面向非完整约束移动机器人的长距离视觉伺服方法，能在线决定何时追踪目标位姿估计、何时主动寻找更好视觉证据以及何时停止。
◆ 将目标图像定位在视觉SLAM地图中，使目标位姿估计在短暂丢失视野后仍可保留，并随新视图累积而逐步改进。
◆ 学习预测目标位姿估计落在给定距离内的概率，以置信度而非匹配数或位姿协方差判断估计是否可信并决定是否追踪。
◆ 当没有可靠估计时，利用目标图像的单目深度作为世界模型，预测候选动作的信息增益奖励并选择最具信息量的动作。
◆ 主动寻找能同时提升特征质量和降低目标位姿不确定性的位姿，突破现有方法仅关注目标位姿协方差的局限。
在两组高斯泼溅场景的1200个起止点对中，C-WARP相对基线成功率分别提升15.0和16.7个百分点，并在全机载计算的1/5比例车形机器人上完成实车验证。</td></tr>
<tr><td>2026-12-08</td><td>AERIS-SLAM: Active-Emitter Robust Infrared Structural SLAM for Extreme Low-Light Scenes<br><a href='http://arxiv.org/pdf/2612.13533'>论文</a></td><td>本文提出面向极低光场景的稀疏红外深度SLAM系统AERIS-SLAM，针对主动红外双目投影密集点阵导致特征跟踪锁定图案、误判相机无运动的问题。
◆ 采用形态学开运算抑制红外帧中的投影仪响应，削弱点阵对特征跟踪的干扰。
◆ 不跟踪投影点阵而跟踪场景边界，使特征运动重新反映相机运动。
◆ 引入相关残差与方向加权，提升低光红外条件下跟踪的可靠性。
在六个Vicon参考室内记录上，原始IR上ORB-SLAM3虽能初始化，却在7.9至26.4米路径中检测不到运动，而AERIS-SLAM可逐帧跟踪并保持极小绝对轨迹误差。
组件测试进一步表明，仅抑制投影图案并不足够，相关残差和方向加权才是可靠跟踪的关键。</td></tr>
<tr><td>2026-12-08</td><td>Journey Dataset: Connecting Scenes and Motion Along a 400km Walk<br><a href='http://arxiv.org/pdf/2612.12714'>论文</a></td><td>论文针对空间智能对场景与运动多样性、时空规模及观测—运动—场景对齐的综合需求，提出Journey大规模行人数据集。它包含103小时自中心视频、3.7万张高分辨率360度全景和430公里GPS轨迹，覆盖单一路线中城市与自然、道路内外的多样环境。
◆设计低成本轻量采集装置，实现步行采集并同步获取自中心视频与360度全景。
◆构建据称首个大规模行人数据集，将自中心视频与同步全景配对，兼具场景运动多样性和数百公里、数十小时时空覆盖。
◆设计处理管线，通过专用时间同步与空间配准对齐多传感器流，保障观测、运动与场景的时空一致性。
◆在世界模型长未见轨迹视频生成、长时地形相关SLAM评测和地理定位偏差分析中验证价值，并表明用Journey训练可降低道路与城市偏差。</td></tr>
<tr><td>2026-12-07</td><td>The Lunar Underground eXplorer (LUX) Mission Concept<br><a href='http://arxiv.org/pdf/2612.11968'>论文</a></td><td>论文针对月球与火星熔岩管洞穴的科学价值、宜居潜力和机器人探索难题，提出LUX任务概念。LUX是一种非污染、推进稳定的悬浮探测器，用于自主行星洞穴探索，并结合地面验证方法形成公里级地下探索任务架构。其核心贡献在于推动洞穴探索从坑口或表面观测走向深入月洞的持续机器人探测，并为未来人类活动提供技术基础。
◆ 具备三维非结构化环境中的六自由度自主SLAM导航能力。
◆ 采用自部署光纤波导实现非视距通信与洞外数据传输。
◆ 利用光学Power-over-Fiber实现持续激光供能。
LUX为SIMPLEx级任务，预计三年研发，可支持公里级以上地下探索。</td></tr>
<tr><td>2026-12-07</td><td>FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery<br><a href='http://arxiv.org/pdf/2612.11369'>论文</a> | <a href='https://github.com/AdaptiveMotorControlLab/FootAnchor'>代码</a></td><td>本文针对单目视频在线世界坐标人体网格恢复中SLAM尺度初始化固定、早期误差持续的问题，提出FootAnchor与MotionAdapter。
◆利用步态支撑相脚跟和脚前掌短暂静止的特性，构建脚部预测度量运动应抵消相机位移的尺度约束。
◆设计免训练FootAnchor模块，在短因果窗口内将约束转化为闭式尺度估计并在线融合，无需重跑深度或修正历史输出。
◆提出MotionAdapter，以姿态条件图像特征和紧凑递归部件状态细化逐帧姿态，在恒定内存下保持身体与脚部几何时序连贯。
实验表明FootAnchor在EMDB-2上将世界坐标系关节误差降低31%、轨迹误差降低41%，并在多种管线、相机及四足场景中一致有效；完整方法在3DPW、EMDB-1和EMDB-2上优于OnlineHMR。</td></tr>
<tr><td>2026-12-07</td><td>RGB SLAM with Deep Flow Priors and Per-Pixel Planar Gaussian Representations<br><a href='http://arxiv.org/pdf/2612.11255'>论文</a> | <a href='https://machineperceptionlab.github.io/FlowPlanar-SLAM-Project'>代码</a></td><td>本文针对RGB SLAM中3DGS方法因缺少深度、有限内存下高斯不足以及室内外鲁棒性差而限制渲染与位姿估计的问题，提出融合深度光流先验和逐像素平面高斯的RGB SLAM框架。其核心思路是在跟踪阶段利用预训练光流先验估计深度图与相机位姿，在建图阶段学习逐像素平面高斯函数以实现高保真新视角合成。
◆采用预训练光流先验在跟踪中联合估计深度和相机位姿，增强无深度输入下的位姿估计与场景适应能力。
◆以逐像素平面高斯表示进行建图，在有限内存下提升渲染保真度，并用光流先验深度桥接跟踪与建图且高度并行化以提高效率。
在常用基准上的数值与视觉对比表明，该方法在精度和鲁棒性上优于现有先进方法，并验证了设计选择的有效性。</td></tr>
<tr><td>2026-12-07</td><td>TSDF Surface Verification in Stereo SLAM<br><a href='http://arxiv.org/pdf/2612.11133'>论文</a></td><td>本文系统评估可见性过滤对被动双目SLAM中TSDF地图首个返回深度的影响，并在统一测量、位姿和查询射线条件下比较五种融合变体。
◆提出完整交叉验证机制，利用校正交叉法线和保守表面圆盘投影界定表面可见性，显著提高深度落在5厘米参考范围内的比例。
◆设计支撑感知自由空间门控，将自由空间证据与表面支撑结合，以较小精度和覆盖代价减少过早命中。
◆在合成场景、ETH3D、EuRoC及S2M2/HITNet对比中验证方法可提升神经立体地图，并揭示收益与覆盖代价随场景和前端变化。
实验表明该门控贡献主要增益，注册位姿下ETH3D分数由9.80%升至29.16%、3.47%升至13.56%，EuRoC验证地图达13.77%和16.82%且覆盖98.37%和94.90%。
总体而言，论文为立体SLAM中的TSDF表面验证提供了可复现评测框架和有效过滤策略。</td></tr>
<tr><td>2026-12-07</td><td>ROLLER: Unlocking 3D SLAM for Underwater Robots with a Rotating Forward Looking Sonar<br><a href='http://arxiv.org/pdf/2612.10819'>论文</a></td><td>本文提出ROLLER，一种仅用前视声纳实现精确高效三维SLAM的新方法，核心是以主动横滚运动突破二维声呐图像的三维重建限制。
◆ 提出类似断层扫描的主动横滚重建策略，从二维FLS图像中恢复散射体仰角。
◆ 利用受控横滚产生互补仰角弧约束，并补偿单次扫描期间的残余车辆运动。
◆ 基于投影角多样性过滤弱约束体素，提取可配准的伪前视子图以校正漂移。
◆ 将子图融入位姿图和TSDF地图表示，实现在线三维SLAM与单FLS建图。
仿真、测试水箱和户外采石场实验表明，ROLLER能有效校正INS漂移，对齐后轨迹误差至多11厘米、绝对误差低于0.6米，支持水下结构安全检测。</td></tr>
<tr><td>2026-12-06</td><td>MVSim-SLAM-Bench: A Simulated LiDAR, Visual and Inertial Benchmark with Exact Trajectory and Map Ground Truth<br><a href='http://arxiv.org/pdf/2611.35334'>论文</a> | <a href='https://github.com/MOLAorg/mvsim_lio_benchmark'>代码</a></td><td>英文摘要节选：Real-world benchmarks for LiDAR-inertial odometry (LIO) score estimators against a reference that is itself an estimate, so centimeter-level discrepancies cannot be attributed to the method,…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-05</td><td>LIVIO: A High-Precision Lidar-Visual-Inertial Odometry via Filtering and Optimization<br><a href='http://arxiv.org/pdf/2612.08793'>论文</a></td><td>英文摘要节选：We propose a synergistic lidar-visual-inertial state estimation system, LIVIO, which achieves high-accuracy and robust localization results. LIVIO is composed of two sub-systems: a lidar-inertial system…...[摘要不完整，待更新]</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='几何退化与可观测性'>几何退化与可观测性</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>Boosting Driving World Models with LiDAR Supervision<br><a href='http://arxiv.org/pdf/2612.17126'>论文</a> | <a href='https://github.com/stephecw/JoLI'>代码</a></td><td>英文摘要节选：Driving world models have made significant progress in generating realistic future frames conditioned on ego vehicle actions. Effective approaches rely on image-derived geometric supervision, however,…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-10</td><td>BriLL: Bridging the Perception Gap in LiDAR Height Maps for Humanoid Locomotion<br><a href='http://arxiv.org/pdf/2612.16671'>论文</a></td><td>本文提出面向人形机器人复杂地形行走的感知运动框架BriLL，旨在弥合真实LiDAR高度图与仿真输入之间的感知差距。  
◆设计高度参考不变地形表示，通过减去地图均值消除均匀垂直偏移，并融合高度图与本体感知历史生成策略所需地形表示。  
◆引入无噪声高度图重建辅助训练，由解码器从地形表示重建干净高度图，提升表示对噪声和漂移的鲁棒性。  
◆构建机载建图管线，融合多帧点云，结合踏面结构引导补全与高频位姿对齐，提高真实高度图几何质量。  
仿真中五类地形平均成功率接近理想地图参考，验证感知表示与建图的有效性。  
在 full-size 人形机器人上零样本部署单一策略，实现多样地形稳定穿越，并在水坑、夜间低光等挑战条件下保持可靠行走。</td></tr>
<tr><td>2026-12-10</td><td>R2V-LiDARGen: Cross-Embodiment LiDAR Generation from Roadside Infrastructure to Vehicles<br><a href='http://arxiv.org/pdf/2612.14275'>论文</a></td><td>英文摘要节选：Large-scale and diverse LiDAR data are crucial for autonomous driving, but collecting vehicle-side LiDAR at scale requires repeated deployment of instrumented vehicles, resulting in substantial…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>Aion: Unified 4D Reconstruction, Tracking, and Forecasting in Continuous Time<br><a href='http://arxiv.org/pdf/2612.15409'>论文</a></td><td>英文摘要节选：The world evolves continuously, yet geometry foundation models reconstruct it only at the instants their input frames were captured, leaving the motion between and beyond…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>$π^2$: A Simple Framework for 2D-to-3D Registration<br><a href='http://arxiv.org/pdf/2612.14862'>论文</a> | <a href='https://github.com/DengH293/P2I'>代码</a></td><td>英文摘要节选：In this paper, we present \mymodel, a simple, efficient, and accurate image-to-point-cloud (I2P) registration framework. Instead of relying on intermediate targets such as 2D--3D correspondences,…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>SRCE: Sensor-Relative Context Encoding for Ultra-Sparse LiDAR Object Detection<br><a href='http://arxiv.org/pdf/2612.14576'>论文</a></td><td>英文摘要节选：Reliable detection of distant obstacles is essential for autonomous driving, as it enables timely hazard assessment and motion planning. However, limited spatial sampling at long…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation<br><a href='http://arxiv.org/pdf/2612.14306'>论文</a> | <a href='https://github.com/Hyunho111/WOLF'>代码</a></td><td>本文提出WOLF，一种将观测地面纳入轮预积分的单目视觉轮式里程计，用于解决轮编码器缺少roll/pitch所导致的垂直漂移。其核心贡献与创新点如下。
◆ 利用单目度量深度基础模型在每个关键帧获取地面观测，不再依赖假设表面或轨迹导出表面。
◆ 将地面观测表示为沿行驶路径的地面法向场，并用其路径导数把SE(2)轮增量提升为SE(3)。
◆ 把观测地面引入轮预积分，使轮式约束显式考虑实际地形并补偿俯仰和横滚变化。
◆ 在相同前端和估计器下，Complex Urban城市子集平均RPEz降低18.3%，并在两个公开数据集上取得最低平移误差且实时运行。</td></tr>
<tr><td>2026-12-08</td><td>Journey Dataset: Connecting Scenes and Motion Along a 400km Walk<br><a href='http://arxiv.org/pdf/2612.12714'>论文</a></td><td>论文提出Journey数据集，面向移动观察者的空间智能，旨在同时满足场景与运动多样性、长时空覆盖和时空对齐三项关键需求。  
◆ 构建了据称首个大规模行人数据集，将自我中心视频与同步采集的360度全景配对，覆盖103小时视频、3.7万张高分辨率全景和430公里GPS轨迹。  
◆ 采用低成本轻量采集装备，在单一多样路线上覆盖城市与自然、道路与非道路环境，支持泛化与长程学习测试。  
◆ 设计处理管线，通过专门的时间同步和空间配准对齐多传感器数据流。  
◆ 在世界模型、SLAM评估和地理定位评估中验证价值，可生成真实地点长未见轨迹视频、评估长时与地形相关SLAM性能，并暴露及缓解道路和城市偏差。  
◆ 将发布匿名化数据与代码，推动移动观察者空间智能研究。</td></tr>
<tr><td>2026-12-08</td><td>HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning<br><a href='http://arxiv.org/pdf/2612.12609'>论文</a></td><td>英文摘要节选：This article introduces HU2NUT, a hierarchical deep reinforcement learning (H-DRL) framework for HUman-aware HUmanoid Navigation over Uneven Terrain. Conventional humanoid navigation frameworks plan motions on…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>Spatiotemporal Synchronisation of an Onboard Multisensor System for Railway Perception and Mapping<br><a href='http://arxiv.org/pdf/2612.12579'>论文</a></td><td>本文提出一套机车载相机、LiDAR、惯导与导航多传感器系统，通过时间戳关联并统一注册到Livox Avia LiDAR坐标系，用于铁路感知与建图。
◆ 采用PTP将相机和LiDAR时钟同步至GNSS时间基准，并将独立计时的导航单元时间戳转换为UTC，实现跨源数据精确关联。
◆ 设计机械臂棋盘格相机内参标定、双LiDAR扫描匹配对齐，并利用标准轨距约束初始LiDAR-相机外参。
◆ 提出仅1.65百万参数的LightCalibNet，以多尺度跨模态匹配和置信加权几何优化精化外参。
◆ 在KITTI和OSDaR23上验证，初始扰动达每平移分量0.5米、每旋转矢量分量5度时，三轴平均绝对平移误差分别为0.57和1.72厘米，欧拉角误差为0.04和0.09度。
重载机车约15公里现场试验中，相机/LiDAR与Avia惯导的95分位时间戳差低于2.4毫秒，相机-LiDAR为43.3至47.8毫秒，并重建铁路走廊密集彩色点云地图。</td></tr>
<tr><td>2026-12-08</td><td>MotionAlign: Motion-Guided Spatial Alignment for Human--Robot Calibration<br><a href='http://arxiv.org/pdf/2612.12243'>论文</a></td><td>MotionAlign提出一种无需标记和先验、仅利用头显与机器人板载RGB-D及里程计的运动引导人机自动空间对齐框架，应对异构视角、几何退化、关联歧义与独立漂移。  
◆ 不依赖机器人检测器或外观模型，通过将匿名运动物体的观测运动与机器人里程计匹配来识别机器人，并联合估计数据关联和帧间变换。  
◆ 建立解析可观测性刻画，揭示轨迹离散度、偏航不确定性与旋转歧义之间的关系，从而融合里程计约束和几何约束。  
◆ 设计多假设估计器，融合运动、几何和可见性证据以解决竞争对齐，并实现置信感知的承诺与恢复。  
◆ 在真实步行中取得0.10米中位和0.20米90分位叠加误差，相较一次性AprilTag对齐加里程计分别降低75%和89%。  
◆ 在含合成竞争运动体的重放测试中，机器人在可见时消除错误初始承诺，并在间歇可见条件下从错误承诺中恢复。</td></tr>
<tr><td>2026-12-08</td><td>SPARE: Learning Safety-Aware Shared Control of Quadrotors<br><a href='http://arxiv.org/pdf/2612.11025'>论文</a></td><td>英文摘要节选：Quadrotor teleoperation in dense, unstructured environments is challenging because pilots must issue velocity commands while continuously managing local collision risk. Shared control can reduce this…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-07</td><td>From Words to Rows: Prompt-Conditioned Real-Time Semantic Mapping for Agricultural Robots<br><a href='http://arxiv.org/pdf/2612.11650'>论文</a></td><td>本文提出SANA-map，一种面向农业机器人的实时开放词汇语义建图系统，可从RGB-D观测、机器人位姿和用户指定语义类别构建多通道BEV地图。  
◆将开放词汇实例掩码与深度信息融合，反投影为语义点云并体素化后坍缩为度量BEV表示，实现可重配置的植物级语义地图。  
◆提出视觉接地代理提示策略，在直接作物提示失效时恢复可用作物信号，避免农场或作物特定检测器重训练。  
◆在室内20株测试床和南非浆果农场验证，完整流程达13.7 Hz和20.9 Hz，YOLOE达30.3 fps，并给出地图导出频率与吞吐量权衡。  
在成功恢复行条件下，室内行距MAE为0.062 m、室外床内间距MAE为0.134 m，同时揭示里程计漂移会直接导致全局行畸变。</td></tr>
<tr><td>2026-12-07</td><td>FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery<br><a href='http://arxiv.org/pdf/2612.11369'>论文</a> | <a href='https://github.com/AdaptiveMotorControlLab/FootAnchor'>代码</a></td><td>论文针对在线世界坐标人体网格恢复中SLAM尺度初始化固定、早期误差持续的问题，指出支撑相脚跟与前脚短暂静止，可令脚相对相机的预测运动抵消相机位移，从而提供步态尺度参考。
◆ 提出training-free的FootAnchor模块，将步态静止约束转化为短因果窗口内的闭式尺度估计并在线融合，无需重跑深度或修改历史输出。
◆ 设计MotionAdapter，利用姿态条件图像特征和紧凑循环部件状态，以恒定内存细化逐帧姿态，获得时序连贯的身体与脚部几何。
◆ 在EMDB-2上世界坐标关节误差降低31%、轨迹误差降低41%，并在多管线、相机和四足场景中一致增益，完整方法在3DPW、EMDB-1和EMDB-2上优于OnlineHMR。
实验表明该方案可即插即用地提升在线HMR的度量尺度与轨迹精度。</td></tr>
<tr><td>2026-12-07</td><td>A2CFlow: Range-Aware Rectified Flow for Efficient Adverse-Weather LiDAR Restoration<br><a href='http://arxiv.org/pdf/2612.10841'>论文</a></td><td>英文摘要节选：Adverse weather degrades LiDAR measurements nonuniformly, leaving distant regions and missing-return locations weakly constrained by the corrupted observation. Effective restoration must therefore suppress weather-induced clutter…...[摘要不完整，待更新]</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='气压辅助导航与高度估计'>气压辅助导航与高度估计</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-09</td><td>WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation<br><a href='http://arxiv.org/pdf/2612.14306'>论文</a> | <a href='https://github.com/Hyunho111/WOLF'>代码</a></td><td>WOLF提出一种单目视觉轮速里程计，将观测到的地面表面引入轮式预积分，以解决轮编码器缺少roll和pitch测量所导致的垂直漂移。系统利用单目度量深度基础模型在每个关键帧获取地面观测，并将其表示为沿行驶路径的地面法向场。通过该法向场的路径导数，WOLF将SE(2)轮式增量提升为SE(3)，从而在轮式积分中显式考虑地形变化。
◆将观测地面融入轮预积分，直接补偿复杂地形下的垂直漂移。
◆利用基础模型度量深度生成关键帧地面观测，并构建沿路径的地面法向场。
◆利用地面法向场的路径导数，将SE(2)轮增量提升为SE(3)运动。
实验表明，在相同前端和估计器下，WOLF在城市子集上将平均RPEz降低18.3%，并在两个公开数据集上取得最低平移误差且保持实时运行。</td></tr>
<tr><td>2026-11-25</td><td>CADENCE: Sensor-GroundedWorld-Consistent Gaussian SLAM for Collaborative Mobile Reconstruction<br><a href='http://arxiv.org/pdf/2611.34549'>论文</a></td><td>CADENCE是面向消费级手机协同室内重建的协作高斯SLAM系统，核心是将“发现跨设备匹配”与“决定是否及如何用对等观测更新地图”分离。  
◆提出传感器锚定的区域记忆，综合外观、相对位姿、重力、气压高度和观测质量排序候选区域，实现更可靠的跨设备匹配。  
◆引入确定性几何验证和可选物理检查，在匹配被采纳前过滤错误关联，将假链接率控制在0.5%以下。  
◆采用基于线索的分离置信度，分别控制观测对位姿约束、几何、外观和记忆的贡献，使颜色不可靠时仍有用的深度能参与建图。  
◆保持本地跟踪与建图、验证和联网过程隔离，降低单个差贡献者或错误匹配对共享高斯地图的破坏。  
实验在8个未参与记忆训练的Matterport3D房屋上取得0.95至0.97的AUROC，将八种退化下的平均PSNR损失从2.66降至1.05 dB，并在12个留出iPhone扫描上实现6.98 cm平均绝对轨迹误差，精化地图渲染质量优于基线。</td></tr>
<tr><td>2026-11-18</td><td>Proprioceptive Simultaneous Base and Terrain Elevation Estimation for Legged Robot Locomotion<br><a href='http://arxiv.org/pdf/2611.24310'>论文</a></td><td>针对视觉退化环境下腿足机器人仅靠本体感知时垂直漂移严重、全局位置与偏航不可观的问题，论文提出将地形本身作为持久性本体感知地标，用足端高度测量锚定垂直轴。
◆ 提出实时开源框架SBEE，将浮动基座估计的LI-EKF与栅格高程图双向耦合，形成以地形高程替代路标的类SLAM闭环。
◆ 稳定足接触以不确定性感知方式插入高度样本，已映射栅格再作为不确定性加权垂直伪测量反馈，起到类似回环约束的作用。
◆ LI-EKF采用运动学速度测量而非逐腿接触模型增广状态，使状态维数与机器人腿数无关。
◆ 在MuJoCo四足、双足平台及ANYmal-D GrandTour约296米数据上验证，绝对轨迹误差较三种先进本体感知估计器中的最佳结果降低22.1%。</td></tr>
<tr><td>2026-11-17</td><td>Pressure Drop: Gravity Vector Estimation from a Distributed Barometric Pressure Sensor Array<br><a href='http://arxiv.org/pdf/2611.23120'>论文</a></td><td>本文提出利用分布式气压传感器阵列的高度测量直接观测重力向量方向，而非依赖惯性等间接估计。  
◆ 建立了重力向量估计噪声的理论分析，并通过大量实验数据验证。  
◆ 评估了传感器间距对重力向量估计精度的影响。  
◆ 在半静态场景中实现了倾斜估计中位误差0.87度的结果。  
◆ 与基于IMU的先进方法对比，在高动态场景中性能相近，并在加速度计饱和的特定情况下更优。  
◆ 通过集成到ICP算法中，展示了该方法在机器人系统中的潜在应用价值。</td></tr>
<tr><td>2026-11-14</td><td>Long-Horizon Causal Inertial Odometry in Multistory Buildings<br><a href='http://arxiv.org/pdf/2611.19387'>论文</a></td><td>本文针对多层建筑内电梯/扶梯长时巡航导致步态激励消失、瞬时速度短窗不可观测及垂直位移系统性低估的问题，提出长时因果惯性里程计框架。
◆提出Local-Token Causal Attention（LTCA），将每1 s惯性窗口压缩为1 Hz运动token，并在有界60 s因果缓存中持续保持起始事件建立的运动状态。
◆设计可插拔气压计分支，在线时以局部差分高度观测为垂直通道提供直接高程约束。
◆采用在线/回退成对条件训练，使气压计在训练中正则化两种推理模式共享的表示。
◆构建MSIO九个建筑基准并验证：在线气压下RoNIN/TLIO在Seen/Unseen的ATE-3D为2.83/4.18 m与2.44/5.12 m；禁用气压回退纯惯性为3.24/4.28 m与2.64/5.23 m，仍低于所有原生短窗基线。
◆在公开RoNIN和TLIO基准上进一步验证框架有效性。</td></tr>
<tr><td>2026-11-04</td><td>Reflection-Robust Stereo Visual-Inertial Odometry via Kalman-Filtered Ground-Height Estimation<br><a href='http://arxiv.org/pdf/2611.05938'>论文</a></td><td>本文提出一种面向特征法双目视觉惯性里程计的轻量级反射感知前端，核心是在不抑制全部地面特征的前提下，实时估计地面高度并仅剔除推断三维位置低于该高度的特征候选。
◆ 利用地面区域掩码将验证限制在易反射区域，避免对非反射区域特征的过度干预。
◆ 结合双目高度不确定性与位姿不确定性构造帧级地面高度测量，为高度估计提供可靠观测。
◆ 采用带归一化新息平方门控的标量卡尔曼滤波，获得稳定且能应对实际地面高度变化的高度估计。
◆ 设计不确定性感知的安全裕度，实现选择性剔除地下虚拟特征，在反射抑制与有效特征保留间取得平衡。
真实反射地板室内序列实验表明，该方法在反射主导环境中总体提升轨迹精度，同时保持地面高度估计准确并能从地面高度变化中恢复。</td></tr>
<tr><td>2026-11-02</td><td>A Tightly Coupled Magnetic-Inertial SLAM System for Field Robots<br><a href='http://arxiv.org/pdf/2611.03106'>论文</a></td><td>论文提出MISLAM，一种面向野外机器人的紧耦合磁惯性SLAM系统，仅使用IMU和九磁强计阵列，不依赖外部里程计或平台特定运动假设。
◆ 将惯性导航模型与局部多项式磁场模型结合，用于短时运动估计。
◆ 引入全局高斯过程磁场模型，并通过误差状态卡尔曼滤波进行漂移校正。
◆ 实现磁惯性紧耦合SLAM框架，可在GNSS拒止及视觉、激光退化条件下提供不依赖可见性的定位补充。
◆ 在三个室内手持数据集上验证，总端点闭合误差较磁惯性里程计降低45.7%至78.0%。
在弱光条件下视觉惯性里程计失效后，MISLAM仍能维持跟踪，水平闭合误差为0.332米，但垂直漂移仍是局限。</td></tr>
<tr><td>2026-10-27</td><td>SVIn+: Multi-Modal Framework for Robust Underwater State Estimation using 3D Sonar, Visual-Inertial, Water-Pressure, and DVL<br><a href='http://arxiv.org/pdf/2610.36454'>论文</a> | <a href='https://cmburgul.github.io/projects/svin+/'>代码</a></td><td>本文提出SVIn+，一个面向AUV鲁棒状态估计的多传感器融合框架，集成IMU、相机、水压传感器、DVL与紧凑型3D声纳。
◆ 在开源视觉惯性SLAM系统SVIn基础上，将水压与DVL测量紧耦合引入非线性优化，提升状态估计精度与鲁棒性。
◆ 针对3D声纳提出层次化架构，将KISS-ICP解耦前端输出作为相对位姿因子接入因子图，在利用声学结构信息的同时保持计算效率。
◆ 通过沉船与珊瑚礁现场部署验证了漂移抑制和全局一致性，并公开代码与数据集以促进水下多模态融合研究。</td></tr>
<tr><td>2026-10-04</td><td>GR-LIO: A Local Ground-Aware LiDAR-Inertial Odometry System Using Body-to-Ground Height<br><a href='http://arxiv.org/pdf/2610.05546'>论文</a></td><td>本文提出一种基于滤波的局部地面感知LiDAR-惯性里程计框架，将局部地平面几何显式引入状态估计以提升定位精度与计算效率。
◆ 采用机器人朝向与body-to-ground高度参数化局部地平面，并在滤波状态估计中连续传播该B-G几何模型。
◆ 利用传播的局部地平面实现高效可靠的地面分割，并将地面点通过点到面几何约束融入滤波更新，提升状态估计精度与效率。
◆ 引入平面运动更新，将传播的局部地平面作为额外几何约束，有效抑制垂直漂移并增强估计鲁棒性。
◆ 针对初始未知的B-G高度设计高效初始化策略，并提出在线校准过程持续细化该高度参数。
在多个公开基准和自采真实场景数据集上实验表明，该方法在定位精度和计算效率上均稳定优于代表性LIO方法。</td></tr>
<tr><td>2026-10-03</td><td>Probabilistic Pedestrian Forecasts from a Handheld Phone: World-Frame Heat Maps, Visual-Inertial Height Drift, and Evaluation without Ground Truth<br><a href='http://arxiv.org/pdf/2610.04736'>论文</a></td><td>英文摘要节选：A pedestrian with a phone could be shown where nearby people will be in the next few seconds, if the forecast stays on the ground…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-09-18</td><td>Contact-Constrained Lower-Limb Joint-Offset Calibration for Humanoid Robots<br><a href='http://arxiv.org/pdf/2609.02306'>论文</a></td><td>本文提出一种仅用机载关节编码器和骨盆IMU、在静态双支撑接触下标定人形机器人下肢关节零偏的自包含框架。
◆ 创新点：利用双脚固定时正运动学足间变换应恒定，将12维零偏标定转化为最小化姿态相关离散度的非线性最小二乘。
◆ 创新点：用Hessian特征结构揭示平行俯仰轴旋转耦合及方向残差仅观测俯仰零偏和的可观测性机理，并在A3顺序下以髋roll/yaw激励降低髋pitch耦合、用膝先验锚定弱俯仰链。
◆ 创新点：仿真和实机注入测试验证恢复一致性，足高RMS在A3由4.26降至2.20 mm、A2由8.03降至1.43 mm，并用LiDAR-惯性参考校验俯仰耦合通道。
移除注入俯仰零偏后腿里程计垂直漂移回归LiDAR轨迹。
结果表明少量静态双支撑姿态即可提供接触一致校正，但弱俯仰链中的个体零偏仍依赖先验。</td></tr>
<tr><td>2026-07-14</td><td>Attitude Estimation Using Inertial and Barometric Measurements<br><a href='http://arxiv.org/pdf/2607.13254'>论文</a></td><td>本文针对GNSS拒止和强加速飞行中IMU难以区分重力与惯性加速度、辅助速度传感器可能不可用或退化的问题，提出一种利用气压高度测量提供垂直运动互补信息的姿态估计架构。该方法将气压计信息融入SO(3)上的非线性观测器，以增强姿态估计的准确性和鲁棒性。
◆ 设计确定性Riccati观测器与互补滤波器级联的结构，在一致可观测条件下实现几乎全局渐近稳定，并保持姿态动力学的几何结构。
◆ 提出在SO(3)×R2上演化的非线性观测器，将IMU作为输入、气压计和磁力计作为输出统一建模，在放宽的一致可观测条件下保证局部指数稳定。
作者通过仿真和真实飞行数据验证了所提方法。结果表明，气压计辅助估计是一种轻量、可靠且有效的互补传感方式，适用于最小传感配置，并可替代传统速度测量不可用或退化时的姿态估计方案。</td></tr>
<tr><td>2026-06-12</td><td>ForestBack: Breadcrumb-Based Pedestrian Dead Reckoning for Infrastructure-Free Return Navigation<br><a href='http://arxiv.org/pdf/2606.14421'>论文</a></td><td>本文提出ForestBack，一种无需GPS、Wi-Fi、蓝牙信标或预装基础设施的行人返回导航框架，通过面包屑式PDR记录行走路线并生成反向路径引导。
◆融合加速度步态检测、自适应步长估计、磁力计辅助航向估计、气压高度校正和双向面包屑路径重建，形成基础设施无关的返回导航方法。
◆将用户行走路线编码为可逆的面包屑节点序列，支持反向路径生成与路线保持引导。
◆面向室内避障场景构建包含36次试验、42474个时序样本的数据集，涵盖IMU、磁力计、气压、转向标签、真值轨迹和功耗等数据。
◆实验表明该方法将平均RMSE从1.129米降至0.965米，提升15.76%，终点误差从1.781米降至1.388米，转向事件检测一致性约99.90%。
论文还发布数据集与分析笔记，支持无基础设施PDR返回导航的可复现研究与基准测试。</td></tr>
<tr><td>2026-06-02</td><td>MARIO: Motion-Augmented Real-Time Multi-Sensor Inertial Odometry<br><a href='http://arxiv.org/pdf/2606.02996'>论文</a></td><td>论文提出MARIO，将惯性里程计与人体运动学结合，通过IMU推断的姿态先验为运动跟踪提供物理一致的约束。
◆ 创新性地学习IMU推断的人体姿态先验，并将其嵌入现有惯性里程计架构，以显式建模人体运动动力学并抑制漂移。
◆ 在规模约为先前工作5倍的Nymeria数据集上，该方法将位置漂移最多降低36%，提升了复杂日常活动下的泛化能力。
◆ 提出融合磁力计、气压计和次级IMU等商用AR眼镜轻量传感器的框架，将长期位置漂移最多降低42%，增强鲁棒性与跨运动条件泛化。
总体而言，MARIO统一了人体运动学与多模态轻量传感，为无相机、实时且鲁棒的人体运动跟踪建立了新范式与基准。</td></tr>
<tr><td>2026-05-23</td><td>Elevator-LIO: Robust LiDAR-Inertial Odometry for Multi-Floor Navigation under Elevator-Induced Non-Inertial Motion<br><a href='http://arxiv.org/pdf/2605.24495'>论文</a> | <a href='https://xiaofan4122.github.io/Elevator_LIO_Page/'>代码</a></td><td>本文提出Elevator-LIO，一种面向电梯内非惯性运动、支持机器人跨楼层连续定位的LiDAR-惯性里程计框架。  
◆ 建立解耦状态估计模型，分别建模机器人相对电梯运动与电梯自身运动，并嵌入模式依赖的迭代误差状态卡尔曼滤波，在普通环境退化为传统LIO，在电梯环境实现电梯状态传播与约束更新。  
◆ 设计电梯模式管理器，利用LiDAR测距统计和估计状态检测进梯、出梯事件。  
◆ 在电梯停靠时引入事件触发的零速度与零加速度更新，抑制累计垂直漂移。  
◆ 采用自适应体素降采样策略，在环境尺度显著变化时保持有效点数量稳定。  
在20个真实序列、79次电梯乘坐及Hilti 2022/2023数据集上的实验表明，该方法保持连续定位精度，17个序列终端高度误差低于1 cm，并在标准室内场景中具竞争力。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='滤波一致性与过度自信'>滤波一致性与过度自信</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-03</td><td>Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes<br><a href='http://arxiv.org/pdf/2612.06255'>论文</a></td><td>论文针对弱纹理和几何退化场景中3DGS SLAM相机跟踪不可靠，以及Hessian只反映约束强度而非可靠性、残差相关时易过度自信的问题，提出CR-GS SLAM。
◆构建联合跟踪器，以Gauss-Newton联合优化鲁棒G-ICP残差、地图到帧光度项和恒速运动先验。
◆不直接信任各项Hessian，而用图像块上的cluster-robust sandwich估计器校正信息矩阵，降低相关残差影响方向的置信度。
◆通过配准估计与运动先验间的innovation检验处理全帧共享误差，使各信息源按估计的方向可靠性贡献约束。
在TUM RGB-D和OpenLORIS上，该方法在无结构及自相似环境中降低ATE RMSE，OpenLORIS走廊较GS-ICP SLAM和Spectral GS-SLAM分别最多降69%和21%，ANEES约降2.3倍，并在笔记本GPU上达27 FPS。</td></tr>
<tr><td>2026-10-26</td><td>CoMo3R-SLAM: Collaborative Monocular Dense SLAM with Learned 3D Reconstruction Priors for Outdoor Multi-Agent Systems<br><a href='http://arxiv.org/pdf/2605.30488'>论文</a></td><td>论文提出CoMo3R-SLAM，这是首个针对室外多智能体系统的协作单目密集RGB SLAM系统，解决了传统方法依赖深度传感器以及室外单目SLAM面临尺度歧义与数据关联不可靠的难题。
◆引入学习到的前馈三维重建先验，设计了先验引导的前端，实现单目相机的实时跟踪与局部密集融合。
◆提出基于协调器的密集点图匹配机制，实现了跨智能体的鲁棒验证与闭式Sim(3)规范同步。
◆采用GPU加速的全局光束法平差并结合段级深度优化，从而生成全局一致的度量地图。
该系统无需深度传感器与参数化内参，仅依赖单目RGB即可输出鲁棒约束，在多数据集上精度超越或媲美最先进的RGB-D方法，且能以8FPS实现在线运行。</td></tr>
<tr><td>2026-10-16</td><td>F-LIVO: A Feature-Level Geometric Measurement Framework for LiDAR-Inertial-Visual Odometry<br><a href='http://arxiv.org/pdf/2610.23595'>论文</a></td><td>本文提出F-LIVO，一种基于滤波的LiDAR-惯性-视觉里程计框架，通过视觉点与LiDAR平面间的特征级点到面约束耦合视觉惯性子系统和激光惯性子系统。
◆ 采用特征级点到面约束实现跨模态耦合，避免持续附着稠密光度块或外观属性所带来的存储、关联与更新开销。
◆ 在视觉三角化较弱时，利用局部平面拟合和射线-平面相交从LiDAR地图恢复视觉特征深度，以保持跨模态耦合。
◆ 在LiDAR更新中依据局部平面可靠性自适应缩放点到面残差协方差，减少病态表面上的过自信更新。
该方法依赖稀疏几何特征而非持续维护的稠密光度地图属性，从而保持紧凑的地图表示。
实验表明其在多个公开数据集上具有有竞争力且随序列变化的精度，在退化场景中保持连续估计和较低累计端到端漂移，并在评估资源配置下取得最低平均与峰值CPU占用、最低峰值RSS和最低RSS增长率。</td></tr>
<tr><td>2026-09-22</td><td>You Should Be Properly Scoring Your Odometry<br><a href='http://arxiv.org/pdf/2609.25900'>论文</a></td><td>英文摘要节选：When we evaluate the performance of our odometry, it is common practice to score the estimated track against a ground truth. Unfortunately, scoring uses point…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-09-20</td><td>PRIMO: Prior-Informed Odometry from Human-Motion Tracking for Humanoid Robots<br><a href='http://arxiv.org/pdf/2609.23610'>论文</a> | <a href='https://github.com/Agibot-Spatial-Intelligence/PRIMO'>代码</a></td><td>英文摘要节选：Simulation-trained humanoid proprioceptive odometry faces two transfer challenges: training trajectories generated by specific robot control policies intended for deployment cover only a limited range of…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-09-16</td><td>CAR-EnKF: A Covariance-Adaptive and Recalibrated Ensemble Kalman Filter Framework<br><a href='http://arxiv.org/pdf/2604.17343'>论文</a> | <a href='https://github.com/Shida-Jiang/CAR-EnKF-A-Covariance-Adaptive-and-Recalibrated-Ensemble-Kalman-Filter-Framework}'>代码</a></td><td>英文摘要节选：The ensemble Kalman filter (EnKF) is widely used for nonlinear and high-dimensional state estimation because it replaces explicit covariance propagation with ensemble statistics. However, conventional…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-08-30</td><td>VeloBins: Learning Velocity and Its Uncertainty via Bins and Error-Conditioned Gaussian Labels for Aerial Inertial Odometry<br><a href='http://arxiv.org/pdf/2608.29720'>论文</a></td><td>英文摘要节选：Inertial odometry (IO) is critical for aerial robots, where aggressive maneuvers and poor lighting degrade visual sensors. Recent learning-based IO methods improve traditional integration-based approaches…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-08-30</td><td>A Sliding Window Filter on the Galilean Group for Consistent Aided Inertial Navigation with Unknown Measurement Delays<br><a href='http://arxiv.org/pdf/2608.29514'>论文</a></td><td>英文摘要节选：We study aided inertial navigation when the aiding sensor measurements are subject to an unknown constant delay. The goal is to estimate the delay and…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-08-11</td><td>When Your State Estimator Has Lost The Plot: Detecting Estimator Failures Via Spectral Analysis<br><a href='http://arxiv.org/pdf/2608.10623'>论文</a></td><td>英文摘要节选：Reliable onboard state estimation is essential for safe robotic operation, yet unmodeled disturbances, such as sensor aliasing or out-of-distribution noise, still cause estimators to degrade…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-07-10</td><td>Iterated Invariant EKF for 3D Landmark-Aided Inertial Navigation<br><a href='http://arxiv.org/pdf/2607.00145'>论文</a></td><td>英文摘要节选：Inertial navigation systems aided by three-dimensional landmark measurements constitute a fundamental problem in robotic perception and state estimation. Classical SO(3)-based Extended Kalman Filter (SO(3)-EKF) approaches…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-06-17</td><td>Observability and Consistency Analysis for Visual-Inertial Navigation with Anchored Feature Parameterizations<br><a href='http://arxiv.org/pdf/2606.19307'>论文</a></td><td>英文摘要节选：This paper presents an analysis of the observability and consistency properties of filtering-based visual-inertial navigation systems (VINS) that utilize anchored feature representations. The unobservable subspace…...[摘要不完整，待更新]</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='vln'>VLN</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>Adaptive Fast-Slow UAV Navigation with Scene Complexity Awareness<br><a href='http://arxiv.org/pdf/2612.16456'>论文</a></td><td>英文摘要节选：Recent Unmanned Aerial Vehicle (UAV) Vision-Language Navigation (VLN) methods increasingly rely on complex Vision-Language Model (VLM) reasoning pipelines to improve navigation reliability. However, not every…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>Height-Aware World Modeling for Continuous Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.13264'>论文</a></td><td>英文摘要节选：Vision-and-Language Navigation in Continuous Environments (VLN-CE) requires embodied agents to follow language instructions by executing low-level actions in continuous 3D spaces. Despite substantial progress, existing…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.13021'>论文</a></td><td>英文摘要节选：Large vision-language models (VLMs) have shown promising capabilities in scene understanding, enhancing the explainability of driving behaviors and interactivity with users. Existing methods primarily fine-tune…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>AeroWAM: Progress-Aware World Action Model for Long-Horizon Aerial Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.12981'>论文</a></td><td>英文摘要节选：Aerial vision-language navigation opens new opportunities for greater UAV autonomy. However, existing methods focus largely on short-horizon instructions in open spaces and perform poorly on…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-07</td><td>STEMFly: Enhancing UAV Vision-Language Navigation via Sensor Grounding, Temporal Diversity and Episodic Memory<br><a href='http://arxiv.org/pdf/2612.11683'>论文</a></td><td>英文摘要节选：Despite rapid progress in indoor vision-and-language navigation (VLN), its aerial counterpart remains more challenging and underexplored. Unmanned aerial vehicles (UAVs) must interpret free-form instructions and…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-07</td><td>GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.11564'>论文</a></td><td>英文摘要节选：Vision-Language-Action (VLA) models for goal-conditioned navigation rely heavily on robot demonstrations, which are costly to collect and provide limited coverage of dense clutter. In-the-wild egocentric…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-06</td><td>NeuroSafeNav: Scene-Adaptive Neuro-Symbolic Navigation with Cascade Caching and Spatial Memory<br><a href='http://arxiv.org/pdf/2612.10030'>论文</a></td><td>英文摘要节选：Safe navigation is essential for robots to perform real-world tasks while mitigating risks posed by environmental hazards. Vision--language--action (VLA) models enable language-guided navigation, and recent…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-06</td><td>HumanWay: Human-Centric Social Reasoning and Trajectory-Guided Planning for Zero-Shot Vision-and-Language Navigation in Dynamic Multi-Human Environments<br><a href='http://arxiv.org/pdf/2612.09913'>论文</a></td><td>英文摘要节选：Vision-and-Language Navigation (VLN) typically assumes approximately static environments, whereas humans in real indoor scenes may act both as dynamic obstacles and task-relevant targets specified by…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-06</td><td>AeroPilot: Unifying Aerial Vision-Language Navigation through Skill Composition<br><a href='http://arxiv.org/pdf/2612.09613'>论文</a> | <a href='https://lz6years.github.io/AeroPilot-Docs/'>代码</a></td><td>英文摘要节选：Aerial Vision-Language Navigation (AVLN) requires unmanned aerial vehicles (UAVs) to understand natural-language instructions and interact with their environments to complete navigation tasks. Existing methods often…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-05</td><td>TRACE-J: Task-State Revision with Action-Conditioned Experience for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.08977'>论文</a></td><td>英文摘要节选：Vision-and-language navigation (VLN) requires agents to follow language instructions in unknown environments using partial visual observations. Recent VLM-based VLN approaches typically annotate candidate waypoints on…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-05</td><td>LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.08956'>论文</a> | <a href='https://yangning-k.github.io/LoopVLN/'>代码</a></td><td>英文摘要节选：Recent agentic vision-and-language navigation (VLN) methods improve the flexibility of conventional VLN by invoking general-purpose foundation models to interpret observations, select actions, and revise routes.…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-04</td><td>Which Errors Change the Stop? Exact Stopping Diagnostics for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.07064'>论文</a></td><td>英文摘要节选：When should a robot executing a natural-language route instruction stop, and which errors change that decision? We audit the stop on fixed trajectories with a…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-04</td><td>How Far Can We Compress? On the Limits of KV Caching for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.06975'>论文</a></td><td>英文摘要节选：Compressing the visual key-value (KV) cache of vision-and-language navigation (VLN) agents involves two decisions: which entries to retain and at what precision to store them.…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-03</td><td>World as Interface: Unlocking Frontier Agents for Embodied Navigation through Interactive 3D Worlds<br><a href='http://arxiv.org/pdf/2612.05553'>论文</a></td><td>英文摘要节选：What if an embodied agent could inspect the world it has explored, rather than reconstructing its layout mentally from scattered observations? We investigate this possibility…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-03</td><td>NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.05398'>论文</a></td><td>NavBrain-VLN提出面向连续室内环境的视觉语言导航系统，将训练期自进化学习与决策时可选协作推理相结合。
◆ 采用难度引导监督学习、策略执行纠错和路线感知在线强化学习，形成自进化训练流程。
◆ 构建含970,209条指令条件决策样本的多源语料，覆盖HM3D、MP3D、R2R、RxR和ScaleVLN。
◆ 推理时导航策略默认执行，并可请求冻结通用VLM验证缓存提案或进行最多三个高层像素目标决策的有界修正。
◆ 在R2R-CE val-unseen达79.3%/82.5%，RxR-CE达83.8%/87.7%，并展示仅仿真训练后离线机载单前视策略30次试验26次成功。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='空间智能'>空间智能</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding<br><a href='http://arxiv.org/pdf/2612.17323'>论文</a> | <a href='https://insait-institute.github.io/EvidenceThinker/'>代码</a></td><td>英文摘要节选：Video spatial reasoning requires models to integrate visual information across frames to understand spatial relationships. Models trained with final-answer-only supervision can exploit biases in the…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-10</td><td>SOPAN: Turning Scene Understanding into Aerial Object Navigation<br><a href='http://arxiv.org/pdf/2612.16723'>论文</a></td><td>英文摘要节选：Aerial object-goal navigation requires an unmanned aerial vehicle (UAV) to find and reach a language-described target in an unfamiliar environment. Existing approaches use semantic maps,…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-10</td><td>Do VLMs See Space Beyond Their Own Viewpoint?<br><a href='http://arxiv.org/pdf/2612.16701'>论文</a></td><td>英文摘要节选：Spatial reasoning requires not only understanding relations between objects but also making judgments relative to a specific frame of reference. Existing benchmarks for vision-language models…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-10</td><td>Robust 3D Spatial Reasoning under Point-Cloud Degradation: From Diagnosis to Geometry-Anchored Visual Token Restoration<br><a href='http://arxiv.org/pdf/2612.16572'>论文</a></td><td>英文摘要节选：Real-world point clouds are often noisy or sparse, as well as incomplete, which can distort the object positions and geometric relations required for spatial reasoning.…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-10</td><td>OmniSG: Omni-modal Scene Graph Parser<br><a href='http://arxiv.org/pdf/2612.16466'>论文</a> | <a href='https://github.com/scene-graph/OmniSG'>代码</a></td><td>英文摘要节选：Scene graphs represent a scene as object instances and their relations. Existing parsers are trained for a single modality on a fixed vocabulary, and asking…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>Adaptive Spatial Reasoning with Evolving Visual Expert Selection<br><a href='http://arxiv.org/pdf/2612.15172'>论文</a></td><td>英文摘要节选：Geometric priors from pretrained 3D reconstruction models have become a common way to improve 3D spatial understanding {and reasoning} in multimodal large language models (MLLMs).…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>Latent Geometry Compression for Spatially Intelligent Multimodal LLMs<br><a href='http://arxiv.org/pdf/2612.15037'>论文</a></td><td>英文摘要节选：Spatial intelligence remains a key weakness of Multimodal Large Language Models (MLLMs). Current solutions either couple the MLLM with a heavy 3D foundation model at…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>Loom: Leveraging In-situ Smart Speakers for Scalable Neural Floorplan Inference<br><a href='http://arxiv.org/pdf/2612.14390'>论文</a></td><td>英文摘要节选：Accurate indoor floorplans are foundational for emerging smart home applications. Yet, acquiring this geometry typically relies on intrusive dedicated hardware or active crowdsourced scanning, rendering…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>Follow the BEEP: Belief over Entities for Embodied Spatial Perception<br><a href='http://arxiv.org/pdf/2612.14252'>论文</a></td><td>英文摘要节选：We introduce BEEP (Belief over Entities for Embodied Spatial Perception), a spatial model that predicts the state of a scene as a belief over its…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>GeoCompass: A Camera-Aware Geometric VLM for Spatial Perception and Reasoning<br><a href='http://arxiv.org/pdf/2612.13697'>论文</a></td><td>英文摘要节选：An image records a projection of a three-dimensional scene, so the apparent positions and sizes of objects depend jointly on scene structure and camera configuration.…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>OASIS: Multi-Modal Oblique-to-Aerial Synthesis via Latent Spatial Priors in VLMs<br><a href='http://arxiv.org/pdf/2612.13200'>论文</a></td><td>英文摘要节选：Oblique-to-aerial synthesis aims to infer top-down scene observations from oblique-view imagery, providing valuable geometric and semantic cues for urban understanding and 3D reconstruction. However, existing…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>HS-CVR: Test-Time Scaling with World Models for Spatial Reasoning<br><a href='http://arxiv.org/pdf/2612.13006'>论文</a></td><td>英文摘要节选：Vision-language models (VLMs) have enhanced spatial reasoning by leveraging world models to synthesize novel views. However, existing methods still face challenges in determining what to…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>PreFlight: Agent Review and Inference-Time Guidance for Frozen Vision-Language-Action Policies<br><a href='http://arxiv.org/pdf/2612.12919'>论文</a></td><td>英文摘要节选：Vision-language-action (VLA) policies provide reusable motor skills, yet local spatial choices---specifically where to initiate an approach and when to terminate corrective motions---often govern manipulation success.…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>Journey Dataset: Connecting Scenes and Motion Along a 400km Walk<br><a href='http://arxiv.org/pdf/2612.12714'>论文</a></td><td>论文提出Journey数据集，面向移动观察者的空间智能，旨在同时满足场景与运动多样性、长时空覆盖和时空对齐三项关键需求。
◆ 构建了据称首个大规模行人数据集，将自我中心视频与同步采集的360度全景配对，覆盖103小时视频、3.7万张高分辨率全景和430公里GPS轨迹。
◆ 采用低成本轻量采集装备，在单一多样路线上覆盖城市与自然、道路与非道路环境，支持泛化与长程学习测试。
◆ 设计处理管线，通过专门的时间同步和空间配准对齐多传感器数据流。
◆ 在世界模型、SLAM评估和地理定位评估中验证价值，可生成真实地点长未见轨迹视频、评估长时与地形相关SLAM性能，并暴露及缓解道路和城市偏差。
◆ 将发布匿名化数据与代码，推动移动观察者空间智能研究。</td></tr>
<tr><td>2026-12-07</td><td>PhysQuant: A Study of Quantitative Physical Understanding, Control, and Planning in Vision-Language-Action Models<br><a href='http://arxiv.org/pdf/2612.11964'>论文</a></td><td>英文摘要节选：Quantitative physical understanding refers to a model&#x27;s ability to perceive and reason about measurable properties of the physical world, such as object dimensions, spatial distances,…...[摘要不完整，待更新]</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='archive'>归档</h2>

> [点击查看所有历史论文归档](./docs/archive.md)


<h2>GitHub 实验室仓库监控</h2>

<h3>HKU-MARS (港大火星实验室)</h3>

<div class="table-container">
<table>
<thead><tr><th>项目</th><th>Stars</th><th>简介</th></tr></thead>
<tbody>
<tr><td><a href='https://github.com/hku-mars/FAST_LIO'>FAST_LIO</a></td><td>5468</td><td>A computationally efficient and robust LiDAR-inert</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO2'>FAST-LIVO2</a></td><td>4965</td><td>FAST-LIVO2: Fast, Direct LiDAR-Inertial-Visual Odo</td></tr>
<tr><td><a href='https://github.com/hku-mars/r3live'>r3live</a></td><td>2501</td><td>A Robust, Real-time, RGB-colored, LiDAR-Inertial-V</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO'>FAST-LIVO</a></td><td>1669</td><td>A Fast and Tightly-coupled Sparse-Direct LiDAR-Ine</td></tr>
<tr><td><a href='https://github.com/hku-mars/loam_livox'>loam_livox</a></td><td>1633</td><td>A robust LiDAR Odometry and Mapping (LOAM) package</td></tr>
<tr><td><a href='https://github.com/hku-mars/LiDAR_IMU_Init'>LiDAR_IMU_Init</a></td><td>1556</td><td>[IROS2022] Robust Real-time LiDAR-inertial Initial</td></tr>
<tr><td><a href='https://github.com/hku-mars/Point-LIO'>Point-LIO</a></td><td>1403</td><td>Point-LIO</td></tr>
<tr><td><a href='https://github.com/hku-mars/livox_camera_calib'>livox_camera_calib</a></td><td>1328</td><td>This repository is used for automatic calibration </td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-Calib'>FAST-Calib</a></td><td>1165</td><td>A Handy Extrinsic Calibration Tool for LiDAR-camer</td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER'>SUPER</a></td><td>1142</td><td>SUPER</td></tr>
<tr><td><a href='https://github.com/hku-mars/BALM'>BALM</a></td><td>962</td><td>An efficient and consistent bundle adjustment for </td></tr>
<tr><td><a href='https://github.com/hku-mars/ikd-Tree'>ikd-Tree</a></td><td>822</td><td>This repository provides implementation of an incr</td></tr>
<tr><td><a href='https://github.com/hku-mars/r2live'>r2live</a></td><td>789</td><td>R2LIVE: A Robust, Real-time, LiDAR-Inertial-Visual</td></tr>
<tr><td><a href='https://github.com/hku-mars/STD'>STD</a></td><td>753</td><td>A 3D point cloud descriptor for place recognition</td></tr>
<tr><td><a href='https://github.com/hku-mars/ImMesh'>ImMesh</a></td><td>750</td><td>ImMesh: An Immediate LiDAR Localization and Meshin</td></tr>
<tr><td><a href='https://github.com/hku-mars/VoxelMap'>VoxelMap</a></td><td>739</td><td>一种高效的概率自适应体素映射方法，用于激光雷达里程计，提升定位精度和效率。</td></tr>
<tr><td><a href='https://github.com/hku-mars/Voxel-SLAM'>Voxel-SLAM</a></td><td>713</td><td>Voxel-SLAM</td></tr>
<tr><td><a href='https://github.com/hku-mars/M-detector'>M-detector</a></td><td>685</td><td>M-detector</td></tr>
<tr><td><a href='https://github.com/hku-mars/mlcc'>mlcc</a></td><td>644</td><td>Fast and Accurate Extrinsic Calibration for Multip</td></tr>
<tr><td><a href='https://github.com/hku-mars/ROG-Map'>ROG-Map</a></td><td>643</td><td>ROG-Map</td></tr>
<tr><td><a href='https://github.com/hku-mars/HBA'>HBA</a></td><td>631</td><td>[RAL 2023] A globally consistent LiDAR map optimiz</td></tr>
<tr><td><a href='https://github.com/hku-mars/MARSIM'>MARSIM</a></td><td>603</td><td>MARSIM是一款轻量级、点云逼真的LiDAR无人机模拟器。</td></tr>
<tr><td><a href='https://github.com/hku-mars/IKFoM'>IKFoM</a></td><td>574</td><td>A computationally efficient and convenient toolkit</td></tr>
<tr><td><a href='https://github.com/hku-mars/GS-SDF'>GS-SDF</a></td><td>552</td><td>[IROS 2025] LiDAR-Augmented Gaussian Splatting and</td></tr>
<tr><td><a href='https://github.com/hku-mars/LTAOM'>LTAOM</a></td><td>519</td><td>LTAOM</td></tr>
<tr><td><a href='https://github.com/hku-mars/LIV_handhold_2'>LIV_handhold_2</a></td><td>497</td><td>LIV-Eye: A Low-Cost LiDAR-Inertial-Visual Fusion 3</td></tr>
<tr><td><a href='https://github.com/hku-mars/Swarm-LIO2'>Swarm-LIO2</a></td><td>476</td><td>[T-RO 24] Swarm-LIO2: Decentralized, Efficient LiD</td></tr>
<tr><td><a href='https://github.com/hku-mars/btc_descriptor'>btc_descriptor</a></td><td>381</td><td>btc_descriptor</td></tr>
<tr><td><a href='https://github.com/hku-mars/D-Map'>D-Map</a></td><td>351</td><td>D-Map provides an efficient occupancy mapping appr</td></tr>
<tr><td><a href='https://github.com/hku-mars/UMI-3D'>UMI-3D</a></td><td>283</td><td>UMI-3D SLAM and Data Processing Pipeline: https://</td></tr>
<tr><td><a href='https://github.com/hku-mars/M2Mapping'>M2Mapping</a></td><td>275</td><td>[ICRA 2025] Neural Surface Reconstruction and Rend</td></tr>
<tr><td><a href='https://github.com/hku-mars/DALIO'>DALIO</a></td><td>262</td><td>Degeneracy-Aware, Efficient LiDAR-Inertial Odometr</td></tr>
<tr><td><a href='https://github.com/hku-mars/IPC'>IPC</a></td><td>259</td><td>Integrated Planning and Control for Quadrotor Navi</td></tr>
<tr><td><a href='https://github.com/hku-mars/SLAM-HKU-MaRS-LAB'>SLAM-HKU-MaRS-LAB</a></td><td>246</td><td>In this repository, we present our research works </td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER-Hardware'>SUPER-Hardware</a></td><td>236</td><td>SUPER-Hardware</td></tr>
<tr><td><a href='https://github.com/hku-mars/BDM'>BDM</a></td><td>233</td><td>Memory-Efficient Boundary Map for Large-Scale Occu</td></tr>
<tr><td><a href='https://github.com/hku-mars/dyn_small_obs_avoidance'>dyn_small_obs_avoidance</a></td><td>231</td><td>dyn_small_obs_avoidance</td></tr>
<tr><td><a href='https://github.com/hku-mars/decentralized_loam'>decentralized_loam</a></td><td>223</td><td>decentralized_loam</td></tr>
<tr><td><a href='https://github.com/hku-mars/LAMM'>LAMM</a></td><td>218</td><td>LAMM</td></tr>
<tr><td><a href='https://github.com/hku-mars/iBTC'>iBTC</a></td><td>157</td><td>iBTC</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO-RS'>FAST-LIVO-RS</a></td><td>156</td><td>FAST-LIVO-RS 是一种考虑卷帘快门效应的激光雷达-惯性-视觉里程计系统。</td></tr>
<tr><td><a href='https://github.com/hku-mars/PULSAR'>PULSAR</a></td><td>149</td><td>PULSAR</td></tr>
<tr><td><a href='https://github.com/hku-mars/LiDAR-UAV-Autonomy'>LiDAR-UAV-Autonomy</a></td><td>123</td><td>LiDAR-UAV-Autonomy</td></tr>
</tbody>
</table>
</div>

<h3>ETH-ASL (苏黎世自主系统实验室)</h3>

<div class="table-container">
<table>
<thead><tr><th>项目</th><th>Stars</th><th>简介</th></tr></thead>
<tbody>
<tr><td><a href='https://github.com/ethz-asl/maplab'>maplab</a></td><td>2898</td><td>A Modular and Multi-Modal Mapping Framework</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxblox'>voxblox</a></td><td>1694</td><td>A library for flexible voxel-based mapping, mainly</td></tr>
<tr><td><a href='https://github.com/ethz-asl/okvis'>okvis</a></td><td>1377</td><td>OKVIS: Open Keyframe-based Visual-Inertial SLAM.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/segmap'>segmap</a></td><td>1096</td><td>A map representation based on 3D segments </td></tr>
<tr><td><a href='https://github.com/ethz-asl/lidar_align'>lidar_align</a></td><td>1068</td><td>A simple method for finding the extrinsic calibrat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hfnet'>hfnet</a></td><td>890</td><td>From Coarse to Fine: Robust Hierarchical Localizat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_active_3d_planning'>mav_active_3d_planning</a></td><td>716</td><td>Modular framework for online informative path plan</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_trajectory_generation'>mav_trajectory_generation</a></td><td>675</td><td>Polynomial trajectory generation and optimization,</td></tr>
<tr><td><a href='https://github.com/ethz-asl/polygon_coverage_planning'>polygon_coverage_planning</a></td><td>671</td><td>Coverage planning in general polygons with holes.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/dynablox'>dynablox</a></td><td>625</td><td>Real-time detection of diverse dynamic objects in </td></tr>
<tr><td><a href='https://github.com/ethz-asl/aerial_mapper'>aerial_mapper</a></td><td>624</td><td>Real-time Dense Point Cloud, Digital Surface Map (</td></tr>
<tr><td><a href='https://github.com/ethz-asl/wavemap'>wavemap</a></td><td>585</td><td>Fast, efficient and accurate multi-resolution, mul</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_voxblox_planning'>mav_voxblox_planning</a></td><td>579</td><td>MAV planning tools using voxblox as the map repres</td></tr>
<tr><td><a href='https://github.com/ethz-asl/robust_point_cloud_registration'>robust_point_cloud_registration</a></td><td>571</td><td>Robust Point Cloud Registration Using Iterative Pr</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxgraph'>voxgraph</a></td><td>557</td><td>Voxblox-based Pose graph optimization</td></tr>
<tr><td><a href='https://github.com/ethz-asl/COIN-LIO'>COIN-LIO</a></td><td>528</td><td>🪙 COIN-LIO: Complementary Intensity-Augmented LiDA</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hand_eye_calibration'>hand_eye_calibration</a></td><td>520</td><td>Python tools to perform time-synchronization and h</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxblox-plusplus'>voxblox-plusplus</a></td><td>466</td><td>A volumetric object-level semantic mapping framewo</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_control_rw'>mav_control_rw</a></td><td>460</td><td>Control strategies for rotary wing Micro Aerial Ve</td></tr>
<tr><td><a href='https://github.com/ethz-asl/nbvplanner'>nbvplanner</a></td><td>456</td><td>A real-time capable exploration and inspection pat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/BIEVR-LIO'>BIEVR-LIO</a></td><td>380</td><td>[RSS 2026] 🦫 BIEVR-LIO: Robust LiDAR-Inertial Odom</td></tr>
<tr><td><a href='https://github.com/ethz-asl/panoptic_mapping'>panoptic_mapping</a></td><td>334</td><td>A flexible submap-based framework towards spatio-t</td></tr>
<tr><td><a href='https://github.com/ethz-asl/vgn'>vgn</a></td><td>312</td><td>Real-time 6 DOF grasp detection in clutter.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/okvis_ros'>okvis_ros</a></td><td>307</td><td>OKVIS: Open Keyframe-based Visual-Inertial SLAM (R</td></tr>
<tr><td><a href='https://github.com/ethz-asl/versavis'>versavis</a></td><td>295</td><td>An Open Versatile Multi-Camera Visual-Inertial Sen</td></tr>
<tr><td><a href='https://github.com/ethz-asl/image_undistort'>image_undistort</a></td><td>278</td><td>A compact package for undistorting images directly</td></tr>
<tr><td><a href='https://github.com/ethz-asl/kitti_to_rosbag'>kitti_to_rosbag</a></td><td>259</td><td>Dataset tools for working with the KITTI dataset r</td></tr>
<tr><td><a href='https://github.com/ethz-asl/laser_slam'>laser_slam</a></td><td>246</td><td>This package provides an end-to-end system to lase</td></tr>
<tr><td><a href='https://github.com/ethz-asl/glocal_exploration'>glocal_exploration</a></td><td>224</td><td>Efficient local and global exploration on submap c</td></tr>
<tr><td><a href='https://github.com/ethz-asl/cblox'>cblox</a></td><td>209</td><td>Voxblox-based submapping</td></tr>
<tr><td><a href='https://github.com/ethz-asl/tsdf-plusplus'>tsdf-plusplus</a></td><td>208</td><td>TSDF++: A Multi-Object Formulation for Dynamic Obj</td></tr>
<tr><td><a href='https://github.com/ethz-asl/aslam_cv2'>aslam_cv2</a></td><td>203</td><td>aslam_cv2</td></tr>
<tr><td><a href='https://github.com/ethz-asl/terrain-navigation'>terrain-navigation</a></td><td>188</td><td>Implementation for safe low altitude navigation in</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hierarchical_loc'>hierarchical_loc</a></td><td>185</td><td>Deep image retrieval for efficient 6-DoF localizat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/odom_predictor'>odom_predictor</a></td><td>177</td><td>Integrates an IMU to predict future odometry readi</td></tr>
<tr><td><a href='https://github.com/ethz-asl/orb_slam_2_ros'>orb_slam_2_ros</a></td><td>175</td><td>ROS interface for ORBSLAM2!!</td></tr>
<tr><td><a href='https://github.com/ethz-asl/grid_map_geo'>grid_map_geo</a></td><td>171</td><td>Geolocalization for grid map using GDAL. </td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_dji_ros_interface'>mav_dji_ros_interface</a></td><td>168</td><td>Interface of DJI autopilot based on its OSDK (3.2)</td></tr>
<tr><td><a href='https://github.com/ethz-asl/lidar_undistortion'>lidar_undistortion</a></td><td>160</td><td>Catkin package that provides lidar motion undistor</td></tr>
<tr><td><a href='https://github.com/ethz-asl/rio'>rio</a></td><td>158</td><td>Graph-based, sparse radar-inertial odometry estima</td></tr>
<tr><td><a href='https://github.com/ethz-asl/sl_sensor'>sl_sensor</a></td><td>144</td><td>基于ROS的开源结构光传感器，实现实时高精度测量，适用于建筑机器人领域。</td></tr>
<tr><td><a href='https://github.com/ethz-asl/depth_segmentation'>depth_segmentation</a></td><td>139</td><td>A collection of segmentation methods working on de</td></tr>
<tr><td><a href='https://github.com/ethz-asl/data-driven-dynamics'>data-driven-dynamics</a></td><td>135</td><td>Data Driven Dynamics Modeling for Aerial Vehicles</td></tr>
<tr><td><a href='https://github.com/ethz-asl/neuralblox'>neuralblox</a></td><td>133</td><td>Real-time Neural Representation Fusion for Robust </td></tr>
<tr><td><a href='https://github.com/ethz-asl/phaser'>phaser</a></td><td>132</td><td>A robust pointcloud registration pipeline based on</td></tr>
<tr><td><a href='https://github.com/ethz-asl/ssc_exploration'>ssc_exploration</a></td><td>112</td><td>Incremental 3D Scene Completion for Safe and Effic</td></tr>
<tr><td><a href='https://github.com/ethz-asl/active_grasp'>active_grasp</a></td><td>112</td><td>Closed-loop next-best view planning for grasp dete</td></tr>
<tr><td><a href='https://github.com/ethz-asl/waypoint_navigator'>waypoint_navigator</a></td><td>108</td><td>Stand-alone waypoint navigator</td></tr>
<tr><td><a href='https://github.com/ethz-asl/waverider'>waverider</a></td><td>108</td><td>RMPs on multi-resolution occupancy maps for effici</td></tr>
<tr><td><a href='https://github.com/ethz-asl/navrep'>navrep</a></td><td>107</td><td>navrep</td></tr>
<tr><td><a href='https://github.com/ethz-asl/reinmav-gym'>reinmav-gym</a></td><td>106</td><td>Reinforcement Learning framework for MAVs using th</td></tr>
<tr><td><a href='https://github.com/ethz-asl/unreal_airsim'>unreal_airsim</a></td><td>105</td><td>Simulation interface to Unreal Engine 4 based on t</td></tr>
<tr><td><a href='https://github.com/ethz-asl/eth_supermegabot'>eth_supermegabot</a></td><td>102</td><td>Instructions for ETH center for robotics summer sc</td></tr>
<tr><td><a href='https://github.com/ethz-asl/3d_vsg'>3d_vsg</a></td><td>102</td><td>3D可变场景图，用于长期语义场景变化预测。</td></tr>
</tbody>
</table>
</div>

---
> 本列表自动生成 | [反馈问题](https://github.com/your-repo/issues)
> 更新于: 2026.12.12
