# Sensor Calibration

[← 全部分组](../archive.md) · 共 **153** 篇

<details>
<summary><strong>展开本组摘要</strong> · 153 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.16100">DebrisBench: Evaluating and Improving Robotic Grasping and Sorting of Construction and Demolition Waste</a><p>论文提出DebrisBench，用于系统评估机器人对建筑与拆除垃圾的抓取、材料识别和分拣能力，覆盖1400个留出仿真场景、真实照片识别及识别误差注入的分拣测试。实验表明零样本视觉语言模型识别单件最高77.5%、堆叠场景66.4%，而面向规则物体的抓取规划器在垃圾堆上明显失效，最优仅约88.1%，远低于上抓取oracle的96.8%。为此，作者提出一种面向深度抓取规划器的改进方法，结合失败尝试记忆、仿真训练的成功预测网络，并从抓取中推断吸盘摩擦与手眼标定误差。<br>
◆构建了首个同时评估桌面尺度垃圾堆抓取、真实图像材料识别和误差传播分拣的基准，揭示了现有视觉语言模型与抓取规划器在建筑垃圾场景中的显著性能缺口。<br>
◆提出失败记忆、仿真成功预测网络与摩擦/标定误差在线推断相结合的抓取改进框架，可拒绝高风险抓取并显著提升清除率与成功率。<br>
该方法将清除率从84.8%提升至94.3%，加入预测网络后达95.6%，拒绝可能失败抓取时以98%成功率清除90.9%，在真实Franka Research 3机械臂上清除84件中的83件。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14551">Rig Attention: Training-Free Multi-Camera Video Generation</a><p>论文针对文本到视频扩散模型缺乏多相机机位概念、分别生成导致场景不相关的问题，提出免训练的多相机视频生成机制Rig Attention（RigAttn）。<br>
◆ 将相机标定作为生成输入，使每个相机运行独立的冻结模型副本，并在自注意力中读取邻接相机的token。<br>
◆ 将邻接相机token的RoPE位置重映射到本相机视框内对应射线落点，并越过边界延续，避免共享位置造成的视图复制。<br>
◆ 每个视图保持全分辨率及独立提示或条件，即使相机间无共享像素也能组成同一场景。<br>
实验表明RigAttn是唯一在保持接近骨干模型单视图质量的同时连接各视图的方法，在指标和用户研究中总体排名第一。<br>
在nuScenes上，它以最低跨视图误差（MEt3R 0.306）优于测试的汽车生成器并具竞争力保真度，且机制可迁移到文本到图像和文本到音频。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14342">RayWrist: Geometry-Guided Wrist-Token Completion for Frozen Vision-Language-Action Models</a><p>RayWrist提出一种几何引导的适配器，在冻结预训练视觉编码器和策略的前提下补全缺失的手腕特征，从而缓解VLA部署时手腕视角不可用的问题。<br>
◆ 利用机器人相机几何选择以工具为中心的裁剪，并将局部交互线索组织到工具坐标系网格中。<br>
◆ 设计学习式读出模块，沿手腕相机射线聚合空间证据，以补全策略原生的wrist tokens。<br>
◆ 保持预训练权重不变，仅按需启用适配器，使同一策略可同时处理完整视角和缺失手腕视角。<br>
训练时引入全视角条件对齐；在LIBERO无手腕RGB下，RayWrist对π0.5和GR00T N1.7分别超过原生微调7.7和5.15个百分点，并在RoboTwin 2.0、双臂真实机器人上验证有效性，联合训练还改善了RoboCasa仅头相机学习。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12579">Spatiotemporal Synchronisation of an Onboard Multisensor System for Railway Perception and Mapping</a><p>本文提出面向铁路感知与建图的机车载多传感器系统，将相机、LiDAR、惯导与导航数据按时间戳关联并统一到Livox Avia坐标系。<br>
◆ 利用PTP将相机和LiDAR时钟同步至GNSS时间基准，并将独立计时的导航单元时间戳转换为UTC以实现数据关联。<br>
◆ 采用机械臂棋盘格标定相机内参、扫描匹配对齐双LiDAR，并以标准轨距约束LiDAR-相机初始外参。<br>
◆ 提出仅165万参数的LightCalibNet，通过多尺度跨模态匹配与置信加权几何优化精化外参。<br>
◆ 在KITTI和OSDaR23上验证大初始扰动下的鲁棒性，三轴平均绝对平移误差分别为0.57 cm和1.72 cm，三相对欧拉角平均绝对误差为0.04°和0.09°。<br>
◆ 在重载机车约15 km现场试验中实现毫秒级时间同步，并重建铁路走廊稠密彩色点云地图。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.12068">One-VIO: Intrinsics and Extrinsics Calibration-Free Learned Visual-Inertial Odometry for Any Lens</a> · <a href="https://rvp-group.github.io/one-vio/">代码</a><p>One-VIO提出了一种无需相机内参和相机-IMU外参初始标定的学习式视觉惯性里程计，可在任意镜头下在线估计内外参并稳定运行。<br>
◆ 采用统一相机模型直接跟踪未校正图像，覆盖超过180度视场，突破传统针孔假设。<br>
◆ 从一万多组真实镜头标定中学习镜头先验，缓解焦距与畸变之间的歧义。<br>
◆ 利用相机与IMU旋转相同角度的特性，在相机-IMU旋转未知时先用陀螺仪约束焦距。<br>
◆ 设计惯性后端从单位初值估计相机-IMU旋转、杆臂和时间偏移。<br>
实验表明，有官方标定时其精度在多数数据集上媲美最佳系统且失败序列更少；无标定时可跟踪两倍以上保留序列，精度仍具竞争力。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.07189">Cross-Calibration of the Effective Area of XRISM Instruments with NuSTAR, NICER, Swift, XMM-Newton, and Chandra Observatories Using PKS 2155-304 and G21.5-0.9</a><p>本文系统开展XRISM仪器有效面积的在轨交叉校准，以PKS 2155-304点源和G21.5-0.9延展源为靶标，并与NuSTAR、NICER、Swift、XMM-Newton和Chandra比较。<br>
◆ 首次联合点源与延展源，对XRISM有效面积进行多天文台交叉校准。<br>
◆ 同时完成XRISM内部Xtend与Resolve的本征流量一致性检验，并量化其2.3 keV以上差异约4%和7%、低能可达13%和18%。<br>
◆ 系统量化XRISM与五大现役X射线台在1至12 keV的流量偏差，并表明其与既往典型交叉校准偏移相当。<br>
结果显示PKS 2155-304与NICER/NuSTAR在统计误差内一致，与Swift在1-5 keV偏差达31%；G21.5-0.9多数仪器对不一致，仅Xtend-Swift和Resolve-Chandra在3-7 keV一致，与NuSTAR、Swift、Chandra、XMM-Newton偏差分别达12%、8%、6%、19%。<br>
这些结果为XRISM与其他卫星联合观测、低能校准及数据可信度评估提供了重要依据。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06487">Bayesian In-Situ Joint-Torque Sensor Calibration for Robotic Hands via Self-Consistency under Contact Constraints</a><p>论文提出一种面向多指机器人手的关节力矩传感器自主原位校准方法，无需拆卸系统或依赖专用外部测量硬件，仅通过多种构型下的指尖两两接触即可在数分钟内完成整手校准，加入一次外部参考测量后还能恢复正确的度量尺度。<br>
◆ 利用低维接触力旋量对相关手指关节力矩形成的自一致性约束，在完全不知道力旋量真实值的情况下完成校准。<br>
◆ 建立完整的贝叶斯校准框架，显式处理传感器不确定性和接触模型不确定性，并可融合可选的外部测量信息。<br>
◆ 给出系统的可观测性分析，为校准构型选择、外部参考需求及参数可辨识性提供理论依据。<br>
在DLR Hand II上的实验表明，该自动校准流程达到了与需拆卸手部的手动基准相当的精度，指尖力误差仅为0.39 N。<br>
该工作显著降低了多指手力矩传感校准的成本与门槛，并为仿真学习和 sim-to-real 迁移所需的可靠力矩感知提供了实用方案。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06050">Skip the Calibration Dance: Targetless Multi-Eye Hand-Eye Calibration from Routine Robot Motion</a><p>论文提出MEMS-HEC，用日常机器人运动实现无标靶多眼多尺度手眼标定，解决短运动片段尺度独立未知、难以单独标定的问题。<br>
◆ 将多眼多尺度短片段汇聚到相对位姿图中联合估计，实现无需标定靶标的常规运动标定。<br>
◆ 设计旋转半正定松弛、平移与尺度精确凸规划的两阶段求解器，并在每阶段检查最优性。<br>
◆ 给出秩与零空间可辨识性测试，明确剩余歧义仅为刚体平移或绕运动固定点的尺度放大。<br>
实验表明，相较各数据集更优的单尺度基线，方法将平均旋转误差降低73%至78%，平移误差在Gazebo降低98%、EuRoC降低72%、AUTOLab 01降低9%。<br>
在AUTOLab 01上旋转SDP以数值精度认证全局最优，同时发现局部求解器100次随机启动中有3次陷入严格次优极小。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04330">Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation</a> · <a href="https://github.com/yy-yi/StageCraft">代码</a><p>提出免训练的智能体框架StageCraft，让机器人在执行前先“排练”动作，从而把隐含的空间假设变为可检查对象。<br>
◆ 构建可重置的铰接3D场景沙盒，支持基于RGB、深度、掩码、相机标定和机器人状态的任务相关场景迭代重建。<br>
◆ 设计闭环排练机制，排练失败后检查原因并修正动作或场景，再重新规划。<br>
◆ 在执行前审查轨迹是否满足任务准则，并校验源观测时效与速度限制，执行观测再反馈更新场景。<br>
◆ 用排练与执行证据持续保留和精炼可复用场景资产、铰接模型与技能。<br>
在34类任务46个实例上成功21个（45.65%），排练占控制步骤61.6%，共享成功下较Agent-as-Policy减少55.7%手臂动作命令和12.0%原生步骤。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.41721">Checkerboard No More: Camera Self-Calibration from Robot Kinematics</a><p>本文提出HECK机器人-相机自校准方法，摆脱传统棋盘格和人工标定流程，可直接用于已记录数据。<br>
◆仅需深度图像、关节配置和机器人模型，无需棋盘格或真实标注数据。<br>
◆通过渲染候选变换下的机器人模型并与观测深度比较，用全仿真训练网络估计相机外参。<br>
◆利用机器人不同构型下变换固定而形状变化的特点，跨多个关节配置验证候选变换。<br>
◆训练强化学习策略在机器人可移动时主动选择信息量更高的构型，提高标定效率。<br>
◆完全无需真实训练数据，在三种真实设置中取得低于2厘米的中位误差，AUC较最强RGB基线提升8至29点。<br>
实机同等观测预算下，HECK使76%的25个相机放置误差低于2厘米，而棋盘格流程仅为40%。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.35802">A 360 Vision Dataset for Two-Wheeler-Centric Autonomous Driving in Mixed Traffic</a><p>本文提出Indi2Go，一个面向两轮车视角印度混合交通的360度视觉数据集，由电动滑板车搭载六个标定外部RGB相机采集前后侧及后方场景。<br>
◆构建约九小时原始录制筛选出的1080个场景、69段独立录制、59657个六相机时间戳关键帧和143万张图像，并包含中间扫描帧。<br>
◆提供相机标定、基于GPS/IMU/视觉惯性里程计的时间戳自车位姿，以及按录制不相交划分的训练、验证和测试集。<br>
◆给出自车运动预测基准：利用两秒离线位姿历史的多层感知机将三秒平均位移误差从恒速基线的3.684米降至3.327米。<br>
◆提出位姿历史分类器进行横向运动预判，宏F1达0.643，显著高于恒转弯率基线的0.394。<br>
◆建立38类、200场景人工核验2D检测基准，并评估单目深度一致性和车训练检测与规划模型的零样本迁移。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02807">RACE: Real-Time Adaptive Camera Calibration via Control Theory</a><p>本文提出RACE框架，用于从流式视觉观测中连续在线估计相机内参，以应对热效应、机械扰动、变焦对焦等引起的内参漂移。<br>
◆将在线相机标定建模为自适应估计问题，并给出严格的稳定性与收敛性保证。<br>
◆提出基于Lyapunov稳定的自适应更新律，在已知几何、无噪声和持续激励条件下实现全局指数收敛并恢复真值。<br>
◆不同于批量优化、启发式自标定和学习方法，RACE直接处理流式数据，无需训练数据、光束法平差或微调。<br>
◆将RACE与ORB-SLAM3耦合，并通过小增益输入输出分析刻画联合系统稳定性。<br>
在EuRoC、TUM RGB-D和EuRoC-Raw等实验中，RACE收敛快且抗内参漂移，耦合系统在初始扰动和中途扰动下分别最多降低中位ATE 23.58%和47.18%。</p></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.39839">SoftCorr: Differentiable Local Correlation for Single-Frame Targetless LiDAR-Camera Calibration</a> · <a href="https://github.com/yuhyun00/SoftCorr">代码</a><p>论文针对单帧无目标LiDAR-相机标定中固定分块局部相关目标粗糙、依赖搜索且初始化敏感的问题，指出粗糙性源于分块划分而非相关统计量本身。<br>
◆提出SoftCorr，将局部相关转化为每点六个充分统计量的连续累积，通过双线性splatting和可分离核在每像素放置可估计单元，使目标几乎处处可微并将标定转为下降优化。<br>
◆方法仅需在KITTI固定一组常数，即可零调整迁移到四个基准，显著提升收敛成功率。<br>
◆控制实验表明性能增益最大来源是可微目标本身，而非额外网络或场景重建。<br>
在KITTI 400次单帧标定中SoftCorr收敛365次，优于复跑先验工作的238次；从22.33度初始位姿开始为310次对121次。<br>
代码已开源。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37087">UniFoS: Unifying 3D Foundation Priors with Stereo Geometry for Real-Time Human Gaussian Splatting</a><p>UniFoS提出一个前馈框架，将3D基础模型先验与立体几何统一，用于标定和未标定场景下2K实时人体高斯泼溅，兼顾几何保真、跨视角一致性与渲染效率。<br>
◆ 利用冻结的3D基础模型获取粗深度与相机预测，并可选用输入相机位姿作为条件，为后续重建提供全局几何初始化。<br>
◆ 设计轻量迭代深度细化模块，以显式立体约束将过度平滑的基础深度转化为细节保留且跨视角一致的几何。<br>
◆ 针对未标定场景提出相机自校正策略，无需真值相机监督即可提升极线一致性。<br>
◆ 构建轻量高分辨率高斯渲染模块，预测像素对齐高斯图以实现逼真人体的实时渲染。<br>
实验在合成与真实上半身人体数据上验证了领先性能，并在沉浸式显示系统中实现2K下标定与未标定分别30 FPS和15 FPS渲染。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36291">LiteCalib: Fast, Model-Agnostic Single-View Camera Calibration</a> · <a href="https://kocurvik.github.io/litecalib">代码</a><p>本文提出LiteCalib，一种快速且模型无关的单视图相机标定方法，核心是证明仅预测稀疏中间表示即可替代稠密逐像素场，在保持精度的同时显著提升速度。<br>
◆ 用稀疏中间表示完成标定，避免稠密逐像素场预测，从而大幅提高推理效率并保持精度。<br>
◆ 构建并公开CommonsPano数据集，包含9891张宽松许可全景图，并结合现有数据扩大训练规模。<br>
◆ 在直接标定精度及相对位姿估计、SfM、三维重建等下游任务上系统评估，验证方法显著更快且更准确。<br>
实验表明该方法在速度和精度上均优于此前最先进方法。代码和数据集已公开。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34435">Most of the Way There: Turning a Strong Video Prior into an Action-Conditioned World Model</a><p>论文提出Dianjing，用最小适配把强视频先验转化为动作条件世界模型，解决视频生成语义合理但不保证具体动作物理后果的问题。<br>
◆采用统一物理动作条件，将机器人动作直接注入强视频先验。<br>
◆只在决定运动与布局的高噪声层集中训练，并保留原生历史条件。<br>
◆冻结33B MiniMax H3骨干，仅训练0.34%参数，用约65小时双 embodiment 机器人视频且无需额外机器人预训练或相机标定。<br>
消融表明，噪声级训练分配比动作进入网络的方式更关键。<br>
在WorldOracle上五条评测中四条最佳、AgiBot-Long第二，说明强视频先验已走完大部分路，轻量动作接地即可释放真实预测潜力。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32162">Reading Geometric Anchors: Viewpoint Generalization in Imitation Learning for Robotic Manipulation with RGB-Only Deployment</a><p>本文提出ReGeoAnch几何锚定模仿学习框架，旨在仅用RGB部署时提升机器人操作策略的视角泛化能力。<br>
◆构建机器人基座坐标系下的全局锚与夹爪坐标系下的局部锚，为不同视角提供共享物理参考。<br>
◆提出解耦外观引导几何读出，通过点到锚聚合在锚周围获得可比且稳定的几何表示，超越逐点对应。<br>
◆设计锚到策略读出模块，以视角不变的机器人状态查询视角相关外观并选择任务相关锚，仅用几何值形成最终策略读出。<br>
◆引入跨视角读出一致性，对齐源视图与合成目标视图的策略读出方向。<br>
在MetaWorld和ManiSkill3的12个操作任务上，该方法相较基线提升了视角泛化性能。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30935">FGSCalib: Targetless Camera-LiDAR Extrinsic Calibration from Foreground Segmentation</a><p>论文提出FGSCalib，一种无需标定靶标的相机-LiDAR外参标定方法，可利用场景中任意运动物体对固定安装的相机-LiDAR对进行周期重标定，避免靶标导致设备停用。<br>
◆ 不依赖物体类别，仅通过各传感器分离运动前景与静态背景，并利用正确外参下LiDAR前景点应投影到相机前景的一致性进行标定。<br>
◆ 将相机掩膜转化为边界邻近场，采用两阶段模拟退火在选定帧对上搜索外参，无需测量初始外参，随机初始化也能得到相近结果。<br>
◆ 方法同时适用于旋转式和非重复扫描LiDAR，并在21个仿真场景和72个真实场景（9组相机-LiDAR、8个场景）上验证。<br>
仿真中位误差为5.3 cm和0.19°；真实数据中位误差为9.5 cm和0.9°，五轮取最低成本时72个场景中51个满足18 cm/1.8°容差，优于多数基线并接近单次人工标定。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30658">Active Observation for Robust Visual Servoing in Robotic Manipulation</a><p>论文提出面向双臂机器人抓取的主动观察视觉伺服框架，由一臂携带RGB-D相机作为主动观察者、另一臂执行抓取，以缓解接近阶段遮挡对闭环控制的干扰。观察者在可行共享视图工作空间内重定位，以保持或恢复目标与夹爪同时可见的共享视图，并在可见性下降时暂停工作臂进行恢复。<br>
◆提出两阶段主动视点策略，将高精度RGB-D轴与任务相关误差分量对齐，提高初始伺服精度。<br>
◆设计遮挡触发的探索模块，暂停工作臂并按观察质量评分候选视点，以恢复共享目标-夹爪视图。<br>
◆利用单幅RGB-D图像同时检测目标与夹爪并构造相对伺服误差，避免对两个独立变换估计做差分带来的误差放大。<br>
在双6-DoF Piper平台使用开放词汇检测器和文本提示、无需任务微调或演示，每物体50次随机试验取得94%抓取成功率，优于反应式视点基线76%和固定相机64%，严重遮挡触发后平均1.8±0.6秒恢复。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.27915">StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning</a><p>本文提出StereoVLM，首个几何感知双目视觉语言模型，面向标定双目观测下的度量3D空间推理。<br>
◆ 设计从跨视图对应与视差估计到标定条件度量深度感知、再到语义空间推理的分层学习范式，使模型直接学习可迁移的3D表征。<br>
◆ 发现视差监督在未见环境中的泛化显著优于直接双目深度监督，为几何监督选择提供依据。<br>
◆ 构建Stereo3D-Bench三级基准，覆盖点级几何到物体级空间推理，StereoVLM-8B取得95.17%深度δ1和66.98物体级均分。<br>
◆ 干预实验证明性能提升依赖有效跨视图几何而非额外视觉token或语义先验，且分层几何监督在五个空间基准平均提升3.54分、RoboCasa操作成功率提升4.3个百分点。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27728">Quantitative Measurement of Pavement Distress based on Vehicle Camera and Perspective Correction</a><p>本文提出一种无需现场相机标定的车载相机路面病害定量测量方法，可直接从车辆图像获取长度、面积等指标。<br>
◆ 基于车道检测识别四边形感兴趣区域并构建透视变换矩阵，实现车载图像透视校正。<br>
◆ 利用道路标线比例和指定尺度进行尺寸校正，并可估计所选区域的实际宽度。<br>
◆ 将校正图像与目标检测算法结合，在无需现场标定下直接输出病害定量测量，并支持同一相机图像的低人工批量处理。<br>
该方法仅依靠图像信息完成车辆相机标定，避免额外现场实验，适合大规模车载图像数据处理。<br>
实测路面修补长度与路面摩擦数据趋势一致，为车联网产生的大量未标定道路图像提供了实用解决方案。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27330">GGDriver: Glance at What Is Shared, Gaze at What Differs for Perception-Free Planning</a><p>GGDriver提出“共享初看、差异凝视”的端到端规划机制，使每个候选轨迹选择与自身相关的视觉证据，而非所有轨迹共用同一压缩场景表示。<br>
◆以全局共享场景特征生成轨迹假设，实现高效初看。<br>
◆将每条轨迹投影为相机视图中的走廊掩码，在骨干原生分辨率上关注路径对齐的patch特征，用于轨迹细化与评分，且仅依赖预测轨迹和相机标定。<br>
◆在评分阶段再次按最终提案投影，并沿自身路径取证排序；消融表明该凝视用于排序的增益大于仅用于细化，路径对齐patch优于随机或全patch注意力。<br>
该方法可接入学习寄存器、感知监督BEV网格和粗粒度图像token网格三类规划器，并稳定提升规划分数。<br>
在ViT-S骨干且无感知标签下，于WOD-E2E、NAVSIM-v1/v2和Bench2Drive分别取得8.110、94.2 PDMS、48.6 EPDMS和72.18闭环驾驶分数。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25904">Multiple-Camera Tracking of Rigid Objects</a><p>本文提出一种基于三维模型与图像轮廓对齐的单/多相机刚性物体跟踪方法，通过最小化预测模型点与图像轮廓间的误差，并以视觉伺服闭环方式逐帧更新相机内外参数。<br>
◆系统分析点到点与点到轮廓匹配下的Jacobian矩阵，确定所需最小匹配数及导致秩亏的奇异配置。<br>
◆建立点到点与点到轮廓两类匹配之间的数学联系，并证明后者具有与前者同类的奇异性。<br>
◆研究多相机配置以优化方法鲁棒性，有效应对单相机奇异、坏数据、噪声及缺失数据。<br>
◆用复杂船件和最多三台相机开展大量实验验证方法，并表明该跟踪器可用作相机标定程序。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.24455">Homeward: No Place Like the Training View</a><p>Homeward提出一种无需训练、即插即用的观测适配器，可将未标定部署相机画面规范化回训练视角，使冻结VLA策略在相机被碰撞、重装或更换后仍能工作。<br>
◆ 通过闭环诊断揭示“理想几何重渲染有效、现成前馈3D模型反而有害”的矛盾，并定位退化主要集中于细长机械臂。<br>
◆ 利用“未知的相机参数与静态场景深度需估计、已知的机器人连杆3D状态可由运动学直接渲染”的非对称性，融合RGB帧与单张训练视角参考完成校正。<br>
◆ 无需场景微调或部署相机标定，即可扩展到6自由度随机位姿、焦距变化及连续相机漂移。<br>
在约30万闭环episode、四种冻结VLA和LIBERO-Plus全部1599种相机变体上，成功率由62.5%、76.5%、68.0%、3.6%提升至77.6%、95.1%、91.2%、26.4%。<br>
在三/四个策略上匹配或超过已标定、场景训练的视角合成基线。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24718">Meta-LSQ: A Closed-Form Sobolev Inner Solver for Few-Shot Meta-Learning</a><p>Meta-LSQ提出一种用于少样本元学习的闭式Sobolev内层求解器，用固定随机Fourier基上的正则最小二乘替代需反向传播的梯度内循环，并仅元学习带宽、岭系数和导数权重三个标量。<br>
◆以单次闭式最小二乘拟合每个任务，避免MAML式内环梯度微分和全网元学习。<br>
◆利用正弦函数导数仍为正弦的性质，使同一求解器可吸收导数观测并给出任意阶精确闭式导数。<br>
◆在任务间共享同一核，少量标量即可实现快速元学习，在正弦回归和ARES波束调优中优于一阶MAML或ALPaCA类基线。<br>
◆真实传感器校准中学习先验均值可改善部分目标，但整体仍逊于精确GP/ALPaCA，且非光滑目标和基外无噪目标会暴露岭选择失效。<br>
总体而言，其核心是以极低参数量的闭式谱基求解换取高效、可导且可融合导数的少样本适应。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24095">Object Pose: The Link between Weak Perspective, Paraperspective, and Full Perspective</a><p>本文对DeMenthon和Davis的位姿估计方法给出代数推导，说明其通过迭代改进弱透视位姿并逼近透视相机位姿。论文证明该方法属于更一般框架：透视相机模型可零阶近似为弱透视，或一阶近似为平行透视。<br>
◆ 提出并详细描述面向非共面与共面物体点的迭代平行透视位姿计算方法。<br>
◆ 分析并比较收敛性，证明迭代平行透视法比迭代弱透视法具有更好的收敛性质。<br>
◆ 给出简单引入旋转矩阵正交约束的方式，并分析标定误差敏感性、定义最优实验设置。<br>
最后与非线性优化方法比较实验结果，验证所提方法的性能与适用性。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23972">Agreement Is Not Accuracy: LiDAR Elevation Errors Hidden in LiDAR-Camera Extrinsics</a><p>论文指出LiDAR与相机观测一致并不代表内部几何准确，系统性LiDAR高程偏差会被外参吸收。<br>
◆ 提出利用同步LiDAR强度与相机估计棋盘位姿，联合估计跨记录的传感器高程修正和逐记录外参。<br>
◆ 用射线-平面交会定位棋盘格且不依赖报告距离，避免距离误差直接移动查表，并获得更小相机一致性残差。<br>
◆ 在六个同构平台中将平均平移参考距离由7.57mm降至3.04mm。<br>
◆ 在独立结构上降低平面间夹角误差并改善图像边缘对齐，旋转平台时最大角改善平面对按高程修正预测移动。<br>
◆ 揭示外参标定后目标投影与回环一致性变化很小，说明标定一致不等于LiDAR内部几何正确，并提供无需大型标定场的实用估计与检验途径。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23078">UnrealEvent: Synthetic Dataset Generation and Annotation for Event-Based Vision</a><p>本文提出UnrealEvent，一个基于Unreal Engine 5.5的合成数据集生成与自动标注流水线，用于缓解事件相机目标检测标注数据稀缺问题。<br>
◆ 将受V2E启发的事件帧生成器与EasySynth语义渲染通道结合，可直接把渲染关卡序列转换为成对事件表示和YOLO格式边界框标注，无需人工标注。<br>
◆ 基于相邻帧逐像素对数亮度差生成事件，并从正态分布独立采样对比度阈值，以模拟真实传感器制造导致的阈值失配。<br>
◆ 提供合成数据集，并在eTraM上系统评估YOLOv8在合成训练、零样本真实和真实微调三种设置下的表现。<br>
实验显示合成域内性能较强，但合成到真实存在明显差距，行人尤为突出。<br>
小规模真实子集微调可提升真实域性能，剩余差距说明资产多样性和传感器校准的重要性。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20665">SiGMA: Site-Grounded Multi-Modal ISAC Data Generation for Environment-Aware Communications</a> · <a href="https://github.com/Trans-cending/SiGMA-main">代码</a><p>SiGMA提出面向环境感知通信的站点锚定多模态ISAC数据生成框架，解决新站点数据获取中传感器校准、协同测量和跨模态关联难题。<br>
◆融合OpenStreetMap、Overture Maps与程序化3D重建生成地理参考城市场景，并以共享场景几何和时间索引的动作者状态统一多模态数据。<br>
◆同步生成RGB图像、LiDAR点云、定位记录、FMCW雷达IQ样本和射线追踪无线信道，实现同一站点与动态场景状态下的跨模态关联。<br>
◆支持在直连链路阻塞下按配置生成RIS分量信道，用于共享场景状态下的相位配置评估与相机辅助的传感关联监督。<br>
实验表明该框架在真实DeepSense 6G测量上的零样本波束预测性能优于基于OSM的合成数据基线。<br>
数据集生成流程已开源，便于复现、评估和扩展。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.17065">NonSense: On the (In)security of FPGA Anti-tamper Sensors</a><p>本文系统性地挑战了FPGA防篡改传感器天然可信的假设，将其视为一个脆弱且未被充分探索的独立攻击面，并呼吁把传感器自身安全纳入威胁模型与防护设计。<br>
◆揭示最先进的硬IP与软IP传感器，其检测和响应机制均可在非侵入式条件下被绕过。<br>
◆指出供电网络的空间与频率相关特性可将故障导向目标而避开邻近传感器，从而降低检测可靠性。<br>
◆揭示温度变化会偏移检测阈值，长期老化会导致校准漂移并可能形成静默检测缺口。<br>
◆提出针对检测与响应机制的加固对策，以提升传感器在物理攻击和环境漂移下的可信性。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16417">VBot Exo2Ego Policy: Lightweight Data Collection and Exocentric-to-Egocentric Video Generation</a><p>本文提出VBot Exo2Ego Policy，将第三人称视频生成选定演员的第一人称观测，以低成本扩展第一人称操作数据。<br>
◆ 设计轻量数据采集管线与移动应用，支持第一人称、第三人称及双视角同步采集，并结合配对RGB与相机几何学习跨视图对应。<br>
◆ 基于预训练视频扩散Transformer引入几何引导，以及语义掩码和手部关键点辅助监督，提升手物交互生成保真度。<br>
◆ 训练时随机注入相机几何并逐步移除，使推理阶段无需目标相机标定。<br>
◆ 面向互联网视频多样性，融合源视频感知推理、可选演员参考和多镜头适应，识别目标演员并跨镜头跟踪操作过程。<br>
该系统与模型为跨任务、场景和参与者扩展第一人称操作数据提供了实用基础。</p></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.18741">Target-Free Autocalibration of Stereo PIV Camera Systems via Persistent-State Motion Representations</a><p>本文提出一种无需标定靶标的立体PIV相机系统自标定方法，可直接从粒子图像序列恢复相机相对位姿，免除物理靶标插入流场及设备移动后的重复标定。方法针对示踪粒子外观不可区分的特点，改为匹配运动而非外观：基于CUT3R用循环Transformer的持久状态累积时序运动信息，解码各相机光流，并由跨视角解码器回归双向点对应，最终用五点RANSAC求解相对位姿。<br>
◆提出持久状态运动表征，将粒子时序运动累积用于无靶标立体PIV外参自标定。<br>
◆用运动匹配替代外观匹配，解决示踪粒子不可区分条件下的跨视角对应难题。<br>
◆联合每相机光流解码与跨视角双向点对应回归，并通过五点RANSAC稳健恢复相对位姿。<br>
◆构建带真值位姿的合成立体PIV数据集，并在标准光流基准和200组真实相机布局上验证，光流、对应和位姿精度优于现有方法。</p></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.15658">Embedded Sim-to-Real Visual Servoing: Learned Reaching and Force-Guided Placement</a><p>本文提出面向嵌入式平台的仿真到现实视觉伺服架构，在NVIDIA Jetson AGX Orin上以笛卡尔阻抗控制Franka Research 3，并通过RealSense D435i、YOLO11-seg分割、深度反投影和手眼标定获得机器人坐标系下的度量目标。<br>
论文比较两类策略：从仿真迁移的紧凑PPO策略用于物体与孔区域到达，以及采用约2 N法向接触和螺旋搜索的力引导笛卡尔放置。<br>
仿真中两类PPO在1000回合成功率分别为87.2%和83.1%，真实机器人每策略50次试验完成率为70.0%和74.0%，TensorRT感知平均延迟34.55 ms，表明学习自由空间到达结合显式接触校正可行。<br>
◆将学习型自由空间到达与显式力引导接触校正统一到同一嵌入式视觉伺服架构。<br>
◆在紧算力平台上实现仿真迁移的紧凑PPO视觉到达策略并完成真机验证。<br>
◆提出约2 N法向接触加螺旋搜索的力引导放置流程，并给出真机成功率与感知延迟量化结果。</p></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.13528">GEMOR-GS: Global Extrinsic-calibration-refined Mapping and Online Relocalization for 3D Gaussian-Splatting SLAM</a><p>GEMOR-GS面向LiDAR-惯性-视觉SLAM，构建几何精确、全局精化且可重入的3D高斯泼溅地图，以提升机器人世界模型的外观与度量一致性。<br>
◆提出离线直接法LiDAR-相机外参标定，并在后续在线与离线流程中复用，以高质量外参支撑地图精化。<br>
◆在标定几何下，以门控可微渲染和LiDAR投影联合目标交替优化关键帧位姿与高斯参数。<br>
◆在解除在线约束后，从精化关键帧模式重建最终全局3DGS地图，提升全局几何与外观保真。<br>
◆设计基于XFeat旁路地图、RANSAC-PnP粗定位和高斯RGB-D warp精化的跟踪丢失后在线重定位。<br>
实验在自采集和五个公开序列上验证：离线重建较在线地图在配对关键帧上提升14.3–19.9 dB，PSNR较Gaussian-LIC2约高9 dB，留出重定位成功率达86–100%且与外参质量相关。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.12526">Galilean Robots, Aristotelian Sensors: Joint Spatiotemporal Trajectory Estimation and Extrinsic Calibration</a><p>本文针对多传感器时空标定中空间外参与时间偏移分离建模、时间偏移依赖插值或连续时间轨迹的问题，提出联合轨迹估计与时空标定框架。<br>
◆ 采用特殊伽利略群表示机器人轨迹、亚里士多德子群表示传感器外参，通过群结构直接耦合运动与时间偏移，避免单独参数化连续时间轨迹。<br>
◆ 构建twist驱动和IMU驱动的运动先验，使框架适用于不同运动观测条件。<br>
◆ 同时支持理想时钟与非理想时钟，并基于相机、位置和测距测量进行验证。<br>
仿真与真实实验表明，该方法在多种异构传感器配置下取得与现有方法相当的标定和轨迹估计性能，同时以更简化的框架提升了使用便利性且不牺牲性能。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.12129">RAPA: Ray-Aware Physics Augmentation for Robust Camera-LiDAR Calibration</a><p>本文针对LiDAR点云稀疏导致棋盘格特征提取不可靠的问题，提出将棋盘格定位转化为基于圆柱形LiDAR反射率图像的2D检测任务。<br>
◆将棋盘格定位建模为圆柱形LiDAR反射率图像上的2D目标检测，避免依赖人工3D角点标注或脆弱的几何特征提取。<br>
◆提出射线感知物理增强RAPA，可从单次棋盘格观测生成多样合成训练样本。<br>
◆利用RAPA生成数据提升检测器在不同传感条件下的鲁棒性和泛化能力，仅需一个标注目标观测即可自动完成LiDAR侧目标定位。<br>
在四个独立室内外场景中，RAPA比最强图像空间增强基线在mAP@0.5上高16.1至43.1个百分点；在242次观测上有效定位数量最多，96.4%的返回检测获得有效目标位姿。<br>
这些可靠定位支持全部四个地点的下游相机-LiDAR标定，缓解了基于目标标定的关键瓶颈。</p></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11602">Martine: Benchmarking Multi-View 3D Surface Reconstruction Across Viewpoint Coverage, Resolution, and Lighting</a><p>Martine提出了一个面向受控多视角3D物体表面重建的系统性基准，旨在解决现有基准在视角覆盖、分辨率、光照及真值精度方面的偏差与不足。<br>
◆ 构建包含28个物体（含透明材质与精细结构）的高分辨率多视角数据集，在球冠范围84个视角、9568×6376像素下覆盖单光源与多光源采集条件。<br>
◆ 提供物体无关的相机标定、精确3D真值扫描，并在测试图像上量化标定与图像到几何对齐精度，使参考数据误差可控。<br>
◆ 提供材质属性、可见性、曲率和精细结构等3D属性掩码，支持按属性分析重建误差。<br>
◆ 在摄影测量、经典多视图立体、神经隐式表面、高斯泼溅重建和多视图光度立体等多类方法上开展实验，实现面向采集条件的评估。<br>
实验表明Martine可分辨亚毫米级重建差异，评估可见表面上最佳Chamfer距离达0.058毫米。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08731">eSharp: Diffusion-based Sharp Monocular Metric Event-to-Depth Estimation</a><p>eSharp提出一种面向事件相机的单目度量深度估计框架，旨在克服传统帧式MDE在快速运动和高动态范围场景中的局限。<br>
◆它将预训练扩散模型先验迁移到纯事件输入的度量深度估计中，在真实数据上获得高精度且边界锐利的深度图。<br>
◆它采用跨模态蒸馏，利用与事件相机空间配准的帧相机生成经LiDAR校准的稠密伪标签，缓解真实事件数据集仅含稀疏LiDAR真值导致的稠密监督难题。<br>
◆实验表明其在度量深度精度和空间保真度上优于现有事件到深度基线，并证明扩散模型可作为事件驱动三维感知的有力基础。<br>
该工作将扩散先验、跨模态蒸馏与事件感知相结合，为资源受限条件下的鲁棒深度感知提供了新路线。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08373">SLA: Scaling Spatial-Language-Action Model via Continual Pre-training</a><p>SLA的核心贡献是将空间理解作为可迁移的基础模型能力，通过持续预训练规模化隐式空间对齐，并在下游后训练中保持该能力。<br>
◆ 以预训练pi05策略为初始化，联合优化动作预测与中间视觉嵌入对冻结3D感知模型空间表示的对齐。<br>
◆ 构建并统一异构机器人数据集，支持跨多种本体、任务和场景的空间学习。<br>
◆ 引入特征依赖门，自适应聚合多个VLA层的视觉嵌入以进行空间监督。<br>
◆ 教师模型利用部分可用深度、相机标定和RGB观测，有效利用异构几何标注。<br>
◆ 采用概率状态丢弃鼓励依赖视觉线索并缓解轨迹过拟合，且所有辅助组件仅训练使用，保留原推理架构并复用预训练权重。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07411">Kinematic Hypothesis Context: Embodiment-Conditioned Learned Video Coding for Bandwidth-Limited Robot Policy Uplinks</a><p>本文提出运动学假设上下文，一种由关节状态、机器人模型和相机标定在两端零速率构建的条件信号，用于带宽受限的机器人策略上行视频编码。<br>
◆ 利用自运动单应、各链路机器人重投影、末端执行器平面和背景记忆将上一帧重建变换为假设，条件化学习视频编解码器。<br>
◆ 理论证明仅历史与全局姿态条件在有限感受野和大运动下无法获取该信息，并揭示编码增益在策略成功悬崖处转化为任务增益。<br>
◆ 在LIBERO上较容量匹配历史条件编解码器节省23.9%码率，较x264、x265、SVT-AV1节省40-56%，等动作偏差下较DCVC-RT少23.2%比特。<br>
闭环等码率下OpenVLA-OFT成功率从22.8%近倍增至43.1%，pi_0.5从55.5%升至77.4%，且丢包下增益更大并跨编解码器与真实机器人数据迁移。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06308">Scale Anchoring via Implicit Semantics and Sequence-Consistent Loop Closure for VGGT-Based SLAM</a><p>本文扩展VGGT-SLAM 2.0，提出固定根尺度锚定与短序列辅助直接回环连接，以缓解子图尺度漂移和跨子图测量不一致。<br>
◆利用SALAD选择初始子图与合格新子图间的图像对，并通过联合VGGT推理的隐式语义几何线索提供仅尺度锚定，同时保留原重叠链。<br>
◆采用邻接图像对进行一致性检查与平移尺度对齐，使每个接受候选在已有中心帧节点间贡献一个鲁棒Sim(3)因子，且无需辅助回环子图。<br>
◆引入短序列检查审计回环候选，可额外拒绝视觉重叠但不一致的图像对，并揭示候选验证的局限。<br>
◆在17个序列上验证，9个TUM序列平均Sim(3) ATE由0.1018降至0.0451米，且锚定提升全部7个无回环模块消融。<br>
◆在3个Clio场景的固定回环比较中，直接连接流程优于所测试的辅助子图流程，并区分了长程尺度锚定与回环连接选择的独立收益。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04912">MiCaDe: Online LiDAR-Camera Miscalibration Change Detection for Autonomous Driving</a> · <a href="https://github.com/CarloSgaravatti/MiCaDe">代码</a><p>本文提出面向自动驾驶的在线LiDAR-相机外参标定漂移检测方法MiCaDe，将标定失效检测建模为序贯变化检测问题，无需标定靶标或修改感知栈。<br>
◆ 核心洞察是标定正确时标准目标检测器输出的3D与2D边界框应保持跨模态几何一致性，据此构造对易外参漂移敏感的一致性指标。<br>
◆ 通过跨模态检测匹配生成几何一致性度量，并按固定大小批次聚合，与参考分布比较得到似然流，再交由变化点模型CPM在线监控。<br>
◆ CPM随时间累积统计证据，可检测原本难以发现的细微漂移，同时保持低误报率和可忽略的计算开销。<br>
在多个长序列数据集及物理诱导失准的真实数据上验证了多场景可靠检测，并开源代码。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03062">MuCHMDPoser: Multiview RGB-Camera Full-Body Pose Tracking for Virtual Reality</a> · <a href="https://github.com/antmaio/MuCHMDPoser">代码</a><p>本文针对仅依赖VR头显和手柄等稀疏传感器时全身姿态推断严重欠约束、尤其下肢误差大的问题，提出融合外部多视角RGB相机的全身姿态跟踪框架。论文验证了将RGB姿态估计集成到该框架可显著降低下肢跟踪误差，即使RGB估计存在常见伪影仍有效。<br>
◆ 将多视角RGB姿态估计引入VR稀疏追踪框架，以外部相机信息补偿头显与手柄仅提供3个上半身关节的不足。<br>
◆ 提出无需物理标记的一次性HMD与相机标定流程，简化多相机VR追踪系统的部署。<br>
◆ 实现完整端到端动画系统，在NVIDIA RTX3080上达到60 FPS，并开源代码以支持复现和后续研究。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02999">SyncHeC: Markerless Spatio-Temporal Hand-Eye Calibration via Differentiable Rendering and Continuous-Time Joint Optimization</a><p>SyncHeC提出一种面向连续运动的无标记时空手眼标定框架，可在单条机器人轨迹中联合估计相机几何与图像—关节状态时间偏移。其核心是用密集可微渲染构建连续时间联合优化，并通过交替更新统一支持Eye-to-Hand、Eye-in-Hand和多相机标定。<br>
◆ 采用连续时间正运动学，使传感器延迟成为可微变量，从而端到端优化时间偏移。<br>
◆ 引入度量深度补充掩膜轮廓，增强无标记标定的几何约束与稳定性。<br>
◆ 设计结合空间敏感性与时间激励的离线规划，提升短轨迹标定的可观测性和精度。<br>
实验在7自由度机械臂上以6.5秒运动取得0.21厘米平移误差、0.34厘米触测误差和2.7毫秒延迟误差，较CM-Calib分别提升3.7倍和2.3倍，并在七种机械臂、四种深度传感器及策略部署中验证有效性，补偿延迟后成功率提升8.1个百分点。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02884">AnchorHEC: Targetless Hand-Eye Calibration of Wrist and Fixed Cameras</a> · <a href="https://hwanggb.github.io/AnchorHEC/">代码</a><p>论文提出AnchorHEC，一个无需标定物的手眼标定框架，可在单一流程中同时标定腕部相机和固定相机，仅依赖RGB图像、正运动学FK和已知相机内参。该方法用FK与共享3D基础模型重建初始化两类相机，并通过FK约束的腕部图像BA抑制重建位姿和尺度误差；失败或内点不足时自适应放松FK与镜头参数约束，再以精化腕部变换和FK三角化度量点估计固定相机位姿。<br>
◆统一单流程无目标同时标定腕部与固定相机，弥补现有场景法仅支持腕部相机的不足。<br>
◆利用FK与共享3D基础模型重建联合初始化两类相机，无需标定靶标或机器人本体观测。<br>
◆提出FK约束的腕部图像BA及失败或少内点时的自适应松弛策略，降低重建位姿、尺度和镜头参数误差影响。<br>
◆通过精化腕部变换与FK三角化度量点估计固定相机位姿，并在仿真和物理机器人上验证显著降低误差（平移86.4%、旋转71.6%）。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37350">Generalizable Target-Less Joint Intrinsic-Extrinsic Camera-LiDAR Calibration using Deep Pixel-Point Correspondences</a><p>本文提出一种全自动、无目标的相机-LiDAR联合标定框架，可直接从原始图像和LiDAR扫描中联合估计相机内参、径向切向畸变及相机-LiDAR外参。<br>
◆ 将基于深度像素点对应的无目标标定从校正图像扩展到原始相机，通过合成增强实现内参与畸变感知的对应学习。<br>
◆ 在标定过程中迭代耦合对应预测与非线性优化，联合精化相机参数和相对传感器变换。<br>
◆ 在未见KITTI配置和三个真实机器人平台上零样本验证，联合标定在恢复准确内参的同时提升了外参精度。<br>
实验表明该方法优于依赖预标定相机的对应标定方法，并具备跨配置与跨平台的泛化能力。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36859">ActiveAlign: Aligning Egocentric Manipulation via Active Perception</a><p>本文针对Real2Sim2Real中被动感知导致real2sim差距的问题，提出基于主动感知的对齐框架ActiveAlign，通过机器人交互主动缩小仿真与现实差异。<br>
◆ 提出ActiveAlign-Waving，利用主动手部运动与可微渲染完成手眼标定，减少未标定观测带来的对齐误差。<br>
◆ 提出ActiveAlign-Touching，借助触觉反馈精化物体对齐，实现毫米级精度。<br>
两个模块互补，共同提升real2sim对齐质量，使仿真表示更利于规划、可解释与安全执行。<br>
作者还利用ActiveAlign-Waving为开源未标定机器人操作数据集整理仿真环境，并在真实Unitree G1上验证按按钮、移动滑块等毫米级细操作。<br>
整体上，该工作将主动感知引入Real2Sim2Real对齐，为精细机器人操作提供可落地的校准与对齐方案。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36785">OmniGlimpse: Asymmetric Identity Memory for Online Multi-View Tracking</a><p>论文研究在线多视角身份维护OMIM：目标在每个视角仅初始化一次，之后不再提供身份标签，且不依赖离线场景训练或相机标定，需在遮挡和出视野情况下维持跨视角身份一致。为此提出OmniGlimpse非对称提议-验证框架，将自适应关联与稳定身份整合解耦。<br>
◆表示层：用短期局部与跨视角证据在目标自适应空间生成关联提议，同时用冻结编码器定义的标准空间维护长期身份分布用于验证。<br>
◆更新层：短期证据仅指导当前关联，自举后只有经过验证的观测才能更新持久记忆或驱动自适应。<br>
◆在线机制：无需离线场景特定训练和标定，兼顾外观变化适应与可靠证据向稳定身份锚点的巩固。<br>
实验在统一目标指定协议下，M3Track较最佳在线基线提升9.1 IDF1和22.1 CVIDF1，MvMHAT提升20.3和26.2，且IDF1超过离线训练参考并保持跨视角关联竞争力。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35301">Spectral fingerprint recognition of mobile signals via Rydberg atomic sensors</a><p>本文提出一种基于里德堡电磁诱导透明光谱与深度学习的量子移动信号分类框架，实现对真实无线信号的智能识别与频谱监测。<br>
◆构建了涵盖蜂窝语音通话、Wi-Fi及三个商用手机品牌5G信号的频谱指纹数据集，并验证里德堡原子传感器用于移动信号分类的可行性。<br>
◆采用卷积神经网络在该数据集上取得93.44%的初始基线分类准确率。<br>
◆提出渐进微调策略持续适应由时间和环境变化引起的光谱漂移，使预训练模型在多样部署场景下保持稳健分类。<br>
◆在蜂窝语音、Wi-Fi及其共存等动态无线条件下实现连续实时监测，60秒测量中获得87.67%的整体帧级识别准确率。<br>
◆打通了里德堡原子射频传感与智能无线信号感知的路径，为实时频谱监测和量子射频感知应用提供新方案。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31334">GelSlim 5.0: Unifying Vision and Touch with a Single Fingertip Camera</a><p>GelSlim 5.0提出一种仅用单个固定相机的指尖传感器，通过切换照明，在同一视点依次获取透过膜的视觉图像与接触敏感触觉图像，从而避免多相机外参标定。<br>
◆ 用单一相机与连续UV响应接触层统一视觉和触觉观测，实现共享视点下的序列采集。<br>
◆ 提出VisTacFusion多模态Transformer，为平面物体位姿和接触几何设置独立预测路径。<br>
◆ 设计非对称瓶颈融合，在引入视觉上下文的同时保留触觉空间特征，以估计深度和表面法线。<br>
◆ 引入模态丢弃机制，使模型支持成对输入或任一单模态推理。<br>
在12个已知物体的真实验证中，成对输入相对纯触觉将深度MSE、角度误差和平移L1分别降低61.2%、72.3%、61.3%；相对纯视觉分别降低93.7%、6.1%、8.6%。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31123">WildDepth-v2: A Synchronized RGB--LiDAR--Radar Dataset and Benchmark for Metric Depth, Motion, and Tracking of Wildlife</a><p>本文提出WildDepth-v2，在同步RGB-LiDAR野生动物数据集基础上扩展成像雷达、标准化基准及度量运动与跟踪能力，为动物距离、运动和生态监测提供带度量真值的数据与评测框架。<br>
◆ 新增37个RGB-LiDAR-4D雷达序列共19716帧，提供逐点多普勒速度和实测误差预算，据称是首个成像雷达野生动物记录。<br>
◆ 构建冻结且校验的隐藏测试集，分别面向纯RGB距离估计与RGB加稀疏LiDAR深度补全，并在动物像素和背景像素上分开评估。<br>
◆ 利用LiDAR、雷达或单目深度将2D跟踪提升为度量3D轨迹，形成跨431条轨迹的运动与跟踪基准。<br>
实验表明，对象级雷达校准可在推理不用LiDAR时优于场景级LiDAR校准（AbsRel 0.120对0.198），动物级LiDAR仍最优（0.052）；每轨雷达缩放将3D位置误差从2.20米降至0.58米，并把检测函数偏差从-13%降至-2%，雷达多普勒迁移到LiDAR还使运动掩码更密、动物累积误差降低37%并估计径向速度（r=0.60，约低估50%）。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.26659">SpatialScout: Can VLM Agents Actively Explore and Map 3D Scenes?</a> · <a href="https://github.com/JesseZZZZZ/SpatialScout">代码</a><p>本文提出SpatialScout，一个评估VLM智能体主动进行物体级3D建图的基准。该基准包含80个室内场景和3140个目标物体，要求智能体在有限交互预算下控制相机探索并估计共享坐标系中的物体中心。评估采用惩罚漏检的物体尺度重叠分数，同时衡量定位精度与目标覆盖率；实验显示最强模型Claude Opus 5.5平均重叠分数仅41.71%，IoU超0.5和0.9的目标分别占47.23%和3.25%。<br>
◆ 构建覆盖多场景多目标、带交互预算约束的主动物体级3D建图量化测试平台。<br>
◆ 设计联合定位精度与目标覆盖率的物体尺度重叠评估，惩罚漏检并区分粗布局与精确度量地图。<br>
◆ 揭示前沿VLM在视角选择、跨视图关联、几何估计和地图修正上的显著能力缺口。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29438">A2I-Calib++: A Kinematics-Driven Anti-noise Active Calibration Framework for Whole-Body Multi-IMU Systems on Legged Robots</a><p>针对腿足机器人全身多IMU标定中运动激励不足及足滑、冲击和振动噪声问题，论文提出运动学驱动的抗噪主动标定框架A2I-Calib++，可在无人工标靶和目标IMU复杂调参下估计时间偏移、外参旋转平移与惯性偏置。<br>
◆ 设计受噪声各向同性启发的轨迹，并给出有限时域条件性命题，以生成足量激励并降低噪声敏感性。<br>
◆ 提出约束感知对抗运动先验控制器，将抗噪激励与滚动接触奖励结合，实现接触感知执行。<br>
◆ 构建接触约束虚拟IMU，融合预标定小腿IMU与关节运动学并基于滚动接触模型生成标定参考。<br>
仿真与真实四足平台实验表明，该方法显著降低噪声敏感性和标定误差，实现可重复的实机标定并提升腿足机器人本体感知里程计精度。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28791">VeriCalib: Verifiable Target-Based LiDAR-Camera Calibration</a><p>本文将激光雷达-相机外参标定重构为可验证估计问题，并输出标定状态以指导接受结果或调整数据采集。<br>
◆ 提出两级外参补偿机制，指出拟合残差无法揭示观测与模型不一致及各方向可靠性，突破仅依赖RMSE评估的局限。<br>
◆ 构建结构化协方差，联合传播相机与激光雷达板特征不确定性及已知几何先验，并从残差估计方差分量尺度。<br>
◆ 在协方差上解耦旋转与平移，解析各方向精度并引导数据采集朝向最弱方向。<br>
◆ 提出视图内与跨视图检查，分别检验内部残差和观测间刚体差异，阈值在未知噪声下保持显著性水平。<br>
◆ 将最小可检测偏差扩展到外参，约束各方向最小可检测故障，并与上述准则共同形成标定状态。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28571">Can a Display Be Used for Rapid LiDAR-Camera Extrinsic Calibration?</a> · <a href="https://github.com/ZuhaoZou2026/ScreenCalib">代码</a><p>ScreenCalib提出用普通可编程显示屏完成LiDAR-相机外参标定，相机观测屏幕显示的AprilTag，LiDAR测量屏幕物理表面与边界，从而减少专用标定板准备并实现间接跨模态关联。针对显示几何关联歧义和室内杂乱干扰，方法采用标签引导的显示屏提取、几何假设生成与优化，并利用周围场景边缘消歧。实验覆盖仿真及三种传感器平台、机械与非重复LiDAR、干净与杂乱环境，平移精度优于竞争标定板方法，联合多姿态优化进一步降低旋转和平移误差并改善渲染地图对齐。创新点：<br>
◆以普通显示屏作为可编程标定物，兼顾已知视觉标记与可控几何，减少专用靶标准备。<br>
◆通过标签引导提取、几何假设生成优化及场景边缘消歧，稳健解决LiDAR与相机间的间接跨模态关联歧义。<br>
◆提出单姿态静态标定与多姿态共识联合优化，后者无需连续运动或轨迹估计，并降低标签尺寸测量误差敏感性。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27547">SynCalib: Breaking Dataset Shortcuts in LiDAR-Camera Calibration via Extrinsic-Controllable Synthesis</a><p>论文针对现有学习式LiDAR-Camera标定方法因训练数据外参多样性不足而过度拟合固定标称外参、产生数据集捷径并导致泛化差的问题，提出SynCalib数据生成框架。该框架利用带深度真值的全向图像数据集，在严格外参约束下合成多模态标定数据，以增强训练数据的外参多样性。<br>
◆提出外参可控的多模态标定数据合成框架，从数据源头打破固定标称外参导致的数据集捷径。<br>
◆在严格外参约束下生成LiDAR-Camera标定样本，提升外参多样性，使网络不再依赖单一标定配置。<br>
◆验证仅用合成数据训练的模型可在多种真实相机-LiDAR配置上零样本迁移，显著提升泛化性与鲁棒性。<br>
实验表明该数据能增强典型学习式标定网络的泛化与鲁棒性，作者还将公开数据生成代码、预训练模型和在线基准数据集。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.25397">Visual-Inertial Odometry for Ground Robots with Dynamic Camera-IMU Extrinsic Calibration</a><p>本文针对视觉惯性里程计中传感器刚性安装假设限制适应性、难以应对结构运动的问题，研究时变相机-IMU外参标定，以提升地面机器人在动态结构运动场景下的定位适应性。<br>
◆ 提出基于Denavit-Hartenberg约定并融合机器人运动模型的动态相机-IMU外参标定方法，将外参随关节运动变化纳入建模。<br>
◆ 设计两步初始化策略高效估计初始关节角，为后续外参优化提供可靠起点，并支持时变相机-IMU外参的在线估计。<br>
仿真实验表明，该框架能有效适应相机-IMU外参变化，同时保持具有竞争力的定位精度。<br>
该工作的核心创新在于将机器人运动学引入动态外参标定，并通过初始化与在线优化结合实现时变外参的实用估计。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.23479">HexaShell: A Thin Harness for Exploring the Limits of VLM Agents as Robot Coding Agents</a> · <a href="https://github.com/HexaFuture/HexaShell">代码</a><p>HexaShell提出一种面向机器人操作的“薄封装”编码智能体框架，让VLM智能体通过单一命令行把代码命令转为机器人动作，框架自身不做决策。<br>
◆ 它采用行动智能体与优化智能体协作：行动智能体执行每个回合，失败后优化智能体读取含命令、图像和消息的完整记录，定位原因并编写或修复带测试的小工具。<br>
◆ 学到的经验以代码形式沉淀，无需演示或训练，运行工具只依赖真实机器人也可获得的RGB图像、相机标定和机械臂状态。<br>
◆ 工具通过多视角三角定位找物体，仿真与硬件的输入一致，因此迁移到不同机械臂只需少量适配。<br>
◆ 在RoboDojo官方隐藏种子评测的42个任务各50回合中，HexaShell取得46.9%成功率和53.2进度分，达到官方榜单SOTA。<br>
实验表明其上限受接触操作限制而非推理：记忆任务达81.0%，精度任务仅32.0%，并开源已演化工具。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19839">FOMI: A Force-Feedback Manipulation Interface for Teaching Contact-Rich Manipulation</a><p>本文提出FOMI，一种面向接触丰富操作教学的力反馈操作接口，旨在解决现有手持界面力反馈不足、演示采集困难的问题。其核心贡献是设计剪刀形机构，通过执行连杆将物体交互力直接传递到操作者双手，无需力传感器即可实现直觉力反馈，支持采集中的实时动作调整。<br>
◆ 采用无传感器力反馈机械结构，将交互力直接传给人手，增强接触丰富演示采集的直觉性与可调性。<br>
◆ 构建集成传感器标定、数据采集与同步的无机器人采集系统，并支持位姿与夹爪映射下的遥操作。<br>
在四个接触丰富任务上，FOMI在无机器人采集和遥操作中分别比最佳基线提升约29%和18%的采集效率。基于FOMI采集的演示可训练策略，在挑战性接触丰富操作任务中取得高成功率。</p></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.14679">HumanPhys: A Human-Centric Physical-World Perception Benchmark for Real-World Visual Reasoning</a><p>本文提出HumanPhys，一个以人为中心的真实世界物理感知基准及同管线生成的训练语料。它系统探测空间状态、运动学、眨眼事件、形变、光照和相机姿态六个维度，问题涵盖深度、人际距离、注视角、位移、速度、朝向步态轨迹、眨眼次数、接触形变强度及光照与相机自运动。所有标签均由传感器标定、源元数据或渲染器状态程序化生成，而非人工标注或基于基准帧的估计器。<br>
◆ 首次构建联合监督上述六类人类中心物理量的MLLM基准与训练语料，填补现有基准仅部分覆盖的空白。<br>
◆ 通过直接元数据或渲染器状态获得物理接地标签，避免标注偏差并支持可扩展生成。<br>
◆ 全面评测开源与闭源MLLM，发现六个能力维度仍具挑战且仅部分可分离，为多模态物理感知研究提供新基准。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11531">RAGNAROK: Radar-Aided Gravity-Normalized Alignment for Robust Open Keyframe-based Radar-Visual-Kinematic-Inertial SLAM</a> · <a href="https://github.com/hanjun815/RAGNAROK">代码</a><p>本文提出RAGNAROK，这是首个面向腿式机器人、可在开放关键帧下运行的雷达-视觉-运动学-惯性SLAM系统，旨在提升非结构化环境中的鲁棒状态估计。<br>
◆ 提出滑动与滚动接触感知的腿部速度估计，使腿式运动学在打滑和接触变化时仍能提供可靠速度约束。<br>
◆ 设计运动学感知雷达因子与雷达辅助重力归一化对齐，增强偏航可观性并抑制长期漂移。<br>
◆ 引入退化感知图像增强、B样条雷达辅助本体感知骨干、自适应权重和在线外参标定，实现故障与退化感知融合。<br>
在公开和自采数据集上，RAGNAROK在恶劣条件下表现鲁棒并优于现有最优基线。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11236">Low-Cost Sensor Calibration for Indoor Air Quality Monitoring: A Dataset, Evaluation Scenarios, and a Lightweight Model</a><p>本文聚焦低成本室内空气质量监测中因非线性失真、噪声和时间漂移而必需的校准问题。传统严格成对校准要求每个部署位置共置参考传感器，且未考虑时空异质性。为此，作者发布了一个为期六个月、覆盖五个地点的多变量室内空气质量数据集，同时包含低成本与参考传感器测量及上下文元数据。<br>
◆ 基于该数据集定义了参考高效、位置迁移、长期漂移和事件条件四种评估场景，系统考察空间泛化以及对渐变和突变分布偏移的鲁棒性。<br>
◆ 由此推导设计需求，并提出一种结合输入窗口压缩、残差时序融合与特征融合的轻量时序模型。<br>
实验显示该模型在四类场景中均实现强校准性能，并保持较低的边缘推理成本。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10409">RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments</a><p>◆ 提出RobotWorld，一个面向“机器人使用”的多模态智能体仿真基准，将指令与观察通过机器人接口转化为物理任务执行。<br>
◆ 覆盖84个任务，横跨操作、移动操作、运动、驾驶与空中控制，并设置显式交互预算和可执行成功检查。<br>
◆ 结合任务结果与执行轨迹分析，系统识别可迁移能力与阻碍可靠完成的缺口。<br>
◆ 发现智能体能构建图像分割、相机标定、空间估计和动力学计算等复杂感知控制流程，但这些能力无法稳定组合为成功行为。<br>
◆ 归纳出丢失任务相关物体状态、未纠正无效动作、恢复过晚、把未完成任务误判为完成等失败模式，并揭示Astra与Opus 5.5在不同任务类型上的优势差异。<br>
该工作既提供严格试验场，也给出实证能力缺口，为训练和设计更可靠的物理世界智能体确立具体目标。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10346">Hall Effect-Based Tactile Force Detection Sensor for Robot-Assisted Minimally Invasive Surgery</a><p>论文针对机器人微创手术中医生与器械机械隔离导致触觉反馈缺失的问题，提出一种可贴附于手术工具抓取面的紧凑型触觉力传感器。该传感器采用霍尔效应传感器与磁铁嵌入可变形弹性体接触层的设计，集成三个毫米级传感单元，并通过六自由度并联机器人完成校准。<br>
◆ 创新在于将霍尔效应与嵌入式磁铁、弹性体接触层结合，实现毫米级三传感单元的微型化力触觉检测。<br>
◆ 每个传感单元均能检测法向力和剪切力，平均RMSE为2.133 kPa。<br>
◆ 传感器在体模和离体猪组织上验证，可感知牵拉和滑移等触觉事件。<br>
◆ 该工作为力敏感机器人微创手术提供了小型化、可集成的霍尔触觉传感方案，有助于恢复手术触觉反馈。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09853">DeltaSplat: Iterative Gaussian Refinement for Pose-Free Feed-Forward 3D Gaussian Splatting</a><p>DeltaSplat针对无位姿前馈3DGS中相机误差传播导致高斯几何与光度不准的问题，提出轻量迭代细化模块。<br>
◆ 通过在当前高斯于输入视角渲染，并依据渲染残差迭代预测每个高斯的位置、不透明度和颜色更新，纠正单次预测误差。<br>
◆ 将每像素Plücker射线与渲染深度作为软几何先验，缓解仅凭2D残差无法确定3D修正的欠定问题。<br>
◆ 采用双分支卷积混合器融合上述先验与残差，并由按属性分头解码生成高斯更新，仅增加约2.2%参数且推理保持完全前馈。<br>
在DL3DV无位姿设置下达到26.64 dB PSNR，比最先进骨干提升1.75 dB，并超过有真值相机的基线，在6-24视图和所有相机模式下均有一致增益。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08425">MIM-VLA: Learning Physical Interaction Representations from Gripper Motor Feedback</a><p>MIM-VLA提出一种基于夹爪电机反馈的VLA架构，将近期电流、位置、速度和信号有效性编码为128维交互token，以显式表征接触后的物理响应。<br>
◆ 仅用电机信号预训练MIM，并借助人工审核的接触与交互阶段标签学习物理交互表示。<br>
◆ 该交互token只条件化SmolVLA的夹爪动作通路，保持机械臂动作和位置控制接口不变。<br>
◆ 同一token驱动MEM选择器VLM，对候选交互进行比较，生成基于证据的选择与解释。<br>
◆ 在真实实验中，它支持阻力比较、主动探测区分视觉相似的真品与复制品，以及轻柔抓取易碎物体并泛化到留出实例。<br>
在13对物体测试中，MIM-VLA以75.0%选择更高阻力物体，优于SmolVLA的48.8%，且无需额外触觉阵列、力扭矩传感器、校准力估计或直接电流控制。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.06813">Less Context, Better Geometry: Masked Geometric Encoder for Robust 3D Foundation Models</a><p>本文针对3D基础模型中全连接全局注意力的二次复杂度和跨视角噪声传播问题，提出掩码几何编码器MGE。它在训练时策略性丢弃帧token，并从预训练全上下文教师模型蒸馏，使模型在不完整跨视角上下文中学习更丰富、鲁棒的单帧几何表示。<br>
◆ 提出MGE，通过掩码全局注意力与教师蒸馏，增强遮挡和假相似视图下的鲁棒几何表示。<br>
◆ 引入中间监督机制，避免因上下文缺失导致性能下降，同时保持标准基准上的高性能。<br>
◆ 设计Anchor-Guided Adaptive token merging，保留代表性锚帧并合并冗余token，实现高效推理。<br>
◆ 在有限视角设置下实现推理加速，并比现有高效推理方法保持更高重建质量。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05604">Building A Multi-Sensor Platform For Autonomous Driving Research: Challenges and Lessons Learned</a><p>本文核心贡献是报告一个面向自动驾驶研究的灵活多传感器平台在开发与部署中的挑战和经验，为后续多传感器系统研发提供参考。它指出无论传感器类型如何，定制数据采集平台都会遇到机械设计、传感器标定、电源管理和时间同步等基础问题。作者总结采用GNSS授时与NTP协议实现系统级时间同步、面向不同配置的自定义标定流程，以及提升现场可靠性和数据完整性的设计实践，以增强可复现性与鲁棒性。<br>
◆ 以经验教训形式系统化呈现多传感器平台建设中的共性挑战，填补平台设计参考空白。<br>
◆ 提出基于GNSS授时和NTP协议的系统级时间同步策略，应对多传感器时间一致性问题。<br>
◆ 设计面向不同传感器配置的自定义标定流程，并融入提升现场部署可靠性与数据完整性的工程实践。</p></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2610.04552">Online Target-less Radar-LiDAR-Camera Extrinsic Calibration via Joint Optimization</a><p>本文研究雷达-激光雷达-相机系统的在线无目标外参标定，以提升复杂环境下多传感器融合的可靠性。针对现有无目标方法多面向单一传感器对、组合结果难以保证三传感器一致性，以及雷达稀疏噪声使雷达相关配对不可靠的问题，提出联合标定框架。该框架为每个传感器对构建残差并联合优化所有外参，以最小化整体残差，从而获得全局一致标定。<br>
◆ 提出三传感器联合优化框架，避免分步成对标定带来的不一致性。<br>
◆ 设计自适应雷达噪声滤波器，利用距离相关余量剔除虚假雷达回波。<br>
◆ 提出对应累积策略，跨帧聚合稀疏雷达对应，并在自建城市数据集上验证，较先进相机-激光雷达基线降低所有传感器对外参误差。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.06922">An Assessment of the Triangulation Capabilities of a Multi-Site All-Sky Infrared Camera Array</a><p>本文报告Galileo Project在拉斯维加斯附近部署三套全天空长波红外相机阵列，并建立多站三角测量管线以刻画天空目标。<br>
◆ 构建三站点、每站八台LWIR相机的IR-Dalek阵列，实现360度方位覆盖和公里级基线联合观测。<br>
◆ 提出逐时刻瞬时三维位置估计，以加权平方距离最小化融合同时视线，权重计入相机指向误差与目标距离。<br>
◆ 在LWIR缺乏恒星和固定地标的条件下，利用ADS-B飞机作为参考源完成内外参标定。<br>
◆ 设计多传感器轨迹关联方案，判定不同相机检测是否属于同一目标。<br>
◆ 用一周1650相机小时、2.1亿检测和530万轨迹验证，与ADS-B对比，三站解99%距离误差在5%内，单站对83%，并给出识别完整度随表观尺寸变化，50%阈值对应1.8像素翼展。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02580">Physical AI Smart Spaces: A Large-Scale Benchmark for Multi-Camera 3D Perception in Smart Spaces</a><p>本文提出Physical AI Smart Spaces，一个面向室内智能空间的大规模多类别多摄像头3D感知基准，包含超过280小时同步1080p视频、近1800个摄像头，覆盖仓库、医院、零售等场景。<br>
它提供多摄像头身份、2D/3D边界框、相机标定及可用深度等自动标注，并覆盖Isaac Sim合成、Cosmos Transfer外观增强、真实Sim2Real评估以及两个仓库部署中的时间同步、VGGT自动标定和跨摄像头3D框验证。<br>
◆ 首个同时提供大规模、多类别、多摄像头室内智能空间3D感知数据的基准。<br>
◆ 建立从合成生成、外观增强到真实部署、标准化提交与排行榜的完整评测流程。<br>
◆ 提出HOTA的3D实例化，将2D框跟踪评估扩展到3D位置和3D框。<br>
◆ 通过AI City Challenge基线展示从仅行人3D位置跟踪到多类别3D框跟踪的演进。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.01438">The Impact of Processing Parameters on High-Accuracy Measurements in UAV Photogrammetry</a><p>本文针对无人机摄影测量中处理流程，尤其是光束法平差参数设置对高精度测量影响研究不足的问题，开展系统性全因子实验。研究基于1.5年、220公顷区域内10个无人机数据集，评估768种处理变体和8个关键参数。结果显示最终三维精度差异巨大，最佳RMSE为16毫米，最差达303毫米，最关键因素为地面控制点数量、额外相机检校校正及PPK GNSS确定相机投影中心坐标。研究还评估工作流优化对位移、倾斜变化和水平应变确定的影响，随机位移误差稳定在约6-7毫米，系统误差在各轴降低超过一半，垂直中位绝对误差由14毫米降至7毫米。<br>
◆ 首次开展大规模、面向实践的处理参数选择评估，揭示其对摄影测量产品和变形指标确定精度的深层影响。<br>
◆ 提出可操作的优化建议，支撑更稳健、可重复的高精度无人机摄影测量监测工作流。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39627">Introduction to Computer Vision</a><p>这本书以代码优先方式介绍计算机视觉，覆盖经典二维图像处理、经典三维视觉与深度学习三大部分，组织为44个短章。<br>
◆ 从第一性原理逐步构建主题，涵盖图像算术、形态学、卷积、金字塔、频域滤波、特征检测、光流、立体视觉、投影几何、相机标定和运动恢复结构。<br>
◆ 完整串联现代深度学习脉络，从单个神经元到卷积网络、反向传播、经典架构、迁移学习、目标检测、语义与实例分割，并延伸至混合精度与并行训练等工程实践。<br>
◆ 所有技术均用Python和NumPy或PyTorch直接实现，并与OpenCV或PyTorch库函数数值对照，使数学原理与真实及合成数据上的具体行为可见。<br>
◆ 材料借助AI从免费在线课程笔记提炼，将大量工作代码压缩为简明数学阐述，同时保留可验证、可复现的结果。<br>
它可作为学生和从业者理解计算机视觉算法及其Python实现的自包含参考。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.34302">CAT-Free: Multi-View Pedestrian Localization without Calibration, Annotations, or Target-Scene Training via Adaptive Geometric Filtering</a><p>CAT-Free提出仅用同步RGB视频即可完成多视角行人定位，无需相机标定、位置标注或目标场景训练。<br>
◆ 它从视频自动估计相机配置，并融合多相机观测估计行人位置。<br>
◆ 针对自动估计误差，引入两个自适应几何滤波器，阈值由输入序列自动确定，剔除不可靠定位。<br>
◆ 在WildTrack、MultiviewX和GMVD上分别取得82.5、84.5、65.7 MODA，且能跨场景无重调迁移。<br>
◆ 定位不确定性可有效预测MODA，相关系数r=-0.98，提供无需标签的可靠性估计。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36779">DRHeC: Differentiable Rendering for Hand-Eye Calibration with RGB-Based Gradients</a><p>本文提出DRHeC，一种基于RGB的可微渲染手眼标定框架，用于解决传统标记法依赖标记精度、无标记学习法依赖网络特征，以及现有可微渲染使用二值掩码导致细节丢失、优化不稳定和易陷局部极小的问题。<br>
◆ 提出RGB可微渲染框架，融合颜色与掩码几何特征，提供更丰富的几何和外观线索，提升标定精度与优化稳定性。<br>
◆ 提出掩码引导的图像到图像翻译方法，在翻译过程中显式保持颜色与几何一致性。<br>
通过仿真和真实实验验证，该方法具有较强精度与鲁棒性，并明显优于现有可微渲染方法。<br>
在UR5e真实实验中，抓取成功率达88.9%，插入成功率达57.4%，分别比EasyHeC高46.3和48.1个百分点。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29214">From WPT to Encrypted Telemetry: A Battery-Free Backscattering-based Polarimetric Wireless Sensor</a><p>本文提出一种由辐射式无线携能供电的室内无电池无线传感节点，面向安全、节能的主动感知。该节点集成温湿度、气压和VOC测量，并由低功耗MCU完成校准、VOC指数计算、载荷格式化和AES-128加密。实验表明，多传感器读出与加密传输可靠，且完整感知-计算-加密-传输周期能耗极低。<br>
◆将无电池传感从简单采集回传推进到具备节点计算与AES-128加密保护的安全遥测。<br>
◆在同一低功耗平台上融合多参数环境感知、VOC指数推导、数据格式化与加密传输。<br>
◆提出1-bit控制的反向散射整流天线，同时完成辐射WPT能量收集并产生正交极化反向散射信号，实现稳健极化通信。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.31754">Calibration-Free Surface Normals Estimation in Vision-Based Tactile Sensing using Universal Photometric Stereo</a><p>本文提出一种免标定的视触觉接触表面法向估计方法，利用通用光度立体神经网络直接从触觉图像推断法向。作者在三种不同光学系统传感器上验证了跨传感器适用性，并在金属球、自然纹理物体及Dome形Digit 360实验中取得平均角误差6.56°、10.66°和10.18°的结果。这表明在充分照明下，仅用合成数据训练的模型也能稳健估计真实接触面法向。<br>
◆ 提出免标定的通用光度立体框架，直接估计接触面法向，免除物理探针标定。<br>
◆ 证明通用方法可跨不同光学系统传感器迁移，并匹配标定基线的精度。<br>
◆ 为不同视触觉传感器建立统一接触面表示，推动可迁移触觉感知。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.27006">Laser-Tracker-Assisted Camera-to-Robot Calibration for Mobile Robots</a><p>本文提出一种激光跟踪仪辅助的移动机器人相机手眼标定方法，将激光跟踪仪的三维计量与相机的二维观测相结合。该方法在作者此前面向地面观测移动机器人的标定工作基础上，给出了在跟踪仪定位的移动机器人坐标系中估计相机位姿的广义公式。<br>
◆ 将激光跟踪仪三维计量与相机二维观测融合，用于移动机器人上的相机外参标定。<br>
◆ 通过串联多个标定目标，放松了先前方法对机器人和相机配置的假设与限制。<br>
◆ 提出更通用的相机到机器人标定框架，可支持多种配备相机的移动机器人系统。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25625">From Instrument-Mounted Demonstrations to In-Vivo Execution: Learning Bimanual Laparoscopic Appendectomy Without Robot-Collected Demonstrations</a><p>本文提出从手持腹腔镜器械演示到活体执行的端到端流程，将术中器械运动捕获并用于训练手术机器人策略，在活兔上验证。<br>
◆ 设计仅装在标准腹腔镜器械杆上的状态记录器，融合惯性、飞行时间与霍尔传感器，无外部相机或追踪器即可恢复器械位姿和钳口状态。<br>
◆ 构建传感器延迟测量与对齐数据管道，以机器人真值校准各通道并生成观察-动作对。<br>
◆ 使用微调DINOv3骨干的扩散策略，并通过由离体兔阑尾深度图重建的物理模拟器闭环选择设计。<br>
◆ 在849条四只活兔演示上重训练，部署于另四只活兔并带电外科，医生选择手术阶段，四只中三只完成阑尾切除。<br>
◆ 证明机器人无需采集演示，仅作校准时序参考和执行器，医生自身器械演示足以训练、选择并部署双臂活体手术策略，且公开两个演示数据集。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23418">HEARTH: An Object-Centric RGB-Thermal-3D Dataset for Temperature-Aware Robot Manipulation</a><p>HEARTH 是一个以物体为中心、同时包含 RGB、热成像与 3D 几何并带真实温度测量的机器人操作数据集，覆盖 18 类日常物品的 90 个物体和 145 个状态。<br>
◆ 构建了将表观表面温度经相机标定和位姿迁移映射到重建网格的采集流程，并提供原始温度、相机参数、RGB 纹理网格与热纹理。<br>
◆ 基于这些资产构建三个 LIBERO 衍生任务并采集 1,200 条演示，用于微调预训练 VLA 模型 π0.5。<br>
◆ 通过消融证明热观测对温度相关物体选择任务有效，成功率从仅 RGB 基线的 35.0% 提升到 75.0%。<br>
这些贡献表明 HEARTH 能支持温度感知的机器人操作学习，并可用于训练策略遵循温度相关指令。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.07516">P$^2$Calib: Utilizing Pattern Priors for LiDAR-Camera Extrinsic Calibration</a><p>本文提出P2Calib，一种利用标定板CAD模型提供的模式先验来提升激光雷达与相机外参标定精度的方法。针对传统四孔标定流程中激光雷达侧孔中心提取受稀疏角覆盖与混合像素影响的问题，该方法将已知孔半径作为拟合约束，有效防止中心估计在数据稀疏时发生退化。进一步地，P2Calib将四个孔的刚性矩形布局作为全局一致性约束，用于修正各孔之间的残余误差。上述两种先验被集成到一个包含完整标定流程的交互式工具中。在模拟与真实数据集上的实验表明，相比基线，联合配准残差分别降低90%和82%，留出重投影误差分别降低96%和77%。代码与数据已公开。<br>
◆创新点一：将已知孔半径作为拟合约束，缓解稀疏角覆盖导致的孔中心估计退化。<br>
◆创新点二：利用四孔刚性矩形布局作为全局一致约束，消除跨孔残余误差，提升整体标定精度。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.22619">GaitVista: Reliability-Aware AI Measurement toward Accessible Longitudinal Gait Assessment</a><p>GaitVista提出一种面向可及纵向步态评估的可靠性感知测量层，核心是避免传感失效被误判为患者变化。<br>
◆ 它用轻量门控按关节和帧分配视觉贡献，综合相机覆盖、局部视觉质量、跨模态不一致和根运动连续性来估计可靠性。<br>
◆ 它将关节-帧可靠性显式暴露供检查，使多模态融合不再条件盲，并提升可解释性。<br>
◆ 在七种干净与退化传感条件下，它降低全身和下半身平均误差27.7%和27.8%，取得融合方法中最差条件最低误差，并将与关节-帧oracle差距从2.76至5.33厘米降至1.11厘米。<br>
在MoVi上，它是唯一可部署且同时优于两个单模态流的融合方法，标记支持误差较最强学习融合基线降低6.4%，并在TotalCapture上使双膝屈曲波形精度提升18.9%。<br>
惯性数据中位置和时间变化的磁干扰支持其可靠性前提，但研究仅限健康受控参与者且保留个体IMU校准，因此是迈向可及步态评估的进展，而非已验证临床应用。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.13812">GeomVLA: Unifying Scene, Motion, and Action in 3D</a><p>GeomVLA提出统一场景、运动与动作的VLA模型，在机器人中心3D坐标系中融合感知、潜在场景运动预测与动作生成。<br>
◆ 将预训练VLM特征借助深度和相机标定提升为空间接地的3D场景token，同时保留VLM语义表征。<br>
◆ 提出3D Scene Trajectory Denoiser，以任务为条件学习场景点未来3D运动的潜在表示。<br>
◆ 不直接开环执行预测轨迹，而是提取中间运动token，通过几何感知注意力条件化3D flow-based动作去噪器。<br>
实验上在CALVIN达SOTA，LIBERO和RoboTwin2.0有竞争力，真实操作无机器人动作预训练也超越强基线。<br>
消融表明仅未来运动推理不够，主要增益来自场景表示、运动预测与动作在感知到动作全流程中保持几何一致。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15227">Closed-form Bayesian homography estimation from noisy point correspondences</a><p>本文针对传统单应估计多只给点估计、不直接量化噪声不确定性的问题，提出一种快速的贝叶斯单应估计方法。该方法在点对应中显式融合测量不确定性与先验知识，并输出单应参数的后验分布，从而将不确定性传播到后续任务。<br>
◆ 提出面向噪声点对应的贝叶斯单应估计框架，可同时给出参数后验分布与不确定性量化。<br>
◆ 在齐次坐标下推导出单应后验均值的闭式解，显著提高计算效率。<br>
◆ 结合迭代贝叶斯策略处理模型非线性，扩展闭式结果的适用性。<br>
◆ 合成实验表明其在不同噪声条件下精度优于DLT，图像拼接实验验证了真实图像适用性并能额外提供不确定性信息。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14936">Comparing Trajectories from Positions Alone: Curvature-Based Time Alignment and Drift Error Metric</a><p>本文针对机器人领域参考轨迹难以获取、ATE/RPE依赖未明假设与参数而可能导致误导比较的问题，提出一套标准化、可靠的轨迹评估协议。<br>
◆ 提出基于曲率信号的新型时间对齐方法，仅凭位置信息即可比较轨迹。<br>
◆ 提出按行驶距离归一化的漂移误差度量，提升不同长度轨迹间的可比性。<br>
◆ 显式处理时间同步、采样对齐与外参标定，并通过敏感性分析量化其影响。<br>
该协议提升了状态估计、定位与SLAM中轨迹评估的严谨性、可复现性和标准化程度。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14861">Semantic Fibers and Cross-Gram Interference: A Calculus of Safety Drift in Overcomplete Representations</a><p>论文针对模型英文拒绝但忠实翻译下遵从的跨语言安全失败，提出用审计等价关系而非仅输出行为来刻画安全漂移。<br>
◆ 在给定商、表示、度量、特征字典、评分头、阈值和对比模型下，将安全漂移精确刻画为纤维内对比的交叉Gram泛函，其最坏值为支撑函数，间隔不变性由零化子条件给出。<br>
◆ 引入受杠杆对偶χ²=1/ℓ-1支配的内在校准暴露度量，把观察漂移分成可重校准的读取器故障、病态不可靠的精确校正和读取器无法消除的表示层碰撞三类。<br>
◆ 该分类表明相同观察暴露可能对应根本不同的修复判决，从而改变安全干预选择。<br>
◆ 框架可扩展到锥值安全头，并用非绑定换序恒等式诊断线性控制接口，其校准残差可预测未见状态与目标上的三控制组合误差。<br>
◆ 实验上该残差的中位Spearman相关达0.964，显著优于静态交叉Gram基线的0.269，验证其诊断与预测价值。</p></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.31646">Measurement-Error-Aware Causal Distributed-Lag Quantile Modeling of Indoor Air Pollution and Short-Term Lung-Function Deterioration</a><p>◆提出CAUSALQUANT-ASTHMA，一个面向室内空气污染与短期肺功能下降的测量误差感知因果分位数分布滞后框架。<br>
◆用稀疏参考测量训练非线性校准模型，降低低成本传感器暴露测量误差，留出暴露RMSE下降33.7%。<br>
◆用稳定化序列广义倾向权重处理时变混杂，估计暴露分配的因果对比。<br>
◆构建易感性调制、平滑且不交叉的分位数分布滞后模型，估计滞后特异与持续暴露对比。<br>
◆在五套半合成面板、150患者、每实现12600患者日上验证，剂量反应IAE为0.304±0.094，较最强基线改善24.2%，并获最低pinball损失1.065、零分位数交叉和78.1%覆盖。<br>
◆通过传感器噪声、缺失个人测量和隐藏混杂压力测试，确立方法可行性与可复现性，但强调需前瞻性外部验证，不能直接作临床部署依据。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12557">DRS-VPT: Directly Relocalizing in a Scan with Vision Point Transformers</a><p>DRS-VPT是一种面向基础图像到扫描配准的前馈Transformer架构。<br>
◆ 它统一预测扫描位姿、扫描点图及每台相机位姿和点图，并将它们统一表示在第一相机坐标系中。<br>
◆ 它引入粗到细的逐点与逐像素特征金字塔，实现扫描到首张图像的直接重投影对齐。<br>
◆ 该统一公式连接自动驾驶相机-LiDAR标定与室内相机到地图重定位等下游任务。<br>
实验表明，单一DRS-VPT在自动驾驶图像-LiDAR配准上达到最优，在室内重定位中无需训练地图特定权重也具竞争力，并具有强零样本迁移能力。<br>
定性结果还显示模型学到背面点遮挡等复杂扫描到图像投影特性。</p></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.10082">Automatic Reproducible Camera Intrinsic Calibration</a><p>本文提出全自动相机内参标定流程，可从采集数据中自动决定高质量图像与径向畸变阶数。核心贡献是无需人工筛选图像或指定畸变阶数，并通过迭代剔除与留出验证提升标定可靠性。<br>
◆ 采用迭代剔除机制，在当前候选图像集估计参数，并移除平均残差超过中位数若干倍的视图，且在每个候选畸变阶数下独立运行，使保留图像集与该阶数残差尺度一致。<br>
◆ 通过留出图像选择畸变阶数，固定内参与畸变、仅重估标定板位姿，确保新增畸变系数得到独立观测支持。<br>
◆ 集成上述步骤为交互式标定工具，支持全流程数据检查和参数估计。<br>
实验在自有相机数据与五个公开真实数据集上表明，图像筛选使留出重投影误差降低25%，阶数选择再降低5%，在四种配置中取得最低留出均值，且无需人工选图，并计划公开代码和数据。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.04348">Object Concepts Emerge from Motion</a><p>该论文提出一种受生物启发的自监督框架，从原始视频中的运动信息学习单张图像的物体中心表征，无需人工标注或相机标定。核心思路是用光流与聚类生成伪实例掩码，并通过像素级成对度量学习训练单图编码器，使静态图像也能保留实例身份与一致性。作者构建了七千多小时视频产生的四点二一亿帧带伪标签数据，并提出运动验证自训练方法，结合模型提议与运动证据扩展监督规模。最终将学习到的表征蒸馏至多种Swin骨干网络，在深度估计、三维检测、占用预测及规划任务上取得优于或媲美强基线的结果。<br>
◆ 首次利用运动边界作为物体级分组信号，将视频中的光流转化为监督静态图像编码器的伪实例掩码。<br>
◆ 提出运动验证自训练，融合模型输出与运动线索生成更可靠的大规模伪标签，覆盖四亿余帧。<br>
◆ 无需语义标注与相机参数，仅靠运动即可学习几何与实例敏感表征，开辟了视觉预训练的互补新路线。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.04200">Principia: Relational Physics Tests for Video Models</a><p>本文针对视频模型物理推理评估的难题,提出了一种基于相对关系而非绝对运动的新评估范式。核心思想是同一场景中两个遵循相同物理定律的物体,其运动关系应当具有可预测的标定无关性。<br>
◆ 创新点一:提出Principia基准,涵盖重力、弹性恢复、摩擦、转动惯量、抛体运动、动量、摆动和弹簧振子等八种牛顿物理现象,跨越平移、旋转、碰撞和振荡四类动力学,采用受控协议录制的真实场景。<br>
◆ 创新点二:设计了一种标定无关的一致性评分方法,直接在图像空间中量化物理违反程度,规避了帧率、物体尺度和相机标定等模糊因素的影响。<br>
◆ 创新点三:对六个当前最先进的视频生成器进行大规模评测,结果显示所有模型在Principia上得分均不超过0.42,而在VBench上却普遍达到0.8左右,暴露了现有模型物理推理能力的严重不足。<br>
◆ 创新点四:评估了视觉语言模型检测关系性物理违反的能力,最佳模型准确率仅为67%,多数模型表现接近随机水平,表明当前多模态模型对物理一致性的判别能力同样有限。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02705">A Top-Down Framework for Metric-Scale Athlete Localization from Single Broadcast Frames</a><p>本文针对超高清广播画面中运动员的尺度极端变化问题，提出了一种自顶向下的米制尺度定位框架，实现了从单帧图像恢复运动员世界坐标的精准定位。核心思路是将复杂的定位问题拆解为尺度归一化、关键点估计和几何反投影三个可控步骤，从而逐一攻克难点。<br>
◆ 提出边界感知自适应分块（Boundary-Aware Adaptive Tiling）方法，通过粗检测迭代扩展分块边界，保证目标完整包含，有效缓解极端尺度差异下的召回率下降。<br>
◆ 将RTMPose-X改造为骨盆与地面投影点的双关键点估计器，并重新设计门控注意力单元以适配这两个几何耦合点的联合预测。<br>
◆ 利用相机标定参数，通过确定性光线投射将二维地面投影反演为三维世界坐标，简洁地消除了透视畸变带来的残余误差。<br>
在公开测试集上，该方法取得LocSim 97.44和mAP 0.9128的成绩，较基线提升超过21%，为高分辨率体育分析提供了鲁棒解决方案。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.00745">Feed-Forward Multi-view Multi-person Reconstruction with Contrastive Human-Aware 3D Representation</a><p>本文针对非受限环境下多视图多人体重建的难题,提出了一种基于对比学习的自顶向下新范式,实现了鲁棒且高效的人体重建。<br>
◆ 提出统一的实例中心化人体感知三维空间,将多视图观测提升并融合到该共享空间中,通过跨模态对比学习同时完成相机标定、跨视图关联与人体重建,避免了传统自底向上方法对精确标定和显式匹配的依赖。<br>
◆ 设计空间对比学习策略,在三维空间中实现跨视图、跨模态的实例级特征对齐与分离,使对应关系推理、语义聚合和实例判别均可原生在三维空间内完成,显著提升了严重遮挡下的跨视图一致性与鲁棒性。<br>
◆ 以前馈方式从实例级三维人体token中回归SMPL参数,实现结构化人体模型的快速恢复,无需复杂的后处理优化流程。<br>
大量实验表明,该方法在具有挑战性的真实场景中能够实现准确、鲁棒且高效的多视图多人体重建。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2609.05498">Observability Analysis of Joint Steering and Extrinsic Calibration</a><p>本文针对平面自行车模型车辆，在同时估计车辆位姿、平面激光雷达外参和转向角偏差时，系统研究了系统的局部弱可观性。通过基于李导数的非线性可观性分析，分别考察了静止、直线、定曲率圆弧以及直线加圆弧组合运动。研究发现，静止和单一运动基元均存在不可观方向，而直线与圆弧组合运动可消除这些退化特性，使七状态系统达到完全局部弱可观。该工作为选取能充分激励转向与传感器外参的标定轨迹提供了理论依据。<br>
◆首次在统一框架下分析了转向角偏差与激光雷达外参联合标定的可观性耦合关系。<br>
◆明确了不同运动基元下位姿、外参平移与偏航角、转向偏差之间的不可观方向及耦合结构。<br>
◆证明了直线与圆弧组合运动能实现七状态系统的完全局部弱可观，并给出了理论判据。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28778">Adversarial Calibration Attack on Autonomous Vehicles</a><p>本文针对自动驾驶车辆相机-激光雷达在线标定过程，提出了一种新型物理攻击方法——对抗标定攻击（ACA）。传统AV攻击多假设标定准确，而本文创新性地揭示了在线标定模块作为新攻击面的安全风险，指出被污染的标定更新会在后续融合操作中持续传播，影响感知到规划控制的整个系统。<br>
◆首次将在线传感器标定识别为自动驾驶的关键攻击面，揭示被篡改的标定结果可在融合模块中长期持续造成系统性错误。<br>
◆提出ACA攻击，仅需单张对抗海报即可同时欺骗标定异常检测器以触发标定流程，并诱导标定估计器输出错误的变换矩阵。<br>
◆设计统一的联合优化框架，同时优化海报的几何形状与纹理，以满足欺骗检测器和误导估计器双重目标。<br>
◆在KITTI、nuScenes数据集上实现最高33.9度的旋转标定误差，CARLA仿真中导致车辆碰撞，并在真实Husky机器人上通过物理实验验证了攻击的有效性，充分证明在线标定是实际可利用且危及安全的关键攻击面。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.27860">From Perspective to Fisheye Depth Estimation and Open-Vocabulary Segmentation</a> · <a href="https://github.com/Suchisrit/DEX">代码</a><p>本文针对视觉基础模型在鱼眼图像上因径向畸变导致的性能下降问题，提出了一种将透视图像训练模型泛化到鱼眼相机的方法。该方法的核心是一组可学习参数 DEX，通过建模鱼眼畸变系数及潜在空间中的分布偏移，并利用自监督对齐损失将鱼眼图像的潜在特征转化为接近透视图像的特征，从而恢复高保真估计。DEX 具有架构无关和任务无关的特性，作者在单目深度估计和开放词汇分割任务上同时验证了卷积网络和 Transformer 架构的效果，在室内外鱼眼数据集上均显著优于基线方法。<br>
◆ 提出可学习的 DEX 轻量模块，显式建模鱼眼畸变系数与潜在空间分布偏移，将鱼眼特征向透视特征空间对齐，无需重新训练基础模型。<br>
◆ 设计自监督对齐损失，无需鱼眼真值标签即可实现跨域特征匹配，具有良好的实用性与可扩展性。<br>
◆ 方法具备架构与任务无关性，可同时适配卷积与 Transformer 框架，并覆盖深度估计与开放词汇分割两类任务。<br>
◆ DEX 的激活值可被解码为畸变系数，天然支持相机标定功能，实现一物多用。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26724">GeoMAD: Geometry-Aware Multi-View Anomaly Detection via Deformable Fusion and Distributional Alignment</a><p>GeoMAD针对多视角异常检测中的几何对应与分布一致性问题，提出了一个统一的多视角多类别框架，在2D特征空间内实现了兼具几何感知与分布一致性的高效融合。<br>
现有方法要么依赖体素融合带来高计算成本和类别特定假设，要么采用轻量级patch融合但缺乏连续的跨视角对应。GeoMAD通过两个核心模块解决了这一矛盾。<br>
◆ 提出跨视角可变形融合模块(CDFM)，直接在2D特征图上学习内容自适应、视角对特定的采样偏移，并结合多尺度窗口金字塔与图像全局参考采样，实现无需相机标定、体素构建或3D监督的层次化跨视角几何对应。<br>
◆ 引入分布视角对齐损失(DVA)，通过自监督方式将每个视角的瓶颈分布对齐至逐实例的视角中心目标，在无需像素级对应的情况下强制全局一致性。<br>
◆ 将局部几何对应与全局分布一致性结合，在保持2D特征学习效率的同时，桥接了两类极端方法的优缺点。<br>
在Real-IAD和MANTA-Tiny上的实验表明，GeoMAD在统一多视角异常检测中取得了优异的检测与定位性能。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26548">Camera Calibration Using Inaccurate and Asynchronous Discrete GPS Trajectory from Drones</a><p>本文针对利用无人机GPS轨迹对静止相机进行外参标定的问题，重点解决了三项核心挑战：GPS高度存在未知偏差、GPS与相机时间未同步、轨迹离散且需插值估计速度。作者将该问题建模为参数估计问题，统一求解相机偏航、俯仰、横滚角偏差以及GPS高度偏差和时间偏移量，并提出基于迭代最小二乘的极大似然估计器，能够在时间不同步的离散GPS轨迹条件下实现高精度标定。<br>
◆ 提出统一的参数估计框架，将GPS高度偏差、时间偏移与相机姿态偏差联合求解，避免分步标定的误差累积。<br>
◆ 设计基于迭代最小二乘的极大似然算法，可在时间异步条件下直接从离散GPS轨迹恢复连续运动信息。<br>
◆ 推荐一种优化的无人机飞行轨迹，使残余标定误差仅为测量标准差的14%，满足高精度应用需求。<br>
◆ 通过仿真验证估计结果达到克拉美罗下界，归一化估计误差平方统计可接受，证明算法具有理论最优性。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25401">PIVOT: A Multi-Trajectory Dataset and Testbed for Pose, Intrinsics, and Novel Viewpoint Evaluation in Real-World 3D Reconstruction</a><p>针对NeRF和3D高斯溅射等新视角合成方法在真实机器人、无人机和自动驾驶场景中评估不足的问题，本文提出了PIVOT数据集、配套处理流程与评估框架。<br>
◆ 提出多轨迹采集范式：对每个真实场景采用多样化的相机轨迹拍摄，同时保留传感器测量位姿与COLMAP优化位姿，以及标定与优化的相机内参。<br>
◆ 设计三大基准测试系列：已见与未见轨迹的新视角泛化能力、测量位姿与优化位姿的敏感性、标定内参与优化内参的敏感性。<br>
◆ 引入有向位姿空间倒角距离（directed pose-space Chamfer distance），用于量化训练位姿对评估轨迹的覆盖程度。<br>
◆ 发布PIVOT v1数据集，包含5个使用DJI Mini 4 Pro采集的真实场景，并提供基于Nerfstudio的开源处理与评估工具链。<br>
实验结果表明，已见轨迹上的保留视图与未见轨迹之间存在持续的质量差距，且重建质量对位姿来源和相机内参的选择表现出显著敏感性。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.25135">Extending Ground-Constraint LiDAR-IMU Calibration to Tilted Surfaces in a Continuous-Time Framework</a> · <a href="https://github.com/vkorotkine/licalib_tilted_ground">代码</a><p>本文针对地面车辆LiDAR-IMU标定中存在的退化运动问题，提出了一种可在倾斜地面上工作的无目标标定方法。传统方法假设重力向量与地面法向量共线，仅适用于平坦环境，限制了其在坡地等非平面场景中的应用。作者在连续时间框架下设计了新的地面平面残差项，不再依赖该共线性假设，使得车辆在倾斜路面上做平面运动时仍能获得充分激励并完成可靠标定。论文在Husky地面车辆数据集、M2DGR数据集以及越野车辆数据集上进行了系统验证，结果表明该方法在平坦和倾斜场景下均能改善标定重复性，在倾斜场景中提升尤为显著。<br>
◆ 突破传统平面假设，将LiDAR-IMU无目标标定方法从平坦地面扩展到任意倾斜坡面，显著拓宽了适用场景。<br>
◆ 在连续时间框架下重新设计地面平面残差，避免了重力与地面法向量共线的强假设，从而缓解了地面车辆标定中的退化运动问题。<br>
◆ 通过多平台多场景数据集验证了方法的通用性与鲁棒性，并在倾斜场景下实现明显的重复性提升。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.24130">Syn2RealTrack: Bridging the Gap Between Synthetic and Real-World Datasets for Online Multi-View Multi-Target Tracking</a> · <a href="https://github.com/SKKUAutoLab/aic26_mc3dp">代码</a><p>该论文针对多相机3D感知系统中合成数据到真实数据的域迁移难题，提出将传统上被笼统对待的合成-真实差距分解为三个可独立处理的环节：相机标定误差、物体形状先验偏差、以及目标数量已知这一封闭世界假设，分别给出局部修复方案。<br>
◆ 镜头畸变仅凭图像在无标定信息条件下恢复，无需额外标定设备或流程<br>
◆ 跨视角检测融合采用可见性加权的部件级描述子，对被遮挡部件主动弃权而非强行猜测，提升身份关联鲁棒性<br>
◆ 人体高度通过标定参数以闭式解直接求解，摆脱对合成数据集身高先验的依赖<br>
◆ 封闭世界基数先验与因果滤波器配合，自动消除先验引入的虚检框，避免下游误跟踪<br>
整套系统在不重新训练特征提取器的前提下，通过重新分配几何与外观之间的信任权重完成域适配，在AI City Challenge 2026 Track 1上取得52.0118%的3D HOTA成绩，验证了分解式适配策略的有效性。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22965">Simplified Cross-Modal Calibration for Heterogeneous Event-RGB Stereo Systems</a> · <a href="https://github.com/nhessenthaler/simple-evrgb-cal">代码</a><p>针对事件相机与RGB相机的异构立体系统标定难题,本文提出一种简单、无需运动的跨模态标定框架,核心思路是将事件时空信号转化为ChArUco几何可解析的伪帧数据。<br>
◆ 设计时间调制的混合ChArUco靶标,在显示器上交替呈现原始与部分混合图案,既可靠触发事件又使RGB相机连续可观测,避免了空帧问题,并将同步需求降低为粗略的触发对齐。<br>
◆ 将事件离散化为与RGB粗对齐的帧,经轻量去噪后直接复用标准ChArUco内外参标定流程,无需传感器或靶标运动、无需精确时间同步,亦无需计算昂贵的event-to-image重建。<br>
◆ 在混合不透明度、显示亮度、外部光照、视角及手持采集等多样化条件下进行鲁棒性评估,相比运动基线方法E2Calib+Kalibr和非运动基线方法Plasberg等,平均重投影误差分别降低44%和6%。<br>
◆ 在机器人眼到手标定案例研究中进一步验证实际可用性,即使在部分遮挡场景下仍能输出高度一致的变换矩阵与稳定的下游几何测量,显著简化了异构相机的部署流程。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16785">Calibration-Free Vehicle Speed Estimation: A Monocular Keypoint-Template Approach</a><p>该论文提出了一种无需标定的单目车辆测速框架，能够从普通视频中可靠地估计车速，且不依赖道路特征、相机标定或参照物，显著降低了部署成本。<br>
◆ 基于36关键点车辆模板与逐帧更新的单应性矩阵，将像素位移投影到度量空间，实现无需标定的速度估计。<br>
◆ 提出了两种互补的测速策略：纯关键点跟踪方法与结合密集空间聚合的扭曲光流方法，后者精度更高。<br>
◆ 采用YOLO关键点检测模块，在多源数据集上训练，提升了对不同视角和车辆外观的鲁棒性。<br>
◆ 在VS13和BrnoCompSpeed等公开数据集上，扭曲光流方法MAE分别达到15.0%和9.7%，去除外缘异常后降至11.7%和7.6%。<br>
该工作突破了现有视觉测速方法对道路条件和标定的依赖，为行车记录仪和智能手机等便携设备支持的低成本交通执法与公众参与式监督提供了可行方案。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15336">SAGE-OR: Semi-supervised Adaptive Scene Graph Generation for Operating Rooms</a><p>现有手术场景图生成方法依赖密集多模态标注和专用硬件，导致数据成本高昂且现有基准局限于仿真环境。本文提出特征为中心的SAGE-OR框架，在4D-OR基准上以76% F1匹配全监督基线，加入手部增强后提升至86%，与需密集监督的SOTA方法仅差4个百分点。<br>
◆ 将传统&quot;先检测后推理&quot;范式解耦为&quot;表征-推理&quot;范式，利用冻结基础模型将定位信息隐式编码于预计算特征中，完全消除定位监督需求。<br>
◆ 采用基于通用分割提示的半监督策略，通过提示驱动实现无监督上下文增强，可灵活加入手部等未标注实体，仅以提示级修改即可适配新类别。<br>
◆ 部署1500万参数轻量图变换器进行关系推理，训练仅需1.4小时，推理约1ms每帧，峰值内存低于2GB，适合手术室边缘设备运行。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09392">CableDex: Cable Length Estimation on Industrial Reels Using a Handheld Device</a><p>CableDex是一种基于计算机视觉的电缆长度自动测量系统，仅需通过手机拍摄单张照片即可估算工业卷盘上的电缆长度，取代了传统耗时且不准确的手工测量方式。该系统整合了相机标定、实例分割、姿态估计和体积计算四个核心模块，能够适应五种不同卷盘类型和多种电缆规格。团队基于1000张人工标注图像训练了实例分割模型，在测试中达到99.5%的mAP50，且推理时间仅5.66毫秒。在75个卷盘上的工业数据验证后，系统实现了4.90%的平均绝对百分比误差，满足行业通常接受的10%误差容限要求。<br>
◆提出端到端的移动视觉测量流程，将相机标定、实例分割、姿态估计与体积计算无缝集成，实现从图像采集到长度估算的全自动化处理。<br>
◆构建高精度实时实例分割模型，在自建数据集上达到99.5%的mAP50，单图推理仅需5.66毫秒，兼顾精度与运行效率。<br>
◆实现跨卷盘类型和电缆规格的强泛化能力，在五种卷盘类型上测量误差仅4.90%，优于行业10%的容差标准。</p></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06599">Toward surface-based registration of a virtual preoperative cutting guide onto the mandible for reconstruction surgery</a><p>本论文提出一种基于表面配准的无标记增强现实方法,将术前虚拟切割导板注册到下颌骨上,以替代传统的3D打印实体导板,降低成本与制作时间,并避免术中灭菌失败的问题。该方法利用HoloLens 2飞行时间相机采集术中部分点云,通过牙齿加权全局配准和非对称点对面ICP精配准两阶段流程,完成CT下颌模型与术中深度数据的刚体对齐,并将导板变换到HoloLens世界坐标系中以实现动态跟踪显示。<br>
◆ 提出面向经口入路下颌重建的无标记AR切割导板注册方案,利用牙齿作为最具辨识度的可见表面特征,扩展了表面配准的适用场景。<br>
◆ 设计两阶段配准策略:牙齿加权截断最小二乘全局对齐结合非对称点对面ICP精配准,无需安装标记点或手动选点。<br>
◆ 建立了包含30个靶点配准误差测点的盲法幻影评估协议,系统评估全暴露、中等暴露和仅牙齿暴露三种条件下的精度。<br>
◆ 报告了不同暴露条件下中位TRE分别为4.05、6.10、7.10 mm,显示延迟0.805秒,为AR替代实体打印导板提供了可量化的可行性证据。</p></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.05066">Beyond Reprojection Error: Camera Calibration with 3D Targets</a><p>本文提出了一种基于场景光线预测的相机标定框架,突破了传统二维平面标定的局限,适用于三维重建任务。作者推导了重建误差和交点误差两种基于光线的新型度量,结合自助法统计评估不同标定对象和标定流程,用于内外参标定。<br>
主要创新点如下:<br>
◆ 提出基于场景光线预测的标定框架,可灵活集成先进相机模型,并采用广义畸变模型更准确地刻画真实相机的物理效应。<br>
◆ 引入重建误差和交点误差作为新的标定评价指标,证明传统重投影误差可能是三维精度的误导性指标,光线度量提供更全面的评估。<br>
◆ 设计了一种正二十面体标定靶配合环形特征检测器,合成数据上平均交点误差降低约40%,且自助法试验中标定结果更稳定。<br>
实验表明广义畸变模型在标定精度上优于传统模型,但实际数据应用需依赖极高的制造精度。</p></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.04673">Differential 6-DOF Pose Estimation with Provable First-Order Immunity to Camera Calibration Errors</a> · <a href="https://github.com/zyoungszu/pami2026">代码</a><p>本文提出一种差分6自由度位姿估计方法，直接由帧间图像位移与已知3D控制点恢复平台运动，避免了传统3D-2D方法对外参标定误差的敏感性。主要创新点包括：<br>
◆通过差分透视投影方程与深度不变性近似，在SE(3)流形上建模运动，无需逐帧独立求解绝对位姿，并支持单目与多相机系统；<br>
◆理论上证明平移外参误差可精确抵消，旋转外参误差仅引入受标定误差、运动幅度和观测几何共同约束的有界扰动，实现一阶标定误差免疫；<br>
◆推导通用可观测性条件、Cramér-Rao下界及无偏一致性估计器，并明确近似有效性的适用边界。<br>
大量合成与真实实验表明，该方法在精度、鲁棒性和效率上均显著优于代表性PnP与广义PnP方法，单目求解器仅需5个控制点即可在0.5像素噪声下达到10.09角秒旋转RMSE和3.70毫米平移RMSE，双目求解器运行时间仅0.27毫秒。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.02309">CalibBEV: LiDAR-Camera Calibration via BEV Alignment</a><p>这篇论文提出CalibBEV，一种基于鸟瞰图(BEV)对齐的激光雷达与相机外参标定新方法，核心思想是将两种异构传感器数据统一到共享的BEV三维空间表示中，从而实现精确且鲁棒的跨模态标定。<br>
◆ 创新点一：构建统一BEV空间表征，利用模态专用网络分别从图像和点云中提取BEV特征，为跨模态几何对齐提供共同表达基础。<br>
◆ 创新点二：提出两阶段对齐策略，先隐式回归粗标定矩阵，再显式将一种模态的BEV特征对齐到另一种，逐步精化标定结果。<br>
◆ 创新点三：借鉴CLIP对比学习思想设计损失函数，约束两模态BEV特征在统一语义空间中对齐，有效缓解跨模态语义鸿沟。<br>
在KITTI和nuScenes基准上的实验表明，该方法将相对旋转误差分别降低51%和68%，相对平移误差降低80%和91%，全面超越现有基于点-像素匹配的方法，达到当前最优标定精度。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.01826">Multi-View Unified Camera Fields: Geometry-Shaped Action-Facing Representations for RGB-Only Multi-Camera VLA Policies</a><p>本文提出Multi-View Unified Camera Fields (MVUCF)，一种仅在训练阶段生效的多视角视觉-语言-动作模型框架，旨在解决现有方法将多相机token简单拼接导致动作表征缺乏度量深度且跨视角不一致的问题。其核心思想是在不同相机之间构建共享的、面向动作的潜在场，将几何信息直接注入到动作模块所使用的隐藏状态中。<br>
◆构建跨视角共享的动作导向潜在场，形成几何一致的多视角统一表征。<br>
◆设计坐标查询的深度目标，使度量深度可从隐藏状态中恢复。<br>
◆提出预处理感知的对应目标，对齐不同相机下观测同一物理点的token。<br>
◆训练阶段注入几何，部署时移除深度、校准及辅助头，原始RGB图零额外推理开销。<br>
在GR00T-N1.6设置下，MVUCF在LIBERO上达到98.9%，LIBERO-Plus提升22.4分，并在覆盖触碰、移动放置与接触交互三类动作的六个RoboTwin任务上平均提升23.3分，真实人形机器人实验进一步验证了其RGB-only部署的实用价值。</p></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.07553">Self Supervised Learning from Automatically Generated Demonstrations for Visual Robotic Manipulation</a><p>本文提出了一种面向视觉机器人操作的自监督学习方法，核心思想是让机器人围绕目标位姿自动生成演示数据，并直接从腕部RGB图像中学习相对位姿修正，从而摆脱传统方法对人工示教和标定的依赖。<br>
在数据采集层面，系统利用ROS 2与Isaac Sim自动生成带有位姿标签的图像-位姿对，无需显式的相机-机器人外参标定，并分别为平面精修和三维粗接近阶段构建了独立数据集。<br>
控制策略上采用由粗到精的两阶段框架，先利用含高度变化训练的三维模型完成物体接近，再使用平面数据训练的模型进行最终对齐。<br>
在仿真实验中，平面精修阶段将最终位姿分散度从9.69毫米降低至5.38毫米；真实UR5e机器人上对三个物体的端到端抓取实验在两种无旋转工况下分别取得66.6%和63.3%的成功率。<br>
主要创新点包括：<br>
◆ 提出机器人自主生成演示数据的自监督流程，无需人工遥操作或示教即可获得标签化训练样本。<br>
◆ 利用系统级同步机制规避显式手眼外参标定，降低了实际部署的工程门槛。<br>
◆ 设计粗到精双网络架构，分别针对三维接近和平面精修任务训练专用模型。<br>
◆ 仅依靠单帧腕部RGB图像直接回归相对平移与旋转，简化感知链路。</p></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27194">VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion</a> · <a href="https://github.com/cvg/vidmap">代码</a><p>本文针对无约束视频的相机标定和度量位姿恢复问题,分析了现有SLAM和SfM方法的局限性:SLAM对初始化敏感且通常需要已知标定,而传统SfM忽略图像时序信息,在视觉对称性和极端运动下鲁棒性差。论文提出VidMap系统,融合SLAM的强时序约束与离线SfM的全局优化灵活性,首次实现对任意长视频进行度量重建而不依赖标定参数。<br>
◆ 将时序顺序作为一等公民用于可靠的回环闭合,克服视觉对称性和极端运动导致的误匹配<br>
◆ 引入宽基线稠密图像匹配技术,提升帧间对应关系估计的精度和鲁棒性<br>
◆ 在全局优化中融合单目深度先验约束,实现无标定视频的度量尺度重建<br>
◆ 综合采用全局捆绑调整策略,兼顾SLAM的因果稳定性和SfM的全局最优性<br>
在多个具有极端运动和视觉对称性的数据集上的实验表明,VidMap在鲁棒性和精度上均显著优于当前最先进的SLAM和SfM方法,无论相机标定是否已知。</p></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2608.04028">Lindblad-Inspired Multi-Timescale Reservoir Computing with Separable Rotation and Dissipation</a><p>本文提出了一种受Lindblad方程启发的多时间尺度回声状态网络，通过将开量子系统动力学原理与结构化状态空间建模相结合，解决了传统储层中信号混合、记忆保持与稳定性耦合在单一随机矩阵中的问题。核心思想是将循环算子分解为精确离散化的阻尼旋转模态，使旋转（控制相位混合）与衰减（控制记忆丧失）成为相互独立的设计变量。<br>
◆ 基于精确离散化阻尼旋转模态构建循环算子，将旋转与衰减解耦为两个独立可调的设计变量，分别控制相位混合与记忆丧失。<br>
◆ 通过正交模混合保持矩阵法向性，使衰减谱直接决定回声状态稳定边界，无需后验谱半径缩放即可获得全局稳定性保证。<br>
◆ 引入受Lindblad开放系统动力学启发的结构化储层设计框架，使混合、记忆、稳定性成为显式且可独立调控的物理量。<br>
实验表明，该方法在十组对齐种子下，在有界NARMA-20上取得最佳固定储层性能，在Lorenz-63上获得最低平均误差，并在多种基准上保持竞争力；消融研究证实旋转增强状态多样性，耗散提供受控遗忘并改善预测条件。</p></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22773">Metric Surface Reconstruction of Neurosurgical Scenes from Monocular Operating Microscope Images and Microscope Pose</a><p>本文提出了一种基于单目手术显微镜图像与导航系统提供的显微镜位姿数据来恢复神经外科术野度量级三维几何结构的方法。研究团队在体模实验中，利用ZEISS Pentero 800显微镜与Brainlab颅脑导航系统采集同步图像与位姿信息，在内外参标定后采用预训练的Depth Anything 3基础模型进行深度估计，再经点云融合与泊松曲面重建获得三维表面，并与结构光扫描和CT结果进行对比验证。实验结果表明，深度术野体模重建精度在1.95–2.33 mm之间，直接暴露表面体模精度可达1.02–1.52 mm，达到毫米级重建水平。<br>
核心创新点如下：<br>
◆ 提出将常规单目显微镜视频与导航系统位姿数据相结合的无需专用硬件改造的度量级三维重建流程。<br>
◆ 首次将基础深度估计模型（Depth Anything 3）零样本应用于神经外科术野重建，验证了无需任务特定微调的可行性。<br>
◆ 将该方法用于术野暴露的客观量化评估、图像融合及工作空间表征，为未来手术器械设计与术中导航增强提供了技术基础。</p></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21071">TransBiolab: A Real-World Multi-View Dataset of Cluttered Transparent Biomedical Objects</a> · <a href="https://dualtransparency.github.io/TransBiolab/">代码</a><p>TransBiolab针对自主生物医学实验室中透明塑料器皿的视觉感知需求,发布了一个真实场景的RGB-D数据集,填补了现有透明物体数据集中多目标杂乱堆叠、遮挡与多视角标定联合评估的空白。该数据集包含来自98个场景的161,315帧图像和约103万条实例标注,涵盖15类实验室物品,提供6D位姿、完整与可见掩码、深度图及逐帧相机标定信息。<br>
◆ 首次构建真实世界杂乱堆叠透明生物医学物体的多视角标定数据集,综合了多目标、遮挡与多视角采集的真实实验室操作场景特征。<br>
◆ 沿物体类别、帧内物体数量和相机视角三个难度维度组织数据,便于系统性评估模型在不同操作复杂度下的表现。<br>
◆ 提供大规模细粒度标注(6D位姿、掩码、深度、标定),支撑分割、深度估计与补全、6D位姿估计及多视图推理等多任务基准测试。<br>
◆ 配套发布系统级机器人操作评估流程,使数据集可直接服务于透明器皿抓取与操控等实际应用验证。</p></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.22731">Calibration-Free 3D Multi-Camera People Tracking for Indoor Environment</a><p>本文针对多相机行人跟踪中传统手动标定效率低下的问题，提出了一种无需标定的统一3D多相机行人跟踪框架。该系统融合了YOLOX无锚框检测、BoT-SORT鲁棒跟踪、OsNet外观特征、HRNet姿态估计以及VGGT视觉几何变换器等多类深度基础模型，实现从原始视频直接推断三维几何结构。<br>
◆ 提出基于VGGT的无标定三维重建方法，直接从视觉数据恢复场景几何，避免对内外参标定矩阵的依赖。<br>
◆ 设计姿态引导的三维提升策略，将头部关键点投影至重建流形上，取代传统地面单应性投影方案。<br>
◆ 引入基于外观-几何联合代价与速度门控的分层聚类算法，实现跨相机的全局身份关联。<br>
◆ 在AI City Challenge 2024数据集上取得53.13%的HOTA分数，为纯视觉三维跟踪建立了强基线。<br>
该工作为大规规模无约束视频档案的自动化三维行人跟踪提供了新的解决思路。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.18578">Two-Stage Extrinsic Calibration of a Static Line-Scanning Lidar with a Rotary Platform</a><p>本论文针对静态线扫描激光雷达与旋转平台组合系统中的外部标定难题展开研究。核心贡献是提出两阶段标定方法，分别在静态和动态条件下自动估计旋转平台轴线相对于激光雷达坐标系的变换关系。该方法解决了工业精密扫描与检测场景中三维点云重建的关键问题，因为任何轴线标定误差都会直接导致物体几何失真。研究通过自制旋转平台与FMCW激光雷达采集的真实数据集进行了系统验证，并深入分析了算法在不同初始条件下的收敛特性。论文特别强调在静态配置下识别旋转轴的精确变换，这是构建高质量三维点云的前提。<br>
◆ 提出两阶段(静态与动态)外部标定框架，自动估计旋转平台轴线在激光雷达坐标系下的变换关系，无需人工精确测量初始位姿。<br>
◆ 在真实FMCW激光雷达与自制旋转平台上进行实验验证，系统评估了算法在不同初始条件下的收敛性与鲁棒性。<br>
◆ 解决了线扫描激光雷达仅能在固定平面内获取距离与方位信息、必须依赖相对运动实现三维感知时的轴线精确标定难题。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.10949">Unsupervised Detection of Entry and Exit Regions from Vehicle Trajectories for Camera-Agnostic Turning Movement Counts</a><p>本文针对交叉口转向流量计数中人工标注成本高的问题，提出了一种基于车辆轨迹的无监督出入口区域检测流水线。该方法通过聚类轨迹的起点和终点位置，生成持久的空间区域多边形，未来轨迹可通过点-多边形包含关系以线性复杂度进行分类，避免了传统轨迹聚类方法每次重新执行的问题。<br>
◆提出无需人工标注、相机标定或先验几何知识的无监督流水线，仅利用目标检测与多目标跟踪得到的原始轨迹即可识别出入口区域。<br>
◆将区域识别转化为对轨迹起终点的位置聚类，生成持久的区域多边形，显著降低分类计算成本并提升跨视角稳定性。<br>
◆设计包含六个可配置步骤的完整流水线框架，并通过对19152次执行的系统统计分析，识别出三个始终显著的关键参数，给出经验性推荐配置。<br>
◆在印度班加罗尔25个相机（含16个未见过的位置）和UA-DETRAC数据集上实现约3%的中位分类误差，GEH指标符合工程标准。<br>
◆验证了至少60分钟的校准片段结合高峰时段交通选取可进一步提升区域估计质量，证实了方法的实用性。</p></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11090">Why Low-Light Cameras Go Color Blind: Removing Color Bias in Raw Denoising</a><p>本文针对低光条件下的原始图像去噪任务,提出了一种无需相机校准的通用去噪框架。研究发现黑电平误差引起的颜色偏差是导致去噪性能下降和严重色偏的主要原因,这一发现为盲去噪问题提供了新的视角。<br>
◆ 提出了一个偏置估计网络,将黑电平误差作为全局特征从噪声输入中预测出来,从而实现相机无关、无需校准的低光原始图像去噪。<br>
◆ 在ELD、SID和LRID等多个数据集上取得优于现有盲去噪方法的性能,尤其在颜色校正方面表现突出,在某些情况下甚至可与需要更强监督的方法相媲美。<br>
◆ 揭示了广泛使用的SIDD数据集的ground-truth存在显著颜色偏差,会导致训练模型产生不真实的颜色还原。<br>
◆ 提出了一种新的ground-truth提取框架,以解决SIDD数据集中的颜色偏差问题,并在修正后的数据集上对现有方法提供了新的基准评测。</p></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.10551">Projection-Domain Sensitivity Analysis of Vertebral DRRs Under Intrinsic Calibration Perturbation</a><p>本文针对椎体透视成像中的几何标定问题,系统评估了内参标定扰动对投影域一致性的影响。研究采用基于CT的椎体模型与受控锥束成像几何,生成真实与扰动标定下的DRR对,通过解剖标志位移、轮廓距离、剪影重叠、图像相似度及2D-3D配准精度等多维指标,定量分析AP与LAT视图下的投影变化。<br>
◆ 提出基于合成框架的投影域标定敏感性分析方法,弥补传统重建域重投影误差指标的不足,为标定鲁棒性评估提供新视角。<br>
◆ 揭示了标定敏感性的强视角依赖性,发现LAT投影在形变与解剖位移上比AP投影更为显著,明确了脊柱成像中多视角标定的差异化要求。<br>
◆ 证实微小内参扰动即可显著降低下游2D-3D配准的旋转对齐精度,建立了标定质量与配准性能之间的直接定量关联,有助于提升图像引导脊柱手术的可靠性。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.05396">From Fixed to Free Cameras: Calibration-Free View-Robust Vision-Language-Action Model</a> · <a href="https://alibaba-damo-academy.github.io/CamVLA/">代码</a><p>该论文针对真实机器人部署中相机位置经常变化的问题,指出现有VLA策略依赖显式相机外参,导致在视角变化时脆弱难用,提出策略应自主推断相机位姿而非被告知。针对这一痛点,论文提出CamVLA模型,其核心思想是将操控控制与相机几何解耦。模型同时预测相机坐标系下的末端执行器动作以及6自由度手眼矩阵,通过确定性几何变换将两者合成为机器人基坐标系下的动作。该方法实现了免标定、免深度、单视角,部署时仅需单张单目RGB图像和任务指令。仿真与真实机器人实验均表明,CamVLA在多种未见视角下均能稳定提升任务成功率。<br>
◆ 创新点一:提出相机中心化的动作表征方式,直接在相机局部坐标系下预测末端执行器动作,实现与相机几何的解耦。<br>
◆ 创新点二:联合预测6自由度手眼矩阵,使策略能够自主推断相机相对机器人基座的位姿,无需外部标定。<br>
◆ 创新点三:通过确定性几何变换将姿态无关的动作与相机位姿估计组合,实现真正免标定、免深度、单视角的部署范式。</p></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.01633">Bridging 3D Gaussians and Semantic Occupancy for Comprehensive Open-Vocabulary Scene Understanding from Unposed Images</a><p>该论文提出COVScene框架，旨在从无位姿的稀疏图像中实现全面的3D场景理解，涵盖可渲染几何、开放词汇语义及自由/占用空间预测。核心思想是将可渲染的高斯原语与密集语义占据场通过可微分体素化在训练计算图中进行耦合，使体素正则化能够反向传播梯度到高斯的不透明度、几何和语义特征。<br>
◆ 提出可微体素化提升机制，将语义高斯在训练图内提升为体素，无需外部相机标定即可实现无位姿重建与体素级正则化协同优化。<br>
◆ 设计语义感知的几何Transformer与多任务高斯解码器，联合预测几何与多任务特征。<br>
◆ 引入几何基础模型蒸馏和占据熵正则化，在没有直接体素监督的情况下提升语义占据预测能力。<br>
◆ 在单一表示中同时支持新视角合成、开放词汇语义查询和语义占据预测三项任务，并在ScanNet和ScanNet++上取得竞争性渲染质量、更好的开放词汇分割与更强的语义占据预测效果。</p></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31019">Ground Plane-Aided Extrinsic Calibration of Inertial and RGB-D Sensors for Uncrewed Aerial Vehicles</a><p>◆本文提出了一种面向无人机IMU与RGB-D相机的无标靶外参标定方法，避免依赖棋盘格、专用设备和初始参数估计。<br>
◆方法利用深度学习进行地面分割，从RGB-D深度图中提取地面点并估计其法向量。<br>
◆核心创新是将地面法向量与加速度计测得的重力方向相结合，在鲁棒估计框架下求解传感器外参。<br>
◆该方法特别适合无人机在自然环境中的快速部署与在线/离线标定需求。<br>
◆实验表明，其性能优于MATLAB工具箱，并在无需棋盘格目标的情况下接近Kalibr的标定效果。</p></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29333">HiReFF: High-Resolution Feedforward Human Reconstruction from Uncalibrated Sparse-View Video</a> · <a href="https://iridescentjiang.github.io/HiReFF">代码</a><p>◆ HiReFF提出面向未标定稀疏视角视频的前馈式人体重建框架，可从四个相隔90°视角实现2K、360°动态人体视频重建。<br>
◆ 它将任务分解为稀疏视频前景3D Gaussian重建和高效高分辨率合成，避免传统逐场景优化或依赖相机标定。<br>
◆ 提出Scale-synchronized Camera Calibration，在多视角监督中同步尺度，缓解未标定输入带来的尺度歧义。<br>
◆ 提出Gaussian-wise Foreground Masking，通过调制每个Gaussian参数获得更干净的前景重建并抑制背景干扰。<br>
◆ 提出High-resolution Side-tuning，在主干保持0.5K计算量的同时实现低开销2K渲染，并显著优于现有方法。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28555">Robotic Arm-Based Spectral Sensing for Strawberry Positioning and Non-Destructive Sweetness Measurement</a><p>◆提出了一套基于机械臂的草莓光谱感知系统，实现草莓检测、定位、接近与无损甜度估计的闭环集成。<br>
◆系统结合YOLOv11s实时检测、RGB-ToF标定和掩膜-深度对齐，提升了果实三维定位的几何一致性。<br>
◆设计了定制化eye-in-hand手眼标定流程，将目标从相机坐标可靠转换到机器人基坐标，支撑稳定操作。<br>
◆采用路点搜索与增量式闭环接近策略，使传感器能够自动到达适合甜度测量的工作距离。<br>
◆实验达到88.10%的端到端成功率，检测成功率95.24%，目标被检测后的接近成功率为100%，验证了系统可行性。<br>
◆论文还指出当前主要瓶颈在复杂深度和反射条件下的有效感测区域提取，并为未来引入学习型策略提供了可扩展基线。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27892">Co-Optimization of Analog Kolmogorov-Arnold Networks for Low-Power Function Approximation in Flexible Electronics</a><p>◆提出模拟Kolmogorov-Arnold网络（AKANs），面向柔性电子中的低功耗多变量函数近似，适用于可穿戴与IoT传感端计算。<br>
◆通过硬件-软件协同优化，将电路级非理想误差纳入训练过程，使模型在实际模拟硬件偏差下仍保持较高精度。<br>
◆设计了软件与硬件双层剪枝方法，在减少样条参数和电路资源的同时降低面积与功耗。<br>
◆实验表明，剪枝不仅压缩硬件开销，还能通过正则化效应提升函数近似精度。<br>
◆在多个基准任务上实现最高55%面积节省和50%功耗降低，平均节省近30%，证明AKANs具备通用性和实用价值。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.25646">Calousel: Extrinsic Calibration of Non-overlapping Multi-camera Systems from Pure Rotation</a><p>◆论文提出Calousel，用纯旋转运动实现非重叠视场多相机外参标定，只需一块静态标定板，降低了传统大靶标或多靶标预先测量的部署成本。<br>
◆其核心思想是让各相机在不同时间依次观测同一标定板，并通过共享几何参考把这些非同步观测统一起来。<br>
◆方法引入潜在转台坐标系，并在SE(3)上构建三维误差的全局优化模型，以联合估计多相机外参。<br>
◆相比常见运动标定方法，该方案缓解了漂移误差、尺度不确定性和运动退化等问题。<br>
◆实验在受控相机架和真实车辆异构相机平台上验证，表明其在非理想旋转条件下仍具备较高精度和现场部署实用性。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23296">IOI: Decoupling Kinematics and Physics for Interactive World Models</a><p>◆ IOI提出一种混合式交互世界模型，将解析运动学先验与学习到的物理动态解耦结合，提升控制对齐和视觉物理合理性。<br>
◆ 它由动作序列显式计算正向运动学轨迹，避免纯数据驱动方法常见的时空漂移。<br>
◆ 论文将轨迹渲染为前、侧、顶三视角正交投影，无需外参标定，并通过多视角运动学聚合与注入模块引导视频生成。<br>
◆ 这种设计让生成器专注建模随机物理交互，而确定性运动由运动学先验保证，形成解析仿真与世界模型的协同。<br>
◆ 在RoboTwin和真实平台实验中，IOI实现了SOTA仿真效果、OOD零样本泛化，并可作为可靠策略评估器和合成数据来源。</p></td></tr>
<tr><td>2026.06.19</td><td><a href="https://arxiv.org/pdf/2606.21669">Online Learning of Robust Legged Odometry with Minimal Exteroceptive Supervision</a><p>◆提出一种即插即用的腿式里程计框架，无需显式外感-本体传感器标定，也不依赖平台特定运动学模型。<br>
◆利用成熟外感运动估计管线作为连续弱监督信号，在线训练仅基于本体感知数据的速度神经网络。<br>
◆将学习到的本体速度、可用外感速度与IMU通过Invariant EKF融合，提高状态估计稳定性与一致性。<br>
◆当视觉/激光等外感在退化环境中失效时，系统可自动切换到学习的本体模型，实现鲁棒连续里程计。<br>
◆在不同四足机器人上验证了方法的平台无关性和快速部署能力，展示其在复杂场景下的可靠运动估计效果。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20103">Geometry-Preserving in 3D Gaussian Splatting for LiDAR-Camera Extrinsic Calibration</a><p>◆ 论文针对无标靶LiDAR-相机外参标定中跨模态特征不足的问题，利用3D Gaussian Splatting构建可微的几何代理以支持外参优化。<br>
◆ 作者指出现有3DGS方法过度追求图像渲染质量，容易使高斯空间结构偏离真实LiDAR几何，从而影响标定精度。<br>
◆ 提出通过聚合多视角LiDAR观测生成稠密深度监督，增强高斯代理对真实度量几何的保持能力。<br>
◆ 设计了阻断光度梯度更新高斯空间参数的机制，避免视觉重建目标破坏LiDAR几何结构。<br>
◆ 在公开自动驾驶数据集上的实验表明，该方法在无标靶标定精度上稳定优于现有方法。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.15010">LV-Calib: LiDAR-Camera Extrinsic Calibration with Boundary-Response Modeling</a><p>LV-Calib提出了一种基于可打印平面标定板的激光雷达-相机外参标定框架，将视觉基准标记和圆形反射率边界作为共享观测载体。方法自动裁剪背景点、估计标定板平面，并通过强度与几何约束迭代精化激光雷达侧三维特征点。<br>
◆ 创新点1：提出基于可打印平面标的共享观测载体，融合视觉基准标记的索引测量与圆形反射率边界的激光雷达结构特征。<br>
◆ 创新点2：针对有限光斑和黑白反射率不连续处的混合强度回波，显式建模并精化加宽失真的过渡带，准确提取边界特征点。<br>
◆ 创新点3：构建加权重投影一致的外参优化，将图像观测保留在重投影域，激光雷达特征残差按精化置信度加权。<br>
◆ 创新点4：利用估计的过渡带和位姿对边界重叠样本进行偏航-俯仰-距离残差统计，实现激光雷达边界响应的定量标定。实验表明该方法达到亚像素重投影精度、毫米级激光雷达特征一致性，并提升里程计性能。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14619">StereoGeo: an end-to-end stereo camera calibration method</a> · <a href="https://github.com/meddourimane/StereoGeo-dataset">代码</a><p>本文提出了StereoGeo，一种基于端到端网络的立体相机标定方法。该方法能够同时估计左右相机的焦距与重力方向，以及它们之间的相对外参变换。<br>
◆突破了现有方法依赖标定板或结构化环境的限制，无需多视角设置即可完成双目标定。<br>
◆打破了传统方法仅局限于单目内参或外参估计的不足，实现了双目内外参的联合估计。<br>
◆扩展了GeoCalib算法，将深度神经网络特征提取与可微优化器进行有效整合。<br>
实验证明该方法在内参标定上极具竞争力，在外参估计上更超越了现有限于单目的方法。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.13127">Fully Distributed Multi-View 3D Tracking in Real-Time</a><p>本文提出MV3DT,一个面向重叠视野多摄像头网络的全分布式实时三维多目标跟踪框架。该方法摒弃传统集中式融合架构,通过点对点协同实现身份传播与遮挡恢复,有效解决了集中式方法在大规模部署时的计算瓶颈问题。在WILDTRACK数据集上达到94.3%的IDF1和93.3%的MOTA,性能与最先进的集中式方法相当,同时在100个摄像头规模下仍能保持30 FPS的实时性能,摄像头间延迟低于10毫秒,通信开销仅为2.2%。此外,该方法无需场景特定训练,仅依赖摄像头标定即可零样本部署于新环境。<br>
核心创新点如下:<br>
◆ 首次提出完全分布式的多视角三维跟踪架构,通过点对点协调机制取代中心节点聚合,从根本上消除了集中式方法的计算瓶颈。<br>
◆ 设计了轻量级模块化流水线,在每个摄像头节点本地执行单目三维感知、分布式多视图关联与协同融合,通过轻量消息传递实现跨节点协作。<br>
◆ 实现卓越的可扩展性,在100摄像头规模下维持30 FPS实时性能,通信开销仅2.2%,显著优于集中式方案。<br>
◆ 采用零样本运行模式,仅依赖摄像头标定信息,无需任何场景特定的训练或学习,可直接部署到新环境。<br>
◆ 在WILDTRACK基准上取得与集中式SOTA方法相竞争的精度,验证了分布式架构在保持高精度的同时具备规模化部署的实用价值。</p></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.08765">RGB-S: Image-Aligned Tactile Saliency for Robust Dexterous Manipulation</a><p>本文提出RGB-S框架，旨在解决机器人灵巧操作中视觉遮挡下稀疏触觉与密集视觉难以对齐的问题。与隐式学习跨模态对应的方法不同，该框架通过将物理接触显式锚定在图像域中来提升空间推理能力。<br>
◆利用机器人正运动学与相机校准，将触觉传感器位置直接投影到RGB图像平面，实现跨模态空间对齐。<br>
◆渲染受力调制的高斯显著图，有效建模由运动学与校准误差带来的空间不确定性。<br>
◆采用零初始化条件架构整合二维空间锚点，将物理接触先验注入视觉主干网络，同时保留预训练视觉表征。<br>
在严重视觉遮挡的仿真与真实灵巧操作任务评估中，该方法展现出更强的抗遮挡鲁棒性，真实世界实验成功率较最强隐式基线提升了26.7个百分点。</p></td></tr>
<tr><td>2026.06.07</td><td><a href="https://arxiv.org/pdf/2606.08666">Language as a Sensor: Calibrated Spatial Belief Estimation in 3D Scenes from Natural Language</a><p>该论文提出将自然语言作为一种新型传感器，以解决机器人视场外3D空间推理与多传感器融合的难题。<br>
◆提出语言传感器模型LSM，将语言描述及场景图上下文映射为多模态空间分布，通过混合权重编码指代歧义，分量协方差编码空间不确定性。<br>
◆提出概率建图框架VL-Map，将语言预测视为随机观测，并与机载感知在统一的置信度地图中进行深度融合。<br>
实验证明，LSM是唯一能够保持协方差估计处于校准状态的语言预测器。<br>
将LSM融合进VL-Map后，系统对目标物体位置的预测更加准确，真值目标上的概率质量比最强基线高出约70%。</p></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.08205">Empowering Feed-Forward Reconstruction Models with Metric Scale via Satellite Images</a><p>本文针对前馈三维重建模型只能恢复未知全局尺度几何的问题，提出了一种利用卫星图像作为全局度量参考的框架，无需依赖大规模度量标注或精确相机标定，即可解决尺度模糊问题。给定粗略的相机位姿，方法检索对应的局部卫星图像块，并通过双向跨视图交互机制将其与前馈重建主干网络进行深度融合。模型通过强制重建场景与卫星参考之间的一致性，同时推断绝对尺度、细化场景几何，并在度量坐标系下估计相机位姿。在KITTI、nuScenes和Oxford RobotCar上的实验表明，该方法在度量深度估计、多视角点云重建和跨视图相机定位任务上均取得一致提升，且在不同数据集和地理区域间保持了良好的泛化能力。<br>
◆ 利用易获取的卫星图像作为全局度量参考，摆脱对大规模度量标注和精确相机标定的依赖，降低了度量重建的实际应用门槛。<br>
◆ 设计双向跨视图交互机制，将卫星参考与前馈重建主干网络深度融合，实现尺度推断、几何细化与相机定位的联合优化。<br>
◆ 在多个自动驾驶基准数据集上验证了方法在度量深度、点云重建及跨视图定位任务中的有效性，并展现出跨数据集与跨地理区域的强泛化能力。</p></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.08154">SynthICL: Scalable In-context Imitation Learning with Synthetic Data</a><p>SynthICL提出了一种可扩展的上下文模仿学习框架，仅使用纯RGB合成数据训练机器人策略，无需深度传感、相机标定和真实世界数据，显著简化了数据采集流程。该方法构建了一套高保真合成数据生成管线，并基于此训练了一个流匹配（flow-matching）Transformer策略。<br>
在16个未见过的真实世界操作任务上，仅需测试时提供一条演示，SynthICL就达到了79%的平均成功率，超越了现有方法。此外，模型还通过预测下一子目标图像来增强视觉定位的精确控制能力。<br>
核心创新点如下：<br>
◆ 完全基于RGB合成数据训练上下文模仿学习策略，避免对深度信息和真实数据的依赖，大幅提升可扩展性<br>
◆ 构建高保真合成数据生成管线，为策略训练提供多样化且质量可控的任务演示<br>
◆ 采用流匹配Transformer作为策略架构，有效建模多模态动作分布<br>
◆ 引入子目标图像预测机制，使策略具备视觉前瞻能力，从而实现更精准的操作控制<br>
◆ 在仅提供一条演示的少样本设置下，于多个真实世界任务中取得领先性能，验证了合成数据训练策略向真实场景迁移的有效性...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.02274">Dexterity-BEV: Aligning 3D World and Actions for Generalizable Robot Policies Learning</a> · <a href="https://hnuzhy.github.io/projects/Dex-BEV">代码</a><p>本文针对端到端操作策略依赖2D输入且缺乏跨机器人和相机的3D空间对齐的局限性，提出了Dexterity-BEV方法。<br>
◆提出对齐顶点图与顶点频谱，利用相机标定和可选深度将2D视觉提升为像素级3D表示，融合了3D感知与2D大模型的泛化优势。<br>
◆提出将操作策略的输入输出对齐至共享坐标系，并创新性地构建鸟瞰图图像，生成对相机位姿变化鲁棒的视角不变表示。<br>
◆开发了全面的数据处理管线以实现大规模对齐，并引入了针对跨多种机器人、人类操作员和数据集轨迹的全新时间对齐方案。<br>
这些贡献共同缓解了输入输出的时空不对齐问题，显著提升了真实世界机器人操作的连贯性与泛化能力。</p></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.23699">A Geometry-Informed Computer Vision Method for Detecting and Examining Overtaking Vehicles From A Bicycle</a><p>该论文针对超车事件人工标注瓶颈，提出基于单目视频与几何约束的自动检测流水线，无需多传感器配置或相机标定。系统融合RT-DETR目标检测与ByteTrack多目标跟踪，通过基于透视投影原理的三阶段几何验证模块（方位角趋势、视尺寸增长、空间确认）滤除误检。在315个真实城市超车事件中取得97.8%召回率且零假阳性，平均提前2.44秒识别超车意图，84.1%超过1.5秒人类反应阈值。免标定横向距离估计方法在96个事件中达到13-14厘米误差，并发现33.3%的车辆横向通过距离低于5英尺法定阈值。<br>
◆ 基于单目视频与几何约束的自动超车事件检测框架，摆脱多传感器与标定依赖<br>
◆ RT-DETR检测与ByteTrack跟踪结合三阶段透视投影几何验证，显著降低误检<br>
◆ 基于边界框几何特征的免标定横向距离估计方法，实现厘米级测量精度...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04992">Multi-Camera AR Guidance System for Surgical Instrument Handling and Assembly: Investigating Workload and Efficiency</a><p>本文提出了一种用于手术器械处理与装配的多摄像头增强现实引导系统，旨在降低洗手护士的认知需求并提升操作效率。模拟手术的用户研究表明，该系统显著降低了护士的感知工作负荷，将任务完成时间缩短了21.3%，尤其使不熟悉器械的护士获益。<br>
◆提出了无需额外标记的多摄像头6D位姿估计与头戴式显示器原位可视化相结合的手术引导方案。<br>
◆采用纯合成数据训练6D位姿估计网络，利用已知物体实现连续相机校准，提升了算法的泛化能力与真实世界适用性。<br>
◆设计了原位工具提示定位与逐步装配动画，并创新性结合凝视选择与脚踏板实现步进切换，满足术中无菌交互需求。</p></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04376">FUSE-Flow: A Decoupled Framework for Calibration and Stateless Real-Time Multi-View Point Cloud Fusion</a><p>本文提出FUSE-Flow，一个将标定与实时多视角点云融合解耦的框架，解决了传统方法中二者紧密耦合导致的波动重建结果、累积误差和扩展性差的问题。核心贡献在于通过GMAC和FUSE两个协同模块，实现了无需标定板、密集图像或全局光束法平差的稀疏视角精确标定，以及线性时间内存消耗的无状态融合。框架中GMAC利用几何约束与多视图重建Transformer优化外参，FUSE则通过置信度加权和自适应空间哈希完成融合，且二者相互增强——精确位姿提升融合精度，置信感知融合修正标定偏差。在公共数据集和真实相机系统上的实验验证，FUSE-Flow在视觉效果、动态稳定性和可扩展性上均优于主流实时重建方法，为大规模实时三维重建提供了实用方案。<br>
◆ 解耦设计：将标定与点云融合拆分为独立模块，避免冲突的优化目标，实现针对性改进。<br>
◆ 几何对齐多视图标定（GMAC）：基于几何约束和Transformer实现稀疏视角标定，无需标定靶标、密集图像或全局BA。<br>
◆ 置信引导无状态融合（FUSE）：结合置信度权重与自适应空间哈希，确保线性时间与内存开销，且支持实时运行。<br>
◆ 双向增强机制：精确位姿提升融合准确性，同时置信度感知融合反向校正标定偏差，形成自优化闭环。</p></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01590">Effective Multi-sensor Conditioning for Street-view Novel-view Synthesis</a><p>本文提出StreetNVS视频扩散框架，解决现有街景新视角合成方法未充分利用多传感器信号导致偏离轨迹时画质下降的问题。该方法将稀疏激光雷达的精确度量几何、环视图像的密集外观与相机位姿进行有效融合。<br>
◆基于相对光线级位置编码的参考增强相机注意力模块，实现对上述三种信号的联合条件化处理。<br>
◆两阶段课程训练策略，通过逐步增加激光雷达稀疏度来提升模型鲁棒性。<br>
在Waymo数据集上，该框架在稀疏激光雷达条件下大幅超越现有基线，媲美使用十至百倍密集点云的方法，并能合成升降或旋转等极端偏离轨迹的连贯视频。</p></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31576">Joint Multi-Camera LiDAR Extrinsic Calibration via Learned Pairwise Initialization and Geometric Refinement</a><p>现有基于学习的相机与激光雷达标定方法通常独立处理各对数据，忽视了多相机平台的刚体几何耦合，导致系统层面不一致。<br>
◆提出了一种联合多相机激光雷达外参标定的两阶段框架，克服了独立估计导致的系统性不一致问题。<br>
◆结合深度学习匹配与几何优化，先利用CMRNext独立生成各相机的初始外参及密集2D-3D对应关系，再通过多帧光束法平差进行联合优化。<br>
◆在优化阶段引入重投影、单相机先验及相对位姿先验约束，成功将局部成对预测转化为全局一致的标定结果。<br>
实验表明该方法提升了单相机精度和相机间一致性，在KITTI数据集上实现了0.89厘米的平移误差。<br>
在域外Walkley数据集上，该方法将平移误差从108.6厘米大幅降至3.1厘米，验证了显式多相机耦合在单相机预测不可靠时的巨大优势。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28812">Beyond Binary: Sim-to-Real Dexterous Manipulation with Physics-Grounded Contact Representation</a><p>该论文针对接触密集型操作中触觉信号因仿真到现实差距难以有效迁移的问题，提出了一种基于物理原理的触觉表示方法。<br>
◆提出基于物理原理的压力中心触觉表示法，既保留了密集的接触信息，又对仿真到现实迁移保持鲁棒性。<br>
◆提出基于可微动力学的传感器校准方案，无需真实力测量即可估计触觉单元朝向以支持该表示。<br>
◆在多指手的插孔和平衡球等盲态任务中实现零样本仿真到现实迁移，性能显著优于二值接触和原始触觉基线。<br>
◆分析表明，基于该表示的策略能将物体质量等任务相关物理属性作为控制的涌现副产品进行编码。</p></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23580">Calibration-Informative Region Selection for Online LiDAR--Camera Calibration in Agricultural Environments</a><p>本文提出了一种基于支撑图的在线激光雷达-相机多模态标定方法，旨在识别真正约束外参的观测并剔除噪声。该方法将标定过程解耦为初始标定、跨模态残差提取、支撑图估计和支撑感知优化四个功能模块，并基于无目标方法MDPCalib和CMRNext实现了具体应用。<br>
◆提出密集标定支撑图，通过聚合对齐观测的跨模态一致性，突出标定证据持续可靠的空间区域。<br>
◆揭示标定证据在空间和语义上的非均匀性，证明了特定语义区域能提供比其他区域更强的标定线索。<br>
◆引入支撑感知优化机制，通过筛选标定信息丰富的区域进行精化，在KITTI数据集上有效提升了平移精度。</p></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23397">Joint Target-Less Intrinsic and Extrinsic Camera-LiDAR Calibration using Deep Point Correspondences</a><p>本文提出了首个完全无标定靶的联合标定框架，利用深度像素-点对应关系同时估计包含径向切向畸变的相机内参和相机-激光雷达外参。<br>
◆通过运动恢复结构实现相机内参的自动初始化。<br>
◆将相机与激光雷达的匹配推广至包含畸变的未知内参原始图像。<br>
◆将对应关系估计与内参和外参的联合非线性优化进行紧耦合。<br>
在KITTI数据集上的实验表明，该联合标定方法不仅有效恢复了精确的相机内参，还进一步提升了外参的标定精度。</p></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.14615">CalibAnyView: Beyond Single-View Camera Calibration in the Wild</a><p>CalibAnyView针对传统相机标定受限于受控环境及现有单视图学习法缺乏跨视图几何一致性的问题，提出一种支持任意输入视图数量的统一标定框架。<br>
◆构建了涵盖多相机模型、动态场景、真实运动轨迹与异构畸变的大规模多视图视频数据集。<br>
◆开发多视图Transformer预测密集透视场，并融入几何优化框架以联合估计相机内参和重力方向。<br>
◆通过显式建模跨视图几何一致性，突破了单视图限制，实现了对任意数量输入视图的支持。<br>
实验表明，该方法在单视图下鲁棒性强，多视图下性能更优，全面超越现有技术，为野外3D重建与机器人感知提供了可靠基础。</p></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13208">Calibration-Free Gas Source Localization with Mobile Robots: Source Term Estimation Based on Concentration Measurement Ranking</a><p>本文针对移动机器人使用低成本气体传感器时因环境干扰和非线性响应导致需频繁校准的问题，提出了一种免校准的气体源定位方法。<br>
◆提出基于浓度测量相对排名的新型特征提取算法，利用动态积累数据集中测量值的相对排序替代绝对浓度。<br>
◆通过比较收集数据与物理扩散模型之间的排名差异，估算整个环境中气体源位置的概率分布。<br>
◆该方法彻底消除了对气体传感器进行频繁校准的依赖，有效克服了传感器非线性响应和环境因素的干扰。<br>
高保真仿真和物理实验均表明，即使在使用未校准传感器的情况下，该方法也能保持一致的定位精度。<br>
这使得该技术在实际危险环境的应急响应与部署中具有极高的适用性和应用前景。</p></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.11900">Mobile Traffic Camera Calibration from Road Geometry for UAV-Based Traffic Surveillance</a><p>本文提出了一种轻量级流水线，将单目倾斜无人机交通视频转换为局部度量俯视图表示，从而实现车辆方向、速度、航向和动态3D立方体的估计。<br>
◆利用可见的道路几何特征计算图像坐标到度量地面坐标的单应性矩阵，避免了复杂的传感器标定。<br>
◆通过估计车辆与地面的接触点，将观测结果投影至俯视图，直接从单目视频中提取车辆运动学和三维几何信息。<br>
◆在UAVDT数据集上验证了该方法的有效性，为可部署的无人机交通摄像头及未来实时交通数字孪生系统奠定了实用基础。<br>
实验也指出了远场车辆对单应性误差敏感及单平面假设的局限性，表明目前手动验证仍比全自动标定更可靠。</p></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.09989">StereoPolicy: Improving Robotic Manipulation Policies via Stereo Perception</a><p>该论文针对单目视觉在机器人操作中缺乏可靠深度线索和空间感知的问题，提出了StereoPolicy框架以增强几何推理能力。<br>
◆提出直接利用同步双目图像对增强几何推理的框架，无需显式3D重建或相机标定。<br>
◆采用预训练2D视觉编码器独立处理图像，并通过立体视觉Transformer融合表征，隐式捕捉空间对应和视差线索。<br>
◆该框架可无缝集成基于扩散的策略和视觉-语言-动作策略，具有极强的兼容性。<br>
实验表明，该方法在多个仿真基准及真实机器人桌面与双手操作任务中，均一致优于RGB、RGB-D和点云等基线方法。<br>
该研究证实了双目视觉是连接2D预训练表征与3D几何理解的可扩展且鲁棒的模态。</p></td></tr>
<tr><td>2026.05.10</td><td><a href="https://arxiv.org/pdf/2605.09677">VFM-SDM: A vision foundation model-based framework for training-free, marker-free, and calibration-free structural displacement measurement</a><p>◆提出VFM-SDM框架，将视觉基础模型用于结构位移测量，实现无需任务特定训练、无需布设标记、无需人工相机标定的非接触式部署。<br>
◆框架结合VFM推断的相机参数估计与点跟踪，并通过三角测量重建结构多方向位移。<br>
◆引入结构几何约束，抑制不符合物理规律的偏差，提升位移估计的一致性与鲁棒性。<br>
◆构建了服役人行桥多模态现场数据集，并提出统一基准测试流程，增强方法评估的可复现性。<br>
◆实验结果显示其在竖向和横向位移上具有较低幅值误差、较高时间相关性和较小峰峰值误差，证明了真实场景下的应用潜力。</p></td></tr>
<tr><td>2026.05.06</td><td><a href="https://arxiv.org/pdf/2605.04809">Optimal Uncertainty-Aware Calibration for the AX=YB Problem</a><p>◆论文提出了一个面向AX=YB手眼标定问题的通用优化框架，能够同时求解并更新相关标定参数。<br>
◆方法基于李代数构建迭代算法，在优化过程中严格保持旋转和平移等结构约束，避免传统方法中约束破坏的问题。<br>
◆相比传统分步求解，该方法支持参数同步更新，并能获得近似全局最优解，提高了标定稳定性。<br>
◆针对真实工业场景中数据不确定性难以精确建模的问题，论文不直接建立噪声模型，而是引入相对不确定性度量来动态调整优化过程。<br>
◆论文还设计了有效的初值生成策略，以提升收敛效率、整体稳定性和估计精度。<br>
◆仿真和真实实验表明，该方法在高不确定性数据下显著优于现有方法，合成数据中精度至少提升67%。</p></td></tr>
<tr><td>2026.05.02</td><td><a href="https://arxiv.org/pdf/2605.01234">TT4D: A Pipeline and Dataset for Table Tennis 4D Reconstruction From Monocular Videos</a><p>本文提出了TT4D，这是一个大规模高保真的乒乓球4D重建数据集，包含逾140小时的单双打比赛视频及多模态标注。<br>
◆提出先提升后分割的全新重建流水线，通过学习型网络先将未分割的2D轨迹提升至3D再进行时间分割，解决了传统2D分割在遮挡和多视角下易失效的问题。<br>
◆设计的学习型提升网络具备推断球体旋转、处理不可靠检测以及在高遮挡下成功重建轨迹的能力。<br>
这种核心设计使该流水线成为目前唯一能从通用视角单目广播视频中重建乒乓球比赛的方法。<br>
通过球拍撞击时的姿态与速度估计及训练对抗回合生成模型两项下游任务，验证了该数据集的高保真度。</p></td></tr>
</tbody>
</table>

</details>

[2026-12](#m-2026-12) · [2026-11](#m-2026-11) · [2026-10](#m-2026-10) · [2026-09](#m-2026-09) · [2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06) · [2026-05](#m-2026-05)

<h2 id="m-2026-12">2026-12 · 12 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 12 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.16100">DebrisBench: Evaluating and Improving Robotic Grasping and Sorting of Construction and Demolition Waste</a><p>论文提出DebrisBench，用于系统评估机器人对建筑与拆除垃圾的抓取、材料识别和分拣能力，覆盖1400个留出仿真场景、真实照片识别及识别误差注入的分拣测试。实验表明零样本视觉语言模型识别单件最高77.5%、堆叠场景66.4%，而面向规则物体的抓取规划器在垃圾堆上明显失效，最优仅约88.1%，远低于上抓取oracle的96.8%。为此，作者提出一种面向深度抓取规划器的改进方法，结合失败尝试记忆、仿真训练的成功预测网络，并从抓取中推断吸盘摩擦与手眼标定误差。<br>
◆构建了首个同时评估桌面尺度垃圾堆抓取、真实图像材料识别和误差传播分拣的基准，揭示了现有视觉语言模型与抓取规划器在建筑垃圾场景中的显著性能缺口。<br>
◆提出失败记忆、仿真成功预测网络与摩擦/标定误差在线推断相结合的抓取改进框架，可拒绝高风险抓取并显著提升清除率与成功率。<br>
该方法将清除率从84.8%提升至94.3%，加入预测网络后达95.6%，拒绝可能失败抓取时以98%成功率清除90.9%，在真实Franka Research 3机械臂上清除84件中的83件。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14551">Rig Attention: Training-Free Multi-Camera Video Generation</a><p>论文针对文本到视频扩散模型缺乏多相机机位概念、分别生成导致场景不相关的问题，提出免训练的多相机视频生成机制Rig Attention（RigAttn）。<br>
◆ 将相机标定作为生成输入，使每个相机运行独立的冻结模型副本，并在自注意力中读取邻接相机的token。<br>
◆ 将邻接相机token的RoPE位置重映射到本相机视框内对应射线落点，并越过边界延续，避免共享位置造成的视图复制。<br>
◆ 每个视图保持全分辨率及独立提示或条件，即使相机间无共享像素也能组成同一场景。<br>
实验表明RigAttn是唯一在保持接近骨干模型单视图质量的同时连接各视图的方法，在指标和用户研究中总体排名第一。<br>
在nuScenes上，它以最低跨视图误差（MEt3R 0.306）优于测试的汽车生成器并具竞争力保真度，且机制可迁移到文本到图像和文本到音频。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14342">RayWrist: Geometry-Guided Wrist-Token Completion for Frozen Vision-Language-Action Models</a><p>RayWrist提出一种几何引导的适配器，在冻结预训练视觉编码器和策略的前提下补全缺失的手腕特征，从而缓解VLA部署时手腕视角不可用的问题。<br>
◆ 利用机器人相机几何选择以工具为中心的裁剪，并将局部交互线索组织到工具坐标系网格中。<br>
◆ 设计学习式读出模块，沿手腕相机射线聚合空间证据，以补全策略原生的wrist tokens。<br>
◆ 保持预训练权重不变，仅按需启用适配器，使同一策略可同时处理完整视角和缺失手腕视角。<br>
训练时引入全视角条件对齐；在LIBERO无手腕RGB下，RayWrist对π0.5和GR00T N1.7分别超过原生微调7.7和5.15个百分点，并在RoboTwin 2.0、双臂真实机器人上验证有效性，联合训练还改善了RoboCasa仅头相机学习。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12579">Spatiotemporal Synchronisation of an Onboard Multisensor System for Railway Perception and Mapping</a><p>本文提出面向铁路感知与建图的机车载多传感器系统，将相机、LiDAR、惯导与导航数据按时间戳关联并统一到Livox Avia坐标系。<br>
◆ 利用PTP将相机和LiDAR时钟同步至GNSS时间基准，并将独立计时的导航单元时间戳转换为UTC以实现数据关联。<br>
◆ 采用机械臂棋盘格标定相机内参、扫描匹配对齐双LiDAR，并以标准轨距约束LiDAR-相机初始外参。<br>
◆ 提出仅165万参数的LightCalibNet，通过多尺度跨模态匹配与置信加权几何优化精化外参。<br>
◆ 在KITTI和OSDaR23上验证大初始扰动下的鲁棒性，三轴平均绝对平移误差分别为0.57 cm和1.72 cm，三相对欧拉角平均绝对误差为0.04°和0.09°。<br>
◆ 在重载机车约15 km现场试验中实现毫秒级时间同步，并重建铁路走廊稠密彩色点云地图。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.12068">One-VIO: Intrinsics and Extrinsics Calibration-Free Learned Visual-Inertial Odometry for Any Lens</a> · <a href="https://rvp-group.github.io/one-vio/">代码</a><p>One-VIO提出了一种无需相机内参和相机-IMU外参初始标定的学习式视觉惯性里程计，可在任意镜头下在线估计内外参并稳定运行。<br>
◆ 采用统一相机模型直接跟踪未校正图像，覆盖超过180度视场，突破传统针孔假设。<br>
◆ 从一万多组真实镜头标定中学习镜头先验，缓解焦距与畸变之间的歧义。<br>
◆ 利用相机与IMU旋转相同角度的特性，在相机-IMU旋转未知时先用陀螺仪约束焦距。<br>
◆ 设计惯性后端从单位初值估计相机-IMU旋转、杆臂和时间偏移。<br>
实验表明，有官方标定时其精度在多数数据集上媲美最佳系统且失败序列更少；无标定时可跟踪两倍以上保留序列，精度仍具竞争力。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.07189">Cross-Calibration of the Effective Area of XRISM Instruments with NuSTAR, NICER, Swift, XMM-Newton, and Chandra Observatories Using PKS 2155-304 and G21.5-0.9</a><p>本文系统开展XRISM仪器有效面积的在轨交叉校准，以PKS 2155-304点源和G21.5-0.9延展源为靶标，并与NuSTAR、NICER、Swift、XMM-Newton和Chandra比较。<br>
◆ 首次联合点源与延展源，对XRISM有效面积进行多天文台交叉校准。<br>
◆ 同时完成XRISM内部Xtend与Resolve的本征流量一致性检验，并量化其2.3 keV以上差异约4%和7%、低能可达13%和18%。<br>
◆ 系统量化XRISM与五大现役X射线台在1至12 keV的流量偏差，并表明其与既往典型交叉校准偏移相当。<br>
结果显示PKS 2155-304与NICER/NuSTAR在统计误差内一致，与Swift在1-5 keV偏差达31%；G21.5-0.9多数仪器对不一致，仅Xtend-Swift和Resolve-Chandra在3-7 keV一致，与NuSTAR、Swift、Chandra、XMM-Newton偏差分别达12%、8%、6%、19%。<br>
这些结果为XRISM与其他卫星联合观测、低能校准及数据可信度评估提供了重要依据。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06487">Bayesian In-Situ Joint-Torque Sensor Calibration for Robotic Hands via Self-Consistency under Contact Constraints</a><p>论文提出一种面向多指机器人手的关节力矩传感器自主原位校准方法，无需拆卸系统或依赖专用外部测量硬件，仅通过多种构型下的指尖两两接触即可在数分钟内完成整手校准，加入一次外部参考测量后还能恢复正确的度量尺度。<br>
◆ 利用低维接触力旋量对相关手指关节力矩形成的自一致性约束，在完全不知道力旋量真实值的情况下完成校准。<br>
◆ 建立完整的贝叶斯校准框架，显式处理传感器不确定性和接触模型不确定性，并可融合可选的外部测量信息。<br>
◆ 给出系统的可观测性分析，为校准构型选择、外部参考需求及参数可辨识性提供理论依据。<br>
在DLR Hand II上的实验表明，该自动校准流程达到了与需拆卸手部的手动基准相当的精度，指尖力误差仅为0.39 N。<br>
该工作显著降低了多指手力矩传感校准的成本与门槛，并为仿真学习和 sim-to-real 迁移所需的可靠力矩感知提供了实用方案。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06050">Skip the Calibration Dance: Targetless Multi-Eye Hand-Eye Calibration from Routine Robot Motion</a><p>论文提出MEMS-HEC，用日常机器人运动实现无标靶多眼多尺度手眼标定，解决短运动片段尺度独立未知、难以单独标定的问题。<br>
◆ 将多眼多尺度短片段汇聚到相对位姿图中联合估计，实现无需标定靶标的常规运动标定。<br>
◆ 设计旋转半正定松弛、平移与尺度精确凸规划的两阶段求解器，并在每阶段检查最优性。<br>
◆ 给出秩与零空间可辨识性测试，明确剩余歧义仅为刚体平移或绕运动固定点的尺度放大。<br>
实验表明，相较各数据集更优的单尺度基线，方法将平均旋转误差降低73%至78%，平移误差在Gazebo降低98%、EuRoC降低72%、AUTOLab 01降低9%。<br>
在AUTOLab 01上旋转SDP以数值精度认证全局最优，同时发现局部求解器100次随机启动中有3次陷入严格次优极小。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04330">Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation</a> · <a href="https://github.com/yy-yi/StageCraft">代码</a><p>提出免训练的智能体框架StageCraft，让机器人在执行前先“排练”动作，从而把隐含的空间假设变为可检查对象。<br>
◆ 构建可重置的铰接3D场景沙盒，支持基于RGB、深度、掩码、相机标定和机器人状态的任务相关场景迭代重建。<br>
◆ 设计闭环排练机制，排练失败后检查原因并修正动作或场景，再重新规划。<br>
◆ 在执行前审查轨迹是否满足任务准则，并校验源观测时效与速度限制，执行观测再反馈更新场景。<br>
◆ 用排练与执行证据持续保留和精炼可复用场景资产、铰接模型与技能。<br>
在34类任务46个实例上成功21个（45.65%），排练占控制步骤61.6%，共享成功下较Agent-as-Policy减少55.7%手臂动作命令和12.0%原生步骤。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.41721">Checkerboard No More: Camera Self-Calibration from Robot Kinematics</a><p>本文提出HECK机器人-相机自校准方法，摆脱传统棋盘格和人工标定流程，可直接用于已记录数据。<br>
◆仅需深度图像、关节配置和机器人模型，无需棋盘格或真实标注数据。<br>
◆通过渲染候选变换下的机器人模型并与观测深度比较，用全仿真训练网络估计相机外参。<br>
◆利用机器人不同构型下变换固定而形状变化的特点，跨多个关节配置验证候选变换。<br>
◆训练强化学习策略在机器人可移动时主动选择信息量更高的构型，提高标定效率。<br>
◆完全无需真实训练数据，在三种真实设置中取得低于2厘米的中位误差，AUC较最强RGB基线提升8至29点。<br>
实机同等观测预算下，HECK使76%的25个相机放置误差低于2厘米，而棋盘格流程仅为40%。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.35802">A 360 Vision Dataset for Two-Wheeler-Centric Autonomous Driving in Mixed Traffic</a><p>本文提出Indi2Go，一个面向两轮车视角印度混合交通的360度视觉数据集，由电动滑板车搭载六个标定外部RGB相机采集前后侧及后方场景。<br>
◆构建约九小时原始录制筛选出的1080个场景、69段独立录制、59657个六相机时间戳关键帧和143万张图像，并包含中间扫描帧。<br>
◆提供相机标定、基于GPS/IMU/视觉惯性里程计的时间戳自车位姿，以及按录制不相交划分的训练、验证和测试集。<br>
◆给出自车运动预测基准：利用两秒离线位姿历史的多层感知机将三秒平均位移误差从恒速基线的3.684米降至3.327米。<br>
◆提出位姿历史分类器进行横向运动预判，宏F1达0.643，显著高于恒转弯率基线的0.394。<br>
◆建立38类、200场景人工核验2D检测基准，并评估单目深度一致性和车训练检测与规划模型的零样本迁移。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02807">RACE: Real-Time Adaptive Camera Calibration via Control Theory</a><p>本文提出RACE框架，用于从流式视觉观测中连续在线估计相机内参，以应对热效应、机械扰动、变焦对焦等引起的内参漂移。<br>
◆将在线相机标定建模为自适应估计问题，并给出严格的稳定性与收敛性保证。<br>
◆提出基于Lyapunov稳定的自适应更新律，在已知几何、无噪声和持续激励条件下实现全局指数收敛并恢复真值。<br>
◆不同于批量优化、启发式自标定和学习方法，RACE直接处理流式数据，无需训练数据、光束法平差或微调。<br>
◆将RACE与ORB-SLAM3耦合，并通过小增益输入输出分析刻画联合系统稳定性。<br>
在EuRoC、TUM RGB-D和EuRoC-Raw等实验中，RACE收敛快且抗内参漂移，耦合系统在初始扰动和中途扰动下分别最多降低中位ATE 23.58%和47.18%。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.16100">DebrisBench: Evaluating and Improving Robotic Grasping and Sorting of Construction and Demolition Waste</a><details><summary>摘要</summary>论文提出DebrisBench，用于系统评估机器人对建筑与拆除垃圾的抓取、材料识别和分拣能力，覆盖1400个留出仿真场景、真实照片识别及识别误差注入的分拣测试。实验表明零样本视觉语言模型识别单件最高77.5%、堆叠场景66.4%，而面向规则物体的抓取规划器在垃圾堆上明显失效，最优仅约88.1%，远低于上抓取oracle的96.8%。为此，作者提出一种面向深度抓取规划器的改进方法，结合失败尝试记忆、仿真训练的成功预测网络，并从抓取中推断吸盘摩擦与手眼标定误差。<br>
◆构建了首个同时评估桌面尺度垃圾堆抓取、真实图像材料识别和误差传播分拣的基准，揭示了现有视觉语言模型与抓取规划器在建筑垃圾场景中的显著性能缺口。<br>
◆提出失败记忆、仿真成功预测网络与摩擦/标定误差在线推断相结合的抓取改进框架，可拒绝高风险抓取并显著提升清除率与成功率。<br>
该方法将清除率从84.8%提升至94.3%，加入预测网络后达95.6%，拒绝可能失败抓取时以98%成功率清除90.9%，在真实Franka Research 3机械臂上清除84件中的83件。</details></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14551">Rig Attention: Training-Free Multi-Camera Video Generation</a><details><summary>摘要</summary>论文针对文本到视频扩散模型缺乏多相机机位概念、分别生成导致场景不相关的问题，提出免训练的多相机视频生成机制Rig Attention（RigAttn）。<br>
◆ 将相机标定作为生成输入，使每个相机运行独立的冻结模型副本，并在自注意力中读取邻接相机的token。<br>
◆ 将邻接相机token的RoPE位置重映射到本相机视框内对应射线落点，并越过边界延续，避免共享位置造成的视图复制。<br>
◆ 每个视图保持全分辨率及独立提示或条件，即使相机间无共享像素也能组成同一场景。<br>
实验表明RigAttn是唯一在保持接近骨干模型单视图质量的同时连接各视图的方法，在指标和用户研究中总体排名第一。<br>
在nuScenes上，它以最低跨视图误差（MEt3R 0.306）优于测试的汽车生成器并具竞争力保真度，且机制可迁移到文本到图像和文本到音频。</details></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14342">RayWrist: Geometry-Guided Wrist-Token Completion for Frozen Vision-Language-Action Models</a><details><summary>摘要</summary>RayWrist提出一种几何引导的适配器，在冻结预训练视觉编码器和策略的前提下补全缺失的手腕特征，从而缓解VLA部署时手腕视角不可用的问题。<br>
◆ 利用机器人相机几何选择以工具为中心的裁剪，并将局部交互线索组织到工具坐标系网格中。<br>
◆ 设计学习式读出模块，沿手腕相机射线聚合空间证据，以补全策略原生的wrist tokens。<br>
◆ 保持预训练权重不变，仅按需启用适配器，使同一策略可同时处理完整视角和缺失手腕视角。<br>
训练时引入全视角条件对齐；在LIBERO无手腕RGB下，RayWrist对π0.5和GR00T N1.7分别超过原生微调7.7和5.15个百分点，并在RoboTwin 2.0、双臂真实机器人上验证有效性，联合训练还改善了RoboCasa仅头相机学习。</details></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12579">Spatiotemporal Synchronisation of an Onboard Multisensor System for Railway Perception and Mapping</a><details><summary>摘要</summary>本文提出面向铁路感知与建图的机车载多传感器系统，将相机、LiDAR、惯导与导航数据按时间戳关联并统一到Livox Avia坐标系。<br>
◆ 利用PTP将相机和LiDAR时钟同步至GNSS时间基准，并将独立计时的导航单元时间戳转换为UTC以实现数据关联。<br>
◆ 采用机械臂棋盘格标定相机内参、扫描匹配对齐双LiDAR，并以标准轨距约束LiDAR-相机初始外参。<br>
◆ 提出仅165万参数的LightCalibNet，通过多尺度跨模态匹配与置信加权几何优化精化外参。<br>
◆ 在KITTI和OSDaR23上验证大初始扰动下的鲁棒性，三轴平均绝对平移误差分别为0.57 cm和1.72 cm，三相对欧拉角平均绝对误差为0.04°和0.09°。<br>
◆ 在重载机车约15 km现场试验中实现毫秒级时间同步，并重建铁路走廊稠密彩色点云地图。</details></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.12068">One-VIO: Intrinsics and Extrinsics Calibration-Free Learned Visual-Inertial Odometry for Any Lens</a> · <a href="https://rvp-group.github.io/one-vio/">代码</a><details><summary>摘要</summary>One-VIO提出了一种无需相机内参和相机-IMU外参初始标定的学习式视觉惯性里程计，可在任意镜头下在线估计内外参并稳定运行。<br>
◆ 采用统一相机模型直接跟踪未校正图像，覆盖超过180度视场，突破传统针孔假设。<br>
◆ 从一万多组真实镜头标定中学习镜头先验，缓解焦距与畸变之间的歧义。<br>
◆ 利用相机与IMU旋转相同角度的特性，在相机-IMU旋转未知时先用陀螺仪约束焦距。<br>
◆ 设计惯性后端从单位初值估计相机-IMU旋转、杆臂和时间偏移。<br>
实验表明，有官方标定时其精度在多数数据集上媲美最佳系统且失败序列更少；无标定时可跟踪两倍以上保留序列，精度仍具竞争力。</details></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.07189">Cross-Calibration of the Effective Area of XRISM Instruments with NuSTAR, NICER, Swift, XMM-Newton, and Chandra Observatories Using PKS 2155-304 and G21.5-0.9</a><details><summary>摘要</summary>本文系统开展XRISM仪器有效面积的在轨交叉校准，以PKS 2155-304点源和G21.5-0.9延展源为靶标，并与NuSTAR、NICER、Swift、XMM-Newton和Chandra比较。<br>
◆ 首次联合点源与延展源，对XRISM有效面积进行多天文台交叉校准。<br>
◆ 同时完成XRISM内部Xtend与Resolve的本征流量一致性检验，并量化其2.3 keV以上差异约4%和7%、低能可达13%和18%。<br>
◆ 系统量化XRISM与五大现役X射线台在1至12 keV的流量偏差，并表明其与既往典型交叉校准偏移相当。<br>
结果显示PKS 2155-304与NICER/NuSTAR在统计误差内一致，与Swift在1-5 keV偏差达31%；G21.5-0.9多数仪器对不一致，仅Xtend-Swift和Resolve-Chandra在3-7 keV一致，与NuSTAR、Swift、Chandra、XMM-Newton偏差分别达12%、8%、6%、19%。<br>
这些结果为XRISM与其他卫星联合观测、低能校准及数据可信度评估提供了重要依据。</details></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06487">Bayesian In-Situ Joint-Torque Sensor Calibration for Robotic Hands via Self-Consistency under Contact Constraints</a><details><summary>摘要</summary>论文提出一种面向多指机器人手的关节力矩传感器自主原位校准方法，无需拆卸系统或依赖专用外部测量硬件，仅通过多种构型下的指尖两两接触即可在数分钟内完成整手校准，加入一次外部参考测量后还能恢复正确的度量尺度。<br>
◆ 利用低维接触力旋量对相关手指关节力矩形成的自一致性约束，在完全不知道力旋量真实值的情况下完成校准。<br>
◆ 建立完整的贝叶斯校准框架，显式处理传感器不确定性和接触模型不确定性，并可融合可选的外部测量信息。<br>
◆ 给出系统的可观测性分析，为校准构型选择、外部参考需求及参数可辨识性提供理论依据。<br>
在DLR Hand II上的实验表明，该自动校准流程达到了与需拆卸手部的手动基准相当的精度，指尖力误差仅为0.39 N。<br>
该工作显著降低了多指手力矩传感校准的成本与门槛，并为仿真学习和 sim-to-real 迁移所需的可靠力矩感知提供了实用方案。</details></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06050">Skip the Calibration Dance: Targetless Multi-Eye Hand-Eye Calibration from Routine Robot Motion</a><details><summary>摘要</summary>论文提出MEMS-HEC，用日常机器人运动实现无标靶多眼多尺度手眼标定，解决短运动片段尺度独立未知、难以单独标定的问题。<br>
◆ 将多眼多尺度短片段汇聚到相对位姿图中联合估计，实现无需标定靶标的常规运动标定。<br>
◆ 设计旋转半正定松弛、平移与尺度精确凸规划的两阶段求解器，并在每阶段检查最优性。<br>
◆ 给出秩与零空间可辨识性测试，明确剩余歧义仅为刚体平移或绕运动固定点的尺度放大。<br>
实验表明，相较各数据集更优的单尺度基线，方法将平均旋转误差降低73%至78%，平移误差在Gazebo降低98%、EuRoC降低72%、AUTOLab 01降低9%。<br>
在AUTOLab 01上旋转SDP以数值精度认证全局最优，同时发现局部求解器100次随机启动中有3次陷入严格次优极小。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04330">Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation</a> · <a href="https://github.com/yy-yi/StageCraft">代码</a><details><summary>摘要</summary>提出免训练的智能体框架StageCraft，让机器人在执行前先“排练”动作，从而把隐含的空间假设变为可检查对象。<br>
◆ 构建可重置的铰接3D场景沙盒，支持基于RGB、深度、掩码、相机标定和机器人状态的任务相关场景迭代重建。<br>
◆ 设计闭环排练机制，排练失败后检查原因并修正动作或场景，再重新规划。<br>
◆ 在执行前审查轨迹是否满足任务准则，并校验源观测时效与速度限制，执行观测再反馈更新场景。<br>
◆ 用排练与执行证据持续保留和精炼可复用场景资产、铰接模型与技能。<br>
在34类任务46个实例上成功21个（45.65%），排练占控制步骤61.6%，共享成功下较Agent-as-Policy减少55.7%手臂动作命令和12.0%原生步骤。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.41721">Checkerboard No More: Camera Self-Calibration from Robot Kinematics</a><details><summary>摘要</summary>本文提出HECK机器人-相机自校准方法，摆脱传统棋盘格和人工标定流程，可直接用于已记录数据。<br>
◆仅需深度图像、关节配置和机器人模型，无需棋盘格或真实标注数据。<br>
◆通过渲染候选变换下的机器人模型并与观测深度比较，用全仿真训练网络估计相机外参。<br>
◆利用机器人不同构型下变换固定而形状变化的特点，跨多个关节配置验证候选变换。<br>
◆训练强化学习策略在机器人可移动时主动选择信息量更高的构型，提高标定效率。<br>
◆完全无需真实训练数据，在三种真实设置中取得低于2厘米的中位误差，AUC较最强RGB基线提升8至29点。<br>
实机同等观测预算下，HECK使76%的25个相机放置误差低于2厘米，而棋盘格流程仅为40%。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.35802">A 360 Vision Dataset for Two-Wheeler-Centric Autonomous Driving in Mixed Traffic</a><details><summary>摘要</summary>本文提出Indi2Go，一个面向两轮车视角印度混合交通的360度视觉数据集，由电动滑板车搭载六个标定外部RGB相机采集前后侧及后方场景。<br>
◆构建约九小时原始录制筛选出的1080个场景、69段独立录制、59657个六相机时间戳关键帧和143万张图像，并包含中间扫描帧。<br>
◆提供相机标定、基于GPS/IMU/视觉惯性里程计的时间戳自车位姿，以及按录制不相交划分的训练、验证和测试集。<br>
◆给出自车运动预测基准：利用两秒离线位姿历史的多层感知机将三秒平均位移误差从恒速基线的3.684米降至3.327米。<br>
◆提出位姿历史分类器进行横向运动预判，宏F1达0.643，显著高于恒转弯率基线的0.394。<br>
◆建立38类、200场景人工核验2D检测基准，并评估单目深度一致性和车训练检测与规划模型的零样本迁移。</details></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02807">RACE: Real-Time Adaptive Camera Calibration via Control Theory</a><details><summary>摘要</summary>本文提出RACE框架，用于从流式视觉观测中连续在线估计相机内参，以应对热效应、机械扰动、变焦对焦等引起的内参漂移。<br>
◆将在线相机标定建模为自适应估计问题，并给出严格的稳定性与收敛性保证。<br>
◆提出基于Lyapunov稳定的自适应更新律，在已知几何、无噪声和持续激励条件下实现全局指数收敛并恢复真值。<br>
◆不同于批量优化、启发式自标定和学习方法，RACE直接处理流式数据，无需训练数据、光束法平差或微调。<br>
◆将RACE与ORB-SLAM3耦合，并通过小增益输入输出分析刻画联合系统稳定性。<br>
在EuRoC、TUM RGB-D和EuRoC-Raw等实验中，RACE收敛快且抗内参漂移，耦合系统在初始扰动和中途扰动下分别最多降低中位ATE 23.58%和47.18%。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-11">2026-11 · 33 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 33 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.39839">SoftCorr: Differentiable Local Correlation for Single-Frame Targetless LiDAR-Camera Calibration</a> · <a href="https://github.com/yuhyun00/SoftCorr">代码</a><p>论文针对单帧无目标LiDAR-相机标定中固定分块局部相关目标粗糙、依赖搜索且初始化敏感的问题，指出粗糙性源于分块划分而非相关统计量本身。<br>
◆提出SoftCorr，将局部相关转化为每点六个充分统计量的连续累积，通过双线性splatting和可分离核在每像素放置可估计单元，使目标几乎处处可微并将标定转为下降优化。<br>
◆方法仅需在KITTI固定一组常数，即可零调整迁移到四个基准，显著提升收敛成功率。<br>
◆控制实验表明性能增益最大来源是可微目标本身，而非额外网络或场景重建。<br>
在KITTI 400次单帧标定中SoftCorr收敛365次，优于复跑先验工作的238次；从22.33度初始位姿开始为310次对121次。<br>
代码已开源。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37087">UniFoS: Unifying 3D Foundation Priors with Stereo Geometry for Real-Time Human Gaussian Splatting</a><p>UniFoS提出一个前馈框架，将3D基础模型先验与立体几何统一，用于标定和未标定场景下2K实时人体高斯泼溅，兼顾几何保真、跨视角一致性与渲染效率。<br>
◆ 利用冻结的3D基础模型获取粗深度与相机预测，并可选用输入相机位姿作为条件，为后续重建提供全局几何初始化。<br>
◆ 设计轻量迭代深度细化模块，以显式立体约束将过度平滑的基础深度转化为细节保留且跨视角一致的几何。<br>
◆ 针对未标定场景提出相机自校正策略，无需真值相机监督即可提升极线一致性。<br>
◆ 构建轻量高分辨率高斯渲染模块，预测像素对齐高斯图以实现逼真人体的实时渲染。<br>
实验在合成与真实上半身人体数据上验证了领先性能，并在沉浸式显示系统中实现2K下标定与未标定分别30 FPS和15 FPS渲染。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36291">LiteCalib: Fast, Model-Agnostic Single-View Camera Calibration</a> · <a href="https://kocurvik.github.io/litecalib">代码</a><p>本文提出LiteCalib，一种快速且模型无关的单视图相机标定方法，核心是证明仅预测稀疏中间表示即可替代稠密逐像素场，在保持精度的同时显著提升速度。<br>
◆ 用稀疏中间表示完成标定，避免稠密逐像素场预测，从而大幅提高推理效率并保持精度。<br>
◆ 构建并公开CommonsPano数据集，包含9891张宽松许可全景图，并结合现有数据扩大训练规模。<br>
◆ 在直接标定精度及相对位姿估计、SfM、三维重建等下游任务上系统评估，验证方法显著更快且更准确。<br>
实验表明该方法在速度和精度上均优于此前最先进方法。代码和数据集已公开。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34435">Most of the Way There: Turning a Strong Video Prior into an Action-Conditioned World Model</a><p>论文提出Dianjing，用最小适配把强视频先验转化为动作条件世界模型，解决视频生成语义合理但不保证具体动作物理后果的问题。<br>
◆采用统一物理动作条件，将机器人动作直接注入强视频先验。<br>
◆只在决定运动与布局的高噪声层集中训练，并保留原生历史条件。<br>
◆冻结33B MiniMax H3骨干，仅训练0.34%参数，用约65小时双 embodiment 机器人视频且无需额外机器人预训练或相机标定。<br>
消融表明，噪声级训练分配比动作进入网络的方式更关键。<br>
在WorldOracle上五条评测中四条最佳、AgiBot-Long第二，说明强视频先验已走完大部分路，轻量动作接地即可释放真实预测潜力。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32162">Reading Geometric Anchors: Viewpoint Generalization in Imitation Learning for Robotic Manipulation with RGB-Only Deployment</a><p>本文提出ReGeoAnch几何锚定模仿学习框架，旨在仅用RGB部署时提升机器人操作策略的视角泛化能力。<br>
◆构建机器人基座坐标系下的全局锚与夹爪坐标系下的局部锚，为不同视角提供共享物理参考。<br>
◆提出解耦外观引导几何读出，通过点到锚聚合在锚周围获得可比且稳定的几何表示，超越逐点对应。<br>
◆设计锚到策略读出模块，以视角不变的机器人状态查询视角相关外观并选择任务相关锚，仅用几何值形成最终策略读出。<br>
◆引入跨视角读出一致性，对齐源视图与合成目标视图的策略读出方向。<br>
在MetaWorld和ManiSkill3的12个操作任务上，该方法相较基线提升了视角泛化性能。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30935">FGSCalib: Targetless Camera-LiDAR Extrinsic Calibration from Foreground Segmentation</a><p>论文提出FGSCalib，一种无需标定靶标的相机-LiDAR外参标定方法，可利用场景中任意运动物体对固定安装的相机-LiDAR对进行周期重标定，避免靶标导致设备停用。<br>
◆ 不依赖物体类别，仅通过各传感器分离运动前景与静态背景，并利用正确外参下LiDAR前景点应投影到相机前景的一致性进行标定。<br>
◆ 将相机掩膜转化为边界邻近场，采用两阶段模拟退火在选定帧对上搜索外参，无需测量初始外参，随机初始化也能得到相近结果。<br>
◆ 方法同时适用于旋转式和非重复扫描LiDAR，并在21个仿真场景和72个真实场景（9组相机-LiDAR、8个场景）上验证。<br>
仿真中位误差为5.3 cm和0.19°；真实数据中位误差为9.5 cm和0.9°，五轮取最低成本时72个场景中51个满足18 cm/1.8°容差，优于多数基线并接近单次人工标定。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30658">Active Observation for Robust Visual Servoing in Robotic Manipulation</a><p>论文提出面向双臂机器人抓取的主动观察视觉伺服框架，由一臂携带RGB-D相机作为主动观察者、另一臂执行抓取，以缓解接近阶段遮挡对闭环控制的干扰。观察者在可行共享视图工作空间内重定位，以保持或恢复目标与夹爪同时可见的共享视图，并在可见性下降时暂停工作臂进行恢复。<br>
◆提出两阶段主动视点策略，将高精度RGB-D轴与任务相关误差分量对齐，提高初始伺服精度。<br>
◆设计遮挡触发的探索模块，暂停工作臂并按观察质量评分候选视点，以恢复共享目标-夹爪视图。<br>
◆利用单幅RGB-D图像同时检测目标与夹爪并构造相对伺服误差，避免对两个独立变换估计做差分带来的误差放大。<br>
在双6-DoF Piper平台使用开放词汇检测器和文本提示、无需任务微调或演示，每物体50次随机试验取得94%抓取成功率，优于反应式视点基线76%和固定相机64%，严重遮挡触发后平均1.8±0.6秒恢复。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.27915">StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning</a><p>本文提出StereoVLM，首个几何感知双目视觉语言模型，面向标定双目观测下的度量3D空间推理。<br>
◆ 设计从跨视图对应与视差估计到标定条件度量深度感知、再到语义空间推理的分层学习范式，使模型直接学习可迁移的3D表征。<br>
◆ 发现视差监督在未见环境中的泛化显著优于直接双目深度监督，为几何监督选择提供依据。<br>
◆ 构建Stereo3D-Bench三级基准，覆盖点级几何到物体级空间推理，StereoVLM-8B取得95.17%深度δ1和66.98物体级均分。<br>
◆ 干预实验证明性能提升依赖有效跨视图几何而非额外视觉token或语义先验，且分层几何监督在五个空间基准平均提升3.54分、RoboCasa操作成功率提升4.3个百分点。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27728">Quantitative Measurement of Pavement Distress based on Vehicle Camera and Perspective Correction</a><p>本文提出一种无需现场相机标定的车载相机路面病害定量测量方法，可直接从车辆图像获取长度、面积等指标。<br>
◆ 基于车道检测识别四边形感兴趣区域并构建透视变换矩阵，实现车载图像透视校正。<br>
◆ 利用道路标线比例和指定尺度进行尺寸校正，并可估计所选区域的实际宽度。<br>
◆ 将校正图像与目标检测算法结合，在无需现场标定下直接输出病害定量测量，并支持同一相机图像的低人工批量处理。<br>
该方法仅依靠图像信息完成车辆相机标定，避免额外现场实验，适合大规模车载图像数据处理。<br>
实测路面修补长度与路面摩擦数据趋势一致，为车联网产生的大量未标定道路图像提供了实用解决方案。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27330">GGDriver: Glance at What Is Shared, Gaze at What Differs for Perception-Free Planning</a><p>GGDriver提出“共享初看、差异凝视”的端到端规划机制，使每个候选轨迹选择与自身相关的视觉证据，而非所有轨迹共用同一压缩场景表示。<br>
◆以全局共享场景特征生成轨迹假设，实现高效初看。<br>
◆将每条轨迹投影为相机视图中的走廊掩码，在骨干原生分辨率上关注路径对齐的patch特征，用于轨迹细化与评分，且仅依赖预测轨迹和相机标定。<br>
◆在评分阶段再次按最终提案投影，并沿自身路径取证排序；消融表明该凝视用于排序的增益大于仅用于细化，路径对齐patch优于随机或全patch注意力。<br>
该方法可接入学习寄存器、感知监督BEV网格和粗粒度图像token网格三类规划器，并稳定提升规划分数。<br>
在ViT-S骨干且无感知标签下，于WOD-E2E、NAVSIM-v1/v2和Bench2Drive分别取得8.110、94.2 PDMS、48.6 EPDMS和72.18闭环驾驶分数。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25904">Multiple-Camera Tracking of Rigid Objects</a><p>本文提出一种基于三维模型与图像轮廓对齐的单/多相机刚性物体跟踪方法，通过最小化预测模型点与图像轮廓间的误差，并以视觉伺服闭环方式逐帧更新相机内外参数。<br>
◆系统分析点到点与点到轮廓匹配下的Jacobian矩阵，确定所需最小匹配数及导致秩亏的奇异配置。<br>
◆建立点到点与点到轮廓两类匹配之间的数学联系，并证明后者具有与前者同类的奇异性。<br>
◆研究多相机配置以优化方法鲁棒性，有效应对单相机奇异、坏数据、噪声及缺失数据。<br>
◆用复杂船件和最多三台相机开展大量实验验证方法，并表明该跟踪器可用作相机标定程序。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.24455">Homeward: No Place Like the Training View</a><p>Homeward提出一种无需训练、即插即用的观测适配器，可将未标定部署相机画面规范化回训练视角，使冻结VLA策略在相机被碰撞、重装或更换后仍能工作。<br>
◆ 通过闭环诊断揭示“理想几何重渲染有效、现成前馈3D模型反而有害”的矛盾，并定位退化主要集中于细长机械臂。<br>
◆ 利用“未知的相机参数与静态场景深度需估计、已知的机器人连杆3D状态可由运动学直接渲染”的非对称性，融合RGB帧与单张训练视角参考完成校正。<br>
◆ 无需场景微调或部署相机标定，即可扩展到6自由度随机位姿、焦距变化及连续相机漂移。<br>
在约30万闭环episode、四种冻结VLA和LIBERO-Plus全部1599种相机变体上，成功率由62.5%、76.5%、68.0%、3.6%提升至77.6%、95.1%、91.2%、26.4%。<br>
在三/四个策略上匹配或超过已标定、场景训练的视角合成基线。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24718">Meta-LSQ: A Closed-Form Sobolev Inner Solver for Few-Shot Meta-Learning</a><p>Meta-LSQ提出一种用于少样本元学习的闭式Sobolev内层求解器，用固定随机Fourier基上的正则最小二乘替代需反向传播的梯度内循环，并仅元学习带宽、岭系数和导数权重三个标量。<br>
◆以单次闭式最小二乘拟合每个任务，避免MAML式内环梯度微分和全网元学习。<br>
◆利用正弦函数导数仍为正弦的性质，使同一求解器可吸收导数观测并给出任意阶精确闭式导数。<br>
◆在任务间共享同一核，少量标量即可实现快速元学习，在正弦回归和ARES波束调优中优于一阶MAML或ALPaCA类基线。<br>
◆真实传感器校准中学习先验均值可改善部分目标，但整体仍逊于精确GP/ALPaCA，且非光滑目标和基外无噪目标会暴露岭选择失效。<br>
总体而言，其核心是以极低参数量的闭式谱基求解换取高效、可导且可融合导数的少样本适应。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24095">Object Pose: The Link between Weak Perspective, Paraperspective, and Full Perspective</a><p>本文对DeMenthon和Davis的位姿估计方法给出代数推导，说明其通过迭代改进弱透视位姿并逼近透视相机位姿。论文证明该方法属于更一般框架：透视相机模型可零阶近似为弱透视，或一阶近似为平行透视。<br>
◆ 提出并详细描述面向非共面与共面物体点的迭代平行透视位姿计算方法。<br>
◆ 分析并比较收敛性，证明迭代平行透视法比迭代弱透视法具有更好的收敛性质。<br>
◆ 给出简单引入旋转矩阵正交约束的方式，并分析标定误差敏感性、定义最优实验设置。<br>
最后与非线性优化方法比较实验结果，验证所提方法的性能与适用性。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23972">Agreement Is Not Accuracy: LiDAR Elevation Errors Hidden in LiDAR-Camera Extrinsics</a><p>论文指出LiDAR与相机观测一致并不代表内部几何准确，系统性LiDAR高程偏差会被外参吸收。<br>
◆ 提出利用同步LiDAR强度与相机估计棋盘位姿，联合估计跨记录的传感器高程修正和逐记录外参。<br>
◆ 用射线-平面交会定位棋盘格且不依赖报告距离，避免距离误差直接移动查表，并获得更小相机一致性残差。<br>
◆ 在六个同构平台中将平均平移参考距离由7.57mm降至3.04mm。<br>
◆ 在独立结构上降低平面间夹角误差并改善图像边缘对齐，旋转平台时最大角改善平面对按高程修正预测移动。<br>
◆ 揭示外参标定后目标投影与回环一致性变化很小，说明标定一致不等于LiDAR内部几何正确，并提供无需大型标定场的实用估计与检验途径。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23078">UnrealEvent: Synthetic Dataset Generation and Annotation for Event-Based Vision</a><p>本文提出UnrealEvent，一个基于Unreal Engine 5.5的合成数据集生成与自动标注流水线，用于缓解事件相机目标检测标注数据稀缺问题。<br>
◆ 将受V2E启发的事件帧生成器与EasySynth语义渲染通道结合，可直接把渲染关卡序列转换为成对事件表示和YOLO格式边界框标注，无需人工标注。<br>
◆ 基于相邻帧逐像素对数亮度差生成事件，并从正态分布独立采样对比度阈值，以模拟真实传感器制造导致的阈值失配。<br>
◆ 提供合成数据集，并在eTraM上系统评估YOLOv8在合成训练、零样本真实和真实微调三种设置下的表现。<br>
实验显示合成域内性能较强，但合成到真实存在明显差距，行人尤为突出。<br>
小规模真实子集微调可提升真实域性能，剩余差距说明资产多样性和传感器校准的重要性。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20665">SiGMA: Site-Grounded Multi-Modal ISAC Data Generation for Environment-Aware Communications</a> · <a href="https://github.com/Trans-cending/SiGMA-main">代码</a><p>SiGMA提出面向环境感知通信的站点锚定多模态ISAC数据生成框架，解决新站点数据获取中传感器校准、协同测量和跨模态关联难题。<br>
◆融合OpenStreetMap、Overture Maps与程序化3D重建生成地理参考城市场景，并以共享场景几何和时间索引的动作者状态统一多模态数据。<br>
◆同步生成RGB图像、LiDAR点云、定位记录、FMCW雷达IQ样本和射线追踪无线信道，实现同一站点与动态场景状态下的跨模态关联。<br>
◆支持在直连链路阻塞下按配置生成RIS分量信道，用于共享场景状态下的相位配置评估与相机辅助的传感关联监督。<br>
实验表明该框架在真实DeepSense 6G测量上的零样本波束预测性能优于基于OSM的合成数据基线。<br>
数据集生成流程已开源，便于复现、评估和扩展。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.17065">NonSense: On the (In)security of FPGA Anti-tamper Sensors</a><p>本文系统性地挑战了FPGA防篡改传感器天然可信的假设，将其视为一个脆弱且未被充分探索的独立攻击面，并呼吁把传感器自身安全纳入威胁模型与防护设计。<br>
◆揭示最先进的硬IP与软IP传感器，其检测和响应机制均可在非侵入式条件下被绕过。<br>
◆指出供电网络的空间与频率相关特性可将故障导向目标而避开邻近传感器，从而降低检测可靠性。<br>
◆揭示温度变化会偏移检测阈值，长期老化会导致校准漂移并可能形成静默检测缺口。<br>
◆提出针对检测与响应机制的加固对策，以提升传感器在物理攻击和环境漂移下的可信性。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16417">VBot Exo2Ego Policy: Lightweight Data Collection and Exocentric-to-Egocentric Video Generation</a><p>本文提出VBot Exo2Ego Policy，将第三人称视频生成选定演员的第一人称观测，以低成本扩展第一人称操作数据。<br>
◆ 设计轻量数据采集管线与移动应用，支持第一人称、第三人称及双视角同步采集，并结合配对RGB与相机几何学习跨视图对应。<br>
◆ 基于预训练视频扩散Transformer引入几何引导，以及语义掩码和手部关键点辅助监督，提升手物交互生成保真度。<br>
◆ 训练时随机注入相机几何并逐步移除，使推理阶段无需目标相机标定。<br>
◆ 面向互联网视频多样性，融合源视频感知推理、可选演员参考和多镜头适应，识别目标演员并跨镜头跟踪操作过程。<br>
该系统与模型为跨任务、场景和参与者扩展第一人称操作数据提供了实用基础。</p></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.18741">Target-Free Autocalibration of Stereo PIV Camera Systems via Persistent-State Motion Representations</a><p>本文提出一种无需标定靶标的立体PIV相机系统自标定方法，可直接从粒子图像序列恢复相机相对位姿，免除物理靶标插入流场及设备移动后的重复标定。方法针对示踪粒子外观不可区分的特点，改为匹配运动而非外观：基于CUT3R用循环Transformer的持久状态累积时序运动信息，解码各相机光流，并由跨视角解码器回归双向点对应，最终用五点RANSAC求解相对位姿。<br>
◆提出持久状态运动表征，将粒子时序运动累积用于无靶标立体PIV外参自标定。<br>
◆用运动匹配替代外观匹配，解决示踪粒子不可区分条件下的跨视角对应难题。<br>
◆联合每相机光流解码与跨视角双向点对应回归，并通过五点RANSAC稳健恢复相对位姿。<br>
◆构建带真值位姿的合成立体PIV数据集，并在标准光流基准和200组真实相机布局上验证，光流、对应和位姿精度优于现有方法。</p></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.15658">Embedded Sim-to-Real Visual Servoing: Learned Reaching and Force-Guided Placement</a><p>本文提出面向嵌入式平台的仿真到现实视觉伺服架构，在NVIDIA Jetson AGX Orin上以笛卡尔阻抗控制Franka Research 3，并通过RealSense D435i、YOLO11-seg分割、深度反投影和手眼标定获得机器人坐标系下的度量目标。<br>
论文比较两类策略：从仿真迁移的紧凑PPO策略用于物体与孔区域到达，以及采用约2 N法向接触和螺旋搜索的力引导笛卡尔放置。<br>
仿真中两类PPO在1000回合成功率分别为87.2%和83.1%，真实机器人每策略50次试验完成率为70.0%和74.0%，TensorRT感知平均延迟34.55 ms，表明学习自由空间到达结合显式接触校正可行。<br>
◆将学习型自由空间到达与显式力引导接触校正统一到同一嵌入式视觉伺服架构。<br>
◆在紧算力平台上实现仿真迁移的紧凑PPO视觉到达策略并完成真机验证。<br>
◆提出约2 N法向接触加螺旋搜索的力引导放置流程，并给出真机成功率与感知延迟量化结果。</p></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.13528">GEMOR-GS: Global Extrinsic-calibration-refined Mapping and Online Relocalization for 3D Gaussian-Splatting SLAM</a><p>GEMOR-GS面向LiDAR-惯性-视觉SLAM，构建几何精确、全局精化且可重入的3D高斯泼溅地图，以提升机器人世界模型的外观与度量一致性。<br>
◆提出离线直接法LiDAR-相机外参标定，并在后续在线与离线流程中复用，以高质量外参支撑地图精化。<br>
◆在标定几何下，以门控可微渲染和LiDAR投影联合目标交替优化关键帧位姿与高斯参数。<br>
◆在解除在线约束后，从精化关键帧模式重建最终全局3DGS地图，提升全局几何与外观保真。<br>
◆设计基于XFeat旁路地图、RANSAC-PnP粗定位和高斯RGB-D warp精化的跟踪丢失后在线重定位。<br>
实验在自采集和五个公开序列上验证：离线重建较在线地图在配对关键帧上提升14.3–19.9 dB，PSNR较Gaussian-LIC2约高9 dB，留出重定位成功率达86–100%且与外参质量相关。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.12526">Galilean Robots, Aristotelian Sensors: Joint Spatiotemporal Trajectory Estimation and Extrinsic Calibration</a><p>本文针对多传感器时空标定中空间外参与时间偏移分离建模、时间偏移依赖插值或连续时间轨迹的问题，提出联合轨迹估计与时空标定框架。<br>
◆ 采用特殊伽利略群表示机器人轨迹、亚里士多德子群表示传感器外参，通过群结构直接耦合运动与时间偏移，避免单独参数化连续时间轨迹。<br>
◆ 构建twist驱动和IMU驱动的运动先验，使框架适用于不同运动观测条件。<br>
◆ 同时支持理想时钟与非理想时钟，并基于相机、位置和测距测量进行验证。<br>
仿真与真实实验表明，该方法在多种异构传感器配置下取得与现有方法相当的标定和轨迹估计性能，同时以更简化的框架提升了使用便利性且不牺牲性能。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.12129">RAPA: Ray-Aware Physics Augmentation for Robust Camera-LiDAR Calibration</a><p>本文针对LiDAR点云稀疏导致棋盘格特征提取不可靠的问题，提出将棋盘格定位转化为基于圆柱形LiDAR反射率图像的2D检测任务。<br>
◆将棋盘格定位建模为圆柱形LiDAR反射率图像上的2D目标检测，避免依赖人工3D角点标注或脆弱的几何特征提取。<br>
◆提出射线感知物理增强RAPA，可从单次棋盘格观测生成多样合成训练样本。<br>
◆利用RAPA生成数据提升检测器在不同传感条件下的鲁棒性和泛化能力，仅需一个标注目标观测即可自动完成LiDAR侧目标定位。<br>
在四个独立室内外场景中，RAPA比最强图像空间增强基线在mAP@0.5上高16.1至43.1个百分点；在242次观测上有效定位数量最多，96.4%的返回检测获得有效目标位姿。<br>
这些可靠定位支持全部四个地点的下游相机-LiDAR标定，缓解了基于目标标定的关键瓶颈。</p></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11602">Martine: Benchmarking Multi-View 3D Surface Reconstruction Across Viewpoint Coverage, Resolution, and Lighting</a><p>Martine提出了一个面向受控多视角3D物体表面重建的系统性基准，旨在解决现有基准在视角覆盖、分辨率、光照及真值精度方面的偏差与不足。<br>
◆ 构建包含28个物体（含透明材质与精细结构）的高分辨率多视角数据集，在球冠范围84个视角、9568×6376像素下覆盖单光源与多光源采集条件。<br>
◆ 提供物体无关的相机标定、精确3D真值扫描，并在测试图像上量化标定与图像到几何对齐精度，使参考数据误差可控。<br>
◆ 提供材质属性、可见性、曲率和精细结构等3D属性掩码，支持按属性分析重建误差。<br>
◆ 在摄影测量、经典多视图立体、神经隐式表面、高斯泼溅重建和多视图光度立体等多类方法上开展实验，实现面向采集条件的评估。<br>
实验表明Martine可分辨亚毫米级重建差异，评估可见表面上最佳Chamfer距离达0.058毫米。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08731">eSharp: Diffusion-based Sharp Monocular Metric Event-to-Depth Estimation</a><p>eSharp提出一种面向事件相机的单目度量深度估计框架，旨在克服传统帧式MDE在快速运动和高动态范围场景中的局限。<br>
◆它将预训练扩散模型先验迁移到纯事件输入的度量深度估计中，在真实数据上获得高精度且边界锐利的深度图。<br>
◆它采用跨模态蒸馏，利用与事件相机空间配准的帧相机生成经LiDAR校准的稠密伪标签，缓解真实事件数据集仅含稀疏LiDAR真值导致的稠密监督难题。<br>
◆实验表明其在度量深度精度和空间保真度上优于现有事件到深度基线，并证明扩散模型可作为事件驱动三维感知的有力基础。<br>
该工作将扩散先验、跨模态蒸馏与事件感知相结合，为资源受限条件下的鲁棒深度感知提供了新路线。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08373">SLA: Scaling Spatial-Language-Action Model via Continual Pre-training</a><p>SLA的核心贡献是将空间理解作为可迁移的基础模型能力，通过持续预训练规模化隐式空间对齐，并在下游后训练中保持该能力。<br>
◆ 以预训练pi05策略为初始化，联合优化动作预测与中间视觉嵌入对冻结3D感知模型空间表示的对齐。<br>
◆ 构建并统一异构机器人数据集，支持跨多种本体、任务和场景的空间学习。<br>
◆ 引入特征依赖门，自适应聚合多个VLA层的视觉嵌入以进行空间监督。<br>
◆ 教师模型利用部分可用深度、相机标定和RGB观测，有效利用异构几何标注。<br>
◆ 采用概率状态丢弃鼓励依赖视觉线索并缓解轨迹过拟合，且所有辅助组件仅训练使用，保留原推理架构并复用预训练权重。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07411">Kinematic Hypothesis Context: Embodiment-Conditioned Learned Video Coding for Bandwidth-Limited Robot Policy Uplinks</a><p>本文提出运动学假设上下文，一种由关节状态、机器人模型和相机标定在两端零速率构建的条件信号，用于带宽受限的机器人策略上行视频编码。<br>
◆ 利用自运动单应、各链路机器人重投影、末端执行器平面和背景记忆将上一帧重建变换为假设，条件化学习视频编解码器。<br>
◆ 理论证明仅历史与全局姿态条件在有限感受野和大运动下无法获取该信息，并揭示编码增益在策略成功悬崖处转化为任务增益。<br>
◆ 在LIBERO上较容量匹配历史条件编解码器节省23.9%码率，较x264、x265、SVT-AV1节省40-56%，等动作偏差下较DCVC-RT少23.2%比特。<br>
闭环等码率下OpenVLA-OFT成功率从22.8%近倍增至43.1%，pi_0.5从55.5%升至77.4%，且丢包下增益更大并跨编解码器与真实机器人数据迁移。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06308">Scale Anchoring via Implicit Semantics and Sequence-Consistent Loop Closure for VGGT-Based SLAM</a><p>本文扩展VGGT-SLAM 2.0，提出固定根尺度锚定与短序列辅助直接回环连接，以缓解子图尺度漂移和跨子图测量不一致。<br>
◆利用SALAD选择初始子图与合格新子图间的图像对，并通过联合VGGT推理的隐式语义几何线索提供仅尺度锚定，同时保留原重叠链。<br>
◆采用邻接图像对进行一致性检查与平移尺度对齐，使每个接受候选在已有中心帧节点间贡献一个鲁棒Sim(3)因子，且无需辅助回环子图。<br>
◆引入短序列检查审计回环候选，可额外拒绝视觉重叠但不一致的图像对，并揭示候选验证的局限。<br>
◆在17个序列上验证，9个TUM序列平均Sim(3) ATE由0.1018降至0.0451米，且锚定提升全部7个无回环模块消融。<br>
◆在3个Clio场景的固定回环比较中，直接连接流程优于所测试的辅助子图流程，并区分了长程尺度锚定与回环连接选择的独立收益。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04912">MiCaDe: Online LiDAR-Camera Miscalibration Change Detection for Autonomous Driving</a> · <a href="https://github.com/CarloSgaravatti/MiCaDe">代码</a><p>本文提出面向自动驾驶的在线LiDAR-相机外参标定漂移检测方法MiCaDe，将标定失效检测建模为序贯变化检测问题，无需标定靶标或修改感知栈。<br>
◆ 核心洞察是标定正确时标准目标检测器输出的3D与2D边界框应保持跨模态几何一致性，据此构造对易外参漂移敏感的一致性指标。<br>
◆ 通过跨模态检测匹配生成几何一致性度量，并按固定大小批次聚合，与参考分布比较得到似然流，再交由变化点模型CPM在线监控。<br>
◆ CPM随时间累积统计证据，可检测原本难以发现的细微漂移，同时保持低误报率和可忽略的计算开销。<br>
在多个长序列数据集及物理诱导失准的真实数据上验证了多场景可靠检测，并开源代码。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03062">MuCHMDPoser: Multiview RGB-Camera Full-Body Pose Tracking for Virtual Reality</a> · <a href="https://github.com/antmaio/MuCHMDPoser">代码</a><p>本文针对仅依赖VR头显和手柄等稀疏传感器时全身姿态推断严重欠约束、尤其下肢误差大的问题，提出融合外部多视角RGB相机的全身姿态跟踪框架。论文验证了将RGB姿态估计集成到该框架可显著降低下肢跟踪误差，即使RGB估计存在常见伪影仍有效。<br>
◆ 将多视角RGB姿态估计引入VR稀疏追踪框架，以外部相机信息补偿头显与手柄仅提供3个上半身关节的不足。<br>
◆ 提出无需物理标记的一次性HMD与相机标定流程，简化多相机VR追踪系统的部署。<br>
◆ 实现完整端到端动画系统，在NVIDIA RTX3080上达到60 FPS，并开源代码以支持复现和后续研究。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02999">SyncHeC: Markerless Spatio-Temporal Hand-Eye Calibration via Differentiable Rendering and Continuous-Time Joint Optimization</a><p>SyncHeC提出一种面向连续运动的无标记时空手眼标定框架，可在单条机器人轨迹中联合估计相机几何与图像—关节状态时间偏移。其核心是用密集可微渲染构建连续时间联合优化，并通过交替更新统一支持Eye-to-Hand、Eye-in-Hand和多相机标定。<br>
◆ 采用连续时间正运动学，使传感器延迟成为可微变量，从而端到端优化时间偏移。<br>
◆ 引入度量深度补充掩膜轮廓，增强无标记标定的几何约束与稳定性。<br>
◆ 设计结合空间敏感性与时间激励的离线规划，提升短轨迹标定的可观测性和精度。<br>
实验在7自由度机械臂上以6.5秒运动取得0.21厘米平移误差、0.34厘米触测误差和2.7毫秒延迟误差，较CM-Calib分别提升3.7倍和2.3倍，并在七种机械臂、四种深度传感器及策略部署中验证有效性，补偿延迟后成功率提升8.1个百分点。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02884">AnchorHEC: Targetless Hand-Eye Calibration of Wrist and Fixed Cameras</a> · <a href="https://hwanggb.github.io/AnchorHEC/">代码</a><p>论文提出AnchorHEC，一个无需标定物的手眼标定框架，可在单一流程中同时标定腕部相机和固定相机，仅依赖RGB图像、正运动学FK和已知相机内参。该方法用FK与共享3D基础模型重建初始化两类相机，并通过FK约束的腕部图像BA抑制重建位姿和尺度误差；失败或内点不足时自适应放松FK与镜头参数约束，再以精化腕部变换和FK三角化度量点估计固定相机位姿。<br>
◆统一单流程无目标同时标定腕部与固定相机，弥补现有场景法仅支持腕部相机的不足。<br>
◆利用FK与共享3D基础模型重建联合初始化两类相机，无需标定靶标或机器人本体观测。<br>
◆提出FK约束的腕部图像BA及失败或少内点时的自适应松弛策略，降低重建位姿、尺度和镜头参数误差影响。<br>
◆通过精化腕部变换与FK三角化度量点估计固定相机位姿，并在仿真和物理机器人上验证显著降低误差（平移86.4%、旋转71.6%）。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.39839">SoftCorr: Differentiable Local Correlation for Single-Frame Targetless LiDAR-Camera Calibration</a> · <a href="https://github.com/yuhyun00/SoftCorr">代码</a><details><summary>摘要</summary>论文针对单帧无目标LiDAR-相机标定中固定分块局部相关目标粗糙、依赖搜索且初始化敏感的问题，指出粗糙性源于分块划分而非相关统计量本身。<br>
◆提出SoftCorr，将局部相关转化为每点六个充分统计量的连续累积，通过双线性splatting和可分离核在每像素放置可估计单元，使目标几乎处处可微并将标定转为下降优化。<br>
◆方法仅需在KITTI固定一组常数，即可零调整迁移到四个基准，显著提升收敛成功率。<br>
◆控制实验表明性能增益最大来源是可微目标本身，而非额外网络或场景重建。<br>
在KITTI 400次单帧标定中SoftCorr收敛365次，优于复跑先验工作的238次；从22.33度初始位姿开始为310次对121次。<br>
代码已开源。</details></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37087">UniFoS: Unifying 3D Foundation Priors with Stereo Geometry for Real-Time Human Gaussian Splatting</a><details><summary>摘要</summary>UniFoS提出一个前馈框架，将3D基础模型先验与立体几何统一，用于标定和未标定场景下2K实时人体高斯泼溅，兼顾几何保真、跨视角一致性与渲染效率。<br>
◆ 利用冻结的3D基础模型获取粗深度与相机预测，并可选用输入相机位姿作为条件，为后续重建提供全局几何初始化。<br>
◆ 设计轻量迭代深度细化模块，以显式立体约束将过度平滑的基础深度转化为细节保留且跨视角一致的几何。<br>
◆ 针对未标定场景提出相机自校正策略，无需真值相机监督即可提升极线一致性。<br>
◆ 构建轻量高分辨率高斯渲染模块，预测像素对齐高斯图以实现逼真人体的实时渲染。<br>
实验在合成与真实上半身人体数据上验证了领先性能，并在沉浸式显示系统中实现2K下标定与未标定分别30 FPS和15 FPS渲染。</details></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36291">LiteCalib: Fast, Model-Agnostic Single-View Camera Calibration</a> · <a href="https://kocurvik.github.io/litecalib">代码</a><details><summary>摘要</summary>本文提出LiteCalib，一种快速且模型无关的单视图相机标定方法，核心是证明仅预测稀疏中间表示即可替代稠密逐像素场，在保持精度的同时显著提升速度。<br>
◆ 用稀疏中间表示完成标定，避免稠密逐像素场预测，从而大幅提高推理效率并保持精度。<br>
◆ 构建并公开CommonsPano数据集，包含9891张宽松许可全景图，并结合现有数据扩大训练规模。<br>
◆ 在直接标定精度及相对位姿估计、SfM、三维重建等下游任务上系统评估，验证方法显著更快且更准确。<br>
实验表明该方法在速度和精度上均优于此前最先进方法。代码和数据集已公开。</details></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34435">Most of the Way There: Turning a Strong Video Prior into an Action-Conditioned World Model</a><details><summary>摘要</summary>论文提出Dianjing，用最小适配把强视频先验转化为动作条件世界模型，解决视频生成语义合理但不保证具体动作物理后果的问题。<br>
◆采用统一物理动作条件，将机器人动作直接注入强视频先验。<br>
◆只在决定运动与布局的高噪声层集中训练，并保留原生历史条件。<br>
◆冻结33B MiniMax H3骨干，仅训练0.34%参数，用约65小时双 embodiment 机器人视频且无需额外机器人预训练或相机标定。<br>
消融表明，噪声级训练分配比动作进入网络的方式更关键。<br>
在WorldOracle上五条评测中四条最佳、AgiBot-Long第二，说明强视频先验已走完大部分路，轻量动作接地即可释放真实预测潜力。</details></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32162">Reading Geometric Anchors: Viewpoint Generalization in Imitation Learning for Robotic Manipulation with RGB-Only Deployment</a><details><summary>摘要</summary>本文提出ReGeoAnch几何锚定模仿学习框架，旨在仅用RGB部署时提升机器人操作策略的视角泛化能力。<br>
◆构建机器人基座坐标系下的全局锚与夹爪坐标系下的局部锚，为不同视角提供共享物理参考。<br>
◆提出解耦外观引导几何读出，通过点到锚聚合在锚周围获得可比且稳定的几何表示，超越逐点对应。<br>
◆设计锚到策略读出模块，以视角不变的机器人状态查询视角相关外观并选择任务相关锚，仅用几何值形成最终策略读出。<br>
◆引入跨视角读出一致性，对齐源视图与合成目标视图的策略读出方向。<br>
在MetaWorld和ManiSkill3的12个操作任务上，该方法相较基线提升了视角泛化性能。</details></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30935">FGSCalib: Targetless Camera-LiDAR Extrinsic Calibration from Foreground Segmentation</a><details><summary>摘要</summary>论文提出FGSCalib，一种无需标定靶标的相机-LiDAR外参标定方法，可利用场景中任意运动物体对固定安装的相机-LiDAR对进行周期重标定，避免靶标导致设备停用。<br>
◆ 不依赖物体类别，仅通过各传感器分离运动前景与静态背景，并利用正确外参下LiDAR前景点应投影到相机前景的一致性进行标定。<br>
◆ 将相机掩膜转化为边界邻近场，采用两阶段模拟退火在选定帧对上搜索外参，无需测量初始外参，随机初始化也能得到相近结果。<br>
◆ 方法同时适用于旋转式和非重复扫描LiDAR，并在21个仿真场景和72个真实场景（9组相机-LiDAR、8个场景）上验证。<br>
仿真中位误差为5.3 cm和0.19°；真实数据中位误差为9.5 cm和0.9°，五轮取最低成本时72个场景中51个满足18 cm/1.8°容差，优于多数基线并接近单次人工标定。</details></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30658">Active Observation for Robust Visual Servoing in Robotic Manipulation</a><details><summary>摘要</summary>论文提出面向双臂机器人抓取的主动观察视觉伺服框架，由一臂携带RGB-D相机作为主动观察者、另一臂执行抓取，以缓解接近阶段遮挡对闭环控制的干扰。观察者在可行共享视图工作空间内重定位，以保持或恢复目标与夹爪同时可见的共享视图，并在可见性下降时暂停工作臂进行恢复。<br>
◆提出两阶段主动视点策略，将高精度RGB-D轴与任务相关误差分量对齐，提高初始伺服精度。<br>
◆设计遮挡触发的探索模块，暂停工作臂并按观察质量评分候选视点，以恢复共享目标-夹爪视图。<br>
◆利用单幅RGB-D图像同时检测目标与夹爪并构造相对伺服误差，避免对两个独立变换估计做差分带来的误差放大。<br>
在双6-DoF Piper平台使用开放词汇检测器和文本提示、无需任务微调或演示，每物体50次随机试验取得94%抓取成功率，优于反应式视点基线76%和固定相机64%，严重遮挡触发后平均1.8±0.6秒恢复。</details></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.27915">StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning</a><details><summary>摘要</summary>本文提出StereoVLM，首个几何感知双目视觉语言模型，面向标定双目观测下的度量3D空间推理。<br>
◆ 设计从跨视图对应与视差估计到标定条件度量深度感知、再到语义空间推理的分层学习范式，使模型直接学习可迁移的3D表征。<br>
◆ 发现视差监督在未见环境中的泛化显著优于直接双目深度监督，为几何监督选择提供依据。<br>
◆ 构建Stereo3D-Bench三级基准，覆盖点级几何到物体级空间推理，StereoVLM-8B取得95.17%深度δ1和66.98物体级均分。<br>
◆ 干预实验证明性能提升依赖有效跨视图几何而非额外视觉token或语义先验，且分层几何监督在五个空间基准平均提升3.54分、RoboCasa操作成功率提升4.3个百分点。</details></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27728">Quantitative Measurement of Pavement Distress based on Vehicle Camera and Perspective Correction</a><details><summary>摘要</summary>本文提出一种无需现场相机标定的车载相机路面病害定量测量方法，可直接从车辆图像获取长度、面积等指标。<br>
◆ 基于车道检测识别四边形感兴趣区域并构建透视变换矩阵，实现车载图像透视校正。<br>
◆ 利用道路标线比例和指定尺度进行尺寸校正，并可估计所选区域的实际宽度。<br>
◆ 将校正图像与目标检测算法结合，在无需现场标定下直接输出病害定量测量，并支持同一相机图像的低人工批量处理。<br>
该方法仅依靠图像信息完成车辆相机标定，避免额外现场实验，适合大规模车载图像数据处理。<br>
实测路面修补长度与路面摩擦数据趋势一致，为车联网产生的大量未标定道路图像提供了实用解决方案。</details></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27330">GGDriver: Glance at What Is Shared, Gaze at What Differs for Perception-Free Planning</a><details><summary>摘要</summary>GGDriver提出“共享初看、差异凝视”的端到端规划机制，使每个候选轨迹选择与自身相关的视觉证据，而非所有轨迹共用同一压缩场景表示。<br>
◆以全局共享场景特征生成轨迹假设，实现高效初看。<br>
◆将每条轨迹投影为相机视图中的走廊掩码，在骨干原生分辨率上关注路径对齐的patch特征，用于轨迹细化与评分，且仅依赖预测轨迹和相机标定。<br>
◆在评分阶段再次按最终提案投影，并沿自身路径取证排序；消融表明该凝视用于排序的增益大于仅用于细化，路径对齐patch优于随机或全patch注意力。<br>
该方法可接入学习寄存器、感知监督BEV网格和粗粒度图像token网格三类规划器，并稳定提升规划分数。<br>
在ViT-S骨干且无感知标签下，于WOD-E2E、NAVSIM-v1/v2和Bench2Drive分别取得8.110、94.2 PDMS、48.6 EPDMS和72.18闭环驾驶分数。</details></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25904">Multiple-Camera Tracking of Rigid Objects</a><details><summary>摘要</summary>本文提出一种基于三维模型与图像轮廓对齐的单/多相机刚性物体跟踪方法，通过最小化预测模型点与图像轮廓间的误差，并以视觉伺服闭环方式逐帧更新相机内外参数。<br>
◆系统分析点到点与点到轮廓匹配下的Jacobian矩阵，确定所需最小匹配数及导致秩亏的奇异配置。<br>
◆建立点到点与点到轮廓两类匹配之间的数学联系，并证明后者具有与前者同类的奇异性。<br>
◆研究多相机配置以优化方法鲁棒性，有效应对单相机奇异、坏数据、噪声及缺失数据。<br>
◆用复杂船件和最多三台相机开展大量实验验证方法，并表明该跟踪器可用作相机标定程序。</details></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.24455">Homeward: No Place Like the Training View</a><details><summary>摘要</summary>Homeward提出一种无需训练、即插即用的观测适配器，可将未标定部署相机画面规范化回训练视角，使冻结VLA策略在相机被碰撞、重装或更换后仍能工作。<br>
◆ 通过闭环诊断揭示“理想几何重渲染有效、现成前馈3D模型反而有害”的矛盾，并定位退化主要集中于细长机械臂。<br>
◆ 利用“未知的相机参数与静态场景深度需估计、已知的机器人连杆3D状态可由运动学直接渲染”的非对称性，融合RGB帧与单张训练视角参考完成校正。<br>
◆ 无需场景微调或部署相机标定，即可扩展到6自由度随机位姿、焦距变化及连续相机漂移。<br>
在约30万闭环episode、四种冻结VLA和LIBERO-Plus全部1599种相机变体上，成功率由62.5%、76.5%、68.0%、3.6%提升至77.6%、95.1%、91.2%、26.4%。<br>
在三/四个策略上匹配或超过已标定、场景训练的视角合成基线。</details></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24718">Meta-LSQ: A Closed-Form Sobolev Inner Solver for Few-Shot Meta-Learning</a><details><summary>摘要</summary>Meta-LSQ提出一种用于少样本元学习的闭式Sobolev内层求解器，用固定随机Fourier基上的正则最小二乘替代需反向传播的梯度内循环，并仅元学习带宽、岭系数和导数权重三个标量。<br>
◆以单次闭式最小二乘拟合每个任务，避免MAML式内环梯度微分和全网元学习。<br>
◆利用正弦函数导数仍为正弦的性质，使同一求解器可吸收导数观测并给出任意阶精确闭式导数。<br>
◆在任务间共享同一核，少量标量即可实现快速元学习，在正弦回归和ARES波束调优中优于一阶MAML或ALPaCA类基线。<br>
◆真实传感器校准中学习先验均值可改善部分目标，但整体仍逊于精确GP/ALPaCA，且非光滑目标和基外无噪目标会暴露岭选择失效。<br>
总体而言，其核心是以极低参数量的闭式谱基求解换取高效、可导且可融合导数的少样本适应。</details></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24095">Object Pose: The Link between Weak Perspective, Paraperspective, and Full Perspective</a><details><summary>摘要</summary>本文对DeMenthon和Davis的位姿估计方法给出代数推导，说明其通过迭代改进弱透视位姿并逼近透视相机位姿。论文证明该方法属于更一般框架：透视相机模型可零阶近似为弱透视，或一阶近似为平行透视。<br>
◆ 提出并详细描述面向非共面与共面物体点的迭代平行透视位姿计算方法。<br>
◆ 分析并比较收敛性，证明迭代平行透视法比迭代弱透视法具有更好的收敛性质。<br>
◆ 给出简单引入旋转矩阵正交约束的方式，并分析标定误差敏感性、定义最优实验设置。<br>
最后与非线性优化方法比较实验结果，验证所提方法的性能与适用性。</details></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23972">Agreement Is Not Accuracy: LiDAR Elevation Errors Hidden in LiDAR-Camera Extrinsics</a><details><summary>摘要</summary>论文指出LiDAR与相机观测一致并不代表内部几何准确，系统性LiDAR高程偏差会被外参吸收。<br>
◆ 提出利用同步LiDAR强度与相机估计棋盘位姿，联合估计跨记录的传感器高程修正和逐记录外参。<br>
◆ 用射线-平面交会定位棋盘格且不依赖报告距离，避免距离误差直接移动查表，并获得更小相机一致性残差。<br>
◆ 在六个同构平台中将平均平移参考距离由7.57mm降至3.04mm。<br>
◆ 在独立结构上降低平面间夹角误差并改善图像边缘对齐，旋转平台时最大角改善平面对按高程修正预测移动。<br>
◆ 揭示外参标定后目标投影与回环一致性变化很小，说明标定一致不等于LiDAR内部几何正确，并提供无需大型标定场的实用估计与检验途径。</details></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23078">UnrealEvent: Synthetic Dataset Generation and Annotation for Event-Based Vision</a><details><summary>摘要</summary>本文提出UnrealEvent，一个基于Unreal Engine 5.5的合成数据集生成与自动标注流水线，用于缓解事件相机目标检测标注数据稀缺问题。<br>
◆ 将受V2E启发的事件帧生成器与EasySynth语义渲染通道结合，可直接把渲染关卡序列转换为成对事件表示和YOLO格式边界框标注，无需人工标注。<br>
◆ 基于相邻帧逐像素对数亮度差生成事件，并从正态分布独立采样对比度阈值，以模拟真实传感器制造导致的阈值失配。<br>
◆ 提供合成数据集，并在eTraM上系统评估YOLOv8在合成训练、零样本真实和真实微调三种设置下的表现。<br>
实验显示合成域内性能较强，但合成到真实存在明显差距，行人尤为突出。<br>
小规模真实子集微调可提升真实域性能，剩余差距说明资产多样性和传感器校准的重要性。</details></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20665">SiGMA: Site-Grounded Multi-Modal ISAC Data Generation for Environment-Aware Communications</a> · <a href="https://github.com/Trans-cending/SiGMA-main">代码</a><details><summary>摘要</summary>SiGMA提出面向环境感知通信的站点锚定多模态ISAC数据生成框架，解决新站点数据获取中传感器校准、协同测量和跨模态关联难题。<br>
◆融合OpenStreetMap、Overture Maps与程序化3D重建生成地理参考城市场景，并以共享场景几何和时间索引的动作者状态统一多模态数据。<br>
◆同步生成RGB图像、LiDAR点云、定位记录、FMCW雷达IQ样本和射线追踪无线信道，实现同一站点与动态场景状态下的跨模态关联。<br>
◆支持在直连链路阻塞下按配置生成RIS分量信道，用于共享场景状态下的相位配置评估与相机辅助的传感关联监督。<br>
实验表明该框架在真实DeepSense 6G测量上的零样本波束预测性能优于基于OSM的合成数据基线。<br>
数据集生成流程已开源，便于复现、评估和扩展。</details></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.17065">NonSense: On the (In)security of FPGA Anti-tamper Sensors</a><details><summary>摘要</summary>本文系统性地挑战了FPGA防篡改传感器天然可信的假设，将其视为一个脆弱且未被充分探索的独立攻击面，并呼吁把传感器自身安全纳入威胁模型与防护设计。<br>
◆揭示最先进的硬IP与软IP传感器，其检测和响应机制均可在非侵入式条件下被绕过。<br>
◆指出供电网络的空间与频率相关特性可将故障导向目标而避开邻近传感器，从而降低检测可靠性。<br>
◆揭示温度变化会偏移检测阈值，长期老化会导致校准漂移并可能形成静默检测缺口。<br>
◆提出针对检测与响应机制的加固对策，以提升传感器在物理攻击和环境漂移下的可信性。</details></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16417">VBot Exo2Ego Policy: Lightweight Data Collection and Exocentric-to-Egocentric Video Generation</a><details><summary>摘要</summary>本文提出VBot Exo2Ego Policy，将第三人称视频生成选定演员的第一人称观测，以低成本扩展第一人称操作数据。<br>
◆ 设计轻量数据采集管线与移动应用，支持第一人称、第三人称及双视角同步采集，并结合配对RGB与相机几何学习跨视图对应。<br>
◆ 基于预训练视频扩散Transformer引入几何引导，以及语义掩码和手部关键点辅助监督，提升手物交互生成保真度。<br>
◆ 训练时随机注入相机几何并逐步移除，使推理阶段无需目标相机标定。<br>
◆ 面向互联网视频多样性，融合源视频感知推理、可选演员参考和多镜头适应，识别目标演员并跨镜头跟踪操作过程。<br>
该系统与模型为跨任务、场景和参与者扩展第一人称操作数据提供了实用基础。</details></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.18741">Target-Free Autocalibration of Stereo PIV Camera Systems via Persistent-State Motion Representations</a><details><summary>摘要</summary>本文提出一种无需标定靶标的立体PIV相机系统自标定方法，可直接从粒子图像序列恢复相机相对位姿，免除物理靶标插入流场及设备移动后的重复标定。方法针对示踪粒子外观不可区分的特点，改为匹配运动而非外观：基于CUT3R用循环Transformer的持久状态累积时序运动信息，解码各相机光流，并由跨视角解码器回归双向点对应，最终用五点RANSAC求解相对位姿。<br>
◆提出持久状态运动表征，将粒子时序运动累积用于无靶标立体PIV外参自标定。<br>
◆用运动匹配替代外观匹配，解决示踪粒子不可区分条件下的跨视角对应难题。<br>
◆联合每相机光流解码与跨视角双向点对应回归，并通过五点RANSAC稳健恢复相对位姿。<br>
◆构建带真值位姿的合成立体PIV数据集，并在标准光流基准和200组真实相机布局上验证，光流、对应和位姿精度优于现有方法。</details></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.15658">Embedded Sim-to-Real Visual Servoing: Learned Reaching and Force-Guided Placement</a><details><summary>摘要</summary>本文提出面向嵌入式平台的仿真到现实视觉伺服架构，在NVIDIA Jetson AGX Orin上以笛卡尔阻抗控制Franka Research 3，并通过RealSense D435i、YOLO11-seg分割、深度反投影和手眼标定获得机器人坐标系下的度量目标。<br>
论文比较两类策略：从仿真迁移的紧凑PPO策略用于物体与孔区域到达，以及采用约2 N法向接触和螺旋搜索的力引导笛卡尔放置。<br>
仿真中两类PPO在1000回合成功率分别为87.2%和83.1%，真实机器人每策略50次试验完成率为70.0%和74.0%，TensorRT感知平均延迟34.55 ms，表明学习自由空间到达结合显式接触校正可行。<br>
◆将学习型自由空间到达与显式力引导接触校正统一到同一嵌入式视觉伺服架构。<br>
◆在紧算力平台上实现仿真迁移的紧凑PPO视觉到达策略并完成真机验证。<br>
◆提出约2 N法向接触加螺旋搜索的力引导放置流程，并给出真机成功率与感知延迟量化结果。</details></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.13528">GEMOR-GS: Global Extrinsic-calibration-refined Mapping and Online Relocalization for 3D Gaussian-Splatting SLAM</a><details><summary>摘要</summary>GEMOR-GS面向LiDAR-惯性-视觉SLAM，构建几何精确、全局精化且可重入的3D高斯泼溅地图，以提升机器人世界模型的外观与度量一致性。<br>
◆提出离线直接法LiDAR-相机外参标定，并在后续在线与离线流程中复用，以高质量外参支撑地图精化。<br>
◆在标定几何下，以门控可微渲染和LiDAR投影联合目标交替优化关键帧位姿与高斯参数。<br>
◆在解除在线约束后，从精化关键帧模式重建最终全局3DGS地图，提升全局几何与外观保真。<br>
◆设计基于XFeat旁路地图、RANSAC-PnP粗定位和高斯RGB-D warp精化的跟踪丢失后在线重定位。<br>
实验在自采集和五个公开序列上验证：离线重建较在线地图在配对关键帧上提升14.3–19.9 dB，PSNR较Gaussian-LIC2约高9 dB，留出重定位成功率达86–100%且与外参质量相关。</details></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.12526">Galilean Robots, Aristotelian Sensors: Joint Spatiotemporal Trajectory Estimation and Extrinsic Calibration</a><details><summary>摘要</summary>本文针对多传感器时空标定中空间外参与时间偏移分离建模、时间偏移依赖插值或连续时间轨迹的问题，提出联合轨迹估计与时空标定框架。<br>
◆ 采用特殊伽利略群表示机器人轨迹、亚里士多德子群表示传感器外参，通过群结构直接耦合运动与时间偏移，避免单独参数化连续时间轨迹。<br>
◆ 构建twist驱动和IMU驱动的运动先验，使框架适用于不同运动观测条件。<br>
◆ 同时支持理想时钟与非理想时钟，并基于相机、位置和测距测量进行验证。<br>
仿真与真实实验表明，该方法在多种异构传感器配置下取得与现有方法相当的标定和轨迹估计性能，同时以更简化的框架提升了使用便利性且不牺牲性能。</details></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.12129">RAPA: Ray-Aware Physics Augmentation for Robust Camera-LiDAR Calibration</a><details><summary>摘要</summary>本文针对LiDAR点云稀疏导致棋盘格特征提取不可靠的问题，提出将棋盘格定位转化为基于圆柱形LiDAR反射率图像的2D检测任务。<br>
◆将棋盘格定位建模为圆柱形LiDAR反射率图像上的2D目标检测，避免依赖人工3D角点标注或脆弱的几何特征提取。<br>
◆提出射线感知物理增强RAPA，可从单次棋盘格观测生成多样合成训练样本。<br>
◆利用RAPA生成数据提升检测器在不同传感条件下的鲁棒性和泛化能力，仅需一个标注目标观测即可自动完成LiDAR侧目标定位。<br>
在四个独立室内外场景中，RAPA比最强图像空间增强基线在mAP@0.5上高16.1至43.1个百分点；在242次观测上有效定位数量最多，96.4%的返回检测获得有效目标位姿。<br>
这些可靠定位支持全部四个地点的下游相机-LiDAR标定，缓解了基于目标标定的关键瓶颈。</details></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11602">Martine: Benchmarking Multi-View 3D Surface Reconstruction Across Viewpoint Coverage, Resolution, and Lighting</a><details><summary>摘要</summary>Martine提出了一个面向受控多视角3D物体表面重建的系统性基准，旨在解决现有基准在视角覆盖、分辨率、光照及真值精度方面的偏差与不足。<br>
◆ 构建包含28个物体（含透明材质与精细结构）的高分辨率多视角数据集，在球冠范围84个视角、9568×6376像素下覆盖单光源与多光源采集条件。<br>
◆ 提供物体无关的相机标定、精确3D真值扫描，并在测试图像上量化标定与图像到几何对齐精度，使参考数据误差可控。<br>
◆ 提供材质属性、可见性、曲率和精细结构等3D属性掩码，支持按属性分析重建误差。<br>
◆ 在摄影测量、经典多视图立体、神经隐式表面、高斯泼溅重建和多视图光度立体等多类方法上开展实验，实现面向采集条件的评估。<br>
实验表明Martine可分辨亚毫米级重建差异，评估可见表面上最佳Chamfer距离达0.058毫米。</details></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08731">eSharp: Diffusion-based Sharp Monocular Metric Event-to-Depth Estimation</a><details><summary>摘要</summary>eSharp提出一种面向事件相机的单目度量深度估计框架，旨在克服传统帧式MDE在快速运动和高动态范围场景中的局限。<br>
◆它将预训练扩散模型先验迁移到纯事件输入的度量深度估计中，在真实数据上获得高精度且边界锐利的深度图。<br>
◆它采用跨模态蒸馏，利用与事件相机空间配准的帧相机生成经LiDAR校准的稠密伪标签，缓解真实事件数据集仅含稀疏LiDAR真值导致的稠密监督难题。<br>
◆实验表明其在度量深度精度和空间保真度上优于现有事件到深度基线，并证明扩散模型可作为事件驱动三维感知的有力基础。<br>
该工作将扩散先验、跨模态蒸馏与事件感知相结合，为资源受限条件下的鲁棒深度感知提供了新路线。</details></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08373">SLA: Scaling Spatial-Language-Action Model via Continual Pre-training</a><details><summary>摘要</summary>SLA的核心贡献是将空间理解作为可迁移的基础模型能力，通过持续预训练规模化隐式空间对齐，并在下游后训练中保持该能力。<br>
◆ 以预训练pi05策略为初始化，联合优化动作预测与中间视觉嵌入对冻结3D感知模型空间表示的对齐。<br>
◆ 构建并统一异构机器人数据集，支持跨多种本体、任务和场景的空间学习。<br>
◆ 引入特征依赖门，自适应聚合多个VLA层的视觉嵌入以进行空间监督。<br>
◆ 教师模型利用部分可用深度、相机标定和RGB观测，有效利用异构几何标注。<br>
◆ 采用概率状态丢弃鼓励依赖视觉线索并缓解轨迹过拟合，且所有辅助组件仅训练使用，保留原推理架构并复用预训练权重。</details></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07411">Kinematic Hypothesis Context: Embodiment-Conditioned Learned Video Coding for Bandwidth-Limited Robot Policy Uplinks</a><details><summary>摘要</summary>本文提出运动学假设上下文，一种由关节状态、机器人模型和相机标定在两端零速率构建的条件信号，用于带宽受限的机器人策略上行视频编码。<br>
◆ 利用自运动单应、各链路机器人重投影、末端执行器平面和背景记忆将上一帧重建变换为假设，条件化学习视频编解码器。<br>
◆ 理论证明仅历史与全局姿态条件在有限感受野和大运动下无法获取该信息，并揭示编码增益在策略成功悬崖处转化为任务增益。<br>
◆ 在LIBERO上较容量匹配历史条件编解码器节省23.9%码率，较x264、x265、SVT-AV1节省40-56%，等动作偏差下较DCVC-RT少23.2%比特。<br>
闭环等码率下OpenVLA-OFT成功率从22.8%近倍增至43.1%，pi_0.5从55.5%升至77.4%，且丢包下增益更大并跨编解码器与真实机器人数据迁移。</details></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06308">Scale Anchoring via Implicit Semantics and Sequence-Consistent Loop Closure for VGGT-Based SLAM</a><details><summary>摘要</summary>本文扩展VGGT-SLAM 2.0，提出固定根尺度锚定与短序列辅助直接回环连接，以缓解子图尺度漂移和跨子图测量不一致。<br>
◆利用SALAD选择初始子图与合格新子图间的图像对，并通过联合VGGT推理的隐式语义几何线索提供仅尺度锚定，同时保留原重叠链。<br>
◆采用邻接图像对进行一致性检查与平移尺度对齐，使每个接受候选在已有中心帧节点间贡献一个鲁棒Sim(3)因子，且无需辅助回环子图。<br>
◆引入短序列检查审计回环候选，可额外拒绝视觉重叠但不一致的图像对，并揭示候选验证的局限。<br>
◆在17个序列上验证，9个TUM序列平均Sim(3) ATE由0.1018降至0.0451米，且锚定提升全部7个无回环模块消融。<br>
◆在3个Clio场景的固定回环比较中，直接连接流程优于所测试的辅助子图流程，并区分了长程尺度锚定与回环连接选择的独立收益。</details></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04912">MiCaDe: Online LiDAR-Camera Miscalibration Change Detection for Autonomous Driving</a> · <a href="https://github.com/CarloSgaravatti/MiCaDe">代码</a><details><summary>摘要</summary>本文提出面向自动驾驶的在线LiDAR-相机外参标定漂移检测方法MiCaDe，将标定失效检测建模为序贯变化检测问题，无需标定靶标或修改感知栈。<br>
◆ 核心洞察是标定正确时标准目标检测器输出的3D与2D边界框应保持跨模态几何一致性，据此构造对易外参漂移敏感的一致性指标。<br>
◆ 通过跨模态检测匹配生成几何一致性度量，并按固定大小批次聚合，与参考分布比较得到似然流，再交由变化点模型CPM在线监控。<br>
◆ CPM随时间累积统计证据，可检测原本难以发现的细微漂移，同时保持低误报率和可忽略的计算开销。<br>
在多个长序列数据集及物理诱导失准的真实数据上验证了多场景可靠检测，并开源代码。</details></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03062">MuCHMDPoser: Multiview RGB-Camera Full-Body Pose Tracking for Virtual Reality</a> · <a href="https://github.com/antmaio/MuCHMDPoser">代码</a><details><summary>摘要</summary>本文针对仅依赖VR头显和手柄等稀疏传感器时全身姿态推断严重欠约束、尤其下肢误差大的问题，提出融合外部多视角RGB相机的全身姿态跟踪框架。论文验证了将RGB姿态估计集成到该框架可显著降低下肢跟踪误差，即使RGB估计存在常见伪影仍有效。<br>
◆ 将多视角RGB姿态估计引入VR稀疏追踪框架，以外部相机信息补偿头显与手柄仅提供3个上半身关节的不足。<br>
◆ 提出无需物理标记的一次性HMD与相机标定流程，简化多相机VR追踪系统的部署。<br>
◆ 实现完整端到端动画系统，在NVIDIA RTX3080上达到60 FPS，并开源代码以支持复现和后续研究。</details></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02999">SyncHeC: Markerless Spatio-Temporal Hand-Eye Calibration via Differentiable Rendering and Continuous-Time Joint Optimization</a><details><summary>摘要</summary>SyncHeC提出一种面向连续运动的无标记时空手眼标定框架，可在单条机器人轨迹中联合估计相机几何与图像—关节状态时间偏移。其核心是用密集可微渲染构建连续时间联合优化，并通过交替更新统一支持Eye-to-Hand、Eye-in-Hand和多相机标定。<br>
◆ 采用连续时间正运动学，使传感器延迟成为可微变量，从而端到端优化时间偏移。<br>
◆ 引入度量深度补充掩膜轮廓，增强无标记标定的几何约束与稳定性。<br>
◆ 设计结合空间敏感性与时间激励的离线规划，提升短轨迹标定的可观测性和精度。<br>
实验在7自由度机械臂上以6.5秒运动取得0.21厘米平移误差、0.34厘米触测误差和2.7毫秒延迟误差，较CM-Calib分别提升3.7倍和2.3倍，并在七种机械臂、四种深度传感器及策略部署中验证有效性，补偿延迟后成功率提升8.1个百分点。</details></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02884">AnchorHEC: Targetless Hand-Eye Calibration of Wrist and Fixed Cameras</a> · <a href="https://hwanggb.github.io/AnchorHEC/">代码</a><details><summary>摘要</summary>论文提出AnchorHEC，一个无需标定物的手眼标定框架，可在单一流程中同时标定腕部相机和固定相机，仅依赖RGB图像、正运动学FK和已知相机内参。该方法用FK与共享3D基础模型重建初始化两类相机，并通过FK约束的腕部图像BA抑制重建位姿和尺度误差；失败或内点不足时自适应放松FK与镜头参数约束，再以精化腕部变换和FK三角化度量点估计固定相机位姿。<br>
◆统一单流程无目标同时标定腕部与固定相机，弥补现有场景法仅支持腕部相机的不足。<br>
◆利用FK与共享3D基础模型重建联合初始化两类相机，无需标定靶标或机器人本体观测。<br>
◆提出FK约束的腕部图像BA及失败或少内点时的自适应松弛策略，降低重建位姿、尺度和镜头参数误差影响。<br>
◆通过精化腕部变换与FK三角化度量点估计固定相机位姿，并在仿真和物理机器人上验证显著降低误差（平移86.4%、旋转71.6%）。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-10">2026-10 · 27 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 27 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37350">Generalizable Target-Less Joint Intrinsic-Extrinsic Camera-LiDAR Calibration using Deep Pixel-Point Correspondences</a><p>本文提出一种全自动、无目标的相机-LiDAR联合标定框架，可直接从原始图像和LiDAR扫描中联合估计相机内参、径向切向畸变及相机-LiDAR外参。<br>
◆ 将基于深度像素点对应的无目标标定从校正图像扩展到原始相机，通过合成增强实现内参与畸变感知的对应学习。<br>
◆ 在标定过程中迭代耦合对应预测与非线性优化，联合精化相机参数和相对传感器变换。<br>
◆ 在未见KITTI配置和三个真实机器人平台上零样本验证，联合标定在恢复准确内参的同时提升了外参精度。<br>
实验表明该方法优于依赖预标定相机的对应标定方法，并具备跨配置与跨平台的泛化能力。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36859">ActiveAlign: Aligning Egocentric Manipulation via Active Perception</a><p>本文针对Real2Sim2Real中被动感知导致real2sim差距的问题，提出基于主动感知的对齐框架ActiveAlign，通过机器人交互主动缩小仿真与现实差异。<br>
◆ 提出ActiveAlign-Waving，利用主动手部运动与可微渲染完成手眼标定，减少未标定观测带来的对齐误差。<br>
◆ 提出ActiveAlign-Touching，借助触觉反馈精化物体对齐，实现毫米级精度。<br>
两个模块互补，共同提升real2sim对齐质量，使仿真表示更利于规划、可解释与安全执行。<br>
作者还利用ActiveAlign-Waving为开源未标定机器人操作数据集整理仿真环境，并在真实Unitree G1上验证按按钮、移动滑块等毫米级细操作。<br>
整体上，该工作将主动感知引入Real2Sim2Real对齐，为精细机器人操作提供可落地的校准与对齐方案。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36785">OmniGlimpse: Asymmetric Identity Memory for Online Multi-View Tracking</a><p>论文研究在线多视角身份维护OMIM：目标在每个视角仅初始化一次，之后不再提供身份标签，且不依赖离线场景训练或相机标定，需在遮挡和出视野情况下维持跨视角身份一致。为此提出OmniGlimpse非对称提议-验证框架，将自适应关联与稳定身份整合解耦。<br>
◆表示层：用短期局部与跨视角证据在目标自适应空间生成关联提议，同时用冻结编码器定义的标准空间维护长期身份分布用于验证。<br>
◆更新层：短期证据仅指导当前关联，自举后只有经过验证的观测才能更新持久记忆或驱动自适应。<br>
◆在线机制：无需离线场景特定训练和标定，兼顾外观变化适应与可靠证据向稳定身份锚点的巩固。<br>
实验在统一目标指定协议下，M3Track较最佳在线基线提升9.1 IDF1和22.1 CVIDF1，MvMHAT提升20.3和26.2，且IDF1超过离线训练参考并保持跨视角关联竞争力。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35301">Spectral fingerprint recognition of mobile signals via Rydberg atomic sensors</a><p>本文提出一种基于里德堡电磁诱导透明光谱与深度学习的量子移动信号分类框架，实现对真实无线信号的智能识别与频谱监测。<br>
◆构建了涵盖蜂窝语音通话、Wi-Fi及三个商用手机品牌5G信号的频谱指纹数据集，并验证里德堡原子传感器用于移动信号分类的可行性。<br>
◆采用卷积神经网络在该数据集上取得93.44%的初始基线分类准确率。<br>
◆提出渐进微调策略持续适应由时间和环境变化引起的光谱漂移，使预训练模型在多样部署场景下保持稳健分类。<br>
◆在蜂窝语音、Wi-Fi及其共存等动态无线条件下实现连续实时监测，60秒测量中获得87.67%的整体帧级识别准确率。<br>
◆打通了里德堡原子射频传感与智能无线信号感知的路径，为实时频谱监测和量子射频感知应用提供新方案。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31334">GelSlim 5.0: Unifying Vision and Touch with a Single Fingertip Camera</a><p>GelSlim 5.0提出一种仅用单个固定相机的指尖传感器，通过切换照明，在同一视点依次获取透过膜的视觉图像与接触敏感触觉图像，从而避免多相机外参标定。<br>
◆ 用单一相机与连续UV响应接触层统一视觉和触觉观测，实现共享视点下的序列采集。<br>
◆ 提出VisTacFusion多模态Transformer，为平面物体位姿和接触几何设置独立预测路径。<br>
◆ 设计非对称瓶颈融合，在引入视觉上下文的同时保留触觉空间特征，以估计深度和表面法线。<br>
◆ 引入模态丢弃机制，使模型支持成对输入或任一单模态推理。<br>
在12个已知物体的真实验证中，成对输入相对纯触觉将深度MSE、角度误差和平移L1分别降低61.2%、72.3%、61.3%；相对纯视觉分别降低93.7%、6.1%、8.6%。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31123">WildDepth-v2: A Synchronized RGB--LiDAR--Radar Dataset and Benchmark for Metric Depth, Motion, and Tracking of Wildlife</a><p>本文提出WildDepth-v2，在同步RGB-LiDAR野生动物数据集基础上扩展成像雷达、标准化基准及度量运动与跟踪能力，为动物距离、运动和生态监测提供带度量真值的数据与评测框架。<br>
◆ 新增37个RGB-LiDAR-4D雷达序列共19716帧，提供逐点多普勒速度和实测误差预算，据称是首个成像雷达野生动物记录。<br>
◆ 构建冻结且校验的隐藏测试集，分别面向纯RGB距离估计与RGB加稀疏LiDAR深度补全，并在动物像素和背景像素上分开评估。<br>
◆ 利用LiDAR、雷达或单目深度将2D跟踪提升为度量3D轨迹，形成跨431条轨迹的运动与跟踪基准。<br>
实验表明，对象级雷达校准可在推理不用LiDAR时优于场景级LiDAR校准（AbsRel 0.120对0.198），动物级LiDAR仍最优（0.052）；每轨雷达缩放将3D位置误差从2.20米降至0.58米，并把检测函数偏差从-13%降至-2%，雷达多普勒迁移到LiDAR还使运动掩码更密、动物累积误差降低37%并估计径向速度（r=0.60，约低估50%）。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.26659">SpatialScout: Can VLM Agents Actively Explore and Map 3D Scenes?</a> · <a href="https://github.com/JesseZZZZZ/SpatialScout">代码</a><p>本文提出SpatialScout，一个评估VLM智能体主动进行物体级3D建图的基准。该基准包含80个室内场景和3140个目标物体，要求智能体在有限交互预算下控制相机探索并估计共享坐标系中的物体中心。评估采用惩罚漏检的物体尺度重叠分数，同时衡量定位精度与目标覆盖率；实验显示最强模型Claude Opus 5.5平均重叠分数仅41.71%，IoU超0.5和0.9的目标分别占47.23%和3.25%。<br>
◆ 构建覆盖多场景多目标、带交互预算约束的主动物体级3D建图量化测试平台。<br>
◆ 设计联合定位精度与目标覆盖率的物体尺度重叠评估，惩罚漏检并区分粗布局与精确度量地图。<br>
◆ 揭示前沿VLM在视角选择、跨视图关联、几何估计和地图修正上的显著能力缺口。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29438">A2I-Calib++: A Kinematics-Driven Anti-noise Active Calibration Framework for Whole-Body Multi-IMU Systems on Legged Robots</a><p>针对腿足机器人全身多IMU标定中运动激励不足及足滑、冲击和振动噪声问题，论文提出运动学驱动的抗噪主动标定框架A2I-Calib++，可在无人工标靶和目标IMU复杂调参下估计时间偏移、外参旋转平移与惯性偏置。<br>
◆ 设计受噪声各向同性启发的轨迹，并给出有限时域条件性命题，以生成足量激励并降低噪声敏感性。<br>
◆ 提出约束感知对抗运动先验控制器，将抗噪激励与滚动接触奖励结合，实现接触感知执行。<br>
◆ 构建接触约束虚拟IMU，融合预标定小腿IMU与关节运动学并基于滚动接触模型生成标定参考。<br>
仿真与真实四足平台实验表明，该方法显著降低噪声敏感性和标定误差，实现可重复的实机标定并提升腿足机器人本体感知里程计精度。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28791">VeriCalib: Verifiable Target-Based LiDAR-Camera Calibration</a><p>本文将激光雷达-相机外参标定重构为可验证估计问题，并输出标定状态以指导接受结果或调整数据采集。<br>
◆ 提出两级外参补偿机制，指出拟合残差无法揭示观测与模型不一致及各方向可靠性，突破仅依赖RMSE评估的局限。<br>
◆ 构建结构化协方差，联合传播相机与激光雷达板特征不确定性及已知几何先验，并从残差估计方差分量尺度。<br>
◆ 在协方差上解耦旋转与平移，解析各方向精度并引导数据采集朝向最弱方向。<br>
◆ 提出视图内与跨视图检查，分别检验内部残差和观测间刚体差异，阈值在未知噪声下保持显著性水平。<br>
◆ 将最小可检测偏差扩展到外参，约束各方向最小可检测故障，并与上述准则共同形成标定状态。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28571">Can a Display Be Used for Rapid LiDAR-Camera Extrinsic Calibration?</a> · <a href="https://github.com/ZuhaoZou2026/ScreenCalib">代码</a><p>ScreenCalib提出用普通可编程显示屏完成LiDAR-相机外参标定，相机观测屏幕显示的AprilTag，LiDAR测量屏幕物理表面与边界，从而减少专用标定板准备并实现间接跨模态关联。针对显示几何关联歧义和室内杂乱干扰，方法采用标签引导的显示屏提取、几何假设生成与优化，并利用周围场景边缘消歧。实验覆盖仿真及三种传感器平台、机械与非重复LiDAR、干净与杂乱环境，平移精度优于竞争标定板方法，联合多姿态优化进一步降低旋转和平移误差并改善渲染地图对齐。创新点：<br>
◆以普通显示屏作为可编程标定物，兼顾已知视觉标记与可控几何，减少专用靶标准备。<br>
◆通过标签引导提取、几何假设生成优化及场景边缘消歧，稳健解决LiDAR与相机间的间接跨模态关联歧义。<br>
◆提出单姿态静态标定与多姿态共识联合优化，后者无需连续运动或轨迹估计，并降低标签尺寸测量误差敏感性。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27547">SynCalib: Breaking Dataset Shortcuts in LiDAR-Camera Calibration via Extrinsic-Controllable Synthesis</a><p>论文针对现有学习式LiDAR-Camera标定方法因训练数据外参多样性不足而过度拟合固定标称外参、产生数据集捷径并导致泛化差的问题，提出SynCalib数据生成框架。该框架利用带深度真值的全向图像数据集，在严格外参约束下合成多模态标定数据，以增强训练数据的外参多样性。<br>
◆提出外参可控的多模态标定数据合成框架，从数据源头打破固定标称外参导致的数据集捷径。<br>
◆在严格外参约束下生成LiDAR-Camera标定样本，提升外参多样性，使网络不再依赖单一标定配置。<br>
◆验证仅用合成数据训练的模型可在多种真实相机-LiDAR配置上零样本迁移，显著提升泛化性与鲁棒性。<br>
实验表明该数据能增强典型学习式标定网络的泛化与鲁棒性，作者还将公开数据生成代码、预训练模型和在线基准数据集。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.25397">Visual-Inertial Odometry for Ground Robots with Dynamic Camera-IMU Extrinsic Calibration</a><p>本文针对视觉惯性里程计中传感器刚性安装假设限制适应性、难以应对结构运动的问题，研究时变相机-IMU外参标定，以提升地面机器人在动态结构运动场景下的定位适应性。<br>
◆ 提出基于Denavit-Hartenberg约定并融合机器人运动模型的动态相机-IMU外参标定方法，将外参随关节运动变化纳入建模。<br>
◆ 设计两步初始化策略高效估计初始关节角，为后续外参优化提供可靠起点，并支持时变相机-IMU外参的在线估计。<br>
仿真实验表明，该框架能有效适应相机-IMU外参变化，同时保持具有竞争力的定位精度。<br>
该工作的核心创新在于将机器人运动学引入动态外参标定，并通过初始化与在线优化结合实现时变外参的实用估计。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.23479">HexaShell: A Thin Harness for Exploring the Limits of VLM Agents as Robot Coding Agents</a> · <a href="https://github.com/HexaFuture/HexaShell">代码</a><p>HexaShell提出一种面向机器人操作的“薄封装”编码智能体框架，让VLM智能体通过单一命令行把代码命令转为机器人动作，框架自身不做决策。<br>
◆ 它采用行动智能体与优化智能体协作：行动智能体执行每个回合，失败后优化智能体读取含命令、图像和消息的完整记录，定位原因并编写或修复带测试的小工具。<br>
◆ 学到的经验以代码形式沉淀，无需演示或训练，运行工具只依赖真实机器人也可获得的RGB图像、相机标定和机械臂状态。<br>
◆ 工具通过多视角三角定位找物体，仿真与硬件的输入一致，因此迁移到不同机械臂只需少量适配。<br>
◆ 在RoboDojo官方隐藏种子评测的42个任务各50回合中，HexaShell取得46.9%成功率和53.2进度分，达到官方榜单SOTA。<br>
实验表明其上限受接触操作限制而非推理：记忆任务达81.0%，精度任务仅32.0%，并开源已演化工具。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19839">FOMI: A Force-Feedback Manipulation Interface for Teaching Contact-Rich Manipulation</a><p>本文提出FOMI，一种面向接触丰富操作教学的力反馈操作接口，旨在解决现有手持界面力反馈不足、演示采集困难的问题。其核心贡献是设计剪刀形机构，通过执行连杆将物体交互力直接传递到操作者双手，无需力传感器即可实现直觉力反馈，支持采集中的实时动作调整。<br>
◆ 采用无传感器力反馈机械结构，将交互力直接传给人手，增强接触丰富演示采集的直觉性与可调性。<br>
◆ 构建集成传感器标定、数据采集与同步的无机器人采集系统，并支持位姿与夹爪映射下的遥操作。<br>
在四个接触丰富任务上，FOMI在无机器人采集和遥操作中分别比最佳基线提升约29%和18%的采集效率。基于FOMI采集的演示可训练策略，在挑战性接触丰富操作任务中取得高成功率。</p></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.14679">HumanPhys: A Human-Centric Physical-World Perception Benchmark for Real-World Visual Reasoning</a><p>本文提出HumanPhys，一个以人为中心的真实世界物理感知基准及同管线生成的训练语料。它系统探测空间状态、运动学、眨眼事件、形变、光照和相机姿态六个维度，问题涵盖深度、人际距离、注视角、位移、速度、朝向步态轨迹、眨眼次数、接触形变强度及光照与相机自运动。所有标签均由传感器标定、源元数据或渲染器状态程序化生成，而非人工标注或基于基准帧的估计器。<br>
◆ 首次构建联合监督上述六类人类中心物理量的MLLM基准与训练语料，填补现有基准仅部分覆盖的空白。<br>
◆ 通过直接元数据或渲染器状态获得物理接地标签，避免标注偏差并支持可扩展生成。<br>
◆ 全面评测开源与闭源MLLM，发现六个能力维度仍具挑战且仅部分可分离，为多模态物理感知研究提供新基准。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11531">RAGNAROK: Radar-Aided Gravity-Normalized Alignment for Robust Open Keyframe-based Radar-Visual-Kinematic-Inertial SLAM</a> · <a href="https://github.com/hanjun815/RAGNAROK">代码</a><p>本文提出RAGNAROK，这是首个面向腿式机器人、可在开放关键帧下运行的雷达-视觉-运动学-惯性SLAM系统，旨在提升非结构化环境中的鲁棒状态估计。<br>
◆ 提出滑动与滚动接触感知的腿部速度估计，使腿式运动学在打滑和接触变化时仍能提供可靠速度约束。<br>
◆ 设计运动学感知雷达因子与雷达辅助重力归一化对齐，增强偏航可观性并抑制长期漂移。<br>
◆ 引入退化感知图像增强、B样条雷达辅助本体感知骨干、自适应权重和在线外参标定，实现故障与退化感知融合。<br>
在公开和自采数据集上，RAGNAROK在恶劣条件下表现鲁棒并优于现有最优基线。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11236">Low-Cost Sensor Calibration for Indoor Air Quality Monitoring: A Dataset, Evaluation Scenarios, and a Lightweight Model</a><p>本文聚焦低成本室内空气质量监测中因非线性失真、噪声和时间漂移而必需的校准问题。传统严格成对校准要求每个部署位置共置参考传感器，且未考虑时空异质性。为此，作者发布了一个为期六个月、覆盖五个地点的多变量室内空气质量数据集，同时包含低成本与参考传感器测量及上下文元数据。<br>
◆ 基于该数据集定义了参考高效、位置迁移、长期漂移和事件条件四种评估场景，系统考察空间泛化以及对渐变和突变分布偏移的鲁棒性。<br>
◆ 由此推导设计需求，并提出一种结合输入窗口压缩、残差时序融合与特征融合的轻量时序模型。<br>
实验显示该模型在四类场景中均实现强校准性能，并保持较低的边缘推理成本。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10409">RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments</a><p>◆ 提出RobotWorld，一个面向“机器人使用”的多模态智能体仿真基准，将指令与观察通过机器人接口转化为物理任务执行。<br>
◆ 覆盖84个任务，横跨操作、移动操作、运动、驾驶与空中控制，并设置显式交互预算和可执行成功检查。<br>
◆ 结合任务结果与执行轨迹分析，系统识别可迁移能力与阻碍可靠完成的缺口。<br>
◆ 发现智能体能构建图像分割、相机标定、空间估计和动力学计算等复杂感知控制流程，但这些能力无法稳定组合为成功行为。<br>
◆ 归纳出丢失任务相关物体状态、未纠正无效动作、恢复过晚、把未完成任务误判为完成等失败模式，并揭示Astra与Opus 5.5在不同任务类型上的优势差异。<br>
该工作既提供严格试验场，也给出实证能力缺口，为训练和设计更可靠的物理世界智能体确立具体目标。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10346">Hall Effect-Based Tactile Force Detection Sensor for Robot-Assisted Minimally Invasive Surgery</a><p>论文针对机器人微创手术中医生与器械机械隔离导致触觉反馈缺失的问题，提出一种可贴附于手术工具抓取面的紧凑型触觉力传感器。该传感器采用霍尔效应传感器与磁铁嵌入可变形弹性体接触层的设计，集成三个毫米级传感单元，并通过六自由度并联机器人完成校准。<br>
◆ 创新在于将霍尔效应与嵌入式磁铁、弹性体接触层结合，实现毫米级三传感单元的微型化力触觉检测。<br>
◆ 每个传感单元均能检测法向力和剪切力，平均RMSE为2.133 kPa。<br>
◆ 传感器在体模和离体猪组织上验证，可感知牵拉和滑移等触觉事件。<br>
◆ 该工作为力敏感机器人微创手术提供了小型化、可集成的霍尔触觉传感方案，有助于恢复手术触觉反馈。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09853">DeltaSplat: Iterative Gaussian Refinement for Pose-Free Feed-Forward 3D Gaussian Splatting</a><p>DeltaSplat针对无位姿前馈3DGS中相机误差传播导致高斯几何与光度不准的问题，提出轻量迭代细化模块。<br>
◆ 通过在当前高斯于输入视角渲染，并依据渲染残差迭代预测每个高斯的位置、不透明度和颜色更新，纠正单次预测误差。<br>
◆ 将每像素Plücker射线与渲染深度作为软几何先验，缓解仅凭2D残差无法确定3D修正的欠定问题。<br>
◆ 采用双分支卷积混合器融合上述先验与残差，并由按属性分头解码生成高斯更新，仅增加约2.2%参数且推理保持完全前馈。<br>
在DL3DV无位姿设置下达到26.64 dB PSNR，比最先进骨干提升1.75 dB，并超过有真值相机的基线，在6-24视图和所有相机模式下均有一致增益。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08425">MIM-VLA: Learning Physical Interaction Representations from Gripper Motor Feedback</a><p>MIM-VLA提出一种基于夹爪电机反馈的VLA架构，将近期电流、位置、速度和信号有效性编码为128维交互token，以显式表征接触后的物理响应。<br>
◆ 仅用电机信号预训练MIM，并借助人工审核的接触与交互阶段标签学习物理交互表示。<br>
◆ 该交互token只条件化SmolVLA的夹爪动作通路，保持机械臂动作和位置控制接口不变。<br>
◆ 同一token驱动MEM选择器VLM，对候选交互进行比较，生成基于证据的选择与解释。<br>
◆ 在真实实验中，它支持阻力比较、主动探测区分视觉相似的真品与复制品，以及轻柔抓取易碎物体并泛化到留出实例。<br>
在13对物体测试中，MIM-VLA以75.0%选择更高阻力物体，优于SmolVLA的48.8%，且无需额外触觉阵列、力扭矩传感器、校准力估计或直接电流控制。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.06813">Less Context, Better Geometry: Masked Geometric Encoder for Robust 3D Foundation Models</a><p>本文针对3D基础模型中全连接全局注意力的二次复杂度和跨视角噪声传播问题，提出掩码几何编码器MGE。它在训练时策略性丢弃帧token，并从预训练全上下文教师模型蒸馏，使模型在不完整跨视角上下文中学习更丰富、鲁棒的单帧几何表示。<br>
◆ 提出MGE，通过掩码全局注意力与教师蒸馏，增强遮挡和假相似视图下的鲁棒几何表示。<br>
◆ 引入中间监督机制，避免因上下文缺失导致性能下降，同时保持标准基准上的高性能。<br>
◆ 设计Anchor-Guided Adaptive token merging，保留代表性锚帧并合并冗余token，实现高效推理。<br>
◆ 在有限视角设置下实现推理加速，并比现有高效推理方法保持更高重建质量。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05604">Building A Multi-Sensor Platform For Autonomous Driving Research: Challenges and Lessons Learned</a><p>本文核心贡献是报告一个面向自动驾驶研究的灵活多传感器平台在开发与部署中的挑战和经验，为后续多传感器系统研发提供参考。它指出无论传感器类型如何，定制数据采集平台都会遇到机械设计、传感器标定、电源管理和时间同步等基础问题。作者总结采用GNSS授时与NTP协议实现系统级时间同步、面向不同配置的自定义标定流程，以及提升现场可靠性和数据完整性的设计实践，以增强可复现性与鲁棒性。<br>
◆ 以经验教训形式系统化呈现多传感器平台建设中的共性挑战，填补平台设计参考空白。<br>
◆ 提出基于GNSS授时和NTP协议的系统级时间同步策略，应对多传感器时间一致性问题。<br>
◆ 设计面向不同传感器配置的自定义标定流程，并融入提升现场部署可靠性与数据完整性的工程实践。</p></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2610.04552">Online Target-less Radar-LiDAR-Camera Extrinsic Calibration via Joint Optimization</a><p>本文研究雷达-激光雷达-相机系统的在线无目标外参标定，以提升复杂环境下多传感器融合的可靠性。针对现有无目标方法多面向单一传感器对、组合结果难以保证三传感器一致性，以及雷达稀疏噪声使雷达相关配对不可靠的问题，提出联合标定框架。该框架为每个传感器对构建残差并联合优化所有外参，以最小化整体残差，从而获得全局一致标定。<br>
◆ 提出三传感器联合优化框架，避免分步成对标定带来的不一致性。<br>
◆ 设计自适应雷达噪声滤波器，利用距离相关余量剔除虚假雷达回波。<br>
◆ 提出对应累积策略，跨帧聚合稀疏雷达对应，并在自建城市数据集上验证，较先进相机-激光雷达基线降低所有传感器对外参误差。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.06922">An Assessment of the Triangulation Capabilities of a Multi-Site All-Sky Infrared Camera Array</a><p>本文报告Galileo Project在拉斯维加斯附近部署三套全天空长波红外相机阵列，并建立多站三角测量管线以刻画天空目标。<br>
◆ 构建三站点、每站八台LWIR相机的IR-Dalek阵列，实现360度方位覆盖和公里级基线联合观测。<br>
◆ 提出逐时刻瞬时三维位置估计，以加权平方距离最小化融合同时视线，权重计入相机指向误差与目标距离。<br>
◆ 在LWIR缺乏恒星和固定地标的条件下，利用ADS-B飞机作为参考源完成内外参标定。<br>
◆ 设计多传感器轨迹关联方案，判定不同相机检测是否属于同一目标。<br>
◆ 用一周1650相机小时、2.1亿检测和530万轨迹验证，与ADS-B对比，三站解99%距离误差在5%内，单站对83%，并给出识别完整度随表观尺寸变化，50%阈值对应1.8像素翼展。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02580">Physical AI Smart Spaces: A Large-Scale Benchmark for Multi-Camera 3D Perception in Smart Spaces</a><p>本文提出Physical AI Smart Spaces，一个面向室内智能空间的大规模多类别多摄像头3D感知基准，包含超过280小时同步1080p视频、近1800个摄像头，覆盖仓库、医院、零售等场景。<br>
它提供多摄像头身份、2D/3D边界框、相机标定及可用深度等自动标注，并覆盖Isaac Sim合成、Cosmos Transfer外观增强、真实Sim2Real评估以及两个仓库部署中的时间同步、VGGT自动标定和跨摄像头3D框验证。<br>
◆ 首个同时提供大规模、多类别、多摄像头室内智能空间3D感知数据的基准。<br>
◆ 建立从合成生成、外观增强到真实部署、标准化提交与排行榜的完整评测流程。<br>
◆ 提出HOTA的3D实例化，将2D框跟踪评估扩展到3D位置和3D框。<br>
◆ 通过AI City Challenge基线展示从仅行人3D位置跟踪到多类别3D框跟踪的演进。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.01438">The Impact of Processing Parameters on High-Accuracy Measurements in UAV Photogrammetry</a><p>本文针对无人机摄影测量中处理流程，尤其是光束法平差参数设置对高精度测量影响研究不足的问题，开展系统性全因子实验。研究基于1.5年、220公顷区域内10个无人机数据集，评估768种处理变体和8个关键参数。结果显示最终三维精度差异巨大，最佳RMSE为16毫米，最差达303毫米，最关键因素为地面控制点数量、额外相机检校校正及PPK GNSS确定相机投影中心坐标。研究还评估工作流优化对位移、倾斜变化和水平应变确定的影响，随机位移误差稳定在约6-7毫米，系统误差在各轴降低超过一半，垂直中位绝对误差由14毫米降至7毫米。<br>
◆ 首次开展大规模、面向实践的处理参数选择评估，揭示其对摄影测量产品和变形指标确定精度的深层影响。<br>
◆ 提出可操作的优化建议，支撑更稳健、可重复的高精度无人机摄影测量监测工作流。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37350">Generalizable Target-Less Joint Intrinsic-Extrinsic Camera-LiDAR Calibration using Deep Pixel-Point Correspondences</a><details><summary>摘要</summary>本文提出一种全自动、无目标的相机-LiDAR联合标定框架，可直接从原始图像和LiDAR扫描中联合估计相机内参、径向切向畸变及相机-LiDAR外参。<br>
◆ 将基于深度像素点对应的无目标标定从校正图像扩展到原始相机，通过合成增强实现内参与畸变感知的对应学习。<br>
◆ 在标定过程中迭代耦合对应预测与非线性优化，联合精化相机参数和相对传感器变换。<br>
◆ 在未见KITTI配置和三个真实机器人平台上零样本验证，联合标定在恢复准确内参的同时提升了外参精度。<br>
实验表明该方法优于依赖预标定相机的对应标定方法，并具备跨配置与跨平台的泛化能力。</details></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36859">ActiveAlign: Aligning Egocentric Manipulation via Active Perception</a><details><summary>摘要</summary>本文针对Real2Sim2Real中被动感知导致real2sim差距的问题，提出基于主动感知的对齐框架ActiveAlign，通过机器人交互主动缩小仿真与现实差异。<br>
◆ 提出ActiveAlign-Waving，利用主动手部运动与可微渲染完成手眼标定，减少未标定观测带来的对齐误差。<br>
◆ 提出ActiveAlign-Touching，借助触觉反馈精化物体对齐，实现毫米级精度。<br>
两个模块互补，共同提升real2sim对齐质量，使仿真表示更利于规划、可解释与安全执行。<br>
作者还利用ActiveAlign-Waving为开源未标定机器人操作数据集整理仿真环境，并在真实Unitree G1上验证按按钮、移动滑块等毫米级细操作。<br>
整体上，该工作将主动感知引入Real2Sim2Real对齐，为精细机器人操作提供可落地的校准与对齐方案。</details></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36785">OmniGlimpse: Asymmetric Identity Memory for Online Multi-View Tracking</a><details><summary>摘要</summary>论文研究在线多视角身份维护OMIM：目标在每个视角仅初始化一次，之后不再提供身份标签，且不依赖离线场景训练或相机标定，需在遮挡和出视野情况下维持跨视角身份一致。为此提出OmniGlimpse非对称提议-验证框架，将自适应关联与稳定身份整合解耦。<br>
◆表示层：用短期局部与跨视角证据在目标自适应空间生成关联提议，同时用冻结编码器定义的标准空间维护长期身份分布用于验证。<br>
◆更新层：短期证据仅指导当前关联，自举后只有经过验证的观测才能更新持久记忆或驱动自适应。<br>
◆在线机制：无需离线场景特定训练和标定，兼顾外观变化适应与可靠证据向稳定身份锚点的巩固。<br>
实验在统一目标指定协议下，M3Track较最佳在线基线提升9.1 IDF1和22.1 CVIDF1，MvMHAT提升20.3和26.2，且IDF1超过离线训练参考并保持跨视角关联竞争力。</details></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35301">Spectral fingerprint recognition of mobile signals via Rydberg atomic sensors</a><details><summary>摘要</summary>本文提出一种基于里德堡电磁诱导透明光谱与深度学习的量子移动信号分类框架，实现对真实无线信号的智能识别与频谱监测。<br>
◆构建了涵盖蜂窝语音通话、Wi-Fi及三个商用手机品牌5G信号的频谱指纹数据集，并验证里德堡原子传感器用于移动信号分类的可行性。<br>
◆采用卷积神经网络在该数据集上取得93.44%的初始基线分类准确率。<br>
◆提出渐进微调策略持续适应由时间和环境变化引起的光谱漂移，使预训练模型在多样部署场景下保持稳健分类。<br>
◆在蜂窝语音、Wi-Fi及其共存等动态无线条件下实现连续实时监测，60秒测量中获得87.67%的整体帧级识别准确率。<br>
◆打通了里德堡原子射频传感与智能无线信号感知的路径，为实时频谱监测和量子射频感知应用提供新方案。</details></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31334">GelSlim 5.0: Unifying Vision and Touch with a Single Fingertip Camera</a><details><summary>摘要</summary>GelSlim 5.0提出一种仅用单个固定相机的指尖传感器，通过切换照明，在同一视点依次获取透过膜的视觉图像与接触敏感触觉图像，从而避免多相机外参标定。<br>
◆ 用单一相机与连续UV响应接触层统一视觉和触觉观测，实现共享视点下的序列采集。<br>
◆ 提出VisTacFusion多模态Transformer，为平面物体位姿和接触几何设置独立预测路径。<br>
◆ 设计非对称瓶颈融合，在引入视觉上下文的同时保留触觉空间特征，以估计深度和表面法线。<br>
◆ 引入模态丢弃机制，使模型支持成对输入或任一单模态推理。<br>
在12个已知物体的真实验证中，成对输入相对纯触觉将深度MSE、角度误差和平移L1分别降低61.2%、72.3%、61.3%；相对纯视觉分别降低93.7%、6.1%、8.6%。</details></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31123">WildDepth-v2: A Synchronized RGB--LiDAR--Radar Dataset and Benchmark for Metric Depth, Motion, and Tracking of Wildlife</a><details><summary>摘要</summary>本文提出WildDepth-v2，在同步RGB-LiDAR野生动物数据集基础上扩展成像雷达、标准化基准及度量运动与跟踪能力，为动物距离、运动和生态监测提供带度量真值的数据与评测框架。<br>
◆ 新增37个RGB-LiDAR-4D雷达序列共19716帧，提供逐点多普勒速度和实测误差预算，据称是首个成像雷达野生动物记录。<br>
◆ 构建冻结且校验的隐藏测试集，分别面向纯RGB距离估计与RGB加稀疏LiDAR深度补全，并在动物像素和背景像素上分开评估。<br>
◆ 利用LiDAR、雷达或单目深度将2D跟踪提升为度量3D轨迹，形成跨431条轨迹的运动与跟踪基准。<br>
实验表明，对象级雷达校准可在推理不用LiDAR时优于场景级LiDAR校准（AbsRel 0.120对0.198），动物级LiDAR仍最优（0.052）；每轨雷达缩放将3D位置误差从2.20米降至0.58米，并把检测函数偏差从-13%降至-2%，雷达多普勒迁移到LiDAR还使运动掩码更密、动物累积误差降低37%并估计径向速度（r=0.60，约低估50%）。</details></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.26659">SpatialScout: Can VLM Agents Actively Explore and Map 3D Scenes?</a> · <a href="https://github.com/JesseZZZZZ/SpatialScout">代码</a><details><summary>摘要</summary>本文提出SpatialScout，一个评估VLM智能体主动进行物体级3D建图的基准。该基准包含80个室内场景和3140个目标物体，要求智能体在有限交互预算下控制相机探索并估计共享坐标系中的物体中心。评估采用惩罚漏检的物体尺度重叠分数，同时衡量定位精度与目标覆盖率；实验显示最强模型Claude Opus 5.5平均重叠分数仅41.71%，IoU超0.5和0.9的目标分别占47.23%和3.25%。<br>
◆ 构建覆盖多场景多目标、带交互预算约束的主动物体级3D建图量化测试平台。<br>
◆ 设计联合定位精度与目标覆盖率的物体尺度重叠评估，惩罚漏检并区分粗布局与精确度量地图。<br>
◆ 揭示前沿VLM在视角选择、跨视图关联、几何估计和地图修正上的显著能力缺口。</details></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29438">A2I-Calib++: A Kinematics-Driven Anti-noise Active Calibration Framework for Whole-Body Multi-IMU Systems on Legged Robots</a><details><summary>摘要</summary>针对腿足机器人全身多IMU标定中运动激励不足及足滑、冲击和振动噪声问题，论文提出运动学驱动的抗噪主动标定框架A2I-Calib++，可在无人工标靶和目标IMU复杂调参下估计时间偏移、外参旋转平移与惯性偏置。<br>
◆ 设计受噪声各向同性启发的轨迹，并给出有限时域条件性命题，以生成足量激励并降低噪声敏感性。<br>
◆ 提出约束感知对抗运动先验控制器，将抗噪激励与滚动接触奖励结合，实现接触感知执行。<br>
◆ 构建接触约束虚拟IMU，融合预标定小腿IMU与关节运动学并基于滚动接触模型生成标定参考。<br>
仿真与真实四足平台实验表明，该方法显著降低噪声敏感性和标定误差，实现可重复的实机标定并提升腿足机器人本体感知里程计精度。</details></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28791">VeriCalib: Verifiable Target-Based LiDAR-Camera Calibration</a><details><summary>摘要</summary>本文将激光雷达-相机外参标定重构为可验证估计问题，并输出标定状态以指导接受结果或调整数据采集。<br>
◆ 提出两级外参补偿机制，指出拟合残差无法揭示观测与模型不一致及各方向可靠性，突破仅依赖RMSE评估的局限。<br>
◆ 构建结构化协方差，联合传播相机与激光雷达板特征不确定性及已知几何先验，并从残差估计方差分量尺度。<br>
◆ 在协方差上解耦旋转与平移，解析各方向精度并引导数据采集朝向最弱方向。<br>
◆ 提出视图内与跨视图检查，分别检验内部残差和观测间刚体差异，阈值在未知噪声下保持显著性水平。<br>
◆ 将最小可检测偏差扩展到外参，约束各方向最小可检测故障，并与上述准则共同形成标定状态。</details></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28571">Can a Display Be Used for Rapid LiDAR-Camera Extrinsic Calibration?</a> · <a href="https://github.com/ZuhaoZou2026/ScreenCalib">代码</a><details><summary>摘要</summary>ScreenCalib提出用普通可编程显示屏完成LiDAR-相机外参标定，相机观测屏幕显示的AprilTag，LiDAR测量屏幕物理表面与边界，从而减少专用标定板准备并实现间接跨模态关联。针对显示几何关联歧义和室内杂乱干扰，方法采用标签引导的显示屏提取、几何假设生成与优化，并利用周围场景边缘消歧。实验覆盖仿真及三种传感器平台、机械与非重复LiDAR、干净与杂乱环境，平移精度优于竞争标定板方法，联合多姿态优化进一步降低旋转和平移误差并改善渲染地图对齐。创新点：<br>
◆以普通显示屏作为可编程标定物，兼顾已知视觉标记与可控几何，减少专用靶标准备。<br>
◆通过标签引导提取、几何假设生成优化及场景边缘消歧，稳健解决LiDAR与相机间的间接跨模态关联歧义。<br>
◆提出单姿态静态标定与多姿态共识联合优化，后者无需连续运动或轨迹估计，并降低标签尺寸测量误差敏感性。</details></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27547">SynCalib: Breaking Dataset Shortcuts in LiDAR-Camera Calibration via Extrinsic-Controllable Synthesis</a><details><summary>摘要</summary>论文针对现有学习式LiDAR-Camera标定方法因训练数据外参多样性不足而过度拟合固定标称外参、产生数据集捷径并导致泛化差的问题，提出SynCalib数据生成框架。该框架利用带深度真值的全向图像数据集，在严格外参约束下合成多模态标定数据，以增强训练数据的外参多样性。<br>
◆提出外参可控的多模态标定数据合成框架，从数据源头打破固定标称外参导致的数据集捷径。<br>
◆在严格外参约束下生成LiDAR-Camera标定样本，提升外参多样性，使网络不再依赖单一标定配置。<br>
◆验证仅用合成数据训练的模型可在多种真实相机-LiDAR配置上零样本迁移，显著提升泛化性与鲁棒性。<br>
实验表明该数据能增强典型学习式标定网络的泛化与鲁棒性，作者还将公开数据生成代码、预训练模型和在线基准数据集。</details></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.25397">Visual-Inertial Odometry for Ground Robots with Dynamic Camera-IMU Extrinsic Calibration</a><details><summary>摘要</summary>本文针对视觉惯性里程计中传感器刚性安装假设限制适应性、难以应对结构运动的问题，研究时变相机-IMU外参标定，以提升地面机器人在动态结构运动场景下的定位适应性。<br>
◆ 提出基于Denavit-Hartenberg约定并融合机器人运动模型的动态相机-IMU外参标定方法，将外参随关节运动变化纳入建模。<br>
◆ 设计两步初始化策略高效估计初始关节角，为后续外参优化提供可靠起点，并支持时变相机-IMU外参的在线估计。<br>
仿真实验表明，该框架能有效适应相机-IMU外参变化，同时保持具有竞争力的定位精度。<br>
该工作的核心创新在于将机器人运动学引入动态外参标定，并通过初始化与在线优化结合实现时变外参的实用估计。</details></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.23479">HexaShell: A Thin Harness for Exploring the Limits of VLM Agents as Robot Coding Agents</a> · <a href="https://github.com/HexaFuture/HexaShell">代码</a><details><summary>摘要</summary>HexaShell提出一种面向机器人操作的“薄封装”编码智能体框架，让VLM智能体通过单一命令行把代码命令转为机器人动作，框架自身不做决策。<br>
◆ 它采用行动智能体与优化智能体协作：行动智能体执行每个回合，失败后优化智能体读取含命令、图像和消息的完整记录，定位原因并编写或修复带测试的小工具。<br>
◆ 学到的经验以代码形式沉淀，无需演示或训练，运行工具只依赖真实机器人也可获得的RGB图像、相机标定和机械臂状态。<br>
◆ 工具通过多视角三角定位找物体，仿真与硬件的输入一致，因此迁移到不同机械臂只需少量适配。<br>
◆ 在RoboDojo官方隐藏种子评测的42个任务各50回合中，HexaShell取得46.9%成功率和53.2进度分，达到官方榜单SOTA。<br>
实验表明其上限受接触操作限制而非推理：记忆任务达81.0%，精度任务仅32.0%，并开源已演化工具。</details></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19839">FOMI: A Force-Feedback Manipulation Interface for Teaching Contact-Rich Manipulation</a><details><summary>摘要</summary>本文提出FOMI，一种面向接触丰富操作教学的力反馈操作接口，旨在解决现有手持界面力反馈不足、演示采集困难的问题。其核心贡献是设计剪刀形机构，通过执行连杆将物体交互力直接传递到操作者双手，无需力传感器即可实现直觉力反馈，支持采集中的实时动作调整。<br>
◆ 采用无传感器力反馈机械结构，将交互力直接传给人手，增强接触丰富演示采集的直觉性与可调性。<br>
◆ 构建集成传感器标定、数据采集与同步的无机器人采集系统，并支持位姿与夹爪映射下的遥操作。<br>
在四个接触丰富任务上，FOMI在无机器人采集和遥操作中分别比最佳基线提升约29%和18%的采集效率。基于FOMI采集的演示可训练策略，在挑战性接触丰富操作任务中取得高成功率。</details></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.14679">HumanPhys: A Human-Centric Physical-World Perception Benchmark for Real-World Visual Reasoning</a><details><summary>摘要</summary>本文提出HumanPhys，一个以人为中心的真实世界物理感知基准及同管线生成的训练语料。它系统探测空间状态、运动学、眨眼事件、形变、光照和相机姿态六个维度，问题涵盖深度、人际距离、注视角、位移、速度、朝向步态轨迹、眨眼次数、接触形变强度及光照与相机自运动。所有标签均由传感器标定、源元数据或渲染器状态程序化生成，而非人工标注或基于基准帧的估计器。<br>
◆ 首次构建联合监督上述六类人类中心物理量的MLLM基准与训练语料，填补现有基准仅部分覆盖的空白。<br>
◆ 通过直接元数据或渲染器状态获得物理接地标签，避免标注偏差并支持可扩展生成。<br>
◆ 全面评测开源与闭源MLLM，发现六个能力维度仍具挑战且仅部分可分离，为多模态物理感知研究提供新基准。</details></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11531">RAGNAROK: Radar-Aided Gravity-Normalized Alignment for Robust Open Keyframe-based Radar-Visual-Kinematic-Inertial SLAM</a> · <a href="https://github.com/hanjun815/RAGNAROK">代码</a><details><summary>摘要</summary>本文提出RAGNAROK，这是首个面向腿式机器人、可在开放关键帧下运行的雷达-视觉-运动学-惯性SLAM系统，旨在提升非结构化环境中的鲁棒状态估计。<br>
◆ 提出滑动与滚动接触感知的腿部速度估计，使腿式运动学在打滑和接触变化时仍能提供可靠速度约束。<br>
◆ 设计运动学感知雷达因子与雷达辅助重力归一化对齐，增强偏航可观性并抑制长期漂移。<br>
◆ 引入退化感知图像增强、B样条雷达辅助本体感知骨干、自适应权重和在线外参标定，实现故障与退化感知融合。<br>
在公开和自采数据集上，RAGNAROK在恶劣条件下表现鲁棒并优于现有最优基线。</details></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11236">Low-Cost Sensor Calibration for Indoor Air Quality Monitoring: A Dataset, Evaluation Scenarios, and a Lightweight Model</a><details><summary>摘要</summary>本文聚焦低成本室内空气质量监测中因非线性失真、噪声和时间漂移而必需的校准问题。传统严格成对校准要求每个部署位置共置参考传感器，且未考虑时空异质性。为此，作者发布了一个为期六个月、覆盖五个地点的多变量室内空气质量数据集，同时包含低成本与参考传感器测量及上下文元数据。<br>
◆ 基于该数据集定义了参考高效、位置迁移、长期漂移和事件条件四种评估场景，系统考察空间泛化以及对渐变和突变分布偏移的鲁棒性。<br>
◆ 由此推导设计需求，并提出一种结合输入窗口压缩、残差时序融合与特征融合的轻量时序模型。<br>
实验显示该模型在四类场景中均实现强校准性能，并保持较低的边缘推理成本。</details></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10409">RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments</a><details><summary>摘要</summary>◆ 提出RobotWorld，一个面向“机器人使用”的多模态智能体仿真基准，将指令与观察通过机器人接口转化为物理任务执行。<br>
◆ 覆盖84个任务，横跨操作、移动操作、运动、驾驶与空中控制，并设置显式交互预算和可执行成功检查。<br>
◆ 结合任务结果与执行轨迹分析，系统识别可迁移能力与阻碍可靠完成的缺口。<br>
◆ 发现智能体能构建图像分割、相机标定、空间估计和动力学计算等复杂感知控制流程，但这些能力无法稳定组合为成功行为。<br>
◆ 归纳出丢失任务相关物体状态、未纠正无效动作、恢复过晚、把未完成任务误判为完成等失败模式，并揭示Astra与Opus 5.5在不同任务类型上的优势差异。<br>
该工作既提供严格试验场，也给出实证能力缺口，为训练和设计更可靠的物理世界智能体确立具体目标。</details></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10346">Hall Effect-Based Tactile Force Detection Sensor for Robot-Assisted Minimally Invasive Surgery</a><details><summary>摘要</summary>论文针对机器人微创手术中医生与器械机械隔离导致触觉反馈缺失的问题，提出一种可贴附于手术工具抓取面的紧凑型触觉力传感器。该传感器采用霍尔效应传感器与磁铁嵌入可变形弹性体接触层的设计，集成三个毫米级传感单元，并通过六自由度并联机器人完成校准。<br>
◆ 创新在于将霍尔效应与嵌入式磁铁、弹性体接触层结合，实现毫米级三传感单元的微型化力触觉检测。<br>
◆ 每个传感单元均能检测法向力和剪切力，平均RMSE为2.133 kPa。<br>
◆ 传感器在体模和离体猪组织上验证，可感知牵拉和滑移等触觉事件。<br>
◆ 该工作为力敏感机器人微创手术提供了小型化、可集成的霍尔触觉传感方案，有助于恢复手术触觉反馈。</details></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09853">DeltaSplat: Iterative Gaussian Refinement for Pose-Free Feed-Forward 3D Gaussian Splatting</a><details><summary>摘要</summary>DeltaSplat针对无位姿前馈3DGS中相机误差传播导致高斯几何与光度不准的问题，提出轻量迭代细化模块。<br>
◆ 通过在当前高斯于输入视角渲染，并依据渲染残差迭代预测每个高斯的位置、不透明度和颜色更新，纠正单次预测误差。<br>
◆ 将每像素Plücker射线与渲染深度作为软几何先验，缓解仅凭2D残差无法确定3D修正的欠定问题。<br>
◆ 采用双分支卷积混合器融合上述先验与残差，并由按属性分头解码生成高斯更新，仅增加约2.2%参数且推理保持完全前馈。<br>
在DL3DV无位姿设置下达到26.64 dB PSNR，比最先进骨干提升1.75 dB，并超过有真值相机的基线，在6-24视图和所有相机模式下均有一致增益。</details></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08425">MIM-VLA: Learning Physical Interaction Representations from Gripper Motor Feedback</a><details><summary>摘要</summary>MIM-VLA提出一种基于夹爪电机反馈的VLA架构，将近期电流、位置、速度和信号有效性编码为128维交互token，以显式表征接触后的物理响应。<br>
◆ 仅用电机信号预训练MIM，并借助人工审核的接触与交互阶段标签学习物理交互表示。<br>
◆ 该交互token只条件化SmolVLA的夹爪动作通路，保持机械臂动作和位置控制接口不变。<br>
◆ 同一token驱动MEM选择器VLM，对候选交互进行比较，生成基于证据的选择与解释。<br>
◆ 在真实实验中，它支持阻力比较、主动探测区分视觉相似的真品与复制品，以及轻柔抓取易碎物体并泛化到留出实例。<br>
在13对物体测试中，MIM-VLA以75.0%选择更高阻力物体，优于SmolVLA的48.8%，且无需额外触觉阵列、力扭矩传感器、校准力估计或直接电流控制。</details></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.06813">Less Context, Better Geometry: Masked Geometric Encoder for Robust 3D Foundation Models</a><details><summary>摘要</summary>本文针对3D基础模型中全连接全局注意力的二次复杂度和跨视角噪声传播问题，提出掩码几何编码器MGE。它在训练时策略性丢弃帧token，并从预训练全上下文教师模型蒸馏，使模型在不完整跨视角上下文中学习更丰富、鲁棒的单帧几何表示。<br>
◆ 提出MGE，通过掩码全局注意力与教师蒸馏，增强遮挡和假相似视图下的鲁棒几何表示。<br>
◆ 引入中间监督机制，避免因上下文缺失导致性能下降，同时保持标准基准上的高性能。<br>
◆ 设计Anchor-Guided Adaptive token merging，保留代表性锚帧并合并冗余token，实现高效推理。<br>
◆ 在有限视角设置下实现推理加速，并比现有高效推理方法保持更高重建质量。</details></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05604">Building A Multi-Sensor Platform For Autonomous Driving Research: Challenges and Lessons Learned</a><details><summary>摘要</summary>本文核心贡献是报告一个面向自动驾驶研究的灵活多传感器平台在开发与部署中的挑战和经验，为后续多传感器系统研发提供参考。它指出无论传感器类型如何，定制数据采集平台都会遇到机械设计、传感器标定、电源管理和时间同步等基础问题。作者总结采用GNSS授时与NTP协议实现系统级时间同步、面向不同配置的自定义标定流程，以及提升现场可靠性和数据完整性的设计实践，以增强可复现性与鲁棒性。<br>
◆ 以经验教训形式系统化呈现多传感器平台建设中的共性挑战，填补平台设计参考空白。<br>
◆ 提出基于GNSS授时和NTP协议的系统级时间同步策略，应对多传感器时间一致性问题。<br>
◆ 设计面向不同传感器配置的自定义标定流程，并融入提升现场部署可靠性与数据完整性的工程实践。</details></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2610.04552">Online Target-less Radar-LiDAR-Camera Extrinsic Calibration via Joint Optimization</a><details><summary>摘要</summary>本文研究雷达-激光雷达-相机系统的在线无目标外参标定，以提升复杂环境下多传感器融合的可靠性。针对现有无目标方法多面向单一传感器对、组合结果难以保证三传感器一致性，以及雷达稀疏噪声使雷达相关配对不可靠的问题，提出联合标定框架。该框架为每个传感器对构建残差并联合优化所有外参，以最小化整体残差，从而获得全局一致标定。<br>
◆ 提出三传感器联合优化框架，避免分步成对标定带来的不一致性。<br>
◆ 设计自适应雷达噪声滤波器，利用距离相关余量剔除虚假雷达回波。<br>
◆ 提出对应累积策略，跨帧聚合稀疏雷达对应，并在自建城市数据集上验证，较先进相机-激光雷达基线降低所有传感器对外参误差。</details></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.06922">An Assessment of the Triangulation Capabilities of a Multi-Site All-Sky Infrared Camera Array</a><details><summary>摘要</summary>本文报告Galileo Project在拉斯维加斯附近部署三套全天空长波红外相机阵列，并建立多站三角测量管线以刻画天空目标。<br>
◆ 构建三站点、每站八台LWIR相机的IR-Dalek阵列，实现360度方位覆盖和公里级基线联合观测。<br>
◆ 提出逐时刻瞬时三维位置估计，以加权平方距离最小化融合同时视线，权重计入相机指向误差与目标距离。<br>
◆ 在LWIR缺乏恒星和固定地标的条件下，利用ADS-B飞机作为参考源完成内外参标定。<br>
◆ 设计多传感器轨迹关联方案，判定不同相机检测是否属于同一目标。<br>
◆ 用一周1650相机小时、2.1亿检测和530万轨迹验证，与ADS-B对比，三站解99%距离误差在5%内，单站对83%，并给出识别完整度随表观尺寸变化，50%阈值对应1.8像素翼展。</details></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02580">Physical AI Smart Spaces: A Large-Scale Benchmark for Multi-Camera 3D Perception in Smart Spaces</a><details><summary>摘要</summary>本文提出Physical AI Smart Spaces，一个面向室内智能空间的大规模多类别多摄像头3D感知基准，包含超过280小时同步1080p视频、近1800个摄像头，覆盖仓库、医院、零售等场景。<br>
它提供多摄像头身份、2D/3D边界框、相机标定及可用深度等自动标注，并覆盖Isaac Sim合成、Cosmos Transfer外观增强、真实Sim2Real评估以及两个仓库部署中的时间同步、VGGT自动标定和跨摄像头3D框验证。<br>
◆ 首个同时提供大规模、多类别、多摄像头室内智能空间3D感知数据的基准。<br>
◆ 建立从合成生成、外观增强到真实部署、标准化提交与排行榜的完整评测流程。<br>
◆ 提出HOTA的3D实例化，将2D框跟踪评估扩展到3D位置和3D框。<br>
◆ 通过AI City Challenge基线展示从仅行人3D位置跟踪到多类别3D框跟踪的演进。</details></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.01438">The Impact of Processing Parameters on High-Accuracy Measurements in UAV Photogrammetry</a><details><summary>摘要</summary>本文针对无人机摄影测量中处理流程，尤其是光束法平差参数设置对高精度测量影响研究不足的问题，开展系统性全因子实验。研究基于1.5年、220公顷区域内10个无人机数据集，评估768种处理变体和8个关键参数。结果显示最终三维精度差异巨大，最佳RMSE为16毫米，最差达303毫米，最关键因素为地面控制点数量、额外相机检校校正及PPK GNSS确定相机投影中心坐标。研究还评估工作流优化对位移、倾斜变化和水平应变确定的影响，随机位移误差稳定在约6-7毫米，系统误差在各轴降低超过一半，垂直中位绝对误差由14毫米降至7毫米。<br>
◆ 首次开展大规模、面向实践的处理参数选择评估，揭示其对摄影测量产品和变形指标确定精度的深层影响。<br>
◆ 提出可操作的优化建议，支撑更稳健、可重复的高精度无人机摄影测量监测工作流。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-09">2026-09 · 21 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 21 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39627">Introduction to Computer Vision</a><p>这本书以代码优先方式介绍计算机视觉，覆盖经典二维图像处理、经典三维视觉与深度学习三大部分，组织为44个短章。<br>
◆ 从第一性原理逐步构建主题，涵盖图像算术、形态学、卷积、金字塔、频域滤波、特征检测、光流、立体视觉、投影几何、相机标定和运动恢复结构。<br>
◆ 完整串联现代深度学习脉络，从单个神经元到卷积网络、反向传播、经典架构、迁移学习、目标检测、语义与实例分割，并延伸至混合精度与并行训练等工程实践。<br>
◆ 所有技术均用Python和NumPy或PyTorch直接实现，并与OpenCV或PyTorch库函数数值对照，使数学原理与真实及合成数据上的具体行为可见。<br>
◆ 材料借助AI从免费在线课程笔记提炼，将大量工作代码压缩为简明数学阐述，同时保留可验证、可复现的结果。<br>
它可作为学生和从业者理解计算机视觉算法及其Python实现的自包含参考。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.34302">CAT-Free: Multi-View Pedestrian Localization without Calibration, Annotations, or Target-Scene Training via Adaptive Geometric Filtering</a><p>CAT-Free提出仅用同步RGB视频即可完成多视角行人定位，无需相机标定、位置标注或目标场景训练。<br>
◆ 它从视频自动估计相机配置，并融合多相机观测估计行人位置。<br>
◆ 针对自动估计误差，引入两个自适应几何滤波器，阈值由输入序列自动确定，剔除不可靠定位。<br>
◆ 在WildTrack、MultiviewX和GMVD上分别取得82.5、84.5、65.7 MODA，且能跨场景无重调迁移。<br>
◆ 定位不确定性可有效预测MODA，相关系数r=-0.98，提供无需标签的可靠性估计。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36779">DRHeC: Differentiable Rendering for Hand-Eye Calibration with RGB-Based Gradients</a><p>本文提出DRHeC，一种基于RGB的可微渲染手眼标定框架，用于解决传统标记法依赖标记精度、无标记学习法依赖网络特征，以及现有可微渲染使用二值掩码导致细节丢失、优化不稳定和易陷局部极小的问题。<br>
◆ 提出RGB可微渲染框架，融合颜色与掩码几何特征，提供更丰富的几何和外观线索，提升标定精度与优化稳定性。<br>
◆ 提出掩码引导的图像到图像翻译方法，在翻译过程中显式保持颜色与几何一致性。<br>
通过仿真和真实实验验证，该方法具有较强精度与鲁棒性，并明显优于现有可微渲染方法。<br>
在UR5e真实实验中，抓取成功率达88.9%，插入成功率达57.4%，分别比EasyHeC高46.3和48.1个百分点。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29214">From WPT to Encrypted Telemetry: A Battery-Free Backscattering-based Polarimetric Wireless Sensor</a><p>本文提出一种由辐射式无线携能供电的室内无电池无线传感节点，面向安全、节能的主动感知。该节点集成温湿度、气压和VOC测量，并由低功耗MCU完成校准、VOC指数计算、载荷格式化和AES-128加密。实验表明，多传感器读出与加密传输可靠，且完整感知-计算-加密-传输周期能耗极低。<br>
◆将无电池传感从简单采集回传推进到具备节点计算与AES-128加密保护的安全遥测。<br>
◆在同一低功耗平台上融合多参数环境感知、VOC指数推导、数据格式化与加密传输。<br>
◆提出1-bit控制的反向散射整流天线，同时完成辐射WPT能量收集并产生正交极化反向散射信号，实现稳健极化通信。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.31754">Calibration-Free Surface Normals Estimation in Vision-Based Tactile Sensing using Universal Photometric Stereo</a><p>本文提出一种免标定的视触觉接触表面法向估计方法，利用通用光度立体神经网络直接从触觉图像推断法向。作者在三种不同光学系统传感器上验证了跨传感器适用性，并在金属球、自然纹理物体及Dome形Digit 360实验中取得平均角误差6.56°、10.66°和10.18°的结果。这表明在充分照明下，仅用合成数据训练的模型也能稳健估计真实接触面法向。<br>
◆ 提出免标定的通用光度立体框架，直接估计接触面法向，免除物理探针标定。<br>
◆ 证明通用方法可跨不同光学系统传感器迁移，并匹配标定基线的精度。<br>
◆ 为不同视触觉传感器建立统一接触面表示，推动可迁移触觉感知。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.27006">Laser-Tracker-Assisted Camera-to-Robot Calibration for Mobile Robots</a><p>本文提出一种激光跟踪仪辅助的移动机器人相机手眼标定方法，将激光跟踪仪的三维计量与相机的二维观测相结合。该方法在作者此前面向地面观测移动机器人的标定工作基础上，给出了在跟踪仪定位的移动机器人坐标系中估计相机位姿的广义公式。<br>
◆ 将激光跟踪仪三维计量与相机二维观测融合，用于移动机器人上的相机外参标定。<br>
◆ 通过串联多个标定目标，放松了先前方法对机器人和相机配置的假设与限制。<br>
◆ 提出更通用的相机到机器人标定框架，可支持多种配备相机的移动机器人系统。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25625">From Instrument-Mounted Demonstrations to In-Vivo Execution: Learning Bimanual Laparoscopic Appendectomy Without Robot-Collected Demonstrations</a><p>本文提出从手持腹腔镜器械演示到活体执行的端到端流程，将术中器械运动捕获并用于训练手术机器人策略，在活兔上验证。<br>
◆ 设计仅装在标准腹腔镜器械杆上的状态记录器，融合惯性、飞行时间与霍尔传感器，无外部相机或追踪器即可恢复器械位姿和钳口状态。<br>
◆ 构建传感器延迟测量与对齐数据管道，以机器人真值校准各通道并生成观察-动作对。<br>
◆ 使用微调DINOv3骨干的扩散策略，并通过由离体兔阑尾深度图重建的物理模拟器闭环选择设计。<br>
◆ 在849条四只活兔演示上重训练，部署于另四只活兔并带电外科，医生选择手术阶段，四只中三只完成阑尾切除。<br>
◆ 证明机器人无需采集演示，仅作校准时序参考和执行器，医生自身器械演示足以训练、选择并部署双臂活体手术策略，且公开两个演示数据集。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23418">HEARTH: An Object-Centric RGB-Thermal-3D Dataset for Temperature-Aware Robot Manipulation</a><p>HEARTH 是一个以物体为中心、同时包含 RGB、热成像与 3D 几何并带真实温度测量的机器人操作数据集，覆盖 18 类日常物品的 90 个物体和 145 个状态。<br>
◆ 构建了将表观表面温度经相机标定和位姿迁移映射到重建网格的采集流程，并提供原始温度、相机参数、RGB 纹理网格与热纹理。<br>
◆ 基于这些资产构建三个 LIBERO 衍生任务并采集 1,200 条演示，用于微调预训练 VLA 模型 π0.5。<br>
◆ 通过消融证明热观测对温度相关物体选择任务有效，成功率从仅 RGB 基线的 35.0% 提升到 75.0%。<br>
这些贡献表明 HEARTH 能支持温度感知的机器人操作学习，并可用于训练策略遵循温度相关指令。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.07516">P$^2$Calib: Utilizing Pattern Priors for LiDAR-Camera Extrinsic Calibration</a><p>本文提出P2Calib，一种利用标定板CAD模型提供的模式先验来提升激光雷达与相机外参标定精度的方法。针对传统四孔标定流程中激光雷达侧孔中心提取受稀疏角覆盖与混合像素影响的问题，该方法将已知孔半径作为拟合约束，有效防止中心估计在数据稀疏时发生退化。进一步地，P2Calib将四个孔的刚性矩形布局作为全局一致性约束，用于修正各孔之间的残余误差。上述两种先验被集成到一个包含完整标定流程的交互式工具中。在模拟与真实数据集上的实验表明，相比基线，联合配准残差分别降低90%和82%，留出重投影误差分别降低96%和77%。代码与数据已公开。<br>
◆创新点一：将已知孔半径作为拟合约束，缓解稀疏角覆盖导致的孔中心估计退化。<br>
◆创新点二：利用四孔刚性矩形布局作为全局一致约束，消除跨孔残余误差，提升整体标定精度。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.22619">GaitVista: Reliability-Aware AI Measurement toward Accessible Longitudinal Gait Assessment</a><p>GaitVista提出一种面向可及纵向步态评估的可靠性感知测量层，核心是避免传感失效被误判为患者变化。<br>
◆ 它用轻量门控按关节和帧分配视觉贡献，综合相机覆盖、局部视觉质量、跨模态不一致和根运动连续性来估计可靠性。<br>
◆ 它将关节-帧可靠性显式暴露供检查，使多模态融合不再条件盲，并提升可解释性。<br>
◆ 在七种干净与退化传感条件下，它降低全身和下半身平均误差27.7%和27.8%，取得融合方法中最差条件最低误差，并将与关节-帧oracle差距从2.76至5.33厘米降至1.11厘米。<br>
在MoVi上，它是唯一可部署且同时优于两个单模态流的融合方法，标记支持误差较最强学习融合基线降低6.4%，并在TotalCapture上使双膝屈曲波形精度提升18.9%。<br>
惯性数据中位置和时间变化的磁干扰支持其可靠性前提，但研究仅限健康受控参与者且保留个体IMU校准，因此是迈向可及步态评估的进展，而非已验证临床应用。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.13812">GeomVLA: Unifying Scene, Motion, and Action in 3D</a><p>GeomVLA提出统一场景、运动与动作的VLA模型，在机器人中心3D坐标系中融合感知、潜在场景运动预测与动作生成。<br>
◆ 将预训练VLM特征借助深度和相机标定提升为空间接地的3D场景token，同时保留VLM语义表征。<br>
◆ 提出3D Scene Trajectory Denoiser，以任务为条件学习场景点未来3D运动的潜在表示。<br>
◆ 不直接开环执行预测轨迹，而是提取中间运动token，通过几何感知注意力条件化3D flow-based动作去噪器。<br>
实验上在CALVIN达SOTA，LIBERO和RoboTwin2.0有竞争力，真实操作无机器人动作预训练也超越强基线。<br>
消融表明仅未来运动推理不够，主要增益来自场景表示、运动预测与动作在感知到动作全流程中保持几何一致。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15227">Closed-form Bayesian homography estimation from noisy point correspondences</a><p>本文针对传统单应估计多只给点估计、不直接量化噪声不确定性的问题，提出一种快速的贝叶斯单应估计方法。该方法在点对应中显式融合测量不确定性与先验知识，并输出单应参数的后验分布，从而将不确定性传播到后续任务。<br>
◆ 提出面向噪声点对应的贝叶斯单应估计框架，可同时给出参数后验分布与不确定性量化。<br>
◆ 在齐次坐标下推导出单应后验均值的闭式解，显著提高计算效率。<br>
◆ 结合迭代贝叶斯策略处理模型非线性，扩展闭式结果的适用性。<br>
◆ 合成实验表明其在不同噪声条件下精度优于DLT，图像拼接实验验证了真实图像适用性并能额外提供不确定性信息。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14936">Comparing Trajectories from Positions Alone: Curvature-Based Time Alignment and Drift Error Metric</a><p>本文针对机器人领域参考轨迹难以获取、ATE/RPE依赖未明假设与参数而可能导致误导比较的问题，提出一套标准化、可靠的轨迹评估协议。<br>
◆ 提出基于曲率信号的新型时间对齐方法，仅凭位置信息即可比较轨迹。<br>
◆ 提出按行驶距离归一化的漂移误差度量，提升不同长度轨迹间的可比性。<br>
◆ 显式处理时间同步、采样对齐与外参标定，并通过敏感性分析量化其影响。<br>
该协议提升了状态估计、定位与SLAM中轨迹评估的严谨性、可复现性和标准化程度。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14861">Semantic Fibers and Cross-Gram Interference: A Calculus of Safety Drift in Overcomplete Representations</a><p>论文针对模型英文拒绝但忠实翻译下遵从的跨语言安全失败，提出用审计等价关系而非仅输出行为来刻画安全漂移。<br>
◆ 在给定商、表示、度量、特征字典、评分头、阈值和对比模型下，将安全漂移精确刻画为纤维内对比的交叉Gram泛函，其最坏值为支撑函数，间隔不变性由零化子条件给出。<br>
◆ 引入受杠杆对偶χ²=1/ℓ-1支配的内在校准暴露度量，把观察漂移分成可重校准的读取器故障、病态不可靠的精确校正和读取器无法消除的表示层碰撞三类。<br>
◆ 该分类表明相同观察暴露可能对应根本不同的修复判决，从而改变安全干预选择。<br>
◆ 框架可扩展到锥值安全头，并用非绑定换序恒等式诊断线性控制接口，其校准残差可预测未见状态与目标上的三控制组合误差。<br>
◆ 实验上该残差的中位Spearman相关达0.964，显著优于静态交叉Gram基线的0.269，验证其诊断与预测价值。</p></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.31646">Measurement-Error-Aware Causal Distributed-Lag Quantile Modeling of Indoor Air Pollution and Short-Term Lung-Function Deterioration</a><p>◆提出CAUSALQUANT-ASTHMA，一个面向室内空气污染与短期肺功能下降的测量误差感知因果分位数分布滞后框架。<br>
◆用稀疏参考测量训练非线性校准模型，降低低成本传感器暴露测量误差，留出暴露RMSE下降33.7%。<br>
◆用稳定化序列广义倾向权重处理时变混杂，估计暴露分配的因果对比。<br>
◆构建易感性调制、平滑且不交叉的分位数分布滞后模型，估计滞后特异与持续暴露对比。<br>
◆在五套半合成面板、150患者、每实现12600患者日上验证，剂量反应IAE为0.304±0.094，较最强基线改善24.2%，并获最低pinball损失1.065、零分位数交叉和78.1%覆盖。<br>
◆通过传感器噪声、缺失个人测量和隐藏混杂压力测试，确立方法可行性与可复现性，但强调需前瞻性外部验证，不能直接作临床部署依据。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12557">DRS-VPT: Directly Relocalizing in a Scan with Vision Point Transformers</a><p>DRS-VPT是一种面向基础图像到扫描配准的前馈Transformer架构。<br>
◆ 它统一预测扫描位姿、扫描点图及每台相机位姿和点图，并将它们统一表示在第一相机坐标系中。<br>
◆ 它引入粗到细的逐点与逐像素特征金字塔，实现扫描到首张图像的直接重投影对齐。<br>
◆ 该统一公式连接自动驾驶相机-LiDAR标定与室内相机到地图重定位等下游任务。<br>
实验表明，单一DRS-VPT在自动驾驶图像-LiDAR配准上达到最优，在室内重定位中无需训练地图特定权重也具竞争力，并具有强零样本迁移能力。<br>
定性结果还显示模型学到背面点遮挡等复杂扫描到图像投影特性。</p></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.10082">Automatic Reproducible Camera Intrinsic Calibration</a><p>本文提出全自动相机内参标定流程，可从采集数据中自动决定高质量图像与径向畸变阶数。核心贡献是无需人工筛选图像或指定畸变阶数，并通过迭代剔除与留出验证提升标定可靠性。<br>
◆ 采用迭代剔除机制，在当前候选图像集估计参数，并移除平均残差超过中位数若干倍的视图，且在每个候选畸变阶数下独立运行，使保留图像集与该阶数残差尺度一致。<br>
◆ 通过留出图像选择畸变阶数，固定内参与畸变、仅重估标定板位姿，确保新增畸变系数得到独立观测支持。<br>
◆ 集成上述步骤为交互式标定工具，支持全流程数据检查和参数估计。<br>
实验在自有相机数据与五个公开真实数据集上表明，图像筛选使留出重投影误差降低25%，阶数选择再降低5%，在四种配置中取得最低留出均值，且无需人工选图，并计划公开代码和数据。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.04348">Object Concepts Emerge from Motion</a><p>该论文提出一种受生物启发的自监督框架，从原始视频中的运动信息学习单张图像的物体中心表征，无需人工标注或相机标定。核心思路是用光流与聚类生成伪实例掩码，并通过像素级成对度量学习训练单图编码器，使静态图像也能保留实例身份与一致性。作者构建了七千多小时视频产生的四点二一亿帧带伪标签数据，并提出运动验证自训练方法，结合模型提议与运动证据扩展监督规模。最终将学习到的表征蒸馏至多种Swin骨干网络，在深度估计、三维检测、占用预测及规划任务上取得优于或媲美强基线的结果。<br>
◆ 首次利用运动边界作为物体级分组信号，将视频中的光流转化为监督静态图像编码器的伪实例掩码。<br>
◆ 提出运动验证自训练，融合模型输出与运动线索生成更可靠的大规模伪标签，覆盖四亿余帧。<br>
◆ 无需语义标注与相机参数，仅靠运动即可学习几何与实例敏感表征，开辟了视觉预训练的互补新路线。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.04200">Principia: Relational Physics Tests for Video Models</a><p>本文针对视频模型物理推理评估的难题,提出了一种基于相对关系而非绝对运动的新评估范式。核心思想是同一场景中两个遵循相同物理定律的物体,其运动关系应当具有可预测的标定无关性。<br>
◆ 创新点一:提出Principia基准,涵盖重力、弹性恢复、摩擦、转动惯量、抛体运动、动量、摆动和弹簧振子等八种牛顿物理现象,跨越平移、旋转、碰撞和振荡四类动力学,采用受控协议录制的真实场景。<br>
◆ 创新点二:设计了一种标定无关的一致性评分方法,直接在图像空间中量化物理违反程度,规避了帧率、物体尺度和相机标定等模糊因素的影响。<br>
◆ 创新点三:对六个当前最先进的视频生成器进行大规模评测,结果显示所有模型在Principia上得分均不超过0.42,而在VBench上却普遍达到0.8左右,暴露了现有模型物理推理能力的严重不足。<br>
◆ 创新点四:评估了视觉语言模型检测关系性物理违反的能力,最佳模型准确率仅为67%,多数模型表现接近随机水平,表明当前多模态模型对物理一致性的判别能力同样有限。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02705">A Top-Down Framework for Metric-Scale Athlete Localization from Single Broadcast Frames</a><p>本文针对超高清广播画面中运动员的尺度极端变化问题，提出了一种自顶向下的米制尺度定位框架，实现了从单帧图像恢复运动员世界坐标的精准定位。核心思路是将复杂的定位问题拆解为尺度归一化、关键点估计和几何反投影三个可控步骤，从而逐一攻克难点。<br>
◆ 提出边界感知自适应分块（Boundary-Aware Adaptive Tiling）方法，通过粗检测迭代扩展分块边界，保证目标完整包含，有效缓解极端尺度差异下的召回率下降。<br>
◆ 将RTMPose-X改造为骨盆与地面投影点的双关键点估计器，并重新设计门控注意力单元以适配这两个几何耦合点的联合预测。<br>
◆ 利用相机标定参数，通过确定性光线投射将二维地面投影反演为三维世界坐标，简洁地消除了透视畸变带来的残余误差。<br>
在公开测试集上，该方法取得LocSim 97.44和mAP 0.9128的成绩，较基线提升超过21%，为高分辨率体育分析提供了鲁棒解决方案。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.00745">Feed-Forward Multi-view Multi-person Reconstruction with Contrastive Human-Aware 3D Representation</a><p>本文针对非受限环境下多视图多人体重建的难题,提出了一种基于对比学习的自顶向下新范式,实现了鲁棒且高效的人体重建。<br>
◆ 提出统一的实例中心化人体感知三维空间,将多视图观测提升并融合到该共享空间中,通过跨模态对比学习同时完成相机标定、跨视图关联与人体重建,避免了传统自底向上方法对精确标定和显式匹配的依赖。<br>
◆ 设计空间对比学习策略,在三维空间中实现跨视图、跨模态的实例级特征对齐与分离,使对应关系推理、语义聚合和实例判别均可原生在三维空间内完成,显著提升了严重遮挡下的跨视图一致性与鲁棒性。<br>
◆ 以前馈方式从实例级三维人体token中回归SMPL参数,实现结构化人体模型的快速恢复,无需复杂的后处理优化流程。<br>
大量实验表明,该方法在具有挑战性的真实场景中能够实现准确、鲁棒且高效的多视图多人体重建。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39627">Introduction to Computer Vision</a><details><summary>摘要</summary>这本书以代码优先方式介绍计算机视觉，覆盖经典二维图像处理、经典三维视觉与深度学习三大部分，组织为44个短章。<br>
◆ 从第一性原理逐步构建主题，涵盖图像算术、形态学、卷积、金字塔、频域滤波、特征检测、光流、立体视觉、投影几何、相机标定和运动恢复结构。<br>
◆ 完整串联现代深度学习脉络，从单个神经元到卷积网络、反向传播、经典架构、迁移学习、目标检测、语义与实例分割，并延伸至混合精度与并行训练等工程实践。<br>
◆ 所有技术均用Python和NumPy或PyTorch直接实现，并与OpenCV或PyTorch库函数数值对照，使数学原理与真实及合成数据上的具体行为可见。<br>
◆ 材料借助AI从免费在线课程笔记提炼，将大量工作代码压缩为简明数学阐述，同时保留可验证、可复现的结果。<br>
它可作为学生和从业者理解计算机视觉算法及其Python实现的自包含参考。</details></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.34302">CAT-Free: Multi-View Pedestrian Localization without Calibration, Annotations, or Target-Scene Training via Adaptive Geometric Filtering</a><details><summary>摘要</summary>CAT-Free提出仅用同步RGB视频即可完成多视角行人定位，无需相机标定、位置标注或目标场景训练。<br>
◆ 它从视频自动估计相机配置，并融合多相机观测估计行人位置。<br>
◆ 针对自动估计误差，引入两个自适应几何滤波器，阈值由输入序列自动确定，剔除不可靠定位。<br>
◆ 在WildTrack、MultiviewX和GMVD上分别取得82.5、84.5、65.7 MODA，且能跨场景无重调迁移。<br>
◆ 定位不确定性可有效预测MODA，相关系数r=-0.98，提供无需标签的可靠性估计。</details></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36779">DRHeC: Differentiable Rendering for Hand-Eye Calibration with RGB-Based Gradients</a><details><summary>摘要</summary>本文提出DRHeC，一种基于RGB的可微渲染手眼标定框架，用于解决传统标记法依赖标记精度、无标记学习法依赖网络特征，以及现有可微渲染使用二值掩码导致细节丢失、优化不稳定和易陷局部极小的问题。<br>
◆ 提出RGB可微渲染框架，融合颜色与掩码几何特征，提供更丰富的几何和外观线索，提升标定精度与优化稳定性。<br>
◆ 提出掩码引导的图像到图像翻译方法，在翻译过程中显式保持颜色与几何一致性。<br>
通过仿真和真实实验验证，该方法具有较强精度与鲁棒性，并明显优于现有可微渲染方法。<br>
在UR5e真实实验中，抓取成功率达88.9%，插入成功率达57.4%，分别比EasyHeC高46.3和48.1个百分点。</details></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29214">From WPT to Encrypted Telemetry: A Battery-Free Backscattering-based Polarimetric Wireless Sensor</a><details><summary>摘要</summary>本文提出一种由辐射式无线携能供电的室内无电池无线传感节点，面向安全、节能的主动感知。该节点集成温湿度、气压和VOC测量，并由低功耗MCU完成校准、VOC指数计算、载荷格式化和AES-128加密。实验表明，多传感器读出与加密传输可靠，且完整感知-计算-加密-传输周期能耗极低。<br>
◆将无电池传感从简单采集回传推进到具备节点计算与AES-128加密保护的安全遥测。<br>
◆在同一低功耗平台上融合多参数环境感知、VOC指数推导、数据格式化与加密传输。<br>
◆提出1-bit控制的反向散射整流天线，同时完成辐射WPT能量收集并产生正交极化反向散射信号，实现稳健极化通信。</details></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.31754">Calibration-Free Surface Normals Estimation in Vision-Based Tactile Sensing using Universal Photometric Stereo</a><details><summary>摘要</summary>本文提出一种免标定的视触觉接触表面法向估计方法，利用通用光度立体神经网络直接从触觉图像推断法向。作者在三种不同光学系统传感器上验证了跨传感器适用性，并在金属球、自然纹理物体及Dome形Digit 360实验中取得平均角误差6.56°、10.66°和10.18°的结果。这表明在充分照明下，仅用合成数据训练的模型也能稳健估计真实接触面法向。<br>
◆ 提出免标定的通用光度立体框架，直接估计接触面法向，免除物理探针标定。<br>
◆ 证明通用方法可跨不同光学系统传感器迁移，并匹配标定基线的精度。<br>
◆ 为不同视触觉传感器建立统一接触面表示，推动可迁移触觉感知。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.27006">Laser-Tracker-Assisted Camera-to-Robot Calibration for Mobile Robots</a><details><summary>摘要</summary>本文提出一种激光跟踪仪辅助的移动机器人相机手眼标定方法，将激光跟踪仪的三维计量与相机的二维观测相结合。该方法在作者此前面向地面观测移动机器人的标定工作基础上，给出了在跟踪仪定位的移动机器人坐标系中估计相机位姿的广义公式。<br>
◆ 将激光跟踪仪三维计量与相机二维观测融合，用于移动机器人上的相机外参标定。<br>
◆ 通过串联多个标定目标，放松了先前方法对机器人和相机配置的假设与限制。<br>
◆ 提出更通用的相机到机器人标定框架，可支持多种配备相机的移动机器人系统。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25625">From Instrument-Mounted Demonstrations to In-Vivo Execution: Learning Bimanual Laparoscopic Appendectomy Without Robot-Collected Demonstrations</a><details><summary>摘要</summary>本文提出从手持腹腔镜器械演示到活体执行的端到端流程，将术中器械运动捕获并用于训练手术机器人策略，在活兔上验证。<br>
◆ 设计仅装在标准腹腔镜器械杆上的状态记录器，融合惯性、飞行时间与霍尔传感器，无外部相机或追踪器即可恢复器械位姿和钳口状态。<br>
◆ 构建传感器延迟测量与对齐数据管道，以机器人真值校准各通道并生成观察-动作对。<br>
◆ 使用微调DINOv3骨干的扩散策略，并通过由离体兔阑尾深度图重建的物理模拟器闭环选择设计。<br>
◆ 在849条四只活兔演示上重训练，部署于另四只活兔并带电外科，医生选择手术阶段，四只中三只完成阑尾切除。<br>
◆ 证明机器人无需采集演示，仅作校准时序参考和执行器，医生自身器械演示足以训练、选择并部署双臂活体手术策略，且公开两个演示数据集。</details></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23418">HEARTH: An Object-Centric RGB-Thermal-3D Dataset for Temperature-Aware Robot Manipulation</a><details><summary>摘要</summary>HEARTH 是一个以物体为中心、同时包含 RGB、热成像与 3D 几何并带真实温度测量的机器人操作数据集，覆盖 18 类日常物品的 90 个物体和 145 个状态。<br>
◆ 构建了将表观表面温度经相机标定和位姿迁移映射到重建网格的采集流程，并提供原始温度、相机参数、RGB 纹理网格与热纹理。<br>
◆ 基于这些资产构建三个 LIBERO 衍生任务并采集 1,200 条演示，用于微调预训练 VLA 模型 π0.5。<br>
◆ 通过消融证明热观测对温度相关物体选择任务有效，成功率从仅 RGB 基线的 35.0% 提升到 75.0%。<br>
这些贡献表明 HEARTH 能支持温度感知的机器人操作学习，并可用于训练策略遵循温度相关指令。</details></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.07516">P$^2$Calib: Utilizing Pattern Priors for LiDAR-Camera Extrinsic Calibration</a><details><summary>摘要</summary>本文提出P2Calib，一种利用标定板CAD模型提供的模式先验来提升激光雷达与相机外参标定精度的方法。针对传统四孔标定流程中激光雷达侧孔中心提取受稀疏角覆盖与混合像素影响的问题，该方法将已知孔半径作为拟合约束，有效防止中心估计在数据稀疏时发生退化。进一步地，P2Calib将四个孔的刚性矩形布局作为全局一致性约束，用于修正各孔之间的残余误差。上述两种先验被集成到一个包含完整标定流程的交互式工具中。在模拟与真实数据集上的实验表明，相比基线，联合配准残差分别降低90%和82%，留出重投影误差分别降低96%和77%。代码与数据已公开。<br>
◆创新点一：将已知孔半径作为拟合约束，缓解稀疏角覆盖导致的孔中心估计退化。<br>
◆创新点二：利用四孔刚性矩形布局作为全局一致约束，消除跨孔残余误差，提升整体标定精度。</details></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.22619">GaitVista: Reliability-Aware AI Measurement toward Accessible Longitudinal Gait Assessment</a><details><summary>摘要</summary>GaitVista提出一种面向可及纵向步态评估的可靠性感知测量层，核心是避免传感失效被误判为患者变化。<br>
◆ 它用轻量门控按关节和帧分配视觉贡献，综合相机覆盖、局部视觉质量、跨模态不一致和根运动连续性来估计可靠性。<br>
◆ 它将关节-帧可靠性显式暴露供检查，使多模态融合不再条件盲，并提升可解释性。<br>
◆ 在七种干净与退化传感条件下，它降低全身和下半身平均误差27.7%和27.8%，取得融合方法中最差条件最低误差，并将与关节-帧oracle差距从2.76至5.33厘米降至1.11厘米。<br>
在MoVi上，它是唯一可部署且同时优于两个单模态流的融合方法，标记支持误差较最强学习融合基线降低6.4%，并在TotalCapture上使双膝屈曲波形精度提升18.9%。<br>
惯性数据中位置和时间变化的磁干扰支持其可靠性前提，但研究仅限健康受控参与者且保留个体IMU校准，因此是迈向可及步态评估的进展，而非已验证临床应用。</details></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.13812">GeomVLA: Unifying Scene, Motion, and Action in 3D</a><details><summary>摘要</summary>GeomVLA提出统一场景、运动与动作的VLA模型，在机器人中心3D坐标系中融合感知、潜在场景运动预测与动作生成。<br>
◆ 将预训练VLM特征借助深度和相机标定提升为空间接地的3D场景token，同时保留VLM语义表征。<br>
◆ 提出3D Scene Trajectory Denoiser，以任务为条件学习场景点未来3D运动的潜在表示。<br>
◆ 不直接开环执行预测轨迹，而是提取中间运动token，通过几何感知注意力条件化3D flow-based动作去噪器。<br>
实验上在CALVIN达SOTA，LIBERO和RoboTwin2.0有竞争力，真实操作无机器人动作预训练也超越强基线。<br>
消融表明仅未来运动推理不够，主要增益来自场景表示、运动预测与动作在感知到动作全流程中保持几何一致。</details></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15227">Closed-form Bayesian homography estimation from noisy point correspondences</a><details><summary>摘要</summary>本文针对传统单应估计多只给点估计、不直接量化噪声不确定性的问题，提出一种快速的贝叶斯单应估计方法。该方法在点对应中显式融合测量不确定性与先验知识，并输出单应参数的后验分布，从而将不确定性传播到后续任务。<br>
◆ 提出面向噪声点对应的贝叶斯单应估计框架，可同时给出参数后验分布与不确定性量化。<br>
◆ 在齐次坐标下推导出单应后验均值的闭式解，显著提高计算效率。<br>
◆ 结合迭代贝叶斯策略处理模型非线性，扩展闭式结果的适用性。<br>
◆ 合成实验表明其在不同噪声条件下精度优于DLT，图像拼接实验验证了真实图像适用性并能额外提供不确定性信息。</details></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14936">Comparing Trajectories from Positions Alone: Curvature-Based Time Alignment and Drift Error Metric</a><details><summary>摘要</summary>本文针对机器人领域参考轨迹难以获取、ATE/RPE依赖未明假设与参数而可能导致误导比较的问题，提出一套标准化、可靠的轨迹评估协议。<br>
◆ 提出基于曲率信号的新型时间对齐方法，仅凭位置信息即可比较轨迹。<br>
◆ 提出按行驶距离归一化的漂移误差度量，提升不同长度轨迹间的可比性。<br>
◆ 显式处理时间同步、采样对齐与外参标定，并通过敏感性分析量化其影响。<br>
该协议提升了状态估计、定位与SLAM中轨迹评估的严谨性、可复现性和标准化程度。</details></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14861">Semantic Fibers and Cross-Gram Interference: A Calculus of Safety Drift in Overcomplete Representations</a><details><summary>摘要</summary>论文针对模型英文拒绝但忠实翻译下遵从的跨语言安全失败，提出用审计等价关系而非仅输出行为来刻画安全漂移。<br>
◆ 在给定商、表示、度量、特征字典、评分头、阈值和对比模型下，将安全漂移精确刻画为纤维内对比的交叉Gram泛函，其最坏值为支撑函数，间隔不变性由零化子条件给出。<br>
◆ 引入受杠杆对偶χ²=1/ℓ-1支配的内在校准暴露度量，把观察漂移分成可重校准的读取器故障、病态不可靠的精确校正和读取器无法消除的表示层碰撞三类。<br>
◆ 该分类表明相同观察暴露可能对应根本不同的修复判决，从而改变安全干预选择。<br>
◆ 框架可扩展到锥值安全头，并用非绑定换序恒等式诊断线性控制接口，其校准残差可预测未见状态与目标上的三控制组合误差。<br>
◆ 实验上该残差的中位Spearman相关达0.964，显著优于静态交叉Gram基线的0.269，验证其诊断与预测价值。</details></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.31646">Measurement-Error-Aware Causal Distributed-Lag Quantile Modeling of Indoor Air Pollution and Short-Term Lung-Function Deterioration</a><details><summary>摘要</summary>◆提出CAUSALQUANT-ASTHMA，一个面向室内空气污染与短期肺功能下降的测量误差感知因果分位数分布滞后框架。<br>
◆用稀疏参考测量训练非线性校准模型，降低低成本传感器暴露测量误差，留出暴露RMSE下降33.7%。<br>
◆用稳定化序列广义倾向权重处理时变混杂，估计暴露分配的因果对比。<br>
◆构建易感性调制、平滑且不交叉的分位数分布滞后模型，估计滞后特异与持续暴露对比。<br>
◆在五套半合成面板、150患者、每实现12600患者日上验证，剂量反应IAE为0.304±0.094，较最强基线改善24.2%，并获最低pinball损失1.065、零分位数交叉和78.1%覆盖。<br>
◆通过传感器噪声、缺失个人测量和隐藏混杂压力测试，确立方法可行性与可复现性，但强调需前瞻性外部验证，不能直接作临床部署依据。</details></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12557">DRS-VPT: Directly Relocalizing in a Scan with Vision Point Transformers</a><details><summary>摘要</summary>DRS-VPT是一种面向基础图像到扫描配准的前馈Transformer架构。<br>
◆ 它统一预测扫描位姿、扫描点图及每台相机位姿和点图，并将它们统一表示在第一相机坐标系中。<br>
◆ 它引入粗到细的逐点与逐像素特征金字塔，实现扫描到首张图像的直接重投影对齐。<br>
◆ 该统一公式连接自动驾驶相机-LiDAR标定与室内相机到地图重定位等下游任务。<br>
实验表明，单一DRS-VPT在自动驾驶图像-LiDAR配准上达到最优，在室内重定位中无需训练地图特定权重也具竞争力，并具有强零样本迁移能力。<br>
定性结果还显示模型学到背面点遮挡等复杂扫描到图像投影特性。</details></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.10082">Automatic Reproducible Camera Intrinsic Calibration</a><details><summary>摘要</summary>本文提出全自动相机内参标定流程，可从采集数据中自动决定高质量图像与径向畸变阶数。核心贡献是无需人工筛选图像或指定畸变阶数，并通过迭代剔除与留出验证提升标定可靠性。<br>
◆ 采用迭代剔除机制，在当前候选图像集估计参数，并移除平均残差超过中位数若干倍的视图，且在每个候选畸变阶数下独立运行，使保留图像集与该阶数残差尺度一致。<br>
◆ 通过留出图像选择畸变阶数，固定内参与畸变、仅重估标定板位姿，确保新增畸变系数得到独立观测支持。<br>
◆ 集成上述步骤为交互式标定工具，支持全流程数据检查和参数估计。<br>
实验在自有相机数据与五个公开真实数据集上表明，图像筛选使留出重投影误差降低25%，阶数选择再降低5%，在四种配置中取得最低留出均值，且无需人工选图，并计划公开代码和数据。</details></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.04348">Object Concepts Emerge from Motion</a><details><summary>摘要</summary>该论文提出一种受生物启发的自监督框架，从原始视频中的运动信息学习单张图像的物体中心表征，无需人工标注或相机标定。核心思路是用光流与聚类生成伪实例掩码，并通过像素级成对度量学习训练单图编码器，使静态图像也能保留实例身份与一致性。作者构建了七千多小时视频产生的四点二一亿帧带伪标签数据，并提出运动验证自训练方法，结合模型提议与运动证据扩展监督规模。最终将学习到的表征蒸馏至多种Swin骨干网络，在深度估计、三维检测、占用预测及规划任务上取得优于或媲美强基线的结果。<br>
◆ 首次利用运动边界作为物体级分组信号，将视频中的光流转化为监督静态图像编码器的伪实例掩码。<br>
◆ 提出运动验证自训练，融合模型输出与运动线索生成更可靠的大规模伪标签，覆盖四亿余帧。<br>
◆ 无需语义标注与相机参数，仅靠运动即可学习几何与实例敏感表征，开辟了视觉预训练的互补新路线。</details></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.04200">Principia: Relational Physics Tests for Video Models</a><details><summary>摘要</summary>本文针对视频模型物理推理评估的难题,提出了一种基于相对关系而非绝对运动的新评估范式。核心思想是同一场景中两个遵循相同物理定律的物体,其运动关系应当具有可预测的标定无关性。<br>
◆ 创新点一:提出Principia基准,涵盖重力、弹性恢复、摩擦、转动惯量、抛体运动、动量、摆动和弹簧振子等八种牛顿物理现象,跨越平移、旋转、碰撞和振荡四类动力学,采用受控协议录制的真实场景。<br>
◆ 创新点二:设计了一种标定无关的一致性评分方法,直接在图像空间中量化物理违反程度,规避了帧率、物体尺度和相机标定等模糊因素的影响。<br>
◆ 创新点三:对六个当前最先进的视频生成器进行大规模评测,结果显示所有模型在Principia上得分均不超过0.42,而在VBench上却普遍达到0.8左右,暴露了现有模型物理推理能力的严重不足。<br>
◆ 创新点四:评估了视觉语言模型检测关系性物理违反的能力,最佳模型准确率仅为67%,多数模型表现接近随机水平,表明当前多模态模型对物理一致性的判别能力同样有限。</details></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02705">A Top-Down Framework for Metric-Scale Athlete Localization from Single Broadcast Frames</a><details><summary>摘要</summary>本文针对超高清广播画面中运动员的尺度极端变化问题，提出了一种自顶向下的米制尺度定位框架，实现了从单帧图像恢复运动员世界坐标的精准定位。核心思路是将复杂的定位问题拆解为尺度归一化、关键点估计和几何反投影三个可控步骤，从而逐一攻克难点。<br>
◆ 提出边界感知自适应分块（Boundary-Aware Adaptive Tiling）方法，通过粗检测迭代扩展分块边界，保证目标完整包含，有效缓解极端尺度差异下的召回率下降。<br>
◆ 将RTMPose-X改造为骨盆与地面投影点的双关键点估计器，并重新设计门控注意力单元以适配这两个几何耦合点的联合预测。<br>
◆ 利用相机标定参数，通过确定性光线投射将二维地面投影反演为三维世界坐标，简洁地消除了透视畸变带来的残余误差。<br>
在公开测试集上，该方法取得LocSim 97.44和mAP 0.9128的成绩，较基线提升超过21%，为高分辨率体育分析提供了鲁棒解决方案。</details></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.00745">Feed-Forward Multi-view Multi-person Reconstruction with Contrastive Human-Aware 3D Representation</a><details><summary>摘要</summary>本文针对非受限环境下多视图多人体重建的难题,提出了一种基于对比学习的自顶向下新范式,实现了鲁棒且高效的人体重建。<br>
◆ 提出统一的实例中心化人体感知三维空间,将多视图观测提升并融合到该共享空间中,通过跨模态对比学习同时完成相机标定、跨视图关联与人体重建,避免了传统自底向上方法对精确标定和显式匹配的依赖。<br>
◆ 设计空间对比学习策略,在三维空间中实现跨视图、跨模态的实例级特征对齐与分离,使对应关系推理、语义聚合和实例判别均可原生在三维空间内完成,显著提升了严重遮挡下的跨视图一致性与鲁棒性。<br>
◆ 以前馈方式从实例级三维人体token中回归SMPL参数,实现结构化人体模型的快速恢复,无需复杂的后处理优化流程。<br>
大量实验表明,该方法在具有挑战性的真实场景中能够实现准确、鲁棒且高效的多视图多人体重建。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-08">2026-08 · 18 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 18 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2609.05498">Observability Analysis of Joint Steering and Extrinsic Calibration</a><p>本文针对平面自行车模型车辆，在同时估计车辆位姿、平面激光雷达外参和转向角偏差时，系统研究了系统的局部弱可观性。通过基于李导数的非线性可观性分析，分别考察了静止、直线、定曲率圆弧以及直线加圆弧组合运动。研究发现，静止和单一运动基元均存在不可观方向，而直线与圆弧组合运动可消除这些退化特性，使七状态系统达到完全局部弱可观。该工作为选取能充分激励转向与传感器外参的标定轨迹提供了理论依据。<br>
◆首次在统一框架下分析了转向角偏差与激光雷达外参联合标定的可观性耦合关系。<br>
◆明确了不同运动基元下位姿、外参平移与偏航角、转向偏差之间的不可观方向及耦合结构。<br>
◆证明了直线与圆弧组合运动能实现七状态系统的完全局部弱可观，并给出了理论判据。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28778">Adversarial Calibration Attack on Autonomous Vehicles</a><p>本文针对自动驾驶车辆相机-激光雷达在线标定过程，提出了一种新型物理攻击方法——对抗标定攻击（ACA）。传统AV攻击多假设标定准确，而本文创新性地揭示了在线标定模块作为新攻击面的安全风险，指出被污染的标定更新会在后续融合操作中持续传播，影响感知到规划控制的整个系统。<br>
◆首次将在线传感器标定识别为自动驾驶的关键攻击面，揭示被篡改的标定结果可在融合模块中长期持续造成系统性错误。<br>
◆提出ACA攻击，仅需单张对抗海报即可同时欺骗标定异常检测器以触发标定流程，并诱导标定估计器输出错误的变换矩阵。<br>
◆设计统一的联合优化框架，同时优化海报的几何形状与纹理，以满足欺骗检测器和误导估计器双重目标。<br>
◆在KITTI、nuScenes数据集上实现最高33.9度的旋转标定误差，CARLA仿真中导致车辆碰撞，并在真实Husky机器人上通过物理实验验证了攻击的有效性，充分证明在线标定是实际可利用且危及安全的关键攻击面。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.27860">From Perspective to Fisheye Depth Estimation and Open-Vocabulary Segmentation</a> · <a href="https://github.com/Suchisrit/DEX">代码</a><p>本文针对视觉基础模型在鱼眼图像上因径向畸变导致的性能下降问题，提出了一种将透视图像训练模型泛化到鱼眼相机的方法。该方法的核心是一组可学习参数 DEX，通过建模鱼眼畸变系数及潜在空间中的分布偏移，并利用自监督对齐损失将鱼眼图像的潜在特征转化为接近透视图像的特征，从而恢复高保真估计。DEX 具有架构无关和任务无关的特性，作者在单目深度估计和开放词汇分割任务上同时验证了卷积网络和 Transformer 架构的效果，在室内外鱼眼数据集上均显著优于基线方法。<br>
◆ 提出可学习的 DEX 轻量模块，显式建模鱼眼畸变系数与潜在空间分布偏移，将鱼眼特征向透视特征空间对齐，无需重新训练基础模型。<br>
◆ 设计自监督对齐损失，无需鱼眼真值标签即可实现跨域特征匹配，具有良好的实用性与可扩展性。<br>
◆ 方法具备架构与任务无关性，可同时适配卷积与 Transformer 框架，并覆盖深度估计与开放词汇分割两类任务。<br>
◆ DEX 的激活值可被解码为畸变系数，天然支持相机标定功能，实现一物多用。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26724">GeoMAD: Geometry-Aware Multi-View Anomaly Detection via Deformable Fusion and Distributional Alignment</a><p>GeoMAD针对多视角异常检测中的几何对应与分布一致性问题，提出了一个统一的多视角多类别框架，在2D特征空间内实现了兼具几何感知与分布一致性的高效融合。<br>
现有方法要么依赖体素融合带来高计算成本和类别特定假设，要么采用轻量级patch融合但缺乏连续的跨视角对应。GeoMAD通过两个核心模块解决了这一矛盾。<br>
◆ 提出跨视角可变形融合模块(CDFM)，直接在2D特征图上学习内容自适应、视角对特定的采样偏移，并结合多尺度窗口金字塔与图像全局参考采样，实现无需相机标定、体素构建或3D监督的层次化跨视角几何对应。<br>
◆ 引入分布视角对齐损失(DVA)，通过自监督方式将每个视角的瓶颈分布对齐至逐实例的视角中心目标，在无需像素级对应的情况下强制全局一致性。<br>
◆ 将局部几何对应与全局分布一致性结合，在保持2D特征学习效率的同时，桥接了两类极端方法的优缺点。<br>
在Real-IAD和MANTA-Tiny上的实验表明，GeoMAD在统一多视角异常检测中取得了优异的检测与定位性能。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26548">Camera Calibration Using Inaccurate and Asynchronous Discrete GPS Trajectory from Drones</a><p>本文针对利用无人机GPS轨迹对静止相机进行外参标定的问题，重点解决了三项核心挑战：GPS高度存在未知偏差、GPS与相机时间未同步、轨迹离散且需插值估计速度。作者将该问题建模为参数估计问题，统一求解相机偏航、俯仰、横滚角偏差以及GPS高度偏差和时间偏移量，并提出基于迭代最小二乘的极大似然估计器，能够在时间不同步的离散GPS轨迹条件下实现高精度标定。<br>
◆ 提出统一的参数估计框架，将GPS高度偏差、时间偏移与相机姿态偏差联合求解，避免分步标定的误差累积。<br>
◆ 设计基于迭代最小二乘的极大似然算法，可在时间异步条件下直接从离散GPS轨迹恢复连续运动信息。<br>
◆ 推荐一种优化的无人机飞行轨迹，使残余标定误差仅为测量标准差的14%，满足高精度应用需求。<br>
◆ 通过仿真验证估计结果达到克拉美罗下界，归一化估计误差平方统计可接受，证明算法具有理论最优性。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25401">PIVOT: A Multi-Trajectory Dataset and Testbed for Pose, Intrinsics, and Novel Viewpoint Evaluation in Real-World 3D Reconstruction</a><p>针对NeRF和3D高斯溅射等新视角合成方法在真实机器人、无人机和自动驾驶场景中评估不足的问题，本文提出了PIVOT数据集、配套处理流程与评估框架。<br>
◆ 提出多轨迹采集范式：对每个真实场景采用多样化的相机轨迹拍摄，同时保留传感器测量位姿与COLMAP优化位姿，以及标定与优化的相机内参。<br>
◆ 设计三大基准测试系列：已见与未见轨迹的新视角泛化能力、测量位姿与优化位姿的敏感性、标定内参与优化内参的敏感性。<br>
◆ 引入有向位姿空间倒角距离（directed pose-space Chamfer distance），用于量化训练位姿对评估轨迹的覆盖程度。<br>
◆ 发布PIVOT v1数据集，包含5个使用DJI Mini 4 Pro采集的真实场景，并提供基于Nerfstudio的开源处理与评估工具链。<br>
实验结果表明，已见轨迹上的保留视图与未见轨迹之间存在持续的质量差距，且重建质量对位姿来源和相机内参的选择表现出显著敏感性。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.25135">Extending Ground-Constraint LiDAR-IMU Calibration to Tilted Surfaces in a Continuous-Time Framework</a> · <a href="https://github.com/vkorotkine/licalib_tilted_ground">代码</a><p>本文针对地面车辆LiDAR-IMU标定中存在的退化运动问题，提出了一种可在倾斜地面上工作的无目标标定方法。传统方法假设重力向量与地面法向量共线，仅适用于平坦环境，限制了其在坡地等非平面场景中的应用。作者在连续时间框架下设计了新的地面平面残差项，不再依赖该共线性假设，使得车辆在倾斜路面上做平面运动时仍能获得充分激励并完成可靠标定。论文在Husky地面车辆数据集、M2DGR数据集以及越野车辆数据集上进行了系统验证，结果表明该方法在平坦和倾斜场景下均能改善标定重复性，在倾斜场景中提升尤为显著。<br>
◆ 突破传统平面假设，将LiDAR-IMU无目标标定方法从平坦地面扩展到任意倾斜坡面，显著拓宽了适用场景。<br>
◆ 在连续时间框架下重新设计地面平面残差，避免了重力与地面法向量共线的强假设，从而缓解了地面车辆标定中的退化运动问题。<br>
◆ 通过多平台多场景数据集验证了方法的通用性与鲁棒性，并在倾斜场景下实现明显的重复性提升。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.24130">Syn2RealTrack: Bridging the Gap Between Synthetic and Real-World Datasets for Online Multi-View Multi-Target Tracking</a> · <a href="https://github.com/SKKUAutoLab/aic26_mc3dp">代码</a><p>该论文针对多相机3D感知系统中合成数据到真实数据的域迁移难题，提出将传统上被笼统对待的合成-真实差距分解为三个可独立处理的环节：相机标定误差、物体形状先验偏差、以及目标数量已知这一封闭世界假设，分别给出局部修复方案。<br>
◆ 镜头畸变仅凭图像在无标定信息条件下恢复，无需额外标定设备或流程<br>
◆ 跨视角检测融合采用可见性加权的部件级描述子，对被遮挡部件主动弃权而非强行猜测，提升身份关联鲁棒性<br>
◆ 人体高度通过标定参数以闭式解直接求解，摆脱对合成数据集身高先验的依赖<br>
◆ 封闭世界基数先验与因果滤波器配合，自动消除先验引入的虚检框，避免下游误跟踪<br>
整套系统在不重新训练特征提取器的前提下，通过重新分配几何与外观之间的信任权重完成域适配，在AI City Challenge 2026 Track 1上取得52.0118%的3D HOTA成绩，验证了分解式适配策略的有效性。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22965">Simplified Cross-Modal Calibration for Heterogeneous Event-RGB Stereo Systems</a> · <a href="https://github.com/nhessenthaler/simple-evrgb-cal">代码</a><p>针对事件相机与RGB相机的异构立体系统标定难题,本文提出一种简单、无需运动的跨模态标定框架,核心思路是将事件时空信号转化为ChArUco几何可解析的伪帧数据。<br>
◆ 设计时间调制的混合ChArUco靶标,在显示器上交替呈现原始与部分混合图案,既可靠触发事件又使RGB相机连续可观测,避免了空帧问题,并将同步需求降低为粗略的触发对齐。<br>
◆ 将事件离散化为与RGB粗对齐的帧,经轻量去噪后直接复用标准ChArUco内外参标定流程,无需传感器或靶标运动、无需精确时间同步,亦无需计算昂贵的event-to-image重建。<br>
◆ 在混合不透明度、显示亮度、外部光照、视角及手持采集等多样化条件下进行鲁棒性评估,相比运动基线方法E2Calib+Kalibr和非运动基线方法Plasberg等,平均重投影误差分别降低44%和6%。<br>
◆ 在机器人眼到手标定案例研究中进一步验证实际可用性,即使在部分遮挡场景下仍能输出高度一致的变换矩阵与稳定的下游几何测量,显著简化了异构相机的部署流程。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16785">Calibration-Free Vehicle Speed Estimation: A Monocular Keypoint-Template Approach</a><p>该论文提出了一种无需标定的单目车辆测速框架，能够从普通视频中可靠地估计车速，且不依赖道路特征、相机标定或参照物，显著降低了部署成本。<br>
◆ 基于36关键点车辆模板与逐帧更新的单应性矩阵，将像素位移投影到度量空间，实现无需标定的速度估计。<br>
◆ 提出了两种互补的测速策略：纯关键点跟踪方法与结合密集空间聚合的扭曲光流方法，后者精度更高。<br>
◆ 采用YOLO关键点检测模块，在多源数据集上训练，提升了对不同视角和车辆外观的鲁棒性。<br>
◆ 在VS13和BrnoCompSpeed等公开数据集上，扭曲光流方法MAE分别达到15.0%和9.7%，去除外缘异常后降至11.7%和7.6%。<br>
该工作突破了现有视觉测速方法对道路条件和标定的依赖，为行车记录仪和智能手机等便携设备支持的低成本交通执法与公众参与式监督提供了可行方案。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15336">SAGE-OR: Semi-supervised Adaptive Scene Graph Generation for Operating Rooms</a><p>现有手术场景图生成方法依赖密集多模态标注和专用硬件，导致数据成本高昂且现有基准局限于仿真环境。本文提出特征为中心的SAGE-OR框架，在4D-OR基准上以76% F1匹配全监督基线，加入手部增强后提升至86%，与需密集监督的SOTA方法仅差4个百分点。<br>
◆ 将传统&quot;先检测后推理&quot;范式解耦为&quot;表征-推理&quot;范式，利用冻结基础模型将定位信息隐式编码于预计算特征中，完全消除定位监督需求。<br>
◆ 采用基于通用分割提示的半监督策略，通过提示驱动实现无监督上下文增强，可灵活加入手部等未标注实体，仅以提示级修改即可适配新类别。<br>
◆ 部署1500万参数轻量图变换器进行关系推理，训练仅需1.4小时，推理约1ms每帧，峰值内存低于2GB，适合手术室边缘设备运行。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09392">CableDex: Cable Length Estimation on Industrial Reels Using a Handheld Device</a><p>CableDex是一种基于计算机视觉的电缆长度自动测量系统，仅需通过手机拍摄单张照片即可估算工业卷盘上的电缆长度，取代了传统耗时且不准确的手工测量方式。该系统整合了相机标定、实例分割、姿态估计和体积计算四个核心模块，能够适应五种不同卷盘类型和多种电缆规格。团队基于1000张人工标注图像训练了实例分割模型，在测试中达到99.5%的mAP50，且推理时间仅5.66毫秒。在75个卷盘上的工业数据验证后，系统实现了4.90%的平均绝对百分比误差，满足行业通常接受的10%误差容限要求。<br>
◆提出端到端的移动视觉测量流程，将相机标定、实例分割、姿态估计与体积计算无缝集成，实现从图像采集到长度估算的全自动化处理。<br>
◆构建高精度实时实例分割模型，在自建数据集上达到99.5%的mAP50，单图推理仅需5.66毫秒，兼顾精度与运行效率。<br>
◆实现跨卷盘类型和电缆规格的强泛化能力，在五种卷盘类型上测量误差仅4.90%，优于行业10%的容差标准。</p></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06599">Toward surface-based registration of a virtual preoperative cutting guide onto the mandible for reconstruction surgery</a><p>本论文提出一种基于表面配准的无标记增强现实方法,将术前虚拟切割导板注册到下颌骨上,以替代传统的3D打印实体导板,降低成本与制作时间,并避免术中灭菌失败的问题。该方法利用HoloLens 2飞行时间相机采集术中部分点云,通过牙齿加权全局配准和非对称点对面ICP精配准两阶段流程,完成CT下颌模型与术中深度数据的刚体对齐,并将导板变换到HoloLens世界坐标系中以实现动态跟踪显示。<br>
◆ 提出面向经口入路下颌重建的无标记AR切割导板注册方案,利用牙齿作为最具辨识度的可见表面特征,扩展了表面配准的适用场景。<br>
◆ 设计两阶段配准策略:牙齿加权截断最小二乘全局对齐结合非对称点对面ICP精配准,无需安装标记点或手动选点。<br>
◆ 建立了包含30个靶点配准误差测点的盲法幻影评估协议,系统评估全暴露、中等暴露和仅牙齿暴露三种条件下的精度。<br>
◆ 报告了不同暴露条件下中位TRE分别为4.05、6.10、7.10 mm,显示延迟0.805秒,为AR替代实体打印导板提供了可量化的可行性证据。</p></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.05066">Beyond Reprojection Error: Camera Calibration with 3D Targets</a><p>本文提出了一种基于场景光线预测的相机标定框架,突破了传统二维平面标定的局限,适用于三维重建任务。作者推导了重建误差和交点误差两种基于光线的新型度量,结合自助法统计评估不同标定对象和标定流程,用于内外参标定。<br>
主要创新点如下:<br>
◆ 提出基于场景光线预测的标定框架,可灵活集成先进相机模型,并采用广义畸变模型更准确地刻画真实相机的物理效应。<br>
◆ 引入重建误差和交点误差作为新的标定评价指标,证明传统重投影误差可能是三维精度的误导性指标,光线度量提供更全面的评估。<br>
◆ 设计了一种正二十面体标定靶配合环形特征检测器,合成数据上平均交点误差降低约40%,且自助法试验中标定结果更稳定。<br>
实验表明广义畸变模型在标定精度上优于传统模型,但实际数据应用需依赖极高的制造精度。</p></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.04673">Differential 6-DOF Pose Estimation with Provable First-Order Immunity to Camera Calibration Errors</a> · <a href="https://github.com/zyoungszu/pami2026">代码</a><p>本文提出一种差分6自由度位姿估计方法，直接由帧间图像位移与已知3D控制点恢复平台运动，避免了传统3D-2D方法对外参标定误差的敏感性。主要创新点包括：<br>
◆通过差分透视投影方程与深度不变性近似，在SE(3)流形上建模运动，无需逐帧独立求解绝对位姿，并支持单目与多相机系统；<br>
◆理论上证明平移外参误差可精确抵消，旋转外参误差仅引入受标定误差、运动幅度和观测几何共同约束的有界扰动，实现一阶标定误差免疫；<br>
◆推导通用可观测性条件、Cramér-Rao下界及无偏一致性估计器，并明确近似有效性的适用边界。<br>
大量合成与真实实验表明，该方法在精度、鲁棒性和效率上均显著优于代表性PnP与广义PnP方法，单目求解器仅需5个控制点即可在0.5像素噪声下达到10.09角秒旋转RMSE和3.70毫米平移RMSE，双目求解器运行时间仅0.27毫秒。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.02309">CalibBEV: LiDAR-Camera Calibration via BEV Alignment</a><p>这篇论文提出CalibBEV，一种基于鸟瞰图(BEV)对齐的激光雷达与相机外参标定新方法，核心思想是将两种异构传感器数据统一到共享的BEV三维空间表示中，从而实现精确且鲁棒的跨模态标定。<br>
◆ 创新点一：构建统一BEV空间表征，利用模态专用网络分别从图像和点云中提取BEV特征，为跨模态几何对齐提供共同表达基础。<br>
◆ 创新点二：提出两阶段对齐策略，先隐式回归粗标定矩阵，再显式将一种模态的BEV特征对齐到另一种，逐步精化标定结果。<br>
◆ 创新点三：借鉴CLIP对比学习思想设计损失函数，约束两模态BEV特征在统一语义空间中对齐，有效缓解跨模态语义鸿沟。<br>
在KITTI和nuScenes基准上的实验表明，该方法将相对旋转误差分别降低51%和68%，相对平移误差降低80%和91%，全面超越现有基于点-像素匹配的方法，达到当前最优标定精度。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.01826">Multi-View Unified Camera Fields: Geometry-Shaped Action-Facing Representations for RGB-Only Multi-Camera VLA Policies</a><p>本文提出Multi-View Unified Camera Fields (MVUCF)，一种仅在训练阶段生效的多视角视觉-语言-动作模型框架，旨在解决现有方法将多相机token简单拼接导致动作表征缺乏度量深度且跨视角不一致的问题。其核心思想是在不同相机之间构建共享的、面向动作的潜在场，将几何信息直接注入到动作模块所使用的隐藏状态中。<br>
◆构建跨视角共享的动作导向潜在场，形成几何一致的多视角统一表征。<br>
◆设计坐标查询的深度目标，使度量深度可从隐藏状态中恢复。<br>
◆提出预处理感知的对应目标，对齐不同相机下观测同一物理点的token。<br>
◆训练阶段注入几何，部署时移除深度、校准及辅助头，原始RGB图零额外推理开销。<br>
在GR00T-N1.6设置下，MVUCF在LIBERO上达到98.9%，LIBERO-Plus提升22.4分，并在覆盖触碰、移动放置与接触交互三类动作的六个RoboTwin任务上平均提升23.3分，真实人形机器人实验进一步验证了其RGB-only部署的实用价值。</p></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.07553">Self Supervised Learning from Automatically Generated Demonstrations for Visual Robotic Manipulation</a><p>本文提出了一种面向视觉机器人操作的自监督学习方法，核心思想是让机器人围绕目标位姿自动生成演示数据，并直接从腕部RGB图像中学习相对位姿修正，从而摆脱传统方法对人工示教和标定的依赖。<br>
在数据采集层面，系统利用ROS 2与Isaac Sim自动生成带有位姿标签的图像-位姿对，无需显式的相机-机器人外参标定，并分别为平面精修和三维粗接近阶段构建了独立数据集。<br>
控制策略上采用由粗到精的两阶段框架，先利用含高度变化训练的三维模型完成物体接近，再使用平面数据训练的模型进行最终对齐。<br>
在仿真实验中，平面精修阶段将最终位姿分散度从9.69毫米降低至5.38毫米；真实UR5e机器人上对三个物体的端到端抓取实验在两种无旋转工况下分别取得66.6%和63.3%的成功率。<br>
主要创新点包括：<br>
◆ 提出机器人自主生成演示数据的自监督流程，无需人工遥操作或示教即可获得标签化训练样本。<br>
◆ 利用系统级同步机制规避显式手眼外参标定，降低了实际部署的工程门槛。<br>
◆ 设计粗到精双网络架构，分别针对三维接近和平面精修任务训练专用模型。<br>
◆ 仅依靠单帧腕部RGB图像直接回归相对平移与旋转，简化感知链路。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2609.05498">Observability Analysis of Joint Steering and Extrinsic Calibration</a><details><summary>摘要</summary>本文针对平面自行车模型车辆，在同时估计车辆位姿、平面激光雷达外参和转向角偏差时，系统研究了系统的局部弱可观性。通过基于李导数的非线性可观性分析，分别考察了静止、直线、定曲率圆弧以及直线加圆弧组合运动。研究发现，静止和单一运动基元均存在不可观方向，而直线与圆弧组合运动可消除这些退化特性，使七状态系统达到完全局部弱可观。该工作为选取能充分激励转向与传感器外参的标定轨迹提供了理论依据。<br>
◆首次在统一框架下分析了转向角偏差与激光雷达外参联合标定的可观性耦合关系。<br>
◆明确了不同运动基元下位姿、外参平移与偏航角、转向偏差之间的不可观方向及耦合结构。<br>
◆证明了直线与圆弧组合运动能实现七状态系统的完全局部弱可观，并给出了理论判据。</details></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28778">Adversarial Calibration Attack on Autonomous Vehicles</a><details><summary>摘要</summary>本文针对自动驾驶车辆相机-激光雷达在线标定过程，提出了一种新型物理攻击方法——对抗标定攻击（ACA）。传统AV攻击多假设标定准确，而本文创新性地揭示了在线标定模块作为新攻击面的安全风险，指出被污染的标定更新会在后续融合操作中持续传播，影响感知到规划控制的整个系统。<br>
◆首次将在线传感器标定识别为自动驾驶的关键攻击面，揭示被篡改的标定结果可在融合模块中长期持续造成系统性错误。<br>
◆提出ACA攻击，仅需单张对抗海报即可同时欺骗标定异常检测器以触发标定流程，并诱导标定估计器输出错误的变换矩阵。<br>
◆设计统一的联合优化框架，同时优化海报的几何形状与纹理，以满足欺骗检测器和误导估计器双重目标。<br>
◆在KITTI、nuScenes数据集上实现最高33.9度的旋转标定误差，CARLA仿真中导致车辆碰撞，并在真实Husky机器人上通过物理实验验证了攻击的有效性，充分证明在线标定是实际可利用且危及安全的关键攻击面。</details></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.27860">From Perspective to Fisheye Depth Estimation and Open-Vocabulary Segmentation</a> · <a href="https://github.com/Suchisrit/DEX">代码</a><details><summary>摘要</summary>本文针对视觉基础模型在鱼眼图像上因径向畸变导致的性能下降问题，提出了一种将透视图像训练模型泛化到鱼眼相机的方法。该方法的核心是一组可学习参数 DEX，通过建模鱼眼畸变系数及潜在空间中的分布偏移，并利用自监督对齐损失将鱼眼图像的潜在特征转化为接近透视图像的特征，从而恢复高保真估计。DEX 具有架构无关和任务无关的特性，作者在单目深度估计和开放词汇分割任务上同时验证了卷积网络和 Transformer 架构的效果，在室内外鱼眼数据集上均显著优于基线方法。<br>
◆ 提出可学习的 DEX 轻量模块，显式建模鱼眼畸变系数与潜在空间分布偏移，将鱼眼特征向透视特征空间对齐，无需重新训练基础模型。<br>
◆ 设计自监督对齐损失，无需鱼眼真值标签即可实现跨域特征匹配，具有良好的实用性与可扩展性。<br>
◆ 方法具备架构与任务无关性，可同时适配卷积与 Transformer 框架，并覆盖深度估计与开放词汇分割两类任务。<br>
◆ DEX 的激活值可被解码为畸变系数，天然支持相机标定功能，实现一物多用。</details></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26724">GeoMAD: Geometry-Aware Multi-View Anomaly Detection via Deformable Fusion and Distributional Alignment</a><details><summary>摘要</summary>GeoMAD针对多视角异常检测中的几何对应与分布一致性问题，提出了一个统一的多视角多类别框架，在2D特征空间内实现了兼具几何感知与分布一致性的高效融合。<br>
现有方法要么依赖体素融合带来高计算成本和类别特定假设，要么采用轻量级patch融合但缺乏连续的跨视角对应。GeoMAD通过两个核心模块解决了这一矛盾。<br>
◆ 提出跨视角可变形融合模块(CDFM)，直接在2D特征图上学习内容自适应、视角对特定的采样偏移，并结合多尺度窗口金字塔与图像全局参考采样，实现无需相机标定、体素构建或3D监督的层次化跨视角几何对应。<br>
◆ 引入分布视角对齐损失(DVA)，通过自监督方式将每个视角的瓶颈分布对齐至逐实例的视角中心目标，在无需像素级对应的情况下强制全局一致性。<br>
◆ 将局部几何对应与全局分布一致性结合，在保持2D特征学习效率的同时，桥接了两类极端方法的优缺点。<br>
在Real-IAD和MANTA-Tiny上的实验表明，GeoMAD在统一多视角异常检测中取得了优异的检测与定位性能。</details></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26548">Camera Calibration Using Inaccurate and Asynchronous Discrete GPS Trajectory from Drones</a><details><summary>摘要</summary>本文针对利用无人机GPS轨迹对静止相机进行外参标定的问题，重点解决了三项核心挑战：GPS高度存在未知偏差、GPS与相机时间未同步、轨迹离散且需插值估计速度。作者将该问题建模为参数估计问题，统一求解相机偏航、俯仰、横滚角偏差以及GPS高度偏差和时间偏移量，并提出基于迭代最小二乘的极大似然估计器，能够在时间不同步的离散GPS轨迹条件下实现高精度标定。<br>
◆ 提出统一的参数估计框架，将GPS高度偏差、时间偏移与相机姿态偏差联合求解，避免分步标定的误差累积。<br>
◆ 设计基于迭代最小二乘的极大似然算法，可在时间异步条件下直接从离散GPS轨迹恢复连续运动信息。<br>
◆ 推荐一种优化的无人机飞行轨迹，使残余标定误差仅为测量标准差的14%，满足高精度应用需求。<br>
◆ 通过仿真验证估计结果达到克拉美罗下界，归一化估计误差平方统计可接受，证明算法具有理论最优性。</details></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25401">PIVOT: A Multi-Trajectory Dataset and Testbed for Pose, Intrinsics, and Novel Viewpoint Evaluation in Real-World 3D Reconstruction</a><details><summary>摘要</summary>针对NeRF和3D高斯溅射等新视角合成方法在真实机器人、无人机和自动驾驶场景中评估不足的问题，本文提出了PIVOT数据集、配套处理流程与评估框架。<br>
◆ 提出多轨迹采集范式：对每个真实场景采用多样化的相机轨迹拍摄，同时保留传感器测量位姿与COLMAP优化位姿，以及标定与优化的相机内参。<br>
◆ 设计三大基准测试系列：已见与未见轨迹的新视角泛化能力、测量位姿与优化位姿的敏感性、标定内参与优化内参的敏感性。<br>
◆ 引入有向位姿空间倒角距离（directed pose-space Chamfer distance），用于量化训练位姿对评估轨迹的覆盖程度。<br>
◆ 发布PIVOT v1数据集，包含5个使用DJI Mini 4 Pro采集的真实场景，并提供基于Nerfstudio的开源处理与评估工具链。<br>
实验结果表明，已见轨迹上的保留视图与未见轨迹之间存在持续的质量差距，且重建质量对位姿来源和相机内参的选择表现出显著敏感性。</details></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.25135">Extending Ground-Constraint LiDAR-IMU Calibration to Tilted Surfaces in a Continuous-Time Framework</a> · <a href="https://github.com/vkorotkine/licalib_tilted_ground">代码</a><details><summary>摘要</summary>本文针对地面车辆LiDAR-IMU标定中存在的退化运动问题，提出了一种可在倾斜地面上工作的无目标标定方法。传统方法假设重力向量与地面法向量共线，仅适用于平坦环境，限制了其在坡地等非平面场景中的应用。作者在连续时间框架下设计了新的地面平面残差项，不再依赖该共线性假设，使得车辆在倾斜路面上做平面运动时仍能获得充分激励并完成可靠标定。论文在Husky地面车辆数据集、M2DGR数据集以及越野车辆数据集上进行了系统验证，结果表明该方法在平坦和倾斜场景下均能改善标定重复性，在倾斜场景中提升尤为显著。<br>
◆ 突破传统平面假设，将LiDAR-IMU无目标标定方法从平坦地面扩展到任意倾斜坡面，显著拓宽了适用场景。<br>
◆ 在连续时间框架下重新设计地面平面残差，避免了重力与地面法向量共线的强假设，从而缓解了地面车辆标定中的退化运动问题。<br>
◆ 通过多平台多场景数据集验证了方法的通用性与鲁棒性，并在倾斜场景下实现明显的重复性提升。</details></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.24130">Syn2RealTrack: Bridging the Gap Between Synthetic and Real-World Datasets for Online Multi-View Multi-Target Tracking</a> · <a href="https://github.com/SKKUAutoLab/aic26_mc3dp">代码</a><details><summary>摘要</summary>该论文针对多相机3D感知系统中合成数据到真实数据的域迁移难题，提出将传统上被笼统对待的合成-真实差距分解为三个可独立处理的环节：相机标定误差、物体形状先验偏差、以及目标数量已知这一封闭世界假设，分别给出局部修复方案。<br>
◆ 镜头畸变仅凭图像在无标定信息条件下恢复，无需额外标定设备或流程<br>
◆ 跨视角检测融合采用可见性加权的部件级描述子，对被遮挡部件主动弃权而非强行猜测，提升身份关联鲁棒性<br>
◆ 人体高度通过标定参数以闭式解直接求解，摆脱对合成数据集身高先验的依赖<br>
◆ 封闭世界基数先验与因果滤波器配合，自动消除先验引入的虚检框，避免下游误跟踪<br>
整套系统在不重新训练特征提取器的前提下，通过重新分配几何与外观之间的信任权重完成域适配，在AI City Challenge 2026 Track 1上取得52.0118%的3D HOTA成绩，验证了分解式适配策略的有效性。</details></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22965">Simplified Cross-Modal Calibration for Heterogeneous Event-RGB Stereo Systems</a> · <a href="https://github.com/nhessenthaler/simple-evrgb-cal">代码</a><details><summary>摘要</summary>针对事件相机与RGB相机的异构立体系统标定难题,本文提出一种简单、无需运动的跨模态标定框架,核心思路是将事件时空信号转化为ChArUco几何可解析的伪帧数据。<br>
◆ 设计时间调制的混合ChArUco靶标,在显示器上交替呈现原始与部分混合图案,既可靠触发事件又使RGB相机连续可观测,避免了空帧问题,并将同步需求降低为粗略的触发对齐。<br>
◆ 将事件离散化为与RGB粗对齐的帧,经轻量去噪后直接复用标准ChArUco内外参标定流程,无需传感器或靶标运动、无需精确时间同步,亦无需计算昂贵的event-to-image重建。<br>
◆ 在混合不透明度、显示亮度、外部光照、视角及手持采集等多样化条件下进行鲁棒性评估,相比运动基线方法E2Calib+Kalibr和非运动基线方法Plasberg等,平均重投影误差分别降低44%和6%。<br>
◆ 在机器人眼到手标定案例研究中进一步验证实际可用性,即使在部分遮挡场景下仍能输出高度一致的变换矩阵与稳定的下游几何测量,显著简化了异构相机的部署流程。</details></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16785">Calibration-Free Vehicle Speed Estimation: A Monocular Keypoint-Template Approach</a><details><summary>摘要</summary>该论文提出了一种无需标定的单目车辆测速框架，能够从普通视频中可靠地估计车速，且不依赖道路特征、相机标定或参照物，显著降低了部署成本。<br>
◆ 基于36关键点车辆模板与逐帧更新的单应性矩阵，将像素位移投影到度量空间，实现无需标定的速度估计。<br>
◆ 提出了两种互补的测速策略：纯关键点跟踪方法与结合密集空间聚合的扭曲光流方法，后者精度更高。<br>
◆ 采用YOLO关键点检测模块，在多源数据集上训练，提升了对不同视角和车辆外观的鲁棒性。<br>
◆ 在VS13和BrnoCompSpeed等公开数据集上，扭曲光流方法MAE分别达到15.0%和9.7%，去除外缘异常后降至11.7%和7.6%。<br>
该工作突破了现有视觉测速方法对道路条件和标定的依赖，为行车记录仪和智能手机等便携设备支持的低成本交通执法与公众参与式监督提供了可行方案。</details></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15336">SAGE-OR: Semi-supervised Adaptive Scene Graph Generation for Operating Rooms</a><details><summary>摘要</summary>现有手术场景图生成方法依赖密集多模态标注和专用硬件，导致数据成本高昂且现有基准局限于仿真环境。本文提出特征为中心的SAGE-OR框架，在4D-OR基准上以76% F1匹配全监督基线，加入手部增强后提升至86%，与需密集监督的SOTA方法仅差4个百分点。<br>
◆ 将传统&quot;先检测后推理&quot;范式解耦为&quot;表征-推理&quot;范式，利用冻结基础模型将定位信息隐式编码于预计算特征中，完全消除定位监督需求。<br>
◆ 采用基于通用分割提示的半监督策略，通过提示驱动实现无监督上下文增强，可灵活加入手部等未标注实体，仅以提示级修改即可适配新类别。<br>
◆ 部署1500万参数轻量图变换器进行关系推理，训练仅需1.4小时，推理约1ms每帧，峰值内存低于2GB，适合手术室边缘设备运行。</details></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09392">CableDex: Cable Length Estimation on Industrial Reels Using a Handheld Device</a><details><summary>摘要</summary>CableDex是一种基于计算机视觉的电缆长度自动测量系统，仅需通过手机拍摄单张照片即可估算工业卷盘上的电缆长度，取代了传统耗时且不准确的手工测量方式。该系统整合了相机标定、实例分割、姿态估计和体积计算四个核心模块，能够适应五种不同卷盘类型和多种电缆规格。团队基于1000张人工标注图像训练了实例分割模型，在测试中达到99.5%的mAP50，且推理时间仅5.66毫秒。在75个卷盘上的工业数据验证后，系统实现了4.90%的平均绝对百分比误差，满足行业通常接受的10%误差容限要求。<br>
◆提出端到端的移动视觉测量流程，将相机标定、实例分割、姿态估计与体积计算无缝集成，实现从图像采集到长度估算的全自动化处理。<br>
◆构建高精度实时实例分割模型，在自建数据集上达到99.5%的mAP50，单图推理仅需5.66毫秒，兼顾精度与运行效率。<br>
◆实现跨卷盘类型和电缆规格的强泛化能力，在五种卷盘类型上测量误差仅4.90%，优于行业10%的容差标准。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06599">Toward surface-based registration of a virtual preoperative cutting guide onto the mandible for reconstruction surgery</a><details><summary>摘要</summary>本论文提出一种基于表面配准的无标记增强现实方法,将术前虚拟切割导板注册到下颌骨上,以替代传统的3D打印实体导板,降低成本与制作时间,并避免术中灭菌失败的问题。该方法利用HoloLens 2飞行时间相机采集术中部分点云,通过牙齿加权全局配准和非对称点对面ICP精配准两阶段流程,完成CT下颌模型与术中深度数据的刚体对齐,并将导板变换到HoloLens世界坐标系中以实现动态跟踪显示。<br>
◆ 提出面向经口入路下颌重建的无标记AR切割导板注册方案,利用牙齿作为最具辨识度的可见表面特征,扩展了表面配准的适用场景。<br>
◆ 设计两阶段配准策略:牙齿加权截断最小二乘全局对齐结合非对称点对面ICP精配准,无需安装标记点或手动选点。<br>
◆ 建立了包含30个靶点配准误差测点的盲法幻影评估协议,系统评估全暴露、中等暴露和仅牙齿暴露三种条件下的精度。<br>
◆ 报告了不同暴露条件下中位TRE分别为4.05、6.10、7.10 mm,显示延迟0.805秒,为AR替代实体打印导板提供了可量化的可行性证据。</details></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.05066">Beyond Reprojection Error: Camera Calibration with 3D Targets</a><details><summary>摘要</summary>本文提出了一种基于场景光线预测的相机标定框架,突破了传统二维平面标定的局限,适用于三维重建任务。作者推导了重建误差和交点误差两种基于光线的新型度量,结合自助法统计评估不同标定对象和标定流程,用于内外参标定。<br>
主要创新点如下:<br>
◆ 提出基于场景光线预测的标定框架,可灵活集成先进相机模型,并采用广义畸变模型更准确地刻画真实相机的物理效应。<br>
◆ 引入重建误差和交点误差作为新的标定评价指标,证明传统重投影误差可能是三维精度的误导性指标,光线度量提供更全面的评估。<br>
◆ 设计了一种正二十面体标定靶配合环形特征检测器,合成数据上平均交点误差降低约40%,且自助法试验中标定结果更稳定。<br>
实验表明广义畸变模型在标定精度上优于传统模型,但实际数据应用需依赖极高的制造精度。</details></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.04673">Differential 6-DOF Pose Estimation with Provable First-Order Immunity to Camera Calibration Errors</a> · <a href="https://github.com/zyoungszu/pami2026">代码</a><details><summary>摘要</summary>本文提出一种差分6自由度位姿估计方法，直接由帧间图像位移与已知3D控制点恢复平台运动，避免了传统3D-2D方法对外参标定误差的敏感性。主要创新点包括：<br>
◆通过差分透视投影方程与深度不变性近似，在SE(3)流形上建模运动，无需逐帧独立求解绝对位姿，并支持单目与多相机系统；<br>
◆理论上证明平移外参误差可精确抵消，旋转外参误差仅引入受标定误差、运动幅度和观测几何共同约束的有界扰动，实现一阶标定误差免疫；<br>
◆推导通用可观测性条件、Cramér-Rao下界及无偏一致性估计器，并明确近似有效性的适用边界。<br>
大量合成与真实实验表明，该方法在精度、鲁棒性和效率上均显著优于代表性PnP与广义PnP方法，单目求解器仅需5个控制点即可在0.5像素噪声下达到10.09角秒旋转RMSE和3.70毫米平移RMSE，双目求解器运行时间仅0.27毫秒。</details></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.02309">CalibBEV: LiDAR-Camera Calibration via BEV Alignment</a><details><summary>摘要</summary>这篇论文提出CalibBEV，一种基于鸟瞰图(BEV)对齐的激光雷达与相机外参标定新方法，核心思想是将两种异构传感器数据统一到共享的BEV三维空间表示中，从而实现精确且鲁棒的跨模态标定。<br>
◆ 创新点一：构建统一BEV空间表征，利用模态专用网络分别从图像和点云中提取BEV特征，为跨模态几何对齐提供共同表达基础。<br>
◆ 创新点二：提出两阶段对齐策略，先隐式回归粗标定矩阵，再显式将一种模态的BEV特征对齐到另一种，逐步精化标定结果。<br>
◆ 创新点三：借鉴CLIP对比学习思想设计损失函数，约束两模态BEV特征在统一语义空间中对齐，有效缓解跨模态语义鸿沟。<br>
在KITTI和nuScenes基准上的实验表明，该方法将相对旋转误差分别降低51%和68%，相对平移误差降低80%和91%，全面超越现有基于点-像素匹配的方法，达到当前最优标定精度。</details></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.01826">Multi-View Unified Camera Fields: Geometry-Shaped Action-Facing Representations for RGB-Only Multi-Camera VLA Policies</a><details><summary>摘要</summary>本文提出Multi-View Unified Camera Fields (MVUCF)，一种仅在训练阶段生效的多视角视觉-语言-动作模型框架，旨在解决现有方法将多相机token简单拼接导致动作表征缺乏度量深度且跨视角不一致的问题。其核心思想是在不同相机之间构建共享的、面向动作的潜在场，将几何信息直接注入到动作模块所使用的隐藏状态中。<br>
◆构建跨视角共享的动作导向潜在场，形成几何一致的多视角统一表征。<br>
◆设计坐标查询的深度目标，使度量深度可从隐藏状态中恢复。<br>
◆提出预处理感知的对应目标，对齐不同相机下观测同一物理点的token。<br>
◆训练阶段注入几何，部署时移除深度、校准及辅助头，原始RGB图零额外推理开销。<br>
在GR00T-N1.6设置下，MVUCF在LIBERO上达到98.9%，LIBERO-Plus提升22.4分，并在覆盖触碰、移动放置与接触交互三类动作的六个RoboTwin任务上平均提升23.3分，真实人形机器人实验进一步验证了其RGB-only部署的实用价值。</details></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.07553">Self Supervised Learning from Automatically Generated Demonstrations for Visual Robotic Manipulation</a><details><summary>摘要</summary>本文提出了一种面向视觉机器人操作的自监督学习方法，核心思想是让机器人围绕目标位姿自动生成演示数据，并直接从腕部RGB图像中学习相对位姿修正，从而摆脱传统方法对人工示教和标定的依赖。<br>
在数据采集层面，系统利用ROS 2与Isaac Sim自动生成带有位姿标签的图像-位姿对，无需显式的相机-机器人外参标定，并分别为平面精修和三维粗接近阶段构建了独立数据集。<br>
控制策略上采用由粗到精的两阶段框架，先利用含高度变化训练的三维模型完成物体接近，再使用平面数据训练的模型进行最终对齐。<br>
在仿真实验中，平面精修阶段将最终位姿分散度从9.69毫米降低至5.38毫米；真实UR5e机器人上对三个物体的端到端抓取实验在两种无旋转工况下分别取得66.6%和63.3%的成功率。<br>
主要创新点包括：<br>
◆ 提出机器人自主生成演示数据的自监督流程，无需人工遥操作或示教即可获得标签化训练样本。<br>
◆ 利用系统级同步机制规避显式手眼外参标定，降低了实际部署的工程门槛。<br>
◆ 设计粗到精双网络架构，分别针对三维接近和平面精修任务训练专用模型。<br>
◆ 仅依靠单帧腕部RGB图像直接回归相对平移与旋转，简化感知链路。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-07">2026-07 · 11 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 11 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27194">VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion</a> · <a href="https://github.com/cvg/vidmap">代码</a><p>本文针对无约束视频的相机标定和度量位姿恢复问题,分析了现有SLAM和SfM方法的局限性:SLAM对初始化敏感且通常需要已知标定,而传统SfM忽略图像时序信息,在视觉对称性和极端运动下鲁棒性差。论文提出VidMap系统,融合SLAM的强时序约束与离线SfM的全局优化灵活性,首次实现对任意长视频进行度量重建而不依赖标定参数。<br>
◆ 将时序顺序作为一等公民用于可靠的回环闭合,克服视觉对称性和极端运动导致的误匹配<br>
◆ 引入宽基线稠密图像匹配技术,提升帧间对应关系估计的精度和鲁棒性<br>
◆ 在全局优化中融合单目深度先验约束,实现无标定视频的度量尺度重建<br>
◆ 综合采用全局捆绑调整策略,兼顾SLAM的因果稳定性和SfM的全局最优性<br>
在多个具有极端运动和视觉对称性的数据集上的实验表明,VidMap在鲁棒性和精度上均显著优于当前最先进的SLAM和SfM方法,无论相机标定是否已知。</p></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2608.04028">Lindblad-Inspired Multi-Timescale Reservoir Computing with Separable Rotation and Dissipation</a><p>本文提出了一种受Lindblad方程启发的多时间尺度回声状态网络，通过将开量子系统动力学原理与结构化状态空间建模相结合，解决了传统储层中信号混合、记忆保持与稳定性耦合在单一随机矩阵中的问题。核心思想是将循环算子分解为精确离散化的阻尼旋转模态，使旋转（控制相位混合）与衰减（控制记忆丧失）成为相互独立的设计变量。<br>
◆ 基于精确离散化阻尼旋转模态构建循环算子，将旋转与衰减解耦为两个独立可调的设计变量，分别控制相位混合与记忆丧失。<br>
◆ 通过正交模混合保持矩阵法向性，使衰减谱直接决定回声状态稳定边界，无需后验谱半径缩放即可获得全局稳定性保证。<br>
◆ 引入受Lindblad开放系统动力学启发的结构化储层设计框架，使混合、记忆、稳定性成为显式且可独立调控的物理量。<br>
实验表明，该方法在十组对齐种子下，在有界NARMA-20上取得最佳固定储层性能，在Lorenz-63上获得最低平均误差，并在多种基准上保持竞争力；消融研究证实旋转增强状态多样性，耗散提供受控遗忘并改善预测条件。</p></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22773">Metric Surface Reconstruction of Neurosurgical Scenes from Monocular Operating Microscope Images and Microscope Pose</a><p>本文提出了一种基于单目手术显微镜图像与导航系统提供的显微镜位姿数据来恢复神经外科术野度量级三维几何结构的方法。研究团队在体模实验中，利用ZEISS Pentero 800显微镜与Brainlab颅脑导航系统采集同步图像与位姿信息，在内外参标定后采用预训练的Depth Anything 3基础模型进行深度估计，再经点云融合与泊松曲面重建获得三维表面，并与结构光扫描和CT结果进行对比验证。实验结果表明，深度术野体模重建精度在1.95–2.33 mm之间，直接暴露表面体模精度可达1.02–1.52 mm，达到毫米级重建水平。<br>
核心创新点如下：<br>
◆ 提出将常规单目显微镜视频与导航系统位姿数据相结合的无需专用硬件改造的度量级三维重建流程。<br>
◆ 首次将基础深度估计模型（Depth Anything 3）零样本应用于神经外科术野重建，验证了无需任务特定微调的可行性。<br>
◆ 将该方法用于术野暴露的客观量化评估、图像融合及工作空间表征，为未来手术器械设计与术中导航增强提供了技术基础。</p></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21071">TransBiolab: A Real-World Multi-View Dataset of Cluttered Transparent Biomedical Objects</a> · <a href="https://dualtransparency.github.io/TransBiolab/">代码</a><p>TransBiolab针对自主生物医学实验室中透明塑料器皿的视觉感知需求,发布了一个真实场景的RGB-D数据集,填补了现有透明物体数据集中多目标杂乱堆叠、遮挡与多视角标定联合评估的空白。该数据集包含来自98个场景的161,315帧图像和约103万条实例标注,涵盖15类实验室物品,提供6D位姿、完整与可见掩码、深度图及逐帧相机标定信息。<br>
◆ 首次构建真实世界杂乱堆叠透明生物医学物体的多视角标定数据集,综合了多目标、遮挡与多视角采集的真实实验室操作场景特征。<br>
◆ 沿物体类别、帧内物体数量和相机视角三个难度维度组织数据,便于系统性评估模型在不同操作复杂度下的表现。<br>
◆ 提供大规模细粒度标注(6D位姿、掩码、深度、标定),支撑分割、深度估计与补全、6D位姿估计及多视图推理等多任务基准测试。<br>
◆ 配套发布系统级机器人操作评估流程,使数据集可直接服务于透明器皿抓取与操控等实际应用验证。</p></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.22731">Calibration-Free 3D Multi-Camera People Tracking for Indoor Environment</a><p>本文针对多相机行人跟踪中传统手动标定效率低下的问题，提出了一种无需标定的统一3D多相机行人跟踪框架。该系统融合了YOLOX无锚框检测、BoT-SORT鲁棒跟踪、OsNet外观特征、HRNet姿态估计以及VGGT视觉几何变换器等多类深度基础模型，实现从原始视频直接推断三维几何结构。<br>
◆ 提出基于VGGT的无标定三维重建方法，直接从视觉数据恢复场景几何，避免对内外参标定矩阵的依赖。<br>
◆ 设计姿态引导的三维提升策略，将头部关键点投影至重建流形上，取代传统地面单应性投影方案。<br>
◆ 引入基于外观-几何联合代价与速度门控的分层聚类算法，实现跨相机的全局身份关联。<br>
◆ 在AI City Challenge 2024数据集上取得53.13%的HOTA分数，为纯视觉三维跟踪建立了强基线。<br>
该工作为大规规模无约束视频档案的自动化三维行人跟踪提供了新的解决思路。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.18578">Two-Stage Extrinsic Calibration of a Static Line-Scanning Lidar with a Rotary Platform</a><p>本论文针对静态线扫描激光雷达与旋转平台组合系统中的外部标定难题展开研究。核心贡献是提出两阶段标定方法，分别在静态和动态条件下自动估计旋转平台轴线相对于激光雷达坐标系的变换关系。该方法解决了工业精密扫描与检测场景中三维点云重建的关键问题，因为任何轴线标定误差都会直接导致物体几何失真。研究通过自制旋转平台与FMCW激光雷达采集的真实数据集进行了系统验证，并深入分析了算法在不同初始条件下的收敛特性。论文特别强调在静态配置下识别旋转轴的精确变换，这是构建高质量三维点云的前提。<br>
◆ 提出两阶段(静态与动态)外部标定框架，自动估计旋转平台轴线在激光雷达坐标系下的变换关系，无需人工精确测量初始位姿。<br>
◆ 在真实FMCW激光雷达与自制旋转平台上进行实验验证，系统评估了算法在不同初始条件下的收敛性与鲁棒性。<br>
◆ 解决了线扫描激光雷达仅能在固定平面内获取距离与方位信息、必须依赖相对运动实现三维感知时的轴线精确标定难题。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.10949">Unsupervised Detection of Entry and Exit Regions from Vehicle Trajectories for Camera-Agnostic Turning Movement Counts</a><p>本文针对交叉口转向流量计数中人工标注成本高的问题，提出了一种基于车辆轨迹的无监督出入口区域检测流水线。该方法通过聚类轨迹的起点和终点位置，生成持久的空间区域多边形，未来轨迹可通过点-多边形包含关系以线性复杂度进行分类，避免了传统轨迹聚类方法每次重新执行的问题。<br>
◆提出无需人工标注、相机标定或先验几何知识的无监督流水线，仅利用目标检测与多目标跟踪得到的原始轨迹即可识别出入口区域。<br>
◆将区域识别转化为对轨迹起终点的位置聚类，生成持久的区域多边形，显著降低分类计算成本并提升跨视角稳定性。<br>
◆设计包含六个可配置步骤的完整流水线框架，并通过对19152次执行的系统统计分析，识别出三个始终显著的关键参数，给出经验性推荐配置。<br>
◆在印度班加罗尔25个相机（含16个未见过的位置）和UA-DETRAC数据集上实现约3%的中位分类误差，GEH指标符合工程标准。<br>
◆验证了至少60分钟的校准片段结合高峰时段交通选取可进一步提升区域估计质量，证实了方法的实用性。</p></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11090">Why Low-Light Cameras Go Color Blind: Removing Color Bias in Raw Denoising</a><p>本文针对低光条件下的原始图像去噪任务,提出了一种无需相机校准的通用去噪框架。研究发现黑电平误差引起的颜色偏差是导致去噪性能下降和严重色偏的主要原因,这一发现为盲去噪问题提供了新的视角。<br>
◆ 提出了一个偏置估计网络,将黑电平误差作为全局特征从噪声输入中预测出来,从而实现相机无关、无需校准的低光原始图像去噪。<br>
◆ 在ELD、SID和LRID等多个数据集上取得优于现有盲去噪方法的性能,尤其在颜色校正方面表现突出,在某些情况下甚至可与需要更强监督的方法相媲美。<br>
◆ 揭示了广泛使用的SIDD数据集的ground-truth存在显著颜色偏差,会导致训练模型产生不真实的颜色还原。<br>
◆ 提出了一种新的ground-truth提取框架,以解决SIDD数据集中的颜色偏差问题,并在修正后的数据集上对现有方法提供了新的基准评测。</p></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.10551">Projection-Domain Sensitivity Analysis of Vertebral DRRs Under Intrinsic Calibration Perturbation</a><p>本文针对椎体透视成像中的几何标定问题,系统评估了内参标定扰动对投影域一致性的影响。研究采用基于CT的椎体模型与受控锥束成像几何,生成真实与扰动标定下的DRR对,通过解剖标志位移、轮廓距离、剪影重叠、图像相似度及2D-3D配准精度等多维指标,定量分析AP与LAT视图下的投影变化。<br>
◆ 提出基于合成框架的投影域标定敏感性分析方法,弥补传统重建域重投影误差指标的不足,为标定鲁棒性评估提供新视角。<br>
◆ 揭示了标定敏感性的强视角依赖性,发现LAT投影在形变与解剖位移上比AP投影更为显著,明确了脊柱成像中多视角标定的差异化要求。<br>
◆ 证实微小内参扰动即可显著降低下游2D-3D配准的旋转对齐精度,建立了标定质量与配准性能之间的直接定量关联,有助于提升图像引导脊柱手术的可靠性。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.05396">From Fixed to Free Cameras: Calibration-Free View-Robust Vision-Language-Action Model</a> · <a href="https://alibaba-damo-academy.github.io/CamVLA/">代码</a><p>该论文针对真实机器人部署中相机位置经常变化的问题,指出现有VLA策略依赖显式相机外参,导致在视角变化时脆弱难用,提出策略应自主推断相机位姿而非被告知。针对这一痛点,论文提出CamVLA模型,其核心思想是将操控控制与相机几何解耦。模型同时预测相机坐标系下的末端执行器动作以及6自由度手眼矩阵,通过确定性几何变换将两者合成为机器人基坐标系下的动作。该方法实现了免标定、免深度、单视角,部署时仅需单张单目RGB图像和任务指令。仿真与真实机器人实验均表明,CamVLA在多种未见视角下均能稳定提升任务成功率。<br>
◆ 创新点一:提出相机中心化的动作表征方式,直接在相机局部坐标系下预测末端执行器动作,实现与相机几何的解耦。<br>
◆ 创新点二:联合预测6自由度手眼矩阵,使策略能够自主推断相机相对机器人基座的位姿,无需外部标定。<br>
◆ 创新点三:通过确定性几何变换将姿态无关的动作与相机位姿估计组合,实现真正免标定、免深度、单视角的部署范式。</p></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.01633">Bridging 3D Gaussians and Semantic Occupancy for Comprehensive Open-Vocabulary Scene Understanding from Unposed Images</a><p>该论文提出COVScene框架，旨在从无位姿的稀疏图像中实现全面的3D场景理解，涵盖可渲染几何、开放词汇语义及自由/占用空间预测。核心思想是将可渲染的高斯原语与密集语义占据场通过可微分体素化在训练计算图中进行耦合，使体素正则化能够反向传播梯度到高斯的不透明度、几何和语义特征。<br>
◆ 提出可微体素化提升机制，将语义高斯在训练图内提升为体素，无需外部相机标定即可实现无位姿重建与体素级正则化协同优化。<br>
◆ 设计语义感知的几何Transformer与多任务高斯解码器，联合预测几何与多任务特征。<br>
◆ 引入几何基础模型蒸馏和占据熵正则化，在没有直接体素监督的情况下提升语义占据预测能力。<br>
◆ 在单一表示中同时支持新视角合成、开放词汇语义查询和语义占据预测三项任务，并在ScanNet和ScanNet++上取得竞争性渲染质量、更好的开放词汇分割与更强的语义占据预测效果。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27194">VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion</a> · <a href="https://github.com/cvg/vidmap">代码</a><details><summary>摘要</summary>本文针对无约束视频的相机标定和度量位姿恢复问题,分析了现有SLAM和SfM方法的局限性:SLAM对初始化敏感且通常需要已知标定,而传统SfM忽略图像时序信息,在视觉对称性和极端运动下鲁棒性差。论文提出VidMap系统,融合SLAM的强时序约束与离线SfM的全局优化灵活性,首次实现对任意长视频进行度量重建而不依赖标定参数。<br>
◆ 将时序顺序作为一等公民用于可靠的回环闭合,克服视觉对称性和极端运动导致的误匹配<br>
◆ 引入宽基线稠密图像匹配技术,提升帧间对应关系估计的精度和鲁棒性<br>
◆ 在全局优化中融合单目深度先验约束,实现无标定视频的度量尺度重建<br>
◆ 综合采用全局捆绑调整策略,兼顾SLAM的因果稳定性和SfM的全局最优性<br>
在多个具有极端运动和视觉对称性的数据集上的实验表明,VidMap在鲁棒性和精度上均显著优于当前最先进的SLAM和SfM方法,无论相机标定是否已知。</details></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2608.04028">Lindblad-Inspired Multi-Timescale Reservoir Computing with Separable Rotation and Dissipation</a><details><summary>摘要</summary>本文提出了一种受Lindblad方程启发的多时间尺度回声状态网络，通过将开量子系统动力学原理与结构化状态空间建模相结合，解决了传统储层中信号混合、记忆保持与稳定性耦合在单一随机矩阵中的问题。核心思想是将循环算子分解为精确离散化的阻尼旋转模态，使旋转（控制相位混合）与衰减（控制记忆丧失）成为相互独立的设计变量。<br>
◆ 基于精确离散化阻尼旋转模态构建循环算子，将旋转与衰减解耦为两个独立可调的设计变量，分别控制相位混合与记忆丧失。<br>
◆ 通过正交模混合保持矩阵法向性，使衰减谱直接决定回声状态稳定边界，无需后验谱半径缩放即可获得全局稳定性保证。<br>
◆ 引入受Lindblad开放系统动力学启发的结构化储层设计框架，使混合、记忆、稳定性成为显式且可独立调控的物理量。<br>
实验表明，该方法在十组对齐种子下，在有界NARMA-20上取得最佳固定储层性能，在Lorenz-63上获得最低平均误差，并在多种基准上保持竞争力；消融研究证实旋转增强状态多样性，耗散提供受控遗忘并改善预测条件。</details></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22773">Metric Surface Reconstruction of Neurosurgical Scenes from Monocular Operating Microscope Images and Microscope Pose</a><details><summary>摘要</summary>本文提出了一种基于单目手术显微镜图像与导航系统提供的显微镜位姿数据来恢复神经外科术野度量级三维几何结构的方法。研究团队在体模实验中，利用ZEISS Pentero 800显微镜与Brainlab颅脑导航系统采集同步图像与位姿信息，在内外参标定后采用预训练的Depth Anything 3基础模型进行深度估计，再经点云融合与泊松曲面重建获得三维表面，并与结构光扫描和CT结果进行对比验证。实验结果表明，深度术野体模重建精度在1.95–2.33 mm之间，直接暴露表面体模精度可达1.02–1.52 mm，达到毫米级重建水平。<br>
核心创新点如下：<br>
◆ 提出将常规单目显微镜视频与导航系统位姿数据相结合的无需专用硬件改造的度量级三维重建流程。<br>
◆ 首次将基础深度估计模型（Depth Anything 3）零样本应用于神经外科术野重建，验证了无需任务特定微调的可行性。<br>
◆ 将该方法用于术野暴露的客观量化评估、图像融合及工作空间表征，为未来手术器械设计与术中导航增强提供了技术基础。</details></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21071">TransBiolab: A Real-World Multi-View Dataset of Cluttered Transparent Biomedical Objects</a> · <a href="https://dualtransparency.github.io/TransBiolab/">代码</a><details><summary>摘要</summary>TransBiolab针对自主生物医学实验室中透明塑料器皿的视觉感知需求,发布了一个真实场景的RGB-D数据集,填补了现有透明物体数据集中多目标杂乱堆叠、遮挡与多视角标定联合评估的空白。该数据集包含来自98个场景的161,315帧图像和约103万条实例标注,涵盖15类实验室物品,提供6D位姿、完整与可见掩码、深度图及逐帧相机标定信息。<br>
◆ 首次构建真实世界杂乱堆叠透明生物医学物体的多视角标定数据集,综合了多目标、遮挡与多视角采集的真实实验室操作场景特征。<br>
◆ 沿物体类别、帧内物体数量和相机视角三个难度维度组织数据,便于系统性评估模型在不同操作复杂度下的表现。<br>
◆ 提供大规模细粒度标注(6D位姿、掩码、深度、标定),支撑分割、深度估计与补全、6D位姿估计及多视图推理等多任务基准测试。<br>
◆ 配套发布系统级机器人操作评估流程,使数据集可直接服务于透明器皿抓取与操控等实际应用验证。</details></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.22731">Calibration-Free 3D Multi-Camera People Tracking for Indoor Environment</a><details><summary>摘要</summary>本文针对多相机行人跟踪中传统手动标定效率低下的问题，提出了一种无需标定的统一3D多相机行人跟踪框架。该系统融合了YOLOX无锚框检测、BoT-SORT鲁棒跟踪、OsNet外观特征、HRNet姿态估计以及VGGT视觉几何变换器等多类深度基础模型，实现从原始视频直接推断三维几何结构。<br>
◆ 提出基于VGGT的无标定三维重建方法，直接从视觉数据恢复场景几何，避免对内外参标定矩阵的依赖。<br>
◆ 设计姿态引导的三维提升策略，将头部关键点投影至重建流形上，取代传统地面单应性投影方案。<br>
◆ 引入基于外观-几何联合代价与速度门控的分层聚类算法，实现跨相机的全局身份关联。<br>
◆ 在AI City Challenge 2024数据集上取得53.13%的HOTA分数，为纯视觉三维跟踪建立了强基线。<br>
该工作为大规规模无约束视频档案的自动化三维行人跟踪提供了新的解决思路。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.18578">Two-Stage Extrinsic Calibration of a Static Line-Scanning Lidar with a Rotary Platform</a><details><summary>摘要</summary>本论文针对静态线扫描激光雷达与旋转平台组合系统中的外部标定难题展开研究。核心贡献是提出两阶段标定方法，分别在静态和动态条件下自动估计旋转平台轴线相对于激光雷达坐标系的变换关系。该方法解决了工业精密扫描与检测场景中三维点云重建的关键问题，因为任何轴线标定误差都会直接导致物体几何失真。研究通过自制旋转平台与FMCW激光雷达采集的真实数据集进行了系统验证，并深入分析了算法在不同初始条件下的收敛特性。论文特别强调在静态配置下识别旋转轴的精确变换，这是构建高质量三维点云的前提。<br>
◆ 提出两阶段(静态与动态)外部标定框架，自动估计旋转平台轴线在激光雷达坐标系下的变换关系，无需人工精确测量初始位姿。<br>
◆ 在真实FMCW激光雷达与自制旋转平台上进行实验验证，系统评估了算法在不同初始条件下的收敛性与鲁棒性。<br>
◆ 解决了线扫描激光雷达仅能在固定平面内获取距离与方位信息、必须依赖相对运动实现三维感知时的轴线精确标定难题。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.10949">Unsupervised Detection of Entry and Exit Regions from Vehicle Trajectories for Camera-Agnostic Turning Movement Counts</a><details><summary>摘要</summary>本文针对交叉口转向流量计数中人工标注成本高的问题，提出了一种基于车辆轨迹的无监督出入口区域检测流水线。该方法通过聚类轨迹的起点和终点位置，生成持久的空间区域多边形，未来轨迹可通过点-多边形包含关系以线性复杂度进行分类，避免了传统轨迹聚类方法每次重新执行的问题。<br>
◆提出无需人工标注、相机标定或先验几何知识的无监督流水线，仅利用目标检测与多目标跟踪得到的原始轨迹即可识别出入口区域。<br>
◆将区域识别转化为对轨迹起终点的位置聚类，生成持久的区域多边形，显著降低分类计算成本并提升跨视角稳定性。<br>
◆设计包含六个可配置步骤的完整流水线框架，并通过对19152次执行的系统统计分析，识别出三个始终显著的关键参数，给出经验性推荐配置。<br>
◆在印度班加罗尔25个相机（含16个未见过的位置）和UA-DETRAC数据集上实现约3%的中位分类误差，GEH指标符合工程标准。<br>
◆验证了至少60分钟的校准片段结合高峰时段交通选取可进一步提升区域估计质量，证实了方法的实用性。</details></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11090">Why Low-Light Cameras Go Color Blind: Removing Color Bias in Raw Denoising</a><details><summary>摘要</summary>本文针对低光条件下的原始图像去噪任务,提出了一种无需相机校准的通用去噪框架。研究发现黑电平误差引起的颜色偏差是导致去噪性能下降和严重色偏的主要原因,这一发现为盲去噪问题提供了新的视角。<br>
◆ 提出了一个偏置估计网络,将黑电平误差作为全局特征从噪声输入中预测出来,从而实现相机无关、无需校准的低光原始图像去噪。<br>
◆ 在ELD、SID和LRID等多个数据集上取得优于现有盲去噪方法的性能,尤其在颜色校正方面表现突出,在某些情况下甚至可与需要更强监督的方法相媲美。<br>
◆ 揭示了广泛使用的SIDD数据集的ground-truth存在显著颜色偏差,会导致训练模型产生不真实的颜色还原。<br>
◆ 提出了一种新的ground-truth提取框架,以解决SIDD数据集中的颜色偏差问题,并在修正后的数据集上对现有方法提供了新的基准评测。</details></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.10551">Projection-Domain Sensitivity Analysis of Vertebral DRRs Under Intrinsic Calibration Perturbation</a><details><summary>摘要</summary>本文针对椎体透视成像中的几何标定问题,系统评估了内参标定扰动对投影域一致性的影响。研究采用基于CT的椎体模型与受控锥束成像几何,生成真实与扰动标定下的DRR对,通过解剖标志位移、轮廓距离、剪影重叠、图像相似度及2D-3D配准精度等多维指标,定量分析AP与LAT视图下的投影变化。<br>
◆ 提出基于合成框架的投影域标定敏感性分析方法,弥补传统重建域重投影误差指标的不足,为标定鲁棒性评估提供新视角。<br>
◆ 揭示了标定敏感性的强视角依赖性,发现LAT投影在形变与解剖位移上比AP投影更为显著,明确了脊柱成像中多视角标定的差异化要求。<br>
◆ 证实微小内参扰动即可显著降低下游2D-3D配准的旋转对齐精度,建立了标定质量与配准性能之间的直接定量关联,有助于提升图像引导脊柱手术的可靠性。</details></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.05396">From Fixed to Free Cameras: Calibration-Free View-Robust Vision-Language-Action Model</a> · <a href="https://alibaba-damo-academy.github.io/CamVLA/">代码</a><details><summary>摘要</summary>该论文针对真实机器人部署中相机位置经常变化的问题,指出现有VLA策略依赖显式相机外参,导致在视角变化时脆弱难用,提出策略应自主推断相机位姿而非被告知。针对这一痛点,论文提出CamVLA模型,其核心思想是将操控控制与相机几何解耦。模型同时预测相机坐标系下的末端执行器动作以及6自由度手眼矩阵,通过确定性几何变换将两者合成为机器人基坐标系下的动作。该方法实现了免标定、免深度、单视角,部署时仅需单张单目RGB图像和任务指令。仿真与真实机器人实验均表明,CamVLA在多种未见视角下均能稳定提升任务成功率。<br>
◆ 创新点一:提出相机中心化的动作表征方式,直接在相机局部坐标系下预测末端执行器动作,实现与相机几何的解耦。<br>
◆ 创新点二:联合预测6自由度手眼矩阵,使策略能够自主推断相机相对机器人基座的位姿,无需外部标定。<br>
◆ 创新点三:通过确定性几何变换将姿态无关的动作与相机位姿估计组合,实现真正免标定、免深度、单视角的部署范式。</details></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.01633">Bridging 3D Gaussians and Semantic Occupancy for Comprehensive Open-Vocabulary Scene Understanding from Unposed Images</a><details><summary>摘要</summary>该论文提出COVScene框架，旨在从无位姿的稀疏图像中实现全面的3D场景理解，涵盖可渲染几何、开放词汇语义及自由/占用空间预测。核心思想是将可渲染的高斯原语与密集语义占据场通过可微分体素化在训练计算图中进行耦合，使体素正则化能够反向传播梯度到高斯的不透明度、几何和语义特征。<br>
◆ 提出可微体素化提升机制，将语义高斯在训练图内提升为体素，无需外部相机标定即可实现无位姿重建与体素级正则化协同优化。<br>
◆ 设计语义感知的几何Transformer与多任务高斯解码器，联合预测几何与多任务特征。<br>
◆ 引入几何基础模型蒸馏和占据熵正则化，在没有直接体素监督的情况下提升语义占据预测能力。<br>
◆ 在单一表示中同时支持新视角合成、开放词汇语义查询和语义占据预测三项任务，并在ScanNet和ScanNet++上取得竞争性渲染质量、更好的开放词汇分割与更强的语义占据预测效果。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 20 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 20 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31019">Ground Plane-Aided Extrinsic Calibration of Inertial and RGB-D Sensors for Uncrewed Aerial Vehicles</a><p>◆本文提出了一种面向无人机IMU与RGB-D相机的无标靶外参标定方法，避免依赖棋盘格、专用设备和初始参数估计。<br>
◆方法利用深度学习进行地面分割，从RGB-D深度图中提取地面点并估计其法向量。<br>
◆核心创新是将地面法向量与加速度计测得的重力方向相结合，在鲁棒估计框架下求解传感器外参。<br>
◆该方法特别适合无人机在自然环境中的快速部署与在线/离线标定需求。<br>
◆实验表明，其性能优于MATLAB工具箱，并在无需棋盘格目标的情况下接近Kalibr的标定效果。</p></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29333">HiReFF: High-Resolution Feedforward Human Reconstruction from Uncalibrated Sparse-View Video</a> · <a href="https://iridescentjiang.github.io/HiReFF">代码</a><p>◆ HiReFF提出面向未标定稀疏视角视频的前馈式人体重建框架，可从四个相隔90°视角实现2K、360°动态人体视频重建。<br>
◆ 它将任务分解为稀疏视频前景3D Gaussian重建和高效高分辨率合成，避免传统逐场景优化或依赖相机标定。<br>
◆ 提出Scale-synchronized Camera Calibration，在多视角监督中同步尺度，缓解未标定输入带来的尺度歧义。<br>
◆ 提出Gaussian-wise Foreground Masking，通过调制每个Gaussian参数获得更干净的前景重建并抑制背景干扰。<br>
◆ 提出High-resolution Side-tuning，在主干保持0.5K计算量的同时实现低开销2K渲染，并显著优于现有方法。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28555">Robotic Arm-Based Spectral Sensing for Strawberry Positioning and Non-Destructive Sweetness Measurement</a><p>◆提出了一套基于机械臂的草莓光谱感知系统，实现草莓检测、定位、接近与无损甜度估计的闭环集成。<br>
◆系统结合YOLOv11s实时检测、RGB-ToF标定和掩膜-深度对齐，提升了果实三维定位的几何一致性。<br>
◆设计了定制化eye-in-hand手眼标定流程，将目标从相机坐标可靠转换到机器人基坐标，支撑稳定操作。<br>
◆采用路点搜索与增量式闭环接近策略，使传感器能够自动到达适合甜度测量的工作距离。<br>
◆实验达到88.10%的端到端成功率，检测成功率95.24%，目标被检测后的接近成功率为100%，验证了系统可行性。<br>
◆论文还指出当前主要瓶颈在复杂深度和反射条件下的有效感测区域提取，并为未来引入学习型策略提供了可扩展基线。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27892">Co-Optimization of Analog Kolmogorov-Arnold Networks for Low-Power Function Approximation in Flexible Electronics</a><p>◆提出模拟Kolmogorov-Arnold网络（AKANs），面向柔性电子中的低功耗多变量函数近似，适用于可穿戴与IoT传感端计算。<br>
◆通过硬件-软件协同优化，将电路级非理想误差纳入训练过程，使模型在实际模拟硬件偏差下仍保持较高精度。<br>
◆设计了软件与硬件双层剪枝方法，在减少样条参数和电路资源的同时降低面积与功耗。<br>
◆实验表明，剪枝不仅压缩硬件开销，还能通过正则化效应提升函数近似精度。<br>
◆在多个基准任务上实现最高55%面积节省和50%功耗降低，平均节省近30%，证明AKANs具备通用性和实用价值。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.25646">Calousel: Extrinsic Calibration of Non-overlapping Multi-camera Systems from Pure Rotation</a><p>◆论文提出Calousel，用纯旋转运动实现非重叠视场多相机外参标定，只需一块静态标定板，降低了传统大靶标或多靶标预先测量的部署成本。<br>
◆其核心思想是让各相机在不同时间依次观测同一标定板，并通过共享几何参考把这些非同步观测统一起来。<br>
◆方法引入潜在转台坐标系，并在SE(3)上构建三维误差的全局优化模型，以联合估计多相机外参。<br>
◆相比常见运动标定方法，该方案缓解了漂移误差、尺度不确定性和运动退化等问题。<br>
◆实验在受控相机架和真实车辆异构相机平台上验证，表明其在非理想旋转条件下仍具备较高精度和现场部署实用性。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23296">IOI: Decoupling Kinematics and Physics for Interactive World Models</a><p>◆ IOI提出一种混合式交互世界模型，将解析运动学先验与学习到的物理动态解耦结合，提升控制对齐和视觉物理合理性。<br>
◆ 它由动作序列显式计算正向运动学轨迹，避免纯数据驱动方法常见的时空漂移。<br>
◆ 论文将轨迹渲染为前、侧、顶三视角正交投影，无需外参标定，并通过多视角运动学聚合与注入模块引导视频生成。<br>
◆ 这种设计让生成器专注建模随机物理交互，而确定性运动由运动学先验保证，形成解析仿真与世界模型的协同。<br>
◆ 在RoboTwin和真实平台实验中，IOI实现了SOTA仿真效果、OOD零样本泛化，并可作为可靠策略评估器和合成数据来源。</p></td></tr>
<tr><td>2026.06.19</td><td><a href="https://arxiv.org/pdf/2606.21669">Online Learning of Robust Legged Odometry with Minimal Exteroceptive Supervision</a><p>◆提出一种即插即用的腿式里程计框架，无需显式外感-本体传感器标定，也不依赖平台特定运动学模型。<br>
◆利用成熟外感运动估计管线作为连续弱监督信号，在线训练仅基于本体感知数据的速度神经网络。<br>
◆将学习到的本体速度、可用外感速度与IMU通过Invariant EKF融合，提高状态估计稳定性与一致性。<br>
◆当视觉/激光等外感在退化环境中失效时，系统可自动切换到学习的本体模型，实现鲁棒连续里程计。<br>
◆在不同四足机器人上验证了方法的平台无关性和快速部署能力，展示其在复杂场景下的可靠运动估计效果。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20103">Geometry-Preserving in 3D Gaussian Splatting for LiDAR-Camera Extrinsic Calibration</a><p>◆ 论文针对无标靶LiDAR-相机外参标定中跨模态特征不足的问题，利用3D Gaussian Splatting构建可微的几何代理以支持外参优化。<br>
◆ 作者指出现有3DGS方法过度追求图像渲染质量，容易使高斯空间结构偏离真实LiDAR几何，从而影响标定精度。<br>
◆ 提出通过聚合多视角LiDAR观测生成稠密深度监督，增强高斯代理对真实度量几何的保持能力。<br>
◆ 设计了阻断光度梯度更新高斯空间参数的机制，避免视觉重建目标破坏LiDAR几何结构。<br>
◆ 在公开自动驾驶数据集上的实验表明，该方法在无标靶标定精度上稳定优于现有方法。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.15010">LV-Calib: LiDAR-Camera Extrinsic Calibration with Boundary-Response Modeling</a><p>LV-Calib提出了一种基于可打印平面标定板的激光雷达-相机外参标定框架，将视觉基准标记和圆形反射率边界作为共享观测载体。方法自动裁剪背景点、估计标定板平面，并通过强度与几何约束迭代精化激光雷达侧三维特征点。<br>
◆ 创新点1：提出基于可打印平面标的共享观测载体，融合视觉基准标记的索引测量与圆形反射率边界的激光雷达结构特征。<br>
◆ 创新点2：针对有限光斑和黑白反射率不连续处的混合强度回波，显式建模并精化加宽失真的过渡带，准确提取边界特征点。<br>
◆ 创新点3：构建加权重投影一致的外参优化，将图像观测保留在重投影域，激光雷达特征残差按精化置信度加权。<br>
◆ 创新点4：利用估计的过渡带和位姿对边界重叠样本进行偏航-俯仰-距离残差统计，实现激光雷达边界响应的定量标定。实验表明该方法达到亚像素重投影精度、毫米级激光雷达特征一致性，并提升里程计性能。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14619">StereoGeo: an end-to-end stereo camera calibration method</a> · <a href="https://github.com/meddourimane/StereoGeo-dataset">代码</a><p>本文提出了StereoGeo，一种基于端到端网络的立体相机标定方法。该方法能够同时估计左右相机的焦距与重力方向，以及它们之间的相对外参变换。<br>
◆突破了现有方法依赖标定板或结构化环境的限制，无需多视角设置即可完成双目标定。<br>
◆打破了传统方法仅局限于单目内参或外参估计的不足，实现了双目内外参的联合估计。<br>
◆扩展了GeoCalib算法，将深度神经网络特征提取与可微优化器进行有效整合。<br>
实验证明该方法在内参标定上极具竞争力，在外参估计上更超越了现有限于单目的方法。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.13127">Fully Distributed Multi-View 3D Tracking in Real-Time</a><p>本文提出MV3DT,一个面向重叠视野多摄像头网络的全分布式实时三维多目标跟踪框架。该方法摒弃传统集中式融合架构,通过点对点协同实现身份传播与遮挡恢复,有效解决了集中式方法在大规模部署时的计算瓶颈问题。在WILDTRACK数据集上达到94.3%的IDF1和93.3%的MOTA,性能与最先进的集中式方法相当,同时在100个摄像头规模下仍能保持30 FPS的实时性能,摄像头间延迟低于10毫秒,通信开销仅为2.2%。此外,该方法无需场景特定训练,仅依赖摄像头标定即可零样本部署于新环境。<br>
核心创新点如下:<br>
◆ 首次提出完全分布式的多视角三维跟踪架构,通过点对点协调机制取代中心节点聚合,从根本上消除了集中式方法的计算瓶颈。<br>
◆ 设计了轻量级模块化流水线,在每个摄像头节点本地执行单目三维感知、分布式多视图关联与协同融合,通过轻量消息传递实现跨节点协作。<br>
◆ 实现卓越的可扩展性,在100摄像头规模下维持30 FPS实时性能,通信开销仅2.2%,显著优于集中式方案。<br>
◆ 采用零样本运行模式,仅依赖摄像头标定信息,无需任何场景特定的训练或学习,可直接部署到新环境。<br>
◆ 在WILDTRACK基准上取得与集中式SOTA方法相竞争的精度,验证了分布式架构在保持高精度的同时具备规模化部署的实用价值。</p></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.08765">RGB-S: Image-Aligned Tactile Saliency for Robust Dexterous Manipulation</a><p>本文提出RGB-S框架，旨在解决机器人灵巧操作中视觉遮挡下稀疏触觉与密集视觉难以对齐的问题。与隐式学习跨模态对应的方法不同，该框架通过将物理接触显式锚定在图像域中来提升空间推理能力。<br>
◆利用机器人正运动学与相机校准，将触觉传感器位置直接投影到RGB图像平面，实现跨模态空间对齐。<br>
◆渲染受力调制的高斯显著图，有效建模由运动学与校准误差带来的空间不确定性。<br>
◆采用零初始化条件架构整合二维空间锚点，将物理接触先验注入视觉主干网络，同时保留预训练视觉表征。<br>
在严重视觉遮挡的仿真与真实灵巧操作任务评估中，该方法展现出更强的抗遮挡鲁棒性，真实世界实验成功率较最强隐式基线提升了26.7个百分点。</p></td></tr>
<tr><td>2026.06.07</td><td><a href="https://arxiv.org/pdf/2606.08666">Language as a Sensor: Calibrated Spatial Belief Estimation in 3D Scenes from Natural Language</a><p>该论文提出将自然语言作为一种新型传感器，以解决机器人视场外3D空间推理与多传感器融合的难题。<br>
◆提出语言传感器模型LSM，将语言描述及场景图上下文映射为多模态空间分布，通过混合权重编码指代歧义，分量协方差编码空间不确定性。<br>
◆提出概率建图框架VL-Map，将语言预测视为随机观测，并与机载感知在统一的置信度地图中进行深度融合。<br>
实验证明，LSM是唯一能够保持协方差估计处于校准状态的语言预测器。<br>
将LSM融合进VL-Map后，系统对目标物体位置的预测更加准确，真值目标上的概率质量比最强基线高出约70%。</p></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.08205">Empowering Feed-Forward Reconstruction Models with Metric Scale via Satellite Images</a><p>本文针对前馈三维重建模型只能恢复未知全局尺度几何的问题，提出了一种利用卫星图像作为全局度量参考的框架，无需依赖大规模度量标注或精确相机标定，即可解决尺度模糊问题。给定粗略的相机位姿，方法检索对应的局部卫星图像块，并通过双向跨视图交互机制将其与前馈重建主干网络进行深度融合。模型通过强制重建场景与卫星参考之间的一致性，同时推断绝对尺度、细化场景几何，并在度量坐标系下估计相机位姿。在KITTI、nuScenes和Oxford RobotCar上的实验表明，该方法在度量深度估计、多视角点云重建和跨视图相机定位任务上均取得一致提升，且在不同数据集和地理区域间保持了良好的泛化能力。<br>
◆ 利用易获取的卫星图像作为全局度量参考，摆脱对大规模度量标注和精确相机标定的依赖，降低了度量重建的实际应用门槛。<br>
◆ 设计双向跨视图交互机制，将卫星参考与前馈重建主干网络深度融合，实现尺度推断、几何细化与相机定位的联合优化。<br>
◆ 在多个自动驾驶基准数据集上验证了方法在度量深度、点云重建及跨视图定位任务中的有效性，并展现出跨数据集与跨地理区域的强泛化能力。</p></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.08154">SynthICL: Scalable In-context Imitation Learning with Synthetic Data</a><p>SynthICL提出了一种可扩展的上下文模仿学习框架，仅使用纯RGB合成数据训练机器人策略，无需深度传感、相机标定和真实世界数据，显著简化了数据采集流程。该方法构建了一套高保真合成数据生成管线，并基于此训练了一个流匹配（flow-matching）Transformer策略。<br>
在16个未见过的真实世界操作任务上，仅需测试时提供一条演示，SynthICL就达到了79%的平均成功率，超越了现有方法。此外，模型还通过预测下一子目标图像来增强视觉定位的精确控制能力。<br>
核心创新点如下：<br>
◆ 完全基于RGB合成数据训练上下文模仿学习策略，避免对深度信息和真实数据的依赖，大幅提升可扩展性<br>
◆ 构建高保真合成数据生成管线，为策略训练提供多样化且质量可控的任务演示<br>
◆ 采用流匹配Transformer作为策略架构，有效建模多模态动作分布<br>
◆ 引入子目标图像预测机制，使策略具备视觉前瞻能力，从而实现更精准的操作控制<br>
◆ 在仅提供一条演示的少样本设置下，于多个真实世界任务中取得领先性能，验证了合成数据训练策略向真实场景迁移的有效性...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.02274">Dexterity-BEV: Aligning 3D World and Actions for Generalizable Robot Policies Learning</a> · <a href="https://hnuzhy.github.io/projects/Dex-BEV">代码</a><p>本文针对端到端操作策略依赖2D输入且缺乏跨机器人和相机的3D空间对齐的局限性，提出了Dexterity-BEV方法。<br>
◆提出对齐顶点图与顶点频谱，利用相机标定和可选深度将2D视觉提升为像素级3D表示，融合了3D感知与2D大模型的泛化优势。<br>
◆提出将操作策略的输入输出对齐至共享坐标系，并创新性地构建鸟瞰图图像，生成对相机位姿变化鲁棒的视角不变表示。<br>
◆开发了全面的数据处理管线以实现大规模对齐，并引入了针对跨多种机器人、人类操作员和数据集轨迹的全新时间对齐方案。<br>
这些贡献共同缓解了输入输出的时空不对齐问题，显著提升了真实世界机器人操作的连贯性与泛化能力。</p></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.23699">A Geometry-Informed Computer Vision Method for Detecting and Examining Overtaking Vehicles From A Bicycle</a><p>该论文针对超车事件人工标注瓶颈，提出基于单目视频与几何约束的自动检测流水线，无需多传感器配置或相机标定。系统融合RT-DETR目标检测与ByteTrack多目标跟踪，通过基于透视投影原理的三阶段几何验证模块（方位角趋势、视尺寸增长、空间确认）滤除误检。在315个真实城市超车事件中取得97.8%召回率且零假阳性，平均提前2.44秒识别超车意图，84.1%超过1.5秒人类反应阈值。免标定横向距离估计方法在96个事件中达到13-14厘米误差，并发现33.3%的车辆横向通过距离低于5英尺法定阈值。<br>
◆ 基于单目视频与几何约束的自动超车事件检测框架，摆脱多传感器与标定依赖<br>
◆ RT-DETR检测与ByteTrack跟踪结合三阶段透视投影几何验证，显著降低误检<br>
◆ 基于边界框几何特征的免标定横向距离估计方法，实现厘米级测量精度...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04992">Multi-Camera AR Guidance System for Surgical Instrument Handling and Assembly: Investigating Workload and Efficiency</a><p>本文提出了一种用于手术器械处理与装配的多摄像头增强现实引导系统，旨在降低洗手护士的认知需求并提升操作效率。模拟手术的用户研究表明，该系统显著降低了护士的感知工作负荷，将任务完成时间缩短了21.3%，尤其使不熟悉器械的护士获益。<br>
◆提出了无需额外标记的多摄像头6D位姿估计与头戴式显示器原位可视化相结合的手术引导方案。<br>
◆采用纯合成数据训练6D位姿估计网络，利用已知物体实现连续相机校准，提升了算法的泛化能力与真实世界适用性。<br>
◆设计了原位工具提示定位与逐步装配动画，并创新性结合凝视选择与脚踏板实现步进切换，满足术中无菌交互需求。</p></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04376">FUSE-Flow: A Decoupled Framework for Calibration and Stateless Real-Time Multi-View Point Cloud Fusion</a><p>本文提出FUSE-Flow，一个将标定与实时多视角点云融合解耦的框架，解决了传统方法中二者紧密耦合导致的波动重建结果、累积误差和扩展性差的问题。核心贡献在于通过GMAC和FUSE两个协同模块，实现了无需标定板、密集图像或全局光束法平差的稀疏视角精确标定，以及线性时间内存消耗的无状态融合。框架中GMAC利用几何约束与多视图重建Transformer优化外参，FUSE则通过置信度加权和自适应空间哈希完成融合，且二者相互增强——精确位姿提升融合精度，置信感知融合修正标定偏差。在公共数据集和真实相机系统上的实验验证，FUSE-Flow在视觉效果、动态稳定性和可扩展性上均优于主流实时重建方法，为大规模实时三维重建提供了实用方案。<br>
◆ 解耦设计：将标定与点云融合拆分为独立模块，避免冲突的优化目标，实现针对性改进。<br>
◆ 几何对齐多视图标定（GMAC）：基于几何约束和Transformer实现稀疏视角标定，无需标定靶标、密集图像或全局BA。<br>
◆ 置信引导无状态融合（FUSE）：结合置信度权重与自适应空间哈希，确保线性时间与内存开销，且支持实时运行。<br>
◆ 双向增强机制：精确位姿提升融合准确性，同时置信度感知融合反向校正标定偏差，形成自优化闭环。</p></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01590">Effective Multi-sensor Conditioning for Street-view Novel-view Synthesis</a><p>本文提出StreetNVS视频扩散框架，解决现有街景新视角合成方法未充分利用多传感器信号导致偏离轨迹时画质下降的问题。该方法将稀疏激光雷达的精确度量几何、环视图像的密集外观与相机位姿进行有效融合。<br>
◆基于相对光线级位置编码的参考增强相机注意力模块，实现对上述三种信号的联合条件化处理。<br>
◆两阶段课程训练策略，通过逐步增加激光雷达稀疏度来提升模型鲁棒性。<br>
在Waymo数据集上，该框架在稀疏激光雷达条件下大幅超越现有基线，媲美使用十至百倍密集点云的方法，并能合成升降或旋转等极端偏离轨迹的连贯视频。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31019">Ground Plane-Aided Extrinsic Calibration of Inertial and RGB-D Sensors for Uncrewed Aerial Vehicles</a><details><summary>摘要</summary>◆本文提出了一种面向无人机IMU与RGB-D相机的无标靶外参标定方法，避免依赖棋盘格、专用设备和初始参数估计。<br>
◆方法利用深度学习进行地面分割，从RGB-D深度图中提取地面点并估计其法向量。<br>
◆核心创新是将地面法向量与加速度计测得的重力方向相结合，在鲁棒估计框架下求解传感器外参。<br>
◆该方法特别适合无人机在自然环境中的快速部署与在线/离线标定需求。<br>
◆实验表明，其性能优于MATLAB工具箱，并在无需棋盘格目标的情况下接近Kalibr的标定效果。</details></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29333">HiReFF: High-Resolution Feedforward Human Reconstruction from Uncalibrated Sparse-View Video</a> · <a href="https://iridescentjiang.github.io/HiReFF">代码</a><details><summary>摘要</summary>◆ HiReFF提出面向未标定稀疏视角视频的前馈式人体重建框架，可从四个相隔90°视角实现2K、360°动态人体视频重建。<br>
◆ 它将任务分解为稀疏视频前景3D Gaussian重建和高效高分辨率合成，避免传统逐场景优化或依赖相机标定。<br>
◆ 提出Scale-synchronized Camera Calibration，在多视角监督中同步尺度，缓解未标定输入带来的尺度歧义。<br>
◆ 提出Gaussian-wise Foreground Masking，通过调制每个Gaussian参数获得更干净的前景重建并抑制背景干扰。<br>
◆ 提出High-resolution Side-tuning，在主干保持0.5K计算量的同时实现低开销2K渲染，并显著优于现有方法。</details></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28555">Robotic Arm-Based Spectral Sensing for Strawberry Positioning and Non-Destructive Sweetness Measurement</a><details><summary>摘要</summary>◆提出了一套基于机械臂的草莓光谱感知系统，实现草莓检测、定位、接近与无损甜度估计的闭环集成。<br>
◆系统结合YOLOv11s实时检测、RGB-ToF标定和掩膜-深度对齐，提升了果实三维定位的几何一致性。<br>
◆设计了定制化eye-in-hand手眼标定流程，将目标从相机坐标可靠转换到机器人基坐标，支撑稳定操作。<br>
◆采用路点搜索与增量式闭环接近策略，使传感器能够自动到达适合甜度测量的工作距离。<br>
◆实验达到88.10%的端到端成功率，检测成功率95.24%，目标被检测后的接近成功率为100%，验证了系统可行性。<br>
◆论文还指出当前主要瓶颈在复杂深度和反射条件下的有效感测区域提取，并为未来引入学习型策略提供了可扩展基线。</details></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27892">Co-Optimization of Analog Kolmogorov-Arnold Networks for Low-Power Function Approximation in Flexible Electronics</a><details><summary>摘要</summary>◆提出模拟Kolmogorov-Arnold网络（AKANs），面向柔性电子中的低功耗多变量函数近似，适用于可穿戴与IoT传感端计算。<br>
◆通过硬件-软件协同优化，将电路级非理想误差纳入训练过程，使模型在实际模拟硬件偏差下仍保持较高精度。<br>
◆设计了软件与硬件双层剪枝方法，在减少样条参数和电路资源的同时降低面积与功耗。<br>
◆实验表明，剪枝不仅压缩硬件开销，还能通过正则化效应提升函数近似精度。<br>
◆在多个基准任务上实现最高55%面积节省和50%功耗降低，平均节省近30%，证明AKANs具备通用性和实用价值。</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.25646">Calousel: Extrinsic Calibration of Non-overlapping Multi-camera Systems from Pure Rotation</a><details><summary>摘要</summary>◆论文提出Calousel，用纯旋转运动实现非重叠视场多相机外参标定，只需一块静态标定板，降低了传统大靶标或多靶标预先测量的部署成本。<br>
◆其核心思想是让各相机在不同时间依次观测同一标定板，并通过共享几何参考把这些非同步观测统一起来。<br>
◆方法引入潜在转台坐标系，并在SE(3)上构建三维误差的全局优化模型，以联合估计多相机外参。<br>
◆相比常见运动标定方法，该方案缓解了漂移误差、尺度不确定性和运动退化等问题。<br>
◆实验在受控相机架和真实车辆异构相机平台上验证，表明其在非理想旋转条件下仍具备较高精度和现场部署实用性。</details></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23296">IOI: Decoupling Kinematics and Physics for Interactive World Models</a><details><summary>摘要</summary>◆ IOI提出一种混合式交互世界模型，将解析运动学先验与学习到的物理动态解耦结合，提升控制对齐和视觉物理合理性。<br>
◆ 它由动作序列显式计算正向运动学轨迹，避免纯数据驱动方法常见的时空漂移。<br>
◆ 论文将轨迹渲染为前、侧、顶三视角正交投影，无需外参标定，并通过多视角运动学聚合与注入模块引导视频生成。<br>
◆ 这种设计让生成器专注建模随机物理交互，而确定性运动由运动学先验保证，形成解析仿真与世界模型的协同。<br>
◆ 在RoboTwin和真实平台实验中，IOI实现了SOTA仿真效果、OOD零样本泛化，并可作为可靠策略评估器和合成数据来源。</details></td></tr>
<tr><td>2026.06.19</td><td><a href="https://arxiv.org/pdf/2606.21669">Online Learning of Robust Legged Odometry with Minimal Exteroceptive Supervision</a><details><summary>摘要</summary>◆提出一种即插即用的腿式里程计框架，无需显式外感-本体传感器标定，也不依赖平台特定运动学模型。<br>
◆利用成熟外感运动估计管线作为连续弱监督信号，在线训练仅基于本体感知数据的速度神经网络。<br>
◆将学习到的本体速度、可用外感速度与IMU通过Invariant EKF融合，提高状态估计稳定性与一致性。<br>
◆当视觉/激光等外感在退化环境中失效时，系统可自动切换到学习的本体模型，实现鲁棒连续里程计。<br>
◆在不同四足机器人上验证了方法的平台无关性和快速部署能力，展示其在复杂场景下的可靠运动估计效果。</details></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20103">Geometry-Preserving in 3D Gaussian Splatting for LiDAR-Camera Extrinsic Calibration</a><details><summary>摘要</summary>◆ 论文针对无标靶LiDAR-相机外参标定中跨模态特征不足的问题，利用3D Gaussian Splatting构建可微的几何代理以支持外参优化。<br>
◆ 作者指出现有3DGS方法过度追求图像渲染质量，容易使高斯空间结构偏离真实LiDAR几何，从而影响标定精度。<br>
◆ 提出通过聚合多视角LiDAR观测生成稠密深度监督，增强高斯代理对真实度量几何的保持能力。<br>
◆ 设计了阻断光度梯度更新高斯空间参数的机制，避免视觉重建目标破坏LiDAR几何结构。<br>
◆ 在公开自动驾驶数据集上的实验表明，该方法在无标靶标定精度上稳定优于现有方法。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.15010">LV-Calib: LiDAR-Camera Extrinsic Calibration with Boundary-Response Modeling</a><details><summary>摘要</summary>LV-Calib提出了一种基于可打印平面标定板的激光雷达-相机外参标定框架，将视觉基准标记和圆形反射率边界作为共享观测载体。方法自动裁剪背景点、估计标定板平面，并通过强度与几何约束迭代精化激光雷达侧三维特征点。<br>
◆ 创新点1：提出基于可打印平面标的共享观测载体，融合视觉基准标记的索引测量与圆形反射率边界的激光雷达结构特征。<br>
◆ 创新点2：针对有限光斑和黑白反射率不连续处的混合强度回波，显式建模并精化加宽失真的过渡带，准确提取边界特征点。<br>
◆ 创新点3：构建加权重投影一致的外参优化，将图像观测保留在重投影域，激光雷达特征残差按精化置信度加权。<br>
◆ 创新点4：利用估计的过渡带和位姿对边界重叠样本进行偏航-俯仰-距离残差统计，实现激光雷达边界响应的定量标定。实验表明该方法达到亚像素重投影精度、毫米级激光雷达特征一致性，并提升里程计性能。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14619">StereoGeo: an end-to-end stereo camera calibration method</a> · <a href="https://github.com/meddourimane/StereoGeo-dataset">代码</a><details><summary>摘要</summary>本文提出了StereoGeo，一种基于端到端网络的立体相机标定方法。该方法能够同时估计左右相机的焦距与重力方向，以及它们之间的相对外参变换。<br>
◆突破了现有方法依赖标定板或结构化环境的限制，无需多视角设置即可完成双目标定。<br>
◆打破了传统方法仅局限于单目内参或外参估计的不足，实现了双目内外参的联合估计。<br>
◆扩展了GeoCalib算法，将深度神经网络特征提取与可微优化器进行有效整合。<br>
实验证明该方法在内参标定上极具竞争力，在外参估计上更超越了现有限于单目的方法。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.13127">Fully Distributed Multi-View 3D Tracking in Real-Time</a><details><summary>摘要</summary>本文提出MV3DT,一个面向重叠视野多摄像头网络的全分布式实时三维多目标跟踪框架。该方法摒弃传统集中式融合架构,通过点对点协同实现身份传播与遮挡恢复,有效解决了集中式方法在大规模部署时的计算瓶颈问题。在WILDTRACK数据集上达到94.3%的IDF1和93.3%的MOTA,性能与最先进的集中式方法相当,同时在100个摄像头规模下仍能保持30 FPS的实时性能,摄像头间延迟低于10毫秒,通信开销仅为2.2%。此外,该方法无需场景特定训练,仅依赖摄像头标定即可零样本部署于新环境。<br>
核心创新点如下:<br>
◆ 首次提出完全分布式的多视角三维跟踪架构,通过点对点协调机制取代中心节点聚合,从根本上消除了集中式方法的计算瓶颈。<br>
◆ 设计了轻量级模块化流水线,在每个摄像头节点本地执行单目三维感知、分布式多视图关联与协同融合,通过轻量消息传递实现跨节点协作。<br>
◆ 实现卓越的可扩展性,在100摄像头规模下维持30 FPS实时性能,通信开销仅2.2%,显著优于集中式方案。<br>
◆ 采用零样本运行模式,仅依赖摄像头标定信息,无需任何场景特定的训练或学习,可直接部署到新环境。<br>
◆ 在WILDTRACK基准上取得与集中式SOTA方法相竞争的精度,验证了分布式架构在保持高精度的同时具备规模化部署的实用价值。</details></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.08765">RGB-S: Image-Aligned Tactile Saliency for Robust Dexterous Manipulation</a><details><summary>摘要</summary>本文提出RGB-S框架，旨在解决机器人灵巧操作中视觉遮挡下稀疏触觉与密集视觉难以对齐的问题。与隐式学习跨模态对应的方法不同，该框架通过将物理接触显式锚定在图像域中来提升空间推理能力。<br>
◆利用机器人正运动学与相机校准，将触觉传感器位置直接投影到RGB图像平面，实现跨模态空间对齐。<br>
◆渲染受力调制的高斯显著图，有效建模由运动学与校准误差带来的空间不确定性。<br>
◆采用零初始化条件架构整合二维空间锚点，将物理接触先验注入视觉主干网络，同时保留预训练视觉表征。<br>
在严重视觉遮挡的仿真与真实灵巧操作任务评估中，该方法展现出更强的抗遮挡鲁棒性，真实世界实验成功率较最强隐式基线提升了26.7个百分点。</details></td></tr>
<tr><td>2026.06.07</td><td><a href="https://arxiv.org/pdf/2606.08666">Language as a Sensor: Calibrated Spatial Belief Estimation in 3D Scenes from Natural Language</a><details><summary>摘要</summary>该论文提出将自然语言作为一种新型传感器，以解决机器人视场外3D空间推理与多传感器融合的难题。<br>
◆提出语言传感器模型LSM，将语言描述及场景图上下文映射为多模态空间分布，通过混合权重编码指代歧义，分量协方差编码空间不确定性。<br>
◆提出概率建图框架VL-Map，将语言预测视为随机观测，并与机载感知在统一的置信度地图中进行深度融合。<br>
实验证明，LSM是唯一能够保持协方差估计处于校准状态的语言预测器。<br>
将LSM融合进VL-Map后，系统对目标物体位置的预测更加准确，真值目标上的概率质量比最强基线高出约70%。</details></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.08205">Empowering Feed-Forward Reconstruction Models with Metric Scale via Satellite Images</a><details><summary>摘要</summary>本文针对前馈三维重建模型只能恢复未知全局尺度几何的问题，提出了一种利用卫星图像作为全局度量参考的框架，无需依赖大规模度量标注或精确相机标定，即可解决尺度模糊问题。给定粗略的相机位姿，方法检索对应的局部卫星图像块，并通过双向跨视图交互机制将其与前馈重建主干网络进行深度融合。模型通过强制重建场景与卫星参考之间的一致性，同时推断绝对尺度、细化场景几何，并在度量坐标系下估计相机位姿。在KITTI、nuScenes和Oxford RobotCar上的实验表明，该方法在度量深度估计、多视角点云重建和跨视图相机定位任务上均取得一致提升，且在不同数据集和地理区域间保持了良好的泛化能力。<br>
◆ 利用易获取的卫星图像作为全局度量参考，摆脱对大规模度量标注和精确相机标定的依赖，降低了度量重建的实际应用门槛。<br>
◆ 设计双向跨视图交互机制，将卫星参考与前馈重建主干网络深度融合，实现尺度推断、几何细化与相机定位的联合优化。<br>
◆ 在多个自动驾驶基准数据集上验证了方法在度量深度、点云重建及跨视图定位任务中的有效性，并展现出跨数据集与跨地理区域的强泛化能力。</details></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.08154">SynthICL: Scalable In-context Imitation Learning with Synthetic Data</a><details><summary>摘要</summary>SynthICL提出了一种可扩展的上下文模仿学习框架，仅使用纯RGB合成数据训练机器人策略，无需深度传感、相机标定和真实世界数据，显著简化了数据采集流程。该方法构建了一套高保真合成数据生成管线，并基于此训练了一个流匹配（flow-matching）Transformer策略。<br>
在16个未见过的真实世界操作任务上，仅需测试时提供一条演示，SynthICL就达到了79%的平均成功率，超越了现有方法。此外，模型还通过预测下一子目标图像来增强视觉定位的精确控制能力。<br>
核心创新点如下：<br>
◆ 完全基于RGB合成数据训练上下文模仿学习策略，避免对深度信息和真实数据的依赖，大幅提升可扩展性<br>
◆ 构建高保真合成数据生成管线，为策略训练提供多样化且质量可控的任务演示<br>
◆ 采用流匹配Transformer作为策略架构，有效建模多模态动作分布<br>
◆ 引入子目标图像预测机制，使策略具备视觉前瞻能力，从而实现更精准的操作控制<br>
◆ 在仅提供一条演示的少样本设置下，于多个真实世界任务中取得领先性能，验证了合成数据训练策略向真实场景迁移的有效性...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.02274">Dexterity-BEV: Aligning 3D World and Actions for Generalizable Robot Policies Learning</a> · <a href="https://hnuzhy.github.io/projects/Dex-BEV">代码</a><details><summary>摘要</summary>本文针对端到端操作策略依赖2D输入且缺乏跨机器人和相机的3D空间对齐的局限性，提出了Dexterity-BEV方法。<br>
◆提出对齐顶点图与顶点频谱，利用相机标定和可选深度将2D视觉提升为像素级3D表示，融合了3D感知与2D大模型的泛化优势。<br>
◆提出将操作策略的输入输出对齐至共享坐标系，并创新性地构建鸟瞰图图像，生成对相机位姿变化鲁棒的视角不变表示。<br>
◆开发了全面的数据处理管线以实现大规模对齐，并引入了针对跨多种机器人、人类操作员和数据集轨迹的全新时间对齐方案。<br>
这些贡献共同缓解了输入输出的时空不对齐问题，显著提升了真实世界机器人操作的连贯性与泛化能力。</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.23699">A Geometry-Informed Computer Vision Method for Detecting and Examining Overtaking Vehicles From A Bicycle</a><details><summary>摘要</summary>该论文针对超车事件人工标注瓶颈，提出基于单目视频与几何约束的自动检测流水线，无需多传感器配置或相机标定。系统融合RT-DETR目标检测与ByteTrack多目标跟踪，通过基于透视投影原理的三阶段几何验证模块（方位角趋势、视尺寸增长、空间确认）滤除误检。在315个真实城市超车事件中取得97.8%召回率且零假阳性，平均提前2.44秒识别超车意图，84.1%超过1.5秒人类反应阈值。免标定横向距离估计方法在96个事件中达到13-14厘米误差，并发现33.3%的车辆横向通过距离低于5英尺法定阈值。<br>
◆ 基于单目视频与几何约束的自动超车事件检测框架，摆脱多传感器与标定依赖<br>
◆ RT-DETR检测与ByteTrack跟踪结合三阶段透视投影几何验证，显著降低误检<br>
◆ 基于边界框几何特征的免标定横向距离估计方法，实现厘米级测量精度...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04992">Multi-Camera AR Guidance System for Surgical Instrument Handling and Assembly: Investigating Workload and Efficiency</a><details><summary>摘要</summary>本文提出了一种用于手术器械处理与装配的多摄像头增强现实引导系统，旨在降低洗手护士的认知需求并提升操作效率。模拟手术的用户研究表明，该系统显著降低了护士的感知工作负荷，将任务完成时间缩短了21.3%，尤其使不熟悉器械的护士获益。<br>
◆提出了无需额外标记的多摄像头6D位姿估计与头戴式显示器原位可视化相结合的手术引导方案。<br>
◆采用纯合成数据训练6D位姿估计网络，利用已知物体实现连续相机校准，提升了算法的泛化能力与真实世界适用性。<br>
◆设计了原位工具提示定位与逐步装配动画，并创新性结合凝视选择与脚踏板实现步进切换，满足术中无菌交互需求。</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04376">FUSE-Flow: A Decoupled Framework for Calibration and Stateless Real-Time Multi-View Point Cloud Fusion</a><details><summary>摘要</summary>本文提出FUSE-Flow，一个将标定与实时多视角点云融合解耦的框架，解决了传统方法中二者紧密耦合导致的波动重建结果、累积误差和扩展性差的问题。核心贡献在于通过GMAC和FUSE两个协同模块，实现了无需标定板、密集图像或全局光束法平差的稀疏视角精确标定，以及线性时间内存消耗的无状态融合。框架中GMAC利用几何约束与多视图重建Transformer优化外参，FUSE则通过置信度加权和自适应空间哈希完成融合，且二者相互增强——精确位姿提升融合精度，置信感知融合修正标定偏差。在公共数据集和真实相机系统上的实验验证，FUSE-Flow在视觉效果、动态稳定性和可扩展性上均优于主流实时重建方法，为大规模实时三维重建提供了实用方案。<br>
◆ 解耦设计：将标定与点云融合拆分为独立模块，避免冲突的优化目标，实现针对性改进。<br>
◆ 几何对齐多视图标定（GMAC）：基于几何约束和Transformer实现稀疏视角标定，无需标定靶标、密集图像或全局BA。<br>
◆ 置信引导无状态融合（FUSE）：结合置信度权重与自适应空间哈希，确保线性时间与内存开销，且支持实时运行。<br>
◆ 双向增强机制：精确位姿提升融合准确性，同时置信度感知融合反向校正标定偏差，形成自优化闭环。</details></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01590">Effective Multi-sensor Conditioning for Street-view Novel-view Synthesis</a><details><summary>摘要</summary>本文提出StreetNVS视频扩散框架，解决现有街景新视角合成方法未充分利用多传感器信号导致偏离轨迹时画质下降的问题。该方法将稀疏激光雷达的精确度量几何、环视图像的密集外观与相机位姿进行有效融合。<br>
◆基于相对光线级位置编码的参考增强相机注意力模块，实现对上述三种信号的联合条件化处理。<br>
◆两阶段课程训练策略，通过逐步增加激光雷达稀疏度来提升模型鲁棒性。<br>
在Waymo数据集上，该框架在稀疏激光雷达条件下大幅超越现有基线，媲美使用十至百倍密集点云的方法，并能合成升降或旋转等极端偏离轨迹的连贯视频。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-05">2026-05 · 11 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 11 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31576">Joint Multi-Camera LiDAR Extrinsic Calibration via Learned Pairwise Initialization and Geometric Refinement</a><p>现有基于学习的相机与激光雷达标定方法通常独立处理各对数据，忽视了多相机平台的刚体几何耦合，导致系统层面不一致。<br>
◆提出了一种联合多相机激光雷达外参标定的两阶段框架，克服了独立估计导致的系统性不一致问题。<br>
◆结合深度学习匹配与几何优化，先利用CMRNext独立生成各相机的初始外参及密集2D-3D对应关系，再通过多帧光束法平差进行联合优化。<br>
◆在优化阶段引入重投影、单相机先验及相对位姿先验约束，成功将局部成对预测转化为全局一致的标定结果。<br>
实验表明该方法提升了单相机精度和相机间一致性，在KITTI数据集上实现了0.89厘米的平移误差。<br>
在域外Walkley数据集上，该方法将平移误差从108.6厘米大幅降至3.1厘米，验证了显式多相机耦合在单相机预测不可靠时的巨大优势。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28812">Beyond Binary: Sim-to-Real Dexterous Manipulation with Physics-Grounded Contact Representation</a><p>该论文针对接触密集型操作中触觉信号因仿真到现实差距难以有效迁移的问题，提出了一种基于物理原理的触觉表示方法。<br>
◆提出基于物理原理的压力中心触觉表示法，既保留了密集的接触信息，又对仿真到现实迁移保持鲁棒性。<br>
◆提出基于可微动力学的传感器校准方案，无需真实力测量即可估计触觉单元朝向以支持该表示。<br>
◆在多指手的插孔和平衡球等盲态任务中实现零样本仿真到现实迁移，性能显著优于二值接触和原始触觉基线。<br>
◆分析表明，基于该表示的策略能将物体质量等任务相关物理属性作为控制的涌现副产品进行编码。</p></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23580">Calibration-Informative Region Selection for Online LiDAR--Camera Calibration in Agricultural Environments</a><p>本文提出了一种基于支撑图的在线激光雷达-相机多模态标定方法，旨在识别真正约束外参的观测并剔除噪声。该方法将标定过程解耦为初始标定、跨模态残差提取、支撑图估计和支撑感知优化四个功能模块，并基于无目标方法MDPCalib和CMRNext实现了具体应用。<br>
◆提出密集标定支撑图，通过聚合对齐观测的跨模态一致性，突出标定证据持续可靠的空间区域。<br>
◆揭示标定证据在空间和语义上的非均匀性，证明了特定语义区域能提供比其他区域更强的标定线索。<br>
◆引入支撑感知优化机制，通过筛选标定信息丰富的区域进行精化，在KITTI数据集上有效提升了平移精度。</p></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23397">Joint Target-Less Intrinsic and Extrinsic Camera-LiDAR Calibration using Deep Point Correspondences</a><p>本文提出了首个完全无标定靶的联合标定框架，利用深度像素-点对应关系同时估计包含径向切向畸变的相机内参和相机-激光雷达外参。<br>
◆通过运动恢复结构实现相机内参的自动初始化。<br>
◆将相机与激光雷达的匹配推广至包含畸变的未知内参原始图像。<br>
◆将对应关系估计与内参和外参的联合非线性优化进行紧耦合。<br>
在KITTI数据集上的实验表明，该联合标定方法不仅有效恢复了精确的相机内参，还进一步提升了外参的标定精度。</p></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.14615">CalibAnyView: Beyond Single-View Camera Calibration in the Wild</a><p>CalibAnyView针对传统相机标定受限于受控环境及现有单视图学习法缺乏跨视图几何一致性的问题，提出一种支持任意输入视图数量的统一标定框架。<br>
◆构建了涵盖多相机模型、动态场景、真实运动轨迹与异构畸变的大规模多视图视频数据集。<br>
◆开发多视图Transformer预测密集透视场，并融入几何优化框架以联合估计相机内参和重力方向。<br>
◆通过显式建模跨视图几何一致性，突破了单视图限制，实现了对任意数量输入视图的支持。<br>
实验表明，该方法在单视图下鲁棒性强，多视图下性能更优，全面超越现有技术，为野外3D重建与机器人感知提供了可靠基础。</p></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13208">Calibration-Free Gas Source Localization with Mobile Robots: Source Term Estimation Based on Concentration Measurement Ranking</a><p>本文针对移动机器人使用低成本气体传感器时因环境干扰和非线性响应导致需频繁校准的问题，提出了一种免校准的气体源定位方法。<br>
◆提出基于浓度测量相对排名的新型特征提取算法，利用动态积累数据集中测量值的相对排序替代绝对浓度。<br>
◆通过比较收集数据与物理扩散模型之间的排名差异，估算整个环境中气体源位置的概率分布。<br>
◆该方法彻底消除了对气体传感器进行频繁校准的依赖，有效克服了传感器非线性响应和环境因素的干扰。<br>
高保真仿真和物理实验均表明，即使在使用未校准传感器的情况下，该方法也能保持一致的定位精度。<br>
这使得该技术在实际危险环境的应急响应与部署中具有极高的适用性和应用前景。</p></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.11900">Mobile Traffic Camera Calibration from Road Geometry for UAV-Based Traffic Surveillance</a><p>本文提出了一种轻量级流水线，将单目倾斜无人机交通视频转换为局部度量俯视图表示，从而实现车辆方向、速度、航向和动态3D立方体的估计。<br>
◆利用可见的道路几何特征计算图像坐标到度量地面坐标的单应性矩阵，避免了复杂的传感器标定。<br>
◆通过估计车辆与地面的接触点，将观测结果投影至俯视图，直接从单目视频中提取车辆运动学和三维几何信息。<br>
◆在UAVDT数据集上验证了该方法的有效性，为可部署的无人机交通摄像头及未来实时交通数字孪生系统奠定了实用基础。<br>
实验也指出了远场车辆对单应性误差敏感及单平面假设的局限性，表明目前手动验证仍比全自动标定更可靠。</p></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.09989">StereoPolicy: Improving Robotic Manipulation Policies via Stereo Perception</a><p>该论文针对单目视觉在机器人操作中缺乏可靠深度线索和空间感知的问题，提出了StereoPolicy框架以增强几何推理能力。<br>
◆提出直接利用同步双目图像对增强几何推理的框架，无需显式3D重建或相机标定。<br>
◆采用预训练2D视觉编码器独立处理图像，并通过立体视觉Transformer融合表征，隐式捕捉空间对应和视差线索。<br>
◆该框架可无缝集成基于扩散的策略和视觉-语言-动作策略，具有极强的兼容性。<br>
实验表明，该方法在多个仿真基准及真实机器人桌面与双手操作任务中，均一致优于RGB、RGB-D和点云等基线方法。<br>
该研究证实了双目视觉是连接2D预训练表征与3D几何理解的可扩展且鲁棒的模态。</p></td></tr>
<tr><td>2026.05.10</td><td><a href="https://arxiv.org/pdf/2605.09677">VFM-SDM: A vision foundation model-based framework for training-free, marker-free, and calibration-free structural displacement measurement</a><p>◆提出VFM-SDM框架，将视觉基础模型用于结构位移测量，实现无需任务特定训练、无需布设标记、无需人工相机标定的非接触式部署。<br>
◆框架结合VFM推断的相机参数估计与点跟踪，并通过三角测量重建结构多方向位移。<br>
◆引入结构几何约束，抑制不符合物理规律的偏差，提升位移估计的一致性与鲁棒性。<br>
◆构建了服役人行桥多模态现场数据集，并提出统一基准测试流程，增强方法评估的可复现性。<br>
◆实验结果显示其在竖向和横向位移上具有较低幅值误差、较高时间相关性和较小峰峰值误差，证明了真实场景下的应用潜力。</p></td></tr>
<tr><td>2026.05.06</td><td><a href="https://arxiv.org/pdf/2605.04809">Optimal Uncertainty-Aware Calibration for the AX=YB Problem</a><p>◆论文提出了一个面向AX=YB手眼标定问题的通用优化框架，能够同时求解并更新相关标定参数。<br>
◆方法基于李代数构建迭代算法，在优化过程中严格保持旋转和平移等结构约束，避免传统方法中约束破坏的问题。<br>
◆相比传统分步求解，该方法支持参数同步更新，并能获得近似全局最优解，提高了标定稳定性。<br>
◆针对真实工业场景中数据不确定性难以精确建模的问题，论文不直接建立噪声模型，而是引入相对不确定性度量来动态调整优化过程。<br>
◆论文还设计了有效的初值生成策略，以提升收敛效率、整体稳定性和估计精度。<br>
◆仿真和真实实验表明，该方法在高不确定性数据下显著优于现有方法，合成数据中精度至少提升67%。</p></td></tr>
<tr><td>2026.05.02</td><td><a href="https://arxiv.org/pdf/2605.01234">TT4D: A Pipeline and Dataset for Table Tennis 4D Reconstruction From Monocular Videos</a><p>本文提出了TT4D，这是一个大规模高保真的乒乓球4D重建数据集，包含逾140小时的单双打比赛视频及多模态标注。<br>
◆提出先提升后分割的全新重建流水线，通过学习型网络先将未分割的2D轨迹提升至3D再进行时间分割，解决了传统2D分割在遮挡和多视角下易失效的问题。<br>
◆设计的学习型提升网络具备推断球体旋转、处理不可靠检测以及在高遮挡下成功重建轨迹的能力。<br>
这种核心设计使该流水线成为目前唯一能从通用视角单目广播视频中重建乒乓球比赛的方法。<br>
通过球拍撞击时的姿态与速度估计及训练对抗回合生成模型两项下游任务，验证了该数据集的高保真度。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31576">Joint Multi-Camera LiDAR Extrinsic Calibration via Learned Pairwise Initialization and Geometric Refinement</a><details><summary>摘要</summary>现有基于学习的相机与激光雷达标定方法通常独立处理各对数据，忽视了多相机平台的刚体几何耦合，导致系统层面不一致。<br>
◆提出了一种联合多相机激光雷达外参标定的两阶段框架，克服了独立估计导致的系统性不一致问题。<br>
◆结合深度学习匹配与几何优化，先利用CMRNext独立生成各相机的初始外参及密集2D-3D对应关系，再通过多帧光束法平差进行联合优化。<br>
◆在优化阶段引入重投影、单相机先验及相对位姿先验约束，成功将局部成对预测转化为全局一致的标定结果。<br>
实验表明该方法提升了单相机精度和相机间一致性，在KITTI数据集上实现了0.89厘米的平移误差。<br>
在域外Walkley数据集上，该方法将平移误差从108.6厘米大幅降至3.1厘米，验证了显式多相机耦合在单相机预测不可靠时的巨大优势。</details></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28812">Beyond Binary: Sim-to-Real Dexterous Manipulation with Physics-Grounded Contact Representation</a><details><summary>摘要</summary>该论文针对接触密集型操作中触觉信号因仿真到现实差距难以有效迁移的问题，提出了一种基于物理原理的触觉表示方法。<br>
◆提出基于物理原理的压力中心触觉表示法，既保留了密集的接触信息，又对仿真到现实迁移保持鲁棒性。<br>
◆提出基于可微动力学的传感器校准方案，无需真实力测量即可估计触觉单元朝向以支持该表示。<br>
◆在多指手的插孔和平衡球等盲态任务中实现零样本仿真到现实迁移，性能显著优于二值接触和原始触觉基线。<br>
◆分析表明，基于该表示的策略能将物体质量等任务相关物理属性作为控制的涌现副产品进行编码。</details></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23580">Calibration-Informative Region Selection for Online LiDAR--Camera Calibration in Agricultural Environments</a><details><summary>摘要</summary>本文提出了一种基于支撑图的在线激光雷达-相机多模态标定方法，旨在识别真正约束外参的观测并剔除噪声。该方法将标定过程解耦为初始标定、跨模态残差提取、支撑图估计和支撑感知优化四个功能模块，并基于无目标方法MDPCalib和CMRNext实现了具体应用。<br>
◆提出密集标定支撑图，通过聚合对齐观测的跨模态一致性，突出标定证据持续可靠的空间区域。<br>
◆揭示标定证据在空间和语义上的非均匀性，证明了特定语义区域能提供比其他区域更强的标定线索。<br>
◆引入支撑感知优化机制，通过筛选标定信息丰富的区域进行精化，在KITTI数据集上有效提升了平移精度。</details></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23397">Joint Target-Less Intrinsic and Extrinsic Camera-LiDAR Calibration using Deep Point Correspondences</a><details><summary>摘要</summary>本文提出了首个完全无标定靶的联合标定框架，利用深度像素-点对应关系同时估计包含径向切向畸变的相机内参和相机-激光雷达外参。<br>
◆通过运动恢复结构实现相机内参的自动初始化。<br>
◆将相机与激光雷达的匹配推广至包含畸变的未知内参原始图像。<br>
◆将对应关系估计与内参和外参的联合非线性优化进行紧耦合。<br>
在KITTI数据集上的实验表明，该联合标定方法不仅有效恢复了精确的相机内参，还进一步提升了外参的标定精度。</details></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.14615">CalibAnyView: Beyond Single-View Camera Calibration in the Wild</a><details><summary>摘要</summary>CalibAnyView针对传统相机标定受限于受控环境及现有单视图学习法缺乏跨视图几何一致性的问题，提出一种支持任意输入视图数量的统一标定框架。<br>
◆构建了涵盖多相机模型、动态场景、真实运动轨迹与异构畸变的大规模多视图视频数据集。<br>
◆开发多视图Transformer预测密集透视场，并融入几何优化框架以联合估计相机内参和重力方向。<br>
◆通过显式建模跨视图几何一致性，突破了单视图限制，实现了对任意数量输入视图的支持。<br>
实验表明，该方法在单视图下鲁棒性强，多视图下性能更优，全面超越现有技术，为野外3D重建与机器人感知提供了可靠基础。</details></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13208">Calibration-Free Gas Source Localization with Mobile Robots: Source Term Estimation Based on Concentration Measurement Ranking</a><details><summary>摘要</summary>本文针对移动机器人使用低成本气体传感器时因环境干扰和非线性响应导致需频繁校准的问题，提出了一种免校准的气体源定位方法。<br>
◆提出基于浓度测量相对排名的新型特征提取算法，利用动态积累数据集中测量值的相对排序替代绝对浓度。<br>
◆通过比较收集数据与物理扩散模型之间的排名差异，估算整个环境中气体源位置的概率分布。<br>
◆该方法彻底消除了对气体传感器进行频繁校准的依赖，有效克服了传感器非线性响应和环境因素的干扰。<br>
高保真仿真和物理实验均表明，即使在使用未校准传感器的情况下，该方法也能保持一致的定位精度。<br>
这使得该技术在实际危险环境的应急响应与部署中具有极高的适用性和应用前景。</details></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.11900">Mobile Traffic Camera Calibration from Road Geometry for UAV-Based Traffic Surveillance</a><details><summary>摘要</summary>本文提出了一种轻量级流水线，将单目倾斜无人机交通视频转换为局部度量俯视图表示，从而实现车辆方向、速度、航向和动态3D立方体的估计。<br>
◆利用可见的道路几何特征计算图像坐标到度量地面坐标的单应性矩阵，避免了复杂的传感器标定。<br>
◆通过估计车辆与地面的接触点，将观测结果投影至俯视图，直接从单目视频中提取车辆运动学和三维几何信息。<br>
◆在UAVDT数据集上验证了该方法的有效性，为可部署的无人机交通摄像头及未来实时交通数字孪生系统奠定了实用基础。<br>
实验也指出了远场车辆对单应性误差敏感及单平面假设的局限性，表明目前手动验证仍比全自动标定更可靠。</details></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.09989">StereoPolicy: Improving Robotic Manipulation Policies via Stereo Perception</a><details><summary>摘要</summary>该论文针对单目视觉在机器人操作中缺乏可靠深度线索和空间感知的问题，提出了StereoPolicy框架以增强几何推理能力。<br>
◆提出直接利用同步双目图像对增强几何推理的框架，无需显式3D重建或相机标定。<br>
◆采用预训练2D视觉编码器独立处理图像，并通过立体视觉Transformer融合表征，隐式捕捉空间对应和视差线索。<br>
◆该框架可无缝集成基于扩散的策略和视觉-语言-动作策略，具有极强的兼容性。<br>
实验表明，该方法在多个仿真基准及真实机器人桌面与双手操作任务中，均一致优于RGB、RGB-D和点云等基线方法。<br>
该研究证实了双目视觉是连接2D预训练表征与3D几何理解的可扩展且鲁棒的模态。</details></td></tr>
<tr><td>2026.05.10</td><td><a href="https://arxiv.org/pdf/2605.09677">VFM-SDM: A vision foundation model-based framework for training-free, marker-free, and calibration-free structural displacement measurement</a><details><summary>摘要</summary>◆提出VFM-SDM框架，将视觉基础模型用于结构位移测量，实现无需任务特定训练、无需布设标记、无需人工相机标定的非接触式部署。<br>
◆框架结合VFM推断的相机参数估计与点跟踪，并通过三角测量重建结构多方向位移。<br>
◆引入结构几何约束，抑制不符合物理规律的偏差，提升位移估计的一致性与鲁棒性。<br>
◆构建了服役人行桥多模态现场数据集，并提出统一基准测试流程，增强方法评估的可复现性。<br>
◆实验结果显示其在竖向和横向位移上具有较低幅值误差、较高时间相关性和较小峰峰值误差，证明了真实场景下的应用潜力。</details></td></tr>
<tr><td>2026.05.06</td><td><a href="https://arxiv.org/pdf/2605.04809">Optimal Uncertainty-Aware Calibration for the AX=YB Problem</a><details><summary>摘要</summary>◆论文提出了一个面向AX=YB手眼标定问题的通用优化框架，能够同时求解并更新相关标定参数。<br>
◆方法基于李代数构建迭代算法，在优化过程中严格保持旋转和平移等结构约束，避免传统方法中约束破坏的问题。<br>
◆相比传统分步求解，该方法支持参数同步更新，并能获得近似全局最优解，提高了标定稳定性。<br>
◆针对真实工业场景中数据不确定性难以精确建模的问题，论文不直接建立噪声模型，而是引入相对不确定性度量来动态调整优化过程。<br>
◆论文还设计了有效的初值生成策略，以提升收敛效率、整体稳定性和估计精度。<br>
◆仿真和真实实验表明，该方法在高不确定性数据下显著优于现有方法，合成数据中精度至少提升67%。</details></td></tr>
<tr><td>2026.05.02</td><td><a href="https://arxiv.org/pdf/2605.01234">TT4D: A Pipeline and Dataset for Table Tennis 4D Reconstruction From Monocular Videos</a><details><summary>摘要</summary>本文提出了TT4D，这是一个大规模高保真的乒乓球4D重建数据集，包含逾140小时的单双打比赛视频及多模态标注。<br>
◆提出先提升后分割的全新重建流水线，通过学习型网络先将未分割的2D轨迹提升至3D再进行时间分割，解决了传统2D分割在遮挡和多视角下易失效的问题。<br>
◆设计的学习型提升网络具备推断球体旋转、处理不可靠检测以及在高遮挡下成功重建轨迹的能力。<br>
这种核心设计使该流水线成为目前唯一能从通用视角单目广播视频中重建乒乓球比赛的方法。<br>
通过球拍撞击时的姿态与速度估计及训练对抗回合生成模型两项下游任务，验证了该数据集的高保真度。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
