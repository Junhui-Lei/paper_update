![计算机视觉论文速递 · arXiv Daily](./docs/banner.svg)

更新于 2026.12.25 · [全部分组](./docs/archive.md) · [离线网页版](./docs/index.html) · [使用说明](./docs/README.md#浏览论文)

| 论文分组 | 本页速览 | 完整收录 |
| --- | ---: | ---: |
| SLAM | [15 篇](#slam) | [查看全部 244 篇](./docs/topics/slam.md) |
| 几何退化与可观测性 | [15 篇](#几何退化与可观测性) | [查看全部 652 篇](./docs/topics/几何退化与可观测性.md) |
| 滤波一致性与过度自信 | [15 篇](#滤波一致性与过度自信) | [查看全部 20 篇](./docs/topics/滤波一致性与过度自信.md) |
| 气压辅助导航与高度估计 | [15 篇](#气压辅助导航与高度估计) | [查看全部 36 篇](./docs/topics/气压辅助导航与高度估计.md) |
| VLN | [15 篇](#vln) | [查看全部 520 篇](./docs/topics/vln.md) |
| 空间智能 | [15 篇](#空间智能) | [查看全部 1674 篇](./docs/topics/空间智能.md) |

<details>
<summary><strong>展开全部摘要</strong> · 本页 90 篇</summary>

<p><strong>SLAM</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
</tbody>
</table>

<p><strong>几何退化与可观测性</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41439">Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots</a><p>论文针对机器人长期在固定场所反复作业时需学习用户活动如何改变物体摆放这一问题，提出真实世界基准Seasoned Place，通过跨两个房间、180个按时间排序的会话和362个物体实例，提供RGB-D、LiDAR、IMU观测、持久实例身份、每会话6DoF位姿与完整网格及事件标注，评估场所历史构建及其用于建图、预测和事件推断的能力。<br>
◆ 基准覆盖两个真实房间、180个按时间顺序的会话和362个物体实例，提供多模态观测与完整几何标注。<br>
◆ 提供持久实例身份、逐会话6DoF位姿、完整网格和解释物体变化的事件标注，支撑长历史关联。<br>
◆ 设计五项任务，分别评估场所历史的构建以及用于建图、预测和事件推断的能力。<br>
◆ 实验表明时间信息有助于在熟悉惯例内进行预测，而当时间戳与事件对应关系被破坏时事件信息变得关键。<br>
◆ 在该条件下，向使用历史和时间的LLM基线加入事件后，变化物体的容器准确率从39.5%提升至79.9%。<br>
◆ 结论强调开发“ seasoned”机器人时需分别评估时间规律性与活动上下文的重要性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40339">Motion from Doppler: Evaluating and Correcting Vehicle Motion in Dynamic Gaussian Splatting of Driving Scenes</a><p>论文针对动态高斯泼溅驾驶场景重建中车辆运动速度严重低估且被单目相机与帧间插值掩盖的问题，提出MoDo方法，通过融合激光雷达轨迹与车载雷达多普勒测速并加入实例门控多普勒损失来校正车辆运动。<br>
◆ 提出因果式运动评估：用3秒历史重建外推未来1.9秒，使速度误差转化为图像无法掩盖的位置误差，暴露出现有自监督方法仅达真值速度1-17%的问题。<br>
◆ 指出光度训练会使即使以激光雷达轨迹速度初始化的刚性车辆实例速度在末帧变得不可靠。<br>
◆ 利用车载雷达多普勒测量补足单目缺失的视线方向速度分量，将激光雷达轨迹与多普勒融合初始化每个实例速度，并在训练中以实例门控多普勒损失约束。<br>
◆ 在20个测试场景中，MoDo将1-2秒预测误差减半；仅用激光雷达轨迹约束训练可降约三分之一，多普勒再降约三分之一。<br>
◆ 打乱多普勒的对照实验与12个精确运动的合成场景证实增益确实来自多普勒数值，且MoDo结果与融合测量直接外推一致并可渲染。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40204">NeuROAM: A Dataset for Large-Scale, Heterogeneous, Multi-Robot SLAM with Real Communication Measurements</a> · <a href="https://neufieldrobotics.github.io/NeuROAM/">代码</a><p>本文针对现有多机器人数据集仅覆盖协作SLAM部分挑战的问题，提出NeuROAM数据集，由五台异构机器人在东北大学波士顿校区同步采集，涵盖多楼层室内外场景与真实通信测量。<br>
◆ 数据集包含67条序列、3.95小时、12.7公里，覆盖两栋建筑14层及室外路线，含28次电梯乘坐。<br>
◆ 机器人记录双目图像、LiDAR扫描、惯性测量和机器人间链路统计，全部由共享GNSS驯服时钟打时间戳。<br>
◆ 提供统一坐标系下的真值轨迹和246个人工验证的机器人内与机器人间重访点。<br>
◆ 基准测试八个单机器人SLAM系统，发现没有方法能在完整多楼层路线上可靠跟踪，相机方法在暗光或无纹理快速运动时丢失跟踪，LiDAR方法在几何退化环境中表现不佳。<br>
◆ 用真值里程计评估两个协作SLAM系统，即使通信不受限，两者也因接受相似楼层间的错误闭环而产生扭曲的团队地图，回放实测通信链路后检测到的机器人间重访显著减少。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39400">Temporal Prediction and Perception-Guided Compression of Roadside LiDAR Features for Cooperative 3D Detection and Tracking</a><p>本文针对路侧LiDAR在传输延迟下车辆位置漂移及消息预算受限的问题，提出一种面向协同3D检测与跟踪的时间预测与感知引导压缩方法。<br>
◆ 方法上，路侧单元根据调度查询时间，利用连续两帧扫描估计速度场，并通过学习门控将最新特征与中点积分传播到查询时刻的特征融合。<br>
◆ 为保留相机-LiDAR融合所需的几何线索，设计多尺度编解码器，并引入车辆感知网络的分类与边界框回归损失进行感知引导训练，且对观测特征与预测特征分别训练编解码器。<br>
◆ 在真实与仿真序列（10Hz和5Hz）、200/400ms延迟及25,000/50,000字节预算下评估，400ms与50,000字节时用预测替代最新观测使真实序列车辆mAP从30.26%升至45.28%，仿真序列从47.45%升至53.41%。<br>
◆ 跟踪性能同步提升：真实与仿真序列的平均MOTA分别从32.78%升至52.20%、从45.39%升至52.54%，平均MOTP分别从1.405降至1.141m、从1.036降至0.989m。<br>
◆ 对预测特征，感知监督在全部八种设置下均使三项指标优于仅重建方案。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39339">Ground Steering of BIOMASS Interferometric Data and its Application to Terrain Topography Retrieval</a><p>本文针对BIOMASS干涉数据科学利用缺乏可靠垂直基准的问题，提出并验证了一种顾及观测信号体散射特性的地面导向方法，将地形响应对齐至零高度。<br>
◆ 方法以BIOMASS P波段层析数据为基础，考虑森林信号的体散射本质，将数据参考至下伏地形。<br>
◆ 通过两项互补实验评估性能：一是将地理编码层析图与机载LiDAR冠层高度模型比较，验证森林垂直结构正确聚焦并参考至地面。<br>
◆ 二是利用地面导向相位反演局部数字地形模型，分离残余电离层相位贡献，并与LiDAR参考数据对比实现地形基准的绝对验证。<br>
◆ BIOMASS反演DTM相对LiDAR的标准差最高为5.5米，远低于约25米的标称垂直分辨率，证明该方法能以亚分辨率精度定位地形响应。<br>
◆ 结果证实P波段信号对林下地面保持敏感性，支持地面导向用于BIOMASS森林产品，并为未来大规模DTM反演奠定基础。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39240">Align to Cooperate: AI-RAN Coordination for Multi-Robot Spatial Alignment</a><p>本文从通信视角研究多机器人空间对齐问题，提出联合通信与计算的AI-RAN协调框架以实现可扩展的空间对齐。<br>
◆ 通过三机器人5G旁链路激光雷达SLAM实验，揭示直接与间接空间对齐机制及选择性观测请求的协作模式。<br>
◆ 提出AI-RAN协调框架，联合利用Transformer预测的对齐似然与当前对齐图，避免不必要的特征点云上传和几何验证。<br>
◆ 基于Isaac Sim与Sionna RT的无线机器人联合仿真表明，21台机器人场景下端到端平均对齐时延较全点云上传降低81%，较似然感知协调降低68%。<br>
◆ 在保持可比对齐精度的同时显著降低通信与计算开销，并讨论实际部署与大规模空间对齐的研究方向。</p></td></tr>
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
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.37025">R$^2$: Geometric Regressors Are Effective Point Cloud Registration Learners</a><p>论文针对点云配准中依赖显式对应或描述子学习的问题，提出R²框架，将配准重构为一次性共享几何回归任务。<br>
◆ 方法核心是预测一个共享的、成对条件化的规范空间，用紧凑几何锚点为两视角采样点（含非重叠区域点）分配规范坐标，而非学习显式对应或描述子。<br>
◆ 对应关系由预测的规范几何通过互为最近邻匹配自然导出，刚性变换则在原始欧氏空间中用基于SVD的Kabsch闭式解恢复。<br>
◆ 针对部分重叠场景引入跨视角几何耦合损失，以关系监督补充坐标回归损失，提升规范化质量。<br>
◆ 框架仅需成对位姿监督构建规范目标，不依赖逐点对应标注，且推理流程无需RANSAC。<br>
◆ 在3DMatch和3DLoMatch上取得有竞争力的配准精度，并展现良好的速度与精度权衡。</p></td></tr>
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
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2608.12860">HumanoidVLN: A Physics-Grounded Simulator and Benchmark for Vision-Language Navigation Across Diverse Humanoid Embodiments</a> · <a href="https://humanoid-vln.github.io/">代码</a><p>本文针对人形机器人视觉语言导航中双足运动物理约束、形态差异与自我中心观测失真等现有基准无法覆盖的问题，提出基于NVIDIA Isaac Sim的物理仿真器与基准HumanoidVLN。<br>
◆ 平台通过分层控制栈（强化学习运动策略加可替换PD或MPC路径跟踪器）支持可扩展人形配置，在Unitree G1、H1及Internal-A、B四款机器人上验证，覆盖10-12个下肢自由度与1.17至1.80米身高。<br>
◆ 环境取自艺术设计场景与3D高斯泼溅重建，筛选可导航面积超100平方米，指令由双生成器-审核器加改写器的多智能体流程并辅以人工验证生成，产出933个碰撞感知参考回合，每回合配一条细粒度指令与三条粗粒度风格变体。<br>
◆ 平台以最小改动兼容NaVILA、DualVLN、StreamVLN与JanusVLN等VLN模型，在四模型四形态评测中JanusVLN取得最高平均成功率43.55%与nDTW 48.38。<br>
◆ 20回合DualVLN与Unitree G1的仿真到实机试点显示导航误差强相关（r=0.935），平均绝对差0.68米，平均轨迹相似度0.782 nDTW，揭示了VLN模型、控制器与人形形态在物理执行下的交互作用。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38133">ResetGuard: Preparing Context Resets Ahead of Demand in On-Device Streaming Vision-Language Navigation</a><p>论文针对端侧流式视觉语言导航策略在重建有界上下文时虽满足平均决策预算却会卡顿的问题，提出ResetGuard，通过协调可预测的重建与实时服务来回收决策时间。<br>
◆ 方法核心是Exact生命周期，按观察身份复用视觉特征而无需重新训练。<br>
◆ Early生命周期在隔离的未来键值状态中预先准备确定性的重置前缀，并在实时工作线程的transformer块间恢复准备，仅当完整计划匹配重置请求时才激活。<br>
◆ 在两个官方StreamVLN检查点及32步和64步重置下，共同输入上的动作与生成token均与完整重算一致。<br>
◆ 在Jetson AGX Orin上，基准检查点的32步重置往返从2.1秒降至0.51秒，八决策周期在部署ROS边界缩短21.1%、在基准请求边界缩短28.7%。<br>
◆ 在800毫秒决策周期的88回合闭环研究中，设计加权成功率从11.31%升至17.46%，延迟响应从55.4%降至4.1%，且三种控制器设置下Early均取得最高或并列最高成功数及最低延迟响应率。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38127">Propose, then Execute: A Fine-Tuned VLM Navigator with a Lattice Map Executor for Human-Aware VLN</a><p>论文面向人机共处场景下的视觉语言导航，提出将路线理解与运动规划解耦的两阶段方案：由微调VLM导航器提议短步动作，再由格点地图执行器完成安全避人规划。<br>
◆ 导航器基于Qwen3-VL-4B并以SimpleVLN初始化，负责解释路线指令并输出短距离移动提议。<br>
◆ 地图执行器利用机载RGB-D与智能体位姿，以lattice A*规划每步运动，同时考虑附近行人和学习得到的碰撞风险。<br>
◆ 训练采用拒绝采样微调（RFT）与GRPO，并将执行器置于训练回路中形成闭环优化。<br>
◆ 仅加入地图执行器即使SimpleVLN的局部得分从20.58提升至38.57，最终系统得分达45.05。<br>
◆ 团队在官方测试集Track 2中获第五名，并通过 organizers 的可复现性检查。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.34840">OrbitVLN: Circular Spatial Reasoning for Panoramic Vision-and-Language Navigation</a><p>OrbitVLN针对全景VLN中视觉冗余、计算开销大、方向语义模糊及视觉几何不一致等问题，提出一种技能编排、可边缘部署的全景导航框架，融合环形空间推理、主动全景感知与模块化技能执行。<br>
◆ 架构上分为感知、规划与控制三层，由高层视觉语言模型统一协调，VLM专注指令理解与空间推理，底层视觉处理、几何目标定位和运动执行交给专用技能。<br>
◆ 提出自适应全景查询APQ策略，采用“前视优先、按需全景”的感知方式，由VLM根据指令、历史上下文和前视线索自主决定是否请求同一位姿的全景。<br>
◆ 通过将空间推理锚定在前视图并按需补充环形证据，APQ在减少冗余视觉输入的同时为关键导航决策提供更充分的空间信息。<br>
◆ 框架将高层语义导航与低层传感器处理和机器人运动学解耦，可跨传感器配置和机器人平台扩展部署。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2606.28049">AirGroundBench: How Well Do Multimodal Large Language Models Perceive, Align, Reason, and Act in Air-Ground Embodied Environments?</a><p>针对多模态大模型在异构空地多视角具身协作中几何一致空间理解评估缺失的问题，论文提出AirGroundBench诊断基准。<br>
◆ 构建包含11个高保真仿真环境、1021对同步空地观测的基准，生成约62000道双视角四选一视觉问答和115个闭环视觉语言导航任务。<br>
◆ 覆盖空间感知、跨视角对齐、空间变换与推理、具身决策四类递进能力维度，共10种任务类型。<br>
◆ 提供跨视角物体身份对应及2D/3D度量边界框等结构化空间标注，支持几何 grounded 评估。<br>
◆ 评测13个代表性MLLM在仅无人机、仅地面车和双视角输入下的表现，发现模型空间感知较好但对齐与变换推理薄弱，且缺陷传导至导航决策。<br>
◆ 双视角输入较单视角有可测提升，但与人性能仍有持续差距，表明几何一致性是当前具身MLLM的关键瓶颈。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.37792">NavInOne: Joint Capability Learning for Sequential Multi-Object Navigation</a><p>论文针对序列式多目标导航中动作选择、空间理解、目标组织与完成判断等能力割裂学习的问题，提出统一的多模态框架NavInOne，通过联合监督让这些能力共享同一模型并协同作用于连续搜索任务。<br>
◆ 方法上将动作选择、空间理解、目标组织和完成评估纳入单一多模态模型的联合监督训练，模型预测借助持久空间记忆引导后续搜索。<br>
◆ 引入运行时执行框架维护空间记忆与任务状态，并在接受每个候选停止点前执行视觉核查。<br>
◆ 构建NavInOne-Spatial训练数据，包含19977条探索轨迹、覆盖212个带空间标注的室内场景，并配对五类问答任务连接探索行为与空间及任务级判断。<br>
◆ 在LHPR-VLN上联合训练实现11.40%的整回合成功率，而同一框架下分别训练的能力专用模型仅为4.39%，成功率提升2.6倍。<br>
◆ 相比最强LHPR-VLN基线高出6.14%，在MultiON 2.0的四个设置上比MOPA高出7.81%至12.57%，且更大模型与更多训练数据进一步提升整回合成功率。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36646">Grounding Visual Evidence for Long-Range Language-Conditioned Navigation</a><p>论文针对长距离语言条件视觉导航中外观相似导致检索混淆、视觉冗余与关键信息难辨、外观变化引发路径点误差累积的问题，提出统一的地基化拓扑导航框架GRONav，使视觉证据与具体决策对齐。<br>
◆ 该方法将检索建立于动作与轨迹上下文之上，避免仅凭外观匹配目标而受相似地标干扰。<br>
◆ 地图压缩依托语义组合，仅保留与指令相关的信息，可减少视觉冗余带来的拓扑膨胀。<br>
◆ 导航决策利用单目深度蒸馏出的几何结构，抑制外观变化造成的路径点漂移与误差累积。<br>
◆ 实验在CARLA仿真与真实四足机器人上均取得检索准确率、导航成功率与鲁棒性的稳定提升，并保持最低推理延迟。<br>
◆ GRONav实现91.7%的目标检索准确率，将拓扑规模缩减68.0%，在60至200米真实任务中导航性能提升超过25.0%。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36200">SkyWard: Learning Visual Lookahead Risk When Local Geometry Fails in UAV-VLN</a><p>论文研究无人机视觉语言导航中局部三维几何线索导致模型忽视RGB、难以预判远处风险的多模态捷径问题，并提出单次前向多头的SkyWard策略。<br>
◆ SkyWard沿未来路径预测20米前向风险，用视觉风险门控重路由，并将巡航控制与独立着陆程序结合以确保实体触地。<br>
◆ 通过几何与视觉输入的受控干预揭示捷径，提出走廊丢弃训练，在掩蔽净空时提升高风险召回，并在干净几何下增强RGB敏感度。<br>
◆ 跨轨迹冲突感知训练（+CAT）进一步提升虚假安全冲突场景下的召回率。<br>
◆ 在300个AirSim回合中，SkyWard Full实现73.3%验证触地成功率，决策延迟中位数89.1毫秒。<br>
◆ 对比方法中StartLux +CAT以干净深度成功率降至67.3%换取冲突鲁棒性，Qwen2.5-VL-3B经单标量停止logit校准达67.3%，零重训练中值滤波可在严重深度噪声下恢复触地成功率。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.30218">Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness</a> · <a href="https://github.com/I-ESC/Etak">代码</a><p>论文针对通用具身导航中机器人需理解任意形式请求并到达任意环境正确位置的问题，提出Etak方法，将现成视觉语言模型与现成VLN模型相结合。<br>
◆ 核心创新是演化关联记忆EAM，其理念是环境知识应贴近原始经验并随每次任务演化，存储机器人轨迹、原始帧和任务结果。<br>
◆ EAM通过语义区域关联不同轨迹片段，推断机器人从未完整走过的路线，且每个新任务都会确认或修正这些关联。<br>
◆ 提出智能体导航框架，由VLM监督整个任务、VLN模型执行局部目标，并通过多级验证在执行中捕捉和纠正错误。<br>
◆ 在HM3D-OVON、A-EQA及新提出的多模态指令导航基准MMI-Nav上，与15种最先进方法对比，无需训练即在所有指标上超越所有基线。<br>
◆ 相对各基准最强基线，成功率在HM3D-OVON绝对提升25.0%，A-EQA的LLM-Match提升24.2%，MMI-Nav成功率提升29.4%至39.1%。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.35640">Reactive Control for Discrete Action Vision-Language Navigation: Bridging CoT-VLN Planners and Safe Execution</a><p>本文针对离散动作视觉语言导航中规划器预测动作块而智能体逐步执行、无法应对执行中突发障碍的规划-执行脱节问题，提出在冻结VLM规划器与仿真器之间插入学习型低层反应控制器。<br>
◆ 控制器在每步动作接收深度观测与VLM指令，决定执行、覆盖或原地保持，实现逐步反应式安全。<br>
◆ 采用仅144K参数的紧凑CNN策略，通过PPO训练并结合预录VLM序列的离线回放，消除单GPU训练的推理开销。<br>
◆ 奖励函数融合意图遵循、意图缺失惩罚、碰撞惩罚与邻近塑形四项。<br>
◆ 在HM3D minival 100回合上实现22%无碰撞导航、99%任务完成率和86.6% VLM意图率，显著优于原始VLM执行的6%无碰撞率。<br>
◆ 消融实验表明碰撞惩罚与邻近塑形均不可或缺：去掉碰撞惩罚碰撞激增96倍，去掉邻近塑形则过度保守、拒绝71%前进指令。<br>
◆ 模块化设计可为任意离散VLN规划器提供逐步反应式安全保障。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34907">ConfluxNav: Unifying RL Specialists via On-Policy Distillation for Generalist Embodied Navigation</a><p>针对多任务联合强化学习导致各导航任务性能下降的问题，论文提出ConfluxNav框架，将任务专业化与策略统一解耦，先为每个任务族训练专用RL专家，再通过多教师在线蒸馏（MOPD）将专家能力整合为单一通才策略。<br>
◆ 方法核心是分两阶段：先独立训练指令跟随、物体目标导航和具身视觉跟踪的RL专家，再由学生自身生成的轨迹接受多专家在线监督蒸馏。<br>
◆ 在R2R、MP3D和EVT-Bench DT三个基准上，RL将平均成功率从监督微调的63.3%提升至专家的76.0%，4B通才学生保留75.8%，比多任务RL高1.6个百分点。<br>
◆ 全景RGB输入下，在十个公开基准中的八个取得最先进成功率；2B和0.8B学生分别比监督微调高13.6和11.7个百分点，比多任务RL高1.1和3.1个百分点。<br>
◆ 真实世界实验验证了策略可迁移至四足和人形机器人，表明先专业化再蒸馏是跨模型规模学习通用导航策略的有效方案。</p></td></tr>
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
</tbody>
</table>

<p><strong>空间智能</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41456">One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction</a><p>论文针对流式视频空间推理与三维重建长期分离的问题，提出原生多模态大模型Uspace，在单次因果前向中统一完成空间问答与在线几何重建。<br>
◆ 方法核心是让MLLM自身充当在线3D重建器：预测头直接从隐藏状态解码逐帧稠密深度与相机位姿，无需外部几何模块，同一状态同时用于回答空间问题并决定何时响应。<br>
◆ 针对标准ViT逐帧独立处理难以建立跨帧对应的问题，提出StreamLink，在视觉编码器早期加入时序建模，使每帧在进入LLM前与历史帧建立关联。<br>
◆ 训练采用几何与空间指令混合数据，并发现几何监督反过来提升空间推理能力，体现两项任务的相互促进。<br>
◆ 实验上Uspace-4B在Co3Dv2位姿上与流式重建模型CUT3R相当，在KITTI视频深度上超越它，同一权重在VSI-Bench达74.2，为对比空间MLLM中最佳。<br>
◆ 在Stream3D-Bench上答案时机准确率达96.1%，单GPU每帧处理约33毫秒，表明重建与推理可由单一简洁MLLM共同承担。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41439">Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots</a><p>论文针对机器人长期在固定场所反复作业时需学习用户活动如何改变物体摆放这一问题，提出真实世界基准Seasoned Place，通过跨两个房间、180个按时间排序的会话和362个物体实例，提供RGB-D、LiDAR、IMU观测、持久实例身份、每会话6DoF位姿与完整网格及事件标注，评估场所历史构建及其用于建图、预测和事件推断的能力。<br>
◆ 基准覆盖两个真实房间、180个按时间顺序的会话和362个物体实例，提供多模态观测与完整几何标注。<br>
◆ 提供持久实例身份、逐会话6DoF位姿、完整网格和解释物体变化的事件标注，支撑长历史关联。<br>
◆ 设计五项任务，分别评估场所历史的构建以及用于建图、预测和事件推断的能力。<br>
◆ 实验表明时间信息有助于在熟悉惯例内进行预测，而当时间戳与事件对应关系被破坏时事件信息变得关键。<br>
◆ 在该条件下，向使用历史和时间的LLM基线加入事件后，变化物体的容器准确率从39.5%提升至79.9%。<br>
◆ 结论强调开发“ seasoned”机器人时需分别评估时间规律性与活动上下文的重要性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41332">CADFlow: Evaluating Multimodal Agents on Productivity Tasks via Professional CAD Workflows</a><p>论文针对多模态智能体能否可靠完成专业CAD工作流这一问题，提出CADFlow基准，包含130个覆盖机械设计、建筑、电路与PCB设计等五大领域的专业任务，并要求智能体协调异构材料与原生CAD环境中的相互依赖操作。<br>
◆ 每个任务配详细工程说明与图纸、规范、已有CAD项目等异构材料，要求智能体在多步长程工作流中协调操作，输出完整设计。<br>
◆ 评估采用程序化约束检查与独立智能体审查相结合，分别对功能正确性、工程质量和视觉质量进行评分。<br>
◆ 实验显示十二个前沿模型表现有限，最强智能体仅得71.93分（满分100），大多数低于50分。<br>
◆ 模型通常能构建看似合理的基础几何体，但在长程工作流中保持一致性以及满足专业装配与制造要求方面存在明显困难。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40603">GRAM: Geometric Relational Action Model for Robotic Manipulation</a><p>针对视觉-目标条件策略易学捷径、空间泛化受限的问题，本文提出几何关系动作模型GRAM，统一集成几何感知、关系建模与动作提议生成。<br>
◆ 方法上显式解耦任务相关几何特征的建模，并构建交互实体间的关系表示，再解码为动作提议引导动作生成。<br>
◆ 该设计有效缓解捷径学习，使策略能自适应结合视觉世界建模与几何推理。<br>
◆ 提出RoboCasa-Geom基准，系统评估插值/外推及组合与关系泛化，并控制横向位置、深度和高度变化。<br>
◆ 在RoboCasa GR1桌面基准、其分布外变体及RoboCasa-Geom上均取得领先性能。<br>
◆ 真实世界IRON人形机器人实验进一步验证了其空间推理有效性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40503">PlanePruner: Plane-Guided Visual Token Compression for 3D Spatial Reasoning</a><p>本文针对多视角视觉语言模型在三维空间推理中视觉token序列过长、处理成本高的问题，提出平面引导的视觉token压缩框架PlanePruner。<br>
◆ 利用室内场景的平面结构先验，将覆盖同一拟合平面的观测聚合，并保留平面朝向与位置作为几何线索。<br>
◆ 在池化前进行特征增强，由轻量编码器基于外观、patch几何和平面描述符学习特征残差更新。<br>
◆ 利用答案监督联合训练该编码器与语言模型适配器，得到与问题无关、可跨查询复用的场景表示。<br>
◆ 在统一骨干和相同视觉token上限下，于VSI-Bench、ScanQA和SQA3D上优于所比较的视觉token压缩方法，VSI-Bench提升最显著。<br>
◆ 将2420个视觉token压缩至512个，VSI-Bench总体得分达47.02。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40330">STARS*: Staged Agentic Robotic Disassembly System with a Self-Improving Frontier Model</a><p>论文针对工业拆解中VLA策略泛化差、前沿模型直接控制慢且贵的问题，提出STARS*分阶段智能体系统，用前沿模型递归自改进实现真实机器人主板精密拆解。<br>
◆ 方法上仅用单块源主板练习，由GPT-6.2 Astra渐进编写并递归修订文字笔记与代码例程库，仅凭RGB视角与机器人状态建立空间理解，并以实测位姿误差为引导。<br>
◆ 每个部件类型的接触密集代码技能只需一次人类演示生成，无需仿真环境。<br>
◆ Claude Fable 5.2在库冻结前审计整个自改进流程，防止信息泄漏。<br>
◆ 新Astra借助冻结库在毫米级容差内将夹爪送至技能起始位姿，源主板成功率100%，五块未见主板达64.6%。<br>
◆ 每个成功任务比同模型直接控制少用50%的token，验证了自改进库在真实工业精密操作中的有效性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40152">Chain-of-Thought Helps Multimodal LLMs See Through Degraded Images</a><p>本文针对思维链推理对多模态大模型视觉空间推理助益不明确的问题，通过跨五个基准、九种图像退化类型、三级严重程度和七个多模态大模型的系统评测，揭示图像质量是理解该差异的关键因素。<br>
◆ 核心发现：在图像退化条件下，思维链比直接回答更能保持准确率，且增益随退化严重程度增加而扩大。<br>
◆ 配对图像分析表明，退化越强，思维链越能保留对改变答案的视觉差异的敏感性，说明其更好利用了视觉证据。<br>
◆ 对Gemma 3、Llama 3.2和InternVL3的分析揭示了模型在推理轨迹依赖程度以及视觉观察支持与最终答案正确性关系上的差异。<br>
◆ 提出Observe-Align最小干预方法，针对无支持观察和推理与答案不一致问题，实验显示其增加了有支持的观察并减少了推理与最终答案的错位。<br>
◆ 研究阐明了显式推理在视觉证据不完美时何时有益，以及如何针对其行为瓶颈进行干预改进。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2611.00828">Answer Correction with Verifiable Rewards: A Gemma-Family Study of Multi-View Driving QA</a><p>论文针对多摄像头驾驶问答中后训练收益究竟来自答案选择改变还是答案抽取改善这一区分问题，利用Gemma家族在WaymoQA上的存档评测开展诊断分析。<br>
◆ 在5519道测试题上进行零样本诊断，覆盖多种Gemma检查点并披露服务差异而非将其解释为架构效应。<br>
◆ 最有力的受控证据来自匹配评测框架下的Gemma-4-12B基座与GRPO对比，准确率从73.78%升至75.43%，提升1.65个百分点，场景聚类自助法区间为[+0.84,+2.41]。<br>
◆ 215项改善中213项源于基座答案可抽取但错误，仅2项恢复了此前无法抽取的回答，表明增益主要体现为答案选择而非抽取能力提升。<br>
◆ 类别计数揭示关键安全不对称：常规感知提升5.93个百分点，却掩盖了安全关键危险预测下降1.82个百分点，说明无加权结果奖励可能以牺牲罕见边缘情形换取总体准确率。<br>
◆ 奖励饱和反映采样训练动态而非架构上限，另一组Gemma-31B思考模式对比未检测到平均提升，但不确定性不足以确立等价性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2607.06564">Lift3D-VLA: Lifting VLA Models to 3D Geometry and Dynamics-Aware Manipulation</a><p>本文针对现有VLA模型在3D几何理解与动态时序动作建模上的不足，提出Lift3D-VLA统一框架，通过显式点云推理与时间一致动作生成提升机器人操作能力。<br>
◆ 提出增强的2D模型提升策略，将3D点与预训练2D位置嵌入几何对齐，实现视觉编码器内直接点云编码并减少空间信息损失。<br>
◆ 设计几何中心掩码自编码（GC-MAE）双目标自监督框架，同时重建当前点云并预测其未来几何演化，使2D视觉编码器内化3D结构与物理动态。<br>
◆ 提出逐层时序动作建模，利用LLM多层协同预测动作块，实现时间一致的動作生成。<br>
◆ 在22个仿真任务和8个真实操作任务中，MetaWorld与RLBench平均成功率分别提升10.8%和11.1%，真实世界基线领先4个百分点。<br>
◆ 对分布外扰动表现出更强泛化能力。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39846">Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space</a><p>本文提出Spatial Coding First Exam基准，旨在评估视觉语言模型在度量空间中的原生空间编码能力，通过将真实场景重建为可执行3D程序来联合评测几何、语义与视觉保真度。<br>
◆ 基准覆盖驾驶、室内和桌面三类环境，要求模型从单张未标定RGB图像重建场景并输出可执行3D程序。<br>
◆ 实验显示GPT-6.3 Astra在六个数据集上的宏观平均AbsRel和δ1指标均优于五个专用深度模型。<br>
◆ 通过Sim2Sim2Sim与Real2Sim2Real实验验证空间编码的实际价值，深度辅助重建可降低几何误差并提升下游任务成功率。<br>
◆ Real2Sim2Real证明在重建场景中规划的轨迹能成功迁移到真实机器人操作任务。<br>
◆ 结果凸显度量尺度空间编码对空间理解与具身智能的重要性。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39240">Align to Cooperate: AI-RAN Coordination for Multi-Robot Spatial Alignment</a><p>本文从通信视角研究多机器人空间对齐问题，提出联合通信与计算的AI-RAN协调框架以实现可扩展的空间对齐。<br>
◆ 通过三机器人5G旁链路激光雷达SLAM实验，揭示直接与间接空间对齐机制及选择性观测请求的协作模式。<br>
◆ 提出AI-RAN协调框架，联合利用Transformer预测的对齐似然与当前对齐图，避免不必要的特征点云上传和几何验证。<br>
◆ 基于Isaac Sim与Sionna RT的无线机器人联合仿真表明，21台机器人场景下端到端平均对齐时延较全点云上传降低81%，较似然感知协调降低68%。<br>
◆ 在保持可比对齐精度的同时显著降低通信与计算开销，并讨论实际部署与大规模空间对齐的研究方向。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39166">Re3D: Towards Agentic Spatial Reasoning via Recursive 3D-Guided Evolution from Videos</a><p>针对现有视频空间推理方法仅依赖固定采样帧、缺乏对相关3D空间深入探索的问题，本文提出免训练的智能体系统Re3D，通过递归3D引导演化在3D地图测量与帧更新之间交替迭代。<br>
◆ 系统由三个核心智能体组成：感知智能体利用工具从当前帧解析线索并测量3D地图以识别缺失线索，重构智能体探索相关新帧并用互补证据更新地图。<br>
◆ 感知与重构智能体循环迭代，使3D地图由粗到细逐步精化，最终由推理智能体接收经证据门验证的线索完成稳健的空间推理。<br>
◆ 整个方法无需任何训练，在四个空间推理基准上取得最先进结果，超越空间多模态大模型、智能体及多个闭源模型。<br>
◆ 在VSI-Bench上达到73.9，超过Cambrian-S的67.5和GPT-5.4的55.5。<br>
◆ 在STI-Bench达46.3、UCS-Bench达45.9、OVO-S-Bench达49.1，为开源方法中最佳。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38762">Active Spatial Reasoning Beyond Local Perception</a><p>论文针对现有空间智能评测局限于局部感知、答案可直接从单一视角看到的问题，提出主动空间推理新设定并构建BeyondSight基准，包含763个ProcTHOR房屋中的2000个回合，要求智能体获取分散前提、恢复3D几何并整合推断。<br>
◆ 形式化定义“超越局部感知的主动空间推理”：所有视角只呈现前提而不直接显示答案，答案依赖尚未执行的操作或尚未发生的变化。<br>
◆ 基准要求智能体跨房间获取相关前提视图、恢复三维几何、整合证据以推断空间关系与结果。<br>
◆ 十二个视觉语言模型测试中开源模型接近随机水平，主要原因是根本未获取所需证据；GPT-6 Astra达57.0%，但即使前提在视野内仍在图像平面度量关系。<br>
◆ 加入规划、记忆和深度工具的智能体框架未能弥合差距，尤其在前提位于其他房间的Global问题上表现脆弱：规划点名了正确房间却未执行，记忆未追踪已找到的前提。<br>
◆ 结论指出智能体真正缺乏的是计划的闭环执行、按3D索引前提的记忆，以及避免距离和角度透视畸变的视图选择。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38632">Memor: Scaling Flexible Memory Decoding for Spatial Intelligence</a><p>论文针对空间智能任务各自建模、缺乏统一场景记忆的问题，提出Memor：仅用位姿与几何预训练，构建一个可被多种任务以各自查询读取的共享潜在场景记忆。<br>
◆ 任意任务可用点、相机射线、语言或带噪token等不同查询读取同一记忆，同一套权重支持离线全视图构建与在线逐视图构建。<br>
◆ 模型和数据规模扩大时性能持续提升，6B参数版本是离线与在线前馈重建中最准确的模型，在多达2048视图上无需光束法平差即可匹配或超越SfM。<br>
◆ 冻结主干、仅训练任务解码器即可用少量预训练GPU时数，在4D跟踪、3D语言定位、机器人导航及静态与动态新视角合成上媲美或超越专用方法。<br>
◆ 四类任务均随预训练阶段主干所见图像增多而提升，作者将发布模型、基准与训练方案。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38163">Litchi: A Multiscale Agentic Simulator for Physical AI</a><p>该论文针对物理AI仿真器在跨尺度任务中难以兼顾开放环境与精细物理交互的问题，提出第四代“智能体仿真器”范式及多尺度仿真平台Litchi，由编码智能体自动构建世界、添加物理、校准测量并开发策略。<br>
◆ 提出按机器人交互尺度与决策频率双轴设计的Litchi架构，松散对应System 2/1/0层级：Pangea面向室内外长时程空间推理与导航，Agora面向商场等移动操作，Forge面向工具使用与复杂材料工作单元。<br>
◆ 构建任务导向引擎LitchiCore（基于Warp），由人类专家提供智能体缺失的物理感知，编码智能体将其转化为可复用求解器组件，全过程记录以供人工与硬件核验。<br>
◆ 所有组件在决策层通过人工验证，真机测试这一更严格的控制层标准已覆盖首批任务。<br>
◆ 在75项以上任务中，需要新求解器的比例从68%降至24%，仿真训练的策略在留出真机试验中分别取得30/30、19/20和8/10的成功率。<br>
◆ 论文主张智能体仿真器将随人类交互持续进化，以远低于当前真机成本的方式闭合Real2Sim2Real循环。</p></td></tr>
</tbody>
</table>

</details>

<h2 id="slam">SLAM</h2>

[查看全部 244 篇 →](./docs/topics/slam.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="几何退化与可观测性">几何退化与可观测性</h2>

[查看全部 652 篇 →](./docs/topics/几何退化与可观测性.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41439">Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots</a><p>论文针对机器人长期在固定场所反复作业时需学习用户活动如何改变物体摆放这一问题，提出真实世界基准Seasoned Place，通过跨两个房间、180个按时间排序的会话和362个物体实例，提供RGB-D、LiDAR、IMU观测、持久实例身份、每会话6DoF位姿与完整网格及事件标注，评估场所历史构建及其用于建图、预测和事件推断的能力。<br>
◆ 基准覆盖两个真实房间、180个按时间顺序的会话和362个物体实例，提供多模态观测与完整几何标注。<br>
◆ 提供持久实例身份、逐会话6DoF位姿、完整网格和解释物体变化的事件标注，支撑长历史关联。<br>
◆ 设计五项任务，分别评估场所历史的构建以及用于建图、预测和事件推断的能力。<br>
◆ 实验表明时间信息有助于在熟悉惯例内进行预测，而当时间戳与事件对应关系被破坏时事件信息变得关键。<br>
◆ 在该条件下，向使用历史和时间的LLM基线加入事件后，变化物体的容器准确率从39.5%提升至79.9%。<br>
◆ 结论强调开发“ seasoned”机器人时需分别评估时间规律性与活动上下文的重要性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40339">Motion from Doppler: Evaluating and Correcting Vehicle Motion in Dynamic Gaussian Splatting of Driving Scenes</a><p>论文针对动态高斯泼溅驾驶场景重建中车辆运动速度严重低估且被单目相机与帧间插值掩盖的问题，提出MoDo方法，通过融合激光雷达轨迹与车载雷达多普勒测速并加入实例门控多普勒损失来校正车辆运动。<br>
◆ 提出因果式运动评估：用3秒历史重建外推未来1.9秒，使速度误差转化为图像无法掩盖的位置误差，暴露出现有自监督方法仅达真值速度1-17%的问题。<br>
◆ 指出光度训练会使即使以激光雷达轨迹速度初始化的刚性车辆实例速度在末帧变得不可靠。<br>
◆ 利用车载雷达多普勒测量补足单目缺失的视线方向速度分量，将激光雷达轨迹与多普勒融合初始化每个实例速度，并在训练中以实例门控多普勒损失约束。<br>
◆ 在20个测试场景中，MoDo将1-2秒预测误差减半；仅用激光雷达轨迹约束训练可降约三分之一，多普勒再降约三分之一。<br>
◆ 打乱多普勒的对照实验与12个精确运动的合成场景证实增益确实来自多普勒数值，且MoDo结果与融合测量直接外推一致并可渲染。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40204">NeuROAM: A Dataset for Large-Scale, Heterogeneous, Multi-Robot SLAM with Real Communication Measurements</a> · <a href="https://neufieldrobotics.github.io/NeuROAM/">代码</a><p>本文针对现有多机器人数据集仅覆盖协作SLAM部分挑战的问题，提出NeuROAM数据集，由五台异构机器人在东北大学波士顿校区同步采集，涵盖多楼层室内外场景与真实通信测量。<br>
◆ 数据集包含67条序列、3.95小时、12.7公里，覆盖两栋建筑14层及室外路线，含28次电梯乘坐。<br>
◆ 机器人记录双目图像、LiDAR扫描、惯性测量和机器人间链路统计，全部由共享GNSS驯服时钟打时间戳。<br>
◆ 提供统一坐标系下的真值轨迹和246个人工验证的机器人内与机器人间重访点。<br>
◆ 基准测试八个单机器人SLAM系统，发现没有方法能在完整多楼层路线上可靠跟踪，相机方法在暗光或无纹理快速运动时丢失跟踪，LiDAR方法在几何退化环境中表现不佳。<br>
◆ 用真值里程计评估两个协作SLAM系统，即使通信不受限，两者也因接受相似楼层间的错误闭环而产生扭曲的团队地图，回放实测通信链路后检测到的机器人间重访显著减少。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39400">Temporal Prediction and Perception-Guided Compression of Roadside LiDAR Features for Cooperative 3D Detection and Tracking</a><p>本文针对路侧LiDAR在传输延迟下车辆位置漂移及消息预算受限的问题，提出一种面向协同3D检测与跟踪的时间预测与感知引导压缩方法。<br>
◆ 方法上，路侧单元根据调度查询时间，利用连续两帧扫描估计速度场，并通过学习门控将最新特征与中点积分传播到查询时刻的特征融合。<br>
◆ 为保留相机-LiDAR融合所需的几何线索，设计多尺度编解码器，并引入车辆感知网络的分类与边界框回归损失进行感知引导训练，且对观测特征与预测特征分别训练编解码器。<br>
◆ 在真实与仿真序列（10Hz和5Hz）、200/400ms延迟及25,000/50,000字节预算下评估，400ms与50,000字节时用预测替代最新观测使真实序列车辆mAP从30.26%升至45.28%，仿真序列从47.45%升至53.41%。<br>
◆ 跟踪性能同步提升：真实与仿真序列的平均MOTA分别从32.78%升至52.20%、从45.39%升至52.54%，平均MOTP分别从1.405降至1.141m、从1.036降至0.989m。<br>
◆ 对预测特征，感知监督在全部八种设置下均使三项指标优于仅重建方案。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39339">Ground Steering of BIOMASS Interferometric Data and its Application to Terrain Topography Retrieval</a><p>本文针对BIOMASS干涉数据科学利用缺乏可靠垂直基准的问题，提出并验证了一种顾及观测信号体散射特性的地面导向方法，将地形响应对齐至零高度。<br>
◆ 方法以BIOMASS P波段层析数据为基础，考虑森林信号的体散射本质，将数据参考至下伏地形。<br>
◆ 通过两项互补实验评估性能：一是将地理编码层析图与机载LiDAR冠层高度模型比较，验证森林垂直结构正确聚焦并参考至地面。<br>
◆ 二是利用地面导向相位反演局部数字地形模型，分离残余电离层相位贡献，并与LiDAR参考数据对比实现地形基准的绝对验证。<br>
◆ BIOMASS反演DTM相对LiDAR的标准差最高为5.5米，远低于约25米的标称垂直分辨率，证明该方法能以亚分辨率精度定位地形响应。<br>
◆ 结果证实P波段信号对林下地面保持敏感性，支持地面导向用于BIOMASS森林产品，并为未来大规模DTM反演奠定基础。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39240">Align to Cooperate: AI-RAN Coordination for Multi-Robot Spatial Alignment</a><p>本文从通信视角研究多机器人空间对齐问题，提出联合通信与计算的AI-RAN协调框架以实现可扩展的空间对齐。<br>
◆ 通过三机器人5G旁链路激光雷达SLAM实验，揭示直接与间接空间对齐机制及选择性观测请求的协作模式。<br>
◆ 提出AI-RAN协调框架，联合利用Transformer预测的对齐似然与当前对齐图，避免不必要的特征点云上传和几何验证。<br>
◆ 基于Isaac Sim与Sionna RT的无线机器人联合仿真表明，21台机器人场景下端到端平均对齐时延较全点云上传降低81%，较似然感知协调降低68%。<br>
◆ 在保持可比对齐精度的同时显著降低通信与计算开销，并讨论实际部署与大规模空间对齐的研究方向。</p></td></tr>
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
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.37025">R$^2$: Geometric Regressors Are Effective Point Cloud Registration Learners</a><p>论文针对点云配准中依赖显式对应或描述子学习的问题，提出R²框架，将配准重构为一次性共享几何回归任务。<br>
◆ 方法核心是预测一个共享的、成对条件化的规范空间，用紧凑几何锚点为两视角采样点（含非重叠区域点）分配规范坐标，而非学习显式对应或描述子。<br>
◆ 对应关系由预测的规范几何通过互为最近邻匹配自然导出，刚性变换则在原始欧氏空间中用基于SVD的Kabsch闭式解恢复。<br>
◆ 针对部分重叠场景引入跨视角几何耦合损失，以关系监督补充坐标回归损失，提升规范化质量。<br>
◆ 框架仅需成对位姿监督构建规范目标，不依赖逐点对应标注，且推理流程无需RANSAC。<br>
◆ 在3DMatch和3DLoMatch上取得有竞争力的配准精度，并展现良好的速度与精度权衡。</p></td></tr>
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
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41439">Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots</a><details><summary>摘要</summary>论文针对机器人长期在固定场所反复作业时需学习用户活动如何改变物体摆放这一问题，提出真实世界基准Seasoned Place，通过跨两个房间、180个按时间排序的会话和362个物体实例，提供RGB-D、LiDAR、IMU观测、持久实例身份、每会话6DoF位姿与完整网格及事件标注，评估场所历史构建及其用于建图、预测和事件推断的能力。<br>
◆ 基准覆盖两个真实房间、180个按时间顺序的会话和362个物体实例，提供多模态观测与完整几何标注。<br>
◆ 提供持久实例身份、逐会话6DoF位姿、完整网格和解释物体变化的事件标注，支撑长历史关联。<br>
◆ 设计五项任务，分别评估场所历史的构建以及用于建图、预测和事件推断的能力。<br>
◆ 实验表明时间信息有助于在熟悉惯例内进行预测，而当时间戳与事件对应关系被破坏时事件信息变得关键。<br>
◆ 在该条件下，向使用历史和时间的LLM基线加入事件后，变化物体的容器准确率从39.5%提升至79.9%。<br>
◆ 结论强调开发“ seasoned”机器人时需分别评估时间规律性与活动上下文的重要性。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40339">Motion from Doppler: Evaluating and Correcting Vehicle Motion in Dynamic Gaussian Splatting of Driving Scenes</a><details><summary>摘要</summary>论文针对动态高斯泼溅驾驶场景重建中车辆运动速度严重低估且被单目相机与帧间插值掩盖的问题，提出MoDo方法，通过融合激光雷达轨迹与车载雷达多普勒测速并加入实例门控多普勒损失来校正车辆运动。<br>
◆ 提出因果式运动评估：用3秒历史重建外推未来1.9秒，使速度误差转化为图像无法掩盖的位置误差，暴露出现有自监督方法仅达真值速度1-17%的问题。<br>
◆ 指出光度训练会使即使以激光雷达轨迹速度初始化的刚性车辆实例速度在末帧变得不可靠。<br>
◆ 利用车载雷达多普勒测量补足单目缺失的视线方向速度分量，将激光雷达轨迹与多普勒融合初始化每个实例速度，并在训练中以实例门控多普勒损失约束。<br>
◆ 在20个测试场景中，MoDo将1-2秒预测误差减半；仅用激光雷达轨迹约束训练可降约三分之一，多普勒再降约三分之一。<br>
◆ 打乱多普勒的对照实验与12个精确运动的合成场景证实增益确实来自多普勒数值，且MoDo结果与融合测量直接外推一致并可渲染。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40204">NeuROAM: A Dataset for Large-Scale, Heterogeneous, Multi-Robot SLAM with Real Communication Measurements</a> · <a href="https://neufieldrobotics.github.io/NeuROAM/">代码</a><details><summary>摘要</summary>本文针对现有多机器人数据集仅覆盖协作SLAM部分挑战的问题，提出NeuROAM数据集，由五台异构机器人在东北大学波士顿校区同步采集，涵盖多楼层室内外场景与真实通信测量。<br>
◆ 数据集包含67条序列、3.95小时、12.7公里，覆盖两栋建筑14层及室外路线，含28次电梯乘坐。<br>
◆ 机器人记录双目图像、LiDAR扫描、惯性测量和机器人间链路统计，全部由共享GNSS驯服时钟打时间戳。<br>
◆ 提供统一坐标系下的真值轨迹和246个人工验证的机器人内与机器人间重访点。<br>
◆ 基准测试八个单机器人SLAM系统，发现没有方法能在完整多楼层路线上可靠跟踪，相机方法在暗光或无纹理快速运动时丢失跟踪，LiDAR方法在几何退化环境中表现不佳。<br>
◆ 用真值里程计评估两个协作SLAM系统，即使通信不受限，两者也因接受相似楼层间的错误闭环而产生扭曲的团队地图，回放实测通信链路后检测到的机器人间重访显著减少。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39400">Temporal Prediction and Perception-Guided Compression of Roadside LiDAR Features for Cooperative 3D Detection and Tracking</a><details><summary>摘要</summary>本文针对路侧LiDAR在传输延迟下车辆位置漂移及消息预算受限的问题，提出一种面向协同3D检测与跟踪的时间预测与感知引导压缩方法。<br>
◆ 方法上，路侧单元根据调度查询时间，利用连续两帧扫描估计速度场，并通过学习门控将最新特征与中点积分传播到查询时刻的特征融合。<br>
◆ 为保留相机-LiDAR融合所需的几何线索，设计多尺度编解码器，并引入车辆感知网络的分类与边界框回归损失进行感知引导训练，且对观测特征与预测特征分别训练编解码器。<br>
◆ 在真实与仿真序列（10Hz和5Hz）、200/400ms延迟及25,000/50,000字节预算下评估，400ms与50,000字节时用预测替代最新观测使真实序列车辆mAP从30.26%升至45.28%，仿真序列从47.45%升至53.41%。<br>
◆ 跟踪性能同步提升：真实与仿真序列的平均MOTA分别从32.78%升至52.20%、从45.39%升至52.54%，平均MOTP分别从1.405降至1.141m、从1.036降至0.989m。<br>
◆ 对预测特征，感知监督在全部八种设置下均使三项指标优于仅重建方案。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39339">Ground Steering of BIOMASS Interferometric Data and its Application to Terrain Topography Retrieval</a><details><summary>摘要</summary>本文针对BIOMASS干涉数据科学利用缺乏可靠垂直基准的问题，提出并验证了一种顾及观测信号体散射特性的地面导向方法，将地形响应对齐至零高度。<br>
◆ 方法以BIOMASS P波段层析数据为基础，考虑森林信号的体散射本质，将数据参考至下伏地形。<br>
◆ 通过两项互补实验评估性能：一是将地理编码层析图与机载LiDAR冠层高度模型比较，验证森林垂直结构正确聚焦并参考至地面。<br>
◆ 二是利用地面导向相位反演局部数字地形模型，分离残余电离层相位贡献，并与LiDAR参考数据对比实现地形基准的绝对验证。<br>
◆ BIOMASS反演DTM相对LiDAR的标准差最高为5.5米，远低于约25米的标称垂直分辨率，证明该方法能以亚分辨率精度定位地形响应。<br>
◆ 结果证实P波段信号对林下地面保持敏感性，支持地面导向用于BIOMASS森林产品，并为未来大规模DTM反演奠定基础。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39240">Align to Cooperate: AI-RAN Coordination for Multi-Robot Spatial Alignment</a><details><summary>摘要</summary>本文从通信视角研究多机器人空间对齐问题，提出联合通信与计算的AI-RAN协调框架以实现可扩展的空间对齐。<br>
◆ 通过三机器人5G旁链路激光雷达SLAM实验，揭示直接与间接空间对齐机制及选择性观测请求的协作模式。<br>
◆ 提出AI-RAN协调框架，联合利用Transformer预测的对齐似然与当前对齐图，避免不必要的特征点云上传和几何验证。<br>
◆ 基于Isaac Sim与Sionna RT的无线机器人联合仿真表明，21台机器人场景下端到端平均对齐时延较全点云上传降低81%，较似然感知协调降低68%。<br>
◆ 在保持可比对齐精度的同时显著降低通信与计算开销，并讨论实际部署与大规模空间对齐的研究方向。</details></td></tr>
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
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.37025">R$^2$: Geometric Regressors Are Effective Point Cloud Registration Learners</a><details><summary>摘要</summary>论文针对点云配准中依赖显式对应或描述子学习的问题，提出R²框架，将配准重构为一次性共享几何回归任务。<br>
◆ 方法核心是预测一个共享的、成对条件化的规范空间，用紧凑几何锚点为两视角采样点（含非重叠区域点）分配规范坐标，而非学习显式对应或描述子。<br>
◆ 对应关系由预测的规范几何通过互为最近邻匹配自然导出，刚性变换则在原始欧氏空间中用基于SVD的Kabsch闭式解恢复。<br>
◆ 针对部分重叠场景引入跨视角几何耦合损失，以关系监督补充坐标回归损失，提升规范化质量。<br>
◆ 框架仅需成对位姿监督构建规范目标，不依赖逐点对应标注，且推理流程无需RANSAC。<br>
◆ 在3DMatch和3DLoMatch上取得有竞争力的配准精度，并展现良好的速度与精度权衡。</details></td></tr>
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

[查看全部 520 篇 →](./docs/topics/vln.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2608.12860">HumanoidVLN: A Physics-Grounded Simulator and Benchmark for Vision-Language Navigation Across Diverse Humanoid Embodiments</a> · <a href="https://humanoid-vln.github.io/">代码</a><p>本文针对人形机器人视觉语言导航中双足运动物理约束、形态差异与自我中心观测失真等现有基准无法覆盖的问题，提出基于NVIDIA Isaac Sim的物理仿真器与基准HumanoidVLN。<br>
◆ 平台通过分层控制栈（强化学习运动策略加可替换PD或MPC路径跟踪器）支持可扩展人形配置，在Unitree G1、H1及Internal-A、B四款机器人上验证，覆盖10-12个下肢自由度与1.17至1.80米身高。<br>
◆ 环境取自艺术设计场景与3D高斯泼溅重建，筛选可导航面积超100平方米，指令由双生成器-审核器加改写器的多智能体流程并辅以人工验证生成，产出933个碰撞感知参考回合，每回合配一条细粒度指令与三条粗粒度风格变体。<br>
◆ 平台以最小改动兼容NaVILA、DualVLN、StreamVLN与JanusVLN等VLN模型，在四模型四形态评测中JanusVLN取得最高平均成功率43.55%与nDTW 48.38。<br>
◆ 20回合DualVLN与Unitree G1的仿真到实机试点显示导航误差强相关（r=0.935），平均绝对差0.68米，平均轨迹相似度0.782 nDTW，揭示了VLN模型、控制器与人形形态在物理执行下的交互作用。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38133">ResetGuard: Preparing Context Resets Ahead of Demand in On-Device Streaming Vision-Language Navigation</a><p>论文针对端侧流式视觉语言导航策略在重建有界上下文时虽满足平均决策预算却会卡顿的问题，提出ResetGuard，通过协调可预测的重建与实时服务来回收决策时间。<br>
◆ 方法核心是Exact生命周期，按观察身份复用视觉特征而无需重新训练。<br>
◆ Early生命周期在隔离的未来键值状态中预先准备确定性的重置前缀，并在实时工作线程的transformer块间恢复准备，仅当完整计划匹配重置请求时才激活。<br>
◆ 在两个官方StreamVLN检查点及32步和64步重置下，共同输入上的动作与生成token均与完整重算一致。<br>
◆ 在Jetson AGX Orin上，基准检查点的32步重置往返从2.1秒降至0.51秒，八决策周期在部署ROS边界缩短21.1%、在基准请求边界缩短28.7%。<br>
◆ 在800毫秒决策周期的88回合闭环研究中，设计加权成功率从11.31%升至17.46%，延迟响应从55.4%降至4.1%，且三种控制器设置下Early均取得最高或并列最高成功数及最低延迟响应率。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38127">Propose, then Execute: A Fine-Tuned VLM Navigator with a Lattice Map Executor for Human-Aware VLN</a><p>论文面向人机共处场景下的视觉语言导航，提出将路线理解与运动规划解耦的两阶段方案：由微调VLM导航器提议短步动作，再由格点地图执行器完成安全避人规划。<br>
◆ 导航器基于Qwen3-VL-4B并以SimpleVLN初始化，负责解释路线指令并输出短距离移动提议。<br>
◆ 地图执行器利用机载RGB-D与智能体位姿，以lattice A*规划每步运动，同时考虑附近行人和学习得到的碰撞风险。<br>
◆ 训练采用拒绝采样微调（RFT）与GRPO，并将执行器置于训练回路中形成闭环优化。<br>
◆ 仅加入地图执行器即使SimpleVLN的局部得分从20.58提升至38.57，最终系统得分达45.05。<br>
◆ 团队在官方测试集Track 2中获第五名，并通过 organizers 的可复现性检查。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.34840">OrbitVLN: Circular Spatial Reasoning for Panoramic Vision-and-Language Navigation</a><p>OrbitVLN针对全景VLN中视觉冗余、计算开销大、方向语义模糊及视觉几何不一致等问题，提出一种技能编排、可边缘部署的全景导航框架，融合环形空间推理、主动全景感知与模块化技能执行。<br>
◆ 架构上分为感知、规划与控制三层，由高层视觉语言模型统一协调，VLM专注指令理解与空间推理，底层视觉处理、几何目标定位和运动执行交给专用技能。<br>
◆ 提出自适应全景查询APQ策略，采用“前视优先、按需全景”的感知方式，由VLM根据指令、历史上下文和前视线索自主决定是否请求同一位姿的全景。<br>
◆ 通过将空间推理锚定在前视图并按需补充环形证据，APQ在减少冗余视觉输入的同时为关键导航决策提供更充分的空间信息。<br>
◆ 框架将高层语义导航与低层传感器处理和机器人运动学解耦，可跨传感器配置和机器人平台扩展部署。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2606.28049">AirGroundBench: How Well Do Multimodal Large Language Models Perceive, Align, Reason, and Act in Air-Ground Embodied Environments?</a><p>针对多模态大模型在异构空地多视角具身协作中几何一致空间理解评估缺失的问题，论文提出AirGroundBench诊断基准。<br>
◆ 构建包含11个高保真仿真环境、1021对同步空地观测的基准，生成约62000道双视角四选一视觉问答和115个闭环视觉语言导航任务。<br>
◆ 覆盖空间感知、跨视角对齐、空间变换与推理、具身决策四类递进能力维度，共10种任务类型。<br>
◆ 提供跨视角物体身份对应及2D/3D度量边界框等结构化空间标注，支持几何 grounded 评估。<br>
◆ 评测13个代表性MLLM在仅无人机、仅地面车和双视角输入下的表现，发现模型空间感知较好但对齐与变换推理薄弱，且缺陷传导至导航决策。<br>
◆ 双视角输入较单视角有可测提升，但与人性能仍有持续差距，表明几何一致性是当前具身MLLM的关键瓶颈。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.37792">NavInOne: Joint Capability Learning for Sequential Multi-Object Navigation</a><p>论文针对序列式多目标导航中动作选择、空间理解、目标组织与完成判断等能力割裂学习的问题，提出统一的多模态框架NavInOne，通过联合监督让这些能力共享同一模型并协同作用于连续搜索任务。<br>
◆ 方法上将动作选择、空间理解、目标组织和完成评估纳入单一多模态模型的联合监督训练，模型预测借助持久空间记忆引导后续搜索。<br>
◆ 引入运行时执行框架维护空间记忆与任务状态，并在接受每个候选停止点前执行视觉核查。<br>
◆ 构建NavInOne-Spatial训练数据，包含19977条探索轨迹、覆盖212个带空间标注的室内场景，并配对五类问答任务连接探索行为与空间及任务级判断。<br>
◆ 在LHPR-VLN上联合训练实现11.40%的整回合成功率，而同一框架下分别训练的能力专用模型仅为4.39%，成功率提升2.6倍。<br>
◆ 相比最强LHPR-VLN基线高出6.14%，在MultiON 2.0的四个设置上比MOPA高出7.81%至12.57%，且更大模型与更多训练数据进一步提升整回合成功率。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36646">Grounding Visual Evidence for Long-Range Language-Conditioned Navigation</a><p>论文针对长距离语言条件视觉导航中外观相似导致检索混淆、视觉冗余与关键信息难辨、外观变化引发路径点误差累积的问题，提出统一的地基化拓扑导航框架GRONav，使视觉证据与具体决策对齐。<br>
◆ 该方法将检索建立于动作与轨迹上下文之上，避免仅凭外观匹配目标而受相似地标干扰。<br>
◆ 地图压缩依托语义组合，仅保留与指令相关的信息，可减少视觉冗余带来的拓扑膨胀。<br>
◆ 导航决策利用单目深度蒸馏出的几何结构，抑制外观变化造成的路径点漂移与误差累积。<br>
◆ 实验在CARLA仿真与真实四足机器人上均取得检索准确率、导航成功率与鲁棒性的稳定提升，并保持最低推理延迟。<br>
◆ GRONav实现91.7%的目标检索准确率，将拓扑规模缩减68.0%，在60至200米真实任务中导航性能提升超过25.0%。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36200">SkyWard: Learning Visual Lookahead Risk When Local Geometry Fails in UAV-VLN</a><p>论文研究无人机视觉语言导航中局部三维几何线索导致模型忽视RGB、难以预判远处风险的多模态捷径问题，并提出单次前向多头的SkyWard策略。<br>
◆ SkyWard沿未来路径预测20米前向风险，用视觉风险门控重路由，并将巡航控制与独立着陆程序结合以确保实体触地。<br>
◆ 通过几何与视觉输入的受控干预揭示捷径，提出走廊丢弃训练，在掩蔽净空时提升高风险召回，并在干净几何下增强RGB敏感度。<br>
◆ 跨轨迹冲突感知训练（+CAT）进一步提升虚假安全冲突场景下的召回率。<br>
◆ 在300个AirSim回合中，SkyWard Full实现73.3%验证触地成功率，决策延迟中位数89.1毫秒。<br>
◆ 对比方法中StartLux +CAT以干净深度成功率降至67.3%换取冲突鲁棒性，Qwen2.5-VL-3B经单标量停止logit校准达67.3%，零重训练中值滤波可在严重深度噪声下恢复触地成功率。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.30218">Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness</a> · <a href="https://github.com/I-ESC/Etak">代码</a><p>论文针对通用具身导航中机器人需理解任意形式请求并到达任意环境正确位置的问题，提出Etak方法，将现成视觉语言模型与现成VLN模型相结合。<br>
◆ 核心创新是演化关联记忆EAM，其理念是环境知识应贴近原始经验并随每次任务演化，存储机器人轨迹、原始帧和任务结果。<br>
◆ EAM通过语义区域关联不同轨迹片段，推断机器人从未完整走过的路线，且每个新任务都会确认或修正这些关联。<br>
◆ 提出智能体导航框架，由VLM监督整个任务、VLN模型执行局部目标，并通过多级验证在执行中捕捉和纠正错误。<br>
◆ 在HM3D-OVON、A-EQA及新提出的多模态指令导航基准MMI-Nav上，与15种最先进方法对比，无需训练即在所有指标上超越所有基线。<br>
◆ 相对各基准最强基线，成功率在HM3D-OVON绝对提升25.0%，A-EQA的LLM-Match提升24.2%，MMI-Nav成功率提升29.4%至39.1%。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.35640">Reactive Control for Discrete Action Vision-Language Navigation: Bridging CoT-VLN Planners and Safe Execution</a><p>本文针对离散动作视觉语言导航中规划器预测动作块而智能体逐步执行、无法应对执行中突发障碍的规划-执行脱节问题，提出在冻结VLM规划器与仿真器之间插入学习型低层反应控制器。<br>
◆ 控制器在每步动作接收深度观测与VLM指令，决定执行、覆盖或原地保持，实现逐步反应式安全。<br>
◆ 采用仅144K参数的紧凑CNN策略，通过PPO训练并结合预录VLM序列的离线回放，消除单GPU训练的推理开销。<br>
◆ 奖励函数融合意图遵循、意图缺失惩罚、碰撞惩罚与邻近塑形四项。<br>
◆ 在HM3D minival 100回合上实现22%无碰撞导航、99%任务完成率和86.6% VLM意图率，显著优于原始VLM执行的6%无碰撞率。<br>
◆ 消融实验表明碰撞惩罚与邻近塑形均不可或缺：去掉碰撞惩罚碰撞激增96倍，去掉邻近塑形则过度保守、拒绝71%前进指令。<br>
◆ 模块化设计可为任意离散VLN规划器提供逐步反应式安全保障。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34907">ConfluxNav: Unifying RL Specialists via On-Policy Distillation for Generalist Embodied Navigation</a><p>针对多任务联合强化学习导致各导航任务性能下降的问题，论文提出ConfluxNav框架，将任务专业化与策略统一解耦，先为每个任务族训练专用RL专家，再通过多教师在线蒸馏（MOPD）将专家能力整合为单一通才策略。<br>
◆ 方法核心是分两阶段：先独立训练指令跟随、物体目标导航和具身视觉跟踪的RL专家，再由学生自身生成的轨迹接受多专家在线监督蒸馏。<br>
◆ 在R2R、MP3D和EVT-Bench DT三个基准上，RL将平均成功率从监督微调的63.3%提升至专家的76.0%，4B通才学生保留75.8%，比多任务RL高1.6个百分点。<br>
◆ 全景RGB输入下，在十个公开基准中的八个取得最先进成功率；2B和0.8B学生分别比监督微调高13.6和11.7个百分点，比多任务RL高1.1和3.1个百分点。<br>
◆ 真实世界实验验证了策略可迁移至四足和人形机器人，表明先专业化再蒸馏是跨模型规模学习通用导航策略的有效方案。</p></td></tr>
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
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2608.12860">HumanoidVLN: A Physics-Grounded Simulator and Benchmark for Vision-Language Navigation Across Diverse Humanoid Embodiments</a> · <a href="https://humanoid-vln.github.io/">代码</a><details><summary>摘要</summary>本文针对人形机器人视觉语言导航中双足运动物理约束、形态差异与自我中心观测失真等现有基准无法覆盖的问题，提出基于NVIDIA Isaac Sim的物理仿真器与基准HumanoidVLN。<br>
◆ 平台通过分层控制栈（强化学习运动策略加可替换PD或MPC路径跟踪器）支持可扩展人形配置，在Unitree G1、H1及Internal-A、B四款机器人上验证，覆盖10-12个下肢自由度与1.17至1.80米身高。<br>
◆ 环境取自艺术设计场景与3D高斯泼溅重建，筛选可导航面积超100平方米，指令由双生成器-审核器加改写器的多智能体流程并辅以人工验证生成，产出933个碰撞感知参考回合，每回合配一条细粒度指令与三条粗粒度风格变体。<br>
◆ 平台以最小改动兼容NaVILA、DualVLN、StreamVLN与JanusVLN等VLN模型，在四模型四形态评测中JanusVLN取得最高平均成功率43.55%与nDTW 48.38。<br>
◆ 20回合DualVLN与Unitree G1的仿真到实机试点显示导航误差强相关（r=0.935），平均绝对差0.68米，平均轨迹相似度0.782 nDTW，揭示了VLN模型、控制器与人形形态在物理执行下的交互作用。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38133">ResetGuard: Preparing Context Resets Ahead of Demand in On-Device Streaming Vision-Language Navigation</a><details><summary>摘要</summary>论文针对端侧流式视觉语言导航策略在重建有界上下文时虽满足平均决策预算却会卡顿的问题，提出ResetGuard，通过协调可预测的重建与实时服务来回收决策时间。<br>
◆ 方法核心是Exact生命周期，按观察身份复用视觉特征而无需重新训练。<br>
◆ Early生命周期在隔离的未来键值状态中预先准备确定性的重置前缀，并在实时工作线程的transformer块间恢复准备，仅当完整计划匹配重置请求时才激活。<br>
◆ 在两个官方StreamVLN检查点及32步和64步重置下，共同输入上的动作与生成token均与完整重算一致。<br>
◆ 在Jetson AGX Orin上，基准检查点的32步重置往返从2.1秒降至0.51秒，八决策周期在部署ROS边界缩短21.1%、在基准请求边界缩短28.7%。<br>
◆ 在800毫秒决策周期的88回合闭环研究中，设计加权成功率从11.31%升至17.46%，延迟响应从55.4%降至4.1%，且三种控制器设置下Early均取得最高或并列最高成功数及最低延迟响应率。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38127">Propose, then Execute: A Fine-Tuned VLM Navigator with a Lattice Map Executor for Human-Aware VLN</a><details><summary>摘要</summary>论文面向人机共处场景下的视觉语言导航，提出将路线理解与运动规划解耦的两阶段方案：由微调VLM导航器提议短步动作，再由格点地图执行器完成安全避人规划。<br>
◆ 导航器基于Qwen3-VL-4B并以SimpleVLN初始化，负责解释路线指令并输出短距离移动提议。<br>
◆ 地图执行器利用机载RGB-D与智能体位姿，以lattice A*规划每步运动，同时考虑附近行人和学习得到的碰撞风险。<br>
◆ 训练采用拒绝采样微调（RFT）与GRPO，并将执行器置于训练回路中形成闭环优化。<br>
◆ 仅加入地图执行器即使SimpleVLN的局部得分从20.58提升至38.57，最终系统得分达45.05。<br>
◆ 团队在官方测试集Track 2中获第五名，并通过 organizers 的可复现性检查。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.34840">OrbitVLN: Circular Spatial Reasoning for Panoramic Vision-and-Language Navigation</a><details><summary>摘要</summary>OrbitVLN针对全景VLN中视觉冗余、计算开销大、方向语义模糊及视觉几何不一致等问题，提出一种技能编排、可边缘部署的全景导航框架，融合环形空间推理、主动全景感知与模块化技能执行。<br>
◆ 架构上分为感知、规划与控制三层，由高层视觉语言模型统一协调，VLM专注指令理解与空间推理，底层视觉处理、几何目标定位和运动执行交给专用技能。<br>
◆ 提出自适应全景查询APQ策略，采用“前视优先、按需全景”的感知方式，由VLM根据指令、历史上下文和前视线索自主决定是否请求同一位姿的全景。<br>
◆ 通过将空间推理锚定在前视图并按需补充环形证据，APQ在减少冗余视觉输入的同时为关键导航决策提供更充分的空间信息。<br>
◆ 框架将高层语义导航与低层传感器处理和机器人运动学解耦，可跨传感器配置和机器人平台扩展部署。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2606.28049">AirGroundBench: How Well Do Multimodal Large Language Models Perceive, Align, Reason, and Act in Air-Ground Embodied Environments?</a><details><summary>摘要</summary>针对多模态大模型在异构空地多视角具身协作中几何一致空间理解评估缺失的问题，论文提出AirGroundBench诊断基准。<br>
◆ 构建包含11个高保真仿真环境、1021对同步空地观测的基准，生成约62000道双视角四选一视觉问答和115个闭环视觉语言导航任务。<br>
◆ 覆盖空间感知、跨视角对齐、空间变换与推理、具身决策四类递进能力维度，共10种任务类型。<br>
◆ 提供跨视角物体身份对应及2D/3D度量边界框等结构化空间标注，支持几何 grounded 评估。<br>
◆ 评测13个代表性MLLM在仅无人机、仅地面车和双视角输入下的表现，发现模型空间感知较好但对齐与变换推理薄弱，且缺陷传导至导航决策。<br>
◆ 双视角输入较单视角有可测提升，但与人性能仍有持续差距，表明几何一致性是当前具身MLLM的关键瓶颈。</details></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.37792">NavInOne: Joint Capability Learning for Sequential Multi-Object Navigation</a><details><summary>摘要</summary>论文针对序列式多目标导航中动作选择、空间理解、目标组织与完成判断等能力割裂学习的问题，提出统一的多模态框架NavInOne，通过联合监督让这些能力共享同一模型并协同作用于连续搜索任务。<br>
◆ 方法上将动作选择、空间理解、目标组织和完成评估纳入单一多模态模型的联合监督训练，模型预测借助持久空间记忆引导后续搜索。<br>
◆ 引入运行时执行框架维护空间记忆与任务状态，并在接受每个候选停止点前执行视觉核查。<br>
◆ 构建NavInOne-Spatial训练数据，包含19977条探索轨迹、覆盖212个带空间标注的室内场景，并配对五类问答任务连接探索行为与空间及任务级判断。<br>
◆ 在LHPR-VLN上联合训练实现11.40%的整回合成功率，而同一框架下分别训练的能力专用模型仅为4.39%，成功率提升2.6倍。<br>
◆ 相比最强LHPR-VLN基线高出6.14%，在MultiON 2.0的四个设置上比MOPA高出7.81%至12.57%，且更大模型与更多训练数据进一步提升整回合成功率。</details></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36646">Grounding Visual Evidence for Long-Range Language-Conditioned Navigation</a><details><summary>摘要</summary>论文针对长距离语言条件视觉导航中外观相似导致检索混淆、视觉冗余与关键信息难辨、外观变化引发路径点误差累积的问题，提出统一的地基化拓扑导航框架GRONav，使视觉证据与具体决策对齐。<br>
◆ 该方法将检索建立于动作与轨迹上下文之上，避免仅凭外观匹配目标而受相似地标干扰。<br>
◆ 地图压缩依托语义组合，仅保留与指令相关的信息，可减少视觉冗余带来的拓扑膨胀。<br>
◆ 导航决策利用单目深度蒸馏出的几何结构，抑制外观变化造成的路径点漂移与误差累积。<br>
◆ 实验在CARLA仿真与真实四足机器人上均取得检索准确率、导航成功率与鲁棒性的稳定提升，并保持最低推理延迟。<br>
◆ GRONav实现91.7%的目标检索准确率，将拓扑规模缩减68.0%，在60至200米真实任务中导航性能提升超过25.0%。</details></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36200">SkyWard: Learning Visual Lookahead Risk When Local Geometry Fails in UAV-VLN</a><details><summary>摘要</summary>论文研究无人机视觉语言导航中局部三维几何线索导致模型忽视RGB、难以预判远处风险的多模态捷径问题，并提出单次前向多头的SkyWard策略。<br>
◆ SkyWard沿未来路径预测20米前向风险，用视觉风险门控重路由，并将巡航控制与独立着陆程序结合以确保实体触地。<br>
◆ 通过几何与视觉输入的受控干预揭示捷径，提出走廊丢弃训练，在掩蔽净空时提升高风险召回，并在干净几何下增强RGB敏感度。<br>
◆ 跨轨迹冲突感知训练（+CAT）进一步提升虚假安全冲突场景下的召回率。<br>
◆ 在300个AirSim回合中，SkyWard Full实现73.3%验证触地成功率，决策延迟中位数89.1毫秒。<br>
◆ 对比方法中StartLux +CAT以干净深度成功率降至67.3%换取冲突鲁棒性，Qwen2.5-VL-3B经单标量停止logit校准达67.3%，零重训练中值滤波可在严重深度噪声下恢复触地成功率。</details></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.30218">Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness</a> · <a href="https://github.com/I-ESC/Etak">代码</a><details><summary>摘要</summary>论文针对通用具身导航中机器人需理解任意形式请求并到达任意环境正确位置的问题，提出Etak方法，将现成视觉语言模型与现成VLN模型相结合。<br>
◆ 核心创新是演化关联记忆EAM，其理念是环境知识应贴近原始经验并随每次任务演化，存储机器人轨迹、原始帧和任务结果。<br>
◆ EAM通过语义区域关联不同轨迹片段，推断机器人从未完整走过的路线，且每个新任务都会确认或修正这些关联。<br>
◆ 提出智能体导航框架，由VLM监督整个任务、VLN模型执行局部目标，并通过多级验证在执行中捕捉和纠正错误。<br>
◆ 在HM3D-OVON、A-EQA及新提出的多模态指令导航基准MMI-Nav上，与15种最先进方法对比，无需训练即在所有指标上超越所有基线。<br>
◆ 相对各基准最强基线，成功率在HM3D-OVON绝对提升25.0%，A-EQA的LLM-Match提升24.2%，MMI-Nav成功率提升29.4%至39.1%。</details></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.35640">Reactive Control for Discrete Action Vision-Language Navigation: Bridging CoT-VLN Planners and Safe Execution</a><details><summary>摘要</summary>本文针对离散动作视觉语言导航中规划器预测动作块而智能体逐步执行、无法应对执行中突发障碍的规划-执行脱节问题，提出在冻结VLM规划器与仿真器之间插入学习型低层反应控制器。<br>
◆ 控制器在每步动作接收深度观测与VLM指令，决定执行、覆盖或原地保持，实现逐步反应式安全。<br>
◆ 采用仅144K参数的紧凑CNN策略，通过PPO训练并结合预录VLM序列的离线回放，消除单GPU训练的推理开销。<br>
◆ 奖励函数融合意图遵循、意图缺失惩罚、碰撞惩罚与邻近塑形四项。<br>
◆ 在HM3D minival 100回合上实现22%无碰撞导航、99%任务完成率和86.6% VLM意图率，显著优于原始VLM执行的6%无碰撞率。<br>
◆ 消融实验表明碰撞惩罚与邻近塑形均不可或缺：去掉碰撞惩罚碰撞激增96倍，去掉邻近塑形则过度保守、拒绝71%前进指令。<br>
◆ 模块化设计可为任意离散VLN规划器提供逐步反应式安全保障。</details></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34907">ConfluxNav: Unifying RL Specialists via On-Policy Distillation for Generalist Embodied Navigation</a><details><summary>摘要</summary>针对多任务联合强化学习导致各导航任务性能下降的问题，论文提出ConfluxNav框架，将任务专业化与策略统一解耦，先为每个任务族训练专用RL专家，再通过多教师在线蒸馏（MOPD）将专家能力整合为单一通才策略。<br>
◆ 方法核心是分两阶段：先独立训练指令跟随、物体目标导航和具身视觉跟踪的RL专家，再由学生自身生成的轨迹接受多专家在线监督蒸馏。<br>
◆ 在R2R、MP3D和EVT-Bench DT三个基准上，RL将平均成功率从监督微调的63.3%提升至专家的76.0%，4B通才学生保留75.8%，比多任务RL高1.6个百分点。<br>
◆ 全景RGB输入下，在十个公开基准中的八个取得最先进成功率；2B和0.8B学生分别比监督微调高13.6和11.7个百分点，比多任务RL高1.1和3.1个百分点。<br>
◆ 真实世界实验验证了策略可迁移至四足和人形机器人，表明先专业化再蒸馏是跨模型规模学习通用导航策略的有效方案。</details></td></tr>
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
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="空间智能">空间智能</h2>

[查看全部 1674 篇 →](./docs/topics/空间智能.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41456">One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction</a><p>论文针对流式视频空间推理与三维重建长期分离的问题，提出原生多模态大模型Uspace，在单次因果前向中统一完成空间问答与在线几何重建。<br>
◆ 方法核心是让MLLM自身充当在线3D重建器：预测头直接从隐藏状态解码逐帧稠密深度与相机位姿，无需外部几何模块，同一状态同时用于回答空间问题并决定何时响应。<br>
◆ 针对标准ViT逐帧独立处理难以建立跨帧对应的问题，提出StreamLink，在视觉编码器早期加入时序建模，使每帧在进入LLM前与历史帧建立关联。<br>
◆ 训练采用几何与空间指令混合数据，并发现几何监督反过来提升空间推理能力，体现两项任务的相互促进。<br>
◆ 实验上Uspace-4B在Co3Dv2位姿上与流式重建模型CUT3R相当，在KITTI视频深度上超越它，同一权重在VSI-Bench达74.2，为对比空间MLLM中最佳。<br>
◆ 在Stream3D-Bench上答案时机准确率达96.1%，单GPU每帧处理约33毫秒，表明重建与推理可由单一简洁MLLM共同承担。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41439">Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots</a><p>论文针对机器人长期在固定场所反复作业时需学习用户活动如何改变物体摆放这一问题，提出真实世界基准Seasoned Place，通过跨两个房间、180个按时间排序的会话和362个物体实例，提供RGB-D、LiDAR、IMU观测、持久实例身份、每会话6DoF位姿与完整网格及事件标注，评估场所历史构建及其用于建图、预测和事件推断的能力。<br>
◆ 基准覆盖两个真实房间、180个按时间顺序的会话和362个物体实例，提供多模态观测与完整几何标注。<br>
◆ 提供持久实例身份、逐会话6DoF位姿、完整网格和解释物体变化的事件标注，支撑长历史关联。<br>
◆ 设计五项任务，分别评估场所历史的构建以及用于建图、预测和事件推断的能力。<br>
◆ 实验表明时间信息有助于在熟悉惯例内进行预测，而当时间戳与事件对应关系被破坏时事件信息变得关键。<br>
◆ 在该条件下，向使用历史和时间的LLM基线加入事件后，变化物体的容器准确率从39.5%提升至79.9%。<br>
◆ 结论强调开发“ seasoned”机器人时需分别评估时间规律性与活动上下文的重要性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41332">CADFlow: Evaluating Multimodal Agents on Productivity Tasks via Professional CAD Workflows</a><p>论文针对多模态智能体能否可靠完成专业CAD工作流这一问题，提出CADFlow基准，包含130个覆盖机械设计、建筑、电路与PCB设计等五大领域的专业任务，并要求智能体协调异构材料与原生CAD环境中的相互依赖操作。<br>
◆ 每个任务配详细工程说明与图纸、规范、已有CAD项目等异构材料，要求智能体在多步长程工作流中协调操作，输出完整设计。<br>
◆ 评估采用程序化约束检查与独立智能体审查相结合，分别对功能正确性、工程质量和视觉质量进行评分。<br>
◆ 实验显示十二个前沿模型表现有限，最强智能体仅得71.93分（满分100），大多数低于50分。<br>
◆ 模型通常能构建看似合理的基础几何体，但在长程工作流中保持一致性以及满足专业装配与制造要求方面存在明显困难。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40603">GRAM: Geometric Relational Action Model for Robotic Manipulation</a><p>针对视觉-目标条件策略易学捷径、空间泛化受限的问题，本文提出几何关系动作模型GRAM，统一集成几何感知、关系建模与动作提议生成。<br>
◆ 方法上显式解耦任务相关几何特征的建模，并构建交互实体间的关系表示，再解码为动作提议引导动作生成。<br>
◆ 该设计有效缓解捷径学习，使策略能自适应结合视觉世界建模与几何推理。<br>
◆ 提出RoboCasa-Geom基准，系统评估插值/外推及组合与关系泛化，并控制横向位置、深度和高度变化。<br>
◆ 在RoboCasa GR1桌面基准、其分布外变体及RoboCasa-Geom上均取得领先性能。<br>
◆ 真实世界IRON人形机器人实验进一步验证了其空间推理有效性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40503">PlanePruner: Plane-Guided Visual Token Compression for 3D Spatial Reasoning</a><p>本文针对多视角视觉语言模型在三维空间推理中视觉token序列过长、处理成本高的问题，提出平面引导的视觉token压缩框架PlanePruner。<br>
◆ 利用室内场景的平面结构先验，将覆盖同一拟合平面的观测聚合，并保留平面朝向与位置作为几何线索。<br>
◆ 在池化前进行特征增强，由轻量编码器基于外观、patch几何和平面描述符学习特征残差更新。<br>
◆ 利用答案监督联合训练该编码器与语言模型适配器，得到与问题无关、可跨查询复用的场景表示。<br>
◆ 在统一骨干和相同视觉token上限下，于VSI-Bench、ScanQA和SQA3D上优于所比较的视觉token压缩方法，VSI-Bench提升最显著。<br>
◆ 将2420个视觉token压缩至512个，VSI-Bench总体得分达47.02。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40330">STARS*: Staged Agentic Robotic Disassembly System with a Self-Improving Frontier Model</a><p>论文针对工业拆解中VLA策略泛化差、前沿模型直接控制慢且贵的问题，提出STARS*分阶段智能体系统，用前沿模型递归自改进实现真实机器人主板精密拆解。<br>
◆ 方法上仅用单块源主板练习，由GPT-6.2 Astra渐进编写并递归修订文字笔记与代码例程库，仅凭RGB视角与机器人状态建立空间理解，并以实测位姿误差为引导。<br>
◆ 每个部件类型的接触密集代码技能只需一次人类演示生成，无需仿真环境。<br>
◆ Claude Fable 5.2在库冻结前审计整个自改进流程，防止信息泄漏。<br>
◆ 新Astra借助冻结库在毫米级容差内将夹爪送至技能起始位姿，源主板成功率100%，五块未见主板达64.6%。<br>
◆ 每个成功任务比同模型直接控制少用50%的token，验证了自改进库在真实工业精密操作中的有效性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40152">Chain-of-Thought Helps Multimodal LLMs See Through Degraded Images</a><p>本文针对思维链推理对多模态大模型视觉空间推理助益不明确的问题，通过跨五个基准、九种图像退化类型、三级严重程度和七个多模态大模型的系统评测，揭示图像质量是理解该差异的关键因素。<br>
◆ 核心发现：在图像退化条件下，思维链比直接回答更能保持准确率，且增益随退化严重程度增加而扩大。<br>
◆ 配对图像分析表明，退化越强，思维链越能保留对改变答案的视觉差异的敏感性，说明其更好利用了视觉证据。<br>
◆ 对Gemma 3、Llama 3.2和InternVL3的分析揭示了模型在推理轨迹依赖程度以及视觉观察支持与最终答案正确性关系上的差异。<br>
◆ 提出Observe-Align最小干预方法，针对无支持观察和推理与答案不一致问题，实验显示其增加了有支持的观察并减少了推理与最终答案的错位。<br>
◆ 研究阐明了显式推理在视觉证据不完美时何时有益，以及如何针对其行为瓶颈进行干预改进。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2611.00828">Answer Correction with Verifiable Rewards: A Gemma-Family Study of Multi-View Driving QA</a><p>论文针对多摄像头驾驶问答中后训练收益究竟来自答案选择改变还是答案抽取改善这一区分问题，利用Gemma家族在WaymoQA上的存档评测开展诊断分析。<br>
◆ 在5519道测试题上进行零样本诊断，覆盖多种Gemma检查点并披露服务差异而非将其解释为架构效应。<br>
◆ 最有力的受控证据来自匹配评测框架下的Gemma-4-12B基座与GRPO对比，准确率从73.78%升至75.43%，提升1.65个百分点，场景聚类自助法区间为[+0.84,+2.41]。<br>
◆ 215项改善中213项源于基座答案可抽取但错误，仅2项恢复了此前无法抽取的回答，表明增益主要体现为答案选择而非抽取能力提升。<br>
◆ 类别计数揭示关键安全不对称：常规感知提升5.93个百分点，却掩盖了安全关键危险预测下降1.82个百分点，说明无加权结果奖励可能以牺牲罕见边缘情形换取总体准确率。<br>
◆ 奖励饱和反映采样训练动态而非架构上限，另一组Gemma-31B思考模式对比未检测到平均提升，但不确定性不足以确立等价性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2607.06564">Lift3D-VLA: Lifting VLA Models to 3D Geometry and Dynamics-Aware Manipulation</a><p>本文针对现有VLA模型在3D几何理解与动态时序动作建模上的不足，提出Lift3D-VLA统一框架，通过显式点云推理与时间一致动作生成提升机器人操作能力。<br>
◆ 提出增强的2D模型提升策略，将3D点与预训练2D位置嵌入几何对齐，实现视觉编码器内直接点云编码并减少空间信息损失。<br>
◆ 设计几何中心掩码自编码（GC-MAE）双目标自监督框架，同时重建当前点云并预测其未来几何演化，使2D视觉编码器内化3D结构与物理动态。<br>
◆ 提出逐层时序动作建模，利用LLM多层协同预测动作块，实现时间一致的動作生成。<br>
◆ 在22个仿真任务和8个真实操作任务中，MetaWorld与RLBench平均成功率分别提升10.8%和11.1%，真实世界基线领先4个百分点。<br>
◆ 对分布外扰动表现出更强泛化能力。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39846">Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space</a><p>本文提出Spatial Coding First Exam基准，旨在评估视觉语言模型在度量空间中的原生空间编码能力，通过将真实场景重建为可执行3D程序来联合评测几何、语义与视觉保真度。<br>
◆ 基准覆盖驾驶、室内和桌面三类环境，要求模型从单张未标定RGB图像重建场景并输出可执行3D程序。<br>
◆ 实验显示GPT-6.3 Astra在六个数据集上的宏观平均AbsRel和δ1指标均优于五个专用深度模型。<br>
◆ 通过Sim2Sim2Sim与Real2Sim2Real实验验证空间编码的实际价值，深度辅助重建可降低几何误差并提升下游任务成功率。<br>
◆ Real2Sim2Real证明在重建场景中规划的轨迹能成功迁移到真实机器人操作任务。<br>
◆ 结果凸显度量尺度空间编码对空间理解与具身智能的重要性。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39240">Align to Cooperate: AI-RAN Coordination for Multi-Robot Spatial Alignment</a><p>本文从通信视角研究多机器人空间对齐问题，提出联合通信与计算的AI-RAN协调框架以实现可扩展的空间对齐。<br>
◆ 通过三机器人5G旁链路激光雷达SLAM实验，揭示直接与间接空间对齐机制及选择性观测请求的协作模式。<br>
◆ 提出AI-RAN协调框架，联合利用Transformer预测的对齐似然与当前对齐图，避免不必要的特征点云上传和几何验证。<br>
◆ 基于Isaac Sim与Sionna RT的无线机器人联合仿真表明，21台机器人场景下端到端平均对齐时延较全点云上传降低81%，较似然感知协调降低68%。<br>
◆ 在保持可比对齐精度的同时显著降低通信与计算开销，并讨论实际部署与大规模空间对齐的研究方向。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39166">Re3D: Towards Agentic Spatial Reasoning via Recursive 3D-Guided Evolution from Videos</a><p>针对现有视频空间推理方法仅依赖固定采样帧、缺乏对相关3D空间深入探索的问题，本文提出免训练的智能体系统Re3D，通过递归3D引导演化在3D地图测量与帧更新之间交替迭代。<br>
◆ 系统由三个核心智能体组成：感知智能体利用工具从当前帧解析线索并测量3D地图以识别缺失线索，重构智能体探索相关新帧并用互补证据更新地图。<br>
◆ 感知与重构智能体循环迭代，使3D地图由粗到细逐步精化，最终由推理智能体接收经证据门验证的线索完成稳健的空间推理。<br>
◆ 整个方法无需任何训练，在四个空间推理基准上取得最先进结果，超越空间多模态大模型、智能体及多个闭源模型。<br>
◆ 在VSI-Bench上达到73.9，超过Cambrian-S的67.5和GPT-5.4的55.5。<br>
◆ 在STI-Bench达46.3、UCS-Bench达45.9、OVO-S-Bench达49.1，为开源方法中最佳。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38762">Active Spatial Reasoning Beyond Local Perception</a><p>论文针对现有空间智能评测局限于局部感知、答案可直接从单一视角看到的问题，提出主动空间推理新设定并构建BeyondSight基准，包含763个ProcTHOR房屋中的2000个回合，要求智能体获取分散前提、恢复3D几何并整合推断。<br>
◆ 形式化定义“超越局部感知的主动空间推理”：所有视角只呈现前提而不直接显示答案，答案依赖尚未执行的操作或尚未发生的变化。<br>
◆ 基准要求智能体跨房间获取相关前提视图、恢复三维几何、整合证据以推断空间关系与结果。<br>
◆ 十二个视觉语言模型测试中开源模型接近随机水平，主要原因是根本未获取所需证据；GPT-6 Astra达57.0%，但即使前提在视野内仍在图像平面度量关系。<br>
◆ 加入规划、记忆和深度工具的智能体框架未能弥合差距，尤其在前提位于其他房间的Global问题上表现脆弱：规划点名了正确房间却未执行，记忆未追踪已找到的前提。<br>
◆ 结论指出智能体真正缺乏的是计划的闭环执行、按3D索引前提的记忆，以及避免距离和角度透视畸变的视图选择。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38632">Memor: Scaling Flexible Memory Decoding for Spatial Intelligence</a><p>论文针对空间智能任务各自建模、缺乏统一场景记忆的问题，提出Memor：仅用位姿与几何预训练，构建一个可被多种任务以各自查询读取的共享潜在场景记忆。<br>
◆ 任意任务可用点、相机射线、语言或带噪token等不同查询读取同一记忆，同一套权重支持离线全视图构建与在线逐视图构建。<br>
◆ 模型和数据规模扩大时性能持续提升，6B参数版本是离线与在线前馈重建中最准确的模型，在多达2048视图上无需光束法平差即可匹配或超越SfM。<br>
◆ 冻结主干、仅训练任务解码器即可用少量预训练GPU时数，在4D跟踪、3D语言定位、机器人导航及静态与动态新视角合成上媲美或超越专用方法。<br>
◆ 四类任务均随预训练阶段主干所见图像增多而提升，作者将发布模型、基准与训练方案。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38163">Litchi: A Multiscale Agentic Simulator for Physical AI</a><p>该论文针对物理AI仿真器在跨尺度任务中难以兼顾开放环境与精细物理交互的问题，提出第四代“智能体仿真器”范式及多尺度仿真平台Litchi，由编码智能体自动构建世界、添加物理、校准测量并开发策略。<br>
◆ 提出按机器人交互尺度与决策频率双轴设计的Litchi架构，松散对应System 2/1/0层级：Pangea面向室内外长时程空间推理与导航，Agora面向商场等移动操作，Forge面向工具使用与复杂材料工作单元。<br>
◆ 构建任务导向引擎LitchiCore（基于Warp），由人类专家提供智能体缺失的物理感知，编码智能体将其转化为可复用求解器组件，全过程记录以供人工与硬件核验。<br>
◆ 所有组件在决策层通过人工验证，真机测试这一更严格的控制层标准已覆盖首批任务。<br>
◆ 在75项以上任务中，需要新求解器的比例从68%降至24%，仿真训练的策略在留出真机试验中分别取得30/30、19/20和8/10的成功率。<br>
◆ 论文主张智能体仿真器将随人类交互持续进化，以远低于当前真机成本的方式闭合Real2Sim2Real循环。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41456">One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction</a><details><summary>摘要</summary>论文针对流式视频空间推理与三维重建长期分离的问题，提出原生多模态大模型Uspace，在单次因果前向中统一完成空间问答与在线几何重建。<br>
◆ 方法核心是让MLLM自身充当在线3D重建器：预测头直接从隐藏状态解码逐帧稠密深度与相机位姿，无需外部几何模块，同一状态同时用于回答空间问题并决定何时响应。<br>
◆ 针对标准ViT逐帧独立处理难以建立跨帧对应的问题，提出StreamLink，在视觉编码器早期加入时序建模，使每帧在进入LLM前与历史帧建立关联。<br>
◆ 训练采用几何与空间指令混合数据，并发现几何监督反过来提升空间推理能力，体现两项任务的相互促进。<br>
◆ 实验上Uspace-4B在Co3Dv2位姿上与流式重建模型CUT3R相当，在KITTI视频深度上超越它，同一权重在VSI-Bench达74.2，为对比空间MLLM中最佳。<br>
◆ 在Stream3D-Bench上答案时机准确率达96.1%，单GPU每帧处理约33毫秒，表明重建与推理可由单一简洁MLLM共同承担。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41439">Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots</a><details><summary>摘要</summary>论文针对机器人长期在固定场所反复作业时需学习用户活动如何改变物体摆放这一问题，提出真实世界基准Seasoned Place，通过跨两个房间、180个按时间排序的会话和362个物体实例，提供RGB-D、LiDAR、IMU观测、持久实例身份、每会话6DoF位姿与完整网格及事件标注，评估场所历史构建及其用于建图、预测和事件推断的能力。<br>
◆ 基准覆盖两个真实房间、180个按时间顺序的会话和362个物体实例，提供多模态观测与完整几何标注。<br>
◆ 提供持久实例身份、逐会话6DoF位姿、完整网格和解释物体变化的事件标注，支撑长历史关联。<br>
◆ 设计五项任务，分别评估场所历史的构建以及用于建图、预测和事件推断的能力。<br>
◆ 实验表明时间信息有助于在熟悉惯例内进行预测，而当时间戳与事件对应关系被破坏时事件信息变得关键。<br>
◆ 在该条件下，向使用历史和时间的LLM基线加入事件后，变化物体的容器准确率从39.5%提升至79.9%。<br>
◆ 结论强调开发“ seasoned”机器人时需分别评估时间规律性与活动上下文的重要性。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41332">CADFlow: Evaluating Multimodal Agents on Productivity Tasks via Professional CAD Workflows</a><details><summary>摘要</summary>论文针对多模态智能体能否可靠完成专业CAD工作流这一问题，提出CADFlow基准，包含130个覆盖机械设计、建筑、电路与PCB设计等五大领域的专业任务，并要求智能体协调异构材料与原生CAD环境中的相互依赖操作。<br>
◆ 每个任务配详细工程说明与图纸、规范、已有CAD项目等异构材料，要求智能体在多步长程工作流中协调操作，输出完整设计。<br>
◆ 评估采用程序化约束检查与独立智能体审查相结合，分别对功能正确性、工程质量和视觉质量进行评分。<br>
◆ 实验显示十二个前沿模型表现有限，最强智能体仅得71.93分（满分100），大多数低于50分。<br>
◆ 模型通常能构建看似合理的基础几何体，但在长程工作流中保持一致性以及满足专业装配与制造要求方面存在明显困难。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40603">GRAM: Geometric Relational Action Model for Robotic Manipulation</a><details><summary>摘要</summary>针对视觉-目标条件策略易学捷径、空间泛化受限的问题，本文提出几何关系动作模型GRAM，统一集成几何感知、关系建模与动作提议生成。<br>
◆ 方法上显式解耦任务相关几何特征的建模，并构建交互实体间的关系表示，再解码为动作提议引导动作生成。<br>
◆ 该设计有效缓解捷径学习，使策略能自适应结合视觉世界建模与几何推理。<br>
◆ 提出RoboCasa-Geom基准，系统评估插值/外推及组合与关系泛化，并控制横向位置、深度和高度变化。<br>
◆ 在RoboCasa GR1桌面基准、其分布外变体及RoboCasa-Geom上均取得领先性能。<br>
◆ 真实世界IRON人形机器人实验进一步验证了其空间推理有效性。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40503">PlanePruner: Plane-Guided Visual Token Compression for 3D Spatial Reasoning</a><details><summary>摘要</summary>本文针对多视角视觉语言模型在三维空间推理中视觉token序列过长、处理成本高的问题，提出平面引导的视觉token压缩框架PlanePruner。<br>
◆ 利用室内场景的平面结构先验，将覆盖同一拟合平面的观测聚合，并保留平面朝向与位置作为几何线索。<br>
◆ 在池化前进行特征增强，由轻量编码器基于外观、patch几何和平面描述符学习特征残差更新。<br>
◆ 利用答案监督联合训练该编码器与语言模型适配器，得到与问题无关、可跨查询复用的场景表示。<br>
◆ 在统一骨干和相同视觉token上限下，于VSI-Bench、ScanQA和SQA3D上优于所比较的视觉token压缩方法，VSI-Bench提升最显著。<br>
◆ 将2420个视觉token压缩至512个，VSI-Bench总体得分达47.02。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40330">STARS*: Staged Agentic Robotic Disassembly System with a Self-Improving Frontier Model</a><details><summary>摘要</summary>论文针对工业拆解中VLA策略泛化差、前沿模型直接控制慢且贵的问题，提出STARS*分阶段智能体系统，用前沿模型递归自改进实现真实机器人主板精密拆解。<br>
◆ 方法上仅用单块源主板练习，由GPT-6.2 Astra渐进编写并递归修订文字笔记与代码例程库，仅凭RGB视角与机器人状态建立空间理解，并以实测位姿误差为引导。<br>
◆ 每个部件类型的接触密集代码技能只需一次人类演示生成，无需仿真环境。<br>
◆ Claude Fable 5.2在库冻结前审计整个自改进流程，防止信息泄漏。<br>
◆ 新Astra借助冻结库在毫米级容差内将夹爪送至技能起始位姿，源主板成功率100%，五块未见主板达64.6%。<br>
◆ 每个成功任务比同模型直接控制少用50%的token，验证了自改进库在真实工业精密操作中的有效性。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40152">Chain-of-Thought Helps Multimodal LLMs See Through Degraded Images</a><details><summary>摘要</summary>本文针对思维链推理对多模态大模型视觉空间推理助益不明确的问题，通过跨五个基准、九种图像退化类型、三级严重程度和七个多模态大模型的系统评测，揭示图像质量是理解该差异的关键因素。<br>
◆ 核心发现：在图像退化条件下，思维链比直接回答更能保持准确率，且增益随退化严重程度增加而扩大。<br>
◆ 配对图像分析表明，退化越强，思维链越能保留对改变答案的视觉差异的敏感性，说明其更好利用了视觉证据。<br>
◆ 对Gemma 3、Llama 3.2和InternVL3的分析揭示了模型在推理轨迹依赖程度以及视觉观察支持与最终答案正确性关系上的差异。<br>
◆ 提出Observe-Align最小干预方法，针对无支持观察和推理与答案不一致问题，实验显示其增加了有支持的观察并减少了推理与最终答案的错位。<br>
◆ 研究阐明了显式推理在视觉证据不完美时何时有益，以及如何针对其行为瓶颈进行干预改进。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2611.00828">Answer Correction with Verifiable Rewards: A Gemma-Family Study of Multi-View Driving QA</a><details><summary>摘要</summary>论文针对多摄像头驾驶问答中后训练收益究竟来自答案选择改变还是答案抽取改善这一区分问题，利用Gemma家族在WaymoQA上的存档评测开展诊断分析。<br>
◆ 在5519道测试题上进行零样本诊断，覆盖多种Gemma检查点并披露服务差异而非将其解释为架构效应。<br>
◆ 最有力的受控证据来自匹配评测框架下的Gemma-4-12B基座与GRPO对比，准确率从73.78%升至75.43%，提升1.65个百分点，场景聚类自助法区间为[+0.84,+2.41]。<br>
◆ 215项改善中213项源于基座答案可抽取但错误，仅2项恢复了此前无法抽取的回答，表明增益主要体现为答案选择而非抽取能力提升。<br>
◆ 类别计数揭示关键安全不对称：常规感知提升5.93个百分点，却掩盖了安全关键危险预测下降1.82个百分点，说明无加权结果奖励可能以牺牲罕见边缘情形换取总体准确率。<br>
◆ 奖励饱和反映采样训练动态而非架构上限，另一组Gemma-31B思考模式对比未检测到平均提升，但不确定性不足以确立等价性。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2607.06564">Lift3D-VLA: Lifting VLA Models to 3D Geometry and Dynamics-Aware Manipulation</a><details><summary>摘要</summary>本文针对现有VLA模型在3D几何理解与动态时序动作建模上的不足，提出Lift3D-VLA统一框架，通过显式点云推理与时间一致动作生成提升机器人操作能力。<br>
◆ 提出增强的2D模型提升策略，将3D点与预训练2D位置嵌入几何对齐，实现视觉编码器内直接点云编码并减少空间信息损失。<br>
◆ 设计几何中心掩码自编码（GC-MAE）双目标自监督框架，同时重建当前点云并预测其未来几何演化，使2D视觉编码器内化3D结构与物理动态。<br>
◆ 提出逐层时序动作建模，利用LLM多层协同预测动作块，实现时间一致的動作生成。<br>
◆ 在22个仿真任务和8个真实操作任务中，MetaWorld与RLBench平均成功率分别提升10.8%和11.1%，真实世界基线领先4个百分点。<br>
◆ 对分布外扰动表现出更强泛化能力。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39846">Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space</a><details><summary>摘要</summary>本文提出Spatial Coding First Exam基准，旨在评估视觉语言模型在度量空间中的原生空间编码能力，通过将真实场景重建为可执行3D程序来联合评测几何、语义与视觉保真度。<br>
◆ 基准覆盖驾驶、室内和桌面三类环境，要求模型从单张未标定RGB图像重建场景并输出可执行3D程序。<br>
◆ 实验显示GPT-6.3 Astra在六个数据集上的宏观平均AbsRel和δ1指标均优于五个专用深度模型。<br>
◆ 通过Sim2Sim2Sim与Real2Sim2Real实验验证空间编码的实际价值，深度辅助重建可降低几何误差并提升下游任务成功率。<br>
◆ Real2Sim2Real证明在重建场景中规划的轨迹能成功迁移到真实机器人操作任务。<br>
◆ 结果凸显度量尺度空间编码对空间理解与具身智能的重要性。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39240">Align to Cooperate: AI-RAN Coordination for Multi-Robot Spatial Alignment</a><details><summary>摘要</summary>本文从通信视角研究多机器人空间对齐问题，提出联合通信与计算的AI-RAN协调框架以实现可扩展的空间对齐。<br>
◆ 通过三机器人5G旁链路激光雷达SLAM实验，揭示直接与间接空间对齐机制及选择性观测请求的协作模式。<br>
◆ 提出AI-RAN协调框架，联合利用Transformer预测的对齐似然与当前对齐图，避免不必要的特征点云上传和几何验证。<br>
◆ 基于Isaac Sim与Sionna RT的无线机器人联合仿真表明，21台机器人场景下端到端平均对齐时延较全点云上传降低81%，较似然感知协调降低68%。<br>
◆ 在保持可比对齐精度的同时显著降低通信与计算开销，并讨论实际部署与大规模空间对齐的研究方向。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39166">Re3D: Towards Agentic Spatial Reasoning via Recursive 3D-Guided Evolution from Videos</a><details><summary>摘要</summary>针对现有视频空间推理方法仅依赖固定采样帧、缺乏对相关3D空间深入探索的问题，本文提出免训练的智能体系统Re3D，通过递归3D引导演化在3D地图测量与帧更新之间交替迭代。<br>
◆ 系统由三个核心智能体组成：感知智能体利用工具从当前帧解析线索并测量3D地图以识别缺失线索，重构智能体探索相关新帧并用互补证据更新地图。<br>
◆ 感知与重构智能体循环迭代，使3D地图由粗到细逐步精化，最终由推理智能体接收经证据门验证的线索完成稳健的空间推理。<br>
◆ 整个方法无需任何训练，在四个空间推理基准上取得最先进结果，超越空间多模态大模型、智能体及多个闭源模型。<br>
◆ 在VSI-Bench上达到73.9，超过Cambrian-S的67.5和GPT-5.4的55.5。<br>
◆ 在STI-Bench达46.3、UCS-Bench达45.9、OVO-S-Bench达49.1，为开源方法中最佳。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38762">Active Spatial Reasoning Beyond Local Perception</a><details><summary>摘要</summary>论文针对现有空间智能评测局限于局部感知、答案可直接从单一视角看到的问题，提出主动空间推理新设定并构建BeyondSight基准，包含763个ProcTHOR房屋中的2000个回合，要求智能体获取分散前提、恢复3D几何并整合推断。<br>
◆ 形式化定义“超越局部感知的主动空间推理”：所有视角只呈现前提而不直接显示答案，答案依赖尚未执行的操作或尚未发生的变化。<br>
◆ 基准要求智能体跨房间获取相关前提视图、恢复三维几何、整合证据以推断空间关系与结果。<br>
◆ 十二个视觉语言模型测试中开源模型接近随机水平，主要原因是根本未获取所需证据；GPT-6 Astra达57.0%，但即使前提在视野内仍在图像平面度量关系。<br>
◆ 加入规划、记忆和深度工具的智能体框架未能弥合差距，尤其在前提位于其他房间的Global问题上表现脆弱：规划点名了正确房间却未执行，记忆未追踪已找到的前提。<br>
◆ 结论指出智能体真正缺乏的是计划的闭环执行、按3D索引前提的记忆，以及避免距离和角度透视畸变的视图选择。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38632">Memor: Scaling Flexible Memory Decoding for Spatial Intelligence</a><details><summary>摘要</summary>论文针对空间智能任务各自建模、缺乏统一场景记忆的问题，提出Memor：仅用位姿与几何预训练，构建一个可被多种任务以各自查询读取的共享潜在场景记忆。<br>
◆ 任意任务可用点、相机射线、语言或带噪token等不同查询读取同一记忆，同一套权重支持离线全视图构建与在线逐视图构建。<br>
◆ 模型和数据规模扩大时性能持续提升，6B参数版本是离线与在线前馈重建中最准确的模型，在多达2048视图上无需光束法平差即可匹配或超越SfM。<br>
◆ 冻结主干、仅训练任务解码器即可用少量预训练GPU时数，在4D跟踪、3D语言定位、机器人导航及静态与动态新视角合成上媲美或超越专用方法。<br>
◆ 四类任务均随预训练阶段主干所见图像增多而提升，作者将发布模型、基准与训练方案。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38163">Litchi: A Multiscale Agentic Simulator for Physical AI</a><details><summary>摘要</summary>该论文针对物理AI仿真器在跨尺度任务中难以兼顾开放环境与精细物理交互的问题，提出第四代“智能体仿真器”范式及多尺度仿真平台Litchi，由编码智能体自动构建世界、添加物理、校准测量并开发策略。<br>
◆ 提出按机器人交互尺度与决策频率双轴设计的Litchi架构，松散对应System 2/1/0层级：Pangea面向室内外长时程空间推理与导航，Agora面向商场等移动操作，Forge面向工具使用与复杂材料工作单元。<br>
◆ 构建任务导向引擎LitchiCore（基于Warp），由人类专家提供智能体缺失的物理感知，编码智能体将其转化为可复用求解器组件，全过程记录以供人工与硬件核验。<br>
◆ 所有组件在决策层通过人工验证，真机测试这一更严格的控制层标准已覆盖首批任务。<br>
◆ 在75项以上任务中，需要新求解器的比例从68%降至24%，仿真训练的策略在留出真机试验中分别取得30/30、19/20和8/10的成功率。<br>
◆ 论文主张智能体仿真器将随人类交互持续进化，以远低于当前真机成本的方式闭合Real2Sim2Real循环。</details></td></tr>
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
<tr><td><a href='https://github.com/hku-mars/FAST_LIO'>FAST_LIO</a></td><td>5520</td><td>A computationally efficient and robust LiDAR-inert</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO2'>FAST-LIVO2</a></td><td>5006</td><td>FAST-LIVO2: Fast, Direct LiDAR-Inertial-Visual Odo</td></tr>
<tr><td><a href='https://github.com/hku-mars/r3live'>r3live</a></td><td>2502</td><td>A Robust, Real-time, RGB-colored, LiDAR-Inertial-V</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO'>FAST-LIVO</a></td><td>1669</td><td>A Fast and Tightly-coupled Sparse-Direct LiDAR-Ine</td></tr>
<tr><td><a href='https://github.com/hku-mars/loam_livox'>loam_livox</a></td><td>1634</td><td>A robust LiDAR Odometry and Mapping (LOAM) package</td></tr>
<tr><td><a href='https://github.com/hku-mars/LiDAR_IMU_Init'>LiDAR_IMU_Init</a></td><td>1568</td><td>[IROS2022] Robust Real-time LiDAR-inertial Initial</td></tr>
<tr><td><a href='https://github.com/hku-mars/Point-LIO'>Point-LIO</a></td><td>1412</td><td>Point-LIO</td></tr>
<tr><td><a href='https://github.com/hku-mars/livox_camera_calib'>livox_camera_calib</a></td><td>1331</td><td>This repository is used for automatic calibration </td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-Calib'>FAST-Calib</a></td><td>1170</td><td>A Handy Extrinsic Calibration Tool for LiDAR-camer</td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER'>SUPER</a></td><td>1153</td><td>SUPER</td></tr>
<tr><td><a href='https://github.com/hku-mars/BALM'>BALM</a></td><td>965</td><td>An efficient and consistent bundle adjustment for </td></tr>
<tr><td><a href='https://github.com/hku-mars/ikd-Tree'>ikd-Tree</a></td><td>822</td><td>This repository provides implementation of an incr</td></tr>
<tr><td><a href='https://github.com/hku-mars/r2live'>r2live</a></td><td>788</td><td>R2LIVE: A Robust, Real-time, LiDAR-Inertial-Visual</td></tr>
<tr><td><a href='https://github.com/hku-mars/STD'>STD</a></td><td>754</td><td>A 3D point cloud descriptor for place recognition</td></tr>
<tr><td><a href='https://github.com/hku-mars/ImMesh'>ImMesh</a></td><td>752</td><td>ImMesh: An Immediate LiDAR Localization and Meshin</td></tr>
<tr><td><a href='https://github.com/hku-mars/VoxelMap'>VoxelMap</a></td><td>742</td><td>一种高效的概率自适应体素映射方法，用于激光雷达里程计，提升定位精度和效率。</td></tr>
<tr><td><a href='https://github.com/hku-mars/Voxel-SLAM'>Voxel-SLAM</a></td><td>716</td><td>Voxel-SLAM</td></tr>
<tr><td><a href='https://github.com/hku-mars/M-detector'>M-detector</a></td><td>691</td><td>M-detector</td></tr>
<tr><td><a href='https://github.com/hku-mars/ROG-Map'>ROG-Map</a></td><td>649</td><td>ROG-Map</td></tr>
<tr><td><a href='https://github.com/hku-mars/mlcc'>mlcc</a></td><td>646</td><td>Fast and Accurate Extrinsic Calibration for Multip</td></tr>
<tr><td><a href='https://github.com/hku-mars/HBA'>HBA</a></td><td>631</td><td>[RAL 2023] A globally consistent LiDAR map optimiz</td></tr>
<tr><td><a href='https://github.com/hku-mars/MARSIM'>MARSIM</a></td><td>609</td><td>MARSIM是一款轻量级、点云逼真的LiDAR无人机模拟器。</td></tr>
<tr><td><a href='https://github.com/hku-mars/IKFoM'>IKFoM</a></td><td>575</td><td>A computationally efficient and convenient toolkit</td></tr>
<tr><td><a href='https://github.com/hku-mars/GS-SDF'>GS-SDF</a></td><td>557</td><td>[IROS 2025] LiDAR-Augmented Gaussian Splatting and</td></tr>
<tr><td><a href='https://github.com/hku-mars/LTAOM'>LTAOM</a></td><td>519</td><td>LTAOM</td></tr>
<tr><td><a href='https://github.com/hku-mars/LIV_handhold_2'>LIV_handhold_2</a></td><td>501</td><td>LIV-Eye: A Low-Cost LiDAR-Inertial-Visual Fusion 3</td></tr>
<tr><td><a href='https://github.com/hku-mars/Swarm-LIO2'>Swarm-LIO2</a></td><td>478</td><td>[T-RO 24] Swarm-LIO2: Decentralized, Efficient LiD</td></tr>
<tr><td><a href='https://github.com/hku-mars/btc_descriptor'>btc_descriptor</a></td><td>383</td><td>btc_descriptor</td></tr>
<tr><td><a href='https://github.com/hku-mars/D-Map'>D-Map</a></td><td>353</td><td>D-Map provides an efficient occupancy mapping appr</td></tr>
<tr><td><a href='https://github.com/hku-mars/DALIO'>DALIO</a></td><td>298</td><td>Degeneracy-Aware, Efficient LiDAR-Inertial Odometr</td></tr>
<tr><td><a href='https://github.com/hku-mars/UMI-3D'>UMI-3D</a></td><td>286</td><td>UMI-3D SLAM and Data Processing Pipeline: https://</td></tr>
<tr><td><a href='https://github.com/hku-mars/M2Mapping'>M2Mapping</a></td><td>275</td><td>[ICRA 2025] Neural Surface Reconstruction and Rend</td></tr>
<tr><td><a href='https://github.com/hku-mars/IPC'>IPC</a></td><td>259</td><td>Integrated Planning and Control for Quadrotor Navi</td></tr>
<tr><td><a href='https://github.com/hku-mars/SLAM-HKU-MaRS-LAB'>SLAM-HKU-MaRS-LAB</a></td><td>247</td><td>In this repository, we present our research works </td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER-Hardware'>SUPER-Hardware</a></td><td>238</td><td>SUPER-Hardware</td></tr>
<tr><td><a href='https://github.com/hku-mars/BDM'>BDM</a></td><td>236</td><td>Memory-Efficient Boundary Map for Large-Scale Occu</td></tr>
<tr><td><a href='https://github.com/hku-mars/dyn_small_obs_avoidance'>dyn_small_obs_avoidance</a></td><td>231</td><td>dyn_small_obs_avoidance</td></tr>
<tr><td><a href='https://github.com/hku-mars/decentralized_loam'>decentralized_loam</a></td><td>223</td><td>decentralized_loam</td></tr>
<tr><td><a href='https://github.com/hku-mars/LAMM'>LAMM</a></td><td>220</td><td>LAMM</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO-RS'>FAST-LIVO-RS</a></td><td>176</td><td>FAST-LIVO-RS 是一种考虑卷帘快门效应的激光雷达-惯性-视觉里程计系统。</td></tr>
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
<tr><td><a href='https://github.com/ethz-asl/lidar_align'>lidar_align</a></td><td>1073</td><td>A simple method for finding the extrinsic calibrat</td></tr>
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
<tr><td><a href='https://github.com/ethz-asl/BIEVR-LIO'>BIEVR-LIO</a></td><td>391</td><td>[RSS 2026] 🦫 BIEVR-LIO: Robust LiDAR-Inertial Odom</td></tr>
<tr><td><a href='https://github.com/ethz-asl/panoptic_mapping'>panoptic_mapping</a></td><td>334</td><td>A flexible submap-based framework towards spatio-t</td></tr>
<tr><td><a href='https://github.com/ethz-asl/vgn'>vgn</a></td><td>314</td><td>Real-time 6 DOF grasp detection in clutter.</td></tr>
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
<tr><td><a href='https://github.com/ethz-asl/ssc_exploration'>ssc_exploration</a></td><td>113</td><td>Incremental 3D Scene Completion for Safe and Effic</td></tr>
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
