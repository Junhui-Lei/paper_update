![计算机视觉论文速递 · arXiv Daily](./docs/banner.svg)

更新于 2026.12.30 · [全部分组](./docs/archive.md) · [离线网页版](./docs/index.html) · [使用说明](./docs/README.md#浏览论文)

| 论文分组 | 本页速览 | 完整收录 |
| --- | ---: | ---: |
| SLAM | [15 篇](#slam) | [查看全部 245 篇](./docs/topics/slam.md) |
| 几何退化与可观测性 | [15 篇](#几何退化与可观测性) | [查看全部 662 篇](./docs/topics/几何退化与可观测性.md) |
| 滤波一致性与过度自信 | [15 篇](#滤波一致性与过度自信) | [查看全部 20 篇](./docs/topics/滤波一致性与过度自信.md) |
| 气压辅助导航与高度估计 | [15 篇](#气压辅助导航与高度估计) | [查看全部 37 篇](./docs/topics/气压辅助导航与高度估计.md) |
| VLN | [15 篇](#vln) | [查看全部 522 篇](./docs/topics/vln.md) |
| 空间智能 | [15 篇](#空间智能) | [查看全部 1685 篇](./docs/topics/空间智能.md) |

<details>
<summary><strong>展开全部摘要</strong> · 本页 90 篇</summary>

<p><strong>SLAM</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2611.22385">DGV-DLIVO: Degeneracy-Guided Visual Fusion for Direct LiDAR-Inertial-Visual Odometry in Degenerate Tunnel Environments</a> · <a href="https://github.com/0RayZhang0/DGV-DLIVO">代码</a><p>本文针对水电站泄洪隧洞等长距离地下设施中重复几何结构导致LiDAR沿隧道轴向约束不足、弱纹理与光照变化加剧视觉退化的问题，提出DGV-DLIVO——一种退化引导的视觉融合直接LiDAR-惯性-视觉里程计方法。<br>
◆ 创新性地将LiDAR退化方向作为主动引导信号，而非将视觉视为通用互补传感器，用于确定有效视觉区域并建立LiDAR锚定的视觉关联。<br>
◆ 提出子空间选择性融合策略，仅将视觉约束引入缺失的运动子空间，同时自适应抑制同方向上不可靠的LiDAR信息并保留可靠几何约束。<br>
◆ 在真实水电站隧洞实验中，主流LIO、LIVO和VIO方法出现停滞、振荡、严重欠行、曲线漂移或发散，而本方法在车载和手持采集下均保持连续且方向一致的隧道轴向运动估计。<br>
◆ 在40米隧道序列上达到91.4%的行进比率，显著提升了纵向运动恢复能力和轨迹稳定性，验证了退化引导自适应融合在严重退化地下环境中机器人巡检的有效性。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44508">Gravity-Anchored Tilt Correction: A Plug-in Layer that Suppresses Height Drift in LiDAR-Inertial Odometry</a><p>本文针对LiDAR惯性里程计在道路上高程漂移严重的问题，提出一种外挂于未修改里程计输出的重力锚定倾斜校正层，通过恢复估计器外部缺失的重力参考来抑制轨迹缓慢倾斜。<br>
◆ 该方法利用加速度计和里程计自身速度在十秒窗口内测量重力方向，并在每次扫描时按小比例将轨迹拉回重力方向，从而消除恒定校正无法处理的残余倾斜。<br>
◆ 加速度计零偏与起始垂直方向误差被在线估计，且借助车辆转弯使二者与里程计倾斜可区分，低噪声陀螺仪可进一步降低校正滞后。<br>
◆ 在四个公开数据集四类惯性传感器的37段行驶（161公里）上，该方法将FAST-LIO2从头累积的高程误差从81.4米降至1.36米，全轨迹对齐后残余误差从11.1米降至0.56米，且不影响水平精度。<br>
◆ 相同参数下，该方法还将LIO-SAM、KISS-ICP和GenZ-ICP的累积高程误差分别降低22倍、45倍和69倍。</p></td></tr>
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
</tbody>
</table>

<p><strong>几何退化与可观测性</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46525">OmniNWM-fast: Real-Time Interactive 4D World Modeling for Autonomous Driving</a><p>本文针对驾驶世界模型沿单一自车轨迹生成视频、场景演化与观测视角耦合的问题，提出实时交互式4D驾驶世界模型OmniNWM-fast，统一动作控制的因果生成、在线4D场景重建与轻量3D传感器预测。<br>
◆ 基于OmniNWM的联合多模态潜在空间与规范Plücker射线图，将50步双向生成器蒸馏为带滚动KV缓存的少步因果模型，并用分阶段蒸馏抑制长时域多模态漂移。<br>
◆ 提出几何保护的Fréchet距离校准，结合冻结ConvNeXt特征与非对称梯度投影，在锐化RGB图像的同时保持度量深度与语义对齐。<br>
◆ 每帧解码即更新四层4D高斯场景且无需逐场景优化，将场景时间与观测位姿解耦，支持连续离轨导航与冻结时间检视，并用单次细化器实时填补遮挡区域。<br>
◆ 联合传感器头共享编码器并利用自车运动对齐的历史，预测3D语义占据与LiDAR回波。<br>
◆ 在nuScenes上无地图条件下以4步达19.2 FPS、2步达31.5 FPS流式生成RGB，长时域rollout的FVD较HD地图条件化的OmniDreams降低70.3%，前视锥占据IoU为其1.78倍、前向LiDAR距离召回为其2倍，单GPU细化视图29 Hz、联合传感器输出90.6 Hz，并可零样本迁移到未见nuPlan相机配置。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46247">PASAR-3D: Skeleton-Guided Part-Level Reconstruction of Road Furniture from a Single Image</a><p>本文针对城市道路设施单视图重建中深度歧义与部件几何不稳定的问题，提出基于骨架引导的部件级重建方法PASAR-3D。<br>
◆ 利用刚性支撑结构约束各附件在杆臂骨架上的安装位置，实现骨架引导的部件级建模。<br>
◆ 设计几何求解器，联合考虑投影一致性、与支撑面的接触以及相邻附件间隙，估计初始位姿。<br>
◆ 引入大语言模型智能体，对比渲染视图与输入图像并检查相邻附件安装关系，识别局部缺陷并指导位姿修正。<br>
◆ 建立连接单张街景图像、2D掩码与实测LiDAR数据的基准，以参考点云最大轴向跨度的2%作为距离容差评估几何与安装位置。<br>
◆ 实验取得55.67%的平均部件F值，较直接放置相同初始部件提升21.14个百分点。</p></td></tr>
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
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44652">GeoAct: Queryable Geometric Representations for Autonomous Driving</a><p>GeoAct针对自动驾驶栈需要推理时度量级几何且下游模块无需重跑重建即可读取的问题，提出一种校准感知编码器，将多相机图像历史转为共享几何记忆。<br>
◆ 该几何记忆支持两种读取：DPT式稠密头预测逐像素度量深度与点图，点查询则回答某像素某时刻所见表面在请求时刻的位置。<br>
◆ 编码器约1亿参数，仅用投影LiDAR与单目伪标签训练，无需蒸馏大型3D模型。<br>
◆ 在NAVSIM/OpenScene测试集上，无测试时尺度对齐即达0.1093 AbsRel，精度超过带逐场景oracle尺度的GeoX。<br>
◆ 冻结编码器下接适配器与DrivoR规划器取得91.78 PDMS，高于同预算下的冻结GeoX记忆（90.83）。<br>
◆ 受控续训实验揭示权衡：去掉稠密监督可改善观测运动预测但损害当前帧几何，且在冻结迁移协议下两种变体无可检测的规划差异。</p></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43317">Scene-SSM: A World-Anchored State Space Memory for Streaming LiDAR Semantic Segmentation</a><p>Scene-SSM针对LiDAR语义分割中单帧独立标注导致远处和遮挡区域点稀少的问题，提出一种将冻结的单帧分割网络转化为流式分割的轻量记忆模块。<br>
◆ 方法核心是维护一个锚定在世界坐标系、包含五个分辨率的稀疏状态令牌网格。<br>
◆ 每帧点先通过局部注意力从周围存储单元读取信息，经零初始化残差加到骨干特征上，再以门控线性递归写入记忆。<br>
◆ 由于先读后写且残差初始为零，空记忆时网络等价于原骨干，增益可完全归因于记忆。<br>
◆ 仅需0.21M可训练参数和每帧6.9ms额外延迟，即可将冻结PTv3在SemanticKITTI验证集从67.35提升至70.83 mIoU。<br>
◆ 在40米以外区域提升12.47 mIoU，14种设计变体的对照实验表明增益主要来自同一位置随时间的证据积累，且感知存储状态的更新门是关键。</p></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2612.42481">Automated virtual forest reconstruction from terrestrial lidar for radiative transfer simulation and synthetic data generation</a><p>本文针对地面激光雷达（TLS）点云重建虚拟森林劳动密集的问题，提出了一套基于开源工具的近自动化网格化虚拟森林重建流程，并结合三维辐射传输模拟进行验证与合成数据生成。<br>
◆ 方法上耦合RayExtract（地形提取、单木分割与定量结构模型拟合）与LeafGen（叶片网格生成），从TLS点云重建显式网格虚拟森林。<br>
◆ 在智利巴塔哥尼亚国家公园重建了6个70×70米落叶阔叶林样地，并开展Helios++的TLS模拟与Eradiate的Sentinel-2 TOA BRF模拟两项实验。<br>
◆ 自动单木分割显著降低了重建工作量，对垂直木面积密度和叶面积密度剖面的相对平均绝对差异分别为10.1%和11.8%，Sentinel-2各波段TOA BRF平均差异小于1%。<br>
◆ 模拟TLS扫描与实测数据视觉吻合良好，Sentinel-2模拟捕捉了光谱与样地间变异，但部分波段差异可达约30%，揭示重建与辐射传输模拟仍存在不确定性。<br>
◆ 该开放可脚本化框架支持生成具有已知真值的高分辨率合成点云与光学影像，为跨传感器、跨尺度的物理驱动森林遥感反演提供了可扩展基础。</p></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2612.07278">SwiftCrafter: Convergence-Aware Token Routing for Efficient LiDAR-Guided Driving Scene Reconstruction</a><p>论文针对现有扩散式驾驶场景重建中均匀去噪导致计算浪费的问题，提出收敛感知的token路由框架SwiftCrafter，实现高效LiDAR引导重建。<br>
◆ 发现视觉token在流匹配轨迹上收敛高度不均，简单区域快速收敛而退化严重区域需持续精修，据此设计轻量路由器动态识别暂时收敛token使其跳过昂贵的DiT推理，需要时再激活，减少冗余计算。<br>
◆ 提出模态解耦注意力MDA，将像素对齐的LiDAR先验注入伪影潜变量而不破坏几何特征，保持几何一致性。<br>
◆ 结合KV-cache避免重复计算LiDAR特征，高效合成高质量新视角以提供额外重建监督。<br>
◆ 在驾驶数据集上的实验表明，SwiftCrafter显著降低延迟和内存占用，同时保持或提升几何保真度。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.42345">RPDrive: Rich Multi-Teacher Distillation for Plain Driving VLMs</a><p>RPDrive针对驾驶视觉语言模型缺乏度量几何与运动基础、现有蒸馏方法引入教师误差且从预测而非观测中学习运动的问题，提出将几何、语义和场景流蒸馏进现有视觉token的多教师蒸馏方法。<br>
◆ 方法核心是不增加推理时的额外参数或计算开销，直接将三类教师知识蒸馏到VLM已有的视觉token中。<br>
◆ 利用LiDAR对几何教师进行离线深度修正，并通过特征重拟合将修正传递到蒸馏目标中，使模型深度估计比原始教师更准确。<br>
◆ 流教师提供帧间直接观测到的运动信息，而非依赖预测，并以提示像素处的问答形式训练模型用语言统一表达深度、语义和运动。<br>
◆ 实验显示其在空间问答上超越更大模型，开环碰撞率在所有对比方法中最低，且通用视觉问答能力未受超出常规语言微调的损失。<br>
◆ 结果表明更丰富的物理监督能在标准VLM框架内有效提升驾驶能力。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41852">DIVE-Mapping: Metric-Divergence-Guided Large-Scale Multi-Session LiDAR Mapping</a><p>论文针对多会话激光雷达建图中位姿图优化无法消除点云错位、全局BA扩展性差且局部BA难以控制子问题与全局融合的问题，提出度量散度引导的DIVE-Mapping框架。<br>
◆ 创新性地直接基于配准点云计算度量散度及其位姿信息矩阵，提供可物理解释的几何准则，同时刻画对齐证据强度与方向可观测性，适配异构激光雷达与不同优化阶段。<br>
◆ 从粗对齐轨迹中提取并验证连续重叠区域，利用BA前信息将大区域拆分为尺寸可控、强耦合的子问题以执行局部空间BA。<br>
◆ 利用BA后信息为全局PGO因子加权，将局部精化跨会话传播，且无需针对数据集调参。<br>
◆ 在涵盖五种激光雷达的公开与自采数据集上以单一参数集运行，轨迹精度、地图质量和全局重定位均优于多会话SLAM、地图合并与BA基线。<br>
◆ 平均绝对轨迹误差降低51.5%，相比分层BA运行速度最高提升6.0倍，峰值内存最多减少59.7%。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41717">Reliability-Aware Temporal Multimodal Fusion of LiDAR and 4D Radar for Adverse-Weather 3D Object Detection</a> · <a href="https://github.com/Odyssey1217/TMF">代码</a><p>本文针对恶劣天气下LiDAR前景点丢失与4D雷达低分辨率导致单帧观测不完整的问题，提出首个面向LiDAR-4D雷达三维目标检测的多帧时序融合框架TMF。<br>
◆ 提出时序雷达去噪块TRD，通过可靠性感知的时序重加权在聚合时抑制杂波，防止时序噪声跨帧累积。<br>
◆ 提出雷达引导时序补偿块RGTC，以稀疏性引导的跨模态检索，在4D雷达指示缺失观测处查询历史LiDAR特征。<br>
◆ 提出退化感知门控先验融合块DGPF，将检索到的历史特征与当前帧进行门控融合，聚焦关键信息。<br>
◆ 在K-Radar数据集上验证有效性，恶劣天气下相较原始L4DR平均AP_3D提升6.49%。<br>
◆ 揭示朴素时序融合因噪声累积与历史观测不可靠而收益甚微甚至劣于单帧基线，凸显可靠性建模的必要性。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41628">Khronos-2: Lifelong Spatio-Temporal Metric-Semantic SLAM with Bounded Memory</a><p>Khronos-2针对动态环境中长期时空度量语义SLAM地图随运行时间无限增长的问题，提出将地图规模约束于场景空间范围而非运行时长的方法。<br>
◆ 提出从形变图中近似边缘化机器人位姿的方法，并在纯平移图模型下证明该边缘化为精确且具有闭式解。<br>
◆ 证明控制点之间的耦合随时间间隔呈指数衰减，因此无需构造稠密边缘化矩阵即可构建图结构。<br>
◆ 开发终身建图模块，可在归档地图中配准重访、无需机器人轨迹即可就地校正漂移，并在保留变化证据的同时融合冗余几何。<br>
◆ 在仿真及轮式、足式、手持平台的RGB-D与激光雷达室内外实验中，Khronos-2在几乎所有指标上匹配或超过Khronos。<br>
◆ 在近一小时重访场景下，地图大小减少84.9%，且精度与未融合地图相当。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.32502">Caladan: Multimodal 3D World Generation</a><p>Caladan旨在解决现有3D世界生成方法依赖逆渲染恢复外观、仅在传感器空间生成观测或解耦几何生成与传感器渲染的局限，提出一种统一3D生成与原生传感器渲染的多模态3D世界生成器。<br>
◆ 采用无潜变量的流匹配方法生成由几何与传感器属性组成的粗场景表示，并通过单次前馈提升为3D高斯。<br>
◆ 在全部传感器域的并集上进行对抗训练，使表示支持逼真的相机与LiDAR渲染，并具备视角相关强度与射线丢失建模能力。<br>
◆ 可对无界室内外环境进行多数据模态的可控生成，联合生成场景结构与传感器外观。<br>
◆ 在真实室内外数据集上，图像与LiDAR指标均优于条件场景生成器和专用LiDAR生成器，真实感匹配多相机视频模型且几何一致性更高。<br>
◆ 场景生成速度最高提升一个数量级。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2608.19522">LF-GICP: Parameter-Free Degeneracy-Aware LiDAR Odometry via a Voxel-Normal Localizability Field</a><p>本文针对激光雷达里程计在隧道、走廊等几何退化环境中沿不可观测轴无界漂移、现有退化处理需按环境调参的问题，提出一种无需调参的退化感知方法。<br>
◆ 指出现有体素化GICP中协方差正则化会人为掩盖平移退化，使GN Hessian无法反映真实可观测性。<br>
◆ 提出无正则化的体素法向可定位性场，并用两个统计量刻画退化：归一化比例f0检测方向各向异性，绝对单体素质量λ0区分信息缺失（隧道）与信息稀释（稠密开阔场景）。<br>
◆ 用时间中值门控融合两个统计量，触发Fisher信息对应加权，实现自适应退化处理。<br>
◆ 仅在两条短序列上按固定规则标定一次后冻结参数，在相同评测协议下取得最低KITTI相对平移误差0.865%，并在GEODE隧道、MulRan和HeLiPR均值上优于重跑的基线方法，且无需重新调参即可泛化到四种传感器类型。<br>
◆ 实证表明直线均匀隧道沿轴向对纯激光雷达配准仍本质不可观测。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2604.05668">A BEV-Fusion Based Framework for Sequential Multi-Modal Beam Prediction in mmWave Systems</a><p>本文针对毫米波系统中波束训练开销大的问题，提出了一种基于BEV融合的框架，将相机、激光雷达、雷达和GPS统一到共享鸟瞰图表示中进行序贯多模态波束预测。<br>
◆ 创新性地在BEV空间而非全局池化的一维特征上进行融合，保留了跨模态的几何结构与视觉语义密度。<br>
◆ 采用基于交叉注意力的学习式相机到BEV模块，无需精确相机标定即可生成BEV对齐的视觉特征。<br>
◆ 使用时序Transformer聚合五步序贯观测，实现运动感知的波束预测。<br>
◆ 在DeepSense 6G基准的场景32、33和34上取得约87%的距离准确率，优于TransFuser基线。<br>
◆ 结果表明BEV空间融合为感知辅助波束预测提供了一种有效的空间抽象方式。</p></td></tr>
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
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44508">Gravity-Anchored Tilt Correction: A Plug-in Layer that Suppresses Height Drift in LiDAR-Inertial Odometry</a><p>本文针对LiDAR惯性里程计在道路上高程漂移严重的问题，提出一种外挂于未修改里程计输出的重力锚定倾斜校正层，通过恢复估计器外部缺失的重力参考来抑制轨迹缓慢倾斜。<br>
◆ 该方法利用加速度计和里程计自身速度在十秒窗口内测量重力方向，并在每次扫描时按小比例将轨迹拉回重力方向，从而消除恒定校正无法处理的残余倾斜。<br>
◆ 加速度计零偏与起始垂直方向误差被在线估计，且借助车辆转弯使二者与里程计倾斜可区分，低噪声陀螺仪可进一步降低校正滞后。<br>
◆ 在四个公开数据集四类惯性传感器的37段行驶（161公里）上，该方法将FAST-LIO2从头累积的高程误差从81.4米降至1.36米，全轨迹对齐后残余误差从11.1米降至0.56米，且不影响水平精度。<br>
◆ 相同参数下，该方法还将LIO-SAM、KISS-ICP和GenZ-ICP的累积高程误差分别降低22倍、45倍和69倍。</p></td></tr>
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
</tbody>
</table>

<p><strong>VLN</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46016">Patch2Fly: Aligning Visual Tokens with Action Space for Aerial Vision-Language Navigation</a><p>针对空中视觉语言导航中行为克隆仅监督专家单步动作、未充分利用后续轨迹意图与场景几何的问题，论文提出Patch2Fly框架，通过稠密动作监督将视觉token与候选飞行动作对齐。<br>
◆ 利用相机几何将前视与下视图像的每个图像块映射为固定长度三维位移加偏航旋转的“块动作”，建立视觉token与候选飞行动作的一一对应关系。<br>
◆ 训练时由专家轨迹前瞻点构建进度图、由同步深度观测构建净空图，对视野内每个候选动作同时监督任务进度与碰撞风险。<br>
◆ 推理时仅输入两路RGB视图与语言指令，单次前向并行预测两张地图与到达概率，再由控制器在视野和净空约束下做闭环决策。<br>
◆ 在UAV-Need-Help的Seen、Unseen Object、Unseen Map划分上闭环导航成功率分别为77.79%、74.88%、59.29%，净空尺度校准后最后一组升至66.18%。<br>
◆ 在仅用离线专家演示训练的模仿学习方法中取得最高成功率。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2605.26503">Uncertainty-Aware Gaussian Map for Vision-Language Navigation</a><p>本文针对视觉语言导航中智能体常忽略感知不确定性（如证据不足、空间线索歧义）的问题，提出显式建模几何、语义和外观三种感知不确定性并融入观测空间以支持决策的方法。<br>
◆ 构建语义高斯地图（SGM），由全景观测初始化的可微3D高斯基元组成，编码环境几何结构与语义内容。<br>
◆ 几何不确定性通过高斯位置与尺度的变分扰动估计，评估结构可靠性；语义不确定性通过扰动高斯语义属性捕捉歧义解释；外观不确定性用Fisher信息度量渲染观测对高斯级变化的敏感性。<br>
◆ 将三种不确定性融入SGM，扩展为统一的3D价值地图，把不确定性作为可供性与约束支撑可靠导航。<br>
◆ 在多个VLN基准上开展综合评估，验证了该智能体的有效性。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45603">GATOR: What Makes Conversations Successful in Collaborative Navigation?</a><p>论文针对双人协作导航中双方互不知位置时如何通过语言建立共享心智模型的问题，开发了GATOR游戏并收集475局对话数据进行分析。<br>
◆ 方法上构建了曼哈顿街景虚拟环境中的向导-游客双人文本沟通导航游戏，限时8分钟，并分两阶段收集154名参与者的475局数据。<br>
◆ 第一阶段对聊天消息按类型标注，用逻辑回归和SHAP值分析对话特征与导航成功速度的关系，发现前90秒的对话特征即可优于朴素基线预测游戏结果。<br>
◆ 分析表明更快成功的游戏与更多地标引用、更长消息以及游客积极确认向导指令相关，并结合定性分析提炼出成功对话的三大要素：描述性语言、行动前主动澄清、积极参与如及时回应。<br>
◆ 第二阶段让玩家遵循这些策略后，成功率从第一阶段的66%提升至78%，验证了策略有效性。<br>
◆ 研究结论可为与人协作导航的AI智能体设计及未来视觉语言导航数据收集提供指导。</p></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2609.33097">Query, Align, and Distill: Navigation-Aware Cross-Modal Interaction for Efficient Vision-and-Language Navigation</a><p>本文针对大规模视觉语言导航模型参数多、部署成本高的问题，提出先构建高性能教师模型、再通过蒸馏训练紧凑学生模型的两阶段高效导航方法。<br>
◆ 教师模型引入少量可学习查询槽，通过可导航查询生成器从全景观测中显式提取全局与局部可导航证据，使导航证据选择明确且可压缩。<br>
◆ 教师模型借助指令-查询对齐器将证据token逐步与指令接地，用于策略预测，形成显式的查询瓶颈。<br>
◆ 以该查询瓶颈作为蒸馏接口，通过导航感知的token自适应目标迁移教师关注的全局与局部可导航查询，实现“关注何处”和“如何行动”的双重迁移。<br>
◆ 在微调阶段进一步匹配动作分布，提升学生模型的动作决策一致性。<br>
◆ 标准VLN基准实验表明，学生模型导航性能几乎与教师持平，同时参数量相比教师减少93.65%。</p></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2605.19600">FlyMirage: A Fully Automated Generation Pipeline for Diverse and Scalable UAV Flight Data via Generative World Model</a> · <a href="https://lij1500.github.io/flymirage_website/">代码</a><p>本文针对空中视觉语言导航数据集难以兼顾规模、多样性与真实感的问题，提出FlyMirage全自动数据生成流水线，利用大语言模型设计场景并由生成式世界模型实例化为高保真3DGS场景。<br>
◆ 以LLM作为环境设计器促进场景多样性，配合生成式世界模型将设计转化为高保真3D高斯泼溅场景。<br>
◆ 自动化场景探索与语义信息获取，大幅降低人工成本并保证飞行数据可行性。<br>
◆ 集成动态可行的规划器生成无人机轨迹，形成可扩展的全自动工具链。<br>
◆ 基于该工具链构建大规模、多样且照片级真实的空中VLN数据集。<br>
◆ 在生成数据上微调pi_0模型，仿真与真实环境中均验证其在完全未见场景下导航能力的提升。</p></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2609.32292">Affordance-Conditioned Decision Making: Bridging the Semantic-Spatial Gap in Zero-Shot Cross-Floor Vision-and-Language Navigation</a><p>论文针对零样本跨楼层视觉语言导航中高层语义规划难以转化为可靠物理执行的问题，提出PACE（偏好精炼的可供性条件执行）监督式局部执行模块，通过将过渡语义 grounding 为可执行可供性位姿来弥合语义-空间鸿沟。<br>
◆ 方法核心是将楼梯、门道等过渡相关语义映射为以智能体为中心的长时域可通行可供性位姿，并以此空间目标条件化短时域动作生成，实现语义目标与物理执行对齐。<br>
◆ 提出失败感知的偏好精炼后训练策略，利用 rollout 衍生的成对样本对比正常/恢复行为与偏差放大行为，提升闭环纠错能力。<br>
◆ 将PACE集成到六个开源零样本VLN导航器中，在R2R-CE跨楼层子集上平均成功率从16.35%提升至27.65%，在RxR-CE上从4.76%提升至12.06%。<br>
◆ 真实世界实验验证了PACE在未见环境中的适用性，表明可通行可供性能够有效桥接语义意图与可靠具身行为。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2606.01788">PlatonicNav: Unveiling Semantic Correspondence in Navigation with Platonic Topological Maps</a> · <a href="https://github.com/AIGeeksGroup/PlatonicNav">代码</a><p>本文将柏拉图表示假设扩展至具身导航领域，把纯视觉对象导航、跨模态对象导航和视觉语言导航统一为同一对象中心语义流形的三种接口，提出了免训练的PlatonicNav框架。该框架通过构建柏拉图拓扑图并融合几何与语义节点距离，在仿真基准和实体机器人上验证了其无需显式跨模态训练即可跨任务、跨模态与跨实体泛化的能力。<br>
◆提出免训练框架PlatonicNav，构建柏拉图拓扑图，融合自监督视觉编码器中的几何与语义节点距离。<br>
◆利用盲匹配机制实现语言目标对齐，无需任何配对的视觉-语言数据或显式跨模态监督。<br>
◆验证了独立训练的视觉与语言编码器共享通用语义结构，揭示了纯视觉建图即可实现语言对齐的潜力。</p></td></tr>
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
</tbody>
</table>

<p><strong>空间智能</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.44838">DASH: A Dual-Path Harness for Zero-Shot 3D Grounding with Small VLMs</a><p>论文针对小规模视觉语言模型在零样本3D视觉定位中性能落后于大模型或闭源模型的问题，提出DASH双路径评估与选择框架。它用同一个冻结VLM分别运行图像定位路径和3D候选比较路径，当两路结果不一致时再通过假设裁决让同一VLM对照场景图像比较原始决策假设，从而融合两类方法互补的错误模式。<br>
◆ 方法要点：双路径并行运行，图像路径覆盖任意可见目标，候选路径进行显式3D比较，二者共享冻结VLM，无需任务训练。<br>
◆ 方法要点：假设裁决机制在两路结果分歧时调用同一冻结VLM对照场景图像比较原始决策假设，实现轻量级结果选择。<br>
◆ 实验亮点：使用Qwen3.5-4B时在ScanRefer上超越MCM-VG（230B推理器）、在Nr3D上超越Z3D（235B）。<br>
◆ 实验亮点：相同Qwen3-VL-2B/4B/8B骨干下，ScanRefer Acc@0.25较Z3D和OTG提升4.5至8.8个点。<br>
◆ 实验亮点：扩展至Qwen3.5-27B时在ScanRefer达69.5%、Nr3D达70.3%，Nr3D为所有对比系统中最佳，ScanRefer与GPT-5.6、Gemini 3.8 Flash系统持平。<br>
◆ 效率亮点：直接路径与假设裁决仅增加不到12%的实例定位token开销，Qwen3-VL-8B下比Z3D仅多4%token。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2611.06040">USI-Brain: Enhancing Underwater Spatial Intelligence via Spatial Data-Driven Vision-Language Modeling</a> · <a href="https://github.com/SKY-Zhu-91/USI-Brain">代码</a><p>论文针对水下散射、色偏与低能见度导致物体边界和几何线索模糊、现有水下资源对视觉语言模型监督碎片化的问题，提出空间数据引擎与USI-Brain模型。<br>
◆ 构建空间数据引擎，通过图像增强、二维与几何辅助问答生成及专家过滤，连接视觉外观与物体级几何，产出覆盖五类能力组的427万条问答对。<br>
◆ 提出水下先验引导校正器UPR，对视觉特征施加门控式修正，并与USI-Brain联合训练。<br>
◆ 发布USI-Bench基准，含6525条留出问答对和15项任务指标。<br>
◆ 在USI-Bench上，USI-Brain与USI-Brain+UPR较Qwen3-VL-8B-Instruct平均分别提升5.76和7.63分（百分制有符号差值）；消融显示几何辅助监督使深度与排序分别提升4.8和6.1分，UPR在同训练数据下使场景描述提升18.0分。<br>
◆ 在NautData、UWBench和MarineEval上，USI-Brain在32项指标中28项取得最佳或并列最佳，且评估均使用原始图像。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2606.06891">Stream3D-VLM: Online 3D Spatial Understanding with Incremental Geometry Priors</a> · <a href="https://stream3d-vlm.github.io/">代码</a><p>本文针对现有3D大模型需离线完整场景观测的问题，提出Stream3D-VLM在线3D视觉语言模型，可从流式视频实时理解空间。<br>
◆ 采用基于LLM下一词预测的自回归流式控制建模，学习何时响应。<br>
◆ 设计轻量视觉-空间特征集成模块VSFI，增量注入时间对齐几何先验。<br>
◆ 提出即插即用几何自适应体素压缩模块GAVC，压缩视觉token以缓解长上下文解码开销。<br>
◆ 构建可扩展数据生成管线，产出超100万在线时空3D问答对及覆盖29项任务的基准。<br>
◆ 实验表明在在线与离线3D空间理解、推理和定位任务上显著优于专有及开源模型。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2604.09201">CT-1: Vision-Language-Camera Models Transfer Spatial Reasoning Knowledge to Camera-Controllable Video Generation</a> · <a href="https://gulucaptain.github.io/Camera-Transformer-1/">代码</a><p>论文针对现有相机可控视频生成中文本提示控制不精确、依赖人工轨迹参数的问题，提出视觉-语言-相机模型CT-1，通过精确估计相机轨迹将空间推理知识迁移到视频生成中。<br>
◆ 方法上构建了基于视觉语言模块与扩散Transformer的CT-1模型，首次将空间推理能力引入相机轨迹估计。<br>
◆ 创新性地采用基于小波的频域正则化损失，有效学习复杂的相机轨迹分布。<br>
◆ 将估计轨迹集成到视频扩散模型中，实现符合用户意图的空间感知相机控制。<br>
◆ 设计了专门的数据整理流水线并构建CT-200K大规模数据集，包含超过4700万帧。<br>
◆ 实验表明该框架成功连接空间推理与视频合成，相机控制准确率较现有方法提升25.7%，生成视频忠实且高质量。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2601.22228">Lost in Space? VLMs Know Spatial Relations but Lose Them Across Views</a><p>论文研究视觉语言模型能否从图像对完成相对相机位姿估计这一多视角空间推理任务，并将任务转化为离散语言分类，构建基于真实RGB-D帧的VRRPI-Bench和分离单一运动自由度的VRRPI-Diag诊断基准。<br>
◆ 人类（0.91）和LoFTR等几何流水线（0.99）能可靠解题，但最佳VLM仅达0.66，多数接近随机水平。<br>
◆ 强VLM在单图基准上接近满分，但一旦推理需跨视角便接近随机，说明差距不在基础空间能力。<br>
◆ 模型在源-目标反转下不稳定（最佳一致性仅59.7%），在单自由度简化设置中仍弱，尤其光学轴运动如roll和深度平移（GPT-5在roll上仅0.46）。<br>
◆ 这些失败定位了具体缺失能力：跨视角对应、视角一致推理和投影相机运动理解，使RCPE成为改进VLM多视角空间推理的针对性诊断工具。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45317">$η_0$-RL Towards General Embodied Intelligence</a><p>论文针对具身智能体跨任务、环境与机器人泛化难的问题，提出通用机器人使用智能体η₀-RL，基于Qwen3.8-27B纯用仿真强化学习与可验证奖励训练，不依赖人类演示。<br>
◆ 将物理操作视为通用智能体的原生领域，通过感知、代码与工具解决，而非专用策略。<br>
◆ 设计透明灵活的机器人环境并适配通用代码框架，配合自动轨迹与环境审计，使RL闭环编排模型原生推理、编码与控制先验。<br>
◆ 纯仿真训练将多模拟器成功率从11.2%提升至79.3%。<br>
◆ 零样本泛化到扰动、代码框架、未见模拟器及物理机器人平台，包括未见双臂具身。<br>
◆ 涌现物理自调试能力，并提升基座模型的通用空间推理与编码能力。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45237">SolidGeoGen: Advancing Multimodal Solid-Geometry and Spatial Reasoning through Verifiable Symbolic Generation</a><p>论文针对立体几何多模态数据稀缺且生成质量不足的问题，提出符号化生成框架SolidGeoGen，为多模态大模型的立体几何与空间推理提供可验证的高质量监督数据。<br>
◆ 方法要点：SolidGeoGen以符号化方式生成多样化立体几何题目，同步产出对齐图形、形式化表示和可验证推理链，保证数据内部一致，兼顾训练与评测需求。<br>
◆ 数据构建：基于该框架构建S²Bench基准，覆盖十类立体几何与空间推理任务、共2000题，并构建含10000例的S²Train训练语料。<br>
◆ 训练框架：提出VISTA，融合视觉结构信息与符号推理轨迹辅助训练。<br>
◆ 评测结果：S²Bench难度高，所有开源MLLM平均准确率低于30%，最强闭源模型仅达67.2%；VISTA在9B与27B规模上均显著提升S²Bench准确率。<br>
◆ 泛化验证：VISTA在多模态数学推理与空间智能等外部基准上取得一致增益，表明符号生成可为复杂多模态推理提供可扩展、可靠的监督。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45206">Benchmarking Zero-Shot RGB-Thermal Visual Grounding with Multimodal Large Language Models</a><p>本文针对多模态大模型在RGB-T视觉定位中的零样本能力缺乏系统评估的问题，构建了RGBT-ZeroShot-Bench基准，对76个视觉语言模型在三个数据集上进行大规模评测。<br>
◆ 评测涵盖通用MLLM与专用定位模型，在RefFLIR、RefM3FD和RefMFAD上分别测试RGB单模态、热红外单模态及RGB-T联合输入，且不做任何微调。<br>
◆ 采用统一评估协议，在验证集和测试集上报告Acc@0.5与Acc@0.7，并补充单GPU下RGB推理效率测量以保证公平可复现。<br>
◆ 结果显示部分模型零样本定位表现较强，但许多模型在挑战性场景下性能显著下降。<br>
◆ 热红外信息带来的增益因模型和数据集而异，暴露出跨模态迁移与融合方面的局限。<br>
◆ 研究为无监督RGB-T定位、更具挑战性的数据集构建及基于MLLM的算法设计提供了实证指导。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44750">Help or Hinder? View Preselection in VLM-Based Zero-Shot 3D Grounding</a><p>本文研究零样本3D视觉定位中查询相关视图预筛选对定位精度的影响是否取决于所用VLM，并提出Observe-Then-Ground（OTG）方法与受控评估协议。<br>
◆ OTG让VLM单次调用同时选图并做2D定位，后续分割、RGB-D提升与3D实例分配采用固定流程，仅改变输入给VLM的视图集合。<br>
◆ 在相同嵌套CLIP排序的Top-3/6/12/24输入下，密集Qwen3-VL检查点超过其最佳紧凑配置后精度随视图数增加而下降，而GPT-5.6与Gemini提升至Top-12并在Top-24基本稳定。<br>
◆ 从Top-6到Top-24，GPT和Gemini的净提升来自找回此前不可见目标，而所有密集Qwen检查点在已可见目标上的平均最终3D精度反而下降。<br>
◆ 对Qwen 4B、8B、32B，该退化主要源于2D框定位不准而非未选中含目标图像，且所选图像位于输入序列前三位置时定位更可靠，相关性排序可缓解退化。<br>
◆ 结论支持为较小VLM提供紧凑且按相关性排序的输入，并表明视图预筛选对定位精度的影响取决于所用VLM。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.38163">Litchi: A Multiscale Agentic Simulator for Physical AI</a><p>该论文针对物理AI仿真器在跨尺度任务中难以兼顾开放环境与精细物理交互的问题，提出第四代“智能体仿真器”范式及多尺度仿真平台Litchi，由编码智能体自动构建世界、添加物理、校准测量并开发策略。<br>
◆ 提出按机器人交互尺度与决策频率双轴设计的Litchi架构，松散对应System 2/1/0层级：Pangea面向室内外长时程空间推理与导航，Agora面向商场等移动操作，Forge面向工具使用与复杂材料工作单元。<br>
◆ 构建任务导向引擎LitchiCore（基于Warp），由人类专家提供智能体缺失的物理感知，编码智能体将其转化为可复用求解器组件，全过程记录以供人工与硬件核验。<br>
◆ 所有组件在决策层通过人工验证，真机测试这一更严格的控制层标准已覆盖首批任务。<br>
◆ 在75项以上任务中，需要新求解器的比例从68%降至24%，仿真训练的策略在留出真机试验中分别取得30/30、19/20和8/10的成功率。<br>
◆ 论文主张智能体仿真器将随人类交互持续进化，以远低于当前真机成本的方式闭合Real2Sim2Real循环。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2606.15476">FARM: Find Anything using Relational Spatial Memory</a><p>FARM针对物体密集环境中机器人按需查找特定物体实例的问题，提出一种基于关系空间记忆的实时检索方法，以支持语义、外观和空间谓词的联合查询。<br>
◆ 方法核心是实时构建开放词汇的对象级记忆，以5-10 Hz频率记录几何信息、视觉语言描述符和视角证据。<br>
◆ 查询时利用视觉语言模型解析查询并打分视觉证据，同时通过对象符号和关系谓词显式地支撑空间约束，比端到端帧历史或场景图推理更准确稳健。<br>
◆ 在涵盖67个室内外场景、面积15至15000平方米的44k语言查询实验中，Recall@5和Recall@10分别比先前方法提升164%和224%。<br>
◆ 最终VLM重排阶段将Accuracy@1提升35%，且系统可实时运行。<br>
◆ 在四足机器人上使用机载传感器与计算完成了闭环部署验证。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2606.11719">Ouroboros-Spatial: Closing the Data-Model Loop for Spatial Reasoning</a><p>论文针对多模态大模型空间推理训练中静态数据集效率低、样本难度与模型能力不匹配的问题，提出Ouroboros-Spatial自进化训练框架，让模型同时充当出题者与解题者形成数据-模型闭环。<br>
◆ 框架采用双角色设计：冻结的出题者根据3D场景元数据和原始视频帧生成空间问答对及可执行标注代码，可学习的解题者在接受的样本上微调。<br>
◆ 利用解题者对每个样本的预测置信度作为难度信号反馈给出题者，引导下一轮生成更匹配模型当前能力的问题，实现训练分布与模型能力协同进化。<br>
◆ 闭环机制减少冗余简单样本，并过滤模糊或无信息量的低价值样本，显著提升数据效率。<br>
◆ 在六个空间推理基准上大幅提升Qwen3-VL-4B和Qwen3-VL-8B，所用训练样本比近期大规模精选数据集少一个数量级。<br>
◆ 在VSI-Bench上4B和8B模型分别获得9.9和6.8个绝对点提升，均超越众多强开源与闭源基线。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2605.06758">R$^3$L: Reasoning 3D Layouts from Relative Spatial Relations</a> · <a href="https://github.com/Neal2020GitHub/R3L">代码</a><p>论文针对多模态大模型推断相对空间关系不可靠、多跳推理中参考系变换误差累积导致语义与度量漂移的问题，提出R³L通用框架以提升3D布局生成中相对空间推理的可靠性与一致性。<br>
◆ 提出不变空间分解，打破耦合的关系链，减少多跳推理中的误差累积。<br>
◆ 设计一致空间想象机制，通过“想象—修正”循环促进推理的自一致性。<br>
◆ 引入支持性空间优化，利用全局到局部坐标重参数化简化姿态优化。<br>
◆ 在多种场景类型和指令下实验，R³L生成的布局在物理可行性和语义一致性上均优于现有方法。<br>
◆ 分析表明，解决参考系引起的不一致对于可靠的多跳相对空间推理至关重要。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2604.26261">Multiple Consistent 2D-3D Mappings for Robust Zero-Shot 3D Visual Grounding</a><p>本论文针对零样本3D视觉定位中开放词汇3D提案质量差和多视角推理空间冗余的问题，提出一致性驱动的MCM-VG框架，建立多重一致的2D-3D映射。<br>
◆ 方法核心是双向修正流程：2D基础模型提供语义与几何调整，3D结构约束视觉推理，而非被动依赖有缺陷的3D提案。<br>
◆ 语义对齐模块用于解决类别不匹配问题。<br>
◆ 实例修正模块通过VLM引导的反投影重建不准确的几何结构。<br>
◆ 视角蒸馏模块通过配对最优RGB帧与局部鸟瞰图消除冗余视角。<br>
◆ 在ScanRefer和Nr3D基准上验证有效性，ScanRefer上Acc@0.25达62.0%、Acc@0.5达53.6%，分别比基线SeqVLM提升6.4%和4.0%。</p></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43639">PointmapVLA: Scaling Robot Learning with Robot-Centric Pointmaps</a> · <a href="https://godnpeter.github.io/PointmapVLA-projectpage/">代码</a><p>PointmapVLA针对现有视觉语言动作模型因图像观测缺乏直接度量三维几何信息而难以精确操作的问题，提出首个以机器人中心点图进行大规模预训练的VLA模型，实现三维空间理解与机器人控制的联合学习。<br>
◆ 方法上，模型以机器人中心点图作为空间表征输入，弥补预训练VLM骨干缺乏点图理解先验的不足。<br>
◆ 预训练策略上，联合使用点图增强的机器人演示数据与三维空间视觉问答任务，在动作预测之外同时监督三维定位、度量定位与空间关系推理。<br>
◆ 数据构建上，建立了包含21.03万条机器人演示和1070万条三维空间VQA样本的点图配对语料库。<br>
◆ 仿真实验中，LIBERO达99.0%、LIBERO-Plus达92.4%、RoboCasa达78.2%，在LIBERO-Plus和RoboCasa上超越近期最先进的VLA与WAM方法。<br>
◆ 真实机器人操作中，在全部任务上优于所有对比基线，包括未见过的目标高度、光照和相机视角条件。</p></td></tr>
</tbody>
</table>

</details>

<h2 id="slam">SLAM</h2>

[查看全部 245 篇 →](./docs/topics/slam.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2611.22385">DGV-DLIVO: Degeneracy-Guided Visual Fusion for Direct LiDAR-Inertial-Visual Odometry in Degenerate Tunnel Environments</a> · <a href="https://github.com/0RayZhang0/DGV-DLIVO">代码</a><p>本文针对水电站泄洪隧洞等长距离地下设施中重复几何结构导致LiDAR沿隧道轴向约束不足、弱纹理与光照变化加剧视觉退化的问题，提出DGV-DLIVO——一种退化引导的视觉融合直接LiDAR-惯性-视觉里程计方法。<br>
◆ 创新性地将LiDAR退化方向作为主动引导信号，而非将视觉视为通用互补传感器，用于确定有效视觉区域并建立LiDAR锚定的视觉关联。<br>
◆ 提出子空间选择性融合策略，仅将视觉约束引入缺失的运动子空间，同时自适应抑制同方向上不可靠的LiDAR信息并保留可靠几何约束。<br>
◆ 在真实水电站隧洞实验中，主流LIO、LIVO和VIO方法出现停滞、振荡、严重欠行、曲线漂移或发散，而本方法在车载和手持采集下均保持连续且方向一致的隧道轴向运动估计。<br>
◆ 在40米隧道序列上达到91.4%的行进比率，显著提升了纵向运动恢复能力和轨迹稳定性，验证了退化引导自适应融合在严重退化地下环境中机器人巡检的有效性。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44508">Gravity-Anchored Tilt Correction: A Plug-in Layer that Suppresses Height Drift in LiDAR-Inertial Odometry</a><p>本文针对LiDAR惯性里程计在道路上高程漂移严重的问题，提出一种外挂于未修改里程计输出的重力锚定倾斜校正层，通过恢复估计器外部缺失的重力参考来抑制轨迹缓慢倾斜。<br>
◆ 该方法利用加速度计和里程计自身速度在十秒窗口内测量重力方向，并在每次扫描时按小比例将轨迹拉回重力方向，从而消除恒定校正无法处理的残余倾斜。<br>
◆ 加速度计零偏与起始垂直方向误差被在线估计，且借助车辆转弯使二者与里程计倾斜可区分，低噪声陀螺仪可进一步降低校正滞后。<br>
◆ 在四个公开数据集四类惯性传感器的37段行驶（161公里）上，该方法将FAST-LIO2从头累积的高程误差从81.4米降至1.36米，全轨迹对齐后残余误差从11.1米降至0.56米，且不影响水平精度。<br>
◆ 相同参数下，该方法还将LIO-SAM、KISS-ICP和GenZ-ICP的累积高程误差分别降低22倍、45倍和69倍。</p></td></tr>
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
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2611.22385">DGV-DLIVO: Degeneracy-Guided Visual Fusion for Direct LiDAR-Inertial-Visual Odometry in Degenerate Tunnel Environments</a> · <a href="https://github.com/0RayZhang0/DGV-DLIVO">代码</a><details><summary>摘要</summary>本文针对水电站泄洪隧洞等长距离地下设施中重复几何结构导致LiDAR沿隧道轴向约束不足、弱纹理与光照变化加剧视觉退化的问题，提出DGV-DLIVO——一种退化引导的视觉融合直接LiDAR-惯性-视觉里程计方法。<br>
◆ 创新性地将LiDAR退化方向作为主动引导信号，而非将视觉视为通用互补传感器，用于确定有效视觉区域并建立LiDAR锚定的视觉关联。<br>
◆ 提出子空间选择性融合策略，仅将视觉约束引入缺失的运动子空间，同时自适应抑制同方向上不可靠的LiDAR信息并保留可靠几何约束。<br>
◆ 在真实水电站隧洞实验中，主流LIO、LIVO和VIO方法出现停滞、振荡、严重欠行、曲线漂移或发散，而本方法在车载和手持采集下均保持连续且方向一致的隧道轴向运动估计。<br>
◆ 在40米隧道序列上达到91.4%的行进比率，显著提升了纵向运动恢复能力和轨迹稳定性，验证了退化引导自适应融合在严重退化地下环境中机器人巡检的有效性。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44508">Gravity-Anchored Tilt Correction: A Plug-in Layer that Suppresses Height Drift in LiDAR-Inertial Odometry</a><details><summary>摘要</summary>本文针对LiDAR惯性里程计在道路上高程漂移严重的问题，提出一种外挂于未修改里程计输出的重力锚定倾斜校正层，通过恢复估计器外部缺失的重力参考来抑制轨迹缓慢倾斜。<br>
◆ 该方法利用加速度计和里程计自身速度在十秒窗口内测量重力方向，并在每次扫描时按小比例将轨迹拉回重力方向，从而消除恒定校正无法处理的残余倾斜。<br>
◆ 加速度计零偏与起始垂直方向误差被在线估计，且借助车辆转弯使二者与里程计倾斜可区分，低噪声陀螺仪可进一步降低校正滞后。<br>
◆ 在四个公开数据集四类惯性传感器的37段行驶（161公里）上，该方法将FAST-LIO2从头累积的高程误差从81.4米降至1.36米，全轨迹对齐后残余误差从11.1米降至0.56米，且不影响水平精度。<br>
◆ 相同参数下，该方法还将LIO-SAM、KISS-ICP和GenZ-ICP的累积高程误差分别降低22倍、45倍和69倍。</details></td></tr>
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
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="几何退化与可观测性">几何退化与可观测性</h2>

[查看全部 662 篇 →](./docs/topics/几何退化与可观测性.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46525">OmniNWM-fast: Real-Time Interactive 4D World Modeling for Autonomous Driving</a><p>本文针对驾驶世界模型沿单一自车轨迹生成视频、场景演化与观测视角耦合的问题，提出实时交互式4D驾驶世界模型OmniNWM-fast，统一动作控制的因果生成、在线4D场景重建与轻量3D传感器预测。<br>
◆ 基于OmniNWM的联合多模态潜在空间与规范Plücker射线图，将50步双向生成器蒸馏为带滚动KV缓存的少步因果模型，并用分阶段蒸馏抑制长时域多模态漂移。<br>
◆ 提出几何保护的Fréchet距离校准，结合冻结ConvNeXt特征与非对称梯度投影，在锐化RGB图像的同时保持度量深度与语义对齐。<br>
◆ 每帧解码即更新四层4D高斯场景且无需逐场景优化，将场景时间与观测位姿解耦，支持连续离轨导航与冻结时间检视，并用单次细化器实时填补遮挡区域。<br>
◆ 联合传感器头共享编码器并利用自车运动对齐的历史，预测3D语义占据与LiDAR回波。<br>
◆ 在nuScenes上无地图条件下以4步达19.2 FPS、2步达31.5 FPS流式生成RGB，长时域rollout的FVD较HD地图条件化的OmniDreams降低70.3%，前视锥占据IoU为其1.78倍、前向LiDAR距离召回为其2倍，单GPU细化视图29 Hz、联合传感器输出90.6 Hz，并可零样本迁移到未见nuPlan相机配置。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46247">PASAR-3D: Skeleton-Guided Part-Level Reconstruction of Road Furniture from a Single Image</a><p>本文针对城市道路设施单视图重建中深度歧义与部件几何不稳定的问题，提出基于骨架引导的部件级重建方法PASAR-3D。<br>
◆ 利用刚性支撑结构约束各附件在杆臂骨架上的安装位置，实现骨架引导的部件级建模。<br>
◆ 设计几何求解器，联合考虑投影一致性、与支撑面的接触以及相邻附件间隙，估计初始位姿。<br>
◆ 引入大语言模型智能体，对比渲染视图与输入图像并检查相邻附件安装关系，识别局部缺陷并指导位姿修正。<br>
◆ 建立连接单张街景图像、2D掩码与实测LiDAR数据的基准，以参考点云最大轴向跨度的2%作为距离容差评估几何与安装位置。<br>
◆ 实验取得55.67%的平均部件F值，较直接放置相同初始部件提升21.14个百分点。</p></td></tr>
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
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44652">GeoAct: Queryable Geometric Representations for Autonomous Driving</a><p>GeoAct针对自动驾驶栈需要推理时度量级几何且下游模块无需重跑重建即可读取的问题，提出一种校准感知编码器，将多相机图像历史转为共享几何记忆。<br>
◆ 该几何记忆支持两种读取：DPT式稠密头预测逐像素度量深度与点图，点查询则回答某像素某时刻所见表面在请求时刻的位置。<br>
◆ 编码器约1亿参数，仅用投影LiDAR与单目伪标签训练，无需蒸馏大型3D模型。<br>
◆ 在NAVSIM/OpenScene测试集上，无测试时尺度对齐即达0.1093 AbsRel，精度超过带逐场景oracle尺度的GeoX。<br>
◆ 冻结编码器下接适配器与DrivoR规划器取得91.78 PDMS，高于同预算下的冻结GeoX记忆（90.83）。<br>
◆ 受控续训实验揭示权衡：去掉稠密监督可改善观测运动预测但损害当前帧几何，且在冻结迁移协议下两种变体无可检测的规划差异。</p></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43317">Scene-SSM: A World-Anchored State Space Memory for Streaming LiDAR Semantic Segmentation</a><p>Scene-SSM针对LiDAR语义分割中单帧独立标注导致远处和遮挡区域点稀少的问题，提出一种将冻结的单帧分割网络转化为流式分割的轻量记忆模块。<br>
◆ 方法核心是维护一个锚定在世界坐标系、包含五个分辨率的稀疏状态令牌网格。<br>
◆ 每帧点先通过局部注意力从周围存储单元读取信息，经零初始化残差加到骨干特征上，再以门控线性递归写入记忆。<br>
◆ 由于先读后写且残差初始为零，空记忆时网络等价于原骨干，增益可完全归因于记忆。<br>
◆ 仅需0.21M可训练参数和每帧6.9ms额外延迟，即可将冻结PTv3在SemanticKITTI验证集从67.35提升至70.83 mIoU。<br>
◆ 在40米以外区域提升12.47 mIoU，14种设计变体的对照实验表明增益主要来自同一位置随时间的证据积累，且感知存储状态的更新门是关键。</p></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2612.42481">Automated virtual forest reconstruction from terrestrial lidar for radiative transfer simulation and synthetic data generation</a><p>本文针对地面激光雷达（TLS）点云重建虚拟森林劳动密集的问题，提出了一套基于开源工具的近自动化网格化虚拟森林重建流程，并结合三维辐射传输模拟进行验证与合成数据生成。<br>
◆ 方法上耦合RayExtract（地形提取、单木分割与定量结构模型拟合）与LeafGen（叶片网格生成），从TLS点云重建显式网格虚拟森林。<br>
◆ 在智利巴塔哥尼亚国家公园重建了6个70×70米落叶阔叶林样地，并开展Helios++的TLS模拟与Eradiate的Sentinel-2 TOA BRF模拟两项实验。<br>
◆ 自动单木分割显著降低了重建工作量，对垂直木面积密度和叶面积密度剖面的相对平均绝对差异分别为10.1%和11.8%，Sentinel-2各波段TOA BRF平均差异小于1%。<br>
◆ 模拟TLS扫描与实测数据视觉吻合良好，Sentinel-2模拟捕捉了光谱与样地间变异，但部分波段差异可达约30%，揭示重建与辐射传输模拟仍存在不确定性。<br>
◆ 该开放可脚本化框架支持生成具有已知真值的高分辨率合成点云与光学影像，为跨传感器、跨尺度的物理驱动森林遥感反演提供了可扩展基础。</p></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2612.07278">SwiftCrafter: Convergence-Aware Token Routing for Efficient LiDAR-Guided Driving Scene Reconstruction</a><p>论文针对现有扩散式驾驶场景重建中均匀去噪导致计算浪费的问题，提出收敛感知的token路由框架SwiftCrafter，实现高效LiDAR引导重建。<br>
◆ 发现视觉token在流匹配轨迹上收敛高度不均，简单区域快速收敛而退化严重区域需持续精修，据此设计轻量路由器动态识别暂时收敛token使其跳过昂贵的DiT推理，需要时再激活，减少冗余计算。<br>
◆ 提出模态解耦注意力MDA，将像素对齐的LiDAR先验注入伪影潜变量而不破坏几何特征，保持几何一致性。<br>
◆ 结合KV-cache避免重复计算LiDAR特征，高效合成高质量新视角以提供额外重建监督。<br>
◆ 在驾驶数据集上的实验表明，SwiftCrafter显著降低延迟和内存占用，同时保持或提升几何保真度。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.42345">RPDrive: Rich Multi-Teacher Distillation for Plain Driving VLMs</a><p>RPDrive针对驾驶视觉语言模型缺乏度量几何与运动基础、现有蒸馏方法引入教师误差且从预测而非观测中学习运动的问题，提出将几何、语义和场景流蒸馏进现有视觉token的多教师蒸馏方法。<br>
◆ 方法核心是不增加推理时的额外参数或计算开销，直接将三类教师知识蒸馏到VLM已有的视觉token中。<br>
◆ 利用LiDAR对几何教师进行离线深度修正，并通过特征重拟合将修正传递到蒸馏目标中，使模型深度估计比原始教师更准确。<br>
◆ 流教师提供帧间直接观测到的运动信息，而非依赖预测，并以提示像素处的问答形式训练模型用语言统一表达深度、语义和运动。<br>
◆ 实验显示其在空间问答上超越更大模型，开环碰撞率在所有对比方法中最低，且通用视觉问答能力未受超出常规语言微调的损失。<br>
◆ 结果表明更丰富的物理监督能在标准VLM框架内有效提升驾驶能力。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41852">DIVE-Mapping: Metric-Divergence-Guided Large-Scale Multi-Session LiDAR Mapping</a><p>论文针对多会话激光雷达建图中位姿图优化无法消除点云错位、全局BA扩展性差且局部BA难以控制子问题与全局融合的问题，提出度量散度引导的DIVE-Mapping框架。<br>
◆ 创新性地直接基于配准点云计算度量散度及其位姿信息矩阵，提供可物理解释的几何准则，同时刻画对齐证据强度与方向可观测性，适配异构激光雷达与不同优化阶段。<br>
◆ 从粗对齐轨迹中提取并验证连续重叠区域，利用BA前信息将大区域拆分为尺寸可控、强耦合的子问题以执行局部空间BA。<br>
◆ 利用BA后信息为全局PGO因子加权，将局部精化跨会话传播，且无需针对数据集调参。<br>
◆ 在涵盖五种激光雷达的公开与自采数据集上以单一参数集运行，轨迹精度、地图质量和全局重定位均优于多会话SLAM、地图合并与BA基线。<br>
◆ 平均绝对轨迹误差降低51.5%，相比分层BA运行速度最高提升6.0倍，峰值内存最多减少59.7%。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41717">Reliability-Aware Temporal Multimodal Fusion of LiDAR and 4D Radar for Adverse-Weather 3D Object Detection</a> · <a href="https://github.com/Odyssey1217/TMF">代码</a><p>本文针对恶劣天气下LiDAR前景点丢失与4D雷达低分辨率导致单帧观测不完整的问题，提出首个面向LiDAR-4D雷达三维目标检测的多帧时序融合框架TMF。<br>
◆ 提出时序雷达去噪块TRD，通过可靠性感知的时序重加权在聚合时抑制杂波，防止时序噪声跨帧累积。<br>
◆ 提出雷达引导时序补偿块RGTC，以稀疏性引导的跨模态检索，在4D雷达指示缺失观测处查询历史LiDAR特征。<br>
◆ 提出退化感知门控先验融合块DGPF，将检索到的历史特征与当前帧进行门控融合，聚焦关键信息。<br>
◆ 在K-Radar数据集上验证有效性，恶劣天气下相较原始L4DR平均AP_3D提升6.49%。<br>
◆ 揭示朴素时序融合因噪声累积与历史观测不可靠而收益甚微甚至劣于单帧基线，凸显可靠性建模的必要性。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41628">Khronos-2: Lifelong Spatio-Temporal Metric-Semantic SLAM with Bounded Memory</a><p>Khronos-2针对动态环境中长期时空度量语义SLAM地图随运行时间无限增长的问题，提出将地图规模约束于场景空间范围而非运行时长的方法。<br>
◆ 提出从形变图中近似边缘化机器人位姿的方法，并在纯平移图模型下证明该边缘化为精确且具有闭式解。<br>
◆ 证明控制点之间的耦合随时间间隔呈指数衰减，因此无需构造稠密边缘化矩阵即可构建图结构。<br>
◆ 开发终身建图模块，可在归档地图中配准重访、无需机器人轨迹即可就地校正漂移，并在保留变化证据的同时融合冗余几何。<br>
◆ 在仿真及轮式、足式、手持平台的RGB-D与激光雷达室内外实验中，Khronos-2在几乎所有指标上匹配或超过Khronos。<br>
◆ 在近一小时重访场景下，地图大小减少84.9%，且精度与未融合地图相当。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.32502">Caladan: Multimodal 3D World Generation</a><p>Caladan旨在解决现有3D世界生成方法依赖逆渲染恢复外观、仅在传感器空间生成观测或解耦几何生成与传感器渲染的局限，提出一种统一3D生成与原生传感器渲染的多模态3D世界生成器。<br>
◆ 采用无潜变量的流匹配方法生成由几何与传感器属性组成的粗场景表示，并通过单次前馈提升为3D高斯。<br>
◆ 在全部传感器域的并集上进行对抗训练，使表示支持逼真的相机与LiDAR渲染，并具备视角相关强度与射线丢失建模能力。<br>
◆ 可对无界室内外环境进行多数据模态的可控生成，联合生成场景结构与传感器外观。<br>
◆ 在真实室内外数据集上，图像与LiDAR指标均优于条件场景生成器和专用LiDAR生成器，真实感匹配多相机视频模型且几何一致性更高。<br>
◆ 场景生成速度最高提升一个数量级。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2608.19522">LF-GICP: Parameter-Free Degeneracy-Aware LiDAR Odometry via a Voxel-Normal Localizability Field</a><p>本文针对激光雷达里程计在隧道、走廊等几何退化环境中沿不可观测轴无界漂移、现有退化处理需按环境调参的问题，提出一种无需调参的退化感知方法。<br>
◆ 指出现有体素化GICP中协方差正则化会人为掩盖平移退化，使GN Hessian无法反映真实可观测性。<br>
◆ 提出无正则化的体素法向可定位性场，并用两个统计量刻画退化：归一化比例f0检测方向各向异性，绝对单体素质量λ0区分信息缺失（隧道）与信息稀释（稠密开阔场景）。<br>
◆ 用时间中值门控融合两个统计量，触发Fisher信息对应加权，实现自适应退化处理。<br>
◆ 仅在两条短序列上按固定规则标定一次后冻结参数，在相同评测协议下取得最低KITTI相对平移误差0.865%，并在GEODE隧道、MulRan和HeLiPR均值上优于重跑的基线方法，且无需重新调参即可泛化到四种传感器类型。<br>
◆ 实证表明直线均匀隧道沿轴向对纯激光雷达配准仍本质不可观测。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2604.05668">A BEV-Fusion Based Framework for Sequential Multi-Modal Beam Prediction in mmWave Systems</a><p>本文针对毫米波系统中波束训练开销大的问题，提出了一种基于BEV融合的框架，将相机、激光雷达、雷达和GPS统一到共享鸟瞰图表示中进行序贯多模态波束预测。<br>
◆ 创新性地在BEV空间而非全局池化的一维特征上进行融合，保留了跨模态的几何结构与视觉语义密度。<br>
◆ 采用基于交叉注意力的学习式相机到BEV模块，无需精确相机标定即可生成BEV对齐的视觉特征。<br>
◆ 使用时序Transformer聚合五步序贯观测，实现运动感知的波束预测。<br>
◆ 在DeepSense 6G基准的场景32、33和34上取得约87%的距离准确率，优于TransFuser基线。<br>
◆ 结果表明BEV空间融合为感知辅助波束预测提供了一种有效的空间抽象方式。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46525">OmniNWM-fast: Real-Time Interactive 4D World Modeling for Autonomous Driving</a><details><summary>摘要</summary>本文针对驾驶世界模型沿单一自车轨迹生成视频、场景演化与观测视角耦合的问题，提出实时交互式4D驾驶世界模型OmniNWM-fast，统一动作控制的因果生成、在线4D场景重建与轻量3D传感器预测。<br>
◆ 基于OmniNWM的联合多模态潜在空间与规范Plücker射线图，将50步双向生成器蒸馏为带滚动KV缓存的少步因果模型，并用分阶段蒸馏抑制长时域多模态漂移。<br>
◆ 提出几何保护的Fréchet距离校准，结合冻结ConvNeXt特征与非对称梯度投影，在锐化RGB图像的同时保持度量深度与语义对齐。<br>
◆ 每帧解码即更新四层4D高斯场景且无需逐场景优化，将场景时间与观测位姿解耦，支持连续离轨导航与冻结时间检视，并用单次细化器实时填补遮挡区域。<br>
◆ 联合传感器头共享编码器并利用自车运动对齐的历史，预测3D语义占据与LiDAR回波。<br>
◆ 在nuScenes上无地图条件下以4步达19.2 FPS、2步达31.5 FPS流式生成RGB，长时域rollout的FVD较HD地图条件化的OmniDreams降低70.3%，前视锥占据IoU为其1.78倍、前向LiDAR距离召回为其2倍，单GPU细化视图29 Hz、联合传感器输出90.6 Hz，并可零样本迁移到未见nuPlan相机配置。</details></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46247">PASAR-3D: Skeleton-Guided Part-Level Reconstruction of Road Furniture from a Single Image</a><details><summary>摘要</summary>本文针对城市道路设施单视图重建中深度歧义与部件几何不稳定的问题，提出基于骨架引导的部件级重建方法PASAR-3D。<br>
◆ 利用刚性支撑结构约束各附件在杆臂骨架上的安装位置，实现骨架引导的部件级建模。<br>
◆ 设计几何求解器，联合考虑投影一致性、与支撑面的接触以及相邻附件间隙，估计初始位姿。<br>
◆ 引入大语言模型智能体，对比渲染视图与输入图像并检查相邻附件安装关系，识别局部缺陷并指导位姿修正。<br>
◆ 建立连接单张街景图像、2D掩码与实测LiDAR数据的基准，以参考点云最大轴向跨度的2%作为距离容差评估几何与安装位置。<br>
◆ 实验取得55.67%的平均部件F值，较直接放置相同初始部件提升21.14个百分点。</details></td></tr>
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
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44652">GeoAct: Queryable Geometric Representations for Autonomous Driving</a><details><summary>摘要</summary>GeoAct针对自动驾驶栈需要推理时度量级几何且下游模块无需重跑重建即可读取的问题，提出一种校准感知编码器，将多相机图像历史转为共享几何记忆。<br>
◆ 该几何记忆支持两种读取：DPT式稠密头预测逐像素度量深度与点图，点查询则回答某像素某时刻所见表面在请求时刻的位置。<br>
◆ 编码器约1亿参数，仅用投影LiDAR与单目伪标签训练，无需蒸馏大型3D模型。<br>
◆ 在NAVSIM/OpenScene测试集上，无测试时尺度对齐即达0.1093 AbsRel，精度超过带逐场景oracle尺度的GeoX。<br>
◆ 冻结编码器下接适配器与DrivoR规划器取得91.78 PDMS，高于同预算下的冻结GeoX记忆（90.83）。<br>
◆ 受控续训实验揭示权衡：去掉稠密监督可改善观测运动预测但损害当前帧几何，且在冻结迁移协议下两种变体无可检测的规划差异。</details></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43317">Scene-SSM: A World-Anchored State Space Memory for Streaming LiDAR Semantic Segmentation</a><details><summary>摘要</summary>Scene-SSM针对LiDAR语义分割中单帧独立标注导致远处和遮挡区域点稀少的问题，提出一种将冻结的单帧分割网络转化为流式分割的轻量记忆模块。<br>
◆ 方法核心是维护一个锚定在世界坐标系、包含五个分辨率的稀疏状态令牌网格。<br>
◆ 每帧点先通过局部注意力从周围存储单元读取信息，经零初始化残差加到骨干特征上，再以门控线性递归写入记忆。<br>
◆ 由于先读后写且残差初始为零，空记忆时网络等价于原骨干，增益可完全归因于记忆。<br>
◆ 仅需0.21M可训练参数和每帧6.9ms额外延迟，即可将冻结PTv3在SemanticKITTI验证集从67.35提升至70.83 mIoU。<br>
◆ 在40米以外区域提升12.47 mIoU，14种设计变体的对照实验表明增益主要来自同一位置随时间的证据积累，且感知存储状态的更新门是关键。</details></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2612.42481">Automated virtual forest reconstruction from terrestrial lidar for radiative transfer simulation and synthetic data generation</a><details><summary>摘要</summary>本文针对地面激光雷达（TLS）点云重建虚拟森林劳动密集的问题，提出了一套基于开源工具的近自动化网格化虚拟森林重建流程，并结合三维辐射传输模拟进行验证与合成数据生成。<br>
◆ 方法上耦合RayExtract（地形提取、单木分割与定量结构模型拟合）与LeafGen（叶片网格生成），从TLS点云重建显式网格虚拟森林。<br>
◆ 在智利巴塔哥尼亚国家公园重建了6个70×70米落叶阔叶林样地，并开展Helios++的TLS模拟与Eradiate的Sentinel-2 TOA BRF模拟两项实验。<br>
◆ 自动单木分割显著降低了重建工作量，对垂直木面积密度和叶面积密度剖面的相对平均绝对差异分别为10.1%和11.8%，Sentinel-2各波段TOA BRF平均差异小于1%。<br>
◆ 模拟TLS扫描与实测数据视觉吻合良好，Sentinel-2模拟捕捉了光谱与样地间变异，但部分波段差异可达约30%，揭示重建与辐射传输模拟仍存在不确定性。<br>
◆ 该开放可脚本化框架支持生成具有已知真值的高分辨率合成点云与光学影像，为跨传感器、跨尺度的物理驱动森林遥感反演提供了可扩展基础。</details></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2612.07278">SwiftCrafter: Convergence-Aware Token Routing for Efficient LiDAR-Guided Driving Scene Reconstruction</a><details><summary>摘要</summary>论文针对现有扩散式驾驶场景重建中均匀去噪导致计算浪费的问题，提出收敛感知的token路由框架SwiftCrafter，实现高效LiDAR引导重建。<br>
◆ 发现视觉token在流匹配轨迹上收敛高度不均，简单区域快速收敛而退化严重区域需持续精修，据此设计轻量路由器动态识别暂时收敛token使其跳过昂贵的DiT推理，需要时再激活，减少冗余计算。<br>
◆ 提出模态解耦注意力MDA，将像素对齐的LiDAR先验注入伪影潜变量而不破坏几何特征，保持几何一致性。<br>
◆ 结合KV-cache避免重复计算LiDAR特征，高效合成高质量新视角以提供额外重建监督。<br>
◆ 在驾驶数据集上的实验表明，SwiftCrafter显著降低延迟和内存占用，同时保持或提升几何保真度。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.42345">RPDrive: Rich Multi-Teacher Distillation for Plain Driving VLMs</a><details><summary>摘要</summary>RPDrive针对驾驶视觉语言模型缺乏度量几何与运动基础、现有蒸馏方法引入教师误差且从预测而非观测中学习运动的问题，提出将几何、语义和场景流蒸馏进现有视觉token的多教师蒸馏方法。<br>
◆ 方法核心是不增加推理时的额外参数或计算开销，直接将三类教师知识蒸馏到VLM已有的视觉token中。<br>
◆ 利用LiDAR对几何教师进行离线深度修正，并通过特征重拟合将修正传递到蒸馏目标中，使模型深度估计比原始教师更准确。<br>
◆ 流教师提供帧间直接观测到的运动信息，而非依赖预测，并以提示像素处的问答形式训练模型用语言统一表达深度、语义和运动。<br>
◆ 实验显示其在空间问答上超越更大模型，开环碰撞率在所有对比方法中最低，且通用视觉问答能力未受超出常规语言微调的损失。<br>
◆ 结果表明更丰富的物理监督能在标准VLM框架内有效提升驾驶能力。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41852">DIVE-Mapping: Metric-Divergence-Guided Large-Scale Multi-Session LiDAR Mapping</a><details><summary>摘要</summary>论文针对多会话激光雷达建图中位姿图优化无法消除点云错位、全局BA扩展性差且局部BA难以控制子问题与全局融合的问题，提出度量散度引导的DIVE-Mapping框架。<br>
◆ 创新性地直接基于配准点云计算度量散度及其位姿信息矩阵，提供可物理解释的几何准则，同时刻画对齐证据强度与方向可观测性，适配异构激光雷达与不同优化阶段。<br>
◆ 从粗对齐轨迹中提取并验证连续重叠区域，利用BA前信息将大区域拆分为尺寸可控、强耦合的子问题以执行局部空间BA。<br>
◆ 利用BA后信息为全局PGO因子加权，将局部精化跨会话传播，且无需针对数据集调参。<br>
◆ 在涵盖五种激光雷达的公开与自采数据集上以单一参数集运行，轨迹精度、地图质量和全局重定位均优于多会话SLAM、地图合并与BA基线。<br>
◆ 平均绝对轨迹误差降低51.5%，相比分层BA运行速度最高提升6.0倍，峰值内存最多减少59.7%。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41717">Reliability-Aware Temporal Multimodal Fusion of LiDAR and 4D Radar for Adverse-Weather 3D Object Detection</a> · <a href="https://github.com/Odyssey1217/TMF">代码</a><details><summary>摘要</summary>本文针对恶劣天气下LiDAR前景点丢失与4D雷达低分辨率导致单帧观测不完整的问题，提出首个面向LiDAR-4D雷达三维目标检测的多帧时序融合框架TMF。<br>
◆ 提出时序雷达去噪块TRD，通过可靠性感知的时序重加权在聚合时抑制杂波，防止时序噪声跨帧累积。<br>
◆ 提出雷达引导时序补偿块RGTC，以稀疏性引导的跨模态检索，在4D雷达指示缺失观测处查询历史LiDAR特征。<br>
◆ 提出退化感知门控先验融合块DGPF，将检索到的历史特征与当前帧进行门控融合，聚焦关键信息。<br>
◆ 在K-Radar数据集上验证有效性，恶劣天气下相较原始L4DR平均AP_3D提升6.49%。<br>
◆ 揭示朴素时序融合因噪声累积与历史观测不可靠而收益甚微甚至劣于单帧基线，凸显可靠性建模的必要性。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41628">Khronos-2: Lifelong Spatio-Temporal Metric-Semantic SLAM with Bounded Memory</a><details><summary>摘要</summary>Khronos-2针对动态环境中长期时空度量语义SLAM地图随运行时间无限增长的问题，提出将地图规模约束于场景空间范围而非运行时长的方法。<br>
◆ 提出从形变图中近似边缘化机器人位姿的方法，并在纯平移图模型下证明该边缘化为精确且具有闭式解。<br>
◆ 证明控制点之间的耦合随时间间隔呈指数衰减，因此无需构造稠密边缘化矩阵即可构建图结构。<br>
◆ 开发终身建图模块，可在归档地图中配准重访、无需机器人轨迹即可就地校正漂移，并在保留变化证据的同时融合冗余几何。<br>
◆ 在仿真及轮式、足式、手持平台的RGB-D与激光雷达室内外实验中，Khronos-2在几乎所有指标上匹配或超过Khronos。<br>
◆ 在近一小时重访场景下，地图大小减少84.9%，且精度与未融合地图相当。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.32502">Caladan: Multimodal 3D World Generation</a><details><summary>摘要</summary>Caladan旨在解决现有3D世界生成方法依赖逆渲染恢复外观、仅在传感器空间生成观测或解耦几何生成与传感器渲染的局限，提出一种统一3D生成与原生传感器渲染的多模态3D世界生成器。<br>
◆ 采用无潜变量的流匹配方法生成由几何与传感器属性组成的粗场景表示，并通过单次前馈提升为3D高斯。<br>
◆ 在全部传感器域的并集上进行对抗训练，使表示支持逼真的相机与LiDAR渲染，并具备视角相关强度与射线丢失建模能力。<br>
◆ 可对无界室内外环境进行多数据模态的可控生成，联合生成场景结构与传感器外观。<br>
◆ 在真实室内外数据集上，图像与LiDAR指标均优于条件场景生成器和专用LiDAR生成器，真实感匹配多相机视频模型且几何一致性更高。<br>
◆ 场景生成速度最高提升一个数量级。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2608.19522">LF-GICP: Parameter-Free Degeneracy-Aware LiDAR Odometry via a Voxel-Normal Localizability Field</a><details><summary>摘要</summary>本文针对激光雷达里程计在隧道、走廊等几何退化环境中沿不可观测轴无界漂移、现有退化处理需按环境调参的问题，提出一种无需调参的退化感知方法。<br>
◆ 指出现有体素化GICP中协方差正则化会人为掩盖平移退化，使GN Hessian无法反映真实可观测性。<br>
◆ 提出无正则化的体素法向可定位性场，并用两个统计量刻画退化：归一化比例f0检测方向各向异性，绝对单体素质量λ0区分信息缺失（隧道）与信息稀释（稠密开阔场景）。<br>
◆ 用时间中值门控融合两个统计量，触发Fisher信息对应加权，实现自适应退化处理。<br>
◆ 仅在两条短序列上按固定规则标定一次后冻结参数，在相同评测协议下取得最低KITTI相对平移误差0.865%，并在GEODE隧道、MulRan和HeLiPR均值上优于重跑的基线方法，且无需重新调参即可泛化到四种传感器类型。<br>
◆ 实证表明直线均匀隧道沿轴向对纯激光雷达配准仍本质不可观测。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2604.05668">A BEV-Fusion Based Framework for Sequential Multi-Modal Beam Prediction in mmWave Systems</a><details><summary>摘要</summary>本文针对毫米波系统中波束训练开销大的问题，提出了一种基于BEV融合的框架，将相机、激光雷达、雷达和GPS统一到共享鸟瞰图表示中进行序贯多模态波束预测。<br>
◆ 创新性地在BEV空间而非全局池化的一维特征上进行融合，保留了跨模态的几何结构与视觉语义密度。<br>
◆ 采用基于交叉注意力的学习式相机到BEV模块，无需精确相机标定即可生成BEV对齐的视觉特征。<br>
◆ 使用时序Transformer聚合五步序贯观测，实现运动感知的波束预测。<br>
◆ 在DeepSense 6G基准的场景32、33和34上取得约87%的距离准确率，优于TransFuser基线。<br>
◆ 结果表明BEV空间融合为感知辅助波束预测提供了一种有效的空间抽象方式。</details></td></tr>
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

[查看全部 37 篇 →](./docs/topics/气压辅助导航与高度估计.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44508">Gravity-Anchored Tilt Correction: A Plug-in Layer that Suppresses Height Drift in LiDAR-Inertial Odometry</a><p>本文针对LiDAR惯性里程计在道路上高程漂移严重的问题，提出一种外挂于未修改里程计输出的重力锚定倾斜校正层，通过恢复估计器外部缺失的重力参考来抑制轨迹缓慢倾斜。<br>
◆ 该方法利用加速度计和里程计自身速度在十秒窗口内测量重力方向，并在每次扫描时按小比例将轨迹拉回重力方向，从而消除恒定校正无法处理的残余倾斜。<br>
◆ 加速度计零偏与起始垂直方向误差被在线估计，且借助车辆转弯使二者与里程计倾斜可区分，低噪声陀螺仪可进一步降低校正滞后。<br>
◆ 在四个公开数据集四类惯性传感器的37段行驶（161公里）上，该方法将FAST-LIO2从头累积的高程误差从81.4米降至1.36米，全轨迹对齐后残余误差从11.1米降至0.56米，且不影响水平精度。<br>
◆ 相同参数下，该方法还将LIO-SAM、KISS-ICP和GenZ-ICP的累积高程误差分别降低22倍、45倍和69倍。</p></td></tr>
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
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44508">Gravity-Anchored Tilt Correction: A Plug-in Layer that Suppresses Height Drift in LiDAR-Inertial Odometry</a><details><summary>摘要</summary>本文针对LiDAR惯性里程计在道路上高程漂移严重的问题，提出一种外挂于未修改里程计输出的重力锚定倾斜校正层，通过恢复估计器外部缺失的重力参考来抑制轨迹缓慢倾斜。<br>
◆ 该方法利用加速度计和里程计自身速度在十秒窗口内测量重力方向，并在每次扫描时按小比例将轨迹拉回重力方向，从而消除恒定校正无法处理的残余倾斜。<br>
◆ 加速度计零偏与起始垂直方向误差被在线估计，且借助车辆转弯使二者与里程计倾斜可区分，低噪声陀螺仪可进一步降低校正滞后。<br>
◆ 在四个公开数据集四类惯性传感器的37段行驶（161公里）上，该方法将FAST-LIO2从头累积的高程误差从81.4米降至1.36米，全轨迹对齐后残余误差从11.1米降至0.56米，且不影响水平精度。<br>
◆ 相同参数下，该方法还将LIO-SAM、KISS-ICP和GenZ-ICP的累积高程误差分别降低22倍、45倍和69倍。</details></td></tr>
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
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="vln">VLN</h2>

[查看全部 522 篇 →](./docs/topics/vln.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46016">Patch2Fly: Aligning Visual Tokens with Action Space for Aerial Vision-Language Navigation</a><p>针对空中视觉语言导航中行为克隆仅监督专家单步动作、未充分利用后续轨迹意图与场景几何的问题，论文提出Patch2Fly框架，通过稠密动作监督将视觉token与候选飞行动作对齐。<br>
◆ 利用相机几何将前视与下视图像的每个图像块映射为固定长度三维位移加偏航旋转的“块动作”，建立视觉token与候选飞行动作的一一对应关系。<br>
◆ 训练时由专家轨迹前瞻点构建进度图、由同步深度观测构建净空图，对视野内每个候选动作同时监督任务进度与碰撞风险。<br>
◆ 推理时仅输入两路RGB视图与语言指令，单次前向并行预测两张地图与到达概率，再由控制器在视野和净空约束下做闭环决策。<br>
◆ 在UAV-Need-Help的Seen、Unseen Object、Unseen Map划分上闭环导航成功率分别为77.79%、74.88%、59.29%，净空尺度校准后最后一组升至66.18%。<br>
◆ 在仅用离线专家演示训练的模仿学习方法中取得最高成功率。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2605.26503">Uncertainty-Aware Gaussian Map for Vision-Language Navigation</a><p>本文针对视觉语言导航中智能体常忽略感知不确定性（如证据不足、空间线索歧义）的问题，提出显式建模几何、语义和外观三种感知不确定性并融入观测空间以支持决策的方法。<br>
◆ 构建语义高斯地图（SGM），由全景观测初始化的可微3D高斯基元组成，编码环境几何结构与语义内容。<br>
◆ 几何不确定性通过高斯位置与尺度的变分扰动估计，评估结构可靠性；语义不确定性通过扰动高斯语义属性捕捉歧义解释；外观不确定性用Fisher信息度量渲染观测对高斯级变化的敏感性。<br>
◆ 将三种不确定性融入SGM，扩展为统一的3D价值地图，把不确定性作为可供性与约束支撑可靠导航。<br>
◆ 在多个VLN基准上开展综合评估，验证了该智能体的有效性。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45603">GATOR: What Makes Conversations Successful in Collaborative Navigation?</a><p>论文针对双人协作导航中双方互不知位置时如何通过语言建立共享心智模型的问题，开发了GATOR游戏并收集475局对话数据进行分析。<br>
◆ 方法上构建了曼哈顿街景虚拟环境中的向导-游客双人文本沟通导航游戏，限时8分钟，并分两阶段收集154名参与者的475局数据。<br>
◆ 第一阶段对聊天消息按类型标注，用逻辑回归和SHAP值分析对话特征与导航成功速度的关系，发现前90秒的对话特征即可优于朴素基线预测游戏结果。<br>
◆ 分析表明更快成功的游戏与更多地标引用、更长消息以及游客积极确认向导指令相关，并结合定性分析提炼出成功对话的三大要素：描述性语言、行动前主动澄清、积极参与如及时回应。<br>
◆ 第二阶段让玩家遵循这些策略后，成功率从第一阶段的66%提升至78%，验证了策略有效性。<br>
◆ 研究结论可为与人协作导航的AI智能体设计及未来视觉语言导航数据收集提供指导。</p></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2609.33097">Query, Align, and Distill: Navigation-Aware Cross-Modal Interaction for Efficient Vision-and-Language Navigation</a><p>本文针对大规模视觉语言导航模型参数多、部署成本高的问题，提出先构建高性能教师模型、再通过蒸馏训练紧凑学生模型的两阶段高效导航方法。<br>
◆ 教师模型引入少量可学习查询槽，通过可导航查询生成器从全景观测中显式提取全局与局部可导航证据，使导航证据选择明确且可压缩。<br>
◆ 教师模型借助指令-查询对齐器将证据token逐步与指令接地，用于策略预测，形成显式的查询瓶颈。<br>
◆ 以该查询瓶颈作为蒸馏接口，通过导航感知的token自适应目标迁移教师关注的全局与局部可导航查询，实现“关注何处”和“如何行动”的双重迁移。<br>
◆ 在微调阶段进一步匹配动作分布，提升学生模型的动作决策一致性。<br>
◆ 标准VLN基准实验表明，学生模型导航性能几乎与教师持平，同时参数量相比教师减少93.65%。</p></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2605.19600">FlyMirage: A Fully Automated Generation Pipeline for Diverse and Scalable UAV Flight Data via Generative World Model</a> · <a href="https://lij1500.github.io/flymirage_website/">代码</a><p>本文针对空中视觉语言导航数据集难以兼顾规模、多样性与真实感的问题，提出FlyMirage全自动数据生成流水线，利用大语言模型设计场景并由生成式世界模型实例化为高保真3DGS场景。<br>
◆ 以LLM作为环境设计器促进场景多样性，配合生成式世界模型将设计转化为高保真3D高斯泼溅场景。<br>
◆ 自动化场景探索与语义信息获取，大幅降低人工成本并保证飞行数据可行性。<br>
◆ 集成动态可行的规划器生成无人机轨迹，形成可扩展的全自动工具链。<br>
◆ 基于该工具链构建大规模、多样且照片级真实的空中VLN数据集。<br>
◆ 在生成数据上微调pi_0模型，仿真与真实环境中均验证其在完全未见场景下导航能力的提升。</p></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2609.32292">Affordance-Conditioned Decision Making: Bridging the Semantic-Spatial Gap in Zero-Shot Cross-Floor Vision-and-Language Navigation</a><p>论文针对零样本跨楼层视觉语言导航中高层语义规划难以转化为可靠物理执行的问题，提出PACE（偏好精炼的可供性条件执行）监督式局部执行模块，通过将过渡语义 grounding 为可执行可供性位姿来弥合语义-空间鸿沟。<br>
◆ 方法核心是将楼梯、门道等过渡相关语义映射为以智能体为中心的长时域可通行可供性位姿，并以此空间目标条件化短时域动作生成，实现语义目标与物理执行对齐。<br>
◆ 提出失败感知的偏好精炼后训练策略，利用 rollout 衍生的成对样本对比正常/恢复行为与偏差放大行为，提升闭环纠错能力。<br>
◆ 将PACE集成到六个开源零样本VLN导航器中，在R2R-CE跨楼层子集上平均成功率从16.35%提升至27.65%，在RxR-CE上从4.76%提升至12.06%。<br>
◆ 真实世界实验验证了PACE在未见环境中的适用性，表明可通行可供性能够有效桥接语义意图与可靠具身行为。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2606.01788">PlatonicNav: Unveiling Semantic Correspondence in Navigation with Platonic Topological Maps</a> · <a href="https://github.com/AIGeeksGroup/PlatonicNav">代码</a><p>本文将柏拉图表示假设扩展至具身导航领域，把纯视觉对象导航、跨模态对象导航和视觉语言导航统一为同一对象中心语义流形的三种接口，提出了免训练的PlatonicNav框架。该框架通过构建柏拉图拓扑图并融合几何与语义节点距离，在仿真基准和实体机器人上验证了其无需显式跨模态训练即可跨任务、跨模态与跨实体泛化的能力。<br>
◆提出免训练框架PlatonicNav，构建柏拉图拓扑图，融合自监督视觉编码器中的几何与语义节点距离。<br>
◆利用盲匹配机制实现语言目标对齐，无需任何配对的视觉-语言数据或显式跨模态监督。<br>
◆验证了独立训练的视觉与语言编码器共享通用语义结构，揭示了纯视觉建图即可实现语言对齐的潜力。</p></td></tr>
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
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46016">Patch2Fly: Aligning Visual Tokens with Action Space for Aerial Vision-Language Navigation</a><details><summary>摘要</summary>针对空中视觉语言导航中行为克隆仅监督专家单步动作、未充分利用后续轨迹意图与场景几何的问题，论文提出Patch2Fly框架，通过稠密动作监督将视觉token与候选飞行动作对齐。<br>
◆ 利用相机几何将前视与下视图像的每个图像块映射为固定长度三维位移加偏航旋转的“块动作”，建立视觉token与候选飞行动作的一一对应关系。<br>
◆ 训练时由专家轨迹前瞻点构建进度图、由同步深度观测构建净空图，对视野内每个候选动作同时监督任务进度与碰撞风险。<br>
◆ 推理时仅输入两路RGB视图与语言指令，单次前向并行预测两张地图与到达概率，再由控制器在视野和净空约束下做闭环决策。<br>
◆ 在UAV-Need-Help的Seen、Unseen Object、Unseen Map划分上闭环导航成功率分别为77.79%、74.88%、59.29%，净空尺度校准后最后一组升至66.18%。<br>
◆ 在仅用离线专家演示训练的模仿学习方法中取得最高成功率。</details></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2605.26503">Uncertainty-Aware Gaussian Map for Vision-Language Navigation</a><details><summary>摘要</summary>本文针对视觉语言导航中智能体常忽略感知不确定性（如证据不足、空间线索歧义）的问题，提出显式建模几何、语义和外观三种感知不确定性并融入观测空间以支持决策的方法。<br>
◆ 构建语义高斯地图（SGM），由全景观测初始化的可微3D高斯基元组成，编码环境几何结构与语义内容。<br>
◆ 几何不确定性通过高斯位置与尺度的变分扰动估计，评估结构可靠性；语义不确定性通过扰动高斯语义属性捕捉歧义解释；外观不确定性用Fisher信息度量渲染观测对高斯级变化的敏感性。<br>
◆ 将三种不确定性融入SGM，扩展为统一的3D价值地图，把不确定性作为可供性与约束支撑可靠导航。<br>
◆ 在多个VLN基准上开展综合评估，验证了该智能体的有效性。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45603">GATOR: What Makes Conversations Successful in Collaborative Navigation?</a><details><summary>摘要</summary>论文针对双人协作导航中双方互不知位置时如何通过语言建立共享心智模型的问题，开发了GATOR游戏并收集475局对话数据进行分析。<br>
◆ 方法上构建了曼哈顿街景虚拟环境中的向导-游客双人文本沟通导航游戏，限时8分钟，并分两阶段收集154名参与者的475局数据。<br>
◆ 第一阶段对聊天消息按类型标注，用逻辑回归和SHAP值分析对话特征与导航成功速度的关系，发现前90秒的对话特征即可优于朴素基线预测游戏结果。<br>
◆ 分析表明更快成功的游戏与更多地标引用、更长消息以及游客积极确认向导指令相关，并结合定性分析提炼出成功对话的三大要素：描述性语言、行动前主动澄清、积极参与如及时回应。<br>
◆ 第二阶段让玩家遵循这些策略后，成功率从第一阶段的66%提升至78%，验证了策略有效性。<br>
◆ 研究结论可为与人协作导航的AI智能体设计及未来视觉语言导航数据收集提供指导。</details></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2609.33097">Query, Align, and Distill: Navigation-Aware Cross-Modal Interaction for Efficient Vision-and-Language Navigation</a><details><summary>摘要</summary>本文针对大规模视觉语言导航模型参数多、部署成本高的问题，提出先构建高性能教师模型、再通过蒸馏训练紧凑学生模型的两阶段高效导航方法。<br>
◆ 教师模型引入少量可学习查询槽，通过可导航查询生成器从全景观测中显式提取全局与局部可导航证据，使导航证据选择明确且可压缩。<br>
◆ 教师模型借助指令-查询对齐器将证据token逐步与指令接地，用于策略预测，形成显式的查询瓶颈。<br>
◆ 以该查询瓶颈作为蒸馏接口，通过导航感知的token自适应目标迁移教师关注的全局与局部可导航查询，实现“关注何处”和“如何行动”的双重迁移。<br>
◆ 在微调阶段进一步匹配动作分布，提升学生模型的动作决策一致性。<br>
◆ 标准VLN基准实验表明，学生模型导航性能几乎与教师持平，同时参数量相比教师减少93.65%。</details></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2605.19600">FlyMirage: A Fully Automated Generation Pipeline for Diverse and Scalable UAV Flight Data via Generative World Model</a> · <a href="https://lij1500.github.io/flymirage_website/">代码</a><details><summary>摘要</summary>本文针对空中视觉语言导航数据集难以兼顾规模、多样性与真实感的问题，提出FlyMirage全自动数据生成流水线，利用大语言模型设计场景并由生成式世界模型实例化为高保真3DGS场景。<br>
◆ 以LLM作为环境设计器促进场景多样性，配合生成式世界模型将设计转化为高保真3D高斯泼溅场景。<br>
◆ 自动化场景探索与语义信息获取，大幅降低人工成本并保证飞行数据可行性。<br>
◆ 集成动态可行的规划器生成无人机轨迹，形成可扩展的全自动工具链。<br>
◆ 基于该工具链构建大规模、多样且照片级真实的空中VLN数据集。<br>
◆ 在生成数据上微调pi_0模型，仿真与真实环境中均验证其在完全未见场景下导航能力的提升。</details></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2609.32292">Affordance-Conditioned Decision Making: Bridging the Semantic-Spatial Gap in Zero-Shot Cross-Floor Vision-and-Language Navigation</a><details><summary>摘要</summary>论文针对零样本跨楼层视觉语言导航中高层语义规划难以转化为可靠物理执行的问题，提出PACE（偏好精炼的可供性条件执行）监督式局部执行模块，通过将过渡语义 grounding 为可执行可供性位姿来弥合语义-空间鸿沟。<br>
◆ 方法核心是将楼梯、门道等过渡相关语义映射为以智能体为中心的长时域可通行可供性位姿，并以此空间目标条件化短时域动作生成，实现语义目标与物理执行对齐。<br>
◆ 提出失败感知的偏好精炼后训练策略，利用 rollout 衍生的成对样本对比正常/恢复行为与偏差放大行为，提升闭环纠错能力。<br>
◆ 将PACE集成到六个开源零样本VLN导航器中，在R2R-CE跨楼层子集上平均成功率从16.35%提升至27.65%，在RxR-CE上从4.76%提升至12.06%。<br>
◆ 真实世界实验验证了PACE在未见环境中的适用性，表明可通行可供性能够有效桥接语义意图与可靠具身行为。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2606.01788">PlatonicNav: Unveiling Semantic Correspondence in Navigation with Platonic Topological Maps</a> · <a href="https://github.com/AIGeeksGroup/PlatonicNav">代码</a><details><summary>摘要</summary>本文将柏拉图表示假设扩展至具身导航领域，把纯视觉对象导航、跨模态对象导航和视觉语言导航统一为同一对象中心语义流形的三种接口，提出了免训练的PlatonicNav框架。该框架通过构建柏拉图拓扑图并融合几何与语义节点距离，在仿真基准和实体机器人上验证了其无需显式跨模态训练即可跨任务、跨模态与跨实体泛化的能力。<br>
◆提出免训练框架PlatonicNav，构建柏拉图拓扑图，融合自监督视觉编码器中的几何与语义节点距离。<br>
◆利用盲匹配机制实现语言目标对齐，无需任何配对的视觉-语言数据或显式跨模态监督。<br>
◆验证了独立训练的视觉与语言编码器共享通用语义结构，揭示了纯视觉建图即可实现语言对齐的潜力。</details></td></tr>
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
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="空间智能">空间智能</h2>

[查看全部 1685 篇 →](./docs/topics/空间智能.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.44838">DASH: A Dual-Path Harness for Zero-Shot 3D Grounding with Small VLMs</a><p>论文针对小规模视觉语言模型在零样本3D视觉定位中性能落后于大模型或闭源模型的问题，提出DASH双路径评估与选择框架。它用同一个冻结VLM分别运行图像定位路径和3D候选比较路径，当两路结果不一致时再通过假设裁决让同一VLM对照场景图像比较原始决策假设，从而融合两类方法互补的错误模式。<br>
◆ 方法要点：双路径并行运行，图像路径覆盖任意可见目标，候选路径进行显式3D比较，二者共享冻结VLM，无需任务训练。<br>
◆ 方法要点：假设裁决机制在两路结果分歧时调用同一冻结VLM对照场景图像比较原始决策假设，实现轻量级结果选择。<br>
◆ 实验亮点：使用Qwen3.5-4B时在ScanRefer上超越MCM-VG（230B推理器）、在Nr3D上超越Z3D（235B）。<br>
◆ 实验亮点：相同Qwen3-VL-2B/4B/8B骨干下，ScanRefer Acc@0.25较Z3D和OTG提升4.5至8.8个点。<br>
◆ 实验亮点：扩展至Qwen3.5-27B时在ScanRefer达69.5%、Nr3D达70.3%，Nr3D为所有对比系统中最佳，ScanRefer与GPT-5.6、Gemini 3.8 Flash系统持平。<br>
◆ 效率亮点：直接路径与假设裁决仅增加不到12%的实例定位token开销，Qwen3-VL-8B下比Z3D仅多4%token。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2611.06040">USI-Brain: Enhancing Underwater Spatial Intelligence via Spatial Data-Driven Vision-Language Modeling</a> · <a href="https://github.com/SKY-Zhu-91/USI-Brain">代码</a><p>论文针对水下散射、色偏与低能见度导致物体边界和几何线索模糊、现有水下资源对视觉语言模型监督碎片化的问题，提出空间数据引擎与USI-Brain模型。<br>
◆ 构建空间数据引擎，通过图像增强、二维与几何辅助问答生成及专家过滤，连接视觉外观与物体级几何，产出覆盖五类能力组的427万条问答对。<br>
◆ 提出水下先验引导校正器UPR，对视觉特征施加门控式修正，并与USI-Brain联合训练。<br>
◆ 发布USI-Bench基准，含6525条留出问答对和15项任务指标。<br>
◆ 在USI-Bench上，USI-Brain与USI-Brain+UPR较Qwen3-VL-8B-Instruct平均分别提升5.76和7.63分（百分制有符号差值）；消融显示几何辅助监督使深度与排序分别提升4.8和6.1分，UPR在同训练数据下使场景描述提升18.0分。<br>
◆ 在NautData、UWBench和MarineEval上，USI-Brain在32项指标中28项取得最佳或并列最佳，且评估均使用原始图像。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2606.06891">Stream3D-VLM: Online 3D Spatial Understanding with Incremental Geometry Priors</a> · <a href="https://stream3d-vlm.github.io/">代码</a><p>本文针对现有3D大模型需离线完整场景观测的问题，提出Stream3D-VLM在线3D视觉语言模型，可从流式视频实时理解空间。<br>
◆ 采用基于LLM下一词预测的自回归流式控制建模，学习何时响应。<br>
◆ 设计轻量视觉-空间特征集成模块VSFI，增量注入时间对齐几何先验。<br>
◆ 提出即插即用几何自适应体素压缩模块GAVC，压缩视觉token以缓解长上下文解码开销。<br>
◆ 构建可扩展数据生成管线，产出超100万在线时空3D问答对及覆盖29项任务的基准。<br>
◆ 实验表明在在线与离线3D空间理解、推理和定位任务上显著优于专有及开源模型。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2604.09201">CT-1: Vision-Language-Camera Models Transfer Spatial Reasoning Knowledge to Camera-Controllable Video Generation</a> · <a href="https://gulucaptain.github.io/Camera-Transformer-1/">代码</a><p>论文针对现有相机可控视频生成中文本提示控制不精确、依赖人工轨迹参数的问题，提出视觉-语言-相机模型CT-1，通过精确估计相机轨迹将空间推理知识迁移到视频生成中。<br>
◆ 方法上构建了基于视觉语言模块与扩散Transformer的CT-1模型，首次将空间推理能力引入相机轨迹估计。<br>
◆ 创新性地采用基于小波的频域正则化损失，有效学习复杂的相机轨迹分布。<br>
◆ 将估计轨迹集成到视频扩散模型中，实现符合用户意图的空间感知相机控制。<br>
◆ 设计了专门的数据整理流水线并构建CT-200K大规模数据集，包含超过4700万帧。<br>
◆ 实验表明该框架成功连接空间推理与视频合成，相机控制准确率较现有方法提升25.7%，生成视频忠实且高质量。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2601.22228">Lost in Space? VLMs Know Spatial Relations but Lose Them Across Views</a><p>论文研究视觉语言模型能否从图像对完成相对相机位姿估计这一多视角空间推理任务，并将任务转化为离散语言分类，构建基于真实RGB-D帧的VRRPI-Bench和分离单一运动自由度的VRRPI-Diag诊断基准。<br>
◆ 人类（0.91）和LoFTR等几何流水线（0.99）能可靠解题，但最佳VLM仅达0.66，多数接近随机水平。<br>
◆ 强VLM在单图基准上接近满分，但一旦推理需跨视角便接近随机，说明差距不在基础空间能力。<br>
◆ 模型在源-目标反转下不稳定（最佳一致性仅59.7%），在单自由度简化设置中仍弱，尤其光学轴运动如roll和深度平移（GPT-5在roll上仅0.46）。<br>
◆ 这些失败定位了具体缺失能力：跨视角对应、视角一致推理和投影相机运动理解，使RCPE成为改进VLM多视角空间推理的针对性诊断工具。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45317">$η_0$-RL Towards General Embodied Intelligence</a><p>论文针对具身智能体跨任务、环境与机器人泛化难的问题，提出通用机器人使用智能体η₀-RL，基于Qwen3.8-27B纯用仿真强化学习与可验证奖励训练，不依赖人类演示。<br>
◆ 将物理操作视为通用智能体的原生领域，通过感知、代码与工具解决，而非专用策略。<br>
◆ 设计透明灵活的机器人环境并适配通用代码框架，配合自动轨迹与环境审计，使RL闭环编排模型原生推理、编码与控制先验。<br>
◆ 纯仿真训练将多模拟器成功率从11.2%提升至79.3%。<br>
◆ 零样本泛化到扰动、代码框架、未见模拟器及物理机器人平台，包括未见双臂具身。<br>
◆ 涌现物理自调试能力，并提升基座模型的通用空间推理与编码能力。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45237">SolidGeoGen: Advancing Multimodal Solid-Geometry and Spatial Reasoning through Verifiable Symbolic Generation</a><p>论文针对立体几何多模态数据稀缺且生成质量不足的问题，提出符号化生成框架SolidGeoGen，为多模态大模型的立体几何与空间推理提供可验证的高质量监督数据。<br>
◆ 方法要点：SolidGeoGen以符号化方式生成多样化立体几何题目，同步产出对齐图形、形式化表示和可验证推理链，保证数据内部一致，兼顾训练与评测需求。<br>
◆ 数据构建：基于该框架构建S²Bench基准，覆盖十类立体几何与空间推理任务、共2000题，并构建含10000例的S²Train训练语料。<br>
◆ 训练框架：提出VISTA，融合视觉结构信息与符号推理轨迹辅助训练。<br>
◆ 评测结果：S²Bench难度高，所有开源MLLM平均准确率低于30%，最强闭源模型仅达67.2%；VISTA在9B与27B规模上均显著提升S²Bench准确率。<br>
◆ 泛化验证：VISTA在多模态数学推理与空间智能等外部基准上取得一致增益，表明符号生成可为复杂多模态推理提供可扩展、可靠的监督。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45206">Benchmarking Zero-Shot RGB-Thermal Visual Grounding with Multimodal Large Language Models</a><p>本文针对多模态大模型在RGB-T视觉定位中的零样本能力缺乏系统评估的问题，构建了RGBT-ZeroShot-Bench基准，对76个视觉语言模型在三个数据集上进行大规模评测。<br>
◆ 评测涵盖通用MLLM与专用定位模型，在RefFLIR、RefM3FD和RefMFAD上分别测试RGB单模态、热红外单模态及RGB-T联合输入，且不做任何微调。<br>
◆ 采用统一评估协议，在验证集和测试集上报告Acc@0.5与Acc@0.7，并补充单GPU下RGB推理效率测量以保证公平可复现。<br>
◆ 结果显示部分模型零样本定位表现较强，但许多模型在挑战性场景下性能显著下降。<br>
◆ 热红外信息带来的增益因模型和数据集而异，暴露出跨模态迁移与融合方面的局限。<br>
◆ 研究为无监督RGB-T定位、更具挑战性的数据集构建及基于MLLM的算法设计提供了实证指导。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44750">Help or Hinder? View Preselection in VLM-Based Zero-Shot 3D Grounding</a><p>本文研究零样本3D视觉定位中查询相关视图预筛选对定位精度的影响是否取决于所用VLM，并提出Observe-Then-Ground（OTG）方法与受控评估协议。<br>
◆ OTG让VLM单次调用同时选图并做2D定位，后续分割、RGB-D提升与3D实例分配采用固定流程，仅改变输入给VLM的视图集合。<br>
◆ 在相同嵌套CLIP排序的Top-3/6/12/24输入下，密集Qwen3-VL检查点超过其最佳紧凑配置后精度随视图数增加而下降，而GPT-5.6与Gemini提升至Top-12并在Top-24基本稳定。<br>
◆ 从Top-6到Top-24，GPT和Gemini的净提升来自找回此前不可见目标，而所有密集Qwen检查点在已可见目标上的平均最终3D精度反而下降。<br>
◆ 对Qwen 4B、8B、32B，该退化主要源于2D框定位不准而非未选中含目标图像，且所选图像位于输入序列前三位置时定位更可靠，相关性排序可缓解退化。<br>
◆ 结论支持为较小VLM提供紧凑且按相关性排序的输入，并表明视图预筛选对定位精度的影响取决于所用VLM。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.38163">Litchi: A Multiscale Agentic Simulator for Physical AI</a><p>该论文针对物理AI仿真器在跨尺度任务中难以兼顾开放环境与精细物理交互的问题，提出第四代“智能体仿真器”范式及多尺度仿真平台Litchi，由编码智能体自动构建世界、添加物理、校准测量并开发策略。<br>
◆ 提出按机器人交互尺度与决策频率双轴设计的Litchi架构，松散对应System 2/1/0层级：Pangea面向室内外长时程空间推理与导航，Agora面向商场等移动操作，Forge面向工具使用与复杂材料工作单元。<br>
◆ 构建任务导向引擎LitchiCore（基于Warp），由人类专家提供智能体缺失的物理感知，编码智能体将其转化为可复用求解器组件，全过程记录以供人工与硬件核验。<br>
◆ 所有组件在决策层通过人工验证，真机测试这一更严格的控制层标准已覆盖首批任务。<br>
◆ 在75项以上任务中，需要新求解器的比例从68%降至24%，仿真训练的策略在留出真机试验中分别取得30/30、19/20和8/10的成功率。<br>
◆ 论文主张智能体仿真器将随人类交互持续进化，以远低于当前真机成本的方式闭合Real2Sim2Real循环。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2606.15476">FARM: Find Anything using Relational Spatial Memory</a><p>FARM针对物体密集环境中机器人按需查找特定物体实例的问题，提出一种基于关系空间记忆的实时检索方法，以支持语义、外观和空间谓词的联合查询。<br>
◆ 方法核心是实时构建开放词汇的对象级记忆，以5-10 Hz频率记录几何信息、视觉语言描述符和视角证据。<br>
◆ 查询时利用视觉语言模型解析查询并打分视觉证据，同时通过对象符号和关系谓词显式地支撑空间约束，比端到端帧历史或场景图推理更准确稳健。<br>
◆ 在涵盖67个室内外场景、面积15至15000平方米的44k语言查询实验中，Recall@5和Recall@10分别比先前方法提升164%和224%。<br>
◆ 最终VLM重排阶段将Accuracy@1提升35%，且系统可实时运行。<br>
◆ 在四足机器人上使用机载传感器与计算完成了闭环部署验证。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2606.11719">Ouroboros-Spatial: Closing the Data-Model Loop for Spatial Reasoning</a><p>论文针对多模态大模型空间推理训练中静态数据集效率低、样本难度与模型能力不匹配的问题，提出Ouroboros-Spatial自进化训练框架，让模型同时充当出题者与解题者形成数据-模型闭环。<br>
◆ 框架采用双角色设计：冻结的出题者根据3D场景元数据和原始视频帧生成空间问答对及可执行标注代码，可学习的解题者在接受的样本上微调。<br>
◆ 利用解题者对每个样本的预测置信度作为难度信号反馈给出题者，引导下一轮生成更匹配模型当前能力的问题，实现训练分布与模型能力协同进化。<br>
◆ 闭环机制减少冗余简单样本，并过滤模糊或无信息量的低价值样本，显著提升数据效率。<br>
◆ 在六个空间推理基准上大幅提升Qwen3-VL-4B和Qwen3-VL-8B，所用训练样本比近期大规模精选数据集少一个数量级。<br>
◆ 在VSI-Bench上4B和8B模型分别获得9.9和6.8个绝对点提升，均超越众多强开源与闭源基线。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2605.06758">R$^3$L: Reasoning 3D Layouts from Relative Spatial Relations</a> · <a href="https://github.com/Neal2020GitHub/R3L">代码</a><p>论文针对多模态大模型推断相对空间关系不可靠、多跳推理中参考系变换误差累积导致语义与度量漂移的问题，提出R³L通用框架以提升3D布局生成中相对空间推理的可靠性与一致性。<br>
◆ 提出不变空间分解，打破耦合的关系链，减少多跳推理中的误差累积。<br>
◆ 设计一致空间想象机制，通过“想象—修正”循环促进推理的自一致性。<br>
◆ 引入支持性空间优化，利用全局到局部坐标重参数化简化姿态优化。<br>
◆ 在多种场景类型和指令下实验，R³L生成的布局在物理可行性和语义一致性上均优于现有方法。<br>
◆ 分析表明，解决参考系引起的不一致对于可靠的多跳相对空间推理至关重要。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2604.26261">Multiple Consistent 2D-3D Mappings for Robust Zero-Shot 3D Visual Grounding</a><p>本论文针对零样本3D视觉定位中开放词汇3D提案质量差和多视角推理空间冗余的问题，提出一致性驱动的MCM-VG框架，建立多重一致的2D-3D映射。<br>
◆ 方法核心是双向修正流程：2D基础模型提供语义与几何调整，3D结构约束视觉推理，而非被动依赖有缺陷的3D提案。<br>
◆ 语义对齐模块用于解决类别不匹配问题。<br>
◆ 实例修正模块通过VLM引导的反投影重建不准确的几何结构。<br>
◆ 视角蒸馏模块通过配对最优RGB帧与局部鸟瞰图消除冗余视角。<br>
◆ 在ScanRefer和Nr3D基准上验证有效性，ScanRefer上Acc@0.25达62.0%、Acc@0.5达53.6%，分别比基线SeqVLM提升6.4%和4.0%。</p></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43639">PointmapVLA: Scaling Robot Learning with Robot-Centric Pointmaps</a> · <a href="https://godnpeter.github.io/PointmapVLA-projectpage/">代码</a><p>PointmapVLA针对现有视觉语言动作模型因图像观测缺乏直接度量三维几何信息而难以精确操作的问题，提出首个以机器人中心点图进行大规模预训练的VLA模型，实现三维空间理解与机器人控制的联合学习。<br>
◆ 方法上，模型以机器人中心点图作为空间表征输入，弥补预训练VLM骨干缺乏点图理解先验的不足。<br>
◆ 预训练策略上，联合使用点图增强的机器人演示数据与三维空间视觉问答任务，在动作预测之外同时监督三维定位、度量定位与空间关系推理。<br>
◆ 数据构建上，建立了包含21.03万条机器人演示和1070万条三维空间VQA样本的点图配对语料库。<br>
◆ 仿真实验中，LIBERO达99.0%、LIBERO-Plus达92.4%、RoboCasa达78.2%，在LIBERO-Plus和RoboCasa上超越近期最先进的VLA与WAM方法。<br>
◆ 真实机器人操作中，在全部任务上优于所有对比基线，包括未见过的目标高度、光照和相机视角条件。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.44838">DASH: A Dual-Path Harness for Zero-Shot 3D Grounding with Small VLMs</a><details><summary>摘要</summary>论文针对小规模视觉语言模型在零样本3D视觉定位中性能落后于大模型或闭源模型的问题，提出DASH双路径评估与选择框架。它用同一个冻结VLM分别运行图像定位路径和3D候选比较路径，当两路结果不一致时再通过假设裁决让同一VLM对照场景图像比较原始决策假设，从而融合两类方法互补的错误模式。<br>
◆ 方法要点：双路径并行运行，图像路径覆盖任意可见目标，候选路径进行显式3D比较，二者共享冻结VLM，无需任务训练。<br>
◆ 方法要点：假设裁决机制在两路结果分歧时调用同一冻结VLM对照场景图像比较原始决策假设，实现轻量级结果选择。<br>
◆ 实验亮点：使用Qwen3.5-4B时在ScanRefer上超越MCM-VG（230B推理器）、在Nr3D上超越Z3D（235B）。<br>
◆ 实验亮点：相同Qwen3-VL-2B/4B/8B骨干下，ScanRefer Acc@0.25较Z3D和OTG提升4.5至8.8个点。<br>
◆ 实验亮点：扩展至Qwen3.5-27B时在ScanRefer达69.5%、Nr3D达70.3%，Nr3D为所有对比系统中最佳，ScanRefer与GPT-5.6、Gemini 3.8 Flash系统持平。<br>
◆ 效率亮点：直接路径与假设裁决仅增加不到12%的实例定位token开销，Qwen3-VL-8B下比Z3D仅多4%token。</details></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2611.06040">USI-Brain: Enhancing Underwater Spatial Intelligence via Spatial Data-Driven Vision-Language Modeling</a> · <a href="https://github.com/SKY-Zhu-91/USI-Brain">代码</a><details><summary>摘要</summary>论文针对水下散射、色偏与低能见度导致物体边界和几何线索模糊、现有水下资源对视觉语言模型监督碎片化的问题，提出空间数据引擎与USI-Brain模型。<br>
◆ 构建空间数据引擎，通过图像增强、二维与几何辅助问答生成及专家过滤，连接视觉外观与物体级几何，产出覆盖五类能力组的427万条问答对。<br>
◆ 提出水下先验引导校正器UPR，对视觉特征施加门控式修正，并与USI-Brain联合训练。<br>
◆ 发布USI-Bench基准，含6525条留出问答对和15项任务指标。<br>
◆ 在USI-Bench上，USI-Brain与USI-Brain+UPR较Qwen3-VL-8B-Instruct平均分别提升5.76和7.63分（百分制有符号差值）；消融显示几何辅助监督使深度与排序分别提升4.8和6.1分，UPR在同训练数据下使场景描述提升18.0分。<br>
◆ 在NautData、UWBench和MarineEval上，USI-Brain在32项指标中28项取得最佳或并列最佳，且评估均使用原始图像。</details></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2606.06891">Stream3D-VLM: Online 3D Spatial Understanding with Incremental Geometry Priors</a> · <a href="https://stream3d-vlm.github.io/">代码</a><details><summary>摘要</summary>本文针对现有3D大模型需离线完整场景观测的问题，提出Stream3D-VLM在线3D视觉语言模型，可从流式视频实时理解空间。<br>
◆ 采用基于LLM下一词预测的自回归流式控制建模，学习何时响应。<br>
◆ 设计轻量视觉-空间特征集成模块VSFI，增量注入时间对齐几何先验。<br>
◆ 提出即插即用几何自适应体素压缩模块GAVC，压缩视觉token以缓解长上下文解码开销。<br>
◆ 构建可扩展数据生成管线，产出超100万在线时空3D问答对及覆盖29项任务的基准。<br>
◆ 实验表明在在线与离线3D空间理解、推理和定位任务上显著优于专有及开源模型。</details></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2604.09201">CT-1: Vision-Language-Camera Models Transfer Spatial Reasoning Knowledge to Camera-Controllable Video Generation</a> · <a href="https://gulucaptain.github.io/Camera-Transformer-1/">代码</a><details><summary>摘要</summary>论文针对现有相机可控视频生成中文本提示控制不精确、依赖人工轨迹参数的问题，提出视觉-语言-相机模型CT-1，通过精确估计相机轨迹将空间推理知识迁移到视频生成中。<br>
◆ 方法上构建了基于视觉语言模块与扩散Transformer的CT-1模型，首次将空间推理能力引入相机轨迹估计。<br>
◆ 创新性地采用基于小波的频域正则化损失，有效学习复杂的相机轨迹分布。<br>
◆ 将估计轨迹集成到视频扩散模型中，实现符合用户意图的空间感知相机控制。<br>
◆ 设计了专门的数据整理流水线并构建CT-200K大规模数据集，包含超过4700万帧。<br>
◆ 实验表明该框架成功连接空间推理与视频合成，相机控制准确率较现有方法提升25.7%，生成视频忠实且高质量。</details></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2601.22228">Lost in Space? VLMs Know Spatial Relations but Lose Them Across Views</a><details><summary>摘要</summary>论文研究视觉语言模型能否从图像对完成相对相机位姿估计这一多视角空间推理任务，并将任务转化为离散语言分类，构建基于真实RGB-D帧的VRRPI-Bench和分离单一运动自由度的VRRPI-Diag诊断基准。<br>
◆ 人类（0.91）和LoFTR等几何流水线（0.99）能可靠解题，但最佳VLM仅达0.66，多数接近随机水平。<br>
◆ 强VLM在单图基准上接近满分，但一旦推理需跨视角便接近随机，说明差距不在基础空间能力。<br>
◆ 模型在源-目标反转下不稳定（最佳一致性仅59.7%），在单自由度简化设置中仍弱，尤其光学轴运动如roll和深度平移（GPT-5在roll上仅0.46）。<br>
◆ 这些失败定位了具体缺失能力：跨视角对应、视角一致推理和投影相机运动理解，使RCPE成为改进VLM多视角空间推理的针对性诊断工具。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45317">$η_0$-RL Towards General Embodied Intelligence</a><details><summary>摘要</summary>论文针对具身智能体跨任务、环境与机器人泛化难的问题，提出通用机器人使用智能体η₀-RL，基于Qwen3.8-27B纯用仿真强化学习与可验证奖励训练，不依赖人类演示。<br>
◆ 将物理操作视为通用智能体的原生领域，通过感知、代码与工具解决，而非专用策略。<br>
◆ 设计透明灵活的机器人环境并适配通用代码框架，配合自动轨迹与环境审计，使RL闭环编排模型原生推理、编码与控制先验。<br>
◆ 纯仿真训练将多模拟器成功率从11.2%提升至79.3%。<br>
◆ 零样本泛化到扰动、代码框架、未见模拟器及物理机器人平台，包括未见双臂具身。<br>
◆ 涌现物理自调试能力，并提升基座模型的通用空间推理与编码能力。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45237">SolidGeoGen: Advancing Multimodal Solid-Geometry and Spatial Reasoning through Verifiable Symbolic Generation</a><details><summary>摘要</summary>论文针对立体几何多模态数据稀缺且生成质量不足的问题，提出符号化生成框架SolidGeoGen，为多模态大模型的立体几何与空间推理提供可验证的高质量监督数据。<br>
◆ 方法要点：SolidGeoGen以符号化方式生成多样化立体几何题目，同步产出对齐图形、形式化表示和可验证推理链，保证数据内部一致，兼顾训练与评测需求。<br>
◆ 数据构建：基于该框架构建S²Bench基准，覆盖十类立体几何与空间推理任务、共2000题，并构建含10000例的S²Train训练语料。<br>
◆ 训练框架：提出VISTA，融合视觉结构信息与符号推理轨迹辅助训练。<br>
◆ 评测结果：S²Bench难度高，所有开源MLLM平均准确率低于30%，最强闭源模型仅达67.2%；VISTA在9B与27B规模上均显著提升S²Bench准确率。<br>
◆ 泛化验证：VISTA在多模态数学推理与空间智能等外部基准上取得一致增益，表明符号生成可为复杂多模态推理提供可扩展、可靠的监督。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45206">Benchmarking Zero-Shot RGB-Thermal Visual Grounding with Multimodal Large Language Models</a><details><summary>摘要</summary>本文针对多模态大模型在RGB-T视觉定位中的零样本能力缺乏系统评估的问题，构建了RGBT-ZeroShot-Bench基准，对76个视觉语言模型在三个数据集上进行大规模评测。<br>
◆ 评测涵盖通用MLLM与专用定位模型，在RefFLIR、RefM3FD和RefMFAD上分别测试RGB单模态、热红外单模态及RGB-T联合输入，且不做任何微调。<br>
◆ 采用统一评估协议，在验证集和测试集上报告Acc@0.5与Acc@0.7，并补充单GPU下RGB推理效率测量以保证公平可复现。<br>
◆ 结果显示部分模型零样本定位表现较强，但许多模型在挑战性场景下性能显著下降。<br>
◆ 热红外信息带来的增益因模型和数据集而异，暴露出跨模态迁移与融合方面的局限。<br>
◆ 研究为无监督RGB-T定位、更具挑战性的数据集构建及基于MLLM的算法设计提供了实证指导。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44750">Help or Hinder? View Preselection in VLM-Based Zero-Shot 3D Grounding</a><details><summary>摘要</summary>本文研究零样本3D视觉定位中查询相关视图预筛选对定位精度的影响是否取决于所用VLM，并提出Observe-Then-Ground（OTG）方法与受控评估协议。<br>
◆ OTG让VLM单次调用同时选图并做2D定位，后续分割、RGB-D提升与3D实例分配采用固定流程，仅改变输入给VLM的视图集合。<br>
◆ 在相同嵌套CLIP排序的Top-3/6/12/24输入下，密集Qwen3-VL检查点超过其最佳紧凑配置后精度随视图数增加而下降，而GPT-5.6与Gemini提升至Top-12并在Top-24基本稳定。<br>
◆ 从Top-6到Top-24，GPT和Gemini的净提升来自找回此前不可见目标，而所有密集Qwen检查点在已可见目标上的平均最终3D精度反而下降。<br>
◆ 对Qwen 4B、8B、32B，该退化主要源于2D框定位不准而非未选中含目标图像，且所选图像位于输入序列前三位置时定位更可靠，相关性排序可缓解退化。<br>
◆ 结论支持为较小VLM提供紧凑且按相关性排序的输入，并表明视图预筛选对定位精度的影响取决于所用VLM。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.38163">Litchi: A Multiscale Agentic Simulator for Physical AI</a><details><summary>摘要</summary>该论文针对物理AI仿真器在跨尺度任务中难以兼顾开放环境与精细物理交互的问题，提出第四代“智能体仿真器”范式及多尺度仿真平台Litchi，由编码智能体自动构建世界、添加物理、校准测量并开发策略。<br>
◆ 提出按机器人交互尺度与决策频率双轴设计的Litchi架构，松散对应System 2/1/0层级：Pangea面向室内外长时程空间推理与导航，Agora面向商场等移动操作，Forge面向工具使用与复杂材料工作单元。<br>
◆ 构建任务导向引擎LitchiCore（基于Warp），由人类专家提供智能体缺失的物理感知，编码智能体将其转化为可复用求解器组件，全过程记录以供人工与硬件核验。<br>
◆ 所有组件在决策层通过人工验证，真机测试这一更严格的控制层标准已覆盖首批任务。<br>
◆ 在75项以上任务中，需要新求解器的比例从68%降至24%，仿真训练的策略在留出真机试验中分别取得30/30、19/20和8/10的成功率。<br>
◆ 论文主张智能体仿真器将随人类交互持续进化，以远低于当前真机成本的方式闭合Real2Sim2Real循环。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2606.15476">FARM: Find Anything using Relational Spatial Memory</a><details><summary>摘要</summary>FARM针对物体密集环境中机器人按需查找特定物体实例的问题，提出一种基于关系空间记忆的实时检索方法，以支持语义、外观和空间谓词的联合查询。<br>
◆ 方法核心是实时构建开放词汇的对象级记忆，以5-10 Hz频率记录几何信息、视觉语言描述符和视角证据。<br>
◆ 查询时利用视觉语言模型解析查询并打分视觉证据，同时通过对象符号和关系谓词显式地支撑空间约束，比端到端帧历史或场景图推理更准确稳健。<br>
◆ 在涵盖67个室内外场景、面积15至15000平方米的44k语言查询实验中，Recall@5和Recall@10分别比先前方法提升164%和224%。<br>
◆ 最终VLM重排阶段将Accuracy@1提升35%，且系统可实时运行。<br>
◆ 在四足机器人上使用机载传感器与计算完成了闭环部署验证。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2606.11719">Ouroboros-Spatial: Closing the Data-Model Loop for Spatial Reasoning</a><details><summary>摘要</summary>论文针对多模态大模型空间推理训练中静态数据集效率低、样本难度与模型能力不匹配的问题，提出Ouroboros-Spatial自进化训练框架，让模型同时充当出题者与解题者形成数据-模型闭环。<br>
◆ 框架采用双角色设计：冻结的出题者根据3D场景元数据和原始视频帧生成空间问答对及可执行标注代码，可学习的解题者在接受的样本上微调。<br>
◆ 利用解题者对每个样本的预测置信度作为难度信号反馈给出题者，引导下一轮生成更匹配模型当前能力的问题，实现训练分布与模型能力协同进化。<br>
◆ 闭环机制减少冗余简单样本，并过滤模糊或无信息量的低价值样本，显著提升数据效率。<br>
◆ 在六个空间推理基准上大幅提升Qwen3-VL-4B和Qwen3-VL-8B，所用训练样本比近期大规模精选数据集少一个数量级。<br>
◆ 在VSI-Bench上4B和8B模型分别获得9.9和6.8个绝对点提升，均超越众多强开源与闭源基线。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2605.06758">R$^3$L: Reasoning 3D Layouts from Relative Spatial Relations</a> · <a href="https://github.com/Neal2020GitHub/R3L">代码</a><details><summary>摘要</summary>论文针对多模态大模型推断相对空间关系不可靠、多跳推理中参考系变换误差累积导致语义与度量漂移的问题，提出R³L通用框架以提升3D布局生成中相对空间推理的可靠性与一致性。<br>
◆ 提出不变空间分解，打破耦合的关系链，减少多跳推理中的误差累积。<br>
◆ 设计一致空间想象机制，通过“想象—修正”循环促进推理的自一致性。<br>
◆ 引入支持性空间优化，利用全局到局部坐标重参数化简化姿态优化。<br>
◆ 在多种场景类型和指令下实验，R³L生成的布局在物理可行性和语义一致性上均优于现有方法。<br>
◆ 分析表明，解决参考系引起的不一致对于可靠的多跳相对空间推理至关重要。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2604.26261">Multiple Consistent 2D-3D Mappings for Robust Zero-Shot 3D Visual Grounding</a><details><summary>摘要</summary>本论文针对零样本3D视觉定位中开放词汇3D提案质量差和多视角推理空间冗余的问题，提出一致性驱动的MCM-VG框架，建立多重一致的2D-3D映射。<br>
◆ 方法核心是双向修正流程：2D基础模型提供语义与几何调整，3D结构约束视觉推理，而非被动依赖有缺陷的3D提案。<br>
◆ 语义对齐模块用于解决类别不匹配问题。<br>
◆ 实例修正模块通过VLM引导的反投影重建不准确的几何结构。<br>
◆ 视角蒸馏模块通过配对最优RGB帧与局部鸟瞰图消除冗余视角。<br>
◆ 在ScanRefer和Nr3D基准上验证有效性，ScanRefer上Acc@0.25达62.0%、Acc@0.5达53.6%，分别比基线SeqVLM提升6.4%和4.0%。</details></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43639">PointmapVLA: Scaling Robot Learning with Robot-Centric Pointmaps</a> · <a href="https://godnpeter.github.io/PointmapVLA-projectpage/">代码</a><details><summary>摘要</summary>PointmapVLA针对现有视觉语言动作模型因图像观测缺乏直接度量三维几何信息而难以精确操作的问题，提出首个以机器人中心点图进行大规模预训练的VLA模型，实现三维空间理解与机器人控制的联合学习。<br>
◆ 方法上，模型以机器人中心点图作为空间表征输入，弥补预训练VLM骨干缺乏点图理解先验的不足。<br>
◆ 预训练策略上，联合使用点图增强的机器人演示数据与三维空间视觉问答任务，在动作预测之外同时监督三维定位、度量定位与空间关系推理。<br>
◆ 数据构建上，建立了包含21.03万条机器人演示和1070万条三维空间VQA样本的点图配对语料库。<br>
◆ 仿真实验中，LIBERO达99.0%、LIBERO-Plus达92.4%、RoboCasa达78.2%，在LIBERO-Plus和RoboCasa上超越近期最先进的VLA与WAM方法。<br>
◆ 真实机器人操作中，在全部任务上优于所有对比基线，包括未见过的目标高度、光照和相机视角条件。</details></td></tr>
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
<tr><td><a href='https://github.com/hku-mars/FAST_LIO'>FAST_LIO</a></td><td>5535</td><td>A computationally efficient and robust LiDAR-inert</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO2'>FAST-LIVO2</a></td><td>5017</td><td>FAST-LIVO2: Fast, Direct LiDAR-Inertial-Visual Odo</td></tr>
<tr><td><a href='https://github.com/hku-mars/r3live'>r3live</a></td><td>2502</td><td>A Robust, Real-time, RGB-colored, LiDAR-Inertial-V</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO'>FAST-LIVO</a></td><td>1668</td><td>A Fast and Tightly-coupled Sparse-Direct LiDAR-Ine</td></tr>
<tr><td><a href='https://github.com/hku-mars/loam_livox'>loam_livox</a></td><td>1635</td><td>A robust LiDAR Odometry and Mapping (LOAM) package</td></tr>
<tr><td><a href='https://github.com/hku-mars/LiDAR_IMU_Init'>LiDAR_IMU_Init</a></td><td>1569</td><td>[IROS2022] Robust Real-time LiDAR-inertial Initial</td></tr>
<tr><td><a href='https://github.com/hku-mars/Point-LIO'>Point-LIO</a></td><td>1415</td><td>Point-LIO</td></tr>
<tr><td><a href='https://github.com/hku-mars/livox_camera_calib'>livox_camera_calib</a></td><td>1331</td><td>This repository is used for automatic calibration </td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-Calib'>FAST-Calib</a></td><td>1178</td><td>A Handy Extrinsic Calibration Tool for LiDAR-camer</td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER'>SUPER</a></td><td>1156</td><td>SUPER</td></tr>
<tr><td><a href='https://github.com/hku-mars/BALM'>BALM</a></td><td>966</td><td>An efficient and consistent bundle adjustment for </td></tr>
<tr><td><a href='https://github.com/hku-mars/ikd-Tree'>ikd-Tree</a></td><td>822</td><td>This repository provides implementation of an incr</td></tr>
<tr><td><a href='https://github.com/hku-mars/r2live'>r2live</a></td><td>788</td><td>R2LIVE: A Robust, Real-time, LiDAR-Inertial-Visual</td></tr>
<tr><td><a href='https://github.com/hku-mars/STD'>STD</a></td><td>756</td><td>A 3D point cloud descriptor for place recognition</td></tr>
<tr><td><a href='https://github.com/hku-mars/ImMesh'>ImMesh</a></td><td>753</td><td>ImMesh: An Immediate LiDAR Localization and Meshin</td></tr>
<tr><td><a href='https://github.com/hku-mars/VoxelMap'>VoxelMap</a></td><td>742</td><td>一种高效的概率自适应体素映射方法，用于激光雷达里程计，提升定位精度和效率。</td></tr>
<tr><td><a href='https://github.com/hku-mars/Voxel-SLAM'>Voxel-SLAM</a></td><td>719</td><td>Voxel-SLAM</td></tr>
<tr><td><a href='https://github.com/hku-mars/M-detector'>M-detector</a></td><td>693</td><td>M-detector</td></tr>
<tr><td><a href='https://github.com/hku-mars/ROG-Map'>ROG-Map</a></td><td>649</td><td>ROG-Map</td></tr>
<tr><td><a href='https://github.com/hku-mars/mlcc'>mlcc</a></td><td>647</td><td>Fast and Accurate Extrinsic Calibration for Multip</td></tr>
<tr><td><a href='https://github.com/hku-mars/HBA'>HBA</a></td><td>633</td><td>[RAL 2023] A globally consistent LiDAR map optimiz</td></tr>
<tr><td><a href='https://github.com/hku-mars/MARSIM'>MARSIM</a></td><td>611</td><td>MARSIM是一款轻量级、点云逼真的LiDAR无人机模拟器。</td></tr>
<tr><td><a href='https://github.com/hku-mars/IKFoM'>IKFoM</a></td><td>575</td><td>A computationally efficient and convenient toolkit</td></tr>
<tr><td><a href='https://github.com/hku-mars/GS-SDF'>GS-SDF</a></td><td>558</td><td>[IROS 2025] LiDAR-Augmented Gaussian Splatting and</td></tr>
<tr><td><a href='https://github.com/hku-mars/LTAOM'>LTAOM</a></td><td>520</td><td>LTAOM</td></tr>
<tr><td><a href='https://github.com/hku-mars/LIV_handhold_2'>LIV_handhold_2</a></td><td>503</td><td>LIV-Eye: A Low-Cost LiDAR-Inertial-Visual Fusion 3</td></tr>
<tr><td><a href='https://github.com/hku-mars/Swarm-LIO2'>Swarm-LIO2</a></td><td>480</td><td>[T-RO 24] Swarm-LIO2: Decentralized, Efficient LiD</td></tr>
<tr><td><a href='https://github.com/hku-mars/btc_descriptor'>btc_descriptor</a></td><td>383</td><td>btc_descriptor</td></tr>
<tr><td><a href='https://github.com/hku-mars/D-Map'>D-Map</a></td><td>353</td><td>D-Map provides an efficient occupancy mapping appr</td></tr>
<tr><td><a href='https://github.com/hku-mars/DALIO'>DALIO</a></td><td>306</td><td>Degeneracy-Aware, Efficient LiDAR-Inertial Odometr</td></tr>
<tr><td><a href='https://github.com/hku-mars/UMI-3D'>UMI-3D</a></td><td>286</td><td>UMI-3D SLAM and Data Processing Pipeline: https://</td></tr>
<tr><td><a href='https://github.com/hku-mars/M2Mapping'>M2Mapping</a></td><td>275</td><td>[ICRA 2025] Neural Surface Reconstruction and Rend</td></tr>
<tr><td><a href='https://github.com/hku-mars/IPC'>IPC</a></td><td>260</td><td>Integrated Planning and Control for Quadrotor Navi</td></tr>
<tr><td><a href='https://github.com/hku-mars/SLAM-HKU-MaRS-LAB'>SLAM-HKU-MaRS-LAB</a></td><td>247</td><td>In this repository, we present our research works </td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER-Hardware'>SUPER-Hardware</a></td><td>238</td><td>SUPER-Hardware</td></tr>
<tr><td><a href='https://github.com/hku-mars/BDM'>BDM</a></td><td>238</td><td>Memory-Efficient Boundary Map for Large-Scale Occu</td></tr>
<tr><td><a href='https://github.com/hku-mars/dyn_small_obs_avoidance'>dyn_small_obs_avoidance</a></td><td>231</td><td>dyn_small_obs_avoidance</td></tr>
<tr><td><a href='https://github.com/hku-mars/decentralized_loam'>decentralized_loam</a></td><td>223</td><td>decentralized_loam</td></tr>
<tr><td><a href='https://github.com/hku-mars/LAMM'>LAMM</a></td><td>221</td><td>LAMM</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO-RS'>FAST-LIVO-RS</a></td><td>179</td><td>FAST-LIVO-RS 是一种考虑卷帘快门效应的激光雷达-惯性-视觉里程计系统。</td></tr>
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
<tr><td><a href='https://github.com/ethz-asl/maplab'>maplab</a></td><td>2899</td><td>A Modular and Multi-Modal Mapping Framework</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxblox'>voxblox</a></td><td>1697</td><td>A library for flexible voxel-based mapping, mainly</td></tr>
<tr><td><a href='https://github.com/ethz-asl/okvis'>okvis</a></td><td>1376</td><td>OKVIS: Open Keyframe-based Visual-Inertial SLAM.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/segmap'>segmap</a></td><td>1096</td><td>A map representation based on 3D segments </td></tr>
<tr><td><a href='https://github.com/ethz-asl/lidar_align'>lidar_align</a></td><td>1073</td><td>A simple method for finding the extrinsic calibrat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hfnet'>hfnet</a></td><td>889</td><td>From Coarse to Fine: Robust Hierarchical Localizat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_active_3d_planning'>mav_active_3d_planning</a></td><td>716</td><td>Modular framework for online informative path plan</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_trajectory_generation'>mav_trajectory_generation</a></td><td>678</td><td>Polynomial trajectory generation and optimization,</td></tr>
<tr><td><a href='https://github.com/ethz-asl/polygon_coverage_planning'>polygon_coverage_planning</a></td><td>672</td><td>Coverage planning in general polygons with holes.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/dynablox'>dynablox</a></td><td>630</td><td>Real-time detection of diverse dynamic objects in </td></tr>
<tr><td><a href='https://github.com/ethz-asl/aerial_mapper'>aerial_mapper</a></td><td>622</td><td>Real-time Dense Point Cloud, Digital Surface Map (</td></tr>
<tr><td><a href='https://github.com/ethz-asl/wavemap'>wavemap</a></td><td>585</td><td>Fast, efficient and accurate multi-resolution, mul</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_voxblox_planning'>mav_voxblox_planning</a></td><td>579</td><td>MAV planning tools using voxblox as the map repres</td></tr>
<tr><td><a href='https://github.com/ethz-asl/robust_point_cloud_registration'>robust_point_cloud_registration</a></td><td>571</td><td>Robust Point Cloud Registration Using Iterative Pr</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxgraph'>voxgraph</a></td><td>556</td><td>Voxblox-based Pose graph optimization</td></tr>
<tr><td><a href='https://github.com/ethz-asl/COIN-LIO'>COIN-LIO</a></td><td>530</td><td>🪙 COIN-LIO: Complementary Intensity-Augmented LiDA</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hand_eye_calibration'>hand_eye_calibration</a></td><td>521</td><td>Python tools to perform time-synchronization and h</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxblox-plusplus'>voxblox-plusplus</a></td><td>466</td><td>A volumetric object-level semantic mapping framewo</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_control_rw'>mav_control_rw</a></td><td>461</td><td>Control strategies for rotary wing Micro Aerial Ve</td></tr>
<tr><td><a href='https://github.com/ethz-asl/nbvplanner'>nbvplanner</a></td><td>455</td><td>A real-time capable exploration and inspection pat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/BIEVR-LIO'>BIEVR-LIO</a></td><td>396</td><td>[RSS 2026] 🦫 BIEVR-LIO: Robust LiDAR-Inertial Odom</td></tr>
<tr><td><a href='https://github.com/ethz-asl/panoptic_mapping'>panoptic_mapping</a></td><td>333</td><td>A flexible submap-based framework towards spatio-t</td></tr>
<tr><td><a href='https://github.com/ethz-asl/vgn'>vgn</a></td><td>313</td><td>Real-time 6 DOF grasp detection in clutter.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/okvis_ros'>okvis_ros</a></td><td>305</td><td>OKVIS: Open Keyframe-based Visual-Inertial SLAM (R</td></tr>
<tr><td><a href='https://github.com/ethz-asl/versavis'>versavis</a></td><td>296</td><td>An Open Versatile Multi-Camera Visual-Inertial Sen</td></tr>
<tr><td><a href='https://github.com/ethz-asl/image_undistort'>image_undistort</a></td><td>278</td><td>A compact package for undistorting images directly</td></tr>
<tr><td><a href='https://github.com/ethz-asl/kitti_to_rosbag'>kitti_to_rosbag</a></td><td>259</td><td>Dataset tools for working with the KITTI dataset r</td></tr>
<tr><td><a href='https://github.com/ethz-asl/laser_slam'>laser_slam</a></td><td>246</td><td>This package provides an end-to-end system to lase</td></tr>
<tr><td><a href='https://github.com/ethz-asl/glocal_exploration'>glocal_exploration</a></td><td>223</td><td>Efficient local and global exploration on submap c</td></tr>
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
<tr><td><a href='https://github.com/ethz-asl/active_grasp'>active_grasp</a></td><td>113</td><td>Closed-loop next-best view planning for grasp dete</td></tr>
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
