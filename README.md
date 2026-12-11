# 计算机视觉领域最新论文 (2026.12.12)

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
<li><a href='#滤波一致性与过度自信'>滤波一致性与过度自信</a></li>
<li><a href='#vln'>VLN</a></li>
<li><a href='#空间智能'>空间智能</a></li>
<li><a href='#archive'>归档</a></li>
</ol>
</details>

<h2 id='slam'>SLAM</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>Quantised GBP: Information Theoretic Compression For Multi-Robot Communication<br><a href='http://arxiv.org/pdf/2612.17096'>论文</a></td><td>论文针对高斯置信传播中连续消息高度相关导致通信冗余的问题，提出一种仅依赖本地信息的在线量化方案。其核心贡献是在多机器人GBP通信中实现高效压缩，并在几乎不损失精度的前提下显著减少传输比特。
◆利用预测分布对下一条消息进行建模，使发送比特能够逐步细化消息预测。
◆引入参数白化技术，降低消息参数间的相关性，提高量化效率。
◆设计比特分配与逐比特渐进细化机制，实现对量化误差的细粒度控制。
在合成多机器人定位问题和公开二维位姿图优化数据集上，该方法相对标准GBP减少98%的传输比特，且精度损失很小。</td></tr>
<tr><td>2026-12-09</td><td>SCALE: Correcting Scale Drift with Contamination-Agnostic Loop Closure in Geometric Foundation-Model SLAM<br><a href='http://arxiv.org/pdf/2612.14392'>论文</a></td><td>本文针对几何基础模型SLAM中的尺度漂移，指出现有闭环方法因拒绝不可信闭环而在大范围重复环境中易失效，并发现假闭环存在尺度-位姿不对称性。基于该不对称性，作者提出免训练的SCALE框架：先对所有闭环候选闭式校正尺度漂移，再将污染偏差限制在有界范围。随后SCALE仅用与校正尺度一致的候选进行位姿图校正，从而在不预先过滤假闭环的情况下同时修复尺度和位姿。
◆ 揭示并利用假闭环的尺度-位姿不对称性，将尺度校正与位姿校正解耦。
◆ 提出对全部闭环候选的闭式尺度漂移校正，无需训练且具有有界污染偏差。
◆ 设计尺度一致性候选筛选与位姿图优化机制，在七个基准上取得最先进精度并唯一完成全部77个序列。</td></tr>
<tr><td>2026-12-09</td><td>MobileRUA: An Agent Framework for Household Mobile Manipulation<br><a href='http://arxiv.org/pdf/2612.14377'>论文</a></td><td>MobileRUA面向家庭移动操作中跨房间搜索与双臂操作交替的问题，提出通用机器人使用智能体框架，缓解第一视角可达性受限、推理慢难高频控制和局部视野缺失房间上下文三大障碍。
◆将单臂可达性掩码投影到头部视角，辅助站位与操作臂选择，并在线构建TSDF地图增强空间提示。
◆结合离线语言先验与目标级、运动级两层原语，在减少M-LLM查询的同时保留底层控制能力。
◆无需逐任务训练或路由，即可统一驱动搜索与操作循环。
在BEHAVIOR-1K的100项任务上，MobileRUA（GPT-6.2-sol）取得0.5485 Q-score和42.00%成功率，超过RoboHarness V2的0.4572和26.00%。
在RobotAgentBench的37项任务上取得70.5五维平均分，超过Codex/Astra 6.2的62.3。</td></tr>
<tr><td>2026-12-09</td><td>EgoMax3D: Evidence-Guided Correction of High-Uncertainty Joints for Egocentric Full-Body 3D Reconstruction<br><a href='http://arxiv.org/pdf/2612.09386'>论文</a></td><td>EgoMax3D面向头戴多视角鱼眼相机的第一视角全身三维重建，旨在解决严重自遮挡、强透视缩短及罕见姿态欠表示等难题。  
◆提出由粗到细的纠错框架，先回归全身姿态、姿态类别和逐关节不确定性，再集中修正高不确定性关节。  
◆设计姿态感知重采样以强化罕见姿态学习，并利用流匹配先验和二维关节检测、SLAM重力对齐地面进行证据引导重采样，同时用保持项保护已准确部分。  
◆构建MaxFullBody真实第一视角数据集，含289万帧、两类头戴设备、十类姿态标签、动捕SMPL-X真值及零地面SLAM。  
实验表明该方法在MaxFullBody多指标上稳定优于现有方法，并在EMHI上验证了设计有效性。</td></tr>
<tr><td>2026-12-08</td><td>Tartan*: Scaling Multimodal Perception with 100h of Radar, Thermal, and Event Data<br><a href='http://arxiv.org/pdf/2612.14077'>论文</a></td><td>本文提出Tartan*，一个109小时的多模态感知数据集，旨在推动毫米波雷达、热成像和事件相机等未充分探索传感器的大规模数据扩展研究。
◆首次将激光雷达、双目RGB、原始时域毫米波雷达、双目热成像和双目事件相机联合采集，填补了多模态组合空白。
◆采用紧凑轻量手持系统，覆盖室内、室外和越野环境及昼夜条件，包括车辆和机器人难以进入的空间。
◆为三种相机模态均提供立体图像对，并实现传感器间硬件时间同步、精确跨模态标定和高保真大规模SLAM重建。
◆数据集在环境与条件覆盖上具有多样性，可支持多模态基础模型训练、感知鲁棒性评估和跨模态学习。
总体而言，Tartan*以规模化、同步化和标定完备的数据资源，为多传感器多模态感知研究提供了重要基准与推动力。</td></tr>
<tr><td>2026-12-08</td><td>C-WARP: Confidence-Aware World-Action-Reward Prediction for Long-Range Visual Servoing on Nonholonomic Robots<br><a href='http://arxiv.org/pdf/2612.13812'>论文</a></td><td>本文提出C-WARP，一种面向非完整约束移动机器人的长距离视觉伺服方法，能在线决定何时追踪目标位姿估计、何时主动寻找更好视觉证据以及何时停止。
◆ 将目标图像定位在视觉SLAM地图中，使目标位姿估计在短暂丢失视野后仍可保留，并随新视图累积而逐步改进。
◆ 学习预测目标位姿估计落在给定距离内的概率，以置信度而非匹配数或位姿协方差判断估计是否可信并决定是否追踪。
◆ 当没有可靠估计时，利用目标图像的单目深度作为世界模型，预测候选动作的信息增益奖励并选择最具信息量的动作。
◆ 主动寻找能同时提升特征质量和降低目标位姿不确定性的位姿，突破现有方法仅关注目标位姿协方差的局限。
在两组高斯泼溅场景的1200个起止点对中，C-WARP相对基线成功率分别提升15.0和16.7个百分点，并在全机载计算的1/5比例车形机器人上完成实车验证。</td></tr>
<tr><td>2026-12-08</td><td>AERIS-SLAM: Active-Emitter Robust Infrared Structural SLAM for Extreme Low-Light Scenes<br><a href='http://arxiv.org/pdf/2612.13533'>论文</a></td><td>本文提出面向极低光场景的稀疏红外深度SLAM系统AERIS-SLAM，针对主动红外双目投影密集点阵导致特征跟踪锁定图案、误判相机无运动的问题。
◆ 采用形态学开运算抑制红外帧中的投影仪响应，削弱点阵对特征跟踪的干扰。
◆ 不跟踪投影点阵而跟踪场景边界，使特征运动重新反映相机运动。
◆ 引入相关残差与方向加权，提升低光红外条件下跟踪的可靠性。
在六个Vicon参考室内记录上，原始IR上ORB-SLAM3虽能初始化，却在7.9至26.4米路径中检测不到运动，而AERIS-SLAM可逐帧跟踪并保持极小绝对轨迹误差。
组件测试进一步表明，仅抑制投影图案并不足够，相关残差和方向加权才是可靠跟踪的关键。</td></tr>
<tr><td>2026-12-08</td><td>Journey Dataset: Connecting Scenes and Motion Along a 400km Walk<br><a href='http://arxiv.org/pdf/2612.12714'>论文</a></td><td>论文针对空间智能对场景与运动多样性、时空规模及观测—运动—场景对齐的综合需求，提出Journey大规模行人数据集。它包含103小时自中心视频、3.7万张高分辨率360度全景和430公里GPS轨迹，覆盖单一路线中城市与自然、道路内外的多样环境。
◆设计低成本轻量采集装置，实现步行采集并同步获取自中心视频与360度全景。
◆构建据称首个大规模行人数据集，将自中心视频与同步全景配对，兼具场景运动多样性和数百公里、数十小时时空覆盖。
◆设计处理管线，通过专用时间同步与空间配准对齐多传感器流，保障观测、运动与场景的时空一致性。
◆在世界模型长未见轨迹视频生成、长时地形相关SLAM评测和地理定位偏差分析中验证价值，并表明用Journey训练可降低道路与城市偏差。</td></tr>
<tr><td>2026-12-07</td><td>The Lunar Underground eXplorer (LUX) Mission Concept<br><a href='http://arxiv.org/pdf/2612.11968'>论文</a></td><td>论文针对月球与火星熔岩管洞穴的科学价值、宜居潜力和机器人探索难题，提出LUX任务概念。LUX是一种非污染、推进稳定的悬浮探测器，用于自主行星洞穴探索，并结合地面验证方法形成公里级地下探索任务架构。其核心贡献在于推动洞穴探索从坑口或表面观测走向深入月洞的持续机器人探测，并为未来人类活动提供技术基础。
◆ 具备三维非结构化环境中的六自由度自主SLAM导航能力。
◆ 采用自部署光纤波导实现非视距通信与洞外数据传输。
◆ 利用光学Power-over-Fiber实现持续激光供能。
LUX为SIMPLEx级任务，预计三年研发，可支持公里级以上地下探索。</td></tr>
<tr><td>2026-12-07</td><td>FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery<br><a href='http://arxiv.org/pdf/2612.11369'>论文</a> | <a href='https://github.com/AdaptiveMotorControlLab/FootAnchor'>代码</a></td><td>本文针对单目视频在线世界坐标人体网格恢复中SLAM尺度初始化固定、早期误差持续的问题，提出FootAnchor与MotionAdapter。
◆利用步态支撑相脚跟和脚前掌短暂静止的特性，构建脚部预测度量运动应抵消相机位移的尺度约束。
◆设计免训练FootAnchor模块，在短因果窗口内将约束转化为闭式尺度估计并在线融合，无需重跑深度或修正历史输出。
◆提出MotionAdapter，以姿态条件图像特征和紧凑递归部件状态细化逐帧姿态，在恒定内存下保持身体与脚部几何时序连贯。
实验表明FootAnchor在EMDB-2上将世界坐标系关节误差降低31%、轨迹误差降低41%，并在多种管线、相机及四足场景中一致有效；完整方法在3DPW、EMDB-1和EMDB-2上优于OnlineHMR。</td></tr>
<tr><td>2026-12-07</td><td>RGB SLAM with Deep Flow Priors and Per-Pixel Planar Gaussian Representations<br><a href='http://arxiv.org/pdf/2612.11255'>论文</a> | <a href='https://machineperceptionlab.github.io/FlowPlanar-SLAM-Project'>代码</a></td><td>本文针对RGB SLAM中3DGS方法因缺少深度、有限内存下高斯不足以及室内外鲁棒性差而限制渲染与位姿估计的问题，提出融合深度光流先验和逐像素平面高斯的RGB SLAM框架。其核心思路是在跟踪阶段利用预训练光流先验估计深度图与相机位姿，在建图阶段学习逐像素平面高斯函数以实现高保真新视角合成。
◆采用预训练光流先验在跟踪中联合估计深度和相机位姿，增强无深度输入下的位姿估计与场景适应能力。
◆以逐像素平面高斯表示进行建图，在有限内存下提升渲染保真度，并用光流先验深度桥接跟踪与建图且高度并行化以提高效率。
在常用基准上的数值与视觉对比表明，该方法在精度和鲁棒性上优于现有先进方法，并验证了设计选择的有效性。</td></tr>
<tr><td>2026-12-07</td><td>TSDF Surface Verification in Stereo SLAM<br><a href='http://arxiv.org/pdf/2612.11133'>论文</a></td><td>本文系统评估可见性过滤对被动双目SLAM中TSDF地图首个返回深度的影响，并在统一测量、位姿和查询射线条件下比较五种融合变体。
◆提出完整交叉验证机制，利用校正交叉法线和保守表面圆盘投影界定表面可见性，显著提高深度落在5厘米参考范围内的比例。
◆设计支撑感知自由空间门控，将自由空间证据与表面支撑结合，以较小精度和覆盖代价减少过早命中。
◆在合成场景、ETH3D、EuRoC及S2M2/HITNet对比中验证方法可提升神经立体地图，并揭示收益与覆盖代价随场景和前端变化。
实验表明该门控贡献主要增益，注册位姿下ETH3D分数由9.80%升至29.16%、3.47%升至13.56%，EuRoC验证地图达13.77%和16.82%且覆盖98.37%和94.90%。
总体而言，论文为立体SLAM中的TSDF表面验证提供了可复现评测框架和有效过滤策略。</td></tr>
<tr><td>2026-12-07</td><td>ROLLER: Unlocking 3D SLAM for Underwater Robots with a Rotating Forward Looking Sonar<br><a href='http://arxiv.org/pdf/2612.10819'>论文</a></td><td>本文提出ROLLER，一种仅用前视声纳实现精确高效三维SLAM的新方法，核心是以主动横滚运动突破二维声呐图像的三维重建限制。
◆ 提出类似断层扫描的主动横滚重建策略，从二维FLS图像中恢复散射体仰角。
◆ 利用受控横滚产生互补仰角弧约束，并补偿单次扫描期间的残余车辆运动。
◆ 基于投影角多样性过滤弱约束体素，提取可配准的伪前视子图以校正漂移。
◆ 将子图融入位姿图和TSDF地图表示，实现在线三维SLAM与单FLS建图。
仿真、测试水箱和户外采石场实验表明，ROLLER能有效校正INS漂移，对齐后轨迹误差至多11厘米、绝对误差低于0.6米，支持水下结构安全检测。</td></tr>
<tr><td>2026-12-06</td><td>MVSim-SLAM-Bench: A Simulated LiDAR, Visual and Inertial Benchmark with Exact Trajectory and Map Ground Truth<br><a href='http://arxiv.org/pdf/2611.35334'>论文</a> | <a href='https://github.com/MOLAorg/mvsim_lio_benchmark'>代码</a></td><td>英文摘要节选：Real-world benchmarks for LiDAR-inertial odometry (LIO) score estimators against a reference that is itself an estimate, so centimeter-level discrepancies cannot be attributed to the method,…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-05</td><td>LIVIO: A High-Precision Lidar-Visual-Inertial Odometry via Filtering and Optimization<br><a href='http://arxiv.org/pdf/2612.08793'>论文</a></td><td>英文摘要节选：We propose a synergistic lidar-visual-inertial state estimation system, LIVIO, which achieves high-accuracy and robust localization results. LIVIO is composed of two sub-systems: a lidar-inertial system…...[摘要不完整，待更新]</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='image-matching'>Image Matching</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-09</td><td>Match Ambiguity as a Pre-Render Warning of Panorama Stitching Failure on Retail Shelves<br><a href='http://arxiv.org/pdf/2612.14912'>论文</a></td><td>论文针对零售货架重复商品和细粒度细节导致全景拼接出现无缝但错位、且无参考难检测的问题，提出以渲染前信号预警拼接失败。
◆构建五项置信启发式并逐一评估，发现固定组合对失败检测贡献有限。
◆提出匹配歧义信号，度量每幅图是否只有一个明显最佳邻居还是有两个相近好邻居，其单独AUC达0.829。
在RemRetail100 v2域偏移下拼接失败率达53-76%，并用207个序列的盲人判断验证上述信号。
◆用开发集训练简单逻辑回归失败检测器，在留出测试集一次评估取得AUC 0.855，显示可泛化预警能力。
◆与三种现有失败检查对比，揭示依赖匹配强度的检查会把错误全景判得更可信，而学习图像对分类器性能接近但需像素和GPU。</td></tr>
<tr><td>2026-12-09</td><td>A Spatially Composable Visual Magnitude Direction Enables Causal Control of Quantity Decisions in Vision-Language Models<br><a href='http://arxiv.org/pdf/2612.14485'>论文</a></td><td>◆论文识别出视觉语言模型早期多模态层中的一维视觉数量纤维VMF，它组织带符号的区域数量差异，构成可复用的近似数量坐标。
◆VMF由500个合成点阵估计，无需重拟合即可迁移到渲染图像、自然图像和新空间比较，显示其跨场景可组合性。
◆在计数与紧凑性最强冲突下，VMF有98.7%跟随真实计数，而直接回答仅51.3%，推理提示也只恢复到68.8%，揭示内部数量表征与输出决策的分离。
◆空间平衡的激活添加能因果控制模型判断哪个区域数量更多，自然图像目标成功率达92.3%，随机或正交方向接近随机。
◆移除VMF使CountBench-Hard准确率下降16.8点且基本保留非数量行为，效果跨模型复现，并提供无需训练的数量决策因果控制接口。</td></tr>
<tr><td>2026-12-09</td><td>Sample&amp;Fuse: Enhancing Feed-Forward 3D Gaussian Splatting Renders with Per-Ray Depth Distributions<br><a href='http://arxiv.org/pdf/2612.13496'>论文</a></td><td>本文提出Sample&amp;Fuse，一种单次前馈的渲染增强器，用于提升前馈3D高斯泼溅的新视角渲染细节。其核心洞察是：即使重建不准确，每条目标射线上的高斯合成权重仍定义了候选深度的分布，比单一深度包含更多信息。
◆利用该逐射线深度分布，在多个深度处采样输入视图，而非依赖图像匹配或单一深度定位。
◆针对每个目标像素学习如何融合采样颜色与原始渲染，从而避免生成先验可能带来的幻觉。
在相同渲染上，该方法取得所评估增强器中最高的PSNR。单个网络在一种前馈模型渲染上训练后，无需重训即可改进未见骨干，在六输入视图下平均降低LPIPS 38%，并零样本迁移到新数据集和4K渲染。</td></tr>
<tr><td>2026-12-08</td><td>CLORB: Augmenting ORB with Self-Generated Global Context<br><a href='http://arxiv.org/pdf/2612.12536'>论文</a></td><td>本文提出CLORB，通过自生成全局上下文增强ORB描述子以提升关键点匹配。方法先用初始ORB匹配连接关键点生成虚拟线对应，再计算CLAD二值描述子并与ORB拼接成增强描述子，从而同时捕获局部与全局信息。实验在HPatches和TUM RGB-D上显示，CLORB能在少量迭代内提升匹配性能并保持实时效率。
◆ 创新性地从初始匹配自生成线对应，无需外部全局信息即可构造上下文。
◆ 设计CLAD二值描述子并与ORB拼接，实现局部与全局信息的融合表达。
◆ 采用增强描述子迭代更新关键点对应，渐进提升匹配且兼顾计算效率。</td></tr>
<tr><td>2026-12-07</td><td>Punctum: Selective Token Extraction and Evidence Adaptation for AI-Generated Video Detection<br><a href='http://arxiv.org/pdf/2612.05684'>论文</a></td><td>Punctum针对AI生成视频检测中稠密读出处理全token网格会混入冗余场景内容、抬高下游成本并稀释判别证据的问题，提出可接入多种预训练图像/视频骨干的选择性token提取与证据适配框架。
◆设计时空token选择模块，利用相邻时间片局部特征匹配后的大残差定位并优先选取信息量高的token，以缓解空间位移影响。
◆设计上下文引导证据适应模块，精炼被选特征并借助全局视频上下文指导其跨编码层融合，从而强化时序线索。
◆在融合特征空间中用标注源视频学习视频表示并引入真实参考评分，将相对真实训练表示的局部偏差视为生成证据。
实验表明Punctum仅用1.4%的token进行下游读出，即可超过全token读出和同预算均匀采样，并在多种预训练视觉编码器上稳定提升检测性能。</td></tr>
<tr><td>2026-12-07</td><td>Mock Observations: Morphological Analysis of Galactic Bars in IllustrisTNG Simulations<br><a href='http://arxiv.org/pdf/2611.19884'>论文</a></td><td>论文利用IllustrisTNG的TNG100/TNG50生成匹配SDSS观测条件的合成r波段图像，并以统一的源分割、形态分类和等相椭圆拟合流程比较z~0.1星系棒的统计与性质。结果显示SDSS、TNG100、TNG50全局棒分数约为26.68%、24.96%、13.42%，TNG100在约10^10至10^11.2太阳质量与SDSS较一致但更高质量偏高，TNG50多数质量段偏低。
◆构建了从模拟图像、观测条件匹配到统一形态测量的可比框架，系统比较模拟与SDSS的星系棒。
◆揭示棒分数差异与核球集中度和盘尺度相关：TNG100高n核球偏少且大质量盘更延展，TNG50高n核球偏多。
◆量化了棒长定义的系统偏差，发现外椭圆率下降估计R0.85max系统大于椭圆率峰值估计。
◆强调观测条件、样本选择和棒识别方法对棒分数与棒长推断的影响，并指出SDSS分辨率可能低估棒分数。</td></tr>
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
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='sensor-calibration'>Sensor Calibration</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>DebrisBench: Evaluating and Improving Robotic Grasping and Sorting of Construction and Demolition Waste<br><a href='http://arxiv.org/pdf/2612.16100'>论文</a></td><td>论文提出DebrisBench，用于系统评估机器人对建筑与拆除垃圾的抓取、材料识别和分拣能力，覆盖1400个留出仿真场景、真实照片识别及识别误差注入的分拣测试。实验表明零样本视觉语言模型识别单件最高77.5%、堆叠场景66.4%，而面向规则物体的抓取规划器在垃圾堆上明显失效，最优仅约88.1%，远低于上抓取oracle的96.8%。为此，作者提出一种面向深度抓取规划器的改进方法，结合失败尝试记忆、仿真训练的成功预测网络，并从抓取中推断吸盘摩擦与手眼标定误差。
◆构建了首个同时评估桌面尺度垃圾堆抓取、真实图像材料识别和误差传播分拣的基准，揭示了现有视觉语言模型与抓取规划器在建筑垃圾场景中的显著性能缺口。
◆提出失败记忆、仿真成功预测网络与摩擦/标定误差在线推断相结合的抓取改进框架，可拒绝高风险抓取并显著提升清除率与成功率。
该方法将清除率从84.8%提升至94.3%，加入预测网络后达95.6%，拒绝可能失败抓取时以98%成功率清除90.9%，在真实Franka Research 3机械臂上清除84件中的83件。</td></tr>
<tr><td>2026-12-09</td><td>Rig Attention: Training-Free Multi-Camera Video Generation<br><a href='http://arxiv.org/pdf/2612.14551'>论文</a></td><td>论文针对文本到视频扩散模型缺乏多相机机位概念、分别生成导致场景不相关的问题，提出免训练的多相机视频生成机制Rig Attention（RigAttn）。
◆ 将相机标定作为生成输入，使每个相机运行独立的冻结模型副本，并在自注意力中读取邻接相机的token。
◆ 将邻接相机token的RoPE位置重映射到本相机视框内对应射线落点，并越过边界延续，避免共享位置造成的视图复制。
◆ 每个视图保持全分辨率及独立提示或条件，即使相机间无共享像素也能组成同一场景。
实验表明RigAttn是唯一在保持接近骨干模型单视图质量的同时连接各视图的方法，在指标和用户研究中总体排名第一。
在nuScenes上，它以最低跨视图误差（MEt3R 0.306）优于测试的汽车生成器并具竞争力保真度，且机制可迁移到文本到图像和文本到音频。</td></tr>
<tr><td>2026-12-09</td><td>RayWrist: Geometry-Guided Wrist-Token Completion for Frozen Vision-Language-Action Models<br><a href='http://arxiv.org/pdf/2612.14342'>论文</a></td><td>RayWrist提出一种几何引导的适配器，在冻结预训练视觉编码器和策略的前提下补全缺失的手腕特征，从而缓解VLA部署时手腕视角不可用的问题。  
◆ 利用机器人相机几何选择以工具为中心的裁剪，并将局部交互线索组织到工具坐标系网格中。  
◆ 设计学习式读出模块，沿手腕相机射线聚合空间证据，以补全策略原生的wrist tokens。  
◆ 保持预训练权重不变，仅按需启用适配器，使同一策略可同时处理完整视角和缺失手腕视角。  
训练时引入全视角条件对齐；在LIBERO无手腕RGB下，RayWrist对π0.5和GR00T N1.7分别超过原生微调7.7和5.15个百分点，并在RoboTwin 2.0、双臂真实机器人上验证有效性，联合训练还改善了RoboCasa仅头相机学习。</td></tr>
<tr><td>2026-12-08</td><td>Spatiotemporal Synchronisation of an Onboard Multisensor System for Railway Perception and Mapping<br><a href='http://arxiv.org/pdf/2612.12579'>论文</a></td><td>本文提出面向铁路感知与建图的机车载多传感器系统，将相机、LiDAR、惯导与导航数据按时间戳关联并统一到Livox Avia坐标系。
◆ 利用PTP将相机和LiDAR时钟同步至GNSS时间基准，并将独立计时的导航单元时间戳转换为UTC以实现数据关联。
◆ 采用机械臂棋盘格标定相机内参、扫描匹配对齐双LiDAR，并以标准轨距约束LiDAR-相机初始外参。
◆ 提出仅165万参数的LightCalibNet，通过多尺度跨模态匹配与置信加权几何优化精化外参。
◆ 在KITTI和OSDaR23上验证大初始扰动下的鲁棒性，三轴平均绝对平移误差分别为0.57 cm和1.72 cm，三相对欧拉角平均绝对误差为0.04°和0.09°。
◆ 在重载机车约15 km现场试验中实现毫秒级时间同步，并重建铁路走廊稠密彩色点云地图。</td></tr>
<tr><td>2026-12-07</td><td>One-VIO: Intrinsics and Extrinsics Calibration-Free Learned Visual-Inertial Odometry for Any Lens<br><a href='http://arxiv.org/pdf/2612.12068'>论文</a> | <a href='https://rvp-group.github.io/one-vio/'>代码</a></td><td>One-VIO提出了一种无需相机内参和相机-IMU外参初始标定的学习式视觉惯性里程计，可在任意镜头下在线估计内外参并稳定运行。  
◆ 采用统一相机模型直接跟踪未校正图像，覆盖超过180度视场，突破传统针孔假设。  
◆ 从一万多组真实镜头标定中学习镜头先验，缓解焦距与畸变之间的歧义。  
◆ 利用相机与IMU旋转相同角度的特性，在相机-IMU旋转未知时先用陀螺仪约束焦距。  
◆ 设计惯性后端从单位初值估计相机-IMU旋转、杆臂和时间偏移。  
实验表明，有官方标定时其精度在多数数据集上媲美最佳系统且失败序列更少；无标定时可跟踪两倍以上保留序列，精度仍具竞争力。</td></tr>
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
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='robot-vpr'>Robot VPR</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-06</td><td>Precision-Weighted Visual-Language Reranking for Visual Place Recognition: A Controlled Evaluation<br><a href='http://arxiv.org/pdf/2612.09360'>论文</a></td><td>本文系统评估面向视觉地点识别的精度加权视觉语言重排PWF，核心贡献是提出并受控检验一种无需学习融合网络的源校准自适应加权方法。
◆提出PWF，从视觉统计不确定性与语言不确定性推导查询特定视觉语言权重，在视觉候选集内重排检索结果。
◆设计严格受控评估协议，仅在MSLS-val校准后冻结参数，并在MSLS held-out、AmsterTime和Nordland-aligned上跨EigenPlaces与CosPlace骨干验证。
◆引入语言不确定性LU并检验其与语言排序误差的关系，同时分析候选集正样本数的混杂影响。
◆使用target-oracle常量权重包络诊断自适应加权收益，发现多数自适应结果可由数据集特定常量权重匹配或接近。
实验表明PWF仅在部分设置提升检索，不能稳定优于源调常量融合或调优sigmoid门控基线，LU的预测关联也不跨数据集一致，因而未证实不确定性自适应加权具有一致优势。</td></tr>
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
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='几何退化与可观测性'>几何退化与可观测性</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>Boosting Driving World Models with LiDAR Supervision<br><a href='http://arxiv.org/pdf/2612.17126'>论文</a> | <a href='https://github.com/stephecw/JoLI'>代码</a></td><td>英文摘要节选：Driving world models have made significant progress in generating realistic future frames conditioned on ego vehicle actions. Effective approaches rely on image-derived geometric supervision, however,…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-10</td><td>BriLL: Bridging the Perception Gap in LiDAR Height Maps for Humanoid Locomotion<br><a href='http://arxiv.org/pdf/2612.16671'>论文</a></td><td>本文提出面向人形机器人复杂地形行走的感知运动框架BriLL，旨在弥合真实LiDAR高度图与仿真输入之间的感知差距。  
◆设计高度参考不变地形表示，通过减去地图均值消除均匀垂直偏移，并融合高度图与本体感知历史生成策略所需地形表示。  
◆引入无噪声高度图重建辅助训练，由解码器从地形表示重建干净高度图，提升表示对噪声和漂移的鲁棒性。  
◆构建机载建图管线，融合多帧点云，结合踏面结构引导补全与高频位姿对齐，提高真实高度图几何质量。  
仿真中五类地形平均成功率接近理想地图参考，验证感知表示与建图的有效性。  
在 full-size 人形机器人上零样本部署单一策略，实现多样地形稳定穿越，并在水坑、夜间低光等挑战条件下保持可靠行走。</td></tr>
<tr><td>2026-12-10</td><td>R2V-LiDARGen: Cross-Embodiment LiDAR Generation from Roadside Infrastructure to Vehicles<br><a href='http://arxiv.org/pdf/2612.14275'>论文</a></td><td>英文摘要节选：Large-scale and diverse LiDAR data are crucial for autonomous driving, but collecting vehicle-side LiDAR at scale requires repeated deployment of instrumented vehicles, resulting in substantial…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>Aion: Unified 4D Reconstruction, Tracking, and Forecasting in Continuous Time<br><a href='http://arxiv.org/pdf/2612.15409'>论文</a></td><td>英文摘要节选：The world evolves continuously, yet geometry foundation models reconstruct it only at the instants their input frames were captured, leaving the motion between and beyond…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>$π^2$: A Simple Framework for 2D-to-3D Registration<br><a href='http://arxiv.org/pdf/2612.14862'>论文</a> | <a href='https://github.com/DengH293/P2I'>代码</a></td><td>英文摘要节选：In this paper, we present \mymodel, a simple, efficient, and accurate image-to-point-cloud (I2P) registration framework. Instead of relying on intermediate targets such as 2D--3D correspondences,…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>SRCE: Sensor-Relative Context Encoding for Ultra-Sparse LiDAR Object Detection<br><a href='http://arxiv.org/pdf/2612.14576'>论文</a></td><td>英文摘要节选：Reliable detection of distant obstacles is essential for autonomous driving, as it enables timely hazard assessment and motion planning. However, limited spatial sampling at long…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation<br><a href='http://arxiv.org/pdf/2612.14306'>论文</a> | <a href='https://github.com/Hyunho111/WOLF'>代码</a></td><td>本文提出WOLF，一种将观测地面纳入轮预积分的单目视觉轮式里程计，用于解决轮编码器缺少roll/pitch所导致的垂直漂移。其核心贡献与创新点如下。
◆ 利用单目度量深度基础模型在每个关键帧获取地面观测，不再依赖假设表面或轨迹导出表面。
◆ 将地面观测表示为沿行驶路径的地面法向场，并用其路径导数把SE(2)轮增量提升为SE(3)。
◆ 把观测地面引入轮预积分，使轮式约束显式考虑实际地形并补偿俯仰和横滚变化。
◆ 在相同前端和估计器下，Complex Urban城市子集平均RPEz降低18.3%，并在两个公开数据集上取得最低平移误差且实时运行。</td></tr>
<tr><td>2026-12-08</td><td>Journey Dataset: Connecting Scenes and Motion Along a 400km Walk<br><a href='http://arxiv.org/pdf/2612.12714'>论文</a></td><td>论文提出Journey数据集，面向移动观察者的空间智能，旨在同时满足场景与运动多样性、长时空覆盖和时空对齐三项关键需求。  
◆ 构建了据称首个大规模行人数据集，将自我中心视频与同步采集的360度全景配对，覆盖103小时视频、3.7万张高分辨率全景和430公里GPS轨迹。  
◆ 采用低成本轻量采集装备，在单一多样路线上覆盖城市与自然、道路与非道路环境，支持泛化与长程学习测试。  
◆ 设计处理管线，通过专门的时间同步和空间配准对齐多传感器数据流。  
◆ 在世界模型、SLAM评估和地理定位评估中验证价值，可生成真实地点长未见轨迹视频、评估长时与地形相关SLAM性能，并暴露及缓解道路和城市偏差。  
◆ 将发布匿名化数据与代码，推动移动观察者空间智能研究。</td></tr>
<tr><td>2026-12-08</td><td>HU2NUT: Human-Aware Humanoid Navigation Over Uneven Terrain via Hierarchical Deep Reinforcement Learning<br><a href='http://arxiv.org/pdf/2612.12609'>论文</a></td><td>英文摘要节选：This article introduces HU2NUT, a hierarchical deep reinforcement learning (H-DRL) framework for HUman-aware HUmanoid Navigation over Uneven Terrain. Conventional humanoid navigation frameworks plan motions on…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>Spatiotemporal Synchronisation of an Onboard Multisensor System for Railway Perception and Mapping<br><a href='http://arxiv.org/pdf/2612.12579'>论文</a></td><td>本文提出一套机车载相机、LiDAR、惯导与导航多传感器系统，通过时间戳关联并统一注册到Livox Avia LiDAR坐标系，用于铁路感知与建图。
◆ 采用PTP将相机和LiDAR时钟同步至GNSS时间基准，并将独立计时的导航单元时间戳转换为UTC，实现跨源数据精确关联。
◆ 设计机械臂棋盘格相机内参标定、双LiDAR扫描匹配对齐，并利用标准轨距约束初始LiDAR-相机外参。
◆ 提出仅1.65百万参数的LightCalibNet，以多尺度跨模态匹配和置信加权几何优化精化外参。
◆ 在KITTI和OSDaR23上验证，初始扰动达每平移分量0.5米、每旋转矢量分量5度时，三轴平均绝对平移误差分别为0.57和1.72厘米，欧拉角误差为0.04和0.09度。
重载机车约15公里现场试验中，相机/LiDAR与Avia惯导的95分位时间戳差低于2.4毫秒，相机-LiDAR为43.3至47.8毫秒，并重建铁路走廊密集彩色点云地图。</td></tr>
<tr><td>2026-12-08</td><td>MotionAlign: Motion-Guided Spatial Alignment for Human--Robot Calibration<br><a href='http://arxiv.org/pdf/2612.12243'>论文</a></td><td>MotionAlign提出一种无需标记和先验、仅利用头显与机器人板载RGB-D及里程计的运动引导人机自动空间对齐框架，应对异构视角、几何退化、关联歧义与独立漂移。  
◆ 不依赖机器人检测器或外观模型，通过将匿名运动物体的观测运动与机器人里程计匹配来识别机器人，并联合估计数据关联和帧间变换。  
◆ 建立解析可观测性刻画，揭示轨迹离散度、偏航不确定性与旋转歧义之间的关系，从而融合里程计约束和几何约束。  
◆ 设计多假设估计器，融合运动、几何和可见性证据以解决竞争对齐，并实现置信感知的承诺与恢复。  
◆ 在真实步行中取得0.10米中位和0.20米90分位叠加误差，相较一次性AprilTag对齐加里程计分别降低75%和89%。  
◆ 在含合成竞争运动体的重放测试中，机器人在可见时消除错误初始承诺，并在间歇可见条件下从错误承诺中恢复。</td></tr>
<tr><td>2026-12-08</td><td>SPARE: Learning Safety-Aware Shared Control of Quadrotors<br><a href='http://arxiv.org/pdf/2612.11025'>论文</a></td><td>英文摘要节选：Quadrotor teleoperation in dense, unstructured environments is challenging because pilots must issue velocity commands while continuously managing local collision risk. Shared control can reduce this…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-07</td><td>From Words to Rows: Prompt-Conditioned Real-Time Semantic Mapping for Agricultural Robots<br><a href='http://arxiv.org/pdf/2612.11650'>论文</a></td><td>本文提出SANA-map，一种面向农业机器人的实时开放词汇语义建图系统，可从RGB-D观测、机器人位姿和用户指定语义类别构建多通道BEV地图。  
◆将开放词汇实例掩码与深度信息融合，反投影为语义点云并体素化后坍缩为度量BEV表示，实现可重配置的植物级语义地图。  
◆提出视觉接地代理提示策略，在直接作物提示失效时恢复可用作物信号，避免农场或作物特定检测器重训练。  
◆在室内20株测试床和南非浆果农场验证，完整流程达13.7 Hz和20.9 Hz，YOLOE达30.3 fps，并给出地图导出频率与吞吐量权衡。  
在成功恢复行条件下，室内行距MAE为0.062 m、室外床内间距MAE为0.134 m，同时揭示里程计漂移会直接导致全局行畸变。</td></tr>
<tr><td>2026-12-07</td><td>FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery<br><a href='http://arxiv.org/pdf/2612.11369'>论文</a> | <a href='https://github.com/AdaptiveMotorControlLab/FootAnchor'>代码</a></td><td>论文针对在线世界坐标人体网格恢复中SLAM尺度初始化固定、早期误差持续的问题，指出支撑相脚跟与前脚短暂静止，可令脚相对相机的预测运动抵消相机位移，从而提供步态尺度参考。
◆ 提出training-free的FootAnchor模块，将步态静止约束转化为短因果窗口内的闭式尺度估计并在线融合，无需重跑深度或修改历史输出。
◆ 设计MotionAdapter，利用姿态条件图像特征和紧凑循环部件状态，以恒定内存细化逐帧姿态，获得时序连贯的身体与脚部几何。
◆ 在EMDB-2上世界坐标关节误差降低31%、轨迹误差降低41%，并在多管线、相机和四足场景中一致增益，完整方法在3DPW、EMDB-1和EMDB-2上优于OnlineHMR。
实验表明该方案可即插即用地提升在线HMR的度量尺度与轨迹精度。</td></tr>
<tr><td>2026-12-07</td><td>A2CFlow: Range-Aware Rectified Flow for Efficient Adverse-Weather LiDAR Restoration<br><a href='http://arxiv.org/pdf/2612.10841'>论文</a></td><td>英文摘要节选：Adverse weather degrades LiDAR measurements nonuniformly, leaving distant regions and missing-return locations weakly constrained by the corrupted observation. Effective restoration must therefore suppress weather-induced clutter…...[摘要不完整，待更新]</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='气压辅助导航与高度估计'>气压辅助导航与高度估计</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-09</td><td>WOLF: Monocular Visual-Wheel Odometry with SE(3)-Lifted Wheel Motion using Foundation Model-based Ground Surface Estimation<br><a href='http://arxiv.org/pdf/2612.14306'>论文</a> | <a href='https://github.com/Hyunho111/WOLF'>代码</a></td><td>WOLF提出一种单目视觉轮速里程计，将观测到的地面表面引入轮式预积分，以解决轮编码器缺少roll和pitch测量所导致的垂直漂移。系统利用单目度量深度基础模型在每个关键帧获取地面观测，并将其表示为沿行驶路径的地面法向场。通过该法向场的路径导数，WOLF将SE(2)轮式增量提升为SE(3)，从而在轮式积分中显式考虑地形变化。
◆将观测地面融入轮预积分，直接补偿复杂地形下的垂直漂移。
◆利用基础模型度量深度生成关键帧地面观测，并构建沿路径的地面法向场。
◆利用地面法向场的路径导数，将SE(2)轮增量提升为SE(3)运动。
实验表明，在相同前端和估计器下，WOLF在城市子集上将平均RPEz降低18.3%，并在两个公开数据集上取得最低平移误差且保持实时运行。</td></tr>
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
<tr><td>2026-10-03</td><td>Probabilistic Pedestrian Forecasts from a Handheld Phone: World-Frame Heat Maps, Visual-Inertial Height Drift, and Evaluation without Ground Truth<br><a href='http://arxiv.org/pdf/2610.04736'>论文</a></td><td>英文摘要节选：A pedestrian with a phone could be shown where nearby people will be in the next few seconds, if the forecast stays on the ground…...[摘要不完整，待更新]</td></tr>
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

