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
<tr><td>2026-12-06</td><td>MVSim-SLAM-Bench: A Simulated LiDAR, Visual and Inertial Benchmark with Exact Trajectory and Map Ground Truth<br><a href='http://arxiv.org/pdf/2611.35334'>论文</a> | <a href='https://github.com/MOLAorg/mvsim_lio_benchmark'>代码</a></td><td>MVSim-SLAM-Bench 提供由仿真器直接给出的轨迹和地图真值，包含 15 个室内外环境、30 条累计 20.1 公里的轨迹，并在相同运动条件下比较不同传感器和噪声模型。<br>
◆ 评估表明，相比单一高斯测距噪声，真实感更强的误差模型使三种 LIO 方法的绝对位姿误差增加约三分之一。<br>
◆ LIO 失效集中在空旷场地和隧道，LVIO 恢复了低速隧道序列的跟踪。</td></tr>
<tr><td>2026-12-05</td><td>LIVIO: A High-Precision Lidar-Visual-Inertial Odometry via Filtering and Optimization<br><a href='http://arxiv.org/pdf/2612.08793'>论文</a></td><td>LIVIO 将基于迭代误差状态卡尔曼滤波的激光惯性子系统与基于非线性优化的视觉惯性子系统结合。<br>
◆ 激光端使用中点积分传播状态与协方差，并用 NDT 和子地图进行配准。<br>
◆ 视觉端在因子图中引入激光惯性里程计先验及约束三维运动与二维投影一致性的特征速度因子。<br>
◆ 作者报告各测试数据集上的相对位姿误差低于 0.253 米、耗时低于 60 毫秒。</td></tr>
<tr><td>2026-12-03</td><td>UC-SLAM: A Multimodal SLAM Framework Integrating 4-D Millimeter-Wave Radar and LiDAR for Adverse Weather and Complex Road Conditions<br><a href='http://arxiv.org/pdf/2612.05393'>论文</a></td><td>本文提出UC-SLAM，一种面向复合恶劣天气、低照度和路面冲击的环境自适应多传感器SLAM框架，通过雷达与LiDAR可靠性协同提升定位建图鲁棒性。<br>
◆提出统一雪剔除策略USP，将距离一致的静态雷达支持设为最高优先否决权，并结合帧级保护调节点集。<br>
◆提出仅残差雷达平面细化RAPR，融合雷达支持与LiDAR平面法向评估位姿残差，同时在持久地图中保留LiDAR平面参数。<br>
◆提出天气自适应雷达加权WARW，用静态回波比自质量因子缩放雷达残差，静态支持不足时降至数值下限。<br>
◆引入视觉语言模型VLM，根据RGB图像选择场景相关传感器设置。<br>
实验在14个DIDLM序列和6个NTU4DRadLM常规序列验证，DIDLM平均平移ATE RMSE为7.86m，优于Fast-LiVO2的9.32m，并生成更清晰雨景地图。</td></tr>
<tr><td>2026-12-03</td><td>FAST-LIVO-RS:Rolling-Shutter Aware LiDAR-Inertial-Visual Odometry<br><a href='http://arxiv.org/pdf/2611.40722'>论文</a></td><td>本文提出FAST-LIVO-RS，一种滚动快门感知的直接LiDAR-惯性-视觉里程计，用于消除RS图像按全局快门处理时产生的行相关几何不一致，并改善快速运动下的光度优化、点云着色与鲁棒性。<br>
◆在序贯ESIKF中引入自适应状态增广，依据角/线加速度在IMU传播中动态插入克隆状态，形成运动自适应分段线性轨迹以刻画帧内运动。<br>
◆提出行一致直接视觉更新，通过固定点行时间投影并将雅可比分配至克隆段端点，使每个光度残差在正确的行特定相机位姿处线性化。<br>
◆设计RS一致的视觉地图管理，使patch维护与参考帧更新遵循行特定RS几何而非单一末端位姿假设。<br>
在自采RS数据集和四个GrandTour任务上，结合同步RS/GS相机对比与三维重建验证，行时间建模提升了RS序列鲁棒性，定位与重建质量可与同步GS相机下的FAST-LIVO2相当。</td></tr>
<tr><td>2026-12-02</td><td>DALIO: Degeneracy-Aware, Efficient LiDAR-Inertial Odometry with Adaptive Multi-Resolution Mapping<br><a href='http://arxiv.org/pdf/2611.40511'>论文</a></td><td>DALIO提出一种退化感知且高效的多分辨率LiDAR-惯性里程计框架，旨在复杂环境中实现鲁棒定位并显著降低计算复杂度。<br>
◆ 引入退化感知批选择模块，根据实时环境约束评估动态调整扫描配准所用点数，体现“按需计算”思想。<br>
◆ 设计退化抑制方法，过滤弱约束方向测量影响，避免退化模式噪声污染状态更新并提升估计稳定性。<br>
◆ 提出MultiMap自适应多分辨率建图策略，在保留关键原始点数据的同时选择性细化地图分辨率，降低内存并兼顾大小尺度定位。在公开数据集、多种无人机平台和资源受限嵌入式系统上的实验表明，DALIO保持有竞争力精度，相较FAST-LIO2运行时间最多降低68%，并在多种硬件上保持实时性能。</td></tr>
<tr><td>2026-11-30</td><td>LP-LIL: Tightly-Coupled LiDAR-Inertial Localization on Prior Maps with Landmark-Pair Global Relocalization<br><a href='http://arxiv.org/pdf/2611.41363'>论文</a></td><td>LP-LIL 以迭代误差状态卡尔曼滤波紧耦合 IMU 与扫描到地图的观测。<br>
◆ 机器人离开先验地图覆盖区时切换到局部 LIO，重返地图后以地标对相对几何和关联平面法向完成全局重定位。<br>
◆ 六条地图覆盖完整的序列上，位置 RMSE 较松耦合方法降低 40.5%。<br>
◆ 测试中的 13 次离图后均恢复地图约束，重定位成功率较三角描述子基线从 67.9% 提高至 95.5%。</td></tr>
<tr><td>2026-11-30</td><td>Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking<br><a href='http://arxiv.org/pdf/2611.40248'>论文</a></td><td>论文提出Holosoma-Tracker，一个面向Unitree G1人形机器人的开放、可复现、可部署全身运动跟踪器。<br>
◆ 开放：仅用五个公开数据集约850小时运动数据训练，并公开代码、检查点和评估协议。<br>
◆ 可复现：以单一固定协议在相同条件下评测自身跟踪器和九个已发布基线。<br>
◆ 可部署：在真实机器人上开展动捕和跨操作者、跨任务遥操作实验，Holosoma-Local实现高吞吐、高成功率遥操作。<br>
◆ 全局增强：Holosoma-Global引入机器人世界位姿，在硬件上将根漂移用动捕降低约10倍、用激光惯性里程计降低约5倍。<br>
其训练配方具有通用性，除PPO外还可训练FastSAC和基于世界模型的SuperMimic。</td></tr>
<tr><td>2026-11-23</td><td>Toward Open Room-Scale Scanning with Consumer LiDAR via Depth-Inertial Odometry<br><a href='http://arxiv.org/pdf/2611.30166'>论文</a></td><td>Mobile-LIO 用消费级手机的深度和惯性数据实现可检查的室内扫描流程。<br>
◆ 在七段 ScanNet++ iPhone 记录上均完成跟踪，相对于 ARKit 导出的参考轨迹偏差为 0.2–2.0 米。<br>
◆ 修正后的实现有 14/15 次手机短录制回放跟上了传感器，关键帧处理时间中位数为 18 毫秒。<br>
◆ 三处留出场景的地图距激光网格中位数为 8–17 厘米，修正版在房间尺度的设备端精度尚未实测。</td></tr>
<tr><td>2026-11-20</td><td>Instant-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Compact Geometry and a Bounded Single-Reference-Frame Map<br><a href='http://arxiv.org/pdf/2611.27633'>论文</a> | <a href='https://github.com/Faker-0714/Instant-LIVO.git'>代码</a></td><td>本文提出Instant-LIVO，一种面向资源受限平台的紧耦合、高速、实时LiDAR-惯性-视觉里程计系统。<br>
◆ 构建基于空间哈希OctVox的紧凑几何地图，并通过缓存辅助的启发式分阶段KNN加速局部邻域检索与平面拟合。<br>
◆ 设计有界单参考帧视觉地图，依据跟踪状态自适应更新参考帧，并采用Schmidt型不确定性感知光度融合保持参考位姿与当前状态的相关性。<br>
◆ 采用IMU预测、LiDAR几何校正、视觉光度校正的顺序多传感器融合流程。<br>
在32个公开基准和自建数据集上，X86与ARM平台均保持有竞争力精度，平均处理速度分别提升约2.3倍和2.1倍，峰值内存降至约1/20和1/13。<br>
结果表明该方法在精度与计算效率上优于现有LIO和LIVO基线，适合资源受限平台部署。</td></tr>
<tr><td>2026-11-17</td><td>Pelorus: Resource-Aware Lidar-Inertial Odometry<br><a href='http://arxiv.org/pdf/2611.22850'>论文</a></td><td>Pelorus 用固定容量的多分辨率体素正态分布地图限制内存开销，并以相关性淘汰地图单元、以观测成熟度调节更新，再用迭代等变估计器求解状态。<br>
◆ 在三个公开数据集的五条序列上，十项相对位姿误差指标中有七项最低。<br>
◆ GPU 卸载降低了 CPU 负载，在 Jetson Orin NX 上可处理 10 Hz 的 128 线激光雷达。</td></tr>
<tr><td>2026-11-17</td><td>DGV-DLIVO: Degeneracy-Guided Visual Fusion for Direct LiDAR-Inertial-Visual Odometry in Degenerate Tunnel Environments<br><a href='http://arxiv.org/pdf/2611.22385'>论文</a> | <a href='https://github.com/0RayZhang0/DGV-DLIVO'>代码</a></td><td>本文提出DGV-DLIVO，一种面向极端隧道环境的退化引导视觉融合直接LiDAR-惯性-视觉里程计，核心是将LiDAR退化方向作为主动引导信号，而非仅把视觉当作通用互补传感器。<br>
◆利用LiDAR退化方向主动确定信息量更高的视觉区域，并建立LiDAR锚定的视觉关联。<br>
◆仅将视觉约束引入缺失的运动子空间，同时自适应抑制同方向不可靠LiDAR信息并保留可靠几何约束。<br>
◆设计子空间选择性融合机制，实现退化方向引导下的LiDAR、惯性与视觉自适应融合。<br>
真实水电隧道实验表明，DGV-DLIVO在车载和手持采集下均保持连续、方向一致的隧道轴向运动估计，40m序列进度比达91.4%，显著优于代表性LIO、LIVO和VIO方法并改善纵向恢复与轨迹稳定性。</td></tr>
<tr><td>2026-11-17</td><td>SE(3)-LIVOM: Adaptive Multi-LiDAR-Inertial-Visual Odometry and Mapping<br><a href='http://arxiv.org/pdf/2611.22047'>论文</a> | <a href='https://github.com/url-kaist/se3-livom-comfort'>代码</a></td><td>SE(3)-LIVOM是IROS 2026 COMFORT挑战赛总冠军方案，面向GrandTour数据集中坍塌建筑、工地和雪地等复杂场景，实现双LiDAR、单相机和IMU的实时里程计与建图。<br>
◆ 将SE(3)-LIO前端扩展到多LiDAR与相机融合，并引入自适应下采样，使每帧扫描处理时间在场景内外均保持约35 ms。<br>
◆ 提出在线后端，通过子图上的平面BA和增量位姿图优化来纠正漂移。<br>
◆ 采用单一配置覆盖全部测试场景，在六个场景上取得平均ATE 1.40 cm，并开源代码。<br>
整体上，该系统在复杂腿式机器人场景中兼顾了实时性、多传感器鲁棒性和高精度建图。</td></tr>
<tr><td>2026-11-15</td><td>M-CROSS: A Multisensor Simulation Dataset for SLAM across Water--Land Transitions<br><a href='http://arxiv.org/pdf/2611.19765'>论文</a></td><td>本文提出M-CROSS，据称是首个面向连续水陆过渡场景SLAM的多传感器仿真数据集与评测基准。<br>
◆ 构建跨陆地、过渡和水下阶段的多传感器同步仿真数据，包含LiDAR、声呐、双目相机、IMU、DVL、深度测量及6DoF位姿真值。<br>
◆ 提供逐传感器介质状态标注和介质相关传感器退化模型，用于刻画水陆过渡引起的传感器特性突变与失效。<br>
◆ 设计过渡感知评测协议，包括轨迹完成率TCR、分段绝对位姿误差PW-APE、过渡终点误差TEE和过渡生存期TSP。<br>
◆ 基于6种代表性SLAM系统的实验揭示现有方法在全水陆过渡中易出现过渡性漂移、轨迹不连续和跟踪失败。<br>
该数据集已公开，可作为跨水陆SLAM定位鲁棒性与连续性的基准。</td></tr>
<tr><td>2026-11-12</td><td>CT-SGAL-LIO: Causal Continuous Time Refinement of Discrete LiDAR Inertial Odometry<br><a href='http://arxiv.org/pdf/2611.16918'>论文</a></td><td>CT-SGAL-LIO 在离散 SGal(3) 估计器的近期后验位姿上拟合三次连续轨迹，并以固定小延迟在已观测区间内插值，减少传播与校正交替造成的短时位姿跳变。<br>
◆ 17 条公开序列的测试显示短时运动精度提高，整体轨迹精度基本维持。<br>
◆ 在一段 19.5 分钟实测序列上，后验跳变减少 85.4%，首尾间距仅变化 4.7 毫米。</td></tr>
<tr><td>2026-11-12</td><td>AgriSense: Vision-Language Decision Support and Robotic Intervention in a Virtual Greenhouse Copy title<br><a href='http://arxiv.org/pdf/2611.16752'>论文</a></td><td>AgriSense 将 Isaac Sim 虚拟温室、四足移动操作机器人、激光惯性与视觉感知以及环境调控结合。<br>
◆ 冻结的 DINOv2 和 BERT 编码器与环境读数联合预测控制目标、作业区和是否干预。<br>
◆ 完整模型、去除图像和去除语言的版本在分组测试中均答对 43/44 个区域决策，多模态输入对这一指标的增益尚未得到验证。<br>
◆ 结果限于虚拟温室与离线测试。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='几何退化与可观测性'>几何退化与可观测性</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>Boosting Driving World Models with LiDAR Supervision<br><a href='http://arxiv.org/pdf/2612.17126'>论文</a> | <a href='https://github.com/stephecw/JoLI'>代码</a></td><td>JoLI 是联合生成 RGB 视频和激光雷达距离图的驾驶世界模型，以基于射线的跨模态注意力和轨迹对齐条件提高生成视频的几何一致性与轨迹遵循度。<br>
◆ 训练利用 360 度激光监督，推理可在无激光观测的条件下生成视频。<br>
◆ 在 nuScenes 上，FVD 为 59，平均 ADE 较最强对比基线降低 43%。</td></tr>
<tr><td>2026-12-10</td><td>BriLL: Bridging the Perception Gap in LiDAR Height Maps for Humanoid Locomotion<br><a href='http://arxiv.org/pdf/2612.16671'>论文</a></td><td>本文提出面向人形机器人复杂地形行走的感知运动框架BriLL，旨在弥合真实LiDAR高度图与仿真输入之间的感知差距。<br>
◆设计高度参考不变地形表示，通过减去地图均值消除均匀垂直偏移，并融合高度图与本体感知历史生成策略所需地形表示。<br>
◆引入无噪声高度图重建辅助训练，由解码器从地形表示重建干净高度图，提升表示对噪声和漂移的鲁棒性。<br>
◆构建机载建图管线，融合多帧点云，结合踏面结构引导补全与高频位姿对齐，提高真实高度图几何质量。<br>
仿真中五类地形平均成功率接近理想地图参考，验证感知表示与建图的有效性。<br>
在 full-size 人形机器人上零样本部署单一策略，实现多样地形稳定穿越，并在水坑、夜间低光等挑战条件下保持可靠行走。</td></tr>
<tr><td>2026-12-10</td><td>R2V-LiDARGen: Cross-Embodiment LiDAR Generation from Roadside Infrastructure to Vehicles<br><a href='http://arxiv.org/pdf/2612.14275'>论文</a></td><td>R2V-LiDARGen 从同步的路侧观测合成不同车辆视角的激光点云。<br>
◆ 方法结合几何感知投影、潜空间适配和车载激光生成先验，补全路侧弱观测结构并模拟车载传感器的采样特性。<br>
◆ 在 R2V-Dataset 上，Chamfer 距离为 1.7035，较 RS2AD-LiDAR 和适配后的 RangeLDM 分别降低 2.56% 和 30.34%。</td></tr>
<tr><td>2026-12-09</td><td>Aion: Unified 4D Reconstruction, Tracking, and Forecasting in Continuous Time<br><a href='http://arxiv.org/pdf/2612.15409'>论文</a></td><td>Aion 将带时间戳的 RGB 帧编码为连续时间的四维场景，通过联合建模相机与物体运动，支持输入时刻、帧间和未来时刻的三维查询。<br>
◆ 模型可利用异步激光观测学习帧间运动，在稀疏编码的长视频上改善跟踪。<br>
◆ 在帧外公制三维轨迹预测中，作者报告相对最强对比基线约 30% 的提升。</td></tr>
<tr><td>2026-12-09</td><td>$π^2$: A Simple Framework for 2D-to-3D Registration<br><a href='http://arxiv.org/pdf/2612.14862'>论文</a> | <a href='https://github.com/DengH293/P2I'>代码</a></td><td>π² 将图像与点云配准转化为逐点回归目标相机坐标，再通过基于 SVD 的闭式刚体对齐恢复相对位姿。<br>
◆ 训练时加入相机射线正则化，为视角差大和观测稀疏的情形提供可见性监督。<br>
◆ 在 KITTI 和 nuScenes 上，配准成功率较 ICL 分别提高 2.47 和 6.72 个百分点，速度约为 25 FPS。</td></tr>
<tr><td>2026-12-09</td><td>SRCE: Sensor-Relative Context Encoding for Ultra-Sparse LiDAR Object Detection<br><a href='http://arxiv.org/pdf/2612.14576'>论文</a></td><td>SRCE 以激光传感器原点和邻近观测面为几何参照，编码目标周围点的支撑、分布和相对高度，再以条件残差融合辅助远距稀疏目标检测。<br>
◆ 在 nuScenes 的 40–50 米、仅有 1–5 个回波的目标上，车辆和行人的正确检出数量分别提高 3.06% 和 10.98%，十类稀疏目标平均 AP 从 7.66% 升至 8.07%。</td></tr>
<tr><td>2026-12-08</td><td>HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning<br><a href='http://arxiv.org/pdf/2612.12609'>论文</a></td><td>HU2NUT 采用两阶段分层强化学习，使人形机器人在人群与不平地形中导航。<br>
◆ 低层将使用地形信息和人体动作样例训练的教师策略蒸馏到仅依赖本体感知的学生策略，高层从连续激光扫描学习导航，再在全身模型上联合训练。<br>
◆ Unitree G1 实机实验验证了仿真策略向硬件迁移的可行性。</td></tr>
<tr><td>2026-12-08</td><td>Spatiotemporal Synchronisation of an Onboard Multisensor System for Railway Perception and Mapping<br><a href='http://arxiv.org/pdf/2612.12579'>论文</a></td><td>本文提出一套机车载相机、LiDAR、惯导与导航多传感器系统，通过时间戳关联并统一注册到Livox Avia LiDAR坐标系，用于铁路感知与建图。<br>
◆ 采用PTP将相机和LiDAR时钟同步至GNSS时间基准，并将独立计时的导航单元时间戳转换为UTC，实现跨源数据精确关联。<br>
◆ 设计机械臂棋盘格相机内参标定、双LiDAR扫描匹配对齐，并利用标准轨距约束初始LiDAR-相机外参。<br>
◆ 提出仅1.65百万参数的LightCalibNet，以多尺度跨模态匹配和置信加权几何优化精化外参。<br>
◆ 在KITTI和OSDaR23上验证，初始扰动达每平移分量0.5米、每旋转矢量分量5度时，三轴平均绝对平移误差分别为0.57和1.72厘米，欧拉角误差为0.04和0.09度。<br>
重载机车约15公里现场试验中，相机/LiDAR与Avia惯导的95分位时间戳差低于2.4毫秒，相机-LiDAR为43.3至47.8毫秒，并重建铁路走廊密集彩色点云地图。</td></tr>
<tr><td>2026-12-08</td><td>SPARE: Learning Safety-Aware Shared Control of Quadrotors<br><a href='http://arxiv.org/pdf/2612.11025'>论文</a></td><td>SPARE 根据局部激光观测与本体状态预测速度修正量，并叠加到飞手指令上辅助四旋翼避障。<br>
◆ 方法在 PPO 中用风险估计约束修正幅度，在碰撞风险与指令忠实度之间取舍。<br>
◆ 600 次仿真试验中，带轻量防护的成功率为 88.0%，移除防护后为 68.3%。<br>
◆ 作者还在实体四旋翼上验证了迁移效果。</td></tr>
<tr><td>2026-12-07</td><td>A2CFlow: Range-Aware Rectified Flow for Efficient Adverse-Weather LiDAR Restoration<br><a href='http://arxiv.org/pdf/2612.10841'>论文</a></td><td>A2CFlow 用单帧恶劣天气激光观测作为条件，通过整流流模型重建距离和反射强度。<br>
◆ 依据测距与回波有效性的调度为远距离、缺失回波等难修复位置分配不同的去噪进程，并将传输蒸馏为少步推理模型。<br>
◆ 在 Adverse-KITTI 上改善了重建和下游感知，并在真实恶劣天气扫描中验证了零样本迁移。</td></tr>
<tr><td>2026-12-07</td><td>D2-OGM: Dual-Domain Occupancy Grid Mapping<br><a href='http://arxiv.org/pdf/2612.10783'>论文</a></td><td>D2-OGM 联合优化极坐标射线观测域与笛卡尔鸟瞰占据网格。<br>
◆ 极域前向传感模型保持沿射线的远近顺序，鸟瞰域用几何正则约束占据连续性，两者通过稀疏重叠一致性项连接。<br>
◆ nuScenes 实验显示，联合优化同时改善了占据区域的完整性与对原始扫描的拟合一致性。</td></tr>
<tr><td>2026-12-07</td><td>ScanRepair: Benchmarking Agentic Recovery of Missing Surfaces in LiDAR Scans<br><a href='http://arxiv.org/pdf/2612.10299'>论文</a> | <a href='https://chjx395.github.io/ScanRepair/.}}'>代码</a></td><td>ScanRepair 评测编码智能体能否用多视图 RGB、彩色激光点云和几何工具找回建筑扫描中缺失的玻璃与反光金属表面。<br>
◆ 基准包含八个真实场景，并对比了 18 种智能体配置和传统重建方法。<br>
◆ 智能体可恢复部分缺失面，但仍会漏检表面或给出不准的边界，工具收益也随模型而变。</td></tr>
<tr><td>2026-12-06</td><td>Probabilistic Geometric Degeneracies in Sampled Data<br><a href='http://arxiv.org/pdf/2612.09787'>论文</a></td><td>论文分析采样规律如何改变近共线、共面和近球面等几何退化的发生率。<br>
◆ 作者推导了连续采样下平面近共线三元组的泊松极限，并说明结构化采样可显著放大退化，格点量化可使精确共线和共面以多项式量级出现。<br>
◆ 机载 LiDAR 数据验证了退化放大随噪声水平变化的预测。</td></tr>
<tr><td>2026-12-04</td><td>SwiftCrafter: Convergence-Aware Token Routing for Efficient LiDAR-Guided Driving Scene Reconstruction<br><a href='http://arxiv.org/pdf/2612.07278'>论文</a></td><td>SwiftCrafter 面向激光引导的驾驶场景重建，按视觉 token 的去噪收敛状态动态跳过或恢复扩散 Transformer 计算。<br>
◆ 模态解耦注意力注入像素对齐的 LiDAR 先验，并通过 KV 缓存复用激光特征。<br>
◆ 驾驶数据集实验表明，该方法降低了新视角合成的时延和内存占用，同时维持或提高几何保真度。</td></tr>
<tr><td>2026-12-04</td><td>LiV3R: Unified Feed-Forward Transformer for Universal Registration Across LiDAR and Vision<br><a href='http://arxiv.org/pdf/2612.07129'>论文</a></td><td>LiV3R 在统一前馈模型中支持相机与激光点云的任意配对配准。<br>
◆ 以 RGB-D 生成的伪激光数据预训练，再用少量真实激光数据微调。<br>
◆ 专用编码器联合表示反射强度、几何和稀疏性。<br>
◆ 模型一次前向即可估计相对位姿，在 R³LIVE 数据集上取得与专用方法有竞争力的配准精度。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='滤波一致性与过度自信'>滤波一致性与过度自信</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-03</td><td>Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes<br><a href='http://arxiv.org/pdf/2612.06255'>论文</a></td><td>论文针对弱纹理和几何退化场景中3DGS SLAM相机跟踪不可靠，以及Hessian只反映约束强度而非可靠性、残差相关时易过度自信的问题，提出CR-GS SLAM。<br>
◆构建联合跟踪器，以Gauss-Newton联合优化鲁棒G-ICP残差、地图到帧光度项和恒速运动先验。<br>
◆不直接信任各项Hessian，而用图像块上的cluster-robust sandwich估计器校正信息矩阵，降低相关残差影响方向的置信度。<br>
◆通过配准估计与运动先验间的innovation检验处理全帧共享误差，使各信息源按估计的方向可靠性贡献约束。<br>
在TUM RGB-D和OpenLORIS上，该方法在无结构及自相似环境中降低ATE RMSE，OpenLORIS走廊较GS-ICP SLAM和Spectral GS-SLAM分别最多降69%和21%，ANEES约降2.3倍，并在笔记本GPU上达27 FPS。</td></tr>
<tr><td>2026-10-26</td><td>CoMo3R-SLAM: Collaborative Monocular Dense SLAM with Learned 3D Reconstruction Priors for Outdoor Multi-Agent Systems<br><a href='http://arxiv.org/pdf/2605.30488'>论文</a></td><td>论文提出CoMo3R-SLAM，这是首个针对室外多智能体系统的协作单目密集RGB SLAM系统，解决了传统方法依赖深度传感器以及室外单目SLAM面临尺度歧义与数据关联不可靠的难题。<br>
◆引入学习到的前馈三维重建先验，设计了先验引导的前端，实现单目相机的实时跟踪与局部密集融合。<br>
◆提出基于协调器的密集点图匹配机制，实现了跨智能体的鲁棒验证与闭式Sim(3)规范同步。<br>
◆采用GPU加速的全局光束法平差并结合段级深度优化，从而生成全局一致的度量地图。<br>
该系统无需深度传感器与参数化内参，仅依赖单目RGB即可输出鲁棒约束，在多数据集上精度超越或媲美最先进的RGB-D方法，且能以8FPS实现在线运行。</td></tr>
<tr><td>2026-10-16</td><td>F-LIVO: A Feature-Level Geometric Measurement Framework for LiDAR-Inertial-Visual Odometry<br><a href='http://arxiv.org/pdf/2610.23595'>论文</a></td><td>本文提出F-LIVO，一种基于滤波的LiDAR-惯性-视觉里程计框架，通过视觉点与LiDAR平面间的特征级点到面约束耦合视觉惯性子系统和激光惯性子系统。<br>
◆ 采用特征级点到面约束实现跨模态耦合，避免持续附着稠密光度块或外观属性所带来的存储、关联与更新开销。<br>
◆ 在视觉三角化较弱时，利用局部平面拟合和射线-平面相交从LiDAR地图恢复视觉特征深度，以保持跨模态耦合。<br>
◆ 在LiDAR更新中依据局部平面可靠性自适应缩放点到面残差协方差，减少病态表面上的过自信更新。<br>
该方法依赖稀疏几何特征而非持续维护的稠密光度地图属性，从而保持紧凑的地图表示。<br>
实验表明其在多个公开数据集上具有有竞争力且随序列变化的精度，在退化场景中保持连续估计和较低累计端到端漂移，并在评估资源配置下取得最低平均与峰值CPU占用、最低峰值RSS和最低RSS增长率。</td></tr>
<tr><td>2026-09-22</td><td>You Should Be Properly Scoring Your Odometry<br><a href='http://arxiv.org/pdf/2609.25900'>论文</a></td><td>论文用严格适当评分规则联合评估里程计误差和所报协方差，并提出一种无需真值的单侧配对检验，可揭示两个估计器中至少一个过度自信。<br>
◆ 对四个地面 LIO 滤波器的分析发现，极端案例在公里级误差下仍报告厘米级置信范围。<br>
◆ 作者将过度自信追溯到滤波器高估了激光观测引入的新信息。</td></tr>
<tr><td>2026-09-20</td><td>PRIMO: Prior-Informed Odometry from Human-Motion Tracking for Humanoid Robots<br><a href='http://arxiv.org/pdf/2609.23610'>论文</a> | <a href='https://github.com/Agibot-Spatial-Intelligence/PRIMO'>代码</a></td><td>PRIMO 通过在仿真中跟随多样的重定向人体动作生成里程计监督，扩大人形机器人本体感知训练的运动范围。<br>
◆ 估计器引入物理和对称性先验以约束速度和旋转预测，同时保留粗粒度原始传感上下文。<br>
◆ 在统一实机评估中，各对比领域和指标的平均误差较对应最强外部基线降低 31.6%–61.7%。</td></tr>
<tr><td>2026-09-16</td><td>CAR-EnKF: A Covariance-Adaptive and Recalibrated Ensemble Kalman Filter Framework<br><a href='http://arxiv.org/pdf/2604.17343'>论文</a> | <a href='https://github.com/Shida-Jiang/CAR-EnKF-A-Covariance-Adaptive-and-Recalibrated-Ensemble-Kalman-Filter-Framework}'>代码</a></td><td>CAR-EnKF 在集合均值更新后重新校准所选卡尔曼增益对应的协方差，并按量测非线性加入半正定补偿。<br>
◆ 归一化新息平方反馈在线调节补偿量，线性量测下恢复常规更新。<br>
◆ 特征 SLAM 与 Lorenz–96 实验显示，方法较常规集合卡尔曼滤波降低了 RMSE，低量测噪声时改善尤为明显。</td></tr>
<tr><td>2026-08-30</td><td>VeloBins: Learning Velocity and Its Uncertainty via Bins and Error-Conditioned Gaussian Labels for Aerial Inertial Odometry<br><a href='http://arxiv.org/pdf/2608.29720'>论文</a></td><td>VeloBins 将飞行惯性里程计中的速度回归改为离散区间分类，用分布的均值和方差同时解码速度和不确定性，并以速度误差决定高斯训练标签的宽度。<br>
◆ 四个飞行数据集上，相比最强基线，速度、相对轨迹和绝对轨迹误差分别降低 3%–27%、8%–40% 和 6%–53%，并获得更好的一致性指标。</td></tr>
<tr><td>2026-08-30</td><td>A Sliding Window Filter on the Galilean Group for Consistent Aided Inertial Navigation with Unknown Measurement Delays<br><a href='http://arxiv.org/pdf/2608.29514'>论文</a></td><td>论文在特殊伽利略群上联合估计辅助惯导的状态与未知恒定量测延迟。<br>
◆ 单次量测存在延迟变化可由状态变化抵消的精确对称性，逐条更新会在不可观测方向引入虚假信息。<br>
◆ 作者用滑窗保留近期状态并联合施加多个时刻的延迟量测，仿真显示短窗口也能明显改善估计一致性。</td></tr>
<tr><td>2026-08-11</td><td>When Your State Estimator Has Lost The Plot: Detecting Estimator Failures Via Spectral Analysis<br><a href='http://arxiv.org/pdf/2608.10623'>论文</a></td><td>论文通过近期速度估计的频域功率分布诊断里程计失效，可使用功率、带宽和谱熵等指标。<br>
◆ 方法在搭载视觉惯性、激光惯性和雷达惯性里程计的户外飞行数据上评估，检测到 51%–58% 的已标注故障，精确率为 60%–84%。</td></tr>
<tr><td>2026-07-10</td><td>Iterated Invariant EKF for 3D Landmark-Aided Inertial Navigation<br><a href='http://arxiv.org/pdf/2607.00145'>论文</a></td><td>作者将迭代不变扩展卡尔曼滤波器用于三维地标辅助惯导，以缓解经典 SO(3) 滤波器在不可观测方向上的虚假信息和过度自信。<br>
◆ 低噪声条件下，迭代更新约束估计状态和不确定性分别位于观测状态流形及其切空间。<br>
◆ 仿真中，精度和一致性均优于 SO(3)-EKF、其迭代版本及普通 IEKF。</td></tr>
<tr><td>2026-06-17</td><td>Observability and Consistency Analysis for Visual-Inertial Navigation with Anchored Feature Parameterizations<br><a href='http://arxiv.org/pdf/2606.19307'>论文</a></td><td>论文证明锚定地标参数化下，视觉惯性导航的不可观子空间与估计地标状态无关，但仍受估计导航状态影响，因此另提出两种一致性改进。<br>
◆ 仿真中锚定表示优于全局地标表示，差初始化时尤为明显。<br>
◆ TUM-VI 实验中，仅采用锚定表示即可达到采用一致性修正的全局地标方法的相近表现。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='气压辅助导航与高度估计'>气压辅助导航与高度估计</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-09</td><td>WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation<br><a href='http://arxiv.org/pdf/2612.14306'>论文</a> | <a href='https://github.com/Hyunho111/WOLF'>代码</a></td><td>WOLF提出一种单目视觉轮速里程计，将观测到的地面表面引入轮式预积分，以解决轮编码器缺少roll和pitch测量所导致的垂直漂移。系统利用单目度量深度基础模型在每个关键帧获取地面观测，并将其表示为沿行驶路径的地面法向场。通过该法向场的路径导数，WOLF将SE(2)轮式增量提升为SE(3)，从而在轮式积分中显式考虑地形变化。<br>
◆将观测地面融入轮预积分，直接补偿复杂地形下的垂直漂移。<br>
◆利用基础模型度量深度生成关键帧地面观测，并构建沿路径的地面法向场。<br>
◆利用地面法向场的路径导数，将SE(2)轮增量提升为SE(3)运动。<br>
实验表明，在相同前端和估计器下，WOLF在城市子集上将平均RPEz降低18.3%，并在两个公开数据集上取得最低平移误差且保持实时运行。</td></tr>
<tr><td>2026-11-25</td><td>CADENCE: Sensor-GroundedWorld-Consistent Gaussian SLAM for Collaborative Mobile Reconstruction<br><a href='http://arxiv.org/pdf/2611.34549'>论文</a></td><td>CADENCE是面向消费级手机协同室内重建的协作高斯SLAM系统，核心是将“发现跨设备匹配”与“决定是否及如何用对等观测更新地图”分离。<br>
◆提出传感器锚定的区域记忆，综合外观、相对位姿、重力、气压高度和观测质量排序候选区域，实现更可靠的跨设备匹配。<br>
◆引入确定性几何验证和可选物理检查，在匹配被采纳前过滤错误关联，将假链接率控制在0.5%以下。<br>
◆采用基于线索的分离置信度，分别控制观测对位姿约束、几何、外观和记忆的贡献，使颜色不可靠时仍有用的深度能参与建图。<br>
◆保持本地跟踪与建图、验证和联网过程隔离，降低单个差贡献者或错误匹配对共享高斯地图的破坏。<br>
实验在8个未参与记忆训练的Matterport3D房屋上取得0.95至0.97的AUROC，将八种退化下的平均PSNR损失从2.66降至1.05 dB，并在12个留出iPhone扫描上实现6.98 cm平均绝对轨迹误差，精化地图渲染质量优于基线。</td></tr>
<tr><td>2026-11-18</td><td>Proprioceptive Simultaneous Base and Terrain Elevation Estimation for Legged Robot Locomotion<br><a href='http://arxiv.org/pdf/2611.24310'>论文</a></td><td>针对视觉退化环境下腿足机器人仅靠本体感知时垂直漂移严重、全局位置与偏航不可观的问题，论文提出将地形本身作为持久性本体感知地标，用足端高度测量锚定垂直轴。<br>
◆ 提出实时开源框架SBEE，将浮动基座估计的LI-EKF与栅格高程图双向耦合，形成以地形高程替代路标的类SLAM闭环。<br>
◆ 稳定足接触以不确定性感知方式插入高度样本，已映射栅格再作为不确定性加权垂直伪测量反馈，起到类似回环约束的作用。<br>
◆ LI-EKF采用运动学速度测量而非逐腿接触模型增广状态，使状态维数与机器人腿数无关。<br>
◆ 在MuJoCo四足、双足平台及ANYmal-D GrandTour约296米数据上验证，绝对轨迹误差较三种先进本体感知估计器中的最佳结果降低22.1%。</td></tr>
<tr><td>2026-11-17</td><td>Pressure Drop: Gravity Vector Estimation from a Distributed Barometric Pressure Sensor Array<br><a href='http://arxiv.org/pdf/2611.23120'>论文</a></td><td>本文提出利用分布式气压传感器阵列的高度测量直接观测重力向量方向，而非依赖惯性等间接估计。<br>
◆ 建立了重力向量估计噪声的理论分析，并通过大量实验数据验证。<br>
◆ 评估了传感器间距对重力向量估计精度的影响。<br>
◆ 在半静态场景中实现了倾斜估计中位误差0.87度的结果。<br>
◆ 与基于IMU的先进方法对比，在高动态场景中性能相近，并在加速度计饱和的特定情况下更优。<br>
◆ 通过集成到ICP算法中，展示了该方法在机器人系统中的潜在应用价值。</td></tr>
<tr><td>2026-11-14</td><td>Long-Horizon Causal Inertial Odometry in Multistory Buildings<br><a href='http://arxiv.org/pdf/2611.19387'>论文</a></td><td>本文针对多层建筑内电梯/扶梯长时巡航导致步态激励消失、瞬时速度短窗不可观测及垂直位移系统性低估的问题，提出长时因果惯性里程计框架。<br>
◆提出Local-Token Causal Attention（LTCA），将每1 s惯性窗口压缩为1 Hz运动token，并在有界60 s因果缓存中持续保持起始事件建立的运动状态。<br>
◆设计可插拔气压计分支，在线时以局部差分高度观测为垂直通道提供直接高程约束。<br>
◆采用在线/回退成对条件训练，使气压计在训练中正则化两种推理模式共享的表示。<br>
◆构建MSIO九个建筑基准并验证：在线气压下RoNIN/TLIO在Seen/Unseen的ATE-3D为2.83/4.18 m与2.44/5.12 m；禁用气压回退纯惯性为3.24/4.28 m与2.64/5.23 m，仍低于所有原生短窗基线。<br>
◆在公开RoNIN和TLIO基准上进一步验证框架有效性。</td></tr>
<tr><td>2026-11-02</td><td>A Tightly Coupled Magnetic-Inertial SLAM System for Field Robots<br><a href='http://arxiv.org/pdf/2611.03106'>论文</a></td><td>论文提出MISLAM，一种面向野外机器人的紧耦合磁惯性SLAM系统，仅使用IMU和九磁强计阵列，不依赖外部里程计或平台特定运动假设。<br>
◆ 将惯性导航模型与局部多项式磁场模型结合，用于短时运动估计。<br>
◆ 引入全局高斯过程磁场模型，并通过误差状态卡尔曼滤波进行漂移校正。<br>
◆ 实现磁惯性紧耦合SLAM框架，可在GNSS拒止及视觉、激光退化条件下提供不依赖可见性的定位补充。<br>
◆ 在三个室内手持数据集上验证，总端点闭合误差较磁惯性里程计降低45.7%至78.0%。<br>
在弱光条件下视觉惯性里程计失效后，MISLAM仍能维持跟踪，水平闭合误差为0.332米，但垂直漂移仍是局限。</td></tr>
<tr><td>2026-10-27</td><td>SVIn+: Multi-Modal Framework for Robust Underwater State Estimation using 3D Sonar, Visual-Inertial, Water-Pressure, and DVL<br><a href='http://arxiv.org/pdf/2610.36454'>论文</a> | <a href='https://cmburgul.github.io/projects/svin+/'>代码</a></td><td>本文提出SVIn+，一个面向AUV鲁棒状态估计的多传感器融合框架，集成IMU、相机、水压传感器、DVL与紧凑型3D声纳。<br>
◆ 在开源视觉惯性SLAM系统SVIn基础上，将水压与DVL测量紧耦合引入非线性优化，提升状态估计精度与鲁棒性。<br>
◆ 针对3D声纳提出层次化架构，将KISS-ICP解耦前端输出作为相对位姿因子接入因子图，在利用声学结构信息的同时保持计算效率。<br>
◆ 通过沉船与珊瑚礁现场部署验证了漂移抑制和全局一致性，并公开代码与数据集以促进水下多模态融合研究。</td></tr>
<tr><td>2026-10-04</td><td>GR-LIO: A Local Ground-Aware LiDAR-Inertial Odometry System Using Body-to-Ground Height<br><a href='http://arxiv.org/pdf/2610.05546'>论文</a></td><td>本文提出一种基于滤波的局部地面感知LiDAR-惯性里程计框架，将局部地平面几何显式引入状态估计以提升定位精度与计算效率。<br>
◆ 采用机器人朝向与body-to-ground高度参数化局部地平面，并在滤波状态估计中连续传播该B-G几何模型。<br>
◆ 利用传播的局部地平面实现高效可靠的地面分割，并将地面点通过点到面几何约束融入滤波更新，提升状态估计精度与效率。<br>
◆ 引入平面运动更新，将传播的局部地平面作为额外几何约束，有效抑制垂直漂移并增强估计鲁棒性。<br>
◆ 针对初始未知的B-G高度设计高效初始化策略，并提出在线校准过程持续细化该高度参数。<br>
在多个公开基准和自采真实场景数据集上实验表明，该方法在定位精度和计算效率上均稳定优于代表性LIO方法。</td></tr>
<tr><td>2026-10-03</td><td>Probabilistic Pedestrian Forecasts from a Handheld Phone: World-Frame Heat Maps, Visual-Inertial Height Drift, and Evaluation without Ground Truth<br><a href='http://arxiv.org/pdf/2610.04736'>论文</a></td><td>系统用手机单目相机和 VIO 把行人检测投影到重力对齐的地面，在世界坐标系跟踪，并通过 U-Net 输出未来位置的概率热图。<br>
◆ 手持测试表明，垂向漂移和用户换层会改变单目位置尺度，利用低通高度维持相机离地高度可以缓解该问题，但在扶梯上存在滞后。<br>
◆ 缺少真值的视频以跟踪器后续原始量测作为预测评估的替代参照。</td></tr>
<tr><td>2026-09-18</td><td>Contact-Constrained Lower-Limb Joint-Offset Calibration for Humanoid Robots<br><a href='http://arxiv.org/pdf/2609.02306'>论文</a></td><td>本文提出一种仅用机载关节编码器和骨盆IMU、在静态双支撑接触下标定人形机器人下肢关节零偏的自包含框架。<br>
◆ 创新点：利用双脚固定时正运动学足间变换应恒定，将12维零偏标定转化为最小化姿态相关离散度的非线性最小二乘。<br>
◆ 创新点：用Hessian特征结构揭示平行俯仰轴旋转耦合及方向残差仅观测俯仰零偏和的可观测性机理，并在A3顺序下以髋roll/yaw激励降低髋pitch耦合、用膝先验锚定弱俯仰链。<br>
◆ 创新点：仿真和实机注入测试验证恢复一致性，足高RMS在A3由4.26降至2.20 mm、A2由8.03降至1.43 mm，并用LiDAR-惯性参考校验俯仰耦合通道。<br>
移除注入俯仰零偏后腿里程计垂直漂移回归LiDAR轨迹。<br>
结果表明少量静态双支撑姿态即可提供接触一致校正，但弱俯仰链中的个体零偏仍依赖先验。</td></tr>
<tr><td>2026-07-14</td><td>Attitude Estimation Using Inertial and Barometric Measurements<br><a href='http://arxiv.org/pdf/2607.13254'>论文</a></td><td>本文针对GNSS拒止和强加速飞行中IMU难以区分重力与惯性加速度、辅助速度传感器可能不可用或退化的问题，提出一种利用气压高度测量提供垂直运动互补信息的姿态估计架构。该方法将气压计信息融入SO(3)上的非线性观测器，以增强姿态估计的准确性和鲁棒性。<br>
◆ 设计确定性Riccati观测器与互补滤波器级联的结构，在一致可观测条件下实现几乎全局渐近稳定，并保持姿态动力学的几何结构。<br>
◆ 提出在SO(3)×R2上演化的非线性观测器，将IMU作为输入、气压计和磁力计作为输出统一建模，在放宽的一致可观测条件下保证局部指数稳定。<br>
作者通过仿真和真实飞行数据验证了所提方法。结果表明，气压计辅助估计是一种轻量、可靠且有效的互补传感方式，适用于最小传感配置，并可替代传统速度测量不可用或退化时的姿态估计方案。</td></tr>
<tr><td>2026-06-12</td><td>ForestBack: Breadcrumb-Based Pedestrian Dead Reckoning for Infrastructure-Free Return Navigation<br><a href='http://arxiv.org/pdf/2606.14421'>论文</a></td><td>本文提出ForestBack，一种无需GPS、Wi-Fi、蓝牙信标或预装基础设施的行人返回导航框架，通过面包屑式PDR记录行走路线并生成反向路径引导。<br>
◆融合加速度步态检测、自适应步长估计、磁力计辅助航向估计、气压高度校正和双向面包屑路径重建，形成基础设施无关的返回导航方法。<br>
◆将用户行走路线编码为可逆的面包屑节点序列，支持反向路径生成与路线保持引导。<br>
◆面向室内避障场景构建包含36次试验、42474个时序样本的数据集，涵盖IMU、磁力计、气压、转向标签、真值轨迹和功耗等数据。<br>
◆实验表明该方法将平均RMSE从1.129米降至0.965米，提升15.76%，终点误差从1.781米降至1.388米，转向事件检测一致性约99.90%。<br>
论文还发布数据集与分析笔记，支持无基础设施PDR返回导航的可复现研究与基准测试。</td></tr>
<tr><td>2026-06-02</td><td>MARIO: Motion-Augmented Real-Time Multi-Sensor Inertial Odometry<br><a href='http://arxiv.org/pdf/2606.02996'>论文</a></td><td>论文提出MARIO，将惯性里程计与人体运动学结合，通过IMU推断的姿态先验为运动跟踪提供物理一致的约束。<br>
◆ 创新性地学习IMU推断的人体姿态先验，并将其嵌入现有惯性里程计架构，以显式建模人体运动动力学并抑制漂移。<br>
◆ 在规模约为先前工作5倍的Nymeria数据集上，该方法将位置漂移最多降低36%，提升了复杂日常活动下的泛化能力。<br>
◆ 提出融合磁力计、气压计和次级IMU等商用AR眼镜轻量传感器的框架，将长期位置漂移最多降低42%，增强鲁棒性与跨运动条件泛化。<br>
总体而言，MARIO统一了人体运动学与多模态轻量传感，为无相机、实时且鲁棒的人体运动跟踪建立了新范式与基准。</td></tr>
<tr><td>2026-05-23</td><td>Elevator-LIO: Robust LiDAR-Inertial Odometry for Multi-Floor Navigation under Elevator-Induced Non-Inertial Motion<br><a href='http://arxiv.org/pdf/2605.24495'>论文</a> | <a href='https://xiaofan4122.github.io/Elevator_LIO_Page/'>代码</a></td><td>本文提出Elevator-LIO，一种面向电梯内非惯性运动、支持机器人跨楼层连续定位的LiDAR-惯性里程计框架。<br>
◆ 建立解耦状态估计模型，分别建模机器人相对电梯运动与电梯自身运动，并嵌入模式依赖的迭代误差状态卡尔曼滤波，在普通环境退化为传统LIO，在电梯环境实现电梯状态传播与约束更新。<br>
◆ 设计电梯模式管理器，利用LiDAR测距统计和估计状态检测进梯、出梯事件。<br>
◆ 在电梯停靠时引入事件触发的零速度与零加速度更新，抑制累计垂直漂移。<br>
◆ 采用自适应体素降采样策略，在环境尺度显著变化时保持有效点数量稳定。<br>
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
<tr><td>2026-12-10</td><td>Adaptive Fast-Slow UAV Navigation with Scene Complexity Awareness<br><a href='http://arxiv.org/pdf/2612.16456'>论文</a></td><td>该无人机视觉语言导航方法把任务拆为高层航点决策和低层轨迹规划，并根据场景复杂度动态分配视觉语言模型的推理预算。<br>
◆ 相较于每步完整推理的基线，平均推理时间降低 49.4%，飞行时间降低 65.2%。<br>
◆ 相较于所比较的代表性方法，飞行速度达到 2.57 倍，同时维持导航成功率。</td></tr>
<tr><td>2026-12-08</td><td>Height-Aware World Modeling for Continuous Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.13264'>论文</a></td><td>HAWM 将相机高度变化视作具身导航的垂直动作，用动作条件潜变量模型预测平面与垂直运动后的环境状态，并在统一状态表示中结合实测和预测证据。<br>
◆ 在基于 R2R-CE 的七档相机高度评测中，该方法持续改善多个 VLN-CE 主干模型对相机高度变化的鲁棒性。</td></tr>
<tr><td>2026-12-08</td><td>Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.13021'>论文</a></td><td>TriPNav 面向连续环境中的视觉语言导航，从历史视觉记忆提取与当前行动相关的线索，并根据目标预测未来视觉表征。<br>
◆ 模型将历史、当前观测和未来表征一起作为流匹配动作头的条件，生成连续短时轨迹。<br>
◆ 作者在 VLN-CE 基准与实机部署中验证了效果。</td></tr>
<tr><td>2026-12-08</td><td>AeroWAM: Progress-Aware World Action Model for Long-Horizon Aerial Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.12981'>论文</a></td><td>AeroWAM 以压缩的时序视觉记忆、当前语言指令和任务进度驱动扩散式世界动作模型，同步预测飞行动作、未来状态和终止信号。<br>
◆ IndoorUAV 未见场景的长时任务成功率提高 26.27 个百分点。<br>
◆ 剪枝和蒸馏后在 Jetson Orin NX 上达到 1.3 Hz，并实现狭窄真实环境中的全机载导航。</td></tr>
<tr><td>2026-12-07</td><td>STEMFly: Enhancing UAV Vision-Language Navigation via Sensor Grounding, Temporal Diversity and Episodic Memory<br><a href='http://arxiv.org/pdf/2612.11683'>论文</a></td><td>STEMFly 将多模态传感信号编码为有语义依据的语言表征，按视觉多样性选择时序观测，并检索情景记忆验证导航结果与停止时机。<br>
◆ 作者还校正了 OpenUAV 的部分标注。<br>
◆ 在原基准的 Test Unseen Object 全量划分上，较 TravelUAV 的成功率和 SPL 分别提高 7.89 和 6.32 个百分点，导航误差减少 9.25 米。</td></tr>
<tr><td>2026-12-07</td><td>GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.11564'>论文</a></td><td>GEAR-Nav 用真实第一视角视频的离线三维重建与目标定位构造优化目标，涵盖避障、余量、接近目标和运动平滑，训练动作头反复修正候选航点。<br>
◆ 推理时由 RGB 与导航目标直接生成轨迹。<br>
◆ 在仿真中目标到达率为 89.0%，实机测试中无接触、无人工干预的成功率为 86.7%。</td></tr>
<tr><td>2026-12-06</td><td>NeuroSafeNav: Scene-Adaptive Neuro-Symbolic Navigation with Cascade Caching and Spatial Memory<br><a href='http://arxiv.org/pdf/2612.10030'>论文</a></td><td>NeuroSafeNav 用公制场景几何帮助视觉语言模型识别障碍和可通行区，以分层缓存及空间记忆复用语义与规划结果。<br>
◆ 执行时检查制动余量并按需绕行或等待。<br>
◆ 在 DynaNav 上，其成功率和 SPL 高于对比方法，碰撞率和推理时延更低。</td></tr>
<tr><td>2026-12-06</td><td>HumanWay: Human-Centric Social Reasoning and Trajectory-Guided Planning for Zero-Shot Vision-and-Language Navigation in Dynamic Multi-Human Environments<br><a href='http://arxiv.org/pdf/2612.09913'>论文</a></td><td>HumanWay 面向动态多人环境，把人的活动语义、空间关系和预期运动转化为高层导航决策可用的航点。<br>
◆ 局部规划利用连续的人体轨迹预测预判冲突，并维持语言任务目标。<br>
◆ 作者报告在 HA-VLNCE 上成功率提高 20%，碰撞率及总碰撞率分别降低 65% 和 93%。</td></tr>
<tr><td>2026-12-06</td><td>AeroPilot: Unifying Aerial Vision-Language Navigation through Skill Composition<br><a href='http://arxiv.org/pdf/2612.09613'>论文</a> | <a href='https://lz6years.github.io/AeroPilot-Docs/'>代码</a></td><td>AeroPilot 用可复用技能库与统一执行机制支持多种无人机视觉语言导航任务。<br>
◆ 多模态模型按指令和上下文组合工具，并利用压缩的交互历史及选取的视觉证据完成长时决策。<br>
◆ 仅使用前向观测时，在 UAV-Flow 和 AerialVLN-S 上成功率分别提升 12.09–13.19 和 3.41–5.72 个百分点，在 TravelUAV 上距经训练基线的报告结果仅 0.29 个百分点。</td></tr>
<tr><td>2026-12-05</td><td>TRACE-J: Task-State Revision with Action-Conditioned Experience for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.08977'>论文</a></td><td>TRACE-J 用顺序校准的首词元打分选择航点，以可修订的经验图记录子任务状态、依赖和证据，并选择性复核可能错误的完成判断。<br>
◆ R2R-CE 未见环境的成功率为 54.2%，较最强全量基线高 5.3 个百分点。<br>
◆ 英语 RxR-CE 的成功率为 44.79%。<br>
◆ 平均航点决策用时分别为 0.43 和 0.45 秒。</td></tr>
<tr><td>2026-12-05</td><td>LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.08956'>论文</a> | <a href='https://yangning-k.github.io/LoopVLN/'>代码</a></td><td>LoopVLN 将高层推理与低层视觉语言动作策略组成双闭环。<br>
◆ 高层指定局部目标，轻量策略根据实时观测连续执行短动作并回报结果，高层据此重规划或回退。<br>
◆ OpenNav-100 的成功率为 77.7%，较最强对比基线高 6.0 个百分点，高层模型调用减少 69.2%。<br>
◆ Unitree G1 完成了三个场景共 30 次实机试验。</td></tr>
<tr><td>2026-12-04</td><td>Which Errors Change the Stop? Exact Stopping Diagnostics for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.07064'>论文</a></td><td>论文在固定轨迹上分解语言导航的停止失败，区分从未到达目标区、到达后停在区外、以及区内停车但路径过长。<br>
◆ 单调距离误差保持离线最小值停车点不变，但尺度低估 13% 会使在线阈值法在 154 条轨迹中的成功停车从 129 次降至 20 次。<br>
◆ 六条闭环轨迹允许的尺度区间很窄且互不相交。</td></tr>
<tr><td>2026-12-04</td><td>How Far Can We Compress? On the Limits of KV Caching for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.06975'>论文</a></td><td>OpKV 区分视觉 KV 缓存的删除与量化，用注意力决定保留哪些条目，并用注意力输出重建误差分配量化精度。<br>
◆ 18,372 次闭环导航试验中，在约 18 倍的标称视觉 KV 压缩下，三种导航框架保留了各自未压缩版本 95.67%–101.97% 的导航成功率。</td></tr>
<tr><td>2026-12-03</td><td>World as Interface: Unlocking Frontier Agents for Embodied Navigation through Interactive 3D Worlds<br><a href='http://arxiv.org/pdf/2612.05553'>论文</a></td><td>3DWorld-Nav 将持续重建的三维环境作为预训练智能体可操作的界面。<br>
◆ 智能体可主动调整虚拟视角，并在渲染视图中指点真实移动目标，同一界面支持语言指令导航、物体目标和多目标导航及具身问答。<br>
◆ 消融表明，三维重建视图和主动视角检查均有助于导航。</td></tr>
<tr><td>2026-12-03</td><td>NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.05398'>论文</a></td><td>NavBrain-VLN提出面向连续室内环境的视觉语言导航系统，将训练期自进化学习与决策时可选协作推理相结合。<br>
◆ 采用难度引导监督学习、策略执行纠错和路线感知在线强化学习，形成自进化训练流程。<br>
◆ 构建含970,209条指令条件决策样本的多源语料，覆盖HM3D、MP3D、R2R、RxR和ScaleVLN。<br>
◆ 推理时导航策略默认执行，并可请求冻结通用VLM验证缓存提案或进行最多三个高层像素目标决策的有界修正。<br>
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
<tr><td>2026-12-10</td><td>Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding<br><a href='http://arxiv.org/pdf/2612.17323'>论文</a> | <a href='https://insait-institute.github.io/EvidenceThinker/'>代码</a></td><td>该方法让模型先在各视频帧中预测与问题相关的三维定向框，通过相机位姿将预测对齐融合，再依据视频和三维证据作答。<br>
◆ 训练分别约束多视角重投影一致性和基于证据的推理。<br>
◆ 与仅监督最终答案的基线相比，ReVSI 得分提高 13.1 分。</td></tr>
<tr><td>2026-12-10</td><td>SOPAN: Turning Scene Understanding into Aerial Object Navigation<br><a href='http://arxiv.org/pdf/2612.16723'>论文</a></td><td>SOPAN 将场景线索转化为有明确观测目的和空间范围的搜索假设，再生成可执行的飞行和观察目标。<br>
◆ 冻结的视觉语言模型比较候选视野与航行成本，无需训练导航策略。<br>
◆ 在 UAV-ON 中，成功率为 45.84%，SPL 为 32.89%。</td></tr>
<tr><td>2026-12-10</td><td>Do VLMs See Space Beyond Their Own Viewpoint?<br><a href='http://arxiv.org/pdf/2612.16701'>论文</a></td><td>ORBIT-3D 用受控合成场景独立改变相机视角、目标朝向及头身姿态，评测视觉语言模型能否在观察者、物体和部件参考系之间切换。<br>
◆ 少数前沿模型能超越自身视角推理，表现仍随任务和视角波动。<br>
◆ 最佳模型在物体中心任务上达到人类水平，在部件中心和跨视角判断上仍有差距。</td></tr>
<tr><td>2026-12-10</td><td>Robust 3D Spatial Reasoning under Point-Cloud Degradation: From Diagnosis to Geometry-Anchored Visual Token Restoration<br><a href='http://arxiv.org/pdf/2612.16572'>论文</a></td><td>SQA3D-C 对空间问答中的点云退化做受控评估，发现局部坐标扭曲通常比大幅稀疏化更具破坏性。<br>
◆ GeoAnchor 在冻结原三维多模态模型的条件下修复送入解码器的视觉 token。<br>
◆ 在 15 种退化设置下分别挽回 21.7% 的精确匹配损失和 22.4% 的宽松匹配损失，并在移动设备与雷达点云上验证了迁移。</td></tr>
<tr><td>2026-12-10</td><td>OmniSG: Omni-modal Scene Graph Parser<br><a href='http://arxiv.org/pdf/2612.16466'>论文</a> | <a href='https://github.com/scene-graph/OmniSG'>代码</a></td><td>OmniSG 无需额外训练即可为图像、视频和三维场景生成开放词汇场景图。<br>
◆ 先由视觉语言模型发现物体，以分割模型定位实例，再成对判断关系并在不同帧或视角间关联实例。<br>
◆ 人工评估显示，图像中的正确三元组约为先生成三元组方法的 1.8 倍，视频中约为直接生成方法的 6.4 倍，关系精确率有所下降。</td></tr>
<tr><td>2026-12-09</td><td>Adaptive Spatial Reasoning with Evolving Visual Expert Selection<br><a href='http://arxiv.org/pdf/2612.15172'>论文</a></td><td>MoVE-MLLM 通过语言引导的分层路由，按推理阶段选择语义、物体、时序、生成和几何方面的视觉专家，并在融合时保留空间结构。<br>
◆ 实验显示，不同空间任务偏好不同的专家。<br>
◆ 其 30 亿参数模型在三维检测和定位任务上超过了所比较的 70 亿参数几何增强基线。</td></tr>
<tr><td>2026-12-09</td><td>Latent Geometry Compression for Spatially Intelligent Multimodal LLMs<br><a href='http://arxiv.org/pdf/2612.15037'>论文</a></td><td>GeoZip 将三维基础模型的潜在几何压缩为场景级 token，用轻量预测器重建冻结教师的跨视角特征。<br>
◆ 教师与预测器只在训练时使用，推理可直接由多模态模型完成。<br>
◆ 在 VSI-Bench 上，20 亿参数版本超过了同规模、同主干的对比方法，并达到部分更大模型的水平。</td></tr>
<tr><td>2026-12-09</td><td>Loom: Leveraging In-situ Smart Speakers for Scalable Neural Floorplan Inference<br><a href='http://arxiv.org/pdf/2612.14390'>论文</a></td><td>Loom 用现有智能音箱的声学信号推断房间平面图，通过声传播代理约束生成模型，并利用移动交互提供不同视角的声学观测。<br>
◆ 无需已知几何的声学校准和跨会话推断用于适应新房间。<br>
◆ 家具布置场景上的结构相似度 SSIM 达到 0.83。</td></tr>
<tr><td>2026-12-09</td><td>Follow the BEEP: Belief over Entities for Embodied Spatial Perception<br><a href='http://arxiv.org/pdf/2612.14252'>论文</a></td><td>BEEP 从 RGB 视图估计物体、房间或相机的公制三维属性分布，以不确定性指导主动观测和停止。<br>
◆ 冻结的视觉语言模型通过这一分布接口完成空间问答、定位和导航。<br>
◆ 方法在 13 项评测中领先 12 项，在 ReVSI、Multi3DRefer、BEEP-Bench 上较此前最佳方法分别提升 8.1、5.5 和 24.9 分。</td></tr>
<tr><td>2026-12-08</td><td>GeoCompass: A Camera-Aware Geometric VLM for Spatial Perception and Reasoning<br><a href='http://arxiv.org/pdf/2612.13697'>论文</a></td><td>GeoCompass 将相机几何同时作为模型输入和学习目标，使相机参数参与几何、语义特征交互，并联合学习相机、深度和场景结构。<br>
◆ 缺少相机参数时可仅凭 RGB 推理。<br>
◆ 公开基准中的 RGB 单模态实验取得所评估 70 亿参数以下模型中最高的 RE-VSI 平均分，以及所对比方法中最高的 MindCube 分数。</td></tr>
<tr><td>2026-12-08</td><td>OASIS: Multi-Modal Oblique-to-Aerial Synthesis via Latent Spatial Priors in VLMs<br><a href='http://arxiv.org/pdf/2612.13200'>论文</a></td><td>OASIS 从单张斜视图联合生成俯视 RGB、深度和语义布局。<br>
◆ 模型把图像、语义提示及视点几何融入统一空间表征，由跨注意力解码器维持全局结构和模态对齐，扩散分支补全局部细节。<br>
◆ 作者构建 20 万组配对样本，并验证了输出对下游三维重建的帮助。</td></tr>
<tr><td>2026-12-08</td><td>HS-CVR: Test-Time Scaling with World Models for Spatial Reasoning<br><a href='http://arxiv.org/pdf/2612.13006'>论文</a></td><td>HS-CVR 在推理时主动寻找能区分不同空间假设的视点，并通过配对的运动与静止相机观测检验、细化合成视图。<br>
◆ 作者还构建 RefS-Bench 来评测真实视角变化中的组合空间推理。<br>
◆ 在 SAT-Real 和 RefS-Bench 上，方法用更少的生成视图取得更高的问答表现，推理延迟保持在可比范围内。</td></tr>
<tr><td>2026-12-08</td><td>PreFlight: Agent Review and Inference-Time Guidance for Frozen Vision-Language-Action Policies<br><a href='http://arxiv.org/pdf/2612.12919'>论文</a></td><td>PreFlight 将智能体对目标、任务阶段和动作的空间判断转化为空间代价或航点约束，在不训练原策略的情况下引导冻结的视觉语言动作模型采样。<br>
◆ 三个操作基准上的成功率分别为 94.4%、52.4% 和 75.0%。<br>
◆ 在 16 个原策略失败状态中，事后从六次重采样中择优可恢复 10 个。<br>
◆ 这一结果衡量的是事后可恢复性。</td></tr>
<tr><td>2026-12-08</td><td>Journey Dataset: Connecting Scenes and Motion Along a 400km Walk<br><a href='http://arxiv.org/pdf/2612.12714'>论文</a></td><td>论文提出Journey数据集，面向移动观察者的空间智能，旨在同时满足场景与运动多样性、长时空覆盖和时空对齐三项关键需求。<br>
◆ 构建了据称首个大规模行人数据集，将自我中心视频与同步采集的360度全景配对，覆盖103小时视频、3.7万张高分辨率全景和430公里GPS轨迹。<br>
◆ 采用低成本轻量采集装备，在单一多样路线上覆盖城市与自然、道路与非道路环境，支持泛化与长程学习测试。<br>
◆ 设计处理管线，通过专门的时间同步和空间配准对齐多传感器数据流。<br>
◆ 在世界模型、SLAM评估和地理定位评估中验证价值，可生成真实地点长未见轨迹视频、评估长时与地形相关SLAM性能，并暴露及缓解道路和城市偏差。<br>
◆ 将发布匿名化数据与代码，推动移动观察者空间智能研究。</td></tr>
<tr><td>2026-12-07</td><td>PhysQuant: A Study of Quantitative Physical Understanding, Control, and Planning in Vision-Language-Action Models<br><a href='http://arxiv.org/pdf/2612.11964'>论文</a></td><td>PhysQuant 提供 5 万条示范轨迹，覆盖九类要求公制空间理解、控制或长时规划的机器人任务。<br>
◆ 自动数据采集结合参数化物体、可控场景随机化和避碰规划。<br>
◆ 七种视觉语言动作模型中，最佳模型总体成功率只有 3.6%。<br>
◆ 场景多样性降低完成率，显式提供三维与物理信息则提高完成率。</td></tr>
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
