# SLAM

[← 全部分组](../archive.md) · 共 **266** 篇

<details>
<summary><strong>展开本组摘要</strong> · 266 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.31</td><td><a href="https://arxiv.org/pdf/2612.50035">QR-DOV: A DeepONet-Aided Unscented Kalman Filter for Quadrupedal Robot Navigation</a><p>针对GNSS不可用且相机、激光雷达等外部感知退化的四足机器人导航场景，本文提出QR-DOV框架，利用DeepONet辅助无迹卡尔曼滤波，在不依赖外部传感器的情况下提供速度更新以抑制腿式里程计的位置误差累积。<br>
◆ 方法上，分支网络编码关节状态、足端接触与惯性测量窗口，主干网络编码窗口内时间，使网络将机体速度表示为时间的连续函数。<br>
◆ 训练采用窗口末端Sobolev损失，同时匹配窗口末端的速度及其加速度，并引入速度约束，在横向与垂向速度较小时将其置零以进一步提升性能。<br>
◆ 在超过244分钟、5.6公里的真实数据上采用交叉验证评估，测试数据未参与训练。<br>
◆ 相比腿式里程计位置误差降低43.9%，相比学习型神经测量网络降低26.5%。<br>
◆ 结果表明，去除对外部感知的依赖后，该方法在标准传感管线失效的严重环境退化条件下仍能保持导航可靠性。</p></td></tr>
<tr><td>2026.12.31</td><td><a href="https://arxiv.org/pdf/2610.21199">LIN-SLAM: Lightweight LiDAR--Inertial Neural SLAM for Real-Time Onboard Navigation</a><p>本文提出LIN-SLAM，一种将高频几何LiDAR-惯性估计与神经隐式跟踪、持续建图和全局优化耦合的轻量混合SLAM方法。<br>
◆ 提出几何LiDAR-惯性前端与神经隐式后端紧耦合的混合架构，在保持高效状态估计的同时获得连续地图表示和全局精化能力。<br>
◆ 实现轻量化神经隐式跟踪与持续建图后端，显著降低现有神经隐式SLAM的计算开销，支持实时在线运行。<br>
◆ 在三个数据集、十二个序列、32/64/128线LiDAR配置上取得最低整体ATE，定位精度优于现有几何和神经隐式SOTA方法。<br>
◆ 在Unitree Go2、Jetson Orin NX和16线LiDAR平台上完成1.47公里室内重复走廊实时定位与神经建图，端点闭合误差仅0.141米。<br>
◆ 据所知，这是首个在移动机器人平台上实时在线运行并保持SOTA定位精度的神经隐式后端LiDAR-惯性SLAM系统。</p></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47951">VON-LIO: Uncertainty-Aware Viewpoint-Oriented Normals for Indoor LiDAR-Inertial Odometry Under Structural Occlusion</a><p>本文针对室内薄结构（如墙体、楼板）两侧面靠近且朝向相反导致的遮挡面误匹配与地图面合并问题，提出VON-LIO激光雷达惯性里程计框架。<br>
◆ 提出视点导向法向量不确定性量化方法，分两步分别量化邻域拟合平面的倾斜不确定性和平面朝向视点一侧的侧向不确定性。<br>
◆ 仅当法向量可靠时才用于拒绝遮挡面误匹配，避免噪声点和掠射视角下不可靠法向量造成错误剔除。<br>
◆ 地图中分别保留薄结构两个面的法向量，并利用后续扫描持续细化，防止两面合并。<br>
◆ 在两个公开基准数据集上，多数环境下精度优于基线方法。<br>
◆ 在楼梯间场景中地图成功保持楼板两面分离，绝对轨迹误差比最佳基线低43%。</p></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47511">When Two Wrongs Almost Make a Right: Systematic Errors in the KITTI Odometry Benchmark</a><p>本文针对KITTI里程计基准数据中存在的系统性误差问题，通过从点云和轨迹中识别并量化多项误差源，提出了相应的校正方法并验证了其效果。<br>
◆ 发现LiDAR方位角存在约0.035度的系统性偏差，该偏差在KITTI-360数据中复现，并推导出方位角误差导致估计旋转的规律，预测值与七种里程计方法的实测结果吻合。<br>
◆ 揭示GPS/INS与LiDAR之间的已发布旋转关系在偏航角上存在约0.3度误差，且真值将椭球坐标按球面投影导致东西向距离偏短0.19%、南北向偏长0.10%。<br>
◆ 指出接收机缺乏RTK校正时真值出现跳变，且已发布扫描的运动补偿取整GPS/INS采样数引入额外噪声。<br>
◆ 校正方位角可使七种方法的绝对位置误差降低30%，反向校正则增加60%；同时校正前三项误差后，四种方法的平移误差从0.44-0.57%降至0.34-0.50%。<br>
◆ 这些误差部分相互掩盖，仅校正方位角反而使基准评分变差，作者公开了校正数据与工具。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2611.22385">DGV-DLIVO: Degeneracy-Guided Visual Fusion for Direct LiDAR-Inertial-Visual Odometry in Degenerate Tunnel Environments</a> · <a href="https://github.com/0RayZhang0/DGV-DLIVO">代码</a><p>本文针对水电站泄洪隧洞等长距离地下设施中重复几何结构导致LiDAR沿隧道轴向约束不足、弱纹理与光照变化加剧视觉退化的问题，提出DGV-DLIVO——一种退化引导的视觉融合直接LiDAR-惯性-视觉里程计方法。<br>
◆ 创新性地将LiDAR退化方向作为主动引导信号，而非将视觉视为通用互补传感器，用于确定有效视觉区域并建立LiDAR锚定的视觉关联。<br>
◆ 提出子空间选择性融合策略，仅将视觉约束引入缺失的运动子空间，同时自适应抑制同方向上不可靠的LiDAR信息并保留可靠几何约束。<br>
◆ 在真实水电站隧洞实验中，主流LIO、LIVO和VIO方法出现停滞、振荡、严重欠行、曲线漂移或发散，而本方法在车载和手持采集下均保持连续且方向一致的隧道轴向运动估计。<br>
◆ 在40米隧道序列上达到91.4%的行进比率，显著提升了纵向运动恢复能力和轨迹稳定性，验证了退化引导自适应融合在严重退化地下环境中机器人巡检的有效性。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44702">GOOD-LO: Geometry-Guided On-Demand Doppler Fusion for Robust FMCW LiDAR Odometry</a><p>本文针对传统激光雷达里程计在几何退化与高动态场景中易漂移的问题，提出GOOD-LO方法，在扫描配准中按需融合FMCW多普勒信息。<br>
◆ 基于鸟瞰图中内点的空间覆盖度估计自车速度，抑制单一大运动物体带来的多普勒偏差。<br>
◆ 通过比较当前几何约束与离线标定的基线，为各轴设置逐轴多普勒权重，避免固定权重在约束变化时降低精度。<br>
◆ 仅在几何约束充分弱化的机体轴上，用估计的自车速度约束位姿优化中的平移。<br>
◆ 在公开数据集与自采数据集上的实验表明，该方法在动态干扰下自车速度估计更准确，在几何退化环境中里程计鲁棒性更强。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44508">Gravity-Anchored Tilt Correction: A Plug-in Layer that Suppresses Height Drift in LiDAR-Inertial Odometry</a><p>本文针对LiDAR惯性里程计在道路上高程漂移严重的问题，提出一种外挂于未修改里程计输出的重力锚定倾斜校正层，通过恢复估计器外部缺失的重力参考来抑制轨迹缓慢倾斜。<br>
◆ 该方法利用加速度计和里程计自身速度在十秒窗口内测量重力方向，并在每次扫描时按小比例将轨迹拉回重力方向，从而消除恒定校正无法处理的残余倾斜。<br>
◆ 加速度计零偏与起始垂直方向误差被在线估计，且借助车辆转弯使二者与里程计倾斜可区分，低噪声陀螺仪可进一步降低校正滞后。<br>
◆ 在四个公开数据集四类惯性传感器的37段行驶（161公里）上，该方法将FAST-LIO2从头累积的高程误差从81.4米降至1.36米，全轨迹对齐后残余误差从11.1米降至0.56米，且不影响水平精度。<br>
◆ 相同参数下，该方法还将LIO-SAM、KISS-ICP和GenZ-ICP的累积高程误差分别降低22倍、45倍和69倍。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41628">Khronos-2: Lifelong Spatio-Temporal Metric-Semantic SLAM with Bounded Memory</a><p>Khronos-2针对动态环境中长期时空度量语义SLAM地图随运行时间无限增长的问题，提出将地图规模约束于场景空间范围而非运行时长的方法。<br>
◆ 提出从形变图中近似边缘化机器人位姿的方法，并在纯平移图模型下证明该边缘化为精确且具有闭式解。<br>
◆ 证明控制点之间的耦合随时间间隔呈指数衰减，因此无需构造稠密边缘化矩阵即可构建图结构。<br>
◆ 开发终身建图模块，可在归档地图中配准重访、无需机器人轨迹即可就地校正漂移，并在保留变化证据的同时融合冗余几何。<br>
◆ 在仿真及轮式、足式、手持平台的RGB-D与激光雷达室内外实验中，Khronos-2在几乎所有指标上匹配或超过Khronos。<br>
◆ 在近一小时重访场景下，地图大小减少84.9%，且精度与未融合地图相当。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2608.19522">LF-GICP: Parameter-Free Degeneracy-Aware LiDAR Odometry via a Voxel-Normal Localizability Field</a><p>本文针对激光雷达里程计在隧道、走廊等几何退化环境中沿不可观测轴无界漂移、现有退化处理需按环境调参的问题，提出一种无需调参的退化感知方法。<br>
◆ 指出现有体素化GICP中协方差正则化会人为掩盖平移退化，使GN Hessian无法反映真实可观测性。<br>
◆ 提出无正则化的体素法向可定位性场，并用两个统计量刻画退化：归一化比例f0检测方向各向异性，绝对单体素质量λ0区分信息缺失（隧道）与信息稀释（稠密开阔场景）。<br>
◆ 用时间中值门控融合两个统计量，触发Fisher信息对应加权，实现自适应退化处理。<br>
◆ 仅在两条短序列上按固定规则标定一次后冻结参数，在相同评测协议下取得最低KITTI相对平移误差0.865%，并在GEODE隧道、MulRan和HeLiPR均值上优于重跑的基线方法，且无需重新调参即可泛化到四种传感器类型。<br>
◆ 实证表明直线均匀隧道沿轴向对纯激光雷达配准仍本质不可观测。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40204">NeuROAM: A Dataset for Large-Scale, Heterogeneous, Multi-Robot SLAM with Real Communication Measurements</a> · <a href="https://neufieldrobotics.github.io/NeuROAM/">代码</a><p>本文针对现有多机器人数据集仅覆盖协作SLAM部分挑战的问题，提出NeuROAM数据集，由五台异构机器人在东北大学波士顿校区同步采集，涵盖多楼层室内外场景与真实通信测量。<br>
◆ 数据集包含67条序列、3.95小时、12.7公里，覆盖两栋建筑14层及室外路线，含28次电梯乘坐。<br>
◆ 机器人记录双目图像、LiDAR扫描、惯性测量和机器人间链路统计，全部由共享GNSS驯服时钟打时间戳。<br>
◆ 提供统一坐标系下的真值轨迹和246个人工验证的机器人内与机器人间重访点。<br>
◆ 基准测试八个单机器人SLAM系统，发现没有方法能在完整多楼层路线上可靠跟踪，相机方法在暗光或无纹理快速运动时丢失跟踪，LiDAR方法在几何退化环境中表现不佳。<br>
◆ 用真值里程计评估两个协作SLAM系统，即使通信不受限，两者也因接受相似楼层间的错误闭环而产生扭曲的团队地图，回放实测通信链路后检测到的机器人间重访显著减少。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2610.39691">Smartphone Indoor Localization Enhanced by Hierarchical Multi-Sensor Context Recognition</a><p>本文提出一种由分层多传感器上下文识别增强的智能手机室内定位框架，针对PDR在航向漂移、结构转换和携带模式变化下的误差累积问题，将多传感器信息识别为环境、场景和活动概率，并转换为场景事件段与动作上下文段。其核心贡献在于用分层语义为不同类型定位误差提供定位专用校正线索，而非将所有上下文视为单一事件流或局部修正信号。实验在跨楼层与多动作轨迹上以LiDAR-SLAM为参考，验证该方法优于PDR和代表性学习惯性里程计基线。<br>
◆ 构建数据与模型联合驱动的分层上下文识别模型，输出环境、场景和活动概率并形成两类语义段。<br>
◆ 提出场景事件段约束的PDR校正机制，融合走廊航向约束、地标吸引、固定滞后回溯和垂直过渡处理。<br>
◆ 提出动作上下文段驱动的RoNIN位置补偿，针对携带模式相关漂移实现动作感知修正。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39231">MARO: Bounding Heading Drift in Single-Chip Radar Odometry with Indoor Walls</a><p>论文针对单芯片毫米波雷达里程计航向漂移无界增长的问题，提出利用室内正交墙体作为不漂移的航向参考，实现无需IMU和回环检测的纯雷达里程计方法MARO。<br>
◆ 方法核心：从学习的鸟瞰占据扫描中估计墙体方向，在四个90°模糊候选中通过仅偏航配准选出正确航向。<br>
◆ 创新点：对配准航向施加在模糊边界处衰减至零的修正增益，避免惯性传感器依赖。<br>
◆ 数据支撑：IQ1M数据集三个测试建筑中91%的激光雷达帧可见正交墙体，验证了墙体参考的普遍性。<br>
◆ 主要结果：18条留出轨迹上平均误差1.56米（无墙体读数时为6.40米），250米内航向误差中位数低于4°。<br>
◆ 泛化与兼容：同一锚定使Radarize误差从0.86降至0.52米、雷达惯性里程计从1.30降至0.93米；自采12个闭环零样本测试中位漂移3.4%（Radarize为8.0%）。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39182">ZeroSync: Learning Motion Matching from Paired Relative Timestamp Shifts</a><p>论文针对异构传感器间未知时间偏移估计中稀疏或重复运动导致对齐模糊的问题，提出ZeroSync方法，通过在共享运动表示中学习受控时间戳偏移下的时间匹配。<br>
◆ 各传感器前端将观测转换为角速度序列，输入共享评分网络进行跨传感器匹配。<br>
◆ 仅对单路信号施加时间偏移，既保留真实运动又无需绝对时钟标签即可提供监督信号。<br>
◆ 共享估计器设有两个分支，分别细化分量级和块级相关性，已知偏移用于监督两者的相对偏移分布。<br>
◆ 置信度头从运动充分且质量良好的正例和人为置零运动的负例中学习恢复成功率。<br>
◆ 在相机-IMU和LiDAR-IMU机器人数据上，学习到的残差评分提升了配对恢复且无需置信度筛选，改进在数据集内等权、跨评分骨干与未见数据集上均保持，并能在大幅注入时延下恢复下游视觉惯性与激光惯性里程计。</p></td></tr>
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
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.28101">The Bend Is in the Data: Apparent Beam Elevation Offsets in Six Public LiDAR Datasets, Estimated from Gravity</a><p>论文发现六个公开LiDAR数据集的点云存在系统性光束俯仰角标定误差，并提出利用数据集自身加速度计估计该偏差的无需真值轨迹的校正方法。<br>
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
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2606.00307">ScaRF-SLAM: Scale-Consistent Reconstruction with Feed-Forward Models and Classical Visual SLAM</a> · <a href="https://ori-drs.github.io/ScaRF-SLAM">代码</a><p>本文提出ScaRF-SLAM,一种将经典基于特征的视觉SLAM与几何基础模型(GFM)解耦融合的框架,旨在解决直接使用GFM预测进行位姿跟踪时因模型不确定性导致的精度问题。该方法利用经典SLAM实现鲁棒低延迟的位姿跟踪,而将GFM专门用于稠密建图,从而避免GFM预测误差传播到位姿估计中,同时对重建施加几何约束。系统通过多关键帧构建子图,采用轻量级的帧与子图尺度优化保证尺度一致性,并支持在线更新以反映SLAM轨迹的修正。实验表明,该方法在建筑尺度数据集上每10米误差约2厘米,在大规模户外场景中每30米误差约10厘米,重建精度较现有方法提升10%-20%。<br>
核心创新点如下:<br>
◆ 提出跟踪与建图解耦的架构,经典特征SLAM负责位姿估计,GFM专注稠密重建,避免GFM预测误差对位姿的负面影响。<br>
◆ 设计基于帧和子图的轻量级尺度优化机制,解决GFM预测中跨帧深度尺度不一致的问题,保证全局几何一致性。<br>
◆ 采用基于投影的子图内点云融合,并支持在线更新子图以同步SLAM轨迹的回环修正,实现可扩展的稠密重建。<br>
◆ 构建了一个富含回环、建筑级室内数据集,提供精确传感器轨迹与LiDAR真值,为稠密SLAM评测提供新基准。<br>
◆ 在建筑级与大规模室外场景中均验证了优越的轨迹精度和重建精度,展现出良好的可扩展性与实用性。</p></td></tr>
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
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2508.03672">Inland-LOAM: Voxel-Based Structural Semantic LiDAR Odometry and Mapping for Inland Waterway Navigation</a><p>针对内河航运中现有海图缺乏实时细节、传统LiDAR SLAM在水域环境易产生垂直漂移且地图缺乏语义的问题，本文提出面向内河航道的LiDAR SLAM框架Inland-LOAM。<br>
◆ 采用改进的特征提取与水面平面约束，有效抑制垂直方向漂移。<br>
◆ 提出基于体素几何分析的新流程，将三维点云转化为结构化二维语义地图，支持桥梁净空等导航参数的实时计算。<br>
◆ 设计自动化模块提取岸线并导出为轻量级、兼容IENC格式的数据。<br>
◆ 在真实数据集上的评测表明，其定位精度优于现有先进方法，生成的语义地图与岸线与实际环境吻合，为自主导航提供可靠态势感知数据。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.38137">SDF-BA: Geometric Bundle Adjustment in Signed Distance Fields for LiDAR SLAM</a><p>SDF-BA提出一种面向LiDAR SLAM的SDF几何光束法平差，联合优化机器人位姿与TSDF值，并从距离观测直接建立位姿相关的地图约束。<br>
◆ 利用有符号距离、场梯度和表面位置间的几何关系，在SDF域构造观测—地图约束，解决局部观测推断距离与全局SDF不一致的问题。<br>
◆ 将距离观测纳入统一非线性最小二乘目标，同时约束轨迹、零水平面和离面TSDF值，使地图不再只是位姿估计的固定参考。<br>
◆ 设计紧凑的TSDF优化状态以保持计算可行性。<br>
◆ 面向大规模环境，将SDF-BA嵌入基于子图的SLAM框架，局部联合优化位姿与TSDF，并通过直接基于SDF的图优化对齐子图。<br>
实验在公开LiDAR数据集上表明轨迹精度和重建质量优于代表性先进方法，消融验证了联合位姿—地图优化及零水平面外几何约束的收益。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.32335">GOLD-SLAM: Gaussian-splatting Omnidirectional LiDAR-Depth SLAM</a><p>本文提出GOLD-SLAM，一种融合全景相机与LiDAR深度先验的全向高斯泼溅SLAM系统，在球形域完成跟踪与建图，兼顾高质量渲染和几何重建。<br>
◆ 在LiDAR覆盖不足区域利用跟踪到的视觉特征辅助位姿估计，缓解全景视场与LiDAR视场不匹配问题。<br>
◆ 提出深度感知地图扩展与修剪DAEP，抑制新观测表面覆盖不足和增量建图中的漂浮伪影。<br>
◆ 构建WHOLE无人机数据集，覆盖弱几何、高动态、全向、低光和简单场景，支持更全面评测。<br>
◆ 在公开基准与WHOLE上取得有竞争力渲染质量，较现有全景基线平均PSNR提升5.56至9.10 dB，平均Depth-L1降低71.9%至83.9%。<br>
此外，在Jetson Orin NX上验证嵌入配置可在线运行，但重建质量有所折衷。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30166">Toward Open Room-Scale Scanning with Consumer LiDAR via Depth-Inertial Odometry</a><p>论文针对消费级LiDAR室内扫描依赖ARKit黑箱、无法追溯误差来源的问题，提出开源可检查的深度-惯性里程计方案Mobile-LIO。<br>
◆ 方法上完全不用ARKit位姿，仅凭手机深度与惯性数据实现室内尺度扫描，各阶段均可检查。<br>
◆ 在七个ScanNet++ iPhone录制上全部完成，与ARKit参考偏差0.2–2.0米，而六个开源LiDAR-惯性估计器42次运行中41次偏差至少4.46米。<br>
◆ iPhone 15 Pro Max上修正版在15次回放中14次跟上传感器，数据集结果基于修正前的估计器。<br>
◆ 与激光扫描网格对比，3米内记录深度中位偏差1–5厘米，ARKit位姿融合地图中位偏差1.8–2.3厘米，Mobile-LIO为8–17厘米。<br>
◆ 借助开源可检查性定位误差来源：最大误差场景中无噪声渲染深度将偏差从1.97米降至0.04米，说明记录深度误差（5–7米处达20–54厘米）与估计器共同作用。<br>
◆ 结论是设备端开放室内扫描可行，但精度尚不及ARKit位姿地图，后者也仅勉强达到USIBD最粗精度等级LOA10。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27633">Instant-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Compact Geometry and a Bounded Single-Reference-Frame Map</a> · <a href="https://github.com/Faker-0714/Instant-LIVO.git">代码</a><p>Instant-LIVO针对资源受限平台上LIVO部署困难的问题，提出一种紧耦合高速实时LiDAR-惯性-视觉里程计系统。<br>
◆ 提出基于空间哈希OctVox的紧凑几何地图，并用缓存辅助的启发式分阶段KNN搜索加速局部邻域检索与平面拟合。<br>
◆ 设计有界单参考帧视觉地图，依据跟踪状态自适应更新参考帧，并采用Schmidt型不确定性感知光度融合维持参考位姿与当前状态的相关性。<br>
◆ 通过IMU预测、LiDAR几何校正和视觉光度校正的串行流程实现多传感器融合。<br>
◆ 在32个公开基准和自采数据集上，X86与ARM平台平均处理速度分别提升约2.3倍和2.1倍，峰值内存降至约1/20和1/13。<br>
◆ 实验表明该方法在精度与计算效率上均优于现有LIO和LIVO基线。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.10566">Recursive Bayesian Monitoring of SLAM Failures for LiDAR-Based UAV Navigation</a><p>本文针对激光雷达无人机SLAM中几何表现型故障难以检测的问题，提出仅依赖SLAM后端几何输出的场景几何一致性监测器。<br>
◆ 方法用递归潜在体素几何表示重访局部区域，将当前观测与可信延拓解释及弱非传播参考解释进行对比，生成体素级证据差异并聚合为固定边界监测信号，实现在线故障判定与下游安全响应。<br>
◆ 该方法不依赖先验地图、估计器内部变量或冗余传感，适用于部署型与资源受限机器人。<br>
◆ 可检测累积漂移、突发误配准和后端地图损坏等几何表现型故障。<br>
◆ 在自采集序列上实现4/4故障后有效声明且无故障前误报，在五个损坏GEODE序列中全部检出且五个几何一致序列无误报。<br>
◆ 仅增加0.1–0.2%绝对CPU负载，并支持无人机闭环检测—隔离—恢复流程。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22850">Pelorus: Resource-Aware Lidar-Inertial Odometry</a><p>Pelorus针对激光雷达惯性里程计在线处理高分辨率点云时内存与算力无界的问题，提出一种资源感知的LIO方法，核心是固定容量多分辨率体素正态分布地图与迭代等变状态估计器。<br>
◆ 采用基于相关性的地图逐出策略，使地图内存保持有界，避免随运行时间无限增长。<br>
◆ 引入成熟度加权的图更新机制，抑制不一致观测对地图与状态估计的干扰。<br>
◆ 管线支持CPU与GPU并行运行，并提供CUDA、Vulkan、Metal后端，实现GPU卸载。<br>
◆ 在三个公开数据集五个序列上，十项指标中七项取得最低相对位姿误差，内存占用小且有界。<br>
◆ 使用GPU卸载时CPU负载为所有对比方法中最低，在Jetson Orin NX上以10Hz处理128线激光雷达。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22047">SE(3)-LIVOM: Adaptive Multi-LiDAR-Inertial-Visual Odometry and Mapping</a> · <a href="https://github.com/url-kaist/se3-livom-comfort">代码</a><p>本文针对GrandTour数据集中腿足机器人在坍塌建筑、工地和雪地等复杂场景下的实时定位与建图问题，提出SE(3)-LIVOM多传感器融合里程计与建图系统。<br>
◆ 将SE(3)-LIO前端扩展到多LiDAR与相机融合，实现双LiDAR、单相机和IMU的实时运行。<br>
◆ 提出自适应降采样策略，使单帧扫描处理时间在场景内和跨场景均保持在约35毫秒。<br>
◆ 设计在线后端，通过子图上的平面束调整与增量位姿图优化来校正漂移。<br>
◆ 所有场景采用单一配置，在六个测试场景上取得平均ATE 1.40厘米的精度。<br>
◆ 该系统获得IROS 2026 COMFORT挑战赛总冠军，代码已开源。</p></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2611.19765">M-CROSS: A Multisensor Simulation Dataset for SLAM across Water--Land Transitions</a><p>论文针对水陆跨域机器人SLAM在介质切换时传感器特性突变、现有数据集与指标无法刻画过渡期退化与失败的问题，提出首个面向连续水陆过渡的多传感器仿真数据集与基准M-CROSS。<br>
◆ 数据集提供LiDAR、声呐、双目相机、IMU、DVL与深度测量的同步数据，含6DoF位姿真值、逐传感器介质状态标注及介质相关的传感器退化模型。<br>
◆ 提出过渡感知评测协议，包括轨迹完成率TCR、分段绝对位姿误差PW-APE、过渡终点误差TEE和过渡存活期TSP四项指标。<br>
◆ 四项指标分别衡量轨迹完成度、单一域内精度、过渡引发的误差以及长时间部分浸没下的定位存活能力。<br>
◆ 对6种代表性SLAM系统的实验表明，现有方法无法在全套水陆过渡中同时保持定位精度与轨迹连续性，普遍出现过渡漂移、轨迹断裂与跟踪失败。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16918">CT-SGAL-LIO: Causal Continuous Time Refinement of Discrete LiDAR Inertial Odometry</a><p>论文针对离散LiDAR惯性里程计后验位姿流在短时域内易振荡的问题，提出CT-SGAL-LIO连续时间精化模块，在不修改原SGal(3)估计器的前提下对其后验位姿流进行平滑。<br>
◆ 方法核心是在投影后的SGal(3)后验上直接做连续时间轨迹精化，对近期位姿的有界窗口拟合三次轨迹，并在小的固定滞后处求值。<br>
◆ 由于查询时刻落在已观测区间内，精化位姿通过插值而非外推获得，从而在保持因果性的同时实现平滑。<br>
◆ 在GRAND-TOUR、MCD和GEODE三个公开基准的17个序列上提升了相对轨迹精度，同时基本保持全局精度。<br>
◆ RTE在GRAND-TOUR上最高提升70%，在GEODE全部7个序列上降低9.9%至51.1%。<br>
◆ 19.5分钟R-Campus实验中后验跳变减少85.4%，首尾差距仅变化4.7毫米。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16752">AgriSense: Vision-Language Decision Support and Robotic Intervention in a Virtual Greenhouse Copy title</a><p>论文针对虚拟温室中自主机器人需集成感知、导航、环境调控与植株级干预的问题，提出AgriSense框架，结合Isaac Sim虚拟温室、四足移动操作臂、RGB与LiDAR惯性传感、环境控制及监督式视觉语言决策支持。<br>
◆ 方法上采用冻结的DINOv2与BERT编码器并融合结构化环境输入，联合预测十二项环境参考值、目标区域与干预标志。<br>
◆ 检查点回放复现43个区域决策中的41个；五种随机种子下完整、去图像、去语言三种配置在源分组测试集上均达44个区域决策中的43个正确，无多模态增量增益证据。<br>
◆ 完整模型温度平均绝对误差0.249摄氏度、湿度2.030个百分点、土壤湿度0.997个百分点；仅传感器输入区域准确率与完整模型相当，仅语言输入为68.64%。<br>
◆ 外部真实图像基准显示分布偏移局限；五条离线Point-LIO路线刚体对齐轨迹误差5.22至17.32毫米，40个虚拟臂目标中32个通过几何验收。<br>
◆ 六项长时程气候案例与故障协议刻画集成边界，导航与集成处理依赖仿真器状态输入，物理温室性能与农艺疗效尚未验证。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16205">QVS-LIVO RiskMap: Health- and Information-Aware View Selection for Multi-Camera LIVO and Off-Road Risk Mapping</a> · <a href="https://github.com/zihanPan-HIT/QVS-LIVO">代码</a><p>论文针对越野环境下多相机观测可靠性差异大、退化几何约束难以互补的问题，提出QVS-LIVO RiskMap方法，将状态估计的视觉处理与语义建图的视觉处理解耦。<br>
◆ 前端在共享激光惯性后验上进行只读预跟踪，结合观测健康度与几何互补性评估各相机，并通过通道健康记忆与切换迟滞机制最多选择一个合格视图进行直接光度校正，无合格视图或校正未通过时保留后验。<br>
◆ 建图后端在共享世界栅格中融合所有可用视图的语义观测，利用车辆尺度几何约束语义风险修正，并以时空证据支持风险确认，输出局部BEV风险图和带障碍实例体素的全局2.5D语义地形风险图。<br>
◆ 在两条野外序列上水平RMSE分别为0.910 m和1.664 m，在退化长路线序列上较FAST-LIO2降低误差43.3%。<br>
◆ 在包含丢帧、黑帧和60 ms时间戳偏移的12种受控相机故障配置下均保持完整轨迹，误差为1.54-2.23 m。<br>
◆ 部署于NVIDIA Jetson AGX Orin时局部与全局建图频率分别为9.94 Hz和2.00 Hz，局部建图中位延迟32.4 ms，验证了实时可行性。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.09045">When to Trust the BIM: Identifiability-Aware LiDAR-Inertial--BIM Fusion under As-Built Deviations</a><p>论文针对BIM作为激光惯性里程计全局参考时，扫描与BIM不一致可能源于位姿误差、竣工偏差或房间偏移且部分几何下观测无法区分的问题，将其形式化为三类故障的归因识别问题，并提出可辨识性感知的融合方法。<br>
◆ 方法核心是推导出归因何时可能的几何判据，据此仅在故障可归因时报告归因，否则保留候选、在歧义方向上推迟BIM更新与位姿修正，待新参考到达后恢复。<br>
◆ 预注册二维实验中，在可检测但不可归因的情形下，该方法条件错误率为0.83%，而基于不确定性弃权的基线在同回答率下为31.67%。<br>
◆ 在5,600个可归因案例中，方法5,574次给出唯一归因且无错误归因。<br>
◆ 在实验室房间IFC模型与SLABIM数据集三层楼的配对故障注入中，方法未产生任何误目标归因（实验室168个条件中0次，SLABIM 1,302个条件中0次），并正确归因了实验室全部8个预计可归因故障。<br>
◆ 两个复现基线在所有设置下均产生了误目标结构标记，凸显该方法在抑制错误BIM更新方面的优势。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2606.16881">SGM-SLAM: Scene Graph Matching for Data-Efficient Distributed SLAM</a><p>本文提出了一种面向多机器人团队的数据高效分布式SLAM框架，利用场景图匹配来识别机器人间的测量约束。<br>
◆首次仅利用对象标签和质心进行场景图匹配以识别机器人间约束，区别于以往依赖特征级匹配的方法。<br>
◆创新性地通过融合RGB-LiDAR点云构建场景图，生成语义分割点云层与离散有界对象层伴随机器人轨迹。<br>
◆通过协作交换与匹配邻居机器人的对象数据完成场景图匹配，并采用多步数据交换与优化过程最大化通信效率。<br>
该框架在室内外真实腿式机器人及仿真数据集上均验证了其有效性与高效性。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07463">FREE-LIVO: Physically Decoupled Yet Tightly Coupled LiDAR-Inertial-Visual Odometry</a><p>FREE-LIVO提出一种面向模块化异构机器人系统的紧耦合LiDAR-惯性-视觉里程计，核心贡献是在不依赖刚性LiDAR-相机外参和LiDAR-相机时间同步的条件下实现鲁棒状态估计。<br>
◆无需固定LiDAR-相机相对位姿和精确时间同步，即可联合优化多传感器状态。<br>
◆利用生成模型由单次LiDAR扫描生成密集强度图，并用预训练图像特征匹配器建立相机图像与LiDAR强度图的3D点到像素对应。<br>
◆由该对应构造跨采集时刻的重投影因子，并与点云配准、视觉特征跟踪及各传感器IMU约束放入同一因子图联合优化。<br>
在M3DGR六个序列上，无外参时平均ATE RMSE为0.45米，且在最高0.5秒时间同步误差下精度退化很小。<br>
将LiDAR和相机分别安装在不同机器人上的实验表明，该方法还能联合估计独立运动传感器的轨迹。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03106">A Tightly Coupled Magnetic-Inertial SLAM System for Field Robots</a><p>本文提出紧耦合磁惯性SLAM系统MISLAM，仅使用IMU与九磁强计阵列，不依赖外部里程计或平台特定运动假设。<br>
◆ 创新性地将惯性导航模型与局部多项式磁场模型结合用于短期运动估计，并利用全局高斯过程磁场模型和误差状态卡尔曼滤波进行漂移校正。<br>
◆ 实现无需视觉、激光、轮式里程计或预装基础设施的紧耦合磁惯性融合，适用于GNSS拒止及粉尘、烟雾、弱光等退化环境。<br>
◆ 面向地面与空中机器人等现场机器人场景，提供不依赖可见性和轮地接触的补充定位模态。<br>
在三个室内手持数据集上，总端点闭合误差相对磁惯性里程计降低45.7%至78.0%；弱光下视觉惯性里程计失效后仍保持跟踪，水平闭合误差0.332米，但垂直漂移仍是限制。<br>
结果表明磁惯性SLAM可作为视觉退化条件下机器人传感器套件的有力补充定位方案。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2605.09383">Safety-Critical LiDAR-Inertial Odometry with On-Manifold Deterministic Protection Level</a><p>本文针对现有机器人导航系统缺乏在线安全评估保护水平的问题，提出一种基于新型流形集员滤波器的安全关键激光雷达惯性里程计，能够提供确定性保护水平。<br>
◆ 采用未知但有界假设，推导出ICP算法中点云噪声与估计不确定性之间的简洁闭式关系。<br>
◆ 基于该关系设计流形椭球集员滤波器（OM-ESMF），并将其集成到LIO系统中。<br>
◆ 利用集员滤波器的性质，输出估计位置的可行集作为确定性保护水平，为机器人下游自主操作提供安全参考。<br>
◆ 实验结果表明，该系统能在多种环境中为不同机器人提供有效的确定性在线安全参考。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37602">RESPLE2: Inertial-Informed Recursive Non-Uniform Spline Estimation for Multi-Sensor Odometry with Global Refinement</a> · <a href="https://github.com/ASIG-X/RESPLE2">代码</a><p>本文针对多传感器里程计在剧烈运动下的状态估计问题，提出RESPLE2——基于非均匀B样条表示6自由度运动的递归多传感器状态估计框架。<br>
◆ 利用节点钳制边界性质，提出由惯性运动学直接驱动控制点精确预测的理论机制，并使节点布局自适应于运动与测量可用性。<br>
◆ 在迭代扩展卡尔曼滤波中仅用部分惯性测量完成预测，并通过重置步骤在节点扩展时保持轨迹一致性，更新步骤则以连续时间观测模型在原生时间戳融合LiDAR、相机、IMU与腿部运动学等异构传感器。<br>
◆ 提出轻量级全局优化模块，基于LiDAR-视觉线索构造回环约束，直接精化非均匀B样条控制点。<br>
◆ 在手持、履带、足式及空地混合平台等公开与自采数据集上（含极端加速度的高动态机动）验证，精度与鲁棒性达到或优于现有先进多传感器里程计系统，且保持实时运行。<br>
◆ 开源代码与实验数据集已发布。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2602.16870">Boreas Road Trip: A Multi-Sensor Autonomous Driving Dataset on Challenging Roads</a><p>本文针对现有自动驾驶数据集多集中于简单驾驶环境、算法易过拟合的问题，提出Boreas-RT多传感器数据集，将Boreas数据集扩展至多样且具挑战性的新路线，以统一评估多模态算法。<br>
◆ 数据集包含9条真实路线、60个序列，总里程643公里，每条路线多次采集以支持在相同环境下评估交通与天气变化的影响。<br>
◆ 采集平台集成5MP相机、360度Navtech多普勒旋转雷达、128线Velodyne激光雷达、Aeva FMCW多普勒激光雷达、IMU与轮速编码器，并提供厘米级GNSS-INS真值及精确内外参标定。<br>
◆ 提供公开开发工具包与在线排行榜，支持里程计和度量定位任务的统一评测。<br>
◆ 基准实验表明，许多先进里程计与定位算法在简单环境中过拟合，在Boreas-RT挑战性路线上性能显著下降，凸显了该数据集对多模态算法鲁棒性评估的价值。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.35363">Resilient Decentralized Radar-LiDAR-Inertial Odometry in Challenging Subterranean Environments</a><p>本文针对GPS拒止且受烟雾、粉尘或雾影响导致视觉退化的地下环境中定位难题，提出一种融合LiDAR、FMCW雷达与惯性传感的弹性去中心化LRIO框架。<br>
◆ 核心创新是自适应残差阈值机制（ART），可自主检测传感器随时间退化并选择性调整融合过程，减少不可靠测量影响。<br>
◆ 采用鲁棒容错最优信息滤波器（RETOIF）构建去中心化融合架构，以故障感知方式集成LiDAR-惯性与多路雷达-惯性里程计估计。<br>
◆ 该架构增强了对环境扰动和间歇性传感器故障的弹性，发挥雷达在颗粒遮挡下的鲁棒性与LiDAR高分辨率空间感知的互补优势。<br>
◆ 在无烟地下隧道实验中，RETOIF的定位RMSE为2.1733，优于传统集中式LRIO的2.9929，降低27.4%。<br>
◆ 实验还验证了框架在烟雾导致传感器退化条件下仍能维持位姿估计，展现其在地下自主导航与建图中的潜力。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2607.06464">Hilti-Trimble-Oxford Dataset: 360 Visual-Inertial Benchmark with Floor Plan Priors for SLAM and Localization</a><p>本文针对建筑工地自动进度监测的需求，发布了一个高质量的360度视觉惯性数据集，涵盖某建筑项目八个月间七个楼层的三十条视觉惯性序列，真实反映了光照变化、工人移动、快速运动和重复结构等实际挑战。<br>
◆ 数据集采用高精度的LiDAR-惯性SLAM系统作为地面真值，与360相机刚性连接，在施工环境中同时提供视觉惯性数据和激光真值轨迹，结合楼层平面先验信息，支持SLAM和楼层平面参考定位两类任务。<br>
◆ 论文还组织了公开研究挑战赛，吸引了62支队伍参与SLAM评估、22支队伍参与定位评估，并报告了全球顶尖系统的基准结果。<br>
◆ 挑战赛结果揭示了楼层平面参考定位在建筑环境中仍具较高难度，定位误差明显高于SLAM，凸显了该领域研究的必要性。<br>
该数据集和基准已公开，将为视觉SLAM、定位及建筑进度监测的持续研究提供重要支撑。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28701">Real-Time Ground Normal Vector Estimation for Spherical Mobile 3D Mapping using LiDAR-Inertial Odometry</a><p>论文针对球形移动三维测绘系统在快速旋转和地面覆盖受限条件下地面法向量估计困难的问题，提出两种基于RANSAC的估计方法。<br>
◆ 第一种是单扫描估计方法，采用法向量评分与多步验证策略。<br>
◆ 第二种是基于激光雷达惯性里程计（LIO）的估计方法，利用全局三维地图进行地面法向量估计。<br>
◆ 在多种真实数据集上与地面激光扫描仪真值对比评估，结果表明基于LIO的方法在精度和鲁棒性上显著优于单扫描方法。<br>
◆ 将地面法向量估计整合进运动模型后，位姿估计得到改善，可支持在挑战性和危险环境中的自主导航。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26550">Learning Wheel Motion Uncertainty for Degeneracy-Aware LiDAR-Inertial Odometry on Quadrupedal Wheel-Legged Robots</a> · <a href="https://weihairuo.github.io/wheel-motion-uncertainty/">代码</a><p>本文针对轮腿四足机器人在LiDAR几何约束退化时轮式运动学预测因打滑和失触而不可靠的问题，提出紧耦合LiDAR-惯性-运动学里程计框架，通过学习车轮运动不确定性实现退化感知的状态估计。<br>
◆ 方法上保留解析滚动预测，并利用本体感知历史学习逐轮、方向相关的过程协方差，使不确定性能够调节滚动预测的影响。<br>
◆ 估计器维护移动轮心状态，通过学习的不确定性经正运动学修正来约束滚动预测的权重。<br>
◆ 引入退化感知投影（DAP），在几何弱约束方向上抑制LiDAR约束，与不确定性学习机制互补。<br>
◆ 协方差网络（CovNet）通过可微分滤波器训练，使用仿真速度监督，并零微调部署到真实机器人。<br>
◆ 在室内数据集退化率最高的六个房间序列上，平均每序列位置RMSE较FAST-LIO2降低66.2%，较固定协方差变体降低31.0%；严重退化走廊中端点误差0.198 m，FAST-LIO2为7.531 m。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2605.17661">Mono-Hydra++: Real-Time Monocular Scene Graph Construction with Multi-Task Learning for 3D Indoor Mapping</a><p>本文针对资源受限机器人平台难以在无主动深度传感器条件下构建度量-语义地图与分层3D场景图的问题，提出实时单目RGB加IMU的Mono-Hydra++流水线。<br>
◆ 核心方法是将基于DINOv3的多任务模型M2H-MX（联合预测深度与语义）与深度特征视觉惯性里程计前端结合，并在VIO位姿图中引入稀疏预测深度约束。<br>
◆ 系统还采用动态区域语义掩码和位姿感知时序对齐，再送入Mono-Hydra后端进行体素融合，实现实时度量-语义建图与层次化场景图构建。<br>
◆ 在Go-SLAM ScanNet评估子集上，仅用单目RGB加IMU即比最强RGB-D基线平均轨迹误差低1.6%。<br>
◆ 在标定后的7-Scenes上，平均ATE比最强竞争标定基线改善29.8%。<br>
◆ 在真实ITC建筑部署中验证有效，并将M2H-MX-L感知模型以ONNX/TensorRT FP16部署于Jetson Orin NX 16GB，达到25.53 FPS的嵌入式实时可行性。</p></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2606.25699">SA-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Subspace-Aware Degeneracy Handling</a><p>◆提出SA-LIVO，面向LiDAR退化与视觉失效并存的LIVO场景，将方向选择性融合引入紧耦合LiDAR-惯性-视觉里程计。<br>
◆核心创新SAIF对联合LiDAR-视觉信息矩阵做特征分解，并在每个特征方向上用线性钳位软门控，削弱退化方向、完整保留可观方向。<br>
◆系统让视觉信息主要补偿LiDAR欠约束子空间，避免在LiDAR已充分约束方向重复注入信息或在退化时全状态分散补偿。<br>
◆LiDAR与视觉残差在共享线性化点的InEKF中联合优化，且视觉光度雅可比可预组装并跨迭代复用，显著降低计算开销。<br>
◆在29个序列和并发退化场景中，SA-LIVO达到强基线级精度并在对手发散时保持有界漂移，同时CPU实时运行且峰值内存降低3.6–6.3倍。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23595">F-LIVO: A Feature-Level Geometric Measurement Framework for LiDAR-Inertial-Visual Odometry</a><p>本文提出F-LIVO，一种基于滤波的LiDAR-惯性-视觉里程计框架，通过视觉点与LiDAR平面间的特征级点到面约束耦合视觉惯性子系统和激光惯性子系统。<br>
◆ 采用特征级点到面约束实现跨模态耦合，避免持续附着稠密光度块或外观属性所带来的存储、关联与更新开销。<br>
◆ 在视觉三角化较弱时，利用局部平面拟合和射线-平面相交从LiDAR地图恢复视觉特征深度，以保持跨模态耦合。<br>
◆ 在LiDAR更新中依据局部平面可靠性自适应缩放点到面残差协方差，减少病态表面上的过自信更新。<br>
该方法依赖稀疏几何特征而非持续维护的稠密光度地图属性，从而保持紧凑的地图表示。<br>
实验表明其在多个公开数据集上具有有竞争力且随序列变化的精度，在退化场景中保持连续估计和较低累计端到端漂移，并在评估资源配置下取得最低平均与峰值CPU占用、最低峰值RSS和最低RSS增长率。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22552">RTISSLAM-3D: Full 6-DoF SLAM With an In-Air 3D Imaging Sonar</a><p>RTISSLAM-3D提出了一种面向轮式机器人的全6自由度声纳SLAM系统，突破了现有声纳SLAM仅估计2D轨迹、丢弃仰角信息的平面假设，可在森林地面等崎岖倾斜地形中工作。<br>
◆ 利用空中3D成像声纳获取整个前半球信息，并结合IMU与轮式编码器实现6自由度定位与建图。<br>
◆ 在球面上采用CFAR检测将声纳图像稀疏化为3D检测点，为后续声学里程计、地点识别和回环验证提供统一数据基础。<br>
◆ 提出建模声纳波束形状的3D声学里程计，提升声纳观测下的三维运动估计能力。<br>
◆ 采用极坐标子图描述子进行地点识别，并通过3D配准验证回环，将声学里程计、回环与姿态因子融合进6自由度位姿图。<br>
在545米森林行驶实验中，以3D激光雷达SLAM为参考，回环将水平误差从1.74米降至0.28米，高度误差为0.12米，且94.6%的3D声纳地图位于激光雷达地图0.3米范围内。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2608.25955">Praxist: From Experimental Artifacts to Solution Lineages</a><p>本文提出Praxist系统，针对自主研发智能体在长周期任务中难以追溯改进原因、且成本高昂的结构性局限，设计了一种以&quot;解决方案谱系&quot;为核心的新架构。系统将可复现产物与评估结果转化为类型化的证据图，包含发现、车道式前沿与议程三类节点，使后续迭代能继承已验证机制、未解决主张与有效约束。核心创新是将局部产物构建与群体层面的证据合成解耦，从根本上避免长程任务反复重学相同经验。<br>
◆ 提出谱系中心（lineage-centered）的代际演化框架，将产物、评估与发现统一建模为可追溯的类型化证据图，突破传统系统将每次尝试视为独立事件的局限。<br>
◆ 设计局部产物构建与群体证据合成的两层分离机制，实现已验证机制、未解决主张与约束的可继承性。<br>
◆ 在MLE-bench 75项任务上以约十二分之一的成本（3054美元对38370美元）取得60枚奖牌（含49金），显著优于Claude Code基线的55枚（含34金）。<br>
◆ 在量化交易、激光惯视SLAM、托卡马克磁控、火箭着陆四个开放工程任务中均超越任务原生基线，且完整保留可审计的发现路径。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17762">Autonomous 3D Visual-Thermal Inspection for Utility-Scale Solar Farms</a><p>本文提出面向公用事业规模光伏电站面板下资产巡检的自动3D视觉-热系统Tricorder，弥补空中巡检对连接器、电缆、紧固件和结构件可见性不足的问题。<br>
◆ 将LiDAR-惯性SLAM与几何标定的RGB和热成像融合，为巡检建立统一的三维空间基准。<br>
◆ 利用机器学习进行目标检测与分割，并将检测资产关联到重建三维环境，实现多视角视觉与热观测的空间融合和定位。<br>
◆ 在真实电站数据上验证MC4连接器检测与连接状态识别、热异常识别，以及螺栓、螺母和扭矩管等结构件检测。<br>
◆ 展示从孤立图像巡检走向空间锚定自主巡检的路径，使缺陷可关联到具体资产及其三维位置。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2604.02706">ALIVE-LIO: Degeneracy-Aware Learning of Inertial Velocity for Enhancing ESKF-Based LiDAR-Inertial Odometry</a> · <a href="https://github.com/cocel-postech/alive-lio">代码</a><p>针对窄视场LiDAR在长走廊、单墙等退化环境中LIO性能下降的问题，提出ALIVE-LIO框架，将深度神经网络预测的机体速度策略性融入经典ESKF以补偿LiDAR可观测性损失。<br>
◆ 核心思路是将神经网络预测的机体坐标系速度选择性融合进ESKF，仅在检测到退化时启用该预测。<br>
◆ 该设计为退化方向提供有效状态更新，同时保留ESKF的概率结构与一致性，兼具学习式运动估计的优势。<br>
◆ 在公开退化数据集及自采数据上评估，ALIVE-LIO显著降低退化环境下的位姿漂移。<br>
◆ 在32个序列中的22个取得排名第一的结果，并开源了代码。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13838">Mapless, Stabilizing, and Anti-Stuck Flipper Control for Articulated Tracked Robots</a><p>本文针对铰接履带机器人无地图越障控制中地形图因里程计漂移而失真的问题，提出无地图的稳定抗卡死控制器SAS。<br>
◆ 方法核心是将车身横滚与俯仰的稳定项同脱困抗卡死项相结合，无需地形高程图。<br>
◆ 输入仅用IMU、摆臂关节角和短窗口内不累积的运动提示信号，避免里程计积分漂移。<br>
◆ 在四摆臂履带机器人上部署，仿真与真实障碍物上同手动遥操作及已有摆臂控制器进行大规模对比。<br>
◆ 仿真与实机中越障质量与最先进的基于地图控制器相当。<br>
◆ 在激光雷达不可见的高草中隐藏原木上，最好的地图控制器卡死，而SAS顺利通过。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13788">When LiDAR Fades, Radar Takes Over: LiDAR Reliability-Aware Adaptive Localization Under Airborne Obscurants</a><p>本文针对地下烟雾、粉尘等空气悬浮物导致激光雷达惯性里程计可靠性下降的问题，提出一种基于单类时序学习的激光雷达退化检测与可靠性感知自适应定位框架。<br>
◆ 构建包含空间、跨模态、几何/运动、强度及测量新鲜度等多类退化敏感线索的特征集，用于刻画激光雷达感知质量变化。<br>
◆ 采用仅基于正常工况训练的LSTM自编码器对滑动窗口内特征时序演化建模，无需标注退化数据即可检测偏离健康行为的异常。<br>
◆ 由退化检测结果生成激光雷达可靠性估计，据此在LIO与雷达惯性里程计RIO之间自适应切换，可靠时保留LIO、检测到退化时交由RIO接管定位。<br>
◆ 在GNSS拒止的地下隧道真实地面机器人数据上验证，涵盖正常与浓烟条件，实现退化检测、模态自适应切换及严重退化下持续定位输出。<br>
◆ 特征族消融实验表明，在浓烟场景下精简特征表示可提升退化感知定位性能，凸显单类传感器退化检测中特征简约性的重要性，代码将开源。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07278">Embedded Bare-Metal Radar-Inertial Odometry</a> · <a href="https://github.com/ntnu-arl/embedded_rio">代码</a><p>本文针对资源受限平台在感知退化环境下难以运行高算力视觉或激光雷达状态估计的问题，提出一种面向低算力平台的嵌入式雷达惯性里程计方法。<br>
◆ 利用FMCW雷达直接提供速度测量且对感知退化具有鲁棒性的特点，降低对计算资源的依赖。<br>
◆ 将全部传感器驱动、数据处理和辅助惯性导航集成在单核微控制器上运行，验证了计算效率。<br>
◆ 飞行实验表明平移APE为0.51至0.82米，RPE小于3%，并与未修改的PX4栈实现闭环飞行。<br>
◆ 固件和PCB设计已在GitHub开源，便于复现与推广。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2603.08433">FoMo: A Multi-Season Dataset for Robot Navigation in Forêt Montmorency</a><p>本文针对季节性环境变化对机器人导航定位与建图算法鲁棒性的挑战，发布了在北方森林中历时一年采集的多季节FoMo数据集，为里程计与SLAM方法提供系统评测基准。<br>
◆ 数据集覆盖超过64公里的六条多样轨迹，在全年12次部署中重复采集，包含路面与非路面环境及积雪超1米、植被遮挡传感器等显著季节变化。<br>
◆ 传感器配置丰富，包括旋转式与混合固态激光雷达、FMCW雷达、立体相机与广角单目相机、双IMU，并通过三个GNSS接收器与静态基站后处理获得真值。<br>
◆ 附带气象站每分钟测量、相机内参标定和车辆功耗等元数据，便于全面分析环境与平台因素对算法的影响。<br>
◆ 初步评测了激光惯性、雷达陀螺和视觉惯性三类定位建图方法，结果表明季节变化严重影响当前先进方法的重新定位能力。<br>
◆ 数据集与开发工具包已公开，为季节性鲁棒导航研究提供标准化平台。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05546">GR-LIO: A Local Ground-Aware LiDAR-Inertial Odometry System Using Body-to-Ground Height</a><p>本文针对现有LIO系统未充分利用局部地面几何约束的问题，提出一种基于滤波的局部地面感知LIO框架，将局部地面平面几何显式融入状态估计以提升定位精度与计算效率。<br>
◆ 创新性地用机器人朝向与体到地高度参数化局部地面平面，并在状态估计中连续传播该平面。<br>
◆ 基于体到地几何模型实现高效可靠的地面分割，并将地面点通过点到面几何约束融入滤波更新。<br>
◆ 引入平面运动更新，利用传播的局部地面平面作为额外几何约束，有效抑制垂直漂移并提升鲁棒性。<br>
◆ 设计针对初始未知体到地高度的高效初始化策略，并配合在线标定过程持续优化。<br>
◆ 在多个公开基准数据集和自采真实场景数据集上验证，定位精度和计算效率均持续优于代表性LIO方法。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05505">Robust 2D Traversability Mapping for Construction AMRs via Failure-Mode-Aware Fusion of LiDAR Geometry and Monocular Semantics</a><p>论文针对施工场地AMR导航中LiDAR几何 traversability 漏检湿泥积水等视觉危险平坦面、又将减速带和坡道误判为障碍的问题，提出一种在Jetson AGX Orin上实时运行的失效模式感知多模态可通行性融合管线，以LiDAR为主要几何安全估计，单目语义作为类别与置信度门控的选择性修正信号。<br>
◆ 方法要点：表示层保留平坦道路、地形、岩石地形等可通行类别并标记施工危险，通过将LiDAR投影到密集语义掩码、形态学修复稀疏性，再结合Patchwork++实现失效模式感知融合，修正互补的几何失效模式并生成局部代价地图。<br>
◆ 数据贡献：发布来自两台在用施工场地、自研AMR采集的多模态数据集，含四条闭环ROS 2序列（RGB、深度、LiDAR、IMU、GPS-RTK、里程计）及28类语义的506帧标注。<br>
◆ 创新点：以类别和置信度门控的语义作为选择性纠正信号而非同等融合，避免语义噪声破坏几何安全底线。<br>
◆ 实验表现：系统在嵌入式平台实现实时运行，可同时抑制湿泥积水漏检与减速带、坡道幻影障碍两类典型失效模式。</p></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2610.04551">NM-LIO: Multiple LiDAR-Inertial Odometry Addressing LiDAR Measurement Noise Discrepancy</a><p>本文针对多激光雷达惯性里程计中不同激光雷达测量噪声差异被现有方法忽视的问题，提出噪声感知的多激光雷达惯性里程计NM-LIO，通过建模和补偿噪声差异来提升定位精度。<br>
◆ 创新性地引入噪声模型，对每个激光雷达的测量噪声进行量化建模，而非假设各雷达噪声一致。<br>
◆ 基于测量噪声估计残差的不确定性，使测量模型能够显式捕捉不同激光雷达之间的噪声差异。<br>
◆ 在公开多激光雷达数据集上与现有先进方法进行对比评估，验证方法有效性。<br>
◆ 实验结果表明，该方法通过考虑噪声差异，能在多种环境下准确估计里程计，显著提升精度与可靠性。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36753">Degeneracy-Orthogonal Geometric Constraints for LiDAR SLAM</a><p>本文针对长隧道、管道等轴向均匀走廊中LiDAR SLAM沿特征薄弱行进方向的纵向漂移与结构退化问题，提出退化的正交几何约束方案。该方案不再仅依赖局部扫描匹配，而是利用横截面地标如管接头、结构环沿退化轴提供度量约束。<br>
◆ 提出结构对齐的横截面地标描述子DeCOD，通过相对于估计边界轮廓的带符号法向偏差参数化细微表面差异。<br>
◆ 在匹配中显式解决航向歧义，并通过畸变估计解耦一阶轮廓误差，提升近似相同剖面地标的区分与检索鲁棒性。<br>
◆ 将匹配地标构建为几何因子，在位姿图优化中约束横截面位置和走廊轴对齐，从而修正纵向漂移且不约束绕公共轴旋转。<br>
◆ 在公开基准和现场实验中，DeCOD优于标准3D描述子，并可跨不同里程计前端稳定轨迹、可靠抑制几何退化下的纵向漂移。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34702">MarsLab: A Martian Rover Simulator for Planetary Rover Autonomous Navigation</a> · <a href="https://kimhoyun-robotair.github.io/MarsLab/">代码</a><p>MarsLab 是面向火星车自主导航的开源、ROS2 原生模拟器，旨在弥补现有火星仿真资源在范围与接口上的差异。<br>
◆ 它融合 HiRISE 衍生地形与程序化地形，并支持岩石、陨石坑、太阳光照和大气尘埃等参数化配置。<br>
◆ 它在 NVIDIA Isaac Sim 中运行 Perseverance 级火星车，并通过标准 ROS2 话题发布 RGB、深度、RGB-D 点云、LiDAR、IMU、轮式里程计和 GT 位姿。<br>
◆ 它提供跨传感模态、尘埃水平、场景几何和路线长度的 SLAM 基准，以及重复火星基地穿越下光照与尘埃变化的 VPR 基准。<br>
◆ 借助可控场景变化和共享 GT 轨迹，可在同一模拟器中比较轨迹级估计与图像级地点识别。<br>
MarsLab 的核心价值是为火星车自主导航算法提供可复现、可扩展且贴近火星环境的仿真评测平台。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.29374">FMCW-LIO: A Doppler LiDAR-Inertial Odometry</a><p>传统LIO/SLAM主要依赖几何特征，而FMCW Doppler LiDAR能同时提供高分辨率点距离和瞬时点多普勒速度，为利用运动测量提供了新契机。<br>
本文提出FMCW-LIO，一种利用FMCW Doppler LiDAR内禀多普勒测量的鲁棒LIO。<br>
◆ 设计运动补偿方法，以正确利用多普勒速度并避免运动影响。<br>
◆ 引入多普勒辅助观测模型，在流形上进行状态估计。<br>
◆ 利用多普勒准则有效剔除动态点，从而获得更一致的几何观测。<br>
在结构退化等多样场景中实现准确状态估计与静态建图，实验表明其精度和鲁棒性优于其他算法。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30521">Aerial Manipulation in the Wild with Onboard Perception, Policy Learning, and Whole-Body Control</a><p>本文针对户外环境下的空中操作难题，提出了一套集成模仿学习、机载激光雷达惯性状态估计与全身模型预测控制的实机框架。<br>
◆ 方法上采用扩散策略从操作示范中学习，基于机载观测生成期望末端执行器运动指令。<br>
◆ 学习到的指令由全身MPC执行，联合协调飞行平台与机械臂以跟踪期望末端轨迹。<br>
◆ 状态估计采用机载激光雷达惯性里程计，摆脱了对外部动捕基础设施的依赖。<br>
◆ 在实体空中操作平台上完成了完整框架验证，成功执行了户外操作任务。<br>
◆ 实验表明示范驱动的操作策略可与机载状态估计及基于模型的全身控制有效结合，将空中操作拓展至受控室内环境之外。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26315">ArborSplat: Online Semantic Gaussian Splatting SLAM for Orchards</a><p>ArborSplat提出面向果园的在线语义3D高斯泼溅SLAM，解决树干、棚架、果实等细长结构语义转移不可靠的问题。<br>
◆ 以LiDAR里程计跟踪，并直接在高斯地图上优化语义，摆脱纯外观驱动的优化限制。<br>
◆ 利用每个关键帧立体点云拟合地平面，并用类别特定高度带约束语义优化。<br>
◆ 在线融合多视图证据为语义点云，同时拒绝与局部地面或单目深度不一致的标签。<br>
◆ 通过类别约束细化为欠代表结构保留高斯容量，在低预算下提升树类训练视图精度。<br>
在苹果和梨园休眠、开花、采收期，12条全程路线ATE均低于0.5米；301帧共享片段上mIoU优于SGS-SLAM和GS3LAM，训练视图高0.23至0.50、留出高0.15至0.36，速度快1.7至7.5倍，SemGauss-SLAM全部显存不足。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25900">You Should Be Properly Scoring Your Odometry</a><p>论文指出现有里程计评估用RMSE等点指标忽略协方差的问题，提出以严格适当评分规则连同不确定度一起评分的方法。<br>
◆ 严格适当评分规则同时评估估计值与协方差：无协方差时退化为点指标，有协方差时可诊断协方差不一致性。<br>
◆ 协方差编码估计器置信度并加权各方向误差，避免对高不确定方向的高误差过度惩罚。<br>
◆ 提出单边成对检验，无需真值即可暴露两个估计器中至少一个的过度自信。<br>
◆ 开源框架smfeval实现评分规则与检验，并用于地面LiDAR-惯性里程计平移分量的不确定度质量评估。<br>
◆ 在四个滤波器中均发现过度自信，最差案例报告厘米级确定度却对应公里级误差；溯源发现滤波器给LiDAR量测分配了超过其实际携带的新息信息。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25813">MOLA LiDAR-Inertial Odometry (MOLA-LIO) on the COMFORT Localization Benchmark</a><p>本文针对COMFORT定位基准（GrandTour数据集，Boxi载荷）中的实时定位问题，将MOLA-LO扩展为融合LiDAR、IMU及可选足式运动学里程计的多源里程计系统MOLA-LIO。<br>
◆ 在原有纯LiDAR里程计MOLA-LO基础上引入IMU数据流，构建LiDAR-惯性紧耦合系统以提升定位鲁棒性。<br>
◆ 支持可选接入足式运动学里程计，利用腿式机器人运动约束进一步增强状态估计。<br>
◆ 详细描述了系统架构与所消费的传感器数据流，并给出选取提交配置的本地实验协议。<br>
◆ 提供了支撑其“实时性”主张的实测测量数据，验证系统满足实时运行要求。<br>
◆ 作为IROS 2026 COMFORT定位基准的参赛报告，给出了可复现的配置选择流程与评估依据。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.13675">Does Online Gravity Estimation Matter? Revisiting a Silent Design Split in LiDAR-Inertial Odometry</a><p>本文针对LIO系统初始化后是否持续在线估计重力这一被忽视的设计分歧，在FAST-LIO2和LIO-SAM中对比四种重力-偏置状态配置并单独测试重力方向因子。<br>
◆ 在12个FAST-LIO2序列上，持续LiDAR校正下固定重力的垂直与3D位置误差平均配对变化90%置信区间均在±2%内，LIO-SAM的4个序列也无一致收益。<br>
◆ 多秒LiDAR中断（而非距离或视场缩减）会暴露固定重力的轨迹相关代价，历史匹配的23D到21D切换将可重复的3D误差上升定位在LiDAR更新恢复之后。<br>
◆ 5秒中断下，来自同一IMU预积分的方向因子在Hall05上提升精度，但在TUHH在线重力时使两项误差均变差。<br>
◆ 动态起始测试显示固定偏置在特定起始相位会失败，因此建议保持重力与加速度计偏置在线以增强鲁棒性，方向因子仅在验证目标工况下确有垂直与3D精度收益后使用。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.02306">Contact-Constrained Lower-Limb Joint-Offset Calibration for Humanoid Robots</a><p>论文针对人形机器人下肢关节编码器偏移标定依赖外部动捕或标靶的问题，提出仅利用机载关节编码器和骨盆IMU、在静态双足支撑下完成自包含标定的框架，通过最小化正向运动学中脚间变换随姿态变化的离散度求解12维偏移向量。<br>
◆ 方法上将双足固定时脚间变换应恒定作为约束，构建非线性最小二乘问题，并用Hessian特征结构分析揭示平行俯仰轴导致的旋转耦合及可观测性规律。<br>
◆ 针对A3的pitch-roll-yaw关节顺序，指出髋roll与髋yaw激励可降低髋pitch耦合，并用站立姿态膝先验锚定弱俯仰链分解。<br>
◆ 仿真与实机注入测试表明标定一致有效，留出记录上A3足高RMS残差从4.26降至2.20 mm，A2从8.03降至1.43 mm。<br>
◆ 独立LiDAR-惯性参考验证了俯仰耦合通道，去除注入俯仰偏移后腿式里程计垂直漂移向LiDAR轨迹回归。<br>
◆ 结论是少量静态双足站姿即可为充分激励方向提供接触一致修正，但弱俯仰链中个体偏移仍依赖先验。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.17198">TIO-Former: Ultra-Lightweight 6-Directional ToF-Inertial Odometry for Nano-UAVs via a Streaming Causal Transformer</a> · <a href="https://github.com/Ly041021/TIO-Former">代码</a><p>论文针对纳米无人机在严苛SWaP-C约束下难以用视觉、激光雷达或光流实现可靠自主导航的问题，提出无相机、无光流、无地图的TIO-Former测距-惯性里程计框架，仅用IMU和15克重的六个正交8×8 ToF阵列实现6自由度自运动估计。<br>
◆ 前端对连续距离网格做双边门控差分，并以IMU引导的交叉注意力按平台运动学动态路由方向特征，缓解无效回波与各向异性可观测性问题。<br>
◆ 提出流式因果Transformer，将未压缩局部KV缓存与压缩Chunk-FIFO记忆结合，使推理开销和内存占用不随飞行时长增长。<br>
◆ 真实飞行中开环位置误差较纳米无人机光流降低54.4%，较学习型惯性基线降低66.4%至89.1%。<br>
◆ 在多种环境和严重传感退化条件下验证了鲁棒性，并在RISC-V边缘伴飞计算机上实现P95延迟10.466毫秒、峰值常驻内存6.324 MiB（不足系统RAM的5%）。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19336">Dynamic-LIVO: A Dynamic-Aware LiDAR-Inertial-Visual Odometry System Using Spatio-Temporal Normals</a><p>Dynamic-LIVO提出一种动态感知的激光-惯性-视觉里程计系统，用于动态环境中的鲁棒状态估计与静态彩色建图。<br>
其核心是利用时空法线分析识别动态激光点，并将分类结果传播到激光惯性和视觉惯性更新，避免动态观测污染状态估计与建图。<br>
◆ 采用时空法线分析检测动态激光点，并将动态分类贯穿激光惯性及视觉惯性更新，实现多模态一致过滤。<br>
◆ 提出时间延迟的时空法线估计策略，延迟对约束不足点的分类，待更多观测后再评估，提高动态分类可靠性并保留静态点用于建图。<br>
◆ 在公开和自采多传感器配置数据集上验证，系统提升动态环境定位精度并生成更干净的静态彩色地图。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2410.05433">2Fast-2Lamaa: Large-Scale Lidar-Inertial Localization and Mapping with Continuous Distance Fields</a> · <a href="https://github.com/clegenti/2fast2lamaa">代码</a><p>本文提出2Fast-2Lamaa激光雷达惯性状态估计框架，用于里程计、建图与定位，解决大规模场景下几何一致性与实时性问题。<br>
◆ 创新性地采用基于优化的激光扫描去畸变方法，利用连续IMU预积分建模每个激光点时刻的位姿，仅用11个状态变量参数化100-200ms连续轨迹，实现无先验的运动畸变校正。<br>
◆ 通过最小化激光特征的点到线、点到面距离进行局部状态估计，直接提供扫描间里程计，并将去畸变扫描用于扫描到地图配准以保持长期几何一致性。<br>
◆ 地图表示采用高斯过程构建连续距离场，支持空间任意点的点到面距离查询，通过非线性最小二乘优化精化扫描位姿，并包含动态物体去除机制。<br>
◆ 在超过750公里公开及自采数据集上验证，里程计和定位误差分别低至0.22%和0.06米，达到先进水平，实时实现已开源。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12837">Parameter Sensitivity Analysis for Aerial LiDAR-Inertial Odometries in low-altitude flights</a><p>论文针对低空无人机LiDAR-惯性里程计调参困难且性能依赖场景、LiDAR和运动的问题，系统分析了FAST-LIO2与Cartographer的LIO模块的参数敏感性。研究在多种低空飞行数据集上通过穷举网格搜索获取参数组合与绝对轨迹误差，并用Pearson相关和随机森林排列重要性量化各参数影响。分析识别出影响性能的关键参数，提出简化调参流程与调参建议，使两算法在94%案例中达到网格搜索最优性能5厘米内的ATE。<br>
◆ 首次面向低空飞行空中LiDAR SLAM数据集，对EKF型FAST-LIO2和图优化型Cartographer的LIO模块进行系统参数敏感性对比分析。<br>
◆ 融合穷举网格搜索、Pearson相关与随机森林排列重要性，量化单参数及参数组合对ATE的影响并识别关键参数。<br>
◆ 提出可操作的简化调参流程与调参建议，在94%分析案例中取得与网格搜索最优值相差5厘米内的ATE。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07091">Human-Aware Target Tracking and Navigation: Fusing Kinematic State Estimation with Structural Map Constraints</a><p>本文针对动态环境中人员跟随机器人因遮挡导致目标跟踪丢失的问题，提出融合运动状态估计与结构地图约束的端到端自主导航系统。<br>
◆ 感知层采用深度学习视觉跟踪与二维激光雷达点云聚类的多模态融合，实现对标记人员的高保真跟踪。<br>
◆ 状态估计层将感知数据与轮式里程计和IMU融合，保证稳定定位。<br>
◆ 跟踪丢失时启用基于预定义拓扑地图的恢复框架，通过图搜索沿结构化步行通道传播目标最后已知轨迹，并遵循左侧通行约定。<br>
◆ 系统生成离散可行未来轨迹以推理目标可能的结构性转向（如直行或路口转弯），并将地图引导预测直接输入局部避障规划器，实现安全可预测的持续跟随直至视觉重获目标。<br>
◆ 真实密集多人环境实验表明，在长达7秒的主要遮挡事件中目标重获成功率达71.4%。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.05325">FIRE-LIVWO: Robust LiDAR-Inertial-Visual-Wheel Odometry via Failure-Immune mmWave Radar Enhancement</a><p>FIRE-LIVWO提出了一种基于迭代误差状态卡尔曼滤波的紧耦合多模态里程计框架，用于解决煤矿井下大尺度复杂环境中视觉信息缺失、激光点云特征退化以及长直自相似巷道导致的几何退化问题。该框架将4D毫米波雷达、激光雷达和视觉特征统一到VoxelMap中，并联合构建雷达-激光点面残差与稀疏视觉光度残差。在烟尘环境下，利用雷达强穿透性并引入逐点多普勒速度约束来保持状态可观测性；在几何退化巷道中，通过非完整约束和在线杆臂补偿紧耦合轮式里程计以减少漂移。<br>
◆设计基于几何与视觉可观测性分析的退化检测与自适应融合模型切换策略，能够在线量化可观测性并动态调整各模态权重。<br>
◆在真实煤矿实验中准确识别失效边界，实现极端条件下的可靠模态切换，平均定位误差达5.677米，优于现有基线。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03720">RoughSense: Lightweight Terrain-Induced Rover Vibration Prediction Using Point Clouds and IMU Feedback</a><p>该论文提出一种名为RoughSense的轻量级振动感知地形可通行性建图方法，面向地下等资源受限的太空环境，仅利用LiDAR点云与IMU数据即可实现实时振动预测。其核心贡献在于设计了一种结合几何估计与实测反馈的自适应校正机制，在SLAM生成的局部点云块上通过RANSAC估算初始振动代理，同时用IMU记录真实振动响应，并利用递推最小二乘在线修正几何与实测之间的偏差，使系统能随环境变化持续调整。整个方法无需高算力或额外传感器，适合星载低功耗平台。实验在月球模拟场地、户外场地和地下矿井中验证了其泛化性与实用性。<br>
◆ 创新点一：将RANSAC应用于局部点云块，直接从地形几何中提取轻量振动先验，避免复杂建模。<br>
◆ 创新点二：利用IMU反馈作为实时标签，通过递推最小二乘在线修正几何预测，实现感知与实测的自适应融合。<br>
◆ 创新点三：仅依赖LiDAR和IMU两种常见传感器，计算开销低，适用于通信受限的自主导航场景。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03561">TRaIL-Odom: Tightly Coupled Continuous Time Radar-IMU-LiDAR Odometry with Adaptive Doppler Weighting</a> · <a href="https://github.com/ChiyunNoh/TRaIL-Odom">代码</a><p>本文针对现有雷达-激光雷达融合里程计采用固定残差权重、忽视雷达多普勒信息随扫描和方向变化的问题，提出TRaIL-Odom紧耦合连续时间雷达-IMU-激光雷达里程计框架及两种退化感知多普勒重加权模块。<br>
◆ 创新性地设计逐点多普勒重加权模块，先由激光雷达几何识别弱平移方向，再依据各雷达多普勒约束与弱子空间的对齐程度调整其权重。<br>
◆ 提出扫描级雷达增益调度模块，利用激光雷达几何各向异性整体调节雷达贡献，在激光雷达可观测性差时增强雷达、可靠时抑制雷达。<br>
◆ 在13个序列上取得当前最优的整体性能，并在几何退化场景中优势明显。<br>
◆ 在三个退化序列的消融实验中，两种自适应加权模块结合使RMSE ATE和RTE相对固定权重基线分别降低86.0%和78.5%。<br>
◆ 代码与配套数据集已公开，便于复现与后续研究。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2503.04580">DogLegs: Robust Proprioceptive State Estimation for Legged Robots Using Multiple Leg-Mounted IMUs</a> · <a href="https://github.com/YibinWu/DogLegs">代码</a><p>本文针对外部感知传感器在极端环境中可能失效的问题，提出DogLegs系统，通过扩展卡尔曼滤波器融合机身IMU、关节编码器和多个腿部IMU，实现足式机器人本体状态估计。<br>
◆ 滤波器系统包含所有IMU坐标系的误差状态，统一建模多IMU融合问题。<br>
◆ 利用腿部IMU检测足端接触，为零速度更新提供依据，从而修正腿部IMU状态。<br>
◆ 通过腿部运动学计算机身IMU与腿部IMU之间的相对位置约束，用于更新机身状态并抑制各IMU误差漂移。<br>
◆ 野外实验表明，该方法在多种地形下的状态估计精度优于仅使用机身IMU和关节编码器的传统腿部里程计方法。<br>
◆ 作者公开了代码和数据集，便于研究社区复现与使用。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25427">SUPER ODOMETRY 2.0: Resilient Odometry via Hierarchical Adaptation</a><p>本文针对机器人在烟雾、沙尘、雪天和低光等严重感知退化环境下里程计易失效的问题，提出Super Odometry传感器融合框架，通过分层自适应机制提升鲁棒性。<br>
◆ 构建从低到高四层自适应结构，涵盖自适应特征选择、自适应状态方向选择、自适应引擎选择以及基于学习的惯性里程计。<br>
◆ 提出基于学习的惯性里程计，利用超过100小时异构机器人平台数据训练，能够捕获全面的运动动力学特征。<br>
◆ 将IMU提升到与相机、激光雷达同等重要的地位，在外感知传感器失效时提供可靠的备用方案。<br>
◆ 在200公里、800小时的实际运行中验证，覆盖空中、轮式和足式机器人队列及多种传感器配置与剧烈运动工况。<br>
◆ 在多种环境退化和激进运动场景下均表现出韧性，推动了全退化环境下机器人长期安全自主的发展。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.21433">The Setting of IMU Parameters in Kalman Filtering-based Information Fusion</a><p>本文针对传感器融合中IMU参数整定困难、静态标定噪声与偏置不稳定性难以适应复杂工况的问题，提出在卡尔曼滤波框架下基于Allan方差标定的IMU参数设置方法。<br>
◆ 利用功率谱密度与Allan方差之间的关系，构建连续时间滤波中的过程不确定性建模。<br>
◆ 将静态Allan方差标定结果转化为可适应动态工况的滤波参数，减少对经验调参的依赖。<br>
◆ 在INS/GNSS组合、激光雷达惯性里程计和视觉惯性里程计三类典型系统中验证了该参数设置流程的可行性与有效性。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2605.21150">EllipseLIO: Adaptive LiDAR Inertial Odometry with an Ellipsoid Representation</a> · <a href="https://github.com/v4rl-ucy/ellipselio">代码</a><p>本文针对现有LIO方法在异构环境与不同激光雷达传感器下需场景特定调参、难以保持鲁棒性的问题，提出实时LIO方法EllipseLIO，通过自适应于传感器能力与环境的扫描滤波和配准方法实现跨场景泛化。<br>
◆ 采用椭球表示（Ellipsoid Representation）构建自适应激光雷达扫描滤波与配准机制，无需针对特定场景人工调参。<br>
◆ 方法能够根据传感器能力和环境特征自动调整，适应异构激光雷达传感器与多样化环境。<br>
◆ 在五个涵盖多样且具挑战性场景的数据集上与当前最优LIO方法进行实验对比。<br>
◆ 实验表明EllipseLIO整体性能最佳，平均里程计误差比第二名方法低35%。<br>
◆ EllipseLIO是唯一在所有实验中均未出现发散的方法，并已开源。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2604.15052">CAVERS: Multimodal SLAM Data from a Natural Karstic Cave with Ground Truth Motion Capture</a> · <a href="https://github.com/spaceuma/cavers">代码</a><p>本文针对天然喀斯特洞穴中自主机器人感知与导航缺乏公开多模态数据集的问题，提出了在西班牙马拉加Cueva de la Victoria洞穴采集的CAVERS数据集。<br>
◆ 数据集覆盖两个结构迥异的洞穴房间，包含24条序列、约335 GB数据，填补了该环境公开数据的空白。<br>
◆ 传感器套件融合了RGB-D-I相机、近红外热像仪和VLP-16激光雷达，支持手持与轮式机器人两种采集模式，并在全黑与人工照明条件下运行。<br>
◆ 多数序列由洞穴内直接安装的Optitrack动捕系统提供毫米级精度、120 Hz的6-DoF真值位姿与速度，这是该数据集的关键创新。<br>
◆ 论文对七种先进SLAM与里程计算法（涵盖视觉、视觉惯性、热惯性、激光雷达管线）及三维重建管线进行了基准评测，验证了数据集可用性。<br>
◆ 数据与补充材料已公开，为洞穴环境下的多模态感知与导航研究提供了标准化评测平台。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.14996">HP2-SLAM: Adaptive Hybrid ICP for Robust and Efficient LiDAR SLAM</a><p>HP2-SLAM是一个面向LiDAR SLAM的极简而鲁棒的框架,旨在同时解决稳健性、精度和效率难以兼顾的核心难题。它针对传统几何方法在平面或重复场景中因标准ICP局限而性能下降的问题,提出了邻域大小自适应的混合ICP策略。<br>
◆ 提出平面感知的自适应阈值机制,根据局部几何结构和密度动态分类对应关系,实现在点对面和点对点残差之间的原则性平衡。<br>
◆ 无需特征工程、学习模块或数据集特定调参,即可在结构化与退化环境中保持稳定的位姿对齐。<br>
◆ 集成子图管理、回环检测和位姿图优化构成完整SLAM流水线,在公开数据集上一致超越强几何基线,同时在普通硬件上保持实时性能,证明精心设计的几何自适应策略能够兼顾泛化性、简洁性与效率。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10623">When Your State Estimator Has Lost The Plot: Detecting Estimator Failures Via Spectral Analysis</a><p>论文针对状态估计器在未建模扰动下失效却缺乏有效自省检测的问题，提出一种与传感器无关的自省方法，通过分析近期速度估计的频域功率分布来评估估计器健康状态。<br>
◆ 方法不依赖特定传感器模态，仅对估计器输出的速度信号做频域分析，计算信号功率、频谱带宽和熵等指标。<br>
◆ 在室外飞行数据上验证，涵盖视觉惯性、激光惯性、雷达惯性三种本质不同的里程计框架。<br>
◆ 实验发现健康与退化估计之间在频谱功率上存在一致差异，可检测出51%至58%的标注失效，精确率为60%至84%。<br>
◆ 结果表明简单的频域分析即可作为轻量级自省工具，补充现有鲁棒性技术，适用于真实机器人部署。<br>
◆ 该工作为状态估计器失效检测开辟了频域分析这一有前景的新方向。</p></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.05647">KILVO: Kinematic-Inertial-LiDAR-Visual Odometry with Robust Multimodal Adaptation for Humanoid Robots</a><p>本文提出KILVO，一种面向人形机器人的运动学-惯性-激光-视觉里程计系统。该方法将关节编码器、IMU、LiDAR和相机在异步-顺序混合误差状态迭代卡尔曼滤波(ESIKF)框架下进行紧耦合融合，其中惯性数据用于预测，腿部运动学信息以高频率异步处理以提供本体感受约束，而LiDAR和视觉则按顺序进行外感受更新。<br>
◆提出首个面向人形机器人的四模态紧耦合里程计算法，统一融合关节编码器、IMU、LiDAR与相机，适配平台特性。<br>
◆设计异步-顺序混合ESIKF架构，惯性高频预测、腿部运动学异步处理、LiDAR与视觉顺序外感受更新，兼顾效率与精度。<br>
◆具备多模态自适应能力，可针对单一或多传感器退化与失效进行鲁棒切换，无需额外硬件。<br>
◆开发紧凑的接触估计模块，与状态估计共享信息，无需额外传感器即可辅助里程计精度提升。<br>
在公开数据集与多平台、多步态的真实场景实验中，KILVO在精度、效率和输出频率方面均优于现有融合方法。</p></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2507.04004">Gaussian-LIC2: LiDAR-Inertial-Camera Gaussian Splatting SLAM</a> · <a href="https://xingxingzuo.github.io/gaussian_lic2">代码</a><p>本文提出首个面向真实感渲染的LiDAR-惯性-相机高斯泼溅SLAM系统，在连续时间轨迹优化框架内实现鲁棒位姿估计与增量式3D高斯地图构建，同时兼顾视觉质量、几何精度与实时性能。<br>
◆ 利用轻量级零样本深度模型融合RGB外观线索与稀疏LiDAR测量，生成稠密深度图，解决LiDAR未覆盖区域的欠重建问题，实现可靠的高斯初始化。<br>
◆ 采用稀疏但精确的LiDAR深度监督高斯地图优化，并设计CUDA加速策略提升优化效率。<br>
◆ 将高斯地图的光度约束紧耦合进连续时间因子图优化，显著提升LiDAR退化场景下的位姿估计鲁棒性。<br>
◆ 支持RGB图像与深度图的实时高质量新视角渲染，并扩展出视频帧插值和快速3D网格提取等下游应用。<br>
◆ 构建了包含真值位姿、深度图和外推轨迹的专用LiDAR-惯性-相机数据集，用于严格的非序列新视角合成评估，数据集与代码将公开。</p></td></tr>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2609.20321">Implementation of Tightly-Coupled SLAM Fusion of GPS, IMU, and LiDAR for Autonomous Vehicles</a><p>本文针对自动驾驶中单一传感器易失效的问题，提出一种紧耦合的GPS、IMU与LiDAR融合SLAM架构，以实现连续可靠的空间感知。<br>
◆ 采用分阶段开发方法，先建立2D基线验证硬件同步与坐标变换，再升级为基于FAST-LIO2的完整3D架构。<br>
◆ 使用迭代误差状态卡尔曼滤波器（IESKF）融合密集3D激光点与连续惯性数据，消除高速运动模糊。<br>
◆ 引入基于GTSAM的位姿图优化后端，执行多模态闭环检测以消除长期漂移。<br>
◆ 在仿真环境与实车部署中评估，结果表明紧耦合3D融合能有效克服各传感器盲区，生成高细节点云。<br>
◆ 为下游自动驾驶规划器提供所需的高精地图基础。</p></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22145">Flight-Ready LiDAR-Inertial Odometry for Embedded Drone Platforms</a><p>论文针对开源LIO系统重评测精度、轻飞控实时性问题，以代表性紧耦合IESKF实现为对象识别五项架构缺陷并做对应改造。<br>
◆ 识别五类缺陷：里程计输出绑定10 Hz雷达频率而非200 Hz IMU频率、缺少速度输出、执行瓶颈阻塞IMU处理、互斥锁竞争、同步竞态。<br>
◆ 提出IMU频率前向传播、机体坐标系速度直接发布、基于SLERP的平滑、双执行器隔离和显式同步保护等修改。<br>
◆ 里程计输出从约10 Hz提升至稳定200 Hz，每个IMU采样均提供完整Twist状态，并在雷达短暂丢失时保持连续性。<br>
◆ 在Livox Mid-360与Pixhawk 4 Mini自主无人机上以动捕真值验证，因底层估计器IESKF与ikd-Tree未改动，改进可直接用于FAST-LIO2衍生实现。</p></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.21986">Mag4D-SLAM Dataset: A Repeated-Traversal Multi-Modal 4D Geomagnetic Dataset for Localization and Mapping</a><p>Mag4D-SLAM是首个面向户外场景的大规模地磁SLAM数据集,填补了现有地磁数据集局限于小规模室内环境、缺乏多模态同步与高精度位姿真值的空白。该数据集包含14条序列、总里程超过18公里,同步采集了LiDAR、相机、IMU、三轴磁力计和GNSS数据,并提供SE(3)精度的6自由度真值位姿。论文通过在校园结构化路径上开展昼夜配对、正反向重复采集的实验设计,系统分析了地磁场的可重复性、无漂移全局航向估计能力以及位置区分性的磁特征三个核心性质。数据集旨在支持偏航漂移抑制、磁回环检测以及长期定位等研究方向,并探索地磁感知如何作为视觉与LiDAR的互补或退化环境下的替代线索。<br>
◆ 提出首个大规模户外地磁SLAM数据集Mag4D-SLAM,同步集成LiDAR、相机、IMU、磁力计和GNSS五种传感器并提供SE(3)真值。<br>
◆ 引入昼夜配对、正反向重复采集的实验协议,使地磁信号的时间稳定性与方向不变性可被定量评估。<br>
◆ 通过重复遍历实验验证地磁场的跨会话可重复性、无漂移全局航向估计及位置判别性磁签名三大特性。<br>
◆ 公开数据集以推动偏航漂移抑制、磁回环检测及GN拒止下长期定位等开放问题研究。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17699">SLAM in Low-Light Environments: Project Report</a><p>本文系统评估了RGB相机在低光照环境下进行SLAM的极限性能。研究团队选取了六种代表性SLAM系统,涵盖特征点法、直接法、滤波法与学习方法,在LaMARia五个不同难度与光照条件序列上进行基准测试,并结合绝对位姿误差、相对位姿误差和控制点召回率进行多维评估。<br>
◆首次对跨范式的六种主流SLAM系统在统一低光照基准下进行系统性对比,填补了现有研究在低光RGB-SLAM性能边界上的认知空白。<br>
◆揭示了惯性融合与全局优化是低光环境下稳定跟踪的两个必要条件,只有同时具备二者的Kimera-VIO才能完整跟踪所有序列。<br>
◆明确指出现有方法的不足之处:经典单目流程(ORB-SLAM3、DSO)与滤波法(OpenVINS)在低光下普遍失败或发散,即便能跟踪的DPVO和DPV-SLAM也产生约100米的绝对误差。<br>
◆为未来低光SLAM研究指明方向,即发展低光专用的学习前端或重新引入多模态互补传感,具有重要的实践指导意义。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13405">WNOJ-LIO: A White-Noise-on-Jerk Motion-Prior EKF for High-Dynamic LiDAR-IMU Fusion</a> · <a href="https://github.com/LvJohny/wnoj-ekf-lio.git">代码</a><p>WNOJ-LIO提出了一种基于白噪声加加速度(WNOJ)运动先验的扩展卡尔曼滤波框架,专门应对高动态驾驶中LiDAR-IMU融合面临的扫描内运动畸变与振动噪声耦合两大挑战。该方法在R^3×SO(3)上构建解耦的WNOJ先验用于状态预测,并将IMU重新定位为高频测量源而非状态传播驱动,利用后验状态历史完成点云去畸变与点面配准更新。仿真与实车实验表明,该方法在加速度、角速度去噪及定位精度上均优于FAST-LIO基线。<br>
◆ 提出解耦的WNOJ运动先验,实现封闭形式协方差传播,弥合了批处理高斯过程轨迹先验与递归滤波之间的理论差距。<br>
◆ 重新定义IMU为高频测量源而非状态传播驱动,从机制上阻断惯性噪声向去畸变点云和扫描配准结果的传播路径。<br>
◆ 在53至208 km/h的真实赛车数据上系统验证,覆盖宽幅振动场景,综合评估了加速度、角速度、速度、姿态与位置等关键状态量的估计性能。</p></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12265">DiffRadar: Differentiable Physics-Aware Radar SLAM with Gaussian Fields</a><p>DiffRadar提出了一种基于可微物理感知高斯场的实时雷达SLAM系统，旨在解决传统雷达扫描匹配中离散化破坏几何连续性、导致位姿估计不稳定的问题。该方法将场景表示为各向异性高斯基元，通过可微雷达前向模型在距离-方位和多普勒-方位空间渲染观测，从而可直接从雷达信号联合优化机器人位姿与场景结构。<br>
◆ 将雷达观测建模为可微物理感知高斯场，替代传统离散扫描匹配，保持几何连续性<br>
◆ 采用各向异性高斯基元，通过可微前向模型在距离-方位和多普勒-方位空间渲染雷达信号<br>
◆ 实现从雷达信号直接联合优化机器人位姿与场景结构，突破传统几何配准的局限<br>
◆ 在商用FMCW雷达硬件上实现70 FPS实时运行<br>
实验在Radarize基准及针对走廊退化、运动模式切换、动态杂波、长时回环等失效模式的压力测试套件上进行，结果显示轨迹误差显著降低，地图一致性提升超过一倍，尤其在特征稀疏的走廊场景下优势明显。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09947">A Numerically-Robust ROS 2 Port of iG-LIO: Diagnosing and Fixing Toolchain-Induced Failures in Incremental GICP LiDAR-Inertial Odometry</a> · <a href="https://github.com/Forestry-Robotics-UC/ig_lio/tree/ros2-jazzy">代码</a><p>论文解决了iG-LIO从ROS 1移植到ROS 2 Jazzy后出现的数值发散问题，通过保持估计数学不变、逐项诊断工具链差异并修复实现缺陷来完成稳健移植。<br>
◆ 定位到两类非算法根因：QoS不匹配导致IMU样本被静默丢弃与乱序，以及oneTBB与Eigen组合下并行归约累加器未初始化引发NaN。<br>
◆ 修复Ouster点字段解析以保证新版本点云去畸变正确，并新增Velodyne Velarray M1600支持。<br>
◆ 提供编译期开关控制的Livox CustomMsg路径和无驱动依赖的标准PointCloud2路径（如Mid-360），并通过YAML暴露运行时配置。<br>
◆ 在Ouster OS0 Rev7、OS1 Rev7和Livox MID-360上完成验证，开源代码已发布。<br>
◆ 贡献定位为可引用的移植参考而非对原算法的新主张。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04879">WinTA-GIL: Windowed Trajectory Alignment for GNSS-IMU-LiDAR Heading Refinement in Intermittent Signal Environments</a><p>针对多源融合定位中航向估计因缺乏重力约束和弱可观测性而易受累积漂移与观测噪声影响的问题，本文提出WinTA-GIL框架，通过时间窗口优化策略融合GNSS、IMU与LiDAR信息实现航向动态精化。<br>
◆ 突破传统方法仅限于启动阶段单次初始对准的局限，利用LiDAR惯性里程计的高精度局部轨迹与滤波后的GNSS观测进行配准，将航向估计转化为可重复的轨迹一致性优化问题。<br>
◆ 引入基于状态判别的自适应重估计机制，在必要时触发航向校正，有效抑制复杂环境下累积的惯性漂移。<br>
◆ 在开源和自采数据集上的大量实验表明，WinTA-GIL在估计精度和系统鲁棒性上均显著优于现有先进方法。</p></td></tr>
<tr><td>2026.07.05</td><td><a href="https://arxiv.org/pdf/2607.04127">Real-Time LiDAR Gaussian Splatting SLAM</a><p>本文提出了一种基于激光雷达的实时高斯泼溅SLAM框架，通过紧耦合快速G-ICP配准与球面光栅化稠密建图，实现大规模场景下的实时三维重建。该方法利用激光雷达的几何特性而非外观信息，复用跟踪阶段估计的局部协方差来初始化具有距离感知尺度的高斯，并推导表面法向量以支持几何感知的地图优化。<br>
◆ 提出跟踪-建图紧耦合的LiDAR高斯泼溅SLAM框架，结合G-ICP配准与球面光栅化建图，纯在线运行且速度超过20 FPS。<br>
◆ 复用跟踪估计的局部协方差初始化高斯，采用距离感知尺度并推导法向量，实现几何感知的地图优化。<br>
◆ 引入协方差衍生的几何分数度量局部复杂度，在平面区域进行剪枝、在结构丰富区域选择性加密。<br>
◆ 构建高斯与LiDAR置信度反馈机制，将优化后的地图信息回传以增强跟踪的鲁棒性。<br>
该方法在Newer College数据集上取得86.78%的F-score，验证了其在精度、稳定性与可扩展性方面的优势。</p></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2604.14421">BIEVR-LIO: Robust LiDAR-Inertial Odometry through Bump-Image-Enhanced Voxel Maps</a><p>本文针对稀疏几何环境下激光雷达惯性里程计精度下降甚至发散的问题，提出BIEVR-LIO，通过体素化有向高度图像表征表面并挖掘细微几何变化来提升鲁棒性。<br>
◆ 提出高分辨率地图表示，将表面存储为逐体素有向高度图像，可直接用于配准而无需计算中间几何基元，同时支持高效地图更新。<br>
◆ 提出地图引导的点采样策略，将配准聚焦于几何信息丰富的区域，在信息匮乏环境中提升鲁棒性并降低计算开销。<br>
◆ 在多种传感器、平台和环境下的实验表明，该方法在约束良好场景达到最先进性能，在基线方法发散的挑战性场景中取得显著改进。<br>
◆ 验证了所捕获的细粒度几何可用于机器人运动所需的高程建图等下游任务。</p></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2602.17393">Contact-Anchored Proprioceptive Odometry for Legged and Wheel-Legged Robots</a><p>本文针对无相机和激光雷达的足式机器人里程计易受IMU漂移与关节速度噪声影响的问题，提出仅用IMU和电机测量的纯本体感知状态估计方法，统一适用于四足与轮足机器人。<br>
◆ 核心思想是将每个可靠接触视为运动学锚点，基于关节力矩估计足端力旋量来选取支撑接触，并用落脚记录提供间歇性世界坐标系约束以抑制长期漂移。<br>
◆ 为避免长距离行进中的高度漂移，引入轻量级高度聚类与时间衰减校正，将新记录的落脚高度吸附到已观测支撑平面。<br>
◆ 针对轮足平台，将接触记录按有效车轮滚动位移传播，并加入小腿运动补偿与坡度感知滚动方向。<br>
◆ 为缓解编码器量化导致的足端速度观测噪声，保留基于逆运动学的容积卡尔曼滤波作为可选速度增强模块。<br>
◆ 通过多接触几何一致性生成软航向先验来抑制偏航漂移，而非硬重置姿态，并在四个四足平台上完成实验评估。</p></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29259">PL-LIT: A LiDAR-Inertial-Thermal SLAM Using Point-Line Features and Thermographic Mapping</a><p>◆ 提出PL-LIT通用LiDAR-惯性-热成像SLAM框架，可同时适配可见光与热红外相机，提升恶劣光照、雾等条件下的定位鲁棒性。<br>
◆ 通过在线光度标定缓解热相机AGC和低对比度带来的亮度不一致问题。<br>
◆ 引入深度网络提取点线特征，使热图像跟踪更稳定、可重复。<br>
◆ 在ESIKF中构建紧耦合LiDAR-惯性-热成像状态估计，并设计可靠的线特征几何约束。<br>
◆ 构建概率热强度体素地图，支持实时热异常检测与安全巡检。<br>
◆ 实验证明其在可见光环境具备通用性，在长距离热红外数据集上达到先进性能。</p></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.28951">Cross-Session 3D LiDAR and Camera Fusion for Robust Localization of Unmanned Aerial Vehicles in GPS-Denied Environments</a><p>本文针对GPS拒止环境下无人机定位难题，提出Cross-Fusion方法，融合3D LiDAR与单目相机实现实时定位。<br>
◆ 核心创新是跨会话融合策略，整合多个代理在常规基线勘测中采集的视觉与几何信息，提升定位一致性和地图完整性。<br>
◆ 系统采用LiDAR里程计进行运动跟踪，并通过单个RGB相机的图像特征匹配来纠正漂移、提高精度。<br>
◆ 与视觉惯性系统不同，该方法保持简单传感器配置，避免了立体相机或全局快门配置的复杂性。<br>
◆ 实验结果表明，Cross-Fusion的定位精度可与GPS方法相当，并在特征稀疏的挑战性环境中可靠运行。</p></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2511.13216">GaRLILEO: Gravity-aligned Radar-Leg-Inertial Enhanced Odometry</a> · <a href="https://garlileo.github.io/GaRLILEO">代码</a><p>针对足式机器人传统里程计在楼梯、斜坡等复杂地形中因接触冲击和俯仰横滚估计不准导致垂直漂移，且现有视觉/激光方法在稀疏或重复场景易退化的问题，本文提出GaRLILEO——一种重力对齐的连续时间雷达-腿部-惯性里程计框架。<br>
◆ 利用SoC雷达多普勒与腿部运动学信息构建连续时间自速度样条，将速度与IMU解耦，实现无缝传感器融合并抑制里程计畸变。<br>
◆ 提出新颖的软S2约束重力因子，在不依赖激光雷达或相机的情况下可靠估计重力向量，提升垂直位姿精度。<br>
◆ 在自采集的多样室内外真实数据集上评估，在楼梯和斜坡的垂直里程计估计中达到当前最优精度。<br>
◆ 开源数据集与算法以促进足式机器人里程计与SLAM研究。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27811">LXD-SLAM: LiDAR+X Dense SLAM with $\sum_{i=0}^{5}C_5^i$ Configurable Sensor Combinations</a> · <a href="https://github.com/peterWon/LXD-SLAM">代码</a><p>◆ LXD-SLAM提出以3D LiDAR为核心的高度模块化密集SLAM框架，可即插即用融合相机、IMU、轮速计和GNSS，支持最多32种传感器组合。<br>
◆ 方法采用统一的迭代误差状态卡尔曼滤波，并通过自适应分层预测融合不同传感器观测，提升数学一致性与鲁棒性。<br>
◆ 在更新阶段同时最小化点到网格距离和视觉重投影误差，实现几何与视觉信息的紧耦合优化。<br>
◆ 论文用连续多层高斯过程子网格建模环境，支持高效射线到网格深度恢复，并生成高质量实时密集网格。<br>
◆ 为保证全局一致性，提出基于GP子网格的ESC描述子和双向PnP优化，在混合位姿图中实现稳健多模态回环检测。<br>
◆ 实验表明，LXD-SLAM在多种配置下达到或超过专用里程计方法，并能在真实场景中输出全局一致的高保真地图。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2603.06205">KISS-IMU: Self-supervised Inertial Odometry with Motion-balanced Learning and Uncertainty-aware Inference</a> · <a href="https://sparolab.github.io/research/kiss_imu">代码</a><p>本文针对惯性里程计深度网络训练严重依赖真值数据、难以扩展和泛化的问题，提出自监督框架KISS-IMU，利用简单的LiDAR ICP配准与位姿图优化作为监督信号，无需真值标注。<br>
◆ 提出以轻量LiDAR监督替代真值监督的自监督范式，仅训练IMU网络，不引入额外可学习模块或多模态联合学习，降低对标注数据的依赖。<br>
◆ 设计运动感知的平衡训练策略（motion-aware balanced training），通过平衡不同运动模式的样本分布提升IMU网络在多样运动下的稳定性。<br>
◆ 提出不确定性驱动的自适应加权推理机制（uncertainty-aware adaptive weighting），在推理阶段动态调整权重以增强鲁棒性。<br>
◆ 在多种真实平台（包括四足机器人）和多样运动模式场景下开展实验，验证框架在无真值监督条件下的鲁棒性与泛化能力。</p></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.27509">Structured-Li-GS: Structured 3D Gaussians Splatting with LiDAR Incorporation and Spatial Constraints</a><p>◆提出Structured-Li-GS，一个融合LiDAR-惯性-视觉SLAM的轻量级3D Gaussian Splatting框架，实现尺度准确的高质量三维重建。<br>
◆利用精确、稠密、带颜色的点云进行训练，并用子采样点云锚定Gaussian primitives，从源头减少所需高斯数量。<br>
◆根据局部表面几何初始化高斯椭球参数，使模型更符合真实结构并提升重建效率。<br>
◆设计包含光度、平坦化、偏移、深度和法线约束的综合损失，在无需Gaussian densification的情况下保持高保真重建。<br>
◆构建硬件同步的LiDAR-相机手持扫描设备，并在公开与自建真实数据集上验证其优于现有方法且模型规模更小。</p></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.25393">Large-Scale Tunnel Air-Ground Collaboration With FLISP: Fast LiDAR-IMU Synchronized Path Planner</a> · <a href="https://github.com/ArchibaldGuo/FLISP.git">代码</a><p>◆ FLISP提出一种面向水电隧道巡检的无地图UGV-UAV协同路径规划框架，避免了传统建图、栅格化和采样规划带来的计算开销与不稳定性。<br>
◆ 其核心创新是用车载单套LiDAR-IMU同时驱动地面车和无人机的同步路径生成，降低系统复杂度并减少状态估计漂移影响。<br>
◆ 针对不同平台，FLISP为UGV设计增强萤火虫算法实现避障，为UAV设计动态迭代优化器生成可飞行轨迹。<br>
◆ 论文还提出分层轨迹细化策略，在不依赖全局地图的情况下保证运动学可行性与协同一致性。<br>
◆ 在1.2 km真实运行隧道中，FLISP实现100%成功率和约7 ms延迟，相比栅格法快7倍、相比采样法快约三个数量级，展示了在退化线性基础设施巡检中的可扩展性。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.26010">FAR-LIO: Enabling High-Speed Autonomy through Fast, Accurate, and Robust LiDAR-Inertial Odometry</a> · <a href="https://github.com/TUMFTM/FAR-LIO">代码</a><p>FAR-LIO针对高速自动驾驶赛车在动态运动与传感器噪声下里程计延迟高、鲁棒性不足的问题，提出一种CUDA加速的激光雷达惯性里程计框架。<br>
◆ 提出基于CUDA的体素哈希表，实现并行化最近邻搜索与高效地图更新。<br>
◆ 采用稀疏感知的广义迭代最近点算法，结合自适应阈值与自适应密度体素哈希表，在保持精度的同时降低延迟。<br>
◆ 以扩展卡尔曼滤波为后端，通过上采样与延迟补偿策略融合激光雷达里程计与高频IMU数据，输出平滑鲁棒的位姿估计。<br>
◆ 在四种传感器配置、公开数据集及两辆最高时速250公里的自动驾驶赛车上验证，位置误差平均降低6.9%，运行时间降低38.4%。<br>
◆ 单一参数集即可适用多种场景，体现计算效率与广泛适用性，代码已开源。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.22051">GeoFlow-SLAM++: A Robust Multi-Camera Visual-Inertial SLAM System with Relocalization</a><p>◆提出GeoFlow-SLAM++，将原GeoFlow-SLAM从单RGB-D扩展为标定多相机视觉惯性SLAM，并采用统一的以机体为中心的紧耦合状态表示。<br>
◆系统在同一多相机框架下支持可互换的ORB前端与基于SuperPoint/LightGlue的神经网络特征前端，增强了外观变化场景下的鲁棒性。<br>
◆统一整合跟踪、建图与重定位，结合多相机重投影约束、IMU预积分、跨视角地点识别和光流/NN特征双流跟踪。<br>
◆引入可选的跨视角一致伪深度约束，使仅RGB输入也能获得额外几何信息辅助定位。<br>
◆在EuRoC、OpenLORIS、TUM、Hilti及自采多相机数据集上的实验表明，该方法在鲁棒性、定位精度和跨会话重定位方面均具有竞争力，手持数据上达到接近LiDAR的表现。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.19190">FAST-LIVGO: A Degeneracy-Robust LiDAR-Inertial-Visual-GNSS Fusion Odometry</a><p>◆ FAST-LIVGO提出一种基于误差状态迭代卡尔曼滤波的紧耦合LiDAR-惯性-视觉-GNSS融合里程计，面向长距离、大尺度和动态环境中的稳健定位建图。<br>
◆ 其在线时空对齐模块引入动态时间规整，提升多传感器在高速和强动态条件下的同步与融合可靠性。<br>
◆ 方法设计了基于多普勒频移和固定锚点时间差分载波相位的GNSS观测模型，在不增广历史状态的情况下提供毫米级相对约束。<br>
◆ 针对几何退化或纹理缺失场景，提出退化感知的双模式外点剔除策略，可在LIVO先验引导和GNSS辅助恢复之间自适应切换。<br>
◆ 在M3DGR和20 m/s固定翼无人机数据集上的实验表明，该系统显著降低累计漂移和地图重影，精度与鲁棒性优于现有方法。</p></td></tr>
<tr><td>2026.06.19</td><td><a href="https://arxiv.org/pdf/2606.21223">Ultra-Fusion: A Resilient Tightly-Coupled Multi-Sensor Fusion SLAM Framework under Sensor Degradation and Spatiotemporal Perturbation for Intelligent Transportation Systems</a><p>◆提出Ultra-Fusion，一个面向智能交通场景的紧耦合多传感器SLAM框架，旨在应对光照差、LiDAR退化、轮滑、GNSS中断等传感器失效问题。<br>
◆设计统一滑动窗口估计器，将异步传感器数据按时间戳排序并转化为可选因子，统一支持WIO、VIO、LIO、LVIO及轮速/GNSS增强。<br>
◆引入可观测性感知初始化机制，可根据场景条件自适应选择更可靠的启动模式，提升系统冷启动鲁棒性。<br>
◆提出因子级可靠性调度，对退化测量进行门控或降权，减少异常传感器对定位结果的破坏。<br>
◆实现在线LiDAR-IMU时空标定，可在运行中修正时间偏移和旋转外参，并通过多数据集与60余种开源SLAM对比验证了跨平台、长时高速和退化场景下的竞争性精度与可用性。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.19929">Motor Angular Speed Preintegration for Multirotor UAV State Estimation</a><p>论文针对无人机IMU受螺旋桨振动干扰导致状态估计精度下降的问题，提出基于电机转速加速度预积分的新型状态估计方法。<br>
◆ 创新性地利用电机转速推导加速度并进行预积分，证明其可独立用于状态传播且精度优于IMU。<br>
◆ 提出由预积分电机转速构成的因子，可直接嵌入因子图优化框架。<br>
◆ 将该因子与LiDAR测量结合，形成并开源了MAS-LO算法用于精确状态估计。<br>
◆ 与LIO-SAM对比，位置精度提升28%，速度精度提升65%，测量延迟降低14%。<br>
◆ 对错误参数值具有高鲁棒性。</p></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2606.19067">Sensor Configuration Matters: A Systematic Evaluation of Multimodal SLAM on Quadruped Robots</a><p>◆论文针对四足机器人腿式运动带来的冲击、振动和快速旋转问题，系统研究了不同传感器硬件配置对多模态SLAM性能的影响。<br>
◆作者基于ANYmal D四足机器人采集的GrandTour数据集，对视觉、视觉惯性和LiDAR-视觉-惯性SLAM方法进行了统一评测。<br>
◆研究定量比较了相机模态、快门类型和不同等级IMU在定位精度、鲁棒性和计算资源消耗上的权衡。<br>
◆实验发现，双目配置整体优于单目和RGB-D，全局快门相比卷帘快门能显著减少运动导致的跟踪失败。<br>
◆一个重要结论是，在剧烈腿式运动下，常规惯性融合反而可能削弱以视觉为主的SLAM系统性能，为四足机器人传感器载荷设计提供了实用指南。</p></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2512.14428">Odyssey: An Automotive Lidar-Inertial Odometry Dataset with GNSS-denied situations</a><p>本文针对现有车载激光雷达惯性里程计数据集在GNSS拒止环境下因累积漂移而难以长时间评估的问题，提出了Odyssey数据集，采用导航级环形激光陀螺RTK/INS系统提供高精度真值。<br>
◆ 真值由导航级RLG-based RTK/INS生成，偏差稳定性比现有车载数据集优一到四个数量级。<br>
◆ 包含36个序列，覆盖多样环境，支持全面稳健的评估。<br>
◆ 提供长时间GNSS拒止环境数据，包括隧道及此前车载基准中未见的地下停车场。<br>
◆ RLG系统可在常用系统漂移过大的场景中实现精确评估。<br>
◆ 通过三重轨迹重复和精确大地坐标集成外部地图数据，还支持位置识别任务。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2412.05873">AC-LIO: Towards Asymptotic Compensation for Distortion in LiDAR-Inertial Odometry via Selective Intra-Frame Smoothing</a><p>本文针对现有LIO方法因IMU先验轨迹与真实轨迹存在偏差而残留运动畸变、导致点云配准陷入局部最优和长期大尺度定位漂移的问题，提出了一种带选择性帧内平滑的LIO框架AC-LIO。<br>
◆ 核心思想是在收敛准则引导下渐近反向传播当前更新项，从而补偿残余运动畸变。<br>
◆ 该机制以极小的计算增量提升了离散状态LIO系统的精度，并保持了帧与几何环境的一致性。<br>
◆ 框架引入选择性帧内平滑策略，仅对关键帧内状态进行平滑优化以控制计算开销。<br>
◆ 实验表明AC-LIO相比现有最优方法平均RMSE降低约30.4%，显著提升了长期大尺度定位与建图精度。</p></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2503.22926">SR-LIO++: LiDAR-Inertial Odometry and Quantized Mapping with Caching-Aware Sweep Reconstruction</a><p>本文针对3D LiDAR采集频率低、资源受限平台上高频LIO实时性差的问题，提出SR-LIO++系统，通过扫描重建与缓存感知机制实现输入频率两倍的高频输出。<br>
◆ 采用已提出的扫描重建方法生成高频重建扫描，将LiDAR扫描频率提升一倍，实现相对输入频率加倍的输出能力。<br>
◆ 提出对最近分段中间结果（表面参数）的缓存机制，最小化相邻重建扫描中公共段的冗余处理，使处理时间与重建扫描频率解耦，不再呈传统线性依赖。<br>
◆ 提出基于索引表映射的量化地图点管理，将全局3D点存储从64位双精度转为8位字符表示，显著降低内存占用。<br>
◆ 将最近邻搜索中计算密集的欧氏距离计算从64位双精度转为16位短整型和32位整型格式，降低计算开销。<br>
◆ 在三个计算平台和四个公开数据集上的实验表明，系统保持最先进精度的同时大幅提升效率，并在Raspberry Pi 4B上成功实现20 Hz状态输出。</p></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03340">Autonomous Navigation System for Library Service Robot Based on Unitree Go2 Edu</a><p>本文基于Unitree Go2 Edu四足机器人，提出了一套适用于图书馆场景的ROS 2自主导航系统。系统集成了4D激光雷达、深度相机和IMU，利用RTAB-Map实现视觉与激光融合SLAM，结合AMCL和EKF定位，并通过Nav2栈实现路径规划与局部避障。<br>
◆针对图书馆真实部署中的地面过渡、临时杂物和部分受阻通道等移动不连续性问题进行优化，克服了低底盘轮式平台的局限。<br>
◆将四足机器人引入图书馆狭窄通道与动态人群环境，并通过多传感器融合方案提升了复杂场景下的导航鲁棒性。<br>
◆在真实图书馆中验证了系统的卓越性能，静态、低动态和高动态场景下导航成功率分别达100%、96%和88%，建图平均度量误差仅3.7厘米。</p></td></tr>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00576">Dynamic Resilient Spatio-Semantic Memory with Hybrid Localization for Mobile Manipulation</a><p>本文提出了DREAM框架，一种无需预建图的在线移动操作框架，解决了动态室内环境中场景信息易过期或不对齐的问题。<br>
◆构建基于多传感器融合SLAM的在线时空语义体素记忆，实现几何一致与语义可查的场景表征。<br>
◆提出位姿图感知的冗余感知记忆修剪方法，在位姿修正后动态更新历史观测，并保持长时序记忆的计算有界。<br>
◆设计结合语言条件3D检索、开放词汇检测及多模态大模型语义验证的混合目标定位与重获机制。<br>
实验表明，该框架将长时序任务成功率提升至55%-70%，并维持了极低的内存占用与更新延迟。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2604.15864">Environment-Adaptive Solid-State LiDAR-Inertial Odometry</a><p>本文针对固态激光雷达惯性SLAM在极端环境中因严重几何退化和观测不可靠导致优化病态与地图不一致的问题，提出一种环境自适应固态激光雷达惯性里程计方法。<br>
◆ 核心创新是融合局部法向量约束与退化感知地图维护机制，以提升定位精度。<br>
◆ 引入局部法向量约束增强状态估计稳定性，有效抑制退化场景中的定位漂移。<br>
◆ 设计退化引导的地图更新策略，提高地图精度并改善后续估计中的定位性能。<br>
◆ 实验表明该方法在极端和感知退化环境中具有更优的建图精度与鲁棒性，平均RMSE较基线方法最多降低12.8%。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2510.20480">Degradation-Aware Cooperative Multi-Modal GNSS-Denied Localization Leveraging LiDAR-Based Robot Detections</a><p>本文针对GNSS拒止环境下单机器人携带多传感器导致尺寸重量功耗过大、多机器人分布式传感器融合面临异步多模态数据难题，提出一种基于因子图的自适应多模态多机器人协同定位方法，以松耦合方式融合来自不同机器人的异步视觉惯性里程计、激光雷达惯性里程计及三维机器人间检测数据。<br>
◆ 提出基于插值的因子，实现异步多模态测量数据的融合，解决独立运动平台数据不同步问题。<br>
◆ 利用近似扫描匹配Hessian评估LIO退化程度，并依据连续VIO输出间的Wasserstein距离对里程计数据按比例加权，实现退化感知的自适应融合。<br>
◆ 提供理论分析，研究不同条件下（主要在传感器退化情形下）的协同定位问题。<br>
◆ 在由无人地面车辆与多架无人机构成的异构团队真实数据上广泛评估，结果表明方法在多种传感器退化情形下显著提升定位精度。</p></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25051">A Decentralized LiDAR-SLAM System with Certifiably Optimal Pose Graph Optimization</a><p>本文提出首个集成可证明最优位姿图优化后端的去中心化多机器人LiDAR-SLAM系统，旨在解决现有方法在大规模或退化环境中全局一致性差的难题。<br>
◆首次将可证明最优的PGO后端集成于去中心化LiDAR-SLAM中，克服了传统局部搜索易陷入次优解和长期不一致的缺陷。<br>
◆创新性地采用黎曼块坐标下降算法，确保了全局一致的轨迹估计。<br>
◆系统无需依赖精确的初始猜测即可实现优化，显著增强了在复杂场景下的鲁棒性。<br>
实验表明，该系统轨迹均方根误差相比现有最先进的DiSCo-SLAM大幅降低了48.9%。</p></td></tr>
<tr><td>2026.05.23</td><td><a href="https://arxiv.org/pdf/2605.24495">Elevator-LIO: Robust LiDAR-Inertial Odometry for Multi-Floor Navigation under Elevator-Induced Non-Inertial Motion</a> · <a href="https://xiaofan4122.github.io/Elevator_LIO_Page/">代码</a><p>本文针对机器人在电梯非惯性运动下跨楼层定位难题，提出Elevator-LIO激光惯性里程计框架，通过解耦机器人相对电梯运动与电梯自身运动实现连续稳定状态估计。<br>
◆ 创新提出解耦状态估计模型，将机器人相对运动与电梯运动分别建模，并嵌入模式依赖的迭代误差状态卡尔曼滤波框架，普通环境退化为常规LIO，电梯环境可传播与约束更新电梯相关状态。<br>
◆ 设计电梯模式管理器，利用激光测距统计与估计状态检测进出电梯事件，并在电梯停止时引入事件触发的零速与零加速度更新以抑制垂直漂移累积。<br>
◆ 采用自适应体素降采样策略，在环境尺度剧烈变化时保持有效点数量稳定。<br>
◆ 在20个真实序列共79次电梯乘坐中验证，所有序列保持连续定位精度，17个序列终端高度误差低于1厘米，现有代表性系统表现不佳。<br>
◆ 在Hilti 2022/2023数据集上保持标准室内场景的竞争力。</p></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.18047">FUSE: A Framework for Unified State Estimation in Vehicular and Robotic SLAM Systems</a><p>本文提出了一种名为FUSE的统一状态估计框架，旨在解决传统紧耦合SLAM中各模块高度绑定导致难以独立修改设计的问题。<br>
◆提出FUSE框架，通过观测摄取、传播、更新和状态查询接口，将时间处理、局部几何关联、估计器公式与地图更新策略彻底解耦。<br>
◆开发LiDAR-IMU实例，在统一接口边界下实现了高频惯性传播、LiDAR几何更新、残差筛选与退化感知校正的协同运作。<br>
◆在混合频率感知和方向退化场景中，有效正则化弱可观方向的更新，增强了系统的鲁棒性。<br>
实验表明，在418米闭环走廊序列中，该实例相比最优基线Faster-LIO实现了7.9%的相对误差降低。<br>
这证明了FUSE为组织状态估计设计提供了有效框架，并能提升实际SLAM系统的估计精度。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.20484">Enhancing Graph-Based SLAM in GNSS-Denied environments by leveraging leg odometry</a><p>本文针对足式机器人在拒止GNSS环境中LiDAR易产生高程漂移的问题，提出了一种基于因子图架构的SLAM增强方法。<br>
◆在LIO-SAM框架中引入了由本体感受腿部里程计驱动的并行运动学通道。<br>
◆通过带有选择性噪声模型的恒等相对位姿约束，将腿部运动学通道与主LiDAR-惯性通道有效耦合。<br>
◆将步态控制中已计算的本体感受数据作为SLAM的轻量级垂直锚点，无需额外计算负担。<br>
在四足平台超过1公里的户外测试中，该方法将高程漂移从30多米大幅降至30厘米以内。<br>
在基线方法完全失效的几何稀疏场景下，本方法依然能成功收敛并实现鲁棒定位。</p></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2501.09203">3D Modeling and Automated Measurement of Concrete Cracks via Segment Anything Refinement and Visual Inertial LiDAR Fusion</a><p>本文针对混凝土裂缝检测中现有方法场景适应性差、图像方法鲁棒性不足及难以处理曲面复杂几何等问题，提出融合计算机视觉与多模态SLAM的二维检测、三维重建与自动测量框架。<br>
◆ 在DeepLabv3+基座上引入SAM基础模型进行针对性细化，构建泛化能力强的裂缝分割方法，生成精确二维裂缝掩码。<br>
◆ 联合LiDAR点云、图像数据与分割掩码，融合图像SLAM与LiDAR-SLAM，形成多帧多模态融合框架，输出致密彩色点云并保留三维真实尺度下的裂缝语义。<br>
◆ 在三维致密点云空间中自动直接测量裂缝几何属性，突破传统二维图像测量局限，适用于曲面和复杂三维几何构件。<br>
◆ 多类混凝土结构实验结果表明，该方法在有效性、精度和鲁棒性方面均有显著提升，具备实际工程应用优势。</p></td></tr>
<tr><td>2026.05.17</td><td><a href="https://arxiv.org/pdf/2605.17264">Stretch-ICP: A Continuous-Trajectory Registration and Deskewing Algorithm in Scenarios of Aggressive Motions</a><p>针对复杂环境中机器人剧烈运动导致传感器测量受损和状态估计退化的问题，本文提出了提升SLAM算法鲁棒性的方法。<br>
◆提出TIGS数据集，包含激光雷达与IMU滚落山坡的记录，其最高角速度达同类数据集四倍且已公开。<br>
◆提出饱和感知角速度估计算法SAAVE，在陀螺仪测量饱和时仍能准确估计角速度，将估计误差降低83.4%。<br>
◆提出新型配准与去畸变算法Stretch-ICP，能在剧烈运动下重建更平滑的六自由度连续轨迹。<br>
该算法将扫描边界处的线速度和角速度误差分别大幅降低了95.2%和94.8%。<br>
综合来看，本文显著提升了剧烈运动场景下激光雷达惯性状态估计的鲁棒性与一致性。</p></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.15074">SOCC-ICP: Semantics-Assisted Odometry based on Occupancy Grids and ICP</a><p>论文针对传统LiDAR里程计地图表示与下游语义占据栅格不一致的问题，提出SOCC-ICP框架，在同一语义占据栅格表示中联合完成建图与扫描配准。<br>
◆ 每个地图体素编码几何与语义统计信息，依据局部平面性自适应选择点到点或点到面ICP。<br>
◆ 利用基于光线投射的自由空间更新，在占据栅格中自然滤除动态物体。<br>
◆ 在多种场景下性能与当前先进LiDAR里程计相当，在几何退化环境中仍保持鲁棒，即使无语义线索。<br>
◆ 引入语义标签参与建图、降采样和对应点加权，可进一步提升精度。<br>
◆ 统一里程计与语义占据栅格建图，消除冗余地图结构，直接为下游机器人应用提供可用地图。</p></td></tr>
<tr><td>2026.05.07</td><td><a href="https://arxiv.org/pdf/2605.05014">CARD: A Multi-Modal Automotive Dataset for Dense 3D Reconstruction in Challenging Road Topography</a><p>论文针对现有驾驶数据集多采集于平坦铺装路面、且仅提供稀疏LiDAR深度真值而难以评估精细几何的问题，提出多模态数据集CARD，提供覆盖减速带、坑洼、不规则路面及越野路段的准稠密3D真值。<br>
◆ 传感器配置包括同步全局快门立体相机、前后LiDAR、LiDAR惯性里程计6-DoF位姿、逐轮运动轨迹与完整标定。<br>
◆ 多LiDAR融合每帧产出约50万有效深度像素，约为KITTI Depth Completion的6.5倍、其他公开驾驶数据集的平均10倍。<br>
◆ 数据集覆盖德国与意大利约110公里、4.7小时连续序列，并标注面向路面地形异常的目标2D边界框。<br>
◆ 建立了路面不规则性的标准化评测协议，并对当前最优深度估计模型进行基准测试，提供强基线。<br>
◆ 数据集已公开托管于Hugging Face，支持几何重建与感知任务的统一评测。</p></td></tr>
<tr><td>2026.05.07</td><td><a href="https://arxiv.org/pdf/2503.02107">Balancing Act: Trading Off Odometry and Map Registration for Efficient Lidar Localization</a><p>论文针对激光雷达定位中精度与计算效率难以兼顾的问题，提出将轻量级里程计估计器融入拓扑度量定位流程，并通过控制定位更新频率来优化效率。<br>
◆ 方法一：集成无对应关系的多普勒-惯性估计器和低成本轮式里程计-陀螺仪方法，与SOTA的ICP基线进行对比，揭示多普勒和OG更新更快更轻量、ICP精度更高但计算负载更大的权衡关系。<br>
◆ 方法二：通过控制定位更新频率并在间隔间利用里程计估计，证明任意所提方法均可在保持精度的同时优化计算效率。<br>
◆ 实验在超过100公里的真实道路驾驶数据上评估，覆盖不同道路环境。<br>
◆ 通过改变定位间隔，ICP、多普勒和OG方法的计算量分别降低27%、80%和91%，同时保持SOTA精度。</p></td></tr>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.12942">RMGS-SLAM: Real-time Multi-sensor Gaussian Splatting SLAM</a><p>本文针对大规模真实场景下3DGS SLAM难以兼顾低延迟位姿估计、连续高斯重建与长期全局一致性的问题，提出紧耦合LiDAR-惯性-视觉的实时3DGS SLAM框架。<br>
◆ 系统将状态估计与3D高斯基元初始化同全局高斯优化并行执行，实现连续稠密建图。<br>
◆ 提出级联初始化策略，融合前馈预测与基于体素主成分分析的几何先验，提升高斯初始化质量并加速优化收敛。<br>
◆ 直接在优化后的全局高斯地图上通过基于高斯的GICP配准估计回环约束，并结合位姿图优化增强全局一致性。<br>
◆ 采集了硬件同步LiDAR-相机-IMU且含真值轨迹的大规模回环户外序列用于真实评估。<br>
◆ 在公开数据集与自采数据集上的实验表明，该方法在实时效率、定位精度和渲染质量上均达到先进水平。</p></td></tr>
<tr><td>2026.04.16</td><td><a href="https://arxiv.org/pdf/2509.06593">A Robust Approach for LiDAR-Inertial Odometry Without Sensor-Specific Modeling</a><p>本文针对LiDAR惯性里程计依赖传感器特定建模、难以跨传感器类型和场景部署的问题，提出一种无需传感器特定建模的鲁棒LiDAR惯性里程计系统。<br>
◆ 方法上不采用传统的卡尔曼滤波迭代融合或因子图预积分加特征提取流程，而是仅用简化运动模型进行IMU积分，并直接以scan-to-map方式配准LiDAR扫描。<br>
◆ 基于该策略对LiDAR配准施加了一种新的正则化，从而提升整体里程计性能。<br>
◆ 在覆盖多种常用机器人传感器和平台的大量数据集上进行了实验，所有场景均使用完全相同的配置。<br>
◆ 实验表明该方法在固态LiDAR车载城市场景和旋转式LiDAR手持非结构化环境等情况下均保持鲁棒性。<br>
◆ 实现已开源，便于社区在此基础上进一步研究和集成到导航系统中。</p></td></tr>
<tr><td>2026.04.15</td><td><a href="https://arxiv.org/pdf/2604.13492">RadarSplat-RIO: Indoor Radar-Inertial Odometry with Gaussian Splatting-Based Radar Bundle Adjustment</a><p>本文针对雷达SLAM过度依赖帧间里程计导致漂移的问题，提出首个基于高斯泼溅的雷达光束法平差框架RadarSplat-RIO，联合优化雷达位姿与场景几何。<br>
◆ 利用高斯泼溅构建稠密且可微的场景表示，使雷达数据可用于多帧联合优化。<br>
◆ 使用完整的距离-方位-多普勒数据联合优化雷达传感器位姿与场景几何，首次将多帧光束法平差引入雷达领域。<br>
◆ 与现有雷达惯性里程计前端集成，显著降低位姿漂移并提升鲁棒性。<br>
◆ 在多个室内场景中，相比先前雷达惯性里程计，平均绝对平移误差降低90%，旋转误差降低80%。</p></td></tr>
<tr><td>2026.04.12</td><td><a href="https://arxiv.org/pdf/2604.10598">AWARE: Adaptive Whole-body Active Rotating Control for Enhanced LiDAR-Inertial Odometry under Human-in-the-Loop Interaction</a><p>本文针对人在回路无人机操作中窄视场LiDAR在几何退化场景下LIO可观测性不足导致漂移的问题，提出仿生全身主动偏航框架AWARE，利用无人机自身旋转敏捷性扩展有效感知范围。<br>
◆ 核心是可微模型预测控制嵌入强化学习闭环，先在全偏航空间内识别信息增益最大的观测方向。<br>
◆ 轻量级RL智能体根据环境上下文在线调整MPC代价权重，自适应平衡估计精度与飞行稳定性。<br>
◆ 安全飞行走廊机制将操作员导航意图与自主偏航优化解耦，保障人在回路协作控制的安全高效。<br>
◆ 通过多种仿真和真实环境实验验证，提升了退化场景下LIO的可观测性与状态估计鲁棒性。</p></td></tr>
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.09478">Incremental Semantics-Aided Meshing from LiDAR-Inertial Odometry and RGB Direct Label Transfer</a><p>本文针对大型复杂室内环境中LiDAR惯性扫描点云稀疏、几何漂移和固定融合参数导致网格出现空洞、过平滑与伪表面等问题，提出了一种模块化的增量式RGB+LiDAR语义辅助高质量网格重建流水线。<br>
◆ 方法核心是基于扫描帧的直接标签迁移：用视觉基础模型对每帧RGB图像打标签，再将标签增量投影并融合到LiDAR惯性里程计地图上。<br>
◆ 提出增量式语义感知TSDF融合步骤，通过marching cubes生成最终网格，帧级融合策略在保留LiDAR几何保真度的同时利用视觉语义消解重建边界处的几何歧义。<br>
◆ 实验表明语义引导能提升几何重建质量，在Oxford Spires数据集上进行几何指标定量评估，在NTU VIRAL数据集上做定性分析。<br>
◆ 所提方法在几何网格质量上优于ImMesh和Voxblox等先进几何基线，验证了语义辅助融合对几何网格质量的增益。<br>
◆ 生成的带语义标签网格可用于重建USD资产，为从室内LiDAR扫描到XR与数字建模提供了路径。</p></td></tr>
<tr><td>2026.04.08</td><td><a href="https://arxiv.org/pdf/2604.07151">An RTK-SLAM Dataset for Absolute Accuracy Evaluation in GNSS-Degraded Environments</a> · <a href="https://rtk-slam-dataset.github.io/">代码</a><p>本文针对RTK-SLAM绝对精度评估中标准ATE指标经SE(3)对齐会掩盖全局漂移的问题，提出一个地理参考数据集与评估方法。<br>
◆ 核心创新是RTK接收机仅作为系统输入，真值由全站仪独立建立，避免GNSS参与真值，这一分离在现有数据集中缺失。<br>
◆ 数据集用手持RTK-SLAM设备采集两个场景，并公开数据、标定文件与评估脚本。<br>
◆ 评估了LiDAR-惯性、视觉-惯性、LiDAR-视觉-惯性RTK-SLAM及单独RTK，同时报告直接全局精度与SE(3)对齐相对精度以揭示差距。<br>
◆ 结果显示SE(3)对齐最多可低估绝对定位误差76%。<br>
◆ RTK-SLAM在开阔天空达厘米级绝对精度，室内保持分米级，而单独RTK室内退化至数十米。</p></td></tr>
<tr><td>2026.04.04</td><td><a href="https://arxiv.org/pdf/2604.03747">CT-VoxelMap: Efficient Continuous-Time LiDAR-Inertial Odometry with Probabilistic Adaptive Voxel Mapping</a><p>本文针对移动机器人在快速运动或崎岖地形中连续时间LiDAR-惯性里程计的精度与鲁棒性问题，提出CT-VoxelMap方法，以B样条连续时间表示为框架进行多传感器融合定位。<br>
◆ 创新性地将控制点增量在矩阵李群上表示为待估变量，利用B样条累积形式推导出更紧凑的公式，使解析雅可比更简单且无需额外边界条件处理。<br>
◆ 利用IMU前向传播信息在线估计样条与真实轨迹的拟合误差，并引入基于混合特征的体素地图管理策略以提升系统精度与鲁棒性。<br>
◆ 提出重估计策略，显著提高系统计算效率与鲁棒性。<br>
◆ 在多个 challenging 公开数据集上评估，多数序列上表现优于现有方法，并通过消融实验分析了各模块对位姿估计系统的影响。</p></td></tr>
<tr><td>2026.03.29</td><td><a href="https://arxiv.org/pdf/2509.15673">Omni-LIVO: Robust RGB-Colored Multi-Camera Visual-Inertial-LiDAR Odometry via Photometric Migration and ESIKF Fusion</a><p>Omni-LIVO针对现有LIVO系统多依赖单相机、难以充分利用LiDAR深度信息进行光度对齐与场景着色的局限，提出一种紧耦合多相机LIVO系统，通过多视角观测充分挖掘LiDAR几何信息。<br>
◆ 提出跨视角直接对齐策略，在非重叠视图间维持光度一致性，突破单相机视场限制。<br>
◆ 扩展ESIKF滤波框架，引入多视角更新与自适应协方差，实现多相机与LiDAR-惯性的紧耦合融合。<br>
◆ 在公开基准与自建数据集上验证，精度与鲁棒性优于现有LIVO、LIO及视觉惯性SLAM基线方法。<br>
◆ 系统支持大范围环境的RGB着色与几何利用，代码与数据集将在论文发表后公开。</p></td></tr>
<tr><td>2026.03.25</td><td><a href="https://arxiv.org/pdf/2603.20150">HortiMulti: A Multi-Sensor Dataset for Localisation and Mapping in Horticultural Polytunnels</a><p>本文针对园艺塑料大棚环境缺乏代表性真实数据集的问题，提出了HortiMulti——一个在商业草莓和覆盆子大棚中跨整个生长季采集的多模态跨季节数据集。<br>
◆ 传感器套件包含两台3D LiDAR、四台RGB相机、IMU、GNSS和轮式里程计，并发布时间同步的原始测量、标定文件和参考轨迹。<br>
◆ 数据覆盖密、疏及无标记三种真值轨迹，由全站仪测量、AprilTag基准标记和LiDAR惯性里程计组合生成，支持受控与真实条件下的评估。<br>
◆ 数据集捕捉了显著的季节外观变化、动态枝叶、塑料棚膜镜面反射、严重感知混淆和GNSS不可靠等真实挑战。<br>
◆ 提供了视觉、LiDAR和多传感器SLAM的基线基准，实验结果表明当前最先进方法仍不足以支撑大棚环境的可靠部署。<br>
◆ 该数据集为园艺环境机器人感知系统的开发与测试提供了一站式资源。</p></td></tr>
<tr><td>2026.03.25</td><td><a href="https://arxiv.org/pdf/2404.09622">DIDLM: A SLAM Dataset for Difficult Scenarios Featuring Infrared, Depth Cameras, LIDAR, 4D Radar, and Others under Adverse Weather, Low Light Conditions, and Rough Roads</a> · <a href="https://github.com/GongWeiSheng/DIDLM">代码</a><p>本文针对恶劣天气、低光照和颠簸路面下SLAM缺乏综合多传感器数据集的问题，构建了涵盖降雪、降雨、夜间、减速带和崎岖地形的DIDLM数据集。<br>
◆ 数据集首次同时引入4D毫米波雷达、红外相机和深度相机等极端条件传感器，并与3D LiDAR、RGB相机、GPS和IMU联合采集。<br>
◆ 覆盖结构化与半结构化地形，支持自动驾驶与地面机器人应用，并提供可靠的GPS/INS真值数据。<br>
◆ 数据集总里程18.5 km、时长69分钟、规模约660 GB，包含多种挑战性场景。<br>
◆ 基于RGB、红外、深度、LiDAR和4D毫米波雷达数据对多种SLAM算法进行了评估，验证了数据集的可用性。<br>
◆ 为复杂极端条件下的SLAM研究提供了宝贵资源，数据集已开源。</p></td></tr>
<tr><td>2026.03.24</td><td><a href="https://arxiv.org/pdf/2603.16228">PA-LVIO: Real-Time LiDAR-Visual-Inertial Odometry and Mapping with Pose-Only Bundle Adjustment</a> · <a href="https://github.com/i2Nav-WHU/PA-LVIO">代码</a><p>本文针对智能交通系统实时导航与建图需求，提出PA-LVIO，一种基于仅位姿光束法平差的激光-视觉-惯性里程计与建图框架，旨在兼顾高精度与实时性。<br>
◆ 提出面向激光与视觉测量的仅位姿光束法平差框架，高效精确地推导多帧间可靠的帧间约束。<br>
◆ 引入无边缘化、帧到地图的激光测量模型，有效消除里程计漂移。<br>
◆ 采用以IMU为中心的在线时空标定，实现逐像素的激光-相机对齐。<br>
◆ 在轮式机器人、无人机和手持设备采集的28个序列、总里程超50公里的公开与私有数据集上验证，里程计精度与建图质量优于或可比于现有先进方法。<br>
◆ 可在桌面PC与机载ARM计算机上实时运行，且代码与数据集已开源。</p></td></tr>
<tr><td>2026.03.20</td><td><a href="https://arxiv.org/pdf/2603.19958">Radar-Inertial Odometry with Online Spatio-Temporal Calibration via Continuous-Time IMU Modeling</a><p>本文针对现有雷达惯性里程计多假设外参已知、依赖运动激励且忽略时间错位的问题，提出一种基于连续时间IMU建模的因子图优化框架，实现空间与时间联合在线标定。<br>
◆ 采用均匀三次B样条对惯性测量进行连续时间建模，精确刻画加速度与角速度的异步特性。<br>
◆ 在因子图优化中联合估计时间偏移与外参标定参数，无需扫描匹配、目标跟踪或环境特定假设。<br>
◆ 连续时间表示使时间偏移与外参能够可靠收敛，提升了对异步雷达-IMU测量的适应性。<br>
◆ 方法不依赖充分的运动激励，适用于低光、雾天、无特征及恶劣天气等挑战性场景。<br>
◆ 实验表明该框架在多种条件下实现稳定的在线时空标定与鲁棒里程计估计。</p></td></tr>
<tr><td>2026.03.19</td><td><a href="https://arxiv.org/pdf/2603.18589">Benchmarking Visual Feature Representations for LiDAR-Inertial-Visual Odometry Under Challenging Conditions</a><p>本文针对低光照、过曝、光照变化和高视差等视觉挑战环境下传统视觉里程计性能退化的问题，提出在FAST-LIVO2框架上融合直接光度法与描述子特征匹配的混合方法。<br>
◆ 方法核心是将直接光度法与基于描述子的特征匹配相结合，构建混合视觉前端以提升LIVO在挑战场景下的鲁棒性。<br>
◆ 提出四组描述子匹配配置进行基准测试：ORB配合汉明距离、SuperPoint配合SuperGlue、SuperPoint配合LightGlue、XFeat配合互最近邻。<br>
◆ 从精度、计算开销和特征跟踪稳定性三个维度对上述配置进行定量评测，比较不同视觉描述子的适应性与适用性。<br>
◆ 实验表明混合方法整体优于传统稀疏直接法，后者在光照变化引起光度不一致的区域常无法收敛，而混合方法在相同条件下仍保持鲁棒性能。<br>
◆ 采用学习型描述子的混合方案能够在挑战环境下实现稳健可靠的视觉状态估计。</p></td></tr>
<tr><td>2026.03.17</td><td><a href="https://arxiv.org/pdf/2603.16118">SE(3)-LIO: Smooth IMU Propagation With Jointly Distributed Poses on SE(3) Manifold for Accurate and Robust LiDAR-Inertial Odometry</a> · <a href="https://se3-lio.github.io/">代码</a><p>本文针对现有IMU传播方法在运动预测中割裂旋转与平移、在运动补偿中忽略预测位姿相关性的问题，提出在SE(3)流形上联合表示与传播位姿的SE(3)-LIO激光惯性里程计。<br>
◆ 将6自由度位姿统一在SE(3)流形上表示和传播，使平移传播正确计入旋转变化的影响，改进了运动预测精度。<br>
◆ 精确刻画预测位姿间的相关性，据此表征相对变换的不确定性，并将其纳入运动补偿时的测量噪声，实现不确定性感知的运动补偿UAMC。<br>
◆ 将所提出的IMU传播与UAMC集成于SE(3)-LIO框架，并在多个数据集上验证了方法的有效性与鲁棒性。</p></td></tr>
<tr><td>2026.03.16</td><td><a href="https://arxiv.org/pdf/2603.14940">Intelligent Control of Differential Drive Robots Subject to Unmodeled Dynamics with EKF-based State Estimation</a><p>本文针对动态不确定环境下差分驱动机器人存在未建模动力学与传感器退化的问题，提出一种将Lyapunov非线性控制器、自适应神经网络与基于EKF的多传感器融合相结合的统一控制与状态估计框架。<br>
◆ 利用神经网络通用逼近能力实时建模未知非线性动力学，并通过在线自适应方案更新RBF网络权重。<br>
◆ 将学习到的动力学嵌入反馈线性化控制律，基于Lyapunov稳定性分析给出闭环稳定与轨迹跟踪渐近收敛的理论保证。<br>
◆ 采用EKF融合IMU与单目相机、2D激光雷达及轮式编码器里程计，实现漂移、打滑、噪声和传感器故障下的鲁棒状态估计。<br>
◆ 融合状态估计驱动智能控制器，在Gazebo仿真和真实机器人实验中验证有效性。<br>
◆ 相比基线FBL，线速度和角速度跟踪误差分别最多降低53.91%和29.0%。</p></td></tr>
<tr><td>2026.03.13</td><td><a href="https://arxiv.org/pdf/2603.12904">Consistent and Efficient MSCKF-based LiDAR-Inertial Odometry with Inferred Cluster-to-Plane Constraints for UAVs</a><p>本文针对资源受限无人机上现有LiDAR-惯性里程计存在估计不一致与计算瓶颈的问题，提出一种基于MSCKF的一致且高效的紧耦合LIO框架。<br>
◆ 在MSCKF框架内构建由滑动窗口内平面特征推断出的共面约束，并对滑动窗口共面约束施加零空间投影，消除状态向量对特征参数的直接依赖，从而抑制过度自信、提升一致性。<br>
◆ 引入基于体素的并行数据关联方法，并提出一种新颖的紧凑型簇到平面测量模型，该模型无损降低观测维度并显著加速更新过程。<br>
◆ 大量实验表明该方法在一致性与效率之间取得优于多数SOTA的平衡，在退化场景中鲁棒性更强。<br>
◆ 凭借无地图特性实现最低内存占用，并可在NVIDIA Jetson TX2等资源受限嵌入式平台上实时运行。</p></td></tr>
<tr><td>2026.03.12</td><td><a href="https://arxiv.org/pdf/2412.13639">4D Radar-Inertial Odometry based on Gaussian Modeling and Multi-Hypothesis Scan Matching</a><p>本文针对4D毫米波雷达扫描数据噪声大、稀疏导致现有配准算法效果不佳的问题，提出基于全局同时优化的3D高斯场景表示与多假设扫描匹配相结合的雷达惯性里程计方法。<br>
◆ 提出以全局同时优化的3D高斯替代基于体素的方法来构建雷达场景的紧凑表示，模型更丰富。<br>
◆ 利用高斯表示固有的概率密度函数直接用于扫描配准，提升配准精度。<br>
◆ 对多个配准假设进行优化，以增强对概率密度函数局部最优的鲁棒性。<br>
◆ 与现有先进技术对比，所提系统提供更丰富的场景模型和更准确的配准结果。<br>
◆ 在公开4D雷达数据集上的真实雷达惯性里程计实验中，高斯方法性能与现有配准算法相当，并在多个序列上优于它们。</p></td></tr>
<tr><td>2026.03.11</td><td><a href="https://arxiv.org/pdf/2603.11365">D-SLAMSpoof: An Environment-Agnostic LiDAR Spoofing Attack using Dynamic Point Cloud Injection</a><p>本文针对传统LiDAR欺骗攻击在特征丰富环境中难以奏效的问题，提出环境无关的动态点云注入攻击D-SLAMSpoof，并给出仅依赖惯性信号的实用防御方法ISD-SLAM。<br>
◆ 攻击方法结合空间注入形状设计与基于扫描匹配原理的时间协调动态注入模式，通过外部激光干扰向LiDAR扫描注入虚假测量，显著提升城市和室内等真实特征丰富环境下的攻击成功率。<br>
◆ 防御方法ISD-SLAM仅利用自动驾驶系统中常见的惯性航位推算信号，无需额外传感器即可准确检测包括D-SLAMSpoof在内的LiDAR欺骗攻击。<br>
◆ 实验表明ISD-SLAM能有效缓解攻击导致的位置漂移，这是首个仅用标准车载传感器对抗LiDAR SLAM欺骗的实用防御方案。<br>
◆ 研究揭示了LiDAR SLAM的固有脆弱性，为提升自主系统安全性与可靠性提供了关键洞见。</p></td></tr>
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2507.23273">LIVE-GS: Online LiDAR-Inertial-Visual State Estimation and Globally Consistent Mapping with 3D Gaussian Splatting</a><p>本文针对传统相机中心3DGS-SLAM计算量大、纹理稀疏和光照变化环境易失效、RGB-D工作范围有限等问题，提出LIVE-GS在线LiDAR-惯性-视觉SLAM框架，将3D高斯泼溅与LiDAR surfels紧耦合以实现全局一致的几何优化建图。<br>
◆ 通过全局几何优化将3D高斯与LiDAR surfels紧耦合，保证高精度地图一致性。<br>
◆ 提出深度不变的高斯初始化策略，高效表征稀疏LiDAR数据。<br>
◆ 引入有界sigmoid约束，防止高斯无控制增长并缩短优化时间。<br>
◆ 在公开数据集和自建数据集上，渲染质量与建图效率均优于代表性3DGS-SLAM基线。</p></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2603.04470">Efficient Autonomous Navigation of a Quadruped Robot in Underground Mines on Edge Hardware</a><p>本文针对地下矿井无GPS、近乎全黑、地形崎岖且通信受限的环境，提出一种完全运行在无GPU低功耗Intel NUC边缘计算机上的四足机器人自主导航系统。<br>
◆ 系统集成激光雷达惯性里程计、基于先验地图的扫描匹配定位、地形分割以及可见性图全局规划与速度调节局部路径跟踪器，实现实时感知到动作的闭环控制。<br>
◆ 仅需对环境进行一次建图，即可在已知地图内处理任意目标位置，无需任何环境特定训练或学习组件，且不依赖网络连接。<br>
◆ 在实验矿井中选取四个难度不同的目标点进行重复实地试验，累计完全自主行进超过700米。<br>
◆ 全部20次试验（4个目标×5次重复）成功率达到100%，路径长度加权成功率SPL为0.73±0.09。<br>
◆ 该工作展示了在无GPU边缘硬件上实现地下矿井全自主导航的可行性与鲁棒性。</p></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2306.17544">Fusion of Visual-Inertial Odometry with LiDAR Relative Localization for Cooperative Guidance of a Micro-Scale Aerial Vehicle</a><p>本文针对微型无人机在复杂环境中自主定位精度不足的问题，提出一种融合视觉惯性里程计与激光雷达相对定位的协同引导方法，由配备激光雷达的主无人机引导仅携带相机的微型从无人机。<br>
◆ 利用主无人机上的3D激光雷达获取相对定位数据，并与从无人机的VIO输出融合，得到从无人机的精确位姿估计。<br>
◆ 构建异构无人机协同导航框架，主无人机以激光雷达精度探索大范围区域，微型从无人机可进入大型平台无法到达的狭窄位置。<br>
◆ 融合后的位姿估计用于在主无人机参考系下精确引导从无人机沿指定轨迹飞行。<br>
◆ 实验表明该方法平均3D绝对轨迹误差达0.28米，显著优于原始VIO输出，并能有效抑制VIO漂移。<br>
◆ 在真实协同建图场景中验证了系统兼顾激光雷达精度与微型平台可达性的能力。</p></td></tr>
<tr><td>2026.02.27</td><td><a href="https://arxiv.org/pdf/2602.24192">How IMU Drift Influences Multi-Radar Inertial Odometry for Ground Robots in Subterranean Terrains</a> · <a href="https://github.com/LTU-RAI/MRIO">代码</a><p>论文针对地下环境中低成本IMU漂移导致多雷达惯性里程计不稳定问题，提出两阶段MRIO框架。<br>
◆ 利用雷达自速度最小二乘估计与EKF在线修正IMU偏置，提升定位鲁棒性。<br>
◆ 将修正后的IMU加速度与多雷达及IMU异构测量融合，优化里程计精度。<br>
◆ 基于估计的平移与旋转位移实现纯雷达建图，无需依赖LiDAR。<br>
◆ 地下实地试验中MRIO优于EKF-RIO，在Pixhawk与VectorNav等不同IMU及低成本FMCW雷达配置下均保持精度。<br>
◆ 代码将开源发布，支持社区复现与应用。</p></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06380">A Consistency-Improved LiDAR-Inertial Bundle Adjustment</a><p>本文针对基于特征的LiDAR SLAM中因特征参数化与估计协方差不一致而导致估计器不一致的问题，提出一种一致性改进的LiDAR-惯性光束法平差方法。<br>
◆ 提出基于立体投影的平面与边缘特征表示方法，并通过可观测性分析验证其与一致性估计器的兼容性。<br>
◆ 采用最大后验估计框架并结合首次估计雅可比，构建LiDAR-惯性光束法平差，以保持系统准确的估计协方差与可观测性。<br>
◆ 将该光束法平差方法应用于LiDAR-惯性里程计系统中，验证其实际集成效果。</p></td></tr>
<tr><td>2026.02.04</td><td><a href="https://arxiv.org/pdf/2602.04631">Radar-Inertial Odometry For Computationally Constrained Aerial Navigation</a><p>本文针对资源受限无人机在烟雾、雾霾、极端光照等退化环境中难以依赖视觉或激光传感器定位的问题，提出融合低成本消费级FMCW雷达与IMU的雷达惯性里程计方法，可在便携嵌入式计算机上实时运行。<br>
◆ 提出基于多状态紧耦合扩展卡尔曼滤波的RIO方案，将雷达输出的三维点瞬时速度与距离信息同IMU读数融合，实现导航状态估计。<br>
◆ 提出基于因子图的RIO方案，以图优化方式融合同类雷达与IMU测量，与EKF方案形成互补。<br>
◆ 创新性地利用深度学习从稀疏、含噪的雷达点云中提取三维点对应关系，提升数据关联的鲁棒性。<br>
◆ 系统采用轻量低成本商用FMCW雷达与消费级IMU，强调在计算资源受限平台上的实时性与实用性，面向极端环境下的无人机自主导航。</p></td></tr>
<tr><td>2026.02.04</td><td><a href="https://arxiv.org/pdf/2504.11634">Doppler-SLAM: Doppler-Aided Radar-Inertial and LiDAR-Inertial Simultaneous Localization and Mapping</a> · <a href="https://github.com/Wayne-DWA/Doppler-SLAM">代码</a><p>本文针对传统视觉与LiDAR SLAM在低光照或无纹理环境下鲁棒性不足的问题，提出了一种融合4D雷达、FMCW LiDAR与IMU的多普勒辅助雷达惯性及LiDAR惯性SLAM框架。<br>
◆ 将多普勒速度测量与空间数据紧耦合集成到前端与图优化后端，实现增强的自车速度估计、精确里程计和鲁棒建图。<br>
◆ 提出基于多普勒的扫描匹配技术，提升动态环境下前端里程计的精度与稳定性。<br>
◆ 引入创新的在线外参标定机制，利用多普勒速度和回环检测动态维护传感器间对准关系。<br>
◆ 在公开和自采数据集上的大量实验表明，该系统在精度和鲁棒性上显著优于现有最先进的雷达SLAM和LiDAR SLAM框架。<br>
◆ 开源了Doppler-SLAM代码与数据集，以促进后续研究。</p></td></tr>
<tr><td>2026.01.24</td><td><a href="https://arxiv.org/pdf/2601.15946">Accurate Calibration and Robust LiDAR-Inertial Odometry for Spinning Actuated LiDAR Systems</a> · <a href="https://github.com/zijiechenrobotics/lm_calibr">代码</a><p>论文针对旋转驱动激光雷达系统标定参数化依赖安装构型、通用性差以及扫描无特征区域时定位鲁棒性不足的问题，提出基于Denavit-Hartenberg约定的无靶标激光雷达-电机标定方法LM-Calibr与环境自适应激光雷达惯性里程计EVA-LIO。<br>
◆ LM-Calibr基于DH约定统一参数化，支持多种安装构型的激光雷达-电机系统标定，无需特定靶标。<br>
◆ 实验表明LM-Calibr在不同场景、安装角度和初始值下均具有较高精度与收敛性。<br>
◆ EVA-LIO根据空间尺度自适应选择降采样率和地图分辨率，提升定位鲁棒性。<br>
◆ 该自适应机制使执行器能以最大速度运行，在增强扫描完整性的同时保证激光雷达短暂扫描无特征区域时的稳健定位。<br>
◆ 论文开源了代码与硬件设计，并提供了演示视频。</p></td></tr>
<tr><td>2026.01.18</td><td><a href="https://arxiv.org/pdf/2601.12377">R-VoxelMap: Accurate Voxel Mapping with Recursive Plane Fitting for Online LiDAR Odometry</a><p>本文针对现有体素建图方法因离群点导致平面参数偏差、大平面过分割及跨物理平面错误合并的问题，提出R-VoxelMap，一种基于几何驱动递归平面拟合策略的精确体素建图方法，以提升在线LiDAR里程计的定位精度。<br>
◆ 采用基于离群点检测与复用流程的几何驱动递归构建策略，在每个体素内先用RANSAC拟合精确平面并分离离群点。<br>
◆ 将剩余离群点传播至八叉树更深层级进行递归处理，确保环境表示的细节完整性。<br>
◆ 设计基于点分布的有效性检查算法，防止不同物理平面之间的错误合并。<br>
◆ 在多个开源LiDAR（惯性）SLAM数据集上的大量实验表明，该方法定位精度优于其他先进方法，且效率与内存占用相当。</p></td></tr>
<tr><td>2026.01.13</td><td><a href="https://arxiv.org/pdf/2601.08977">Thermo-LIO: A Novel Multi-Sensor Integrated System for Structural Health Monitoring</a><p>针对传统二维热成像难以评估复杂几何、不可达区域及地下缺陷的问题，本文提出Thermo-LIO多传感器融合系统，将热成像与高分辨率LiDAR结合用于结构健康监测。<br>
◆ 开发热成像与LiDAR的多模态融合方法，实现多模态数据流的精确标定与同步，构建建筑温度分布的准确表征。<br>
◆ 将该融合方法与LiDAR惯性里程计（LIO）集成，实现大规模结构的全覆盖监测，支持巡检周期内温度变化与缺陷检测。<br>
◆ 通过桥梁和大厅建筑的案例实验验证，Thermo-LIO比传统方法更准确地检测细节热异常和结构缺陷。<br>
◆ 系统提升诊断精度、支持实时处理并扩大检测覆盖范围，凸显多模态传感器集成对大型土木基础设施SHM方法的重要作用。</p></td></tr>
<tr><td>2026.01.05</td><td><a href="https://arxiv.org/pdf/2512.19567">LIMOncello: Iterated Error-State Kalman Filter on the SGal(3) Manifold for Fast LiDAR-Inertial Odometry</a> · <a href="https://github.com/CPerezRuiz335/LIMOncello">代码</a><p>本文针对LiDAR惯性里程计在低可观测与几何稀疏环境下易漂移的问题，提出在SGal(3)流形上建模6自由度运动并采用迭代误差状态卡尔曼滤波后端的紧耦合方法LIMOncello。<br>
◆ 相比SO(3)×R^6表示，SGal(3)提供一致且数值稳定的离散时间传播模型，有助于抑制低可观测条件下的漂移。<br>
◆ 设计轻量级增量式i-Octree建图后端，更新更快、内存占用显著低于增量kd树类结构，且不依赖局部性受限的搜索启发式。<br>
◆ 在多个真实数据集上取得有竞争力的精度，并在几何稀疏环境中提升了鲁棒性。<br>
◆ 系统保持实时性能且内存增长稳定，并已开源为可扩展实现。</p></td></tr>
<tr><td>2026.01.04</td><td><a href="https://arxiv.org/pdf/2601.01561">AIMS: An Adaptive Integration of Multi-Sensor Measurements for Quadrupedal Robot Localization</a><p>本文针对四足机器人在狭长隧道类退化环境中LiDAR几何约束弱、传统融合易累积运动估计误差的问题，提出AIMS自适应LiDAR-IMU-腿式里程计融合定位方法。<br>
◆ 方法在误差状态卡尔曼滤波框架下，将LiDAR与腿式里程计测量同IMU状态预测相融合。<br>
◆ 核心创新在于基于在线退化感知可靠性评估自适应调整测量噪声协方差矩阵。<br>
◆ 该机制使融合权重随环境退化程度动态变化，提升弱几何约束下的鲁棒性。<br>
◆ 在狭长走廊环境实验中，定位精度与鲁棒性均优于现有先进方法。</p></td></tr>
<tr><td>2025.12.26</td><td><a href="https://arxiv.org/pdf/2509.05723">Super-LIO: A Robust and Efficient LiDAR-Inertial Odometry System with a Compact Mapping Strategy</a> · <a href="https://github.com/Liansheng-Wang/Super-LIO.git">代码</a><p>本文针对资源受限平台上LiDAR惯性里程计计算与内存开销大的问题，提出Super-LIO系统，核心是一种紧凑的八叉体素地图结构与启发式KNN对应搜索策略。<br>
◆ 提出OctVox地图结构，每个体素限制为八个融合子体素，实现严格的点密度控制和地图更新时的增量去噪，结构简单高效且易集成到现有LIO框架。<br>
◆ 设计启发式引导的KNN策略HKNN，利用空间局部性加速对应关系搜索，进一步降低运行时间开销。<br>
◆ 在四个公开数据集和多个自采数据集共30余条序列上评估，覆盖X86和ARM平台，验证了系统的效率与鲁棒性。<br>
◆ 每帧处理速度比现有最优方法快约73%，同时消耗更少CPU资源，并保持有竞争力的精度。<br>
◆ 系统完全开源，可与多种LiDAR传感器和平台即插即用兼容。</p></td></tr>
<tr><td>2025.12.04</td><td><a href="https://arxiv.org/pdf/2512.05303">Seabed-to-Sky Mapping of Maritime Environments with a Dual Orthogonal SONAR and LiDAR Sensor Suite</a><p>论文针对海事环境水面上下态势感知中现有测绘方案依赖易受干扰的GNSS或昂贵测深声呐的问题，提出了一种GNSS无关的统一测绘系统，融合LiDAR-IMU与正交安装的双前视声呐，从自主水面艇生成一致的海底至天空地图。<br>
◆ 声学方面，将正交宽孔径融合扩展到任意声呐间平移，支持异构非共位声呐模型，并从每个前视声呐提取前缘形成线扫描。<br>
◆ 测绘方面，修改LIO-SAM以在关键帧处及帧间通过运动插值位姿同时接入双目得到的3D声呐点和前缘线扫描，使稀疏声学更新持续贡献于单一因子图地图。<br>
◆ 在哥本哈根Belvederekanalen真实数据上验证，实现约2.65 Hz地图更新和约2.85 Hz里程计的实时运行。<br>
◆ 生成跨越空气-水领域的统一三维模型，证明了系统的可行性与一致性。</p></td></tr>
<tr><td>2025.12.04</td><td><a href="https://arxiv.org/pdf/2512.03397">Surfel-LIO: Fast LiDAR-Inertial Odometry with Pre-computed Surfels and Hierarchical Z-order Voxel Hashing</a> · <a href="https://github.com/93won/lidar_inertial_odometry">代码</a><p>针对LIO中最近邻搜索需检查多空间单元、平面参数每迭代重复计算的问题，提出Surfel-LIO，采用预计算surfel的分层体素结构实现高效对应检索。<br>
◆ 设计分层体素结构hVox并预计算surfel表示，无需运行时邻居枚举与平面拟合即可O(1)获取对应关系。<br>
◆ 结合Z-order曲线编码实现缓存友好的空间索引，提升数据访问效率。<br>
◆ 在M3DGR数据集上验证，处理速度显著快于近期先进方法，同时保持相当的状态估计精度。<br>
◆ 代码已公开，体现方法可复现性与实用价值。</p></td></tr>
<tr><td>2025.11.27</td><td><a href="https://arxiv.org/pdf/2505.16726">D-LIO: 6DoF Direct LiDAR-Inertial Odometry based on Simultaneous Truncated Distance Field Mapping</a><p>本文针对6DoF激光雷达惯性里程计中需选择与跟踪特征、流程复杂的问题，提出基于截断距离场同步建图的直接法D-LIO。<br>
◆ 提出Fast-TDF截断距离场表示方法，可在点附近以连续表示在线处理原始3D激光数据，无需特征选择与跟踪。<br>
◆ 将点云配准建模为非线性优化过程，简化里程计流程，并能泛化到多种场景。<br>
◆ 同步生成环境的高精度截断距离场地图，且地图更新为常数时间，与地图规模无关。<br>
◆ 在公开的空中与地面数据集上测试，并与主流里程计方法对比，精度达到相同或更优水平。<br>
◆ 额外提供可在线生成的距离场表示，可用于规划与避障等机器人任务，代码已公开。</p></td></tr>
<tr><td>2025.11.20</td><td><a href="https://arxiv.org/pdf/2511.16091">Rad-GS: Radar-Vision Integration for 3D Gaussian Splatting SLAM in Outdoor Environments</a><p>Rad-GS针对公里级户外环境下4D毫米波雷达与相机融合的3D高斯SLAM问题，提出以3D高斯为可微空间表示、结合原始雷达点云与多普勒信息及几何增强点云引导动态物体掩码的方法。<br>
◆ 利用原始雷达点云的多普勒信息和几何增强点云，在同步图像中引导动态物体掩码，减少渲染伪影并提升定位精度。<br>
◆ 引入非同步图像帧对3D高斯表示进行全局优化，增强纹理一致性和新视角合成保真度。<br>
◆ 设计全局八叉树结构配合定向高斯基元管理策略，抑制噪声并显著降低大规模环境中的内存消耗。<br>
◆ 实验与消融研究表明，Rad-GS性能可与基于相机或LiDAR输入的传统3D高斯方法相当，验证了4D毫米波雷达用于鲁棒户外建图的可行性。<br>
◆ 公里级真实场景重建验证了Rad-GS在大规模场景重建中的应用潜力。</p></td></tr>
<tr><td>2025.11.17</td><td><a href="https://arxiv.org/pdf/2511.13985">LIO-MARS: Non-uniform Continuous-time Trajectories for Real-time LiDAR-Inertial-Odometry</a><p>本文针对自主机器人实时感知需求，提出LIO-MARS——一种基于连续时间B样条轨迹的激光雷达惯性里程计，通过联合对齐多分辨率面元地图与高斯混合模型来解决实时鲁棒定位问题。<br>
◆ 提出非均匀时间节点放置的扫描窗口策略，在不引入额外扫描延迟的前提下保证整条轨迹的连续性。<br>
◆ 利用克罗内克和与克罗内克积加速协方差与高斯混合模型的关键计算，计算速度提升3.3倍。<br>
◆ 采用无迹变换对面元进行去畸变，并通过扫描内分段划分促进样条优化过程中的运动补偿。<br>
◆ 引入相对位姿与预积分IMU伪测量的互补软约束，进一步提升系统的鲁棒性与精度。<br>
◆ 在手持、地面和空中平台等多种数据集上的大量评估表明，LIO-MARS相比近期LIO系统达到了当前最优的定位质量。</p></td></tr>
<tr><td>2025.11.14</td><td><a href="https://arxiv.org/pdf/2511.11845">Autonomous Underwater Cognitive System for Adaptive Navigation: A SLAM-Integrated Cognitive Architecture</a><p>本文针对深海探测中动态水下环境易出现定向迷失、通信中断和导航失效的问题，提出将SLAM与基于Soar的认知架构相融合的自主水下认知系统AUCS以实现自适应导航。<br>
◆ 系统融合SONAR、LiDAR、IMU和DVL多传感器数据，并与感知、注意、规划、学习等认知推理模块结合。<br>
◆ 相较于传统SLAM，AUCS引入语义理解、自适应传感器管理和基于记忆的学习，可区分动态与静态目标。<br>
◆ 该机制有效减少错误回环检测，提升长期地图一致性。<br>
◆ 架构构成完整的感知—认知—行动—学习闭环，使水下航行器能够自主感知、推理并智能适应环境。<br>
◆ 为下一代认知潜水系统奠定基础，提升深海探索的安全性、可靠性与自主性。</p></td></tr>
<tr><td>2025.11.12</td><td><a href="https://arxiv.org/pdf/2511.09142">LODESTAR: Degeneracy-Aware LiDAR-Inertial Odometry with Adaptive Schmidt-Kalman Filter and Data Exploitation</a><p>本文针对长走廊、高空飞行等LiDAR测量不均衡或稀疏导致的退化环境下LIO状态估计病态问题，提出LODESTAR方法，通过退化感知自适应Schmidt-Kalman滤波（DA-ASKF）与退化感知数据利用（DA-DE）两个模块解决退化问题。<br>
◆ DA-ASKF采用滑动窗口利用历史状态和测量作为额外约束，引入退化感知滑动模式根据退化程度自适应将状态分类为活跃或固定。<br>
◆ 通过Schmidt-Kalman更新部分优化活跃状态并保留固定状态，固定状态以其协方差影响活跃状态更新，充当参考锚点（lodestar）。<br>
◆ DA-DE根据局部可定位性贡献和雅可比矩阵条件数，剪除活跃状态中信息量较少的测量，并选择性利用固定状态的测量。<br>
◆ DA-ASKF实现退化感知的约束优化并缓解测量稀疏，DA-DE解决测量不均衡问题。<br>
◆ 实验表明LODESTAR在多种退化条件下于精度和鲁棒性上优于现有LiDAR里程计方法及退化感知模块。</p></td></tr>
<tr><td>2025.11.10</td><td><a href="https://arxiv.org/pdf/2511.06749">Semi-distributed Cross-modal Air-Ground Relative Localization</a> · <a href="https://github.com/Ascbpiac/cross-model-relative-localization.git">代码</a><p>本文针对现有机器人相对定位方法受限于同构传感器配置且与全局状态估计紧耦合的问题，提出一种半分布式跨模态空地相对定位框架，使无人机与地面车各自独立运行SLAM并利用深度学习关键点与全局描述子实现解耦的相对定位。<br>
◆ 地面车融合激光雷达、相机与IMU执行局部光束法平差，采用稀疏关键点优化并分两阶段求解相机位姿与空地相对位姿。<br>
◆ 设计基于深度学习描述子的增量式回环检测算法，高效维护与检索关键帧以保持定位一致性。<br>
◆ 仅传输关键点像素及其描述子而非图像或点云，将通信带宽约束在0.3 Mbps以内。<br>
◆ 实验结果表明该方法在定位精度与效率上均优于传统多机器人SLAM方案，兼具灵活性与准确性。</p></td></tr>
<tr><td>2025.11.09</td><td><a href="https://arxiv.org/pdf/2511.06397">Whole-Body Control With Terrain Estimation of A 6-DoF Wheeled Bipedal Robot</a><p>本文针对6自由度轮腿双足机器人因忽略腿部动力学而限制运动潜力、以及不平地形通过性差的问题，提出完整动力学模型与带地形估计的全身控制框架。<br>
◆ 建立含闭链动力学与基于估计地面法向量的地面接触模型的完整动力学模型。<br>
◆ 采用激光雷达惯性里程计框架与改进主成分分析进行地形估计。<br>
◆ 任务控制器分别用PD控制律实现位姿控制、用LQR实现基于质心动力学的平衡控制。<br>
◆ 采用分层优化方法求解全身控制问题。<br>
◆ 仿真与实物实验验证了地形估计算法的性能，并证明其鲁棒性与穿越不平地形的能力。</p></td></tr>
<tr><td>2025.11.03</td><td><a href="https://arxiv.org/pdf/2511.01379">CM-LIUW-Odometry: Robust and High-Precision LiDAR-Inertial-UWB-Wheel Odometry for Extreme Degradation Coal Mine Tunnels</a><p>本文针对无GPS、长距离特征稀疏巷道等极端退化煤矿环境下SLAM精度与鲁棒性不足的问题，提出基于迭代误差状态卡尔曼滤波的多模态CM-LIUW-Odometry框架。<br>
◆ 将激光惯性里程计与UWB绝对定位约束紧耦合，使SLAM系统与全局坐标系对齐，解决无GPS场景下的绝对地理参考问题。<br>
◆ 通过紧耦合方式融合轮式里程计，并引入非完整约束（NHC）和车辆杠杆臂补偿，提升UWB测量范围外的定位性能。<br>
◆ 设计自适应运动模式切换机制，依据UWB测量范围和环境退化程度动态调整机器人运动模式。<br>
◆ 真实地下煤矿实验表明该方法在精度和鲁棒性上均优于现有先进方法。<br>
◆ 开源代码以惠及机器人社区。</p></td></tr>
<tr><td>2025.11.03</td><td><a href="https://arxiv.org/pdf/2511.01186">LiDAR-VGGT: Cross-Modal Coarse-to-Fine Fusion for Globally Consistent and Metric-Scale Dense Mapping</a><p>本文针对LIVO对相互标定敏感、VGGT缺乏度量尺度且难以扩展到大场景的问题，提出LiDAR-VGGT框架，将LiDAR惯性里程计与VGGT模型通过由粗到精的两阶段融合紧密耦合。<br>
◆ 提出预融合模块，通过稳健的初始化细化，在每个会话内高效估计VGGT位姿和具有粗略度量尺度的点云。<br>
◆ 提出后融合模块，增强跨模态3D相似变换，并利用基于包围盒的正则化，减少LiDAR与相机视场不一致导致的尺度畸变。<br>
◆ 在两阶段粗到精流水线中实现LiDAR惯性里程计与VGGT的紧密耦合，兼顾全局一致性与度量尺度。<br>
◆ 在多个数据集上的实验表明，该方法能生成稠密、全局一致的彩色点云，性能优于基于VGGT的方法和LIVO基线。<br>
◆ 发布了新颖的彩色点云评估工具包，并将开源。</p></td></tr>
<tr><td>2025.10.30</td><td><a href="https://arxiv.org/pdf/2510.26358">AgriGS-SLAM: Orchard Mapping Across Seasons via Multi-View Gaussian Splatting SLAM</a><p>本文针对果园行间结构重复、季节外观变化和风致叶片运动下的实时三维感知难题，提出融合直接LiDAR里程计与回环检测、多相机3D高斯泼溅渲染的视觉-激光SLAM框架AgriGS-SLAM。<br>
◆ 采用互补视角批量光栅化，在遮挡条件下恢复果园结构，并通过关键帧间统一的梯度驱动地图生命周期管理保留细节、约束内存。<br>
◆ 引入基于概率的LiDAR深度一致性项，经相机投影反向传播来优化位姿，增强几何与外观的耦合。<br>
◆ 在苹果园和梨园休眠期、花期、采收期实地部署，采用标准化轨迹协议同时评估训练视角与新视角合成，以降低3DGS过拟合。<br>
◆ 跨季节、跨站点实验表明，该方法比近期先进3DGS-SLAM基线重建更清晰稳定、轨迹更平稳，并保持拖拉机上的实时性能。<br>
◆ 该框架可推广至其他需要鲁棒多模态感知的室外场景。</p></td></tr>
<tr><td>2025.10.26</td><td><a href="https://arxiv.org/pdf/2510.22669">LVD-GS: Gaussian Splatting SLAM for Dynamic Scenes via Hierarchical Explicit-Implicit Representation Collaboration Rendering</a><p>针对现有3D高斯泼溅SLAM因依赖单一表征而在大规模动态户外场景中性能受限、位姿误差累积和尺度模糊的问题，本文提出LVD-GS，一种新型激光雷达-视觉3D高斯泼溅SLAM系统。<br>
◆ 受人类思维链信息探寻过程启发，提出层次化协同表征模块，实现显式与隐式表征的相互增强以优化建图，有效缓解尺度漂移并提升重建鲁棒性。<br>
◆ 提出联合动态建模模块，在DINO-Depth特征的不确定性估计引导下，融合开放世界分割与隐式残差约束，生成细粒度动态掩码以消除动态物体影响。<br>
◆ 在KITTI、nuScenes及自采集数据集上的大量实验表明，该方法相比现有方法达到最先进的性能表现。</p></td></tr>
<tr><td>2025.10.25</td><td><a href="https://arxiv.org/pdf/2510.22313">Breaking the Static Assumption: A Dynamic-Aware LIO Framework Via Spatio-Temporal Normal Analysis</a> · <a href="https://github.com/thisparticle/btsa">代码</a><p>本文针对动态环境下传统LIO因静态世界假设而失效的问题，提出将动态感知直接融入点云配准过程的动态感知LIO框架，通过时空法线分析打破定位与动态识别之间的循环依赖。<br>
◆ 提出一种新颖的动态感知迭代最近点算法，利用时空法线分析在配准过程中直接识别动态点，避免了对预建静态地图的依赖。<br>
◆ 引入高效的空间一致性验证方法，增强静态地图构建的可靠性，解决了动态物体主导场景下静态特征难以准确提取的难题。<br>
◆ 在几何结构稀疏的挑战性动态环境中进行实验评估，相比现有最先进LIO系统取得显著性能提升。<br>
◆ 开源了代码与数据集，为动态LIO研究提供了可复现的基准资源。</p></td></tr>
<tr><td>2025.10.17</td><td><a href="https://arxiv.org/pdf/2510.15220">LVI-Q: Robust LiDAR-Visual-Inertial-Kinematic Odometry for Quadruped Robots Using Tightly-Coupled and Efficient Alternating Optimization</a><p>本文针对四足机器人在复杂动态环境中因融合策略不当导致估计漂移的问题，提出一种融合相机、激光雷达、IMU与关节编码器的鲁棒LiDAR-视觉-惯性-运动学里程计系统LVI-Q，采用紧耦合且高效的交替优化框架。<br>
◆ 系统根据传感器测量可用性，交替运行基于优化的视觉-惯性-运动学里程计VIKO与基于滤波的激光-惯性-运动学里程计LIKO。<br>
◆ VIKO引入足端预积分技术，并在滑动窗口优化中利用超像素簇实现鲁棒的激光-视觉深度一致性约束。<br>
◆ LIKO融合足部运动学信息，在误差状态迭代卡尔曼滤波中采用点到平面残差进行位姿估计。<br>
◆ 通过多传感器紧耦合与交替优化设计，提升了融合策略的适应性与计算效率。<br>
◆ 在公开数据集和长期数据集上的实验表明，该系统相比其他传感器融合SLAM算法具有更鲁棒的位姿估计性能。</p></td></tr>
<tr><td>2025.10.15</td><td><a href="https://arxiv.org/pdf/2510.13287">DAMM-LOAM: Degeneracy Aware Multi-Metric LiDAR Odometry and Mapping</a><p>针对稀疏特征、重复几何结构和高频运动导致6-DOF位姿估计退化的问题，论文提出仅依赖激光雷达的退化感知多度量里程计与建图模块DAMM-LOAM。<br>
◆ 基于表面法线与邻域分析将点云分类为地面、墙壁、屋顶、边缘和非平面点，提升对应关系与建图精度。<br>
◆ 提出基于退化程度的加权最小二乘ICP算法，实现更准确的里程计位姿估计。<br>
◆ 引入基于Scan Context的后端，支持鲁棒的闭环检测。<br>
◆ 实验表明该方法在长走廊等室内环境中显著提升了里程计精度。</p></td></tr>
<tr><td>2025.10.12</td><td><a href="https://arxiv.org/pdf/2509.08069">SVN-ICP: Uncertainty Estimation of ICP-based LiDAR Odometry using Stein Variational Newton</a><p>本文针对LiDAR退化环境下ICP位姿估计不确定性难以准确建模的问题，提出SVN-ICP方法，将流形上的Stein变分牛顿法引入ICP框架以实现位姿与噪声参数的联合推断。<br>
◆ 方法核心是在Stein变分推断框架下用粒子近似后验分布，从而无需显式噪声建模或人工调参。<br>
◆ 该算法专为多传感器系统中LiDAR里程计融合设计，可同时输出准确位姿估计和一致的噪声参数推断。<br>
◆ 实验中将SVN-ICP集成到简单的误差状态卡尔曼滤波器中与IMU融合，并在涵盖多种环境和机器人类型的数据集上验证。<br>
◆ 实验结果表明该方法在挑战性场景下优于现有最优方法，并能提供可靠的不确定性估计。</p></td></tr>
<tr><td>2025.10.10</td><td><a href="https://arxiv.org/pdf/2509.09509">SMapper: A Multi-Modal Data Acquisition Platform for SLAM Benchmarking</a> · <a href="https://snt-arg.github.io/smapper_docs">代码</a><p>本文针对现有SLAM数据集在传感模态、环境多样性和硬件可复现性方面的不足，提出开源多传感器采集平台SMapper及其配套数据集SMapper-light。<br>
◆ 平台集成同步LiDAR、多相机与惯性传感，并配套标定与同步管线实现多模态精确时空对齐。<br>
◆ 采用开放可复现硬件设计，支持手持与机器人搭载两种采集场景，便于研究者扩展与复现实验。<br>
◆ 发布SMapper-light公开数据集，涵盖室内外代表性序列，含紧同步多模态数据、亚厘米级精度的离线LiDAR SLAM真值轨迹及稠密三维重建。<br>
◆ 基于该数据集对主流LiDAR与视觉SLAM框架进行了基准测试，验证了平台的实用性。<br>
◆ 项目文档、源码、CAD模型与数据集链接均已公开，为SLAM算法开发、评估与可复现性研究提供基础支撑。</p></td></tr>
<tr><td>2025.10.06</td><td><a href="https://arxiv.org/pdf/2510.04612">OKVIS2-X: Open Keyframe-based Visual-Inertial SLAM Configurable with Dense Depth or LiDAR, and GNSS</a><p>针对移动机器人对高精度状态估计与大范围可用地图的需求，本文提出OKVIS2-X，一个实时、可扩展的多传感器SLAM系统，采用稠密体素占据地图表示并统一集成视觉、惯性、深度、LiDAR与GNSS测量。<br>
◆ 创新性地倡导在使用深度或测距传感器时采用稠密体素地图表示，而非稀疏特征地图，从而直接生成可用于自主导航的全局一致地图。<br>
◆ 提出高效子图策略，通过地图对齐因子将估计器与子图紧耦合，使系统可扩展至长达9公里的大规模环境。<br>
◆ 支持在线标定相机外参，进一步提升估计精度，并统一融合视觉、惯性、实测或学习深度、LiDAR及GNSS等多种模态。<br>
◆ 在EuRoC数据集上取得优于现有方法的最高轨迹精度，在Hilti22纯视觉惯性基准中超越所有对比系统。<br>
◆ 在LiDAR版本中表现具有竞争力，并在VBR数据集多样化的超大尺度序列上展示了最先进的精度。</p></td></tr>
<tr><td>2025.10.03</td><td><a href="https://arxiv.org/pdf/2406.17249">SlideSLAM: Sparse, Lightweight, Decentralized Metric-Semantic SLAM for Multi-Robot Navigation</a> · <a href="https://github.com/KumarRobotics/SLIDE_SLAM">代码</a><p>本文针对多机器人协同导航中实时去中心化度量-语义SLAM问题，提出融合数据驱动实例分割前端与自定义后端优化的框架，实现异构机器人团队协作构建基于物体的度量-语义地图。<br>
◆ 前端支持RGBD相机或LiDAR的实例分割，后端联合优化机器人轨迹与物体地标。<br>
◆ 设计语义驱动的场景识别算法，利用物体级地图的信息量与视角不变性实现机器人间回环检测。<br>
◆ 通信模块跟踪各机器人观测信息，在通信链路可用时实现多机器人信息融合。<br>
◆ 框架支持机器人机载实时去中心化运行，已集成三种空中与地面平台，并通过室内外实验、公开数据集基准及现有方法对比验证有效性。<br>
◆ 框架已开源，适用于单智能体与多机器人实时度量-语义SLAM应用。</p></td></tr>
<tr><td>2025.09.30</td><td><a href="https://arxiv.org/pdf/2509.26222">Terrain-Awared LiDAR-Inertial Odometry for Legged-Wheel Robots Based on Radial Basis Function Approximation</a><p>本文针对腿轮机器人在崎岖路面和楼梯等非结构化地形中因忽略地形几何而导致位姿漂移的问题，提出一种基于径向基函数（RBF）近似地形的地形感知激光雷达惯性里程计（LIO）框架。<br>
◆ 采用RBF对地形进行平滑流形近似，其中心点自适应选取、权重递归更新，从而构建连续的地形表示。<br>
◆ 利用所得平滑地形流形生成“软约束”以正则化里程计优化，有效缓解机器人在突发高度变化时的z轴位姿漂移。<br>
◆ 为保障实时性，对RBF相关项进行评估并利用GPU并行化计算稀疏核矩阵的逆。<br>
◆ 在非结构化地形上的实验表明，该方法定位精度优于现有先进基线，尤其在连续高度变化或突发高度变化时特征稀疏的场景中优势明显。</p></td></tr>
<tr><td>2025.09.29</td><td><a href="https://arxiv.org/pdf/2411.17289">Loosely coupled 4D-Radar-Inertial Odometry for Ground Robots</a><p>本文针对仅用雷达与IMU的地面机器人里程计研究不足的问题，提出一种基于滑动窗口的图优化雷达惯性里程计方法。<br>
◆ 采用滑动窗口图优化构建位姿间连接网络，在保持计算成本固定的同时维持位姿关系的鲁棒性，适合长轨迹场景。<br>
◆ 针对地面车辆（包括全向与非全向）改进了自车速度估计，从而提升优化器所需的直接里程计输入质量。<br>
◆ 在NTU4DRadLM数据集上与现有算法对比，纯里程计方法在多数轨迹上优于现有技术，关键性能指标表现良好。</p></td></tr>
<tr><td>2025.09.27</td><td><a href="https://arxiv.org/pdf/2509.23118">EKF-Based Fusion of Wi-Fi/LiDAR/IMU for Indoor Localization and Navigation</a><p>本文针对Wi-Fi RSSI指纹定位精度低、LiDAR方案部署成本高的问题，提出一种基于EKF融合Wi-Fi指纹、LiDAR SLAM与IMU的室内定位导航框架。<br>
◆ 采用DNN-based Wi-Fi RSSI指纹进行粗定位，再由IMU动态定位与Gmapping-based SLAM生成的占据栅格地图进行细化，并输出高频姿态估计。<br>
◆ 通过EKF预测-更新机制融合多传感器信息，有效抑制Wi-Fi噪声与IMU漂移误差。<br>
◆ 在西安交大利物浦大学IR楼多组真实实验验证，所提框架在所有路径配置下保持稳定精度，平均2D误差为0.2449 m至0.3781 m。<br>
◆ 对比显示Wi-Fi指纹在信号干扰严重区域平均2D误差高达1.3404 m，LiDAR/IMU定位因累积漂移误差在0.6233 m至2.8803 m之间。<br>
◆ 多传感器融合框架有效克服单一方法的不稳定性，实现稳定且高精度的室内定位与导航。</p></td></tr>
<tr><td>2025.09.26</td><td><a href="https://arxiv.org/pdf/2509.22288">IMU-Preintegrated Radar Factors for Asynchronous Radar-LiDAR-Inertial SLAM</a><p>本文针对异步雷达-激光雷达-惯性SLAM中传统固定滞后平滑器因雷达与激光雷达时间不同步而为每个测量创建节点、导致状态数翻倍和优化成本高的问题，提出利用IMU预积分雷达因子将最新激光雷达状态传播到雷达测量时刻的方法。<br>
◆ 该方法利用高频惯性数据把最近一次激光雷达状态传播至雷达测量时间戳，从而无需为每个雷达测量单独创建因子图节点。<br>
◆ 节点创建率因此保持在激光雷达测量频率，在传感器速率相等时使节点数量减少50%，显著降低计算成本。<br>
◆ 在单板计算机（4核2.2 GHz A73与2 GHz A53、8 GB RAM）上的实验表明，该方法在保持与传统基线相当的绝对位姿误差的同时，将总因子图优化时间最多降低56%。<br>
◆ 核心创新在于用IMU预积分雷达因子替代逐测量建节点策略，在保证定位精度的前提下提升资源受限硬件上的实时性能。</p></td></tr>
<tr><td>2025.09.19</td><td><a href="https://arxiv.org/pdf/2509.15507">STARC: See-Through-Wall Augmented Reality Framework for Human-Robot Collaboration in Emergency Response</a><p>论文针对应急响应中室内遮挡导致救援人员无法直视危险与被困者的问题，提出STARC穿透式AR框架，通过融合移动机器人建图与救援人员穿戴式LiDAR感知实现人机协作。<br>
◆ 地面机器人运行LiDAR惯性里程计完成大范围探索与三维人体检测，头盔或手持LiDAR通过相对位姿估计配准到机器人全局地图。<br>
◆ 跨LiDAR对齐实现检测到的人体及其点云以低延迟第一人称AR投影一致地呈现在救援人员视野中。<br>
◆ 系统实时可视化隐藏人员与危险，提升态势感知并降低操作风险。<br>
◆ 仿真、实验室和战术现场试验验证了位姿对齐鲁棒、检测可靠、叠加稳定，展现其在消防、救灾等安全关键场景的应用潜力。</p></td></tr>
<tr><td>2025.09.18</td><td><a href="https://arxiv.org/pdf/2509.14999">Semantic-LiDAR-Inertial-Wheel Odometry Fusion for Robust Localization in Large-Scale Dynamic Environments</a><p>本文针对大规模动态环境中自主导航的可靠无漂移全局定位难题，提出一种紧耦合的语义-激光雷达-惯性-轮式里程计融合框架。<br>
◆ 采用高效语义体素地图表示与改进的扫描匹配算法，利用全局语义信息显著降低长期轨迹漂移。<br>
◆ 通过紧耦合多传感器融合迭代误差状态卡尔曼滤波器（iESKF）无缝融合激光雷达、IMU和轮式里程计数据，确保定位可靠且不出现异常漂移。<br>
◆ 引入三维自适应缩放策略，可根据地形变化和动态运动灵活调整轮式里程计测量权重，提升定位精度。<br>
◆ 在百万平方米自动化港口开展大规模真实实验，涵盖35台智能导引车共3575小时运行数据。<br>
◆ 结果表明该系统在大规模动态环境中持续优于现有基于激光雷达的定位方法，验证了其可靠性与实用价值。</p></td></tr>
<tr><td>2025.09.18</td><td><a href="https://arxiv.org/pdf/2509.14915">PERAL: Perception-Aware Motion Control for Passive LiDAR Excitation in Spherical Robots</a><p>本文针对球形机器人水平安装LiDAR近地回波稀少、地形感知受限的问题，提出感知感知运动控制框架PERAL，无需额外硬件即可实现被动LiDAR激励。<br>
◆ 方法核心是建模内部差速驱动与传感器姿态的耦合关系，在名义目标或轨迹跟踪指令上叠加有界非周期振荡，丰富垂直扫描多样性同时保持导航精度。<br>
◆ 无需静态倾斜、主动旋转或高密度传感器等额外执行器与成本，即可获得近地感知能力。<br>
◆ 在实验室、走廊和战术环境中验证，地图完整度最高达96%，轨迹跟踪误差降低27%。<br>
◆ 实现稳健的近地人体检测，且重量、功耗和成本均低于静态倾斜、主动旋转和固定水平基线方案。<br>
◆ 设计与代码将在录用后开源。</p></td></tr>
<tr><td>2025.09.12</td><td><a href="https://arxiv.org/pdf/2509.10032">Design and Evaluation of Two Spherical Systems for Mobile 3D Mapping</a><p>本文针对危险或受限环境中移动三维建图需求，提出并评估了两种配备Livox Mid-360固态激光雷达与LiDAR-惯性里程计（LIO）算法的球形建图系统，以解决球形机器人高动态运动对建图精度的影响问题。<br>
◆ 设计了两种互补的球形系统：一种轻量级无驱动设计，另一种带有内部摆驱动行走机构的驱动变体。<br>
◆ 两套系统均在资源受限硬件上运行LIO算法，并通过将生成的三维点云与真值地图对比来评估建图精度。<br>
◆ 实验结果表明，球形运动引入的高动态运动会显著降低现有先进LIO算法的性能。<br>
◆ 这种性能退化导致生成的地图全局不一致，并有时出现不可恢复的漂移。</p></td></tr>
<tr><td>2025.09.11</td><td><a href="https://arxiv.org/pdf/2509.09141">AEOS: Active Environment-aware Optimal Scanning Control for UAV LiDAR-Inertial Odometry in Complex Scenes</a> · <a href="https://kafeiyin00.github.io/AEOS/">代码</a><p>本文针对无人机紧凑型LiDAR视场受限且载荷不允许配置多传感器的问题，提出受猫头鹰主动感知启发的AEOS框架，将模型预测控制与强化学习混合用于自适应LiDAR扫描控制以提升LIO性能。<br>
◆ 采用MPC与RL混合架构：解析不确定性模型预测未来位姿可观测性以指导利用，轻量神经网络从全景深度表示学习隐式代价图以引导探索。<br>
◆ 构建基于点云的仿真环境，包含多场景真实LiDAR地图，支持可扩展训练与泛化，实现仿真到现实迁移。<br>
◆ 在仿真和真实环境中，相比固定速率、纯优化和纯学习基线，显著提升里程计精度，同时在机载计算约束下保持实时性能。</p></td></tr>
<tr><td>2025.09.11</td><td><a href="https://arxiv.org/pdf/2504.11580">RESPLE: Recursive Spline Estimation for LiDAR-Based Odometry</a> · <a href="https://github.com/ASIG-X/RESPLE">代码</a><p>本文针对LiDAR动态运动估计问题，提出一种基于B样条的递归贝叶斯估计框架RESPLE，实现连续时间6自由度运动估计。<br>
◆ 状态向量由递归的位置控制点和姿态控制点增量组成，通过改进的迭代扩展卡尔曼滤波高效估计，无需误差状态 formulation。<br>
◆ 基于该递归样条估计器构建了一套通用的直接LiDAR里程计方案，支持单/多LiDAR与IMU的灵活集成。<br>
◆ 在公开数据集和自采实验中进行广泛真实世界评估，覆盖多种传感器配置、平台和环境。<br>
◆ 与现有系统相比，RESPLE在保持实时效率的同时达到相当或更优的估计精度与鲁棒性。<br>
◆ 结果表明其在高度动态运动和复杂场景下表现突出，具备轻量灵活设计，有潜力成为多传感器运动估计的通用框架。</p></td></tr>
<tr><td>2025.09.10</td><td><a href="https://arxiv.org/pdf/2411.10546">The Oxford Spires Dataset: Benchmarking Large-Scale LiDAR-Visual Localisation, Reconstruction and Radiance Field Methods</a><p>本文针对大规模LiDAR-视觉定位、重建与辐射场方法缺乏统一评测基准的问题，发布了在牛津地标区域采集的多模态数据集及配套基准。<br>
◆ 使用自研多传感器感知单元（三台同步全局快门彩色相机、车载3D LiDAR和惯性传感器）采集数据，并以地面LiDAR扫描仪（TLS）毫米级精度三维模型作为真值。<br>
◆ 建立了定位、三维重建和新视角合成三类任务的评测基准，可评估SLAM、SfM、MVS以及NeRF和3D Gaussian Splatting等辐射场方法。<br>
◆ 定位真值通过将移动LiDAR扫描配准到TLS模型获得，三维重建则以TLS模型为真值进行评价。<br>
◆ 辐射场方法不仅在输入轨迹采样的位姿上评测，还在远离训练位姿的轨迹视点上评测，揭示了现有方法易过拟合训练位姿/图像、对序列外位姿泛化差的局限。<br>
◆ 实验表明辐射场方法在三维重建上不如使用相同视觉输入的MVS系统，数据集与基准旨在促进辐射场方法与SLAM系统的更好结合。</p></td></tr>
<tr><td>2025.09.06</td><td><a href="https://arxiv.org/pdf/2509.05740">Multi-LVI-SAM: A Robust LiDAR-Visual-Inertial Odometry for Multiple Fisheye Cameras</a><p>本文针对多鱼眼相机与激光雷达、惯性传感器融合中的状态估计精度与鲁棒性问题，提出Multi-LVI-SAM多相机激光-视觉-惯性里程计框架。<br>
◆ 提出全景视觉特征模型，将多相机观测统一为单一表示，实现多视角约束的全局几何优化与无缝回环检测，简化系统设计。<br>
◆ 提出外参补偿方法，解决各相机坐标系与全景模型坐标系不对齐导致的三三角化不一致问题，提升特征一致性与位姿估计精度。<br>
◆ 将全景视觉特征模型集成到基于因子图的紧耦合激光-视觉-惯性系统中，实现多传感器深度融合。<br>
◆ 公开数据集实验表明，该模型提升了多相机约束的质量与一致性，精度和鲁棒性优于现有多相机激光-视觉-惯性系统。</p></td></tr>
<tr><td>2025.08.20</td><td><a href="https://arxiv.org/pdf/2508.14554">EAROL: Environmental Augmented Perception-Aware Planning and Robust Odometry via Downward-Mounted Tilted LiDAR</a><p>针对开顶场景（如倒塌建筑、无顶迷宫）中无人机定位漂移与感知-规划耦合问题，本文提出EAROL框架，采用20°下倾安装的LiDAR配置，集成激光惯性里程计与分层轨迹-偏航优化算法。<br>
◆ 硬件创新：下倾LiDAR通过密集地面点云增强约束，同时提供前向环境感知用于动态障碍检测，实现硬件-算法协同设计。<br>
◆ 定位方法：紧耦合LIO系统采用迭代误差状态卡尔曼滤波（IESKF）结合动态运动补偿，在特征稀疏环境中实现高精度6-DoF定位。<br>
◆ 规划方法：环境增强的分层轨迹-偏航优化算法，平衡环境探索、目标跟踪精度与能量效率。<br>
◆ 实验结果：物理实验表明跟踪误差降低81%，感知覆盖率提升22%，室内迷宫与60米级户外场景中垂直漂移接近零。<br>
◆ 应用价值：为灾后搜救任务中无人机自主性提供鲁棒解决方案，并将开源软硬件包供社区使用。</p></td></tr>
<tr><td>2025.08.20</td><td><a href="https://arxiv.org/pdf/2508.14355">D$^2$-LIO: Enhanced Optimization for LiDAR-IMU Odometry Considering Directional Degeneracy</a><p>本文针对LiDAR惯性里程计在特征退化环境下状态估计不可靠的问题，提出了一种融合自适应抗离群点对应与扫描到子图配准策略的增强LIO框架。<br>
◆ 核心创新是提出自适应离群点剔除阈值，该阈值根据点到传感器距离和平台运动幅度动态调整，提升了特征匹配在不同条件下的鲁棒性。<br>
◆ 引入灵活的扫描到子图配准方法，利用IMU数据精化位姿估计，尤其在几何退化配置下有效改善配准效果。<br>
◆ 设计了一种新颖的加权矩阵，将IMU预积分协方差与扫描到子图过程导出的退化度量相融合，进一步提高定位精度。<br>
◆ 在室内外稀疏或退化特征环境中开展大量实验，结果表明该方法在鲁棒性和精度上均持续优于现有先进方法。</p></td></tr>
<tr><td>2025.08.20</td><td><a href="https://arxiv.org/pdf/2404.06926">Gaussian-LIC: Real-Time Photo-Realistic SLAM with Gaussian Splatting and LiDAR-Inertial-Camera Fusion</a> · <a href="https://github.com/APRIL-ZJU/Gaussian-LIC">代码</a><p>本文针对现有辐射场SLAM多局限于有界室内场景、依赖RGB-D或RGB传感器且在无界场景与剧烈运动、光照变化等恶劣条件下性能下降的问题，提出将高斯泼溅与LiDAR-惯性-相机SLAM紧耦合的实时照片级真实感SLAM方法Gaussian-LIC。<br>
◆ 紧耦合融合LiDAR、IMU与相机，实现通用场景下的鲁棒位姿估计与照片级真实感在线建图。<br>
◆ 结合图像三角化视觉点与LiDAR点初始化3D高斯，补偿LiDAR未观测区域。<br>
◆ 建模天空与变化的相机曝光，提升高质量渲染效果。<br>
◆ 纯C++与CUDA实现，并设计一系列加速策略实现在线高斯基场景表示的实时优化。<br>
◆ 实验表明方法在保持实时性的同时优于同类方案，且使用估计位姿的照片级真实感建图甚至超越所有使用特权真值位姿的对比方法。</p></td></tr>
<tr><td>2025.08.19</td><td><a href="https://arxiv.org/pdf/2508.14235">SLAM-based Safe Indoor Exploration Strategy</a><p>本文针对障碍物杂乱的平面空间中无法瞬时调整位姿的圆形足迹经典智能体，提出一种基于SLAM的安全室内探索策略，并采用自平衡双轮差速驱动系统进行实验验证。<br>
◆ 系统配备线性加速度计、角速度陀螺仪、3D-LiDAR和前置RGB-D相机，利用IMU与LiDAR执行RTAB-SLAM，相机用于回环检测。<br>
◆ 提出安全骨架探索方法，使智能体尽可能远离静态障碍物，并在探索过程中朝向空间中的开口方向行进。<br>
◆ 探索策略以智能体避障安全为最高优先级，其次才是对未探测空间的探索。<br>
◆ 通过ROS使能的移动智能体进行实验研究，展示了空间探索过程中的路径规划策略。</p></td></tr>
<tr><td>2025.08.15</td><td><a href="https://arxiv.org/pdf/2407.20465">A flexible framework for accurate LiDAR odometry, map manipulation, and localization</a> · <a href="https://github.com/MOLAorg/mola">代码</a><p>本文针对3D LiDAR SLAM与定位问题，提出以基于视图的地图（带时间戳传感器读数的位姿图）为地图基本表示的灵活框架，并实现无需编码的建图流程定义。<br>
◆ 核心主张是视图地图作为地图基础表示具有最大灵活性，可事后生成面向避障、实时定位等特定任务的任意度量地图。<br>
◆ 提出无需编码的建图框架，通过连接标准化可复用模块构建网络来定义建图流程，类似深度学习网络层连接方式。<br>
◆ 在类ICP优化器中紧耦合估计线速度与角速度向量，无需IMU即可在剧烈运动下保持鲁棒性。<br>
◆ 实验表明该方法优于或媲美先前SOTA LiDAR里程计系统，并能成功建图部分其他系统发散的困难序列。<br>
◆ 采用自适应配置无需改参数即适用于16至128线3D LiDAR，在83个序列、超250公里车载、手持、机载和四足数据集上 indoor/outdoor 广泛测试，并展示2D LiDAR与3D NDT类地图配置的灵活性，框架已开源。</p></td></tr>
<tr><td>2025.08.14</td><td><a href="https://arxiv.org/pdf/2411.07699">RINO: Accurate, Robust Radar-Inertial Odometry with Non-Iterative Estimation</a><p>本文针对恶劣天气下传统视觉与激光雷达里程计性能退化的问题，提出了一种基于自适应松耦合架构的非迭代雷达惯性里程计框架RINO。<br>
◆ 以ORORA为基线，改进了雷达关键点提取与运动畸变补偿，提升了前端雷达里程计的精度。<br>
◆ 提出基于自适应投票机制的位姿估计方法，在多项式时间内完成高效优化的同时量化雷达位姿估计的不确定性。<br>
◆ 将雷达模块的不确定性融入卡尔曼滤波框架的最大后验估计中，实现传感器实时运行状态的自适应融合，兼顾雷达全局鲁棒配准能力与动态不确定性建模。<br>
◆ 在公开数据集上相比基线方法，平移误差降低1.06%，旋转误差降低0.09°/100m，显著提升了精度。<br>
◆ 整体性能与当前最先进方法相当。</p></td></tr>
<tr><td>2025.08.01</td><td><a href="https://arxiv.org/pdf/2403.09596">Scalable Outdoors Autonomous Drone Flight with Visual-Inertial SLAM and Dense Submaps Built without LiDAR</a><p>本文针对户外非结构化复杂环境中微型无人机自主导航问题，提出一种仅依赖低成本轻量级被动视觉与惯性传感器的自主飞行系统，结合视觉惯性SLAM与体积占据子地图实现可扩展建图与路径规划。<br>
◆ 采用VI-SLAM提供精确的无人机状态估计，并耦合体积占据子地图系统构建可直接用于路径规划的可扩展建图框架。<br>
◆ 提出一种新颖的参考轨迹锚定方案，在VI-SLAM状态更新（包括回环检测引起的大幅更新）时以一致方式变形无人机跟踪的参考轨迹，保障导航安全。<br>
◆ 在真实和仿真的森林环境中进行充分验证，峰值速度达3 m/s，未出现任何碰撞或系统故障。<br>
◆ 据作者所知，这是首个在如此非结构化环境中仅用低成本被动视觉传感器并完全机载计算（含VI-SLAM）达到该性能水平的系统。</p></td></tr>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2507.23677">Stereo 3D Gaussian Splatting SLAM for Outdoor Urban Scenes</a><p>本文针对现有3DGS-SLAM系统主要面向室内且依赖主动深度传感器、难以适用于大规模室外场景的问题，提出了首个面向室外场景的双目3D高斯泼溅SLAM系统BGS-SLAM，仅使用RGB双目图像即可完成定位与建图。<br>
◆ 方法上无需LiDAR或主动传感器，仅依靠RGB双目图像对进行室外SLAM。<br>
◆ 利用预训练深度立体网络估计深度，引导3D高斯优化。<br>
◆ 采用多损失策略，同时提升几何一致性与视觉渲染质量。<br>
◆ 在多个数据集上的实验表明，BGS-SLAM在复杂室外环境中的跟踪精度与建图性能均优于其他基于3DGS的方案。</p></td></tr>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2507.23660">DuLoc: Life-Long Dual-Layer Localization in Changing and Dynamic Expansive Scenarios</a><p>论文针对LiDAR定位在长期环境变化与动态大范围场景中难以兼顾重复性、精度与适应性的问题，提出DuLoc——一种将LiDAR惯性里程计与离线地图定位紧耦合、并引入恒速运动模型抑制离群噪声的鲁棒定位方法。<br>
◆ 核心创新在于构建了先验全局地图与实时动态局部地图无缝融合的定位框架，可在无边界且持续变化的环境中实现稳定定位。<br>
◆ 方法上采用LiDAR惯性里程计与离线地图定位的紧耦合架构，并加入恒速运动模型以缓解真实场景中的离群噪声干扰。<br>
◆ 在超大规模港口场景中开展了真实实验，覆盖32台智能导引车、累计2856小时运行数据。<br>
◆ 实验结果表明该系统在大规模变化室外环境中优于其他先进LiDAR定位系统，验证了其长期鲁棒性与精度优势。</p></td></tr>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2507.19079">SmartPNT-MSF: A Multi-Sensor Fusion Dataset for Positioning and Navigation Research</a><p>本文针对现有定位导航数据集在传感器多样性和环境覆盖方面的不足，提出并构建了SmartPNT多源融合导航定位与姿态数据集，通过整合GNSS、IMU、相机和LiDAR等多传感器数据支持高精度导航研究。<br>
◆ 数据集融合GNSS、IMU、光学相机和LiDAR四种传感器数据，为多传感器融合与高精度导航研究提供丰富资源。<br>
◆ 完整记录了传感器配置、坐标系定义及相机和LiDAR标定流程，并建立标准化数据采集与处理框架以保证一致性和可扩展性。<br>
◆ 使用VINS-Mono和LIO-SAM等先进SLAM算法进行验证，证明了数据集在高级导航研究中的适用性。<br>
◆ 覆盖城市、校园、隧道和郊区等多种真实场景，为复杂环境下的导航技术研究提供有力工具。<br>
◆ 数据集公开可获取，旨在弥合传感器多样性、数据可获取性和环境代表性方面的差距，推动该领域创新。</p></td></tr>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2503.06891">AKF-LIO: LiDAR-Inertial Odometry with Gaussian Map by Adaptive Kalman Filter</a> · <a href="https://github.com/xpxie/AKF-LIO.git">代码</a><p>针对现有LIO系统依赖固定或人工调节的测量协方差、在传感器退化与噪声环境下性能不佳的问题，本文提出基于自适应卡尔曼滤波（AKF）的框架，动态估计LiDAR与IMU的时变噪声协方差以实现上下文感知的传感器置信度加权。<br>
◆ 提出AKF框架在线估计LiDAR和IMU测量噪声协方差，实现两传感器间的自适应置信度加权。<br>
◆ 在LiDAR退化时优先使用IMU数据，并抑制移动物体、噪声点云等不可靠输入的贡献。<br>
◆ 引入紧凑的基于高斯的地图表示，对环境平面性与空间噪声进行建模。<br>
◆ 设计相关配准策略，通过伪合并确保在森林等非结构化环境中仍能准确估计平面法向量。<br>
◆ 在动态场景和几何退化场景等多种环境中验证了鲁棒性，在所有MARS-LVIG序列上取得可靠定位结果，并在KITTI里程计基准上排名第8。</p></td></tr>
<tr><td>2025.07.28</td><td><a href="https://arxiv.org/pdf/2507.20516">Large-Scale LiDAR-Inertial Dataset for Degradation-Robust High-Precision Mapping</a><p>本文针对现有LIO系统在复杂真实场景中验证不足的问题，构建了一个大规模高精度LiDAR-惯性数据集，为退化鲁棒的高精度建图提供综合基准。<br>
◆ 数据集覆盖四种多样化的真实环境，面积从6万至75万平方米，包含长轨迹和复杂场景，弥补了现有数据集场景单一、规模有限的不足。<br>
◆ 采用自研背包式采集平台，集成多线LiDAR、工业级IMU和RTK-GNSS模块，实现了多传感器同步采集与灵活部署。<br>
◆ 真值生成融合了基于SLAM的优化与RTK-GNSS锚定，并通过倾斜摄影测量与RTK-GNSS联合验证轨迹精度，保证了真值的高可靠性。<br>
◆ 该数据集为评估LIO系统在实际高精度建图场景中的泛化能力提供了全面基准，填补了大规模退化场景验证的空白。</p></td></tr>
<tr><td>2025.07.25</td><td><a href="https://arxiv.org/pdf/2502.11486">Anti-Degeneracy Scheme for Lidar SLAM based on Particle Filter in Geometry Feature-Less Environments</a><p>本文针对粒子滤波激光雷达SLAM在几何特征匮乏场景下因约束不足导致精度严重下降的问题，提出一种基于深度学习的抗退化系统。<br>
◆ 设计尺度不变的线性映射将连续空间坐标转换为离散索引，并提出基于高斯模型的数据增强方法，有效缓解粒子数量变化对特征分布的影响。<br>
◆ 构建结合ResNet与Transformer的退化检测模型，通过审视粒子群分布识别退化状态。<br>
◆ 设计自适应抗退化策略，在重采样过程中进行融合与扰动以提供丰富准确的位姿优化初值，并采用粗细匹配的分层位姿优化，根据退化程度自适应调整优化频率与传感器可信度，增强全局最优位姿搜索能力。<br>
◆ 通过消融实验验证了模型最优性以及图像矩阵方法与GPU对计算时间的改进，并通过仿真与真实实验验证了系统在不同场景下的性能。</p></td></tr>
<tr><td>2025.07.24</td><td><a href="https://arxiv.org/pdf/2507.18317">AF-RLIO: Adaptive Fusion of Radar-LiDAR-Inertial Information for Robust Odometry in Challenging Environments</a><p>本文针对烟雾、隧道和恶劣天气等复杂环境下单一传感器里程计性能退化的问题，提出AF-RLIO自适应融合4D毫米波雷达、LiDAR、IMU和GPS的鲁棒里程计方法。<br>
◆ 预处理模块利用雷达数据辅助LiDAR剔除动态点，并判断LiDAR环境退化程度。<br>
◆ 动态感知多模态里程计选择合适的点云进行扫描到地图匹配，并通过迭代误差状态卡尔曼滤波与IMU紧耦合。<br>
◆ 因子图优化模块平衡里程计与GPS权重，构建位姿图进行优化。<br>
◆ 在数据集和真实机器人环境中评估，在烟雾和隧道等挑战性条件下优于现有方法。</p></td></tr>
<tr><td>2025.07.17</td><td><a href="https://arxiv.org/pdf/2502.19242">BEV-LIO(LC): BEV Image Assisted LiDAR-Inertial Odometry with Loop Closure</a> · <a href="https://github.com/HxCa1/BEV-LIO-LC">代码</a><p>本论文提出BEV-LIO(LC)框架，旨在解决激光雷达惯性里程计中几何配准与闭环检测难以兼顾效率与精度的问题，通过将激光点云投影为BEV图像并结合CNN特征提取实现高效匹配与闭环。<br>
◆ 通过点密度归一化将LiDAR点云投影为BEV图像，实现高效特征提取与匹配。<br>
◆ 采用轻量级CNN从BEV图像中提取局部与全局描述子，局部描述子配合FAST关键点构建重投影误差，全局描述子用于闭环检测。<br>
◆ 将重投影误差最小化与点到面配准统一集成于迭代扩展卡尔曼滤波(iEKF)中。<br>
◆ 后端利用全局描述子构建KD树索引的关键帧数据库进行闭环检测，检测到闭环后由RANSAC计算粗变换作为ICP初值，精化变换后与里程计因子一同加入因子图以提升全局一致性。<br>
◆ 在多种LiDAR类型和场景下的实验表明，该方法优于现有先进方法，取得有竞争力的定位精度。</p></td></tr>
<tr><td>2025.07.14</td><td><a href="https://arxiv.org/pdf/2507.10376">Raci-Net: Ego-vehicle Odometry Estimation in Adverse Weather Conditions</a><p>本文针对自动驾驶在雨雪、光照变化等恶劣天气下视觉等感知传感器性能退化导致里程计精度下降的问题，提出Raci-Net，一种融合视觉、惯性测量单元与毫米波雷达数据的深度学习运动估计模型。<br>
◆ 采用先进的传感器融合技术，根据当前环境状况动态调整各传感器的贡献权重。<br>
◆ 利用毫米波雷达在恶劣天气下的鲁棒性，补偿视觉传感器在低能见度条件下的局限性。<br>
◆ 系统探索了基于雷达的里程计最新进展，验证雷达作为位姿估计系统关键组件的价值。<br>
◆ 在Boreas数据集上进行实验，结果表明模型在清晰和退化环境下均具备良好的鲁棒性与有效性。<br>
◆ 相比现有方法在常见技术故障下表现良好但对天气因素敏感，本方法显著提升了恶劣环境下的里程计估计精度与可靠性。</p></td></tr>
<tr><td>2025.07.11</td><td><a href="https://arxiv.org/pdf/2507.08364">Towards Robust Sensor-Fusion Ground SLAM: A Comprehensive Benchmark and A Resilient Framework</a><p>针对地面SLAM在挑战性场景下鲁棒性不足及缺乏标准化评估基准的问题，本文提出M3DGR数据集与Ground-Fusion++弹性多传感器融合框架。<br>
◆ 构建M3DGR传感器丰富基准数据集，系统性地引入视觉挑战、LiDAR退化、车轮打滑和GNSS拒止等退化模式。<br>
◆ 在M3DGR上对40个SLAM系统进行全面评估，揭示其在真实挑战条件下的鲁棒性与局限性。<br>
◆ 提出模块化多传感器融合框架Ground-Fusion++，耦合GNSS、RGB-D、LiDAR、IMU和轮式里程计实现自适应传感器选择。<br>
◆ 实验表明Ground-Fusion++在多种退化场景下均表现出鲁棒性能，有效应对传感器失效与环境变化。</p></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.04321">Lidar Variability: A Novel Dataset and Comparative Study of Solid-State and Spinning Lidars</a><p>本文针对固态与旋转式激光雷达缺乏统一对比数据集、尤其缺少 dome 形 Mid-360 与其他雷达并列评测的问题，构建了包含多类型雷达的新数据集并开展基准比较研究。<br>
◆ 数据集涵盖低成本固态雷达 Livox Avia、dome 形 Mid-360 以及高端旋转式 Ouster OS 系列，填补了现有数据集不含 dome 形雷达的空白。<br>
◆ 在无 IMU 辅助的里程计条件下，对多种最先进 SLAM 算法在该异构传感器数据上进行基准评测，揭示了低成本固态与高端旋转雷达的性能差异。<br>
◆ 定量分析了点到点、点到面及混合配准方法在室内外点云数据上的表现。<br>
◆ 为跨异构激光雷达平台的 SLAM 与三维重建研究提供了基础参考。</p></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.04311">Vibration-aware Lidar-Inertial Odometry based on Point-wise Post-Undistortion Uncertainty</a><p>本文针对高速地面机器人在非结构化地形上产生剧烈高频振动导致激光雷达扫描畸变、现有去畸变方法难以兼顾精度与效率的问题，提出了一种基于逐点去畸变后不确定性的振动感知激光雷达惯性里程计方法。<br>
◆ 首次建模了线振动与角振动引起的去畸变误差，并为每个点赋予去畸变后不确定性。<br>
◆ 利用该不确定性指导点到地图匹配，构建不确定性感知残差，并通过迭代卡尔曼滤波更新里程计状态。<br>
◆ 在多个公开数据集及自采数据上进行了振动平台与移动平台实验。<br>
◆ 实验结果表明，在激光雷达经历剧烈振动时，该方法性能优于其他对比方法。</p></td></tr>
<tr><td>2025.07.02</td><td><a href="https://arxiv.org/pdf/2506.09548">Tightly-Coupled LiDAR-IMU-Leg Odometry with Online Learned Leg Kinematics Incorporating Foot Tactile Information</a> · <a href="https://takuokawara.github.io/RAL2025_project_page/">代码</a><p>本文针对无特征环境和可变形地形下四足机器人里程计易失效的问题，提出紧耦合LiDAR-IMU-腿里程计方法，核心是引入在线学习的神经腿运动学模型。<br>
◆ 该神经腿运动学模型融合足底触觉信息（足部反作用力），隐式表达机器人与地面间的非线性动力学关系。<br>
◆ 模型支持在线训练，可自适应机器人负载变化（如配送、运输任务）和不同地形条件。<br>
◆ 提出神经自适应腿里程计因子及基于模型运动预测的在线不确定性估计，在统一因子图中联合优化模型在线训练与里程计估计，保证二者一致性。<br>
◆ 在沙地（无特征且地形可变形）和校园（沥青、砾石、草地等多种地形）两类挑战场景中开展真实四足机器人实验。<br>
◆ 实验结果表明，融合神经腿运动学模型的里程计性能优于现有先进方法。</p></td></tr>
<tr><td>2025.06.26</td><td><a href="https://arxiv.org/pdf/2506.21077">CURL-SLAM: Continuous and Compact LiDAR Mapping</a><p>本文针对传统LiDAR SLAM点云地图存储量大、难以兼顾连续性与紧凑性的问题，提出利用CURL球谐隐式表示构建可更新、可定位的连续紧凑地图范式CURL-SLAM。<br>
◆ 基于CURL球谐隐式编码生成紧凑三维地图，支持可变密度的连续重建，并在回环闭合后实现全局地图一致性。<br>
◆ 不同于主流ICP LiDAR里程计，CURL-SLAM为CURL定制了独特的位姿估计优化问题，并扩展至局部Bundle Adjustment，实现位姿精化与地图修正同步进行。<br>
◆ 实验表明CURL-SLAM达到当前最优的三维建图质量，LiDAR轨迹精度具竞争力。<br>
◆ 在CPU上实现传感器速率实时性能（10 Hz）。<br>
◆ 作者将向社区开源CURL-SLAM实现。</p></td></tr>
<tr><td>2025.06.26</td><td><a href="https://arxiv.org/pdf/2405.09780">EFEAR-4D: Ego-Velocity Filtering for Efficient and Accurate 4D radar Odometry</a> · <a href="https://github.com/CLASS-Lab/EFEAR-4D">代码</a><p>本文针对极端天气下传统传感器里程计易失效的问题，提出EFEAR-4D，一种无需学习的4D毫米波雷达里程计方法，利用多普勒速度信息实现高精度自车速度估计与位姿推算。<br>
◆ 精细利用多普勒速度信息进行鲁棒的自车速度估计，为里程计提供高精度先验初值。<br>
◆ 通过动态物体剔除与有效的区域化特征提取，增强对点云稀疏性和噪声的鲁棒性。<br>
◆ 在兩個公开4D雷达数据集上验证，在多种条件下均达到当前最优的可靠性与定位精度。<br>
◆ 采集了同一路线但不同雷达安装高度的数据集，揭示了雷达高度对点云质量的显著影响，为实际部署提供重要参考。<br>
◆ 方法与数据集将开源，代码与数据即将发布于 https://github.com/CLASS-Lab/EFEAR-4D 。</p></td></tr>
<tr><td>2025.06.23</td><td><a href="https://arxiv.org/pdf/2506.18583">PG-LIO: Photometric-Geometric fusion for Robust LiDAR-Inertial Odometry</a> · <a href="https://github.com/ntnu-arl/mimosa">代码</a><p>针对传统激光惯性里程计在几何结构缺失场景下易退化失效的问题，本文提出PG-LIO，一种融合激光雷达光度与几何信息及IMU惯性约束的实时鲁棒LIO方法。<br>
◆ 将光度信息、几何信息与IMU约束统一集成到滑动窗口因子图中进行实时优化。<br>
◆ 方法能够同时利用激光雷达采样的几何结构与光度（强度）信息，弥补单一几何约束在自相似环境下的不足。<br>
◆ 在几何结构良好的场景中精度与当前最优LIO方法相当，在退化场景中显著优于现有方法（包括同样融合强度的方法）。<br>
◆ 在几何自相似的隧道中以平均7.5m/s（最高10.8m/s）飞行1km的有人驾驶空中轨迹上仅产生约1m漂移。<br>
◆ 作者承诺开源代码以惠及社区。</p></td></tr>
<tr><td>2025.06.21</td><td><a href="https://arxiv.org/pdf/2506.17775">Optimizing Exploration with a New Uncertainty Framework for Active SLAM Systems</a><p>本文针对Active SLAM中智能体轨迹影响地图估计精度的问题，提出基于不确定性地图（UM）的概率建模方法，以优化探索规划与停止条件。<br>
◆ 提出不确定性地图（UM），用概率分布刻画地图中不确定区域，并据此定义不确定性前沿（UF）作为探索-利用目标与潜在停止准则。<br>
◆ 引入基于KL散度的符号相对熵（SiREn），同时度量覆盖度与不确定性，通过易理解的参数平衡探索与利用。<br>
◆ 方法不依赖特定SLAM配置，兼容相机、LiDAR及多传感器融合等多种传感器类型。<br>
◆ 结合UF规划系统，使智能体能够自主探索开放空间，该行为在以往Active SLAM文献中未见报道。<br>
◆ 代码以ROS节点形式开源，生成数据公开可用，便于复现、验证与推广。</p></td></tr>
<tr><td>2025.06.19</td><td><a href="https://arxiv.org/pdf/2506.18844">Reproducible Evaluation of Camera Auto-Exposure Methods in the Field: Platform, Benchmark and Lessons Learned</a> · <a href="https://github.com/norlab-ulaval/TFR24">代码</a><p>本文针对自动曝光方法因依赖环境且传统在线评测导致实验不可复现的问题，提出基于图像模拟器的离线可复现评测方法，并构建BorealHDR多曝光立体数据集及其扩展。<br>
◆ 利用可在任意曝光时间生成图像的模拟器，结合BorealHDR数据集实现离线评测，模拟图像与真值图像的RMSE低于1.78%。<br>
◆ 数据集覆盖59条轨迹、13.4公里，包含不同时段重复采集以评估光照变化影响，并提供激光惯性里程计位姿地图与GNSS数据。<br>
◆ 对八种自动曝光方法进行基准测试，结论是经典自动曝光方法仍是该领域最佳表现者。<br>
◆ 详细公开背包采集平台的硬件、电气组件与性能规格，并分享在25公里以上多环境部署中获得的经验教训。<br>
◆ 代码与数据集在线公开，支持可复现研究。</p></td></tr>
<tr><td>2025.06.19</td><td><a href="https://arxiv.org/pdf/2506.15983">A Low-Cost Portable Lidar-based Mobile Mapping System on an Android Smartphone</a> · <a href="https://github.com/OSUPCVLab/marslogger_android/releases/tag/v2.1">代码</a><p>本文针对现有移动建图方案成本高或精度受限的问题，提出一种基于Android智能手机的低成本便携式激光雷达移动建图系统。<br>
◆ 系统集成激光雷达单元、Android智能手机与RTK-GNSS杆，总物料成本低于2000美元，重量约1公斤，兼顾经济性与便携性。<br>
◆ 在Android平台用NDK实现激光雷达惯性里程计，并同步记录激光雷达、广角相机、IMU与GNSS多传感器数据。<br>
◆ 论文详细介绍了系统设计、多传感器标定与时间同步方法。<br>
◆ 对系统的跟踪与建图性能进行了实验评估。<br>
◆ 系统设计与软件已开源发布，便于社区复现与后续研究。</p></td></tr>
<tr><td>2025.06.13</td><td><a href="https://arxiv.org/pdf/2505.04438">Do We Still Need to Work on Odometry for Autonomous Driving?</a><p>本文质疑自动驾驶领域是否仍需深入研究里程计，并提出仅直接积分轮速编码器与陀螺仪偏航角速度的最简OG里程计算法来评估其精度。<br>
◆ 方法要点：OG里程计仅融合轮式编码器数据与陀螺仪偏航率测量，计算开销极低，无需复杂传感器配置。<br>
◆ 实验结果表明，OG里程计在多数场景下可超越当前最先进的雷达-惯性SE(2)里程计，且计算成本仅为其一小部分。<br>
◆ 在Boreas排行榜上，OG里程计以0.20%的相对平移误差位居榜首，优于第二名的0.26%。<br>
◆ 激光雷达-惯性方法虽精度更高，但计算负载比OG里程计高出三个数量级。<br>
◆ 通过暴风雪中不同驾驶行为的数据故意违反无滑移假设进行极限测试，发现需要相当严重的打滑才会导致OG里程计位姿估计不理想。</p></td></tr>
<tr><td>2025.06.11</td><td><a href="https://arxiv.org/pdf/2506.09583">VAULT: A Mobile Mapping System for ROS 2-based Autonomous Robots</a><p>本文针对农业与林业等室外场景中自主机器人难以实时定位与一致建图的问题，提出基于ROS 2的移动测绘系统VAULT原型，通过多传感器融合实现室内外鲁棒定位。<br>
◆ 融合GNSS、视觉惯性里程计、IMU数据与扩展卡尔曼滤波，生成可靠的3D里程计。<br>
◆ 引入视觉SLAM进一步提升定位精度，并构建完整的三维点云地图。<br>
◆ 系统基于ROS 2架构搭建，集成多种传感器以兼顾室内外定位需求。<br>
◆ 为自主移动机器人提供兼顾精度与鲁棒性的室外定位与建图综合解决方案。</p></td></tr>
<tr><td>2025.06.09</td><td><a href="https://arxiv.org/pdf/2506.08061">Adaptive Per-Tree Canopy Volume Estimation Using Mobile LiDAR in Structured and Unstructured Orchards</a><p>本文针对移动LiDAR在结构化与非结构化果园中难以实时、自适应估计单棵树冠体积的问题，提出融合LiDAR-惯性里程计、自适应分割与几何重建的实时处理管线。<br>
◆ 方法不依赖静态扫描或假设果园结构均匀，可适应不同田间几何形态。<br>
◆ 采用DBSCAN与谱聚类相结合的混合聚类策略，实现稳健的单树分割。<br>
◆ 在开心果和巴旦木两个商业果园验证，单树分割成功率分别为93%和80%。<br>
◆ 估计的树冠体积与无人机-derived体积估计高度一致。<br>
◆ 推动了结构多样果园环境下可扩展、非侵入式的树木监测。</p></td></tr>
<tr><td>2025.05.30</td><td><a href="https://arxiv.org/pdf/2407.07589">MSC-LIO: An MSCKF-Based LiDAR-Inertial Odometry with Same-Plane Cluster Tracking</a><p>本文针对LiDAR惯性里程计中MSCKF框架研究不足的问题，提出了一种基于MSCKF的紧耦合LiDAR惯性里程计MSC-LIO，并设计了同平面聚类跟踪与时间延迟估计方法。<br>
◆ 提出高效LiDAR同平面聚类（LSPC）跟踪方法，无需显式特征提取即可实现帧间数据关联。<br>
◆ 基于跟踪的LSPC构建多状态约束测量模型，将MSCKF框架成功引入LiDAR里程计。<br>
◆ 提出基于点速度的LiDAR-IMU时间延迟（LITD）估计方法，可由LSPC跟踪直接推导。<br>
◆ 在公开数据集和真实环境中验证，精度与效率均优于现有先进方法。<br>
◆ 消融实验表明数据关联效率提升近3倍，LITD估计准确有效，且算法在边缘设备上实现了优异的实时性能。</p></td></tr>
<tr><td>2025.05.28</td><td><a href="https://arxiv.org/pdf/2408.05719">MR-ULINS: A Tightly-Coupled UWB-LiDAR-Inertial Estimator with Multi-Epoch Outlier Rejection</a><p>本文针对UWB受系统测距误差和非视距信号影响导致定位鲁棒性下降的问题，提出在MSCKF框架下紧耦合UWB测距、LiDAR帧间和IMU测量的UWB-LiDAR-惯性估计器MR-ULINS。<br>
◆ 对时钟漂移、天线相位中心偏移等系统测距误差进行精确建模，并在线上估计与补偿。<br>
◆ 利用LIO的相对精度提出多历元UWB非视距异常值剔除算法，通过滑动窗口内所有测距测量的一致性检验来剔除NLOS。<br>
◆ 在严重NLOS干扰的复杂室内环境中实现约0.1米的定位精度。<br>
◆ 消融实验表明在线误差估计和多历元异常值剔除能有效提升定位精度。<br>
◆ 在LiDAR退化场景和基站稀疏的UWB挑战条件下仍保持高精度与鲁棒性。</p></td></tr>
<tr><td>2025.05.16</td><td><a href="https://arxiv.org/pdf/2505.10847">Robust 2D lidar-based SLAM in arboreal environments without IMU/GNSS</a><p>本文针对林果环境中树冠遮挡GNSS信号、现有SLAM难以稳定工作的问题，提出一种无需IMU/GNSS、仅基于2D激光雷达的鲁棒SLAM方法。<br>
◆ 方法核心是利用改进豪斯多夫距离（MHD）度量实现扫描匹配，无需复杂特征提取即可获得高精度、鲁棒的位姿估计。<br>
◆ 相比3D激光雷达方案，该方法处理与存储需求更低、成本更具优势，适合农业移动机器人部署。<br>
◆ 在公开数据集上采用多种指标验证鲁棒性，并与A-LOAM等先进算法对比。<br>
◆ 实验结果显示，所提方法的位置误差和角度误差更低，在GNSS拒止环境下保持更高精度与韧性。<br>
◆ 工作为精准农业中挑战性户外环境下的可靠自主导航提供了新途径。</p></td></tr>
<tr><td>2025.05.13</td><td><a href="https://arxiv.org/pdf/2505.08388">MDF: Multi-Modal Data Fusion with CNN-Based Object Detection for Enhanced Indoor Localization Using LiDAR-SLAM</a><p>本文针对GPS缺失的室内环境定位精度不足问题，提出一种融合2D LiDAR与IMU的手持室内定位系统，并结合CNN目标检测与Cartographer SLAM提升定位性能。<br>
◆ 系统采用2D LiDAR与IMU集成方案，相比3D LiDAR具备快速处理、低成本可扩展和实时适应优势。<br>
◆ 引入CNN驱动的目标检测框架，增强在杂乱或动态环境中的建图与定位鲁棒性。<br>
◆ 基于ROS中的Cartographer SLAM进行优化，显著降低绝对轨迹误差达21.03%。<br>
◆ 平均x位置误差为-0.884米（括号内为1.976米），定位精度优于SC-ALOAM等现有方法。<br>
◆ CNN目标检测的集成使系统性能超越现有方法26.09%，适用于应急响应、自主导航和工业自动化等场景。</p></td></tr>
<tr><td>2025.05.05</td><td><a href="https://arxiv.org/pdf/2505.02598">LiDAR-Inertial SLAM-Based Navigation and Safety-Oriented AI-Driven Control System for Skid-Steer Robots</a><p>本文针对滑移转向轮式移动机器人导航控制中AI与随机技术集成及安全标准约束的难题，提出了一套全组件实时执行的集成化导航与控制框架。<br>
◆ 采用LiDAR-惯性SLAM算法实现机器人在已建地图中的实时位姿估计，为后续控制提供精确定位基础。<br>
◆ 设计路径跟踪控制系统，根据当前位姿与期望位姿生成期望线速度与角速度指令，并通过逆运动学转化为左右两侧速度指令。<br>
◆ 提出鲁棒AI驱动控制（RAID），将径向基函数网络与新型自适应算法结合，使轮内驱动系统精确跟踪各侧运动指令。<br>
◆ RAID控制将AI生成的跟踪性能约束在预设的超调量和稳态误差限内，同时补偿建模误差、未知RBF权重和外部力，保障鲁棒性与系统稳定性。<br>
◆ 在重达4,836 kg的滑移转向机器人软地形实验中验证了所提框架的有效性与综合性能。</p></td></tr>
<tr><td>2025.05.02</td><td><a href="https://arxiv.org/pdf/2505.00995">Optimizing Indoor Farm Monitoring Efficiency Using UAV: Yield Estimation in a GNSS-Denied Cherry Tomato Greenhouse</a><p>针对温室大棚中地面机器人受基础设施限制、传感器布置困难和作业效率低的问题，本文提出一种搭载RGB-D相机、3D LiDAR和IMU的轻量级无人机系统，用于GNSS拒止环境下的樱桃番茄产量估计。<br>
◆ 采用LiDAR-惯性里程计算法实现无GNSS环境下的精确导航定位。<br>
◆ 利用3D多目标跟踪算法对樱桃番茄进行计数与重量估计。<br>
◆ 在采摘行数据集上，13.2米飞行仅用10.5秒，计数准确率达94.4%，重量估计准确率达87.5%。<br>
◆ 在生长行数据集上针对遮挡未成熟果实进行定性跟踪分析，并指出未来感知改进方向。<br>
◆ 实验结果验证了无人机在商业温室中高效执行机器人产量估计的潜力。</p></td></tr>
<tr><td>2025.04.29</td><td><a href="https://arxiv.org/pdf/2504.20615">Multi-Sensor Fusion for Quadruped Robot State Estimation using Invariant Filtering and Smoothing</a><p>本文针对四足机器人基于本体感知的状态估计易产生位置漂移（尤其是z轴）的问题，提出基于不变扩展卡尔曼滤波（InEKF）与不变平滑器（IS）的多传感器融合框架E-InEKF和E-IS，融合运动学、IMU、LiDAR与GPS数据。<br>
◆ 推导了满足群仿射性质的观测模型，将LiDAR里程计与GPS观测统一集成到InEKF和IS框架中。<br>
◆ LiDAR里程计通过并行线程上的ICP配准引入，保持了本体感知状态估计的计算效率。<br>
◆ 在KAIST HOUND2机器人上开展室内外实验，与LIO-SAM、FAST-LIO2等LiDAR里程计方法对比，相对位置误差更低。<br>
◆ 绝对轨迹误差显著降低，室内提升最高28%，室外提升最高40%。<br>
◆ 对比了E-InEKF与E-IS的计算效率与精度，为该融合框架的工程选型提供依据。</p></td></tr>
<tr><td>2025.04.29</td><td><a href="https://arxiv.org/pdf/2504.20380">LPVIMO-SAM: Tightly-coupled LiDAR/Polarization Vision/Inertial/Magnetometer/Optical Flow Odometry via Smoothing and Mapping</a> · <a href="https://github.com/junxiaofanchen/LPVIMO-SAM">代码</a><p>该论文提出LPVIMO-SAM框架，旨在解决LiDAR退化、低纹理及特征稀缺环境下高精度鲁棒实时状态估计与建图问题，通过紧耦合融合LiDAR、偏振视觉、惯性单元、磁力计和光流实现。<br>
◆ 框架由偏振视觉-惯性子系统与LiDAR/惯性/磁力计/光流子系统两部分组成，实现多传感器紧耦合融合。<br>
◆ 利用偏振视觉提取场景偏振信息，增强视觉/惯性里程计在低特征低纹理场景下的鲁棒性。<br>
◆ 磁力计获取航向角，光流获取速度与高度，并设计磁力计航向先验因子、光流速度观测因子和高度观测因子，通过因子图优化消除LiDAR/惯性里程计的累积误差。<br>
◆ 当两个子系统之一失效时仍能保持稳定定位，扩展了在LiDAR退化、低纹理和低特征环境中的适用性。</p></td></tr>
<tr><td>2025.04.29</td><td><a href="https://arxiv.org/pdf/2504.20339">DRO: Doppler-Aware Direct Radar Odometry</a> · <a href="https://github.com/utiasASRL/dro">代码</a><p>本文针对旋转调频连续波雷达提出一种新的SE(2)里程计方法DRO，通过直接法扫描到局部地图配准实现无需特征提取的雷达里程计。<br>
◆ 方法直接利用全部雷达强度信息进行扫描到局部地图配准，无需特征或点云提取，并估计局部连续轨迹，同时补偿运动畸变和多普勒畸变。<br>
◆ 当雷达调制模式可观测径向多普勒速度时，引入额外的多普勒约束以改进速度估计，使里程计在几何特征匮乏场景（如无特征隧道）中仍能工作。<br>
◆ 在Boreas和MulRan公开数据集及自采车载数据共超过250km道路上验证，借助陀螺仪平均相对平移误差达0.26%，优于现有方法。<br>
◆ 在具备合适多普勒调制模式的数据上，相似环境中的平移误差降至0.18%。<br>
◆ 另用移动机器人在越野环境采集1.5小时数据验证了方法的多场景适用性，并公开了实时实现代码。</p></td></tr>
<tr><td>2025.04.28</td><td><a href="https://arxiv.org/pdf/2504.19654">Transformation &amp; Translation Occupancy Grid Mapping: 2-Dimensional Deep Learning Refined SLAM</a><p>本文针对2D LiDAR SLAM在大型复杂环境中因里程计漂移和位姿估计误差导致占据栅格地图质量差的问题，提出Transformation &amp; Translation Occupancy Grid Mapping（TT-OGM）方法，将3D SLAM中的精确鲁棒位姿估计技术适配到2D场景，并利用生成对抗网络（GAN）抑制误差以提升地图质量。<br>
◆ 将3D SLAM中的准确鲁棒位姿估计技术迁移并适配到2D SLAM中，缓解动态运动与估计过程带来的噪声和误差。<br>
◆ 引入GAN进行SLAM误差校正，改善占据栅格地图噪声大、不清晰的问题。<br>
◆ 提出基于深度强化学习（DRL）的新型数据生成方法，构建足够大的数据集用于训练GAN。<br>
◆ 在拉夫堡大学采集的数据上实现实时SLAM运行验证。<br>
◆ 在多个公开大规模复杂2D占据栅格地图上验证了方法的泛化能力，生成的地图在质量、精度和可靠性上远超现有SLAM算法。</p></td></tr>
<tr><td>2025.04.23</td><td><a href="https://arxiv.org/pdf/2504.16346">Road Similarity-Based BEV-Satellite Image Matching for UGV Localization</a><p>针对GNSS拒止越野环境下无人地面车辆自主定位难题，本文提出一种基于道路相似空间的BEV感知图像与卫星地图匹配定位方法。<br>
◆ 构建鲁棒的激光雷达-惯性里程计系统，并融合激光雷达与图像数据生成车辆局部BEV感知图像，有效缓解地面视角与卫星地图间的显著视角差异。<br>
◆ 将BEV图像与卫星地图投影至道路相似空间，通过归一化互相关计算匹配得分，实现跨视角图像匹配。<br>
◆ 采用粒子滤波器估计车辆位姿的概率分布，完成高精度定位。<br>
◆ 在10公里长距离测试中定位稳定无发散，平均横向误差仅0.89米，平均平面欧氏误差3.41米。<br>
◆ 夜间条件下仍保持准确稳定的全局定位，验证了方法的鲁棒性与适应性。</p></td></tr>
<tr><td>2025.04.23</td><td><a href="https://arxiv.org/pdf/2407.08907">Tightly-Coupled LiDAR-IMU-Wheel Odometry with an Online Neural Kinematic Model Learning via Factor Graph Optimization</a><p>本文针对LiDAR在隧道、长直走廊等几何特征稀疏环境中点云退化，以及轮式机器人（尤其是滑移转向机器人）运动学模型存在非线性轮滑移和地形依赖误差的问题，提出一种融合神经网络在线学习的LiDAR-IMU-轮式里程计紧耦合算法。<br>
◆ 提出在因子图上与机器人状态一起在线训练神经网络，使学习到的运动学模型能适应当前地形条件。<br>
◆ 将神经网络在线训练与LiDAR-IMU-轮式里程计统一在同一因子图中联合求解，保持所有约束的一致性。<br>
◆ 实验验证所提网络能适应变化环境，在不同环境中实现准确里程计估计。<br>
◆ 实验确认该算法对点云退化和运动学模型非线性（如漂移导致的大轮滑移）具有鲁棒性。</p></td></tr>
<tr><td>2025.04.02</td><td><a href="https://arxiv.org/pdf/2504.01451">Dynamic Initialization for LiDAR-inertial SLAM</a><p>本文针对LiDAR-inertial SLAM在机器人运动状态下难以快速可靠初始化的问题，提出了一种鲁棒快速的动态初始化方法D-LI-Init，通过迭代对齐LiDAR里程计与IMU测量实现系统初始化。<br>
◆ 该方法将LiDAR与陀螺仪在ESIKF框架内紧耦合，利用陀螺仪补偿点云旋转畸变，并在迭代更新阶段补偿平移畸变，输出LiDAR-陀螺仪里程计以增强可靠性。<br>
◆ 该方法不要求平台静止，无论机器人运动还是静止均可完成初始化，且不受特定运动模式限制。<br>
◆ 在公开数据集和真实环境实验表明，D-LI-Init可有效适用于车辆、手持设备和无人机等多种平台。<br>
◆ 作者已开源代码和测试数据集以惠及研究社区。</p></td></tr>
<tr><td>2025.03.29</td><td><a href="https://arxiv.org/pdf/2503.23199">Incorporating GNSS Information with LIDAR-Inertial Odometry for Accurate Land-Vehicle Localization</a><p>本文针对视觉与激光雷达里程计在高速场景下无法恢复定位状态且易累积漂移的问题，提出一种融合多传感器信息的激光雷达定位框架，实现三维点云地图中的高精度鲁棒定位。<br>
◆ 将全局信息与基于激光雷达的里程计相结合，对定位状态进行优化。<br>
◆ 利用离线点云地图作为先验知识，提升系统鲁棒性并支持快速重定位。<br>
◆ 提出一种新型配准方法，加快收敛速度。<br>
◆ 在多个不同数据集的不同地图上进行测试，相比其他定位算法具有更高的鲁棒性和精度。</p></td></tr>
<tr><td>2025.03.27</td><td><a href="https://arxiv.org/pdf/2503.12101">MUSE: A Real-Time Multi-Sensor State Estimator for Quadruped Robots</a><p>本文针对四足机器人导航中状态估计精度与实时性不足的问题，提出多传感器状态估计器MUSE，融合IMU、编码器、相机和LiDAR数据实现鲁棒的位姿与运动估计。<br>
◆ 方法上在前期工作基础上扩展，集成多类机载传感器，可在打滑等困难场景下提供全面可靠的估计。<br>
◆ 在Unitree Aliengo机器人上验证，成功闭合运动控制回路，适应打滑和不平地形。<br>
◆ 与Pronto和VILENS基准对比，平移误差分别降低67.6%和26.7%。<br>
◆ 在旋转误差和频率上优于LiDAR惯性里程计DLIO，本体感知版本P-MUSE的绝对轨迹误差较TSIF降低45.9%。</p></td></tr>
<tr><td>2025.03.25</td><td><a href="https://arxiv.org/pdf/2503.19506">MM-LINS: a Multi-Map LiDAR-Inertial System for Over-Degenerate Environments</a><p>本文针对人群遮挡、塑料袋干扰和烟雾导致LiDAR稀疏等过退化场景下地图漂移问题，首次提出多地图LiDAR惯性系统MM-LINS。<br>
◆ 前端采用迭代误差状态卡尔曼滤波进行状态估计，并引入可靠的退化检测评估策略。<br>
◆ 检测到过退化时将当前活动地图存为休眠地图，并通过动态初始化方法持续尝试构建新地图，确保离开退化后成功初始化。<br>
◆ 后端利用Scan Context描述子检测地图间相似性，识别与活动地图有共同区域的休眠地图。<br>
◆ 利用重叠轨迹区域约束先验地图边缘附近的位置变换，并提出约束增强的地图融合策略以实现高精度定位与建图。<br>
◆ 在公开过退化数据集和真实环境中实验验证了有效性，代码已开源。</p></td></tr>
<tr><td>2025.03.19</td><td><a href="https://arxiv.org/pdf/2407.11705">SNAIL Radar: A large-scale diverse benchmark for evaluating 4D-radar-based SLAM</a><p>针对现有4D雷达SLAM数据集覆盖区域有限且多采用单一平台采集的问题，本文提出了SNAIL Radar大规模多样化基准数据集，通过手持设备、电动自行车和SUV三种平台在多种环境条件下采集数据以支持4D雷达定位与建图评估。<br>
◆ 数据集覆盖晴天、夜间和暴雨等多种环境条件，包含植被校园道路和高速公路隧道等多样场景，采集时间为2023年9月至2024年2月，且每条路线多次重复采集以支持位置识别评估。<br>
◆ 传感器套件包括3D激光雷达、4D雷达、立体相机、消费级IMU和GNSS/INS系统，数据包通过凸包平滑与相关性校正两步流程同步至GNSS时间。<br>
◆ 参考运动通过激光雷达惯性顺序定位器将激光扫描配准至地面激光扫描仪点云地图生成，支持前后向处理，其中后向传递可实现参考运动精度的定量与定性评估。<br>
◆ 基于该数据集评估了多种先进雷达里程计和位置识别方法，结果揭示了当前雷达SLAM仍面临的主要挑战。</p></td></tr>
<tr><td>2025.03.16</td><td><a href="https://arxiv.org/pdf/2503.12660">KISS-SLAM: A Simple, Robust, and Accurate 3D LiDAR SLAM System With Enhanced Generalization Capabilities</a><p>本文针对仅依赖激光雷达的三维SLAM在精度、鲁棒性与泛化性之间的平衡问题，提出遵循“保持小而简单”原则的KISS-SLAM系统，以极简设计实现高精度定位与建图。<br>
◆ 方法上以激光雷达里程计计算扫描间相对运动并构建局部地图，再通过局部地图匹配与位姿图优化校正漂移。<br>
◆ 系统几乎无需调参即可部署于不同环境、传感器和运动模式，显著降低复杂度与对IMU、GNSS等额外传感器的依赖。<br>
◆ 实验表明其在位姿精度上达到先进水平，并在所有数据集上运行速度快于传感器帧率。<br>
◆ 系统开源，可生成一致的地图直接用于导航等下游任务，为纯激光雷达SLAM提供了强基线和新研究起点。</p></td></tr>
<tr><td>2025.03.11</td><td><a href="https://arxiv.org/pdf/2503.07949">QLIO: Quantized LiDAR-Inertial Odometry</a><p>QLIO针对SWaP受限平台上LIO计算瓶颈与高带宽需求问题，提出多处理器分布式量化LIO框架以降低计算负载和带宽消耗并保持定位精度。<br>
◆ 设计量化状态估计流水线，由协处理器预处理激光雷达测量并压缩点到面残差，仅向主处理器传输必要特征。<br>
◆ 提出基于rQ向量的自适应重采样策略，智能选择和压缩关键观测，进一步减少计算冗余。<br>
◆ 真实场景实验表明，该方法在保持定位精度的同时使单次观测残差数据量减少14.1%。<br>
◆ 开源实现以促进后续研究与实际部署，验证了其在计算与带宽受限条件下实时自主系统的有效性和可扩展性。</p></td></tr>
<tr><td>2025.03.07</td><td><a href="https://arxiv.org/pdf/2503.05077">Adaptive-LIO: Enhancing Robustness and Precision through Environmental Adaptation in LiDAR Inertial Odometry</a> · <a href="https://github.com/chengwei0427/adaptive_lio">代码</a><p>本文针对现有LiDAR惯性里程计在恒定速度假设下长帧间隔精度下降、IMU饱和时错误信息耦合以及室内外场景切换时固定分辨率地图定位精度降低等问题，提出了一种松散耦合的自适应LiDAR-惯性里程计Adaptive-LIO。<br>
◆ 引入自适应分割机制，提升建图精度，缓解长帧间隔下点云精度下降的问题。<br>
◆ 通过IMU饱和检测与故障检测实现运动模态自适应调整，降低错误IMU信息耦合的影响。<br>
◆ 基于激光雷达中心距离，利用多分辨率体素地图自适应调整地图分辨率，改善室内外场景切换时的定位精度。<br>
◆ 在多种挑战性场景中进行了测试，实验结果验证了各项改进的有效性。<br>
◆ 代码已在GitHub开源，便于复现与应用。</p></td></tr>
<tr><td>2025.03.06</td><td><a href="https://arxiv.org/pdf/2412.16880">Large-Scale UWB Anchor Calibration and One-Shot Localization Using Gaussian Process</a><p>论文针对大型物流场景中UWB锚点标定与遮挡条件下定位困难的问题，提出了一种基于UWB与LiDAR融合的标定及单次采样定位框架。<br>
◆ 利用高斯过程从连续时间LiDAR惯性里程计与采样UWB测距中估计锚点位置，仅需一轮采样即可在600×450平方米区域完成可靠标定。<br>
◆ 针对非视距问题，提出UWB测距滤波器缩小LiDAR回环检测描述子的搜索范围，显著提升定位精度与速度。<br>
◆ 该方法可推广至其他回环检测方法，为大型仓库和港口提供低成本定位方案。<br>
◆ 在UWB仅定位和LiDAR惯性方法均表现不佳的挑战性环境中显著提高精度。<br>
◆ 作者将开源数据集和标定代码供社区使用。</p></td></tr>
<tr><td>2025.03.05</td><td><a href="https://arxiv.org/pdf/2409.16972">Efficient Submap-based Autonomous MAV Exploration using Visual-Inertial SLAM Configurable for LiDARs or Depth Cameras</a><p>本文针对微型无人机在未知环境中自主探索时因机载状态估计漂移导致地图不一致的问题，提出一种基于局部子图的探索框架，通过回环校正子图相对位姿来保持全局一致性。<br>
◆ 方法核心是构建局部子图并对其相对位姿施加回环闭合校正，从而在存在状态估计漂移的情况下维持全局地图一致性。<br>
◆ 为支持大规模探索，该方法从局部子图前沿高效计算全局环境范围的前沿，并采用基于采样的下一最佳视角探索规划器进行路径决策。<br>
◆ 框架可无缝适配LiDAR或深度相机两种传感器，适用于不同配置的MAV平台。<br>
◆ 仿真对比实验表明，该方法相较于现有先进的基于子图探索框架在效率和重建质量上具有优势。<br>
◆ 在配备LiDAR和配备深度相机的两类真实MAV平台上验证了方法的实际适用性。</p></td></tr>
<tr><td>2025.03.04</td><td><a href="https://arxiv.org/pdf/2503.02509">Impact of Temporal Delay on Radar-Inertial Odometry</a><p>本文针对恶劣环境下雷达与IMU融合定位中时间偏移影响精度的问题，提出了一种集成在线时间延迟校准的雷达惯性里程计系统。<br>
◆ 方法核心是在因子图优化框架中嵌入在线时间延迟校准，自动补偿雷达与IMU测量之间的潜在时间偏移。<br>
◆ 系统仅使用汽车雷达和IMU，不依赖扫描匹配或目标跟踪，即可实现自运动估计。<br>
◆ 在真实雷达与IMU数据上进行了系统实验验证。<br>
◆ 实验结果表明，引入在线时间校准后定位误差显著降低，优于忽略时间同步的系统。<br>
◆ 研究强调了精确时间对齐在雷达传感器融合与自主导航中常被忽视但至关重要的作用。</p></td></tr>
<tr><td>2025.03.04</td><td><a href="https://arxiv.org/pdf/2503.02383">Introspective Loop Closure for SLAM with 4D Imaging Radar</a><p>本文针对4D成像雷达在SLAM中因视角方向性强、点云稀疏且视场有限而难以识别回环（尤其是反向视角）的问题，提出利用子图构建稠密环境表示并结合内省度量剔除特征退化环境中的误检。<br>
◆ 方法上为4D雷达扫描生成子图，以获得更稠密的环境表示，缓解稀疏点云带来的匹配困难。<br>
◆ 引入内省度量（introspective measures）对候选回环进行自检，拒绝特征退化或自相似环境中的虚假检测。<br>
◆ 同时面向相似视角与相反视角开展回环检测，突破雷达数据方向性导致的扫描重叠不足限制。<br>
◆ 实验在几何多样化的场景中验证了相似与相反视角下均能准确检测回环。<br>
◆ 轨迹估计精度最高提升82%的ATE，并在自相似环境中有效抑制了误报。</p></td></tr>
<tr><td>2025.03.04</td><td><a href="https://arxiv.org/pdf/2409.06948">Equivariant Filter for Tightly Coupled LiDAR-Inertial Odometry</a><p>本文针对紧耦合LiDAR-惯性里程计中传统扩展卡尔曼滤波难以处理IMU与LiDAR模型非线性、估计一致性不足的问题，提出基于等变滤波器（EqF）的鲁棒状态估计器Eq-LIO。<br>
◆ 利用半直积群的对称性，将IMU偏置、导航状态与LiDAR外参标定状态统一耦合进系统状态，抑制线性化误差。<br>
◆ 相比基于SE₂(3)群结构的不变卡尔曼滤波，EqF能更好应对突发状态变化，提升估计器行为稳定性。<br>
◆ 从理论上通过数学推导证明了所提Eq-LIO具有自然的估计一致性与更高的鲁棒性。<br>
◆ 在公开和私有数据集上开展系列实验，验证了方法的有效性与鲁棒性。</p></td></tr>
<tr><td>2025.02.22</td><td><a href="https://arxiv.org/pdf/2502.08093">Ground-Optimized 4D Radar-Inertial Odometry via Continuous Velocity Integration using Gaussian Process</a> · <a href="https://github.com/wooseongY/Go-RIO">代码</a><p>本文针对4D雷达惯性里程计中雷达测量噪声大及雷达与IMU异步数据流难以精确融合的问题，提出基于区域不确定性感知的地面优化噪声过滤与基于高斯过程的连续速度预积分方法。<br>
◆ 提出面向雷达测量特点的区域基不确定性感知地面建模方法，克服传统平面拟合因雷达地面点分布不精确而失效的问题，实现地面优化噪声过滤。<br>
◆ 利用高斯过程对雷达3自由度线速度与IMU进行连续预积分建模，解决现有方法因离散传播模型而忽略雷达与IMU时间差异的问题。<br>
◆ 该方法可直接从原始测量中实现完整6自由度运动估计，实现雷达-惯性数据的紧耦合融合。<br>
◆ 在公开数据集上取得显著性能提升，垂直漂移低于1%，表明高程精度大幅改善。<br>
◆ 代码将开源发布，便于社区复现与扩展。</p></td></tr>
<tr><td>2025.02.21</td><td><a href="https://arxiv.org/pdf/2502.07703">GaRLIO: Gravity enhanced Radar-LiDAR-Inertial Odometry</a> · <a href="https://github.com/ChiyunNoh/GaRLIO">代码</a><p>GaRLIO针对现有在线重力估计依赖位姿与IMU、在缺乏直接速度测量时精度受限并易产生垂直漂移的问题，提出利用雷达直接速度数据增强重力估计的雷达-激光雷达-惯性里程计方法。<br>
◆ 创新性地将雷达提供的逐点直接速度测量用于重力估计，突破传统方法仅依赖位姿与IMU的局限，显著提升重力估计精度。<br>
◆ 通过稳健预测重力来抑制垂直漂移，同时利用逐点速度测量同步提升整体状态估计性能。<br>
◆ 利用雷达信息从激光雷达点云中剔除动态物体，保证方法在动态环境中的鲁棒性。<br>
◆ 在多种易发生垂直漂移的环境中完成实验验证，性能优于传统激光雷达-惯性里程计方法。<br>
◆ 开源了源代码以促进后续研究与发展。</p></td></tr>
<tr><td>2025.02.21</td><td><a href="https://arxiv.org/pdf/2502.01946">HeRCULES: Heterogeneous Radar Dataset in Complex Urban Environment for Multi-session Radar SLAM</a><p>论文针对现有雷达数据集仅含单一类型雷达、导致算法局限于特定雷达种类的问题，提出构建融合异构雷达的多模态数据集HeRCULES，以发挥不同雷达类型的互补优势。<br>
◆ 首次将4D雷达与旋转雷达同FMCW激光雷达、IMU、GPS和相机集成于同一数据集，支持定位、建图与位置识别研究。<br>
◆ 数据集覆盖多种天气与光照条件及多样城市交通场景，可支撑跨环境的综合分析。<br>
◆ 序列路径包含多次重访并标注各传感器真值位姿，适合位置识别研究。<br>
◆ 支持多会话与多机器人场景下异构雷达算法的里程计、建图、位置识别与传感器融合研究。<br>
◆ 数据集与开发工具已公开，为异构雷达SLAM研究提供基准平台。</p></td></tr>
<tr><td>2025.02.16</td><td><a href="https://arxiv.org/pdf/2502.10975">GS-GVINS: A Tightly-integrated GNSS-Visual-Inertial Navigation System Augmented by 3D Gaussian Splatting</a><p>本文针对3DGS与GNSS在大规模室外导航中结合不足的问题，提出紧耦合GNSS-视觉-惯性导航系统GS-GVINS，以3D高斯作为连续可微场景表示来增强导航性能。<br>
◆ 首次在GNSS-视觉-惯性导航中直接利用SE3相机位姿对3D高斯的解析雅可比，实现紧耦合优化。<br>
◆ 提出运动感知的3D高斯剪枝机制，依据相对位姿平移和相机射线累积不透明度动态更新地图，以在剧烈动态状态下保持渲染质量。<br>
◆ 在开阔天空、半城区和城区等不同驾驶环境及自采与公开数据集上验证，结果表明系统在多样驾驶环境下均能有效提升导航精度。</p></td></tr>
<tr><td>2025.02.14</td><td><a href="https://arxiv.org/pdf/2409.05006">HelmetPoser: A Helmet-Mounted IMU Dataset for Data-Driven Estimation of Human Head Motion in Diverse Conditions</a> · <a href="https://lqiutong.github.io/HelmetPoser.github.io/">代码</a><p>论文针对工业、建筑和应急救援中头盔定位系统在粉尘、烟雾和视觉特征受限环境下易失效的问题，提出带真值的头盔式IMU数据集HelmetPoser并探索数据驱动的头部姿态估计方法。<br>
◆ 构建了10名参与者佩戴头盔执行多种活动的人头运动IMU数据集，并提供真值标注。<br>
◆ 将LSTM和Transformer网络用于IMU偏差校正，以提升定位精度。<br>
◆ 在不同IMU数据窗口尺寸、运动模式和传感器类型下系统评估了上述方法的性能。<br>
◆ 公开了数据集与代码，并给出评估指标，为后续研究建立了基线。<br>
◆ 实验验证了先进神经网络方法用于头盔定位的可行性。</p></td></tr>
<tr><td>2025.02.14</td><td><a href="https://arxiv.org/pdf/2408.04901">CTE-MLO: Continuous-time and Efficient Multi-LiDAR Odometry with Localizability-aware Point Cloud Sampling</a> · <a href="https://github.com/shenhm516/CTE-MLO">代码</a><p>本文针对多激光雷达里程计中稠密融合点云导致计算复杂度高、连续时间测量特性被忽视的问题，提出CTE-MLO，通过连续时间视角实现多激光雷达的精确实时估计。<br>
◆ 将高斯过程估计与卡尔曼滤波自然结合，使点流中每个激光点可依据时间戳查询对应的连续时间轨迹。<br>
◆ 设计去中心化多激光雷达同步方案，无需指定主雷达即可将不同雷达的点云合并为单一未定点云。<br>
◆ 提出考虑可定位性的点云采样策略，在不牺牲鲁棒性的前提下提升实时性能。<br>
◆ 在卡尔曼滤波框架内集成同步、可定位性感知采样、连续时间估计与体素地图管理，仅需少量线性迭代即可实现高精度鲁棒估计。<br>
◆ 在公开数据集和真实应用场景中验证了方法的有效性，开源代码已发布以惠及社区。</p></td></tr>
<tr><td>2025.02.12</td><td><a href="https://arxiv.org/pdf/2502.08676">LIR-LIVO: A Lightweight,Robust LiDAR/Vision/Inertial Odometry with Illumination-Resilient Deep Features</a><p>本文针对 challenging illumination 与退化环境下的定位需求，提出轻量鲁棒的激光雷达-惯性-视觉里程计系统 LIR-LIVO，核心是利用深度学习抗光照特征与 LIVO 框架融合。<br>
◆ 引入基于深度学习的抗光照深层特征，提升在低照度与退化环境下的特征提取鲁棒性。<br>
◆ 通过与激光雷达点云进行深度关联，实现特征的均匀深度分布，改善特征空间分布质量。<br>
◆ 采用基于 Superpoint 与 LightGlue 的自适应特征匹配策略，在低计算成本下实现高精度匹配。<br>
◆ 在 NTU-VIRAL、Hilti‘22 和 R3LIVE-Dataset 等基准数据集上验证，标准与挑战性场景均优于现有 SOTA 方法。<br>
◆ 在 Hilti’22 数据集的差光照条件下展现出鲁棒的位姿估计性能，且代码已开源以促进机器人社区发展。</p></td></tr>
<tr><td>2025.02.10</td><td><a href="https://arxiv.org/pdf/2410.10277">Kinematic-ICP: Enhancing LiDAR Odometry with Kinematic Constraints for Wheeled Mobile Robots Moving on Planar Surfaces</a><p>本文针对轮式移动机器人在平面场景下的LiDAR里程计问题，提出Kinematic-ICP方法，将运动学约束嵌入传统点到点ICP优化框架中。<br>
◆ 在ICP配准优化中引入平台运动学约束，使估计运动符合轮式机器人运动学模型，有效融合轮式里程计与3D LiDAR观测。<br>
◆ 动态调整LiDAR测量与轮式里程计在优化中的权重，使系统能够应对特征匮乏走廊等退化场景。<br>
◆ 在大规模仓库及室外环境开展实验，结果表明该方法性能领先，精度优于轮式里程计和常见LiDAR里程计系统。<br>
◆ 该方法已部署于Dexory机器人车队，在全球客户仓库中与完整导航栈共同实际运行，验证了其实用性。</p></td></tr>
<tr><td>2025.01.26</td><td><a href="https://arxiv.org/pdf/2411.16931">Performance Assessment of Lidar Odometry Frameworks: A Case Study at the Australian Botanic Garden Mount Annan</a><p>本文针对自然非结构化环境（如森林、花园）下LiDAR里程计数据集评估不足的问题，在澳大利亚Mount Annan植物园采集128线LiDAR、GPS和IMU数据，评估COIN-LIO与LIO-SAM两种LiDAR惯性里程计框架的性能。<br>
◆ 数据集涵盖开阔草地、铺装路径和密集植被区域，使用128线LiDAR配合GPS/IMU记录自车位姿。<br>
◆ 从水平和垂直两个维度分析轨迹估计，并评估不同距离下的相对平移误差和偏航误差。<br>
◆ 两种框架在垂直平面上表现均尚可，但COIN-LIO在水平平面上精度更优，尤其在长距离轨迹中优势明显。<br>
◆ LIO-SAM在长距离下表现出更大的漂移和偏航误差。</p></td></tr>
<tr><td>2025.01.23</td><td><a href="https://arxiv.org/pdf/2501.13876">FAST-LIVO2 on Resource-Constrained Platforms: LiDAR-Inertial-Visual Odometry with Efficient Memory and Computation</a><p>本文针对资源受限平台提出轻量级激光-惯性-视觉里程计系统，通过退化感知自适应视觉帧选择与高效内存地图结构实现性能与开销的平衡。<br>
◆ 将退化感知自适应视觉帧选择器集成到误差状态迭代卡尔曼滤波中，采用顺序更新机制，在保持相近鲁棒性的同时显著提升计算效率。<br>
◆ 提出结合局部统一视觉-激光地图与长期视觉地图的内存高效建图结构，在系统性能与内存占用之间取得良好折中。<br>
◆ 在x86和ARM平台上的大量实验验证了系统的鲁棒性与效率。<br>
◆ 在Hilti数据集上，相比FAST-LIVO2单帧运行时间降低33%，内存占用降低47%，RMSE仅增加3厘米。<br>
◆ 尽管存在轻微精度折中，系统仍优于FAST-LIO2等先进LIO方法及多数现有LIVO系统，验证了其在资源受限边缘计算平台上的可扩展部署能力。</p></td></tr>
<tr><td>2025.01.15</td><td><a href="https://arxiv.org/pdf/2501.08672">GS-LIVO: Real-Time LiDAR, Inertial, and Visual Multi-sensor Fused Odometry with Gaussian Mapping</a><p>本文针对现有纯视觉3D高斯泼溅方法依赖手工启发式致密化、难以处理遮挡且GPU开销大的问题，提出一种融合LiDAR、惯性、视觉的实时高斯建图SLAM系统。<br>
◆ 地图由全局高斯地图与滑动窗口高斯组成，全局地图采用哈希索引体素递归八叉树组织，兼顾稀疏空间覆盖与多细节层次自适应。<br>
◆ 高斯地图通过多传感器融合初始化，并利用光度梯度进行优化。<br>
◆ 系统增量维护滑动窗口高斯，仅优化窗口内地图，显著降低GPU计算与内存消耗。<br>
◆ 采用紧耦合多传感器融合的迭代误差状态卡尔曼滤波器（IESKF）里程计，结合高斯地图实时更新与渲染。<br>
◆ 首次在NVIDIA Jetson Orin NX等资源受限嵌入式平台上实现实时高斯SLAM，保持鲁棒多传感器融合能力，且全部算法、硬件设计与CAD模型将公开。</p></td></tr>
<tr><td>2025.01.13</td><td><a href="https://arxiv.org/pdf/2407.14797">From Underground Mines to Offices: A Versatile and Robust Framework for Range-Inertial SLAM</a><p>本文针对现有SLAM系统难以适应不同传感器配置与环境的问题，提出LiDAR Graph-SLAM（LG-SLAM），一个可将距离、惯性与GNSS测量统一融入图优化框架的通用鲁棒距离-惯性SLAM系统。<br>
◆ 框架具备高度通用性，仅需极少参数调整即可适配从地下矿井到办公室等多种传感器类型与环境场景。<br>
◆ 提出精细化的子地图管理策略，并设计鲁棒回环检测方法，有效处理候选回环识别与验证中的不确定性，保障全局一致性与鲁棒性。<br>
◆ 采用并行化架构并集成GPU，实现LiDAR帧率下的位姿估计以及在线回环闭合与图优化。<br>
◆ 在多个公开数据集和真实场景数据上验证，平均误差稳定低于20厘米，性能优于其他先进算法。</p></td></tr>
<tr><td>2025.01.08</td><td><a href="https://arxiv.org/pdf/2501.04263">KN-LIO: Geometric Kinematics and Neural Field Coupled LiDAR-Inertial Odometry</a><p>本文针对传统LIO偏重定位、地图稀疏且纯LiDAR稠密建图在高动态车辆上困难的问题，提出将几何运动学与神经场紧密耦合的KN-LIO方案。<br>
◆ 提出半耦合与紧耦合两种Kinematic-Neural LIO系统，实现在线SDF解码与迭代误差状态卡尔曼滤波融合激光和惯导数据。<br>
◆ 通过紧耦合设计最小化信息损失，提升状态估计精度，并支持异步多LiDAR输入。<br>
◆ 在高动态多数据集上验证，位姿估计性能达到或优于现有SOTA方案。<br>
◆ 相比纯LiDAR方法，稠密建图精度得到提升，兼顾状态估计与稠密建图能力。</p></td></tr>
</tbody>
</table>

</details>

[2026-12](#m-2026-12) · [2026-11](#m-2026-11) · [2026-10](#m-2026-10) · [2026-09](#m-2026-09) · [2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06) · [2026-05](#m-2026-05) · [2026-04](#m-2026-04) · [2026-03](#m-2026-03) · [2026-02](#m-2026-02) · [2026-01](#m-2026-01) · [2025-12](#m-2025-12) · [2025-11](#m-2025-11) · [2025-10](#m-2025-10) · [2025-09](#m-2025-09) · [2025-08](#m-2025-08) · [2025-07](#m-2025-07) · [2025-06](#m-2025-06) · [2025-05](#m-2025-05) · [2025-04](#m-2025-04) · [2025-03](#m-2025-03) · [2025-02](#m-2025-02) · [2025-01](#m-2025-01)

<h2 id="m-2026-12">2026-12 · 29 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 29 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.31</td><td><a href="https://arxiv.org/pdf/2612.50035">QR-DOV: A DeepONet-Aided Unscented Kalman Filter for Quadrupedal Robot Navigation</a><p>针对GNSS不可用且相机、激光雷达等外部感知退化的四足机器人导航场景，本文提出QR-DOV框架，利用DeepONet辅助无迹卡尔曼滤波，在不依赖外部传感器的情况下提供速度更新以抑制腿式里程计的位置误差累积。<br>
◆ 方法上，分支网络编码关节状态、足端接触与惯性测量窗口，主干网络编码窗口内时间，使网络将机体速度表示为时间的连续函数。<br>
◆ 训练采用窗口末端Sobolev损失，同时匹配窗口末端的速度及其加速度，并引入速度约束，在横向与垂向速度较小时将其置零以进一步提升性能。<br>
◆ 在超过244分钟、5.6公里的真实数据上采用交叉验证评估，测试数据未参与训练。<br>
◆ 相比腿式里程计位置误差降低43.9%，相比学习型神经测量网络降低26.5%。<br>
◆ 结果表明，去除对外部感知的依赖后，该方法在标准传感管线失效的严重环境退化条件下仍能保持导航可靠性。</p></td></tr>
<tr><td>2026.12.31</td><td><a href="https://arxiv.org/pdf/2610.21199">LIN-SLAM: Lightweight LiDAR--Inertial Neural SLAM for Real-Time Onboard Navigation</a><p>本文提出LIN-SLAM，一种将高频几何LiDAR-惯性估计与神经隐式跟踪、持续建图和全局优化耦合的轻量混合SLAM方法。<br>
◆ 提出几何LiDAR-惯性前端与神经隐式后端紧耦合的混合架构，在保持高效状态估计的同时获得连续地图表示和全局精化能力。<br>
◆ 实现轻量化神经隐式跟踪与持续建图后端，显著降低现有神经隐式SLAM的计算开销，支持实时在线运行。<br>
◆ 在三个数据集、十二个序列、32/64/128线LiDAR配置上取得最低整体ATE，定位精度优于现有几何和神经隐式SOTA方法。<br>
◆ 在Unitree Go2、Jetson Orin NX和16线LiDAR平台上完成1.47公里室内重复走廊实时定位与神经建图，端点闭合误差仅0.141米。<br>
◆ 据所知，这是首个在移动机器人平台上实时在线运行并保持SOTA定位精度的神经隐式后端LiDAR-惯性SLAM系统。</p></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47951">VON-LIO: Uncertainty-Aware Viewpoint-Oriented Normals for Indoor LiDAR-Inertial Odometry Under Structural Occlusion</a><p>本文针对室内薄结构（如墙体、楼板）两侧面靠近且朝向相反导致的遮挡面误匹配与地图面合并问题，提出VON-LIO激光雷达惯性里程计框架。<br>
◆ 提出视点导向法向量不确定性量化方法，分两步分别量化邻域拟合平面的倾斜不确定性和平面朝向视点一侧的侧向不确定性。<br>
◆ 仅当法向量可靠时才用于拒绝遮挡面误匹配，避免噪声点和掠射视角下不可靠法向量造成错误剔除。<br>
◆ 地图中分别保留薄结构两个面的法向量，并利用后续扫描持续细化，防止两面合并。<br>
◆ 在两个公开基准数据集上，多数环境下精度优于基线方法。<br>
◆ 在楼梯间场景中地图成功保持楼板两面分离，绝对轨迹误差比最佳基线低43%。</p></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47511">When Two Wrongs Almost Make a Right: Systematic Errors in the KITTI Odometry Benchmark</a><p>本文针对KITTI里程计基准数据中存在的系统性误差问题，通过从点云和轨迹中识别并量化多项误差源，提出了相应的校正方法并验证了其效果。<br>
◆ 发现LiDAR方位角存在约0.035度的系统性偏差，该偏差在KITTI-360数据中复现，并推导出方位角误差导致估计旋转的规律，预测值与七种里程计方法的实测结果吻合。<br>
◆ 揭示GPS/INS与LiDAR之间的已发布旋转关系在偏航角上存在约0.3度误差，且真值将椭球坐标按球面投影导致东西向距离偏短0.19%、南北向偏长0.10%。<br>
◆ 指出接收机缺乏RTK校正时真值出现跳变，且已发布扫描的运动补偿取整GPS/INS采样数引入额外噪声。<br>
◆ 校正方位角可使七种方法的绝对位置误差降低30%，反向校正则增加60%；同时校正前三项误差后，四种方法的平移误差从0.44-0.57%降至0.34-0.50%。<br>
◆ 这些误差部分相互掩盖，仅校正方位角反而使基准评分变差，作者公开了校正数据与工具。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2611.22385">DGV-DLIVO: Degeneracy-Guided Visual Fusion for Direct LiDAR-Inertial-Visual Odometry in Degenerate Tunnel Environments</a> · <a href="https://github.com/0RayZhang0/DGV-DLIVO">代码</a><p>本文针对水电站泄洪隧洞等长距离地下设施中重复几何结构导致LiDAR沿隧道轴向约束不足、弱纹理与光照变化加剧视觉退化的问题，提出DGV-DLIVO——一种退化引导的视觉融合直接LiDAR-惯性-视觉里程计方法。<br>
◆ 创新性地将LiDAR退化方向作为主动引导信号，而非将视觉视为通用互补传感器，用于确定有效视觉区域并建立LiDAR锚定的视觉关联。<br>
◆ 提出子空间选择性融合策略，仅将视觉约束引入缺失的运动子空间，同时自适应抑制同方向上不可靠的LiDAR信息并保留可靠几何约束。<br>
◆ 在真实水电站隧洞实验中，主流LIO、LIVO和VIO方法出现停滞、振荡、严重欠行、曲线漂移或发散，而本方法在车载和手持采集下均保持连续且方向一致的隧道轴向运动估计。<br>
◆ 在40米隧道序列上达到91.4%的行进比率，显著提升了纵向运动恢复能力和轨迹稳定性，验证了退化引导自适应融合在严重退化地下环境中机器人巡检的有效性。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44702">GOOD-LO: Geometry-Guided On-Demand Doppler Fusion for Robust FMCW LiDAR Odometry</a><p>本文针对传统激光雷达里程计在几何退化与高动态场景中易漂移的问题，提出GOOD-LO方法，在扫描配准中按需融合FMCW多普勒信息。<br>
◆ 基于鸟瞰图中内点的空间覆盖度估计自车速度，抑制单一大运动物体带来的多普勒偏差。<br>
◆ 通过比较当前几何约束与离线标定的基线，为各轴设置逐轴多普勒权重，避免固定权重在约束变化时降低精度。<br>
◆ 仅在几何约束充分弱化的机体轴上，用估计的自车速度约束位姿优化中的平移。<br>
◆ 在公开数据集与自采数据集上的实验表明，该方法在动态干扰下自车速度估计更准确，在几何退化环境中里程计鲁棒性更强。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44508">Gravity-Anchored Tilt Correction: A Plug-in Layer that Suppresses Height Drift in LiDAR-Inertial Odometry</a><p>本文针对LiDAR惯性里程计在道路上高程漂移严重的问题，提出一种外挂于未修改里程计输出的重力锚定倾斜校正层，通过恢复估计器外部缺失的重力参考来抑制轨迹缓慢倾斜。<br>
◆ 该方法利用加速度计和里程计自身速度在十秒窗口内测量重力方向，并在每次扫描时按小比例将轨迹拉回重力方向，从而消除恒定校正无法处理的残余倾斜。<br>
◆ 加速度计零偏与起始垂直方向误差被在线估计，且借助车辆转弯使二者与里程计倾斜可区分，低噪声陀螺仪可进一步降低校正滞后。<br>
◆ 在四个公开数据集四类惯性传感器的37段行驶（161公里）上，该方法将FAST-LIO2从头累积的高程误差从81.4米降至1.36米，全轨迹对齐后残余误差从11.1米降至0.56米，且不影响水平精度。<br>
◆ 相同参数下，该方法还将LIO-SAM、KISS-ICP和GenZ-ICP的累积高程误差分别降低22倍、45倍和69倍。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41628">Khronos-2: Lifelong Spatio-Temporal Metric-Semantic SLAM with Bounded Memory</a><p>Khronos-2针对动态环境中长期时空度量语义SLAM地图随运行时间无限增长的问题，提出将地图规模约束于场景空间范围而非运行时长的方法。<br>
◆ 提出从形变图中近似边缘化机器人位姿的方法，并在纯平移图模型下证明该边缘化为精确且具有闭式解。<br>
◆ 证明控制点之间的耦合随时间间隔呈指数衰减，因此无需构造稠密边缘化矩阵即可构建图结构。<br>
◆ 开发终身建图模块，可在归档地图中配准重访、无需机器人轨迹即可就地校正漂移，并在保留变化证据的同时融合冗余几何。<br>
◆ 在仿真及轮式、足式、手持平台的RGB-D与激光雷达室内外实验中，Khronos-2在几乎所有指标上匹配或超过Khronos。<br>
◆ 在近一小时重访场景下，地图大小减少84.9%，且精度与未融合地图相当。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2608.19522">LF-GICP: Parameter-Free Degeneracy-Aware LiDAR Odometry via a Voxel-Normal Localizability Field</a><p>本文针对激光雷达里程计在隧道、走廊等几何退化环境中沿不可观测轴无界漂移、现有退化处理需按环境调参的问题，提出一种无需调参的退化感知方法。<br>
◆ 指出现有体素化GICP中协方差正则化会人为掩盖平移退化，使GN Hessian无法反映真实可观测性。<br>
◆ 提出无正则化的体素法向可定位性场，并用两个统计量刻画退化：归一化比例f0检测方向各向异性，绝对单体素质量λ0区分信息缺失（隧道）与信息稀释（稠密开阔场景）。<br>
◆ 用时间中值门控融合两个统计量，触发Fisher信息对应加权，实现自适应退化处理。<br>
◆ 仅在两条短序列上按固定规则标定一次后冻结参数，在相同评测协议下取得最低KITTI相对平移误差0.865%，并在GEODE隧道、MulRan和HeLiPR均值上优于重跑的基线方法，且无需重新调参即可泛化到四种传感器类型。<br>
◆ 实证表明直线均匀隧道沿轴向对纯激光雷达配准仍本质不可观测。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40204">NeuROAM: A Dataset for Large-Scale, Heterogeneous, Multi-Robot SLAM with Real Communication Measurements</a> · <a href="https://neufieldrobotics.github.io/NeuROAM/">代码</a><p>本文针对现有多机器人数据集仅覆盖协作SLAM部分挑战的问题，提出NeuROAM数据集，由五台异构机器人在东北大学波士顿校区同步采集，涵盖多楼层室内外场景与真实通信测量。<br>
◆ 数据集包含67条序列、3.95小时、12.7公里，覆盖两栋建筑14层及室外路线，含28次电梯乘坐。<br>
◆ 机器人记录双目图像、LiDAR扫描、惯性测量和机器人间链路统计，全部由共享GNSS驯服时钟打时间戳。<br>
◆ 提供统一坐标系下的真值轨迹和246个人工验证的机器人内与机器人间重访点。<br>
◆ 基准测试八个单机器人SLAM系统，发现没有方法能在完整多楼层路线上可靠跟踪，相机方法在暗光或无纹理快速运动时丢失跟踪，LiDAR方法在几何退化环境中表现不佳。<br>
◆ 用真值里程计评估两个协作SLAM系统，即使通信不受限，两者也因接受相似楼层间的错误闭环而产生扭曲的团队地图，回放实测通信链路后检测到的机器人间重访显著减少。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2610.39691">Smartphone Indoor Localization Enhanced by Hierarchical Multi-Sensor Context Recognition</a><p>本文提出一种由分层多传感器上下文识别增强的智能手机室内定位框架，针对PDR在航向漂移、结构转换和携带模式变化下的误差累积问题，将多传感器信息识别为环境、场景和活动概率，并转换为场景事件段与动作上下文段。其核心贡献在于用分层语义为不同类型定位误差提供定位专用校正线索，而非将所有上下文视为单一事件流或局部修正信号。实验在跨楼层与多动作轨迹上以LiDAR-SLAM为参考，验证该方法优于PDR和代表性学习惯性里程计基线。<br>
◆ 构建数据与模型联合驱动的分层上下文识别模型，输出环境、场景和活动概率并形成两类语义段。<br>
◆ 提出场景事件段约束的PDR校正机制，融合走廊航向约束、地标吸引、固定滞后回溯和垂直过渡处理。<br>
◆ 提出动作上下文段驱动的RoNIN位置补偿，针对携带模式相关漂移实现动作感知修正。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39231">MARO: Bounding Heading Drift in Single-Chip Radar Odometry with Indoor Walls</a><p>论文针对单芯片毫米波雷达里程计航向漂移无界增长的问题，提出利用室内正交墙体作为不漂移的航向参考，实现无需IMU和回环检测的纯雷达里程计方法MARO。<br>
◆ 方法核心：从学习的鸟瞰占据扫描中估计墙体方向，在四个90°模糊候选中通过仅偏航配准选出正确航向。<br>
◆ 创新点：对配准航向施加在模糊边界处衰减至零的修正增益，避免惯性传感器依赖。<br>
◆ 数据支撑：IQ1M数据集三个测试建筑中91%的激光雷达帧可见正交墙体，验证了墙体参考的普遍性。<br>
◆ 主要结果：18条留出轨迹上平均误差1.56米（无墙体读数时为6.40米），250米内航向误差中位数低于4°。<br>
◆ 泛化与兼容：同一锚定使Radarize误差从0.86降至0.52米、雷达惯性里程计从1.30降至0.93米；自采12个闭环零样本测试中位漂移3.4%（Radarize为8.0%）。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39182">ZeroSync: Learning Motion Matching from Paired Relative Timestamp Shifts</a><p>论文针对异构传感器间未知时间偏移估计中稀疏或重复运动导致对齐模糊的问题，提出ZeroSync方法，通过在共享运动表示中学习受控时间戳偏移下的时间匹配。<br>
◆ 各传感器前端将观测转换为角速度序列，输入共享评分网络进行跨传感器匹配。<br>
◆ 仅对单路信号施加时间偏移，既保留真实运动又无需绝对时钟标签即可提供监督信号。<br>
◆ 共享估计器设有两个分支，分别细化分量级和块级相关性，已知偏移用于监督两者的相对偏移分布。<br>
◆ 置信度头从运动充分且质量良好的正例和人为置零运动的负例中学习恢复成功率。<br>
◆ 在相机-IMU和LiDAR-IMU机器人数据上，学习到的残差评分提升了配对恢复且无需置信度筛选，改进在数据集内等权、跨评分骨干与未见数据集上均保持，并能在大幅注入时延下恢复下游视觉惯性与激光惯性里程计。</p></td></tr>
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
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.28101">The Bend Is in the Data: Apparent Beam Elevation Offsets in Six Public LiDAR Datasets, Estimated from Gravity</a><p>论文发现六个公开LiDAR数据集的点云存在系统性光束俯仰角标定误差，并提出利用数据集自身加速度计估计该偏差的无需真值轨迹的校正方法。<br>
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
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2606.00307">ScaRF-SLAM: Scale-Consistent Reconstruction with Feed-Forward Models and Classical Visual SLAM</a> · <a href="https://ori-drs.github.io/ScaRF-SLAM">代码</a><p>本文提出ScaRF-SLAM,一种将经典基于特征的视觉SLAM与几何基础模型(GFM)解耦融合的框架,旨在解决直接使用GFM预测进行位姿跟踪时因模型不确定性导致的精度问题。该方法利用经典SLAM实现鲁棒低延迟的位姿跟踪,而将GFM专门用于稠密建图,从而避免GFM预测误差传播到位姿估计中,同时对重建施加几何约束。系统通过多关键帧构建子图,采用轻量级的帧与子图尺度优化保证尺度一致性,并支持在线更新以反映SLAM轨迹的修正。实验表明,该方法在建筑尺度数据集上每10米误差约2厘米,在大规模户外场景中每30米误差约10厘米,重建精度较现有方法提升10%-20%。<br>
核心创新点如下:<br>
◆ 提出跟踪与建图解耦的架构,经典特征SLAM负责位姿估计,GFM专注稠密重建,避免GFM预测误差对位姿的负面影响。<br>
◆ 设计基于帧和子图的轻量级尺度优化机制,解决GFM预测中跨帧深度尺度不一致的问题,保证全局几何一致性。<br>
◆ 采用基于投影的子图内点云融合,并支持在线更新子图以同步SLAM轨迹的回环修正,实现可扩展的稠密重建。<br>
◆ 构建了一个富含回环、建筑级室内数据集,提供精确传感器轨迹与LiDAR真值,为稠密SLAM评测提供新基准。<br>
◆ 在建筑级与大规模室外场景中均验证了优越的轨迹精度和重建精度,展现出良好的可扩展性与实用性。</p></td></tr>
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
<tr><td>2026.12.31</td><td><a href="https://arxiv.org/pdf/2612.50035">QR-DOV: A DeepONet-Aided Unscented Kalman Filter for Quadrupedal Robot Navigation</a><details><summary>摘要</summary>针对GNSS不可用且相机、激光雷达等外部感知退化的四足机器人导航场景，本文提出QR-DOV框架，利用DeepONet辅助无迹卡尔曼滤波，在不依赖外部传感器的情况下提供速度更新以抑制腿式里程计的位置误差累积。<br>
◆ 方法上，分支网络编码关节状态、足端接触与惯性测量窗口，主干网络编码窗口内时间，使网络将机体速度表示为时间的连续函数。<br>
◆ 训练采用窗口末端Sobolev损失，同时匹配窗口末端的速度及其加速度，并引入速度约束，在横向与垂向速度较小时将其置零以进一步提升性能。<br>
◆ 在超过244分钟、5.6公里的真实数据上采用交叉验证评估，测试数据未参与训练。<br>
◆ 相比腿式里程计位置误差降低43.9%，相比学习型神经测量网络降低26.5%。<br>
◆ 结果表明，去除对外部感知的依赖后，该方法在标准传感管线失效的严重环境退化条件下仍能保持导航可靠性。</details></td></tr>
<tr><td>2026.12.31</td><td><a href="https://arxiv.org/pdf/2610.21199">LIN-SLAM: Lightweight LiDAR--Inertial Neural SLAM for Real-Time Onboard Navigation</a><details><summary>摘要</summary>本文提出LIN-SLAM，一种将高频几何LiDAR-惯性估计与神经隐式跟踪、持续建图和全局优化耦合的轻量混合SLAM方法。<br>
◆ 提出几何LiDAR-惯性前端与神经隐式后端紧耦合的混合架构，在保持高效状态估计的同时获得连续地图表示和全局精化能力。<br>
◆ 实现轻量化神经隐式跟踪与持续建图后端，显著降低现有神经隐式SLAM的计算开销，支持实时在线运行。<br>
◆ 在三个数据集、十二个序列、32/64/128线LiDAR配置上取得最低整体ATE，定位精度优于现有几何和神经隐式SOTA方法。<br>
◆ 在Unitree Go2、Jetson Orin NX和16线LiDAR平台上完成1.47公里室内重复走廊实时定位与神经建图，端点闭合误差仅0.141米。<br>
◆ 据所知，这是首个在移动机器人平台上实时在线运行并保持SOTA定位精度的神经隐式后端LiDAR-惯性SLAM系统。</details></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47951">VON-LIO: Uncertainty-Aware Viewpoint-Oriented Normals for Indoor LiDAR-Inertial Odometry Under Structural Occlusion</a><details><summary>摘要</summary>本文针对室内薄结构（如墙体、楼板）两侧面靠近且朝向相反导致的遮挡面误匹配与地图面合并问题，提出VON-LIO激光雷达惯性里程计框架。<br>
◆ 提出视点导向法向量不确定性量化方法，分两步分别量化邻域拟合平面的倾斜不确定性和平面朝向视点一侧的侧向不确定性。<br>
◆ 仅当法向量可靠时才用于拒绝遮挡面误匹配，避免噪声点和掠射视角下不可靠法向量造成错误剔除。<br>
◆ 地图中分别保留薄结构两个面的法向量，并利用后续扫描持续细化，防止两面合并。<br>
◆ 在两个公开基准数据集上，多数环境下精度优于基线方法。<br>
◆ 在楼梯间场景中地图成功保持楼板两面分离，绝对轨迹误差比最佳基线低43%。</details></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47511">When Two Wrongs Almost Make a Right: Systematic Errors in the KITTI Odometry Benchmark</a><details><summary>摘要</summary>本文针对KITTI里程计基准数据中存在的系统性误差问题，通过从点云和轨迹中识别并量化多项误差源，提出了相应的校正方法并验证了其效果。<br>
◆ 发现LiDAR方位角存在约0.035度的系统性偏差，该偏差在KITTI-360数据中复现，并推导出方位角误差导致估计旋转的规律，预测值与七种里程计方法的实测结果吻合。<br>
◆ 揭示GPS/INS与LiDAR之间的已发布旋转关系在偏航角上存在约0.3度误差，且真值将椭球坐标按球面投影导致东西向距离偏短0.19%、南北向偏长0.10%。<br>
◆ 指出接收机缺乏RTK校正时真值出现跳变，且已发布扫描的运动补偿取整GPS/INS采样数引入额外噪声。<br>
◆ 校正方位角可使七种方法的绝对位置误差降低30%，反向校正则增加60%；同时校正前三项误差后，四种方法的平移误差从0.44-0.57%降至0.34-0.50%。<br>
◆ 这些误差部分相互掩盖，仅校正方位角反而使基准评分变差，作者公开了校正数据与工具。</details></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2611.22385">DGV-DLIVO: Degeneracy-Guided Visual Fusion for Direct LiDAR-Inertial-Visual Odometry in Degenerate Tunnel Environments</a> · <a href="https://github.com/0RayZhang0/DGV-DLIVO">代码</a><details><summary>摘要</summary>本文针对水电站泄洪隧洞等长距离地下设施中重复几何结构导致LiDAR沿隧道轴向约束不足、弱纹理与光照变化加剧视觉退化的问题，提出DGV-DLIVO——一种退化引导的视觉融合直接LiDAR-惯性-视觉里程计方法。<br>
◆ 创新性地将LiDAR退化方向作为主动引导信号，而非将视觉视为通用互补传感器，用于确定有效视觉区域并建立LiDAR锚定的视觉关联。<br>
◆ 提出子空间选择性融合策略，仅将视觉约束引入缺失的运动子空间，同时自适应抑制同方向上不可靠的LiDAR信息并保留可靠几何约束。<br>
◆ 在真实水电站隧洞实验中，主流LIO、LIVO和VIO方法出现停滞、振荡、严重欠行、曲线漂移或发散，而本方法在车载和手持采集下均保持连续且方向一致的隧道轴向运动估计。<br>
◆ 在40米隧道序列上达到91.4%的行进比率，显著提升了纵向运动恢复能力和轨迹稳定性，验证了退化引导自适应融合在严重退化地下环境中机器人巡检的有效性。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44702">GOOD-LO: Geometry-Guided On-Demand Doppler Fusion for Robust FMCW LiDAR Odometry</a><details><summary>摘要</summary>本文针对传统激光雷达里程计在几何退化与高动态场景中易漂移的问题，提出GOOD-LO方法，在扫描配准中按需融合FMCW多普勒信息。<br>
◆ 基于鸟瞰图中内点的空间覆盖度估计自车速度，抑制单一大运动物体带来的多普勒偏差。<br>
◆ 通过比较当前几何约束与离线标定的基线，为各轴设置逐轴多普勒权重，避免固定权重在约束变化时降低精度。<br>
◆ 仅在几何约束充分弱化的机体轴上，用估计的自车速度约束位姿优化中的平移。<br>
◆ 在公开数据集与自采数据集上的实验表明，该方法在动态干扰下自车速度估计更准确，在几何退化环境中里程计鲁棒性更强。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44508">Gravity-Anchored Tilt Correction: A Plug-in Layer that Suppresses Height Drift in LiDAR-Inertial Odometry</a><details><summary>摘要</summary>本文针对LiDAR惯性里程计在道路上高程漂移严重的问题，提出一种外挂于未修改里程计输出的重力锚定倾斜校正层，通过恢复估计器外部缺失的重力参考来抑制轨迹缓慢倾斜。<br>
◆ 该方法利用加速度计和里程计自身速度在十秒窗口内测量重力方向，并在每次扫描时按小比例将轨迹拉回重力方向，从而消除恒定校正无法处理的残余倾斜。<br>
◆ 加速度计零偏与起始垂直方向误差被在线估计，且借助车辆转弯使二者与里程计倾斜可区分，低噪声陀螺仪可进一步降低校正滞后。<br>
◆ 在四个公开数据集四类惯性传感器的37段行驶（161公里）上，该方法将FAST-LIO2从头累积的高程误差从81.4米降至1.36米，全轨迹对齐后残余误差从11.1米降至0.56米，且不影响水平精度。<br>
◆ 相同参数下，该方法还将LIO-SAM、KISS-ICP和GenZ-ICP的累积高程误差分别降低22倍、45倍和69倍。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41628">Khronos-2: Lifelong Spatio-Temporal Metric-Semantic SLAM with Bounded Memory</a><details><summary>摘要</summary>Khronos-2针对动态环境中长期时空度量语义SLAM地图随运行时间无限增长的问题，提出将地图规模约束于场景空间范围而非运行时长的方法。<br>
◆ 提出从形变图中近似边缘化机器人位姿的方法，并在纯平移图模型下证明该边缘化为精确且具有闭式解。<br>
◆ 证明控制点之间的耦合随时间间隔呈指数衰减，因此无需构造稠密边缘化矩阵即可构建图结构。<br>
◆ 开发终身建图模块，可在归档地图中配准重访、无需机器人轨迹即可就地校正漂移，并在保留变化证据的同时融合冗余几何。<br>
◆ 在仿真及轮式、足式、手持平台的RGB-D与激光雷达室内外实验中，Khronos-2在几乎所有指标上匹配或超过Khronos。<br>
◆ 在近一小时重访场景下，地图大小减少84.9%，且精度与未融合地图相当。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2608.19522">LF-GICP: Parameter-Free Degeneracy-Aware LiDAR Odometry via a Voxel-Normal Localizability Field</a><details><summary>摘要</summary>本文针对激光雷达里程计在隧道、走廊等几何退化环境中沿不可观测轴无界漂移、现有退化处理需按环境调参的问题，提出一种无需调参的退化感知方法。<br>
◆ 指出现有体素化GICP中协方差正则化会人为掩盖平移退化，使GN Hessian无法反映真实可观测性。<br>
◆ 提出无正则化的体素法向可定位性场，并用两个统计量刻画退化：归一化比例f0检测方向各向异性，绝对单体素质量λ0区分信息缺失（隧道）与信息稀释（稠密开阔场景）。<br>
◆ 用时间中值门控融合两个统计量，触发Fisher信息对应加权，实现自适应退化处理。<br>
◆ 仅在两条短序列上按固定规则标定一次后冻结参数，在相同评测协议下取得最低KITTI相对平移误差0.865%，并在GEODE隧道、MulRan和HeLiPR均值上优于重跑的基线方法，且无需重新调参即可泛化到四种传感器类型。<br>
◆ 实证表明直线均匀隧道沿轴向对纯激光雷达配准仍本质不可观测。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40204">NeuROAM: A Dataset for Large-Scale, Heterogeneous, Multi-Robot SLAM with Real Communication Measurements</a> · <a href="https://neufieldrobotics.github.io/NeuROAM/">代码</a><details><summary>摘要</summary>本文针对现有多机器人数据集仅覆盖协作SLAM部分挑战的问题，提出NeuROAM数据集，由五台异构机器人在东北大学波士顿校区同步采集，涵盖多楼层室内外场景与真实通信测量。<br>
◆ 数据集包含67条序列、3.95小时、12.7公里，覆盖两栋建筑14层及室外路线，含28次电梯乘坐。<br>
◆ 机器人记录双目图像、LiDAR扫描、惯性测量和机器人间链路统计，全部由共享GNSS驯服时钟打时间戳。<br>
◆ 提供统一坐标系下的真值轨迹和246个人工验证的机器人内与机器人间重访点。<br>
◆ 基准测试八个单机器人SLAM系统，发现没有方法能在完整多楼层路线上可靠跟踪，相机方法在暗光或无纹理快速运动时丢失跟踪，LiDAR方法在几何退化环境中表现不佳。<br>
◆ 用真值里程计评估两个协作SLAM系统，即使通信不受限，两者也因接受相似楼层间的错误闭环而产生扭曲的团队地图，回放实测通信链路后检测到的机器人间重访显著减少。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2610.39691">Smartphone Indoor Localization Enhanced by Hierarchical Multi-Sensor Context Recognition</a><details><summary>摘要</summary>本文提出一种由分层多传感器上下文识别增强的智能手机室内定位框架，针对PDR在航向漂移、结构转换和携带模式变化下的误差累积问题，将多传感器信息识别为环境、场景和活动概率，并转换为场景事件段与动作上下文段。其核心贡献在于用分层语义为不同类型定位误差提供定位专用校正线索，而非将所有上下文视为单一事件流或局部修正信号。实验在跨楼层与多动作轨迹上以LiDAR-SLAM为参考，验证该方法优于PDR和代表性学习惯性里程计基线。<br>
◆ 构建数据与模型联合驱动的分层上下文识别模型，输出环境、场景和活动概率并形成两类语义段。<br>
◆ 提出场景事件段约束的PDR校正机制，融合走廊航向约束、地标吸引、固定滞后回溯和垂直过渡处理。<br>
◆ 提出动作上下文段驱动的RoNIN位置补偿，针对携带模式相关漂移实现动作感知修正。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39231">MARO: Bounding Heading Drift in Single-Chip Radar Odometry with Indoor Walls</a><details><summary>摘要</summary>论文针对单芯片毫米波雷达里程计航向漂移无界增长的问题，提出利用室内正交墙体作为不漂移的航向参考，实现无需IMU和回环检测的纯雷达里程计方法MARO。<br>
◆ 方法核心：从学习的鸟瞰占据扫描中估计墙体方向，在四个90°模糊候选中通过仅偏航配准选出正确航向。<br>
◆ 创新点：对配准航向施加在模糊边界处衰减至零的修正增益，避免惯性传感器依赖。<br>
◆ 数据支撑：IQ1M数据集三个测试建筑中91%的激光雷达帧可见正交墙体，验证了墙体参考的普遍性。<br>
◆ 主要结果：18条留出轨迹上平均误差1.56米（无墙体读数时为6.40米），250米内航向误差中位数低于4°。<br>
◆ 泛化与兼容：同一锚定使Radarize误差从0.86降至0.52米、雷达惯性里程计从1.30降至0.93米；自采12个闭环零样本测试中位漂移3.4%（Radarize为8.0%）。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39182">ZeroSync: Learning Motion Matching from Paired Relative Timestamp Shifts</a><details><summary>摘要</summary>论文针对异构传感器间未知时间偏移估计中稀疏或重复运动导致对齐模糊的问题，提出ZeroSync方法，通过在共享运动表示中学习受控时间戳偏移下的时间匹配。<br>
◆ 各传感器前端将观测转换为角速度序列，输入共享评分网络进行跨传感器匹配。<br>
◆ 仅对单路信号施加时间偏移，既保留真实运动又无需绝对时钟标签即可提供监督信号。<br>
◆ 共享估计器设有两个分支，分别细化分量级和块级相关性，已知偏移用于监督两者的相对偏移分布。<br>
◆ 置信度头从运动充分且质量良好的正例和人为置零运动的负例中学习恢复成功率。<br>
◆ 在相机-IMU和LiDAR-IMU机器人数据上，学习到的残差评分提升了配对恢复且无需置信度筛选，改进在数据集内等权、跨评分骨干与未见数据集上均保持，并能在大幅注入时延下恢复下游视觉惯性与激光惯性里程计。</details></td></tr>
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
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.28101">The Bend Is in the Data: Apparent Beam Elevation Offsets in Six Public LiDAR Datasets, Estimated from Gravity</a><details><summary>摘要</summary>论文发现六个公开LiDAR数据集的点云存在系统性光束俯仰角标定误差，并提出利用数据集自身加速度计估计该偏差的无需真值轨迹的校正方法。<br>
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
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2606.00307">ScaRF-SLAM: Scale-Consistent Reconstruction with Feed-Forward Models and Classical Visual SLAM</a> · <a href="https://ori-drs.github.io/ScaRF-SLAM">代码</a><details><summary>摘要</summary>本文提出ScaRF-SLAM,一种将经典基于特征的视觉SLAM与几何基础模型(GFM)解耦融合的框架,旨在解决直接使用GFM预测进行位姿跟踪时因模型不确定性导致的精度问题。该方法利用经典SLAM实现鲁棒低延迟的位姿跟踪,而将GFM专门用于稠密建图,从而避免GFM预测误差传播到位姿估计中,同时对重建施加几何约束。系统通过多关键帧构建子图,采用轻量级的帧与子图尺度优化保证尺度一致性,并支持在线更新以反映SLAM轨迹的修正。实验表明,该方法在建筑尺度数据集上每10米误差约2厘米,在大规模户外场景中每30米误差约10厘米,重建精度较现有方法提升10%-20%。<br>
核心创新点如下:<br>
◆ 提出跟踪与建图解耦的架构,经典特征SLAM负责位姿估计,GFM专注稠密重建,避免GFM预测误差对位姿的负面影响。<br>
◆ 设计基于帧和子图的轻量级尺度优化机制,解决GFM预测中跨帧深度尺度不一致的问题,保证全局几何一致性。<br>
◆ 采用基于投影的子图内点云融合,并支持在线更新子图以同步SLAM轨迹的回环修正,实现可扩展的稠密重建。<br>
◆ 构建了一个富含回环、建筑级室内数据集,提供精确传感器轨迹与LiDAR真值,为稠密SLAM评测提供新基准。<br>
◆ 在建筑级与大规模室外场景中均验证了优越的轨迹精度和重建精度,展现出良好的可扩展性与实用性。</details></td></tr>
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

<h2 id="m-2026-11">2026-11 · 20 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 20 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2508.03672">Inland-LOAM: Voxel-Based Structural Semantic LiDAR Odometry and Mapping for Inland Waterway Navigation</a><p>针对内河航运中现有海图缺乏实时细节、传统LiDAR SLAM在水域环境易产生垂直漂移且地图缺乏语义的问题，本文提出面向内河航道的LiDAR SLAM框架Inland-LOAM。<br>
◆ 采用改进的特征提取与水面平面约束，有效抑制垂直方向漂移。<br>
◆ 提出基于体素几何分析的新流程，将三维点云转化为结构化二维语义地图，支持桥梁净空等导航参数的实时计算。<br>
◆ 设计自动化模块提取岸线并导出为轻量级、兼容IENC格式的数据。<br>
◆ 在真实数据集上的评测表明，其定位精度优于现有先进方法，生成的语义地图与岸线与实际环境吻合，为自主导航提供可靠态势感知数据。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.38137">SDF-BA: Geometric Bundle Adjustment in Signed Distance Fields for LiDAR SLAM</a><p>SDF-BA提出一种面向LiDAR SLAM的SDF几何光束法平差，联合优化机器人位姿与TSDF值，并从距离观测直接建立位姿相关的地图约束。<br>
◆ 利用有符号距离、场梯度和表面位置间的几何关系，在SDF域构造观测—地图约束，解决局部观测推断距离与全局SDF不一致的问题。<br>
◆ 将距离观测纳入统一非线性最小二乘目标，同时约束轨迹、零水平面和离面TSDF值，使地图不再只是位姿估计的固定参考。<br>
◆ 设计紧凑的TSDF优化状态以保持计算可行性。<br>
◆ 面向大规模环境，将SDF-BA嵌入基于子图的SLAM框架，局部联合优化位姿与TSDF，并通过直接基于SDF的图优化对齐子图。<br>
实验在公开LiDAR数据集上表明轨迹精度和重建质量优于代表性先进方法，消融验证了联合位姿—地图优化及零水平面外几何约束的收益。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.32335">GOLD-SLAM: Gaussian-splatting Omnidirectional LiDAR-Depth SLAM</a><p>本文提出GOLD-SLAM，一种融合全景相机与LiDAR深度先验的全向高斯泼溅SLAM系统，在球形域完成跟踪与建图，兼顾高质量渲染和几何重建。<br>
◆ 在LiDAR覆盖不足区域利用跟踪到的视觉特征辅助位姿估计，缓解全景视场与LiDAR视场不匹配问题。<br>
◆ 提出深度感知地图扩展与修剪DAEP，抑制新观测表面覆盖不足和增量建图中的漂浮伪影。<br>
◆ 构建WHOLE无人机数据集，覆盖弱几何、高动态、全向、低光和简单场景，支持更全面评测。<br>
◆ 在公开基准与WHOLE上取得有竞争力渲染质量，较现有全景基线平均PSNR提升5.56至9.10 dB，平均Depth-L1降低71.9%至83.9%。<br>
此外，在Jetson Orin NX上验证嵌入配置可在线运行，但重建质量有所折衷。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30166">Toward Open Room-Scale Scanning with Consumer LiDAR via Depth-Inertial Odometry</a><p>论文针对消费级LiDAR室内扫描依赖ARKit黑箱、无法追溯误差来源的问题，提出开源可检查的深度-惯性里程计方案Mobile-LIO。<br>
◆ 方法上完全不用ARKit位姿，仅凭手机深度与惯性数据实现室内尺度扫描，各阶段均可检查。<br>
◆ 在七个ScanNet++ iPhone录制上全部完成，与ARKit参考偏差0.2–2.0米，而六个开源LiDAR-惯性估计器42次运行中41次偏差至少4.46米。<br>
◆ iPhone 15 Pro Max上修正版在15次回放中14次跟上传感器，数据集结果基于修正前的估计器。<br>
◆ 与激光扫描网格对比，3米内记录深度中位偏差1–5厘米，ARKit位姿融合地图中位偏差1.8–2.3厘米，Mobile-LIO为8–17厘米。<br>
◆ 借助开源可检查性定位误差来源：最大误差场景中无噪声渲染深度将偏差从1.97米降至0.04米，说明记录深度误差（5–7米处达20–54厘米）与估计器共同作用。<br>
◆ 结论是设备端开放室内扫描可行，但精度尚不及ARKit位姿地图，后者也仅勉强达到USIBD最粗精度等级LOA10。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27633">Instant-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Compact Geometry and a Bounded Single-Reference-Frame Map</a> · <a href="https://github.com/Faker-0714/Instant-LIVO.git">代码</a><p>Instant-LIVO针对资源受限平台上LIVO部署困难的问题，提出一种紧耦合高速实时LiDAR-惯性-视觉里程计系统。<br>
◆ 提出基于空间哈希OctVox的紧凑几何地图，并用缓存辅助的启发式分阶段KNN搜索加速局部邻域检索与平面拟合。<br>
◆ 设计有界单参考帧视觉地图，依据跟踪状态自适应更新参考帧，并采用Schmidt型不确定性感知光度融合维持参考位姿与当前状态的相关性。<br>
◆ 通过IMU预测、LiDAR几何校正和视觉光度校正的串行流程实现多传感器融合。<br>
◆ 在32个公开基准和自采数据集上，X86与ARM平台平均处理速度分别提升约2.3倍和2.1倍，峰值内存降至约1/20和1/13。<br>
◆ 实验表明该方法在精度与计算效率上均优于现有LIO和LIVO基线。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.10566">Recursive Bayesian Monitoring of SLAM Failures for LiDAR-Based UAV Navigation</a><p>本文针对激光雷达无人机SLAM中几何表现型故障难以检测的问题，提出仅依赖SLAM后端几何输出的场景几何一致性监测器。<br>
◆ 方法用递归潜在体素几何表示重访局部区域，将当前观测与可信延拓解释及弱非传播参考解释进行对比，生成体素级证据差异并聚合为固定边界监测信号，实现在线故障判定与下游安全响应。<br>
◆ 该方法不依赖先验地图、估计器内部变量或冗余传感，适用于部署型与资源受限机器人。<br>
◆ 可检测累积漂移、突发误配准和后端地图损坏等几何表现型故障。<br>
◆ 在自采集序列上实现4/4故障后有效声明且无故障前误报，在五个损坏GEODE序列中全部检出且五个几何一致序列无误报。<br>
◆ 仅增加0.1–0.2%绝对CPU负载，并支持无人机闭环检测—隔离—恢复流程。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22850">Pelorus: Resource-Aware Lidar-Inertial Odometry</a><p>Pelorus针对激光雷达惯性里程计在线处理高分辨率点云时内存与算力无界的问题，提出一种资源感知的LIO方法，核心是固定容量多分辨率体素正态分布地图与迭代等变状态估计器。<br>
◆ 采用基于相关性的地图逐出策略，使地图内存保持有界，避免随运行时间无限增长。<br>
◆ 引入成熟度加权的图更新机制，抑制不一致观测对地图与状态估计的干扰。<br>
◆ 管线支持CPU与GPU并行运行，并提供CUDA、Vulkan、Metal后端，实现GPU卸载。<br>
◆ 在三个公开数据集五个序列上，十项指标中七项取得最低相对位姿误差，内存占用小且有界。<br>
◆ 使用GPU卸载时CPU负载为所有对比方法中最低，在Jetson Orin NX上以10Hz处理128线激光雷达。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22047">SE(3)-LIVOM: Adaptive Multi-LiDAR-Inertial-Visual Odometry and Mapping</a> · <a href="https://github.com/url-kaist/se3-livom-comfort">代码</a><p>本文针对GrandTour数据集中腿足机器人在坍塌建筑、工地和雪地等复杂场景下的实时定位与建图问题，提出SE(3)-LIVOM多传感器融合里程计与建图系统。<br>
◆ 将SE(3)-LIO前端扩展到多LiDAR与相机融合，实现双LiDAR、单相机和IMU的实时运行。<br>
◆ 提出自适应降采样策略，使单帧扫描处理时间在场景内和跨场景均保持在约35毫秒。<br>
◆ 设计在线后端，通过子图上的平面束调整与增量位姿图优化来校正漂移。<br>
◆ 所有场景采用单一配置，在六个测试场景上取得平均ATE 1.40厘米的精度。<br>
◆ 该系统获得IROS 2026 COMFORT挑战赛总冠军，代码已开源。</p></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2611.19765">M-CROSS: A Multisensor Simulation Dataset for SLAM across Water--Land Transitions</a><p>论文针对水陆跨域机器人SLAM在介质切换时传感器特性突变、现有数据集与指标无法刻画过渡期退化与失败的问题，提出首个面向连续水陆过渡的多传感器仿真数据集与基准M-CROSS。<br>
◆ 数据集提供LiDAR、声呐、双目相机、IMU、DVL与深度测量的同步数据，含6DoF位姿真值、逐传感器介质状态标注及介质相关的传感器退化模型。<br>
◆ 提出过渡感知评测协议，包括轨迹完成率TCR、分段绝对位姿误差PW-APE、过渡终点误差TEE和过渡存活期TSP四项指标。<br>
◆ 四项指标分别衡量轨迹完成度、单一域内精度、过渡引发的误差以及长时间部分浸没下的定位存活能力。<br>
◆ 对6种代表性SLAM系统的实验表明，现有方法无法在全套水陆过渡中同时保持定位精度与轨迹连续性，普遍出现过渡漂移、轨迹断裂与跟踪失败。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16918">CT-SGAL-LIO: Causal Continuous Time Refinement of Discrete LiDAR Inertial Odometry</a><p>论文针对离散LiDAR惯性里程计后验位姿流在短时域内易振荡的问题，提出CT-SGAL-LIO连续时间精化模块，在不修改原SGal(3)估计器的前提下对其后验位姿流进行平滑。<br>
◆ 方法核心是在投影后的SGal(3)后验上直接做连续时间轨迹精化，对近期位姿的有界窗口拟合三次轨迹，并在小的固定滞后处求值。<br>
◆ 由于查询时刻落在已观测区间内，精化位姿通过插值而非外推获得，从而在保持因果性的同时实现平滑。<br>
◆ 在GRAND-TOUR、MCD和GEODE三个公开基准的17个序列上提升了相对轨迹精度，同时基本保持全局精度。<br>
◆ RTE在GRAND-TOUR上最高提升70%，在GEODE全部7个序列上降低9.9%至51.1%。<br>
◆ 19.5分钟R-Campus实验中后验跳变减少85.4%，首尾差距仅变化4.7毫米。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16752">AgriSense: Vision-Language Decision Support and Robotic Intervention in a Virtual Greenhouse Copy title</a><p>论文针对虚拟温室中自主机器人需集成感知、导航、环境调控与植株级干预的问题，提出AgriSense框架，结合Isaac Sim虚拟温室、四足移动操作臂、RGB与LiDAR惯性传感、环境控制及监督式视觉语言决策支持。<br>
◆ 方法上采用冻结的DINOv2与BERT编码器并融合结构化环境输入，联合预测十二项环境参考值、目标区域与干预标志。<br>
◆ 检查点回放复现43个区域决策中的41个；五种随机种子下完整、去图像、去语言三种配置在源分组测试集上均达44个区域决策中的43个正确，无多模态增量增益证据。<br>
◆ 完整模型温度平均绝对误差0.249摄氏度、湿度2.030个百分点、土壤湿度0.997个百分点；仅传感器输入区域准确率与完整模型相当，仅语言输入为68.64%。<br>
◆ 外部真实图像基准显示分布偏移局限；五条离线Point-LIO路线刚体对齐轨迹误差5.22至17.32毫米，40个虚拟臂目标中32个通过几何验收。<br>
◆ 六项长时程气候案例与故障协议刻画集成边界，导航与集成处理依赖仿真器状态输入，物理温室性能与农艺疗效尚未验证。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16205">QVS-LIVO RiskMap: Health- and Information-Aware View Selection for Multi-Camera LIVO and Off-Road Risk Mapping</a> · <a href="https://github.com/zihanPan-HIT/QVS-LIVO">代码</a><p>论文针对越野环境下多相机观测可靠性差异大、退化几何约束难以互补的问题，提出QVS-LIVO RiskMap方法，将状态估计的视觉处理与语义建图的视觉处理解耦。<br>
◆ 前端在共享激光惯性后验上进行只读预跟踪，结合观测健康度与几何互补性评估各相机，并通过通道健康记忆与切换迟滞机制最多选择一个合格视图进行直接光度校正，无合格视图或校正未通过时保留后验。<br>
◆ 建图后端在共享世界栅格中融合所有可用视图的语义观测，利用车辆尺度几何约束语义风险修正，并以时空证据支持风险确认，输出局部BEV风险图和带障碍实例体素的全局2.5D语义地形风险图。<br>
◆ 在两条野外序列上水平RMSE分别为0.910 m和1.664 m，在退化长路线序列上较FAST-LIO2降低误差43.3%。<br>
◆ 在包含丢帧、黑帧和60 ms时间戳偏移的12种受控相机故障配置下均保持完整轨迹，误差为1.54-2.23 m。<br>
◆ 部署于NVIDIA Jetson AGX Orin时局部与全局建图频率分别为9.94 Hz和2.00 Hz，局部建图中位延迟32.4 ms，验证了实时可行性。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.09045">When to Trust the BIM: Identifiability-Aware LiDAR-Inertial--BIM Fusion under As-Built Deviations</a><p>论文针对BIM作为激光惯性里程计全局参考时，扫描与BIM不一致可能源于位姿误差、竣工偏差或房间偏移且部分几何下观测无法区分的问题，将其形式化为三类故障的归因识别问题，并提出可辨识性感知的融合方法。<br>
◆ 方法核心是推导出归因何时可能的几何判据，据此仅在故障可归因时报告归因，否则保留候选、在歧义方向上推迟BIM更新与位姿修正，待新参考到达后恢复。<br>
◆ 预注册二维实验中，在可检测但不可归因的情形下，该方法条件错误率为0.83%，而基于不确定性弃权的基线在同回答率下为31.67%。<br>
◆ 在5,600个可归因案例中，方法5,574次给出唯一归因且无错误归因。<br>
◆ 在实验室房间IFC模型与SLABIM数据集三层楼的配对故障注入中，方法未产生任何误目标归因（实验室168个条件中0次，SLABIM 1,302个条件中0次），并正确归因了实验室全部8个预计可归因故障。<br>
◆ 两个复现基线在所有设置下均产生了误目标结构标记，凸显该方法在抑制错误BIM更新方面的优势。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2606.16881">SGM-SLAM: Scene Graph Matching for Data-Efficient Distributed SLAM</a><p>本文提出了一种面向多机器人团队的数据高效分布式SLAM框架，利用场景图匹配来识别机器人间的测量约束。<br>
◆首次仅利用对象标签和质心进行场景图匹配以识别机器人间约束，区别于以往依赖特征级匹配的方法。<br>
◆创新性地通过融合RGB-LiDAR点云构建场景图，生成语义分割点云层与离散有界对象层伴随机器人轨迹。<br>
◆通过协作交换与匹配邻居机器人的对象数据完成场景图匹配，并采用多步数据交换与优化过程最大化通信效率。<br>
该框架在室内外真实腿式机器人及仿真数据集上均验证了其有效性与高效性。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07463">FREE-LIVO: Physically Decoupled Yet Tightly Coupled LiDAR-Inertial-Visual Odometry</a><p>FREE-LIVO提出一种面向模块化异构机器人系统的紧耦合LiDAR-惯性-视觉里程计，核心贡献是在不依赖刚性LiDAR-相机外参和LiDAR-相机时间同步的条件下实现鲁棒状态估计。<br>
◆无需固定LiDAR-相机相对位姿和精确时间同步，即可联合优化多传感器状态。<br>
◆利用生成模型由单次LiDAR扫描生成密集强度图，并用预训练图像特征匹配器建立相机图像与LiDAR强度图的3D点到像素对应。<br>
◆由该对应构造跨采集时刻的重投影因子，并与点云配准、视觉特征跟踪及各传感器IMU约束放入同一因子图联合优化。<br>
在M3DGR六个序列上，无外参时平均ATE RMSE为0.45米，且在最高0.5秒时间同步误差下精度退化很小。<br>
将LiDAR和相机分别安装在不同机器人上的实验表明，该方法还能联合估计独立运动传感器的轨迹。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03106">A Tightly Coupled Magnetic-Inertial SLAM System for Field Robots</a><p>本文提出紧耦合磁惯性SLAM系统MISLAM，仅使用IMU与九磁强计阵列，不依赖外部里程计或平台特定运动假设。<br>
◆ 创新性地将惯性导航模型与局部多项式磁场模型结合用于短期运动估计，并利用全局高斯过程磁场模型和误差状态卡尔曼滤波进行漂移校正。<br>
◆ 实现无需视觉、激光、轮式里程计或预装基础设施的紧耦合磁惯性融合，适用于GNSS拒止及粉尘、烟雾、弱光等退化环境。<br>
◆ 面向地面与空中机器人等现场机器人场景，提供不依赖可见性和轮地接触的补充定位模态。<br>
在三个室内手持数据集上，总端点闭合误差相对磁惯性里程计降低45.7%至78.0%；弱光下视觉惯性里程计失效后仍保持跟踪，水平闭合误差0.332米，但垂直漂移仍是限制。<br>
结果表明磁惯性SLAM可作为视觉退化条件下机器人传感器套件的有力补充定位方案。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2508.03672">Inland-LOAM: Voxel-Based Structural Semantic LiDAR Odometry and Mapping for Inland Waterway Navigation</a><details><summary>摘要</summary>针对内河航运中现有海图缺乏实时细节、传统LiDAR SLAM在水域环境易产生垂直漂移且地图缺乏语义的问题，本文提出面向内河航道的LiDAR SLAM框架Inland-LOAM。<br>
◆ 采用改进的特征提取与水面平面约束，有效抑制垂直方向漂移。<br>
◆ 提出基于体素几何分析的新流程，将三维点云转化为结构化二维语义地图，支持桥梁净空等导航参数的实时计算。<br>
◆ 设计自动化模块提取岸线并导出为轻量级、兼容IENC格式的数据。<br>
◆ 在真实数据集上的评测表明，其定位精度优于现有先进方法，生成的语义地图与岸线与实际环境吻合，为自主导航提供可靠态势感知数据。</details></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.38137">SDF-BA: Geometric Bundle Adjustment in Signed Distance Fields for LiDAR SLAM</a><details><summary>摘要</summary>SDF-BA提出一种面向LiDAR SLAM的SDF几何光束法平差，联合优化机器人位姿与TSDF值，并从距离观测直接建立位姿相关的地图约束。<br>
◆ 利用有符号距离、场梯度和表面位置间的几何关系，在SDF域构造观测—地图约束，解决局部观测推断距离与全局SDF不一致的问题。<br>
◆ 将距离观测纳入统一非线性最小二乘目标，同时约束轨迹、零水平面和离面TSDF值，使地图不再只是位姿估计的固定参考。<br>
◆ 设计紧凑的TSDF优化状态以保持计算可行性。<br>
◆ 面向大规模环境，将SDF-BA嵌入基于子图的SLAM框架，局部联合优化位姿与TSDF，并通过直接基于SDF的图优化对齐子图。<br>
实验在公开LiDAR数据集上表明轨迹精度和重建质量优于代表性先进方法，消融验证了联合位姿—地图优化及零水平面外几何约束的收益。</details></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.32335">GOLD-SLAM: Gaussian-splatting Omnidirectional LiDAR-Depth SLAM</a><details><summary>摘要</summary>本文提出GOLD-SLAM，一种融合全景相机与LiDAR深度先验的全向高斯泼溅SLAM系统，在球形域完成跟踪与建图，兼顾高质量渲染和几何重建。<br>
◆ 在LiDAR覆盖不足区域利用跟踪到的视觉特征辅助位姿估计，缓解全景视场与LiDAR视场不匹配问题。<br>
◆ 提出深度感知地图扩展与修剪DAEP，抑制新观测表面覆盖不足和增量建图中的漂浮伪影。<br>
◆ 构建WHOLE无人机数据集，覆盖弱几何、高动态、全向、低光和简单场景，支持更全面评测。<br>
◆ 在公开基准与WHOLE上取得有竞争力渲染质量，较现有全景基线平均PSNR提升5.56至9.10 dB，平均Depth-L1降低71.9%至83.9%。<br>
此外，在Jetson Orin NX上验证嵌入配置可在线运行，但重建质量有所折衷。</details></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30166">Toward Open Room-Scale Scanning with Consumer LiDAR via Depth-Inertial Odometry</a><details><summary>摘要</summary>论文针对消费级LiDAR室内扫描依赖ARKit黑箱、无法追溯误差来源的问题，提出开源可检查的深度-惯性里程计方案Mobile-LIO。<br>
◆ 方法上完全不用ARKit位姿，仅凭手机深度与惯性数据实现室内尺度扫描，各阶段均可检查。<br>
◆ 在七个ScanNet++ iPhone录制上全部完成，与ARKit参考偏差0.2–2.0米，而六个开源LiDAR-惯性估计器42次运行中41次偏差至少4.46米。<br>
◆ iPhone 15 Pro Max上修正版在15次回放中14次跟上传感器，数据集结果基于修正前的估计器。<br>
◆ 与激光扫描网格对比，3米内记录深度中位偏差1–5厘米，ARKit位姿融合地图中位偏差1.8–2.3厘米，Mobile-LIO为8–17厘米。<br>
◆ 借助开源可检查性定位误差来源：最大误差场景中无噪声渲染深度将偏差从1.97米降至0.04米，说明记录深度误差（5–7米处达20–54厘米）与估计器共同作用。<br>
◆ 结论是设备端开放室内扫描可行，但精度尚不及ARKit位姿地图，后者也仅勉强达到USIBD最粗精度等级LOA10。</details></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27633">Instant-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Compact Geometry and a Bounded Single-Reference-Frame Map</a> · <a href="https://github.com/Faker-0714/Instant-LIVO.git">代码</a><details><summary>摘要</summary>Instant-LIVO针对资源受限平台上LIVO部署困难的问题，提出一种紧耦合高速实时LiDAR-惯性-视觉里程计系统。<br>
◆ 提出基于空间哈希OctVox的紧凑几何地图，并用缓存辅助的启发式分阶段KNN搜索加速局部邻域检索与平面拟合。<br>
◆ 设计有界单参考帧视觉地图，依据跟踪状态自适应更新参考帧，并采用Schmidt型不确定性感知光度融合维持参考位姿与当前状态的相关性。<br>
◆ 通过IMU预测、LiDAR几何校正和视觉光度校正的串行流程实现多传感器融合。<br>
◆ 在32个公开基准和自采数据集上，X86与ARM平台平均处理速度分别提升约2.3倍和2.1倍，峰值内存降至约1/20和1/13。<br>
◆ 实验表明该方法在精度与计算效率上均优于现有LIO和LIVO基线。</details></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.10566">Recursive Bayesian Monitoring of SLAM Failures for LiDAR-Based UAV Navigation</a><details><summary>摘要</summary>本文针对激光雷达无人机SLAM中几何表现型故障难以检测的问题，提出仅依赖SLAM后端几何输出的场景几何一致性监测器。<br>
◆ 方法用递归潜在体素几何表示重访局部区域，将当前观测与可信延拓解释及弱非传播参考解释进行对比，生成体素级证据差异并聚合为固定边界监测信号，实现在线故障判定与下游安全响应。<br>
◆ 该方法不依赖先验地图、估计器内部变量或冗余传感，适用于部署型与资源受限机器人。<br>
◆ 可检测累积漂移、突发误配准和后端地图损坏等几何表现型故障。<br>
◆ 在自采集序列上实现4/4故障后有效声明且无故障前误报，在五个损坏GEODE序列中全部检出且五个几何一致序列无误报。<br>
◆ 仅增加0.1–0.2%绝对CPU负载，并支持无人机闭环检测—隔离—恢复流程。</details></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22850">Pelorus: Resource-Aware Lidar-Inertial Odometry</a><details><summary>摘要</summary>Pelorus针对激光雷达惯性里程计在线处理高分辨率点云时内存与算力无界的问题，提出一种资源感知的LIO方法，核心是固定容量多分辨率体素正态分布地图与迭代等变状态估计器。<br>
◆ 采用基于相关性的地图逐出策略，使地图内存保持有界，避免随运行时间无限增长。<br>
◆ 引入成熟度加权的图更新机制，抑制不一致观测对地图与状态估计的干扰。<br>
◆ 管线支持CPU与GPU并行运行，并提供CUDA、Vulkan、Metal后端，实现GPU卸载。<br>
◆ 在三个公开数据集五个序列上，十项指标中七项取得最低相对位姿误差，内存占用小且有界。<br>
◆ 使用GPU卸载时CPU负载为所有对比方法中最低，在Jetson Orin NX上以10Hz处理128线激光雷达。</details></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22047">SE(3)-LIVOM: Adaptive Multi-LiDAR-Inertial-Visual Odometry and Mapping</a> · <a href="https://github.com/url-kaist/se3-livom-comfort">代码</a><details><summary>摘要</summary>本文针对GrandTour数据集中腿足机器人在坍塌建筑、工地和雪地等复杂场景下的实时定位与建图问题，提出SE(3)-LIVOM多传感器融合里程计与建图系统。<br>
◆ 将SE(3)-LIO前端扩展到多LiDAR与相机融合，实现双LiDAR、单相机和IMU的实时运行。<br>
◆ 提出自适应降采样策略，使单帧扫描处理时间在场景内和跨场景均保持在约35毫秒。<br>
◆ 设计在线后端，通过子图上的平面束调整与增量位姿图优化来校正漂移。<br>
◆ 所有场景采用单一配置，在六个测试场景上取得平均ATE 1.40厘米的精度。<br>
◆ 该系统获得IROS 2026 COMFORT挑战赛总冠军，代码已开源。</details></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2611.19765">M-CROSS: A Multisensor Simulation Dataset for SLAM across Water--Land Transitions</a><details><summary>摘要</summary>论文针对水陆跨域机器人SLAM在介质切换时传感器特性突变、现有数据集与指标无法刻画过渡期退化与失败的问题，提出首个面向连续水陆过渡的多传感器仿真数据集与基准M-CROSS。<br>
◆ 数据集提供LiDAR、声呐、双目相机、IMU、DVL与深度测量的同步数据，含6DoF位姿真值、逐传感器介质状态标注及介质相关的传感器退化模型。<br>
◆ 提出过渡感知评测协议，包括轨迹完成率TCR、分段绝对位姿误差PW-APE、过渡终点误差TEE和过渡存活期TSP四项指标。<br>
◆ 四项指标分别衡量轨迹完成度、单一域内精度、过渡引发的误差以及长时间部分浸没下的定位存活能力。<br>
◆ 对6种代表性SLAM系统的实验表明，现有方法无法在全套水陆过渡中同时保持定位精度与轨迹连续性，普遍出现过渡漂移、轨迹断裂与跟踪失败。</details></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16918">CT-SGAL-LIO: Causal Continuous Time Refinement of Discrete LiDAR Inertial Odometry</a><details><summary>摘要</summary>论文针对离散LiDAR惯性里程计后验位姿流在短时域内易振荡的问题，提出CT-SGAL-LIO连续时间精化模块，在不修改原SGal(3)估计器的前提下对其后验位姿流进行平滑。<br>
◆ 方法核心是在投影后的SGal(3)后验上直接做连续时间轨迹精化，对近期位姿的有界窗口拟合三次轨迹，并在小的固定滞后处求值。<br>
◆ 由于查询时刻落在已观测区间内，精化位姿通过插值而非外推获得，从而在保持因果性的同时实现平滑。<br>
◆ 在GRAND-TOUR、MCD和GEODE三个公开基准的17个序列上提升了相对轨迹精度，同时基本保持全局精度。<br>
◆ RTE在GRAND-TOUR上最高提升70%，在GEODE全部7个序列上降低9.9%至51.1%。<br>
◆ 19.5分钟R-Campus实验中后验跳变减少85.4%，首尾差距仅变化4.7毫米。</details></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16752">AgriSense: Vision-Language Decision Support and Robotic Intervention in a Virtual Greenhouse Copy title</a><details><summary>摘要</summary>论文针对虚拟温室中自主机器人需集成感知、导航、环境调控与植株级干预的问题，提出AgriSense框架，结合Isaac Sim虚拟温室、四足移动操作臂、RGB与LiDAR惯性传感、环境控制及监督式视觉语言决策支持。<br>
◆ 方法上采用冻结的DINOv2与BERT编码器并融合结构化环境输入，联合预测十二项环境参考值、目标区域与干预标志。<br>
◆ 检查点回放复现43个区域决策中的41个；五种随机种子下完整、去图像、去语言三种配置在源分组测试集上均达44个区域决策中的43个正确，无多模态增量增益证据。<br>
◆ 完整模型温度平均绝对误差0.249摄氏度、湿度2.030个百分点、土壤湿度0.997个百分点；仅传感器输入区域准确率与完整模型相当，仅语言输入为68.64%。<br>
◆ 外部真实图像基准显示分布偏移局限；五条离线Point-LIO路线刚体对齐轨迹误差5.22至17.32毫米，40个虚拟臂目标中32个通过几何验收。<br>
◆ 六项长时程气候案例与故障协议刻画集成边界，导航与集成处理依赖仿真器状态输入，物理温室性能与农艺疗效尚未验证。</details></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16205">QVS-LIVO RiskMap: Health- and Information-Aware View Selection for Multi-Camera LIVO and Off-Road Risk Mapping</a> · <a href="https://github.com/zihanPan-HIT/QVS-LIVO">代码</a><details><summary>摘要</summary>论文针对越野环境下多相机观测可靠性差异大、退化几何约束难以互补的问题，提出QVS-LIVO RiskMap方法，将状态估计的视觉处理与语义建图的视觉处理解耦。<br>
◆ 前端在共享激光惯性后验上进行只读预跟踪，结合观测健康度与几何互补性评估各相机，并通过通道健康记忆与切换迟滞机制最多选择一个合格视图进行直接光度校正，无合格视图或校正未通过时保留后验。<br>
◆ 建图后端在共享世界栅格中融合所有可用视图的语义观测，利用车辆尺度几何约束语义风险修正，并以时空证据支持风险确认，输出局部BEV风险图和带障碍实例体素的全局2.5D语义地形风险图。<br>
◆ 在两条野外序列上水平RMSE分别为0.910 m和1.664 m，在退化长路线序列上较FAST-LIO2降低误差43.3%。<br>
◆ 在包含丢帧、黑帧和60 ms时间戳偏移的12种受控相机故障配置下均保持完整轨迹，误差为1.54-2.23 m。<br>
◆ 部署于NVIDIA Jetson AGX Orin时局部与全局建图频率分别为9.94 Hz和2.00 Hz，局部建图中位延迟32.4 ms，验证了实时可行性。</details></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.09045">When to Trust the BIM: Identifiability-Aware LiDAR-Inertial--BIM Fusion under As-Built Deviations</a><details><summary>摘要</summary>论文针对BIM作为激光惯性里程计全局参考时，扫描与BIM不一致可能源于位姿误差、竣工偏差或房间偏移且部分几何下观测无法区分的问题，将其形式化为三类故障的归因识别问题，并提出可辨识性感知的融合方法。<br>
◆ 方法核心是推导出归因何时可能的几何判据，据此仅在故障可归因时报告归因，否则保留候选、在歧义方向上推迟BIM更新与位姿修正，待新参考到达后恢复。<br>
◆ 预注册二维实验中，在可检测但不可归因的情形下，该方法条件错误率为0.83%，而基于不确定性弃权的基线在同回答率下为31.67%。<br>
◆ 在5,600个可归因案例中，方法5,574次给出唯一归因且无错误归因。<br>
◆ 在实验室房间IFC模型与SLABIM数据集三层楼的配对故障注入中，方法未产生任何误目标归因（实验室168个条件中0次，SLABIM 1,302个条件中0次），并正确归因了实验室全部8个预计可归因故障。<br>
◆ 两个复现基线在所有设置下均产生了误目标结构标记，凸显该方法在抑制错误BIM更新方面的优势。</details></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2606.16881">SGM-SLAM: Scene Graph Matching for Data-Efficient Distributed SLAM</a><details><summary>摘要</summary>本文提出了一种面向多机器人团队的数据高效分布式SLAM框架，利用场景图匹配来识别机器人间的测量约束。<br>
◆首次仅利用对象标签和质心进行场景图匹配以识别机器人间约束，区别于以往依赖特征级匹配的方法。<br>
◆创新性地通过融合RGB-LiDAR点云构建场景图，生成语义分割点云层与离散有界对象层伴随机器人轨迹。<br>
◆通过协作交换与匹配邻居机器人的对象数据完成场景图匹配，并采用多步数据交换与优化过程最大化通信效率。<br>
该框架在室内外真实腿式机器人及仿真数据集上均验证了其有效性与高效性。</details></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07463">FREE-LIVO: Physically Decoupled Yet Tightly Coupled LiDAR-Inertial-Visual Odometry</a><details><summary>摘要</summary>FREE-LIVO提出一种面向模块化异构机器人系统的紧耦合LiDAR-惯性-视觉里程计，核心贡献是在不依赖刚性LiDAR-相机外参和LiDAR-相机时间同步的条件下实现鲁棒状态估计。<br>
◆无需固定LiDAR-相机相对位姿和精确时间同步，即可联合优化多传感器状态。<br>
◆利用生成模型由单次LiDAR扫描生成密集强度图，并用预训练图像特征匹配器建立相机图像与LiDAR强度图的3D点到像素对应。<br>
◆由该对应构造跨采集时刻的重投影因子，并与点云配准、视觉特征跟踪及各传感器IMU约束放入同一因子图联合优化。<br>
在M3DGR六个序列上，无外参时平均ATE RMSE为0.45米，且在最高0.5秒时间同步误差下精度退化很小。<br>
将LiDAR和相机分别安装在不同机器人上的实验表明，该方法还能联合估计独立运动传感器的轨迹。</details></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03106">A Tightly Coupled Magnetic-Inertial SLAM System for Field Robots</a><details><summary>摘要</summary>本文提出紧耦合磁惯性SLAM系统MISLAM，仅使用IMU与九磁强计阵列，不依赖外部里程计或平台特定运动假设。<br>
◆ 创新性地将惯性导航模型与局部多项式磁场模型结合用于短期运动估计，并利用全局高斯过程磁场模型和误差状态卡尔曼滤波进行漂移校正。<br>
◆ 实现无需视觉、激光、轮式里程计或预装基础设施的紧耦合磁惯性融合，适用于GNSS拒止及粉尘、烟雾、弱光等退化环境。<br>
◆ 面向地面与空中机器人等现场机器人场景，提供不依赖可见性和轮地接触的补充定位模态。<br>
在三个室内手持数据集上，总端点闭合误差相对磁惯性里程计降低45.7%至78.0%；弱光下视觉惯性里程计失效后仍保持跟踪，水平闭合误差0.332米，但垂直漂移仍是限制。<br>
结果表明磁惯性SLAM可作为视觉退化条件下机器人传感器套件的有力补充定位方案。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-10">2026-10 · 21 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 21 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2605.09383">Safety-Critical LiDAR-Inertial Odometry with On-Manifold Deterministic Protection Level</a><p>本文针对现有机器人导航系统缺乏在线安全评估保护水平的问题，提出一种基于新型流形集员滤波器的安全关键激光雷达惯性里程计，能够提供确定性保护水平。<br>
◆ 采用未知但有界假设，推导出ICP算法中点云噪声与估计不确定性之间的简洁闭式关系。<br>
◆ 基于该关系设计流形椭球集员滤波器（OM-ESMF），并将其集成到LIO系统中。<br>
◆ 利用集员滤波器的性质，输出估计位置的可行集作为确定性保护水平，为机器人下游自主操作提供安全参考。<br>
◆ 实验结果表明，该系统能在多种环境中为不同机器人提供有效的确定性在线安全参考。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37602">RESPLE2: Inertial-Informed Recursive Non-Uniform Spline Estimation for Multi-Sensor Odometry with Global Refinement</a> · <a href="https://github.com/ASIG-X/RESPLE2">代码</a><p>本文针对多传感器里程计在剧烈运动下的状态估计问题，提出RESPLE2——基于非均匀B样条表示6自由度运动的递归多传感器状态估计框架。<br>
◆ 利用节点钳制边界性质，提出由惯性运动学直接驱动控制点精确预测的理论机制，并使节点布局自适应于运动与测量可用性。<br>
◆ 在迭代扩展卡尔曼滤波中仅用部分惯性测量完成预测，并通过重置步骤在节点扩展时保持轨迹一致性，更新步骤则以连续时间观测模型在原生时间戳融合LiDAR、相机、IMU与腿部运动学等异构传感器。<br>
◆ 提出轻量级全局优化模块，基于LiDAR-视觉线索构造回环约束，直接精化非均匀B样条控制点。<br>
◆ 在手持、履带、足式及空地混合平台等公开与自采数据集上（含极端加速度的高动态机动）验证，精度与鲁棒性达到或优于现有先进多传感器里程计系统，且保持实时运行。<br>
◆ 开源代码与实验数据集已发布。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2602.16870">Boreas Road Trip: A Multi-Sensor Autonomous Driving Dataset on Challenging Roads</a><p>本文针对现有自动驾驶数据集多集中于简单驾驶环境、算法易过拟合的问题，提出Boreas-RT多传感器数据集，将Boreas数据集扩展至多样且具挑战性的新路线，以统一评估多模态算法。<br>
◆ 数据集包含9条真实路线、60个序列，总里程643公里，每条路线多次采集以支持在相同环境下评估交通与天气变化的影响。<br>
◆ 采集平台集成5MP相机、360度Navtech多普勒旋转雷达、128线Velodyne激光雷达、Aeva FMCW多普勒激光雷达、IMU与轮速编码器，并提供厘米级GNSS-INS真值及精确内外参标定。<br>
◆ 提供公开开发工具包与在线排行榜，支持里程计和度量定位任务的统一评测。<br>
◆ 基准实验表明，许多先进里程计与定位算法在简单环境中过拟合，在Boreas-RT挑战性路线上性能显著下降，凸显了该数据集对多模态算法鲁棒性评估的价值。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.35363">Resilient Decentralized Radar-LiDAR-Inertial Odometry in Challenging Subterranean Environments</a><p>本文针对GPS拒止且受烟雾、粉尘或雾影响导致视觉退化的地下环境中定位难题，提出一种融合LiDAR、FMCW雷达与惯性传感的弹性去中心化LRIO框架。<br>
◆ 核心创新是自适应残差阈值机制（ART），可自主检测传感器随时间退化并选择性调整融合过程，减少不可靠测量影响。<br>
◆ 采用鲁棒容错最优信息滤波器（RETOIF）构建去中心化融合架构，以故障感知方式集成LiDAR-惯性与多路雷达-惯性里程计估计。<br>
◆ 该架构增强了对环境扰动和间歇性传感器故障的弹性，发挥雷达在颗粒遮挡下的鲁棒性与LiDAR高分辨率空间感知的互补优势。<br>
◆ 在无烟地下隧道实验中，RETOIF的定位RMSE为2.1733，优于传统集中式LRIO的2.9929，降低27.4%。<br>
◆ 实验还验证了框架在烟雾导致传感器退化条件下仍能维持位姿估计，展现其在地下自主导航与建图中的潜力。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2607.06464">Hilti-Trimble-Oxford Dataset: 360 Visual-Inertial Benchmark with Floor Plan Priors for SLAM and Localization</a><p>本文针对建筑工地自动进度监测的需求，发布了一个高质量的360度视觉惯性数据集，涵盖某建筑项目八个月间七个楼层的三十条视觉惯性序列，真实反映了光照变化、工人移动、快速运动和重复结构等实际挑战。<br>
◆ 数据集采用高精度的LiDAR-惯性SLAM系统作为地面真值，与360相机刚性连接，在施工环境中同时提供视觉惯性数据和激光真值轨迹，结合楼层平面先验信息，支持SLAM和楼层平面参考定位两类任务。<br>
◆ 论文还组织了公开研究挑战赛，吸引了62支队伍参与SLAM评估、22支队伍参与定位评估，并报告了全球顶尖系统的基准结果。<br>
◆ 挑战赛结果揭示了楼层平面参考定位在建筑环境中仍具较高难度，定位误差明显高于SLAM，凸显了该领域研究的必要性。<br>
该数据集和基准已公开，将为视觉SLAM、定位及建筑进度监测的持续研究提供重要支撑。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28701">Real-Time Ground Normal Vector Estimation for Spherical Mobile 3D Mapping using LiDAR-Inertial Odometry</a><p>论文针对球形移动三维测绘系统在快速旋转和地面覆盖受限条件下地面法向量估计困难的问题，提出两种基于RANSAC的估计方法。<br>
◆ 第一种是单扫描估计方法，采用法向量评分与多步验证策略。<br>
◆ 第二种是基于激光雷达惯性里程计（LIO）的估计方法，利用全局三维地图进行地面法向量估计。<br>
◆ 在多种真实数据集上与地面激光扫描仪真值对比评估，结果表明基于LIO的方法在精度和鲁棒性上显著优于单扫描方法。<br>
◆ 将地面法向量估计整合进运动模型后，位姿估计得到改善，可支持在挑战性和危险环境中的自主导航。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26550">Learning Wheel Motion Uncertainty for Degeneracy-Aware LiDAR-Inertial Odometry on Quadrupedal Wheel-Legged Robots</a> · <a href="https://weihairuo.github.io/wheel-motion-uncertainty/">代码</a><p>本文针对轮腿四足机器人在LiDAR几何约束退化时轮式运动学预测因打滑和失触而不可靠的问题，提出紧耦合LiDAR-惯性-运动学里程计框架，通过学习车轮运动不确定性实现退化感知的状态估计。<br>
◆ 方法上保留解析滚动预测，并利用本体感知历史学习逐轮、方向相关的过程协方差，使不确定性能够调节滚动预测的影响。<br>
◆ 估计器维护移动轮心状态，通过学习的不确定性经正运动学修正来约束滚动预测的权重。<br>
◆ 引入退化感知投影（DAP），在几何弱约束方向上抑制LiDAR约束，与不确定性学习机制互补。<br>
◆ 协方差网络（CovNet）通过可微分滤波器训练，使用仿真速度监督，并零微调部署到真实机器人。<br>
◆ 在室内数据集退化率最高的六个房间序列上，平均每序列位置RMSE较FAST-LIO2降低66.2%，较固定协方差变体降低31.0%；严重退化走廊中端点误差0.198 m，FAST-LIO2为7.531 m。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2605.17661">Mono-Hydra++: Real-Time Monocular Scene Graph Construction with Multi-Task Learning for 3D Indoor Mapping</a><p>本文针对资源受限机器人平台难以在无主动深度传感器条件下构建度量-语义地图与分层3D场景图的问题，提出实时单目RGB加IMU的Mono-Hydra++流水线。<br>
◆ 核心方法是将基于DINOv3的多任务模型M2H-MX（联合预测深度与语义）与深度特征视觉惯性里程计前端结合，并在VIO位姿图中引入稀疏预测深度约束。<br>
◆ 系统还采用动态区域语义掩码和位姿感知时序对齐，再送入Mono-Hydra后端进行体素融合，实现实时度量-语义建图与层次化场景图构建。<br>
◆ 在Go-SLAM ScanNet评估子集上，仅用单目RGB加IMU即比最强RGB-D基线平均轨迹误差低1.6%。<br>
◆ 在标定后的7-Scenes上，平均ATE比最强竞争标定基线改善29.8%。<br>
◆ 在真实ITC建筑部署中验证有效，并将M2H-MX-L感知模型以ONNX/TensorRT FP16部署于Jetson Orin NX 16GB，达到25.53 FPS的嵌入式实时可行性。</p></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2606.25699">SA-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Subspace-Aware Degeneracy Handling</a><p>◆提出SA-LIVO，面向LiDAR退化与视觉失效并存的LIVO场景，将方向选择性融合引入紧耦合LiDAR-惯性-视觉里程计。<br>
◆核心创新SAIF对联合LiDAR-视觉信息矩阵做特征分解，并在每个特征方向上用线性钳位软门控，削弱退化方向、完整保留可观方向。<br>
◆系统让视觉信息主要补偿LiDAR欠约束子空间，避免在LiDAR已充分约束方向重复注入信息或在退化时全状态分散补偿。<br>
◆LiDAR与视觉残差在共享线性化点的InEKF中联合优化，且视觉光度雅可比可预组装并跨迭代复用，显著降低计算开销。<br>
◆在29个序列和并发退化场景中，SA-LIVO达到强基线级精度并在对手发散时保持有界漂移，同时CPU实时运行且峰值内存降低3.6–6.3倍。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23595">F-LIVO: A Feature-Level Geometric Measurement Framework for LiDAR-Inertial-Visual Odometry</a><p>本文提出F-LIVO，一种基于滤波的LiDAR-惯性-视觉里程计框架，通过视觉点与LiDAR平面间的特征级点到面约束耦合视觉惯性子系统和激光惯性子系统。<br>
◆ 采用特征级点到面约束实现跨模态耦合，避免持续附着稠密光度块或外观属性所带来的存储、关联与更新开销。<br>
◆ 在视觉三角化较弱时，利用局部平面拟合和射线-平面相交从LiDAR地图恢复视觉特征深度，以保持跨模态耦合。<br>
◆ 在LiDAR更新中依据局部平面可靠性自适应缩放点到面残差协方差，减少病态表面上的过自信更新。<br>
该方法依赖稀疏几何特征而非持续维护的稠密光度地图属性，从而保持紧凑的地图表示。<br>
实验表明其在多个公开数据集上具有有竞争力且随序列变化的精度，在退化场景中保持连续估计和较低累计端到端漂移，并在评估资源配置下取得最低平均与峰值CPU占用、最低峰值RSS和最低RSS增长率。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22552">RTISSLAM-3D: Full 6-DoF SLAM With an In-Air 3D Imaging Sonar</a><p>RTISSLAM-3D提出了一种面向轮式机器人的全6自由度声纳SLAM系统，突破了现有声纳SLAM仅估计2D轨迹、丢弃仰角信息的平面假设，可在森林地面等崎岖倾斜地形中工作。<br>
◆ 利用空中3D成像声纳获取整个前半球信息，并结合IMU与轮式编码器实现6自由度定位与建图。<br>
◆ 在球面上采用CFAR检测将声纳图像稀疏化为3D检测点，为后续声学里程计、地点识别和回环验证提供统一数据基础。<br>
◆ 提出建模声纳波束形状的3D声学里程计，提升声纳观测下的三维运动估计能力。<br>
◆ 采用极坐标子图描述子进行地点识别，并通过3D配准验证回环，将声学里程计、回环与姿态因子融合进6自由度位姿图。<br>
在545米森林行驶实验中，以3D激光雷达SLAM为参考，回环将水平误差从1.74米降至0.28米，高度误差为0.12米，且94.6%的3D声纳地图位于激光雷达地图0.3米范围内。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2608.25955">Praxist: From Experimental Artifacts to Solution Lineages</a><p>本文提出Praxist系统，针对自主研发智能体在长周期任务中难以追溯改进原因、且成本高昂的结构性局限，设计了一种以&quot;解决方案谱系&quot;为核心的新架构。系统将可复现产物与评估结果转化为类型化的证据图，包含发现、车道式前沿与议程三类节点，使后续迭代能继承已验证机制、未解决主张与有效约束。核心创新是将局部产物构建与群体层面的证据合成解耦，从根本上避免长程任务反复重学相同经验。<br>
◆ 提出谱系中心（lineage-centered）的代际演化框架，将产物、评估与发现统一建模为可追溯的类型化证据图，突破传统系统将每次尝试视为独立事件的局限。<br>
◆ 设计局部产物构建与群体证据合成的两层分离机制，实现已验证机制、未解决主张与约束的可继承性。<br>
◆ 在MLE-bench 75项任务上以约十二分之一的成本（3054美元对38370美元）取得60枚奖牌（含49金），显著优于Claude Code基线的55枚（含34金）。<br>
◆ 在量化交易、激光惯视SLAM、托卡马克磁控、火箭着陆四个开放工程任务中均超越任务原生基线，且完整保留可审计的发现路径。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17762">Autonomous 3D Visual-Thermal Inspection for Utility-Scale Solar Farms</a><p>本文提出面向公用事业规模光伏电站面板下资产巡检的自动3D视觉-热系统Tricorder，弥补空中巡检对连接器、电缆、紧固件和结构件可见性不足的问题。<br>
◆ 将LiDAR-惯性SLAM与几何标定的RGB和热成像融合，为巡检建立统一的三维空间基准。<br>
◆ 利用机器学习进行目标检测与分割，并将检测资产关联到重建三维环境，实现多视角视觉与热观测的空间融合和定位。<br>
◆ 在真实电站数据上验证MC4连接器检测与连接状态识别、热异常识别，以及螺栓、螺母和扭矩管等结构件检测。<br>
◆ 展示从孤立图像巡检走向空间锚定自主巡检的路径，使缺陷可关联到具体资产及其三维位置。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2604.02706">ALIVE-LIO: Degeneracy-Aware Learning of Inertial Velocity for Enhancing ESKF-Based LiDAR-Inertial Odometry</a> · <a href="https://github.com/cocel-postech/alive-lio">代码</a><p>针对窄视场LiDAR在长走廊、单墙等退化环境中LIO性能下降的问题，提出ALIVE-LIO框架，将深度神经网络预测的机体速度策略性融入经典ESKF以补偿LiDAR可观测性损失。<br>
◆ 核心思路是将神经网络预测的机体坐标系速度选择性融合进ESKF，仅在检测到退化时启用该预测。<br>
◆ 该设计为退化方向提供有效状态更新，同时保留ESKF的概率结构与一致性，兼具学习式运动估计的优势。<br>
◆ 在公开退化数据集及自采数据上评估，ALIVE-LIO显著降低退化环境下的位姿漂移。<br>
◆ 在32个序列中的22个取得排名第一的结果，并开源了代码。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13838">Mapless, Stabilizing, and Anti-Stuck Flipper Control for Articulated Tracked Robots</a><p>本文针对铰接履带机器人无地图越障控制中地形图因里程计漂移而失真的问题，提出无地图的稳定抗卡死控制器SAS。<br>
◆ 方法核心是将车身横滚与俯仰的稳定项同脱困抗卡死项相结合，无需地形高程图。<br>
◆ 输入仅用IMU、摆臂关节角和短窗口内不累积的运动提示信号，避免里程计积分漂移。<br>
◆ 在四摆臂履带机器人上部署，仿真与真实障碍物上同手动遥操作及已有摆臂控制器进行大规模对比。<br>
◆ 仿真与实机中越障质量与最先进的基于地图控制器相当。<br>
◆ 在激光雷达不可见的高草中隐藏原木上，最好的地图控制器卡死，而SAS顺利通过。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13788">When LiDAR Fades, Radar Takes Over: LiDAR Reliability-Aware Adaptive Localization Under Airborne Obscurants</a><p>本文针对地下烟雾、粉尘等空气悬浮物导致激光雷达惯性里程计可靠性下降的问题，提出一种基于单类时序学习的激光雷达退化检测与可靠性感知自适应定位框架。<br>
◆ 构建包含空间、跨模态、几何/运动、强度及测量新鲜度等多类退化敏感线索的特征集，用于刻画激光雷达感知质量变化。<br>
◆ 采用仅基于正常工况训练的LSTM自编码器对滑动窗口内特征时序演化建模，无需标注退化数据即可检测偏离健康行为的异常。<br>
◆ 由退化检测结果生成激光雷达可靠性估计，据此在LIO与雷达惯性里程计RIO之间自适应切换，可靠时保留LIO、检测到退化时交由RIO接管定位。<br>
◆ 在GNSS拒止的地下隧道真实地面机器人数据上验证，涵盖正常与浓烟条件，实现退化检测、模态自适应切换及严重退化下持续定位输出。<br>
◆ 特征族消融实验表明，在浓烟场景下精简特征表示可提升退化感知定位性能，凸显单类传感器退化检测中特征简约性的重要性，代码将开源。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07278">Embedded Bare-Metal Radar-Inertial Odometry</a> · <a href="https://github.com/ntnu-arl/embedded_rio">代码</a><p>本文针对资源受限平台在感知退化环境下难以运行高算力视觉或激光雷达状态估计的问题，提出一种面向低算力平台的嵌入式雷达惯性里程计方法。<br>
◆ 利用FMCW雷达直接提供速度测量且对感知退化具有鲁棒性的特点，降低对计算资源的依赖。<br>
◆ 将全部传感器驱动、数据处理和辅助惯性导航集成在单核微控制器上运行，验证了计算效率。<br>
◆ 飞行实验表明平移APE为0.51至0.82米，RPE小于3%，并与未修改的PX4栈实现闭环飞行。<br>
◆ 固件和PCB设计已在GitHub开源，便于复现与推广。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2603.08433">FoMo: A Multi-Season Dataset for Robot Navigation in Forêt Montmorency</a><p>本文针对季节性环境变化对机器人导航定位与建图算法鲁棒性的挑战，发布了在北方森林中历时一年采集的多季节FoMo数据集，为里程计与SLAM方法提供系统评测基准。<br>
◆ 数据集覆盖超过64公里的六条多样轨迹，在全年12次部署中重复采集，包含路面与非路面环境及积雪超1米、植被遮挡传感器等显著季节变化。<br>
◆ 传感器配置丰富，包括旋转式与混合固态激光雷达、FMCW雷达、立体相机与广角单目相机、双IMU，并通过三个GNSS接收器与静态基站后处理获得真值。<br>
◆ 附带气象站每分钟测量、相机内参标定和车辆功耗等元数据，便于全面分析环境与平台因素对算法的影响。<br>
◆ 初步评测了激光惯性、雷达陀螺和视觉惯性三类定位建图方法，结果表明季节变化严重影响当前先进方法的重新定位能力。<br>
◆ 数据集与开发工具包已公开，为季节性鲁棒导航研究提供标准化平台。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05546">GR-LIO: A Local Ground-Aware LiDAR-Inertial Odometry System Using Body-to-Ground Height</a><p>本文针对现有LIO系统未充分利用局部地面几何约束的问题，提出一种基于滤波的局部地面感知LIO框架，将局部地面平面几何显式融入状态估计以提升定位精度与计算效率。<br>
◆ 创新性地用机器人朝向与体到地高度参数化局部地面平面，并在状态估计中连续传播该平面。<br>
◆ 基于体到地几何模型实现高效可靠的地面分割，并将地面点通过点到面几何约束融入滤波更新。<br>
◆ 引入平面运动更新，利用传播的局部地面平面作为额外几何约束，有效抑制垂直漂移并提升鲁棒性。<br>
◆ 设计针对初始未知体到地高度的高效初始化策略，并配合在线标定过程持续优化。<br>
◆ 在多个公开基准数据集和自采真实场景数据集上验证，定位精度和计算效率均持续优于代表性LIO方法。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05505">Robust 2D Traversability Mapping for Construction AMRs via Failure-Mode-Aware Fusion of LiDAR Geometry and Monocular Semantics</a><p>论文针对施工场地AMR导航中LiDAR几何 traversability 漏检湿泥积水等视觉危险平坦面、又将减速带和坡道误判为障碍的问题，提出一种在Jetson AGX Orin上实时运行的失效模式感知多模态可通行性融合管线，以LiDAR为主要几何安全估计，单目语义作为类别与置信度门控的选择性修正信号。<br>
◆ 方法要点：表示层保留平坦道路、地形、岩石地形等可通行类别并标记施工危险，通过将LiDAR投影到密集语义掩码、形态学修复稀疏性，再结合Patchwork++实现失效模式感知融合，修正互补的几何失效模式并生成局部代价地图。<br>
◆ 数据贡献：发布来自两台在用施工场地、自研AMR采集的多模态数据集，含四条闭环ROS 2序列（RGB、深度、LiDAR、IMU、GPS-RTK、里程计）及28类语义的506帧标注。<br>
◆ 创新点：以类别和置信度门控的语义作为选择性纠正信号而非同等融合，避免语义噪声破坏几何安全底线。<br>
◆ 实验表现：系统在嵌入式平台实现实时运行，可同时抑制湿泥积水漏检与减速带、坡道幻影障碍两类典型失效模式。</p></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2610.04551">NM-LIO: Multiple LiDAR-Inertial Odometry Addressing LiDAR Measurement Noise Discrepancy</a><p>本文针对多激光雷达惯性里程计中不同激光雷达测量噪声差异被现有方法忽视的问题，提出噪声感知的多激光雷达惯性里程计NM-LIO，通过建模和补偿噪声差异来提升定位精度。<br>
◆ 创新性地引入噪声模型，对每个激光雷达的测量噪声进行量化建模，而非假设各雷达噪声一致。<br>
◆ 基于测量噪声估计残差的不确定性，使测量模型能够显式捕捉不同激光雷达之间的噪声差异。<br>
◆ 在公开多激光雷达数据集上与现有先进方法进行对比评估，验证方法有效性。<br>
◆ 实验结果表明，该方法通过考虑噪声差异，能在多种环境下准确估计里程计，显著提升精度与可靠性。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2605.09383">Safety-Critical LiDAR-Inertial Odometry with On-Manifold Deterministic Protection Level</a><details><summary>摘要</summary>本文针对现有机器人导航系统缺乏在线安全评估保护水平的问题，提出一种基于新型流形集员滤波器的安全关键激光雷达惯性里程计，能够提供确定性保护水平。<br>
◆ 采用未知但有界假设，推导出ICP算法中点云噪声与估计不确定性之间的简洁闭式关系。<br>
◆ 基于该关系设计流形椭球集员滤波器（OM-ESMF），并将其集成到LIO系统中。<br>
◆ 利用集员滤波器的性质，输出估计位置的可行集作为确定性保护水平，为机器人下游自主操作提供安全参考。<br>
◆ 实验结果表明，该系统能在多种环境中为不同机器人提供有效的确定性在线安全参考。</details></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37602">RESPLE2: Inertial-Informed Recursive Non-Uniform Spline Estimation for Multi-Sensor Odometry with Global Refinement</a> · <a href="https://github.com/ASIG-X/RESPLE2">代码</a><details><summary>摘要</summary>本文针对多传感器里程计在剧烈运动下的状态估计问题，提出RESPLE2——基于非均匀B样条表示6自由度运动的递归多传感器状态估计框架。<br>
◆ 利用节点钳制边界性质，提出由惯性运动学直接驱动控制点精确预测的理论机制，并使节点布局自适应于运动与测量可用性。<br>
◆ 在迭代扩展卡尔曼滤波中仅用部分惯性测量完成预测，并通过重置步骤在节点扩展时保持轨迹一致性，更新步骤则以连续时间观测模型在原生时间戳融合LiDAR、相机、IMU与腿部运动学等异构传感器。<br>
◆ 提出轻量级全局优化模块，基于LiDAR-视觉线索构造回环约束，直接精化非均匀B样条控制点。<br>
◆ 在手持、履带、足式及空地混合平台等公开与自采数据集上（含极端加速度的高动态机动）验证，精度与鲁棒性达到或优于现有先进多传感器里程计系统，且保持实时运行。<br>
◆ 开源代码与实验数据集已发布。</details></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2602.16870">Boreas Road Trip: A Multi-Sensor Autonomous Driving Dataset on Challenging Roads</a><details><summary>摘要</summary>本文针对现有自动驾驶数据集多集中于简单驾驶环境、算法易过拟合的问题，提出Boreas-RT多传感器数据集，将Boreas数据集扩展至多样且具挑战性的新路线，以统一评估多模态算法。<br>
◆ 数据集包含9条真实路线、60个序列，总里程643公里，每条路线多次采集以支持在相同环境下评估交通与天气变化的影响。<br>
◆ 采集平台集成5MP相机、360度Navtech多普勒旋转雷达、128线Velodyne激光雷达、Aeva FMCW多普勒激光雷达、IMU与轮速编码器，并提供厘米级GNSS-INS真值及精确内外参标定。<br>
◆ 提供公开开发工具包与在线排行榜，支持里程计和度量定位任务的统一评测。<br>
◆ 基准实验表明，许多先进里程计与定位算法在简单环境中过拟合，在Boreas-RT挑战性路线上性能显著下降，凸显了该数据集对多模态算法鲁棒性评估的价值。</details></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.35363">Resilient Decentralized Radar-LiDAR-Inertial Odometry in Challenging Subterranean Environments</a><details><summary>摘要</summary>本文针对GPS拒止且受烟雾、粉尘或雾影响导致视觉退化的地下环境中定位难题，提出一种融合LiDAR、FMCW雷达与惯性传感的弹性去中心化LRIO框架。<br>
◆ 核心创新是自适应残差阈值机制（ART），可自主检测传感器随时间退化并选择性调整融合过程，减少不可靠测量影响。<br>
◆ 采用鲁棒容错最优信息滤波器（RETOIF）构建去中心化融合架构，以故障感知方式集成LiDAR-惯性与多路雷达-惯性里程计估计。<br>
◆ 该架构增强了对环境扰动和间歇性传感器故障的弹性，发挥雷达在颗粒遮挡下的鲁棒性与LiDAR高分辨率空间感知的互补优势。<br>
◆ 在无烟地下隧道实验中，RETOIF的定位RMSE为2.1733，优于传统集中式LRIO的2.9929，降低27.4%。<br>
◆ 实验还验证了框架在烟雾导致传感器退化条件下仍能维持位姿估计，展现其在地下自主导航与建图中的潜力。</details></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2607.06464">Hilti-Trimble-Oxford Dataset: 360 Visual-Inertial Benchmark with Floor Plan Priors for SLAM and Localization</a><details><summary>摘要</summary>本文针对建筑工地自动进度监测的需求，发布了一个高质量的360度视觉惯性数据集，涵盖某建筑项目八个月间七个楼层的三十条视觉惯性序列，真实反映了光照变化、工人移动、快速运动和重复结构等实际挑战。<br>
◆ 数据集采用高精度的LiDAR-惯性SLAM系统作为地面真值，与360相机刚性连接，在施工环境中同时提供视觉惯性数据和激光真值轨迹，结合楼层平面先验信息，支持SLAM和楼层平面参考定位两类任务。<br>
◆ 论文还组织了公开研究挑战赛，吸引了62支队伍参与SLAM评估、22支队伍参与定位评估，并报告了全球顶尖系统的基准结果。<br>
◆ 挑战赛结果揭示了楼层平面参考定位在建筑环境中仍具较高难度，定位误差明显高于SLAM，凸显了该领域研究的必要性。<br>
该数据集和基准已公开，将为视觉SLAM、定位及建筑进度监测的持续研究提供重要支撑。</details></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28701">Real-Time Ground Normal Vector Estimation for Spherical Mobile 3D Mapping using LiDAR-Inertial Odometry</a><details><summary>摘要</summary>论文针对球形移动三维测绘系统在快速旋转和地面覆盖受限条件下地面法向量估计困难的问题，提出两种基于RANSAC的估计方法。<br>
◆ 第一种是单扫描估计方法，采用法向量评分与多步验证策略。<br>
◆ 第二种是基于激光雷达惯性里程计（LIO）的估计方法，利用全局三维地图进行地面法向量估计。<br>
◆ 在多种真实数据集上与地面激光扫描仪真值对比评估，结果表明基于LIO的方法在精度和鲁棒性上显著优于单扫描方法。<br>
◆ 将地面法向量估计整合进运动模型后，位姿估计得到改善，可支持在挑战性和危险环境中的自主导航。</details></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26550">Learning Wheel Motion Uncertainty for Degeneracy-Aware LiDAR-Inertial Odometry on Quadrupedal Wheel-Legged Robots</a> · <a href="https://weihairuo.github.io/wheel-motion-uncertainty/">代码</a><details><summary>摘要</summary>本文针对轮腿四足机器人在LiDAR几何约束退化时轮式运动学预测因打滑和失触而不可靠的问题，提出紧耦合LiDAR-惯性-运动学里程计框架，通过学习车轮运动不确定性实现退化感知的状态估计。<br>
◆ 方法上保留解析滚动预测，并利用本体感知历史学习逐轮、方向相关的过程协方差，使不确定性能够调节滚动预测的影响。<br>
◆ 估计器维护移动轮心状态，通过学习的不确定性经正运动学修正来约束滚动预测的权重。<br>
◆ 引入退化感知投影（DAP），在几何弱约束方向上抑制LiDAR约束，与不确定性学习机制互补。<br>
◆ 协方差网络（CovNet）通过可微分滤波器训练，使用仿真速度监督，并零微调部署到真实机器人。<br>
◆ 在室内数据集退化率最高的六个房间序列上，平均每序列位置RMSE较FAST-LIO2降低66.2%，较固定协方差变体降低31.0%；严重退化走廊中端点误差0.198 m，FAST-LIO2为7.531 m。</details></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2605.17661">Mono-Hydra++: Real-Time Monocular Scene Graph Construction with Multi-Task Learning for 3D Indoor Mapping</a><details><summary>摘要</summary>本文针对资源受限机器人平台难以在无主动深度传感器条件下构建度量-语义地图与分层3D场景图的问题，提出实时单目RGB加IMU的Mono-Hydra++流水线。<br>
◆ 核心方法是将基于DINOv3的多任务模型M2H-MX（联合预测深度与语义）与深度特征视觉惯性里程计前端结合，并在VIO位姿图中引入稀疏预测深度约束。<br>
◆ 系统还采用动态区域语义掩码和位姿感知时序对齐，再送入Mono-Hydra后端进行体素融合，实现实时度量-语义建图与层次化场景图构建。<br>
◆ 在Go-SLAM ScanNet评估子集上，仅用单目RGB加IMU即比最强RGB-D基线平均轨迹误差低1.6%。<br>
◆ 在标定后的7-Scenes上，平均ATE比最强竞争标定基线改善29.8%。<br>
◆ 在真实ITC建筑部署中验证有效，并将M2H-MX-L感知模型以ONNX/TensorRT FP16部署于Jetson Orin NX 16GB，达到25.53 FPS的嵌入式实时可行性。</details></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2606.25699">SA-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Subspace-Aware Degeneracy Handling</a><details><summary>摘要</summary>◆提出SA-LIVO，面向LiDAR退化与视觉失效并存的LIVO场景，将方向选择性融合引入紧耦合LiDAR-惯性-视觉里程计。<br>
◆核心创新SAIF对联合LiDAR-视觉信息矩阵做特征分解，并在每个特征方向上用线性钳位软门控，削弱退化方向、完整保留可观方向。<br>
◆系统让视觉信息主要补偿LiDAR欠约束子空间，避免在LiDAR已充分约束方向重复注入信息或在退化时全状态分散补偿。<br>
◆LiDAR与视觉残差在共享线性化点的InEKF中联合优化，且视觉光度雅可比可预组装并跨迭代复用，显著降低计算开销。<br>
◆在29个序列和并发退化场景中，SA-LIVO达到强基线级精度并在对手发散时保持有界漂移，同时CPU实时运行且峰值内存降低3.6–6.3倍。</details></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23595">F-LIVO: A Feature-Level Geometric Measurement Framework for LiDAR-Inertial-Visual Odometry</a><details><summary>摘要</summary>本文提出F-LIVO，一种基于滤波的LiDAR-惯性-视觉里程计框架，通过视觉点与LiDAR平面间的特征级点到面约束耦合视觉惯性子系统和激光惯性子系统。<br>
◆ 采用特征级点到面约束实现跨模态耦合，避免持续附着稠密光度块或外观属性所带来的存储、关联与更新开销。<br>
◆ 在视觉三角化较弱时，利用局部平面拟合和射线-平面相交从LiDAR地图恢复视觉特征深度，以保持跨模态耦合。<br>
◆ 在LiDAR更新中依据局部平面可靠性自适应缩放点到面残差协方差，减少病态表面上的过自信更新。<br>
该方法依赖稀疏几何特征而非持续维护的稠密光度地图属性，从而保持紧凑的地图表示。<br>
实验表明其在多个公开数据集上具有有竞争力且随序列变化的精度，在退化场景中保持连续估计和较低累计端到端漂移，并在评估资源配置下取得最低平均与峰值CPU占用、最低峰值RSS和最低RSS增长率。</details></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22552">RTISSLAM-3D: Full 6-DoF SLAM With an In-Air 3D Imaging Sonar</a><details><summary>摘要</summary>RTISSLAM-3D提出了一种面向轮式机器人的全6自由度声纳SLAM系统，突破了现有声纳SLAM仅估计2D轨迹、丢弃仰角信息的平面假设，可在森林地面等崎岖倾斜地形中工作。<br>
◆ 利用空中3D成像声纳获取整个前半球信息，并结合IMU与轮式编码器实现6自由度定位与建图。<br>
◆ 在球面上采用CFAR检测将声纳图像稀疏化为3D检测点，为后续声学里程计、地点识别和回环验证提供统一数据基础。<br>
◆ 提出建模声纳波束形状的3D声学里程计，提升声纳观测下的三维运动估计能力。<br>
◆ 采用极坐标子图描述子进行地点识别，并通过3D配准验证回环，将声学里程计、回环与姿态因子融合进6自由度位姿图。<br>
在545米森林行驶实验中，以3D激光雷达SLAM为参考，回环将水平误差从1.74米降至0.28米，高度误差为0.12米，且94.6%的3D声纳地图位于激光雷达地图0.3米范围内。</details></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2608.25955">Praxist: From Experimental Artifacts to Solution Lineages</a><details><summary>摘要</summary>本文提出Praxist系统，针对自主研发智能体在长周期任务中难以追溯改进原因、且成本高昂的结构性局限，设计了一种以&quot;解决方案谱系&quot;为核心的新架构。系统将可复现产物与评估结果转化为类型化的证据图，包含发现、车道式前沿与议程三类节点，使后续迭代能继承已验证机制、未解决主张与有效约束。核心创新是将局部产物构建与群体层面的证据合成解耦，从根本上避免长程任务反复重学相同经验。<br>
◆ 提出谱系中心（lineage-centered）的代际演化框架，将产物、评估与发现统一建模为可追溯的类型化证据图，突破传统系统将每次尝试视为独立事件的局限。<br>
◆ 设计局部产物构建与群体证据合成的两层分离机制，实现已验证机制、未解决主张与约束的可继承性。<br>
◆ 在MLE-bench 75项任务上以约十二分之一的成本（3054美元对38370美元）取得60枚奖牌（含49金），显著优于Claude Code基线的55枚（含34金）。<br>
◆ 在量化交易、激光惯视SLAM、托卡马克磁控、火箭着陆四个开放工程任务中均超越任务原生基线，且完整保留可审计的发现路径。</details></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17762">Autonomous 3D Visual-Thermal Inspection for Utility-Scale Solar Farms</a><details><summary>摘要</summary>本文提出面向公用事业规模光伏电站面板下资产巡检的自动3D视觉-热系统Tricorder，弥补空中巡检对连接器、电缆、紧固件和结构件可见性不足的问题。<br>
◆ 将LiDAR-惯性SLAM与几何标定的RGB和热成像融合，为巡检建立统一的三维空间基准。<br>
◆ 利用机器学习进行目标检测与分割，并将检测资产关联到重建三维环境，实现多视角视觉与热观测的空间融合和定位。<br>
◆ 在真实电站数据上验证MC4连接器检测与连接状态识别、热异常识别，以及螺栓、螺母和扭矩管等结构件检测。<br>
◆ 展示从孤立图像巡检走向空间锚定自主巡检的路径，使缺陷可关联到具体资产及其三维位置。</details></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2604.02706">ALIVE-LIO: Degeneracy-Aware Learning of Inertial Velocity for Enhancing ESKF-Based LiDAR-Inertial Odometry</a> · <a href="https://github.com/cocel-postech/alive-lio">代码</a><details><summary>摘要</summary>针对窄视场LiDAR在长走廊、单墙等退化环境中LIO性能下降的问题，提出ALIVE-LIO框架，将深度神经网络预测的机体速度策略性融入经典ESKF以补偿LiDAR可观测性损失。<br>
◆ 核心思路是将神经网络预测的机体坐标系速度选择性融合进ESKF，仅在检测到退化时启用该预测。<br>
◆ 该设计为退化方向提供有效状态更新，同时保留ESKF的概率结构与一致性，兼具学习式运动估计的优势。<br>
◆ 在公开退化数据集及自采数据上评估，ALIVE-LIO显著降低退化环境下的位姿漂移。<br>
◆ 在32个序列中的22个取得排名第一的结果，并开源了代码。</details></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13838">Mapless, Stabilizing, and Anti-Stuck Flipper Control for Articulated Tracked Robots</a><details><summary>摘要</summary>本文针对铰接履带机器人无地图越障控制中地形图因里程计漂移而失真的问题，提出无地图的稳定抗卡死控制器SAS。<br>
◆ 方法核心是将车身横滚与俯仰的稳定项同脱困抗卡死项相结合，无需地形高程图。<br>
◆ 输入仅用IMU、摆臂关节角和短窗口内不累积的运动提示信号，避免里程计积分漂移。<br>
◆ 在四摆臂履带机器人上部署，仿真与真实障碍物上同手动遥操作及已有摆臂控制器进行大规模对比。<br>
◆ 仿真与实机中越障质量与最先进的基于地图控制器相当。<br>
◆ 在激光雷达不可见的高草中隐藏原木上，最好的地图控制器卡死，而SAS顺利通过。</details></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13788">When LiDAR Fades, Radar Takes Over: LiDAR Reliability-Aware Adaptive Localization Under Airborne Obscurants</a><details><summary>摘要</summary>本文针对地下烟雾、粉尘等空气悬浮物导致激光雷达惯性里程计可靠性下降的问题，提出一种基于单类时序学习的激光雷达退化检测与可靠性感知自适应定位框架。<br>
◆ 构建包含空间、跨模态、几何/运动、强度及测量新鲜度等多类退化敏感线索的特征集，用于刻画激光雷达感知质量变化。<br>
◆ 采用仅基于正常工况训练的LSTM自编码器对滑动窗口内特征时序演化建模，无需标注退化数据即可检测偏离健康行为的异常。<br>
◆ 由退化检测结果生成激光雷达可靠性估计，据此在LIO与雷达惯性里程计RIO之间自适应切换，可靠时保留LIO、检测到退化时交由RIO接管定位。<br>
◆ 在GNSS拒止的地下隧道真实地面机器人数据上验证，涵盖正常与浓烟条件，实现退化检测、模态自适应切换及严重退化下持续定位输出。<br>
◆ 特征族消融实验表明，在浓烟场景下精简特征表示可提升退化感知定位性能，凸显单类传感器退化检测中特征简约性的重要性，代码将开源。</details></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07278">Embedded Bare-Metal Radar-Inertial Odometry</a> · <a href="https://github.com/ntnu-arl/embedded_rio">代码</a><details><summary>摘要</summary>本文针对资源受限平台在感知退化环境下难以运行高算力视觉或激光雷达状态估计的问题，提出一种面向低算力平台的嵌入式雷达惯性里程计方法。<br>
◆ 利用FMCW雷达直接提供速度测量且对感知退化具有鲁棒性的特点，降低对计算资源的依赖。<br>
◆ 将全部传感器驱动、数据处理和辅助惯性导航集成在单核微控制器上运行，验证了计算效率。<br>
◆ 飞行实验表明平移APE为0.51至0.82米，RPE小于3%，并与未修改的PX4栈实现闭环飞行。<br>
◆ 固件和PCB设计已在GitHub开源，便于复现与推广。</details></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2603.08433">FoMo: A Multi-Season Dataset for Robot Navigation in Forêt Montmorency</a><details><summary>摘要</summary>本文针对季节性环境变化对机器人导航定位与建图算法鲁棒性的挑战，发布了在北方森林中历时一年采集的多季节FoMo数据集，为里程计与SLAM方法提供系统评测基准。<br>
◆ 数据集覆盖超过64公里的六条多样轨迹，在全年12次部署中重复采集，包含路面与非路面环境及积雪超1米、植被遮挡传感器等显著季节变化。<br>
◆ 传感器配置丰富，包括旋转式与混合固态激光雷达、FMCW雷达、立体相机与广角单目相机、双IMU，并通过三个GNSS接收器与静态基站后处理获得真值。<br>
◆ 附带气象站每分钟测量、相机内参标定和车辆功耗等元数据，便于全面分析环境与平台因素对算法的影响。<br>
◆ 初步评测了激光惯性、雷达陀螺和视觉惯性三类定位建图方法，结果表明季节变化严重影响当前先进方法的重新定位能力。<br>
◆ 数据集与开发工具包已公开，为季节性鲁棒导航研究提供标准化平台。</details></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05546">GR-LIO: A Local Ground-Aware LiDAR-Inertial Odometry System Using Body-to-Ground Height</a><details><summary>摘要</summary>本文针对现有LIO系统未充分利用局部地面几何约束的问题，提出一种基于滤波的局部地面感知LIO框架，将局部地面平面几何显式融入状态估计以提升定位精度与计算效率。<br>
◆ 创新性地用机器人朝向与体到地高度参数化局部地面平面，并在状态估计中连续传播该平面。<br>
◆ 基于体到地几何模型实现高效可靠的地面分割，并将地面点通过点到面几何约束融入滤波更新。<br>
◆ 引入平面运动更新，利用传播的局部地面平面作为额外几何约束，有效抑制垂直漂移并提升鲁棒性。<br>
◆ 设计针对初始未知体到地高度的高效初始化策略，并配合在线标定过程持续优化。<br>
◆ 在多个公开基准数据集和自采真实场景数据集上验证，定位精度和计算效率均持续优于代表性LIO方法。</details></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05505">Robust 2D Traversability Mapping for Construction AMRs via Failure-Mode-Aware Fusion of LiDAR Geometry and Monocular Semantics</a><details><summary>摘要</summary>论文针对施工场地AMR导航中LiDAR几何 traversability 漏检湿泥积水等视觉危险平坦面、又将减速带和坡道误判为障碍的问题，提出一种在Jetson AGX Orin上实时运行的失效模式感知多模态可通行性融合管线，以LiDAR为主要几何安全估计，单目语义作为类别与置信度门控的选择性修正信号。<br>
◆ 方法要点：表示层保留平坦道路、地形、岩石地形等可通行类别并标记施工危险，通过将LiDAR投影到密集语义掩码、形态学修复稀疏性，再结合Patchwork++实现失效模式感知融合，修正互补的几何失效模式并生成局部代价地图。<br>
◆ 数据贡献：发布来自两台在用施工场地、自研AMR采集的多模态数据集，含四条闭环ROS 2序列（RGB、深度、LiDAR、IMU、GPS-RTK、里程计）及28类语义的506帧标注。<br>
◆ 创新点：以类别和置信度门控的语义作为选择性纠正信号而非同等融合，避免语义噪声破坏几何安全底线。<br>
◆ 实验表现：系统在嵌入式平台实现实时运行，可同时抑制湿泥积水漏检与减速带、坡道幻影障碍两类典型失效模式。</details></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2610.04551">NM-LIO: Multiple LiDAR-Inertial Odometry Addressing LiDAR Measurement Noise Discrepancy</a><details><summary>摘要</summary>本文针对多激光雷达惯性里程计中不同激光雷达测量噪声差异被现有方法忽视的问题，提出噪声感知的多激光雷达惯性里程计NM-LIO，通过建模和补偿噪声差异来提升定位精度。<br>
◆ 创新性地引入噪声模型，对每个激光雷达的测量噪声进行量化建模，而非假设各雷达噪声一致。<br>
◆ 基于测量噪声估计残差的不确定性，使测量模型能够显式捕捉不同激光雷达之间的噪声差异。<br>
◆ 在公开多激光雷达数据集上与现有先进方法进行对比评估，验证方法有效性。<br>
◆ 实验结果表明，该方法通过考虑噪声差异，能在多种环境下准确估计里程计，显著提升精度与可靠性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-09">2026-09 · 18 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 18 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36753">Degeneracy-Orthogonal Geometric Constraints for LiDAR SLAM</a><p>本文针对长隧道、管道等轴向均匀走廊中LiDAR SLAM沿特征薄弱行进方向的纵向漂移与结构退化问题，提出退化的正交几何约束方案。该方案不再仅依赖局部扫描匹配，而是利用横截面地标如管接头、结构环沿退化轴提供度量约束。<br>
◆ 提出结构对齐的横截面地标描述子DeCOD，通过相对于估计边界轮廓的带符号法向偏差参数化细微表面差异。<br>
◆ 在匹配中显式解决航向歧义，并通过畸变估计解耦一阶轮廓误差，提升近似相同剖面地标的区分与检索鲁棒性。<br>
◆ 将匹配地标构建为几何因子，在位姿图优化中约束横截面位置和走廊轴对齐，从而修正纵向漂移且不约束绕公共轴旋转。<br>
◆ 在公开基准和现场实验中，DeCOD优于标准3D描述子，并可跨不同里程计前端稳定轨迹、可靠抑制几何退化下的纵向漂移。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34702">MarsLab: A Martian Rover Simulator for Planetary Rover Autonomous Navigation</a> · <a href="https://kimhoyun-robotair.github.io/MarsLab/">代码</a><p>MarsLab 是面向火星车自主导航的开源、ROS2 原生模拟器，旨在弥补现有火星仿真资源在范围与接口上的差异。<br>
◆ 它融合 HiRISE 衍生地形与程序化地形，并支持岩石、陨石坑、太阳光照和大气尘埃等参数化配置。<br>
◆ 它在 NVIDIA Isaac Sim 中运行 Perseverance 级火星车，并通过标准 ROS2 话题发布 RGB、深度、RGB-D 点云、LiDAR、IMU、轮式里程计和 GT 位姿。<br>
◆ 它提供跨传感模态、尘埃水平、场景几何和路线长度的 SLAM 基准，以及重复火星基地穿越下光照与尘埃变化的 VPR 基准。<br>
◆ 借助可控场景变化和共享 GT 轨迹，可在同一模拟器中比较轨迹级估计与图像级地点识别。<br>
MarsLab 的核心价值是为火星车自主导航算法提供可复现、可扩展且贴近火星环境的仿真评测平台。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.29374">FMCW-LIO: A Doppler LiDAR-Inertial Odometry</a><p>传统LIO/SLAM主要依赖几何特征，而FMCW Doppler LiDAR能同时提供高分辨率点距离和瞬时点多普勒速度，为利用运动测量提供了新契机。<br>
本文提出FMCW-LIO，一种利用FMCW Doppler LiDAR内禀多普勒测量的鲁棒LIO。<br>
◆ 设计运动补偿方法，以正确利用多普勒速度并避免运动影响。<br>
◆ 引入多普勒辅助观测模型，在流形上进行状态估计。<br>
◆ 利用多普勒准则有效剔除动态点，从而获得更一致的几何观测。<br>
在结构退化等多样场景中实现准确状态估计与静态建图，实验表明其精度和鲁棒性优于其他算法。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30521">Aerial Manipulation in the Wild with Onboard Perception, Policy Learning, and Whole-Body Control</a><p>本文针对户外环境下的空中操作难题，提出了一套集成模仿学习、机载激光雷达惯性状态估计与全身模型预测控制的实机框架。<br>
◆ 方法上采用扩散策略从操作示范中学习，基于机载观测生成期望末端执行器运动指令。<br>
◆ 学习到的指令由全身MPC执行，联合协调飞行平台与机械臂以跟踪期望末端轨迹。<br>
◆ 状态估计采用机载激光雷达惯性里程计，摆脱了对外部动捕基础设施的依赖。<br>
◆ 在实体空中操作平台上完成了完整框架验证，成功执行了户外操作任务。<br>
◆ 实验表明示范驱动的操作策略可与机载状态估计及基于模型的全身控制有效结合，将空中操作拓展至受控室内环境之外。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26315">ArborSplat: Online Semantic Gaussian Splatting SLAM for Orchards</a><p>ArborSplat提出面向果园的在线语义3D高斯泼溅SLAM，解决树干、棚架、果实等细长结构语义转移不可靠的问题。<br>
◆ 以LiDAR里程计跟踪，并直接在高斯地图上优化语义，摆脱纯外观驱动的优化限制。<br>
◆ 利用每个关键帧立体点云拟合地平面，并用类别特定高度带约束语义优化。<br>
◆ 在线融合多视图证据为语义点云，同时拒绝与局部地面或单目深度不一致的标签。<br>
◆ 通过类别约束细化为欠代表结构保留高斯容量，在低预算下提升树类训练视图精度。<br>
在苹果和梨园休眠、开花、采收期，12条全程路线ATE均低于0.5米；301帧共享片段上mIoU优于SGS-SLAM和GS3LAM，训练视图高0.23至0.50、留出高0.15至0.36，速度快1.7至7.5倍，SemGauss-SLAM全部显存不足。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25900">You Should Be Properly Scoring Your Odometry</a><p>论文指出现有里程计评估用RMSE等点指标忽略协方差的问题，提出以严格适当评分规则连同不确定度一起评分的方法。<br>
◆ 严格适当评分规则同时评估估计值与协方差：无协方差时退化为点指标，有协方差时可诊断协方差不一致性。<br>
◆ 协方差编码估计器置信度并加权各方向误差，避免对高不确定方向的高误差过度惩罚。<br>
◆ 提出单边成对检验，无需真值即可暴露两个估计器中至少一个的过度自信。<br>
◆ 开源框架smfeval实现评分规则与检验，并用于地面LiDAR-惯性里程计平移分量的不确定度质量评估。<br>
◆ 在四个滤波器中均发现过度自信，最差案例报告厘米级确定度却对应公里级误差；溯源发现滤波器给LiDAR量测分配了超过其实际携带的新息信息。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25813">MOLA LiDAR-Inertial Odometry (MOLA-LIO) on the COMFORT Localization Benchmark</a><p>本文针对COMFORT定位基准（GrandTour数据集，Boxi载荷）中的实时定位问题，将MOLA-LO扩展为融合LiDAR、IMU及可选足式运动学里程计的多源里程计系统MOLA-LIO。<br>
◆ 在原有纯LiDAR里程计MOLA-LO基础上引入IMU数据流，构建LiDAR-惯性紧耦合系统以提升定位鲁棒性。<br>
◆ 支持可选接入足式运动学里程计，利用腿式机器人运动约束进一步增强状态估计。<br>
◆ 详细描述了系统架构与所消费的传感器数据流，并给出选取提交配置的本地实验协议。<br>
◆ 提供了支撑其“实时性”主张的实测测量数据，验证系统满足实时运行要求。<br>
◆ 作为IROS 2026 COMFORT定位基准的参赛报告，给出了可复现的配置选择流程与评估依据。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.13675">Does Online Gravity Estimation Matter? Revisiting a Silent Design Split in LiDAR-Inertial Odometry</a><p>本文针对LIO系统初始化后是否持续在线估计重力这一被忽视的设计分歧，在FAST-LIO2和LIO-SAM中对比四种重力-偏置状态配置并单独测试重力方向因子。<br>
◆ 在12个FAST-LIO2序列上，持续LiDAR校正下固定重力的垂直与3D位置误差平均配对变化90%置信区间均在±2%内，LIO-SAM的4个序列也无一致收益。<br>
◆ 多秒LiDAR中断（而非距离或视场缩减）会暴露固定重力的轨迹相关代价，历史匹配的23D到21D切换将可重复的3D误差上升定位在LiDAR更新恢复之后。<br>
◆ 5秒中断下，来自同一IMU预积分的方向因子在Hall05上提升精度，但在TUHH在线重力时使两项误差均变差。<br>
◆ 动态起始测试显示固定偏置在特定起始相位会失败，因此建议保持重力与加速度计偏置在线以增强鲁棒性，方向因子仅在验证目标工况下确有垂直与3D精度收益后使用。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.02306">Contact-Constrained Lower-Limb Joint-Offset Calibration for Humanoid Robots</a><p>论文针对人形机器人下肢关节编码器偏移标定依赖外部动捕或标靶的问题，提出仅利用机载关节编码器和骨盆IMU、在静态双足支撑下完成自包含标定的框架，通过最小化正向运动学中脚间变换随姿态变化的离散度求解12维偏移向量。<br>
◆ 方法上将双足固定时脚间变换应恒定作为约束，构建非线性最小二乘问题，并用Hessian特征结构分析揭示平行俯仰轴导致的旋转耦合及可观测性规律。<br>
◆ 针对A3的pitch-roll-yaw关节顺序，指出髋roll与髋yaw激励可降低髋pitch耦合，并用站立姿态膝先验锚定弱俯仰链分解。<br>
◆ 仿真与实机注入测试表明标定一致有效，留出记录上A3足高RMS残差从4.26降至2.20 mm，A2从8.03降至1.43 mm。<br>
◆ 独立LiDAR-惯性参考验证了俯仰耦合通道，去除注入俯仰偏移后腿式里程计垂直漂移向LiDAR轨迹回归。<br>
◆ 结论是少量静态双足站姿即可为充分激励方向提供接触一致修正，但弱俯仰链中个体偏移仍依赖先验。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.17198">TIO-Former: Ultra-Lightweight 6-Directional ToF-Inertial Odometry for Nano-UAVs via a Streaming Causal Transformer</a> · <a href="https://github.com/Ly041021/TIO-Former">代码</a><p>论文针对纳米无人机在严苛SWaP-C约束下难以用视觉、激光雷达或光流实现可靠自主导航的问题，提出无相机、无光流、无地图的TIO-Former测距-惯性里程计框架，仅用IMU和15克重的六个正交8×8 ToF阵列实现6自由度自运动估计。<br>
◆ 前端对连续距离网格做双边门控差分，并以IMU引导的交叉注意力按平台运动学动态路由方向特征，缓解无效回波与各向异性可观测性问题。<br>
◆ 提出流式因果Transformer，将未压缩局部KV缓存与压缩Chunk-FIFO记忆结合，使推理开销和内存占用不随飞行时长增长。<br>
◆ 真实飞行中开环位置误差较纳米无人机光流降低54.4%，较学习型惯性基线降低66.4%至89.1%。<br>
◆ 在多种环境和严重传感退化条件下验证了鲁棒性，并在RISC-V边缘伴飞计算机上实现P95延迟10.466毫秒、峰值常驻内存6.324 MiB（不足系统RAM的5%）。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19336">Dynamic-LIVO: A Dynamic-Aware LiDAR-Inertial-Visual Odometry System Using Spatio-Temporal Normals</a><p>Dynamic-LIVO提出一种动态感知的激光-惯性-视觉里程计系统，用于动态环境中的鲁棒状态估计与静态彩色建图。<br>
其核心是利用时空法线分析识别动态激光点，并将分类结果传播到激光惯性和视觉惯性更新，避免动态观测污染状态估计与建图。<br>
◆ 采用时空法线分析检测动态激光点，并将动态分类贯穿激光惯性及视觉惯性更新，实现多模态一致过滤。<br>
◆ 提出时间延迟的时空法线估计策略，延迟对约束不足点的分类，待更多观测后再评估，提高动态分类可靠性并保留静态点用于建图。<br>
◆ 在公开和自采多传感器配置数据集上验证，系统提升动态环境定位精度并生成更干净的静态彩色地图。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2410.05433">2Fast-2Lamaa: Large-Scale Lidar-Inertial Localization and Mapping with Continuous Distance Fields</a> · <a href="https://github.com/clegenti/2fast2lamaa">代码</a><p>本文提出2Fast-2Lamaa激光雷达惯性状态估计框架，用于里程计、建图与定位，解决大规模场景下几何一致性与实时性问题。<br>
◆ 创新性地采用基于优化的激光扫描去畸变方法，利用连续IMU预积分建模每个激光点时刻的位姿，仅用11个状态变量参数化100-200ms连续轨迹，实现无先验的运动畸变校正。<br>
◆ 通过最小化激光特征的点到线、点到面距离进行局部状态估计，直接提供扫描间里程计，并将去畸变扫描用于扫描到地图配准以保持长期几何一致性。<br>
◆ 地图表示采用高斯过程构建连续距离场，支持空间任意点的点到面距离查询，通过非线性最小二乘优化精化扫描位姿，并包含动态物体去除机制。<br>
◆ 在超过750公里公开及自采数据集上验证，里程计和定位误差分别低至0.22%和0.06米，达到先进水平，实时实现已开源。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12837">Parameter Sensitivity Analysis for Aerial LiDAR-Inertial Odometries in low-altitude flights</a><p>论文针对低空无人机LiDAR-惯性里程计调参困难且性能依赖场景、LiDAR和运动的问题，系统分析了FAST-LIO2与Cartographer的LIO模块的参数敏感性。研究在多种低空飞行数据集上通过穷举网格搜索获取参数组合与绝对轨迹误差，并用Pearson相关和随机森林排列重要性量化各参数影响。分析识别出影响性能的关键参数，提出简化调参流程与调参建议，使两算法在94%案例中达到网格搜索最优性能5厘米内的ATE。<br>
◆ 首次面向低空飞行空中LiDAR SLAM数据集，对EKF型FAST-LIO2和图优化型Cartographer的LIO模块进行系统参数敏感性对比分析。<br>
◆ 融合穷举网格搜索、Pearson相关与随机森林排列重要性，量化单参数及参数组合对ATE的影响并识别关键参数。<br>
◆ 提出可操作的简化调参流程与调参建议，在94%分析案例中取得与网格搜索最优值相差5厘米内的ATE。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07091">Human-Aware Target Tracking and Navigation: Fusing Kinematic State Estimation with Structural Map Constraints</a><p>本文针对动态环境中人员跟随机器人因遮挡导致目标跟踪丢失的问题，提出融合运动状态估计与结构地图约束的端到端自主导航系统。<br>
◆ 感知层采用深度学习视觉跟踪与二维激光雷达点云聚类的多模态融合，实现对标记人员的高保真跟踪。<br>
◆ 状态估计层将感知数据与轮式里程计和IMU融合，保证稳定定位。<br>
◆ 跟踪丢失时启用基于预定义拓扑地图的恢复框架，通过图搜索沿结构化步行通道传播目标最后已知轨迹，并遵循左侧通行约定。<br>
◆ 系统生成离散可行未来轨迹以推理目标可能的结构性转向（如直行或路口转弯），并将地图引导预测直接输入局部避障规划器，实现安全可预测的持续跟随直至视觉重获目标。<br>
◆ 真实密集多人环境实验表明，在长达7秒的主要遮挡事件中目标重获成功率达71.4%。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.05325">FIRE-LIVWO: Robust LiDAR-Inertial-Visual-Wheel Odometry via Failure-Immune mmWave Radar Enhancement</a><p>FIRE-LIVWO提出了一种基于迭代误差状态卡尔曼滤波的紧耦合多模态里程计框架，用于解决煤矿井下大尺度复杂环境中视觉信息缺失、激光点云特征退化以及长直自相似巷道导致的几何退化问题。该框架将4D毫米波雷达、激光雷达和视觉特征统一到VoxelMap中，并联合构建雷达-激光点面残差与稀疏视觉光度残差。在烟尘环境下，利用雷达强穿透性并引入逐点多普勒速度约束来保持状态可观测性；在几何退化巷道中，通过非完整约束和在线杆臂补偿紧耦合轮式里程计以减少漂移。<br>
◆设计基于几何与视觉可观测性分析的退化检测与自适应融合模型切换策略，能够在线量化可观测性并动态调整各模态权重。<br>
◆在真实煤矿实验中准确识别失效边界，实现极端条件下的可靠模态切换，平均定位误差达5.677米，优于现有基线。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03720">RoughSense: Lightweight Terrain-Induced Rover Vibration Prediction Using Point Clouds and IMU Feedback</a><p>该论文提出一种名为RoughSense的轻量级振动感知地形可通行性建图方法，面向地下等资源受限的太空环境，仅利用LiDAR点云与IMU数据即可实现实时振动预测。其核心贡献在于设计了一种结合几何估计与实测反馈的自适应校正机制，在SLAM生成的局部点云块上通过RANSAC估算初始振动代理，同时用IMU记录真实振动响应，并利用递推最小二乘在线修正几何与实测之间的偏差，使系统能随环境变化持续调整。整个方法无需高算力或额外传感器，适合星载低功耗平台。实验在月球模拟场地、户外场地和地下矿井中验证了其泛化性与实用性。<br>
◆ 创新点一：将RANSAC应用于局部点云块，直接从地形几何中提取轻量振动先验，避免复杂建模。<br>
◆ 创新点二：利用IMU反馈作为实时标签，通过递推最小二乘在线修正几何预测，实现感知与实测的自适应融合。<br>
◆ 创新点三：仅依赖LiDAR和IMU两种常见传感器，计算开销低，适用于通信受限的自主导航场景。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03561">TRaIL-Odom: Tightly Coupled Continuous Time Radar-IMU-LiDAR Odometry with Adaptive Doppler Weighting</a> · <a href="https://github.com/ChiyunNoh/TRaIL-Odom">代码</a><p>本文针对现有雷达-激光雷达融合里程计采用固定残差权重、忽视雷达多普勒信息随扫描和方向变化的问题，提出TRaIL-Odom紧耦合连续时间雷达-IMU-激光雷达里程计框架及两种退化感知多普勒重加权模块。<br>
◆ 创新性地设计逐点多普勒重加权模块，先由激光雷达几何识别弱平移方向，再依据各雷达多普勒约束与弱子空间的对齐程度调整其权重。<br>
◆ 提出扫描级雷达增益调度模块，利用激光雷达几何各向异性整体调节雷达贡献，在激光雷达可观测性差时增强雷达、可靠时抑制雷达。<br>
◆ 在13个序列上取得当前最优的整体性能，并在几何退化场景中优势明显。<br>
◆ 在三个退化序列的消融实验中，两种自适应加权模块结合使RMSE ATE和RTE相对固定权重基线分别降低86.0%和78.5%。<br>
◆ 代码与配套数据集已公开，便于复现与后续研究。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2503.04580">DogLegs: Robust Proprioceptive State Estimation for Legged Robots Using Multiple Leg-Mounted IMUs</a> · <a href="https://github.com/YibinWu/DogLegs">代码</a><p>本文针对外部感知传感器在极端环境中可能失效的问题，提出DogLegs系统，通过扩展卡尔曼滤波器融合机身IMU、关节编码器和多个腿部IMU，实现足式机器人本体状态估计。<br>
◆ 滤波器系统包含所有IMU坐标系的误差状态，统一建模多IMU融合问题。<br>
◆ 利用腿部IMU检测足端接触，为零速度更新提供依据，从而修正腿部IMU状态。<br>
◆ 通过腿部运动学计算机身IMU与腿部IMU之间的相对位置约束，用于更新机身状态并抑制各IMU误差漂移。<br>
◆ 野外实验表明，该方法在多种地形下的状态估计精度优于仅使用机身IMU和关节编码器的传统腿部里程计方法。<br>
◆ 作者公开了代码和数据集，便于研究社区复现与使用。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36753">Degeneracy-Orthogonal Geometric Constraints for LiDAR SLAM</a><details><summary>摘要</summary>本文针对长隧道、管道等轴向均匀走廊中LiDAR SLAM沿特征薄弱行进方向的纵向漂移与结构退化问题，提出退化的正交几何约束方案。该方案不再仅依赖局部扫描匹配，而是利用横截面地标如管接头、结构环沿退化轴提供度量约束。<br>
◆ 提出结构对齐的横截面地标描述子DeCOD，通过相对于估计边界轮廓的带符号法向偏差参数化细微表面差异。<br>
◆ 在匹配中显式解决航向歧义，并通过畸变估计解耦一阶轮廓误差，提升近似相同剖面地标的区分与检索鲁棒性。<br>
◆ 将匹配地标构建为几何因子，在位姿图优化中约束横截面位置和走廊轴对齐，从而修正纵向漂移且不约束绕公共轴旋转。<br>
◆ 在公开基准和现场实验中，DeCOD优于标准3D描述子，并可跨不同里程计前端稳定轨迹、可靠抑制几何退化下的纵向漂移。</details></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34702">MarsLab: A Martian Rover Simulator for Planetary Rover Autonomous Navigation</a> · <a href="https://kimhoyun-robotair.github.io/MarsLab/">代码</a><details><summary>摘要</summary>MarsLab 是面向火星车自主导航的开源、ROS2 原生模拟器，旨在弥补现有火星仿真资源在范围与接口上的差异。<br>
◆ 它融合 HiRISE 衍生地形与程序化地形，并支持岩石、陨石坑、太阳光照和大气尘埃等参数化配置。<br>
◆ 它在 NVIDIA Isaac Sim 中运行 Perseverance 级火星车，并通过标准 ROS2 话题发布 RGB、深度、RGB-D 点云、LiDAR、IMU、轮式里程计和 GT 位姿。<br>
◆ 它提供跨传感模态、尘埃水平、场景几何和路线长度的 SLAM 基准，以及重复火星基地穿越下光照与尘埃变化的 VPR 基准。<br>
◆ 借助可控场景变化和共享 GT 轨迹，可在同一模拟器中比较轨迹级估计与图像级地点识别。<br>
MarsLab 的核心价值是为火星车自主导航算法提供可复现、可扩展且贴近火星环境的仿真评测平台。</details></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.29374">FMCW-LIO: A Doppler LiDAR-Inertial Odometry</a><details><summary>摘要</summary>传统LIO/SLAM主要依赖几何特征，而FMCW Doppler LiDAR能同时提供高分辨率点距离和瞬时点多普勒速度，为利用运动测量提供了新契机。<br>
本文提出FMCW-LIO，一种利用FMCW Doppler LiDAR内禀多普勒测量的鲁棒LIO。<br>
◆ 设计运动补偿方法，以正确利用多普勒速度并避免运动影响。<br>
◆ 引入多普勒辅助观测模型，在流形上进行状态估计。<br>
◆ 利用多普勒准则有效剔除动态点，从而获得更一致的几何观测。<br>
在结构退化等多样场景中实现准确状态估计与静态建图，实验表明其精度和鲁棒性优于其他算法。</details></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30521">Aerial Manipulation in the Wild with Onboard Perception, Policy Learning, and Whole-Body Control</a><details><summary>摘要</summary>本文针对户外环境下的空中操作难题，提出了一套集成模仿学习、机载激光雷达惯性状态估计与全身模型预测控制的实机框架。<br>
◆ 方法上采用扩散策略从操作示范中学习，基于机载观测生成期望末端执行器运动指令。<br>
◆ 学习到的指令由全身MPC执行，联合协调飞行平台与机械臂以跟踪期望末端轨迹。<br>
◆ 状态估计采用机载激光雷达惯性里程计，摆脱了对外部动捕基础设施的依赖。<br>
◆ 在实体空中操作平台上完成了完整框架验证，成功执行了户外操作任务。<br>
◆ 实验表明示范驱动的操作策略可与机载状态估计及基于模型的全身控制有效结合，将空中操作拓展至受控室内环境之外。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26315">ArborSplat: Online Semantic Gaussian Splatting SLAM for Orchards</a><details><summary>摘要</summary>ArborSplat提出面向果园的在线语义3D高斯泼溅SLAM，解决树干、棚架、果实等细长结构语义转移不可靠的问题。<br>
◆ 以LiDAR里程计跟踪，并直接在高斯地图上优化语义，摆脱纯外观驱动的优化限制。<br>
◆ 利用每个关键帧立体点云拟合地平面，并用类别特定高度带约束语义优化。<br>
◆ 在线融合多视图证据为语义点云，同时拒绝与局部地面或单目深度不一致的标签。<br>
◆ 通过类别约束细化为欠代表结构保留高斯容量，在低预算下提升树类训练视图精度。<br>
在苹果和梨园休眠、开花、采收期，12条全程路线ATE均低于0.5米；301帧共享片段上mIoU优于SGS-SLAM和GS3LAM，训练视图高0.23至0.50、留出高0.15至0.36，速度快1.7至7.5倍，SemGauss-SLAM全部显存不足。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25900">You Should Be Properly Scoring Your Odometry</a><details><summary>摘要</summary>论文指出现有里程计评估用RMSE等点指标忽略协方差的问题，提出以严格适当评分规则连同不确定度一起评分的方法。<br>
◆ 严格适当评分规则同时评估估计值与协方差：无协方差时退化为点指标，有协方差时可诊断协方差不一致性。<br>
◆ 协方差编码估计器置信度并加权各方向误差，避免对高不确定方向的高误差过度惩罚。<br>
◆ 提出单边成对检验，无需真值即可暴露两个估计器中至少一个的过度自信。<br>
◆ 开源框架smfeval实现评分规则与检验，并用于地面LiDAR-惯性里程计平移分量的不确定度质量评估。<br>
◆ 在四个滤波器中均发现过度自信，最差案例报告厘米级确定度却对应公里级误差；溯源发现滤波器给LiDAR量测分配了超过其实际携带的新息信息。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25813">MOLA LiDAR-Inertial Odometry (MOLA-LIO) on the COMFORT Localization Benchmark</a><details><summary>摘要</summary>本文针对COMFORT定位基准（GrandTour数据集，Boxi载荷）中的实时定位问题，将MOLA-LO扩展为融合LiDAR、IMU及可选足式运动学里程计的多源里程计系统MOLA-LIO。<br>
◆ 在原有纯LiDAR里程计MOLA-LO基础上引入IMU数据流，构建LiDAR-惯性紧耦合系统以提升定位鲁棒性。<br>
◆ 支持可选接入足式运动学里程计，利用腿式机器人运动约束进一步增强状态估计。<br>
◆ 详细描述了系统架构与所消费的传感器数据流，并给出选取提交配置的本地实验协议。<br>
◆ 提供了支撑其“实时性”主张的实测测量数据，验证系统满足实时运行要求。<br>
◆ 作为IROS 2026 COMFORT定位基准的参赛报告，给出了可复现的配置选择流程与评估依据。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.13675">Does Online Gravity Estimation Matter? Revisiting a Silent Design Split in LiDAR-Inertial Odometry</a><details><summary>摘要</summary>本文针对LIO系统初始化后是否持续在线估计重力这一被忽视的设计分歧，在FAST-LIO2和LIO-SAM中对比四种重力-偏置状态配置并单独测试重力方向因子。<br>
◆ 在12个FAST-LIO2序列上，持续LiDAR校正下固定重力的垂直与3D位置误差平均配对变化90%置信区间均在±2%内，LIO-SAM的4个序列也无一致收益。<br>
◆ 多秒LiDAR中断（而非距离或视场缩减）会暴露固定重力的轨迹相关代价，历史匹配的23D到21D切换将可重复的3D误差上升定位在LiDAR更新恢复之后。<br>
◆ 5秒中断下，来自同一IMU预积分的方向因子在Hall05上提升精度，但在TUHH在线重力时使两项误差均变差。<br>
◆ 动态起始测试显示固定偏置在特定起始相位会失败，因此建议保持重力与加速度计偏置在线以增强鲁棒性，方向因子仅在验证目标工况下确有垂直与3D精度收益后使用。</details></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.02306">Contact-Constrained Lower-Limb Joint-Offset Calibration for Humanoid Robots</a><details><summary>摘要</summary>论文针对人形机器人下肢关节编码器偏移标定依赖外部动捕或标靶的问题，提出仅利用机载关节编码器和骨盆IMU、在静态双足支撑下完成自包含标定的框架，通过最小化正向运动学中脚间变换随姿态变化的离散度求解12维偏移向量。<br>
◆ 方法上将双足固定时脚间变换应恒定作为约束，构建非线性最小二乘问题，并用Hessian特征结构分析揭示平行俯仰轴导致的旋转耦合及可观测性规律。<br>
◆ 针对A3的pitch-roll-yaw关节顺序，指出髋roll与髋yaw激励可降低髋pitch耦合，并用站立姿态膝先验锚定弱俯仰链分解。<br>
◆ 仿真与实机注入测试表明标定一致有效，留出记录上A3足高RMS残差从4.26降至2.20 mm，A2从8.03降至1.43 mm。<br>
◆ 独立LiDAR-惯性参考验证了俯仰耦合通道，去除注入俯仰偏移后腿式里程计垂直漂移向LiDAR轨迹回归。<br>
◆ 结论是少量静态双足站姿即可为充分激励方向提供接触一致修正，但弱俯仰链中个体偏移仍依赖先验。</details></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.17198">TIO-Former: Ultra-Lightweight 6-Directional ToF-Inertial Odometry for Nano-UAVs via a Streaming Causal Transformer</a> · <a href="https://github.com/Ly041021/TIO-Former">代码</a><details><summary>摘要</summary>论文针对纳米无人机在严苛SWaP-C约束下难以用视觉、激光雷达或光流实现可靠自主导航的问题，提出无相机、无光流、无地图的TIO-Former测距-惯性里程计框架，仅用IMU和15克重的六个正交8×8 ToF阵列实现6自由度自运动估计。<br>
◆ 前端对连续距离网格做双边门控差分，并以IMU引导的交叉注意力按平台运动学动态路由方向特征，缓解无效回波与各向异性可观测性问题。<br>
◆ 提出流式因果Transformer，将未压缩局部KV缓存与压缩Chunk-FIFO记忆结合，使推理开销和内存占用不随飞行时长增长。<br>
◆ 真实飞行中开环位置误差较纳米无人机光流降低54.4%，较学习型惯性基线降低66.4%至89.1%。<br>
◆ 在多种环境和严重传感退化条件下验证了鲁棒性，并在RISC-V边缘伴飞计算机上实现P95延迟10.466毫秒、峰值常驻内存6.324 MiB（不足系统RAM的5%）。</details></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19336">Dynamic-LIVO: A Dynamic-Aware LiDAR-Inertial-Visual Odometry System Using Spatio-Temporal Normals</a><details><summary>摘要</summary>Dynamic-LIVO提出一种动态感知的激光-惯性-视觉里程计系统，用于动态环境中的鲁棒状态估计与静态彩色建图。<br>
其核心是利用时空法线分析识别动态激光点，并将分类结果传播到激光惯性和视觉惯性更新，避免动态观测污染状态估计与建图。<br>
◆ 采用时空法线分析检测动态激光点，并将动态分类贯穿激光惯性及视觉惯性更新，实现多模态一致过滤。<br>
◆ 提出时间延迟的时空法线估计策略，延迟对约束不足点的分类，待更多观测后再评估，提高动态分类可靠性并保留静态点用于建图。<br>
◆ 在公开和自采多传感器配置数据集上验证，系统提升动态环境定位精度并生成更干净的静态彩色地图。</details></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2410.05433">2Fast-2Lamaa: Large-Scale Lidar-Inertial Localization and Mapping with Continuous Distance Fields</a> · <a href="https://github.com/clegenti/2fast2lamaa">代码</a><details><summary>摘要</summary>本文提出2Fast-2Lamaa激光雷达惯性状态估计框架，用于里程计、建图与定位，解决大规模场景下几何一致性与实时性问题。<br>
◆ 创新性地采用基于优化的激光扫描去畸变方法，利用连续IMU预积分建模每个激光点时刻的位姿，仅用11个状态变量参数化100-200ms连续轨迹，实现无先验的运动畸变校正。<br>
◆ 通过最小化激光特征的点到线、点到面距离进行局部状态估计，直接提供扫描间里程计，并将去畸变扫描用于扫描到地图配准以保持长期几何一致性。<br>
◆ 地图表示采用高斯过程构建连续距离场，支持空间任意点的点到面距离查询，通过非线性最小二乘优化精化扫描位姿，并包含动态物体去除机制。<br>
◆ 在超过750公里公开及自采数据集上验证，里程计和定位误差分别低至0.22%和0.06米，达到先进水平，实时实现已开源。</details></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12837">Parameter Sensitivity Analysis for Aerial LiDAR-Inertial Odometries in low-altitude flights</a><details><summary>摘要</summary>论文针对低空无人机LiDAR-惯性里程计调参困难且性能依赖场景、LiDAR和运动的问题，系统分析了FAST-LIO2与Cartographer的LIO模块的参数敏感性。研究在多种低空飞行数据集上通过穷举网格搜索获取参数组合与绝对轨迹误差，并用Pearson相关和随机森林排列重要性量化各参数影响。分析识别出影响性能的关键参数，提出简化调参流程与调参建议，使两算法在94%案例中达到网格搜索最优性能5厘米内的ATE。<br>
◆ 首次面向低空飞行空中LiDAR SLAM数据集，对EKF型FAST-LIO2和图优化型Cartographer的LIO模块进行系统参数敏感性对比分析。<br>
◆ 融合穷举网格搜索、Pearson相关与随机森林排列重要性，量化单参数及参数组合对ATE的影响并识别关键参数。<br>
◆ 提出可操作的简化调参流程与调参建议，在94%分析案例中取得与网格搜索最优值相差5厘米内的ATE。</details></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07091">Human-Aware Target Tracking and Navigation: Fusing Kinematic State Estimation with Structural Map Constraints</a><details><summary>摘要</summary>本文针对动态环境中人员跟随机器人因遮挡导致目标跟踪丢失的问题，提出融合运动状态估计与结构地图约束的端到端自主导航系统。<br>
◆ 感知层采用深度学习视觉跟踪与二维激光雷达点云聚类的多模态融合，实现对标记人员的高保真跟踪。<br>
◆ 状态估计层将感知数据与轮式里程计和IMU融合，保证稳定定位。<br>
◆ 跟踪丢失时启用基于预定义拓扑地图的恢复框架，通过图搜索沿结构化步行通道传播目标最后已知轨迹，并遵循左侧通行约定。<br>
◆ 系统生成离散可行未来轨迹以推理目标可能的结构性转向（如直行或路口转弯），并将地图引导预测直接输入局部避障规划器，实现安全可预测的持续跟随直至视觉重获目标。<br>
◆ 真实密集多人环境实验表明，在长达7秒的主要遮挡事件中目标重获成功率达71.4%。</details></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.05325">FIRE-LIVWO: Robust LiDAR-Inertial-Visual-Wheel Odometry via Failure-Immune mmWave Radar Enhancement</a><details><summary>摘要</summary>FIRE-LIVWO提出了一种基于迭代误差状态卡尔曼滤波的紧耦合多模态里程计框架，用于解决煤矿井下大尺度复杂环境中视觉信息缺失、激光点云特征退化以及长直自相似巷道导致的几何退化问题。该框架将4D毫米波雷达、激光雷达和视觉特征统一到VoxelMap中，并联合构建雷达-激光点面残差与稀疏视觉光度残差。在烟尘环境下，利用雷达强穿透性并引入逐点多普勒速度约束来保持状态可观测性；在几何退化巷道中，通过非完整约束和在线杆臂补偿紧耦合轮式里程计以减少漂移。<br>
◆设计基于几何与视觉可观测性分析的退化检测与自适应融合模型切换策略，能够在线量化可观测性并动态调整各模态权重。<br>
◆在真实煤矿实验中准确识别失效边界，实现极端条件下的可靠模态切换，平均定位误差达5.677米，优于现有基线。</details></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03720">RoughSense: Lightweight Terrain-Induced Rover Vibration Prediction Using Point Clouds and IMU Feedback</a><details><summary>摘要</summary>该论文提出一种名为RoughSense的轻量级振动感知地形可通行性建图方法，面向地下等资源受限的太空环境，仅利用LiDAR点云与IMU数据即可实现实时振动预测。其核心贡献在于设计了一种结合几何估计与实测反馈的自适应校正机制，在SLAM生成的局部点云块上通过RANSAC估算初始振动代理，同时用IMU记录真实振动响应，并利用递推最小二乘在线修正几何与实测之间的偏差，使系统能随环境变化持续调整。整个方法无需高算力或额外传感器，适合星载低功耗平台。实验在月球模拟场地、户外场地和地下矿井中验证了其泛化性与实用性。<br>
◆ 创新点一：将RANSAC应用于局部点云块，直接从地形几何中提取轻量振动先验，避免复杂建模。<br>
◆ 创新点二：利用IMU反馈作为实时标签，通过递推最小二乘在线修正几何预测，实现感知与实测的自适应融合。<br>
◆ 创新点三：仅依赖LiDAR和IMU两种常见传感器，计算开销低，适用于通信受限的自主导航场景。</details></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03561">TRaIL-Odom: Tightly Coupled Continuous Time Radar-IMU-LiDAR Odometry with Adaptive Doppler Weighting</a> · <a href="https://github.com/ChiyunNoh/TRaIL-Odom">代码</a><details><summary>摘要</summary>本文针对现有雷达-激光雷达融合里程计采用固定残差权重、忽视雷达多普勒信息随扫描和方向变化的问题，提出TRaIL-Odom紧耦合连续时间雷达-IMU-激光雷达里程计框架及两种退化感知多普勒重加权模块。<br>
◆ 创新性地设计逐点多普勒重加权模块，先由激光雷达几何识别弱平移方向，再依据各雷达多普勒约束与弱子空间的对齐程度调整其权重。<br>
◆ 提出扫描级雷达增益调度模块，利用激光雷达几何各向异性整体调节雷达贡献，在激光雷达可观测性差时增强雷达、可靠时抑制雷达。<br>
◆ 在13个序列上取得当前最优的整体性能，并在几何退化场景中优势明显。<br>
◆ 在三个退化序列的消融实验中，两种自适应加权模块结合使RMSE ATE和RTE相对固定权重基线分别降低86.0%和78.5%。<br>
◆ 代码与配套数据集已公开，便于复现与后续研究。</details></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2503.04580">DogLegs: Robust Proprioceptive State Estimation for Legged Robots Using Multiple Leg-Mounted IMUs</a> · <a href="https://github.com/YibinWu/DogLegs">代码</a><details><summary>摘要</summary>本文针对外部感知传感器在极端环境中可能失效的问题，提出DogLegs系统，通过扩展卡尔曼滤波器融合机身IMU、关节编码器和多个腿部IMU，实现足式机器人本体状态估计。<br>
◆ 滤波器系统包含所有IMU坐标系的误差状态，统一建模多IMU融合问题。<br>
◆ 利用腿部IMU检测足端接触，为零速度更新提供依据，从而修正腿部IMU状态。<br>
◆ 通过腿部运动学计算机身IMU与腿部IMU之间的相对位置约束，用于更新机身状态并抑制各IMU误差漂移。<br>
◆ 野外实验表明，该方法在多种地形下的状态估计精度优于仅使用机身IMU和关节编码器的传统腿部里程计方法。<br>
◆ 作者公开了代码和数据集，便于研究社区复现与使用。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-08">2026-08 · 8 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 8 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25427">SUPER ODOMETRY 2.0: Resilient Odometry via Hierarchical Adaptation</a><p>本文针对机器人在烟雾、沙尘、雪天和低光等严重感知退化环境下里程计易失效的问题，提出Super Odometry传感器融合框架，通过分层自适应机制提升鲁棒性。<br>
◆ 构建从低到高四层自适应结构，涵盖自适应特征选择、自适应状态方向选择、自适应引擎选择以及基于学习的惯性里程计。<br>
◆ 提出基于学习的惯性里程计，利用超过100小时异构机器人平台数据训练，能够捕获全面的运动动力学特征。<br>
◆ 将IMU提升到与相机、激光雷达同等重要的地位，在外感知传感器失效时提供可靠的备用方案。<br>
◆ 在200公里、800小时的实际运行中验证，覆盖空中、轮式和足式机器人队列及多种传感器配置与剧烈运动工况。<br>
◆ 在多种环境退化和激进运动场景下均表现出韧性，推动了全退化环境下机器人长期安全自主的发展。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.21433">The Setting of IMU Parameters in Kalman Filtering-based Information Fusion</a><p>本文针对传感器融合中IMU参数整定困难、静态标定噪声与偏置不稳定性难以适应复杂工况的问题，提出在卡尔曼滤波框架下基于Allan方差标定的IMU参数设置方法。<br>
◆ 利用功率谱密度与Allan方差之间的关系，构建连续时间滤波中的过程不确定性建模。<br>
◆ 将静态Allan方差标定结果转化为可适应动态工况的滤波参数，减少对经验调参的依赖。<br>
◆ 在INS/GNSS组合、激光雷达惯性里程计和视觉惯性里程计三类典型系统中验证了该参数设置流程的可行性与有效性。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2605.21150">EllipseLIO: Adaptive LiDAR Inertial Odometry with an Ellipsoid Representation</a> · <a href="https://github.com/v4rl-ucy/ellipselio">代码</a><p>本文针对现有LIO方法在异构环境与不同激光雷达传感器下需场景特定调参、难以保持鲁棒性的问题，提出实时LIO方法EllipseLIO，通过自适应于传感器能力与环境的扫描滤波和配准方法实现跨场景泛化。<br>
◆ 采用椭球表示（Ellipsoid Representation）构建自适应激光雷达扫描滤波与配准机制，无需针对特定场景人工调参。<br>
◆ 方法能够根据传感器能力和环境特征自动调整，适应异构激光雷达传感器与多样化环境。<br>
◆ 在五个涵盖多样且具挑战性场景的数据集上与当前最优LIO方法进行实验对比。<br>
◆ 实验表明EllipseLIO整体性能最佳，平均里程计误差比第二名方法低35%。<br>
◆ EllipseLIO是唯一在所有实验中均未出现发散的方法，并已开源。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2604.15052">CAVERS: Multimodal SLAM Data from a Natural Karstic Cave with Ground Truth Motion Capture</a> · <a href="https://github.com/spaceuma/cavers">代码</a><p>本文针对天然喀斯特洞穴中自主机器人感知与导航缺乏公开多模态数据集的问题，提出了在西班牙马拉加Cueva de la Victoria洞穴采集的CAVERS数据集。<br>
◆ 数据集覆盖两个结构迥异的洞穴房间，包含24条序列、约335 GB数据，填补了该环境公开数据的空白。<br>
◆ 传感器套件融合了RGB-D-I相机、近红外热像仪和VLP-16激光雷达，支持手持与轮式机器人两种采集模式，并在全黑与人工照明条件下运行。<br>
◆ 多数序列由洞穴内直接安装的Optitrack动捕系统提供毫米级精度、120 Hz的6-DoF真值位姿与速度，这是该数据集的关键创新。<br>
◆ 论文对七种先进SLAM与里程计算法（涵盖视觉、视觉惯性、热惯性、激光雷达管线）及三维重建管线进行了基准评测，验证了数据集可用性。<br>
◆ 数据与补充材料已公开，为洞穴环境下的多模态感知与导航研究提供了标准化评测平台。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.14996">HP2-SLAM: Adaptive Hybrid ICP for Robust and Efficient LiDAR SLAM</a><p>HP2-SLAM是一个面向LiDAR SLAM的极简而鲁棒的框架,旨在同时解决稳健性、精度和效率难以兼顾的核心难题。它针对传统几何方法在平面或重复场景中因标准ICP局限而性能下降的问题,提出了邻域大小自适应的混合ICP策略。<br>
◆ 提出平面感知的自适应阈值机制,根据局部几何结构和密度动态分类对应关系,实现在点对面和点对点残差之间的原则性平衡。<br>
◆ 无需特征工程、学习模块或数据集特定调参,即可在结构化与退化环境中保持稳定的位姿对齐。<br>
◆ 集成子图管理、回环检测和位姿图优化构成完整SLAM流水线,在公开数据集上一致超越强几何基线,同时在普通硬件上保持实时性能,证明精心设计的几何自适应策略能够兼顾泛化性、简洁性与效率。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10623">When Your State Estimator Has Lost The Plot: Detecting Estimator Failures Via Spectral Analysis</a><p>论文针对状态估计器在未建模扰动下失效却缺乏有效自省检测的问题，提出一种与传感器无关的自省方法，通过分析近期速度估计的频域功率分布来评估估计器健康状态。<br>
◆ 方法不依赖特定传感器模态，仅对估计器输出的速度信号做频域分析，计算信号功率、频谱带宽和熵等指标。<br>
◆ 在室外飞行数据上验证，涵盖视觉惯性、激光惯性、雷达惯性三种本质不同的里程计框架。<br>
◆ 实验发现健康与退化估计之间在频谱功率上存在一致差异，可检测出51%至58%的标注失效，精确率为60%至84%。<br>
◆ 结果表明简单的频域分析即可作为轻量级自省工具，补充现有鲁棒性技术，适用于真实机器人部署。<br>
◆ 该工作为状态估计器失效检测开辟了频域分析这一有前景的新方向。</p></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.05647">KILVO: Kinematic-Inertial-LiDAR-Visual Odometry with Robust Multimodal Adaptation for Humanoid Robots</a><p>本文提出KILVO，一种面向人形机器人的运动学-惯性-激光-视觉里程计系统。该方法将关节编码器、IMU、LiDAR和相机在异步-顺序混合误差状态迭代卡尔曼滤波(ESIKF)框架下进行紧耦合融合，其中惯性数据用于预测，腿部运动学信息以高频率异步处理以提供本体感受约束，而LiDAR和视觉则按顺序进行外感受更新。<br>
◆提出首个面向人形机器人的四模态紧耦合里程计算法，统一融合关节编码器、IMU、LiDAR与相机，适配平台特性。<br>
◆设计异步-顺序混合ESIKF架构，惯性高频预测、腿部运动学异步处理、LiDAR与视觉顺序外感受更新，兼顾效率与精度。<br>
◆具备多模态自适应能力，可针对单一或多传感器退化与失效进行鲁棒切换，无需额外硬件。<br>
◆开发紧凑的接触估计模块，与状态估计共享信息，无需额外传感器即可辅助里程计精度提升。<br>
在公开数据集与多平台、多步态的真实场景实验中，KILVO在精度、效率和输出频率方面均优于现有融合方法。</p></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2507.04004">Gaussian-LIC2: LiDAR-Inertial-Camera Gaussian Splatting SLAM</a> · <a href="https://xingxingzuo.github.io/gaussian_lic2">代码</a><p>本文提出首个面向真实感渲染的LiDAR-惯性-相机高斯泼溅SLAM系统，在连续时间轨迹优化框架内实现鲁棒位姿估计与增量式3D高斯地图构建，同时兼顾视觉质量、几何精度与实时性能。<br>
◆ 利用轻量级零样本深度模型融合RGB外观线索与稀疏LiDAR测量，生成稠密深度图，解决LiDAR未覆盖区域的欠重建问题，实现可靠的高斯初始化。<br>
◆ 采用稀疏但精确的LiDAR深度监督高斯地图优化，并设计CUDA加速策略提升优化效率。<br>
◆ 将高斯地图的光度约束紧耦合进连续时间因子图优化，显著提升LiDAR退化场景下的位姿估计鲁棒性。<br>
◆ 支持RGB图像与深度图的实时高质量新视角渲染，并扩展出视频帧插值和快速3D网格提取等下游应用。<br>
◆ 构建了包含真值位姿、深度图和外推轨迹的专用LiDAR-惯性-相机数据集，用于严格的非序列新视角合成评估，数据集与代码将公开。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25427">SUPER ODOMETRY 2.0: Resilient Odometry via Hierarchical Adaptation</a><details><summary>摘要</summary>本文针对机器人在烟雾、沙尘、雪天和低光等严重感知退化环境下里程计易失效的问题，提出Super Odometry传感器融合框架，通过分层自适应机制提升鲁棒性。<br>
◆ 构建从低到高四层自适应结构，涵盖自适应特征选择、自适应状态方向选择、自适应引擎选择以及基于学习的惯性里程计。<br>
◆ 提出基于学习的惯性里程计，利用超过100小时异构机器人平台数据训练，能够捕获全面的运动动力学特征。<br>
◆ 将IMU提升到与相机、激光雷达同等重要的地位，在外感知传感器失效时提供可靠的备用方案。<br>
◆ 在200公里、800小时的实际运行中验证，覆盖空中、轮式和足式机器人队列及多种传感器配置与剧烈运动工况。<br>
◆ 在多种环境退化和激进运动场景下均表现出韧性，推动了全退化环境下机器人长期安全自主的发展。</details></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.21433">The Setting of IMU Parameters in Kalman Filtering-based Information Fusion</a><details><summary>摘要</summary>本文针对传感器融合中IMU参数整定困难、静态标定噪声与偏置不稳定性难以适应复杂工况的问题，提出在卡尔曼滤波框架下基于Allan方差标定的IMU参数设置方法。<br>
◆ 利用功率谱密度与Allan方差之间的关系，构建连续时间滤波中的过程不确定性建模。<br>
◆ 将静态Allan方差标定结果转化为可适应动态工况的滤波参数，减少对经验调参的依赖。<br>
◆ 在INS/GNSS组合、激光雷达惯性里程计和视觉惯性里程计三类典型系统中验证了该参数设置流程的可行性与有效性。</details></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2605.21150">EllipseLIO: Adaptive LiDAR Inertial Odometry with an Ellipsoid Representation</a> · <a href="https://github.com/v4rl-ucy/ellipselio">代码</a><details><summary>摘要</summary>本文针对现有LIO方法在异构环境与不同激光雷达传感器下需场景特定调参、难以保持鲁棒性的问题，提出实时LIO方法EllipseLIO，通过自适应于传感器能力与环境的扫描滤波和配准方法实现跨场景泛化。<br>
◆ 采用椭球表示（Ellipsoid Representation）构建自适应激光雷达扫描滤波与配准机制，无需针对特定场景人工调参。<br>
◆ 方法能够根据传感器能力和环境特征自动调整，适应异构激光雷达传感器与多样化环境。<br>
◆ 在五个涵盖多样且具挑战性场景的数据集上与当前最优LIO方法进行实验对比。<br>
◆ 实验表明EllipseLIO整体性能最佳，平均里程计误差比第二名方法低35%。<br>
◆ EllipseLIO是唯一在所有实验中均未出现发散的方法，并已开源。</details></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2604.15052">CAVERS: Multimodal SLAM Data from a Natural Karstic Cave with Ground Truth Motion Capture</a> · <a href="https://github.com/spaceuma/cavers">代码</a><details><summary>摘要</summary>本文针对天然喀斯特洞穴中自主机器人感知与导航缺乏公开多模态数据集的问题，提出了在西班牙马拉加Cueva de la Victoria洞穴采集的CAVERS数据集。<br>
◆ 数据集覆盖两个结构迥异的洞穴房间，包含24条序列、约335 GB数据，填补了该环境公开数据的空白。<br>
◆ 传感器套件融合了RGB-D-I相机、近红外热像仪和VLP-16激光雷达，支持手持与轮式机器人两种采集模式，并在全黑与人工照明条件下运行。<br>
◆ 多数序列由洞穴内直接安装的Optitrack动捕系统提供毫米级精度、120 Hz的6-DoF真值位姿与速度，这是该数据集的关键创新。<br>
◆ 论文对七种先进SLAM与里程计算法（涵盖视觉、视觉惯性、热惯性、激光雷达管线）及三维重建管线进行了基准评测，验证了数据集可用性。<br>
◆ 数据与补充材料已公开，为洞穴环境下的多模态感知与导航研究提供了标准化评测平台。</details></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.14996">HP2-SLAM: Adaptive Hybrid ICP for Robust and Efficient LiDAR SLAM</a><details><summary>摘要</summary>HP2-SLAM是一个面向LiDAR SLAM的极简而鲁棒的框架,旨在同时解决稳健性、精度和效率难以兼顾的核心难题。它针对传统几何方法在平面或重复场景中因标准ICP局限而性能下降的问题,提出了邻域大小自适应的混合ICP策略。<br>
◆ 提出平面感知的自适应阈值机制,根据局部几何结构和密度动态分类对应关系,实现在点对面和点对点残差之间的原则性平衡。<br>
◆ 无需特征工程、学习模块或数据集特定调参,即可在结构化与退化环境中保持稳定的位姿对齐。<br>
◆ 集成子图管理、回环检测和位姿图优化构成完整SLAM流水线,在公开数据集上一致超越强几何基线,同时在普通硬件上保持实时性能,证明精心设计的几何自适应策略能够兼顾泛化性、简洁性与效率。</details></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10623">When Your State Estimator Has Lost The Plot: Detecting Estimator Failures Via Spectral Analysis</a><details><summary>摘要</summary>论文针对状态估计器在未建模扰动下失效却缺乏有效自省检测的问题，提出一种与传感器无关的自省方法，通过分析近期速度估计的频域功率分布来评估估计器健康状态。<br>
◆ 方法不依赖特定传感器模态，仅对估计器输出的速度信号做频域分析，计算信号功率、频谱带宽和熵等指标。<br>
◆ 在室外飞行数据上验证，涵盖视觉惯性、激光惯性、雷达惯性三种本质不同的里程计框架。<br>
◆ 实验发现健康与退化估计之间在频谱功率上存在一致差异，可检测出51%至58%的标注失效，精确率为60%至84%。<br>
◆ 结果表明简单的频域分析即可作为轻量级自省工具，补充现有鲁棒性技术，适用于真实机器人部署。<br>
◆ 该工作为状态估计器失效检测开辟了频域分析这一有前景的新方向。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.05647">KILVO: Kinematic-Inertial-LiDAR-Visual Odometry with Robust Multimodal Adaptation for Humanoid Robots</a><details><summary>摘要</summary>本文提出KILVO，一种面向人形机器人的运动学-惯性-激光-视觉里程计系统。该方法将关节编码器、IMU、LiDAR和相机在异步-顺序混合误差状态迭代卡尔曼滤波(ESIKF)框架下进行紧耦合融合，其中惯性数据用于预测，腿部运动学信息以高频率异步处理以提供本体感受约束，而LiDAR和视觉则按顺序进行外感受更新。<br>
◆提出首个面向人形机器人的四模态紧耦合里程计算法，统一融合关节编码器、IMU、LiDAR与相机，适配平台特性。<br>
◆设计异步-顺序混合ESIKF架构，惯性高频预测、腿部运动学异步处理、LiDAR与视觉顺序外感受更新，兼顾效率与精度。<br>
◆具备多模态自适应能力，可针对单一或多传感器退化与失效进行鲁棒切换，无需额外硬件。<br>
◆开发紧凑的接触估计模块，与状态估计共享信息，无需额外传感器即可辅助里程计精度提升。<br>
在公开数据集与多平台、多步态的真实场景实验中，KILVO在精度、效率和输出频率方面均优于现有融合方法。</details></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2507.04004">Gaussian-LIC2: LiDAR-Inertial-Camera Gaussian Splatting SLAM</a> · <a href="https://xingxingzuo.github.io/gaussian_lic2">代码</a><details><summary>摘要</summary>本文提出首个面向真实感渲染的LiDAR-惯性-相机高斯泼溅SLAM系统，在连续时间轨迹优化框架内实现鲁棒位姿估计与增量式3D高斯地图构建，同时兼顾视觉质量、几何精度与实时性能。<br>
◆ 利用轻量级零样本深度模型融合RGB外观线索与稀疏LiDAR测量，生成稠密深度图，解决LiDAR未覆盖区域的欠重建问题，实现可靠的高斯初始化。<br>
◆ 采用稀疏但精确的LiDAR深度监督高斯地图优化，并设计CUDA加速策略提升优化效率。<br>
◆ 将高斯地图的光度约束紧耦合进连续时间因子图优化，显著提升LiDAR退化场景下的位姿估计鲁棒性。<br>
◆ 支持RGB图像与深度图的实时高质量新视角渲染，并扩展出视频帧插值和快速3D网格提取等下游应用。<br>
◆ 构建了包含真值位姿、深度图和外推轨迹的专用LiDAR-惯性-相机数据集，用于严格的非序列新视角合成评估，数据集与代码将公开。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-07">2026-07 · 10 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 10 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2609.20321">Implementation of Tightly-Coupled SLAM Fusion of GPS, IMU, and LiDAR for Autonomous Vehicles</a><p>本文针对自动驾驶中单一传感器易失效的问题，提出一种紧耦合的GPS、IMU与LiDAR融合SLAM架构，以实现连续可靠的空间感知。<br>
◆ 采用分阶段开发方法，先建立2D基线验证硬件同步与坐标变换，再升级为基于FAST-LIO2的完整3D架构。<br>
◆ 使用迭代误差状态卡尔曼滤波器（IESKF）融合密集3D激光点与连续惯性数据，消除高速运动模糊。<br>
◆ 引入基于GTSAM的位姿图优化后端，执行多模态闭环检测以消除长期漂移。<br>
◆ 在仿真环境与实车部署中评估，结果表明紧耦合3D融合能有效克服各传感器盲区，生成高细节点云。<br>
◆ 为下游自动驾驶规划器提供所需的高精地图基础。</p></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22145">Flight-Ready LiDAR-Inertial Odometry for Embedded Drone Platforms</a><p>论文针对开源LIO系统重评测精度、轻飞控实时性问题，以代表性紧耦合IESKF实现为对象识别五项架构缺陷并做对应改造。<br>
◆ 识别五类缺陷：里程计输出绑定10 Hz雷达频率而非200 Hz IMU频率、缺少速度输出、执行瓶颈阻塞IMU处理、互斥锁竞争、同步竞态。<br>
◆ 提出IMU频率前向传播、机体坐标系速度直接发布、基于SLERP的平滑、双执行器隔离和显式同步保护等修改。<br>
◆ 里程计输出从约10 Hz提升至稳定200 Hz，每个IMU采样均提供完整Twist状态，并在雷达短暂丢失时保持连续性。<br>
◆ 在Livox Mid-360与Pixhawk 4 Mini自主无人机上以动捕真值验证，因底层估计器IESKF与ikd-Tree未改动，改进可直接用于FAST-LIO2衍生实现。</p></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.21986">Mag4D-SLAM Dataset: A Repeated-Traversal Multi-Modal 4D Geomagnetic Dataset for Localization and Mapping</a><p>Mag4D-SLAM是首个面向户外场景的大规模地磁SLAM数据集,填补了现有地磁数据集局限于小规模室内环境、缺乏多模态同步与高精度位姿真值的空白。该数据集包含14条序列、总里程超过18公里,同步采集了LiDAR、相机、IMU、三轴磁力计和GNSS数据,并提供SE(3)精度的6自由度真值位姿。论文通过在校园结构化路径上开展昼夜配对、正反向重复采集的实验设计,系统分析了地磁场的可重复性、无漂移全局航向估计能力以及位置区分性的磁特征三个核心性质。数据集旨在支持偏航漂移抑制、磁回环检测以及长期定位等研究方向,并探索地磁感知如何作为视觉与LiDAR的互补或退化环境下的替代线索。<br>
◆ 提出首个大规模户外地磁SLAM数据集Mag4D-SLAM,同步集成LiDAR、相机、IMU、磁力计和GNSS五种传感器并提供SE(3)真值。<br>
◆ 引入昼夜配对、正反向重复采集的实验协议,使地磁信号的时间稳定性与方向不变性可被定量评估。<br>
◆ 通过重复遍历实验验证地磁场的跨会话可重复性、无漂移全局航向估计及位置判别性磁签名三大特性。<br>
◆ 公开数据集以推动偏航漂移抑制、磁回环检测及GN拒止下长期定位等开放问题研究。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17699">SLAM in Low-Light Environments: Project Report</a><p>本文系统评估了RGB相机在低光照环境下进行SLAM的极限性能。研究团队选取了六种代表性SLAM系统,涵盖特征点法、直接法、滤波法与学习方法,在LaMARia五个不同难度与光照条件序列上进行基准测试,并结合绝对位姿误差、相对位姿误差和控制点召回率进行多维评估。<br>
◆首次对跨范式的六种主流SLAM系统在统一低光照基准下进行系统性对比,填补了现有研究在低光RGB-SLAM性能边界上的认知空白。<br>
◆揭示了惯性融合与全局优化是低光环境下稳定跟踪的两个必要条件,只有同时具备二者的Kimera-VIO才能完整跟踪所有序列。<br>
◆明确指出现有方法的不足之处:经典单目流程(ORB-SLAM3、DSO)与滤波法(OpenVINS)在低光下普遍失败或发散,即便能跟踪的DPVO和DPV-SLAM也产生约100米的绝对误差。<br>
◆为未来低光SLAM研究指明方向,即发展低光专用的学习前端或重新引入多模态互补传感,具有重要的实践指导意义。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13405">WNOJ-LIO: A White-Noise-on-Jerk Motion-Prior EKF for High-Dynamic LiDAR-IMU Fusion</a> · <a href="https://github.com/LvJohny/wnoj-ekf-lio.git">代码</a><p>WNOJ-LIO提出了一种基于白噪声加加速度(WNOJ)运动先验的扩展卡尔曼滤波框架,专门应对高动态驾驶中LiDAR-IMU融合面临的扫描内运动畸变与振动噪声耦合两大挑战。该方法在R^3×SO(3)上构建解耦的WNOJ先验用于状态预测,并将IMU重新定位为高频测量源而非状态传播驱动,利用后验状态历史完成点云去畸变与点面配准更新。仿真与实车实验表明,该方法在加速度、角速度去噪及定位精度上均优于FAST-LIO基线。<br>
◆ 提出解耦的WNOJ运动先验,实现封闭形式协方差传播,弥合了批处理高斯过程轨迹先验与递归滤波之间的理论差距。<br>
◆ 重新定义IMU为高频测量源而非状态传播驱动,从机制上阻断惯性噪声向去畸变点云和扫描配准结果的传播路径。<br>
◆ 在53至208 km/h的真实赛车数据上系统验证,覆盖宽幅振动场景,综合评估了加速度、角速度、速度、姿态与位置等关键状态量的估计性能。</p></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12265">DiffRadar: Differentiable Physics-Aware Radar SLAM with Gaussian Fields</a><p>DiffRadar提出了一种基于可微物理感知高斯场的实时雷达SLAM系统，旨在解决传统雷达扫描匹配中离散化破坏几何连续性、导致位姿估计不稳定的问题。该方法将场景表示为各向异性高斯基元，通过可微雷达前向模型在距离-方位和多普勒-方位空间渲染观测，从而可直接从雷达信号联合优化机器人位姿与场景结构。<br>
◆ 将雷达观测建模为可微物理感知高斯场，替代传统离散扫描匹配，保持几何连续性<br>
◆ 采用各向异性高斯基元，通过可微前向模型在距离-方位和多普勒-方位空间渲染雷达信号<br>
◆ 实现从雷达信号直接联合优化机器人位姿与场景结构，突破传统几何配准的局限<br>
◆ 在商用FMCW雷达硬件上实现70 FPS实时运行<br>
实验在Radarize基准及针对走廊退化、运动模式切换、动态杂波、长时回环等失效模式的压力测试套件上进行，结果显示轨迹误差显著降低，地图一致性提升超过一倍，尤其在特征稀疏的走廊场景下优势明显。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09947">A Numerically-Robust ROS 2 Port of iG-LIO: Diagnosing and Fixing Toolchain-Induced Failures in Incremental GICP LiDAR-Inertial Odometry</a> · <a href="https://github.com/Forestry-Robotics-UC/ig_lio/tree/ros2-jazzy">代码</a><p>论文解决了iG-LIO从ROS 1移植到ROS 2 Jazzy后出现的数值发散问题，通过保持估计数学不变、逐项诊断工具链差异并修复实现缺陷来完成稳健移植。<br>
◆ 定位到两类非算法根因：QoS不匹配导致IMU样本被静默丢弃与乱序，以及oneTBB与Eigen组合下并行归约累加器未初始化引发NaN。<br>
◆ 修复Ouster点字段解析以保证新版本点云去畸变正确，并新增Velodyne Velarray M1600支持。<br>
◆ 提供编译期开关控制的Livox CustomMsg路径和无驱动依赖的标准PointCloud2路径（如Mid-360），并通过YAML暴露运行时配置。<br>
◆ 在Ouster OS0 Rev7、OS1 Rev7和Livox MID-360上完成验证，开源代码已发布。<br>
◆ 贡献定位为可引用的移植参考而非对原算法的新主张。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04879">WinTA-GIL: Windowed Trajectory Alignment for GNSS-IMU-LiDAR Heading Refinement in Intermittent Signal Environments</a><p>针对多源融合定位中航向估计因缺乏重力约束和弱可观测性而易受累积漂移与观测噪声影响的问题，本文提出WinTA-GIL框架，通过时间窗口优化策略融合GNSS、IMU与LiDAR信息实现航向动态精化。<br>
◆ 突破传统方法仅限于启动阶段单次初始对准的局限，利用LiDAR惯性里程计的高精度局部轨迹与滤波后的GNSS观测进行配准，将航向估计转化为可重复的轨迹一致性优化问题。<br>
◆ 引入基于状态判别的自适应重估计机制，在必要时触发航向校正，有效抑制复杂环境下累积的惯性漂移。<br>
◆ 在开源和自采数据集上的大量实验表明，WinTA-GIL在估计精度和系统鲁棒性上均显著优于现有先进方法。</p></td></tr>
<tr><td>2026.07.05</td><td><a href="https://arxiv.org/pdf/2607.04127">Real-Time LiDAR Gaussian Splatting SLAM</a><p>本文提出了一种基于激光雷达的实时高斯泼溅SLAM框架，通过紧耦合快速G-ICP配准与球面光栅化稠密建图，实现大规模场景下的实时三维重建。该方法利用激光雷达的几何特性而非外观信息，复用跟踪阶段估计的局部协方差来初始化具有距离感知尺度的高斯，并推导表面法向量以支持几何感知的地图优化。<br>
◆ 提出跟踪-建图紧耦合的LiDAR高斯泼溅SLAM框架，结合G-ICP配准与球面光栅化建图，纯在线运行且速度超过20 FPS。<br>
◆ 复用跟踪估计的局部协方差初始化高斯，采用距离感知尺度并推导法向量，实现几何感知的地图优化。<br>
◆ 引入协方差衍生的几何分数度量局部复杂度，在平面区域进行剪枝、在结构丰富区域选择性加密。<br>
◆ 构建高斯与LiDAR置信度反馈机制，将优化后的地图信息回传以增强跟踪的鲁棒性。<br>
该方法在Newer College数据集上取得86.78%的F-score，验证了其在精度、稳定性与可扩展性方面的优势。</p></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2604.14421">BIEVR-LIO: Robust LiDAR-Inertial Odometry through Bump-Image-Enhanced Voxel Maps</a><p>本文针对稀疏几何环境下激光雷达惯性里程计精度下降甚至发散的问题，提出BIEVR-LIO，通过体素化有向高度图像表征表面并挖掘细微几何变化来提升鲁棒性。<br>
◆ 提出高分辨率地图表示，将表面存储为逐体素有向高度图像，可直接用于配准而无需计算中间几何基元，同时支持高效地图更新。<br>
◆ 提出地图引导的点采样策略，将配准聚焦于几何信息丰富的区域，在信息匮乏环境中提升鲁棒性并降低计算开销。<br>
◆ 在多种传感器、平台和环境下的实验表明，该方法在约束良好场景达到最先进性能，在基线方法发散的挑战性场景中取得显著改进。<br>
◆ 验证了所捕获的细粒度几何可用于机器人运动所需的高程建图等下游任务。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2609.20321">Implementation of Tightly-Coupled SLAM Fusion of GPS, IMU, and LiDAR for Autonomous Vehicles</a><details><summary>摘要</summary>本文针对自动驾驶中单一传感器易失效的问题，提出一种紧耦合的GPS、IMU与LiDAR融合SLAM架构，以实现连续可靠的空间感知。<br>
◆ 采用分阶段开发方法，先建立2D基线验证硬件同步与坐标变换，再升级为基于FAST-LIO2的完整3D架构。<br>
◆ 使用迭代误差状态卡尔曼滤波器（IESKF）融合密集3D激光点与连续惯性数据，消除高速运动模糊。<br>
◆ 引入基于GTSAM的位姿图优化后端，执行多模态闭环检测以消除长期漂移。<br>
◆ 在仿真环境与实车部署中评估，结果表明紧耦合3D融合能有效克服各传感器盲区，生成高细节点云。<br>
◆ 为下游自动驾驶规划器提供所需的高精地图基础。</details></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22145">Flight-Ready LiDAR-Inertial Odometry for Embedded Drone Platforms</a><details><summary>摘要</summary>论文针对开源LIO系统重评测精度、轻飞控实时性问题，以代表性紧耦合IESKF实现为对象识别五项架构缺陷并做对应改造。<br>
◆ 识别五类缺陷：里程计输出绑定10 Hz雷达频率而非200 Hz IMU频率、缺少速度输出、执行瓶颈阻塞IMU处理、互斥锁竞争、同步竞态。<br>
◆ 提出IMU频率前向传播、机体坐标系速度直接发布、基于SLERP的平滑、双执行器隔离和显式同步保护等修改。<br>
◆ 里程计输出从约10 Hz提升至稳定200 Hz，每个IMU采样均提供完整Twist状态，并在雷达短暂丢失时保持连续性。<br>
◆ 在Livox Mid-360与Pixhawk 4 Mini自主无人机上以动捕真值验证，因底层估计器IESKF与ikd-Tree未改动，改进可直接用于FAST-LIO2衍生实现。</details></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.21986">Mag4D-SLAM Dataset: A Repeated-Traversal Multi-Modal 4D Geomagnetic Dataset for Localization and Mapping</a><details><summary>摘要</summary>Mag4D-SLAM是首个面向户外场景的大规模地磁SLAM数据集,填补了现有地磁数据集局限于小规模室内环境、缺乏多模态同步与高精度位姿真值的空白。该数据集包含14条序列、总里程超过18公里,同步采集了LiDAR、相机、IMU、三轴磁力计和GNSS数据,并提供SE(3)精度的6自由度真值位姿。论文通过在校园结构化路径上开展昼夜配对、正反向重复采集的实验设计,系统分析了地磁场的可重复性、无漂移全局航向估计能力以及位置区分性的磁特征三个核心性质。数据集旨在支持偏航漂移抑制、磁回环检测以及长期定位等研究方向,并探索地磁感知如何作为视觉与LiDAR的互补或退化环境下的替代线索。<br>
◆ 提出首个大规模户外地磁SLAM数据集Mag4D-SLAM,同步集成LiDAR、相机、IMU、磁力计和GNSS五种传感器并提供SE(3)真值。<br>
◆ 引入昼夜配对、正反向重复采集的实验协议,使地磁信号的时间稳定性与方向不变性可被定量评估。<br>
◆ 通过重复遍历实验验证地磁场的跨会话可重复性、无漂移全局航向估计及位置判别性磁签名三大特性。<br>
◆ 公开数据集以推动偏航漂移抑制、磁回环检测及GN拒止下长期定位等开放问题研究。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17699">SLAM in Low-Light Environments: Project Report</a><details><summary>摘要</summary>本文系统评估了RGB相机在低光照环境下进行SLAM的极限性能。研究团队选取了六种代表性SLAM系统,涵盖特征点法、直接法、滤波法与学习方法,在LaMARia五个不同难度与光照条件序列上进行基准测试,并结合绝对位姿误差、相对位姿误差和控制点召回率进行多维评估。<br>
◆首次对跨范式的六种主流SLAM系统在统一低光照基准下进行系统性对比,填补了现有研究在低光RGB-SLAM性能边界上的认知空白。<br>
◆揭示了惯性融合与全局优化是低光环境下稳定跟踪的两个必要条件,只有同时具备二者的Kimera-VIO才能完整跟踪所有序列。<br>
◆明确指出现有方法的不足之处:经典单目流程(ORB-SLAM3、DSO)与滤波法(OpenVINS)在低光下普遍失败或发散,即便能跟踪的DPVO和DPV-SLAM也产生约100米的绝对误差。<br>
◆为未来低光SLAM研究指明方向,即发展低光专用的学习前端或重新引入多模态互补传感,具有重要的实践指导意义。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13405">WNOJ-LIO: A White-Noise-on-Jerk Motion-Prior EKF for High-Dynamic LiDAR-IMU Fusion</a> · <a href="https://github.com/LvJohny/wnoj-ekf-lio.git">代码</a><details><summary>摘要</summary>WNOJ-LIO提出了一种基于白噪声加加速度(WNOJ)运动先验的扩展卡尔曼滤波框架,专门应对高动态驾驶中LiDAR-IMU融合面临的扫描内运动畸变与振动噪声耦合两大挑战。该方法在R^3×SO(3)上构建解耦的WNOJ先验用于状态预测,并将IMU重新定位为高频测量源而非状态传播驱动,利用后验状态历史完成点云去畸变与点面配准更新。仿真与实车实验表明,该方法在加速度、角速度去噪及定位精度上均优于FAST-LIO基线。<br>
◆ 提出解耦的WNOJ运动先验,实现封闭形式协方差传播,弥合了批处理高斯过程轨迹先验与递归滤波之间的理论差距。<br>
◆ 重新定义IMU为高频测量源而非状态传播驱动,从机制上阻断惯性噪声向去畸变点云和扫描配准结果的传播路径。<br>
◆ 在53至208 km/h的真实赛车数据上系统验证,覆盖宽幅振动场景,综合评估了加速度、角速度、速度、姿态与位置等关键状态量的估计性能。</details></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12265">DiffRadar: Differentiable Physics-Aware Radar SLAM with Gaussian Fields</a><details><summary>摘要</summary>DiffRadar提出了一种基于可微物理感知高斯场的实时雷达SLAM系统，旨在解决传统雷达扫描匹配中离散化破坏几何连续性、导致位姿估计不稳定的问题。该方法将场景表示为各向异性高斯基元，通过可微雷达前向模型在距离-方位和多普勒-方位空间渲染观测，从而可直接从雷达信号联合优化机器人位姿与场景结构。<br>
◆ 将雷达观测建模为可微物理感知高斯场，替代传统离散扫描匹配，保持几何连续性<br>
◆ 采用各向异性高斯基元，通过可微前向模型在距离-方位和多普勒-方位空间渲染雷达信号<br>
◆ 实现从雷达信号直接联合优化机器人位姿与场景结构，突破传统几何配准的局限<br>
◆ 在商用FMCW雷达硬件上实现70 FPS实时运行<br>
实验在Radarize基准及针对走廊退化、运动模式切换、动态杂波、长时回环等失效模式的压力测试套件上进行，结果显示轨迹误差显著降低，地图一致性提升超过一倍，尤其在特征稀疏的走廊场景下优势明显。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09947">A Numerically-Robust ROS 2 Port of iG-LIO: Diagnosing and Fixing Toolchain-Induced Failures in Incremental GICP LiDAR-Inertial Odometry</a> · <a href="https://github.com/Forestry-Robotics-UC/ig_lio/tree/ros2-jazzy">代码</a><details><summary>摘要</summary>论文解决了iG-LIO从ROS 1移植到ROS 2 Jazzy后出现的数值发散问题，通过保持估计数学不变、逐项诊断工具链差异并修复实现缺陷来完成稳健移植。<br>
◆ 定位到两类非算法根因：QoS不匹配导致IMU样本被静默丢弃与乱序，以及oneTBB与Eigen组合下并行归约累加器未初始化引发NaN。<br>
◆ 修复Ouster点字段解析以保证新版本点云去畸变正确，并新增Velodyne Velarray M1600支持。<br>
◆ 提供编译期开关控制的Livox CustomMsg路径和无驱动依赖的标准PointCloud2路径（如Mid-360），并通过YAML暴露运行时配置。<br>
◆ 在Ouster OS0 Rev7、OS1 Rev7和Livox MID-360上完成验证，开源代码已发布。<br>
◆ 贡献定位为可引用的移植参考而非对原算法的新主张。</details></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04879">WinTA-GIL: Windowed Trajectory Alignment for GNSS-IMU-LiDAR Heading Refinement in Intermittent Signal Environments</a><details><summary>摘要</summary>针对多源融合定位中航向估计因缺乏重力约束和弱可观测性而易受累积漂移与观测噪声影响的问题，本文提出WinTA-GIL框架，通过时间窗口优化策略融合GNSS、IMU与LiDAR信息实现航向动态精化。<br>
◆ 突破传统方法仅限于启动阶段单次初始对准的局限，利用LiDAR惯性里程计的高精度局部轨迹与滤波后的GNSS观测进行配准，将航向估计转化为可重复的轨迹一致性优化问题。<br>
◆ 引入基于状态判别的自适应重估计机制，在必要时触发航向校正，有效抑制复杂环境下累积的惯性漂移。<br>
◆ 在开源和自采数据集上的大量实验表明，WinTA-GIL在估计精度和系统鲁棒性上均显著优于现有先进方法。</details></td></tr>
<tr><td>2026.07.05</td><td><a href="https://arxiv.org/pdf/2607.04127">Real-Time LiDAR Gaussian Splatting SLAM</a><details><summary>摘要</summary>本文提出了一种基于激光雷达的实时高斯泼溅SLAM框架，通过紧耦合快速G-ICP配准与球面光栅化稠密建图，实现大规模场景下的实时三维重建。该方法利用激光雷达的几何特性而非外观信息，复用跟踪阶段估计的局部协方差来初始化具有距离感知尺度的高斯，并推导表面法向量以支持几何感知的地图优化。<br>
◆ 提出跟踪-建图紧耦合的LiDAR高斯泼溅SLAM框架，结合G-ICP配准与球面光栅化建图，纯在线运行且速度超过20 FPS。<br>
◆ 复用跟踪估计的局部协方差初始化高斯，采用距离感知尺度并推导法向量，实现几何感知的地图优化。<br>
◆ 引入协方差衍生的几何分数度量局部复杂度，在平面区域进行剪枝、在结构丰富区域选择性加密。<br>
◆ 构建高斯与LiDAR置信度反馈机制，将优化后的地图信息回传以增强跟踪的鲁棒性。<br>
该方法在Newer College数据集上取得86.78%的F-score，验证了其在精度、稳定性与可扩展性方面的优势。</details></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2604.14421">BIEVR-LIO: Robust LiDAR-Inertial Odometry through Bump-Image-Enhanced Voxel Maps</a><details><summary>摘要</summary>本文针对稀疏几何环境下激光雷达惯性里程计精度下降甚至发散的问题，提出BIEVR-LIO，通过体素化有向高度图像表征表面并挖掘细微几何变化来提升鲁棒性。<br>
◆ 提出高分辨率地图表示，将表面存储为逐体素有向高度图像，可直接用于配准而无需计算中间几何基元，同时支持高效地图更新。<br>
◆ 提出地图引导的点采样策略，将配准聚焦于几何信息丰富的区域，在信息匮乏环境中提升鲁棒性并降低计算开销。<br>
◆ 在多种传感器、平台和环境下的实验表明，该方法在约束良好场景达到最先进性能，在基线方法发散的挑战性场景中取得显著改进。<br>
◆ 验证了所捕获的细粒度几何可用于机器人运动所需的高程建图等下游任务。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 18 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 18 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2602.17393">Contact-Anchored Proprioceptive Odometry for Legged and Wheel-Legged Robots</a><p>本文针对无相机和激光雷达的足式机器人里程计易受IMU漂移与关节速度噪声影响的问题，提出仅用IMU和电机测量的纯本体感知状态估计方法，统一适用于四足与轮足机器人。<br>
◆ 核心思想是将每个可靠接触视为运动学锚点，基于关节力矩估计足端力旋量来选取支撑接触，并用落脚记录提供间歇性世界坐标系约束以抑制长期漂移。<br>
◆ 为避免长距离行进中的高度漂移，引入轻量级高度聚类与时间衰减校正，将新记录的落脚高度吸附到已观测支撑平面。<br>
◆ 针对轮足平台，将接触记录按有效车轮滚动位移传播，并加入小腿运动补偿与坡度感知滚动方向。<br>
◆ 为缓解编码器量化导致的足端速度观测噪声，保留基于逆运动学的容积卡尔曼滤波作为可选速度增强模块。<br>
◆ 通过多接触几何一致性生成软航向先验来抑制偏航漂移，而非硬重置姿态，并在四个四足平台上完成实验评估。</p></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29259">PL-LIT: A LiDAR-Inertial-Thermal SLAM Using Point-Line Features and Thermographic Mapping</a><p>◆ 提出PL-LIT通用LiDAR-惯性-热成像SLAM框架，可同时适配可见光与热红外相机，提升恶劣光照、雾等条件下的定位鲁棒性。<br>
◆ 通过在线光度标定缓解热相机AGC和低对比度带来的亮度不一致问题。<br>
◆ 引入深度网络提取点线特征，使热图像跟踪更稳定、可重复。<br>
◆ 在ESIKF中构建紧耦合LiDAR-惯性-热成像状态估计，并设计可靠的线特征几何约束。<br>
◆ 构建概率热强度体素地图，支持实时热异常检测与安全巡检。<br>
◆ 实验证明其在可见光环境具备通用性，在长距离热红外数据集上达到先进性能。</p></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.28951">Cross-Session 3D LiDAR and Camera Fusion for Robust Localization of Unmanned Aerial Vehicles in GPS-Denied Environments</a><p>本文针对GPS拒止环境下无人机定位难题，提出Cross-Fusion方法，融合3D LiDAR与单目相机实现实时定位。<br>
◆ 核心创新是跨会话融合策略，整合多个代理在常规基线勘测中采集的视觉与几何信息，提升定位一致性和地图完整性。<br>
◆ 系统采用LiDAR里程计进行运动跟踪，并通过单个RGB相机的图像特征匹配来纠正漂移、提高精度。<br>
◆ 与视觉惯性系统不同，该方法保持简单传感器配置，避免了立体相机或全局快门配置的复杂性。<br>
◆ 实验结果表明，Cross-Fusion的定位精度可与GPS方法相当，并在特征稀疏的挑战性环境中可靠运行。</p></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2511.13216">GaRLILEO: Gravity-aligned Radar-Leg-Inertial Enhanced Odometry</a> · <a href="https://garlileo.github.io/GaRLILEO">代码</a><p>针对足式机器人传统里程计在楼梯、斜坡等复杂地形中因接触冲击和俯仰横滚估计不准导致垂直漂移，且现有视觉/激光方法在稀疏或重复场景易退化的问题，本文提出GaRLILEO——一种重力对齐的连续时间雷达-腿部-惯性里程计框架。<br>
◆ 利用SoC雷达多普勒与腿部运动学信息构建连续时间自速度样条，将速度与IMU解耦，实现无缝传感器融合并抑制里程计畸变。<br>
◆ 提出新颖的软S2约束重力因子，在不依赖激光雷达或相机的情况下可靠估计重力向量，提升垂直位姿精度。<br>
◆ 在自采集的多样室内外真实数据集上评估，在楼梯和斜坡的垂直里程计估计中达到当前最优精度。<br>
◆ 开源数据集与算法以促进足式机器人里程计与SLAM研究。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27811">LXD-SLAM: LiDAR+X Dense SLAM with $\sum_{i=0}^{5}C_5^i$ Configurable Sensor Combinations</a> · <a href="https://github.com/peterWon/LXD-SLAM">代码</a><p>◆ LXD-SLAM提出以3D LiDAR为核心的高度模块化密集SLAM框架，可即插即用融合相机、IMU、轮速计和GNSS，支持最多32种传感器组合。<br>
◆ 方法采用统一的迭代误差状态卡尔曼滤波，并通过自适应分层预测融合不同传感器观测，提升数学一致性与鲁棒性。<br>
◆ 在更新阶段同时最小化点到网格距离和视觉重投影误差，实现几何与视觉信息的紧耦合优化。<br>
◆ 论文用连续多层高斯过程子网格建模环境，支持高效射线到网格深度恢复，并生成高质量实时密集网格。<br>
◆ 为保证全局一致性，提出基于GP子网格的ESC描述子和双向PnP优化，在混合位姿图中实现稳健多模态回环检测。<br>
◆ 实验表明，LXD-SLAM在多种配置下达到或超过专用里程计方法，并能在真实场景中输出全局一致的高保真地图。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2603.06205">KISS-IMU: Self-supervised Inertial Odometry with Motion-balanced Learning and Uncertainty-aware Inference</a> · <a href="https://sparolab.github.io/research/kiss_imu">代码</a><p>本文针对惯性里程计深度网络训练严重依赖真值数据、难以扩展和泛化的问题，提出自监督框架KISS-IMU，利用简单的LiDAR ICP配准与位姿图优化作为监督信号，无需真值标注。<br>
◆ 提出以轻量LiDAR监督替代真值监督的自监督范式，仅训练IMU网络，不引入额外可学习模块或多模态联合学习，降低对标注数据的依赖。<br>
◆ 设计运动感知的平衡训练策略（motion-aware balanced training），通过平衡不同运动模式的样本分布提升IMU网络在多样运动下的稳定性。<br>
◆ 提出不确定性驱动的自适应加权推理机制（uncertainty-aware adaptive weighting），在推理阶段动态调整权重以增强鲁棒性。<br>
◆ 在多种真实平台（包括四足机器人）和多样运动模式场景下开展实验，验证框架在无真值监督条件下的鲁棒性与泛化能力。</p></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.27509">Structured-Li-GS: Structured 3D Gaussians Splatting with LiDAR Incorporation and Spatial Constraints</a><p>◆提出Structured-Li-GS，一个融合LiDAR-惯性-视觉SLAM的轻量级3D Gaussian Splatting框架，实现尺度准确的高质量三维重建。<br>
◆利用精确、稠密、带颜色的点云进行训练，并用子采样点云锚定Gaussian primitives，从源头减少所需高斯数量。<br>
◆根据局部表面几何初始化高斯椭球参数，使模型更符合真实结构并提升重建效率。<br>
◆设计包含光度、平坦化、偏移、深度和法线约束的综合损失，在无需Gaussian densification的情况下保持高保真重建。<br>
◆构建硬件同步的LiDAR-相机手持扫描设备，并在公开与自建真实数据集上验证其优于现有方法且模型规模更小。</p></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.25393">Large-Scale Tunnel Air-Ground Collaboration With FLISP: Fast LiDAR-IMU Synchronized Path Planner</a> · <a href="https://github.com/ArchibaldGuo/FLISP.git">代码</a><p>◆ FLISP提出一种面向水电隧道巡检的无地图UGV-UAV协同路径规划框架，避免了传统建图、栅格化和采样规划带来的计算开销与不稳定性。<br>
◆ 其核心创新是用车载单套LiDAR-IMU同时驱动地面车和无人机的同步路径生成，降低系统复杂度并减少状态估计漂移影响。<br>
◆ 针对不同平台，FLISP为UGV设计增强萤火虫算法实现避障，为UAV设计动态迭代优化器生成可飞行轨迹。<br>
◆ 论文还提出分层轨迹细化策略，在不依赖全局地图的情况下保证运动学可行性与协同一致性。<br>
◆ 在1.2 km真实运行隧道中，FLISP实现100%成功率和约7 ms延迟，相比栅格法快7倍、相比采样法快约三个数量级，展示了在退化线性基础设施巡检中的可扩展性。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.26010">FAR-LIO: Enabling High-Speed Autonomy through Fast, Accurate, and Robust LiDAR-Inertial Odometry</a> · <a href="https://github.com/TUMFTM/FAR-LIO">代码</a><p>FAR-LIO针对高速自动驾驶赛车在动态运动与传感器噪声下里程计延迟高、鲁棒性不足的问题，提出一种CUDA加速的激光雷达惯性里程计框架。<br>
◆ 提出基于CUDA的体素哈希表，实现并行化最近邻搜索与高效地图更新。<br>
◆ 采用稀疏感知的广义迭代最近点算法，结合自适应阈值与自适应密度体素哈希表，在保持精度的同时降低延迟。<br>
◆ 以扩展卡尔曼滤波为后端，通过上采样与延迟补偿策略融合激光雷达里程计与高频IMU数据，输出平滑鲁棒的位姿估计。<br>
◆ 在四种传感器配置、公开数据集及两辆最高时速250公里的自动驾驶赛车上验证，位置误差平均降低6.9%，运行时间降低38.4%。<br>
◆ 单一参数集即可适用多种场景，体现计算效率与广泛适用性，代码已开源。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.22051">GeoFlow-SLAM++: A Robust Multi-Camera Visual-Inertial SLAM System with Relocalization</a><p>◆提出GeoFlow-SLAM++，将原GeoFlow-SLAM从单RGB-D扩展为标定多相机视觉惯性SLAM，并采用统一的以机体为中心的紧耦合状态表示。<br>
◆系统在同一多相机框架下支持可互换的ORB前端与基于SuperPoint/LightGlue的神经网络特征前端，增强了外观变化场景下的鲁棒性。<br>
◆统一整合跟踪、建图与重定位，结合多相机重投影约束、IMU预积分、跨视角地点识别和光流/NN特征双流跟踪。<br>
◆引入可选的跨视角一致伪深度约束，使仅RGB输入也能获得额外几何信息辅助定位。<br>
◆在EuRoC、OpenLORIS、TUM、Hilti及自采多相机数据集上的实验表明，该方法在鲁棒性、定位精度和跨会话重定位方面均具有竞争力，手持数据上达到接近LiDAR的表现。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.19190">FAST-LIVGO: A Degeneracy-Robust LiDAR-Inertial-Visual-GNSS Fusion Odometry</a><p>◆ FAST-LIVGO提出一种基于误差状态迭代卡尔曼滤波的紧耦合LiDAR-惯性-视觉-GNSS融合里程计，面向长距离、大尺度和动态环境中的稳健定位建图。<br>
◆ 其在线时空对齐模块引入动态时间规整，提升多传感器在高速和强动态条件下的同步与融合可靠性。<br>
◆ 方法设计了基于多普勒频移和固定锚点时间差分载波相位的GNSS观测模型，在不增广历史状态的情况下提供毫米级相对约束。<br>
◆ 针对几何退化或纹理缺失场景，提出退化感知的双模式外点剔除策略，可在LIVO先验引导和GNSS辅助恢复之间自适应切换。<br>
◆ 在M3DGR和20 m/s固定翼无人机数据集上的实验表明，该系统显著降低累计漂移和地图重影，精度与鲁棒性优于现有方法。</p></td></tr>
<tr><td>2026.06.19</td><td><a href="https://arxiv.org/pdf/2606.21223">Ultra-Fusion: A Resilient Tightly-Coupled Multi-Sensor Fusion SLAM Framework under Sensor Degradation and Spatiotemporal Perturbation for Intelligent Transportation Systems</a><p>◆提出Ultra-Fusion，一个面向智能交通场景的紧耦合多传感器SLAM框架，旨在应对光照差、LiDAR退化、轮滑、GNSS中断等传感器失效问题。<br>
◆设计统一滑动窗口估计器，将异步传感器数据按时间戳排序并转化为可选因子，统一支持WIO、VIO、LIO、LVIO及轮速/GNSS增强。<br>
◆引入可观测性感知初始化机制，可根据场景条件自适应选择更可靠的启动模式，提升系统冷启动鲁棒性。<br>
◆提出因子级可靠性调度，对退化测量进行门控或降权，减少异常传感器对定位结果的破坏。<br>
◆实现在线LiDAR-IMU时空标定，可在运行中修正时间偏移和旋转外参，并通过多数据集与60余种开源SLAM对比验证了跨平台、长时高速和退化场景下的竞争性精度与可用性。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.19929">Motor Angular Speed Preintegration for Multirotor UAV State Estimation</a><p>论文针对无人机IMU受螺旋桨振动干扰导致状态估计精度下降的问题，提出基于电机转速加速度预积分的新型状态估计方法。<br>
◆ 创新性地利用电机转速推导加速度并进行预积分，证明其可独立用于状态传播且精度优于IMU。<br>
◆ 提出由预积分电机转速构成的因子，可直接嵌入因子图优化框架。<br>
◆ 将该因子与LiDAR测量结合，形成并开源了MAS-LO算法用于精确状态估计。<br>
◆ 与LIO-SAM对比，位置精度提升28%，速度精度提升65%，测量延迟降低14%。<br>
◆ 对错误参数值具有高鲁棒性。</p></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2606.19067">Sensor Configuration Matters: A Systematic Evaluation of Multimodal SLAM on Quadruped Robots</a><p>◆论文针对四足机器人腿式运动带来的冲击、振动和快速旋转问题，系统研究了不同传感器硬件配置对多模态SLAM性能的影响。<br>
◆作者基于ANYmal D四足机器人采集的GrandTour数据集，对视觉、视觉惯性和LiDAR-视觉-惯性SLAM方法进行了统一评测。<br>
◆研究定量比较了相机模态、快门类型和不同等级IMU在定位精度、鲁棒性和计算资源消耗上的权衡。<br>
◆实验发现，双目配置整体优于单目和RGB-D，全局快门相比卷帘快门能显著减少运动导致的跟踪失败。<br>
◆一个重要结论是，在剧烈腿式运动下，常规惯性融合反而可能削弱以视觉为主的SLAM系统性能，为四足机器人传感器载荷设计提供了实用指南。</p></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2512.14428">Odyssey: An Automotive Lidar-Inertial Odometry Dataset with GNSS-denied situations</a><p>本文针对现有车载激光雷达惯性里程计数据集在GNSS拒止环境下因累积漂移而难以长时间评估的问题，提出了Odyssey数据集，采用导航级环形激光陀螺RTK/INS系统提供高精度真值。<br>
◆ 真值由导航级RLG-based RTK/INS生成，偏差稳定性比现有车载数据集优一到四个数量级。<br>
◆ 包含36个序列，覆盖多样环境，支持全面稳健的评估。<br>
◆ 提供长时间GNSS拒止环境数据，包括隧道及此前车载基准中未见的地下停车场。<br>
◆ RLG系统可在常用系统漂移过大的场景中实现精确评估。<br>
◆ 通过三重轨迹重复和精确大地坐标集成外部地图数据，还支持位置识别任务。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2412.05873">AC-LIO: Towards Asymptotic Compensation for Distortion in LiDAR-Inertial Odometry via Selective Intra-Frame Smoothing</a><p>本文针对现有LIO方法因IMU先验轨迹与真实轨迹存在偏差而残留运动畸变、导致点云配准陷入局部最优和长期大尺度定位漂移的问题，提出了一种带选择性帧内平滑的LIO框架AC-LIO。<br>
◆ 核心思想是在收敛准则引导下渐近反向传播当前更新项，从而补偿残余运动畸变。<br>
◆ 该机制以极小的计算增量提升了离散状态LIO系统的精度，并保持了帧与几何环境的一致性。<br>
◆ 框架引入选择性帧内平滑策略，仅对关键帧内状态进行平滑优化以控制计算开销。<br>
◆ 实验表明AC-LIO相比现有最优方法平均RMSE降低约30.4%，显著提升了长期大尺度定位与建图精度。</p></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2503.22926">SR-LIO++: LiDAR-Inertial Odometry and Quantized Mapping with Caching-Aware Sweep Reconstruction</a><p>本文针对3D LiDAR采集频率低、资源受限平台上高频LIO实时性差的问题，提出SR-LIO++系统，通过扫描重建与缓存感知机制实现输入频率两倍的高频输出。<br>
◆ 采用已提出的扫描重建方法生成高频重建扫描，将LiDAR扫描频率提升一倍，实现相对输入频率加倍的输出能力。<br>
◆ 提出对最近分段中间结果（表面参数）的缓存机制，最小化相邻重建扫描中公共段的冗余处理，使处理时间与重建扫描频率解耦，不再呈传统线性依赖。<br>
◆ 提出基于索引表映射的量化地图点管理，将全局3D点存储从64位双精度转为8位字符表示，显著降低内存占用。<br>
◆ 将最近邻搜索中计算密集的欧氏距离计算从64位双精度转为16位短整型和32位整型格式，降低计算开销。<br>
◆ 在三个计算平台和四个公开数据集上的实验表明，系统保持最先进精度的同时大幅提升效率，并在Raspberry Pi 4B上成功实现20 Hz状态输出。</p></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03340">Autonomous Navigation System for Library Service Robot Based on Unitree Go2 Edu</a><p>本文基于Unitree Go2 Edu四足机器人，提出了一套适用于图书馆场景的ROS 2自主导航系统。系统集成了4D激光雷达、深度相机和IMU，利用RTAB-Map实现视觉与激光融合SLAM，结合AMCL和EKF定位，并通过Nav2栈实现路径规划与局部避障。<br>
◆针对图书馆真实部署中的地面过渡、临时杂物和部分受阻通道等移动不连续性问题进行优化，克服了低底盘轮式平台的局限。<br>
◆将四足机器人引入图书馆狭窄通道与动态人群环境，并通过多传感器融合方案提升了复杂场景下的导航鲁棒性。<br>
◆在真实图书馆中验证了系统的卓越性能，静态、低动态和高动态场景下导航成功率分别达100%、96%和88%，建图平均度量误差仅3.7厘米。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2602.17393">Contact-Anchored Proprioceptive Odometry for Legged and Wheel-Legged Robots</a><details><summary>摘要</summary>本文针对无相机和激光雷达的足式机器人里程计易受IMU漂移与关节速度噪声影响的问题，提出仅用IMU和电机测量的纯本体感知状态估计方法，统一适用于四足与轮足机器人。<br>
◆ 核心思想是将每个可靠接触视为运动学锚点，基于关节力矩估计足端力旋量来选取支撑接触，并用落脚记录提供间歇性世界坐标系约束以抑制长期漂移。<br>
◆ 为避免长距离行进中的高度漂移，引入轻量级高度聚类与时间衰减校正，将新记录的落脚高度吸附到已观测支撑平面。<br>
◆ 针对轮足平台，将接触记录按有效车轮滚动位移传播，并加入小腿运动补偿与坡度感知滚动方向。<br>
◆ 为缓解编码器量化导致的足端速度观测噪声，保留基于逆运动学的容积卡尔曼滤波作为可选速度增强模块。<br>
◆ 通过多接触几何一致性生成软航向先验来抑制偏航漂移，而非硬重置姿态，并在四个四足平台上完成实验评估。</details></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29259">PL-LIT: A LiDAR-Inertial-Thermal SLAM Using Point-Line Features and Thermographic Mapping</a><details><summary>摘要</summary>◆ 提出PL-LIT通用LiDAR-惯性-热成像SLAM框架，可同时适配可见光与热红外相机，提升恶劣光照、雾等条件下的定位鲁棒性。<br>
◆ 通过在线光度标定缓解热相机AGC和低对比度带来的亮度不一致问题。<br>
◆ 引入深度网络提取点线特征，使热图像跟踪更稳定、可重复。<br>
◆ 在ESIKF中构建紧耦合LiDAR-惯性-热成像状态估计，并设计可靠的线特征几何约束。<br>
◆ 构建概率热强度体素地图，支持实时热异常检测与安全巡检。<br>
◆ 实验证明其在可见光环境具备通用性，在长距离热红外数据集上达到先进性能。</details></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.28951">Cross-Session 3D LiDAR and Camera Fusion for Robust Localization of Unmanned Aerial Vehicles in GPS-Denied Environments</a><details><summary>摘要</summary>本文针对GPS拒止环境下无人机定位难题，提出Cross-Fusion方法，融合3D LiDAR与单目相机实现实时定位。<br>
◆ 核心创新是跨会话融合策略，整合多个代理在常规基线勘测中采集的视觉与几何信息，提升定位一致性和地图完整性。<br>
◆ 系统采用LiDAR里程计进行运动跟踪，并通过单个RGB相机的图像特征匹配来纠正漂移、提高精度。<br>
◆ 与视觉惯性系统不同，该方法保持简单传感器配置，避免了立体相机或全局快门配置的复杂性。<br>
◆ 实验结果表明，Cross-Fusion的定位精度可与GPS方法相当，并在特征稀疏的挑战性环境中可靠运行。</details></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2511.13216">GaRLILEO: Gravity-aligned Radar-Leg-Inertial Enhanced Odometry</a> · <a href="https://garlileo.github.io/GaRLILEO">代码</a><details><summary>摘要</summary>针对足式机器人传统里程计在楼梯、斜坡等复杂地形中因接触冲击和俯仰横滚估计不准导致垂直漂移，且现有视觉/激光方法在稀疏或重复场景易退化的问题，本文提出GaRLILEO——一种重力对齐的连续时间雷达-腿部-惯性里程计框架。<br>
◆ 利用SoC雷达多普勒与腿部运动学信息构建连续时间自速度样条，将速度与IMU解耦，实现无缝传感器融合并抑制里程计畸变。<br>
◆ 提出新颖的软S2约束重力因子，在不依赖激光雷达或相机的情况下可靠估计重力向量，提升垂直位姿精度。<br>
◆ 在自采集的多样室内外真实数据集上评估，在楼梯和斜坡的垂直里程计估计中达到当前最优精度。<br>
◆ 开源数据集与算法以促进足式机器人里程计与SLAM研究。</details></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27811">LXD-SLAM: LiDAR+X Dense SLAM with $\sum_{i=0}^{5}C_5^i$ Configurable Sensor Combinations</a> · <a href="https://github.com/peterWon/LXD-SLAM">代码</a><details><summary>摘要</summary>◆ LXD-SLAM提出以3D LiDAR为核心的高度模块化密集SLAM框架，可即插即用融合相机、IMU、轮速计和GNSS，支持最多32种传感器组合。<br>
◆ 方法采用统一的迭代误差状态卡尔曼滤波，并通过自适应分层预测融合不同传感器观测，提升数学一致性与鲁棒性。<br>
◆ 在更新阶段同时最小化点到网格距离和视觉重投影误差，实现几何与视觉信息的紧耦合优化。<br>
◆ 论文用连续多层高斯过程子网格建模环境，支持高效射线到网格深度恢复，并生成高质量实时密集网格。<br>
◆ 为保证全局一致性，提出基于GP子网格的ESC描述子和双向PnP优化，在混合位姿图中实现稳健多模态回环检测。<br>
◆ 实验表明，LXD-SLAM在多种配置下达到或超过专用里程计方法，并能在真实场景中输出全局一致的高保真地图。</details></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2603.06205">KISS-IMU: Self-supervised Inertial Odometry with Motion-balanced Learning and Uncertainty-aware Inference</a> · <a href="https://sparolab.github.io/research/kiss_imu">代码</a><details><summary>摘要</summary>本文针对惯性里程计深度网络训练严重依赖真值数据、难以扩展和泛化的问题，提出自监督框架KISS-IMU，利用简单的LiDAR ICP配准与位姿图优化作为监督信号，无需真值标注。<br>
◆ 提出以轻量LiDAR监督替代真值监督的自监督范式，仅训练IMU网络，不引入额外可学习模块或多模态联合学习，降低对标注数据的依赖。<br>
◆ 设计运动感知的平衡训练策略（motion-aware balanced training），通过平衡不同运动模式的样本分布提升IMU网络在多样运动下的稳定性。<br>
◆ 提出不确定性驱动的自适应加权推理机制（uncertainty-aware adaptive weighting），在推理阶段动态调整权重以增强鲁棒性。<br>
◆ 在多种真实平台（包括四足机器人）和多样运动模式场景下开展实验，验证框架在无真值监督条件下的鲁棒性与泛化能力。</details></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.27509">Structured-Li-GS: Structured 3D Gaussians Splatting with LiDAR Incorporation and Spatial Constraints</a><details><summary>摘要</summary>◆提出Structured-Li-GS，一个融合LiDAR-惯性-视觉SLAM的轻量级3D Gaussian Splatting框架，实现尺度准确的高质量三维重建。<br>
◆利用精确、稠密、带颜色的点云进行训练，并用子采样点云锚定Gaussian primitives，从源头减少所需高斯数量。<br>
◆根据局部表面几何初始化高斯椭球参数，使模型更符合真实结构并提升重建效率。<br>
◆设计包含光度、平坦化、偏移、深度和法线约束的综合损失，在无需Gaussian densification的情况下保持高保真重建。<br>
◆构建硬件同步的LiDAR-相机手持扫描设备，并在公开与自建真实数据集上验证其优于现有方法且模型规模更小。</details></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.25393">Large-Scale Tunnel Air-Ground Collaboration With FLISP: Fast LiDAR-IMU Synchronized Path Planner</a> · <a href="https://github.com/ArchibaldGuo/FLISP.git">代码</a><details><summary>摘要</summary>◆ FLISP提出一种面向水电隧道巡检的无地图UGV-UAV协同路径规划框架，避免了传统建图、栅格化和采样规划带来的计算开销与不稳定性。<br>
◆ 其核心创新是用车载单套LiDAR-IMU同时驱动地面车和无人机的同步路径生成，降低系统复杂度并减少状态估计漂移影响。<br>
◆ 针对不同平台，FLISP为UGV设计增强萤火虫算法实现避障，为UAV设计动态迭代优化器生成可飞行轨迹。<br>
◆ 论文还提出分层轨迹细化策略，在不依赖全局地图的情况下保证运动学可行性与协同一致性。<br>
◆ 在1.2 km真实运行隧道中，FLISP实现100%成功率和约7 ms延迟，相比栅格法快7倍、相比采样法快约三个数量级，展示了在退化线性基础设施巡检中的可扩展性。</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.26010">FAR-LIO: Enabling High-Speed Autonomy through Fast, Accurate, and Robust LiDAR-Inertial Odometry</a> · <a href="https://github.com/TUMFTM/FAR-LIO">代码</a><details><summary>摘要</summary>FAR-LIO针对高速自动驾驶赛车在动态运动与传感器噪声下里程计延迟高、鲁棒性不足的问题，提出一种CUDA加速的激光雷达惯性里程计框架。<br>
◆ 提出基于CUDA的体素哈希表，实现并行化最近邻搜索与高效地图更新。<br>
◆ 采用稀疏感知的广义迭代最近点算法，结合自适应阈值与自适应密度体素哈希表，在保持精度的同时降低延迟。<br>
◆ 以扩展卡尔曼滤波为后端，通过上采样与延迟补偿策略融合激光雷达里程计与高频IMU数据，输出平滑鲁棒的位姿估计。<br>
◆ 在四种传感器配置、公开数据集及两辆最高时速250公里的自动驾驶赛车上验证，位置误差平均降低6.9%，运行时间降低38.4%。<br>
◆ 单一参数集即可适用多种场景，体现计算效率与广泛适用性，代码已开源。</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.22051">GeoFlow-SLAM++: A Robust Multi-Camera Visual-Inertial SLAM System with Relocalization</a><details><summary>摘要</summary>◆提出GeoFlow-SLAM++，将原GeoFlow-SLAM从单RGB-D扩展为标定多相机视觉惯性SLAM，并采用统一的以机体为中心的紧耦合状态表示。<br>
◆系统在同一多相机框架下支持可互换的ORB前端与基于SuperPoint/LightGlue的神经网络特征前端，增强了外观变化场景下的鲁棒性。<br>
◆统一整合跟踪、建图与重定位，结合多相机重投影约束、IMU预积分、跨视角地点识别和光流/NN特征双流跟踪。<br>
◆引入可选的跨视角一致伪深度约束，使仅RGB输入也能获得额外几何信息辅助定位。<br>
◆在EuRoC、OpenLORIS、TUM、Hilti及自采多相机数据集上的实验表明，该方法在鲁棒性、定位精度和跨会话重定位方面均具有竞争力，手持数据上达到接近LiDAR的表现。</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.19190">FAST-LIVGO: A Degeneracy-Robust LiDAR-Inertial-Visual-GNSS Fusion Odometry</a><details><summary>摘要</summary>◆ FAST-LIVGO提出一种基于误差状态迭代卡尔曼滤波的紧耦合LiDAR-惯性-视觉-GNSS融合里程计，面向长距离、大尺度和动态环境中的稳健定位建图。<br>
◆ 其在线时空对齐模块引入动态时间规整，提升多传感器在高速和强动态条件下的同步与融合可靠性。<br>
◆ 方法设计了基于多普勒频移和固定锚点时间差分载波相位的GNSS观测模型，在不增广历史状态的情况下提供毫米级相对约束。<br>
◆ 针对几何退化或纹理缺失场景，提出退化感知的双模式外点剔除策略，可在LIVO先验引导和GNSS辅助恢复之间自适应切换。<br>
◆ 在M3DGR和20 m/s固定翼无人机数据集上的实验表明，该系统显著降低累计漂移和地图重影，精度与鲁棒性优于现有方法。</details></td></tr>
<tr><td>2026.06.19</td><td><a href="https://arxiv.org/pdf/2606.21223">Ultra-Fusion: A Resilient Tightly-Coupled Multi-Sensor Fusion SLAM Framework under Sensor Degradation and Spatiotemporal Perturbation for Intelligent Transportation Systems</a><details><summary>摘要</summary>◆提出Ultra-Fusion，一个面向智能交通场景的紧耦合多传感器SLAM框架，旨在应对光照差、LiDAR退化、轮滑、GNSS中断等传感器失效问题。<br>
◆设计统一滑动窗口估计器，将异步传感器数据按时间戳排序并转化为可选因子，统一支持WIO、VIO、LIO、LVIO及轮速/GNSS增强。<br>
◆引入可观测性感知初始化机制，可根据场景条件自适应选择更可靠的启动模式，提升系统冷启动鲁棒性。<br>
◆提出因子级可靠性调度，对退化测量进行门控或降权，减少异常传感器对定位结果的破坏。<br>
◆实现在线LiDAR-IMU时空标定，可在运行中修正时间偏移和旋转外参，并通过多数据集与60余种开源SLAM对比验证了跨平台、长时高速和退化场景下的竞争性精度与可用性。</details></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.19929">Motor Angular Speed Preintegration for Multirotor UAV State Estimation</a><details><summary>摘要</summary>论文针对无人机IMU受螺旋桨振动干扰导致状态估计精度下降的问题，提出基于电机转速加速度预积分的新型状态估计方法。<br>
◆ 创新性地利用电机转速推导加速度并进行预积分，证明其可独立用于状态传播且精度优于IMU。<br>
◆ 提出由预积分电机转速构成的因子，可直接嵌入因子图优化框架。<br>
◆ 将该因子与LiDAR测量结合，形成并开源了MAS-LO算法用于精确状态估计。<br>
◆ 与LIO-SAM对比，位置精度提升28%，速度精度提升65%，测量延迟降低14%。<br>
◆ 对错误参数值具有高鲁棒性。</details></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2606.19067">Sensor Configuration Matters: A Systematic Evaluation of Multimodal SLAM on Quadruped Robots</a><details><summary>摘要</summary>◆论文针对四足机器人腿式运动带来的冲击、振动和快速旋转问题，系统研究了不同传感器硬件配置对多模态SLAM性能的影响。<br>
◆作者基于ANYmal D四足机器人采集的GrandTour数据集，对视觉、视觉惯性和LiDAR-视觉-惯性SLAM方法进行了统一评测。<br>
◆研究定量比较了相机模态、快门类型和不同等级IMU在定位精度、鲁棒性和计算资源消耗上的权衡。<br>
◆实验发现，双目配置整体优于单目和RGB-D，全局快门相比卷帘快门能显著减少运动导致的跟踪失败。<br>
◆一个重要结论是，在剧烈腿式运动下，常规惯性融合反而可能削弱以视觉为主的SLAM系统性能，为四足机器人传感器载荷设计提供了实用指南。</details></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2512.14428">Odyssey: An Automotive Lidar-Inertial Odometry Dataset with GNSS-denied situations</a><details><summary>摘要</summary>本文针对现有车载激光雷达惯性里程计数据集在GNSS拒止环境下因累积漂移而难以长时间评估的问题，提出了Odyssey数据集，采用导航级环形激光陀螺RTK/INS系统提供高精度真值。<br>
◆ 真值由导航级RLG-based RTK/INS生成，偏差稳定性比现有车载数据集优一到四个数量级。<br>
◆ 包含36个序列，覆盖多样环境，支持全面稳健的评估。<br>
◆ 提供长时间GNSS拒止环境数据，包括隧道及此前车载基准中未见的地下停车场。<br>
◆ RLG系统可在常用系统漂移过大的场景中实现精确评估。<br>
◆ 通过三重轨迹重复和精确大地坐标集成外部地图数据，还支持位置识别任务。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2412.05873">AC-LIO: Towards Asymptotic Compensation for Distortion in LiDAR-Inertial Odometry via Selective Intra-Frame Smoothing</a><details><summary>摘要</summary>本文针对现有LIO方法因IMU先验轨迹与真实轨迹存在偏差而残留运动畸变、导致点云配准陷入局部最优和长期大尺度定位漂移的问题，提出了一种带选择性帧内平滑的LIO框架AC-LIO。<br>
◆ 核心思想是在收敛准则引导下渐近反向传播当前更新项，从而补偿残余运动畸变。<br>
◆ 该机制以极小的计算增量提升了离散状态LIO系统的精度，并保持了帧与几何环境的一致性。<br>
◆ 框架引入选择性帧内平滑策略，仅对关键帧内状态进行平滑优化以控制计算开销。<br>
◆ 实验表明AC-LIO相比现有最优方法平均RMSE降低约30.4%，显著提升了长期大尺度定位与建图精度。</details></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2503.22926">SR-LIO++: LiDAR-Inertial Odometry and Quantized Mapping with Caching-Aware Sweep Reconstruction</a><details><summary>摘要</summary>本文针对3D LiDAR采集频率低、资源受限平台上高频LIO实时性差的问题，提出SR-LIO++系统，通过扫描重建与缓存感知机制实现输入频率两倍的高频输出。<br>
◆ 采用已提出的扫描重建方法生成高频重建扫描，将LiDAR扫描频率提升一倍，实现相对输入频率加倍的输出能力。<br>
◆ 提出对最近分段中间结果（表面参数）的缓存机制，最小化相邻重建扫描中公共段的冗余处理，使处理时间与重建扫描频率解耦，不再呈传统线性依赖。<br>
◆ 提出基于索引表映射的量化地图点管理，将全局3D点存储从64位双精度转为8位字符表示，显著降低内存占用。<br>
◆ 将最近邻搜索中计算密集的欧氏距离计算从64位双精度转为16位短整型和32位整型格式，降低计算开销。<br>
◆ 在三个计算平台和四个公开数据集上的实验表明，系统保持最先进精度的同时大幅提升效率，并在Raspberry Pi 4B上成功实现20 Hz状态输出。</details></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03340">Autonomous Navigation System for Library Service Robot Based on Unitree Go2 Edu</a><details><summary>摘要</summary>本文基于Unitree Go2 Edu四足机器人，提出了一套适用于图书馆场景的ROS 2自主导航系统。系统集成了4D激光雷达、深度相机和IMU，利用RTAB-Map实现视觉与激光融合SLAM，结合AMCL和EKF定位，并通过Nav2栈实现路径规划与局部避障。<br>
◆针对图书馆真实部署中的地面过渡、临时杂物和部分受阻通道等移动不连续性问题进行优化，克服了低底盘轮式平台的局限。<br>
◆将四足机器人引入图书馆狭窄通道与动态人群环境，并通过多传感器融合方案提升了复杂场景下的导航鲁棒性。<br>
◆在真实图书馆中验证了系统的卓越性能，静态、低动态和高动态场景下导航成功率分别达100%、96%和88%，建图平均度量误差仅3.7厘米。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-05">2026-05 · 12 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 12 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00576">Dynamic Resilient Spatio-Semantic Memory with Hybrid Localization for Mobile Manipulation</a><p>本文提出了DREAM框架，一种无需预建图的在线移动操作框架，解决了动态室内环境中场景信息易过期或不对齐的问题。<br>
◆构建基于多传感器融合SLAM的在线时空语义体素记忆，实现几何一致与语义可查的场景表征。<br>
◆提出位姿图感知的冗余感知记忆修剪方法，在位姿修正后动态更新历史观测，并保持长时序记忆的计算有界。<br>
◆设计结合语言条件3D检索、开放词汇检测及多模态大模型语义验证的混合目标定位与重获机制。<br>
实验表明，该框架将长时序任务成功率提升至55%-70%，并维持了极低的内存占用与更新延迟。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2604.15864">Environment-Adaptive Solid-State LiDAR-Inertial Odometry</a><p>本文针对固态激光雷达惯性SLAM在极端环境中因严重几何退化和观测不可靠导致优化病态与地图不一致的问题，提出一种环境自适应固态激光雷达惯性里程计方法。<br>
◆ 核心创新是融合局部法向量约束与退化感知地图维护机制，以提升定位精度。<br>
◆ 引入局部法向量约束增强状态估计稳定性，有效抑制退化场景中的定位漂移。<br>
◆ 设计退化引导的地图更新策略，提高地图精度并改善后续估计中的定位性能。<br>
◆ 实验表明该方法在极端和感知退化环境中具有更优的建图精度与鲁棒性，平均RMSE较基线方法最多降低12.8%。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2510.20480">Degradation-Aware Cooperative Multi-Modal GNSS-Denied Localization Leveraging LiDAR-Based Robot Detections</a><p>本文针对GNSS拒止环境下单机器人携带多传感器导致尺寸重量功耗过大、多机器人分布式传感器融合面临异步多模态数据难题，提出一种基于因子图的自适应多模态多机器人协同定位方法，以松耦合方式融合来自不同机器人的异步视觉惯性里程计、激光雷达惯性里程计及三维机器人间检测数据。<br>
◆ 提出基于插值的因子，实现异步多模态测量数据的融合，解决独立运动平台数据不同步问题。<br>
◆ 利用近似扫描匹配Hessian评估LIO退化程度，并依据连续VIO输出间的Wasserstein距离对里程计数据按比例加权，实现退化感知的自适应融合。<br>
◆ 提供理论分析，研究不同条件下（主要在传感器退化情形下）的协同定位问题。<br>
◆ 在由无人地面车辆与多架无人机构成的异构团队真实数据上广泛评估，结果表明方法在多种传感器退化情形下显著提升定位精度。</p></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25051">A Decentralized LiDAR-SLAM System with Certifiably Optimal Pose Graph Optimization</a><p>本文提出首个集成可证明最优位姿图优化后端的去中心化多机器人LiDAR-SLAM系统，旨在解决现有方法在大规模或退化环境中全局一致性差的难题。<br>
◆首次将可证明最优的PGO后端集成于去中心化LiDAR-SLAM中，克服了传统局部搜索易陷入次优解和长期不一致的缺陷。<br>
◆创新性地采用黎曼块坐标下降算法，确保了全局一致的轨迹估计。<br>
◆系统无需依赖精确的初始猜测即可实现优化，显著增强了在复杂场景下的鲁棒性。<br>
实验表明，该系统轨迹均方根误差相比现有最先进的DiSCo-SLAM大幅降低了48.9%。</p></td></tr>
<tr><td>2026.05.23</td><td><a href="https://arxiv.org/pdf/2605.24495">Elevator-LIO: Robust LiDAR-Inertial Odometry for Multi-Floor Navigation under Elevator-Induced Non-Inertial Motion</a> · <a href="https://xiaofan4122.github.io/Elevator_LIO_Page/">代码</a><p>本文针对机器人在电梯非惯性运动下跨楼层定位难题，提出Elevator-LIO激光惯性里程计框架，通过解耦机器人相对电梯运动与电梯自身运动实现连续稳定状态估计。<br>
◆ 创新提出解耦状态估计模型，将机器人相对运动与电梯运动分别建模，并嵌入模式依赖的迭代误差状态卡尔曼滤波框架，普通环境退化为常规LIO，电梯环境可传播与约束更新电梯相关状态。<br>
◆ 设计电梯模式管理器，利用激光测距统计与估计状态检测进出电梯事件，并在电梯停止时引入事件触发的零速与零加速度更新以抑制垂直漂移累积。<br>
◆ 采用自适应体素降采样策略，在环境尺度剧烈变化时保持有效点数量稳定。<br>
◆ 在20个真实序列共79次电梯乘坐中验证，所有序列保持连续定位精度，17个序列终端高度误差低于1厘米，现有代表性系统表现不佳。<br>
◆ 在Hilti 2022/2023数据集上保持标准室内场景的竞争力。</p></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.18047">FUSE: A Framework for Unified State Estimation in Vehicular and Robotic SLAM Systems</a><p>本文提出了一种名为FUSE的统一状态估计框架，旨在解决传统紧耦合SLAM中各模块高度绑定导致难以独立修改设计的问题。<br>
◆提出FUSE框架，通过观测摄取、传播、更新和状态查询接口，将时间处理、局部几何关联、估计器公式与地图更新策略彻底解耦。<br>
◆开发LiDAR-IMU实例，在统一接口边界下实现了高频惯性传播、LiDAR几何更新、残差筛选与退化感知校正的协同运作。<br>
◆在混合频率感知和方向退化场景中，有效正则化弱可观方向的更新，增强了系统的鲁棒性。<br>
实验表明，在418米闭环走廊序列中，该实例相比最优基线Faster-LIO实现了7.9%的相对误差降低。<br>
这证明了FUSE为组织状态估计设计提供了有效框架，并能提升实际SLAM系统的估计精度。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.20484">Enhancing Graph-Based SLAM in GNSS-Denied environments by leveraging leg odometry</a><p>本文针对足式机器人在拒止GNSS环境中LiDAR易产生高程漂移的问题，提出了一种基于因子图架构的SLAM增强方法。<br>
◆在LIO-SAM框架中引入了由本体感受腿部里程计驱动的并行运动学通道。<br>
◆通过带有选择性噪声模型的恒等相对位姿约束，将腿部运动学通道与主LiDAR-惯性通道有效耦合。<br>
◆将步态控制中已计算的本体感受数据作为SLAM的轻量级垂直锚点，无需额外计算负担。<br>
在四足平台超过1公里的户外测试中，该方法将高程漂移从30多米大幅降至30厘米以内。<br>
在基线方法完全失效的几何稀疏场景下，本方法依然能成功收敛并实现鲁棒定位。</p></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2501.09203">3D Modeling and Automated Measurement of Concrete Cracks via Segment Anything Refinement and Visual Inertial LiDAR Fusion</a><p>本文针对混凝土裂缝检测中现有方法场景适应性差、图像方法鲁棒性不足及难以处理曲面复杂几何等问题，提出融合计算机视觉与多模态SLAM的二维检测、三维重建与自动测量框架。<br>
◆ 在DeepLabv3+基座上引入SAM基础模型进行针对性细化，构建泛化能力强的裂缝分割方法，生成精确二维裂缝掩码。<br>
◆ 联合LiDAR点云、图像数据与分割掩码，融合图像SLAM与LiDAR-SLAM，形成多帧多模态融合框架，输出致密彩色点云并保留三维真实尺度下的裂缝语义。<br>
◆ 在三维致密点云空间中自动直接测量裂缝几何属性，突破传统二维图像测量局限，适用于曲面和复杂三维几何构件。<br>
◆ 多类混凝土结构实验结果表明，该方法在有效性、精度和鲁棒性方面均有显著提升，具备实际工程应用优势。</p></td></tr>
<tr><td>2026.05.17</td><td><a href="https://arxiv.org/pdf/2605.17264">Stretch-ICP: A Continuous-Trajectory Registration and Deskewing Algorithm in Scenarios of Aggressive Motions</a><p>针对复杂环境中机器人剧烈运动导致传感器测量受损和状态估计退化的问题，本文提出了提升SLAM算法鲁棒性的方法。<br>
◆提出TIGS数据集，包含激光雷达与IMU滚落山坡的记录，其最高角速度达同类数据集四倍且已公开。<br>
◆提出饱和感知角速度估计算法SAAVE，在陀螺仪测量饱和时仍能准确估计角速度，将估计误差降低83.4%。<br>
◆提出新型配准与去畸变算法Stretch-ICP，能在剧烈运动下重建更平滑的六自由度连续轨迹。<br>
该算法将扫描边界处的线速度和角速度误差分别大幅降低了95.2%和94.8%。<br>
综合来看，本文显著提升了剧烈运动场景下激光雷达惯性状态估计的鲁棒性与一致性。</p></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.15074">SOCC-ICP: Semantics-Assisted Odometry based on Occupancy Grids and ICP</a><p>论文针对传统LiDAR里程计地图表示与下游语义占据栅格不一致的问题，提出SOCC-ICP框架，在同一语义占据栅格表示中联合完成建图与扫描配准。<br>
◆ 每个地图体素编码几何与语义统计信息，依据局部平面性自适应选择点到点或点到面ICP。<br>
◆ 利用基于光线投射的自由空间更新，在占据栅格中自然滤除动态物体。<br>
◆ 在多种场景下性能与当前先进LiDAR里程计相当，在几何退化环境中仍保持鲁棒，即使无语义线索。<br>
◆ 引入语义标签参与建图、降采样和对应点加权，可进一步提升精度。<br>
◆ 统一里程计与语义占据栅格建图，消除冗余地图结构，直接为下游机器人应用提供可用地图。</p></td></tr>
<tr><td>2026.05.07</td><td><a href="https://arxiv.org/pdf/2605.05014">CARD: A Multi-Modal Automotive Dataset for Dense 3D Reconstruction in Challenging Road Topography</a><p>论文针对现有驾驶数据集多采集于平坦铺装路面、且仅提供稀疏LiDAR深度真值而难以评估精细几何的问题，提出多模态数据集CARD，提供覆盖减速带、坑洼、不规则路面及越野路段的准稠密3D真值。<br>
◆ 传感器配置包括同步全局快门立体相机、前后LiDAR、LiDAR惯性里程计6-DoF位姿、逐轮运动轨迹与完整标定。<br>
◆ 多LiDAR融合每帧产出约50万有效深度像素，约为KITTI Depth Completion的6.5倍、其他公开驾驶数据集的平均10倍。<br>
◆ 数据集覆盖德国与意大利约110公里、4.7小时连续序列，并标注面向路面地形异常的目标2D边界框。<br>
◆ 建立了路面不规则性的标准化评测协议，并对当前最优深度估计模型进行基准测试，提供强基线。<br>
◆ 数据集已公开托管于Hugging Face，支持几何重建与感知任务的统一评测。</p></td></tr>
<tr><td>2026.05.07</td><td><a href="https://arxiv.org/pdf/2503.02107">Balancing Act: Trading Off Odometry and Map Registration for Efficient Lidar Localization</a><p>论文针对激光雷达定位中精度与计算效率难以兼顾的问题，提出将轻量级里程计估计器融入拓扑度量定位流程，并通过控制定位更新频率来优化效率。<br>
◆ 方法一：集成无对应关系的多普勒-惯性估计器和低成本轮式里程计-陀螺仪方法，与SOTA的ICP基线进行对比，揭示多普勒和OG更新更快更轻量、ICP精度更高但计算负载更大的权衡关系。<br>
◆ 方法二：通过控制定位更新频率并在间隔间利用里程计估计，证明任意所提方法均可在保持精度的同时优化计算效率。<br>
◆ 实验在超过100公里的真实道路驾驶数据上评估，覆盖不同道路环境。<br>
◆ 通过改变定位间隔，ICP、多普勒和OG方法的计算量分别降低27%、80%和91%，同时保持SOTA精度。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00576">Dynamic Resilient Spatio-Semantic Memory with Hybrid Localization for Mobile Manipulation</a><details><summary>摘要</summary>本文提出了DREAM框架，一种无需预建图的在线移动操作框架，解决了动态室内环境中场景信息易过期或不对齐的问题。<br>
◆构建基于多传感器融合SLAM的在线时空语义体素记忆，实现几何一致与语义可查的场景表征。<br>
◆提出位姿图感知的冗余感知记忆修剪方法，在位姿修正后动态更新历史观测，并保持长时序记忆的计算有界。<br>
◆设计结合语言条件3D检索、开放词汇检测及多模态大模型语义验证的混合目标定位与重获机制。<br>
实验表明，该框架将长时序任务成功率提升至55%-70%，并维持了极低的内存占用与更新延迟。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2604.15864">Environment-Adaptive Solid-State LiDAR-Inertial Odometry</a><details><summary>摘要</summary>本文针对固态激光雷达惯性SLAM在极端环境中因严重几何退化和观测不可靠导致优化病态与地图不一致的问题，提出一种环境自适应固态激光雷达惯性里程计方法。<br>
◆ 核心创新是融合局部法向量约束与退化感知地图维护机制，以提升定位精度。<br>
◆ 引入局部法向量约束增强状态估计稳定性，有效抑制退化场景中的定位漂移。<br>
◆ 设计退化引导的地图更新策略，提高地图精度并改善后续估计中的定位性能。<br>
◆ 实验表明该方法在极端和感知退化环境中具有更优的建图精度与鲁棒性，平均RMSE较基线方法最多降低12.8%。</details></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2510.20480">Degradation-Aware Cooperative Multi-Modal GNSS-Denied Localization Leveraging LiDAR-Based Robot Detections</a><details><summary>摘要</summary>本文针对GNSS拒止环境下单机器人携带多传感器导致尺寸重量功耗过大、多机器人分布式传感器融合面临异步多模态数据难题，提出一种基于因子图的自适应多模态多机器人协同定位方法，以松耦合方式融合来自不同机器人的异步视觉惯性里程计、激光雷达惯性里程计及三维机器人间检测数据。<br>
◆ 提出基于插值的因子，实现异步多模态测量数据的融合，解决独立运动平台数据不同步问题。<br>
◆ 利用近似扫描匹配Hessian评估LIO退化程度，并依据连续VIO输出间的Wasserstein距离对里程计数据按比例加权，实现退化感知的自适应融合。<br>
◆ 提供理论分析，研究不同条件下（主要在传感器退化情形下）的协同定位问题。<br>
◆ 在由无人地面车辆与多架无人机构成的异构团队真实数据上广泛评估，结果表明方法在多种传感器退化情形下显著提升定位精度。</details></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25051">A Decentralized LiDAR-SLAM System with Certifiably Optimal Pose Graph Optimization</a><details><summary>摘要</summary>本文提出首个集成可证明最优位姿图优化后端的去中心化多机器人LiDAR-SLAM系统，旨在解决现有方法在大规模或退化环境中全局一致性差的难题。<br>
◆首次将可证明最优的PGO后端集成于去中心化LiDAR-SLAM中，克服了传统局部搜索易陷入次优解和长期不一致的缺陷。<br>
◆创新性地采用黎曼块坐标下降算法，确保了全局一致的轨迹估计。<br>
◆系统无需依赖精确的初始猜测即可实现优化，显著增强了在复杂场景下的鲁棒性。<br>
实验表明，该系统轨迹均方根误差相比现有最先进的DiSCo-SLAM大幅降低了48.9%。</details></td></tr>
<tr><td>2026.05.23</td><td><a href="https://arxiv.org/pdf/2605.24495">Elevator-LIO: Robust LiDAR-Inertial Odometry for Multi-Floor Navigation under Elevator-Induced Non-Inertial Motion</a> · <a href="https://xiaofan4122.github.io/Elevator_LIO_Page/">代码</a><details><summary>摘要</summary>本文针对机器人在电梯非惯性运动下跨楼层定位难题，提出Elevator-LIO激光惯性里程计框架，通过解耦机器人相对电梯运动与电梯自身运动实现连续稳定状态估计。<br>
◆ 创新提出解耦状态估计模型，将机器人相对运动与电梯运动分别建模，并嵌入模式依赖的迭代误差状态卡尔曼滤波框架，普通环境退化为常规LIO，电梯环境可传播与约束更新电梯相关状态。<br>
◆ 设计电梯模式管理器，利用激光测距统计与估计状态检测进出电梯事件，并在电梯停止时引入事件触发的零速与零加速度更新以抑制垂直漂移累积。<br>
◆ 采用自适应体素降采样策略，在环境尺度剧烈变化时保持有效点数量稳定。<br>
◆ 在20个真实序列共79次电梯乘坐中验证，所有序列保持连续定位精度，17个序列终端高度误差低于1厘米，现有代表性系统表现不佳。<br>
◆ 在Hilti 2022/2023数据集上保持标准室内场景的竞争力。</details></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.18047">FUSE: A Framework for Unified State Estimation in Vehicular and Robotic SLAM Systems</a><details><summary>摘要</summary>本文提出了一种名为FUSE的统一状态估计框架，旨在解决传统紧耦合SLAM中各模块高度绑定导致难以独立修改设计的问题。<br>
◆提出FUSE框架，通过观测摄取、传播、更新和状态查询接口，将时间处理、局部几何关联、估计器公式与地图更新策略彻底解耦。<br>
◆开发LiDAR-IMU实例，在统一接口边界下实现了高频惯性传播、LiDAR几何更新、残差筛选与退化感知校正的协同运作。<br>
◆在混合频率感知和方向退化场景中，有效正则化弱可观方向的更新，增强了系统的鲁棒性。<br>
实验表明，在418米闭环走廊序列中，该实例相比最优基线Faster-LIO实现了7.9%的相对误差降低。<br>
这证明了FUSE为组织状态估计设计提供了有效框架，并能提升实际SLAM系统的估计精度。</details></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.20484">Enhancing Graph-Based SLAM in GNSS-Denied environments by leveraging leg odometry</a><details><summary>摘要</summary>本文针对足式机器人在拒止GNSS环境中LiDAR易产生高程漂移的问题，提出了一种基于因子图架构的SLAM增强方法。<br>
◆在LIO-SAM框架中引入了由本体感受腿部里程计驱动的并行运动学通道。<br>
◆通过带有选择性噪声模型的恒等相对位姿约束，将腿部运动学通道与主LiDAR-惯性通道有效耦合。<br>
◆将步态控制中已计算的本体感受数据作为SLAM的轻量级垂直锚点，无需额外计算负担。<br>
在四足平台超过1公里的户外测试中，该方法将高程漂移从30多米大幅降至30厘米以内。<br>
在基线方法完全失效的几何稀疏场景下，本方法依然能成功收敛并实现鲁棒定位。</details></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2501.09203">3D Modeling and Automated Measurement of Concrete Cracks via Segment Anything Refinement and Visual Inertial LiDAR Fusion</a><details><summary>摘要</summary>本文针对混凝土裂缝检测中现有方法场景适应性差、图像方法鲁棒性不足及难以处理曲面复杂几何等问题，提出融合计算机视觉与多模态SLAM的二维检测、三维重建与自动测量框架。<br>
◆ 在DeepLabv3+基座上引入SAM基础模型进行针对性细化，构建泛化能力强的裂缝分割方法，生成精确二维裂缝掩码。<br>
◆ 联合LiDAR点云、图像数据与分割掩码，融合图像SLAM与LiDAR-SLAM，形成多帧多模态融合框架，输出致密彩色点云并保留三维真实尺度下的裂缝语义。<br>
◆ 在三维致密点云空间中自动直接测量裂缝几何属性，突破传统二维图像测量局限，适用于曲面和复杂三维几何构件。<br>
◆ 多类混凝土结构实验结果表明，该方法在有效性、精度和鲁棒性方面均有显著提升，具备实际工程应用优势。</details></td></tr>
<tr><td>2026.05.17</td><td><a href="https://arxiv.org/pdf/2605.17264">Stretch-ICP: A Continuous-Trajectory Registration and Deskewing Algorithm in Scenarios of Aggressive Motions</a><details><summary>摘要</summary>针对复杂环境中机器人剧烈运动导致传感器测量受损和状态估计退化的问题，本文提出了提升SLAM算法鲁棒性的方法。<br>
◆提出TIGS数据集，包含激光雷达与IMU滚落山坡的记录，其最高角速度达同类数据集四倍且已公开。<br>
◆提出饱和感知角速度估计算法SAAVE，在陀螺仪测量饱和时仍能准确估计角速度，将估计误差降低83.4%。<br>
◆提出新型配准与去畸变算法Stretch-ICP，能在剧烈运动下重建更平滑的六自由度连续轨迹。<br>
该算法将扫描边界处的线速度和角速度误差分别大幅降低了95.2%和94.8%。<br>
综合来看，本文显著提升了剧烈运动场景下激光雷达惯性状态估计的鲁棒性与一致性。</details></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.15074">SOCC-ICP: Semantics-Assisted Odometry based on Occupancy Grids and ICP</a><details><summary>摘要</summary>论文针对传统LiDAR里程计地图表示与下游语义占据栅格不一致的问题，提出SOCC-ICP框架，在同一语义占据栅格表示中联合完成建图与扫描配准。<br>
◆ 每个地图体素编码几何与语义统计信息，依据局部平面性自适应选择点到点或点到面ICP。<br>
◆ 利用基于光线投射的自由空间更新，在占据栅格中自然滤除动态物体。<br>
◆ 在多种场景下性能与当前先进LiDAR里程计相当，在几何退化环境中仍保持鲁棒，即使无语义线索。<br>
◆ 引入语义标签参与建图、降采样和对应点加权，可进一步提升精度。<br>
◆ 统一里程计与语义占据栅格建图，消除冗余地图结构，直接为下游机器人应用提供可用地图。</details></td></tr>
<tr><td>2026.05.07</td><td><a href="https://arxiv.org/pdf/2605.05014">CARD: A Multi-Modal Automotive Dataset for Dense 3D Reconstruction in Challenging Road Topography</a><details><summary>摘要</summary>论文针对现有驾驶数据集多采集于平坦铺装路面、且仅提供稀疏LiDAR深度真值而难以评估精细几何的问题，提出多模态数据集CARD，提供覆盖减速带、坑洼、不规则路面及越野路段的准稠密3D真值。<br>
◆ 传感器配置包括同步全局快门立体相机、前后LiDAR、LiDAR惯性里程计6-DoF位姿、逐轮运动轨迹与完整标定。<br>
◆ 多LiDAR融合每帧产出约50万有效深度像素，约为KITTI Depth Completion的6.5倍、其他公开驾驶数据集的平均10倍。<br>
◆ 数据集覆盖德国与意大利约110公里、4.7小时连续序列，并标注面向路面地形异常的目标2D边界框。<br>
◆ 建立了路面不规则性的标准化评测协议，并对当前最优深度估计模型进行基准测试，提供强基线。<br>
◆ 数据集已公开托管于Hugging Face，支持几何重建与感知任务的统一评测。</details></td></tr>
<tr><td>2026.05.07</td><td><a href="https://arxiv.org/pdf/2503.02107">Balancing Act: Trading Off Odometry and Map Registration for Efficient Lidar Localization</a><details><summary>摘要</summary>论文针对激光雷达定位中精度与计算效率难以兼顾的问题，提出将轻量级里程计估计器融入拓扑度量定位流程，并通过控制定位更新频率来优化效率。<br>
◆ 方法一：集成无对应关系的多普勒-惯性估计器和低成本轮式里程计-陀螺仪方法，与SOTA的ICP基线进行对比，揭示多普勒和OG更新更快更轻量、ICP精度更高但计算负载更大的权衡关系。<br>
◆ 方法二：通过控制定位更新频率并在间隔间利用里程计估计，证明任意所提方法均可在保持精度的同时优化计算效率。<br>
◆ 实验在超过100公里的真实道路驾驶数据上评估，覆盖不同道路环境。<br>
◆ 通过改变定位间隔，ICP、多普勒和OG方法的计算量分别降低27%、80%和91%，同时保持SOTA精度。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-04">2026-04 · 7 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 7 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.12942">RMGS-SLAM: Real-time Multi-sensor Gaussian Splatting SLAM</a><p>本文针对大规模真实场景下3DGS SLAM难以兼顾低延迟位姿估计、连续高斯重建与长期全局一致性的问题，提出紧耦合LiDAR-惯性-视觉的实时3DGS SLAM框架。<br>
◆ 系统将状态估计与3D高斯基元初始化同全局高斯优化并行执行，实现连续稠密建图。<br>
◆ 提出级联初始化策略，融合前馈预测与基于体素主成分分析的几何先验，提升高斯初始化质量并加速优化收敛。<br>
◆ 直接在优化后的全局高斯地图上通过基于高斯的GICP配准估计回环约束，并结合位姿图优化增强全局一致性。<br>
◆ 采集了硬件同步LiDAR-相机-IMU且含真值轨迹的大规模回环户外序列用于真实评估。<br>
◆ 在公开数据集与自采数据集上的实验表明，该方法在实时效率、定位精度和渲染质量上均达到先进水平。</p></td></tr>
<tr><td>2026.04.16</td><td><a href="https://arxiv.org/pdf/2509.06593">A Robust Approach for LiDAR-Inertial Odometry Without Sensor-Specific Modeling</a><p>本文针对LiDAR惯性里程计依赖传感器特定建模、难以跨传感器类型和场景部署的问题，提出一种无需传感器特定建模的鲁棒LiDAR惯性里程计系统。<br>
◆ 方法上不采用传统的卡尔曼滤波迭代融合或因子图预积分加特征提取流程，而是仅用简化运动模型进行IMU积分，并直接以scan-to-map方式配准LiDAR扫描。<br>
◆ 基于该策略对LiDAR配准施加了一种新的正则化，从而提升整体里程计性能。<br>
◆ 在覆盖多种常用机器人传感器和平台的大量数据集上进行了实验，所有场景均使用完全相同的配置。<br>
◆ 实验表明该方法在固态LiDAR车载城市场景和旋转式LiDAR手持非结构化环境等情况下均保持鲁棒性。<br>
◆ 实现已开源，便于社区在此基础上进一步研究和集成到导航系统中。</p></td></tr>
<tr><td>2026.04.15</td><td><a href="https://arxiv.org/pdf/2604.13492">RadarSplat-RIO: Indoor Radar-Inertial Odometry with Gaussian Splatting-Based Radar Bundle Adjustment</a><p>本文针对雷达SLAM过度依赖帧间里程计导致漂移的问题，提出首个基于高斯泼溅的雷达光束法平差框架RadarSplat-RIO，联合优化雷达位姿与场景几何。<br>
◆ 利用高斯泼溅构建稠密且可微的场景表示，使雷达数据可用于多帧联合优化。<br>
◆ 使用完整的距离-方位-多普勒数据联合优化雷达传感器位姿与场景几何，首次将多帧光束法平差引入雷达领域。<br>
◆ 与现有雷达惯性里程计前端集成，显著降低位姿漂移并提升鲁棒性。<br>
◆ 在多个室内场景中，相比先前雷达惯性里程计，平均绝对平移误差降低90%，旋转误差降低80%。</p></td></tr>
<tr><td>2026.04.12</td><td><a href="https://arxiv.org/pdf/2604.10598">AWARE: Adaptive Whole-body Active Rotating Control for Enhanced LiDAR-Inertial Odometry under Human-in-the-Loop Interaction</a><p>本文针对人在回路无人机操作中窄视场LiDAR在几何退化场景下LIO可观测性不足导致漂移的问题，提出仿生全身主动偏航框架AWARE，利用无人机自身旋转敏捷性扩展有效感知范围。<br>
◆ 核心是可微模型预测控制嵌入强化学习闭环，先在全偏航空间内识别信息增益最大的观测方向。<br>
◆ 轻量级RL智能体根据环境上下文在线调整MPC代价权重，自适应平衡估计精度与飞行稳定性。<br>
◆ 安全飞行走廊机制将操作员导航意图与自主偏航优化解耦，保障人在回路协作控制的安全高效。<br>
◆ 通过多种仿真和真实环境实验验证，提升了退化场景下LIO的可观测性与状态估计鲁棒性。</p></td></tr>
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.09478">Incremental Semantics-Aided Meshing from LiDAR-Inertial Odometry and RGB Direct Label Transfer</a><p>本文针对大型复杂室内环境中LiDAR惯性扫描点云稀疏、几何漂移和固定融合参数导致网格出现空洞、过平滑与伪表面等问题，提出了一种模块化的增量式RGB+LiDAR语义辅助高质量网格重建流水线。<br>
◆ 方法核心是基于扫描帧的直接标签迁移：用视觉基础模型对每帧RGB图像打标签，再将标签增量投影并融合到LiDAR惯性里程计地图上。<br>
◆ 提出增量式语义感知TSDF融合步骤，通过marching cubes生成最终网格，帧级融合策略在保留LiDAR几何保真度的同时利用视觉语义消解重建边界处的几何歧义。<br>
◆ 实验表明语义引导能提升几何重建质量，在Oxford Spires数据集上进行几何指标定量评估，在NTU VIRAL数据集上做定性分析。<br>
◆ 所提方法在几何网格质量上优于ImMesh和Voxblox等先进几何基线，验证了语义辅助融合对几何网格质量的增益。<br>
◆ 生成的带语义标签网格可用于重建USD资产，为从室内LiDAR扫描到XR与数字建模提供了路径。</p></td></tr>
<tr><td>2026.04.08</td><td><a href="https://arxiv.org/pdf/2604.07151">An RTK-SLAM Dataset for Absolute Accuracy Evaluation in GNSS-Degraded Environments</a> · <a href="https://rtk-slam-dataset.github.io/">代码</a><p>本文针对RTK-SLAM绝对精度评估中标准ATE指标经SE(3)对齐会掩盖全局漂移的问题，提出一个地理参考数据集与评估方法。<br>
◆ 核心创新是RTK接收机仅作为系统输入，真值由全站仪独立建立，避免GNSS参与真值，这一分离在现有数据集中缺失。<br>
◆ 数据集用手持RTK-SLAM设备采集两个场景，并公开数据、标定文件与评估脚本。<br>
◆ 评估了LiDAR-惯性、视觉-惯性、LiDAR-视觉-惯性RTK-SLAM及单独RTK，同时报告直接全局精度与SE(3)对齐相对精度以揭示差距。<br>
◆ 结果显示SE(3)对齐最多可低估绝对定位误差76%。<br>
◆ RTK-SLAM在开阔天空达厘米级绝对精度，室内保持分米级，而单独RTK室内退化至数十米。</p></td></tr>
<tr><td>2026.04.04</td><td><a href="https://arxiv.org/pdf/2604.03747">CT-VoxelMap: Efficient Continuous-Time LiDAR-Inertial Odometry with Probabilistic Adaptive Voxel Mapping</a><p>本文针对移动机器人在快速运动或崎岖地形中连续时间LiDAR-惯性里程计的精度与鲁棒性问题，提出CT-VoxelMap方法，以B样条连续时间表示为框架进行多传感器融合定位。<br>
◆ 创新性地将控制点增量在矩阵李群上表示为待估变量，利用B样条累积形式推导出更紧凑的公式，使解析雅可比更简单且无需额外边界条件处理。<br>
◆ 利用IMU前向传播信息在线估计样条与真实轨迹的拟合误差，并引入基于混合特征的体素地图管理策略以提升系统精度与鲁棒性。<br>
◆ 提出重估计策略，显著提高系统计算效率与鲁棒性。<br>
◆ 在多个 challenging 公开数据集上评估，多数序列上表现优于现有方法，并通过消融实验分析了各模块对位姿估计系统的影响。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.12942">RMGS-SLAM: Real-time Multi-sensor Gaussian Splatting SLAM</a><details><summary>摘要</summary>本文针对大规模真实场景下3DGS SLAM难以兼顾低延迟位姿估计、连续高斯重建与长期全局一致性的问题，提出紧耦合LiDAR-惯性-视觉的实时3DGS SLAM框架。<br>
◆ 系统将状态估计与3D高斯基元初始化同全局高斯优化并行执行，实现连续稠密建图。<br>
◆ 提出级联初始化策略，融合前馈预测与基于体素主成分分析的几何先验，提升高斯初始化质量并加速优化收敛。<br>
◆ 直接在优化后的全局高斯地图上通过基于高斯的GICP配准估计回环约束，并结合位姿图优化增强全局一致性。<br>
◆ 采集了硬件同步LiDAR-相机-IMU且含真值轨迹的大规模回环户外序列用于真实评估。<br>
◆ 在公开数据集与自采数据集上的实验表明，该方法在实时效率、定位精度和渲染质量上均达到先进水平。</details></td></tr>
<tr><td>2026.04.16</td><td><a href="https://arxiv.org/pdf/2509.06593">A Robust Approach for LiDAR-Inertial Odometry Without Sensor-Specific Modeling</a><details><summary>摘要</summary>本文针对LiDAR惯性里程计依赖传感器特定建模、难以跨传感器类型和场景部署的问题，提出一种无需传感器特定建模的鲁棒LiDAR惯性里程计系统。<br>
◆ 方法上不采用传统的卡尔曼滤波迭代融合或因子图预积分加特征提取流程，而是仅用简化运动模型进行IMU积分，并直接以scan-to-map方式配准LiDAR扫描。<br>
◆ 基于该策略对LiDAR配准施加了一种新的正则化，从而提升整体里程计性能。<br>
◆ 在覆盖多种常用机器人传感器和平台的大量数据集上进行了实验，所有场景均使用完全相同的配置。<br>
◆ 实验表明该方法在固态LiDAR车载城市场景和旋转式LiDAR手持非结构化环境等情况下均保持鲁棒性。<br>
◆ 实现已开源，便于社区在此基础上进一步研究和集成到导航系统中。</details></td></tr>
<tr><td>2026.04.15</td><td><a href="https://arxiv.org/pdf/2604.13492">RadarSplat-RIO: Indoor Radar-Inertial Odometry with Gaussian Splatting-Based Radar Bundle Adjustment</a><details><summary>摘要</summary>本文针对雷达SLAM过度依赖帧间里程计导致漂移的问题，提出首个基于高斯泼溅的雷达光束法平差框架RadarSplat-RIO，联合优化雷达位姿与场景几何。<br>
◆ 利用高斯泼溅构建稠密且可微的场景表示，使雷达数据可用于多帧联合优化。<br>
◆ 使用完整的距离-方位-多普勒数据联合优化雷达传感器位姿与场景几何，首次将多帧光束法平差引入雷达领域。<br>
◆ 与现有雷达惯性里程计前端集成，显著降低位姿漂移并提升鲁棒性。<br>
◆ 在多个室内场景中，相比先前雷达惯性里程计，平均绝对平移误差降低90%，旋转误差降低80%。</details></td></tr>
<tr><td>2026.04.12</td><td><a href="https://arxiv.org/pdf/2604.10598">AWARE: Adaptive Whole-body Active Rotating Control for Enhanced LiDAR-Inertial Odometry under Human-in-the-Loop Interaction</a><details><summary>摘要</summary>本文针对人在回路无人机操作中窄视场LiDAR在几何退化场景下LIO可观测性不足导致漂移的问题，提出仿生全身主动偏航框架AWARE，利用无人机自身旋转敏捷性扩展有效感知范围。<br>
◆ 核心是可微模型预测控制嵌入强化学习闭环，先在全偏航空间内识别信息增益最大的观测方向。<br>
◆ 轻量级RL智能体根据环境上下文在线调整MPC代价权重，自适应平衡估计精度与飞行稳定性。<br>
◆ 安全飞行走廊机制将操作员导航意图与自主偏航优化解耦，保障人在回路协作控制的安全高效。<br>
◆ 通过多种仿真和真实环境实验验证，提升了退化场景下LIO的可观测性与状态估计鲁棒性。</details></td></tr>
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.09478">Incremental Semantics-Aided Meshing from LiDAR-Inertial Odometry and RGB Direct Label Transfer</a><details><summary>摘要</summary>本文针对大型复杂室内环境中LiDAR惯性扫描点云稀疏、几何漂移和固定融合参数导致网格出现空洞、过平滑与伪表面等问题，提出了一种模块化的增量式RGB+LiDAR语义辅助高质量网格重建流水线。<br>
◆ 方法核心是基于扫描帧的直接标签迁移：用视觉基础模型对每帧RGB图像打标签，再将标签增量投影并融合到LiDAR惯性里程计地图上。<br>
◆ 提出增量式语义感知TSDF融合步骤，通过marching cubes生成最终网格，帧级融合策略在保留LiDAR几何保真度的同时利用视觉语义消解重建边界处的几何歧义。<br>
◆ 实验表明语义引导能提升几何重建质量，在Oxford Spires数据集上进行几何指标定量评估，在NTU VIRAL数据集上做定性分析。<br>
◆ 所提方法在几何网格质量上优于ImMesh和Voxblox等先进几何基线，验证了语义辅助融合对几何网格质量的增益。<br>
◆ 生成的带语义标签网格可用于重建USD资产，为从室内LiDAR扫描到XR与数字建模提供了路径。</details></td></tr>
<tr><td>2026.04.08</td><td><a href="https://arxiv.org/pdf/2604.07151">An RTK-SLAM Dataset for Absolute Accuracy Evaluation in GNSS-Degraded Environments</a> · <a href="https://rtk-slam-dataset.github.io/">代码</a><details><summary>摘要</summary>本文针对RTK-SLAM绝对精度评估中标准ATE指标经SE(3)对齐会掩盖全局漂移的问题，提出一个地理参考数据集与评估方法。<br>
◆ 核心创新是RTK接收机仅作为系统输入，真值由全站仪独立建立，避免GNSS参与真值，这一分离在现有数据集中缺失。<br>
◆ 数据集用手持RTK-SLAM设备采集两个场景，并公开数据、标定文件与评估脚本。<br>
◆ 评估了LiDAR-惯性、视觉-惯性、LiDAR-视觉-惯性RTK-SLAM及单独RTK，同时报告直接全局精度与SE(3)对齐相对精度以揭示差距。<br>
◆ 结果显示SE(3)对齐最多可低估绝对定位误差76%。<br>
◆ RTK-SLAM在开阔天空达厘米级绝对精度，室内保持分米级，而单独RTK室内退化至数十米。</details></td></tr>
<tr><td>2026.04.04</td><td><a href="https://arxiv.org/pdf/2604.03747">CT-VoxelMap: Efficient Continuous-Time LiDAR-Inertial Odometry with Probabilistic Adaptive Voxel Mapping</a><details><summary>摘要</summary>本文针对移动机器人在快速运动或崎岖地形中连续时间LiDAR-惯性里程计的精度与鲁棒性问题，提出CT-VoxelMap方法，以B样条连续时间表示为框架进行多传感器融合定位。<br>
◆ 创新性地将控制点增量在矩阵李群上表示为待估变量，利用B样条累积形式推导出更紧凑的公式，使解析雅可比更简单且无需额外边界条件处理。<br>
◆ 利用IMU前向传播信息在线估计样条与真实轨迹的拟合误差，并引入基于混合特征的体素地图管理策略以提升系统精度与鲁棒性。<br>
◆ 提出重估计策略，显著提高系统计算效率与鲁棒性。<br>
◆ 在多个 challenging 公开数据集上评估，多数序列上表现优于现有方法，并通过消融实验分析了各模块对位姿估计系统的影响。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-03">2026-03 · 14 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 14 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.03.29</td><td><a href="https://arxiv.org/pdf/2509.15673">Omni-LIVO: Robust RGB-Colored Multi-Camera Visual-Inertial-LiDAR Odometry via Photometric Migration and ESIKF Fusion</a><p>Omni-LIVO针对现有LIVO系统多依赖单相机、难以充分利用LiDAR深度信息进行光度对齐与场景着色的局限，提出一种紧耦合多相机LIVO系统，通过多视角观测充分挖掘LiDAR几何信息。<br>
◆ 提出跨视角直接对齐策略，在非重叠视图间维持光度一致性，突破单相机视场限制。<br>
◆ 扩展ESIKF滤波框架，引入多视角更新与自适应协方差，实现多相机与LiDAR-惯性的紧耦合融合。<br>
◆ 在公开基准与自建数据集上验证，精度与鲁棒性优于现有LIVO、LIO及视觉惯性SLAM基线方法。<br>
◆ 系统支持大范围环境的RGB着色与几何利用，代码与数据集将在论文发表后公开。</p></td></tr>
<tr><td>2026.03.25</td><td><a href="https://arxiv.org/pdf/2603.20150">HortiMulti: A Multi-Sensor Dataset for Localisation and Mapping in Horticultural Polytunnels</a><p>本文针对园艺塑料大棚环境缺乏代表性真实数据集的问题，提出了HortiMulti——一个在商业草莓和覆盆子大棚中跨整个生长季采集的多模态跨季节数据集。<br>
◆ 传感器套件包含两台3D LiDAR、四台RGB相机、IMU、GNSS和轮式里程计，并发布时间同步的原始测量、标定文件和参考轨迹。<br>
◆ 数据覆盖密、疏及无标记三种真值轨迹，由全站仪测量、AprilTag基准标记和LiDAR惯性里程计组合生成，支持受控与真实条件下的评估。<br>
◆ 数据集捕捉了显著的季节外观变化、动态枝叶、塑料棚膜镜面反射、严重感知混淆和GNSS不可靠等真实挑战。<br>
◆ 提供了视觉、LiDAR和多传感器SLAM的基线基准，实验结果表明当前最先进方法仍不足以支撑大棚环境的可靠部署。<br>
◆ 该数据集为园艺环境机器人感知系统的开发与测试提供了一站式资源。</p></td></tr>
<tr><td>2026.03.25</td><td><a href="https://arxiv.org/pdf/2404.09622">DIDLM: A SLAM Dataset for Difficult Scenarios Featuring Infrared, Depth Cameras, LIDAR, 4D Radar, and Others under Adverse Weather, Low Light Conditions, and Rough Roads</a> · <a href="https://github.com/GongWeiSheng/DIDLM">代码</a><p>本文针对恶劣天气、低光照和颠簸路面下SLAM缺乏综合多传感器数据集的问题，构建了涵盖降雪、降雨、夜间、减速带和崎岖地形的DIDLM数据集。<br>
◆ 数据集首次同时引入4D毫米波雷达、红外相机和深度相机等极端条件传感器，并与3D LiDAR、RGB相机、GPS和IMU联合采集。<br>
◆ 覆盖结构化与半结构化地形，支持自动驾驶与地面机器人应用，并提供可靠的GPS/INS真值数据。<br>
◆ 数据集总里程18.5 km、时长69分钟、规模约660 GB，包含多种挑战性场景。<br>
◆ 基于RGB、红外、深度、LiDAR和4D毫米波雷达数据对多种SLAM算法进行了评估，验证了数据集的可用性。<br>
◆ 为复杂极端条件下的SLAM研究提供了宝贵资源，数据集已开源。</p></td></tr>
<tr><td>2026.03.24</td><td><a href="https://arxiv.org/pdf/2603.16228">PA-LVIO: Real-Time LiDAR-Visual-Inertial Odometry and Mapping with Pose-Only Bundle Adjustment</a> · <a href="https://github.com/i2Nav-WHU/PA-LVIO">代码</a><p>本文针对智能交通系统实时导航与建图需求，提出PA-LVIO，一种基于仅位姿光束法平差的激光-视觉-惯性里程计与建图框架，旨在兼顾高精度与实时性。<br>
◆ 提出面向激光与视觉测量的仅位姿光束法平差框架，高效精确地推导多帧间可靠的帧间约束。<br>
◆ 引入无边缘化、帧到地图的激光测量模型，有效消除里程计漂移。<br>
◆ 采用以IMU为中心的在线时空标定，实现逐像素的激光-相机对齐。<br>
◆ 在轮式机器人、无人机和手持设备采集的28个序列、总里程超50公里的公开与私有数据集上验证，里程计精度与建图质量优于或可比于现有先进方法。<br>
◆ 可在桌面PC与机载ARM计算机上实时运行，且代码与数据集已开源。</p></td></tr>
<tr><td>2026.03.20</td><td><a href="https://arxiv.org/pdf/2603.19958">Radar-Inertial Odometry with Online Spatio-Temporal Calibration via Continuous-Time IMU Modeling</a><p>本文针对现有雷达惯性里程计多假设外参已知、依赖运动激励且忽略时间错位的问题，提出一种基于连续时间IMU建模的因子图优化框架，实现空间与时间联合在线标定。<br>
◆ 采用均匀三次B样条对惯性测量进行连续时间建模，精确刻画加速度与角速度的异步特性。<br>
◆ 在因子图优化中联合估计时间偏移与外参标定参数，无需扫描匹配、目标跟踪或环境特定假设。<br>
◆ 连续时间表示使时间偏移与外参能够可靠收敛，提升了对异步雷达-IMU测量的适应性。<br>
◆ 方法不依赖充分的运动激励，适用于低光、雾天、无特征及恶劣天气等挑战性场景。<br>
◆ 实验表明该框架在多种条件下实现稳定的在线时空标定与鲁棒里程计估计。</p></td></tr>
<tr><td>2026.03.19</td><td><a href="https://arxiv.org/pdf/2603.18589">Benchmarking Visual Feature Representations for LiDAR-Inertial-Visual Odometry Under Challenging Conditions</a><p>本文针对低光照、过曝、光照变化和高视差等视觉挑战环境下传统视觉里程计性能退化的问题，提出在FAST-LIVO2框架上融合直接光度法与描述子特征匹配的混合方法。<br>
◆ 方法核心是将直接光度法与基于描述子的特征匹配相结合，构建混合视觉前端以提升LIVO在挑战场景下的鲁棒性。<br>
◆ 提出四组描述子匹配配置进行基准测试：ORB配合汉明距离、SuperPoint配合SuperGlue、SuperPoint配合LightGlue、XFeat配合互最近邻。<br>
◆ 从精度、计算开销和特征跟踪稳定性三个维度对上述配置进行定量评测，比较不同视觉描述子的适应性与适用性。<br>
◆ 实验表明混合方法整体优于传统稀疏直接法，后者在光照变化引起光度不一致的区域常无法收敛，而混合方法在相同条件下仍保持鲁棒性能。<br>
◆ 采用学习型描述子的混合方案能够在挑战环境下实现稳健可靠的视觉状态估计。</p></td></tr>
<tr><td>2026.03.17</td><td><a href="https://arxiv.org/pdf/2603.16118">SE(3)-LIO: Smooth IMU Propagation With Jointly Distributed Poses on SE(3) Manifold for Accurate and Robust LiDAR-Inertial Odometry</a> · <a href="https://se3-lio.github.io/">代码</a><p>本文针对现有IMU传播方法在运动预测中割裂旋转与平移、在运动补偿中忽略预测位姿相关性的问题，提出在SE(3)流形上联合表示与传播位姿的SE(3)-LIO激光惯性里程计。<br>
◆ 将6自由度位姿统一在SE(3)流形上表示和传播，使平移传播正确计入旋转变化的影响，改进了运动预测精度。<br>
◆ 精确刻画预测位姿间的相关性，据此表征相对变换的不确定性，并将其纳入运动补偿时的测量噪声，实现不确定性感知的运动补偿UAMC。<br>
◆ 将所提出的IMU传播与UAMC集成于SE(3)-LIO框架，并在多个数据集上验证了方法的有效性与鲁棒性。</p></td></tr>
<tr><td>2026.03.16</td><td><a href="https://arxiv.org/pdf/2603.14940">Intelligent Control of Differential Drive Robots Subject to Unmodeled Dynamics with EKF-based State Estimation</a><p>本文针对动态不确定环境下差分驱动机器人存在未建模动力学与传感器退化的问题，提出一种将Lyapunov非线性控制器、自适应神经网络与基于EKF的多传感器融合相结合的统一控制与状态估计框架。<br>
◆ 利用神经网络通用逼近能力实时建模未知非线性动力学，并通过在线自适应方案更新RBF网络权重。<br>
◆ 将学习到的动力学嵌入反馈线性化控制律，基于Lyapunov稳定性分析给出闭环稳定与轨迹跟踪渐近收敛的理论保证。<br>
◆ 采用EKF融合IMU与单目相机、2D激光雷达及轮式编码器里程计，实现漂移、打滑、噪声和传感器故障下的鲁棒状态估计。<br>
◆ 融合状态估计驱动智能控制器，在Gazebo仿真和真实机器人实验中验证有效性。<br>
◆ 相比基线FBL，线速度和角速度跟踪误差分别最多降低53.91%和29.0%。</p></td></tr>
<tr><td>2026.03.13</td><td><a href="https://arxiv.org/pdf/2603.12904">Consistent and Efficient MSCKF-based LiDAR-Inertial Odometry with Inferred Cluster-to-Plane Constraints for UAVs</a><p>本文针对资源受限无人机上现有LiDAR-惯性里程计存在估计不一致与计算瓶颈的问题，提出一种基于MSCKF的一致且高效的紧耦合LIO框架。<br>
◆ 在MSCKF框架内构建由滑动窗口内平面特征推断出的共面约束，并对滑动窗口共面约束施加零空间投影，消除状态向量对特征参数的直接依赖，从而抑制过度自信、提升一致性。<br>
◆ 引入基于体素的并行数据关联方法，并提出一种新颖的紧凑型簇到平面测量模型，该模型无损降低观测维度并显著加速更新过程。<br>
◆ 大量实验表明该方法在一致性与效率之间取得优于多数SOTA的平衡，在退化场景中鲁棒性更强。<br>
◆ 凭借无地图特性实现最低内存占用，并可在NVIDIA Jetson TX2等资源受限嵌入式平台上实时运行。</p></td></tr>
<tr><td>2026.03.12</td><td><a href="https://arxiv.org/pdf/2412.13639">4D Radar-Inertial Odometry based on Gaussian Modeling and Multi-Hypothesis Scan Matching</a><p>本文针对4D毫米波雷达扫描数据噪声大、稀疏导致现有配准算法效果不佳的问题，提出基于全局同时优化的3D高斯场景表示与多假设扫描匹配相结合的雷达惯性里程计方法。<br>
◆ 提出以全局同时优化的3D高斯替代基于体素的方法来构建雷达场景的紧凑表示，模型更丰富。<br>
◆ 利用高斯表示固有的概率密度函数直接用于扫描配准，提升配准精度。<br>
◆ 对多个配准假设进行优化，以增强对概率密度函数局部最优的鲁棒性。<br>
◆ 与现有先进技术对比，所提系统提供更丰富的场景模型和更准确的配准结果。<br>
◆ 在公开4D雷达数据集上的真实雷达惯性里程计实验中，高斯方法性能与现有配准算法相当，并在多个序列上优于它们。</p></td></tr>
<tr><td>2026.03.11</td><td><a href="https://arxiv.org/pdf/2603.11365">D-SLAMSpoof: An Environment-Agnostic LiDAR Spoofing Attack using Dynamic Point Cloud Injection</a><p>本文针对传统LiDAR欺骗攻击在特征丰富环境中难以奏效的问题，提出环境无关的动态点云注入攻击D-SLAMSpoof，并给出仅依赖惯性信号的实用防御方法ISD-SLAM。<br>
◆ 攻击方法结合空间注入形状设计与基于扫描匹配原理的时间协调动态注入模式，通过外部激光干扰向LiDAR扫描注入虚假测量，显著提升城市和室内等真实特征丰富环境下的攻击成功率。<br>
◆ 防御方法ISD-SLAM仅利用自动驾驶系统中常见的惯性航位推算信号，无需额外传感器即可准确检测包括D-SLAMSpoof在内的LiDAR欺骗攻击。<br>
◆ 实验表明ISD-SLAM能有效缓解攻击导致的位置漂移，这是首个仅用标准车载传感器对抗LiDAR SLAM欺骗的实用防御方案。<br>
◆ 研究揭示了LiDAR SLAM的固有脆弱性，为提升自主系统安全性与可靠性提供了关键洞见。</p></td></tr>
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2507.23273">LIVE-GS: Online LiDAR-Inertial-Visual State Estimation and Globally Consistent Mapping with 3D Gaussian Splatting</a><p>本文针对传统相机中心3DGS-SLAM计算量大、纹理稀疏和光照变化环境易失效、RGB-D工作范围有限等问题，提出LIVE-GS在线LiDAR-惯性-视觉SLAM框架，将3D高斯泼溅与LiDAR surfels紧耦合以实现全局一致的几何优化建图。<br>
◆ 通过全局几何优化将3D高斯与LiDAR surfels紧耦合，保证高精度地图一致性。<br>
◆ 提出深度不变的高斯初始化策略，高效表征稀疏LiDAR数据。<br>
◆ 引入有界sigmoid约束，防止高斯无控制增长并缩短优化时间。<br>
◆ 在公开数据集和自建数据集上，渲染质量与建图效率均优于代表性3DGS-SLAM基线。</p></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2603.04470">Efficient Autonomous Navigation of a Quadruped Robot in Underground Mines on Edge Hardware</a><p>本文针对地下矿井无GPS、近乎全黑、地形崎岖且通信受限的环境，提出一种完全运行在无GPU低功耗Intel NUC边缘计算机上的四足机器人自主导航系统。<br>
◆ 系统集成激光雷达惯性里程计、基于先验地图的扫描匹配定位、地形分割以及可见性图全局规划与速度调节局部路径跟踪器，实现实时感知到动作的闭环控制。<br>
◆ 仅需对环境进行一次建图，即可在已知地图内处理任意目标位置，无需任何环境特定训练或学习组件，且不依赖网络连接。<br>
◆ 在实验矿井中选取四个难度不同的目标点进行重复实地试验，累计完全自主行进超过700米。<br>
◆ 全部20次试验（4个目标×5次重复）成功率达到100%，路径长度加权成功率SPL为0.73±0.09。<br>
◆ 该工作展示了在无GPU边缘硬件上实现地下矿井全自主导航的可行性与鲁棒性。</p></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2306.17544">Fusion of Visual-Inertial Odometry with LiDAR Relative Localization for Cooperative Guidance of a Micro-Scale Aerial Vehicle</a><p>本文针对微型无人机在复杂环境中自主定位精度不足的问题，提出一种融合视觉惯性里程计与激光雷达相对定位的协同引导方法，由配备激光雷达的主无人机引导仅携带相机的微型从无人机。<br>
◆ 利用主无人机上的3D激光雷达获取相对定位数据，并与从无人机的VIO输出融合，得到从无人机的精确位姿估计。<br>
◆ 构建异构无人机协同导航框架，主无人机以激光雷达精度探索大范围区域，微型从无人机可进入大型平台无法到达的狭窄位置。<br>
◆ 融合后的位姿估计用于在主无人机参考系下精确引导从无人机沿指定轨迹飞行。<br>
◆ 实验表明该方法平均3D绝对轨迹误差达0.28米，显著优于原始VIO输出，并能有效抑制VIO漂移。<br>
◆ 在真实协同建图场景中验证了系统兼顾激光雷达精度与微型平台可达性的能力。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.03.29</td><td><a href="https://arxiv.org/pdf/2509.15673">Omni-LIVO: Robust RGB-Colored Multi-Camera Visual-Inertial-LiDAR Odometry via Photometric Migration and ESIKF Fusion</a><details><summary>摘要</summary>Omni-LIVO针对现有LIVO系统多依赖单相机、难以充分利用LiDAR深度信息进行光度对齐与场景着色的局限，提出一种紧耦合多相机LIVO系统，通过多视角观测充分挖掘LiDAR几何信息。<br>
◆ 提出跨视角直接对齐策略，在非重叠视图间维持光度一致性，突破单相机视场限制。<br>
◆ 扩展ESIKF滤波框架，引入多视角更新与自适应协方差，实现多相机与LiDAR-惯性的紧耦合融合。<br>
◆ 在公开基准与自建数据集上验证，精度与鲁棒性优于现有LIVO、LIO及视觉惯性SLAM基线方法。<br>
◆ 系统支持大范围环境的RGB着色与几何利用，代码与数据集将在论文发表后公开。</details></td></tr>
<tr><td>2026.03.25</td><td><a href="https://arxiv.org/pdf/2603.20150">HortiMulti: A Multi-Sensor Dataset for Localisation and Mapping in Horticultural Polytunnels</a><details><summary>摘要</summary>本文针对园艺塑料大棚环境缺乏代表性真实数据集的问题，提出了HortiMulti——一个在商业草莓和覆盆子大棚中跨整个生长季采集的多模态跨季节数据集。<br>
◆ 传感器套件包含两台3D LiDAR、四台RGB相机、IMU、GNSS和轮式里程计，并发布时间同步的原始测量、标定文件和参考轨迹。<br>
◆ 数据覆盖密、疏及无标记三种真值轨迹，由全站仪测量、AprilTag基准标记和LiDAR惯性里程计组合生成，支持受控与真实条件下的评估。<br>
◆ 数据集捕捉了显著的季节外观变化、动态枝叶、塑料棚膜镜面反射、严重感知混淆和GNSS不可靠等真实挑战。<br>
◆ 提供了视觉、LiDAR和多传感器SLAM的基线基准，实验结果表明当前最先进方法仍不足以支撑大棚环境的可靠部署。<br>
◆ 该数据集为园艺环境机器人感知系统的开发与测试提供了一站式资源。</details></td></tr>
<tr><td>2026.03.25</td><td><a href="https://arxiv.org/pdf/2404.09622">DIDLM: A SLAM Dataset for Difficult Scenarios Featuring Infrared, Depth Cameras, LIDAR, 4D Radar, and Others under Adverse Weather, Low Light Conditions, and Rough Roads</a> · <a href="https://github.com/GongWeiSheng/DIDLM">代码</a><details><summary>摘要</summary>本文针对恶劣天气、低光照和颠簸路面下SLAM缺乏综合多传感器数据集的问题，构建了涵盖降雪、降雨、夜间、减速带和崎岖地形的DIDLM数据集。<br>
◆ 数据集首次同时引入4D毫米波雷达、红外相机和深度相机等极端条件传感器，并与3D LiDAR、RGB相机、GPS和IMU联合采集。<br>
◆ 覆盖结构化与半结构化地形，支持自动驾驶与地面机器人应用，并提供可靠的GPS/INS真值数据。<br>
◆ 数据集总里程18.5 km、时长69分钟、规模约660 GB，包含多种挑战性场景。<br>
◆ 基于RGB、红外、深度、LiDAR和4D毫米波雷达数据对多种SLAM算法进行了评估，验证了数据集的可用性。<br>
◆ 为复杂极端条件下的SLAM研究提供了宝贵资源，数据集已开源。</details></td></tr>
<tr><td>2026.03.24</td><td><a href="https://arxiv.org/pdf/2603.16228">PA-LVIO: Real-Time LiDAR-Visual-Inertial Odometry and Mapping with Pose-Only Bundle Adjustment</a> · <a href="https://github.com/i2Nav-WHU/PA-LVIO">代码</a><details><summary>摘要</summary>本文针对智能交通系统实时导航与建图需求，提出PA-LVIO，一种基于仅位姿光束法平差的激光-视觉-惯性里程计与建图框架，旨在兼顾高精度与实时性。<br>
◆ 提出面向激光与视觉测量的仅位姿光束法平差框架，高效精确地推导多帧间可靠的帧间约束。<br>
◆ 引入无边缘化、帧到地图的激光测量模型，有效消除里程计漂移。<br>
◆ 采用以IMU为中心的在线时空标定，实现逐像素的激光-相机对齐。<br>
◆ 在轮式机器人、无人机和手持设备采集的28个序列、总里程超50公里的公开与私有数据集上验证，里程计精度与建图质量优于或可比于现有先进方法。<br>
◆ 可在桌面PC与机载ARM计算机上实时运行，且代码与数据集已开源。</details></td></tr>
<tr><td>2026.03.20</td><td><a href="https://arxiv.org/pdf/2603.19958">Radar-Inertial Odometry with Online Spatio-Temporal Calibration via Continuous-Time IMU Modeling</a><details><summary>摘要</summary>本文针对现有雷达惯性里程计多假设外参已知、依赖运动激励且忽略时间错位的问题，提出一种基于连续时间IMU建模的因子图优化框架，实现空间与时间联合在线标定。<br>
◆ 采用均匀三次B样条对惯性测量进行连续时间建模，精确刻画加速度与角速度的异步特性。<br>
◆ 在因子图优化中联合估计时间偏移与外参标定参数，无需扫描匹配、目标跟踪或环境特定假设。<br>
◆ 连续时间表示使时间偏移与外参能够可靠收敛，提升了对异步雷达-IMU测量的适应性。<br>
◆ 方法不依赖充分的运动激励，适用于低光、雾天、无特征及恶劣天气等挑战性场景。<br>
◆ 实验表明该框架在多种条件下实现稳定的在线时空标定与鲁棒里程计估计。</details></td></tr>
<tr><td>2026.03.19</td><td><a href="https://arxiv.org/pdf/2603.18589">Benchmarking Visual Feature Representations for LiDAR-Inertial-Visual Odometry Under Challenging Conditions</a><details><summary>摘要</summary>本文针对低光照、过曝、光照变化和高视差等视觉挑战环境下传统视觉里程计性能退化的问题，提出在FAST-LIVO2框架上融合直接光度法与描述子特征匹配的混合方法。<br>
◆ 方法核心是将直接光度法与基于描述子的特征匹配相结合，构建混合视觉前端以提升LIVO在挑战场景下的鲁棒性。<br>
◆ 提出四组描述子匹配配置进行基准测试：ORB配合汉明距离、SuperPoint配合SuperGlue、SuperPoint配合LightGlue、XFeat配合互最近邻。<br>
◆ 从精度、计算开销和特征跟踪稳定性三个维度对上述配置进行定量评测，比较不同视觉描述子的适应性与适用性。<br>
◆ 实验表明混合方法整体优于传统稀疏直接法，后者在光照变化引起光度不一致的区域常无法收敛，而混合方法在相同条件下仍保持鲁棒性能。<br>
◆ 采用学习型描述子的混合方案能够在挑战环境下实现稳健可靠的视觉状态估计。</details></td></tr>
<tr><td>2026.03.17</td><td><a href="https://arxiv.org/pdf/2603.16118">SE(3)-LIO: Smooth IMU Propagation With Jointly Distributed Poses on SE(3) Manifold for Accurate and Robust LiDAR-Inertial Odometry</a> · <a href="https://se3-lio.github.io/">代码</a><details><summary>摘要</summary>本文针对现有IMU传播方法在运动预测中割裂旋转与平移、在运动补偿中忽略预测位姿相关性的问题，提出在SE(3)流形上联合表示与传播位姿的SE(3)-LIO激光惯性里程计。<br>
◆ 将6自由度位姿统一在SE(3)流形上表示和传播，使平移传播正确计入旋转变化的影响，改进了运动预测精度。<br>
◆ 精确刻画预测位姿间的相关性，据此表征相对变换的不确定性，并将其纳入运动补偿时的测量噪声，实现不确定性感知的运动补偿UAMC。<br>
◆ 将所提出的IMU传播与UAMC集成于SE(3)-LIO框架，并在多个数据集上验证了方法的有效性与鲁棒性。</details></td></tr>
<tr><td>2026.03.16</td><td><a href="https://arxiv.org/pdf/2603.14940">Intelligent Control of Differential Drive Robots Subject to Unmodeled Dynamics with EKF-based State Estimation</a><details><summary>摘要</summary>本文针对动态不确定环境下差分驱动机器人存在未建模动力学与传感器退化的问题，提出一种将Lyapunov非线性控制器、自适应神经网络与基于EKF的多传感器融合相结合的统一控制与状态估计框架。<br>
◆ 利用神经网络通用逼近能力实时建模未知非线性动力学，并通过在线自适应方案更新RBF网络权重。<br>
◆ 将学习到的动力学嵌入反馈线性化控制律，基于Lyapunov稳定性分析给出闭环稳定与轨迹跟踪渐近收敛的理论保证。<br>
◆ 采用EKF融合IMU与单目相机、2D激光雷达及轮式编码器里程计，实现漂移、打滑、噪声和传感器故障下的鲁棒状态估计。<br>
◆ 融合状态估计驱动智能控制器，在Gazebo仿真和真实机器人实验中验证有效性。<br>
◆ 相比基线FBL，线速度和角速度跟踪误差分别最多降低53.91%和29.0%。</details></td></tr>
<tr><td>2026.03.13</td><td><a href="https://arxiv.org/pdf/2603.12904">Consistent and Efficient MSCKF-based LiDAR-Inertial Odometry with Inferred Cluster-to-Plane Constraints for UAVs</a><details><summary>摘要</summary>本文针对资源受限无人机上现有LiDAR-惯性里程计存在估计不一致与计算瓶颈的问题，提出一种基于MSCKF的一致且高效的紧耦合LIO框架。<br>
◆ 在MSCKF框架内构建由滑动窗口内平面特征推断出的共面约束，并对滑动窗口共面约束施加零空间投影，消除状态向量对特征参数的直接依赖，从而抑制过度自信、提升一致性。<br>
◆ 引入基于体素的并行数据关联方法，并提出一种新颖的紧凑型簇到平面测量模型，该模型无损降低观测维度并显著加速更新过程。<br>
◆ 大量实验表明该方法在一致性与效率之间取得优于多数SOTA的平衡，在退化场景中鲁棒性更强。<br>
◆ 凭借无地图特性实现最低内存占用，并可在NVIDIA Jetson TX2等资源受限嵌入式平台上实时运行。</details></td></tr>
<tr><td>2026.03.12</td><td><a href="https://arxiv.org/pdf/2412.13639">4D Radar-Inertial Odometry based on Gaussian Modeling and Multi-Hypothesis Scan Matching</a><details><summary>摘要</summary>本文针对4D毫米波雷达扫描数据噪声大、稀疏导致现有配准算法效果不佳的问题，提出基于全局同时优化的3D高斯场景表示与多假设扫描匹配相结合的雷达惯性里程计方法。<br>
◆ 提出以全局同时优化的3D高斯替代基于体素的方法来构建雷达场景的紧凑表示，模型更丰富。<br>
◆ 利用高斯表示固有的概率密度函数直接用于扫描配准，提升配准精度。<br>
◆ 对多个配准假设进行优化，以增强对概率密度函数局部最优的鲁棒性。<br>
◆ 与现有先进技术对比，所提系统提供更丰富的场景模型和更准确的配准结果。<br>
◆ 在公开4D雷达数据集上的真实雷达惯性里程计实验中，高斯方法性能与现有配准算法相当，并在多个序列上优于它们。</details></td></tr>
<tr><td>2026.03.11</td><td><a href="https://arxiv.org/pdf/2603.11365">D-SLAMSpoof: An Environment-Agnostic LiDAR Spoofing Attack using Dynamic Point Cloud Injection</a><details><summary>摘要</summary>本文针对传统LiDAR欺骗攻击在特征丰富环境中难以奏效的问题，提出环境无关的动态点云注入攻击D-SLAMSpoof，并给出仅依赖惯性信号的实用防御方法ISD-SLAM。<br>
◆ 攻击方法结合空间注入形状设计与基于扫描匹配原理的时间协调动态注入模式，通过外部激光干扰向LiDAR扫描注入虚假测量，显著提升城市和室内等真实特征丰富环境下的攻击成功率。<br>
◆ 防御方法ISD-SLAM仅利用自动驾驶系统中常见的惯性航位推算信号，无需额外传感器即可准确检测包括D-SLAMSpoof在内的LiDAR欺骗攻击。<br>
◆ 实验表明ISD-SLAM能有效缓解攻击导致的位置漂移，这是首个仅用标准车载传感器对抗LiDAR SLAM欺骗的实用防御方案。<br>
◆ 研究揭示了LiDAR SLAM的固有脆弱性，为提升自主系统安全性与可靠性提供了关键洞见。</details></td></tr>
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2507.23273">LIVE-GS: Online LiDAR-Inertial-Visual State Estimation and Globally Consistent Mapping with 3D Gaussian Splatting</a><details><summary>摘要</summary>本文针对传统相机中心3DGS-SLAM计算量大、纹理稀疏和光照变化环境易失效、RGB-D工作范围有限等问题，提出LIVE-GS在线LiDAR-惯性-视觉SLAM框架，将3D高斯泼溅与LiDAR surfels紧耦合以实现全局一致的几何优化建图。<br>
◆ 通过全局几何优化将3D高斯与LiDAR surfels紧耦合，保证高精度地图一致性。<br>
◆ 提出深度不变的高斯初始化策略，高效表征稀疏LiDAR数据。<br>
◆ 引入有界sigmoid约束，防止高斯无控制增长并缩短优化时间。<br>
◆ 在公开数据集和自建数据集上，渲染质量与建图效率均优于代表性3DGS-SLAM基线。</details></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2603.04470">Efficient Autonomous Navigation of a Quadruped Robot in Underground Mines on Edge Hardware</a><details><summary>摘要</summary>本文针对地下矿井无GPS、近乎全黑、地形崎岖且通信受限的环境，提出一种完全运行在无GPU低功耗Intel NUC边缘计算机上的四足机器人自主导航系统。<br>
◆ 系统集成激光雷达惯性里程计、基于先验地图的扫描匹配定位、地形分割以及可见性图全局规划与速度调节局部路径跟踪器，实现实时感知到动作的闭环控制。<br>
◆ 仅需对环境进行一次建图，即可在已知地图内处理任意目标位置，无需任何环境特定训练或学习组件，且不依赖网络连接。<br>
◆ 在实验矿井中选取四个难度不同的目标点进行重复实地试验，累计完全自主行进超过700米。<br>
◆ 全部20次试验（4个目标×5次重复）成功率达到100%，路径长度加权成功率SPL为0.73±0.09。<br>
◆ 该工作展示了在无GPU边缘硬件上实现地下矿井全自主导航的可行性与鲁棒性。</details></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2306.17544">Fusion of Visual-Inertial Odometry with LiDAR Relative Localization for Cooperative Guidance of a Micro-Scale Aerial Vehicle</a><details><summary>摘要</summary>本文针对微型无人机在复杂环境中自主定位精度不足的问题，提出一种融合视觉惯性里程计与激光雷达相对定位的协同引导方法，由配备激光雷达的主无人机引导仅携带相机的微型从无人机。<br>
◆ 利用主无人机上的3D激光雷达获取相对定位数据，并与从无人机的VIO输出融合，得到从无人机的精确位姿估计。<br>
◆ 构建异构无人机协同导航框架，主无人机以激光雷达精度探索大范围区域，微型从无人机可进入大型平台无法到达的狭窄位置。<br>
◆ 融合后的位姿估计用于在主无人机参考系下精确引导从无人机沿指定轨迹飞行。<br>
◆ 实验表明该方法平均3D绝对轨迹误差达0.28米，显著优于原始VIO输出，并能有效抑制VIO漂移。<br>
◆ 在真实协同建图场景中验证了系统兼顾激光雷达精度与微型平台可达性的能力。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-02">2026-02 · 4 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 4 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.02.27</td><td><a href="https://arxiv.org/pdf/2602.24192">How IMU Drift Influences Multi-Radar Inertial Odometry for Ground Robots in Subterranean Terrains</a> · <a href="https://github.com/LTU-RAI/MRIO">代码</a><p>论文针对地下环境中低成本IMU漂移导致多雷达惯性里程计不稳定问题，提出两阶段MRIO框架。<br>
◆ 利用雷达自速度最小二乘估计与EKF在线修正IMU偏置，提升定位鲁棒性。<br>
◆ 将修正后的IMU加速度与多雷达及IMU异构测量融合，优化里程计精度。<br>
◆ 基于估计的平移与旋转位移实现纯雷达建图，无需依赖LiDAR。<br>
◆ 地下实地试验中MRIO优于EKF-RIO，在Pixhawk与VectorNav等不同IMU及低成本FMCW雷达配置下均保持精度。<br>
◆ 代码将开源发布，支持社区复现与应用。</p></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06380">A Consistency-Improved LiDAR-Inertial Bundle Adjustment</a><p>本文针对基于特征的LiDAR SLAM中因特征参数化与估计协方差不一致而导致估计器不一致的问题，提出一种一致性改进的LiDAR-惯性光束法平差方法。<br>
◆ 提出基于立体投影的平面与边缘特征表示方法，并通过可观测性分析验证其与一致性估计器的兼容性。<br>
◆ 采用最大后验估计框架并结合首次估计雅可比，构建LiDAR-惯性光束法平差，以保持系统准确的估计协方差与可观测性。<br>
◆ 将该光束法平差方法应用于LiDAR-惯性里程计系统中，验证其实际集成效果。</p></td></tr>
<tr><td>2026.02.04</td><td><a href="https://arxiv.org/pdf/2602.04631">Radar-Inertial Odometry For Computationally Constrained Aerial Navigation</a><p>本文针对资源受限无人机在烟雾、雾霾、极端光照等退化环境中难以依赖视觉或激光传感器定位的问题，提出融合低成本消费级FMCW雷达与IMU的雷达惯性里程计方法，可在便携嵌入式计算机上实时运行。<br>
◆ 提出基于多状态紧耦合扩展卡尔曼滤波的RIO方案，将雷达输出的三维点瞬时速度与距离信息同IMU读数融合，实现导航状态估计。<br>
◆ 提出基于因子图的RIO方案，以图优化方式融合同类雷达与IMU测量，与EKF方案形成互补。<br>
◆ 创新性地利用深度学习从稀疏、含噪的雷达点云中提取三维点对应关系，提升数据关联的鲁棒性。<br>
◆ 系统采用轻量低成本商用FMCW雷达与消费级IMU，强调在计算资源受限平台上的实时性与实用性，面向极端环境下的无人机自主导航。</p></td></tr>
<tr><td>2026.02.04</td><td><a href="https://arxiv.org/pdf/2504.11634">Doppler-SLAM: Doppler-Aided Radar-Inertial and LiDAR-Inertial Simultaneous Localization and Mapping</a> · <a href="https://github.com/Wayne-DWA/Doppler-SLAM">代码</a><p>本文针对传统视觉与LiDAR SLAM在低光照或无纹理环境下鲁棒性不足的问题，提出了一种融合4D雷达、FMCW LiDAR与IMU的多普勒辅助雷达惯性及LiDAR惯性SLAM框架。<br>
◆ 将多普勒速度测量与空间数据紧耦合集成到前端与图优化后端，实现增强的自车速度估计、精确里程计和鲁棒建图。<br>
◆ 提出基于多普勒的扫描匹配技术，提升动态环境下前端里程计的精度与稳定性。<br>
◆ 引入创新的在线外参标定机制，利用多普勒速度和回环检测动态维护传感器间对准关系。<br>
◆ 在公开和自采数据集上的大量实验表明，该系统在精度和鲁棒性上显著优于现有最先进的雷达SLAM和LiDAR SLAM框架。<br>
◆ 开源了Doppler-SLAM代码与数据集，以促进后续研究。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.02.27</td><td><a href="https://arxiv.org/pdf/2602.24192">How IMU Drift Influences Multi-Radar Inertial Odometry for Ground Robots in Subterranean Terrains</a> · <a href="https://github.com/LTU-RAI/MRIO">代码</a><details><summary>摘要</summary>论文针对地下环境中低成本IMU漂移导致多雷达惯性里程计不稳定问题，提出两阶段MRIO框架。<br>
◆ 利用雷达自速度最小二乘估计与EKF在线修正IMU偏置，提升定位鲁棒性。<br>
◆ 将修正后的IMU加速度与多雷达及IMU异构测量融合，优化里程计精度。<br>
◆ 基于估计的平移与旋转位移实现纯雷达建图，无需依赖LiDAR。<br>
◆ 地下实地试验中MRIO优于EKF-RIO，在Pixhawk与VectorNav等不同IMU及低成本FMCW雷达配置下均保持精度。<br>
◆ 代码将开源发布，支持社区复现与应用。</details></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06380">A Consistency-Improved LiDAR-Inertial Bundle Adjustment</a><details><summary>摘要</summary>本文针对基于特征的LiDAR SLAM中因特征参数化与估计协方差不一致而导致估计器不一致的问题，提出一种一致性改进的LiDAR-惯性光束法平差方法。<br>
◆ 提出基于立体投影的平面与边缘特征表示方法，并通过可观测性分析验证其与一致性估计器的兼容性。<br>
◆ 采用最大后验估计框架并结合首次估计雅可比，构建LiDAR-惯性光束法平差，以保持系统准确的估计协方差与可观测性。<br>
◆ 将该光束法平差方法应用于LiDAR-惯性里程计系统中，验证其实际集成效果。</details></td></tr>
<tr><td>2026.02.04</td><td><a href="https://arxiv.org/pdf/2602.04631">Radar-Inertial Odometry For Computationally Constrained Aerial Navigation</a><details><summary>摘要</summary>本文针对资源受限无人机在烟雾、雾霾、极端光照等退化环境中难以依赖视觉或激光传感器定位的问题，提出融合低成本消费级FMCW雷达与IMU的雷达惯性里程计方法，可在便携嵌入式计算机上实时运行。<br>
◆ 提出基于多状态紧耦合扩展卡尔曼滤波的RIO方案，将雷达输出的三维点瞬时速度与距离信息同IMU读数融合，实现导航状态估计。<br>
◆ 提出基于因子图的RIO方案，以图优化方式融合同类雷达与IMU测量，与EKF方案形成互补。<br>
◆ 创新性地利用深度学习从稀疏、含噪的雷达点云中提取三维点对应关系，提升数据关联的鲁棒性。<br>
◆ 系统采用轻量低成本商用FMCW雷达与消费级IMU，强调在计算资源受限平台上的实时性与实用性，面向极端环境下的无人机自主导航。</details></td></tr>
<tr><td>2026.02.04</td><td><a href="https://arxiv.org/pdf/2504.11634">Doppler-SLAM: Doppler-Aided Radar-Inertial and LiDAR-Inertial Simultaneous Localization and Mapping</a> · <a href="https://github.com/Wayne-DWA/Doppler-SLAM">代码</a><details><summary>摘要</summary>本文针对传统视觉与LiDAR SLAM在低光照或无纹理环境下鲁棒性不足的问题，提出了一种融合4D雷达、FMCW LiDAR与IMU的多普勒辅助雷达惯性及LiDAR惯性SLAM框架。<br>
◆ 将多普勒速度测量与空间数据紧耦合集成到前端与图优化后端，实现增强的自车速度估计、精确里程计和鲁棒建图。<br>
◆ 提出基于多普勒的扫描匹配技术，提升动态环境下前端里程计的精度与稳定性。<br>
◆ 引入创新的在线外参标定机制，利用多普勒速度和回环检测动态维护传感器间对准关系。<br>
◆ 在公开和自采数据集上的大量实验表明，该系统在精度和鲁棒性上显著优于现有最先进的雷达SLAM和LiDAR SLAM框架。<br>
◆ 开源了Doppler-SLAM代码与数据集，以促进后续研究。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-01">2026-01 · 5 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 5 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.01.24</td><td><a href="https://arxiv.org/pdf/2601.15946">Accurate Calibration and Robust LiDAR-Inertial Odometry for Spinning Actuated LiDAR Systems</a> · <a href="https://github.com/zijiechenrobotics/lm_calibr">代码</a><p>论文针对旋转驱动激光雷达系统标定参数化依赖安装构型、通用性差以及扫描无特征区域时定位鲁棒性不足的问题，提出基于Denavit-Hartenberg约定的无靶标激光雷达-电机标定方法LM-Calibr与环境自适应激光雷达惯性里程计EVA-LIO。<br>
◆ LM-Calibr基于DH约定统一参数化，支持多种安装构型的激光雷达-电机系统标定，无需特定靶标。<br>
◆ 实验表明LM-Calibr在不同场景、安装角度和初始值下均具有较高精度与收敛性。<br>
◆ EVA-LIO根据空间尺度自适应选择降采样率和地图分辨率，提升定位鲁棒性。<br>
◆ 该自适应机制使执行器能以最大速度运行，在增强扫描完整性的同时保证激光雷达短暂扫描无特征区域时的稳健定位。<br>
◆ 论文开源了代码与硬件设计，并提供了演示视频。</p></td></tr>
<tr><td>2026.01.18</td><td><a href="https://arxiv.org/pdf/2601.12377">R-VoxelMap: Accurate Voxel Mapping with Recursive Plane Fitting for Online LiDAR Odometry</a><p>本文针对现有体素建图方法因离群点导致平面参数偏差、大平面过分割及跨物理平面错误合并的问题，提出R-VoxelMap，一种基于几何驱动递归平面拟合策略的精确体素建图方法，以提升在线LiDAR里程计的定位精度。<br>
◆ 采用基于离群点检测与复用流程的几何驱动递归构建策略，在每个体素内先用RANSAC拟合精确平面并分离离群点。<br>
◆ 将剩余离群点传播至八叉树更深层级进行递归处理，确保环境表示的细节完整性。<br>
◆ 设计基于点分布的有效性检查算法，防止不同物理平面之间的错误合并。<br>
◆ 在多个开源LiDAR（惯性）SLAM数据集上的大量实验表明，该方法定位精度优于其他先进方法，且效率与内存占用相当。</p></td></tr>
<tr><td>2026.01.13</td><td><a href="https://arxiv.org/pdf/2601.08977">Thermo-LIO: A Novel Multi-Sensor Integrated System for Structural Health Monitoring</a><p>针对传统二维热成像难以评估复杂几何、不可达区域及地下缺陷的问题，本文提出Thermo-LIO多传感器融合系统，将热成像与高分辨率LiDAR结合用于结构健康监测。<br>
◆ 开发热成像与LiDAR的多模态融合方法，实现多模态数据流的精确标定与同步，构建建筑温度分布的准确表征。<br>
◆ 将该融合方法与LiDAR惯性里程计（LIO）集成，实现大规模结构的全覆盖监测，支持巡检周期内温度变化与缺陷检测。<br>
◆ 通过桥梁和大厅建筑的案例实验验证，Thermo-LIO比传统方法更准确地检测细节热异常和结构缺陷。<br>
◆ 系统提升诊断精度、支持实时处理并扩大检测覆盖范围，凸显多模态传感器集成对大型土木基础设施SHM方法的重要作用。</p></td></tr>
<tr><td>2026.01.05</td><td><a href="https://arxiv.org/pdf/2512.19567">LIMOncello: Iterated Error-State Kalman Filter on the SGal(3) Manifold for Fast LiDAR-Inertial Odometry</a> · <a href="https://github.com/CPerezRuiz335/LIMOncello">代码</a><p>本文针对LiDAR惯性里程计在低可观测与几何稀疏环境下易漂移的问题，提出在SGal(3)流形上建模6自由度运动并采用迭代误差状态卡尔曼滤波后端的紧耦合方法LIMOncello。<br>
◆ 相比SO(3)×R^6表示，SGal(3)提供一致且数值稳定的离散时间传播模型，有助于抑制低可观测条件下的漂移。<br>
◆ 设计轻量级增量式i-Octree建图后端，更新更快、内存占用显著低于增量kd树类结构，且不依赖局部性受限的搜索启发式。<br>
◆ 在多个真实数据集上取得有竞争力的精度，并在几何稀疏环境中提升了鲁棒性。<br>
◆ 系统保持实时性能且内存增长稳定，并已开源为可扩展实现。</p></td></tr>
<tr><td>2026.01.04</td><td><a href="https://arxiv.org/pdf/2601.01561">AIMS: An Adaptive Integration of Multi-Sensor Measurements for Quadrupedal Robot Localization</a><p>本文针对四足机器人在狭长隧道类退化环境中LiDAR几何约束弱、传统融合易累积运动估计误差的问题，提出AIMS自适应LiDAR-IMU-腿式里程计融合定位方法。<br>
◆ 方法在误差状态卡尔曼滤波框架下，将LiDAR与腿式里程计测量同IMU状态预测相融合。<br>
◆ 核心创新在于基于在线退化感知可靠性评估自适应调整测量噪声协方差矩阵。<br>
◆ 该机制使融合权重随环境退化程度动态变化，提升弱几何约束下的鲁棒性。<br>
◆ 在狭长走廊环境实验中，定位精度与鲁棒性均优于现有先进方法。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.01.24</td><td><a href="https://arxiv.org/pdf/2601.15946">Accurate Calibration and Robust LiDAR-Inertial Odometry for Spinning Actuated LiDAR Systems</a> · <a href="https://github.com/zijiechenrobotics/lm_calibr">代码</a><details><summary>摘要</summary>论文针对旋转驱动激光雷达系统标定参数化依赖安装构型、通用性差以及扫描无特征区域时定位鲁棒性不足的问题，提出基于Denavit-Hartenberg约定的无靶标激光雷达-电机标定方法LM-Calibr与环境自适应激光雷达惯性里程计EVA-LIO。<br>
◆ LM-Calibr基于DH约定统一参数化，支持多种安装构型的激光雷达-电机系统标定，无需特定靶标。<br>
◆ 实验表明LM-Calibr在不同场景、安装角度和初始值下均具有较高精度与收敛性。<br>
◆ EVA-LIO根据空间尺度自适应选择降采样率和地图分辨率，提升定位鲁棒性。<br>
◆ 该自适应机制使执行器能以最大速度运行，在增强扫描完整性的同时保证激光雷达短暂扫描无特征区域时的稳健定位。<br>
◆ 论文开源了代码与硬件设计，并提供了演示视频。</details></td></tr>
<tr><td>2026.01.18</td><td><a href="https://arxiv.org/pdf/2601.12377">R-VoxelMap: Accurate Voxel Mapping with Recursive Plane Fitting for Online LiDAR Odometry</a><details><summary>摘要</summary>本文针对现有体素建图方法因离群点导致平面参数偏差、大平面过分割及跨物理平面错误合并的问题，提出R-VoxelMap，一种基于几何驱动递归平面拟合策略的精确体素建图方法，以提升在线LiDAR里程计的定位精度。<br>
◆ 采用基于离群点检测与复用流程的几何驱动递归构建策略，在每个体素内先用RANSAC拟合精确平面并分离离群点。<br>
◆ 将剩余离群点传播至八叉树更深层级进行递归处理，确保环境表示的细节完整性。<br>
◆ 设计基于点分布的有效性检查算法，防止不同物理平面之间的错误合并。<br>
◆ 在多个开源LiDAR（惯性）SLAM数据集上的大量实验表明，该方法定位精度优于其他先进方法，且效率与内存占用相当。</details></td></tr>
<tr><td>2026.01.13</td><td><a href="https://arxiv.org/pdf/2601.08977">Thermo-LIO: A Novel Multi-Sensor Integrated System for Structural Health Monitoring</a><details><summary>摘要</summary>针对传统二维热成像难以评估复杂几何、不可达区域及地下缺陷的问题，本文提出Thermo-LIO多传感器融合系统，将热成像与高分辨率LiDAR结合用于结构健康监测。<br>
◆ 开发热成像与LiDAR的多模态融合方法，实现多模态数据流的精确标定与同步，构建建筑温度分布的准确表征。<br>
◆ 将该融合方法与LiDAR惯性里程计（LIO）集成，实现大规模结构的全覆盖监测，支持巡检周期内温度变化与缺陷检测。<br>
◆ 通过桥梁和大厅建筑的案例实验验证，Thermo-LIO比传统方法更准确地检测细节热异常和结构缺陷。<br>
◆ 系统提升诊断精度、支持实时处理并扩大检测覆盖范围，凸显多模态传感器集成对大型土木基础设施SHM方法的重要作用。</details></td></tr>
<tr><td>2026.01.05</td><td><a href="https://arxiv.org/pdf/2512.19567">LIMOncello: Iterated Error-State Kalman Filter on the SGal(3) Manifold for Fast LiDAR-Inertial Odometry</a> · <a href="https://github.com/CPerezRuiz335/LIMOncello">代码</a><details><summary>摘要</summary>本文针对LiDAR惯性里程计在低可观测与几何稀疏环境下易漂移的问题，提出在SGal(3)流形上建模6自由度运动并采用迭代误差状态卡尔曼滤波后端的紧耦合方法LIMOncello。<br>
◆ 相比SO(3)×R^6表示，SGal(3)提供一致且数值稳定的离散时间传播模型，有助于抑制低可观测条件下的漂移。<br>
◆ 设计轻量级增量式i-Octree建图后端，更新更快、内存占用显著低于增量kd树类结构，且不依赖局部性受限的搜索启发式。<br>
◆ 在多个真实数据集上取得有竞争力的精度，并在几何稀疏环境中提升了鲁棒性。<br>
◆ 系统保持实时性能且内存增长稳定，并已开源为可扩展实现。</details></td></tr>
<tr><td>2026.01.04</td><td><a href="https://arxiv.org/pdf/2601.01561">AIMS: An Adaptive Integration of Multi-Sensor Measurements for Quadrupedal Robot Localization</a><details><summary>摘要</summary>本文针对四足机器人在狭长隧道类退化环境中LiDAR几何约束弱、传统融合易累积运动估计误差的问题，提出AIMS自适应LiDAR-IMU-腿式里程计融合定位方法。<br>
◆ 方法在误差状态卡尔曼滤波框架下，将LiDAR与腿式里程计测量同IMU状态预测相融合。<br>
◆ 核心创新在于基于在线退化感知可靠性评估自适应调整测量噪声协方差矩阵。<br>
◆ 该机制使融合权重随环境退化程度动态变化，提升弱几何约束下的鲁棒性。<br>
◆ 在狭长走廊环境实验中，定位精度与鲁棒性均优于现有先进方法。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-12">2025-12 · 3 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 3 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.12.26</td><td><a href="https://arxiv.org/pdf/2509.05723">Super-LIO: A Robust and Efficient LiDAR-Inertial Odometry System with a Compact Mapping Strategy</a> · <a href="https://github.com/Liansheng-Wang/Super-LIO.git">代码</a><p>本文针对资源受限平台上LiDAR惯性里程计计算与内存开销大的问题，提出Super-LIO系统，核心是一种紧凑的八叉体素地图结构与启发式KNN对应搜索策略。<br>
◆ 提出OctVox地图结构，每个体素限制为八个融合子体素，实现严格的点密度控制和地图更新时的增量去噪，结构简单高效且易集成到现有LIO框架。<br>
◆ 设计启发式引导的KNN策略HKNN，利用空间局部性加速对应关系搜索，进一步降低运行时间开销。<br>
◆ 在四个公开数据集和多个自采数据集共30余条序列上评估，覆盖X86和ARM平台，验证了系统的效率与鲁棒性。<br>
◆ 每帧处理速度比现有最优方法快约73%，同时消耗更少CPU资源，并保持有竞争力的精度。<br>
◆ 系统完全开源，可与多种LiDAR传感器和平台即插即用兼容。</p></td></tr>
<tr><td>2025.12.04</td><td><a href="https://arxiv.org/pdf/2512.05303">Seabed-to-Sky Mapping of Maritime Environments with a Dual Orthogonal SONAR and LiDAR Sensor Suite</a><p>论文针对海事环境水面上下态势感知中现有测绘方案依赖易受干扰的GNSS或昂贵测深声呐的问题，提出了一种GNSS无关的统一测绘系统，融合LiDAR-IMU与正交安装的双前视声呐，从自主水面艇生成一致的海底至天空地图。<br>
◆ 声学方面，将正交宽孔径融合扩展到任意声呐间平移，支持异构非共位声呐模型，并从每个前视声呐提取前缘形成线扫描。<br>
◆ 测绘方面，修改LIO-SAM以在关键帧处及帧间通过运动插值位姿同时接入双目得到的3D声呐点和前缘线扫描，使稀疏声学更新持续贡献于单一因子图地图。<br>
◆ 在哥本哈根Belvederekanalen真实数据上验证，实现约2.65 Hz地图更新和约2.85 Hz里程计的实时运行。<br>
◆ 生成跨越空气-水领域的统一三维模型，证明了系统的可行性与一致性。</p></td></tr>
<tr><td>2025.12.04</td><td><a href="https://arxiv.org/pdf/2512.03397">Surfel-LIO: Fast LiDAR-Inertial Odometry with Pre-computed Surfels and Hierarchical Z-order Voxel Hashing</a> · <a href="https://github.com/93won/lidar_inertial_odometry">代码</a><p>针对LIO中最近邻搜索需检查多空间单元、平面参数每迭代重复计算的问题，提出Surfel-LIO，采用预计算surfel的分层体素结构实现高效对应检索。<br>
◆ 设计分层体素结构hVox并预计算surfel表示，无需运行时邻居枚举与平面拟合即可O(1)获取对应关系。<br>
◆ 结合Z-order曲线编码实现缓存友好的空间索引，提升数据访问效率。<br>
◆ 在M3DGR数据集上验证，处理速度显著快于近期先进方法，同时保持相当的状态估计精度。<br>
◆ 代码已公开，体现方法可复现性与实用价值。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.12.26</td><td><a href="https://arxiv.org/pdf/2509.05723">Super-LIO: A Robust and Efficient LiDAR-Inertial Odometry System with a Compact Mapping Strategy</a> · <a href="https://github.com/Liansheng-Wang/Super-LIO.git">代码</a><details><summary>摘要</summary>本文针对资源受限平台上LiDAR惯性里程计计算与内存开销大的问题，提出Super-LIO系统，核心是一种紧凑的八叉体素地图结构与启发式KNN对应搜索策略。<br>
◆ 提出OctVox地图结构，每个体素限制为八个融合子体素，实现严格的点密度控制和地图更新时的增量去噪，结构简单高效且易集成到现有LIO框架。<br>
◆ 设计启发式引导的KNN策略HKNN，利用空间局部性加速对应关系搜索，进一步降低运行时间开销。<br>
◆ 在四个公开数据集和多个自采数据集共30余条序列上评估，覆盖X86和ARM平台，验证了系统的效率与鲁棒性。<br>
◆ 每帧处理速度比现有最优方法快约73%，同时消耗更少CPU资源，并保持有竞争力的精度。<br>
◆ 系统完全开源，可与多种LiDAR传感器和平台即插即用兼容。</details></td></tr>
<tr><td>2025.12.04</td><td><a href="https://arxiv.org/pdf/2512.05303">Seabed-to-Sky Mapping of Maritime Environments with a Dual Orthogonal SONAR and LiDAR Sensor Suite</a><details><summary>摘要</summary>论文针对海事环境水面上下态势感知中现有测绘方案依赖易受干扰的GNSS或昂贵测深声呐的问题，提出了一种GNSS无关的统一测绘系统，融合LiDAR-IMU与正交安装的双前视声呐，从自主水面艇生成一致的海底至天空地图。<br>
◆ 声学方面，将正交宽孔径融合扩展到任意声呐间平移，支持异构非共位声呐模型，并从每个前视声呐提取前缘形成线扫描。<br>
◆ 测绘方面，修改LIO-SAM以在关键帧处及帧间通过运动插值位姿同时接入双目得到的3D声呐点和前缘线扫描，使稀疏声学更新持续贡献于单一因子图地图。<br>
◆ 在哥本哈根Belvederekanalen真实数据上验证，实现约2.65 Hz地图更新和约2.85 Hz里程计的实时运行。<br>
◆ 生成跨越空气-水领域的统一三维模型，证明了系统的可行性与一致性。</details></td></tr>
<tr><td>2025.12.04</td><td><a href="https://arxiv.org/pdf/2512.03397">Surfel-LIO: Fast LiDAR-Inertial Odometry with Pre-computed Surfels and Hierarchical Z-order Voxel Hashing</a> · <a href="https://github.com/93won/lidar_inertial_odometry">代码</a><details><summary>摘要</summary>针对LIO中最近邻搜索需检查多空间单元、平面参数每迭代重复计算的问题，提出Surfel-LIO，采用预计算surfel的分层体素结构实现高效对应检索。<br>
◆ 设计分层体素结构hVox并预计算surfel表示，无需运行时邻居枚举与平面拟合即可O(1)获取对应关系。<br>
◆ 结合Z-order曲线编码实现缓存友好的空间索引，提升数据访问效率。<br>
◆ 在M3DGR数据集上验证，处理速度显著快于近期先进方法，同时保持相当的状态估计精度。<br>
◆ 代码已公开，体现方法可复现性与实用价值。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-11">2025-11 · 9 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 9 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.11.27</td><td><a href="https://arxiv.org/pdf/2505.16726">D-LIO: 6DoF Direct LiDAR-Inertial Odometry based on Simultaneous Truncated Distance Field Mapping</a><p>本文针对6DoF激光雷达惯性里程计中需选择与跟踪特征、流程复杂的问题，提出基于截断距离场同步建图的直接法D-LIO。<br>
◆ 提出Fast-TDF截断距离场表示方法，可在点附近以连续表示在线处理原始3D激光数据，无需特征选择与跟踪。<br>
◆ 将点云配准建模为非线性优化过程，简化里程计流程，并能泛化到多种场景。<br>
◆ 同步生成环境的高精度截断距离场地图，且地图更新为常数时间，与地图规模无关。<br>
◆ 在公开的空中与地面数据集上测试，并与主流里程计方法对比，精度达到相同或更优水平。<br>
◆ 额外提供可在线生成的距离场表示，可用于规划与避障等机器人任务，代码已公开。</p></td></tr>
<tr><td>2025.11.20</td><td><a href="https://arxiv.org/pdf/2511.16091">Rad-GS: Radar-Vision Integration for 3D Gaussian Splatting SLAM in Outdoor Environments</a><p>Rad-GS针对公里级户外环境下4D毫米波雷达与相机融合的3D高斯SLAM问题，提出以3D高斯为可微空间表示、结合原始雷达点云与多普勒信息及几何增强点云引导动态物体掩码的方法。<br>
◆ 利用原始雷达点云的多普勒信息和几何增强点云，在同步图像中引导动态物体掩码，减少渲染伪影并提升定位精度。<br>
◆ 引入非同步图像帧对3D高斯表示进行全局优化，增强纹理一致性和新视角合成保真度。<br>
◆ 设计全局八叉树结构配合定向高斯基元管理策略，抑制噪声并显著降低大规模环境中的内存消耗。<br>
◆ 实验与消融研究表明，Rad-GS性能可与基于相机或LiDAR输入的传统3D高斯方法相当，验证了4D毫米波雷达用于鲁棒户外建图的可行性。<br>
◆ 公里级真实场景重建验证了Rad-GS在大规模场景重建中的应用潜力。</p></td></tr>
<tr><td>2025.11.17</td><td><a href="https://arxiv.org/pdf/2511.13985">LIO-MARS: Non-uniform Continuous-time Trajectories for Real-time LiDAR-Inertial-Odometry</a><p>本文针对自主机器人实时感知需求，提出LIO-MARS——一种基于连续时间B样条轨迹的激光雷达惯性里程计，通过联合对齐多分辨率面元地图与高斯混合模型来解决实时鲁棒定位问题。<br>
◆ 提出非均匀时间节点放置的扫描窗口策略，在不引入额外扫描延迟的前提下保证整条轨迹的连续性。<br>
◆ 利用克罗内克和与克罗内克积加速协方差与高斯混合模型的关键计算，计算速度提升3.3倍。<br>
◆ 采用无迹变换对面元进行去畸变，并通过扫描内分段划分促进样条优化过程中的运动补偿。<br>
◆ 引入相对位姿与预积分IMU伪测量的互补软约束，进一步提升系统的鲁棒性与精度。<br>
◆ 在手持、地面和空中平台等多种数据集上的大量评估表明，LIO-MARS相比近期LIO系统达到了当前最优的定位质量。</p></td></tr>
<tr><td>2025.11.14</td><td><a href="https://arxiv.org/pdf/2511.11845">Autonomous Underwater Cognitive System for Adaptive Navigation: A SLAM-Integrated Cognitive Architecture</a><p>本文针对深海探测中动态水下环境易出现定向迷失、通信中断和导航失效的问题，提出将SLAM与基于Soar的认知架构相融合的自主水下认知系统AUCS以实现自适应导航。<br>
◆ 系统融合SONAR、LiDAR、IMU和DVL多传感器数据，并与感知、注意、规划、学习等认知推理模块结合。<br>
◆ 相较于传统SLAM，AUCS引入语义理解、自适应传感器管理和基于记忆的学习，可区分动态与静态目标。<br>
◆ 该机制有效减少错误回环检测，提升长期地图一致性。<br>
◆ 架构构成完整的感知—认知—行动—学习闭环，使水下航行器能够自主感知、推理并智能适应环境。<br>
◆ 为下一代认知潜水系统奠定基础，提升深海探索的安全性、可靠性与自主性。</p></td></tr>
<tr><td>2025.11.12</td><td><a href="https://arxiv.org/pdf/2511.09142">LODESTAR: Degeneracy-Aware LiDAR-Inertial Odometry with Adaptive Schmidt-Kalman Filter and Data Exploitation</a><p>本文针对长走廊、高空飞行等LiDAR测量不均衡或稀疏导致的退化环境下LIO状态估计病态问题，提出LODESTAR方法，通过退化感知自适应Schmidt-Kalman滤波（DA-ASKF）与退化感知数据利用（DA-DE）两个模块解决退化问题。<br>
◆ DA-ASKF采用滑动窗口利用历史状态和测量作为额外约束，引入退化感知滑动模式根据退化程度自适应将状态分类为活跃或固定。<br>
◆ 通过Schmidt-Kalman更新部分优化活跃状态并保留固定状态，固定状态以其协方差影响活跃状态更新，充当参考锚点（lodestar）。<br>
◆ DA-DE根据局部可定位性贡献和雅可比矩阵条件数，剪除活跃状态中信息量较少的测量，并选择性利用固定状态的测量。<br>
◆ DA-ASKF实现退化感知的约束优化并缓解测量稀疏，DA-DE解决测量不均衡问题。<br>
◆ 实验表明LODESTAR在多种退化条件下于精度和鲁棒性上优于现有LiDAR里程计方法及退化感知模块。</p></td></tr>
<tr><td>2025.11.10</td><td><a href="https://arxiv.org/pdf/2511.06749">Semi-distributed Cross-modal Air-Ground Relative Localization</a> · <a href="https://github.com/Ascbpiac/cross-model-relative-localization.git">代码</a><p>本文针对现有机器人相对定位方法受限于同构传感器配置且与全局状态估计紧耦合的问题，提出一种半分布式跨模态空地相对定位框架，使无人机与地面车各自独立运行SLAM并利用深度学习关键点与全局描述子实现解耦的相对定位。<br>
◆ 地面车融合激光雷达、相机与IMU执行局部光束法平差，采用稀疏关键点优化并分两阶段求解相机位姿与空地相对位姿。<br>
◆ 设计基于深度学习描述子的增量式回环检测算法，高效维护与检索关键帧以保持定位一致性。<br>
◆ 仅传输关键点像素及其描述子而非图像或点云，将通信带宽约束在0.3 Mbps以内。<br>
◆ 实验结果表明该方法在定位精度与效率上均优于传统多机器人SLAM方案，兼具灵活性与准确性。</p></td></tr>
<tr><td>2025.11.09</td><td><a href="https://arxiv.org/pdf/2511.06397">Whole-Body Control With Terrain Estimation of A 6-DoF Wheeled Bipedal Robot</a><p>本文针对6自由度轮腿双足机器人因忽略腿部动力学而限制运动潜力、以及不平地形通过性差的问题，提出完整动力学模型与带地形估计的全身控制框架。<br>
◆ 建立含闭链动力学与基于估计地面法向量的地面接触模型的完整动力学模型。<br>
◆ 采用激光雷达惯性里程计框架与改进主成分分析进行地形估计。<br>
◆ 任务控制器分别用PD控制律实现位姿控制、用LQR实现基于质心动力学的平衡控制。<br>
◆ 采用分层优化方法求解全身控制问题。<br>
◆ 仿真与实物实验验证了地形估计算法的性能，并证明其鲁棒性与穿越不平地形的能力。</p></td></tr>
<tr><td>2025.11.03</td><td><a href="https://arxiv.org/pdf/2511.01379">CM-LIUW-Odometry: Robust and High-Precision LiDAR-Inertial-UWB-Wheel Odometry for Extreme Degradation Coal Mine Tunnels</a><p>本文针对无GPS、长距离特征稀疏巷道等极端退化煤矿环境下SLAM精度与鲁棒性不足的问题，提出基于迭代误差状态卡尔曼滤波的多模态CM-LIUW-Odometry框架。<br>
◆ 将激光惯性里程计与UWB绝对定位约束紧耦合，使SLAM系统与全局坐标系对齐，解决无GPS场景下的绝对地理参考问题。<br>
◆ 通过紧耦合方式融合轮式里程计，并引入非完整约束（NHC）和车辆杠杆臂补偿，提升UWB测量范围外的定位性能。<br>
◆ 设计自适应运动模式切换机制，依据UWB测量范围和环境退化程度动态调整机器人运动模式。<br>
◆ 真实地下煤矿实验表明该方法在精度和鲁棒性上均优于现有先进方法。<br>
◆ 开源代码以惠及机器人社区。</p></td></tr>
<tr><td>2025.11.03</td><td><a href="https://arxiv.org/pdf/2511.01186">LiDAR-VGGT: Cross-Modal Coarse-to-Fine Fusion for Globally Consistent and Metric-Scale Dense Mapping</a><p>本文针对LIVO对相互标定敏感、VGGT缺乏度量尺度且难以扩展到大场景的问题，提出LiDAR-VGGT框架，将LiDAR惯性里程计与VGGT模型通过由粗到精的两阶段融合紧密耦合。<br>
◆ 提出预融合模块，通过稳健的初始化细化，在每个会话内高效估计VGGT位姿和具有粗略度量尺度的点云。<br>
◆ 提出后融合模块，增强跨模态3D相似变换，并利用基于包围盒的正则化，减少LiDAR与相机视场不一致导致的尺度畸变。<br>
◆ 在两阶段粗到精流水线中实现LiDAR惯性里程计与VGGT的紧密耦合，兼顾全局一致性与度量尺度。<br>
◆ 在多个数据集上的实验表明，该方法能生成稠密、全局一致的彩色点云，性能优于基于VGGT的方法和LIVO基线。<br>
◆ 发布了新颖的彩色点云评估工具包，并将开源。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.11.27</td><td><a href="https://arxiv.org/pdf/2505.16726">D-LIO: 6DoF Direct LiDAR-Inertial Odometry based on Simultaneous Truncated Distance Field Mapping</a><details><summary>摘要</summary>本文针对6DoF激光雷达惯性里程计中需选择与跟踪特征、流程复杂的问题，提出基于截断距离场同步建图的直接法D-LIO。<br>
◆ 提出Fast-TDF截断距离场表示方法，可在点附近以连续表示在线处理原始3D激光数据，无需特征选择与跟踪。<br>
◆ 将点云配准建模为非线性优化过程，简化里程计流程，并能泛化到多种场景。<br>
◆ 同步生成环境的高精度截断距离场地图，且地图更新为常数时间，与地图规模无关。<br>
◆ 在公开的空中与地面数据集上测试，并与主流里程计方法对比，精度达到相同或更优水平。<br>
◆ 额外提供可在线生成的距离场表示，可用于规划与避障等机器人任务，代码已公开。</details></td></tr>
<tr><td>2025.11.20</td><td><a href="https://arxiv.org/pdf/2511.16091">Rad-GS: Radar-Vision Integration for 3D Gaussian Splatting SLAM in Outdoor Environments</a><details><summary>摘要</summary>Rad-GS针对公里级户外环境下4D毫米波雷达与相机融合的3D高斯SLAM问题，提出以3D高斯为可微空间表示、结合原始雷达点云与多普勒信息及几何增强点云引导动态物体掩码的方法。<br>
◆ 利用原始雷达点云的多普勒信息和几何增强点云，在同步图像中引导动态物体掩码，减少渲染伪影并提升定位精度。<br>
◆ 引入非同步图像帧对3D高斯表示进行全局优化，增强纹理一致性和新视角合成保真度。<br>
◆ 设计全局八叉树结构配合定向高斯基元管理策略，抑制噪声并显著降低大规模环境中的内存消耗。<br>
◆ 实验与消融研究表明，Rad-GS性能可与基于相机或LiDAR输入的传统3D高斯方法相当，验证了4D毫米波雷达用于鲁棒户外建图的可行性。<br>
◆ 公里级真实场景重建验证了Rad-GS在大规模场景重建中的应用潜力。</details></td></tr>
<tr><td>2025.11.17</td><td><a href="https://arxiv.org/pdf/2511.13985">LIO-MARS: Non-uniform Continuous-time Trajectories for Real-time LiDAR-Inertial-Odometry</a><details><summary>摘要</summary>本文针对自主机器人实时感知需求，提出LIO-MARS——一种基于连续时间B样条轨迹的激光雷达惯性里程计，通过联合对齐多分辨率面元地图与高斯混合模型来解决实时鲁棒定位问题。<br>
◆ 提出非均匀时间节点放置的扫描窗口策略，在不引入额外扫描延迟的前提下保证整条轨迹的连续性。<br>
◆ 利用克罗内克和与克罗内克积加速协方差与高斯混合模型的关键计算，计算速度提升3.3倍。<br>
◆ 采用无迹变换对面元进行去畸变，并通过扫描内分段划分促进样条优化过程中的运动补偿。<br>
◆ 引入相对位姿与预积分IMU伪测量的互补软约束，进一步提升系统的鲁棒性与精度。<br>
◆ 在手持、地面和空中平台等多种数据集上的大量评估表明，LIO-MARS相比近期LIO系统达到了当前最优的定位质量。</details></td></tr>
<tr><td>2025.11.14</td><td><a href="https://arxiv.org/pdf/2511.11845">Autonomous Underwater Cognitive System for Adaptive Navigation: A SLAM-Integrated Cognitive Architecture</a><details><summary>摘要</summary>本文针对深海探测中动态水下环境易出现定向迷失、通信中断和导航失效的问题，提出将SLAM与基于Soar的认知架构相融合的自主水下认知系统AUCS以实现自适应导航。<br>
◆ 系统融合SONAR、LiDAR、IMU和DVL多传感器数据，并与感知、注意、规划、学习等认知推理模块结合。<br>
◆ 相较于传统SLAM，AUCS引入语义理解、自适应传感器管理和基于记忆的学习，可区分动态与静态目标。<br>
◆ 该机制有效减少错误回环检测，提升长期地图一致性。<br>
◆ 架构构成完整的感知—认知—行动—学习闭环，使水下航行器能够自主感知、推理并智能适应环境。<br>
◆ 为下一代认知潜水系统奠定基础，提升深海探索的安全性、可靠性与自主性。</details></td></tr>
<tr><td>2025.11.12</td><td><a href="https://arxiv.org/pdf/2511.09142">LODESTAR: Degeneracy-Aware LiDAR-Inertial Odometry with Adaptive Schmidt-Kalman Filter and Data Exploitation</a><details><summary>摘要</summary>本文针对长走廊、高空飞行等LiDAR测量不均衡或稀疏导致的退化环境下LIO状态估计病态问题，提出LODESTAR方法，通过退化感知自适应Schmidt-Kalman滤波（DA-ASKF）与退化感知数据利用（DA-DE）两个模块解决退化问题。<br>
◆ DA-ASKF采用滑动窗口利用历史状态和测量作为额外约束，引入退化感知滑动模式根据退化程度自适应将状态分类为活跃或固定。<br>
◆ 通过Schmidt-Kalman更新部分优化活跃状态并保留固定状态，固定状态以其协方差影响活跃状态更新，充当参考锚点（lodestar）。<br>
◆ DA-DE根据局部可定位性贡献和雅可比矩阵条件数，剪除活跃状态中信息量较少的测量，并选择性利用固定状态的测量。<br>
◆ DA-ASKF实现退化感知的约束优化并缓解测量稀疏，DA-DE解决测量不均衡问题。<br>
◆ 实验表明LODESTAR在多种退化条件下于精度和鲁棒性上优于现有LiDAR里程计方法及退化感知模块。</details></td></tr>
<tr><td>2025.11.10</td><td><a href="https://arxiv.org/pdf/2511.06749">Semi-distributed Cross-modal Air-Ground Relative Localization</a> · <a href="https://github.com/Ascbpiac/cross-model-relative-localization.git">代码</a><details><summary>摘要</summary>本文针对现有机器人相对定位方法受限于同构传感器配置且与全局状态估计紧耦合的问题，提出一种半分布式跨模态空地相对定位框架，使无人机与地面车各自独立运行SLAM并利用深度学习关键点与全局描述子实现解耦的相对定位。<br>
◆ 地面车融合激光雷达、相机与IMU执行局部光束法平差，采用稀疏关键点优化并分两阶段求解相机位姿与空地相对位姿。<br>
◆ 设计基于深度学习描述子的增量式回环检测算法，高效维护与检索关键帧以保持定位一致性。<br>
◆ 仅传输关键点像素及其描述子而非图像或点云，将通信带宽约束在0.3 Mbps以内。<br>
◆ 实验结果表明该方法在定位精度与效率上均优于传统多机器人SLAM方案，兼具灵活性与准确性。</details></td></tr>
<tr><td>2025.11.09</td><td><a href="https://arxiv.org/pdf/2511.06397">Whole-Body Control With Terrain Estimation of A 6-DoF Wheeled Bipedal Robot</a><details><summary>摘要</summary>本文针对6自由度轮腿双足机器人因忽略腿部动力学而限制运动潜力、以及不平地形通过性差的问题，提出完整动力学模型与带地形估计的全身控制框架。<br>
◆ 建立含闭链动力学与基于估计地面法向量的地面接触模型的完整动力学模型。<br>
◆ 采用激光雷达惯性里程计框架与改进主成分分析进行地形估计。<br>
◆ 任务控制器分别用PD控制律实现位姿控制、用LQR实现基于质心动力学的平衡控制。<br>
◆ 采用分层优化方法求解全身控制问题。<br>
◆ 仿真与实物实验验证了地形估计算法的性能，并证明其鲁棒性与穿越不平地形的能力。</details></td></tr>
<tr><td>2025.11.03</td><td><a href="https://arxiv.org/pdf/2511.01379">CM-LIUW-Odometry: Robust and High-Precision LiDAR-Inertial-UWB-Wheel Odometry for Extreme Degradation Coal Mine Tunnels</a><details><summary>摘要</summary>本文针对无GPS、长距离特征稀疏巷道等极端退化煤矿环境下SLAM精度与鲁棒性不足的问题，提出基于迭代误差状态卡尔曼滤波的多模态CM-LIUW-Odometry框架。<br>
◆ 将激光惯性里程计与UWB绝对定位约束紧耦合，使SLAM系统与全局坐标系对齐，解决无GPS场景下的绝对地理参考问题。<br>
◆ 通过紧耦合方式融合轮式里程计，并引入非完整约束（NHC）和车辆杠杆臂补偿，提升UWB测量范围外的定位性能。<br>
◆ 设计自适应运动模式切换机制，依据UWB测量范围和环境退化程度动态调整机器人运动模式。<br>
◆ 真实地下煤矿实验表明该方法在精度和鲁棒性上均优于现有先进方法。<br>
◆ 开源代码以惠及机器人社区。</details></td></tr>
<tr><td>2025.11.03</td><td><a href="https://arxiv.org/pdf/2511.01186">LiDAR-VGGT: Cross-Modal Coarse-to-Fine Fusion for Globally Consistent and Metric-Scale Dense Mapping</a><details><summary>摘要</summary>本文针对LIVO对相互标定敏感、VGGT缺乏度量尺度且难以扩展到大场景的问题，提出LiDAR-VGGT框架，将LiDAR惯性里程计与VGGT模型通过由粗到精的两阶段融合紧密耦合。<br>
◆ 提出预融合模块，通过稳健的初始化细化，在每个会话内高效估计VGGT位姿和具有粗略度量尺度的点云。<br>
◆ 提出后融合模块，增强跨模态3D相似变换，并利用基于包围盒的正则化，减少LiDAR与相机视场不一致导致的尺度畸变。<br>
◆ 在两阶段粗到精流水线中实现LiDAR惯性里程计与VGGT的紧密耦合，兼顾全局一致性与度量尺度。<br>
◆ 在多个数据集上的实验表明，该方法能生成稠密、全局一致的彩色点云，性能优于基于VGGT的方法和LIVO基线。<br>
◆ 发布了新颖的彩色点云评估工具包，并将开源。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-10">2025-10 · 9 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 9 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.10.30</td><td><a href="https://arxiv.org/pdf/2510.26358">AgriGS-SLAM: Orchard Mapping Across Seasons via Multi-View Gaussian Splatting SLAM</a><p>本文针对果园行间结构重复、季节外观变化和风致叶片运动下的实时三维感知难题，提出融合直接LiDAR里程计与回环检测、多相机3D高斯泼溅渲染的视觉-激光SLAM框架AgriGS-SLAM。<br>
◆ 采用互补视角批量光栅化，在遮挡条件下恢复果园结构，并通过关键帧间统一的梯度驱动地图生命周期管理保留细节、约束内存。<br>
◆ 引入基于概率的LiDAR深度一致性项，经相机投影反向传播来优化位姿，增强几何与外观的耦合。<br>
◆ 在苹果园和梨园休眠期、花期、采收期实地部署，采用标准化轨迹协议同时评估训练视角与新视角合成，以降低3DGS过拟合。<br>
◆ 跨季节、跨站点实验表明，该方法比近期先进3DGS-SLAM基线重建更清晰稳定、轨迹更平稳，并保持拖拉机上的实时性能。<br>
◆ 该框架可推广至其他需要鲁棒多模态感知的室外场景。</p></td></tr>
<tr><td>2025.10.26</td><td><a href="https://arxiv.org/pdf/2510.22669">LVD-GS: Gaussian Splatting SLAM for Dynamic Scenes via Hierarchical Explicit-Implicit Representation Collaboration Rendering</a><p>针对现有3D高斯泼溅SLAM因依赖单一表征而在大规模动态户外场景中性能受限、位姿误差累积和尺度模糊的问题，本文提出LVD-GS，一种新型激光雷达-视觉3D高斯泼溅SLAM系统。<br>
◆ 受人类思维链信息探寻过程启发，提出层次化协同表征模块，实现显式与隐式表征的相互增强以优化建图，有效缓解尺度漂移并提升重建鲁棒性。<br>
◆ 提出联合动态建模模块，在DINO-Depth特征的不确定性估计引导下，融合开放世界分割与隐式残差约束，生成细粒度动态掩码以消除动态物体影响。<br>
◆ 在KITTI、nuScenes及自采集数据集上的大量实验表明，该方法相比现有方法达到最先进的性能表现。</p></td></tr>
<tr><td>2025.10.25</td><td><a href="https://arxiv.org/pdf/2510.22313">Breaking the Static Assumption: A Dynamic-Aware LIO Framework Via Spatio-Temporal Normal Analysis</a> · <a href="https://github.com/thisparticle/btsa">代码</a><p>本文针对动态环境下传统LIO因静态世界假设而失效的问题，提出将动态感知直接融入点云配准过程的动态感知LIO框架，通过时空法线分析打破定位与动态识别之间的循环依赖。<br>
◆ 提出一种新颖的动态感知迭代最近点算法，利用时空法线分析在配准过程中直接识别动态点，避免了对预建静态地图的依赖。<br>
◆ 引入高效的空间一致性验证方法，增强静态地图构建的可靠性，解决了动态物体主导场景下静态特征难以准确提取的难题。<br>
◆ 在几何结构稀疏的挑战性动态环境中进行实验评估，相比现有最先进LIO系统取得显著性能提升。<br>
◆ 开源了代码与数据集，为动态LIO研究提供了可复现的基准资源。</p></td></tr>
<tr><td>2025.10.17</td><td><a href="https://arxiv.org/pdf/2510.15220">LVI-Q: Robust LiDAR-Visual-Inertial-Kinematic Odometry for Quadruped Robots Using Tightly-Coupled and Efficient Alternating Optimization</a><p>本文针对四足机器人在复杂动态环境中因融合策略不当导致估计漂移的问题，提出一种融合相机、激光雷达、IMU与关节编码器的鲁棒LiDAR-视觉-惯性-运动学里程计系统LVI-Q，采用紧耦合且高效的交替优化框架。<br>
◆ 系统根据传感器测量可用性，交替运行基于优化的视觉-惯性-运动学里程计VIKO与基于滤波的激光-惯性-运动学里程计LIKO。<br>
◆ VIKO引入足端预积分技术，并在滑动窗口优化中利用超像素簇实现鲁棒的激光-视觉深度一致性约束。<br>
◆ LIKO融合足部运动学信息，在误差状态迭代卡尔曼滤波中采用点到平面残差进行位姿估计。<br>
◆ 通过多传感器紧耦合与交替优化设计，提升了融合策略的适应性与计算效率。<br>
◆ 在公开数据集和长期数据集上的实验表明，该系统相比其他传感器融合SLAM算法具有更鲁棒的位姿估计性能。</p></td></tr>
<tr><td>2025.10.15</td><td><a href="https://arxiv.org/pdf/2510.13287">DAMM-LOAM: Degeneracy Aware Multi-Metric LiDAR Odometry and Mapping</a><p>针对稀疏特征、重复几何结构和高频运动导致6-DOF位姿估计退化的问题，论文提出仅依赖激光雷达的退化感知多度量里程计与建图模块DAMM-LOAM。<br>
◆ 基于表面法线与邻域分析将点云分类为地面、墙壁、屋顶、边缘和非平面点，提升对应关系与建图精度。<br>
◆ 提出基于退化程度的加权最小二乘ICP算法，实现更准确的里程计位姿估计。<br>
◆ 引入基于Scan Context的后端，支持鲁棒的闭环检测。<br>
◆ 实验表明该方法在长走廊等室内环境中显著提升了里程计精度。</p></td></tr>
<tr><td>2025.10.12</td><td><a href="https://arxiv.org/pdf/2509.08069">SVN-ICP: Uncertainty Estimation of ICP-based LiDAR Odometry using Stein Variational Newton</a><p>本文针对LiDAR退化环境下ICP位姿估计不确定性难以准确建模的问题，提出SVN-ICP方法，将流形上的Stein变分牛顿法引入ICP框架以实现位姿与噪声参数的联合推断。<br>
◆ 方法核心是在Stein变分推断框架下用粒子近似后验分布，从而无需显式噪声建模或人工调参。<br>
◆ 该算法专为多传感器系统中LiDAR里程计融合设计，可同时输出准确位姿估计和一致的噪声参数推断。<br>
◆ 实验中将SVN-ICP集成到简单的误差状态卡尔曼滤波器中与IMU融合，并在涵盖多种环境和机器人类型的数据集上验证。<br>
◆ 实验结果表明该方法在挑战性场景下优于现有最优方法，并能提供可靠的不确定性估计。</p></td></tr>
<tr><td>2025.10.10</td><td><a href="https://arxiv.org/pdf/2509.09509">SMapper: A Multi-Modal Data Acquisition Platform for SLAM Benchmarking</a> · <a href="https://snt-arg.github.io/smapper_docs">代码</a><p>本文针对现有SLAM数据集在传感模态、环境多样性和硬件可复现性方面的不足，提出开源多传感器采集平台SMapper及其配套数据集SMapper-light。<br>
◆ 平台集成同步LiDAR、多相机与惯性传感，并配套标定与同步管线实现多模态精确时空对齐。<br>
◆ 采用开放可复现硬件设计，支持手持与机器人搭载两种采集场景，便于研究者扩展与复现实验。<br>
◆ 发布SMapper-light公开数据集，涵盖室内外代表性序列，含紧同步多模态数据、亚厘米级精度的离线LiDAR SLAM真值轨迹及稠密三维重建。<br>
◆ 基于该数据集对主流LiDAR与视觉SLAM框架进行了基准测试，验证了平台的实用性。<br>
◆ 项目文档、源码、CAD模型与数据集链接均已公开，为SLAM算法开发、评估与可复现性研究提供基础支撑。</p></td></tr>
<tr><td>2025.10.06</td><td><a href="https://arxiv.org/pdf/2510.04612">OKVIS2-X: Open Keyframe-based Visual-Inertial SLAM Configurable with Dense Depth or LiDAR, and GNSS</a><p>针对移动机器人对高精度状态估计与大范围可用地图的需求，本文提出OKVIS2-X，一个实时、可扩展的多传感器SLAM系统，采用稠密体素占据地图表示并统一集成视觉、惯性、深度、LiDAR与GNSS测量。<br>
◆ 创新性地倡导在使用深度或测距传感器时采用稠密体素地图表示，而非稀疏特征地图，从而直接生成可用于自主导航的全局一致地图。<br>
◆ 提出高效子图策略，通过地图对齐因子将估计器与子图紧耦合，使系统可扩展至长达9公里的大规模环境。<br>
◆ 支持在线标定相机外参，进一步提升估计精度，并统一融合视觉、惯性、实测或学习深度、LiDAR及GNSS等多种模态。<br>
◆ 在EuRoC数据集上取得优于现有方法的最高轨迹精度，在Hilti22纯视觉惯性基准中超越所有对比系统。<br>
◆ 在LiDAR版本中表现具有竞争力，并在VBR数据集多样化的超大尺度序列上展示了最先进的精度。</p></td></tr>
<tr><td>2025.10.03</td><td><a href="https://arxiv.org/pdf/2406.17249">SlideSLAM: Sparse, Lightweight, Decentralized Metric-Semantic SLAM for Multi-Robot Navigation</a> · <a href="https://github.com/KumarRobotics/SLIDE_SLAM">代码</a><p>本文针对多机器人协同导航中实时去中心化度量-语义SLAM问题，提出融合数据驱动实例分割前端与自定义后端优化的框架，实现异构机器人团队协作构建基于物体的度量-语义地图。<br>
◆ 前端支持RGBD相机或LiDAR的实例分割，后端联合优化机器人轨迹与物体地标。<br>
◆ 设计语义驱动的场景识别算法，利用物体级地图的信息量与视角不变性实现机器人间回环检测。<br>
◆ 通信模块跟踪各机器人观测信息，在通信链路可用时实现多机器人信息融合。<br>
◆ 框架支持机器人机载实时去中心化运行，已集成三种空中与地面平台，并通过室内外实验、公开数据集基准及现有方法对比验证有效性。<br>
◆ 框架已开源，适用于单智能体与多机器人实时度量-语义SLAM应用。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.10.30</td><td><a href="https://arxiv.org/pdf/2510.26358">AgriGS-SLAM: Orchard Mapping Across Seasons via Multi-View Gaussian Splatting SLAM</a><details><summary>摘要</summary>本文针对果园行间结构重复、季节外观变化和风致叶片运动下的实时三维感知难题，提出融合直接LiDAR里程计与回环检测、多相机3D高斯泼溅渲染的视觉-激光SLAM框架AgriGS-SLAM。<br>
◆ 采用互补视角批量光栅化，在遮挡条件下恢复果园结构，并通过关键帧间统一的梯度驱动地图生命周期管理保留细节、约束内存。<br>
◆ 引入基于概率的LiDAR深度一致性项，经相机投影反向传播来优化位姿，增强几何与外观的耦合。<br>
◆ 在苹果园和梨园休眠期、花期、采收期实地部署，采用标准化轨迹协议同时评估训练视角与新视角合成，以降低3DGS过拟合。<br>
◆ 跨季节、跨站点实验表明，该方法比近期先进3DGS-SLAM基线重建更清晰稳定、轨迹更平稳，并保持拖拉机上的实时性能。<br>
◆ 该框架可推广至其他需要鲁棒多模态感知的室外场景。</details></td></tr>
<tr><td>2025.10.26</td><td><a href="https://arxiv.org/pdf/2510.22669">LVD-GS: Gaussian Splatting SLAM for Dynamic Scenes via Hierarchical Explicit-Implicit Representation Collaboration Rendering</a><details><summary>摘要</summary>针对现有3D高斯泼溅SLAM因依赖单一表征而在大规模动态户外场景中性能受限、位姿误差累积和尺度模糊的问题，本文提出LVD-GS，一种新型激光雷达-视觉3D高斯泼溅SLAM系统。<br>
◆ 受人类思维链信息探寻过程启发，提出层次化协同表征模块，实现显式与隐式表征的相互增强以优化建图，有效缓解尺度漂移并提升重建鲁棒性。<br>
◆ 提出联合动态建模模块，在DINO-Depth特征的不确定性估计引导下，融合开放世界分割与隐式残差约束，生成细粒度动态掩码以消除动态物体影响。<br>
◆ 在KITTI、nuScenes及自采集数据集上的大量实验表明，该方法相比现有方法达到最先进的性能表现。</details></td></tr>
<tr><td>2025.10.25</td><td><a href="https://arxiv.org/pdf/2510.22313">Breaking the Static Assumption: A Dynamic-Aware LIO Framework Via Spatio-Temporal Normal Analysis</a> · <a href="https://github.com/thisparticle/btsa">代码</a><details><summary>摘要</summary>本文针对动态环境下传统LIO因静态世界假设而失效的问题，提出将动态感知直接融入点云配准过程的动态感知LIO框架，通过时空法线分析打破定位与动态识别之间的循环依赖。<br>
◆ 提出一种新颖的动态感知迭代最近点算法，利用时空法线分析在配准过程中直接识别动态点，避免了对预建静态地图的依赖。<br>
◆ 引入高效的空间一致性验证方法，增强静态地图构建的可靠性，解决了动态物体主导场景下静态特征难以准确提取的难题。<br>
◆ 在几何结构稀疏的挑战性动态环境中进行实验评估，相比现有最先进LIO系统取得显著性能提升。<br>
◆ 开源了代码与数据集，为动态LIO研究提供了可复现的基准资源。</details></td></tr>
<tr><td>2025.10.17</td><td><a href="https://arxiv.org/pdf/2510.15220">LVI-Q: Robust LiDAR-Visual-Inertial-Kinematic Odometry for Quadruped Robots Using Tightly-Coupled and Efficient Alternating Optimization</a><details><summary>摘要</summary>本文针对四足机器人在复杂动态环境中因融合策略不当导致估计漂移的问题，提出一种融合相机、激光雷达、IMU与关节编码器的鲁棒LiDAR-视觉-惯性-运动学里程计系统LVI-Q，采用紧耦合且高效的交替优化框架。<br>
◆ 系统根据传感器测量可用性，交替运行基于优化的视觉-惯性-运动学里程计VIKO与基于滤波的激光-惯性-运动学里程计LIKO。<br>
◆ VIKO引入足端预积分技术，并在滑动窗口优化中利用超像素簇实现鲁棒的激光-视觉深度一致性约束。<br>
◆ LIKO融合足部运动学信息，在误差状态迭代卡尔曼滤波中采用点到平面残差进行位姿估计。<br>
◆ 通过多传感器紧耦合与交替优化设计，提升了融合策略的适应性与计算效率。<br>
◆ 在公开数据集和长期数据集上的实验表明，该系统相比其他传感器融合SLAM算法具有更鲁棒的位姿估计性能。</details></td></tr>
<tr><td>2025.10.15</td><td><a href="https://arxiv.org/pdf/2510.13287">DAMM-LOAM: Degeneracy Aware Multi-Metric LiDAR Odometry and Mapping</a><details><summary>摘要</summary>针对稀疏特征、重复几何结构和高频运动导致6-DOF位姿估计退化的问题，论文提出仅依赖激光雷达的退化感知多度量里程计与建图模块DAMM-LOAM。<br>
◆ 基于表面法线与邻域分析将点云分类为地面、墙壁、屋顶、边缘和非平面点，提升对应关系与建图精度。<br>
◆ 提出基于退化程度的加权最小二乘ICP算法，实现更准确的里程计位姿估计。<br>
◆ 引入基于Scan Context的后端，支持鲁棒的闭环检测。<br>
◆ 实验表明该方法在长走廊等室内环境中显著提升了里程计精度。</details></td></tr>
<tr><td>2025.10.12</td><td><a href="https://arxiv.org/pdf/2509.08069">SVN-ICP: Uncertainty Estimation of ICP-based LiDAR Odometry using Stein Variational Newton</a><details><summary>摘要</summary>本文针对LiDAR退化环境下ICP位姿估计不确定性难以准确建模的问题，提出SVN-ICP方法，将流形上的Stein变分牛顿法引入ICP框架以实现位姿与噪声参数的联合推断。<br>
◆ 方法核心是在Stein变分推断框架下用粒子近似后验分布，从而无需显式噪声建模或人工调参。<br>
◆ 该算法专为多传感器系统中LiDAR里程计融合设计，可同时输出准确位姿估计和一致的噪声参数推断。<br>
◆ 实验中将SVN-ICP集成到简单的误差状态卡尔曼滤波器中与IMU融合，并在涵盖多种环境和机器人类型的数据集上验证。<br>
◆ 实验结果表明该方法在挑战性场景下优于现有最优方法，并能提供可靠的不确定性估计。</details></td></tr>
<tr><td>2025.10.10</td><td><a href="https://arxiv.org/pdf/2509.09509">SMapper: A Multi-Modal Data Acquisition Platform for SLAM Benchmarking</a> · <a href="https://snt-arg.github.io/smapper_docs">代码</a><details><summary>摘要</summary>本文针对现有SLAM数据集在传感模态、环境多样性和硬件可复现性方面的不足，提出开源多传感器采集平台SMapper及其配套数据集SMapper-light。<br>
◆ 平台集成同步LiDAR、多相机与惯性传感，并配套标定与同步管线实现多模态精确时空对齐。<br>
◆ 采用开放可复现硬件设计，支持手持与机器人搭载两种采集场景，便于研究者扩展与复现实验。<br>
◆ 发布SMapper-light公开数据集，涵盖室内外代表性序列，含紧同步多模态数据、亚厘米级精度的离线LiDAR SLAM真值轨迹及稠密三维重建。<br>
◆ 基于该数据集对主流LiDAR与视觉SLAM框架进行了基准测试，验证了平台的实用性。<br>
◆ 项目文档、源码、CAD模型与数据集链接均已公开，为SLAM算法开发、评估与可复现性研究提供基础支撑。</details></td></tr>
<tr><td>2025.10.06</td><td><a href="https://arxiv.org/pdf/2510.04612">OKVIS2-X: Open Keyframe-based Visual-Inertial SLAM Configurable with Dense Depth or LiDAR, and GNSS</a><details><summary>摘要</summary>针对移动机器人对高精度状态估计与大范围可用地图的需求，本文提出OKVIS2-X，一个实时、可扩展的多传感器SLAM系统，采用稠密体素占据地图表示并统一集成视觉、惯性、深度、LiDAR与GNSS测量。<br>
◆ 创新性地倡导在使用深度或测距传感器时采用稠密体素地图表示，而非稀疏特征地图，从而直接生成可用于自主导航的全局一致地图。<br>
◆ 提出高效子图策略，通过地图对齐因子将估计器与子图紧耦合，使系统可扩展至长达9公里的大规模环境。<br>
◆ 支持在线标定相机外参，进一步提升估计精度，并统一融合视觉、惯性、实测或学习深度、LiDAR及GNSS等多种模态。<br>
◆ 在EuRoC数据集上取得优于现有方法的最高轨迹精度，在Hilti22纯视觉惯性基准中超越所有对比系统。<br>
◆ 在LiDAR版本中表现具有竞争力，并在VBR数据集多样化的超大尺度序列上展示了最先进的精度。</details></td></tr>
<tr><td>2025.10.03</td><td><a href="https://arxiv.org/pdf/2406.17249">SlideSLAM: Sparse, Lightweight, Decentralized Metric-Semantic SLAM for Multi-Robot Navigation</a> · <a href="https://github.com/KumarRobotics/SLIDE_SLAM">代码</a><details><summary>摘要</summary>本文针对多机器人协同导航中实时去中心化度量-语义SLAM问题，提出融合数据驱动实例分割前端与自定义后端优化的框架，实现异构机器人团队协作构建基于物体的度量-语义地图。<br>
◆ 前端支持RGBD相机或LiDAR的实例分割，后端联合优化机器人轨迹与物体地标。<br>
◆ 设计语义驱动的场景识别算法，利用物体级地图的信息量与视角不变性实现机器人间回环检测。<br>
◆ 通信模块跟踪各机器人观测信息，在通信链路可用时实现多机器人信息融合。<br>
◆ 框架支持机器人机载实时去中心化运行，已集成三种空中与地面平台，并通过室内外实验、公开数据集基准及现有方法对比验证有效性。<br>
◆ 框架已开源，适用于单智能体与多机器人实时度量-语义SLAM应用。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-09">2025-09 · 12 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 12 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.09.30</td><td><a href="https://arxiv.org/pdf/2509.26222">Terrain-Awared LiDAR-Inertial Odometry for Legged-Wheel Robots Based on Radial Basis Function Approximation</a><p>本文针对腿轮机器人在崎岖路面和楼梯等非结构化地形中因忽略地形几何而导致位姿漂移的问题，提出一种基于径向基函数（RBF）近似地形的地形感知激光雷达惯性里程计（LIO）框架。<br>
◆ 采用RBF对地形进行平滑流形近似，其中心点自适应选取、权重递归更新，从而构建连续的地形表示。<br>
◆ 利用所得平滑地形流形生成“软约束”以正则化里程计优化，有效缓解机器人在突发高度变化时的z轴位姿漂移。<br>
◆ 为保障实时性，对RBF相关项进行评估并利用GPU并行化计算稀疏核矩阵的逆。<br>
◆ 在非结构化地形上的实验表明，该方法定位精度优于现有先进基线，尤其在连续高度变化或突发高度变化时特征稀疏的场景中优势明显。</p></td></tr>
<tr><td>2025.09.29</td><td><a href="https://arxiv.org/pdf/2411.17289">Loosely coupled 4D-Radar-Inertial Odometry for Ground Robots</a><p>本文针对仅用雷达与IMU的地面机器人里程计研究不足的问题，提出一种基于滑动窗口的图优化雷达惯性里程计方法。<br>
◆ 采用滑动窗口图优化构建位姿间连接网络，在保持计算成本固定的同时维持位姿关系的鲁棒性，适合长轨迹场景。<br>
◆ 针对地面车辆（包括全向与非全向）改进了自车速度估计，从而提升优化器所需的直接里程计输入质量。<br>
◆ 在NTU4DRadLM数据集上与现有算法对比，纯里程计方法在多数轨迹上优于现有技术，关键性能指标表现良好。</p></td></tr>
<tr><td>2025.09.27</td><td><a href="https://arxiv.org/pdf/2509.23118">EKF-Based Fusion of Wi-Fi/LiDAR/IMU for Indoor Localization and Navigation</a><p>本文针对Wi-Fi RSSI指纹定位精度低、LiDAR方案部署成本高的问题，提出一种基于EKF融合Wi-Fi指纹、LiDAR SLAM与IMU的室内定位导航框架。<br>
◆ 采用DNN-based Wi-Fi RSSI指纹进行粗定位，再由IMU动态定位与Gmapping-based SLAM生成的占据栅格地图进行细化，并输出高频姿态估计。<br>
◆ 通过EKF预测-更新机制融合多传感器信息，有效抑制Wi-Fi噪声与IMU漂移误差。<br>
◆ 在西安交大利物浦大学IR楼多组真实实验验证，所提框架在所有路径配置下保持稳定精度，平均2D误差为0.2449 m至0.3781 m。<br>
◆ 对比显示Wi-Fi指纹在信号干扰严重区域平均2D误差高达1.3404 m，LiDAR/IMU定位因累积漂移误差在0.6233 m至2.8803 m之间。<br>
◆ 多传感器融合框架有效克服单一方法的不稳定性，实现稳定且高精度的室内定位与导航。</p></td></tr>
<tr><td>2025.09.26</td><td><a href="https://arxiv.org/pdf/2509.22288">IMU-Preintegrated Radar Factors for Asynchronous Radar-LiDAR-Inertial SLAM</a><p>本文针对异步雷达-激光雷达-惯性SLAM中传统固定滞后平滑器因雷达与激光雷达时间不同步而为每个测量创建节点、导致状态数翻倍和优化成本高的问题，提出利用IMU预积分雷达因子将最新激光雷达状态传播到雷达测量时刻的方法。<br>
◆ 该方法利用高频惯性数据把最近一次激光雷达状态传播至雷达测量时间戳，从而无需为每个雷达测量单独创建因子图节点。<br>
◆ 节点创建率因此保持在激光雷达测量频率，在传感器速率相等时使节点数量减少50%，显著降低计算成本。<br>
◆ 在单板计算机（4核2.2 GHz A73与2 GHz A53、8 GB RAM）上的实验表明，该方法在保持与传统基线相当的绝对位姿误差的同时，将总因子图优化时间最多降低56%。<br>
◆ 核心创新在于用IMU预积分雷达因子替代逐测量建节点策略，在保证定位精度的前提下提升资源受限硬件上的实时性能。</p></td></tr>
<tr><td>2025.09.19</td><td><a href="https://arxiv.org/pdf/2509.15507">STARC: See-Through-Wall Augmented Reality Framework for Human-Robot Collaboration in Emergency Response</a><p>论文针对应急响应中室内遮挡导致救援人员无法直视危险与被困者的问题，提出STARC穿透式AR框架，通过融合移动机器人建图与救援人员穿戴式LiDAR感知实现人机协作。<br>
◆ 地面机器人运行LiDAR惯性里程计完成大范围探索与三维人体检测，头盔或手持LiDAR通过相对位姿估计配准到机器人全局地图。<br>
◆ 跨LiDAR对齐实现检测到的人体及其点云以低延迟第一人称AR投影一致地呈现在救援人员视野中。<br>
◆ 系统实时可视化隐藏人员与危险，提升态势感知并降低操作风险。<br>
◆ 仿真、实验室和战术现场试验验证了位姿对齐鲁棒、检测可靠、叠加稳定，展现其在消防、救灾等安全关键场景的应用潜力。</p></td></tr>
<tr><td>2025.09.18</td><td><a href="https://arxiv.org/pdf/2509.14999">Semantic-LiDAR-Inertial-Wheel Odometry Fusion for Robust Localization in Large-Scale Dynamic Environments</a><p>本文针对大规模动态环境中自主导航的可靠无漂移全局定位难题，提出一种紧耦合的语义-激光雷达-惯性-轮式里程计融合框架。<br>
◆ 采用高效语义体素地图表示与改进的扫描匹配算法，利用全局语义信息显著降低长期轨迹漂移。<br>
◆ 通过紧耦合多传感器融合迭代误差状态卡尔曼滤波器（iESKF）无缝融合激光雷达、IMU和轮式里程计数据，确保定位可靠且不出现异常漂移。<br>
◆ 引入三维自适应缩放策略，可根据地形变化和动态运动灵活调整轮式里程计测量权重，提升定位精度。<br>
◆ 在百万平方米自动化港口开展大规模真实实验，涵盖35台智能导引车共3575小时运行数据。<br>
◆ 结果表明该系统在大规模动态环境中持续优于现有基于激光雷达的定位方法，验证了其可靠性与实用价值。</p></td></tr>
<tr><td>2025.09.18</td><td><a href="https://arxiv.org/pdf/2509.14915">PERAL: Perception-Aware Motion Control for Passive LiDAR Excitation in Spherical Robots</a><p>本文针对球形机器人水平安装LiDAR近地回波稀少、地形感知受限的问题，提出感知感知运动控制框架PERAL，无需额外硬件即可实现被动LiDAR激励。<br>
◆ 方法核心是建模内部差速驱动与传感器姿态的耦合关系，在名义目标或轨迹跟踪指令上叠加有界非周期振荡，丰富垂直扫描多样性同时保持导航精度。<br>
◆ 无需静态倾斜、主动旋转或高密度传感器等额外执行器与成本，即可获得近地感知能力。<br>
◆ 在实验室、走廊和战术环境中验证，地图完整度最高达96%，轨迹跟踪误差降低27%。<br>
◆ 实现稳健的近地人体检测，且重量、功耗和成本均低于静态倾斜、主动旋转和固定水平基线方案。<br>
◆ 设计与代码将在录用后开源。</p></td></tr>
<tr><td>2025.09.12</td><td><a href="https://arxiv.org/pdf/2509.10032">Design and Evaluation of Two Spherical Systems for Mobile 3D Mapping</a><p>本文针对危险或受限环境中移动三维建图需求，提出并评估了两种配备Livox Mid-360固态激光雷达与LiDAR-惯性里程计（LIO）算法的球形建图系统，以解决球形机器人高动态运动对建图精度的影响问题。<br>
◆ 设计了两种互补的球形系统：一种轻量级无驱动设计，另一种带有内部摆驱动行走机构的驱动变体。<br>
◆ 两套系统均在资源受限硬件上运行LIO算法，并通过将生成的三维点云与真值地图对比来评估建图精度。<br>
◆ 实验结果表明，球形运动引入的高动态运动会显著降低现有先进LIO算法的性能。<br>
◆ 这种性能退化导致生成的地图全局不一致，并有时出现不可恢复的漂移。</p></td></tr>
<tr><td>2025.09.11</td><td><a href="https://arxiv.org/pdf/2509.09141">AEOS: Active Environment-aware Optimal Scanning Control for UAV LiDAR-Inertial Odometry in Complex Scenes</a> · <a href="https://kafeiyin00.github.io/AEOS/">代码</a><p>本文针对无人机紧凑型LiDAR视场受限且载荷不允许配置多传感器的问题，提出受猫头鹰主动感知启发的AEOS框架，将模型预测控制与强化学习混合用于自适应LiDAR扫描控制以提升LIO性能。<br>
◆ 采用MPC与RL混合架构：解析不确定性模型预测未来位姿可观测性以指导利用，轻量神经网络从全景深度表示学习隐式代价图以引导探索。<br>
◆ 构建基于点云的仿真环境，包含多场景真实LiDAR地图，支持可扩展训练与泛化，实现仿真到现实迁移。<br>
◆ 在仿真和真实环境中，相比固定速率、纯优化和纯学习基线，显著提升里程计精度，同时在机载计算约束下保持实时性能。</p></td></tr>
<tr><td>2025.09.11</td><td><a href="https://arxiv.org/pdf/2504.11580">RESPLE: Recursive Spline Estimation for LiDAR-Based Odometry</a> · <a href="https://github.com/ASIG-X/RESPLE">代码</a><p>本文针对LiDAR动态运动估计问题，提出一种基于B样条的递归贝叶斯估计框架RESPLE，实现连续时间6自由度运动估计。<br>
◆ 状态向量由递归的位置控制点和姿态控制点增量组成，通过改进的迭代扩展卡尔曼滤波高效估计，无需误差状态 formulation。<br>
◆ 基于该递归样条估计器构建了一套通用的直接LiDAR里程计方案，支持单/多LiDAR与IMU的灵活集成。<br>
◆ 在公开数据集和自采实验中进行广泛真实世界评估，覆盖多种传感器配置、平台和环境。<br>
◆ 与现有系统相比，RESPLE在保持实时效率的同时达到相当或更优的估计精度与鲁棒性。<br>
◆ 结果表明其在高度动态运动和复杂场景下表现突出，具备轻量灵活设计，有潜力成为多传感器运动估计的通用框架。</p></td></tr>
<tr><td>2025.09.10</td><td><a href="https://arxiv.org/pdf/2411.10546">The Oxford Spires Dataset: Benchmarking Large-Scale LiDAR-Visual Localisation, Reconstruction and Radiance Field Methods</a><p>本文针对大规模LiDAR-视觉定位、重建与辐射场方法缺乏统一评测基准的问题，发布了在牛津地标区域采集的多模态数据集及配套基准。<br>
◆ 使用自研多传感器感知单元（三台同步全局快门彩色相机、车载3D LiDAR和惯性传感器）采集数据，并以地面LiDAR扫描仪（TLS）毫米级精度三维模型作为真值。<br>
◆ 建立了定位、三维重建和新视角合成三类任务的评测基准，可评估SLAM、SfM、MVS以及NeRF和3D Gaussian Splatting等辐射场方法。<br>
◆ 定位真值通过将移动LiDAR扫描配准到TLS模型获得，三维重建则以TLS模型为真值进行评价。<br>
◆ 辐射场方法不仅在输入轨迹采样的位姿上评测，还在远离训练位姿的轨迹视点上评测，揭示了现有方法易过拟合训练位姿/图像、对序列外位姿泛化差的局限。<br>
◆ 实验表明辐射场方法在三维重建上不如使用相同视觉输入的MVS系统，数据集与基准旨在促进辐射场方法与SLAM系统的更好结合。</p></td></tr>
<tr><td>2025.09.06</td><td><a href="https://arxiv.org/pdf/2509.05740">Multi-LVI-SAM: A Robust LiDAR-Visual-Inertial Odometry for Multiple Fisheye Cameras</a><p>本文针对多鱼眼相机与激光雷达、惯性传感器融合中的状态估计精度与鲁棒性问题，提出Multi-LVI-SAM多相机激光-视觉-惯性里程计框架。<br>
◆ 提出全景视觉特征模型，将多相机观测统一为单一表示，实现多视角约束的全局几何优化与无缝回环检测，简化系统设计。<br>
◆ 提出外参补偿方法，解决各相机坐标系与全景模型坐标系不对齐导致的三三角化不一致问题，提升特征一致性与位姿估计精度。<br>
◆ 将全景视觉特征模型集成到基于因子图的紧耦合激光-视觉-惯性系统中，实现多传感器深度融合。<br>
◆ 公开数据集实验表明，该模型提升了多相机约束的质量与一致性，精度和鲁棒性优于现有多相机激光-视觉-惯性系统。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.09.30</td><td><a href="https://arxiv.org/pdf/2509.26222">Terrain-Awared LiDAR-Inertial Odometry for Legged-Wheel Robots Based on Radial Basis Function Approximation</a><details><summary>摘要</summary>本文针对腿轮机器人在崎岖路面和楼梯等非结构化地形中因忽略地形几何而导致位姿漂移的问题，提出一种基于径向基函数（RBF）近似地形的地形感知激光雷达惯性里程计（LIO）框架。<br>
◆ 采用RBF对地形进行平滑流形近似，其中心点自适应选取、权重递归更新，从而构建连续的地形表示。<br>
◆ 利用所得平滑地形流形生成“软约束”以正则化里程计优化，有效缓解机器人在突发高度变化时的z轴位姿漂移。<br>
◆ 为保障实时性，对RBF相关项进行评估并利用GPU并行化计算稀疏核矩阵的逆。<br>
◆ 在非结构化地形上的实验表明，该方法定位精度优于现有先进基线，尤其在连续高度变化或突发高度变化时特征稀疏的场景中优势明显。</details></td></tr>
<tr><td>2025.09.29</td><td><a href="https://arxiv.org/pdf/2411.17289">Loosely coupled 4D-Radar-Inertial Odometry for Ground Robots</a><details><summary>摘要</summary>本文针对仅用雷达与IMU的地面机器人里程计研究不足的问题，提出一种基于滑动窗口的图优化雷达惯性里程计方法。<br>
◆ 采用滑动窗口图优化构建位姿间连接网络，在保持计算成本固定的同时维持位姿关系的鲁棒性，适合长轨迹场景。<br>
◆ 针对地面车辆（包括全向与非全向）改进了自车速度估计，从而提升优化器所需的直接里程计输入质量。<br>
◆ 在NTU4DRadLM数据集上与现有算法对比，纯里程计方法在多数轨迹上优于现有技术，关键性能指标表现良好。</details></td></tr>
<tr><td>2025.09.27</td><td><a href="https://arxiv.org/pdf/2509.23118">EKF-Based Fusion of Wi-Fi/LiDAR/IMU for Indoor Localization and Navigation</a><details><summary>摘要</summary>本文针对Wi-Fi RSSI指纹定位精度低、LiDAR方案部署成本高的问题，提出一种基于EKF融合Wi-Fi指纹、LiDAR SLAM与IMU的室内定位导航框架。<br>
◆ 采用DNN-based Wi-Fi RSSI指纹进行粗定位，再由IMU动态定位与Gmapping-based SLAM生成的占据栅格地图进行细化，并输出高频姿态估计。<br>
◆ 通过EKF预测-更新机制融合多传感器信息，有效抑制Wi-Fi噪声与IMU漂移误差。<br>
◆ 在西安交大利物浦大学IR楼多组真实实验验证，所提框架在所有路径配置下保持稳定精度，平均2D误差为0.2449 m至0.3781 m。<br>
◆ 对比显示Wi-Fi指纹在信号干扰严重区域平均2D误差高达1.3404 m，LiDAR/IMU定位因累积漂移误差在0.6233 m至2.8803 m之间。<br>
◆ 多传感器融合框架有效克服单一方法的不稳定性，实现稳定且高精度的室内定位与导航。</details></td></tr>
<tr><td>2025.09.26</td><td><a href="https://arxiv.org/pdf/2509.22288">IMU-Preintegrated Radar Factors for Asynchronous Radar-LiDAR-Inertial SLAM</a><details><summary>摘要</summary>本文针对异步雷达-激光雷达-惯性SLAM中传统固定滞后平滑器因雷达与激光雷达时间不同步而为每个测量创建节点、导致状态数翻倍和优化成本高的问题，提出利用IMU预积分雷达因子将最新激光雷达状态传播到雷达测量时刻的方法。<br>
◆ 该方法利用高频惯性数据把最近一次激光雷达状态传播至雷达测量时间戳，从而无需为每个雷达测量单独创建因子图节点。<br>
◆ 节点创建率因此保持在激光雷达测量频率，在传感器速率相等时使节点数量减少50%，显著降低计算成本。<br>
◆ 在单板计算机（4核2.2 GHz A73与2 GHz A53、8 GB RAM）上的实验表明，该方法在保持与传统基线相当的绝对位姿误差的同时，将总因子图优化时间最多降低56%。<br>
◆ 核心创新在于用IMU预积分雷达因子替代逐测量建节点策略，在保证定位精度的前提下提升资源受限硬件上的实时性能。</details></td></tr>
<tr><td>2025.09.19</td><td><a href="https://arxiv.org/pdf/2509.15507">STARC: See-Through-Wall Augmented Reality Framework for Human-Robot Collaboration in Emergency Response</a><details><summary>摘要</summary>论文针对应急响应中室内遮挡导致救援人员无法直视危险与被困者的问题，提出STARC穿透式AR框架，通过融合移动机器人建图与救援人员穿戴式LiDAR感知实现人机协作。<br>
◆ 地面机器人运行LiDAR惯性里程计完成大范围探索与三维人体检测，头盔或手持LiDAR通过相对位姿估计配准到机器人全局地图。<br>
◆ 跨LiDAR对齐实现检测到的人体及其点云以低延迟第一人称AR投影一致地呈现在救援人员视野中。<br>
◆ 系统实时可视化隐藏人员与危险，提升态势感知并降低操作风险。<br>
◆ 仿真、实验室和战术现场试验验证了位姿对齐鲁棒、检测可靠、叠加稳定，展现其在消防、救灾等安全关键场景的应用潜力。</details></td></tr>
<tr><td>2025.09.18</td><td><a href="https://arxiv.org/pdf/2509.14999">Semantic-LiDAR-Inertial-Wheel Odometry Fusion for Robust Localization in Large-Scale Dynamic Environments</a><details><summary>摘要</summary>本文针对大规模动态环境中自主导航的可靠无漂移全局定位难题，提出一种紧耦合的语义-激光雷达-惯性-轮式里程计融合框架。<br>
◆ 采用高效语义体素地图表示与改进的扫描匹配算法，利用全局语义信息显著降低长期轨迹漂移。<br>
◆ 通过紧耦合多传感器融合迭代误差状态卡尔曼滤波器（iESKF）无缝融合激光雷达、IMU和轮式里程计数据，确保定位可靠且不出现异常漂移。<br>
◆ 引入三维自适应缩放策略，可根据地形变化和动态运动灵活调整轮式里程计测量权重，提升定位精度。<br>
◆ 在百万平方米自动化港口开展大规模真实实验，涵盖35台智能导引车共3575小时运行数据。<br>
◆ 结果表明该系统在大规模动态环境中持续优于现有基于激光雷达的定位方法，验证了其可靠性与实用价值。</details></td></tr>
<tr><td>2025.09.18</td><td><a href="https://arxiv.org/pdf/2509.14915">PERAL: Perception-Aware Motion Control for Passive LiDAR Excitation in Spherical Robots</a><details><summary>摘要</summary>本文针对球形机器人水平安装LiDAR近地回波稀少、地形感知受限的问题，提出感知感知运动控制框架PERAL，无需额外硬件即可实现被动LiDAR激励。<br>
◆ 方法核心是建模内部差速驱动与传感器姿态的耦合关系，在名义目标或轨迹跟踪指令上叠加有界非周期振荡，丰富垂直扫描多样性同时保持导航精度。<br>
◆ 无需静态倾斜、主动旋转或高密度传感器等额外执行器与成本，即可获得近地感知能力。<br>
◆ 在实验室、走廊和战术环境中验证，地图完整度最高达96%，轨迹跟踪误差降低27%。<br>
◆ 实现稳健的近地人体检测，且重量、功耗和成本均低于静态倾斜、主动旋转和固定水平基线方案。<br>
◆ 设计与代码将在录用后开源。</details></td></tr>
<tr><td>2025.09.12</td><td><a href="https://arxiv.org/pdf/2509.10032">Design and Evaluation of Two Spherical Systems for Mobile 3D Mapping</a><details><summary>摘要</summary>本文针对危险或受限环境中移动三维建图需求，提出并评估了两种配备Livox Mid-360固态激光雷达与LiDAR-惯性里程计（LIO）算法的球形建图系统，以解决球形机器人高动态运动对建图精度的影响问题。<br>
◆ 设计了两种互补的球形系统：一种轻量级无驱动设计，另一种带有内部摆驱动行走机构的驱动变体。<br>
◆ 两套系统均在资源受限硬件上运行LIO算法，并通过将生成的三维点云与真值地图对比来评估建图精度。<br>
◆ 实验结果表明，球形运动引入的高动态运动会显著降低现有先进LIO算法的性能。<br>
◆ 这种性能退化导致生成的地图全局不一致，并有时出现不可恢复的漂移。</details></td></tr>
<tr><td>2025.09.11</td><td><a href="https://arxiv.org/pdf/2509.09141">AEOS: Active Environment-aware Optimal Scanning Control for UAV LiDAR-Inertial Odometry in Complex Scenes</a> · <a href="https://kafeiyin00.github.io/AEOS/">代码</a><details><summary>摘要</summary>本文针对无人机紧凑型LiDAR视场受限且载荷不允许配置多传感器的问题，提出受猫头鹰主动感知启发的AEOS框架，将模型预测控制与强化学习混合用于自适应LiDAR扫描控制以提升LIO性能。<br>
◆ 采用MPC与RL混合架构：解析不确定性模型预测未来位姿可观测性以指导利用，轻量神经网络从全景深度表示学习隐式代价图以引导探索。<br>
◆ 构建基于点云的仿真环境，包含多场景真实LiDAR地图，支持可扩展训练与泛化，实现仿真到现实迁移。<br>
◆ 在仿真和真实环境中，相比固定速率、纯优化和纯学习基线，显著提升里程计精度，同时在机载计算约束下保持实时性能。</details></td></tr>
<tr><td>2025.09.11</td><td><a href="https://arxiv.org/pdf/2504.11580">RESPLE: Recursive Spline Estimation for LiDAR-Based Odometry</a> · <a href="https://github.com/ASIG-X/RESPLE">代码</a><details><summary>摘要</summary>本文针对LiDAR动态运动估计问题，提出一种基于B样条的递归贝叶斯估计框架RESPLE，实现连续时间6自由度运动估计。<br>
◆ 状态向量由递归的位置控制点和姿态控制点增量组成，通过改进的迭代扩展卡尔曼滤波高效估计，无需误差状态 formulation。<br>
◆ 基于该递归样条估计器构建了一套通用的直接LiDAR里程计方案，支持单/多LiDAR与IMU的灵活集成。<br>
◆ 在公开数据集和自采实验中进行广泛真实世界评估，覆盖多种传感器配置、平台和环境。<br>
◆ 与现有系统相比，RESPLE在保持实时效率的同时达到相当或更优的估计精度与鲁棒性。<br>
◆ 结果表明其在高度动态运动和复杂场景下表现突出，具备轻量灵活设计，有潜力成为多传感器运动估计的通用框架。</details></td></tr>
<tr><td>2025.09.10</td><td><a href="https://arxiv.org/pdf/2411.10546">The Oxford Spires Dataset: Benchmarking Large-Scale LiDAR-Visual Localisation, Reconstruction and Radiance Field Methods</a><details><summary>摘要</summary>本文针对大规模LiDAR-视觉定位、重建与辐射场方法缺乏统一评测基准的问题，发布了在牛津地标区域采集的多模态数据集及配套基准。<br>
◆ 使用自研多传感器感知单元（三台同步全局快门彩色相机、车载3D LiDAR和惯性传感器）采集数据，并以地面LiDAR扫描仪（TLS）毫米级精度三维模型作为真值。<br>
◆ 建立了定位、三维重建和新视角合成三类任务的评测基准，可评估SLAM、SfM、MVS以及NeRF和3D Gaussian Splatting等辐射场方法。<br>
◆ 定位真值通过将移动LiDAR扫描配准到TLS模型获得，三维重建则以TLS模型为真值进行评价。<br>
◆ 辐射场方法不仅在输入轨迹采样的位姿上评测，还在远离训练位姿的轨迹视点上评测，揭示了现有方法易过拟合训练位姿/图像、对序列外位姿泛化差的局限。<br>
◆ 实验表明辐射场方法在三维重建上不如使用相同视觉输入的MVS系统，数据集与基准旨在促进辐射场方法与SLAM系统的更好结合。</details></td></tr>
<tr><td>2025.09.06</td><td><a href="https://arxiv.org/pdf/2509.05740">Multi-LVI-SAM: A Robust LiDAR-Visual-Inertial Odometry for Multiple Fisheye Cameras</a><details><summary>摘要</summary>本文针对多鱼眼相机与激光雷达、惯性传感器融合中的状态估计精度与鲁棒性问题，提出Multi-LVI-SAM多相机激光-视觉-惯性里程计框架。<br>
◆ 提出全景视觉特征模型，将多相机观测统一为单一表示，实现多视角约束的全局几何优化与无缝回环检测，简化系统设计。<br>
◆ 提出外参补偿方法，解决各相机坐标系与全景模型坐标系不对齐导致的三三角化不一致问题，提升特征一致性与位姿估计精度。<br>
◆ 将全景视觉特征模型集成到基于因子图的紧耦合激光-视觉-惯性系统中，实现多传感器深度融合。<br>
◆ 公开数据集实验表明，该模型提升了多相机约束的质量与一致性，精度和鲁棒性优于现有多相机激光-视觉-惯性系统。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-08">2025-08 · 7 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 7 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.08.20</td><td><a href="https://arxiv.org/pdf/2508.14554">EAROL: Environmental Augmented Perception-Aware Planning and Robust Odometry via Downward-Mounted Tilted LiDAR</a><p>针对开顶场景（如倒塌建筑、无顶迷宫）中无人机定位漂移与感知-规划耦合问题，本文提出EAROL框架，采用20°下倾安装的LiDAR配置，集成激光惯性里程计与分层轨迹-偏航优化算法。<br>
◆ 硬件创新：下倾LiDAR通过密集地面点云增强约束，同时提供前向环境感知用于动态障碍检测，实现硬件-算法协同设计。<br>
◆ 定位方法：紧耦合LIO系统采用迭代误差状态卡尔曼滤波（IESKF）结合动态运动补偿，在特征稀疏环境中实现高精度6-DoF定位。<br>
◆ 规划方法：环境增强的分层轨迹-偏航优化算法，平衡环境探索、目标跟踪精度与能量效率。<br>
◆ 实验结果：物理实验表明跟踪误差降低81%，感知覆盖率提升22%，室内迷宫与60米级户外场景中垂直漂移接近零。<br>
◆ 应用价值：为灾后搜救任务中无人机自主性提供鲁棒解决方案，并将开源软硬件包供社区使用。</p></td></tr>
<tr><td>2025.08.20</td><td><a href="https://arxiv.org/pdf/2508.14355">D$^2$-LIO: Enhanced Optimization for LiDAR-IMU Odometry Considering Directional Degeneracy</a><p>本文针对LiDAR惯性里程计在特征退化环境下状态估计不可靠的问题，提出了一种融合自适应抗离群点对应与扫描到子图配准策略的增强LIO框架。<br>
◆ 核心创新是提出自适应离群点剔除阈值，该阈值根据点到传感器距离和平台运动幅度动态调整，提升了特征匹配在不同条件下的鲁棒性。<br>
◆ 引入灵活的扫描到子图配准方法，利用IMU数据精化位姿估计，尤其在几何退化配置下有效改善配准效果。<br>
◆ 设计了一种新颖的加权矩阵，将IMU预积分协方差与扫描到子图过程导出的退化度量相融合，进一步提高定位精度。<br>
◆ 在室内外稀疏或退化特征环境中开展大量实验，结果表明该方法在鲁棒性和精度上均持续优于现有先进方法。</p></td></tr>
<tr><td>2025.08.20</td><td><a href="https://arxiv.org/pdf/2404.06926">Gaussian-LIC: Real-Time Photo-Realistic SLAM with Gaussian Splatting and LiDAR-Inertial-Camera Fusion</a> · <a href="https://github.com/APRIL-ZJU/Gaussian-LIC">代码</a><p>本文针对现有辐射场SLAM多局限于有界室内场景、依赖RGB-D或RGB传感器且在无界场景与剧烈运动、光照变化等恶劣条件下性能下降的问题，提出将高斯泼溅与LiDAR-惯性-相机SLAM紧耦合的实时照片级真实感SLAM方法Gaussian-LIC。<br>
◆ 紧耦合融合LiDAR、IMU与相机，实现通用场景下的鲁棒位姿估计与照片级真实感在线建图。<br>
◆ 结合图像三角化视觉点与LiDAR点初始化3D高斯，补偿LiDAR未观测区域。<br>
◆ 建模天空与变化的相机曝光，提升高质量渲染效果。<br>
◆ 纯C++与CUDA实现，并设计一系列加速策略实现在线高斯基场景表示的实时优化。<br>
◆ 实验表明方法在保持实时性的同时优于同类方案，且使用估计位姿的照片级真实感建图甚至超越所有使用特权真值位姿的对比方法。</p></td></tr>
<tr><td>2025.08.19</td><td><a href="https://arxiv.org/pdf/2508.14235">SLAM-based Safe Indoor Exploration Strategy</a><p>本文针对障碍物杂乱的平面空间中无法瞬时调整位姿的圆形足迹经典智能体，提出一种基于SLAM的安全室内探索策略，并采用自平衡双轮差速驱动系统进行实验验证。<br>
◆ 系统配备线性加速度计、角速度陀螺仪、3D-LiDAR和前置RGB-D相机，利用IMU与LiDAR执行RTAB-SLAM，相机用于回环检测。<br>
◆ 提出安全骨架探索方法，使智能体尽可能远离静态障碍物，并在探索过程中朝向空间中的开口方向行进。<br>
◆ 探索策略以智能体避障安全为最高优先级，其次才是对未探测空间的探索。<br>
◆ 通过ROS使能的移动智能体进行实验研究，展示了空间探索过程中的路径规划策略。</p></td></tr>
<tr><td>2025.08.15</td><td><a href="https://arxiv.org/pdf/2407.20465">A flexible framework for accurate LiDAR odometry, map manipulation, and localization</a> · <a href="https://github.com/MOLAorg/mola">代码</a><p>本文针对3D LiDAR SLAM与定位问题，提出以基于视图的地图（带时间戳传感器读数的位姿图）为地图基本表示的灵活框架，并实现无需编码的建图流程定义。<br>
◆ 核心主张是视图地图作为地图基础表示具有最大灵活性，可事后生成面向避障、实时定位等特定任务的任意度量地图。<br>
◆ 提出无需编码的建图框架，通过连接标准化可复用模块构建网络来定义建图流程，类似深度学习网络层连接方式。<br>
◆ 在类ICP优化器中紧耦合估计线速度与角速度向量，无需IMU即可在剧烈运动下保持鲁棒性。<br>
◆ 实验表明该方法优于或媲美先前SOTA LiDAR里程计系统，并能成功建图部分其他系统发散的困难序列。<br>
◆ 采用自适应配置无需改参数即适用于16至128线3D LiDAR，在83个序列、超250公里车载、手持、机载和四足数据集上 indoor/outdoor 广泛测试，并展示2D LiDAR与3D NDT类地图配置的灵活性，框架已开源。</p></td></tr>
<tr><td>2025.08.14</td><td><a href="https://arxiv.org/pdf/2411.07699">RINO: Accurate, Robust Radar-Inertial Odometry with Non-Iterative Estimation</a><p>本文针对恶劣天气下传统视觉与激光雷达里程计性能退化的问题，提出了一种基于自适应松耦合架构的非迭代雷达惯性里程计框架RINO。<br>
◆ 以ORORA为基线，改进了雷达关键点提取与运动畸变补偿，提升了前端雷达里程计的精度。<br>
◆ 提出基于自适应投票机制的位姿估计方法，在多项式时间内完成高效优化的同时量化雷达位姿估计的不确定性。<br>
◆ 将雷达模块的不确定性融入卡尔曼滤波框架的最大后验估计中，实现传感器实时运行状态的自适应融合，兼顾雷达全局鲁棒配准能力与动态不确定性建模。<br>
◆ 在公开数据集上相比基线方法，平移误差降低1.06%，旋转误差降低0.09°/100m，显著提升了精度。<br>
◆ 整体性能与当前最先进方法相当。</p></td></tr>
<tr><td>2025.08.01</td><td><a href="https://arxiv.org/pdf/2403.09596">Scalable Outdoors Autonomous Drone Flight with Visual-Inertial SLAM and Dense Submaps Built without LiDAR</a><p>本文针对户外非结构化复杂环境中微型无人机自主导航问题，提出一种仅依赖低成本轻量级被动视觉与惯性传感器的自主飞行系统，结合视觉惯性SLAM与体积占据子地图实现可扩展建图与路径规划。<br>
◆ 采用VI-SLAM提供精确的无人机状态估计，并耦合体积占据子地图系统构建可直接用于路径规划的可扩展建图框架。<br>
◆ 提出一种新颖的参考轨迹锚定方案，在VI-SLAM状态更新（包括回环检测引起的大幅更新）时以一致方式变形无人机跟踪的参考轨迹，保障导航安全。<br>
◆ 在真实和仿真的森林环境中进行充分验证，峰值速度达3 m/s，未出现任何碰撞或系统故障。<br>
◆ 据作者所知，这是首个在如此非结构化环境中仅用低成本被动视觉传感器并完全机载计算（含VI-SLAM）达到该性能水平的系统。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.08.20</td><td><a href="https://arxiv.org/pdf/2508.14554">EAROL: Environmental Augmented Perception-Aware Planning and Robust Odometry via Downward-Mounted Tilted LiDAR</a><details><summary>摘要</summary>针对开顶场景（如倒塌建筑、无顶迷宫）中无人机定位漂移与感知-规划耦合问题，本文提出EAROL框架，采用20°下倾安装的LiDAR配置，集成激光惯性里程计与分层轨迹-偏航优化算法。<br>
◆ 硬件创新：下倾LiDAR通过密集地面点云增强约束，同时提供前向环境感知用于动态障碍检测，实现硬件-算法协同设计。<br>
◆ 定位方法：紧耦合LIO系统采用迭代误差状态卡尔曼滤波（IESKF）结合动态运动补偿，在特征稀疏环境中实现高精度6-DoF定位。<br>
◆ 规划方法：环境增强的分层轨迹-偏航优化算法，平衡环境探索、目标跟踪精度与能量效率。<br>
◆ 实验结果：物理实验表明跟踪误差降低81%，感知覆盖率提升22%，室内迷宫与60米级户外场景中垂直漂移接近零。<br>
◆ 应用价值：为灾后搜救任务中无人机自主性提供鲁棒解决方案，并将开源软硬件包供社区使用。</details></td></tr>
<tr><td>2025.08.20</td><td><a href="https://arxiv.org/pdf/2508.14355">D$^2$-LIO: Enhanced Optimization for LiDAR-IMU Odometry Considering Directional Degeneracy</a><details><summary>摘要</summary>本文针对LiDAR惯性里程计在特征退化环境下状态估计不可靠的问题，提出了一种融合自适应抗离群点对应与扫描到子图配准策略的增强LIO框架。<br>
◆ 核心创新是提出自适应离群点剔除阈值，该阈值根据点到传感器距离和平台运动幅度动态调整，提升了特征匹配在不同条件下的鲁棒性。<br>
◆ 引入灵活的扫描到子图配准方法，利用IMU数据精化位姿估计，尤其在几何退化配置下有效改善配准效果。<br>
◆ 设计了一种新颖的加权矩阵，将IMU预积分协方差与扫描到子图过程导出的退化度量相融合，进一步提高定位精度。<br>
◆ 在室内外稀疏或退化特征环境中开展大量实验，结果表明该方法在鲁棒性和精度上均持续优于现有先进方法。</details></td></tr>
<tr><td>2025.08.20</td><td><a href="https://arxiv.org/pdf/2404.06926">Gaussian-LIC: Real-Time Photo-Realistic SLAM with Gaussian Splatting and LiDAR-Inertial-Camera Fusion</a> · <a href="https://github.com/APRIL-ZJU/Gaussian-LIC">代码</a><details><summary>摘要</summary>本文针对现有辐射场SLAM多局限于有界室内场景、依赖RGB-D或RGB传感器且在无界场景与剧烈运动、光照变化等恶劣条件下性能下降的问题，提出将高斯泼溅与LiDAR-惯性-相机SLAM紧耦合的实时照片级真实感SLAM方法Gaussian-LIC。<br>
◆ 紧耦合融合LiDAR、IMU与相机，实现通用场景下的鲁棒位姿估计与照片级真实感在线建图。<br>
◆ 结合图像三角化视觉点与LiDAR点初始化3D高斯，补偿LiDAR未观测区域。<br>
◆ 建模天空与变化的相机曝光，提升高质量渲染效果。<br>
◆ 纯C++与CUDA实现，并设计一系列加速策略实现在线高斯基场景表示的实时优化。<br>
◆ 实验表明方法在保持实时性的同时优于同类方案，且使用估计位姿的照片级真实感建图甚至超越所有使用特权真值位姿的对比方法。</details></td></tr>
<tr><td>2025.08.19</td><td><a href="https://arxiv.org/pdf/2508.14235">SLAM-based Safe Indoor Exploration Strategy</a><details><summary>摘要</summary>本文针对障碍物杂乱的平面空间中无法瞬时调整位姿的圆形足迹经典智能体，提出一种基于SLAM的安全室内探索策略，并采用自平衡双轮差速驱动系统进行实验验证。<br>
◆ 系统配备线性加速度计、角速度陀螺仪、3D-LiDAR和前置RGB-D相机，利用IMU与LiDAR执行RTAB-SLAM，相机用于回环检测。<br>
◆ 提出安全骨架探索方法，使智能体尽可能远离静态障碍物，并在探索过程中朝向空间中的开口方向行进。<br>
◆ 探索策略以智能体避障安全为最高优先级，其次才是对未探测空间的探索。<br>
◆ 通过ROS使能的移动智能体进行实验研究，展示了空间探索过程中的路径规划策略。</details></td></tr>
<tr><td>2025.08.15</td><td><a href="https://arxiv.org/pdf/2407.20465">A flexible framework for accurate LiDAR odometry, map manipulation, and localization</a> · <a href="https://github.com/MOLAorg/mola">代码</a><details><summary>摘要</summary>本文针对3D LiDAR SLAM与定位问题，提出以基于视图的地图（带时间戳传感器读数的位姿图）为地图基本表示的灵活框架，并实现无需编码的建图流程定义。<br>
◆ 核心主张是视图地图作为地图基础表示具有最大灵活性，可事后生成面向避障、实时定位等特定任务的任意度量地图。<br>
◆ 提出无需编码的建图框架，通过连接标准化可复用模块构建网络来定义建图流程，类似深度学习网络层连接方式。<br>
◆ 在类ICP优化器中紧耦合估计线速度与角速度向量，无需IMU即可在剧烈运动下保持鲁棒性。<br>
◆ 实验表明该方法优于或媲美先前SOTA LiDAR里程计系统，并能成功建图部分其他系统发散的困难序列。<br>
◆ 采用自适应配置无需改参数即适用于16至128线3D LiDAR，在83个序列、超250公里车载、手持、机载和四足数据集上 indoor/outdoor 广泛测试，并展示2D LiDAR与3D NDT类地图配置的灵活性，框架已开源。</details></td></tr>
<tr><td>2025.08.14</td><td><a href="https://arxiv.org/pdf/2411.07699">RINO: Accurate, Robust Radar-Inertial Odometry with Non-Iterative Estimation</a><details><summary>摘要</summary>本文针对恶劣天气下传统视觉与激光雷达里程计性能退化的问题，提出了一种基于自适应松耦合架构的非迭代雷达惯性里程计框架RINO。<br>
◆ 以ORORA为基线，改进了雷达关键点提取与运动畸变补偿，提升了前端雷达里程计的精度。<br>
◆ 提出基于自适应投票机制的位姿估计方法，在多项式时间内完成高效优化的同时量化雷达位姿估计的不确定性。<br>
◆ 将雷达模块的不确定性融入卡尔曼滤波框架的最大后验估计中，实现传感器实时运行状态的自适应融合，兼顾雷达全局鲁棒配准能力与动态不确定性建模。<br>
◆ 在公开数据集上相比基线方法，平移误差降低1.06%，旋转误差降低0.09°/100m，显著提升了精度。<br>
◆ 整体性能与当前最先进方法相当。</details></td></tr>
<tr><td>2025.08.01</td><td><a href="https://arxiv.org/pdf/2403.09596">Scalable Outdoors Autonomous Drone Flight with Visual-Inertial SLAM and Dense Submaps Built without LiDAR</a><details><summary>摘要</summary>本文针对户外非结构化复杂环境中微型无人机自主导航问题，提出一种仅依赖低成本轻量级被动视觉与惯性传感器的自主飞行系统，结合视觉惯性SLAM与体积占据子地图实现可扩展建图与路径规划。<br>
◆ 采用VI-SLAM提供精确的无人机状态估计，并耦合体积占据子地图系统构建可直接用于路径规划的可扩展建图框架。<br>
◆ 提出一种新颖的参考轨迹锚定方案，在VI-SLAM状态更新（包括回环检测引起的大幅更新）时以一致方式变形无人机跟踪的参考轨迹，保障导航安全。<br>
◆ 在真实和仿真的森林环境中进行充分验证，峰值速度达3 m/s，未出现任何碰撞或系统故障。<br>
◆ 据作者所知，这是首个在如此非结构化环境中仅用低成本被动视觉传感器并完全机载计算（含VI-SLAM）达到该性能水平的系统。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-07">2025-07 · 13 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 13 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2507.23677">Stereo 3D Gaussian Splatting SLAM for Outdoor Urban Scenes</a><p>本文针对现有3DGS-SLAM系统主要面向室内且依赖主动深度传感器、难以适用于大规模室外场景的问题，提出了首个面向室外场景的双目3D高斯泼溅SLAM系统BGS-SLAM，仅使用RGB双目图像即可完成定位与建图。<br>
◆ 方法上无需LiDAR或主动传感器，仅依靠RGB双目图像对进行室外SLAM。<br>
◆ 利用预训练深度立体网络估计深度，引导3D高斯优化。<br>
◆ 采用多损失策略，同时提升几何一致性与视觉渲染质量。<br>
◆ 在多个数据集上的实验表明，BGS-SLAM在复杂室外环境中的跟踪精度与建图性能均优于其他基于3DGS的方案。</p></td></tr>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2507.23660">DuLoc: Life-Long Dual-Layer Localization in Changing and Dynamic Expansive Scenarios</a><p>论文针对LiDAR定位在长期环境变化与动态大范围场景中难以兼顾重复性、精度与适应性的问题，提出DuLoc——一种将LiDAR惯性里程计与离线地图定位紧耦合、并引入恒速运动模型抑制离群噪声的鲁棒定位方法。<br>
◆ 核心创新在于构建了先验全局地图与实时动态局部地图无缝融合的定位框架，可在无边界且持续变化的环境中实现稳定定位。<br>
◆ 方法上采用LiDAR惯性里程计与离线地图定位的紧耦合架构，并加入恒速运动模型以缓解真实场景中的离群噪声干扰。<br>
◆ 在超大规模港口场景中开展了真实实验，覆盖32台智能导引车、累计2856小时运行数据。<br>
◆ 实验结果表明该系统在大规模变化室外环境中优于其他先进LiDAR定位系统，验证了其长期鲁棒性与精度优势。</p></td></tr>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2507.19079">SmartPNT-MSF: A Multi-Sensor Fusion Dataset for Positioning and Navigation Research</a><p>本文针对现有定位导航数据集在传感器多样性和环境覆盖方面的不足，提出并构建了SmartPNT多源融合导航定位与姿态数据集，通过整合GNSS、IMU、相机和LiDAR等多传感器数据支持高精度导航研究。<br>
◆ 数据集融合GNSS、IMU、光学相机和LiDAR四种传感器数据，为多传感器融合与高精度导航研究提供丰富资源。<br>
◆ 完整记录了传感器配置、坐标系定义及相机和LiDAR标定流程，并建立标准化数据采集与处理框架以保证一致性和可扩展性。<br>
◆ 使用VINS-Mono和LIO-SAM等先进SLAM算法进行验证，证明了数据集在高级导航研究中的适用性。<br>
◆ 覆盖城市、校园、隧道和郊区等多种真实场景，为复杂环境下的导航技术研究提供有力工具。<br>
◆ 数据集公开可获取，旨在弥合传感器多样性、数据可获取性和环境代表性方面的差距，推动该领域创新。</p></td></tr>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2503.06891">AKF-LIO: LiDAR-Inertial Odometry with Gaussian Map by Adaptive Kalman Filter</a> · <a href="https://github.com/xpxie/AKF-LIO.git">代码</a><p>针对现有LIO系统依赖固定或人工调节的测量协方差、在传感器退化与噪声环境下性能不佳的问题，本文提出基于自适应卡尔曼滤波（AKF）的框架，动态估计LiDAR与IMU的时变噪声协方差以实现上下文感知的传感器置信度加权。<br>
◆ 提出AKF框架在线估计LiDAR和IMU测量噪声协方差，实现两传感器间的自适应置信度加权。<br>
◆ 在LiDAR退化时优先使用IMU数据，并抑制移动物体、噪声点云等不可靠输入的贡献。<br>
◆ 引入紧凑的基于高斯的地图表示，对环境平面性与空间噪声进行建模。<br>
◆ 设计相关配准策略，通过伪合并确保在森林等非结构化环境中仍能准确估计平面法向量。<br>
◆ 在动态场景和几何退化场景等多种环境中验证了鲁棒性，在所有MARS-LVIG序列上取得可靠定位结果，并在KITTI里程计基准上排名第8。</p></td></tr>
<tr><td>2025.07.28</td><td><a href="https://arxiv.org/pdf/2507.20516">Large-Scale LiDAR-Inertial Dataset for Degradation-Robust High-Precision Mapping</a><p>本文针对现有LIO系统在复杂真实场景中验证不足的问题，构建了一个大规模高精度LiDAR-惯性数据集，为退化鲁棒的高精度建图提供综合基准。<br>
◆ 数据集覆盖四种多样化的真实环境，面积从6万至75万平方米，包含长轨迹和复杂场景，弥补了现有数据集场景单一、规模有限的不足。<br>
◆ 采用自研背包式采集平台，集成多线LiDAR、工业级IMU和RTK-GNSS模块，实现了多传感器同步采集与灵活部署。<br>
◆ 真值生成融合了基于SLAM的优化与RTK-GNSS锚定，并通过倾斜摄影测量与RTK-GNSS联合验证轨迹精度，保证了真值的高可靠性。<br>
◆ 该数据集为评估LIO系统在实际高精度建图场景中的泛化能力提供了全面基准，填补了大规模退化场景验证的空白。</p></td></tr>
<tr><td>2025.07.25</td><td><a href="https://arxiv.org/pdf/2502.11486">Anti-Degeneracy Scheme for Lidar SLAM based on Particle Filter in Geometry Feature-Less Environments</a><p>本文针对粒子滤波激光雷达SLAM在几何特征匮乏场景下因约束不足导致精度严重下降的问题，提出一种基于深度学习的抗退化系统。<br>
◆ 设计尺度不变的线性映射将连续空间坐标转换为离散索引，并提出基于高斯模型的数据增强方法，有效缓解粒子数量变化对特征分布的影响。<br>
◆ 构建结合ResNet与Transformer的退化检测模型，通过审视粒子群分布识别退化状态。<br>
◆ 设计自适应抗退化策略，在重采样过程中进行融合与扰动以提供丰富准确的位姿优化初值，并采用粗细匹配的分层位姿优化，根据退化程度自适应调整优化频率与传感器可信度，增强全局最优位姿搜索能力。<br>
◆ 通过消融实验验证了模型最优性以及图像矩阵方法与GPU对计算时间的改进，并通过仿真与真实实验验证了系统在不同场景下的性能。</p></td></tr>
<tr><td>2025.07.24</td><td><a href="https://arxiv.org/pdf/2507.18317">AF-RLIO: Adaptive Fusion of Radar-LiDAR-Inertial Information for Robust Odometry in Challenging Environments</a><p>本文针对烟雾、隧道和恶劣天气等复杂环境下单一传感器里程计性能退化的问题，提出AF-RLIO自适应融合4D毫米波雷达、LiDAR、IMU和GPS的鲁棒里程计方法。<br>
◆ 预处理模块利用雷达数据辅助LiDAR剔除动态点，并判断LiDAR环境退化程度。<br>
◆ 动态感知多模态里程计选择合适的点云进行扫描到地图匹配，并通过迭代误差状态卡尔曼滤波与IMU紧耦合。<br>
◆ 因子图优化模块平衡里程计与GPS权重，构建位姿图进行优化。<br>
◆ 在数据集和真实机器人环境中评估，在烟雾和隧道等挑战性条件下优于现有方法。</p></td></tr>
<tr><td>2025.07.17</td><td><a href="https://arxiv.org/pdf/2502.19242">BEV-LIO(LC): BEV Image Assisted LiDAR-Inertial Odometry with Loop Closure</a> · <a href="https://github.com/HxCa1/BEV-LIO-LC">代码</a><p>本论文提出BEV-LIO(LC)框架，旨在解决激光雷达惯性里程计中几何配准与闭环检测难以兼顾效率与精度的问题，通过将激光点云投影为BEV图像并结合CNN特征提取实现高效匹配与闭环。<br>
◆ 通过点密度归一化将LiDAR点云投影为BEV图像，实现高效特征提取与匹配。<br>
◆ 采用轻量级CNN从BEV图像中提取局部与全局描述子，局部描述子配合FAST关键点构建重投影误差，全局描述子用于闭环检测。<br>
◆ 将重投影误差最小化与点到面配准统一集成于迭代扩展卡尔曼滤波(iEKF)中。<br>
◆ 后端利用全局描述子构建KD树索引的关键帧数据库进行闭环检测，检测到闭环后由RANSAC计算粗变换作为ICP初值，精化变换后与里程计因子一同加入因子图以提升全局一致性。<br>
◆ 在多种LiDAR类型和场景下的实验表明，该方法优于现有先进方法，取得有竞争力的定位精度。</p></td></tr>
<tr><td>2025.07.14</td><td><a href="https://arxiv.org/pdf/2507.10376">Raci-Net: Ego-vehicle Odometry Estimation in Adverse Weather Conditions</a><p>本文针对自动驾驶在雨雪、光照变化等恶劣天气下视觉等感知传感器性能退化导致里程计精度下降的问题，提出Raci-Net，一种融合视觉、惯性测量单元与毫米波雷达数据的深度学习运动估计模型。<br>
◆ 采用先进的传感器融合技术，根据当前环境状况动态调整各传感器的贡献权重。<br>
◆ 利用毫米波雷达在恶劣天气下的鲁棒性，补偿视觉传感器在低能见度条件下的局限性。<br>
◆ 系统探索了基于雷达的里程计最新进展，验证雷达作为位姿估计系统关键组件的价值。<br>
◆ 在Boreas数据集上进行实验，结果表明模型在清晰和退化环境下均具备良好的鲁棒性与有效性。<br>
◆ 相比现有方法在常见技术故障下表现良好但对天气因素敏感，本方法显著提升了恶劣环境下的里程计估计精度与可靠性。</p></td></tr>
<tr><td>2025.07.11</td><td><a href="https://arxiv.org/pdf/2507.08364">Towards Robust Sensor-Fusion Ground SLAM: A Comprehensive Benchmark and A Resilient Framework</a><p>针对地面SLAM在挑战性场景下鲁棒性不足及缺乏标准化评估基准的问题，本文提出M3DGR数据集与Ground-Fusion++弹性多传感器融合框架。<br>
◆ 构建M3DGR传感器丰富基准数据集，系统性地引入视觉挑战、LiDAR退化、车轮打滑和GNSS拒止等退化模式。<br>
◆ 在M3DGR上对40个SLAM系统进行全面评估，揭示其在真实挑战条件下的鲁棒性与局限性。<br>
◆ 提出模块化多传感器融合框架Ground-Fusion++，耦合GNSS、RGB-D、LiDAR、IMU和轮式里程计实现自适应传感器选择。<br>
◆ 实验表明Ground-Fusion++在多种退化场景下均表现出鲁棒性能，有效应对传感器失效与环境变化。</p></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.04321">Lidar Variability: A Novel Dataset and Comparative Study of Solid-State and Spinning Lidars</a><p>本文针对固态与旋转式激光雷达缺乏统一对比数据集、尤其缺少 dome 形 Mid-360 与其他雷达并列评测的问题，构建了包含多类型雷达的新数据集并开展基准比较研究。<br>
◆ 数据集涵盖低成本固态雷达 Livox Avia、dome 形 Mid-360 以及高端旋转式 Ouster OS 系列，填补了现有数据集不含 dome 形雷达的空白。<br>
◆ 在无 IMU 辅助的里程计条件下，对多种最先进 SLAM 算法在该异构传感器数据上进行基准评测，揭示了低成本固态与高端旋转雷达的性能差异。<br>
◆ 定量分析了点到点、点到面及混合配准方法在室内外点云数据上的表现。<br>
◆ 为跨异构激光雷达平台的 SLAM 与三维重建研究提供了基础参考。</p></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.04311">Vibration-aware Lidar-Inertial Odometry based on Point-wise Post-Undistortion Uncertainty</a><p>本文针对高速地面机器人在非结构化地形上产生剧烈高频振动导致激光雷达扫描畸变、现有去畸变方法难以兼顾精度与效率的问题，提出了一种基于逐点去畸变后不确定性的振动感知激光雷达惯性里程计方法。<br>
◆ 首次建模了线振动与角振动引起的去畸变误差，并为每个点赋予去畸变后不确定性。<br>
◆ 利用该不确定性指导点到地图匹配，构建不确定性感知残差，并通过迭代卡尔曼滤波更新里程计状态。<br>
◆ 在多个公开数据集及自采数据上进行了振动平台与移动平台实验。<br>
◆ 实验结果表明，在激光雷达经历剧烈振动时，该方法性能优于其他对比方法。</p></td></tr>
<tr><td>2025.07.02</td><td><a href="https://arxiv.org/pdf/2506.09548">Tightly-Coupled LiDAR-IMU-Leg Odometry with Online Learned Leg Kinematics Incorporating Foot Tactile Information</a> · <a href="https://takuokawara.github.io/RAL2025_project_page/">代码</a><p>本文针对无特征环境和可变形地形下四足机器人里程计易失效的问题，提出紧耦合LiDAR-IMU-腿里程计方法，核心是引入在线学习的神经腿运动学模型。<br>
◆ 该神经腿运动学模型融合足底触觉信息（足部反作用力），隐式表达机器人与地面间的非线性动力学关系。<br>
◆ 模型支持在线训练，可自适应机器人负载变化（如配送、运输任务）和不同地形条件。<br>
◆ 提出神经自适应腿里程计因子及基于模型运动预测的在线不确定性估计，在统一因子图中联合优化模型在线训练与里程计估计，保证二者一致性。<br>
◆ 在沙地（无特征且地形可变形）和校园（沥青、砾石、草地等多种地形）两类挑战场景中开展真实四足机器人实验。<br>
◆ 实验结果表明，融合神经腿运动学模型的里程计性能优于现有先进方法。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2507.23677">Stereo 3D Gaussian Splatting SLAM for Outdoor Urban Scenes</a><details><summary>摘要</summary>本文针对现有3DGS-SLAM系统主要面向室内且依赖主动深度传感器、难以适用于大规模室外场景的问题，提出了首个面向室外场景的双目3D高斯泼溅SLAM系统BGS-SLAM，仅使用RGB双目图像即可完成定位与建图。<br>
◆ 方法上无需LiDAR或主动传感器，仅依靠RGB双目图像对进行室外SLAM。<br>
◆ 利用预训练深度立体网络估计深度，引导3D高斯优化。<br>
◆ 采用多损失策略，同时提升几何一致性与视觉渲染质量。<br>
◆ 在多个数据集上的实验表明，BGS-SLAM在复杂室外环境中的跟踪精度与建图性能均优于其他基于3DGS的方案。</details></td></tr>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2507.23660">DuLoc: Life-Long Dual-Layer Localization in Changing and Dynamic Expansive Scenarios</a><details><summary>摘要</summary>论文针对LiDAR定位在长期环境变化与动态大范围场景中难以兼顾重复性、精度与适应性的问题，提出DuLoc——一种将LiDAR惯性里程计与离线地图定位紧耦合、并引入恒速运动模型抑制离群噪声的鲁棒定位方法。<br>
◆ 核心创新在于构建了先验全局地图与实时动态局部地图无缝融合的定位框架，可在无边界且持续变化的环境中实现稳定定位。<br>
◆ 方法上采用LiDAR惯性里程计与离线地图定位的紧耦合架构，并加入恒速运动模型以缓解真实场景中的离群噪声干扰。<br>
◆ 在超大规模港口场景中开展了真实实验，覆盖32台智能导引车、累计2856小时运行数据。<br>
◆ 实验结果表明该系统在大规模变化室外环境中优于其他先进LiDAR定位系统，验证了其长期鲁棒性与精度优势。</details></td></tr>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2507.19079">SmartPNT-MSF: A Multi-Sensor Fusion Dataset for Positioning and Navigation Research</a><details><summary>摘要</summary>本文针对现有定位导航数据集在传感器多样性和环境覆盖方面的不足，提出并构建了SmartPNT多源融合导航定位与姿态数据集，通过整合GNSS、IMU、相机和LiDAR等多传感器数据支持高精度导航研究。<br>
◆ 数据集融合GNSS、IMU、光学相机和LiDAR四种传感器数据，为多传感器融合与高精度导航研究提供丰富资源。<br>
◆ 完整记录了传感器配置、坐标系定义及相机和LiDAR标定流程，并建立标准化数据采集与处理框架以保证一致性和可扩展性。<br>
◆ 使用VINS-Mono和LIO-SAM等先进SLAM算法进行验证，证明了数据集在高级导航研究中的适用性。<br>
◆ 覆盖城市、校园、隧道和郊区等多种真实场景，为复杂环境下的导航技术研究提供有力工具。<br>
◆ 数据集公开可获取，旨在弥合传感器多样性、数据可获取性和环境代表性方面的差距，推动该领域创新。</details></td></tr>
<tr><td>2025.07.31</td><td><a href="https://arxiv.org/pdf/2503.06891">AKF-LIO: LiDAR-Inertial Odometry with Gaussian Map by Adaptive Kalman Filter</a> · <a href="https://github.com/xpxie/AKF-LIO.git">代码</a><details><summary>摘要</summary>针对现有LIO系统依赖固定或人工调节的测量协方差、在传感器退化与噪声环境下性能不佳的问题，本文提出基于自适应卡尔曼滤波（AKF）的框架，动态估计LiDAR与IMU的时变噪声协方差以实现上下文感知的传感器置信度加权。<br>
◆ 提出AKF框架在线估计LiDAR和IMU测量噪声协方差，实现两传感器间的自适应置信度加权。<br>
◆ 在LiDAR退化时优先使用IMU数据，并抑制移动物体、噪声点云等不可靠输入的贡献。<br>
◆ 引入紧凑的基于高斯的地图表示，对环境平面性与空间噪声进行建模。<br>
◆ 设计相关配准策略，通过伪合并确保在森林等非结构化环境中仍能准确估计平面法向量。<br>
◆ 在动态场景和几何退化场景等多种环境中验证了鲁棒性，在所有MARS-LVIG序列上取得可靠定位结果，并在KITTI里程计基准上排名第8。</details></td></tr>
<tr><td>2025.07.28</td><td><a href="https://arxiv.org/pdf/2507.20516">Large-Scale LiDAR-Inertial Dataset for Degradation-Robust High-Precision Mapping</a><details><summary>摘要</summary>本文针对现有LIO系统在复杂真实场景中验证不足的问题，构建了一个大规模高精度LiDAR-惯性数据集，为退化鲁棒的高精度建图提供综合基准。<br>
◆ 数据集覆盖四种多样化的真实环境，面积从6万至75万平方米，包含长轨迹和复杂场景，弥补了现有数据集场景单一、规模有限的不足。<br>
◆ 采用自研背包式采集平台，集成多线LiDAR、工业级IMU和RTK-GNSS模块，实现了多传感器同步采集与灵活部署。<br>
◆ 真值生成融合了基于SLAM的优化与RTK-GNSS锚定，并通过倾斜摄影测量与RTK-GNSS联合验证轨迹精度，保证了真值的高可靠性。<br>
◆ 该数据集为评估LIO系统在实际高精度建图场景中的泛化能力提供了全面基准，填补了大规模退化场景验证的空白。</details></td></tr>
<tr><td>2025.07.25</td><td><a href="https://arxiv.org/pdf/2502.11486">Anti-Degeneracy Scheme for Lidar SLAM based on Particle Filter in Geometry Feature-Less Environments</a><details><summary>摘要</summary>本文针对粒子滤波激光雷达SLAM在几何特征匮乏场景下因约束不足导致精度严重下降的问题，提出一种基于深度学习的抗退化系统。<br>
◆ 设计尺度不变的线性映射将连续空间坐标转换为离散索引，并提出基于高斯模型的数据增强方法，有效缓解粒子数量变化对特征分布的影响。<br>
◆ 构建结合ResNet与Transformer的退化检测模型，通过审视粒子群分布识别退化状态。<br>
◆ 设计自适应抗退化策略，在重采样过程中进行融合与扰动以提供丰富准确的位姿优化初值，并采用粗细匹配的分层位姿优化，根据退化程度自适应调整优化频率与传感器可信度，增强全局最优位姿搜索能力。<br>
◆ 通过消融实验验证了模型最优性以及图像矩阵方法与GPU对计算时间的改进，并通过仿真与真实实验验证了系统在不同场景下的性能。</details></td></tr>
<tr><td>2025.07.24</td><td><a href="https://arxiv.org/pdf/2507.18317">AF-RLIO: Adaptive Fusion of Radar-LiDAR-Inertial Information for Robust Odometry in Challenging Environments</a><details><summary>摘要</summary>本文针对烟雾、隧道和恶劣天气等复杂环境下单一传感器里程计性能退化的问题，提出AF-RLIO自适应融合4D毫米波雷达、LiDAR、IMU和GPS的鲁棒里程计方法。<br>
◆ 预处理模块利用雷达数据辅助LiDAR剔除动态点，并判断LiDAR环境退化程度。<br>
◆ 动态感知多模态里程计选择合适的点云进行扫描到地图匹配，并通过迭代误差状态卡尔曼滤波与IMU紧耦合。<br>
◆ 因子图优化模块平衡里程计与GPS权重，构建位姿图进行优化。<br>
◆ 在数据集和真实机器人环境中评估，在烟雾和隧道等挑战性条件下优于现有方法。</details></td></tr>
<tr><td>2025.07.17</td><td><a href="https://arxiv.org/pdf/2502.19242">BEV-LIO(LC): BEV Image Assisted LiDAR-Inertial Odometry with Loop Closure</a> · <a href="https://github.com/HxCa1/BEV-LIO-LC">代码</a><details><summary>摘要</summary>本论文提出BEV-LIO(LC)框架，旨在解决激光雷达惯性里程计中几何配准与闭环检测难以兼顾效率与精度的问题，通过将激光点云投影为BEV图像并结合CNN特征提取实现高效匹配与闭环。<br>
◆ 通过点密度归一化将LiDAR点云投影为BEV图像，实现高效特征提取与匹配。<br>
◆ 采用轻量级CNN从BEV图像中提取局部与全局描述子，局部描述子配合FAST关键点构建重投影误差，全局描述子用于闭环检测。<br>
◆ 将重投影误差最小化与点到面配准统一集成于迭代扩展卡尔曼滤波(iEKF)中。<br>
◆ 后端利用全局描述子构建KD树索引的关键帧数据库进行闭环检测，检测到闭环后由RANSAC计算粗变换作为ICP初值，精化变换后与里程计因子一同加入因子图以提升全局一致性。<br>
◆ 在多种LiDAR类型和场景下的实验表明，该方法优于现有先进方法，取得有竞争力的定位精度。</details></td></tr>
<tr><td>2025.07.14</td><td><a href="https://arxiv.org/pdf/2507.10376">Raci-Net: Ego-vehicle Odometry Estimation in Adverse Weather Conditions</a><details><summary>摘要</summary>本文针对自动驾驶在雨雪、光照变化等恶劣天气下视觉等感知传感器性能退化导致里程计精度下降的问题，提出Raci-Net，一种融合视觉、惯性测量单元与毫米波雷达数据的深度学习运动估计模型。<br>
◆ 采用先进的传感器融合技术，根据当前环境状况动态调整各传感器的贡献权重。<br>
◆ 利用毫米波雷达在恶劣天气下的鲁棒性，补偿视觉传感器在低能见度条件下的局限性。<br>
◆ 系统探索了基于雷达的里程计最新进展，验证雷达作为位姿估计系统关键组件的价值。<br>
◆ 在Boreas数据集上进行实验，结果表明模型在清晰和退化环境下均具备良好的鲁棒性与有效性。<br>
◆ 相比现有方法在常见技术故障下表现良好但对天气因素敏感，本方法显著提升了恶劣环境下的里程计估计精度与可靠性。</details></td></tr>
<tr><td>2025.07.11</td><td><a href="https://arxiv.org/pdf/2507.08364">Towards Robust Sensor-Fusion Ground SLAM: A Comprehensive Benchmark and A Resilient Framework</a><details><summary>摘要</summary>针对地面SLAM在挑战性场景下鲁棒性不足及缺乏标准化评估基准的问题，本文提出M3DGR数据集与Ground-Fusion++弹性多传感器融合框架。<br>
◆ 构建M3DGR传感器丰富基准数据集，系统性地引入视觉挑战、LiDAR退化、车轮打滑和GNSS拒止等退化模式。<br>
◆ 在M3DGR上对40个SLAM系统进行全面评估，揭示其在真实挑战条件下的鲁棒性与局限性。<br>
◆ 提出模块化多传感器融合框架Ground-Fusion++，耦合GNSS、RGB-D、LiDAR、IMU和轮式里程计实现自适应传感器选择。<br>
◆ 实验表明Ground-Fusion++在多种退化场景下均表现出鲁棒性能，有效应对传感器失效与环境变化。</details></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.04321">Lidar Variability: A Novel Dataset and Comparative Study of Solid-State and Spinning Lidars</a><details><summary>摘要</summary>本文针对固态与旋转式激光雷达缺乏统一对比数据集、尤其缺少 dome 形 Mid-360 与其他雷达并列评测的问题，构建了包含多类型雷达的新数据集并开展基准比较研究。<br>
◆ 数据集涵盖低成本固态雷达 Livox Avia、dome 形 Mid-360 以及高端旋转式 Ouster OS 系列，填补了现有数据集不含 dome 形雷达的空白。<br>
◆ 在无 IMU 辅助的里程计条件下，对多种最先进 SLAM 算法在该异构传感器数据上进行基准评测，揭示了低成本固态与高端旋转雷达的性能差异。<br>
◆ 定量分析了点到点、点到面及混合配准方法在室内外点云数据上的表现。<br>
◆ 为跨异构激光雷达平台的 SLAM 与三维重建研究提供了基础参考。</details></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.04311">Vibration-aware Lidar-Inertial Odometry based on Point-wise Post-Undistortion Uncertainty</a><details><summary>摘要</summary>本文针对高速地面机器人在非结构化地形上产生剧烈高频振动导致激光雷达扫描畸变、现有去畸变方法难以兼顾精度与效率的问题，提出了一种基于逐点去畸变后不确定性的振动感知激光雷达惯性里程计方法。<br>
◆ 首次建模了线振动与角振动引起的去畸变误差，并为每个点赋予去畸变后不确定性。<br>
◆ 利用该不确定性指导点到地图匹配，构建不确定性感知残差，并通过迭代卡尔曼滤波更新里程计状态。<br>
◆ 在多个公开数据集及自采数据上进行了振动平台与移动平台实验。<br>
◆ 实验结果表明，在激光雷达经历剧烈振动时，该方法性能优于其他对比方法。</details></td></tr>
<tr><td>2025.07.02</td><td><a href="https://arxiv.org/pdf/2506.09548">Tightly-Coupled LiDAR-IMU-Leg Odometry with Online Learned Leg Kinematics Incorporating Foot Tactile Information</a> · <a href="https://takuokawara.github.io/RAL2025_project_page/">代码</a><details><summary>摘要</summary>本文针对无特征环境和可变形地形下四足机器人里程计易失效的问题，提出紧耦合LiDAR-IMU-腿里程计方法，核心是引入在线学习的神经腿运动学模型。<br>
◆ 该神经腿运动学模型融合足底触觉信息（足部反作用力），隐式表达机器人与地面间的非线性动力学关系。<br>
◆ 模型支持在线训练，可自适应机器人负载变化（如配送、运输任务）和不同地形条件。<br>
◆ 提出神经自适应腿里程计因子及基于模型运动预测的在线不确定性估计，在统一因子图中联合优化模型在线训练与里程计估计，保证二者一致性。<br>
◆ 在沙地（无特征且地形可变形）和校园（沥青、砾石、草地等多种地形）两类挑战场景中开展真实四足机器人实验。<br>
◆ 实验结果表明，融合神经腿运动学模型的里程计性能优于现有先进方法。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-06">2025-06 · 9 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 9 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.06.26</td><td><a href="https://arxiv.org/pdf/2506.21077">CURL-SLAM: Continuous and Compact LiDAR Mapping</a><p>本文针对传统LiDAR SLAM点云地图存储量大、难以兼顾连续性与紧凑性的问题，提出利用CURL球谐隐式表示构建可更新、可定位的连续紧凑地图范式CURL-SLAM。<br>
◆ 基于CURL球谐隐式编码生成紧凑三维地图，支持可变密度的连续重建，并在回环闭合后实现全局地图一致性。<br>
◆ 不同于主流ICP LiDAR里程计，CURL-SLAM为CURL定制了独特的位姿估计优化问题，并扩展至局部Bundle Adjustment，实现位姿精化与地图修正同步进行。<br>
◆ 实验表明CURL-SLAM达到当前最优的三维建图质量，LiDAR轨迹精度具竞争力。<br>
◆ 在CPU上实现传感器速率实时性能（10 Hz）。<br>
◆ 作者将向社区开源CURL-SLAM实现。</p></td></tr>
<tr><td>2025.06.26</td><td><a href="https://arxiv.org/pdf/2405.09780">EFEAR-4D: Ego-Velocity Filtering for Efficient and Accurate 4D radar Odometry</a> · <a href="https://github.com/CLASS-Lab/EFEAR-4D">代码</a><p>本文针对极端天气下传统传感器里程计易失效的问题，提出EFEAR-4D，一种无需学习的4D毫米波雷达里程计方法，利用多普勒速度信息实现高精度自车速度估计与位姿推算。<br>
◆ 精细利用多普勒速度信息进行鲁棒的自车速度估计，为里程计提供高精度先验初值。<br>
◆ 通过动态物体剔除与有效的区域化特征提取，增强对点云稀疏性和噪声的鲁棒性。<br>
◆ 在兩個公开4D雷达数据集上验证，在多种条件下均达到当前最优的可靠性与定位精度。<br>
◆ 采集了同一路线但不同雷达安装高度的数据集，揭示了雷达高度对点云质量的显著影响，为实际部署提供重要参考。<br>
◆ 方法与数据集将开源，代码与数据即将发布于 https://github.com/CLASS-Lab/EFEAR-4D 。</p></td></tr>
<tr><td>2025.06.23</td><td><a href="https://arxiv.org/pdf/2506.18583">PG-LIO: Photometric-Geometric fusion for Robust LiDAR-Inertial Odometry</a> · <a href="https://github.com/ntnu-arl/mimosa">代码</a><p>针对传统激光惯性里程计在几何结构缺失场景下易退化失效的问题，本文提出PG-LIO，一种融合激光雷达光度与几何信息及IMU惯性约束的实时鲁棒LIO方法。<br>
◆ 将光度信息、几何信息与IMU约束统一集成到滑动窗口因子图中进行实时优化。<br>
◆ 方法能够同时利用激光雷达采样的几何结构与光度（强度）信息，弥补单一几何约束在自相似环境下的不足。<br>
◆ 在几何结构良好的场景中精度与当前最优LIO方法相当，在退化场景中显著优于现有方法（包括同样融合强度的方法）。<br>
◆ 在几何自相似的隧道中以平均7.5m/s（最高10.8m/s）飞行1km的有人驾驶空中轨迹上仅产生约1m漂移。<br>
◆ 作者承诺开源代码以惠及社区。</p></td></tr>
<tr><td>2025.06.21</td><td><a href="https://arxiv.org/pdf/2506.17775">Optimizing Exploration with a New Uncertainty Framework for Active SLAM Systems</a><p>本文针对Active SLAM中智能体轨迹影响地图估计精度的问题，提出基于不确定性地图（UM）的概率建模方法，以优化探索规划与停止条件。<br>
◆ 提出不确定性地图（UM），用概率分布刻画地图中不确定区域，并据此定义不确定性前沿（UF）作为探索-利用目标与潜在停止准则。<br>
◆ 引入基于KL散度的符号相对熵（SiREn），同时度量覆盖度与不确定性，通过易理解的参数平衡探索与利用。<br>
◆ 方法不依赖特定SLAM配置，兼容相机、LiDAR及多传感器融合等多种传感器类型。<br>
◆ 结合UF规划系统，使智能体能够自主探索开放空间，该行为在以往Active SLAM文献中未见报道。<br>
◆ 代码以ROS节点形式开源，生成数据公开可用，便于复现、验证与推广。</p></td></tr>
<tr><td>2025.06.19</td><td><a href="https://arxiv.org/pdf/2506.18844">Reproducible Evaluation of Camera Auto-Exposure Methods in the Field: Platform, Benchmark and Lessons Learned</a> · <a href="https://github.com/norlab-ulaval/TFR24">代码</a><p>本文针对自动曝光方法因依赖环境且传统在线评测导致实验不可复现的问题，提出基于图像模拟器的离线可复现评测方法，并构建BorealHDR多曝光立体数据集及其扩展。<br>
◆ 利用可在任意曝光时间生成图像的模拟器，结合BorealHDR数据集实现离线评测，模拟图像与真值图像的RMSE低于1.78%。<br>
◆ 数据集覆盖59条轨迹、13.4公里，包含不同时段重复采集以评估光照变化影响，并提供激光惯性里程计位姿地图与GNSS数据。<br>
◆ 对八种自动曝光方法进行基准测试，结论是经典自动曝光方法仍是该领域最佳表现者。<br>
◆ 详细公开背包采集平台的硬件、电气组件与性能规格，并分享在25公里以上多环境部署中获得的经验教训。<br>
◆ 代码与数据集在线公开，支持可复现研究。</p></td></tr>
<tr><td>2025.06.19</td><td><a href="https://arxiv.org/pdf/2506.15983">A Low-Cost Portable Lidar-based Mobile Mapping System on an Android Smartphone</a> · <a href="https://github.com/OSUPCVLab/marslogger_android/releases/tag/v2.1">代码</a><p>本文针对现有移动建图方案成本高或精度受限的问题，提出一种基于Android智能手机的低成本便携式激光雷达移动建图系统。<br>
◆ 系统集成激光雷达单元、Android智能手机与RTK-GNSS杆，总物料成本低于2000美元，重量约1公斤，兼顾经济性与便携性。<br>
◆ 在Android平台用NDK实现激光雷达惯性里程计，并同步记录激光雷达、广角相机、IMU与GNSS多传感器数据。<br>
◆ 论文详细介绍了系统设计、多传感器标定与时间同步方法。<br>
◆ 对系统的跟踪与建图性能进行了实验评估。<br>
◆ 系统设计与软件已开源发布，便于社区复现与后续研究。</p></td></tr>
<tr><td>2025.06.13</td><td><a href="https://arxiv.org/pdf/2505.04438">Do We Still Need to Work on Odometry for Autonomous Driving?</a><p>本文质疑自动驾驶领域是否仍需深入研究里程计，并提出仅直接积分轮速编码器与陀螺仪偏航角速度的最简OG里程计算法来评估其精度。<br>
◆ 方法要点：OG里程计仅融合轮式编码器数据与陀螺仪偏航率测量，计算开销极低，无需复杂传感器配置。<br>
◆ 实验结果表明，OG里程计在多数场景下可超越当前最先进的雷达-惯性SE(2)里程计，且计算成本仅为其一小部分。<br>
◆ 在Boreas排行榜上，OG里程计以0.20%的相对平移误差位居榜首，优于第二名的0.26%。<br>
◆ 激光雷达-惯性方法虽精度更高，但计算负载比OG里程计高出三个数量级。<br>
◆ 通过暴风雪中不同驾驶行为的数据故意违反无滑移假设进行极限测试，发现需要相当严重的打滑才会导致OG里程计位姿估计不理想。</p></td></tr>
<tr><td>2025.06.11</td><td><a href="https://arxiv.org/pdf/2506.09583">VAULT: A Mobile Mapping System for ROS 2-based Autonomous Robots</a><p>本文针对农业与林业等室外场景中自主机器人难以实时定位与一致建图的问题，提出基于ROS 2的移动测绘系统VAULT原型，通过多传感器融合实现室内外鲁棒定位。<br>
◆ 融合GNSS、视觉惯性里程计、IMU数据与扩展卡尔曼滤波，生成可靠的3D里程计。<br>
◆ 引入视觉SLAM进一步提升定位精度，并构建完整的三维点云地图。<br>
◆ 系统基于ROS 2架构搭建，集成多种传感器以兼顾室内外定位需求。<br>
◆ 为自主移动机器人提供兼顾精度与鲁棒性的室外定位与建图综合解决方案。</p></td></tr>
<tr><td>2025.06.09</td><td><a href="https://arxiv.org/pdf/2506.08061">Adaptive Per-Tree Canopy Volume Estimation Using Mobile LiDAR in Structured and Unstructured Orchards</a><p>本文针对移动LiDAR在结构化与非结构化果园中难以实时、自适应估计单棵树冠体积的问题，提出融合LiDAR-惯性里程计、自适应分割与几何重建的实时处理管线。<br>
◆ 方法不依赖静态扫描或假设果园结构均匀，可适应不同田间几何形态。<br>
◆ 采用DBSCAN与谱聚类相结合的混合聚类策略，实现稳健的单树分割。<br>
◆ 在开心果和巴旦木两个商业果园验证，单树分割成功率分别为93%和80%。<br>
◆ 估计的树冠体积与无人机-derived体积估计高度一致。<br>
◆ 推动了结构多样果园环境下可扩展、非侵入式的树木监测。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.06.26</td><td><a href="https://arxiv.org/pdf/2506.21077">CURL-SLAM: Continuous and Compact LiDAR Mapping</a><details><summary>摘要</summary>本文针对传统LiDAR SLAM点云地图存储量大、难以兼顾连续性与紧凑性的问题，提出利用CURL球谐隐式表示构建可更新、可定位的连续紧凑地图范式CURL-SLAM。<br>
◆ 基于CURL球谐隐式编码生成紧凑三维地图，支持可变密度的连续重建，并在回环闭合后实现全局地图一致性。<br>
◆ 不同于主流ICP LiDAR里程计，CURL-SLAM为CURL定制了独特的位姿估计优化问题，并扩展至局部Bundle Adjustment，实现位姿精化与地图修正同步进行。<br>
◆ 实验表明CURL-SLAM达到当前最优的三维建图质量，LiDAR轨迹精度具竞争力。<br>
◆ 在CPU上实现传感器速率实时性能（10 Hz）。<br>
◆ 作者将向社区开源CURL-SLAM实现。</details></td></tr>
<tr><td>2025.06.26</td><td><a href="https://arxiv.org/pdf/2405.09780">EFEAR-4D: Ego-Velocity Filtering for Efficient and Accurate 4D radar Odometry</a> · <a href="https://github.com/CLASS-Lab/EFEAR-4D">代码</a><details><summary>摘要</summary>本文针对极端天气下传统传感器里程计易失效的问题，提出EFEAR-4D，一种无需学习的4D毫米波雷达里程计方法，利用多普勒速度信息实现高精度自车速度估计与位姿推算。<br>
◆ 精细利用多普勒速度信息进行鲁棒的自车速度估计，为里程计提供高精度先验初值。<br>
◆ 通过动态物体剔除与有效的区域化特征提取，增强对点云稀疏性和噪声的鲁棒性。<br>
◆ 在兩個公开4D雷达数据集上验证，在多种条件下均达到当前最优的可靠性与定位精度。<br>
◆ 采集了同一路线但不同雷达安装高度的数据集，揭示了雷达高度对点云质量的显著影响，为实际部署提供重要参考。<br>
◆ 方法与数据集将开源，代码与数据即将发布于 https://github.com/CLASS-Lab/EFEAR-4D 。</details></td></tr>
<tr><td>2025.06.23</td><td><a href="https://arxiv.org/pdf/2506.18583">PG-LIO: Photometric-Geometric fusion for Robust LiDAR-Inertial Odometry</a> · <a href="https://github.com/ntnu-arl/mimosa">代码</a><details><summary>摘要</summary>针对传统激光惯性里程计在几何结构缺失场景下易退化失效的问题，本文提出PG-LIO，一种融合激光雷达光度与几何信息及IMU惯性约束的实时鲁棒LIO方法。<br>
◆ 将光度信息、几何信息与IMU约束统一集成到滑动窗口因子图中进行实时优化。<br>
◆ 方法能够同时利用激光雷达采样的几何结构与光度（强度）信息，弥补单一几何约束在自相似环境下的不足。<br>
◆ 在几何结构良好的场景中精度与当前最优LIO方法相当，在退化场景中显著优于现有方法（包括同样融合强度的方法）。<br>
◆ 在几何自相似的隧道中以平均7.5m/s（最高10.8m/s）飞行1km的有人驾驶空中轨迹上仅产生约1m漂移。<br>
◆ 作者承诺开源代码以惠及社区。</details></td></tr>
<tr><td>2025.06.21</td><td><a href="https://arxiv.org/pdf/2506.17775">Optimizing Exploration with a New Uncertainty Framework for Active SLAM Systems</a><details><summary>摘要</summary>本文针对Active SLAM中智能体轨迹影响地图估计精度的问题，提出基于不确定性地图（UM）的概率建模方法，以优化探索规划与停止条件。<br>
◆ 提出不确定性地图（UM），用概率分布刻画地图中不确定区域，并据此定义不确定性前沿（UF）作为探索-利用目标与潜在停止准则。<br>
◆ 引入基于KL散度的符号相对熵（SiREn），同时度量覆盖度与不确定性，通过易理解的参数平衡探索与利用。<br>
◆ 方法不依赖特定SLAM配置，兼容相机、LiDAR及多传感器融合等多种传感器类型。<br>
◆ 结合UF规划系统，使智能体能够自主探索开放空间，该行为在以往Active SLAM文献中未见报道。<br>
◆ 代码以ROS节点形式开源，生成数据公开可用，便于复现、验证与推广。</details></td></tr>
<tr><td>2025.06.19</td><td><a href="https://arxiv.org/pdf/2506.18844">Reproducible Evaluation of Camera Auto-Exposure Methods in the Field: Platform, Benchmark and Lessons Learned</a> · <a href="https://github.com/norlab-ulaval/TFR24">代码</a><details><summary>摘要</summary>本文针对自动曝光方法因依赖环境且传统在线评测导致实验不可复现的问题，提出基于图像模拟器的离线可复现评测方法，并构建BorealHDR多曝光立体数据集及其扩展。<br>
◆ 利用可在任意曝光时间生成图像的模拟器，结合BorealHDR数据集实现离线评测，模拟图像与真值图像的RMSE低于1.78%。<br>
◆ 数据集覆盖59条轨迹、13.4公里，包含不同时段重复采集以评估光照变化影响，并提供激光惯性里程计位姿地图与GNSS数据。<br>
◆ 对八种自动曝光方法进行基准测试，结论是经典自动曝光方法仍是该领域最佳表现者。<br>
◆ 详细公开背包采集平台的硬件、电气组件与性能规格，并分享在25公里以上多环境部署中获得的经验教训。<br>
◆ 代码与数据集在线公开，支持可复现研究。</details></td></tr>
<tr><td>2025.06.19</td><td><a href="https://arxiv.org/pdf/2506.15983">A Low-Cost Portable Lidar-based Mobile Mapping System on an Android Smartphone</a> · <a href="https://github.com/OSUPCVLab/marslogger_android/releases/tag/v2.1">代码</a><details><summary>摘要</summary>本文针对现有移动建图方案成本高或精度受限的问题，提出一种基于Android智能手机的低成本便携式激光雷达移动建图系统。<br>
◆ 系统集成激光雷达单元、Android智能手机与RTK-GNSS杆，总物料成本低于2000美元，重量约1公斤，兼顾经济性与便携性。<br>
◆ 在Android平台用NDK实现激光雷达惯性里程计，并同步记录激光雷达、广角相机、IMU与GNSS多传感器数据。<br>
◆ 论文详细介绍了系统设计、多传感器标定与时间同步方法。<br>
◆ 对系统的跟踪与建图性能进行了实验评估。<br>
◆ 系统设计与软件已开源发布，便于社区复现与后续研究。</details></td></tr>
<tr><td>2025.06.13</td><td><a href="https://arxiv.org/pdf/2505.04438">Do We Still Need to Work on Odometry for Autonomous Driving?</a><details><summary>摘要</summary>本文质疑自动驾驶领域是否仍需深入研究里程计，并提出仅直接积分轮速编码器与陀螺仪偏航角速度的最简OG里程计算法来评估其精度。<br>
◆ 方法要点：OG里程计仅融合轮式编码器数据与陀螺仪偏航率测量，计算开销极低，无需复杂传感器配置。<br>
◆ 实验结果表明，OG里程计在多数场景下可超越当前最先进的雷达-惯性SE(2)里程计，且计算成本仅为其一小部分。<br>
◆ 在Boreas排行榜上，OG里程计以0.20%的相对平移误差位居榜首，优于第二名的0.26%。<br>
◆ 激光雷达-惯性方法虽精度更高，但计算负载比OG里程计高出三个数量级。<br>
◆ 通过暴风雪中不同驾驶行为的数据故意违反无滑移假设进行极限测试，发现需要相当严重的打滑才会导致OG里程计位姿估计不理想。</details></td></tr>
<tr><td>2025.06.11</td><td><a href="https://arxiv.org/pdf/2506.09583">VAULT: A Mobile Mapping System for ROS 2-based Autonomous Robots</a><details><summary>摘要</summary>本文针对农业与林业等室外场景中自主机器人难以实时定位与一致建图的问题，提出基于ROS 2的移动测绘系统VAULT原型，通过多传感器融合实现室内外鲁棒定位。<br>
◆ 融合GNSS、视觉惯性里程计、IMU数据与扩展卡尔曼滤波，生成可靠的3D里程计。<br>
◆ 引入视觉SLAM进一步提升定位精度，并构建完整的三维点云地图。<br>
◆ 系统基于ROS 2架构搭建，集成多种传感器以兼顾室内外定位需求。<br>
◆ 为自主移动机器人提供兼顾精度与鲁棒性的室外定位与建图综合解决方案。</details></td></tr>
<tr><td>2025.06.09</td><td><a href="https://arxiv.org/pdf/2506.08061">Adaptive Per-Tree Canopy Volume Estimation Using Mobile LiDAR in Structured and Unstructured Orchards</a><details><summary>摘要</summary>本文针对移动LiDAR在结构化与非结构化果园中难以实时、自适应估计单棵树冠体积的问题，提出融合LiDAR-惯性里程计、自适应分割与几何重建的实时处理管线。<br>
◆ 方法不依赖静态扫描或假设果园结构均匀，可适应不同田间几何形态。<br>
◆ 采用DBSCAN与谱聚类相结合的混合聚类策略，实现稳健的单树分割。<br>
◆ 在开心果和巴旦木两个商业果园验证，单树分割成功率分别为93%和80%。<br>
◆ 估计的树冠体积与无人机-derived体积估计高度一致。<br>
◆ 推动了结构多样果园环境下可扩展、非侵入式的树木监测。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-05">2025-05 · 6 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 6 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.05.30</td><td><a href="https://arxiv.org/pdf/2407.07589">MSC-LIO: An MSCKF-Based LiDAR-Inertial Odometry with Same-Plane Cluster Tracking</a><p>本文针对LiDAR惯性里程计中MSCKF框架研究不足的问题，提出了一种基于MSCKF的紧耦合LiDAR惯性里程计MSC-LIO，并设计了同平面聚类跟踪与时间延迟估计方法。<br>
◆ 提出高效LiDAR同平面聚类（LSPC）跟踪方法，无需显式特征提取即可实现帧间数据关联。<br>
◆ 基于跟踪的LSPC构建多状态约束测量模型，将MSCKF框架成功引入LiDAR里程计。<br>
◆ 提出基于点速度的LiDAR-IMU时间延迟（LITD）估计方法，可由LSPC跟踪直接推导。<br>
◆ 在公开数据集和真实环境中验证，精度与效率均优于现有先进方法。<br>
◆ 消融实验表明数据关联效率提升近3倍，LITD估计准确有效，且算法在边缘设备上实现了优异的实时性能。</p></td></tr>
<tr><td>2025.05.28</td><td><a href="https://arxiv.org/pdf/2408.05719">MR-ULINS: A Tightly-Coupled UWB-LiDAR-Inertial Estimator with Multi-Epoch Outlier Rejection</a><p>本文针对UWB受系统测距误差和非视距信号影响导致定位鲁棒性下降的问题，提出在MSCKF框架下紧耦合UWB测距、LiDAR帧间和IMU测量的UWB-LiDAR-惯性估计器MR-ULINS。<br>
◆ 对时钟漂移、天线相位中心偏移等系统测距误差进行精确建模，并在线上估计与补偿。<br>
◆ 利用LIO的相对精度提出多历元UWB非视距异常值剔除算法，通过滑动窗口内所有测距测量的一致性检验来剔除NLOS。<br>
◆ 在严重NLOS干扰的复杂室内环境中实现约0.1米的定位精度。<br>
◆ 消融实验表明在线误差估计和多历元异常值剔除能有效提升定位精度。<br>
◆ 在LiDAR退化场景和基站稀疏的UWB挑战条件下仍保持高精度与鲁棒性。</p></td></tr>
<tr><td>2025.05.16</td><td><a href="https://arxiv.org/pdf/2505.10847">Robust 2D lidar-based SLAM in arboreal environments without IMU/GNSS</a><p>本文针对林果环境中树冠遮挡GNSS信号、现有SLAM难以稳定工作的问题，提出一种无需IMU/GNSS、仅基于2D激光雷达的鲁棒SLAM方法。<br>
◆ 方法核心是利用改进豪斯多夫距离（MHD）度量实现扫描匹配，无需复杂特征提取即可获得高精度、鲁棒的位姿估计。<br>
◆ 相比3D激光雷达方案，该方法处理与存储需求更低、成本更具优势，适合农业移动机器人部署。<br>
◆ 在公开数据集上采用多种指标验证鲁棒性，并与A-LOAM等先进算法对比。<br>
◆ 实验结果显示，所提方法的位置误差和角度误差更低，在GNSS拒止环境下保持更高精度与韧性。<br>
◆ 工作为精准农业中挑战性户外环境下的可靠自主导航提供了新途径。</p></td></tr>
<tr><td>2025.05.13</td><td><a href="https://arxiv.org/pdf/2505.08388">MDF: Multi-Modal Data Fusion with CNN-Based Object Detection for Enhanced Indoor Localization Using LiDAR-SLAM</a><p>本文针对GPS缺失的室内环境定位精度不足问题，提出一种融合2D LiDAR与IMU的手持室内定位系统，并结合CNN目标检测与Cartographer SLAM提升定位性能。<br>
◆ 系统采用2D LiDAR与IMU集成方案，相比3D LiDAR具备快速处理、低成本可扩展和实时适应优势。<br>
◆ 引入CNN驱动的目标检测框架，增强在杂乱或动态环境中的建图与定位鲁棒性。<br>
◆ 基于ROS中的Cartographer SLAM进行优化，显著降低绝对轨迹误差达21.03%。<br>
◆ 平均x位置误差为-0.884米（括号内为1.976米），定位精度优于SC-ALOAM等现有方法。<br>
◆ CNN目标检测的集成使系统性能超越现有方法26.09%，适用于应急响应、自主导航和工业自动化等场景。</p></td></tr>
<tr><td>2025.05.05</td><td><a href="https://arxiv.org/pdf/2505.02598">LiDAR-Inertial SLAM-Based Navigation and Safety-Oriented AI-Driven Control System for Skid-Steer Robots</a><p>本文针对滑移转向轮式移动机器人导航控制中AI与随机技术集成及安全标准约束的难题，提出了一套全组件实时执行的集成化导航与控制框架。<br>
◆ 采用LiDAR-惯性SLAM算法实现机器人在已建地图中的实时位姿估计，为后续控制提供精确定位基础。<br>
◆ 设计路径跟踪控制系统，根据当前位姿与期望位姿生成期望线速度与角速度指令，并通过逆运动学转化为左右两侧速度指令。<br>
◆ 提出鲁棒AI驱动控制（RAID），将径向基函数网络与新型自适应算法结合，使轮内驱动系统精确跟踪各侧运动指令。<br>
◆ RAID控制将AI生成的跟踪性能约束在预设的超调量和稳态误差限内，同时补偿建模误差、未知RBF权重和外部力，保障鲁棒性与系统稳定性。<br>
◆ 在重达4,836 kg的滑移转向机器人软地形实验中验证了所提框架的有效性与综合性能。</p></td></tr>
<tr><td>2025.05.02</td><td><a href="https://arxiv.org/pdf/2505.00995">Optimizing Indoor Farm Monitoring Efficiency Using UAV: Yield Estimation in a GNSS-Denied Cherry Tomato Greenhouse</a><p>针对温室大棚中地面机器人受基础设施限制、传感器布置困难和作业效率低的问题，本文提出一种搭载RGB-D相机、3D LiDAR和IMU的轻量级无人机系统，用于GNSS拒止环境下的樱桃番茄产量估计。<br>
◆ 采用LiDAR-惯性里程计算法实现无GNSS环境下的精确导航定位。<br>
◆ 利用3D多目标跟踪算法对樱桃番茄进行计数与重量估计。<br>
◆ 在采摘行数据集上，13.2米飞行仅用10.5秒，计数准确率达94.4%，重量估计准确率达87.5%。<br>
◆ 在生长行数据集上针对遮挡未成熟果实进行定性跟踪分析，并指出未来感知改进方向。<br>
◆ 实验结果验证了无人机在商业温室中高效执行机器人产量估计的潜力。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.05.30</td><td><a href="https://arxiv.org/pdf/2407.07589">MSC-LIO: An MSCKF-Based LiDAR-Inertial Odometry with Same-Plane Cluster Tracking</a><details><summary>摘要</summary>本文针对LiDAR惯性里程计中MSCKF框架研究不足的问题，提出了一种基于MSCKF的紧耦合LiDAR惯性里程计MSC-LIO，并设计了同平面聚类跟踪与时间延迟估计方法。<br>
◆ 提出高效LiDAR同平面聚类（LSPC）跟踪方法，无需显式特征提取即可实现帧间数据关联。<br>
◆ 基于跟踪的LSPC构建多状态约束测量模型，将MSCKF框架成功引入LiDAR里程计。<br>
◆ 提出基于点速度的LiDAR-IMU时间延迟（LITD）估计方法，可由LSPC跟踪直接推导。<br>
◆ 在公开数据集和真实环境中验证，精度与效率均优于现有先进方法。<br>
◆ 消融实验表明数据关联效率提升近3倍，LITD估计准确有效，且算法在边缘设备上实现了优异的实时性能。</details></td></tr>
<tr><td>2025.05.28</td><td><a href="https://arxiv.org/pdf/2408.05719">MR-ULINS: A Tightly-Coupled UWB-LiDAR-Inertial Estimator with Multi-Epoch Outlier Rejection</a><details><summary>摘要</summary>本文针对UWB受系统测距误差和非视距信号影响导致定位鲁棒性下降的问题，提出在MSCKF框架下紧耦合UWB测距、LiDAR帧间和IMU测量的UWB-LiDAR-惯性估计器MR-ULINS。<br>
◆ 对时钟漂移、天线相位中心偏移等系统测距误差进行精确建模，并在线上估计与补偿。<br>
◆ 利用LIO的相对精度提出多历元UWB非视距异常值剔除算法，通过滑动窗口内所有测距测量的一致性检验来剔除NLOS。<br>
◆ 在严重NLOS干扰的复杂室内环境中实现约0.1米的定位精度。<br>
◆ 消融实验表明在线误差估计和多历元异常值剔除能有效提升定位精度。<br>
◆ 在LiDAR退化场景和基站稀疏的UWB挑战条件下仍保持高精度与鲁棒性。</details></td></tr>
<tr><td>2025.05.16</td><td><a href="https://arxiv.org/pdf/2505.10847">Robust 2D lidar-based SLAM in arboreal environments without IMU/GNSS</a><details><summary>摘要</summary>本文针对林果环境中树冠遮挡GNSS信号、现有SLAM难以稳定工作的问题，提出一种无需IMU/GNSS、仅基于2D激光雷达的鲁棒SLAM方法。<br>
◆ 方法核心是利用改进豪斯多夫距离（MHD）度量实现扫描匹配，无需复杂特征提取即可获得高精度、鲁棒的位姿估计。<br>
◆ 相比3D激光雷达方案，该方法处理与存储需求更低、成本更具优势，适合农业移动机器人部署。<br>
◆ 在公开数据集上采用多种指标验证鲁棒性，并与A-LOAM等先进算法对比。<br>
◆ 实验结果显示，所提方法的位置误差和角度误差更低，在GNSS拒止环境下保持更高精度与韧性。<br>
◆ 工作为精准农业中挑战性户外环境下的可靠自主导航提供了新途径。</details></td></tr>
<tr><td>2025.05.13</td><td><a href="https://arxiv.org/pdf/2505.08388">MDF: Multi-Modal Data Fusion with CNN-Based Object Detection for Enhanced Indoor Localization Using LiDAR-SLAM</a><details><summary>摘要</summary>本文针对GPS缺失的室内环境定位精度不足问题，提出一种融合2D LiDAR与IMU的手持室内定位系统，并结合CNN目标检测与Cartographer SLAM提升定位性能。<br>
◆ 系统采用2D LiDAR与IMU集成方案，相比3D LiDAR具备快速处理、低成本可扩展和实时适应优势。<br>
◆ 引入CNN驱动的目标检测框架，增强在杂乱或动态环境中的建图与定位鲁棒性。<br>
◆ 基于ROS中的Cartographer SLAM进行优化，显著降低绝对轨迹误差达21.03%。<br>
◆ 平均x位置误差为-0.884米（括号内为1.976米），定位精度优于SC-ALOAM等现有方法。<br>
◆ CNN目标检测的集成使系统性能超越现有方法26.09%，适用于应急响应、自主导航和工业自动化等场景。</details></td></tr>
<tr><td>2025.05.05</td><td><a href="https://arxiv.org/pdf/2505.02598">LiDAR-Inertial SLAM-Based Navigation and Safety-Oriented AI-Driven Control System for Skid-Steer Robots</a><details><summary>摘要</summary>本文针对滑移转向轮式移动机器人导航控制中AI与随机技术集成及安全标准约束的难题，提出了一套全组件实时执行的集成化导航与控制框架。<br>
◆ 采用LiDAR-惯性SLAM算法实现机器人在已建地图中的实时位姿估计，为后续控制提供精确定位基础。<br>
◆ 设计路径跟踪控制系统，根据当前位姿与期望位姿生成期望线速度与角速度指令，并通过逆运动学转化为左右两侧速度指令。<br>
◆ 提出鲁棒AI驱动控制（RAID），将径向基函数网络与新型自适应算法结合，使轮内驱动系统精确跟踪各侧运动指令。<br>
◆ RAID控制将AI生成的跟踪性能约束在预设的超调量和稳态误差限内，同时补偿建模误差、未知RBF权重和外部力，保障鲁棒性与系统稳定性。<br>
◆ 在重达4,836 kg的滑移转向机器人软地形实验中验证了所提框架的有效性与综合性能。</details></td></tr>
<tr><td>2025.05.02</td><td><a href="https://arxiv.org/pdf/2505.00995">Optimizing Indoor Farm Monitoring Efficiency Using UAV: Yield Estimation in a GNSS-Denied Cherry Tomato Greenhouse</a><details><summary>摘要</summary>针对温室大棚中地面机器人受基础设施限制、传感器布置困难和作业效率低的问题，本文提出一种搭载RGB-D相机、3D LiDAR和IMU的轻量级无人机系统，用于GNSS拒止环境下的樱桃番茄产量估计。<br>
◆ 采用LiDAR-惯性里程计算法实现无GNSS环境下的精确导航定位。<br>
◆ 利用3D多目标跟踪算法对樱桃番茄进行计数与重量估计。<br>
◆ 在采摘行数据集上，13.2米飞行仅用10.5秒，计数准确率达94.4%，重量估计准确率达87.5%。<br>
◆ 在生长行数据集上针对遮挡未成熟果实进行定性跟踪分析，并指出未来感知改进方向。<br>
◆ 实验结果验证了无人机在商业温室中高效执行机器人产量估计的潜力。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-04">2025-04 · 7 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 7 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.04.29</td><td><a href="https://arxiv.org/pdf/2504.20615">Multi-Sensor Fusion for Quadruped Robot State Estimation using Invariant Filtering and Smoothing</a><p>本文针对四足机器人基于本体感知的状态估计易产生位置漂移（尤其是z轴）的问题，提出基于不变扩展卡尔曼滤波（InEKF）与不变平滑器（IS）的多传感器融合框架E-InEKF和E-IS，融合运动学、IMU、LiDAR与GPS数据。<br>
◆ 推导了满足群仿射性质的观测模型，将LiDAR里程计与GPS观测统一集成到InEKF和IS框架中。<br>
◆ LiDAR里程计通过并行线程上的ICP配准引入，保持了本体感知状态估计的计算效率。<br>
◆ 在KAIST HOUND2机器人上开展室内外实验，与LIO-SAM、FAST-LIO2等LiDAR里程计方法对比，相对位置误差更低。<br>
◆ 绝对轨迹误差显著降低，室内提升最高28%，室外提升最高40%。<br>
◆ 对比了E-InEKF与E-IS的计算效率与精度，为该融合框架的工程选型提供依据。</p></td></tr>
<tr><td>2025.04.29</td><td><a href="https://arxiv.org/pdf/2504.20380">LPVIMO-SAM: Tightly-coupled LiDAR/Polarization Vision/Inertial/Magnetometer/Optical Flow Odometry via Smoothing and Mapping</a> · <a href="https://github.com/junxiaofanchen/LPVIMO-SAM">代码</a><p>该论文提出LPVIMO-SAM框架，旨在解决LiDAR退化、低纹理及特征稀缺环境下高精度鲁棒实时状态估计与建图问题，通过紧耦合融合LiDAR、偏振视觉、惯性单元、磁力计和光流实现。<br>
◆ 框架由偏振视觉-惯性子系统与LiDAR/惯性/磁力计/光流子系统两部分组成，实现多传感器紧耦合融合。<br>
◆ 利用偏振视觉提取场景偏振信息，增强视觉/惯性里程计在低特征低纹理场景下的鲁棒性。<br>
◆ 磁力计获取航向角，光流获取速度与高度，并设计磁力计航向先验因子、光流速度观测因子和高度观测因子，通过因子图优化消除LiDAR/惯性里程计的累积误差。<br>
◆ 当两个子系统之一失效时仍能保持稳定定位，扩展了在LiDAR退化、低纹理和低特征环境中的适用性。</p></td></tr>
<tr><td>2025.04.29</td><td><a href="https://arxiv.org/pdf/2504.20339">DRO: Doppler-Aware Direct Radar Odometry</a> · <a href="https://github.com/utiasASRL/dro">代码</a><p>本文针对旋转调频连续波雷达提出一种新的SE(2)里程计方法DRO，通过直接法扫描到局部地图配准实现无需特征提取的雷达里程计。<br>
◆ 方法直接利用全部雷达强度信息进行扫描到局部地图配准，无需特征或点云提取，并估计局部连续轨迹，同时补偿运动畸变和多普勒畸变。<br>
◆ 当雷达调制模式可观测径向多普勒速度时，引入额外的多普勒约束以改进速度估计，使里程计在几何特征匮乏场景（如无特征隧道）中仍能工作。<br>
◆ 在Boreas和MulRan公开数据集及自采车载数据共超过250km道路上验证，借助陀螺仪平均相对平移误差达0.26%，优于现有方法。<br>
◆ 在具备合适多普勒调制模式的数据上，相似环境中的平移误差降至0.18%。<br>
◆ 另用移动机器人在越野环境采集1.5小时数据验证了方法的多场景适用性，并公开了实时实现代码。</p></td></tr>
<tr><td>2025.04.28</td><td><a href="https://arxiv.org/pdf/2504.19654">Transformation &amp; Translation Occupancy Grid Mapping: 2-Dimensional Deep Learning Refined SLAM</a><p>本文针对2D LiDAR SLAM在大型复杂环境中因里程计漂移和位姿估计误差导致占据栅格地图质量差的问题，提出Transformation &amp; Translation Occupancy Grid Mapping（TT-OGM）方法，将3D SLAM中的精确鲁棒位姿估计技术适配到2D场景，并利用生成对抗网络（GAN）抑制误差以提升地图质量。<br>
◆ 将3D SLAM中的准确鲁棒位姿估计技术迁移并适配到2D SLAM中，缓解动态运动与估计过程带来的噪声和误差。<br>
◆ 引入GAN进行SLAM误差校正，改善占据栅格地图噪声大、不清晰的问题。<br>
◆ 提出基于深度强化学习（DRL）的新型数据生成方法，构建足够大的数据集用于训练GAN。<br>
◆ 在拉夫堡大学采集的数据上实现实时SLAM运行验证。<br>
◆ 在多个公开大规模复杂2D占据栅格地图上验证了方法的泛化能力，生成的地图在质量、精度和可靠性上远超现有SLAM算法。</p></td></tr>
<tr><td>2025.04.23</td><td><a href="https://arxiv.org/pdf/2504.16346">Road Similarity-Based BEV-Satellite Image Matching for UGV Localization</a><p>针对GNSS拒止越野环境下无人地面车辆自主定位难题，本文提出一种基于道路相似空间的BEV感知图像与卫星地图匹配定位方法。<br>
◆ 构建鲁棒的激光雷达-惯性里程计系统，并融合激光雷达与图像数据生成车辆局部BEV感知图像，有效缓解地面视角与卫星地图间的显著视角差异。<br>
◆ 将BEV图像与卫星地图投影至道路相似空间，通过归一化互相关计算匹配得分，实现跨视角图像匹配。<br>
◆ 采用粒子滤波器估计车辆位姿的概率分布，完成高精度定位。<br>
◆ 在10公里长距离测试中定位稳定无发散，平均横向误差仅0.89米，平均平面欧氏误差3.41米。<br>
◆ 夜间条件下仍保持准确稳定的全局定位，验证了方法的鲁棒性与适应性。</p></td></tr>
<tr><td>2025.04.23</td><td><a href="https://arxiv.org/pdf/2407.08907">Tightly-Coupled LiDAR-IMU-Wheel Odometry with an Online Neural Kinematic Model Learning via Factor Graph Optimization</a><p>本文针对LiDAR在隧道、长直走廊等几何特征稀疏环境中点云退化，以及轮式机器人（尤其是滑移转向机器人）运动学模型存在非线性轮滑移和地形依赖误差的问题，提出一种融合神经网络在线学习的LiDAR-IMU-轮式里程计紧耦合算法。<br>
◆ 提出在因子图上与机器人状态一起在线训练神经网络，使学习到的运动学模型能适应当前地形条件。<br>
◆ 将神经网络在线训练与LiDAR-IMU-轮式里程计统一在同一因子图中联合求解，保持所有约束的一致性。<br>
◆ 实验验证所提网络能适应变化环境，在不同环境中实现准确里程计估计。<br>
◆ 实验确认该算法对点云退化和运动学模型非线性（如漂移导致的大轮滑移）具有鲁棒性。</p></td></tr>
<tr><td>2025.04.02</td><td><a href="https://arxiv.org/pdf/2504.01451">Dynamic Initialization for LiDAR-inertial SLAM</a><p>本文针对LiDAR-inertial SLAM在机器人运动状态下难以快速可靠初始化的问题，提出了一种鲁棒快速的动态初始化方法D-LI-Init，通过迭代对齐LiDAR里程计与IMU测量实现系统初始化。<br>
◆ 该方法将LiDAR与陀螺仪在ESIKF框架内紧耦合，利用陀螺仪补偿点云旋转畸变，并在迭代更新阶段补偿平移畸变，输出LiDAR-陀螺仪里程计以增强可靠性。<br>
◆ 该方法不要求平台静止，无论机器人运动还是静止均可完成初始化，且不受特定运动模式限制。<br>
◆ 在公开数据集和真实环境实验表明，D-LI-Init可有效适用于车辆、手持设备和无人机等多种平台。<br>
◆ 作者已开源代码和测试数据集以惠及研究社区。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.04.29</td><td><a href="https://arxiv.org/pdf/2504.20615">Multi-Sensor Fusion for Quadruped Robot State Estimation using Invariant Filtering and Smoothing</a><details><summary>摘要</summary>本文针对四足机器人基于本体感知的状态估计易产生位置漂移（尤其是z轴）的问题，提出基于不变扩展卡尔曼滤波（InEKF）与不变平滑器（IS）的多传感器融合框架E-InEKF和E-IS，融合运动学、IMU、LiDAR与GPS数据。<br>
◆ 推导了满足群仿射性质的观测模型，将LiDAR里程计与GPS观测统一集成到InEKF和IS框架中。<br>
◆ LiDAR里程计通过并行线程上的ICP配准引入，保持了本体感知状态估计的计算效率。<br>
◆ 在KAIST HOUND2机器人上开展室内外实验，与LIO-SAM、FAST-LIO2等LiDAR里程计方法对比，相对位置误差更低。<br>
◆ 绝对轨迹误差显著降低，室内提升最高28%，室外提升最高40%。<br>
◆ 对比了E-InEKF与E-IS的计算效率与精度，为该融合框架的工程选型提供依据。</details></td></tr>
<tr><td>2025.04.29</td><td><a href="https://arxiv.org/pdf/2504.20380">LPVIMO-SAM: Tightly-coupled LiDAR/Polarization Vision/Inertial/Magnetometer/Optical Flow Odometry via Smoothing and Mapping</a> · <a href="https://github.com/junxiaofanchen/LPVIMO-SAM">代码</a><details><summary>摘要</summary>该论文提出LPVIMO-SAM框架，旨在解决LiDAR退化、低纹理及特征稀缺环境下高精度鲁棒实时状态估计与建图问题，通过紧耦合融合LiDAR、偏振视觉、惯性单元、磁力计和光流实现。<br>
◆ 框架由偏振视觉-惯性子系统与LiDAR/惯性/磁力计/光流子系统两部分组成，实现多传感器紧耦合融合。<br>
◆ 利用偏振视觉提取场景偏振信息，增强视觉/惯性里程计在低特征低纹理场景下的鲁棒性。<br>
◆ 磁力计获取航向角，光流获取速度与高度，并设计磁力计航向先验因子、光流速度观测因子和高度观测因子，通过因子图优化消除LiDAR/惯性里程计的累积误差。<br>
◆ 当两个子系统之一失效时仍能保持稳定定位，扩展了在LiDAR退化、低纹理和低特征环境中的适用性。</details></td></tr>
<tr><td>2025.04.29</td><td><a href="https://arxiv.org/pdf/2504.20339">DRO: Doppler-Aware Direct Radar Odometry</a> · <a href="https://github.com/utiasASRL/dro">代码</a><details><summary>摘要</summary>本文针对旋转调频连续波雷达提出一种新的SE(2)里程计方法DRO，通过直接法扫描到局部地图配准实现无需特征提取的雷达里程计。<br>
◆ 方法直接利用全部雷达强度信息进行扫描到局部地图配准，无需特征或点云提取，并估计局部连续轨迹，同时补偿运动畸变和多普勒畸变。<br>
◆ 当雷达调制模式可观测径向多普勒速度时，引入额外的多普勒约束以改进速度估计，使里程计在几何特征匮乏场景（如无特征隧道）中仍能工作。<br>
◆ 在Boreas和MulRan公开数据集及自采车载数据共超过250km道路上验证，借助陀螺仪平均相对平移误差达0.26%，优于现有方法。<br>
◆ 在具备合适多普勒调制模式的数据上，相似环境中的平移误差降至0.18%。<br>
◆ 另用移动机器人在越野环境采集1.5小时数据验证了方法的多场景适用性，并公开了实时实现代码。</details></td></tr>
<tr><td>2025.04.28</td><td><a href="https://arxiv.org/pdf/2504.19654">Transformation &amp; Translation Occupancy Grid Mapping: 2-Dimensional Deep Learning Refined SLAM</a><details><summary>摘要</summary>本文针对2D LiDAR SLAM在大型复杂环境中因里程计漂移和位姿估计误差导致占据栅格地图质量差的问题，提出Transformation &amp; Translation Occupancy Grid Mapping（TT-OGM）方法，将3D SLAM中的精确鲁棒位姿估计技术适配到2D场景，并利用生成对抗网络（GAN）抑制误差以提升地图质量。<br>
◆ 将3D SLAM中的准确鲁棒位姿估计技术迁移并适配到2D SLAM中，缓解动态运动与估计过程带来的噪声和误差。<br>
◆ 引入GAN进行SLAM误差校正，改善占据栅格地图噪声大、不清晰的问题。<br>
◆ 提出基于深度强化学习（DRL）的新型数据生成方法，构建足够大的数据集用于训练GAN。<br>
◆ 在拉夫堡大学采集的数据上实现实时SLAM运行验证。<br>
◆ 在多个公开大规模复杂2D占据栅格地图上验证了方法的泛化能力，生成的地图在质量、精度和可靠性上远超现有SLAM算法。</details></td></tr>
<tr><td>2025.04.23</td><td><a href="https://arxiv.org/pdf/2504.16346">Road Similarity-Based BEV-Satellite Image Matching for UGV Localization</a><details><summary>摘要</summary>针对GNSS拒止越野环境下无人地面车辆自主定位难题，本文提出一种基于道路相似空间的BEV感知图像与卫星地图匹配定位方法。<br>
◆ 构建鲁棒的激光雷达-惯性里程计系统，并融合激光雷达与图像数据生成车辆局部BEV感知图像，有效缓解地面视角与卫星地图间的显著视角差异。<br>
◆ 将BEV图像与卫星地图投影至道路相似空间，通过归一化互相关计算匹配得分，实现跨视角图像匹配。<br>
◆ 采用粒子滤波器估计车辆位姿的概率分布，完成高精度定位。<br>
◆ 在10公里长距离测试中定位稳定无发散，平均横向误差仅0.89米，平均平面欧氏误差3.41米。<br>
◆ 夜间条件下仍保持准确稳定的全局定位，验证了方法的鲁棒性与适应性。</details></td></tr>
<tr><td>2025.04.23</td><td><a href="https://arxiv.org/pdf/2407.08907">Tightly-Coupled LiDAR-IMU-Wheel Odometry with an Online Neural Kinematic Model Learning via Factor Graph Optimization</a><details><summary>摘要</summary>本文针对LiDAR在隧道、长直走廊等几何特征稀疏环境中点云退化，以及轮式机器人（尤其是滑移转向机器人）运动学模型存在非线性轮滑移和地形依赖误差的问题，提出一种融合神经网络在线学习的LiDAR-IMU-轮式里程计紧耦合算法。<br>
◆ 提出在因子图上与机器人状态一起在线训练神经网络，使学习到的运动学模型能适应当前地形条件。<br>
◆ 将神经网络在线训练与LiDAR-IMU-轮式里程计统一在同一因子图中联合求解，保持所有约束的一致性。<br>
◆ 实验验证所提网络能适应变化环境，在不同环境中实现准确里程计估计。<br>
◆ 实验确认该算法对点云退化和运动学模型非线性（如漂移导致的大轮滑移）具有鲁棒性。</details></td></tr>
<tr><td>2025.04.02</td><td><a href="https://arxiv.org/pdf/2504.01451">Dynamic Initialization for LiDAR-inertial SLAM</a><details><summary>摘要</summary>本文针对LiDAR-inertial SLAM在机器人运动状态下难以快速可靠初始化的问题，提出了一种鲁棒快速的动态初始化方法D-LI-Init，通过迭代对齐LiDAR里程计与IMU测量实现系统初始化。<br>
◆ 该方法将LiDAR与陀螺仪在ESIKF框架内紧耦合，利用陀螺仪补偿点云旋转畸变，并在迭代更新阶段补偿平移畸变，输出LiDAR-陀螺仪里程计以增强可靠性。<br>
◆ 该方法不要求平台静止，无论机器人运动还是静止均可完成初始化，且不受特定运动模式限制。<br>
◆ 在公开数据集和真实环境实验表明，D-LI-Init可有效适用于车辆、手持设备和无人机等多种平台。<br>
◆ 作者已开源代码和测试数据集以惠及研究社区。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-03">2025-03 · 12 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 12 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.03.29</td><td><a href="https://arxiv.org/pdf/2503.23199">Incorporating GNSS Information with LIDAR-Inertial Odometry for Accurate Land-Vehicle Localization</a><p>本文针对视觉与激光雷达里程计在高速场景下无法恢复定位状态且易累积漂移的问题，提出一种融合多传感器信息的激光雷达定位框架，实现三维点云地图中的高精度鲁棒定位。<br>
◆ 将全局信息与基于激光雷达的里程计相结合，对定位状态进行优化。<br>
◆ 利用离线点云地图作为先验知识，提升系统鲁棒性并支持快速重定位。<br>
◆ 提出一种新型配准方法，加快收敛速度。<br>
◆ 在多个不同数据集的不同地图上进行测试，相比其他定位算法具有更高的鲁棒性和精度。</p></td></tr>
<tr><td>2025.03.27</td><td><a href="https://arxiv.org/pdf/2503.12101">MUSE: A Real-Time Multi-Sensor State Estimator for Quadruped Robots</a><p>本文针对四足机器人导航中状态估计精度与实时性不足的问题，提出多传感器状态估计器MUSE，融合IMU、编码器、相机和LiDAR数据实现鲁棒的位姿与运动估计。<br>
◆ 方法上在前期工作基础上扩展，集成多类机载传感器，可在打滑等困难场景下提供全面可靠的估计。<br>
◆ 在Unitree Aliengo机器人上验证，成功闭合运动控制回路，适应打滑和不平地形。<br>
◆ 与Pronto和VILENS基准对比，平移误差分别降低67.6%和26.7%。<br>
◆ 在旋转误差和频率上优于LiDAR惯性里程计DLIO，本体感知版本P-MUSE的绝对轨迹误差较TSIF降低45.9%。</p></td></tr>
<tr><td>2025.03.25</td><td><a href="https://arxiv.org/pdf/2503.19506">MM-LINS: a Multi-Map LiDAR-Inertial System for Over-Degenerate Environments</a><p>本文针对人群遮挡、塑料袋干扰和烟雾导致LiDAR稀疏等过退化场景下地图漂移问题，首次提出多地图LiDAR惯性系统MM-LINS。<br>
◆ 前端采用迭代误差状态卡尔曼滤波进行状态估计，并引入可靠的退化检测评估策略。<br>
◆ 检测到过退化时将当前活动地图存为休眠地图，并通过动态初始化方法持续尝试构建新地图，确保离开退化后成功初始化。<br>
◆ 后端利用Scan Context描述子检测地图间相似性，识别与活动地图有共同区域的休眠地图。<br>
◆ 利用重叠轨迹区域约束先验地图边缘附近的位置变换，并提出约束增强的地图融合策略以实现高精度定位与建图。<br>
◆ 在公开过退化数据集和真实环境中实验验证了有效性，代码已开源。</p></td></tr>
<tr><td>2025.03.19</td><td><a href="https://arxiv.org/pdf/2407.11705">SNAIL Radar: A large-scale diverse benchmark for evaluating 4D-radar-based SLAM</a><p>针对现有4D雷达SLAM数据集覆盖区域有限且多采用单一平台采集的问题，本文提出了SNAIL Radar大规模多样化基准数据集，通过手持设备、电动自行车和SUV三种平台在多种环境条件下采集数据以支持4D雷达定位与建图评估。<br>
◆ 数据集覆盖晴天、夜间和暴雨等多种环境条件，包含植被校园道路和高速公路隧道等多样场景，采集时间为2023年9月至2024年2月，且每条路线多次重复采集以支持位置识别评估。<br>
◆ 传感器套件包括3D激光雷达、4D雷达、立体相机、消费级IMU和GNSS/INS系统，数据包通过凸包平滑与相关性校正两步流程同步至GNSS时间。<br>
◆ 参考运动通过激光雷达惯性顺序定位器将激光扫描配准至地面激光扫描仪点云地图生成，支持前后向处理，其中后向传递可实现参考运动精度的定量与定性评估。<br>
◆ 基于该数据集评估了多种先进雷达里程计和位置识别方法，结果揭示了当前雷达SLAM仍面临的主要挑战。</p></td></tr>
<tr><td>2025.03.16</td><td><a href="https://arxiv.org/pdf/2503.12660">KISS-SLAM: A Simple, Robust, and Accurate 3D LiDAR SLAM System With Enhanced Generalization Capabilities</a><p>本文针对仅依赖激光雷达的三维SLAM在精度、鲁棒性与泛化性之间的平衡问题，提出遵循“保持小而简单”原则的KISS-SLAM系统，以极简设计实现高精度定位与建图。<br>
◆ 方法上以激光雷达里程计计算扫描间相对运动并构建局部地图，再通过局部地图匹配与位姿图优化校正漂移。<br>
◆ 系统几乎无需调参即可部署于不同环境、传感器和运动模式，显著降低复杂度与对IMU、GNSS等额外传感器的依赖。<br>
◆ 实验表明其在位姿精度上达到先进水平，并在所有数据集上运行速度快于传感器帧率。<br>
◆ 系统开源，可生成一致的地图直接用于导航等下游任务，为纯激光雷达SLAM提供了强基线和新研究起点。</p></td></tr>
<tr><td>2025.03.11</td><td><a href="https://arxiv.org/pdf/2503.07949">QLIO: Quantized LiDAR-Inertial Odometry</a><p>QLIO针对SWaP受限平台上LIO计算瓶颈与高带宽需求问题，提出多处理器分布式量化LIO框架以降低计算负载和带宽消耗并保持定位精度。<br>
◆ 设计量化状态估计流水线，由协处理器预处理激光雷达测量并压缩点到面残差，仅向主处理器传输必要特征。<br>
◆ 提出基于rQ向量的自适应重采样策略，智能选择和压缩关键观测，进一步减少计算冗余。<br>
◆ 真实场景实验表明，该方法在保持定位精度的同时使单次观测残差数据量减少14.1%。<br>
◆ 开源实现以促进后续研究与实际部署，验证了其在计算与带宽受限条件下实时自主系统的有效性和可扩展性。</p></td></tr>
<tr><td>2025.03.07</td><td><a href="https://arxiv.org/pdf/2503.05077">Adaptive-LIO: Enhancing Robustness and Precision through Environmental Adaptation in LiDAR Inertial Odometry</a> · <a href="https://github.com/chengwei0427/adaptive_lio">代码</a><p>本文针对现有LiDAR惯性里程计在恒定速度假设下长帧间隔精度下降、IMU饱和时错误信息耦合以及室内外场景切换时固定分辨率地图定位精度降低等问题，提出了一种松散耦合的自适应LiDAR-惯性里程计Adaptive-LIO。<br>
◆ 引入自适应分割机制，提升建图精度，缓解长帧间隔下点云精度下降的问题。<br>
◆ 通过IMU饱和检测与故障检测实现运动模态自适应调整，降低错误IMU信息耦合的影响。<br>
◆ 基于激光雷达中心距离，利用多分辨率体素地图自适应调整地图分辨率，改善室内外场景切换时的定位精度。<br>
◆ 在多种挑战性场景中进行了测试，实验结果验证了各项改进的有效性。<br>
◆ 代码已在GitHub开源，便于复现与应用。</p></td></tr>
<tr><td>2025.03.06</td><td><a href="https://arxiv.org/pdf/2412.16880">Large-Scale UWB Anchor Calibration and One-Shot Localization Using Gaussian Process</a><p>论文针对大型物流场景中UWB锚点标定与遮挡条件下定位困难的问题，提出了一种基于UWB与LiDAR融合的标定及单次采样定位框架。<br>
◆ 利用高斯过程从连续时间LiDAR惯性里程计与采样UWB测距中估计锚点位置，仅需一轮采样即可在600×450平方米区域完成可靠标定。<br>
◆ 针对非视距问题，提出UWB测距滤波器缩小LiDAR回环检测描述子的搜索范围，显著提升定位精度与速度。<br>
◆ 该方法可推广至其他回环检测方法，为大型仓库和港口提供低成本定位方案。<br>
◆ 在UWB仅定位和LiDAR惯性方法均表现不佳的挑战性环境中显著提高精度。<br>
◆ 作者将开源数据集和标定代码供社区使用。</p></td></tr>
<tr><td>2025.03.05</td><td><a href="https://arxiv.org/pdf/2409.16972">Efficient Submap-based Autonomous MAV Exploration using Visual-Inertial SLAM Configurable for LiDARs or Depth Cameras</a><p>本文针对微型无人机在未知环境中自主探索时因机载状态估计漂移导致地图不一致的问题，提出一种基于局部子图的探索框架，通过回环校正子图相对位姿来保持全局一致性。<br>
◆ 方法核心是构建局部子图并对其相对位姿施加回环闭合校正，从而在存在状态估计漂移的情况下维持全局地图一致性。<br>
◆ 为支持大规模探索，该方法从局部子图前沿高效计算全局环境范围的前沿，并采用基于采样的下一最佳视角探索规划器进行路径决策。<br>
◆ 框架可无缝适配LiDAR或深度相机两种传感器，适用于不同配置的MAV平台。<br>
◆ 仿真对比实验表明，该方法相较于现有先进的基于子图探索框架在效率和重建质量上具有优势。<br>
◆ 在配备LiDAR和配备深度相机的两类真实MAV平台上验证了方法的实际适用性。</p></td></tr>
<tr><td>2025.03.04</td><td><a href="https://arxiv.org/pdf/2503.02509">Impact of Temporal Delay on Radar-Inertial Odometry</a><p>本文针对恶劣环境下雷达与IMU融合定位中时间偏移影响精度的问题，提出了一种集成在线时间延迟校准的雷达惯性里程计系统。<br>
◆ 方法核心是在因子图优化框架中嵌入在线时间延迟校准，自动补偿雷达与IMU测量之间的潜在时间偏移。<br>
◆ 系统仅使用汽车雷达和IMU，不依赖扫描匹配或目标跟踪，即可实现自运动估计。<br>
◆ 在真实雷达与IMU数据上进行了系统实验验证。<br>
◆ 实验结果表明，引入在线时间校准后定位误差显著降低，优于忽略时间同步的系统。<br>
◆ 研究强调了精确时间对齐在雷达传感器融合与自主导航中常被忽视但至关重要的作用。</p></td></tr>
<tr><td>2025.03.04</td><td><a href="https://arxiv.org/pdf/2503.02383">Introspective Loop Closure for SLAM with 4D Imaging Radar</a><p>本文针对4D成像雷达在SLAM中因视角方向性强、点云稀疏且视场有限而难以识别回环（尤其是反向视角）的问题，提出利用子图构建稠密环境表示并结合内省度量剔除特征退化环境中的误检。<br>
◆ 方法上为4D雷达扫描生成子图，以获得更稠密的环境表示，缓解稀疏点云带来的匹配困难。<br>
◆ 引入内省度量（introspective measures）对候选回环进行自检，拒绝特征退化或自相似环境中的虚假检测。<br>
◆ 同时面向相似视角与相反视角开展回环检测，突破雷达数据方向性导致的扫描重叠不足限制。<br>
◆ 实验在几何多样化的场景中验证了相似与相反视角下均能准确检测回环。<br>
◆ 轨迹估计精度最高提升82%的ATE，并在自相似环境中有效抑制了误报。</p></td></tr>
<tr><td>2025.03.04</td><td><a href="https://arxiv.org/pdf/2409.06948">Equivariant Filter for Tightly Coupled LiDAR-Inertial Odometry</a><p>本文针对紧耦合LiDAR-惯性里程计中传统扩展卡尔曼滤波难以处理IMU与LiDAR模型非线性、估计一致性不足的问题，提出基于等变滤波器（EqF）的鲁棒状态估计器Eq-LIO。<br>
◆ 利用半直积群的对称性，将IMU偏置、导航状态与LiDAR外参标定状态统一耦合进系统状态，抑制线性化误差。<br>
◆ 相比基于SE₂(3)群结构的不变卡尔曼滤波，EqF能更好应对突发状态变化，提升估计器行为稳定性。<br>
◆ 从理论上通过数学推导证明了所提Eq-LIO具有自然的估计一致性与更高的鲁棒性。<br>
◆ 在公开和私有数据集上开展系列实验，验证了方法的有效性与鲁棒性。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.03.29</td><td><a href="https://arxiv.org/pdf/2503.23199">Incorporating GNSS Information with LIDAR-Inertial Odometry for Accurate Land-Vehicle Localization</a><details><summary>摘要</summary>本文针对视觉与激光雷达里程计在高速场景下无法恢复定位状态且易累积漂移的问题，提出一种融合多传感器信息的激光雷达定位框架，实现三维点云地图中的高精度鲁棒定位。<br>
◆ 将全局信息与基于激光雷达的里程计相结合，对定位状态进行优化。<br>
◆ 利用离线点云地图作为先验知识，提升系统鲁棒性并支持快速重定位。<br>
◆ 提出一种新型配准方法，加快收敛速度。<br>
◆ 在多个不同数据集的不同地图上进行测试，相比其他定位算法具有更高的鲁棒性和精度。</details></td></tr>
<tr><td>2025.03.27</td><td><a href="https://arxiv.org/pdf/2503.12101">MUSE: A Real-Time Multi-Sensor State Estimator for Quadruped Robots</a><details><summary>摘要</summary>本文针对四足机器人导航中状态估计精度与实时性不足的问题，提出多传感器状态估计器MUSE，融合IMU、编码器、相机和LiDAR数据实现鲁棒的位姿与运动估计。<br>
◆ 方法上在前期工作基础上扩展，集成多类机载传感器，可在打滑等困难场景下提供全面可靠的估计。<br>
◆ 在Unitree Aliengo机器人上验证，成功闭合运动控制回路，适应打滑和不平地形。<br>
◆ 与Pronto和VILENS基准对比，平移误差分别降低67.6%和26.7%。<br>
◆ 在旋转误差和频率上优于LiDAR惯性里程计DLIO，本体感知版本P-MUSE的绝对轨迹误差较TSIF降低45.9%。</details></td></tr>
<tr><td>2025.03.25</td><td><a href="https://arxiv.org/pdf/2503.19506">MM-LINS: a Multi-Map LiDAR-Inertial System for Over-Degenerate Environments</a><details><summary>摘要</summary>本文针对人群遮挡、塑料袋干扰和烟雾导致LiDAR稀疏等过退化场景下地图漂移问题，首次提出多地图LiDAR惯性系统MM-LINS。<br>
◆ 前端采用迭代误差状态卡尔曼滤波进行状态估计，并引入可靠的退化检测评估策略。<br>
◆ 检测到过退化时将当前活动地图存为休眠地图，并通过动态初始化方法持续尝试构建新地图，确保离开退化后成功初始化。<br>
◆ 后端利用Scan Context描述子检测地图间相似性，识别与活动地图有共同区域的休眠地图。<br>
◆ 利用重叠轨迹区域约束先验地图边缘附近的位置变换，并提出约束增强的地图融合策略以实现高精度定位与建图。<br>
◆ 在公开过退化数据集和真实环境中实验验证了有效性，代码已开源。</details></td></tr>
<tr><td>2025.03.19</td><td><a href="https://arxiv.org/pdf/2407.11705">SNAIL Radar: A large-scale diverse benchmark for evaluating 4D-radar-based SLAM</a><details><summary>摘要</summary>针对现有4D雷达SLAM数据集覆盖区域有限且多采用单一平台采集的问题，本文提出了SNAIL Radar大规模多样化基准数据集，通过手持设备、电动自行车和SUV三种平台在多种环境条件下采集数据以支持4D雷达定位与建图评估。<br>
◆ 数据集覆盖晴天、夜间和暴雨等多种环境条件，包含植被校园道路和高速公路隧道等多样场景，采集时间为2023年9月至2024年2月，且每条路线多次重复采集以支持位置识别评估。<br>
◆ 传感器套件包括3D激光雷达、4D雷达、立体相机、消费级IMU和GNSS/INS系统，数据包通过凸包平滑与相关性校正两步流程同步至GNSS时间。<br>
◆ 参考运动通过激光雷达惯性顺序定位器将激光扫描配准至地面激光扫描仪点云地图生成，支持前后向处理，其中后向传递可实现参考运动精度的定量与定性评估。<br>
◆ 基于该数据集评估了多种先进雷达里程计和位置识别方法，结果揭示了当前雷达SLAM仍面临的主要挑战。</details></td></tr>
<tr><td>2025.03.16</td><td><a href="https://arxiv.org/pdf/2503.12660">KISS-SLAM: A Simple, Robust, and Accurate 3D LiDAR SLAM System With Enhanced Generalization Capabilities</a><details><summary>摘要</summary>本文针对仅依赖激光雷达的三维SLAM在精度、鲁棒性与泛化性之间的平衡问题，提出遵循“保持小而简单”原则的KISS-SLAM系统，以极简设计实现高精度定位与建图。<br>
◆ 方法上以激光雷达里程计计算扫描间相对运动并构建局部地图，再通过局部地图匹配与位姿图优化校正漂移。<br>
◆ 系统几乎无需调参即可部署于不同环境、传感器和运动模式，显著降低复杂度与对IMU、GNSS等额外传感器的依赖。<br>
◆ 实验表明其在位姿精度上达到先进水平，并在所有数据集上运行速度快于传感器帧率。<br>
◆ 系统开源，可生成一致的地图直接用于导航等下游任务，为纯激光雷达SLAM提供了强基线和新研究起点。</details></td></tr>
<tr><td>2025.03.11</td><td><a href="https://arxiv.org/pdf/2503.07949">QLIO: Quantized LiDAR-Inertial Odometry</a><details><summary>摘要</summary>QLIO针对SWaP受限平台上LIO计算瓶颈与高带宽需求问题，提出多处理器分布式量化LIO框架以降低计算负载和带宽消耗并保持定位精度。<br>
◆ 设计量化状态估计流水线，由协处理器预处理激光雷达测量并压缩点到面残差，仅向主处理器传输必要特征。<br>
◆ 提出基于rQ向量的自适应重采样策略，智能选择和压缩关键观测，进一步减少计算冗余。<br>
◆ 真实场景实验表明，该方法在保持定位精度的同时使单次观测残差数据量减少14.1%。<br>
◆ 开源实现以促进后续研究与实际部署，验证了其在计算与带宽受限条件下实时自主系统的有效性和可扩展性。</details></td></tr>
<tr><td>2025.03.07</td><td><a href="https://arxiv.org/pdf/2503.05077">Adaptive-LIO: Enhancing Robustness and Precision through Environmental Adaptation in LiDAR Inertial Odometry</a> · <a href="https://github.com/chengwei0427/adaptive_lio">代码</a><details><summary>摘要</summary>本文针对现有LiDAR惯性里程计在恒定速度假设下长帧间隔精度下降、IMU饱和时错误信息耦合以及室内外场景切换时固定分辨率地图定位精度降低等问题，提出了一种松散耦合的自适应LiDAR-惯性里程计Adaptive-LIO。<br>
◆ 引入自适应分割机制，提升建图精度，缓解长帧间隔下点云精度下降的问题。<br>
◆ 通过IMU饱和检测与故障检测实现运动模态自适应调整，降低错误IMU信息耦合的影响。<br>
◆ 基于激光雷达中心距离，利用多分辨率体素地图自适应调整地图分辨率，改善室内外场景切换时的定位精度。<br>
◆ 在多种挑战性场景中进行了测试，实验结果验证了各项改进的有效性。<br>
◆ 代码已在GitHub开源，便于复现与应用。</details></td></tr>
<tr><td>2025.03.06</td><td><a href="https://arxiv.org/pdf/2412.16880">Large-Scale UWB Anchor Calibration and One-Shot Localization Using Gaussian Process</a><details><summary>摘要</summary>论文针对大型物流场景中UWB锚点标定与遮挡条件下定位困难的问题，提出了一种基于UWB与LiDAR融合的标定及单次采样定位框架。<br>
◆ 利用高斯过程从连续时间LiDAR惯性里程计与采样UWB测距中估计锚点位置，仅需一轮采样即可在600×450平方米区域完成可靠标定。<br>
◆ 针对非视距问题，提出UWB测距滤波器缩小LiDAR回环检测描述子的搜索范围，显著提升定位精度与速度。<br>
◆ 该方法可推广至其他回环检测方法，为大型仓库和港口提供低成本定位方案。<br>
◆ 在UWB仅定位和LiDAR惯性方法均表现不佳的挑战性环境中显著提高精度。<br>
◆ 作者将开源数据集和标定代码供社区使用。</details></td></tr>
<tr><td>2025.03.05</td><td><a href="https://arxiv.org/pdf/2409.16972">Efficient Submap-based Autonomous MAV Exploration using Visual-Inertial SLAM Configurable for LiDARs or Depth Cameras</a><details><summary>摘要</summary>本文针对微型无人机在未知环境中自主探索时因机载状态估计漂移导致地图不一致的问题，提出一种基于局部子图的探索框架，通过回环校正子图相对位姿来保持全局一致性。<br>
◆ 方法核心是构建局部子图并对其相对位姿施加回环闭合校正，从而在存在状态估计漂移的情况下维持全局地图一致性。<br>
◆ 为支持大规模探索，该方法从局部子图前沿高效计算全局环境范围的前沿，并采用基于采样的下一最佳视角探索规划器进行路径决策。<br>
◆ 框架可无缝适配LiDAR或深度相机两种传感器，适用于不同配置的MAV平台。<br>
◆ 仿真对比实验表明，该方法相较于现有先进的基于子图探索框架在效率和重建质量上具有优势。<br>
◆ 在配备LiDAR和配备深度相机的两类真实MAV平台上验证了方法的实际适用性。</details></td></tr>
<tr><td>2025.03.04</td><td><a href="https://arxiv.org/pdf/2503.02509">Impact of Temporal Delay on Radar-Inertial Odometry</a><details><summary>摘要</summary>本文针对恶劣环境下雷达与IMU融合定位中时间偏移影响精度的问题，提出了一种集成在线时间延迟校准的雷达惯性里程计系统。<br>
◆ 方法核心是在因子图优化框架中嵌入在线时间延迟校准，自动补偿雷达与IMU测量之间的潜在时间偏移。<br>
◆ 系统仅使用汽车雷达和IMU，不依赖扫描匹配或目标跟踪，即可实现自运动估计。<br>
◆ 在真实雷达与IMU数据上进行了系统实验验证。<br>
◆ 实验结果表明，引入在线时间校准后定位误差显著降低，优于忽略时间同步的系统。<br>
◆ 研究强调了精确时间对齐在雷达传感器融合与自主导航中常被忽视但至关重要的作用。</details></td></tr>
<tr><td>2025.03.04</td><td><a href="https://arxiv.org/pdf/2503.02383">Introspective Loop Closure for SLAM with 4D Imaging Radar</a><details><summary>摘要</summary>本文针对4D成像雷达在SLAM中因视角方向性强、点云稀疏且视场有限而难以识别回环（尤其是反向视角）的问题，提出利用子图构建稠密环境表示并结合内省度量剔除特征退化环境中的误检。<br>
◆ 方法上为4D雷达扫描生成子图，以获得更稠密的环境表示，缓解稀疏点云带来的匹配困难。<br>
◆ 引入内省度量（introspective measures）对候选回环进行自检，拒绝特征退化或自相似环境中的虚假检测。<br>
◆ 同时面向相似视角与相反视角开展回环检测，突破雷达数据方向性导致的扫描重叠不足限制。<br>
◆ 实验在几何多样化的场景中验证了相似与相反视角下均能准确检测回环。<br>
◆ 轨迹估计精度最高提升82%的ATE，并在自相似环境中有效抑制了误报。</details></td></tr>
<tr><td>2025.03.04</td><td><a href="https://arxiv.org/pdf/2409.06948">Equivariant Filter for Tightly Coupled LiDAR-Inertial Odometry</a><details><summary>摘要</summary>本文针对紧耦合LiDAR-惯性里程计中传统扩展卡尔曼滤波难以处理IMU与LiDAR模型非线性、估计一致性不足的问题，提出基于等变滤波器（EqF）的鲁棒状态估计器Eq-LIO。<br>
◆ 利用半直积群的对称性，将IMU偏置、导航状态与LiDAR外参标定状态统一耦合进系统状态，抑制线性化误差。<br>
◆ 相比基于SE₂(3)群结构的不变卡尔曼滤波，EqF能更好应对突发状态变化，提升估计器行为稳定性。<br>
◆ 从理论上通过数学推导证明了所提Eq-LIO具有自然的估计一致性与更高的鲁棒性。<br>
◆ 在公开和私有数据集上开展系列实验，验证了方法的有效性与鲁棒性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-02">2025-02 · 8 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 8 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.02.22</td><td><a href="https://arxiv.org/pdf/2502.08093">Ground-Optimized 4D Radar-Inertial Odometry via Continuous Velocity Integration using Gaussian Process</a> · <a href="https://github.com/wooseongY/Go-RIO">代码</a><p>本文针对4D雷达惯性里程计中雷达测量噪声大及雷达与IMU异步数据流难以精确融合的问题，提出基于区域不确定性感知的地面优化噪声过滤与基于高斯过程的连续速度预积分方法。<br>
◆ 提出面向雷达测量特点的区域基不确定性感知地面建模方法，克服传统平面拟合因雷达地面点分布不精确而失效的问题，实现地面优化噪声过滤。<br>
◆ 利用高斯过程对雷达3自由度线速度与IMU进行连续预积分建模，解决现有方法因离散传播模型而忽略雷达与IMU时间差异的问题。<br>
◆ 该方法可直接从原始测量中实现完整6自由度运动估计，实现雷达-惯性数据的紧耦合融合。<br>
◆ 在公开数据集上取得显著性能提升，垂直漂移低于1%，表明高程精度大幅改善。<br>
◆ 代码将开源发布，便于社区复现与扩展。</p></td></tr>
<tr><td>2025.02.21</td><td><a href="https://arxiv.org/pdf/2502.07703">GaRLIO: Gravity enhanced Radar-LiDAR-Inertial Odometry</a> · <a href="https://github.com/ChiyunNoh/GaRLIO">代码</a><p>GaRLIO针对现有在线重力估计依赖位姿与IMU、在缺乏直接速度测量时精度受限并易产生垂直漂移的问题，提出利用雷达直接速度数据增强重力估计的雷达-激光雷达-惯性里程计方法。<br>
◆ 创新性地将雷达提供的逐点直接速度测量用于重力估计，突破传统方法仅依赖位姿与IMU的局限，显著提升重力估计精度。<br>
◆ 通过稳健预测重力来抑制垂直漂移，同时利用逐点速度测量同步提升整体状态估计性能。<br>
◆ 利用雷达信息从激光雷达点云中剔除动态物体，保证方法在动态环境中的鲁棒性。<br>
◆ 在多种易发生垂直漂移的环境中完成实验验证，性能优于传统激光雷达-惯性里程计方法。<br>
◆ 开源了源代码以促进后续研究与发展。</p></td></tr>
<tr><td>2025.02.21</td><td><a href="https://arxiv.org/pdf/2502.01946">HeRCULES: Heterogeneous Radar Dataset in Complex Urban Environment for Multi-session Radar SLAM</a><p>论文针对现有雷达数据集仅含单一类型雷达、导致算法局限于特定雷达种类的问题，提出构建融合异构雷达的多模态数据集HeRCULES，以发挥不同雷达类型的互补优势。<br>
◆ 首次将4D雷达与旋转雷达同FMCW激光雷达、IMU、GPS和相机集成于同一数据集，支持定位、建图与位置识别研究。<br>
◆ 数据集覆盖多种天气与光照条件及多样城市交通场景，可支撑跨环境的综合分析。<br>
◆ 序列路径包含多次重访并标注各传感器真值位姿，适合位置识别研究。<br>
◆ 支持多会话与多机器人场景下异构雷达算法的里程计、建图、位置识别与传感器融合研究。<br>
◆ 数据集与开发工具已公开，为异构雷达SLAM研究提供基准平台。</p></td></tr>
<tr><td>2025.02.16</td><td><a href="https://arxiv.org/pdf/2502.10975">GS-GVINS: A Tightly-integrated GNSS-Visual-Inertial Navigation System Augmented by 3D Gaussian Splatting</a><p>本文针对3DGS与GNSS在大规模室外导航中结合不足的问题，提出紧耦合GNSS-视觉-惯性导航系统GS-GVINS，以3D高斯作为连续可微场景表示来增强导航性能。<br>
◆ 首次在GNSS-视觉-惯性导航中直接利用SE3相机位姿对3D高斯的解析雅可比，实现紧耦合优化。<br>
◆ 提出运动感知的3D高斯剪枝机制，依据相对位姿平移和相机射线累积不透明度动态更新地图，以在剧烈动态状态下保持渲染质量。<br>
◆ 在开阔天空、半城区和城区等不同驾驶环境及自采与公开数据集上验证，结果表明系统在多样驾驶环境下均能有效提升导航精度。</p></td></tr>
<tr><td>2025.02.14</td><td><a href="https://arxiv.org/pdf/2409.05006">HelmetPoser: A Helmet-Mounted IMU Dataset for Data-Driven Estimation of Human Head Motion in Diverse Conditions</a> · <a href="https://lqiutong.github.io/HelmetPoser.github.io/">代码</a><p>论文针对工业、建筑和应急救援中头盔定位系统在粉尘、烟雾和视觉特征受限环境下易失效的问题，提出带真值的头盔式IMU数据集HelmetPoser并探索数据驱动的头部姿态估计方法。<br>
◆ 构建了10名参与者佩戴头盔执行多种活动的人头运动IMU数据集，并提供真值标注。<br>
◆ 将LSTM和Transformer网络用于IMU偏差校正，以提升定位精度。<br>
◆ 在不同IMU数据窗口尺寸、运动模式和传感器类型下系统评估了上述方法的性能。<br>
◆ 公开了数据集与代码，并给出评估指标，为后续研究建立了基线。<br>
◆ 实验验证了先进神经网络方法用于头盔定位的可行性。</p></td></tr>
<tr><td>2025.02.14</td><td><a href="https://arxiv.org/pdf/2408.04901">CTE-MLO: Continuous-time and Efficient Multi-LiDAR Odometry with Localizability-aware Point Cloud Sampling</a> · <a href="https://github.com/shenhm516/CTE-MLO">代码</a><p>本文针对多激光雷达里程计中稠密融合点云导致计算复杂度高、连续时间测量特性被忽视的问题，提出CTE-MLO，通过连续时间视角实现多激光雷达的精确实时估计。<br>
◆ 将高斯过程估计与卡尔曼滤波自然结合，使点流中每个激光点可依据时间戳查询对应的连续时间轨迹。<br>
◆ 设计去中心化多激光雷达同步方案，无需指定主雷达即可将不同雷达的点云合并为单一未定点云。<br>
◆ 提出考虑可定位性的点云采样策略，在不牺牲鲁棒性的前提下提升实时性能。<br>
◆ 在卡尔曼滤波框架内集成同步、可定位性感知采样、连续时间估计与体素地图管理，仅需少量线性迭代即可实现高精度鲁棒估计。<br>
◆ 在公开数据集和真实应用场景中验证了方法的有效性，开源代码已发布以惠及社区。</p></td></tr>
<tr><td>2025.02.12</td><td><a href="https://arxiv.org/pdf/2502.08676">LIR-LIVO: A Lightweight,Robust LiDAR/Vision/Inertial Odometry with Illumination-Resilient Deep Features</a><p>本文针对 challenging illumination 与退化环境下的定位需求，提出轻量鲁棒的激光雷达-惯性-视觉里程计系统 LIR-LIVO，核心是利用深度学习抗光照特征与 LIVO 框架融合。<br>
◆ 引入基于深度学习的抗光照深层特征，提升在低照度与退化环境下的特征提取鲁棒性。<br>
◆ 通过与激光雷达点云进行深度关联，实现特征的均匀深度分布，改善特征空间分布质量。<br>
◆ 采用基于 Superpoint 与 LightGlue 的自适应特征匹配策略，在低计算成本下实现高精度匹配。<br>
◆ 在 NTU-VIRAL、Hilti‘22 和 R3LIVE-Dataset 等基准数据集上验证，标准与挑战性场景均优于现有 SOTA 方法。<br>
◆ 在 Hilti’22 数据集的差光照条件下展现出鲁棒的位姿估计性能，且代码已开源以促进机器人社区发展。</p></td></tr>
<tr><td>2025.02.10</td><td><a href="https://arxiv.org/pdf/2410.10277">Kinematic-ICP: Enhancing LiDAR Odometry with Kinematic Constraints for Wheeled Mobile Robots Moving on Planar Surfaces</a><p>本文针对轮式移动机器人在平面场景下的LiDAR里程计问题，提出Kinematic-ICP方法，将运动学约束嵌入传统点到点ICP优化框架中。<br>
◆ 在ICP配准优化中引入平台运动学约束，使估计运动符合轮式机器人运动学模型，有效融合轮式里程计与3D LiDAR观测。<br>
◆ 动态调整LiDAR测量与轮式里程计在优化中的权重，使系统能够应对特征匮乏走廊等退化场景。<br>
◆ 在大规模仓库及室外环境开展实验，结果表明该方法性能领先，精度优于轮式里程计和常见LiDAR里程计系统。<br>
◆ 该方法已部署于Dexory机器人车队，在全球客户仓库中与完整导航栈共同实际运行，验证了其实用性。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.02.22</td><td><a href="https://arxiv.org/pdf/2502.08093">Ground-Optimized 4D Radar-Inertial Odometry via Continuous Velocity Integration using Gaussian Process</a> · <a href="https://github.com/wooseongY/Go-RIO">代码</a><details><summary>摘要</summary>本文针对4D雷达惯性里程计中雷达测量噪声大及雷达与IMU异步数据流难以精确融合的问题，提出基于区域不确定性感知的地面优化噪声过滤与基于高斯过程的连续速度预积分方法。<br>
◆ 提出面向雷达测量特点的区域基不确定性感知地面建模方法，克服传统平面拟合因雷达地面点分布不精确而失效的问题，实现地面优化噪声过滤。<br>
◆ 利用高斯过程对雷达3自由度线速度与IMU进行连续预积分建模，解决现有方法因离散传播模型而忽略雷达与IMU时间差异的问题。<br>
◆ 该方法可直接从原始测量中实现完整6自由度运动估计，实现雷达-惯性数据的紧耦合融合。<br>
◆ 在公开数据集上取得显著性能提升，垂直漂移低于1%，表明高程精度大幅改善。<br>
◆ 代码将开源发布，便于社区复现与扩展。</details></td></tr>
<tr><td>2025.02.21</td><td><a href="https://arxiv.org/pdf/2502.07703">GaRLIO: Gravity enhanced Radar-LiDAR-Inertial Odometry</a> · <a href="https://github.com/ChiyunNoh/GaRLIO">代码</a><details><summary>摘要</summary>GaRLIO针对现有在线重力估计依赖位姿与IMU、在缺乏直接速度测量时精度受限并易产生垂直漂移的问题，提出利用雷达直接速度数据增强重力估计的雷达-激光雷达-惯性里程计方法。<br>
◆ 创新性地将雷达提供的逐点直接速度测量用于重力估计，突破传统方法仅依赖位姿与IMU的局限，显著提升重力估计精度。<br>
◆ 通过稳健预测重力来抑制垂直漂移，同时利用逐点速度测量同步提升整体状态估计性能。<br>
◆ 利用雷达信息从激光雷达点云中剔除动态物体，保证方法在动态环境中的鲁棒性。<br>
◆ 在多种易发生垂直漂移的环境中完成实验验证，性能优于传统激光雷达-惯性里程计方法。<br>
◆ 开源了源代码以促进后续研究与发展。</details></td></tr>
<tr><td>2025.02.21</td><td><a href="https://arxiv.org/pdf/2502.01946">HeRCULES: Heterogeneous Radar Dataset in Complex Urban Environment for Multi-session Radar SLAM</a><details><summary>摘要</summary>论文针对现有雷达数据集仅含单一类型雷达、导致算法局限于特定雷达种类的问题，提出构建融合异构雷达的多模态数据集HeRCULES，以发挥不同雷达类型的互补优势。<br>
◆ 首次将4D雷达与旋转雷达同FMCW激光雷达、IMU、GPS和相机集成于同一数据集，支持定位、建图与位置识别研究。<br>
◆ 数据集覆盖多种天气与光照条件及多样城市交通场景，可支撑跨环境的综合分析。<br>
◆ 序列路径包含多次重访并标注各传感器真值位姿，适合位置识别研究。<br>
◆ 支持多会话与多机器人场景下异构雷达算法的里程计、建图、位置识别与传感器融合研究。<br>
◆ 数据集与开发工具已公开，为异构雷达SLAM研究提供基准平台。</details></td></tr>
<tr><td>2025.02.16</td><td><a href="https://arxiv.org/pdf/2502.10975">GS-GVINS: A Tightly-integrated GNSS-Visual-Inertial Navigation System Augmented by 3D Gaussian Splatting</a><details><summary>摘要</summary>本文针对3DGS与GNSS在大规模室外导航中结合不足的问题，提出紧耦合GNSS-视觉-惯性导航系统GS-GVINS，以3D高斯作为连续可微场景表示来增强导航性能。<br>
◆ 首次在GNSS-视觉-惯性导航中直接利用SE3相机位姿对3D高斯的解析雅可比，实现紧耦合优化。<br>
◆ 提出运动感知的3D高斯剪枝机制，依据相对位姿平移和相机射线累积不透明度动态更新地图，以在剧烈动态状态下保持渲染质量。<br>
◆ 在开阔天空、半城区和城区等不同驾驶环境及自采与公开数据集上验证，结果表明系统在多样驾驶环境下均能有效提升导航精度。</details></td></tr>
<tr><td>2025.02.14</td><td><a href="https://arxiv.org/pdf/2409.05006">HelmetPoser: A Helmet-Mounted IMU Dataset for Data-Driven Estimation of Human Head Motion in Diverse Conditions</a> · <a href="https://lqiutong.github.io/HelmetPoser.github.io/">代码</a><details><summary>摘要</summary>论文针对工业、建筑和应急救援中头盔定位系统在粉尘、烟雾和视觉特征受限环境下易失效的问题，提出带真值的头盔式IMU数据集HelmetPoser并探索数据驱动的头部姿态估计方法。<br>
◆ 构建了10名参与者佩戴头盔执行多种活动的人头运动IMU数据集，并提供真值标注。<br>
◆ 将LSTM和Transformer网络用于IMU偏差校正，以提升定位精度。<br>
◆ 在不同IMU数据窗口尺寸、运动模式和传感器类型下系统评估了上述方法的性能。<br>
◆ 公开了数据集与代码，并给出评估指标，为后续研究建立了基线。<br>
◆ 实验验证了先进神经网络方法用于头盔定位的可行性。</details></td></tr>
<tr><td>2025.02.14</td><td><a href="https://arxiv.org/pdf/2408.04901">CTE-MLO: Continuous-time and Efficient Multi-LiDAR Odometry with Localizability-aware Point Cloud Sampling</a> · <a href="https://github.com/shenhm516/CTE-MLO">代码</a><details><summary>摘要</summary>本文针对多激光雷达里程计中稠密融合点云导致计算复杂度高、连续时间测量特性被忽视的问题，提出CTE-MLO，通过连续时间视角实现多激光雷达的精确实时估计。<br>
◆ 将高斯过程估计与卡尔曼滤波自然结合，使点流中每个激光点可依据时间戳查询对应的连续时间轨迹。<br>
◆ 设计去中心化多激光雷达同步方案，无需指定主雷达即可将不同雷达的点云合并为单一未定点云。<br>
◆ 提出考虑可定位性的点云采样策略，在不牺牲鲁棒性的前提下提升实时性能。<br>
◆ 在卡尔曼滤波框架内集成同步、可定位性感知采样、连续时间估计与体素地图管理，仅需少量线性迭代即可实现高精度鲁棒估计。<br>
◆ 在公开数据集和真实应用场景中验证了方法的有效性，开源代码已发布以惠及社区。</details></td></tr>
<tr><td>2025.02.12</td><td><a href="https://arxiv.org/pdf/2502.08676">LIR-LIVO: A Lightweight,Robust LiDAR/Vision/Inertial Odometry with Illumination-Resilient Deep Features</a><details><summary>摘要</summary>本文针对 challenging illumination 与退化环境下的定位需求，提出轻量鲁棒的激光雷达-惯性-视觉里程计系统 LIR-LIVO，核心是利用深度学习抗光照特征与 LIVO 框架融合。<br>
◆ 引入基于深度学习的抗光照深层特征，提升在低照度与退化环境下的特征提取鲁棒性。<br>
◆ 通过与激光雷达点云进行深度关联，实现特征的均匀深度分布，改善特征空间分布质量。<br>
◆ 采用基于 Superpoint 与 LightGlue 的自适应特征匹配策略，在低计算成本下实现高精度匹配。<br>
◆ 在 NTU-VIRAL、Hilti‘22 和 R3LIVE-Dataset 等基准数据集上验证，标准与挑战性场景均优于现有 SOTA 方法。<br>
◆ 在 Hilti’22 数据集的差光照条件下展现出鲁棒的位姿估计性能，且代码已开源以促进机器人社区发展。</details></td></tr>
<tr><td>2025.02.10</td><td><a href="https://arxiv.org/pdf/2410.10277">Kinematic-ICP: Enhancing LiDAR Odometry with Kinematic Constraints for Wheeled Mobile Robots Moving on Planar Surfaces</a><details><summary>摘要</summary>本文针对轮式移动机器人在平面场景下的LiDAR里程计问题，提出Kinematic-ICP方法，将运动学约束嵌入传统点到点ICP优化框架中。<br>
◆ 在ICP配准优化中引入平台运动学约束，使估计运动符合轮式机器人运动学模型，有效融合轮式里程计与3D LiDAR观测。<br>
◆ 动态调整LiDAR测量与轮式里程计在优化中的权重，使系统能够应对特征匮乏走廊等退化场景。<br>
◆ 在大规模仓库及室外环境开展实验，结果表明该方法性能领先，精度优于轮式里程计和常见LiDAR里程计系统。<br>
◆ 该方法已部署于Dexory机器人车队，在全球客户仓库中与完整导航栈共同实际运行，验证了其实用性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-01">2025-01 · 5 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 5 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.01.26</td><td><a href="https://arxiv.org/pdf/2411.16931">Performance Assessment of Lidar Odometry Frameworks: A Case Study at the Australian Botanic Garden Mount Annan</a><p>本文针对自然非结构化环境（如森林、花园）下LiDAR里程计数据集评估不足的问题，在澳大利亚Mount Annan植物园采集128线LiDAR、GPS和IMU数据，评估COIN-LIO与LIO-SAM两种LiDAR惯性里程计框架的性能。<br>
◆ 数据集涵盖开阔草地、铺装路径和密集植被区域，使用128线LiDAR配合GPS/IMU记录自车位姿。<br>
◆ 从水平和垂直两个维度分析轨迹估计，并评估不同距离下的相对平移误差和偏航误差。<br>
◆ 两种框架在垂直平面上表现均尚可，但COIN-LIO在水平平面上精度更优，尤其在长距离轨迹中优势明显。<br>
◆ LIO-SAM在长距离下表现出更大的漂移和偏航误差。</p></td></tr>
<tr><td>2025.01.23</td><td><a href="https://arxiv.org/pdf/2501.13876">FAST-LIVO2 on Resource-Constrained Platforms: LiDAR-Inertial-Visual Odometry with Efficient Memory and Computation</a><p>本文针对资源受限平台提出轻量级激光-惯性-视觉里程计系统，通过退化感知自适应视觉帧选择与高效内存地图结构实现性能与开销的平衡。<br>
◆ 将退化感知自适应视觉帧选择器集成到误差状态迭代卡尔曼滤波中，采用顺序更新机制，在保持相近鲁棒性的同时显著提升计算效率。<br>
◆ 提出结合局部统一视觉-激光地图与长期视觉地图的内存高效建图结构，在系统性能与内存占用之间取得良好折中。<br>
◆ 在x86和ARM平台上的大量实验验证了系统的鲁棒性与效率。<br>
◆ 在Hilti数据集上，相比FAST-LIVO2单帧运行时间降低33%，内存占用降低47%，RMSE仅增加3厘米。<br>
◆ 尽管存在轻微精度折中，系统仍优于FAST-LIO2等先进LIO方法及多数现有LIVO系统，验证了其在资源受限边缘计算平台上的可扩展部署能力。</p></td></tr>
<tr><td>2025.01.15</td><td><a href="https://arxiv.org/pdf/2501.08672">GS-LIVO: Real-Time LiDAR, Inertial, and Visual Multi-sensor Fused Odometry with Gaussian Mapping</a><p>本文针对现有纯视觉3D高斯泼溅方法依赖手工启发式致密化、难以处理遮挡且GPU开销大的问题，提出一种融合LiDAR、惯性、视觉的实时高斯建图SLAM系统。<br>
◆ 地图由全局高斯地图与滑动窗口高斯组成，全局地图采用哈希索引体素递归八叉树组织，兼顾稀疏空间覆盖与多细节层次自适应。<br>
◆ 高斯地图通过多传感器融合初始化，并利用光度梯度进行优化。<br>
◆ 系统增量维护滑动窗口高斯，仅优化窗口内地图，显著降低GPU计算与内存消耗。<br>
◆ 采用紧耦合多传感器融合的迭代误差状态卡尔曼滤波器（IESKF）里程计，结合高斯地图实时更新与渲染。<br>
◆ 首次在NVIDIA Jetson Orin NX等资源受限嵌入式平台上实现实时高斯SLAM，保持鲁棒多传感器融合能力，且全部算法、硬件设计与CAD模型将公开。</p></td></tr>
<tr><td>2025.01.13</td><td><a href="https://arxiv.org/pdf/2407.14797">From Underground Mines to Offices: A Versatile and Robust Framework for Range-Inertial SLAM</a><p>本文针对现有SLAM系统难以适应不同传感器配置与环境的问题，提出LiDAR Graph-SLAM（LG-SLAM），一个可将距离、惯性与GNSS测量统一融入图优化框架的通用鲁棒距离-惯性SLAM系统。<br>
◆ 框架具备高度通用性，仅需极少参数调整即可适配从地下矿井到办公室等多种传感器类型与环境场景。<br>
◆ 提出精细化的子地图管理策略，并设计鲁棒回环检测方法，有效处理候选回环识别与验证中的不确定性，保障全局一致性与鲁棒性。<br>
◆ 采用并行化架构并集成GPU，实现LiDAR帧率下的位姿估计以及在线回环闭合与图优化。<br>
◆ 在多个公开数据集和真实场景数据上验证，平均误差稳定低于20厘米，性能优于其他先进算法。</p></td></tr>
<tr><td>2025.01.08</td><td><a href="https://arxiv.org/pdf/2501.04263">KN-LIO: Geometric Kinematics and Neural Field Coupled LiDAR-Inertial Odometry</a><p>本文针对传统LIO偏重定位、地图稀疏且纯LiDAR稠密建图在高动态车辆上困难的问题，提出将几何运动学与神经场紧密耦合的KN-LIO方案。<br>
◆ 提出半耦合与紧耦合两种Kinematic-Neural LIO系统，实现在线SDF解码与迭代误差状态卡尔曼滤波融合激光和惯导数据。<br>
◆ 通过紧耦合设计最小化信息损失，提升状态估计精度，并支持异步多LiDAR输入。<br>
◆ 在高动态多数据集上验证，位姿估计性能达到或优于现有SOTA方案。<br>
◆ 相比纯LiDAR方法，稠密建图精度得到提升，兼顾状态估计与稠密建图能力。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.01.26</td><td><a href="https://arxiv.org/pdf/2411.16931">Performance Assessment of Lidar Odometry Frameworks: A Case Study at the Australian Botanic Garden Mount Annan</a><details><summary>摘要</summary>本文针对自然非结构化环境（如森林、花园）下LiDAR里程计数据集评估不足的问题，在澳大利亚Mount Annan植物园采集128线LiDAR、GPS和IMU数据，评估COIN-LIO与LIO-SAM两种LiDAR惯性里程计框架的性能。<br>
◆ 数据集涵盖开阔草地、铺装路径和密集植被区域，使用128线LiDAR配合GPS/IMU记录自车位姿。<br>
◆ 从水平和垂直两个维度分析轨迹估计，并评估不同距离下的相对平移误差和偏航误差。<br>
◆ 两种框架在垂直平面上表现均尚可，但COIN-LIO在水平平面上精度更优，尤其在长距离轨迹中优势明显。<br>
◆ LIO-SAM在长距离下表现出更大的漂移和偏航误差。</details></td></tr>
<tr><td>2025.01.23</td><td><a href="https://arxiv.org/pdf/2501.13876">FAST-LIVO2 on Resource-Constrained Platforms: LiDAR-Inertial-Visual Odometry with Efficient Memory and Computation</a><details><summary>摘要</summary>本文针对资源受限平台提出轻量级激光-惯性-视觉里程计系统，通过退化感知自适应视觉帧选择与高效内存地图结构实现性能与开销的平衡。<br>
◆ 将退化感知自适应视觉帧选择器集成到误差状态迭代卡尔曼滤波中，采用顺序更新机制，在保持相近鲁棒性的同时显著提升计算效率。<br>
◆ 提出结合局部统一视觉-激光地图与长期视觉地图的内存高效建图结构，在系统性能与内存占用之间取得良好折中。<br>
◆ 在x86和ARM平台上的大量实验验证了系统的鲁棒性与效率。<br>
◆ 在Hilti数据集上，相比FAST-LIVO2单帧运行时间降低33%，内存占用降低47%，RMSE仅增加3厘米。<br>
◆ 尽管存在轻微精度折中，系统仍优于FAST-LIO2等先进LIO方法及多数现有LIVO系统，验证了其在资源受限边缘计算平台上的可扩展部署能力。</details></td></tr>
<tr><td>2025.01.15</td><td><a href="https://arxiv.org/pdf/2501.08672">GS-LIVO: Real-Time LiDAR, Inertial, and Visual Multi-sensor Fused Odometry with Gaussian Mapping</a><details><summary>摘要</summary>本文针对现有纯视觉3D高斯泼溅方法依赖手工启发式致密化、难以处理遮挡且GPU开销大的问题，提出一种融合LiDAR、惯性、视觉的实时高斯建图SLAM系统。<br>
◆ 地图由全局高斯地图与滑动窗口高斯组成，全局地图采用哈希索引体素递归八叉树组织，兼顾稀疏空间覆盖与多细节层次自适应。<br>
◆ 高斯地图通过多传感器融合初始化，并利用光度梯度进行优化。<br>
◆ 系统增量维护滑动窗口高斯，仅优化窗口内地图，显著降低GPU计算与内存消耗。<br>
◆ 采用紧耦合多传感器融合的迭代误差状态卡尔曼滤波器（IESKF）里程计，结合高斯地图实时更新与渲染。<br>
◆ 首次在NVIDIA Jetson Orin NX等资源受限嵌入式平台上实现实时高斯SLAM，保持鲁棒多传感器融合能力，且全部算法、硬件设计与CAD模型将公开。</details></td></tr>
<tr><td>2025.01.13</td><td><a href="https://arxiv.org/pdf/2407.14797">From Underground Mines to Offices: A Versatile and Robust Framework for Range-Inertial SLAM</a><details><summary>摘要</summary>本文针对现有SLAM系统难以适应不同传感器配置与环境的问题，提出LiDAR Graph-SLAM（LG-SLAM），一个可将距离、惯性与GNSS测量统一融入图优化框架的通用鲁棒距离-惯性SLAM系统。<br>
◆ 框架具备高度通用性，仅需极少参数调整即可适配从地下矿井到办公室等多种传感器类型与环境场景。<br>
◆ 提出精细化的子地图管理策略，并设计鲁棒回环检测方法，有效处理候选回环识别与验证中的不确定性，保障全局一致性与鲁棒性。<br>
◆ 采用并行化架构并集成GPU，实现LiDAR帧率下的位姿估计以及在线回环闭合与图优化。<br>
◆ 在多个公开数据集和真实场景数据上验证，平均误差稳定低于20厘米，性能优于其他先进算法。</details></td></tr>
<tr><td>2025.01.08</td><td><a href="https://arxiv.org/pdf/2501.04263">KN-LIO: Geometric Kinematics and Neural Field Coupled LiDAR-Inertial Odometry</a><details><summary>摘要</summary>本文针对传统LIO偏重定位、地图稀疏且纯LiDAR稠密建图在高动态车辆上困难的问题，提出将几何运动学与神经场紧密耦合的KN-LIO方案。<br>
◆ 提出半耦合与紧耦合两种Kinematic-Neural LIO系统，实现在线SDF解码与迭代误差状态卡尔曼滤波融合激光和惯导数据。<br>
◆ 通过紧耦合设计最小化信息损失，提升状态估计精度，并支持异步多LiDAR输入。<br>
◆ 在高动态多数据集上验证，位姿估计性能达到或优于现有SOTA方案。<br>
◆ 相比纯LiDAR方法，稠密建图精度得到提升，兼顾状态估计与稠密建图能力。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
