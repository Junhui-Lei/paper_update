![计算机视觉论文速递 · arXiv Daily](./docs/banner.svg)

更新于 2026.12.31 · [全部分组](./docs/archive.md) · [离线网页版](./docs/index.html) · [使用说明](./docs/README.md#浏览论文)

| 类别 | 论文分组 | 本页速览 | 完整收录 |
| --- | --- | ---: | ---: |
| **空间智能** | 三维重建 | [15 篇](#三维重建) | [查看全部 328 篇](./docs/topics/三维重建.md) |
| | 3D Grounding 与度量空间 | [15 篇](#3d-grounding-与度量空间) | [查看全部 156 篇](./docs/topics/3d-grounding-与度量空间.md) |
| | 空间记忆与语义地图 | [15 篇](#空间记忆与语义地图) | [查看全部 364 篇](./docs/topics/空间记忆与语义地图.md) |
| | 空间推理 | [15 篇](#空间推理) | [查看全部 448 篇](./docs/topics/空间推理.md) |
| **机器人导航** | VLN | [15 篇](#vln) | [查看全部 498 篇](./docs/topics/vln.md) |
| | 人形导航与感知行走 | [15 篇](#人形导航与感知行走) | [查看全部 114 篇](./docs/topics/人形导航与感知行走.md) |
| | 社交导航 | [15 篇](#社交导航) | [查看全部 180 篇](./docs/topics/社交导航.md) |
| **定位基础** | SLAM | [15 篇](#slam) | [查看全部 265 篇](./docs/topics/slam.md) |
| | 几何退化与可观测性 | [15 篇](#几何退化与可观测性) | [查看全部 53 篇](./docs/topics/几何退化与可观测性.md) |
| | 滤波一致性与过度自信 | [15 篇](#滤波一致性与过度自信) | [查看全部 17 篇](./docs/topics/滤波一致性与过度自信.md) |
| | 气压辅助导航与高度估计 | [15 篇](#气压辅助导航与高度估计) | [查看全部 36 篇](./docs/topics/气压辅助导航与高度估计.md) |

<details>
<summary><strong>展开全部摘要</strong> · 本页 165 篇</summary>

<p><strong>三维重建</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.48154">Roadside-Aided Drift Correction for Streaming Visual Reconstruction</a> · <a href="https://github.com/DarrenWong/rsi_recon">代码</a><p>论文针对车载视频实时流式三维重建在长距离城市行驶中尺度与航向误差累积导致地图漂移的问题，提出利用路侧激光雷达观测辅助校正漂移的方法。<br>
◆ 创新性地将标定后的路侧激光雷达车辆位置锚点与消费级GNSS定位及流式重建的相对运动融合，构建位置-偏航-尺度因子图进行联合优化。<br>
◆ 通过优化后的位姿与尺度将局部点云地图统一到共同地理坐标系中，实现漂移校正。<br>
◆ 在两条密集城市长序列上，该方法将原始流式重建的三维RMSE从119.15米和379.48米分别降至8.18米和11.81米。<br>
◆ 在较长序列上取得所有对比方法中最低误差，在较短序列上取得所有输出全程结果方法中最低误差。<br>
◆ 在距路侧站点50米范围内，路侧锚点使剩余误差分别降低74%和60%。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46116">Separating Look-Alike Places and Aligning Revisits in Feed-Forward 3D Reconstruction</a><p>论文针对重复布局环境中前馈三维重建易将相似但不同的地点合并、且难以对齐多次重访的问题，提出里程计引导的重建方法Odo3R。<br>
◆ 方法上，用冻结的前馈模型π³在连续帧的重叠窗口上估计视觉里程计，并通过共享帧将局部轨迹串联起来。<br>
◆ 设计可训练的位姿注入模块，将尺度归一化的相对里程计位姿融入稀疏关键帧的全局注意力中，使模型在一次前向传播中同时预测相机位姿和稠密点图。<br>
◆ 训练序列特意包含两类冲突场景：视觉相似但里程计判定分离的房间，以及里程计无法对齐的重访。<br>
◆ 提出并将在发布渲染训练酒店的同时发布HotelTwins基准，包含渲染与真实酒店数据，并在HM3D-Twins等基准上评测分离房间与对齐重访的联合成功率。<br>
◆ 在HotelTwins-Real上，Odo3R将基座模型π³的联合成功AUC从0.03提升到0.79，并可在Pi3X、VGGT和MapAnything等不同基座模型上泛化改进。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.45777">SurfInst-GS: Surface-Aligned Contrastive Instance Gaussian Splatting SLAM with Lightweight Semantic Purification and Multi-Plane Editing</a> · <a href="https://github.com/zhenzhongcao/SurfInst-GS">代码</a><p>本文针对开放词汇3D实例理解与可编辑SLAM中语言特征蒸馏内存开销大、跨边界特征渗漏及建图速度低的问题，提出解耦式RGB-D 3DGS SLAM框架SurfInst-GS，融合表面对齐实例建图、轻量语义净化与多平面编辑。<br>
◆ 在线建图约30 FPS，结合最小轴表面平坦度正则、紧凑12维单位球对比实例场与语义梯度高斯分裂，并以0.33秒闭式可见性提升完成实例映射。<br>
◆ 离线仅需4.07秒且无需多模态大模型，通过Top-3高清SigLIP2裁剪、双空间Z-score融合、亲和度合并与3D连通分量双边CRF实现语义净化。<br>
◆ 采用正交1-3支撑平面分解，支持2-3秒交互式多平面3DGS修复编辑。<br>
◆ 在Replica上取得37.37 dB PSNR、0.3219 Global-102 mIoU、55.13%单查询mAcc（综合第一，建图快约30倍）及96.57%空洞alpha填充率。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45434">Fast Active Reconstruction by Omnidirectional View</a> · <a href="https://github.com/Insta360-Research-Team/FAR">代码</a><p>本文针对现有透视相机主动重建需频繁调整视角、视野受限的问题，提出利用全景全向观测实现无人机快速主动三维重建的FAR闭环框架。<br>
◆ 提出球面射线适配器SRA，将同步相机位姿融入透视VGGT-Ω，实现具有跨窗口一致性的流式度量全景深度预测。<br>
◆ 设计自适应初始化机制，根据场景尺度自动配置规划参数，从而高效适应多样化环境探索。<br>
◆ 构建统一全景仿真平台，支持实时点云输出与标准化规划器接口，并建立含全景观测、精确位姿和真值几何的大规模基准。<br>
◆ 实验表明FAR在规划与重建上均优于现有方法；仅用RGB全景即达83.3%覆盖率和1017米平均路径，超过使用真值深度的MAGICIAN（79.4%，1400米）。<br>
◆ 仿真器、基准与模型已开源，支撑系统化评估与后续研究。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44390">CRISP-SLAM: Calibration-Free Rotation-Consistent Feed-Forward-Guided Monocular SLAM for Kilometer-Scale Driving</a><p>CRISP-SALM针对无标定单目SLAM在公里级驾驶中因系统性旋转偏差导致轨迹漂移的问题，提出用多视几何观测约束前馈视觉几何先验的无标定、旋转一致框架。<br>
◆ 利用网络深度过滤违反静态场景视差的运动车辆轨迹，并通过中值共识融合稠密几何、静态几何与神经旋转三路流以抑制交通离群值。<br>
◆ 构建统一因子图联合优化关键帧位姿、度量尺度、共享相机内参与系统性网络旋转偏差。<br>
◆ 针对平面运动中焦距误差与旋转偏差局部耦合的问题，仅在回环提供充分全局几何信息时精化相机内参。<br>
◆ 在约160公里公开基准与真实驾驶路线上无先验标定评估，KITTI平均RMSE达2.17米、KITTI-360达8.62米，较最强基线分别降低69%和74%。<br>
◆ 在11条真实驾驶路线上几何平均误差较最强基线降低54%，全面超越现有几何与2.17米级前馈SLAM方法。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41688">ActMVS++: Online Monocular Active Reconstruction with Accurate Pose Estimation and Hierarchical Planning</a><p>ActMVS++针对无人机在未知环境中单目主动重建时面临里程计漂移、传感器噪声和传感载荷受限的问题，提出了一种在线单目主动重建系统，联合进行位姿估计、运动规划与三维建图。<br>
◆ 系统分离导航与重建位姿流：机载里程计支持度量飞行控制和航点执行，重建位姿由双视图几何初始化并基于高斯地图优化。<br>
◆ 采用分层规划器协调全局场景遍历与局部下一最佳视图搜索，并通过视图因子图选择共视参考用于多视图立体深度估计和增量地图更新。<br>
◆ 在Replica的两种模拟里程计漂移水平下，ActMVS++均优于三个对比的主动重建基线。<br>
◆ AirSim实验验证了位姿估计与规划设计在真实里程计条件下的有效性。<br>
◆ 真实无人机实验进一步证明了完整在线闭环系统用于室内单目重建的可行性。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41679">PACE: Proxy-Assisted Continuous Exploration for UAV Active Scene Reconstruction</a><p>本文针对无人机主动重建中顺序建图规划执行中断采集、单纯高效探索又导致覆盖缺口和多视角约束不足的问题，提出PACE框架，将高效连续探索与异步重建反馈统一起来。<br>
◆ 提出路线条件视角增强机制，在运动预算内权衡边际覆盖增益与插入成本，选择性补充路线以填补空间缺口。<br>
◆ 设计轻量级局部高斯代理，通过额外监督带来的留出几何改进评估区域观测需求，实现异步反馈引导视角与轨迹调整，且不阻塞重规划和飞行。<br>
◆ 采集的RGB-D图像与相机位姿用于离线优化2D高斯泼溅模型以获高保真重建。<br>
◆ 在Replica和自建大规模室内基准ActAirsim上，PACE在同等总时间预算下显著缩短在线采集时间，同时提升覆盖率和渲染质量。<br>
◆ 真实无人机实验验证了该连续采集流水线的实际可行性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41122">HyViGS-SLAM: Hybrid Gaussian Splatting SLAM with Classical Visual-Inertial Estimation and Geometric Foundation Model</a> · <a href="https://geneta2580.github.io/HyViGS-SLAM.io/">代码</a><p>本文针对GS-SLAM在定位精度、渲染质量与计算效率之间难以平衡的问题，提出HyViGS-SLAM，将经典视觉惯性估计与几何基础模型以异步架构结合。<br>
◆ 采用异步架构：经典视觉惯性估计器实时输出位姿，几何基础模型通过前馈推理提供稠密几何先验，避免学习式稠密视觉估计的高计算开销。<br>
◆ 高斯建图器利用上述几何先验增量式构建并优化地图，弥补经典稀疏SLAM几何先验不足的缺陷。<br>
◆ 在建图效率上，将高斯地图扩展与优化组织为批次级处理，并将密度控制与优化迭代次数解耦。<br>
◆ 在多个真实数据集上取得有竞争力的定位精度与高质量渲染，同时降低计算与内存需求。<br>
◆ 在ORI序列R03-R05上，帧率达VINGS-Mono和VIGS-SLAM的2.36至3.02倍，峰值GPU内存占用降低57.9%至71.8%。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36944">VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction</a><p>本文针对VGGT等前馈三维重建模型在长序列上因密集跨帧注意力导致的高开销、长程几何不一致和尺度漂移问题，提出免训练的VGGT-Confluence框架，利用参考帧Token引导选择性跨窗口通信。<br>
◆ 通过分析发现VGGT存在“帧汇”现象，即参考帧的Camera与Register Token在跨帧注意力中单位Token受关注度显著偏高且各注意力头差异明显。<br>
◆ 方法在每个窗口的每个全局注意力层选择互补支持窗口，并自适应控制各注意力头对远端参考Token和Patch Token的访问。<br>
◆ 进一步由稀疏采样帧构建参考重建层级，在逐渐增长的时间跨度上约束窗口间相对尺度。<br>
◆ 在室内与驾驶基准上取得最优长序列跟踪与重建结果，如KITTI Odometry平均ATE RMSE 15.891米，1000帧ScanNet-50上ATE 0.131米、Chamfer距离0.373米。<br>
◆ 在KITTI前三段各1000帧上，相比VGGT-Long运行时间降低21.6%，相比VGGT*峰值GPU显存降低66.2%。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.35513">Driving-LRM: 4D Large Reconstruction Model for Driving Scenes</a> · <a href="https://driving-lrm.github.io/">代码</a><p>本文针对真实驾驶数据中复杂运动动态、多样场景外观与稀疏传感器观测导致高保真驾驶仿真难以实现的问题，提出Driving-LRM，一个面向驾驶场景的4D大重建模型，核心是时空BEV解码器。<br>
◆ 该解码器将多视图token提升为逐时间步的体素体积，实现从2D观测到3D时空表示的转换。<br>
◆ 通过以patch为中心的查询，结合多尺度时间交叉注意力和帧级空间交叉注意力进行精细化特征融合。<br>
◆ 采用前馈式重建范式，可直接将真实世界视频序列转换为可靠且时间连贯的3D表示，无需逐场景优化。<br>
◆ 为高保真驾驶仿真和自动驾驶感知、规划与策略学习提供了可扩展的时空一致渲染基础，有助于缩小sim-to-real差距。<br>
◆ 方法兼顾复杂运动动态与多样场景外观，在稀疏观测条件下仍能保持时空一致性，支撑规模化仿真数据生成。</p></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.33696">MPGS-SLAM: Robust Metric Gaussian Splatting SLAM from a Single Plenoptic Camera</a><p>本文针对单目SLAM缺乏度量尺度、现有聚焦式光场相机系统仅停留在稀疏里程计且高斯泼溅SLAM无法从单相机获得度量尺度的问题，提出首个面向单聚焦光场相机的在线度量高斯泼溅SLAM系统MPGS-SLAM。<br>
◆ 将光场解码深度引入度量光束法平差，构建以深度为度量锚点的学习式稠密BA，使位姿与地图在各阶段均具度量尺度，并用每关键帧单尺度抑制深度误差对轨迹的扭曲。<br>
◆ 按结构而非噪声对深度误差分层建模：每相机一次性标定的系统偏差、在线度量尺度对齐消除的逐帧尺度误差（保留先验绝对尺度）、以及作为权重的逐像素噪声。<br>
◆ 采用带保护的光束法平差步骤，在快速运动和低纹理路段保持跟踪稳定。<br>
◆ 在LiFMCR上度量轨迹误差从PRISM-VO的84.86 mm降至7.06 mm，困难序列从413.97 mm降至11.55 mm，并在SSPVO数据集上有效迁移。<br>
◆ 提出首个可用参考深度传感器评估光场SLAM地图深度的数据集LiFLab，在其四段记录上取得最低轨迹误差和无缩放最低深度误差。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30703">MiND-SLAM: A Microcontroller-deployable Neural Dense SLAM</a><p>MiND-SLAM首次实现了完全在超低功耗微控制器上运行的神经稠密SLAM系统，解决了现有神经SLAM算法依赖高算力GPU且内存占用高达数GB而无法部署于资源受限设备的问题，其方法是在Co-SLAM基础上进行面向MCU的系统性重构。<br>
◆ 提出高效关键帧选择与像素采样策略，大幅降低冗余计算与存储开销。<br>
◆ 采用无反向传播的位姿精化方法，避免MCU难以承受的梯度计算负担。<br>
◆ 引入量化感知学习，使网络参数能在低比特精度下保持地图表示质量。<br>
◆ 在TUM RGB-D、Replica和Synthetic数据集上，内存占用最多降低437倍，每帧运算量最多减少417倍，轨迹误差最坏仅从0.9厘米增至2.2厘米（Replica），地图误差最坏从2.7厘米增至4.6厘米（Synthetic）。<br>
◆ 部署于GWT GAP9微控制器后以1.9帧/秒运行，功耗仅56毫瓦，功耗包络比NVIDIA RTX4080 GPU峰值小5700倍，为资源受限机器人与电池供电嵌入式系统开辟了新方向。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28172">CrossViewReasoner: Spatial Reasoning for Active Perception</a><p>论文针对跨视角主动感知中现有方法仅对固定图像集推理、缺乏主动补充观测证据的问题，提出CrossViewReasoner框架，通过层次化问答数据集CrossView3D学习跨视角空间推理，并将其迁移到主动感知任务。<br>
◆ 构建CrossView3D数据集，在局部视觉结构、跨视角物理实体关联和全局空间关系三个层次提供监督信号。<br>
◆ 在CrossView3D上微调视觉语言模型，仅通过任务特定提示将空间推理能力迁移至主动感知，无需额外的视点规划监督或任务特定参数更新。<br>
◆ 研究跨视角主动定位与主动重建两个下游任务，模型可选择或预测额外视点以改进相对位姿估计，并反复获取信息量大的观测以提升场景覆盖与重建质量。<br>
◆ 在独立SpatialUAV基准上验证了所学空间推理能力的迁移效果。<br>
◆ 通过多种几何位姿估计器、CARLA仿真和真实校园场景的实验表明，同一微调VLM可指导不同视点规划接口和序列观测获取。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2608.02304">Ergodic Trajectory Optimization for Active Scene Reconstruction</a> · <a href="https://github.com/spikelab-jhu/trace-active-reconstruction">代码</a><p>本文针对主动场景重建中贪心下一最佳视角方法因短视规划导致效率低下的问题,提出基于遍历性覆盖的全局轨迹优化框架TRACE。<br>
◆ 将主动重建重新建模为遍历性覆盖问题,使传感器轨迹的时间平均空间统计量匹配由地图导出的目标信息分布,实现全局结构感知的路径规划。<br>
◆ 在线从地图的不确定性与可见性中推导目标信息分布,让规划器动态响应建图状态变化。<br>
◆ 提出核遍历性水平规划器,结合梯度流与足迹消减机制,生成长视域且信息高效的轨迹。<br>
◆ 打通建图与轨迹优化的闭环,避免感知资源在视点间转移过程中的浪费。<br>
在Replica数据集上,TRACE相比NBV基线在PSNR上提升1.5 dB,验证了所提方法的有效性。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26849">LORE: Streaming 3D Reconstruction with Local Recurrent Memory</a> · <a href="https://embodiedvision.github.io/lore/">代码</a><p>LORE针对移动机器人在连续观测流中进行有界计算与内存的流式三维重建时，循环几何模型长期轨迹易漂移的问题，提出用局部几何监督将循环状态训练为以观察者为中心的工作记忆。<br>
◆ 方法要点：重新思考循环状态应保留什么，利用局部几何监督训练循环状态作为观察者中心的工作记忆，而非依赖额外内存管理模块或特殊更新规则。<br>
◆ 创新点：证明该状态会随相机移动隐式重新锚定，保留附近几何并逐渐遗忘离开视野的区域。<br>
◆ 实验结果表明：在长时程预测精度上优于先前的循环方法，且无需增加内存管理模块或专用更新规则。</p></td></tr>
</tbody>
</table>

<p><strong>3D Grounding 与度量空间</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47983">Does Zooming In Move the Camera? Testing the Focal-Length Invariance of Metric Spatial Answers in Vision-Language Models</a><p>本文针对视觉语言模型在度量空间问题上是否受焦距影响的疑问，提出无需标签的“变焦测试”来检验裁剪缩放下的尺度不变性。<br>
◆ 方法利用裁剪放大等效于长焦拍摄的几何不变性，在真实深度图上标记点，比较模型对全图和不同缩放裁剪的距离答案漂移。<br>
◆ 测试六个开源模型发现，所有模型在放大裁剪上系统性低估相机距离，而相对深度判断准确率基本不变。<br>
◆ 提示视野信息、以原焦距显示裁剪或显式推理均无法消除漂移，用已知缩放因子事后重缩放只能部分修正。<br>
◆ 基于该测试无需标签的特点，作者提出变焦自蒸馏微调，让模型在裁剪图上输出自己的全图答案，无需距离标签。<br>
◆ 四个模型经此微调后漂移基本消除且放大图准确率提升，另两个模型漂移消失主要因其答案多样性下降。</p></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47971">Game as Environment: Advancing Spatial Reasoning in VLMs with a 3D Open-World Game</a><p>论文针对视觉语言模型在三维空间推理中缺乏可扩展精确几何真值数据的问题，提出以3D开放世界游戏作为可验证、低成本的环境范式，并构建仅用CPU的Minecraft数据引擎。<br>
◆ 该引擎集成程序化三维世界构建、精确几何与可见性提取、空间VQA合成及质量校验，可生成50万条游戏样本。<br>
◆ 在六个基准上，50万游戏样本使7B/8B模型提升12.8至15.5个百分点且无退化，平均超过未调优的72B模型和同骨干专家模型。<br>
◆ 准确率从1万到50万样本呈对数线性增长，更大骨干斜率更陡、迁移更强；消融表明迁移主要依赖粗粒度三维布局、遮挡结构和多视图几何而非纹理。<br>
◆ 联合训练中游戏数据充当几何倍增器，将MindCube提升至85.0%，并增加场景多样性以缓解室内模拟器过拟合，在SAT-Real上达83.7%。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.44838">DASH: A Dual-Path Harness for Zero-Shot 3D Grounding with Small VLMs</a><p>论文针对小规模视觉语言模型在零样本3D视觉定位中性能落后于大模型或闭源模型的问题，提出DASH双路径评估与选择框架。它用同一个冻结VLM分别运行图像定位路径和3D候选比较路径，当两路结果不一致时再通过假设裁决让同一VLM对照场景图像比较原始决策假设，从而融合两类方法互补的错误模式。<br>
◆ 方法要点：双路径并行运行，图像路径覆盖任意可见目标，候选路径进行显式3D比较，二者共享冻结VLM，无需任务训练。<br>
◆ 方法要点：假设裁决机制在两路结果分歧时调用同一冻结VLM对照场景图像比较原始决策假设，实现轻量级结果选择。<br>
◆ 实验亮点：使用Qwen3.5-4B时在ScanRefer上超越MCM-VG（230B推理器）、在Nr3D上超越Z3D（235B）。<br>
◆ 实验亮点：相同Qwen3-VL-2B/4B/8B骨干下，ScanRefer Acc@0.25较Z3D和OTG提升4.5至8.8个点。<br>
◆ 实验亮点：扩展至Qwen3.5-27B时在ScanRefer达69.5%、Nr3D达70.3%，Nr3D为所有对比系统中最佳，ScanRefer与GPT-5.6、Gemini 3.8 Flash系统持平。<br>
◆ 效率亮点：直接路径与假设裁决仅增加不到12%的实例定位token开销，Qwen3-VL-8B下比Z3D仅多4%token。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44750">Help or Hinder? View Preselection in VLM-Based Zero-Shot 3D Grounding</a><p>本文研究零样本3D视觉定位中查询相关视图预筛选对定位精度的影响是否取决于所用VLM，并提出Observe-Then-Ground（OTG）方法与受控评估协议。<br>
◆ OTG让VLM单次调用同时选图并做2D定位，后续分割、RGB-D提升与3D实例分配采用固定流程，仅改变输入给VLM的视图集合。<br>
◆ 在相同嵌套CLIP排序的Top-3/6/12/24输入下，密集Qwen3-VL检查点超过其最佳紧凑配置后精度随视图数增加而下降，而GPT-5.6与Gemini提升至Top-12并在Top-24基本稳定。<br>
◆ 从Top-6到Top-24，GPT和Gemini的净提升来自找回此前不可见目标，而所有密集Qwen检查点在已可见目标上的平均最终3D精度反而下降。<br>
◆ 对Qwen 4B、8B、32B，该退化主要源于2D框定位不准而非未选中含目标图像，且所选图像位于输入序列前三位置时定位更可靠，相关性排序可缓解退化。<br>
◆ 结论支持为较小VLM提供紧凑且按相关性排序的输入，并表明视图预筛选对定位精度的影响取决于所用VLM。</p></td></tr>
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
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43410">Human-Scene Graph: Agentic Body-Aware Spatial Reasoning</a> · <a href="https://mirapurkrabek.github.io/human-scene-graph/">代码</a><p>论文针对具身智能助手需理解人体与场景时序度量关系的问题，提出首个基于真实长视频的身体感知度量空间推理基准Human-Scene QA 5K及持久度量记忆框架HSG。<br>
◆ 基准涵盖静态几何、动态人体-场景关系及指定几何编辑，答案来自真值标注并以数值容差确定性评分而非LLM评判。<br>
◆ HSG构建对象与关节化身体的持久度量记忆，冻结的视觉语言模型通过几何工具查询该记忆。<br>
◆ HSG无需微调即可显著提升各评估VLM，GPT-5.6 Luna准确率从帧检索的20.2%提升至30.0%。<br>
◆ 压缩机制使HSG随录制时长增长仍保持紧凑，并保留大部分推理精度。<br>
◆ 真值消融表明感知与对象定位是主要性能瓶颈，该基准为度量人体-场景推理提供测试平台。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41456">One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction</a><p>论文针对流式视频空间推理与三维重建长期分离的问题，提出原生多模态大模型Uspace，在单次因果前向中统一完成空间问答与在线几何重建。<br>
◆ 方法核心是让MLLM自身充当在线3D重建器：预测头直接从隐藏状态解码逐帧稠密深度与相机位姿，无需外部几何模块，同一状态同时用于回答空间问题并决定何时响应。<br>
◆ 针对标准ViT逐帧独立处理难以建立跨帧对应的问题，提出StreamLink，在视觉编码器早期加入时序建模，使每帧在进入LLM前与历史帧建立关联。<br>
◆ 训练采用几何与空间指令混合数据，并发现几何监督反过来提升空间推理能力，体现两项任务的相互促进。<br>
◆ 实验上Uspace-4B在Co3Dv2位姿上与流式重建模型CUT3R相当，在KITTI视频深度上超越它，同一权重在VSI-Bench达74.2，为对比空间MLLM中最佳。<br>
◆ 在Stream3D-Bench上答案时机准确率达96.1%，单GPU每帧处理约33毫秒，表明重建与推理可由单一简洁MLLM共同承担。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39846">Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space</a><p>本文提出Spatial Coding First Exam基准，旨在评估视觉语言模型在度量空间中的原生空间编码能力，通过将真实场景重建为可执行3D程序来联合评测几何、语义与视觉保真度。<br>
◆ 基准覆盖驾驶、室内和桌面三类环境，要求模型从单张未标定RGB图像重建场景并输出可执行3D程序。<br>
◆ 实验显示GPT-6.3 Astra在六个数据集上的宏观平均AbsRel和δ1指标均优于五个专用深度模型。<br>
◆ 通过Sim2Sim2Sim与Real2Sim2Real实验验证空间编码的实际价值，深度辅助重建可降低几何误差并提升下游任务成功率。<br>
◆ Real2Sim2Real证明在重建场景中规划的轨迹能成功迁移到真实机器人操作任务。<br>
◆ 结果凸显度量尺度空间编码对空间理解与具身智能的重要性。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2609.29073">Seeing Is Not Measuring: Tool-Augmented Metric Spatial Reasoning for Vision-Language Models</a><p>本文针对视觉语言模型能描述场景却难以推理绝对距离、物理尺寸和自我中心方向等度量三维结构的问题，提出一个模块化、与预测器无关的工具增强框架，为小型VLM配备三维目标检测、度量深度估计及距离/尺寸/方位确定性求解器等几何工具。<br>
◆ 方法上，每个目标在其最佳视角的相机坐标系中检测，工具利用该帧位姿将所有检测提升到统一世界坐标系，把度量计算从模型权重转移到显式求解器。<br>
◆ 在ReVSI-Bench四项任务中的三项取得大幅提升：绝对距离MRA从0.46升至0.74，相对距离从39.1%升至67.4%，相对方向从低于随机的25.9%升至73.4%。<br>
◆ 由于检测器可替换，对比真实检测器与真值框可将感知误差与推理误差分离，编排开销仅0.03 MRA。<br>
◆ 物体尺寸受限于检测器：工具在真值框上接近精确（0.97），但最佳真实检测器仅略优于无工具基线（0.61对0.58），因尺寸直接读取自单目检测器易错的框范围。<br>
◆ 无需预设流程，模型能自行正确排序调用工具，在四项任务中的三项上与脚本化流水线持平。</p></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.32974">Free-RUA: Training-Free Robotic Manipulation via Action-Conditioned 3D Grounding</a><p>针对现有VLM仅擅长2D视觉定位、难以直接确定机器人3D夹爪位置且依赖高成本后训练或重复视觉查询的问题，Free-RUA提出一种免训练的动作条件3D定位机器人操作智能体。<br>
◆ 方法核心是冻结VLM预测动作、目标与几何类别，由控制器据此决定检查目标、细化图像点或使用深度信息。<br>
◆ 控制器对测得的表面点施加偏移以计算3D路点，并利用执行反馈进行调整。<br>
◆ 在LIBERO上，Free-RUA配合Qwen3.8-27B取得与强后训练智能体相当的成功率，同时平均回合时间减少31.7%。<br>
◆ 在LIBERO-PRO Object上，Free-RUA配合Qwen与InternVL均达到至少80%成功率且无需额外适配。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2609.01059">Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models</a><p>论文针对视觉语言模型在动态三维空间推理中因过度依赖平滑轨迹先验而出现的运动学坍塌问题，提出Dyn-3D基准与TempoVista框架以显式建模相机自运动并消除尺度歧义。<br>
◆ 首次定义并揭示“运动学坍塌”现象，指出自然视频中的虚假视觉-运动关联与缺乏物理监督是模型在大位移下空间推理失效的根源。<br>
◆ 构建Dyn-3D基准，利用反事实三维渲染严格解耦视觉变化与真实运动学属性，为自运动感知提供可控且可量化的评测环境。<br>
◆ 提出TempoVista框架及Kinematic-GSPO算法，将度量级物理真值嵌入策略优化，使视觉表征在三维空间中显式落地。<br>
◆ 实验表明该方法显著提升运动估计精度与空间推理鲁棒性，验证相机动力学可作为有效的几何校准信号。<br>
◆ 核心创新在于将物理监督引入策略优化过程，从评测基准与训练算法两方面系统解决自运动歧义问题。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2603.17980">Feeling the Space: Egomotion-Aware Video Representation for Efficient and Accurate 3D Scene Understanding</a><p>本文针对多模态大模型在3D场景理解中依赖昂贵3D表示或缺乏物理尺度 grounding 的问题，提出引入IMU自运动模态的 Motion-MLLM 框架。<br>
◆ 提出级联运动-视觉关键帧过滤模块，联合IMU数据与视觉特征高效筛选稀疏但具代表性的关键帧。<br>
◆ 设计非对称跨模态融合模块，以运动token为中介将自运动线索与跨帧视觉上下文注入视觉表示。<br>
◆ 通过将视觉内容锚定于物理自运动轨迹，使模型能够推理绝对尺度与场景空间关系。<br>
◆ 在多项3D场景理解与空间推理任务上显著提升，与基于视频帧和显式3D数据的SOTA方法相比保持竞争力精度。<br>
◆ 运行速度分别提升1.30倍和1.61倍，兼顾效率与准确性。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28172">CrossViewReasoner: Spatial Reasoning for Active Perception</a><p>论文针对跨视角主动感知中现有方法仅对固定图像集推理、缺乏主动补充观测证据的问题，提出CrossViewReasoner框架，通过层次化问答数据集CrossView3D学习跨视角空间推理，并将其迁移到主动感知任务。<br>
◆ 构建CrossView3D数据集，在局部视觉结构、跨视角物理实体关联和全局空间关系三个层次提供监督信号。<br>
◆ 在CrossView3D上微调视觉语言模型，仅通过任务特定提示将空间推理能力迁移至主动感知，无需额外的视点规划监督或任务特定参数更新。<br>
◆ 研究跨视角主动定位与主动重建两个下游任务，模型可选择或预测额外视点以改进相对位姿估计，并反复获取信息量大的观测以提升场景覆盖与重建质量。<br>
◆ 在独立SpatialUAV基准上验证了所学空间推理能力的迁移效果。<br>
◆ 通过多种几何位姿估计器、CARLA仿真和真实校园场景的实验表明，同一微调VLM可指导不同视点规划接口和序列观测获取。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2605.15876">DepthVLM: Unlocking Dense Metric Depth Estimation in VLMs</a> · <a href="https://depthvlm.github.io/">代码</a><p>针对视觉语言模型仅靠文本监督难以恢复稠密几何、现有方法存在误差累积或推理低效的问题，本文提出DepthVLM框架，将单个VLM转化为原生稠密几何预测器并保留其多模态能力。<br>
◆ 在LLM主干上附加轻量级深度头，采用统一的视觉-文本监督范式和两阶段训练策略，单次前向即可同时输出全分辨率深度图与语言结果。<br>
◆ 无需从外部视觉模型蒸馏几何，避免了误差累积，也克服了逐像素查询低效和token级输出粗糙的局限。<br>
◆ 提出统一的室内外度量深度基准，并以VLM兼容格式呈现。<br>
◆ 实验显示DepthVLM显著优于现有VLM且推理更高效，超越领先的纯视觉模型，并提升了复杂3D空间推理能力。</p></td></tr>
</tbody>
</table>

<p><strong>空间记忆与语义地图</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.37020">Situating Memory for Embodied Navigation</a><p>本文针对具身导航中记忆型智能体失败时究竟是缺乏知识还是未能运用知识的问题，提出SCOPE诊断框架，在64个室内场景的128项任务上进行系统分析。<br>
◆ SCOPE通过固定策略与执行、仅变化场景与情节记忆，并注入真实场景知识，发现智能体仍在35项任务上失败。<br>
◆ 将失败与智能体记录及独立场景证据对比后，24/35的失败可归因于自身或目标定位错误，或记忆地点与当前视角匹配错误。<br>
◆ 在诊断决策点施加单次针对性纠正可完成35项失败任务中的15项，而匹配的虚假干预仅完成5项。<br>
◆ 每个决策点提供真实出口线索使两次运行共增加19项完成，并使路线更直接；据此提出经验骨架记忆ESM，帮助智能体识别来路。<br>
◆ 在与Mem2Ego相同几何输入下，ESM的定位或匹配失败为13次（Mem2Ego为29次）；在实体机器人上ESM完成20项任务中的12项（结构化情节记忆为8项），包括返回起始办公室。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2606.15476">FARM: Find Anything using Relational Spatial Memory</a><p>FARM针对物体密集环境中机器人按需查找特定物体实例的问题，提出一种基于关系空间记忆的实时检索方法，以支持语义、外观和空间谓词的联合查询。<br>
◆ 方法核心是实时构建开放词汇的对象级记忆，以5-10 Hz频率记录几何信息、视觉语言描述符和视角证据。<br>
◆ 查询时利用视觉语言模型解析查询并打分视觉证据，同时通过对象符号和关系谓词显式地支撑空间约束，比端到端帧历史或场景图推理更准确稳健。<br>
◆ 在涵盖67个室内外场景、面积15至15000平方米的44k语言查询实验中，Recall@5和Recall@10分别比先前方法提升164%和224%。<br>
◆ 最终VLM重排阶段将Accuracy@1提升35%，且系统可实时运行。<br>
◆ 在四足机器人上使用机载传感器与计算完成了闭环部署验证。</p></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43410">Human-Scene Graph: Agentic Body-Aware Spatial Reasoning</a> · <a href="https://mirapurkrabek.github.io/human-scene-graph/">代码</a><p>论文针对具身智能助手需理解人体与场景时序度量关系的问题，提出首个基于真实长视频的身体感知度量空间推理基准Human-Scene QA 5K及持久度量记忆框架HSG。<br>
◆ 基准涵盖静态几何、动态人体-场景关系及指定几何编辑，答案来自真值标注并以数值容差确定性评分而非LLM评判。<br>
◆ HSG构建对象与关节化身体的持久度量记忆，冻结的视觉语言模型通过几何工具查询该记忆。<br>
◆ HSG无需微调即可显著提升各评估VLM，GPT-5.6 Luna准确率从帧检索的20.2%提升至30.0%。<br>
◆ 压缩机制使HSG随录制时长增长仍保持紧凑，并保留大部分推理精度。<br>
◆ 真值消融表明感知与对象定位是主要性能瓶颈，该基准为度量人体-场景推理提供测试平台。</p></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2512.03044">Video2Act: A Dual-Rate Video Diffusion Policy with Hierarchical Spatio-Temporal Memory</a><p>针对现有视觉-语言-动作策略单一时间尺度难以兼顾精细控制与长程推理的问题，本文提出双速率视频扩散策略Video2Act，利用时间一致的视频扩散特征组织视觉历史。<br>
◆ 引入短期空间记忆（SSM），面向高分辨率近期观测，实现精确空间定位与局部状态估计。<br>
◆ 引入长期运动记忆（LMM），通过长期聚合捕获长程时间上下文与运动交互历史。<br>
◆ 两种记忆以不同更新频率维护，并通过前缀-后缀联合自注意力与动作专家融合，兼顾闭环控制效率与长期时序信息。<br>
◆ 在50个RoboTwin仿真任务和6个真实机器人操作任务上验证，平均成功率分别较竞争基线提升10.64%和15.00%。<br>
◆ 整体实现了性能与效率的良好权衡，证明双速率分层时空记忆对鲁棒机器人操作的有效性。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41628">Khronos-2: Lifelong Spatio-Temporal Metric-Semantic SLAM with Bounded Memory</a><p>Khronos-2针对动态环境中长期时空度量语义SLAM地图随运行时间无限增长的问题，提出将地图规模约束于场景空间范围而非运行时长的方法。<br>
◆ 提出从形变图中近似边缘化机器人位姿的方法，并在纯平移图模型下证明该边缘化为精确且具有闭式解。<br>
◆ 证明控制点之间的耦合随时间间隔呈指数衰减，因此无需构造稠密边缘化矩阵即可构建图结构。<br>
◆ 开发终身建图模块，可在归档地图中配准重访、无需机器人轨迹即可就地校正漂移，并在保留变化证据的同时融合冗余几何。<br>
◆ 在仿真及轮式、足式、手持平台的RGB-D与激光雷达室内外实验中，Khronos-2在几乎所有指标上匹配或超过Khronos。<br>
◆ 在近一小时重访场景下，地图大小减少84.9%，且精度与未融合地图相当。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.31692">FLaME: Grounding Large Language Models for Embodied Reasoning of Spatial Processes</a><p>论文针对连续空间过程（如温度、气体、无线电传播）难以通过稀疏观测进行推理的问题，提出FLaME框架，通过构建分层空间记忆并结合大语言模型实现具身空间推理。<br>
◆ 方法核心是构建结合场景上下文与空间信念的分层空间记忆，并将其与大语言模型耦合，以引导具身决策和回答部分观测的空间过程查询。<br>
◆ 为推理超出当前观测的范围，FLaME将空间记忆与反事实模型结合，预测结构化干预下空间场的变化。<br>
◆ 提出FLaME-Sim模拟器，生成带真值空间场的多样场景和环境特定问答对，并提供具身机器人接口用于主动感知与测量重建。<br>
◆ 在模拟和真实世界的静态室内WiFi场实验中，覆盖七类推理任务，模拟中整体推理得分比最强基线提升19.9个百分点。<br>
◆ 实验表明，将语言锚定于空间记忆能使具身智能体感知、推理并预测干预对空间过程的影响。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38632">Memor: Scaling Flexible Memory Decoding for Spatial Intelligence</a><p>论文针对空间智能任务各自建模、缺乏统一场景记忆的问题，提出Memor：仅用位姿与几何预训练，构建一个可被多种任务以各自查询读取的共享潜在场景记忆。<br>
◆ 任意任务可用点、相机射线、语言或带噪token等不同查询读取同一记忆，同一套权重支持离线全视图构建与在线逐视图构建。<br>
◆ 模型和数据规模扩大时性能持续提升，6B参数版本是离线与在线前馈重建中最准确的模型，在多达2048视图上无需光束法平差即可匹配或超越SfM。<br>
◆ 冻结主干、仅训练任务解码器即可用少量预训练GPU时数，在4D跟踪、3D语言定位、机器人导航及静态与动态新视角合成上媲美或超越专用方法。<br>
◆ 四类任务均随预训练阶段主干所见图像增多而提升，作者将发布模型、基准与训练方案。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.37610">Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent</a><p>论文针对用户在任务执行中通过语音修改目标时，机器人需从先前动作留下的状态继续规划、无需重置环境即可切换任务的问题，提出Talk2Switch基准与SHINE交互式智能体框架。<br>
◆ 构建Talk2Switch基准，包含非重置任务切换的LIBERO-Goal-Switch和语音交互的Audio-Switch两个部分。<br>
◆ 定义指令成功率（Instr. SR）与交互成功率（Inter. SR）两项指标，分别衡量修订目标及执行约束是否达成、任务管理动作或语音应答是否正确。<br>
◆ 提出SHINE框架，其措辞、规划、验证与恢复智能体使用角色专属提示和共享的时间索引场景记忆来引导VLA执行器。<br>
◆ 设计递归自我改进（RSI）流程，通过失败反馈优化示范采集，为VLA执行器适配非重置任务切换提供数据。<br>
◆ 微调π0.5执行器后，SHINE在LIBERO-Goal-Switch上将Instr. SR较原始π0.5绝对提升63.83%，在Audio-Switch上将Inter. SR较ASR+Agent基线绝对提升41.19%。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36166">MemSeek: Learning Whole-Body Search and Spatial-Memory Recall for Humanoid VLAs</a> · <a href="https://dscho1234.github.io/MemSeek/">代码</a><p>论文针对部分可观测场景中机器人需协调主动视觉搜索与空间记忆返回的问题，提出MemSeek——一种从地图锚定物体记忆中选取当前目标、并统一视觉搜索与记忆回返两条路径的全身视觉语言动作（VLA）策略。<br>
◆ 方法核心：策略从地图锚定物体记忆中选取当前目标，解耦视觉搜索路径（基于当前图像、配头部跟随颈相机演示学习）与门控记忆路径（基于记忆回返视野外目标），以协调同一身体与注视运动在不同信息源下的控制。<br>
◆ 训练数据：采集60小时含全身、灵巧手与颈部动作的遥操作演示，联合训练两条路径。<br>
◆ 硬件与任务：在真实Unitree G1上依语言指令完成端煎锅、推洗衣篮、踢球等需找视野外物体的任务。<br>
◆ 搜索结果：学习式搜索到达未观测物体比脚本扫描快39.8%。<br>
◆ 记忆结果：记忆回返隐藏目标比π0.5快64.2%。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.30218">Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness</a> · <a href="https://github.com/I-ESC/Etak">代码</a><p>论文针对通用具身导航中机器人需理解任意形式请求并到达任意环境正确位置的问题，提出Etak方法，将现成视觉语言模型与现成VLN模型相结合。<br>
◆ 核心创新是演化关联记忆EAM，其理念是环境知识应贴近原始经验并随每次任务演化，存储机器人轨迹、原始帧和任务结果。<br>
◆ EAM通过语义区域关联不同轨迹片段，推断机器人从未完整走过的路线，且每个新任务都会确认或修正这些关联。<br>
◆ 提出智能体导航框架，由VLM监督整个任务、VLN模型执行局部目标，并通过多级验证在执行中捕捉和纠正错误。<br>
◆ 在HM3D-OVON、A-EQA及新提出的多模态指令导航基准MMI-Nav上，与15种最先进方法对比，无需训练即在所有指标上超越所有基线。<br>
◆ 相对各基准最强基线，成功率在HM3D-OVON绝对提升25.0%，A-EQA的LLM-Match提升24.2%，MMI-Nav成功率提升29.4%至39.1%。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.35226">STORM: Semantic Topological Object Retrieval and Mapping using Vision-Language Models</a><p>针对开放词汇3D场景图在真实部署中因定位噪声、深度伪影和分割误差导致度量失效的问题，本文提出STORM，一种以视角为中心的语义拓扑对象检索与建图范式，将空间记忆解耦为锚定于观测位姿的拓扑结构。<br>
◆ 以层级场景图组织空间知识，利用周围上下文和空间关系细粒度区分相似对象，避免噪声敏感的三维重建。<br>
◆ 设计嵌入驱动的RAG检索引擎与自适应查询扩展，将开放词汇查询解析为导航路点。<br>
◆ 到达后通过原位VLM再检测闭环锁定目标实例，为下游控制器建立可靠的中转位姿。<br>
◆ 在真实世界（覆盖六种VLM骨干）和ScanNet基准上，建图保真度与对象密度比显著优于密集几何语义基线，构图速度快一个数量级。<br>
◆ 在严重视角扰动、相机朝向偏移和终端定位容差下仍保持稳健的视觉再检测，展现出面向具身智能和移动机器人的高运行韧性。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33969">Let Tokens Compete Across Frames: Event-Structured Visual Memory Compression for VLN</a><p>该论文针对视觉语言导航中上下文预算有限、现有先选帧再剪token的压缩方式易重复分配容量并忽略当前感知与历史记忆不对称的问题，提出免训练的事件结构化视觉记忆压缩框架。<br>
◆ 提出新颖性引导的事件锚定，从候选历史中选取视觉内容尚未被当前观测和已选锚点覆盖的关键事件帧。<br>
◆ 提出锚点约束的时空压缩，以有序锚点划分区间，让各锚点及中间帧的token在共享预算内跨帧竞争。<br>
◆ 保持当前观测完整，且无需动作查询注意力或额外视觉编码器前向计算。<br>
◆ 在R2R-CE val-unseen上，相比StreamVLN成功率提升2.72个百分点，同时视觉token减少62.2%。<br>
◆ 刷新阶段FLOPs和延迟分别降低64.1%和25.4%，验证了压缩效率与导航性能的兼顾。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.09451">Self-Refining Scene Memory toward Open-World Robot Autonomy</a><p>本文针对现有机器人场景记忆依赖被动观测、难以主动弥补知识缺口的问题，提出SMART闭环框架，实现开放词汇场景记忆的自主构建、维护与精化。<br>
◆ 方法上采用3D物体—区域图，并通过掩码条件化的注意力读出从单张全图编码中提取判别性实例描述符。<br>
◆ 通过上下文去偏关联、碎片合并和基于证据的生命周期更新维护可靠物体记忆，并利用可靠多视角语义组织功能区域。<br>
◆ 主动精化时联合选择视角观察未探索空间、未观测表面和不确定物体，并借助演化中的区域结构组织观测。<br>
◆ 在Replica和ScanNet上，物体记忆全景质量分别较最强基线提升39.2%和131.1%，吞吐量最高达最快基线的4.3倍。<br>
◆ 闭环探索中取得最高平均记忆质量，同时比最短距离基线少行驶11.7%；真实实验在400多平方米未知空间自主获取9个功能区域的380个物体，并在含22次物体变化的1小时任务中无重置持续更新记忆，184项导航任务成功率达95.1%。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.29957">Canvas-VLN: From Future Plans to Execution-Grounded Memories for Vision-Language Navigation</a> · <a href="https://github.com/Haidarshow/Canvas-VLN">代码</a><p>论文针对现有视觉语言导航方法将轨迹视为一次性动作输出、未来规划与历史执行经验处于不同表征空间的问题，提出统一的画布-轨迹导航框架Canvas-VLN，使像素轨迹同时充当监督目标、在线计划和导航记忆。<br>
◆ 核心创新是像素轨迹的三重角色统一：模型在当前导航画布上预测未来像素轨迹，局部控制器执行其短前缀，实现预测与执行的衔接。<br>
◆ 提出门控执行-轨迹记忆机制，将实际走过的路点重投影到历史锚点图像，依据可见性、路点预算和转向事件自适应提交局部轨迹段，并以显式转向状态连接历史锚点，在固定视觉记忆预算下维持长时程、执行落地（execution-grounded）的导航上下文。<br>
◆ 构建“预测-执行-回写”闭环：预测的未来轨迹经执行后转化为历史轨迹证据，并进一步指导下一步规划。<br>
◆ 仅使用官方R2R-CE和RxR-CE导航示范数据训练，无额外训练数据与DAgger增强，在R2R-CE Val-Unseen取得53.83%成功率，在RxR-CE Val-Unseen取得60.56%成功率。<br>
◆ 在仅用任务特定导航数据训练的方法中，于RxR-CE上刷新了当前最优水平（state of the art）。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2609.39166">Beyond the Remembered World: Predictive 4D Belief for Persistent Navigation in Evolving Worlds</a><p>论文针对目标在未观测期间及导航过程中发生移动导致记忆位置失效的问题，提出EvolvingNav，通过构建时间索引信念并持续修正来支持演化世界中的持续导航。<br>
◆ 方法核心是基于带时间戳的三维物体历史构建结构化“持续—迁移”模型，区分目标停留在最后观测位置与迁移到其他位置，并保留已知候选集之外的概率质量。<br>
◆ 设计事件驱动滤波器随时间传播信念，预测候选检查时刻的目标占据概率，并融合新的RGB-D视觉证据。<br>
◆ 对负面观测按经校准、依赖可见性的检测概率降低位置假设权重，并通过证据追踪避免重复使用同一观测。<br>
◆ 采用冻结的零样本视觉语言控制器，依据更新后的信念选择动作并重新规划。<br>
◆ 提出EvoWorld-Bench基准，含54个场景、803,680个任务，覆盖导航前与导航中的受控变化；仿真与真机实验显示其导航成功率和搜索效率优于基线，在可学习时间模式下增益最明显，消融验证了保留不确定性与可见性感知证据的价值。</p></td></tr>
</tbody>
</table>

<p><strong>空间推理</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47971">Game as Environment: Advancing Spatial Reasoning in VLMs with a 3D Open-World Game</a><p>论文针对视觉语言模型在三维空间推理中缺乏可扩展精确几何真值数据的问题，提出以3D开放世界游戏作为可验证、低成本的环境范式，并构建仅用CPU的Minecraft数据引擎。<br>
◆ 该引擎集成程序化三维世界构建、精确几何与可见性提取、空间VQA合成及质量校验，可生成50万条游戏样本。<br>
◆ 在六个基准上，50万游戏样本使7B/8B模型提升12.8至15.5个百分点且无退化，平均超过未调优的72B模型和同骨干专家模型。<br>
◆ 准确率从1万到50万样本呈对数线性增长，更大骨干斜率更陡、迁移更强；消融表明迁移主要依赖粗粒度三维布局、遮挡结构和多视图几何而非纹理。<br>
◆ 联合训练中游戏数据充当几何倍增器，将MindCube提升至85.0%，并增加场景多样性以缓解室内模拟器过拟合，在SAT-Real上达83.7%。</p></td></tr>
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
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45237">SolidGeoGen: Advancing Multimodal Solid-Geometry and Spatial Reasoning through Verifiable Symbolic Generation</a><p>论文针对立体几何多模态数据稀缺且生成质量不足的问题，提出符号化生成框架SolidGeoGen，为多模态大模型的立体几何与空间推理提供可验证的高质量监督数据。<br>
◆ 方法要点：SolidGeoGen以符号化方式生成多样化立体几何题目，同步产出对齐图形、形式化表示和可验证推理链，保证数据内部一致，兼顾训练与评测需求。<br>
◆ 数据构建：基于该框架构建S²Bench基准，覆盖十类立体几何与空间推理任务、共2000题，并构建含10000例的S²Train训练语料。<br>
◆ 训练框架：提出VISTA，融合视觉结构信息与符号推理轨迹辅助训练。<br>
◆ 评测结果：S²Bench难度高，所有开源MLLM平均准确率低于30%，最强闭源模型仅达67.2%；VISTA在9B与27B规模上均显著提升S²Bench准确率。<br>
◆ 泛化验证：VISTA在多模态数学推理与空间智能等外部基准上取得一致增益，表明符号生成可为复杂多模态推理提供可扩展、可靠的监督。</p></td></tr>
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
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43410">Human-Scene Graph: Agentic Body-Aware Spatial Reasoning</a> · <a href="https://mirapurkrabek.github.io/human-scene-graph/">代码</a><p>论文针对具身智能助手需理解人体与场景时序度量关系的问题，提出首个基于真实长视频的身体感知度量空间推理基准Human-Scene QA 5K及持久度量记忆框架HSG。<br>
◆ 基准涵盖静态几何、动态人体-场景关系及指定几何编辑，答案来自真值标注并以数值容差确定性评分而非LLM评判。<br>
◆ HSG构建对象与关节化身体的持久度量记忆，冻结的视觉语言模型通过几何工具查询该记忆。<br>
◆ HSG无需微调即可显著提升各评估VLM，GPT-5.6 Luna准确率从帧检索的20.2%提升至30.0%。<br>
◆ 压缩机制使HSG随录制时长增长仍保持紧凑，并保留大部分推理精度。<br>
◆ 真值消融表明感知与对象定位是主要性能瓶颈，该基准为度量人体-场景推理提供测试平台。</p></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2509.18905">How Far are VLMs from Visual Spatial Intelligence? A Benchmark-Driven Perspective</a> · <a href="https://sibench.github.io/Awesome-Visual-Spatial-Reasoning/">代码</a><p>本文系统评估视觉语言模型在视觉空间推理方面的能力，通过文献综述与基准构建揭示模型与人类水平之间的差距。<br>
◆ 从输入模态、模型架构、训练策略和推理机制四个维度梳理了现有视觉空间推理方法。<br>
◆ 将空间智能划分为基础感知、空间理解和空间规划三个能力层级，构建了涵盖近20个开源数据集、23种任务设置的SIBench基准。<br>
◆ 对当前先进视觉语言模型的实验显示，模型在基础感知任务上表现尚可，但在理解与规划任务上持续表现不佳，尤其在数值估计、多视角推理、时序动态和空间想象方面差距显著。<br>
◆ 研究揭示了感知与推理之间存在明显鸿沟，为未来空间智能研究提供了系统路线图和综合基准。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2609.38717">Soft Spatial Reasoning</a> · <a href="https://github.com/rafiibnsultan/Soft_Spatial_Reasoning">代码</a><p>本文针对大型视觉语言模型在空间推理中因链式思维逐步硬性选择离散词元而导致的过早离散化与错误传播问题，提出软空间推理（Soft Spatial Reasoning）后训练框架，用连续软状态替代单步硬选择。<br>
◆ 方法核心：在每个中间推理步骤混合多个候选词元的嵌入形成连续软状态，使多种候选延续共同影响后续推理，而非过早锁定单一词元。<br>
◆ 自适应控制：提出AdaptSoft控制器，依据当前隐藏状态与预测不确定性，逐步调整软度，避免冲突空间关系被混合后干扰推理。<br>
◆ 训练目标：设计梯度对齐学习目标，无需中间推理监督即可为软度控制提供分步学习信号。<br>
◆ 实验结果：在多个空间基准上，该方法以相同骨干网络优于硬性及固定软度CoT基线，并超过多种现有LVLM。<br>
◆ 开源情况：代码已在GitHub公开。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2609.38716">SpatialCORE: Confidence-Aware Grounded Spatial Reasoning in Large Vision-Language Models</a> · <a href="https://github.com/rafiibnsultan/SpatialCORE">代码</a><p>本文针对大型视觉语言模型空间推理薄弱、现有方法仅优化答案正确性而忽视定位置信度的问题，提出后训练框架SpatialCORE，将模型对生成定位的自身置信度转化为空间推理的学习信号。<br>
◆ 核心创新是让模型从“既准确又自信”的定位中推理，而非仅追求最终答案正确。<br>
◆ 方法采用自调节空间奖励，用坐标token置信度对每个预测边界框的匹配质量加权，强化高置信且准确的定位。<br>
◆ 引入答案门控机制，将定位优化与最终答案正确性绑定，避免奖励脱离自信定位的正确答案。<br>
◆ 在多个基准上取得开源及专用空间推理模型中的最优结果，并能在零样本下有效迁移到未见数据分布。<br>
◆ 代码已开源，体现了方法的可复现性与实用价值。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41456">One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction</a><p>论文针对流式视频空间推理与三维重建长期分离的问题，提出原生多模态大模型Uspace，在单次因果前向中统一完成空间问答与在线几何重建。<br>
◆ 方法核心是让MLLM自身充当在线3D重建器：预测头直接从隐藏状态解码逐帧稠密深度与相机位姿，无需外部几何模块，同一状态同时用于回答空间问题并决定何时响应。<br>
◆ 针对标准ViT逐帧独立处理难以建立跨帧对应的问题，提出StreamLink，在视觉编码器早期加入时序建模，使每帧在进入LLM前与历史帧建立关联。<br>
◆ 训练采用几何与空间指令混合数据，并发现几何监督反过来提升空间推理能力，体现两项任务的相互促进。<br>
◆ 实验上Uspace-4B在Co3Dv2位姿上与流式重建模型CUT3R相当，在KITTI视频深度上超越它，同一权重在VSI-Bench达74.2，为对比空间MLLM中最佳。<br>
◆ 在Stream3D-Bench上答案时机准确率达96.1%，单GPU每帧处理约33毫秒，表明重建与推理可由单一简洁MLLM共同承担。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40503">PlanePruner: Plane-Guided Visual Token Compression for 3D Spatial Reasoning</a><p>本文针对多视角视觉语言模型在三维空间推理中视觉token序列过长、处理成本高的问题，提出平面引导的视觉token压缩框架PlanePruner。<br>
◆ 利用室内场景的平面结构先验，将覆盖同一拟合平面的观测聚合，并保留平面朝向与位置作为几何线索。<br>
◆ 在池化前进行特征增强，由轻量编码器基于外观、patch几何和平面描述符学习特征残差更新。<br>
◆ 利用答案监督联合训练该编码器与语言模型适配器，得到与问题无关、可跨查询复用的场景表示。<br>
◆ 在统一骨干和相同视觉token上限下，于VSI-Bench、ScanQA和SQA3D上优于所比较的视觉token压缩方法，VSI-Bench提升最显著。<br>
◆ 将2420个视觉token压缩至512个，VSI-Bench总体得分达47.02。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2611.41423">MURIS: A Map-Centric Multimodal Model and Benchmark for Indoor Spatial Reasoning</a><p>论文针对室内空间推理中地图信息被简化为有损文本或离散选项的问题，提出以地图为中心的多模态模型与基准MURIS，通过连续坐标任务直接进行视觉地图推理。<br>
◆ 构建MURIS-Bench基准，包含自我到地图定位、空间语言 grounding 和路径规划三类连续坐标任务，覆盖合成与扫描环境。<br>
◆ 开发可扩展数据管线，将模拟器与扫描元数据转化为几何验证监督，生成186,646条MURIS-Instruct训练样本。<br>
◆ 评估20种开源与专有MLLM配置，发现通用模型严格位姿精度近零，粗粒度语义 grounding 和近似路径生成难以转化为度量精度或避障执行。<br>
◆ 同骨干对照实验表明，地图专用监督可显著提升能力且无需任务专用架构模块，混合源训练在保持合成性能的同时增强扫描域泛化。<br>
◆ 数据规模与难度分析显示定位随监督快速提升，实例歧义与障碍约束几何仍是 grounding 和规划的主要挑战。</p></td></tr>
</tbody>
</table>

<p><strong>VLN</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.49133">Do We Need Agents at Test Time? Rethinking Agentic Vision-and-Language Navigation</a><p>本文针对现有具身视觉语言导航方法依赖测试时在线推理智能体进行规划、验证与纠偏的问题，提出A2G框架，将智能体推理从在线决策转移到离线策略构建，把导航经验编译为可复用的可执行策略图。<br>
◆ 通过离线多智能体协作，将导航经验编译成可复用的可执行策略图，部署时策略图保持固定。<br>
◆ 沿策略图依赖关系追踪失败，联合修订技能接口、完成判据和恢复分支，迭代优化图结构，同时保持底层模型冻结。<br>
◆ 执行路径可根据实时观测自适应调整，但无需任何在线规划智能体调用。<br>
◆ 仅使用R2R-CE训练集的5%，在单目R2R-CE Val-Unseen上达到82.1%成功率，超越此前所有方法。<br>
◆ 论文将公开全部代码、编译后的策略图及Unitree G1人形机器人完整真实部署代码。</p></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47997">RG-VLN: Benchmarking Underspecified Request Grounding in Vision-Language Navigation</a><p>本文提出请求定位视觉语言导航（Request Grounding VLN）新任务并构建RG-VLN基准，以解决用户请求信息不完整时需联合进行目标定位、空间推理与路径规划的问题。<br>
◆ 构建RG-VLN基准，覆盖MP3D与HM3D场景共6000余条轨迹，包含VLM生成与人工撰写的请求。<br>
◆ 每条轨迹关联详细路径指令、保持路径的改写及导航信息逐步减少的欠指定请求，支持对导航规范程度的受控分析。<br>
◆ 实验显示，用欠指定请求替代详细指令使代表性VLN方法成功率下降68.5%至74.3%，而保持路径的改写影响很小。<br>
◆ 导航细节密度越低性能越差，表明导航规范减少是主要难点来源。<br>
◆ 提出层次化框架HiNav，通过闭环、场景接地的文本引导连接请求推理与导航执行，可将现有VLN策略作为即插即用执行器，在所有划分上取得最高成功率，相对最强基线提升7.2%至21.2%。</p></td></tr>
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

<p><strong>人形导航与感知行走</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44446">Learning Decision-Aware Forward Dynamics with Path-Conditioned Risk for Humanoid Navigation</a><p>论文针对人形机器人导航中前向动力学模型在记录轨迹上精度高却不能可靠排序候选指令风险的问题，提出决策感知的感知式前向动力学模型，预测指令条件下的轨迹及碰撞与跌倒概率。<br>
◆ 通过恢复规划器状态并在共享扰动下重执行计划与备选方案，构建决策分支，暴露优化器导致的风险低估，支持规划器感知的评估与训练。<br>
◆ 沿每条预测路径采样地形几何信息，细化对竞争轨迹的失败预测。<br>
◆ 决策分支上的风险排序准确性与导航成功率的相关系数达0.78，远高于记录轨迹平均精度的0.06。<br>
◆ 仿真中风险感知MPPI规划器在墙体和障碍物间达到98.6%的成功率，失败率仅0.7%。<br>
◆ 在真实Unitree G1上，该模型引导盲行走策略越过其无法感知的地形。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2608.12860">HumanoidVLN: A Physics-Grounded Simulator and Benchmark for Vision-Language Navigation Across Diverse Humanoid Embodiments</a> · <a href="https://humanoid-vln.github.io/">代码</a><p>本文针对人形机器人视觉语言导航中双足运动物理约束、形态差异与自我中心观测失真等现有基准无法覆盖的问题，提出基于NVIDIA Isaac Sim的物理仿真器与基准HumanoidVLN。<br>
◆ 平台通过分层控制栈（强化学习运动策略加可替换PD或MPC路径跟踪器）支持可扩展人形配置，在Unitree G1、H1及Internal-A、B四款机器人上验证，覆盖10-12个下肢自由度与1.17至1.80米身高。<br>
◆ 环境取自艺术设计场景与3D高斯泼溅重建，筛选可导航面积超100平方米，指令由双生成器-审核器加改写器的多智能体流程并辅以人工验证生成，产出933个碰撞感知参考回合，每回合配一条细粒度指令与三条粗粒度风格变体。<br>
◆ 平台以最小改动兼容NaVILA、DualVLN、StreamVLN与JanusVLN等VLN模型，在四模型四形态评测中JanusVLN取得最高平均成功率43.55%与nDTW 48.38。<br>
◆ 20回合DualVLN与Unitree G1的仿真到实机试点显示导航误差强相关（r=0.935），平均绝对差0.68米，平均轨迹相似度0.782 nDTW，揭示了VLN模型、控制器与人形形态在物理执行下的交互作用。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2609.25363">HOTICE: Whole-Body Humanoid Object Transportation in Cluttered Environments</a><p>本文针对人形机器人在机器人与所携带物体周围自由空间均受限的杂乱环境中运输物体这一难题，提出全身学习框架HOTICE。<br>
◆ 提出人-物解耦势场，联合编码机器人与被携物体的避障引导，实现二者协调的障碍感知运动。<br>
◆ 设计双智能体强化学习架构，解耦上下半身控制，同时通过共享状态观测与奖励保持全身协调，以应对全身移动操作的大动作空间。<br>
◆ 采用专家到通才的蒸馏策略，将特权教师策略蒸馏为单一可部署学生策略，提升跨杂乱场景的泛化能力。<br>
◆ 在MuJoCo仿真与真实Unitree G1人形机器人上评估，对不同形状物体在杂乱场景中实现有效稳健的运输。<br>
◆ 结果表明HOTICE能可靠协调全身运动与物体感知避障，有效泛化至未见杂乱环境，并在sim2real部署中表现良好。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.21739">STREAM-Nav: Two-Stage Route-Guided Generation of Whole-Body Motion for Humanoid Navigation in Dynamic Crowds</a><p>论文针对动态人群中的人形机器人导航中路径规划与全身运动脱节、长时域全身规划计算代价高的问题，提出STREAM-Nav两阶段条件流框架，用长时域路径引导短时域全身运动生成。<br>
◆ 方法上采用两阶段条件流：Coarse阶段提出路径及对应全身参考，Guided阶段以每条候选路径为条件生成新路径与运动参考，实现路径与全身运动的联合协调。<br>
◆ 训练上先用几何筛选的闭环轨迹训练生成器，再在物理仿真中通过强化学习精调，提升生成运动的可行性与鲁棒性。<br>
◆ 针对静态障碍场景设计Coarse阶段静态几何适配器CSA调整路径提议，并在选择器中计入障碍物间隙。<br>
◆ 仿真中在反应式行人场景下，STREAM-Nav在五个独立训练种子中完成120项人群导航任务中的118项，相比AGILE+ORCA将机器人-行人平均接触事件减少50.8%。<br>
◆ 在Unitree G1上仅用机载LiDAR完成动态人群（含与不含静态障碍）的真实部署验证。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20769">Learning Contact-Guided Blind Navigation for Humanoid Robots</a><p>本文针对在黑暗、烟雾及透明反光物体等场景下传统外部感知不可靠的问题，提出接触引导的人形机器人盲导航问题，并给出分层师生框架训练基于运动控制器的导航策略。<br>
◆ 训练阶段采用接触门控教师策略，仅在机器人触碰障碍物后才观测该障碍几何信息，同时由特权评论家访问完整障碍地图。<br>
◆ 通过动作监督与潜在表征对齐，将教师策略蒸馏为仅依赖双路二进制手部接触信号的循环学生策略，并进一步进行学生单智能体强化学习。<br>
◆ 仿真中在三种障碍场景下取得92.5%的平均导航成功率，在交互安全性和完成效率上整体优于基线方法。<br>
◆ 在Unitree G1人形机器人上开展真实实验，验证了无需外部障碍测量的接触触发避障与目标恢复能力。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.36684">Latent Safety Filtering for Humanoid Locomotion Using Hamilton-Jacobi Reachability</a><p>本文针对人形机器人学习型运动控制器缺乏导航安全保障的问题，提出基于Hamilton-Jacobi可达性的学习式安全滤波框架，将视觉观测、LiDAR点云和标称速度指令映射为安全速度指令。<br>
◆ 滤波器采用actor-critic算法训练，actor估计最安全策略，critic评估不同状态下该策略的安全性。<br>
◆ 系统评估了纯视觉、纯LiDAR和多模态三种安全滤波器，均能提升导航安全性。<br>
◆ LiDAR-视觉多模态滤波器表现最佳，取得最高导航成功率、最低碰撞率和最大最小障碍距离，体现互补传感模态的优势。<br>
◆ 通过在真实演示轨迹上微调，框架成功部署于Unitree G1人形机器人，验证了学习式安全滤波与多模态感知用于更安全人形运动的潜力。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.16671">BriLL: Bridging the Perception Gap in LiDAR Height Maps for Humanoid Locomotion</a><p>论文针对真实LiDAR高度图中点云噪声、遮挡和里程计漂移导致其偏离仿真输入、进而降低人形机器人落足精度与行走稳定性的问题，提出感知式运动框架BriLL，将高度参考不变的Terrain表征与机载建图相结合。<br>
◆ 方法上通过减去地图均值消除统一垂直偏移，构建对高度参考不敏感的地形表征，降低仿真与真实输入间的感知差距。<br>
◆ 编码器将处理后的高度图与本体感知历史融合，生成供策略使用的地形表征；训练时由解码器从该表征重建无噪声高度图，以增强表征的鲁棒性。<br>
◆ 机载建图流程融合多帧点云，结合踏面结构引导的补全与高频位姿对齐，提升高度图的几何质量。<br>
◆ 仿真实验中，五类地形上的平均成功率接近使用理想地图的参考水平。<br>
◆ 在全身人形机器人上实现单一策略零样本部署，稳定穿越多样地形，并在水洼、夜间低光等挑战性条件下保持可靠行走。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.15247">LoNG: Learning Unified Humanoid Locomotion, Navigation, and Gaze</a><p>论文针对人形机器人在崎岖地形导航中依赖固定接口模块或分阶段教师-学生训练的问题，提出LoNG方法，在单一策略和单一训练阶段中联合学习运动、导航与注视，无需人类动作参考、教师策略或预训练模块。<br>
◆ 方法核心是在目标函数中分离不同时间尺度：密集稳定性通道与稀疏导航通道各自拥有独立的评论家和时间跨度，从而同时处理亚秒级平衡修正与秒级路线决策。<br>
◆ 导航仅通过目标奖励学习，不规定路径；注视作为动作的一部分，由自监督事后先验引导，奖励头部看向机器人随后行走的位置。<br>
◆ 每帧深度图被重投影为以机器人为中心的保持头部运动时对齐的高度网格，实现感知与运动解耦。<br>
◆ 仿真中，LoNG在带障碍和迷宫的地形上达到80.9%的目标到达率，而相同奖励在共享时间跨度下最高仅20.2%。<br>
◆ 实机上一套策略即可完成上下楼梯、绕障和超过20米的远距离目标导航。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12609">HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning</a><p>论文针对复杂不平地形下人体感知的人形机器人导航问题，提出一种分层深度强化学习框架HU2NUT，通过两阶段训练与四条学习流水线实现从仿真到实机的迁移。<br>
◆ 第一阶段训练低层运动教师策略，采用模仿式深度强化学习，利用特权地形信息和人类运动基元引导步态，再蒸馏出仅依赖本体感知的学生策略用于实际部署。<br>
◆ 并行训练高层导航策略，直接以序列化激光雷达扫描为输入，简化感知方式提升了导航性能与仿真到现实的迁移能力。<br>
◆ 第二阶段将学生策略状态引入导航策略，在不平整且有人群环境中基于全身人形模型联合训练，弥补简化模型忽略全身动力学与地形粗糙度的缺陷。<br>
◆ 大量基准测试验证了各策略的有效性，并在Unitree G1人形机器人上的硬件实验证实了仿真到现实的迁移能力。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11355">Learning Natural Humanoid Locomotion across Morphologies: From Whole-Body Walking to Perceptive Stair Traversal</a><p>论文针对人形机器人自然运动受形态差异与不平地形约束的问题，提出以强化学习为核心、从全身行走扩展到感知楼梯穿越的模块化框架。<br>
◆ 在Booster T1上部署全身策略，相比官方控制器将平均绝对机械功率降低41.2%、力矩变化率RMS降低29.5%。<br>
◆ 跨五种人形机器人的运输成本研究发现不同手臂摆动模式自然涌现，表明仅靠能量最小化未必产生类人步态。<br>
◆ 将交互网格运动重定向适配到非人类比例，并引入速度索引参考运动，使T1步态更少下蹲、更对称，训练奖励平台所需步数减少约65%。<br>
◆ 基于高度图和受人类迈步子动作启发的奖励训练感知楼梯策略，并与行走策略融合，仿真中可上25厘米台阶，且在两种物理引擎和多种形态上验证。<br>
◆ 行走策略在T1实机验证，楼梯与感知管线在仿真中评估并回放真实相机数据，展示了从自然行走到感知运动的模块化路径。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2610.10748">TAPNAV: Humanoid Navigation through Tactile Active Perception</a><p>针对视觉受限环境下人形机器人因里程计漂移与定位不确定性累积而难以导航的问题，本文提出TAPNAV触觉主动感知框架，使机器人通过主动探测周围结构实现无视觉导航。<br>
◆ 方法上，TAPNAV融合里程计、IMU与触觉接触观测维护位姿信念，并将不确定性感知的全局路径规划与信息增益驱动的局部探测相耦合。<br>
◆ 全局规划器通过利用触觉校正机会搜索使预测定位不确定性保持有界的路线，局部规划器则选择最大化期望信息增益的探测动作。<br>
◆ 全身控制器协调人形机器人的 locomotion 与末端接触，以执行规划的导航与探测运动。<br>
◆ 在仿真及Unitree G1真机上跨多种平面布局与障碍几何进行评测，TAPNAV的状态估计误差低于基线，任务完成率高于基线。<br>
◆ 结果表明，主动规划与环境的物理交互可为无视觉条件下的人形机器人导航提供可靠定位线索。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2611.17598">X-Nav Technical Report: Real-World Long-Horizon Indoor-to-Outdoor Navigation on a Humanoid Robot</a> · <a href="https://jingyu198.github.io/jingyu.github.io/x-nav/en/index.html">代码</a><p>本文针对双足人形机器人从室内到室外的语言指令长程导航难题，提出X-Nav系统，构建了从数据采集到机器人部署的完整导航流水线。<br>
◆ 数据引擎在开源场景、部署站点数字孪生和真实机器人上采集导航数据，支撑模型训练与现场适配。<br>
◆ 导航模型MELIOR仅依赖机器人内置相机的RGB图像，提供预测动作的MELIOR-A和预测导航目标的MELIOR-N两个版本。<br>
◆ 智能体工作流X-Navarch将简短人类指令分解为子任务，并在机器人上部署MELIOR实现显式目标导航与避障。<br>
◆ 在灵犀X2上完成约百米的办公室大厅至邻楼商店长程任务，支持目的地变更、穿门到道路以及通过静态和动态障碍。<br>
◆ 部署时利用数字孪生数据适配MELIOR，提升闭环成功率后再迁移到真实站点；MELIOR-N在R2R-CE和RxR-CE基准上取得单路前向RGB流方法的最优结果。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.02168">Persistent Belief Filtering for Proprioceptive Humanoid Locomotion over Structured Terrain</a><p>本文针对无外感知传感器的人形机器人结构化地形行走问题，提出持久信念滤波（PBF）方法，通过递归融合本体感知历史来持续维护空间对齐的地形估计。<br>
◆ 方法核心：从短时本体感知历史估计当前地形信息，并将其与先前积累的信息递归融合，形成持久地形信念，弥补现有方法缺乏跨运动空间对齐地形估计的不足。<br>
◆ 置信度估计：基于持久地形信念的时间形状一致性计算置信度，与地形信念一同直接输入行走策略以实现地形自适应运动。<br>
◆ 仿真结果：在爬楼梯性能和地形重建精度上均有提升。<br>
◆ 实机验证：在楼梯和斜坡穿越中证明了PBF的有效性，消融实验评估了各关键组件对运动性能的贡献。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01924">TeamField: Reinforcement Learning for Humanoid Teams with Cooperative Motion Fields</a> · <a href="https://jinxxo-j.github.io/TeamField/">代码</a><p>本文针对复杂环境中人形机器人团队协作运动规划不足的问题，提出TeamField强化学习框架，通过将物体与全体人形机器人建模为单一刚体并引入协同运动场来联合引导团队平移与旋转。<br>
◆ 创新性地构建了一个联合引导团队无碰撞运动的场模型，同时规划整体平移与旋转并转化为各机器人的独立指令。<br>
◆ 采用两阶段训练策略，先在开阔空间学习跟随多样化团队指令，再在杂乱环境中学习执行TeamField生成的指令。<br>
◆ 提出CarryBench基准，用于评估人形团队在狭窄通道、急转弯和杂乱环境中的协同搬运能力。<br>
◆ 实验表明TeamField在未见布局和路线类型上优于现有方法，尤其在需要精确团队运动的受限空间中表现突出。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01397">SOLE Searching: Simulated Foot Drops for Perceptive Humanoid Locomotion</a><p>本文针对足式机器人感知仅提供几何地形、策略需隐式判断落脚点可靠性的问题，提出SOLE方法，通过仿真预测落脚点可支撑性并用于监督感知与强化学习。<br>
◆ 核心方法是在仿真地形上对机器人足踝施加随机载荷与推力进行“模拟落脚”，估计地形各处的落脚可支撑概率作为标签。<br>
◆ 用这些标签监督一个小型循环编码器，从机载LiDAR和深度信息中预测可支撑性与地形高度。<br>
◆ 在下游强化学习中，同一标签引导策略趋向更高可支撑性的落脚点。<br>
◆ 相比仅用高度图的策略，SOLE训练速度提升一倍；在34种地形上Unitree G1成功率达95%，高于高度图的89%和当前最优基线的84%。<br>
◆ 在最难的踏脚石、横梁和托盘间隙地形上成功率达75%，而对比方法分别为47%和51%，甚至超过以真值地形为条件的特权教师模型，并零样本部署到真实硬件，包括行走移动扶梯。</p></td></tr>
</tbody>
</table>

<p><strong>社交导航</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2607.16619">SAGE: A Socially-Aware Generative Engine for Heterogeneous Multi-Agent Navigation</a><p>该论文提出SAGE，一种面向异构多智能体导航的社会感知生成引擎，旨在解决开放人机环境中不同动力学与角色参与者之间的安全合规导航难题。SAGE将机器人与周围实体表示为有向异构图，通过异构图变换器编码类型特定的非对称交互，并基于扩散生成模块联合建模实体未来轨迹与机器人规划。核心创新如下：<br>
◆ 构建异构图变换器HGT，显式建模不同类型智能体间的非对称交互关系，区分动力学、自主性与社会角色差异。<br>
◆ 采用基于扩散的生成模块，将多智能体轨迹预测与机器人规划统一在同一框架内联合推理。<br>
◆ 提出免训练的安全-社会能量引导机制，融合碰撞、运动学、任务进度与角色条件社会合规等可微分约束。<br>
◆ 引导机制支持显式调控安全-精度-任务权衡且无需重训，可扩展至最多20台机器人的团队规模。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38400">AnticipSteer: Closed-Loop Anticipatory Steering of Motion Diffusion in Real Crowds</a><p>论文针对预训练运动扩散模型在动态人群中生成全身运动时忽视他人、需前瞻避让且预测不完美的问题，提出无需重训练冻结模型的闭环前瞻引导框架AnticipSteer。<br>
◆ 方法核心是用学习到的预测器为每个周围人预测多种未来轨迹，并基于这些未来计算时间对齐的全身碰撞风险来引导每步去噪。<br>
◆ 采用滚动时域规划器每秒重新观察、重新预测和重新规划，只使用每次预测中最可靠的部分，形成闭环反馈。<br>
◆ 提出留一重放协议，在Humans in Kitchens数据中移除一名真实行人并在其余真实人群中重新生成他，所有指标均以真实行人为基准校准。<br>
◆ 在277个真实任务上，身体接触帧从无引导生成器的10.85%降至0.81%，低于真实行人的1.94%，同时优于反应式人群导航基线且仍能到达目标。<br>
◆ 分析表明闭环将系统在3秒时可容忍的预测误差从约0.4米提升到1.10米，使不完美预测从有害变为有益。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38127">Propose, then Execute: A Fine-Tuned VLM Navigator with a Lattice Map Executor for Human-Aware VLN</a><p>论文面向人机共处场景下的视觉语言导航，提出将路线理解与运动规划解耦的两阶段方案：由微调VLM导航器提议短步动作，再由格点地图执行器完成安全避人规划。<br>
◆ 导航器基于Qwen3-VL-4B并以SimpleVLN初始化，负责解释路线指令并输出短距离移动提议。<br>
◆ 地图执行器利用机载RGB-D与智能体位姿，以lattice A*规划每步运动，同时考虑附近行人和学习得到的碰撞风险。<br>
◆ 训练采用拒绝采样微调（RFT）与GRPO，并将执行器置于训练回路中形成闭环优化。<br>
◆ 仅加入地图执行器即使SimpleVLN的局部得分从20.58提升至38.57，最终系统得分达45.05。<br>
◆ 团队在官方测试集Track 2中获第五名，并通过 organizers 的可复现性检查。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2607.25219">SONG: A Scenario-Driven Benchmark for Visual Social Navigation</a><p>针对现有视觉导航基准无法充分衡量机器人在人群环境中礼让行人与尊重社交空间能力的问题，本文提出场景驱动的视觉社交导航基准SONG。<br>
◆ 构建203个室内场景与247个用3D高斯泼溅表示的人体化身，并建立含20种常见社交动作的动作库。<br>
◆ 利用以场景语义为条件的视觉语言模型生成行人活动序列，将资产组合成多样化社交场景。<br>
◆ 测试集共1029个回合，其中629个专门考察行人相遇、瓶颈通行和群体导航，另400个考察含背景行人的长路线人群导航。<br>
◆ 在五种策略上，使用有人和无人场景的专家示范联合微调，相比仅用无人示范微调，总体成功率绝对提升5.6%至25.4%。<br>
◆ 最强策略在孤立相遇场景成功率达64.6%，但人群导航仅12.5%；在三个物理站点的九类场景中，微调后真机成功率从11.1%升至75.6%。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28726">RAC-Nav: Benchmarking and Improving Social Robot Navigation in Dynamic Human Environments</a><p>论文针对社交机器人导航中到达率指标忽视避碰与规则遵守的问题，提出RAC-Nav框架，包含闭环基准RAC-NavBench与实时安全防护器RAC-Harness。<br>
◆ 基准覆盖32个室内外场景（170万平方米）、269条路线（15.8公里）和1614个PointGoal与VLN任务，分三档人群密度，评测25种专用策略、2个开源VLM、4个前沿LLM及人工遥操作。<br>
◆ 发现人群密度高时安全到达率骤降：中等人群中前沿LLM的PointGoal与VLN到达率分别为78.1%和61.7%，但无机器人主动接触的安全到达率仅21.1%和12.5%，低于人类VLN的28.1%。<br>
◆ 委托式控制虽可降低API成本至多62%，却普遍降低安全到达率；而10Hz预测性防护器无需调用LLM即可提升安全到达率。<br>
◆ 阻塞式执行下安全到达率从暂停推理的17.2%降至实时的6.3%，说明实时性至关重要。<br>
◆ RAC-Harness结合异步缓冲与该防护器且无需重训练，实时安全到达率提升5.2倍至32.8%（VLN 28.1%，与人类持平），暂停时提升2.7倍至46.9%，实时RAC-SR@80从4.7%升至25.0%，并已在四足与人形机器人上直接部署验证。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22486">PIVOT: Local Adaptation with Global Intent for Human-Aware Vision-Language Navigation</a><p>论文针对动态社会环境下的视觉语言导航中机器人需在响应人类交互的同时保持原始导航意图这一连接不足的问题，提出了意图保持框架PIVOT，围绕保留、预见、干预和重连四个环节组织。<br>
◆ 核心创新在于显式建立局部适应与持续任务执行之间的桥梁，而非单独优化多模态理解或人类感知导航。<br>
◆ 方法要点一是通过预见同一目标下不同执行路径的结果，指导局部干预决策。<br>
◆ 方法要点二是采用目标保持的重连机制，将局部适应后的状态与进行中的任务重新对齐，实现适应后继续导航。<br>
◆ 在HA-VLNCE基准上的大量实验表明，PIVOT在提升导航成功率与降低碰撞方面达到最先进性能。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.21739">STREAM-Nav: Two-Stage Route-Guided Generation of Whole-Body Motion for Humanoid Navigation in Dynamic Crowds</a><p>论文针对动态人群中的人形机器人导航中路径规划与全身运动脱节、长时域全身规划计算代价高的问题，提出STREAM-Nav两阶段条件流框架，用长时域路径引导短时域全身运动生成。<br>
◆ 方法上采用两阶段条件流：Coarse阶段提出路径及对应全身参考，Guided阶段以每条候选路径为条件生成新路径与运动参考，实现路径与全身运动的联合协调。<br>
◆ 训练上先用几何筛选的闭环轨迹训练生成器，再在物理仿真中通过强化学习精调，提升生成运动的可行性与鲁棒性。<br>
◆ 针对静态障碍场景设计Coarse阶段静态几何适配器CSA调整路径提议，并在选择器中计入障碍物间隙。<br>
◆ 仿真中在反应式行人场景下，STREAM-Nav在五个独立训练种子中完成120项人群导航任务中的118项，相比AGILE+ORCA将机器人-行人平均接触事件减少50.8%。<br>
◆ 在Unitree G1上仅用机载LiDAR完成动态人群（含与不含静态障碍）的真实部署验证。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17737">Alpaca: An Interactive Platform for Social Robot Navigation</a><p>论文针对社交机器人导航基准测试缺乏兼具功能能力与社会存在感的平台这一问题，提出开源全栈移动平台Alpaca，基于现成组件构建以支持实地基准测试。<br>
◆ 采用双阿克曼底盘，在0.36平方米紧凑占地内达到2.0 m/s速度，便于人群机动，1.5米铝制躯干保证可见性。<br>
◆ 配备屏幕、麦克风和扬声器实现社交交互，3D LiDAR与相机支持感知导航，模块化ROS 2栈整合跟踪、人体运动预测、控制与语言交互。<br>
◆ 通过两项实验验证平台潜力：一是在400平方米中庭评估先进人体运动预测模型，二是跨三个受限空间开展交互式引导。<br>
◆ 开源硬件设计、物料清单与软件栈，便于社区复现和扩展。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14572">Wait and Go: Emergent Social Navigation Learned from Unrendered Crowds</a><p>本文针对移动机器人在人群中安全导航的强化学习训练难题，提出在快速2D人群模拟器中微调预训练无地图点目标智能体，仅通过距离传感器和专用人群编码器感知行人，实现人感知导航行为。<br>
◆ 方法要点一：采用与3D场景同步的快速2D人群模拟器，行人仅通过智能体距离传感器和从头训练的人群编码器感知，无需渲染。<br>
◆ 方法要点二：人群行为（路径点链、停留、成群）由各场景导航网格程序化生成，而非逐环境手工制作，人感知行为完全从仿真RL训练中涌现。<br>
◆ 方法要点三：扩展输入模态并在动作空间中加入显式等待动作，在不降低基础导航能力的前提下扩展社交能力。<br>
◆ 主要结果：仿真中表现出强导航与人群合规行为；部署于差速驱动服务机器人并在三项现场研究中评估（含24人用户研究），导航性能与基线持平，同时涌现出在门口受阻时让行而非绕行、在盲区交叉口减速等关键社交导航行为。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12609">HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning</a><p>论文针对复杂不平地形下人体感知的人形机器人导航问题，提出一种分层深度强化学习框架HU2NUT，通过两阶段训练与四条学习流水线实现从仿真到实机的迁移。<br>
◆ 第一阶段训练低层运动教师策略，采用模仿式深度强化学习，利用特权地形信息和人类运动基元引导步态，再蒸馏出仅依赖本体感知的学生策略用于实际部署。<br>
◆ 并行训练高层导航策略，直接以序列化激光雷达扫描为输入，简化感知方式提升了导航性能与仿真到现实的迁移能力。<br>
◆ 第二阶段将学生策略状态引入导航策略，在不平整且有人群环境中基于全身人形模型联合训练，弥补简化模型忽略全身动力学与地形粗糙度的缺陷。<br>
◆ 大量基准测试验证了各策略的有效性，并在Unitree G1人形机器人上的硬件实验证实了仿真到现实的迁移能力。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.07016">EleNav: Sim-to-Real Social Navigation in Dynamic Elevator Scenes with a Code World Model</a><p>EleNav针对机器人在动态电梯场景中与行人 courteous 共乘的难题，提出用代码世界模型在仿真中学习社交导航并零样本迁移到真实机器人的方法。<br>
◆ 方法要点：代码世界模型自动生成涵盖行人、门和场景几何的交互仿真世界，支撑交互感知动作分块策略从相机与LiDAR联合推理。<br>
◆ 方法要点：部署时通过预测行人运动在执行前修正不安全动作，实现安全的优先权冲突解决。<br>
◆ 实验结果：480个仿真测试世界中成功率达94.6±1.0%，社会合规率94.7±0.8%，优于ACT、Diffusion Policy和Flow Matching。<br>
◆ 实验结果：480次真实轨迹回放中成功率91.7%，对比基线为77.1%–85.4%。<br>
◆ 实验结果：在真实电梯大厅的Unitree A2-W轮腿机器人上，60次试验成功56次，成功率93.3%。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2510.23509">Logic-Guided Socially-aware Robot Navigation World Model</a><p>论文针对现有基于大语言模型的导航模型场景描述松散、规划时缺乏逻辑一致性约束的问题，提出NaviWM——一种面向大语言模型的社交感知机器人导航世界模型插件框架。<br>
◆ 框架由两部分组成：捕获状态级信息与语义级线索的世界模型模块，以及引导大语言模型进行逻辑推理的演绎推理模块。<br>
◆ 将社会规范形式化为一阶逻辑谓词，使对场景信息的推理可解释、可验证。<br>
◆ 通过结构化世界模型表征与逻辑驱动的推理架构，增强大语言模型导航模型的避障能力。<br>
◆ 实验表明NaviWM提升了所评估大语言模型主干的成功率，并在GPT-5上降低了两种人群密度设置下的归一化社会规范违规。<br>
◆ 结果证明将结构化世界建模与逻辑推理融入基于大语言模型的社交感知导航具有显著优势。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06297">RoboLINE: Learning Interaction-Aware Navigation from Egocentric Human Videos</a><p>RoboLINE针对动态多人环境中机器人需同时安全导航并朝向活跃说话者的“交互感知导航”任务，提出首个从自我中心人类视频学习的多模态框架，以解决多人视听动态难以仿真、人类示范中导航转向与自发转头纠缠、人机物理与安全约束差异三大挑战。<br>
◆ 方法上以3D实体感知视觉与空间音频融合，预测朝向活跃说话者的注视并转化为带时序的Look控制信号，实现说话者朝向与导航路径的解耦。<br>
◆ 通过真实到仿真强化学习与动作重定向，将学习到的人类运动适配为安全的人形机器人动作。<br>
◆ 在未见与零样本场景中，取得无碰撞到达、路径效率与及时朝向活跃说话者的最优表现。<br>
◆ 单GPU上实现10 FPS感知流、低于100毫秒的注视预测，以及每2秒动作块0.45秒的推理速度。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03432">Prediction-Conditioned Reach-Avoid Control Barrier Value Functions</a><p>本文针对预测型规划器在预测时域外可能陷入必然碰撞、而经典可达性方法又过于保守的问题，提出预测条件化的避碰-可达框架，将预测轨迹下的避碰与预测窗口内脱离最坏情况不安全集相结合。<br>
◆ 构建预测条件化避碰-可达值函数，使其在最小干预安全滤波器中充当障碍函数，从而对预测行为保证无限时域安全。<br>
◆ 关键创新在于把预测轨迹条件嵌入值函数：机器人依据预测的智能体轨迹避碰，同时在预测窗口内主动驶出最坏情况不安全集，兼顾安全性与非保守性。<br>
◆ 为实时处理多个随机智能体，提出GPU并行化的粒子式机会约束滤波扩展，利用以预测动作序列为条件的学习型避碰-可达值函数。<br>
◆ 在最多10个行人的多智能体人群导航场景中评估，碰撞次数显著少于标准可达性基线和机会约束MPC基线。<br>
◆ 运行效率与表现最好的基线相当，验证了方法在安全性与效率之间的良好折中。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41562">RANGER: Learning Socially Aware Visual Navigation Skills via Guided Exploration and Refinement</a><p>针对人机交互场景下社交导航示范稀缺、强化后训练难以探索预训练分布外行为的问题，论文提出RANGER统一框架，通过富交互预训练与引导式强化后训练学习多样化社交导航技能。<br>
◆ 方法上先用多种导航专家和关节化行人采集富交互示范，微调出具备行人感知能力的视觉导航策略作为基础。<br>
◆ 提出Ranger-GRPO，在在线后训练中用可微的技能专属能量函数引导随机流采样，使探索偏向有潜力的交互行为。<br>
◆ 再用轨迹奖励计算组相对优势，将探索到的行为强化并蒸馏进策略。<br>
◆ 实验表明RANGER在动态导航基准上提升了导航有效性与交互安全性，优于基线。<br>
◆ 单一策略展现出多种社交导航技能，并可直接迁移到真实机器人的人机环境导航中。</p></td></tr>
</tbody>
</table>

<p><strong>SLAM</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
</tbody>
</table>

<p><strong>几何退化与可观测性</strong></p>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2608.19522">LF-GICP: Parameter-Free Degeneracy-Aware LiDAR Odometry via a Voxel-Normal Localizability Field</a><p>本文针对激光雷达里程计在隧道、走廊等几何退化环境中沿不可观测轴无界漂移、现有退化处理需按环境调参的问题，提出一种无需调参的退化感知方法。<br>
◆ 指出现有体素化GICP中协方差正则化会人为掩盖平移退化，使GN Hessian无法反映真实可观测性。<br>
◆ 提出无正则化的体素法向可定位性场，并用两个统计量刻画退化：归一化比例f0检测方向各向异性，绝对单体素质量λ0区分信息缺失（隧道）与信息稀释（稠密开阔场景）。<br>
◆ 用时间中值门控融合两个统计量，触发Fisher信息对应加权，实现自适应退化处理。<br>
◆ 仅在两条短序列上按固定规则标定一次后冻结参数，在相同评测协议下取得最低KITTI相对平移误差0.865%，并在GEODE隧道、MulRan和HeLiPR均值上优于重跑的基线方法，且无需重新调参即可泛化到四种传感器类型。<br>
◆ 实证表明直线均匀隧道沿轴向对纯激光雷达配准仍本质不可观测。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><p>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.38817">Subterra: An Open-Source Validated Benchmark for GNSS-Denied Tunnel Navigation</a><p>本文提出Subterra，一个面向GNSS拒止隧道导航的开源、经真实数据验证的基准环境，核心贡献在于让基准难度继承真实隧道几何而非人工设计。<br>
◆ 基于GEODE真实LiDAR重建351米扫掠隧道，并发布为MuJoCo环境与Gymnasium兼容POMDP接口。<br>
◆ 集成带噪平面LiDAR、漂移里程计和Unitree B2四足机器人，形成可学习的退化观测导航任务。<br>
◆ 提供可复现的18类199项指标评测套件，重建全局保真度达97.1%，合成LiDAR表面对真实参考误差仅2.46厘米。<br>
◆ 用PPO端到端训练在五个随机种子上取得90.02%±0.01%平均滚动覆盖率，验证基准虽难但可学习。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06255">Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes</a><p>本文针对3DGS SLAM在弱纹理或几何结构退化场景中相机跟踪不可靠的问题，提出CR-GS SLAM联合跟踪器，通过鲁棒G-ICP残差、地图到帧光度项与匀速运动先验的Gauss-Newton优化估计位姿。<br>
◆ 创新性地指出Hessian仅反映约束强度而非可靠性，残差相关时易过度自信，改用图像分块上的聚类鲁棒三明治估计器校正各信息项，降低相关残差方向上的置信度。<br>
◆ 针对整帧共享误差可能逃逸分块统计的问题，引入配准估计与运动先验之间的新息检验加以处理，使各信息源按估计的方向可靠性贡献约束。<br>
◆ 在TUM RGB-D和OpenLORIS数据集上，结构稀疏与自相似环境中ATE RMSE低于多种先进方法。<br>
◆ 在OpenLORIS走廊场景取得最低误差，较GS-ICP SLAM降低最高69%，较Spectral GS-SLAM降低21%。<br>
◆ 校正后的信息使平均归一化估计误差平方（ANEES）降低约2.3倍，同时在笔记本GPU上以27 FPS运行。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03804">Inverse Density Weighting for Degeneracy-Robust Point Cloud Registration in Information Imbalance Scenarios</a><p>在结构化环境中，各向异性表面法向分布会使点面配准的信息矩阵病态，密集方向压过稀疏弱方向，本文据此提出逆密度加权IDW。IDW通过双向软投票估计水平法向密度，并以归一化逆密度权重重新平衡方向贡献，无需辅助传感器或额外几何约束，同时直接作用于点面信息度量，统一了最小二乘优化IDW-LIO-O与信息形式滤波IDW-LIO-F，并为后者设计子体素统计法向估计器以稳定方向密度估计。<br>
◆ 提出逆密度加权机制，用双向软投票和归一化逆密度权重缓解信息失衡导致的退化。<br>
◆ 在点面信息度量上统一优化式与滤波式两种配准实现。<br>
◆ 设计子体素统计法向估计器，提升滤波实现中方向密度估计的稳定性。<br>
16个公开及自采序列实验表明，在弱方向仍有稀疏非零支撑时，该方法改善水平信息条件与轨迹精度，并在平衡场景保持精度和实时性。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.40511">DALIO: Degeneracy-Aware, Efficient LiDAR-Inertial Odometry with Adaptive Multi-Resolution Mapping</a><p>DALIO提出一种退化感知且高效的多分辨率LiDAR-惯性里程计框架，旨在复杂环境中实现鲁棒定位并显著降低计算复杂度。<br>
◆ 引入退化感知批选择模块，根据实时环境约束评估动态调整扫描配准所用点数，体现“按需计算”思想。<br>
◆ 设计退化抑制方法，过滤弱约束方向测量影响，避免退化模式噪声污染状态更新并提升估计稳定性。<br>
◆ 提出MultiMap自适应多分辨率建图策略，在保留关键原始点数据的同时选择性细化地图分辨率，降低内存并兼顾大小尺度定位。在公开数据集、多种无人机平台和资源受限嵌入式系统上的实验表明，DALIO保持有竞争力精度，相较FAST-LIO2运行时间最多降低68%，并在多种硬件上保持实时性能。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26083">Reference-Twist-Based Velocity-Domain Spatiotemporal Calibration for mmWave Radar, Event Camera, and IMU</a><p>论文针对毫米波雷达、事件相机与IMU跨模态标定中目标、特征、点云或位姿关联难以建立的问题，提出参考twist条件下的速度域时空标定框架。该方法利用刚性套件共享运动，将雷达多普勒、事件法向流和惯性测量回归到同一可信参考体twist，联合估计相对旋转、杆臂、时间偏移及传感器偏置与尺度，无需人工靶标、运动恢复结构或跨模态点云配准。<br>
◆ 将参考体twist作为条件输入而非待标定传感器，建立参考条件化的速度域跨模态标定模型。<br>
◆ 对比联合估计与参考条件估计，推导条件可辨识性、CRLB级协方差和偏差界，并明确条件信息有效的工况。<br>
◆ 利用室内和森林轴分离运动数据系统评估初始化、时间对齐、运动退化、参考输入敏感性和残差一致性。<br>
由于参考不增加物理可观性，估计仍受参考精度、同步、运动激励和投影多样性约束。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26550">Learning Wheel Motion Uncertainty for Degeneracy-Aware LiDAR-Inertial Odometry on Quadrupedal Wheel-Legged Robots</a> · <a href="https://weihairuo.github.io/wheel-motion-uncertainty/">代码</a><p>本文针对轮腿四足机器人在LiDAR几何约束退化时轮式运动学预测因打滑和失触而不可靠的问题，提出紧耦合LiDAR-惯性-运动学里程计框架，通过学习车轮运动不确定性实现退化感知的状态估计。<br>
◆ 方法上保留解析滚动预测，并利用本体感知历史学习逐轮、方向相关的过程协方差，使不确定性能够调节滚动预测的影响。<br>
◆ 估计器维护移动轮心状态，通过学习的不确定性经正运动学修正来约束滚动预测的权重。<br>
◆ 引入退化感知投影（DAP），在几何弱约束方向上抑制LiDAR约束，与不确定性学习机制互补。<br>
◆ 协方差网络（CovNet）通过可微分滤波器训练，使用仿真速度监督，并零微调部署到真实机器人。<br>
◆ 在室内数据集退化率最高的六个房间序列上，平均每序列位置RMSE较FAST-LIO2降低66.2%，较固定协方差变体降低31.0%；严重退化走廊中端点误差0.198 m，FAST-LIO2为7.531 m。</p></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2606.25699">SA-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Subspace-Aware Degeneracy Handling</a><p>◆提出SA-LIVO，面向LiDAR退化与视觉失效并存的LIVO场景，将方向选择性融合引入紧耦合LiDAR-惯性-视觉里程计。<br>
◆核心创新SAIF对联合LiDAR-视觉信息矩阵做特征分解，并在每个特征方向上用线性钳位软门控，削弱退化方向、完整保留可观方向。<br>
◆系统让视觉信息主要补偿LiDAR欠约束子空间，避免在LiDAR已充分约束方向重复注入信息或在退化时全状态分散补偿。<br>
◆LiDAR与视觉残差在共享线性化点的InEKF中联合优化，且视觉光度雅可比可预组装并跨迭代复用，显著降低计算开销。<br>
◆在29个序列和并发退化场景中，SA-LIVO达到强基线级精度并在对手发散时保持有界漂移，同时CPU实时运行且峰值内存降低3.6–6.3倍。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2604.02706">ALIVE-LIO: Degeneracy-Aware Learning of Inertial Velocity for Enhancing ESKF-Based LiDAR-Inertial Odometry</a> · <a href="https://github.com/cocel-postech/alive-lio">代码</a><p>针对窄视场LiDAR在长走廊、单墙等退化环境中LIO性能下降的问题，提出ALIVE-LIO框架，将深度神经网络预测的机体速度策略性融入经典ESKF以补偿LiDAR可观测性损失。<br>
◆ 核心思路是将神经网络预测的机体坐标系速度选择性融合进ESKF，仅在检测到退化时启用该预测。<br>
◆ 该设计为退化方向提供有效状态更新，同时保留ESKF的概率结构与一致性，兼具学习式运动估计的优势。<br>
◆ 在公开退化数据集及自采数据上评估，ALIVE-LIO显著降低退化环境下的位姿漂移。<br>
◆ 在32个序列中的22个取得排名第一的结果，并开源了代码。</p></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2606.21258">Spectral GS-SLAM: Observability-Aware, Degeneracy-Robust Tracking for Real-Time 3D Gaussian Splatting SLAM</a><p>◆提出Spectral GS-SLAM，将ICP跟踪与互补的特征约束结合，面向实时3D Gaussian Splatting SLAM中的退化与弱纹理场景。<br>
◆通过可观测性/谱分析识别ICP优化中的欠约束方向，并自适应补偿信息，缓解几何退化导致的病态和数值不稳定。<br>
◆补偿机制不干扰用于建图的共享高斯表示，在增强跟踪鲁棒性的同时保持3DGS实时建图框架的简洁性。<br>
◆引入高斯感知的平面性加权，利用3D高斯协方差刻画局部几何结构，指导几何与特征信息融合。<br>
◆在TUM RGB-D挑战序列上实现40.14 FPS，并在结构缺失和特征缺失环境中保持稳定跟踪。<br>
◆总体上，该方法在退化场景中保持轨迹完整性，同时在常规场景下维持有竞争力的精度与实时性。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12411">GLIO2: A GPU-Parallelized Tightly-Coupled LiDAR-Inertial-GNSS System for Robust and Real-Time Global Localization and Mapping</a><p>本文针对现有激光雷达-惯性-GNSS融合方法因增量地图漂移导致发散不可恢复、以及配准偏差被当作单一过度自信位姿约束而无法重加权的问题，提出紧耦合系统GLIO2，通过GPU并行前端在单一滑动窗口因子图中联合优化扫描到多扫描激光雷达、IMU预积分和原始GNSS测量。<br>
◆ 前端采用GPU并行架构，将激光雷达、IMU与原始GNSS观测在同一因子图内紧耦合优化，并可在边缘硬件上实时运行。<br>
◆ 配套离线后端复用相同缓存因子进行批量全局轨迹优化，30分钟4.51公里UrbanNav Whampoa序列约24秒完成。<br>
◆ 在UrbanNav、MARS-LVIG、M3DGR三个公开基准及自采无人机与车辆数据上，整体精度优于所评估系统。<br>
◆ 在5.66公里、最高96 km/h且所有基线均因激光雷达退化发散的桥梁场景中，仍保持1.6米水平精度。<br>
◆ 在NVIDIA Jetson Orin NX上完整流程约25 Hz运行，每扫描39.60毫秒，并承诺开源代码与数据集。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36753">Degeneracy-Orthogonal Geometric Constraints for LiDAR SLAM</a><p>本文针对长隧道、管道等轴向均匀走廊中LiDAR SLAM沿特征薄弱行进方向的纵向漂移与结构退化问题，提出退化的正交几何约束方案。该方案不再仅依赖局部扫描匹配，而是利用横截面地标如管接头、结构环沿退化轴提供度量约束。<br>
◆ 提出结构对齐的横截面地标描述子DeCOD，通过相对于估计边界轮廓的带符号法向偏差参数化细微表面差异。<br>
◆ 在匹配中显式解决航向歧义，并通过畸变估计解耦一阶轮廓误差，提升近似相同剖面地标的区分与检索鲁棒性。<br>
◆ 将匹配地标构建为几何因子，在位姿图优化中约束横截面位置和走廊轴对齐，从而修正纵向漂移且不约束绕公共轴旋转。<br>
◆ 在公开基准和现场实验中，DeCOD优于标准3D描述子，并可跨不同里程计前端稳定轨迹、可靠抑制几何退化下的纵向漂移。</p></td></tr>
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
<tr><td>2025.12.02</td><td><a href="https://arxiv.org/pdf/2503.02050">DYNEMO-SLAM: Dynamic Entity and Motion-Aware 3D Scene Graph SLAM</a><p>本论文针对动态环境中传统SLAM将运动实体视为离群点而丢弃信息、导致在静态特征稀缺场景下性能退化的问题，提出了一种融合动态实体建模与位姿估计的三维场景图SLAM框架。<br>
◆ 创新性地将动态实体的位姿估计纳入SLAM后端统一图优化，联合优化机器人轨迹、动态实体位姿与环境结构。<br>
◆ 引入语义运动先验和动态实体感知约束，使系统能够将动态实体作为持久地标加以利用而非简单剔除。<br>
◆ 设计动态关键帧选择策略与语义回环预过滤机制，持续适应场景变化并过滤不一致观测，提升高度动态环境下的鲁棒性。<br>
◆ 仿真与真实实验表明，相比基线方法ATE降低49.97%，在保持实时性能的同时实现了更鲁棒的定位与更丰富的场景表示。</p></td></tr>
<tr><td>2025.11.26</td><td><a href="https://arxiv.org/pdf/2511.21189">Dual Preintegration for Relative State Estimation</a><p>论文针对双移动智能体六自由度相对状态估计中参考平台非线性旋转导致线性化误差累积、估计漂移与不一致的问题，提出融合两个平台IMU预积分的双预积分方法作为运动学约束。<br>
◆ 创新性地将两个平台的IMU预积分联合构建为连续相对状态的运动学观测，支持高效重线性化以抑制线性化误差。<br>
◆ 对系统状态进行了可观测性分析，并解析推导了相应的零空间。<br>
◆ 通过仿真模拟参考平台多次非线性旋转，与现有SOTA算法对比验证了所提方法的精度优势。<br>
◆ 在VR控制器跟踪的实地实验中，从偏置可观测性、非线性旋转和背景纹理等角度与SOTA算法比较。<br>
◆ 结果表明所提方法在精度和鲁棒性上均优于现有SOTA算法。</p></td></tr>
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

</details>

<h1>空间智能</h1>

<h2 id="三维重建">三维重建</h2>

[查看全部 328 篇 →](./docs/topics/三维重建.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.48154">Roadside-Aided Drift Correction for Streaming Visual Reconstruction</a> · <a href="https://github.com/DarrenWong/rsi_recon">代码</a><p>论文针对车载视频实时流式三维重建在长距离城市行驶中尺度与航向误差累积导致地图漂移的问题，提出利用路侧激光雷达观测辅助校正漂移的方法。<br>
◆ 创新性地将标定后的路侧激光雷达车辆位置锚点与消费级GNSS定位及流式重建的相对运动融合，构建位置-偏航-尺度因子图进行联合优化。<br>
◆ 通过优化后的位姿与尺度将局部点云地图统一到共同地理坐标系中，实现漂移校正。<br>
◆ 在两条密集城市长序列上，该方法将原始流式重建的三维RMSE从119.15米和379.48米分别降至8.18米和11.81米。<br>
◆ 在较长序列上取得所有对比方法中最低误差，在较短序列上取得所有输出全程结果方法中最低误差。<br>
◆ 在距路侧站点50米范围内，路侧锚点使剩余误差分别降低74%和60%。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46116">Separating Look-Alike Places and Aligning Revisits in Feed-Forward 3D Reconstruction</a><p>论文针对重复布局环境中前馈三维重建易将相似但不同的地点合并、且难以对齐多次重访的问题，提出里程计引导的重建方法Odo3R。<br>
◆ 方法上，用冻结的前馈模型π³在连续帧的重叠窗口上估计视觉里程计，并通过共享帧将局部轨迹串联起来。<br>
◆ 设计可训练的位姿注入模块，将尺度归一化的相对里程计位姿融入稀疏关键帧的全局注意力中，使模型在一次前向传播中同时预测相机位姿和稠密点图。<br>
◆ 训练序列特意包含两类冲突场景：视觉相似但里程计判定分离的房间，以及里程计无法对齐的重访。<br>
◆ 提出并将在发布渲染训练酒店的同时发布HotelTwins基准，包含渲染与真实酒店数据，并在HM3D-Twins等基准上评测分离房间与对齐重访的联合成功率。<br>
◆ 在HotelTwins-Real上，Odo3R将基座模型π³的联合成功AUC从0.03提升到0.79，并可在Pi3X、VGGT和MapAnything等不同基座模型上泛化改进。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.45777">SurfInst-GS: Surface-Aligned Contrastive Instance Gaussian Splatting SLAM with Lightweight Semantic Purification and Multi-Plane Editing</a> · <a href="https://github.com/zhenzhongcao/SurfInst-GS">代码</a><p>本文针对开放词汇3D实例理解与可编辑SLAM中语言特征蒸馏内存开销大、跨边界特征渗漏及建图速度低的问题，提出解耦式RGB-D 3DGS SLAM框架SurfInst-GS，融合表面对齐实例建图、轻量语义净化与多平面编辑。<br>
◆ 在线建图约30 FPS，结合最小轴表面平坦度正则、紧凑12维单位球对比实例场与语义梯度高斯分裂，并以0.33秒闭式可见性提升完成实例映射。<br>
◆ 离线仅需4.07秒且无需多模态大模型，通过Top-3高清SigLIP2裁剪、双空间Z-score融合、亲和度合并与3D连通分量双边CRF实现语义净化。<br>
◆ 采用正交1-3支撑平面分解，支持2-3秒交互式多平面3DGS修复编辑。<br>
◆ 在Replica上取得37.37 dB PSNR、0.3219 Global-102 mIoU、55.13%单查询mAcc（综合第一，建图快约30倍）及96.57%空洞alpha填充率。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45434">Fast Active Reconstruction by Omnidirectional View</a> · <a href="https://github.com/Insta360-Research-Team/FAR">代码</a><p>本文针对现有透视相机主动重建需频繁调整视角、视野受限的问题，提出利用全景全向观测实现无人机快速主动三维重建的FAR闭环框架。<br>
◆ 提出球面射线适配器SRA，将同步相机位姿融入透视VGGT-Ω，实现具有跨窗口一致性的流式度量全景深度预测。<br>
◆ 设计自适应初始化机制，根据场景尺度自动配置规划参数，从而高效适应多样化环境探索。<br>
◆ 构建统一全景仿真平台，支持实时点云输出与标准化规划器接口，并建立含全景观测、精确位姿和真值几何的大规模基准。<br>
◆ 实验表明FAR在规划与重建上均优于现有方法；仅用RGB全景即达83.3%覆盖率和1017米平均路径，超过使用真值深度的MAGICIAN（79.4%，1400米）。<br>
◆ 仿真器、基准与模型已开源，支撑系统化评估与后续研究。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44390">CRISP-SLAM: Calibration-Free Rotation-Consistent Feed-Forward-Guided Monocular SLAM for Kilometer-Scale Driving</a><p>CRISP-SALM针对无标定单目SLAM在公里级驾驶中因系统性旋转偏差导致轨迹漂移的问题，提出用多视几何观测约束前馈视觉几何先验的无标定、旋转一致框架。<br>
◆ 利用网络深度过滤违反静态场景视差的运动车辆轨迹，并通过中值共识融合稠密几何、静态几何与神经旋转三路流以抑制交通离群值。<br>
◆ 构建统一因子图联合优化关键帧位姿、度量尺度、共享相机内参与系统性网络旋转偏差。<br>
◆ 针对平面运动中焦距误差与旋转偏差局部耦合的问题，仅在回环提供充分全局几何信息时精化相机内参。<br>
◆ 在约160公里公开基准与真实驾驶路线上无先验标定评估，KITTI平均RMSE达2.17米、KITTI-360达8.62米，较最强基线分别降低69%和74%。<br>
◆ 在11条真实驾驶路线上几何平均误差较最强基线降低54%，全面超越现有几何与2.17米级前馈SLAM方法。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41688">ActMVS++: Online Monocular Active Reconstruction with Accurate Pose Estimation and Hierarchical Planning</a><p>ActMVS++针对无人机在未知环境中单目主动重建时面临里程计漂移、传感器噪声和传感载荷受限的问题，提出了一种在线单目主动重建系统，联合进行位姿估计、运动规划与三维建图。<br>
◆ 系统分离导航与重建位姿流：机载里程计支持度量飞行控制和航点执行，重建位姿由双视图几何初始化并基于高斯地图优化。<br>
◆ 采用分层规划器协调全局场景遍历与局部下一最佳视图搜索，并通过视图因子图选择共视参考用于多视图立体深度估计和增量地图更新。<br>
◆ 在Replica的两种模拟里程计漂移水平下，ActMVS++均优于三个对比的主动重建基线。<br>
◆ AirSim实验验证了位姿估计与规划设计在真实里程计条件下的有效性。<br>
◆ 真实无人机实验进一步证明了完整在线闭环系统用于室内单目重建的可行性。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41679">PACE: Proxy-Assisted Continuous Exploration for UAV Active Scene Reconstruction</a><p>本文针对无人机主动重建中顺序建图规划执行中断采集、单纯高效探索又导致覆盖缺口和多视角约束不足的问题，提出PACE框架，将高效连续探索与异步重建反馈统一起来。<br>
◆ 提出路线条件视角增强机制，在运动预算内权衡边际覆盖增益与插入成本，选择性补充路线以填补空间缺口。<br>
◆ 设计轻量级局部高斯代理，通过额外监督带来的留出几何改进评估区域观测需求，实现异步反馈引导视角与轨迹调整，且不阻塞重规划和飞行。<br>
◆ 采集的RGB-D图像与相机位姿用于离线优化2D高斯泼溅模型以获高保真重建。<br>
◆ 在Replica和自建大规模室内基准ActAirsim上，PACE在同等总时间预算下显著缩短在线采集时间，同时提升覆盖率和渲染质量。<br>
◆ 真实无人机实验验证了该连续采集流水线的实际可行性。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41122">HyViGS-SLAM: Hybrid Gaussian Splatting SLAM with Classical Visual-Inertial Estimation and Geometric Foundation Model</a> · <a href="https://geneta2580.github.io/HyViGS-SLAM.io/">代码</a><p>本文针对GS-SLAM在定位精度、渲染质量与计算效率之间难以平衡的问题，提出HyViGS-SLAM，将经典视觉惯性估计与几何基础模型以异步架构结合。<br>
◆ 采用异步架构：经典视觉惯性估计器实时输出位姿，几何基础模型通过前馈推理提供稠密几何先验，避免学习式稠密视觉估计的高计算开销。<br>
◆ 高斯建图器利用上述几何先验增量式构建并优化地图，弥补经典稀疏SLAM几何先验不足的缺陷。<br>
◆ 在建图效率上，将高斯地图扩展与优化组织为批次级处理，并将密度控制与优化迭代次数解耦。<br>
◆ 在多个真实数据集上取得有竞争力的定位精度与高质量渲染，同时降低计算与内存需求。<br>
◆ 在ORI序列R03-R05上，帧率达VINGS-Mono和VIGS-SLAM的2.36至3.02倍，峰值GPU内存占用降低57.9%至71.8%。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36944">VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction</a><p>本文针对VGGT等前馈三维重建模型在长序列上因密集跨帧注意力导致的高开销、长程几何不一致和尺度漂移问题，提出免训练的VGGT-Confluence框架，利用参考帧Token引导选择性跨窗口通信。<br>
◆ 通过分析发现VGGT存在“帧汇”现象，即参考帧的Camera与Register Token在跨帧注意力中单位Token受关注度显著偏高且各注意力头差异明显。<br>
◆ 方法在每个窗口的每个全局注意力层选择互补支持窗口，并自适应控制各注意力头对远端参考Token和Patch Token的访问。<br>
◆ 进一步由稀疏采样帧构建参考重建层级，在逐渐增长的时间跨度上约束窗口间相对尺度。<br>
◆ 在室内与驾驶基准上取得最优长序列跟踪与重建结果，如KITTI Odometry平均ATE RMSE 15.891米，1000帧ScanNet-50上ATE 0.131米、Chamfer距离0.373米。<br>
◆ 在KITTI前三段各1000帧上，相比VGGT-Long运行时间降低21.6%，相比VGGT*峰值GPU显存降低66.2%。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.35513">Driving-LRM: 4D Large Reconstruction Model for Driving Scenes</a> · <a href="https://driving-lrm.github.io/">代码</a><p>本文针对真实驾驶数据中复杂运动动态、多样场景外观与稀疏传感器观测导致高保真驾驶仿真难以实现的问题，提出Driving-LRM，一个面向驾驶场景的4D大重建模型，核心是时空BEV解码器。<br>
◆ 该解码器将多视图token提升为逐时间步的体素体积，实现从2D观测到3D时空表示的转换。<br>
◆ 通过以patch为中心的查询，结合多尺度时间交叉注意力和帧级空间交叉注意力进行精细化特征融合。<br>
◆ 采用前馈式重建范式，可直接将真实世界视频序列转换为可靠且时间连贯的3D表示，无需逐场景优化。<br>
◆ 为高保真驾驶仿真和自动驾驶感知、规划与策略学习提供了可扩展的时空一致渲染基础，有助于缩小sim-to-real差距。<br>
◆ 方法兼顾复杂运动动态与多样场景外观，在稀疏观测条件下仍能保持时空一致性，支撑规模化仿真数据生成。</p></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.33696">MPGS-SLAM: Robust Metric Gaussian Splatting SLAM from a Single Plenoptic Camera</a><p>本文针对单目SLAM缺乏度量尺度、现有聚焦式光场相机系统仅停留在稀疏里程计且高斯泼溅SLAM无法从单相机获得度量尺度的问题，提出首个面向单聚焦光场相机的在线度量高斯泼溅SLAM系统MPGS-SLAM。<br>
◆ 将光场解码深度引入度量光束法平差，构建以深度为度量锚点的学习式稠密BA，使位姿与地图在各阶段均具度量尺度，并用每关键帧单尺度抑制深度误差对轨迹的扭曲。<br>
◆ 按结构而非噪声对深度误差分层建模：每相机一次性标定的系统偏差、在线度量尺度对齐消除的逐帧尺度误差（保留先验绝对尺度）、以及作为权重的逐像素噪声。<br>
◆ 采用带保护的光束法平差步骤，在快速运动和低纹理路段保持跟踪稳定。<br>
◆ 在LiFMCR上度量轨迹误差从PRISM-VO的84.86 mm降至7.06 mm，困难序列从413.97 mm降至11.55 mm，并在SSPVO数据集上有效迁移。<br>
◆ 提出首个可用参考深度传感器评估光场SLAM地图深度的数据集LiFLab，在其四段记录上取得最低轨迹误差和无缩放最低深度误差。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30703">MiND-SLAM: A Microcontroller-deployable Neural Dense SLAM</a><p>MiND-SLAM首次实现了完全在超低功耗微控制器上运行的神经稠密SLAM系统，解决了现有神经SLAM算法依赖高算力GPU且内存占用高达数GB而无法部署于资源受限设备的问题，其方法是在Co-SLAM基础上进行面向MCU的系统性重构。<br>
◆ 提出高效关键帧选择与像素采样策略，大幅降低冗余计算与存储开销。<br>
◆ 采用无反向传播的位姿精化方法，避免MCU难以承受的梯度计算负担。<br>
◆ 引入量化感知学习，使网络参数能在低比特精度下保持地图表示质量。<br>
◆ 在TUM RGB-D、Replica和Synthetic数据集上，内存占用最多降低437倍，每帧运算量最多减少417倍，轨迹误差最坏仅从0.9厘米增至2.2厘米（Replica），地图误差最坏从2.7厘米增至4.6厘米（Synthetic）。<br>
◆ 部署于GWT GAP9微控制器后以1.9帧/秒运行，功耗仅56毫瓦，功耗包络比NVIDIA RTX4080 GPU峰值小5700倍，为资源受限机器人与电池供电嵌入式系统开辟了新方向。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28172">CrossViewReasoner: Spatial Reasoning for Active Perception</a><p>论文针对跨视角主动感知中现有方法仅对固定图像集推理、缺乏主动补充观测证据的问题，提出CrossViewReasoner框架，通过层次化问答数据集CrossView3D学习跨视角空间推理，并将其迁移到主动感知任务。<br>
◆ 构建CrossView3D数据集，在局部视觉结构、跨视角物理实体关联和全局空间关系三个层次提供监督信号。<br>
◆ 在CrossView3D上微调视觉语言模型，仅通过任务特定提示将空间推理能力迁移至主动感知，无需额外的视点规划监督或任务特定参数更新。<br>
◆ 研究跨视角主动定位与主动重建两个下游任务，模型可选择或预测额外视点以改进相对位姿估计，并反复获取信息量大的观测以提升场景覆盖与重建质量。<br>
◆ 在独立SpatialUAV基准上验证了所学空间推理能力的迁移效果。<br>
◆ 通过多种几何位姿估计器、CARLA仿真和真实校园场景的实验表明，同一微调VLM可指导不同视点规划接口和序列观测获取。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2608.02304">Ergodic Trajectory Optimization for Active Scene Reconstruction</a> · <a href="https://github.com/spikelab-jhu/trace-active-reconstruction">代码</a><p>本文针对主动场景重建中贪心下一最佳视角方法因短视规划导致效率低下的问题,提出基于遍历性覆盖的全局轨迹优化框架TRACE。<br>
◆ 将主动重建重新建模为遍历性覆盖问题,使传感器轨迹的时间平均空间统计量匹配由地图导出的目标信息分布,实现全局结构感知的路径规划。<br>
◆ 在线从地图的不确定性与可见性中推导目标信息分布,让规划器动态响应建图状态变化。<br>
◆ 提出核遍历性水平规划器,结合梯度流与足迹消减机制,生成长视域且信息高效的轨迹。<br>
◆ 打通建图与轨迹优化的闭环,避免感知资源在视点间转移过程中的浪费。<br>
在Replica数据集上,TRACE相比NBV基线在PSNR上提升1.5 dB,验证了所提方法的有效性。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26849">LORE: Streaming 3D Reconstruction with Local Recurrent Memory</a> · <a href="https://embodiedvision.github.io/lore/">代码</a><p>LORE针对移动机器人在连续观测流中进行有界计算与内存的流式三维重建时，循环几何模型长期轨迹易漂移的问题，提出用局部几何监督将循环状态训练为以观察者为中心的工作记忆。<br>
◆ 方法要点：重新思考循环状态应保留什么，利用局部几何监督训练循环状态作为观察者中心的工作记忆，而非依赖额外内存管理模块或特殊更新规则。<br>
◆ 创新点：证明该状态会随相机移动隐式重新锚定，保留附近几何并逐渐遗忘离开视野的区域。<br>
◆ 实验结果表明：在长时程预测精度上优于先前的循环方法，且无需增加内存管理模块或专用更新规则。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.48154">Roadside-Aided Drift Correction for Streaming Visual Reconstruction</a> · <a href="https://github.com/DarrenWong/rsi_recon">代码</a><details><summary>摘要</summary>论文针对车载视频实时流式三维重建在长距离城市行驶中尺度与航向误差累积导致地图漂移的问题，提出利用路侧激光雷达观测辅助校正漂移的方法。<br>
◆ 创新性地将标定后的路侧激光雷达车辆位置锚点与消费级GNSS定位及流式重建的相对运动融合，构建位置-偏航-尺度因子图进行联合优化。<br>
◆ 通过优化后的位姿与尺度将局部点云地图统一到共同地理坐标系中，实现漂移校正。<br>
◆ 在两条密集城市长序列上，该方法将原始流式重建的三维RMSE从119.15米和379.48米分别降至8.18米和11.81米。<br>
◆ 在较长序列上取得所有对比方法中最低误差，在较短序列上取得所有输出全程结果方法中最低误差。<br>
◆ 在距路侧站点50米范围内，路侧锚点使剩余误差分别降低74%和60%。</details></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46116">Separating Look-Alike Places and Aligning Revisits in Feed-Forward 3D Reconstruction</a><details><summary>摘要</summary>论文针对重复布局环境中前馈三维重建易将相似但不同的地点合并、且难以对齐多次重访的问题，提出里程计引导的重建方法Odo3R。<br>
◆ 方法上，用冻结的前馈模型π³在连续帧的重叠窗口上估计视觉里程计，并通过共享帧将局部轨迹串联起来。<br>
◆ 设计可训练的位姿注入模块，将尺度归一化的相对里程计位姿融入稀疏关键帧的全局注意力中，使模型在一次前向传播中同时预测相机位姿和稠密点图。<br>
◆ 训练序列特意包含两类冲突场景：视觉相似但里程计判定分离的房间，以及里程计无法对齐的重访。<br>
◆ 提出并将在发布渲染训练酒店的同时发布HotelTwins基准，包含渲染与真实酒店数据，并在HM3D-Twins等基准上评测分离房间与对齐重访的联合成功率。<br>
◆ 在HotelTwins-Real上，Odo3R将基座模型π³的联合成功AUC从0.03提升到0.79，并可在Pi3X、VGGT和MapAnything等不同基座模型上泛化改进。</details></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.45777">SurfInst-GS: Surface-Aligned Contrastive Instance Gaussian Splatting SLAM with Lightweight Semantic Purification and Multi-Plane Editing</a> · <a href="https://github.com/zhenzhongcao/SurfInst-GS">代码</a><details><summary>摘要</summary>本文针对开放词汇3D实例理解与可编辑SLAM中语言特征蒸馏内存开销大、跨边界特征渗漏及建图速度低的问题，提出解耦式RGB-D 3DGS SLAM框架SurfInst-GS，融合表面对齐实例建图、轻量语义净化与多平面编辑。<br>
◆ 在线建图约30 FPS，结合最小轴表面平坦度正则、紧凑12维单位球对比实例场与语义梯度高斯分裂，并以0.33秒闭式可见性提升完成实例映射。<br>
◆ 离线仅需4.07秒且无需多模态大模型，通过Top-3高清SigLIP2裁剪、双空间Z-score融合、亲和度合并与3D连通分量双边CRF实现语义净化。<br>
◆ 采用正交1-3支撑平面分解，支持2-3秒交互式多平面3DGS修复编辑。<br>
◆ 在Replica上取得37.37 dB PSNR、0.3219 Global-102 mIoU、55.13%单查询mAcc（综合第一，建图快约30倍）及96.57%空洞alpha填充率。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45434">Fast Active Reconstruction by Omnidirectional View</a> · <a href="https://github.com/Insta360-Research-Team/FAR">代码</a><details><summary>摘要</summary>本文针对现有透视相机主动重建需频繁调整视角、视野受限的问题，提出利用全景全向观测实现无人机快速主动三维重建的FAR闭环框架。<br>
◆ 提出球面射线适配器SRA，将同步相机位姿融入透视VGGT-Ω，实现具有跨窗口一致性的流式度量全景深度预测。<br>
◆ 设计自适应初始化机制，根据场景尺度自动配置规划参数，从而高效适应多样化环境探索。<br>
◆ 构建统一全景仿真平台，支持实时点云输出与标准化规划器接口，并建立含全景观测、精确位姿和真值几何的大规模基准。<br>
◆ 实验表明FAR在规划与重建上均优于现有方法；仅用RGB全景即达83.3%覆盖率和1017米平均路径，超过使用真值深度的MAGICIAN（79.4%，1400米）。<br>
◆ 仿真器、基准与模型已开源，支撑系统化评估与后续研究。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44390">CRISP-SLAM: Calibration-Free Rotation-Consistent Feed-Forward-Guided Monocular SLAM for Kilometer-Scale Driving</a><details><summary>摘要</summary>CRISP-SALM针对无标定单目SLAM在公里级驾驶中因系统性旋转偏差导致轨迹漂移的问题，提出用多视几何观测约束前馈视觉几何先验的无标定、旋转一致框架。<br>
◆ 利用网络深度过滤违反静态场景视差的运动车辆轨迹，并通过中值共识融合稠密几何、静态几何与神经旋转三路流以抑制交通离群值。<br>
◆ 构建统一因子图联合优化关键帧位姿、度量尺度、共享相机内参与系统性网络旋转偏差。<br>
◆ 针对平面运动中焦距误差与旋转偏差局部耦合的问题，仅在回环提供充分全局几何信息时精化相机内参。<br>
◆ 在约160公里公开基准与真实驾驶路线上无先验标定评估，KITTI平均RMSE达2.17米、KITTI-360达8.62米，较最强基线分别降低69%和74%。<br>
◆ 在11条真实驾驶路线上几何平均误差较最强基线降低54%，全面超越现有几何与2.17米级前馈SLAM方法。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41688">ActMVS++: Online Monocular Active Reconstruction with Accurate Pose Estimation and Hierarchical Planning</a><details><summary>摘要</summary>ActMVS++针对无人机在未知环境中单目主动重建时面临里程计漂移、传感器噪声和传感载荷受限的问题，提出了一种在线单目主动重建系统，联合进行位姿估计、运动规划与三维建图。<br>
◆ 系统分离导航与重建位姿流：机载里程计支持度量飞行控制和航点执行，重建位姿由双视图几何初始化并基于高斯地图优化。<br>
◆ 采用分层规划器协调全局场景遍历与局部下一最佳视图搜索，并通过视图因子图选择共视参考用于多视图立体深度估计和增量地图更新。<br>
◆ 在Replica的两种模拟里程计漂移水平下，ActMVS++均优于三个对比的主动重建基线。<br>
◆ AirSim实验验证了位姿估计与规划设计在真实里程计条件下的有效性。<br>
◆ 真实无人机实验进一步证明了完整在线闭环系统用于室内单目重建的可行性。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41679">PACE: Proxy-Assisted Continuous Exploration for UAV Active Scene Reconstruction</a><details><summary>摘要</summary>本文针对无人机主动重建中顺序建图规划执行中断采集、单纯高效探索又导致覆盖缺口和多视角约束不足的问题，提出PACE框架，将高效连续探索与异步重建反馈统一起来。<br>
◆ 提出路线条件视角增强机制，在运动预算内权衡边际覆盖增益与插入成本，选择性补充路线以填补空间缺口。<br>
◆ 设计轻量级局部高斯代理，通过额外监督带来的留出几何改进评估区域观测需求，实现异步反馈引导视角与轨迹调整，且不阻塞重规划和飞行。<br>
◆ 采集的RGB-D图像与相机位姿用于离线优化2D高斯泼溅模型以获高保真重建。<br>
◆ 在Replica和自建大规模室内基准ActAirsim上，PACE在同等总时间预算下显著缩短在线采集时间，同时提升覆盖率和渲染质量。<br>
◆ 真实无人机实验验证了该连续采集流水线的实际可行性。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41122">HyViGS-SLAM: Hybrid Gaussian Splatting SLAM with Classical Visual-Inertial Estimation and Geometric Foundation Model</a> · <a href="https://geneta2580.github.io/HyViGS-SLAM.io/">代码</a><details><summary>摘要</summary>本文针对GS-SLAM在定位精度、渲染质量与计算效率之间难以平衡的问题，提出HyViGS-SLAM，将经典视觉惯性估计与几何基础模型以异步架构结合。<br>
◆ 采用异步架构：经典视觉惯性估计器实时输出位姿，几何基础模型通过前馈推理提供稠密几何先验，避免学习式稠密视觉估计的高计算开销。<br>
◆ 高斯建图器利用上述几何先验增量式构建并优化地图，弥补经典稀疏SLAM几何先验不足的缺陷。<br>
◆ 在建图效率上，将高斯地图扩展与优化组织为批次级处理，并将密度控制与优化迭代次数解耦。<br>
◆ 在多个真实数据集上取得有竞争力的定位精度与高质量渲染，同时降低计算与内存需求。<br>
◆ 在ORI序列R03-R05上，帧率达VINGS-Mono和VIGS-SLAM的2.36至3.02倍，峰值GPU内存占用降低57.9%至71.8%。</details></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36944">VGGT-Confluence: Frame Sinks as Bridges for Consistent Long-Sequence 3D Reconstruction</a><details><summary>摘要</summary>本文针对VGGT等前馈三维重建模型在长序列上因密集跨帧注意力导致的高开销、长程几何不一致和尺度漂移问题，提出免训练的VGGT-Confluence框架，利用参考帧Token引导选择性跨窗口通信。<br>
◆ 通过分析发现VGGT存在“帧汇”现象，即参考帧的Camera与Register Token在跨帧注意力中单位Token受关注度显著偏高且各注意力头差异明显。<br>
◆ 方法在每个窗口的每个全局注意力层选择互补支持窗口，并自适应控制各注意力头对远端参考Token和Patch Token的访问。<br>
◆ 进一步由稀疏采样帧构建参考重建层级，在逐渐增长的时间跨度上约束窗口间相对尺度。<br>
◆ 在室内与驾驶基准上取得最优长序列跟踪与重建结果，如KITTI Odometry平均ATE RMSE 15.891米，1000帧ScanNet-50上ATE 0.131米、Chamfer距离0.373米。<br>
◆ 在KITTI前三段各1000帧上，相比VGGT-Long运行时间降低21.6%，相比VGGT*峰值GPU显存降低66.2%。</details></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.35513">Driving-LRM: 4D Large Reconstruction Model for Driving Scenes</a> · <a href="https://driving-lrm.github.io/">代码</a><details><summary>摘要</summary>本文针对真实驾驶数据中复杂运动动态、多样场景外观与稀疏传感器观测导致高保真驾驶仿真难以实现的问题，提出Driving-LRM，一个面向驾驶场景的4D大重建模型，核心是时空BEV解码器。<br>
◆ 该解码器将多视图token提升为逐时间步的体素体积，实现从2D观测到3D时空表示的转换。<br>
◆ 通过以patch为中心的查询，结合多尺度时间交叉注意力和帧级空间交叉注意力进行精细化特征融合。<br>
◆ 采用前馈式重建范式，可直接将真实世界视频序列转换为可靠且时间连贯的3D表示，无需逐场景优化。<br>
◆ 为高保真驾驶仿真和自动驾驶感知、规划与策略学习提供了可扩展的时空一致渲染基础，有助于缩小sim-to-real差距。<br>
◆ 方法兼顾复杂运动动态与多样场景外观，在稀疏观测条件下仍能保持时空一致性，支撑规模化仿真数据生成。</details></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.33696">MPGS-SLAM: Robust Metric Gaussian Splatting SLAM from a Single Plenoptic Camera</a><details><summary>摘要</summary>本文针对单目SLAM缺乏度量尺度、现有聚焦式光场相机系统仅停留在稀疏里程计且高斯泼溅SLAM无法从单相机获得度量尺度的问题，提出首个面向单聚焦光场相机的在线度量高斯泼溅SLAM系统MPGS-SLAM。<br>
◆ 将光场解码深度引入度量光束法平差，构建以深度为度量锚点的学习式稠密BA，使位姿与地图在各阶段均具度量尺度，并用每关键帧单尺度抑制深度误差对轨迹的扭曲。<br>
◆ 按结构而非噪声对深度误差分层建模：每相机一次性标定的系统偏差、在线度量尺度对齐消除的逐帧尺度误差（保留先验绝对尺度）、以及作为权重的逐像素噪声。<br>
◆ 采用带保护的光束法平差步骤，在快速运动和低纹理路段保持跟踪稳定。<br>
◆ 在LiFMCR上度量轨迹误差从PRISM-VO的84.86 mm降至7.06 mm，困难序列从413.97 mm降至11.55 mm，并在SSPVO数据集上有效迁移。<br>
◆ 提出首个可用参考深度传感器评估光场SLAM地图深度的数据集LiFLab，在其四段记录上取得最低轨迹误差和无缩放最低深度误差。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30703">MiND-SLAM: A Microcontroller-deployable Neural Dense SLAM</a><details><summary>摘要</summary>MiND-SLAM首次实现了完全在超低功耗微控制器上运行的神经稠密SLAM系统，解决了现有神经SLAM算法依赖高算力GPU且内存占用高达数GB而无法部署于资源受限设备的问题，其方法是在Co-SLAM基础上进行面向MCU的系统性重构。<br>
◆ 提出高效关键帧选择与像素采样策略，大幅降低冗余计算与存储开销。<br>
◆ 采用无反向传播的位姿精化方法，避免MCU难以承受的梯度计算负担。<br>
◆ 引入量化感知学习，使网络参数能在低比特精度下保持地图表示质量。<br>
◆ 在TUM RGB-D、Replica和Synthetic数据集上，内存占用最多降低437倍，每帧运算量最多减少417倍，轨迹误差最坏仅从0.9厘米增至2.2厘米（Replica），地图误差最坏从2.7厘米增至4.6厘米（Synthetic）。<br>
◆ 部署于GWT GAP9微控制器后以1.9帧/秒运行，功耗仅56毫瓦，功耗包络比NVIDIA RTX4080 GPU峰值小5700倍，为资源受限机器人与电池供电嵌入式系统开辟了新方向。</details></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28172">CrossViewReasoner: Spatial Reasoning for Active Perception</a><details><summary>摘要</summary>论文针对跨视角主动感知中现有方法仅对固定图像集推理、缺乏主动补充观测证据的问题，提出CrossViewReasoner框架，通过层次化问答数据集CrossView3D学习跨视角空间推理，并将其迁移到主动感知任务。<br>
◆ 构建CrossView3D数据集，在局部视觉结构、跨视角物理实体关联和全局空间关系三个层次提供监督信号。<br>
◆ 在CrossView3D上微调视觉语言模型，仅通过任务特定提示将空间推理能力迁移至主动感知，无需额外的视点规划监督或任务特定参数更新。<br>
◆ 研究跨视角主动定位与主动重建两个下游任务，模型可选择或预测额外视点以改进相对位姿估计，并反复获取信息量大的观测以提升场景覆盖与重建质量。<br>
◆ 在独立SpatialUAV基准上验证了所学空间推理能力的迁移效果。<br>
◆ 通过多种几何位姿估计器、CARLA仿真和真实校园场景的实验表明，同一微调VLM可指导不同视点规划接口和序列观测获取。</details></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2608.02304">Ergodic Trajectory Optimization for Active Scene Reconstruction</a> · <a href="https://github.com/spikelab-jhu/trace-active-reconstruction">代码</a><details><summary>摘要</summary>本文针对主动场景重建中贪心下一最佳视角方法因短视规划导致效率低下的问题,提出基于遍历性覆盖的全局轨迹优化框架TRACE。<br>
◆ 将主动重建重新建模为遍历性覆盖问题,使传感器轨迹的时间平均空间统计量匹配由地图导出的目标信息分布,实现全局结构感知的路径规划。<br>
◆ 在线从地图的不确定性与可见性中推导目标信息分布,让规划器动态响应建图状态变化。<br>
◆ 提出核遍历性水平规划器,结合梯度流与足迹消减机制,生成长视域且信息高效的轨迹。<br>
◆ 打通建图与轨迹优化的闭环,避免感知资源在视点间转移过程中的浪费。<br>
在Replica数据集上,TRACE相比NBV基线在PSNR上提升1.5 dB,验证了所提方法的有效性。</details></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26849">LORE: Streaming 3D Reconstruction with Local Recurrent Memory</a> · <a href="https://embodiedvision.github.io/lore/">代码</a><details><summary>摘要</summary>LORE针对移动机器人在连续观测流中进行有界计算与内存的流式三维重建时，循环几何模型长期轨迹易漂移的问题，提出用局部几何监督将循环状态训练为以观察者为中心的工作记忆。<br>
◆ 方法要点：重新思考循环状态应保留什么，利用局部几何监督训练循环状态作为观察者中心的工作记忆，而非依赖额外内存管理模块或特殊更新规则。<br>
◆ 创新点：证明该状态会随相机移动隐式重新锚定，保留附近几何并逐渐遗忘离开视野的区域。<br>
◆ 实验结果表明：在长时程预测精度上优于先前的循环方法，且无需增加内存管理模块或专用更新规则。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="3d-grounding-与度量空间">3D Grounding 与度量空间</h2>

[查看全部 156 篇 →](./docs/topics/3d-grounding-与度量空间.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47983">Does Zooming In Move the Camera? Testing the Focal-Length Invariance of Metric Spatial Answers in Vision-Language Models</a><p>本文针对视觉语言模型在度量空间问题上是否受焦距影响的疑问，提出无需标签的“变焦测试”来检验裁剪缩放下的尺度不变性。<br>
◆ 方法利用裁剪放大等效于长焦拍摄的几何不变性，在真实深度图上标记点，比较模型对全图和不同缩放裁剪的距离答案漂移。<br>
◆ 测试六个开源模型发现，所有模型在放大裁剪上系统性低估相机距离，而相对深度判断准确率基本不变。<br>
◆ 提示视野信息、以原焦距显示裁剪或显式推理均无法消除漂移，用已知缩放因子事后重缩放只能部分修正。<br>
◆ 基于该测试无需标签的特点，作者提出变焦自蒸馏微调，让模型在裁剪图上输出自己的全图答案，无需距离标签。<br>
◆ 四个模型经此微调后漂移基本消除且放大图准确率提升，另两个模型漂移消失主要因其答案多样性下降。</p></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47971">Game as Environment: Advancing Spatial Reasoning in VLMs with a 3D Open-World Game</a><p>论文针对视觉语言模型在三维空间推理中缺乏可扩展精确几何真值数据的问题，提出以3D开放世界游戏作为可验证、低成本的环境范式，并构建仅用CPU的Minecraft数据引擎。<br>
◆ 该引擎集成程序化三维世界构建、精确几何与可见性提取、空间VQA合成及质量校验，可生成50万条游戏样本。<br>
◆ 在六个基准上，50万游戏样本使7B/8B模型提升12.8至15.5个百分点且无退化，平均超过未调优的72B模型和同骨干专家模型。<br>
◆ 准确率从1万到50万样本呈对数线性增长，更大骨干斜率更陡、迁移更强；消融表明迁移主要依赖粗粒度三维布局、遮挡结构和多视图几何而非纹理。<br>
◆ 联合训练中游戏数据充当几何倍增器，将MindCube提升至85.0%，并增加场景多样性以缓解室内模拟器过拟合，在SAT-Real上达83.7%。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.44838">DASH: A Dual-Path Harness for Zero-Shot 3D Grounding with Small VLMs</a><p>论文针对小规模视觉语言模型在零样本3D视觉定位中性能落后于大模型或闭源模型的问题，提出DASH双路径评估与选择框架。它用同一个冻结VLM分别运行图像定位路径和3D候选比较路径，当两路结果不一致时再通过假设裁决让同一VLM对照场景图像比较原始决策假设，从而融合两类方法互补的错误模式。<br>
◆ 方法要点：双路径并行运行，图像路径覆盖任意可见目标，候选路径进行显式3D比较，二者共享冻结VLM，无需任务训练。<br>
◆ 方法要点：假设裁决机制在两路结果分歧时调用同一冻结VLM对照场景图像比较原始决策假设，实现轻量级结果选择。<br>
◆ 实验亮点：使用Qwen3.5-4B时在ScanRefer上超越MCM-VG（230B推理器）、在Nr3D上超越Z3D（235B）。<br>
◆ 实验亮点：相同Qwen3-VL-2B/4B/8B骨干下，ScanRefer Acc@0.25较Z3D和OTG提升4.5至8.8个点。<br>
◆ 实验亮点：扩展至Qwen3.5-27B时在ScanRefer达69.5%、Nr3D达70.3%，Nr3D为所有对比系统中最佳，ScanRefer与GPT-5.6、Gemini 3.8 Flash系统持平。<br>
◆ 效率亮点：直接路径与假设裁决仅增加不到12%的实例定位token开销，Qwen3-VL-8B下比Z3D仅多4%token。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44750">Help or Hinder? View Preselection in VLM-Based Zero-Shot 3D Grounding</a><p>本文研究零样本3D视觉定位中查询相关视图预筛选对定位精度的影响是否取决于所用VLM，并提出Observe-Then-Ground（OTG）方法与受控评估协议。<br>
◆ OTG让VLM单次调用同时选图并做2D定位，后续分割、RGB-D提升与3D实例分配采用固定流程，仅改变输入给VLM的视图集合。<br>
◆ 在相同嵌套CLIP排序的Top-3/6/12/24输入下，密集Qwen3-VL检查点超过其最佳紧凑配置后精度随视图数增加而下降，而GPT-5.6与Gemini提升至Top-12并在Top-24基本稳定。<br>
◆ 从Top-6到Top-24，GPT和Gemini的净提升来自找回此前不可见目标，而所有密集Qwen检查点在已可见目标上的平均最终3D精度反而下降。<br>
◆ 对Qwen 4B、8B、32B，该退化主要源于2D框定位不准而非未选中含目标图像，且所选图像位于输入序列前三位置时定位更可靠，相关性排序可缓解退化。<br>
◆ 结论支持为较小VLM提供紧凑且按相关性排序的输入，并表明视图预筛选对定位精度的影响取决于所用VLM。</p></td></tr>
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
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43410">Human-Scene Graph: Agentic Body-Aware Spatial Reasoning</a> · <a href="https://mirapurkrabek.github.io/human-scene-graph/">代码</a><p>论文针对具身智能助手需理解人体与场景时序度量关系的问题，提出首个基于真实长视频的身体感知度量空间推理基准Human-Scene QA 5K及持久度量记忆框架HSG。<br>
◆ 基准涵盖静态几何、动态人体-场景关系及指定几何编辑，答案来自真值标注并以数值容差确定性评分而非LLM评判。<br>
◆ HSG构建对象与关节化身体的持久度量记忆，冻结的视觉语言模型通过几何工具查询该记忆。<br>
◆ HSG无需微调即可显著提升各评估VLM，GPT-5.6 Luna准确率从帧检索的20.2%提升至30.0%。<br>
◆ 压缩机制使HSG随录制时长增长仍保持紧凑，并保留大部分推理精度。<br>
◆ 真值消融表明感知与对象定位是主要性能瓶颈，该基准为度量人体-场景推理提供测试平台。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41456">One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction</a><p>论文针对流式视频空间推理与三维重建长期分离的问题，提出原生多模态大模型Uspace，在单次因果前向中统一完成空间问答与在线几何重建。<br>
◆ 方法核心是让MLLM自身充当在线3D重建器：预测头直接从隐藏状态解码逐帧稠密深度与相机位姿，无需外部几何模块，同一状态同时用于回答空间问题并决定何时响应。<br>
◆ 针对标准ViT逐帧独立处理难以建立跨帧对应的问题，提出StreamLink，在视觉编码器早期加入时序建模，使每帧在进入LLM前与历史帧建立关联。<br>
◆ 训练采用几何与空间指令混合数据，并发现几何监督反过来提升空间推理能力，体现两项任务的相互促进。<br>
◆ 实验上Uspace-4B在Co3Dv2位姿上与流式重建模型CUT3R相当，在KITTI视频深度上超越它，同一权重在VSI-Bench达74.2，为对比空间MLLM中最佳。<br>
◆ 在Stream3D-Bench上答案时机准确率达96.1%，单GPU每帧处理约33毫秒，表明重建与推理可由单一简洁MLLM共同承担。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39846">Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space</a><p>本文提出Spatial Coding First Exam基准，旨在评估视觉语言模型在度量空间中的原生空间编码能力，通过将真实场景重建为可执行3D程序来联合评测几何、语义与视觉保真度。<br>
◆ 基准覆盖驾驶、室内和桌面三类环境，要求模型从单张未标定RGB图像重建场景并输出可执行3D程序。<br>
◆ 实验显示GPT-6.3 Astra在六个数据集上的宏观平均AbsRel和δ1指标均优于五个专用深度模型。<br>
◆ 通过Sim2Sim2Sim与Real2Sim2Real实验验证空间编码的实际价值，深度辅助重建可降低几何误差并提升下游任务成功率。<br>
◆ Real2Sim2Real证明在重建场景中规划的轨迹能成功迁移到真实机器人操作任务。<br>
◆ 结果凸显度量尺度空间编码对空间理解与具身智能的重要性。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2609.29073">Seeing Is Not Measuring: Tool-Augmented Metric Spatial Reasoning for Vision-Language Models</a><p>本文针对视觉语言模型能描述场景却难以推理绝对距离、物理尺寸和自我中心方向等度量三维结构的问题，提出一个模块化、与预测器无关的工具增强框架，为小型VLM配备三维目标检测、度量深度估计及距离/尺寸/方位确定性求解器等几何工具。<br>
◆ 方法上，每个目标在其最佳视角的相机坐标系中检测，工具利用该帧位姿将所有检测提升到统一世界坐标系，把度量计算从模型权重转移到显式求解器。<br>
◆ 在ReVSI-Bench四项任务中的三项取得大幅提升：绝对距离MRA从0.46升至0.74，相对距离从39.1%升至67.4%，相对方向从低于随机的25.9%升至73.4%。<br>
◆ 由于检测器可替换，对比真实检测器与真值框可将感知误差与推理误差分离，编排开销仅0.03 MRA。<br>
◆ 物体尺寸受限于检测器：工具在真值框上接近精确（0.97），但最佳真实检测器仅略优于无工具基线（0.61对0.58），因尺寸直接读取自单目检测器易错的框范围。<br>
◆ 无需预设流程，模型能自行正确排序调用工具，在四项任务中的三项上与脚本化流水线持平。</p></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.32974">Free-RUA: Training-Free Robotic Manipulation via Action-Conditioned 3D Grounding</a><p>针对现有VLM仅擅长2D视觉定位、难以直接确定机器人3D夹爪位置且依赖高成本后训练或重复视觉查询的问题，Free-RUA提出一种免训练的动作条件3D定位机器人操作智能体。<br>
◆ 方法核心是冻结VLM预测动作、目标与几何类别，由控制器据此决定检查目标、细化图像点或使用深度信息。<br>
◆ 控制器对测得的表面点施加偏移以计算3D路点，并利用执行反馈进行调整。<br>
◆ 在LIBERO上，Free-RUA配合Qwen3.8-27B取得与强后训练智能体相当的成功率，同时平均回合时间减少31.7%。<br>
◆ 在LIBERO-PRO Object上，Free-RUA配合Qwen与InternVL均达到至少80%成功率且无需额外适配。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2609.01059">Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models</a><p>论文针对视觉语言模型在动态三维空间推理中因过度依赖平滑轨迹先验而出现的运动学坍塌问题，提出Dyn-3D基准与TempoVista框架以显式建模相机自运动并消除尺度歧义。<br>
◆ 首次定义并揭示“运动学坍塌”现象，指出自然视频中的虚假视觉-运动关联与缺乏物理监督是模型在大位移下空间推理失效的根源。<br>
◆ 构建Dyn-3D基准，利用反事实三维渲染严格解耦视觉变化与真实运动学属性，为自运动感知提供可控且可量化的评测环境。<br>
◆ 提出TempoVista框架及Kinematic-GSPO算法，将度量级物理真值嵌入策略优化，使视觉表征在三维空间中显式落地。<br>
◆ 实验表明该方法显著提升运动估计精度与空间推理鲁棒性，验证相机动力学可作为有效的几何校准信号。<br>
◆ 核心创新在于将物理监督引入策略优化过程，从评测基准与训练算法两方面系统解决自运动歧义问题。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2603.17980">Feeling the Space: Egomotion-Aware Video Representation for Efficient and Accurate 3D Scene Understanding</a><p>本文针对多模态大模型在3D场景理解中依赖昂贵3D表示或缺乏物理尺度 grounding 的问题，提出引入IMU自运动模态的 Motion-MLLM 框架。<br>
◆ 提出级联运动-视觉关键帧过滤模块，联合IMU数据与视觉特征高效筛选稀疏但具代表性的关键帧。<br>
◆ 设计非对称跨模态融合模块，以运动token为中介将自运动线索与跨帧视觉上下文注入视觉表示。<br>
◆ 通过将视觉内容锚定于物理自运动轨迹，使模型能够推理绝对尺度与场景空间关系。<br>
◆ 在多项3D场景理解与空间推理任务上显著提升，与基于视频帧和显式3D数据的SOTA方法相比保持竞争力精度。<br>
◆ 运行速度分别提升1.30倍和1.61倍，兼顾效率与准确性。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28172">CrossViewReasoner: Spatial Reasoning for Active Perception</a><p>论文针对跨视角主动感知中现有方法仅对固定图像集推理、缺乏主动补充观测证据的问题，提出CrossViewReasoner框架，通过层次化问答数据集CrossView3D学习跨视角空间推理，并将其迁移到主动感知任务。<br>
◆ 构建CrossView3D数据集，在局部视觉结构、跨视角物理实体关联和全局空间关系三个层次提供监督信号。<br>
◆ 在CrossView3D上微调视觉语言模型，仅通过任务特定提示将空间推理能力迁移至主动感知，无需额外的视点规划监督或任务特定参数更新。<br>
◆ 研究跨视角主动定位与主动重建两个下游任务，模型可选择或预测额外视点以改进相对位姿估计，并反复获取信息量大的观测以提升场景覆盖与重建质量。<br>
◆ 在独立SpatialUAV基准上验证了所学空间推理能力的迁移效果。<br>
◆ 通过多种几何位姿估计器、CARLA仿真和真实校园场景的实验表明，同一微调VLM可指导不同视点规划接口和序列观测获取。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2605.15876">DepthVLM: Unlocking Dense Metric Depth Estimation in VLMs</a> · <a href="https://depthvlm.github.io/">代码</a><p>针对视觉语言模型仅靠文本监督难以恢复稠密几何、现有方法存在误差累积或推理低效的问题，本文提出DepthVLM框架，将单个VLM转化为原生稠密几何预测器并保留其多模态能力。<br>
◆ 在LLM主干上附加轻量级深度头，采用统一的视觉-文本监督范式和两阶段训练策略，单次前向即可同时输出全分辨率深度图与语言结果。<br>
◆ 无需从外部视觉模型蒸馏几何，避免了误差累积，也克服了逐像素查询低效和token级输出粗糙的局限。<br>
◆ 提出统一的室内外度量深度基准，并以VLM兼容格式呈现。<br>
◆ 实验显示DepthVLM显著优于现有VLM且推理更高效，超越领先的纯视觉模型，并提升了复杂3D空间推理能力。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47983">Does Zooming In Move the Camera? Testing the Focal-Length Invariance of Metric Spatial Answers in Vision-Language Models</a><details><summary>摘要</summary>本文针对视觉语言模型在度量空间问题上是否受焦距影响的疑问，提出无需标签的“变焦测试”来检验裁剪缩放下的尺度不变性。<br>
◆ 方法利用裁剪放大等效于长焦拍摄的几何不变性，在真实深度图上标记点，比较模型对全图和不同缩放裁剪的距离答案漂移。<br>
◆ 测试六个开源模型发现，所有模型在放大裁剪上系统性低估相机距离，而相对深度判断准确率基本不变。<br>
◆ 提示视野信息、以原焦距显示裁剪或显式推理均无法消除漂移，用已知缩放因子事后重缩放只能部分修正。<br>
◆ 基于该测试无需标签的特点，作者提出变焦自蒸馏微调，让模型在裁剪图上输出自己的全图答案，无需距离标签。<br>
◆ 四个模型经此微调后漂移基本消除且放大图准确率提升，另两个模型漂移消失主要因其答案多样性下降。</details></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47971">Game as Environment: Advancing Spatial Reasoning in VLMs with a 3D Open-World Game</a><details><summary>摘要</summary>论文针对视觉语言模型在三维空间推理中缺乏可扩展精确几何真值数据的问题，提出以3D开放世界游戏作为可验证、低成本的环境范式，并构建仅用CPU的Minecraft数据引擎。<br>
◆ 该引擎集成程序化三维世界构建、精确几何与可见性提取、空间VQA合成及质量校验，可生成50万条游戏样本。<br>
◆ 在六个基准上，50万游戏样本使7B/8B模型提升12.8至15.5个百分点且无退化，平均超过未调优的72B模型和同骨干专家模型。<br>
◆ 准确率从1万到50万样本呈对数线性增长，更大骨干斜率更陡、迁移更强；消融表明迁移主要依赖粗粒度三维布局、遮挡结构和多视图几何而非纹理。<br>
◆ 联合训练中游戏数据充当几何倍增器，将MindCube提升至85.0%，并增加场景多样性以缓解室内模拟器过拟合，在SAT-Real上达83.7%。</details></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.44838">DASH: A Dual-Path Harness for Zero-Shot 3D Grounding with Small VLMs</a><details><summary>摘要</summary>论文针对小规模视觉语言模型在零样本3D视觉定位中性能落后于大模型或闭源模型的问题，提出DASH双路径评估与选择框架。它用同一个冻结VLM分别运行图像定位路径和3D候选比较路径，当两路结果不一致时再通过假设裁决让同一VLM对照场景图像比较原始决策假设，从而融合两类方法互补的错误模式。<br>
◆ 方法要点：双路径并行运行，图像路径覆盖任意可见目标，候选路径进行显式3D比较，二者共享冻结VLM，无需任务训练。<br>
◆ 方法要点：假设裁决机制在两路结果分歧时调用同一冻结VLM对照场景图像比较原始决策假设，实现轻量级结果选择。<br>
◆ 实验亮点：使用Qwen3.5-4B时在ScanRefer上超越MCM-VG（230B推理器）、在Nr3D上超越Z3D（235B）。<br>
◆ 实验亮点：相同Qwen3-VL-2B/4B/8B骨干下，ScanRefer Acc@0.25较Z3D和OTG提升4.5至8.8个点。<br>
◆ 实验亮点：扩展至Qwen3.5-27B时在ScanRefer达69.5%、Nr3D达70.3%，Nr3D为所有对比系统中最佳，ScanRefer与GPT-5.6、Gemini 3.8 Flash系统持平。<br>
◆ 效率亮点：直接路径与假设裁决仅增加不到12%的实例定位token开销，Qwen3-VL-8B下比Z3D仅多4%token。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44750">Help or Hinder? View Preselection in VLM-Based Zero-Shot 3D Grounding</a><details><summary>摘要</summary>本文研究零样本3D视觉定位中查询相关视图预筛选对定位精度的影响是否取决于所用VLM，并提出Observe-Then-Ground（OTG）方法与受控评估协议。<br>
◆ OTG让VLM单次调用同时选图并做2D定位，后续分割、RGB-D提升与3D实例分配采用固定流程，仅改变输入给VLM的视图集合。<br>
◆ 在相同嵌套CLIP排序的Top-3/6/12/24输入下，密集Qwen3-VL检查点超过其最佳紧凑配置后精度随视图数增加而下降，而GPT-5.6与Gemini提升至Top-12并在Top-24基本稳定。<br>
◆ 从Top-6到Top-24，GPT和Gemini的净提升来自找回此前不可见目标，而所有密集Qwen检查点在已可见目标上的平均最终3D精度反而下降。<br>
◆ 对Qwen 4B、8B、32B，该退化主要源于2D框定位不准而非未选中含目标图像，且所选图像位于输入序列前三位置时定位更可靠，相关性排序可缓解退化。<br>
◆ 结论支持为较小VLM提供紧凑且按相关性排序的输入，并表明视图预筛选对定位精度的影响取决于所用VLM。</details></td></tr>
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
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43410">Human-Scene Graph: Agentic Body-Aware Spatial Reasoning</a> · <a href="https://mirapurkrabek.github.io/human-scene-graph/">代码</a><details><summary>摘要</summary>论文针对具身智能助手需理解人体与场景时序度量关系的问题，提出首个基于真实长视频的身体感知度量空间推理基准Human-Scene QA 5K及持久度量记忆框架HSG。<br>
◆ 基准涵盖静态几何、动态人体-场景关系及指定几何编辑，答案来自真值标注并以数值容差确定性评分而非LLM评判。<br>
◆ HSG构建对象与关节化身体的持久度量记忆，冻结的视觉语言模型通过几何工具查询该记忆。<br>
◆ HSG无需微调即可显著提升各评估VLM，GPT-5.6 Luna准确率从帧检索的20.2%提升至30.0%。<br>
◆ 压缩机制使HSG随录制时长增长仍保持紧凑，并保留大部分推理精度。<br>
◆ 真值消融表明感知与对象定位是主要性能瓶颈，该基准为度量人体-场景推理提供测试平台。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41456">One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction</a><details><summary>摘要</summary>论文针对流式视频空间推理与三维重建长期分离的问题，提出原生多模态大模型Uspace，在单次因果前向中统一完成空间问答与在线几何重建。<br>
◆ 方法核心是让MLLM自身充当在线3D重建器：预测头直接从隐藏状态解码逐帧稠密深度与相机位姿，无需外部几何模块，同一状态同时用于回答空间问题并决定何时响应。<br>
◆ 针对标准ViT逐帧独立处理难以建立跨帧对应的问题，提出StreamLink，在视觉编码器早期加入时序建模，使每帧在进入LLM前与历史帧建立关联。<br>
◆ 训练采用几何与空间指令混合数据，并发现几何监督反过来提升空间推理能力，体现两项任务的相互促进。<br>
◆ 实验上Uspace-4B在Co3Dv2位姿上与流式重建模型CUT3R相当，在KITTI视频深度上超越它，同一权重在VSI-Bench达74.2，为对比空间MLLM中最佳。<br>
◆ 在Stream3D-Bench上答案时机准确率达96.1%，单GPU每帧处理约33毫秒，表明重建与推理可由单一简洁MLLM共同承担。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.39846">Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space</a><details><summary>摘要</summary>本文提出Spatial Coding First Exam基准，旨在评估视觉语言模型在度量空间中的原生空间编码能力，通过将真实场景重建为可执行3D程序来联合评测几何、语义与视觉保真度。<br>
◆ 基准覆盖驾驶、室内和桌面三类环境，要求模型从单张未标定RGB图像重建场景并输出可执行3D程序。<br>
◆ 实验显示GPT-6.3 Astra在六个数据集上的宏观平均AbsRel和δ1指标均优于五个专用深度模型。<br>
◆ 通过Sim2Sim2Sim与Real2Sim2Real实验验证空间编码的实际价值，深度辅助重建可降低几何误差并提升下游任务成功率。<br>
◆ Real2Sim2Real证明在重建场景中规划的轨迹能成功迁移到真实机器人操作任务。<br>
◆ 结果凸显度量尺度空间编码对空间理解与具身智能的重要性。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2609.29073">Seeing Is Not Measuring: Tool-Augmented Metric Spatial Reasoning for Vision-Language Models</a><details><summary>摘要</summary>本文针对视觉语言模型能描述场景却难以推理绝对距离、物理尺寸和自我中心方向等度量三维结构的问题，提出一个模块化、与预测器无关的工具增强框架，为小型VLM配备三维目标检测、度量深度估计及距离/尺寸/方位确定性求解器等几何工具。<br>
◆ 方法上，每个目标在其最佳视角的相机坐标系中检测，工具利用该帧位姿将所有检测提升到统一世界坐标系，把度量计算从模型权重转移到显式求解器。<br>
◆ 在ReVSI-Bench四项任务中的三项取得大幅提升：绝对距离MRA从0.46升至0.74，相对距离从39.1%升至67.4%，相对方向从低于随机的25.9%升至73.4%。<br>
◆ 由于检测器可替换，对比真实检测器与真值框可将感知误差与推理误差分离，编排开销仅0.03 MRA。<br>
◆ 物体尺寸受限于检测器：工具在真值框上接近精确（0.97），但最佳真实检测器仅略优于无工具基线（0.61对0.58），因尺寸直接读取自单目检测器易错的框范围。<br>
◆ 无需预设流程，模型能自行正确排序调用工具，在四项任务中的三项上与脚本化流水线持平。</details></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.32974">Free-RUA: Training-Free Robotic Manipulation via Action-Conditioned 3D Grounding</a><details><summary>摘要</summary>针对现有VLM仅擅长2D视觉定位、难以直接确定机器人3D夹爪位置且依赖高成本后训练或重复视觉查询的问题，Free-RUA提出一种免训练的动作条件3D定位机器人操作智能体。<br>
◆ 方法核心是冻结VLM预测动作、目标与几何类别，由控制器据此决定检查目标、细化图像点或使用深度信息。<br>
◆ 控制器对测得的表面点施加偏移以计算3D路点，并利用执行反馈进行调整。<br>
◆ 在LIBERO上，Free-RUA配合Qwen3.8-27B取得与强后训练智能体相当的成功率，同时平均回合时间减少31.7%。<br>
◆ 在LIBERO-PRO Object上，Free-RUA配合Qwen与InternVL均达到至少80%成功率且无需额外适配。</details></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2609.01059">Dyn-3D: Unveiling and Resolving Ego-Motion Ambiguity in Vision-Language Models</a><details><summary>摘要</summary>论文针对视觉语言模型在动态三维空间推理中因过度依赖平滑轨迹先验而出现的运动学坍塌问题，提出Dyn-3D基准与TempoVista框架以显式建模相机自运动并消除尺度歧义。<br>
◆ 首次定义并揭示“运动学坍塌”现象，指出自然视频中的虚假视觉-运动关联与缺乏物理监督是模型在大位移下空间推理失效的根源。<br>
◆ 构建Dyn-3D基准，利用反事实三维渲染严格解耦视觉变化与真实运动学属性，为自运动感知提供可控且可量化的评测环境。<br>
◆ 提出TempoVista框架及Kinematic-GSPO算法，将度量级物理真值嵌入策略优化，使视觉表征在三维空间中显式落地。<br>
◆ 实验表明该方法显著提升运动估计精度与空间推理鲁棒性，验证相机动力学可作为有效的几何校准信号。<br>
◆ 核心创新在于将物理监督引入策略优化过程，从评测基准与训练算法两方面系统解决自运动歧义问题。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2603.17980">Feeling the Space: Egomotion-Aware Video Representation for Efficient and Accurate 3D Scene Understanding</a><details><summary>摘要</summary>本文针对多模态大模型在3D场景理解中依赖昂贵3D表示或缺乏物理尺度 grounding 的问题，提出引入IMU自运动模态的 Motion-MLLM 框架。<br>
◆ 提出级联运动-视觉关键帧过滤模块，联合IMU数据与视觉特征高效筛选稀疏但具代表性的关键帧。<br>
◆ 设计非对称跨模态融合模块，以运动token为中介将自运动线索与跨帧视觉上下文注入视觉表示。<br>
◆ 通过将视觉内容锚定于物理自运动轨迹，使模型能够推理绝对尺度与场景空间关系。<br>
◆ 在多项3D场景理解与空间推理任务上显著提升，与基于视频帧和显式3D数据的SOTA方法相比保持竞争力精度。<br>
◆ 运行速度分别提升1.30倍和1.61倍，兼顾效率与准确性。</details></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28172">CrossViewReasoner: Spatial Reasoning for Active Perception</a><details><summary>摘要</summary>论文针对跨视角主动感知中现有方法仅对固定图像集推理、缺乏主动补充观测证据的问题，提出CrossViewReasoner框架，通过层次化问答数据集CrossView3D学习跨视角空间推理，并将其迁移到主动感知任务。<br>
◆ 构建CrossView3D数据集，在局部视觉结构、跨视角物理实体关联和全局空间关系三个层次提供监督信号。<br>
◆ 在CrossView3D上微调视觉语言模型，仅通过任务特定提示将空间推理能力迁移至主动感知，无需额外的视点规划监督或任务特定参数更新。<br>
◆ 研究跨视角主动定位与主动重建两个下游任务，模型可选择或预测额外视点以改进相对位姿估计，并反复获取信息量大的观测以提升场景覆盖与重建质量。<br>
◆ 在独立SpatialUAV基准上验证了所学空间推理能力的迁移效果。<br>
◆ 通过多种几何位姿估计器、CARLA仿真和真实校园场景的实验表明，同一微调VLM可指导不同视点规划接口和序列观测获取。</details></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2605.15876">DepthVLM: Unlocking Dense Metric Depth Estimation in VLMs</a> · <a href="https://depthvlm.github.io/">代码</a><details><summary>摘要</summary>针对视觉语言模型仅靠文本监督难以恢复稠密几何、现有方法存在误差累积或推理低效的问题，本文提出DepthVLM框架，将单个VLM转化为原生稠密几何预测器并保留其多模态能力。<br>
◆ 在LLM主干上附加轻量级深度头，采用统一的视觉-文本监督范式和两阶段训练策略，单次前向即可同时输出全分辨率深度图与语言结果。<br>
◆ 无需从外部视觉模型蒸馏几何，避免了误差累积，也克服了逐像素查询低效和token级输出粗糙的局限。<br>
◆ 提出统一的室内外度量深度基准，并以VLM兼容格式呈现。<br>
◆ 实验显示DepthVLM显著优于现有VLM且推理更高效，超越领先的纯视觉模型，并提升了复杂3D空间推理能力。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="空间记忆与语义地图">空间记忆与语义地图</h2>

[查看全部 364 篇 →](./docs/topics/空间记忆与语义地图.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.37020">Situating Memory for Embodied Navigation</a><p>本文针对具身导航中记忆型智能体失败时究竟是缺乏知识还是未能运用知识的问题，提出SCOPE诊断框架，在64个室内场景的128项任务上进行系统分析。<br>
◆ SCOPE通过固定策略与执行、仅变化场景与情节记忆，并注入真实场景知识，发现智能体仍在35项任务上失败。<br>
◆ 将失败与智能体记录及独立场景证据对比后，24/35的失败可归因于自身或目标定位错误，或记忆地点与当前视角匹配错误。<br>
◆ 在诊断决策点施加单次针对性纠正可完成35项失败任务中的15项，而匹配的虚假干预仅完成5项。<br>
◆ 每个决策点提供真实出口线索使两次运行共增加19项完成，并使路线更直接；据此提出经验骨架记忆ESM，帮助智能体识别来路。<br>
◆ 在与Mem2Ego相同几何输入下，ESM的定位或匹配失败为13次（Mem2Ego为29次）；在实体机器人上ESM完成20项任务中的12项（结构化情节记忆为8项），包括返回起始办公室。</p></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2606.15476">FARM: Find Anything using Relational Spatial Memory</a><p>FARM针对物体密集环境中机器人按需查找特定物体实例的问题，提出一种基于关系空间记忆的实时检索方法，以支持语义、外观和空间谓词的联合查询。<br>
◆ 方法核心是实时构建开放词汇的对象级记忆，以5-10 Hz频率记录几何信息、视觉语言描述符和视角证据。<br>
◆ 查询时利用视觉语言模型解析查询并打分视觉证据，同时通过对象符号和关系谓词显式地支撑空间约束，比端到端帧历史或场景图推理更准确稳健。<br>
◆ 在涵盖67个室内外场景、面积15至15000平方米的44k语言查询实验中，Recall@5和Recall@10分别比先前方法提升164%和224%。<br>
◆ 最终VLM重排阶段将Accuracy@1提升35%，且系统可实时运行。<br>
◆ 在四足机器人上使用机载传感器与计算完成了闭环部署验证。</p></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43410">Human-Scene Graph: Agentic Body-Aware Spatial Reasoning</a> · <a href="https://mirapurkrabek.github.io/human-scene-graph/">代码</a><p>论文针对具身智能助手需理解人体与场景时序度量关系的问题，提出首个基于真实长视频的身体感知度量空间推理基准Human-Scene QA 5K及持久度量记忆框架HSG。<br>
◆ 基准涵盖静态几何、动态人体-场景关系及指定几何编辑，答案来自真值标注并以数值容差确定性评分而非LLM评判。<br>
◆ HSG构建对象与关节化身体的持久度量记忆，冻结的视觉语言模型通过几何工具查询该记忆。<br>
◆ HSG无需微调即可显著提升各评估VLM，GPT-5.6 Luna准确率从帧检索的20.2%提升至30.0%。<br>
◆ 压缩机制使HSG随录制时长增长仍保持紧凑，并保留大部分推理精度。<br>
◆ 真值消融表明感知与对象定位是主要性能瓶颈，该基准为度量人体-场景推理提供测试平台。</p></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2512.03044">Video2Act: A Dual-Rate Video Diffusion Policy with Hierarchical Spatio-Temporal Memory</a><p>针对现有视觉-语言-动作策略单一时间尺度难以兼顾精细控制与长程推理的问题，本文提出双速率视频扩散策略Video2Act，利用时间一致的视频扩散特征组织视觉历史。<br>
◆ 引入短期空间记忆（SSM），面向高分辨率近期观测，实现精确空间定位与局部状态估计。<br>
◆ 引入长期运动记忆（LMM），通过长期聚合捕获长程时间上下文与运动交互历史。<br>
◆ 两种记忆以不同更新频率维护，并通过前缀-后缀联合自注意力与动作专家融合，兼顾闭环控制效率与长期时序信息。<br>
◆ 在50个RoboTwin仿真任务和6个真实机器人操作任务上验证，平均成功率分别较竞争基线提升10.64%和15.00%。<br>
◆ 整体实现了性能与效率的良好权衡，证明双速率分层时空记忆对鲁棒机器人操作的有效性。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41628">Khronos-2: Lifelong Spatio-Temporal Metric-Semantic SLAM with Bounded Memory</a><p>Khronos-2针对动态环境中长期时空度量语义SLAM地图随运行时间无限增长的问题，提出将地图规模约束于场景空间范围而非运行时长的方法。<br>
◆ 提出从形变图中近似边缘化机器人位姿的方法，并在纯平移图模型下证明该边缘化为精确且具有闭式解。<br>
◆ 证明控制点之间的耦合随时间间隔呈指数衰减，因此无需构造稠密边缘化矩阵即可构建图结构。<br>
◆ 开发终身建图模块，可在归档地图中配准重访、无需机器人轨迹即可就地校正漂移，并在保留变化证据的同时融合冗余几何。<br>
◆ 在仿真及轮式、足式、手持平台的RGB-D与激光雷达室内外实验中，Khronos-2在几乎所有指标上匹配或超过Khronos。<br>
◆ 在近一小时重访场景下，地图大小减少84.9%，且精度与未融合地图相当。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.31692">FLaME: Grounding Large Language Models for Embodied Reasoning of Spatial Processes</a><p>论文针对连续空间过程（如温度、气体、无线电传播）难以通过稀疏观测进行推理的问题，提出FLaME框架，通过构建分层空间记忆并结合大语言模型实现具身空间推理。<br>
◆ 方法核心是构建结合场景上下文与空间信念的分层空间记忆，并将其与大语言模型耦合，以引导具身决策和回答部分观测的空间过程查询。<br>
◆ 为推理超出当前观测的范围，FLaME将空间记忆与反事实模型结合，预测结构化干预下空间场的变化。<br>
◆ 提出FLaME-Sim模拟器，生成带真值空间场的多样场景和环境特定问答对，并提供具身机器人接口用于主动感知与测量重建。<br>
◆ 在模拟和真实世界的静态室内WiFi场实验中，覆盖七类推理任务，模拟中整体推理得分比最强基线提升19.9个百分点。<br>
◆ 实验表明，将语言锚定于空间记忆能使具身智能体感知、推理并预测干预对空间过程的影响。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38632">Memor: Scaling Flexible Memory Decoding for Spatial Intelligence</a><p>论文针对空间智能任务各自建模、缺乏统一场景记忆的问题，提出Memor：仅用位姿与几何预训练，构建一个可被多种任务以各自查询读取的共享潜在场景记忆。<br>
◆ 任意任务可用点、相机射线、语言或带噪token等不同查询读取同一记忆，同一套权重支持离线全视图构建与在线逐视图构建。<br>
◆ 模型和数据规模扩大时性能持续提升，6B参数版本是离线与在线前馈重建中最准确的模型，在多达2048视图上无需光束法平差即可匹配或超越SfM。<br>
◆ 冻结主干、仅训练任务解码器即可用少量预训练GPU时数，在4D跟踪、3D语言定位、机器人导航及静态与动态新视角合成上媲美或超越专用方法。<br>
◆ 四类任务均随预训练阶段主干所见图像增多而提升，作者将发布模型、基准与训练方案。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.37610">Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent</a><p>论文针对用户在任务执行中通过语音修改目标时，机器人需从先前动作留下的状态继续规划、无需重置环境即可切换任务的问题，提出Talk2Switch基准与SHINE交互式智能体框架。<br>
◆ 构建Talk2Switch基准，包含非重置任务切换的LIBERO-Goal-Switch和语音交互的Audio-Switch两个部分。<br>
◆ 定义指令成功率（Instr. SR）与交互成功率（Inter. SR）两项指标，分别衡量修订目标及执行约束是否达成、任务管理动作或语音应答是否正确。<br>
◆ 提出SHINE框架，其措辞、规划、验证与恢复智能体使用角色专属提示和共享的时间索引场景记忆来引导VLA执行器。<br>
◆ 设计递归自我改进（RSI）流程，通过失败反馈优化示范采集，为VLA执行器适配非重置任务切换提供数据。<br>
◆ 微调π0.5执行器后，SHINE在LIBERO-Goal-Switch上将Instr. SR较原始π0.5绝对提升63.83%，在Audio-Switch上将Inter. SR较ASR+Agent基线绝对提升41.19%。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36166">MemSeek: Learning Whole-Body Search and Spatial-Memory Recall for Humanoid VLAs</a> · <a href="https://dscho1234.github.io/MemSeek/">代码</a><p>论文针对部分可观测场景中机器人需协调主动视觉搜索与空间记忆返回的问题，提出MemSeek——一种从地图锚定物体记忆中选取当前目标、并统一视觉搜索与记忆回返两条路径的全身视觉语言动作（VLA）策略。<br>
◆ 方法核心：策略从地图锚定物体记忆中选取当前目标，解耦视觉搜索路径（基于当前图像、配头部跟随颈相机演示学习）与门控记忆路径（基于记忆回返视野外目标），以协调同一身体与注视运动在不同信息源下的控制。<br>
◆ 训练数据：采集60小时含全身、灵巧手与颈部动作的遥操作演示，联合训练两条路径。<br>
◆ 硬件与任务：在真实Unitree G1上依语言指令完成端煎锅、推洗衣篮、踢球等需找视野外物体的任务。<br>
◆ 搜索结果：学习式搜索到达未观测物体比脚本扫描快39.8%。<br>
◆ 记忆结果：记忆回返隐藏目标比π0.5快64.2%。</p></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.30218">Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness</a> · <a href="https://github.com/I-ESC/Etak">代码</a><p>论文针对通用具身导航中机器人需理解任意形式请求并到达任意环境正确位置的问题，提出Etak方法，将现成视觉语言模型与现成VLN模型相结合。<br>
◆ 核心创新是演化关联记忆EAM，其理念是环境知识应贴近原始经验并随每次任务演化，存储机器人轨迹、原始帧和任务结果。<br>
◆ EAM通过语义区域关联不同轨迹片段，推断机器人从未完整走过的路线，且每个新任务都会确认或修正这些关联。<br>
◆ 提出智能体导航框架，由VLM监督整个任务、VLN模型执行局部目标，并通过多级验证在执行中捕捉和纠正错误。<br>
◆ 在HM3D-OVON、A-EQA及新提出的多模态指令导航基准MMI-Nav上，与15种最先进方法对比，无需训练即在所有指标上超越所有基线。<br>
◆ 相对各基准最强基线，成功率在HM3D-OVON绝对提升25.0%，A-EQA的LLM-Match提升24.2%，MMI-Nav成功率提升29.4%至39.1%。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.35226">STORM: Semantic Topological Object Retrieval and Mapping using Vision-Language Models</a><p>针对开放词汇3D场景图在真实部署中因定位噪声、深度伪影和分割误差导致度量失效的问题，本文提出STORM，一种以视角为中心的语义拓扑对象检索与建图范式，将空间记忆解耦为锚定于观测位姿的拓扑结构。<br>
◆ 以层级场景图组织空间知识，利用周围上下文和空间关系细粒度区分相似对象，避免噪声敏感的三维重建。<br>
◆ 设计嵌入驱动的RAG检索引擎与自适应查询扩展，将开放词汇查询解析为导航路点。<br>
◆ 到达后通过原位VLM再检测闭环锁定目标实例，为下游控制器建立可靠的中转位姿。<br>
◆ 在真实世界（覆盖六种VLM骨干）和ScanNet基准上，建图保真度与对象密度比显著优于密集几何语义基线，构图速度快一个数量级。<br>
◆ 在严重视角扰动、相机朝向偏移和终端定位容差下仍保持稳健的视觉再检测，展现出面向具身智能和移动机器人的高运行韧性。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33969">Let Tokens Compete Across Frames: Event-Structured Visual Memory Compression for VLN</a><p>该论文针对视觉语言导航中上下文预算有限、现有先选帧再剪token的压缩方式易重复分配容量并忽略当前感知与历史记忆不对称的问题，提出免训练的事件结构化视觉记忆压缩框架。<br>
◆ 提出新颖性引导的事件锚定，从候选历史中选取视觉内容尚未被当前观测和已选锚点覆盖的关键事件帧。<br>
◆ 提出锚点约束的时空压缩，以有序锚点划分区间，让各锚点及中间帧的token在共享预算内跨帧竞争。<br>
◆ 保持当前观测完整，且无需动作查询注意力或额外视觉编码器前向计算。<br>
◆ 在R2R-CE val-unseen上，相比StreamVLN成功率提升2.72个百分点，同时视觉token减少62.2%。<br>
◆ 刷新阶段FLOPs和延迟分别降低64.1%和25.4%，验证了压缩效率与导航性能的兼顾。</p></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.09451">Self-Refining Scene Memory toward Open-World Robot Autonomy</a><p>本文针对现有机器人场景记忆依赖被动观测、难以主动弥补知识缺口的问题，提出SMART闭环框架，实现开放词汇场景记忆的自主构建、维护与精化。<br>
◆ 方法上采用3D物体—区域图，并通过掩码条件化的注意力读出从单张全图编码中提取判别性实例描述符。<br>
◆ 通过上下文去偏关联、碎片合并和基于证据的生命周期更新维护可靠物体记忆，并利用可靠多视角语义组织功能区域。<br>
◆ 主动精化时联合选择视角观察未探索空间、未观测表面和不确定物体，并借助演化中的区域结构组织观测。<br>
◆ 在Replica和ScanNet上，物体记忆全景质量分别较最强基线提升39.2%和131.1%，吞吐量最高达最快基线的4.3倍。<br>
◆ 闭环探索中取得最高平均记忆质量，同时比最短距离基线少行驶11.7%；真实实验在400多平方米未知空间自主获取9个功能区域的380个物体，并在含22次物体变化的1小时任务中无重置持续更新记忆，184项导航任务成功率达95.1%。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.29957">Canvas-VLN: From Future Plans to Execution-Grounded Memories for Vision-Language Navigation</a> · <a href="https://github.com/Haidarshow/Canvas-VLN">代码</a><p>论文针对现有视觉语言导航方法将轨迹视为一次性动作输出、未来规划与历史执行经验处于不同表征空间的问题，提出统一的画布-轨迹导航框架Canvas-VLN，使像素轨迹同时充当监督目标、在线计划和导航记忆。<br>
◆ 核心创新是像素轨迹的三重角色统一：模型在当前导航画布上预测未来像素轨迹，局部控制器执行其短前缀，实现预测与执行的衔接。<br>
◆ 提出门控执行-轨迹记忆机制，将实际走过的路点重投影到历史锚点图像，依据可见性、路点预算和转向事件自适应提交局部轨迹段，并以显式转向状态连接历史锚点，在固定视觉记忆预算下维持长时程、执行落地（execution-grounded）的导航上下文。<br>
◆ 构建“预测-执行-回写”闭环：预测的未来轨迹经执行后转化为历史轨迹证据，并进一步指导下一步规划。<br>
◆ 仅使用官方R2R-CE和RxR-CE导航示范数据训练，无额外训练数据与DAgger增强，在R2R-CE Val-Unseen取得53.83%成功率，在RxR-CE Val-Unseen取得60.56%成功率。<br>
◆ 在仅用任务特定导航数据训练的方法中，于RxR-CE上刷新了当前最优水平（state of the art）。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2609.39166">Beyond the Remembered World: Predictive 4D Belief for Persistent Navigation in Evolving Worlds</a><p>论文针对目标在未观测期间及导航过程中发生移动导致记忆位置失效的问题，提出EvolvingNav，通过构建时间索引信念并持续修正来支持演化世界中的持续导航。<br>
◆ 方法核心是基于带时间戳的三维物体历史构建结构化“持续—迁移”模型，区分目标停留在最后观测位置与迁移到其他位置，并保留已知候选集之外的概率质量。<br>
◆ 设计事件驱动滤波器随时间传播信念，预测候选检查时刻的目标占据概率，并融合新的RGB-D视觉证据。<br>
◆ 对负面观测按经校准、依赖可见性的检测概率降低位置假设权重，并通过证据追踪避免重复使用同一观测。<br>
◆ 采用冻结的零样本视觉语言控制器，依据更新后的信念选择动作并重新规划。<br>
◆ 提出EvoWorld-Bench基准，含54个场景、803,680个任务，覆盖导航前与导航中的受控变化；仿真与真机实验显示其导航成功率和搜索效率优于基线，在可学习时间模式下增益最明显，消融验证了保留不确定性与可见性感知证据的价值。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.37020">Situating Memory for Embodied Navigation</a><details><summary>摘要</summary>本文针对具身导航中记忆型智能体失败时究竟是缺乏知识还是未能运用知识的问题，提出SCOPE诊断框架，在64个室内场景的128项任务上进行系统分析。<br>
◆ SCOPE通过固定策略与执行、仅变化场景与情节记忆，并注入真实场景知识，发现智能体仍在35项任务上失败。<br>
◆ 将失败与智能体记录及独立场景证据对比后，24/35的失败可归因于自身或目标定位错误，或记忆地点与当前视角匹配错误。<br>
◆ 在诊断决策点施加单次针对性纠正可完成35项失败任务中的15项，而匹配的虚假干预仅完成5项。<br>
◆ 每个决策点提供真实出口线索使两次运行共增加19项完成，并使路线更直接；据此提出经验骨架记忆ESM，帮助智能体识别来路。<br>
◆ 在与Mem2Ego相同几何输入下，ESM的定位或匹配失败为13次（Mem2Ego为29次）；在实体机器人上ESM完成20项任务中的12项（结构化情节记忆为8项），包括返回起始办公室。</details></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2606.15476">FARM: Find Anything using Relational Spatial Memory</a><details><summary>摘要</summary>FARM针对物体密集环境中机器人按需查找特定物体实例的问题，提出一种基于关系空间记忆的实时检索方法，以支持语义、外观和空间谓词的联合查询。<br>
◆ 方法核心是实时构建开放词汇的对象级记忆，以5-10 Hz频率记录几何信息、视觉语言描述符和视角证据。<br>
◆ 查询时利用视觉语言模型解析查询并打分视觉证据，同时通过对象符号和关系谓词显式地支撑空间约束，比端到端帧历史或场景图推理更准确稳健。<br>
◆ 在涵盖67个室内外场景、面积15至15000平方米的44k语言查询实验中，Recall@5和Recall@10分别比先前方法提升164%和224%。<br>
◆ 最终VLM重排阶段将Accuracy@1提升35%，且系统可实时运行。<br>
◆ 在四足机器人上使用机载传感器与计算完成了闭环部署验证。</details></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43410">Human-Scene Graph: Agentic Body-Aware Spatial Reasoning</a> · <a href="https://mirapurkrabek.github.io/human-scene-graph/">代码</a><details><summary>摘要</summary>论文针对具身智能助手需理解人体与场景时序度量关系的问题，提出首个基于真实长视频的身体感知度量空间推理基准Human-Scene QA 5K及持久度量记忆框架HSG。<br>
◆ 基准涵盖静态几何、动态人体-场景关系及指定几何编辑，答案来自真值标注并以数值容差确定性评分而非LLM评判。<br>
◆ HSG构建对象与关节化身体的持久度量记忆，冻结的视觉语言模型通过几何工具查询该记忆。<br>
◆ HSG无需微调即可显著提升各评估VLM，GPT-5.6 Luna准确率从帧检索的20.2%提升至30.0%。<br>
◆ 压缩机制使HSG随录制时长增长仍保持紧凑，并保留大部分推理精度。<br>
◆ 真值消融表明感知与对象定位是主要性能瓶颈，该基准为度量人体-场景推理提供测试平台。</details></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2512.03044">Video2Act: A Dual-Rate Video Diffusion Policy with Hierarchical Spatio-Temporal Memory</a><details><summary>摘要</summary>针对现有视觉-语言-动作策略单一时间尺度难以兼顾精细控制与长程推理的问题，本文提出双速率视频扩散策略Video2Act，利用时间一致的视频扩散特征组织视觉历史。<br>
◆ 引入短期空间记忆（SSM），面向高分辨率近期观测，实现精确空间定位与局部状态估计。<br>
◆ 引入长期运动记忆（LMM），通过长期聚合捕获长程时间上下文与运动交互历史。<br>
◆ 两种记忆以不同更新频率维护，并通过前缀-后缀联合自注意力与动作专家融合，兼顾闭环控制效率与长期时序信息。<br>
◆ 在50个RoboTwin仿真任务和6个真实机器人操作任务上验证，平均成功率分别较竞争基线提升10.64%和15.00%。<br>
◆ 整体实现了性能与效率的良好权衡，证明双速率分层时空记忆对鲁棒机器人操作的有效性。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.41628">Khronos-2: Lifelong Spatio-Temporal Metric-Semantic SLAM with Bounded Memory</a><details><summary>摘要</summary>Khronos-2针对动态环境中长期时空度量语义SLAM地图随运行时间无限增长的问题，提出将地图规模约束于场景空间范围而非运行时长的方法。<br>
◆ 提出从形变图中近似边缘化机器人位姿的方法，并在纯平移图模型下证明该边缘化为精确且具有闭式解。<br>
◆ 证明控制点之间的耦合随时间间隔呈指数衰减，因此无需构造稠密边缘化矩阵即可构建图结构。<br>
◆ 开发终身建图模块，可在归档地图中配准重访、无需机器人轨迹即可就地校正漂移，并在保留变化证据的同时融合冗余几何。<br>
◆ 在仿真及轮式、足式、手持平台的RGB-D与激光雷达室内外实验中，Khronos-2在几乎所有指标上匹配或超过Khronos。<br>
◆ 在近一小时重访场景下，地图大小减少84.9%，且精度与未融合地图相当。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2612.31692">FLaME: Grounding Large Language Models for Embodied Reasoning of Spatial Processes</a><details><summary>摘要</summary>论文针对连续空间过程（如温度、气体、无线电传播）难以通过稀疏观测进行推理的问题，提出FLaME框架，通过构建分层空间记忆并结合大语言模型实现具身空间推理。<br>
◆ 方法核心是构建结合场景上下文与空间信念的分层空间记忆，并将其与大语言模型耦合，以引导具身决策和回答部分观测的空间过程查询。<br>
◆ 为推理超出当前观测的范围，FLaME将空间记忆与反事实模型结合，预测结构化干预下空间场的变化。<br>
◆ 提出FLaME-Sim模拟器，生成带真值空间场的多样场景和环境特定问答对，并提供具身机器人接口用于主动感知与测量重建。<br>
◆ 在模拟和真实世界的静态室内WiFi场实验中，覆盖七类推理任务，模拟中整体推理得分比最强基线提升19.9个百分点。<br>
◆ 实验表明，将语言锚定于空间记忆能使具身智能体感知、推理并预测干预对空间过程的影响。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38632">Memor: Scaling Flexible Memory Decoding for Spatial Intelligence</a><details><summary>摘要</summary>论文针对空间智能任务各自建模、缺乏统一场景记忆的问题，提出Memor：仅用位姿与几何预训练，构建一个可被多种任务以各自查询读取的共享潜在场景记忆。<br>
◆ 任意任务可用点、相机射线、语言或带噪token等不同查询读取同一记忆，同一套权重支持离线全视图构建与在线逐视图构建。<br>
◆ 模型和数据规模扩大时性能持续提升，6B参数版本是离线与在线前馈重建中最准确的模型，在多达2048视图上无需光束法平差即可匹配或超越SfM。<br>
◆ 冻结主干、仅训练任务解码器即可用少量预训练GPU时数，在4D跟踪、3D语言定位、机器人导航及静态与动态新视角合成上媲美或超越专用方法。<br>
◆ 四类任务均随预训练阶段主干所见图像增多而提升，作者将发布模型、基准与训练方案。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.37610">Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent</a><details><summary>摘要</summary>论文针对用户在任务执行中通过语音修改目标时，机器人需从先前动作留下的状态继续规划、无需重置环境即可切换任务的问题，提出Talk2Switch基准与SHINE交互式智能体框架。<br>
◆ 构建Talk2Switch基准，包含非重置任务切换的LIBERO-Goal-Switch和语音交互的Audio-Switch两个部分。<br>
◆ 定义指令成功率（Instr. SR）与交互成功率（Inter. SR）两项指标，分别衡量修订目标及执行约束是否达成、任务管理动作或语音应答是否正确。<br>
◆ 提出SHINE框架，其措辞、规划、验证与恢复智能体使用角色专属提示和共享的时间索引场景记忆来引导VLA执行器。<br>
◆ 设计递归自我改进（RSI）流程，通过失败反馈优化示范采集，为VLA执行器适配非重置任务切换提供数据。<br>
◆ 微调π0.5执行器后，SHINE在LIBERO-Goal-Switch上将Instr. SR较原始π0.5绝对提升63.83%，在Audio-Switch上将Inter. SR较ASR+Agent基线绝对提升41.19%。</details></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36166">MemSeek: Learning Whole-Body Search and Spatial-Memory Recall for Humanoid VLAs</a> · <a href="https://dscho1234.github.io/MemSeek/">代码</a><details><summary>摘要</summary>论文针对部分可观测场景中机器人需协调主动视觉搜索与空间记忆返回的问题，提出MemSeek——一种从地图锚定物体记忆中选取当前目标、并统一视觉搜索与记忆回返两条路径的全身视觉语言动作（VLA）策略。<br>
◆ 方法核心：策略从地图锚定物体记忆中选取当前目标，解耦视觉搜索路径（基于当前图像、配头部跟随颈相机演示学习）与门控记忆路径（基于记忆回返视野外目标），以协调同一身体与注视运动在不同信息源下的控制。<br>
◆ 训练数据：采集60小时含全身、灵巧手与颈部动作的遥操作演示，联合训练两条路径。<br>
◆ 硬件与任务：在真实Unitree G1上依语言指令完成端煎锅、推洗衣篮、踢球等需找视野外物体的任务。<br>
◆ 搜索结果：学习式搜索到达未观测物体比脚本扫描快39.8%。<br>
◆ 记忆结果：记忆回返隐藏目标比π0.5快64.2%。</details></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.30218">Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness</a> · <a href="https://github.com/I-ESC/Etak">代码</a><details><summary>摘要</summary>论文针对通用具身导航中机器人需理解任意形式请求并到达任意环境正确位置的问题，提出Etak方法，将现成视觉语言模型与现成VLN模型相结合。<br>
◆ 核心创新是演化关联记忆EAM，其理念是环境知识应贴近原始经验并随每次任务演化，存储机器人轨迹、原始帧和任务结果。<br>
◆ EAM通过语义区域关联不同轨迹片段，推断机器人从未完整走过的路线，且每个新任务都会确认或修正这些关联。<br>
◆ 提出智能体导航框架，由VLM监督整个任务、VLN模型执行局部目标，并通过多级验证在执行中捕捉和纠正错误。<br>
◆ 在HM3D-OVON、A-EQA及新提出的多模态指令导航基准MMI-Nav上，与15种最先进方法对比，无需训练即在所有指标上超越所有基线。<br>
◆ 相对各基准最强基线，成功率在HM3D-OVON绝对提升25.0%，A-EQA的LLM-Match提升24.2%，MMI-Nav成功率提升29.4%至39.1%。</details></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.35226">STORM: Semantic Topological Object Retrieval and Mapping using Vision-Language Models</a><details><summary>摘要</summary>针对开放词汇3D场景图在真实部署中因定位噪声、深度伪影和分割误差导致度量失效的问题，本文提出STORM，一种以视角为中心的语义拓扑对象检索与建图范式，将空间记忆解耦为锚定于观测位姿的拓扑结构。<br>
◆ 以层级场景图组织空间知识，利用周围上下文和空间关系细粒度区分相似对象，避免噪声敏感的三维重建。<br>
◆ 设计嵌入驱动的RAG检索引擎与自适应查询扩展，将开放词汇查询解析为导航路点。<br>
◆ 到达后通过原位VLM再检测闭环锁定目标实例，为下游控制器建立可靠的中转位姿。<br>
◆ 在真实世界（覆盖六种VLM骨干）和ScanNet基准上，建图保真度与对象密度比显著优于密集几何语义基线，构图速度快一个数量级。<br>
◆ 在严重视角扰动、相机朝向偏移和终端定位容差下仍保持稳健的视觉再检测，展现出面向具身智能和移动机器人的高运行韧性。</details></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33969">Let Tokens Compete Across Frames: Event-Structured Visual Memory Compression for VLN</a><details><summary>摘要</summary>该论文针对视觉语言导航中上下文预算有限、现有先选帧再剪token的压缩方式易重复分配容量并忽略当前感知与历史记忆不对称的问题，提出免训练的事件结构化视觉记忆压缩框架。<br>
◆ 提出新颖性引导的事件锚定，从候选历史中选取视觉内容尚未被当前观测和已选锚点覆盖的关键事件帧。<br>
◆ 提出锚点约束的时空压缩，以有序锚点划分区间，让各锚点及中间帧的token在共享预算内跨帧竞争。<br>
◆ 保持当前观测完整，且无需动作查询注意力或额外视觉编码器前向计算。<br>
◆ 在R2R-CE val-unseen上，相比StreamVLN成功率提升2.72个百分点，同时视觉token减少62.2%。<br>
◆ 刷新阶段FLOPs和延迟分别降低64.1%和25.4%，验证了压缩效率与导航性能的兼顾。</details></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.09451">Self-Refining Scene Memory toward Open-World Robot Autonomy</a><details><summary>摘要</summary>本文针对现有机器人场景记忆依赖被动观测、难以主动弥补知识缺口的问题，提出SMART闭环框架，实现开放词汇场景记忆的自主构建、维护与精化。<br>
◆ 方法上采用3D物体—区域图，并通过掩码条件化的注意力读出从单张全图编码中提取判别性实例描述符。<br>
◆ 通过上下文去偏关联、碎片合并和基于证据的生命周期更新维护可靠物体记忆，并利用可靠多视角语义组织功能区域。<br>
◆ 主动精化时联合选择视角观察未探索空间、未观测表面和不确定物体，并借助演化中的区域结构组织观测。<br>
◆ 在Replica和ScanNet上，物体记忆全景质量分别较最强基线提升39.2%和131.1%，吞吐量最高达最快基线的4.3倍。<br>
◆ 闭环探索中取得最高平均记忆质量，同时比最短距离基线少行驶11.7%；真实实验在400多平方米未知空间自主获取9个功能区域的380个物体，并在含22次物体变化的1小时任务中无重置持续更新记忆，184项导航任务成功率达95.1%。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.29957">Canvas-VLN: From Future Plans to Execution-Grounded Memories for Vision-Language Navigation</a> · <a href="https://github.com/Haidarshow/Canvas-VLN">代码</a><details><summary>摘要</summary>论文针对现有视觉语言导航方法将轨迹视为一次性动作输出、未来规划与历史执行经验处于不同表征空间的问题，提出统一的画布-轨迹导航框架Canvas-VLN，使像素轨迹同时充当监督目标、在线计划和导航记忆。<br>
◆ 核心创新是像素轨迹的三重角色统一：模型在当前导航画布上预测未来像素轨迹，局部控制器执行其短前缀，实现预测与执行的衔接。<br>
◆ 提出门控执行-轨迹记忆机制，将实际走过的路点重投影到历史锚点图像，依据可见性、路点预算和转向事件自适应提交局部轨迹段，并以显式转向状态连接历史锚点，在固定视觉记忆预算下维持长时程、执行落地（execution-grounded）的导航上下文。<br>
◆ 构建“预测-执行-回写”闭环：预测的未来轨迹经执行后转化为历史轨迹证据，并进一步指导下一步规划。<br>
◆ 仅使用官方R2R-CE和RxR-CE导航示范数据训练，无额外训练数据与DAgger增强，在R2R-CE Val-Unseen取得53.83%成功率，在RxR-CE Val-Unseen取得60.56%成功率。<br>
◆ 在仅用任务特定导航数据训练的方法中，于RxR-CE上刷新了当前最优水平（state of the art）。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2609.39166">Beyond the Remembered World: Predictive 4D Belief for Persistent Navigation in Evolving Worlds</a><details><summary>摘要</summary>论文针对目标在未观测期间及导航过程中发生移动导致记忆位置失效的问题，提出EvolvingNav，通过构建时间索引信念并持续修正来支持演化世界中的持续导航。<br>
◆ 方法核心是基于带时间戳的三维物体历史构建结构化“持续—迁移”模型，区分目标停留在最后观测位置与迁移到其他位置，并保留已知候选集之外的概率质量。<br>
◆ 设计事件驱动滤波器随时间传播信念，预测候选检查时刻的目标占据概率，并融合新的RGB-D视觉证据。<br>
◆ 对负面观测按经校准、依赖可见性的检测概率降低位置假设权重，并通过证据追踪避免重复使用同一观测。<br>
◆ 采用冻结的零样本视觉语言控制器，依据更新后的信念选择动作并重新规划。<br>
◆ 提出EvoWorld-Bench基准，含54个场景、803,680个任务，覆盖导航前与导航中的受控变化；仿真与真机实验显示其导航成功率和搜索效率优于基线，在可学习时间模式下增益最明显，消融验证了保留不确定性与可见性感知证据的价值。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="空间推理">空间推理</h2>

[查看全部 448 篇 →](./docs/topics/空间推理.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47971">Game as Environment: Advancing Spatial Reasoning in VLMs with a 3D Open-World Game</a><p>论文针对视觉语言模型在三维空间推理中缺乏可扩展精确几何真值数据的问题，提出以3D开放世界游戏作为可验证、低成本的环境范式，并构建仅用CPU的Minecraft数据引擎。<br>
◆ 该引擎集成程序化三维世界构建、精确几何与可见性提取、空间VQA合成及质量校验，可生成50万条游戏样本。<br>
◆ 在六个基准上，50万游戏样本使7B/8B模型提升12.8至15.5个百分点且无退化，平均超过未调优的72B模型和同骨干专家模型。<br>
◆ 准确率从1万到50万样本呈对数线性增长，更大骨干斜率更陡、迁移更强；消融表明迁移主要依赖粗粒度三维布局、遮挡结构和多视图几何而非纹理。<br>
◆ 联合训练中游戏数据充当几何倍增器，将MindCube提升至85.0%，并增加场景多样性以缓解室内模拟器过拟合，在SAT-Real上达83.7%。</p></td></tr>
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
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45237">SolidGeoGen: Advancing Multimodal Solid-Geometry and Spatial Reasoning through Verifiable Symbolic Generation</a><p>论文针对立体几何多模态数据稀缺且生成质量不足的问题，提出符号化生成框架SolidGeoGen，为多模态大模型的立体几何与空间推理提供可验证的高质量监督数据。<br>
◆ 方法要点：SolidGeoGen以符号化方式生成多样化立体几何题目，同步产出对齐图形、形式化表示和可验证推理链，保证数据内部一致，兼顾训练与评测需求。<br>
◆ 数据构建：基于该框架构建S²Bench基准，覆盖十类立体几何与空间推理任务、共2000题，并构建含10000例的S²Train训练语料。<br>
◆ 训练框架：提出VISTA，融合视觉结构信息与符号推理轨迹辅助训练。<br>
◆ 评测结果：S²Bench难度高，所有开源MLLM平均准确率低于30%，最强闭源模型仅达67.2%；VISTA在9B与27B规模上均显著提升S²Bench准确率。<br>
◆ 泛化验证：VISTA在多模态数学推理与空间智能等外部基准上取得一致增益，表明符号生成可为复杂多模态推理提供可扩展、可靠的监督。</p></td></tr>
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
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43410">Human-Scene Graph: Agentic Body-Aware Spatial Reasoning</a> · <a href="https://mirapurkrabek.github.io/human-scene-graph/">代码</a><p>论文针对具身智能助手需理解人体与场景时序度量关系的问题，提出首个基于真实长视频的身体感知度量空间推理基准Human-Scene QA 5K及持久度量记忆框架HSG。<br>
◆ 基准涵盖静态几何、动态人体-场景关系及指定几何编辑，答案来自真值标注并以数值容差确定性评分而非LLM评判。<br>
◆ HSG构建对象与关节化身体的持久度量记忆，冻结的视觉语言模型通过几何工具查询该记忆。<br>
◆ HSG无需微调即可显著提升各评估VLM，GPT-5.6 Luna准确率从帧检索的20.2%提升至30.0%。<br>
◆ 压缩机制使HSG随录制时长增长仍保持紧凑，并保留大部分推理精度。<br>
◆ 真值消融表明感知与对象定位是主要性能瓶颈，该基准为度量人体-场景推理提供测试平台。</p></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2509.18905">How Far are VLMs from Visual Spatial Intelligence? A Benchmark-Driven Perspective</a> · <a href="https://sibench.github.io/Awesome-Visual-Spatial-Reasoning/">代码</a><p>本文系统评估视觉语言模型在视觉空间推理方面的能力，通过文献综述与基准构建揭示模型与人类水平之间的差距。<br>
◆ 从输入模态、模型架构、训练策略和推理机制四个维度梳理了现有视觉空间推理方法。<br>
◆ 将空间智能划分为基础感知、空间理解和空间规划三个能力层级，构建了涵盖近20个开源数据集、23种任务设置的SIBench基准。<br>
◆ 对当前先进视觉语言模型的实验显示，模型在基础感知任务上表现尚可，但在理解与规划任务上持续表现不佳，尤其在数值估计、多视角推理、时序动态和空间想象方面差距显著。<br>
◆ 研究揭示了感知与推理之间存在明显鸿沟，为未来空间智能研究提供了系统路线图和综合基准。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2609.38717">Soft Spatial Reasoning</a> · <a href="https://github.com/rafiibnsultan/Soft_Spatial_Reasoning">代码</a><p>本文针对大型视觉语言模型在空间推理中因链式思维逐步硬性选择离散词元而导致的过早离散化与错误传播问题，提出软空间推理（Soft Spatial Reasoning）后训练框架，用连续软状态替代单步硬选择。<br>
◆ 方法核心：在每个中间推理步骤混合多个候选词元的嵌入形成连续软状态，使多种候选延续共同影响后续推理，而非过早锁定单一词元。<br>
◆ 自适应控制：提出AdaptSoft控制器，依据当前隐藏状态与预测不确定性，逐步调整软度，避免冲突空间关系被混合后干扰推理。<br>
◆ 训练目标：设计梯度对齐学习目标，无需中间推理监督即可为软度控制提供分步学习信号。<br>
◆ 实验结果：在多个空间基准上，该方法以相同骨干网络优于硬性及固定软度CoT基线，并超过多种现有LVLM。<br>
◆ 开源情况：代码已在GitHub公开。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2609.38716">SpatialCORE: Confidence-Aware Grounded Spatial Reasoning in Large Vision-Language Models</a> · <a href="https://github.com/rafiibnsultan/SpatialCORE">代码</a><p>本文针对大型视觉语言模型空间推理薄弱、现有方法仅优化答案正确性而忽视定位置信度的问题，提出后训练框架SpatialCORE，将模型对生成定位的自身置信度转化为空间推理的学习信号。<br>
◆ 核心创新是让模型从“既准确又自信”的定位中推理，而非仅追求最终答案正确。<br>
◆ 方法采用自调节空间奖励，用坐标token置信度对每个预测边界框的匹配质量加权，强化高置信且准确的定位。<br>
◆ 引入答案门控机制，将定位优化与最终答案正确性绑定，避免奖励脱离自信定位的正确答案。<br>
◆ 在多个基准上取得开源及专用空间推理模型中的最优结果，并能在零样本下有效迁移到未见数据分布。<br>
◆ 代码已开源，体现了方法的可复现性与实用价值。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41456">One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction</a><p>论文针对流式视频空间推理与三维重建长期分离的问题，提出原生多模态大模型Uspace，在单次因果前向中统一完成空间问答与在线几何重建。<br>
◆ 方法核心是让MLLM自身充当在线3D重建器：预测头直接从隐藏状态解码逐帧稠密深度与相机位姿，无需外部几何模块，同一状态同时用于回答空间问题并决定何时响应。<br>
◆ 针对标准ViT逐帧独立处理难以建立跨帧对应的问题，提出StreamLink，在视觉编码器早期加入时序建模，使每帧在进入LLM前与历史帧建立关联。<br>
◆ 训练采用几何与空间指令混合数据，并发现几何监督反过来提升空间推理能力，体现两项任务的相互促进。<br>
◆ 实验上Uspace-4B在Co3Dv2位姿上与流式重建模型CUT3R相当，在KITTI视频深度上超越它，同一权重在VSI-Bench达74.2，为对比空间MLLM中最佳。<br>
◆ 在Stream3D-Bench上答案时机准确率达96.1%，单GPU每帧处理约33毫秒，表明重建与推理可由单一简洁MLLM共同承担。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40503">PlanePruner: Plane-Guided Visual Token Compression for 3D Spatial Reasoning</a><p>本文针对多视角视觉语言模型在三维空间推理中视觉token序列过长、处理成本高的问题，提出平面引导的视觉token压缩框架PlanePruner。<br>
◆ 利用室内场景的平面结构先验，将覆盖同一拟合平面的观测聚合，并保留平面朝向与位置作为几何线索。<br>
◆ 在池化前进行特征增强，由轻量编码器基于外观、patch几何和平面描述符学习特征残差更新。<br>
◆ 利用答案监督联合训练该编码器与语言模型适配器，得到与问题无关、可跨查询复用的场景表示。<br>
◆ 在统一骨干和相同视觉token上限下，于VSI-Bench、ScanQA和SQA3D上优于所比较的视觉token压缩方法，VSI-Bench提升最显著。<br>
◆ 将2420个视觉token压缩至512个，VSI-Bench总体得分达47.02。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2611.41423">MURIS: A Map-Centric Multimodal Model and Benchmark for Indoor Spatial Reasoning</a><p>论文针对室内空间推理中地图信息被简化为有损文本或离散选项的问题，提出以地图为中心的多模态模型与基准MURIS，通过连续坐标任务直接进行视觉地图推理。<br>
◆ 构建MURIS-Bench基准，包含自我到地图定位、空间语言 grounding 和路径规划三类连续坐标任务，覆盖合成与扫描环境。<br>
◆ 开发可扩展数据管线，将模拟器与扫描元数据转化为几何验证监督，生成186,646条MURIS-Instruct训练样本。<br>
◆ 评估20种开源与专有MLLM配置，发现通用模型严格位姿精度近零，粗粒度语义 grounding 和近似路径生成难以转化为度量精度或避障执行。<br>
◆ 同骨干对照实验表明，地图专用监督可显著提升能力且无需任务专用架构模块，混合源训练在保持合成性能的同时增强扫描域泛化。<br>
◆ 数据规模与难度分析显示定位随监督快速提升，实例歧义与障碍约束几何仍是 grounding 和规划的主要挑战。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47971">Game as Environment: Advancing Spatial Reasoning in VLMs with a 3D Open-World Game</a><details><summary>摘要</summary>论文针对视觉语言模型在三维空间推理中缺乏可扩展精确几何真值数据的问题，提出以3D开放世界游戏作为可验证、低成本的环境范式，并构建仅用CPU的Minecraft数据引擎。<br>
◆ 该引擎集成程序化三维世界构建、精确几何与可见性提取、空间VQA合成及质量校验，可生成50万条游戏样本。<br>
◆ 在六个基准上，50万游戏样本使7B/8B模型提升12.8至15.5个百分点且无退化，平均超过未调优的72B模型和同骨干专家模型。<br>
◆ 准确率从1万到50万样本呈对数线性增长，更大骨干斜率更陡、迁移更强；消融表明迁移主要依赖粗粒度三维布局、遮挡结构和多视图几何而非纹理。<br>
◆ 联合训练中游戏数据充当几何倍增器，将MindCube提升至85.0%，并增加场景多样性以缓解室内模拟器过拟合，在SAT-Real上达83.7%。</details></td></tr>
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
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45237">SolidGeoGen: Advancing Multimodal Solid-Geometry and Spatial Reasoning through Verifiable Symbolic Generation</a><details><summary>摘要</summary>论文针对立体几何多模态数据稀缺且生成质量不足的问题，提出符号化生成框架SolidGeoGen，为多模态大模型的立体几何与空间推理提供可验证的高质量监督数据。<br>
◆ 方法要点：SolidGeoGen以符号化方式生成多样化立体几何题目，同步产出对齐图形、形式化表示和可验证推理链，保证数据内部一致，兼顾训练与评测需求。<br>
◆ 数据构建：基于该框架构建S²Bench基准，覆盖十类立体几何与空间推理任务、共2000题，并构建含10000例的S²Train训练语料。<br>
◆ 训练框架：提出VISTA，融合视觉结构信息与符号推理轨迹辅助训练。<br>
◆ 评测结果：S²Bench难度高，所有开源MLLM平均准确率低于30%，最强闭源模型仅达67.2%；VISTA在9B与27B规模上均显著提升S²Bench准确率。<br>
◆ 泛化验证：VISTA在多模态数学推理与空间智能等外部基准上取得一致增益，表明符号生成可为复杂多模态推理提供可扩展、可靠的监督。</details></td></tr>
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
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2612.43410">Human-Scene Graph: Agentic Body-Aware Spatial Reasoning</a> · <a href="https://mirapurkrabek.github.io/human-scene-graph/">代码</a><details><summary>摘要</summary>论文针对具身智能助手需理解人体与场景时序度量关系的问题，提出首个基于真实长视频的身体感知度量空间推理基准Human-Scene QA 5K及持久度量记忆框架HSG。<br>
◆ 基准涵盖静态几何、动态人体-场景关系及指定几何编辑，答案来自真值标注并以数值容差确定性评分而非LLM评判。<br>
◆ HSG构建对象与关节化身体的持久度量记忆，冻结的视觉语言模型通过几何工具查询该记忆。<br>
◆ HSG无需微调即可显著提升各评估VLM，GPT-5.6 Luna准确率从帧检索的20.2%提升至30.0%。<br>
◆ 压缩机制使HSG随录制时长增长仍保持紧凑，并保留大部分推理精度。<br>
◆ 真值消融表明感知与对象定位是主要性能瓶颈，该基准为度量人体-场景推理提供测试平台。</details></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2509.18905">How Far are VLMs from Visual Spatial Intelligence? A Benchmark-Driven Perspective</a> · <a href="https://sibench.github.io/Awesome-Visual-Spatial-Reasoning/">代码</a><details><summary>摘要</summary>本文系统评估视觉语言模型在视觉空间推理方面的能力，通过文献综述与基准构建揭示模型与人类水平之间的差距。<br>
◆ 从输入模态、模型架构、训练策略和推理机制四个维度梳理了现有视觉空间推理方法。<br>
◆ 将空间智能划分为基础感知、空间理解和空间规划三个能力层级，构建了涵盖近20个开源数据集、23种任务设置的SIBench基准。<br>
◆ 对当前先进视觉语言模型的实验显示，模型在基础感知任务上表现尚可，但在理解与规划任务上持续表现不佳，尤其在数值估计、多视角推理、时序动态和空间想象方面差距显著。<br>
◆ 研究揭示了感知与推理之间存在明显鸿沟，为未来空间智能研究提供了系统路线图和综合基准。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2609.38717">Soft Spatial Reasoning</a> · <a href="https://github.com/rafiibnsultan/Soft_Spatial_Reasoning">代码</a><details><summary>摘要</summary>本文针对大型视觉语言模型在空间推理中因链式思维逐步硬性选择离散词元而导致的过早离散化与错误传播问题，提出软空间推理（Soft Spatial Reasoning）后训练框架，用连续软状态替代单步硬选择。<br>
◆ 方法核心：在每个中间推理步骤混合多个候选词元的嵌入形成连续软状态，使多种候选延续共同影响后续推理，而非过早锁定单一词元。<br>
◆ 自适应控制：提出AdaptSoft控制器，依据当前隐藏状态与预测不确定性，逐步调整软度，避免冲突空间关系被混合后干扰推理。<br>
◆ 训练目标：设计梯度对齐学习目标，无需中间推理监督即可为软度控制提供分步学习信号。<br>
◆ 实验结果：在多个空间基准上，该方法以相同骨干网络优于硬性及固定软度CoT基线，并超过多种现有LVLM。<br>
◆ 开源情况：代码已在GitHub公开。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2609.38716">SpatialCORE: Confidence-Aware Grounded Spatial Reasoning in Large Vision-Language Models</a> · <a href="https://github.com/rafiibnsultan/SpatialCORE">代码</a><details><summary>摘要</summary>本文针对大型视觉语言模型空间推理薄弱、现有方法仅优化答案正确性而忽视定位置信度的问题，提出后训练框架SpatialCORE，将模型对生成定位的自身置信度转化为空间推理的学习信号。<br>
◆ 核心创新是让模型从“既准确又自信”的定位中推理，而非仅追求最终答案正确。<br>
◆ 方法采用自调节空间奖励，用坐标token置信度对每个预测边界框的匹配质量加权，强化高置信且准确的定位。<br>
◆ 引入答案门控机制，将定位优化与最终答案正确性绑定，避免奖励脱离自信定位的正确答案。<br>
◆ 在多个基准上取得开源及专用空间推理模型中的最优结果，并能在零样本下有效迁移到未见数据分布。<br>
◆ 代码已开源，体现了方法的可复现性与实用价值。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.41456">One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction</a><details><summary>摘要</summary>论文针对流式视频空间推理与三维重建长期分离的问题，提出原生多模态大模型Uspace，在单次因果前向中统一完成空间问答与在线几何重建。<br>
◆ 方法核心是让MLLM自身充当在线3D重建器：预测头直接从隐藏状态解码逐帧稠密深度与相机位姿，无需外部几何模块，同一状态同时用于回答空间问题并决定何时响应。<br>
◆ 针对标准ViT逐帧独立处理难以建立跨帧对应的问题，提出StreamLink，在视觉编码器早期加入时序建模，使每帧在进入LLM前与历史帧建立关联。<br>
◆ 训练采用几何与空间指令混合数据，并发现几何监督反过来提升空间推理能力，体现两项任务的相互促进。<br>
◆ 实验上Uspace-4B在Co3Dv2位姿上与流式重建模型CUT3R相当，在KITTI视频深度上超越它，同一权重在VSI-Bench达74.2，为对比空间MLLM中最佳。<br>
◆ 在Stream3D-Bench上答案时机准确率达96.1%，单GPU每帧处理约33毫秒，表明重建与推理可由单一简洁MLLM共同承担。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2612.40503">PlanePruner: Plane-Guided Visual Token Compression for 3D Spatial Reasoning</a><details><summary>摘要</summary>本文针对多视角视觉语言模型在三维空间推理中视觉token序列过长、处理成本高的问题，提出平面引导的视觉token压缩框架PlanePruner。<br>
◆ 利用室内场景的平面结构先验，将覆盖同一拟合平面的观测聚合，并保留平面朝向与位置作为几何线索。<br>
◆ 在池化前进行特征增强，由轻量编码器基于外观、patch几何和平面描述符学习特征残差更新。<br>
◆ 利用答案监督联合训练该编码器与语言模型适配器，得到与问题无关、可跨查询复用的场景表示。<br>
◆ 在统一骨干和相同视觉token上限下，于VSI-Bench、ScanQA和SQA3D上优于所比较的视觉token压缩方法，VSI-Bench提升最显著。<br>
◆ 将2420个视觉token压缩至512个，VSI-Bench总体得分达47.02。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2611.41423">MURIS: A Map-Centric Multimodal Model and Benchmark for Indoor Spatial Reasoning</a><details><summary>摘要</summary>论文针对室内空间推理中地图信息被简化为有损文本或离散选项的问题，提出以地图为中心的多模态模型与基准MURIS，通过连续坐标任务直接进行视觉地图推理。<br>
◆ 构建MURIS-Bench基准，包含自我到地图定位、空间语言 grounding 和路径规划三类连续坐标任务，覆盖合成与扫描环境。<br>
◆ 开发可扩展数据管线，将模拟器与扫描元数据转化为几何验证监督，生成186,646条MURIS-Instruct训练样本。<br>
◆ 评估20种开源与专有MLLM配置，发现通用模型严格位姿精度近零，粗粒度语义 grounding 和近似路径生成难以转化为度量精度或避障执行。<br>
◆ 同骨干对照实验表明，地图专用监督可显著提升能力且无需任务专用架构模块，混合源训练在保持合成性能的同时增强扫描域泛化。<br>
◆ 数据规模与难度分析显示定位随监督快速提升，实例歧义与障碍约束几何仍是 grounding 和规划的主要挑战。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h1>机器人导航</h1>

<h2 id="vln">VLN</h2>

[查看全部 498 篇 →](./docs/topics/vln.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.49133">Do We Need Agents at Test Time? Rethinking Agentic Vision-and-Language Navigation</a><p>本文针对现有具身视觉语言导航方法依赖测试时在线推理智能体进行规划、验证与纠偏的问题，提出A2G框架，将智能体推理从在线决策转移到离线策略构建，把导航经验编译为可复用的可执行策略图。<br>
◆ 通过离线多智能体协作，将导航经验编译成可复用的可执行策略图，部署时策略图保持固定。<br>
◆ 沿策略图依赖关系追踪失败，联合修订技能接口、完成判据和恢复分支，迭代优化图结构，同时保持底层模型冻结。<br>
◆ 执行路径可根据实时观测自适应调整，但无需任何在线规划智能体调用。<br>
◆ 仅使用R2R-CE训练集的5%，在单目R2R-CE Val-Unseen上达到82.1%成功率，超越此前所有方法。<br>
◆ 论文将公开全部代码、编译后的策略图及Unitree G1人形机器人完整真实部署代码。</p></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47997">RG-VLN: Benchmarking Underspecified Request Grounding in Vision-Language Navigation</a><p>本文提出请求定位视觉语言导航（Request Grounding VLN）新任务并构建RG-VLN基准，以解决用户请求信息不完整时需联合进行目标定位、空间推理与路径规划的问题。<br>
◆ 构建RG-VLN基准，覆盖MP3D与HM3D场景共6000余条轨迹，包含VLM生成与人工撰写的请求。<br>
◆ 每条轨迹关联详细路径指令、保持路径的改写及导航信息逐步减少的欠指定请求，支持对导航规范程度的受控分析。<br>
◆ 实验显示，用欠指定请求替代详细指令使代表性VLN方法成功率下降68.5%至74.3%，而保持路径的改写影响很小。<br>
◆ 导航细节密度越低性能越差，表明导航规范减少是主要难点来源。<br>
◆ 提出层次化框架HiNav，通过闭环、场景接地的文本引导连接请求推理与导航执行，可将现有VLN策略作为即插即用执行器，在所有划分上取得最高成功率，相对最强基线提升7.2%至21.2%。</p></td></tr>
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
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.49133">Do We Need Agents at Test Time? Rethinking Agentic Vision-and-Language Navigation</a><details><summary>摘要</summary>本文针对现有具身视觉语言导航方法依赖测试时在线推理智能体进行规划、验证与纠偏的问题，提出A2G框架，将智能体推理从在线决策转移到离线策略构建，把导航经验编译为可复用的可执行策略图。<br>
◆ 通过离线多智能体协作，将导航经验编译成可复用的可执行策略图，部署时策略图保持固定。<br>
◆ 沿策略图依赖关系追踪失败，联合修订技能接口、完成判据和恢复分支，迭代优化图结构，同时保持底层模型冻结。<br>
◆ 执行路径可根据实时观测自适应调整，但无需任何在线规划智能体调用。<br>
◆ 仅使用R2R-CE训练集的5%，在单目R2R-CE Val-Unseen上达到82.1%成功率，超越此前所有方法。<br>
◆ 论文将公开全部代码、编译后的策略图及Unitree G1人形机器人完整真实部署代码。</details></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47997">RG-VLN: Benchmarking Underspecified Request Grounding in Vision-Language Navigation</a><details><summary>摘要</summary>本文提出请求定位视觉语言导航（Request Grounding VLN）新任务并构建RG-VLN基准，以解决用户请求信息不完整时需联合进行目标定位、空间推理与路径规划的问题。<br>
◆ 构建RG-VLN基准，覆盖MP3D与HM3D场景共6000余条轨迹，包含VLM生成与人工撰写的请求。<br>
◆ 每条轨迹关联详细路径指令、保持路径的改写及导航信息逐步减少的欠指定请求，支持对导航规范程度的受控分析。<br>
◆ 实验显示，用欠指定请求替代详细指令使代表性VLN方法成功率下降68.5%至74.3%，而保持路径的改写影响很小。<br>
◆ 导航细节密度越低性能越差，表明导航规范减少是主要难点来源。<br>
◆ 提出层次化框架HiNav，通过闭环、场景接地的文本引导连接请求推理与导航执行，可将现有VLN策略作为即插即用执行器，在所有划分上取得最高成功率，相对最强基线提升7.2%至21.2%。</details></td></tr>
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

<h2 id="人形导航与感知行走">人形导航与感知行走</h2>

[查看全部 114 篇 →](./docs/topics/人形导航与感知行走.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44446">Learning Decision-Aware Forward Dynamics with Path-Conditioned Risk for Humanoid Navigation</a><p>论文针对人形机器人导航中前向动力学模型在记录轨迹上精度高却不能可靠排序候选指令风险的问题，提出决策感知的感知式前向动力学模型，预测指令条件下的轨迹及碰撞与跌倒概率。<br>
◆ 通过恢复规划器状态并在共享扰动下重执行计划与备选方案，构建决策分支，暴露优化器导致的风险低估，支持规划器感知的评估与训练。<br>
◆ 沿每条预测路径采样地形几何信息，细化对竞争轨迹的失败预测。<br>
◆ 决策分支上的风险排序准确性与导航成功率的相关系数达0.78，远高于记录轨迹平均精度的0.06。<br>
◆ 仿真中风险感知MPPI规划器在墙体和障碍物间达到98.6%的成功率，失败率仅0.7%。<br>
◆ 在真实Unitree G1上，该模型引导盲行走策略越过其无法感知的地形。</p></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2608.12860">HumanoidVLN: A Physics-Grounded Simulator and Benchmark for Vision-Language Navigation Across Diverse Humanoid Embodiments</a> · <a href="https://humanoid-vln.github.io/">代码</a><p>本文针对人形机器人视觉语言导航中双足运动物理约束、形态差异与自我中心观测失真等现有基准无法覆盖的问题，提出基于NVIDIA Isaac Sim的物理仿真器与基准HumanoidVLN。<br>
◆ 平台通过分层控制栈（强化学习运动策略加可替换PD或MPC路径跟踪器）支持可扩展人形配置，在Unitree G1、H1及Internal-A、B四款机器人上验证，覆盖10-12个下肢自由度与1.17至1.80米身高。<br>
◆ 环境取自艺术设计场景与3D高斯泼溅重建，筛选可导航面积超100平方米，指令由双生成器-审核器加改写器的多智能体流程并辅以人工验证生成，产出933个碰撞感知参考回合，每回合配一条细粒度指令与三条粗粒度风格变体。<br>
◆ 平台以最小改动兼容NaVILA、DualVLN、StreamVLN与JanusVLN等VLN模型，在四模型四形态评测中JanusVLN取得最高平均成功率43.55%与nDTW 48.38。<br>
◆ 20回合DualVLN与Unitree G1的仿真到实机试点显示导航误差强相关（r=0.935），平均绝对差0.68米，平均轨迹相似度0.782 nDTW，揭示了VLN模型、控制器与人形形态在物理执行下的交互作用。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2609.25363">HOTICE: Whole-Body Humanoid Object Transportation in Cluttered Environments</a><p>本文针对人形机器人在机器人与所携带物体周围自由空间均受限的杂乱环境中运输物体这一难题，提出全身学习框架HOTICE。<br>
◆ 提出人-物解耦势场，联合编码机器人与被携物体的避障引导，实现二者协调的障碍感知运动。<br>
◆ 设计双智能体强化学习架构，解耦上下半身控制，同时通过共享状态观测与奖励保持全身协调，以应对全身移动操作的大动作空间。<br>
◆ 采用专家到通才的蒸馏策略，将特权教师策略蒸馏为单一可部署学生策略，提升跨杂乱场景的泛化能力。<br>
◆ 在MuJoCo仿真与真实Unitree G1人形机器人上评估，对不同形状物体在杂乱场景中实现有效稳健的运输。<br>
◆ 结果表明HOTICE能可靠协调全身运动与物体感知避障，有效泛化至未见杂乱环境，并在sim2real部署中表现良好。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.21739">STREAM-Nav: Two-Stage Route-Guided Generation of Whole-Body Motion for Humanoid Navigation in Dynamic Crowds</a><p>论文针对动态人群中的人形机器人导航中路径规划与全身运动脱节、长时域全身规划计算代价高的问题，提出STREAM-Nav两阶段条件流框架，用长时域路径引导短时域全身运动生成。<br>
◆ 方法上采用两阶段条件流：Coarse阶段提出路径及对应全身参考，Guided阶段以每条候选路径为条件生成新路径与运动参考，实现路径与全身运动的联合协调。<br>
◆ 训练上先用几何筛选的闭环轨迹训练生成器，再在物理仿真中通过强化学习精调，提升生成运动的可行性与鲁棒性。<br>
◆ 针对静态障碍场景设计Coarse阶段静态几何适配器CSA调整路径提议，并在选择器中计入障碍物间隙。<br>
◆ 仿真中在反应式行人场景下，STREAM-Nav在五个独立训练种子中完成120项人群导航任务中的118项，相比AGILE+ORCA将机器人-行人平均接触事件减少50.8%。<br>
◆ 在Unitree G1上仅用机载LiDAR完成动态人群（含与不含静态障碍）的真实部署验证。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20769">Learning Contact-Guided Blind Navigation for Humanoid Robots</a><p>本文针对在黑暗、烟雾及透明反光物体等场景下传统外部感知不可靠的问题，提出接触引导的人形机器人盲导航问题，并给出分层师生框架训练基于运动控制器的导航策略。<br>
◆ 训练阶段采用接触门控教师策略，仅在机器人触碰障碍物后才观测该障碍几何信息，同时由特权评论家访问完整障碍地图。<br>
◆ 通过动作监督与潜在表征对齐，将教师策略蒸馏为仅依赖双路二进制手部接触信号的循环学生策略，并进一步进行学生单智能体强化学习。<br>
◆ 仿真中在三种障碍场景下取得92.5%的平均导航成功率，在交互安全性和完成效率上整体优于基线方法。<br>
◆ 在Unitree G1人形机器人上开展真实实验，验证了无需外部障碍测量的接触触发避障与目标恢复能力。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.36684">Latent Safety Filtering for Humanoid Locomotion Using Hamilton-Jacobi Reachability</a><p>本文针对人形机器人学习型运动控制器缺乏导航安全保障的问题，提出基于Hamilton-Jacobi可达性的学习式安全滤波框架，将视觉观测、LiDAR点云和标称速度指令映射为安全速度指令。<br>
◆ 滤波器采用actor-critic算法训练，actor估计最安全策略，critic评估不同状态下该策略的安全性。<br>
◆ 系统评估了纯视觉、纯LiDAR和多模态三种安全滤波器，均能提升导航安全性。<br>
◆ LiDAR-视觉多模态滤波器表现最佳，取得最高导航成功率、最低碰撞率和最大最小障碍距离，体现互补传感模态的优势。<br>
◆ 通过在真实演示轨迹上微调，框架成功部署于Unitree G1人形机器人，验证了学习式安全滤波与多模态感知用于更安全人形运动的潜力。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.16671">BriLL: Bridging the Perception Gap in LiDAR Height Maps for Humanoid Locomotion</a><p>论文针对真实LiDAR高度图中点云噪声、遮挡和里程计漂移导致其偏离仿真输入、进而降低人形机器人落足精度与行走稳定性的问题，提出感知式运动框架BriLL，将高度参考不变的Terrain表征与机载建图相结合。<br>
◆ 方法上通过减去地图均值消除统一垂直偏移，构建对高度参考不敏感的地形表征，降低仿真与真实输入间的感知差距。<br>
◆ 编码器将处理后的高度图与本体感知历史融合，生成供策略使用的地形表征；训练时由解码器从该表征重建无噪声高度图，以增强表征的鲁棒性。<br>
◆ 机载建图流程融合多帧点云，结合踏面结构引导的补全与高频位姿对齐，提升高度图的几何质量。<br>
◆ 仿真实验中，五类地形上的平均成功率接近使用理想地图的参考水平。<br>
◆ 在全身人形机器人上实现单一策略零样本部署，稳定穿越多样地形，并在水洼、夜间低光等挑战性条件下保持可靠行走。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.15247">LoNG: Learning Unified Humanoid Locomotion, Navigation, and Gaze</a><p>论文针对人形机器人在崎岖地形导航中依赖固定接口模块或分阶段教师-学生训练的问题，提出LoNG方法，在单一策略和单一训练阶段中联合学习运动、导航与注视，无需人类动作参考、教师策略或预训练模块。<br>
◆ 方法核心是在目标函数中分离不同时间尺度：密集稳定性通道与稀疏导航通道各自拥有独立的评论家和时间跨度，从而同时处理亚秒级平衡修正与秒级路线决策。<br>
◆ 导航仅通过目标奖励学习，不规定路径；注视作为动作的一部分，由自监督事后先验引导，奖励头部看向机器人随后行走的位置。<br>
◆ 每帧深度图被重投影为以机器人为中心的保持头部运动时对齐的高度网格，实现感知与运动解耦。<br>
◆ 仿真中，LoNG在带障碍和迷宫的地形上达到80.9%的目标到达率，而相同奖励在共享时间跨度下最高仅20.2%。<br>
◆ 实机上一套策略即可完成上下楼梯、绕障和超过20米的远距离目标导航。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12609">HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning</a><p>论文针对复杂不平地形下人体感知的人形机器人导航问题，提出一种分层深度强化学习框架HU2NUT，通过两阶段训练与四条学习流水线实现从仿真到实机的迁移。<br>
◆ 第一阶段训练低层运动教师策略，采用模仿式深度强化学习，利用特权地形信息和人类运动基元引导步态，再蒸馏出仅依赖本体感知的学生策略用于实际部署。<br>
◆ 并行训练高层导航策略，直接以序列化激光雷达扫描为输入，简化感知方式提升了导航性能与仿真到现实的迁移能力。<br>
◆ 第二阶段将学生策略状态引入导航策略，在不平整且有人群环境中基于全身人形模型联合训练，弥补简化模型忽略全身动力学与地形粗糙度的缺陷。<br>
◆ 大量基准测试验证了各策略的有效性，并在Unitree G1人形机器人上的硬件实验证实了仿真到现实的迁移能力。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11355">Learning Natural Humanoid Locomotion across Morphologies: From Whole-Body Walking to Perceptive Stair Traversal</a><p>论文针对人形机器人自然运动受形态差异与不平地形约束的问题，提出以强化学习为核心、从全身行走扩展到感知楼梯穿越的模块化框架。<br>
◆ 在Booster T1上部署全身策略，相比官方控制器将平均绝对机械功率降低41.2%、力矩变化率RMS降低29.5%。<br>
◆ 跨五种人形机器人的运输成本研究发现不同手臂摆动模式自然涌现，表明仅靠能量最小化未必产生类人步态。<br>
◆ 将交互网格运动重定向适配到非人类比例，并引入速度索引参考运动，使T1步态更少下蹲、更对称，训练奖励平台所需步数减少约65%。<br>
◆ 基于高度图和受人类迈步子动作启发的奖励训练感知楼梯策略，并与行走策略融合，仿真中可上25厘米台阶，且在两种物理引擎和多种形态上验证。<br>
◆ 行走策略在T1实机验证，楼梯与感知管线在仿真中评估并回放真实相机数据，展示了从自然行走到感知运动的模块化路径。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2610.10748">TAPNAV: Humanoid Navigation through Tactile Active Perception</a><p>针对视觉受限环境下人形机器人因里程计漂移与定位不确定性累积而难以导航的问题，本文提出TAPNAV触觉主动感知框架，使机器人通过主动探测周围结构实现无视觉导航。<br>
◆ 方法上，TAPNAV融合里程计、IMU与触觉接触观测维护位姿信念，并将不确定性感知的全局路径规划与信息增益驱动的局部探测相耦合。<br>
◆ 全局规划器通过利用触觉校正机会搜索使预测定位不确定性保持有界的路线，局部规划器则选择最大化期望信息增益的探测动作。<br>
◆ 全身控制器协调人形机器人的 locomotion 与末端接触，以执行规划的导航与探测运动。<br>
◆ 在仿真及Unitree G1真机上跨多种平面布局与障碍几何进行评测，TAPNAV的状态估计误差低于基线，任务完成率高于基线。<br>
◆ 结果表明，主动规划与环境的物理交互可为无视觉条件下的人形机器人导航提供可靠定位线索。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2611.17598">X-Nav Technical Report: Real-World Long-Horizon Indoor-to-Outdoor Navigation on a Humanoid Robot</a> · <a href="https://jingyu198.github.io/jingyu.github.io/x-nav/en/index.html">代码</a><p>本文针对双足人形机器人从室内到室外的语言指令长程导航难题，提出X-Nav系统，构建了从数据采集到机器人部署的完整导航流水线。<br>
◆ 数据引擎在开源场景、部署站点数字孪生和真实机器人上采集导航数据，支撑模型训练与现场适配。<br>
◆ 导航模型MELIOR仅依赖机器人内置相机的RGB图像，提供预测动作的MELIOR-A和预测导航目标的MELIOR-N两个版本。<br>
◆ 智能体工作流X-Navarch将简短人类指令分解为子任务，并在机器人上部署MELIOR实现显式目标导航与避障。<br>
◆ 在灵犀X2上完成约百米的办公室大厅至邻楼商店长程任务，支持目的地变更、穿门到道路以及通过静态和动态障碍。<br>
◆ 部署时利用数字孪生数据适配MELIOR，提升闭环成功率后再迁移到真实站点；MELIOR-N在R2R-CE和RxR-CE基准上取得单路前向RGB流方法的最优结果。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.02168">Persistent Belief Filtering for Proprioceptive Humanoid Locomotion over Structured Terrain</a><p>本文针对无外感知传感器的人形机器人结构化地形行走问题，提出持久信念滤波（PBF）方法，通过递归融合本体感知历史来持续维护空间对齐的地形估计。<br>
◆ 方法核心：从短时本体感知历史估计当前地形信息，并将其与先前积累的信息递归融合，形成持久地形信念，弥补现有方法缺乏跨运动空间对齐地形估计的不足。<br>
◆ 置信度估计：基于持久地形信念的时间形状一致性计算置信度，与地形信念一同直接输入行走策略以实现地形自适应运动。<br>
◆ 仿真结果：在爬楼梯性能和地形重建精度上均有提升。<br>
◆ 实机验证：在楼梯和斜坡穿越中证明了PBF的有效性，消融实验评估了各关键组件对运动性能的贡献。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01924">TeamField: Reinforcement Learning for Humanoid Teams with Cooperative Motion Fields</a> · <a href="https://jinxxo-j.github.io/TeamField/">代码</a><p>本文针对复杂环境中人形机器人团队协作运动规划不足的问题，提出TeamField强化学习框架，通过将物体与全体人形机器人建模为单一刚体并引入协同运动场来联合引导团队平移与旋转。<br>
◆ 创新性地构建了一个联合引导团队无碰撞运动的场模型，同时规划整体平移与旋转并转化为各机器人的独立指令。<br>
◆ 采用两阶段训练策略，先在开阔空间学习跟随多样化团队指令，再在杂乱环境中学习执行TeamField生成的指令。<br>
◆ 提出CarryBench基准，用于评估人形团队在狭窄通道、急转弯和杂乱环境中的协同搬运能力。<br>
◆ 实验表明TeamField在未见布局和路线类型上优于现有方法，尤其在需要精确团队运动的受限空间中表现突出。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01397">SOLE Searching: Simulated Foot Drops for Perceptive Humanoid Locomotion</a><p>本文针对足式机器人感知仅提供几何地形、策略需隐式判断落脚点可靠性的问题，提出SOLE方法，通过仿真预测落脚点可支撑性并用于监督感知与强化学习。<br>
◆ 核心方法是在仿真地形上对机器人足踝施加随机载荷与推力进行“模拟落脚”，估计地形各处的落脚可支撑概率作为标签。<br>
◆ 用这些标签监督一个小型循环编码器，从机载LiDAR和深度信息中预测可支撑性与地形高度。<br>
◆ 在下游强化学习中，同一标签引导策略趋向更高可支撑性的落脚点。<br>
◆ 相比仅用高度图的策略，SOLE训练速度提升一倍；在34种地形上Unitree G1成功率达95%，高于高度图的89%和当前最优基线的84%。<br>
◆ 在最难的踏脚石、横梁和托盘间隙地形上成功率达75%，而对比方法分别为47%和51%，甚至超过以真值地形为条件的特权教师模型，并零样本部署到真实硬件，包括行走移动扶梯。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44446">Learning Decision-Aware Forward Dynamics with Path-Conditioned Risk for Humanoid Navigation</a><details><summary>摘要</summary>论文针对人形机器人导航中前向动力学模型在记录轨迹上精度高却不能可靠排序候选指令风险的问题，提出决策感知的感知式前向动力学模型，预测指令条件下的轨迹及碰撞与跌倒概率。<br>
◆ 通过恢复规划器状态并在共享扰动下重执行计划与备选方案，构建决策分支，暴露优化器导致的风险低估，支持规划器感知的评估与训练。<br>
◆ 沿每条预测路径采样地形几何信息，细化对竞争轨迹的失败预测。<br>
◆ 决策分支上的风险排序准确性与导航成功率的相关系数达0.78，远高于记录轨迹平均精度的0.06。<br>
◆ 仿真中风险感知MPPI规划器在墙体和障碍物间达到98.6%的成功率，失败率仅0.7%。<br>
◆ 在真实Unitree G1上，该模型引导盲行走策略越过其无法感知的地形。</details></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2608.12860">HumanoidVLN: A Physics-Grounded Simulator and Benchmark for Vision-Language Navigation Across Diverse Humanoid Embodiments</a> · <a href="https://humanoid-vln.github.io/">代码</a><details><summary>摘要</summary>本文针对人形机器人视觉语言导航中双足运动物理约束、形态差异与自我中心观测失真等现有基准无法覆盖的问题，提出基于NVIDIA Isaac Sim的物理仿真器与基准HumanoidVLN。<br>
◆ 平台通过分层控制栈（强化学习运动策略加可替换PD或MPC路径跟踪器）支持可扩展人形配置，在Unitree G1、H1及Internal-A、B四款机器人上验证，覆盖10-12个下肢自由度与1.17至1.80米身高。<br>
◆ 环境取自艺术设计场景与3D高斯泼溅重建，筛选可导航面积超100平方米，指令由双生成器-审核器加改写器的多智能体流程并辅以人工验证生成，产出933个碰撞感知参考回合，每回合配一条细粒度指令与三条粗粒度风格变体。<br>
◆ 平台以最小改动兼容NaVILA、DualVLN、StreamVLN与JanusVLN等VLN模型，在四模型四形态评测中JanusVLN取得最高平均成功率43.55%与nDTW 48.38。<br>
◆ 20回合DualVLN与Unitree G1的仿真到实机试点显示导航误差强相关（r=0.935），平均绝对差0.68米，平均轨迹相似度0.782 nDTW，揭示了VLN模型、控制器与人形形态在物理执行下的交互作用。</details></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2609.25363">HOTICE: Whole-Body Humanoid Object Transportation in Cluttered Environments</a><details><summary>摘要</summary>本文针对人形机器人在机器人与所携带物体周围自由空间均受限的杂乱环境中运输物体这一难题，提出全身学习框架HOTICE。<br>
◆ 提出人-物解耦势场，联合编码机器人与被携物体的避障引导，实现二者协调的障碍感知运动。<br>
◆ 设计双智能体强化学习架构，解耦上下半身控制，同时通过共享状态观测与奖励保持全身协调，以应对全身移动操作的大动作空间。<br>
◆ 采用专家到通才的蒸馏策略，将特权教师策略蒸馏为单一可部署学生策略，提升跨杂乱场景的泛化能力。<br>
◆ 在MuJoCo仿真与真实Unitree G1人形机器人上评估，对不同形状物体在杂乱场景中实现有效稳健的运输。<br>
◆ 结果表明HOTICE能可靠协调全身运动与物体感知避障，有效泛化至未见杂乱环境，并在sim2real部署中表现良好。</details></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.21739">STREAM-Nav: Two-Stage Route-Guided Generation of Whole-Body Motion for Humanoid Navigation in Dynamic Crowds</a><details><summary>摘要</summary>论文针对动态人群中的人形机器人导航中路径规划与全身运动脱节、长时域全身规划计算代价高的问题，提出STREAM-Nav两阶段条件流框架，用长时域路径引导短时域全身运动生成。<br>
◆ 方法上采用两阶段条件流：Coarse阶段提出路径及对应全身参考，Guided阶段以每条候选路径为条件生成新路径与运动参考，实现路径与全身运动的联合协调。<br>
◆ 训练上先用几何筛选的闭环轨迹训练生成器，再在物理仿真中通过强化学习精调，提升生成运动的可行性与鲁棒性。<br>
◆ 针对静态障碍场景设计Coarse阶段静态几何适配器CSA调整路径提议，并在选择器中计入障碍物间隙。<br>
◆ 仿真中在反应式行人场景下，STREAM-Nav在五个独立训练种子中完成120项人群导航任务中的118项，相比AGILE+ORCA将机器人-行人平均接触事件减少50.8%。<br>
◆ 在Unitree G1上仅用机载LiDAR完成动态人群（含与不含静态障碍）的真实部署验证。</details></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20769">Learning Contact-Guided Blind Navigation for Humanoid Robots</a><details><summary>摘要</summary>本文针对在黑暗、烟雾及透明反光物体等场景下传统外部感知不可靠的问题，提出接触引导的人形机器人盲导航问题，并给出分层师生框架训练基于运动控制器的导航策略。<br>
◆ 训练阶段采用接触门控教师策略，仅在机器人触碰障碍物后才观测该障碍几何信息，同时由特权评论家访问完整障碍地图。<br>
◆ 通过动作监督与潜在表征对齐，将教师策略蒸馏为仅依赖双路二进制手部接触信号的循环学生策略，并进一步进行学生单智能体强化学习。<br>
◆ 仿真中在三种障碍场景下取得92.5%的平均导航成功率，在交互安全性和完成效率上整体优于基线方法。<br>
◆ 在Unitree G1人形机器人上开展真实实验，验证了无需外部障碍测量的接触触发避障与目标恢复能力。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.36684">Latent Safety Filtering for Humanoid Locomotion Using Hamilton-Jacobi Reachability</a><details><summary>摘要</summary>本文针对人形机器人学习型运动控制器缺乏导航安全保障的问题，提出基于Hamilton-Jacobi可达性的学习式安全滤波框架，将视觉观测、LiDAR点云和标称速度指令映射为安全速度指令。<br>
◆ 滤波器采用actor-critic算法训练，actor估计最安全策略，critic评估不同状态下该策略的安全性。<br>
◆ 系统评估了纯视觉、纯LiDAR和多模态三种安全滤波器，均能提升导航安全性。<br>
◆ LiDAR-视觉多模态滤波器表现最佳，取得最高导航成功率、最低碰撞率和最大最小障碍距离，体现互补传感模态的优势。<br>
◆ 通过在真实演示轨迹上微调，框架成功部署于Unitree G1人形机器人，验证了学习式安全滤波与多模态感知用于更安全人形运动的潜力。</details></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.16671">BriLL: Bridging the Perception Gap in LiDAR Height Maps for Humanoid Locomotion</a><details><summary>摘要</summary>论文针对真实LiDAR高度图中点云噪声、遮挡和里程计漂移导致其偏离仿真输入、进而降低人形机器人落足精度与行走稳定性的问题，提出感知式运动框架BriLL，将高度参考不变的Terrain表征与机载建图相结合。<br>
◆ 方法上通过减去地图均值消除统一垂直偏移，构建对高度参考不敏感的地形表征，降低仿真与真实输入间的感知差距。<br>
◆ 编码器将处理后的高度图与本体感知历史融合，生成供策略使用的地形表征；训练时由解码器从该表征重建无噪声高度图，以增强表征的鲁棒性。<br>
◆ 机载建图流程融合多帧点云，结合踏面结构引导的补全与高频位姿对齐，提升高度图的几何质量。<br>
◆ 仿真实验中，五类地形上的平均成功率接近使用理想地图的参考水平。<br>
◆ 在全身人形机器人上实现单一策略零样本部署，稳定穿越多样地形，并在水洼、夜间低光等挑战性条件下保持可靠行走。</details></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.15247">LoNG: Learning Unified Humanoid Locomotion, Navigation, and Gaze</a><details><summary>摘要</summary>论文针对人形机器人在崎岖地形导航中依赖固定接口模块或分阶段教师-学生训练的问题，提出LoNG方法，在单一策略和单一训练阶段中联合学习运动、导航与注视，无需人类动作参考、教师策略或预训练模块。<br>
◆ 方法核心是在目标函数中分离不同时间尺度：密集稳定性通道与稀疏导航通道各自拥有独立的评论家和时间跨度，从而同时处理亚秒级平衡修正与秒级路线决策。<br>
◆ 导航仅通过目标奖励学习，不规定路径；注视作为动作的一部分，由自监督事后先验引导，奖励头部看向机器人随后行走的位置。<br>
◆ 每帧深度图被重投影为以机器人为中心的保持头部运动时对齐的高度网格，实现感知与运动解耦。<br>
◆ 仿真中，LoNG在带障碍和迷宫的地形上达到80.9%的目标到达率，而相同奖励在共享时间跨度下最高仅20.2%。<br>
◆ 实机上一套策略即可完成上下楼梯、绕障和超过20米的远距离目标导航。</details></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12609">HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning</a><details><summary>摘要</summary>论文针对复杂不平地形下人体感知的人形机器人导航问题，提出一种分层深度强化学习框架HU2NUT，通过两阶段训练与四条学习流水线实现从仿真到实机的迁移。<br>
◆ 第一阶段训练低层运动教师策略，采用模仿式深度强化学习，利用特权地形信息和人类运动基元引导步态，再蒸馏出仅依赖本体感知的学生策略用于实际部署。<br>
◆ 并行训练高层导航策略，直接以序列化激光雷达扫描为输入，简化感知方式提升了导航性能与仿真到现实的迁移能力。<br>
◆ 第二阶段将学生策略状态引入导航策略，在不平整且有人群环境中基于全身人形模型联合训练，弥补简化模型忽略全身动力学与地形粗糙度的缺陷。<br>
◆ 大量基准测试验证了各策略的有效性，并在Unitree G1人形机器人上的硬件实验证实了仿真到现实的迁移能力。</details></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11355">Learning Natural Humanoid Locomotion across Morphologies: From Whole-Body Walking to Perceptive Stair Traversal</a><details><summary>摘要</summary>论文针对人形机器人自然运动受形态差异与不平地形约束的问题，提出以强化学习为核心、从全身行走扩展到感知楼梯穿越的模块化框架。<br>
◆ 在Booster T1上部署全身策略，相比官方控制器将平均绝对机械功率降低41.2%、力矩变化率RMS降低29.5%。<br>
◆ 跨五种人形机器人的运输成本研究发现不同手臂摆动模式自然涌现，表明仅靠能量最小化未必产生类人步态。<br>
◆ 将交互网格运动重定向适配到非人类比例，并引入速度索引参考运动，使T1步态更少下蹲、更对称，训练奖励平台所需步数减少约65%。<br>
◆ 基于高度图和受人类迈步子动作启发的奖励训练感知楼梯策略，并与行走策略融合，仿真中可上25厘米台阶，且在两种物理引擎和多种形态上验证。<br>
◆ 行走策略在T1实机验证，楼梯与感知管线在仿真中评估并回放真实相机数据，展示了从自然行走到感知运动的模块化路径。</details></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2610.10748">TAPNAV: Humanoid Navigation through Tactile Active Perception</a><details><summary>摘要</summary>针对视觉受限环境下人形机器人因里程计漂移与定位不确定性累积而难以导航的问题，本文提出TAPNAV触觉主动感知框架，使机器人通过主动探测周围结构实现无视觉导航。<br>
◆ 方法上，TAPNAV融合里程计、IMU与触觉接触观测维护位姿信念，并将不确定性感知的全局路径规划与信息增益驱动的局部探测相耦合。<br>
◆ 全局规划器通过利用触觉校正机会搜索使预测定位不确定性保持有界的路线，局部规划器则选择最大化期望信息增益的探测动作。<br>
◆ 全身控制器协调人形机器人的 locomotion 与末端接触，以执行规划的导航与探测运动。<br>
◆ 在仿真及Unitree G1真机上跨多种平面布局与障碍几何进行评测，TAPNAV的状态估计误差低于基线，任务完成率高于基线。<br>
◆ 结果表明，主动规划与环境的物理交互可为无视觉条件下的人形机器人导航提供可靠定位线索。</details></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2611.17598">X-Nav Technical Report: Real-World Long-Horizon Indoor-to-Outdoor Navigation on a Humanoid Robot</a> · <a href="https://jingyu198.github.io/jingyu.github.io/x-nav/en/index.html">代码</a><details><summary>摘要</summary>本文针对双足人形机器人从室内到室外的语言指令长程导航难题，提出X-Nav系统，构建了从数据采集到机器人部署的完整导航流水线。<br>
◆ 数据引擎在开源场景、部署站点数字孪生和真实机器人上采集导航数据，支撑模型训练与现场适配。<br>
◆ 导航模型MELIOR仅依赖机器人内置相机的RGB图像，提供预测动作的MELIOR-A和预测导航目标的MELIOR-N两个版本。<br>
◆ 智能体工作流X-Navarch将简短人类指令分解为子任务，并在机器人上部署MELIOR实现显式目标导航与避障。<br>
◆ 在灵犀X2上完成约百米的办公室大厅至邻楼商店长程任务，支持目的地变更、穿门到道路以及通过静态和动态障碍。<br>
◆ 部署时利用数字孪生数据适配MELIOR，提升闭环成功率后再迁移到真实站点；MELIOR-N在R2R-CE和RxR-CE基准上取得单路前向RGB流方法的最优结果。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.02168">Persistent Belief Filtering for Proprioceptive Humanoid Locomotion over Structured Terrain</a><details><summary>摘要</summary>本文针对无外感知传感器的人形机器人结构化地形行走问题，提出持久信念滤波（PBF）方法，通过递归融合本体感知历史来持续维护空间对齐的地形估计。<br>
◆ 方法核心：从短时本体感知历史估计当前地形信息，并将其与先前积累的信息递归融合，形成持久地形信念，弥补现有方法缺乏跨运动空间对齐地形估计的不足。<br>
◆ 置信度估计：基于持久地形信念的时间形状一致性计算置信度，与地形信念一同直接输入行走策略以实现地形自适应运动。<br>
◆ 仿真结果：在爬楼梯性能和地形重建精度上均有提升。<br>
◆ 实机验证：在楼梯和斜坡穿越中证明了PBF的有效性，消融实验评估了各关键组件对运动性能的贡献。</details></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01924">TeamField: Reinforcement Learning for Humanoid Teams with Cooperative Motion Fields</a> · <a href="https://jinxxo-j.github.io/TeamField/">代码</a><details><summary>摘要</summary>本文针对复杂环境中人形机器人团队协作运动规划不足的问题，提出TeamField强化学习框架，通过将物体与全体人形机器人建模为单一刚体并引入协同运动场来联合引导团队平移与旋转。<br>
◆ 创新性地构建了一个联合引导团队无碰撞运动的场模型，同时规划整体平移与旋转并转化为各机器人的独立指令。<br>
◆ 采用两阶段训练策略，先在开阔空间学习跟随多样化团队指令，再在杂乱环境中学习执行TeamField生成的指令。<br>
◆ 提出CarryBench基准，用于评估人形团队在狭窄通道、急转弯和杂乱环境中的协同搬运能力。<br>
◆ 实验表明TeamField在未见布局和路线类型上优于现有方法，尤其在需要精确团队运动的受限空间中表现突出。</details></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01397">SOLE Searching: Simulated Foot Drops for Perceptive Humanoid Locomotion</a><details><summary>摘要</summary>本文针对足式机器人感知仅提供几何地形、策略需隐式判断落脚点可靠性的问题，提出SOLE方法，通过仿真预测落脚点可支撑性并用于监督感知与强化学习。<br>
◆ 核心方法是在仿真地形上对机器人足踝施加随机载荷与推力进行“模拟落脚”，估计地形各处的落脚可支撑概率作为标签。<br>
◆ 用这些标签监督一个小型循环编码器，从机载LiDAR和深度信息中预测可支撑性与地形高度。<br>
◆ 在下游强化学习中，同一标签引导策略趋向更高可支撑性的落脚点。<br>
◆ 相比仅用高度图的策略，SOLE训练速度提升一倍；在34种地形上Unitree G1成功率达95%，高于高度图的89%和当前最优基线的84%。<br>
◆ 在最难的踏脚石、横梁和托盘间隙地形上成功率达75%，而对比方法分别为47%和51%，甚至超过以真值地形为条件的特权教师模型，并零样本部署到真实硬件，包括行走移动扶梯。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="社交导航">社交导航</h2>

[查看全部 180 篇 →](./docs/topics/社交导航.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2607.16619">SAGE: A Socially-Aware Generative Engine for Heterogeneous Multi-Agent Navigation</a><p>该论文提出SAGE，一种面向异构多智能体导航的社会感知生成引擎，旨在解决开放人机环境中不同动力学与角色参与者之间的安全合规导航难题。SAGE将机器人与周围实体表示为有向异构图，通过异构图变换器编码类型特定的非对称交互，并基于扩散生成模块联合建模实体未来轨迹与机器人规划。核心创新如下：<br>
◆ 构建异构图变换器HGT，显式建模不同类型智能体间的非对称交互关系，区分动力学、自主性与社会角色差异。<br>
◆ 采用基于扩散的生成模块，将多智能体轨迹预测与机器人规划统一在同一框架内联合推理。<br>
◆ 提出免训练的安全-社会能量引导机制，融合碰撞、运动学、任务进度与角色条件社会合规等可微分约束。<br>
◆ 引导机制支持显式调控安全-精度-任务权衡且无需重训，可扩展至最多20台机器人的团队规模。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38400">AnticipSteer: Closed-Loop Anticipatory Steering of Motion Diffusion in Real Crowds</a><p>论文针对预训练运动扩散模型在动态人群中生成全身运动时忽视他人、需前瞻避让且预测不完美的问题，提出无需重训练冻结模型的闭环前瞻引导框架AnticipSteer。<br>
◆ 方法核心是用学习到的预测器为每个周围人预测多种未来轨迹，并基于这些未来计算时间对齐的全身碰撞风险来引导每步去噪。<br>
◆ 采用滚动时域规划器每秒重新观察、重新预测和重新规划，只使用每次预测中最可靠的部分，形成闭环反馈。<br>
◆ 提出留一重放协议，在Humans in Kitchens数据中移除一名真实行人并在其余真实人群中重新生成他，所有指标均以真实行人为基准校准。<br>
◆ 在277个真实任务上，身体接触帧从无引导生成器的10.85%降至0.81%，低于真实行人的1.94%，同时优于反应式人群导航基线且仍能到达目标。<br>
◆ 分析表明闭环将系统在3秒时可容忍的预测误差从约0.4米提升到1.10米，使不完美预测从有害变为有益。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38127">Propose, then Execute: A Fine-Tuned VLM Navigator with a Lattice Map Executor for Human-Aware VLN</a><p>论文面向人机共处场景下的视觉语言导航，提出将路线理解与运动规划解耦的两阶段方案：由微调VLM导航器提议短步动作，再由格点地图执行器完成安全避人规划。<br>
◆ 导航器基于Qwen3-VL-4B并以SimpleVLN初始化，负责解释路线指令并输出短距离移动提议。<br>
◆ 地图执行器利用机载RGB-D与智能体位姿，以lattice A*规划每步运动，同时考虑附近行人和学习得到的碰撞风险。<br>
◆ 训练采用拒绝采样微调（RFT）与GRPO，并将执行器置于训练回路中形成闭环优化。<br>
◆ 仅加入地图执行器即使SimpleVLN的局部得分从20.58提升至38.57，最终系统得分达45.05。<br>
◆ 团队在官方测试集Track 2中获第五名，并通过 organizers 的可复现性检查。</p></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2607.25219">SONG: A Scenario-Driven Benchmark for Visual Social Navigation</a><p>针对现有视觉导航基准无法充分衡量机器人在人群环境中礼让行人与尊重社交空间能力的问题，本文提出场景驱动的视觉社交导航基准SONG。<br>
◆ 构建203个室内场景与247个用3D高斯泼溅表示的人体化身，并建立含20种常见社交动作的动作库。<br>
◆ 利用以场景语义为条件的视觉语言模型生成行人活动序列，将资产组合成多样化社交场景。<br>
◆ 测试集共1029个回合，其中629个专门考察行人相遇、瓶颈通行和群体导航，另400个考察含背景行人的长路线人群导航。<br>
◆ 在五种策略上，使用有人和无人场景的专家示范联合微调，相比仅用无人示范微调，总体成功率绝对提升5.6%至25.4%。<br>
◆ 最强策略在孤立相遇场景成功率达64.6%，但人群导航仅12.5%；在三个物理站点的九类场景中，微调后真机成功率从11.1%升至75.6%。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28726">RAC-Nav: Benchmarking and Improving Social Robot Navigation in Dynamic Human Environments</a><p>论文针对社交机器人导航中到达率指标忽视避碰与规则遵守的问题，提出RAC-Nav框架，包含闭环基准RAC-NavBench与实时安全防护器RAC-Harness。<br>
◆ 基准覆盖32个室内外场景（170万平方米）、269条路线（15.8公里）和1614个PointGoal与VLN任务，分三档人群密度，评测25种专用策略、2个开源VLM、4个前沿LLM及人工遥操作。<br>
◆ 发现人群密度高时安全到达率骤降：中等人群中前沿LLM的PointGoal与VLN到达率分别为78.1%和61.7%，但无机器人主动接触的安全到达率仅21.1%和12.5%，低于人类VLN的28.1%。<br>
◆ 委托式控制虽可降低API成本至多62%，却普遍降低安全到达率；而10Hz预测性防护器无需调用LLM即可提升安全到达率。<br>
◆ 阻塞式执行下安全到达率从暂停推理的17.2%降至实时的6.3%，说明实时性至关重要。<br>
◆ RAC-Harness结合异步缓冲与该防护器且无需重训练，实时安全到达率提升5.2倍至32.8%（VLN 28.1%，与人类持平），暂停时提升2.7倍至46.9%，实时RAC-SR@80从4.7%升至25.0%，并已在四足与人形机器人上直接部署验证。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22486">PIVOT: Local Adaptation with Global Intent for Human-Aware Vision-Language Navigation</a><p>论文针对动态社会环境下的视觉语言导航中机器人需在响应人类交互的同时保持原始导航意图这一连接不足的问题，提出了意图保持框架PIVOT，围绕保留、预见、干预和重连四个环节组织。<br>
◆ 核心创新在于显式建立局部适应与持续任务执行之间的桥梁，而非单独优化多模态理解或人类感知导航。<br>
◆ 方法要点一是通过预见同一目标下不同执行路径的结果，指导局部干预决策。<br>
◆ 方法要点二是采用目标保持的重连机制，将局部适应后的状态与进行中的任务重新对齐，实现适应后继续导航。<br>
◆ 在HA-VLNCE基准上的大量实验表明，PIVOT在提升导航成功率与降低碰撞方面达到最先进性能。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.21739">STREAM-Nav: Two-Stage Route-Guided Generation of Whole-Body Motion for Humanoid Navigation in Dynamic Crowds</a><p>论文针对动态人群中的人形机器人导航中路径规划与全身运动脱节、长时域全身规划计算代价高的问题，提出STREAM-Nav两阶段条件流框架，用长时域路径引导短时域全身运动生成。<br>
◆ 方法上采用两阶段条件流：Coarse阶段提出路径及对应全身参考，Guided阶段以每条候选路径为条件生成新路径与运动参考，实现路径与全身运动的联合协调。<br>
◆ 训练上先用几何筛选的闭环轨迹训练生成器，再在物理仿真中通过强化学习精调，提升生成运动的可行性与鲁棒性。<br>
◆ 针对静态障碍场景设计Coarse阶段静态几何适配器CSA调整路径提议，并在选择器中计入障碍物间隙。<br>
◆ 仿真中在反应式行人场景下，STREAM-Nav在五个独立训练种子中完成120项人群导航任务中的118项，相比AGILE+ORCA将机器人-行人平均接触事件减少50.8%。<br>
◆ 在Unitree G1上仅用机载LiDAR完成动态人群（含与不含静态障碍）的真实部署验证。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17737">Alpaca: An Interactive Platform for Social Robot Navigation</a><p>论文针对社交机器人导航基准测试缺乏兼具功能能力与社会存在感的平台这一问题，提出开源全栈移动平台Alpaca，基于现成组件构建以支持实地基准测试。<br>
◆ 采用双阿克曼底盘，在0.36平方米紧凑占地内达到2.0 m/s速度，便于人群机动，1.5米铝制躯干保证可见性。<br>
◆ 配备屏幕、麦克风和扬声器实现社交交互，3D LiDAR与相机支持感知导航，模块化ROS 2栈整合跟踪、人体运动预测、控制与语言交互。<br>
◆ 通过两项实验验证平台潜力：一是在400平方米中庭评估先进人体运动预测模型，二是跨三个受限空间开展交互式引导。<br>
◆ 开源硬件设计、物料清单与软件栈，便于社区复现和扩展。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14572">Wait and Go: Emergent Social Navigation Learned from Unrendered Crowds</a><p>本文针对移动机器人在人群中安全导航的强化学习训练难题，提出在快速2D人群模拟器中微调预训练无地图点目标智能体，仅通过距离传感器和专用人群编码器感知行人，实现人感知导航行为。<br>
◆ 方法要点一：采用与3D场景同步的快速2D人群模拟器，行人仅通过智能体距离传感器和从头训练的人群编码器感知，无需渲染。<br>
◆ 方法要点二：人群行为（路径点链、停留、成群）由各场景导航网格程序化生成，而非逐环境手工制作，人感知行为完全从仿真RL训练中涌现。<br>
◆ 方法要点三：扩展输入模态并在动作空间中加入显式等待动作，在不降低基础导航能力的前提下扩展社交能力。<br>
◆ 主要结果：仿真中表现出强导航与人群合规行为；部署于差速驱动服务机器人并在三项现场研究中评估（含24人用户研究），导航性能与基线持平，同时涌现出在门口受阻时让行而非绕行、在盲区交叉口减速等关键社交导航行为。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12609">HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning</a><p>论文针对复杂不平地形下人体感知的人形机器人导航问题，提出一种分层深度强化学习框架HU2NUT，通过两阶段训练与四条学习流水线实现从仿真到实机的迁移。<br>
◆ 第一阶段训练低层运动教师策略，采用模仿式深度强化学习，利用特权地形信息和人类运动基元引导步态，再蒸馏出仅依赖本体感知的学生策略用于实际部署。<br>
◆ 并行训练高层导航策略，直接以序列化激光雷达扫描为输入，简化感知方式提升了导航性能与仿真到现实的迁移能力。<br>
◆ 第二阶段将学生策略状态引入导航策略，在不平整且有人群环境中基于全身人形模型联合训练，弥补简化模型忽略全身动力学与地形粗糙度的缺陷。<br>
◆ 大量基准测试验证了各策略的有效性，并在Unitree G1人形机器人上的硬件实验证实了仿真到现实的迁移能力。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.07016">EleNav: Sim-to-Real Social Navigation in Dynamic Elevator Scenes with a Code World Model</a><p>EleNav针对机器人在动态电梯场景中与行人 courteous 共乘的难题，提出用代码世界模型在仿真中学习社交导航并零样本迁移到真实机器人的方法。<br>
◆ 方法要点：代码世界模型自动生成涵盖行人、门和场景几何的交互仿真世界，支撑交互感知动作分块策略从相机与LiDAR联合推理。<br>
◆ 方法要点：部署时通过预测行人运动在执行前修正不安全动作，实现安全的优先权冲突解决。<br>
◆ 实验结果：480个仿真测试世界中成功率达94.6±1.0%，社会合规率94.7±0.8%，优于ACT、Diffusion Policy和Flow Matching。<br>
◆ 实验结果：480次真实轨迹回放中成功率91.7%，对比基线为77.1%–85.4%。<br>
◆ 实验结果：在真实电梯大厅的Unitree A2-W轮腿机器人上，60次试验成功56次，成功率93.3%。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2510.23509">Logic-Guided Socially-aware Robot Navigation World Model</a><p>论文针对现有基于大语言模型的导航模型场景描述松散、规划时缺乏逻辑一致性约束的问题，提出NaviWM——一种面向大语言模型的社交感知机器人导航世界模型插件框架。<br>
◆ 框架由两部分组成：捕获状态级信息与语义级线索的世界模型模块，以及引导大语言模型进行逻辑推理的演绎推理模块。<br>
◆ 将社会规范形式化为一阶逻辑谓词，使对场景信息的推理可解释、可验证。<br>
◆ 通过结构化世界模型表征与逻辑驱动的推理架构，增强大语言模型导航模型的避障能力。<br>
◆ 实验表明NaviWM提升了所评估大语言模型主干的成功率，并在GPT-5上降低了两种人群密度设置下的归一化社会规范违规。<br>
◆ 结果证明将结构化世界建模与逻辑推理融入基于大语言模型的社交感知导航具有显著优势。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06297">RoboLINE: Learning Interaction-Aware Navigation from Egocentric Human Videos</a><p>RoboLINE针对动态多人环境中机器人需同时安全导航并朝向活跃说话者的“交互感知导航”任务，提出首个从自我中心人类视频学习的多模态框架，以解决多人视听动态难以仿真、人类示范中导航转向与自发转头纠缠、人机物理与安全约束差异三大挑战。<br>
◆ 方法上以3D实体感知视觉与空间音频融合，预测朝向活跃说话者的注视并转化为带时序的Look控制信号，实现说话者朝向与导航路径的解耦。<br>
◆ 通过真实到仿真强化学习与动作重定向，将学习到的人类运动适配为安全的人形机器人动作。<br>
◆ 在未见与零样本场景中，取得无碰撞到达、路径效率与及时朝向活跃说话者的最优表现。<br>
◆ 单GPU上实现10 FPS感知流、低于100毫秒的注视预测，以及每2秒动作块0.45秒的推理速度。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03432">Prediction-Conditioned Reach-Avoid Control Barrier Value Functions</a><p>本文针对预测型规划器在预测时域外可能陷入必然碰撞、而经典可达性方法又过于保守的问题，提出预测条件化的避碰-可达框架，将预测轨迹下的避碰与预测窗口内脱离最坏情况不安全集相结合。<br>
◆ 构建预测条件化避碰-可达值函数，使其在最小干预安全滤波器中充当障碍函数，从而对预测行为保证无限时域安全。<br>
◆ 关键创新在于把预测轨迹条件嵌入值函数：机器人依据预测的智能体轨迹避碰，同时在预测窗口内主动驶出最坏情况不安全集，兼顾安全性与非保守性。<br>
◆ 为实时处理多个随机智能体，提出GPU并行化的粒子式机会约束滤波扩展，利用以预测动作序列为条件的学习型避碰-可达值函数。<br>
◆ 在最多10个行人的多智能体人群导航场景中评估，碰撞次数显著少于标准可达性基线和机会约束MPC基线。<br>
◆ 运行效率与表现最好的基线相当，验证了方法在安全性与效率之间的良好折中。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41562">RANGER: Learning Socially Aware Visual Navigation Skills via Guided Exploration and Refinement</a><p>针对人机交互场景下社交导航示范稀缺、强化后训练难以探索预训练分布外行为的问题，论文提出RANGER统一框架，通过富交互预训练与引导式强化后训练学习多样化社交导航技能。<br>
◆ 方法上先用多种导航专家和关节化行人采集富交互示范，微调出具备行人感知能力的视觉导航策略作为基础。<br>
◆ 提出Ranger-GRPO，在在线后训练中用可微的技能专属能量函数引导随机流采样，使探索偏向有潜力的交互行为。<br>
◆ 再用轨迹奖励计算组相对优势，将探索到的行为强化并蒸馏进策略。<br>
◆ 实验表明RANGER在动态导航基准上提升了导航有效性与交互安全性，优于基线。<br>
◆ 单一策略展现出多种社交导航技能，并可直接迁移到真实机器人的人机环境导航中。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2607.16619">SAGE: A Socially-Aware Generative Engine for Heterogeneous Multi-Agent Navigation</a><details><summary>摘要</summary>该论文提出SAGE，一种面向异构多智能体导航的社会感知生成引擎，旨在解决开放人机环境中不同动力学与角色参与者之间的安全合规导航难题。SAGE将机器人与周围实体表示为有向异构图，通过异构图变换器编码类型特定的非对称交互，并基于扩散生成模块联合建模实体未来轨迹与机器人规划。核心创新如下：<br>
◆ 构建异构图变换器HGT，显式建模不同类型智能体间的非对称交互关系，区分动力学、自主性与社会角色差异。<br>
◆ 采用基于扩散的生成模块，将多智能体轨迹预测与机器人规划统一在同一框架内联合推理。<br>
◆ 提出免训练的安全-社会能量引导机制，融合碰撞、运动学、任务进度与角色条件社会合规等可微分约束。<br>
◆ 引导机制支持显式调控安全-精度-任务权衡且无需重训，可扩展至最多20台机器人的团队规模。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38400">AnticipSteer: Closed-Loop Anticipatory Steering of Motion Diffusion in Real Crowds</a><details><summary>摘要</summary>论文针对预训练运动扩散模型在动态人群中生成全身运动时忽视他人、需前瞻避让且预测不完美的问题，提出无需重训练冻结模型的闭环前瞻引导框架AnticipSteer。<br>
◆ 方法核心是用学习到的预测器为每个周围人预测多种未来轨迹，并基于这些未来计算时间对齐的全身碰撞风险来引导每步去噪。<br>
◆ 采用滚动时域规划器每秒重新观察、重新预测和重新规划，只使用每次预测中最可靠的部分，形成闭环反馈。<br>
◆ 提出留一重放协议，在Humans in Kitchens数据中移除一名真实行人并在其余真实人群中重新生成他，所有指标均以真实行人为基准校准。<br>
◆ 在277个真实任务上，身体接触帧从无引导生成器的10.85%降至0.81%，低于真实行人的1.94%，同时优于反应式人群导航基线且仍能到达目标。<br>
◆ 分析表明闭环将系统在3秒时可容忍的预测误差从约0.4米提升到1.10米，使不完美预测从有害变为有益。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38127">Propose, then Execute: A Fine-Tuned VLM Navigator with a Lattice Map Executor for Human-Aware VLN</a><details><summary>摘要</summary>论文面向人机共处场景下的视觉语言导航，提出将路线理解与运动规划解耦的两阶段方案：由微调VLM导航器提议短步动作，再由格点地图执行器完成安全避人规划。<br>
◆ 导航器基于Qwen3-VL-4B并以SimpleVLN初始化，负责解释路线指令并输出短距离移动提议。<br>
◆ 地图执行器利用机载RGB-D与智能体位姿，以lattice A*规划每步运动，同时考虑附近行人和学习得到的碰撞风险。<br>
◆ 训练采用拒绝采样微调（RFT）与GRPO，并将执行器置于训练回路中形成闭环优化。<br>
◆ 仅加入地图执行器即使SimpleVLN的局部得分从20.58提升至38.57，最终系统得分达45.05。<br>
◆ 团队在官方测试集Track 2中获第五名，并通过 organizers 的可复现性检查。</details></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2607.25219">SONG: A Scenario-Driven Benchmark for Visual Social Navigation</a><details><summary>摘要</summary>针对现有视觉导航基准无法充分衡量机器人在人群环境中礼让行人与尊重社交空间能力的问题，本文提出场景驱动的视觉社交导航基准SONG。<br>
◆ 构建203个室内场景与247个用3D高斯泼溅表示的人体化身，并建立含20种常见社交动作的动作库。<br>
◆ 利用以场景语义为条件的视觉语言模型生成行人活动序列，将资产组合成多样化社交场景。<br>
◆ 测试集共1029个回合，其中629个专门考察行人相遇、瓶颈通行和群体导航，另400个考察含背景行人的长路线人群导航。<br>
◆ 在五种策略上，使用有人和无人场景的专家示范联合微调，相比仅用无人示范微调，总体成功率绝对提升5.6%至25.4%。<br>
◆ 最强策略在孤立相遇场景成功率达64.6%，但人群导航仅12.5%；在三个物理站点的九类场景中，微调后真机成功率从11.1%升至75.6%。</details></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28726">RAC-Nav: Benchmarking and Improving Social Robot Navigation in Dynamic Human Environments</a><details><summary>摘要</summary>论文针对社交机器人导航中到达率指标忽视避碰与规则遵守的问题，提出RAC-Nav框架，包含闭环基准RAC-NavBench与实时安全防护器RAC-Harness。<br>
◆ 基准覆盖32个室内外场景（170万平方米）、269条路线（15.8公里）和1614个PointGoal与VLN任务，分三档人群密度，评测25种专用策略、2个开源VLM、4个前沿LLM及人工遥操作。<br>
◆ 发现人群密度高时安全到达率骤降：中等人群中前沿LLM的PointGoal与VLN到达率分别为78.1%和61.7%，但无机器人主动接触的安全到达率仅21.1%和12.5%，低于人类VLN的28.1%。<br>
◆ 委托式控制虽可降低API成本至多62%，却普遍降低安全到达率；而10Hz预测性防护器无需调用LLM即可提升安全到达率。<br>
◆ 阻塞式执行下安全到达率从暂停推理的17.2%降至实时的6.3%，说明实时性至关重要。<br>
◆ RAC-Harness结合异步缓冲与该防护器且无需重训练，实时安全到达率提升5.2倍至32.8%（VLN 28.1%，与人类持平），暂停时提升2.7倍至46.9%，实时RAC-SR@80从4.7%升至25.0%，并已在四足与人形机器人上直接部署验证。</details></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22486">PIVOT: Local Adaptation with Global Intent for Human-Aware Vision-Language Navigation</a><details><summary>摘要</summary>论文针对动态社会环境下的视觉语言导航中机器人需在响应人类交互的同时保持原始导航意图这一连接不足的问题，提出了意图保持框架PIVOT，围绕保留、预见、干预和重连四个环节组织。<br>
◆ 核心创新在于显式建立局部适应与持续任务执行之间的桥梁，而非单独优化多模态理解或人类感知导航。<br>
◆ 方法要点一是通过预见同一目标下不同执行路径的结果，指导局部干预决策。<br>
◆ 方法要点二是采用目标保持的重连机制，将局部适应后的状态与进行中的任务重新对齐，实现适应后继续导航。<br>
◆ 在HA-VLNCE基准上的大量实验表明，PIVOT在提升导航成功率与降低碰撞方面达到最先进性能。</details></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.21739">STREAM-Nav: Two-Stage Route-Guided Generation of Whole-Body Motion for Humanoid Navigation in Dynamic Crowds</a><details><summary>摘要</summary>论文针对动态人群中的人形机器人导航中路径规划与全身运动脱节、长时域全身规划计算代价高的问题，提出STREAM-Nav两阶段条件流框架，用长时域路径引导短时域全身运动生成。<br>
◆ 方法上采用两阶段条件流：Coarse阶段提出路径及对应全身参考，Guided阶段以每条候选路径为条件生成新路径与运动参考，实现路径与全身运动的联合协调。<br>
◆ 训练上先用几何筛选的闭环轨迹训练生成器，再在物理仿真中通过强化学习精调，提升生成运动的可行性与鲁棒性。<br>
◆ 针对静态障碍场景设计Coarse阶段静态几何适配器CSA调整路径提议，并在选择器中计入障碍物间隙。<br>
◆ 仿真中在反应式行人场景下，STREAM-Nav在五个独立训练种子中完成120项人群导航任务中的118项，相比AGILE+ORCA将机器人-行人平均接触事件减少50.8%。<br>
◆ 在Unitree G1上仅用机载LiDAR完成动态人群（含与不含静态障碍）的真实部署验证。</details></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17737">Alpaca: An Interactive Platform for Social Robot Navigation</a><details><summary>摘要</summary>论文针对社交机器人导航基准测试缺乏兼具功能能力与社会存在感的平台这一问题，提出开源全栈移动平台Alpaca，基于现成组件构建以支持实地基准测试。<br>
◆ 采用双阿克曼底盘，在0.36平方米紧凑占地内达到2.0 m/s速度，便于人群机动，1.5米铝制躯干保证可见性。<br>
◆ 配备屏幕、麦克风和扬声器实现社交交互，3D LiDAR与相机支持感知导航，模块化ROS 2栈整合跟踪、人体运动预测、控制与语言交互。<br>
◆ 通过两项实验验证平台潜力：一是在400平方米中庭评估先进人体运动预测模型，二是跨三个受限空间开展交互式引导。<br>
◆ 开源硬件设计、物料清单与软件栈，便于社区复现和扩展。</details></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14572">Wait and Go: Emergent Social Navigation Learned from Unrendered Crowds</a><details><summary>摘要</summary>本文针对移动机器人在人群中安全导航的强化学习训练难题，提出在快速2D人群模拟器中微调预训练无地图点目标智能体，仅通过距离传感器和专用人群编码器感知行人，实现人感知导航行为。<br>
◆ 方法要点一：采用与3D场景同步的快速2D人群模拟器，行人仅通过智能体距离传感器和从头训练的人群编码器感知，无需渲染。<br>
◆ 方法要点二：人群行为（路径点链、停留、成群）由各场景导航网格程序化生成，而非逐环境手工制作，人感知行为完全从仿真RL训练中涌现。<br>
◆ 方法要点三：扩展输入模态并在动作空间中加入显式等待动作，在不降低基础导航能力的前提下扩展社交能力。<br>
◆ 主要结果：仿真中表现出强导航与人群合规行为；部署于差速驱动服务机器人并在三项现场研究中评估（含24人用户研究），导航性能与基线持平，同时涌现出在门口受阻时让行而非绕行、在盲区交叉口减速等关键社交导航行为。</details></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12609">HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning</a><details><summary>摘要</summary>论文针对复杂不平地形下人体感知的人形机器人导航问题，提出一种分层深度强化学习框架HU2NUT，通过两阶段训练与四条学习流水线实现从仿真到实机的迁移。<br>
◆ 第一阶段训练低层运动教师策略，采用模仿式深度强化学习，利用特权地形信息和人类运动基元引导步态，再蒸馏出仅依赖本体感知的学生策略用于实际部署。<br>
◆ 并行训练高层导航策略，直接以序列化激光雷达扫描为输入，简化感知方式提升了导航性能与仿真到现实的迁移能力。<br>
◆ 第二阶段将学生策略状态引入导航策略，在不平整且有人群环境中基于全身人形模型联合训练，弥补简化模型忽略全身动力学与地形粗糙度的缺陷。<br>
◆ 大量基准测试验证了各策略的有效性，并在Unitree G1人形机器人上的硬件实验证实了仿真到现实的迁移能力。</details></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.07016">EleNav: Sim-to-Real Social Navigation in Dynamic Elevator Scenes with a Code World Model</a><details><summary>摘要</summary>EleNav针对机器人在动态电梯场景中与行人 courteous 共乘的难题，提出用代码世界模型在仿真中学习社交导航并零样本迁移到真实机器人的方法。<br>
◆ 方法要点：代码世界模型自动生成涵盖行人、门和场景几何的交互仿真世界，支撑交互感知动作分块策略从相机与LiDAR联合推理。<br>
◆ 方法要点：部署时通过预测行人运动在执行前修正不安全动作，实现安全的优先权冲突解决。<br>
◆ 实验结果：480个仿真测试世界中成功率达94.6±1.0%，社会合规率94.7±0.8%，优于ACT、Diffusion Policy和Flow Matching。<br>
◆ 实验结果：480次真实轨迹回放中成功率91.7%，对比基线为77.1%–85.4%。<br>
◆ 实验结果：在真实电梯大厅的Unitree A2-W轮腿机器人上，60次试验成功56次，成功率93.3%。</details></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2510.23509">Logic-Guided Socially-aware Robot Navigation World Model</a><details><summary>摘要</summary>论文针对现有基于大语言模型的导航模型场景描述松散、规划时缺乏逻辑一致性约束的问题，提出NaviWM——一种面向大语言模型的社交感知机器人导航世界模型插件框架。<br>
◆ 框架由两部分组成：捕获状态级信息与语义级线索的世界模型模块，以及引导大语言模型进行逻辑推理的演绎推理模块。<br>
◆ 将社会规范形式化为一阶逻辑谓词，使对场景信息的推理可解释、可验证。<br>
◆ 通过结构化世界模型表征与逻辑驱动的推理架构，增强大语言模型导航模型的避障能力。<br>
◆ 实验表明NaviWM提升了所评估大语言模型主干的成功率，并在GPT-5上降低了两种人群密度设置下的归一化社会规范违规。<br>
◆ 结果证明将结构化世界建模与逻辑推理融入基于大语言模型的社交感知导航具有显著优势。</details></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06297">RoboLINE: Learning Interaction-Aware Navigation from Egocentric Human Videos</a><details><summary>摘要</summary>RoboLINE针对动态多人环境中机器人需同时安全导航并朝向活跃说话者的“交互感知导航”任务，提出首个从自我中心人类视频学习的多模态框架，以解决多人视听动态难以仿真、人类示范中导航转向与自发转头纠缠、人机物理与安全约束差异三大挑战。<br>
◆ 方法上以3D实体感知视觉与空间音频融合，预测朝向活跃说话者的注视并转化为带时序的Look控制信号，实现说话者朝向与导航路径的解耦。<br>
◆ 通过真实到仿真强化学习与动作重定向，将学习到的人类运动适配为安全的人形机器人动作。<br>
◆ 在未见与零样本场景中，取得无碰撞到达、路径效率与及时朝向活跃说话者的最优表现。<br>
◆ 单GPU上实现10 FPS感知流、低于100毫秒的注视预测，以及每2秒动作块0.45秒的推理速度。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03432">Prediction-Conditioned Reach-Avoid Control Barrier Value Functions</a><details><summary>摘要</summary>本文针对预测型规划器在预测时域外可能陷入必然碰撞、而经典可达性方法又过于保守的问题，提出预测条件化的避碰-可达框架，将预测轨迹下的避碰与预测窗口内脱离最坏情况不安全集相结合。<br>
◆ 构建预测条件化避碰-可达值函数，使其在最小干预安全滤波器中充当障碍函数，从而对预测行为保证无限时域安全。<br>
◆ 关键创新在于把预测轨迹条件嵌入值函数：机器人依据预测的智能体轨迹避碰，同时在预测窗口内主动驶出最坏情况不安全集，兼顾安全性与非保守性。<br>
◆ 为实时处理多个随机智能体，提出GPU并行化的粒子式机会约束滤波扩展，利用以预测动作序列为条件的学习型避碰-可达值函数。<br>
◆ 在最多10个行人的多智能体人群导航场景中评估，碰撞次数显著少于标准可达性基线和机会约束MPC基线。<br>
◆ 运行效率与表现最好的基线相当，验证了方法在安全性与效率之间的良好折中。</details></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41562">RANGER: Learning Socially Aware Visual Navigation Skills via Guided Exploration and Refinement</a><details><summary>摘要</summary>针对人机交互场景下社交导航示范稀缺、强化后训练难以探索预训练分布外行为的问题，论文提出RANGER统一框架，通过富交互预训练与引导式强化后训练学习多样化社交导航技能。<br>
◆ 方法上先用多种导航专家和关节化行人采集富交互示范，微调出具备行人感知能力的视觉导航策略作为基础。<br>
◆ 提出Ranger-GRPO，在在线后训练中用可微的技能专属能量函数引导随机流采样，使探索偏向有潜力的交互行为。<br>
◆ 再用轨迹奖励计算组相对优势，将探索到的行为强化并蒸馏进策略。<br>
◆ 实验表明RANGER在动态导航基准上提升了导航有效性与交互安全性，优于基线。<br>
◆ 单一策略展现出多种社交导航技能，并可直接迁移到真实机器人的人机环境导航中。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h1>定位基础</h1>

<h2 id="slam">SLAM</h2>

[查看全部 265 篇 →](./docs/topics/slam.md)

<details>
<summary><strong>展开本组摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="几何退化与可观测性">几何退化与可观测性</h2>

[查看全部 53 篇 →](./docs/topics/几何退化与可观测性.md)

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
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44702">GOOD-LO: Geometry-Guided On-Demand Doppler Fusion for Robust FMCW LiDAR Odometry</a><p>本文针对传统激光雷达里程计在几何退化与高动态场景中易漂移的问题，提出GOOD-LO方法，在扫描配准中按需融合FMCW多普勒信息。<br>
◆ 基于鸟瞰图中内点的空间覆盖度估计自车速度，抑制单一大运动物体带来的多普勒偏差。<br>
◆ 通过比较当前几何约束与离线标定的基线，为各轴设置逐轴多普勒权重，避免固定权重在约束变化时降低精度。<br>
◆ 仅在几何约束充分弱化的机体轴上，用估计的自车速度约束位姿优化中的平移。<br>
◆ 在公开数据集与自采数据集上的实验表明，该方法在动态干扰下自车速度估计更准确，在几何退化环境中里程计鲁棒性更强。</p></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2608.19522">LF-GICP: Parameter-Free Degeneracy-Aware LiDAR Odometry via a Voxel-Normal Localizability Field</a><p>本文针对激光雷达里程计在隧道、走廊等几何退化环境中沿不可观测轴无界漂移、现有退化处理需按环境调参的问题，提出一种无需调参的退化感知方法。<br>
◆ 指出现有体素化GICP中协方差正则化会人为掩盖平移退化，使GN Hessian无法反映真实可观测性。<br>
◆ 提出无正则化的体素法向可定位性场，并用两个统计量刻画退化：归一化比例f0检测方向各向异性，绝对单体素质量λ0区分信息缺失（隧道）与信息稀释（稠密开阔场景）。<br>
◆ 用时间中值门控融合两个统计量，触发Fisher信息对应加权，实现自适应退化处理。<br>
◆ 仅在两条短序列上按固定规则标定一次后冻结参数，在相同评测协议下取得最低KITTI相对平移误差0.865%，并在GEODE隧道、MulRan和HeLiPR均值上优于重跑的基线方法，且无需重新调参即可泛化到四种传感器类型。<br>
◆ 实证表明直线均匀隧道沿轴向对纯激光雷达配准仍本质不可观测。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><p>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.38817">Subterra: An Open-Source Validated Benchmark for GNSS-Denied Tunnel Navigation</a><p>本文提出Subterra，一个面向GNSS拒止隧道导航的开源、经真实数据验证的基准环境，核心贡献在于让基准难度继承真实隧道几何而非人工设计。<br>
◆ 基于GEODE真实LiDAR重建351米扫掠隧道，并发布为MuJoCo环境与Gymnasium兼容POMDP接口。<br>
◆ 集成带噪平面LiDAR、漂移里程计和Unitree B2四足机器人，形成可学习的退化观测导航任务。<br>
◆ 提供可复现的18类199项指标评测套件，重建全局保真度达97.1%，合成LiDAR表面对真实参考误差仅2.46厘米。<br>
◆ 用PPO端到端训练在五个随机种子上取得90.02%±0.01%平均滚动覆盖率，验证基准虽难但可学习。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06255">Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes</a><p>本文针对3DGS SLAM在弱纹理或几何结构退化场景中相机跟踪不可靠的问题，提出CR-GS SLAM联合跟踪器，通过鲁棒G-ICP残差、地图到帧光度项与匀速运动先验的Gauss-Newton优化估计位姿。<br>
◆ 创新性地指出Hessian仅反映约束强度而非可靠性，残差相关时易过度自信，改用图像分块上的聚类鲁棒三明治估计器校正各信息项，降低相关残差方向上的置信度。<br>
◆ 针对整帧共享误差可能逃逸分块统计的问题，引入配准估计与运动先验之间的新息检验加以处理，使各信息源按估计的方向可靠性贡献约束。<br>
◆ 在TUM RGB-D和OpenLORIS数据集上，结构稀疏与自相似环境中ATE RMSE低于多种先进方法。<br>
◆ 在OpenLORIS走廊场景取得最低误差，较GS-ICP SLAM降低最高69%，较Spectral GS-SLAM降低21%。<br>
◆ 校正后的信息使平均归一化估计误差平方（ANEES）降低约2.3倍，同时在笔记本GPU上以27 FPS运行。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03804">Inverse Density Weighting for Degeneracy-Robust Point Cloud Registration in Information Imbalance Scenarios</a><p>在结构化环境中，各向异性表面法向分布会使点面配准的信息矩阵病态，密集方向压过稀疏弱方向，本文据此提出逆密度加权IDW。IDW通过双向软投票估计水平法向密度，并以归一化逆密度权重重新平衡方向贡献，无需辅助传感器或额外几何约束，同时直接作用于点面信息度量，统一了最小二乘优化IDW-LIO-O与信息形式滤波IDW-LIO-F，并为后者设计子体素统计法向估计器以稳定方向密度估计。<br>
◆ 提出逆密度加权机制，用双向软投票和归一化逆密度权重缓解信息失衡导致的退化。<br>
◆ 在点面信息度量上统一优化式与滤波式两种配准实现。<br>
◆ 设计子体素统计法向估计器，提升滤波实现中方向密度估计的稳定性。<br>
16个公开及自采序列实验表明，在弱方向仍有稀疏非零支撑时，该方法改善水平信息条件与轨迹精度，并在平衡场景保持精度和实时性。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.40511">DALIO: Degeneracy-Aware, Efficient LiDAR-Inertial Odometry with Adaptive Multi-Resolution Mapping</a><p>DALIO提出一种退化感知且高效的多分辨率LiDAR-惯性里程计框架，旨在复杂环境中实现鲁棒定位并显著降低计算复杂度。<br>
◆ 引入退化感知批选择模块，根据实时环境约束评估动态调整扫描配准所用点数，体现“按需计算”思想。<br>
◆ 设计退化抑制方法，过滤弱约束方向测量影响，避免退化模式噪声污染状态更新并提升估计稳定性。<br>
◆ 提出MultiMap自适应多分辨率建图策略，在保留关键原始点数据的同时选择性细化地图分辨率，降低内存并兼顾大小尺度定位。在公开数据集、多种无人机平台和资源受限嵌入式系统上的实验表明，DALIO保持有竞争力精度，相较FAST-LIO2运行时间最多降低68%，并在多种硬件上保持实时性能。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26083">Reference-Twist-Based Velocity-Domain Spatiotemporal Calibration for mmWave Radar, Event Camera, and IMU</a><p>论文针对毫米波雷达、事件相机与IMU跨模态标定中目标、特征、点云或位姿关联难以建立的问题，提出参考twist条件下的速度域时空标定框架。该方法利用刚性套件共享运动，将雷达多普勒、事件法向流和惯性测量回归到同一可信参考体twist，联合估计相对旋转、杆臂、时间偏移及传感器偏置与尺度，无需人工靶标、运动恢复结构或跨模态点云配准。<br>
◆ 将参考体twist作为条件输入而非待标定传感器，建立参考条件化的速度域跨模态标定模型。<br>
◆ 对比联合估计与参考条件估计，推导条件可辨识性、CRLB级协方差和偏差界，并明确条件信息有效的工况。<br>
◆ 利用室内和森林轴分离运动数据系统评估初始化、时间对齐、运动退化、参考输入敏感性和残差一致性。<br>
由于参考不增加物理可观性，估计仍受参考精度、同步、运动激励和投影多样性约束。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26550">Learning Wheel Motion Uncertainty for Degeneracy-Aware LiDAR-Inertial Odometry on Quadrupedal Wheel-Legged Robots</a> · <a href="https://weihairuo.github.io/wheel-motion-uncertainty/">代码</a><p>本文针对轮腿四足机器人在LiDAR几何约束退化时轮式运动学预测因打滑和失触而不可靠的问题，提出紧耦合LiDAR-惯性-运动学里程计框架，通过学习车轮运动不确定性实现退化感知的状态估计。<br>
◆ 方法上保留解析滚动预测，并利用本体感知历史学习逐轮、方向相关的过程协方差，使不确定性能够调节滚动预测的影响。<br>
◆ 估计器维护移动轮心状态，通过学习的不确定性经正运动学修正来约束滚动预测的权重。<br>
◆ 引入退化感知投影（DAP），在几何弱约束方向上抑制LiDAR约束，与不确定性学习机制互补。<br>
◆ 协方差网络（CovNet）通过可微分滤波器训练，使用仿真速度监督，并零微调部署到真实机器人。<br>
◆ 在室内数据集退化率最高的六个房间序列上，平均每序列位置RMSE较FAST-LIO2降低66.2%，较固定协方差变体降低31.0%；严重退化走廊中端点误差0.198 m，FAST-LIO2为7.531 m。</p></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2606.25699">SA-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Subspace-Aware Degeneracy Handling</a><p>◆提出SA-LIVO，面向LiDAR退化与视觉失效并存的LIVO场景，将方向选择性融合引入紧耦合LiDAR-惯性-视觉里程计。<br>
◆核心创新SAIF对联合LiDAR-视觉信息矩阵做特征分解，并在每个特征方向上用线性钳位软门控，削弱退化方向、完整保留可观方向。<br>
◆系统让视觉信息主要补偿LiDAR欠约束子空间，避免在LiDAR已充分约束方向重复注入信息或在退化时全状态分散补偿。<br>
◆LiDAR与视觉残差在共享线性化点的InEKF中联合优化，且视觉光度雅可比可预组装并跨迭代复用，显著降低计算开销。<br>
◆在29个序列和并发退化场景中，SA-LIVO达到强基线级精度并在对手发散时保持有界漂移，同时CPU实时运行且峰值内存降低3.6–6.3倍。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2604.02706">ALIVE-LIO: Degeneracy-Aware Learning of Inertial Velocity for Enhancing ESKF-Based LiDAR-Inertial Odometry</a> · <a href="https://github.com/cocel-postech/alive-lio">代码</a><p>针对窄视场LiDAR在长走廊、单墙等退化环境中LIO性能下降的问题，提出ALIVE-LIO框架，将深度神经网络预测的机体速度策略性融入经典ESKF以补偿LiDAR可观测性损失。<br>
◆ 核心思路是将神经网络预测的机体坐标系速度选择性融合进ESKF，仅在检测到退化时启用该预测。<br>
◆ 该设计为退化方向提供有效状态更新，同时保留ESKF的概率结构与一致性，兼具学习式运动估计的优势。<br>
◆ 在公开退化数据集及自采数据上评估，ALIVE-LIO显著降低退化环境下的位姿漂移。<br>
◆ 在32个序列中的22个取得排名第一的结果，并开源了代码。</p></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2606.21258">Spectral GS-SLAM: Observability-Aware, Degeneracy-Robust Tracking for Real-Time 3D Gaussian Splatting SLAM</a><p>◆提出Spectral GS-SLAM，将ICP跟踪与互补的特征约束结合，面向实时3D Gaussian Splatting SLAM中的退化与弱纹理场景。<br>
◆通过可观测性/谱分析识别ICP优化中的欠约束方向，并自适应补偿信息，缓解几何退化导致的病态和数值不稳定。<br>
◆补偿机制不干扰用于建图的共享高斯表示，在增强跟踪鲁棒性的同时保持3DGS实时建图框架的简洁性。<br>
◆引入高斯感知的平面性加权，利用3D高斯协方差刻画局部几何结构，指导几何与特征信息融合。<br>
◆在TUM RGB-D挑战序列上实现40.14 FPS，并在结构缺失和特征缺失环境中保持稳定跟踪。<br>
◆总体上，该方法在退化场景中保持轨迹完整性，同时在常规场景下维持有竞争力的精度与实时性。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12411">GLIO2: A GPU-Parallelized Tightly-Coupled LiDAR-Inertial-GNSS System for Robust and Real-Time Global Localization and Mapping</a><p>本文针对现有激光雷达-惯性-GNSS融合方法因增量地图漂移导致发散不可恢复、以及配准偏差被当作单一过度自信位姿约束而无法重加权的问题，提出紧耦合系统GLIO2，通过GPU并行前端在单一滑动窗口因子图中联合优化扫描到多扫描激光雷达、IMU预积分和原始GNSS测量。<br>
◆ 前端采用GPU并行架构，将激光雷达、IMU与原始GNSS观测在同一因子图内紧耦合优化，并可在边缘硬件上实时运行。<br>
◆ 配套离线后端复用相同缓存因子进行批量全局轨迹优化，30分钟4.51公里UrbanNav Whampoa序列约24秒完成。<br>
◆ 在UrbanNav、MARS-LVIG、M3DGR三个公开基准及自采无人机与车辆数据上，整体精度优于所评估系统。<br>
◆ 在5.66公里、最高96 km/h且所有基线均因激光雷达退化发散的桥梁场景中，仍保持1.6米水平精度。<br>
◆ 在NVIDIA Jetson Orin NX上完整流程约25 Hz运行，每扫描39.60毫秒，并承诺开源代码与数据集。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36753">Degeneracy-Orthogonal Geometric Constraints for LiDAR SLAM</a><p>本文针对长隧道、管道等轴向均匀走廊中LiDAR SLAM沿特征薄弱行进方向的纵向漂移与结构退化问题，提出退化的正交几何约束方案。该方案不再仅依赖局部扫描匹配，而是利用横截面地标如管接头、结构环沿退化轴提供度量约束。<br>
◆ 提出结构对齐的横截面地标描述子DeCOD，通过相对于估计边界轮廓的带符号法向偏差参数化细微表面差异。<br>
◆ 在匹配中显式解决航向歧义，并通过畸变估计解耦一阶轮廓误差，提升近似相同剖面地标的区分与检索鲁棒性。<br>
◆ 将匹配地标构建为几何因子，在位姿图优化中约束横截面位置和走廊轴对齐，从而修正纵向漂移且不约束绕公共轴旋转。<br>
◆ 在公开基准和现场实验中，DeCOD优于标准3D描述子，并可跨不同里程计前端稳定轨迹、可靠抑制几何退化下的纵向漂移。</p></td></tr>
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
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.44702">GOOD-LO: Geometry-Guided On-Demand Doppler Fusion for Robust FMCW LiDAR Odometry</a><details><summary>摘要</summary>本文针对传统激光雷达里程计在几何退化与高动态场景中易漂移的问题，提出GOOD-LO方法，在扫描配准中按需融合FMCW多普勒信息。<br>
◆ 基于鸟瞰图中内点的空间覆盖度估计自车速度，抑制单一大运动物体带来的多普勒偏差。<br>
◆ 通过比较当前几何约束与离线标定的基线，为各轴设置逐轴多普勒权重，避免固定权重在约束变化时降低精度。<br>
◆ 仅在几何约束充分弱化的机体轴上，用估计的自车速度约束位姿优化中的平移。<br>
◆ 在公开数据集与自采数据集上的实验表明，该方法在动态干扰下自车速度估计更准确，在几何退化环境中里程计鲁棒性更强。</details></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2608.19522">LF-GICP: Parameter-Free Degeneracy-Aware LiDAR Odometry via a Voxel-Normal Localizability Field</a><details><summary>摘要</summary>本文针对激光雷达里程计在隧道、走廊等几何退化环境中沿不可观测轴无界漂移、现有退化处理需按环境调参的问题，提出一种无需调参的退化感知方法。<br>
◆ 指出现有体素化GICP中协方差正则化会人为掩盖平移退化，使GN Hessian无法反映真实可观测性。<br>
◆ 提出无正则化的体素法向可定位性场，并用两个统计量刻画退化：归一化比例f0检测方向各向异性，绝对单体素质量λ0区分信息缺失（隧道）与信息稀释（稠密开阔场景）。<br>
◆ 用时间中值门控融合两个统计量，触发Fisher信息对应加权，实现自适应退化处理。<br>
◆ 仅在两条短序列上按固定规则标定一次后冻结参数，在相同评测协议下取得最低KITTI相对平移误差0.865%，并在GEODE隧道、MulRan和HeLiPR均值上优于重跑的基线方法，且无需重新调参即可泛化到四种传感器类型。<br>
◆ 实证表明直线均匀隧道沿轴向对纯激光雷达配准仍本质不可观测。</details></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.26110">AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels</a> · <a href="https://github.com/yandanshu/AA-LIO.git">代码</a><details><summary>摘要</summary>论文针对GNSS拒止道路隧道中LiDAR惯性里程计面临的高速、几何退化与动态交通导致漂移和高度发散问题，提出轴感知的AA-LIO系统。<br>
◆ 构建基于bump-image增强体素地图及强度扩展的框架，并设计轻量级在线隧道检测器，进入隧道后激活轴感知分支。<br>
◆ 利用轨迹导出的斜率平面从单帧扫描估计局部圆弧隧道轴，将扫描投影到隧道横截面以在单帧内滤除动态交通。<br>
◆ 将静态点云的几何残差按局部轴分为轴向与非轴向子集，在总权重守恒下归一化，增强稀疏静态轴向约束。<br>
◆ 在紧耦合因子图中引入4自由度保重力投影，防止退化LiDAR观测扰动横滚和俯仰，抑制长距离高度漂移。<br>
◆ 在GEODE和HK-MEMS共17条真实隧道序列上与9种先进方法对比均取得最高精度，GEODE三维APE RMSE为20.27-70.70米，HK-MEMS平均二维APE RMSE为24.28米、高度RMSE为4.35-21.98米。<br>
◆ 消融与跨隧道实验验证各模块有效性与泛化性，纯CPU实时运行，每帧耗时9.25毫秒（GEODE）和17.62毫秒（HK-MEMS），代码已开源。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2611.38817">Subterra: An Open-Source Validated Benchmark for GNSS-Denied Tunnel Navigation</a><details><summary>摘要</summary>本文提出Subterra，一个面向GNSS拒止隧道导航的开源、经真实数据验证的基准环境，核心贡献在于让基准难度继承真实隧道几何而非人工设计。<br>
◆ 基于GEODE真实LiDAR重建351米扫掠隧道，并发布为MuJoCo环境与Gymnasium兼容POMDP接口。<br>
◆ 集成带噪平面LiDAR、漂移里程计和Unitree B2四足机器人，形成可学习的退化观测导航任务。<br>
◆ 提供可复现的18类199项指标评测套件，重建全局保真度达97.1%，合成LiDAR表面对真实参考误差仅2.46厘米。<br>
◆ 用PPO端到端训练在五个随机种子上取得90.02%±0.01%平均滚动覆盖率，验证基准虽难但可学习。</details></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06255">Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes</a><details><summary>摘要</summary>本文针对3DGS SLAM在弱纹理或几何结构退化场景中相机跟踪不可靠的问题，提出CR-GS SLAM联合跟踪器，通过鲁棒G-ICP残差、地图到帧光度项与匀速运动先验的Gauss-Newton优化估计位姿。<br>
◆ 创新性地指出Hessian仅反映约束强度而非可靠性，残差相关时易过度自信，改用图像分块上的聚类鲁棒三明治估计器校正各信息项，降低相关残差方向上的置信度。<br>
◆ 针对整帧共享误差可能逃逸分块统计的问题，引入配准估计与运动先验之间的新息检验加以处理，使各信息源按估计的方向可靠性贡献约束。<br>
◆ 在TUM RGB-D和OpenLORIS数据集上，结构稀疏与自相似环境中ATE RMSE低于多种先进方法。<br>
◆ 在OpenLORIS走廊场景取得最低误差，较GS-ICP SLAM降低最高69%，较Spectral GS-SLAM降低21%。<br>
◆ 校正后的信息使平均归一化估计误差平方（ANEES）降低约2.3倍，同时在笔记本GPU上以27 FPS运行。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03804">Inverse Density Weighting for Degeneracy-Robust Point Cloud Registration in Information Imbalance Scenarios</a><details><summary>摘要</summary>在结构化环境中，各向异性表面法向分布会使点面配准的信息矩阵病态，密集方向压过稀疏弱方向，本文据此提出逆密度加权IDW。IDW通过双向软投票估计水平法向密度，并以归一化逆密度权重重新平衡方向贡献，无需辅助传感器或额外几何约束，同时直接作用于点面信息度量，统一了最小二乘优化IDW-LIO-O与信息形式滤波IDW-LIO-F，并为后者设计子体素统计法向估计器以稳定方向密度估计。<br>
◆ 提出逆密度加权机制，用双向软投票和归一化逆密度权重缓解信息失衡导致的退化。<br>
◆ 在点面信息度量上统一优化式与滤波式两种配准实现。<br>
◆ 设计子体素统计法向估计器，提升滤波实现中方向密度估计的稳定性。<br>
16个公开及自采序列实验表明，在弱方向仍有稀疏非零支撑时，该方法改善水平信息条件与轨迹精度，并在平衡场景保持精度和实时性。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.40511">DALIO: Degeneracy-Aware, Efficient LiDAR-Inertial Odometry with Adaptive Multi-Resolution Mapping</a><details><summary>摘要</summary>DALIO提出一种退化感知且高效的多分辨率LiDAR-惯性里程计框架，旨在复杂环境中实现鲁棒定位并显著降低计算复杂度。<br>
◆ 引入退化感知批选择模块，根据实时环境约束评估动态调整扫描配准所用点数，体现“按需计算”思想。<br>
◆ 设计退化抑制方法，过滤弱约束方向测量影响，避免退化模式噪声污染状态更新并提升估计稳定性。<br>
◆ 提出MultiMap自适应多分辨率建图策略，在保留关键原始点数据的同时选择性细化地图分辨率，降低内存并兼顾大小尺度定位。在公开数据集、多种无人机平台和资源受限嵌入式系统上的实验表明，DALIO保持有竞争力精度，相较FAST-LIO2运行时间最多降低68%，并在多种硬件上保持实时性能。</details></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26083">Reference-Twist-Based Velocity-Domain Spatiotemporal Calibration for mmWave Radar, Event Camera, and IMU</a><details><summary>摘要</summary>论文针对毫米波雷达、事件相机与IMU跨模态标定中目标、特征、点云或位姿关联难以建立的问题，提出参考twist条件下的速度域时空标定框架。该方法利用刚性套件共享运动，将雷达多普勒、事件法向流和惯性测量回归到同一可信参考体twist，联合估计相对旋转、杆臂、时间偏移及传感器偏置与尺度，无需人工靶标、运动恢复结构或跨模态点云配准。<br>
◆ 将参考体twist作为条件输入而非待标定传感器，建立参考条件化的速度域跨模态标定模型。<br>
◆ 对比联合估计与参考条件估计，推导条件可辨识性、CRLB级协方差和偏差界，并明确条件信息有效的工况。<br>
◆ 利用室内和森林轴分离运动数据系统评估初始化、时间对齐、运动退化、参考输入敏感性和残差一致性。<br>
由于参考不增加物理可观性，估计仍受参考精度、同步、运动激励和投影多样性约束。</details></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26550">Learning Wheel Motion Uncertainty for Degeneracy-Aware LiDAR-Inertial Odometry on Quadrupedal Wheel-Legged Robots</a> · <a href="https://weihairuo.github.io/wheel-motion-uncertainty/">代码</a><details><summary>摘要</summary>本文针对轮腿四足机器人在LiDAR几何约束退化时轮式运动学预测因打滑和失触而不可靠的问题，提出紧耦合LiDAR-惯性-运动学里程计框架，通过学习车轮运动不确定性实现退化感知的状态估计。<br>
◆ 方法上保留解析滚动预测，并利用本体感知历史学习逐轮、方向相关的过程协方差，使不确定性能够调节滚动预测的影响。<br>
◆ 估计器维护移动轮心状态，通过学习的不确定性经正运动学修正来约束滚动预测的权重。<br>
◆ 引入退化感知投影（DAP），在几何弱约束方向上抑制LiDAR约束，与不确定性学习机制互补。<br>
◆ 协方差网络（CovNet）通过可微分滤波器训练，使用仿真速度监督，并零微调部署到真实机器人。<br>
◆ 在室内数据集退化率最高的六个房间序列上，平均每序列位置RMSE较FAST-LIO2降低66.2%，较固定协方差变体降低31.0%；严重退化走廊中端点误差0.198 m，FAST-LIO2为7.531 m。</details></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2606.25699">SA-LIVO: Efficient LiDAR-Inertial-Visual Odometry with Subspace-Aware Degeneracy Handling</a><details><summary>摘要</summary>◆提出SA-LIVO，面向LiDAR退化与视觉失效并存的LIVO场景，将方向选择性融合引入紧耦合LiDAR-惯性-视觉里程计。<br>
◆核心创新SAIF对联合LiDAR-视觉信息矩阵做特征分解，并在每个特征方向上用线性钳位软门控，削弱退化方向、完整保留可观方向。<br>
◆系统让视觉信息主要补偿LiDAR欠约束子空间，避免在LiDAR已充分约束方向重复注入信息或在退化时全状态分散补偿。<br>
◆LiDAR与视觉残差在共享线性化点的InEKF中联合优化，且视觉光度雅可比可预组装并跨迭代复用，显著降低计算开销。<br>
◆在29个序列和并发退化场景中，SA-LIVO达到强基线级精度并在对手发散时保持有界漂移，同时CPU实时运行且峰值内存降低3.6–6.3倍。</details></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2604.02706">ALIVE-LIO: Degeneracy-Aware Learning of Inertial Velocity for Enhancing ESKF-Based LiDAR-Inertial Odometry</a> · <a href="https://github.com/cocel-postech/alive-lio">代码</a><details><summary>摘要</summary>针对窄视场LiDAR在长走廊、单墙等退化环境中LIO性能下降的问题，提出ALIVE-LIO框架，将深度神经网络预测的机体速度策略性融入经典ESKF以补偿LiDAR可观测性损失。<br>
◆ 核心思路是将神经网络预测的机体坐标系速度选择性融合进ESKF，仅在检测到退化时启用该预测。<br>
◆ 该设计为退化方向提供有效状态更新，同时保留ESKF的概率结构与一致性，兼具学习式运动估计的优势。<br>
◆ 在公开退化数据集及自采数据上评估，ALIVE-LIO显著降低退化环境下的位姿漂移。<br>
◆ 在32个序列中的22个取得排名第一的结果，并开源了代码。</details></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2606.21258">Spectral GS-SLAM: Observability-Aware, Degeneracy-Robust Tracking for Real-Time 3D Gaussian Splatting SLAM</a><details><summary>摘要</summary>◆提出Spectral GS-SLAM，将ICP跟踪与互补的特征约束结合，面向实时3D Gaussian Splatting SLAM中的退化与弱纹理场景。<br>
◆通过可观测性/谱分析识别ICP优化中的欠约束方向，并自适应补偿信息，缓解几何退化导致的病态和数值不稳定。<br>
◆补偿机制不干扰用于建图的共享高斯表示，在增强跟踪鲁棒性的同时保持3DGS实时建图框架的简洁性。<br>
◆引入高斯感知的平面性加权，利用3D高斯协方差刻画局部几何结构，指导几何与特征信息融合。<br>
◆在TUM RGB-D挑战序列上实现40.14 FPS，并在结构缺失和特征缺失环境中保持稳定跟踪。<br>
◆总体上，该方法在退化场景中保持轨迹完整性，同时在常规场景下维持有竞争力的精度与实时性。</details></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12411">GLIO2: A GPU-Parallelized Tightly-Coupled LiDAR-Inertial-GNSS System for Robust and Real-Time Global Localization and Mapping</a><details><summary>摘要</summary>本文针对现有激光雷达-惯性-GNSS融合方法因增量地图漂移导致发散不可恢复、以及配准偏差被当作单一过度自信位姿约束而无法重加权的问题，提出紧耦合系统GLIO2，通过GPU并行前端在单一滑动窗口因子图中联合优化扫描到多扫描激光雷达、IMU预积分和原始GNSS测量。<br>
◆ 前端采用GPU并行架构，将激光雷达、IMU与原始GNSS观测在同一因子图内紧耦合优化，并可在边缘硬件上实时运行。<br>
◆ 配套离线后端复用相同缓存因子进行批量全局轨迹优化，30分钟4.51公里UrbanNav Whampoa序列约24秒完成。<br>
◆ 在UrbanNav、MARS-LVIG、M3DGR三个公开基准及自采无人机与车辆数据上，整体精度优于所评估系统。<br>
◆ 在5.66公里、最高96 km/h且所有基线均因激光雷达退化发散的桥梁场景中，仍保持1.6米水平精度。<br>
◆ 在NVIDIA Jetson Orin NX上完整流程约25 Hz运行，每扫描39.60毫秒，并承诺开源代码与数据集。</details></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36753">Degeneracy-Orthogonal Geometric Constraints for LiDAR SLAM</a><details><summary>摘要</summary>本文针对长隧道、管道等轴向均匀走廊中LiDAR SLAM沿特征薄弱行进方向的纵向漂移与结构退化问题，提出退化的正交几何约束方案。该方案不再仅依赖局部扫描匹配，而是利用横截面地标如管接头、结构环沿退化轴提供度量约束。<br>
◆ 提出结构对齐的横截面地标描述子DeCOD，通过相对于估计边界轮廓的带符号法向偏差参数化细微表面差异。<br>
◆ 在匹配中显式解决航向歧义，并通过畸变估计解耦一阶轮廓误差，提升近似相同剖面地标的区分与检索鲁棒性。<br>
◆ 将匹配地标构建为几何因子，在位姿图优化中约束横截面位置和走廊轴对齐，从而修正纵向漂移且不约束绕公共轴旋转。<br>
◆ 在公开基准和现场实验中，DeCOD优于标准3D描述子，并可跨不同里程计前端稳定轨迹、可靠抑制几何退化下的纵向漂移。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="滤波一致性与过度自信">滤波一致性与过度自信</h2>

[查看全部 17 篇 →](./docs/topics/滤波一致性与过度自信.md)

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
<tr><td>2025.12.02</td><td><a href="https://arxiv.org/pdf/2503.02050">DYNEMO-SLAM: Dynamic Entity and Motion-Aware 3D Scene Graph SLAM</a><p>本论文针对动态环境中传统SLAM将运动实体视为离群点而丢弃信息、导致在静态特征稀缺场景下性能退化的问题，提出了一种融合动态实体建模与位姿估计的三维场景图SLAM框架。<br>
◆ 创新性地将动态实体的位姿估计纳入SLAM后端统一图优化，联合优化机器人轨迹、动态实体位姿与环境结构。<br>
◆ 引入语义运动先验和动态实体感知约束，使系统能够将动态实体作为持久地标加以利用而非简单剔除。<br>
◆ 设计动态关键帧选择策略与语义回环预过滤机制，持续适应场景变化并过滤不一致观测，提升高度动态环境下的鲁棒性。<br>
◆ 仿真与真实实验表明，相比基线方法ATE降低49.97%，在保持实时性能的同时实现了更鲁棒的定位与更丰富的场景表示。</p></td></tr>
<tr><td>2025.11.26</td><td><a href="https://arxiv.org/pdf/2511.21189">Dual Preintegration for Relative State Estimation</a><p>论文针对双移动智能体六自由度相对状态估计中参考平台非线性旋转导致线性化误差累积、估计漂移与不一致的问题，提出融合两个平台IMU预积分的双预积分方法作为运动学约束。<br>
◆ 创新性地将两个平台的IMU预积分联合构建为连续相对状态的运动学观测，支持高效重线性化以抑制线性化误差。<br>
◆ 对系统状态进行了可观测性分析，并解析推导了相应的零空间。<br>
◆ 通过仿真模拟参考平台多次非线性旋转，与现有SOTA算法对比验证了所提方法的精度优势。<br>
◆ 在VR控制器跟踪的实地实验中，从偏置可观测性、非线性旋转和背景纹理等角度与SOTA算法比较。<br>
◆ 结果表明所提方法在精度和鲁棒性上均优于现有SOTA算法。</p></td></tr>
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
<tr><td>2025.12.02</td><td><a href="https://arxiv.org/pdf/2503.02050">DYNEMO-SLAM: Dynamic Entity and Motion-Aware 3D Scene Graph SLAM</a><details><summary>摘要</summary>本论文针对动态环境中传统SLAM将运动实体视为离群点而丢弃信息、导致在静态特征稀缺场景下性能退化的问题，提出了一种融合动态实体建模与位姿估计的三维场景图SLAM框架。<br>
◆ 创新性地将动态实体的位姿估计纳入SLAM后端统一图优化，联合优化机器人轨迹、动态实体位姿与环境结构。<br>
◆ 引入语义运动先验和动态实体感知约束，使系统能够将动态实体作为持久地标加以利用而非简单剔除。<br>
◆ 设计动态关键帧选择策略与语义回环预过滤机制，持续适应场景变化并过滤不一致观测，提升高度动态环境下的鲁棒性。<br>
◆ 仿真与真实实验表明，相比基线方法ATE降低49.97%，在保持实时性能的同时实现了更鲁棒的定位与更丰富的场景表示。</details></td></tr>
<tr><td>2025.11.26</td><td><a href="https://arxiv.org/pdf/2511.21189">Dual Preintegration for Relative State Estimation</a><details><summary>摘要</summary>论文针对双移动智能体六自由度相对状态估计中参考平台非线性旋转导致线性化误差累积、估计漂移与不一致的问题，提出融合两个平台IMU预积分的双预积分方法作为运动学约束。<br>
◆ 创新性地将两个平台的IMU预积分联合构建为连续相对状态的运动学观测，支持高效重线性化以抑制线性化误差。<br>
◆ 对系统状态进行了可观测性分析，并解析推导了相应的零空间。<br>
◆ 通过仿真模拟参考平台多次非线性旋转，与现有SOTA算法对比验证了所提方法的精度优势。<br>
◆ 在VR控制器跟踪的实地实验中，从偏置可观测性、非线性旋转和背景纹理等角度与SOTA算法比较。<br>
◆ 结果表明所提方法在精度和鲁棒性上均优于现有SOTA算法。</details></td></tr>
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

## 归档

[浏览全部分组及历史论文](./docs/archive.md)


<h2>GitHub 实验室仓库监控</h2>

<details><summary>HKU-MARS (港大火星实验室) · 43 个项目</summary>

<div class="table-container">
<table>
<thead><tr><th>项目</th><th>Stars</th><th>简介</th></tr></thead>
<tbody>
<tr><td><a href='https://github.com/hku-mars/FAST_LIO'>FAST_LIO</a></td><td>5536</td><td>A computationally efficient and robust LiDAR-inert</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO2'>FAST-LIVO2</a></td><td>5018</td><td>FAST-LIVO2: Fast, Direct LiDAR-Inertial-Visual Odo</td></tr>
<tr><td><a href='https://github.com/hku-mars/r3live'>r3live</a></td><td>2502</td><td>A Robust, Real-time, RGB-colored, LiDAR-Inertial-V</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO'>FAST-LIVO</a></td><td>1667</td><td>A Fast and Tightly-coupled Sparse-Direct LiDAR-Ine</td></tr>
<tr><td><a href='https://github.com/hku-mars/loam_livox'>loam_livox</a></td><td>1635</td><td>A robust LiDAR Odometry and Mapping (LOAM) package</td></tr>
<tr><td><a href='https://github.com/hku-mars/LiDAR_IMU_Init'>LiDAR_IMU_Init</a></td><td>1571</td><td>[IROS2022] Robust Real-time LiDAR-inertial Initial</td></tr>
<tr><td><a href='https://github.com/hku-mars/Point-LIO'>Point-LIO</a></td><td>1415</td><td>Point-LIO</td></tr>
<tr><td><a href='https://github.com/hku-mars/livox_camera_calib'>livox_camera_calib</a></td><td>1331</td><td>This repository is used for automatic calibration </td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-Calib'>FAST-Calib</a></td><td>1178</td><td>A Handy Extrinsic Calibration Tool for LiDAR-camer</td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER'>SUPER</a></td><td>1155</td><td>SUPER</td></tr>
<tr><td><a href='https://github.com/hku-mars/BALM'>BALM</a></td><td>966</td><td>An efficient and consistent bundle adjustment for </td></tr>
<tr><td><a href='https://github.com/hku-mars/ikd-Tree'>ikd-Tree</a></td><td>822</td><td>This repository provides implementation of an incr</td></tr>
<tr><td><a href='https://github.com/hku-mars/r2live'>r2live</a></td><td>788</td><td>R2LIVE: A Robust, Real-time, LiDAR-Inertial-Visual</td></tr>
<tr><td><a href='https://github.com/hku-mars/STD'>STD</a></td><td>756</td><td>A 3D point cloud descriptor for place recognition</td></tr>
<tr><td><a href='https://github.com/hku-mars/ImMesh'>ImMesh</a></td><td>754</td><td>ImMesh: An Immediate LiDAR Localization and Meshin</td></tr>
<tr><td><a href='https://github.com/hku-mars/VoxelMap'>VoxelMap</a></td><td>743</td><td>一种高效的概率自适应体素映射方法，用于激光雷达里程计，提升定位精度和效率。</td></tr>
<tr><td><a href='https://github.com/hku-mars/Voxel-SLAM'>Voxel-SLAM</a></td><td>719</td><td>Voxel-SLAM</td></tr>
<tr><td><a href='https://github.com/hku-mars/M-detector'>M-detector</a></td><td>693</td><td>M-detector</td></tr>
<tr><td><a href='https://github.com/hku-mars/ROG-Map'>ROG-Map</a></td><td>649</td><td>ROG-Map</td></tr>
<tr><td><a href='https://github.com/hku-mars/mlcc'>mlcc</a></td><td>647</td><td>Fast and Accurate Extrinsic Calibration for Multip</td></tr>
<tr><td><a href='https://github.com/hku-mars/HBA'>HBA</a></td><td>633</td><td>[RAL 2023] A globally consistent LiDAR map optimiz</td></tr>
<tr><td><a href='https://github.com/hku-mars/MARSIM'>MARSIM</a></td><td>611</td><td>MARSIM是一款轻量级、点云逼真的LiDAR无人机模拟器。</td></tr>
<tr><td><a href='https://github.com/hku-mars/IKFoM'>IKFoM</a></td><td>575</td><td>A computationally efficient and convenient toolkit</td></tr>
<tr><td><a href='https://github.com/hku-mars/GS-SDF'>GS-SDF</a></td><td>558</td><td>[IROS 2025] LiDAR-Augmented Gaussian Splatting and</td></tr>
<tr><td><a href='https://github.com/hku-mars/LTAOM'>LTAOM</a></td><td>520</td><td>LTAOM</td></tr>
<tr><td><a href='https://github.com/hku-mars/LIV_handhold_2'>LIV_handhold_2</a></td><td>504</td><td>LIV-Eye: A Low-Cost LiDAR-Inertial-Visual Fusion 3</td></tr>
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
<tr><td><a href='https://github.com/hku-mars/LAMM'>LAMM</a></td><td>222</td><td>LAMM</td></tr>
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
<tr><td><a href='https://github.com/ethz-asl/wavemap'>wavemap</a></td><td>586</td><td>Fast, efficient and accurate multi-resolution, mul</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_voxblox_planning'>mav_voxblox_planning</a></td><td>579</td><td>MAV planning tools using voxblox as the map repres</td></tr>
<tr><td><a href='https://github.com/ethz-asl/robust_point_cloud_registration'>robust_point_cloud_registration</a></td><td>571</td><td>Robust Point Cloud Registration Using Iterative Pr</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxgraph'>voxgraph</a></td><td>556</td><td>Voxblox-based Pose graph optimization</td></tr>
<tr><td><a href='https://github.com/ethz-asl/COIN-LIO'>COIN-LIO</a></td><td>531</td><td>🪙 COIN-LIO: Complementary Intensity-Augmented LiDA</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hand_eye_calibration'>hand_eye_calibration</a></td><td>521</td><td>Python tools to perform time-synchronization and h</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxblox-plusplus'>voxblox-plusplus</a></td><td>466</td><td>A volumetric object-level semantic mapping framewo</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_control_rw'>mav_control_rw</a></td><td>461</td><td>Control strategies for rotary wing Micro Aerial Ve</td></tr>
<tr><td><a href='https://github.com/ethz-asl/nbvplanner'>nbvplanner</a></td><td>455</td><td>A real-time capable exploration and inspection pat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/BIEVR-LIO'>BIEVR-LIO</a></td><td>397</td><td>[RSS 2026] 🦫 BIEVR-LIO: Robust LiDAR-Inertial Odom</td></tr>
<tr><td><a href='https://github.com/ethz-asl/panoptic_mapping'>panoptic_mapping</a></td><td>333</td><td>A flexible submap-based framework towards spatio-t</td></tr>
<tr><td><a href='https://github.com/ethz-asl/vgn'>vgn</a></td><td>314</td><td>Real-time 6 DOF grasp detection in clutter.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/okvis_ros'>okvis_ros</a></td><td>305</td><td>OKVIS: Open Keyframe-based Visual-Inertial SLAM (R</td></tr>
<tr><td><a href='https://github.com/ethz-asl/versavis'>versavis</a></td><td>296</td><td>An Open Versatile Multi-Camera Visual-Inertial Sen</td></tr>
<tr><td><a href='https://github.com/ethz-asl/image_undistort'>image_undistort</a></td><td>278</td><td>A compact package for undistorting images directly</td></tr>
<tr><td><a href='https://github.com/ethz-asl/kitti_to_rosbag'>kitti_to_rosbag</a></td><td>258</td><td>Dataset tools for working with the KITTI dataset r</td></tr>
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
