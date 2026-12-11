# 计算机视觉领域最新论文 (2026.12.12)

> 每日自动更新计算机视觉领域的最新arXiv论文

> 使用说明: [点击查看](./docs/README.md#usage)

<details>
<summary>分类目录</summary>
<ol>
<li><a href='#slam'>SLAM</a></li>
<li><a href='#几何退化与可观测性'>几何退化与可观测性</a></li>
<li><a href='#滤波一致性与过度自信'>滤波一致性与过度自信</a></li>
<li><a href='#气压辅助导航与高度估计'>气压辅助导航与高度估计</a></li>
<li><a href='#vln'>VLN</a></li>
<li><a href='#空间智能'>空间智能</a></li>
</ol>
</details>

<h2 id='slam'>SLAM</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-06</td><td>MVSim-SLAM-Bench: A Simulated LiDAR, Visual and Inertial Benchmark with Exact Trajectory and Map Ground Truth<br><a href='http://arxiv.org/pdf/2611.35334'>论文</a> | <a href='https://github.com/MOLAorg/mvsim_lio_benchmark'>代码</a></td><td>英文摘要节选：Real-world benchmarks for LiDAR-inertial odometry (LIO) score estimators against a reference that is itself an estimate, so centimeter-level discrepancies cannot be attributed to the method,…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-05</td><td>LIVIO: A High-Precision Lidar-Visual-Inertial Odometry via Filtering and Optimization<br><a href='http://arxiv.org/pdf/2612.08793'>论文</a></td><td>英文摘要节选：We propose a synergistic lidar-visual-inertial state estimation system, LIVIO, which achieves high-accuracy and robust localization results. LIVIO is composed of two sub-systems: a lidar-inertial system…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-03</td><td>UC-SLAM: A Multimodal SLAM Framework Integrating 4-D Millimeter-Wave Radar and LiDAR for Adverse Weather and Complex Road Conditions<br><a href='http://arxiv.org/pdf/2612.05393'>论文</a></td><td>本文提出UC-SLAM，一种面向复合恶劣天气、低照度和路面冲击的环境自适应多传感器SLAM框架，通过雷达与LiDAR可靠性协同提升定位建图鲁棒性。
◆提出统一雪剔除策略USP，将距离一致的静态雷达支持设为最高优先否决权，并结合帧级保护调节点集。
◆提出仅残差雷达平面细化RAPR，融合雷达支持与LiDAR平面法向评估位姿残差，同时在持久地图中保留LiDAR平面参数。
◆提出天气自适应雷达加权WARW，用静态回波比自质量因子缩放雷达残差，静态支持不足时降至数值下限。
◆引入视觉语言模型VLM，根据RGB图像选择场景相关传感器设置。
实验在14个DIDLM序列和6个NTU4DRadLM常规序列验证，DIDLM平均平移ATE RMSE为7.86m，优于Fast-LiVO2的9.32m，并生成更清晰雨景地图。</td></tr>
<tr><td>2026-12-03</td><td>FAST-LIVO-RS:Rolling-Shutter Aware LiDAR-Inertial-Visual Odometry<br><a href='http://arxiv.org/pdf/2611.40722'>论文</a></td><td>本文提出FAST-LIVO-RS，一种滚动快门感知的直接LiDAR-惯性-视觉里程计，用于消除RS图像按全局快门处理时产生的行相关几何不一致，并改善快速运动下的光度优化、点云着色与鲁棒性。
◆在序贯ESIKF中引入自适应状态增广，依据角/线加速度在IMU传播中动态插入克隆状态，形成运动自适应分段线性轨迹以刻画帧内运动。
◆提出行一致直接视觉更新，通过固定点行时间投影并将雅可比分配至克隆段端点，使每个光度残差在正确的行特定相机位姿处线性化。
◆设计RS一致的视觉地图管理，使patch维护与参考帧更新遵循行特定RS几何而非单一末端位姿假设。
在自采RS数据集和四个GrandTour任务上，结合同步RS/GS相机对比与三维重建验证，行时间建模提升了RS序列鲁棒性，定位与重建质量可与同步GS相机下的FAST-LIVO2相当。</td></tr>
<tr><td>2026-12-02</td><td>DALIO: Degeneracy-Aware, Efficient LiDAR-Inertial Odometry with Adaptive Multi-Resolution Mapping<br><a href='http://arxiv.org/pdf/2611.40511'>论文</a></td><td>DALIO提出一种退化感知且高效的多分辨率LiDAR-惯性里程计框架，旨在复杂环境中实现鲁棒定位并显著降低计算复杂度。◆ 引入退化感知批选择模块，根据实时环境约束评估动态调整扫描配准所用点数，体现“按需计算”思想。◆ 设计退化抑制方法，过滤弱约束方向测量影响，避免退化模式噪声污染状态更新并提升估计稳定性。◆ 提出MultiMap自适应多分辨率建图策略，在保留关键原始点数据的同时选择性细化地图分辨率，降低内存并兼顾大小尺度定位。在公开数据集、多种无人机平台和资源受限嵌入式系统上的实验表明，DALIO保持有竞争力精度，相较FAST-LIO2运行时间最多降低68%，并在多种硬件上保持实时性能。</td></tr>
<tr><td>2026-11-30</td><td>LP-LIL: Tightly-Coupled LiDAR-Inertial Localization on Prior Maps with Landmark-Pair Global Relocalization<br><a href='http://arxiv.org/pdf/2611.41363'>论文</a></td><td>英文摘要节选：Prior-map localization is widely used for mobile robot navigation. However, fast and reliable global localization remains challenging at startup without an initial pose estimate. After…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-11-30</td><td>Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking<br><a href='http://arxiv.org/pdf/2611.40248'>论文</a></td><td>论文提出Holosoma-Tracker，一个面向Unitree G1人形机器人的开放、可复现、可部署全身运动跟踪器。
◆ 开放：仅用五个公开数据集约850小时运动数据训练，并公开代码、检查点和评估协议。
◆ 可复现：以单一固定协议在相同条件下评测自身跟踪器和九个已发布基线。
◆ 可部署：在真实机器人上开展动捕和跨操作者、跨任务遥操作实验，Holosoma-Local实现高吞吐、高成功率遥操作。
◆ 全局增强：Holosoma-Global引入机器人世界位姿，在硬件上将根漂移用动捕降低约10倍、用激光惯性里程计降低约5倍。
其训练配方具有通用性，除PPO外还可训练FastSAC和基于世界模型的SuperMimic。</td></tr>
<tr><td>2026-11-23</td><td>Toward Open Room-Scale Scanning with Consumer LiDAR via Depth-Inertial Odometry<br><a href='http://arxiv.org/pdf/2611.30166'>论文</a></td><td>英文摘要节选：Room scanning with consumer LiDAR today depends on ARKit, whose tracking and map update are a black box: an application receives depth and poses but…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-11-20</td><td>Instant-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Compact Geometry and a Bounded Single-Reference-Frame Map<br><a href='http://arxiv.org/pdf/2611.27633'>论文</a> | <a href='https://github.com/Faker-0714/Instant-LIVO.git'>代码</a></td><td>本文提出Instant-LIVO，一种面向资源受限平台的紧耦合、高速、实时LiDAR-惯性-视觉里程计系统。
◆ 构建基于空间哈希OctVox的紧凑几何地图，并通过缓存辅助的启发式分阶段KNN加速局部邻域检索与平面拟合。
◆ 设计有界单参考帧视觉地图，依据跟踪状态自适应更新参考帧，并采用Schmidt型不确定性感知光度融合保持参考位姿与当前状态的相关性。
◆ 采用IMU预测、LiDAR几何校正、视觉光度校正的顺序多传感器融合流程。
在32个公开基准和自建数据集上，X86与ARM平台均保持有竞争力精度，平均处理速度分别提升约2.3倍和2.1倍，峰值内存降至约1/20和1/13。
结果表明该方法在精度与计算效率上优于现有LIO和LIVO基线，适合资源受限平台部署。</td></tr>
<tr><td>2026-11-17</td><td>Pelorus: Resource-Aware Lidar-Inertial Odometry<br><a href='http://arxiv.org/pdf/2611.22850'>论文</a></td><td>英文摘要节选：Lidar-inertial odometry (LIO) has an efficiency problem. High-resolution lidars produce millions of points per second that must be processed online on the resource-constrained hardware of…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-11-17</td><td>DGV-DLIVO: Degeneracy-Guided Visual Fusion for Direct LiDAR-Inertial-Visual Odometry in Degenerate Tunnel Environments<br><a href='http://arxiv.org/pdf/2611.22385'>论文</a> | <a href='https://github.com/0RayZhang0/DGV-DLIVO'>代码</a></td><td>本文提出DGV-DLIVO，一种面向极端隧道环境的退化引导视觉融合直接LiDAR-惯性-视觉里程计，核心是将LiDAR退化方向作为主动引导信号，而非仅把视觉当作通用互补传感器。
◆利用LiDAR退化方向主动确定信息量更高的视觉区域，并建立LiDAR锚定的视觉关联。
◆仅将视觉约束引入缺失的运动子空间，同时自适应抑制同方向不可靠LiDAR信息并保留可靠几何约束。
◆设计子空间选择性融合机制，实现退化方向引导下的LiDAR、惯性与视觉自适应融合。
真实水电隧道实验表明，DGV-DLIVO在车载和手持采集下均保持连续、方向一致的隧道轴向运动估计，40m序列进度比达91.4%，显著优于代表性LIO、LIVO和VIO方法并改善纵向恢复与轨迹稳定性。</td></tr>
<tr><td>2026-11-17</td><td>SE(3)-LIVOM: Adaptive Multi-LiDAR-Inertial-Visual Odometry and Mapping<br><a href='http://arxiv.org/pdf/2611.22047'>论文</a> | <a href='https://github.com/url-kaist/se3-livom-comfort'>代码</a></td><td>SE(3)-LIVOM是IROS 2026 COMFORT挑战赛总冠军方案，面向GrandTour数据集中坍塌建筑、工地和雪地等复杂场景，实现双LiDAR、单相机和IMU的实时里程计与建图。
◆ 将SE(3)-LIO前端扩展到多LiDAR与相机融合，并引入自适应下采样，使每帧扫描处理时间在场景内外均保持约35 ms。
◆ 提出在线后端，通过子图上的平面BA和增量位姿图优化来纠正漂移。
◆ 采用单一配置覆盖全部测试场景，在六个场景上取得平均ATE 1.40 cm，并开源代码。
整体上，该系统在复杂腿式机器人场景中兼顾了实时性、多传感器鲁棒性和高精度建图。</td></tr>
<tr><td>2026-11-15</td><td>M-CROSS: A Multisensor Simulation Dataset for SLAM across Water--Land Transitions<br><a href='http://arxiv.org/pdf/2611.19765'>论文</a></td><td>本文提出M-CROSS，据称是首个面向连续水陆过渡场景SLAM的多传感器仿真数据集与评测基准。
◆ 构建跨陆地、过渡和水下阶段的多传感器同步仿真数据，包含LiDAR、声呐、双目相机、IMU、DVL、深度测量及6DoF位姿真值。
◆ 提供逐传感器介质状态标注和介质相关传感器退化模型，用于刻画水陆过渡引起的传感器特性突变与失效。
◆ 设计过渡感知评测协议，包括轨迹完成率TCR、分段绝对位姿误差PW-APE、过渡终点误差TEE和过渡生存期TSP。
◆ 基于6种代表性SLAM系统的实验揭示现有方法在全水陆过渡中易出现过渡性漂移、轨迹不连续和跟踪失败。
该数据集已公开，可作为跨水陆SLAM定位鲁棒性与连续性的基准。</td></tr>
<tr><td>2026-11-12</td><td>CT-SGAL-LIO: Causal Continuous Time Refinement of Discrete LiDAR Inertial Odometry<br><a href='http://arxiv.org/pdf/2611.16918'>论文</a></td><td>英文摘要节选：State-of-the-art LiDAR-inertial odometry methods, including those on richer state manifolds, achieve strong global accuracy, yet their pose stream alternates between propagation and correction and can…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-11-12</td><td>AgriSense: Vision-Language Decision Support and Robotic Intervention in a Virtual Greenhouse Copy title<br><a href='http://arxiv.org/pdf/2611.16752'>论文</a></td><td>英文摘要节选：Autonomous greenhouse management increasingly requires robotic systems that integrate perception, navigation, environmental regulation, and plant-level intervention. This paper presents AgriSense, a framework combining an Isaac…...[摘要不完整，待更新]</td></tr>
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
<tr><td>2026-12-08</td><td>HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning<br><a href='http://arxiv.org/pdf/2612.12609'>论文</a></td><td>英文摘要节选：This article introduces HU2NUT, a hierarchical deep reinforcement learning (H-DRL) framework for HUman-aware HUmanoid Navigation over Uneven Terrain. Conventional humanoid navigation frameworks plan motions on…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>Spatiotemporal Synchronisation of an Onboard Multisensor System for Railway Perception and Mapping<br><a href='http://arxiv.org/pdf/2612.12579'>论文</a></td><td>本文提出一套机车载相机、LiDAR、惯导与导航多传感器系统，通过时间戳关联并统一注册到Livox Avia LiDAR坐标系，用于铁路感知与建图。
◆ 采用PTP将相机和LiDAR时钟同步至GNSS时间基准，并将独立计时的导航单元时间戳转换为UTC，实现跨源数据精确关联。
◆ 设计机械臂棋盘格相机内参标定、双LiDAR扫描匹配对齐，并利用标准轨距约束初始LiDAR-相机外参。
◆ 提出仅1.65百万参数的LightCalibNet，以多尺度跨模态匹配和置信加权几何优化精化外参。
◆ 在KITTI和OSDaR23上验证，初始扰动达每平移分量0.5米、每旋转矢量分量5度时，三轴平均绝对平移误差分别为0.57和1.72厘米，欧拉角误差为0.04和0.09度。
重载机车约15公里现场试验中，相机/LiDAR与Avia惯导的95分位时间戳差低于2.4毫秒，相机-LiDAR为43.3至47.8毫秒，并重建铁路走廊密集彩色点云地图。</td></tr>
<tr><td>2026-12-08</td><td>SPARE: Learning Safety-Aware Shared Control of Quadrotors<br><a href='http://arxiv.org/pdf/2612.11025'>论文</a></td><td>英文摘要节选：Quadrotor teleoperation in dense, unstructured environments is challenging because pilots must issue velocity commands while continuously managing local collision risk. Shared control can reduce this…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-07</td><td>A2CFlow: Range-Aware Rectified Flow for Efficient Adverse-Weather LiDAR Restoration<br><a href='http://arxiv.org/pdf/2612.10841'>论文</a></td><td>英文摘要节选：Adverse weather degrades LiDAR measurements nonuniformly, leaving distant regions and missing-return locations weakly constrained by the corrupted observation. Effective restoration must therefore suppress weather-induced clutter…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-07</td><td>D2-OGM: Dual-Domain Occupancy Grid Mapping<br><a href='http://arxiv.org/pdf/2612.10783'>论文</a></td><td>英文摘要节选：Occupancy grid mapping for LiDAR has to handle two different domains. The measurements are typically generated as range returns along angularly sampled rays, while the…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-07</td><td>ScanRepair: Benchmarking Agentic Recovery of Missing Surfaces in LiDAR Scans<br><a href='http://arxiv.org/pdf/2612.10299'>论文</a> | <a href='https://chjx395.github.io/ScanRepair/.}}'>代码</a></td><td>英文摘要节选：LiDAR-based digitization of buildings and indoor spaces often leaves glass and reflective metal structures missing or distorted. Recovering these surfaces requires identifying their physical presence,…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-06</td><td>Probabilistic Geometric Degeneracies in Sampled Data<br><a href='http://arxiv.org/pdf/2612.09787'>论文</a></td><td>英文摘要节选：Geometric degeneracies, such as near-collinear, coplanar, or nearly spherical point configurations, can destabilize geometric algorithms. Under ideal continuous sampling they are rare, but acquired data…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-04</td><td>SwiftCrafter: Convergence-Aware Token Routing for Efficient LiDAR-Guided Driving Scene Reconstruction<br><a href='http://arxiv.org/pdf/2612.07278'>论文</a></td><td>英文摘要节选：High-fidelity driving scene reconstruction relies on photorealistic novel-view supervision, yet existing diffusion-based methods incur substantial computational costs due to uniform denoising across spatial regions, ignoring…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-04</td><td>LiV3R: Unified Feed-Forward Transformer for Universal Registration Across LiDAR and Vision<br><a href='http://arxiv.org/pdf/2612.07129'>论文</a></td><td>英文摘要节选：This paper presents LiV3R, a unified feed-forward registration model that supports both RGB camera and LiDAR inputs. LiV3R builds upon MapAnything, a feed-forward transformer-based 3D…...[摘要不完整，待更新]</td></tr>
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
