![计算机视觉论文速递 · arXiv Daily](./docs/banner.svg)

更新于 2026.12.22 · [全部分组](./docs/archive.md) · [离线网页版](./docs/index.html) · [使用说明](./docs/README.md#浏览论文)

| 论文分组 | 本页速览 | 完整收录 |
| --- | ---: | ---: |
| SLAM | [15 篇](#slam) | [查看全部 241 篇](./docs/topics/slam.md) |
| 几何退化与可观测性 | [15 篇](#几何退化与可观测性) | [查看全部 643 篇](./docs/topics/几何退化与可观测性.md) |
| 滤波一致性与过度自信 | [15 篇](#滤波一致性与过度自信) | [查看全部 20 篇](./docs/topics/滤波一致性与过度自信.md) |
| 气压辅助导航与高度估计 | [15 篇](#气压辅助导航与高度估计) | [查看全部 36 篇](./docs/topics/气压辅助导航与高度估计.md) |
| VLN | [15 篇](#vln) | [查看全部 512 篇](./docs/topics/vln.md) |
| 空间智能 | [15 篇](#空间智能) | [查看全部 1658 篇](./docs/topics/空间智能.md) |

<details>
<summary><strong>展开全部摘要</strong> · 本页 90 篇</summary>

<p><strong>SLAM</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34621">LEVEL: Calibrating the LiDAR Elevation Offset to Suppress Vertical Drift in LiDAR Odometry</a><p>论文针对旋转多线激光雷达里程计中由统一俯仰角偏移引起的垂直漂移问题，提出LEVEL插件，通过从输入中去除该偏移并分传感器级和主机级两层标定来抑制漂移。<br>
◆ 揭示硬编码0.205度修正的物理本质：0.05至0.2度的偏移会把平坦地面弯成浅锥，扫描到地图配准将其转化为每度偏移17至35度/公里的俯仰漂移。<br>
◆ 传感器级标定仅从地面锥形估计偏移，无需位姿、惯性数据或真值，并附带可估计性与可靠性检测。<br>
◆ 主机级标定在给定里程计和一条参考序列上用两次运行细化传感器值，实现即插即用且不修改原里程计。<br>
◆ 在KITTI上将KISS-ICP和GenZ-ICP的平均俯仰漂移从5.31和5.39降至0.21和0.27度/公里，并恢复KITTI常数至0.006度以内。<br>
◆ 在Odyssey的26条序列上漂移从3.10和3.33降至0.26和0.38度/公里、高度误差降低9.0和13.3倍，Boreas-RT上高度误差降低10.8和2.0倍，且另有四种管线遵循同一漂移规律。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33859">SmartPNT-WLR: A Diverse-Scenario Multisensor Dataset for Wheel-Legged Robots and a Robust LIVO Framework Incorporating Leg-Kinematic and Wheel-Speed Constraints</a><p>本文针对轮腿机器人多场景测绘中触地冲击与轮地接触变化导致定位漂移的问题，提出了SmartPNT-WLR多传感器数据集与融合腿运动学和轮速约束的鲁棒LIVO框架WLR-LIVO。<br>
◆ 数据集包含17条混合地形测绘路线、12.54公里参考轨迹，集成MID-360激光雷达、双鱼眼相机、两个机载96线激光雷达、IMU、12个腿关节与4个驱动轮测量，并提供原始GNSS观测与手持激光测绘参考。<br>
◆ 以200 Hz POSMind双向平滑轨迹为真值，室外采用紧耦合GNSS/SINS、室内采用松耦合扫描到地图与HG4930 IMU进行地理参考与评估。<br>
◆ 基准测试发现FAST-LIVO2在触地后存在位移误差、多层路线存在垂直漂移，暴露了接触状态切换时运动约束缺失的问题。<br>
◆ WLR-LIVO利用承载轮估计MID-360 IMU速度，在落地前后用支撑速度恢复缺失的速度增量，并在滚动与跨越阶段提供方向速度观测或三维速度边界约束。<br>
◆ 实时运行中WLR-LIVO相对FAST-LIVO2将路线平均对齐位置RMSE降低71.5%，在17条路线中的11条上误差更低。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.28101">The Bend Is in the Data: Apparent Beam Elevation Offsets in Six Public LiDAR Datasets, Estimated from Gravity</a><p>论文发现六个公开LiDAR数据集的点云存在系统性光束俯仰角标定误差，并提出利用数据集自身加速度计估计该偏差的无需真值轨迹的校正方法。<br>
◆ 在统一协议下运行五种开源方法，发现多数数据集上所有方法的轨迹均逆重力弯曲，倾斜随距离线性增长，每100米达零点几度，且符号随LiDAR单元而非方法变化。<br>
◆ 公开点云表现为每束俯仰角存在该单元恒定的0.075至0.24度偏差，使平坦地面呈浅锥状。<br>
◆ 方法通过测量轨迹弯曲与加速度计重力方向的偏差，将抵消弯曲的俯仰角偏移作为该LiDAR单元的校正量。<br>
◆ 五种方法校正后弯曲在中位数0.02度内消除（除一方法在两个单元上），七个单元中六个的留出序列验证校正精度在0.02度内。<br>
◆ 在KITTI原始记录上五种方法零弯曲点为0.185至0.203度，留出序列为0.200度，与先前工作0.205至0.22度的校正一致；校正使118对中的116对弯曲减小，119对中90对绝对位置误差降低超3%，垂直误差减半，并发布校正数据与开源工具。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2605.22018">FRED: A Multi-Modal Autonomous Driving Dataset for Flooded Road Environments</a><p>本文提出了FRED数据集，据我们所知，这是首个专门针对道路积水灾害场景收集数据的多模态自动驾驶数据集。<br>
◆首次提供涵盖洪涝期间及事后五个地点的多模态数据，包含高分辨率相机图像、64线激光雷达点云及RTK GNSS校正的IMU数据。<br>
◆数据集同时采用KITTI风格与RTMaps两种格式发布，兼顾了现有工具的易集成性与车辆数据的直接回放需求。<br>
◆提供语义标注以支持水害检测的训练与评估，兼容单传感器及传感器融合方法。<br>
◆额外提供位置、速度及干燥条件数据，不仅助力结合地图的基于位置检测方法开发，还能评估定位与SLAM等任务。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2603.16273">GenZ-LIO: Generalizable LiDAR-Inertial Odometry Beyond Confined-Open Boundaries</a> · <a href="https://github.com/cocel-postech/genz-lio">代码</a><p>本文针对野外机器人在受限与开阔空间切换时激光雷达扫描密度和局部几何结构剧烈变化导致LIO鲁棒性与效率下降的问题，提出可泛化的LIO框架GenZ-LIO以适配空间尺度变化。<br>
◆ 提出尺度感知自适应体素化，在空间尺度变化时动态调节扫描下采样。<br>
◆ 提出混合度量状态更新，在不同几何结构下融合点到面与点到点残差。<br>
◆ 提出体素剪枝对应搜索，实现高效的点到点匹配。<br>
◆ 在九个公开数据集的42个序列及新采集的NarrowWide数据集上进行了全面评估。<br>
◆ 结果表明GenZ-LIO在各序列上保持稳定位姿估计且不发散，验证了其在测试野外条件下的实用鲁棒性。</p></td></tr>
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
</tbody>
</table>

<p><strong>几何退化与可观测性</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34406">DCSCI: A LiDAR-derived index of canopy structural complexity based on spherical directional representation</a><p>针对现有LiDAR冠层结构复杂度指数方向性表征不足且易受尺度、朝向、样地边界和地形影响的问题，本文提出基于球坐标方向表征的冠层结构复杂度指数DCSCI。<br>
◆ 方法上，将冠层点云投影到单位球面，结合有效扇区体积归一化、球面核密度估计及相对特定均匀参考的相对熵来量化方向均匀性。<br>
◆ 构建边界感知、地形自适应的分析域，无需高度归一化即可适应不同样地几何和坡地地形。<br>
◆ 利用中美10个站点1037个野外LiDAR样地及模拟数据验证，DCSCI随冠层密度和垂直分层增加而增大，且矮多层林高于高单层林，显示受冠层高度混杂影响较小。<br>
◆ 对XY、XZ、YZ分布相同的场景，冠层熵CE相同而DCSCI不同，表明其能额外刻画三维冠层排列信息。<br>
◆ DCSCI对方位旋转稳定（相对范围≤0.040%），与冠层覆盖度相关（R²=0.50）且在覆盖度饱和附近仍保留变异，约束冠层高度后与CE关系增强。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33859">SmartPNT-WLR: A Diverse-Scenario Multisensor Dataset for Wheel-Legged Robots and a Robust LIVO Framework Incorporating Leg-Kinematic and Wheel-Speed Constraints</a><p>本文针对轮腿机器人多场景测绘中触地冲击与轮地接触变化导致定位漂移的问题，提出了SmartPNT-WLR多传感器数据集与融合腿运动学和轮速约束的鲁棒LIVO框架WLR-LIVO。<br>
◆ 数据集包含17条混合地形测绘路线、12.54公里参考轨迹，集成MID-360激光雷达、双鱼眼相机、两个机载96线激光雷达、IMU、12个腿关节与4个驱动轮测量，并提供原始GNSS观测与手持激光测绘参考。<br>
◆ 以200 Hz POSMind双向平滑轨迹为真值，室外采用紧耦合GNSS/SINS、室内采用松耦合扫描到地图与HG4930 IMU进行地理参考与评估。<br>
◆ 基准测试发现FAST-LIVO2在触地后存在位移误差、多层路线存在垂直漂移，暴露了接触状态切换时运动约束缺失的问题。<br>
◆ WLR-LIVO利用承载轮估计MID-360 IMU速度，在落地前后用支撑速度恢复缺失的速度增量，并在滚动与跨越阶段提供方向速度观测或三维速度边界约束。<br>
◆ 实时运行中WLR-LIVO相对FAST-LIVO2将路线平均对齐位置RMSE降低71.5%，在17条路线中的11条上误差更低。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32613">Developing Traffic Signal Digital Shadows from Roadside LiDAR and SPaT Data: Automated Network Reconstruction and Vehicle Trajectory Replay</a><p>本文针对信号交叉口微观仿真建模依赖人工调查的问题，提出利用路侧LiDAR与SPaT数据自动构建SUMO仿真模型并回放车辆轨迹的流程。<br>
◆ 创新点在于从车辆检测数据中自动提取道路几何、交叉口中心、车道配置和停车线位置，实现网络自动重构。<br>
◆ 方法上将滤波后的车辆轨迹转换为仿真车辆，并把观测到的信号状态映射到对应轨迹，形成单向离线数据流的数字影子。<br>
◆ 在美国格林斯伯勒East Market与Dudley街交叉口的六段30分钟记录中评估，99.4%轨迹完整，位置RMSE为0.76至0.99米。<br>
◆ 单一重构网络生成3032条车辆轨迹，95%轨迹与观测位置偏差在1.9米内，LiDAR车辆计数平均准确率为93.7%。<br>
◆ 回放等待时间与记录吻合，如21%绿灯相位平均等待14.0秒，而64%绿灯相位仅2.0至2.3秒，表明固定路侧传感可少人工调整地支撑仿真网络与需求。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32502">Caladan: Multimodal 3D World Generation</a><p>Caladan旨在解决现有3D世界生成方法依赖逆渲染恢复外观、仅在传感器空间生成观测或解耦几何生成与传感器渲染的局限，提出一种统一3D生成与原生传感器渲染的多模态3D世界生成器。<br>
◆ 采用无潜变量的流匹配方法生成由几何与传感器属性组成的粗场景表示，并通过单次前馈提升为3D高斯。<br>
◆ 在全部传感器域的并集上进行对抗训练，使表示支持逼真的相机与LiDAR渲染，并具备视角相关强度与射线丢失建模能力。<br>
◆ 可对无界室内外环境进行多数据模态的可控生成，联合生成场景结构与传感器外观。<br>
◆ 在真实室内外数据集上，图像与LiDAR指标均优于条件场景生成器和专用LiDAR生成器，真实感匹配多相机视频模型且几何一致性更高。<br>
◆ 场景生成速度最高提升一个数量级。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32189">TriNav-UAV: Benchmarking Task-Dependent Behavior in Aerial Vision-Language Navigation</a><p>本文针对室内空中视觉语言导航中三类任务（类别目标导航、实例目标导航、路线跟随导航）通常在不同场景中独立评估、难以区分目标语义与场景变化对智能体行为影响的问题，提出了统一基准TriNav-UAV及导航框架HOVER。<br>
◆ 构建TriNav-UAV统一基准，通过配对轨迹将三类任务连接起来，提供同步的前视RGB-D与全向LiDAR观测，并附带轨迹对齐的物体状态关联信息。<br>
◆ 通过在不同任务间匹配场景与初始位姿，在物理条件固定的前提下隔离物体语义变化对智能体动作的影响，从而 disentangle 目标语义与场景变化的作用。<br>
◆ 行为评估发现，智能体虽能在不同任务要求下识别目标，却难以将目标识别转化为符合任务需求的导航决策，揭示了识别与决策之间的鸿沟。<br>
◆ 提出HOVER框架，利用互补的RGB-D与LiDAR信息生成任务条件化的空间证据先验，用以引导导航策略。<br>
◆ 在未见场景上的大量实验表明，HOVER在不同架构下均能提升导航性能，代码与数据集将公开释放。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.31680">Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation</a><p>本文针对缺乏对基础VLA导航模型与模块化导航栈进行独立闭环对比的问题，在两种腿式机器人、两种仿真器、两栋重建建筑、六条路线和五种未建图障碍场景中开展了540次闭环仿真，对比了零样本Alpamayo、加装LiDAR安全护盾的Alpamayo与ROS 2 Nav2基线。<br>
◆ 方法上以Nav2为模块化基线，在Unitree G1人形与Go2四足机器人上分别于MuJoCo和IsaacSim中评估，并额外设置G1相机配置匹配实验。<br>
◆ 默认相机与0.60m无碰撞标准下，Nav2成功率为76.7%且零跌倒，Alpamayo仅6.7%且70.8%的运行发生碰撞。<br>
◆ 加装Nav2反应式LiDAR护盾反而使Alpamayo成功率降至4.2%，碰撞与跌倒均增加。<br>
◆ 将G1相机配置匹配到Alpamayo基准设置后成功率由8.3%升至43.3%，但仍低于Nav2的70.0%，放宽到达半径至5.0m结论不变。<br>
◆ 结果表明在所评估的已建图室内路线上模块化导航更优，并揭示聚合成功率会掩盖性能退化、物理碰撞及对部署配置的敏感性。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.29779">Conscious Frontier Analysis Model: Learning-Based Path Planning for PointGoal Navigation</a><p>本文针对无先验地图下PointGoal导航受环境不确定性影响的问题，提出一种基于部分可观测马尔可夫决策过程的有意识前沿分析模型，利用合成地图训练并结合强化学习进行路径规划。<br>
◆ 模型通过选择已知与未知区域之间的前沿点，在无先验建图条件下高效探索并规划路径。<br>
◆ 采用改进的基于信念的贝尔曼方程评估未达目标的代价，从而选取代价最小的前沿。<br>
◆ 训练改进的ResNet18模型识别各前沿的代价与有价值属性。<br>
◆ 在Matterport3D数据集与Habitat仿真器上验证，路径成功完成率达90.7%，分别优于传统前沿模型27.9%、主动神经SLAM 14.3%和学习增强模型2.8%。<br>
◆ 部分路径上归一化路径长度优于Habitat最先进基线3.6%，并在真实机器人上验证有效，支持3D激光雷达、2D激光雷达和RGB-D感知。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.29328">CloudWeaver: Generative 3D Cloud Reconstruction from a Single Satellite Image</a><p>CloudWeaver针对单张卫星俯视图重建三维云场这一欠约束问题，提出基于生成式流匹配的方法生成多样且合理的三维云结构。<br>
◆ 训练条件流匹配模型在任意位置和方向生成垂直云幕，以雷达和LiDAR观测的云幕作为监督信号，绕开稠密三维真值缺失的难题。<br>
◆ 推理时通过采样相交云幕、在交点处强制一致性并插值填补剩余空隙，组装出完整三维云体积。<br>
◆ 在两个数据集上实验表明，该方法在分布真实性上显著提升，同时保持有竞争力的逐点精度和强概率性能。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.27969">Omnidirectional Terrain Classification for Single-Camera Mobile Robots Using Panoramas From a LiDAR-Conditioned Diffusion Model</a><p>论文针对仅配单前视相机和360°激光雷达的移动机器人难以感知非前方地面类别的问题，提出用激光雷达条件扩散模型推断缺失的全景外观并仅在雷达测得地面处使用。<br>
◆ 扩散模型以当前前视图像和激光雷达扫描为条件生成360°全景，并保留实测的前方像素。<br>
◆ 冻结的分割模型对全景进行分割，仅在激光雷达地面点采样类别概率并池化到1米网格，确保生成图像不引入空间测量。<br>
◆ 梯度提升分类器将上述特征与激光雷达几何、鸟瞰特征及前视语义融合，完成全向地形分类。<br>
◆ 在ShanghaiTech Mapping Robot单次遍历数据上评估，64.5%的标注地面网格位于前视相机视野之外。<br>
◆ 相比无生成特征的基线，视野外F1在人行道由57.8升至67.7、道路由51.4升至63.6，宏F1由44.2升至49.6，人工评估的视野外准确率由67.3%升至76.2%。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.27577">FlowGuide: Future Motion-Aware Attention with Hazard Anticipation for Monocular End-to-End Driving</a><p>FlowGuide针对单目端到端驾驶策略“关注什么、能否预判他车运动”两大问题，提出用预测未来光流引导注意力并预警危险的方法。<br>
◆ 首次在无LiDAR、多摄像头和语言模型的单目端到端模型中，用预测的多尺度未来光流训练空间注意力，使其聚焦于运动即将变化的区域。<br>
◆ 从同一光流预测中导出危险信号，并通过推理时仲裁机制触发提前制动。<br>
◆ 在CARLA LAV路线闭环评测中，驾驶分数提升28%、违章分数提升24%，与移动参与者碰撞减少57%、与骑行者碰撞减少63%，且与专家驾驶性能偏差最小。<br>
◆ 相同设置下在Longest6上驾驶分数超越基线24%；消融表明增益来自“预判”而非光流作为额外输入，输入观测光流反而降低性能。<br>
◆ 预测未来光流引导的注意力覆盖的交通参与者是基线的4倍，并能提前2秒关注触发专家制动的目标。</p></td></tr>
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
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34621">LEVEL: Calibrating the LiDAR Elevation Offset to Suppress Vertical Drift in LiDAR Odometry</a><p>论文针对旋转多线激光雷达里程计中由统一俯仰角偏移引起的垂直漂移问题，提出LEVEL插件，通过从输入中去除该偏移并分传感器级和主机级两层标定来抑制漂移。<br>
◆ 揭示硬编码0.205度修正的物理本质：0.05至0.2度的偏移会把平坦地面弯成浅锥，扫描到地图配准将其转化为每度偏移17至35度/公里的俯仰漂移。<br>
◆ 传感器级标定仅从地面锥形估计偏移，无需位姿、惯性数据或真值，并附带可估计性与可靠性检测。<br>
◆ 主机级标定在给定里程计和一条参考序列上用两次运行细化传感器值，实现即插即用且不修改原里程计。<br>
◆ 在KITTI上将KISS-ICP和GenZ-ICP的平均俯仰漂移从5.31和5.39降至0.21和0.27度/公里，并恢复KITTI常数至0.006度以内。<br>
◆ 在Odyssey的26条序列上漂移从3.10和3.33降至0.26和0.38度/公里、高度误差降低9.0和13.3倍，Boreas-RT上高度误差降低10.8和2.0倍，且另有四种管线遵循同一漂移规律。</p></td></tr>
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
</tbody>
</table>

<p><strong>VLN</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34667">Angular Low-Frequency Modeling and Action Refinement for General Vision-and-Language Navigation</a><p>本文针对通用视觉语言导航中跨场景、指令风格、任务泛化及仿真到真实迁移的挑战，提出频率引导学习与动作精炼方法FLARE-Nav。<br>
◆ 创新点一：引入全景观测的角度低频空间表示，并通过频率引导的空间表示学习将其融入世界模型训练，以提升空间理解与泛化能力。<br>
◆ 创新点二：设计时空动作精炼模块STAR，将预测的空间表示与导航历史结合，通过停止调整、候选评估和按需重采样来精炼导航决策。<br>
◆ 实验在四个泛化维度上评估，FLARE-Nav整体表现最佳，在GSA-R2R N-Basic划分上SPL较Memoir提升4.18个百分点。<br>
◆ 行为分析表明，该方法有效减少了方向选择错误和停止决策错误。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33969">Let Tokens Compete Across Frames: Event-Structured Visual Memory Compression for VLN</a><p>该论文针对视觉语言导航中上下文预算有限、现有先选帧再剪token的压缩方式易重复分配容量并忽略当前感知与历史记忆不对称的问题，提出免训练的事件结构化视觉记忆压缩框架。<br>
◆ 提出新颖性引导的事件锚定，从候选历史中选取视觉内容尚未被当前观测和已选锚点覆盖的关键事件帧。<br>
◆ 提出锚点约束的时空压缩，以有序锚点划分区间，让各锚点及中间帧的token在共享预算内跨帧竞争。<br>
◆ 保持当前观测完整，且无需动作查询注意力或额外视觉编码器前向计算。<br>
◆ 在R2R-CE val-unseen上，相比StreamVLN成功率提升2.72个百分点，同时视觉token减少62.2%。<br>
◆ 刷新阶段FLOPs和延迟分别降低64.1%和25.4%，验证了压缩效率与导航性能的兼顾。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2608.03143">From Routes to Steps: Separating Semantic Progress from Local Execution in Long-Horizon Vision-and-Language Navigation</a> · <a href="https://sisyphus-hxy.github.io/Route2Step/">代码</a><p>本文针对视觉语言导航中语义进度跟踪与局部动作执行难以区分的问题，提出Route2Step框架，通过显式步骤级接口将二者解耦。<br>
◆ 框架包含指令分析模块，从全局指令和视觉历史预测当前步骤状态，动作生成模块基于该状态与近期观测生成局部动作块。<br>
◆ 提出E-SPA步骤对齐方法，无需人工时间标注即可将子指令与路线演示对应，实现进度状态监督，仅对正确子指令下反复失败的轨迹施加直接动作监督。<br>
◆ 在R2R-CE上成功率从48.1%提升至55.3%，SPL从43.3%提升至48.2%，仅需11.5K直接动作监督状态却利用190K状态级纠错样本。<br>
◆ 在真实室内外环境中验证了方法的实际适用性。</p></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.28974">FedHVLN: Bridging Heterogeneous Models for Federated Vision-Language Navigation</a><p>针对联邦视觉语言导航中异构模型参数形状不匹配、无法直接平均的问题，论文提出FedHVLN框架，通过共享兼容的语言侧模块并保留各客户端导航器实现异构联邦训练。<br>
◆ 方法分四阶段训练：人类指令编码与变换、联邦Speaker将本地路线上下文转为伪指令、与人类特征对齐的特征生成器、伪指令导航。<br>
◆ 客户端仅上传各阶段指定的共享模块，推理时使用人类指令路径，避免依赖伪指令。<br>
◆ 在R2R验证集（56个已见环境、1021条指令）上，混合联邦达到64.45%成功率（SR）和61.69% SPL。<br>
◆ 匹配训练轮次下，跨宽度共享比同宽度共享的汇总SR高3.134个百分点、SPL高3.225个百分点，两个子集五项导航指标均正向。<br>
◆ 在11个未见环境的2349条指令上，混合联邦在预探索前后SR和SPL均高于两个FedVLN基线。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32189">TriNav-UAV: Benchmarking Task-Dependent Behavior in Aerial Vision-Language Navigation</a><p>本文针对室内空中视觉语言导航中三类任务（类别目标导航、实例目标导航、路线跟随导航）通常在不同场景中独立评估、难以区分目标语义与场景变化对智能体行为影响的问题，提出了统一基准TriNav-UAV及导航框架HOVER。<br>
◆ 构建TriNav-UAV统一基准，通过配对轨迹将三类任务连接起来，提供同步的前视RGB-D与全向LiDAR观测，并附带轨迹对齐的物体状态关联信息。<br>
◆ 通过在不同任务间匹配场景与初始位姿，在物理条件固定的前提下隔离物体语义变化对智能体动作的影响，从而 disentangle 目标语义与场景变化的作用。<br>
◆ 行为评估发现，智能体虽能在不同任务要求下识别目标，却难以将目标识别转化为符合任务需求的导航决策，揭示了识别与决策之间的鸿沟。<br>
◆ 提出HOVER框架，利用互补的RGB-D与LiDAR信息生成任务条件化的空间证据先验，用以引导导航策略。<br>
◆ 在未见场景上的大量实验表明，HOVER在不同架构下均能提升导航性能，代码与数据集将公开释放。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.11564">GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation</a><p>GEAR-Nav针对视觉语言导航VLA模型依赖昂贵机器人演示、且野外视频缺乏动作与目标标注的问题，提出利用无标注自我中心视频适配预训练VLA进行目标导航的方法。<br>
◆ 通过离线三维重建与度量目标定位构建解析训练能量，涵盖避碰、间隙、到达目标、进度和运动平滑五项约束。<br>
◆ 训练预言机对候选路径的路径点求能量梯度，并用线搜索选择修正步，动作头学习这些路径点更新以迭代精化采样初始路径。<br>
◆ 采用迭代数据集聚合，在模型诱导的中间路径上收集几何监督，扩展轨迹生成全过程的训练覆盖。<br>
◆ 将几何目标中的空间推理蒸馏进动作头，推理时仅用RGB观测和导航目标，无需场景重建、距离图或能量监督。<br>
◆ 在300对帧—目标上，14步精化将中位终点距离从8.87米降至1.26米；Isaac Sim成功率89.0%，真实世界无接触无安全干预成功率86.7%，无碰撞试验中平均最小间隙比VEGA高6.7厘米。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30655">AeroDive: Skydive as a Zero-Shot Pilot for Aerial Vision-Language Navigation</a> · <a href="https://github.com/Admire-ljb/AeroDive">代码</a><p>论文针对空中视觉语言导航中地标常在目标细节可见前离开视野的问题，提出零样本框架AeroDive，使Skydive能作为机器人代理操控模拟无人机完成导航。<br>
◆ 方法上，AeroDive将五个同步视图与运动反馈结合，让Skydive根据语言指令规划短路径、选择下降地点并做深度引导下降，靠近后决定是否停止。<br>
◆ 为支持连续飞行，作者从飞行员最早能融合所需视图的位置及推理与制动所需距离推导出速度上界。<br>
◆ 论文还将下降地点选择与最终悬停位置关联，并分析1750次决策以区分跟踪错误、错失接近和错误停止。<br>
◆ 在TravelUAV未见物体（UO）划分的评测任务上，AeroDive取得57.89%成功率和50.21%按路径长度加权的成功率（SPL）。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30218">Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness</a> · <a href="https://github.com/I-ESC/Etak">代码</a><p>论文针对通用具身导航中机器人需理解任意形式请求并到达任意环境正确位置的问题，提出Etak方法，将现成视觉语言模型与现成VLN模型相结合。<br>
◆ 核心创新是演化关联记忆EAM，其理念是环境知识应贴近原始经验并随每次任务演化，存储机器人轨迹、原始帧和任务结果。<br>
◆ EAM通过语义区域关联不同轨迹片段，推断机器人从未完整走过的路线，且每个新任务都会确认或修正这些关联。<br>
◆ 提出智能体导航框架，由VLM监督整个任务、VLN模型执行局部目标，并通过多级验证在执行中捕捉和纠正错误。<br>
◆ 在HM3D-OVON、A-EQA及新提出的多模态指令导航基准MMI-Nav上，与15种最先进方法对比，无需训练即在所有指标上超越所有基线。<br>
◆ 相对各基准最强基线，成功率在HM3D-OVON绝对提升25.0%，A-EQA的LLM-Match提升24.2%，MMI-Nav成功率提升29.4%至39.1%。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30215">WorldWalker: Embodied Navigation as a Subtask for General-Purpose Agents</a><p>本文针对现有具身导航系统交互循环固定、难以适应长程复杂导航与通用任务的问题，提出WorldWalker，通过扩展通用编程智能体构建导航能力框架，并结合SFT与闭环RL训练通用智能体完成具身导航。<br>
◆ 构建WorldWalker-Harness，将通用编程智能体扩展为可同时与物理世界和数字世界交互的导航框架，打破专用VLN系统的固定交互循环限制。<br>
◆ 采用图文交错导航轨迹与通用智能体数据的监督微调，再进行大规模模拟环境中的闭环强化学习，使导航成为通用智能体的一个子任务而非独立系统。<br>
◆ 在四个导航基准上，WorldWalker-122B平均成功率达83.4%，较基座模型Qwen3.5-122B-A10B的42.7%大幅提升，并超过GPT-6 Astra的79.2%。<br>
◆ 更高效的WorldWalker-35B经来自122B模型的在线策略蒸馏后再做闭环RL，平均成功率达81.7%，验证了方法的可扩展性与效率。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.29957">Canvas-VLN: From Future Plans to Execution-Grounded Memories for Vision-Language Navigation</a> · <a href="https://github.com/Haidarshow/Canvas-VLN">代码</a><p>论文针对现有视觉语言导航方法将轨迹视为一次性动作输出、未来规划与历史执行经验处于不同表征空间的问题，提出统一的画布-轨迹导航框架Canvas-VLN，使像素轨迹同时充当监督目标、在线计划和导航记忆。<br>
◆ 核心创新是像素轨迹的三重角色统一：模型在当前导航画布上预测未来像素轨迹，局部控制器执行其短前缀，实现预测与执行的衔接。<br>
◆ 提出门控执行-轨迹记忆机制，将实际走过的路点重投影到历史锚点图像，依据可见性、路点预算和转向事件自适应提交局部轨迹段，并以显式转向状态连接历史锚点，在固定视觉记忆预算下维持长时程、执行落地（execution-grounded）的导航上下文。<br>
◆ 构建“预测-执行-回写”闭环：预测的未来轨迹经执行后转化为历史轨迹证据，并进一步指导下一步规划。<br>
◆ 仅使用官方R2R-CE和RxR-CE导航示范数据训练，无额外训练数据与DAgger增强，在R2R-CE Val-Unseen取得53.83%成功率，在RxR-CE Val-Unseen取得60.56%成功率。<br>
◆ 在仅用任务特定导航数据训练的方法中，于RxR-CE上刷新了当前最优水平（state of the art）。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28726">RAC-Nav: Benchmarking and Improving Social Robot Navigation in Dynamic Human Environments</a><p>论文针对社交机器人导航中到达率指标忽视避碰与规则遵守的问题，提出RAC-Nav框架，包含闭环基准RAC-NavBench与实时安全防护器RAC-Harness。<br>
◆ 基准覆盖32个室内外场景（170万平方米）、269条路线（15.8公里）和1614个PointGoal与VLN任务，分三档人群密度，评测25种专用策略、2个开源VLM、4个前沿LLM及人工遥操作。<br>
◆ 发现人群密度高时安全到达率骤降：中等人群中前沿LLM的PointGoal与VLN到达率分别为78.1%和61.7%，但无机器人主动接触的安全到达率仅21.1%和12.5%，低于人类VLN的28.1%。<br>
◆ 委托式控制虽可降低API成本至多62%，却普遍降低安全到达率；而10Hz预测性防护器无需调用LLM即可提升安全到达率。<br>
◆ 阻塞式执行下安全到达率从暂停推理的17.2%降至实时的6.3%，说明实时性至关重要。<br>
◆ RAC-Harness结合异步缓冲与该防护器且无需重训练，实时安全到达率提升5.2倍至32.8%（VLN 28.1%，与人类持平），暂停时提升2.7倍至46.9%，实时RAC-SR@80从4.7%升至25.0%，并已在四足与人形机器人上直接部署验证。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.13021">Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation</a><p>论文针对VLN中动作生成仅依赖静态历史摘要、 past观察与未来运动建模不足的问题，提出TriPNav时序框架，通过回顾、检查与前瞻三重时间视角增强VLM引导的轨迹策略。<br>
◆ 方法上不再简单缓存历史上下文，而是从过去记忆中检索与动作相关的证据，实现回顾性建模。<br>
◆ 同时基于任务先验预测未来表征，使策略能推理运动可能带来的感知后果，实现前瞻性建模。<br>
◆ 策略从过去、现在、未来三重时间视角联合生成动作，可恢复已不可见信息并生成时间上连贯的连续轨迹。<br>
◆ 在VLN-CE基准和真实环境部署中取得最优性能，并展现出良好的实际导航泛化能力。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2607.08359">FSD-VLN: Fast-Slow Dual-System Modeling for Aerial Long-Horizon Vision-Language Navigation</a><p>本文针对无人机长航时视觉语言导航（VLN）中全局多模态理解与序列动作生成之间的结构性错位问题，提出了FSD-VLN框架。该框架采用快慢双系统异步架构，将高层语义推理与低延迟飞行控制解耦，缓解了现有方法在长航时场景下轨迹抖动和决策延迟严重的问题。<br>
◆ 慢速流：基于预训练视觉语言模型提取稳定的语义先验信息，为导航决策提供可靠的全局语义支撑。<br>
◆ 快速流：采用扩散变换器（DiT）建模跨时间动作分布，生成时序一致的飞行控制指令，实现低延迟、高稳定性的动作输出。<br>
◆ 引入时间感知自适应优化器，稳定长序列训练过程并有效抑制梯度振荡。<br>
大规模低空仿真实验表明，该方法在未见场景上的导航成功率较现有最优方法提升最高达2倍，同时单步推理延迟和总任务运行时间均减少超过50%，验证了解耦式语义-控制建模的有效性，为长航时空中VLN提供了实用范式。</p></td></tr>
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
</tbody>
</table>

<p><strong>空间智能</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34170">A Mobility-Centered Survey of Federated Learning in Mobile Networks: Challenges, Taxonomy, Applications, and Open Issues</a><p>本文针对联邦学习在移动网络中因客户端移动导致更新传输中断、数据分布变化和隐私机制失效等问题，提出以客户端移动性为核心组织原则的系统性综述方法。<br>
◆ 分析了移动性对客户端参与、本地数据分布和隐私保护机制的相互关联影响，指出短接触时间下重复上传失败会造成参与偏差而非数据本身变化。<br>
◆ 揭示了同一类上传失败还会导致安全聚合恢复份额不足，并加剧差分隐私的隐私-效用权衡恶化。<br>
◆ 提出了以移动性为中心的方法分类体系，涵盖参与管理、数据异质性与分布偏移适应、隐私保护三大类，并评估各类方法假设在移动场景下是否成立。<br>
◆ 在参与管理方面对比了评估所用的移动性模型和数据集，并通过车联网、无人机、低轨卫星和移动机器人等应用展示了不同移动模式对通信机会与本地观测的塑造作用。<br>
◆ 最后讨论了空间智能、多模态基础模型、具身智能体、跨域信任和公共基准等开放问题。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33932">SpaCE-Eval: A Benchmark for Real-World Multi-Modal Reasoning</a> · <a href="https://github.com/xuyou-yang/SpaCE-Eval">代码</a><p>论文针对现有多模态大模型评测无法全面衡量真实环境推理能力的问题，提出SpaCE-Eval视觉问答基准，用于评估模型在空间推理、物理常识和环境交互方面的能力。<br>
◆ 基准覆盖房间、建筑乃至城市等复杂环境尺度空间，要求模型进行空间推理、调用物理世界常识并与环境交互。<br>
◆ 数据集全部由人工专门绘制新图，图问对经过严格流程精修与筛选。<br>
◆ 名称SpaCE-Eval对应空间推理（Spatial Reasoning）、常识知识（Commonsense Knowledge）与环境交互（Environment Interaction）三大评测维度。<br>
◆ 使用该基准评测了多个主流闭源与开源多模态大模型。<br>
◆ 结果表明现有模型在真实物理世界推理方面仍有明显不足，需显著提升才能实现更高级的通用人工智能。</p></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.33522">FrontierSpatial: Holistic Evaluation of Spatial Reasoning in Large Multimodal Models</a><p>针对多模态大模型空间推理评测碎片化、仅测孤立技能的问题，本文提出统一评测基准与框架FrontierSpatial。<br>
◆ 整合22个现有数据集，构建含7838个问题、11825张图像的基准，覆盖7大类、19个子类、65项细粒度任务。<br>
◆ 提供自动化数据构建流水线，从6万余源实例中蒸馏出均衡数据集，并可泛化到其他领域。<br>
◆ 提供自动化评测框架，可复现地评估16个先进多模态大模型。<br>
◆ 提供自动化错误分析框架，支持按任务层级进行细粒度诊断。<br>
◆ 评测显示空间技能差距大且不均衡（最佳模型45.20%对比人类91.22%），模型排名随推理类别变化，暴露出孤立基准下被掩盖的系统性弱点。</p></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.33040">SpecuSpace: A Controlled Benchmark for Spatial Reasoning with Mirror Reflections</a><p>本文针对视觉语言模型默认图中物体均为真实物理对象、在镜像反射场景下空间推理失效的问题，提出SpecuSpace基准以受控方式隔离反射影响。<br>
◆ 构建包含14.3K问题、5个维度20项子任务的基准，覆盖实验室RGB-D记录与真实照片，通过逐一改变镜面角度、物体密度和视点而保持物体布局不变来分离反射效应。<br>
◆ 发现开放权重模型在双镜场景中常报告两倍物体数，虽能识别反射却仍将其计为物体，过计数随反射副本增多而增长且不受模型规模或推理能力影响，最新闭源模型更准但仍会过计。<br>
◆ 将两面镜子灰度化几乎消除过计数，证明错误源于反射实例；提出免训练GeoProbe探针套件，逐级提供几何信息。<br>
◆ 仅标记哪些实例为虚像的探针能消除过计数，将计数翻倍的答案比例从62%降至4%，验证了诊断。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32036">Inspect-IL: Memory-Augmented Imitation Learning for Autonomous Infrastructure Inspection</a><p>论文针对自主基础设施巡检中平台仅做几何覆盖、未像人类巡检员那样聚焦承重构件的问题，提出多模态模仿学习策略Inspect-IL，从专家遥操作示范中学习目标选择行为。<br>
◆ 策略在观测之外维护两种持久巡检状态表示：基于SLAM点云的空间记忆，以及记录已扫描表面与未探索区域的进度记忆。<br>
◆ 在输出每段动作块的同时预测当前应检查的缺陷类型。<br>
◆ 在两种布局的仿真中，缺陷召回率分别比最强基线提升25%和12%。<br>
◆ 能复现专家单次巡检的时间分配方式，但记录的缺陷数量较少。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.11564">GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation</a><p>GEAR-Nav针对视觉语言导航VLA模型依赖昂贵机器人演示、且野外视频缺乏动作与目标标注的问题，提出利用无标注自我中心视频适配预训练VLA进行目标导航的方法。<br>
◆ 通过离线三维重建与度量目标定位构建解析训练能量，涵盖避碰、间隙、到达目标、进度和运动平滑五项约束。<br>
◆ 训练预言机对候选路径的路径点求能量梯度，并用线搜索选择修正步，动作头学习这些路径点更新以迭代精化采样初始路径。<br>
◆ 采用迭代数据集聚合，在模型诱导的中间路径上收集几何监督，扩展轨迹生成全过程的训练覆盖。<br>
◆ 将几何目标中的空间推理蒸馏进动作头，推理时仅用RGB观测和导航目标，无需场景重建、距离图或能量监督。<br>
◆ 在300对帧—目标上，14步精化将中位终点距离从8.87米降至1.26米；Isaac Sim成功率89.0%，真实世界无接触无安全干预成功率86.7%，无碰撞试验中平均最小间隙比VEGA高6.7厘米。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2609.01059">Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models</a><p>论文针对视觉语言模型在动态三维空间推理中因过度依赖平滑轨迹先验而出现的运动学坍塌问题，提出Dyn-3D基准与TempoVista框架以显式建模相机自运动并消除尺度歧义。<br>
◆ 首次定义并揭示“运动学坍塌”现象，指出自然视频中的虚假视觉-运动关联与缺乏物理监督是模型在大位移下空间推理失效的根源。<br>
◆ 构建Dyn-3D基准，利用反事实三维渲染严格解耦视觉变化与真实运动学属性，为自运动感知提供可控且可量化的评测环境。<br>
◆ 提出TempoVista框架及Kinematic-GSPO算法，将度量级物理真值嵌入策略优化，使视觉表征在三维空间中显式落地。<br>
◆ 实验表明该方法显著提升运动估计精度与空间推理鲁棒性，验证相机动力学可作为有效的几何校准信号。<br>
◆ 核心创新在于将物理监督引入策略优化过程，从评测基准与训练算法两方面系统解决自运动歧义问题。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2606.17511">MagicSim: A Path to Infinite Data for Embodied AI</a><p>MagicSim针对具身智能领域真实机器人演示数据采集成本高、难以规模化的问题，提出一套全栈仿真基础设施，通过自动化、可扩展的数据采集路径实现无限数据供给。<br>
◆ 无需人类演示或真实世界数据，即可自动生成多层级、经验证的长时程灵巧机器人轨迹流。<br>
◆ 将渲染与多物理仿真同底层控制、运动规划、可复用技能及高层任务推理集成于单一流水线。<br>
◆ 采用异构并行与异步采集机制，使不同机器人在共享物理时钟下于不同场景执行不同任务，各环境独立验证结果、保存成功轨迹并重置。<br>
◆ 支持重置与回放，实现低成本重试和从同一初始状态出发的反事实对比。<br>
◆ 覆盖接触丰富装配、灵巧手内操作、移动与全身操作、人机交互及生物工业场景，轨迹配对机器人原生控制空间动作与同步视觉、本体状态，可选触觉和视觉语言标注，直接监督视觉-语言-动作模型与世界动作模型，并支持通用模型中期训练。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.31692">FLaME: Grounding Large Language Models for Embodied Reasoning of Spatial Processes</a><p>论文针对连续空间过程（如温度、气体、无线电传播）难以通过稀疏观测进行推理的问题，提出FLaME框架，通过构建分层空间记忆并结合大语言模型实现具身空间推理。<br>
◆ 方法核心是构建结合场景上下文与空间信念的分层空间记忆，并将其与大语言模型耦合，以引导具身决策和回答部分观测的空间过程查询。<br>
◆ 为推理超出当前观测的范围，FLaME将空间记忆与反事实模型结合，预测结构化干预下空间场的变化。<br>
◆ 提出FLaME-Sim模拟器，生成带真值空间场的多样场景和环境特定问答对，并提供具身机器人接口用于主动感知与测量重建。<br>
◆ 在模拟和真实世界的静态室内WiFi场实验中，覆盖七类推理任务，模拟中整体推理得分比最强基线提升19.9个百分点。<br>
◆ 实验表明，将语言锚定于空间记忆能使具身智能体感知、推理并预测干预对空间过程的影响。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.31362">Spatial Intelligence: Foundations, Architectures, Methodologies, Applications and Challenges</a><p>本文旨在系统梳理空间智能这一通向AGI的基础支柱，通过整合计算机视觉、自然语言处理、3D/4D建模、机器人与认知推理等领域，构建从感知到行动的统一框架。<br>
◆ 提出空间智能的工作定义，追溯空间表征的演化脉络，并阐明其当下受到关注的原因与战略意义。<br>
◆ 建立空间感知表征基础，覆盖2D、3D、4D、语言、音频等单模态表征及其跨模态对齐方法。<br>
◆ 贯通从感知到生成的完整 pipeline，涵盖检测分割等感知任务、符号/几何/LLM驱动的推理，以及场景、视频与世界合成等生成任务。<br>
◆ 系统梳理具身智能体、虚拟/增强现实、地理空间系统、生物医学、智能助手及建筑、体育、文化遗产等应用场景。<br>
◆ 讨论空间智能的能力要求、研究空白、基准评测与真实部署方向，为研究者提供参考、为开发者提供实践指南。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30970">Onboard 3D Spatial Reasoning for Safe and Interactive Language-Guided UAV Planning</a><p>本文提出SARA-3D，用单一语言模型解决室内无人机跟随自然语言指令时的三维空间理解、自主规划与歧义消解问题。<br>
◆ 其三维编码器捕捉房间占用与空闲空间及每个物体的形状、外观、范围和可接近、降落、观察位置，使模型具备几何锚定的空间推理能力。<br>
◆ 模型先推理后行动，将目标物体与各航段航点写成短链再由无人机执行，并在请求歧义时由校准头读取候选计划概率，逐个开放决策向用户提问直至计划唯一。<br>
◆ 训练分四阶段：空间问答、模仿专家计划、带几何奖励的航点级强化学习、在冻结规划器上拟合校准头，且规划模型可部署于Jetson Orin Nano Super机载运行。<br>
◆ 在留出场景中完成87.2%的飞行任务，澄清机制有助于遵循用户意图；在三个扫描场景的41次真实飞行中完成73.2%的任务。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30876">SpaceNeXt: Spatial Understanding Is All About Language-Geometry Consistency</a><p>论文针对现有空间理解方法对语义等价问题回答不一致、预测与物体几何关系脱节的问题，提出SpaceNeXt框架，通过识别每个被引用实例并将其观测提升到共享3D空间来显式建立语言-几何一致性。<br>
◆ 核心思路是让VLM专注于为几何计算做实例识别，而非学习任务特定的答案映射或工具使用策略，从而统一多种空间任务。<br>
◆ 该方法将不同空间任务归结为同一范式，借助共享3D空间中的几何计算保证语言描述与几何事实一致。<br>
◆ 冻结的27B VLM在ReVSI-1K上平均得分85.9，超过GPT-6-Astra及所评估的空间智能体。<br>
◆ 仅用17K样本训练的SpaceNeXt-4B在完整ReVSI上达76.5、VSTI-Bench上达86.5，均超过最强开源基线。<br>
◆ 在OST-Bench、OVO-S-Bench和OSI-Bench上同样优于所评估的基线方法。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30357">LR-Bench: Diagnosing and Mitigating Left-Right Confusion in MLLMs for Human-Centric Spatial Understanding</a><p>论文针对多模态大模型在人物自身参考系下左右判断上存在的系统性混淆问题，提出诊断基准LR-Bench与轻量插件Spatial Latent Prompt（SLP）加以评测和缓解。<br>
◆ LR-Bench包含8048个人工标注二元QA对，覆盖2942张真实图像和1809段视频，涵盖外观、动作姿态、空间关系与时序动态四个维度。<br>
◆ 评测采用二元准确率、镜像配对一致性分数和LLM评判的描述协议三项指标，发现多数开源模型接近随机水平，且输入水平翻转后预测常保持不变，说明错误是系统性的而非随机的。<br>
◆ SLP将现成网格恢复模型得到的Mesh-Derived Part Map作为人体结构先验，通过可学习的部位嵌入和人物相对位置通道注入冻结的视觉token中。<br>
◆ 在冻结主干、可训练参数不足0.1M的条件下，SLP使三个MLLM主干在图像上提升36.9至48.7个百分点、视频上提升27.9至35.8个百分点，并明显优于全参数SFT和LoRA。<br>
◆ 结果表明增益源于结构先验的表示与注入方式而非单纯的域内监督，为多模态大模型的人物中心空间感知提供了轻量、参数高效的范式。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30223">LSM-VLM: Combining Long- and Short-Term Memory with a World Model for 3D Spatial Reasoning</a><p>论文针对视频中物体可见但缺失回答问题所需视角的问题，提出LSM-VLM，将长期场景图与短期鸟瞰地图结合以实现3D空间推理。<br>
◆ 方法上，视觉语言模型在场景图中选定目标节点，若视频覆盖目标位姿则检索对应帧，否则由世界模型沿地图规划路径生成新视角。<br>
◆ 为抑制幻觉影响，系统利用几何置信度更新地图单元，并且仅在地图支持时才将物体纳入场景图。<br>
◆ 通过复用已观测视角，将每个问题的世界模型调用次数从2.4次降至1.7次。<br>
◆ 在Qwen3-VL-8B基础上，VSI-Bench得分69.2%、SQA3D得分63.6%。<br>
◆ 相比微调主干，VSI-Bench提升7.7分，其中相对方向提升27.4分、路径规划提升18.8分。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2610.32177">$Ψ$-0.6: Adaptive Streams of Thought in a Unified Vision-Language World Model</a><p>论文针对AI能力分散于专用模型、难以灵活组合推理的问题，提出统一视觉-语言世界模型Ψ-0.6，以“思维流”在共享推理过程中自适应组合感知、语言、几何与仿真。<br>
◆ 思维流通过共享token接口交错生成与解读图像、文本及显式几何与运动表示，实现多模态中间表示的灵活切换。<br>
◆ 在多视角空间推理上零样本超越领先开源权重模型，借助几何中间表示推理可进一步提升性能。<br>
◆ 支持反事实仿真，能生成并解读想象场景，例如判断移动物体是否会阻碍通路。<br>
◆ 基于任务反馈的强化学习联合优化中间表示的选择、生成与使用，提升视觉问答准确率，且增益可迁移至未见基准。<br>
◆ 该工作为自适应物理推理提供路径，不仅预测物理世界，还能选择推理所用的表示方式。</p></td></tr>
</tbody>
</table>

</details>

<h2 id="slam">SLAM</h2>

[查看全部 241 篇 →](./docs/topics/slam.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34621">LEVEL: Calibrating the LiDAR Elevation Offset to Suppress Vertical Drift in LiDAR Odometry</a><p>论文针对旋转多线激光雷达里程计中由统一俯仰角偏移引起的垂直漂移问题，提出LEVEL插件，通过从输入中去除该偏移并分传感器级和主机级两层标定来抑制漂移。<br>
◆ 揭示硬编码0.205度修正的物理本质：0.05至0.2度的偏移会把平坦地面弯成浅锥，扫描到地图配准将其转化为每度偏移17至35度/公里的俯仰漂移。<br>
◆ 传感器级标定仅从地面锥形估计偏移，无需位姿、惯性数据或真值，并附带可估计性与可靠性检测。<br>
◆ 主机级标定在给定里程计和一条参考序列上用两次运行细化传感器值，实现即插即用且不修改原里程计。<br>
◆ 在KITTI上将KISS-ICP和GenZ-ICP的平均俯仰漂移从5.31和5.39降至0.21和0.27度/公里，并恢复KITTI常数至0.006度以内。<br>
◆ 在Odyssey的26条序列上漂移从3.10和3.33降至0.26和0.38度/公里、高度误差降低9.0和13.3倍，Boreas-RT上高度误差降低10.8和2.0倍，且另有四种管线遵循同一漂移规律。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33859">SmartPNT-WLR: A Diverse-Scenario Multisensor Dataset for Wheel-Legged Robots and a Robust LIVO Framework Incorporating Leg-Kinematic and Wheel-Speed Constraints</a><p>本文针对轮腿机器人多场景测绘中触地冲击与轮地接触变化导致定位漂移的问题，提出了SmartPNT-WLR多传感器数据集与融合腿运动学和轮速约束的鲁棒LIVO框架WLR-LIVO。<br>
◆ 数据集包含17条混合地形测绘路线、12.54公里参考轨迹，集成MID-360激光雷达、双鱼眼相机、两个机载96线激光雷达、IMU、12个腿关节与4个驱动轮测量，并提供原始GNSS观测与手持激光测绘参考。<br>
◆ 以200 Hz POSMind双向平滑轨迹为真值，室外采用紧耦合GNSS/SINS、室内采用松耦合扫描到地图与HG4930 IMU进行地理参考与评估。<br>
◆ 基准测试发现FAST-LIVO2在触地后存在位移误差、多层路线存在垂直漂移，暴露了接触状态切换时运动约束缺失的问题。<br>
◆ WLR-LIVO利用承载轮估计MID-360 IMU速度，在落地前后用支撑速度恢复缺失的速度增量，并在滚动与跨越阶段提供方向速度观测或三维速度边界约束。<br>
◆ 实时运行中WLR-LIVO相对FAST-LIVO2将路线平均对齐位置RMSE降低71.5%，在17条路线中的11条上误差更低。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.28101">The Bend Is in the Data: Apparent Beam Elevation Offsets in Six Public LiDAR Datasets, Estimated from Gravity</a><p>论文发现六个公开LiDAR数据集的点云存在系统性光束俯仰角标定误差，并提出利用数据集自身加速度计估计该偏差的无需真值轨迹的校正方法。<br>
◆ 在统一协议下运行五种开源方法，发现多数数据集上所有方法的轨迹均逆重力弯曲，倾斜随距离线性增长，每100米达零点几度，且符号随LiDAR单元而非方法变化。<br>
◆ 公开点云表现为每束俯仰角存在该单元恒定的0.075至0.24度偏差，使平坦地面呈浅锥状。<br>
◆ 方法通过测量轨迹弯曲与加速度计重力方向的偏差，将抵消弯曲的俯仰角偏移作为该LiDAR单元的校正量。<br>
◆ 五种方法校正后弯曲在中位数0.02度内消除（除一方法在两个单元上），七个单元中六个的留出序列验证校正精度在0.02度内。<br>
◆ 在KITTI原始记录上五种方法零弯曲点为0.185至0.203度，留出序列为0.200度，与先前工作0.205至0.22度的校正一致；校正使118对中的116对弯曲减小，119对中90对绝对位置误差降低超3%，垂直误差减半，并发布校正数据与开源工具。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2605.22018">FRED: A Multi-Modal Autonomous Driving Dataset for Flooded Road Environments</a><p>本文提出了FRED数据集，据我们所知，这是首个专门针对道路积水灾害场景收集数据的多模态自动驾驶数据集。<br>
◆首次提供涵盖洪涝期间及事后五个地点的多模态数据，包含高分辨率相机图像、64线激光雷达点云及RTK GNSS校正的IMU数据。<br>
◆数据集同时采用KITTI风格与RTMaps两种格式发布，兼顾了现有工具的易集成性与车辆数据的直接回放需求。<br>
◆提供语义标注以支持水害检测的训练与评估，兼容单传感器及传感器融合方法。<br>
◆额外提供位置、速度及干燥条件数据，不仅助力结合地图的基于位置检测方法开发，还能评估定位与SLAM等任务。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2603.16273">GenZ-LIO: Generalizable LiDAR-Inertial Odometry Beyond Confined-Open Boundaries</a> · <a href="https://github.com/cocel-postech/genz-lio">代码</a><p>本文针对野外机器人在受限与开阔空间切换时激光雷达扫描密度和局部几何结构剧烈变化导致LIO鲁棒性与效率下降的问题，提出可泛化的LIO框架GenZ-LIO以适配空间尺度变化。<br>
◆ 提出尺度感知自适应体素化，在空间尺度变化时动态调节扫描下采样。<br>
◆ 提出混合度量状态更新，在不同几何结构下融合点到面与点到点残差。<br>
◆ 提出体素剪枝对应搜索，实现高效的点到点匹配。<br>
◆ 在九个公开数据集的42个序列及新采集的NarrowWide数据集上进行了全面评估。<br>
◆ 结果表明GenZ-LIO在各序列上保持稳定位姿估计且不发散，验证了其在测试野外条件下的实用鲁棒性。</p></td></tr>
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
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34621">LEVEL: Calibrating the LiDAR Elevation Offset to Suppress Vertical Drift in LiDAR Odometry</a><details><summary>摘要</summary>论文针对旋转多线激光雷达里程计中由统一俯仰角偏移引起的垂直漂移问题，提出LEVEL插件，通过从输入中去除该偏移并分传感器级和主机级两层标定来抑制漂移。<br>
◆ 揭示硬编码0.205度修正的物理本质：0.05至0.2度的偏移会把平坦地面弯成浅锥，扫描到地图配准将其转化为每度偏移17至35度/公里的俯仰漂移。<br>
◆ 传感器级标定仅从地面锥形估计偏移，无需位姿、惯性数据或真值，并附带可估计性与可靠性检测。<br>
◆ 主机级标定在给定里程计和一条参考序列上用两次运行细化传感器值，实现即插即用且不修改原里程计。<br>
◆ 在KITTI上将KISS-ICP和GenZ-ICP的平均俯仰漂移从5.31和5.39降至0.21和0.27度/公里，并恢复KITTI常数至0.006度以内。<br>
◆ 在Odyssey的26条序列上漂移从3.10和3.33降至0.26和0.38度/公里、高度误差降低9.0和13.3倍，Boreas-RT上高度误差降低10.8和2.0倍，且另有四种管线遵循同一漂移规律。</details></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33859">SmartPNT-WLR: A Diverse-Scenario Multisensor Dataset for Wheel-Legged Robots and a Robust LIVO Framework Incorporating Leg-Kinematic and Wheel-Speed Constraints</a><details><summary>摘要</summary>本文针对轮腿机器人多场景测绘中触地冲击与轮地接触变化导致定位漂移的问题，提出了SmartPNT-WLR多传感器数据集与融合腿运动学和轮速约束的鲁棒LIVO框架WLR-LIVO。<br>
◆ 数据集包含17条混合地形测绘路线、12.54公里参考轨迹，集成MID-360激光雷达、双鱼眼相机、两个机载96线激光雷达、IMU、12个腿关节与4个驱动轮测量，并提供原始GNSS观测与手持激光测绘参考。<br>
◆ 以200 Hz POSMind双向平滑轨迹为真值，室外采用紧耦合GNSS/SINS、室内采用松耦合扫描到地图与HG4930 IMU进行地理参考与评估。<br>
◆ 基准测试发现FAST-LIVO2在触地后存在位移误差、多层路线存在垂直漂移，暴露了接触状态切换时运动约束缺失的问题。<br>
◆ WLR-LIVO利用承载轮估计MID-360 IMU速度，在落地前后用支撑速度恢复缺失的速度增量，并在滚动与跨越阶段提供方向速度观测或三维速度边界约束。<br>
◆ 实时运行中WLR-LIVO相对FAST-LIVO2将路线平均对齐位置RMSE降低71.5%，在17条路线中的11条上误差更低。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.28101">The Bend Is in the Data: Apparent Beam Elevation Offsets in Six Public LiDAR Datasets, Estimated from Gravity</a><details><summary>摘要</summary>论文发现六个公开LiDAR数据集的点云存在系统性光束俯仰角标定误差，并提出利用数据集自身加速度计估计该偏差的无需真值轨迹的校正方法。<br>
◆ 在统一协议下运行五种开源方法，发现多数数据集上所有方法的轨迹均逆重力弯曲，倾斜随距离线性增长，每100米达零点几度，且符号随LiDAR单元而非方法变化。<br>
◆ 公开点云表现为每束俯仰角存在该单元恒定的0.075至0.24度偏差，使平坦地面呈浅锥状。<br>
◆ 方法通过测量轨迹弯曲与加速度计重力方向的偏差，将抵消弯曲的俯仰角偏移作为该LiDAR单元的校正量。<br>
◆ 五种方法校正后弯曲在中位数0.02度内消除（除一方法在两个单元上），七个单元中六个的留出序列验证校正精度在0.02度内。<br>
◆ 在KITTI原始记录上五种方法零弯曲点为0.185至0.203度，留出序列为0.200度，与先前工作0.205至0.22度的校正一致；校正使118对中的116对弯曲减小，119对中90对绝对位置误差降低超3%，垂直误差减半，并发布校正数据与开源工具。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2605.22018">FRED: A Multi-Modal Autonomous Driving Dataset for Flooded Road Environments</a><details><summary>摘要</summary>本文提出了FRED数据集，据我们所知，这是首个专门针对道路积水灾害场景收集数据的多模态自动驾驶数据集。<br>
◆首次提供涵盖洪涝期间及事后五个地点的多模态数据，包含高分辨率相机图像、64线激光雷达点云及RTK GNSS校正的IMU数据。<br>
◆数据集同时采用KITTI风格与RTMaps两种格式发布，兼顾了现有工具的易集成性与车辆数据的直接回放需求。<br>
◆提供语义标注以支持水害检测的训练与评估，兼容单传感器及传感器融合方法。<br>
◆额外提供位置、速度及干燥条件数据，不仅助力结合地图的基于位置检测方法开发，还能评估定位与SLAM等任务。</details></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2603.16273">GenZ-LIO: Generalizable LiDAR-Inertial Odometry Beyond Confined-Open Boundaries</a> · <a href="https://github.com/cocel-postech/genz-lio">代码</a><details><summary>摘要</summary>本文针对野外机器人在受限与开阔空间切换时激光雷达扫描密度和局部几何结构剧烈变化导致LIO鲁棒性与效率下降的问题，提出可泛化的LIO框架GenZ-LIO以适配空间尺度变化。<br>
◆ 提出尺度感知自适应体素化，在空间尺度变化时动态调节扫描下采样。<br>
◆ 提出混合度量状态更新，在不同几何结构下融合点到面与点到点残差。<br>
◆ 提出体素剪枝对应搜索，实现高效的点到点匹配。<br>
◆ 在九个公开数据集的42个序列及新采集的NarrowWide数据集上进行了全面评估。<br>
◆ 结果表明GenZ-LIO在各序列上保持稳定位姿估计且不发散，验证了其在测试野外条件下的实用鲁棒性。</details></td></tr>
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
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="几何退化与可观测性">几何退化与可观测性</h2>

[查看全部 643 篇 →](./docs/topics/几何退化与可观测性.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34406">DCSCI: A LiDAR-derived index of canopy structural complexity based on spherical directional representation</a><p>针对现有LiDAR冠层结构复杂度指数方向性表征不足且易受尺度、朝向、样地边界和地形影响的问题，本文提出基于球坐标方向表征的冠层结构复杂度指数DCSCI。<br>
◆ 方法上，将冠层点云投影到单位球面，结合有效扇区体积归一化、球面核密度估计及相对特定均匀参考的相对熵来量化方向均匀性。<br>
◆ 构建边界感知、地形自适应的分析域，无需高度归一化即可适应不同样地几何和坡地地形。<br>
◆ 利用中美10个站点1037个野外LiDAR样地及模拟数据验证，DCSCI随冠层密度和垂直分层增加而增大，且矮多层林高于高单层林，显示受冠层高度混杂影响较小。<br>
◆ 对XY、XZ、YZ分布相同的场景，冠层熵CE相同而DCSCI不同，表明其能额外刻画三维冠层排列信息。<br>
◆ DCSCI对方位旋转稳定（相对范围≤0.040%），与冠层覆盖度相关（R²=0.50）且在覆盖度饱和附近仍保留变异，约束冠层高度后与CE关系增强。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33859">SmartPNT-WLR: A Diverse-Scenario Multisensor Dataset for Wheel-Legged Robots and a Robust LIVO Framework Incorporating Leg-Kinematic and Wheel-Speed Constraints</a><p>本文针对轮腿机器人多场景测绘中触地冲击与轮地接触变化导致定位漂移的问题，提出了SmartPNT-WLR多传感器数据集与融合腿运动学和轮速约束的鲁棒LIVO框架WLR-LIVO。<br>
◆ 数据集包含17条混合地形测绘路线、12.54公里参考轨迹，集成MID-360激光雷达、双鱼眼相机、两个机载96线激光雷达、IMU、12个腿关节与4个驱动轮测量，并提供原始GNSS观测与手持激光测绘参考。<br>
◆ 以200 Hz POSMind双向平滑轨迹为真值，室外采用紧耦合GNSS/SINS、室内采用松耦合扫描到地图与HG4930 IMU进行地理参考与评估。<br>
◆ 基准测试发现FAST-LIVO2在触地后存在位移误差、多层路线存在垂直漂移，暴露了接触状态切换时运动约束缺失的问题。<br>
◆ WLR-LIVO利用承载轮估计MID-360 IMU速度，在落地前后用支撑速度恢复缺失的速度增量，并在滚动与跨越阶段提供方向速度观测或三维速度边界约束。<br>
◆ 实时运行中WLR-LIVO相对FAST-LIVO2将路线平均对齐位置RMSE降低71.5%，在17条路线中的11条上误差更低。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32613">Developing Traffic Signal Digital Shadows from Roadside LiDAR and SPaT Data: Automated Network Reconstruction and Vehicle Trajectory Replay</a><p>本文针对信号交叉口微观仿真建模依赖人工调查的问题，提出利用路侧LiDAR与SPaT数据自动构建SUMO仿真模型并回放车辆轨迹的流程。<br>
◆ 创新点在于从车辆检测数据中自动提取道路几何、交叉口中心、车道配置和停车线位置，实现网络自动重构。<br>
◆ 方法上将滤波后的车辆轨迹转换为仿真车辆，并把观测到的信号状态映射到对应轨迹，形成单向离线数据流的数字影子。<br>
◆ 在美国格林斯伯勒East Market与Dudley街交叉口的六段30分钟记录中评估，99.4%轨迹完整，位置RMSE为0.76至0.99米。<br>
◆ 单一重构网络生成3032条车辆轨迹，95%轨迹与观测位置偏差在1.9米内，LiDAR车辆计数平均准确率为93.7%。<br>
◆ 回放等待时间与记录吻合，如21%绿灯相位平均等待14.0秒，而64%绿灯相位仅2.0至2.3秒，表明固定路侧传感可少人工调整地支撑仿真网络与需求。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32502">Caladan: Multimodal 3D World Generation</a><p>Caladan旨在解决现有3D世界生成方法依赖逆渲染恢复外观、仅在传感器空间生成观测或解耦几何生成与传感器渲染的局限，提出一种统一3D生成与原生传感器渲染的多模态3D世界生成器。<br>
◆ 采用无潜变量的流匹配方法生成由几何与传感器属性组成的粗场景表示，并通过单次前馈提升为3D高斯。<br>
◆ 在全部传感器域的并集上进行对抗训练，使表示支持逼真的相机与LiDAR渲染，并具备视角相关强度与射线丢失建模能力。<br>
◆ 可对无界室内外环境进行多数据模态的可控生成，联合生成场景结构与传感器外观。<br>
◆ 在真实室内外数据集上，图像与LiDAR指标均优于条件场景生成器和专用LiDAR生成器，真实感匹配多相机视频模型且几何一致性更高。<br>
◆ 场景生成速度最高提升一个数量级。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32189">TriNav-UAV: Benchmarking Task-Dependent Behavior in Aerial Vision-Language Navigation</a><p>本文针对室内空中视觉语言导航中三类任务（类别目标导航、实例目标导航、路线跟随导航）通常在不同场景中独立评估、难以区分目标语义与场景变化对智能体行为影响的问题，提出了统一基准TriNav-UAV及导航框架HOVER。<br>
◆ 构建TriNav-UAV统一基准，通过配对轨迹将三类任务连接起来，提供同步的前视RGB-D与全向LiDAR观测，并附带轨迹对齐的物体状态关联信息。<br>
◆ 通过在不同任务间匹配场景与初始位姿，在物理条件固定的前提下隔离物体语义变化对智能体动作的影响，从而 disentangle 目标语义与场景变化的作用。<br>
◆ 行为评估发现，智能体虽能在不同任务要求下识别目标，却难以将目标识别转化为符合任务需求的导航决策，揭示了识别与决策之间的鸿沟。<br>
◆ 提出HOVER框架，利用互补的RGB-D与LiDAR信息生成任务条件化的空间证据先验，用以引导导航策略。<br>
◆ 在未见场景上的大量实验表明，HOVER在不同架构下均能提升导航性能，代码与数据集将公开释放。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.31680">Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation</a><p>本文针对缺乏对基础VLA导航模型与模块化导航栈进行独立闭环对比的问题，在两种腿式机器人、两种仿真器、两栋重建建筑、六条路线和五种未建图障碍场景中开展了540次闭环仿真，对比了零样本Alpamayo、加装LiDAR安全护盾的Alpamayo与ROS 2 Nav2基线。<br>
◆ 方法上以Nav2为模块化基线，在Unitree G1人形与Go2四足机器人上分别于MuJoCo和IsaacSim中评估，并额外设置G1相机配置匹配实验。<br>
◆ 默认相机与0.60m无碰撞标准下，Nav2成功率为76.7%且零跌倒，Alpamayo仅6.7%且70.8%的运行发生碰撞。<br>
◆ 加装Nav2反应式LiDAR护盾反而使Alpamayo成功率降至4.2%，碰撞与跌倒均增加。<br>
◆ 将G1相机配置匹配到Alpamayo基准设置后成功率由8.3%升至43.3%，但仍低于Nav2的70.0%，放宽到达半径至5.0m结论不变。<br>
◆ 结果表明在所评估的已建图室内路线上模块化导航更优，并揭示聚合成功率会掩盖性能退化、物理碰撞及对部署配置的敏感性。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.29779">Conscious Frontier Analysis Model: Learning-Based Path Planning for PointGoal Navigation</a><p>本文针对无先验地图下PointGoal导航受环境不确定性影响的问题，提出一种基于部分可观测马尔可夫决策过程的有意识前沿分析模型，利用合成地图训练并结合强化学习进行路径规划。<br>
◆ 模型通过选择已知与未知区域之间的前沿点，在无先验建图条件下高效探索并规划路径。<br>
◆ 采用改进的基于信念的贝尔曼方程评估未达目标的代价，从而选取代价最小的前沿。<br>
◆ 训练改进的ResNet18模型识别各前沿的代价与有价值属性。<br>
◆ 在Matterport3D数据集与Habitat仿真器上验证，路径成功完成率达90.7%，分别优于传统前沿模型27.9%、主动神经SLAM 14.3%和学习增强模型2.8%。<br>
◆ 部分路径上归一化路径长度优于Habitat最先进基线3.6%，并在真实机器人上验证有效，支持3D激光雷达、2D激光雷达和RGB-D感知。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.29328">CloudWeaver: Generative 3D Cloud Reconstruction from a Single Satellite Image</a><p>CloudWeaver针对单张卫星俯视图重建三维云场这一欠约束问题，提出基于生成式流匹配的方法生成多样且合理的三维云结构。<br>
◆ 训练条件流匹配模型在任意位置和方向生成垂直云幕，以雷达和LiDAR观测的云幕作为监督信号，绕开稠密三维真值缺失的难题。<br>
◆ 推理时通过采样相交云幕、在交点处强制一致性并插值填补剩余空隙，组装出完整三维云体积。<br>
◆ 在两个数据集上实验表明，该方法在分布真实性上显著提升，同时保持有竞争力的逐点精度和强概率性能。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.27969">Omnidirectional Terrain Classification for Single-Camera Mobile Robots Using Panoramas From a LiDAR-Conditioned Diffusion Model</a><p>论文针对仅配单前视相机和360°激光雷达的移动机器人难以感知非前方地面类别的问题，提出用激光雷达条件扩散模型推断缺失的全景外观并仅在雷达测得地面处使用。<br>
◆ 扩散模型以当前前视图像和激光雷达扫描为条件生成360°全景，并保留实测的前方像素。<br>
◆ 冻结的分割模型对全景进行分割，仅在激光雷达地面点采样类别概率并池化到1米网格，确保生成图像不引入空间测量。<br>
◆ 梯度提升分类器将上述特征与激光雷达几何、鸟瞰特征及前视语义融合，完成全向地形分类。<br>
◆ 在ShanghaiTech Mapping Robot单次遍历数据上评估，64.5%的标注地面网格位于前视相机视野之外。<br>
◆ 相比无生成特征的基线，视野外F1在人行道由57.8升至67.7、道路由51.4升至63.6，宏F1由44.2升至49.6，人工评估的视野外准确率由67.3%升至76.2%。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.27577">FlowGuide: Future Motion-Aware Attention with Hazard Anticipation for Monocular End-to-End Driving</a><p>FlowGuide针对单目端到端驾驶策略“关注什么、能否预判他车运动”两大问题，提出用预测未来光流引导注意力并预警危险的方法。<br>
◆ 首次在无LiDAR、多摄像头和语言模型的单目端到端模型中，用预测的多尺度未来光流训练空间注意力，使其聚焦于运动即将变化的区域。<br>
◆ 从同一光流预测中导出危险信号，并通过推理时仲裁机制触发提前制动。<br>
◆ 在CARLA LAV路线闭环评测中，驾驶分数提升28%、违章分数提升24%，与移动参与者碰撞减少57%、与骑行者碰撞减少63%，且与专家驾驶性能偏差最小。<br>
◆ 相同设置下在Longest6上驾驶分数超越基线24%；消融表明增益来自“预判”而非光流作为额外输入，输入观测光流反而降低性能。<br>
◆ 预测未来光流引导的注意力覆盖的交通参与者是基线的4倍，并能提前2秒关注触发专家制动的目标。</p></td></tr>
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
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34406">DCSCI: A LiDAR-derived index of canopy structural complexity based on spherical directional representation</a><details><summary>摘要</summary>针对现有LiDAR冠层结构复杂度指数方向性表征不足且易受尺度、朝向、样地边界和地形影响的问题，本文提出基于球坐标方向表征的冠层结构复杂度指数DCSCI。<br>
◆ 方法上，将冠层点云投影到单位球面，结合有效扇区体积归一化、球面核密度估计及相对特定均匀参考的相对熵来量化方向均匀性。<br>
◆ 构建边界感知、地形自适应的分析域，无需高度归一化即可适应不同样地几何和坡地地形。<br>
◆ 利用中美10个站点1037个野外LiDAR样地及模拟数据验证，DCSCI随冠层密度和垂直分层增加而增大，且矮多层林高于高单层林，显示受冠层高度混杂影响较小。<br>
◆ 对XY、XZ、YZ分布相同的场景，冠层熵CE相同而DCSCI不同，表明其能额外刻画三维冠层排列信息。<br>
◆ DCSCI对方位旋转稳定（相对范围≤0.040%），与冠层覆盖度相关（R²=0.50）且在覆盖度饱和附近仍保留变异，约束冠层高度后与CE关系增强。</details></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33859">SmartPNT-WLR: A Diverse-Scenario Multisensor Dataset for Wheel-Legged Robots and a Robust LIVO Framework Incorporating Leg-Kinematic and Wheel-Speed Constraints</a><details><summary>摘要</summary>本文针对轮腿机器人多场景测绘中触地冲击与轮地接触变化导致定位漂移的问题，提出了SmartPNT-WLR多传感器数据集与融合腿运动学和轮速约束的鲁棒LIVO框架WLR-LIVO。<br>
◆ 数据集包含17条混合地形测绘路线、12.54公里参考轨迹，集成MID-360激光雷达、双鱼眼相机、两个机载96线激光雷达、IMU、12个腿关节与4个驱动轮测量，并提供原始GNSS观测与手持激光测绘参考。<br>
◆ 以200 Hz POSMind双向平滑轨迹为真值，室外采用紧耦合GNSS/SINS、室内采用松耦合扫描到地图与HG4930 IMU进行地理参考与评估。<br>
◆ 基准测试发现FAST-LIVO2在触地后存在位移误差、多层路线存在垂直漂移，暴露了接触状态切换时运动约束缺失的问题。<br>
◆ WLR-LIVO利用承载轮估计MID-360 IMU速度，在落地前后用支撑速度恢复缺失的速度增量，并在滚动与跨越阶段提供方向速度观测或三维速度边界约束。<br>
◆ 实时运行中WLR-LIVO相对FAST-LIVO2将路线平均对齐位置RMSE降低71.5%，在17条路线中的11条上误差更低。</details></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32613">Developing Traffic Signal Digital Shadows from Roadside LiDAR and SPaT Data: Automated Network Reconstruction and Vehicle Trajectory Replay</a><details><summary>摘要</summary>本文针对信号交叉口微观仿真建模依赖人工调查的问题，提出利用路侧LiDAR与SPaT数据自动构建SUMO仿真模型并回放车辆轨迹的流程。<br>
◆ 创新点在于从车辆检测数据中自动提取道路几何、交叉口中心、车道配置和停车线位置，实现网络自动重构。<br>
◆ 方法上将滤波后的车辆轨迹转换为仿真车辆，并把观测到的信号状态映射到对应轨迹，形成单向离线数据流的数字影子。<br>
◆ 在美国格林斯伯勒East Market与Dudley街交叉口的六段30分钟记录中评估，99.4%轨迹完整，位置RMSE为0.76至0.99米。<br>
◆ 单一重构网络生成3032条车辆轨迹，95%轨迹与观测位置偏差在1.9米内，LiDAR车辆计数平均准确率为93.7%。<br>
◆ 回放等待时间与记录吻合，如21%绿灯相位平均等待14.0秒，而64%绿灯相位仅2.0至2.3秒，表明固定路侧传感可少人工调整地支撑仿真网络与需求。</details></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32502">Caladan: Multimodal 3D World Generation</a><details><summary>摘要</summary>Caladan旨在解决现有3D世界生成方法依赖逆渲染恢复外观、仅在传感器空间生成观测或解耦几何生成与传感器渲染的局限，提出一种统一3D生成与原生传感器渲染的多模态3D世界生成器。<br>
◆ 采用无潜变量的流匹配方法生成由几何与传感器属性组成的粗场景表示，并通过单次前馈提升为3D高斯。<br>
◆ 在全部传感器域的并集上进行对抗训练，使表示支持逼真的相机与LiDAR渲染，并具备视角相关强度与射线丢失建模能力。<br>
◆ 可对无界室内外环境进行多数据模态的可控生成，联合生成场景结构与传感器外观。<br>
◆ 在真实室内外数据集上，图像与LiDAR指标均优于条件场景生成器和专用LiDAR生成器，真实感匹配多相机视频模型且几何一致性更高。<br>
◆ 场景生成速度最高提升一个数量级。</details></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32189">TriNav-UAV: Benchmarking Task-Dependent Behavior in Aerial Vision-Language Navigation</a><details><summary>摘要</summary>本文针对室内空中视觉语言导航中三类任务（类别目标导航、实例目标导航、路线跟随导航）通常在不同场景中独立评估、难以区分目标语义与场景变化对智能体行为影响的问题，提出了统一基准TriNav-UAV及导航框架HOVER。<br>
◆ 构建TriNav-UAV统一基准，通过配对轨迹将三类任务连接起来，提供同步的前视RGB-D与全向LiDAR观测，并附带轨迹对齐的物体状态关联信息。<br>
◆ 通过在不同任务间匹配场景与初始位姿，在物理条件固定的前提下隔离物体语义变化对智能体动作的影响，从而 disentangle 目标语义与场景变化的作用。<br>
◆ 行为评估发现，智能体虽能在不同任务要求下识别目标，却难以将目标识别转化为符合任务需求的导航决策，揭示了识别与决策之间的鸿沟。<br>
◆ 提出HOVER框架，利用互补的RGB-D与LiDAR信息生成任务条件化的空间证据先验，用以引导导航策略。<br>
◆ 在未见场景上的大量实验表明，HOVER在不同架构下均能提升导航性能，代码与数据集将公开释放。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.31680">Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation</a><details><summary>摘要</summary>本文针对缺乏对基础VLA导航模型与模块化导航栈进行独立闭环对比的问题，在两种腿式机器人、两种仿真器、两栋重建建筑、六条路线和五种未建图障碍场景中开展了540次闭环仿真，对比了零样本Alpamayo、加装LiDAR安全护盾的Alpamayo与ROS 2 Nav2基线。<br>
◆ 方法上以Nav2为模块化基线，在Unitree G1人形与Go2四足机器人上分别于MuJoCo和IsaacSim中评估，并额外设置G1相机配置匹配实验。<br>
◆ 默认相机与0.60m无碰撞标准下，Nav2成功率为76.7%且零跌倒，Alpamayo仅6.7%且70.8%的运行发生碰撞。<br>
◆ 加装Nav2反应式LiDAR护盾反而使Alpamayo成功率降至4.2%，碰撞与跌倒均增加。<br>
◆ 将G1相机配置匹配到Alpamayo基准设置后成功率由8.3%升至43.3%，但仍低于Nav2的70.0%，放宽到达半径至5.0m结论不变。<br>
◆ 结果表明在所评估的已建图室内路线上模块化导航更优，并揭示聚合成功率会掩盖性能退化、物理碰撞及对部署配置的敏感性。</details></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.29779">Conscious Frontier Analysis Model: Learning-Based Path Planning for PointGoal Navigation</a><details><summary>摘要</summary>本文针对无先验地图下PointGoal导航受环境不确定性影响的问题，提出一种基于部分可观测马尔可夫决策过程的有意识前沿分析模型，利用合成地图训练并结合强化学习进行路径规划。<br>
◆ 模型通过选择已知与未知区域之间的前沿点，在无先验建图条件下高效探索并规划路径。<br>
◆ 采用改进的基于信念的贝尔曼方程评估未达目标的代价，从而选取代价最小的前沿。<br>
◆ 训练改进的ResNet18模型识别各前沿的代价与有价值属性。<br>
◆ 在Matterport3D数据集与Habitat仿真器上验证，路径成功完成率达90.7%，分别优于传统前沿模型27.9%、主动神经SLAM 14.3%和学习增强模型2.8%。<br>
◆ 部分路径上归一化路径长度优于Habitat最先进基线3.6%，并在真实机器人上验证有效，支持3D激光雷达、2D激光雷达和RGB-D感知。</details></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.29328">CloudWeaver: Generative 3D Cloud Reconstruction from a Single Satellite Image</a><details><summary>摘要</summary>CloudWeaver针对单张卫星俯视图重建三维云场这一欠约束问题，提出基于生成式流匹配的方法生成多样且合理的三维云结构。<br>
◆ 训练条件流匹配模型在任意位置和方向生成垂直云幕，以雷达和LiDAR观测的云幕作为监督信号，绕开稠密三维真值缺失的难题。<br>
◆ 推理时通过采样相交云幕、在交点处强制一致性并插值填补剩余空隙，组装出完整三维云体积。<br>
◆ 在两个数据集上实验表明，该方法在分布真实性上显著提升，同时保持有竞争力的逐点精度和强概率性能。</details></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.27969">Omnidirectional Terrain Classification for Single-Camera Mobile Robots Using Panoramas From a LiDAR-Conditioned Diffusion Model</a><details><summary>摘要</summary>论文针对仅配单前视相机和360°激光雷达的移动机器人难以感知非前方地面类别的问题，提出用激光雷达条件扩散模型推断缺失的全景外观并仅在雷达测得地面处使用。<br>
◆ 扩散模型以当前前视图像和激光雷达扫描为条件生成360°全景，并保留实测的前方像素。<br>
◆ 冻结的分割模型对全景进行分割，仅在激光雷达地面点采样类别概率并池化到1米网格，确保生成图像不引入空间测量。<br>
◆ 梯度提升分类器将上述特征与激光雷达几何、鸟瞰特征及前视语义融合，完成全向地形分类。<br>
◆ 在ShanghaiTech Mapping Robot单次遍历数据上评估，64.5%的标注地面网格位于前视相机视野之外。<br>
◆ 相比无生成特征的基线，视野外F1在人行道由57.8升至67.7、道路由51.4升至63.6，宏F1由44.2升至49.6，人工评估的视野外准确率由67.3%升至76.2%。</details></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.27577">FlowGuide: Future Motion-Aware Attention with Hazard Anticipation for Monocular End-to-End Driving</a><details><summary>摘要</summary>FlowGuide针对单目端到端驾驶策略“关注什么、能否预判他车运动”两大问题，提出用预测未来光流引导注意力并预警危险的方法。<br>
◆ 首次在无LiDAR、多摄像头和语言模型的单目端到端模型中，用预测的多尺度未来光流训练空间注意力，使其聚焦于运动即将变化的区域。<br>
◆ 从同一光流预测中导出危险信号，并通过推理时仲裁机制触发提前制动。<br>
◆ 在CARLA LAV路线闭环评测中，驾驶分数提升28%、违章分数提升24%，与移动参与者碰撞减少57%、与骑行者碰撞减少63%，且与专家驾驶性能偏差最小。<br>
◆ 相同设置下在Longest6上驾驶分数超越基线24%；消融表明增益来自“预判”而非光流作为额外输入，输入观测光流反而降低性能。<br>
◆ 预测未来光流引导的注意力覆盖的交通参与者是基线的4倍，并能提前2秒关注触发专家制动的目标。</details></td></tr>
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

[查看全部 36 篇 →](./docs/topics/气压辅助导航与高度估计.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34621">LEVEL: Calibrating the LiDAR Elevation Offset to Suppress Vertical Drift in LiDAR Odometry</a><p>论文针对旋转多线激光雷达里程计中由统一俯仰角偏移引起的垂直漂移问题，提出LEVEL插件，通过从输入中去除该偏移并分传感器级和主机级两层标定来抑制漂移。<br>
◆ 揭示硬编码0.205度修正的物理本质：0.05至0.2度的偏移会把平坦地面弯成浅锥，扫描到地图配准将其转化为每度偏移17至35度/公里的俯仰漂移。<br>
◆ 传感器级标定仅从地面锥形估计偏移，无需位姿、惯性数据或真值，并附带可估计性与可靠性检测。<br>
◆ 主机级标定在给定里程计和一条参考序列上用两次运行细化传感器值，实现即插即用且不修改原里程计。<br>
◆ 在KITTI上将KISS-ICP和GenZ-ICP的平均俯仰漂移从5.31和5.39降至0.21和0.27度/公里，并恢复KITTI常数至0.006度以内。<br>
◆ 在Odyssey的26条序列上漂移从3.10和3.33降至0.26和0.38度/公里、高度误差降低9.0和13.3倍，Boreas-RT上高度误差降低10.8和2.0倍，且另有四种管线遵循同一漂移规律。</p></td></tr>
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
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34621">LEVEL: Calibrating the LiDAR Elevation Offset to Suppress Vertical Drift in LiDAR Odometry</a><details><summary>摘要</summary>论文针对旋转多线激光雷达里程计中由统一俯仰角偏移引起的垂直漂移问题，提出LEVEL插件，通过从输入中去除该偏移并分传感器级和主机级两层标定来抑制漂移。<br>
◆ 揭示硬编码0.205度修正的物理本质：0.05至0.2度的偏移会把平坦地面弯成浅锥，扫描到地图配准将其转化为每度偏移17至35度/公里的俯仰漂移。<br>
◆ 传感器级标定仅从地面锥形估计偏移，无需位姿、惯性数据或真值，并附带可估计性与可靠性检测。<br>
◆ 主机级标定在给定里程计和一条参考序列上用两次运行细化传感器值，实现即插即用且不修改原里程计。<br>
◆ 在KITTI上将KISS-ICP和GenZ-ICP的平均俯仰漂移从5.31和5.39降至0.21和0.27度/公里，并恢复KITTI常数至0.006度以内。<br>
◆ 在Odyssey的26条序列上漂移从3.10和3.33降至0.26和0.38度/公里、高度误差降低9.0和13.3倍，Boreas-RT上高度误差降低10.8和2.0倍，且另有四种管线遵循同一漂移规律。</details></td></tr>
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
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="vln">VLN</h2>

[查看全部 512 篇 →](./docs/topics/vln.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34667">Angular Low-Frequency Modeling and Action Refinement for General Vision-and-Language Navigation</a><p>本文针对通用视觉语言导航中跨场景、指令风格、任务泛化及仿真到真实迁移的挑战，提出频率引导学习与动作精炼方法FLARE-Nav。<br>
◆ 创新点一：引入全景观测的角度低频空间表示，并通过频率引导的空间表示学习将其融入世界模型训练，以提升空间理解与泛化能力。<br>
◆ 创新点二：设计时空动作精炼模块STAR，将预测的空间表示与导航历史结合，通过停止调整、候选评估和按需重采样来精炼导航决策。<br>
◆ 实验在四个泛化维度上评估，FLARE-Nav整体表现最佳，在GSA-R2R N-Basic划分上SPL较Memoir提升4.18个百分点。<br>
◆ 行为分析表明，该方法有效减少了方向选择错误和停止决策错误。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33969">Let Tokens Compete Across Frames: Event-Structured Visual Memory Compression for VLN</a><p>该论文针对视觉语言导航中上下文预算有限、现有先选帧再剪token的压缩方式易重复分配容量并忽略当前感知与历史记忆不对称的问题，提出免训练的事件结构化视觉记忆压缩框架。<br>
◆ 提出新颖性引导的事件锚定，从候选历史中选取视觉内容尚未被当前观测和已选锚点覆盖的关键事件帧。<br>
◆ 提出锚点约束的时空压缩，以有序锚点划分区间，让各锚点及中间帧的token在共享预算内跨帧竞争。<br>
◆ 保持当前观测完整，且无需动作查询注意力或额外视觉编码器前向计算。<br>
◆ 在R2R-CE val-unseen上，相比StreamVLN成功率提升2.72个百分点，同时视觉token减少62.2%。<br>
◆ 刷新阶段FLOPs和延迟分别降低64.1%和25.4%，验证了压缩效率与导航性能的兼顾。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2608.03143">From Routes to Steps: Separating Semantic Progress from Local Execution in Long-Horizon Vision-and-Language Navigation</a> · <a href="https://sisyphus-hxy.github.io/Route2Step/">代码</a><p>本文针对视觉语言导航中语义进度跟踪与局部动作执行难以区分的问题，提出Route2Step框架，通过显式步骤级接口将二者解耦。<br>
◆ 框架包含指令分析模块，从全局指令和视觉历史预测当前步骤状态，动作生成模块基于该状态与近期观测生成局部动作块。<br>
◆ 提出E-SPA步骤对齐方法，无需人工时间标注即可将子指令与路线演示对应，实现进度状态监督，仅对正确子指令下反复失败的轨迹施加直接动作监督。<br>
◆ 在R2R-CE上成功率从48.1%提升至55.3%，SPL从43.3%提升至48.2%，仅需11.5K直接动作监督状态却利用190K状态级纠错样本。<br>
◆ 在真实室内外环境中验证了方法的实际适用性。</p></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.28974">FedHVLN: Bridging Heterogeneous Models for Federated Vision-Language Navigation</a><p>针对联邦视觉语言导航中异构模型参数形状不匹配、无法直接平均的问题，论文提出FedHVLN框架，通过共享兼容的语言侧模块并保留各客户端导航器实现异构联邦训练。<br>
◆ 方法分四阶段训练：人类指令编码与变换、联邦Speaker将本地路线上下文转为伪指令、与人类特征对齐的特征生成器、伪指令导航。<br>
◆ 客户端仅上传各阶段指定的共享模块，推理时使用人类指令路径，避免依赖伪指令。<br>
◆ 在R2R验证集（56个已见环境、1021条指令）上，混合联邦达到64.45%成功率（SR）和61.69% SPL。<br>
◆ 匹配训练轮次下，跨宽度共享比同宽度共享的汇总SR高3.134个百分点、SPL高3.225个百分点，两个子集五项导航指标均正向。<br>
◆ 在11个未见环境的2349条指令上，混合联邦在预探索前后SR和SPL均高于两个FedVLN基线。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32189">TriNav-UAV: Benchmarking Task-Dependent Behavior in Aerial Vision-Language Navigation</a><p>本文针对室内空中视觉语言导航中三类任务（类别目标导航、实例目标导航、路线跟随导航）通常在不同场景中独立评估、难以区分目标语义与场景变化对智能体行为影响的问题，提出了统一基准TriNav-UAV及导航框架HOVER。<br>
◆ 构建TriNav-UAV统一基准，通过配对轨迹将三类任务连接起来，提供同步的前视RGB-D与全向LiDAR观测，并附带轨迹对齐的物体状态关联信息。<br>
◆ 通过在不同任务间匹配场景与初始位姿，在物理条件固定的前提下隔离物体语义变化对智能体动作的影响，从而 disentangle 目标语义与场景变化的作用。<br>
◆ 行为评估发现，智能体虽能在不同任务要求下识别目标，却难以将目标识别转化为符合任务需求的导航决策，揭示了识别与决策之间的鸿沟。<br>
◆ 提出HOVER框架，利用互补的RGB-D与LiDAR信息生成任务条件化的空间证据先验，用以引导导航策略。<br>
◆ 在未见场景上的大量实验表明，HOVER在不同架构下均能提升导航性能，代码与数据集将公开释放。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.11564">GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation</a><p>GEAR-Nav针对视觉语言导航VLA模型依赖昂贵机器人演示、且野外视频缺乏动作与目标标注的问题，提出利用无标注自我中心视频适配预训练VLA进行目标导航的方法。<br>
◆ 通过离线三维重建与度量目标定位构建解析训练能量，涵盖避碰、间隙、到达目标、进度和运动平滑五项约束。<br>
◆ 训练预言机对候选路径的路径点求能量梯度，并用线搜索选择修正步，动作头学习这些路径点更新以迭代精化采样初始路径。<br>
◆ 采用迭代数据集聚合，在模型诱导的中间路径上收集几何监督，扩展轨迹生成全过程的训练覆盖。<br>
◆ 将几何目标中的空间推理蒸馏进动作头，推理时仅用RGB观测和导航目标，无需场景重建、距离图或能量监督。<br>
◆ 在300对帧—目标上，14步精化将中位终点距离从8.87米降至1.26米；Isaac Sim成功率89.0%，真实世界无接触无安全干预成功率86.7%，无碰撞试验中平均最小间隙比VEGA高6.7厘米。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30655">AeroDive: Skydive as a Zero-Shot Pilot for Aerial Vision-Language Navigation</a> · <a href="https://github.com/Admire-ljb/AeroDive">代码</a><p>论文针对空中视觉语言导航中地标常在目标细节可见前离开视野的问题，提出零样本框架AeroDive，使Skydive能作为机器人代理操控模拟无人机完成导航。<br>
◆ 方法上，AeroDive将五个同步视图与运动反馈结合，让Skydive根据语言指令规划短路径、选择下降地点并做深度引导下降，靠近后决定是否停止。<br>
◆ 为支持连续飞行，作者从飞行员最早能融合所需视图的位置及推理与制动所需距离推导出速度上界。<br>
◆ 论文还将下降地点选择与最终悬停位置关联，并分析1750次决策以区分跟踪错误、错失接近和错误停止。<br>
◆ 在TravelUAV未见物体（UO）划分的评测任务上，AeroDive取得57.89%成功率和50.21%按路径长度加权的成功率（SPL）。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30218">Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness</a> · <a href="https://github.com/I-ESC/Etak">代码</a><p>论文针对通用具身导航中机器人需理解任意形式请求并到达任意环境正确位置的问题，提出Etak方法，将现成视觉语言模型与现成VLN模型相结合。<br>
◆ 核心创新是演化关联记忆EAM，其理念是环境知识应贴近原始经验并随每次任务演化，存储机器人轨迹、原始帧和任务结果。<br>
◆ EAM通过语义区域关联不同轨迹片段，推断机器人从未完整走过的路线，且每个新任务都会确认或修正这些关联。<br>
◆ 提出智能体导航框架，由VLM监督整个任务、VLN模型执行局部目标，并通过多级验证在执行中捕捉和纠正错误。<br>
◆ 在HM3D-OVON、A-EQA及新提出的多模态指令导航基准MMI-Nav上，与15种最先进方法对比，无需训练即在所有指标上超越所有基线。<br>
◆ 相对各基准最强基线，成功率在HM3D-OVON绝对提升25.0%，A-EQA的LLM-Match提升24.2%，MMI-Nav成功率提升29.4%至39.1%。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30215">WorldWalker: Embodied Navigation as a Subtask for General-Purpose Agents</a><p>本文针对现有具身导航系统交互循环固定、难以适应长程复杂导航与通用任务的问题，提出WorldWalker，通过扩展通用编程智能体构建导航能力框架，并结合SFT与闭环RL训练通用智能体完成具身导航。<br>
◆ 构建WorldWalker-Harness，将通用编程智能体扩展为可同时与物理世界和数字世界交互的导航框架，打破专用VLN系统的固定交互循环限制。<br>
◆ 采用图文交错导航轨迹与通用智能体数据的监督微调，再进行大规模模拟环境中的闭环强化学习，使导航成为通用智能体的一个子任务而非独立系统。<br>
◆ 在四个导航基准上，WorldWalker-122B平均成功率达83.4%，较基座模型Qwen3.5-122B-A10B的42.7%大幅提升，并超过GPT-6 Astra的79.2%。<br>
◆ 更高效的WorldWalker-35B经来自122B模型的在线策略蒸馏后再做闭环RL，平均成功率达81.7%，验证了方法的可扩展性与效率。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.29957">Canvas-VLN: From Future Plans to Execution-Grounded Memories for Vision-Language Navigation</a> · <a href="https://github.com/Haidarshow/Canvas-VLN">代码</a><p>论文针对现有视觉语言导航方法将轨迹视为一次性动作输出、未来规划与历史执行经验处于不同表征空间的问题，提出统一的画布-轨迹导航框架Canvas-VLN，使像素轨迹同时充当监督目标、在线计划和导航记忆。<br>
◆ 核心创新是像素轨迹的三重角色统一：模型在当前导航画布上预测未来像素轨迹，局部控制器执行其短前缀，实现预测与执行的衔接。<br>
◆ 提出门控执行-轨迹记忆机制，将实际走过的路点重投影到历史锚点图像，依据可见性、路点预算和转向事件自适应提交局部轨迹段，并以显式转向状态连接历史锚点，在固定视觉记忆预算下维持长时程、执行落地（execution-grounded）的导航上下文。<br>
◆ 构建“预测-执行-回写”闭环：预测的未来轨迹经执行后转化为历史轨迹证据，并进一步指导下一步规划。<br>
◆ 仅使用官方R2R-CE和RxR-CE导航示范数据训练，无额外训练数据与DAgger增强，在R2R-CE Val-Unseen取得53.83%成功率，在RxR-CE Val-Unseen取得60.56%成功率。<br>
◆ 在仅用任务特定导航数据训练的方法中，于RxR-CE上刷新了当前最优水平（state of the art）。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28726">RAC-Nav: Benchmarking and Improving Social Robot Navigation in Dynamic Human Environments</a><p>论文针对社交机器人导航中到达率指标忽视避碰与规则遵守的问题，提出RAC-Nav框架，包含闭环基准RAC-NavBench与实时安全防护器RAC-Harness。<br>
◆ 基准覆盖32个室内外场景（170万平方米）、269条路线（15.8公里）和1614个PointGoal与VLN任务，分三档人群密度，评测25种专用策略、2个开源VLM、4个前沿LLM及人工遥操作。<br>
◆ 发现人群密度高时安全到达率骤降：中等人群中前沿LLM的PointGoal与VLN到达率分别为78.1%和61.7%，但无机器人主动接触的安全到达率仅21.1%和12.5%，低于人类VLN的28.1%。<br>
◆ 委托式控制虽可降低API成本至多62%，却普遍降低安全到达率；而10Hz预测性防护器无需调用LLM即可提升安全到达率。<br>
◆ 阻塞式执行下安全到达率从暂停推理的17.2%降至实时的6.3%，说明实时性至关重要。<br>
◆ RAC-Harness结合异步缓冲与该防护器且无需重训练，实时安全到达率提升5.2倍至32.8%（VLN 28.1%，与人类持平），暂停时提升2.7倍至46.9%，实时RAC-SR@80从4.7%升至25.0%，并已在四足与人形机器人上直接部署验证。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.13021">Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation</a><p>论文针对VLN中动作生成仅依赖静态历史摘要、 past观察与未来运动建模不足的问题，提出TriPNav时序框架，通过回顾、检查与前瞻三重时间视角增强VLM引导的轨迹策略。<br>
◆ 方法上不再简单缓存历史上下文，而是从过去记忆中检索与动作相关的证据，实现回顾性建模。<br>
◆ 同时基于任务先验预测未来表征，使策略能推理运动可能带来的感知后果，实现前瞻性建模。<br>
◆ 策略从过去、现在、未来三重时间视角联合生成动作，可恢复已不可见信息并生成时间上连贯的连续轨迹。<br>
◆ 在VLN-CE基准和真实环境部署中取得最优性能，并展现出良好的实际导航泛化能力。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2607.08359">FSD-VLN: Fast-Slow Dual-System Modeling for Aerial Long-Horizon Vision-Language Navigation</a><p>本文针对无人机长航时视觉语言导航（VLN）中全局多模态理解与序列动作生成之间的结构性错位问题，提出了FSD-VLN框架。该框架采用快慢双系统异步架构，将高层语义推理与低延迟飞行控制解耦，缓解了现有方法在长航时场景下轨迹抖动和决策延迟严重的问题。<br>
◆ 慢速流：基于预训练视觉语言模型提取稳定的语义先验信息，为导航决策提供可靠的全局语义支撑。<br>
◆ 快速流：采用扩散变换器（DiT）建模跨时间动作分布，生成时序一致的飞行控制指令，实现低延迟、高稳定性的动作输出。<br>
◆ 引入时间感知自适应优化器，稳定长序列训练过程并有效抑制梯度振荡。<br>
大规模低空仿真实验表明，该方法在未见场景上的导航成功率较现有最优方法提升最高达2倍，同时单步推理延迟和总任务运行时间均减少超过50%，验证了解耦式语义-控制建模的有效性，为长航时空中VLN提供了实用范式。</p></td></tr>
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
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34667">Angular Low-Frequency Modeling and Action Refinement for General Vision-and-Language Navigation</a><details><summary>摘要</summary>本文针对通用视觉语言导航中跨场景、指令风格、任务泛化及仿真到真实迁移的挑战，提出频率引导学习与动作精炼方法FLARE-Nav。<br>
◆ 创新点一：引入全景观测的角度低频空间表示，并通过频率引导的空间表示学习将其融入世界模型训练，以提升空间理解与泛化能力。<br>
◆ 创新点二：设计时空动作精炼模块STAR，将预测的空间表示与导航历史结合，通过停止调整、候选评估和按需重采样来精炼导航决策。<br>
◆ 实验在四个泛化维度上评估，FLARE-Nav整体表现最佳，在GSA-R2R N-Basic划分上SPL较Memoir提升4.18个百分点。<br>
◆ 行为分析表明，该方法有效减少了方向选择错误和停止决策错误。</details></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33969">Let Tokens Compete Across Frames: Event-Structured Visual Memory Compression for VLN</a><details><summary>摘要</summary>该论文针对视觉语言导航中上下文预算有限、现有先选帧再剪token的压缩方式易重复分配容量并忽略当前感知与历史记忆不对称的问题，提出免训练的事件结构化视觉记忆压缩框架。<br>
◆ 提出新颖性引导的事件锚定，从候选历史中选取视觉内容尚未被当前观测和已选锚点覆盖的关键事件帧。<br>
◆ 提出锚点约束的时空压缩，以有序锚点划分区间，让各锚点及中间帧的token在共享预算内跨帧竞争。<br>
◆ 保持当前观测完整，且无需动作查询注意力或额外视觉编码器前向计算。<br>
◆ 在R2R-CE val-unseen上，相比StreamVLN成功率提升2.72个百分点，同时视觉token减少62.2%。<br>
◆ 刷新阶段FLOPs和延迟分别降低64.1%和25.4%，验证了压缩效率与导航性能的兼顾。</details></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2608.03143">From Routes to Steps: Separating Semantic Progress from Local Execution in Long-Horizon Vision-and-Language Navigation</a> · <a href="https://sisyphus-hxy.github.io/Route2Step/">代码</a><details><summary>摘要</summary>本文针对视觉语言导航中语义进度跟踪与局部动作执行难以区分的问题，提出Route2Step框架，通过显式步骤级接口将二者解耦。<br>
◆ 框架包含指令分析模块，从全局指令和视觉历史预测当前步骤状态，动作生成模块基于该状态与近期观测生成局部动作块。<br>
◆ 提出E-SPA步骤对齐方法，无需人工时间标注即可将子指令与路线演示对应，实现进度状态监督，仅对正确子指令下反复失败的轨迹施加直接动作监督。<br>
◆ 在R2R-CE上成功率从48.1%提升至55.3%，SPL从43.3%提升至48.2%，仅需11.5K直接动作监督状态却利用190K状态级纠错样本。<br>
◆ 在真实室内外环境中验证了方法的实际适用性。</details></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.28974">FedHVLN: Bridging Heterogeneous Models for Federated Vision-Language Navigation</a><details><summary>摘要</summary>针对联邦视觉语言导航中异构模型参数形状不匹配、无法直接平均的问题，论文提出FedHVLN框架，通过共享兼容的语言侧模块并保留各客户端导航器实现异构联邦训练。<br>
◆ 方法分四阶段训练：人类指令编码与变换、联邦Speaker将本地路线上下文转为伪指令、与人类特征对齐的特征生成器、伪指令导航。<br>
◆ 客户端仅上传各阶段指定的共享模块，推理时使用人类指令路径，避免依赖伪指令。<br>
◆ 在R2R验证集（56个已见环境、1021条指令）上，混合联邦达到64.45%成功率（SR）和61.69% SPL。<br>
◆ 匹配训练轮次下，跨宽度共享比同宽度共享的汇总SR高3.134个百分点、SPL高3.225个百分点，两个子集五项导航指标均正向。<br>
◆ 在11个未见环境的2349条指令上，混合联邦在预探索前后SR和SPL均高于两个FedVLN基线。</details></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32189">TriNav-UAV: Benchmarking Task-Dependent Behavior in Aerial Vision-Language Navigation</a><details><summary>摘要</summary>本文针对室内空中视觉语言导航中三类任务（类别目标导航、实例目标导航、路线跟随导航）通常在不同场景中独立评估、难以区分目标语义与场景变化对智能体行为影响的问题，提出了统一基准TriNav-UAV及导航框架HOVER。<br>
◆ 构建TriNav-UAV统一基准，通过配对轨迹将三类任务连接起来，提供同步的前视RGB-D与全向LiDAR观测，并附带轨迹对齐的物体状态关联信息。<br>
◆ 通过在不同任务间匹配场景与初始位姿，在物理条件固定的前提下隔离物体语义变化对智能体动作的影响，从而 disentangle 目标语义与场景变化的作用。<br>
◆ 行为评估发现，智能体虽能在不同任务要求下识别目标，却难以将目标识别转化为符合任务需求的导航决策，揭示了识别与决策之间的鸿沟。<br>
◆ 提出HOVER框架，利用互补的RGB-D与LiDAR信息生成任务条件化的空间证据先验，用以引导导航策略。<br>
◆ 在未见场景上的大量实验表明，HOVER在不同架构下均能提升导航性能，代码与数据集将公开释放。</details></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.11564">GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation</a><details><summary>摘要</summary>GEAR-Nav针对视觉语言导航VLA模型依赖昂贵机器人演示、且野外视频缺乏动作与目标标注的问题，提出利用无标注自我中心视频适配预训练VLA进行目标导航的方法。<br>
◆ 通过离线三维重建与度量目标定位构建解析训练能量，涵盖避碰、间隙、到达目标、进度和运动平滑五项约束。<br>
◆ 训练预言机对候选路径的路径点求能量梯度，并用线搜索选择修正步，动作头学习这些路径点更新以迭代精化采样初始路径。<br>
◆ 采用迭代数据集聚合，在模型诱导的中间路径上收集几何监督，扩展轨迹生成全过程的训练覆盖。<br>
◆ 将几何目标中的空间推理蒸馏进动作头，推理时仅用RGB观测和导航目标，无需场景重建、距离图或能量监督。<br>
◆ 在300对帧—目标上，14步精化将中位终点距离从8.87米降至1.26米；Isaac Sim成功率89.0%，真实世界无接触无安全干预成功率86.7%，无碰撞试验中平均最小间隙比VEGA高6.7厘米。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30655">AeroDive: Skydive as a Zero-Shot Pilot for Aerial Vision-Language Navigation</a> · <a href="https://github.com/Admire-ljb/AeroDive">代码</a><details><summary>摘要</summary>论文针对空中视觉语言导航中地标常在目标细节可见前离开视野的问题，提出零样本框架AeroDive，使Skydive能作为机器人代理操控模拟无人机完成导航。<br>
◆ 方法上，AeroDive将五个同步视图与运动反馈结合，让Skydive根据语言指令规划短路径、选择下降地点并做深度引导下降，靠近后决定是否停止。<br>
◆ 为支持连续飞行，作者从飞行员最早能融合所需视图的位置及推理与制动所需距离推导出速度上界。<br>
◆ 论文还将下降地点选择与最终悬停位置关联，并分析1750次决策以区分跟踪错误、错失接近和错误停止。<br>
◆ 在TravelUAV未见物体（UO）划分的评测任务上，AeroDive取得57.89%成功率和50.21%按路径长度加权的成功率（SPL）。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30218">Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness</a> · <a href="https://github.com/I-ESC/Etak">代码</a><details><summary>摘要</summary>论文针对通用具身导航中机器人需理解任意形式请求并到达任意环境正确位置的问题，提出Etak方法，将现成视觉语言模型与现成VLN模型相结合。<br>
◆ 核心创新是演化关联记忆EAM，其理念是环境知识应贴近原始经验并随每次任务演化，存储机器人轨迹、原始帧和任务结果。<br>
◆ EAM通过语义区域关联不同轨迹片段，推断机器人从未完整走过的路线，且每个新任务都会确认或修正这些关联。<br>
◆ 提出智能体导航框架，由VLM监督整个任务、VLN模型执行局部目标，并通过多级验证在执行中捕捉和纠正错误。<br>
◆ 在HM3D-OVON、A-EQA及新提出的多模态指令导航基准MMI-Nav上，与15种最先进方法对比，无需训练即在所有指标上超越所有基线。<br>
◆ 相对各基准最强基线，成功率在HM3D-OVON绝对提升25.0%，A-EQA的LLM-Match提升24.2%，MMI-Nav成功率提升29.4%至39.1%。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30215">WorldWalker: Embodied Navigation as a Subtask for General-Purpose Agents</a><details><summary>摘要</summary>本文针对现有具身导航系统交互循环固定、难以适应长程复杂导航与通用任务的问题，提出WorldWalker，通过扩展通用编程智能体构建导航能力框架，并结合SFT与闭环RL训练通用智能体完成具身导航。<br>
◆ 构建WorldWalker-Harness，将通用编程智能体扩展为可同时与物理世界和数字世界交互的导航框架，打破专用VLN系统的固定交互循环限制。<br>
◆ 采用图文交错导航轨迹与通用智能体数据的监督微调，再进行大规模模拟环境中的闭环强化学习，使导航成为通用智能体的一个子任务而非独立系统。<br>
◆ 在四个导航基准上，WorldWalker-122B平均成功率达83.4%，较基座模型Qwen3.5-122B-A10B的42.7%大幅提升，并超过GPT-6 Astra的79.2%。<br>
◆ 更高效的WorldWalker-35B经来自122B模型的在线策略蒸馏后再做闭环RL，平均成功率达81.7%，验证了方法的可扩展性与效率。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.29957">Canvas-VLN: From Future Plans to Execution-Grounded Memories for Vision-Language Navigation</a> · <a href="https://github.com/Haidarshow/Canvas-VLN">代码</a><details><summary>摘要</summary>论文针对现有视觉语言导航方法将轨迹视为一次性动作输出、未来规划与历史执行经验处于不同表征空间的问题，提出统一的画布-轨迹导航框架Canvas-VLN，使像素轨迹同时充当监督目标、在线计划和导航记忆。<br>
◆ 核心创新是像素轨迹的三重角色统一：模型在当前导航画布上预测未来像素轨迹，局部控制器执行其短前缀，实现预测与执行的衔接。<br>
◆ 提出门控执行-轨迹记忆机制，将实际走过的路点重投影到历史锚点图像，依据可见性、路点预算和转向事件自适应提交局部轨迹段，并以显式转向状态连接历史锚点，在固定视觉记忆预算下维持长时程、执行落地（execution-grounded）的导航上下文。<br>
◆ 构建“预测-执行-回写”闭环：预测的未来轨迹经执行后转化为历史轨迹证据，并进一步指导下一步规划。<br>
◆ 仅使用官方R2R-CE和RxR-CE导航示范数据训练，无额外训练数据与DAgger增强，在R2R-CE Val-Unseen取得53.83%成功率，在RxR-CE Val-Unseen取得60.56%成功率。<br>
◆ 在仅用任务特定导航数据训练的方法中，于RxR-CE上刷新了当前最优水平（state of the art）。</details></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28726">RAC-Nav: Benchmarking and Improving Social Robot Navigation in Dynamic Human Environments</a><details><summary>摘要</summary>论文针对社交机器人导航中到达率指标忽视避碰与规则遵守的问题，提出RAC-Nav框架，包含闭环基准RAC-NavBench与实时安全防护器RAC-Harness。<br>
◆ 基准覆盖32个室内外场景（170万平方米）、269条路线（15.8公里）和1614个PointGoal与VLN任务，分三档人群密度，评测25种专用策略、2个开源VLM、4个前沿LLM及人工遥操作。<br>
◆ 发现人群密度高时安全到达率骤降：中等人群中前沿LLM的PointGoal与VLN到达率分别为78.1%和61.7%，但无机器人主动接触的安全到达率仅21.1%和12.5%，低于人类VLN的28.1%。<br>
◆ 委托式控制虽可降低API成本至多62%，却普遍降低安全到达率；而10Hz预测性防护器无需调用LLM即可提升安全到达率。<br>
◆ 阻塞式执行下安全到达率从暂停推理的17.2%降至实时的6.3%，说明实时性至关重要。<br>
◆ RAC-Harness结合异步缓冲与该防护器且无需重训练，实时安全到达率提升5.2倍至32.8%（VLN 28.1%，与人类持平），暂停时提升2.7倍至46.9%，实时RAC-SR@80从4.7%升至25.0%，并已在四足与人形机器人上直接部署验证。</details></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.13021">Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation</a><details><summary>摘要</summary>论文针对VLN中动作生成仅依赖静态历史摘要、 past观察与未来运动建模不足的问题，提出TriPNav时序框架，通过回顾、检查与前瞻三重时间视角增强VLM引导的轨迹策略。<br>
◆ 方法上不再简单缓存历史上下文，而是从过去记忆中检索与动作相关的证据，实现回顾性建模。<br>
◆ 同时基于任务先验预测未来表征，使策略能推理运动可能带来的感知后果，实现前瞻性建模。<br>
◆ 策略从过去、现在、未来三重时间视角联合生成动作，可恢复已不可见信息并生成时间上连贯的连续轨迹。<br>
◆ 在VLN-CE基准和真实环境部署中取得最优性能，并展现出良好的实际导航泛化能力。</details></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2607.08359">FSD-VLN: Fast-Slow Dual-System Modeling for Aerial Long-Horizon Vision-Language Navigation</a><details><summary>摘要</summary>本文针对无人机长航时视觉语言导航（VLN）中全局多模态理解与序列动作生成之间的结构性错位问题，提出了FSD-VLN框架。该框架采用快慢双系统异步架构，将高层语义推理与低延迟飞行控制解耦，缓解了现有方法在长航时场景下轨迹抖动和决策延迟严重的问题。<br>
◆ 慢速流：基于预训练视觉语言模型提取稳定的语义先验信息，为导航决策提供可靠的全局语义支撑。<br>
◆ 快速流：采用扩散变换器（DiT）建模跨时间动作分布，生成时序一致的飞行控制指令，实现低延迟、高稳定性的动作输出。<br>
◆ 引入时间感知自适应优化器，稳定长序列训练过程并有效抑制梯度振荡。<br>
大规模低空仿真实验表明，该方法在未见场景上的导航成功率较现有最优方法提升最高达2倍，同时单步推理延迟和总任务运行时间均减少超过50%，验证了解耦式语义-控制建模的有效性，为长航时空中VLN提供了实用范式。</details></td></tr>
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
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="空间智能">空间智能</h2>

[查看全部 1658 篇 →](./docs/topics/空间智能.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34170">A Mobility-Centered Survey of Federated Learning in Mobile Networks: Challenges, Taxonomy, Applications, and Open Issues</a><p>本文针对联邦学习在移动网络中因客户端移动导致更新传输中断、数据分布变化和隐私机制失效等问题，提出以客户端移动性为核心组织原则的系统性综述方法。<br>
◆ 分析了移动性对客户端参与、本地数据分布和隐私保护机制的相互关联影响，指出短接触时间下重复上传失败会造成参与偏差而非数据本身变化。<br>
◆ 揭示了同一类上传失败还会导致安全聚合恢复份额不足，并加剧差分隐私的隐私-效用权衡恶化。<br>
◆ 提出了以移动性为中心的方法分类体系，涵盖参与管理、数据异质性与分布偏移适应、隐私保护三大类，并评估各类方法假设在移动场景下是否成立。<br>
◆ 在参与管理方面对比了评估所用的移动性模型和数据集，并通过车联网、无人机、低轨卫星和移动机器人等应用展示了不同移动模式对通信机会与本地观测的塑造作用。<br>
◆ 最后讨论了空间智能、多模态基础模型、具身智能体、跨域信任和公共基准等开放问题。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33932">SpaCE-Eval: A Benchmark for Real-World Multi-Modal Reasoning</a> · <a href="https://github.com/xuyou-yang/SpaCE-Eval">代码</a><p>论文针对现有多模态大模型评测无法全面衡量真实环境推理能力的问题，提出SpaCE-Eval视觉问答基准，用于评估模型在空间推理、物理常识和环境交互方面的能力。<br>
◆ 基准覆盖房间、建筑乃至城市等复杂环境尺度空间，要求模型进行空间推理、调用物理世界常识并与环境交互。<br>
◆ 数据集全部由人工专门绘制新图，图问对经过严格流程精修与筛选。<br>
◆ 名称SpaCE-Eval对应空间推理（Spatial Reasoning）、常识知识（Commonsense Knowledge）与环境交互（Environment Interaction）三大评测维度。<br>
◆ 使用该基准评测了多个主流闭源与开源多模态大模型。<br>
◆ 结果表明现有模型在真实物理世界推理方面仍有明显不足，需显著提升才能实现更高级的通用人工智能。</p></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.33522">FrontierSpatial: Holistic Evaluation of Spatial Reasoning in Large Multimodal Models</a><p>针对多模态大模型空间推理评测碎片化、仅测孤立技能的问题，本文提出统一评测基准与框架FrontierSpatial。<br>
◆ 整合22个现有数据集，构建含7838个问题、11825张图像的基准，覆盖7大类、19个子类、65项细粒度任务。<br>
◆ 提供自动化数据构建流水线，从6万余源实例中蒸馏出均衡数据集，并可泛化到其他领域。<br>
◆ 提供自动化评测框架，可复现地评估16个先进多模态大模型。<br>
◆ 提供自动化错误分析框架，支持按任务层级进行细粒度诊断。<br>
◆ 评测显示空间技能差距大且不均衡（最佳模型45.20%对比人类91.22%），模型排名随推理类别变化，暴露出孤立基准下被掩盖的系统性弱点。</p></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.33040">SpecuSpace: A Controlled Benchmark for Spatial Reasoning with Mirror Reflections</a><p>本文针对视觉语言模型默认图中物体均为真实物理对象、在镜像反射场景下空间推理失效的问题，提出SpecuSpace基准以受控方式隔离反射影响。<br>
◆ 构建包含14.3K问题、5个维度20项子任务的基准，覆盖实验室RGB-D记录与真实照片，通过逐一改变镜面角度、物体密度和视点而保持物体布局不变来分离反射效应。<br>
◆ 发现开放权重模型在双镜场景中常报告两倍物体数，虽能识别反射却仍将其计为物体，过计数随反射副本增多而增长且不受模型规模或推理能力影响，最新闭源模型更准但仍会过计。<br>
◆ 将两面镜子灰度化几乎消除过计数，证明错误源于反射实例；提出免训练GeoProbe探针套件，逐级提供几何信息。<br>
◆ 仅标记哪些实例为虚像的探针能消除过计数，将计数翻倍的答案比例从62%降至4%，验证了诊断。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32036">Inspect-IL: Memory-Augmented Imitation Learning for Autonomous Infrastructure Inspection</a><p>论文针对自主基础设施巡检中平台仅做几何覆盖、未像人类巡检员那样聚焦承重构件的问题，提出多模态模仿学习策略Inspect-IL，从专家遥操作示范中学习目标选择行为。<br>
◆ 策略在观测之外维护两种持久巡检状态表示：基于SLAM点云的空间记忆，以及记录已扫描表面与未探索区域的进度记忆。<br>
◆ 在输出每段动作块的同时预测当前应检查的缺陷类型。<br>
◆ 在两种布局的仿真中，缺陷召回率分别比最强基线提升25%和12%。<br>
◆ 能复现专家单次巡检的时间分配方式，但记录的缺陷数量较少。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.11564">GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation</a><p>GEAR-Nav针对视觉语言导航VLA模型依赖昂贵机器人演示、且野外视频缺乏动作与目标标注的问题，提出利用无标注自我中心视频适配预训练VLA进行目标导航的方法。<br>
◆ 通过离线三维重建与度量目标定位构建解析训练能量，涵盖避碰、间隙、到达目标、进度和运动平滑五项约束。<br>
◆ 训练预言机对候选路径的路径点求能量梯度，并用线搜索选择修正步，动作头学习这些路径点更新以迭代精化采样初始路径。<br>
◆ 采用迭代数据集聚合，在模型诱导的中间路径上收集几何监督，扩展轨迹生成全过程的训练覆盖。<br>
◆ 将几何目标中的空间推理蒸馏进动作头，推理时仅用RGB观测和导航目标，无需场景重建、距离图或能量监督。<br>
◆ 在300对帧—目标上，14步精化将中位终点距离从8.87米降至1.26米；Isaac Sim成功率89.0%，真实世界无接触无安全干预成功率86.7%，无碰撞试验中平均最小间隙比VEGA高6.7厘米。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2609.01059">Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models</a><p>论文针对视觉语言模型在动态三维空间推理中因过度依赖平滑轨迹先验而出现的运动学坍塌问题，提出Dyn-3D基准与TempoVista框架以显式建模相机自运动并消除尺度歧义。<br>
◆ 首次定义并揭示“运动学坍塌”现象，指出自然视频中的虚假视觉-运动关联与缺乏物理监督是模型在大位移下空间推理失效的根源。<br>
◆ 构建Dyn-3D基准，利用反事实三维渲染严格解耦视觉变化与真实运动学属性，为自运动感知提供可控且可量化的评测环境。<br>
◆ 提出TempoVista框架及Kinematic-GSPO算法，将度量级物理真值嵌入策略优化，使视觉表征在三维空间中显式落地。<br>
◆ 实验表明该方法显著提升运动估计精度与空间推理鲁棒性，验证相机动力学可作为有效的几何校准信号。<br>
◆ 核心创新在于将物理监督引入策略优化过程，从评测基准与训练算法两方面系统解决自运动歧义问题。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2606.17511">MagicSim: A Path to Infinite Data for Embodied AI</a><p>MagicSim针对具身智能领域真实机器人演示数据采集成本高、难以规模化的问题，提出一套全栈仿真基础设施，通过自动化、可扩展的数据采集路径实现无限数据供给。<br>
◆ 无需人类演示或真实世界数据，即可自动生成多层级、经验证的长时程灵巧机器人轨迹流。<br>
◆ 将渲染与多物理仿真同底层控制、运动规划、可复用技能及高层任务推理集成于单一流水线。<br>
◆ 采用异构并行与异步采集机制，使不同机器人在共享物理时钟下于不同场景执行不同任务，各环境独立验证结果、保存成功轨迹并重置。<br>
◆ 支持重置与回放，实现低成本重试和从同一初始状态出发的反事实对比。<br>
◆ 覆盖接触丰富装配、灵巧手内操作、移动与全身操作、人机交互及生物工业场景，轨迹配对机器人原生控制空间动作与同步视觉、本体状态，可选触觉和视觉语言标注，直接监督视觉-语言-动作模型与世界动作模型，并支持通用模型中期训练。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.31692">FLaME: Grounding Large Language Models for Embodied Reasoning of Spatial Processes</a><p>论文针对连续空间过程（如温度、气体、无线电传播）难以通过稀疏观测进行推理的问题，提出FLaME框架，通过构建分层空间记忆并结合大语言模型实现具身空间推理。<br>
◆ 方法核心是构建结合场景上下文与空间信念的分层空间记忆，并将其与大语言模型耦合，以引导具身决策和回答部分观测的空间过程查询。<br>
◆ 为推理超出当前观测的范围，FLaME将空间记忆与反事实模型结合，预测结构化干预下空间场的变化。<br>
◆ 提出FLaME-Sim模拟器，生成带真值空间场的多样场景和环境特定问答对，并提供具身机器人接口用于主动感知与测量重建。<br>
◆ 在模拟和真实世界的静态室内WiFi场实验中，覆盖七类推理任务，模拟中整体推理得分比最强基线提升19.9个百分点。<br>
◆ 实验表明，将语言锚定于空间记忆能使具身智能体感知、推理并预测干预对空间过程的影响。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.31362">Spatial Intelligence: Foundations, Architectures, Methodologies, Applications and Challenges</a><p>本文旨在系统梳理空间智能这一通向AGI的基础支柱，通过整合计算机视觉、自然语言处理、3D/4D建模、机器人与认知推理等领域，构建从感知到行动的统一框架。<br>
◆ 提出空间智能的工作定义，追溯空间表征的演化脉络，并阐明其当下受到关注的原因与战略意义。<br>
◆ 建立空间感知表征基础，覆盖2D、3D、4D、语言、音频等单模态表征及其跨模态对齐方法。<br>
◆ 贯通从感知到生成的完整 pipeline，涵盖检测分割等感知任务、符号/几何/LLM驱动的推理，以及场景、视频与世界合成等生成任务。<br>
◆ 系统梳理具身智能体、虚拟/增强现实、地理空间系统、生物医学、智能助手及建筑、体育、文化遗产等应用场景。<br>
◆ 讨论空间智能的能力要求、研究空白、基准评测与真实部署方向，为研究者提供参考、为开发者提供实践指南。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30970">Onboard 3D Spatial Reasoning for Safe and Interactive Language-Guided UAV Planning</a><p>本文提出SARA-3D，用单一语言模型解决室内无人机跟随自然语言指令时的三维空间理解、自主规划与歧义消解问题。<br>
◆ 其三维编码器捕捉房间占用与空闲空间及每个物体的形状、外观、范围和可接近、降落、观察位置，使模型具备几何锚定的空间推理能力。<br>
◆ 模型先推理后行动，将目标物体与各航段航点写成短链再由无人机执行，并在请求歧义时由校准头读取候选计划概率，逐个开放决策向用户提问直至计划唯一。<br>
◆ 训练分四阶段：空间问答、模仿专家计划、带几何奖励的航点级强化学习、在冻结规划器上拟合校准头，且规划模型可部署于Jetson Orin Nano Super机载运行。<br>
◆ 在留出场景中完成87.2%的飞行任务，澄清机制有助于遵循用户意图；在三个扫描场景的41次真实飞行中完成73.2%的任务。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30876">SpaceNeXt: Spatial Understanding Is All About Language-Geometry Consistency</a><p>论文针对现有空间理解方法对语义等价问题回答不一致、预测与物体几何关系脱节的问题，提出SpaceNeXt框架，通过识别每个被引用实例并将其观测提升到共享3D空间来显式建立语言-几何一致性。<br>
◆ 核心思路是让VLM专注于为几何计算做实例识别，而非学习任务特定的答案映射或工具使用策略，从而统一多种空间任务。<br>
◆ 该方法将不同空间任务归结为同一范式，借助共享3D空间中的几何计算保证语言描述与几何事实一致。<br>
◆ 冻结的27B VLM在ReVSI-1K上平均得分85.9，超过GPT-6-Astra及所评估的空间智能体。<br>
◆ 仅用17K样本训练的SpaceNeXt-4B在完整ReVSI上达76.5、VSTI-Bench上达86.5，均超过最强开源基线。<br>
◆ 在OST-Bench、OVO-S-Bench和OSI-Bench上同样优于所评估的基线方法。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30357">LR-Bench: Diagnosing and Mitigating Left-Right Confusion in MLLMs for Human-Centric Spatial Understanding</a><p>论文针对多模态大模型在人物自身参考系下左右判断上存在的系统性混淆问题，提出诊断基准LR-Bench与轻量插件Spatial Latent Prompt（SLP）加以评测和缓解。<br>
◆ LR-Bench包含8048个人工标注二元QA对，覆盖2942张真实图像和1809段视频，涵盖外观、动作姿态、空间关系与时序动态四个维度。<br>
◆ 评测采用二元准确率、镜像配对一致性分数和LLM评判的描述协议三项指标，发现多数开源模型接近随机水平，且输入水平翻转后预测常保持不变，说明错误是系统性的而非随机的。<br>
◆ SLP将现成网格恢复模型得到的Mesh-Derived Part Map作为人体结构先验，通过可学习的部位嵌入和人物相对位置通道注入冻结的视觉token中。<br>
◆ 在冻结主干、可训练参数不足0.1M的条件下，SLP使三个MLLM主干在图像上提升36.9至48.7个百分点、视频上提升27.9至35.8个百分点，并明显优于全参数SFT和LoRA。<br>
◆ 结果表明增益源于结构先验的表示与注入方式而非单纯的域内监督，为多模态大模型的人物中心空间感知提供了轻量、参数高效的范式。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30223">LSM-VLM: Combining Long- and Short-Term Memory with a World Model for 3D Spatial Reasoning</a><p>论文针对视频中物体可见但缺失回答问题所需视角的问题，提出LSM-VLM，将长期场景图与短期鸟瞰地图结合以实现3D空间推理。<br>
◆ 方法上，视觉语言模型在场景图中选定目标节点，若视频覆盖目标位姿则检索对应帧，否则由世界模型沿地图规划路径生成新视角。<br>
◆ 为抑制幻觉影响，系统利用几何置信度更新地图单元，并且仅在地图支持时才将物体纳入场景图。<br>
◆ 通过复用已观测视角，将每个问题的世界模型调用次数从2.4次降至1.7次。<br>
◆ 在Qwen3-VL-8B基础上，VSI-Bench得分69.2%、SQA3D得分63.6%。<br>
◆ 相比微调主干，VSI-Bench提升7.7分，其中相对方向提升27.4分、路径规划提升18.8分。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2610.32177">$Ψ$-0.6: Adaptive Streams of Thought in a Unified Vision-Language World Model</a><p>论文针对AI能力分散于专用模型、难以灵活组合推理的问题，提出统一视觉-语言世界模型Ψ-0.6，以“思维流”在共享推理过程中自适应组合感知、语言、几何与仿真。<br>
◆ 思维流通过共享token接口交错生成与解读图像、文本及显式几何与运动表示，实现多模态中间表示的灵活切换。<br>
◆ 在多视角空间推理上零样本超越领先开源权重模型，借助几何中间表示推理可进一步提升性能。<br>
◆ 支持反事实仿真，能生成并解读想象场景，例如判断移动物体是否会阻碍通路。<br>
◆ 基于任务反馈的强化学习联合优化中间表示的选择、生成与使用，提升视觉问答准确率，且增益可迁移至未见基准。<br>
◆ 该工作为自适应物理推理提供路径，不仅预测物理世界，还能选择推理所用的表示方式。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34170">A Mobility-Centered Survey of Federated Learning in Mobile Networks: Challenges, Taxonomy, Applications, and Open Issues</a><details><summary>摘要</summary>本文针对联邦学习在移动网络中因客户端移动导致更新传输中断、数据分布变化和隐私机制失效等问题，提出以客户端移动性为核心组织原则的系统性综述方法。<br>
◆ 分析了移动性对客户端参与、本地数据分布和隐私保护机制的相互关联影响，指出短接触时间下重复上传失败会造成参与偏差而非数据本身变化。<br>
◆ 揭示了同一类上传失败还会导致安全聚合恢复份额不足，并加剧差分隐私的隐私-效用权衡恶化。<br>
◆ 提出了以移动性为中心的方法分类体系，涵盖参与管理、数据异质性与分布偏移适应、隐私保护三大类，并评估各类方法假设在移动场景下是否成立。<br>
◆ 在参与管理方面对比了评估所用的移动性模型和数据集，并通过车联网、无人机、低轨卫星和移动机器人等应用展示了不同移动模式对通信机会与本地观测的塑造作用。<br>
◆ 最后讨论了空间智能、多模态基础模型、具身智能体、跨域信任和公共基准等开放问题。</details></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33932">SpaCE-Eval: A Benchmark for Real-World Multi-Modal Reasoning</a> · <a href="https://github.com/xuyou-yang/SpaCE-Eval">代码</a><details><summary>摘要</summary>论文针对现有多模态大模型评测无法全面衡量真实环境推理能力的问题，提出SpaCE-Eval视觉问答基准，用于评估模型在空间推理、物理常识和环境交互方面的能力。<br>
◆ 基准覆盖房间、建筑乃至城市等复杂环境尺度空间，要求模型进行空间推理、调用物理世界常识并与环境交互。<br>
◆ 数据集全部由人工专门绘制新图，图问对经过严格流程精修与筛选。<br>
◆ 名称SpaCE-Eval对应空间推理（Spatial Reasoning）、常识知识（Commonsense Knowledge）与环境交互（Environment Interaction）三大评测维度。<br>
◆ 使用该基准评测了多个主流闭源与开源多模态大模型。<br>
◆ 结果表明现有模型在真实物理世界推理方面仍有明显不足，需显著提升才能实现更高级的通用人工智能。</details></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.33522">FrontierSpatial: Holistic Evaluation of Spatial Reasoning in Large Multimodal Models</a><details><summary>摘要</summary>针对多模态大模型空间推理评测碎片化、仅测孤立技能的问题，本文提出统一评测基准与框架FrontierSpatial。<br>
◆ 整合22个现有数据集，构建含7838个问题、11825张图像的基准，覆盖7大类、19个子类、65项细粒度任务。<br>
◆ 提供自动化数据构建流水线，从6万余源实例中蒸馏出均衡数据集，并可泛化到其他领域。<br>
◆ 提供自动化评测框架，可复现地评估16个先进多模态大模型。<br>
◆ 提供自动化错误分析框架，支持按任务层级进行细粒度诊断。<br>
◆ 评测显示空间技能差距大且不均衡（最佳模型45.20%对比人类91.22%），模型排名随推理类别变化，暴露出孤立基准下被掩盖的系统性弱点。</details></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.33040">SpecuSpace: A Controlled Benchmark for Spatial Reasoning with Mirror Reflections</a><details><summary>摘要</summary>本文针对视觉语言模型默认图中物体均为真实物理对象、在镜像反射场景下空间推理失效的问题，提出SpecuSpace基准以受控方式隔离反射影响。<br>
◆ 构建包含14.3K问题、5个维度20项子任务的基准，覆盖实验室RGB-D记录与真实照片，通过逐一改变镜面角度、物体密度和视点而保持物体布局不变来分离反射效应。<br>
◆ 发现开放权重模型在双镜场景中常报告两倍物体数，虽能识别反射却仍将其计为物体，过计数随反射副本增多而增长且不受模型规模或推理能力影响，最新闭源模型更准但仍会过计。<br>
◆ 将两面镜子灰度化几乎消除过计数，证明错误源于反射实例；提出免训练GeoProbe探针套件，逐级提供几何信息。<br>
◆ 仅标记哪些实例为虚像的探针能消除过计数，将计数翻倍的答案比例从62%降至4%，验证了诊断。</details></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32036">Inspect-IL: Memory-Augmented Imitation Learning for Autonomous Infrastructure Inspection</a><details><summary>摘要</summary>论文针对自主基础设施巡检中平台仅做几何覆盖、未像人类巡检员那样聚焦承重构件的问题，提出多模态模仿学习策略Inspect-IL，从专家遥操作示范中学习目标选择行为。<br>
◆ 策略在观测之外维护两种持久巡检状态表示：基于SLAM点云的空间记忆，以及记录已扫描表面与未探索区域的进度记忆。<br>
◆ 在输出每段动作块的同时预测当前应检查的缺陷类型。<br>
◆ 在两种布局的仿真中，缺陷召回率分别比最强基线提升25%和12%。<br>
◆ 能复现专家单次巡检的时间分配方式，但记录的缺陷数量较少。</details></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.11564">GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation</a><details><summary>摘要</summary>GEAR-Nav针对视觉语言导航VLA模型依赖昂贵机器人演示、且野外视频缺乏动作与目标标注的问题，提出利用无标注自我中心视频适配预训练VLA进行目标导航的方法。<br>
◆ 通过离线三维重建与度量目标定位构建解析训练能量，涵盖避碰、间隙、到达目标、进度和运动平滑五项约束。<br>
◆ 训练预言机对候选路径的路径点求能量梯度，并用线搜索选择修正步，动作头学习这些路径点更新以迭代精化采样初始路径。<br>
◆ 采用迭代数据集聚合，在模型诱导的中间路径上收集几何监督，扩展轨迹生成全过程的训练覆盖。<br>
◆ 将几何目标中的空间推理蒸馏进动作头，推理时仅用RGB观测和导航目标，无需场景重建、距离图或能量监督。<br>
◆ 在300对帧—目标上，14步精化将中位终点距离从8.87米降至1.26米；Isaac Sim成功率89.0%，真实世界无接触无安全干预成功率86.7%，无碰撞试验中平均最小间隙比VEGA高6.7厘米。</details></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2609.01059">Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models</a><details><summary>摘要</summary>论文针对视觉语言模型在动态三维空间推理中因过度依赖平滑轨迹先验而出现的运动学坍塌问题，提出Dyn-3D基准与TempoVista框架以显式建模相机自运动并消除尺度歧义。<br>
◆ 首次定义并揭示“运动学坍塌”现象，指出自然视频中的虚假视觉-运动关联与缺乏物理监督是模型在大位移下空间推理失效的根源。<br>
◆ 构建Dyn-3D基准，利用反事实三维渲染严格解耦视觉变化与真实运动学属性，为自运动感知提供可控且可量化的评测环境。<br>
◆ 提出TempoVista框架及Kinematic-GSPO算法，将度量级物理真值嵌入策略优化，使视觉表征在三维空间中显式落地。<br>
◆ 实验表明该方法显著提升运动估计精度与空间推理鲁棒性，验证相机动力学可作为有效的几何校准信号。<br>
◆ 核心创新在于将物理监督引入策略优化过程，从评测基准与训练算法两方面系统解决自运动歧义问题。</details></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2606.17511">MagicSim: A Path to Infinite Data for Embodied AI</a><details><summary>摘要</summary>MagicSim针对具身智能领域真实机器人演示数据采集成本高、难以规模化的问题，提出一套全栈仿真基础设施，通过自动化、可扩展的数据采集路径实现无限数据供给。<br>
◆ 无需人类演示或真实世界数据，即可自动生成多层级、经验证的长时程灵巧机器人轨迹流。<br>
◆ 将渲染与多物理仿真同底层控制、运动规划、可复用技能及高层任务推理集成于单一流水线。<br>
◆ 采用异构并行与异步采集机制，使不同机器人在共享物理时钟下于不同场景执行不同任务，各环境独立验证结果、保存成功轨迹并重置。<br>
◆ 支持重置与回放，实现低成本重试和从同一初始状态出发的反事实对比。<br>
◆ 覆盖接触丰富装配、灵巧手内操作、移动与全身操作、人机交互及生物工业场景，轨迹配对机器人原生控制空间动作与同步视觉、本体状态，可选触觉和视觉语言标注，直接监督视觉-语言-动作模型与世界动作模型，并支持通用模型中期训练。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.31692">FLaME: Grounding Large Language Models for Embodied Reasoning of Spatial Processes</a><details><summary>摘要</summary>论文针对连续空间过程（如温度、气体、无线电传播）难以通过稀疏观测进行推理的问题，提出FLaME框架，通过构建分层空间记忆并结合大语言模型实现具身空间推理。<br>
◆ 方法核心是构建结合场景上下文与空间信念的分层空间记忆，并将其与大语言模型耦合，以引导具身决策和回答部分观测的空间过程查询。<br>
◆ 为推理超出当前观测的范围，FLaME将空间记忆与反事实模型结合，预测结构化干预下空间场的变化。<br>
◆ 提出FLaME-Sim模拟器，生成带真值空间场的多样场景和环境特定问答对，并提供具身机器人接口用于主动感知与测量重建。<br>
◆ 在模拟和真实世界的静态室内WiFi场实验中，覆盖七类推理任务，模拟中整体推理得分比最强基线提升19.9个百分点。<br>
◆ 实验表明，将语言锚定于空间记忆能使具身智能体感知、推理并预测干预对空间过程的影响。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.31362">Spatial Intelligence: Foundations, Architectures, Methodologies, Applications and Challenges</a><details><summary>摘要</summary>本文旨在系统梳理空间智能这一通向AGI的基础支柱，通过整合计算机视觉、自然语言处理、3D/4D建模、机器人与认知推理等领域，构建从感知到行动的统一框架。<br>
◆ 提出空间智能的工作定义，追溯空间表征的演化脉络，并阐明其当下受到关注的原因与战略意义。<br>
◆ 建立空间感知表征基础，覆盖2D、3D、4D、语言、音频等单模态表征及其跨模态对齐方法。<br>
◆ 贯通从感知到生成的完整 pipeline，涵盖检测分割等感知任务、符号/几何/LLM驱动的推理，以及场景、视频与世界合成等生成任务。<br>
◆ 系统梳理具身智能体、虚拟/增强现实、地理空间系统、生物医学、智能助手及建筑、体育、文化遗产等应用场景。<br>
◆ 讨论空间智能的能力要求、研究空白、基准评测与真实部署方向，为研究者提供参考、为开发者提供实践指南。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30970">Onboard 3D Spatial Reasoning for Safe and Interactive Language-Guided UAV Planning</a><details><summary>摘要</summary>本文提出SARA-3D，用单一语言模型解决室内无人机跟随自然语言指令时的三维空间理解、自主规划与歧义消解问题。<br>
◆ 其三维编码器捕捉房间占用与空闲空间及每个物体的形状、外观、范围和可接近、降落、观察位置，使模型具备几何锚定的空间推理能力。<br>
◆ 模型先推理后行动，将目标物体与各航段航点写成短链再由无人机执行，并在请求歧义时由校准头读取候选计划概率，逐个开放决策向用户提问直至计划唯一。<br>
◆ 训练分四阶段：空间问答、模仿专家计划、带几何奖励的航点级强化学习、在冻结规划器上拟合校准头，且规划模型可部署于Jetson Orin Nano Super机载运行。<br>
◆ 在留出场景中完成87.2%的飞行任务，澄清机制有助于遵循用户意图；在三个扫描场景的41次真实飞行中完成73.2%的任务。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30876">SpaceNeXt: Spatial Understanding Is All About Language-Geometry Consistency</a><details><summary>摘要</summary>论文针对现有空间理解方法对语义等价问题回答不一致、预测与物体几何关系脱节的问题，提出SpaceNeXt框架，通过识别每个被引用实例并将其观测提升到共享3D空间来显式建立语言-几何一致性。<br>
◆ 核心思路是让VLM专注于为几何计算做实例识别，而非学习任务特定的答案映射或工具使用策略，从而统一多种空间任务。<br>
◆ 该方法将不同空间任务归结为同一范式，借助共享3D空间中的几何计算保证语言描述与几何事实一致。<br>
◆ 冻结的27B VLM在ReVSI-1K上平均得分85.9，超过GPT-6-Astra及所评估的空间智能体。<br>
◆ 仅用17K样本训练的SpaceNeXt-4B在完整ReVSI上达76.5、VSTI-Bench上达86.5，均超过最强开源基线。<br>
◆ 在OST-Bench、OVO-S-Bench和OSI-Bench上同样优于所评估的基线方法。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30357">LR-Bench: Diagnosing and Mitigating Left-Right Confusion in MLLMs for Human-Centric Spatial Understanding</a><details><summary>摘要</summary>论文针对多模态大模型在人物自身参考系下左右判断上存在的系统性混淆问题，提出诊断基准LR-Bench与轻量插件Spatial Latent Prompt（SLP）加以评测和缓解。<br>
◆ LR-Bench包含8048个人工标注二元QA对，覆盖2942张真实图像和1809段视频，涵盖外观、动作姿态、空间关系与时序动态四个维度。<br>
◆ 评测采用二元准确率、镜像配对一致性分数和LLM评判的描述协议三项指标，发现多数开源模型接近随机水平，且输入水平翻转后预测常保持不变，说明错误是系统性的而非随机的。<br>
◆ SLP将现成网格恢复模型得到的Mesh-Derived Part Map作为人体结构先验，通过可学习的部位嵌入和人物相对位置通道注入冻结的视觉token中。<br>
◆ 在冻结主干、可训练参数不足0.1M的条件下，SLP使三个MLLM主干在图像上提升36.9至48.7个百分点、视频上提升27.9至35.8个百分点，并明显优于全参数SFT和LoRA。<br>
◆ 结果表明增益源于结构先验的表示与注入方式而非单纯的域内监督，为多模态大模型的人物中心空间感知提供了轻量、参数高效的范式。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30223">LSM-VLM: Combining Long- and Short-Term Memory with a World Model for 3D Spatial Reasoning</a><details><summary>摘要</summary>论文针对视频中物体可见但缺失回答问题所需视角的问题，提出LSM-VLM，将长期场景图与短期鸟瞰地图结合以实现3D空间推理。<br>
◆ 方法上，视觉语言模型在场景图中选定目标节点，若视频覆盖目标位姿则检索对应帧，否则由世界模型沿地图规划路径生成新视角。<br>
◆ 为抑制幻觉影响，系统利用几何置信度更新地图单元，并且仅在地图支持时才将物体纳入场景图。<br>
◆ 通过复用已观测视角，将每个问题的世界模型调用次数从2.4次降至1.7次。<br>
◆ 在Qwen3-VL-8B基础上，VSI-Bench得分69.2%、SQA3D得分63.6%。<br>
◆ 相比微调主干，VSI-Bench提升7.7分，其中相对方向提升27.4分、路径规划提升18.8分。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2610.32177">$Ψ$-0.6: Adaptive Streams of Thought in a Unified Vision-Language World Model</a><details><summary>摘要</summary>论文针对AI能力分散于专用模型、难以灵活组合推理的问题，提出统一视觉-语言世界模型Ψ-0.6，以“思维流”在共享推理过程中自适应组合感知、语言、几何与仿真。<br>
◆ 思维流通过共享token接口交错生成与解读图像、文本及显式几何与运动表示，实现多模态中间表示的灵活切换。<br>
◆ 在多视角空间推理上零样本超越领先开源权重模型，借助几何中间表示推理可进一步提升性能。<br>
◆ 支持反事实仿真，能生成并解读想象场景，例如判断移动物体是否会阻碍通路。<br>
◆ 基于任务反馈的强化学习联合优化中间表示的选择、生成与使用，提升视觉问答准确率，且增益可迁移至未见基准。<br>
◆ 该工作为自适应物理推理提供路径，不仅预测物理世界，还能选择推理所用的表示方式。</details></td></tr>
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
<tr><td><a href='https://github.com/hku-mars/FAST_LIO'>FAST_LIO</a></td><td>5508</td><td>A computationally efficient and robust LiDAR-inert</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO2'>FAST-LIVO2</a></td><td>4997</td><td>FAST-LIVO2: Fast, Direct LiDAR-Inertial-Visual Odo</td></tr>
<tr><td><a href='https://github.com/hku-mars/r3live'>r3live</a></td><td>2502</td><td>A Robust, Real-time, RGB-colored, LiDAR-Inertial-V</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO'>FAST-LIVO</a></td><td>1669</td><td>A Fast and Tightly-coupled Sparse-Direct LiDAR-Ine</td></tr>
<tr><td><a href='https://github.com/hku-mars/loam_livox'>loam_livox</a></td><td>1633</td><td>A robust LiDAR Odometry and Mapping (LOAM) package</td></tr>
<tr><td><a href='https://github.com/hku-mars/LiDAR_IMU_Init'>LiDAR_IMU_Init</a></td><td>1565</td><td>[IROS2022] Robust Real-time LiDAR-inertial Initial</td></tr>
<tr><td><a href='https://github.com/hku-mars/Point-LIO'>Point-LIO</a></td><td>1411</td><td>Point-LIO</td></tr>
<tr><td><a href='https://github.com/hku-mars/livox_camera_calib'>livox_camera_calib</a></td><td>1331</td><td>This repository is used for automatic calibration </td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-Calib'>FAST-Calib</a></td><td>1166</td><td>A Handy Extrinsic Calibration Tool for LiDAR-camer</td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER'>SUPER</a></td><td>1152</td><td>SUPER</td></tr>
<tr><td><a href='https://github.com/hku-mars/BALM'>BALM</a></td><td>965</td><td>An efficient and consistent bundle adjustment for </td></tr>
<tr><td><a href='https://github.com/hku-mars/ikd-Tree'>ikd-Tree</a></td><td>822</td><td>This repository provides implementation of an incr</td></tr>
<tr><td><a href='https://github.com/hku-mars/r2live'>r2live</a></td><td>788</td><td>R2LIVE: A Robust, Real-time, LiDAR-Inertial-Visual</td></tr>
<tr><td><a href='https://github.com/hku-mars/STD'>STD</a></td><td>754</td><td>A 3D point cloud descriptor for place recognition</td></tr>
<tr><td><a href='https://github.com/hku-mars/ImMesh'>ImMesh</a></td><td>752</td><td>ImMesh: An Immediate LiDAR Localization and Meshin</td></tr>
<tr><td><a href='https://github.com/hku-mars/VoxelMap'>VoxelMap</a></td><td>741</td><td>一种高效的概率自适应体素映射方法，用于激光雷达里程计，提升定位精度和效率。</td></tr>
<tr><td><a href='https://github.com/hku-mars/Voxel-SLAM'>Voxel-SLAM</a></td><td>715</td><td>Voxel-SLAM</td></tr>
<tr><td><a href='https://github.com/hku-mars/M-detector'>M-detector</a></td><td>689</td><td>M-detector</td></tr>
<tr><td><a href='https://github.com/hku-mars/mlcc'>mlcc</a></td><td>646</td><td>Fast and Accurate Extrinsic Calibration for Multip</td></tr>
<tr><td><a href='https://github.com/hku-mars/ROG-Map'>ROG-Map</a></td><td>646</td><td>ROG-Map</td></tr>
<tr><td><a href='https://github.com/hku-mars/HBA'>HBA</a></td><td>631</td><td>[RAL 2023] A globally consistent LiDAR map optimiz</td></tr>
<tr><td><a href='https://github.com/hku-mars/MARSIM'>MARSIM</a></td><td>608</td><td>MARSIM是一款轻量级、点云逼真的LiDAR无人机模拟器。</td></tr>
<tr><td><a href='https://github.com/hku-mars/IKFoM'>IKFoM</a></td><td>575</td><td>A computationally efficient and convenient toolkit</td></tr>
<tr><td><a href='https://github.com/hku-mars/GS-SDF'>GS-SDF</a></td><td>557</td><td>[IROS 2025] LiDAR-Augmented Gaussian Splatting and</td></tr>
<tr><td><a href='https://github.com/hku-mars/LTAOM'>LTAOM</a></td><td>519</td><td>LTAOM</td></tr>
<tr><td><a href='https://github.com/hku-mars/LIV_handhold_2'>LIV_handhold_2</a></td><td>498</td><td>LIV-Eye: A Low-Cost LiDAR-Inertial-Visual Fusion 3</td></tr>
<tr><td><a href='https://github.com/hku-mars/Swarm-LIO2'>Swarm-LIO2</a></td><td>478</td><td>[T-RO 24] Swarm-LIO2: Decentralized, Efficient LiD</td></tr>
<tr><td><a href='https://github.com/hku-mars/btc_descriptor'>btc_descriptor</a></td><td>383</td><td>btc_descriptor</td></tr>
<tr><td><a href='https://github.com/hku-mars/D-Map'>D-Map</a></td><td>352</td><td>D-Map provides an efficient occupancy mapping appr</td></tr>
<tr><td><a href='https://github.com/hku-mars/DALIO'>DALIO</a></td><td>294</td><td>Degeneracy-Aware, Efficient LiDAR-Inertial Odometr</td></tr>
<tr><td><a href='https://github.com/hku-mars/UMI-3D'>UMI-3D</a></td><td>286</td><td>UMI-3D SLAM and Data Processing Pipeline: https://</td></tr>
<tr><td><a href='https://github.com/hku-mars/M2Mapping'>M2Mapping</a></td><td>275</td><td>[ICRA 2025] Neural Surface Reconstruction and Rend</td></tr>
<tr><td><a href='https://github.com/hku-mars/IPC'>IPC</a></td><td>259</td><td>Integrated Planning and Control for Quadrotor Navi</td></tr>
<tr><td><a href='https://github.com/hku-mars/SLAM-HKU-MaRS-LAB'>SLAM-HKU-MaRS-LAB</a></td><td>247</td><td>In this repository, we present our research works </td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER-Hardware'>SUPER-Hardware</a></td><td>237</td><td>SUPER-Hardware</td></tr>
<tr><td><a href='https://github.com/hku-mars/BDM'>BDM</a></td><td>236</td><td>Memory-Efficient Boundary Map for Large-Scale Occu</td></tr>
<tr><td><a href='https://github.com/hku-mars/dyn_small_obs_avoidance'>dyn_small_obs_avoidance</a></td><td>231</td><td>dyn_small_obs_avoidance</td></tr>
<tr><td><a href='https://github.com/hku-mars/decentralized_loam'>decentralized_loam</a></td><td>223</td><td>decentralized_loam</td></tr>
<tr><td><a href='https://github.com/hku-mars/LAMM'>LAMM</a></td><td>220</td><td>LAMM</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO-RS'>FAST-LIVO-RS</a></td><td>169</td><td>FAST-LIVO-RS 是一种考虑卷帘快门效应的激光雷达-惯性-视觉里程计系统。</td></tr>
<tr><td><a href='https://github.com/hku-mars/iBTC'>iBTC</a></td><td>158</td><td>iBTC</td></tr>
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
<tr><td><a href='https://github.com/ethz-asl/maplab'>maplab</a></td><td>2898</td><td>A Modular and Multi-Modal Mapping Framework</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxblox'>voxblox</a></td><td>1698</td><td>A library for flexible voxel-based mapping, mainly</td></tr>
<tr><td><a href='https://github.com/ethz-asl/okvis'>okvis</a></td><td>1376</td><td>OKVIS: Open Keyframe-based Visual-Inertial SLAM.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/segmap'>segmap</a></td><td>1096</td><td>A map representation based on 3D segments </td></tr>
<tr><td><a href='https://github.com/ethz-asl/lidar_align'>lidar_align</a></td><td>1072</td><td>A simple method for finding the extrinsic calibrat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hfnet'>hfnet</a></td><td>890</td><td>From Coarse to Fine: Robust Hierarchical Localizat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_active_3d_planning'>mav_active_3d_planning</a></td><td>716</td><td>Modular framework for online informative path plan</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_trajectory_generation'>mav_trajectory_generation</a></td><td>678</td><td>Polynomial trajectory generation and optimization,</td></tr>
<tr><td><a href='https://github.com/ethz-asl/polygon_coverage_planning'>polygon_coverage_planning</a></td><td>672</td><td>Coverage planning in general polygons with holes.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/dynablox'>dynablox</a></td><td>628</td><td>Real-time detection of diverse dynamic objects in </td></tr>
<tr><td><a href='https://github.com/ethz-asl/aerial_mapper'>aerial_mapper</a></td><td>622</td><td>Real-time Dense Point Cloud, Digital Surface Map (</td></tr>
<tr><td><a href='https://github.com/ethz-asl/wavemap'>wavemap</a></td><td>586</td><td>Fast, efficient and accurate multi-resolution, mul</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_voxblox_planning'>mav_voxblox_planning</a></td><td>579</td><td>MAV planning tools using voxblox as the map repres</td></tr>
<tr><td><a href='https://github.com/ethz-asl/robust_point_cloud_registration'>robust_point_cloud_registration</a></td><td>571</td><td>Robust Point Cloud Registration Using Iterative Pr</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxgraph'>voxgraph</a></td><td>557</td><td>Voxblox-based Pose graph optimization</td></tr>
<tr><td><a href='https://github.com/ethz-asl/COIN-LIO'>COIN-LIO</a></td><td>530</td><td>🪙 COIN-LIO: Complementary Intensity-Augmented LiDA</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hand_eye_calibration'>hand_eye_calibration</a></td><td>521</td><td>Python tools to perform time-synchronization and h</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxblox-plusplus'>voxblox-plusplus</a></td><td>466</td><td>A volumetric object-level semantic mapping framewo</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_control_rw'>mav_control_rw</a></td><td>461</td><td>Control strategies for rotary wing Micro Aerial Ve</td></tr>
<tr><td><a href='https://github.com/ethz-asl/nbvplanner'>nbvplanner</a></td><td>456</td><td>A real-time capable exploration and inspection pat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/BIEVR-LIO'>BIEVR-LIO</a></td><td>388</td><td>[RSS 2026] 🦫 BIEVR-LIO: Robust LiDAR-Inertial Odom</td></tr>
<tr><td><a href='https://github.com/ethz-asl/panoptic_mapping'>panoptic_mapping</a></td><td>334</td><td>A flexible submap-based framework towards spatio-t</td></tr>
<tr><td><a href='https://github.com/ethz-asl/vgn'>vgn</a></td><td>313</td><td>Real-time 6 DOF grasp detection in clutter.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/okvis_ros'>okvis_ros</a></td><td>305</td><td>OKVIS: Open Keyframe-based Visual-Inertial SLAM (R</td></tr>
<tr><td><a href='https://github.com/ethz-asl/versavis'>versavis</a></td><td>295</td><td>An Open Versatile Multi-Camera Visual-Inertial Sen</td></tr>
<tr><td><a href='https://github.com/ethz-asl/image_undistort'>image_undistort</a></td><td>278</td><td>A compact package for undistorting images directly</td></tr>
<tr><td><a href='https://github.com/ethz-asl/kitti_to_rosbag'>kitti_to_rosbag</a></td><td>259</td><td>Dataset tools for working with the KITTI dataset r</td></tr>
<tr><td><a href='https://github.com/ethz-asl/laser_slam'>laser_slam</a></td><td>246</td><td>This package provides an end-to-end system to lase</td></tr>
<tr><td><a href='https://github.com/ethz-asl/glocal_exploration'>glocal_exploration</a></td><td>224</td><td>Efficient local and global exploration on submap c</td></tr>
<tr><td><a href='https://github.com/ethz-asl/cblox'>cblox</a></td><td>209</td><td>Voxblox-based submapping</td></tr>
<tr><td><a href='https://github.com/ethz-asl/tsdf-plusplus'>tsdf-plusplus</a></td><td>209</td><td>TSDF++: A Multi-Object Formulation for Dynamic Obj</td></tr>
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
<tr><td><a href='https://github.com/ethz-asl/waverider'>waverider</a></td><td>107</td><td>RMPs on multi-resolution occupancy maps for effici</td></tr>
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
