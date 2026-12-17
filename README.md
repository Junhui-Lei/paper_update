![计算机视觉论文速递 · arXiv Daily](./docs/banner.svg)

更新于 2026.12.17 · [全部分组](./docs/archive.md) · [离线网页版](./docs/index.html) · [使用说明](./docs/README.md#浏览论文)

| 论文分组 | 本页速览 | 完整收录 |
| --- | ---: | ---: |
| SLAM | [15 篇](#slam) | [查看全部 238 篇](./docs/topics/slam.md) |
| 几何退化与可观测性 | [15 篇](#几何退化与可观测性) | [查看全部 633 篇](./docs/topics/几何退化与可观测性.md) |
| 滤波一致性与过度自信 | [15 篇](#滤波一致性与过度自信) | [查看全部 20 篇](./docs/topics/滤波一致性与过度自信.md) |
| 气压辅助导航与高度估计 | [15 篇](#气压辅助导航与高度估计) | [查看全部 35 篇](./docs/topics/气压辅助导航与高度估计.md) |
| VLN | [15 篇](#vln) | [查看全部 503 篇](./docs/topics/vln.md) |
| 空间智能 | [15 篇](#空间智能) | [查看全部 1638 篇](./docs/topics/空间智能.md) |

<details>
<summary><strong>展开全部摘要</strong> · 本页 90 篇</summary>

<p><strong>SLAM</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><p>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24759">FROG: A Field Report on Odometer &amp; Gyroscope Odometry for Automotive Applications</a><p>本文针对轮式里程计长期被视为不准确不可靠的问题，提出并系统评估了仅用单个编码器与三轴陀螺仪融合的OG里程计方法。<br>
◆ 利用超过1000公里实车数据验证，经简单标定后OG里程计平均相对平移误差仅0.39%，以极低计算成本超越多种先进激光雷达（惯性）里程计框架。<br>
◆ 标定结果跨环境、跨年份保持有效，低成本MEMS陀螺仪仅在停车时估计零偏即可接近高端陀螺仪精度。<br>
◆ 将OG里程计集成到两套激光雷达定位流程中，可替代激光雷达里程计完成定位与建图，保持厘米级精度。<br>
◆ 通过雪地漂移故意破坏无滑移假设，发现打滑严重降低里程计精度，但高频地图配准且不将里程计作为强先验时定位仍准确。<br>
◆ 进一步提出融合编码器与加速度计的OGA里程计，采用鲁棒损失的轻量滑窗估计器，显著改善打滑条件下的里程计性能。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22667">TTRG-Planner: A Robust Multi-Story Global Path Planner</a> · <a href="https://eth-pbl.github.io/TTRG-Planner/">代码</a><p>本文针对多楼层大规模环境中现有规划器无法直接处理原始机载SLAM点云、需人工清理的问题，提出结合点云断层扫描与鲁棒采样框架的TTRG-Planner。<br>
◆ 核心方法是通过自动将点云切分为高程层并用通行风险图连接各层，实现跨多楼层的直接全局规划。<br>
◆ 方法创新在于无需手动清理点云即可在原始机载SLAM点云上直接规划，满足危险区域自主作业需求。<br>
◆ 仿真验证表明，无噪声环境下成功率≥97%，与最佳基线持平。<br>
◆ 关键优势是在含噪点云中成功率仍保持&gt;70%，而现有方法完全失效。<br>
◆ 真实世界实验验证了仅用机载LiDAR、深度相机和IMU构建的点云即可完成多楼层规划与执行。</p></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2612.20116">Cone-LIO: Cone Casting for Dynamic Point Removal in LiDAR-Inertial Odometry in Urban Environments</a> · <a href="https://github.com/hku-mars/Cone-LIO">代码</a><p>本文针对动态城市环境中传统LiDAR-惯性里程计依赖静态环境假设而失效的问题，提出Cone-LIO，通过在位姿估计前检测并移除动态点来提升系统鲁棒性。<br>
◆ 核心思想：若某体素曾被观测为自由空间而当前点落入其中，则判定该点为动态点，体素自由状态由激光束穿透判定。<br>
◆ 创新点一：利用激光束发散角等物理特性提出Cone Casting，以光束圆锥替代射线投射识别更多自由体素，从而检出并删除更多动态点。<br>
◆ 创新点二：提出Splatting-Casting-Splatting方法实现实时Cone Casting，先将椭圆命中投影至虚拟像面获得圆锥足迹，再投射射线标记粗体素并细化投影，足迹内且位于命中点前方的体素判为自由。<br>
◆ 创新点三：提出Cone Inflation膨胀激光命中区域，结合圆锥几何与体素地图信息保护静态点不被误删。<br>
◆ 实验在三个城市数据集、四种激光雷达上验证，Cone-LIO在实时运行的同时精度位居对比LIO方法前列，代码将开源。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2603.15471">On the Derivation of Tightly-Coupled LiDAR-Inertial Odometry with VoxelMap</a><p>本文针对紧耦合激光雷达惯性里程计缺乏清晰统一数学推导的问题，在迭代误差状态卡尔曼滤波框架下采用VoxelMap表示给出了简洁完整的数学形式化。<br>
◆ 论文不提出新算法，而是提供自包含的推导，统一了几何建模与概率状态估计的表述。<br>
◆ 采用一致的符号体系和显式公式，使系统架构与估计原理的数学关系更加清晰透明。<br>
◆ 推导在迭代误差状态卡尔曼滤波框架内完成，明确了VoxelMap表示下紧耦合融合的数学结构。<br>
◆ 文档定位为技术参考与入门材料，帮助读者建立对该系统架构和估计原理的基础理解。</p></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2611.35334">MVSim-SLAM-Bench: A Simulated LiDAR, Visual and Inertial Benchmark with Exact Trajectory and Map Ground Truth</a> · <a href="https://github.com/MOLAorg/mvsim_lio_benchmark">代码</a><p>本文针对真实世界LiDAR惯性里程计基准中参考轨迹本身也是估计值、厘米级误差无法归因的问题，提出MVSim-SLAM-Bench仿真基准，其真值由构造保证精确：轨迹即仿真器输入，地图即传感器观测到的几何。<br>
◆ 构建15个室内外场景、30条轨迹（20.1 km）、5种载体，提供逐点时间戳与语义标签的射线追踪旋转LiDAR、200 Hz运动一致IMU，并成对给出全局/滚动快门、三种LiDAR模型和三级噪声（含真实误差模型）变体。<br>
◆ 额外加入双目、鱼眼相机及依天空可见度变化的RTK与单点GNSS接收机，LiDAR与IMU数据保持一致。<br>
◆ 评测8种纯LiDAR与LIO、5种VIO和2种LVIO配置；真实误差模型使三种LIO的APE增大约三分之一但排名变化不大，去畸变可吸收大部分滚动快门影响。<br>
◆ 多数LIO失败集中在开阔场地和隧道，且依赖随机抽样，此时最佳双目VIO（其他场景精度低数倍）反而更优；LVIO能恢复慢速隧道运行但无法应对开阔场地。<br>
◆ 数据与工具已在GitHub开源。</p></td></tr>
<tr><td>2026.12.05</td><td><a href="https://arxiv.org/pdf/2612.08793">LIVIO: A High-Precision Lidar-Visual-Inertial Odometry via Filtering and Optimization</a><p>本文提出LIVIO——一种融合滤波与优化的激光-视觉-惯性状态估计系统，以解决高精度鲁棒定位问题，由基于迭代误差状态卡尔曼滤波的激光惯性子系统（LIS）和基于非线性优化的视觉惯性子系统（VIS）组成。<br>
◆ LIS预测阶段采用中点积分方法获取离散状态并传播协方差，显著提升位姿估计精度；更新阶段结合正态分布变换配准与子地图实现高效地图匹配，降低耗时。<br>
◆ VIS将LIS里程计作为先验约束融入因子图，提升定位精度。<br>
◆ 提出新颖的特征速度因子，在相机坐标系3D速度与归一化平面投影2D速度之间建立几何约束，通过物理运动一致性有效抑制定位漂移。<br>
◆ 在公开及自采数据集上验证，所有数据集相对位姿误差低于0.253米、耗时低于60毫秒，几乎全部评估场景中优于现有先进定位系统。<br>
◆ 实验表明LIVIO具有高精度、鲁棒、实时性强和高度适用性的特点。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05393">UC-SLAM: A Multimodal SLAM Framework Integrating 4-D Millimeter-Wave Radar and LiDAR for Adverse Weather and Complex Road Conditions</a><p>本文针对复合恶劣天气、低光照与路面冲击共同导致几何、视觉和惯性测量退化的问题，提出环境自适应多传感器SLAM系统UC-SLAM，通过三项协同的雷达—激光雷达可靠性机制提升定位与建图鲁棒性。<br>
◆ 提出统一除雪策略USP，赋予距离一致的静态雷达支持对多普勒运动剔除和自由空间/孤立点剔除的一票否决优先权，再用帧级防护机制调控生成的点集。<br>
◆ 提出残差-only雷达平面细化RAPR，将雷达支持与激光雷达平面法向融合用于位姿残差评估，同时在持久地图中保留激光雷达导出的平面参数。<br>
◆ 提出天气自适应雷达加权WARW，依据静态回波比例推导自质量因子来缩放雷达残差，当静态支持不足时将雷达影响降至数值下限。<br>
◆ 利用视觉语言模型VLM从RGB图像中选择场景相关的传感器配置，实现环境自适应。<br>
◆ 在14个DIDLM序列和6个NTU4DRadLM常规场景序列上评估，DIDLM上平均平移ATE RMSE为7.86米，优于Fast-LiVO2的9.32米，且雨天场景建图更清晰。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2611.40722">FAST-LIVO-RS:Rolling-Shutter Aware LiDAR-Inertial-Visual Odometry</a><p>本文针对卷帘快门图像在全局快门假设下处理时产生的行相关几何不一致问题，提出FAST-LIVO-RS——一种感知卷帘快门的直接法激光惯性视觉里程计系统，通过行时间建模提升快速运动下的鲁棒性与优化质量。<br>
◆ 提出自适应状态增广机制，在顺序误差状态迭代卡尔曼滤波的IMU传播过程中，依据估计的角加速度和线加速度动态插入克隆状态，构建运动自适应的分段线性轨迹近似以刻画帧内运动。<br>
◆ 设计行一致直接视觉更新，通过固定点行时间投影与雅可比分配至克隆段端点，确保每个光度残差在正确的行对应相机位姿处线性化。<br>
◆ 提出卷帘快门一致的视觉地图管理，使面片维护与参考帧更新遵循行相关卷帘几何，而非单一末端位姿假设。<br>
◆ 在自采卷帘快门数据集和四个GrandTour任务上评估，并与同步卷帘/全局快门相机对比及进行三维重建。<br>
◆ 实验表明行时间建模提升了卷帘序列上的鲁棒性，定位与重建质量与使用同步全局快门相机的FAST-LIVO2相当。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.40511">DALIO: Degeneracy-Aware, Efficient LiDAR-Inertial Odometry with Adaptive Multi-Resolution Mapping</a><p>本文针对现有LiDAR-惯性里程计在不同环境中计算冗余大、退化场景下稳定性不足的问题，提出DALIO框架，以“按需计算”理念实现鲁棒且高效的定位。<br>
◆ 提出退化感知的批量选择模块，根据环境约束的实时评估动态调整扫描配准所用点数，在保证精度的同时降低计算量。<br>
◆ 设计退化抑制方法，过滤约束较弱方向上的测量影响，防止退化模式下的噪声污染状态更新，提升估计稳定性。<br>
◆ 采用MultiMap自适应多分辨率建图策略，保留关键原始点数据并选择性细化地图分辨率，有效降低内存占用，兼顾大尺度与小尺度场景的定位精度。<br>
◆ 在公开数据集、多种无人机平台及资源受限嵌入式系统上验证，定位精度与FAST-LIO2相当，运行时间最多降低68%，并在多种硬件上保持实时性能。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41363">LP-LIL: Tightly-Coupled LiDAR-Inertial Localization on Prior Maps with Landmark-Pair Global Relocalization</a><p>本文针对无初始位姿时先验地图全局定位慢且不可靠、离开地图区域后漂移导致无法恢复地图约束的问题，提出紧耦合激光惯性定位系统LP-LIL。<br>
◆ 采用迭代误差状态卡尔曼滤波紧耦合融合IMU与扫描匹配测量，实现高精度局部定位。<br>
◆ 当先验地图约束不足时切换为激光惯性里程计，重新进入地图区域后通过地标对全局重定位恢复地图约束。<br>
◆ 地标对重定位器结合地标对相对几何与各地标关联多平面法向量，降低匹配歧义。<br>
◆ 在六个完整建图序列上达到厘米级精度，位置RMSE较松耦合方法降低40.5%。<br>
◆ 在含13次离开建图区域的六个序列中均成功恢复先验地图约束；全局重定位成功率由67.9%提升至95.5%，且存储与处理开销更低。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.40248">Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking</a><p>论文针对人形机器人全身运动跟踪器缺乏开放、可复现与实机验证的问题，提出并开源了面向Unitree G1的Holosoma-Tracker训练与部署方案。<br>
◆ 开放性：仅使用五个公开数据集约850小时运动数据训练，并公开代码、检查点与评估协议。<br>
◆ 可复现性：采用单一固定协议，在相同条件下统一评估自研跟踪器与九个已发布基线。<br>
◆ 可部署性：在真实机器人上完成动捕与跨操作员、跨任务遥操作实验验证。<br>
◆ 局部版本Holosoma-Local支持高吞吐遥操作，测试任务成功率高；全局版本Holosoma-Global额外利用机器人世界位姿，实机上将以动捕和激光惯性里程计下的根漂移分别降低约十倍和五倍。<br>
◆ 训练配方具有通用性，除PPO外还可用离策略FastSAC和基于世界模型的SuperMimic训练跟踪器。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.13528">GEMOR-GS: Global Extrinsic-calibration-refined Mapping and Online Relocalization for 3D Gaussian-Splatting SLAM</a><p>本文提出GEMOR-GS，面向LiDAR-惯性-视觉SLAM构建几何准确、全局精炼且可重入的3D高斯泼溅地图。<br>
◆ 先利用专用标定段离线估计LiDAR-相机外参，并在后续在线与离线流程中复用，以提升建图几何一致性。<br>
◆ 在标定几何下，以门控可微渲染和LiDAR投影联合目标交替优化关键帧位姿与高斯参数。<br>
◆ 最终解除在线约束，从精炼后的关键帧结构重建全局地图，实现全局一致的3DGS表达。<br>
◆ 跟踪丢失后，通过XFeat旁路地图、RANSAC-PnP粗定位和高斯RGB-D warp精化，实现基于3DGS地图的在线重定位。<br>
实验表明离线重建较在线地图提升14.3至19.9 dB，PSNR较Gaussian-LIC2约提升9 dB，重定位成功率达86至100%，验证了其几何精度、外观保真和可重入性。</p></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2512.01753">AgriLiRa4D: A Multi-Sensor UAV Dataset for Robust SLAM in Challenging Agricultural Fields</a> · <a href="https://zhan994.github.io/AgriLiRa4D">代码</a><p>本文针对农业无人机多传感器SLAM研究缺乏真实多模态数据集的问题，提出了AgriLiRa4D多模态无人机数据集。<br>
◆ 数据集覆盖平地、丘陵、梯田三类农田及边界与覆盖两种作业模式，构成六组飞行序列。<br>
◆ 提供FINS-RTK高精度真值轨迹，并同步采集3D激光雷达、4D雷达和IMU数据，附完整内外参标定。<br>
◆ 支持低纹理作物、重复纹理、动态植被等真实农业挑战下的SLAM鲁棒性评估。<br>
◆ 基准测试了四种先进多传感器SLAM算法在多种传感器组合下的表现，揭示了序列难度及融合互补传感模态的挑战。<br>
◆ 填补了农业SLAM数据集空白，为农业无人机自主导航研究提供重要基准。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30166">Toward Open Room-Scale Scanning with Consumer LiDAR via Depth-Inertial Odometry</a><p>论文针对消费级LiDAR室内扫描依赖ARKit黑箱、无法追溯误差来源的问题，提出开源可检查的深度-惯性里程计方案Mobile-LIO。<br>
◆ 方法上完全不用ARKit位姿，仅凭手机深度与惯性数据实现室内尺度扫描，各阶段均可检查。<br>
◆ 在七个ScanNet++ iPhone录制上全部完成，与ARKit参考偏差0.2–2.0米，而六个开源LiDAR-惯性估计器42次运行中41次偏差至少4.46米。<br>
◆ iPhone 15 Pro Max上修正版在15次回放中14次跟上传感器，数据集结果基于修正前的估计器。<br>
◆ 与激光扫描网格对比，3米内记录深度中位偏差1–5厘米，ARKit位姿融合地图中位偏差1.8–2.3厘米，Mobile-LIO为8–17厘米。<br>
◆ 借助开源可检查性定位误差来源：最大误差场景中无噪声渲染深度将偏差从1.97米降至0.04米，说明记录深度误差（5–7米处达20–54厘米）与估计器共同作用。<br>
◆ 结论是设备端开放室内扫描可行，但精度尚不及ARKit位姿地图，后者也仅勉强达到USIBD最粗精度等级LOA10。</p></td></tr>
</tbody>
</table>

<p><strong>几何退化与可观测性</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26194">InfraGen: Metric-Anchored and Morphology-Consistent Generative 3D Reconstruction of Roadside Infrastructure from Sparse Street-view Images</a><p>针对稀疏街景图像下路侧基础设施重建几何不完整、单视图生成模型尺度缺失与形态不一致的问题，提出无需重训练生成模型和LiDAR输入的测试时优化框架InfraGen，将生成式形状补全与几何约束相结合。<br>
◆ 选取可靠主视图用于SAM3D-Objects初始化，并通过可微多视图渲染对齐生成对象。<br>
◆ 设计视图空间投影对齐与度量空间空间锚定两个互补目标，实现尺度锚定。<br>
◆ 采用共识驱动骨架统一与逐实例多视图一致性验证，将可靠样本结构迁移至形态相似实例。<br>
◆ 在WHU-Infra3D上海、武汉、南京子集（10类2846个对象）上，整体micro平均Chamfer距离由0.1113 m降至0.0767 m，macro由0.1382 m降至0.0729 m。<br>
◆ 重建成功率（CD&lt;0.5 m）由83.59%提升至96.49%，SR@0.1 m由51.65%提升至79.13%，且比已知位姿COLMAP快20.2倍。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><p>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.25570">A Benchmark of Knowing Unknown Things in Multi-Modal Sensor Streams</a><p>针对自动驾驶感知系统难以识别训练分布外目标的问题，本文提出KnUT基准，基于货运自行车多模态传感器采集的动态驾驶场景，统一评估跨模态OoD感知与跟踪能力。<br>
◆ 构建了同步的相机与激光雷达序列数据集，OoD实例在时间与模态间保持一致可识别，突破传统单模态独立帧评估的局限。<br>
◆ 设计三项互补任务：图像像素级OoD检测、点云逐点OoD检测以及OoD实例的时序跟踪，覆盖静态帧与对齐序列。<br>
◆ 数据采集自真实交通流，OoD目标常被其他道路使用者遮挡且处于远距离，更贴近实际安全关键场景。<br>
◆ 公开标注验证集与完整评估代码，测试集标注保密以支持公平基准评测，并对现有OoD方法进行复现给出参考结果。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.25446">ISACMoE: Modality-Specific Expert Adaptation with CSI-Anchored Selective Fusion for Multimodal Wireless Inference</a><p>论文针对车联网与自主机器人中异构预训练通信与感知编码器表征难以融合的问题，提出ISACMoE多模态架构，通过紧凑可训练接口整合冻结的雷达、LiDAR与CSI模型。<br>
◆ 核心创新是将模态特定适配与通信导向融合分离，各模态先经专用残差专家适配再交互。<br>
◆ 以CSI作为参考锚点，选择性检索并融入感知证据，形成统一的通信表征用于信道估计、方向扇区预测和角度推断。<br>
◆ 在Multimodal-Wireless仿真数据集上，该接口在分布内信道与方向扇区推断上优于共享适配方案，含LiDAR配置收益最明显。<br>
◆ 冻结表征探针实验进一步验证了其在角度估计任务上的有效性。<br>
◆ 为复用预训练感知与无线模型实现环境辅助波束管理和信道推断提供了可行基础。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24207">DRUM: Dense Reliability Utilization Module for Robust Autonomous Driving Perception</a> · <a href="https://bellissimo-ai.github.io/DRUM-page/">代码</a><p>论文针对现有BEV融合方法忽视各传感器区域可靠性差异、难以应对遮挡与恶劣天气等退化的问题，提出可靠性感知的DRUM融合框架。<br>
◆ 核心创新是学习空间变化的门控信号，依据相机与LiDAR特征在场景各处的信息量动态调制各模态，而非采用固定融合规则。<br>
◆ 该门控能响应局部传感器退化，增强信息丰富区域并抑制退化观测，使融合表示自适应局部传感器质量。<br>
◆ 在aiMotive上于多样场景、受控极端情况和长距离检测中取得最先进性能。<br>
◆ 在nuScenes上具备竞争力的精度并保持高效融合模块开销，受控退化实验表明门控能选择性响应退化模态。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.21749">Finite-Patch CVO for Sampling-Aware Local Point Cloud Registration</a><p>针对不同视角采样位置与密度差异削弱匹配核响应的问题，论文提出有限面片CVO方法，将每个观测表示为具有局部约束可调代表点的有限面片，使匹配核能通过几何相关位移适应采样偏移。<br>
◆ 方法核心是将观测建模为有限面片，其位移代价将法向容差与切向采样变化解耦，并通过邻域约束引导代表点位移，降低采样不均衡对位姿估计的影响。<br>
◆ 这些代价定义匹配核，并在归一化双向目标中聚合，以平衡两帧扫描间不对称的支持度。<br>
◆ 采用基于位移的信赖域求解器优化该目标，随支持变化控制位姿更新。<br>
◆ 在五个基准上验证，KITTI平均平移误差比第二名低20.6%，ETH3D平均绝对位姿误差低70.5%，且对重采样和区域密度变化更不敏感。<br>
◆ 消融实验中求解器平均目标评估次数比高斯-牛顿减少38.2%，KITTI 04计时扫描中位姿优化速度显著快于二阶G-CVO。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.17126">JoLI: Boosting Driving World Models with LiDAR Supervision</a> · <a href="https://github.com/stephecw/JoLI">代码</a><p>论文针对驾驶世界模型仅依赖图像几何监督、忽视360度LiDAR精确测量的不足，提出JoLI——首个联合生成RGB视频与LiDAR距离图像的开源驾驶世界模型。<br>
◆ 采用双流架构与基于射线的跨模态注意力，利用LiDAR测量提升视频生成，且推理时无需LiDAR输入。<br>
◆ 提出轨迹对齐的AdaLN与基于raxel的条件化，实现空间显式的运动引导。<br>
◆ 设计射线局部坐标系，实现跨模态几何对齐。<br>
◆ 在nuScenes上取得SOTA视频质量与轨迹 adherence，FVD为59，平均ADE较最强基线降低43%。<br>
◆ 在多个驾驶数据集上展现强零样本泛化能力，并具备有竞争力的LiDAR生成性能。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20893">SynHMR: Synergistic Joint-Mesh Modeling for LiDAR-based Human Mesh Reconstruction</a> · <a href="https://github.com/ShiRui1208/SynHMR">代码</a><p>针对LiDAR点云稀疏导致人体网格重建细节丢失、以及传统解耦流程误差传播的问题，本文提出协同关节-网格建模框架SynHMR，实现关节与网格的联合优化。<br>
◆ 将骨骼关节和网格顶点同时初始化为带位置信息的查询，进行协同优化，打破先估关节再建网格的解耦范式。<br>
◆ 设计几何感知Transformer，利用点云特征在关节与顶点查询之间施加注意力机制，通过双向信息交换实现迭代细化。<br>
◆ 提出噪声增强学习策略，在训练中注入扰动关节查询，降低噪声影响并促进关节与网格的双向关联。<br>
◆ 在LiDARHuman26M、SLOPER4D和Human-M3三个数据集上均取得LiDAR人体网格重建的当前最优性能。<br>
◆ 核心创新在于充分利用骨架对网格的拓扑引导与网格对骨架的空间约束，实现二者的协同建模与相互增强。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20769">Learning Contact-Guided Blind Navigation for Humanoid Robots</a><p>本文针对在黑暗、烟雾及透明反光物体等场景下传统外部感知不可靠的问题，提出接触引导的人形机器人盲导航问题，并给出分层师生框架训练基于运动控制器的导航策略。<br>
◆ 训练阶段采用接触门控教师策略，仅在机器人触碰障碍物后才观测该障碍几何信息，同时由特权评论家访问完整障碍地图。<br>
◆ 通过动作监督与潜在表征对齐，将教师策略蒸馏为仅依赖双路二进制手部接触信号的循环学生策略，并进一步进行学生单智能体强化学习。<br>
◆ 仿真中在三种障碍场景下取得92.5%的平均导航成功率，在交互安全性和完成效率上整体优于基线方法。<br>
◆ 在Unitree G1人形机器人上开展真实实验，验证了无需外部障碍测量的接触触发避障与目标恢复能力。</p></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2612.20116">Cone-LIO: Cone Casting for Dynamic Point Removal in LiDAR-Inertial Odometry in Urban Environments</a> · <a href="https://github.com/hku-mars/Cone-LIO">代码</a><p>本文针对动态城市环境中传统LiDAR-惯性里程计依赖静态环境假设而失效的问题，提出Cone-LIO，通过在位姿估计前检测并移除动态点来提升系统鲁棒性。<br>
◆ 核心思想：若某体素曾被观测为自由空间而当前点落入其中，则判定该点为动态点，体素自由状态由激光束穿透判定。<br>
◆ 创新点一：利用激光束发散角等物理特性提出Cone Casting，以光束圆锥替代射线投射识别更多自由体素，从而检出并删除更多动态点。<br>
◆ 创新点二：提出Splatting-Casting-Splatting方法实现实时Cone Casting，先将椭圆命中投影至虚拟像面获得圆锥足迹，再投射射线标记粗体素并细化投影，足迹内且位于命中点前方的体素判为自由。<br>
◆ 创新点三：提出Cone Inflation膨胀激光命中区域，结合圆锥几何与体素地图信息保护静态点不被误删。<br>
◆ 实验在三个城市数据集、四种激光雷达上验证，Cone-LIO在实时运行的同时精度位居对比LIO方法前列，代码将开源。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18174">ZETA-NAV: Zero-Shot Traversability-Aware Navigation for Uncertain Off-Road Environments</a><p>本文针对越野环境中地形多变和未知障碍导致可通行性估计困难的问题，提出零样本可通行性感知导航框架ZETA-NAV，将视觉语言模型与开放词汇语义分割相结合，无需领域特定训练即可估计地形可通行性。<br>
◆ 方法上，利用VLM识别地形类别与可通行性先验，通过开放词汇分割进行空间定位，并与LiDAR观测融合构建导航代价地图。<br>
◆ 引入不确定性驱动的反馈机制，监测规划路径并在检测到不确定区域时重新查询VLM，同时导航过程中动态更新地形词汇表以纳入新识别的类别。<br>
◆ 在六个越野仿真环境中与五个基线方法对比，每种方法150次试验，实现100%成功率、零碰撞，每次运行仅需0.95次VLM重查询，相比固定间隔查询减少90.2%。<br>
◆ 消融实验表明分割质量、VLM预测一致性和历史地形先验的保留均影响导航性能。<br>
◆ 真实世界实验进一步验证了仅使用车载RGB相机和LiDAR即可实现无碰撞导航。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.17894">RigSplat: Joint Scene and Rig Refinement for Multi-Sensor Driving Simulation</a><p>RigSplat针对公开驾驶数据集中位姿误差导致多传感器重建质量下降的问题，提出一种在传感器支架层面联合优化场景、支架运动及相机与激光雷达安装参数的动态高斯模拟器。<br>
◆ 核心方法是将位姿误差建模为支架级共享运动与传感器安装参数，联合细化场景、支架轨迹和相机/激光雷达外参。<br>
◆ 在PandaSet、Argoverse 2和nuScenes上取得最优的留出相机重建效果，激光雷达保真度也具有竞争力。<br>
◆ 支架细化具有泛化性，集成到SplatAD后在三数据集上均提升留出PSNR。<br>
◆ 下游感知实验中，预训练激光雷达检测器在RigSplat渲染上的nuScenes检测分数比SplatAD高2.2至9.3分，无需微调。<br>
◆ 固定相机-激光雷达重建与支架后学习雷达模型，实现相机、激光雷达和雷达统一渲染，雷达检测F1与NeuRadar相当，是首个覆盖三大主要传感器模态的高斯泼溅驾驶模拟器。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.38817">Subterra: An Open-Source Validated Benchmark for GNSS-Denied Tunnel Navigation</a><p>本文提出Subterra，一个面向GNSS拒止隧道导航的开源、经真实数据验证的基准环境，核心贡献在于让基准难度继承真实隧道几何而非人工设计。<br>
◆ 基于GEODE真实LiDAR重建351米扫掠隧道，并发布为MuJoCo环境与Gymnasium兼容POMDP接口。<br>
◆ 集成带噪平面LiDAR、漂移里程计和Unitree B2四足机器人，形成可学习的退化观测导航任务。<br>
◆ 提供可复现的18类199项指标评测套件，重建全局保真度达97.1%，合成LiDAR表面对真实参考误差仅2.46厘米。<br>
◆ 用PPO端到端训练在五个随机种子上取得90.02%±0.01%平均滚动覆盖率，验证基准虽难但可学习。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.36684">Latent Safety Filtering for Humanoid Locomotion Using Hamilton-Jacobi Reachability</a><p>本文针对人形机器人学习型运动控制器缺乏导航安全保障的问题，提出基于Hamilton-Jacobi可达性的学习式安全滤波框架，将视觉观测、LiDAR点云和标称速度指令映射为安全速度指令。<br>
◆ 滤波器采用actor-critic算法训练，actor估计最安全策略，critic评估不同状态下该策略的安全性。<br>
◆ 系统评估了纯视觉、纯LiDAR和多模态三种安全滤波器，均能提升导航安全性。<br>
◆ LiDAR-视觉多模态滤波器表现最佳，取得最高导航成功率、最低碰撞率和最大最小障碍距离，体现互补传感模态的优势。<br>
◆ 通过在真实演示轨迹上微调，框架成功部署于Unitree G1人形机器人，验证了学习式安全滤波与多模态感知用于更安全人形运动的潜力。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2609.26325">Leveraging Vision-Based Point Cloud Map Priors for Camera-Based 3D Object Detection and Online Vectorized HD Mapping</a><p>本文针对相机3D检测与在线矢量高精地图依赖精确几何、受深度歧义限制的问题，提出用视觉点云先验地图增强感知的框架。<br>
◆ 利用Pi3X从历史相机遍历中构建静态点云先验地图，并为每个点附加DINOv3语义特征，无需LiDAR建图。<br>
◆ 运行时通过全局定位检索局部先验块，经稀疏体素骨干编码后在BEV空间与多视角相机特征融合。<br>
◆ 任务特定的稀疏Transformer头从融合表示中预测3D目标与矢量地图元素。<br>
◆ 在Argoverse 2上，视觉先验将强基线CDS从0.287提升至0.299，矢量建图mAP从0.669提升至0.750。<br>
◆ 消融表明DINOv3语义特征对矢量建图尤为重要，证明视觉几何语义先验可作为长期场景记忆且无需LiDAR。</p></td></tr>
</tbody>
</table>

<p><strong>滤波一致性与过度自信</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06255">Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes</a><p>本文针对3DGS SLAM在弱纹理或几何结构退化场景中相机跟踪不可靠的问题，提出CR-GS SLAM联合跟踪器，通过鲁棒G-ICP残差、地图到帧光度项与匀速运动先验的Gauss-Newton优化估计位姿。<br>
◆ 创新性地指出Hessian仅反映约束强度而非可靠性，残差相关时易过度自信，改用图像分块上的聚类鲁棒三明治估计器校正各信息项，降低相关残差方向上的置信度。<br>
◆ 针对整帧共享误差可能逃逸分块统计的问题，引入配准估计与运动先验之间的新息检验加以处理，使各信息源按估计的方向可靠性贡献约束。<br>
◆ 在TUM RGB-D和OpenLORIS数据集上，结构稀疏与自相似环境中ATE RMSE低于多种先进方法。<br>
◆ 在OpenLORIS走廊场景取得最低误差，较GS-ICP SLAM降低最高69%，较Spectral GS-SLAM降低21%。<br>
◆ 校正后的信息使平均归一化估计误差平方（ANEES）降低约2.3倍，同时在笔记本GPU上以27 FPS运行。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2605.30488">CoMo3R-SLAM: Collaborative Monocular Dense SLAM with Learned 3D Reconstruction Priors for Outdoor Multi-Agent Systems</a><p>论文针对户外多机器人团队在重叠有限、参考系独立且单目尺度不确定条件下难以共享稠密地图的问题，提出CoMo3R-SLAM，将学习式前馈三维重建先验置于多智能体协作核心，实现无需深度传感器和预设内参的协作单目稠密SLAM。<br>
◆ 利用稠密点图锚定跨智能体尺度，并提供足够强的对应关系以几何方式验证智能体间连接。<br>
◆ 各智能体仅凭单路RGB流跟踪并融合自身关键帧，协调器基于先验编码器特征检索跨智能体关键帧，并通过双向稠密点图匹配进行验证。<br>
◆ 以闭式求解同步各智能体独立的相似变换基准，并在统一的多人sim(3)图中优化所有关键帧。<br>
◆ 提出面向几何感知分段的位姿-深度交替优化，使智能体间观测同时约束稠密结构与轨迹。<br>
◆ 在Tanks and Tunnels四个场景中的三个取得最低轨迹误差，在Waymo驾驶序列上精度具竞争力，RTX 3080 Ti上约6-8 FPS。<br>
◆ 通过长时间遍历、独立采集的昼夜视频流及最多四智能体团队实验，进一步验证了系统的工作范围。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23595">F-LIVO: A Feature-Level Geometric Measurement Framework for LiDAR-Inertial-Visual Odometry</a><p>本文针对测量级LIVO需持续附加稠密光度块或外观属性带来的存储、关联与更新开销问题，提出F-LIVO——一种基于滤波的LIVO框架，通过视觉点与LiDAR平面之间的特征级点到面约束耦合视觉惯性子系统与激光惯性子系统。<br>
◆ 为在视觉三角化较弱时保持跨模态耦合，利用LiDAR地图经局部平面拟合与射线-平面求交恢复视觉特征深度。<br>
◆ 在LiDAR更新中，依据局部平面可靠性自适应缩放各点到面残差协方差，减少病态表面上的过度自信更新。<br>
◆ 因依赖稀疏几何特征而非持续稠密光度地图属性，该方法保持紧凑的地图表示。<br>
◆ 在多个公开数据集上取得有竞争力且随序列变化的精度，在退化场景中保持连续估计并具有较低累积端到端漂移。<br>
◆ 在评估资源配置下取得最低的平均与峰值CPU占用、最低峰值RSS和最低RSS增长率，而R2LIVE保持更低的平均RSS。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25900">You Should Be Properly Scoring Your Odometry</a><p>论文指出现有里程计评估用RMSE等点指标忽略协方差的问题，提出以严格适当评分规则连同不确定度一起评分的方法。<br>
◆ 严格适当评分规则同时评估估计值与协方差：无协方差时退化为点指标，有协方差时可诊断协方差不一致性。<br>
◆ 协方差编码估计器置信度并加权各方向误差，避免对高不确定方向的高误差过度惩罚。<br>
◆ 提出单边成对检验，无需真值即可暴露两个估计器中至少一个的过度自信。<br>
◆ 开源框架smfeval实现评分规则与检验，并用于地面LiDAR-惯性里程计平移分量的不确定度质量评估。<br>
◆ 在四个滤波器中均发现过度自信，最差案例报告厘米级确定度却对应公里级误差；溯源发现滤波器给LiDAR量测分配了超过其实际携带的新息信息。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23610">PRIMO: Prior-Informed Odometry from Human-Motion Tracking for Humanoid Robots</a> · <a href="https://github.com/Agibot-Spatial-Intelligence/PRIMO">代码</a><p>论文针对仿真训练的人形机器人本体感知里程计面临训练动作分布受限和仿真到现实迁移不可靠的问题，提出PRIMO方法，通过让机器人在仿真中跟踪多样化的重定向人体动作来生成里程计监督，并结合物理与对称性先验的结构化估计器提升泛化能力。<br>
◆ 数据层面：利用人形机器人跟踪重定向人体动作生成里程计监督，使监督信号与部署策略解耦，拓宽训练动作分布。<br>
◆ 模型层面：提出先验知情估计器，用物理和对称性先验约束速度与旋转预测，并设计粗原始上下文通路保留传感器原始信息以增强仿真到现实泛化。<br>
◆ 在统一真机协议下，PRIMO相较最强外部基线在各域指标比较中平均误差降低31.6%至61.7%。<br>
◆ 在两个运动策略版本间，策略专家模型出现对称交叉失效，而跟踪-运动训练将相反策略仿真平均误差降低86.8%至94.6%。<br>
◆ 在真实动态运动中，跟踪-运动训练相较两部署策略并集训练将平均误差降低69.2%至81.7%；先验知情估计器在仿真与真机中均持续优于无约束版本。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2604.17343">CAR-EnKF: A Covariance-Adaptive and Recalibrated Ensemble Kalman Filter Framework</a> · <a href="https://github.com/Shida-Jiang/CAR-EnKF-A-Covariance-Adaptive-and-Recalibrated-Ensemble-Kalman-Filter-Framework">代码</a><p>本文针对传统集合卡尔曼滤波在非线性量测下易过度自信、协方差膨胀仅能间接补救的问题，提出协方差自适应与重校准的CAR-EnKF框架。<br>
◆ 方法上在集合均值更新后对所选卡尔曼增益的协方差效应进行重校准，并引入由量测非线性驱动的半正定协方差补偿。<br>
◆ 采用归一化新息平方反馈律在线自适应调整补偿幅度，重校准与条件回退机制继承自作者此前的非线性卡尔曼滤波框架。<br>
◆ 为随机EnKF和集合变换卡尔曼滤波ETKF分别发展了协方差匹配实现，并设计了EnKF专用的协方差补偿与基于NIS的自适应策略。<br>
◆ 理论上，所得到的修正在线性量测条件下可退化为传统更新，保证了方法的一致性与兼容性。<br>
◆ 在基于特征的SLAM和Lorenz-96实验中，CAR-EnKF的RMSE低于传统EnKF基线，尤其在低量测噪声条件下优势更明显。</p></td></tr>
<tr><td>2026.08.30</td><td><a href="https://arxiv.org/pdf/2608.29720">VeloBins: Learning Velocity and Its Uncertainty via Bins and Error-Conditioned Gaussian Labels for Aerial Inertial Odometry</a><p>针对航空惯性里程计中速度回归难、不确定性估计需独立解码器且易过置信的问题，VeloBins将速度回归重构为离散速度箱分类任务，从箱分布的期望解码速度、方差解码不确定性。<br>
◆ 方法上取消独立不确定性解码器，直接由分类分布同时获得速度与不确定性，简化训练。<br>
◆ 提出误差条件高斯标签监督不确定性，以真实速度为中心、以速度误差为标准差，实现显式不确定性监督。<br>
◆ 在四个航空数据集（含自由机动飞行、27克纳米四旋翼、超21米每秒无人机竞速）上取得全部最低平均误差。<br>
◆ 相比最强基线，速度、相对轨迹、绝对轨迹误差分别降低3-27%、8-40%、6-53%。<br>
◆ 虽未优化NLL损失，却获得最低NLL和最佳滤波器一致性，验证了不确定性监督的有效性。</p></td></tr>
<tr><td>2026.08.30</td><td><a href="https://arxiv.org/pdf/2608.29514">A Sliding Window Filter on the Galilean Group for Consistent Aided Inertial Navigation with Unknown Measurement Delays</a><p>论文针对辅助惯性导航中辅助传感器测量存在未知恒定延迟的问题，提出在伽利略群上联合估计延迟与导航状态的滑动窗口滤波方法。<br>
◆ 将联合估计问题建立在特殊伽利略群上，为运动与时间均存在不确定性的辅助导航提供自然的状态空间结构。<br>
◆ 分析联合延迟与状态估计的可观测性，发现单个延迟测量下模型存在精确对称性：延迟变化可由导航状态变化补偿而测量不变。<br>
◆ 指出逐条处理测量会使虚假信息沿测量雅可比零空间方向泄漏，导致过度自信和不一致的估计；而融合多个时刻的测量可在轨迹信息足够时消除该方向。<br>
◆ 据此设计滑动窗口滤波器，保留短时导航状态历史并在活动窗口内联合施加延迟辅助校正。<br>
◆ 仿真表明不维持足够窗口的估计器会迅速高度不一致，而即使较短的滑动窗口也能通过提供可观测性所需的时间支撑显著提升一致性。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10623">When Your State Estimator Has Lost The Plot: Detecting Estimator Failures Via Spectral Analysis</a><p>论文针对状态估计器在未建模扰动下失效却缺乏有效自省检测的问题，提出一种与传感器无关的自省方法，通过分析近期速度估计的频域功率分布来评估估计器健康状态。<br>
◆ 方法不依赖特定传感器模态，仅对估计器输出的速度信号做频域分析，计算信号功率、频谱带宽和熵等指标。<br>
◆ 在室外飞行数据上验证，涵盖视觉惯性、激光惯性、雷达惯性三种本质不同的里程计框架。<br>
◆ 实验发现健康与退化估计之间在频谱功率上存在一致差异，可检测出51%至58%的标注失效，精确率为60%至84%。<br>
◆ 结果表明简单的频域分析即可作为轻量级自省工具，补充现有鲁棒性技术，适用于真实机器人部署。<br>
◆ 该工作为状态估计器失效检测开辟了频域分析这一有前景的新方向。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.00145">Iterated Invariant EKF for 3D Landmark-Aided Inertial Navigation</a><p>本文针对三维路标辅助惯性导航中经典SO(3)-EKF存在虚假可观性问题、IEKF测量更新不完全满足状态相容性的不足，首次将迭代不变扩展卡尔曼滤波（IterIEKF）形式化并应用于基于路标的惯性三维定位问题。<br>
◆ 将系统动力学建模为李群上的群仿射系统，并首次把IterIEKF框架完整引入路标辅助惯性三维定位。<br>
◆ 通过迭代测量更新，在低噪声条件下保证估计状态停留在观测状态流形上，并将不确定性限制在其切空间内。<br>
◆ 数值仿真表明，该方法在估计精度和一致性两方面均优于经典SO(3)-EKF、迭代SO(3)-EKF和IEKF。<br>
◆ 结果验证了IterIEKF在抑制虚假可观性、提升滤波器一致性方面的有效性，为路标辅助惯性导航提供了新的实用方案。</p></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2606.19307">Observability and Consistency Analysis for Visual-Inertial Navigation with Anchored Feature Parameterizations</a><p>本文研究采用锚定特征参数化的视觉惯性导航系统（VINS）的可观测性与一致性，通过理论分析与仿真及真实实验验证其性能优势。<br>
◆ 证明锚定路标参数化下VINS的不可观测子空间与路标估计状态无关，无需额外修正即可提升估计器一致性。<br>
◆ 发现不可观测子空间仍依赖导航状态估计，因此需额外的强制一致性技术，并提出两种改进方法。<br>
◆ 仿真结果表明，所有采用锚定特征参数化的估计器相比全局参考系下估计特征的算法一致性更优，尤其在特征初始化较差时优势明显。<br>
◆ 在TUM-VI数据集真实实验中，仅使用锚定特征表示即可达到与采用全局特征表示的一致性改进估计器相当的性能。<br>
◆ 总体表明锚定特征参数化对VINS具有显著益处，能有效改善一致性且无需复杂修正。</p></td></tr>
<tr><td>2026.03.13</td><td><a href="https://arxiv.org/pdf/2603.12904">Consistent and Efficient MSCKF-based LiDAR-Inertial Odometry with Inferred Cluster-to-Plane Constraints for UAVs</a><p>本文针对资源受限无人机上现有LiDAR-惯性里程计存在估计不一致与计算瓶颈的问题，提出一种基于MSCKF的一致且高效的紧耦合LIO框架。<br>
◆ 在MSCKF框架内构建由滑动窗口内平面特征推断出的共面约束，并对滑动窗口共面约束施加零空间投影，消除状态向量对特征参数的直接依赖，从而抑制过度自信、提升一致性。<br>
◆ 引入基于体素的并行数据关联方法，并提出一种新颖的紧凑型簇到平面测量模型，该模型无损降低观测维度并显著加速更新过程。<br>
◆ 大量实验表明该方法在一致性与效率之间取得优于多数SOTA的平衡，在退化场景中鲁棒性更强。<br>
◆ 凭借无地图特性实现最低内存占用，并可在NVIDIA Jetson TX2等资源受限嵌入式平台上实时运行。</p></td></tr>
<tr><td>2026.02.22</td><td><a href="https://arxiv.org/pdf/2602.19173">Distributed and Consistent Multi-Robot Visual-Inertial-Ranging Odometry on Lie Groups</a><p>本文针对GPS拒止环境下多机器人协同定位中VIO累积漂移与UWB锚点需预标定、现有方法多局限于单机的问题，提出分布式协同视觉-惯性-测距里程计框架DC-VIRO，将VIO与UWB测量在多机器人间紧耦合融合。<br>
◆ 将锚点位置显式纳入系统状态，解决锚点标定不确定性，实现分布式场景下的锚点自标定。<br>
◆ 利用机器人间通信共享对同一锚点的观测，为协同估计提供额外几何约束。<br>
◆ 在李群上采用右不变误差表述，保持标准VIO的可观测性，确保估计器一致性。<br>
◆ 多机器人仿真结果表明，该方法显著提升定位精度与鲁棒性，并同时完成锚点自标定。</p></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06380">A Consistency-Improved LiDAR-Inertial Bundle Adjustment</a><p>本文针对基于特征的LiDAR SLAM中因特征参数化与估计协方差不一致而导致估计器不一致的问题，提出一种一致性改进的LiDAR-惯性光束法平差方法。<br>
◆ 提出基于立体投影的平面与边缘特征表示方法，并通过可观测性分析验证其与一致性估计器的兼容性。<br>
◆ 采用最大后验估计框架并结合首次估计雅可比，构建LiDAR-惯性光束法平差，以保持系统准确的估计协方差与可观测性。<br>
◆ 将该光束法平差方法应用于LiDAR-惯性里程计系统中，验证其实际集成效果。</p></td></tr>
<tr><td>2026.01.16</td><td><a href="https://arxiv.org/pdf/2205.01980">EqVIO: An Equivariant Filter for Visual Inertial Odometry</a><p>本文针对视觉惯性里程计中滤波器一致性与线性化误差问题，提出一种新的李群对称性并应用等变滤波器实现VIO估计。<br>
◆ 构建了与VIO参考系不变性兼容的新型李群对称性，从而提升了滤波器的一致性。<br>
◆ 无偏IMU动力学具有群仿射性质，使滤波线性化误差仅依赖偏置估计误差与测量噪声。<br>
◆ 视觉测量对该对称性具有等变性，可应用高阶等变输出近似以降低滤波更新方程中的近似误差。<br>
◆ 由此得到的等变滤波器在状态传播中线性化误差更低、输出近似阶数更高，是一致性估计器。<br>
◆ 在EuRoC和UZH FPV数据集上的实验表明，该方法在速度与精度上均优于其他先进VIO算法。</p></td></tr>
</tbody>
</table>

<p><strong>气压辅助导航与高度估计</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><p>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14306">WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation</a> · <a href="https://github.com/Hyunho111/WOLF">代码</a><p>WOLF针对轮式编码器缺少横滚和俯仰观测、现有方法依赖假设或轨迹推导地形导致垂直漂移的问题，提出一种单目视觉-轮式里程计，将观测到的地面表面引入轮式预积分。<br>
◆ 利用单目度量深度基础模型在每个关键帧获取地面观测。<br>
◆ 将地面观测表示为沿行驶路径的地面法向场，并用其路径导数将SE(2)轮式增量提升为SE(3)。<br>
◆ 在相同前端与估计器的受控对比中，Complex Urban城市子集平均RPEz较最佳替代配置降低18.3%。<br>
◆ 在两个公开数据集上，其平移误差在评估的VIO和VIWO系统中最低，并可实时运行。<br>
◆ 源代码已开源。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2508.03672">Inland-LOAM: Voxel-Based Structural Semantic LiDAR Odometry and Mapping for Inland Waterway Navigation</a><p>针对内河航运中现有海图缺乏实时细节、传统LiDAR SLAM在水域环境易产生垂直漂移且地图缺乏语义的问题，本文提出面向内河航道的LiDAR SLAM框架Inland-LOAM。<br>
◆ 采用改进的特征提取与水面平面约束，有效抑制垂直方向漂移。<br>
◆ 提出基于体素几何分析的新流程，将三维点云转化为结构化二维语义地图，支持桥梁净空等导航参数的实时计算。<br>
◆ 设计自动化模块提取岸线并导出为轻量级、兼容IENC格式的数据。<br>
◆ 在真实数据集上的评测表明，其定位精度优于现有先进方法，生成的语义地图与岸线与实际环境吻合，为自主导航提供可靠态势感知数据。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34549">CADENCE: Sensor-GroundedWorld-Consistent Gaussian SLAM for Collaborative Mobile Reconstruction</a><p>针对异构设备观测退化与跨设备关联不可靠导致共享高斯地图易被污染的问题，论文提出CADENCE协作高斯SLAM系统，将跨设备匹配发现与“是否及如何更新地图”的决策分离。<br>
◆ 设计传感器锚定的区域记忆，综合外观、相对位姿、重力、气压高度与观测质量对候选同伴区域排序，在未训练房屋上AUROC达0.95至0.97，优于外观检索。<br>
◆ 采用确定性几何验证与可选物理检查决定匹配是否接受，将错误关联率控制在0.5%以下。<br>
◆ 匹配接受后，用基于不同线索的独立置信度分别控制其对位姿约束、几何、外观和记忆的贡献，使颜色不可靠时深度仍可有效利用，八种退化下平均PSNR损失由2.66dB降至1.05dB。<br>
◆ 本地跟踪与建图、验证、网络模块相互隔离，提升系统鲁棒性。<br>
◆ 在十二个留出iPhone扫描上实现平均绝对轨迹误差6.98cm，精化地图的平均渲染质量优于基线。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24310">Proprioceptive Simultaneous Base and Terrain Elevation Estimation for Legged Robot Locomotion</a><p>论文针对视觉退化环境下腿足机器人仅靠本体感知时高度参考漂移的问题，提出将地形作为持久性地标、实时联合估计基座位姿与地形高程的SBEE框架。<br>
◆ 采用左不变扩展卡尔曼滤波进行浮动基座估计，并与栅格高程图双向耦合，形成以地形高程替代地标的类SLAM闭环。<br>
◆ 稳定足端接触时向地图插入带不确定性的高度采样，已建图栅格再作为不确定性加权的高度伪观测反馈，起类似回环约束的作用。<br>
◆ 与接触辅助不变滤波不同，该滤波器直接使用运动学速度测量而不为每条腿增广接触状态，状态维度与腿数无关。<br>
◆ 在MuJoCo四足与双足平台及ANYmal-D GrandTour数据集296米行走中验证，绝对轨迹误差较三种先进本体感知估计器中最优者降低22.1%。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23120">Pressure Drop: Gravity Vector Estimation from a Distributed Barometric Pressure Sensor Array</a><p>论文针对移动机器人SLAM中重力向量依赖间接观测的问题，提出利用分布式气压高度计阵列直接观测重力方向的新方法。<br>
◆ 方法上通过气压高度计测量直接估计重力向量方向，并给出估计噪声的理论分析，用大量实验验证，同时评估传感器间距对估计精度的影响。<br>
◆ 半静态场景下 tilt 估计中位误差达到0.87度。<br>
◆ 与基于IMU的先进方法对比，在高动态场景中性能相当，在加速度计饱和的特定情况下甚至更优。<br>
◆ 额外实验将所提方法集成到ICP算法中，展示了在机器人系统中的潜在应用价值。</p></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2611.19387">Long-Horizon Causal Inertial Odometry in Multistory Buildings</a><p>论文针对多层建筑内电梯/扶梯场景中步态激励消失、短窗惯性里程计输出退化并系统性低估垂直位移的问题，提出长时程因果惯性里程计框架LTCA。<br>
◆ 方法核心是将每1秒惯性窗口压缩为1Hz运动令牌，在60秒有界因果缓存上维持起始事件建立的运动状态，实现长时程建模。<br>
◆ 引入可插拔气压计分支，在线时通过局部差分高度观测为垂直通道提供直接高程约束。<br>
◆ 采用在线/回退配对条件训练，使气压计在训练中正则化两种模式共享的表征，推理时禁用气压计可回退纯惯性模式。<br>
◆ 在自建MSIO九栋建筑基准上，RoNIN和TLIO实例在线时Seen/Unseen的ATE-3D分别为2.83/4.18米和2.44/5.12米。<br>
◆ 禁用气压计回退纯惯性后误差为3.24/4.28米和2.64/5.23米，仍优于所有原生短窗基线，并在公开RoNIN和TLIO基准上得到验证。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03106">A Tightly Coupled Magnetic-Inertial SLAM System for Field Robots</a><p>论文针对GNSS拒止且视觉与激光退化环境下野外机器人定位不可靠的问题，提出MISLAM——一种仅用IMU与九磁强计阵列的紧耦合磁惯性SLAM系统，不依赖外部里程计或平台运动假设。<br>
◆ 方法上将惯性导航模型与局部多项式磁场模型结合用于短期运动估计，并以全局高斯过程磁场模型配合误差状态卡尔曼滤波实现漂移校正。<br>
◆ 在三个室内手持装置数据集上离线评估，总端点闭合误差相较磁惯性里程计降低45.7%至78.0%。<br>
◆ 在弱光条件下视觉惯性里程计失效后MISLAM仍保持跟踪，水平闭合误差为0.332米。<br>
◆ 垂直漂移仍是该系统的局限，但结果支持磁惯性SLAM作为视觉退化条件下机器人传感器套件的互补定位手段。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36454">SVIn+: Multi-Modal Framework for Robust Underwater State Estimation using 3D Sonar, Visual-Inertial, Water-Pressure, and DVL</a> · <a href="https://cmburgul.github.io/projects/svin+/">代码</a><p>本文针对低能见度水下环境中自主水下航行器可靠状态估计的难题，提出多传感器融合框架SVIn+，将IMU、相机、水压传感器、DVL与紧凑型3D声呐统一纳入紧耦合非线性优化。<br>
◆ 在开源视觉惯性SLAM系统SVIn基础上，将水压与DVL测量紧耦合集成进非线性优化，提升估计精度。<br>
◆ 引入分层架构，利用KISS-ICP解耦前端输出作为因子图中的相对位姿因子，在利用3D声呐结构信息的同时保持计算效率。<br>
◆ 通过沉船与珊瑚礁实地部署验证，结果表明该方法有效抑制漂移并保持全局一致性。<br>
◆ 公开代码与数据集，支持水下多模态融合的后续研究。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05546">GR-LIO: A Local Ground-Aware LiDAR-Inertial Odometry System Using Body-to-Ground Height</a><p>本文针对现有LIO系统未充分利用局部地面几何约束的问题，提出一种基于滤波的局部地面感知LIO框架，将局部地面平面几何显式融入状态估计以提升定位精度与计算效率。<br>
◆ 创新性地用机器人朝向与体到地高度参数化局部地面平面，并在状态估计中连续传播该平面。<br>
◆ 基于体到地几何模型实现高效可靠的地面分割，并将地面点通过点到面几何约束融入滤波更新。<br>
◆ 引入平面运动更新，利用传播的局部地面平面作为额外几何约束，有效抑制垂直漂移并提升鲁棒性。<br>
◆ 设计针对初始未知体到地高度的高效初始化策略，并配合在线标定过程持续优化。<br>
◆ 在多个公开基准数据集和自采真实场景数据集上验证，定位精度和计算效率均持续优于代表性LIO方法。</p></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2610.04736">Probabilistic Pedestrian Forecasts from a Handheld Phone: World-Frame Heat Maps, Visual-Inertial Height Drift, and Evaluation without Ground Truth</a><p>论文面向手机单目视觉惯导条件下保持地面参考的行人短期概率预测问题，提出结合检测、射线-平面投影、重力对齐跟踪与U-Net概率热图预测的系统。<br>
◆ 将行人提升至地面并在重力对齐米制帧中跟踪，以逐步概率图输出预测，在SDD和EgoTraj-Bench上训练NLL损失模型。<br>
◆ 发现手持ADVIO中垂直VIO漂移和用户楼层变化会悄然缩放单目地面位置，采用低通滤波高度并固定相机离地高度可避免，但扶梯上存在滞后。<br>
◆ 在SDD和EgoTraj-Bench测试集上，4.8秒时最终预测器较拟合匀速高斯基线分别降低NLL 1.51和1.37 nats。<br>
◆ 无真值时以跟踪器后续原始测量自洽评分，在七个留出片段上1.2、2.4、4.8秒均优于基线，但提升幅度不足开发片段一半。<br>
◆ 探索性分析显示重采样片段会令部分区间包含零，重校准后网络仅在1.2秒显著更优，而用手机自身位姿替代参考位姿时网络优势更大。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.02306">Contact-Constrained Lower-Limb Joint-Offset Calibration for Humanoid Robots</a><p>论文针对人形机器人下肢关节编码器偏移标定依赖外部动捕或标靶的问题，提出仅利用机载关节编码器和骨盆IMU、在静态双足支撑下完成自包含标定的框架，通过最小化正向运动学中脚间变换随姿态变化的离散度求解12维偏移向量。<br>
◆ 方法上将双足固定时脚间变换应恒定作为约束，构建非线性最小二乘问题，并用Hessian特征结构分析揭示平行俯仰轴导致的旋转耦合及可观测性规律。<br>
◆ 针对A3的pitch-roll-yaw关节顺序，指出髋roll与髋yaw激励可降低髋pitch耦合，并用站立姿态膝先验锚定弱俯仰链分解。<br>
◆ 仿真与实机注入测试表明标定一致有效，留出记录上A3足高RMS残差从4.26降至2.20 mm，A2从8.03降至1.43 mm。<br>
◆ 独立LiDAR-惯性参考验证了俯仰耦合通道，去除注入俯仰偏移后腿式里程计垂直漂移向LiDAR轨迹回归。<br>
◆ 结论是少量静态双足站姿即可为充分激励方向提供接触一致修正，但弱俯仰链中个体偏移仍依赖先验。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2601.10814">SurfSLAM: Sim-to-Real Underwater Stereo Reconstruction For Real-Time SLAM</a><p>针对水下图像退化、纹理匮乏及真实立体数据集缺失导致立体深度估计与SLAM困难的问题，本文提出结合仿真数据与自监督微调的Sim-to-Real框架，并构建融合立体相机与IMU、气压计、DVL的实时水下SLAM系统SurfSLAM。<br>
◆ 提出利用仿真数据训练水下立体视差估计网络，并通过自监督微调实现从仿真到真实场景的迁移，克服陆上训练网络难以直接用于水下域的问题。<br>
◆ 构建SurfSLAM实时水下SLAM框架，将学习到的深度预测与立体相机、IMU、气压计和DVL测量融合，提升定位与建图精度。<br>
◆ 采集具有挑战性的真实沉船调查数据集，包含超过24000对立体图像、高质量稠密摄影测量模型及参考轨迹用于评估。<br>
◆ 实验证明所提训练方法能有效改善真实水下数据的立体估计性能，并支持复杂沉船场景的精确轨迹估计与三维重建。</p></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.13254">Attitude Estimation Using Inertial and Barometric Measurements</a><p>本文针对GNSS拒止和高加速飞行条件下IMU无法区分重力加速度与惯性加速度导致倾角估计不可靠的问题，提出利用气压高度计辅助的姿态估计架构，为非线性SO(3)观测器提供垂直运动互补信息。<br>
◆ 设计确定性Riccati观测器级联互补滤波器，在一致可观测条件下保证几乎全局渐近稳定，并保持姿态动力学的几何结构。<br>
◆ 提出在SO(3)×R2上演化的非线性观测器，将IMU测量作为输入、气压计与磁力计测量作为输出统一建模，在放宽的一致可观测条件下保证局部指数稳定。<br>
◆ 通过仿真和真实飞行数据验证，表明气压计辅助估计在最少传感配置下轻量、可靠且有效。<br>
◆ 结果为传统速度测量不可用或退化时提供了一种实用的姿态估计替代方案。</p></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2511.13216">GaRLILEO: Gravity-aligned Radar-Leg-Inertial Enhanced Odometry</a> · <a href="https://garlileo.github.io/GaRLILEO">代码</a><p>针对足式机器人传统里程计在楼梯、斜坡等复杂地形中因接触冲击和俯仰横滚估计不准导致垂直漂移，且现有视觉/激光方法在稀疏或重复场景易退化的问题，本文提出GaRLILEO——一种重力对齐的连续时间雷达-腿部-惯性里程计框架。<br>
◆ 利用SoC雷达多普勒与腿部运动学信息构建连续时间自速度样条，将速度与IMU解耦，实现无缝传感器融合并抑制里程计畸变。<br>
◆ 提出新颖的软S2约束重力因子，在不依赖激光雷达或相机的情况下可靠估计重力向量，提升垂直位姿精度。<br>
◆ 在自采集的多样室内外真实数据集上评估，在楼梯和斜坡的垂直里程计估计中达到当前最优精度。<br>
◆ 开源数据集与算法以促进足式机器人里程计与SLAM研究。</p></td></tr>
</tbody>
</table>

<p><strong>VLN</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.18284">TERN: Training-Free, Interaction-Efficient Reasoning and Execution for Agentic Navigation</a><p>针对免训练智能体视觉语言导航中模型与环境反复交互导致token开销大的问题，论文提出TERN系统，将语义推理与几何执行解耦，仅用单一通用视觉语言模型完成导航。<br>
◆ 方法上无需额外学习组件，通过多视角观察与图像空间目标选择，使模型单次交互即可获取周边上下文并直接以可见目的地表达导航意图，无需检测、分割或路点预测网络。<br>
◆ 底层执行器利用几何信息将目标落地为可行的可导航运动，而模型保留对观察时机、目标选择、离散调整与停止的控制权。<br>
◆ 在R2R-CE和RxR-CE完整val-unseen划分上成功率分别达87.8%和93.9%，较最强基线提升6.3和3.5个百分点。<br>
◆ 在R2R-CE rand100受控消融中，完整接口将成功率从77%提升至88%，同时工具调用减少62%、输入token减少43%。<br>
◆ 结果表明，直接视觉目标选择配合几何执行即可实现高效智能体导航，无需辅助学习感知模块。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22486">PIVOT: Local Adaptation with Global Intent for Human-Aware Vision-Language Navigation</a><p>论文针对动态社会环境下的视觉语言导航中机器人需在响应人类交互的同时保持原始导航意图这一连接不足的问题，提出了意图保持框架PIVOT，围绕保留、预见、干预和重连四个环节组织。<br>
◆ 核心创新在于显式建立局部适应与持续任务执行之间的桥梁，而非单独优化多模态理解或人类感知导航。<br>
◆ 方法要点一是通过预见同一目标下不同执行路径的结果，指导局部干预决策。<br>
◆ 方法要点二是采用目标保持的重连机制，将局部适应后的状态与进行中的任务重新对齐，实现适应后继续导航。<br>
◆ 在HA-VLNCE基准上的大量实验表明，PIVOT在提升导航成功率与降低碰撞方面达到最先进性能。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22428">DiscVLN: Discriminative Multi-Trajectory Joint Decision-Making for Continuous Vision-and-Language Navigation</a><p>论文针对连续视觉语言导航中单路径自回归解码存在延迟高、忽略候选轨迹方向共识与备份续接的问题，提出判别式多轨迹联合决策框架DiscVLN。<br>
◆ 基于2.21B参数的d3-nano多模态决策模型，单次前向传播即对121个有效动作块打分，并复用原生选项读出，通过共享前缀概率求和统一训练监督与执行时切换。<br>
◆ 输入单轮指令、固定预算均匀采样的历史RGB视图与当前观测，实现多候选动作序列的联合评估而非逐token生成。<br>
◆ 在R2R-CE与RxR-CE上经监督模仿和在线DAgger微调后，引入Cache-Portfolio策略优化（CPPO）闭环优化有序轨迹组合。<br>
◆ 在R2R-CE和英文RxR-CE未见验证集上分别取得55.8%和52.6%的成功率。<br>
◆ 固定模型权重下将缓存容量从1扩至4，两基准成功率分别提升1.0和0.5个百分点，验证多轨迹联合决策优于单路径执行。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22279">Bridging the Reachability-Completion Gap in Active UAV Vision-Language Navigation: A Benchmark and Framework</a><p>论文针对无人机视觉语言导航中“到达即成功”的评估盲区，提出“可达性—完成度差距”概念，并构建AirInspect基准与ActUAV框架以评估和弥合该差距。<br>
◆ 首次形式化可达性—完成度差距，指出导航到达不等于具身任务完成，弥补了现有以目的地到达为中心的评估缺陷。<br>
◆ 提出基于地标—目标—证据（L-T-E）协议的AirInspect基准，分别评估语义导航、视角细化与证据获取三个环节。<br>
◆ 提出分层主动感知方法ActUAV，将远程语义导航与近场优化解耦，并通过事件触发恢复和确定性几何门控实现协同。<br>
◆ 仿真实验表明ActUAV优于所测基线，同时AirInspect揭示了被导航中心指标掩盖的到达后证据获取失败，尤其在细粒度巡检场景中。<br>
◆ 研究强调具身视觉完成度评估应超越单纯到达，为无人机主动视觉语言导航提供了新的评测范式与方法基础。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20732">Nav2Manip: Bridging Long-Horizon Navigation and Physical Manipulation with a Unified Model</a><p>本文提出Nav2Manip，旨在解决通用家用机器人中长程导航与物理操作分离导致的执行交接脆弱问题，通过统一模型实现从跨房间路线级语言指令到物理抓取的一体化视觉语言导航与操作。<br>
◆ 首次提出统一视觉语言导航与操作模型，连续跟随路线级语言指令完成跨房间导航至物理抓取全过程。<br>
◆ 提出非对称时序记忆机制，协调导航与操作对历史信息的不同需求，通过当前表示引导动作生成。<br>
◆ 提出相关性感知噪声强制方法，学习以观测为条件的全协方差高斯源用于流匹配，实现协调的全身动作生成。<br>
◆ 建立Nav2Manip-Bench基准，要求机器人在自然语言引导下导航至指定位置并物理抓取目标物体。<br>
◆ 仅用仿真数据训练，在基准上成功率较基线提升18.8个百分点，并零样本迁移至真实机器人无需微调。</p></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2612.20084">IndoorUAV-v2: Benchmarking Indoor Vision-Language UAV Navigation at Larger Scale and Higher Fidelity</a><p>针对室内无人机视觉语言导航基准场景多样性不足、数据规模有限且缺乏碰撞与气动建模的问题，本文提出大规模高保真基准IndoorUAV-v2，将多样真实室内环境与基于物理的飞行仿真相结合。<br>
◆ 利用2D高斯泼溅重建10000个室内场景并配对度量对齐的碰撞几何，集成到Unreal Engine 5中支持连续六自由度飞行动力学与刚体碰撞检测。<br>
◆ 通过自动化数据构建流水线生成270万条长时程跨区域VLN任务和310万条细粒度视觉语言动作任务，并提供分层指令标注。<br>
◆ 提出基线方法NavMaster，将高层多模态路径规划器与动作级仲裁策略耦合，实现路径规划与动作执行的结合。<br>
◆ 大量实验表明，在连续动力学下精确指令跟随与无碰撞飞行仍存在持续困难。<br>
◆ 据作者所知，该基准是迄今最大的室内视觉语言无人机导航数据集，为训练与评估提供场景更多样、物理更逼真的可扩展测试平台。</p></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2609.06251">MobileVLA-R1 2.0: RL-Enhanced Reasoning for Mobile Robot Control</a><p>针对现有VLA系统高层语义推理与底层运动控制脱节、难以兼顾长时程决策与精确动作的问题，论文提出RL增强的MobileVLA-R1 2.0框架，显式耦合结构化具身推理与可执行移动机器人控制。<br>
◆ 通过监督式思维链对齐与强化学习，学习具身轨迹上的多粒度推理，提升推理与动作的一致性，超越纯行为监督。<br>
◆ 引入推理条件化动作解码器，将多模态推理表征映射为任务级动作目标，再由机器人控制器转换为具体本体指令，实现统一的感知-推理-动作接口并解耦高层动作生成与机器人驱动。<br>
◆ 在VLN-CE、QUARD及Unitree Go2和G1实机部署上评测，覆盖语言导航、四足控制与人形移动操作任务。<br>
◆ 在VLN-CE上SR平均提升1.6点，在G1实机移动操作全任务成功率上较MobileVLA-R1提升10.0点，并展现稳健的长时程指令跟随与闭环执行能力。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18229">RPGNav: Reference-Route Progress Guidance for Online Topological Vision-Language Navigation</a><p>针对在线拓扑视觉语言导航中训练过度依赖逐步专家动作监督、未能充分利用参考轨迹顺序结构的问题，论文提出RPGNav框架，以节点级路线阶段监督增强在线拓扑规划。<br>
◆ RP-DAgger将参考轨迹的路线顺序转化为在线探索中新发现节点的辅助标签，与传统专家动作模仿形成互补监督。<br>
◆ RP-Planner学习指令条件表示，由辅助路线阶段预测与门控残差动作评分共享，使规划器内化路线排序线索以更明智地选择航点，且推理时无需参考轨迹。<br>
◆ 在R2R-CE和RxR-CE上的实验表明，导航成功率与参考路线保真度均持续提升，说明路线阶段监督不仅促进到达目标，还提升了对参考路线的忠实跟随。<br>
◆ 在Unitree G1人形机器人上的真实部署验证了RPGNav在顺序地标导航中的有效性，而基线方法在该场景下失败。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18219">ST2Nav: Learning Spatio-Temporal Relations for Topological Vision-and-Language Navigation</a><p>针对在线拓扑地图中首次发现顺序与最后观测顺序混杂、现有空间距离和步编码无法区分探索历史的问题，提出ST2Nav时空关系学习框架，将时序推理与拓扑规划相耦合。<br>
◆ 训练阶段引入掩码时序关系恢复（MTR），利用视觉-语言上下文重建被掩码节点对的离散化首次发现与最后观测间隔。<br>
◆ MTR不将时间戳视为静态查找索引，而是生成可微的软关系嵌入，与最短路径空间偏置一同注入时空图感知自注意力（ST-GASA）。<br>
◆ 该耦合使任务级导航梯度能在单次前向传播中直接正则化时序关系学习与上游节点表示。<br>
◆ 推理阶段绕过恢复头，直接查询已记录的关系，以可忽略的开销保留时空推理能力。<br>
◆ 在R2R-CE、RxR-CE及真实机器人实验中均较骨干方法取得一致性能提升。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18017">HeadFreeVLN: Bridging Actuation and Collision Gaps in Panoramic Vision-and-Language Navigation</a><p>HeadFreeVLN针对全景视觉语言导航在真实部署中因中途障碍和底盘转向漂移导致不可靠的问题，提出无需改架构或从头重训的避障框架。<br>
◆ 方法上，在参考路径上程序化放置障碍，利用现有导航网格合成历史一致的绕行轨迹，并对策略进行轻量后训练。<br>
◆ 部署时引入虚拟航向接口，循环平移360度全景以解耦策略航向与底盘偏航，实现零旋转直线运动。<br>
◆ 在留出障碍上，后训练将无碰撞成功率从39.6%提升至60.6%。<br>
◆ 在驱动噪声下，虚拟航向接口相比车体旋转提升无碰撞成功率11.0个百分点，并在噪声R2R-CE和RxR-CE上分别减少58%和56%的撞墙步数。<br>
◆ 在四轮转向机器人真实部署中，无碰撞成功率从0%提升至80%，车体旋转减少97.0%。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.17877">ViewFly: Semantic Viewpoint Goal Planning for Zero-Shot Aerial Vision-and-Language Navigation</a><p>本文针对零样本空中视觉语言导航中“到达目标不等于观察到目标”的问题，提出以语义视点目标为核心的ViewFly框架，将规划目标从物体位置转变为包含观察位置、终端朝向、观察距离和语言关系的视点。<br>
◆ 提出语义视点目标表示，在目标可见时采样关系条件视点并按几何评分，目标不可见时用同一表示生成搜索视点，从而兼顾“左前方”等空间关系约束。<br>
◆ 设计视点生命周期机制，锁定目标并仅在事件触发时调用视觉语言模型，每回合约调用6次，显著降低VLM调用开销。<br>
◆ 轻量规划器仅用仿真特权代价训练，无需语言数据、专家轨迹或人工标注，即可一次前向完成飞行到视点并对齐朝向。<br>
◆ 构建以关系为中心的基准ViewFly-Bench及视点感知评价指标，弥补现有评测忽视观察视角的不足。<br>
◆ 在ViewFly-Bench、UAV-ON和AerialVLN-S三个基准上均取得最佳成功率，验证了方法的零样本泛化能力。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17522">What Does GPT-6-Astra Score When Nothing Is Tailored to a Benchmark?</a><p>论文针对通用模型在机器人仿真中的得分受工具链和模拟器状态访问影响的问题，提出将每个基准作为独立主机上的服务运行，以隔离硬件与工具差异并评估原生策略。<br>
◆ 构建了starRoboEval评估框架，将基准以服务形式部署在独立主机上，智能体仅接收任务指令、相机图像和机器人状态，由服务执行动作并判定成功。<br>
◆ 在14个仿真基准上测试Native GPT-6-Astra Policy，涵盖桌面操作、家务任务、全身控制和导航，全程使用相同提示与决策循环，无示范数据或基准特定调优。<br>
◆ 在12个有参考结果的基准中，该策略在11个上低于已发表参考值，如LIBERO为34.5%对99.9%，RoboDojo为20.0%对68.9%。<br>
◆ 导航是唯一例外，在VLN-CE上373条路线中成功314条（84.2%），高于已发表的83.0%。<br>
◆ 结果为在相同基准条件下衡量智能体工具链改动对性能的影响提供了基线。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.16456">Adaptive Fast-Slow UAV Navigation with Scene Complexity Awareness</a><p>论文针对无人机视觉语言导航中统一使用复杂VLM推理带来不必要延迟与算力开销的问题，提出快慢分离的自适应导航框架。<br>
◆ 将导航解耦为慢系统高层航点决策与快系统低层飞行执行，慢系统按当前导航状态难度动态调整VLM推理预算。<br>
◆ 快系统负责航点间运动规划，将选定航点转化为安全可执行轨迹。<br>
◆ 引入场景复杂度评分来估计当前决策难度，据此协调快慢两系统的推理与执行。<br>
◆ 相比每步都做完整推理的慢系统基线，平均VLM推理时间减少49.4%，飞行时间减少65.2%。<br>
◆ 相比代表性先进方法，飞行速度达2.57倍且不牺牲导航成功率。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13264">Height-Aware World Modeling for Continuous Vision-and-Language Navigation</a><p>论文针对连续环境视觉语言导航中相机高度变化导致视觉表征不一致和性能下降的问题，提出将高度变化建模为统一具身过渡空间中的垂直具身动作，并设计高度感知世界建模框架HAWM。<br>
◆ 构建R2R-CE上的七高度评测协议，系统量化相机高度变化对导航性能的影响。<br>
◆ 提出动作条件潜在动力学模型，预测环境和表征在平面与垂直具身动作下的演化。<br>
◆ 设计观测-想象世界状态构建机制，将真实与想象证据组织到统一世界状态接口中，且不假设两者同等可靠。<br>
◆ 推理时无需额外视觉输入，智能体即可基于已有观测和想象证据进行推理。<br>
◆ 七高度协议下实验表明跨相机高度鲁棒性显著提升，并在多个VLN-CE骨干上取得一致增益。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13021">Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation</a><p>论文针对VLN中动作生成仅依赖静态历史摘要、 past观察与未来运动建模不足的问题，提出TriPNav时序框架，通过回顾、检查与前瞻三重时间视角增强VLM引导的轨迹策略。<br>
◆ 方法上不再简单缓存历史上下文，而是从过去记忆中检索与动作相关的证据，实现回顾性建模。<br>
◆ 同时基于任务先验预测未来表征，使策略能推理运动可能带来的感知后果，实现前瞻性建模。<br>
◆ 策略从过去、现在、未来三重时间视角联合生成动作，可恢复已不可见信息并生成时间上连贯的连续轨迹。<br>
◆ 在VLN-CE基准和真实环境部署中取得最优性能，并展现出良好的实际导航泛化能力。</p></td></tr>
</tbody>
</table>

<p><strong>空间智能</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26210">SceneCompiler: Build Less, See Better for Token-Efficient Spatial Reasoning over Videos</a><p>SceneCompiler针对单目视频空间问答中证据分散、全视频处理token开销大的问题，提出一种免训练框架，仅构建问题所需的部分场景来回答问题。<br>
◆ 方法核心是按问题筛选少量能覆盖相关物体及其环境的帧，避免处理大量冗余帧。<br>
◆ 将所选帧编译为简化的可执行3D场景，并从能显露被查询空间关系的视角渲染给视觉语言模型。<br>
◆ 这一流程把分散在时间与视角上的证据统一到共同参考系中，实现按需建场景而非全视频理解。<br>
◆ 在ReVSI和MMSI-Video-Bench上，基于GPT、Gemini、Qwen骨干均取得高于直接视频问答的准确率，端到端推理成本约为其三之一。<br>
◆ 与最强免训练方法相比，准确率持平或更优，而成本仅为其一小部分。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.25798">MAPER: Multipath-driven Active Propagation Environment Reconstruction for Wireless Spatial Intelligence</a><p>论文针对低空通感一体化中基于多径的传播环境语义重建缺乏局部射频交互支撑、无人机航点选择难以量化观测信息增益的问题，提出多径驱动的主动传播环境重建方法MAPER，融合概率建图、多径预测与信息引导的航点选择。<br>
◆ 提出递归贝叶斯更新器，从多基站镜面与漫反射多径中联合推断反射体存在性、几何位置及局部射频支撑。<br>
◆ 以逐单元射频支撑概率刻画局部传播功能，弥补现有几何地图忽略射频交互支撑、易产生虚假多径预测的缺陷。<br>
◆ 航点选择结合支撑感知的期望信息增益、探索效用与飞行代价，并将未检测观测纳入不确定性量化。<br>
◆ 仿真中达到相同目标立面召回率时，飞行距离比有限表面和对称正定范围表示两种互信息基线分别减少47.8%和17.5%。<br>
◆ 在900米飞行预算内保留全部目标立面估计，缺失惩罚后的法向与偏移均方根误差分别为0.59度和0.39米，并在不增加常规探测预算下提升两个通信区域的波束候选覆盖。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.23742">Learning Affinities, Optimizing Identities: Minimum Cost Multicut for 3D Object Mapping</a><p>本文针对3D物体映射中端到端模型难以泛化、跨视角身份关联易出错的问题，提出将多视角关联建模为最小代价多割的组合优化问题，并结合学习到的亲和度估计实现全局一致的物体身份划分。<br>
◆ 方法核心：以现成图像检测器提取的每帧物体掩码为节点构建无向图，边权由成对亲和度决定，通过求解最小代价多割得到全局一致的分割，替代单体式端到端学习。<br>
◆ 创新点：提出一种新的Transformer模型，联合处理多视角2D观测中的外观与几何线索，为多割优化提供无偏的亲和度估计。<br>
◆ 泛化性：该亲和度模型仅在合成室内数据上训练，却能可靠泛化到域外真实场景，验证了局部感知学习与全局优化解耦的优势。<br>
◆ 实验结果：基于预测亲和度的多割优化显著优于以往启发式聚类方法；与现成检测器结合后，在3D实例分割和包围盒估计上取得零样本最优性能，甚至超过前沿视觉语言模型流程。<br>
◆ 总体启示：当任务具有清晰数学结构时，学习局部感知加原则性全局优化是扩展端到端3D训练的有力替代方案。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2606.13673">SpatialClaw: Rethinking Action Interface for Agentic Spatial Reasoning</a><p>本文针对现有空间推理智能体动作接口灵活性不足的问题，提出免训练框架SpatialClaw，以代码作为动作接口提升开放复杂3D/4D空间推理能力。<br>
◆ 指出单次代码执行与结构化工具调用两类接口在自由组合操作和按任务定制分析上均存在局限。<br>
◆ 核心设计是维护有状态Python内核，预载输入帧及一套感知与几何原语。<br>
◆ 智能体每步仅写一个可执行代码单元，并依据此前全部输出进行条件化，从而灵活组合与操作感知结果。<br>
◆ 支持根据中间文本与视觉观察自适应调整分析策略，适配不同任务需求。<br>
◆ 在20个静态与动态3D/4D空间推理基准上平均准确率达59.9%，较近期空间智能体提升11.2个百分点。<br>
◆ 在两个模型家族六个VLM骨干上均取得一致增益，且无需任何基准或模型特定适配。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2605.15876">DepthVLM: Unlocking Dense Metric Depth Estimation in VLMs</a> · <a href="https://depthvlm.github.io/">代码</a><p>针对视觉语言模型仅靠文本监督难以恢复稠密几何、现有方法存在误差累积或推理低效的问题，本文提出DepthVLM框架，将单个VLM转化为原生稠密几何预测器并保留其多模态能力。<br>
◆ 在LLM主干上附加轻量级深度头，采用统一的视觉-文本监督范式和两阶段训练策略，单次前向即可同时输出全分辨率深度图与语言结果。<br>
◆ 无需从外部视觉模型蒸馏几何，避免了误差累积，也克服了逐像素查询低效和token级输出粗糙的局限。<br>
◆ 提出统一的室内外度量深度基准，并以VLM兼容格式呈现。<br>
◆ 实验显示DepthVLM显著优于现有VLM且推理更高效，超越领先的纯视觉模型，并提升了复杂3D空间推理能力。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2604.21190">SpatiO: Adaptive Test-Time Orchestration of Vision-Language Agents for Spatial Reasoning</a> · <a href="https://cy-h1329.github.io/spatio/">代码</a><p>本文针对空间推理中不同归纳偏置（2D外观、深度、几何约束）可靠性随情境变化的问题，提出SpatiO异构多智能体框架，通过测试时编排动态协调视觉语言专家。<br>
◆ SpatiO首次在空间推理中采用异构多智能体设计，聚合具有互补归纳偏置的视觉语言专家，突破以往同质智能体多样性受限的瓶颈。<br>
◆ 提出测试时编排（TTO）校准机制，在推理阶段根据各智能体的实际可靠性动态评估并重新加权，无需修改模型参数。<br>
◆ 该机制赋予模型空间自适应性，能根据输入灵活协调不同推理策略，克服单一固定空间先验在分布变化下适应性不足的缺陷。<br>
◆ 在3DSRBench、STVQA-7k、CV-Bench和Omni3D-Bench等多个空间推理基准上，SpatiO一致优于闭源与开源基线。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2601.01547">Vision-language models lag human performance on physical dynamics and intent reasoning</a><p>论文针对视觉语言模型在开放世界中难以联合建模物理动态、参考系与人类潜在意图的问题，提出“目的-空间智能”（TSI）概念并构建EscherVerse大规模评测资源。<br>
◆ 提出TSI概念，强调将物理动态与行动目标结合以推理动作及其空间后果，填补了目的感知空间推理的评估空白。<br>
◆ 构建EscherVerse资源，基于11328个真实世界视频，包含8000例评测基准和35963例指令微调集，支持开放世界诊断。<br>
◆ 评测27个先进视觉语言模型，发现最强的闭源模型总体准确率仅57.26%，远低于人类首轮回答的84.81%至95.14%（均值90.62%），揭示持续存在的目的-空间推理差距。<br>
◆ 在真实世界意图感知数据上微调可缩小开源模型的差距，但无法完全弥合，表明模式识别与人类水平理解之间仍存在关键鸿沟。<br>
◆ EscherVerse为目的人知空间推理提供了诊断性测试平台，凸显具身AI在物理交互理解上的核心短板。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24114">SIGHT-Bench: Diagnosing Reference-Frame Consistency and Global Spatial Reasoning in Multimodal Models</a><p>本文针对多模态模型参考系一致性与全局空间推理能力的评估空白，提出SIGHT-Bench基准，利用相机中心固定而朝向变化的观测设计，构建共享观测原点下的空间推理评测。<br>
◆ 基准包含来自400台相机的2,688张图像和1,000道经独立验证的四选一题目，覆盖五个维度和12个子任务。<br>
◆ 相机位置固定使静态场景关系保持不变，模型需在图像外观和坐标变化下协调不同视角，排除了相机平移的额外干扰。<br>
◆ 对37个多模态大模型和5名人类参与者的评测显示能力严重不对称：领先模型在世界坐标系运动任务上达98.5%，但相对位置仅20.9%。<br>
◆ 推理时增强的效果同样选择性明显：世界坐标系运动占GPT-5.5净思考增益的78.6%，而SpatialClaw推理虽提升运动准确率，却降低视点和拓扑准确率。<br>
◆ 该基准揭示了强能力与持续弱点并存的现象，并表明额外推理仅能改善部分空间能力。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24106">Learning to Understand Specified 3D Coordinate Systems for Spatial Reasoning and Action</a><p>针对现有模型难以按指定3D坐标系理解空间关系与执行动作的问题，论文提出3DCoordBench基准及监督微调与强化学习结合的训练流程。<br>
◆ 实证发现自然语言描述正确并不保证坐标系方向正确，同一操作任务在不同坐标系下可能成功或失败。<br>
◆ 构建3DCoordBench，涵盖多选空间问题、平移与旋转数值预测及Push-T机器人操作，并包含不同坐标约定与扰动变体。<br>
◆ 设计结合监督微调与强化学习的训练流程，用定制奖励提升模型跨指定坐标系的鲁棒性。<br>
◆ 评测显示开源模型与专有模型差距显著，数值预测和Push-T操作对二者均具挑战性。<br>
◆ 实验表明该基准与训练流程提升了指定坐标系下的空间关系识别、平移旋转估计与目标导向操作能力。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.23921">RuleZero: Rule-First Self-Play for Visual Reasoning</a><p>RuleZero提出一种不依赖预采集图像或人工干预的规则优先自博弈框架，解决现有视觉语言模型自博弈受限于外部图像集和多数投票伪标签、学习受限于集体共识的问题。<br>
◆ 框架从单一基座VLM初始化三个协同演化角色：Proposer规划任务规则，Synthesizer用代码程序化渲染规则驱动的视觉任务并生成代码验证的金标标签，Solver通过多模态推理求解。<br>
◆ 规则优先的形式支持“模态镜像视图”，即同一任务的信息等价文本与视觉编码，并据此提出视觉桥接奖励，优先选择文本可解但视觉呈现困难的实例，减少对模态特定捷径的依赖。<br>
◆ 三个角色均用组相对策略优化训练，Proposer和Synthesizer使用视觉桥接奖励，Solver使用正确性奖励。<br>
◆ 实验表明，RuleZero在零外部数据下于空间智能、数学和代码任务上取得显著提升，并泛化到自生成视觉推理任务之外。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2510.10912">More than a Point: Adaptive Affordance Heatmaps as VLM Grounding Interfaces for Robotics</a> · <a href="https://robo-map.github.io/">代码</a><p>本文针对语言引导机器人系统中将空间推理坍缩为离散点导致对感知噪声和语义歧义脆弱的问题，提出RoboMAP框架，用连续自适应可操作热图表示空间目标。<br>
◆ 以密集热图替代离散点，捕捉空间定位中的不确定性，为下游策略提供更丰富信息。<br>
◆ 显著提升任务成功率与可解释性，在多数定位基准上超越此前最优方法。<br>
◆ 实现最高50倍的速度提升。<br>
◆ 在真实机器人操作任务中达到82%的成功率。<br>
◆ 经大量仿真与物理实验验证鲁棒性，并对导航任务展现强零样本泛化能力。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2604.09338">Mind the Gap Between Spatial Reasoning and Acting! Step-by-Step Evaluation of Agents With Spatial-Gym</a><p>论文针对现有空间推理评测仅采用一次性完整生成、难以反映人类逐步交互决策的问题，提出Spatial-Gym——一个基于Gymnasium的2D网格寻路环境，将空间约束推理建模为带可选回溯的序列决策任务，并在500个回合上评测八种模型与人类、随机及A*基线。<br>
◆ 方法要点：隔离空间约束推理，设置一次性、逐步、逐步带回溯三种评测设定，支持对模型行为进行细粒度诊断。<br>
◆ 最强模型GPT-OSS 120B求解率仅16.0%，比人类基线98.0%低82个百分点，揭示模型空间推理与行动间的巨大差距。<br>
◆ 逐步格式对弱模型有助（最高+5.4%，减少格式错误），却损害强模型（最高-5.6%，限制全局规划）。<br>
◆ 回溯提升所有模型的回合完成度，但仅弱模型求解率受益；强模型很少回溯，回溯时反而降低准确率。<br>
◆ 计算量随难度增长但解的长度与质量不增长；渲染图像使视觉语言模型求解率下降最多7.6点，Qwen 3扩展思维链在逐步设定下仍保持3-5倍准确率优势。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2601.09430">Video-MSR: Benchmarking Multi-hop Spatial Reasoning Capabilities of MLLMs</a> · <a href="https://github.com/ruiz-nju/Video-MSR">代码</a><p>本文针对现有多模态大模型评测多局限于单步感知判断、缺乏对多跳空间推理能力系统评估的问题，提出了视频多跳空间推理基准Video-MSR及配套指令微调数据集MSR-9K。<br>
◆ 构建了包含3,052段室内视频、4,993个问答对的基准，涵盖受限定位、链式指代检索、路径规划和反事实物理推断四类任务，所有问题均经双阶段验证。<br>
◆ 评测17个先进多模态大模型，最强模型GPT-5.5准确率仅65.85%，所有模型在链式指代检索任务上均低于60%，暴露出明显能力短板。<br>
◆ 通过跳级诊断发现错误既源于单跳内部，也源于中间结果跨跳传递，且早期一旦出错模型极少能纠正并将错误延续至最终答案。<br>
◆ 构建的MSR-9K指令微调数据集在四个开源多模态模型上使Video-MSR准确率稳定提升3.10至7.82个百分点，验证了多跳空间指令数据的有效性。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20859">CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent</a><p>针对现有MLLM视觉智能体将底层视觉API和几何计算直接暴露给模型、导致感知推理计算严重耦合及泛化受限的问题，论文提出深度解耦的认知智能体框架CogSpace，从根本上对齐人类空间认知过程。<br>
◆ 提出Spatial Mirror模块，作为外部交互式构建的度量级3D表征，显式模拟人类心理建模，提供全局一致的物理基础。<br>
◆ 设计一套空间认知原语，抽象掉底层几何操作，形成后续推理所需的空间能力，使智能体以程序化伪代码进行逻辑规划，确定性计算交由执行引擎完成。<br>
◆ 提出运动感知的空间均匀关键帧采样策略，用于最优多视角观测。<br>
◆ 在七个基准上取得SOTA或极具竞争力的结果，多项空间推理任务获得提升。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20497">Nav-RUA: A Robot-Use Agent for Generalized Navigation Tasks</a><p>论文针对室内服务机器人需在无需重训练、不丢失空间知识的前提下统一处理建图、物体回忆、新目标搜索和语言指令导航四类任务的问题，提出无需训练的机器人使用智能体框架Nav-RUA，基于单一冻结视觉语言模型并共享MCP工具服务器与可重载的每场景持久场景图谱。<br>
◆ 方法上以规范坐标系SQLite数据库并行构建两层空间记忆：度量-拓扑层含log-odds占据栅格与广义Voronoi图前沿，语义关键帧层用4D空间哈希RGB-D关键帧并由非阻塞FIFO的VLM工作线程异步标注房间与兴趣点。<br>
◆ 在同一冻结模型DeepSeek-V4.1-Flash上统一四种导航行为，无需按任务微调，且空间记忆可跨会话保留与查询。<br>
◆ 零样本评测中，同一框架在R2R-CE OpenNav-100上达63.0% SR、40.2 SPL（测地NE 3.84米），在100个MP3D ObjectNav回合上达58.0% SR、24.8 SPL。<br>
◆ 顺序ObjectNav运行中，89个回合全部查询了保留的场景图谱，81个回合检查了存储的RGB关键帧，验证了跨任务记忆复用。<br>
◆ 还报告了离线动作预算敏感性、精确结果诊断及平衡的视觉失败审计，以区分真实智能体错误与潜在基准不匹配。</p></td></tr>
</tbody>
</table>

</details>

<h2 id="slam">SLAM</h2>

[查看全部 238 篇 →](./docs/topics/slam.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><p>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24759">FROG: A Field Report on Odometer &amp; Gyroscope Odometry for Automotive Applications</a><p>本文针对轮式里程计长期被视为不准确不可靠的问题，提出并系统评估了仅用单个编码器与三轴陀螺仪融合的OG里程计方法。<br>
◆ 利用超过1000公里实车数据验证，经简单标定后OG里程计平均相对平移误差仅0.39%，以极低计算成本超越多种先进激光雷达（惯性）里程计框架。<br>
◆ 标定结果跨环境、跨年份保持有效，低成本MEMS陀螺仪仅在停车时估计零偏即可接近高端陀螺仪精度。<br>
◆ 将OG里程计集成到两套激光雷达定位流程中，可替代激光雷达里程计完成定位与建图，保持厘米级精度。<br>
◆ 通过雪地漂移故意破坏无滑移假设，发现打滑严重降低里程计精度，但高频地图配准且不将里程计作为强先验时定位仍准确。<br>
◆ 进一步提出融合编码器与加速度计的OGA里程计，采用鲁棒损失的轻量滑窗估计器，显著改善打滑条件下的里程计性能。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22667">TTRG-Planner: A Robust Multi-Story Global Path Planner</a> · <a href="https://eth-pbl.github.io/TTRG-Planner/">代码</a><p>本文针对多楼层大规模环境中现有规划器无法直接处理原始机载SLAM点云、需人工清理的问题，提出结合点云断层扫描与鲁棒采样框架的TTRG-Planner。<br>
◆ 核心方法是通过自动将点云切分为高程层并用通行风险图连接各层，实现跨多楼层的直接全局规划。<br>
◆ 方法创新在于无需手动清理点云即可在原始机载SLAM点云上直接规划，满足危险区域自主作业需求。<br>
◆ 仿真验证表明，无噪声环境下成功率≥97%，与最佳基线持平。<br>
◆ 关键优势是在含噪点云中成功率仍保持&gt;70%，而现有方法完全失效。<br>
◆ 真实世界实验验证了仅用机载LiDAR、深度相机和IMU构建的点云即可完成多楼层规划与执行。</p></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2612.20116">Cone-LIO: Cone Casting for Dynamic Point Removal in LiDAR-Inertial Odometry in Urban Environments</a> · <a href="https://github.com/hku-mars/Cone-LIO">代码</a><p>本文针对动态城市环境中传统LiDAR-惯性里程计依赖静态环境假设而失效的问题，提出Cone-LIO，通过在位姿估计前检测并移除动态点来提升系统鲁棒性。<br>
◆ 核心思想：若某体素曾被观测为自由空间而当前点落入其中，则判定该点为动态点，体素自由状态由激光束穿透判定。<br>
◆ 创新点一：利用激光束发散角等物理特性提出Cone Casting，以光束圆锥替代射线投射识别更多自由体素，从而检出并删除更多动态点。<br>
◆ 创新点二：提出Splatting-Casting-Splatting方法实现实时Cone Casting，先将椭圆命中投影至虚拟像面获得圆锥足迹，再投射射线标记粗体素并细化投影，足迹内且位于命中点前方的体素判为自由。<br>
◆ 创新点三：提出Cone Inflation膨胀激光命中区域，结合圆锥几何与体素地图信息保护静态点不被误删。<br>
◆ 实验在三个城市数据集、四种激光雷达上验证，Cone-LIO在实时运行的同时精度位居对比LIO方法前列，代码将开源。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2603.15471">On the Derivation of Tightly-Coupled LiDAR-Inertial Odometry with VoxelMap</a><p>本文针对紧耦合激光雷达惯性里程计缺乏清晰统一数学推导的问题，在迭代误差状态卡尔曼滤波框架下采用VoxelMap表示给出了简洁完整的数学形式化。<br>
◆ 论文不提出新算法，而是提供自包含的推导，统一了几何建模与概率状态估计的表述。<br>
◆ 采用一致的符号体系和显式公式，使系统架构与估计原理的数学关系更加清晰透明。<br>
◆ 推导在迭代误差状态卡尔曼滤波框架内完成，明确了VoxelMap表示下紧耦合融合的数学结构。<br>
◆ 文档定位为技术参考与入门材料，帮助读者建立对该系统架构和估计原理的基础理解。</p></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2611.35334">MVSim-SLAM-Bench: A Simulated LiDAR, Visual and Inertial Benchmark with Exact Trajectory and Map Ground Truth</a> · <a href="https://github.com/MOLAorg/mvsim_lio_benchmark">代码</a><p>本文针对真实世界LiDAR惯性里程计基准中参考轨迹本身也是估计值、厘米级误差无法归因的问题，提出MVSim-SLAM-Bench仿真基准，其真值由构造保证精确：轨迹即仿真器输入，地图即传感器观测到的几何。<br>
◆ 构建15个室内外场景、30条轨迹（20.1 km）、5种载体，提供逐点时间戳与语义标签的射线追踪旋转LiDAR、200 Hz运动一致IMU，并成对给出全局/滚动快门、三种LiDAR模型和三级噪声（含真实误差模型）变体。<br>
◆ 额外加入双目、鱼眼相机及依天空可见度变化的RTK与单点GNSS接收机，LiDAR与IMU数据保持一致。<br>
◆ 评测8种纯LiDAR与LIO、5种VIO和2种LVIO配置；真实误差模型使三种LIO的APE增大约三分之一但排名变化不大，去畸变可吸收大部分滚动快门影响。<br>
◆ 多数LIO失败集中在开阔场地和隧道，且依赖随机抽样，此时最佳双目VIO（其他场景精度低数倍）反而更优；LVIO能恢复慢速隧道运行但无法应对开阔场地。<br>
◆ 数据与工具已在GitHub开源。</p></td></tr>
<tr><td>2026.12.05</td><td><a href="https://arxiv.org/pdf/2612.08793">LIVIO: A High-Precision Lidar-Visual-Inertial Odometry via Filtering and Optimization</a><p>本文提出LIVIO——一种融合滤波与优化的激光-视觉-惯性状态估计系统，以解决高精度鲁棒定位问题，由基于迭代误差状态卡尔曼滤波的激光惯性子系统（LIS）和基于非线性优化的视觉惯性子系统（VIS）组成。<br>
◆ LIS预测阶段采用中点积分方法获取离散状态并传播协方差，显著提升位姿估计精度；更新阶段结合正态分布变换配准与子地图实现高效地图匹配，降低耗时。<br>
◆ VIS将LIS里程计作为先验约束融入因子图，提升定位精度。<br>
◆ 提出新颖的特征速度因子，在相机坐标系3D速度与归一化平面投影2D速度之间建立几何约束，通过物理运动一致性有效抑制定位漂移。<br>
◆ 在公开及自采数据集上验证，所有数据集相对位姿误差低于0.253米、耗时低于60毫秒，几乎全部评估场景中优于现有先进定位系统。<br>
◆ 实验表明LIVIO具有高精度、鲁棒、实时性强和高度适用性的特点。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05393">UC-SLAM: A Multimodal SLAM Framework Integrating 4-D Millimeter-Wave Radar and LiDAR for Adverse Weather and Complex Road Conditions</a><p>本文针对复合恶劣天气、低光照与路面冲击共同导致几何、视觉和惯性测量退化的问题，提出环境自适应多传感器SLAM系统UC-SLAM，通过三项协同的雷达—激光雷达可靠性机制提升定位与建图鲁棒性。<br>
◆ 提出统一除雪策略USP，赋予距离一致的静态雷达支持对多普勒运动剔除和自由空间/孤立点剔除的一票否决优先权，再用帧级防护机制调控生成的点集。<br>
◆ 提出残差-only雷达平面细化RAPR，将雷达支持与激光雷达平面法向融合用于位姿残差评估，同时在持久地图中保留激光雷达导出的平面参数。<br>
◆ 提出天气自适应雷达加权WARW，依据静态回波比例推导自质量因子来缩放雷达残差，当静态支持不足时将雷达影响降至数值下限。<br>
◆ 利用视觉语言模型VLM从RGB图像中选择场景相关的传感器配置，实现环境自适应。<br>
◆ 在14个DIDLM序列和6个NTU4DRadLM常规场景序列上评估，DIDLM上平均平移ATE RMSE为7.86米，优于Fast-LiVO2的9.32米，且雨天场景建图更清晰。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2611.40722">FAST-LIVO-RS:Rolling-Shutter Aware LiDAR-Inertial-Visual Odometry</a><p>本文针对卷帘快门图像在全局快门假设下处理时产生的行相关几何不一致问题，提出FAST-LIVO-RS——一种感知卷帘快门的直接法激光惯性视觉里程计系统，通过行时间建模提升快速运动下的鲁棒性与优化质量。<br>
◆ 提出自适应状态增广机制，在顺序误差状态迭代卡尔曼滤波的IMU传播过程中，依据估计的角加速度和线加速度动态插入克隆状态，构建运动自适应的分段线性轨迹近似以刻画帧内运动。<br>
◆ 设计行一致直接视觉更新，通过固定点行时间投影与雅可比分配至克隆段端点，确保每个光度残差在正确的行对应相机位姿处线性化。<br>
◆ 提出卷帘快门一致的视觉地图管理，使面片维护与参考帧更新遵循行相关卷帘几何，而非单一末端位姿假设。<br>
◆ 在自采卷帘快门数据集和四个GrandTour任务上评估，并与同步卷帘/全局快门相机对比及进行三维重建。<br>
◆ 实验表明行时间建模提升了卷帘序列上的鲁棒性，定位与重建质量与使用同步全局快门相机的FAST-LIVO2相当。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.40511">DALIO: Degeneracy-Aware, Efficient LiDAR-Inertial Odometry with Adaptive Multi-Resolution Mapping</a><p>本文针对现有LiDAR-惯性里程计在不同环境中计算冗余大、退化场景下稳定性不足的问题，提出DALIO框架，以“按需计算”理念实现鲁棒且高效的定位。<br>
◆ 提出退化感知的批量选择模块，根据环境约束的实时评估动态调整扫描配准所用点数，在保证精度的同时降低计算量。<br>
◆ 设计退化抑制方法，过滤约束较弱方向上的测量影响，防止退化模式下的噪声污染状态更新，提升估计稳定性。<br>
◆ 采用MultiMap自适应多分辨率建图策略，保留关键原始点数据并选择性细化地图分辨率，有效降低内存占用，兼顾大尺度与小尺度场景的定位精度。<br>
◆ 在公开数据集、多种无人机平台及资源受限嵌入式系统上验证，定位精度与FAST-LIO2相当，运行时间最多降低68%，并在多种硬件上保持实时性能。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41363">LP-LIL: Tightly-Coupled LiDAR-Inertial Localization on Prior Maps with Landmark-Pair Global Relocalization</a><p>本文针对无初始位姿时先验地图全局定位慢且不可靠、离开地图区域后漂移导致无法恢复地图约束的问题，提出紧耦合激光惯性定位系统LP-LIL。<br>
◆ 采用迭代误差状态卡尔曼滤波紧耦合融合IMU与扫描匹配测量，实现高精度局部定位。<br>
◆ 当先验地图约束不足时切换为激光惯性里程计，重新进入地图区域后通过地标对全局重定位恢复地图约束。<br>
◆ 地标对重定位器结合地标对相对几何与各地标关联多平面法向量，降低匹配歧义。<br>
◆ 在六个完整建图序列上达到厘米级精度，位置RMSE较松耦合方法降低40.5%。<br>
◆ 在含13次离开建图区域的六个序列中均成功恢复先验地图约束；全局重定位成功率由67.9%提升至95.5%，且存储与处理开销更低。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.40248">Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking</a><p>论文针对人形机器人全身运动跟踪器缺乏开放、可复现与实机验证的问题，提出并开源了面向Unitree G1的Holosoma-Tracker训练与部署方案。<br>
◆ 开放性：仅使用五个公开数据集约850小时运动数据训练，并公开代码、检查点与评估协议。<br>
◆ 可复现性：采用单一固定协议，在相同条件下统一评估自研跟踪器与九个已发布基线。<br>
◆ 可部署性：在真实机器人上完成动捕与跨操作员、跨任务遥操作实验验证。<br>
◆ 局部版本Holosoma-Local支持高吞吐遥操作，测试任务成功率高；全局版本Holosoma-Global额外利用机器人世界位姿，实机上将以动捕和激光惯性里程计下的根漂移分别降低约十倍和五倍。<br>
◆ 训练配方具有通用性，除PPO外还可用离策略FastSAC和基于世界模型的SuperMimic训练跟踪器。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.13528">GEMOR-GS: Global Extrinsic-calibration-refined Mapping and Online Relocalization for 3D Gaussian-Splatting SLAM</a><p>本文提出GEMOR-GS，面向LiDAR-惯性-视觉SLAM构建几何准确、全局精炼且可重入的3D高斯泼溅地图。<br>
◆ 先利用专用标定段离线估计LiDAR-相机外参，并在后续在线与离线流程中复用，以提升建图几何一致性。<br>
◆ 在标定几何下，以门控可微渲染和LiDAR投影联合目标交替优化关键帧位姿与高斯参数。<br>
◆ 最终解除在线约束，从精炼后的关键帧结构重建全局地图，实现全局一致的3DGS表达。<br>
◆ 跟踪丢失后，通过XFeat旁路地图、RANSAC-PnP粗定位和高斯RGB-D warp精化，实现基于3DGS地图的在线重定位。<br>
实验表明离线重建较在线地图提升14.3至19.9 dB，PSNR较Gaussian-LIC2约提升9 dB，重定位成功率达86至100%，验证了其几何精度、外观保真和可重入性。</p></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2512.01753">AgriLiRa4D: A Multi-Sensor UAV Dataset for Robust SLAM in Challenging Agricultural Fields</a> · <a href="https://zhan994.github.io/AgriLiRa4D">代码</a><p>本文针对农业无人机多传感器SLAM研究缺乏真实多模态数据集的问题，提出了AgriLiRa4D多模态无人机数据集。<br>
◆ 数据集覆盖平地、丘陵、梯田三类农田及边界与覆盖两种作业模式，构成六组飞行序列。<br>
◆ 提供FINS-RTK高精度真值轨迹，并同步采集3D激光雷达、4D雷达和IMU数据，附完整内外参标定。<br>
◆ 支持低纹理作物、重复纹理、动态植被等真实农业挑战下的SLAM鲁棒性评估。<br>
◆ 基准测试了四种先进多传感器SLAM算法在多种传感器组合下的表现，揭示了序列难度及融合互补传感模态的挑战。<br>
◆ 填补了农业SLAM数据集空白，为农业无人机自主导航研究提供重要基准。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30166">Toward Open Room-Scale Scanning with Consumer LiDAR via Depth-Inertial Odometry</a><p>论文针对消费级LiDAR室内扫描依赖ARKit黑箱、无法追溯误差来源的问题，提出开源可检查的深度-惯性里程计方案Mobile-LIO。<br>
◆ 方法上完全不用ARKit位姿，仅凭手机深度与惯性数据实现室内尺度扫描，各阶段均可检查。<br>
◆ 在七个ScanNet++ iPhone录制上全部完成，与ARKit参考偏差0.2–2.0米，而六个开源LiDAR-惯性估计器42次运行中41次偏差至少4.46米。<br>
◆ iPhone 15 Pro Max上修正版在15次回放中14次跟上传感器，数据集结果基于修正前的估计器。<br>
◆ 与激光扫描网格对比，3米内记录深度中位偏差1–5厘米，ARKit位姿融合地图中位偏差1.8–2.3厘米，Mobile-LIO为8–17厘米。<br>
◆ 借助开源可检查性定位误差来源：最大误差场景中无噪声渲染深度将偏差从1.97米降至0.04米，说明记录深度误差（5–7米处达20–54厘米）与估计器共同作用。<br>
◆ 结论是设备端开放室内扫描可行，但精度尚不及ARKit位姿地图，后者也仅勉强达到USIBD最粗精度等级LOA10。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><details><summary>摘要</summary>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</details></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24759">FROG: A Field Report on Odometer &amp; Gyroscope Odometry for Automotive Applications</a><details><summary>摘要</summary>本文针对轮式里程计长期被视为不准确不可靠的问题，提出并系统评估了仅用单个编码器与三轴陀螺仪融合的OG里程计方法。<br>
◆ 利用超过1000公里实车数据验证，经简单标定后OG里程计平均相对平移误差仅0.39%，以极低计算成本超越多种先进激光雷达（惯性）里程计框架。<br>
◆ 标定结果跨环境、跨年份保持有效，低成本MEMS陀螺仪仅在停车时估计零偏即可接近高端陀螺仪精度。<br>
◆ 将OG里程计集成到两套激光雷达定位流程中，可替代激光雷达里程计完成定位与建图，保持厘米级精度。<br>
◆ 通过雪地漂移故意破坏无滑移假设，发现打滑严重降低里程计精度，但高频地图配准且不将里程计作为强先验时定位仍准确。<br>
◆ 进一步提出融合编码器与加速度计的OGA里程计，采用鲁棒损失的轻量滑窗估计器，显著改善打滑条件下的里程计性能。</details></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22667">TTRG-Planner: A Robust Multi-Story Global Path Planner</a> · <a href="https://eth-pbl.github.io/TTRG-Planner/">代码</a><details><summary>摘要</summary>本文针对多楼层大规模环境中现有规划器无法直接处理原始机载SLAM点云、需人工清理的问题，提出结合点云断层扫描与鲁棒采样框架的TTRG-Planner。<br>
◆ 核心方法是通过自动将点云切分为高程层并用通行风险图连接各层，实现跨多楼层的直接全局规划。<br>
◆ 方法创新在于无需手动清理点云即可在原始机载SLAM点云上直接规划，满足危险区域自主作业需求。<br>
◆ 仿真验证表明，无噪声环境下成功率≥97%，与最佳基线持平。<br>
◆ 关键优势是在含噪点云中成功率仍保持&gt;70%，而现有方法完全失效。<br>
◆ 真实世界实验验证了仅用机载LiDAR、深度相机和IMU构建的点云即可完成多楼层规划与执行。</details></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2612.20116">Cone-LIO: Cone Casting for Dynamic Point Removal in LiDAR-Inertial Odometry in Urban Environments</a> · <a href="https://github.com/hku-mars/Cone-LIO">代码</a><details><summary>摘要</summary>本文针对动态城市环境中传统LiDAR-惯性里程计依赖静态环境假设而失效的问题，提出Cone-LIO，通过在位姿估计前检测并移除动态点来提升系统鲁棒性。<br>
◆ 核心思想：若某体素曾被观测为自由空间而当前点落入其中，则判定该点为动态点，体素自由状态由激光束穿透判定。<br>
◆ 创新点一：利用激光束发散角等物理特性提出Cone Casting，以光束圆锥替代射线投射识别更多自由体素，从而检出并删除更多动态点。<br>
◆ 创新点二：提出Splatting-Casting-Splatting方法实现实时Cone Casting，先将椭圆命中投影至虚拟像面获得圆锥足迹，再投射射线标记粗体素并细化投影，足迹内且位于命中点前方的体素判为自由。<br>
◆ 创新点三：提出Cone Inflation膨胀激光命中区域，结合圆锥几何与体素地图信息保护静态点不被误删。<br>
◆ 实验在三个城市数据集、四种激光雷达上验证，Cone-LIO在实时运行的同时精度位居对比LIO方法前列，代码将开源。</details></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2603.15471">On the Derivation of Tightly-Coupled LiDAR-Inertial Odometry with VoxelMap</a><details><summary>摘要</summary>本文针对紧耦合激光雷达惯性里程计缺乏清晰统一数学推导的问题，在迭代误差状态卡尔曼滤波框架下采用VoxelMap表示给出了简洁完整的数学形式化。<br>
◆ 论文不提出新算法，而是提供自包含的推导，统一了几何建模与概率状态估计的表述。<br>
◆ 采用一致的符号体系和显式公式，使系统架构与估计原理的数学关系更加清晰透明。<br>
◆ 推导在迭代误差状态卡尔曼滤波框架内完成，明确了VoxelMap表示下紧耦合融合的数学结构。<br>
◆ 文档定位为技术参考与入门材料，帮助读者建立对该系统架构和估计原理的基础理解。</details></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2611.35334">MVSim-SLAM-Bench: A Simulated LiDAR, Visual and Inertial Benchmark with Exact Trajectory and Map Ground Truth</a> · <a href="https://github.com/MOLAorg/mvsim_lio_benchmark">代码</a><details><summary>摘要</summary>本文针对真实世界LiDAR惯性里程计基准中参考轨迹本身也是估计值、厘米级误差无法归因的问题，提出MVSim-SLAM-Bench仿真基准，其真值由构造保证精确：轨迹即仿真器输入，地图即传感器观测到的几何。<br>
◆ 构建15个室内外场景、30条轨迹（20.1 km）、5种载体，提供逐点时间戳与语义标签的射线追踪旋转LiDAR、200 Hz运动一致IMU，并成对给出全局/滚动快门、三种LiDAR模型和三级噪声（含真实误差模型）变体。<br>
◆ 额外加入双目、鱼眼相机及依天空可见度变化的RTK与单点GNSS接收机，LiDAR与IMU数据保持一致。<br>
◆ 评测8种纯LiDAR与LIO、5种VIO和2种LVIO配置；真实误差模型使三种LIO的APE增大约三分之一但排名变化不大，去畸变可吸收大部分滚动快门影响。<br>
◆ 多数LIO失败集中在开阔场地和隧道，且依赖随机抽样，此时最佳双目VIO（其他场景精度低数倍）反而更优；LVIO能恢复慢速隧道运行但无法应对开阔场地。<br>
◆ 数据与工具已在GitHub开源。</details></td></tr>
<tr><td>2026.12.05</td><td><a href="https://arxiv.org/pdf/2612.08793">LIVIO: A High-Precision Lidar-Visual-Inertial Odometry via Filtering and Optimization</a><details><summary>摘要</summary>本文提出LIVIO——一种融合滤波与优化的激光-视觉-惯性状态估计系统，以解决高精度鲁棒定位问题，由基于迭代误差状态卡尔曼滤波的激光惯性子系统（LIS）和基于非线性优化的视觉惯性子系统（VIS）组成。<br>
◆ LIS预测阶段采用中点积分方法获取离散状态并传播协方差，显著提升位姿估计精度；更新阶段结合正态分布变换配准与子地图实现高效地图匹配，降低耗时。<br>
◆ VIS将LIS里程计作为先验约束融入因子图，提升定位精度。<br>
◆ 提出新颖的特征速度因子，在相机坐标系3D速度与归一化平面投影2D速度之间建立几何约束，通过物理运动一致性有效抑制定位漂移。<br>
◆ 在公开及自采数据集上验证，所有数据集相对位姿误差低于0.253米、耗时低于60毫秒，几乎全部评估场景中优于现有先进定位系统。<br>
◆ 实验表明LIVIO具有高精度、鲁棒、实时性强和高度适用性的特点。</details></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05393">UC-SLAM: A Multimodal SLAM Framework Integrating 4-D Millimeter-Wave Radar and LiDAR for Adverse Weather and Complex Road Conditions</a><details><summary>摘要</summary>本文针对复合恶劣天气、低光照与路面冲击共同导致几何、视觉和惯性测量退化的问题，提出环境自适应多传感器SLAM系统UC-SLAM，通过三项协同的雷达—激光雷达可靠性机制提升定位与建图鲁棒性。<br>
◆ 提出统一除雪策略USP，赋予距离一致的静态雷达支持对多普勒运动剔除和自由空间/孤立点剔除的一票否决优先权，再用帧级防护机制调控生成的点集。<br>
◆ 提出残差-only雷达平面细化RAPR，将雷达支持与激光雷达平面法向融合用于位姿残差评估，同时在持久地图中保留激光雷达导出的平面参数。<br>
◆ 提出天气自适应雷达加权WARW，依据静态回波比例推导自质量因子来缩放雷达残差，当静态支持不足时将雷达影响降至数值下限。<br>
◆ 利用视觉语言模型VLM从RGB图像中选择场景相关的传感器配置，实现环境自适应。<br>
◆ 在14个DIDLM序列和6个NTU4DRadLM常规场景序列上评估，DIDLM上平均平移ATE RMSE为7.86米，优于Fast-LiVO2的9.32米，且雨天场景建图更清晰。</details></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2611.40722">FAST-LIVO-RS:Rolling-Shutter Aware LiDAR-Inertial-Visual Odometry</a><details><summary>摘要</summary>本文针对卷帘快门图像在全局快门假设下处理时产生的行相关几何不一致问题，提出FAST-LIVO-RS——一种感知卷帘快门的直接法激光惯性视觉里程计系统，通过行时间建模提升快速运动下的鲁棒性与优化质量。<br>
◆ 提出自适应状态增广机制，在顺序误差状态迭代卡尔曼滤波的IMU传播过程中，依据估计的角加速度和线加速度动态插入克隆状态，构建运动自适应的分段线性轨迹近似以刻画帧内运动。<br>
◆ 设计行一致直接视觉更新，通过固定点行时间投影与雅可比分配至克隆段端点，确保每个光度残差在正确的行对应相机位姿处线性化。<br>
◆ 提出卷帘快门一致的视觉地图管理，使面片维护与参考帧更新遵循行相关卷帘几何，而非单一末端位姿假设。<br>
◆ 在自采卷帘快门数据集和四个GrandTour任务上评估，并与同步卷帘/全局快门相机对比及进行三维重建。<br>
◆ 实验表明行时间建模提升了卷帘序列上的鲁棒性，定位与重建质量与使用同步全局快门相机的FAST-LIVO2相当。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.40511">DALIO: Degeneracy-Aware, Efficient LiDAR-Inertial Odometry with Adaptive Multi-Resolution Mapping</a><details><summary>摘要</summary>本文针对现有LiDAR-惯性里程计在不同环境中计算冗余大、退化场景下稳定性不足的问题，提出DALIO框架，以“按需计算”理念实现鲁棒且高效的定位。<br>
◆ 提出退化感知的批量选择模块，根据环境约束的实时评估动态调整扫描配准所用点数，在保证精度的同时降低计算量。<br>
◆ 设计退化抑制方法，过滤约束较弱方向上的测量影响，防止退化模式下的噪声污染状态更新，提升估计稳定性。<br>
◆ 采用MultiMap自适应多分辨率建图策略，保留关键原始点数据并选择性细化地图分辨率，有效降低内存占用，兼顾大尺度与小尺度场景的定位精度。<br>
◆ 在公开数据集、多种无人机平台及资源受限嵌入式系统上验证，定位精度与FAST-LIO2相当，运行时间最多降低68%，并在多种硬件上保持实时性能。</details></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41363">LP-LIL: Tightly-Coupled LiDAR-Inertial Localization on Prior Maps with Landmark-Pair Global Relocalization</a><details><summary>摘要</summary>本文针对无初始位姿时先验地图全局定位慢且不可靠、离开地图区域后漂移导致无法恢复地图约束的问题，提出紧耦合激光惯性定位系统LP-LIL。<br>
◆ 采用迭代误差状态卡尔曼滤波紧耦合融合IMU与扫描匹配测量，实现高精度局部定位。<br>
◆ 当先验地图约束不足时切换为激光惯性里程计，重新进入地图区域后通过地标对全局重定位恢复地图约束。<br>
◆ 地标对重定位器结合地标对相对几何与各地标关联多平面法向量，降低匹配歧义。<br>
◆ 在六个完整建图序列上达到厘米级精度，位置RMSE较松耦合方法降低40.5%。<br>
◆ 在含13次离开建图区域的六个序列中均成功恢复先验地图约束；全局重定位成功率由67.9%提升至95.5%，且存储与处理开销更低。</details></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.40248">Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking</a><details><summary>摘要</summary>论文针对人形机器人全身运动跟踪器缺乏开放、可复现与实机验证的问题，提出并开源了面向Unitree G1的Holosoma-Tracker训练与部署方案。<br>
◆ 开放性：仅使用五个公开数据集约850小时运动数据训练，并公开代码、检查点与评估协议。<br>
◆ 可复现性：采用单一固定协议，在相同条件下统一评估自研跟踪器与九个已发布基线。<br>
◆ 可部署性：在真实机器人上完成动捕与跨操作员、跨任务遥操作实验验证。<br>
◆ 局部版本Holosoma-Local支持高吞吐遥操作，测试任务成功率高；全局版本Holosoma-Global额外利用机器人世界位姿，实机上将以动捕和激光惯性里程计下的根漂移分别降低约十倍和五倍。<br>
◆ 训练配方具有通用性，除PPO外还可用离策略FastSAC和基于世界模型的SuperMimic训练跟踪器。</details></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.13528">GEMOR-GS: Global Extrinsic-calibration-refined Mapping and Online Relocalization for 3D Gaussian-Splatting SLAM</a><details><summary>摘要</summary>本文提出GEMOR-GS，面向LiDAR-惯性-视觉SLAM构建几何准确、全局精炼且可重入的3D高斯泼溅地图。<br>
◆ 先利用专用标定段离线估计LiDAR-相机外参，并在后续在线与离线流程中复用，以提升建图几何一致性。<br>
◆ 在标定几何下，以门控可微渲染和LiDAR投影联合目标交替优化关键帧位姿与高斯参数。<br>
◆ 最终解除在线约束，从精炼后的关键帧结构重建全局地图，实现全局一致的3DGS表达。<br>
◆ 跟踪丢失后，通过XFeat旁路地图、RANSAC-PnP粗定位和高斯RGB-D warp精化，实现基于3DGS地图的在线重定位。<br>
实验表明离线重建较在线地图提升14.3至19.9 dB，PSNR较Gaussian-LIC2约提升9 dB，重定位成功率达86至100%，验证了其几何精度、外观保真和可重入性。</details></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2512.01753">AgriLiRa4D: A Multi-Sensor UAV Dataset for Robust SLAM in Challenging Agricultural Fields</a> · <a href="https://zhan994.github.io/AgriLiRa4D">代码</a><details><summary>摘要</summary>本文针对农业无人机多传感器SLAM研究缺乏真实多模态数据集的问题，提出了AgriLiRa4D多模态无人机数据集。<br>
◆ 数据集覆盖平地、丘陵、梯田三类农田及边界与覆盖两种作业模式，构成六组飞行序列。<br>
◆ 提供FINS-RTK高精度真值轨迹，并同步采集3D激光雷达、4D雷达和IMU数据，附完整内外参标定。<br>
◆ 支持低纹理作物、重复纹理、动态植被等真实农业挑战下的SLAM鲁棒性评估。<br>
◆ 基准测试了四种先进多传感器SLAM算法在多种传感器组合下的表现，揭示了序列难度及融合互补传感模态的挑战。<br>
◆ 填补了农业SLAM数据集空白，为农业无人机自主导航研究提供重要基准。</details></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30166">Toward Open Room-Scale Scanning with Consumer LiDAR via Depth-Inertial Odometry</a><details><summary>摘要</summary>论文针对消费级LiDAR室内扫描依赖ARKit黑箱、无法追溯误差来源的问题，提出开源可检查的深度-惯性里程计方案Mobile-LIO。<br>
◆ 方法上完全不用ARKit位姿，仅凭手机深度与惯性数据实现室内尺度扫描，各阶段均可检查。<br>
◆ 在七个ScanNet++ iPhone录制上全部完成，与ARKit参考偏差0.2–2.0米，而六个开源LiDAR-惯性估计器42次运行中41次偏差至少4.46米。<br>
◆ iPhone 15 Pro Max上修正版在15次回放中14次跟上传感器，数据集结果基于修正前的估计器。<br>
◆ 与激光扫描网格对比，3米内记录深度中位偏差1–5厘米，ARKit位姿融合地图中位偏差1.8–2.3厘米，Mobile-LIO为8–17厘米。<br>
◆ 借助开源可检查性定位误差来源：最大误差场景中无噪声渲染深度将偏差从1.97米降至0.04米，说明记录深度误差（5–7米处达20–54厘米）与估计器共同作用。<br>
◆ 结论是设备端开放室内扫描可行，但精度尚不及ARKit位姿地图，后者也仅勉强达到USIBD最粗精度等级LOA10。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="几何退化与可观测性">几何退化与可观测性</h2>

[查看全部 633 篇 →](./docs/topics/几何退化与可观测性.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26194">InfraGen: Metric-Anchored and Morphology-Consistent Generative 3D Reconstruction of Roadside Infrastructure from Sparse Street-view Images</a><p>针对稀疏街景图像下路侧基础设施重建几何不完整、单视图生成模型尺度缺失与形态不一致的问题，提出无需重训练生成模型和LiDAR输入的测试时优化框架InfraGen，将生成式形状补全与几何约束相结合。<br>
◆ 选取可靠主视图用于SAM3D-Objects初始化，并通过可微多视图渲染对齐生成对象。<br>
◆ 设计视图空间投影对齐与度量空间空间锚定两个互补目标，实现尺度锚定。<br>
◆ 采用共识驱动骨架统一与逐实例多视图一致性验证，将可靠样本结构迁移至形态相似实例。<br>
◆ 在WHU-Infra3D上海、武汉、南京子集（10类2846个对象）上，整体micro平均Chamfer距离由0.1113 m降至0.0767 m，macro由0.1382 m降至0.0729 m。<br>
◆ 重建成功率（CD&lt;0.5 m）由83.59%提升至96.49%，SR@0.1 m由51.65%提升至79.13%，且比已知位姿COLMAP快20.2倍。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><p>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.25570">A Benchmark of Knowing Unknown Things in Multi-Modal Sensor Streams</a><p>针对自动驾驶感知系统难以识别训练分布外目标的问题，本文提出KnUT基准，基于货运自行车多模态传感器采集的动态驾驶场景，统一评估跨模态OoD感知与跟踪能力。<br>
◆ 构建了同步的相机与激光雷达序列数据集，OoD实例在时间与模态间保持一致可识别，突破传统单模态独立帧评估的局限。<br>
◆ 设计三项互补任务：图像像素级OoD检测、点云逐点OoD检测以及OoD实例的时序跟踪，覆盖静态帧与对齐序列。<br>
◆ 数据采集自真实交通流，OoD目标常被其他道路使用者遮挡且处于远距离，更贴近实际安全关键场景。<br>
◆ 公开标注验证集与完整评估代码，测试集标注保密以支持公平基准评测，并对现有OoD方法进行复现给出参考结果。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.25446">ISACMoE: Modality-Specific Expert Adaptation with CSI-Anchored Selective Fusion for Multimodal Wireless Inference</a><p>论文针对车联网与自主机器人中异构预训练通信与感知编码器表征难以融合的问题，提出ISACMoE多模态架构，通过紧凑可训练接口整合冻结的雷达、LiDAR与CSI模型。<br>
◆ 核心创新是将模态特定适配与通信导向融合分离，各模态先经专用残差专家适配再交互。<br>
◆ 以CSI作为参考锚点，选择性检索并融入感知证据，形成统一的通信表征用于信道估计、方向扇区预测和角度推断。<br>
◆ 在Multimodal-Wireless仿真数据集上，该接口在分布内信道与方向扇区推断上优于共享适配方案，含LiDAR配置收益最明显。<br>
◆ 冻结表征探针实验进一步验证了其在角度估计任务上的有效性。<br>
◆ 为复用预训练感知与无线模型实现环境辅助波束管理和信道推断提供了可行基础。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24207">DRUM: Dense Reliability Utilization Module for Robust Autonomous Driving Perception</a> · <a href="https://bellissimo-ai.github.io/DRUM-page/">代码</a><p>论文针对现有BEV融合方法忽视各传感器区域可靠性差异、难以应对遮挡与恶劣天气等退化的问题，提出可靠性感知的DRUM融合框架。<br>
◆ 核心创新是学习空间变化的门控信号，依据相机与LiDAR特征在场景各处的信息量动态调制各模态，而非采用固定融合规则。<br>
◆ 该门控能响应局部传感器退化，增强信息丰富区域并抑制退化观测，使融合表示自适应局部传感器质量。<br>
◆ 在aiMotive上于多样场景、受控极端情况和长距离检测中取得最先进性能。<br>
◆ 在nuScenes上具备竞争力的精度并保持高效融合模块开销，受控退化实验表明门控能选择性响应退化模态。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.21749">Finite-Patch CVO for Sampling-Aware Local Point Cloud Registration</a><p>针对不同视角采样位置与密度差异削弱匹配核响应的问题，论文提出有限面片CVO方法，将每个观测表示为具有局部约束可调代表点的有限面片，使匹配核能通过几何相关位移适应采样偏移。<br>
◆ 方法核心是将观测建模为有限面片，其位移代价将法向容差与切向采样变化解耦，并通过邻域约束引导代表点位移，降低采样不均衡对位姿估计的影响。<br>
◆ 这些代价定义匹配核，并在归一化双向目标中聚合，以平衡两帧扫描间不对称的支持度。<br>
◆ 采用基于位移的信赖域求解器优化该目标，随支持变化控制位姿更新。<br>
◆ 在五个基准上验证，KITTI平均平移误差比第二名低20.6%，ETH3D平均绝对位姿误差低70.5%，且对重采样和区域密度变化更不敏感。<br>
◆ 消融实验中求解器平均目标评估次数比高斯-牛顿减少38.2%，KITTI 04计时扫描中位姿优化速度显著快于二阶G-CVO。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.17126">JoLI: Boosting Driving World Models with LiDAR Supervision</a> · <a href="https://github.com/stephecw/JoLI">代码</a><p>论文针对驾驶世界模型仅依赖图像几何监督、忽视360度LiDAR精确测量的不足，提出JoLI——首个联合生成RGB视频与LiDAR距离图像的开源驾驶世界模型。<br>
◆ 采用双流架构与基于射线的跨模态注意力，利用LiDAR测量提升视频生成，且推理时无需LiDAR输入。<br>
◆ 提出轨迹对齐的AdaLN与基于raxel的条件化，实现空间显式的运动引导。<br>
◆ 设计射线局部坐标系，实现跨模态几何对齐。<br>
◆ 在nuScenes上取得SOTA视频质量与轨迹 adherence，FVD为59，平均ADE较最强基线降低43%。<br>
◆ 在多个驾驶数据集上展现强零样本泛化能力，并具备有竞争力的LiDAR生成性能。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20893">SynHMR: Synergistic Joint-Mesh Modeling for LiDAR-based Human Mesh Reconstruction</a> · <a href="https://github.com/ShiRui1208/SynHMR">代码</a><p>针对LiDAR点云稀疏导致人体网格重建细节丢失、以及传统解耦流程误差传播的问题，本文提出协同关节-网格建模框架SynHMR，实现关节与网格的联合优化。<br>
◆ 将骨骼关节和网格顶点同时初始化为带位置信息的查询，进行协同优化，打破先估关节再建网格的解耦范式。<br>
◆ 设计几何感知Transformer，利用点云特征在关节与顶点查询之间施加注意力机制，通过双向信息交换实现迭代细化。<br>
◆ 提出噪声增强学习策略，在训练中注入扰动关节查询，降低噪声影响并促进关节与网格的双向关联。<br>
◆ 在LiDARHuman26M、SLOPER4D和Human-M3三个数据集上均取得LiDAR人体网格重建的当前最优性能。<br>
◆ 核心创新在于充分利用骨架对网格的拓扑引导与网格对骨架的空间约束，实现二者的协同建模与相互增强。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20769">Learning Contact-Guided Blind Navigation for Humanoid Robots</a><p>本文针对在黑暗、烟雾及透明反光物体等场景下传统外部感知不可靠的问题，提出接触引导的人形机器人盲导航问题，并给出分层师生框架训练基于运动控制器的导航策略。<br>
◆ 训练阶段采用接触门控教师策略，仅在机器人触碰障碍物后才观测该障碍几何信息，同时由特权评论家访问完整障碍地图。<br>
◆ 通过动作监督与潜在表征对齐，将教师策略蒸馏为仅依赖双路二进制手部接触信号的循环学生策略，并进一步进行学生单智能体强化学习。<br>
◆ 仿真中在三种障碍场景下取得92.5%的平均导航成功率，在交互安全性和完成效率上整体优于基线方法。<br>
◆ 在Unitree G1人形机器人上开展真实实验，验证了无需外部障碍测量的接触触发避障与目标恢复能力。</p></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2612.20116">Cone-LIO: Cone Casting for Dynamic Point Removal in LiDAR-Inertial Odometry in Urban Environments</a> · <a href="https://github.com/hku-mars/Cone-LIO">代码</a><p>本文针对动态城市环境中传统LiDAR-惯性里程计依赖静态环境假设而失效的问题，提出Cone-LIO，通过在位姿估计前检测并移除动态点来提升系统鲁棒性。<br>
◆ 核心思想：若某体素曾被观测为自由空间而当前点落入其中，则判定该点为动态点，体素自由状态由激光束穿透判定。<br>
◆ 创新点一：利用激光束发散角等物理特性提出Cone Casting，以光束圆锥替代射线投射识别更多自由体素，从而检出并删除更多动态点。<br>
◆ 创新点二：提出Splatting-Casting-Splatting方法实现实时Cone Casting，先将椭圆命中投影至虚拟像面获得圆锥足迹，再投射射线标记粗体素并细化投影，足迹内且位于命中点前方的体素判为自由。<br>
◆ 创新点三：提出Cone Inflation膨胀激光命中区域，结合圆锥几何与体素地图信息保护静态点不被误删。<br>
◆ 实验在三个城市数据集、四种激光雷达上验证，Cone-LIO在实时运行的同时精度位居对比LIO方法前列，代码将开源。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18174">ZETA-NAV: Zero-Shot Traversability-Aware Navigation for Uncertain Off-Road Environments</a><p>本文针对越野环境中地形多变和未知障碍导致可通行性估计困难的问题，提出零样本可通行性感知导航框架ZETA-NAV，将视觉语言模型与开放词汇语义分割相结合，无需领域特定训练即可估计地形可通行性。<br>
◆ 方法上，利用VLM识别地形类别与可通行性先验，通过开放词汇分割进行空间定位，并与LiDAR观测融合构建导航代价地图。<br>
◆ 引入不确定性驱动的反馈机制，监测规划路径并在检测到不确定区域时重新查询VLM，同时导航过程中动态更新地形词汇表以纳入新识别的类别。<br>
◆ 在六个越野仿真环境中与五个基线方法对比，每种方法150次试验，实现100%成功率、零碰撞，每次运行仅需0.95次VLM重查询，相比固定间隔查询减少90.2%。<br>
◆ 消融实验表明分割质量、VLM预测一致性和历史地形先验的保留均影响导航性能。<br>
◆ 真实世界实验进一步验证了仅使用车载RGB相机和LiDAR即可实现无碰撞导航。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.17894">RigSplat: Joint Scene and Rig Refinement for Multi-Sensor Driving Simulation</a><p>RigSplat针对公开驾驶数据集中位姿误差导致多传感器重建质量下降的问题，提出一种在传感器支架层面联合优化场景、支架运动及相机与激光雷达安装参数的动态高斯模拟器。<br>
◆ 核心方法是将位姿误差建模为支架级共享运动与传感器安装参数，联合细化场景、支架轨迹和相机/激光雷达外参。<br>
◆ 在PandaSet、Argoverse 2和nuScenes上取得最优的留出相机重建效果，激光雷达保真度也具有竞争力。<br>
◆ 支架细化具有泛化性，集成到SplatAD后在三数据集上均提升留出PSNR。<br>
◆ 下游感知实验中，预训练激光雷达检测器在RigSplat渲染上的nuScenes检测分数比SplatAD高2.2至9.3分，无需微调。<br>
◆ 固定相机-激光雷达重建与支架后学习雷达模型，实现相机、激光雷达和雷达统一渲染，雷达检测F1与NeuRadar相当，是首个覆盖三大主要传感器模态的高斯泼溅驾驶模拟器。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.38817">Subterra: An Open-Source Validated Benchmark for GNSS-Denied Tunnel Navigation</a><p>本文提出Subterra，一个面向GNSS拒止隧道导航的开源、经真实数据验证的基准环境，核心贡献在于让基准难度继承真实隧道几何而非人工设计。<br>
◆ 基于GEODE真实LiDAR重建351米扫掠隧道，并发布为MuJoCo环境与Gymnasium兼容POMDP接口。<br>
◆ 集成带噪平面LiDAR、漂移里程计和Unitree B2四足机器人，形成可学习的退化观测导航任务。<br>
◆ 提供可复现的18类199项指标评测套件，重建全局保真度达97.1%，合成LiDAR表面对真实参考误差仅2.46厘米。<br>
◆ 用PPO端到端训练在五个随机种子上取得90.02%±0.01%平均滚动覆盖率，验证基准虽难但可学习。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.36684">Latent Safety Filtering for Humanoid Locomotion Using Hamilton-Jacobi Reachability</a><p>本文针对人形机器人学习型运动控制器缺乏导航安全保障的问题，提出基于Hamilton-Jacobi可达性的学习式安全滤波框架，将视觉观测、LiDAR点云和标称速度指令映射为安全速度指令。<br>
◆ 滤波器采用actor-critic算法训练，actor估计最安全策略，critic评估不同状态下该策略的安全性。<br>
◆ 系统评估了纯视觉、纯LiDAR和多模态三种安全滤波器，均能提升导航安全性。<br>
◆ LiDAR-视觉多模态滤波器表现最佳，取得最高导航成功率、最低碰撞率和最大最小障碍距离，体现互补传感模态的优势。<br>
◆ 通过在真实演示轨迹上微调，框架成功部署于Unitree G1人形机器人，验证了学习式安全滤波与多模态感知用于更安全人形运动的潜力。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2609.26325">Leveraging Vision-Based Point Cloud Map Priors for Camera-Based 3D Object Detection and Online Vectorized HD Mapping</a><p>本文针对相机3D检测与在线矢量高精地图依赖精确几何、受深度歧义限制的问题，提出用视觉点云先验地图增强感知的框架。<br>
◆ 利用Pi3X从历史相机遍历中构建静态点云先验地图，并为每个点附加DINOv3语义特征，无需LiDAR建图。<br>
◆ 运行时通过全局定位检索局部先验块，经稀疏体素骨干编码后在BEV空间与多视角相机特征融合。<br>
◆ 任务特定的稀疏Transformer头从融合表示中预测3D目标与矢量地图元素。<br>
◆ 在Argoverse 2上，视觉先验将强基线CDS从0.287提升至0.299，矢量建图mAP从0.669提升至0.750。<br>
◆ 消融表明DINOv3语义特征对矢量建图尤为重要，证明视觉几何语义先验可作为长期场景记忆且无需LiDAR。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26194">InfraGen: Metric-Anchored and Morphology-Consistent Generative 3D Reconstruction of Roadside Infrastructure from Sparse Street-view Images</a><details><summary>摘要</summary>针对稀疏街景图像下路侧基础设施重建几何不完整、单视图生成模型尺度缺失与形态不一致的问题，提出无需重训练生成模型和LiDAR输入的测试时优化框架InfraGen，将生成式形状补全与几何约束相结合。<br>
◆ 选取可靠主视图用于SAM3D-Objects初始化，并通过可微多视图渲染对齐生成对象。<br>
◆ 设计视图空间投影对齐与度量空间空间锚定两个互补目标，实现尺度锚定。<br>
◆ 采用共识驱动骨架统一与逐实例多视图一致性验证，将可靠样本结构迁移至形态相似实例。<br>
◆ 在WHU-Infra3D上海、武汉、南京子集（10类2846个对象）上，整体micro平均Chamfer距离由0.1113 m降至0.0767 m，macro由0.1382 m降至0.0729 m。<br>
◆ 重建成功率（CD&lt;0.5 m）由83.59%提升至96.49%，SR@0.1 m由51.65%提升至79.13%，且比已知位姿COLMAP快20.2倍。</details></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><details><summary>摘要</summary>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</details></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.25570">A Benchmark of Knowing Unknown Things in Multi-Modal Sensor Streams</a><details><summary>摘要</summary>针对自动驾驶感知系统难以识别训练分布外目标的问题，本文提出KnUT基准，基于货运自行车多模态传感器采集的动态驾驶场景，统一评估跨模态OoD感知与跟踪能力。<br>
◆ 构建了同步的相机与激光雷达序列数据集，OoD实例在时间与模态间保持一致可识别，突破传统单模态独立帧评估的局限。<br>
◆ 设计三项互补任务：图像像素级OoD检测、点云逐点OoD检测以及OoD实例的时序跟踪，覆盖静态帧与对齐序列。<br>
◆ 数据采集自真实交通流，OoD目标常被其他道路使用者遮挡且处于远距离，更贴近实际安全关键场景。<br>
◆ 公开标注验证集与完整评估代码，测试集标注保密以支持公平基准评测，并对现有OoD方法进行复现给出参考结果。</details></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.25446">ISACMoE: Modality-Specific Expert Adaptation with CSI-Anchored Selective Fusion for Multimodal Wireless Inference</a><details><summary>摘要</summary>论文针对车联网与自主机器人中异构预训练通信与感知编码器表征难以融合的问题，提出ISACMoE多模态架构，通过紧凑可训练接口整合冻结的雷达、LiDAR与CSI模型。<br>
◆ 核心创新是将模态特定适配与通信导向融合分离，各模态先经专用残差专家适配再交互。<br>
◆ 以CSI作为参考锚点，选择性检索并融入感知证据，形成统一的通信表征用于信道估计、方向扇区预测和角度推断。<br>
◆ 在Multimodal-Wireless仿真数据集上，该接口在分布内信道与方向扇区推断上优于共享适配方案，含LiDAR配置收益最明显。<br>
◆ 冻结表征探针实验进一步验证了其在角度估计任务上的有效性。<br>
◆ 为复用预训练感知与无线模型实现环境辅助波束管理和信道推断提供了可行基础。</details></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24207">DRUM: Dense Reliability Utilization Module for Robust Autonomous Driving Perception</a> · <a href="https://bellissimo-ai.github.io/DRUM-page/">代码</a><details><summary>摘要</summary>论文针对现有BEV融合方法忽视各传感器区域可靠性差异、难以应对遮挡与恶劣天气等退化的问题，提出可靠性感知的DRUM融合框架。<br>
◆ 核心创新是学习空间变化的门控信号，依据相机与LiDAR特征在场景各处的信息量动态调制各模态，而非采用固定融合规则。<br>
◆ 该门控能响应局部传感器退化，增强信息丰富区域并抑制退化观测，使融合表示自适应局部传感器质量。<br>
◆ 在aiMotive上于多样场景、受控极端情况和长距离检测中取得最先进性能。<br>
◆ 在nuScenes上具备竞争力的精度并保持高效融合模块开销，受控退化实验表明门控能选择性响应退化模态。</details></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.21749">Finite-Patch CVO for Sampling-Aware Local Point Cloud Registration</a><details><summary>摘要</summary>针对不同视角采样位置与密度差异削弱匹配核响应的问题，论文提出有限面片CVO方法，将每个观测表示为具有局部约束可调代表点的有限面片，使匹配核能通过几何相关位移适应采样偏移。<br>
◆ 方法核心是将观测建模为有限面片，其位移代价将法向容差与切向采样变化解耦，并通过邻域约束引导代表点位移，降低采样不均衡对位姿估计的影响。<br>
◆ 这些代价定义匹配核，并在归一化双向目标中聚合，以平衡两帧扫描间不对称的支持度。<br>
◆ 采用基于位移的信赖域求解器优化该目标，随支持变化控制位姿更新。<br>
◆ 在五个基准上验证，KITTI平均平移误差比第二名低20.6%，ETH3D平均绝对位姿误差低70.5%，且对重采样和区域密度变化更不敏感。<br>
◆ 消融实验中求解器平均目标评估次数比高斯-牛顿减少38.2%，KITTI 04计时扫描中位姿优化速度显著快于二阶G-CVO。</details></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.17126">JoLI: Boosting Driving World Models with LiDAR Supervision</a> · <a href="https://github.com/stephecw/JoLI">代码</a><details><summary>摘要</summary>论文针对驾驶世界模型仅依赖图像几何监督、忽视360度LiDAR精确测量的不足，提出JoLI——首个联合生成RGB视频与LiDAR距离图像的开源驾驶世界模型。<br>
◆ 采用双流架构与基于射线的跨模态注意力，利用LiDAR测量提升视频生成，且推理时无需LiDAR输入。<br>
◆ 提出轨迹对齐的AdaLN与基于raxel的条件化，实现空间显式的运动引导。<br>
◆ 设计射线局部坐标系，实现跨模态几何对齐。<br>
◆ 在nuScenes上取得SOTA视频质量与轨迹 adherence，FVD为59，平均ADE较最强基线降低43%。<br>
◆ 在多个驾驶数据集上展现强零样本泛化能力，并具备有竞争力的LiDAR生成性能。</details></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20893">SynHMR: Synergistic Joint-Mesh Modeling for LiDAR-based Human Mesh Reconstruction</a> · <a href="https://github.com/ShiRui1208/SynHMR">代码</a><details><summary>摘要</summary>针对LiDAR点云稀疏导致人体网格重建细节丢失、以及传统解耦流程误差传播的问题，本文提出协同关节-网格建模框架SynHMR，实现关节与网格的联合优化。<br>
◆ 将骨骼关节和网格顶点同时初始化为带位置信息的查询，进行协同优化，打破先估关节再建网格的解耦范式。<br>
◆ 设计几何感知Transformer，利用点云特征在关节与顶点查询之间施加注意力机制，通过双向信息交换实现迭代细化。<br>
◆ 提出噪声增强学习策略，在训练中注入扰动关节查询，降低噪声影响并促进关节与网格的双向关联。<br>
◆ 在LiDARHuman26M、SLOPER4D和Human-M3三个数据集上均取得LiDAR人体网格重建的当前最优性能。<br>
◆ 核心创新在于充分利用骨架对网格的拓扑引导与网格对骨架的空间约束，实现二者的协同建模与相互增强。</details></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20769">Learning Contact-Guided Blind Navigation for Humanoid Robots</a><details><summary>摘要</summary>本文针对在黑暗、烟雾及透明反光物体等场景下传统外部感知不可靠的问题，提出接触引导的人形机器人盲导航问题，并给出分层师生框架训练基于运动控制器的导航策略。<br>
◆ 训练阶段采用接触门控教师策略，仅在机器人触碰障碍物后才观测该障碍几何信息，同时由特权评论家访问完整障碍地图。<br>
◆ 通过动作监督与潜在表征对齐，将教师策略蒸馏为仅依赖双路二进制手部接触信号的循环学生策略，并进一步进行学生单智能体强化学习。<br>
◆ 仿真中在三种障碍场景下取得92.5%的平均导航成功率，在交互安全性和完成效率上整体优于基线方法。<br>
◆ 在Unitree G1人形机器人上开展真实实验，验证了无需外部障碍测量的接触触发避障与目标恢复能力。</details></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2612.20116">Cone-LIO: Cone Casting for Dynamic Point Removal in LiDAR-Inertial Odometry in Urban Environments</a> · <a href="https://github.com/hku-mars/Cone-LIO">代码</a><details><summary>摘要</summary>本文针对动态城市环境中传统LiDAR-惯性里程计依赖静态环境假设而失效的问题，提出Cone-LIO，通过在位姿估计前检测并移除动态点来提升系统鲁棒性。<br>
◆ 核心思想：若某体素曾被观测为自由空间而当前点落入其中，则判定该点为动态点，体素自由状态由激光束穿透判定。<br>
◆ 创新点一：利用激光束发散角等物理特性提出Cone Casting，以光束圆锥替代射线投射识别更多自由体素，从而检出并删除更多动态点。<br>
◆ 创新点二：提出Splatting-Casting-Splatting方法实现实时Cone Casting，先将椭圆命中投影至虚拟像面获得圆锥足迹，再投射射线标记粗体素并细化投影，足迹内且位于命中点前方的体素判为自由。<br>
◆ 创新点三：提出Cone Inflation膨胀激光命中区域，结合圆锥几何与体素地图信息保护静态点不被误删。<br>
◆ 实验在三个城市数据集、四种激光雷达上验证，Cone-LIO在实时运行的同时精度位居对比LIO方法前列，代码将开源。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18174">ZETA-NAV: Zero-Shot Traversability-Aware Navigation for Uncertain Off-Road Environments</a><details><summary>摘要</summary>本文针对越野环境中地形多变和未知障碍导致可通行性估计困难的问题，提出零样本可通行性感知导航框架ZETA-NAV，将视觉语言模型与开放词汇语义分割相结合，无需领域特定训练即可估计地形可通行性。<br>
◆ 方法上，利用VLM识别地形类别与可通行性先验，通过开放词汇分割进行空间定位，并与LiDAR观测融合构建导航代价地图。<br>
◆ 引入不确定性驱动的反馈机制，监测规划路径并在检测到不确定区域时重新查询VLM，同时导航过程中动态更新地形词汇表以纳入新识别的类别。<br>
◆ 在六个越野仿真环境中与五个基线方法对比，每种方法150次试验，实现100%成功率、零碰撞，每次运行仅需0.95次VLM重查询，相比固定间隔查询减少90.2%。<br>
◆ 消融实验表明分割质量、VLM预测一致性和历史地形先验的保留均影响导航性能。<br>
◆ 真实世界实验进一步验证了仅使用车载RGB相机和LiDAR即可实现无碰撞导航。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.17894">RigSplat: Joint Scene and Rig Refinement for Multi-Sensor Driving Simulation</a><details><summary>摘要</summary>RigSplat针对公开驾驶数据集中位姿误差导致多传感器重建质量下降的问题，提出一种在传感器支架层面联合优化场景、支架运动及相机与激光雷达安装参数的动态高斯模拟器。<br>
◆ 核心方法是将位姿误差建模为支架级共享运动与传感器安装参数，联合细化场景、支架轨迹和相机/激光雷达外参。<br>
◆ 在PandaSet、Argoverse 2和nuScenes上取得最优的留出相机重建效果，激光雷达保真度也具有竞争力。<br>
◆ 支架细化具有泛化性，集成到SplatAD后在三数据集上均提升留出PSNR。<br>
◆ 下游感知实验中，预训练激光雷达检测器在RigSplat渲染上的nuScenes检测分数比SplatAD高2.2至9.3分，无需微调。<br>
◆ 固定相机-激光雷达重建与支架后学习雷达模型，实现相机、激光雷达和雷达统一渲染，雷达检测F1与NeuRadar相当，是首个覆盖三大主要传感器模态的高斯泼溅驾驶模拟器。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.38817">Subterra: An Open-Source Validated Benchmark for GNSS-Denied Tunnel Navigation</a><details><summary>摘要</summary>本文提出Subterra，一个面向GNSS拒止隧道导航的开源、经真实数据验证的基准环境，核心贡献在于让基准难度继承真实隧道几何而非人工设计。<br>
◆ 基于GEODE真实LiDAR重建351米扫掠隧道，并发布为MuJoCo环境与Gymnasium兼容POMDP接口。<br>
◆ 集成带噪平面LiDAR、漂移里程计和Unitree B2四足机器人，形成可学习的退化观测导航任务。<br>
◆ 提供可复现的18类199项指标评测套件，重建全局保真度达97.1%，合成LiDAR表面对真实参考误差仅2.46厘米。<br>
◆ 用PPO端到端训练在五个随机种子上取得90.02%±0.01%平均滚动覆盖率，验证基准虽难但可学习。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.36684">Latent Safety Filtering for Humanoid Locomotion Using Hamilton-Jacobi Reachability</a><details><summary>摘要</summary>本文针对人形机器人学习型运动控制器缺乏导航安全保障的问题，提出基于Hamilton-Jacobi可达性的学习式安全滤波框架，将视觉观测、LiDAR点云和标称速度指令映射为安全速度指令。<br>
◆ 滤波器采用actor-critic算法训练，actor估计最安全策略，critic评估不同状态下该策略的安全性。<br>
◆ 系统评估了纯视觉、纯LiDAR和多模态三种安全滤波器，均能提升导航安全性。<br>
◆ LiDAR-视觉多模态滤波器表现最佳，取得最高导航成功率、最低碰撞率和最大最小障碍距离，体现互补传感模态的优势。<br>
◆ 通过在真实演示轨迹上微调，框架成功部署于Unitree G1人形机器人，验证了学习式安全滤波与多模态感知用于更安全人形运动的潜力。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2609.26325">Leveraging Vision-Based Point Cloud Map Priors for Camera-Based 3D Object Detection and Online Vectorized HD Mapping</a><details><summary>摘要</summary>本文针对相机3D检测与在线矢量高精地图依赖精确几何、受深度歧义限制的问题，提出用视觉点云先验地图增强感知的框架。<br>
◆ 利用Pi3X从历史相机遍历中构建静态点云先验地图，并为每个点附加DINOv3语义特征，无需LiDAR建图。<br>
◆ 运行时通过全局定位检索局部先验块，经稀疏体素骨干编码后在BEV空间与多视角相机特征融合。<br>
◆ 任务特定的稀疏Transformer头从融合表示中预测3D目标与矢量地图元素。<br>
◆ 在Argoverse 2上，视觉先验将强基线CDS从0.287提升至0.299，矢量建图mAP从0.669提升至0.750。<br>
◆ 消融表明DINOv3语义特征对矢量建图尤为重要，证明视觉几何语义先验可作为长期场景记忆且无需LiDAR。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="滤波一致性与过度自信">滤波一致性与过度自信</h2>

[查看全部 20 篇 →](./docs/topics/滤波一致性与过度自信.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06255">Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes</a><p>本文针对3DGS SLAM在弱纹理或几何结构退化场景中相机跟踪不可靠的问题，提出CR-GS SLAM联合跟踪器，通过鲁棒G-ICP残差、地图到帧光度项与匀速运动先验的Gauss-Newton优化估计位姿。<br>
◆ 创新性地指出Hessian仅反映约束强度而非可靠性，残差相关时易过度自信，改用图像分块上的聚类鲁棒三明治估计器校正各信息项，降低相关残差方向上的置信度。<br>
◆ 针对整帧共享误差可能逃逸分块统计的问题，引入配准估计与运动先验之间的新息检验加以处理，使各信息源按估计的方向可靠性贡献约束。<br>
◆ 在TUM RGB-D和OpenLORIS数据集上，结构稀疏与自相似环境中ATE RMSE低于多种先进方法。<br>
◆ 在OpenLORIS走廊场景取得最低误差，较GS-ICP SLAM降低最高69%，较Spectral GS-SLAM降低21%。<br>
◆ 校正后的信息使平均归一化估计误差平方（ANEES）降低约2.3倍，同时在笔记本GPU上以27 FPS运行。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2605.30488">CoMo3R-SLAM: Collaborative Monocular Dense SLAM with Learned 3D Reconstruction Priors for Outdoor Multi-Agent Systems</a><p>论文针对户外多机器人团队在重叠有限、参考系独立且单目尺度不确定条件下难以共享稠密地图的问题，提出CoMo3R-SLAM，将学习式前馈三维重建先验置于多智能体协作核心，实现无需深度传感器和预设内参的协作单目稠密SLAM。<br>
◆ 利用稠密点图锚定跨智能体尺度，并提供足够强的对应关系以几何方式验证智能体间连接。<br>
◆ 各智能体仅凭单路RGB流跟踪并融合自身关键帧，协调器基于先验编码器特征检索跨智能体关键帧，并通过双向稠密点图匹配进行验证。<br>
◆ 以闭式求解同步各智能体独立的相似变换基准，并在统一的多人sim(3)图中优化所有关键帧。<br>
◆ 提出面向几何感知分段的位姿-深度交替优化，使智能体间观测同时约束稠密结构与轨迹。<br>
◆ 在Tanks and Tunnels四个场景中的三个取得最低轨迹误差，在Waymo驾驶序列上精度具竞争力，RTX 3080 Ti上约6-8 FPS。<br>
◆ 通过长时间遍历、独立采集的昼夜视频流及最多四智能体团队实验，进一步验证了系统的工作范围。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23595">F-LIVO: A Feature-Level Geometric Measurement Framework for LiDAR-Inertial-Visual Odometry</a><p>本文针对测量级LIVO需持续附加稠密光度块或外观属性带来的存储、关联与更新开销问题，提出F-LIVO——一种基于滤波的LIVO框架，通过视觉点与LiDAR平面之间的特征级点到面约束耦合视觉惯性子系统与激光惯性子系统。<br>
◆ 为在视觉三角化较弱时保持跨模态耦合，利用LiDAR地图经局部平面拟合与射线-平面求交恢复视觉特征深度。<br>
◆ 在LiDAR更新中，依据局部平面可靠性自适应缩放各点到面残差协方差，减少病态表面上的过度自信更新。<br>
◆ 因依赖稀疏几何特征而非持续稠密光度地图属性，该方法保持紧凑的地图表示。<br>
◆ 在多个公开数据集上取得有竞争力且随序列变化的精度，在退化场景中保持连续估计并具有较低累积端到端漂移。<br>
◆ 在评估资源配置下取得最低的平均与峰值CPU占用、最低峰值RSS和最低RSS增长率，而R2LIVE保持更低的平均RSS。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25900">You Should Be Properly Scoring Your Odometry</a><p>论文指出现有里程计评估用RMSE等点指标忽略协方差的问题，提出以严格适当评分规则连同不确定度一起评分的方法。<br>
◆ 严格适当评分规则同时评估估计值与协方差：无协方差时退化为点指标，有协方差时可诊断协方差不一致性。<br>
◆ 协方差编码估计器置信度并加权各方向误差，避免对高不确定方向的高误差过度惩罚。<br>
◆ 提出单边成对检验，无需真值即可暴露两个估计器中至少一个的过度自信。<br>
◆ 开源框架smfeval实现评分规则与检验，并用于地面LiDAR-惯性里程计平移分量的不确定度质量评估。<br>
◆ 在四个滤波器中均发现过度自信，最差案例报告厘米级确定度却对应公里级误差；溯源发现滤波器给LiDAR量测分配了超过其实际携带的新息信息。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23610">PRIMO: Prior-Informed Odometry from Human-Motion Tracking for Humanoid Robots</a> · <a href="https://github.com/Agibot-Spatial-Intelligence/PRIMO">代码</a><p>论文针对仿真训练的人形机器人本体感知里程计面临训练动作分布受限和仿真到现实迁移不可靠的问题，提出PRIMO方法，通过让机器人在仿真中跟踪多样化的重定向人体动作来生成里程计监督，并结合物理与对称性先验的结构化估计器提升泛化能力。<br>
◆ 数据层面：利用人形机器人跟踪重定向人体动作生成里程计监督，使监督信号与部署策略解耦，拓宽训练动作分布。<br>
◆ 模型层面：提出先验知情估计器，用物理和对称性先验约束速度与旋转预测，并设计粗原始上下文通路保留传感器原始信息以增强仿真到现实泛化。<br>
◆ 在统一真机协议下，PRIMO相较最强外部基线在各域指标比较中平均误差降低31.6%至61.7%。<br>
◆ 在两个运动策略版本间，策略专家模型出现对称交叉失效，而跟踪-运动训练将相反策略仿真平均误差降低86.8%至94.6%。<br>
◆ 在真实动态运动中，跟踪-运动训练相较两部署策略并集训练将平均误差降低69.2%至81.7%；先验知情估计器在仿真与真机中均持续优于无约束版本。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2604.17343">CAR-EnKF: A Covariance-Adaptive and Recalibrated Ensemble Kalman Filter Framework</a> · <a href="https://github.com/Shida-Jiang/CAR-EnKF-A-Covariance-Adaptive-and-Recalibrated-Ensemble-Kalman-Filter-Framework">代码</a><p>本文针对传统集合卡尔曼滤波在非线性量测下易过度自信、协方差膨胀仅能间接补救的问题，提出协方差自适应与重校准的CAR-EnKF框架。<br>
◆ 方法上在集合均值更新后对所选卡尔曼增益的协方差效应进行重校准，并引入由量测非线性驱动的半正定协方差补偿。<br>
◆ 采用归一化新息平方反馈律在线自适应调整补偿幅度，重校准与条件回退机制继承自作者此前的非线性卡尔曼滤波框架。<br>
◆ 为随机EnKF和集合变换卡尔曼滤波ETKF分别发展了协方差匹配实现，并设计了EnKF专用的协方差补偿与基于NIS的自适应策略。<br>
◆ 理论上，所得到的修正在线性量测条件下可退化为传统更新，保证了方法的一致性与兼容性。<br>
◆ 在基于特征的SLAM和Lorenz-96实验中，CAR-EnKF的RMSE低于传统EnKF基线，尤其在低量测噪声条件下优势更明显。</p></td></tr>
<tr><td>2026.08.30</td><td><a href="https://arxiv.org/pdf/2608.29720">VeloBins: Learning Velocity and Its Uncertainty via Bins and Error-Conditioned Gaussian Labels for Aerial Inertial Odometry</a><p>针对航空惯性里程计中速度回归难、不确定性估计需独立解码器且易过置信的问题，VeloBins将速度回归重构为离散速度箱分类任务，从箱分布的期望解码速度、方差解码不确定性。<br>
◆ 方法上取消独立不确定性解码器，直接由分类分布同时获得速度与不确定性，简化训练。<br>
◆ 提出误差条件高斯标签监督不确定性，以真实速度为中心、以速度误差为标准差，实现显式不确定性监督。<br>
◆ 在四个航空数据集（含自由机动飞行、27克纳米四旋翼、超21米每秒无人机竞速）上取得全部最低平均误差。<br>
◆ 相比最强基线，速度、相对轨迹、绝对轨迹误差分别降低3-27%、8-40%、6-53%。<br>
◆ 虽未优化NLL损失，却获得最低NLL和最佳滤波器一致性，验证了不确定性监督的有效性。</p></td></tr>
<tr><td>2026.08.30</td><td><a href="https://arxiv.org/pdf/2608.29514">A Sliding Window Filter on the Galilean Group for Consistent Aided Inertial Navigation with Unknown Measurement Delays</a><p>论文针对辅助惯性导航中辅助传感器测量存在未知恒定延迟的问题，提出在伽利略群上联合估计延迟与导航状态的滑动窗口滤波方法。<br>
◆ 将联合估计问题建立在特殊伽利略群上，为运动与时间均存在不确定性的辅助导航提供自然的状态空间结构。<br>
◆ 分析联合延迟与状态估计的可观测性，发现单个延迟测量下模型存在精确对称性：延迟变化可由导航状态变化补偿而测量不变。<br>
◆ 指出逐条处理测量会使虚假信息沿测量雅可比零空间方向泄漏，导致过度自信和不一致的估计；而融合多个时刻的测量可在轨迹信息足够时消除该方向。<br>
◆ 据此设计滑动窗口滤波器，保留短时导航状态历史并在活动窗口内联合施加延迟辅助校正。<br>
◆ 仿真表明不维持足够窗口的估计器会迅速高度不一致，而即使较短的滑动窗口也能通过提供可观测性所需的时间支撑显著提升一致性。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10623">When Your State Estimator Has Lost The Plot: Detecting Estimator Failures Via Spectral Analysis</a><p>论文针对状态估计器在未建模扰动下失效却缺乏有效自省检测的问题，提出一种与传感器无关的自省方法，通过分析近期速度估计的频域功率分布来评估估计器健康状态。<br>
◆ 方法不依赖特定传感器模态，仅对估计器输出的速度信号做频域分析，计算信号功率、频谱带宽和熵等指标。<br>
◆ 在室外飞行数据上验证，涵盖视觉惯性、激光惯性、雷达惯性三种本质不同的里程计框架。<br>
◆ 实验发现健康与退化估计之间在频谱功率上存在一致差异，可检测出51%至58%的标注失效，精确率为60%至84%。<br>
◆ 结果表明简单的频域分析即可作为轻量级自省工具，补充现有鲁棒性技术，适用于真实机器人部署。<br>
◆ 该工作为状态估计器失效检测开辟了频域分析这一有前景的新方向。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.00145">Iterated Invariant EKF for 3D Landmark-Aided Inertial Navigation</a><p>本文针对三维路标辅助惯性导航中经典SO(3)-EKF存在虚假可观性问题、IEKF测量更新不完全满足状态相容性的不足，首次将迭代不变扩展卡尔曼滤波（IterIEKF）形式化并应用于基于路标的惯性三维定位问题。<br>
◆ 将系统动力学建模为李群上的群仿射系统，并首次把IterIEKF框架完整引入路标辅助惯性三维定位。<br>
◆ 通过迭代测量更新，在低噪声条件下保证估计状态停留在观测状态流形上，并将不确定性限制在其切空间内。<br>
◆ 数值仿真表明，该方法在估计精度和一致性两方面均优于经典SO(3)-EKF、迭代SO(3)-EKF和IEKF。<br>
◆ 结果验证了IterIEKF在抑制虚假可观性、提升滤波器一致性方面的有效性，为路标辅助惯性导航提供了新的实用方案。</p></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2606.19307">Observability and Consistency Analysis for Visual-Inertial Navigation with Anchored Feature Parameterizations</a><p>本文研究采用锚定特征参数化的视觉惯性导航系统（VINS）的可观测性与一致性，通过理论分析与仿真及真实实验验证其性能优势。<br>
◆ 证明锚定路标参数化下VINS的不可观测子空间与路标估计状态无关，无需额外修正即可提升估计器一致性。<br>
◆ 发现不可观测子空间仍依赖导航状态估计，因此需额外的强制一致性技术，并提出两种改进方法。<br>
◆ 仿真结果表明，所有采用锚定特征参数化的估计器相比全局参考系下估计特征的算法一致性更优，尤其在特征初始化较差时优势明显。<br>
◆ 在TUM-VI数据集真实实验中，仅使用锚定特征表示即可达到与采用全局特征表示的一致性改进估计器相当的性能。<br>
◆ 总体表明锚定特征参数化对VINS具有显著益处，能有效改善一致性且无需复杂修正。</p></td></tr>
<tr><td>2026.03.13</td><td><a href="https://arxiv.org/pdf/2603.12904">Consistent and Efficient MSCKF-based LiDAR-Inertial Odometry with Inferred Cluster-to-Plane Constraints for UAVs</a><p>本文针对资源受限无人机上现有LiDAR-惯性里程计存在估计不一致与计算瓶颈的问题，提出一种基于MSCKF的一致且高效的紧耦合LIO框架。<br>
◆ 在MSCKF框架内构建由滑动窗口内平面特征推断出的共面约束，并对滑动窗口共面约束施加零空间投影，消除状态向量对特征参数的直接依赖，从而抑制过度自信、提升一致性。<br>
◆ 引入基于体素的并行数据关联方法，并提出一种新颖的紧凑型簇到平面测量模型，该模型无损降低观测维度并显著加速更新过程。<br>
◆ 大量实验表明该方法在一致性与效率之间取得优于多数SOTA的平衡，在退化场景中鲁棒性更强。<br>
◆ 凭借无地图特性实现最低内存占用，并可在NVIDIA Jetson TX2等资源受限嵌入式平台上实时运行。</p></td></tr>
<tr><td>2026.02.22</td><td><a href="https://arxiv.org/pdf/2602.19173">Distributed and Consistent Multi-Robot Visual-Inertial-Ranging Odometry on Lie Groups</a><p>本文针对GPS拒止环境下多机器人协同定位中VIO累积漂移与UWB锚点需预标定、现有方法多局限于单机的问题，提出分布式协同视觉-惯性-测距里程计框架DC-VIRO，将VIO与UWB测量在多机器人间紧耦合融合。<br>
◆ 将锚点位置显式纳入系统状态，解决锚点标定不确定性，实现分布式场景下的锚点自标定。<br>
◆ 利用机器人间通信共享对同一锚点的观测，为协同估计提供额外几何约束。<br>
◆ 在李群上采用右不变误差表述，保持标准VIO的可观测性，确保估计器一致性。<br>
◆ 多机器人仿真结果表明，该方法显著提升定位精度与鲁棒性，并同时完成锚点自标定。</p></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06380">A Consistency-Improved LiDAR-Inertial Bundle Adjustment</a><p>本文针对基于特征的LiDAR SLAM中因特征参数化与估计协方差不一致而导致估计器不一致的问题，提出一种一致性改进的LiDAR-惯性光束法平差方法。<br>
◆ 提出基于立体投影的平面与边缘特征表示方法，并通过可观测性分析验证其与一致性估计器的兼容性。<br>
◆ 采用最大后验估计框架并结合首次估计雅可比，构建LiDAR-惯性光束法平差，以保持系统准确的估计协方差与可观测性。<br>
◆ 将该光束法平差方法应用于LiDAR-惯性里程计系统中，验证其实际集成效果。</p></td></tr>
<tr><td>2026.01.16</td><td><a href="https://arxiv.org/pdf/2205.01980">EqVIO: An Equivariant Filter for Visual Inertial Odometry</a><p>本文针对视觉惯性里程计中滤波器一致性与线性化误差问题，提出一种新的李群对称性并应用等变滤波器实现VIO估计。<br>
◆ 构建了与VIO参考系不变性兼容的新型李群对称性，从而提升了滤波器的一致性。<br>
◆ 无偏IMU动力学具有群仿射性质，使滤波线性化误差仅依赖偏置估计误差与测量噪声。<br>
◆ 视觉测量对该对称性具有等变性，可应用高阶等变输出近似以降低滤波更新方程中的近似误差。<br>
◆ 由此得到的等变滤波器在状态传播中线性化误差更低、输出近似阶数更高，是一致性估计器。<br>
◆ 在EuRoC和UZH FPV数据集上的实验表明，该方法在速度与精度上均优于其他先进VIO算法。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06255">Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes</a><details><summary>摘要</summary>本文针对3DGS SLAM在弱纹理或几何结构退化场景中相机跟踪不可靠的问题，提出CR-GS SLAM联合跟踪器，通过鲁棒G-ICP残差、地图到帧光度项与匀速运动先验的Gauss-Newton优化估计位姿。<br>
◆ 创新性地指出Hessian仅反映约束强度而非可靠性，残差相关时易过度自信，改用图像分块上的聚类鲁棒三明治估计器校正各信息项，降低相关残差方向上的置信度。<br>
◆ 针对整帧共享误差可能逃逸分块统计的问题，引入配准估计与运动先验之间的新息检验加以处理，使各信息源按估计的方向可靠性贡献约束。<br>
◆ 在TUM RGB-D和OpenLORIS数据集上，结构稀疏与自相似环境中ATE RMSE低于多种先进方法。<br>
◆ 在OpenLORIS走廊场景取得最低误差，较GS-ICP SLAM降低最高69%，较Spectral GS-SLAM降低21%。<br>
◆ 校正后的信息使平均归一化估计误差平方（ANEES）降低约2.3倍，同时在笔记本GPU上以27 FPS运行。</details></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2605.30488">CoMo3R-SLAM: Collaborative Monocular Dense SLAM with Learned 3D Reconstruction Priors for Outdoor Multi-Agent Systems</a><details><summary>摘要</summary>论文针对户外多机器人团队在重叠有限、参考系独立且单目尺度不确定条件下难以共享稠密地图的问题，提出CoMo3R-SLAM，将学习式前馈三维重建先验置于多智能体协作核心，实现无需深度传感器和预设内参的协作单目稠密SLAM。<br>
◆ 利用稠密点图锚定跨智能体尺度，并提供足够强的对应关系以几何方式验证智能体间连接。<br>
◆ 各智能体仅凭单路RGB流跟踪并融合自身关键帧，协调器基于先验编码器特征检索跨智能体关键帧，并通过双向稠密点图匹配进行验证。<br>
◆ 以闭式求解同步各智能体独立的相似变换基准，并在统一的多人sim(3)图中优化所有关键帧。<br>
◆ 提出面向几何感知分段的位姿-深度交替优化，使智能体间观测同时约束稠密结构与轨迹。<br>
◆ 在Tanks and Tunnels四个场景中的三个取得最低轨迹误差，在Waymo驾驶序列上精度具竞争力，RTX 3080 Ti上约6-8 FPS。<br>
◆ 通过长时间遍历、独立采集的昼夜视频流及最多四智能体团队实验，进一步验证了系统的工作范围。</details></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23595">F-LIVO: A Feature-Level Geometric Measurement Framework for LiDAR-Inertial-Visual Odometry</a><details><summary>摘要</summary>本文针对测量级LIVO需持续附加稠密光度块或外观属性带来的存储、关联与更新开销问题，提出F-LIVO——一种基于滤波的LIVO框架，通过视觉点与LiDAR平面之间的特征级点到面约束耦合视觉惯性子系统与激光惯性子系统。<br>
◆ 为在视觉三角化较弱时保持跨模态耦合，利用LiDAR地图经局部平面拟合与射线-平面求交恢复视觉特征深度。<br>
◆ 在LiDAR更新中，依据局部平面可靠性自适应缩放各点到面残差协方差，减少病态表面上的过度自信更新。<br>
◆ 因依赖稀疏几何特征而非持续稠密光度地图属性，该方法保持紧凑的地图表示。<br>
◆ 在多个公开数据集上取得有竞争力且随序列变化的精度，在退化场景中保持连续估计并具有较低累积端到端漂移。<br>
◆ 在评估资源配置下取得最低的平均与峰值CPU占用、最低峰值RSS和最低RSS增长率，而R2LIVE保持更低的平均RSS。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25900">You Should Be Properly Scoring Your Odometry</a><details><summary>摘要</summary>论文指出现有里程计评估用RMSE等点指标忽略协方差的问题，提出以严格适当评分规则连同不确定度一起评分的方法。<br>
◆ 严格适当评分规则同时评估估计值与协方差：无协方差时退化为点指标，有协方差时可诊断协方差不一致性。<br>
◆ 协方差编码估计器置信度并加权各方向误差，避免对高不确定方向的高误差过度惩罚。<br>
◆ 提出单边成对检验，无需真值即可暴露两个估计器中至少一个的过度自信。<br>
◆ 开源框架smfeval实现评分规则与检验，并用于地面LiDAR-惯性里程计平移分量的不确定度质量评估。<br>
◆ 在四个滤波器中均发现过度自信，最差案例报告厘米级确定度却对应公里级误差；溯源发现滤波器给LiDAR量测分配了超过其实际携带的新息信息。</details></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23610">PRIMO: Prior-Informed Odometry from Human-Motion Tracking for Humanoid Robots</a> · <a href="https://github.com/Agibot-Spatial-Intelligence/PRIMO">代码</a><details><summary>摘要</summary>论文针对仿真训练的人形机器人本体感知里程计面临训练动作分布受限和仿真到现实迁移不可靠的问题，提出PRIMO方法，通过让机器人在仿真中跟踪多样化的重定向人体动作来生成里程计监督，并结合物理与对称性先验的结构化估计器提升泛化能力。<br>
◆ 数据层面：利用人形机器人跟踪重定向人体动作生成里程计监督，使监督信号与部署策略解耦，拓宽训练动作分布。<br>
◆ 模型层面：提出先验知情估计器，用物理和对称性先验约束速度与旋转预测，并设计粗原始上下文通路保留传感器原始信息以增强仿真到现实泛化。<br>
◆ 在统一真机协议下，PRIMO相较最强外部基线在各域指标比较中平均误差降低31.6%至61.7%。<br>
◆ 在两个运动策略版本间，策略专家模型出现对称交叉失效，而跟踪-运动训练将相反策略仿真平均误差降低86.8%至94.6%。<br>
◆ 在真实动态运动中，跟踪-运动训练相较两部署策略并集训练将平均误差降低69.2%至81.7%；先验知情估计器在仿真与真机中均持续优于无约束版本。</details></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2604.17343">CAR-EnKF: A Covariance-Adaptive and Recalibrated Ensemble Kalman Filter Framework</a> · <a href="https://github.com/Shida-Jiang/CAR-EnKF-A-Covariance-Adaptive-and-Recalibrated-Ensemble-Kalman-Filter-Framework">代码</a><details><summary>摘要</summary>本文针对传统集合卡尔曼滤波在非线性量测下易过度自信、协方差膨胀仅能间接补救的问题，提出协方差自适应与重校准的CAR-EnKF框架。<br>
◆ 方法上在集合均值更新后对所选卡尔曼增益的协方差效应进行重校准，并引入由量测非线性驱动的半正定协方差补偿。<br>
◆ 采用归一化新息平方反馈律在线自适应调整补偿幅度，重校准与条件回退机制继承自作者此前的非线性卡尔曼滤波框架。<br>
◆ 为随机EnKF和集合变换卡尔曼滤波ETKF分别发展了协方差匹配实现，并设计了EnKF专用的协方差补偿与基于NIS的自适应策略。<br>
◆ 理论上，所得到的修正在线性量测条件下可退化为传统更新，保证了方法的一致性与兼容性。<br>
◆ 在基于特征的SLAM和Lorenz-96实验中，CAR-EnKF的RMSE低于传统EnKF基线，尤其在低量测噪声条件下优势更明显。</details></td></tr>
<tr><td>2026.08.30</td><td><a href="https://arxiv.org/pdf/2608.29720">VeloBins: Learning Velocity and Its Uncertainty via Bins and Error-Conditioned Gaussian Labels for Aerial Inertial Odometry</a><details><summary>摘要</summary>针对航空惯性里程计中速度回归难、不确定性估计需独立解码器且易过置信的问题，VeloBins将速度回归重构为离散速度箱分类任务，从箱分布的期望解码速度、方差解码不确定性。<br>
◆ 方法上取消独立不确定性解码器，直接由分类分布同时获得速度与不确定性，简化训练。<br>
◆ 提出误差条件高斯标签监督不确定性，以真实速度为中心、以速度误差为标准差，实现显式不确定性监督。<br>
◆ 在四个航空数据集（含自由机动飞行、27克纳米四旋翼、超21米每秒无人机竞速）上取得全部最低平均误差。<br>
◆ 相比最强基线，速度、相对轨迹、绝对轨迹误差分别降低3-27%、8-40%、6-53%。<br>
◆ 虽未优化NLL损失，却获得最低NLL和最佳滤波器一致性，验证了不确定性监督的有效性。</details></td></tr>
<tr><td>2026.08.30</td><td><a href="https://arxiv.org/pdf/2608.29514">A Sliding Window Filter on the Galilean Group for Consistent Aided Inertial Navigation with Unknown Measurement Delays</a><details><summary>摘要</summary>论文针对辅助惯性导航中辅助传感器测量存在未知恒定延迟的问题，提出在伽利略群上联合估计延迟与导航状态的滑动窗口滤波方法。<br>
◆ 将联合估计问题建立在特殊伽利略群上，为运动与时间均存在不确定性的辅助导航提供自然的状态空间结构。<br>
◆ 分析联合延迟与状态估计的可观测性，发现单个延迟测量下模型存在精确对称性：延迟变化可由导航状态变化补偿而测量不变。<br>
◆ 指出逐条处理测量会使虚假信息沿测量雅可比零空间方向泄漏，导致过度自信和不一致的估计；而融合多个时刻的测量可在轨迹信息足够时消除该方向。<br>
◆ 据此设计滑动窗口滤波器，保留短时导航状态历史并在活动窗口内联合施加延迟辅助校正。<br>
◆ 仿真表明不维持足够窗口的估计器会迅速高度不一致，而即使较短的滑动窗口也能通过提供可观测性所需的时间支撑显著提升一致性。</details></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10623">When Your State Estimator Has Lost The Plot: Detecting Estimator Failures Via Spectral Analysis</a><details><summary>摘要</summary>论文针对状态估计器在未建模扰动下失效却缺乏有效自省检测的问题，提出一种与传感器无关的自省方法，通过分析近期速度估计的频域功率分布来评估估计器健康状态。<br>
◆ 方法不依赖特定传感器模态，仅对估计器输出的速度信号做频域分析，计算信号功率、频谱带宽和熵等指标。<br>
◆ 在室外飞行数据上验证，涵盖视觉惯性、激光惯性、雷达惯性三种本质不同的里程计框架。<br>
◆ 实验发现健康与退化估计之间在频谱功率上存在一致差异，可检测出51%至58%的标注失效，精确率为60%至84%。<br>
◆ 结果表明简单的频域分析即可作为轻量级自省工具，补充现有鲁棒性技术，适用于真实机器人部署。<br>
◆ 该工作为状态估计器失效检测开辟了频域分析这一有前景的新方向。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.00145">Iterated Invariant EKF for 3D Landmark-Aided Inertial Navigation</a><details><summary>摘要</summary>本文针对三维路标辅助惯性导航中经典SO(3)-EKF存在虚假可观性问题、IEKF测量更新不完全满足状态相容性的不足，首次将迭代不变扩展卡尔曼滤波（IterIEKF）形式化并应用于基于路标的惯性三维定位问题。<br>
◆ 将系统动力学建模为李群上的群仿射系统，并首次把IterIEKF框架完整引入路标辅助惯性三维定位。<br>
◆ 通过迭代测量更新，在低噪声条件下保证估计状态停留在观测状态流形上，并将不确定性限制在其切空间内。<br>
◆ 数值仿真表明，该方法在估计精度和一致性两方面均优于经典SO(3)-EKF、迭代SO(3)-EKF和IEKF。<br>
◆ 结果验证了IterIEKF在抑制虚假可观性、提升滤波器一致性方面的有效性，为路标辅助惯性导航提供了新的实用方案。</details></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2606.19307">Observability and Consistency Analysis for Visual-Inertial Navigation with Anchored Feature Parameterizations</a><details><summary>摘要</summary>本文研究采用锚定特征参数化的视觉惯性导航系统（VINS）的可观测性与一致性，通过理论分析与仿真及真实实验验证其性能优势。<br>
◆ 证明锚定路标参数化下VINS的不可观测子空间与路标估计状态无关，无需额外修正即可提升估计器一致性。<br>
◆ 发现不可观测子空间仍依赖导航状态估计，因此需额外的强制一致性技术，并提出两种改进方法。<br>
◆ 仿真结果表明，所有采用锚定特征参数化的估计器相比全局参考系下估计特征的算法一致性更优，尤其在特征初始化较差时优势明显。<br>
◆ 在TUM-VI数据集真实实验中，仅使用锚定特征表示即可达到与采用全局特征表示的一致性改进估计器相当的性能。<br>
◆ 总体表明锚定特征参数化对VINS具有显著益处，能有效改善一致性且无需复杂修正。</details></td></tr>
<tr><td>2026.03.13</td><td><a href="https://arxiv.org/pdf/2603.12904">Consistent and Efficient MSCKF-based LiDAR-Inertial Odometry with Inferred Cluster-to-Plane Constraints for UAVs</a><details><summary>摘要</summary>本文针对资源受限无人机上现有LiDAR-惯性里程计存在估计不一致与计算瓶颈的问题，提出一种基于MSCKF的一致且高效的紧耦合LIO框架。<br>
◆ 在MSCKF框架内构建由滑动窗口内平面特征推断出的共面约束，并对滑动窗口共面约束施加零空间投影，消除状态向量对特征参数的直接依赖，从而抑制过度自信、提升一致性。<br>
◆ 引入基于体素的并行数据关联方法，并提出一种新颖的紧凑型簇到平面测量模型，该模型无损降低观测维度并显著加速更新过程。<br>
◆ 大量实验表明该方法在一致性与效率之间取得优于多数SOTA的平衡，在退化场景中鲁棒性更强。<br>
◆ 凭借无地图特性实现最低内存占用，并可在NVIDIA Jetson TX2等资源受限嵌入式平台上实时运行。</details></td></tr>
<tr><td>2026.02.22</td><td><a href="https://arxiv.org/pdf/2602.19173">Distributed and Consistent Multi-Robot Visual-Inertial-Ranging Odometry on Lie Groups</a><details><summary>摘要</summary>本文针对GPS拒止环境下多机器人协同定位中VIO累积漂移与UWB锚点需预标定、现有方法多局限于单机的问题，提出分布式协同视觉-惯性-测距里程计框架DC-VIRO，将VIO与UWB测量在多机器人间紧耦合融合。<br>
◆ 将锚点位置显式纳入系统状态，解决锚点标定不确定性，实现分布式场景下的锚点自标定。<br>
◆ 利用机器人间通信共享对同一锚点的观测，为协同估计提供额外几何约束。<br>
◆ 在李群上采用右不变误差表述，保持标准VIO的可观测性，确保估计器一致性。<br>
◆ 多机器人仿真结果表明，该方法显著提升定位精度与鲁棒性，并同时完成锚点自标定。</details></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06380">A Consistency-Improved LiDAR-Inertial Bundle Adjustment</a><details><summary>摘要</summary>本文针对基于特征的LiDAR SLAM中因特征参数化与估计协方差不一致而导致估计器不一致的问题，提出一种一致性改进的LiDAR-惯性光束法平差方法。<br>
◆ 提出基于立体投影的平面与边缘特征表示方法，并通过可观测性分析验证其与一致性估计器的兼容性。<br>
◆ 采用最大后验估计框架并结合首次估计雅可比，构建LiDAR-惯性光束法平差，以保持系统准确的估计协方差与可观测性。<br>
◆ 将该光束法平差方法应用于LiDAR-惯性里程计系统中，验证其实际集成效果。</details></td></tr>
<tr><td>2026.01.16</td><td><a href="https://arxiv.org/pdf/2205.01980">EqVIO: An Equivariant Filter for Visual Inertial Odometry</a><details><summary>摘要</summary>本文针对视觉惯性里程计中滤波器一致性与线性化误差问题，提出一种新的李群对称性并应用等变滤波器实现VIO估计。<br>
◆ 构建了与VIO参考系不变性兼容的新型李群对称性，从而提升了滤波器的一致性。<br>
◆ 无偏IMU动力学具有群仿射性质，使滤波线性化误差仅依赖偏置估计误差与测量噪声。<br>
◆ 视觉测量对该对称性具有等变性，可应用高阶等变输出近似以降低滤波更新方程中的近似误差。<br>
◆ 由此得到的等变滤波器在状态传播中线性化误差更低、输出近似阶数更高，是一致性估计器。<br>
◆ 在EuRoC和UZH FPV数据集上的实验表明，该方法在速度与精度上均优于其他先进VIO算法。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="气压辅助导航与高度估计">气压辅助导航与高度估计</h2>

[查看全部 35 篇 →](./docs/topics/气压辅助导航与高度估计.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><p>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14306">WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation</a> · <a href="https://github.com/Hyunho111/WOLF">代码</a><p>WOLF针对轮式编码器缺少横滚和俯仰观测、现有方法依赖假设或轨迹推导地形导致垂直漂移的问题，提出一种单目视觉-轮式里程计，将观测到的地面表面引入轮式预积分。<br>
◆ 利用单目度量深度基础模型在每个关键帧获取地面观测。<br>
◆ 将地面观测表示为沿行驶路径的地面法向场，并用其路径导数将SE(2)轮式增量提升为SE(3)。<br>
◆ 在相同前端与估计器的受控对比中，Complex Urban城市子集平均RPEz较最佳替代配置降低18.3%。<br>
◆ 在两个公开数据集上，其平移误差在评估的VIO和VIWO系统中最低，并可实时运行。<br>
◆ 源代码已开源。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2508.03672">Inland-LOAM: Voxel-Based Structural Semantic LiDAR Odometry and Mapping for Inland Waterway Navigation</a><p>针对内河航运中现有海图缺乏实时细节、传统LiDAR SLAM在水域环境易产生垂直漂移且地图缺乏语义的问题，本文提出面向内河航道的LiDAR SLAM框架Inland-LOAM。<br>
◆ 采用改进的特征提取与水面平面约束，有效抑制垂直方向漂移。<br>
◆ 提出基于体素几何分析的新流程，将三维点云转化为结构化二维语义地图，支持桥梁净空等导航参数的实时计算。<br>
◆ 设计自动化模块提取岸线并导出为轻量级、兼容IENC格式的数据。<br>
◆ 在真实数据集上的评测表明，其定位精度优于现有先进方法，生成的语义地图与岸线与实际环境吻合，为自主导航提供可靠态势感知数据。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34549">CADENCE: Sensor-GroundedWorld-Consistent Gaussian SLAM for Collaborative Mobile Reconstruction</a><p>针对异构设备观测退化与跨设备关联不可靠导致共享高斯地图易被污染的问题，论文提出CADENCE协作高斯SLAM系统，将跨设备匹配发现与“是否及如何更新地图”的决策分离。<br>
◆ 设计传感器锚定的区域记忆，综合外观、相对位姿、重力、气压高度与观测质量对候选同伴区域排序，在未训练房屋上AUROC达0.95至0.97，优于外观检索。<br>
◆ 采用确定性几何验证与可选物理检查决定匹配是否接受，将错误关联率控制在0.5%以下。<br>
◆ 匹配接受后，用基于不同线索的独立置信度分别控制其对位姿约束、几何、外观和记忆的贡献，使颜色不可靠时深度仍可有效利用，八种退化下平均PSNR损失由2.66dB降至1.05dB。<br>
◆ 本地跟踪与建图、验证、网络模块相互隔离，提升系统鲁棒性。<br>
◆ 在十二个留出iPhone扫描上实现平均绝对轨迹误差6.98cm，精化地图的平均渲染质量优于基线。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24310">Proprioceptive Simultaneous Base and Terrain Elevation Estimation for Legged Robot Locomotion</a><p>论文针对视觉退化环境下腿足机器人仅靠本体感知时高度参考漂移的问题，提出将地形作为持久性地标、实时联合估计基座位姿与地形高程的SBEE框架。<br>
◆ 采用左不变扩展卡尔曼滤波进行浮动基座估计，并与栅格高程图双向耦合，形成以地形高程替代地标的类SLAM闭环。<br>
◆ 稳定足端接触时向地图插入带不确定性的高度采样，已建图栅格再作为不确定性加权的高度伪观测反馈，起类似回环约束的作用。<br>
◆ 与接触辅助不变滤波不同，该滤波器直接使用运动学速度测量而不为每条腿增广接触状态，状态维度与腿数无关。<br>
◆ 在MuJoCo四足与双足平台及ANYmal-D GrandTour数据集296米行走中验证，绝对轨迹误差较三种先进本体感知估计器中最优者降低22.1%。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23120">Pressure Drop: Gravity Vector Estimation from a Distributed Barometric Pressure Sensor Array</a><p>论文针对移动机器人SLAM中重力向量依赖间接观测的问题，提出利用分布式气压高度计阵列直接观测重力方向的新方法。<br>
◆ 方法上通过气压高度计测量直接估计重力向量方向，并给出估计噪声的理论分析，用大量实验验证，同时评估传感器间距对估计精度的影响。<br>
◆ 半静态场景下 tilt 估计中位误差达到0.87度。<br>
◆ 与基于IMU的先进方法对比，在高动态场景中性能相当，在加速度计饱和的特定情况下甚至更优。<br>
◆ 额外实验将所提方法集成到ICP算法中，展示了在机器人系统中的潜在应用价值。</p></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2611.19387">Long-Horizon Causal Inertial Odometry in Multistory Buildings</a><p>论文针对多层建筑内电梯/扶梯场景中步态激励消失、短窗惯性里程计输出退化并系统性低估垂直位移的问题，提出长时程因果惯性里程计框架LTCA。<br>
◆ 方法核心是将每1秒惯性窗口压缩为1Hz运动令牌，在60秒有界因果缓存上维持起始事件建立的运动状态，实现长时程建模。<br>
◆ 引入可插拔气压计分支，在线时通过局部差分高度观测为垂直通道提供直接高程约束。<br>
◆ 采用在线/回退配对条件训练，使气压计在训练中正则化两种模式共享的表征，推理时禁用气压计可回退纯惯性模式。<br>
◆ 在自建MSIO九栋建筑基准上，RoNIN和TLIO实例在线时Seen/Unseen的ATE-3D分别为2.83/4.18米和2.44/5.12米。<br>
◆ 禁用气压计回退纯惯性后误差为3.24/4.28米和2.64/5.23米，仍优于所有原生短窗基线，并在公开RoNIN和TLIO基准上得到验证。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03106">A Tightly Coupled Magnetic-Inertial SLAM System for Field Robots</a><p>论文针对GNSS拒止且视觉与激光退化环境下野外机器人定位不可靠的问题，提出MISLAM——一种仅用IMU与九磁强计阵列的紧耦合磁惯性SLAM系统，不依赖外部里程计或平台运动假设。<br>
◆ 方法上将惯性导航模型与局部多项式磁场模型结合用于短期运动估计，并以全局高斯过程磁场模型配合误差状态卡尔曼滤波实现漂移校正。<br>
◆ 在三个室内手持装置数据集上离线评估，总端点闭合误差相较磁惯性里程计降低45.7%至78.0%。<br>
◆ 在弱光条件下视觉惯性里程计失效后MISLAM仍保持跟踪，水平闭合误差为0.332米。<br>
◆ 垂直漂移仍是该系统的局限，但结果支持磁惯性SLAM作为视觉退化条件下机器人传感器套件的互补定位手段。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36454">SVIn+: Multi-Modal Framework for Robust Underwater State Estimation using 3D Sonar, Visual-Inertial, Water-Pressure, and DVL</a> · <a href="https://cmburgul.github.io/projects/svin+/">代码</a><p>本文针对低能见度水下环境中自主水下航行器可靠状态估计的难题，提出多传感器融合框架SVIn+，将IMU、相机、水压传感器、DVL与紧凑型3D声呐统一纳入紧耦合非线性优化。<br>
◆ 在开源视觉惯性SLAM系统SVIn基础上，将水压与DVL测量紧耦合集成进非线性优化，提升估计精度。<br>
◆ 引入分层架构，利用KISS-ICP解耦前端输出作为因子图中的相对位姿因子，在利用3D声呐结构信息的同时保持计算效率。<br>
◆ 通过沉船与珊瑚礁实地部署验证，结果表明该方法有效抑制漂移并保持全局一致性。<br>
◆ 公开代码与数据集，支持水下多模态融合的后续研究。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05546">GR-LIO: A Local Ground-Aware LiDAR-Inertial Odometry System Using Body-to-Ground Height</a><p>本文针对现有LIO系统未充分利用局部地面几何约束的问题，提出一种基于滤波的局部地面感知LIO框架，将局部地面平面几何显式融入状态估计以提升定位精度与计算效率。<br>
◆ 创新性地用机器人朝向与体到地高度参数化局部地面平面，并在状态估计中连续传播该平面。<br>
◆ 基于体到地几何模型实现高效可靠的地面分割，并将地面点通过点到面几何约束融入滤波更新。<br>
◆ 引入平面运动更新，利用传播的局部地面平面作为额外几何约束，有效抑制垂直漂移并提升鲁棒性。<br>
◆ 设计针对初始未知体到地高度的高效初始化策略，并配合在线标定过程持续优化。<br>
◆ 在多个公开基准数据集和自采真实场景数据集上验证，定位精度和计算效率均持续优于代表性LIO方法。</p></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2610.04736">Probabilistic Pedestrian Forecasts from a Handheld Phone: World-Frame Heat Maps, Visual-Inertial Height Drift, and Evaluation without Ground Truth</a><p>论文面向手机单目视觉惯导条件下保持地面参考的行人短期概率预测问题，提出结合检测、射线-平面投影、重力对齐跟踪与U-Net概率热图预测的系统。<br>
◆ 将行人提升至地面并在重力对齐米制帧中跟踪，以逐步概率图输出预测，在SDD和EgoTraj-Bench上训练NLL损失模型。<br>
◆ 发现手持ADVIO中垂直VIO漂移和用户楼层变化会悄然缩放单目地面位置，采用低通滤波高度并固定相机离地高度可避免，但扶梯上存在滞后。<br>
◆ 在SDD和EgoTraj-Bench测试集上，4.8秒时最终预测器较拟合匀速高斯基线分别降低NLL 1.51和1.37 nats。<br>
◆ 无真值时以跟踪器后续原始测量自洽评分，在七个留出片段上1.2、2.4、4.8秒均优于基线，但提升幅度不足开发片段一半。<br>
◆ 探索性分析显示重采样片段会令部分区间包含零，重校准后网络仅在1.2秒显著更优，而用手机自身位姿替代参考位姿时网络优势更大。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.02306">Contact-Constrained Lower-Limb Joint-Offset Calibration for Humanoid Robots</a><p>论文针对人形机器人下肢关节编码器偏移标定依赖外部动捕或标靶的问题，提出仅利用机载关节编码器和骨盆IMU、在静态双足支撑下完成自包含标定的框架，通过最小化正向运动学中脚间变换随姿态变化的离散度求解12维偏移向量。<br>
◆ 方法上将双足固定时脚间变换应恒定作为约束，构建非线性最小二乘问题，并用Hessian特征结构分析揭示平行俯仰轴导致的旋转耦合及可观测性规律。<br>
◆ 针对A3的pitch-roll-yaw关节顺序，指出髋roll与髋yaw激励可降低髋pitch耦合，并用站立姿态膝先验锚定弱俯仰链分解。<br>
◆ 仿真与实机注入测试表明标定一致有效，留出记录上A3足高RMS残差从4.26降至2.20 mm，A2从8.03降至1.43 mm。<br>
◆ 独立LiDAR-惯性参考验证了俯仰耦合通道，去除注入俯仰偏移后腿式里程计垂直漂移向LiDAR轨迹回归。<br>
◆ 结论是少量静态双足站姿即可为充分激励方向提供接触一致修正，但弱俯仰链中个体偏移仍依赖先验。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2601.10814">SurfSLAM: Sim-to-Real Underwater Stereo Reconstruction For Real-Time SLAM</a><p>针对水下图像退化、纹理匮乏及真实立体数据集缺失导致立体深度估计与SLAM困难的问题，本文提出结合仿真数据与自监督微调的Sim-to-Real框架，并构建融合立体相机与IMU、气压计、DVL的实时水下SLAM系统SurfSLAM。<br>
◆ 提出利用仿真数据训练水下立体视差估计网络，并通过自监督微调实现从仿真到真实场景的迁移，克服陆上训练网络难以直接用于水下域的问题。<br>
◆ 构建SurfSLAM实时水下SLAM框架，将学习到的深度预测与立体相机、IMU、气压计和DVL测量融合，提升定位与建图精度。<br>
◆ 采集具有挑战性的真实沉船调查数据集，包含超过24000对立体图像、高质量稠密摄影测量模型及参考轨迹用于评估。<br>
◆ 实验证明所提训练方法能有效改善真实水下数据的立体估计性能，并支持复杂沉船场景的精确轨迹估计与三维重建。</p></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.13254">Attitude Estimation Using Inertial and Barometric Measurements</a><p>本文针对GNSS拒止和高加速飞行条件下IMU无法区分重力加速度与惯性加速度导致倾角估计不可靠的问题，提出利用气压高度计辅助的姿态估计架构，为非线性SO(3)观测器提供垂直运动互补信息。<br>
◆ 设计确定性Riccati观测器级联互补滤波器，在一致可观测条件下保证几乎全局渐近稳定，并保持姿态动力学的几何结构。<br>
◆ 提出在SO(3)×R2上演化的非线性观测器，将IMU测量作为输入、气压计与磁力计测量作为输出统一建模，在放宽的一致可观测条件下保证局部指数稳定。<br>
◆ 通过仿真和真实飞行数据验证，表明气压计辅助估计在最少传感配置下轻量、可靠且有效。<br>
◆ 结果为传统速度测量不可用或退化时提供了一种实用的姿态估计替代方案。</p></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2511.13216">GaRLILEO: Gravity-aligned Radar-Leg-Inertial Enhanced Odometry</a> · <a href="https://garlileo.github.io/GaRLILEO">代码</a><p>针对足式机器人传统里程计在楼梯、斜坡等复杂地形中因接触冲击和俯仰横滚估计不准导致垂直漂移，且现有视觉/激光方法在稀疏或重复场景易退化的问题，本文提出GaRLILEO——一种重力对齐的连续时间雷达-腿部-惯性里程计框架。<br>
◆ 利用SoC雷达多普勒与腿部运动学信息构建连续时间自速度样条，将速度与IMU解耦，实现无缝传感器融合并抑制里程计畸变。<br>
◆ 提出新颖的软S2约束重力因子，在不依赖激光雷达或相机的情况下可靠估计重力向量，提升垂直位姿精度。<br>
◆ 在自采集的多样室内外真实数据集上评估，在楼梯和斜坡的垂直里程计估计中达到当前最优精度。<br>
◆ 开源数据集与算法以促进足式机器人里程计与SLAM研究。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><details><summary>摘要</summary>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</details></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14306">WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation</a> · <a href="https://github.com/Hyunho111/WOLF">代码</a><details><summary>摘要</summary>WOLF针对轮式编码器缺少横滚和俯仰观测、现有方法依赖假设或轨迹推导地形导致垂直漂移的问题，提出一种单目视觉-轮式里程计，将观测到的地面表面引入轮式预积分。<br>
◆ 利用单目度量深度基础模型在每个关键帧获取地面观测。<br>
◆ 将地面观测表示为沿行驶路径的地面法向场，并用其路径导数将SE(2)轮式增量提升为SE(3)。<br>
◆ 在相同前端与估计器的受控对比中，Complex Urban城市子集平均RPEz较最佳替代配置降低18.3%。<br>
◆ 在两个公开数据集上，其平移误差在评估的VIO和VIWO系统中最低，并可实时运行。<br>
◆ 源代码已开源。</details></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2508.03672">Inland-LOAM: Voxel-Based Structural Semantic LiDAR Odometry and Mapping for Inland Waterway Navigation</a><details><summary>摘要</summary>针对内河航运中现有海图缺乏实时细节、传统LiDAR SLAM在水域环境易产生垂直漂移且地图缺乏语义的问题，本文提出面向内河航道的LiDAR SLAM框架Inland-LOAM。<br>
◆ 采用改进的特征提取与水面平面约束，有效抑制垂直方向漂移。<br>
◆ 提出基于体素几何分析的新流程，将三维点云转化为结构化二维语义地图，支持桥梁净空等导航参数的实时计算。<br>
◆ 设计自动化模块提取岸线并导出为轻量级、兼容IENC格式的数据。<br>
◆ 在真实数据集上的评测表明，其定位精度优于现有先进方法，生成的语义地图与岸线与实际环境吻合，为自主导航提供可靠态势感知数据。</details></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34549">CADENCE: Sensor-GroundedWorld-Consistent Gaussian SLAM for Collaborative Mobile Reconstruction</a><details><summary>摘要</summary>针对异构设备观测退化与跨设备关联不可靠导致共享高斯地图易被污染的问题，论文提出CADENCE协作高斯SLAM系统，将跨设备匹配发现与“是否及如何更新地图”的决策分离。<br>
◆ 设计传感器锚定的区域记忆，综合外观、相对位姿、重力、气压高度与观测质量对候选同伴区域排序，在未训练房屋上AUROC达0.95至0.97，优于外观检索。<br>
◆ 采用确定性几何验证与可选物理检查决定匹配是否接受，将错误关联率控制在0.5%以下。<br>
◆ 匹配接受后，用基于不同线索的独立置信度分别控制其对位姿约束、几何、外观和记忆的贡献，使颜色不可靠时深度仍可有效利用，八种退化下平均PSNR损失由2.66dB降至1.05dB。<br>
◆ 本地跟踪与建图、验证、网络模块相互隔离，提升系统鲁棒性。<br>
◆ 在十二个留出iPhone扫描上实现平均绝对轨迹误差6.98cm，精化地图的平均渲染质量优于基线。</details></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24310">Proprioceptive Simultaneous Base and Terrain Elevation Estimation for Legged Robot Locomotion</a><details><summary>摘要</summary>论文针对视觉退化环境下腿足机器人仅靠本体感知时高度参考漂移的问题，提出将地形作为持久性地标、实时联合估计基座位姿与地形高程的SBEE框架。<br>
◆ 采用左不变扩展卡尔曼滤波进行浮动基座估计，并与栅格高程图双向耦合，形成以地形高程替代地标的类SLAM闭环。<br>
◆ 稳定足端接触时向地图插入带不确定性的高度采样，已建图栅格再作为不确定性加权的高度伪观测反馈，起类似回环约束的作用。<br>
◆ 与接触辅助不变滤波不同，该滤波器直接使用运动学速度测量而不为每条腿增广接触状态，状态维度与腿数无关。<br>
◆ 在MuJoCo四足与双足平台及ANYmal-D GrandTour数据集296米行走中验证，绝对轨迹误差较三种先进本体感知估计器中最优者降低22.1%。</details></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23120">Pressure Drop: Gravity Vector Estimation from a Distributed Barometric Pressure Sensor Array</a><details><summary>摘要</summary>论文针对移动机器人SLAM中重力向量依赖间接观测的问题，提出利用分布式气压高度计阵列直接观测重力方向的新方法。<br>
◆ 方法上通过气压高度计测量直接估计重力向量方向，并给出估计噪声的理论分析，用大量实验验证，同时评估传感器间距对估计精度的影响。<br>
◆ 半静态场景下 tilt 估计中位误差达到0.87度。<br>
◆ 与基于IMU的先进方法对比，在高动态场景中性能相当，在加速度计饱和的特定情况下甚至更优。<br>
◆ 额外实验将所提方法集成到ICP算法中，展示了在机器人系统中的潜在应用价值。</details></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2611.19387">Long-Horizon Causal Inertial Odometry in Multistory Buildings</a><details><summary>摘要</summary>论文针对多层建筑内电梯/扶梯场景中步态激励消失、短窗惯性里程计输出退化并系统性低估垂直位移的问题，提出长时程因果惯性里程计框架LTCA。<br>
◆ 方法核心是将每1秒惯性窗口压缩为1Hz运动令牌，在60秒有界因果缓存上维持起始事件建立的运动状态，实现长时程建模。<br>
◆ 引入可插拔气压计分支，在线时通过局部差分高度观测为垂直通道提供直接高程约束。<br>
◆ 采用在线/回退配对条件训练，使气压计在训练中正则化两种模式共享的表征，推理时禁用气压计可回退纯惯性模式。<br>
◆ 在自建MSIO九栋建筑基准上，RoNIN和TLIO实例在线时Seen/Unseen的ATE-3D分别为2.83/4.18米和2.44/5.12米。<br>
◆ 禁用气压计回退纯惯性后误差为3.24/4.28米和2.64/5.23米，仍优于所有原生短窗基线，并在公开RoNIN和TLIO基准上得到验证。</details></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03106">A Tightly Coupled Magnetic-Inertial SLAM System for Field Robots</a><details><summary>摘要</summary>论文针对GNSS拒止且视觉与激光退化环境下野外机器人定位不可靠的问题，提出MISLAM——一种仅用IMU与九磁强计阵列的紧耦合磁惯性SLAM系统，不依赖外部里程计或平台运动假设。<br>
◆ 方法上将惯性导航模型与局部多项式磁场模型结合用于短期运动估计，并以全局高斯过程磁场模型配合误差状态卡尔曼滤波实现漂移校正。<br>
◆ 在三个室内手持装置数据集上离线评估，总端点闭合误差相较磁惯性里程计降低45.7%至78.0%。<br>
◆ 在弱光条件下视觉惯性里程计失效后MISLAM仍保持跟踪，水平闭合误差为0.332米。<br>
◆ 垂直漂移仍是该系统的局限，但结果支持磁惯性SLAM作为视觉退化条件下机器人传感器套件的互补定位手段。</details></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36454">SVIn+: Multi-Modal Framework for Robust Underwater State Estimation using 3D Sonar, Visual-Inertial, Water-Pressure, and DVL</a> · <a href="https://cmburgul.github.io/projects/svin+/">代码</a><details><summary>摘要</summary>本文针对低能见度水下环境中自主水下航行器可靠状态估计的难题，提出多传感器融合框架SVIn+，将IMU、相机、水压传感器、DVL与紧凑型3D声呐统一纳入紧耦合非线性优化。<br>
◆ 在开源视觉惯性SLAM系统SVIn基础上，将水压与DVL测量紧耦合集成进非线性优化，提升估计精度。<br>
◆ 引入分层架构，利用KISS-ICP解耦前端输出作为因子图中的相对位姿因子，在利用3D声呐结构信息的同时保持计算效率。<br>
◆ 通过沉船与珊瑚礁实地部署验证，结果表明该方法有效抑制漂移并保持全局一致性。<br>
◆ 公开代码与数据集，支持水下多模态融合的后续研究。</details></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05546">GR-LIO: A Local Ground-Aware LiDAR-Inertial Odometry System Using Body-to-Ground Height</a><details><summary>摘要</summary>本文针对现有LIO系统未充分利用局部地面几何约束的问题，提出一种基于滤波的局部地面感知LIO框架，将局部地面平面几何显式融入状态估计以提升定位精度与计算效率。<br>
◆ 创新性地用机器人朝向与体到地高度参数化局部地面平面，并在状态估计中连续传播该平面。<br>
◆ 基于体到地几何模型实现高效可靠的地面分割，并将地面点通过点到面几何约束融入滤波更新。<br>
◆ 引入平面运动更新，利用传播的局部地面平面作为额外几何约束，有效抑制垂直漂移并提升鲁棒性。<br>
◆ 设计针对初始未知体到地高度的高效初始化策略，并配合在线标定过程持续优化。<br>
◆ 在多个公开基准数据集和自采真实场景数据集上验证，定位精度和计算效率均持续优于代表性LIO方法。</details></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2610.04736">Probabilistic Pedestrian Forecasts from a Handheld Phone: World-Frame Heat Maps, Visual-Inertial Height Drift, and Evaluation without Ground Truth</a><details><summary>摘要</summary>论文面向手机单目视觉惯导条件下保持地面参考的行人短期概率预测问题，提出结合检测、射线-平面投影、重力对齐跟踪与U-Net概率热图预测的系统。<br>
◆ 将行人提升至地面并在重力对齐米制帧中跟踪，以逐步概率图输出预测，在SDD和EgoTraj-Bench上训练NLL损失模型。<br>
◆ 发现手持ADVIO中垂直VIO漂移和用户楼层变化会悄然缩放单目地面位置，采用低通滤波高度并固定相机离地高度可避免，但扶梯上存在滞后。<br>
◆ 在SDD和EgoTraj-Bench测试集上，4.8秒时最终预测器较拟合匀速高斯基线分别降低NLL 1.51和1.37 nats。<br>
◆ 无真值时以跟踪器后续原始测量自洽评分，在七个留出片段上1.2、2.4、4.8秒均优于基线，但提升幅度不足开发片段一半。<br>
◆ 探索性分析显示重采样片段会令部分区间包含零，重校准后网络仅在1.2秒显著更优，而用手机自身位姿替代参考位姿时网络优势更大。</details></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.02306">Contact-Constrained Lower-Limb Joint-Offset Calibration for Humanoid Robots</a><details><summary>摘要</summary>论文针对人形机器人下肢关节编码器偏移标定依赖外部动捕或标靶的问题，提出仅利用机载关节编码器和骨盆IMU、在静态双足支撑下完成自包含标定的框架，通过最小化正向运动学中脚间变换随姿态变化的离散度求解12维偏移向量。<br>
◆ 方法上将双足固定时脚间变换应恒定作为约束，构建非线性最小二乘问题，并用Hessian特征结构分析揭示平行俯仰轴导致的旋转耦合及可观测性规律。<br>
◆ 针对A3的pitch-roll-yaw关节顺序，指出髋roll与髋yaw激励可降低髋pitch耦合，并用站立姿态膝先验锚定弱俯仰链分解。<br>
◆ 仿真与实机注入测试表明标定一致有效，留出记录上A3足高RMS残差从4.26降至2.20 mm，A2从8.03降至1.43 mm。<br>
◆ 独立LiDAR-惯性参考验证了俯仰耦合通道，去除注入俯仰偏移后腿式里程计垂直漂移向LiDAR轨迹回归。<br>
◆ 结论是少量静态双足站姿即可为充分激励方向提供接触一致修正，但弱俯仰链中个体偏移仍依赖先验。</details></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2601.10814">SurfSLAM: Sim-to-Real Underwater Stereo Reconstruction For Real-Time SLAM</a><details><summary>摘要</summary>针对水下图像退化、纹理匮乏及真实立体数据集缺失导致立体深度估计与SLAM困难的问题，本文提出结合仿真数据与自监督微调的Sim-to-Real框架，并构建融合立体相机与IMU、气压计、DVL的实时水下SLAM系统SurfSLAM。<br>
◆ 提出利用仿真数据训练水下立体视差估计网络，并通过自监督微调实现从仿真到真实场景的迁移，克服陆上训练网络难以直接用于水下域的问题。<br>
◆ 构建SurfSLAM实时水下SLAM框架，将学习到的深度预测与立体相机、IMU、气压计和DVL测量融合，提升定位与建图精度。<br>
◆ 采集具有挑战性的真实沉船调查数据集，包含超过24000对立体图像、高质量稠密摄影测量模型及参考轨迹用于评估。<br>
◆ 实验证明所提训练方法能有效改善真实水下数据的立体估计性能，并支持复杂沉船场景的精确轨迹估计与三维重建。</details></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.13254">Attitude Estimation Using Inertial and Barometric Measurements</a><details><summary>摘要</summary>本文针对GNSS拒止和高加速飞行条件下IMU无法区分重力加速度与惯性加速度导致倾角估计不可靠的问题，提出利用气压高度计辅助的姿态估计架构，为非线性SO(3)观测器提供垂直运动互补信息。<br>
◆ 设计确定性Riccati观测器级联互补滤波器，在一致可观测条件下保证几乎全局渐近稳定，并保持姿态动力学的几何结构。<br>
◆ 提出在SO(3)×R2上演化的非线性观测器，将IMU测量作为输入、气压计与磁力计测量作为输出统一建模，在放宽的一致可观测条件下保证局部指数稳定。<br>
◆ 通过仿真和真实飞行数据验证，表明气压计辅助估计在最少传感配置下轻量、可靠且有效。<br>
◆ 结果为传统速度测量不可用或退化时提供了一种实用的姿态估计替代方案。</details></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2511.13216">GaRLILEO: Gravity-aligned Radar-Leg-Inertial Enhanced Odometry</a> · <a href="https://garlileo.github.io/GaRLILEO">代码</a><details><summary>摘要</summary>针对足式机器人传统里程计在楼梯、斜坡等复杂地形中因接触冲击和俯仰横滚估计不准导致垂直漂移，且现有视觉/激光方法在稀疏或重复场景易退化的问题，本文提出GaRLILEO——一种重力对齐的连续时间雷达-腿部-惯性里程计框架。<br>
◆ 利用SoC雷达多普勒与腿部运动学信息构建连续时间自速度样条，将速度与IMU解耦，实现无缝传感器融合并抑制里程计畸变。<br>
◆ 提出新颖的软S2约束重力因子，在不依赖激光雷达或相机的情况下可靠估计重力向量，提升垂直位姿精度。<br>
◆ 在自采集的多样室内外真实数据集上评估，在楼梯和斜坡的垂直里程计估计中达到当前最优精度。<br>
◆ 开源数据集与算法以促进足式机器人里程计与SLAM研究。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="vln">VLN</h2>

[查看全部 503 篇 →](./docs/topics/vln.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.18284">TERN: Training-Free, Interaction-Efficient Reasoning and Execution for Agentic Navigation</a><p>针对免训练智能体视觉语言导航中模型与环境反复交互导致token开销大的问题，论文提出TERN系统，将语义推理与几何执行解耦，仅用单一通用视觉语言模型完成导航。<br>
◆ 方法上无需额外学习组件，通过多视角观察与图像空间目标选择，使模型单次交互即可获取周边上下文并直接以可见目的地表达导航意图，无需检测、分割或路点预测网络。<br>
◆ 底层执行器利用几何信息将目标落地为可行的可导航运动，而模型保留对观察时机、目标选择、离散调整与停止的控制权。<br>
◆ 在R2R-CE和RxR-CE完整val-unseen划分上成功率分别达87.8%和93.9%，较最强基线提升6.3和3.5个百分点。<br>
◆ 在R2R-CE rand100受控消融中，完整接口将成功率从77%提升至88%，同时工具调用减少62%、输入token减少43%。<br>
◆ 结果表明，直接视觉目标选择配合几何执行即可实现高效智能体导航，无需辅助学习感知模块。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22486">PIVOT: Local Adaptation with Global Intent for Human-Aware Vision-Language Navigation</a><p>论文针对动态社会环境下的视觉语言导航中机器人需在响应人类交互的同时保持原始导航意图这一连接不足的问题，提出了意图保持框架PIVOT，围绕保留、预见、干预和重连四个环节组织。<br>
◆ 核心创新在于显式建立局部适应与持续任务执行之间的桥梁，而非单独优化多模态理解或人类感知导航。<br>
◆ 方法要点一是通过预见同一目标下不同执行路径的结果，指导局部干预决策。<br>
◆ 方法要点二是采用目标保持的重连机制，将局部适应后的状态与进行中的任务重新对齐，实现适应后继续导航。<br>
◆ 在HA-VLNCE基准上的大量实验表明，PIVOT在提升导航成功率与降低碰撞方面达到最先进性能。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22428">DiscVLN: Discriminative Multi-Trajectory Joint Decision-Making for Continuous Vision-and-Language Navigation</a><p>论文针对连续视觉语言导航中单路径自回归解码存在延迟高、忽略候选轨迹方向共识与备份续接的问题，提出判别式多轨迹联合决策框架DiscVLN。<br>
◆ 基于2.21B参数的d3-nano多模态决策模型，单次前向传播即对121个有效动作块打分，并复用原生选项读出，通过共享前缀概率求和统一训练监督与执行时切换。<br>
◆ 输入单轮指令、固定预算均匀采样的历史RGB视图与当前观测，实现多候选动作序列的联合评估而非逐token生成。<br>
◆ 在R2R-CE与RxR-CE上经监督模仿和在线DAgger微调后，引入Cache-Portfolio策略优化（CPPO）闭环优化有序轨迹组合。<br>
◆ 在R2R-CE和英文RxR-CE未见验证集上分别取得55.8%和52.6%的成功率。<br>
◆ 固定模型权重下将缓存容量从1扩至4，两基准成功率分别提升1.0和0.5个百分点，验证多轨迹联合决策优于单路径执行。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22279">Bridging the Reachability-Completion Gap in Active UAV Vision-Language Navigation: A Benchmark and Framework</a><p>论文针对无人机视觉语言导航中“到达即成功”的评估盲区，提出“可达性—完成度差距”概念，并构建AirInspect基准与ActUAV框架以评估和弥合该差距。<br>
◆ 首次形式化可达性—完成度差距，指出导航到达不等于具身任务完成，弥补了现有以目的地到达为中心的评估缺陷。<br>
◆ 提出基于地标—目标—证据（L-T-E）协议的AirInspect基准，分别评估语义导航、视角细化与证据获取三个环节。<br>
◆ 提出分层主动感知方法ActUAV，将远程语义导航与近场优化解耦，并通过事件触发恢复和确定性几何门控实现协同。<br>
◆ 仿真实验表明ActUAV优于所测基线，同时AirInspect揭示了被导航中心指标掩盖的到达后证据获取失败，尤其在细粒度巡检场景中。<br>
◆ 研究强调具身视觉完成度评估应超越单纯到达，为无人机主动视觉语言导航提供了新的评测范式与方法基础。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20732">Nav2Manip: Bridging Long-Horizon Navigation and Physical Manipulation with a Unified Model</a><p>本文提出Nav2Manip，旨在解决通用家用机器人中长程导航与物理操作分离导致的执行交接脆弱问题，通过统一模型实现从跨房间路线级语言指令到物理抓取的一体化视觉语言导航与操作。<br>
◆ 首次提出统一视觉语言导航与操作模型，连续跟随路线级语言指令完成跨房间导航至物理抓取全过程。<br>
◆ 提出非对称时序记忆机制，协调导航与操作对历史信息的不同需求，通过当前表示引导动作生成。<br>
◆ 提出相关性感知噪声强制方法，学习以观测为条件的全协方差高斯源用于流匹配，实现协调的全身动作生成。<br>
◆ 建立Nav2Manip-Bench基准，要求机器人在自然语言引导下导航至指定位置并物理抓取目标物体。<br>
◆ 仅用仿真数据训练，在基准上成功率较基线提升18.8个百分点，并零样本迁移至真实机器人无需微调。</p></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2612.20084">IndoorUAV-v2: Benchmarking Indoor Vision-Language UAV Navigation at Larger Scale and Higher Fidelity</a><p>针对室内无人机视觉语言导航基准场景多样性不足、数据规模有限且缺乏碰撞与气动建模的问题，本文提出大规模高保真基准IndoorUAV-v2，将多样真实室内环境与基于物理的飞行仿真相结合。<br>
◆ 利用2D高斯泼溅重建10000个室内场景并配对度量对齐的碰撞几何，集成到Unreal Engine 5中支持连续六自由度飞行动力学与刚体碰撞检测。<br>
◆ 通过自动化数据构建流水线生成270万条长时程跨区域VLN任务和310万条细粒度视觉语言动作任务，并提供分层指令标注。<br>
◆ 提出基线方法NavMaster，将高层多模态路径规划器与动作级仲裁策略耦合，实现路径规划与动作执行的结合。<br>
◆ 大量实验表明，在连续动力学下精确指令跟随与无碰撞飞行仍存在持续困难。<br>
◆ 据作者所知，该基准是迄今最大的室内视觉语言无人机导航数据集，为训练与评估提供场景更多样、物理更逼真的可扩展测试平台。</p></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2609.06251">MobileVLA-R1 2.0: RL-Enhanced Reasoning for Mobile Robot Control</a><p>针对现有VLA系统高层语义推理与底层运动控制脱节、难以兼顾长时程决策与精确动作的问题，论文提出RL增强的MobileVLA-R1 2.0框架，显式耦合结构化具身推理与可执行移动机器人控制。<br>
◆ 通过监督式思维链对齐与强化学习，学习具身轨迹上的多粒度推理，提升推理与动作的一致性，超越纯行为监督。<br>
◆ 引入推理条件化动作解码器，将多模态推理表征映射为任务级动作目标，再由机器人控制器转换为具体本体指令，实现统一的感知-推理-动作接口并解耦高层动作生成与机器人驱动。<br>
◆ 在VLN-CE、QUARD及Unitree Go2和G1实机部署上评测，覆盖语言导航、四足控制与人形移动操作任务。<br>
◆ 在VLN-CE上SR平均提升1.6点，在G1实机移动操作全任务成功率上较MobileVLA-R1提升10.0点，并展现稳健的长时程指令跟随与闭环执行能力。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18229">RPGNav: Reference-Route Progress Guidance for Online Topological Vision-Language Navigation</a><p>针对在线拓扑视觉语言导航中训练过度依赖逐步专家动作监督、未能充分利用参考轨迹顺序结构的问题，论文提出RPGNav框架，以节点级路线阶段监督增强在线拓扑规划。<br>
◆ RP-DAgger将参考轨迹的路线顺序转化为在线探索中新发现节点的辅助标签，与传统专家动作模仿形成互补监督。<br>
◆ RP-Planner学习指令条件表示，由辅助路线阶段预测与门控残差动作评分共享，使规划器内化路线排序线索以更明智地选择航点，且推理时无需参考轨迹。<br>
◆ 在R2R-CE和RxR-CE上的实验表明，导航成功率与参考路线保真度均持续提升，说明路线阶段监督不仅促进到达目标，还提升了对参考路线的忠实跟随。<br>
◆ 在Unitree G1人形机器人上的真实部署验证了RPGNav在顺序地标导航中的有效性，而基线方法在该场景下失败。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18219">ST2Nav: Learning Spatio-Temporal Relations for Topological Vision-and-Language Navigation</a><p>针对在线拓扑地图中首次发现顺序与最后观测顺序混杂、现有空间距离和步编码无法区分探索历史的问题，提出ST2Nav时空关系学习框架，将时序推理与拓扑规划相耦合。<br>
◆ 训练阶段引入掩码时序关系恢复（MTR），利用视觉-语言上下文重建被掩码节点对的离散化首次发现与最后观测间隔。<br>
◆ MTR不将时间戳视为静态查找索引，而是生成可微的软关系嵌入，与最短路径空间偏置一同注入时空图感知自注意力（ST-GASA）。<br>
◆ 该耦合使任务级导航梯度能在单次前向传播中直接正则化时序关系学习与上游节点表示。<br>
◆ 推理阶段绕过恢复头，直接查询已记录的关系，以可忽略的开销保留时空推理能力。<br>
◆ 在R2R-CE、RxR-CE及真实机器人实验中均较骨干方法取得一致性能提升。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18017">HeadFreeVLN: Bridging Actuation and Collision Gaps in Panoramic Vision-and-Language Navigation</a><p>HeadFreeVLN针对全景视觉语言导航在真实部署中因中途障碍和底盘转向漂移导致不可靠的问题，提出无需改架构或从头重训的避障框架。<br>
◆ 方法上，在参考路径上程序化放置障碍，利用现有导航网格合成历史一致的绕行轨迹，并对策略进行轻量后训练。<br>
◆ 部署时引入虚拟航向接口，循环平移360度全景以解耦策略航向与底盘偏航，实现零旋转直线运动。<br>
◆ 在留出障碍上，后训练将无碰撞成功率从39.6%提升至60.6%。<br>
◆ 在驱动噪声下，虚拟航向接口相比车体旋转提升无碰撞成功率11.0个百分点，并在噪声R2R-CE和RxR-CE上分别减少58%和56%的撞墙步数。<br>
◆ 在四轮转向机器人真实部署中，无碰撞成功率从0%提升至80%，车体旋转减少97.0%。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.17877">ViewFly: Semantic Viewpoint Goal Planning for Zero-Shot Aerial Vision-and-Language Navigation</a><p>本文针对零样本空中视觉语言导航中“到达目标不等于观察到目标”的问题，提出以语义视点目标为核心的ViewFly框架，将规划目标从物体位置转变为包含观察位置、终端朝向、观察距离和语言关系的视点。<br>
◆ 提出语义视点目标表示，在目标可见时采样关系条件视点并按几何评分，目标不可见时用同一表示生成搜索视点，从而兼顾“左前方”等空间关系约束。<br>
◆ 设计视点生命周期机制，锁定目标并仅在事件触发时调用视觉语言模型，每回合约调用6次，显著降低VLM调用开销。<br>
◆ 轻量规划器仅用仿真特权代价训练，无需语言数据、专家轨迹或人工标注，即可一次前向完成飞行到视点并对齐朝向。<br>
◆ 构建以关系为中心的基准ViewFly-Bench及视点感知评价指标，弥补现有评测忽视观察视角的不足。<br>
◆ 在ViewFly-Bench、UAV-ON和AerialVLN-S三个基准上均取得最佳成功率，验证了方法的零样本泛化能力。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17522">What Does GPT-6-Astra Score When Nothing Is Tailored to a Benchmark?</a><p>论文针对通用模型在机器人仿真中的得分受工具链和模拟器状态访问影响的问题，提出将每个基准作为独立主机上的服务运行，以隔离硬件与工具差异并评估原生策略。<br>
◆ 构建了starRoboEval评估框架，将基准以服务形式部署在独立主机上，智能体仅接收任务指令、相机图像和机器人状态，由服务执行动作并判定成功。<br>
◆ 在14个仿真基准上测试Native GPT-6-Astra Policy，涵盖桌面操作、家务任务、全身控制和导航，全程使用相同提示与决策循环，无示范数据或基准特定调优。<br>
◆ 在12个有参考结果的基准中，该策略在11个上低于已发表参考值，如LIBERO为34.5%对99.9%，RoboDojo为20.0%对68.9%。<br>
◆ 导航是唯一例外，在VLN-CE上373条路线中成功314条（84.2%），高于已发表的83.0%。<br>
◆ 结果为在相同基准条件下衡量智能体工具链改动对性能的影响提供了基线。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.16456">Adaptive Fast-Slow UAV Navigation with Scene Complexity Awareness</a><p>论文针对无人机视觉语言导航中统一使用复杂VLM推理带来不必要延迟与算力开销的问题，提出快慢分离的自适应导航框架。<br>
◆ 将导航解耦为慢系统高层航点决策与快系统低层飞行执行，慢系统按当前导航状态难度动态调整VLM推理预算。<br>
◆ 快系统负责航点间运动规划，将选定航点转化为安全可执行轨迹。<br>
◆ 引入场景复杂度评分来估计当前决策难度，据此协调快慢两系统的推理与执行。<br>
◆ 相比每步都做完整推理的慢系统基线，平均VLM推理时间减少49.4%，飞行时间减少65.2%。<br>
◆ 相比代表性先进方法，飞行速度达2.57倍且不牺牲导航成功率。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13264">Height-Aware World Modeling for Continuous Vision-and-Language Navigation</a><p>论文针对连续环境视觉语言导航中相机高度变化导致视觉表征不一致和性能下降的问题，提出将高度变化建模为统一具身过渡空间中的垂直具身动作，并设计高度感知世界建模框架HAWM。<br>
◆ 构建R2R-CE上的七高度评测协议，系统量化相机高度变化对导航性能的影响。<br>
◆ 提出动作条件潜在动力学模型，预测环境和表征在平面与垂直具身动作下的演化。<br>
◆ 设计观测-想象世界状态构建机制，将真实与想象证据组织到统一世界状态接口中，且不假设两者同等可靠。<br>
◆ 推理时无需额外视觉输入，智能体即可基于已有观测和想象证据进行推理。<br>
◆ 七高度协议下实验表明跨相机高度鲁棒性显著提升，并在多个VLN-CE骨干上取得一致增益。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13021">Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation</a><p>论文针对VLN中动作生成仅依赖静态历史摘要、 past观察与未来运动建模不足的问题，提出TriPNav时序框架，通过回顾、检查与前瞻三重时间视角增强VLM引导的轨迹策略。<br>
◆ 方法上不再简单缓存历史上下文，而是从过去记忆中检索与动作相关的证据，实现回顾性建模。<br>
◆ 同时基于任务先验预测未来表征，使策略能推理运动可能带来的感知后果，实现前瞻性建模。<br>
◆ 策略从过去、现在、未来三重时间视角联合生成动作，可恢复已不可见信息并生成时间上连贯的连续轨迹。<br>
◆ 在VLN-CE基准和真实环境部署中取得最优性能，并展现出良好的实际导航泛化能力。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.18284">TERN: Training-Free, Interaction-Efficient Reasoning and Execution for Agentic Navigation</a><details><summary>摘要</summary>针对免训练智能体视觉语言导航中模型与环境反复交互导致token开销大的问题，论文提出TERN系统，将语义推理与几何执行解耦，仅用单一通用视觉语言模型完成导航。<br>
◆ 方法上无需额外学习组件，通过多视角观察与图像空间目标选择，使模型单次交互即可获取周边上下文并直接以可见目的地表达导航意图，无需检测、分割或路点预测网络。<br>
◆ 底层执行器利用几何信息将目标落地为可行的可导航运动，而模型保留对观察时机、目标选择、离散调整与停止的控制权。<br>
◆ 在R2R-CE和RxR-CE完整val-unseen划分上成功率分别达87.8%和93.9%，较最强基线提升6.3和3.5个百分点。<br>
◆ 在R2R-CE rand100受控消融中，完整接口将成功率从77%提升至88%，同时工具调用减少62%、输入token减少43%。<br>
◆ 结果表明，直接视觉目标选择配合几何执行即可实现高效智能体导航，无需辅助学习感知模块。</details></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22486">PIVOT: Local Adaptation with Global Intent for Human-Aware Vision-Language Navigation</a><details><summary>摘要</summary>论文针对动态社会环境下的视觉语言导航中机器人需在响应人类交互的同时保持原始导航意图这一连接不足的问题，提出了意图保持框架PIVOT，围绕保留、预见、干预和重连四个环节组织。<br>
◆ 核心创新在于显式建立局部适应与持续任务执行之间的桥梁，而非单独优化多模态理解或人类感知导航。<br>
◆ 方法要点一是通过预见同一目标下不同执行路径的结果，指导局部干预决策。<br>
◆ 方法要点二是采用目标保持的重连机制，将局部适应后的状态与进行中的任务重新对齐，实现适应后继续导航。<br>
◆ 在HA-VLNCE基准上的大量实验表明，PIVOT在提升导航成功率与降低碰撞方面达到最先进性能。</details></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22428">DiscVLN: Discriminative Multi-Trajectory Joint Decision-Making for Continuous Vision-and-Language Navigation</a><details><summary>摘要</summary>论文针对连续视觉语言导航中单路径自回归解码存在延迟高、忽略候选轨迹方向共识与备份续接的问题，提出判别式多轨迹联合决策框架DiscVLN。<br>
◆ 基于2.21B参数的d3-nano多模态决策模型，单次前向传播即对121个有效动作块打分，并复用原生选项读出，通过共享前缀概率求和统一训练监督与执行时切换。<br>
◆ 输入单轮指令、固定预算均匀采样的历史RGB视图与当前观测，实现多候选动作序列的联合评估而非逐token生成。<br>
◆ 在R2R-CE与RxR-CE上经监督模仿和在线DAgger微调后，引入Cache-Portfolio策略优化（CPPO）闭环优化有序轨迹组合。<br>
◆ 在R2R-CE和英文RxR-CE未见验证集上分别取得55.8%和52.6%的成功率。<br>
◆ 固定模型权重下将缓存容量从1扩至4，两基准成功率分别提升1.0和0.5个百分点，验证多轨迹联合决策优于单路径执行。</details></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22279">Bridging the Reachability-Completion Gap in Active UAV Vision-Language Navigation: A Benchmark and Framework</a><details><summary>摘要</summary>论文针对无人机视觉语言导航中“到达即成功”的评估盲区，提出“可达性—完成度差距”概念，并构建AirInspect基准与ActUAV框架以评估和弥合该差距。<br>
◆ 首次形式化可达性—完成度差距，指出导航到达不等于具身任务完成，弥补了现有以目的地到达为中心的评估缺陷。<br>
◆ 提出基于地标—目标—证据（L-T-E）协议的AirInspect基准，分别评估语义导航、视角细化与证据获取三个环节。<br>
◆ 提出分层主动感知方法ActUAV，将远程语义导航与近场优化解耦，并通过事件触发恢复和确定性几何门控实现协同。<br>
◆ 仿真实验表明ActUAV优于所测基线，同时AirInspect揭示了被导航中心指标掩盖的到达后证据获取失败，尤其在细粒度巡检场景中。<br>
◆ 研究强调具身视觉完成度评估应超越单纯到达，为无人机主动视觉语言导航提供了新的评测范式与方法基础。</details></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20732">Nav2Manip: Bridging Long-Horizon Navigation and Physical Manipulation with a Unified Model</a><details><summary>摘要</summary>本文提出Nav2Manip，旨在解决通用家用机器人中长程导航与物理操作分离导致的执行交接脆弱问题，通过统一模型实现从跨房间路线级语言指令到物理抓取的一体化视觉语言导航与操作。<br>
◆ 首次提出统一视觉语言导航与操作模型，连续跟随路线级语言指令完成跨房间导航至物理抓取全过程。<br>
◆ 提出非对称时序记忆机制，协调导航与操作对历史信息的不同需求，通过当前表示引导动作生成。<br>
◆ 提出相关性感知噪声强制方法，学习以观测为条件的全协方差高斯源用于流匹配，实现协调的全身动作生成。<br>
◆ 建立Nav2Manip-Bench基准，要求机器人在自然语言引导下导航至指定位置并物理抓取目标物体。<br>
◆ 仅用仿真数据训练，在基准上成功率较基线提升18.8个百分点，并零样本迁移至真实机器人无需微调。</details></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2612.20084">IndoorUAV-v2: Benchmarking Indoor Vision-Language UAV Navigation at Larger Scale and Higher Fidelity</a><details><summary>摘要</summary>针对室内无人机视觉语言导航基准场景多样性不足、数据规模有限且缺乏碰撞与气动建模的问题，本文提出大规模高保真基准IndoorUAV-v2，将多样真实室内环境与基于物理的飞行仿真相结合。<br>
◆ 利用2D高斯泼溅重建10000个室内场景并配对度量对齐的碰撞几何，集成到Unreal Engine 5中支持连续六自由度飞行动力学与刚体碰撞检测。<br>
◆ 通过自动化数据构建流水线生成270万条长时程跨区域VLN任务和310万条细粒度视觉语言动作任务，并提供分层指令标注。<br>
◆ 提出基线方法NavMaster，将高层多模态路径规划器与动作级仲裁策略耦合，实现路径规划与动作执行的结合。<br>
◆ 大量实验表明，在连续动力学下精确指令跟随与无碰撞飞行仍存在持续困难。<br>
◆ 据作者所知，该基准是迄今最大的室内视觉语言无人机导航数据集，为训练与评估提供场景更多样、物理更逼真的可扩展测试平台。</details></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2609.06251">MobileVLA-R1 2.0: RL-Enhanced Reasoning for Mobile Robot Control</a><details><summary>摘要</summary>针对现有VLA系统高层语义推理与底层运动控制脱节、难以兼顾长时程决策与精确动作的问题，论文提出RL增强的MobileVLA-R1 2.0框架，显式耦合结构化具身推理与可执行移动机器人控制。<br>
◆ 通过监督式思维链对齐与强化学习，学习具身轨迹上的多粒度推理，提升推理与动作的一致性，超越纯行为监督。<br>
◆ 引入推理条件化动作解码器，将多模态推理表征映射为任务级动作目标，再由机器人控制器转换为具体本体指令，实现统一的感知-推理-动作接口并解耦高层动作生成与机器人驱动。<br>
◆ 在VLN-CE、QUARD及Unitree Go2和G1实机部署上评测，覆盖语言导航、四足控制与人形移动操作任务。<br>
◆ 在VLN-CE上SR平均提升1.6点，在G1实机移动操作全任务成功率上较MobileVLA-R1提升10.0点，并展现稳健的长时程指令跟随与闭环执行能力。</details></td></tr>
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
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="空间智能">空间智能</h2>

[查看全部 1638 篇 →](./docs/topics/空间智能.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26210">SceneCompiler: Build Less, See Better for Token-Efficient Spatial Reasoning over Videos</a><p>SceneCompiler针对单目视频空间问答中证据分散、全视频处理token开销大的问题，提出一种免训练框架，仅构建问题所需的部分场景来回答问题。<br>
◆ 方法核心是按问题筛选少量能覆盖相关物体及其环境的帧，避免处理大量冗余帧。<br>
◆ 将所选帧编译为简化的可执行3D场景，并从能显露被查询空间关系的视角渲染给视觉语言模型。<br>
◆ 这一流程把分散在时间与视角上的证据统一到共同参考系中，实现按需建场景而非全视频理解。<br>
◆ 在ReVSI和MMSI-Video-Bench上，基于GPT、Gemini、Qwen骨干均取得高于直接视频问答的准确率，端到端推理成本约为其三之一。<br>
◆ 与最强免训练方法相比，准确率持平或更优，而成本仅为其一小部分。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.25798">MAPER: Multipath-driven Active Propagation Environment Reconstruction for Wireless Spatial Intelligence</a><p>论文针对低空通感一体化中基于多径的传播环境语义重建缺乏局部射频交互支撑、无人机航点选择难以量化观测信息增益的问题，提出多径驱动的主动传播环境重建方法MAPER，融合概率建图、多径预测与信息引导的航点选择。<br>
◆ 提出递归贝叶斯更新器，从多基站镜面与漫反射多径中联合推断反射体存在性、几何位置及局部射频支撑。<br>
◆ 以逐单元射频支撑概率刻画局部传播功能，弥补现有几何地图忽略射频交互支撑、易产生虚假多径预测的缺陷。<br>
◆ 航点选择结合支撑感知的期望信息增益、探索效用与飞行代价，并将未检测观测纳入不确定性量化。<br>
◆ 仿真中达到相同目标立面召回率时，飞行距离比有限表面和对称正定范围表示两种互信息基线分别减少47.8%和17.5%。<br>
◆ 在900米飞行预算内保留全部目标立面估计，缺失惩罚后的法向与偏移均方根误差分别为0.59度和0.39米，并在不增加常规探测预算下提升两个通信区域的波束候选覆盖。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.23742">Learning Affinities, Optimizing Identities: Minimum Cost Multicut for 3D Object Mapping</a><p>本文针对3D物体映射中端到端模型难以泛化、跨视角身份关联易出错的问题，提出将多视角关联建模为最小代价多割的组合优化问题，并结合学习到的亲和度估计实现全局一致的物体身份划分。<br>
◆ 方法核心：以现成图像检测器提取的每帧物体掩码为节点构建无向图，边权由成对亲和度决定，通过求解最小代价多割得到全局一致的分割，替代单体式端到端学习。<br>
◆ 创新点：提出一种新的Transformer模型，联合处理多视角2D观测中的外观与几何线索，为多割优化提供无偏的亲和度估计。<br>
◆ 泛化性：该亲和度模型仅在合成室内数据上训练，却能可靠泛化到域外真实场景，验证了局部感知学习与全局优化解耦的优势。<br>
◆ 实验结果：基于预测亲和度的多割优化显著优于以往启发式聚类方法；与现成检测器结合后，在3D实例分割和包围盒估计上取得零样本最优性能，甚至超过前沿视觉语言模型流程。<br>
◆ 总体启示：当任务具有清晰数学结构时，学习局部感知加原则性全局优化是扩展端到端3D训练的有力替代方案。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2606.13673">SpatialClaw: Rethinking Action Interface for Agentic Spatial Reasoning</a><p>本文针对现有空间推理智能体动作接口灵活性不足的问题，提出免训练框架SpatialClaw，以代码作为动作接口提升开放复杂3D/4D空间推理能力。<br>
◆ 指出单次代码执行与结构化工具调用两类接口在自由组合操作和按任务定制分析上均存在局限。<br>
◆ 核心设计是维护有状态Python内核，预载输入帧及一套感知与几何原语。<br>
◆ 智能体每步仅写一个可执行代码单元，并依据此前全部输出进行条件化，从而灵活组合与操作感知结果。<br>
◆ 支持根据中间文本与视觉观察自适应调整分析策略，适配不同任务需求。<br>
◆ 在20个静态与动态3D/4D空间推理基准上平均准确率达59.9%，较近期空间智能体提升11.2个百分点。<br>
◆ 在两个模型家族六个VLM骨干上均取得一致增益，且无需任何基准或模型特定适配。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2605.15876">DepthVLM: Unlocking Dense Metric Depth Estimation in VLMs</a> · <a href="https://depthvlm.github.io/">代码</a><p>针对视觉语言模型仅靠文本监督难以恢复稠密几何、现有方法存在误差累积或推理低效的问题，本文提出DepthVLM框架，将单个VLM转化为原生稠密几何预测器并保留其多模态能力。<br>
◆ 在LLM主干上附加轻量级深度头，采用统一的视觉-文本监督范式和两阶段训练策略，单次前向即可同时输出全分辨率深度图与语言结果。<br>
◆ 无需从外部视觉模型蒸馏几何，避免了误差累积，也克服了逐像素查询低效和token级输出粗糙的局限。<br>
◆ 提出统一的室内外度量深度基准，并以VLM兼容格式呈现。<br>
◆ 实验显示DepthVLM显著优于现有VLM且推理更高效，超越领先的纯视觉模型，并提升了复杂3D空间推理能力。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2604.21190">SpatiO: Adaptive Test-Time Orchestration of Vision-Language Agents for Spatial Reasoning</a> · <a href="https://cy-h1329.github.io/spatio/">代码</a><p>本文针对空间推理中不同归纳偏置（2D外观、深度、几何约束）可靠性随情境变化的问题，提出SpatiO异构多智能体框架，通过测试时编排动态协调视觉语言专家。<br>
◆ SpatiO首次在空间推理中采用异构多智能体设计，聚合具有互补归纳偏置的视觉语言专家，突破以往同质智能体多样性受限的瓶颈。<br>
◆ 提出测试时编排（TTO）校准机制，在推理阶段根据各智能体的实际可靠性动态评估并重新加权，无需修改模型参数。<br>
◆ 该机制赋予模型空间自适应性，能根据输入灵活协调不同推理策略，克服单一固定空间先验在分布变化下适应性不足的缺陷。<br>
◆ 在3DSRBench、STVQA-7k、CV-Bench和Omni3D-Bench等多个空间推理基准上，SpatiO一致优于闭源与开源基线。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2601.01547">Vision-language models lag human performance on physical dynamics and intent reasoning</a><p>论文针对视觉语言模型在开放世界中难以联合建模物理动态、参考系与人类潜在意图的问题，提出“目的-空间智能”（TSI）概念并构建EscherVerse大规模评测资源。<br>
◆ 提出TSI概念，强调将物理动态与行动目标结合以推理动作及其空间后果，填补了目的感知空间推理的评估空白。<br>
◆ 构建EscherVerse资源，基于11328个真实世界视频，包含8000例评测基准和35963例指令微调集，支持开放世界诊断。<br>
◆ 评测27个先进视觉语言模型，发现最强的闭源模型总体准确率仅57.26%，远低于人类首轮回答的84.81%至95.14%（均值90.62%），揭示持续存在的目的-空间推理差距。<br>
◆ 在真实世界意图感知数据上微调可缩小开源模型的差距，但无法完全弥合，表明模式识别与人类水平理解之间仍存在关键鸿沟。<br>
◆ EscherVerse为目的人知空间推理提供了诊断性测试平台，凸显具身AI在物理交互理解上的核心短板。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24114">SIGHT-Bench: Diagnosing Reference-Frame Consistency and Global Spatial Reasoning in Multimodal Models</a><p>本文针对多模态模型参考系一致性与全局空间推理能力的评估空白，提出SIGHT-Bench基准，利用相机中心固定而朝向变化的观测设计，构建共享观测原点下的空间推理评测。<br>
◆ 基准包含来自400台相机的2,688张图像和1,000道经独立验证的四选一题目，覆盖五个维度和12个子任务。<br>
◆ 相机位置固定使静态场景关系保持不变，模型需在图像外观和坐标变化下协调不同视角，排除了相机平移的额外干扰。<br>
◆ 对37个多模态大模型和5名人类参与者的评测显示能力严重不对称：领先模型在世界坐标系运动任务上达98.5%，但相对位置仅20.9%。<br>
◆ 推理时增强的效果同样选择性明显：世界坐标系运动占GPT-5.5净思考增益的78.6%，而SpatialClaw推理虽提升运动准确率，却降低视点和拓扑准确率。<br>
◆ 该基准揭示了强能力与持续弱点并存的现象，并表明额外推理仅能改善部分空间能力。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24106">Learning to Understand Specified 3D Coordinate Systems for Spatial Reasoning and Action</a><p>针对现有模型难以按指定3D坐标系理解空间关系与执行动作的问题，论文提出3DCoordBench基准及监督微调与强化学习结合的训练流程。<br>
◆ 实证发现自然语言描述正确并不保证坐标系方向正确，同一操作任务在不同坐标系下可能成功或失败。<br>
◆ 构建3DCoordBench，涵盖多选空间问题、平移与旋转数值预测及Push-T机器人操作，并包含不同坐标约定与扰动变体。<br>
◆ 设计结合监督微调与强化学习的训练流程，用定制奖励提升模型跨指定坐标系的鲁棒性。<br>
◆ 评测显示开源模型与专有模型差距显著，数值预测和Push-T操作对二者均具挑战性。<br>
◆ 实验表明该基准与训练流程提升了指定坐标系下的空间关系识别、平移旋转估计与目标导向操作能力。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.23921">RuleZero: Rule-First Self-Play for Visual Reasoning</a><p>RuleZero提出一种不依赖预采集图像或人工干预的规则优先自博弈框架，解决现有视觉语言模型自博弈受限于外部图像集和多数投票伪标签、学习受限于集体共识的问题。<br>
◆ 框架从单一基座VLM初始化三个协同演化角色：Proposer规划任务规则，Synthesizer用代码程序化渲染规则驱动的视觉任务并生成代码验证的金标标签，Solver通过多模态推理求解。<br>
◆ 规则优先的形式支持“模态镜像视图”，即同一任务的信息等价文本与视觉编码，并据此提出视觉桥接奖励，优先选择文本可解但视觉呈现困难的实例，减少对模态特定捷径的依赖。<br>
◆ 三个角色均用组相对策略优化训练，Proposer和Synthesizer使用视觉桥接奖励，Solver使用正确性奖励。<br>
◆ 实验表明，RuleZero在零外部数据下于空间智能、数学和代码任务上取得显著提升，并泛化到自生成视觉推理任务之外。</p></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2510.10912">More than a Point: Adaptive Affordance Heatmaps as VLM Grounding Interfaces for Robotics</a> · <a href="https://robo-map.github.io/">代码</a><p>本文针对语言引导机器人系统中将空间推理坍缩为离散点导致对感知噪声和语义歧义脆弱的问题，提出RoboMAP框架，用连续自适应可操作热图表示空间目标。<br>
◆ 以密集热图替代离散点，捕捉空间定位中的不确定性，为下游策略提供更丰富信息。<br>
◆ 显著提升任务成功率与可解释性，在多数定位基准上超越此前最优方法。<br>
◆ 实现最高50倍的速度提升。<br>
◆ 在真实机器人操作任务中达到82%的成功率。<br>
◆ 经大量仿真与物理实验验证鲁棒性，并对导航任务展现强零样本泛化能力。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2604.09338">Mind the Gap Between Spatial Reasoning and Acting! Step-by-Step Evaluation of Agents With Spatial-Gym</a><p>论文针对现有空间推理评测仅采用一次性完整生成、难以反映人类逐步交互决策的问题，提出Spatial-Gym——一个基于Gymnasium的2D网格寻路环境，将空间约束推理建模为带可选回溯的序列决策任务，并在500个回合上评测八种模型与人类、随机及A*基线。<br>
◆ 方法要点：隔离空间约束推理，设置一次性、逐步、逐步带回溯三种评测设定，支持对模型行为进行细粒度诊断。<br>
◆ 最强模型GPT-OSS 120B求解率仅16.0%，比人类基线98.0%低82个百分点，揭示模型空间推理与行动间的巨大差距。<br>
◆ 逐步格式对弱模型有助（最高+5.4%，减少格式错误），却损害强模型（最高-5.6%，限制全局规划）。<br>
◆ 回溯提升所有模型的回合完成度，但仅弱模型求解率受益；强模型很少回溯，回溯时反而降低准确率。<br>
◆ 计算量随难度增长但解的长度与质量不增长；渲染图像使视觉语言模型求解率下降最多7.6点，Qwen 3扩展思维链在逐步设定下仍保持3-5倍准确率优势。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2601.09430">Video-MSR: Benchmarking Multi-hop Spatial Reasoning Capabilities of MLLMs</a> · <a href="https://github.com/ruiz-nju/Video-MSR">代码</a><p>本文针对现有多模态大模型评测多局限于单步感知判断、缺乏对多跳空间推理能力系统评估的问题，提出了视频多跳空间推理基准Video-MSR及配套指令微调数据集MSR-9K。<br>
◆ 构建了包含3,052段室内视频、4,993个问答对的基准，涵盖受限定位、链式指代检索、路径规划和反事实物理推断四类任务，所有问题均经双阶段验证。<br>
◆ 评测17个先进多模态大模型，最强模型GPT-5.5准确率仅65.85%，所有模型在链式指代检索任务上均低于60%，暴露出明显能力短板。<br>
◆ 通过跳级诊断发现错误既源于单跳内部，也源于中间结果跨跳传递，且早期一旦出错模型极少能纠正并将错误延续至最终答案。<br>
◆ 构建的MSR-9K指令微调数据集在四个开源多模态模型上使Video-MSR准确率稳定提升3.10至7.82个百分点，验证了多跳空间指令数据的有效性。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20859">CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent</a><p>针对现有MLLM视觉智能体将底层视觉API和几何计算直接暴露给模型、导致感知推理计算严重耦合及泛化受限的问题，论文提出深度解耦的认知智能体框架CogSpace，从根本上对齐人类空间认知过程。<br>
◆ 提出Spatial Mirror模块，作为外部交互式构建的度量级3D表征，显式模拟人类心理建模，提供全局一致的物理基础。<br>
◆ 设计一套空间认知原语，抽象掉底层几何操作，形成后续推理所需的空间能力，使智能体以程序化伪代码进行逻辑规划，确定性计算交由执行引擎完成。<br>
◆ 提出运动感知的空间均匀关键帧采样策略，用于最优多视角观测。<br>
◆ 在七个基准上取得SOTA或极具竞争力的结果，多项空间推理任务获得提升。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20497">Nav-RUA: A Robot-Use Agent for Generalized Navigation Tasks</a><p>论文针对室内服务机器人需在无需重训练、不丢失空间知识的前提下统一处理建图、物体回忆、新目标搜索和语言指令导航四类任务的问题，提出无需训练的机器人使用智能体框架Nav-RUA，基于单一冻结视觉语言模型并共享MCP工具服务器与可重载的每场景持久场景图谱。<br>
◆ 方法上以规范坐标系SQLite数据库并行构建两层空间记忆：度量-拓扑层含log-odds占据栅格与广义Voronoi图前沿，语义关键帧层用4D空间哈希RGB-D关键帧并由非阻塞FIFO的VLM工作线程异步标注房间与兴趣点。<br>
◆ 在同一冻结模型DeepSeek-V4.1-Flash上统一四种导航行为，无需按任务微调，且空间记忆可跨会话保留与查询。<br>
◆ 零样本评测中，同一框架在R2R-CE OpenNav-100上达63.0% SR、40.2 SPL（测地NE 3.84米），在100个MP3D ObjectNav回合上达58.0% SR、24.8 SPL。<br>
◆ 顺序ObjectNav运行中，89个回合全部查询了保留的场景图谱，81个回合检查了存储的RGB关键帧，验证了跨任务记忆复用。<br>
◆ 还报告了离线动作预算敏感性、精确结果诊断及平衡的视觉失败审计，以区分真实智能体错误与潜在基准不匹配。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26210">SceneCompiler: Build Less, See Better for Token-Efficient Spatial Reasoning over Videos</a><details><summary>摘要</summary>SceneCompiler针对单目视频空间问答中证据分散、全视频处理token开销大的问题，提出一种免训练框架，仅构建问题所需的部分场景来回答问题。<br>
◆ 方法核心是按问题筛选少量能覆盖相关物体及其环境的帧，避免处理大量冗余帧。<br>
◆ 将所选帧编译为简化的可执行3D场景，并从能显露被查询空间关系的视角渲染给视觉语言模型。<br>
◆ 这一流程把分散在时间与视角上的证据统一到共同参考系中，实现按需建场景而非全视频理解。<br>
◆ 在ReVSI和MMSI-Video-Bench上，基于GPT、Gemini、Qwen骨干均取得高于直接视频问答的准确率，端到端推理成本约为其三之一。<br>
◆ 与最强免训练方法相比，准确率持平或更优，而成本仅为其一小部分。</details></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.25798">MAPER: Multipath-driven Active Propagation Environment Reconstruction for Wireless Spatial Intelligence</a><details><summary>摘要</summary>论文针对低空通感一体化中基于多径的传播环境语义重建缺乏局部射频交互支撑、无人机航点选择难以量化观测信息增益的问题，提出多径驱动的主动传播环境重建方法MAPER，融合概率建图、多径预测与信息引导的航点选择。<br>
◆ 提出递归贝叶斯更新器，从多基站镜面与漫反射多径中联合推断反射体存在性、几何位置及局部射频支撑。<br>
◆ 以逐单元射频支撑概率刻画局部传播功能，弥补现有几何地图忽略射频交互支撑、易产生虚假多径预测的缺陷。<br>
◆ 航点选择结合支撑感知的期望信息增益、探索效用与飞行代价，并将未检测观测纳入不确定性量化。<br>
◆ 仿真中达到相同目标立面召回率时，飞行距离比有限表面和对称正定范围表示两种互信息基线分别减少47.8%和17.5%。<br>
◆ 在900米飞行预算内保留全部目标立面估计，缺失惩罚后的法向与偏移均方根误差分别为0.59度和0.39米，并在不增加常规探测预算下提升两个通信区域的波束候选覆盖。</details></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.23742">Learning Affinities, Optimizing Identities: Minimum Cost Multicut for 3D Object Mapping</a><details><summary>摘要</summary>本文针对3D物体映射中端到端模型难以泛化、跨视角身份关联易出错的问题，提出将多视角关联建模为最小代价多割的组合优化问题，并结合学习到的亲和度估计实现全局一致的物体身份划分。<br>
◆ 方法核心：以现成图像检测器提取的每帧物体掩码为节点构建无向图，边权由成对亲和度决定，通过求解最小代价多割得到全局一致的分割，替代单体式端到端学习。<br>
◆ 创新点：提出一种新的Transformer模型，联合处理多视角2D观测中的外观与几何线索，为多割优化提供无偏的亲和度估计。<br>
◆ 泛化性：该亲和度模型仅在合成室内数据上训练，却能可靠泛化到域外真实场景，验证了局部感知学习与全局优化解耦的优势。<br>
◆ 实验结果：基于预测亲和度的多割优化显著优于以往启发式聚类方法；与现成检测器结合后，在3D实例分割和包围盒估计上取得零样本最优性能，甚至超过前沿视觉语言模型流程。<br>
◆ 总体启示：当任务具有清晰数学结构时，学习局部感知加原则性全局优化是扩展端到端3D训练的有力替代方案。</details></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2606.13673">SpatialClaw: Rethinking Action Interface for Agentic Spatial Reasoning</a><details><summary>摘要</summary>本文针对现有空间推理智能体动作接口灵活性不足的问题，提出免训练框架SpatialClaw，以代码作为动作接口提升开放复杂3D/4D空间推理能力。<br>
◆ 指出单次代码执行与结构化工具调用两类接口在自由组合操作和按任务定制分析上均存在局限。<br>
◆ 核心设计是维护有状态Python内核，预载输入帧及一套感知与几何原语。<br>
◆ 智能体每步仅写一个可执行代码单元，并依据此前全部输出进行条件化，从而灵活组合与操作感知结果。<br>
◆ 支持根据中间文本与视觉观察自适应调整分析策略，适配不同任务需求。<br>
◆ 在20个静态与动态3D/4D空间推理基准上平均准确率达59.9%，较近期空间智能体提升11.2个百分点。<br>
◆ 在两个模型家族六个VLM骨干上均取得一致增益，且无需任何基准或模型特定适配。</details></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2605.15876">DepthVLM: Unlocking Dense Metric Depth Estimation in VLMs</a> · <a href="https://depthvlm.github.io/">代码</a><details><summary>摘要</summary>针对视觉语言模型仅靠文本监督难以恢复稠密几何、现有方法存在误差累积或推理低效的问题，本文提出DepthVLM框架，将单个VLM转化为原生稠密几何预测器并保留其多模态能力。<br>
◆ 在LLM主干上附加轻量级深度头，采用统一的视觉-文本监督范式和两阶段训练策略，单次前向即可同时输出全分辨率深度图与语言结果。<br>
◆ 无需从外部视觉模型蒸馏几何，避免了误差累积，也克服了逐像素查询低效和token级输出粗糙的局限。<br>
◆ 提出统一的室内外度量深度基准，并以VLM兼容格式呈现。<br>
◆ 实验显示DepthVLM显著优于现有VLM且推理更高效，超越领先的纯视觉模型，并提升了复杂3D空间推理能力。</details></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2604.21190">SpatiO: Adaptive Test-Time Orchestration of Vision-Language Agents for Spatial Reasoning</a> · <a href="https://cy-h1329.github.io/spatio/">代码</a><details><summary>摘要</summary>本文针对空间推理中不同归纳偏置（2D外观、深度、几何约束）可靠性随情境变化的问题，提出SpatiO异构多智能体框架，通过测试时编排动态协调视觉语言专家。<br>
◆ SpatiO首次在空间推理中采用异构多智能体设计，聚合具有互补归纳偏置的视觉语言专家，突破以往同质智能体多样性受限的瓶颈。<br>
◆ 提出测试时编排（TTO）校准机制，在推理阶段根据各智能体的实际可靠性动态评估并重新加权，无需修改模型参数。<br>
◆ 该机制赋予模型空间自适应性，能根据输入灵活协调不同推理策略，克服单一固定空间先验在分布变化下适应性不足的缺陷。<br>
◆ 在3DSRBench、STVQA-7k、CV-Bench和Omni3D-Bench等多个空间推理基准上，SpatiO一致优于闭源与开源基线。</details></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2601.01547">Vision-language models lag human performance on physical dynamics and intent reasoning</a><details><summary>摘要</summary>论文针对视觉语言模型在开放世界中难以联合建模物理动态、参考系与人类潜在意图的问题，提出“目的-空间智能”（TSI）概念并构建EscherVerse大规模评测资源。<br>
◆ 提出TSI概念，强调将物理动态与行动目标结合以推理动作及其空间后果，填补了目的感知空间推理的评估空白。<br>
◆ 构建EscherVerse资源，基于11328个真实世界视频，包含8000例评测基准和35963例指令微调集，支持开放世界诊断。<br>
◆ 评测27个先进视觉语言模型，发现最强的闭源模型总体准确率仅57.26%，远低于人类首轮回答的84.81%至95.14%（均值90.62%），揭示持续存在的目的-空间推理差距。<br>
◆ 在真实世界意图感知数据上微调可缩小开源模型的差距，但无法完全弥合，表明模式识别与人类水平理解之间仍存在关键鸿沟。<br>
◆ EscherVerse为目的人知空间推理提供了诊断性测试平台，凸显具身AI在物理交互理解上的核心短板。</details></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24114">SIGHT-Bench: Diagnosing Reference-Frame Consistency and Global Spatial Reasoning in Multimodal Models</a><details><summary>摘要</summary>本文针对多模态模型参考系一致性与全局空间推理能力的评估空白，提出SIGHT-Bench基准，利用相机中心固定而朝向变化的观测设计，构建共享观测原点下的空间推理评测。<br>
◆ 基准包含来自400台相机的2,688张图像和1,000道经独立验证的四选一题目，覆盖五个维度和12个子任务。<br>
◆ 相机位置固定使静态场景关系保持不变，模型需在图像外观和坐标变化下协调不同视角，排除了相机平移的额外干扰。<br>
◆ 对37个多模态大模型和5名人类参与者的评测显示能力严重不对称：领先模型在世界坐标系运动任务上达98.5%，但相对位置仅20.9%。<br>
◆ 推理时增强的效果同样选择性明显：世界坐标系运动占GPT-5.5净思考增益的78.6%，而SpatialClaw推理虽提升运动准确率，却降低视点和拓扑准确率。<br>
◆ 该基准揭示了强能力与持续弱点并存的现象，并表明额外推理仅能改善部分空间能力。</details></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.24106">Learning to Understand Specified 3D Coordinate Systems for Spatial Reasoning and Action</a><details><summary>摘要</summary>针对现有模型难以按指定3D坐标系理解空间关系与执行动作的问题，论文提出3DCoordBench基准及监督微调与强化学习结合的训练流程。<br>
◆ 实证发现自然语言描述正确并不保证坐标系方向正确，同一操作任务在不同坐标系下可能成功或失败。<br>
◆ 构建3DCoordBench，涵盖多选空间问题、平移与旋转数值预测及Push-T机器人操作，并包含不同坐标约定与扰动变体。<br>
◆ 设计结合监督微调与强化学习的训练流程，用定制奖励提升模型跨指定坐标系的鲁棒性。<br>
◆ 评测显示开源模型与专有模型差距显著，数值预测和Push-T操作对二者均具挑战性。<br>
◆ 实验表明该基准与训练流程提升了指定坐标系下的空间关系识别、平移旋转估计与目标导向操作能力。</details></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2612.23921">RuleZero: Rule-First Self-Play for Visual Reasoning</a><details><summary>摘要</summary>RuleZero提出一种不依赖预采集图像或人工干预的规则优先自博弈框架，解决现有视觉语言模型自博弈受限于外部图像集和多数投票伪标签、学习受限于集体共识的问题。<br>
◆ 框架从单一基座VLM初始化三个协同演化角色：Proposer规划任务规则，Synthesizer用代码程序化渲染规则驱动的视觉任务并生成代码验证的金标标签，Solver通过多模态推理求解。<br>
◆ 规则优先的形式支持“模态镜像视图”，即同一任务的信息等价文本与视觉编码，并据此提出视觉桥接奖励，优先选择文本可解但视觉呈现困难的实例，减少对模态特定捷径的依赖。<br>
◆ 三个角色均用组相对策略优化训练，Proposer和Synthesizer使用视觉桥接奖励，Solver使用正确性奖励。<br>
◆ 实验表明，RuleZero在零外部数据下于空间智能、数学和代码任务上取得显著提升，并泛化到自生成视觉推理任务之外。</details></td></tr>
<tr><td>2026.12.15</td><td><a href="https://arxiv.org/pdf/2510.10912">More than a Point: Adaptive Affordance Heatmaps as VLM Grounding Interfaces for Robotics</a> · <a href="https://robo-map.github.io/">代码</a><details><summary>摘要</summary>本文针对语言引导机器人系统中将空间推理坍缩为离散点导致对感知噪声和语义歧义脆弱的问题，提出RoboMAP框架，用连续自适应可操作热图表示空间目标。<br>
◆ 以密集热图替代离散点，捕捉空间定位中的不确定性，为下游策略提供更丰富信息。<br>
◆ 显著提升任务成功率与可解释性，在多数定位基准上超越此前最优方法。<br>
◆ 实现最高50倍的速度提升。<br>
◆ 在真实机器人操作任务中达到82%的成功率。<br>
◆ 经大量仿真与物理实验验证鲁棒性，并对导航任务展现强零样本泛化能力。</details></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2604.09338">Mind the Gap Between Spatial Reasoning and Acting! Step-by-Step Evaluation of Agents With Spatial-Gym</a><details><summary>摘要</summary>论文针对现有空间推理评测仅采用一次性完整生成、难以反映人类逐步交互决策的问题，提出Spatial-Gym——一个基于Gymnasium的2D网格寻路环境，将空间约束推理建模为带可选回溯的序列决策任务，并在500个回合上评测八种模型与人类、随机及A*基线。<br>
◆ 方法要点：隔离空间约束推理，设置一次性、逐步、逐步带回溯三种评测设定，支持对模型行为进行细粒度诊断。<br>
◆ 最强模型GPT-OSS 120B求解率仅16.0%，比人类基线98.0%低82个百分点，揭示模型空间推理与行动间的巨大差距。<br>
◆ 逐步格式对弱模型有助（最高+5.4%，减少格式错误），却损害强模型（最高-5.6%，限制全局规划）。<br>
◆ 回溯提升所有模型的回合完成度，但仅弱模型求解率受益；强模型很少回溯，回溯时反而降低准确率。<br>
◆ 计算量随难度增长但解的长度与质量不增长；渲染图像使视觉语言模型求解率下降最多7.6点，Qwen 3扩展思维链在逐步设定下仍保持3-5倍准确率优势。</details></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2601.09430">Video-MSR: Benchmarking Multi-hop Spatial Reasoning Capabilities of MLLMs</a> · <a href="https://github.com/ruiz-nju/Video-MSR">代码</a><details><summary>摘要</summary>本文针对现有多模态大模型评测多局限于单步感知判断、缺乏对多跳空间推理能力系统评估的问题，提出了视频多跳空间推理基准Video-MSR及配套指令微调数据集MSR-9K。<br>
◆ 构建了包含3,052段室内视频、4,993个问答对的基准，涵盖受限定位、链式指代检索、路径规划和反事实物理推断四类任务，所有问题均经双阶段验证。<br>
◆ 评测17个先进多模态大模型，最强模型GPT-5.5准确率仅65.85%，所有模型在链式指代检索任务上均低于60%，暴露出明显能力短板。<br>
◆ 通过跳级诊断发现错误既源于单跳内部，也源于中间结果跨跳传递，且早期一旦出错模型极少能纠正并将错误延续至最终答案。<br>
◆ 构建的MSR-9K指令微调数据集在四个开源多模态模型上使Video-MSR准确率稳定提升3.10至7.82个百分点，验证了多跳空间指令数据的有效性。</details></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20859">CogSpace: Unleashing Spatial Intelligence in MLLMs via Decoupled Cognitive Agent</a><details><summary>摘要</summary>针对现有MLLM视觉智能体将底层视觉API和几何计算直接暴露给模型、导致感知推理计算严重耦合及泛化受限的问题，论文提出深度解耦的认知智能体框架CogSpace，从根本上对齐人类空间认知过程。<br>
◆ 提出Spatial Mirror模块，作为外部交互式构建的度量级3D表征，显式模拟人类心理建模，提供全局一致的物理基础。<br>
◆ 设计一套空间认知原语，抽象掉底层几何操作，形成后续推理所需的空间能力，使智能体以程序化伪代码进行逻辑规划，确定性计算交由执行引擎完成。<br>
◆ 提出运动感知的空间均匀关键帧采样策略，用于最优多视角观测。<br>
◆ 在七个基准上取得SOTA或极具竞争力的结果，多项空间推理任务获得提升。</details></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20497">Nav-RUA: A Robot-Use Agent for Generalized Navigation Tasks</a><details><summary>摘要</summary>论文针对室内服务机器人需在无需重训练、不丢失空间知识的前提下统一处理建图、物体回忆、新目标搜索和语言指令导航四类任务的问题，提出无需训练的机器人使用智能体框架Nav-RUA，基于单一冻结视觉语言模型并共享MCP工具服务器与可重载的每场景持久场景图谱。<br>
◆ 方法上以规范坐标系SQLite数据库并行构建两层空间记忆：度量-拓扑层含log-odds占据栅格与广义Voronoi图前沿，语义关键帧层用4D空间哈希RGB-D关键帧并由非阻塞FIFO的VLM工作线程异步标注房间与兴趣点。<br>
◆ 在同一冻结模型DeepSeek-V4.1-Flash上统一四种导航行为，无需按任务微调，且空间记忆可跨会话保留与查询。<br>
◆ 零样本评测中，同一框架在R2R-CE OpenNav-100上达63.0% SR、40.2 SPL（测地NE 3.84米），在100个MP3D ObjectNav回合上达58.0% SR、24.8 SPL。<br>
◆ 顺序ObjectNav运行中，89个回合全部查询了保留的场景图谱，81个回合检查了存储的RGB关键帧，验证了跨任务记忆复用。<br>
◆ 还报告了离线动作预算敏感性、精确结果诊断及平衡的视觉失败审计，以区分真实智能体错误与潜在基准不匹配。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

## 归档

[浏览全部分组及历史论文](./docs/archive.md)


<h2>GitHub 实验室仓库监控</h2>

<details><summary>HKU-MARS (港大火星实验室) · 43 个项目</summary>

<div class="table-container">
<table>
<thead><tr><th>项目</th><th>Stars</th><th>简介</th></tr></thead>
<tbody>
<tr><td><a href='https://github.com/hku-mars/FAST_LIO'>FAST_LIO</a></td><td>5497</td><td>A computationally efficient and robust LiDAR-inert</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO2'>FAST-LIVO2</a></td><td>4983</td><td>FAST-LIVO2: Fast, Direct LiDAR-Inertial-Visual Odo</td></tr>
<tr><td><a href='https://github.com/hku-mars/r3live'>r3live</a></td><td>2503</td><td>A Robust, Real-time, RGB-colored, LiDAR-Inertial-V</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO'>FAST-LIVO</a></td><td>1669</td><td>A Fast and Tightly-coupled Sparse-Direct LiDAR-Ine</td></tr>
<tr><td><a href='https://github.com/hku-mars/loam_livox'>loam_livox</a></td><td>1634</td><td>A robust LiDAR Odometry and Mapping (LOAM) package</td></tr>
<tr><td><a href='https://github.com/hku-mars/LiDAR_IMU_Init'>LiDAR_IMU_Init</a></td><td>1564</td><td>[IROS2022] Robust Real-time LiDAR-inertial Initial</td></tr>
<tr><td><a href='https://github.com/hku-mars/Point-LIO'>Point-LIO</a></td><td>1408</td><td>Point-LIO</td></tr>
<tr><td><a href='https://github.com/hku-mars/livox_camera_calib'>livox_camera_calib</a></td><td>1330</td><td>This repository is used for automatic calibration </td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-Calib'>FAST-Calib</a></td><td>1165</td><td>A Handy Extrinsic Calibration Tool for LiDAR-camer</td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER'>SUPER</a></td><td>1146</td><td>SUPER</td></tr>
<tr><td><a href='https://github.com/hku-mars/BALM'>BALM</a></td><td>965</td><td>An efficient and consistent bundle adjustment for </td></tr>
<tr><td><a href='https://github.com/hku-mars/ikd-Tree'>ikd-Tree</a></td><td>822</td><td>This repository provides implementation of an incr</td></tr>
<tr><td><a href='https://github.com/hku-mars/r2live'>r2live</a></td><td>789</td><td>R2LIVE: A Robust, Real-time, LiDAR-Inertial-Visual</td></tr>
<tr><td><a href='https://github.com/hku-mars/STD'>STD</a></td><td>754</td><td>A 3D point cloud descriptor for place recognition</td></tr>
<tr><td><a href='https://github.com/hku-mars/ImMesh'>ImMesh</a></td><td>752</td><td>ImMesh: An Immediate LiDAR Localization and Meshin</td></tr>
<tr><td><a href='https://github.com/hku-mars/VoxelMap'>VoxelMap</a></td><td>741</td><td>一种高效的概率自适应体素映射方法，用于激光雷达里程计，提升定位精度和效率。</td></tr>
<tr><td><a href='https://github.com/hku-mars/Voxel-SLAM'>Voxel-SLAM</a></td><td>713</td><td>Voxel-SLAM</td></tr>
<tr><td><a href='https://github.com/hku-mars/M-detector'>M-detector</a></td><td>688</td><td>M-detector</td></tr>
<tr><td><a href='https://github.com/hku-mars/mlcc'>mlcc</a></td><td>646</td><td>Fast and Accurate Extrinsic Calibration for Multip</td></tr>
<tr><td><a href='https://github.com/hku-mars/ROG-Map'>ROG-Map</a></td><td>644</td><td>ROG-Map</td></tr>
<tr><td><a href='https://github.com/hku-mars/HBA'>HBA</a></td><td>631</td><td>[RAL 2023] A globally consistent LiDAR map optimiz</td></tr>
<tr><td><a href='https://github.com/hku-mars/MARSIM'>MARSIM</a></td><td>605</td><td>MARSIM是一款轻量级、点云逼真的LiDAR无人机模拟器。</td></tr>
<tr><td><a href='https://github.com/hku-mars/IKFoM'>IKFoM</a></td><td>574</td><td>A computationally efficient and convenient toolkit</td></tr>
<tr><td><a href='https://github.com/hku-mars/GS-SDF'>GS-SDF</a></td><td>556</td><td>[IROS 2025] LiDAR-Augmented Gaussian Splatting and</td></tr>
<tr><td><a href='https://github.com/hku-mars/LTAOM'>LTAOM</a></td><td>519</td><td>LTAOM</td></tr>
<tr><td><a href='https://github.com/hku-mars/LIV_handhold_2'>LIV_handhold_2</a></td><td>497</td><td>LIV-Eye: A Low-Cost LiDAR-Inertial-Visual Fusion 3</td></tr>
<tr><td><a href='https://github.com/hku-mars/Swarm-LIO2'>Swarm-LIO2</a></td><td>476</td><td>[T-RO 24] Swarm-LIO2: Decentralized, Efficient LiD</td></tr>
<tr><td><a href='https://github.com/hku-mars/btc_descriptor'>btc_descriptor</a></td><td>381</td><td>btc_descriptor</td></tr>
<tr><td><a href='https://github.com/hku-mars/D-Map'>D-Map</a></td><td>351</td><td>D-Map provides an efficient occupancy mapping appr</td></tr>
<tr><td><a href='https://github.com/hku-mars/DALIO'>DALIO</a></td><td>286</td><td>Degeneracy-Aware, Efficient LiDAR-Inertial Odometr</td></tr>
<tr><td><a href='https://github.com/hku-mars/M2Mapping'>M2Mapping</a></td><td>275</td><td>[ICRA 2025] Neural Surface Reconstruction and Rend</td></tr>
<tr><td><a href='https://github.com/hku-mars/UMI-3D'>UMI-3D</a></td><td>274</td><td>UMI-3D SLAM and Data Processing Pipeline: https://</td></tr>
<tr><td><a href='https://github.com/hku-mars/IPC'>IPC</a></td><td>259</td><td>Integrated Planning and Control for Quadrotor Navi</td></tr>
<tr><td><a href='https://github.com/hku-mars/SLAM-HKU-MaRS-LAB'>SLAM-HKU-MaRS-LAB</a></td><td>247</td><td>In this repository, we present our research works </td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER-Hardware'>SUPER-Hardware</a></td><td>237</td><td>SUPER-Hardware</td></tr>
<tr><td><a href='https://github.com/hku-mars/BDM'>BDM</a></td><td>236</td><td>Memory-Efficient Boundary Map for Large-Scale Occu</td></tr>
<tr><td><a href='https://github.com/hku-mars/dyn_small_obs_avoidance'>dyn_small_obs_avoidance</a></td><td>231</td><td>dyn_small_obs_avoidance</td></tr>
<tr><td><a href='https://github.com/hku-mars/decentralized_loam'>decentralized_loam</a></td><td>223</td><td>decentralized_loam</td></tr>
<tr><td><a href='https://github.com/hku-mars/LAMM'>LAMM</a></td><td>219</td><td>LAMM</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO-RS'>FAST-LIVO-RS</a></td><td>163</td><td>FAST-LIVO-RS 是一种考虑卷帘快门效应的激光雷达-惯性-视觉里程计系统。</td></tr>
<tr><td><a href='https://github.com/hku-mars/iBTC'>iBTC</a></td><td>157</td><td>iBTC</td></tr>
<tr><td><a href='https://github.com/hku-mars/PULSAR'>PULSAR</a></td><td>149</td><td>PULSAR</td></tr>
<tr><td><a href='https://github.com/hku-mars/LiDAR-UAV-Autonomy'>LiDAR-UAV-Autonomy</a></td><td>123</td><td>LiDAR-UAV-Autonomy</td></tr>
</tbody>
</table>
</div>
</details>

<details><summary>ETH-ASL (苏黎世自主系统实验室) · 54 个项目</summary>

<div class="table-container">
<table>
<thead><tr><th>项目</th><th>Stars</th><th>简介</th></tr></thead>
<tbody>
<tr><td><a href='https://github.com/ethz-asl/maplab'>maplab</a></td><td>2897</td><td>A Modular and Multi-Modal Mapping Framework</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxblox'>voxblox</a></td><td>1697</td><td>A library for flexible voxel-based mapping, mainly</td></tr>
<tr><td><a href='https://github.com/ethz-asl/okvis'>okvis</a></td><td>1376</td><td>OKVIS: Open Keyframe-based Visual-Inertial SLAM.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/segmap'>segmap</a></td><td>1096</td><td>A map representation based on 3D segments </td></tr>
<tr><td><a href='https://github.com/ethz-asl/lidar_align'>lidar_align</a></td><td>1070</td><td>A simple method for finding the extrinsic calibrat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hfnet'>hfnet</a></td><td>890</td><td>From Coarse to Fine: Robust Hierarchical Localizat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_active_3d_planning'>mav_active_3d_planning</a></td><td>716</td><td>Modular framework for online informative path plan</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_trajectory_generation'>mav_trajectory_generation</a></td><td>676</td><td>Polynomial trajectory generation and optimization,</td></tr>
<tr><td><a href='https://github.com/ethz-asl/polygon_coverage_planning'>polygon_coverage_planning</a></td><td>672</td><td>Coverage planning in general polygons with holes.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/dynablox'>dynablox</a></td><td>628</td><td>Real-time detection of diverse dynamic objects in </td></tr>
<tr><td><a href='https://github.com/ethz-asl/aerial_mapper'>aerial_mapper</a></td><td>622</td><td>Real-time Dense Point Cloud, Digital Surface Map (</td></tr>
<tr><td><a href='https://github.com/ethz-asl/wavemap'>wavemap</a></td><td>586</td><td>Fast, efficient and accurate multi-resolution, mul</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_voxblox_planning'>mav_voxblox_planning</a></td><td>579</td><td>MAV planning tools using voxblox as the map repres</td></tr>
<tr><td><a href='https://github.com/ethz-asl/robust_point_cloud_registration'>robust_point_cloud_registration</a></td><td>571</td><td>Robust Point Cloud Registration Using Iterative Pr</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxgraph'>voxgraph</a></td><td>557</td><td>Voxblox-based Pose graph optimization</td></tr>
<tr><td><a href='https://github.com/ethz-asl/COIN-LIO'>COIN-LIO</a></td><td>529</td><td>🪙 COIN-LIO: Complementary Intensity-Augmented LiDA</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hand_eye_calibration'>hand_eye_calibration</a></td><td>521</td><td>Python tools to perform time-synchronization and h</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxblox-plusplus'>voxblox-plusplus</a></td><td>466</td><td>A volumetric object-level semantic mapping framewo</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_control_rw'>mav_control_rw</a></td><td>460</td><td>Control strategies for rotary wing Micro Aerial Ve</td></tr>
<tr><td><a href='https://github.com/ethz-asl/nbvplanner'>nbvplanner</a></td><td>456</td><td>A real-time capable exploration and inspection pat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/BIEVR-LIO'>BIEVR-LIO</a></td><td>385</td><td>[RSS 2026] 🦫 BIEVR-LIO: Robust LiDAR-Inertial Odom</td></tr>
<tr><td><a href='https://github.com/ethz-asl/panoptic_mapping'>panoptic_mapping</a></td><td>334</td><td>A flexible submap-based framework towards spatio-t</td></tr>
<tr><td><a href='https://github.com/ethz-asl/vgn'>vgn</a></td><td>312</td><td>Real-time 6 DOF grasp detection in clutter.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/okvis_ros'>okvis_ros</a></td><td>305</td><td>OKVIS: Open Keyframe-based Visual-Inertial SLAM (R</td></tr>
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
<tr><td><a href='https://github.com/ethz-asl/rio'>rio</a></td><td>159</td><td>Graph-based, sparse radar-inertial odometry estima</td></tr>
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
</details>

---
> 本列表自动生成
