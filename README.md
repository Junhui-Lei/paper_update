# 计算机视觉领域最新论文 (2026.12.08)

> 每日自动更新计算机视觉领域的最新arXiv论文

> 使用说明: [点击查看](./docs/README.md#usage)

<details>
<summary>分类目录</summary>
<ol>
<li><a href='#slam'>SLAM</a></li>
<li><a href='#image-matching'>Image Matching</a></li>
<li><a href='#sensor-calibration'>Sensor Calibration</a></li>
<li><a href='#robot-vpr'>Robot VPR</a></li>
<li><a href='#几何退化与可观测性'>几何退化与可观测性</a></li>
<li><a href='#气压辅助导航与高度估计'>气压辅助导航与高度估计</a></li>
<li><a href='#archive'>归档</a></li>
</ol>
</details>

<h2 id='slam'>SLAM</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-04</td><td>Benchmarking Radio-Frequency Rendering with Large-Scale Multi-Band Real-World Measurements<br><a href='http://arxiv.org/pdf/2612.08298'>论文</a> | <a href='https://radio-atlas.github.io/benchmark/'>代码</a></td><td>本文针对RF渲染方法因数据集有限、设置异构和指标不一致而难以比较的问题，构建了统一的大规模多频段多模态真实世界基准。
◆ 首次将NIST未公开的28.5 GHz采集与60.5 GHz、83.5 GHz数据整合，形成跨频段可复现评测平台。
◆ 基准同时提供RF测量、原始RGB图像、LiDAR扫描、接收端位姿和精化三维模型等多模态真实数据。
◆ 在统一指标下系统评测物理模型、神经场和Gaussian方法对RSSI等空间频谱与信道属性的预测。
◆ 揭示场景、采样密度、空间泛化和频率对性能的显著影响，并发现简单最近邻插值在某些情形可优于复杂模型。
◆ 展示几何感知方法对局部峰值和主到达方向的预测优势，并说明基准可扩展至RF成像、定位、RF-SLAM和感知。
这些贡献为RF渲染提供了可比较、可扩展的评测基础并指出未来方向。</td></tr>
<tr><td>2026-12-04</td><td>EventGS-SLAM: Event-Guided RGB-D Gaussian Splatting SLAM under Motion Blur and Low Illumination<br><a href='http://arxiv.org/pdf/2612.06921'>论文</a></td><td>EventGS-SLAM提出事件引导的RGB-D高斯SLAM系统，面向运动模糊与低光照场景联合提升跟踪和建图。
◆ 采用事件-图像重建网络估计潜在亮度，并将其作为共享结构观测。
◆ 高斯建图解耦亮度与色度监督，以重建亮度约束渲染亮度、RGB提供色度、深度约束几何。
◆ 通过事件引导训练基础模型跟踪网络，并用当前高斯子图上的亮度、色度和深度残差精化相机运动。
◆ 构建增量帧级位姿图融合里程计、多基线约束和跨子图回环，并在轨迹校正后重搜重验回环，再以校正位姿驱动子图内高斯重优化。
实验表明该方法在运动模糊和低光序列上提升了轨迹精度与稠密重建质量。</td></tr>
<tr><td>2026-12-03</td><td>OmniSVIn: Omnidirectional Underwater Visual-Inertial SLAM<br><a href='http://arxiv.org/pdf/2612.06509'>论文</a></td><td>提出OmniSVIn，首个全向水下视觉惯性SLAM系统，面向低能见度、浑浊、颜色失真、动态光照和纹理不足等挑战。
◆ 采用双球面模型直接处理双对向鱼眼运动相机原始图像，保留360度覆盖且无需重映射或损失视场。
◆ 引入延迟地标晋升与有限地标保留策略，提升不确定水下观测中的地标持续性和系统鲁棒性。
◆ 设计对向鱼眼跟踪、关键帧选择及跨相机回环，利用互补视图实现稳定跟踪和全向重访，增强全局地图一致性。
◆ 构建OmniAqua，首个水下全向视觉惯性SLAM数据集，包含数小时级挑战性洞穴和沉船序列。
在OmniAqua上，系统保持不间断跟踪并生成全局一致轨迹与地标地图，证明紧凑轻量低成本的全向运动相机可实现鲁棒水下SLAM。</td></tr>
<tr><td>2026-12-03</td><td>Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes<br><a href='http://arxiv.org/pdf/2612.06255'>论文</a></td><td>针对弱纹理或几何退化场景中3DGS SLAM跟踪不可靠、Hessian分析可能过度自信的问题，论文提出CR-GS SLAM。该方法在Gauss-Newton框架下联合优化鲁棒G-ICP残差、地图到帧光度项和匀速运动先验来估计相机位姿。
◆ 采用基于图像分块的聚类鲁棒三明治估计器校正各信息项，降低相关残差影响方向上的置信度。
◆ 通过配准估计与运动先验之间的新息检验处理整帧共享误差，避免分块统计漏检。
◆ 让每类信息按估计的方向可靠性自适应贡献约束，提升退化场景下的融合鲁棒性。
在TUM RGB-D和OpenLORIS上，该方法在无结构、自相似及走廊场景中降低ATE RMSE，OpenLORIS走廊较GS-ICP SLAM最高降69%、较Spectral GS-SLAM降21%，ANEES约降2.3倍，并以27 FPS运行。</td></tr>
<tr><td>2026-12-03</td><td>SLAM3R-V2: Globally Consistent Dense SLAM from Monocular RGB Videos<br><a href='http://arxiv.org/pdf/2612.05911'>论文</a> | <a href='https://github.com/PKU-VCL-3DV/SLAM3R-V2'>代码</a></td><td>本文提出SLAM3R-V2，以纯前馈方式从单目RGB视频实现全局一致的稠密SLAM，解决长轨迹中因缺乏全局回环而累积漂移的问题。
◆ 设计Global-to-Closure（G2C）模块，在回环发生时通过分层细化机制纠正潜在漂移，并平衡全局几何一致性与计算效率。
◆ 对Image-to-Points（I2P）和Local-to-World（L2W）模块进行最小必要升级，支持快速锚点初始化以及在线跟踪与建图。
◆ 在统一Transformer骨干上采用模块特定适配，将局部重建与全局细化无缝耦合为完整流程。
实验表明，SLAM3R-V2在多种数据集上的相机跟踪精度和场景重建质量均优于现有稠密SLAM方法。</td></tr>
<tr><td>2026-12-03</td><td>UC-SLAM: A Multimodal SLAM Framework Integrating 4-D Millimeter-Wave Radar and LiDAR for Adverse Weather and Complex Road Conditions<br><a href='http://arxiv.org/pdf/2612.05393'>论文</a></td><td>本文提出环境自适应的多模态SLAM框架UC-SLAM，融合4D毫米波雷达与LiDAR，以应对复合恶劣天气、低照度和复杂路面造成的几何、视觉与惯性退化。
◆提出统一雪干扰抑制策略USP，以距离一致的静态雷达支持优先否决多普勒运动与自由空间/隔离拒绝，并通过帧级保护调节雷达点集。
◆提出仅残差雷达平面细化RAPR，将雷达支持与LiDAR平面法线融合用于位姿残差评估，同时在持久地图中保留LiDAR平面参数。
◆提出天气自适应雷达加权WARW，依据静态回波比例构造自质量因子缩放雷达残差，在静态支持不足时将其影响降至数值下限。
◆利用视觉语言模型根据RGB图像选择场景相关传感器设置。
在14个DIDLM序列和6个NTU4DRadLM常规序列上验证，DIDLM平均平移ATE RMSE为7.86 m，优于Fast-LiVO2的9.32 m，并生成更清晰的雨天地图。</td></tr>
<tr><td>2026-12-03</td><td>CoKIO: Command-Conditioned Kinematic-Inertial Odometry with Visual Fusion for Quadruped Robots<br><a href='http://arxiv.org/pdf/2612.04854'>论文</a></td><td>论文提出CoKIO，一种面向四足机器人的命令条件化运动学-惯性里程计框架，并支持与视觉融合。针对接触不可靠和视觉退化，它把标称运动与学习到的残差修正显式结合，以兼顾命令先验和执行偏差。方法上用命令积分提供平移先验、陀螺积分提供旋转先验，并用循环网络基于关节观测和运动历史递归输出6DoF轨迹修正。
◆创新点一：将运动命令先验与本体反馈驱动的残差学习结合，提升四足机器人KIO在复杂接触下的鲁棒性。
◆创新点二：把CoKIO的相对平移和旋转估计构造为视觉光束法平差中的运动因子，为单目视觉锚定尺度并提供互补约束。
◆创新点三：在GrandTour和Go2上取得先进KIO性能，且与VO/VIO后端融合显著降低轨迹漂移。</td></tr>
<tr><td>2026-12-03</td><td>FAST-LIVO-RS:Rolling-Shutter Aware LiDAR-Inertial-Visual Odometry<br><a href='http://arxiv.org/pdf/2611.40722'>论文</a></td><td>本文提出FAST-LIVO-RS，一种滚动快门感知的直接LiDAR-惯性-视觉里程计，用于消除RS图像按全局快门处理时产生的行相关几何不一致，并改善快速运动下的光度优化、点云着色与鲁棒性。
◆在序贯ESIKF中引入自适应状态增广，依据角/线加速度在IMU传播中动态插入克隆状态，形成运动自适应分段线性轨迹以刻画帧内运动。
◆提出行一致直接视觉更新，通过固定点行时间投影并将雅可比分配至克隆段端点，使每个光度残差在正确的行特定相机位姿处线性化。
◆设计RS一致的视觉地图管理，使patch维护与参考帧更新遵循行特定RS几何而非单一末端位姿假设。
在自采RS数据集和四个GrandTour任务上，结合同步RS/GS相机对比与三维重建验证，行时间建模提升了RS序列鲁棒性，定位与重建质量可与同步GS相机下的FAST-LIVO2相当。</td></tr>
<tr><td>2026-12-02</td><td>WildFlow: Monocular Dynamic SLAM via Online Flow Residual Learning<br><a href='http://arxiv.org/pdf/2612.03881'>论文</a></td><td>WildFlow提出一种仅依赖单目RGB、无需预定义语义类别的动态SLAM流程，通过在线学习光流逐像素不确定性来降低动态物体对相机跟踪的干扰。  
◆ 在线从光流残差学习逐像素不确定性，而非预先划分动态区域或依赖语义类别。  
◆ 鲁棒拟合刚性流并与观测光流作差得到残差，利用多关键帧的噪声残差训练以预训练视觉特征为条件的预测器，使相似视觉特征像素能借助其他关键帧的运动证据。  
◆ 将预测不确定性用于重缩放光束法平差中的对应置信度，从而提升动态环境下的跟踪鲁棒性。  
在Bonn、TUM、Wild-SLAM和DROID-W上，WildFlow取得对比方法中最佳的平均相机跟踪精度。  
消融表明从光流残差学习不确定性比直接使用残差跟踪误差更低，且系统在评估的室内基准上约10 FPS运行。</td></tr>
<tr><td>2026-12-02</td><td>GyroViBA: Gyroscope-Guided Correspondence and Differentiable Bundle Adjustment for Visual Odometry<br><a href='http://arxiv.org/pdf/2612.03749'>论文</a></td><td>针对剧烈相机运动导致运动模糊、BA难以恢复丢失运动信息的问题，论文提出陀螺仪引导的自监督视觉里程计框架GyroViBA。
◆ 前端利用陀螺仪帧间旋转预测特征位置，并结合视觉匹配、预测残差与陀螺仪不确定性自适应调整搜索半径、图像金字塔和块大小。
◆ 后端将陀螺仪旋转约束与视觉重投影因子在可微BA中联合优化，使几何梯度可在无真值位姿和对应标注下监督特征学习。
该框架充分挖掘陀螺仪旋转信息与视觉观测的互补性，提升模糊和高角运动场景下的特征对应与几何学习能力。
在UZH-FPV和VCU-RVI Motion上，相比最强基线平均ATE和ARE分别降低15.5%和23.3%；在VCU-RVI Motion上相比KLT分别降低39.2%和23.1%。
自采GoPro序列实验进一步验证了陀螺仪辅助对应预测与旋转约束学习的互补贡献，尤其在高角运动下有效。</td></tr>
<tr><td>2026-12-01</td><td>RACE: Real-Time Adaptive Camera Calibration via Control Theory<br><a href='http://arxiv.org/pdf/2612.02807'>论文</a></td><td>RACE提出一种基于控制理论的实时自适应相机内参在线标定框架，可直接从流式视觉观测中持续更新内参。  
◆ 将在线相机标定建模为自适应估计问题，设计Lyapunov稳定的自适应律，在已知几何、无噪声观测和持续激励条件下保证全局指数收敛并恢复真实参数。  
◆ 无需训练数据、光束法平差或微调，区别于传统批优化、启发式自标定和学习型方法，直接处理流式数据。  
◆ 与ORB-SLAM3耦合形成RACE+VSLAM系统，并通过小增益输入输出分析刻画耦合系统的稳定性。  
◆ 在仿真及EuRoC、TUM RGB-D、EuRoC-Raw等基准上验证快速收敛、对内参漂移鲁棒和实时连续标定能力；EuRoC上初始扰动时中位ATE最多降低23.58%，飞行中扰动时最多降低47.18%。  
这些结果展示了RACE通过连续内参自适应支持长期自主运行、减少人工重标定的潜力。</td></tr>
<tr><td>2026-12-01</td><td>Metrically Biased, Visually Consistent: The Error Structure of Depth-Lifted Dynamic Points in Monocular-Inertial SLAM<br><a href='http://arxiv.org/pdf/2612.01853'>论文</a></td><td>本文系统研究单目惯性SLAM中利用学习度量深度将动态点提升至三维时的误差结构，核心贡献是区分图像一致性与度量精度。
◆ 在六个动态SLAM序列上发现行人点重投影残差仅0.7至2.2像素，但距真值仍有0.31至0.80米，表明高图像一致性不保证度量准确。
◆ 证明两关键帧共享平移模型存在一参数gauge族，缩放端点深度可保持全部图像方位不变却改变包括共享平移在内的度量配置。
◆ 误差分解揭示同一行人点在各关键帧存在共享误差分量，打乱对应控制还表明剩余点特定误差具有时间依赖性。
◆ 表明空间平均难以有效抑制该误差，而短间隔差分可抵消相当部分误差乃至完整三维位移，且以静态SLAM地图校准深度会把参考误差转移至行人深度。
结论强调动态对象前端的表示与度量参考决定单目深度误差传播，应分别评价图像一致性与度量精度。</td></tr>
<tr><td>2026-12-01</td><td>Invariant EKF Based Active SLAM for 3D Exploration with Frontier-Guided Uncertainty-Aware Action Selection<br><a href='http://arxiv.org/pdf/2612.01506'>论文</a></td><td>本文提出一种面向未知三维障碍环境的基于右不变扩展卡尔曼滤波（RIEKF）的主动SLAM框架，旨在平衡环境覆盖与定位建图精度。
◆ 将RIEKF同时用于在线SLAM估计和候选动作协方差预测，缓解传统EKF因线性化误差导致的不确定性低估问题。
◆ 设计前沿引导的全局规划与逐步不确定性感知局部动作选择机制，先按候选动作与当前子目标的接近程度筛选，再选择预测协方差迹最小的动作。
◆ 构建面向三维探索的主动SLAM整体框架，在障碍环境中兼顾探索覆盖、估计精度与规划效率。
MATLAB多环境多噪声实验表明其估计精度和一致性优于EKF方法，规划策略在探索完成度上具有竞争力，Gazebo与实物地面机器人实验验证了实际适用性。</td></tr>
<tr><td>2026-12-01</td><td>PhysMap: Online Gaussian Splatting Mapping of Physical Parameters for Interactive Scenes<br><a href='http://arxiv.org/pdf/2612.01495'>论文</a> | <a href='https://github.com/Lab-of-AI-and-Robotics/PhysMap'>代码</a></td><td>PhysMap是一种在线高斯泼溅SLAM系统，可同时建图、跟踪并估计场景中每个物体的密度、杨氏模量和泊松比。
◆利用DINOv3外观特征在线回归物理参数，并将每个估计的标准差与识别类别的先验融合，在模糊和部分视角下仍保持可靠。
◆把交互测得的物理量视为与相机帧同类的建图观测，通过高斯过程传播到相似物体，并由其选择下一个待测物体。
◆将物理参数嵌入在线地图，使开放词汇查询、物理属性估计与后续仿真在同一表示中完成。
在Replica和ScanNet上，其密度误差较仅外观方法降低一半以上、刚度误差至少降低20%，每场景耗时不到2秒且跟踪达15 FPS，并在ABO-500和真实称重物体上取得最低质量误差；每场景仅测3个高斯过程选择的物体即可使其余物体误差再降25%以上。</td></tr>
<tr><td>2026-12-01</td><td>Anchorless Robot SLAM with UWB Radar: Per-Reflection AoA and Metric Loop Closure<br><a href='http://arxiv.org/pdf/2612.01307'>论文</a></td><td>本文提出一种无锚点UWB雷达SLAM系统，面向视觉退化环境下的机器人定位与建图。系统使用五个现成Qorvo IEEE802.15.4z收发器，每个接收器测量单次反射的距离与到达角，前端融合为概率占据子地图。
◆ 提出逐反射AoA估计与融合方法，无需定制天线阵列或依赖平台运动即可获得反射方位，并提升闭环有效性与地图精度。
◆ 提出基于相关网格匹配的度量闭环检测，利用最佳竞争对齐的得分裕度接受重访，提高闭环可靠性。
◆ 将闭环产生的度量约束加入位姿图优化，有效约束里程计累积漂移。
在454秒带MoCap真值和注入里程计噪声的数据上，最高噪声下闭环将ATE中位数从1.562米降至0.138米，闭环精度达98.4%，相对位姿误差为6.5厘米和2.7度。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='image-matching'>Image Matching</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-04</td><td>Punctum: Selective Token Extraction and Evidence Adaptation for AI-Generated Video Detection<br><a href='http://arxiv.org/pdf/2612.05684'>论文</a></td><td>Punctum针对AI生成视频检测中稠密读出处理全token网格会混入冗余场景内容、抬高下游成本并稀释判别证据的问题，提出可接入多种预训练图像/视频骨干的选择性token提取与证据适配框架。
◆设计时空token选择模块，利用相邻时间片局部特征匹配后的大残差定位并优先选取信息量高的token，以缓解空间位移影响。
◆设计上下文引导证据适应模块，精炼被选特征并借助全局视频上下文指导其跨编码层融合，从而强化时序线索。
◆在融合特征空间中用标注源视频学习视频表示并引入真实参考评分，将相对真实训练表示的局部偏差视为生成证据。
实验表明Punctum仅用1.4%的token进行下游读出，即可超过全token读出和同预算均匀采样，并在多种预训练视觉编码器上稳定提升检测性能。</td></tr>
<tr><td>2026-12-02</td><td>MicroGlue: Local Feature Matching and Translation Estimation for Stitching Materials Micrographs<br><a href='http://arxiv.org/pdf/2612.03910'>论文</a></td><td>针对材料显微图像拼接中通用匹配器不适配、重复或弱纹理及光度差异易导致误匹配的问题，论文提出MicroGlue框架，用于相邻图块局部特征匹配与相对平移估计，以支撑大视野拼接和后续三维重建与定量表征。
◆ 将SuperPoint特征提取、经监督微调的LightGlue匹配器与位移分箱估计相结合，专门面向以平移为主的材料显微图块配准。
◆ 构建由普通COCO图像和材料显微图像生成的平移图像对，并用dark增强引入光度退化、用micro增强模拟显微成像暗角，提升训练数据对真实退化的适应性。
◆ 采用候选位移分箱而非直接回归来估计相邻图块间相对平移，增强平移配准的稳健性。
在600对独立采集的真实材料显微图块测试集上，MicroGlue较原始SuperPoint+LightGlue基线将SR@8和SR@13分别提升31.17和31.33个百分点。
结果表明该方法在材料显微图像平移配准上优于基线，为宽场显微拼接及后续分析提供了可行方案。</td></tr>
<tr><td>2026-12-01</td><td>Accurate and robust 3D reconstruction of wind turbine blade leading edges from high-resolution images<br><a href='http://arxiv.org/pdf/2612.01372'>论文</a></td><td>本文面向风电叶片前缘侵蚀监测，提出一种基于高分辨率图像的三维重建方法，以应对无纹理表面、背景运动和图像重叠有限等导致现有方法失效的挑战。该方法将单目深度估计与稠密图像匹配融入稀疏重建框架，显著提升了前缘三维重建的精度与鲁棒性。实验表明，其重投影误差较商业和开源稀疏三维重建软件至少降低38%。  
◆ 提出融合单目深度估计与稠密图像匹配的稀疏重建框架，提升无纹理、低重叠条件下的重建鲁棒性。  
◆ 实现优于商业和开源稀疏重建软件的精度，重投影误差至少降低38%。  
◆ 提出面向高斯泼溅的损失项，实现无缺失块的稠密重建并保留精细表面细节。  
总体而言，该工作为风电叶片前缘侵蚀监测提供了更准确、稳健且细节完整的三维重建手段。</td></tr>
<tr><td>2026-12-01</td><td>Booster++: Structured Context Learning for Local Descriptor Enhancement<br><a href='http://arxiv.org/pdf/2612.01161'>论文</a></td><td>针对局部描述子在大视角与光照变化、重复纹理下区分性下降，且现有描述子增强方法上下文聚合过于简化的问题，论文提出轻量级增强器Booster++。
◆ 将局部特征组织为紧凑且图像自适应的上下文原语，并显式建模原语间交互，从而为描述子提供更丰富的结构化上下文。
◆ 利用特征到原语的关联，为每个描述子选择性检索最相关上下文，在不改变下游匹配流程的前提下提升描述子区分性。
◆ 在多种局部描述子上实现一致性能提升，并支持资源受限设备上的实时增强，精度和计算效率优于现有描述子增强方法。
实验表明Booster++可作为一种轻量插件增强现有局部描述子，兼顾鲁棒性、实时性与集成便利性。</td></tr>
<tr><td>2026-12-01</td><td>UniMedMICS: Generalizing Training-free Universal Multimodal In-Context 3D Medical Image Segmentation<br><a href='http://arxiv.org/pdf/2612.01001'>论文</a> | <a href='https://github.com/ucsdbiag/UniMedMICS'>代码</a></td><td>UniMedMICS提出一个无需训练的通用多模态三维医学图像上下文分割框架，核心是将上下文先验生成与最终掩码预测解耦。
◆ 它先聚合互补上下文线索，再将其转化为稠密提示，交给现成交互式分割模型，而非直接迁移支持-查询对应关系。
◆ 它融合测试时优化配准的结构先验、局部特征匹配的域不变语义对应，以及视觉语言与空间上下文模型的解剖感知全局先验。
◆ 它引入轻量质量控制机制，在融合前对不可靠上下文分支打分并过滤，以提升严重分布偏移下的鲁棒性。
◆ 它将融合上下文转为多轴正负涂鸦和边界框提示，用nnInteractive完成全分辨率三维推理。
在CT、MRI及腹部、心脏、盆腔等七个数据集上，该方法在域内、跨域和跨模态（含CT-MRI）分割中达到最先进性能，提供了可扩展的标注高效方案。</td></tr>
<tr><td>2026-11-28</td><td>Keystone: Proper Refinement Matters More Than Accurate SfM Initialization<br><a href='http://arxiv.org/pdf/2611.39121'>论文</a> | <a href='https://keystone-refine.github.io/'>代码</a></td><td>论文提出Keystone，从任意方法获得的初始相机位姿出发，利用局部特征匹配进行多轮三角化和光束法平差迭代精化，核心观点是“正确精化比准确SfM初始化更重要”。
◆ 以通用的“初始位姿加多轮三角化与BA精化”替代日益复杂的经典SfM与前馈网络混合管线。
◆ 对大场景采用两个交错重叠分块预测，并通过共享图像估计的相似变换平均统一坐标系后整体精化。
◆ 同一简单框架可显著提升前馈、经典和混合初始化，并使三者精度趋于接近。
◆ 即使从前馈网络含噪位姿出发，Keystone在镜头畸变和长视频等挑战场景中也超过经典SfM及更复杂的混合管线。
因此，Keystone以简单且强性能成为精确3D重建和实用SfM系统的重要基线。</td></tr>
<tr><td>2026-11-28</td><td>OfficeTwin: Realizing 3D Reconstruction of Redundant Scenes through Partial Viewpoint Perception<br><a href='http://arxiv.org/pdf/2611.10241'>论文</a></td><td>OfficeTwin提出一种面向机器人原生采集的部分视角感知框架，可将不完整单目观测转化为可用于仿真的数字孪生。
◆它先施加度量与结构约束，为重建提供稳定的物理尺度与场景结构先验。
◆它利用办公室重复隔间的结构冗余，将重复实例配准到共享规范帧，并通过互补观测恢复单视角中被遮挡的几何，避免生成式幻觉。
◆它面向仿真就绪资产，输出每个隔间独立、水密且具有度量尺度的实体模型。
在真实办公室扫描中，该方法成功恢复每个隔间，优于前馈重建和生成式基线。</td></tr>
<tr><td>2026-11-26</td><td>BRIEF Parameter Analysis and the Colour Extension for Texture Classification<br><a href='http://arxiv.org/pdf/2611.36688'>论文</a></td><td>本文系统分析并将BRIEF适配于纹理分类，指出BRIEF可视为局部二值模式（LBP）的泛化形式，并据此研究其在纹理分类中的行为。
◆ 发现固定图像块尺寸下，当强度测试过载时BRIEF能取得更好的分类结果。
◆ 提出颜色扩展描述子C-BRIEF，可同时捕获纹理与颜色信息，且直方图长度短于其他描述子。
◆ 在RoTeB上与FV-CNN结果相当，并在CUReT、KTH-TIPS2-b和Outex_TC12数据集上取得最佳分类分数。
◆ C-BRIEF兼具快速、轻量特点，适合纹理分类应用。
总体而言，论文为BRIEF用于纹理分类提供了参数分析依据和颜色扩展新方法。</td></tr>
<tr><td>2026-11-26</td><td>HotSpotter to HardSpotter: Animal Re-Identification from Local Matches Above Chance<br><a href='http://arxiv.org/pdf/2611.36112'>论文</a></td><td>HardSpotter提出一种无需个体标签、且内在可解释的局部特征动物重识别方法，在精度上缩小了与传统监督端到端模型的差距。  
◆ 使用通用HesAffNet特征与HardNet8描述子，避免依赖大量已标注个体数据。  
◆ 通过为每个物种构建描述子库并拟合可逆归一化流，将描述子映射到近似正态分布，从而计算匹配的偶然水平以区分真实匹配与巧合。  
◆ 引入DINOv3局部token校验匹配特征是否来自同一身体部位，提升匹配可靠性。  
◆ 图像对聚合分数为所有被接受匹配的简单求和，保持方法可解释且易于可视化。  
在WildlifeDatasets的29个动物重识别数据集上，HardSpotter无需个体标签即取得显著更高的平均Top-1准确率，超过所有测试的监督与无监督方法，仅比监督方法WildFusion低不到1%。</td></tr>
<tr><td>2026-11-25</td><td>Automated open-set multi-view seahorse re-identification from underwater photograph sequences<br><a href='http://arxiv.org/pdf/2610.39857'>论文</a></td><td>论文提出面向水下照片序列的自动化开放集多视角海马重识别方法，并在35914张照片、474只野生海马的数据集上训练与评估。
◆ 构建大规模野生海马照片序列数据集，并统一处理物种分类、性别判定和开放集重识别任务。
◆ 将一次观察中的多张照片聚合起来，显著提升物种、性别和重识别性能。
◆ 物种与性别分类采用DINOv3嵌入的线性探针逐图分类，再对观察内照片的logits取平均。
◆ 重识别先用微调MiewID描述子检索候选，并用学习到的相关性分数对照片加权，再以ALIKED与LightGlue局部匹配和RANSAC几何校验重排候选。
◆ 用逻辑模型估计个体是否已在图库，并通过最大后验规则在最佳匹配身份与新个体之间决策。
观察级物种和性别平衡准确率分别达0.97和0.90；开放集重识别归一化准确率在图库含全部历史观察时为0.90，仅含一次观察时为0.83。</td></tr>
<tr><td>2026-11-24</td><td>Learning Agent States for Latent Action Modeling<br><a href='http://arxiv.org/pdf/2611.32017'>论文</a> | <a href='https://github.com/Mid-Push/Agent-State-LAM'>代码</a></td><td>论文指出，潜在动作模型若在纠缠智能体物理状态与背景、持续外观等视觉上下文的空间中推断动作和预测转移，潜变量会编码与动作无关的信息。为此提出Agent-State LAM，联合学习紧凑的智能体状态表示和建模其转移的潜在动作。
◆联合学习紧凑智能体状态与潜在动作，使动作推断和前向预测共享同一紧凑状态空间。
◆提出空间匹配时间判别SMTD，利用冻结局部视觉特征进行空间灵活匹配，并按最强局部匹配为帧打分以区分源帧与邻近帧。
◆通过让背景和持续外观在帧间仍可匹配而降低其判别性，促使表示聚焦智能体不断演化的物理状态。
实验在干扰控制任务和六个真实机器人视频数据集上验证了动作恢复、下游控制与世界模型预测的改进。</td></tr>
<tr><td>2026-11-22</td><td>Separating Action Allocation from Image Matching in Visual Token Routing<br><a href='http://arxiv.org/pdf/2611.29477'>论文</a></td><td>论文将视觉token路由中的“动作分配”与“图像匹配”两个因素拆开评估，以解释平均分提升究竟来自更优匹配还是更频繁使用高分辨率。  
◆ 提出在每类任务内固定动作计数，并将路由分配与同动作、同图像的随机配对比较，从而分离匹配收益与动作频率影响。  
◆ 发现在ChartQA和TextVQA等权设置下，Qwen2.5-VL-3B/7B均从匹配中获益，但相对任务表的动作频率带来更大损失，7B上分别为1.71点增益和3.95点损失。  
◆ 通过替换CARES选择的连续分辨率进行检验，发现这种外部选择在7B上也会降低质量。  
◆ 当请求带有任务标签时，任务表比离散路由器高1.92点，并在完整7B请求上平均节省31.76毫秒。  
◆ 核心创新是揭示路由收益的关键分解，并说明任务级动作分配表在带标签场景下更有效且更省时。</td></tr>
<tr><td>2026-11-20</td><td>Which Dwarf Is This? Doppeldwarf-306 and Near-Identical Instance Retrieval<br><a href='http://arxiv.org/pdf/2611.27490'>论文</a></td><td>论文发布Doppeldwarf-306：波兰弗罗茨瓦夫306尊青铜小矮人雕像的1691张开放许可照片，多数属同风格系列且记录摄影师，为近似相同实例检索提供新基准。
◆ 构建视觉高度相似的小雕塑细粒度检索数据集与留一查询协议，补充以地标为主的实例检索评测。
◆ 无训练冻结DINOv2最近邻首名准确率达93.1%，13个骨干最佳94.7%，并发现候选翻倍仅约降0.8个百分点。
◆ 证实按用户附近雕像过滤会被随机子采样高估；位置作权重可在25米模拟用户下把DINOv2从93.4%提至98.7%。
◆ 隐藏摄影师后局部特征匹配将DINOv2从81.8%提至85.5%并改善DINOv3；比较前两名候选在90%已知接受率下把未知误接受率从38.3%降至19.6%。</td></tr>
<tr><td>2026-11-19</td><td>LBW-NPS: A Local Band-Weighted Noise Power Spectrum Loss for Texture-Preserving Low-Dose CT Denoising<br><a href='http://arxiv.org/pdf/2611.25548'>论文</a></td><td>本文提出一种面向低剂量CT去噪的局部频带加权噪声功率谱损失LBW-NPS，在抑制噪声的同时更好地保留参考图像局部纹理。  
◆ 以重叠Hann窗局部patch内谱能量比较替代全局池化谱匹配，缓解区域纹理差异被平均忽略的问题。  
◆ 每个有效patch对三个频带的加权平方对数能量差进行约束，并与L1重建项联合训练。  
◆ 该方法无需组织特异性损失条件，且不改变原有U-Net去噪架构。  
◆ 通过patch尺度消融及肺、软组织、骨区域评估，验证局部频带功率匹配的有效性。  
实验表明，在220张测试切片上，LBW-NPS使64×64评估窗内相关局部谱差距较池化频带加权NPS降低31.9%，PSNR无统计显著变化，并在未参与损失的平均NPS频率和GLCM指标上降低均匀软组织误差。  
因此，其核心贡献是提升区域纹理一致性而不牺牲去噪架构与整体保真度。</td></tr>
<tr><td>2026-11-15</td><td>Mock Observations: Morphological Analysis of Galactic Bars in IllustrisTNG Simulations<br><a href='http://arxiv.org/pdf/2611.19884'>论文</a></td><td>论文利用IllustrisTNG的TNG100/TNG50生成匹配SDSS观测条件的合成r波段图像，并以统一的源分割、形态分类和等相椭圆拟合流程比较z~0.1星系棒的统计与性质。结果显示SDSS、TNG100、TNG50全局棒分数约为26.68%、24.96%、13.42%，TNG100在约10^10至10^11.2太阳质量与SDSS较一致但更高质量偏高，TNG50多数质量段偏低。
◆构建了从模拟图像、观测条件匹配到统一形态测量的可比框架，系统比较模拟与SDSS的星系棒。
◆揭示棒分数差异与核球集中度和盘尺度相关：TNG100高n核球偏少且大质量盘更延展，TNG50高n核球偏多。
◆量化了棒长定义的系统偏差，发现外椭圆率下降估计R0.85max系统大于椭圆率峰值估计。
◆强调观测条件、样本选择和棒识别方法对棒分数与棒长推断的影响，并指出SDSS分辨率可能低估棒分数。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='sensor-calibration'>Sensor Calibration</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-04</td><td>Cross-Calibration of the Effective Area of XRISM Instruments with NuSTAR, NICER, Swift, XMM-Newton, and Chandra Observatories Using PKS 2155-304 and G21.5-0.9<br><a href='http://arxiv.org/pdf/2612.07189'>论文</a></td><td>本文系统开展XRISM仪器有效面积的在轨交叉校准，以PKS 2155-304点源和G21.5-0.9延展源为靶标，并与NuSTAR、NICER、Swift、XMM-Newton和Chandra比较。
◆ 首次联合点源与延展源，对XRISM有效面积进行多天文台交叉校准。
◆ 同时完成XRISM内部Xtend与Resolve的本征流量一致性检验，并量化其2.3 keV以上差异约4%和7%、低能可达13%和18%。
◆ 系统量化XRISM与五大现役X射线台在1至12 keV的流量偏差，并表明其与既往典型交叉校准偏移相当。
结果显示PKS 2155-304与NICER/NuSTAR在统计误差内一致，与Swift在1-5 keV偏差达31%；G21.5-0.9多数仪器对不一致，仅Xtend-Swift和Resolve-Chandra在3-7 keV一致，与NuSTAR、Swift、Chandra、XMM-Newton偏差分别达12%、8%、6%、19%。
这些结果为XRISM与其他卫星联合观测、低能校准及数据可信度评估提供了重要依据。</td></tr>
<tr><td>2026-12-03</td><td>Bayesian In-Situ Joint-Torque Sensor Calibration for Robotic Hands via Self-Consistency under Contact Constraints<br><a href='http://arxiv.org/pdf/2612.06487'>论文</a></td><td>论文提出一种面向多指机器人手的关节力矩传感器自主原位校准方法，无需拆卸系统或依赖专用外部测量硬件，仅通过多种构型下的指尖两两接触即可在数分钟内完成整手校准，加入一次外部参考测量后还能恢复正确的度量尺度。

◆ 利用低维接触力旋量对相关手指关节力矩形成的自一致性约束，在完全不知道力旋量真实值的情况下完成校准。

◆ 建立完整的贝叶斯校准框架，显式处理传感器不确定性和接触模型不确定性，并可融合可选的外部测量信息。

◆ 给出系统的可观测性分析，为校准构型选择、外部参考需求及参数可辨识性提供理论依据。

在DLR Hand II上的实验表明，该自动校准流程达到了与需拆卸手部的手动基准相当的精度，指尖力误差仅为0.39 N。

该工作显著降低了多指手力矩传感校准的成本与门槛，并为仿真学习和 sim-to-real 迁移所需的可靠力矩感知提供了实用方案。</td></tr>
<tr><td>2026-12-03</td><td>Skip the Calibration Dance: Targetless Multi-Eye Hand-Eye Calibration from Routine Robot Motion<br><a href='http://arxiv.org/pdf/2612.06050'>论文</a></td><td>论文提出MEMS-HEC，用日常机器人运动实现无标靶多眼多尺度手眼标定，解决短运动片段尺度独立未知、难以单独标定的问题。
◆ 将多眼多尺度短片段汇聚到相对位姿图中联合估计，实现无需标定靶标的常规运动标定。
◆ 设计旋转半正定松弛、平移与尺度精确凸规划的两阶段求解器，并在每阶段检查最优性。
◆ 给出秩与零空间可辨识性测试，明确剩余歧义仅为刚体平移或绕运动固定点的尺度放大。
实验表明，相较各数据集更优的单尺度基线，方法将平均旋转误差降低73%至78%，平移误差在Gazebo降低98%、EuRoC降低72%、AUTOLab 01降低9%。
在AUTOLab 01上旋转SDP以数值精度认证全局最优，同时发现局部求解器100次随机启动中有3次陷入严格次优极小。</td></tr>
<tr><td>2026-12-02</td><td>Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation<br><a href='http://arxiv.org/pdf/2612.04330'>论文</a> | <a href='https://github.com/yy-yi/StageCraft'>代码</a></td><td>提出免训练的智能体框架StageCraft，让机器人在执行前先“排练”动作，从而把隐含的空间假设变为可检查对象。
◆ 构建可重置的铰接3D场景沙盒，支持基于RGB、深度、掩码、相机标定和机器人状态的任务相关场景迭代重建。
◆ 设计闭环排练机制，排练失败后检查原因并修正动作或场景，再重新规划。
◆ 在执行前审查轨迹是否满足任务准则，并校验源观测时效与速度限制，执行观测再反馈更新场景。
◆ 用排练与执行证据持续保留和精炼可复用场景资产、铰接模型与技能。
在34类任务46个实例上成功21个（45.65%），排练占控制步骤61.6%，共享成功下较Agent-as-Policy减少55.7%手臂动作命令和12.0%原生步骤。</td></tr>
<tr><td>2026-12-02</td><td>Checkerboard No More: Camera Self-Calibration from Robot Kinematics<br><a href='http://arxiv.org/pdf/2611.41721'>论文</a></td><td>本文提出HECK机器人-相机自校准方法，摆脱传统棋盘格和人工标定流程，可直接用于已记录数据。  
◆仅需深度图像、关节配置和机器人模型，无需棋盘格或真实标注数据。  
◆通过渲染候选变换下的机器人模型并与观测深度比较，用全仿真训练网络估计相机外参。  
◆利用机器人不同构型下变换固定而形状变化的特点，跨多个关节配置验证候选变换。  
◆训练强化学习策略在机器人可移动时主动选择信息量更高的构型，提高标定效率。  
◆完全无需真实训练数据，在三种真实设置中取得低于2厘米的中位误差，AUC较最强RGB基线提升8至29点。  
实机同等观测预算下，HECK使76%的25个相机放置误差低于2厘米，而棋盘格流程仅为40%。</td></tr>
<tr><td>2026-12-02</td><td>A 360 Vision Dataset for Two-Wheeler-Centric Autonomous Driving in Mixed Traffic<br><a href='http://arxiv.org/pdf/2611.35802'>论文</a></td><td>本文提出Indi2Go，一个面向两轮车视角印度混合交通的360度视觉数据集，由电动滑板车搭载六个标定外部RGB相机采集前后侧及后方场景。  
◆构建约九小时原始录制筛选出的1080个场景、69段独立录制、59657个六相机时间戳关键帧和143万张图像，并包含中间扫描帧。  
◆提供相机标定、基于GPS/IMU/视觉惯性里程计的时间戳自车位姿，以及按录制不相交划分的训练、验证和测试集。  
◆给出自车运动预测基准：利用两秒离线位姿历史的多层感知机将三秒平均位移误差从恒速基线的3.684米降至3.327米。  
◆提出位姿历史分类器进行横向运动预判，宏F1达0.643，显著高于恒转弯率基线的0.394。  
◆建立38类、200场景人工核验2D检测基准，并评估单目深度一致性和车训练检测与规划模型的零样本迁移。</td></tr>
<tr><td>2026-12-01</td><td>RACE: Real-Time Adaptive Camera Calibration via Control Theory<br><a href='http://arxiv.org/pdf/2612.02807'>论文</a></td><td>本文提出RACE框架，用于从流式视觉观测中连续在线估计相机内参，以应对热效应、机械扰动、变焦对焦等引起的内参漂移。
◆将在线相机标定建模为自适应估计问题，并给出严格的稳定性与收敛性保证。
◆提出基于Lyapunov稳定的自适应更新律，在已知几何、无噪声和持续激励条件下实现全局指数收敛并恢复真值。
◆不同于批量优化、启发式自标定和学习方法，RACE直接处理流式数据，无需训练数据、光束法平差或微调。
◆将RACE与ORB-SLAM3耦合，并通过小增益输入输出分析刻画联合系统稳定性。
在EuRoC、TUM RGB-D和EuRoC-Raw等实验中，RACE收敛快且抗内参漂移，耦合系统在初始扰动和中途扰动下分别最多降低中位ATE 23.58%和47.18%。</td></tr>
<tr><td>2026-11-29</td><td>SoftCorr: Differentiable Local Correlation for Single-Frame Targetless LiDAR-Camera Calibration<br><a href='http://arxiv.org/pdf/2611.39839'>论文</a> | <a href='https://github.com/yuhyun00/SoftCorr'>代码</a></td><td>论文针对单帧无目标LiDAR-相机标定中固定分块局部相关目标粗糙、依赖搜索且初始化敏感的问题，指出粗糙性源于分块划分而非相关统计量本身。
◆提出SoftCorr，将局部相关转化为每点六个充分统计量的连续累积，通过双线性splatting和可分离核在每像素放置可估计单元，使目标几乎处处可微并将标定转为下降优化。
◆方法仅需在KITTI固定一组常数，即可零调整迁移到四个基准，显著提升收敛成功率。
◆控制实验表明性能增益最大来源是可微目标本身，而非额外网络或场景重建。
在KITTI 400次单帧标定中SoftCorr收敛365次，优于复跑先验工作的238次；从22.33度初始位姿开始为310次对121次。
代码已开源。</td></tr>
<tr><td>2026-11-27</td><td>UniFoS: Unifying 3D Foundation Priors with Stereo Geometry for Real-Time Human Gaussian Splatting<br><a href='http://arxiv.org/pdf/2611.37087'>论文</a></td><td>UniFoS提出一个前馈框架，将3D基础模型先验与立体几何统一，用于标定和未标定场景下2K实时人体高斯泼溅，兼顾几何保真、跨视角一致性与渲染效率。
◆ 利用冻结的3D基础模型获取粗深度与相机预测，并可选用输入相机位姿作为条件，为后续重建提供全局几何初始化。
◆ 设计轻量迭代深度细化模块，以显式立体约束将过度平滑的基础深度转化为细节保留且跨视角一致的几何。
◆ 针对未标定场景提出相机自校正策略，无需真值相机监督即可提升极线一致性。
◆ 构建轻量高分辨率高斯渲染模块，预测像素对齐高斯图以实现逼真人体的实时渲染。
实验在合成与真实上半身人体数据上验证了领先性能，并在沉浸式显示系统中实现2K下标定与未标定分别30 FPS和15 FPS渲染。</td></tr>
<tr><td>2026-11-26</td><td>LiteCalib: Fast, Model-Agnostic Single-View Camera Calibration<br><a href='http://arxiv.org/pdf/2611.36291'>论文</a> | <a href='https://kocurvik.github.io/litecalib'>代码</a></td><td>本文提出LiteCalib，一种快速且模型无关的单视图相机标定方法，核心是证明仅预测稀疏中间表示即可替代稠密逐像素场，在保持精度的同时显著提升速度。
◆ 用稀疏中间表示完成标定，避免稠密逐像素场预测，从而大幅提高推理效率并保持精度。
◆ 构建并公开CommonsPano数据集，包含9891张宽松许可全景图，并结合现有数据扩大训练规模。
◆ 在直接标定精度及相对位姿估计、SfM、三维重建等下游任务上系统评估，验证方法显著更快且更准确。
实验表明该方法在速度和精度上均优于此前最先进方法。代码和数据集已公开。</td></tr>
<tr><td>2026-11-25</td><td>Most of the Way There: Turning a Strong Video Prior into an Action-Conditioned World Model<br><a href='http://arxiv.org/pdf/2611.34435'>论文</a></td><td>论文提出Dianjing，用最小适配把强视频先验转化为动作条件世界模型，解决视频生成语义合理但不保证具体动作物理后果的问题。
◆采用统一物理动作条件，将机器人动作直接注入强视频先验。
◆只在决定运动与布局的高噪声层集中训练，并保留原生历史条件。
◆冻结33B MiniMax H3骨干，仅训练0.34%参数，用约65小时双 embodiment 机器人视频且无需额外机器人预训练或相机标定。
消融表明，噪声级训练分配比动作进入网络的方式更关键。
在WorldOracle上五条评测中四条最佳、AgiBot-Long第二，说明强视频先验已走完大部分路，轻量动作接地即可释放真实预测潜力。</td></tr>
<tr><td>2026-11-24</td><td>Reading Geometric Anchors: Viewpoint Generalization in Imitation Learning for Robotic Manipulation with RGB-Only Deployment<br><a href='http://arxiv.org/pdf/2611.32162'>论文</a></td><td>本文提出ReGeoAnch几何锚定模仿学习框架，旨在仅用RGB部署时提升机器人操作策略的视角泛化能力。
◆构建机器人基座坐标系下的全局锚与夹爪坐标系下的局部锚，为不同视角提供共享物理参考。
◆提出解耦外观引导几何读出，通过点到锚聚合在锚周围获得可比且稳定的几何表示，超越逐点对应。
◆设计锚到策略读出模块，以视角不变的机器人状态查询视角相关外观并选择任务相关锚，仅用几何值形成最终策略读出。
◆引入跨视角读出一致性，对齐源视图与合成目标视图的策略读出方向。
在MetaWorld和ManiSkill3的12个操作任务上，该方法相较基线提升了视角泛化性能。</td></tr>
<tr><td>2026-11-23</td><td>FGSCalib: Targetless Camera-LiDAR Extrinsic Calibration from Foreground Segmentation<br><a href='http://arxiv.org/pdf/2611.30935'>论文</a></td><td>论文提出FGSCalib，一种无需标定靶标的相机-LiDAR外参标定方法，可利用场景中任意运动物体对固定安装的相机-LiDAR对进行周期重标定，避免靶标导致设备停用。
◆ 不依赖物体类别，仅通过各传感器分离运动前景与静态背景，并利用正确外参下LiDAR前景点应投影到相机前景的一致性进行标定。
◆ 将相机掩膜转化为边界邻近场，采用两阶段模拟退火在选定帧对上搜索外参，无需测量初始外参，随机初始化也能得到相近结果。
◆ 方法同时适用于旋转式和非重复扫描LiDAR，并在21个仿真场景和72个真实场景（9组相机-LiDAR、8个场景）上验证。
仿真中位误差为5.3 cm和0.19°；真实数据中位误差为9.5 cm和0.9°，五轮取最低成本时72个场景中51个满足18 cm/1.8°容差，优于多数基线并接近单次人工标定。</td></tr>
<tr><td>2026-11-23</td><td>Active Observation for Robust Visual Servoing in Robotic Manipulation<br><a href='http://arxiv.org/pdf/2611.30658'>论文</a></td><td>论文提出面向双臂机器人抓取的主动观察视觉伺服框架，由一臂携带RGB-D相机作为主动观察者、另一臂执行抓取，以缓解接近阶段遮挡对闭环控制的干扰。观察者在可行共享视图工作空间内重定位，以保持或恢复目标与夹爪同时可见的共享视图，并在可见性下降时暂停工作臂进行恢复。
◆提出两阶段主动视点策略，将高精度RGB-D轴与任务相关误差分量对齐，提高初始伺服精度。
◆设计遮挡触发的探索模块，暂停工作臂并按观察质量评分候选视点，以恢复共享目标-夹爪视图。
◆利用单幅RGB-D图像同时检测目标与夹爪并构造相对伺服误差，避免对两个独立变换估计做差分带来的误差放大。
在双6-DoF Piper平台使用开放词汇检测器和文本提示、无需任务微调或演示，每物体50次随机试验取得94%抓取成功率，优于反应式视点基线76%和固定相机64%，严重遮挡触发后平均1.8±0.6秒恢复。</td></tr>
<tr><td>2026-11-23</td><td>StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning<br><a href='http://arxiv.org/pdf/2611.27915'>论文</a></td><td>本文提出StereoVLM，首个几何感知双目视觉语言模型，面向标定双目观测下的度量3D空间推理。
◆ 设计从跨视图对应与视差估计到标定条件度量深度感知、再到语义空间推理的分层学习范式，使模型直接学习可迁移的3D表征。
◆ 发现视差监督在未见环境中的泛化显著优于直接双目深度监督，为几何监督选择提供依据。
◆ 构建Stereo3D-Bench三级基准，覆盖点级几何到物体级空间推理，StereoVLM-8B取得95.17%深度δ1和66.98物体级均分。
◆ 干预实验证明性能提升依赖有效跨视图几何而非额外视觉token或语义先验，且分层几何监督在五个空间基准平均提升3.54分、RoboCasa操作成功率提升4.3个百分点。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='robot-vpr'>Robot VPR</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-11-27</td><td>Localization Is Sufficient for GPS-Denied Aerial Navigation<br><a href='http://arxiv.org/pdf/2611.37888'>论文</a></td><td>论文将无GPS无人机闭环导航形式化为连续POMDP，在未知起点、无预设航线、定位链无惯性里程计且无训练条件下，仅凭序列观测和预获取参考图到达已知目标。
◆提出有限样本信念集中界，揭示定位精度由地形显著性与参考图陈旧性之差决定，控制器只能通过选择裕度采样位置影响收敛速率。
◆给出匹配下界，证明裕度近均匀时绕行收益受地图决定因子限制、陈旧性主导时绕行完全无效，并指出裕度剧变区间可能受益但现有基准未覆盖。
◆实证表明定位是约束瓶颈，提出以现成基础模型描述子加权粒子滤波并直接指向目标的零训练方案，在SwissView和xBD上达到0.91/0.60，优于最强RL基线0.76/0.36和SLAM+A流程的0.51/0.08，且地图老化时优势扩大。
◆发现四种主动定位机制在两基准上无提升且常降低效率，支持理论预测。</td></tr>
<tr><td>2026-11-26</td><td>LAPSE: An Egocentric Indoor Benchmark for Continual Visual Place Recognition across Scenes and Illumination<br><a href='http://arxiv.org/pdf/2611.35750'>论文</a></td><td>LAPSE是一个面向室内跨场景与跨光照的自我中心持续视觉位置识别基准，弥补室内VPR评测不足。作者用四足机器人自主采集五个日常场景，其中四个场景分别有亮/暗两次遍历，另有一条仅亮走廊；真值由每次遍历重定位到先验LiDAR地图获得，并用独立AprilTag参考验证轨迹精度。对2016—2026年十三种方法的评测显示，同场景同条件检索结果紧密聚集，而亮到暗跨会话检索精度更低且方法间差异扩大一倍以上；数据集和评测代码将发布。
◆ 提出面向室内跨场景与跨光照的自我中心持续VPR基准LAPSE。
◆ 构建四足机器人自主采集的亮/暗配对遍历与仅亮走廊多场景数据。
◆ 采用LiDAR地图重定位真值并用AprilTag独立验证，支持以场景和光照为序列轴的持续VPR评测。</td></tr>
<tr><td>2026-11-18</td><td>What Should Visual Place Recognition Be Invariant To? Rethinking Condition Invariance in Visual Place Recognition<br><a href='http://arxiv.org/pdf/2608.06847'>论文</a></td><td>这篇论文针对长期视觉位置识别（VPR）中的关键问题展开研究，指出当前VPR方法在匹配过程中容易受光照、天气、季节等条件信息干扰，可能依据条件相似性而非地点身份进行检索。

◆ 提出Distractor-Augmented Recall（DAR）评估指标，通过向数据库注入干扰图像来分离和量化干扰物的影响，揭示现有方法在标准Recall@1下的排名与DAR@1排名存在显著差异。

◆ 提出对VPR描述子进行条件抑制，采用INLP和LEACE方法去除描述子中编码的照明、天气、季节等条件信息。

◆ 在11种VPR方法和6个数据集上的实验表明，条件抑制普遍提升DAR@1性能而不降低标准R@1，证实抗干扰鲁棒性与标准检索性能是相互独立的维度。

该研究的核心贡献在于揭示了VPR模型&quot;识别地点还是识别条件&quot;这一被忽视的问题，为构建更鲁棒的VPR系统提供了新的评估框架和解决方案。</td></tr>
<tr><td>2026-11-16</td><td>Beyond Appearance: Where Forest Visual Place Recognition Actually Fails<br><a href='http://arxiv.org/pdf/2611.21996'>论文</a></td><td>本文在WildCross基准上以MegaLoc为外观基线，系统评估时序、语言、结构与几何上下文能否超越纯外观森林视觉位置识别，并分析各表示的失效边界。
◆ 构建统一评估框架，联合考察score/descriptor序列匹配、视觉语言描述与重排、场景图及LiDAR深度茎干图等多类上下文表示。
◆ 发现同向重访中score-space序列匹配在高精度区显著优于单帧基线，100%精度下召回率由50.9%升至71.6%，而descriptor-space反而降至36.5%。
◆ 揭示其余上下文缺乏稳定增益：描述地点判别力有限、重排受初始候选表约束、茎干图即使有LiDAR深度仍较弱。
结论表明森林VPR的瓶颈不仅在外观相似，更在于上下文表示的判别力与候选覆盖不足。</td></tr>
<tr><td>2026-11-14</td><td>Breaking Déjà Vu: Independent Auditing of Visual Place Recognition through Vision-Language Reasoning<br><a href='http://arxiv.org/pdf/2607.12818'>论文</a></td><td>本文针对真实部署中VPR匹配阈值依赖标注验证数据、环境变化下不可靠的问题，提出独立的后检索验证框架Visual Place Recognition Auditing。
◆ 将视觉语言模型引入VPR验证，通过联合推理查询图像与候选图像实现实例级匹配审核，而非依赖传统置信度或固定阈值。
◆ 该方法无需架构特定置信度、数据集相关阈值或部署环境先验知识，可作为独立模块对现有VPR方法进行事后验证。
◆ 在六个基准数据集上结合五种先进VPR方法和四种视觉语言模型进行系统评估。
结果显示，该方法相较先进方法平均提升recall@1 13.6%，将误接受率降至12%，同时保持精度高于95%、覆盖率高于75%。
这提升了环境变化和安全关键场景下VPR部署的可靠性。</td></tr>
<tr><td>2026-11-03</td><td>Sparse Anchors for Visual Multi-Session Registration in Changing Environments<br><a href='http://arxiv.org/pdf/2611.05084'>论文</a></td><td>论文面向变化环境下的视觉多会话注册，将新查询会话轨迹对齐到已有参考地图，解决显著视觉与结构变化导致跨会话对应仅部分可用的问题。  
◆提出以稀疏但可靠的绝对位姿锚点结合会话内相对位姿约束，通过鲁棒位姿图优化完成整条查询轨迹的注册。  
◆利用视觉地点识别、局部特征匹配和几何验证生成绝对对齐假设，并用序列一致性剔除不一致假设以保留锚点。  
◆采用高斯特征场上的特征度量对齐对锚点进行细化，提高绝对约束精度。  
◆在HILTI26的15个跨会话实验上验证，1米召回率达94.4%、5米召回率达100.0%，优于独立图像定位和直接SfM几何注册。  
总体贡献是证明即使仅部分查询会话存在可靠跨会话对应，稀疏可靠锚点也能实现准确且完整的轨迹注册。</td></tr>
<tr><td>2026-10-26</td><td>VPR-Space: A Benchmark for Visual Place Recognition in Space Analog Domains<br><a href='http://arxiv.org/pdf/2610.35642'>论文</a> | <a href='https://github.com/rfechner/VPR-Space}$'>代码</a></td><td>论文提出VPR-Space，一个面向地外表面及太空模拟域的视觉地点识别新基准，用于评估VPR在特征贫乏环境中的能力。
◆收集了16个基于太空模拟域现有数据的VPR数据库-查询数据集，覆盖环境、视角变化和光照条件等多类挑战。
◆提出一种面向下游SLAM价值的VPR真值生成方法，利用先进相对位姿估计器集成性能构建GT矩阵，替代固定位姿阈值判定。
◆系统评估了9种先进VPR方法，结果显示现有方法仍有较大提升空间，并为未来研究指明方向。
该工作还公开了数据集预发布版本，为月球或火星等极端环境下的VPR与SLAM研究提供评测基础。</td></tr>
<tr><td>2026-10-12</td><td>Removing the Compute Bottleneck for Event-based Visual Place Recognition with Spiking Neural Networks<br><a href='http://arxiv.org/pdf/2610.16022'>论文</a></td><td>本文针对事件视觉地点识别下游仍采用稠密类帧计算、丢失低延迟优势的问题，提出在普通CPU上数十微秒内完成查询的稀疏脉冲神经网络方案。
◆ 采用加性STDP训练两层SNN，使权重矩阵形成强双峰分布，便于激进幅度剪枝。
◆ 推理时仅读取查询活跃像素对应的剪枝权重，避免稠密计算和无效访存。
◆ 由于存活权重幅度接近均匀，神经元打分简化为匹配突触的整数计数，而非加权求和，从而降低单查询延迟。
◆ 该稀疏计算规模小到可常驻CPU片上高速缓存，支持低延迟执行。
在三个事件VPR基准上，该方法召回超过LENS，延迟降低5.5至6.2倍至数十微秒，并匹配稠密版本和SAD基线召回，同时读取权重少10倍，表明事件输入与学习权重的稀疏性已可用于传统处理器低延迟推理。</td></tr>
<tr><td>2026-10-07</td><td>Fast and Robust Teach-and-Repeat Navigation Using MixVPR Visual Place Recognition*<br><a href='http://arxiv.org/pdf/2610.09631'>论文</a></td><td>本文针对现有深度学习 teach-and-repeat 导航计算量大、实际部署受限的问题，提出了基于 MixVPR 视觉地点识别的新型导航系统。该系统面向长期移动机器人导航，可在非结构化和动态环境中完成定位与重复路径跟踪。  
◆ 将现代视觉地点识别方法 MixVPR 引入 teach-and-repeat 框架，实现快速且鲁棒的视觉定位。  
◆ 在保持与先进系统相当的导航精度和鲁棒性同时，显著降低计算与硬件需求。  
◆ 通过真实室内外环境测试验证了系统的通用性，使其适合多种机器人平台和实际应用。  
实验表明，该系统兼具高精度、强鲁棒性和低部署门槛，为实用化 teach-and-repeat 导航提供了高效方案。</td></tr>
<tr><td>2026-09-28</td><td>MarsLab: A Martian Rover Simulator for Planetary Rover Autonomous Navigation<br><a href='http://arxiv.org/pdf/2609.34702'>论文</a> | <a href='https://kimhoyun-robotair.github.io/MarsLab/'>代码</a></td><td>MarsLab是面向火星车自主导航的开源ROS2原生模拟器，用于在部署前研究非结构化地形、光照变化、大气尘埃和通信受限等条件。  
◆ 它将HiRISE衍生地形与程序化地形结合，并支持岩石、陨石坑、太阳光照和大气尘埃等参数化定制。  
◆ 它在NVIDIA Isaac Sim中运行毅力号级火星车，并通过标准ROS2话题发布RGB、深度、RGB-D点云、LiDAR、IMU、轮式里程计和GT位姿。  
◆ 它提供统一SLAM基准，覆盖不同传感模态、尘埃水平、场景几何和路线长度。  
◆ 它提供VPR基准，在重复火星基地遍历中考察光照与尘埃变化下的地点识别。  
最后，它用共享GT轨迹在同一模拟器中比较轨迹级估计与图像级地点识别，并开源项目页面。</td></tr>
<tr><td>2026-09-23</td><td>Geometry-Conditioned Visual Place Recognition in Natural Environments<br><a href='http://arxiv.org/pdf/2609.27370'>论文</a></td><td>本文提出面向自然环境的视觉地点识别方法，利用几何结构比视觉外观更持久的特性，应对重复植被、稀疏地标和显著视角变化。
◆ 提出Depth-Aware Distillation，用几何基础模型推断几何并条件化视觉基础模型的token表示，且无需深度传感器。
◆ 不把几何作为额外输入模态，而是将图像对齐深度投影到VFM token空间，通过通道式几何条件调制视觉表示。
◆ 设计两阶段教师引导学习，先将几何条件表示锚定到预训练外观空间，再精炼以增强地点判别能力。
在WildCross基准上，DAD将平均跨序列Recall@1从61.41%提升至66.37%，Recall@5从65.86%提升至72.49%，逆序和长期外观变化下增益最大。
结果表明，GFM派生几何能在外观不可靠时为VPR提供持久的结构先验。</td></tr>
<tr><td>2026-09-22</td><td>TM-APR: Thermal Temporal-Memory Localization via Analytic Online Adaptation<br><a href='http://arxiv.org/pdf/2609.26766'>论文</a></td><td>本文提出TM-APR，面向热视觉位置识别实现鲁棒域不变地点识别与在线自适应定位。
◆ 首次将解析类增量学习ACIL与域不变VPR结合，发现无梯度矩阵更新可构成优于传统微调的强基线。
◆ 建立ACIL与现代控制理论的代数等价关系，突破其线性假设对极端非线性热波动的脆弱性。
◆ 将无迹传播U-ACIL、高斯混合划分GMM-ACIL与极小极大H∞优化H∞-ACIL直接嵌入ACIL更新循环。
◆ 保证O(1)闭式矩阵更新并绕过反向传播，使在线学习延迟严格低于传感器采集间隔。
该框架消除实时SLAM轨迹跳变，为热VPR在线部署提供高效、鲁棒的新范式。</td></tr>
<tr><td>2026-09-22</td><td>Route-MHT: Multimodal Transformer Guardrails for Thermal Visual Place Recognition<br><a href='http://arxiv.org/pdf/2607.04745'>论文</a></td><td>本文针对热红外视觉位置识别（TIR-VPR）在分布外条件下产生的过度自信强制匹配失败问题，提出了一种名为轨迹锚定优化（TAO）的新型后端处理方法。TAO将传统多假设跟踪（MHT）中指数级复杂度的并行轨迹评估问题，转化为批量化SE(2) Procrustes对齐问题，通过张量级向量化与单次调用的批量SVD计算，绕开动态树扩展过程，实现了严格的每帧O(KN)实时性能。在零泄漏评估协议下，论文揭示了一个关键发现：在5米以下的微观尺度，由于局部视觉歧义性，被动几何后端无法数学分离度量定位误差与连贯性幻觉；而在宏观尺度上，K=100条分散假设会打破滑动窗口内的刚性时序共视约束，使联合优化残差急剧上升。TAO由此构建了一个10米的宏观收敛盆地，能够可靠地隔离灾难性拓扑断裂并抑制关键误接受。

◆ 提出TAO框架，将多假设跟踪的组合爆炸问题转化为批量化SE(2) Procrustes对齐，实现O(KN)严格实时的每帧执行复杂度。
◆ 揭示了5米微观尺度下几何一致性的固有盲区，明确界定10米宏观收敛盆地为幻觉检测的有效工作区间。
◆ 在零泄漏评估协议下，证明了多视图几何一致性可作为高效的失效安全滤波器，有效抑制过自信的误匹配。</td></tr>
<tr><td>2026-09-18</td><td>Multi-viewpoint Geo-localization with Event Cameras<br><a href='http://arxiv.org/pdf/2609.21219'>论文</a> | <a href='https://github.com/AdamDHines/megaevent'>代码</a></td><td>本文提出MegaEvent，一个面向多视角变化的事件相机视觉位置识别系统，旨在解决事件定位器视角鲁棒性不足与相关数据集稀缺问题。
◆ 将五个大规模带地理标签的帧式定位数据集通过Image-to-Event转换为合成事件流，用于预训练事件ViT骨干的微调。
◆ 采用多损失函数训练，使MegaEvent学习对视角变化鲁棒的场所识别特征。
◆ 提出Springfield-Event-VPR数据集，包含3.7km步行路线、三种相机朝向，总计11.1km，用于挑战多视角定位。
◆ 在三个事件定位数据集上取得平均82% Recall@1，领先次优事件方法20个召回点，并优于帧式VPR直接用于事件帧8至26个召回点；在新数据集上领先最强基线9个召回点。
代码已开源。</td></tr>
<tr><td>2026-09-15</td><td>HuMemSLAM: Efficient Human-Inspired Semantic Place Recognition for Robust Visual SLAM<br><a href='http://arxiv.org/pdf/2609.17168'>论文</a></td><td>本文提出 HuMemSLAM，将受人类记忆与感知启发的语义地点识别方法 HuMem-VPR 集成到 ORB-SLAM3，以增强视觉 SLAM 在感知歧义和感知变化下的鲁棒性。
◆ 提出 HuMem-VPR，利用自下而上感知证据与自上而下上下文推理的双向关系，实现高层地点理解。
◆ 将 HuMem-VPR 与 ORB-SLAM3 结合为 HuMemSLAM，面向实时部署同时追求高检索精度和低延迟。
◆ 在真实图像基准上取得最高聚合检索精度，在 CARLA 基准上保持竞争力，延迟约为所评估 SOTA VPR 方法的二到三分之一。
◆ 在多个数据集族和在线实验中，HuMemSLAM 较 ORB-SLAM3 原生检索显著提升 integrated Recall@1，并减少提交给几何后端的候选提议。
总体而言，该方法在鲁棒性、精度与效率之间取得了良好平衡。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='几何退化与可观测性'>几何退化与可观测性</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-05</td><td>Diffraction effects in a light-pulse atom interferometer<br><a href='http://arxiv.org/pdf/2612.08786'>论文</a></td><td>论文面向标量场暗能量搜索的原子干涉仪，数值模拟激光经孔径的衍射并评估其对干涉相位的影响。  
◆针对远场Fraunhofer和近场Fresnel近似均不适用，提出超越近轴近似的数值衍射计算方法。  
◆通过原子轨迹揭示波前像差与非均匀AC Stark频移会引入干涉仪相位系统偏移。  
模拟结果与实验观测效应一致，表明精确建模衍射对原子干涉仪系统误差控制至关重要。  
该工作为暗能量搜索中的衍射系统效应提供了可验证的建模路径。  
所提方法和结论也可推广至近表面物理、引力波探测和惯性导航等原子干涉应用。</td></tr>
<tr><td>2026-12-04</td><td>AnyAmber++: Diffusion Filtering with Recurrent Conditioning for Versatile Anonymous Bearing and Range based Localization<br><a href='http://arxiv.org/pdf/2612.06974'>论文</a></td><td>论文提出AnyAmber++，一个面向无初始位姿的单机器人绝对定位与多机器人相对定位的统一扩散滤波器，融合测距、里程计和可选匿名方位。
◆ 以条件扩散表示非高斯定位信念，并用循环上下文保留观测窗口外证据，引导位姿从噪声中生成。
◆ 构建类型化时序图支持跨配置预训练，将位姿估计与匿名方位关联耦合学习。
◆ 设计几何引导采样，提升位姿估计的空间与时间一致性。
◆ 在同一框架下统一处理绝对/相对定位及匿名方位关联，降低对先验初始位姿和已知关联的依赖。
实验表明，每目标场景仅用一条轨迹微调后，其跨任务平均位置与旋转RMSE最低，并支持零样本定位及冻结预训练估计器的闭环目标调节与协同运动。</td></tr>
<tr><td>2026-12-04</td><td>EventGS-SLAM: Event-Guided RGB-D Gaussian Splatting SLAM under Motion Blur and Low Illumination<br><a href='http://arxiv.org/pdf/2612.06921'>论文</a></td><td>提出EventGS-SLAM，一种事件引导的RGB-D高斯SLAM系统，用于应对运动模糊和低照度下的跟踪与建图退化。
◆ 设计自适应事件—图像重建网络估计潜在亮度，并将其作为跟踪与建图的共享结构观测。
◆ 高斯建图解耦亮度与色度监督：重建亮度监督渲染亮度，RGB提供色度，深度约束几何。
◆ 采用事件引导训练的基础模型跟踪网络，以学习式跨视角预测估计相机运动，并用像素级亮度、色度和深度残差对活动高斯子图细化。
◆ 构建增量帧级位姿图，融合顺序里程计、多基线约束和跨子图回环，并在轨迹校正后重搜、重验回环候选。
◆ 校正后的帧位姿驱动各子图内高斯重优化，将轨迹修正传播至局部地图结构而非仅刚性调整子图位置；实验验证其轨迹精度和稠密重建质量优于对比基线。</td></tr>
<tr><td>2026-12-03</td><td>OmniSVIn: Omnidirectional Underwater Visual-Inertial SLAM<br><a href='http://arxiv.org/pdf/2612.06509'>论文</a></td><td>本文提出OmniSVIn，据称首个全向水下视觉惯性SLAM系统，面向低能见度、浑浊、色偏、动态光照和纹理不足等挑战。
◆采用双球模型直接处理双对置鱼眼动作相机原始图像，保持360度覆盖且无需重映射或视场损失。
◆引入延迟地标提升与有限地标保留机制，提升不确定水下观测中的地标持续性和鲁棒性。
◆设计对置鱼眼跟踪、关键帧选择策略及跨相机回环，利用互补视野实现稳定跟踪与全周围重访，提高全局地图一致性。
◆发布OmniAqua，首个水下全向视觉惯性SLAM数据集，包含数小时级洞穴和沉船挑战序列。
在OmniAqua上系统保持不间断跟踪并输出全局一致轨迹与地标地图，证明紧凑轻量低成本全向动作相机可实现鲁棒水下SLAM。</td></tr>
<tr><td>2026-12-03</td><td>Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes<br><a href='http://arxiv.org/pdf/2612.06255'>论文</a></td><td>论文针对弱纹理和几何退化场景中3DGS SLAM相机跟踪不可靠，以及Hessian只反映约束强度而非可靠性、残差相关时易过度自信的问题，提出CR-GS SLAM。
◆构建联合跟踪器，以Gauss-Newton联合优化鲁棒G-ICP残差、地图到帧光度项和恒速运动先验。
◆不直接信任各项Hessian，而用图像块上的cluster-robust sandwich估计器校正信息矩阵，降低相关残差影响方向的置信度。
◆通过配准估计与运动先验间的innovation检验处理全帧共享误差，使各信息源按估计的方向可靠性贡献约束。
在TUM RGB-D和OpenLORIS上，该方法在无结构及自相似环境中降低ATE RMSE，OpenLORIS走廊较GS-ICP SLAM和Spectral GS-SLAM分别最多降69%和21%，ANEES约降2.3倍，并在笔记本GPU上达27 FPS。</td></tr>
<tr><td>2026-12-03</td><td>CoKIO: Command-Conditioned Kinematic-Inertial Odometry with Visual Fusion for Quadruped Robots<br><a href='http://arxiv.org/pdf/2612.04854'>论文</a></td><td>论文提出CoKIO，一种面向四足机器人的命令条件运动学-惯性里程计框架，用于在接触不可靠和视觉退化条件下提升定位可靠性。
◆将运动命令积分提供的度量平移先验与陀螺仪积分提供的旋转先验结合，并利用学习到的残差修正执行相关偏差。
◆设计循环网络以关节观测和近期运动历史为条件递归修正，逐步组合完整6自由度轨迹。
◆把CoKIO的相对平移和旋转估计构建为视觉束调整中的运动因子，为单目尺度提供锚定并补充约束以降低VO和VIO漂移。
在GrandTour和Go2上取得先进KIO性能，且与VO、VIO后端融合显著提升轨迹精度。</td></tr>
<tr><td>2026-12-02</td><td>VIStream: Visual-Inertial Fusion with Streaming 3D Model for Robust Tracking and Dense Reconstruction<br><a href='http://arxiv.org/pdf/2612.04142'>论文</a> | <a href='https://rcl-robotics.github.io/VIStream/'>代码</a></td><td>VIStream提出一种将流式三维模型与视觉惯性估计器紧耦合的系统，用于鲁棒位姿估计和实时度量尺度稠密重建。
◆ 设计无特征视觉惯性初始化方法，在短观测窗口内从预测几何与惯性测量稳健估计最小初始状态。
◆ 引入模型派生因子，在统一图优化框架中紧融合模型预测与传感器测量。
◆ 提出由共享几何对齐和逐帧深度尺度组成的模型自适应参数，以应对模型预测漂移与尺度变化。
◆ 采用混合关键帧架构与异步CPU-GPU执行，实现估计与流式模型推理并行实时运行。
实验表明其在室内外、多运动模式及视觉退化条件下均具准确里程计和精细度量重建，Oxford Spires ATE降13%，KITTI-360平均相对平移误差降32%，10cm稠密重建F1由0.16升至0.45，UMA-VI退化场景成功率最高。</td></tr>
<tr><td>2026-12-02</td><td>Inverse Density Weighting for Degeneracy-Robust Point Cloud Registration in Information Imbalance Scenarios<br><a href='http://arxiv.org/pdf/2612.03804'>论文</a></td><td>在结构化环境中，各向异性表面法向分布会使点面配准的信息矩阵病态，密集方向压过稀疏弱方向，本文据此提出逆密度加权IDW。IDW通过双向软投票估计水平法向密度，并以归一化逆密度权重重新平衡方向贡献，无需辅助传感器或额外几何约束，同时直接作用于点面信息度量，统一了最小二乘优化IDW-LIO-O与信息形式滤波IDW-LIO-F，并为后者设计子体素统计法向估计器以稳定方向密度估计。
◆ 提出逆密度加权机制，用双向软投票和归一化逆密度权重缓解信息失衡导致的退化。
◆ 在点面信息度量上统一优化式与滤波式两种配准实现。
◆ 设计子体素统计法向估计器，提升滤波实现中方向密度估计的稳定性。
16个公开及自采序列实验表明，在弱方向仍有稀疏非零支撑时，该方法改善水平信息条件与轨迹精度，并在平衡场景保持精度和实时性。</td></tr>
<tr><td>2026-12-02</td><td>GyroViBA: Gyroscope-Guided Correspondence and Differentiable Bundle Adjustment for Visual Odometry<br><a href='http://arxiv.org/pdf/2612.03749'>论文</a></td><td>本文提出GyroViBA，一种陀螺仪引导的自监督视觉里程计框架，利用互补旋转信息应对剧烈旋转和运动模糊导致的视觉观测丢失问题。
◆前端将陀螺仪帧间旋转投影到图像平面预测特征位置，并用视觉匹配细化，以提升模糊条件下的特征对应。
◆利用预测残差和传播的陀螺仪不确定性自适应调整搜索半径、图像金字塔和图像块大小。
◆后端通过可微BA联合优化陀螺仪旋转约束与视觉重投影因子，使几何梯度无需真值位姿或对应标注即可监督特征学习。
在UZH-FPV和VCU-RVI Motion上，该方法显著降低ATE和ARE，并在自采GoPro序列上验证了高角运动下陀螺仪辅助对应预测与旋转约束学习的有效性。</td></tr>
<tr><td>2026-12-02</td><td>AdaVGGT: Self-Supervised Test-Time Adaptation of VGGT<br><a href='http://arxiv.org/pdf/2612.03732'>论文</a> | <a href='https://github.com/shaoyaoqw/AdaVGGT'>代码</a></td><td>AdaVGGT提出一种面向VGGT的自监督在线测试时适配方法，在不改动预训练主干的情况下提升视频三维重建精度与一致性。
◆ 冻结VGGT骨干，仅在推理时联合优化深度头与相机位姿头中的轻量LoRA参数，实现场景特定在线适配。
◆ 直接以输入视频的多视角光度重投影和跨帧深度一致性作为自监督信号，无需离线训练、辅助数据集或外部光流。
◆ 针对长视频按时间顺序处理重叠片段，并跨片段传递适配参数与优化器动量，保持长期一致性。
◆ 在五类真实与合成视频基准上稳定改善相机跟踪和深度估计，KITTI Odometry跟踪误差从18.09米降至6.15米（降66%），优于经典vSLAM与现有测试时优化方法。</td></tr>
<tr><td>2026-12-02</td><td>DALIO: Degeneracy-Aware, Efficient LiDAR-Inertial Odometry with Adaptive Multi-Resolution Mapping<br><a href='http://arxiv.org/pdf/2611.40511'>论文</a></td><td>DALIO提出一种退化感知且高效的多分辨率LiDAR-惯性里程计框架，旨在复杂环境中实现鲁棒定位并显著降低计算复杂度。◆ 引入退化感知批选择模块，根据实时环境约束评估动态调整扫描配准所用点数，体现“按需计算”思想。◆ 设计退化抑制方法，过滤弱约束方向测量影响，避免退化模式噪声污染状态更新并提升估计稳定性。◆ 提出MultiMap自适应多分辨率建图策略，在保留关键原始点数据的同时选择性细化地图分辨率，降低内存并兼顾大小尺度定位。在公开数据集、多种无人机平台和资源受限嵌入式系统上的实验表明，DALIO保持有竞争力精度，相较FAST-LIO2运行时间最多降低68%，并在多种硬件上保持实时性能。</td></tr>
<tr><td>2026-12-01</td><td>RACE: Real-Time Adaptive Camera Calibration via Control Theory<br><a href='http://arxiv.org/pdf/2612.02807'>论文</a></td><td>本文提出RACE，一个基于控制理论、直接从流式视觉观测连续在线标定相机内参的框架，用于应对热效应、机械扰动、变焦对焦及出厂标定误差导致的内参漂移。
◆ 将在线相机标定建模为自适应估计问题，设计Lyapunov稳定的自适应更新律，在已知几何、无噪声和持续激励条件下保证全局指数收敛并恢复真实参数。
◆ 无需训练数据、Bundle Adjustment或微调，区别于批优化、启发式自标定和学习型方法，可直接处理流式数据实现实时在线校准。
◆ 将RACE与ORB-SLAM3耦合为RACE+VSLAM系统，并用小增益输入输出分析刻画耦合系统稳定性。
在仿真及EuRoC、TUM RGB-D、EuRoC-Raw等公开基准上验证了快速收敛、对内在参数漂移的鲁棒性和持续实时校准能力。
在EuRoC上，相比基线，初始扰动下中位ATE最多降低23.58%，飞行中扰动下最多降低47.18%，展示长期自主运行无需人工重标定的潜力。</td></tr>
<tr><td>2026-12-01</td><td>PhysMap: Online Gaussian Splatting Mapping of Physical Parameters for Interactive Scenes<br><a href='http://arxiv.org/pdf/2612.01495'>论文</a> | <a href='https://github.com/Lab-of-AI-and-Robotics/PhysMap'>代码</a></td><td>PhysMap是一种在线高斯泼溅SLAM系统，可在建图同时估计场景中每个物体的密度、杨氏模量和泊松比，使在线三维地图不仅能回答开放词汇查询，还能支持交互响应预测。
◆ 它利用同时服务开放词汇查询的DINOv3特征逐物体估计物理参数，并为外观估计附加标准差、与识别类别的先验融合，从而在模糊和局部视角下保持可靠。
◆ 它将交互测得的物理值视为像相机帧一样的地图观测，通过高斯过程传播到相似物体，并由该过程选择下一个待测物体。
◆ 它把物理参数估计嵌入在线SLAM流程，在保持底层跟踪精度最高15 FPS的同时实现每场景2秒内完成物理建图。
在Replica和ScanNet上，其密度误差比外观方法降低一半以上、刚度误差至少降低20%，速度显著快于26秒至70分钟的对比方法，并在ABO-500和真实称重物体上取得最低质量误差；每场景仅测3个GP选择物体即可使其余物体密度和刚度误差再降25%以上。</td></tr>
<tr><td>2026-11-30</td><td>Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking<br><a href='http://arxiv.org/pdf/2611.40248'>论文</a></td><td>论文提出Holosoma-Tracker，一个面向Unitree G1人形机器人的开放、可复现、可部署全身运动跟踪器。  
◆ 开放：仅用五个公开数据集约850小时运动数据训练，并公开代码、检查点和评估协议。  
◆ 可复现：以单一固定协议在相同条件下评测自身跟踪器和九个已发布基线。  
◆ 可部署：在真实机器人上开展动捕和跨操作者、跨任务遥操作实验，Holosoma-Local实现高吞吐、高成功率遥操作。  
◆ 全局增强：Holosoma-Global引入机器人世界位姿，在硬件上将根漂移用动捕降低约10倍、用激光惯性里程计降低约5倍。  
其训练配方具有通用性，除PPO外还可训练FastSAC和基于世界模型的SuperMimic。</td></tr>
<tr><td>2026-11-28</td><td>Subterra: An Open-Source Validated Benchmark for GNSS-Denied Tunnel Navigation<br><a href='http://arxiv.org/pdf/2611.38817'>论文</a></td><td>本文提出Subterra，一个面向GNSS拒止隧道导航的开源、经真实数据验证的基准环境，核心贡献在于让基准难度继承真实隧道几何而非人工设计。

◆ 基于GEODE真实LiDAR重建351米扫掠隧道，并发布为MuJoCo环境与Gymnasium兼容POMDP接口。
◆ 集成带噪平面LiDAR、漂移里程计和Unitree B2四足机器人，形成可学习的退化观测导航任务。
◆ 提供可复现的18类199项指标评测套件，重建全局保真度达97.1%，合成LiDAR表面对真实参考误差仅2.46厘米。
◆ 用PPO端到端训练在五个随机种子上取得90.02%±0.01%平均滚动覆盖率，验证基准虽难但可学习。</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='气压辅助导航与高度估计'>气压辅助导航与高度估计</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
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
<tr><td>2026-11-04</td><td>Reflection-Robust Stereo Visual-Inertial Odometry via Kalman-Filtered Ground-Height Estimation<br><a href='http://arxiv.org/pdf/2611.05938'>论文</a></td><td>本文提出一种面向特征法双目视觉惯性里程计的轻量级反射感知前端，核心是在不抑制全部地面特征的前提下，实时估计地面高度并仅剔除推断三维位置低于该高度的特征候选。
◆ 利用地面区域掩码将验证限制在易反射区域，避免对非反射区域特征的过度干预。
◆ 结合双目高度不确定性与位姿不确定性构造帧级地面高度测量，为高度估计提供可靠观测。
◆ 采用带归一化新息平方门控的标量卡尔曼滤波，获得稳定且能应对实际地面高度变化的高度估计。
◆ 设计不确定性感知的安全裕度，实现选择性剔除地下虚拟特征，在反射抑制与有效特征保留间取得平衡。
真实反射地板室内序列实验表明，该方法在反射主导环境中总体提升轨迹精度，同时保持地面高度估计准确并能从地面高度变化中恢复。</td></tr>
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

<h2 id='archive'>归档</h2>

> [点击查看所有历史论文归档](./docs/archive.md)


<h2>GitHub 实验室仓库监控</h2>

<h3>HKU-MARS (港大火星实验室)</h3>

<div class="table-container">
<table>
<thead><tr><th>项目</th><th>Stars</th><th>简介</th></tr></thead>
<tbody>
<tr><td><a href='https://github.com/hku-mars/FAST_LIO'>FAST_LIO</a></td><td>5452</td><td>A computationally efficient and robust LiDAR-inert</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO2'>FAST-LIVO2</a></td><td>4951</td><td>FAST-LIVO2: Fast, Direct LiDAR-Inertial-Visual Odo</td></tr>
<tr><td><a href='https://github.com/hku-mars/r3live'>r3live</a></td><td>2498</td><td>A Robust, Real-time, RGB-colored, LiDAR-Inertial-V</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO'>FAST-LIVO</a></td><td>1667</td><td>A Fast and Tightly-coupled Sparse-Direct LiDAR-Ine</td></tr>
<tr><td><a href='https://github.com/hku-mars/loam_livox'>loam_livox</a></td><td>1634</td><td>A robust LiDAR Odometry and Mapping (LOAM) package</td></tr>
<tr><td><a href='https://github.com/hku-mars/LiDAR_IMU_Init'>LiDAR_IMU_Init</a></td><td>1553</td><td>[IROS2022] Robust Real-time LiDAR-inertial Initial</td></tr>
<tr><td><a href='https://github.com/hku-mars/Point-LIO'>Point-LIO</a></td><td>1400</td><td>Point-LIO</td></tr>
<tr><td><a href='https://github.com/hku-mars/livox_camera_calib'>livox_camera_calib</a></td><td>1326</td><td>This repository is used for automatic calibration </td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-Calib'>FAST-Calib</a></td><td>1161</td><td>A Handy Extrinsic Calibration Tool for LiDAR-camer</td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER'>SUPER</a></td><td>1136</td><td>SUPER</td></tr>
<tr><td><a href='https://github.com/hku-mars/BALM'>BALM</a></td><td>959</td><td>An efficient and consistent bundle adjustment for </td></tr>
<tr><td><a href='https://github.com/hku-mars/ikd-Tree'>ikd-Tree</a></td><td>822</td><td>This repository provides implementation of an incr</td></tr>
<tr><td><a href='https://github.com/hku-mars/r2live'>r2live</a></td><td>788</td><td>R2LIVE: A Robust, Real-time, LiDAR-Inertial-Visual</td></tr>
<tr><td><a href='https://github.com/hku-mars/STD'>STD</a></td><td>753</td><td>A 3D point cloud descriptor for place recognition</td></tr>
<tr><td><a href='https://github.com/hku-mars/ImMesh'>ImMesh</a></td><td>749</td><td>ImMesh: An Immediate LiDAR Localization and Meshin</td></tr>
<tr><td><a href='https://github.com/hku-mars/VoxelMap'>VoxelMap</a></td><td>739</td><td>一种高效的概率自适应体素映射方法，用于激光雷达里程计，提升定位精度和效率。</td></tr>
<tr><td><a href='https://github.com/hku-mars/Voxel-SLAM'>Voxel-SLAM</a></td><td>712</td><td>Voxel-SLAM</td></tr>
<tr><td><a href='https://github.com/hku-mars/M-detector'>M-detector</a></td><td>684</td><td>M-detector</td></tr>
<tr><td><a href='https://github.com/hku-mars/mlcc'>mlcc</a></td><td>643</td><td>Fast and Accurate Extrinsic Calibration for Multip</td></tr>
<tr><td><a href='https://github.com/hku-mars/ROG-Map'>ROG-Map</a></td><td>640</td><td>ROG-Map</td></tr>
<tr><td><a href='https://github.com/hku-mars/HBA'>HBA</a></td><td>631</td><td>[RAL 2023] A globally consistent LiDAR map optimiz</td></tr>
<tr><td><a href='https://github.com/hku-mars/MARSIM'>MARSIM</a></td><td>603</td><td>MARSIM是一款轻量级、点云逼真的LiDAR无人机模拟器。</td></tr>
<tr><td><a href='https://github.com/hku-mars/IKFoM'>IKFoM</a></td><td>573</td><td>A computationally efficient and convenient toolkit</td></tr>
<tr><td><a href='https://github.com/hku-mars/GS-SDF'>GS-SDF</a></td><td>552</td><td>[IROS 2025] LiDAR-Augmented Gaussian Splatting and</td></tr>
<tr><td><a href='https://github.com/hku-mars/LTAOM'>LTAOM</a></td><td>519</td><td>LTAOM</td></tr>
<tr><td><a href='https://github.com/hku-mars/LIV_handhold_2'>LIV_handhold_2</a></td><td>493</td><td>LIV-Eye: A Low-Cost LiDAR-Inertial-Visual Fusion 3</td></tr>
<tr><td><a href='https://github.com/hku-mars/Swarm-LIO2'>Swarm-LIO2</a></td><td>474</td><td>[T-RO 24] Swarm-LIO2: Decentralized, Efficient LiD</td></tr>
<tr><td><a href='https://github.com/hku-mars/btc_descriptor'>btc_descriptor</a></td><td>380</td><td>btc_descriptor</td></tr>
<tr><td><a href='https://github.com/hku-mars/D-Map'>D-Map</a></td><td>351</td><td>D-Map provides an efficient occupancy mapping appr</td></tr>
<tr><td><a href='https://github.com/hku-mars/UMI-3D'>UMI-3D</a></td><td>283</td><td>UMI-3D SLAM and Data Processing Pipeline: https://</td></tr>
<tr><td><a href='https://github.com/hku-mars/M2Mapping'>M2Mapping</a></td><td>275</td><td>[ICRA 2025] Neural Surface Reconstruction and Rend</td></tr>
<tr><td><a href='https://github.com/hku-mars/IPC'>IPC</a></td><td>259</td><td>Integrated Planning and Control for Quadrotor Navi</td></tr>
<tr><td><a href='https://github.com/hku-mars/SLAM-HKU-MaRS-LAB'>SLAM-HKU-MaRS-LAB</a></td><td>246</td><td>In this repository, we present our research works </td></tr>
<tr><td><a href='https://github.com/hku-mars/DALIO'>DALIO</a></td><td>243</td><td>Degeneracy-Aware, Efficient LiDAR-Inertial Odometr</td></tr>
<tr><td><a href='https://github.com/hku-mars/SUPER-Hardware'>SUPER-Hardware</a></td><td>236</td><td>SUPER-Hardware</td></tr>
<tr><td><a href='https://github.com/hku-mars/dyn_small_obs_avoidance'>dyn_small_obs_avoidance</a></td><td>231</td><td>dyn_small_obs_avoidance</td></tr>
<tr><td><a href='https://github.com/hku-mars/BDM'>BDM</a></td><td>231</td><td>Memory-Efficient Boundary Map for Large-Scale Occu</td></tr>
<tr><td><a href='https://github.com/hku-mars/decentralized_loam'>decentralized_loam</a></td><td>223</td><td>decentralized_loam</td></tr>
<tr><td><a href='https://github.com/hku-mars/LAMM'>LAMM</a></td><td>218</td><td>LAMM</td></tr>
<tr><td><a href='https://github.com/hku-mars/iBTC'>iBTC</a></td><td>157</td><td>iBTC</td></tr>
<tr><td><a href='https://github.com/hku-mars/PULSAR'>PULSAR</a></td><td>149</td><td>PULSAR</td></tr>
<tr><td><a href='https://github.com/hku-mars/FAST-LIVO-RS'>FAST-LIVO-RS</a></td><td>136</td><td>FAST-LIVO-RS 是一种考虑卷帘快门效应的激光雷达-惯性-视觉里程计系统。</td></tr>
<tr><td><a href='https://github.com/hku-mars/LiDAR-UAV-Autonomy'>LiDAR-UAV-Autonomy</a></td><td>123</td><td>LiDAR-UAV-Autonomy</td></tr>
</tbody>
</table>
</div>

<h3>ETH-ASL (苏黎世自主系统实验室)</h3>

<div class="table-container">
<table>
<thead><tr><th>项目</th><th>Stars</th><th>简介</th></tr></thead>
<tbody>
<tr><td><a href='https://github.com/ethz-asl/maplab'>maplab</a></td><td>2899</td><td>A Modular and Multi-Modal Mapping Framework</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxblox'>voxblox</a></td><td>1694</td><td>A library for flexible voxel-based mapping, mainly</td></tr>
<tr><td><a href='https://github.com/ethz-asl/okvis'>okvis</a></td><td>1377</td><td>OKVIS: Open Keyframe-based Visual-Inertial SLAM.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/segmap'>segmap</a></td><td>1099</td><td>A map representation based on 3D segments </td></tr>
<tr><td><a href='https://github.com/ethz-asl/lidar_align'>lidar_align</a></td><td>1069</td><td>A simple method for finding the extrinsic calibrat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hfnet'>hfnet</a></td><td>890</td><td>From Coarse to Fine: Robust Hierarchical Localizat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_active_3d_planning'>mav_active_3d_planning</a></td><td>715</td><td>Modular framework for online informative path plan</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_trajectory_generation'>mav_trajectory_generation</a></td><td>675</td><td>Polynomial trajectory generation and optimization,</td></tr>
<tr><td><a href='https://github.com/ethz-asl/polygon_coverage_planning'>polygon_coverage_planning</a></td><td>671</td><td>Coverage planning in general polygons with holes.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/dynablox'>dynablox</a></td><td>625</td><td>Real-time detection of diverse dynamic objects in </td></tr>
<tr><td><a href='https://github.com/ethz-asl/aerial_mapper'>aerial_mapper</a></td><td>623</td><td>Real-time Dense Point Cloud, Digital Surface Map (</td></tr>
<tr><td><a href='https://github.com/ethz-asl/wavemap'>wavemap</a></td><td>585</td><td>Fast, efficient and accurate multi-resolution, mul</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_voxblox_planning'>mav_voxblox_planning</a></td><td>579</td><td>MAV planning tools using voxblox as the map repres</td></tr>
<tr><td><a href='https://github.com/ethz-asl/robust_point_cloud_registration'>robust_point_cloud_registration</a></td><td>571</td><td>Robust Point Cloud Registration Using Iterative Pr</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxgraph'>voxgraph</a></td><td>557</td><td>Voxblox-based Pose graph optimization</td></tr>
<tr><td><a href='https://github.com/ethz-asl/COIN-LIO'>COIN-LIO</a></td><td>528</td><td>🪙 COIN-LIO: Complementary Intensity-Augmented LiDA</td></tr>
<tr><td><a href='https://github.com/ethz-asl/hand_eye_calibration'>hand_eye_calibration</a></td><td>520</td><td>Python tools to perform time-synchronization and h</td></tr>
<tr><td><a href='https://github.com/ethz-asl/voxblox-plusplus'>voxblox-plusplus</a></td><td>466</td><td>A volumetric object-level semantic mapping framewo</td></tr>
<tr><td><a href='https://github.com/ethz-asl/mav_control_rw'>mav_control_rw</a></td><td>460</td><td>Control strategies for rotary wing Micro Aerial Ve</td></tr>
<tr><td><a href='https://github.com/ethz-asl/nbvplanner'>nbvplanner</a></td><td>456</td><td>A real-time capable exploration and inspection pat</td></tr>
<tr><td><a href='https://github.com/ethz-asl/BIEVR-LIO'>BIEVR-LIO</a></td><td>370</td><td>[RSS 2026] 🦫 BIEVR-LIO: Robust LiDAR-Inertial Odom</td></tr>
<tr><td><a href='https://github.com/ethz-asl/panoptic_mapping'>panoptic_mapping</a></td><td>334</td><td>A flexible submap-based framework towards spatio-t</td></tr>
<tr><td><a href='https://github.com/ethz-asl/vgn'>vgn</a></td><td>312</td><td>Real-time 6 DOF grasp detection in clutter.</td></tr>
<tr><td><a href='https://github.com/ethz-asl/okvis_ros'>okvis_ros</a></td><td>307</td><td>OKVIS: Open Keyframe-based Visual-Inertial SLAM (R</td></tr>
<tr><td><a href='https://github.com/ethz-asl/versavis'>versavis</a></td><td>294</td><td>An Open Versatile Multi-Camera Visual-Inertial Sen</td></tr>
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
> 更新于: 2026.12.08