<h2 id='滤波一致性与过度自信'>滤波一致性与过度自信</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-03</td><td>Cluster-Robust Information Fusion for RGB-D Gaussian Splatting SLAM in Degenerate Scenes<br><a href='http://arxiv.org/pdf/2612.06255'>论文</a></td><td>论文针对弱纹理和几何退化场景中3DGS SLAM相机跟踪不可靠，以及Hessian只反映约束强度而非可靠性、残差相关时易过度自信的问题，提出CR-GS SLAM。
◆构建联合跟踪器，以Gauss-Newton联合优化鲁棒G-ICP残差、地图到帧光度项和恒速运动先验。
◆不直接信任各项Hessian，而用图像块上的cluster-robust sandwich估计器校正信息矩阵，降低相关残差影响方向的置信度。
◆通过配准估计与运动先验间的innovation检验处理全帧共享误差，使各信息源按估计的方向可靠性贡献约束。
在TUM RGB-D和OpenLORIS上，该方法在无结构及自相似环境中降低ATE RMSE，OpenLORIS走廊较GS-ICP SLAM和Spectral GS-SLAM分别最多降69%和21%，ANEES约降2.3倍，并在笔记本GPU上达27 FPS。</td></tr>
<tr><td>2026-10-26</td><td>CoMo3R-SLAM: Collaborative Monocular Dense SLAM with Learned 3D Reconstruction Priors for Outdoor Multi-Agent Systems<br><a href='http://arxiv.org/pdf/2605.30488'>论文</a></td><td>论文提出CoMo3R-SLAM，这是首个针对室外多智能体系统的协作单目密集RGB SLAM系统，解决了传统方法依赖深度传感器以及室外单目SLAM面临尺度歧义与数据关联不可靠的难题。
◆引入学习到的前馈三维重建先验，设计了先验引导的前端，实现单目相机的实时跟踪与局部密集融合。
◆提出基于协调器的密集点图匹配机制，实现了跨智能体的鲁棒验证与闭式Sim(3)规范同步。
◆采用GPU加速的全局光束法平差并结合段级深度优化，从而生成全局一致的度量地图。
该系统无需深度传感器与参数化内参，仅依赖单目RGB即可输出鲁棒约束，在多数据集上精度超越或媲美最先进的RGB-D方法，且能以8FPS实现在线运行。</td></tr>
<tr><td>2026-10-16</td><td>F-LIVO: A Feature-Level Geometric Measurement Framework for LiDAR-Inertial-Visual Odometry<br><a href='http://arxiv.org/pdf/2610.23595'>论文</a></td><td>本文提出F-LIVO，一种基于滤波的LiDAR-惯性-视觉里程计框架，通过视觉点与LiDAR平面间的特征级点到面约束耦合视觉惯性子系统和激光惯性子系统。
◆ 采用特征级点到面约束实现跨模态耦合，避免持续附着稠密光度块或外观属性所带来的存储、关联与更新开销。
◆ 在视觉三角化较弱时，利用局部平面拟合和射线-平面相交从LiDAR地图恢复视觉特征深度，以保持跨模态耦合。
◆ 在LiDAR更新中依据局部平面可靠性自适应缩放点到面残差协方差，减少病态表面上的过自信更新。
该方法依赖稀疏几何特征而非持续维护的稠密光度地图属性，从而保持紧凑的地图表示。
实验表明其在多个公开数据集上具有有竞争力且随序列变化的精度，在退化场景中保持连续估计和较低累计端到端漂移，并在评估资源配置下取得最低平均与峰值CPU占用、最低峰值RSS和最低RSS增长率。</td></tr>
<tr><td>2026-09-22</td><td>You Should Be Properly Scoring Your Odometry<br><a href='http://arxiv.org/pdf/2609.25900'>论文</a></td><td>英文摘要节选：When we evaluate the performance of our odometry, it is common practice to score the estimated track against a ground truth. Unfortunately, scoring uses point…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-09-20</td><td>PRIMO: Prior-Informed Odometry from Human-Motion Tracking for Humanoid Robots<br><a href='http://arxiv.org/pdf/2609.23610'>论文</a> | <a href='https://github.com/Agibot-Spatial-Intelligence/PRIMO'>代码</a></td><td>英文摘要节选：Simulation-trained humanoid proprioceptive odometry faces two transfer challenges: training trajectories generated by specific robot control policies intended for deployment cover only a limited range of…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-09-16</td><td>CAR-EnKF: A Covariance-Adaptive and Recalibrated Ensemble Kalman Filter Framework<br><a href='http://arxiv.org/pdf/2604.17343'>论文</a> | <a href='https://github.com/Shida-Jiang/CAR-EnKF-A-Covariance-Adaptive-and-Recalibrated-Ensemble-Kalman-Filter-Framework}'>代码</a></td><td>英文摘要节选：The ensemble Kalman filter (EnKF) is widely used for nonlinear and high-dimensional state estimation because it replaces explicit covariance propagation with ensemble statistics. However, conventional…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-08-30</td><td>VeloBins: Learning Velocity and Its Uncertainty via Bins and Error-Conditioned Gaussian Labels for Aerial Inertial Odometry<br><a href='http://arxiv.org/pdf/2608.29720'>论文</a></td><td>英文摘要节选：Inertial odometry (IO) is critical for aerial robots, where aggressive maneuvers and poor lighting degrade visual sensors. Recent learning-based IO methods improve traditional integration-based approaches…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-08-30</td><td>A Sliding Window Filter on the Galilean Group for Consistent Aided Inertial Navigation with Unknown Measurement Delays<br><a href='http://arxiv.org/pdf/2608.29514'>论文</a></td><td>英文摘要节选：We study aided inertial navigation when the aiding sensor measurements are subject to an unknown constant delay. The goal is to estimate the delay and…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-08-11</td><td>When Your State Estimator Has Lost The Plot: Detecting Estimator Failures Via Spectral Analysis<br><a href='http://arxiv.org/pdf/2608.10623'>论文</a></td><td>英文摘要节选：Reliable onboard state estimation is essential for safe robotic operation, yet unmodeled disturbances, such as sensor aliasing or out-of-distribution noise, still cause estimators to degrade…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-07-10</td><td>Iterated Invariant EKF for 3D Landmark-Aided Inertial Navigation<br><a href='http://arxiv.org/pdf/2607.00145'>论文</a></td><td>英文摘要节选：Inertial navigation systems aided by three-dimensional landmark measurements constitute a fundamental problem in robotic perception and state estimation. Classical SO(3)-based Extended Kalman Filter (SO(3)-EKF) approaches…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-06-17</td><td>Observability and Consistency Analysis for Visual-Inertial Navigation with Anchored Feature Parameterizations<br><a href='http://arxiv.org/pdf/2606.19307'>论文</a></td><td>英文摘要节选：This paper presents an analysis of the observability and consistency properties of filtering-based visual-inertial navigation systems (VINS) that utilize anchored feature representations. The unobservable subspace…...[摘要不完整，待更新]</td></tr>
</tbody>
</table>
</div>

