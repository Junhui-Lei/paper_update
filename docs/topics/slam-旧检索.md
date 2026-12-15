# SLAM · 旧检索

[← 全部分组](../archive.md) · 共 **377** 篇

<details>
<summary><strong>展开本组摘要</strong> · 377 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17096">Quantised GBP: Information Theoretic Compression For Multi-Robot Communication</a><p>论文针对高斯置信传播中连续消息高度相关导致通信冗余的问题，提出一种仅依赖本地信息的在线量化方案。其核心贡献是在多机器人GBP通信中实现高效压缩，并在几乎不损失精度的前提下显著减少传输比特。<br>
◆利用预测分布对下一条消息进行建模，使发送比特能够逐步细化消息预测。<br>
◆引入参数白化技术，降低消息参数间的相关性，提高量化效率。<br>
◆设计比特分配与逐比特渐进细化机制，实现对量化误差的细粒度控制。<br>
在合成多机器人定位问题和公开二维位姿图优化数据集上，该方法相对标准GBP减少98%的传输比特，且精度损失很小。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14392">SCALE: Correcting Scale Drift with Contamination-Agnostic Loop Closure in Geometric Foundation-Model SLAM</a><p>本文针对几何基础模型SLAM中的尺度漂移，指出现有闭环方法因拒绝不可信闭环而在大范围重复环境中易失效，并发现假闭环存在尺度-位姿不对称性。基于该不对称性，作者提出免训练的SCALE框架：先对所有闭环候选闭式校正尺度漂移，再将污染偏差限制在有界范围。随后SCALE仅用与校正尺度一致的候选进行位姿图校正，从而在不预先过滤假闭环的情况下同时修复尺度和位姿。<br>
◆ 揭示并利用假闭环的尺度-位姿不对称性，将尺度校正与位姿校正解耦。<br>
◆ 提出对全部闭环候选的闭式尺度漂移校正，无需训练且具有有界污染偏差。<br>
◆ 设计尺度一致性候选筛选与位姿图优化机制，在七个基准上取得最先进精度并唯一完成全部77个序列。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14377">MobileRUA: An Agent Framework for Household Mobile Manipulation</a><p>MobileRUA面向家庭移动操作中跨房间搜索与双臂操作交替的问题，提出通用机器人使用智能体框架，缓解第一视角可达性受限、推理慢难高频控制和局部视野缺失房间上下文三大障碍。<br>
◆将单臂可达性掩码投影到头部视角，辅助站位与操作臂选择，并在线构建TSDF地图增强空间提示。<br>
◆结合离线语言先验与目标级、运动级两层原语，在减少M-LLM查询的同时保留底层控制能力。<br>
◆无需逐任务训练或路由，即可统一驱动搜索与操作循环。<br>
在BEHAVIOR-1K的100项任务上，MobileRUA（GPT-6.2-sol）取得0.5485 Q-score和42.00%成功率，超过RoboHarness V2的0.4572和26.00%。<br>
在RobotAgentBench的37项任务上取得70.5五维平均分，超过Codex/Astra 6.2的62.3。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.09386">EgoMax3D: Evidence-Guided Correction of High-Uncertainty Joints for Egocentric Full-Body 3D Reconstruction</a><p>EgoMax3D面向头戴多视角鱼眼相机的第一视角全身三维重建，旨在解决严重自遮挡、强透视缩短及罕见姿态欠表示等难题。<br>
◆提出由粗到细的纠错框架，先回归全身姿态、姿态类别和逐关节不确定性，再集中修正高不确定性关节。<br>
◆设计姿态感知重采样以强化罕见姿态学习，并利用流匹配先验和二维关节检测、SLAM重力对齐地面进行证据引导重采样，同时用保持项保护已准确部分。<br>
◆构建MaxFullBody真实第一视角数据集，含289万帧、两类头戴设备、十类姿态标签、动捕SMPL-X真值及零地面SLAM。<br>
实验表明该方法在MaxFullBody多指标上稳定优于现有方法，并在EMHI上验证了设计有效性。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.14077">Tartan*: Scaling Multimodal Perception with 100h of Radar, Thermal, and Event Data</a><p>本文提出Tartan*，一个109小时的多模态感知数据集，旨在推动毫米波雷达、热成像和事件相机等未充分探索传感器的大规模数据扩展研究。<br>
◆首次将激光雷达、双目RGB、原始时域毫米波雷达、双目热成像和双目事件相机联合采集，填补了多模态组合空白。<br>
◆采用紧凑轻量手持系统，覆盖室内、室外和越野环境及昼夜条件，包括车辆和机器人难以进入的空间。<br>
◆为三种相机模态均提供立体图像对，并实现传感器间硬件时间同步、精确跨模态标定和高保真大规模SLAM重建。<br>
◆数据集在环境与条件覆盖上具有多样性，可支持多模态基础模型训练、感知鲁棒性评估和跨模态学习。<br>
总体而言，Tartan*以规模化、同步化和标定完备的数据资源，为多传感器多模态感知研究提供了重要基准与推动力。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13812">C-WARP: Confidence-Aware World-Action-Reward Prediction for Long-Range Visual Servoing on Nonholonomic Robots</a><p>本文提出C-WARP，一种面向非完整约束移动机器人的长距离视觉伺服方法，能在线决定何时追踪目标位姿估计、何时主动寻找更好视觉证据以及何时停止。<br>
◆ 将目标图像定位在视觉SLAM地图中，使目标位姿估计在短暂丢失视野后仍可保留，并随新视图累积而逐步改进。<br>
◆ 学习预测目标位姿估计落在给定距离内的概率，以置信度而非匹配数或位姿协方差判断估计是否可信并决定是否追踪。<br>
◆ 当没有可靠估计时，利用目标图像的单目深度作为世界模型，预测候选动作的信息增益奖励并选择最具信息量的动作。<br>
◆ 主动寻找能同时提升特征质量和降低目标位姿不确定性的位姿，突破现有方法仅关注目标位姿协方差的局限。<br>
在两组高斯泼溅场景的1200个起止点对中，C-WARP相对基线成功率分别提升15.0和16.7个百分点，并在全机载计算的1/5比例车形机器人上完成实车验证。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13533">AERIS-SLAM: Active-Emitter Robust Infrared Structural SLAM for Extreme Low-Light Scenes</a><p>本文提出面向极低光场景的稀疏红外深度SLAM系统AERIS-SLAM，针对主动红外双目投影密集点阵导致特征跟踪锁定图案、误判相机无运动的问题。<br>
◆ 采用形态学开运算抑制红外帧中的投影仪响应，削弱点阵对特征跟踪的干扰。<br>
◆ 不跟踪投影点阵而跟踪场景边界，使特征运动重新反映相机运动。<br>
◆ 引入相关残差与方向加权，提升低光红外条件下跟踪的可靠性。<br>
在六个Vicon参考室内记录上，原始IR上ORB-SLAM3虽能初始化，却在7.9至26.4米路径中检测不到运动，而AERIS-SLAM可逐帧跟踪并保持极小绝对轨迹误差。<br>
组件测试进一步表明，仅抑制投影图案并不足够，相关残差和方向加权才是可靠跟踪的关键。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12714">Journey Dataset: Connecting Scenes and Motion Along a 400km Walk</a><p>论文针对空间智能对场景与运动多样性、时空规模及观测—运动—场景对齐的综合需求，提出Journey大规模行人数据集。它包含103小时自中心视频、3.7万张高分辨率360度全景和430公里GPS轨迹，覆盖单一路线中城市与自然、道路内外的多样环境。<br>
◆设计低成本轻量采集装置，实现步行采集并同步获取自中心视频与360度全景。<br>
◆构建据称首个大规模行人数据集，将自中心视频与同步全景配对，兼具场景运动多样性和数百公里、数十小时时空覆盖。<br>
◆设计处理管线，通过专用时间同步与空间配准对齐多传感器流，保障观测、运动与场景的时空一致性。<br>
◆在世界模型长未见轨迹视频生成、长时地形相关SLAM评测和地理定位偏差分析中验证价值，并表明用Journey训练可降低道路与城市偏差。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11968">The Lunar Underground eXplorer (LUX) Mission Concept</a><p>论文针对月球与火星熔岩管洞穴的科学价值、宜居潜力和机器人探索难题，提出LUX任务概念。LUX是一种非污染、推进稳定的悬浮探测器，用于自主行星洞穴探索，并结合地面验证方法形成公里级地下探索任务架构。其核心贡献在于推动洞穴探索从坑口或表面观测走向深入月洞的持续机器人探测，并为未来人类活动提供技术基础。<br>
◆ 具备三维非结构化环境中的六自由度自主SLAM导航能力。<br>
◆ 采用自部署光纤波导实现非视距通信与洞外数据传输。<br>
◆ 利用光学Power-over-Fiber实现持续激光供能。<br>
LUX为SIMPLEx级任务，预计三年研发，可支持公里级以上地下探索。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11369">FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery</a> · <a href="https://github.com/AdaptiveMotorControlLab/FootAnchor">代码</a><p>本文针对单目视频在线世界坐标人体网格恢复中SLAM尺度初始化固定、早期误差持续的问题，提出FootAnchor与MotionAdapter。<br>
◆利用步态支撑相脚跟和脚前掌短暂静止的特性，构建脚部预测度量运动应抵消相机位移的尺度约束。<br>
◆设计免训练FootAnchor模块，在短因果窗口内将约束转化为闭式尺度估计并在线融合，无需重跑深度或修正历史输出。<br>
◆提出MotionAdapter，以姿态条件图像特征和紧凑递归部件状态细化逐帧姿态，在恒定内存下保持身体与脚部几何时序连贯。<br>
实验表明FootAnchor在EMDB-2上将世界坐标系关节误差降低31%、轨迹误差降低41%，并在多种管线、相机及四足场景中一致有效；完整方法在3DPW、EMDB-1和EMDB-2上优于OnlineHMR。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11255">RGB SLAM with Deep Flow Priors and Per-Pixel Planar Gaussian Representations</a> · <a href="https://machineperceptionlab.github.io/FlowPlanar-SLAM-Project">代码</a><p>本文针对RGB SLAM中3DGS方法因缺少深度、有限内存下高斯不足以及室内外鲁棒性差而限制渲染与位姿估计的问题，提出融合深度光流先验和逐像素平面高斯的RGB SLAM框架。其核心思路是在跟踪阶段利用预训练光流先验估计深度图与相机位姿，在建图阶段学习逐像素平面高斯函数以实现高保真新视角合成。<br>
◆采用预训练光流先验在跟踪中联合估计深度和相机位姿，增强无深度输入下的位姿估计与场景适应能力。<br>
◆以逐像素平面高斯表示进行建图，在有限内存下提升渲染保真度，并用光流先验深度桥接跟踪与建图且高度并行化以提高效率。<br>
在常用基准上的数值与视觉对比表明，该方法在精度和鲁棒性上优于现有先进方法，并验证了设计选择的有效性。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11133">TSDF Surface Verification in Stereo SLAM</a><p>本文系统评估可见性过滤对被动双目SLAM中TSDF地图首个返回深度的影响，并在统一测量、位姿和查询射线条件下比较五种融合变体。<br>
◆提出完整交叉验证机制，利用校正交叉法线和保守表面圆盘投影界定表面可见性，显著提高深度落在5厘米参考范围内的比例。<br>
◆设计支撑感知自由空间门控，将自由空间证据与表面支撑结合，以较小精度和覆盖代价减少过早命中。<br>
◆在合成场景、ETH3D、EuRoC及S2M2/HITNet对比中验证方法可提升神经立体地图，并揭示收益与覆盖代价随场景和前端变化。<br>
实验表明该门控贡献主要增益，注册位姿下ETH3D分数由9.80%升至29.16%、3.47%升至13.56%，EuRoC验证地图达13.77%和16.82%且覆盖98.37%和94.90%。<br>
总体而言，论文为立体SLAM中的TSDF表面验证提供了可复现评测框架和有效过滤策略。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.10819">ROLLER: Unlocking 3D SLAM for Underwater Robots with a Rotating Forward Looking Sonar</a><p>本文提出ROLLER，一种仅用前视声纳实现精确高效三维SLAM的新方法，核心是以主动横滚运动突破二维声呐图像的三维重建限制。<br>
◆ 提出类似断层扫描的主动横滚重建策略，从二维FLS图像中恢复散射体仰角。<br>
◆ 利用受控横滚产生互补仰角弧约束，并补偿单次扫描期间的残余车辆运动。<br>
◆ 基于投影角多样性过滤弱约束体素，提取可配准的伪前视子图以校正漂移。<br>
◆ 将子图融入位姿图和TSDF地图表示，实现在线三维SLAM与单FLS建图。<br>
仿真、测试水箱和户外采石场实验表明，ROLLER能有效校正INS漂移，对齐后轨迹误差至多11厘米、绝对误差低于0.6米，支持水下结构安全检测。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.08298">Benchmarking Radio-Frequency Rendering with Large-Scale Multi-Band Real-World Measurements</a> · <a href="https://radio-atlas.github.io/benchmark/">代码</a><p>本文针对RF渲染方法因数据集有限、设置异构和指标不一致而难以比较的问题，构建了统一的大规模多频段多模态真实世界基准。<br>
◆ 首次将NIST未公开的28.5 GHz采集与60.5 GHz、83.5 GHz数据整合，形成跨频段可复现评测平台。<br>
◆ 基准同时提供RF测量、原始RGB图像、LiDAR扫描、接收端位姿和精化三维模型等多模态真实数据。<br>
◆ 在统一指标下系统评测物理模型、神经场和Gaussian方法对RSSI等空间频谱与信道属性的预测。<br>
◆ 揭示场景、采样密度、空间泛化和频率对性能的显著影响，并发现简单最近邻插值在某些情形可优于复杂模型。<br>
◆ 展示几何感知方法对局部峰值和主到达方向的预测优势，并说明基准可扩展至RF成像、定位、RF-SLAM和感知。<br>
这些贡献为RF渲染提供了可比较、可扩展的评测基础并指出未来方向。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.06921">EventGS-SLAM: Event-Guided RGB-D Gaussian Splatting SLAM under Motion Blur and Low Illumination</a><p>EventGS-SLAM提出事件引导的RGB-D高斯SLAM系统，面向运动模糊与低光照场景联合提升跟踪和建图。<br>
◆ 采用事件-图像重建网络估计潜在亮度，并将其作为共享结构观测。<br>
◆ 高斯建图解耦亮度与色度监督，以重建亮度约束渲染亮度、RGB提供色度、深度约束几何。<br>
◆ 通过事件引导训练基础模型跟踪网络，并用当前高斯子图上的亮度、色度和深度残差精化相机运动。<br>
◆ 构建增量帧级位姿图融合里程计、多基线约束和跨子图回环，并在轨迹校正后重搜重验回环，再以校正位姿驱动子图内高斯重优化。<br>
实验表明该方法在运动模糊和低光序列上提升了轨迹精度与稠密重建质量。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06509">OmniSVIn: Omnidirectional Underwater Visual-Inertial SLAM</a><p>提出OmniSVIn，首个全向水下视觉惯性SLAM系统，面向低能见度、浑浊、颜色失真、动态光照和纹理不足等挑战。<br>
◆ 采用双球面模型直接处理双对向鱼眼运动相机原始图像，保留360度覆盖且无需重映射或损失视场。<br>
◆ 引入延迟地标晋升与有限地标保留策略，提升不确定水下观测中的地标持续性和系统鲁棒性。<br>
◆ 设计对向鱼眼跟踪、关键帧选择及跨相机回环，利用互补视图实现稳定跟踪和全向重访，增强全局地图一致性。<br>
◆ 构建OmniAqua，首个水下全向视觉惯性SLAM数据集，包含数小时级挑战性洞穴和沉船序列。<br>
在OmniAqua上，系统保持不间断跟踪并生成全局一致轨迹与地标地图，证明紧凑轻量低成本的全向运动相机可实现鲁棒水下SLAM。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06255">Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes</a><p>针对弱纹理或几何退化场景中3DGS SLAM跟踪不可靠、Hessian分析可能过度自信的问题，论文提出CR-GS SLAM。该方法在Gauss-Newton框架下联合优化鲁棒G-ICP残差、地图到帧光度项和匀速运动先验来估计相机位姿。<br>
◆ 采用基于图像分块的聚类鲁棒三明治估计器校正各信息项，降低相关残差影响方向上的置信度。<br>
◆ 通过配准估计与运动先验之间的新息检验处理整帧共享误差，避免分块统计漏检。<br>
◆ 让每类信息按估计的方向可靠性自适应贡献约束，提升退化场景下的融合鲁棒性。<br>
在TUM RGB-D和OpenLORIS上，该方法在无结构、自相似及走廊场景中降低ATE RMSE，OpenLORIS走廊较GS-ICP SLAM最高降69%、较Spectral GS-SLAM降21%，ANEES约降2.3倍，并以27 FPS运行。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05911">SLAM3R-V2: Globally Consistent Dense SLAM from Monocular RGB Videos</a> · <a href="https://github.com/PKU-VCL-3DV/SLAM3R-V2">代码</a><p>本文提出SLAM3R-V2，以纯前馈方式从单目RGB视频实现全局一致的稠密SLAM，解决长轨迹中因缺乏全局回环而累积漂移的问题。<br>
◆ 设计Global-to-Closure（G2C）模块，在回环发生时通过分层细化机制纠正潜在漂移，并平衡全局几何一致性与计算效率。<br>
◆ 对Image-to-Points（I2P）和Local-to-World（L2W）模块进行最小必要升级，支持快速锚点初始化以及在线跟踪与建图。<br>
◆ 在统一Transformer骨干上采用模块特定适配，将局部重建与全局细化无缝耦合为完整流程。<br>
实验表明，SLAM3R-V2在多种数据集上的相机跟踪精度和场景重建质量均优于现有稠密SLAM方法。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.04854">CoKIO: Command-Conditioned Kinematic-Inertial Odometry with Visual Fusion for Quadruped Robots</a><p>论文提出CoKIO，一种面向四足机器人的命令条件化运动学-惯性里程计框架，并支持与视觉融合。针对接触不可靠和视觉退化，它把标称运动与学习到的残差修正显式结合，以兼顾命令先验和执行偏差。方法上用命令积分提供平移先验、陀螺积分提供旋转先验，并用循环网络基于关节观测和运动历史递归输出6DoF轨迹修正。<br>
◆创新点一：将运动命令先验与本体反馈驱动的残差学习结合，提升四足机器人KIO在复杂接触下的鲁棒性。<br>
◆创新点二：把CoKIO的相对平移和旋转估计构造为视觉光束法平差中的运动因子，为单目视觉锚定尺度并提供互补约束。<br>
◆创新点三：在GrandTour和Go2上取得先进KIO性能，且与VO/VIO后端融合显著降低轨迹漂移。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03881">WildFlow: Monocular Dynamic SLAM via Online Flow Residual Learning</a><p>WildFlow提出一种仅依赖单目RGB、无需预定义语义类别的动态SLAM流程，通过在线学习光流逐像素不确定性来降低动态物体对相机跟踪的干扰。<br>
◆ 在线从光流残差学习逐像素不确定性，而非预先划分动态区域或依赖语义类别。<br>
◆ 鲁棒拟合刚性流并与观测光流作差得到残差，利用多关键帧的噪声残差训练以预训练视觉特征为条件的预测器，使相似视觉特征像素能借助其他关键帧的运动证据。<br>
◆ 将预测不确定性用于重缩放光束法平差中的对应置信度，从而提升动态环境下的跟踪鲁棒性。<br>
在Bonn、TUM、Wild-SLAM和DROID-W上，WildFlow取得对比方法中最佳的平均相机跟踪精度。<br>
消融表明从光流残差学习不确定性比直接使用残差跟踪误差更低，且系统在评估的室内基准上约10 FPS运行。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03749">GyroViBA: Gyroscope-Guided Correspondence and Differentiable Bundle Adjustment for Visual Odometry</a><p>针对剧烈相机运动导致运动模糊、BA难以恢复丢失运动信息的问题，论文提出陀螺仪引导的自监督视觉里程计框架GyroViBA。<br>
◆ 前端利用陀螺仪帧间旋转预测特征位置，并结合视觉匹配、预测残差与陀螺仪不确定性自适应调整搜索半径、图像金字塔和块大小。<br>
◆ 后端将陀螺仪旋转约束与视觉重投影因子在可微BA中联合优化，使几何梯度可在无真值位姿和对应标注下监督特征学习。<br>
该框架充分挖掘陀螺仪旋转信息与视觉观测的互补性，提升模糊和高角运动场景下的特征对应与几何学习能力。<br>
在UZH-FPV和VCU-RVI Motion上，相比最强基线平均ATE和ARE分别降低15.5%和23.3%；在VCU-RVI Motion上相比KLT分别降低39.2%和23.1%。<br>
自采GoPro序列实验进一步验证了陀螺仪辅助对应预测与旋转约束学习的互补贡献，尤其在高角运动下有效。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02807">RACE: Real-Time Adaptive Camera Calibration via Control Theory</a><p>RACE提出一种基于控制理论的实时自适应相机内参在线标定框架，可直接从流式视觉观测中持续更新内参。<br>
◆ 将在线相机标定建模为自适应估计问题，设计Lyapunov稳定的自适应律，在已知几何、无噪声观测和持续激励条件下保证全局指数收敛并恢复真实参数。<br>
◆ 无需训练数据、光束法平差或微调，区别于传统批优化、启发式自标定和学习型方法，直接处理流式数据。<br>
◆ 与ORB-SLAM3耦合形成RACE+VSLAM系统，并通过小增益输入输出分析刻画耦合系统的稳定性。<br>
◆ 在仿真及EuRoC、TUM RGB-D、EuRoC-Raw等基准上验证快速收敛、对内参漂移鲁棒和实时连续标定能力；EuRoC上初始扰动时中位ATE最多降低23.58%，飞行中扰动时最多降低47.18%。<br>
这些结果展示了RACE通过连续内参自适应支持长期自主运行、减少人工重标定的潜力。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01853">Metrically Biased, Visually Consistent: The Error Structure of Depth-Lifted Dynamic Points in Monocular-Inertial SLAM</a><p>本文系统研究单目惯性SLAM中利用学习度量深度将动态点提升至三维时的误差结构，核心贡献是区分图像一致性与度量精度。<br>
◆ 在六个动态SLAM序列上发现行人点重投影残差仅0.7至2.2像素，但距真值仍有0.31至0.80米，表明高图像一致性不保证度量准确。<br>
◆ 证明两关键帧共享平移模型存在一参数gauge族，缩放端点深度可保持全部图像方位不变却改变包括共享平移在内的度量配置。<br>
◆ 误差分解揭示同一行人点在各关键帧存在共享误差分量，打乱对应控制还表明剩余点特定误差具有时间依赖性。<br>
◆ 表明空间平均难以有效抑制该误差，而短间隔差分可抵消相当部分误差乃至完整三维位移，且以静态SLAM地图校准深度会把参考误差转移至行人深度。<br>
结论强调动态对象前端的表示与度量参考决定单目深度误差传播，应分别评价图像一致性与度量精度。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01506">Invariant EKF Based Active SLAM for 3D Exploration with Frontier-Guided Uncertainty-Aware Action Selection</a><p>本文提出一种面向未知三维障碍环境的基于右不变扩展卡尔曼滤波（RIEKF）的主动SLAM框架，旨在平衡环境覆盖与定位建图精度。<br>
◆ 将RIEKF同时用于在线SLAM估计和候选动作协方差预测，缓解传统EKF因线性化误差导致的不确定性低估问题。<br>
◆ 设计前沿引导的全局规划与逐步不确定性感知局部动作选择机制，先按候选动作与当前子目标的接近程度筛选，再选择预测协方差迹最小的动作。<br>
◆ 构建面向三维探索的主动SLAM整体框架，在障碍环境中兼顾探索覆盖、估计精度与规划效率。<br>
MATLAB多环境多噪声实验表明其估计精度和一致性优于EKF方法，规划策略在探索完成度上具有竞争力，Gazebo与实物地面机器人实验验证了实际适用性。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01495">PhysMap: Online Gaussian Splatting Mapping of Physical Parameters for Interactive Scenes</a> · <a href="https://github.com/Lab-of-AI-and-Robotics/PhysMap">代码</a><p>PhysMap是一种在线高斯泼溅SLAM系统，可同时建图、跟踪并估计场景中每个物体的密度、杨氏模量和泊松比。<br>
◆利用DINOv3外观特征在线回归物理参数，并将每个估计的标准差与识别类别的先验融合，在模糊和部分视角下仍保持可靠。<br>
◆把交互测得的物理量视为与相机帧同类的建图观测，通过高斯过程传播到相似物体，并由其选择下一个待测物体。<br>
◆将物理参数嵌入在线地图，使开放词汇查询、物理属性估计与后续仿真在同一表示中完成。<br>
在Replica和ScanNet上，其密度误差较仅外观方法降低一半以上、刚度误差至少降低20%，每场景耗时不到2秒且跟踪达15 FPS，并在ABO-500和真实称重物体上取得最低质量误差；每场景仅测3个高斯过程选择的物体即可使其余物体误差再降25%以上。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01307">Anchorless Robot SLAM with UWB Radar: Per-Reflection AoA and Metric Loop Closure</a><p>本文提出一种无锚点UWB雷达SLAM系统，面向视觉退化环境下的机器人定位与建图。系统使用五个现成Qorvo IEEE802.15.4z收发器，每个接收器测量单次反射的距离与到达角，前端融合为概率占据子地图。<br>
◆ 提出逐反射AoA估计与融合方法，无需定制天线阵列或依赖平台运动即可获得反射方位，并提升闭环有效性与地图精度。<br>
◆ 提出基于相关网格匹配的度量闭环检测，利用最佳竞争对齐的得分裕度接受重访，提高闭环可靠性。<br>
◆ 将闭环产生的度量约束加入位姿图优化，有效约束里程计累积漂移。<br>
在454秒带MoCap真值和注入里程计噪声的数据上，最高噪声下闭环将ATE中位数从1.562米降至0.138米，闭环精度达98.4%，相对位姿误差为6.5厘米和2.7度。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.00754">WorldClave: Extending Enclave Boundaries to Devices for Trusted Robotic Workloads</a><p>WorldClave提出基于RISC-V WorldGuard的TEE，将设备直接纳入单个软件节点的保护域，而非整台VM或两个世界，从而保护节点数据在DRAM和DMA路径中的明文暴露。<br>
◆以统一命名空间下的World ID把节点代码与其设备绑定到该节点内存，实现节点级细粒度隔离。<br>
◆虚拟化硬件32个WID以支持多节点，并揭示总线级身份回收必须跨核缓存撤销且不破坏共享区域主机与设备权限。<br>
◆在开源WorldGuard实现中发现并修复缓存错误传播WID的三处缺陷，识别并硬件关闭驱逐通道，强调规范需明确TEE依赖的缓存行为。<br>
◆在FPGA和QEMU上结合ROS 2验证，可在enclave内运行DDS并让节点与设备无主机共享内存，阻止被攻陷主机、未授权enclave和未注册设备，等待节点唤醒比Keystone快5倍。<br>
◆以DMA设备驱动的SLAM与规划流水线在未改ROS 2客户端栈、单线程ROS 2子集下运行。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2612.00050">KV-SLAM: Real-Time SLAM via Flexible KV Caching</a><p>KV-SLAM提出一种基于灵活键值缓存与现成几何模型的实时单目稠密SLAM系统，兼顾持续定位与建图规模控制。<br>
◆采用有界局部缓存支持帧级跟踪，并用持久化全局关键帧地图保留更长历史。<br>
◆当局部缓存几何支持不足时，从全局地图中选择视图，若视图足够则重建缓存。<br>
◆若所选视图不足，则将当前帧加入关键帧，并由当前帧与全局视图共同构建缓存。<br>
该机制使系统能在已建图区域持续定位，同时抑制关键帧无限增长。<br>
系统在室内外基准上取得领先性能，并在单消费级GPU上于7-Scenes达到约35 FPS端到端实时运行。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38779">5th Workshop on Maritime Computer Vision (MaCVi): Challenge Overview</a><p>论文系统总结了第五届MaCVi研讨会中Diver3D、EURS和LOOKOUT三个海事视觉挑战的赛题、数据集、评分协议、基线方法与最终排名，并说明各赛道的验证方式。<br>
◆ Diver3D构建3D声纳潜水员检测基准，最佳参赛者得分0.7602，揭示精确框重叠与方向估计仍是难点。<br>
◆ EURS在Jetson AGX Orin的模型大小和算力约束下联合评估水下图像恢复与分割，突出嵌入式部署场景。<br>
◆ LOOKOUT提出基于船载视频的单目视觉里程计挑战，最佳合格方案在20个测试片段上平均漂移9.15%，显著优于恒速参考的28.02%。<br>
◆ 论文进一步分析测试标签暴露、排行榜反馈和部分复现对结果解释的影响，提升挑战结果的可信度与可复现性讨论。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38662">Double-Bounce Multi-Type Landmarks Batch Radio SLAM via MCMC and Graph-Based Optimization</a><p>本文提出基于随机有限集的双跳多类型批处理无线电SLAM框架，统一建模平面墙与点散射体产生的多径观测及批处理联合后验，以聚合跨扫描间歇观测并利用双跳几何约束。<br>
◆ 建立双跳多类型统一多径观测模型和批处理联合后验，并推导遮挡地标的几何可识别条件。<br>
◆ 设计预聚类初始化的两阶段MCMC采样器，联合处理跨扫描数据关联与地标类型不确定性。<br>
◆ 将双跳约束嵌入条件GraphSLAM，与采样器交替联合优化轨迹和耦合地标状态。<br>
◆ 通过跨样本边缘化输出全局轨迹和多类型PMB地图。<br>
实验表明该方法优于快照双跳、单跳批处理和序贯双跳滤波基线，在深度遮挡下接近克拉美-罗下界，并能恢复被单跳遮挡的地标。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.38137">SDF-BA: Geometric Bundle Adjustment in Signed Distance Fields for LiDAR SLAM</a><p>SDF-BA提出一种面向LiDAR SLAM的SDF几何光束法平差，联合优化机器人位姿与TSDF值，并从距离观测直接建立位姿相关的地图约束。<br>
◆ 利用有符号距离、场梯度和表面位置间的几何关系，在SDF域构造观测—地图约束，解决局部观测推断距离与全局SDF不一致的问题。<br>
◆ 将距离观测纳入统一非线性最小二乘目标，同时约束轨迹、零水平面和离面TSDF值，使地图不再只是位姿估计的固定参考。<br>
◆ 设计紧凑的TSDF优化状态以保持计算可行性。<br>
◆ 面向大规模环境，将SDF-BA嵌入基于子图的SLAM框架，局部联合优化位姿与TSDF，并通过直接基于SDF的图优化对齐子图。<br>
实验在公开LiDAR数据集上表明轨迹精度和重建质量优于代表性先进方法，消融验证了联合位姿—地图优化及零水平面外几何约束的收益。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37888">Localization Is Sufficient for GPS-Denied Aerial Navigation</a><p>本文研究无人机在未知位置仅凭顺序观测和预采集参考地图到达已知目标的闭环GPS拒止导航，无需预设航线、惯性里程计定位链或任务训练。<br>
◆ 将问题形式化为连续POMDP，证明信念集中的有限样本界，其速率由地形可区分性与地图陈旧度之差决定，控制器仅通过选择边际采样位置影响该速率。<br>
◆ 给出匹配下界，说明边际近均匀时信息寻求绕行收益至多受地图决定因子限制，陈旧度主导时绕行完全无效，仅在边际剧烈变化时可能有益。<br>
实证表明定位是约束瓶颈：基于现成基础模型描述子的粒子滤波加目标指向，在轻度和重度地图变化基准上成功率达0.91和0.60。<br>
该方法优于最强RL基线0.76/0.36和SLAM+A的0.51/0.08，且地图越旧优势越大。<br>
四种主动定位机制在两个基准上均无提升且常降低效率，支持“定位已足够”的结论。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37444">Geometry-Aware Keyframe Selection for Efficient Gaussian Splatting SLAM</a><p>本文提出一种面向高斯泼溅SLAM的参考相对关键帧选择框架，以减少冗余关键帧带来的存储与优化开销。<br>
◆ 以候选观测与当前参考关键帧的几何一致性、相对相机运动及旋转补偿图像位移共同评估候选观测。<br>
◆ 利用Sparse SuperPoint-LightGlue稀疏对应进行两视图几何验证，并以内点率度量候选与参考观测的一致性。<br>
◆ 将多类线索融合为效用准则，选择兼具足够几何一致性和视角变化的关键帧。<br>
实验表明，该方法在ReplicaMultiagent和AriaMultiagent上较Coko-SLAM最高降低71.0%存储和42.8%端到端运行时间，并保持有竞争力的渲染质量，ReplicaMultiagent上平均跟踪ATE降低21.2%至57.9%。消融进一步验证了多线索融合相对仅运动选择的有效性。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36203">StereoHand: Geometry-Aware Hand Motion Reconstruction from Egocentric Stereo Videos</a><p>论文提出StereoHand统一框架，从自我中心立体视频恢复度量世界空间手部运动，以解决单目绝对3D定位误差和标定立体相机跟踪漂移问题。<br>
◆ 通过跨视角对齐与可靠性门控融合几何和立体基础特征，在度量相机坐标下回归MANO参数，实现手部度量定位。<br>
◆ 复用同一几何骨干的密集匹配描述子驱动立体SLAM后端，以跨视角和时间对应约束局部rig bundle adjustment与全局关键帧图，提升轨迹全局一致性。<br>
◆ 将前馈几何先验与显式立体约束耦合，联合求解手部定位和相机跟踪。<br>
实验在域内和域外基准上将Abs-MPJPE从161.05 mm降至16.24 mm，并使ATE RMSE相对stereo DROID-SLAM降低90.3%。<br>
最终为具身学习提供准确、全局一致的手部轨迹。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.35174">$S^3$: Semantic Scale Synthesis for Training-Free Metric Depth from Complementary Foundation Models in Monocular 3DGS SLAM</a><p>论文提出无需训练的单目3D高斯泼溅SLAM系统S³-SLAM，合成单帧度量深度模型UniDepthV2与多视图一致但无尺度的VGGT，以同时获得度量尺度和几何一致性。<br>
◆ 发现两类基础模型的深度误差在空间深度频率上互补，并提出在线频率融合方法结合二者优势。<br>
◆ 将SLAM的建图与跟踪步骤解耦，使融合策略能分别服务于深度估计和运动估计。<br>
◆ 引入持久语义物体地标，用于短时间尺度纠正帧间漂移，并在重访区域提供长期几何一致性。<br>
在多个室内SLAM基准上，该方法在多数序列恢复近度量尺度的深度和轨迹，并识别出VGGT运动退化这一导致跟踪发散的失败模式。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34549">CADENCE: Sensor-GroundedWorld-Consistent Gaussian SLAM for Collaborative Mobile Reconstruction</a><p>本文提出面向消费级手机协同室内重建的CADENCE高斯SLAM系统，重点在异构设备与不可靠关联下保持共享地图一致且鲁棒。<br>
◆ 将跨设备匹配发现与“是否及如何更新地图”的决策解耦，避免单个差贡献者或错误匹配污染共享高斯地图。<br>
◆ 设计传感器锚定的区域记忆，综合外观、相对位姿、重力、气压高度和观测质量排序候选区域，并用确定性几何验证与可选物理检查抑制误关联。<br>
◆ 对已接受匹配采用基于线索的分离置信度，分别控制其对位姿约束、几何、外观和记忆的贡献，使颜色不可靠时仍能利用有效深度。<br>
◆ 保持本地跟踪与建图、验证和联网隔离，并在未参与训练的Matterport3D房屋及iPhone扫描上验证：区域记忆AUROC达0.95至0.97、误链接率低于0.5%、软置信加权将平均PSNR损失从2.66降至1.05 dB，12个扫描平均ATE为6.98 cm且精化地图渲染优于基线。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34046">End-to-End Image-Goal Navigation for Agile Quadrotors via Recurrent State Distillation</a><p>本文提出首个面向敏捷四旋翼的图像目标导航策略，可直接从单目图像输出推力与角速率，在未见三维环境中飞向目标照片视角。<br>
◆ 实现端到端图像到低层控制的导航，不依赖SLAM、VO、SfM等状态估计，也不需要独立速度控制器。<br>
◆ 针对单目图像缺乏度量尺度和机体运动信息的问题，设计四阶段训练管线，融合几何与运动监督、特权教师蒸馏和端到端强化学习微调。<br>
◆ 采用循环状态蒸馏，使策略能利用隐含运动状态区分相同视觉差异所对应的不同控制动作。<br>
在1000次未见环境留出飞行中达到82.3%成功率，成功飞行平均终点位置误差为0.10米。<br>
真实四旋翼零样本部署到未见室内环境，25次试验成功率达84%。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.32335">GOLD-SLAM: Gaussian-splatting Omnidirectional LiDAR-Depth SLAM</a><p>本文提出GOLD-SLAM，一种融合全景相机与LiDAR深度先验的全向高斯泼溅SLAM系统，在球形域完成跟踪与建图，兼顾高质量渲染和几何重建。<br>
◆ 在LiDAR覆盖不足区域利用跟踪到的视觉特征辅助位姿估计，缓解全景视场与LiDAR视场不匹配问题。<br>
◆ 提出深度感知地图扩展与修剪DAEP，抑制新观测表面覆盖不足和增量建图中的漂浮伪影。<br>
◆ 构建WHOLE无人机数据集，覆盖弱几何、高动态、全向、低光和简单场景，支持更全面评测。<br>
◆ 在公开基准与WHOLE上取得有竞争力渲染质量，较现有全景基线平均PSNR提升5.56至9.10 dB，平均Depth-L1降低71.9%至83.9%。<br>
此外，在Jetson Orin NX上验证嵌入配置可在线运行，但重建质量有所折衷。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32816">SpatialArena: Where Do Geometric Foundation Models Stand?</a><p>该论文指出当前几何基础模型评测因采样、分辨率和测试划分不一致而不可比，且对齐方式脆弱、场景覆盖有限。作者提出SpatialArena，用统一指标和规则、稳健且确定性的对齐来评测几何模型，覆盖从单目深度到SLAM的五类任务、23个公开数据集共418,929张图像，并加入自有精确位姿与深度采集数据。评测52个模型后发现，单图深度在公开基准上接近饱和，但在大规模非受控场景中仍未饱和，进展正转向跨帧与跨视图一致性，前馈3D/4D模型可匹配或超越单目专家并超过视频深度模型。<br>
◆ 建立统一评测协议与稳健确定性对齐，消除不可比性和对齐敏感偏差。<br>
◆ 构建覆盖多任务、多场景的大规模基准，并补充自有精确位姿与深度数据。<br>
◆ 揭示一致性驱动的新趋势，并将公开基准、工具箱和排行榜。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32718">Seeing to Drive on a Single Board: Attention-Free Depth for Onboard Robot Navigation</a> · <a href="https://github.com/itaim18/DANIEL">代码</a><p>论文提出一套可在Raspberry Pi 5加Hailo-8L单板上运行的实时深度感知与导航方案，核心是以蒸馏替代量化，把Depth Anything V2-Large转成无注意力的ResNet-34 U-Net学生模型。<br>
◆ 以24.5M参数的无注意力学生网络实现整型推理，在Hailo-8L上达27.1 FPS，int8输出与浮点孪生高度一致（Pearson 0.99993）。<br>
◆ 定量揭示ViT深度模型量化失效机理：449个token时91%的softmax权重低于一个int8步长，却承载17%至33%的注意力质量。<br>
◆ 设计仅需相机高度的地面交点障碍测距方法，使建图、混合A*规划与SLAM可在Pi自身CPU上运行。<br>
◆ 在仿真院落、真实户外驾驶与Gaussian-splat硬件在环中验证：仿真AbsRel 0.269优于0.354至0.530，真实户外与厂商Depth Anything V2-Small无可分辨差异且更快（27.1对21.6 FPS）。<br>
最终导航栈在真实院落重构中10个场景无接触到目标7.9±1.1个，真实Pi与Hailo-8L闭环为8.2±0.4个，并开源代码、模型与数据。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32523">AirLeg: A Robust and Accurate Self-Supervised Visual-Inertial-Leg SLAM System</a><p>AirLeg提出一种面向腿式机器人的自监督视觉-惯性-腿SLAM系统，使视觉与腿本体感知在训练和部署中相互促进。<br>
◆ 设计仿真预训练加imperative learning的无真值适配框架，用多传感器光束法平差让腿里程计细化视觉地图，再由地图反向监督腿里程计网络。<br>
◆ 部署阶段利用融合估计在线自适应腿里程计网络，形成从训练到部署的持续自监督闭环。<br>
◆ 提出双窗口估计器融合视觉、IMU和腿里程计，并通过变形感知约束把受载足与视觉重建地形关联。<br>
◆ 采用方差分量估计对多源约束动态加权，以同时提升定位与网络监督质量。<br>
在GrandTour全部17个序列上取得19种方法中最低平均误差0.19米，并在低成本四足机器人上用0.5小时无标签数据实现0.6%漂移和嵌入式实时运行。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32475">ROVO: Robust Rotation-Only Visual Odometry for UAVs at Low and Moderate Altitudes</a> · <a href="https://github.com/sssxxxkkkk/ROVO">代码</a><p>本文提出面向低中空无人机单目图像的仅旋转视觉里程计ROVO，旨在抑制图像噪声引起的旋转与平移估计混淆，避免不确定地标深度向后传播。<br>
◆提出仅估计并保留朝向状态的视觉里程计框架，从轨迹状态中剔除不确定深度，提升旋转估计鲁棒性。<br>
◆设计基于重叠窗口的成对旋转鲁棒平均与共享帧窗口对齐机制，实现连续窗口间的稳定旋转估计。<br>
◆利用长距离视觉感知中的角度线索构建旋转约束，在高噪声和窄视场条件下保持较高相对旋转精度。<br>
仿真中滑动窗口ROVO平均朝向误差仅为传统SLAM基线的10.7%，真实飞行数据上旋转精度与ORB-SLAM3和DPVO相当。<br>
在窄视场或更高飞行高度下，ROVO相较各对比中次优方法将相对旋转RMSE降低19.7%至69.4%，并开源代码与仿真工具。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32025">View Management with Gaussian Placement and Opacity Regularization for Online 3DGS</a><p>论文针对在线3DGS地图参数多、视角稀疏易过拟合且受实时预算约束的问题，从视图管理与模型复杂度控制两方面提出改进。<br>
◆提出渐进接纳非关键帧参与建图更新，并按不同帧组提供的监督量分配有限更新，以兼顾地图结构与视图监督。<br>
◆提出边缘引导初始化，将新高斯放置在图像细节真正需要的区域，从而控制地图模型复杂度。<br>
◆提出自参考不透明度正则化SOR，利用累积渲染证据且不增加额外渲染成本，抑制持续位于地图表面参考前方的高斯不透明度，以补偿前端深度不确定性。<br>
这些设计在实时预算内协同提升了在线3DGS地图的外观与几何质量。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30184">OmniSLAM: Evidence-Authorized Revision of Persistent Object Maps</a><p>本文提出OmniSLAM地图修订模块，将历史身份变更与新表面准入分离，以在保留有效身份的同时吸收新表面并纠正旧关联。<br>
◆ 采用跨视图共享与分离掩码解释检验候选合并，仅当移除任一观测帧后证据裕度仍为正才允许合并。<br>
◆ 通过局部身份竞争为新测点分配身份，并结合掩码见证与种子帧稳定性检查。<br>
◆ 利用受控输出干预将增益归因于碎片合并、防止有害覆盖和新点局部分配。<br>
在KITTI-360两个窗口上，建筑/汽车实例AP50:90均值由17.259升至18.762；四个空间留出集由20.263升至23.171，但无条件修订略高为23.251。<br>
额外种子帧检查未带来AP增益，330帧车库记录验证了与LiDAR—惯性—视觉里程计的离线集成，也表明保守决策仍限制恢复。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30173">Confidently Lost: Silent Failure and Edge Deployment of Dense Visual SLAM under Photon Starvation</a><p>论文揭示：基于学习双视图几何的稠密视觉SLAM在低光下会“静默失败”，网络把无结构的量化噪声也解释成跨视图一致几何，系统因信任该一致性而不报错。暗序列中系统处理1605帧仅输出7个关键帧、不拒绝任何因子图边并报告满帧率，但超过95%被接受的对应关系违反真值极线几何。<br>
◆揭示同一膨胀的几何自洽统计被关键帧与重定位以相反阈值读取，造成关键帧饥饿而重定位几乎全收的失败机制。<br>
◆提出以关键帧对基线上的该统计作为无需真值和额外计算的自检信号，可在ETH3D暗序列区分自信崩溃与正常工作（样本内）。<br>
◆证明低光适配权重或阈值重调虽把跟踪轨迹从1/6提升到5/6，却只是撤回错误几何上的置信，不能恢复准确几何。<br>
◆在Jetson AGX Orin腿足机器人回放中复现该签名，并发现其表现面随路线几何与传感器编码变化。</p></td></tr>
<tr><td>2026.11.22</td><td><a href="https://arxiv.org/pdf/2611.29614">GravHMR: Coupling SLAM and Human Mesh Recovery in a Shared Gravity Frame</a><p>论文提出GravHMR，一个无需训练、即插即用的框架，通过共享的重力对齐参考系耦合SLAM与人体网格恢复，以缓解动态相机下全局一致3D人体运动恢复中的朝向不一致和轨迹漂移问题。其关键思想是让重力独立于HMR主干估计，从而兼容带或不带显式重力视角表示的世界接地HMR模型。<br>
◆ 提出偏航感知朝向优化YAOO，围绕共享重力轴校正人体与速度朝向，解决航向不一致。<br>
◆ 提出重力感知轨迹优化GATO，在度量SLAM世界中联合利用2D重投影、人体隐含度量尺度和自身运动锚定根轨迹。<br>
在EMDB-2上，GravHMR使用ViPE达到154.0毫米W-MPJPE100，使用masked DROID-SLAM达到189.8毫米，优于同相机估计下TRAM的222.4毫米。相同HMR主干下，其W-MPJPE100较GVHMR的276.5毫米降低44.3%，较GVHMR+HTD-Refine的192.4毫米降低20.0%，实现最先进性能。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27817">BRINA: Bottom-Referenced Inertial Navigation with AKAZE, a Sonar SLAM for Autonomous Marine Vehicles</a><p>本文提出BRINA，一种以前视声呐为唯一外感传感器的声呐-惯性SLAM系统，面向自主海洋航行器导航。针对声呐回波高度不可观测导致运动估计存在未知米制尺度、通常依赖DVL的问题，BRINA利用每束首次海底回波估计声呐高度，并将匹配特征投影至海底，从而在无DVL条件下获得米制里程计。<br>
◆ 提出基于首次海底回波估计声呐高度并投影匹配特征的声呐惯性SLAM方法，实现无需DVL的米制尺度运动估计。<br>
◆ 推导剩余尺度误差与海底倾斜及坡度变化之间的关系界限，为方法适用性提供理论依据。<br>
◆ 在AUV仿真以及两类前视声呐、十次无人水面艇现场任务中验证系统性能与鲁棒性。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27101">EgoSurgHands: An Egocentric 3D Hand Pose Dataset &amp; Benchmark for Open Surgery Training</a><p>EgoSurgHands提出了首个真实采集的自我中心开放手术训练3D手部姿态数据集与基准，旨在支撑技能评估、AR引导和机器人示范学习。<br>
◆ 数据集覆盖55段录制、13类任务、3种手套颜色和4名不同年资受训者，含41909条训练手实例与9476条人工验证评估行，并为每帧提供内参、手部关键点及置信度、时间戳、眼动和可用时的SLAM外参。<br>
◆ 评估标签融合传感器伪真值、逐帧人工交叉复核、外科医生裁决和多视角三角化独立参考，显著提升真值可靠性。<br>
◆ 评测协议同时采用过程不相交划分和留一佩戴者协议，可检验对新受训者的泛化能力。<br>
◆ 对八种方法零样本评测发现，自我中心预训练普遍提升跨佩戴者迁移，JointTransformer最佳达14.95毫米，MediaPipe仅检测到24.1%评估行，并给出JRN残差校正基线。<br>
数据集与基准代码已公开，揭示手术域差距仍是后续关键挑战。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.26916">RoboCap-10k: A Metrically Accurate Egocentric Dataset for Robot Learning</a><p>论文提出RoboCap-10k，一个面向机器人学习的大规模第一视角操作数据集，包含1万小时精选的无脚本操作数据。<br>
◆ 数据覆盖11个国家工人带薪班次中的真实操作，涵盖18个任务族、200种任务类型和2000个任务，强调可扩展的真实监督来源。<br>
◆ 全部数据由统一设备RoboCap采集，该设备是250克帽子，集成六个同步全局快门相机和双IMU，减少异构设备差异。<br>
◆ 通过在线校准将每台设备极线误差控制在1像素以下，并用视觉惯性SLAM获得重力对齐的6自由度头部轨迹。<br>
◆ 采用多视角手部跟踪器生成厘米级度量精度手部姿态，并为每个片段提供任务与子任务语言描述。<br>
这些设计使数据集同时具备度量3D标签、统一硬件和语言标注，为第一视角机器人学习提供高质量监督。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25445">Stereo Visual Odometry with In-the-Loop Geometric Feed-Forward Models Towards Dense Metric Mapping</a><p>本文提出一种将几何前馈密集深度模型与因子图双目视觉里程计结合的SVO框架，在保持模型方法鲁棒高效的同时实现精确定位与密集度量建图。<br>
◆核心创新是用双目和时序多视图得到的稀疏可靠度量几何校准密集GFM预测，而非直接以含噪双目深度条件化网络。<br>
◆在每个局部子图内利用优化后的3D路标联合估计所有关键帧的尺度-偏移变换，使密集深度预测具备度量一致性。<br>
◆设计分层因子图：局部滑窗估计高频位姿并精化多视图3D路标，仅对关键帧生成密集预测并以SE(3) GICP配准到子图。<br>
◆连续子图通过共享几何进行Sim(3)对齐以校正残余尺度不一致，并将子图内与子图间约束纳入全局因子图获得一致轨迹和密集重建。<br>
在公开和自采数据集上，该方法取得有竞争力的里程计精度和准确密集度量重建，并提升了对学习深度预测失败的鲁棒性。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.25279">Accord: Universal Online Metric Localization and Dense Mapping from one Camera and an IMU</a><p>Accord提出一种仅依赖任意单相机与IMU的在线稠密度量建图系统，解决VIO度量位姿但几何稀疏、前馈深度稠密却缺乏度量尺度的问题。<br>
◆ 以VIO滤波器输出的度量位姿为条件，用深度基础模型对短关键帧窗口预测深度，并通过因子图融合子图。<br>
◆ 提出多视图一致性机制：将每个关键帧窗口锚定到由滤波器位姿三角化的度量3D点，并利用共视图像间双向稠密深度一致性估计与校正逐图像尺度误差，同时保持锚点建立的度量尺度。<br>
◆ 引入上下文关键帧改善深度预测，并将所得子图在因子图中融合以构建在线稠密度量地图。<br>
在五个公开相机-IMU设置及新Phone-rig/GoPro数据集上，单一映射配置无需逐数据集调参、仅用自身轨迹对齐，即在5cm平均F-score上稳定取得最佳或次佳。<br>
系统与手机架数据集开源，便于社区研究。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24721">Induction Head Origins of SLAM-ASR Speech Recognition Models</a><p>论文探究SLAM-ASR为何仅靠小型映射与冻结语言模型即可实现有竞争力的语音识别，并揭示其依赖的具体内部结构。<br>
◆ 首次表明SLAM-ASR依赖冻结语言模型中的归纳头，即文本中复制重复词序列的注意力头，也负责将语音嵌入映射为转录词元。<br>
◆ 发现成对注意力头形成受约束的差分注意力，可抵消注意力噪声并锐化对前一生成词的关注。<br>
◆ 展示归纳头可用于改善噪声音频条件下的转录质量。<br>
这些发现为SLAM-ASR的工作机制提供了可解释证据，并为噪声鲁棒语音识别提供了利用归纳头的改进思路。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24310">Proprioceptive Simultaneous Base and Terrain Elevation Estimation for Legged Robot Locomotion</a><p>论文针对视觉退化环境下腿部机器人仅靠本体感知时全球位置与偏航不可观、垂直漂移危害大的问题，提出将地形本身视为持续的本体感知地标，用每次足步高度测量锚定垂直轴。作者提出实时开源框架SBEE，将用于浮动基估计的左不变扩展卡尔曼滤波与栅格高程图双向耦合，形成以地形高程替代地标的类SLAM闭环。<br>
◆ 把稳定足接触生成的不确定性感知高度样本插入高程图，并将已映射单元反馈为不确定性加权垂直伪测量，类似回环约束。<br>
◆ 采用运动学速度测量而非逐腿接触模型增广状态，使LI-EKF状态维数不随腿数增加。<br>
◆ 实现浮动基估计与高程图的双向耦合，同时估计基座状态和地形高程。<br>
在MuJoCo四足与双足平台及ANYmal-D GrandTour数据集296米行走中验证，绝对轨迹误差较三种先进本体感知估计器中的最优者降低22.1%。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23935">Facet-SLAM: Real-Time Triangle Splatting SLAM</a> · <a href="https://github.com/edward62740/Facet-SLAM">代码</a><p>Facet-SLAM是首个面向RGB-D相机的实时三角面片splatting SLAM系统，直接构建可三角化为连通网格的表面表示。<br>
◆将跟踪与建图角色解耦：跟踪器用融合深度设定三角面片质心，并通过GICP将当前帧配准到这些质心，避免依赖过慢的光度跟踪。<br>
◆在建图端通过变量替换限制优化为非平移更新，防止三角面片被优化推离观测表面而成为不可靠的配准目标。<br>
◆利用三角面片顶点直接三角化为连通网格，无需额外网格提取或融合阶段，在保持渲染质量的同时提升表面几何精度。<br>
系统在桌面GPU上约100 FPS、在Jetson AGX Orin上达到传感器帧率，较光度方法快20倍以上，并将Replica上Delaunay网格倒角距离从1.55降至0.86 cm。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23120">Pressure Drop: Gravity Vector Estimation from a Distributed Barometric Pressure Sensor Array</a><p>本文提出利用分布式气压高度计阵列直接观测重力向量方向，为移动机器人SLAM中的重力约束提供新思路。<br>
◆ 将高度计测量引入重力向量估计，实现对重力方向的直接观测，而非依赖IMU等间接观测。<br>
◆ 给出估计噪声的理论分析，并通过大量实验验证，同时评估传感器间距对估计精度的影响。<br>
◆ 在准静态场景下实现0.87度中位倾角估计误差，并与基于IMU的先进方法对比，在高动态场景性能相近，在加速度计饱和的特定情况下更优。<br>
◆ 将方法集成到ICP算法中，展示其在机器人系统中的潜在应用。<br>
实验结果表明该方法可行且具应用潜力。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22852">Technical Report of Mobile Manipulator Robot for Industrial Environments</a><p>本文提出并实现了面向工业环境的@Work移动操作机器人，用于提升重复性或危险作业的效率。<br>
◆ 采用4轮Mecanum驱动、5自由度机械臂和3D打印夹爪，实现全向移动与物体抓取操作的一体化硬件集成。<br>
◆ 以ESP32自定义PCB和NVIDIA Jetson Orin NX构建分层电子系统，兼顾实时控制与高层计算处理。<br>
◆ 融合Hector SLAM、A*路径规划和YOLO实时目标检测，并利用多传感器数据实现鲁棒导航与可靠避障。<br>
系统在类工业场景中验证了自主导航、物体处理和任务执行能力，体现了有效的软硬件协同集成。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22235">CoSphere-SLAM: Multi-Agent Panoramic Gaussian Splatting SLAM with Spherical Loop Closure</a><p>CoSphere-SLAM是首个面向全景相机的多智能体高斯泼溅SLAM框架，面向搜索救援、建筑巡检和仓储自动化中的密集协同建图。它针对全景智能体任意3D朝向下的重叠观测、对称房间中相互一致的假闭环、连续单目尺度漂移及短基线深度噪声等难题。<br>
◆ 提出球面闭环：在SO(3)上通过快速傅里叶相关对齐球面特征，并以全局Sim(3)一致性拒绝对称假闭环。<br>
◆ 提出方向性全局优化：求解逐关键帧Sim(3)位姿图并用对数尺度正则，分离光流平移方向与深度幅值以校正尺度漂移。<br>
◆ 提出全向高斯融合：按关键帧相似度变换高斯，并在最大射线响应处渲染高斯，联合优化位姿与地图。<br>
室内和跨会话多智能体全景基准实验表明，该方法在单智能体和多智能体方法中取得领先的轨迹精度与渲染质量。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.21143">WinDEX: Metric 3D Hand Motion Reconstruction in the Wild for Dexterous Teleoperation and Policy Learning</a> · <a href="https://fruitrabbit.github.io/WinDEX/">代码</a><p>WinDEX面向野外低成本、大规模人手操作数据采集与度量三维重建，提出覆盖采集、标注、网络和部署的完整系统。<br>
◆提出几何-时间优化，从野外第一视角双目视频生成度量三维手标注，并结合视觉惯性SLAM实现世界坐标系重建。<br>
◆构建WinDEX-Net端到端鱼眼原生网络，融合标定双目、局部细节和时间上下文，并通过模型辅助标注与重训练形成数据-模型飞轮。<br>
◆利用蒸馏模型同时支持离线重建和因果流式推理，服务强化学习与实时遥操作。<br>
◆设计低成本CyberCap双目惯性采集设备，构建WinDEX-Hand数据集，含1000小时训练标注，以及留出的野外人工标注2D评测集和独立光学动捕评测集。<br>
实验显示离线重建达43.61 FPS、因果流式达171 FPS，野外重投影误差14.5像素、世界关节误差37.29毫米，强化学习成功率分别为WiLoR和HaWoR参考的7.6倍和3.6倍，并实现实时臂手遥操作。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20925">Improving Radio SLAM via Information Sharing: Collaborative Performance Bounds</a><p>本文面向6G ISAC时代的密集车辆环境，研究多用户设备与环境路标/目标联合估计的协作无线电SLAM性能极限。<br>
◆推导了集中式多UE蜂窝无线电协作SLAM的后验克拉美-罗界，能够刻画UE数量、几何构型及不同观测能力对定位与建图的影响。<br>
◆揭示了信息共享性能随UE密度变化的缩放规律和收益递减区间，给出与估计器无关的协作建图与定位性能极限。<br>
◆通过车辆场景数值结果验证了所提框架，并证明其相对单UE无线电SLAM具有显著性能增益。<br>
◆该框架可为协作无线电SLAM的UE部署、信息共享策略和系统设计提供理论支撑。<br>
总体而言，论文将信息共享引入无线SLAM性能界限分析，突出了多UE协作在6G感知通信融合中的潜力。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20570">OrthoMark: Place Recognition with Point-Anchored Orthographic Height Mark</a><p>本文提出免训练的OrthoMark激光雷达地点识别方法，其核心原则是仅通过两帧扫描中来自同一几何表面的特征进行比较。<br>
◆创新点一是采用BEV极坐标傅里叶谱进行平移旋转不变的候选检索，每关键帧描述子仅1.9KB。<br>
◆创新点二是通过相位相关估计平面位姿，并用点锚定高度柱逐单元验证，每个BEV单元以16位掩码记录自身返回高度。<br>
◆创新点三是同会话内按两扫描距离计算的传感范围预期重叠，对高度柱评分加权。<br>
论文揭示高度信息在验证中有效，但在检索中会因距离依赖的垂直视场裁剪而误导全局键。<br>
在KITTI单机器人免训练且无3D配准方法中AP最高，多机器人序列匹配或超过RING++且描述子仅其1/350，并在所有测试中比BEVPlace++闭合更多机器人间回环。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20568">sqrtVINS-Based 360 Visual-Inertial SLAM Systems: Hilti-Trimble SLAM Challenge 2026 Entry</a><p>本文提出一套仅依赖双鱼眼图像与IMU的360视觉惯性SLAM系统，面向Hilti-Trimble 2026挑战赛的长室内复杂场景。<br>
◆ 采用低光增强与静态/动态掩码预处理，提升暗区和动态环境下输入质量。<br>
◆ 前端基于sqrtVINS，融合SuperPoint特征、ELSED线特征与LightGlue匹配实现局部里程计。<br>
◆ 后端基于GTSAM构建紧耦合因子图，结合SALAD全局描述子与视觉BA进行轨迹优化。<br>
◆ 提出局部到全局无结构BA、紧正则内外参精化，并利用相机基线与跨视图约束进行全局尺度调整。<br>
实验表明该方法在多个室内序列中与楼层平面图对齐良好，且流程可在给定ROS2工作空间中复现。</p></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2611.19095">DEFDVO: Deformable Deep Visual Odometry for Equirectangular Images</a> · <a href="https://github.com/BurakSevsay/DEFDVO">代码</a><p>DEFDVO提出一种直接面向等距柱状投影（ERP）全景图像的基于图像块的深度视觉里程计方法，系统缓解纬度相关畸变、边界接缝和极区采样偏差。<br>
◆采用球面几何先验初始化的可变形特征提取，将球面先验与学习到的采样偏移结合，以更好适应全景畸变。<br>
◆实现端到端接缝感知估计，保持ERP图像左右边界连续性，减少人工接缝影响。<br>
◆设计球面梯度图像块选择策略，降低极区过采样偏差并改善特征分布均衡性。该方法仅用合成TartanAirV2 ERP数据训练，却在TartanAirV2评测上将最佳先前方法的平均绝对轨迹误差从0.201米降至0.042米，提升4.8倍，并在真实360DVO基准两个划分上取得最低平均ATE。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16472">RGB-D SLAM on the Edge: Benchmarking and Profiling RTAB-Map and ORB-SLAM3 on the Raspberry Pi 5</a><p>本文在 Raspberry Pi 5 上系统评测并剖析 RTAB-Map 与 ORB-SLAM3 的 RGB-D SLAM 性能，弥补 ARM 边缘板上标准 RGB-D SLAM 运行数据不足的问题。<br>
◆ 构建了覆盖 6 个 TUM RGB-D 序列、3 种分辨率的基准，逐次记录跟踪覆盖率、轨迹误差、每帧耗时、内存、CPU 负载和温度，并开展阶段级与函数级剖析。<br>
◆ 通过每帧处理配置揭示 RTAB-Map 前端耗时 38–74 ms、全流程 150–462 ms，而 ORB-SLAM3 为 13–45 ms 和 26–62 ms，并定位 RTAB-Map 主要开销来自默认无界增长的位姿图优化。<br>
◆ 发现 ORB-SLAM3 的局部 BA 开销与跟踪相当但并行执行，且四分之一分辨率下两者多在多数序列丢失跟踪；丢失跟踪的运行更早结束且保留位姿误差更低，因此时间与精度必须结合覆盖率解读。<br>
实验表明计时重复性为 1–5%，但相同运行轨迹误差可差 27%，两系统精度差异尚不 conclusive，且全程未发生热降频。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.12038">DPGS-SLAM: Diffusion-Prior and Provenance-Aware Monocular Gaussian Splatting SLAM for Dynamic Visual Sensing</a><p>DPGS-SLAM提出一种面向动态场景的单目RGB高斯泼溅SLAM框架，在动态观测污染跟踪与建图、且剔除动态会导致遮挡静态背景缺失的情况下实现稠密建图。<br>
◆ 采用光流运动发现与SAM2时序一致掩码传播识别动态区域，降低动态物体对SLAM稳定性的影响。<br>
◆ 设计异步扩散背景补全机制，对关键帧遮挡区域用微调扩散修复模型生成合理背景，并由Metric3D v2预测度量深度初始化临时高斯图元。<br>
◆ 引入provenance-aware高斯建图，用来源标签区分生成图元与观测支持图元，生成内容不参与相机位姿估计和观测地图优化。<br>
◆ 当原遮挡背景可见时移除合格生成图元，并由真实RGB观测和预测深度独立初始化观测支持图元，实现临时补全到真实观测的替换。<br>
实验表明其在TUM和BONN上取得有竞争力的跟踪精度，ATE RMSE分别为1.2 cm和2.7 cm，并在StaDy4D上仅用单目RGB较WildGS-SLAM平均PSNR提升4.60 dB。</p></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.15429">IncR-3DSGG: Incremental Posed RGB Image Based 3D Scene Graph Generation via Privileged Depth Supervision</a><p>IncR-3DSGG提出一种仅依赖带位姿RGB图像的增量式3D场景图生成框架，推理阶段无需深度传感器或重建几何。<br>
◆将深度/3D几何仅作为训练期特权监督，使模型在推理时摆脱深度传感限制。<br>
◆设计参数化关系预测器PRP，从2D视觉特征与2D几何线索估计物体间距离和相对角度。<br>
◆利用位姿图优化PGO跨视图融合学习到的成对测量，恢复度量落地的3D物体位置并增量构建全局一致场景图。<br>
在真实3RScan数据集上，该方法取得52.2平均物体召回和30.8平均谓词召回，显著优于MonoSSG的27.0和17.6，且推理不使用深度或重建几何。<br>
结果表明，仅凭带位姿RGB图像即可预测物体关系并获得度量一致的3D场景图表示。</p></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.14250">CFAR Detection on Non-Coherently Integrated Angular Maps for mmWave Radio SLAM</a><p>本文针对毫米波波束扫描双基地ISAC的SLAM多径检测，指出现有CFAR基于I/Q数据立方体，不适用于非相干积分后的角度功率图。<br>
◆推导了面向非相干积分角度功率图的改进CFAR检测器，修正后积分噪声统计与标准CA-CFAR假设的差异。<br>
◆提出多单元CUT表述，以更好适配实际检测需求并提升CFAR实用性。<br>
◆设计十字形训练窗，在考虑旁瓣结构的同时显著降低计算开销。<br>
基于60 GHz室内实测和snapshot-SLAM评估，所提CFAR较SVD检测器将整体定位RMSE从0.30 m降至0.24-0.26 m，NLOS场景提升最大。<br>
多单元非相干检测器进一步降低复杂度且不损失定位精度，表明其适合实际多径无线电SLAM。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.12452">V3DSAM: Semantic-Geometric Loop Verification and Geometry-Anchored Persistent Instance Mapping for Feed-Forward Dense SLAM</a><p>本文提出V3DSAM，一个面向长序列前馈稠密SLAM的开放词表语义稠密SLAM系统，用于解决跨视角关联不可靠问题。系统将VGGT-SLAM 2.0的前馈几何估计与SAM3的开放词表语义观测相结合，在场景和物体两级建立物理对应。<br>
◆提出语义—几何双尺度回环验证，利用像素级双向重投影和物体级三维空间对应识别假回环，且无需访问骨干网络内部特征。<br>
◆提出几何锚定的持久实例建图，在优化后的全局坐标系中以类别约束的三维连通性定义物理实例，并在不进行帧间身份传播的情况下分配全局ID。<br>
在TUM RGB-D上该验证器拒绝了全部四个假回环候选，在长序列ScanNet上提升了实例身份一致性。因此，V3DSAM降低了对骨干内部特征和时序ID传播的依赖，增强了长期跨视角关联的鲁棒性。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11934">Scale-Consistent Monocular Fisheye Visual Odometry via Spherical Bundle Adjustment-Guided Unsupervised Depth Learning</a><p>本文提出S²D-FVO单目鱼眼视觉里程计框架，将球面光束法平差SBA与无监督深度学习结合，以提升长轨迹尺度一致性和深度估计精度。<br>
◆ 采用基于球面对数映射的切线空间角度重投影残差，使残差在两个切向均保持敏感且范数等于标量角度残差，克服像素残差非均匀及一阶线性化方向不敏感问题。<br>
◆ 在SBA中引入基于中值深度的尺度正则项，约束重建尺度。<br>
◆ 用SBA在无监督深度学习中替代位姿估计网络以提供更可靠相对位姿，并用训练后的深度网络为SBA提供尺度参考，迭代提升尺度一致性并细化三维路标。<br>
在多个公开数据集和两个新采集大规模数据集上的实验表明，该框架在深度与轨迹估计精度上优于代表性现有方法，且适用于不同相机模型。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11845">Prop-WRF: Proposal-Guided Wireless Radiance Field for Scalable Multi-Frequency Outdoor Channel Frequency Response Prediction</a><p>本文提出Prop-WRF，一种面向大规模多频户外场景、由提案网络引导的WRF，用于从接收机位置与多径方向先验预测多子载波CFR，并在仿真中提升预测精度与训练稳定性。<br>
◆ 设计轻量提案网络，通过主网络在线蒸馏学习虚拟锚点占用密度，并迭代引导重采样集中在潜在VA区域。<br>
◆ 主网络在细化区间上预测复数辐射，并借助解析传播模型合成多子载波CFR。<br>
◆ 仅在辐射分支引入频率编码，使单一模型联合学习跨子载波共享的VA几何与频率相关复数辐射。<br>
◆ 提出阶段式混合归一化损失和区间权重正则，增强弱信道监督并抑制虚假VA峰。<br>
◆ 构建多径SLAM前端，细化接收机状态与路径关联，为训练提供几何一致先验。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11825">ACROSSVAM3.0: Resource-Bounded 4D Scene Construction and Adaptive Surface Association</a><p>AcrossVAM3.0提出一种资源受限的离线4D场景构建系统，可将文本、图像或单目RGB视频转换为带版本的点表示，并在单GPU上顺序运行冻结组件。<br>
◆该系统用无神经参数的协调层统一更新相机、点和轨迹，实现地图修正与多模块坐标一致。<br>
◆它引入多假设自适应表面链（MHAC），保留多个候选匹配及显式缺失状态，以兼顾局部表面精度与长程跟踪覆盖。<br>
◆在冻结协议下，系统最高采样GPU占用17.14 GB，16场景均获4D重建、15个获非空SLAM地图。<br>
MHAC在十视频留出集将Average Jaccard较仅位置基线提升0.1394，并在265个RoboTAP视频上取得平均配对增益0.0610。<br>
结果支持资源受限场景构建和外部跟踪增益，但不确立度量尺度、语义身份或高保真新视角渲染。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.08100">An Integrated Open-Source Stack for Vision-Based Autonomous Navigation of Wheeled Rovers</a><p>本文提出一个面向轮式巡视器视觉自主导航的开源ROS 2集成栈，实现箭头跟随、到达终端锥并自主返回的完整任务。该系统贯通YOLOv8n检测与几何方向/距离/方位估计、RGB-D SLAM、轮式惯性状态估计、运动学感知规划、行为树任务管理和STM32执行，并公开软件、配置、标注数据集、训练权重与评估日志。<br>
◆以标准接口分离可复用自主性与硬件层，并提供支持低速巡视器的比例路径跟随插件。<br>
◆在478张留出图像上实现mAP@0.5为0.720，优于共享协议下的OpenCV基线，Jetson Orin NX感知延迟25 ms。<br>
◆通过三次室内外任务验证标记引导导航与无操作员运动指令的自主返回，且未报告碰撞。<br>
◆记录现场集成失败与修正选择，同时指出物理导航误差和可靠性仍需重复仪器化试验量化。</p></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11169">Map2SLAM: From Streaming Map Prediction to Real-Time SLAM</a> · <a href="https://robbyant-research.github.io/Map2SLAM/">代码</a><p>Map2SLAM 将冻结的流式3D基础模型作为几何观测源，把其在线预测转化为外部持久SLAM状态的可修正观测，从而解决流式预测发出后无法通过回环纠正漂移的问题。<br>
◆ 仅训练轻量检索头并保持LingBot-Map冻结，在模型推理接口上构建SLAM，降低适配成本。<br>
◆ 前端用因果流式推理跟踪每帧并筛选关键帧写入持久状态，后端异步选择历史帧重观测并在线校正轨迹。<br>
◆ 通过带新上下文的联合重推理生成回环与分段观测，回环在线纠偏、分段观测在序列后细化稠密几何。<br>
◆ 所有调用共享每图一次帧编码，缓存特征同时用于回环检索，频繁重调用不增加额外编码开销。<br>
在KITTI、VBR和Oxford Spires上达到SOTA，平均ATE较最佳未标定基线降低40%以上，并在RTX 5090D上以518×154分辨率保持超过28 FPS实时跟踪。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.12949">Maze Runner: Autonomous Maze Navigation with Line-Based Localization and Control Barrier Functions</a><p>Maze Runner是一套面向稀疏重复几何、狭窄走廊及定位/地图误差下安全控制的端到端C++/ROS 2自主导航栈，并在Gazebo仿真ROSbot XL上验证。<br>
◆ 提出带逐线不确定性的RANSAC与总体最小二乘墙线前端，同时支撑基于线地图的EKF定位和在线建图的EKF SLAM。<br>
◆ 在膨胀占据栅格上集成A*与视线捷径，并提供仅前向Hybrid A*的在线规划方案。<br>
◆ 将NMPC跟踪与基于世界坐标系LiDAR点的离散时间CBF结合，保障机器人远离墙壁和未建图障碍物。<br>
◆ 将算法置于无ROS依赖、单元测试的核心库中，并提供单环境可复现全栈，仿真实现1.0 cm定位RMSE、24 cm SLAM RMSE、6 ms规划与平均11.7 ms的NMPC求解。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.10239">DASH-SLAM: Calibration-Free Metric Monocular SLAM via Depth Scale Propagation</a><p>本文提出DASH-SLAM，一种无需任务特定微调、无需标定的单目度量SLAM系统，将预训练Depth Anything 3的度量深度预测集成到共享关键帧位姿图中。<br>
◆ 利用共享锚点图像处的深度比值推导尺度校正，并在连续重建间累积，同时用阻尼因子控制其影响。<br>
◆ 尺度校正统一重缩放里程计平移、回环约束和地图几何，从而保持跨重建一致的度量尺度。<br>
◆ 在无需额外标定或微调的情况下实现度量单目SLAM，兼顾数据关联与尺度传播。<br>
在TUM、Replica和7-Scenes上，DASH-SLAM优于现有方法，并通过刚性与相似对齐区分度量尺度保真度和至尺度精度。<br>
在Unified Autonomy Stack野外数据集的隧道、雾和冰湖等四个感知退化序列上，DASH-SLAM优于基础模型SLAM最先进方法，并在经典SLAM失效时保持跟踪。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.00482">A Straight Line Is Not a Camera Pose: Auditing Short-Clip Pose Benchmarks</a><p>论文系统审计短片段相机位姿基准，发现按Sintel协议，不使用图像的匀速直线预测平均ATE竟优于11个近期模型中的10个，揭示ATE对齐会掩盖几何错误。作者进一步证明ATE将匀速预测映射到真路径最佳拟合线，使直线仅得分回归残差，并提出残差信噪比准则预测直线化何时降低ATE，在多数模型-片段对上成立且能区分Sintel与其他数据集；同时指出仅位置对齐忽略相机朝向，旋转30度可保持ATE不变却恶化重投影，低ATE不等于好几何。<br>
◆ 揭示无图像匀速直线可击败多数近期模型的ATE异常，并给出基于残差信噪比的解释与预测准则。<br>
◆ 证明位置仅对齐忽略朝向，低ATE可能对应更差重投影几何。<br>
◆ 提出pose-anchored ATE，用预测朝向拟合对齐旋转，更好反映几何误差且仅增加约0.06毫秒开销。<br>
◆ 在新指标上正确排序图像无关参考与模型、跟踪旋转和直线化下的重投影误差，并基本保留模型顺序。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06308">Scale Anchoring via Implicit Semantics and Sequence-Consistent Loop Closure for VGGT-Based SLAM</a><p>本文在VGGT-SLAM 2.0基础上提出固定根尺度锚定与短序列辅助的直接回环连接，以缓解独立子图尺度漂移和跨子图测量不一致问题。<br>
◆ 利用SALAD选取初始子图与每个合格新子图间的图像对，通过联合VGGT推理中的隐语义几何线索提供仅尺度锚定，同时保留原有重叠链。<br>
◆ 回环阶段用邻近图像对做一致性检查和平移尺度对齐，每个接受候选只在现有中心帧节点间加入一个鲁棒Sim(3)因子，无需辅助回环子图。<br>
◆ 设计短序列一致性检查以审计回环候选，可额外拒绝视觉重叠但几何不一致的图像对，并区分长程尺度锚定、回环连接选择与候选验证各自的贡献。<br>
在17个序列上，9个TUM序列平均Sim(3) ATE由0.1018降至0.0451米；全部7个无回环模块消融均因锚定受益，Clio三场景固定回环比较也显示直接连接优于辅助子图流程。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04397">Auditing Targetless Camera-LiDAR Extrinsic Correction before Recursive Use</a><p>本文研究无目标相机-LiDAR外参校正能否在递归使用前，分别审计校正质量、置信度排序和递归风险后再被下游接纳。作者提出log-disjoint协议，在Argoverse 2合成外参漂移上评估各阶段，并将跨数据集与里程计实验限定为有界诊断。<br>
◆ 核心创新是把校正质量、置信度排序和递归污染风险拆成可独立审计的环节，而非直接放行校正结果。<br>
◆ 通过零注入检查、求解器分歧AUROC及最终系统角色实验，给出校正收益与风险不匹配的反例和边界证据。<br>
实验显示单帧Canny在温和档有害，多帧虽改善严重档旋转2.52度却使平移变差0.177米且联合误差改善为负，风险覆盖操作点未获验证；15日志中保守策略不接纳候选而等同Raw，Always-correct反而增大轨迹误差。因此论文贡献是建立可审计分离的思路并揭示不可直接部署，尚未证明校准门、正里程计或SLAM收益、地图一致性和闭环安全。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04358">EndoS3:Endoscopic Semantic Splatting SLAM</a><p>EndoS3提出一种基于高斯泼溅的语义SLAM框架，用实例掩码统一引导内窥镜场景的相机跟踪、可变形重建与语义建图。<br>
◆ 设计实例级运动分解模块，在补偿相机运动后依据残差光流并考虑流噪声与邻域实例运动比较，区分静态和动态实例。<br>
◆ 采用静态高斯进行相机跟踪，并为每个动态实例构建带独立控制节点和变形网络的实例感知warp field。<br>
◆ 提出语义节点分配模块，按实例尺寸和非刚性程度在固定节点预算下动态重分配建模资源。<br>
◆ 构建CRCD++离体胆囊切除数据集，提供RGB-D帧、相机位姿和实例标注，支持完整语义SLAM评估。<br>
实验表明EndoS3在CRCD++和SemSup上的跟踪、重建与语义建图均优于现有通用及手术语义SLAM方法，并验证语义感知运动与变形建模的关键作用。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03932">CoReMatch: Recurrent Continuous Coordinate Refinement for Real-Time Robotic Feature Matching</a><p>论文针对现有半稠密匹配器在固定网格上预测置信度、对应点受限于预定义位置且高分辨率网格成本高的问题，提出CoReMatch实时机器人特征匹配框架。其核心贡献是直接在连续坐标空间中迭代细化对应关系，而非预测离散置信图，从而逐步提升匹配定位精度。<br>
◆ 创新性地采用循环连续坐标细化范式，使对应点能够摆脱固定网格限制并在连续空间中优化。<br>
◆ 在粗阶段使用深度聚合Transformer捕获全局上下文并迭代更新对应坐标，增强全局匹配能力。<br>
◆ 设计轻量级回归头进一步锐化定位，在保持高效的同时提升连续坐标估计精度。<br>
实验表明CoReMatch在室内外基准上实现精度与效率的良好平衡，精度超过Efficient LoFTR，且在嵌入式边缘硬件上运行速度超过其10倍。这些结果说明循环坐标细化是一种高效、可扩展的实时机器人特征匹配方案。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.02051">UniGS-SLAM: Monocular Gaussian SLAM with Enhanced Geometry and Open-Vocabulary Semantics</a> · <a href="https://3dagentworld.github.io/UniGS-SLAM/">代码</a><p>UniGS-SLAM是一种仅依赖RGB的单目语义SLAM框架，核心在于将开放词汇语义与高斯重建解耦，同时保留二者的双向交互。<br>
◆ 利用基础模型先验增强单目深度估计与位姿估计，提升无RGB-D输入下的跟踪和重建稳定性。<br>
◆ 将语义观测融合到带观测来源的独立稀疏体素地图中，使几何更新后可回溯并修订历史语义证据。<br>
◆ 以融合语义指导高斯过滤和局部表面细化，实现语义与几何重建的相互促进。<br>
在Replica、ScanNet和KITTI-360上，该方法在RGB-only方法中取得领先的跟踪、渲染和几何重建性能，并具备较强的开放集语义建图能力，同时相比最快对比语义SLAM基线实现2.37倍重建加速。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.01937">Spade-SLAM: Sparse Correspondence Anchors for Dense Self-Supervised Visual SLAM</a> · <a href="https://github.com/JulianPSchmitt/Spade-SLAM">代码</a><p>Spade-SLAM是一种自监督稠密视觉SLAM框架，能在零样本设置下显著缩小与监督方法的性能差距，并提供无需真值位姿和深度标签的标签高效替代方案。其核心是提出稀疏到稠密互补训练机制，用稠密光度信号与稀疏特征匹配信号共同优化。<br>
◆ 无需显式真值位姿和深度标签即可实现高保真跟踪，降低对全监督预训练的依赖。<br>
◆ 以基于图像变换的光度损失提供稠密训练信号，保持稠密自监督学习能力。<br>
◆ 从图像特征匹配中构造稀疏对应损失，稳定优化并抑制模糊区域的漂移。<br>
实验表明该方法相较现有自监督基线显著提升鲁棒性与精度，已接近使用显式位姿和深度监督的SLAM系统，代码将公开。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.01543">GSExplorer: Interactive World Generation with a Persistent 3D Gaussian World State</a><p>GSExplorer提出以持久3D高斯世界状态为核心的生成—重建框架，用于长时程交互式世界生成，并兼顾局部控制与场景一致性。<br>
◆ 每一步由当前3DGS场景向条件驱动视频生成器提供多模态渲染条件，并通过独立的Relative Ray Encoding分支注入相机几何，从而增强视角控制。<br>
◆ 将生成视频反馈至基于SLAM的重建后端，引入不一致性过滤防止冲突内容污染场景，并用跨块光束法平差提升多次生成间的空间对齐。<br>
◆ 设计复现3DGS外推退化过程的数据构建管线，产出29.3万对退化多模态渲染与真实目标视频训练对。<br>
◆ 在WorldScore单步与三步评估中取得最佳综合性能，单步外推相机控制得分达99.07，并在481帧离开—返回滚动中展现强回访一致性，验证持久3D世界状态对持续探索的价值。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.01491">Spectral-Convolutional Factorized Transformer for Joint Multipath Parameter Estimation: Applications to mmWave Positioning and Radio SLAM</a><p>本文针对现有学习式信道估计偏重通信目标、较少显式估计多径几何参数的问题，提出谱卷积因子化Transformer（SCFT），从含噪复信道估计和物理波束对描述符中联合检测与分类LoS/NLoS多径，并估计时延、AoA和AoD。<br>
◆ 将局部谱卷积引入多径特征提取，增强含噪复信道中的局部谱结构建模能力。<br>
◆ 设计置换等变波束集注意力，适应波束对描述符的集合特性并保持排列等变性。<br>
◆ 采用查询式Transformer解码器统一完成多径检测、LoS/NLoS分类及多参数回归。<br>
在真实射线追踪数据上，SCFT较最强基线ResNet将GOSPA误差降低13.4%，并在独立快照定位和无线电SLAM中分别将位置RMSE降低18.5%和65.0%。<br>
结果表明，显式恢复多径几何可显著提升下游定位与建图性能。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41768">Visual-Inertial RGB-D SLAM with Encoders for a Differential Wheeled Robot</a><p>本文针对现有VIO方法开源少且在实际中易因特征点临时缺失和快速运动失败的问题，提出利用轮式编码器增强视觉惯性RGB-D SLAM的鲁棒性。<br>
◆提出编码器的生成式测量模型，用于克服纯视觉SLAM的临时失效。<br>
◆推导基于编码器测量的最大后验估计表达式及优化所需的雅可比矩阵。<br>
◆构建紧耦合的视觉-惯性-编码器RGB-D SLAM系统，实现多传感器融合状态估计。<br>
在自建数据集上的实验表明，该系统可在实时运行下获得约2-7厘米RMSE的准确且鲁棒的状态估计。<br>
作者还公开了源代码和包含编码器信息的数据集，便于复现与验证。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41602">DrawSplat: Atlanta World-Guided Implicit Gaussian SLAM for Indoor Reconstruction</a><p>本文提出DrawSplat，一种面向室内重建的Atlanta World引导隐式高斯SLAM框架，以“先勾结构、再填细节”的绘画式流程联合显式点线几何与隐式神经高斯。<br>
◆ 采用点线联合跟踪统一估计相机位姿、稀疏几何与重力方向，增强弱纹理和大平面场景下的跟踪鲁棒性。<br>
◆ 利用Atlanta World先验中的共享重力分量从跟踪线推断结构平面，并将其转化为对高斯中心与法向的可微正则项，抑制漂移、厚度伪影和法向噪声。<br>
◆ 设计锚点式隐式神经高斯表示与自适应结构采样，把高斯容量分配给结构信息丰富区域，提高紧凑性与效率。<br>
◆ 通过显式点线“草图”与隐式高斯“上色”的协同，兼顾高保真渲染和连续几何细节。<br>
多数据集实验表明，DrawSplat在Gaussian SLAM中实现鲁棒跟踪、高保真渲染和强几何重建，并在质量、效率与模型大小间取得实用平衡。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.41065">Stochastic Linesearch Methods for Stochastic Variational Inequality Problems: Parameter-Free Schemes and Non-Monotone Variants</a><p>论文针对现有随机变分不等式方法依赖Lipschitz常数、步长受限且性能可能较差的问题，提出无需参数知识的随机线搜索框架。<br>
◆ 提出周期重启线搜索的随机外梯度法SEG-LS，可求解伪单调和单调随机变分不等式。<br>
◆ 新方法产生的步长既不单调，也无需预先知道Lipschitz常数L，实现参数自由。<br>
◆ 理论上，SEG-LS在期望残差范数不超过ε时达到迭代复杂度O(ε^-2)、样本复杂度O(ε^-4)，单调情形分别改进为O(ε^-1)和O(ε^-2)。<br>
◆ 进一步提出周期重启的有偏随机线搜索法B-SLAM，用于严格余正条件下的非单调随机变分不等式，复杂度为O(ε^-2)和O(ε^-4)。<br>
◆ 初步数值实验验证了所提方法的有效性并展示出良好应用潜力。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38141">SKiD-SLAM: Resource-Aware Distributed Multi-Robot LiDAR SLAM for Planetary Missions with Field Deployments at Analog Sites</a> · <a href="https://sparolab.github.io/research/skid_slam/">代码</a><p>本文提出SKiD-SLAM，一种面向行星探索的分布式多机器人LiDAR SLAM系统，目标是在严重通信受限、机载计算受限且无中心基础设施的环境中协同建图。<br>
◆ 系统调研实际行星任务的通信与计算预算，并据此选择适配模块完成机器人间地点识别、相对位姿估计和分布式轨迹融合。<br>
◆ 在部署前结合类行星环境公开数据集和基于NASA JPL开源漫游车的模拟器完成系统验证。<br>
◆ 在韩国济州岛熔岩管洞穴和延川KICT行星模拟地形分别用轮式漫游车与四足机器人开展实地任务验证。<br>
结果表明，SKiD-SLAM能在250 kbps机器人间通信预算内可靠执行分布式多机器人LiDAR SLAM，验证了其在挑战性野外条件下的可行性，并公开了代码与现场数据。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37947">A Stochastic LineseArch Method (SLAM) for Minimizing Expectation Residuals: Weakening Boundedness of Gradient</a><p>本文为随机线搜索方法SLAM建立非凸复合随机优化的收敛保证，并在更弱假设下保持原分析的迭代与样本复杂度阶数。该分析不要求真实梯度有界，也不要求凸非光滑项r满足Lipschitz连续性。在采样梯度一致Lipschitz连续、无偏且方差一致有界，且小批量与迭代预算成比例时，SLAM达到期望近端梯度残差范数不超过ε的迭代复杂度O(ε^-2)与样本复杂度O(ε^-4)。<br>
◆ 弱化真实梯度有界性假设，在无梯度有界条件下仍证明收敛。<br>
◆ 去除凸非光滑项r的Lipschitz连续性要求，扩大方法适用性。<br>
◆ 在更弱假设下保持原复杂度阶，并以期望近端梯度残差给出明确收敛保证。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37111">RAVEN: A Unified Active SLAM System for Rapid Autonomous Visual Exploration with Aerial Robots under Localization Uncertainty</a><p>本文提出RAVEN，一个面向四旋翼机器人在定位不确定性下快速自主视觉探索的统一主动SLAM框架，系统性地将定位不确定性纳入探索规划。<br>
◆ 统一识别前沿与主动回环候选并生成全局巡回候选，在同一框架中权衡探索未知区域与利用已访问区域进行主动回环。<br>
◆ 设计分别量化探索效率与定位精度的效用向量，并引入0到1的优先级参数选择最终巡回，使系统可按任务偏好自适应调整性能。<br>
◆ 提出基于在线Fisher信息场的感知感知导航规划器，实时生成平滑执行轨迹以最小化视觉状态估计误差。<br>
◆ 基准测试表明其优于现有主动SLAM方法，并通过定制双目惯性四旋翼的全机载实地实验验证了挑战环境下的实用性。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36876">HoloRecon: Incremental Reconstruction of Long-Range Panoramas with Global Consistency</a> · <a href="https://zhuoxiaoli.github.io/HoloRecon_page/">代码</a><p>HoloRecon提出一种面向长序列全景的增量重建框架，将ORB稀疏全景建图前端与微调前馈模型耦合，实现长距离重访下的全局一致位姿估计与稠密建图。<br>
◆利用前馈模型预测的局部几何对远距离重访特征匹配进行3D验证，从而在重复结构和部分重叠困难时建立长程相机约束。<br>
◆使用稀疏地标校准预测深度，并将验证后的连接加入全局位姿图优化，再用校正位姿更新稠密几何。<br>
◆构建PanoRecon七场景基准，包含重复建筑、大小回环及参考相机位姿和LiDAR几何，用于评估全局一致性。<br>
实验表明，该方法在评估方法中取得最低平均绝对轨迹误差和较高F-1 Score。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36853">LingGS: Decoupling Feed-Forward Geometry Prediction from Camera Tracking for High-Fidelity Gaussian SLAM</a><p>本文提出LingGS，一种面向单目RGB高斯泼溅SLAM的在线系统，在有限优化预算下兼顾高质量重建与响应式相机跟踪。<br>
◆将前馈几何预测与相机跟踪解耦，用显式几何跟踪替代学习式相机预测以提升跟踪精度。<br>
◆采用冻结的流式3D基础模型作为虚拟RGB-D传感器，从单目视频提供深度估计。<br>
◆设计显式几何求解器，通过特征重投影估计相机运动。<br>
◆构建流式高斯建图器，将观测融合为稠密场景表示。<br>
◆验证几何跟踪可跨代表性流式几何骨干提升位姿精度，体现方法普适性。<br>
实验表明其在室内外数据集上显著提升重建质量，单RTX 4090约7 FPS，吞吐量为对比SLAM系统的2至3倍。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36454">SVIn+: Multi-Modal Framework for Robust Underwater State Estimation using 3D Sonar, Visual-Inertial, Water-Pressure, and DVL</a> · <a href="https://cmburgul.github.io/projects/svin+/">代码</a><p>本文提出SVIn+，一个融合IMU、相机、水压传感器、DVL与紧凑型3D声纳的AUV鲁棒状态估计多传感器框架。该工作扩展开源视觉惯性SLAM系统SVIn，将水压与DVL测量紧耦合进非线性优化，以提升估计精度。<br>
◆ 将水压和DVL观测集成到紧耦合非线性优化中，扩展SVIn并改善状态估计。<br>
◆ 设计层次化架构，将KISS-ICP解耦前端估计作为因子图中的相对位姿因子，从而利用3D声纳结构信息并保持计算效率。<br>
◆ 通过沉船与珊瑚礁实地部署验证漂移抑制和全局一致性，并公开代码与数据集以促进水下多模态融合研究。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.36312">SG^2SLAM: Spatial Geometry-Informed 3D Gaussian Splatting SLAM for Monocular Outdoor Navigation</a><p>本文提出SG^2SLAM，一种面向单目户外导航的空间几何引导3D高斯泼溅SLAM，旨在解决逐帧2D-3D关联将跟踪误差吸收进地图并引发级联退化的问题。<br>
◆ 采用流式空间几何，以块级度量先验替代逐帧跨维对应，从同一来源同时监督跟踪与建图，减少误差累积。<br>
◆ 设计射线条件3DGS核，为每个图元增加视角方向子空间，使其感知单目相机视点并增强几何表达。<br>
◆ 联合优化空间几何与相机位姿，保证地图和轨迹的全局一致性。<br>
在KITTI和Waymo Open数据集上，该方法在单目户外导航任务中优于逐帧关联基线。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35642">VPR-Space: A Benchmark for Visual Place Recognition in Space Analog Domains</a> · <a href="https://github.com/rfechner/VPR-Space}$">代码</a><p>本文提出VPR-Space，一个面向太空类比域（SAD，即类似月面或火星地表的地球环境）的视觉位置识别基准，用于评估现有VPR在特征稀缺的外星表面环境中的能力。<br>
◆ 构建了基于现有太空类比域数据的16个VPR数据库-查询数据集，系统覆盖环境、视角变化和光照条件等多类挑战。<br>
◆ 提出一种面向下游SLAM价值的VPR真值生成方法，不再仅以固定位姿阈值判定是否同一地点，而要求匹配对后续相对位姿估计能提供有价值的位姿估计。<br>
◆ 通过集成多种先进相对位姿估计器生成真值矩阵，避免在SLAM系统中闭环评估VPR的开销与限制，并据此定义基准评价目标。<br>
论文评估了九种先进VPR方法，结果显示现有方法仍有明显提升空间，并指出了未来研究方向。<br>
作者还发布了该数据集的预发布版本，便于社区复现和后续研究。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.34845">PosePlaner: Denoising Any Feed-Forward Pose Predictor from Pairwise Planar Geometry</a><p>PosePlaner针对DUSt3R、VGGT等前馈位姿预测器将对应、几何与位姿纠缠于单次前向、测试时缺乏几何纠正机制的问题。其核心贡献是重新建立对应关系与位姿之间的经典耦合，把位姿精化建模为条件生成问题。<br>
◆ 用flow matching将粗几何匹配和初始位姿作为条件，生成并融合多个位姿假设为单一精化结果。<br>
◆ 提供RANSAC投票的连续、数据驱动类比，使测试时可利用几何证据纠正前馈预测。<br>
◆ 仅在两视图数据上高效训练，却可无需重训地作为流式多视图位姿估计器的周期精化模块。<br>
实验表明它能纠正前馈预测失败、显著提升基于对应的求解器，并减少长流式序列的累积漂移。</p></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34041">T-ConSG: A LiDAR-Based Real-Time Temporal Construction Scene Graph for Dynamic and Evolving Environments</a><p>论文提出基于LiDAR的实时时序施工场景图T-ConSG，统一表示自由空间、静态物体、动态物体与环境事件。<br>
◆ 构建带空间关系边和事件参与边的场景图，将短期动态与长期环境演化纳入同一表示。<br>
◆ 从LiDAR几何证据增量建图，持续维护自由空间和静态物体信息并实时跟踪动态物体。<br>
◆ 将累积空间证据变化显式建模为安装与移除事件，使图能同时捕获瞬态动态和持久变化。<br>
作者通过砌墙试验台动态感知导航、ConSLAM施工进度监测和仿真环境在线变化检测三项应用验证了方法。<br>
结果表明T-ConSG能统一组织时空信息，并支持同时包含短期动态和持久变化的机器人推理。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.33338">TinyFlow: Breaking the Warping Bottleneck for Edge Optical Flow</a><p>TinyFlow 提出一种仅1.26M参数的无warp光流网络，在保持迭代式粗到细精炼的同时，解决边缘加速器上流依赖重采样和数据相关访存导致的部署瓶颈。<br>
◆ 用固定窗口相关替代基于当前流的warp，并采用常量偏移，使网络可编译为单一静态INT8计算图。<br>
◆ 结合量化感知微调、warp教师蒸馏和模型汤，将Float32到INT8的精度损失在MPI-Sintel上降至0.2 EPE以内。<br>
◆ 在Sintel Clean/Final和FlyingChairs上，Float32与INT8均优于EdgeFlowNet和NanoFlowNet，且参数比EdgeFlowNet少54%，INT8 EPE达6.29/7.13。<br>
◆ 在TartanAir和UZH-FPV的纯光流单目视觉里程计中，同一INT8模型在11个序列中的7个取得最低轨迹误差。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.33174">Bracketing Shows the Way: Adaptive Multi-Exposure Policy as Input for Robust Visual SLAM</a> · <a href="https://github.com/norlab-ulaval/bracketing-shows-the-way">代码</a><p>本文针对快速光照变化导致图像饱和、自动曝光来不及适应并造成视觉SLAM丢失对应的问题，提出从曝光策略和状态估计两个层面提升鲁棒性。<br>
◆ B-Adapt通过获取自适应曝光包围来覆盖场景动态范围，同时促进相邻曝光间的光度重叠。<br>
◆ BVSLAM将多曝光序列直接作为因子图状态估计中的约束，无需依赖HDR合并。<br>
作者在常规环境和模拟32 m/s车速下重复隧道出口过渡场景中与先进方法进行了对比验证。<br>
结果表明，B-Adapt与BVSLAM结合相比自动曝光图像将状态估计误差降低78%，并在常规条件下保持较低误差。<br>
这些结果说明曝光包围能有效提升视觉位姿估计对快速光照扰动的鲁棒性。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31221">Consistent Distributed Invariant EKF SLAM with Point and Object Features</a><p>本文提出Joint-CI，一种面向点特征、物体特征及混合地图的分布式RI-EKF SLAM统一融合方法，解决邻居地图估计因与自身位姿相关而无法直接使用CI融合的问题。<br>
◆ 在接收机器人误差坐标下，利用邻居局部后验和机器人间观测构建接收机器人位姿与共同特征的联合估计，从而保留机器人—特征及特征—特征相关性。<br>
◆ 提出部分状态协方差交集融合框架，将上述联合估计与接收机器人局部后验融合，实现点、物体和混合地图的统一处理。<br>
◆ 理论证明该统一建模与融合保持全局旋转和平移对应的六个不可观方向，并在局部后验一致时保持一阶协方差一致性。<br>
◆ 蒙特卡洛仿真和真实数据集实验表明，Joint-CI在保持一致且轻度保守不确定性的同时提升了估计精度。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30774">Evaluation of Front-End Feature Matching for Lunar Visual SLAM</a><p>本文系统评估了月球巡视器低纹理、强光照变化场景下前端特征匹配对视觉SLAM/VO的影响，弥补了真实月球影像参考位姿稀缺时匹配性能比较不足的问题。<br>
◆ 构建覆盖合成、月球试验台和地球类比场景的九个数据集基准，比较十一种经典与学习型检测器-匹配器组合及一个特征跟踪器。<br>
◆ 同时以成对位姿精度和VO轨迹误差评分，并区分仅旋转与旋转加平移方向的联合度量，揭示合成数据结论不能直接外推到真实月球影像。<br>
◆ 发现SuperPoint组合在月球试验台和一个类比站点的仅旋转指标上优于SIFT+FLANN，但在立体VO中并非持续更准，却唯一在全部八个序列上保持跟踪。<br>
◆ 揭示经典匹配组合受光照影响明显而SuperPoint较稳定，低聚光灯下因对比度和关键点增多反而更准，并给出LightGlue最快（16 ms/帧）及DINOv2检索提议仍需几何验证的结论。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29936">DewHand: Direct Metric World-Space Hand Motion Reconstruction from Egocentric Videos</a><p>DewHand提出统一模型，从第一视角视频直接联合重建世界坐标系中的手部与相机运动，避免多阶段估计的误差累积。<br>
◆ 将手部与相机运动在共享世界坐标系中单阶段联合预测，减少独立估计带来的复合误差。<br>
◆ 融合VGGT-Ω场景级几何特征与度量空间监督以缓解单目尺度歧义，并用手部专用特征保留细粒度关节细节。<br>
◆ 将重建建模为基于流匹配的条件运动生成，以应对遮挡和手部出视野导致的多解问题，仅两步采样即优于直接回归。<br>
实验表明，DewHand在HOT3D和ARCTIC上提升世界空间精度与时序一致性，显著降低刚性对齐误差，并能在多数HOT3D片段中恢复10%以内相机尺度；在HoloAssist、H2O和TACO零样本评测中均取得最低WA-MPJPE。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28566">MAPLE: Mondrian-Anchored Prior for Learning-free Indoor Exploration</a><p>本文提出MAPLE，一种面向未知室内环境的无训练预测探索方法，利用在线生成先验改进移动决策。<br>
◆将Mondrian过程改造为以当前部分地图观测几何为条件的在线生成先验，无需离线训练或反复模型推理。<br>
◆生成多个合理地图假设，并在每个假设内单独评估可见性以估计前沿增益，从而保留不同假设间的预测可见性差异。<br>
◆采用轻量程序化构建，使预测探索可在有限计算资源下运行，并在KTH平面图和真实SLAM环境中跨多个传感器范围验证有效性。<br>
实验表明MAPLE稳定优于非预测探索，并与学习型预测方法保持竞争力；结果还揭示更准确的地图预测不一定带来更好探索，关键在于预测的表示与使用方式。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27622">A Head Camera Is (Almost) All You Need: An Electronics-Free UMI Glove Labelled and Observed by One Moving Camera</a><p>本文提出一种几乎仅需头戴相机的无电子UMI手套数据采集与策略学习方案，用单一眼动相机同时完成手套标记、夹爪位姿与夹爪开度观测，替代传统腕相机、位姿跟踪器及多数据流同步校准。<br>
◆ 以印刷fiducial的无电子手套和纸面标定块，让同一头戴相机帧直接给出6-DoF夹爪位姿与夹爪宽度，并作为策略输入。<br>
◆ 部署时用低成本机械臂携带同一相机，依据机器人关节状态模仿采集者头部视角，避免额外传感器与标定链路。<br>
◆ 标签相对机器人编码器的中位误差仅6.5 mm和1.6度，帧覆盖93-100%，用其训练策略仅增加约3%验证损失。<br>
◆ 仅加入194条手套演示即可将48条遥操作的成功率从10/25提升到17/25，接近172条遥操作单独训练的18/25。<br>
◆ 联合训练的头相机策略达到20/25，优于腕相机15/25和固定相机12/25，并缓解目标离开视野时掉物问题。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26780">V-JEPA Hand: Simple, Accurate and Fast 3D Hand and Camera Trajectory Recovery from Egocentric Videos</a> · <a href="https://qft-333.github.io/V-JEPA-Hand-Page/">代码</a><p>论文提出V-JEPA Hand，一个简单的前馈视频模型，可从第一视角视频中联合恢复双手运动与相机自运动。<br>
◆采用自监督V-JEPA 2.1编码器提取全帧时空特征，并用查询式预测器一次性解码每帧手部姿态、手部存在性和相机运动。<br>
◆将预测的相机运动用于把双手轨迹统一表达在世界坐标系中，并支持已知焦距或自动预测焦距。<br>
◆整个片段仅需单次前向传播即可完成重建，避免传统多阶段流水线。<br>
◆模型以单阶段端到端方式，在混合伪标签视频和高精度3D标注上联合训练两个组件。实验表明其在ARCTIC、HOT3D和EgoStandard上取得最低覆盖感知MPJPE，世界坐标轨迹误差低于对比的SLAM流程，并在单张RTX A6000上达到93.4 FPS。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26633">CAOS-SLAM: Class-Agnostic Object-Aware Real-Time vSLAM for Dynamic Environments</a><p>本文提出CAOS-SLAM，一个面向动态环境的类无关对象感知实时vSLAM框架，在ORB-SLAM3基础上扩展混合感知管线，可同时检测、跟踪并过滤语义已知和此前未见的运动物体。<br>
◆ 采用按需全景分割进行对象发现，并通过未分类区域的深度聚类实例化未知候选对象，降低对预定义语义类别的依赖。<br>
◆ 在全景更新之间，利用轻量检测或基于世界坐标系Kalman预测、深度一致性和外观相似性的时序掩码传播维持持久对象轨迹。<br>
◆ 将估计的对象运动用于剔除SLAM管线中的动态特征，从而减少错误观测对定位与建图的影响。<br>
实验在多个动态RGB-D数据集和真实场景中验证，未知动态物体场景定位误差最高降低59%，重遮挡场景最高降低88%，并在笔记本上达到中位30 FPS。<br>
此外，跟踪模块可输出对象轨迹和速度，为动态环境中的感知、导航与运动规划提供支持。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26625">EgoXperience: Learning World-Grounded Egocentric Representations from Human Experience</a><p>论文提出EgoXperience全栈范式，通过数据采集、自动标注、统一建模和基准测试，解决第一视角视频中相机运动、场景几何与手物交互难以保持一致世界的问题。<br>
◆ 设计EgoX-Engine自动标注引擎，将几何验证的对象跟踪与基于SLAM的世界对齐结合，为相机、场景、手和物体提供一致监督。<br>
◆ 构建EgoX-Data-6M数据集，包含50小时室内外任务驱动操作与移动视频及秒级任务描述，并精选1小时形成EgoX-Bench联合重建基准。<br>
◆ 提出EgoX模型，输入单目第一视角视频和首帧物体掩码，单次前向即可在共享世界坐标系中联合度量重建相机、场景、手和物体。<br>
◆ 实验表明其在场景估计和世界空间手物姿态恢复上达到最优，相比最强基线将相机、手和深度误差分别降低68.9%、65.6%、42.9%，物体姿态分数提升28.0%。</p></td></tr>
<tr><td>2026.10.18</td><td><a href="https://arxiv.org/pdf/2610.25261">GOFusion: Real-Time Gaussian-Occupancy Submap Fusion for Fisher-Informed Autonomous Robot Navigation</a> · <a href="https://github.com/Bennnoo/GOFusion">代码</a><p>GOFusion提出一种面向自主机器人导航的实时视觉建图系统，将高斯原语锚定到局部占据地图，同时提供路径规划所需的空间感知和高保真外观信息。<br>
◆ 将3D高斯地图与视觉惯性SLAM得到的位姿和局部占据地图结合，并支持位姿校正以保持几何与视觉一致性。<br>
◆ 将3D高斯泼溅优化限制在活动子地图内，从而约束GPU显存占用并支持大规模实时建图。<br>
◆ 提出光栅化集成的Fisher近似，在线量化每个高斯原语的敏感度，作为信息驱动启发式用于高斯剪枝和下一最佳视角规划。<br>
◆ 在公开数据集和真实无人机飞行中验证，建图质量优于多个基线，并实现实时、高保真、不确定性感知的大规模建图。<br>
◆ 进一步利用Fisher信息启发式实现全自主无人机探索与高斯地图精化。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.24249">The Rise of Personal Trackers as the Next Infrastructure for Ubiquitous Positioning</a><p>论文指出室内定位长期依赖厂商部署和校准的固定基础设施，难以规模化，而个人追踪器等移动设备正密集嵌入室内空间。为此，作者提出TrackerNet愿景，将私人找物设备转化为去中心化、用户拥有且语义可解释的泛在定位基础设施。<br>
◆ 核心转变是不再把锚点移动视为噪声，而将其建模为概率参考，随时间推断稳定性、信任与语义角色，把室内定位重构为非平稳空间图推断。<br>
◆ 提出面向移动且间歇可见锚点的非平稳SLAM研究前沿。<br>
◆ 提出连接测距信号与锚点行为解释的语义推理研究前沿。<br>
◆ 提出基于同意、隐私保护的跨厂商协作治理研究前沿。<br>
论文还给出厂商、场馆运营者与学术界合作的分阶段实现路径，并明确自身不是已完成系统，而是定义研究议程。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23496">FLoTS-SLAM: Optical Flow-Derived Uncertainty for Monocular Dynamic SLAM with Two-Stage Optimization</a><p>本文提出面向动态场景的单目RGB SLAM系统FLoTS-SLAM，旨在利用光流导出的运动不确定性提升动态环境下的定位与建图鲁棒性。<br>
◆ 提出由光流与相机运动诱导光流之间的残差估计像素级运动不确定性，直接反映物体运动，并随帧对齐精度变化，从而减少误检并获得更准确的动态区域掩码。<br>
◆ 设计两阶段优化：先用高置信像素估计相机位姿，再在位姿与深度联合细化中对动态像素重投影，降低动态物体运动对位姿和深度更新的干扰。<br>
◆ 对动态掩码进行定量评估，并分析掩码对下游动态对象跟踪与重建的影响。<br>
实验表明该方法在DAVIS上将动态掩码平均IoU相比先进基线提升35%，在Bonn和TUM上分别将平均ATE相对所用SLAM主干降低59%和19%。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22505">KFS$^4$LAM: Adaptive KeyFrame Selection with Structure-Aware Mapping for Endoscopic Gaussian Splatting SLAM</a> · <a href="https://xinweiju.github.io/KFSLAM/">代码</a><p>论文提出KFS⁴LAM，一种面向内窥镜高斯泼溅SLAM的自适应关键帧选择与结构感知建图框架，旨在解决结肠镜中非均匀运动、重复解剖、镜面反射和视觉伪影导致的关键帧选择不可靠问题。<br>
◆ 提出运动引导的自适应关键帧选择机制，利用累积运动并结合互补线索抑制冗余或不可靠候选视角。<br>
◆ 设计密度感知建图与解剖轮廓监督，利用结肠褶皱等结构信息强化结构信息丰富区域的建模。<br>
◆ 引入受限时序变形，在适应局部组织动态的同时避免无约束几何漂移。<br>
在C3VD和C3VD-v2上，该方法在轨迹、渲染和深度指标上整体优于Gaussian-SLAM基线，且在更困难的C3VD-v2上增益明显。<br>
与SplaTAM匹配比较时，旋转相对位姿误差降低20.3%，深度RMSE降低38.4%，PSNR提升0.78 dB。<br>
跨骨干实验表明该框架不依赖单一底层SLAM架构，具有良好的通用性。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21586">AVALON: Zero-Shot Indoor Navigation with Human-Seeded Topological Memory</a><p>AVALON面向“人类熟悉、机器人未见”的室内服务场景，提出无需现场遍历或站点训练、仅靠楼层平面图、地点线索和初始拓扑-里程计对齐的零样本拓扑导航框架。<br>
◆ 提出人类种子分层空间记忆，用人类先验组织环境，并让视觉深度点目标导航通过已验证节点到达进行平移重锚定，无需机器人构建全局SLAM地图。<br>
◆ 提出节点验证的拓扑执行机制，确保机器人在拓扑路线上的到达与执行可信。<br>
◆ 提出任务触发、证据门控的人机记忆协同更新，融合人类任务约束与离线环境修改，以及机器人主动实地验证的物理状态证据，并分离人类许可与机器人观测可通行性。<br>
在Unitree Go2实验中，AVALON配合X-NavDP完成12.81米Intersection-to-Dining任务仅46.4秒（5/5），比DimOS-Go2少40.9%机器人时间，而仅策略的X-NavDP五次均超时。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21409">CLAD: Keypoint Matching Using Global Line Correspondences</a><p>论文提出CLAD，一种利用全局线对应几何上下文的关键点匹配方法，旨在解决重复纹理或弱纹理场景中局部描述子不可靠的问题。<br>
◆ 提出用关键点到匹配直线的邻近关系构成描述子，将全局空间结构引入关键点表示。<br>
◆ 采用HOME检测清晰与弱线性结构并建立线-关键点关联，为描述子提供充分全局线上下文。<br>
◆ 在重复场景中利用全局结构区分相似局部块，提升匹配可靠性并产生几何一致匹配。<br>
◆ 在TUM RGB-D SLAM和户外视频上验证其与传统局部描述子互补，且计算轻量、易于实现。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20958">Line-Augmented cuVSLAM: Robust Visual Odometry in Low-Texture Environments</a><p>本文面向仓库等低纹理环境中点特征视觉里程计易失效的问题，在CUDA加速的cuVSLAM中引入线特征，利用货架立柱、门框、墙角等高对比直线边缘提升鲁棒性。<br>
◆ 采用Plücker坐标进行线特征的几何传递，并使用Bartoli-Sturm最小4自由度正交表示进行优化。<br>
◆ 将Cauchy鲁棒点线残差及解析雅可比直接嵌入cuVSLAM的逐帧高斯牛顿位姿求解，并在Schur补滑动窗口光束法平差中联合优化线状态。<br>
◆ 引入自适应信息权重，使线特征在点特征稀缺时承担更多估计任务；扩展只增加残差块，禁用时可完全退化为原始点管线。<br>
在TUM RGB-D Freiburg3的22个序列和Replica的8个序列上，RGB-D模式、SE(3) Umeyama对齐且无尺度校正下，平均ATE分别降低38.5%和30.1%，中位平移误差降低38.9%、中位旋转误差降低66.4%，且零跟踪失败。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20844">Zero-Shot Spoken Language Understanding with SLAM-ASR: What Do Monolingual ASR-Trained Linear Projectors Enable?</a><p>本文在11种语言上训练单语线性投影器，系统检验SLAM-ASR仅经ASR转录训练后能否零样本执行口语理解。<br>
◆首次将SLAM-ASR从语音转录扩展到多语言零样本SLU评估，并考察ASR训练得到的线性投影器对LLM理解能力的迁移。<br>
◆发现模型对是非题的平均指令遵循率仅49.8%，不遵循时会退化为转录，且CER不能预测IFR。<br>
◆发现改为单数字选项回答主题题时，平均IFR提升至81.3%，说明输出格式显著影响指令遵循。<br>
◆模型主题平衡准确率平均23.2%，仅略高于14.3%随机水平；但同一LLM用参考转录文本可达71.5%，表明投影器未能有效传递SLU所需信息。<br>
结论是，ASR训练的投影器主要支持转录，不足以让冻结LLM直接完成零样本SLU，格式提示可改善遵循率但不解决语义迁移瓶颈。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19742">HyperLoop: Hyperspectral-Assisted Loop Closure Detection in 3D-SLAM for Planetary Exploration</a><p>HyperLoop是首个将高光谱成像集成到基于3DGS的SLAM闭环检测中的框架，用于缓解行星巡视器在视觉重复、无纹理地形中的感知混叠。<br>
◆ 首创高光谱辅助闭环检测，利用材料级光谱特征补充RGB外观，提升光照变化和视觉重复下的鲁棒性。<br>
◆ 提出BoSW与PCAK-VLAD两类高光谱描述子，分别通过TF-IDF加权光谱词直方图和PCA压缩光谱签名的VLAD残差统计编码材料分布。<br>
◆ 在DLR MMOTS自建数据集上，用同步RGB-D与高光谱的四段行星模拟路径，将两类HSI描述子与SIFT-VLAD、NetVLAD在Strict-AND和Weighted融合下系统评估。<br>
关键发现是600-860 nm红至近红外范围对岩石地形判别有限，最佳HSI融合SIFT-VLAD+BoSW的ATE RMSE为5.04 cm，仅比SIFT-VLAD单独4.95 cm差1.8%。<br>
相对NetVLAD 8.81 cm的提升主要来自SIFT-VLAD而非HSI融合，因此未来行星SLAM需采用能捕获矿物吸收特征的SWIR传感器。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19674">Remember, Revisit, Revise: Scaffold Memory for Long-Horizon 3D Geometry</a><p>论文针对长时序三维几何中前馈模型按固定窗口处理导致误差累积、流式模型又无法修正历史估计的问题，提出受海马体联想记忆启发的SMORE框架，为冻结的几何基础模型配备可修订外部记忆。<br>
◆ 将“观察者在哪里”与“观察到了什么”关联，使过去观测可存储、检索、用新证据验证并在不一致时修订。<br>
◆ 以可修订外部记忆作为通用接口，无需微调即可扩展多种预训练几何模型的长时序推理能力。<br>
◆ 在八种模型和五类任务中一致提升长序列位姿估计，多视角深度误差最高降58%，点云Chamfer距离最高降43%，SLAM平均轨迹误差低至2.9厘米。<br>
◆ 通过保留修正后的位姿和观测，提升大规模三维场景重建的保真度与空间一致性。<br>
这些结果将固定上下文预测推进为迭代、纠错的长视觉序列推理。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.19044">RingNav: Task-Shaped Circular Memory for Visual Heading</a><p>RingNav提出一种由任务塑形的环形记忆，用于受限计算与内存的微型机器人视觉航向估计，模型仅10.6k参数。<br>
◆ 将持久记忆约束在圆流形S^1上，并只学习相邻图像间的转向，航向直接在圆上复合，而非维护冗余绝对状态。<br>
◆ 该结构化更新带来精确几何一致性：相同帧转向为零，序列反转时转向精确抵消。<br>
◆ 在TartanAir Visual SLAM Challenge上，平均绝对转向误差降低27%，4秒累计航向误差降低15%，优于相近规模的学习记忆模型。<br>
◆ 无需微调即可迁移到真实无人机，在严重视觉退化下仍能估计航向，并在Raspberry Pi Zero 2W达27.3Hz、GAP8达33.4Hz。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18479">RTISSLAM: In-air Imaging Sonar SLAM using a Robust Pose Graph and Occupancy Grid Mapping</a><p>本文提出RTISSLAM，一种面向嵌入式3D成像声呐的纯声呐SLAM系统，可在黑暗、烟尘、玻璃旁等相机和激光雷达失效环境中工作。<br>
◆ 将BatSLAM 2.0的鲁棒位姿图作为后端，并以占用栅格作为地图，构建声呐SLAM框架。<br>
◆ 使用延时乘加波束形成生成的能量景观，结合逐距离CFAR作为地点描述子，实现序列验证的闭环检测。<br>
◆ 引入声学里程计在线校准轮式里程计，并对识别出的重访地点进行度量配准。<br>
◆ 占用栅格按关键帧存储并锚定到位姿图节点，使其随每次闭环更新而校正。<br>
在具有镜面墙的仿真办公室中，该方法将轮式里程计轨迹误差从8.2米降至0.31米，而基于相同声呐数据的激光雷达式栅格SLAM失败。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17513">Gaussian Splatting for Real-Time Scene Reconstruction: Methods, Systems, and Trade-offs</a><p>本文系统综述了3D高斯泼溅在实时场景重建中的方法、系统与权衡。<br>
◆ 将GS场景重建划分为单次生成、动态表示、效率与压缩、流式与沉浸系统、GS SLAM五类，并揭示其重叠关系。<br>
◆ 把仅渲染吞吐与任务相关的场景生成、更新、跟踪、建图及优化成本明确区分开。<br>
◆ 连接现有方法与工具，勾勒出从重建到维护的端到端流水线。<br>
◆ 结合受控稀疏视角基准与原生评估，跨类别比较质量、延迟、内存和更新成本。<br>
◆ 识别出不同技术路线间的核心权衡，为后续系统设计提供依据。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.17260">Physical SLAM: Physics-aware Simultaneous Localisation and Mapping</a><p>本文提出Physical SLAM，一种物理感知SLAM方法，能从RGB-D序列联合重建动态高斯辐射场并推断可变形物体的物理动力学，进而预测外部动作下的未来状态。<br>
◆ 将场景解耦为静态背景高斯场和动态物体高斯场：背景用于相机定位，动态部分由弹簧-质量模型驱动，统一建模弹性、惯性与阻尼。<br>
◆ 引入虚拟观察力逐步将模拟表面节点拉向观测深度点，避免位置突变，并基于整个观察窗口的模拟误差聚合更新物理参数，使动态与观测对齐。<br>
◆ 设计物理感知高斯变换与表面对齐策略，使动态高斯沿变形物理表面变换，并在渲染优化中保持与表面对齐，耦合外观、几何与物理。<br>
◆ 支持观测帧渲染和动作条件模拟，把SLAM地图扩展为能描述可变形物体受操作响应的4D表示。<br>
在PhysTwin上，重建与预测PSNR比PhysTwin分别提升10.4%和11.0%；在TUM RGB-D上，相机跟踪误差降低20.6%，SSIM提升3.6%，LPIPS降低8.3%。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16570">Dense Endoluminal Mapping and Localisation from Monocular Bronchoscopy</a><p>本文提出一种仅依赖单目支气管镜 RGB 视频的密集内腔建图与定位系统，无需电磁跟踪器或术前 CT。<br>
◆ 将 Depth Anything 3 在超百万张真实感气道渲染上微调，输出度量逐像素深度，并作为系统唯一尺度来源。<br>
◆ 设计基于 DINOv3 特征的交叉注意力匹配器，在经典描述子失效的黏膜上获得亚像素对应。<br>
◆ 将视觉因子、深度因子与对自身运行重建的投影 ICP 密集约束统一进入因子图，用表面证据稳定弱可观测方向。<br>
在六条患者 CT 渲染气道中，系统达到 26.1 mm 平均绝对轨迹误差和 77.5% 平均表面 F-score，平均表面精度优于五种近期单目 SLAM 与前馈基线。<br>
它完成全部六条气道并额外重建两个离体标本，而 ORB-SLAM3 仅完成两条；MASt3R-SLAM 虽轨迹误差更低，但需对真值拟合自由尺度。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16143">All-St3R SLAM: Real-time RGB Dynamic SLAM with Pixel-wise Motion Masking</a><p>本文提出All-St3R SLAM，一个仅依赖RGB输入的实时动态SLAM框架，用于解决动态场景中现有方法过度移除和高计算成本的问题。其核心是在像素级精确剔除运动物体，且不依赖预定义标签或分割模型。<br>
◆ 融合DUSt3R基于自运动预测的像素运动与All-Tracker点跟踪，通过分析二者差异仅移除真实运动像素。<br>
◆ 采用像素级而非对象级掩码，只剔除当前运动区域，使暂时静止部分仍可用于跟踪，从而缓解过度移除。<br>
◆ 仅需RGB输入并每3帧子采样，在标准30 FPS视频上达到约10 FPS，显著优于0.5至3 FPS的现有密集动态SLAM。<br>
总体而言，该工作以实时、低依赖方式提升了动态SLAM的实用性和跟踪可用性。</p></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.15157">RootSLAM: Square Root Bundle Adjustment for Visual-Inertial SLAM</a><p>RootSLAM是基于Basalt构建的全功能多相机视觉惯性SLAM系统，在保持与当前最优方法相当精度的同时最高可提速20倍。其核心贡献与创新如下：<br>
◆ 将Structure from Motion中的平方根Bundle Adjustment适配到多相机视觉惯性SLAM，并利用系统位姿图进行新重构。<br>
◆ 使全局优化器可采用单精度浮点运行，从而将性能翻倍。<br>
◆ 实现精度与当前最优方法竞争、最高快20倍的全功能多相机VI-SLAM系统。<br>
◆ 提供详尽SOTA基准与消融研究，并开源地图管理、回环检测、位姿图优化和全局建图组件。</p></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.14951">FoundationVIO: Enforcing Metric Scale in Feed-forward Visual-Inertial Odometry</a> · <a href="https://github.com/ori-drs/FoundationVIO">代码</a><p>本文针对前馈几何基础模型在SLAM中尺度模糊的问题，提出FoundationVIO。<br>
◆ 它将惯性传感与GFM预测通过因子图融合，直接恢复度量尺度的轨迹和稠密重建。<br>
◆ 它实现与经典最先进VIO相当的里程计，并获得优于GFM-enabled SLAM的稠密重建精度。<br>
◆ 它加入轻量GFM回环机制，形成完整视觉惯性SLAM，输出全局一致的位姿与重建。<br>
◆ 它在三个已知传感器数据集上验证，兼容常见相机和IMU，并在消费级笔记本GPU上近实时运行。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12624">MemReg: Streaming Outdoor LiDAR Point Cloud Registration with Hybrid Memory Buffers</a> · <a href="https://github.com/IRMVLab/MemReg">代码</a><p>MemReg针对室外LiDAR配准中成对输入忽略流式时序相关性的问题，提出一种融合位姿相关记忆缓冲的多帧流式配准网络。其核心观察是长期时序序列能提供全局上下文，以补全稀疏测量、滤除离群点并缓解低重叠。<br>
◆设计隐式记忆特征缓冲与显式记忆位姿缓冲，用于存储并动态更新位姿相关时序特征。<br>
◆提出动态历史加权模块，自适应融合当前与历史位姿相关特征。<br>
◆构建多帧流式配准框架，突破成对输入范式，利用长期时序信息提升配准性能。<br>
在KITTI、nuScenes、Apollo-Southbay上达到SOTA并超越成对方法和多帧SLAM系统，且泛化到3DMatch、3DLoMatch、ScanNet等室内多视图场景。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11531">RAGNAROK: Radar-Aided Gravity-Normalized Alignment for Robust Open Keyframe-based Radar-Visual-Kinematic-Inertial SLAM</a> · <a href="https://github.com/hanjun815/RAGNAROK">代码</a><p>本文针对足式机器人在非结构化环境中状态估计易退化、现有雷达辅助方法偏航可观测性不足且故障感知融合欠缺的问题，提出RAGNAROK。RAGNAROK是首个面向开放关键帧的雷达-视觉-运动学-惯性SLAM系统，旨在挑战环境下实现鲁棒运行。<br>
◆ 引入滑移与滚动接触感知的腿部速度估计，提高腿部运动学速度观测可靠性。<br>
◆ 设计运动学感知雷达因子与退化感知图像增强，增强雷达和视觉在退化环境中的约束。<br>
◆ 构建B样条雷达辅助本体感受主干，并融合自适应加权与在线外参标定。<br>
公开与自采数据集实验表明，RAGNAROK在挑战条件下表现鲁棒并优于现有最优基线，代码和数据集已开源。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10181">Argos: Adapt Rich Geometric Priors for Generalizable Online Scene-Change-Detection</a><p>Argos针对动态环境中的在线场景变化检测，指出2D成对图像特征在视角变化、遮挡、噪声和跨域泛化上受限，而显式3D方法常需昂贵离线优化。该工作利用几何基础模型的隐式3D知识，将GFM特征适配到变化检测与3D重建联合任务中。<br>
◆ 提出Argos框架，借助丰富几何先验实现可泛化的联合场景变化检测与3D重建。<br>
◆ 构建大规模基准，包含两个合成数据集和一个真实数据集，并通过跨数据集联合训练提升跨域泛化。<br>
◆ 提出Argos-SLAM，面向机器人实时应用，支持在线变化检测和变化感知4D建图。<br>
在多个基准上，Argos显著优于现有基线，变化IoU最高提升42.01%，F1最高提升27.91%，并支持真实变化环境中的可扩展部署。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09857">Towards Accurate End-Effector Localization for UMI-Style Robotic Manipulation Teaching</a><p>本文针对UMI风格机器人示教中近距操作与遮挡下末端定位精度和时序完整性问题，提出MILD数据集与AprilVINS定位框架。<br>
◆ 构建MILD真实与仿真数据集，含86条Insta360 X5/Insight9序列、15类重复桌面任务、标定资产及逐次执行TCP参考轨迹。<br>
◆ 发布MILD-Sim，在Isaac Sim中扩展任务覆盖，支持可控操纵回放研究，并为解释误差量级提供任务相关容差参考。<br>
◆ 提出AprilVINS，将鱼眼视觉惯性估计与序列局部AprilTag几何结合，无需预勘测标定图，并分离先验准入与联合优化状态的受保护导出。<br>
◆ 在统一协议下实现毫米级SE(3)对齐TCP相对APE RMSE和高时间完成率，消融区分定位精度与可导出性。<br>
◆ 建立面向UMI示教采集的诊断性基准框架，揭示现有视觉惯性与标定辅助系统在轨迹误差和时间覆盖上的显著差异。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08604">InterCorrect: Intersection-Aware Correction of Demographic Model Merging for Fair ASR</a><p>本文研究面向公平 Speech-LLM ASR 的人口属性感知模型合并，从 SLAM-ASR 出发仅微调 connector，并将人口子集适配的连接器合并为全局模型。<br>
◆ 提出仅微调并合并连接器的人口属性感知模型合并框架，以较低代价提升公平 ASR 的整体与子群表现。<br>
◆ 引入交叉人口属性视角，利用子群 WER 与任务向量冲突识别关键交叉人口对。<br>
◆ 设计交叉特定校正向量，对全局合并模型进行交叉群体校正，缓解多属性交叉下的性能不均。<br>
◆ 在 Fair-Speech 上验证，基于 WER 校正的 TIES 将总体 WER 从 7.38% 降至 5.13%，并在多种合并策略上带来额外增益。<br>
实验还表明，更低平均 WER 并不总意味着更小子群差异，为公平 ASR 评估提供警示。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08220">VOMMI: Collecting and Leveraging Portable Demonstrations for Mobile Manipulation</a><p>VOMMI提出一种仅依赖便携RGB演示的移动操作数据收集与学习框架，通过离线轨迹重建和在线视觉-运动条件连接便携演示与VLA后训练。<br>
◆同步身体与手部视角，无需人机运动学校准即可同时捕捉导航上下文和局部物体交互。<br>
◆R2-VO利用稀疏几何锚点精化离线演示轨迹，并生成多预测视野下的因果局部运动token用于在线策略条件。<br>
◆动作组残差适配器仅将这些token注入基础分支，在保持原有能力的同时引入便携运动监督。<br>
实验使用每任务500条便携轨迹、75条用于RGB-VO评估及200条机器人演示参考，仅用便携演示后训练的策略比机器人演示策略底盘速度误差低18.2%，末端平移精度相当。<br>
离线重建使身体和手部流绝对轨迹误差平均降低24.6%，并在三个真实机器人任务上比OpenPI 0.5平均成功率提高8.3个百分点。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07788">Image-Space Refraction Correction for Underwater 3D Reconstruction: Warping Flat-Port Views into Pinhole Perspective</a><p>针对平口防水壳消费级相机水下重建中折射引起的碗状变形和度量精度下降问题，本文提出一种图像空间物理折射校正方法。该方法把平口折射视图经光线追踪模型映射为等效针孔透视图像，并与下游算法解耦。<br>
◆ 在图像空间直接校正主折射畸变，校正结果可直接输入现有SfM、重建与VSLAM流程。<br>
◆ 基于光线追踪仿真刻画折射畸变，并在两种不同结构真实水下数据集上验证有效性。<br>
◆ 与常规及折射SfM相比，能消除重建变形、注册更多帧、保持低重投影误差，并泛化到多种重建和VSLAM后端。<br>
整体上，该工作以即插即用方式提升水下三维重建与导航的度量精度和适用性。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07217">RoboCap: A New Platform for Egocentric Robot Learning</a><p>RoboCap面向第一人称操作数据稀缺问题，提出软硬件与3D算法垂直整合的采集平台。硬件为250克六摄像头双IMU帽子，可在野外采集第一人称数据；算法为Grounded API，是设备无关且为RoboCap调优的3D算法套件。<br>
◆ 轻量可穿戴六摄像头双IMU设计，支持自然场景第一人称操作数据采集。<br>
◆ Grounded API实现设备无关的3D算法套件，便于跨设备迁移。<br>
◆ 硬件、标定与3D算法协同优化，在多样场景与设备的SLAM基准上达领先。<br>
◆ 在第一人称深度估计及适配第三方设备的手部跟踪上取得先进表现，并验证厘米级精度与SOTA性能。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.06085">Stellarators Linking Axisymmetric Mirrors Part 1: Coil Design, MHD Equilibrium, and Physics Metrics</a><p>本文提出SLAM星器-磁镜混合概念，用优化的准等距（QI/OP）星器作为旋转变换源，连接长轴对称圆截面磁镜。<br>
◆ 从DESC omnigenity数据库的OP前体出发，将OP模块线圈沿中平面分开并插入轴对称平面镜线圈，构建nFP=2混合线圈组。<br>
◆ 场线追踪表明，真空嵌套磁面在镜段挤出后仍能存活，且插入处截面形状定性保持。<br>
◆ 利用场线数据映射磁面形状，并用GVEC固定边界求解器计算理想MHD平衡。<br>
◆ 评估新经典输运代理ε_eff、真空磁井W与回旋动理学热流Q，为这类混合构型提供第一性原理分析。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.05757">Human-in-the-Loop Neuro-Symbolic Drift Anticipation for Reliable Visual SLAM</a><p>本文提出Hybrid DeepSEE（HDS），一种用于视觉SLAM主动漂移预测的人在环神经符号框架，旨在解决数据驱动模型黑箱性强且在分布外环境中易产生物理不一致输出的问题。<br>
◆ 提出人在环神经符号漂移预测范式，将人类上下文融入V-SLAM漂移风险管理。<br>
◆ 融合神经漂移风险估计与符号约束推理，兼顾预测能力与物理一致性。<br>
◆ 以大型语言模型作为推理桥梁，将定性人类知识转化为可解释符号约束。<br>
◆ 构建主动式漂移预测框架，提升视觉SLAM在OOD环境中的可靠性与一致性。<br>
该框架由此实现更可解释、更一致且更可靠的视觉SLAM漂移预测。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05207">F$^2$ SLAM: Turning Feed-Forward Geometry into Persistent Factors for SLAM</a><p>针对现有SLAM依赖局部测量易漂移、而前馈3D模型多作为外部几何事后对齐融合的问题，本文提出F2SLAM，将前馈几何直接转化为优化原生的目标权重测量并挂载到持久稠密因子图。<br>
◆ 将前馈几何从外部状态转为持久因子图中的优化原生测量，使多视角证据进入SLAM优化器。<br>
◆ 高频流维持局部跟踪约束与图连通性。<br>
◆ 低频流利用更广多视角上下文，并在状态一致性检查后选择性刷新已有测量。<br>
◆ 两条流通过单一稠密BA共同约束同一组位姿、逆深度和可选相机内参。<br>
多个基准实验表明其轨迹估计与稠密重建稳定提升，未标定配置在Replica上把平均ATE RMSE从最强前馈基线的0.030米降到0.002米。</p></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2609.36545">SCCM: Spherically Consistent Coarse Matching for ERP Dense Feature Correspondence</a><p>论文提出SCCM，一种面向ERP全景图像的球面一致粗匹配方法，旨在解决等距柱状投影带来的拓扑、度量和面积三类耦合畸变。<br>
◆ 在粗匹配注意力接口引入球面位置注意力SPA，用偏航周期RoPE建模拓扑，并用切平面偏置校正度量畸变。<br>
◆ 在共可见性门控中引入面积感知共可见性AAC，通过sigmoid前对数面积校正处理面积畸变。<br>
◆ 采用未显式建模球面畸变的朴素粗匹配骨架作为受控参照，将骨架替换效应与球面先验效应分离。<br>
在Matterport3D上，固定粗匹配骨架且精炼器不变时，PCK@1°从0.229提升至0.275。<br>
同一框架还优于ERP原生EDM的0.163和ERP重训RoMa V1的0.198，并可零样本迁移至Stanford2D3D，在Holo360D户外训练后也取得领先。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.10564">Does Dynamic-Point Filtering Help When Texture Is Scarce? A Controlled Study of ORB-SLAM2 Front-Ends in Synthetic Indoor Scenes</a> · <a href="https://github.com/felixxxue/texture-dynamics-slam">代码</a><p>本研究针对动态点滤波在低纹理环境中是否仍有益，构建合成室内序列，将纹理稀缺程度与场景动态按因子化方式组合，并提供双目、RGB-D、真值位姿和动态掩码。作者在720次运行、24条序列上比较ORB-SLAM2无滤波、FLOW和GEOM，报告轨迹误差、跟踪完整性和存活静态特征。<br>
◆ 首次以受控因子实验隔离纹理稀缺与场景动态的交互，并利用动态掩码逐关键点测量滤波精度、召回率和静态特征误删率。<br>
◆ 发现滤波收益主要集中在最高动态场景，且不随纹理降低单调变化；最低纹理下反而降低跟踪完整性，静态L3场景中ORB-SLAM2从未初始化。<br>
◆ 揭示GEOM比FLOW误删更多静态关键点，其RGB-D优势与动态点召回相关，并在双目模式下消失。<br>
这些结果挑战了“低纹理下更需动态滤波”的常见假设，并提供公开数据与代码。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02601">Real-time Event-camera Stereo Visual Odometry via Keytime Gaussian Process Regression</a><p>本文提出一种面向事件相机的实时连续时间双目视觉里程计管线，能在保留异步事件原始时间戳的同时实现实时运行。<br>
◆ 采用关键时间高斯过程回归，将估计状态约简到关键时间，而非随密集测量增长。<br>
◆ 利用物理基础的白噪声-on-加速度先验，将测量插值到其精确时间戳，从而在降低状态规模时保持全时间分辨率。<br>
◆ 该设计将状态规模与密集异步测量数量解耦，又不丢弃事件的异步特性。<br>
在MVSEC和DSEC数据集上，该管线实时运行，MVSEC达22 Hz、DSEC达6 Hz，并在几乎所有测试序列中精度超过ES-PTAM。<br>
其全体有效序列RMS相对误差为0.46 cm和0.038度，分别比ES-PTAM提升11倍和15倍。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02110">GlassGuard: Verified Glass Plane Mapping for Robot Navigation</a> · <a href="https://glassguardproject.github.io/">代码</a><p>GlassGuard针对LiDAR导航中透明镜面表面导致碰撞边界缺失，以及玻璃重建可能污染自由空间的双重问题，提出面向导航的玻璃平面重建框架。<br>
◆ 将玻璃覆盖率与自由空间污染并重作为成功准则，并贯穿候选平面验证和全局地图构建。<br>
◆ 利用基础视觉模型生成玻璃实例掩码，结合结构3D线索生成度量平面假设，再用无深度2D投影几何校验方向后融合为全局地图。<br>
◆ 在9个建筑尺度场景、超1小时和2.1公里真实机器人运行中验证，全景版达85%总覆盖，相同针孔输入下达82%，优于基线最高61%，每帧假体素减少5至17倍。<br>
定性结果显示，重建平面可让导航规划器阻断穿玻璃路径，同时保留可通行路线。<br>
项目页已公开并可访问。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.40085">BatSLAM 2.0: Sequence-Verified Sonar Place Recognition in a Robust Pose Graph</a><p>BatSLAM 2.0 提出一种仅依赖声呐的鲁棒SLAM系统，用于解决声呐地点识别歧义导致的错误闭环与拓扑地图崩溃问题。其核心贡献是将更新后的声学前端、闭环候选序列验证器和高性能因子图位姿图整合为统一框架。<br>
◆ 设计更新版声学前端，提升复杂环境中声学地点识别的稳定性。<br>
◆ 引入序列验证器，跟踪并验证闭环候选，减少走廊等相似回波造成的误闭环。<br>
◆ 在高性能因子图框架上实现位姿图优化，增强抗地图崩溃能力并支持地图规模稳健扩展。<br>
仿真与真实录音评估表明，该系统能稳定构建拓扑地图，并在环境规模扩大时保持鲁棒性。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39596">MVP-SLAM: Multi-Camera Visual-Inertial Floorplan-Prior SLAM</a><p>本文提出MVP-SLAM，一种面向室内建筑工地的在线视觉惯性SLAM，利用两张对置鱼眼相机和设计平面图先验，在光照变化、重复低纹理和长轨迹漂移场景中实现建筑内定位与漂移校正，且不依赖深度传感器。现有方法多离线用平面图修正已建轨迹或依赖深度传感器在线校正，而该系统仅凭相机检测地图中的墙体，并通过漂移感知策略将其与平面图匹配来在线校正漂移并定位在平面图坐标系中。<br>
◆ 提出仅用对置鱼眼相机的在线视觉惯性平面图先验SLAM，无需深度传感器即可利用墙结构校正漂移。<br>
◆ 设计漂移感知的墙-平面图匹配策略，在恶劣视觉条件下稳健地在线匹配并校正轨迹。<br>
◆ 构建多阶段集成机制，将单次匹配增量转化为持久校正，使轨迹在构建过程中始终保持在平面图内。<br>
在Hilti-Trimble SLAM Challenge 2026多层工地验证中，Localization排名第2/22（平均RMSE 0.29米），SLAM排名第5/62（0.24米），并在同时在线、集成平面图且定位其中的方法中两项均居首。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38106">Pruning for Efficiency, Paying in Fairness: Demographic Disparities in Pruned Speech-LLMs</a><p>本文系统研究音频编码器剪枝对SLAM-ASR不同人口群体的公平性影响，指出现有仅用总体WER选择压缩模型会掩盖群体差异。<br>
◆ 首次揭示剪枝并非平等影响所有人口群体，表现最好与最差群体间的WER差距会成倍扩大。<br>
◆ 发现这种不公平在三种编码器规模中都存在，但最大模型最初可被总体WER掩盖。<br>
◆ 评估LoRA适配后发现，它虽改善所有群体WER，却更利好原本表现好的群体，并可能拉大某些群体差距。<br>
◆ 在Common Voice英语、丹麦语和荷兰语上，口音差距持续存在但未明显扩大，说明剪枝的公平效应随数据集变化，必须直接测量。<br>
◆ 提出剪枝模型部署应纳入分群体WER，并把最差表现群体的错误率作为明确选择标准。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38054">Pow3R-SLAM: Real-Time RGB-D SLAM with 3D Reconstruction Priors</a> · <a href="https://ChrisKolios.github.io/Pow3R-SLAM">代码</a><p>Pow3R-SLAM是一种实时RGB-D SLAM系统，核心是用Pow3R进行跟踪与建图，并把深度作为双视图3D重建网络的预测先验，而非传统几何融合对象。<br>
◆ 将RGB-D中的深度从待融合几何转变为网络预测先验，从而更好约束点图并提升跟踪鲁棒性。<br>
◆ 利用可用深度获得条件更好的点图，同时从双视图光度、深度和内参推断空洞区域深度，缓解深度稀疏问题。<br>
◆ 提出混合变体，在保持更高跟踪与建图精度的同时达到25.3 FPS，比MASt3R-SLAM快2.1倍。<br>
在TUM、7-Scenes和Replica的24个序列上，其墙钟时间快1.6倍，平均轨迹误差低15%，未缩放误差低3.1倍，地图更密且Chamfer距离低30%。<br>
相对ORB-SLAM3 RGB-D模式，它在TUM、7-Scenes和ETH3D-SLAM上更准并完成全部TUM序列，但少数自相似场景仍可能困难。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36878">NIDAR: NIR-Guided Intrinsic Decomposition for Scalable Scene-Agnostic LiDAR Intensity Reconstruction</a><p>NIDAR提出一种前馈式LiDAR强度重建框架，可从RGB外观和模拟器几何合成密集的类强度观测，无需真实强度监督和目标场景优化。<br>
◆ 结合预训练伪近红外翻译、分层本征分解、几何感知调制和源域分布校准，将反射相关图像线索迁移到模拟点云。<br>
◆ 离线在Waymo上训练学习组件，评估时权重与校准固定，可直接迁移至Waymo和nuScenes等场景。<br>
◆ 通过伪近红外与RGB对照诊断，证明伪近红外先验经反射与重映射路径使用比直接回归强度更有效。<br>
◆ 集成Unreal Engine 5、Isaac Sim和生成式LiDAR管线，并在两个模拟室内场景中展示强度感知SLAM的潜在下游价值。<br>
结果表明其像素精度具竞争力，结构和感知保真度优于对比基线，并提供可扩展的强度合成接口；但跨波长、相机配置、嵌入式和真实传感器验证仍待未来工作。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36753">Degeneracy-Orthogonal Geometric Constraints for LiDAR SLAM</a><p>本文针对长隧道、管道等轴向均匀走廊中LiDAR SLAM沿特征薄弱行进方向的纵向漂移与结构退化问题，提出退化的正交几何约束方案。该方案不再仅依赖局部扫描匹配，而是利用横截面地标如管接头、结构环沿退化轴提供度量约束。<br>
◆ 提出结构对齐的横截面地标描述子DeCOD，通过相对于估计边界轮廓的带符号法向偏差参数化细微表面差异。<br>
◆ 在匹配中显式解决航向歧义，并通过畸变估计解耦一阶轮廓误差，提升近似相同剖面地标的区分与检索鲁棒性。<br>
◆ 将匹配地标构建为几何因子，在位姿图优化中约束横截面位置和走廊轴对齐，从而修正纵向漂移且不约束绕公共轴旋转。<br>
◆ 在公开基准和现场实验中，DeCOD优于标准3D描述子，并可跨不同里程计前端稳定轨迹、可靠抑制几何退化下的纵向漂移。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35743">InfiniHand: Streaming World-Space Hand Motion Estimation from Egocentric Video</a><p>InfiniHand提出一种端到端流式前馈框架，可从无标定第一视角视频中联合估计MANO参数、相机轨迹和手部位置，避免传统手部姿态估计与SLAM级联造成的误差累积和高开销。<br>
◆ 将持久时空记忆与手中心视觉特征融合到统一架构，显式耦合相机运动与局部手部几何。<br>
◆ 采用两阶段渐进训练，先学习鲁棒相机空间手部先验，再扩展到流式世界空间重建。<br>
◆ 聚合约5000小时多数据集第一视角数据，构建大规模预训练语料以支撑训练。<br>
实验表明其在域内基准上优于现有方法，ARCTIC PA-p较ViDiHand降低21.4%，并显著缓解世界空间漂移。<br>
它还能泛化到野外视频，以11.19 FPS运行，吞吐量超过HaWoR两倍以上。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35482">ForVis: An In-Field Dataset and Benchmark for VIO Using Under-Canopy UAV Flights in Forests</a><p>ForVis提出了面向森林冠下无人机飞行的实地VI-SLAM数据集与基准，弥补真实森林环境评估不足。数据集涵盖开放草甸、冠上和冠下场景，共12次飞行，563.8秒、1096.8米轨迹，并同步采集RealSense D435i、OAK-D Pro Wide、惯性与飞控数据。<br>
◆ 构建覆盖多种森林飞行条件的实地多传感器同步数据集，突出冠下等挑战场景。<br>
◆ 提供统一基准并完成七个开源VI-SLAM系统共504次运行评测。<br>
◆ 揭示传感器选择对轨迹误差影响大于算法间差异，所有方法在OAK-D Pro上中位误差均低于D435i。<br>
该基准旨在支持森林飞行中VI-SLAM的速度、精度与鲁棒性评估。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34527">RRG-SLAM: Real-time Reflection-aware Gaussian SLAM for Indoor Scenes</a><p>本文提出首个面向室内场景的实时反射感知高斯SLAM系统。<br>
◆ 设计反射感知TSDF-高斯混合表示，将漫反射场景外观与反射分量显式分离。<br>
◆ 提出三阶段渲染流程，通过TSDF射线投射、基础高斯深度剔除渲染和按平面ID约束的反射高斯光栅化，合成最终图像。<br>
◆ 在线重建中采用反射感知跟踪抑制反射主导区域干扰，并融合几何、语义、时间线索识别反射平面，向增强TSDF写入反射属性。<br>
◆ 对基础高斯和反射高斯进行在线初始化、优化与剪枝，兼顾重建质量和效率。<br>
实验表明，该方法在多种数据集上提升反射室内场景的重建质量、跟踪鲁棒性和新视角渲染，并保持实时性能。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34512">MonoEgo: Monocular Metric Egocentric Demonstration Capture with Passive Wrist Constellations and Sparse Workstation Anchors</a><p>MonoEgo提出一种仅用单目离线重建的自我中心度量演示采集系统，用被动腕部标记星座和稀疏工作站锚点替代主动腕部跟踪设备，并由一台90 FPS全局快门相机在统一图像时钟下观测场景与标记。<br>
◆ 设计MonoTag SLAM，将标记角点与ORB几何结合，并用视觉证据拒绝易混淆的平面标记位姿，提高被动标记重建可靠性。<br>
◆ 构建Metric Atlas，支持区间尺度重锚定、经验证的地图合并，以及借助最终地图对早期帧进行回溯定位。<br>
◆ 输出相机与腕部星座结果时保留有效性和地图溯源，对不支持的快速或遮挡运动明确标记为缺失而非强行插值。<br>
◆ 实验证明可超出连续锚点可见范围进行度量跟踪、重连受支持地图组件并恢复部分缺失相机位姿，同时通过与多传感器参考和静态星座测试比较刻画精度与残余不确定性。<br>
这些表明被动固定装置和离线重建能降低采集端硬件与同步要求，但动态精度、实际部署及下游策略收益仍需进一步研究。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34276">NavHarness: Towards Lifelong Embodied Navigation</a><p>NavHarness提出一种免训练具身导航框架，将记忆处理作为导航循环的一部分，面向终身导航。<br>
◆把地图、任务记录和房屋知识引入多轮智能体会话，并与新观测交叉核验，记录修正以指导行动。<br>
◆跨新对话保留导航经验，通过结果验证和运行结束摘要支持新任务与失败恢复中的经验复用。<br>
◆在GOAT-Bench上较仅上下文独立会话分别提升s-SR 18.6和22.6个百分点，并用SLAM位姿在GOAT-Bench达到83.7 s-SR、36.9 e-SR，在IR2R-CE达到85.9 s-SR。<br>
◆发现结构化恢复交接优于等长摘要，长期部署中的经验整合也能超越仅保留地图与任务记录。这些结果表明，终身导航的关键在于连续推理会话如何基于先前经验，而非仅提升单任务能力。</p></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2609.32626">World SLAM Model: Joint World Modeling for SLAM and Navigation</a><p>本文提出World SLAM Model（WSM），一个将SLAM范式直接融入下游导航的统一框架，而非仅把SLAM当作提供位姿、地图或token的上游模块。<br>
◆ 将SLAM的增量状态更新、持久记忆与后端误差细化机制引入导航，使智能体在交互中维持一致的世界状态。<br>
◆ 给定当前观测和导航目标，联合预测未来视觉状态并估计相机运动与密集几何，把视觉预测锚定在不断演化的空间世界状态上。<br>
◆ 该空间状态随新观测持续更新，并直接支撑动作生成与闭环导航。<br>
◆ 采用端到端联合导航-SLAM目标训练，让导航直接受益于SLAM式状态维护和细化，同时保持准确几何估计。<br>
实验表明该方法在提升导航性能的同时保持较强SLAM精度，显示SLAM可作为长时程世界建模与具身交互的内在机制。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31418">CognitiveReality: Robot-Agnostic Semantic Gaussian Mapping with an LLM Agent for Immersive Collaborative VR Teleoperation</a><p>CognitiveReality将机器人RGB-D流构建为实时、开放词汇语义索引的高斯-TSDF地图，并让VR遥操作员与工具调用型LLM代理共享同一场景表示。<br>
◆ 提出机器人无关映射框架，同一mapper二进制仅靠配置即可接入机器人SLAM、关节运动学、动捕或内联视觉追踪等位姿源。<br>
◆ 用影子追踪器和关键帧锚定PnP桥接定位中断，并以2Hz维护开放词汇实例身份及逐物体观测质量。<br>
◆ 将语音和控制器射线通过经验证的类型化工具与操作员确认动作，接地到持久场景对象上。<br>
◆ 在受控代理评测中，本地Qwen3-VL-8B路由器达到81.24%工具精确匹配，合并感知回放正确重定向101个被吸收对象ID。<br>
◆ 在机器人数据上超过高斯与SDF基线2至8dB，5至40秒SLAM中断内姿态误差保持1至8cm；两只四足机器人实机完成26/30导航和20/20重观测请求，物体质量提升2至5dB。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31396">Augmented Reality Interfaces for Human-Robot Collaboration: Development of a ROS 2-Based Sensor Streaming Framework and Validation via SLAM Algorithms</a><p>本文面向工业4.0下HRC对双向、直观、高效通信的需求，开发并验证了连接Magic Leap 2 AR头显与ROS 2生态的传感器流传输框架，核心贡献是打通AR设备与机器人系统的实时数据通道。<br>
◆ 构建Magic Leap 2与ROS 2之间的实时传感器流传输架构，实现AR头显多源数据向机器人生态的接入。<br>
◆ 基于Unity和ROSTCP-Connector开发头显端应用，将姿态跟踪、相机和环境传感器数据发布到ROS 2专用话题。<br>
◆ 采用SLAM算法对生成数据流的精度、延迟和鲁棒性进行验证，证明该框架具备稳定传输能力。<br>
◆ 为HRC中的安全实时交互、共享空间感知以及复杂场景下机器人控制与监督提供新基础与视角。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30947">DAPEVO: Deep Adaptive Patch Frame-Event Visual Odometry</a><p>DAPEVO是一种学习式帧-事件视觉里程计，核心是在共享图像块位置独立估计图像与事件对应，并在运动细化前融合两种模态的相关证据。<br>
◆ 它为每个跟踪图像块维护图像和事件描述子，并用可学习标量门逐块-帧边融合模态相关嵌入，再经共享循环细化与光束法平差更新。<br>
◆ 它支持纯事件观测，在RGB帧稀疏或缺失时仍能持续跟踪。<br>
◆ 它采用模态感知关键帧剔除，以保留稀缺帧约束。<br>
在UZH-FPV仅保留六分之一RGB帧时，其绝对轨迹误差从1.00米仅升至1.36米，而DPVO和RAMP-VO分别增大约3.7倍和3.1倍。<br>
在TartanEvent 3Hz RGB输入下其ATE仍低于1米，DPVO和RAMP-VO超过9米；退化RGB下为0.60米，优于两者超过4米及纯事件DEVO的0.87米。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30459">VkVIO: Cross-platform GPU Acceleration for Visual-Inertial Odometry with Vulkan</a><p>VkVIO 提出了首个基于 Vulkan 的跨平台 GPU 加速视觉惯性里程计系统，面向机器人、XR 等资源受限平台降低延迟与功耗。<br>
◆ 采用厂商无关的 Vulkan API 替代 CUDA，使 GPU 加速 VIO 可部署在嵌入式、移动端、XR 头显等多类硬件，而不再绑定单一 GPU 厂商。<br>
◆ 在保持实时所需的因果估计前提下实现 state-of-the-art 精度，兼顾实时性与准确性。<br>
◆ 在工作站、笔记本和极低成本单板机等多样设备上部署，并在相同硬件上优于基于 CUDA 的系统。<br>
该系统证明跨平台 GPU 加速可在低成本、低功耗设备上实现低延迟 VIO，为机器人和 XR 感知提供更广泛部署可能。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28727">PTC-Bias: Phoneme-Level Temporal Competition for Bias Retrieval and Post-Decoding Correction in Speech LLMs</a><p>本文提出PTC-Bias，一个基于音素级时间竞争的两阶段SpeechLLM上下文偏置框架，用于高效利用大偏置词表并提升罕见词识别。<br>
◆ 预填充阶段执行帧同步音素解码，并让候选发音进行时间竞争，生成紧凑偏置词短名单和对应语音区间。<br>
◆ 解码后仅在检索区间内，对候选与不匹配转写片段做局部二次竞争，选择性校正同音近音和分词错误，同时保留正确转写。<br>
◆ 两阶段共享同一套音素后验，且不增加额外SpeechLLM前向计算，兼顾效率与准确性。<br>
在LibriSpeech上，该方法对两个SpeechLLM及最多2000词偏置表均取得一致增益。<br>
以Prompt-SLAM-ASR-7B和2000词为例，其B-WER相对CTC-Filter在test-clean/test-other降低23.4%/23.9%，U-WER几乎不变。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.27702">DAVIO: Dense Monocular-Inertial SLAM with Feed-Forward Initialization and Pose-Conditioned Mapping</a><p>本文提出DAVIO，一种仅用相机和IMU即可实时运行的稠密米制SLAM系统，解决传统VIO依赖视差且只能稀疏建图、前馈深度模型又缺乏米制尺度和重力的问题。<br>
◆ 采用单一多视图深度模型Depth Anything 3同时完成启动初始化与姿态条件化建图。<br>
◆ 启动时用五图像窗口与预积分IMU构成无特征线性系统，经鲁棒条件检查求解后，通过缓冲回放引导VIO滤波器，实现无需等待视差的快速米制启动。<br>
◆ 跟踪时以滤波器米制位姿条件化深度模型，残差尺度仅沿视线校正，保留米制相机基线。<br>
◆ 构建保重力子图图与漂移门控重访，持续精炼稠密地图。<br>
在EuRoC上，DAVIO启动更早、定位误差更低，且在相同位姿下建图优于SOTA前馈建图器；在ORI上达到或优于SOTA，GT位姿换成真实里程计时退化更小，并开源了实时稠密米制SLAM代码。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.27509">Know-Your-Scene (KYS)-SLAM: Hierarchical Semantic-Motion Priors for Feature Matching in Stereo Visual SLAM</a><p>本文提出KYS-SLAM，作为ORB-SLAM3的模块化扩展，把语义、全景与运动上下文从二元特征剔除重构为连续对应代价，在特征匹配阶段调制而非丢弃特征。<br>
◆ 将上下文可信度表达为分级匹配代价，替代传统语义/动态SLAM的特征拒绝，保留BA依赖的几何支撑。<br>
◆ 融合语义类别、实例身份与零样本运动分数的分层兼容性先验，约束结构合理性并降低独立运动物体特征权重。<br>
◆ 设计训练无关运动评分模块，用深度感知自运动模型拟合背景光流，并以自校准、覆盖感知阈值分类全景段，仅惩罚有充分运动证据者。<br>
◆ 在固定配置、无需逐序列调参下，21个双目序列上KITTI户外ATE RMSE降17.4%，EuRoC室内降27.7%，动态KITTI Tracking降6.6%，Virtual KITTI 2降17.8%至31.2%，无回归。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26766">TM-APR: Thermal Temporal-Memory Localization via Analytic Online Adaptation</a><p>本文针对热视觉位置识别在自主导航中环境依赖强、在线重训练开销大及动态非线性偏移难建模的问题，提出TM-APR框架。<br>
◆ 首次将解析类增量学习（ACIL）与域不变VPR结合，揭示无梯度矩阵更新可形成优于常规微调的强基线。<br>
◆ 发现ACIL与现代控制理论的代数等价，并将无迹传播、高斯混合划分与极小极大H∞优化嵌入更新循环，形成U-ACIL、GMM-ACIL和H∞-ACIL。<br>
◆ 这些机制增强了对极端非线性热波动的鲁棒建模，缓解标准ACIL因线性假设导致的在线失效。<br>
◆ 框架保证O(1)复杂度的精确闭式矩阵更新，无需反向传播，使在线学习延迟严格低于传感器采集间隔，消除实时SLAM轨迹跳变。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26315">ArborSplat: Online Semantic Gaussian Splatting SLAM for Orchards</a><p>ArborSplat提出面向果园的在线语义3D高斯泼溅SLAM，解决树干、棚架、果实等细长结构语义转移不可靠的问题。<br>
◆ 以LiDAR里程计跟踪，并直接在高斯地图上优化语义，摆脱纯外观驱动的优化限制。<br>
◆ 利用每个关键帧立体点云拟合地平面，并用类别特定高度带约束语义优化。<br>
◆ 在线融合多视图证据为语义点云，同时拒绝与局部地面或单目深度不一致的标签。<br>
◆ 通过类别约束细化为欠代表结构保留高斯容量，在低预算下提升树类训练视图精度。<br>
在苹果和梨园休眠、开花、采收期，12条全程路线ATE均低于0.5米；301帧共享片段上mIoU优于SGS-SLAM和GS3LAM，训练视图高0.23至0.50、留出高0.15至0.36，速度快1.7至7.5倍，SemGauss-SLAM全部显存不足。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25932">Unsigned Distance Maps on 2D Point Cloud Registration</a><p>本文面向激光里程计与SLAM中的二维点云配准，针对ICP每次迭代需最近邻搜索重算对应关系的问题，提出基于无符号距离图的方法。<br>
◆ 在离散网格上预计算到最近参考点的欧氏距离及其空间导数，将逐迭代最近邻搜索替换为O(1)查表。<br>
◆ 在SE(2)流形上推导点对点与点对平面误差模型，并用高斯-牛顿优化求解。<br>
在合成基准与真实IILABS 3D数据集上，预计算点对点变体优于其解析对应版本，并与点对平面方法取得有竞争力的激光里程计漂移。<br>
◆ 预计算梯度能在传感器噪声下正则化对应关系，提升配准稳健性。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25746">Dual Covariance Gaussian Splatting SLAM: Decoupling Rendering and Registration for Robust Real-Time Tracking</a><p>论文提出双协方差高斯泼溅SLAM，解决3DGS SLAM中同一高斯协方差既要优化渲染又要服务配准所导致的冲突。<br>
◆ 每个高斯只保留一个均值，但设置两个协方差：渲染协方差由建图器优化，跟踪协方差来自RGB-D传感器噪声模型。<br>
◆ 将跟踪协方差作为图像角点的高斯锚点，在深度几何较弱的约束方向上补充配准信息。<br>
◆ 在TUM RGB-D、ScanNet、Replica以及RealSense D435i采集的轮式与手持户外序列上验证，实现多场景鲁棒跟踪并降低里程计漂移。<br>
◆ 系统保持约60 FPS实时跟踪，兼顾鲁棒性与实时性。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24846">Range-Aided SLAM Initialization Exploiting Accurate Heading Information</a><p>本文针对距离辅助SLAM提出一种利用高精度航向信息的新型初始化方法。<br>
◆ 利用已知高精度航向将SLAM的可分离结构扩展到距离辅助场景，避免直接求解非线性RA-SLAM。<br>
◆ 第一阶段采用广义信赖域子问题，从非线性距离测量中求解应答器相对AUV的位置。<br>
◆ 第二阶段结合相对应答器位置与AUV已知航向，通过线性最小二乘同时估计应答器和AUV位置。<br>
◆ 将两阶段估计与高精度航向结合，为一般非线性RA-SLAM提供可靠初始化。<br>
该方法在真实AUV长基线距离测量与INS高精度航向数据集上验证了有效性。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24708">SPARSER: Sparse Variable Projection by Exploiting Separable Structure in Robotic Perception</a><p>本文针对机器人感知中的大规模非线性最小二乘问题，提出SPARSER框架，联合利用可分离结构与稀疏性，通过变量投影解析消去线性变量，从而在规范对称问题中实现降维求解。<br>
◆ 面向存在全局平移旋转等规范对称性的问题，构建了保持稀疏性的变量投影与矩阵自由Schur补框架，使VarPro可稳健用于SLAM等感知任务。<br>
◆ 设计无矩阵Schur补算子，高效计算约简代价、梯度及Hessian-向量积，可与迭代非线性最小二乘求解器集成。<br>
◆ 刻画了适用问题类别，识别可进一步解析简化的常见情形，并证明基于IRLS的鲁棒代价仍保留大部分可利用结构。<br>
◆ 在合成与真实SLAM、SNL、SfM基准上平均比先进基线快5至7倍，CPU和GPU均有效，个别数据集加速超40倍；异常值多机器人SLAM中鲁棒变体比先进GNC求解器快2至16倍。<br>
◆ 开源C++代码与全部数据集，促进可复现研究与实际部署。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24140">BayesianGS-SLAM: Uncertainty-Aware Neural Rendering SLAM via Probabilistic Formulation</a><p>◆提出BayesianGS-SLAM，一种不确定性感知的3D高斯泼溅SLAM框架，在概率形式下同时估计颜色与深度的预测不确定性，并贯穿整个SLAM流程复用。<br>
◆构建可处理概率公式，将传感器噪声不确定性与不透明度诱导的地图表示不确定性结合，并通过渲染过程传播。<br>
◆不同于仅关注颜色不确定性或仅在建图中使用不确定性的方法，该框架将预测不确定性同时集成到建图、跟踪与关键帧选择。<br>
◆在建图阶段用不确定性增强优化，在跟踪阶段以鲁棒位姿目标归一化渲染残差，抑制不可靠残差对位姿估计的影响。<br>
◆提出基于预测惊奇度的关键帧准则，利用不确定性判断新帧是否已被当前地图充分解释，从而减少冗余关键帧与建图调用。<br>
在真实RGB-D数据集上，该方法的深度不确定性-误差排序显著优于现有不确定性感知SLAM方法，并在保持有竞争力跟踪与渲染性能的同时降低关键帧和建图调用数量。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23491">Elevator-VIGS: Separating Elevator Motion from Robot Motion in Visual-Inertial Gaussian Splatting SLAM</a> · <a href="https://ruizhou-cn.github.io/elevator-vigs/">代码</a><p>Elevator-VIGS针对电梯内视觉与IMU观测冲突导致跟踪失败的问题，提出在视觉惯性高斯泼溅SLAM中持续跟踪与建图。其核心思路是不再把两种观测强行统一到同一坐标系，而是分离机器人相对电梯的运动与电梯相对世界的运动。<br>
◆ 将机器人位姿放在电梯坐标系中估计，并把电梯相对世界的运动建模为逐关键帧运输状态，包含上升位移与垂直速度，嵌入稠密视觉惯性光束法平差。<br>
◆ 利用视觉语言模型和深度网络零样本检测电梯乘坐，并在出发与到达时刻约束运输状态，从而稳定求解。<br>
◆ 在真实与模拟电梯序列上取得最优跟踪和渲染性能，同时在四个无电梯公开基准上保持VIGS-SLAM的先进水平。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21754">SFVO: Decoupled Confidence-Guided Stereo-Flow Visual Odometry with Bidirectional PnP</a><p>SFVO是一种对应关系驱动的立体视觉里程计框架，直接建立在预训练立体匹配与光流模型之上，以缓解单目尺度模糊并降低立体VO建模复杂度。<br>
它不直接从图像学习位姿，而是把学习到的立体和时间对应关系映射为几何约束，并预测哪些点可信。<br>
◆提出解耦置信图，分别建模旋转与平移的置信度，更好贴合视觉对应和6自由度变换的不同特性。<br>
◆统一利用预训练立体匹配与光流的互补几何信息，构建稠密对应驱动的几何约束，而非端到端回归位姿。<br>
◆在室内外数据集上实现鲁棒准确的位姿估计和强泛化能力，验证了对应驱动立体VO的有效性。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21597">HAT: Hypothesis-Anchored Tracking for Video Monocular Spacecraft Pose Estimation</a><p>论文提出HAT，一种利用帧间运动在配准与融合前筛选CAD姿态假设的因果视频单目航天器6DoF位姿估计框架。<br>
◆ 不逐帧独立选择最高分假设，而是保留竞争方向历史，并以选定姿态锚定单目SLAM估计的相对轨迹。<br>
◆ 通过稀疏锚点和姿态融合实现初始化后的逐帧输出，同时保持因果性，不修订过去估计。<br>
◆ 仅需标定RGB序列、度量CAD模型和目标图像区域，预训练姿态与SLAM网络无需目标特定训练或微调。<br>
在SPARK-2024、SwissCube、SHIRT和YCB-Video上，Mega-HAT与Pico-HAT相比独立MegaPose和PicoPose分别降低平均位姿误差9.4%和23.9%，持续FPS提升3.76倍和2.42倍，消融验证了组件贡献及不修订历史的影响。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21502">Adaptive World Memory 3D Foundation Model for Scalable 3D Mapping, Localization, and Rendering</a> · <a href="https://github.com/dtc111111/AWM-3DFM}{https://github.com/dtc111111/AWM-3DFM}">代码</a><p>本文提出一个以记忆为中心的3D基础模型，面向可扩展机器人定位、重建与高斯渲染，弥补现有模型在持久记忆、可扩展性和可渲染场景建模上的不足。<br>
◆ 提出自适应世界记忆机制，结合Transformer门控更新与测试时时空调节，通过时间状态演化和空间观测—状态一致性控制长序列中的token更新与遗忘。<br>
◆ 将记忆组织为局部子图，并融合渐进式建图与跟踪、回环检测及基于SL(4)的全局优化，兼顾局部精度与全局一致性。<br>
◆ 设计高斯重建头，把记忆增强特征解码为可渲染图元，在单一模型中统一相机位姿估计、稠密点云重建和真实感渲染。<br>
在公开基准及多机器人平台自采数据上，该模型在轨迹精度、重建完整性和渲染质量上优于现有3D基础重建与SLAM基线。<br>
这些结果支持自适应记忆作为持久机器人世界建模的基础，且数据集和代码将公开。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21347">Cube-Splat: High-Fidelity 360° Gaussian Splatting SLAM via Cubemap Factorization and Adjoint-Consistent Optimization</a> · <a href="https://github.com/guoxf304/CubeSplat">代码</a><p>Cube-Splat是首个面向全景图像的高斯泼溅SLAM框架，通过将每个360°帧分解为四个固定朝向、共享同一光心的虚拟针孔视图，解决了传统针孔SLAM难以直接处理全景输入的问题。<br>
◆ 提出以立方图前脸作为主位姿状态，并利用伴随映射聚合各面梯度，使多面观测能一致更新单一状态并严格保持跨视图几何一致性。<br>
◆ 设计基于聚合立方图光线的建图模块，稠密化并优化各向异性高斯，实现高保真、稠密的全景重建。<br>
◆ 发布SynPano，一个可扩展、照片级真实、支持参数化复杂轨迹和多模态真值的合成全景数据集，用于严格评测全景SLAM。<br>
◆ 在PALVIO、OmniBlender和SynPano等室内外基准上，Cube-Splat在跟踪精度与重建保真度上均达到SOTA。<br>
◆ 开源代码与SynPano数据集，为全景高斯泼溅SLAM提供可复现平台。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.19582">OmniCalib: Target-Free, Task-Structured Self-Calibration for Humanoid Robots</a><p>OmniCalib提出一种无标定物、任务结构化的人形机器人自校准流程，仅用机器人自身运动和板载传感，统一校准上肢14个臂关节零点及腕部、胸部相机外参，并扩展至下肢与多相机头部。<br>
◆ 任务结构化建模：每个模块把机器人原生任务匹配到参数块，检查可观测性，并只将受支持的校正写回CAD模型。<br>
◆ 无靶深度ICP：无需任何标定靶即可恢复14个臂关节零点和全部RGB-D外参，点面残差2.09 mm，左/右腕与胸相机外参修正约6.33–10.56 mm、0.929–1.74度。<br>
◆ 下肢零位恢复：四个静态双支撑姿态恢复12个下肢关节零位，注入偏移RMS误差0.063度。<br>
◆ 头部多相机标定：融合多相机视觉里程计、腿式里程计和动态补偿，仅平面行走取得平均SO(3)误差1.061度，最佳0.775度，接近iKalibr的0.902度。<br>
◆ 可验证性：相同注入偏移下ICP与ArUco均以优于0.1度编码器分辨率恢复14个关节零点，注入恢复和留出测试验证各可观测块。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.21114">Noctif3R: Feed-Forward Monocular Real-Time SLAM for Photon-Limited Scenes on Embedded Hardware</a><p>针对暗光下单目实时SLAM在嵌入式硬件上的交叉空白，论文量化了现有方法在低信噪比下常输出无信息轨迹：九个最暗档中DROID-SLAM全失败，VGGT-SLAM/CUT3R为八次、pi^3七次、DPV-SLAM四次。<br>
作者提出Noctif3R（SYS），以低光前馈点图前端和显式匹配门控实现实时跟踪，在可跟踪时误差最低，并在86.5%全黑帧的真实Spot视频中停止输出而非给虚假位姿。<br>
◆ 低光前馈点图前端与显式匹配门控，提升极暗低SNR下的有效跟踪并抑制无信息轨迹。<br>
◆ Jetson AGX Orin嵌入式执行路径，将建图、关键帧和后端降至384像素、跟踪降至256像素。<br>
◆ 两项逐帧位姿求解修复带来可复现帕累托改进，吞吐达1.28至1.42倍，误差降至0.964至0.68倍，峰值GPU显存少47%，每姿能耗少29%。<br>
◆ 构建位精确可复现噪声阶梯、重标注真实暗曝光和Spot暗房视频阶梯，系统评测暗光SLAM。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.21026">MAPLE-RF: Efficient Probabilistic RF Source Localization in Partially Explored Environments</a><p>本文聚焦部分探索地图中的单快照射频源定位，输出发射源位置的后验分布，并比较两种方法。<br>
◆ 将数字孪生式逐候选射线追踪定位扩展到部分地图，把未探索区域当作自由空间，并采用混合地图覆盖训练。<br>
◆ 提出MAPLE-RF，将估计到达路径角和信噪比编码为与地图已知度、占据及视距可见性对齐的网格通道，用U-Net一次前向为全部候选位置打分，推理时不做传播模拟。<br>
◆ 通过射线追踪仿真证明混合地图覆盖训练对两种方法都必要，且MAPLE-RF查询成本不依赖传播模型，比通用射线追踪全网格查询低两个数量级以上。<br>
实验显示数字孪生法在多数单快照指标上更准，MAPLE-RF精度接近；两者均优于高斯和高斯混合基线。<br>
在由自身估计引导的探索路径上，融合MAPLE-RF后验比对比方法在真实源附近赋予更高概率。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.21015">Towards Effective Visual-Inertial SLAM with Passive-Only Sensors for Low-Cost Autonomous Underwater Vehicles</a><p>本文针对低成本自主水下航行器，研究仅依赖被动式消费级传感器的视觉惯性SLAM，以替代DVL、USBL等昂贵工业套件。作者在低于1万美元的开源AUV平台上，使用立体相机、MEMS IMU和深度传感器，在完全无约束6自由度水下环境中验证导航性能。<br>
◆ 证明仅用被动式低成本传感器即可实现可用且高质量的VI-SLAM，无需DVL或USBL等昂贵硬件。<br>
◆ 系统评估现成SLAM包在真实无缆水下任务中的表现，并针对水下视觉与物理挑战提出传感器融合优化。<br>
◆ 提供面向大众的低成本水下SLAM基准，为苛刻实时海洋任务建立可复现的性能预期。<br>
这些工作表明，先进海洋机器人导航可突破财务门槛，更广泛地服务科研与爱好者社区。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20604">Semantic SLAM in Precision Agriculture using Bayesian Inference</a><p>本文提出一种面向精准农业自主机器人的实时语义世界建模框架，将物体及其语义属性的概率建图与基于g2o的图优化SLAM结合，并通过贝叶斯推断持续更新。系统利用植物类型、大小和健康等语义信息，使机器人在田间边执行任务边定位建图，从而降低对GPS的依赖。<br>
◆ 提出贝叶斯推断驱动的语义概率建图，可动态更新物体类别与属性。<br>
◆ 将语义建图与g2o图优化SLAM融合，实现不单纯依赖GPS的定位与建图。<br>
◆ 引入YOLOv8n从深度相机观测中提取植物语义，支撑农业场景实时感知。<br>
◆ 在Gazebo仿真和Spot机器人室内人工植物实验中验证，可实时建图至少400株植物。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20589">RawSLAM: Online HDR Gaussian SLAM from Linear Radiance</a><p>本文提出RawSLAM，是首个直接基于单曝光16位线性HDR图像进行在线跟踪与建图的Gaussian SLAM框架，突破现有密集SLAM依赖8位LDR输入及HDR重建离线处理的限制。其核心由三部分构成：无需MLP的对数高斯颜色参数化HDR高斯泼溅、Reinhard范围压缩光度目标，以及结构引导空间梯度加权。<br>
◆ 提出架构无关的HDR高斯泼溅模块，采用无MLP的对数参数化表示高斯颜色特征，可原生渲染线性场景辐射度。<br>
◆ 设计Reinhard范围压缩光度目标与结构引导空间梯度加权，提升极端光照下的跟踪与建图鲁棒性。<br>
◆ 同一公式可直接处理标准8位输入，并无缝迁移到SplaTAM、Gaussian SLAM和DROID-W，消除挑战光照序列中的跟踪失败。<br>
实验表明，该方法在轨迹和重建精度上优于直接HDR适配的MonoGS，在8位输入上约将MonoGS基线误差减半，并发布含10个真实室内序列的RawSLAM数据集，包括16位RAW图像、对齐深度、IMU和OptiTrack位姿。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20012">GRF-Recon: Global Ray-Field Optimization for Long-Sequence Feed-forward Reconstruction</a><p>本文提出面向长单目序列的统一前馈3D重建框架，缓解显存占用、局部几何退化和长期轨迹漂移问题。<br>
◆ 采用粗到细轨迹对齐并注入轻量几何先验，提升长序列全局一致性。<br>
◆ 通过LoRA适配将单目几何线索蒸馏进前馈主干，在保持推理效率的同时改善精细结构深度精度。<br>
◆ 设计混合权重稀疏射线场优化，利用高频几何特征引导局部点云精修并施加帧间射线约束，实现强跨帧几何耦合且保持可扩展性。<br>
◆ 提出高效轨迹拼接与联合射线误差优化策略，显式降低累积漂移。<br>
实验表明该方法轨迹精度可与代表性SLAM系统竞争，并在大规模场景中保持全局一致的三维重建。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19628">VGGT-GS SLAM: Uncalibrated Monocular Gaussian Splatting SLAM with Feed-Forward Priors</a><p>本文提出VGGT-GS SLAM，一个面向未标定单目视频的3D高斯泼溅SLAM系统。它从VGGT前馈位姿与深度先验出发，构建子图可微捆绑调整，联合优化相机位姿和三维高斯地图。系统还通过解析标定雅可比在线优化子图共享内参及径向切向畸变，实现无需预标定的跟踪与建图。<br>
◆ 将VGGT前馈位姿和深度先验引入单目3DGS SLAM，为未标定视频提供初始化与几何约束。<br>
◆ 提出子图可微捆绑调整，联合精化相机位姿、三维高斯地图以及共享内参与径向切向畸变。<br>
◆ 设计Gaussian-native alignment，实现序列子图间相机锚定尺度细化并验证回环候选以增强全局一致性。<br>
在标准室内基准上，未标定设置下定位精度和渲染质量均获一致提升，形成有力基线。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19533">SLAMSqueezeBench: Comparing SLAM Systems under Resource Constraints</a><p>本文提出SLAMSqueezeBench，一个在边缘硬件上测试SLAM系统现实资源约束的框架。现有SLAM系统多在孤立环境下构建和测试，现有基准也缺乏统一机制来比较资源受限下的SLAM性能。<br>
◆ 它能在执行期间对SLAM系统施加计算和内存资源限制，模拟真实边缘部署条件。<br>
◆ 它通过有限缓冲区满时丢帧来模拟真实相机帧采集过程。<br>
◆ 它统一比较九种SLAM系统，覆盖经典方法、学习型方法和高斯泼溅方法。<br>
作者表示该测试框架将在论文发表后向社区开放，以支持可复现和贴近实际的SLAM评估。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19518">AMB3R-SLAM: Kilometer-scale SLAM with Hierarchical Backend</a><p>AMB3R-SLAM提出一种可在单块消费级GPU上实时运行的单目SLAM系统，能从超1万帧中重建公里级轨迹。<br>
◆ 采用轻量前端实现低延迟在线跟踪，并用分层后端逐步强化局部、中层与全局一致性。<br>
◆ 摒弃依赖静态世界假设的捆绑调整，使系统无需额外设计即可自然应对复杂动态场景。<br>
◆ 支持将立体、RGB-D与LiDAR作为附加输入，具备多模态扩展能力。<br>
◆ 在9个数据集上取得强相机跟踪性能，将VBR和Oxford Spires上先前SOTA的ATE降低超70%。<br>
加入LiDAR后，在KITTI和VBR上进一步把ATE降至亚米级。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18893">SOL-SLAM: Inverse Compositional Gauss-Newton Direct Registration for Fast Sonar-Only Local SLAM</a><p>本文针对仅前视声纳局部SLAM的研究空白，提出SOL-SLAM。<br>
◆ 它采用密集直接配准，将完整声学强度扫描对齐到递归更新的局部地图，避免稀疏特征提取造成的信息丢失。<br>
◆ 它引入逆组合高斯牛顿优化，实现实时直接配准并显著降低计算开销。<br>
◆ 实验显示其平移误差显著优于稀疏关键点基线，并在大位移间隔下保持稳定亚米级跟踪。<br>
◆ 其里程计性能可媲美FLS、DVL与IMU多传感器融合，并在嵌入式资源受限平台上完成AUV现场验证。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17905">Co-occurrence-Aware Quadratic Assignment for Local Feature Matching in Simultaneous Localization and Mapping</a><p>本文针对视觉SLAM中最近邻匹配在多个候选代价相近时容易选错关键点对的问题，提出一种共现感知的局部特征匹配方法。<br>
◆ 将两对关键点之间的成对共现关系纳入匹配决策，以提升歧义场景下的匹配准确性。<br>
◆ 把关键点匹配建模为二次分配问题，从而统一表达共现约束与匹配代价。<br>
◆ 借助基于模拟分岔的Ising机器求解该NP-hard组合优化问题，突破传统计算机难以快速求解的限制。<br>
◆ 在HPatches数据集上，该方法相比传统方法将匹配精度提升约8个百分点。<br>
◆ 集成到ORB-SLAM3后，在KITTI中重复同形物体场景下，APE提升3.78倍，RPE提升2.85倍。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17387">PanoGS-SLAM: Panoramic 3D Gaussian Splatting SLAM</a><p>PanoGS-SLAM是首个基于3D高斯泼溅的全景稠密SLAM系统，面向机器人实时定位与高质量建图需求。它直接在球面域进行可微渲染与位姿优化，利用全向光度约束提升快速运动和大视角变化下的跟踪稳定性。<br>
◆ 提出球面一致光度损失，补偿等距柱状投影的面积畸变，增强几何一致性与鲁棒性。<br>
◆ 提出深度引导的高斯初始化策略，稳定新观测区域中的增量建图。<br>
在PALVIO和SynPano真实与合成全景基准上，其跟踪精度和渲染质量持续优于几何及GS基线，并实现快速前端收敛与实时性能。受控视场实验还表明，角覆盖增大会单调改善优化条件与收敛稳定性，凸显传感几何对可微高斯SLAM优化景观的关键影响。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17302">Online Geometric Change Detection via Scene Decomposition</a><p>本文提出CDSD，一种基于场景分解的在线几何变化检测框架，利用LiDAR或RGB-D帮助机器人在动态环境中实时识别倒树、开门等变化，服务于单会话和多会话自主任务规划。<br>
针对全局地图比较计算昂贵且难以支持单会话在线检测的问题，CDSD将环境空间分解为独特场景，并只比较各场景的稠密局部子图，从而高效完成变化检测与实时地图重建。<br>
◆ 首次提出基于子图的几何变化检测框架，避免全局地图比较，支持单会话在线检测。<br>
◆ 通过场景分解选择冗余信息最少的局部场景，提高变化检测的效率和针对性。<br>
◆ 为每个场景生成稠密且具代表性的子图，并检测不同视场子图之间的变化。<br>
◆ 将检测变化用于实时地图重建，并在ARL自采数据集和开源多会话数据集上验证有效性。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17168">HuMemSLAM: Efficient Human-Inspired Semantic Place Recognition for Robust Visual SLAM</a><p>针对传统视觉SLAM在感知歧义和感知变化下地点识别脆弱、而学习型VPR难以兼顾精度与实时性的问题，本文提出人类记忆与感知启发的语义地点识别方法。<br>
◆ 提出HuMem-VPR，融合自底向上的感知证据与自顶向下的上下文推理，利用二者双向关系实现高层地点语义理解。<br>
◆ 将HuMem-VPR与ORB-SLAM3集成形成HuMemSLAM，为几何后端提供更可靠的语义地点识别前端。<br>
◆ 在真实图像基准取得最高聚合检索精度，在CARLA保持竞争精度，并比评估的SOTA VPR降低约2至3倍延迟。<br>
在多个数据集族和在线实验中，HuMemSLAM较ORB-SLAM3原生检索显著提升integrated Recall@1，同时减少提交给几何后端的候选proposals。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15795">SURE-Map: Self-Correcting Streaming Geometric Foundation Model</a> · <a href="https://mingkai-liu.github.io/projects/sure-map/">代码</a><p>本文提出SURE-Map，一种面向流式几何基础模型的自校正框架，旨在解决有限上下文预测易受动态物体和弱纹理影响、局部误差累积导致几何畸变与长时尺度漂移的问题。<br>
◆ 显式建模跨视角几何不确定性：不同于单视角深度或点置信度，它直接衡量联合预测的位姿与深度是否产生几何一致的跨视角像素对应。<br>
◆ 提出多时间尺度自校正：快速连续帧推理保持流式效率，稀疏关键帧窗口推理提供更长程几何证据，周期性重校准近期轨迹尺度。<br>
该框架在长时在线前馈重建基准上取得新的最优性能。<br>
具体地，KITTI上ATE-RMSE从24.00降至17.24米，Oxford Spires从5.11降至4.74米，VBR从31.37降至28.58米。<br>
结合回环优化后，三者进一步降至15.17、4.63和22.12米。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15475">P-POSEMEM: Projective Semantic Memory for Consistent Language Grounding under Pose-Graph Rewrites</a><p>论文提出P-POSEMEM，解决SLAM位姿图优化、闭环与压缩时语言接地对象命名漂移的问题，将语义观测存为出生关键帧上的不可变事件。<br>
◆ 用Bayes-tree消除条件保留每个被边缘化关键帧的位姿后验，而非把检测钉死在会漂移的世界坐标。<br>
◆ 在重建的位姿、锚点与身份联合后验上积分语义似然，使查询不受图重写影响。<br>
◆ 提出Dproj，用推理等价全图与边缘化图间语言目标分布的总变差缺陷直接度量记忆一致性。<br>
在40个HM3DSem场景和112000次查询中，它复现全图oracle并减少目标翻转；761次闭环改写地图达47米时Dproj低于10^-13且0/288翻转，在线有界求解器下也优于冻结坐标。<br>
预注册阴性对照显示Dproj能捕捉与校准误差、导航成功不同的失败模式，且共享冻结检测器隔离出记忆一致性增益。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14936">Comparing Trajectories from Positions Alone: Curvature-Based Time Alignment and Drift Error Metric</a><p>论文针对机器人领域缺乏独立高精度参考轨迹，以及ATE/RPE评估中假设与参数常不明确的问题，提出面向状态估计、定位与SLAM的轨迹评估协议。<br>
◆ 提出基于曲率信号的新型时间对齐方法，可仅从位置信息比较轨迹并降低对独立高精度参考的依赖。<br>
◆ 提出按行驶距离归一化的漂移误差度量，使不同路径长度下的评估结果更可比。<br>
◆ 将时间同步、采样对齐和外参校准显式纳入评估流程，减少隐含假设造成的误导。<br>
◆ 通过敏感性分析定量刻画上述因素对评估结果的影响。<br>
◆ 形成更严格、可复现且标准化的轨迹评估协议，支持公平比较。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.09418">Valerant: An Automatic Navigable Game Map Generator via Action-Conditioned World Model Exploration</a><p>Valerant的核心贡献是提出一种无需训练的框架，将预训练动作条件世界模型转化为可通过探索构建3D游戏地图的WAM。<br>
◆ 无需训练，直接把预训练动作条件世界模型改造成用于3D游戏地图探索与构建的WAM。<br>
◆ 将预测性视觉推演与SLAM空间重建耦合，从动作条件视频中恢复持久3D几何与可导航空间。<br>
◆ 引入探索驱动动作选择，使智能体自主探索并逐步扩展游戏地图。<br>
◆ 实现从单张图像渐进生成持久、可移动和交互的3D游戏地图。<br>
◆ 把WAM交互从2D视觉模拟扩展到显式3D空间实例化，并为降低3D游戏地图人工制作成本提供新途径。</p></td></tr>
<tr><td>2026.09.13</td><td><a href="https://arxiv.org/pdf/2609.14634">SCOUT-SLAM: Structurally-Coupled Dual Uncertainty-Aware 3DGS SLAM in the Wild</a><p>论文针对真实动态场景中3DGS-SLAM相机跟踪与重建质量相互拖累的循环依赖问题，提出SCOUT-SLAM。其核心是结构耦合双不确定性框架，让跟踪不确定性与重建不确定性由共享基础网络联合估计。<br>
◆ 设计低秩适配网络，并以多视图特征一致性训练，使跟踪不确定性不再单纯依赖重建质量。<br>
◆ 引入空间自适应先验调制共享网络训练目标，避免重建不稳定在静态区域抬高不确定性并破坏共享表示。<br>
该框架由此打破“重建不稳导致不确定性失真，进而拖累跟踪与静态重建”的恶性循环。<br>
在TUM RGB-D、Bonn Dynamic、Wild-SLAM MoCap等动态基准上，SCOUT-SLAM实现了当前最优的相机跟踪精度与无伪影静态场景重建。</p></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.13733">FFVO: A Feedforward Pose Decoder for Long-Horizon Visual Odometry</a><p>论文提出FFVO，一种面向长时序视觉里程计的前馈位姿解码器，旨在解决长视频中相机位姿估计计算成本高、长上下文歧义与时序不稳定等问题。它在联合重建架构基础上进行位姿专用适配，实现高效且时序稳定的相机位姿估计。<br>
◆采用紧凑相机token表示，实现计算高效的时间聚合。<br>
◆设计分层局部到全局时间解码器，分离短程运动聚合与序列级整合，缓解几何歧义。<br>
◆引入中间轨迹监督，提升时序稳定性并减少抖动和漂移。<br>
在Waymo Open Dataset、KITTI及大规模私有基准上，FFVO优于现有前馈方法，显著降低抖动与漂移，证明其适用于长时序视觉里程计。</p></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.13691">MomentBA: Second-order Spatial Moments for Anisotropic Correspondence Uncertainty in Differentiable Bundle Adjustment</a><p>MomentBA是一种几何感知的捆绑调整框架，用于解决视觉里程计中对应关系不确定性被忽略或均匀化的问题。它从局部相似度响应的二阶空间矩直接推导各向异性对应不确定性，并转化为可解释的协方差估计。<br>
◆ 无需额外协方差预测网络，直接从匹配响应分布得到各向异性协方差。<br>
◆ 将对应特定的信息矩阵引入捆绑调整，实现不确定性感知的残差加权。<br>
◆ 把该建模嵌入可微分优化框架，建立对应不确定性与几何估计的直接联系。<br>
在EuRoC MAV和TartanAir v1 Hard上，MomentBA提升了单目视觉里程计精度，并比固定或各向同性不确定性模型取得更低旋转误差和更鲁棒轨迹。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12614">ProClosure: Hierarchical Room-Object Assignment using Progressive Boundary Closure from Monocular Video</a><p>论文提出ProClosure，从单目RGB视频恢复房间层并完成房间到物体的层次分配，以构建可用于机器人取物的3D场景图。<br>
◆ 统一处理门洞与未观测墙缺口，将两者都视为应封闭边界，避免把本应分开的房间错误合并。<br>
◆ 提出渐进边界闭包，逐步向内加厚边界并冻结已包围自由区域，使每个开口按自身尺度封闭，无需预设固定半径。<br>
◆ 以相机位姿作为房间种子，去除采样启发式，使房间分割具有确定性。<br>
◆ 利用开口处少视线穿越的特性分配物体，将物体归入覆盖其大部分范围的房间，提升房间与物体关联。<br>
在HM3D-Semantics的10层6场景上，与HOV-SG使用相同俯视图比较，房间F1从0.741升至0.890，物体到房间ARI从0.488升至0.696，且每层均领先。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.11766">Visual-SLAM for the detection of hidden tomatoes in greenhouses by Hierarchical Localization and GLOMAP for robotized harvesting</a><p>本文提出面向温室番茄机器人采收的低成本单目Visual-SLAM系统，将GLOMAP与Hierarchical Localization集成，实现隐藏番茄检测与三维作物建图，并在Agroconnect真实温室验证了几何精度。<br>
◆ 用单目相机替代LiDAR或立体相机，显著降低温室作物监测与建图的硬件成本。<br>
◆ 集成基于Structure-From-Motion的GLOMAP与Hierarchical Localization，生成番茄作物三维地图。<br>
◆ 采用粗到精分层定位：先全局检索生成位置假设，再在候选区域组合局部特征。<br>
◆ 能正确识别番茄簇，并重建被遮挡、传统视觉技术难以获取的番茄。<br>
◆ 通过人工真值测量果实尺寸、质心位置和朝向，验证低成本单目管线的几何精度。</p></td></tr>
<tr><td>2026.09.10</td><td><a href="https://arxiv.org/pdf/2609.12221">Chain-SLAM: Globally Consistent Backend for Multi-Session LiDAR SLAM via Chained Loop Closure</a> · <a href="https://ai4ce.github.io/Chain-SLAM/">代码</a><p>Chain-SLAM提出面向大规模多会话LiDAR SLAM的全局一致后端，实现在线多会话地图对齐与复用。<br>
◆ 设计链式回环闭合机制，通过邻接图将几何约束跨会话关键帧高效传播，以可靠短时回环触发长期一致性。<br>
◆ 采用GNSS邻近位置识别初始化跨会话对齐，并在统一因子图中在线检测回环、联合优化已加载地图与新轨迹。<br>
◆ 同时保持会话内和会话间几何一致性，无需动态物体移除，具备跨平台鲁棒性和极少超参数调节。<br>
实验证明其在大规模数据集上提升轨迹精度并实现稳健多会话集成，代码已开源以支持可复现研究。</p></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.10336">Odometer-Agnostic Drift Correction Using OpenStreetMap Lane Geometry</a><p>本文提出一种轻量、开源且与里程计无关的漂移校正方法，通过将短轨迹段直接对齐到OpenStreetMap车道中心线来抑制长期漂移。<br>
◆ 里程计无关：不绑定LiDAR或视觉等特定后端，可适配多种里程计。<br>
◆ 稀疏地图先验：仅依赖OSM车道几何，无需稠密地图或昂贵预处理。<br>
◆ 直接对齐建模：将漂移校正转化为近期里程计与车道中心线的直接对齐，而非复杂匹配管线。<br>
◆ 在线高效运行：支持在线校正，适合大规模或无回环环境。<br>
在LiDAR和视觉里程计实验中，该方法均稳定提升精度，且在严重漂移下增益尤其显著。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08626">MFVINS: Multiple Fisheye Camera-Based Visual Inertial System</a><p>本文提出MFVINS，一种多鱼眼相机与IMU融合的视觉惯性系统，旨在解决单目视觉在遮挡、光照变化和无纹理环境下误差累积的问题。<br>
◆提出IMU辅助的FAST特征跟踪器，实现多相机间高效提取与鲁棒匹配局部特征。<br>
◆在归一化图像平面上利用物理几何约束滤除鱼眼畸变导致的外点，提升位姿估计稳定性。<br>
◆提出基于学习深度估计并带物理有效性约束的重投影误差，用于捆绑调整优化，增强深度与几何一致性。<br>
◆系统以实时方式运行，充分发挥多相机对遮挡和无纹理区域的鲁棒优势，同时降低计算负担。<br>
在多种场景下与现有VINS方法对比，实验结果验证了MFVINS的有效性和实时性。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07617">Forecasting the Winner of a Live Tennis Match</a><p>论文核心贡献是提出Trace混合模型，融合赛前信息与比赛实时信息，实现网球比赛胜率的动态更新。该模型基于8222场大满贯比赛、超过150万分的逐点数据，并通过时间顺序划分训练、验证和测试集，在25%、50%、75%比赛进度时准确率分别达到76.06%、82.15%和88.34%。<br>
◆创新点一：采用混合建模策略，将赛前静态数据与实时比分、表现变化高效结合，克服了单一模型的适应性问题。<br>
◆创新点二：利用大规模逐点数据训练模型，使预测能够捕捉同一场比赛内的状态波动。<br>
◆创新点三：按时间顺序划分数据而非随机划分，更贴近真实预测场景，保证了评估的可靠性。<br>
◆创新点四：在比赛不同阶段均保持高准确率，证明混合建模用于实时网球预测的实用价值。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07497">Functional-SLAM: Interaction-Aware Mapping with Online Functional Scene Graphs</a> · <a href="https://github.com/Hbelief1998/Functional-SLAM-CoRL_2026">代码</a><p>Functional-SLAM提出首个在线递归维护功能场景图的SLAM框架，以支持交互感知中的实时功能地图构建。该框架结合锚点关键帧几何与功能上下文约束完成节点持久维护，并利用时间关系累积多帧证据，形成稳定的功能边。<br>
◆创新点一：首次将功能场景图作为在线SLAM状态，突破现有离线重建方法的实时性瓶颈。<br>
◆创新点二：融合几何与功能约束，保证在线地图中场景元素长期稳定可跟踪。<br>
◆创新点三：设计多帧时间证据累积机制，有效提升功能边判定的准确性和鲁棒性。<br>
◆创新点四：引入功能拓扑辅助回环检测，缓解重复外观或退化纹理下的位姿漂移，实验表明其精度优于同类SLAM系统。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07274">LightSplat: Real-Time High-Fidelity 3D Gaussian SLAM with Loop Closure</a><p>LightSplat提出一种混合表示的RGB-D SLAM框架，将局部稀疏特征用于稳定快速的跟踪，同时通过双线程后端渐进式构建稠密高斯子图，从而实现高保真在线重建。<br>
◆基于稀疏特征与高斯子图的双线程架构，兼顾了前端跟踪效率与后端稠密地图质量，并支持实时运行。<br>
◆利用特征加速的3DGS配准实现在线回环检测，再通过位姿图优化提升全局地图一致性。<br>
◆在多个数据集和真实机器人平台上验证了该方法能适应实际运动模式，重建质量接近当前最优水平，平均帧率达到8 FPS。<br>
这些贡献为3DGS在真实环境中的高效部署提供了稳健且实用的基座。</p></td></tr>
<tr><td>2026.09.05</td><td><a href="https://arxiv.org/pdf/2609.06074">NSFlow: End-to-End Differentiable Neuro-Symbolic Optical Flow for Visual Odometry</a><p>本文提出NSFlow，一个端到端可微分的神经符号光流框架，用于高效且鲁棒的视觉里程计前端。核心贡献在于融合CNN特征提取与经典Lucas-Kanade优化器，使两者在统一架构中联合训练。<br>
◆创新点一：构建混合神经符号系统，利用CNN提取鲁棒特征，同时保持经典优化方法的几何可解释性。<br>
◆创新点二：通过隐式微分实现跨迭代求解器的梯度传播，从而端到端优化特征提取与光流估计，无需显式展开迭代过程。<br>
◆创新点三：设计轻量级实时推理方案，能在嵌入式平台上运行，并可直接嵌入现有VO/VIO管线。实验表明，该方法在动态光照和低纹理场景下明显优于传统LK方法，且比纯回归深度网络精度更高、延迟更低。当集成到VIO系统中，平均轨迹误差降低42%，同时提升了跟踪稳定性。</p></td></tr>
<tr><td>2026.09.05</td><td><a href="https://arxiv.org/pdf/2609.05941">Moment-Matching Probabilistic Data Association for Optimization-Based SLAM</a><p>本文提出将概率数据关联（PDA）与基于优化的SLAM相结合的新方法，以应对复杂环境中的错误测量关联。方法在优化求解器之外增加处理阶段，通过矩匹配将多个测量与地标的概率关联转化为等效的线性高斯虚拟测量模型。这一转换使PDA更新能无缝嵌入任意优化SLAM框架，无需修改核心求解器。初步实验表明，在包含漏检和误检的场景中，该方法相较传统iSAM2能明显提升定位精度。主要贡献如下：<br>
◆ 提出在优化SLAM中概率化分配多个测量至地标，而非单一硬关联。<br>
◆ 利用矩匹配计算地标后验分布的均值和协方差，融合多假设关联信息。<br>
◆ 构建等效虚拟地标测量及线性高斯模型，使PDA可便捷集成于现有优化SLAM。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.05210">BLASt3R: Bundle Adjustment of Any Image Set with Multi-View Matching and Monocular Priors</a><p>该论文提出一种正则化的束调整框架，其核心贡献在于将快速多视角匹配器与单目先验相结合，用于初始化与正则化，从而在统一框架内同时支持在线VSLAM和离线无序图像集重建，并共享所有任务的超参数。实验表明，该方法在性能和速度权衡上优于传统、前馈及混合基线，尤其其无标定VSLAM方法超越了所有先前的有标定方法。<br>
◆ 提出快速多视角匹配器，显著降低视图间稠密对应估计的计算成本，提升可扩展性。<br>
◆ 引入单目先验作为初始化和正则化约束，增强鲁棒性与精度，缓解纯几何匹配的不适定性。<br>
◆ 统一优化框架无缝覆盖在线VSLAM与离线重建场景，无需任务专属调参，简化系统设计。<br>
◆ 在无标定配置下即可超越此前所有需要标定的VSLAM方法，突破了对精确相机内参的依赖。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.04802">Linguistic Trajectory Encoding for Efficient Long-Horizon Spatial Memory in Embodied Agents</a><p>该论文提出语言轨迹编码（LTE）和空间记忆基准（SMB），解决具身智能体在长时间跨度中动态对象状态变化难以用自然语言查询的问题。核心贡献是让每个对象的运动历史具备可语言查询的轨迹表示，并配套构建了基于EgoLife多日数据的评测基准。现有方法要么丢失细粒度运动细节，要么仅存坐标，或围绕即时任务组织，均缺乏可查询的逐对象时间线。LTE通过压缩动态对象运动历史，在长时程视频中实现高效的空间记忆。<br>
◆ 创新性地提出混合表示：将自然语言描述、稀疏空间锚点和视觉锚点结合，使对象的运动历史和状态转移可直接用语言查询。<br>
◆ 根据运动复杂度自适应压缩：对缺少可靠观测的时间段锚定到最近位置，同时用几何路点和语言描述保留运动精度，兼顾存储效率与准确性。<br>
◆ 构建了新的空间记忆基准SMB：基于EgoLife多日记录，专门评测语义轨迹检索和长时程对象检索，补充了现有基准缺少的能力测试。<br>
在SMB上，LTE语义轨迹检索成功率45.3%，长时程对象检索48.7%，远超基线。轨迹压缩达8.7至26.1倍，24小时视频查询延迟低于1秒，在Ego4D自然语言查询上也显著优于EgoVLPv2。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03891">A hybrid pipeline for dynamic ontology-based semantic mapping</a><p>本文提出了一种用于机器人语义建图的混合流水线系统，旨在提升机器人在复杂环境中的交互、物体操作和导航能力。该系统融合了基于单应性投影的几何建图与定位、目标检测、持续目标跟踪以及本体驱动的语义更新，构建出动态语义世界模型。<br>
系统的创新点主要体现在以下几个方面：<br>
◆ 采用外部标定相机结合单应性投影方法进行几何建图与定位，简化了传统SLAM流程。<br>
◆ 利用线性回归模型对真实世界坐标估计值进行校正，提高了几何定位精度。<br>
◆ 引入本体驱动的语义更新机制，实时融合感知数据持续更新物体实例、空间属性和语义关系。<br>
◆ 结合持续目标跟踪技术，实现对动态环境的稳定语义表征。<br>
◆ 选用本体作为知识表示形式，借助其层次化结构和语义表达能力，支持动态世界建模。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03794">A comparative study on the accuracy &amp; repeatability of mobile robotic platforms for the delivery of precision NDE measurement</a><p>本文针对大型航空航天结构精密无损检测（NDE）需求，对五种商用移动机器人平台（KUKA KMP-1500、KUKA KMR、MiR250、Boston Dynamics Spot、Clearpath Husky）在统一外部参考协议下进行了定位精度与重复性的系统比较研究。<br>
◆ 提出基于激光跟踪仪（约6微米地面真值）的通用评估工作流程，在统一协议下对多平台进行静态与分段轨迹定位精度的横向比较。<br>
◆ 采用多角点耦合标定方法恢复激光跟踪仪到机器人坐标系的变换及反射器偏移量，并通过普通最小二乘配合鲁棒估计剔除粗差。<br>
◆ 定量揭示了从最先进LiDAR SLAM平台到无地图视觉里程计各平台间精度与可标定性的显著差异，静态精度中位数从8.2毫米到63.5毫米不等，跨轨误差从6.9毫米到112.1毫米。<br>
◆ 关键结论是所有平台单独均无法满足0.2至1.0毫米的航空航天NDE公差，研究将结果转化为所需补充传感规模的量化设计输入（最优平台约一个数量级，最差近两个数量级），为平台选型提供了可复现的决策依据而非简单的可行性判断。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02798">AutoCompass: Accurate Visual Localization on Public Maps by Learning from Weak Labels</a><p>AutoCompass提出了一种基于弱标签训练神经地图匹配器的新监督方法,旨在解决传统方法依赖高精度绝对位姿标签的局限性。该方法在自动驾驶和第一人称视角基准测试中均显著优于依赖精确绝对位姿标签训练的模型。<br>
◆ 证明了航向标签并非必要,模型仅从原始GPS标签即可自动学习预测准确的航向信息,降低了标注成本。<br>
◆ 通过在原始GPS位置周围定义容忍区域,有效提升了定位的位置精度,使模型能够适应标签中的噪声。<br>
◆ 利用SLAM或SfM获得的训练图像间相对位姿作为更准确的监督信号,显著改善了模型的训练质量。<br>
◆ 提出了一种统一的弱监督训练范式,减少了对昂贵精确标注数据的依赖,同时在多个基准上取得更优性能。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.01899">TAPVid-MV: A Benchmark for Tracking Any Point in 3D Across Multiple Views</a><p>本文提出了TAPVid-MV，这是首个针对多个同步动态相机视角下长期3D点跟踪的基准数据集，包含284个序列、1142条标定相机流和109,769条点轨迹，覆盖室内外、机器人、人类活动、自动驾驶和合成场景等七个子集，所有轨迹均经人工视觉验证。<br>
◆ 首创多视角动态3D点跟踪基准，填补了现有单视频或静态多相机基准的空白，专注于运动相机下的长期跨视角跟踪。<br>
◆ 利用多种辅助模态（深度传感器、LiDAR、SLAM/SfM、网格模型和仿真）生成精确3D轨迹，并通过联合评估几何重建与点跟踪，揭示几何恢复是当前性能的主要瓶颈。<br>
◆ 在30多个基线方法的全面评测中，发现现有多视角跟踪器并未一致优于单目跟踪器，明确了未来研究方向。<br>
◆ 标注数据同时支持单目2D/3D跟踪、未来轨迹预测和4D重建等多任务，推动相关领域研究。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.01172">Monocular Depth Estimation from a Single Image: Progress and Opportunities</a><p>这篇综述系统回顾了单目深度估计从早期学习方法到基础模型时代的演变历程,梳理了十年研究中的关键挑战与核心洞见,包括相对深度与度量深度的区分以及室内外合成数据集的应用。在方法论层面,创新性地将基础模型方法划分为判别式与生成式两大范式,深入探讨了大规模预训练如DINOv3和合成数据对模型性能的提升作用。主要贡献与创新点包括:<br>
◆提出判别式与生成式的基础模型分类框架,为该领域提供了新的方法论视角<br>
◆系统整合定量基准与定性示例的多维度模型比较方法<br>
◆将单图深度估计自然延伸至视频领域,扩展了研究边界<br>
◆从视觉SLAM、内容生成到机器人感知等多个维度展示了深度估计的实际应用价值。最后,论文指出了基础模型时代下的开放挑战和未来研究方向,为该领域的进一步发展提供了路线图。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.00775">VOIM: Training-Free Open-Vocabulary 3D Instance Mapping for RGB-D and Monocular SLAM</a><p>VOIM提出了一种无需训练的体素级在线实例管理框架，能够从RGB-D或单目RGB构建开放词汇的3D实例地图，填补了训练免系统在单目RGB场景下的空白。其核心思想是推迟标签与实例的判定决策，待软证据在多视角下逐体素累积后再做决定，避免了在首次检测证据最弱时仓促提交。通过统一映射阶段，在ScanNet++的四种感知配置下均超越现有最强在线RGB-D系统OVO-SLAM 4.8至11.7 mIoU，并在十场景中全部胜出，同一系统无需修改即可迁移到纯单目RGB输入。<br>
◆ 推迟决策机制：不在首次检测时即定标签和实例，而是让软证据在多视角下逐体素累积后再判定，提升地图一致性。<br>
◆ 体素级在线实例管理：无需训练，结合现成感知模型，将标签与实例解耦到映射阶段处理。<br>
◆ 统一框架支持RGB-D与单目RGB：同一系统无需修改即可在两种输入下工作，填补了训练免系统在单目RGB上的空白。<br>
◆ 在ScanNet++上以44.07 mIoU显著优于基线32.37，10个场景全部胜出，池化得分33.31对比25.97。</p></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.30690">Failure or Drift? Evaluating Monocular SLAM under Synthetic and Real-World Corruptions</a> · <a href="https://github.com/abhaythomas/master_thesis_vslamlab_robustness">代码</a><p>本文针对单目SLAM在恶劣条件下的鲁棒性评估问题,系统比较了经典特征法系统与两种学习跟踪器在图像空间、几何感知及复合扰动下的表现,并与4Seasons真实恶劣场景结果进行对比。研究提出将评估指标从单一轨迹误差分离为显式跟踪失败与持续漂移两类,更准确刻画系统失效模式。<br>
核心贡献与创新点如下:<br>
◆ 提出跟踪失败与漂移分离评估框架,取代传统单一轨迹误差度量,能够区分系统是否彻底失效还是仅产生累积误差。<br>
◆ 揭示学习跟踪器将灾难性失败转化为持续甚至严重漂移的现象,改变了对学习SLAM鲁棒性的传统认知。<br>
◆ 发现合成扰动的物理保真度决定其预测真实场景能力:结构化雨雾代理可保持真实世界排序,而简单光照代理则会误导评估结论。<br>
◆ 为SLAM鲁棒性基准测试的扰动设计提供了实证依据,强调需谨慎选择合成代理以确保工程结论可靠性。</p></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.28288">GeoFF3D: Coordinate-Anchored Feed-Forward Reconstruction for Large-Scale UAV Mapping</a> · <a href="https://github.com/yanxian-ll/GeoFF3D">代码</a><p>GeoFF3D针对大范围无人机航测场景，提出一种结合坐标锚定前馈模型与空间大尺度重建框架(SLRF)的方法，直接在重力对齐的Z-up度量坐标系下预测相机位姿与稠密点图，避免了近共线轨迹下Sim(3)对齐的不稳定性问题。SLRF将图像划分为空间重叠的块，通过共享视图先验传播与分层聚合实现可扩展的多块重建，并可适配不同的有界视图模型。<br>
◆采用地理参考的相机平移量作为锚点，将位姿和点云预测统一到Z-up度量坐标系中，省去了局部归一化变换。<br>
◆设计空间大尺度重建框架SLRF，通过分块划分、共享视图先验传播和层次聚合支持大规模增量重建。<br>
◆回避了传统Sim(3)全局对齐在近共线无人机轨迹上易失败的问题。<br>
◆在9个航测区块上将F@5指标从0.829提升至0.877，在长序列UAVScenes上达到0.848，显著优于SLAM/流式基线的0.451，并能在大约5分钟内重建2000张图像，兼具精度与效率。</p></td></tr>
<tr><td>2026.08.30</td><td><a href="https://arxiv.org/pdf/2608.29927">Everybody Tracking Every Body</a><p>本文研究多人交互场景下基于多视角第一人称视频的3D人体姿态估计问题，通过集中式协调融合各佩戴者相机和IMU数据实现精准追踪。系统利用VIO SLAM技术获得高质量的自运动跟踪，并将第一人称视角对他人的观察视为稀疏、不连续且可靠性变化的外视角姿态线索。<br>
◆ 创新点一：提出基于扩散模型的方法，将头部运动估计与外视角姿态观测在内容与可靠性双重条件下进行融合，有效整合异质信息源。<br>
◆ 创新点二：采用单人动作捕捉数据与多人视频混合训练策略，使模型同时学习丰富的身体运动先验和视频观测可靠性先验。<br>
◆ 创新点三：在集中式架构下统一同步来自多个佩戴者的数据流，将传统单人自我中心感知拓展为协同式群体感知框架。在多人交互数据集上的实验表明，该融合方法在绝对与相对姿态精度上均优于纯运动基线和纯视觉基线。</p></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29003">RoSe-SLAM: Robust Semantic-Aware Gaussian Splatting SLAM from Dynamic Monocular Videos</a><p>RoSe-SLAM提出了一种面向动态非结构化环境的鲁棒语义感知高斯泼溅SLAM系统，通过整合2D基础模型的语义特征与几何运动线索，实现了对单目视频输入的准确相机跟踪与高质量静态场景重建。该方法突破了传统SLAM静态假设的局限，能够有效识别并解耦动态干扰物与静态背景。<br>
核心创新点如下：<br>
◆ 利用2D基础模型提取的语义特征替代传统手工语义标签，将丰富的语义信息蒸馏至高斯场中，实现语义感知的多视图一致性，显著提升动态环境下的几何重建与场景修复质量。<br>
◆ 提出时空运动掩码生成模块，兼顾长期运动监测与短期瞬态动态捕捉，实现对动态对象与静态背景的鲁棒有效解耦。<br>
◆ 在全局束调整中设计遮挡感知的关键帧选择机制，以遮挡程度作为关键帧优先级度量标准。<br>
◆ 引入多视图语义一致性模块，结合几何运动线索与语义先验动态过滤不可靠观测，重建精确的静态场景几何结构。<br>
该方法在TUM、Bonn和Wild-Mocap等动态基准数据集上的广泛实验表明，其在轨迹估计和静态场景建图方面均优于现有动态RGB SLAM基线方法。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28733">Generation of High-Level Concepts in 3D Scene Graphs via Autoregressive Diffusion</a><p>本文针对室内三维场景图(3DSG)中高层概念生成问题,提出了一种基于自回归扩散的统一图生成模型,能够从观测到的竖直平面自底向上构建任意层级深度的完整场景图。<br>
◆创新点一:将图结构生成与节点空间特征学习统一到单一自回归扩散模型中,克服了现有方法需要分别为结构和特征训练单独模型的局限,显著提升了对新类别与复杂层级的可扩展性。<br>
◆创新点二:实现了自底向上、跨任意层级深度的完整3DSG生成,仅以观测到的竖直平面为输入,即可联合推断出房间、楼层、建筑等高层度量-语义概念。<br>
◆创新点三:提出基于Fused Gromov-Wasserstein距离的图级评估方法,为生成3DSG与真值之间的比较提供了原则性的度量框架,弥补了传统节点级指标的不足。<br>
实验在涵盖合成场景、真实建筑平面图和机器人传感器数据的多种数据集上验证,所提方法一致超越所有学习方法和随机基线,并在最大层级和真实单层数据上击败了具有目标图大小先验的一次性生成模型。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27628">One year in a forest: Analyzing the challenges of autonomous navigation in subarctic environments</a><p>该论文报道了一项为期一年的亚寒带针叶林机器人实地部署研究，系统评估了自主导航在季节性变化环境中的性能与挑战。研究团队收集了64公里的数据，使用九种里程计、定位与建图方法，揭示了当前最先进算法在自相似场景和高雪堤等亚寒带条件下表现脆弱的规律。研究发现，复杂的SLAM算法相对纯本体感知基线仅带来有限的精度提升，却显著增加了系统不稳定性，且视觉SLAM受季节变化影响最为严重。<br>
◆ 首次开展长达一年的亚寒带森林机器人实地部署，系统性评估多种定位建图方法在季节性变化下的鲁棒性。<br>
◆ 揭示复杂SLAM相对本体感知基线精度增益有限但脆弱性显著增加的重要结论。<br>
◆ 通过分析位置漂移与特征及置信度权重的相关性，阐明视觉方法对季节变化尤为敏感。<br>
◆ 验证了跨季节定位中激光雷达方法鲁棒、视觉与雷达方法易失败的鲜明对比。<br>
◆ 提出基于雷达与激光雷达的多季节Teach and Repeat教学-复现方案，为长期野外自主导航提供实践参考。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27362">How exceptional was the Big Three era? Extremes and persistence in men&#x27;s professional tennis</a><p>这篇论文系统评估了&quot;三巨头&quot;时代在男子网球历史上的独特地位。作者基于1968至2025年间约19.8万场比赛数据，采用贝叶斯动态Bradley-Terry状态空间模型估计球员实力，通过跨越不同代际对手的间接比较来衡量统治力，并以是否突破高阈值来刻画&quot;领先&quot;程度。<br>
研究发现，仅德约科维奇在巅峰实力上明显超越同时代所有对手，而费德勒和纳达尔与博格、麦肯罗、伦德尔的水平在统计上无法区分。<br>
◆创新点之一：提出&quot;窗口均值&quot;而非&quot;连续在位&quot;来衡量持久性，避免了依赖参数估计的脆弱的连胜统计，使跨年代比较更为稳健。<br>
◆创新点之二：引入&quot;高阈值超越度&quot;概念，将统治力细分为峰值高度、领先人数和持续时间三个维度。<br>
◆创新点之三：真正区分当代与历史的特征不是顶级球员的实力高度，而是三位顶尖选手长期同时占据前三位置的协同持久性。<br>
◆创新点之四：揭示了1990年前后十二年间世界网坛上层并非&quot;无人问津&quot;而是&quot;被压缩&quot;，为理解三巨头现象提供了结构性背景。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26932">Contact-Aided Factor-Graph Localization for Underwater Sampling</a><p>针对自主水下航行器近海底采样时因低空视觉退化导致的尺度模糊、横向退化与漂移难题，本文提出了一种接触辅助因子图定位框架，将吸盘式机械臂的物理接触事件建模为因子图中的高置信度几何约束，从而在感知退化的水下环境中实现高精度状态估计。<br>
◆ 核心创新在于将接触事件作为隐式回环闭合机制，无需依赖外观式地点识别即可有效校正由惯性-DVL融合累积的结构性漂移。<br>
◆ 对视觉里程计相对位姿因子和地标方位-距离因子进行基于内点统计的不确定性自适应缩放，避免弱视觉帧破坏估计器稳定性。<br>
◆ 系统支持运动过程中完全在线自主初始化，并与惯导DVL、自适应视觉里程计及学习目标检测实现紧耦合。<br>
水池、港口和仿真环境的实验结果表明，该方法在轨迹漂移抑制和目标重访精度上显著优于滤波式导航与无接触图优化方法，凸显了具身物理交互作为水下定位原语的重要价值。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26868">CGS-SLAM: Collaborative Gaussian Splatting based SLAM for Multi-Agent Reconstruction</a><p>这篇论文提出了CGS-SLAM，一种基于3D高斯泼溅的多智能体协同SLAM系统，仅使用RGB图像和惯性数据即可实现高质量的场景重建与新视角合成，摆脱了对RGB-D传感器的依赖。其核心创新点如下：<br>
◆ 提出混合去中心化与中心化的协同架构，使多个智能体能够联合进行3D高斯泼溅建图，适用于消费级智能设备。<br>
◆ 在前端跟踪中利用惯性数据作为运动先验，并结合Depth Pro单目深度估计器恢复具有真实度量的局部地图。<br>
◆ 设计基于空间重叠的动态关键帧共享机制，通过关键帧编码的智能交互增强子地图之间的对齐精度。<br>
◆ 在中心服务器引入VGGT作为视图对齐模型完成子地图融合，利用双向通信策略在GNSS拒止环境下显著降低带宽开销。<br>
实验在多个公开数据集上的结果表明，CGS-SLAM在跟踪精度、渲染质量以及子地图对齐准确性方面均优于当前最先进的方法。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25799">AGRO-Nav: Autonomous Graph-based Orchard Navigation</a><p>AGRO-Nav提出了一种面向果园环境的自动化全局路径规划框架，旨在解决几何无关的栅格规划器在窄行距、高密度果树场景中容易偏离行中心、引发碰撞的问题。系统首先从SLAM点云中拟合树干聚集的行线，无需人工路标点即可自动构建稀疏的拓扑图，刻画行内与行间的连接关系。在此基础上，通过Dijkstra搜索获得全局路径，并使用任意角度的Theta*段连接起点和目标，最后用三次B样条进行平滑。真实果园实验中，AGRO-Nav的行中心跟踪均方误差约为0.08米，显著优于A*和Theta*基线，规划速度也快约四到五倍。仿真结果进一步表明，该方法在树木密度降至70%时仍保持稳定，而基于RANSAC的基线则出现性能退化，体现出良好的鲁棒性。<br>
◆ 创新点一：无需人工路标，从SLAM点云拟合树行后自动构建稀疏拓扑图，实现行内与行间连通性的全自动化建模。<br>
◆ 创新点二：融合Dijkstra图搜索、任意角度Theta*和三次B样条平滑，生成由直线段与受控转弯组成的果园专属轨迹。<br>
◆ 创新点三：在真实果园中实现0.08米的行中心跟踪精度，显著优于A*与Theta*基线，同时规划效率提升约四至五倍。<br>
◆ 创新点四：在树木密度降低等挑战场景下保持稳定性能，相比RANSAC中线基线展现出更强的鲁棒性与泛化能力。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23290">Spotter: Efficient Urban Visual Localization via Geo-Referenced Facade Landmarks in GPS-Degraded Environments</a><p>本文提出Spotter框架,旨在解决城市峡谷等GPS信号退化环境下的精确视觉定位难题。现有方法依赖GPS但易受多径效应影响,视觉里程计存在累积漂移,而基于地图匹配的方法计算开销过大,难以在边缘设备实时运行。Spotter的核心思路是利用建筑物立面作为可靠的全局地理参考,同时保留融合GPS信号的能力。<br>
◆创新点:利用建筑物立面作为全局地理参考,缓解GPS退化环境下的定位漂移问题<br>
◆离线阶段处理Google街景全景图,通过语义立面分割结合多视角立体深度与地图数据,构建轻量化的度量数据库<br>
◆运行时采用级联式检索与几何验证流水线,实现细粒度的全局相机定位,兼顾精度与效率<br>
◆框架具备GPS融合能力,可在GPS可用时增强定位鲁棒性<br>
◆发布了基于可穿戴智能眼镜在巴塞罗那多个区域采集的行人序列新基准数据集<br>
实验结果表明,Spotter在定位精度上优于基于里程计的基线方法,并以显著更高的帧率达到了与当前最优地图方法相当的精度,适合在边缘平台实时部署。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23055">Macro-Action Topological Navigation under Noisy Localization using Reinforcement Learning</a><p>本文研究在大型照片级真实感3D环境中通过强化学习进行导航的问题，让智能体仅依靠相机自主估计位姿，而非依赖仿真器真实位姿。该方法建立在作者此前的对象中心拓扑控制器基础上，但用机载位姿估计取代了真实位姿读数。<br>
◆ 创新点一：为每个对象维护ORB特征库，当对象再次出现时获得粗略位姿测量，由极简扩展卡尔曼滤波与运动模型融合。<br>
◆ 创新点二：模仿生物导航机制，用局部一致的位姿替代完整SLAM，利用智能体与附近对象的共同漂移特性完成短边导航和视觉锁定。<br>
◆ 创新点三：在Habitat仿真器中实现仅依赖视觉的端到端导航，无需真实位姿即可在大型3D公寓中按顺序到达多个目标对象。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23040">RoboRacer Arena: Scaling High-Fidelity Autonomous Racing in Isaac Sim</a><p>RoboRacer Arena是面向1:10比例自动驾驶赛车的高保真仿真平台，旨在解决传统占用栅格仿真器缺乏物理接触、3D仿真器需逐个建模赛道导致可扩展性差的难题。<br>
◆系统通过洪水填充算法从占用地图中自动提取可行驶走廊与赛道边界，并利用距离场定义碰撞边界，将路面、碰撞属性与材质装配为USD场景，实现Isaac Sim中3D环境的自动化与可重复生成。<br>
◆支持多种输入来源，包括SLAM建图、等比缩放的F1赛道以及自然语言描述，借助Gemma 4 31B模型将文本直接转换为赛道规范而无需指定任何坐标。<br>
◆采用几何筛选、程序化生成和栅格级验证保证一致性与可重复性，30组匹配试验中全部生成地图均通过验证。<br>
◆平台目前已包含130条赛道，初始化时间随栅格尺寸线性增长于1.18至2.48秒之间，256辆并行刚体车辆仿真可达8707 vehicle-steps/秒（不含渲染与策略执行时间）。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23012">Misanthrope: A Privacy-Preserving Keypoint Detector</a> · <a href="https://github.com/fratopa/misanthrope">代码</a><p>该论文提出了Misanthrope，一种隐私保护的关键点检测器，旨在解决图像匹配中本地特征易受反演攻击、泄露人物隐私的难题。其核心思路是通过自蒸馏训练使检测器主动避免在人物区域提取关键点，从源头缓解隐私风险而非依赖事后模糊处理。论文同时揭示了传统特征检测管线反演出的图像能够用于人物检测与重识别，验证了隐私威胁的严重性。<br>
◆ 首次提出从源头抑制而非事后处理的关键点隐私保护范式，通过自蒸馏训练让检测器主动规避人物区域。<br>
◆ 在Image Matching Challenge 2021 Phototourism测试集的9个场景中，7个场景的稀疏特征提取性能达到最优。<br>
◆ 在人物作为干扰物的困难场景（如摄影旅游和野外里程计）中，匹配性能超越当前最优方法。<br>
◆ 公开了模型与评估脚本，推动隐私保护视觉定位的进一步研究。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22906">AquaFlow: A Monocular Gaussian Splatting SLAM for Underwater Streaming Reconstruction</a><p>该论文提出了AquaFlow，一个面向水下场景的单目高斯泼溅流式重建框架，旨在解决水下视觉退化（如光线衰减与散射）导致的相机位姿估计不准和场景几何失真问题，从而实现高效高保真的水下三维重建。<br>
◆ 基于大规模水下数据对3D视觉基础模型进行微调，实现了对水下退化图像的鲁棒位姿与点图估计。<br>
◆ 提出了介质引导的增量式高斯初始化策略，支持流式建图，兼顾效率与稳定性。<br>
◆ 设计了流式兼容的混合场景表示，将结构化的距离条件神经高斯与物理启发的水下光学成像模型相结合，有效补偿水体对图像形成的影响。<br>
此外，作者构建了一个涵盖62条多样化水下轨迹的综合数据集（包含公开基准与野外网络视频），为水下SLAM研究提供了重要资源。<br>
大量实验表明，AquaFlow在跟踪与渲染性能上均达到当前最优，相比WaterSplat-SLAM平均定位误差降低13.2%，PSNR提升4.74 dB。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22896">SuperMap: A Spatio-Temporal SLAM System for Visual-Language Navigation</a><p>本文针对人机共处环境中机器人导航面临的开放词汇感知与长期环境变化下的语义一致性挑战，提出SuperMap时空SLAM系统。系统融合高频几何SLAM与异步开放词汇感知，生成可查询的4D场景图表示，可与视觉-语言大模型自然对接实现组合查询。<br>
◆ 一致性驱动的建图引擎：结合3D感知实例关联与重激活机制，通过存在性与标签置信度的原则性更新，在遮挡、目标消失与场景变化下维持稳定身份并剪枝过时信息。<br>
◆ 异步解耦架构：将高频几何建图与稀疏开放词汇识别解耦，避免直接集成带来的身份漂移与语义陈旧问题。<br>
系统在含目标出现、消失与迁移的动态场景基准和真实机器人上完成验证，并以开源方式发布完整系统，为社区提供可部署的开放词汇时空建图基线。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.18632">Evaluation of Monocular SLAM Systems on High-Altitude Nadir UAV Footage</a><p>本文针对高空垂直摄影无人机视频中几何约束弱、感知混淆严重的问题，系统评估了五种主流单目SLAM系统的性能。实验在本地无人机飞行、合成城市场景以及长距离航拍序列上展开，并刻意不提供惯性或GNSS辅助，以纯视觉条件测试各系统鲁棒性。研究发现不同系统在环境与轨迹尺度差异下表现分化明显：MASt3R-SLAM在五段DJI局部飞行上取得最低水平误差，均值仅0.53%，而整体完成度上DROID-SLAM平均误差为2.88%表现最佳。论文指出所有系统在长距离GES和ALTO序列上均无法稳定保持全局轨迹形状，垂直位置估计仍然较差，即便具备回环能力大范围轨迹仍严重形变。<br>
◆ 首次针对高空垂直视角无人机视频对五种单目SLAM系统进行系统性基准评测，覆盖局部、合成与长距离多类数据。<br>
◆ 严格剥离惯性与GNSS辅助，纯粹评估单目视觉SLAM在受限条件下的真实性能上限。<br>
◆ 揭示了当前单目SLAM在长航程、大范围轨迹上全局一致性的固有不足，明确指出仅靠纯视觉方法尚不足以支撑可靠的航空自主导航。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19693">RIPE++: Reinforced Keypoint Learning from Positive Pairs Only</a> · <a href="https://github.com/fraunhoferhhi/RIPEpp">代码</a><p>本文针对稀疏关键点提取与匹配任务，提出了一种仅依赖正样本对的强化学习新方法RIPE++。现有RL方法依赖粗粒度二值奖励和负样本构造，限制训练稳定性和描述符区分能力。<br>
◆ 提出基于几何一致性的精细奖励机制，从单一正样本对同时推导奖励与惩罚，无需负样本对比即可获得足够监督信号，从而学习判别性强的检测器和描述符。<br>
◆ 将相同的RL目标扩展到匹配阶段，适配LightGlue框架，将MegaDepth1500的AUC@5从56.58提升至59.65。<br>
◆ 实现了从仅有部分视觉重叠的图像对出发的弱监督全流程稀疏匹配训练，在标准基准上达到与全监督方法相当的性能。<br>
◆ 在低纹理医学视频序列上验证了方法的有效性，此类场景通常缺少相机位姿且传统SfM易失败。</p></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.19059">LT-Mem: Volatility-Aware Spatio-Temporal Memory for Lifelong Scene Understanding</a><p>本文针对机器人在长期动态环境中的场景理解问题，指出当前系统存在&quot;时间健忘症&quot;缺陷，即无法跨会话维持物体级一致身份，导致难以回答&quot;绿色椅子在所有会话中出现过哪里&quot;之类的查询。为此提出LT-Mem框架，通过多会话SLAM骨干网络提供空间对齐的逐物体观测，并结合基于波动性策略的推理层，实现确定性身份保持与动态记忆演化的统一。<br>
◆ 提出LT-Mem框架，将空间对齐的实例级3D感知与波动性条件化的时序推理相统一，核心是确定性证据评分与波动性感知策略（覆盖/保持/多假设三选一）的协同设计。<br>
◆ 设计Tri-Memory三态记忆结构（Live当前态、Delta变化量、Meta事件历史），同时保存物体当前状态与跨会话演化轨迹，支持纵向物体中心推理。<br>
◆ 发布LT-VQA数据集与评测套件，包含多会话录像、持久身份标注及时序问答对，填补该领域基准空白。<br>
实验表明LT-Mem在所有指标上均优于基线方法，token消耗低一个数量级，消融实验证实性能增益来源于结构化记忆架构而非大语言模型容量本身的提升。</p></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18624">Evaluation of Image Matching Methods for Visual Odometry on UAVs</a><p>本论文针对无人机在GNSS信号失效情况下的导航难题，系统评估了多种图像匹配方法在视觉里程计(VO)任务中的性能。研究团队构建了基于下视相机的合成数据集，对传统SIFT与多种前沿深度学习匹配器进行了全面的对比实验。<br>
◆ 首次将包括最新RoMa在内的多种深度学习图像匹配方法系统性地应用于无人机下视视觉里程计任务<br>
◆ 揭示了RoMa匹配器综合表现最佳，但传统SIFT在特定场景下仍能超越部分所谓&quot;最先进&quot;的深度学习方法<br>
◆ 证明了深度学习匹配器在实际VO应用中尚未形成压倒性优势，传统方法在资源受限场景下仍具不可替代的价值<br>
该工作为无人机视觉导航系统的匹配方法选择提供了重要参考，并指出未来研究应更加关注实际应用中的鲁棒性与效率平衡。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17874">Jetson-ORB-SLAM3: Accuracy-Preserving GPU Implementation for Edge Computing Devices</a><p>本文针对边缘设备上视觉惯性SLAM系统因稠密特征提取与回环检测导致的高计算成本问题,提出了Jetson-ORB-SLAM3,采用前端GPU、后端CPU的异构架构,在NVIDIA Jetson Orin Nano上实现精度保持的实时加速。<br>
◆ GPU前端算法级完整复现CPU参考ORB检测器,关键点一致率达94.7%,描述子比特一致率达99.9%,真正实现精度保持而非近似加速。<br>
◆ 通过原生libnvinfer FP16 TensorRT引擎将CosPlace ResNet-50回环检测推理降至2.2ms每查询,较通用ONNX Runtime提升180倍,使学习式地点识别可在7W低功耗设备上与跟踪并发运行。<br>
◆ 在EuRoC、TUM-VI、KITTI三个数据集上验证GPU与CPU实现、嵌入式与桌面平台四种配置轨迹误差一致小于0.10cm,单目惯性模式平均达32FPS,精度与原始ORB-SLAM3相当。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17553">Scalix: Uncertainty-Aware Scale-Consistent Monocular SLAM</a><p>Scalix是一种面向移动机器人的实时单目SLAM框架,旨在解决单目视觉固有的尺度模糊问题。该方法将深度学习几何基础模型的预测结果集成到概率因子图优化中,无需依赖惯性测量单元即可实现度量尺度的状态估计。<br>
◆同时为深度模型引入逐像素深度不确定性与逐帧尺度不确定性,有效抑制噪声预测对优化的干扰<br>
◆将尺度预测视为独立测量值纳入因子图,通过多视图数据关联提升跨帧尺度一致性<br>
◆在恒速运动等视觉惯性系统失效的场景下仍能保持鲁棒的尺度估计<br>
在大规模室内外环境的实验中,Scalix在度量尺度和上至尺度基准测试上均达到当前最优性能,同时具备实时运行能力与良好的泛化性。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17512">Embodied-Navigator: Point, Think, Memorize, and Align for Efficient Navigation</a><p>该论文针对大视觉语言模型在具身导航中存在的动作空间不自然、推理僵化、记忆低效等问题，提出了TAMP-Nav统一框架。论文的核心创新体现在以下三个方面。<br>
◆ 点（Point）：提出像素到三维的动作范式，将导航重新建模为二维视觉提示任务，让VLM直接在二维像素上选点，再投影到三维坐标交由SLAM控制器执行，从而与VLM的二维预训练先验自然对齐。<br>
◆ 想与记（Think and Memorize）：设计选择性推理与锚点轨迹记忆机制，动态触发链式思维推理，仅在关键节点保留高保真记忆，将冗余轨迹压缩为轻量化的时空指示器，有效保留关键历史信息并增强时空感知。<br>
◆ 对齐（Align）：构建基于群体相对策略优化的两级对齐范式，将全局结果奖励与细粒度过程奖励叠加，对智能体进行密集监督，使其认知规划与物理环境反馈紧密对齐。<br>
实验表明TAMP-Nav在R2R-CE上达到66.2%的成功率，仅需9万条训练轨迹即实现了最先进的性能、运行时效率与样本效率的平衡。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16572">ViHaTeleop: A Low-Cost, Lightweight Visual-Haptic Teleoperation System for Dexterous Manipulation Learning</a><p>该论文针对低成本遥操作硬件难以采集接触关键演示数据的问题，提出了ViHaTeleop系统，核心目标是让低成本示教学习在灵巧操作任务中实用化。系统整体仅0.7公斤、成本约550美元，集成了基于SLAM的腕部追踪、相机手部追踪和通过线性谐振致动器（LRA）实现的逐指振动触觉反馈。<br>
◆创新点一：低成本轻量化视觉-触觉遥操作硬件方案，将SLAM腕部追踪、相机手部追踪与LRA逐指触觉反馈统一于一套0.7kg、550美元的设备中。<br>
◆创新点二：多项针对性设计选择，包括LED补光、广角鱼眼手部相机以及触觉感知的重定向约束，以提升接触任务的演示质量与稳定性。<br>
◆创新点三：在Isaac Sim中集成基于轻量深度相机的触觉代理，实现从多模态示教采集到视觉-触觉策略训练的完整仿真-现实流程。<br>
◆创新点四：九名参与者在六项接触关键任务上的用户研究表明，触觉反馈使所有任务成功率提升2.2至15.6个百分点，并在接触清晰度与抓握信心方面获得显著主观增益。<br>
◆创新点五：下游策略训练验证表明，融合触觉信息在插孔等接触关键子任务上较纯视觉策略提升17个百分点。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15501">Target Localization and Self-Calibration in a Multistatic Radar System</a><p>本文研究多基地雷达系统中的目标定位与接收机自标定问题,聚焦于平台移动性导致的接收机位姿不确定性这一关键挑战。作者针对执行双基地距离与方位测量的多基地雷达系统,推导了联合目标定位与接收机位姿估计的克拉美罗下界(CRLB),为算法性能提供了理论基准。在此基础上,提出了一种交替加权最小二乘(AWLS)算法,通过迭代优化同时估计目标位置与接收机位姿参数,有效缓解了参数耦合带来的估计偏差。<br>
◆ 推导了多基地雷达系统在双基地距离与方位联合测量下的CRLB,同时覆盖目标定位与接收机位姿估计,为性能评估提供统一理论基准。<br>
◆ 提出交替加权最小二乘算法,实现目标参数与接收机位姿参数的联合优化,在低中噪声水平下估计精度接近CRLB。<br>
◆ 通过蒙特卡洛仿真验证了算法在目标定位精度和接收机自标定方面的有效性,展示了其在协同SLAM和自主机器人网络等场景中的应用潜力。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15024">MotionGS-SLAM: Event-Modulated Gaussian Splatting for Motion-Blur Robust SLAM</a><p>MotionGS-SLAM针对运动模糊导致视觉SLAM系统失效的问题，提出了一种全新的解决思路。论文的核心贡献在于将运动模糊去除这一不适定反问题重新建模为适定的前向生成问题，在渲染流程中物理化地建模模糊形成过程。该方法利用事件相机微秒级时间分辨率且不受运动模糊影响的优势，结合3D高斯泼溅技术实现鲁棒的SLAM。<br>
创新点总结如下：<br>
◆ 范式转换：从去模糊的反问题转变为在渲染过程中生成式建模模糊形成的前向问题，将病态问题转化为良态问题。<br>
◆ 事件调制高斯核：提出新颖的事件调制机制，利用事件相机提供的精确运动线索动态调整每个高斯的光栅化方式。<br>
◆ 双重调制机制：在空间维度将2D高斯投影从各向同性圆点转变为沿运动方向的各向异性椭圆笔触（空间调制），在时间维度根据局部速度自适应调整曝光积分采样密度（时间调制）。<br>
◆ 联合优化框架：通过模糊感知的光度约束和事件约束，实现曝光内相机轨迹与三维场景几何的联合优化。<br>
大量实验表明，该方法在严重高速运动条件下，轨迹精度和地图质量均显著优于现有最先进方法。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.14996">HP2-SLAM: Adaptive Hybrid ICP for Robust and Efficient LiDAR SLAM</a><p>HP2-SLAM是一个面向LiDAR SLAM的极简而鲁棒的框架,旨在同时解决稳健性、精度和效率难以兼顾的核心难题。它针对传统几何方法在平面或重复场景中因标准ICP局限而性能下降的问题,提出了邻域大小自适应的混合ICP策略。<br>
◆ 提出平面感知的自适应阈值机制,根据局部几何结构和密度动态分类对应关系,实现在点对面和点对点残差之间的原则性平衡。<br>
◆ 无需特征工程、学习模块或数据集特定调参,即可在结构化与退化环境中保持稳定的位姿对齐。<br>
◆ 集成子图管理、回环检测和位姿图优化构成完整SLAM流水线,在公开数据集上一致超越强几何基线,同时在普通硬件上保持实时性能,证明精心设计的几何自适应策略能够兼顾泛化性、简洁性与效率。</p></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.14902">Geometry-Aware Online Mapping for 3D Gaussian Splatting SLAM</a><p>本文针对3D高斯泼溅(3DGS) SLAM系统在线建图时，沿用离线重建的初始化与密度控制启发式方法，在严格逐帧优化预算下表现脆弱的问题，提出在解耦的建图线程中引入几何感知的改进策略。研究指出在线SLAM中光度残差与位姿不确定性存在耦合关系，因此应针对性地设计高斯原语的扩展与精化机制。整体方法在几乎不增加计算开销的情况下持续提升了渲染质量。<br>
◆ 透射率保持的致密化策略，避免新增加的高斯原语破坏场景透射率分布，使增量建图更稳定。<br>
◆ 基于深度与相机内参的尺度感知初始化方法，为高斯原语提供几何上合理的初始尺度，减少离线启发式带来的脆弱性。<br>
◆ 误差引导的致密化机制，将新原语优先放置在高残差区域，使有限的计算与迭代资源聚焦于重建薄弱处。<br>
◆ 通过开源代码促进3DGS-SLAM领域的方法复现与进一步发展。</p></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.14027">E-S2Feat:Semantic-Guided Spiking Local Feature Detection and Description for Event Cameras</a><p>本文针对事件相机局部特征提取中存在的稀疏性、噪声和有限纹理等问题，提出了一种基于脉冲神经网络的框架E-S2Feat，用于在资源受限平台上实现高精度且高能效的局部特征检测与描述。该方法从特征表示和特征选择两个角度联合优化局部特征学习。<br>
◆ 模块特定的脉冲激活机制：在低比特能效推理下保留细粒度结构线索和判别性信息，提升特征表示的保真度。<br>
◆ 语义引导的特征调制机制：利用语义先验优化关键点响应分布，增强描述符的判别能力，引导模型提取几何稳定性更强、判别性更高的局部特征。<br>
实验表明，该方法在ECD和EDS数据集上的位姿估计精度显著优于SuperEvent等基线方法，理论计算能效相比其人工神经网络对应版本提升约4.8倍，并在TUM-VIE数据集的视觉惯性里程计实验中验证了在完整SLAM系统中的实用价值。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09620">A Semantic Communication Approach to Fiducial Marker Processing in 5G-Enabled Edge SLAM</a><p>本文针对5G边缘SLAM中信标标记处理的实时性与计算负载矛盾，提出了一种基于语义分割推理的协作框架。该方法将DeepTag风格的卷积神经网络在机器人端与边缘服务器之间进行切分，利用中间特征图作为面向任务的语义信息在无线链路上传输，避免了传统信标检测流程难以有效划分任务的局限。论文将所提框架集成到ROS2机器人架构中，并在真实5G测试平台上进行了端到端实验验证。<br>
◆ 提出面向5G边缘SLAM的信标标记语义分割推理框架，将检测任务在机器人与边缘服务器间灵活切分。<br>
◆ 以卷积神经网络中间特征作为任务导向的语义信息进行传输，显著降低无线通信负载同时保留关键点估计精度。<br>
◆ 在真实5G测试床上完成系统级集成与验证，定量分析了不同切分点下通信开销与计算精度的权衡关系，为连接机器人系统中深度视觉感知的通信感知部署提供了实用指导。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09146">Multi-Submap Implicit Neural SLAM with Local-to-Global Loop Closure for Large-Scale Scene Reconstruction</a> · <a href="https://github.com/dtc111111/MSN-SLAM}{https://github.com/dtc111111/MSN-SLAM}">代码</a><p>本文针对大规模场景下NeRF-SLAM面临的灾难性遗忘和轨迹漂移难题，提出了一种融合多子图架构与双层回环检测的神经SLAM系统。该系统通过渐进式建图策略动态分配神经子图，在保证高保真重建的同时有效控制显存消耗。<br>
◆ 提出了基于多子图的渐进式建图策略，动态分配子图以维持高保真表征并避免内存爆炸，同时缓解灾难性遗忘问题。<br>
◆ 集成光流跟踪模块以应对剧烈运动场景下的鲁棒位姿估计。<br>
◆ 设计局部到全局的回环闭合框架，利用基础模型提取高性能全局描述符，显著提升不同视角下的重定位精度。<br>
◆ 提出子图间在线蒸馏算法，在后端优化中强制重叠子图边界的几何与外观一致性，确保全局一致的大规模重建。<br>
作者还开发了定制化手持机电平台，在公开基准及自采的大规模室内外数据集上进行了广泛验证，并在车载计算单元上完成实际部署，实验表明该方法在重建质量与定位鲁棒性上均优于现有神经SLAM方法。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09112">ROEVO: Robust Organized Edge Feature-based Visual Odometry Using RGB-D Cameras</a> · <a href="https://github.com/liumingrui814/ROEVO">代码</a><p>本文提出了一种基于RGB-D相机、利用图像边缘特征的视觉里程计系统ROEVO，旨在充分挖掘边缘特征在纹理和结构表达上的潜力。现有边缘视觉里程计方法未能有效利用这些信息，作者通过引入一种新颖的&quot;组织化边缘&quot;特征表示，将分散的边缘像素转化为有序的序列簇，从而更好地保留和利用底层纹理与结构信息。该系统包含针对组织化边缘特性设计的跟踪与联合优化方法，实现了精确高效的位姿估计。实验表明，该方法在室内环境中具有出色的精度和鲁棒性，性能达到或优于当前最先进的方法。<br>
◆ 提出&quot;组织化边缘&quot;特征表示，将离散的边缘像素转化为有序的序列簇，并支持跨帧的边缘级关联以构建共视图。<br>
◆ 在跟踪阶段采用边缘级而非像素级的残差建模方式，实现鲁棒且精确的帧间配准。<br>
◆ 提出一种保持形状的边缘拟合方法，并设计将传统BA问题分解为拟合与配准两阶段的组织化边缘BA优化策略，有效保留结构完整性。</p></td></tr>
<tr><td>2026.08.09</td><td><a href="https://arxiv.org/pdf/2608.08949">EndoMD-SLAM: Endoscopic Gaussian Splatting SLAM under Optical Degradation with Memory and Static-Transient Decomposition</a><p>该论文针对内窥镜高斯泼溅SLAM系统在临床手术中遭遇光学退化（如移动碎屑、冲洗水伪影）时的失效问题，指出传统方法因严格依赖多视角光度一致性，会将伪影错误融入持久三维几何，导致严重跟踪漂移与不可逆的地图损坏。为此，作者提出了EndoMD-SLAM框架，通过专门设计的跟踪与建图机制在退化条件下保持系统稳定。<br>
◆在跟踪端，引入记忆驱动的门控机制，检测不可靠观测后暂停地图更新，并利用历史关键帧进行漂移感知的重定位。<br>
◆在建图端，采用自监督的静态-瞬态分解，将视觉污染物隔离到专用瞬态场，防止伪影与持久解剖地图发生结构性纠缠。<br>
此外，作者还从结肠镜视频中整理了针对退化场景的基准数据集，实验结果表明EndoMD-SLAM在严重退化下仍能保持几何完整性，将绝对轨迹误差降低91%，渲染保真度提升9.9 dB PSNR。</p></td></tr>
<tr><td>2026.08.09</td><td><a href="https://arxiv.org/pdf/2608.08585">EvTrajGS: Accurate and Efficient 3D Gaussian Splatting from Unposed Event Streams</a><p>EvTrajGS提出了一种基于3D高斯泼溅的无位姿事件流重建框架,旨在同时解决现有方法在重建质量与计算效率之间的权衡问题。该方法无需依赖计算昂贵的SLAM式流程,即可从粗略位姿先验出发实现可靠的联合位姿-场景优化。其核心创新包括以下三点:<br>
◆将相机运动建模为连续时间轨迹,以离散相机位姿进行初始化,为位姿精修提供统一表征。<br>
◆将相邻轨迹状态聚合成时间耦合位姿,在联合优化过程中促进时间一致的位姿更新。<br>
◆引入损失重加权的事件采样策略,自适应强调时间维度上重建不足的区间。<br>
大量合成与真实数据集实验表明,EvTrajGS在几何重建质量与位姿估计精度上均超越现有最优方法,PSNR提升3.8 dB,SSIM提高0.1,ATE RMSE降低超过40%,同时保持了较高的计算效率。</p></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06439">A Low-Latency ASIC Architecture for Real-Time Line Segment Detection</a><p>本文提出了一种面向实时线段检测的低延迟ASIC架构,基于步进长度算法并结合五项硬件专用优化技术,解决了深度学习方法资源消耗大、经典算法延迟受图像内容影响的问题。该架构采用全流水线设计,每时钟周期处理一个像素,具备确定性低延迟特性。<br>
◆ 基于寄存器的行缓冲与数据复用机制,降低存储访问开销<br>
◆ 无乘法器的MCM(多常数乘法)滤波结构,减少硬件资源<br>
◆ 8类角度量化,简化角度比较逻辑<br>
◆ 类CAM关联存储,实现单周期匹配<br>
◆ 优化的重复线段去除机制,提升输出质量<br>
在45nm CMOS工艺下,该设计在VGA分辨率下达到325 FPS(125 MHz时406 FPS),全高清下48 FPS,功耗仅25.54 mW,面积0.412 mm²。相比基于Line Hough Transform的90nm ASIC实现,功耗降低49%,帧率提升超过1.6倍,非常适合边缘计算等对实时性、低功耗与小面积有严格要求的应用场景。</p></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.03429">SLAMFormer-$\infty$: Infinite SLAM Transformer for Unbounded Frontend and Backend Processing</a><p>SLAMFormer-∞是首个支持无显式距离限制的前端与后端统一处理的几何Transformer，它突破了传统SLAM系统对范围扩展性的瓶颈。论文提出用记忆条件来定义输入帧的灵活坐标系和尺度，取代了以第一帧为锚点的传统建模范式，使结构条件表达更加丰富灵活。<br>
◆ 创新点一：提出基于记忆条件的灵活坐标系与尺度定义，摆脱对首帧锚点的依赖，实现无界长程处理能力。<br>
◆ 创新点二：前端在保持局部高效计算的同时，后端能够联合优化长程轨迹与场景几何，实现全局一致性。<br>
◆ 创新点三：在超过17公里的超长轨迹上成功运行，并在大规模数据集的轨迹估计与场景重建任务中取得领先或极具竞争力的性能，展现了出色的泛化能力。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.01914">CHOW-SLAM: Compact Hybrid Representation with Complementary Overlap Window Optimization for RGB-D SLAM</a> · <a href="https://github.com/jinjidexiaohuoban/CHOW-SLAM">代码</a><p>CHOW-SLAM提出了一种面向RGB-D SLAM的紧凑混合表示与互补重叠窗口优化框架,旨在解决现有NeRF-based SLAM系统在有限在线资源下难以同时构建空间与时间两类约束的问题。空间层面,该方法将参数化分支与哈希分支按平面与网格进行多尺度组织,并通过统一多输出解码器对齐TSDF与密度诱导的光线终止分布,从而在紧凑参数预算下保持几何与外观的判别性。时间层面,设计互补重叠窗口策略,在固定预算内保留近期帧、选取高重叠局部帧并引入时序分散的历史关键帧,结合损失感知的关键帧插入与BA调度,使优化免受短时重叠或弱关联历史观测的支配。整体流程采用ORB前端进行位姿初始化与跟踪,再以神经渲染优化提升跟踪稳定性。<br>
◆ 提出参数化-哈希(P-H)混合紧凑表示,按平面与网格跨尺度组织,并通过统一多输出解码器对齐TSDF与密度的光线终止分布,在紧凑参数预算下保持几何与外观判别性。<br>
◆ 设计互补重叠窗口优化策略,结合近期帧、高重叠局部帧与时序分散的历史关键帧,并以损失感知的关键帧插入与BA调度自适应调整优化强度。<br>
◆ 集成ORB前端跟踪与神经渲染优化,先进行几何位姿初始化,再通过渲染损失细化位姿,从而提升跟踪稳定性与精度。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.01706">UniSim-SLAM: Feed-Forward SLAM with Unified Sim(3) Optimization</a> · <a href="https://vision3d-lab.github.io/unisim-slam/">代码</a><p>UniSim-SLAM 是一套面向几何基础模型的前馈式 SLAM 系统，旨在解决现有方法在长序列下因输入视图差异导致的轨迹漂移和几何不一致问题。系统采用前后端协同架构，前端运行轻量级的两视图关键帧跟踪以保证低延迟，后端则周期性触发多视图子图细化以提供更强的几何约束。<br>
◆ 提出统一多层级 Sim(3) 因子图，联合优化全局关键帧位姿与子图位姿，融合时序两视图里程计边、视图到子图的桥接边以及子图间的连接与尺度约束，使异构局部坐标和尺度下产生的预测能在统一的相似变换空间内保持一致。<br>
◆ 引入基于深度统计量的尺度锚定机制，将多视图子图预测中的尺度信息可靠地传递到全局因子图中，从而在无需标定的情况下获得尺度一致的轨迹。<br>
◆ 在 TUM RGB-D 和 7-Scenes 无标定场景下达到当时最优精度，轨迹误差分别降低 38.5% 和 45.9%，验证了方法的有效性。</p></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.00931">Stipple: Real-Time Incremental Gaussian Splatting with Visual-Inertial Tracking</a><p>本文提出Stipple方法,将视觉惯性跟踪系统与3D高斯泼溅技术结合,实现了实时增量式的三维场景重建。针对3DGS预处理和训练步骤繁重、难以满足机器人和XR应用实时性需求的问题,作者通过利用Basalt视觉惯性里程计提供的高质量位姿和深度信息,设计了一种新的增量训练策略,避免了大量离线预处理。系统在跟踪线程并行运行重建流程,GPU渲染与跟踪解耦,显著提升了效率。该方法展示了SLAM与3DGS的互补价值,为实时三维重建提供了一条有前景的技术路线。<br>
核心创新点:<br>
◆ 基于Basalt视觉惯性跟踪系统与Brush(GPU无关的Rust实现)构建紧耦合的实时框架,直接复用跟踪线程生成的位姿与深度信息,大幅减少3DGS传统预处理开销。<br>
◆ 提出增量式训练策略,替代3DGS中耗时的全局优化步骤,使得高斯参数可随新数据持续更新,适合在线重建场景。<br>
◆ 将跟踪与重建并行化,设计高效的流水线使训练在跟踪线程运行的同时同步进行,实现真正的实时三维重建。<br>
◆ 引入多种实际工程优化,包括跨平台GPU抽象和内存管理改进,使整个管道能够在资源受限的机器人或XR设备上实时运行。</p></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.00925">Look Up and Look Back: Hidden Attention and Latent Orientation in a Frozen Foundation Model for Panoramic SLAM</a><p>本文针对单目全景SLAM中相机倾斜、尺度漂移和错误回环等问题，提出HALO-SLAM方法，核心贡献在于挖掘冻结全景几何基础模型的内部隐式线索。<br>
◆发现中间token隐式编码相机帧下的重力方向，无需IMU即可实现球面正立规范化。<br>
◆发现跨视图注意力可作为潜在回访地点的兼容性线索，并据此设计代价感知的三阶段级联回环检测（DBoW2事件检索+注意力兼容性过滤+稠密几何验证）。<br>
◆利用对称子图增强生成像素对齐的3D-3D对应，估计稳健的Sim(3)约束并与顺序约束联合优化。在5个真实全景基准的125条序列上达到100%成功率，ATE较最佳ERP原生基线降低30-88%。</p></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27194">VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion</a> · <a href="https://github.com/cvg/vidmap">代码</a><p>本文针对无约束视频的相机标定与度量位姿恢复问题，提出VidMap系统，旨在弥合SLAM与SfM两大主流方法之间的鸿沟。现有SLAM方法对初始化敏感、依赖已知标定，而传统SfM忽略图像时序且难以应对视觉对称与极端运动。VidMap融合了SLAM的强时序约束与离线SfM的全局优化灵活性，实现了对任意长且未标定视频的度量重建。系统利用宽基线稠密图像匹配技术，并以时序信息作为可靠的闭环检测核心线索，同时在全局优化中引入单目深度先验以恢复真实尺度。实验表明，该方法在极端运动和视觉对称等挑战性场景下，显著优于当前最先进的SLAM与SfM方法。<br>
◆ 提出混合框架，将SLAM的时序约束与SfM的全局优化相结合，实现未标定长视频的鲁棒度量重建。<br>
◆ 将时序顺序作为闭环检测的一等公民，提升对称场景与极端运动下的关联可靠性。<br>
◆ 引入宽基线稠密图像匹配，增强跨帧对应关系的精度与覆盖范围。<br>
◆ 在全局优化中融入单目度量深度先验，无需已知标定即可恢复真实尺度。</p></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.25895">HiFi-UMI: Learning Deployable Manipulation Policies from High-Fidelity UMI Data Alone</a><p>HiFi-UMI提出了一种便携式机器人操作数据采集系统，旨在解决高质量与可扩展性难以兼得的瓶颈问题。系统通过协同设计轨迹精度、夹爪间相对位姿、时钟同步与视场，实现了无需外部追踪设施下3毫米的工作空间末端执行器精度。<br>
◆采用头戴式离线立体惯性SLAM，并直接利用原生（而非重建）的夹爪间相对位姿，保证运动学一致性。<br>
◆通过共享的微秒级GPIO触发器实现多相机硬件级时间同步，显著优于传统软件同步。<br>
◆每只手配置两枚广角相机，覆盖约200度视场，最大限度减少遮挡并提升感知鲁棒性。<br>
◆首次实现&quot;零真机后训练&quot;，仅凭HiFi-UMI数据微调即可在真实机器人上部署，并在多种VLA与世界-动作模型上达到与同域遥操作相当的性能。<br>
◆开源HiFi-UMI-2K数据集，包含2000小时微秒同步、超广角演示数据，每条轨迹经仿真回放自动重建与验证，为机器人学习社区提供大规模高保真资源。</p></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.25389">HOME: Robust Hough-space Matching Method for Structured and Textureless Videos</a><p>HOME论文针对机器人在结构化或弱纹理环境中传统点特征（如ORB）易失效的问题，提出了一种超轻量、免训练的特征匹配框架。其核心思想是将图像变换到霍夫空间，将全局线性结构映射为稳定的局部极值点作为关键点，从而将复杂的线匹配问题转化为高效的一维点匹配问题。<br>
◆ 提出HOME框架，利用霍夫空间将线匹配降维为一维点匹配，免训练且计算开销极低，适合实时边缘端机器人应用。<br>
◆ 设计了一种一维径向描述子，数学上保证旋转与平移不变性，无需显式方向估计，显著提升了效率。<br>
◆ 将该匹配引擎应用于单应性估计，在点特征失效的结构化、弱纹理场景中实现鲁棒配准，匹配速度大幅优于现有基于线段的方法。<br>
◆ 当前聚焦于单应性估计作为概念验证，未来可拓展至完整的三维位姿估计，具有较大应用潜力。</p></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.24495">NSL-SLAM: High-Fidelity Neural Structured-Light Depth for Practical SLAM and Reconstruction</a><p>NSL-SLAM是一种面向高保真结构光深度传感的实用SLAM系统。<br>
◆ 将单目深度先验融入结构光立体解码，相对NSL基线将深度RMSE降低35%。<br>
◆ 提出以深度为核心的SLAM流程，以稠密结构光为主跟踪信号，仅补充稀疏视觉对应与轻量级BA以处理退化场景和长距离漂移。<br>
◆ 深度估计与系统设计相互增强：更强深度使简洁流程有效，深度中心化设计则保障重建质量。<br>
实验在Replica-SL上取得最佳跟踪精度并提升重建F-score 1.6分，在8个真实场景中是唯一避免灾难性失败的方法，轨迹偏差较基线降低43.3%，系统以20.9 FPS实时运行。</p></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.23901">SHARE: Towards Head-Mounted AR with User-Centric SLAM in Shared Human-Robot Workspaces</a><p>针对共享人机协作空间中AR用户延迟较高、边缘资源统一分配不合理的问题，本文设计并实现了以用户为中心的SLAM系统SHARE，优先保障头戴AR用户的交互体验。<br>
◆ 创新点一：首次构建面向HRC智能体的体验模型，能够根据机器人与AR用户的异构延迟需求，自适应调整传输优先级。<br>
◆ 创新点二：利用共享工作空间中多智能体视觉特征的冗余性削减边缘计算开销，从而显著降低端到端延迟。<br>
系统在商用AR头显和地面机器人上进行了真实部署，结果显示AR用户平均延迟降至13.22毫秒，较基线降低43.3%。<br>
同时机器人跟踪精度保持在2厘米以内，用户研究进一步验证了主观体验的统计学显著提升。</p></td></tr>
<tr><td>2026.07.25</td><td><a href="https://arxiv.org/pdf/2607.23384">Semantic Semi-Incremental Data-Association-Free Object SLAM</a><p>本文提出了一种语义半增量无数据关联的物体SLAM框架,旨在解决传统SLAM中数据关联难题。该框架能够联合估计数据关联、机器人位姿、路标位置和路标语义,充分利用神经网络物体检测器提供的类别标签和视觉基础模型提取的实值特征向量等多模态语义信息。在合成数据和真实数据集上的实验表明,该方法在两种语义信息下均显著优于强基线方法。<br>
核心创新点如下:<br>
◆ 提出了通用的无数据关联SLAM框架,将数据关联、位姿估计、路标位置与语义联合建模,利用语义信息辅助数据关联,形成二者的协同优化机制。<br>
◆ 采用半增量估计策略,在保证精度的同时提升计算效率,平衡了批量优化与增量方法的优劣。<br>
◆ 针对路标数量估计这一关键问题,给出了原则性的理论依据、实用准则和启发式方法,增强了框架的可解释性和工程可用性。</p></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21416">GLAM-SLAM: Real-time Gaussian Large-scale Mapping via Flow Densification and Spatial Decomposition</a><p>GLAM-SLAM是一个面向大尺度室外场景的实时单目SLAM系统，针对现有基于3D高斯泼溅的SLAM方法在长序列下内存爆炸、无法实时或重建质量差的问题，提出了一套完整的解耦式解决方案。系统前端采用基于特征的传统SLAM实现轻量跟踪，后端则引入结构化稀疏锚点网格来管理高斯表示，从而保证长程场景的连贯性与可扩展性。<br>
◆针对3DGS需要稠密初始化的难题，提出基于极线约束的流式稠密锚定策略，通过几何约束为跟踪到的稀疏特征生成可靠的初始点云，无需依赖深度传感器即可满足高斯泼溅的初始化需求。<br>
◆将建图问题建模为多场景问题，提出场景分区策略，在每个子场景内利用MLP初始化生成局部化高斯表示，引入强空间归纳偏置，显著提升重建的几何一致性与细节质量。<br>
在KITTI Odometry、Oxford RobotCar和M&#x27;alaga等多个长序列室外数据集上的实验表明，该方法在保持实时性能的前提下，重建质量较次优方法提升约15%，并能有效扩展到更长序列。代码已开源，具有重要的社区价值。</p></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.20232">DINS-IO: Learned Inertial Odometry via Differentiable INS Consistency</a><p>本文提出DINS-IO，一种无需位置真值、直接从原始IMU数据学习惯性里程计的自监督框架。<br>
◆核心洞察：捷联惯导速度递推构成强可微一致性先验，预测的体坐标系速度旋转至导航系后应与积分比力一致，仅差未知初速度与常值加速度计偏差。<br>
◆将上述约束建模为滑动窗口最小二乘问题，引入全局共享偏差并给出闭式解，使求解残差作为自监督损失，梯度可经解析解回传至网络。<br>
◆设计高频网络按IMU采样率输出稠密体坐标系速度，从而为每个样本提供约束。<br>
◆针对自监督网络缺乏度量标定的问题，仅用少量标注轨迹直接监督体坐标系速度，并只微调低秩LoRA模块完成度量校准。<br>
实验表明，以极少量标签自监督预训练加微调即可匹配或超越全监督基线方法。</p></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.19175">Identifying and Determining Atmospheric Parameters of BHB Stars Based on LAMOST DR11</a><p>本文基于LAMOST DR11数据,系统搜索并证认了13988条BHB(蓝水平支)恒星光谱,对应10236颗独立的BHB星,识别率约80%–90%,污染率低于10%,为银河系晕族子结构与运动学研究提供了大样本基础。研究者采用数据驱动的SLAM方法估算大气参数,并首次明确证实了加入色指数信息能有效打破有效温度与表面重力之间的简并,显著提升参数估计精度。样本在[Fe/H]分布上呈现明显鼓包,且多数金属富集的BHB星属于银盘族,这一发现为BHB星与薄盘/厚盘星族的关联提供了重要线索。论文还额外提供了4282颗蓝离散星的大气参数,扩展了双星演化研究的样本规模。<br>
◆ 基于LAMOST DR11构建了目前最大的BHB星均匀样本(10236颗),识别率与纯度均处于领先水平。<br>
◆ 创新性地在光谱标注中引入色指数,有效解决了Teff–log g简并难题,提升了大气参数测定精度。<br>
◆ 揭示了金属富集BHB星与银盘族的关联,为银河系化学-动力学演化提供了新观测约束。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17852">Lifelong Localization in Dynamic Indoor Environments Combining Odometry with Sparse Distance Sampling</a><p>本文提出了一种面向动态室内环境的终身定位框架，通过融合机器人里程计与稀疏距离采样实现鲁棒定位。该方法利用少量距离样本构建位置先验，能实时解决机器人绑架问题（kidnap problem），并能在时间维度上将该先验与里程计持续融合，逐步收敛至机器人真实位姿。<br>
◆ 仅需16个稀疏距离样本即可达到接近完整LiDAR SLAM的定位精度，显著降低传感器成本、存储空间和传输带宽需求。<br>
◆ 基于真实环境数据洞察，对动态障碍进行显式建模与学习，使框架在静态环境以及动态变化已被正确学习的场景中均具备可证明的收敛性保证。<br>
◆ 借助稀疏距离采样替代高密度扫描，兼顾隐私保护与计算效率，适用于资源受限或对隐私敏感的实际部署场景。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17665">Toward Site-Aware MR Art Exhibitions: A SLAM-Based Deployment Pipeline for Spatial Coherence and Exhibition Experience</a><p>本文针对大规模混合现实（MR）艺术展览部署缺乏系统性指导的问题，提出了一套基于SLAM技术的实用部署流程。研究者首先通过试点研究对比了基于标记（marker-based）和基于SLAM的空间对齐方法在MR展览中的表现差异，验证了SLAM在复杂展览环境中的优势。在此基础上，他们将空间对齐不仅视为技术手段，更视为影响展览体验的设计决策，构建了一个融合技术部署与策展理念的完整流程。该流程通过系统开销测量和用户主观体验反馈进行了双重评估，结果表明空间对齐质量直接影响展览的整体连贯性、访客的沉浸感与连续性以及对艺术作品的解读。最后，研究为未来大规模MR艺术展览的部署提供了具有实证依据的设计参考。<br>
◆ 创新点一：将空间对齐从纯技术问题提升为影响展览体验的设计决策，强调技术与策展的融合。<br>
◆ 创新点二：实证对比了基于标记与基于SLAM的对齐方法，为MR展览空间对齐方案的选择提供数据支撑。<br>
◆ 创新点三：提出面向大规模MR艺术展览的系统化部署流程，弥补现有研究多停留在原型或个案层面的不足。<br>
◆ 创新点四：从技术稳定性与用户体验双重维度评估流程效果，揭示空间对齐对展览连贯性、沉浸感及作品解读的多维影响。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.09260">AnythingReality: Robust Online Gaussian Splatting SLAM for Open-Vocabulary VR Scene Exploration</a><p>本文提出AnythingReality系统，首次将在线3D高斯泼溅、实时VR探索与语音驱动的视觉语言模型交互三者进行端到端集成，面向开放词汇VR场景探索任务。<br>
◆ 采用ORB-SLAM3位姿估计与在线高斯重建相结合的鲁棒架构，专门针对含噪声的真实数据进行设计，打破了以往方法依赖干净深度或外部位姿的假设<br>
◆ 构建支持增量重建的VR沉浸式探索管线，实现对动态生成场景的实时交互式浏览<br>
◆ 设计语音驱动的语义模块，可转录语音指令、生成场景描述并自动记录兴趣点<br>
实验结果表明，该方法在自建数据集与TUM-RGBD上的图像质量均显著优于当前最优的在线高斯泼溅方法（PSNR最高提升14.5%，LPIPS最多降低21.6%），并通过质量-速度可调配置保持可比或更优的帧率，最终实现了88%的VLM目标识别率，验证了开放词汇交互的有效性。</p></td></tr>
<tr><td>2026.07.19</td><td><a href="https://arxiv.org/pdf/2607.17058">DROID-ANCHOR: Odometry-Anchored Recurrent Metric Depth Estimation</a><p>DROID-ANCHOR(简称Metric-DROID)旨在解决单目视觉SLAM中固有的尺度模糊与尺度漂移问题。该工作提出一种端到端循环架构,通过融合本体感知里程计将视觉SLAM锚定到物理现实,在保留DROID-SLAM循环迭代优化优势的同时,实现精确的物理度量深度估计。<br>
◆ 提出LSTM更新算子,将高频里程计序列编码为空间特征图,为深度迭代细化过程提供持续的度量偏置<br>
◆ 设计不确定性感知度量后端(BA_odom),将里程计视为带学习异方差协方差的几何锚点,通过回归时变不确定性Σ_o智能权衡视觉重投影与度量平移残差,有效缓解轮滑与传感器噪声带来的影响<br>
◆ 提出选择性残差微调策略,在保留预训练几何先验的同时实现零样本度量对齐,兼顾泛化能力与尺度精度...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.07.18</td><td><a href="https://arxiv.org/pdf/2607.16920">A BIM-enabled, Agent-based Discrete-event Simulation Platform for Robotic Studies: A Method based on Graph Theory</a><p>该论文针对室内机器人在设施管理中除导航外还需访问建筑组件几何、材料及运维信息的难题，提出了一种基于BIM的代理离散事件仿真平台。该平台将室内环境离散为网格单元并映射为图节点，根据与建筑元素的空间关系将其分为目标、障碍或常规节点，并通过边上的遍历代价运用图论算法计算无碰撞高效路径。仿真结果表明该图表示能够实现有效的避障导航，并通过网格细化策略缓解了目标与障碍占用单元重叠导致的空间精度问题。该平台支持机器人在实际部署前的虚拟评估，为BIM驱动的机器人系统在设施管理中的应用奠定了基础。<br>
核心创新点如下：<br>
◆ 将BIM与代理仿真深度融合，使机器人可访问丰富的几何、语义和运维信息<br>
◆ 基于图论的网格离散化方法，将建筑空间关系编码为可计算的图结构<br>
◆ 边遍历代价分配机制实现多目标无碰撞路径优化<br>
◆ 网格细化策略有效缓解目标与障碍单元格重叠问题...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.07.18</td><td><a href="https://arxiv.org/pdf/2607.16897">GLidE-SLAM: GL-Accelerated Indirect-Direct Embedded SLAM</a><p>GLidE-SLAM 是一种面向嵌入式设备的单目混合视觉 SLAM 系统,通过将直接跟踪与间接建图在架构上解耦,有效解决了资源受限平台上跟踪与建图的算力竞争问题。系统利用 GPU 加速的图像对齐操作进行仅位姿估计的直接跟踪,避免深度优化和地图点创建,从而将高并行度工作负载卸载到 GPU,释放 CPU 资源用于后端的间接建图和地图维护。<br>
◆ 架构创新:采用间接-直接混合的解耦设计,直接跟踪处理中间帧位姿估计,间接流水线专门负责地图扩展和全局一致性,实现跟踪与建图的并行高效协同。<br>
◆ GPU 卸载策略:利用高度并行的图像对齐操作进行位姿跟踪,降低 CPU 负载,使后端任务能获得更多计算资源。<br>
◆ 跨平台可移植性:使用厂商无关的 OpenGL ES 3.1 计算着色器实现直接跟踪器,无需 CUDA 支持即可部署在更广泛的商用嵌入式平台上。<br>
◆ 首创性工作:据作者所知,这是首个通过计算着色器在嵌入式级设备上实现的完整直接光度位姿估计器。<br>
◆ 性能优势:在目标平台上实现相比纯 CPU 基线最高 9 倍的帧率提升,同时保持轨迹精度,提升了在资源受限硬件上的实际部署可行性。</p></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14481">Immediate 3D Gaussian Splat Reconstruction of Unordered Input with Global Consistency</a><p>这篇论文提出了首个针对3D高斯泼溅(3DGS)重建的即时反馈方案,能够在无序图像输入下提供全局一致的重建结果。传统3DGS方法依赖有序序列或离线处理,而该方法突破了输入顺序的限制,实现了捕获过程中的实时可视化反馈。<br>
◆ 利用视觉位置识别模型和共视性图(covisibility graph),提出了一种适用于无序序列的快速匹配方法,并能高效筛选高连接度关键帧,即使在有序序列下也能提升重建质量。<br>
◆ 通过GPU优化和高斯基元(primitive)的精放置策略,实现了快速局部重建,在保持视觉质量的同时满足即时反馈的需求。<br>
◆ 基于共视性图提出新颖的聚类(cluster-based)回环闭合方法,无需依赖顺序输入即可高效处理大范围场景中的回环问题,确保全局一致性。<br>
◆ 引入渐进式层级结构(progressive hierarchy),使方法能够高效扩展到包含数千张图像的大规模环境,同时不牺牲计算效率。该方法在多个数据集上验证了其在无序输入下实现高质量即时3DGS重建的可行性。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.16314">Depth-Regularized JEPA World Models Learn More Transferable Representations from Real Outdoor Robot Data</a><p>本文针对真实户外机器人视频视觉复杂、难以学习稳健世界模型的问题，提出了一种深度正则化的JEPA世界模型方法。该方法将深度信息作为几何先验融入训练过程，并结合各向同性诱导的潜在正则化器SIGReg，使所学表征在高多样性的同时符合场景三维几何结构。为应对更高复杂度，作者在训练时引入过参数化而推理阶段保持紧凑，不增加额外开销开销。基于18M参数的紧凑模型在真实农业机器人视频上训练后，相比基线LeWM，视觉里程计探针误差降低33%，异常检测分离度在域内外均显著提升，多步潜在推演精度随推演步长增长而改进扩大。值得注意的是，在光照、阴影等非几何任务上同样观察到迁移能力提升，验证了几何先验对通用表征学习的促进作用。<br>
创新点：<br>
◆ 将深度几何先验与SIGReg正则化器结合，约束表征的熵最大化同时保持几何一致性<br>
◆ 训练时过参数化而推理保持紧凑，在不增加推理开销的前提下提升模型容量<br>
◆ 在真实户外农业机器人数据上验证紧凑模型具备强跨域迁移能力...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.14228">SeeSE3: Emergence of 3D Space in Vision Features</a><p>本文核心研究视觉基础模型的特征表示是否内在地反映了三维欧几里得空间的性质。与以往通过回归深度或法向量等图像中心量的方法不同，本文从拓扑和几何两个角度探究视觉特征空间结构与欧几里得变换群SE(3)之间的关系。<br>
◆ 提出互邻域度量指标，用于衡量特征邻域与空间拓扑的对齐程度，从拓扑角度评估特征的3D感知能力。<br>
◆ 设计Poincaré适配器，测试相机运动几何在静态场景潜变量位移中的线性可达性，从几何角度揭示特征空间与SE(3)的关联。<br>
◆ 证明自监督视觉模型在未经直接3D监督的情况下，其潜空间子空间与三维欧几里得空间存在显著强相关性，只要探测方法得当。<br>
◆ 提出&quot;潜空间导航&quot;新方法类，无需显式三维重建，纯在潜空间中实现视觉里程计和定位任务。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13516">Improving Map Consistency in Graph-Based LiDAR SLAM Through Information-Aware Odometry and Retroactive Loop Closure</a><p>该论文针对图优化LiDAR SLAM中轨迹精度高但地图几何一致性差的痛点，提出了一套系统性的改进方案。<br>
◆ 提出基于几何依赖的信息矩阵估计框架，为ICP里程计约束提供原理化的权重分配，从而提升位姿图优化的可靠性。<br>
◆ 设计分层回环检测模块，将位置识别与几何配准解耦，增强回环检测的鲁棒性。<br>
◆ 提出回溯式回环闭合模块，利用已优化位姿图恢复先前被遗漏的回环约束，进一步修正局部偏差。<br>
◆ 建立专门评估重访位置地图一致性的评测协议，弥补现有方法在局部几何质量评价方面的不足。<br>
实验在多个公开数据集上的结果表明，该方法在保持全局轨迹精度与现有先进方法相当甚至更优的同时，显著提升了重访区域的局部地图几何一致性，验证了不确定性感知里程计与几何引导回环精化耦合的有效性。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.12818">Breaking Déjà Vu: Independent Auditing of Visual Place Recognition through Vision-Language Reasoning</a><p>本文针对视觉位置识别（VPR）在实际部署中依赖固定阈值、难以适应环境变化的核心痛点，提出了一种基于视觉语言模型（VLM）的后检索独立审计框架。<br>
传统VPR方法在闭环检测等安全关键场景中容易因固定阈值导致误匹配，进而污染SLAM估计的轨迹与地图，而本文方法在检索阶段后对候选匹配进行独立实例级验证。<br>
该框架利用VLM对查询图像与候选图像进行联合推理判断，无需架构特定的置信度度量、数据集相关阈值或部署环境的先验知识，具备良好的通用性。<br>
在六个基准数据集、五种SOTA VPR方法以及四种VLM上的广泛实验表明，该方法平均将recall@1提升13.6%，同时将误接受率降至12%，并保持精度高于95%、覆盖率高于75%。<br>
核心创新点如下：<br>
◆ 提出视觉位置识别审计（VPR Auditing）概念，将VLM作为独立的后检索验证器，实现查询与候选图像的联合语义推理。<br>
◆ 设计无需架构特定置信度、无需数据集相关阈值、无需环境先验知识的通用验证机制，摆脱对部署调参的依赖。<br>
◆ 在多数据集、多VPR方法、多VLM的组合实验中验证了框架的普适性，显著提升召回率的同时有效控制误匹配风险。</p></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12811">PixelLoop: Shortcut Topological Navigation with Pixel-Level Loops</a> · <a href="https://pixelloop-nav.github.io/">代码</a><p>本文研究拓扑地图中的回环检测问题,聚焦于在纯拓扑表示中回环对导航的具体作用与下游影响。区别于传统基于全局位姿的SLAM回环,作者认为拓扑地图中的回环是连接不同路径的捷径,而非仅用于坐标对齐。<br>
◆ 在像素空间直接引入回环闭合,提出PixelLoop方法,利用基于像素级相对3D几何的稠密拓扑表示,使回环作为稠密的拓扑捷径改变规划连通性和代价传播。<br>
◆ 相比稀疏的图像级边或位姿图校正,像素级回环能够实现稳定的任意点到任意点导航,并生成与几何最短路径精确对齐的代价地图。<br>
◆ 验证了将回环应用于细粒度像素拓扑相对于图像级拓扑的独特优势,在需要利用捷径的场景中提升最为显著。<br>
在大量仿真实验中,PixelLoop相比图像级相对基线在成功率和SPL上均取得超过35%的绝对提升,并通过真实移动机器人部署进一步验证了稠密像素级回环作为拓扑视觉导航基础的实用性与鲁棒性。</p></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12265">DiffRadar: Differentiable Physics-Aware Radar SLAM with Gaussian Fields</a><p>DiffRadar提出了一种基于可微物理感知高斯场的实时雷达SLAM系统，旨在解决传统雷达扫描匹配中离散化破坏几何连续性、导致位姿估计不稳定的问题。该方法将场景表示为各向异性高斯基元，通过可微雷达前向模型在距离-方位和多普勒-方位空间渲染观测，从而可直接从雷达信号联合优化机器人位姿与场景结构。<br>
◆ 将雷达观测建模为可微物理感知高斯场，替代传统离散扫描匹配，保持几何连续性<br>
◆ 采用各向异性高斯基元，通过可微前向模型在距离-方位和多普勒-方位空间渲染雷达信号<br>
◆ 实现从雷达信号直接联合优化机器人位姿与场景结构，突破传统几何配准的局限<br>
◆ 在商用FMCW雷达硬件上实现70 FPS实时运行<br>
实验在Radarize基准及针对走廊退化、运动模式切换、动态杂波、长时回环等失效模式的压力测试套件上进行，结果显示轨迹误差显著降低，地图一致性提升超过一倍，尤其在特征稀疏的走廊场景下优势明显。</p></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11686">Self-Healing Visual Recovery for Autonomous Ground Vehicles Using Camera-Only Visual Odometry</a><p>针对低成本仅用摄像头的地面机器人在循线行驶时易因遮挡或急转丢失引导线的问题，本文提出了一种轻量级的两阶段自愈恢复方法，无需激光雷达、GPS或GPU支持。<br>
◆第一阶段通过原地旋转、逐步放宽颜色检测阈值并结合多帧确认来重新捕获引导线。<br>
◆第二阶段利用单目视觉里程计回溯到预先保存的&quot;面包屑&quot;位置，为重新搜索争取空间。<br>
◆整套系统在50毫秒控制周期内嵌入了完整的MAPE-K自适应循环，无需外部适配管理器。<br>
◆系统融合深度门控HSV循线器、YOLOv8n障碍检测器与视觉里程计地图，在纯CPU硬件上达到20赫兹运行频率。<br>
在Webots三个仿真场景共119次故障注入测试中，该方法成功率达86.6%，中位恢复时间为3.26秒，验证了仅依靠摄像头在成本与算力受限条件下实现可靠视觉恢复的可行性。</p></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11184">GeoGS-SLAM: Online Monocular Reconstruction Using Gaussian Splatting with Geometric Priors</a> · <a href="https://rlgao.github.io/geogs_slam">代码</a><p>GeoGS-SLAM提出了一种基于3D高斯泼溅的单目在线稠密重建系统，核心目标是解决现有方法依赖外部深度传感器或丢弃RGB信息导致重建质量下降的问题。系统首先利用预训练的前馈视觉几何模型从无标定RGB输入中预测相机位姿与场景几何先验，随后通过直接从RGB和几何先验中采样高斯基元来扩展场景地图。<br>
◆提出融合3DGS表征与学习几何先验的单目稠密SLAM框架，无需外部深度传感器即可实现高质量重建。<br>
◆设计从RGB和几何先验联合采样高斯基元的策略，并采用由粗到精的优化方式协同最小化光度与几何损失。<br>
◆引入在线回环检测与位姿图优化以保证全局一致性，同时维持在线实时性能。<br>
◆在室内外基准测试中取得了优于现有方法的渲染质量与跟踪精度。</p></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11099">Desc++: Efficient Descriptor Enhancement for Data Association in Existing Visual SLAM Systems</a><p>本文针对视觉SLAM中传统手工描述符在光照和视角变化下鲁棒性不足、而学习型前端又需替换整个流水线的问题，提出了一种轻量级描述符增强模块Desc++。<br>
◆创新点一：提出联合编码描述符表征与关键点几何信息的混合架构，将顺序无关的全局注意力与几何感知的序列建模相结合，在保持线性时间复杂度的同时增强上下文表达能力。<br>
◆创新点二：增强后的描述符保持原始维度和匹配接口，无需修改现有流水线即可直接集成到已部署的V-SLAM系统中。<br>
◆创新点三：在描述符匹配、对应点分析以及四个不同V-SLAM系统的系统级基准测试中，匹配精度超越现有最优增强方法，并将提升转化为更准确稳定的轨迹估计。<br>
◆创新点四：在精度与效率之间取得良好平衡，适合实际集成到实时V-SLAM流水线中。</p></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.10925">Mapping Pamir: Multi-Session Visual-Inertial SLAM and 3D Reconstruction of an Underwater Shipwreck</a><p>本文提出了一种针对水下环境的多会话建图框架，利用价格亲民的运动相机采集视觉惯性数据，并结合潜水电脑记录的水深信息进行数据增强。研究采用开源的SVIn2视觉惯性SLAM框架生成各会话的轨迹和稀疏重建，再借助COLMAP结构光束法进行全局优化，生成密集三维重建。框架通过固定位置的标定目标估计不同会话间的坐标变换，将多会话数据统一到同一坐标系下。该方法被应用于巴巴多斯海岸一艘沉船的测绘，首次同时完成了沉船外部和可达内部区域的完整建图，并通过第三会话使用不同视场的双相机进一步增强了重建效果。<br>
◆ 创新点一：融合视觉惯性SLAM（SVIn2）与SfM（COLMAP）的两阶段重建策略，先稀疏后密集，兼顾效率与精度<br>
◆ 创新点二：引入潜水电脑水深数据增强视觉惯性信息，缓解水下退化环境下定位漂移问题<br>
◆ 创新点三：利用标定目标实现多会话自动坐标对齐，突破了水下大范围场景单次采集的局限<br>
◆ 创新点四：首次完整绘制沉船外部与内部综合三维地图，并采用异构视场多相机配置验证了框架的扩展性...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.07.11</td><td><a href="https://arxiv.org/pdf/2607.10394">CSI-Assisted Edge SLAM Testbed Platform for 5G Connected Unmanned Autonomous Vehicles</a><p>本文设计并实现了一个面向5G连接无人车的CSI辅助边缘SLAM测试床平台,系统性地整合了定制无人地面车、基于ROS2的SLAM框架以及5G O-RAN系统,提供从机器人传感器数据经5G网络传输到边缘服务器进行SLAM处理的端到端跨层视角。论文深入分析了ROS2 DDS通信、RTPS报文封装以及5G用户面传输机制,并探讨了如何通过O-RAN组件提取和传递信道状态信息(CSI)以融入SLAM流水线。核心创新点如下:<br>
◆ 构建了首个集成CSI感知能力的端到端边缘SLAM测试床,将无线电感知与机器人定位建图在5G O-RAN架构下深度融合。<br>
◆ 实现了ROS2传感器数据流经5G O-RAN用户面传输的完整链路,打通了机器人中间件与移动通信系统的跨层接口。<br>
◆ 提出了基于O-RAN组件的CSI提取与交付机制,使信道信息可作为新型感知模态被SLAM流水线直接调用。<br>
◆ 通过真实实验揭示了通信感知一体化场景下延迟、数据流、同步及跨系统集成等关键挑战,为6G机器人平台设计提供了工程参考。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09503">What VGGT Knows About Overlap: Probing Geometric Foundation Models for Co-Visibility</a><p>本文揭示了VGGT几何基础模型在无监督情况下隐式编码共可见性的涌现行为，其内部表征呈现类似大语言模型的层次化结构。<br>
◆研究发现早期层负责构建三维场景感知表示，后期层则专门进行共可见性推理，其中第L17层被识别为稳定路由非共可见图像对的负锚点，体现了层间任务专精化。<br>
◆提出Co-VGGT方法，冻结VGGT主干，仅训练不到7.5M参数的层级混合专家头，将每层视为根据输入对自适应加权的几何抽象专家。<br>
◆在Co-VisiON基准上超越人类标注基线，成对和多视图性能分别提升超过25%和10%。<br>
◆预测结果校准良好（ECE=0.030），可直接作为边权重用于下游SfM和SLAM流程，无需后处理校正。</p></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.08408">Track2Map: Online Deformable SLAM with Motion-Aware Pose Optimization in Robotic Surgery</a> · <a href="https://track2map.github.io/">代码</a><p>Track2Map是一种面向机器人辅助微创手术的在线可变形SLAM系统,基于3D高斯泼溅技术,直接从手术视频中联合优化相机轨迹与三维可变形场景重建,无需依赖精确的先验位姿信息。该方法突破了现有离线管道的限制,在相机轨迹先验缺失或存在噪声的情况下仍能稳定工作,实现了真正的同步定位与地图构建。为应对组织运动和视觉歧义带来的优化困难,作者提出了一系列基于稠密2D点轨迹的创新机制,显著提升了重建质量与位姿精度。<br>
◆ 提出在线3D高斯泼渍SLAM框架Track2Map,联合优化相机轨迹与可变形场景表示,摆脱对先验轨迹的依赖。<br>
◆ 引入轨迹锚定的形变初始化策略,利用稠密2D点轨迹稳定组织运动下的优化过程。<br>
◆ 利用轨迹统计信息区分相机运动与场景形变,自动检测静止相机时段以减少增量建图中的漂移。<br>
◆ 在StereoMIS数据集上验证,重建质量与相机轨迹精度均优于现有SLAM及依赖先验的非SLAM方法。</p></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.08115">RadLoc: Radar-based 3-DoF Global Localization via Fast, Robust, and Lightweight Spatial Descriptor Across Diverse Environmental Scenarios</a> · <a href="https://sparolab.github.io/research/radloc/">代码</a><p>针对旋转雷达的全局定位问题，本文提出了端到端轻量化流水线RadLoc，将位置识别与3自由度位姿估计整合为一体，并在5个数据集的15个序列上验证了其跨场景的鲁棒性。<br>
◆ 采用1D CA-CFAR滤波加速雷达数据预处理流程，显著提升计算效率。<br>
◆ 利用旋转雷达图像中近距信号占优的特性，设计了紧凑型空间描述符。<br>
◆ 提出由粗到精的分层检索策略，在保证精度的同时实现最快检索速度。<br>
◆ 结合相位相关方法实现3自由度位姿估计，可直接集成于SLAM及多会话SLAM系统。<br>
实验结果表明，RadLoc在描述符尺寸和检索时间上均优于现有最先进方法，同时保持稳定可靠的定位性能。</p></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07873">STEMbot: A Compliant Robot for Under-Canopy Plant Navigation</a><p>有机农业的可扩展性受限于叶片下部和茎部害虫监测所需的高昂人力成本。为实现早期害虫检测，本文提出STEMbot，一种用于植物冠层下自主导航的微型攀爬机器人系统。<br>
◆针对现有攀爬平台缺乏机载感知或仅限于无分支垂直主干的问题，STEMbot在攀爬过程中将基于几何的PIN-SLAM管线与语义OcTree相集成，实现了鲁棒的定位与建图。<br>
◆提出了流形约束A*规划器结合光线追踪目标指定方法，实现了分支感知的穿越与遮挡目标的检查。<br>
◆硬件实验表明，系统可穿越7-33mm直径的茎部，并在四种植物上完成自主导航，平均Chamfer距离小于1cm，验证了全局一致的里程计精度。</p></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07452">GeoGS-SLAM: Geometry-Only Gaussian Splatting for Dense Monocular SLAM</a><p>本文提出GeoGS-SLAM,一种基于纯几何高斯泼溅的稠密单目视觉SLAM系统。针对现有3DGS方法同时建模外观和几何的问题,作者提出SLAM任务中场景几何比新视角合成更关键的核心洞察,由此设计只保留空间参数的高斯表示。<br>
创新点如下:<br>
◆ 提出Geometry-only Gaussian Splatting(GeoGS)表示,仅保留空间参数,使每个基元的参数量减少超过80%,显著降低高斯数量,加快几何收敛并提升对光照变化的鲁棒性。<br>
◆ 设计单视图与多视图几何及光度联合监督的训练框架,并提出局部平面驱动的初始化策略,使高斯基元更好地对齐局部结构,加速几何收敛。<br>
◆ 针对回环闭合,提出地图全局更新策略,通过整体变换高斯地图与校正后的位姿对齐,避免现有方法中逐视角位姿校正不一致导致的地图撕裂问题。<br>
◆ 在合成和真实数据集上的实验表明,该方法在在线建图效率和几何重建质量上均优于当前最先进方法。</p></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07374">PLED-VINS: A Point-Line Event-Based Visual Inertial SLAM for Dynamic Environments</a><p>PLED-VINS是一种面向动态环境的单目事件相机视觉惯性SLAM框架，旨在解决传统事件SLAM假设静态场景以及缺乏特征可靠性估计的问题。<br>
◆ 提出基于事件时间统计的熵-近因性分数图，用以刻画点和线特征的时序可靠性。<br>
◆ 设计统一的点-线鲁棒BA几何可靠性估计模块，同时评估两类特征的观测质量。<br>
◆ 提出自适应权重策略，将时序与几何可靠性融合，并针对线特征引入运动条件可靠性建模，有效抑制运动物体和快速运动产生的不稳定观测。<br>
◆ 在多个动态数据集上的实验表明，PLED-VINS在含运动物体的场景中显著提升了状态估计精度与鲁棒性。</p></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.06896">Dynamic Object Detection and Tracking in Construction: A Fisheye Camera and LiDAR Sensor Fusion Model</a><p>本文针对建筑工地等复杂环境中机器人动态目标检测与跟踪的难题，提出了一种基于LiDAR与鱼眼相机融合的轻量级实时框架。系统部署在四足机器人上，利用LiDAR获取三维点云并通过占据栅格方法识别运动目标，再将三维坐标投影到二维圆柱全景图上完成语义标签分配。语义信息通过基于图像的实时检测结果更新，并输入卡尔曼滤波器以实现对目标运动状态的持续跟踪。该方法在保证高精度的同时，避免了对大规模预训练神经网络的依赖，具有结构简洁、响应快速的特点，特别擅长处理目标在动态与静态之间切换的过渡场景。<br>
◆ 提出基于LiDAR点云与向上鱼眼相机的多传感器融合动态目标检测框架，部署于四足机器人平台，适用于建筑工地等复杂环境。<br>
◆ 创新性地将三维点云投影至二维圆柱全景图，实现点云与图像在统一坐标下的语义对齐，简化了融合流程。<br>
◆ 通过基于图像的实时检测结果更新卡尔曼滤波器观测，实现动态与静态目标状态转换的鲁棒跟踪。<br>
◆ 相比依赖预训练网络的方案，该方法结构更简洁、计算开销更低，更适合实时部署。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06700">CILC: Cryptographically-secure Inter-agent Loop Closure Candidate Detection for Multi-Agent Collaborative SLAM</a><p>本论文针对多智能体协作SLAM(CSLAM)中全球描述符(GD)明文传输导致的隐私泄露问题,首次提出并形式化分析了&quot;被攻陷代理通过GD重建诚实代理图像与轨迹&quot;这一具体威胁。在此基础上,论文提出CILC系统,这是首个利用安全多方计算(SMPC)来在不交换明文GD的前提下检测智能体间回环候选(ILC)的方案。<br>
◆ 系统设计聚焦于GD相似度比较这一隐私敏感但计算轻量的步骤,而非保护整个CSLAM流水线,从而在隐私性与计算/通信开销之间取得有利权衡。<br>
◆ 支持视觉与LiDAR多模态GD,且在仿真和硬件实验中验证具备实时性与通信可行性。<br>
◆ 在缓解信息泄露至被攻陷代理的同时,保持了CSLAM的协作定位与建图性能,具有较强的实用部署价值。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06600">MiLSD: A Micro Line-Segment Detector for Resource-Constrained Devices</a><p>该论文针对资源受限设备提出亚兆字节级线段检测器MiLSD，系统研究了紧凑模型下精度与内存的权衡关系。<br>
◆ 提出MiLSD检测器，采用轻量全卷积骨干网络，整体参数量控制在1MB以内，可在MCU上部署。<br>
◆ 提出F-Clip中心-长度-角度输出表示形式，在小模型规模下学习效果显著优于其他表示。<br>
◆ 系统分析不同比特宽度量化的影响，发现8-bit量化可保持全精度性能，而4-bit量化在角度回归上退化严重，量化感知训练仅能部分恢复。<br>
◆ 设计多种推理增强策略，包括亚像素解码、测试时增强和轻量级验证器。<br>
◆ 在ShanghaiTech Wireframe上将sAP10从10.6提升至24.1，显著优于同参数量基线，绘制了跨表示、位宽、容量和后处理策略的精度-内存权衡图谱。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06222">APVI-SLAM: Real-Time Acoustic-Pressure-Visual-Inertial Localization and Photorealistic Mapping System in Complex Underwater Environment</a><p>APVI-SLAM是一个面向复杂水下环境的实时多传感器融合SLAM系统，旨在解决传统视觉惯性SLAM在极端水下场景中因特征退化导致的定位发散问题。系统融合了声学、压力、视觉与惯性四类传感器数据，实现了高精度水下定位与逼真建图。<br>
◆ 提出可靠性感知定位框架，动态重加权各传感器估计器，并采用滑动窗口冻结策略从跟踪失败中恢复，显著提升了系统在视觉间歇性失效下的鲁棒性。<br>
◆ 设计了基于四叉树引导的高效建图模块，支持增量式水介质建模与三维高斯优化，可实时生成高保真水下场景重建。<br>
◆ 构建了首个珊瑚礁测绘基准数据集，提供同步的多模态数据，弥补了水下建图评估基准的空白。<br>
◆ 在公开与自建数据集上的大量实验表明，APVI-SLAM在定位精度与重建质量上均达到当前最优水平，同时保持实时运行速度。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06023">Why does Deep Learning Improve Visual SLAM?</a><p>本文针对深度学习在视觉SLAM中表现优异这一现象,系统性地探究了其性能提升的根本原因。通过控制变量实验,作者对比分析了学习式二维数据关联、不确定性建模以及循环神经网络架构三者各自对系统性能的影响。研究发现,深度学习视觉SLAM系统的成功主要依赖于学习式二维数据关联及其不确定性建模,而非循环架构本身。这一结论强调了数据关联和不确定性学习在SLAM系统设计中的关键作用,为未来基于学习的SLAM研究指明了方向。<br>
◆ 提出了针对深度学习视觉SLAM的受控实验分析方法,系统拆解了数据关联、不确定性建模与循环架构三个组件的独立贡献。<br>
◆ 通过消融实验揭示了学习式二维数据关联与不确定性建模是性能提升的核心因素,而循环架构并非关键。<br>
◆ 论证了基于学习的范式在SLAM关键组件设计中的必要性,为后续研究提供了明确的设计指导。<br>
◆ 承诺开源代码,促进该领域研究方法的可复现性与进一步探索。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.04847">Amplitude-Independent Robust Snapshot 6-D Radio SLAM via a Uniffed Angle-Delay Formulation</a><p>本文针对双基地快照无线电SLAM问题，提出了一种幅值无关的鲁棒方法，可在单次多径信道快照中联合估计用户设备6维位姿与时钟偏差并重构环境散射点。<br>
◆创新点一：构建了LoS与单次反射NLoS路径的统一角度-时延公式，粗估计阶段无需依赖路径幅值或路径损耗进行LoS预分类，直接基于几何一致性筛选内点，对标定误差和传播模型失配具有更强鲁棒性。<br>
◆创新点二：通过twist-swing两阶段遍历初始化与SO(3)上局部精炼，将方法推广到一般3维/6维位姿估计。<br>
◆创新点三：精炼阶段采用Jacobian行均衡的迭代重加权最小二乘结合QAIC模型比较，自动检测LoS路径并联合优化UE状态与散射点。<br>
◆创新点四：理论分析了公式特有的局部秩性质及其在路径身份未知条件下的最小集配置。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.05162">Geometry-Aware Visual Odometry for Bronchoscopic Navigation via High-Gain Observer Fusion</a><p>本文针对导航支气管镜中视觉里程计在纹理缺乏、镜面反射和管腔消失点等场景下易跟踪失败的问题，提出了一种几何感知的视觉里程计框架。<br>
◆ 创新点一：利用气道管腔的消失点线索，将检测到的管腔反投影为三维射线并通过加权融合获得稳定的前进方向估计，弥补了纯视差线索不足时的航向漂移。<br>
◆ 创新点二：结合基于looming效应的速度估计，使用定制的高增益观测器将航向与速度信息与噪声较大的视觉里程计输出进行融合，引入气道跟随先验并主动抑制漂移。<br>
◆ 创新点三：在体外机械通气人肺上以电磁跟踪为真值进行验证，相比ORB-SLAM2、LoFTR-VO和DPVO等主流方法，绝对轨迹误差降低超过50%，相对位姿误差在所有测试序列中均最低。<br>
该工作摆脱了对术前CT和外部传感器的依赖，为重症监护和资源受限环境下的纯视觉支气管镜导航提供了可扩展的解决方案。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04764">SLAM: Structured and Localized Analytic Manifold Adaptation for Lifelong VPR</a><p>本文针对终身视觉位置识别（VPR）任务中持续适应新环境且避免灾难性遗忘的难题，提出了SLAM框架，即结构化局部化解析流形自适应方法。该框架将不确定性感知平滑（无迹变换）、拓扑空间划分（高斯混合模型）以及H∞鲁棒边界优化优雅地统一为单一的闭式解析递推形式。大量消融实验表明，不确定性平滑与局部映射的协同组合（U+G配置）达到了27.5%的最优标称精度。<br>
◆ 提出统一的解析递推框架，将无迹变换、GMM拓扑划分与H∞鲁棒优化融合为单一闭式解，避免了架构分裂。<br>
◆ 引入GMM进行拓扑空间分区，实现局部化映射，显著提升标称定位精度至27.5%。<br>
◆ 推导H∞数学保证的极小极大鲁棒边界，无需改变网络架构即可通过单一正则化参数灵活调节精度与抗扰动之间的内在权衡。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04615">DIVO: Continuous-time DVL-Inertial-Visual Odometry for Unmanned Underwater Vehicles</a><p>本文提出了一种面向无人水下航行器(UUV)的声学-视觉-惯性融合定位系统DIVO,基于连续时间轨迹估计框架,旨在应对水下复杂环境下的定位难题。<br>
◆ 首次将基于高斯过程的连续时间轨迹估计框架应用于DVL、立体相机和IMU的异步多传感器融合,实现无需时间同步的灵活集成。<br>
◆ 提出了一种新颖的视觉前端,采用基于学习的特征提取与匹配方法,能够有效应对水下光照衰减、照明变化和颗粒物干扰等特殊挑战。<br>
◆ 框架设计具备良好的模块化和可扩展性,可无缝集成其他传感器模态,且无需针对不同环境重新配置。<br>
◆ 在真实水下巡检数据集上进行了广泛测试,系统在精度、鲁棒性和轨迹覆盖范围方面均优于当前最先进的视觉-惯性和声学-视觉-惯性SLAM算法。<br>
值得注意的是,即便仅构建短期的视觉数据关联,DIVO仍能取得优于现有方法的性能,凸显了连续时间融合框架的优势。</p></td></tr>
<tr><td>2026.07.05</td><td><a href="https://arxiv.org/pdf/2607.04127">Real-Time LiDAR Gaussian Splatting SLAM</a><p>本文提出了一种基于激光雷达的实时高斯泼溅SLAM框架，通过紧耦合快速G-ICP配准与球面光栅化稠密建图，实现大规模场景下的实时三维重建。该方法利用激光雷达的几何特性而非外观信息，复用跟踪阶段估计的局部协方差来初始化具有距离感知尺度的高斯，并推导表面法向量以支持几何感知的地图优化。<br>
◆ 提出跟踪-建图紧耦合的LiDAR高斯泼溅SLAM框架，结合G-ICP配准与球面光栅化建图，纯在线运行且速度超过20 FPS。<br>
◆ 复用跟踪估计的局部协方差初始化高斯，采用距离感知尺度并推导法向量，实现几何感知的地图优化。<br>
◆ 引入协方差衍生的几何分数度量局部复杂度，在平面区域进行剪枝、在结构丰富区域选择性加密。<br>
◆ 构建高斯与LiDAR置信度反馈机制，将优化后的地图信息回传以增强跟踪的鲁棒性。<br>
该方法在Newer College数据集上取得86.78%的F-score，验证了其在精度、稳定性与可扩展性方面的优势。</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.02866">E-TraMamba: A New Paradigm for Efficient Long-Term 3D Feature Tracking with Event Cameras</a><p>本文针对事件相机3D特征跟踪中现有CNN和Transformer方法难以高效建模稀疏噪声事件流长程时空依赖的问题，提出了E-TraMamba框架。其核心贡献与创新点如下：<br>
◆ 首次将Mamba状态空间模型引入事件相机3D特征跟踪任务，实现线性复杂度的长程时空建模，显著提升效率。<br>
◆ 设计轻量化的仿射变换预测器，有效应对运动模糊和遮挡场景下的稳定跟踪。<br>
◆ 提出多尺度线索融合方案，将局部时空块、相关性图和位置嵌入统一表征，增强跟踪的稳定性与平滑性。<br>
◆ 构建大规模合成数据集EvD-PointOdyssey，通过单目渲染提供同步的事件流、深度图和精确3D轨迹。<br>
◆ 在多个事件基准上取得最优性能，在严格精度阈值下特征寿命提升超过2倍，跟踪比例更高且RMSE更低，适用于低延迟视觉里程计、实时SLAM及交互式机器人。</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.01860">DL-SLAM: Enabling High-Fidelity Gaussian Splatting SLAM in Dynamic Environments based on Dual-Level Probability</a><p>本文针对3D高斯泼溅动态SLAM中存在的瞬态静态物体处理不当问题,提出了基于双层概率框架的DL-SLAM系统。现有方法要么直接丢弃预定义的动态物体,要么将瞬态静态物体错误地整合到静态地图中,造成持续性伪影;此外仅依赖几何信息导致不确定性图中物体边界模糊。<br>
核心创新点如下:<br>
◆ 提出双层概率框架,通过融合语义与几何信息计算像素级动态概率,并将其提升到三维空间聚合成实例级的物体级动态概率。<br>
◆ 基于物体级动态概率对动态高斯进行分类剪枝,生成无伪影的高保真静态语义地图。<br>
◆ 静态地图反向提供几何一致性约束,用于迭代精化像素级动态概率的可靠性,形成闭环优化机制。<br>
◆ 在跟踪精度上较现有方法提升最高达13%,同时保持高保真语义建图质量,验证了双层概率机制在动态环境中的有效性。</p></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.02763">LuxSQA: Ask Me in Luxembourgish with TTS-Augmented Spoken Question Answering</a><p>本文针对低资源语言卢森堡语的语音问答任务，探索了利用文本转语音合成训练数据的可行性。研究从现有文本QA资源出发，将问题翻译为卢森堡语，并通过多种TTS系统合成语音问题，与文本答案配对，构建了约4.8万条单源和约23万条四TTS多源语料。模型采用SLAM风格架构，通过可学习的投影器与LoRA适配器连接冻结的Whisper编码器与冻结的多语言大语言骨干，实现参数高效训练。实验在包含真实卢森堡语说话人的LLAMA-LB-Test上表明，多源合成与基于声音设计的训练配置能取得最佳效果。同时发现无参考TTS质量评分与下游QA性能并非单调相关，说明合成语音应作为任务特定训练数据而非仅追求自然度来评估。<br>
◆首次系统验证TTS合成可作为低资源SQA任务专用训练数据，无需大规模人工录音语料<br>
◆提出多TTS系统混合的数据增强策略，显著提升模型对真实说话人的泛化能力<br>
◆采用冻结Whisper编码器加投影器加LoRA的轻量化架构，有效适配多语言LLM<br>
◆揭示了TTS自然度与下游任务性能脱钩的现象，倡导以任务为导向评估合成语音...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.02005">A Stereo Visual SLAM System Using Object-Level Motion Estimation and Geometric Filtering Based on Cross Disparity</a><p>本文提出了一种名为OCD SLAM的动态双目视觉SLAM系统，基于ORB-SLAM2进行扩展，旨在解决动态环境下静态世界假设失效的问题。该系统通过特征级和对象级两个层面联合检测动态元素，实现对静态与动态场景元素的鲁棒分离，从而提升位姿估计精度。<br>
创新点如下：<br>
◆ 提出&quot;交叉视差&quot;（cross disparity）新概念，结合视差信息与时间一致性、立体不一致性，有效识别动态特征点。<br>
◆ 将3D目标检测模块（SMOKE）与基于卡尔曼滤波的目标跟踪相结合，实现对象级运动分类，弥补单一特征级检测的不足。<br>
◆ 在KITTI Odometry和KITTI Raw数据集上的实验表明，该方法在轨迹精度上显著优于ORB-SLAM2及多种当前先进的动态SLAM方法。<br>
◆ 消融实验验证了交叉视差模块的有效性，能够检测出仅依靠3D目标检测方案所遗漏的动态特征。</p></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.01757">DL-VINS-Factory: A Modular Framework for Learned Visual Front-Ends in Visual-Inertial SLAM</a> · <a href="https://github.com/limshoonkit/DL-VINS-Factory-ROS2/">代码</a><p>DL-VINS-Factory是一个模块化视觉惯性SLAM框架,系统整合了多种学习型特征提取器(ALIKED、RaCo、SuperPoint、XFeat)与LK光流跟踪或LightGlue描述子匹配,统一接入基于滑动窗口Ceres的紧耦合后端,并支持AnyLoc DINOv2-VLAD回环检测与4自由度位姿图优化。该工作通过EuRoC、NTU-VIRAL、Botanic Garden和SubT-MRS四个涵盖室内、室外、激进运动和视觉退化场景的数据集进行系统基准测试,实证评估了学习型前端在实时嵌入式VI-SLAM中的实际价值。<br>
◆ 首个统一的模块化框架,系统对比多种学习型特征(ALIKED、RaCo、SuperPoint、XFeat)与LK光流或LightGlue匹配的组合,接入紧耦合Ceres后端<br>
◆ 在EuRoC上,ALIKED+LG相比GFTT+LK基线单目ATE降低5%、带回环双目降低7%<br>
◆ 在NTU-VIRAL激进运动场景下,ALIKED+LG双目带回环ATE降低12%<br>
◆ 集成AnyLoc DINOv2-VLAD回环检测,有效回环数比传统BRIEF+DBoW2提升约2到7倍<br>
◆ 全部配置在Jetson AGX Orin上经TensorRT加速后,单目29至47 FPS、双目18至33 FPS,满足实时性要求<br>
研究发现学习型前端在大多数场景下可行但并非全面优于经典方法,需根据具体环境选择性使用。</p></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2607.00189">VOCA: Visual Odometry with Codec Awareness</a><p>VOCA是一种面向压缩视频流的因果式立体视觉里程计方法，旨在解决传统视觉里程计系统在硬件压缩视频上因压缩伪影而性能退化的问题。<br>
◆ 创新性地将视频编解码器信息（如运动矢量、量化参数等元数据）融入视觉里程计跟踪流程，利用编解码器先验提升位姿估计的鲁棒性。<br>
◆ 提出了因果式立体视觉里程计框架，在严格因果性约束下融合编解码器信息，兼容实际流式处理场景。<br>
◆ 在压缩视频流上同时取得相对轨迹误差、绝对轨迹误差和运行效率三个维度的领先性能。<br>
◆ 揭示了广泛可用的编解码器元数据对下游视觉任务的潜在增益，为压缩域视觉感知研究提供了新思路。</p></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2607.00176">PRISM-VO: Scale-Aware Visual Odometry Using Photometric Plenoptic Bundle Adjustment</a> · <a href="https://prism-vo.github.io/">代码</a><p>PRISM-VO是一种面向聚焦型光场相机的纯优化稀疏光度视觉里程计框架,核心是基于滑动窗口的光度光场束束调整方法,联合优化相机位姿与特征点逆深度。<br>
◆ 提出光度光场束束调整,将光度误差与光场投影模型相结合,在滑动窗口内同时优化相机位姿和逆深度,提升运动估计的精度与抗漂移能力。<br>
◆ 利用单张光场图像的几何深度先验与时序多视图约束相融合,无需复杂初始化即可获得可靠的深度估计。<br>
◆ 通过显式建模光场投影过程,有效解决了单目SLAM中普遍存在的尺度模糊问题,实现了场景的公制尺度重建。<br>
◆ 仅依赖单一光场传感器,方法简洁高效,在室内外场景实验中超越现有光场视觉里程计方法,并与基于优化和学习的方法相媲美,同时能够准确恢复场景的公制尺度。</p></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31226">ForgeDrive: Bidirectional Cross-Conditioning for Unified Visual-Action Generation in Autonomous Driving</a><p>◆提出ForgeDrive，一个统一的自回归扩散框架，将未来建模为逐时刻的“图像帧-动作”对，实现视觉生成与动作规划的紧密耦合。<br>
◆它用act-then-imagine范式替代传统imagine-then-act，避免视觉生成误差先行累积并传递到规划阶段。<br>
◆训练中解耦视觉与动作的扩散时间步，并引入类似UniDiffuser的噪声调度，使模型能在两种模态间双向推断与交叉条件生成。<br>
◆推理时先生成动作，再用动作提升未来帧生成质量，进而反哺下一步动作，形成视觉与行动的闭环增强。<br>
◆模型还加入未来自车状态预测，进一步提升规划能力；在NAVSIM实验中同时统一驾驶仿真、规划和视觉里程计，并优于强基线规划器。</p></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.29851">TACO: A Test and Check Framework for Robust Pose Graph Optimization</a><p>◆提出TACO（Test And Check Optimization），一个面向鲁棒位姿图优化的在线框架，用于在SLAM中抑制错误回环导致的外点影响。<br>
◆其核心思想不是显式建模内点/外点，而是增量近似寻找最大一致测量集合。<br>
◆“Test”部分设计了增量概率一致性算法IPC，可在线评估每个新回环约束的一致性。<br>
◆“Check”部分提出Switchable Outlier Sanitization，周期性利用Switchable Constraints清理IPC误接纳的不一致约束。<br>
◆实验表明，TACO在2D和3D数据集上兼具接近离线鲁棒方法的精度与在线部署所需的效率，并开源了实现。</p></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30436">Robust and Efficient Monocular 3D Gaussian SLAM for Kilometer-Scale Outdoor Scenes</a><p>◆提出KiloGS-SLAM，面向公里级室外场景解决单目3DGS-SLAM中长期位姿易漂移与大规模建图显存开销高的耦合难题。<br>
◆设计运动自适应混合跟踪模块，通过条件触发的三层求解流程提升长序列位姿鲁棒性。<br>
◆该跟踪模块可在Essential矩阵与PnP模型间动态切换，以应对不同运动模式和几何退化情况。<br>
◆引入按需启动的基础模型，在轨迹发生灾难性漂移时进行恢复，增强系统长期运行稳定性。<br>
◆提出生命周期管理的高斯建图策略，结合概率初始化、分块多视图增密与剪枝，在保留细节的同时显著减少冗余，实验表明其在单GPU上可处理超过1万帧并达到先进的跟踪和渲染效果。</p></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30293">CSAR: Containerized System Architecture for Robotics</a> · <a href="https://github.com/goyoambrosio/CSAR">代码</a><p>◆提出CSAR这一面向机器人团队与边缘-云连续体的容器化系统架构，解决依赖隔离、兼容性、复现性和异构部署难题。<br>
◆将LXC/LXD系统容器、ROS 2/DDS通信和三层边缘基础设施结合，形成持久、硬件亲和且与实验负载解耦的运行环境。<br>
◆通过基础设施核心、平台与多用户编排、计算与加速三层设计，实现强隔离、受控资源共享和拓扑感知网络。<br>
◆在真实学术机器人实验室中部署验证，展示其对多用户协作开发、共享专用硬件和安全原型实验的支持。<br>
◆通过边缘卸载3D SLAM和GPU加速语义建图案例评估，证明CSAR能提升资源利用率、简化集成并增强实验可复现性。</p></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30166">Self-supervised Geometry Reasoning for LiDAR Simultaneous Localization and Mapping</a><p>◆提出一种用于LiDAR SLAM的自监督几何推理框架，解决传统手工局部几何估计在稀疏点云和低分辨率LiDAR下噪声大、不稳定的问题。<br>
◆将每个点显式建模为高斯分布，用协方差表示局部几何，从而获得可解释的符号化几何表示。<br>
◆无需密集几何标签或真实位姿，通过预测协方差、点对应关系和SLAM轨迹之间的一致性关系构造自监督信号。<br>
◆设计几何学习与SLAM相互促进的递归闭环：更好的几何提升定位建图，更准确的轨迹又提供更干净的监督。<br>
◆方法与后端无关，可直接插入现有LiDAR SLAM系统而无需改动架构。<br>
◆在KITTI及不同LiDAR分辨率实验中，该方法同时提升了里程计精度和全局配准效果。</p></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.29918">MSFA-Net: An Advanced Deep Learning Model for Identifying Blue Horizontal-Branch Stars from LAMOST DR12</a><p>该论文针对蓝水平支(BHB)恒星在低分辨率光谱中识别困难的问题,提出了名为MSFA-Net的两阶段深度学习框架,显著提升了BHB恒星的分类精度。MSFA-Net通过多尺度卷积与软频率注意力机制,实现波长域与傅里叶频域的联合特征学习,从而更充分地捕捉光谱的判别性信息。在测试集上,该框架的初步多分类筛选精度达到94.67%,二分类精修精度高达98.07%。<br>
◆ 提出两阶段级联识别框架,先进行多分类粗筛再进行二分类精修,有效降低类间混淆<br>
◆ 将多尺度卷积与软频率注意力机制相结合,在波长域和傅里叶频域双域联合学习光谱特征<br>
◆ 基于LAMOST DR12数据新增3583颗经巴尔末线轮廓拟合确认的BHB恒星,大幅扩充了BHB样本目录,并通过Gaia DR3测光交叉验证和SLAM大气参数估计提供了完备的恒星物理参数分析。</p></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.29738">MyGO-Splat: Multi-Objective Closed-Loop Geometric Feedback for RGB-Only Gaussian SLAM</a><p>◆ MyGO-Splat提出一种面向RGB-only单目SLAM的闭环Gaussian SLAM框架，解决传统单目系统尺度不确定和几何漂移难以自校正的问题。<br>
◆ 该方法将3D Gaussian原语解析光栅化为逐像素深度和表面法线，使已优化地图能够反向监督相机位姿跟踪。<br>
◆ 论文引入尺度感知的自适应对齐机制，将基础模型预测的单目深度投影到全局一致的Gaussian空间中。<br>
◆ 通过“深度先验—Gaussian优化—位姿反馈”的闭环设计，系统实现了尺度反馈和几何自校正，提升了尺度稳定性。<br>
◆ 实验表明，MyGO-Splat在仅使用RGB输入的情况下，获得了接近RGB-D方法的表现，并改善了外观与几何的一致性。</p></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29494">VCS-SLAM: Geometry-Validated Semantic Evidence Fusion for 3D Gaussian SLAM</a><p>◆提出VCS-SLAM，一个面向RGB-D 3D Gaussian SLAM的几何验证语义证据融合框架。<br>
◆不同于统一加权融合2D语义先验，它显式评估在线语义观测的几何可靠性。<br>
◆通过可见性一致性抑制遮挡区域的错误语义更新，减少全局地图中的持久伪影。<br>
◆利用表面支撑的边界证据缓解语义边界外溢，并用射线级冲突不确定性延迟模糊区域的过早标注。<br>
◆实验表明，该方法在Replica上提升语义一致性、边界保持和重建质量，在ScanNet真实RGB-D输入下仍保持有竞争力的跟踪性能。</p></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29237">MoPe: Motion Permanence for Robust Monocular Gaussian Mapping in Dynamic Environments</a><p>该论文针对动态环境中单目Gaussian Splatting SLAM易把短暂停止或遮挡后重现的动态物体误融入地图、产生鬼影的问题，提出MoPe以提升建图稳定性与定位鲁棒性。<br>
◆提出“运动永久性”原则，强调动态性应由历史运动状态决定，而非逐帧重新判断。<br>
◆设计记忆感知不确定性滤波器，通过几何一致的SE(3)扭曲传播历史动态后验。<br>
◆采用有界贝叶斯log-odds更新融合历史与当前观测，避免动态状态被短时静止外观覆盖。<br>
◆将持久动态后验用于跟踪、建图、动态感知高斯插入和高斯级后处理清理。<br>
实验在Wild-SLAM、Bonn和TUM上验证了MoPe能减少残留鬼影并提升跟踪鲁棒性，尤其适用于动态行人场景。</p></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.29031">How to Leverage Synthetic Speech for LLM-Based ASR Systems?</a><p>◆本文面向隐私受限的银行、医疗等场景，系统研究如何用合成语音训练基于LLM的ASR，并直面合成与真实语音的分布差距来源。<br>
◆作者通过探测SLAM-ASR架构，定位出LLM骨干主要在早期到中层区分真实与合成语音。<br>
◆研究发现，时间结构和韵律扰动最容易破坏这种判别信号，说明差距不仅来自音质自然度。<br>
◆论文指出，表示层面的真实/合成可分性虽有参考价值，但不能直接预测最终ASR性能提升。<br>
◆作者发现RIR卷积能通过模拟真实录音的声学不规则性缩小差距，并结合层选择模块，使系统仅用25%真实语音即可匹配全真实数据基线。</p></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.28712">J-LAW: Joint Localization and Actionable World Modeling via Coupled Latent Factor Graphs</a><p>◆ J-LAW将传统SLAM的度量定位建图与可用于规划的动作条件世界模型统一为同一个联合估计问题。<br>
◆ 它提出耦合潜因子图，同时优化物体位姿、潜在世界状态和潜在地标嵌入。<br>
◆ 关键创新是引入位姿条件潜编码器和位姿—潜变量耦合因子，使定位与世界模型相互校正、共同提升。<br>
◆ 方法把观测、动作预测、里程计、潜在闭环和潜在地标观测等统一进单一MAP目标。<br>
◆ 实验表明，J-LAW相比开环 rollout 显著降低潜预测误差和终点漂移，并提升全局轨迹一致性，生成兼具度量性和可行动性的地图。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28637">PinNet: Keypoint-Aware Learned Local Descriptors with Geometric Embedding for Loop Closure in LiDAR SLAM</a><p>◆PinNet面向仅依赖LiDAR几何信息的回环检测难题，学习生成适用于地点识别和scan-to-scan配准的局部几何描述子。<br>
◆它将关键点检测与描述子提取整合在同一神经网络中，使特征更贴合点云中的稳定几何结构。<br>
◆论文提出基于平面的几何自注意力模块，显式建模关键点之间的空间关系，从而增强描述子的判别性。<br>
◆该方法不仅用于回环候选识别，还能支持精确相对位姿估计和单次定位，提升LiDAR SLAM的全局一致性。<br>
◆在不同LiDAR传感器和多种环境数据集上的实验表明，PinNet具备较强的泛化性、地点识别能力和配准精度。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28607">Fast and Accurate Outlier-Aware LiDAR Super-Resolution for SLAM Applications</a><p>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28475">Improvement of Robot&#x27;s Simultaneous Localization and Mapping Using an Effective Transformation to Achieve Linear Model</a><p>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27345">RayPE: Ray-Space Positional Encoding for 3D-Aware Video Generation</a><p>◆ RayPE指出传统视频DiT仅在(u,v,t)网格上做RoPE，缺乏对场景三维几何关系的显式建模。<br>
◆ 它将每个token对应的相机射线表示为6D Plücker坐标，并利用Plücker互易积与Transformer注意力点积同为双线性形式的联系。<br>
◆ 方法把射线位置编码以加法方式注入Q/K，并设计query/key翻转结构，使对称恒等配置可精确对应互易积。<br>
◆ 注入后注意力分解为内容项、几何项及两类内容-几何交叉项，实验表明这些部分都不可或缺。<br>
◆ 为适配不同相机平移尺度，RayPE解耦射线方向与矩幅值，引入基于对数幅值的门控，并用RMSNorm稳定对齐内容分支。<br>
◆ 该模块参数增加不到0.1%、可零初始化接入预训练视频DiT，并提升相机可控性、跨帧3D一致性和整体视频质量。</p></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.27071">PanoImager: Geometry-Guided Novel View Synthesis and Reconstruction from Sparse Panoramic Views</a><p>◆PanoImager面向稀疏全景图在旋转主导、弱视差条件下难以进行SfM/SLAM初始化的问题，提出了一个无需SfM的三维重建框架。<br>
◆它结合前馈式位姿/深度先验，为极少量全景输入提供可靠的几何约束。<br>
◆方法将全景图分解为局部透视视图，并通过几何条件扩散模型合成辅助新视角，增强稀疏观测信息。<br>
◆在重建阶段，PanoImager利用深度引导的3D Gaussian Splatting优化，提高跨视角一致性与优化稳定性。<br>
◆多数据集实验表明，该方法在极端稀疏输入下更稳定，可作为SfM/SLAM失败时的离线地图细化组件。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.26046">RoboAtlas: Contextual Active SLAM</a><p>◆ 提出RoboAtlas，一个上下文主动SLAM框架，可在几何探索与语义推理之间自适应权衡。<br>
◆ 构建OpenRoboVox可扩展3D语义地图系统，将大规模语义实例与空间结构结合，为导航决策提供全局上下文。<br>
◆ 通过上下文多臂老虎机机制融合前沿探索、全局语义地图推理和第一视角VLM推理，使机器人随场景理解提升逐步转向语义引导导航。<br>
◆ 在超过1800平方米真实环境和约3万语义实例映射中实现100%任务成功率，验证了系统的大规模实用性。<br>
◆ 在GOAT-Bench Val Unseen上以GPT-4o达到90.6%成功率，并用更小的Qwen2.5-VL-7B仍达88.8%，表明高质量3D语义地图比单纯更换更强基础模型更关键。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.25953">DSP-SLAM++: A Unified Framework for Multi-Class, High-Fidelity Object SLAM in the Wild</a><p>◆ DSP-SLAM++针对现有目标级SLAM在实时性、多类别支持和高保真建模之间的矛盾，提出了统一的多类别高精度目标SLAM框架。<br>
◆ 该方法在DSP-SLAM基础上引入异步建图流水线，显著缓解建图线程瓶颈，使系统更适合实时运行。<br>
◆ 论文针对单目鱼眼相机与LiDAR组合设计了专门的传感器融合适配，增强了在真实复杂场景中的鲁棒性。<br>
◆ 实验表明，系统可为多类物体生成细粒度、几何完整且语义一致的三维形状。<br>
◆ 相比先进基线，DSP-SLAM++最高可降低70%的目标处理延迟，并在25 Hz多类别数据集上实现稳定实时表现。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.25245">OrthoTrack: Continuous 6-DoF UAV Trajectory Estimation Anchored in Public Orthophotos</a><p>◆提出OrthoTrack，一个无需训练的连续6-DoF无人机轨迹估计系统，仅依赖公开正射影像和地表模型作为地图先验。<br>
◆通过将关键帧与正射影像匹配，并利用地表模型把2D对应提升到公制3D，实现绝对尺度定位。<br>
◆利用光流将地图锚定的对应关系传播到中间帧，从而在无GPS和无后处理对齐的情况下逐帧输出位姿。<br>
◆构建MovingDrone数据集，提供逼真无人机序列、密集6-DoF真值及多时相多模态地理数据。<br>
◆实验表明该方法可在单GPU实时运行，并显著优于包括使用真值尺度和对齐信息的基线，具备跨区域部署能力。</p></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24814">Vision-Language Model Reasoning for Contextual Semantic Mapping in Intralogistics</a><p>◆论文提出一种面向仓内物流的上下文语义建图流程，将SLAM几何建图、SAM实例分割、实例聚类与VLM多视角推理结合起来。<br>
◆该方法不仅建模环境几何结构和物体类别，还进一步推断物体的上下文属性，如是否可移动。<br>
◆其创新在于利用零样本、开放词汇的VLM推理，无需任务专门训练或预定义类别即可理解物体属性。<br>
◆通过聚合多视角观测，系统提升了语义分类与可移动性判断的可靠性，分别达到98.93% mIoU和89.17% mAcc。<br>
◆论文还通过组件分析指出，VLM推理是上下文理解瓶颈，实例聚类是全景性能主要限制，为后续改进提供依据。</p></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24796">Pocket-SLAM: Rendering-Area-Aware Pruning for Memory-Efficient 3DGS-SLAM</a> · <a href="https://github.com/UMN-ZhaoLab/Pocket-SLAM.git">代码</a><p>◆提出Pocket-SLAM，面向大规模3DGS-SLAM中高斯点持续累积导致的内存膨胀问题，提升系统可扩展性。<br>
◆核心创新是“渲染区域感知剪枝”，不再仅依赖透明度、梯度等高斯级启发式指标。<br>
◆该方法根据高斯点对有效渲染区域的实际贡献进行选择性删除，更直接地定位并消除内存冗余。<br>
◆在运行时显著降低峰值显存/内存占用，同时保持定位与建图精度基本不受影响。<br>
◆在EuRoC和KITTI数据集上验证，尤其在大规模户外场景中优于现有剪枝方法，实现超过60%内存减少和2倍以上FPS提升。</p></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24489">Decentralized Pose Graph Riemannian Optimization for Object-based Multi-Robot SLAM</a><p>◆本文提出面向对象级多机器人SLAM的完全去中心化位姿图黎曼优化框架，可同时估计机器人轨迹与共享持久物体位姿。<br>
◆方法通过一致性机制解耦强耦合的多机器人-物体估计问题，使通信拓扑不必与物理观测关系一致，适应稀疏、间歇和变化网络。<br>
◆论文设计了分布式近似牛顿算法，利用局部二阶信息并直接在SE(d)流形上优化，以保持几何一致性。<br>
◆理论上证明算法收敛到黎曼一阶驻点，并通过局部条件数分析解释二阶近似相较一阶下降的收敛优势。<br>
◆实验表明该方法在公共数据集、大规模仿真和真实多机器人场景中减少迭代与通信开销，同时提升精度、效率、可扩展性和抗通信故障能力。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23978">Offline Reinforcement Learning for Warehouse SLAM Throughput Control</a><p>◆提出面向仓库SLAM（扫描/贴标/应用/清单）吞吐控制的离线强化学习框架，用历史日志学习策略，避免在线试错风险。<br>
◆方法可动态推荐吞吐设定，在提升处理能力与维持下游稳定、降低拥堵之间取得平衡。<br>
◆设计了包含历史信息的状态表示、面向延迟影响的动作抽象，以及同时刻画上下游运营指标的奖励函数。<br>
◆框架具有算法无关性，并集成三种先进离线RL算法在大规模仓库脱敏日志上训练。<br>
◆采用回归即时奖励估计、FQE长程评估和Deep Koopman动力学评估等多方法验证，结果显示CQL策略最佳，使系统健康度提升22.97%，平均限流时长降低3.18%。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.22756">HERCULES: An Open-Source Simulation Framework for Heterogeneous Multi-Robot SLAM, Collaborative Perception, and Exploration</a> · <a href="https://lunarlab-gatech.github.io/HERCULES-website">代码</a><p>◆ HERCULES提出了一个开源的异构多机器人仿真与数据采集框架，支持UAV与UGV在大规模、照片级真实、动态环境中并发运行。<br>
◆ 它突破了AirSim/Cosys-AirSim的架构限制，引入与UAV接口一致的UGV航点跟踪控制器，并提供跨平台共享的导航、建图、可通行性分析、规划与控制栈。<br>
◆ 框架扩展了传感器能力，加入物理建模的长波红外相机和可配置夜视模式，增强了退化视觉环境下的感知研究能力。<br>
◆ HERCULES提供轻量API、ROS 2封装和严格的多传感器多平台时间同步，并集成行人、交通、野生动物、火灾、洪水等高保真动态要素。<br>
◆ 它支持离线轨迹回放的数据生成模式和在线闭环规划模式，并通过SLAM、协同感知和探索实验验证了其在异构多机器人自主研究中的实用价值。</p></td></tr>
<tr><td>2026.06.21</td><td><a href="https://arxiv.org/pdf/2606.22363">Reference-Free Assessment of Physical Consistency in World Model-based Video Generation</a><p>◆本文提出一种无需参考视频的生成视频物理一致性评估框架，用于衡量世界模型视频生成中的物理保真度。<br>
◆方法结合相对评估与绝对评估，避免依赖昂贵的人类投票或难以获得的真实参考视频。<br>
◆其核心技术利用DROID-SLAM和SEA-RAFT量化几何、运动等物理不一致性，受WorldScore思想启发。<br>
◆实验表明，经相对一致性筛选的视频可使任务成功率提升超过8%，有效缩小仿真到现实的差距。<br>
◆绝对评估还能进行时空定位，直观显示物理伪影出现的时间和位置，增强评估的可解释性。</p></td></tr>
<tr><td>2026.06.20</td><td><a href="https://arxiv.org/pdf/2606.22091">ACEsplat: Accelerated 3D Gaussian Scene Regression via RGB and Poses Only</a><p>◆ ACEsplat提出了一种仅依赖RGB图像和相机位姿的快速逐场景3D Gaussian重建框架，避免了SfM点云、深度图等外部几何先验。<br>
◆ 其核心创新是两阶段流程：先用自监督场景坐标回归模块在数分钟内构建内部几何先验，再用于后续高斯初始化与优化。<br>
◆ 论文设计了轻量级Gaussian初始化头，将SCR特征与坐标先验融合，提升无外部3D信息条件下的3DGS初始化质量。<br>
◆ 实验表明，该方法在Wayspots、Cambridge Landmarks和RealEstate10K等数据集上取得有竞争力的渲染质量，适用于静态视角和稀疏视角新视角合成。<br>
◆ ACEsplat可在单GPU上15到25分钟内完成场景映射与3DGS重建，为机器人和混合现实中的快速现场建图提供了实用方案。</p></td></tr>
<tr><td>2026.06.19</td><td><a href="https://arxiv.org/pdf/2606.21258">Spectral GS-SLAM: Observability-Aware, Degeneracy-Robust Tracking for Real-Time 3D Gaussian Splatting SLAM</a><p>◆提出Spectral GS-SLAM，将ICP跟踪与互补的特征约束结合，面向实时3D Gaussian Splatting SLAM中的退化与弱纹理场景。<br>
◆通过可观测性/谱分析识别ICP优化中的欠约束方向，并自适应补偿信息，缓解几何退化导致的病态和数值不稳定。<br>
◆补偿机制不干扰用于建图的共享高斯表示，在增强跟踪鲁棒性的同时保持3DGS实时建图框架的简洁性。<br>
◆引入高斯感知的平面性加权，利用3D高斯协方差刻画局部几何结构，指导几何与特征信息融合。<br>
◆在TUM RGB-D挑战序列上实现40.14 FPS，并在结构缺失和特征缺失环境中保持稳定跟踪。<br>
◆总体上，该方法在退化场景中保持轨迹完整性，同时在常规场景下维持有竞争力的精度与实时性。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20755">UNSEEN: Uncertainty-aware Navigation via Sparse Estimation in Unknown Environments</a><p>◆提出UNSEEN，一个仅依赖前视相机的统一不确定性感知与感知感知导航框架，面向未知环境中的轻量级机器人导航。<br>
◆核心创新是显式耦合定位、建图与规划，而非采用松散模块化流水线，从而让运动决策直接考虑感知质量。<br>
◆系统以6Hz估计稀疏地图、机器人位姿及其不确定性，并将这些不确定性在导航栈中一致传播。<br>
◆规划器采用滚动时域方式，同时优化任务推进和状态估计精度，使机器人主动选择更有利于定位与建图的轨迹。<br>
◆实验表明，UNSEEN-SLAM将绝对平移误差降低9.8%，UNSEEN-Plan最高提升45%估计精度，并在真实未知环境中实现100%任务成功率。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20322">Towards 3D karst underwater scene reconstruction from rotating sonar data</a><p>本文面向喀斯特含水层水下探测中声呐稀疏、噪声强且导航漂移严重的问题，提出了一套从旋转声呐数据重建三维水下通道场景的完整流程。<br>
◆ 将连续时间SLAM用于校正水下航迹漂移，提高了声呐剖面在三维空间中的配准精度。<br>
◆ 提出两阶段深度学习表面重建方法，从稀疏噪声声呐观测中恢复更连续的洞穴/管道表面。<br>
◆ 将运动估计校正与学习式几何重建结合，突破传统三维重建方法对精确导航和密集观测的依赖。<br>
◆ 最终生成可沉浸式浏览和导航的三维网格，为水文地质分析和喀斯特管道结构理解提供支持。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.19908">Gaussian Process Prior Variational Autoencoder for Endoscopic Videos</a><p>◆论文提出GPVAE用于内窥镜视频修复，以时间高斯过程先验替代传统VAE的独立潜变量先验，从而更好利用帧间连续性并支持缺失帧插值。<br>
◆模型结合EndoVAE卷积骨干和GastroNet-5M预训练ViT编码器，增强对内窥镜图像特征的表达能力。<br>
◆为提升可扩展性，论文引入HPA和SPA两种高斯过程近似方法，并用DUCKNet掩膜排除镜面反射污染像素对训练目标的干扰。<br>
◆在C3VDv2数据集上，最佳GPVAE相较匹配VAE平均降低重建RMSE 21.9%，最高降低26.1%。<br>
◆修复结果还提升了视觉里程计和PoseNet轨迹估计表现，平均降低轨迹RMSE 12.7%，同时GP后验提供逐帧不确定性作为恢复置信度信号。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.19874">MMD-SLAM: Structure-Enhanced Multi-Meta Gaussian Distribution-Guided Visual SLAM</a><p>◆ MMD-SLAM提出一种结构增强的3DGS视觉SLAM框架，利用Atlanta World假设显式引入场景主方向先验，提升地图一致性与渲染质量。<br>
◆ 其点线融合位姿优化策略将3D线段纳入跟踪过程，为相机位姿估计提供更强几何约束，增强复杂场景下的鲁棒性。<br>
◆ 论文设计了Multi-Meta Gaussian表示，用多个带主方向的元高斯编码结构信息，使高斯建图更贴合真实建筑几何。<br>
◆ 提出的高斯演化策略可根据场景几何自适应调整，并在全局优化中融入结构线索，减少地图漂移和不一致。<br>
◆ 实验表明，MMD-SLAM在跟踪精度和建图质量上达到领先水平，相比MonoGS在ScanNet上ATE RMSE降低48.56%，在Replica上PSNR提升5.71%。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.18951">A High-accuracy Event-based Underwater SLAM System</a><p>◆提出首个高精度事件相机水下双目SLAM系统，针对水下速度波动、宽基线和重复纹理导致的TS质量下降与匹配失败问题进行系统性解决。<br>
◆设计基于结构张量相干性与梯度的TS结构感知度量，用于量化时间表面中的结构信息密度。<br>
◆将最优TS生成按初始化前后解耦：初始化前用贝叶斯优化预测先验TS，跟踪阶段用异步在线局部搜索实时更新合适TS。<br>
◆引入先验视差保障精确数据关联，并采用“最新观测优先”的三角化机制提升三维点构建稳定性。<br>
◆构建并开源首个高质量真实水下事件数据集UWE，覆盖可变运动、复杂纹理和多类轨迹，实验表明系统精度达到或优于现有事件SLAM方法。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.16057">A Smart-Scheduled Hybrid (SSH) EKF-FGO State Estimation</a><p>该论文针对状态估计中精度与计算成本的平衡问题，提出一种智能调度混合SSH EKF-FGO框架，作为显式研究优化调度作用的受控测试平台。<br>
◆将优化调度作为独立设计变量进行实验性表征，明确其如何控制中间估计精度与计算成本的权衡。<br>
◆通过固定求解器结构与计算量，结合EKF状态传播与周期性批处理优化，成功剥离并孤立出优化调度变量。<br>
◆基于平面SLAM仿真，揭示了优化调度对优化前漂移、瞬态误差及运行时的强烈影响。<br>
研究发现了能以极小计算成本保留大部分全局优化收益的运行机制，凸显了优化调度在混合状态估计中是未被充分探索却至关重要的因素。</p></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2606.18948">C-ARC: Continuous-Adaptive Range Clustering for Non-Repetitive LiDAR Sensors</a><p>◆ C-ARC面向非重复式Risley棱镜LiDAR，解决其无规则扫描线、无明确帧边界和点云分布不均导致传统聚类方法失效的问题。<br>
◆ 提出连续自适应距离聚类框架，在滑动窗口中维护持久化双图结构，将高频点插入与按需簇提取解耦，适配SLAM和目标跟踪等实时任务。<br>
◆ 设计自适应距离网格分辨率机制，通过初始化阶段的指数控制循环自动校准网格尺寸，无需预知扫描模式。<br>
◆ 该机制在稀疏性与网格碰撞之间取得平衡，并可提升现有网格聚类方法在非重复LiDAR数据上的聚类质量。<br>
◆ 系统以开源单线程C++17库实现，可在普通硬件上对Livox Mid-360实现20 Hz实时聚类，同时评估指出强集中扫描传感器中无界单元占用是主要限制。</p></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.17534">RICH-SLAM: Radar SLAM with Incremental and Continuous Hilbert Mapping</a><p>◆ RICH-SLAM提出了一种面向雷达传感器的SLAM框架，旨在解决雷达数据稀疏、噪声大而难以构建稠密一致地图的问题。<br>
◆ 其后端采用Rao-Blackwellized粒子滤波结构，用粒子滤波估计机器人位姿，并用卡尔曼滤波增量更新地图参数。<br>
◆ 论文引入基于Hilbert空间低秩高斯过程的增量映射方法，可从稀疏雷达观测中生成连续、稠密且带不确定性的占据地图。<br>
◆ 作者设计了后验感知的粒子权重计算机制，利用地图参数的完整后验分布进行似然评估，从而提升定位与建图的鲁棒性。<br>
◆ 在自采数据和公开ColoRadar数据集上的实验表明，RICH-SLAM能有效构建连续雷达占据地图，并支持移动机器人的不确定性感知规划。</p></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16935">CrossMaps: Confidence-Aware Open-Vocabulary Semantic Mapping for Rover Navigation</a><p>本文提出了CrossMaps，一个用于探测车导航的实时置信度感知开放词汇语义建图管线，能够基于RGB-D数据构建支持自然语言查询的地图。<br>
◆创新性地将多尺度CLIP嵌入与置信度感知融合相结合，利用几何、语义和时间置信度线索来有效聚合噪声视觉观测。<br>
◆提出了双记忆架构，短期记忆处理动态噪声观测，长期记忆则将高置信度且连贯的单元提升为持久语义地标。<br>
◆实现了在Jetson Orin边缘平台与SLAM协同的实时部署方案，生成可查询语义热图引导导航。<br>
该系统有效解决了部分可观测环境下感知与导航的耦合问题，提升了探测车导航的可靠性。</p></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16474">MVOFormer: Flow-Semantic Transformer for Robust Monocular Visual Odometry</a><p>本文提出了一种用于鲁棒单目视觉里程计的新型Transformer框架MVOFormer，解决了现有学习方法缺乏可解释互补特征和架构复杂的问题。<br>
◆提出流语义双分支编码器，协同融合密集几何运动线索与以物体为中心的语义先验，显式区分静态结构与动态干扰物。<br>
◆设计迭代多模态解码器，融合上述表征实现由粗到细的位姿细化，并动态抑制对不可靠区域的注意力。<br>
该框架无需任何目标域微调，即可在多种基准测试中实现卓越的零样本泛化能力与鲁棒性。<br>
在TartanAir等四个多样化数据集上的广泛评估表明，MVOFormer显著优于以往基于学习的帧到帧方法。</p></td></tr>
<tr><td>2026.06.13</td><td><a href="https://arxiv.org/pdf/2606.15491">FD-SLAM: Fast Dense Radar-Inertial SLAM with Frequency-Domain Loop Closure and Pose Graph Optimization</a><p>◆ 提出FD-SLAM，一种快速稠密雷达-惯性SLAM系统，在稠密雷达-惯性里程计基础上加入频域回环检测与位姿图优化，面向视觉退化环境下的地面车辆定位建图。<br>
◆ 设计了紧凑的频域极坐标描述子，保留扫描雷达数据的类图像结构，用于高效检索长轨迹中的回环候选，提升雷达测量匹配的可靠性。<br>
◆ 构建多阶段回环验证流程，包括时间滤波、相位相关筛选、扫描对齐相似度评估和几何一致性检查，从而降低雷达噪声和误匹配带来的影响。<br>
◆ 将验证后的回环作为非连续约束加入SE(2)位姿图，并与雷达-惯性里程计因子联合优化，有效减小累计漂移。<br>
◆ 在公开数据集上使用KITTI指标评估，结果表明FD-SLAM相比FD-RIO基线有明显提升，并在多条驾驶轨迹上展现出具有竞争力的精度，尤其是旋转精度表现较好。<br>
◆ 运行时间分析显示，其雷达-惯性前端可在纯CPU环境下超过雷达采样率运行，回环检测和图优化也适合并行后台执行，具备较好的实时应用潜力。</p></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2605.31419">Triangle Splatting SLAM</a><p>本文提出了一种使用可微三角形作为三维地图表示的稠密RGB-D SLAM系统。与3D高斯溅射不同，三角形天然兼容传统渲染硬件及需要显式几何的下游任务。<br>
◆首次提出基于三角形溅射的稠密SLAM系统，通过对无结构三角形汤进行在线可微渲染来联合执行追踪与建图。<br>
◆利用受限德劳内三角剖分将地图在线转换为连通网格，赋予了系统在线网格变形和碰撞检查的新能力。<br>
在Replica和TUM-RGBD数据集上，该系统在三维几何重建上优于基线，追踪精度与之持平，并实现了在线场景编辑。</p></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.10442">Information-Preserving Continuous Occupancy Mapping with Variance-Weighted Submap Joining</a><p>本文提出了首个连续概率子图拼接框架，在隐对数几率空间联合优化子图位姿和全局占据率场，解决了离散网格方法梯度不平滑及忽略估计不确定性的问题。<br>
◆提出信息保留的稀疏贝叶斯公式，将原始观测压缩为充分统计量对数几率元组，有效保留了原始观测的后验信息。<br>
◆推导出占据率映射的闭式预测均值和方差估计，直接实现了具有解析雅可比矩阵的子图拼接公式。<br>
◆在位姿收敛时可直接获得闭式最优全局地图，提高了地图优化的准确性与效率。<br>
实验表明，该方法比网格方法具有更高的位姿精度和全局一致性，同时比现有连续方法生成的地图更紧凑且不确定性校准更好。</p></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09477">Efficient Minimal Solvers for Visual-Inertial Relative Pose Estimation in Multi-Camera Systems</a><p>本文针对多相机系统相对位姿估计计算复杂度高和依赖过多点对应的问题，提出了两种基于新型参数化的高效最小求解器。<br>
◆利用惯性测量单元提供的垂直方向先验设计第一种求解器。<br>
◆利用惯性测量单元提供的旋转轴方向先验设计第二种求解器。<br>
◆仅需四个点对应即可完成估计，并将问题降阶为求解单变量六次多项式，显著优于现有方法的八次多项式。<br>
上述创新大幅降低了计算复杂度与数据需求，使其在RANSAC框架中表现优异，非常适合视觉里程计应用。<br>
在合成数据和KITTI数据集上的实验验证了该方法具备卓越的计算效率与极具竞争力的精度。</p></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.08284">G2G: Exploiting Intra-Group Geometry for Inter-Group Pose Estimation</a> · <a href="https://github.com/WeiYuFei0217/G2G">代码</a><p>本文提出G2G方法解决跨图像组的6自由度相对位姿估计问题，弥补了现有模型将视图视为无结构集合而忽略跨组推理的不足。该方法在冻结视觉基础模型的同时，以极低的参数量和纯位姿监督实现了跨越多个数据集的最先进精度。<br>
◆设计三个轻量级模块，包括感知重采样器、含合并自注意力的跨组桥接和多帧位姿头，有效建立了组间联系。<br>
◆保持预训练基础模型完全冻结，仅新增约3200万可训练参数，占比不足6%，极大降低了计算与存储开销。<br>
◆仅需相对位姿进行监督，无需额外复杂监督，并在室内外仿真、跨季节实景及零样本迁移等四项测试中超越了全量监督重训的基线模型。</p></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.07934">X-OP: Cross-Morphology Whole-Body Teleoperation via MPC Retargeting</a><p>本文提出了一种由单个XR设备驱动的分层全身遥操作框架，解决了现有方法成本高、需重训策略及忽略动态可行性等问题，实现了跨机器人形态的泛化。<br>
◆提出基于模型预测控制的运动重定向器，联合优化操作意图对齐与机器人动态可行性，为底层控制器生成最优指令。<br>
◆引入状态同步机制与基于SLAM的全局位姿反馈，前者在每个MPC步长重置仿真器状态以应对噪声与接触敏感性，后者缓解长期漂移，确保鲁棒的在线执行。<br>
仿真实验表明该方法表现优异，使人形机器人完成时间降超30%、功耗降20%，移动机械臂实现零碰撞。<br>
真实世界实验进一步验证了其有效性与灵活性，该即插即用框架支持跨平台部署及用户偏好定制，提供了可扩展的通用解决方案。</p></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06255">RadiusFPS: Efficient Farthest Point Sampling on CPUs and GPUs via Spherical Voxel Pruning</a><p>针对最远点采样在处理大规模点云时时间复杂度高导致实时机器人感知受限的问题，本文提出了基于球面体素剪枝的FPS加速框架RadiusFPS。<br>
◆通过球面体素索引推导保守的几何边界，在每次迭代中剪枝冗余的距离计算。<br>
◆引入坐标级点跳过测试，进一步消除残差更新。<br>
◆提出RadiusFPS-G，一种warp级GPU实现，将体素选择、剪枝和距离更新融合到内存合并的内核中，避免高开销的全局内存往返。<br>
实验表明，RadiusFPS-G相比GPU版FPS实现高达2.5倍加速，在保持精度的同时比QuickFPS节省近一半显存且速度更优。<br>
结合FastPoint采样器后，该流水线实现了最快的端到端推理，使高质量FPS在资源受限的机器人视觉中变得实用。</p></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06250">Breaking Time: A Fully Gaussian Framework for Distributed and Continuous-Time SLAM</a><p>本文提出了G-solver，一个全高斯且分布式的连续时间SLAM框架，旨在解决异构异步传感器的轨迹估计问题。<br>
◆结合高斯置信传播与高斯过程运动先验，实现了连续时间轨迹的分布式估计。<br>
◆利用高斯过程模型提供轨迹的概率表示，支持一致性插值及数据驱动超参数的使用。<br>
◆采用高斯置信传播的消息传递机制，提升了求解器的可扩展性并适用于去中心化场景。<br>
◆该框架能自然扩展至多相机场景，免去了繁琐的专门同步与工程处理。<br>
实验表明该方法在卷帘快门和分布式多相机优化中估计准确稳定，运行效率与现有方法相当并已开源。</p></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04853">Teaching Robots to Say &#x27;I Don&#x27;t Know&#x27; : SENTINEL for Uncertainty-Aware SLAM</a><p>本文提出SENTINEL框架，解决了低成本2D激光雷达缺乏强度通道而无法诊断测量失效的问题。<br>
◆该框架免训练且免标签，创新性地结合基于几何的扫描统计量与激光雷达和RGB-D相机的跨模态深度一致性，计算零到一的逐扫描可靠性评分。<br>
◆当评分低于阈值时，系统主动拒绝损坏的扫描数据并退回校准的轮式里程计，有效防止无声的SLAM损坏。<br>
◆针对仿真中缺失的透明和反光等失效模式，该研究完全在真实硬件上验证，生成的空间可靠性图谱能清晰分离正常与失效情况。<br>
这使得机器人具备不确定性感知能力，能够识别并拒绝噪声区域，显著提升了低端平台SLAM的鲁棒性。</p></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04618">BPDA-GMM: Bayesian Probabilistic Data Association via Gaussian Mixture Models for Semantic SLAM</a> · <a href="https://github.com/thanhnguyencanh/BPDA-SLAM">代码</a><p>本文提出了一种用于语义SLAM的在线贝叶斯概率数据关联框架BPDA-GMM，解决了现有方法假设固定路标、重复计算权重或依赖人工调参的局限。<br>
◆引入基于狄利克雷过程先验的中国餐馆过程关联模型，自动分配新旧路标概率，无需人工调整零假设权重。<br>
◆结合语义几何门控与CRP权重计算关联概率，以闭式更新语义高斯路标，构建高斯混合模型并提取主成分作为最大混合因子传给后端。<br>
◆当关联权重模糊时，引入由模糊性触发的alpha散度回火步骤以增强路标区分能力。<br>
◆设计解耦后端，将语义因子的位姿雅可比矩阵置零，使噪声检测能优化路标而不直接扰动轨迹。<br>
实验证明该方法在轨迹精度、语义建图质量及鲁棒性上均优于现有基线。</p></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03989">PixVOD: Pixel-Distributed Direct Visual Odometry and Depth Estimation</a><p>PixVOD 提出了一种面向焦平面传感器-处理器(focal-plane sensor-processors)的全并行视觉里程计与深度估计方法,将传统集中式的视觉计算下沉到每个像素内部完成,从而减少传感器原始数据的冗余传输,并为上层视觉任务提供更高层次的语义信号。该方法基于高斯置信传播(GBP)使各像素处理单元通过局部消息交换达成对相机运动的共识,并结合逐像素光度观测与表面法向先验推断深度。为保证优化过程中的几何稳定性,作者引入了一种类关键帧的锚定机制以调节有效基线长度,使运动与深度更新保持一致性。在真实数据集上的实验验证了该像素级分布式里程计与深度估计方案在传感器端的可行性。<br>
◆ 首次提出在焦平面传感器-处理器上完全像素级并行执行直接视觉里程计与深度估计的框架。<br>
◆ 利用高斯置信传播(GBP)实现像素间的局部消息传递,从分布式光度观测中协同求解相机运动并达成共识。<br>
◆ 将每像素光度观测与表面法向先验结合,实现稠密的逐像素深度推断。<br>
◆ 设计了类关键帧的锚定机制,有效调节帧间基线,提升分布式优化中的几何稳定性与收敛一致性。<br>
◆ 在真实数据集上验证了片上像素分布式里程计与深度估计的可行性,为新型智能视觉传感器提供了算法范式。</p></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01605">Embedding Semantic Risk into Distance Fields and CBFs for Online Monocular Safe Control</a><p>本文提出一种在线单目感知至控制框架，将语义风险嵌入基于控制障碍函数的安全导航距离场中，克服了现有方法未在空间表征中编码风险的局限。<br>
◆提出将语义信息直接嵌入欧几里得符号距离场，在控制优化前编码风险，使高风险物体在安全场中扩展更大的空间影响，且不损失运行时查询效率。<br>
◆结合基础模型SLAM前端与逐帧语义分割，从单目RGB视频在线重建并融合密集的三维几何语义表征。<br>
◆在距离场计算前对安全相关区域施加类别相关的膨胀，并通过类别相关增益进一步调节CBF控制器的响应。<br>
仿真与硬件实验验证了该框架能在10至20赫兹下在线运行，并在遥操作与自主导航中实现语义感知的安全行为。</p></td></tr>
<tr><td>2026.05.31</td><td><a href="https://arxiv.org/pdf/2606.00936">One Channel to Rule Them All: Rethinking Input Representation for Visual Place Recognition</a><p>本文挑战了视觉地点识别中必须依赖RGB输入的固有假设，系统性地探究了色彩信息在真实世界外观变化下的实际作用。<br>
◆发现灰度图像在一般条件下性能与RGB持平，在严重外观变化下因避免了色彩干扰而优于RGB，颜色仅在具备持久区分度线索时才有增益。<br>
◆验证了全灰度训练的模型能取得更高的Recall@1，且参数量减少60%的轻量级灰度变体即可超越较重的RGB模型。<br>
◆证明了灰度输入在节省存储空间、降低带宽消耗以及适配资源受限系统方面具有显著的实际优势。<br>
研究最终得出结论，对于面临光照和季节等剧烈变化的VPR任务，色彩贡献极小，单通道灰度足以实现可靠的地点识别。</p></td></tr>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00825">SuperMemory-VQA: An Egocentric Visual Question-Answering Benchmark for Long-Horizon Memory</a><p>本文提出了SuperMemory-VQA，一个针对长期自我中心记忆任务的视觉问答数据集，旨在弥补现有数据集仅关注短视频理解而忽视真实人类记忆需求的不足。<br>
◆构建了包含52.9小时多模态数据及4853对人工验证问答的大规模基准，全面涵盖物体位置、意图回忆及时间线重建等六类真实记忆需求。<br>
◆创新性地引入带有明确无法回答选项的多项选择题格式，以严格测试模型在证据不足时的抗幻觉鲁棒性。<br>
◆通过对前沿大模型和智能体框架的基准测试，揭示了现有系统在真实记忆任务上的不可靠性，指明需开发仅在证据充分时才作答的接地架构。<br>
参与者调查进一步验证了该基准问题设计的现实性与实用性。</p></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2606.00307">ScaRF-SLAM: Scale-Consistent Reconstruction with Feed-Forward Models and Classical Visual SLAM</a><p>本文提出ScaRF-SLAM,一种将经典基于特征的视觉SLAM与几何基础模型(GFM)解耦融合的框架,旨在解决直接使用GFM预测进行位姿跟踪时因模型不确定性导致的精度问题。该方法利用经典SLAM实现鲁棒低延迟的位姿跟踪,而将GFM专门用于稠密建图,从而避免GFM预测误差传播到位姿估计中,同时对重建施加几何约束。系统通过多关键帧构建子图,采用轻量级的帧与子图尺度优化保证尺度一致性,并支持在线更新以反映SLAM轨迹的修正。实验表明,该方法在建筑尺度数据集上每10米误差约2厘米,在大规模户外场景中每30米误差约10厘米,重建精度较现有方法提升10%-20%。<br>
核心创新点如下:<br>
◆ 提出跟踪与建图解耦的架构,经典特征SLAM负责位姿估计,GFM专注稠密重建,避免GFM预测误差对位姿的负面影响。<br>
◆ 设计基于帧和子图的轻量级尺度优化机制,解决GFM预测中跨帧深度尺度不一致的问题,保证全局几何一致性。<br>
◆ 采用基于投影的子图内点云融合,并支持在线更新子图以同步SLAM轨迹的回环修正,实现可扩展的稠密重建。<br>
◆ 构建了一个富含回环、建筑级室内数据集,提供精确传感器轨迹与LiDAR真值,为稠密SLAM评测提供新基准。<br>
◆ 在建筑级与大规模室外场景中均验证了优越的轨迹精度和重建精度,展现出良好的可扩展性与实用性。</p></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2606.00248">Geodesic Flow Matching for Denoising High-Dimensional Structured Representations</a> · <a href="https://github.com/kremHabashy/CleanupSSP">代码</a><p>本文针对空间语义指针在连续环面流形上的去噪问题，指出标准流匹配方法基于欧几里得几何假设会导致线性插值破坏流形结构，进而损害解码所需的相位和幅度信息。<br>
◆提出测地线流匹配方法，将黎曼传输动力学引入去噪过程，严格将去噪流约束在SSP环面流形上。<br>
◆设计了流形感知的信号清理机制，有效避免了传统欧式插值对高维分布式表征内部结构的破坏。<br>
该方法在脉冲神经SLAM系统中得到验证，证明其能够通过流形清理稳定路径积分以抵抗漂移。<br>
实验表明，与竞争基线相比，该方法使跟踪误差降低了百分之七十二，同时神经效率提升了百分之四十。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30617">Exploiting Chordal Sparsity for Globally Optimal Estimation with Factor Graphs</a> · <a href="https://github.com/borglab/gtsam">代码</a><p>该论文针对机器人状态估计中因子图局部求解器易陷入局部最优，而现有凸松弛技术构建复杂且计算成本高的问题提出了新方法。<br>
◆在GTSAM框架内创建了一种新流程，能够针对包含常见因子和变量类型的任意因子图，自动构建凸半定规划松弛问题。<br>
◆利用GTSAM原生的贝叶斯树构造来分解半定规划问题，通过挖掘弦稀疏性显著提升了求解器的计算速度。<br>
论文通过三维位姿图SLAM和二维定位两个案例研究，验证了该全局估计器相较于标准局部求解器在扩展性上的优势。<br>
相关软件框架已在GitHub开源。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30488">CoMo3R-SLAM: Collaborative Monocular Dense SLAM with Learned 3D Reconstruction Priors for Outdoor Multi-Agent Systems</a><p>论文提出CoMo3R-SLAM，这是首个针对室外多智能体系统的协作单目密集RGB SLAM系统，解决了传统方法依赖深度传感器以及室外单目SLAM面临尺度歧义与数据关联不可靠的难题。<br>
◆引入学习到的前馈三维重建先验，设计了先验引导的前端，实现单目相机的实时跟踪与局部密集融合。<br>
◆提出基于协调器的密集点图匹配机制，实现了跨智能体的鲁棒验证与闭式Sim(3)规范同步。<br>
◆采用GPU加速的全局光束法平差并结合段级深度优化，从而生成全局一致的度量地图。<br>
该系统无需深度传感器与参数化内参，仅依赖单目RGB即可输出鲁棒约束，在多数据集上精度超越或媲美最先进的RGB-D方法，且能以8FPS实现在线运行。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28172">Provably Guaranteed Polytopic Uncertainty Quantification for SLAM</a> · <a href="https://github.com/LIAS-CUHKSZ/Polytopic-SLAM-Uncertainty-Quantification">代码</a><p>本文提出了针对3D-3D基于地标的SLAM的可证明保证的不确定性量化算法，解决了现有方法缺乏形式化保证或仅关注位姿估计的局限。该算法包含前向UQ、后向UQ和位姿复合三个模块，能生成经过认证的不确定性集合。<br>
◆提供确定性保证机制，当输入边界确定时，输出集合可证明包含真实的位姿和地标。<br>
◆采用多面体表示不确定性集合，实现了计算可处理性以及对位姿不确定性的统一处理。<br>
◆结合保形预测技术从数据中校准测量不确定性，在保持规定概率的同时显著提升了算法的实用性。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28048">SAFEVPR: Patch-Based Conformal Verification for Safe Cross-Condition Sequence Visual Place Recognition</a> · <a href="https://github.com/Hasar12139/SafeVPR">代码</a><p>本文提出了SAFEVPR，一种用于跨条件序列视觉位置识别的非训练式验证与校准流水线，解决了传统保形预测在跨条件部署下因可交换性被破坏而失效的问题。<br>
◆采用基于冻结DINOv2 ViT特征的互近邻图像块匹配分数，替代标准骨干网络的余弦相似度。<br>
◆采用Mondrian保形Learn-Then-Test校准替代平坦校准，在不同分数区间拟合独立的Bonferroni校正阈值。<br>
该方法在23个跨条件实验设置中均实现经验有效，目标错误发现率为0.10时平均FDR仅0.014且真阳性率达0.75。<br>
研究表明仅靠高区分度不足以保证保形有效性，且本方法能在无纹理重复场景中安全放弃不可靠匹配。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.27952">Con-DSO: Learning Short-Horizon Consistency Priors for RGB-D Direct Sparse Odometry</a><p>针对RGB-D直接法视觉里程计在动态物体、遮挡和光照变化等复杂环境下因一致性假设失效导致性能下降的问题，本文提出了Con-DSO框架。<br>
◆提出一致性感知的里程计框架，通过时间相邻的RGB-D帧对预测稠密的光度与深度几何一致性不确定性，将一致性破坏表征为像素级不确定性。<br>
◆利用光流引导的光度误差和投影深度一致性误差训练网络，并将成对不确定性预测转换为基于关键帧追踪的宿主端质量先验。<br>
◆在位姿估计阶段通过质量感知的支撑像素选择和解耦的光度几何加权来应用该先验，实现对不可靠观测的连续衰减而非硬性拒绝或阈值门控。<br>
实验表明该方法在五个公开基准上显著超越基线，在多个数据集上绝对轨迹误差降低了20%至80%。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.19257">PRISM-SLAM: Probabilistic Ray-Grounded Inference for Scale-aware Metric SLAM</a> · <a href="https://prismslam-cmd.github.io/prismslam_pr/">代码</a><p>针对单目SLAM的尺度模糊与动态环境跟踪失败问题，本文提出PRISM-SLAM框架，通过将视觉基础模型先验严谨集成到贝叶斯因子图中，实现了尺度感知且度量一致的实时定位与建图。<br>
◆引入普吕克光线距离因子，在全局度量坐标系中锚定单目观测，使度量尺度具备Fisher可辨识性，从数学上根本解决了尺度漂移问题。<br>
◆提出动态场景不确定性门控机制，利用时间深度一致性推导认知不确定性代理，通过概率软门控降低动态干扰物权重，避免了传统语义分割的高昂计算开销。<br>
系统采用多进程架构异步处理基础模型推理与几何跟踪，仅依赖RGB输入即可实现30帧每秒的实时度量输出。<br>
实验表明其度量绝对轨迹误差几乎等同于无尺度对齐误差，无需任何事后尺度校正即可生成可直接部署的度量轨迹。</p></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.27644">Trinity: Unifying Class-Agnostic Terrain and Semantic Segmentation for Unstructured Outdoor Environments by Leveraging Synthetic Data</a><p>该论文的核心贡献在于提出了Trinity，一种基于Transformer架构的统一网络，能够同时进行类别特定的语义分割和类无关的地形分割。地形分割仅依赖视觉外观，无需预定义语义标签或机器人特定的可通过性分数，从而学习到机器人无关的视觉地形先验，便于迁移至不同的下游任务。为支撑大规模训练，论文扩展了OAISYS模拟器并引入合成数据集RUGDSynth，同时构建了真实场景数据集EXTerra，包含类特定和类无关两种标注。实验验证了联合分割方法在复杂户外环境中的可行性。<br>
◆ 首次提出在单一网络内联合执行类特定语义分割与类无关地形分割，打破传统方法对机器人依赖或预定义类别的限制。<br>
◆ 学习机器人无关的视觉地形先验，可灵活结合机器人自身经验用于可通过性估计、视觉里程计等任务，提升跨平台迁移能力。<br>
◆ 构建了大规模合成数据集RUGDSynth和真实数据集EXTerra，填补了类无关地形标注数据的空白，并开源代码与数据集以促进研究。</p></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26915">Gaussian Process-Based Extended Object Estimation for 6G ISAC at Millimeter-Wave Frequencies</a><p>本文提出了一种基于高斯过程的扩展目标估计方法，用于6G毫米波通感一体化场景。<br>
◆突破了传统点散射体假设的限制，利用高斯过程实现了对扩展目标的更优估计。<br>
◆结合符合5G新空口标准的双基地感知实际测量平台，验证了该方法在毫米波频段的实用性。<br>
◆证明了通信网络能力增强与双基地感知及高斯过程估计相结合，可有效提升未来无线系统的环境感知能力。<br>
研究结果表明，高斯过程在毫米波建图和同步定位与建图场景中均能有效完成扩展目标估计。</p></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25646">G-DRAGON: Geospatial Reasoning and Dynamic Planning for Retrieval-Augmented Outdoor Navigation</a><p>本文提出了G-DRAGON框架，这是一种用于户外开放世界导航的检索增强系统，有效解决了长距离全局规划与精细最后一公里探索的双重挑战。<br>
◆提出了基于轻量级大语言模型的生成式检索方法，将自然语言指令映射到本地OSM实体，避免了云端大模型的事实幻觉并生成准确的全局坐标。<br>
◆设计了高级规划模块，成功将全局拓扑路线与SLAM系统桥接，把地理空间路径点投影到机器人的可导航坐标系中。<br>
◆针对最后一公里探索，结合前沿探索与开放集语义体素建图技术，实现了对开放词汇目标的精准定位。<br>
实验证明该框架在仿真中超越了现有基线，并在真实世界无人地面车辆上成功完成了长达500米的行人搜索任务。</p></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25239">FusionCore: A 23-State Unscented Kalman Filter for IMU, Wheel Encoder, GPS, and Visual SLAM Fusion in ROS 2</a> · <a href="https://github.com/manankharwar/fusioncore">代码</a><p>本文提出了FusionCore，这是一个开源的ROS 2传感器融合包，利用23状态无迹卡尔曼滤波器将IMU、轮式编码器、GPS和视觉SLAM位姿融合为100Hz的单一里程计流。</p></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25051">A Decentralized LiDAR-SLAM System with Certifiably Optimal Pose Graph Optimization</a><p>本文提出首个集成可证明最优位姿图优化后端的去中心化多机器人LiDAR-SLAM系统，旨在解决现有方法在大规模或退化环境中全局一致性差的难题。<br>
◆首次将可证明最优的PGO后端集成于去中心化LiDAR-SLAM中，克服了传统局部搜索易陷入次优解和长期不一致的缺陷。<br>
◆创新性地采用黎曼块坐标下降算法，确保了全局一致的轨迹估计。<br>
◆系统无需依赖精确的初始猜测即可实现优化，显著增强了在复杂场景下的鲁棒性。<br>
实验表明，该系统轨迹均方根误差相比现有最先进的DiSCo-SLAM大幅降低了48.9%。</p></td></tr>
<tr><td>2026.05.23</td><td><a href="https://arxiv.org/pdf/2605.24604">LC-Flow: Learning Local Continuous Optical Flow and Confidence from events</a><p>LC-Flow是首个纯粹基于局部事件的时间连续学习型光流估计器，解决了现有方法无法充分利用事件时间连续性的问题。它在局部方法中表现最优，其聚合方法更在MVSEC数据集上超越了繁重的帧法网络，确立了新的整体最优性能。<br>
◆提出连续局部循环网络，维持空间网格的持久隐藏状态以逐步积累时间上下文，可在任意时间戳输出稀疏局部光流，克服了固定累积窗口与无状态从头计算的缺陷。<br>
◆联合学习置信度分数，量化局部预测的可靠性，显式处理了事件稀疏性与孔径问题带来的内在模糊性。<br>
◆赋予置信度双重作用，既过滤不可靠估计以服务下游视觉里程计等任务，又为多尺度聚合提供权重，将稀疏局部光流重建为全局一致光流。</p></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22890">Extending Deep Event Visual Odometry with Sparse Point-Cloud Export</a><p>本文在深度事件视觉里程计DEVO的基础上，提出了一种稀疏点云导出管线。该系统在不改变原有视觉里程计性能的前提下，成功实现了稀疏几何场景的输出。<br>
◆提出一种无侵入式的稀疏点云导出管线，通过提取DEVO内部已估算的3D结构并将其转换为显式点云，实现了点云的可视化与后续处理，且无需修改核心里程计公式。<br>
◆构建了一套完整的数据导出实用工作流，涵盖数据导出、格式转换及点云清理功能，增强了系统的工程可用性。<br>
实验表明，导出的稀疏点云与EMVS重建结果局部一致且在5厘米阈值下具有高精度，但也揭示了其在点云密度、完整性及抗累积噪声方面的局限。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.20917">SubTGraph: Large-Scale Subterranean Environment Synthesis with Controllable Topological Variability for Robotic Autonomy Validation</a> · <a href="https://github.com/LTU-RAI/SubTGraph.git">代码</a><p>本文针对地下环境机器人研究缺乏大规模仿真基准的问题，提出了SubTGraph框架。<br>
◆该框架能够根据用户对拓扑、维度和纹理等参数的设定，快速合成具有高变异性的多层地下环境。<br>
◆该方法创新地从结构约束构建成本矩阵，引导Dijkstra算法结合DARPA拓扑贴片进行程序化生成。<br>
研究通过语义分割、多智能体路径规划和LIO SLAM三个案例，验证了该框架对机器人自主系统各层严格评估的有效性。<br>
最后，作者开源了世界创建代码库及包含150个高变异地下环境的数据库。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19797">Depth2Pose: A Pose-Based Benchmark for Monocular Depth Estimation without Ground-Truth Depth</a> · <a href="https://kocurvik.github.io/depth2pose">代码</a><p>本文针对单目深度估计传统评估指标无法反映下游几何任务实用性的问题，提出了Depth2Pose评估框架。<br>
◆提出以相对相机位姿估计精度作为任务驱动的代理指标，结合深度预测与特征对应关系评估深度质量，取代了传统全局深度误差指标。<br>
◆该框架仅需通过运动恢复结构等方法获取相机位姿，免去了昂贵且难以获取的密集真实深度图，使其适用于大尺度或严重遮挡等复杂场景。<br>
◆构建了包含分布外挑战性场景的D2P数据集，揭示了在现有基准上表现优异的方法难以泛化到该更具挑战性的数据集上。<br>
研究还提供了简单且可扩展的评估框架，并开源了代码与数据集，为深度估计的下游实用性评估建立了新标准。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19701">Multi-Session Ground Texture SLAM in Low-Dynamic Environments</a><p>本文针对现有地面纹理SLAM系统尚未应用于多会话低动态变化环境的问题，研究了三种技术对轨迹估计精度的影响。研究发现，使用库尔巴克-莱布勒散度作为相似度评分和影响回环闭合置信度的偏差取得了最大成功。该工作的核心创新点如下：<br>
◆首次将库尔巴克-莱布勒散度引入多会话低动态地面纹理SLAM中，全面分析了多种方法，并深入探索了该散度作为相似度评分与回环置信度偏差以提升轨迹估计精度的机制。<br>
◆发布了一个全新的多会话地面纹理数据集，包含会话间地面发生变化的图像以及用于评估的高精度位姿信息，为机器人社区提供了宝贵的评估基准。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19556">EpiDiffVO: Geometry-Aware Epipolar Diffusion for Robust Visual Odometry</a><p>针对现有学习型视觉里程计依赖稠密匹配导致冗余且几何可解释性差的问题，本文提出了一种基于几何感知对极扩散的稀疏匹配框架。<br>
◆引入对极扩散过程，通过建模对应点不确定性将关键点细化至对极一致性，以解决残差噪声与未对齐问题。<br>
◆提出Steiner图表示法，将细化后的对应点与深度线索结合，利用图神经网络学习并筛选出信息量大的紧凑对应点子集。<br>
筛选出的子集被输入可微奇异值分解求解器，实现端到端的相对位姿估计。<br>
实验表明，该方法在减少匹配冗余的同时，能在具有挑战性的基线下保持鲁棒的位姿估计。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19213">Smartphone-based Circular Plot Sampling for Forest Inventory</a><p>本文提出了一种基于智能手机的轻量级圆形样地森林清查方法，解决了传统方法成本高或劳动强度大的问题。<br>
◆提出仅需消费级手机与便携支架，通过单次穿行视频即可完成样地树木测量的轻量级流程。<br>
◆创新性地将单目深度估计和树木实例分割与SLAM框架结合，联合优化相机轨迹与深度。<br>
◆通过融合SLAM位姿和分割深度图恢复树木位置及胸径，并利用校准参考长度锚定绝对真实尺度。<br>
实验表明，该方法在人工林和天然林的胸径测量平均绝对误差分别为1.51厘米和2.30厘米，且跨视频测量一致性强。<br>
该系统实现了与传统方法相当的精度，但大幅降低了设备成本与操作复杂性，使专业和非专业用户均能广泛使用。</p></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2605.18385">Towards Ubiquitous Mapping and Localization for Dynamic Indoor Environments</a><p>该论文提出了UbiSLAM系统，旨在解决动态室内环境下的实时建图与定位问题。<br>
◆采用部署固定RGB-D摄像机网络的方法，摆脱了对移动单元传感器的依赖，克服了传统SLAM对环境变化敏感的局限。<br>
◆构建并持续更新集中式全局地图，为机器人提供准确的实时全局视图，从而提升导航精度、减少碰撞并优化人机交互。<br>
◆将计算负载从机器人转移至固定网络，使低复杂度机器人平台也能高效运行，显著增强了系统的整体鲁棒性。<br>
针对空间覆盖盲区挑战，论文探讨了整合机器人数据、自动校验相机布局及增强通信协议等潜在解决方案。<br>
这些工作为实现泛在化的室内建图与定位提供了全新范式。</p></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2605.16981">Rethinking the State Update Gate for Long-Sequence Recurrent 3D Reconstruction</a><p>本文揭示了长序列循环三维重建中现有逐令牌状态更新门存在幅值受限且随帧不变的结构瓶颈，导致有效记忆范围极短并引发长序列漂移。其根源在于现有方法仅在帧内逐令牌级别调节更新，忽略了每帧对状态贡献强度的帧级问题。<br>
◆提出一种标量帧级门控机制，通过内部特征的帧间变化推导出闭式解，相当于经典SLAM关键帧选择的连续松弛。<br>
◆该门控机制无需额外参数、训练或额外前向传播，在零训练成本下维持了严格的恒定内存预算。<br>
在长达4541帧的六项基准测试中，该方法将长序列位姿误差降低51%，视频深度误差降低12.8%，性能全面超越现有基线。</p></td></tr>
<tr><td>2026.05.15</td><td><a href="https://arxiv.org/pdf/2605.15496">LAPS: Improving Incremental LiDAR Mapping using Active Pooling and Sampling for Neural Distance Fields</a> · <a href="https://github.com/dongjae0107/LAPS">代码</a><p>本文提出LAPS框架，解决增量激光雷达建图中神经距离场在线优化易受灾难性遗忘影响的问题。现有方法采用被动缓冲区和均匀采样，导致内存浪费在冗余观测且对欠约束区域训练不足。<br>
◆基于可靠性的主动池化机制，在有限内存下优先保留可靠的历史样本以改进回放保留。<br>
◆基于不确定性的主动采样机制，引导优化过程聚焦于约束不足的区域以改进回放分配。<br>
实验表明，LAPS在保持几何精度的同时显著提升了重建完整性，在Oxford Spires数据集上其召回率和F1分数均大幅超越PIN-SLAM。</p></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13741">LEXI-SG: Monocular 3D Scene Graph Mapping with Room-Guided Feed-Forward Reconstruction</a> · <a href="https://ori-drs.github.io/lexisg-web/">代码</a><p>LEXI‑SG 首次实现仅使用单目RGB相机的开放式词汇三维场景图稠密映射。<br>
◆ 通过开放式词汇基础模型将场景先划分为房间，在完整观测到房间后才进行前馈重建，避免了滑动窗口导致的比例不一致。<br>
◆ 提出基于房间的因子图框架，在全局对齐房间重建的同时保持局部地图一致并自然约束语义层次结构。<br>
◆ 在每个房间内部支持开放式词汇的物体分割与跟踪，实现细粒度目标层级的场景图。<br>
◆ 在 Habitat‑Matterport 3D 数据集和自采集的办公室序列上验证，显著提升轨迹估计和稠密重建质量，且在开放式词汇分割任务上表现具有竞争力。</p></td></tr>
<tr><td>2026.05.08</td><td><a href="https://arxiv.org/pdf/2605.07885">AERO-VIS: Asynchronous Event-based Real-time Onboard Visual-Inertial SLAM</a> · <a href="https://ethz-mrl.github.io/AERO-VIS">代码</a><p>◆ The robustness of event cameras to high dynamic range and motion blur holds the potential to improve visual odometry systems in challenging environments.<br>
◆ Although their high temporal resolution does not require synchronous processing, most event-based odometry methods still run at fixed rates, which simplifies system design but restricts latency and throughput.<br>
◆ In this work, we present AERO-VIS, a stereo event-inertial SLAM system with an integrated, data-driven, robust, and performance-optimized keypoint detector.</p></td></tr>
<tr><td>2026.05.06</td><td><a href="https://arxiv.org/pdf/2605.04806">Dr-PoGO: Direct Radar Pose-Graph Optimization</a> · <a href="https://github.com/utiasASRL/dr_pogo">代码</a><p>◆ This paper introduces Dr-PoGO, a method for Simultaneous Localization And Mapping (SLAM) using a 2D spinning radar.<br>
◆ Unlike cameras or lidars that require line-of-sight, millimetre-wave radars can `see&#x27; through dust, falling snow, rain, etc.<br>
◆ Accordingly, it is a great modality for robust perception regardless of the weather conditions.</p></td></tr>
</tbody>
</table>

</details>

[2026-12](#m-2026-12) · [2026-11](#m-2026-11) · [2026-10](#m-2026-10) · [2026-09](#m-2026-09) · [2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06) · [2026-05](#m-2026-05)

<h2 id="m-2026-12">2026-12 · 27 篇</h2>

[展开本月摘要 · 27 篇](./slam-旧检索/摘要.md#m-2026-12)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17096">Quantised GBP: Information Theoretic Compression For Multi-Robot Communication</a> · <a href="./slam-旧检索/摘要.md#p-2612.17096">摘要</a></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14392">SCALE: Correcting Scale Drift with Contamination-Agnostic Loop Closure in Geometric Foundation-Model SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2612.14392">摘要</a></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14377">MobileRUA: An Agent Framework for Household Mobile Manipulation</a> · <a href="./slam-旧检索/摘要.md#p-2612.14377">摘要</a></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.09386">EgoMax3D: Evidence-Guided Correction of High-Uncertainty Joints for Egocentric Full-Body 3D Reconstruction</a> · <a href="./slam-旧检索/摘要.md#p-2612.09386">摘要</a></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.14077">Tartan*: Scaling Multimodal Perception with 100h of Radar, Thermal, and Event Data</a> · <a href="./slam-旧检索/摘要.md#p-2612.14077">摘要</a></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13812">C-WARP: Confidence-Aware World-Action-Reward Prediction for Long-Range Visual Servoing on Nonholonomic Robots</a> · <a href="./slam-旧检索/摘要.md#p-2612.13812">摘要</a></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13533">AERIS-SLAM: Active-Emitter Robust Infrared Structural SLAM for Extreme Low-Light Scenes</a> · <a href="./slam-旧检索/摘要.md#p-2612.13533">摘要</a></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12714">Journey Dataset: Connecting Scenes and Motion Along a 400km Walk</a> · <a href="./slam-旧检索/摘要.md#p-2612.12714">摘要</a></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11968">The Lunar Underground eXplorer (LUX) Mission Concept</a> · <a href="./slam-旧检索/摘要.md#p-2612.11968">摘要</a></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11369">FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery</a> · <a href="https://github.com/AdaptiveMotorControlLab/FootAnchor">代码</a> · <a href="./slam-旧检索/摘要.md#p-2612.11369">摘要</a></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11255">RGB SLAM with Deep Flow Priors and Per-Pixel Planar Gaussian Representations</a> · <a href="https://machineperceptionlab.github.io/FlowPlanar-SLAM-Project">代码</a> · <a href="./slam-旧检索/摘要.md#p-2612.11255">摘要</a></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11133">TSDF Surface Verification in Stereo SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2612.11133">摘要</a></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.10819">ROLLER: Unlocking 3D SLAM for Underwater Robots with a Rotating Forward Looking Sonar</a> · <a href="./slam-旧检索/摘要.md#p-2612.10819">摘要</a></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.08298">Benchmarking Radio-Frequency Rendering with Large-Scale Multi-Band Real-World Measurements</a> · <a href="https://radio-atlas.github.io/benchmark/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2612.08298">摘要</a></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.06921">EventGS-SLAM: Event-Guided RGB-D Gaussian Splatting SLAM under Motion Blur and Low Illumination</a> · <a href="./slam-旧检索/摘要.md#p-2612.06921">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06509">OmniSVIn: Omnidirectional Underwater Visual-Inertial SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2612.06509">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06255">Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes</a> · <a href="./slam-旧检索/摘要.md#p-2612.06255">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05911">SLAM3R-V2: Globally Consistent Dense SLAM from Monocular RGB Videos</a> · <a href="https://github.com/PKU-VCL-3DV/SLAM3R-V2">代码</a> · <a href="./slam-旧检索/摘要.md#p-2612.05911">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.04854">CoKIO: Command-Conditioned Kinematic-Inertial Odometry with Visual Fusion for Quadruped Robots</a> · <a href="./slam-旧检索/摘要.md#p-2612.04854">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03881">WildFlow: Monocular Dynamic SLAM via Online Flow Residual Learning</a> · <a href="./slam-旧检索/摘要.md#p-2612.03881">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03749">GyroViBA: Gyroscope-Guided Correspondence and Differentiable Bundle Adjustment for Visual Odometry</a> · <a href="./slam-旧检索/摘要.md#p-2612.03749">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02807">RACE: Real-Time Adaptive Camera Calibration via Control Theory</a> · <a href="./slam-旧检索/摘要.md#p-2612.02807">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01853">Metrically Biased, Visually Consistent: The Error Structure of Depth-Lifted Dynamic Points in Monocular-Inertial SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2612.01853">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01506">Invariant EKF Based Active SLAM for 3D Exploration with Frontier-Guided Uncertainty-Aware Action Selection</a> · <a href="./slam-旧检索/摘要.md#p-2612.01506">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01495">PhysMap: Online Gaussian Splatting Mapping of Physical Parameters for Interactive Scenes</a> · <a href="https://github.com/Lab-of-AI-and-Robotics/PhysMap">代码</a> · <a href="./slam-旧检索/摘要.md#p-2612.01495">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01307">Anchorless Robot SLAM with UWB Radar: Per-Reflection AoA and Metric Loop Closure</a> · <a href="./slam-旧检索/摘要.md#p-2612.01307">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.00754">WorldClave: Extending Enclave Boundaries to Devices for Trusted Robotic Workloads</a> · <a href="./slam-旧检索/摘要.md#p-2612.00754">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-11">2026-11 · 56 篇</h2>

[展开本月摘要 · 56 篇](./slam-旧检索/摘要.md#m-2026-11)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2612.00050">KV-SLAM: Real-Time SLAM via Flexible KV Caching</a> · <a href="./slam-旧检索/摘要.md#p-2612.00050">摘要</a></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38779">5th Workshop on Maritime Computer Vision (MaCVi): Challenge Overview</a> · <a href="./slam-旧检索/摘要.md#p-2611.38779">摘要</a></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38662">Double-Bounce Multi-Type Landmarks Batch Radio SLAM via MCMC and Graph-Based Optimization</a> · <a href="./slam-旧检索/摘要.md#p-2611.38662">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.38137">SDF-BA: Geometric Bundle Adjustment in Signed Distance Fields for LiDAR SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2611.38137">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37888">Localization Is Sufficient for GPS-Denied Aerial Navigation</a> · <a href="./slam-旧检索/摘要.md#p-2611.37888">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37444">Geometry-Aware Keyframe Selection for Efficient Gaussian Splatting SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2611.37444">摘要</a></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36203">StereoHand: Geometry-Aware Hand Motion Reconstruction from Egocentric Stereo Videos</a> · <a href="./slam-旧检索/摘要.md#p-2611.36203">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.35174">$S^3$: Semantic Scale Synthesis for Training-Free Metric Depth from Complementary Foundation Models in Monocular 3DGS SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2611.35174">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34549">CADENCE: Sensor-GroundedWorld-Consistent Gaussian SLAM for Collaborative Mobile Reconstruction</a> · <a href="./slam-旧检索/摘要.md#p-2611.34549">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34046">End-to-End Image-Goal Navigation for Agile Quadrotors via Recurrent State Distillation</a> · <a href="./slam-旧检索/摘要.md#p-2611.34046">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.32335">GOLD-SLAM: Gaussian-splatting Omnidirectional LiDAR-Depth SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2611.32335">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32816">SpatialArena: Where Do Geometric Foundation Models Stand?</a> · <a href="./slam-旧检索/摘要.md#p-2611.32816">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32718">Seeing to Drive on a Single Board: Attention-Free Depth for Onboard Robot Navigation</a> · <a href="https://github.com/itaim18/DANIEL">代码</a> · <a href="./slam-旧检索/摘要.md#p-2611.32718">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32523">AirLeg: A Robust and Accurate Self-Supervised Visual-Inertial-Leg SLAM System</a> · <a href="./slam-旧检索/摘要.md#p-2611.32523">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32475">ROVO: Robust Rotation-Only Visual Odometry for UAVs at Low and Moderate Altitudes</a> · <a href="https://github.com/sssxxxkkkk/ROVO">代码</a> · <a href="./slam-旧检索/摘要.md#p-2611.32475">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32025">View Management with Gaussian Placement and Opacity Regularization for Online 3DGS</a> · <a href="./slam-旧检索/摘要.md#p-2611.32025">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30184">OmniSLAM: Evidence-Authorized Revision of Persistent Object Maps</a> · <a href="./slam-旧检索/摘要.md#p-2611.30184">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30173">Confidently Lost: Silent Failure and Edge Deployment of Dense Visual SLAM under Photon Starvation</a> · <a href="./slam-旧检索/摘要.md#p-2611.30173">摘要</a></td></tr>
<tr><td>2026.11.22</td><td><a href="https://arxiv.org/pdf/2611.29614">GravHMR: Coupling SLAM and Human Mesh Recovery in a Shared Gravity Frame</a> · <a href="./slam-旧检索/摘要.md#p-2611.29614">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27817">BRINA: Bottom-Referenced Inertial Navigation with AKAZE, a Sonar SLAM for Autonomous Marine Vehicles</a> · <a href="./slam-旧检索/摘要.md#p-2611.27817">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27101">EgoSurgHands: An Egocentric 3D Hand Pose Dataset &amp; Benchmark for Open Surgery Training</a> · <a href="./slam-旧检索/摘要.md#p-2611.27101">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.26916">RoboCap-10k: A Metrically Accurate Egocentric Dataset for Robot Learning</a> · <a href="./slam-旧检索/摘要.md#p-2611.26916">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25445">Stereo Visual Odometry with In-the-Loop Geometric Feed-Forward Models Towards Dense Metric Mapping</a> · <a href="./slam-旧检索/摘要.md#p-2611.25445">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.25279">Accord: Universal Online Metric Localization and Dense Mapping from one Camera and an IMU</a> · <a href="./slam-旧检索/摘要.md#p-2611.25279">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24721">Induction Head Origins of SLAM-ASR Speech Recognition Models</a> · <a href="./slam-旧检索/摘要.md#p-2611.24721">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24310">Proprioceptive Simultaneous Base and Terrain Elevation Estimation for Legged Robot Locomotion</a> · <a href="./slam-旧检索/摘要.md#p-2611.24310">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23935">Facet-SLAM: Real-Time Triangle Splatting SLAM</a> · <a href="https://github.com/edward62740/Facet-SLAM">代码</a> · <a href="./slam-旧检索/摘要.md#p-2611.23935">摘要</a></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23120">Pressure Drop: Gravity Vector Estimation from a Distributed Barometric Pressure Sensor Array</a> · <a href="./slam-旧检索/摘要.md#p-2611.23120">摘要</a></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22852">Technical Report of Mobile Manipulator Robot for Industrial Environments</a> · <a href="./slam-旧检索/摘要.md#p-2611.22852">摘要</a></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22235">CoSphere-SLAM: Multi-Agent Panoramic Gaussian Splatting SLAM with Spherical Loop Closure</a> · <a href="./slam-旧检索/摘要.md#p-2611.22235">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.21143">WinDEX: Metric 3D Hand Motion Reconstruction in the Wild for Dexterous Teleoperation and Policy Learning</a> · <a href="https://fruitrabbit.github.io/WinDEX/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2611.21143">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20925">Improving Radio SLAM via Information Sharing: Collaborative Performance Bounds</a> · <a href="./slam-旧检索/摘要.md#p-2611.20925">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20570">OrthoMark: Place Recognition with Point-Anchored Orthographic Height Mark</a> · <a href="./slam-旧检索/摘要.md#p-2611.20570">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20568">sqrtVINS-Based 360 Visual-Inertial SLAM Systems: Hilti-Trimble SLAM Challenge 2026 Entry</a> · <a href="./slam-旧检索/摘要.md#p-2611.20568">摘要</a></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2611.19095">DEFDVO: Deformable Deep Visual Odometry for Equirectangular Images</a> · <a href="https://github.com/BurakSevsay/DEFDVO">代码</a> · <a href="./slam-旧检索/摘要.md#p-2611.19095">摘要</a></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16472">RGB-D SLAM on the Edge: Benchmarking and Profiling RTAB-Map and ORB-SLAM3 on the Raspberry Pi 5</a> · <a href="./slam-旧检索/摘要.md#p-2611.16472">摘要</a></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.12038">DPGS-SLAM: Diffusion-Prior and Provenance-Aware Monocular Gaussian Splatting SLAM for Dynamic Visual Sensing</a> · <a href="./slam-旧检索/摘要.md#p-2611.12038">摘要</a></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.15429">IncR-3DSGG: Incremental Posed RGB Image Based 3D Scene Graph Generation via Privileged Depth Supervision</a> · <a href="./slam-旧检索/摘要.md#p-2611.15429">摘要</a></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.14250">CFAR Detection on Non-Coherently Integrated Angular Maps for mmWave Radio SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2611.14250">摘要</a></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.12452">V3DSAM: Semantic-Geometric Loop Verification and Geometry-Anchored Persistent Instance Mapping for Feed-Forward Dense SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2611.12452">摘要</a></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11934">Scale-Consistent Monocular Fisheye Visual Odometry via Spherical Bundle Adjustment-Guided Unsupervised Depth Learning</a> · <a href="./slam-旧检索/摘要.md#p-2611.11934">摘要</a></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11845">Prop-WRF: Proposal-Guided Wireless Radiance Field for Scalable Multi-Frequency Outdoor Channel Frequency Response Prediction</a> · <a href="./slam-旧检索/摘要.md#p-2611.11845">摘要</a></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11825">ACROSSVAM3.0: Resource-Bounded 4D Scene Construction and Adaptive Surface Association</a> · <a href="./slam-旧检索/摘要.md#p-2611.11825">摘要</a></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.08100">An Integrated Open-Source Stack for Vision-Based Autonomous Navigation of Wheeled Rovers</a> · <a href="./slam-旧检索/摘要.md#p-2611.08100">摘要</a></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11169">Map2SLAM: From Streaming Map Prediction to Real-Time SLAM</a> · <a href="https://robbyant-research.github.io/Map2SLAM/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2611.11169">摘要</a></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.12949">Maze Runner: Autonomous Maze Navigation with Line-Based Localization and Control Barrier Functions</a> · <a href="./slam-旧检索/摘要.md#p-2611.12949">摘要</a></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.10239">DASH-SLAM: Calibration-Free Metric Monocular SLAM via Depth Scale Propagation</a> · <a href="./slam-旧检索/摘要.md#p-2611.10239">摘要</a></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.00482">A Straight Line Is Not a Camera Pose: Auditing Short-Clip Pose Benchmarks</a> · <a href="./slam-旧检索/摘要.md#p-2611.00482">摘要</a></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06308">Scale Anchoring via Implicit Semantics and Sequence-Consistent Loop Closure for VGGT-Based SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2611.06308">摘要</a></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04397">Auditing Targetless Camera-LiDAR Extrinsic Correction before Recursive Use</a> · <a href="./slam-旧检索/摘要.md#p-2611.04397">摘要</a></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04358">EndoS3:Endoscopic Semantic Splatting SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2611.04358">摘要</a></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03932">CoReMatch: Recurrent Continuous Coordinate Refinement for Real-Time Robotic Feature Matching</a> · <a href="./slam-旧检索/摘要.md#p-2611.03932">摘要</a></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.02051">UniGS-SLAM: Monocular Gaussian SLAM with Enhanced Geometry and Open-Vocabulary Semantics</a> · <a href="https://3dagentworld.github.io/UniGS-SLAM/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2611.02051">摘要</a></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.01937">Spade-SLAM: Sparse Correspondence Anchors for Dense Self-Supervised Visual SLAM</a> · <a href="https://github.com/JulianPSchmitt/Spade-SLAM">代码</a> · <a href="./slam-旧检索/摘要.md#p-2611.01937">摘要</a></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.01543">GSExplorer: Interactive World Generation with a Persistent 3D Gaussian World State</a> · <a href="./slam-旧检索/摘要.md#p-2611.01543">摘要</a></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.01491">Spectral-Convolutional Factorized Transformer for Joint Multipath Parameter Estimation: Applications to mmWave Positioning and Radio SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2611.01491">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-10">2026-10 · 56 篇</h2>

[展开本月摘要 · 56 篇](./slam-旧检索/摘要.md#m-2026-10)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41768">Visual-Inertial RGB-D SLAM with Encoders for a Differential Wheeled Robot</a> · <a href="./slam-旧检索/摘要.md#p-2610.41768">摘要</a></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41602">DrawSplat: Atlanta World-Guided Implicit Gaussian SLAM for Indoor Reconstruction</a> · <a href="./slam-旧检索/摘要.md#p-2610.41602">摘要</a></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.41065">Stochastic Linesearch Methods for Stochastic Variational Inequality Problems: Parameter-Free Schemes and Non-Monotone Variants</a> · <a href="./slam-旧检索/摘要.md#p-2610.41065">摘要</a></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38141">SKiD-SLAM: Resource-Aware Distributed Multi-Robot LiDAR SLAM for Planetary Missions with Field Deployments at Analog Sites</a> · <a href="https://sparolab.github.io/research/skid_slam/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.38141">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37947">A Stochastic LineseArch Method (SLAM) for Minimizing Expectation Residuals: Weakening Boundedness of Gradient</a> · <a href="./slam-旧检索/摘要.md#p-2610.37947">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37111">RAVEN: A Unified Active SLAM System for Rapid Autonomous Visual Exploration with Aerial Robots under Localization Uncertainty</a> · <a href="./slam-旧检索/摘要.md#p-2610.37111">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36876">HoloRecon: Incremental Reconstruction of Long-Range Panoramas with Global Consistency</a> · <a href="https://zhuoxiaoli.github.io/HoloRecon_page/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.36876">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36853">LingGS: Decoupling Feed-Forward Geometry Prediction from Camera Tracking for High-Fidelity Gaussian SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2610.36853">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36454">SVIn+: Multi-Modal Framework for Robust Underwater State Estimation using 3D Sonar, Visual-Inertial, Water-Pressure, and DVL</a> · <a href="https://cmburgul.github.io/projects/svin+/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.36454">摘要</a></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.36312">SG^2SLAM: Spatial Geometry-Informed 3D Gaussian Splatting SLAM for Monocular Outdoor Navigation</a> · <a href="./slam-旧检索/摘要.md#p-2610.36312">摘要</a></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35642">VPR-Space: A Benchmark for Visual Place Recognition in Space Analog Domains</a> · <a href="https://github.com/rfechner/VPR-Space}$">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.35642">摘要</a></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.34845">PosePlaner: Denoising Any Feed-Forward Pose Predictor from Pairwise Planar Geometry</a> · <a href="./slam-旧检索/摘要.md#p-2610.34845">摘要</a></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34041">T-ConSG: A LiDAR-Based Real-Time Temporal Construction Scene Graph for Dynamic and Evolving Environments</a> · <a href="./slam-旧检索/摘要.md#p-2610.34041">摘要</a></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.33338">TinyFlow: Breaking the Warping Bottleneck for Edge Optical Flow</a> · <a href="./slam-旧检索/摘要.md#p-2610.33338">摘要</a></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.33174">Bracketing Shows the Way: Adaptive Multi-Exposure Policy as Input for Robust Visual SLAM</a> · <a href="https://github.com/norlab-ulaval/bracketing-shows-the-way">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.33174">摘要</a></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31221">Consistent Distributed Invariant EKF SLAM with Point and Object Features</a> · <a href="./slam-旧检索/摘要.md#p-2610.31221">摘要</a></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30774">Evaluation of Front-End Feature Matching for Lunar Visual SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2610.30774">摘要</a></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29936">DewHand: Direct Metric World-Space Hand Motion Reconstruction from Egocentric Videos</a> · <a href="./slam-旧检索/摘要.md#p-2610.29936">摘要</a></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28566">MAPLE: Mondrian-Anchored Prior for Learning-free Indoor Exploration</a> · <a href="./slam-旧检索/摘要.md#p-2610.28566">摘要</a></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27622">A Head Camera Is (Almost) All You Need: An Electronics-Free UMI Glove Labelled and Observed by One Moving Camera</a> · <a href="./slam-旧检索/摘要.md#p-2610.27622">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26780">V-JEPA Hand: Simple, Accurate and Fast 3D Hand and Camera Trajectory Recovery from Egocentric Videos</a> · <a href="https://qft-333.github.io/V-JEPA-Hand-Page/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.26780">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26633">CAOS-SLAM: Class-Agnostic Object-Aware Real-Time vSLAM for Dynamic Environments</a> · <a href="./slam-旧检索/摘要.md#p-2610.26633">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26625">EgoXperience: Learning World-Grounded Egocentric Representations from Human Experience</a> · <a href="./slam-旧检索/摘要.md#p-2610.26625">摘要</a></td></tr>
<tr><td>2026.10.18</td><td><a href="https://arxiv.org/pdf/2610.25261">GOFusion: Real-Time Gaussian-Occupancy Submap Fusion for Fisher-Informed Autonomous Robot Navigation</a> · <a href="https://github.com/Bennnoo/GOFusion">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.25261">摘要</a></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.24249">The Rise of Personal Trackers as the Next Infrastructure for Ubiquitous Positioning</a> · <a href="./slam-旧检索/摘要.md#p-2610.24249">摘要</a></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23496">FLoTS-SLAM: Optical Flow-Derived Uncertainty for Monocular Dynamic SLAM with Two-Stage Optimization</a> · <a href="./slam-旧检索/摘要.md#p-2610.23496">摘要</a></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22505">KFS$^4$LAM: Adaptive KeyFrame Selection with Structure-Aware Mapping for Endoscopic Gaussian Splatting SLAM</a> · <a href="https://xinweiju.github.io/KFSLAM/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.22505">摘要</a></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21586">AVALON: Zero-Shot Indoor Navigation with Human-Seeded Topological Memory</a> · <a href="./slam-旧检索/摘要.md#p-2610.21586">摘要</a></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21409">CLAD: Keypoint Matching Using Global Line Correspondences</a> · <a href="./slam-旧检索/摘要.md#p-2610.21409">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20958">Line-Augmented cuVSLAM: Robust Visual Odometry in Low-Texture Environments</a> · <a href="./slam-旧检索/摘要.md#p-2610.20958">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20844">Zero-Shot Spoken Language Understanding with SLAM-ASR: What Do Monolingual ASR-Trained Linear Projectors Enable?</a> · <a href="./slam-旧检索/摘要.md#p-2610.20844">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19742">HyperLoop: Hyperspectral-Assisted Loop Closure Detection in 3D-SLAM for Planetary Exploration</a> · <a href="./slam-旧检索/摘要.md#p-2610.19742">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19674">Remember, Revisit, Revise: Scaffold Memory for Long-Horizon 3D Geometry</a> · <a href="./slam-旧检索/摘要.md#p-2610.19674">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.19044">RingNav: Task-Shaped Circular Memory for Visual Heading</a> · <a href="./slam-旧检索/摘要.md#p-2610.19044">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18479">RTISSLAM: In-air Imaging Sonar SLAM using a Robust Pose Graph and Occupancy Grid Mapping</a> · <a href="./slam-旧检索/摘要.md#p-2610.18479">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17513">Gaussian Splatting for Real-Time Scene Reconstruction: Methods, Systems, and Trade-offs</a> · <a href="./slam-旧检索/摘要.md#p-2610.17513">摘要</a></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.17260">Physical SLAM: Physics-aware Simultaneous Localisation and Mapping</a> · <a href="./slam-旧检索/摘要.md#p-2610.17260">摘要</a></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16570">Dense Endoluminal Mapping and Localisation from Monocular Bronchoscopy</a> · <a href="./slam-旧检索/摘要.md#p-2610.16570">摘要</a></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16143">All-St3R SLAM: Real-time RGB Dynamic SLAM with Pixel-wise Motion Masking</a> · <a href="./slam-旧检索/摘要.md#p-2610.16143">摘要</a></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.15157">RootSLAM: Square Root Bundle Adjustment for Visual-Inertial SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2610.15157">摘要</a></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.14951">FoundationVIO: Enforcing Metric Scale in Feed-forward Visual-Inertial Odometry</a> · <a href="https://github.com/ori-drs/FoundationVIO">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.14951">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12624">MemReg: Streaming Outdoor LiDAR Point Cloud Registration with Hybrid Memory Buffers</a> · <a href="https://github.com/IRMVLab/MemReg">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.12624">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11531">RAGNAROK: Radar-Aided Gravity-Normalized Alignment for Robust Open Keyframe-based Radar-Visual-Kinematic-Inertial SLAM</a> · <a href="https://github.com/hanjun815/RAGNAROK">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.11531">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10181">Argos: Adapt Rich Geometric Priors for Generalizable Online Scene-Change-Detection</a> · <a href="./slam-旧检索/摘要.md#p-2610.10181">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09857">Towards Accurate End-Effector Localization for UMI-Style Robotic Manipulation Teaching</a> · <a href="./slam-旧检索/摘要.md#p-2610.09857">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08604">InterCorrect: Intersection-Aware Correction of Demographic Model Merging for Fair ASR</a> · <a href="./slam-旧检索/摘要.md#p-2610.08604">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08220">VOMMI: Collecting and Leveraging Portable Demonstrations for Mobile Manipulation</a> · <a href="./slam-旧检索/摘要.md#p-2610.08220">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07788">Image-Space Refraction Correction for Underwater 3D Reconstruction: Warping Flat-Port Views into Pinhole Perspective</a> · <a href="./slam-旧检索/摘要.md#p-2610.07788">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07217">RoboCap: A New Platform for Egocentric Robot Learning</a> · <a href="./slam-旧检索/摘要.md#p-2610.07217">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.06085">Stellarators Linking Axisymmetric Mirrors Part 1: Coil Design, MHD Equilibrium, and Physics Metrics</a> · <a href="./slam-旧检索/摘要.md#p-2610.06085">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.05757">Human-in-the-Loop Neuro-Symbolic Drift Anticipation for Reliable Visual SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2610.05757">摘要</a></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05207">F$^2$ SLAM: Turning Feed-Forward Geometry into Persistent Factors for SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2610.05207">摘要</a></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2609.36545">SCCM: Spherically Consistent Coarse Matching for ERP Dense Feature Correspondence</a> · <a href="./slam-旧检索/摘要.md#p-2609.36545">摘要</a></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.10564">Does Dynamic-Point Filtering Help When Texture Is Scarce? A Controlled Study of ORB-SLAM2 Front-Ends in Synthetic Indoor Scenes</a> · <a href="https://github.com/felixxxue/texture-dynamics-slam">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.10564">摘要</a></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02601">Real-time Event-camera Stereo Visual Odometry via Keytime Gaussian Process Regression</a> · <a href="./slam-旧检索/摘要.md#p-2610.02601">摘要</a></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02110">GlassGuard: Verified Glass Plane Mapping for Robot Navigation</a> · <a href="https://glassguardproject.github.io/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2610.02110">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-09">2026-09 · 71 篇</h2>

[展开本月摘要 · 71 篇](./slam-旧检索/摘要.md#m-2026-09)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.40085">BatSLAM 2.0: Sequence-Verified Sonar Place Recognition in a Robust Pose Graph</a> · <a href="./slam-旧检索/摘要.md#p-2609.40085">摘要</a></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39596">MVP-SLAM: Multi-Camera Visual-Inertial Floorplan-Prior SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2609.39596">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38106">Pruning for Efficiency, Paying in Fairness: Demographic Disparities in Pruned Speech-LLMs</a> · <a href="./slam-旧检索/摘要.md#p-2609.38106">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38054">Pow3R-SLAM: Real-Time RGB-D SLAM with 3D Reconstruction Priors</a> · <a href="https://ChrisKolios.github.io/Pow3R-SLAM">代码</a> · <a href="./slam-旧检索/摘要.md#p-2609.38054">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36878">NIDAR: NIR-Guided Intrinsic Decomposition for Scalable Scene-Agnostic LiDAR Intensity Reconstruction</a> · <a href="./slam-旧检索/摘要.md#p-2609.36878">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36753">Degeneracy-Orthogonal Geometric Constraints for LiDAR SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2609.36753">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35743">InfiniHand: Streaming World-Space Hand Motion Estimation from Egocentric Video</a> · <a href="./slam-旧检索/摘要.md#p-2609.35743">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35482">ForVis: An In-Field Dataset and Benchmark for VIO Using Under-Canopy UAV Flights in Forests</a> · <a href="./slam-旧检索/摘要.md#p-2609.35482">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34527">RRG-SLAM: Real-time Reflection-aware Gaussian SLAM for Indoor Scenes</a> · <a href="./slam-旧检索/摘要.md#p-2609.34527">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34512">MonoEgo: Monocular Metric Egocentric Demonstration Capture with Passive Wrist Constellations and Sparse Workstation Anchors</a> · <a href="./slam-旧检索/摘要.md#p-2609.34512">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34276">NavHarness: Towards Lifelong Embodied Navigation</a> · <a href="./slam-旧检索/摘要.md#p-2609.34276">摘要</a></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2609.32626">World SLAM Model: Joint World Modeling for SLAM and Navigation</a> · <a href="./slam-旧检索/摘要.md#p-2609.32626">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31418">CognitiveReality: Robot-Agnostic Semantic Gaussian Mapping with an LLM Agent for Immersive Collaborative VR Teleoperation</a> · <a href="./slam-旧检索/摘要.md#p-2609.31418">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31396">Augmented Reality Interfaces for Human-Robot Collaboration: Development of a ROS 2-Based Sensor Streaming Framework and Validation via SLAM Algorithms</a> · <a href="./slam-旧检索/摘要.md#p-2609.31396">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30947">DAPEVO: Deep Adaptive Patch Frame-Event Visual Odometry</a> · <a href="./slam-旧检索/摘要.md#p-2609.30947">摘要</a></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30459">VkVIO: Cross-platform GPU Acceleration for Visual-Inertial Odometry with Vulkan</a> · <a href="./slam-旧检索/摘要.md#p-2609.30459">摘要</a></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28727">PTC-Bias: Phoneme-Level Temporal Competition for Bias Retrieval and Post-Decoding Correction in Speech LLMs</a> · <a href="./slam-旧检索/摘要.md#p-2609.28727">摘要</a></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.27702">DAVIO: Dense Monocular-Inertial SLAM with Feed-Forward Initialization and Pose-Conditioned Mapping</a> · <a href="./slam-旧检索/摘要.md#p-2609.27702">摘要</a></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.27509">Know-Your-Scene (KYS)-SLAM: Hierarchical Semantic-Motion Priors for Feature Matching in Stereo Visual SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2609.27509">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26766">TM-APR: Thermal Temporal-Memory Localization via Analytic Online Adaptation</a> · <a href="./slam-旧检索/摘要.md#p-2609.26766">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26315">ArborSplat: Online Semantic Gaussian Splatting SLAM for Orchards</a> · <a href="./slam-旧检索/摘要.md#p-2609.26315">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25932">Unsigned Distance Maps on 2D Point Cloud Registration</a> · <a href="./slam-旧检索/摘要.md#p-2609.25932">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25746">Dual Covariance Gaussian Splatting SLAM: Decoupling Rendering and Registration for Robust Real-Time Tracking</a> · <a href="./slam-旧检索/摘要.md#p-2609.25746">摘要</a></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24846">Range-Aided SLAM Initialization Exploiting Accurate Heading Information</a> · <a href="./slam-旧检索/摘要.md#p-2609.24846">摘要</a></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24708">SPARSER: Sparse Variable Projection by Exploiting Separable Structure in Robotic Perception</a> · <a href="./slam-旧检索/摘要.md#p-2609.24708">摘要</a></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24140">BayesianGS-SLAM: Uncertainty-Aware Neural Rendering SLAM via Probabilistic Formulation</a> · <a href="./slam-旧检索/摘要.md#p-2609.24140">摘要</a></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23491">Elevator-VIGS: Separating Elevator Motion from Robot Motion in Visual-Inertial Gaussian Splatting SLAM</a> · <a href="https://ruizhou-cn.github.io/elevator-vigs/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2609.23491">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21754">SFVO: Decoupled Confidence-Guided Stereo-Flow Visual Odometry with Bidirectional PnP</a> · <a href="./slam-旧检索/摘要.md#p-2609.21754">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21597">HAT: Hypothesis-Anchored Tracking for Video Monocular Spacecraft Pose Estimation</a> · <a href="./slam-旧检索/摘要.md#p-2609.21597">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21502">Adaptive World Memory 3D Foundation Model for Scalable 3D Mapping, Localization, and Rendering</a> · <a href="https://github.com/dtc111111/AWM-3DFM}{https://github.com/dtc111111/AWM-3DFM}">代码</a> · <a href="./slam-旧检索/摘要.md#p-2609.21502">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21347">Cube-Splat: High-Fidelity 360° Gaussian Splatting SLAM via Cubemap Factorization and Adjoint-Consistent Optimization</a> · <a href="https://github.com/guoxf304/CubeSplat">代码</a> · <a href="./slam-旧检索/摘要.md#p-2609.21347">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.19582">OmniCalib: Target-Free, Task-Structured Self-Calibration for Humanoid Robots</a> · <a href="./slam-旧检索/摘要.md#p-2609.19582">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.21114">Noctif3R: Feed-Forward Monocular Real-Time SLAM for Photon-Limited Scenes on Embedded Hardware</a> · <a href="./slam-旧检索/摘要.md#p-2609.21114">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.21026">MAPLE-RF: Efficient Probabilistic RF Source Localization in Partially Explored Environments</a> · <a href="./slam-旧检索/摘要.md#p-2609.21026">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.21015">Towards Effective Visual-Inertial SLAM with Passive-Only Sensors for Low-Cost Autonomous Underwater Vehicles</a> · <a href="./slam-旧检索/摘要.md#p-2609.21015">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20604">Semantic SLAM in Precision Agriculture using Bayesian Inference</a> · <a href="./slam-旧检索/摘要.md#p-2609.20604">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20589">RawSLAM: Online HDR Gaussian SLAM from Linear Radiance</a> · <a href="./slam-旧检索/摘要.md#p-2609.20589">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20012">GRF-Recon: Global Ray-Field Optimization for Long-Sequence Feed-forward Reconstruction</a> · <a href="./slam-旧检索/摘要.md#p-2609.20012">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19628">VGGT-GS SLAM: Uncalibrated Monocular Gaussian Splatting SLAM with Feed-Forward Priors</a> · <a href="./slam-旧检索/摘要.md#p-2609.19628">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19533">SLAMSqueezeBench: Comparing SLAM Systems under Resource Constraints</a> · <a href="./slam-旧检索/摘要.md#p-2609.19533">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19518">AMB3R-SLAM: Kilometer-scale SLAM with Hierarchical Backend</a> · <a href="./slam-旧检索/摘要.md#p-2609.19518">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18893">SOL-SLAM: Inverse Compositional Gauss-Newton Direct Registration for Fast Sonar-Only Local SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2609.18893">摘要</a></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17905">Co-occurrence-Aware Quadratic Assignment for Local Feature Matching in Simultaneous Localization and Mapping</a> · <a href="./slam-旧检索/摘要.md#p-2609.17905">摘要</a></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17387">PanoGS-SLAM: Panoramic 3D Gaussian Splatting SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2609.17387">摘要</a></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17302">Online Geometric Change Detection via Scene Decomposition</a> · <a href="./slam-旧检索/摘要.md#p-2609.17302">摘要</a></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17168">HuMemSLAM: Efficient Human-Inspired Semantic Place Recognition for Robust Visual SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2609.17168">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15795">SURE-Map: Self-Correcting Streaming Geometric Foundation Model</a> · <a href="https://mingkai-liu.github.io/projects/sure-map/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2609.15795">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15475">P-POSEMEM: Projective Semantic Memory for Consistent Language Grounding under Pose-Graph Rewrites</a> · <a href="./slam-旧检索/摘要.md#p-2609.15475">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14936">Comparing Trajectories from Positions Alone: Curvature-Based Time Alignment and Drift Error Metric</a> · <a href="./slam-旧检索/摘要.md#p-2609.14936">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.09418">Valerant: An Automatic Navigable Game Map Generator via Action-Conditioned World Model Exploration</a> · <a href="./slam-旧检索/摘要.md#p-2609.09418">摘要</a></td></tr>
<tr><td>2026.09.13</td><td><a href="https://arxiv.org/pdf/2609.14634">SCOUT-SLAM: Structurally-Coupled Dual Uncertainty-Aware 3DGS SLAM in the Wild</a> · <a href="./slam-旧检索/摘要.md#p-2609.14634">摘要</a></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.13733">FFVO: A Feedforward Pose Decoder for Long-Horizon Visual Odometry</a> · <a href="./slam-旧检索/摘要.md#p-2609.13733">摘要</a></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.13691">MomentBA: Second-order Spatial Moments for Anisotropic Correspondence Uncertainty in Differentiable Bundle Adjustment</a> · <a href="./slam-旧检索/摘要.md#p-2609.13691">摘要</a></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12614">ProClosure: Hierarchical Room-Object Assignment using Progressive Boundary Closure from Monocular Video</a> · <a href="./slam-旧检索/摘要.md#p-2609.12614">摘要</a></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.11766">Visual-SLAM for the detection of hidden tomatoes in greenhouses by Hierarchical Localization and GLOMAP for robotized harvesting</a> · <a href="./slam-旧检索/摘要.md#p-2609.11766">摘要</a></td></tr>
<tr><td>2026.09.10</td><td><a href="https://arxiv.org/pdf/2609.12221">Chain-SLAM: Globally Consistent Backend for Multi-Session LiDAR SLAM via Chained Loop Closure</a> · <a href="https://ai4ce.github.io/Chain-SLAM/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2609.12221">摘要</a></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.10336">Odometer-Agnostic Drift Correction Using OpenStreetMap Lane Geometry</a> · <a href="./slam-旧检索/摘要.md#p-2609.10336">摘要</a></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08626">MFVINS: Multiple Fisheye Camera-Based Visual Inertial System</a> · <a href="./slam-旧检索/摘要.md#p-2609.08626">摘要</a></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07617">Forecasting the Winner of a Live Tennis Match</a> · <a href="./slam-旧检索/摘要.md#p-2609.07617">摘要</a></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07497">Functional-SLAM: Interaction-Aware Mapping with Online Functional Scene Graphs</a> · <a href="https://github.com/Hbelief1998/Functional-SLAM-CoRL_2026">代码</a> · <a href="./slam-旧检索/摘要.md#p-2609.07497">摘要</a></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07274">LightSplat: Real-Time High-Fidelity 3D Gaussian SLAM with Loop Closure</a> · <a href="./slam-旧检索/摘要.md#p-2609.07274">摘要</a></td></tr>
<tr><td>2026.09.05</td><td><a href="https://arxiv.org/pdf/2609.06074">NSFlow: End-to-End Differentiable Neuro-Symbolic Optical Flow for Visual Odometry</a> · <a href="./slam-旧检索/摘要.md#p-2609.06074">摘要</a></td></tr>
<tr><td>2026.09.05</td><td><a href="https://arxiv.org/pdf/2609.05941">Moment-Matching Probabilistic Data Association for Optimization-Based SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2609.05941">摘要</a></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.05210">BLASt3R: Bundle Adjustment of Any Image Set with Multi-View Matching and Monocular Priors</a> · <a href="./slam-旧检索/摘要.md#p-2609.05210">摘要</a></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.04802">Linguistic Trajectory Encoding for Efficient Long-Horizon Spatial Memory in Embodied Agents</a> · <a href="./slam-旧检索/摘要.md#p-2609.04802">摘要</a></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03891">A hybrid pipeline for dynamic ontology-based semantic mapping</a> · <a href="./slam-旧检索/摘要.md#p-2609.03891">摘要</a></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03794">A comparative study on the accuracy &amp; repeatability of mobile robotic platforms for the delivery of precision NDE measurement</a> · <a href="./slam-旧检索/摘要.md#p-2609.03794">摘要</a></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02798">AutoCompass: Accurate Visual Localization on Public Maps by Learning from Weak Labels</a> · <a href="./slam-旧检索/摘要.md#p-2609.02798">摘要</a></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.01899">TAPVid-MV: A Benchmark for Tracking Any Point in 3D Across Multiple Views</a> · <a href="./slam-旧检索/摘要.md#p-2609.01899">摘要</a></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.01172">Monocular Depth Estimation from a Single Image: Progress and Opportunities</a> · <a href="./slam-旧检索/摘要.md#p-2609.01172">摘要</a></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.00775">VOIM: Training-Free Open-Vocabulary 3D Instance Mapping for RGB-D and Monocular SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2609.00775">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-08">2026-08 · 40 篇</h2>

[展开本月摘要 · 40 篇](./slam-旧检索/摘要.md#m-2026-08)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.30690">Failure or Drift? Evaluating Monocular SLAM under Synthetic and Real-World Corruptions</a> · <a href="https://github.com/abhaythomas/master_thesis_vslamlab_robustness">代码</a> · <a href="./slam-旧检索/摘要.md#p-2608.30690">摘要</a></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.28288">GeoFF3D: Coordinate-Anchored Feed-Forward Reconstruction for Large-Scale UAV Mapping</a> · <a href="https://github.com/yanxian-ll/GeoFF3D">代码</a> · <a href="./slam-旧检索/摘要.md#p-2608.28288">摘要</a></td></tr>
<tr><td>2026.08.30</td><td><a href="https://arxiv.org/pdf/2608.29927">Everybody Tracking Every Body</a> · <a href="./slam-旧检索/摘要.md#p-2608.29927">摘要</a></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29003">RoSe-SLAM: Robust Semantic-Aware Gaussian Splatting SLAM from Dynamic Monocular Videos</a> · <a href="./slam-旧检索/摘要.md#p-2608.29003">摘要</a></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28733">Generation of High-Level Concepts in 3D Scene Graphs via Autoregressive Diffusion</a> · <a href="./slam-旧检索/摘要.md#p-2608.28733">摘要</a></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27628">One year in a forest: Analyzing the challenges of autonomous navigation in subarctic environments</a> · <a href="./slam-旧检索/摘要.md#p-2608.27628">摘要</a></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27362">How exceptional was the Big Three era? Extremes and persistence in men&#x27;s professional tennis</a> · <a href="./slam-旧检索/摘要.md#p-2608.27362">摘要</a></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26932">Contact-Aided Factor-Graph Localization for Underwater Sampling</a> · <a href="./slam-旧检索/摘要.md#p-2608.26932">摘要</a></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26868">CGS-SLAM: Collaborative Gaussian Splatting based SLAM for Multi-Agent Reconstruction</a> · <a href="./slam-旧检索/摘要.md#p-2608.26868">摘要</a></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25799">AGRO-Nav: Autonomous Graph-based Orchard Navigation</a> · <a href="./slam-旧检索/摘要.md#p-2608.25799">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23290">Spotter: Efficient Urban Visual Localization via Geo-Referenced Facade Landmarks in GPS-Degraded Environments</a> · <a href="./slam-旧检索/摘要.md#p-2608.23290">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23055">Macro-Action Topological Navigation under Noisy Localization using Reinforcement Learning</a> · <a href="./slam-旧检索/摘要.md#p-2608.23055">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23040">RoboRacer Arena: Scaling High-Fidelity Autonomous Racing in Isaac Sim</a> · <a href="./slam-旧检索/摘要.md#p-2608.23040">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23012">Misanthrope: A Privacy-Preserving Keypoint Detector</a> · <a href="https://github.com/fratopa/misanthrope">代码</a> · <a href="./slam-旧检索/摘要.md#p-2608.23012">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22906">AquaFlow: A Monocular Gaussian Splatting SLAM for Underwater Streaming Reconstruction</a> · <a href="./slam-旧检索/摘要.md#p-2608.22906">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22896">SuperMap: A Spatio-Temporal SLAM System for Visual-Language Navigation</a> · <a href="./slam-旧检索/摘要.md#p-2608.22896">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.18632">Evaluation of Monocular SLAM Systems on High-Altitude Nadir UAV Footage</a> · <a href="./slam-旧检索/摘要.md#p-2608.18632">摘要</a></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19693">RIPE++: Reinforced Keypoint Learning from Positive Pairs Only</a> · <a href="https://github.com/fraunhoferhhi/RIPEpp">代码</a> · <a href="./slam-旧检索/摘要.md#p-2608.19693">摘要</a></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.19059">LT-Mem: Volatility-Aware Spatio-Temporal Memory for Lifelong Scene Understanding</a> · <a href="./slam-旧检索/摘要.md#p-2608.19059">摘要</a></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18624">Evaluation of Image Matching Methods for Visual Odometry on UAVs</a> · <a href="./slam-旧检索/摘要.md#p-2608.18624">摘要</a></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17874">Jetson-ORB-SLAM3: Accuracy-Preserving GPU Implementation for Edge Computing Devices</a> · <a href="./slam-旧检索/摘要.md#p-2608.17874">摘要</a></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17553">Scalix: Uncertainty-Aware Scale-Consistent Monocular SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2608.17553">摘要</a></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17512">Embodied-Navigator: Point, Think, Memorize, and Align for Efficient Navigation</a> · <a href="./slam-旧检索/摘要.md#p-2608.17512">摘要</a></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16572">ViHaTeleop: A Low-Cost, Lightweight Visual-Haptic Teleoperation System for Dexterous Manipulation Learning</a> · <a href="./slam-旧检索/摘要.md#p-2608.16572">摘要</a></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15501">Target Localization and Self-Calibration in a Multistatic Radar System</a> · <a href="./slam-旧检索/摘要.md#p-2608.15501">摘要</a></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15024">MotionGS-SLAM: Event-Modulated Gaussian Splatting for Motion-Blur Robust SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2608.15024">摘要</a></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.14996">HP2-SLAM: Adaptive Hybrid ICP for Robust and Efficient LiDAR SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2608.14996">摘要</a></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.14902">Geometry-Aware Online Mapping for 3D Gaussian Splatting SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2608.14902">摘要</a></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.14027">E-S2Feat:Semantic-Guided Spiking Local Feature Detection and Description for Event Cameras</a> · <a href="./slam-旧检索/摘要.md#p-2608.14027">摘要</a></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09620">A Semantic Communication Approach to Fiducial Marker Processing in 5G-Enabled Edge SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2608.09620">摘要</a></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09146">Multi-Submap Implicit Neural SLAM with Local-to-Global Loop Closure for Large-Scale Scene Reconstruction</a> · <a href="https://github.com/dtc111111/MSN-SLAM}{https://github.com/dtc111111/MSN-SLAM}">代码</a> · <a href="./slam-旧检索/摘要.md#p-2608.09146">摘要</a></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09112">ROEVO: Robust Organized Edge Feature-based Visual Odometry Using RGB-D Cameras</a> · <a href="https://github.com/liumingrui814/ROEVO">代码</a> · <a href="./slam-旧检索/摘要.md#p-2608.09112">摘要</a></td></tr>
<tr><td>2026.08.09</td><td><a href="https://arxiv.org/pdf/2608.08949">EndoMD-SLAM: Endoscopic Gaussian Splatting SLAM under Optical Degradation with Memory and Static-Transient Decomposition</a> · <a href="./slam-旧检索/摘要.md#p-2608.08949">摘要</a></td></tr>
<tr><td>2026.08.09</td><td><a href="https://arxiv.org/pdf/2608.08585">EvTrajGS: Accurate and Efficient 3D Gaussian Splatting from Unposed Event Streams</a> · <a href="./slam-旧检索/摘要.md#p-2608.08585">摘要</a></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06439">A Low-Latency ASIC Architecture for Real-Time Line Segment Detection</a> · <a href="./slam-旧检索/摘要.md#p-2608.06439">摘要</a></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.03429">SLAMFormer-$\infty$: Infinite SLAM Transformer for Unbounded Frontend and Backend Processing</a> · <a href="./slam-旧检索/摘要.md#p-2608.03429">摘要</a></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.01914">CHOW-SLAM: Compact Hybrid Representation with Complementary Overlap Window Optimization for RGB-D SLAM</a> · <a href="https://github.com/jinjidexiaohuoban/CHOW-SLAM">代码</a> · <a href="./slam-旧检索/摘要.md#p-2608.01914">摘要</a></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.01706">UniSim-SLAM: Feed-Forward SLAM with Unified Sim(3) Optimization</a> · <a href="https://vision3d-lab.github.io/unisim-slam/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2608.01706">摘要</a></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.00931">Stipple: Real-Time Incremental Gaussian Splatting with Visual-Inertial Tracking</a> · <a href="./slam-旧检索/摘要.md#p-2608.00931">摘要</a></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.00925">Look Up and Look Back: Hidden Attention and Latent Orientation in a Frozen Foundation Model for Panoramic SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2608.00925">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-07">2026-07 · 48 篇</h2>

[展开本月摘要 · 48 篇](./slam-旧检索/摘要.md#m-2026-07)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27194">VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion</a> · <a href="https://github.com/cvg/vidmap">代码</a> · <a href="./slam-旧检索/摘要.md#p-2607.27194">摘要</a></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.25895">HiFi-UMI: Learning Deployable Manipulation Policies from High-Fidelity UMI Data Alone</a> · <a href="./slam-旧检索/摘要.md#p-2607.25895">摘要</a></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.25389">HOME: Robust Hough-space Matching Method for Structured and Textureless Videos</a> · <a href="./slam-旧检索/摘要.md#p-2607.25389">摘要</a></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.24495">NSL-SLAM: High-Fidelity Neural Structured-Light Depth for Practical SLAM and Reconstruction</a> · <a href="./slam-旧检索/摘要.md#p-2607.24495">摘要</a></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.23901">SHARE: Towards Head-Mounted AR with User-Centric SLAM in Shared Human-Robot Workspaces</a> · <a href="./slam-旧检索/摘要.md#p-2607.23901">摘要</a></td></tr>
<tr><td>2026.07.25</td><td><a href="https://arxiv.org/pdf/2607.23384">Semantic Semi-Incremental Data-Association-Free Object SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2607.23384">摘要</a></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21416">GLAM-SLAM: Real-time Gaussian Large-scale Mapping via Flow Densification and Spatial Decomposition</a> · <a href="./slam-旧检索/摘要.md#p-2607.21416">摘要</a></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.20232">DINS-IO: Learned Inertial Odometry via Differentiable INS Consistency</a> · <a href="./slam-旧检索/摘要.md#p-2607.20232">摘要</a></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.19175">Identifying and Determining Atmospheric Parameters of BHB Stars Based on LAMOST DR11</a> · <a href="./slam-旧检索/摘要.md#p-2607.19175">摘要</a></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17852">Lifelong Localization in Dynamic Indoor Environments Combining Odometry with Sparse Distance Sampling</a> · <a href="./slam-旧检索/摘要.md#p-2607.17852">摘要</a></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17665">Toward Site-Aware MR Art Exhibitions: A SLAM-Based Deployment Pipeline for Spatial Coherence and Exhibition Experience</a> · <a href="./slam-旧检索/摘要.md#p-2607.17665">摘要</a></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.09260">AnythingReality: Robust Online Gaussian Splatting SLAM for Open-Vocabulary VR Scene Exploration</a> · <a href="./slam-旧检索/摘要.md#p-2607.09260">摘要</a></td></tr>
<tr><td>2026.07.19</td><td><a href="https://arxiv.org/pdf/2607.17058">DROID-ANCHOR: Odometry-Anchored Recurrent Metric Depth Estimation</a> · <a href="./slam-旧检索/摘要.md#p-2607.17058">摘要</a></td></tr>
<tr><td>2026.07.18</td><td><a href="https://arxiv.org/pdf/2607.16920">A BIM-enabled, Agent-based Discrete-event Simulation Platform for Robotic Studies: A Method based on Graph Theory</a> · <a href="./slam-旧检索/摘要.md#p-2607.16920">摘要</a></td></tr>
<tr><td>2026.07.18</td><td><a href="https://arxiv.org/pdf/2607.16897">GLidE-SLAM: GL-Accelerated Indirect-Direct Embedded SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2607.16897">摘要</a></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14481">Immediate 3D Gaussian Splat Reconstruction of Unordered Input with Global Consistency</a> · <a href="./slam-旧检索/摘要.md#p-2607.14481">摘要</a></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.16314">Depth-Regularized JEPA World Models Learn More Transferable Representations from Real Outdoor Robot Data</a> · <a href="./slam-旧检索/摘要.md#p-2607.16314">摘要</a></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.14228">SeeSE3: Emergence of 3D Space in Vision Features</a> · <a href="./slam-旧检索/摘要.md#p-2607.14228">摘要</a></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13516">Improving Map Consistency in Graph-Based LiDAR SLAM Through Information-Aware Odometry and Retroactive Loop Closure</a> · <a href="./slam-旧检索/摘要.md#p-2607.13516">摘要</a></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.12818">Breaking Déjà Vu: Independent Auditing of Visual Place Recognition through Vision-Language Reasoning</a> · <a href="./slam-旧检索/摘要.md#p-2607.12818">摘要</a></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12811">PixelLoop: Shortcut Topological Navigation with Pixel-Level Loops</a> · <a href="https://pixelloop-nav.github.io/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2607.12811">摘要</a></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12265">DiffRadar: Differentiable Physics-Aware Radar SLAM with Gaussian Fields</a> · <a href="./slam-旧检索/摘要.md#p-2607.12265">摘要</a></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11686">Self-Healing Visual Recovery for Autonomous Ground Vehicles Using Camera-Only Visual Odometry</a> · <a href="./slam-旧检索/摘要.md#p-2607.11686">摘要</a></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11184">GeoGS-SLAM: Online Monocular Reconstruction Using Gaussian Splatting with Geometric Priors</a> · <a href="https://rlgao.github.io/geogs_slam">代码</a> · <a href="./slam-旧检索/摘要.md#p-2607.11184">摘要</a></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11099">Desc++: Efficient Descriptor Enhancement for Data Association in Existing Visual SLAM Systems</a> · <a href="./slam-旧检索/摘要.md#p-2607.11099">摘要</a></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.10925">Mapping Pamir: Multi-Session Visual-Inertial SLAM and 3D Reconstruction of an Underwater Shipwreck</a> · <a href="./slam-旧检索/摘要.md#p-2607.10925">摘要</a></td></tr>
<tr><td>2026.07.11</td><td><a href="https://arxiv.org/pdf/2607.10394">CSI-Assisted Edge SLAM Testbed Platform for 5G Connected Unmanned Autonomous Vehicles</a> · <a href="./slam-旧检索/摘要.md#p-2607.10394">摘要</a></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09503">What VGGT Knows About Overlap: Probing Geometric Foundation Models for Co-Visibility</a> · <a href="./slam-旧检索/摘要.md#p-2607.09503">摘要</a></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.08408">Track2Map: Online Deformable SLAM with Motion-Aware Pose Optimization in Robotic Surgery</a> · <a href="https://track2map.github.io/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2607.08408">摘要</a></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.08115">RadLoc: Radar-based 3-DoF Global Localization via Fast, Robust, and Lightweight Spatial Descriptor Across Diverse Environmental Scenarios</a> · <a href="https://sparolab.github.io/research/radloc/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2607.08115">摘要</a></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07873">STEMbot: A Compliant Robot for Under-Canopy Plant Navigation</a> · <a href="./slam-旧检索/摘要.md#p-2607.07873">摘要</a></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07452">GeoGS-SLAM: Geometry-Only Gaussian Splatting for Dense Monocular SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2607.07452">摘要</a></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07374">PLED-VINS: A Point-Line Event-Based Visual Inertial SLAM for Dynamic Environments</a> · <a href="./slam-旧检索/摘要.md#p-2607.07374">摘要</a></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.06896">Dynamic Object Detection and Tracking in Construction: A Fisheye Camera and LiDAR Sensor Fusion Model</a> · <a href="./slam-旧检索/摘要.md#p-2607.06896">摘要</a></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06700">CILC: Cryptographically-secure Inter-agent Loop Closure Candidate Detection for Multi-Agent Collaborative SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2607.06700">摘要</a></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06600">MiLSD: A Micro Line-Segment Detector for Resource-Constrained Devices</a> · <a href="./slam-旧检索/摘要.md#p-2607.06600">摘要</a></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06222">APVI-SLAM: Real-Time Acoustic-Pressure-Visual-Inertial Localization and Photorealistic Mapping System in Complex Underwater Environment</a> · <a href="./slam-旧检索/摘要.md#p-2607.06222">摘要</a></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06023">Why does Deep Learning Improve Visual SLAM?</a> · <a href="./slam-旧检索/摘要.md#p-2607.06023">摘要</a></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.04847">Amplitude-Independent Robust Snapshot 6-D Radio SLAM via a Uniffed Angle-Delay Formulation</a> · <a href="./slam-旧检索/摘要.md#p-2607.04847">摘要</a></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.05162">Geometry-Aware Visual Odometry for Bronchoscopic Navigation via High-Gain Observer Fusion</a> · <a href="./slam-旧检索/摘要.md#p-2607.05162">摘要</a></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04764">SLAM: Structured and Localized Analytic Manifold Adaptation for Lifelong VPR</a> · <a href="./slam-旧检索/摘要.md#p-2607.04764">摘要</a></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04615">DIVO: Continuous-time DVL-Inertial-Visual Odometry for Unmanned Underwater Vehicles</a> · <a href="./slam-旧检索/摘要.md#p-2607.04615">摘要</a></td></tr>
<tr><td>2026.07.05</td><td><a href="https://arxiv.org/pdf/2607.04127">Real-Time LiDAR Gaussian Splatting SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2607.04127">摘要</a></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.02866">E-TraMamba: A New Paradigm for Efficient Long-Term 3D Feature Tracking with Event Cameras</a> · <a href="./slam-旧检索/摘要.md#p-2607.02866">摘要</a></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.01860">DL-SLAM: Enabling High-Fidelity Gaussian Splatting SLAM in Dynamic Environments based on Dual-Level Probability</a> · <a href="./slam-旧检索/摘要.md#p-2607.01860">摘要</a></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.02763">LuxSQA: Ask Me in Luxembourgish with TTS-Augmented Spoken Question Answering</a> · <a href="./slam-旧检索/摘要.md#p-2607.02763">摘要</a></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.02005">A Stereo Visual SLAM System Using Object-Level Motion Estimation and Geometric Filtering Based on Cross Disparity</a> · <a href="./slam-旧检索/摘要.md#p-2607.02005">摘要</a></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.01757">DL-VINS-Factory: A Modular Framework for Learned Visual Front-Ends in Visual-Inertial SLAM</a> · <a href="https://github.com/limshoonkit/DL-VINS-Factory-ROS2/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2607.01757">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 51 篇</h2>

[展开本月摘要 · 51 篇](./slam-旧检索/摘要.md#m-2026-06)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2607.00189">VOCA: Visual Odometry with Codec Awareness</a> · <a href="./slam-旧检索/摘要.md#p-2607.00189">摘要</a></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2607.00176">PRISM-VO: Scale-Aware Visual Odometry Using Photometric Plenoptic Bundle Adjustment</a> · <a href="https://prism-vo.github.io/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2607.00176">摘要</a></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31226">ForgeDrive: Bidirectional Cross-Conditioning for Unified Visual-Action Generation in Autonomous Driving</a> · <a href="./slam-旧检索/摘要.md#p-2606.31226">摘要</a></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.29851">TACO: A Test and Check Framework for Robust Pose Graph Optimization</a> · <a href="./slam-旧检索/摘要.md#p-2606.29851">摘要</a></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30436">Robust and Efficient Monocular 3D Gaussian SLAM for Kilometer-Scale Outdoor Scenes</a> · <a href="./slam-旧检索/摘要.md#p-2606.30436">摘要</a></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30293">CSAR: Containerized System Architecture for Robotics</a> · <a href="https://github.com/goyoambrosio/CSAR">代码</a> · <a href="./slam-旧检索/摘要.md#p-2606.30293">摘要</a></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30166">Self-supervised Geometry Reasoning for LiDAR Simultaneous Localization and Mapping</a> · <a href="./slam-旧检索/摘要.md#p-2606.30166">摘要</a></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.29918">MSFA-Net: An Advanced Deep Learning Model for Identifying Blue Horizontal-Branch Stars from LAMOST DR12</a> · <a href="./slam-旧检索/摘要.md#p-2606.29918">摘要</a></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.29738">MyGO-Splat: Multi-Objective Closed-Loop Geometric Feedback for RGB-Only Gaussian SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2606.29738">摘要</a></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29494">VCS-SLAM: Geometry-Validated Semantic Evidence Fusion for 3D Gaussian SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2606.29494">摘要</a></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29237">MoPe: Motion Permanence for Robust Monocular Gaussian Mapping in Dynamic Environments</a> · <a href="./slam-旧检索/摘要.md#p-2606.29237">摘要</a></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.29031">How to Leverage Synthetic Speech for LLM-Based ASR Systems?</a> · <a href="./slam-旧检索/摘要.md#p-2606.29031">摘要</a></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.28712">J-LAW: Joint Localization and Actionable World Modeling via Coupled Latent Factor Graphs</a> · <a href="./slam-旧检索/摘要.md#p-2606.28712">摘要</a></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28637">PinNet: Keypoint-Aware Learned Local Descriptors with Geometric Embedding for Loop Closure in LiDAR SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2606.28637">摘要</a></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28607">Fast and Accurate Outlier-Aware LiDAR Super-Resolution for SLAM Applications</a> · <a href="./slam-旧检索/摘要.md#p-2606.28607">摘要</a></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28475">Improvement of Robot&#x27;s Simultaneous Localization and Mapping Using an Effective Transformation to Achieve Linear Model</a> · <a href="./slam-旧检索/摘要.md#p-2606.28475">摘要</a></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27345">RayPE: Ray-Space Positional Encoding for 3D-Aware Video Generation</a> · <a href="./slam-旧检索/摘要.md#p-2606.27345">摘要</a></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.27071">PanoImager: Geometry-Guided Novel View Synthesis and Reconstruction from Sparse Panoramic Views</a> · <a href="./slam-旧检索/摘要.md#p-2606.27071">摘要</a></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.26046">RoboAtlas: Contextual Active SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2606.26046">摘要</a></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.25953">DSP-SLAM++: A Unified Framework for Multi-Class, High-Fidelity Object SLAM in the Wild</a> · <a href="./slam-旧检索/摘要.md#p-2606.25953">摘要</a></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.25245">OrthoTrack: Continuous 6-DoF UAV Trajectory Estimation Anchored in Public Orthophotos</a> · <a href="./slam-旧检索/摘要.md#p-2606.25245">摘要</a></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24814">Vision-Language Model Reasoning for Contextual Semantic Mapping in Intralogistics</a> · <a href="./slam-旧检索/摘要.md#p-2606.24814">摘要</a></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24796">Pocket-SLAM: Rendering-Area-Aware Pruning for Memory-Efficient 3DGS-SLAM</a> · <a href="https://github.com/UMN-ZhaoLab/Pocket-SLAM.git">代码</a> · <a href="./slam-旧检索/摘要.md#p-2606.24796">摘要</a></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24489">Decentralized Pose Graph Riemannian Optimization for Object-based Multi-Robot SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2606.24489">摘要</a></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23978">Offline Reinforcement Learning for Warehouse SLAM Throughput Control</a> · <a href="./slam-旧检索/摘要.md#p-2606.23978">摘要</a></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.22756">HERCULES: An Open-Source Simulation Framework for Heterogeneous Multi-Robot SLAM, Collaborative Perception, and Exploration</a> · <a href="https://lunarlab-gatech.github.io/HERCULES-website">代码</a> · <a href="./slam-旧检索/摘要.md#p-2606.22756">摘要</a></td></tr>
<tr><td>2026.06.21</td><td><a href="https://arxiv.org/pdf/2606.22363">Reference-Free Assessment of Physical Consistency in World Model-based Video Generation</a> · <a href="./slam-旧检索/摘要.md#p-2606.22363">摘要</a></td></tr>
<tr><td>2026.06.20</td><td><a href="https://arxiv.org/pdf/2606.22091">ACEsplat: Accelerated 3D Gaussian Scene Regression via RGB and Poses Only</a> · <a href="./slam-旧检索/摘要.md#p-2606.22091">摘要</a></td></tr>
<tr><td>2026.06.19</td><td><a href="https://arxiv.org/pdf/2606.21258">Spectral GS-SLAM: Observability-Aware, Degeneracy-Robust Tracking for Real-Time 3D Gaussian Splatting SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2606.21258">摘要</a></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20755">UNSEEN: Uncertainty-aware Navigation via Sparse Estimation in Unknown Environments</a> · <a href="./slam-旧检索/摘要.md#p-2606.20755">摘要</a></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20322">Towards 3D karst underwater scene reconstruction from rotating sonar data</a> · <a href="./slam-旧检索/摘要.md#p-2606.20322">摘要</a></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.19908">Gaussian Process Prior Variational Autoencoder for Endoscopic Videos</a> · <a href="./slam-旧检索/摘要.md#p-2606.19908">摘要</a></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.19874">MMD-SLAM: Structure-Enhanced Multi-Meta Gaussian Distribution-Guided Visual SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2606.19874">摘要</a></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.18951">A High-accuracy Event-based Underwater SLAM System</a> · <a href="./slam-旧检索/摘要.md#p-2606.18951">摘要</a></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.16057">A Smart-Scheduled Hybrid (SSH) EKF-FGO State Estimation</a> · <a href="./slam-旧检索/摘要.md#p-2606.16057">摘要</a></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2606.18948">C-ARC: Continuous-Adaptive Range Clustering for Non-Repetitive LiDAR Sensors</a> · <a href="./slam-旧检索/摘要.md#p-2606.18948">摘要</a></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.17534">RICH-SLAM: Radar SLAM with Incremental and Continuous Hilbert Mapping</a> · <a href="./slam-旧检索/摘要.md#p-2606.17534">摘要</a></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16935">CrossMaps: Confidence-Aware Open-Vocabulary Semantic Mapping for Rover Navigation</a> · <a href="./slam-旧检索/摘要.md#p-2606.16935">摘要</a></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16474">MVOFormer: Flow-Semantic Transformer for Robust Monocular Visual Odometry</a> · <a href="./slam-旧检索/摘要.md#p-2606.16474">摘要</a></td></tr>
<tr><td>2026.06.13</td><td><a href="https://arxiv.org/pdf/2606.15491">FD-SLAM: Fast Dense Radar-Inertial SLAM with Frequency-Domain Loop Closure and Pose Graph Optimization</a> · <a href="./slam-旧检索/摘要.md#p-2606.15491">摘要</a></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2605.31419">Triangle Splatting SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2605.31419">摘要</a></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.10442">Information-Preserving Continuous Occupancy Mapping with Variance-Weighted Submap Joining</a> · <a href="./slam-旧检索/摘要.md#p-2606.10442">摘要</a></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09477">Efficient Minimal Solvers for Visual-Inertial Relative Pose Estimation in Multi-Camera Systems</a> · <a href="./slam-旧检索/摘要.md#p-2606.09477">摘要</a></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.08284">G2G: Exploiting Intra-Group Geometry for Inter-Group Pose Estimation</a> · <a href="https://github.com/WeiYuFei0217/G2G">代码</a> · <a href="./slam-旧检索/摘要.md#p-2606.08284">摘要</a></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.07934">X-OP: Cross-Morphology Whole-Body Teleoperation via MPC Retargeting</a> · <a href="./slam-旧检索/摘要.md#p-2606.07934">摘要</a></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06255">RadiusFPS: Efficient Farthest Point Sampling on CPUs and GPUs via Spherical Voxel Pruning</a> · <a href="./slam-旧检索/摘要.md#p-2606.06255">摘要</a></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06250">Breaking Time: A Fully Gaussian Framework for Distributed and Continuous-Time SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2606.06250">摘要</a></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04853">Teaching Robots to Say &#x27;I Don&#x27;t Know&#x27; : SENTINEL for Uncertainty-Aware SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2606.04853">摘要</a></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04618">BPDA-GMM: Bayesian Probabilistic Data Association via Gaussian Mixture Models for Semantic SLAM</a> · <a href="https://github.com/thanhnguyencanh/BPDA-SLAM">代码</a> · <a href="./slam-旧检索/摘要.md#p-2606.04618">摘要</a></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03989">PixVOD: Pixel-Distributed Direct Visual Odometry and Depth Estimation</a> · <a href="./slam-旧检索/摘要.md#p-2606.03989">摘要</a></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01605">Embedding Semantic Risk into Distance Fields and CBFs for Online Monocular Safe Control</a> · <a href="./slam-旧检索/摘要.md#p-2606.01605">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-05">2026-05 · 28 篇</h2>

[展开本月摘要 · 28 篇](./slam-旧检索/摘要.md#m-2026-05)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.31</td><td><a href="https://arxiv.org/pdf/2606.00936">One Channel to Rule Them All: Rethinking Input Representation for Visual Place Recognition</a> · <a href="./slam-旧检索/摘要.md#p-2606.00936">摘要</a></td></tr>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00825">SuperMemory-VQA: An Egocentric Visual Question-Answering Benchmark for Long-Horizon Memory</a> · <a href="./slam-旧检索/摘要.md#p-2606.00825">摘要</a></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2606.00307">ScaRF-SLAM: Scale-Consistent Reconstruction with Feed-Forward Models and Classical Visual SLAM</a> · <a href="./slam-旧检索/摘要.md#p-2606.00307">摘要</a></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2606.00248">Geodesic Flow Matching for Denoising High-Dimensional Structured Representations</a> · <a href="https://github.com/kremHabashy/CleanupSSP">代码</a> · <a href="./slam-旧检索/摘要.md#p-2606.00248">摘要</a></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30617">Exploiting Chordal Sparsity for Globally Optimal Estimation with Factor Graphs</a> · <a href="https://github.com/borglab/gtsam">代码</a> · <a href="./slam-旧检索/摘要.md#p-2605.30617">摘要</a></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30488">CoMo3R-SLAM: Collaborative Monocular Dense SLAM with Learned 3D Reconstruction Priors for Outdoor Multi-Agent Systems</a> · <a href="./slam-旧检索/摘要.md#p-2605.30488">摘要</a></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28172">Provably Guaranteed Polytopic Uncertainty Quantification for SLAM</a> · <a href="https://github.com/LIAS-CUHKSZ/Polytopic-SLAM-Uncertainty-Quantification">代码</a> · <a href="./slam-旧检索/摘要.md#p-2605.28172">摘要</a></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28048">SAFEVPR: Patch-Based Conformal Verification for Safe Cross-Condition Sequence Visual Place Recognition</a> · <a href="https://github.com/Hasar12139/SafeVPR">代码</a> · <a href="./slam-旧检索/摘要.md#p-2605.28048">摘要</a></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.27952">Con-DSO: Learning Short-Horizon Consistency Priors for RGB-D Direct Sparse Odometry</a> · <a href="./slam-旧检索/摘要.md#p-2605.27952">摘要</a></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.19257">PRISM-SLAM: Probabilistic Ray-Grounded Inference for Scale-aware Metric SLAM</a> · <a href="https://prismslam-cmd.github.io/prismslam_pr/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2605.19257">摘要</a></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.27644">Trinity: Unifying Class-Agnostic Terrain and Semantic Segmentation for Unstructured Outdoor Environments by Leveraging Synthetic Data</a> · <a href="./slam-旧检索/摘要.md#p-2605.27644">摘要</a></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26915">Gaussian Process-Based Extended Object Estimation for 6G ISAC at Millimeter-Wave Frequencies</a> · <a href="./slam-旧检索/摘要.md#p-2605.26915">摘要</a></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25646">G-DRAGON: Geospatial Reasoning and Dynamic Planning for Retrieval-Augmented Outdoor Navigation</a> · <a href="./slam-旧检索/摘要.md#p-2605.25646">摘要</a></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25239">FusionCore: A 23-State Unscented Kalman Filter for IMU, Wheel Encoder, GPS, and Visual SLAM Fusion in ROS 2</a> · <a href="https://github.com/manankharwar/fusioncore">代码</a> · <a href="./slam-旧检索/摘要.md#p-2605.25239">摘要</a></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25051">A Decentralized LiDAR-SLAM System with Certifiably Optimal Pose Graph Optimization</a> · <a href="./slam-旧检索/摘要.md#p-2605.25051">摘要</a></td></tr>
<tr><td>2026.05.23</td><td><a href="https://arxiv.org/pdf/2605.24604">LC-Flow: Learning Local Continuous Optical Flow and Confidence from events</a> · <a href="./slam-旧检索/摘要.md#p-2605.24604">摘要</a></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22890">Extending Deep Event Visual Odometry with Sparse Point-Cloud Export</a> · <a href="./slam-旧检索/摘要.md#p-2605.22890">摘要</a></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.20917">SubTGraph: Large-Scale Subterranean Environment Synthesis with Controllable Topological Variability for Robotic Autonomy Validation</a> · <a href="https://github.com/LTU-RAI/SubTGraph.git">代码</a> · <a href="./slam-旧检索/摘要.md#p-2605.20917">摘要</a></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19797">Depth2Pose: A Pose-Based Benchmark for Monocular Depth Estimation without Ground-Truth Depth</a> · <a href="https://kocurvik.github.io/depth2pose">代码</a> · <a href="./slam-旧检索/摘要.md#p-2605.19797">摘要</a></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19701">Multi-Session Ground Texture SLAM in Low-Dynamic Environments</a> · <a href="./slam-旧检索/摘要.md#p-2605.19701">摘要</a></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19556">EpiDiffVO: Geometry-Aware Epipolar Diffusion for Robust Visual Odometry</a> · <a href="./slam-旧检索/摘要.md#p-2605.19556">摘要</a></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19213">Smartphone-based Circular Plot Sampling for Forest Inventory</a> · <a href="./slam-旧检索/摘要.md#p-2605.19213">摘要</a></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2605.18385">Towards Ubiquitous Mapping and Localization for Dynamic Indoor Environments</a> · <a href="./slam-旧检索/摘要.md#p-2605.18385">摘要</a></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2605.16981">Rethinking the State Update Gate for Long-Sequence Recurrent 3D Reconstruction</a> · <a href="./slam-旧检索/摘要.md#p-2605.16981">摘要</a></td></tr>
<tr><td>2026.05.15</td><td><a href="https://arxiv.org/pdf/2605.15496">LAPS: Improving Incremental LiDAR Mapping using Active Pooling and Sampling for Neural Distance Fields</a> · <a href="https://github.com/dongjae0107/LAPS">代码</a> · <a href="./slam-旧检索/摘要.md#p-2605.15496">摘要</a></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13741">LEXI-SG: Monocular 3D Scene Graph Mapping with Room-Guided Feed-Forward Reconstruction</a> · <a href="https://ori-drs.github.io/lexisg-web/">代码</a> · <a href="./slam-旧检索/摘要.md#p-2605.13741">摘要</a></td></tr>
<tr><td>2026.05.08</td><td><a href="https://arxiv.org/pdf/2605.07885">AERO-VIS: Asynchronous Event-based Real-time Onboard Visual-Inertial SLAM</a> · <a href="https://ethz-mrl.github.io/AERO-VIS">代码</a> · <a href="./slam-旧检索/摘要.md#p-2605.07885">摘要</a></td></tr>
<tr><td>2026.05.06</td><td><a href="https://arxiv.org/pdf/2605.04806">Dr-PoGO: Direct Radar Pose-Graph Optimization</a> · <a href="https://github.com/utiasASRL/dr_pogo">代码</a> · <a href="./slam-旧检索/摘要.md#p-2605.04806">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
