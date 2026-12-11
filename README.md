# 计算机视觉领域最新论文 (2026.12.11)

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
<tr><td>2026-12-06</td><td>MVSim-SLAM-Bench: A Simulated LiDAR, Visual and Inertial Benchmark with Exact Trajectory and Map Ground Truth<br><a href='http://arxiv.org/pdf/2611.35334'>论文</a> | <a href='https://github.com/MOLAorg/mvsim_lio_benchmark'>代码</a></td><td>本文针对真实世界LiDAR惯性里程计基准中参考轨迹本身也是估计值、厘米级误差无法归因的问题，提出MVSim-SLAM-Bench仿真基准，其真值由构造保证精确：轨迹即仿真器输入，地图即传感器观测到的几何。<br>
◆ 构建15个室内外场景、30条轨迹（20.1 km）、5种载体，提供逐点时间戳与语义标签的射线追踪旋转LiDAR、200 Hz运动一致IMU，并成对给出全局/滚动快门、三种LiDAR模型和三级噪声（含真实误差模型）变体。<br>
◆ 额外加入双目、鱼眼相机及依天空可见度变化的RTK与单点GNSS接收机，LiDAR与IMU数据保持一致。<br>
◆ 评测8种纯LiDAR与LIO、5种VIO和2种LVIO配置；真实误差模型使三种LIO的APE增大约三分之一但排名变化不大，去畸变可吸收大部分滚动快门影响。<br>
◆ 多数LIO失败集中在开阔场地和隧道，且依赖随机抽样，此时最佳双目VIO（其他场景精度低数倍）反而更优；LVIO能恢复慢速隧道运行但无法应对开阔场地。<br>
◆ 数据与工具已在GitHub开源。</td></tr>
<tr><td>2026-12-05</td><td>LIVIO: A High-Precision Lidar-Visual-Inertial Odometry via Filtering and Optimization<br><a href='http://arxiv.org/pdf/2612.08793'>论文</a></td><td>本文提出LIVIO——一种融合滤波与优化的激光-视觉-惯性状态估计系统，以解决高精度鲁棒定位问题，由基于迭代误差状态卡尔曼滤波的激光惯性子系统（LIS）和基于非线性优化的视觉惯性子系统（VIS）组成。<br>
◆ LIS预测阶段采用中点积分方法获取离散状态并传播协方差，显著提升位姿估计精度；更新阶段结合正态分布变换配准与子地图实现高效地图匹配，降低耗时。<br>
◆ VIS将LIS里程计作为先验约束融入因子图，提升定位精度。<br>
◆ 提出新颖的特征速度因子，在相机坐标系3D速度与归一化平面投影2D速度之间建立几何约束，通过物理运动一致性有效抑制定位漂移。<br>
◆ 在公开及自采数据集上验证，所有数据集相对位姿误差低于0.253米、耗时低于60毫秒，几乎全部评估场景中优于现有先进定位系统。<br>
◆ 实验表明LIVIO具有高精度、鲁棒、实时性强和高度适用性的特点。</td></tr>
<tr><td>2026-12-03</td><td>UC-SLAM: A Multimodal SLAM Framework Integrating 4-D Millimeter-Wave Radar and LiDAR for Adverse Weather and Complex Road Conditions<br><a href='http://arxiv.org/pdf/2612.05393'>论文</a></td><td>本文针对复合恶劣天气、低光照与路面冲击共同导致几何、视觉和惯性测量退化的问题，提出环境自适应多传感器SLAM系统UC-SLAM，通过三项协同的雷达—激光雷达可靠性机制提升定位与建图鲁棒性。<br>
◆ 提出统一除雪策略USP，赋予距离一致的静态雷达支持对多普勒运动剔除和自由空间/孤立点剔除的一票否决优先权，再用帧级防护机制调控生成的点集。<br>
◆ 提出残差-only雷达平面细化RAPR，将雷达支持与激光雷达平面法向融合用于位姿残差评估，同时在持久地图中保留激光雷达导出的平面参数。<br>
◆ 提出天气自适应雷达加权WARW，依据静态回波比例推导自质量因子来缩放雷达残差，当静态支持不足时将雷达影响降至数值下限。<br>
◆ 利用视觉语言模型VLM从RGB图像中选择场景相关的传感器配置，实现环境自适应。<br>
◆ 在14个DIDLM序列和6个NTU4DRadLM常规场景序列上评估，DIDLM上平均平移ATE RMSE为7.86米，优于Fast-LiVO2的9.32米，且雨天场景建图更清晰。</td></tr>
<tr><td>2026-12-03</td><td>FAST-LIVO-RS:Rolling-Shutter Aware LiDAR-Inertial-Visual Odometry<br><a href='http://arxiv.org/pdf/2611.40722'>论文</a></td><td>本文针对卷帘快门图像在全局快门假设下处理时产生的行相关几何不一致问题，提出FAST-LIVO-RS——一种感知卷帘快门的直接法激光惯性视觉里程计系统，通过行时间建模提升快速运动下的鲁棒性与优化质量。<br>
◆ 提出自适应状态增广机制，在顺序误差状态迭代卡尔曼滤波的IMU传播过程中，依据估计的角加速度和线加速度动态插入克隆状态，构建运动自适应的分段线性轨迹近似以刻画帧内运动。<br>
◆ 设计行一致直接视觉更新，通过固定点行时间投影与雅可比分配至克隆段端点，确保每个光度残差在正确的行对应相机位姿处线性化。<br>
◆ 提出卷帘快门一致的视觉地图管理，使面片维护与参考帧更新遵循行相关卷帘几何，而非单一末端位姿假设。<br>
◆ 在自采卷帘快门数据集和四个GrandTour任务上评估，并与同步卷帘/全局快门相机对比及进行三维重建。<br>
◆ 实验表明行时间建模提升了卷帘序列上的鲁棒性，定位与重建质量与使用同步全局快门相机的FAST-LIVO2相当。</td></tr>
<tr><td>2026-12-02</td><td>DALIO: Degeneracy-Aware, Efficient LiDAR-Inertial Odometry with Adaptive Multi-Resolution Mapping<br><a href='http://arxiv.org/pdf/2611.40511'>论文</a></td><td>本文针对现有LiDAR-惯性里程计在不同环境中计算冗余大、退化场景下稳定性不足的问题，提出DALIO框架，以“按需计算”理念实现鲁棒且高效的定位。<br>
◆ 提出退化感知的批量选择模块，根据环境约束的实时评估动态调整扫描配准所用点数，在保证精度的同时降低计算量。<br>
◆ 设计退化抑制方法，过滤约束较弱方向上的测量影响，防止退化模式下的噪声污染状态更新，提升估计稳定性。<br>
◆ 采用MultiMap自适应多分辨率建图策略，保留关键原始点数据并选择性细化地图分辨率，有效降低内存占用，兼顾大尺度与小尺度场景的定位精度。<br>
◆ 在公开数据集、多种无人机平台及资源受限嵌入式系统上验证，定位精度与FAST-LIO2相当，运行时间最多降低68%，并在多种硬件上保持实时性能。</td></tr>
<tr><td>2026-11-30</td><td>LP-LIL: Tightly-Coupled LiDAR-Inertial Localization on Prior Maps with Landmark-Pair Global Relocalization<br><a href='http://arxiv.org/pdf/2611.41363'>论文</a></td><td>本文针对无初始位姿时先验地图全局定位慢且不可靠、离开地图区域后漂移导致无法恢复地图约束的问题，提出紧耦合激光惯性定位系统LP-LIL。<br>
◆ 采用迭代误差状态卡尔曼滤波紧耦合融合IMU与扫描匹配测量，实现高精度局部定位。<br>
◆ 当先验地图约束不足时切换为激光惯性里程计，重新进入地图区域后通过地标对全局重定位恢复地图约束。<br>
◆ 地标对重定位器结合地标对相对几何与各地标关联多平面法向量，降低匹配歧义。<br>
◆ 在六个完整建图序列上达到厘米级精度，位置RMSE较松耦合方法降低40.5%。<br>
◆ 在含13次离开建图区域的六个序列中均成功恢复先验地图约束；全局重定位成功率由67.9%提升至95.5%，且存储与处理开销更低。</td></tr>
<tr><td>2026-11-30</td><td>Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking<br><a href='http://arxiv.org/pdf/2611.40248'>论文</a></td><td>论文针对人形机器人全身运动跟踪器缺乏开放、可复现与实机验证的问题，提出并开源了面向Unitree G1的Holosoma-Tracker训练与部署方案。<br>
◆ 开放性：仅使用五个公开数据集约850小时运动数据训练，并公开代码、检查点与评估协议。<br>
◆ 可复现性：采用单一固定协议，在相同条件下统一评估自研跟踪器与九个已发布基线。<br>
◆ 可部署性：在真实机器人上完成动捕与跨操作员、跨任务遥操作实验验证。<br>
◆ 局部版本Holosoma-Local支持高吞吐遥操作，测试任务成功率高；全局版本Holosoma-Global额外利用机器人世界位姿，实机上将以动捕和激光惯性里程计下的根漂移分别降低约十倍和五倍。<br>
◆ 训练配方具有通用性，除PPO外还可用离策略FastSAC和基于世界模型的SuperMimic训练跟踪器。</td></tr>
<tr><td>2026-11-23</td><td>Toward Open Room-Scale Scanning with Consumer LiDAR via Depth-Inertial Odometry<br><a href='http://arxiv.org/pdf/2611.30166'>论文</a></td><td>论文针对消费级LiDAR室内扫描依赖ARKit黑箱、无法追溯误差来源的问题，提出开源可检查的深度-惯性里程计方案Mobile-LIO。<br>
◆ 方法上完全不用ARKit位姿，仅凭手机深度与惯性数据实现室内尺度扫描，各阶段均可检查。<br>
◆ 在七个ScanNet++ iPhone录制上全部完成，与ARKit参考偏差0.2–2.0米，而六个开源LiDAR-惯性估计器42次运行中41次偏差至少4.46米。<br>
◆ iPhone 15 Pro Max上修正版在15次回放中14次跟上传感器，数据集结果基于修正前的估计器。<br>
◆ 与激光扫描网格对比，3米内记录深度中位偏差1–5厘米，ARKit位姿融合地图中位偏差1.8–2.3厘米，Mobile-LIO为8–17厘米。<br>
◆ 借助开源可检查性定位误差来源：最大误差场景中无噪声渲染深度将偏差从1.97米降至0.04米，说明记录深度误差（5–7米处达20–54厘米）与估计器共同作用。<br>
◆ 结论是设备端开放室内扫描可行，但精度尚不及ARKit位姿地图，后者也仅勉强达到USIBD最粗精度等级LOA10。</td></tr>
<tr><td>2026-11-20</td><td>Instant-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Compact Geometry and a Bounded Single-Reference-Frame Map<br><a href='http://arxiv.org/pdf/2611.27633'>论文</a> | <a href='https://github.com/Faker-0714/Instant-LIVO.git'>代码</a></td><td>Instant-LIVO针对资源受限平台上LIVO部署困难的问题，提出一种紧耦合高速实时LiDAR-惯性-视觉里程计系统。<br>
◆ 提出基于空间哈希OctVox的紧凑几何地图，并用缓存辅助的启发式分阶段KNN搜索加速局部邻域检索与平面拟合。<br>
◆ 设计有界单参考帧视觉地图，依据跟踪状态自适应更新参考帧，并采用Schmidt型不确定性感知光度融合维持参考位姿与当前状态的相关性。<br>
◆ 通过IMU预测、LiDAR几何校正和视觉光度校正的串行流程实现多传感器融合。<br>
◆ 在32个公开基准和自采数据集上，X86与ARM平台平均处理速度分别提升约2.3倍和2.1倍，峰值内存降至约1/20和1/13。<br>
◆ 实验表明该方法在精度与计算效率上均优于现有LIO和LIVO基线。</td></tr>
<tr><td>2026-11-17</td><td>Pelorus: Resource-Aware Lidar-Inertial Odometry<br><a href='http://arxiv.org/pdf/2611.22850'>论文</a></td><td>Pelorus针对激光雷达惯性里程计在线处理高分辨率点云时内存与算力无界的问题，提出一种资源感知的LIO方法，核心是固定容量多分辨率体素正态分布地图与迭代等变状态估计器。<br>
◆ 采用基于相关性的地图逐出策略，使地图内存保持有界，避免随运行时间无限增长。<br>
◆ 引入成熟度加权的图更新机制，抑制不一致观测对地图与状态估计的干扰。<br>
◆ 管线支持CPU与GPU并行运行，并提供CUDA、Vulkan、Metal后端，实现GPU卸载。<br>
◆ 在三个公开数据集五个序列上，十项指标中七项取得最低相对位姿误差，内存占用小且有界。<br>
◆ 使用GPU卸载时CPU负载为所有对比方法中最低，在Jetson Orin NX上以10Hz处理128线激光雷达。</td></tr>
<tr><td>2026-11-17</td><td>DGV-DLIVO: Degeneracy-Guided Visual Fusion for Direct LiDAR-Inertial-Visual Odometry in Degenerate Tunnel Environments<br><a href='http://arxiv.org/pdf/2611.22385'>论文</a> | <a href='https://github.com/0RayZhang0/DGV-DLIVO'>代码</a></td><td>本文针对水电站泄洪隧洞等长距离地下设施中重复几何结构导致LiDAR沿隧道轴向约束不足、弱纹理与光照变化加剧视觉退化的问题，提出DGV-DLIVO——一种退化引导的视觉融合直接LiDAR-惯性-视觉里程计方法。<br>
◆ 创新性地将LiDAR退化方向作为主动引导信号，而非将视觉视为通用互补传感器，用于确定有效视觉区域并建立LiDAR锚定的视觉关联。<br>
◆ 提出子空间选择性融合策略，仅将视觉约束引入缺失的运动子空间，同时自适应抑制同方向上不可靠的LiDAR信息并保留可靠几何约束。<br>
◆ 在真实水电站隧洞实验中，主流LIO、LIVO和VIO方法出现停滞、振荡、严重欠行、曲线漂移或发散，而本方法在车载和手持采集下均保持连续且方向一致的隧道轴向运动估计。<br>
◆ 在40米隧道序列上达到91.4%的行进比率，显著提升了纵向运动恢复能力和轨迹稳定性，验证了退化引导自适应融合在严重退化地下环境中机器人巡检的有效性。</td></tr>
<tr><td>2026-11-17</td><td>SE(3)-LIVOM: Adaptive Multi-LiDAR-Inertial-Visual Odometry and Mapping<br><a href='http://arxiv.org/pdf/2611.22047'>论文</a> | <a href='https://github.com/url-kaist/se3-livom-comfort'>代码</a></td><td>本文针对GrandTour数据集中腿足机器人在坍塌建筑、工地和雪地等复杂场景下的实时定位与建图问题，提出SE(3)-LIVOM多传感器融合里程计与建图系统。<br>
◆ 将SE(3)-LIO前端扩展到多LiDAR与相机融合，实现双LiDAR、单相机和IMU的实时运行。<br>
◆ 提出自适应降采样策略，使单帧扫描处理时间在场景内和跨场景均保持在约35毫秒。<br>
◆ 设计在线后端，通过子图上的平面束调整与增量位姿图优化来校正漂移。<br>
◆ 所有场景采用单一配置，在六个测试场景上取得平均ATE 1.40厘米的精度。<br>
◆ 该系统获得IROS 2026 COMFORT挑战赛总冠军，代码已开源。</td></tr>
<tr><td>2026-11-15</td><td>M-CROSS: A Multisensor Simulation Dataset for SLAM across Water--Land Transitions<br><a href='http://arxiv.org/pdf/2611.19765'>论文</a></td><td>论文针对水陆跨域机器人SLAM在介质切换时传感器特性突变、现有数据集与指标无法刻画过渡期退化与失败的问题，提出首个面向连续水陆过渡的多传感器仿真数据集与基准M-CROSS。<br>
◆ 数据集提供LiDAR、声呐、双目相机、IMU、DVL与深度测量的同步数据，含6DoF位姿真值、逐传感器介质状态标注及介质相关的传感器退化模型。<br>
◆ 提出过渡感知评测协议，包括轨迹完成率TCR、分段绝对位姿误差PW-APE、过渡终点误差TEE和过渡存活期TSP四项指标。<br>
◆ 四项指标分别衡量轨迹完成度、单一域内精度、过渡引发的误差以及长时间部分浸没下的定位存活能力。<br>
◆ 对6种代表性SLAM系统的实验表明，现有方法无法在全套水陆过渡中同时保持定位精度与轨迹连续性，普遍出现过渡漂移、轨迹断裂与跟踪失败。</td></tr>
<tr><td>2026-11-12</td><td>CT-SGAL-LIO: Causal Continuous Time Refinement of Discrete LiDAR Inertial Odometry<br><a href='http://arxiv.org/pdf/2611.16918'>论文</a></td><td>论文针对离散LiDAR惯性里程计后验位姿流在短时域内易振荡的问题，提出CT-SGAL-LIO连续时间精化模块，在不修改原SGal(3)估计器的前提下对其后验位姿流进行平滑。<br>
◆ 方法核心是在投影后的SGal(3)后验上直接做连续时间轨迹精化，对近期位姿的有界窗口拟合三次轨迹，并在小的固定滞后处求值。<br>
◆ 由于查询时刻落在已观测区间内，精化位姿通过插值而非外推获得，从而在保持因果性的同时实现平滑。<br>
◆ 在GRAND-TOUR、MCD和GEODE三个公开基准的17个序列上提升了相对轨迹精度，同时基本保持全局精度。<br>
◆ RTE在GRAND-TOUR上最高提升70%，在GEODE全部7个序列上降低9.9%至51.1%。<br>
◆ 19.5分钟R-Campus实验中后验跳变减少85.4%，首尾差距仅变化4.7毫米。</td></tr>
<tr><td>2026-11-12</td><td>AgriSense: Vision-Language Decision Support and Robotic Intervention in a Virtual Greenhouse Copy title<br><a href='http://arxiv.org/pdf/2611.16752'>论文</a></td><td>论文针对虚拟温室中自主机器人需集成感知、导航、环境调控与植株级干预的问题，提出AgriSense框架，结合Isaac Sim虚拟温室、四足移动操作臂、RGB与LiDAR惯性传感、环境控制及监督式视觉语言决策支持。<br>
◆ 方法上采用冻结的DINOv2与BERT编码器并融合结构化环境输入，联合预测十二项环境参考值、目标区域与干预标志。<br>
◆ 检查点回放复现43个区域决策中的41个；五种随机种子下完整、去图像、去语言三种配置在源分组测试集上均达44个区域决策中的43个正确，无多模态增量增益证据。<br>
◆ 完整模型温度平均绝对误差0.249摄氏度、湿度2.030个百分点、土壤湿度0.997个百分点；仅传感器输入区域准确率与完整模型相当，仅语言输入为68.64%。<br>
◆ 外部真实图像基准显示分布偏移局限；五条离线Point-LIO路线刚体对齐轨迹误差5.22至17.32毫米，40个虚拟臂目标中32个通过几何验收。<br>
◆ 六项长时程气候案例与故障协议刻画集成边界，导航与集成处理依赖仿真器状态输入，物理温室性能与农艺疗效尚未验证。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='几何退化与可观测性'>几何退化与可观测性</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>Boosting Driving World Models with LiDAR Supervision<br><a href='http://arxiv.org/pdf/2612.17126'>论文</a> | <a href='https://github.com/stephecw/JoLI'>代码</a></td><td>论文针对驾驶世界模型仅依赖图像几何监督、忽视360度LiDAR精确测量的不足，提出JoLI——首个联合生成RGB视频与LiDAR距离图像的开源驾驶世界模型。<br>
◆ 采用双流架构与基于射线的跨模态注意力，利用LiDAR测量提升视频生成，且推理时无需LiDAR输入。<br>
◆ 提出轨迹对齐的AdaLN与基于raxel的条件化，实现空间显式的运动引导。<br>
◆ 设计射线局部坐标系，实现跨模态几何对齐。<br>
◆ 在nuScenes上取得SOTA视频质量与轨迹 adherence，FVD为59，平均ADE较最强基线降低43%。<br>
◆ 在多个驾驶数据集上展现强零样本泛化能力，并具备有竞争力的LiDAR生成性能。</td></tr>
<tr><td>2026-12-10</td><td>BriLL: Bridging the Perception Gap in LiDAR Height Maps for Humanoid Locomotion<br><a href='http://arxiv.org/pdf/2612.16671'>论文</a></td><td>论文针对真实LiDAR高度图中点云噪声、遮挡和里程计漂移导致其偏离仿真输入、进而降低人形机器人落足精度与行走稳定性的问题，提出感知式运动框架BriLL，将高度参考不变的Terrain表征与机载建图相结合。<br>
◆ 方法上通过减去地图均值消除统一垂直偏移，构建对高度参考不敏感的地形表征，降低仿真与真实输入间的感知差距。<br>
◆ 编码器将处理后的高度图与本体感知历史融合，生成供策略使用的地形表征；训练时由解码器从该表征重建无噪声高度图，以增强表征的鲁棒性。<br>
◆ 机载建图流程融合多帧点云，结合踏面结构引导的补全与高频位姿对齐，提升高度图的几何质量。<br>
◆ 仿真实验中，五类地形上的平均成功率接近使用理想地图的参考水平。<br>
◆ 在全身人形机器人上实现单一策略零样本部署，稳定穿越多样地形，并在水洼、夜间低光等挑战性条件下保持可靠行走。</td></tr>
<tr><td>2026-12-10</td><td>R2V-LiDARGen: Cross-Embodiment LiDAR Generation from Roadside Infrastructure to Vehicles<br><a href='http://arxiv.org/pdf/2612.14275'>论文</a></td><td>论文针对路侧传感器到车辆视角的LiDAR数据生成问题，提出R2V-LiDARGen生成式框架，将同步路侧观测转换为车端LiDAR点云。<br>
◆ 方法上融合几何感知的伪图像投影与伪图像到相机域的潜在适配，利用车辆域生成先验在保持场景对应关系的同时建模目标传感器采样特性。<br>
◆ 该框架是首个专门面向路侧到车端LiDAR生成的生成式方法，突破了传统几何方法只能变换已观测测量、难以恢复弱观测结构及复现真实车端LiDAR采样特征的局限。<br>
◆ 在R2V-Dataset上取得所评估方法中的最优性能，整体Chamfer Distance为1.7035。<br>
◆ 相较几何方法RS2AD-LiDAR降低CD 2.56%，相较适配后的RangeLDM降低CD 30.34%，验证了方法的有效性。</td></tr>
<tr><td>2026-12-09</td><td>Aion: Unified 4D Reconstruction, Tracking, and Forecasting in Continuous Time<br><a href='http://arxiv.org/pdf/2612.15409'>论文</a></td><td>论文针对现有几何基础模型只能重建输入帧时刻、无法建模帧间与帧后运动的问题，提出Aion，将带时间戳的RGB帧编码为全局连续时间4D场景表示。<br>
◆ 方法核心是连续时间4D场景表示，可在输入帧时刻、帧间和帧后任意时间查询任意观测点的位置，统一建模相机与物体运动。<br>
◆ 仅用公开数据训练，在输入帧处取得3D跟踪、视频深度和相机位姿的最优结果，支持尺度及米制输出。<br>
◆ 帧间查询可直接从LiDAR等异步传感器测量中学习，对数千帧稀疏编码视频的跟踪比专用长视频跟踪器更准更快。<br>
◆ 帧后查询可预测米制3D轨迹，性能比最强基线高出约30%。</td></tr>
<tr><td>2026-12-09</td><td>$π^2$: A Simple Framework for 2D-to-3D Registration<br><a href='http://arxiv.org/pdf/2612.14862'>论文</a> | <a href='https://github.com/DengH293/P2I'>代码</a></td><td>本文提出π²框架，将图像到点云配准重新表述为以相机为中心的点坐标回归问题，直接由目标图像和未对齐点云预测每个3D点在目标相机坐标系中的位置，避免依赖2D-3D对应、匹配置信度、可见性掩码等中间目标。<br>
◆ 方法上摒弃迭代位姿优化和学习位姿回归头，预测得到相机中心点集后通过闭式SVD刚性对齐求解相对位姿，流程简单高效。<br>
◆ 引入轻量级基于相机射线的正则化目标，在训练中提供可见性感知监督，无需额外的可见性或重叠检测网络，提升大视角变化和稀疏室外观测下的鲁棒性。<br>
◆ 在KITTI和nuScenes上，配准成功率分别比此前最优方法ICL高出2.47和6.72个百分点。<br>
◆ 运行速度约25 FPS，可实时运行，相比ICL最高提速6倍。</td></tr>
<tr><td>2026-12-09</td><td>SRCE: Sensor-Relative Context Encoding for Ultra-Sparse LiDAR Object Detection<br><a href='http://arxiv.org/pdf/2612.14576'>论文</a></td><td>论文针对远距离目标LiDAR回波极稀疏、难以与杂波区分的问题，提出传感器相对上下文编码（SRCE）方法。<br>
◆ 方法上以传感器原点和邻近观测表面为几何参照，编码局部支撑、内外分布与相对高度等上下文信息。<br>
◆ 通过共享编码器和条件残差融合模块，将上下文注入远距离稀疏位置的检测特征，弥补目标自身几何不足。<br>
◆ 在nuScenes十类匹配预算实验中，40-50米、仅1-5个回波条件下，汽车和行人正确检测分别提升3.06%和10.98%。<br>
◆ 每帧误报由0.275降至0.256、由0.565降至0.518，十类稀疏平均中心距离AP从7.66%升至8.07%。<br>
◆ 在五种开发预算设置下均实现检测提升且误报更少，并在Waymo道路场景和STF恶劣天气数据上验证了跨传感器配置与环境的部分有效性。</td></tr>
<tr><td>2026-12-08</td><td>HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning<br><a href='http://arxiv.org/pdf/2612.12609'>论文</a></td><td>论文针对复杂不平地形下人体感知的人形机器人导航问题，提出一种分层深度强化学习框架HU2NUT，通过两阶段训练与四条学习流水线实现从仿真到实机的迁移。<br>
◆ 第一阶段训练低层运动教师策略，采用模仿式深度强化学习，利用特权地形信息和人类运动基元引导步态，再蒸馏出仅依赖本体感知的学生策略用于实际部署。<br>
◆ 并行训练高层导航策略，直接以序列化激光雷达扫描为输入，简化感知方式提升了导航性能与仿真到现实的迁移能力。<br>
◆ 第二阶段将学生策略状态引入导航策略，在不平整且有人群环境中基于全身人形模型联合训练，弥补简化模型忽略全身动力学与地形粗糙度的缺陷。<br>
◆ 大量基准测试验证了各策略的有效性，并在Unitree G1人形机器人上的硬件实验证实了仿真到现实的迁移能力。</td></tr>
<tr><td>2026-12-08</td><td>Spatiotemporal Synchronisation of an Onboard Multisensor System for Railway Perception and Mapping<br><a href='http://arxiv.org/pdf/2612.12579'>论文</a></td><td>本文针对铁路机车车载多传感器系统提出了一套时空同步与标定方法，解决了相机、LiDAR、惯导与导航数据在统一时空框架下融合用于铁路感知与建图的问题。<br>
◆ 采用PTP协议将相机与LiDAR时钟同步到GNSS时间基准，并将独立计时的导航单元时间戳转换为UTC以实现数据关联。<br>
◆ 利用机械臂放置棋盘格完成相机内参标定，通过扫描匹配对齐两台LiDAR，并以标准轨距约束LiDAR-相机的初始外参。<br>
◆ 提出轻量级网络LightCalibNet（165万参数），通过多尺度跨模态匹配与置信度加权几何优化精化外参。<br>
◆ 在KITTI和OSDaR23数据集上，初始扰动达每轴0.5米、5度时，平均绝对平移误差分别为0.57和1.72厘米，欧拉角平均绝对误差为0.04和0.09度。<br>
◆ 重载机车约15公里现场试验中，三个60秒区间内相机/LiDAR与惯导配对的95百分位时间戳差低于2.4毫秒，相机-LiDAR配对为43.3至47.8毫秒，并据此重建了铁路走廊的密集彩色点云地图。</td></tr>
<tr><td>2026-12-08</td><td>SPARE: Learning Safety-Aware Shared Control of Quadrotors<br><a href='http://arxiv.org/pdf/2612.11025'>论文</a></td><td>本文针对密集非结构化环境中四旋翼遥操作时飞行员需持续应对局部碰撞风险的问题，提出SPARE——一种基于端到端残差强化学习的共享控制避障辅助方法。<br>
◆ 方法上，SPARE直接以局部LiDAR观测和本体状态为输入预测速度修正量，叠加到飞行员原始指令上，无需意图推断、全局目标或参考路径。<br>
◆ 训练上，SPARE在PPO中引入风险估计器，分别评估飞行员指令与辅助指令，用于正则化actor更新并塑造奖励，从而平衡指令保真与避障。<br>
◆ 实验上，在600次仿真试验中SPARE成功率达88.0%（无速度保护时为68.3%），显著优于标准PPO的65.7%、CBF滤波的58.8%和局部MPC的41.8%。<br>
◆ SPARE还降低了近距离暴露程度，更忠实地保留飞行员意图，并在LiDAR等效感知下直接迁移到实体飞行。<br>
◆ 用户研究中SPARE同样优于CBF和MPC。</td></tr>
<tr><td>2026-12-07</td><td>A2CFlow: Range-Aware Rectified Flow for Efficient Adverse-Weather LiDAR Restoration<br><a href='http://arxiv.org/pdf/2612.10841'>论文</a></td><td>论文针对恶劣天气下LiDAR测量非均匀退化、远处与缺失回波区域约束不足的问题，提出A2CFlow条件整流流框架，从单帧恶劣天气观测出发，以高斯噪声生成干净的距离与反射率扫描。<br>
◆ 提出Range-Aware Flow Scheduling（RAFS），依据观测距离与回波有效性进行物理启发的重参数化，为不同位置分配差异化流时间，使困难区域获得更干净训练状态与更大早期采样进度，且不改变传输端点、不增加网络评估次数。<br>
◆ 将传输压缩为高效少步蒸馏模型，在保留距离感知调度优势的同时实现快速推理。<br>
◆ 在Adverse-KITTI上取得更高恢复保真度并改善下游感知性能。<br>
◆ 实现向真实恶劣天气扫描的零样本迁移，同时保持高效推理。</td></tr>
<tr><td>2026-12-07</td><td>D2-OGM: Dual-Domain Occupancy Grid Mapping<br><a href='http://arxiv.org/pdf/2612.10783'>论文</a></td><td>论文针对LiDAR占据栅格建图中极坐标射线观测域与笛卡尔BEV地图域难以兼顾的问题，提出D2-OGM双域联合优化方法。<br>
◆ 在极坐标域引入极坐标前向传感器模型，预测LiDAR回波在方位-距离bin上的分布，保留距离测量的由近及远顺序。<br>
◆ 从潜在极坐标占据场导出射线停止概率，以正则化占据支撑，而非仅依赖可见回波边界。<br>
◆ 在笛卡尔域维护潜在BEV地图并施加几何正则项，促使占据区域紧凑且空间连贯。<br>
◆ 设计稀疏重叠一致性项耦合两个潜在场，使射线对齐观测拟合与笛卡尔地图正则化得以联合优化。<br>
◆ 在nuScenes上对比笛卡尔基线及固定极坐标消融，联合优化提升了占据支撑恢复与扫描空间一致性；相比固定极坐标消融，能恢复更完整的占据支撑。</td></tr>
<tr><td>2026-12-07</td><td>ScanRepair: Benchmarking Agentic Recovery of Missing Surfaces in LiDAR Scans<br><a href='http://arxiv.org/pdf/2612.10299'>论文</a> | <a href='https://chjx395.github.io/ScanRepair/.}}'>代码</a></td><td>论文针对LiDAR扫描中玻璃和反射金属等表面缺失或失真问题，提出用编码智能体结合多视角视觉证据与几何计算来恢复缺失表面的评测基准ScanRepair。<br>
◆ 构建了包含8个复杂真实场景的基准，提供标定多视角RGB、彩色LiDAR和标注表面实例数据。<br>
◆ 提供测量、重建与验证的几何工具，支持智能体检查观测、选择重建策略、执行代码并利用视觉反馈修正结果。<br>
◆ 在18种智能体配置和传统重建基线上实验，显示智能体表面恢复具有潜力，但工具收益因模型而异。<br>
◆ 智能体仍会漏检表面并恢复不准确边界，表明需要更好的观测规划与结果验证框架。</td></tr>
<tr><td>2026-12-06</td><td>Probabilistic Geometric Degeneracies in Sampled Data<br><a href='http://arxiv.org/pdf/2612.09787'>论文</a></td><td>论文针对采样数据中几何退化（近共线、共面、近球面构型）易受场景结构、噪声和离散化影响的问题，建立了概率框架分析采样律如何改变退化频率与渐近机制。<br>
◆ 对连续采样证明近共线三元组的无条件泊松极限，全变差速率为O(1/N)，并给出最小仿射退化的Chen-Stein判据及重叠条件的维数必要条件。<br>
◆ 发现结构化采样分量可使退化计数远超连续基线，有界测量噪声下的放大由噪声水平而非检测容差决定。<br>
◆ 证明格点量化下离散前概率为零的精确共线与共面构型以多项式速率出现，并给出二维三维共线三元组锐利期望计数及共面四元组下界。<br>
◆ 建立近球面退化的单事件标度与结构化采样比较，并在机载LiDAR点云上验证放大对噪声水平的预测依赖及去相关后近共面概率的复现。<br>
◆ 核心创新在于将数据获取过程本身识别为退化率的定量决定因素，并在显式采样模型内给出可证理论保证。</td></tr>
<tr><td>2026-12-04</td><td>SwiftCrafter: Convergence-Aware Token Routing for Efficient LiDAR-Guided Driving Scene Reconstruction<br><a href='http://arxiv.org/pdf/2612.07278'>论文</a></td><td>论文针对现有扩散式驾驶场景重建中均匀去噪导致计算浪费的问题，提出收敛感知的token路由框架SwiftCrafter，实现高效LiDAR引导重建。<br>
◆ 发现视觉token在流匹配轨迹上收敛高度不均，简单区域快速收敛而退化严重区域需持续精修，据此设计轻量路由器动态识别暂时收敛token使其跳过昂贵的DiT推理，需要时再激活，减少冗余计算。<br>
◆ 提出模态解耦注意力MDA，将像素对齐的LiDAR先验注入伪影潜变量而不破坏几何特征，保持几何一致性。<br>
◆ 结合KV-cache避免重复计算LiDAR特征，高效合成高质量新视角以提供额外重建监督。<br>
◆ 在驾驶数据集上的实验表明，SwiftCrafter显著降低延迟和内存占用，同时保持或提升几何保真度。</td></tr>
<tr><td>2026-12-04</td><td>LiV3R: Unified Feed-Forward Transformer for Universal Registration Across LiDAR and Vision<br><a href='http://arxiv.org/pdf/2612.07129'>论文</a></td><td>本文提出LiV3R统一前馈配准模型，解决RGB相机与LiDAR跨模态及同模态任意传感器对之间的配准问题，方法上基于MapAnything前馈Transformer三维重建模型并适配LiDAR观测。<br>
◆ 提出低成本训练策略：先用现有RGB-D数据集生成伪LiDAR数据进行预训练，再用少量真实LiDAR数据微调，避免依赖大规模图像-LiDAR配对数据集。<br>
◆ 设计专用LiDAR编码器，将强度、几何线索和稀疏性信息联合编码进共享特征空间。<br>
◆ 消融实验表明，早期注入LiDAR稀疏性并结合强度与几何线索的联合编码，能获得有效的LiDAR配准表征。<br>
◆ 模型单次前向直接估计传感器相对位姿，无需显式跨模态对应搜索或位姿估计，一个模型支持图像与点云的任意配对输入。<br>
◆ 在R3LIVE数据集上实验，配准精度与任务专用方法相当。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='滤波一致性与过度自信'>滤波一致性与过度自信</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-03</td><td>Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes<br><a href='http://arxiv.org/pdf/2612.06255'>论文</a></td><td>本文针对3DGS SLAM在弱纹理或几何结构退化场景中相机跟踪不可靠的问题，提出CR-GS SLAM联合跟踪器，通过鲁棒G-ICP残差、地图到帧光度项与匀速运动先验的Gauss-Newton优化估计位姿。<br>
◆ 创新性地指出Hessian仅反映约束强度而非可靠性，残差相关时易过度自信，改用图像分块上的聚类鲁棒三明治估计器校正各信息项，降低相关残差方向上的置信度。<br>
◆ 针对整帧共享误差可能逃逸分块统计的问题，引入配准估计与运动先验之间的新息检验加以处理，使各信息源按估计的方向可靠性贡献约束。<br>
◆ 在TUM RGB-D和OpenLORIS数据集上，结构稀疏与自相似环境中ATE RMSE低于多种先进方法。<br>
◆ 在OpenLORIS走廊场景取得最低误差，较GS-ICP SLAM降低最高69%，较Spectral GS-SLAM降低21%。<br>
◆ 校正后的信息使平均归一化估计误差平方（ANEES）降低约2.3倍，同时在笔记本GPU上以27 FPS运行。</td></tr>
<tr><td>2026-10-26</td><td>CoMo3R-SLAM: Collaborative Monocular Dense SLAM with Learned 3D Reconstruction Priors for Outdoor Multi-Agent Systems<br><a href='http://arxiv.org/pdf/2605.30488'>论文</a></td><td>论文针对户外多机器人团队在重叠有限、参考系独立且单目尺度不确定条件下难以共享稠密地图的问题，提出CoMo3R-SLAM，将学习式前馈三维重建先验置于多智能体协作核心，实现无需深度传感器和预设内参的协作单目稠密SLAM。<br>
◆ 利用稠密点图锚定跨智能体尺度，并提供足够强的对应关系以几何方式验证智能体间连接。<br>
◆ 各智能体仅凭单路RGB流跟踪并融合自身关键帧，协调器基于先验编码器特征检索跨智能体关键帧，并通过双向稠密点图匹配进行验证。<br>
◆ 以闭式求解同步各智能体独立的相似变换基准，并在统一的多人sim(3)图中优化所有关键帧。<br>
◆ 提出面向几何感知分段的位姿-深度交替优化，使智能体间观测同时约束稠密结构与轨迹。<br>
◆ 在Tanks and Tunnels四个场景中的三个取得最低轨迹误差，在Waymo驾驶序列上精度具竞争力，RTX 3080 Ti上约6-8 FPS。<br>
◆ 通过长时间遍历、独立采集的昼夜视频流及最多四智能体团队实验，进一步验证了系统的工作范围。</td></tr>
<tr><td>2026-10-16</td><td>F-LIVO: A Feature-Level Geometric Measurement Framework for LiDAR-Inertial-Visual Odometry<br><a href='http://arxiv.org/pdf/2610.23595'>论文</a></td><td>本文针对测量级LIVO需持续附加稠密光度块或外观属性带来的存储、关联与更新开销问题，提出F-LIVO——一种基于滤波的LIVO框架，通过视觉点与LiDAR平面之间的特征级点到面约束耦合视觉惯性子系统与激光惯性子系统。<br>
◆ 为在视觉三角化较弱时保持跨模态耦合，利用LiDAR地图经局部平面拟合与射线-平面求交恢复视觉特征深度。<br>
◆ 在LiDAR更新中，依据局部平面可靠性自适应缩放各点到面残差协方差，减少病态表面上的过度自信更新。<br>
◆ 因依赖稀疏几何特征而非持续稠密光度地图属性，该方法保持紧凑的地图表示。<br>
◆ 在多个公开数据集上取得有竞争力且随序列变化的精度，在退化场景中保持连续估计并具有较低累积端到端漂移。<br>
◆ 在评估资源配置下取得最低的平均与峰值CPU占用、最低峰值RSS和最低RSS增长率，而R2LIVE保持更低的平均RSS。</td></tr>
<tr><td>2026-09-22</td><td>You Should Be Properly Scoring Your Odometry<br><a href='http://arxiv.org/pdf/2609.25900'>论文</a></td><td>论文指出现有里程计评估用RMSE等点指标忽略协方差的问题，提出以严格适当评分规则连同不确定度一起评分的方法。<br>
◆ 严格适当评分规则同时评估估计值与协方差：无协方差时退化为点指标，有协方差时可诊断协方差不一致性。<br>
◆ 协方差编码估计器置信度并加权各方向误差，避免对高不确定方向的高误差过度惩罚。<br>
◆ 提出单边成对检验，无需真值即可暴露两个估计器中至少一个的过度自信。<br>
◆ 开源框架smfeval实现评分规则与检验，并用于地面LiDAR-惯性里程计平移分量的不确定度质量评估。<br>
◆ 在四个滤波器中均发现过度自信，最差案例报告厘米级确定度却对应公里级误差；溯源发现滤波器给LiDAR量测分配了超过其实际携带的新息信息。</td></tr>
<tr><td>2026-09-20</td><td>PRIMO: Prior-Informed Odometry from Human-Motion Tracking for Humanoid Robots<br><a href='http://arxiv.org/pdf/2609.23610'>论文</a> | <a href='https://github.com/Agibot-Spatial-Intelligence/PRIMO'>代码</a></td><td>论文针对仿真训练的人形机器人本体感知里程计面临训练动作分布受限和仿真到现实迁移不可靠的问题，提出PRIMO方法，通过让机器人在仿真中跟踪多样化的重定向人体动作来生成里程计监督，并结合物理与对称性先验的结构化估计器提升泛化能力。<br>
◆ 数据层面：利用人形机器人跟踪重定向人体动作生成里程计监督，使监督信号与部署策略解耦，拓宽训练动作分布。<br>
◆ 模型层面：提出先验知情估计器，用物理和对称性先验约束速度与旋转预测，并设计粗原始上下文通路保留传感器原始信息以增强仿真到现实泛化。<br>
◆ 在统一真机协议下，PRIMO相较最强外部基线在各域指标比较中平均误差降低31.6%至61.7%。<br>
◆ 在两个运动策略版本间，策略专家模型出现对称交叉失效，而跟踪-运动训练将相反策略仿真平均误差降低86.8%至94.6%。<br>
◆ 在真实动态运动中，跟踪-运动训练相较两部署策略并集训练将平均误差降低69.2%至81.7%；先验知情估计器在仿真与真机中均持续优于无约束版本。</td></tr>
<tr><td>2026-09-16</td><td>CAR-EnKF: A Covariance-Adaptive and Recalibrated Ensemble Kalman Filter Framework<br><a href='http://arxiv.org/pdf/2604.17343'>论文</a> | <a href='https://github.com/Shida-Jiang/CAR-EnKF-A-Covariance-Adaptive-and-Recalibrated-Ensemble-Kalman-Filter-Framework}'>代码</a></td><td>本文针对传统集合卡尔曼滤波在非线性量测下易过度自信、协方差膨胀仅能间接补救的问题，提出协方差自适应与重校准的CAR-EnKF框架。<br>
◆ 方法上在集合均值更新后对所选卡尔曼增益的协方差效应进行重校准，并引入由量测非线性驱动的半正定协方差补偿。<br>
◆ 采用归一化新息平方反馈律在线自适应调整补偿幅度，重校准与条件回退机制继承自作者此前的非线性卡尔曼滤波框架。<br>
◆ 为随机EnKF和集合变换卡尔曼滤波ETKF分别发展了协方差匹配实现，并设计了EnKF专用的协方差补偿与基于NIS的自适应策略。<br>
◆ 理论上，所得到的修正在线性量测条件下可退化为传统更新，保证了方法的一致性与兼容性。<br>
◆ 在基于特征的SLAM和Lorenz-96实验中，CAR-EnKF的RMSE低于传统EnKF基线，尤其在低量测噪声条件下优势更明显。</td></tr>
<tr><td>2026-08-30</td><td>VeloBins: Learning Velocity and Its Uncertainty via Bins and Error-Conditioned Gaussian Labels for Aerial Inertial Odometry<br><a href='http://arxiv.org/pdf/2608.29720'>论文</a></td><td>针对航空惯性里程计中速度回归难、不确定性估计需独立解码器且易过置信的问题，VeloBins将速度回归重构为离散速度箱分类任务，从箱分布的期望解码速度、方差解码不确定性。<br>
◆ 方法上取消独立不确定性解码器，直接由分类分布同时获得速度与不确定性，简化训练。<br>
◆ 提出误差条件高斯标签监督不确定性，以真实速度为中心、以速度误差为标准差，实现显式不确定性监督。<br>
◆ 在四个航空数据集（含自由机动飞行、27克纳米四旋翼、超21米每秒无人机竞速）上取得全部最低平均误差。<br>
◆ 相比最强基线，速度、相对轨迹、绝对轨迹误差分别降低3-27%、8-40%、6-53%。<br>
◆ 虽未优化NLL损失，却获得最低NLL和最佳滤波器一致性，验证了不确定性监督的有效性。</td></tr>
<tr><td>2026-08-30</td><td>A Sliding Window Filter on the Galilean Group for Consistent Aided Inertial Navigation with Unknown Measurement Delays<br><a href='http://arxiv.org/pdf/2608.29514'>论文</a></td><td>论文针对辅助惯性导航中辅助传感器测量存在未知恒定延迟的问题，提出在伽利略群上联合估计延迟与导航状态的滑动窗口滤波方法。<br>
◆ 将联合估计问题建立在特殊伽利略群上，为运动与时间均存在不确定性的辅助导航提供自然的状态空间结构。<br>
◆ 分析联合延迟与状态估计的可观测性，发现单个延迟测量下模型存在精确对称性：延迟变化可由导航状态变化补偿而测量不变。<br>
◆ 指出逐条处理测量会使虚假信息沿测量雅可比零空间方向泄漏，导致过度自信和不一致的估计；而融合多个时刻的测量可在轨迹信息足够时消除该方向。<br>
◆ 据此设计滑动窗口滤波器，保留短时导航状态历史并在活动窗口内联合施加延迟辅助校正。<br>
◆ 仿真表明不维持足够窗口的估计器会迅速高度不一致，而即使较短的滑动窗口也能通过提供可观测性所需的时间支撑显著提升一致性。</td></tr>
<tr><td>2026-08-11</td><td>When Your State Estimator Has Lost The Plot: Detecting Estimator Failures Via Spectral Analysis<br><a href='http://arxiv.org/pdf/2608.10623'>论文</a></td><td>论文针对状态估计器在未建模扰动下失效却缺乏有效自省检测的问题，提出一种与传感器无关的自省方法，通过分析近期速度估计的频域功率分布来评估估计器健康状态。<br>
◆ 方法不依赖特定传感器模态，仅对估计器输出的速度信号做频域分析，计算信号功率、频谱带宽和熵等指标。<br>
◆ 在室外飞行数据上验证，涵盖视觉惯性、激光惯性、雷达惯性三种本质不同的里程计框架。<br>
◆ 实验发现健康与退化估计之间在频谱功率上存在一致差异，可检测出51%至58%的标注失效，精确率为60%至84%。<br>
◆ 结果表明简单的频域分析即可作为轻量级自省工具，补充现有鲁棒性技术，适用于真实机器人部署。<br>
◆ 该工作为状态估计器失效检测开辟了频域分析这一有前景的新方向。</td></tr>
<tr><td>2026-07-10</td><td>Iterated Invariant EKF for 3D Landmark-Aided Inertial Navigation<br><a href='http://arxiv.org/pdf/2607.00145'>论文</a></td><td>本文针对三维路标辅助惯性导航中经典SO(3)-EKF存在虚假可观性问题、IEKF测量更新不完全满足状态相容性的不足，首次将迭代不变扩展卡尔曼滤波（IterIEKF）形式化并应用于基于路标的惯性三维定位问题。<br>
◆ 将系统动力学建模为李群上的群仿射系统，并首次把IterIEKF框架完整引入路标辅助惯性三维定位。<br>
◆ 通过迭代测量更新，在低噪声条件下保证估计状态停留在观测状态流形上，并将不确定性限制在其切空间内。<br>
◆ 数值仿真表明，该方法在估计精度和一致性两方面均优于经典SO(3)-EKF、迭代SO(3)-EKF和IEKF。<br>
◆ 结果验证了IterIEKF在抑制虚假可观性、提升滤波器一致性方面的有效性，为路标辅助惯性导航提供了新的实用方案。</td></tr>
<tr><td>2026-06-17</td><td>Observability and Consistency Analysis for Visual-Inertial Navigation with Anchored Feature Parameterizations<br><a href='http://arxiv.org/pdf/2606.19307'>论文</a></td><td>本文研究采用锚定特征参数化的视觉惯性导航系统（VINS）的可观测性与一致性，通过理论分析与仿真及真实实验验证其性能优势。<br>
◆ 证明锚定路标参数化下VINS的不可观测子空间与路标估计状态无关，无需额外修正即可提升估计器一致性。<br>
◆ 发现不可观测子空间仍依赖导航状态估计，因此需额外的强制一致性技术，并提出两种改进方法。<br>
◆ 仿真结果表明，所有采用锚定特征参数化的估计器相比全局参考系下估计特征的算法一致性更优，尤其在特征初始化较差时优势明显。<br>
◆ 在TUM-VI数据集真实实验中，仅使用锚定特征表示即可达到与采用全局特征表示的一致性改进估计器相当的性能。<br>
◆ 总体表明锚定特征参数化对VINS具有显著益处，能有效改善一致性且无需复杂修正。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='气压辅助导航与高度估计'>气压辅助导航与高度估计</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-09</td><td>WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation<br><a href='http://arxiv.org/pdf/2612.14306'>论文</a> | <a href='https://github.com/Hyunho111/WOLF'>代码</a></td><td>WOLF针对轮式编码器缺少横滚和俯仰观测、现有方法依赖假设或轨迹推导地形导致垂直漂移的问题，提出一种单目视觉-轮式里程计，将观测到的地面表面引入轮式预积分。<br>
◆ 利用单目度量深度基础模型在每个关键帧获取地面观测。<br>
◆ 将地面观测表示为沿行驶路径的地面法向场，并用其路径导数将SE(2)轮式增量提升为SE(3)。<br>
◆ 在相同前端与估计器的受控对比中，Complex Urban城市子集平均RPEz较最佳替代配置降低18.3%。<br>
◆ 在两个公开数据集上，其平移误差在评估的VIO和VIWO系统中最低，并可实时运行。<br>
◆ 源代码已开源。</td></tr>
<tr><td>2026-11-25</td><td>CADENCE: Sensor-GroundedWorld-Consistent Gaussian SLAM for Collaborative Mobile Reconstruction<br><a href='http://arxiv.org/pdf/2611.34549'>论文</a></td><td>针对异构设备观测退化与跨设备关联不可靠导致共享高斯地图易被污染的问题，论文提出CADENCE协作高斯SLAM系统，将跨设备匹配发现与“是否及如何更新地图”的决策分离。<br>
◆ 设计传感器锚定的区域记忆，综合外观、相对位姿、重力、气压高度与观测质量对候选同伴区域排序，在未训练房屋上AUROC达0.95至0.97，优于外观检索。<br>
◆ 采用确定性几何验证与可选物理检查决定匹配是否接受，将错误关联率控制在0.5%以下。<br>
◆ 匹配接受后，用基于不同线索的独立置信度分别控制其对位姿约束、几何、外观和记忆的贡献，使颜色不可靠时深度仍可有效利用，八种退化下平均PSNR损失由2.66dB降至1.05dB。<br>
◆ 本地跟踪与建图、验证、网络模块相互隔离，提升系统鲁棒性。<br>
◆ 在十二个留出iPhone扫描上实现平均绝对轨迹误差6.98cm，精化地图的平均渲染质量优于基线。</td></tr>
<tr><td>2026-11-18</td><td>Proprioceptive Simultaneous Base and Terrain Elevation Estimation for Legged Robot Locomotion<br><a href='http://arxiv.org/pdf/2611.24310'>论文</a></td><td>论文针对视觉退化环境下腿足机器人仅靠本体感知时高度参考漂移的问题，提出将地形作为持久性地标、实时联合估计基座位姿与地形高程的SBEE框架。<br>
◆ 采用左不变扩展卡尔曼滤波进行浮动基座估计，并与栅格高程图双向耦合，形成以地形高程替代地标的类SLAM闭环。<br>
◆ 稳定足端接触时向地图插入带不确定性的高度采样，已建图栅格再作为不确定性加权的高度伪观测反馈，起类似回环约束的作用。<br>
◆ 与接触辅助不变滤波不同，该滤波器直接使用运动学速度测量而不为每条腿增广接触状态，状态维度与腿数无关。<br>
◆ 在MuJoCo四足与双足平台及ANYmal-D GrandTour数据集296米行走中验证，绝对轨迹误差较三种先进本体感知估计器中最优者降低22.1%。</td></tr>
<tr><td>2026-11-17</td><td>Pressure Drop: Gravity Vector Estimation from a Distributed Barometric Pressure Sensor Array<br><a href='http://arxiv.org/pdf/2611.23120'>论文</a></td><td>论文针对移动机器人SLAM中重力向量依赖间接观测的问题，提出利用分布式气压高度计阵列直接观测重力方向的新方法。<br>
◆ 方法上通过气压高度计测量直接估计重力向量方向，并给出估计噪声的理论分析，用大量实验验证，同时评估传感器间距对估计精度的影响。<br>
◆ 半静态场景下 tilt 估计中位误差达到0.87度。<br>
◆ 与基于IMU的先进方法对比，在高动态场景中性能相当，在加速度计饱和的特定情况下甚至更优。<br>
◆ 额外实验将所提方法集成到ICP算法中，展示了在机器人系统中的潜在应用价值。</td></tr>
<tr><td>2026-11-14</td><td>Long-Horizon Causal Inertial Odometry in Multistory Buildings<br><a href='http://arxiv.org/pdf/2611.19387'>论文</a></td><td>论文针对多层建筑内电梯/扶梯场景中步态激励消失、短窗惯性里程计输出退化并系统性低估垂直位移的问题，提出长时程因果惯性里程计框架LTCA。<br>
◆ 方法核心是将每1秒惯性窗口压缩为1Hz运动令牌，在60秒有界因果缓存上维持起始事件建立的运动状态，实现长时程建模。<br>
◆ 引入可插拔气压计分支，在线时通过局部差分高度观测为垂直通道提供直接高程约束。<br>
◆ 采用在线/回退配对条件训练，使气压计在训练中正则化两种模式共享的表征，推理时禁用气压计可回退纯惯性模式。<br>
◆ 在自建MSIO九栋建筑基准上，RoNIN和TLIO实例在线时Seen/Unseen的ATE-3D分别为2.83/4.18米和2.44/5.12米。<br>
◆ 禁用气压计回退纯惯性后误差为3.24/4.28米和2.64/5.23米，仍优于所有原生短窗基线，并在公开RoNIN和TLIO基准上得到验证。</td></tr>
<tr><td>2026-11-02</td><td>A Tightly Coupled Magnetic-Inertial SLAM System for Field Robots<br><a href='http://arxiv.org/pdf/2611.03106'>论文</a></td><td>论文针对GNSS拒止且视觉与激光退化环境下野外机器人定位不可靠的问题，提出MISLAM——一种仅用IMU与九磁强计阵列的紧耦合磁惯性SLAM系统，不依赖外部里程计或平台运动假设。<br>
◆ 方法上将惯性导航模型与局部多项式磁场模型结合用于短期运动估计，并以全局高斯过程磁场模型配合误差状态卡尔曼滤波实现漂移校正。<br>
◆ 在三个室内手持装置数据集上离线评估，总端点闭合误差相较磁惯性里程计降低45.7%至78.0%。<br>
◆ 在弱光条件下视觉惯性里程计失效后MISLAM仍保持跟踪，水平闭合误差为0.332米。<br>
◆ 垂直漂移仍是该系统的局限，但结果支持磁惯性SLAM作为视觉退化条件下机器人传感器套件的互补定位手段。</td></tr>
<tr><td>2026-10-27</td><td>SVIn+: Multi-Modal Framework for Robust Underwater State Estimation using 3D Sonar, Visual-Inertial, Water-Pressure, and DVL<br><a href='http://arxiv.org/pdf/2610.36454'>论文</a> | <a href='https://cmburgul.github.io/projects/svin+/'>代码</a></td><td>本文针对低能见度水下环境中自主水下航行器可靠状态估计的难题，提出多传感器融合框架SVIn+，将IMU、相机、水压传感器、DVL与紧凑型3D声呐统一纳入紧耦合非线性优化。<br>
◆ 在开源视觉惯性SLAM系统SVIn基础上，将水压与DVL测量紧耦合集成进非线性优化，提升估计精度。<br>
◆ 引入分层架构，利用KISS-ICP解耦前端输出作为因子图中的相对位姿因子，在利用3D声呐结构信息的同时保持计算效率。<br>
◆ 通过沉船与珊瑚礁实地部署验证，结果表明该方法有效抑制漂移并保持全局一致性。<br>
◆ 公开代码与数据集，支持水下多模态融合的后续研究。</td></tr>
<tr><td>2026-10-04</td><td>GR-LIO: A Local Ground-Aware LiDAR-Inertial Odometry System Using Body-to-Ground Height<br><a href='http://arxiv.org/pdf/2610.05546'>论文</a></td><td>本文针对现有LIO系统未充分利用局部地面几何约束的问题，提出一种基于滤波的局部地面感知LIO框架，将局部地面平面几何显式融入状态估计以提升定位精度与计算效率。<br>
◆ 创新性地用机器人朝向与体到地高度参数化局部地面平面，并在状态估计中连续传播该平面。<br>
◆ 基于体到地几何模型实现高效可靠的地面分割，并将地面点通过点到面几何约束融入滤波更新。<br>
◆ 引入平面运动更新，利用传播的局部地面平面作为额外几何约束，有效抑制垂直漂移并提升鲁棒性。<br>
◆ 设计针对初始未知体到地高度的高效初始化策略，并配合在线标定过程持续优化。<br>
◆ 在多个公开基准数据集和自采真实场景数据集上验证，定位精度和计算效率均持续优于代表性LIO方法。</td></tr>
<tr><td>2026-10-03</td><td>Probabilistic Pedestrian Forecasts from a Handheld Phone: World-Frame Heat Maps, Visual-Inertial Height Drift, and Evaluation without Ground Truth<br><a href='http://arxiv.org/pdf/2610.04736'>论文</a></td><td>论文面向手机单目视觉惯导条件下保持地面参考的行人短期概率预测问题，提出结合检测、射线-平面投影、重力对齐跟踪与U-Net概率热图预测的系统。<br>
◆ 将行人提升至地面并在重力对齐米制帧中跟踪，以逐步概率图输出预测，在SDD和EgoTraj-Bench上训练NLL损失模型。<br>
◆ 发现手持ADVIO中垂直VIO漂移和用户楼层变化会悄然缩放单目地面位置，采用低通滤波高度并固定相机离地高度可避免，但扶梯上存在滞后。<br>
◆ 在SDD和EgoTraj-Bench测试集上，4.8秒时最终预测器较拟合匀速高斯基线分别降低NLL 1.51和1.37 nats。<br>
◆ 无真值时以跟踪器后续原始测量自洽评分，在七个留出片段上1.2、2.4、4.8秒均优于基线，但提升幅度不足开发片段一半。<br>
◆ 探索性分析显示重采样片段会令部分区间包含零，重校准后网络仅在1.2秒显著更优，而用手机自身位姿替代参考位姿时网络优势更大。</td></tr>
<tr><td>2026-09-18</td><td>Contact-Constrained Lower-Limb Joint-Offset Calibration for Humanoid Robots<br><a href='http://arxiv.org/pdf/2609.02306'>论文</a></td><td>论文针对人形机器人下肢关节编码器偏移标定依赖外部动捕或标靶的问题，提出仅利用机载关节编码器和骨盆IMU、在静态双足支撑下完成自包含标定的框架，通过最小化正向运动学中脚间变换随姿态变化的离散度求解12维偏移向量。<br>
◆ 方法上将双足固定时脚间变换应恒定作为约束，构建非线性最小二乘问题，并用Hessian特征结构分析揭示平行俯仰轴导致的旋转耦合及可观测性规律。<br>
◆ 针对A3的pitch-roll-yaw关节顺序，指出髋roll与髋yaw激励可降低髋pitch耦合，并用站立姿态膝先验锚定弱俯仰链分解。<br>
◆ 仿真与实机注入测试表明标定一致有效，留出记录上A3足高RMS残差从4.26降至2.20 mm，A2从8.03降至1.43 mm。<br>
◆ 独立LiDAR-惯性参考验证了俯仰耦合通道，去除注入俯仰偏移后腿式里程计垂直漂移向LiDAR轨迹回归。<br>
◆ 结论是少量静态双足站姿即可为充分激励方向提供接触一致修正，但弱俯仰链中个体偏移仍依赖先验。</td></tr>
<tr><td>2026-07-14</td><td>Attitude Estimation Using Inertial and Barometric Measurements<br><a href='http://arxiv.org/pdf/2607.13254'>论文</a></td><td>本文针对GNSS拒止和高加速飞行条件下IMU无法区分重力加速度与惯性加速度导致倾角估计不可靠的问题，提出利用气压高度计辅助的姿态估计架构，为非线性SO(3)观测器提供垂直运动互补信息。<br>
◆ 设计确定性Riccati观测器级联互补滤波器，在一致可观测条件下保证几乎全局渐近稳定，并保持姿态动力学的几何结构。<br>
◆ 提出在SO(3)×R2上演化的非线性观测器，将IMU测量作为输入、气压计与磁力计测量作为输出统一建模，在放宽的一致可观测条件下保证局部指数稳定。<br>
◆ 通过仿真和真实飞行数据验证，表明气压计辅助估计在最少传感配置下轻量、可靠且有效。<br>
◆ 结果为传统速度测量不可用或退化时提供了一种实用的姿态估计替代方案。</td></tr>
<tr><td>2026-06-12</td><td>ForestBack: Breadcrumb-Based Pedestrian Dead Reckoning for Infrastructure-Free Return Navigation<br><a href='http://arxiv.org/pdf/2606.14421'>论文</a></td><td>ForestBack提出一种无需外部基础设施的行人返程导航框架，通过面包屑式行人航位推算记录并反向重建行走路径，解决GPS拒止环境下的可靠返回导航问题。<br>
◆ 系统将用户行走路线记录为可逆的面包屑节点序列，无需GPS、Wi-Fi、蓝牙信标或预装基础设施即可生成反向路径引导。<br>
◆ 方法融合加速度步态检测、自适应步长估计、磁力计辅助航向估计、气压高度校正和双向面包屑路径重建。<br>
◆ 在含五个检查点的室内避障路线中采集36次行走试验、42474个时序样本进行评测。<br>
◆ 相比传统PDR，平均RMSE从1.129米降至0.965米，提升15.76%；平均终点误差从1.781米降至1.388米。<br>
◆ 转向事件检测一致性约99.90%，并公开数据集与分析笔记以支持可复现与后续基准测试。</td></tr>
<tr><td>2026-06-02</td><td>MARIO: Motion-Augmented Real-Time Multi-Sensor Inertial Odometry<br><a href='http://arxiv.org/pdf/2606.02996'>论文</a></td><td>论文针对纯惯性里程计在人体日常活动中易漂移、噪声大的问题，提出将人体运动学先验与轻量多传感器融合相结合的新范式。<br>
◆ 通过学习的IMU推断姿态先验，将惯性里程计锚定于人体运动学，引入物理一致的运动约束，并集成到现有IO架构中。<br>
◆ 在规模为先前工作5倍的Nymeria数据集上，位置漂移最多降低36%。<br>
◆ 提出传感器融合框架，引入商用AR眼镜已有的磁力计、气压计和辅助IMU等轻量传感器信号。<br>
◆ 融合策略使位置漂移最多降低42%，提升了多样运动条件下的鲁棒性与泛化能力。<br>
◆ 统一人体运动 kinematics 与多模态感知，为无摄像头人体追踪设立了更准确、更鲁棒的新基准。</td></tr>
<tr><td>2026-05-23</td><td>Elevator-LIO: Robust LiDAR-Inertial Odometry for Multi-Floor Navigation under Elevator-Induced Non-Inertial Motion<br><a href='http://arxiv.org/pdf/2605.24495'>论文</a> | <a href='https://xiaofan4122.github.io/Elevator_LIO_Page/'>代码</a></td><td>本文针对机器人在电梯非惯性运动下跨楼层定位难题，提出Elevator-LIO激光惯性里程计框架，通过解耦机器人相对电梯运动与电梯自身运动实现连续稳定状态估计。<br>
◆ 创新提出解耦状态估计模型，将机器人相对运动与电梯运动分别建模，并嵌入模式依赖的迭代误差状态卡尔曼滤波框架，普通环境退化为常规LIO，电梯环境可传播与约束更新电梯相关状态。<br>
◆ 设计电梯模式管理器，利用激光测距统计与估计状态检测进出电梯事件，并在电梯停止时引入事件触发的零速与零加速度更新以抑制垂直漂移累积。<br>
◆ 采用自适应体素降采样策略，在环境尺度剧烈变化时保持有效点数量稳定。<br>
◆ 在20个真实序列共79次电梯乘坐中验证，所有序列保持连续定位精度，17个序列终端高度误差低于1厘米，现有代表性系统表现不佳。<br>
◆ 在Hilti 2022/2023数据集上保持标准室内场景的竞争力。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='vln'>VLN</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>Adaptive Fast-Slow UAV Navigation with Scene Complexity Awareness<br><a href='http://arxiv.org/pdf/2612.16456'>论文</a></td><td>论文针对无人机视觉语言导航中统一使用复杂VLM推理带来不必要延迟与算力开销的问题，提出快慢分离的自适应导航框架。<br>
◆ 将导航解耦为慢系统高层航点决策与快系统低层飞行执行，慢系统按当前导航状态难度动态调整VLM推理预算。<br>
◆ 快系统负责航点间运动规划，将选定航点转化为安全可执行轨迹。<br>
◆ 引入场景复杂度评分来估计当前决策难度，据此协调快慢两系统的推理与执行。<br>
◆ 相比每步都做完整推理的慢系统基线，平均VLM推理时间减少49.4%，飞行时间减少65.2%。<br>
◆ 相比代表性先进方法，飞行速度达2.57倍且不牺牲导航成功率。</td></tr>
<tr><td>2026-12-08</td><td>Height-Aware World Modeling for Continuous Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.13264'>论文</a></td><td>论文针对连续环境视觉语言导航中相机高度变化导致视觉表征不一致和性能下降的问题，提出将高度变化建模为统一具身过渡空间中的垂直具身动作，并设计高度感知世界建模框架HAWM。<br>
◆ 构建R2R-CE上的七高度评测协议，系统量化相机高度变化对导航性能的影响。<br>
◆ 提出动作条件潜在动力学模型，预测环境和表征在平面与垂直具身动作下的演化。<br>
◆ 设计观测-想象世界状态构建机制，将真实与想象证据组织到统一世界状态接口中，且不假设两者同等可靠。<br>
◆ 推理时无需额外视觉输入，智能体即可基于已有观测和想象证据进行推理。<br>
◆ 七高度协议下实验表明跨相机高度鲁棒性显著提升，并在多个VLN-CE骨干上取得一致增益。</td></tr>
<tr><td>2026-12-08</td><td>Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.13021'>论文</a></td><td>论文针对VLN中动作生成仅依赖静态历史摘要、 past观察与未来运动建模不足的问题，提出TriPNav时序框架，通过回顾、检查与前瞻三重时间视角增强VLM引导的轨迹策略。<br>
◆ 方法上不再简单缓存历史上下文，而是从过去记忆中检索与动作相关的证据，实现回顾性建模。<br>
◆ 同时基于任务先验预测未来表征，使策略能推理运动可能带来的感知后果，实现前瞻性建模。<br>
◆ 策略从过去、现在、未来三重时间视角联合生成动作，可恢复已不可见信息并生成时间上连贯的连续轨迹。<br>
◆ 在VLN-CE基准和真实环境部署中取得最优性能，并展现出良好的实际导航泛化能力。</td></tr>
<tr><td>2026-12-08</td><td>AeroWAM: Progress-Aware World Action Model for Long-Horizon Aerial Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.12981'>论文</a></td><td>AeroWAM针对现有无人机视觉语言导航方法在受限杂乱环境中难以执行长时程指令的问题，提出一种带进度感知的世界动作模型。<br>
◆ 方法上构建紧凑时序视觉记忆，将历史观测压缩为带时间编码的视觉token，与当前指令经交叉注意力共同条件化扩散Transformer，生成具备历史感知的动作。<br>
◆ 联合预测终止信号、飞行动作与未来状态，使终止决策同时考虑已完成进度与预期运动结果，显著提升子指令完成预测的可靠性。<br>
◆ 在IndoorUAV基准上大幅优于现有方法，未见环境中长时程成功率提升26.27个百分点。<br>
◆ 采用激活引导剪枝与潜变量引导蒸馏降低推理成本，在Jetson Orin NX上达到1.3 Hz推理速率。<br>
◆ 实现全机载推理，在受限环境中按长时程语言指令完成连续平滑的真实飞行。</td></tr>
<tr><td>2026-12-07</td><td>STEMFly: Enhancing UAV Vision-Language Navigation via Sensor Grounding, Temporal Diversity and Episodic Memory<br><a href='http://arxiv.org/pdf/2612.11683'>论文</a></td><td>论文针对无人机视觉语言导航中仅依赖RGB输入、离散帧无法捕捉时序动态、缺乏情景记忆三大局限，提出统一框架STEMFly，通过传感器信号接地、时间多样性和情景记忆增强导航性能。<br>
◆ 引入多模态传感器线索并嵌入语义接地的语言表示，突破对纯RGB输入的依赖。<br>
◆ 基于视觉多样性选择信息量大的观测构建时间丰富序列，捕捉底层时序动态。<br>
◆ 引入情景记忆检索验证导航结果，产生更可靠的终止判断。<br>
◆ 修正OpenUAV基准的标注不一致问题并发布更新评测协议。<br>
◆ 在原始基准Test Unseen Object划分上成功率提升7.89%、SPL提升6.32%，导航误差降低9.25米，修正基准上同样验证一致提升。</td></tr>
<tr><td>2026-12-07</td><td>GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.11564'>论文</a></td><td>GEAR-Nav针对视觉语言导航VLA模型依赖昂贵机器人演示、且野外视频缺乏动作与目标标注的问题，提出利用无标注自我中心视频适配预训练VLA进行目标导航的方法。<br>
◆ 通过离线三维重建与度量目标定位构建解析训练能量，涵盖避碰、间隙、到达目标、进度和运动平滑五项约束。<br>
◆ 训练预言机对候选路径的路径点求能量梯度，并用线搜索选择修正步，动作头学习这些路径点更新以迭代精化采样初始路径。<br>
◆ 采用迭代数据集聚合，在模型诱导的中间路径上收集几何监督，扩展轨迹生成全过程的训练覆盖。<br>
◆ 将几何目标中的空间推理蒸馏进动作头，推理时仅用RGB观测和导航目标，无需场景重建、距离图或能量监督。<br>
◆ 在300对帧—目标上，14步精化将中位终点距离从8.87米降至1.26米；Isaac Sim成功率89.0%，真实世界无接触无安全干预成功率86.7%，无碰撞试验中平均最小间隙比VEGA高6.7厘米。</td></tr>
<tr><td>2026-12-06</td><td>NeuroSafeNav: Scene-Adaptive Neuro-Symbolic Navigation with Cascade Caching and Spatial Memory<br><a href='http://arxiv.org/pdf/2612.10030'>论文</a></td><td>NeuroSafeNav针对VLA模型在语言引导导航中易误识别地标、难以从局部观测估计障碍距离与可通行空间、重复推理带来延迟以及场景变化导致引导过期和路线阻塞等问题，提出一种场景自适应神经符号导航框架。<br>
◆ 提出神经符号场景 grounding，利用度量场景几何辅助视觉语言模型定位障碍并识别可通行空间。<br>
◆ 设计多级缓存与空间记忆机制，复用运动规划与语义上下文以减少冗余推理，按需刷新引导并保留视野外几何信息。<br>
◆ 引入安全感知重规划，在已观测自由空间内计算绕行或安排等待，并用反射护盾在每条运动指令前检查间隙与停止可行性。<br>
◆ 在DynaNav上，NeuroSafeNav相比先前方法取得更高成功率、更高SPL和更低碰撞率，同时延迟更低。</td></tr>
<tr><td>2026-12-06</td><td>HumanWay: Human-Centric Social Reasoning and Trajectory-Guided Planning for Zero-Shot Vision-and-Language Navigation in Dynamic Multi-Human Environments<br><a href='http://arxiv.org/pdf/2612.09913'>论文</a></td><td>论文针对动态多人类环境中零样本视觉语言导航需同时实现安全避障与人类语义-运动-导航决策一致关联的问题，提出HumanWay框架以统一人类理解、运动预测与导航执行。<br>
◆ 提出以人为中心的预测性社会推理模块PHSR，融合人类活动语义、空间关系与预期运动，形成可执行的人类相关路点供多模态大模型高层决策。<br>
◆ 提出轨迹引导的人类感知规划模块TG-HAP，将时序一致的人类运动预测与预测感知规划耦合，使机器人能预判人机冲突并调整局部导航行为。<br>
◆ 在HA-VLNCE数据集上验证，成功率提升20%。<br>
◆ 碰撞率降低65%，总碰撞率降低93%。</td></tr>
<tr><td>2026-12-06</td><td>AeroPilot: Unifying Aerial Vision-Language Navigation through Skill Composition<br><a href='http://arxiv.org/pdf/2612.09613'>论文</a> | <a href='https://lz6years.github.io/AeroPilot-Docs/'>代码</a></td><td>AeroPilot针对现有空中视觉语言导航方法需针对不同基准定制模型或流程的问题，提出基于可复用技能与共享执行机制的统一智能体框架。<br>
◆ 将知识、感知、物理操作与进度控制组织为共享技能库，由多模态大语言模型根据指令和交互上下文选择并组合工具，通用运行时负责执行调用并返回反馈。<br>
◆ 为支持长程导航，按时间顺序关联观测、测量运动、工具调用及结果，并通过历史压缩、近期交互保留和视觉证据选择构建决策上下文。<br>
◆ 在UAV-Flow和AerialVLN-S上仅用前向观测即分别提升成功率12.09-13.19和3.41-5.72个百分点。<br>
◆ 在TravelUAV上总体成功率仅比已训练基线低0.29个百分点。<br>
◆ 消融实验验证了交互历史组织与可复用技能的贡献。</td></tr>
<tr><td>2026-12-05</td><td>TRACE-J: Task-State Revision with Action-Conditioned Experience for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.08977'>论文</a></td><td>论文针对VLM基座视觉语言导航中候选路点选择存在的读出不可靠且耗时、任务状态错误持续传播、验证代价高三类耦合问题，提出TRACE-J框架，以动作条件化经验支持任务状态修订。<br>
◆ 提出顺序校准的Jev式决策（OC-Jev），通过首token打分与顺序校准聚合，缓解候选顺序偏差并降低推理延迟。<br>
◆ 构建可修订经验图（REG），将子任务状态与其支撑证据及前驱依赖关联，从而定位并修订受影响的任务状态。<br>
◆ 设计选择性完成验证（SCV），按需调度定向审查并在触发撤回前确认矛盾证据，降低全量复检开销。<br>
◆ 在R2R-CE全量val-unseen上达到54.2%成功率，较最强全量基线高5.3点，较最高子集基线高4.9点。<br>
◆ 在RxR-CE上达到44.79%成功率与56.60 nDTW，平均路点决策时间分别为0.43秒和0.45秒。</td></tr>
<tr><td>2026-12-05</td><td>LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.08956'>论文</a> | <a href='https://yangning-k.github.io/LoopVLN/'>代码</a></td><td>针对现有agentic VLN将所有控制交给同一高层推理器、导致局部移动也需频繁调用昂贵模型的问题，论文提出LoopVLN双脑架构，将高层推理环与VLA执行环解耦耦合。<br>
◆ 内环由紧凑VLA策略在接收局部子目标后，基于实时观测自主预测短动作块并闭环调整运动，避免逐步调用大模型。<br>
◆ 为提升偏差鲁棒性，用扰动轨迹、专家重标注策略状态和显式完成监督构造子目标片段来训练内环策略。<br>
◆ 外环监控步级执行，在局部完成、中断或预算耗尽时接收执行报告，据此进行路线级重规划与回溯。<br>
◆ 在OpenNav-100上达到77.7%成功率，超最强基线6.0个百分点，同时高层VLM调用减少69.2%（3.2倍），中位回合时间缩短8.9倍。<br>
◆ 在R2R-CE val-unseen取得74.3% SR的SOTA，RxR-CE零样本SR达72.1%，并在Unitree G1人形机器人三个真实场景30次试验全部完成且无需真实世界微调。</td></tr>
<tr><td>2026-12-04</td><td>Which Errors Change the Stop? Exact Stopping Diagnostics for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.07064'>论文</a></td><td>论文针对视觉语言导航中机器人何时停止以及哪些误差会改变停止决策的问题，提出基于固定轨迹的逐回合账本审计方法，将停止失败精确分解为三类并给出可部署停止的精确诊断。<br>
◆ 提出逐回合失败分解账本，区分未进入成功区域、进入但停在区域外、以及行进过远后停在区域内三种失败，实现成功率与SPL损失的精确逐回合分解。<br>
◆ 发现终点检索瓶颈在检索协议而非指令措辞：终端子句和显式地标查询均无法改善端点检索。<br>
◆ 揭示单调距离误差不改变离线最优停止，而13%的尺度低估会使因果阈值从129个成功停止骤降至20个（同一154条轨迹）。<br>
◆ 刻画阈值正确停止的尺度区间为并集，非空当且仅当估计最优值落在成功区域内；六个闭环 rollout 的可接受带仅3-7%宽且互不相交，无全局尺度适用，逐场景校准下学习估计损失11个百分点。<br>
◆ 目标偏移ε使停止提前ε，可修复视界为0.29米而实测检索误差达12.9米，从而将排序保真与可部署停止区分开，为每个VLN回合的最后决策提供精确记账。</td></tr>
<tr><td>2026-12-04</td><td>How Far Can We Compress? On the Limits of KV Caching for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.06975'>论文</a></td><td>论文针对视觉语言导航智能体KV缓存压缩中“保留哪些条目”与“以何种精度存储”两个决策通常共用同一注意力重要性排序的假设，提出操作感知的压缩方法OpKV。<br>
◆ 发现条目可能删除代价高却能容忍低精度存储，注意力排名无法同时适配删除与量化两种不同操作。<br>
◆ 通过离线实验验证：将排序与具体操作匹配，可在相同操作数和字节数下将参考动作NLL降低2%至11%。<br>
◆ 提出免训练方法OpKV：用注意力分数指导删除，用基于模型已生成查询的注意力输出重建损失指导精度分配。<br>
◆ 在R2R-CE和RxR-CE共18,372次闭环执行中，三个框架上以约18倍名义视觉KV压缩率保留95.67%至101.97%的未压缩导航成功率。<br>
◆ 表明操作特定信号是超越共享注意力排名的KV缓存压缩互补维度。</td></tr>
<tr><td>2026-12-03</td><td>World as Interface: Unlocking Frontier Agents for Embodied Navigation through Interactive 3D Worlds<br><a href='http://arxiv.org/pdf/2612.05553'>论文</a></td><td>论文针对具身智能体需从零散观测中在脑内重建空间布局的问题，提出将持久化重建的三维世界作为可交互接口，让预训练前沿智能体主动探查与行动，并构建了免训练的3DWorld-Nav导航系统。<br>
◆ 方法核心是把整合多视角观测的负担外移到外部三维世界表示，智能体可自主决定查看何处、移动到哪。<br>
◆ 智能体通过渲染视图中的指点操作控制虚拟视角并选择物理目标点，无需任何导航专用模型训练。<br>
◆ 同一接口在语言引导导航、物体目标导航、序列多目标导航和具身问答四类任务上均取得强结果。<br>
◆ 消融实验表明，重建的三维视图优于仅用相机观测，而智能体主动控制视角探查还能带来额外增益。<br>
◆ 结论指出，智能体如何与累积的空间信息交互，其重要性可与信息如何表示本身相提并论。</td></tr>
<tr><td>2026-12-03</td><td>NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.05398'>论文</a></td><td>论文针对连续室内环境中的视觉语言导航问题，提出NavBrain-VLN系统，通过训练阶段的自进化学习与决策时的可选协同推理相结合来提升导航性能。<br>
◆ 训练采用难度引导的监督学习起步，利用策略执行识别并纠正错误，再以路线感知的在线强化学习重点攻克未解决的物理选择难题。<br>
◆ 系统在多源语料上训练，涵盖HM3D、MP3D、R2R、RxR和ScaleVLN共970,209条指令条件决策样本。<br>
◆ 推理时导航策略默认执行，并可请求冻结的通用VLM验证缓存提案或提供最多三个高层像素目标决策的有界修正。<br>
◆ 在R2R-CE val-unseen上，全景导航策略成功率达79.3%，协同推理提升至82.5%；在RxR-CE上分别为83.8%和87.7%。<br>
◆ 物理机器人测试中，仅用仿真训练、单前视图策略离线板载运行取得30次试验26次成功（86.7%），且未使用通用VLM辅助。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='空间智能'>空间智能</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding<br><a href='http://arxiv.org/pdf/2612.17323'>论文</a> | <a href='https://insait-institute.github.io/EvidenceThinker/'>代码</a></td><td>论文针对视频空间推理中模型仅靠最终答案监督、易利用训练分布偏差而忽视视觉证据的问题，提出“Thinking with Spatial Evidence”框架，通过显式监督任务驱动的3D证据定位与基于该证据的空间推理来学习空间问答。<br>
◆ 将空间问答分解为两阶段：先由视觉语言模型预测逐帧带方向的3D边界框作为任务驱动对象实例，再利用估计的相机位姿对齐融合到统一参考坐标系。<br>
◆ 第二阶段让视觉语言模型同时基于视频和预测的3D证据回答问题，实现证据定位与证据条件下的空间推理共享同一几何证据。<br>
◆ 证据定位采用结构化输出监督与多视角重投影目标相结合，强制跨视角几何一致性。<br>
◆ 问答阶段通过思维链监督将几何计算规则蒸馏进回答模型，并联合视频、问题和边界框生成回答。<br>
◆ 相比仅直接回答的基线，模型在ReVSI上提升13.1分，表明直接监督空间答案背后的3D证据能让模型不仅答对，还能识别并推理空间证据。</td></tr>
<tr><td>2026-12-10</td><td>SOPAN: Turning Scene Understanding into Aerial Object Navigation<br><a href='http://arxiv.org/pdf/2612.16723'>论文</a></td><td>论文针对无人机在陌生环境中根据语言描述寻找并抵达目标物体的空中目标导航问题，提出SOPAN框架，通过有目的性的观察调查将场景理解与导航决策相连接。<br>
◆ 提出证据驱动的搜索假设，将上下文和局部线索转化为带有明确空间支撑和观察目的的调查动作，使无人机在无可靠目标检测时也能进行局部探查。<br>
◆ 设计意图条件化的空间构建方法，把调查动作转化为探索、检查和接近阶段可执行的飞行与观察目标。<br>
◆ 在目标选择之前预先构建搜索目标，使视觉语言模型能够依据预测的观察条件和移动代价比较具体的观察选项。<br>
◆ 使用冻结的视觉语言模型且无需导航策略训练，在UAV-ON数据集上取得45.84%的成功率和32.89%的SPL，大幅超越此前报道的结果。</td></tr>
<tr><td>2026-12-10</td><td>Do VLMs See Space Beyond Their Own Viewpoint?<br><a href='http://arxiv.org/pdf/2612.16701'>论文</a></td><td>论文针对现有视觉语言模型空间推理评测只关注整体物体关系、缺乏以部件为中心和跨视角正确性系统评估的问题，提出受控合成基准ORBIT-3D进行诊断。<br>
◆ 基准通过独立旋转头部与身体、变化相机视角，将空间判断锚定于观察者、物体及其部件（头和身体），覆盖水平与垂直场景中的位置与朝向任务。<br>
◆ 设计可分离视角相关与视角无关关系的测试，系统评估开源、闭源及空间微调模型。<br>
◆ 少数前沿模型能超越自身视角推理，但跨任务表现不均衡、跨视角可靠性不足。<br>
◆ 多数模型在物体及部件空间推理上仅达随机水平，并呈现明显失败模式。<br>
◆ 最佳模型在物体中心任务达人类水平，但部件中心尤其跨视角关系仍落后人类。<br>
◆ 探针实验表明，处理不佳的位置关系仍可从隐藏状态中较大程度解码。</td></tr>
<tr><td>2026-12-10</td><td>Robust 3D Spatial Reasoning under Point-Cloud Degradation: From Diagnosis to Geometry-Anchored Visual Token Restoration<br><a href='http://arxiv.org/pdf/2612.16572'>论文</a></td><td>论文针对真实点云噪声、稀疏和不完整导致3D空间推理失真、而现有3D-LMM仅在干净点云上评估的问题，提出受控退化基准SQA3D-C与免重训适配器GeoAnchor。<br>
◆ 构建SQA3D-C受控退化基准，系统诊断不同点云退化对定位3D问答的影响，发现局部坐标畸变比激进稀疏化更具破坏性，且干净性能强不代表鲁棒性强。<br>
◆ 提出GeoAnchor，一种与查询无关的适配器，在冻结原3D-LMM的前提下修复面向解码器的视觉token，无需重新训练模型。<br>
◆ 在15种退化设置下，GeoAnchor分别恢复21.7%的EM损失和22.4%的EM-R损失，同时保持干净性能。<br>
◆ 无需领域特定调优，在ARKitScenes-SQA和MMVR-SQA上分别获得5.5%和9.6%的相对EM提升，验证对移动设备不精确点云和雷达点云的迁移能力。<br>
◆ 结论确立面向解码器的token证据是提升3D空间推理鲁棒性的更直接干预目标。</td></tr>
<tr><td>2026-12-10</td><td>OmniSG: Omni-modal Scene Graph Parser<br><a href='http://arxiv.org/pdf/2612.16466'>论文</a> | <a href='https://github.com/scene-graph/OmniSG'>代码</a></td><td>OmniSG解决现有场景图解析器仅支持单模态、固定词表且直接生成缺乏实例落地的问题，提出免训练、开放词表的全模态场景图解析方法。<br>
◆ 采用“节点优先”解析流程：先由视觉语言模型发现物体，再用分割模型落地为实例，最后逐对判断关系。<br>
◆ 图像核心可复用于视频和3D场景，通过跨帧、跨视角链接实例，支持图像、视频、3D场景及文本和RGB-D输入。<br>
◆ 因固定词表召回和图文相似度无法评估开放词表输出，采用人工判断每个预测物体和关系。<br>
◆ 在VG150图像、PVSG视频、3DSSG和ScanNet++场景上，端到端正确三元组数量均为最多。<br>
◆ 图像上约为“三元组优先”生成的1.8倍，视频上约为直接生成的6.4倍，代价是关系精确率较低。</td></tr>
<tr><td>2026-12-09</td><td>Adaptive Spatial Reasoning with Evolving Visual Expert Selection<br><a href='http://arxiv.org/pdf/2612.15172'>论文</a></td><td>论文针对现有MLLM空间推理过度依赖单一几何先验、难以适配不同空间任务需求的问题，提出MoVE-MLLM混合视觉专家框架，通过自适应选择与整合互补的预训练表示来增强3D空间理解与推理能力。<br>
◆ 方法上构建了涵盖语义、对象中心、时序、生成和几何五类先验的视觉专家池，突破仅依赖几何信息的局限。<br>
◆ 设计了语言引导的层次化路由器，以演化中的推理状态为条件，跨层动态选择相关专家，并在融合时保持各专家的空间结构。<br>
◆ 实验在3D场景理解与空间推理基准上揭示了不同任务对视觉专家的偏好存在明显差异，验证了自适应专家选择的必要性。<br>
◆ 仅3B参数的模型在3D检测与定位任务上超越了更大的7B几何增强基线，体现了该框架的高效性与优越性。</td></tr>
<tr><td>2026-12-09</td><td>Latent Geometry Compression for Spatially Intelligent Multimodal LLMs<br><a href='http://arxiv.org/pdf/2612.15037'>论文</a></td><td>论文针对多模态大模型空间理解能力弱、现有方案依赖重型3D模型或局部几何监督的问题，提出GeoZip框架，将3D基础模型的隐式几何压缩为少量场景概括token。<br>
◆ 方法上，GeoZip用轻量预测器读取几何token，重建冻结3D教师模型从所有帧提取的跨视角特征，以整体场景级监督替代帧级局部监督。<br>
◆ 训练后教师与预测器均被丢弃，推理时无需3D标注、也无需3D编码器，可直接接入不同MLLM。<br>
◆ 在VSI-Bench上，2B规模的GeoZip已超过同规模同骨干的所有对比方法。<br>
◆ 该模型还能与最高4倍大、且推理时需重型3D编码器的模型持平或竞争，形成一系列先进的空间理解模型。</td></tr>
<tr><td>2026-12-09</td><td>Loom: Leveraging In-situ Smart Speakers for Scalable Neural Floorplan Inference<br><a href='http://arxiv.org/pdf/2612.14390'>论文</a></td><td>本文提出Loom，首个利用室内现有商用智能音箱、无需用户主动干预即可推断房间几何结构的神经楼层平面图推断系统，解决传统方法依赖专用硬件或主动众包扫描、难以普及的问题。<br>
◆ 将布局重建建模为物理引导的条件生成任务，设计代理网络模拟声学传播以约束结构搜索空间，缓解稀疏静止声学信号反演几何边界的高度不适定性。<br>
◆ 机会性地利用移动交互信道作为动态声学观测，无需密集空间采样即可获得多视角空间视差。<br>
◆ 提出无几何依赖的声学校准与多会话推理流程，弥合仿真到现实的差距，并在未见真实房间中逐步精化重建结果。<br>
◆ 在带家具房间中取得0.83的SSIM，验证了方法有效性。<br>
◆ 为普适空间智能提供可扩展、低侵入的楼层平面图推断新路径。</td></tr>
<tr><td>2026-12-09</td><td>Follow the BEEP: Belief over Entities for Embodied Spatial Perception<br><a href='http://arxiv.org/pdf/2612.14252'>论文</a></td><td>论文提出BEEP，一种直接从RGB视图预测场景中实体状态分布的空间模型，解决具身空间感知中部分或完全不可见实体的度量估计问题。<br>
◆ 方法将场景状态建模为对实体的信念分布，根据查询指定物体、房间或相机集合，估计每个匹配实体的位置、尺寸和朝向等度量3D属性分布，即使实体仅部分可见或完全不可见。<br>
◆ 采用冻结的视觉语言模型智能体以该信念分布作为唯一接口进行空间推理和主动探索，分布扩散量化为估计不确定性，指导智能体何处查看及何时停止。<br>
◆ 模型仅用3D标注训练，在被动空间问答、无位姿RGB的3D定位、主动具身问答和目标导航等十三项基准中十二项领先。<br>
◆ 在新提出的BEEP-Bench及ReVSI、Multi3DRefer上分别超越最佳先前方法24.9、8.1和5.5个点。</td></tr>
<tr><td>2026-12-08</td><td>GeoCompass: A Camera-Aware Geometric VLM for Spatial Perception and Reasoning<br><a href='http://arxiv.org/pdf/2612.13697'>论文</a></td><td>GeoCompass针对图像中物体表观位置与尺寸受场景结构和相机配置共同影响的问题，提出将相机几何同时作为输入模态和预测目标的几何视觉语言模型，以视角几何为共同参照统一场景重建与空间关系推理。<br>
◆ 设计专用相机编码器，将提供的相机参数融入多模态表示，相机token通过共享注意力与几何及语义特征交互。<br>
◆ 联合几何与语言学习，把相机估计与深度及三维场景结构耦合，在学习回答空间问题时保留几何监督。<br>
◆ 同一相机接口通过可学习查询支持纯RGB推理，实现仅从图像直接进行场景重建和空间推理。<br>
◆ 实验表明几何感知与空间推理均有提升，所有公开基准结果仅用RGB输入获得。<br>
◆ 在7B以下评估模型中取得最高RE-VSI平均值，在对比方法中取得最高MindCube分数。</td></tr>
<tr><td>2026-12-08</td><td>OASIS: Multi-Modal Oblique-to-Aerial Synthesis via Latent Spatial Priors in VLMs<br><a href='http://arxiv.org/pdf/2612.13200'>论文</a></td><td>本文针对斜视到俯视合成中现有方法难以在大视角变化下保持准确布局、几何和语义一致的问题，提出基于VLM的多模态框架OASIS，从单张斜视图像生成俯视RGB图像、深度图和语义布局。<br>
◆ 提出潜在空间理解模块LSU，将斜视视觉token、语义提示和Plucker视角嵌入整合为统一空间token。<br>
◆ 设计DPT-扩散多模态解码模块DDM，用交叉注意力DPT头保持全局结构和模态对齐，用扩散头恢复细节。<br>
◆ 构建大规模斜视到俯视数据集，含20万对合成与真实城市场景样本及稠密多模态监督。<br>
◆ 实验表明OASIS在视觉保真度、几何精度和语义一致性上优于现有方法。<br>
◆ 多模态输出还能有效提升下游三维重建性能。</td></tr>
<tr><td>2026-12-08</td><td>HS-CVR: Test-Time Scaling with World Models for Spatial Reasoning<br><a href='http://arxiv.org/pdf/2612.13006'>论文</a></td><td>论文针对现有视觉语言模型在空间推理中“该看哪里”和“如何用好生成视角”两大难题，提出HS-CVR测试时扩展框架，结合假设引导的视觉探索与反事实视角精炼。<br>
◆ 提出假设引导相机搜索，主动探索能区分竞争性空间假设的视角，解决视觉探索方向不明的问题。<br>
◆ 设计反事实视角精炼，通过匹配运动与静止相机观测来评估和优化生成视角，提升观测利用效率。<br>
◆ 构建RefS-Bench基准，系统评估真实世界视角变化下的组合式空间推理能力。<br>
◆ 在SAT-Real和RefS-Bench上优于现有方法，同时显著减少问答所需生成视角数量并保持有竞争力的推理延迟。<br>
◆ 代码与基准将公开释放，便于后续研究复现与扩展。</td></tr>
<tr><td>2026-12-08</td><td>PreFlight: Agent Review and Inference-Time Guidance for Frozen Vision-Language-Action Policies<br><a href='http://arxiv.org/pdf/2612.12919'>论文</a></td><td>论文针对冻结VLA策略在操作任务中起始位置与终止时机等局部空间选择影响成功率的问题，提出无需训练的PreFlight接口，将智能体工具化空间推理与冻结VLA动作采样耦合。<br>
◆ 方法上，PreFlight把目标身份、任务阶段和动作索引编码为结构化参考，经策略专属适配器转换为空间代价函数或路径点约束，再执行短动作前缀。<br>
◆ 该架构生成可审计的执行轨迹，显式关联高层空间选择与低层环境指令。<br>
◆ 在三个操作基准的每任务10对协议下，PreFlight（GPT-Astra-Medium）取得RoboTwin 472/500（94.4%）、RoboDojo 283/540（52.4%）、RoboCasa365 240/320（75.0%），与标准基线竞争且失败轮廓互补。<br>
◆ 配对比较显示单轮聚合差异在基线随机性范围内；对16个原生失败状态的诊断中，冻结策略重采样六次在10个状态恢复成功，事后最优六次 oracle 率为62.5%。<br>
◆ 结论表明显式空间先验可在不重训练下引导冻结控制器，并指出推理时干预选择是未来测试时扩展的主要瓶颈。</td></tr>
<tr><td>2026-12-08</td><td>Journey Dataset: Connecting Scenes and Motion Along a 400km Walk<br><a href='http://arxiv.org/pdf/2612.12714'>论文</a></td><td>论文针对现有数据集难以同时满足场景与运动多样性、大规模时空覆盖及视图-运动-场景时空对齐的问题，通过低成本轻量级采集装备在多种城市与自然环境中进行400公里徒步探索，构建了Journey数据集。<br>
◆ 采集了103小时自我中心视频、3.7万张高分辨率全景图和430公里GPS轨迹，覆盖单一多样路线的公路与非公路区域。<br>
◆ 设计处理流程，通过时间同步与空间配准对齐多传感器数据流。<br>
◆ 在世界模型应用中，支持在真实地点和长未见轨迹上进行视频生成。<br>
◆ SLAM评估揭示了长时序与地形相关的性能差异。<br>
◆ 地理定位评估暴露道路与城市偏差，使用Journey训练可降低该偏差。</td></tr>
<tr><td>2026-12-07</td><td>PhysQuant: A Study of Quantitative Physical Understanding, Control, and Planning in Vision-Language-Action Models<br><a href='http://arxiv.org/pdf/2612.11964'>论文</a></td><td>论文针对现有视觉-语言-动作模型缺乏定量物理理解能力、现有基准仅关注语义与相对空间理解的问题，提出PhysQuant大规模数据集与基准，用于评测机器人在度量单位下的物理感知、控制与规划能力。<br>
◆ 构建含5万条演示轨迹、覆盖空间理解、空间控制与长时程规划九类任务的大规模数据集，采用参数化物体生成、受控域随机化与碰撞感知运动规划的自主数据采集流程，实现可扩展且多样的定量操作任务。<br>
◆ 评测七个代表性VLA模型，最强模型总体成功率仅3.6%，揭示当前模型在定量物理接地上的严重不足。<br>
◆ 分析表明环境多样性显著降低模型性能，而显式引入三维空间与物理信息能显著提升任务成功率。<br>
◆ 该基准为开发更精确可靠的机器人智能体提供了数据基础与评测方向。</td></tr>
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
> 更新于: 2026.12.11