<div align='right'><a href='#top'>↑ 返回顶部</a></div>

<h2 id='vln'>VLN</h2>

<div class="table-container">
<table>
<thead><tr><th>日期</th><th>标题</th><th>摘要</th></tr></thead>
<tbody>
<tr><td>2026-12-10</td><td>Adaptive Fast-Slow UAV Navigation with Scene Complexity Awareness<br><a href='http://arxiv.org/pdf/2612.16456'>论文</a></td><td>英文摘要节选：Recent Unmanned Aerial Vehicle (UAV) Vision-Language Navigation (VLN) methods increasingly rely on complex Vision-Language Model (VLM) reasoning pipelines to improve navigation reliability. However, not every…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>Height-Aware World Modeling for Continuous Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.13264'>论文</a></td><td>英文摘要节选：Vision-and-Language Navigation in Continuous Environments (VLN-CE) requires embodied agents to follow language instructions by executing low-level actions in continuous 3D spaces. Despite substantial progress, existing…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.13021'>论文</a></td><td>英文摘要节选：Large vision-language models (VLMs) have shown promising capabilities in scene understanding, enhancing the explainability of driving behaviors and interactivity with users. Existing methods primarily fine-tune…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>AeroWAM: Progress-Aware World Action Model for Long-Horizon Aerial Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.12981'>论文</a></td><td>英文摘要节选：Aerial vision-language navigation opens new opportunities for greater UAV autonomy. However, existing methods focus largely on short-horizon instructions in open spaces and perform poorly on…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-07</td><td>STEMFly: Enhancing UAV Vision-Language Navigation via Sensor Grounding, Temporal Diversity and Episodic Memory<br><a href='http://arxiv.org/pdf/2612.11683'>论文</a></td><td>英文摘要节选：Despite rapid progress in indoor vision-and-language navigation (VLN), its aerial counterpart remains more challenging and underexplored. Unmanned aerial vehicles (UAVs) must interpret free-form instructions and…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-07</td><td>GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.11564'>论文</a></td><td>英文摘要节选：Vision-Language-Action (VLA) models for goal-conditioned navigation rely heavily on robot demonstrations, which are costly to collect and provide limited coverage of dense clutter. In-the-wild egocentric…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-06</td><td>NeuroSafeNav: Scene-Adaptive Neuro-Symbolic Navigation with Cascade Caching and Spatial Memory<br><a href='http://arxiv.org/pdf/2612.10030'>论文</a></td><td>英文摘要节选：Safe navigation is essential for robots to perform real-world tasks while mitigating risks posed by environmental hazards. Vision--language--action (VLA) models enable language-guided navigation, and recent…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-06</td><td>HumanWay: Human-Centric Social Reasoning and Trajectory-Guided Planning for Zero-Shot Vision-and-Language Navigation in Dynamic Multi-Human Environments<br><a href='http://arxiv.org/pdf/2612.09913'>论文</a></td><td>英文摘要节选：Vision-and-Language Navigation (VLN) typically assumes approximately static environments, whereas humans in real indoor scenes may act both as dynamic obstacles and task-relevant targets specified by…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-06</td><td>AeroPilot: Unifying Aerial Vision-Language Navigation through Skill Composition<br><a href='http://arxiv.org/pdf/2612.09613'>论文</a> | <a href='https://lz6years.github.io/AeroPilot-Docs/'>代码</a></td><td>英文摘要节选：Aerial Vision-Language Navigation (AVLN) requires unmanned aerial vehicles (UAVs) to understand natural-language instructions and interact with their environments to complete navigation tasks. Existing methods often…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-05</td><td>TRACE-J: Task-State Revision with Action-Conditioned Experience for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.08977'>论文</a></td><td>英文摘要节选：Vision-and-language navigation (VLN) requires agents to follow language instructions in unknown environments using partial visual observations. Recent VLM-based VLN approaches typically annotate candidate waypoints on…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-05</td><td>LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.08956'>论文</a> | <a href='https://yangning-k.github.io/LoopVLN/'>代码</a></td><td>英文摘要节选：Recent agentic vision-and-language navigation (VLN) methods improve the flexibility of conventional VLN by invoking general-purpose foundation models to interpret observations, select actions, and revise routes.…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-04</td><td>Which Errors Change the Stop? Exact Stopping Diagnostics for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.07064'>论文</a></td><td>英文摘要节选：When should a robot executing a natural-language route instruction stop, and which errors change that decision? We audit the stop on fixed trajectories with a…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-04</td><td>How Far Can We Compress? On the Limits of KV Caching for Vision-and-Language Navigation<br><a href='http://arxiv.org/pdf/2612.06975'>论文</a></td><td>英文摘要节选：Compressing the visual key-value (KV) cache of vision-and-language navigation (VLN) agents involves two decisions: which entries to retain and at what precision to store them.…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-03</td><td>World as Interface: Unlocking Frontier Agents for Embodied Navigation through Interactive 3D Worlds<br><a href='http://arxiv.org/pdf/2612.05553'>论文</a></td><td>英文摘要节选：What if an embodied agent could inspect the world it has explored, rather than reconstructing its layout mentally from scattered observations? We investigate this possibility…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-03</td><td>NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation<br><a href='http://arxiv.org/pdf/2612.05398'>论文</a></td><td>NavBrain-VLN提出面向连续室内环境的视觉语言导航系统，将训练期自进化学习与决策时可选协作推理相结合。
◆ 采用难度引导监督学习、策略执行纠错和路线感知在线强化学习，形成自进化训练流程。
◆ 构建含970,209条指令条件决策样本的多源语料，覆盖HM3D、MP3D、R2R、RxR和ScaleVLN。
◆ 推理时导航策略默认执行，并可请求冻结通用VLM验证缓存提案或进行最多三个高层像素目标决策的有界修正。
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
<tr><td>2026-12-10</td><td>Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding<br><a href='http://arxiv.org/pdf/2612.17323'>论文</a> | <a href='https://insait-institute.github.io/EvidenceThinker/'>代码</a></td><td>英文摘要节选：Video spatial reasoning requires models to integrate visual information across frames to understand spatial relationships. Models trained with final-answer-only supervision can exploit biases in the…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-10</td><td>SOPAN: Turning Scene Understanding into Aerial Object Navigation<br><a href='http://arxiv.org/pdf/2612.16723'>论文</a></td><td>英文摘要节选：Aerial object-goal navigation requires an unmanned aerial vehicle (UAV) to find and reach a language-described target in an unfamiliar environment. Existing approaches use semantic maps,…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-10</td><td>Do VLMs See Space Beyond Their Own Viewpoint?<br><a href='http://arxiv.org/pdf/2612.16701'>论文</a></td><td>英文摘要节选：Spatial reasoning requires not only understanding relations between objects but also making judgments relative to a specific frame of reference. Existing benchmarks for vision-language models…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-10</td><td>Robust 3D Spatial Reasoning under Point-Cloud Degradation: From Diagnosis to Geometry-Anchored Visual Token Restoration<br><a href='http://arxiv.org/pdf/2612.16572'>论文</a></td><td>英文摘要节选：Real-world point clouds are often noisy or sparse, as well as incomplete, which can distort the object positions and geometric relations required for spatial reasoning.…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-10</td><td>OmniSG: Omni-modal Scene Graph Parser<br><a href='http://arxiv.org/pdf/2612.16466'>论文</a> | <a href='https://github.com/scene-graph/OmniSG'>代码</a></td><td>英文摘要节选：Scene graphs represent a scene as object instances and their relations. Existing parsers are trained for a single modality on a fixed vocabulary, and asking…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>Adaptive Spatial Reasoning with Evolving Visual Expert Selection<br><a href='http://arxiv.org/pdf/2612.15172'>论文</a></td><td>英文摘要节选：Geometric priors from pretrained 3D reconstruction models have become a common way to improve 3D spatial understanding {and reasoning} in multimodal large language models (MLLMs).…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>Latent Geometry Compression for Spatially Intelligent Multimodal LLMs<br><a href='http://arxiv.org/pdf/2612.15037'>论文</a></td><td>英文摘要节选：Spatial intelligence remains a key weakness of Multimodal Large Language Models (MLLMs). Current solutions either couple the MLLM with a heavy 3D foundation model at…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>Loom: Leveraging In-situ Smart Speakers for Scalable Neural Floorplan Inference<br><a href='http://arxiv.org/pdf/2612.14390'>论文</a></td><td>英文摘要节选：Accurate indoor floorplans are foundational for emerging smart home applications. Yet, acquiring this geometry typically relies on intrusive dedicated hardware or active crowdsourced scanning, rendering…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-09</td><td>Follow the BEEP: Belief over Entities for Embodied Spatial Perception<br><a href='http://arxiv.org/pdf/2612.14252'>论文</a></td><td>英文摘要节选：We introduce BEEP (Belief over Entities for Embodied Spatial Perception), a spatial model that predicts the state of a scene as a belief over its…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>GeoCompass: A Camera-Aware Geometric VLM for Spatial Perception and Reasoning<br><a href='http://arxiv.org/pdf/2612.13697'>论文</a></td><td>英文摘要节选：An image records a projection of a three-dimensional scene, so the apparent positions and sizes of objects depend jointly on scene structure and camera configuration.…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>OASIS: Multi-Modal Oblique-to-Aerial Synthesis via Latent Spatial Priors in VLMs<br><a href='http://arxiv.org/pdf/2612.13200'>论文</a></td><td>英文摘要节选：Oblique-to-aerial synthesis aims to infer top-down scene observations from oblique-view imagery, providing valuable geometric and semantic cues for urban understanding and 3D reconstruction. However, existing…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>HS-CVR: Test-Time Scaling with World Models for Spatial Reasoning<br><a href='http://arxiv.org/pdf/2612.13006'>论文</a></td><td>英文摘要节选：Vision-language models (VLMs) have enhanced spatial reasoning by leveraging world models to synthesize novel views. However, existing methods still face challenges in determining what to…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>PreFlight: Agent Review and Inference-Time Guidance for Frozen Vision-Language-Action Policies<br><a href='http://arxiv.org/pdf/2612.12919'>论文</a></td><td>英文摘要节选：Vision-language-action (VLA) policies provide reusable motor skills, yet local spatial choices---specifically where to initiate an approach and when to terminate corrective motions---often govern manipulation success.…...[摘要不完整，待更新]</td></tr>
<tr><td>2026-12-08</td><td>Journey Dataset: Connecting Scenes and Motion Along a 400km Walk<br><a href='http://arxiv.org/pdf/2612.12714'>论文</a></td><td>论文提出Journey数据集，面向移动观察者的空间智能，旨在同时满足场景与运动多样性、长时空覆盖和时空对齐三项关键需求。
◆ 构建了据称首个大规模行人数据集，将自我中心视频与同步采集的360度全景配对，覆盖103小时视频、3.7万张高分辨率全景和430公里GPS轨迹。
◆ 采用低成本轻量采集装备，在单一多样路线上覆盖城市与自然、道路与非道路环境，支持泛化与长程学习测试。
◆ 设计处理管线，通过专门的时间同步和空间配准对齐多传感器数据流。
◆ 在世界模型、SLAM评估和地理定位评估中验证价值，可生成真实地点长未见轨迹视频、评估长时与地形相关SLAM性能，并暴露及缓解道路和城市偏差。
◆ 将发布匿名化数据与代码，推动移动观察者空间智能研究。</td></tr>
<tr><td>2026-12-07</td><td>PhysQuant: A Study of Quantitative Physical Understanding, Control, and Planning in Vision-Language-Action Models<br><a href='http://arxiv.org/pdf/2612.11964'>论文</a></td><td>英文摘要节选：Quantitative physical understanding refers to a model&#x27;s ability to perceive and reason about measurable properties of the physical world, such as object dimensions, spatial distances,…...[摘要不完整，待更新]</td></tr>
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
