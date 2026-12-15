# SFM

[← 全部分组](../archive.md) · 共 **177** 篇

<details>
<summary><strong>展开本组摘要</strong> · 177 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41905">Scaffold3D: SfM-Conditioned Pointmap Prediction for Multi-View 3D Reconstruction</a> · <a href="https://ethz-vlg.github.io/scaffold3d">代码</a><p>论文提出Scaffold3D，一个以SfM为条件的多视图三维重建框架，将全局一致的SfM脚手架传播到稠密几何预测中。<br>
◆ 将图像patch对齐的SfM点token注入成对前馈pointmap预测器，在保留图像token推理能力的同时用显式SfM结构条件化稠密预测。<br>
◆ 针对成对pointmap在局部坐标系中预测的特点，采用全局对齐与SfM锚定项进行融合，提升多视图几何一致性。<br>
◆ 把SfM脚手架条件化确立为连接学习式pointmap预测与经典几何优化的实用接口。<br>
在ScanNet++、ETH3D、Tanks&amp;Temples及域外MV-dVRK上整体优于前馈重建、点token传播、深度补全和近期几何条件模型，低重叠与无重叠区域提升尤其明显。<br>
结果表明该方法在标准基准和跨域场景中均具竞争力，并为多视图三维重建提供了有效的SfM条件化范式。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41904">DesignOrbit: Exploring the Unseen Sides of a Design in Context from a Single Image</a><p>该论文针对建筑可视化中现有视频模型不足的问题，提出从单图及文本提示生成建筑在预期环境中360°轨道预可视化的DesignOrbit。<br>
◆ 系统提炼ArchVis输出需求，并据此设计新的训练流程。<br>
◆ 提出适合建筑师迭代设计流程的输入方式与上下文轨道视频生成模型。<br>
◆ 实现几何一致的未见侧面揭示，SfM评估中完整360°轨道成功率超最强基线3倍以上。<br>
◆ 真实建筑师用户研究中，DesignOrbit在超过90%的比较中被偏好。<br>
总体贡献在于将生成视频能力对齐实际ArchVis工作流，提升建筑方案快速原型与预可视化的可用性。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41374">Beyond Pairwise Similarity: Efficient Token Compression via Spatiotemporal Basis Construction in Video Large Language Models</a><p>论文指出仅靠token相似性不足以识别视频冗余，低相似token仍可能由其他token联合重构。为此提出免训练的MTRC压缩框架，通过构建紧凑时空基集合尽量保留视频信息。<br>
◆ 设计时间选择模块TSM，用前帧保留token重构当前帧，并将难以重构的token加入候选池。<br>
◆ 引入空间过滤模块SFM，用少量同帧token联合重构候选token，移除可共同表示的冗余内容。<br>
◆ 通过TSM与SFM协同实现更高效压缩，且无需训练即可适配VLLM。<br>
在四个基准和两个VLLM骨干上验证有效性与泛化性，LLaVA-OneVision上仅保留15%视觉token仍达未压缩模型100.2%平均准确率，并带来5.7倍LLM预填充加速。</p></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.39362">PerturbGS: Fast and Scalable Gaussian Splatting via Camera Perturbations</a><p>PerturbGS提出一种不依赖视角数量的快速可扩展3DGS重建框架，面向无位姿输入的稠密与稀疏视角。<br>
◆ 核心创新是将相机扰动作为暴露几何歧义的统一机制，在3DGS训练前和训练中均可使用。<br>
◆ 提出基于相机扰动的初始化CPI，通过扰动识别深度不一致点云并与重复点云一并剔除，获得紧凑初始化。<br>
◆ 提出基于相机扰动的自适应密度控制CPA，在输入与扰动视角下剪除低渲染贡献高斯，并按组致密化以抑制冗余增长。<br>
该框架在稠密视角下避免GPU显存耗尽，在稀疏视角下减少SfM配准失败及位姿和深度误差带来的伪影，生成更清晰的新视角。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.39121">Keystone: Proper Refinement Matters More Than Accurate SfM Initialization</a> · <a href="https://keystone-refine.github.io/">代码</a><p>论文提出Keystone，一个简单而通用的相机位姿精化框架，从任意方法（如VGGT等前馈重建网络）获得初始位姿，再利用局部特征匹配进行多轮三角化和Bundle Adjustment迭代优化。对于超出单次前馈处理范围的大场景，它将场景分成两组交叠块交替预测，并通过共享图像上的相似变换平均对齐到统一坐标系后整体精化。论文的核心发现是前馈位姿虽有噪声但已足够作为初始化，恰当的精化比追求高精度SfM初始化更重要。<br>
◆ 以多轮三角化和Bundle Adjustment统一精化前馈、经典及混合初始化，显著缩小不同初始化间的精度差距。<br>
◆ 设计交叠分块预测与相似变换平均对齐策略，使大场景和长视频能在统一框架中整体优化。<br>
◆ 证明含噪前馈位姿足以支撑高精度重建，并在镜头畸变、长视频等挑战场景中优于经典SfM和更复杂的混合流水线，为后续研究提供强基线。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36291">LiteCalib: Fast, Model-Agnostic Single-View Camera Calibration</a> · <a href="https://kocurvik.github.io/litecalib">代码</a><p>本文提出LiteCalib，一种快速且模型无关的单视图相机标定方法，核心是仅预测稀疏中间表示即可完成标定。<br>
◆ 发现稀疏中间表示足以拟合相机模型参数，替代已有方法依赖的稠密逐像素场，从而显著提升速度并保持精度。<br>
◆ 构建CommonsPano数据集，包含9891张宽松许可的公开全景图，并结合现有数据扩大训练规模。<br>
◆ 在直接标定精度以及相对位姿估计、SfM和三维重建等下游任务上系统评估，验证方法较此前最优方法更快且更准确。<br>
◆ 公开代码与数据集，便于复现和后续研究。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.30769">Observability limits of nonrigidity screening in structure from motion</a><p>论文针对稀疏SfM默认静态场景、但变形仍可能产生看似合理重建的问题，指出现有重投影误差汇总忽略了误差在点与视角间的排列信息。<br>
◆提出基于投影重投影残差的非刚性筛查诊断，先剔除可由小点/相机调整及随时间变化的简单空间趋势解释的成分，再衡量残差与固定时空模式的对齐。<br>
◆该诊断仅使用一次估计的SfM重建，定位为筛查证据而非物理变形估计。<br>
在四组合成管状数据中，它检出全部8个预设运动采集，而误差幅度汇总仅检出5或6个；每族阈值取其他三族最高静态分数，因此最高静态样本也会阳性。<br>
在20个外观与流程变化的重建变体中，同阈值下保持19个阳性、1个数值弃权。<br>
结果表明误差排列能揭示幅度汇总遗漏的不一致，可用估计相机、3D点和图像观测标记需进一步检查的合理重建。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34932">MERLoc: Robust Robot Localization in Dynamic Environments with Pose-Based Retrieval over 3D Gaussian Splatting References</a><p>MERLoc将单次度量3D高斯泼溅扫描转化为稠密的功能参考记忆，用于动态环境中的鲁棒机器人定位。<br>
◆在机器人可达空间按目标密度采样并离线渲染参考视角，预编码后使推理阶段无需参考编码器。<br>
◆采用基于位姿的检索，按空间邻近和观察方向选择参考，而非外观匹配，从而在存在先验时规避视觉歧义。<br>
◆渲染的参考记忆优于由Structure-from-Motion定位的真实图像缓存，减少对真实图像采集的依赖。<br>
◆在仿真和真实动态场景、一个经典与四个学习定位后端上，位姿检索多数匹配或优于外观检索，真实数据中九个后端/划分组合将位置RMSE降低15-60%。<br>
◆系统可在Jetson Orin NX上以5 Hz板载运行，并支持导航策略在有人员走动和物体挪动的走廊中成功通行。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34046">End-to-End Image-Goal Navigation for Agile Quadrotors via Recurrent State Distillation</a><p>本文提出首个面向未知三维环境的端到端图像目标导航策略，直接输出四旋翼推力与角速率，无需SLAM、VO、SfM等状态估计或独立速度控制器。<br>
◆创新点一：将单目图像目标导航从平面动作空间推进到敏捷四旋翼低级控制，实现图像到推力/角速率的直接映射。<br>
◆创新点二：设计四阶段训练流水线，融合几何与运动监督、特权教师蒸馏和端到端强化学习微调，训练递归视觉策略。<br>
◆创新点三：在未见环境中验证零样本真机部署，兼顾大规模仿真评测与真实室内飞行。<br>
在1000次未见环境飞行中达到82.3%成功率、成功飞行平均终端位置误差0.10米，真机未见室内25次试验零样本成功率84%。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33824">Revisiting Monocular In-Hand Object Scanning: Dataset, Pose Estimation, and Surface Reconstruction</a><p>本文针对单目手机视频的手持物体扫描（IHOS），提出数据集、位姿估计与表面重建一体化框架，以推动非专家用户的3D数字化。作者构建ToysRUs高质量数据集，包含4K超高清单目视频拍摄的多样小雕像，为IHOS提供真实基准。研究揭示IHOS中SfM面临连续帧基线小、大视角长程帧特征匹配稀疏及动态手部遮挡等关键挑战。<br>
◆提出按足够角度间隔采样子序列分别做SfM，并迭代拼接子轨迹为统一全局轨迹的位姿估计方案。<br>
◆提出遮挡感知2D Gaussian Splatting，通过不透明度渲染并在手部区域省略不透明度损失实现高保真表面重建。<br>
定量与定性实验表明，该框架在几何精度和光度保真度上显著优于神经隐式表示和3D基础模型等现有方法。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32231">ST-SfM: Spatio-Temporal Structure-from-Motion for Initialising 4D Gaussian Splatting</a><p>本文提出ST-SfM，一种面向同步标定多相机视频的稀疏时空SfM方法，为4D高斯泼溅提供包含运动信息的初始化。<br>
◆ 将场景分为静态与动态两分支，分别估计静态三维结构和动态四维点。<br>
◆ 静态分支在每相机时序中值图像上检测结构，经时序稳定性门控后沿极线匹配。<br>
◆ 动态分支以视频体中的时空兴趣点为候选，用HOG3D描述，并仅在极线与时间均一致的候选间匹配。<br>
◆ 采用拒绝不一致合并的并查集跟踪，并用RANSAC跨所有视角对三角化，得到静态3D点和含亚帧时间的动态4D点。<br>
用ST-SfM所得稀疏4D点云初始化4D高斯泼溅。<br>
在N3DV场景上，相较随机初始化，方法在PSNR、SSIM和LPIPS上均取得提升。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.38013">Depth Completion as In-Context Tabular Regression</a><p>本文把深度补全重新表述为上下文表格回归，提出无需补全专用训练、无参数更新的TabDepth，从图像与少量深度测量逐像素预测深度。<br>
◆仅用像素位置、颜色和自监督图像特征（均未见过深度），在NYUv2 500测量下取得0.117 m RMSE，接近零样本OMNI-DC的0.111 m并优于经典回归的0.168 m。<br>
◆可融合现成单目深度网络输出，在NYUv2、VOID及四个未见数据集的20种合成模式设置上超过OMNI-DC。<br>
◆无需任务特定改动即可处理深度超分辨和缺失区域。<br>
◆揭示精度取决于测量对场景的覆盖与一致性，并解释OMNI-DC在真实LiDAR和SfM输入上仍更准。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31516">InitFree-SfM: When Initialization-Free Bundle Adjustment meets Learned Structure-from-Motion</a><p>本文针对无初始化BA从随机初始化联合恢复位姿与结构时优化目标与重建精度不匹配的问题，指出现有InitFree BA在现代SfM基准上难以获得准确重建，并表明引入学习度量深度可显著提升实用性。<br>
◆提出完整无初始化SfM流程InitFree-SfM，融合学习对应、度量深度、深度一致轨迹构建与联合度量优化。<br>
◆提出深度增强OSE目标dOSE，在OSE方向约束之外增加地标沿视线方向的定位约束。<br>
实验表明该方法大幅优于现有InitFree BA，并在包括低重叠图像集的挑战场景中达到与成熟SfM流程相当的精度。<br>
分析进一步挑战以往对代理目标的过度强调，揭示几何约束对准确重建起核心作用，OSE优化带来额外提升。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26493">SGAR: Feed-Forward 3D Reconstruction via Sparse Geometry-Guided Attention</a><p>论文针对前馈三维重建中密集全局注意力随视图数平方增长的问题，提出从运动恢复结构视角看多数密集计算并不必要，因为三维结构源于二维几何匹配区域。<br>
◆提出SGAR，用几何相似性引导的稀疏注意力替代密集全局注意力，使每个patch token仅关注其他视图中少量相关token。<br>
◆设计轻量级可学习key选择模块，预测跨视图token的三维邻近关系，从而为稀疏注意力选取几何相关token。<br>
◆该方法具有通用性，可通过微调应用于不同前馈重建模型。<br>
实验表明SGAR在稠密和稀疏方法中速度最快、稀疏方法中最准确，在1000视图下比密集注意力快至多12倍并保持稳定位姿精度，同等时间预算下重建更完整几何。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26083">Reference-Twist-Based Velocity-Domain Spatiotemporal Calibration for mmWave Radar, Event Camera, and IMU</a><p>论文针对毫米波雷达、事件相机与IMU跨模态标定中目标、特征、点云或位姿关联难以建立的问题，提出参考twist条件下的速度域时空标定框架。该方法利用刚性套件共享运动，将雷达多普勒、事件法向流和惯性测量回归到同一可信参考体twist，联合估计相对旋转、杆臂、时间偏移及传感器偏置与尺度，无需人工靶标、运动恢复结构或跨模态点云配准。<br>
◆ 将参考体twist作为条件输入而非待标定传感器，建立参考条件化的速度域跨模态标定模型。<br>
◆ 对比联合估计与参考条件估计，推导条件可辨识性、CRLB级协方差和偏差界，并明确条件信息有效的工况。<br>
◆ 利用室内和森林轴分离运动数据系统评估初始化、时间对齐、运动退化、参考输入敏感性和残差一致性。<br>
由于参考不增加物理可观性，估计仍受参考精度、同步、运动激励和投影多样性约束。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23051">Refin3R: Geometry-Guided Refinement for Feed-Forward 3D Reconstruction</a><p>Refin3R针对前馈三维重建点图跨视角不一致且精度不足的问题，提出用SfM点精化点图并将SfM几何传播到图像网格。其双分支架构让2D分支借助几何感知骨干特征扩展SfM覆盖，3D分支对所有视图SfM点推理以捕获多视图结构，两分支双向交换信息并联合精化每个视图，输出密集准确点图。<br>
◆ 以SfM点引导前馈点图精化，并将SfM几何传播到图像网格，而非仅作辅助输入。<br>
◆ 设计2D-3D双分支架构，分别扩展SfM覆盖范围并推理多视图SfM结构。<br>
◆ 通过两分支双向信息交换实现逐视图联合精化，生成密集且准确的点图。<br>
实验表明，Refin3R在ScanNet++、ETH3D、Tanks&amp;Temples及域外人体和手术场景中精度持续领先，且快于最强几何引导基线。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20502">Pointillist Maize: 3D Reconstruction of Field-Grown Maize Using RGB UAV Imagery</a><p>本文评估消费级无人机RGB视频结合SfM与MVS能否重建田间玉米并恢复可识别器官，系统考察飞行轨迹与帧采样对重建质量的影响。<br>
◆验证了该流程可恢复叶片、茎、雄穗分枝、果穗、花丝和气生根等田间玉米器官级结构。<br>
◆通过等帧对比量化了单轨道与ribbon skirt轨迹在点云集中度、可见空洞和孤立散点之间的取舍。<br>
◆揭示增加蛇形航线和提高帧采样率能降低密植苗行渲染空洞，但也会因植株运动增加点云弥散。<br>
◆展示curlicue轨迹可在另一田块区分单株且无明显重复结构，同时指出土壤表面仍存在较大空洞。<br>
◆明确当前重建在定量表型前仍需独立几何验证，并给出采集策略、重建完整性与点弥散之间的权衡。</p></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2611.19901">Remember, Replay, Adapt: Learning from Past Experience in Online Vision-and-Language Navigation</a><p>论文针对在线VLN中已有反馈未被充分利用的问题，受人类情景记忆启发提出R2A在线适应框架，持续复用成功与失败导航经验进行策略学习。<br>
◆ 提出成功-失败记忆SFM，保留带反馈的成功和失败导航片段，并依据新指令检索任务相关经验，使历史反馈指导后续导航。<br>
◆ 提出先验锚定适应PAA，以冻结预训练策略为锚，相对其强化成功轨迹、抑制失败轨迹，并正则化行为漂移。<br>
二者结合实现了无需源域数据和专家监督的持续反馈复用与稳定策略适应。<br>
在REVERIE、R2R、R2R-CE及五个导航骨干上实验验证一致提升，REVERIE验证未见集上DUET的SR从46.98%升至69.84%，SPL从33.73%升至50.98%。</p></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18850">Interpreting JWST UV luminosity functions and angular correlation functions via a &quot;universal language&quot; for high-redshift galaxies</a><p>论文提出连接暗晕质量、恒星质量、恒星形成率和UV星等的“通用语言”，以跨模型与数据一致定义的条件分布链，并用五个流体模拟构建宽先验，联合z&gt;6 JWST的UV光度函数与角相关函数推断星系种群参数。<br>
◆ 建立可跨模型与观测同口径比较的柔性星系种群框架，缓解不同物理过程却给出相似压缩统计量而难以判别的问题。<br>
◆ 联合UV LF与质量完备的ACF进行贝叶斯推断，发现大SHMR弥散被ACF显著压低。<br>
◆ 在模拟先验下得到SFMS恒星形成时标约一个暗晕动力学时标，且SFMS弥散随恒星质量降低而增大，并量化其为固定暗晕质量下UV星等随机性的主源（MUV=-20处约61%，SHMR约36%）。<br>
◆ 贝叶斯模型选择未发现SHMR随红移演化或SFMS斜率偏离1的证据，且z~20预测UV LF比候选体估计低数个量级，指出z≥14 UV LF估计需达成共识。<br>
整体上，该工作提供了统一、可检验的高红移星系统计建模与解释框架。</p></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18256">Deep Bundle Adjustment</a> · <a href="https://cphjsn.github.io/deep-ba/">代码</a><p>DeepBA提出一种图神经网络，将捆绑调整摊销为可学习的图网络，从任意数量视图的2D匹配中恢复相机位姿、内参和场景结构。它不逐场景求解非线性最小二乘，而是基于几何残差迭代精化估计，并能从冷启动收敛。模型采用尺度不变监督（真值旋转、平移方向、内参及重投影自洽），可混合任意度量单位数据集，且与匹配器解耦。<br>
◆ 将BA摊销为学习式GNN，用几何残差迭代精化位姿、内参和结构，无需逐场景非线性优化与细致初始化。<br>
◆ 采用尺度不变监督和重投影自洽，支持任意度量单位数据集混合训练，并实现与匹配器解耦。<br>
◆ 仅2.04M参数即优于已有学习式SfM，在多数位姿指标和重建上领先，中等精度下与经典SfM相当、随视图数增加耗时反超，并接近VGGT等大模型但模块化更强。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11809">Budget-aware Correspondence-driven View Selection for Real-time 3D Perception of Mobile Robots</a><p>本文提出预算感知、对应关系驱动的视图采样算法BCVS，用于移动机器人实时3D感知中的在线图像序列过滤。<br>
◆ 不依赖完整SfM流程或相机位姿估计，仅用纯对应关系评分选择视图，在保持几何稳定性所需重叠的同时优先选择新颖视图。<br>
◆ 根据用户给定预算迭代选取最独特帧并抑制近重复帧，生成紧凑子集以保持连通性并最小化重建损失。<br>
◆ 算法CPU上可达22+ FPS，支持在线过滤，并在紧预算下优于CPU友好基线，预算增大时仍具竞争力。<br>
基准实验验证了BCVS在紧预算下的性能优势与可扩展性。<br>
大型航空和海洋机器人实地试验表明，其可减少最高16%冗余，同时保持稳健SfM配准和高质量3D重建。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11770">Towards Rotation-Only Imaging Geometry: Multi-View Pose Estimation</a><p>本文提出以旋转为核心的多视图位姿估计框架，将全局旋转估计与全局平移恢复统一到仅旋转成像几何中。<br>
◆提出GRAM，直接利用初始相对旋转和内点匹配，通过最小化边级旋转仅代数残差估计全局旋转。<br>
◆用单阶段替代传统两视图相对位姿优化加旋转平均流程，减少分步误差累积。<br>
◆将仅旋转成像几何扩展至多视图，提出MORE，以多视图旋转仅重投影误差非线性精化全局旋转。<br>
◆提出ART，从LiGT约束推导局部尺度三视图平移，并用加权最小二乘恢复全局平移。<br>
合成与真实实验验证了方法在精度、鲁棒性和效率上的优势。</p></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2611.10637">VAComp: View-Aware Full Projector Compensation</a> · <a href="https://realkaizhou.github.io/VAComp/">代码</a><p>VAComp是首个面向移动观看者、裸眼场景的视角感知全投影仪补偿框架，可在观看者移动时实现虚拟物体替代真实物体或视角一致的外观与材质修改。<br>
◆ 针对SfM全局尺度未知问题，引入度量标定作为参考恢复全局尺度。<br>
◆ 针对与投影仪反向相机的标定难题，设计分别面向RGB相机和深度相机的双棋盘标定方案。<br>
◆ 提出两种非迭代混合方法VAComp-SD和VAComp-SI，将基于2D高斯、视角条件化的几何校正与学习式光度补偿结合。<br>
◆ 两种方法均通过单次前向推理预测补偿图像，无需逐帧迭代优化，其中VAComp-SD支持实时更新，VAComp-SI达到交互级速率。<br>
真实实验验证两种方法具有有竞争力的补偿质量与运行效率。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.10241">OfficeTwin: Realizing 3D Reconstruction of Redundant Scenes through Partial Viewpoint Perception</a><p>OfficeTwin面向机器人原生采集的冗余办公场景，解决部分视角、弱纹理和重复结构下难以获得仿真可用3D模型的问题。它提出将不完整单目观测转化为仿真就绪数字孪生的机器人原生重建框架，并强调对象身份、物理属性与水密体积等下游需求。<br>
◆ 先施加度量与结构约束，使重建结果具备真实尺度和结构一致性。<br>
◆ 利用办公室重复隔间的结构冗余，将多次部分观测配准到共享规范帧，以互补信息恢复单视角遮挡几何，避免生成式幻觉。<br>
◆ 在真实办公室扫描中把每个隔间重建为独立、水密、度量的实体，性能优于前馈重建和生成式基线。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07498">Degree-Equalized View-Graph Selection under Tight Pair Budgets</a><p>本文针对SfM中全量图像对匹配呈二次增长、需在紧预算下筛选视图图的问题，指出一次性选择器常忽略各图像已获配度数，导致边集中在少数图像并影响重建。作者提出无需训练的贪心规则Degree-Equalized Allocation（DEAL），在选择过程中对端点已被充分覆盖的图像对进行指数式降权，以实现度数均衡的视图图选择。<br>
◆ 将“已分配度数”纳入预算化视图图选择，缓解覆盖选择器的度数集中问题。<br>
◆ 设计无训练的指数降权贪心分配规则，可直接增强同一先验下的一次性选择器。<br>
◆ 在九个1DSfM数据集B=2N上将同先验选择器从0.776提升到0.929，并在标准基准取得无训练选择器最高均值0.875。<br>
实验表明DEAL在共享后端下接近SfM监督边先验的平均注册图像比例（0.929对0.930），且无需训练。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06020">METRIC-GS: Selective Metric-Scale Estimation for 3D Gaussian Splatting</a><p>论文提出METRIC-GS，一种面向真实室内照片的3DGS选择性度量尺度估计器，从重建自身语义内容读取尺度，并在证据不足时显式拒绝。现有分位数启发式与度量深度对齐在真实采集上分别误差约27%和35-71%，难以可靠部署。<br>
◆ 选择性尺度估计与弃权机制：用inlier-mass检验将薄证据转为弃权，并作为路由到重型度量模型的条件。<br>
◆ 可见性感知投票与实例尺寸先验：冻结2D教师为高斯标注，融合门、桌、地板到天花板等类别尺寸先验。<br>
◆ 鲁棒最大似然融合：在实例级先验上稳健估计尺度，提升可作用场景数且不降部署精度。<br>
在ScanNet++ 47场景上，单估计器把平均误差从21.1%降至16.6%（实际作用28场景为9.3%，约11秒/场景），仅将弃权样本路由到MASt3R即可匹配全量运行且调用少60%；在自有手机和无人机采集上作用场景均提升、无退化，并指出前馈度量模型的公开分数并非部署估计。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05361">Visibility-Aware Reference Generation for Benchmarking Visual 3D Reconstruction in Vegetation-Rich Environments</a><p>本文面向植被丰富户外环境中视觉三维重建与深度估计缺乏几何真值、完整扫描成本高的问题，提出一套可复用的LiDAR参考生成流程，用于评估前馈视觉几何模型的零样本性能并与传统SfM方法对比。该流程复用现有多传感器定位数据集的相机图像、LiDAR扫描和参考位姿，生成逐视图深度图与可见参考点云。<br>
◆提出LargeDepth-Gap Visibility Score（LDGVS），用于累积LiDAR点云的逐点可见性过滤及Hidden Point Removal的自动尺度选择。<br>
◆构建结合HPR与LDGVS的可见参考点云生成方法，在TartanAirV2和TartanGround上相较Poisson表面重建，在相近绝对相对误差下保留约三倍点密度。<br>
◆将流程应用于BotanicGarden并系统比较深度估计与三维重建方法，揭示前馈方法稠密高效但重建可能出现重复结构，SfM几何更一致但稀疏且在植被场景更易失败。<br>
作者将发布基准工具包与数据集，为植被场景三维重建评测提供可复现参考。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05084">Sparse Anchors for Visual Multi-Session Registration in Changing Environments</a><p>本文面向环境显著变化下的视觉多会话配准，解决仅部分轨迹可获得可靠跨会话对应时，查询会话难以完整配准到参考地图的问题。方法以稀疏可靠绝对位姿约束为核心，并结合会话内相对位姿信息实现完整轨迹配准。<br>
◆提出稀疏绝对锚点与会话内相对位姿约束融合的配准框架，在跨会话可匹配内容有限时仍能恢复完整轨迹。<br>
◆利用序列一致性筛选视觉位置识别、局部特征匹配和几何验证产生的绝对对齐假设，剔除与共同查询—参考对齐不一致的假设并保留可靠锚点。<br>
◆将绝对锚点通过高斯特征场进行featuremetric细化，并与会话内相对位姿约束共同纳入鲁棒位姿图优化。<br>
在HILTI26建筑工地15组跨会话实验中，该方法取得1米内94.4%、5米内100.0%的召回率，显著优于独立图像定位和独立重建SfM几何直接配准，证明稀疏可靠锚点可实现准确且完整的轨迹配准。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03098">Ray-SCR: Generalizing Scene Coordinate Regression Across Camera Models</a> · <a href="https://jaeminch0.github.io/ray-scr-generalizing-scene-coordinate-regression-across-camera-models/">代码</a><p>针对现有场景坐标回归（SCR）模型在全景、鱼眼或强矫正等不同相机模型间泛化差的问题，论文提出轻量扩展Ray-SCR。该方法将局部视觉特征条件化到标定视线，并用浅层局部Transformer精炼邻域视线条件特征。<br>
◆ 在视线空间中直接构建监督，并以稀疏SfM点作为度量锚点，跨视角和跨相机模型连接观测。<br>
◆ 用全景建图序列构建单一场景表示，使模型能定位针孔、鱼眼和全景等差异显著相机拍摄的查询图像。<br>
◆ 在多种SCR架构及多相机数据集上显著提升跨相机泛化能力，取得 challenging 跨相机设置下的 state-of-the-art 定位性能。<br>
实验表明，Ray-SCR的核心贡献在于以视线条件化和射线空间监督统一跨相机表示，从而有效缓解视场、畸变和重采样导致的像素位置差异问题。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02937">RESONATE: a Real Social Navigation Testbed for Autonomous Service Robots</a><p>RESONATE提出了一个面向自主服务机器人真实社交导航的可复现测试床与基准。<br>
◆基于统一机器人平台、共享ROS 2软件栈、精确轨迹真值和结构化社交交互场景，构建了真实世界可复现基准。<br>
◆设计8类场景、每类5次重复和8种控制器配置，完成320次物理实验，并提供可复用基线与数据。<br>
◆融合定量导航与社交指标及参与者主观评估，联合衡量效率、安全、舒适和感知社交行为。<br>
◆实验揭示不同方法的场景依赖权衡，并识别DWA加高斯社会代价图较可靠、SFM-MPPI在鲁棒性、导航效率和社交接受度间平衡最佳。<br>
◆提供一致的评估协议、基线、数据和测试床，推动社交感知导航研究发展。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02857">Solv3R: 3D Looped Transformer as a Multi-view Solver</a> · <a href="https://ubc-vision.github.io/solv3r/">代码</a><p>论文提出Solv3R，一种循环Transformer，可学习从当前估计状态继续求解多视图几何，从而支持重建的扩展与细化。<br>
◆ 其更新算子与迭代次数无关，能联合更新已精炼视图和新引入视图，而不必区分各视图的“已求解”程度。<br>
◆ 通过训练该算子在持续迭代中保持准确重建并纠正不准确状态，模型可细化固定图像集合并融合新观测。<br>
◆ 已求解视图的表示可缓存并跨迭代复用为几何上下文，实现紧凑高效的键值缓存。<br>
◆ 单一学习求解器无需任务特定训练或模块，即可统一支持离线重建、增量重建、重定位和流式重建。<br>
作者还分析了求解器动态并与最先进方法比较，验证了上述多任务统一能力与效率优势。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.02203">Depth Anyviewpoint? Evaluating Monocular Depth Over Viewpoint Sequences</a><p>本文针对单目深度模型仅预测仿射不变深度、在视角变化下空间一致性与度量可解释性不足的问题，提出面向移动相机视频序列的系统评估方法。<br>
◆构建基于移动相机视频序列的单目深度评估协议，用于检验模型在视角变化下的预测一致性。<br>
◆利用structure from motion将模型输出锚定到场景度量深度，从而在真实视频上评估其度量对齐能力。<br>
◆在多样真实世界视频上开展实验，揭示现有单目深度基础模型在长时间跨度上保持时间与三维一致性的开放挑战。<br>
◆进一步指出将SfM直接作为单目深度度量接地工具所面临的困难。<br>
总体而言，论文建立了可操作的视角序列评测流程，并暴露了可广泛应用的单目深度基础模型在一致性与度量接地方面的关键缺口。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41852">MFlowAudio: Efficient Text-to-Audio Synthesis via Mamba-based Stateful Flow Matching</a><p>MFlowAudio提出一种基于Mamba的潜在音频生成框架，将Flow Matching的连续时间建模与定制TCMamba主干结合，以解决Transformer扩散模型自注意力二次复杂度对长音频合成的瓶颈。<br>
◆设计TCMamba双扫描机制：TimeMamba以线性复杂度捕捉长程因果依赖，ChannelMamba建模谐波结构等跨通道相关性。<br>
◆提出Stateful Flow Matching范式，天然支持分块训练与流式生成，并保持O(1)缓存复杂度且不引入额外计算开销。<br>
◆设计新的引导机制，缓解提示词语义在线切换引发的向量场碰撞，实现细粒度可控合成。<br>
实验表明MFlowAudio生成保真度与先进基线相当，同时生成加速超过14.5%，并支持恒定1.8秒延迟的感知无缝流式合成。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41490">OASIS II: The Ionized Gas Traces Feedback-Driven Declines into the Quiet Side of Bursty Star Formation at z &gt; 4</a><p>本文用54个z&gt;4低质量星系的NIRSpec/PRISM光谱，比较Balmer线SFR与100 Myr恒星连续谱平均SFR，测量静息相进入时标及电离气体响应，发现静息期约100 Myr、恢复更快，且下降快于被动气体耗尽，支持反馈驱动。<br>
◆联合近期与100 Myr平均SFR识别mini-quenched和lulling星系，测得静息相约100 Myr且恢复快于下降。<br>
◆发现[OIII]/[OII]随SFMS位置下降，但更紧密追踪SFR10/SFR100，表明电离气体记录近期SFR变化。<br>
◆发现SFMS下方仍在上升的星系高电离，支持较少且较软电离光子照亮被早期恒星形成耗尽的气体。<br>
◆证明lulling星系ISM条件独特，并将静息相归因于驱逐或抑制气体的反馈，确立电离气体可示踪爆发周期位置。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41489">OASIS I: Spectroscopy of Mini-Quenched and Lulling Galaxies Constrains the Quiet Side of Bursty Star Formation at z &gt; 4</a><p>论文利用JWST Cycle 3 OASIS项目对z&gt;4星系开展28小时深曝光NIRSpec/PRISM光谱，系统搜寻爆发式恒星形成周期中被抑制的“安静”阶段，而非依赖偶然发现。<br>
◆系统识别3个mini-quenched星系（低于SFMS 1.2-1.7 dex且无Balmer发射）、5个lulling星系和17个近主序星系，覆盖完整爆发周期。<br>
◆证明光谱不可替代：10个测光候选中有7个并非抑制星系，测光会高估当前SFR且无法区分lulling与mini-quenched。<br>
◆发现抑制星系并不罕见，在非按恒星形成状态选择的样本中占z=4-5.5、logM*=8-9.5星系的29%，数密度约1.6×10^-3 Mpc^-3 dex^-1，远高于模拟预期且质量更高。<br>
◆揭示抑制阶段较持久：越低于SFMS的星系Balmer断裂和恒星年龄越老，lulling约30 Myr、mini-quenched超过100 Myr，且E(B-V)&lt;0.2符合气体库耗竭。<br>
结论是z&gt;4的抑制阶段既不罕见也不短暂，而是早期星系成长中常见且持续的一部分。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.40796">NGDEEP: Anchoring the $0.5 &lt; z &lt; 3.5$ Star-Forming Main Sequence at Low Stellar Masses with Ultradeep JWST/NIRISS WFSS</a><p>本文利用JWST/NIRISS WFSS在NGDEEP场对0.5&lt;z&lt;3.5星系开展超深Hα/Hβ光谱观测，探测到HUDF中暗至m_F150W约28等的星系，使低质量星系（z=0.5时logM*/M⊙≳7，z=3.5时≳8）的恒星形成研究成为可能。<br>
◆ 首次在如此低质量、宽红移范围内用Hα/Hβ锚定短时标（约10 Myr）的恒星形成主序，并对284个&gt;3σ探测星系测量尘埃校正SFR_Hα。<br>
◆ 发现Hα主序本征弥散约0.35–0.5 dex，在z&lt;2.5时比UV基（约100 Myr）主序高约0.2–0.4 dex，表明短时标星暴是弥散增大的重要来源。<br>
◆ 观测到的Hα主序弥散在1.5&lt;z&lt;2.5、logM*/M⊙&lt;9处比FIRE模拟预测高约0.25 dex，提示低质量星系在≲10 Myr尺度上比理论预期更具爆发性。<br>
这些结果为低质量星系短时标恒星形成历史及主序弥散起源提供了关键观测约束。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38836">Environmental Quenching of Satellite Galaxies out to z~0.4 with GAMA and DEVILS</a><p>本文利用GAMA与DEVILS在星系属性和环境度量上的一致处理，将卫星星系环境淬灭研究拓展到z~0.4，并降低跨巡天比较的系统偏差。<br>
◆ 实现GAMA与DEVILS之间采用一致样本选择和环境指标的跨红移卫星星系淬灭比较。<br>
◆ 以投影相空间作为入群时间代理，定量刻画淬灭比例演化及卫星星系相对恒星形成主序的偏离。<br>
◆ 测得卫星星系入群后恒星形成率相对SFMS以约0.14 dex/Gyr的速率持续下降。<br>
◆ 发现早型和晚型卫星星系均呈类似下降趋势，且两巡天间无显著红移演化，表明过去约45亿年群团环境对卫星恒星形成活动影响相当。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36876">HoloRecon: Incremental Reconstruction of Long-Range Panoramas with Global Consistency</a> · <a href="https://zhuoxiaoli.github.io/HoloRecon_page/">代码</a><p>本文提出HoloRecon，一个面向长序列全景场景的增量重建框架，将ORB稀疏全景建图前端与微调前馈重建模型耦合，以兼顾准确定位和全局一致稠密建图。<br>
◆ 利用前馈模型预测的局部几何对远距离回访的ORB特征匹配进行3D验证，从而在重复结构和部分重叠困难下建立长程相机约束。<br>
◆ 用稀疏地标校准预测深度，并将验证后的远距离连接加入全局位姿图优化，再用校正位姿更新稠密几何。<br>
◆ 提出PanoRecon七场景基准，涵盖重复建筑、大/小回环，并提供参考相机位姿与LiDAR几何用于全局一致性评测。<br>
该方法在评测中取得最低平均绝对轨迹误差和较高F-1 Score，验证了其长程全景重建的全局一致性。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.35554">Metric Scale for Insta360 Structure-from-Motion from the Camera&#x27;s Embedded IMU</a><p>本文评估Insta360 X5/X6内置1 kHz IMU作为自包含度量尺度来源，替代手机ARKit/ARCore位姿，通过线性视觉惯性对齐从SfM位姿恢复尺度。<br>
◆提出仅依赖360相机内置IMU的自包含度量尺度恢复方案，摆脱对外部手机位姿的依赖。<br>
◆完成IMU噪声、相机-IMU同步、加速度计尺度因子和偏置稳定性表征，并从数据估计相机-IMU旋转与帧时序。<br>
◆发现全测量共享重力和加速度计偏置会使尺度平均高估3.4%，提出分段独立估计再平均以消除偏差。<br>
◆在LiDAR、基准轨迹和生产测量中系统验证，惯性尺度平均绝对误差0.74%，优于手机尺度的1.94%。<br>
◆完成窗口构建消融及与单目度量深度网络比较，并分析生产数据中惯性尺度与手机尺度差异的来源。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35621">Synthetic Deformable Tubular Benchmark: A mechanically annotated dataset for evaluating deformable 3D reconstruction</a><p>本文提出合成可变形管状基准，并发布基于LumenMorph开源工具生成的5580张RGB图像及多条件场景、匹配外观变体和公开评估接口。<br>
◆公开接口系统提供相机位姿、几何、深度、形变场、持久材料对应和离散有限元记录，支持可复现的形变三维重建评测。<br>
◆持久三角身份与材料权重可跨帧追踪同一表面位置并查询其三维轨迹，且独立几何与机械检查用于核验标注和生成模型的一致性。<br>
◆通过SfM、光流和给定几何位移插值研究，该资源能区分配准覆盖与几何精度、揭示相机和表面运动效应，并检验机械先验的收益与失配。<br>
◆公共读取、评估契约和可配置生成器支持复用扩展，同时区分数据完整性、固定环境重复性和保留预测分数回放的验证范围，提供受控合成参考但不声称解剖或临床真实。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35522">Generative Structure from Motion with Native 3D Diffusion</a> · <a href="https://dotb1ue.github.io/GenSfm/">代码</a><p>GenSfM 将基于图像的3D重建与原生3D扩散模型统一起来，用于从少量未标定视图联合恢复物体3D结构和相机运动，避免重建与生成两阶段拼接导致的误差级联。<br>
◆ 提出多模态扩散Transformer，在共享自注意力下联合去噪形状潜变量与每视图位姿潜变量，使生成几何既受输入视图约束，又能借助物体级先验推断未观察区域。<br>
◆ 设计紧凑的3D原生UV-volume tokenization，使联合序列在增加视图时仍保持较小规模，提升多视图联合建模效率。<br>
◆ 引入位姿感知细化阶段，在恢复的相机位姿下采样逐体素图像特征，进一步优化几何与纹理。<br>
在Toys4k和GSO上使用4个未标定视图时，新视角PSNR提升3.2至4.5 dB，中位Chamfer距离降低2.8至3.8倍，输入视图位姿恢复达到96%以上Acc@5°，且无需外部位姿估计骨干、后处理优化或已知内参。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35501">Learning Scene Coordinate Reconstruction from Unposed Images via Pose Graph Optimization</a><p>论文提出一种混合框架，将位姿图优化（PGO）引入ACE-Zero，用于从无位姿图像中学习场景坐标重建并优化相机位姿。该方法针对ACE-Zero缺乏全局和多视图一致性约束、易产生位姿漂移和错位的问题，利用ACE-Zero预测的场景坐标直接构建位姿图并提取相对位姿约束。<br>
◆ 将PGO集成到ACE-Zero中，形成学习推理与全局几何优化互补的混合结构，以抑制错误优化和位姿漂移。<br>
◆ 直接从ACE-Zero输出构建位姿图，从预测场景坐标中提取相对位姿约束，避免依赖额外位姿标注。<br>
◆ 引入不确定性感知优化策略，利用对极几何和光流一致性等几何先验估计置信度，提高优化鲁棒性。<br>
实验表明，该方法提升了无监督结构运动恢复中位姿估计的鲁棒性和准确性，说明全局几何推理能有效补充学习式推理。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.34845">PosePlaner: Denoising Any Feed-Forward Pose Predictor from Pairwise Planar Geometry</a><p>现有前馈多视图位姿预测器将对应、几何与位姿纠缠在单次前向中，难以在测试时利用几何证据校正，主要依赖监督微调。本文提出PosePlaner，将位姿细化建模为条件生成，用流匹配重新耦合粗几何匹配与初始位姿，并融合多个位姿假设形成连续数据驱动的RANSAC式投票。<br>
◆ 以流匹配重新耦合对应与位姿，把位姿精化转化为条件生成问题。<br>
◆ 以粗几何匹配和初始位姿为条件，融合位姿假设得到单一精化估计，提供RANSAC投票的连续数据驱动类比。<br>
◆ 仅在两视图数据上高效训练，却能作为任意前馈n视图流式位姿估计器的周期精化器且无需重训。<br>
◆ 实验证明其能纠正前馈预测失败、提升基于对应求解器，并减少长流式序列的累积漂移。</p></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34403">No Cones, No Duals: A Fast and Scalable Solver for NRSfM</a><p>本文提出一种快速、可扩展的NRSfM求解器，避开传统SDP锥求解与ADMM形状恢复，从而克服长序列和密集轨迹下的扩展性瓶颈。<br>
◆ 旋转估计采用可微欧氏校正，直接优化每条序列的小规模因子，并用行极投影将相机块映射为最近的行正交矩阵。<br>
◆ 形状估计提出展开式谱近端求解器，在重排形状域中结合重投影梯度步与加权奇异值收缩。<br>
◆ 该求解器引入FISTA式重启与延续策略，并将经典谱收缩嵌入固定的可微求解框架，同时保持NRSfM几何约束。<br>
◆ 方法类别无关、无需外部训练数据，且自然映射到适合现代加速器的线性代数原语。<br>
在稀疏、密集、噪声、缺失数据和长序列基准上，它以有竞争力的精度实现显著加速，密集序列最高达7至1000倍运行时提升。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32976">FlexGlue: Sparse-to-Dense Feature Matching and Visual Disambiguation</a> · <a href="https://github.com/cvg/flexglue">代码</a><p>本文提出FlexGlue，一种面向非对称稀疏到稠密匹配与视觉消歧的神经网络，旨在同时解决稀疏匹配重复性不足、稠密匹配开销大以及仅用匹配对训练导致难以拒绝视觉对称误匹配的问题。<br>
◆ 采用稀疏到稠密匹配范式：仅输入第一幅图的点坐标，在第二幅图稠密像素中搜索有限对应，兼顾稀疏匹配的速度与稠密匹配的亚像素精度。<br>
◆ 将匹配与消歧统一在同一网络中：在估计对应坐标的同时判断并拒绝非匹配对，提高对视觉对称等错误配对的高精度拒绝能力。<br>
◆ 通过有限对应搜索实现快速且有效的匹配与消歧，在多个数据集上推进相对位姿估计的Pareto前沿，并在SfM和视觉定位中显著优于现有方法，代码已公开。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.25068">Localization and Neural Splatting on the Edge: An FPGA Scene Memory for Robots</a><p>LENS是部署在AMD KR260上的低功耗FPGA/ARM边缘场景记忆加速系统，将ACEsplat风格相机定位与近邻视图渲染带到无桌面GPU的机器人平台，核心不是提出新场景模型，而是让两个主导内核与板级数据路径协同设计。<br>
◆ 设计INT16 SCR加速器，在25.42 ms内保持DSAC*定位精度，解决SCR姿态敏感带来的边缘部署难题。<br>
◆ 设计位精确定点有序3DGS渲染器，将alpha透射率改写为log-sum-exp递推，并剔除可证明无用的流式高斯。<br>
◆ 全部延迟、功耗和质量结果均板级实测，实现相对Jetson Orin NX每瓦性能1.9至5.7倍提升，功耗约四分之一。<br>
渲染质量上，Cambridge达34.11 dB高于ACEsplat的33.20 dB，RealEstate10K达27.84 dB高于26.11 dB，十个Wayspots场景均达目标。<br>
其端上训练可达ACEsplat级质量，但时间和能耗仍不及GPU，指明未来训练加速器的边界。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31321">MVLoMa: Multi-View Local Feature Matching with Any Geometry Foundation Model</a><p>MVLoMa将局部特征匹配从图像对扩展到由中心图像和多个邻域构成的稀疏星图，用单次前向完成中心图与所有邻居的匹配，避免逐边重复计算并利用多视图互补几何证据。<br>
◆ 使用冻结的多视图几何基础模型联合描述星图内所有图像，并把跨视图几何上下文注入局部描述子。<br>
◆ 设计每视图自注意力和双向中心—邻域交叉注意力，在一次前向中联合匹配中心图与所有邻居。<br>
◆ 仅从深度有效且相互可见的稠密warp生成正对应，并显式惩罚违反对极几何的高置信匹配，同时支持DA3、π^3、VGGT、VGGT-Ω等冻结几何编码器。<br>
在HyperSim、ScanNet++、Mip-NeRF 360和Tanks and Temples的25视图星图上，该方法在三个阈值下取得最佳宏平均相对位姿AUC（58.65/85.41/90.99），匹配速度比顺序评估24条中心—邻域边快2.20倍。<br>
受控消融进一步分离了几何感知描述子、可见性过滤、几何负监督和联合多视图推理的贡献。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28190">CrossFit-GS: Out-of-Fold Pose Estimation for COLMAP-Free 3D Gaussian Splatting</a><p>CrossFit-GS提出一种延迟提交的渐进式无位姿3DGS框架，可在无COLMAP/SfM条件下从无位姿图像序列直接重建场景。<br>
◆将输入序列划分为交错子集并维护两个互补子图，使候选位姿在从未用目标帧优化过的冻结对侧子图上交叉细化，从而获得独立几何参考。<br>
◆引入棋盘验证和空间覆盖保障机制，拒绝不可靠位姿更新，仅将验证通过的位姿提交到所属子图，以打断畸变地图误差自增强循环。<br>
◆在轨迹精炼后丢弃中间子图，并利用固定的精炼位姿从头训练最终全局表示，避免中间误差残留。<br>
实验表明该方法在多个基准上显著降低累计轨迹漂移，并稳定提升相机位姿估计与新视角合成性能。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.21090">RoboCloth: A Large-Scale Real Cloth Material Dataset for Neural Reflectance Reconstruction</a><p>RoboCloth提出了一个大规模真实布料材质数据集，包含500种布料在机器人控制相机与光照下采集的约580张HDR帧，覆盖广视角-光照半球。数据经SfM细化相机位姿并对齐机器人坐标系，提供每材质稀疏几何和结构化逐点反射观测，可直接用于神经材质训练。论文设计两阶段神经重建流程，先训练共享MLP解码器学习布料材质先验，再冻结解码器并为目标材质拟合2048x2048密集潜纹理。在自留出材料和UBO2014基准上，该方法优于现有测量反射数据集训练的解码器及解析PBR拟合，并能迁移到未见采集系统。数据集、标定文件、观测张量和训练测试划分以CC BY 4.0在Hugging Face Hub发布。<br>
◆构建了机器人控制采集的大规模真实布料反射数据集，覆盖丰富视角-光照条件并提供标定与结构化观测。<br>
◆提出两阶段神经材质重建方法，利用数据先验实现密集潜纹理拟合和跨采集系统迁移。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23829">Ionic switching between supermagnetic states</a><p>论文首次展示利用室温锂离子传输，在不重新合成、不持续外部刺激下实现超铁磁态与超自旋玻璃态的可逆磁离子切换并可保持。<br>
◆ 提出通过NiO不完全锂化生成纳米Ni和Li2O，实现两种超磁态相互转化的新机制。<br>
◆ 揭示锂化形成碎片化纳米Ni网络增强偶极相互作用，稳定超铁磁态并提升室温磁矩与记忆。<br>
◆ 发现脱锂部分再生NiO驱动超自旋玻璃态，获得更高低温矫顽力和更尖锐温度选择性记忆，且多轮循环可逆。<br>
该工作建立了超磁态可逆切换的通用框架，为磁离子器件设计提供新思路。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19993">Why 3D Reconstruction Breaks Down on Under-Ice AUV Video, and How to Predict It</a><p>本文系统检验冰下AUV视频三维重建不准是方法缺陷还是采集系统固有限制，并在同一段南极Icefin/Kamb冰流视频上测试经典特征匹配SfM、可微分光度splatting、体深度融合和无位姿前馈基础模型四类方法。四类方法均失败，分别呈现近乎无配准、光度指标健康但几何破碎、持续覆盖伪影和跨块尺度不稳定，且都可归因于相机基线相对场景深度过小的同一采集机制。作者据此提出快速检测系统，能在几分钟内标记此类失败，避免数小时无效计算。<br>
◆ 首次统一评测四类代表性重建范式，揭示冰下AUV视频的共性失败与不同失效模式。<br>
◆ 将失败根源归因于小相机基线-场景深度比这一采集条件，而非单一算法缺陷。<br>
◆ 提出分钟级失败预警检测系统，显著减少无效算力消耗。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.19097">Benchmarking 3D Reconstruction for Under-Ice Robotic Perception in Arctic Environments</a><p>本文针对北极冰下机器人感知，提出一个基于视觉的冰下三维重建基准，以弥补多波束声纳缺乏光谱和高分辨率纹理信息、难以刻画冰底精细形态的不足。它利用MOSAiC航次的真实数据和Unreal Engine水下机器人模拟器的合成数据，连接声纳大尺度几何与视觉纹理及光学信息。<br>
◆ 构建真实与合成结合的冰下视觉三维重建数据与评测基准，覆盖北极冰下复杂环境。<br>
◆ 在稀疏视觉特征和退化传感条件下，系统评估Structure-from-Motion与单目深度估计两类方法。<br>
◆ 提出通过跨模态配准到向上多波束声纳的定量评价框架，实现视觉重建与声学几何参考的客观比较。</p></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.15157">RootSLAM: Square Root Bundle Adjustment for Visual-Inertial SLAM</a><p>RootSLAM是一个基于Basalt构建的多相机视觉惯性SLAM系统，在保持与当前最优方法相当精度的同时，最高可实现20倍加速。它面向资源受限环境，解决了高精度SLAM计算需求大的部署瓶颈。<br>
◆ 将Structure from Motion中的平方根光束法平差引入多相机视觉惯性SLAM，拓展了其适用场景。<br>
◆ 借助系统位姿图对平方根BA进行新重构，使全局优化器能以单精度浮点运行，性能提升一倍。<br>
◆ 提供详尽基准与消融实验，并开源地图管理、回环检测、位姿图优化和全局建图等完整实现。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.14090">When pose graphs are not enough: a failure analysis of pose-graph-based camera estimation for Gaussian splatting</a><p>本文面向房产高斯泼溅孪生中无人机固定航拍采集，构建专用PGO相机估计系统，检验仅优化位姿能否达到BA精度。<br>
◆ 首次系统性地开展基于位姿图的相机估计用于Gaussian splatting的失败分析，而非提出通用SfM工具。<br>
◆ 构建面向密集重叠、GPS与时间标签的专用PGO系统，并在速度上超越COLMAP。<br>
◆ 发现仅位姿优化虽快，却始终无法在估计质量上超过BA或COLMAP。<br>
◆ 揭示失败源于手工权重、贪婪合并、噪声GPS，以及SE(3)无尺度自由度和两视图边缺少多视图点耦合两个固有缺陷。<br>
◆ 指出可行设计必须引入Sim(3)约束、绝对GPS先验、保留结构和不确定性感知加权。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12394">Inflow-driven galaxy evolution - II: A hierarchy in the scaling relations of star-forming galaxies</a><p>本文用理想与宇宙学气体流模型统一建模重子循环，解释恒星形成星系三个核心标度关系及其高维关联如何从同一框架涌现。<br>
◆ 提出三个标度关系的层级结构：SFMS、气体与恒星质量比、质量金属度关系依次叠加，每一步引入新的散射来源。<br>
◆ 发现SFMS及其散射主要由宿主晕形成时间决定，仅弱依赖恒星形成效率和质量加载因子。<br>
◆ 证明气体与恒星质量比源于sSFR与恒星形成效率之比并继承其散射，MZR进一步由该比值与质量加载因子决定，相对贡献随星系处于入流驱动或平衡态而变。<br>
◆ 该层级自然导出恒星形成基本面、基本金属度关系及其气体对应，以及各关系与星系尺度的相关性，尺度通过恒星形成定律追踪恒星形成效率。<br>
◆ 提供单一框架将恒星形成星系的观测量与底层重子循环联系起来。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07788">Image-Space Refraction Correction for Underwater 3D Reconstruction: Warping Flat-Port Views into Pinhole Perspective</a><p>本文面向平口防水壳消费级相机在水下三维重建中因界面折射产生碗状变形、破坏度量精度的问题，提出图像空间物理折射校正。该方法在重建前将平口视角图像校正为针孔透视，属于下游无关的预处理，可直接接入现有重建与SLAM算法。<br>
◆ 创新性地将折射畸变通过光线追踪仿真建模，并在图像空间进行物理校正，而非依赖特定后端。<br>
◆ 把平口防水壳视图映射为理想针孔透视，从而在重建前消除主导折射畸变和碗状变形。<br>
◆ 在两组真实水下数据上验证，相比传统和折射SfM能去除变形、配准更多帧并保持低重投影误差。<br>
◆ 校正可泛化到多种三维重建和VSLAM后端，展示了对下游视觉管线的广泛适用性。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.05939">Structural Foundations of Nonlinear Systems with Unknown Inputs: The UID-Induced Normal Form and Minimal-Sensing Structure-from-Motion</a><p>本文首次为未知输入驱动的非线性系统状态估计给出了通用结构解，并提出UID诱导规范形。<br>
◆ 证明任意此类系统都可等价表示为UID诱导规范形，从而统一刻画未知输入对可观测动态的影响。<br>
◆ 将未知输入信息分解为与可观测动态结构解耦的方向，以及完全表征其可观测影响的分量。<br>
◆ 无需未知输入的模型或随机假设，即可统一实现未知输入解耦与重构。<br>
◆ 应用于此前未探索的最小Structure-from-Motion配置，仅用三个点特征和单轴陀螺仪实现递推状态估计。<br>
◆ 可恢复三维结构与相机运动至未知全局尺度，并通过真实数据验证该最小传感配置的可行性。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05310">Transferable Adversarial Robustness for Speech Foundation Models via Hierarchical Stabilization</a> · <a href="https://github.com/arefmousavi/hierarchical-robust-sfm">代码</a><p>本文提出一种面向冻结语音基础模型的可迁移对抗鲁棒性学习框架，无需在未来下游任务上生成对抗样本或微调骨干。<br>
◆ 将鲁棒性建模为冻结骨干表示稳定性与线性分类器决策边界间隔之间的交互，以此指导鲁棒化设计。<br>
◆ 提出层次稳定化，在多个隐藏层稳定表示而非仅最后一层，同时保持干净任务所需的表示。<br>
◆ 在干净适配选定层融合后固定该融合，仅扩大分类器间隔，实现无需下游对抗样本的轻量鲁棒精炼。<br>
在Wav2Vec2、HuBERT和WavLM Large上四个任务、30 dB自适应攻击下，12个骨干任务组合的鲁棒准确率平均提升46.4个百分点。<br>
间隔精炼再提升4.0个百分点鲁棒准确率，仅损失1.1个百分点干净准确率，表明鲁棒性可在任务未知前学习并迁移。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.01098">MVDG: Efficient Multi-view 3D Disambiguation on Unconstrained Real-World Images</a><p>MVDG针对真实场景中视觉相似3D表面的“幻影匹配”问题，提出基于3D基础模型VGGT的多视图3D消歧框架，可联合推理任意数量视图并单次编码解码，突破传统成对分类器的多视角上下文限制与O(n^2)推理瓶颈。<br>
◆ 利用3D感知多视图特征替代成对比较，实现可扩展的多视角上下文推理，显著提升下游SfM效率。<br>
◆ 发现直接微调VGGT在噪声监督下不稳定，受Doppelgangers标签模糊启发，从AerialMegaDepth构建伪成对训练集，并通过采样子集微调获得稳定优化和跨场景泛化。<br>
◆ 针对完整SfM评估昂贵的问题，提出用伪成对数据集高效验证，并建立常规SfM指标与伪成对分类准确率之间的预测关系。<br>
实验表明，MVDG在成对准确率相当的同时，提高了SfM精度和推理速度。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39627">Introduction to Computer Vision</a><p>本书以代码优先方式系统介绍计算机视觉，覆盖经典二维图像处理、经典三维视觉与深度学习三大部分，共44个短章。<br>
◆ 采用从第一性原理逐章构建的代码优先教学法，让读者同时理解数学与真实数据上的具体行为。<br>
◆ 将经典二维处理、三维视觉和现代深度学习完整串联，覆盖卷积、特征、光流、立体、相机标定、SfM及CNN、检测与分割等。<br>
◆ 每个技术均用Python和NumPy或PyTorch直接实现，并与OpenCV或PyTorch库函数数值核对，强调可验证与可复现。<br>
◆ 借助AI辅助从开放课程笔记提炼材料，把大量工作代码压缩为简洁数学阐述，同时保留验证结果。<br>
本书可作为学生与从业者理解计算机视觉算法及其Python实现的自包含参考。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.18737">Geometry beneath the Waves: Dense Priors for Sparse-View Underwater 3D Gaussian Splatting</a><p>本文面向稀疏视角水下3D重建中散射、吸收和悬浮颗粒造成的特征与几何退化问题，提出利用领域自适应前馈几何先验增强3D高斯泼溅的框架。<br>
◆ 采用LoRA与教师—学生蒸馏适配VGGT，在合成退化水下图像上训练并保留干净几何监督，从而在不修改预训练预测头的前提下提升对水下外观畸变的鲁棒性。<br>
◆ 将预测的密集几何初始化中间3DGS表示，生成几何引导伪视角以增加视角重叠并强化特征轨迹，进而服务于后续RUSplatting优化。<br>
在SeaThru-NeRF上，该方法将RUSplatting的PSNR从24.37提升至27.11 dB，SSIM从0.7611提升至0.8634。<br>
在Submerged3D上，该方法取得最佳平均PSNR和LPIPS，验证了领域自适应几何先验对稀疏视角水下重建的有效性。<br>
总体而言，其核心贡献是把前馈几何基础模型的水下适配与密集先验驱动的3DGS流程结合，实现更稳健的稀疏视角水下三维重建与视角合成。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38525">Beyond Monoscopic Viewing: A Study on 3D Gaussian Splatting Quality in VR</a><p>本文在VR头显中立体渲染并评估3DGS重建，系统检验单目与立体观看下的感知质量差异。<br>
◆首次在HMD立体观看条件下复现3DGS在VR中的实际呈现，揭示有限视角捕获导致的局部漂浮物和错位结构在立体下更显著。<br>
◆设计受控实验仅替换初始化覆盖，比较SfM基线与SfM结合VGGT稠密网络的联合初始化，并固定其他训练因素以隔离初始化影响。<br>
◆通过用户研究量化单目与立体偏好，发现一致重建偏好由单目58.4%升至立体78.2%，且所有参与者一致。<br>
◆检验PSNR、SSIM、LPIPS及iSQoe、StereoQA等指标，发现它们仅显示微小差异且无法惩罚立体下显著伪影。<br>
结论表明单目评估和标准图像质量指标会显著低估VR中3DGS的感知伪影，立体评估对VR中的3DGS质量评价不可或缺。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36969">Prior-Driven Enhancements in 3D Gaussian Splatting: Normals and Depths Regularization</a><p>本文针对3DGS依赖SfM稀疏点云与视角相关属性、在复杂场景中易出现几何不准和视觉伪影的问题，提出引入几何先验的正则化优化方法。<br>
◆ 将表面法线先验融入优化，通过使高斯协方差与局部表面结构对齐，提升几何一致性。<br>
◆ 利用稠密深度先验并结合SfM初始点，增强逐像素深度估计，提高深度精度并减少歧义。<br>
该方法能更稳健地处理多样复杂真实场景，减少视觉扭曲并提升重建质量。<br>
作者在街景和高反射等挑战数据集及多个SfM流程上验证，显示良好环境兼容性与鲁棒性。<br>
实验表明该方法提升几何精度和视觉质量，为复杂环境实时3D场景渲染提供可靠方案。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.36374">OTT3R: Multi-View 3D Reconstruction and Fast Dataset Generation at 1% Compute</a> · <a href="https://github.com/TheFourthKaramazov/OTT3R">代码</a><p>OTT3R提出面向多视图3D重建与快速数据集生成的知识蒸馏框架，在仅2块GPU的单工作站上实现低成本训练与部署。<br>
◆ 将959M参数的π³蒸馏为102M学生模型，实现9.4倍压缩、最高7倍推理加速，训练计算仅为VGGT的1.6%。<br>
◆ 集成伪标签管线可替代COLMAP，高通量生成逐像素点图和SE(3)相机位姿，667K图像仅用两块消费级GPU 3.5小时，并在所有测试序列成功，包括COLMAP失败案例。<br>
◆ 通用学生模型在分布内单目深度上与教师持平，零样本在7-Scenes和DTU completion上优于COLMAP，但在分布外多视图几何上仍不能替代教师。<br>
◆ 领域专用学生仅以0.2%计算量进行专业化，即在7-Scenes上比COLMAP准4倍、吞吐高980倍，并接近教师completion。<br>
代码已开源，便于复现与后续研究。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35612">Remote Sensing Sparse-View 3D Gaussian Splatting via Depth Image-Based Rendering</a> · <a href="https://github.com/kanehub/DIBR-GS">代码</a><p>本文提出DIBR-GS，一种利用深度图像渲染生成伪视图、为稀疏观测遥感新视图合成提供跨视图一致性监督的神经高斯泼溅框架。<br>
◆ 利用DIBR生成伪视图，构建跨视图一致性监督，缓解稀疏观测下的几何约束不足问题。<br>
◆ 将单目深度先验与稀疏SfM重建对齐以构建可靠几何初始化，并把跨视图外观先验融入神经高斯表示。<br>
◆ 设计渐进式DIBR伪视图监督策略，为弱观测区域补充几何与外观约束，促进更完整重建。<br>
◆ 提出高度约束锚点增长策略，抑制不合理的高斯扩展。<br>
实验表明，仅用3个输入视图时该方法优于现有方法，PSNR提升6.83 dB，SSIM相对提升14%，LPIPS相对提升60%，并保持有竞争力的计算效率。</p></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2609.32455">QuacamFM: Quaternion-Constrained Flow Matching for Camera Pose Estimation</a><p>论文针对稀疏多视角相机位姿估计中几何约束不足、旋转不确定性难以建模的问题，提出QuacamFM。其核心思想是在生成式相机位姿估计中显式保持单位四元数约束，而不是把旋转当作无约束4D向量处理。<br>
◆ 提出四元数约束流匹配框架，使整个生成轨迹始终位于单位四元数流形上。<br>
◆ 设计基于球面线性插值的四元数流最优传输，获得更平滑、更优的生成轨迹。<br>
在CO3Dv2上，QuacamFM的相机位姿精度超过扩散模型和经典SfM方法。消融实验表明，它优于把标准流匹配直接用于4D四元数向量的做法。该方法还展现出跨数据集和野外样本的良好泛化能力。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30865">Reliability-Regulated Trajectory Optimization for Progressive COLMAP-Free 3D Gaussian Splatting</a> · <a href="https://github.com/Zijian1026/RRTO-CF3DGS">代码</a><p>本文针对无COLMAP渐进式3DGS中相机位姿跟踪易误差累积、早期偏差会污染后续初始化并永久固化的问题，提出可靠性调节的轨迹优化框架。<br>
◆ 构建自监督双向循环一致性机制，统一调节渐进相机轨迹估计，无需外部神经先验或离线预处理。<br>
◆ 在前向运动传播中，利用在线可靠性信号自适应门控刚性运动一阶运动学热启动，为后续成对配准提供方向先验并拦截不可信转换。<br>
◆ 在回溯轨迹校正中，用同一可靠性信号动态加权滑动窗口内相邻位姿的相对一致性约束，回溯整合并抑制渐进漂移。<br>
该框架通过统一可靠性调节器同时管理前瞻初始化和回溯校正，实现自包含的鲁棒轨迹优化。<br>
在Tanks and Temples和CO3D-V2上，方法显著提升相机轨迹精度与新视图渲染质量，优于现有无位姿基线。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28061">AstraLOD3: Zero-shot multimodal agentic reconstruction of LOD3 building models</a><p>本文提出AstraLOD3，探索通用多模态基础模型Astra在有限自主智能体框架下零样本重建LOD3建筑模型。<br>
◆ 将LOD3重建从固定专用流程重构为受约束的智能体过程，由Astra动态选择并执行Python与Blender程序。<br>
◆ 融合多视图图像、标定相机、过滤稀疏SfM点云和自然语言重建规范，实现多模态证据驱动的零样本重建。<br>
◆ 在35次运行含24栋基准建筑中取得平均FRDS 0.9647，几何一致性可与以往专用方法相媲美。<br>
◆ 通过受控消融揭示重建引导、证据模态、模型配置及运行随机性对结果的影响。<br>
未来将研究自适应细化、用户引导修正、任务特化及损伤感知重建。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24708">SPARSER: Sparse Variable Projection by Exploiting Separable Structure in Robotic Perception</a><p>论文提出SPARSER，一个面向机器人感知中规范对称非线性最小二乘问题的变量投影框架，联合利用可分离性与稀疏性，突破标准VarPro在全局平移旋转不变性下的限制。<br>
它通过解析消去线性变量（如视觉路标）实现降维，同时保留位姿等非线性变量，并可接入迭代NLS求解器。<br>
◆ 构造无矩阵Schur补算子，高效评估降维后的代价、梯度和Hessian向量乘积，避免显式构造大规模矩阵。<br>
◆ 刻画适用问题类别，识别可进一步解析简化的常见情形，并证明IRLS鲁棒代价仍能保留大部分可利用结构。<br>
◆ 在SLAM、SNL、SfM合成与真实基准上，CPU和GPU平均提速5至7倍，个别数据集超过40倍；在多机器人SLAM抗离群值场景中，鲁棒变体比先进GNC求解器快2至16倍。<br>
◆ 开源C++代码与全部数据集，推动变量投影在机器人感知中的实用化。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20589">RawSLAM: Online HDR Gaussian SLAM from Linear Radiance</a><p>RawSLAM是首个在线高斯SLAM框架，可直接在单曝光16位线性HDR图像上跟踪与建图，解决LDR输入在极端光照下漂移以及离线HDR流程依赖SfM、难适应大帧间运动的问题。<br>
◆ 提出架构无关的HDR高斯泼溅模块，用无MLP的对数参数化表示高斯颜色特征。<br>
◆ 引入Reinhard范围压缩光度目标。<br>
◆ 采用结构引导空间梯度加权，增强HDR跟踪与重建鲁棒性。<br>
这些组件使方法在轨迹和重建精度上优于直接HDR适配的MonoGS，并可原生渲染线性场景辐射；同一公式用于8位输入时约将MonoGS基线误差减半，且HDR高斯模块可迁移到SplaTAM、Gaussian SLAM和DROID-W，消除挑战光照下的跟踪失败。<br>
作者还发布RawSLAM数据集，含10个真实室内序列的16位RAW图像、对齐深度、IMU和OptiTrack位姿，代码与数据集将公开。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.20875">Cross-Lingual Parkinson&#x27;s Disease Severity Assessment Using Pre-trained Speech Embeddings: A Multi-Class Evaluation</a><p>本文针对语音基础模型在帕金森病严重程度跨语言多类评估中泛化性不足、标注数据有限且缺乏可解释性的问题，选取四个开源语音基础模型，在三个数据集上开展零样本与k-shot跨语言多类严重程度评估，并分析数据属性、预处理和适应策略的影响。<br>
◆ 系统评估四类开源预训练语音嵌入在跨语言帕金森病严重程度多类分类中的迁移能力，填补该场景下多类跨语言评估的空白。<br>
◆ 构建覆盖三个数据集、零样本与k-shot设置的跨语言多类评估框架，并揭示性能对数据集属性、预处理和适应策略高度敏感。<br>
◆ 发现预训练语音嵌入可实现有意义的跨语言迁移，同时将误分类归因于说话人差异和非典型语音模式，强调更鲁棒的特征建模与可解释性对临床可靠洞见的重要性。<br>
总体而言，该研究证明跨语言PD严重程度评估具有可行性，但稳健临床应用仍需进一步改进特征提取、模型适应与可解释方法。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19236">RAUL: Reference-Assisted Ureteroscopy Localization for Skill Assessment</a><p>论文针对输尿管镜手术缺乏客观导航技能量化指标的问题，提出仅用视频的参考辅助重建框架RAUL。它先由高质量参考探索视频生成参考重建，再将后续探索视频定位到该参考，从而恢复输尿管镜轨迹。<br>
◆ 首次实现无需外部追踪传感器的纯视频输尿管镜轨迹恢复，用于技能评估。<br>
◆ 提出参考辅助定位框架，将帧级定位覆盖率从50.5±14.9%提升至86.1±7.2%，平均平移误差仅0.5±0.1毫米。<br>
◆ 从体模轨迹中导出导航指标，可显著区分高、低经验住院医师。<br>
结论表明RAUL支持可扩展的自动化输尿管镜导航技能评估。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14956">CAL-MOS: Bridging Layers with Adapters for Robust MOS Prediction Across Speech Foundation Models</a><p>本文系统评测十种语音基础模型在四个MOS数据集上的层深选择与多层融合问题，覆盖全量微调、冻结编码器最后一层探测和朴素跨层加权聚合三种策略。实验发现最佳层强依赖骨干与数据集，朴素加权融合跨设置不稳定。为此作者提出CAL-MOS，在池化前用逐层适配器校准各层表征，以增强多层融合鲁棒性。<br>
◆ 首次跨十种SFM与四个MOS数据集系统揭示MOS预测最佳层的不确定性及朴素融合的不稳定性。<br>
◆ 提出逐层适配器校准聚合，将层间信息先校准再池化，提升跨骨干和跨数据集的融合可靠性。<br>
◆ 在保持骨干冻结的同时缩小与全量微调的差距，为高效鲁棒MOS预测提供新方案。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.04718">HiSfM: Disambiguating Structure-from-Motion via Scaffold-Anchored Hierarchical Reconstruction</a> · <a href="https://github.com/3dv-casia/HiSfM">代码</a><p>HiSfM提出了一种面向视觉模糊场景的分层粗到细SfM框架，通过构建稳定的脚手架锚点，在显著提升鲁棒性的同时大幅降低计算开销。<br>
◆ 利用几何启发式规则生成强局部社区，有效聚合冗余图像并减少无效约束。<br>
◆ 使用边不相交生成树（EDST）连接社区，形成紧凑且强壮的骨架，并通过双视图消歧器验证骨架边，以排除歧义匹配。<br>
◆ 在验证后的骨架上重建稳定脚手架作为场景锚点，再高效注册剩余图像并完成三角化，兼顾全局一致性与细粒度补全。<br>
实验表明，该方法在歧义聚焦基准和通用数据集上能避免歧义引发的重建失败，相比已有方法显著缩短运行时间，同时比激进稀疏化方法获得更高的重建完整性。</p></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.13903">SkyAnchor: Updating Metric-scale Aerial 3D Gaussian Scenes from Unposed Ground-View Sequences</a><p>本文研究如何用新采集、无位姿且未知全局尺度的地面序列更新已有航空3D高斯场景，核心思路是把已有航空SfM与3DGS当作固定支架，而非从头联合重建航空和地面影像。<br>
◆提出基于几何验证航空支撑的短帧组定位，生成稀疏锚点位姿，缓解单图跨视角定位脆弱问题。<br>
◆通过锚点约束子图并固定前后锚点进行增量配准与光束法平差，恢复完整地面轨迹，抑制长轨迹漂移。<br>
◆在保持航空视角的前提下插入过滤后的地面高斯，并进行轻量联合优化，实现街景外观更新且不破坏原航空渲染。<br>
在七个真实航空—地面场景上，方法获得准确的米制地面轨迹，并在航空与地面视角均取得强渲染质量。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12682">NOVA-GS: Noise-Aware View-Consistent Gaussian Splatting for Low-Light Novel View Synthesis</a> · <a href="https://shaurya2524.github.io/nova-gs/">代码</a><p>本文提出NOVA-GS，一种面向低光新视角合成的噪声感知统一3D高斯泼溅框架，将增强、去噪与几何优化整合于单流程，并利用VGGT前馈估计直接从退化输入获得稳健相机位姿与几何，无需SfM。<br>
◆ 结构感知增强模块进行曝光校正，提升低光图像可见性并保持结构信息。<br>
◆ 自监督盲点掩码去噪模块提供伪监督，在无干净标签下抑制传感器噪声。<br>
◆ 一致性驱动高斯泼溅优化强制跨视角几何相干，稳定重建与新视角合成。<br>
◆ 噪声引导球谐正则抑制噪声区域中视角相关伪影，改善光照与颜色一致性。<br>
实验表明该方法在多种真实低光数据集上提升几何保真度、颜色一致性和鲁棒性，且无需配对监督或良好光照参考。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.11766">Visual-SLAM for the detection of hidden tomatoes in greenhouses by Hierarchical Localization and GLOMAP for robotized harvesting</a><p>本文提出一种用于温室番茄机器人采摘的低成本单目Visual-SLAM系统，并在Agroconnect实验温室真实番茄串上验证。<br>
◆ 用单目相机替代LiDAR和立体相机，显著降低温室作物监测与建图成本。<br>
◆ 将Hierarchical Localization与基于Structure-From-Motion的GLOMAP结合，实现从图像采集到三维作物地图的完整流程。<br>
◆ 采用粗到精的层次定位策略，先全局检索生成位置假设，再在候选区域融合局部特征。<br>
◆ 能正确识别被遮挡、经典视觉难以触及的番茄簇，并重建其三维模型。<br>
重建结果通过人工真值测量果实尺寸、质心位置和朝向，确认了几何精度，为后续生长分析与农业管理优化奠定基础。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.09491">Learning Global Camera Poses from Noisy View-Graphs for Structure from Motion</a><p>本文提出一种基于可学习视图图聚合的深度全局SfM框架，用于从含噪视图图中估计全局一致相机位姿。<br>
◆ 采用置换等变、边条件图神经网络，以噪声相对位姿为输入直接输出全局相机外参。<br>
◆ 训练无需真值监督，仅依赖相对位姿一致性目标，降低对标注数据的依赖。<br>
◆ 网络输出后接三维点三角化和鲁棒光束法平差，形成完整全局SfM流程。<br>
◆ 方法高效、可扩展至千张以上图像，并对视图图密度具有鲁棒性。<br>
在MegaDepth、1DSfM、Strecha和BlendedMVS上，其旋转和平移精度优于以轨迹为中心的深度方法，能配准更多图像，并与先进经典流程竞争且速度更快。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.13263">Multi-View Structure-from-Motion Enables Oriented Projective Shape Analysis in Three Dimensions</a><p>本文针对经典投影形状分析仅能由单立体像对重建、方向信息可能翻转的问题，利用多视图SfM捆绑调整仅确定到保向投影变换的性质，实现三维有向投影形状分析。<br>
◆ 首次在三维中开展有向投影形状（OPS）分析，并计算外蕴总方差指数与进行统计推断。<br>
◆ 使用Agisoft Metashape Professional 2.3.0对三立方体对象构建8个SfM重建，并通过复现原立体构造验证实现。<br>
◆ 发现SfM数据高集中时OPS指数渐近为PS指数的一半，这是集中度导致的结构性结果而非对象属性。<br>
◆ 对q=14个非框架地标的蓝图假设均未被拒绝，且SfM重建比立体重建约集中26倍，显著提升重建精度。<br>
◆ 通过样本量、照片数量和框架排序分析，支持上述结论的稳健性。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.05210">BLASt3R: Bundle Adjustment of Any Image Set with Multi-View Matching and Monocular Priors</a><p>该论文提出BLASt3R，一种正则化束调整框架，统一处理在线VSLAM与离线无序图像集重建，无需切换系统或调整超参数。核心在于利用快速多视图匹配器获取跨视图对应关系，并结合单目深度先验进行初始化和约束优化。<br>
◆提出统一的正则化BA框架，将传统几何优化与学习式先验结合，同时支持标定和未标定场景。<br>
◆设计快速的多视图匹配策略，显著降低稠密对应估计的计算成本，满足在线实时性要求。<br>
◆利用单目先验作为正则化项，提高初始化鲁棒性并约束无纹理或弱几何区域的漂移。<br>
◆实验显示本方法在VSLAM中无需内参标定即可超越此前所有需标定的方法，在精度与速度上取得更优折中。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2608.29733">XDG: Accelerated Visual Disambiguation</a> · <a href="https://github.com/xtcpete/xdg">代码</a><p>这篇论文针对三维重建中视觉混淆（doppelganger问题）导致误匹配的挑战，提出了高效的视觉消歧模型XDG。作者指出，已有方法在基础模型顶部叠加沉重的Transformer分类器代价高昂，而3D基础模型本身已具备跨视角几何推理能力，因此应直接利用骨干网络表征。<br>
◆ 创新点1：基于Depth Anything 3这一3D基础模型进行微调，而非在其上重新学习成对推理逻辑，从而避免使用重型解码器。<br>
◆ 创新点2：采用轻量级LoRA适配器对基础模型进行参数高效微调，显著降低计算开销。<br>
◆ 创新点3：创新性地将基础模型中的相机令牌重新用作紧凑的成对分类令牌，配合小型MLP头即可预测图像对是否观测同一三维表面。<br>
实验结果表明，XDG在成对消歧和重建基准上与当前最优方法性能相当，同时推理速度提升超过3倍，在包含数千张图像的LaMAR场景中可节省超过10小时的消歧处理时间，展现了出色的精度-效率权衡，具备大规模SfM应用潜力。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02798">AutoCompass: Accurate Visual Localization on Public Maps by Learning from Weak Labels</a><p>AutoCompass提出了一种针对神经地图匹配器的新型监督训练方法,旨在解决训练数据中绝对位姿标签存在的噪声问题。该方法在多个驾驶和第一人称视角基准测试中均显著优于依赖高精度绝对位姿标签的传统训练方案。<br>
◆ 不需要显式的朝向标签:仅使用原始GPS位置标签进行训练,模型便能自动学习预测准确的朝向,证明了朝向监督的冗余性。<br>
◆ 引入位置容差区域机制:在原始GPS坐标周围定义合理的容差范围,有效提升了模型的位置定位精度。<br>
◆ 融合相对位姿作为更可靠的监督信号:当数据中存在通过SLAM或SfM获得的图像间相对位姿时,将其纳入训练,可提供比绝对位姿更精确的学习监督。<br>
◆ 整体框架降低了对高质量标注数据的依赖,使得在噪声较大或标注不精确的大规模地理参考图像数据集上训练高性能地图匹配模型成为可能。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02717">MV-dVRK: A Multi-Viewpoint Benchmark for Spatial Surgical Perception</a><p>◆ 提出MV-dVRK，首个结合多组曝光同步立体视角、精确表面几何与相机位姿的离体手术数据集。<br>
◆ 构建静态子集，提供经工业3D扫描仪验证的密集SfM参考几何、真值相机位姿及稀疏视角测试集。<br>
◆ 引入十段动态手术序列，覆盖不同任务、运动学复杂度与组织形变，支撑多视角手术感知研究。<br>
◆ 系统评测零样本单目、立体、多立体和多视角三维重建方法随视角数量增加的表现。<br>
◆ 发现双内窥镜下多立体重建覆盖率最高，第三视角时优化式多视角方法最佳，1毫米容差内覆盖67%真值表面并恢复高精度相对位姿。<br>
◆ 对比显示前馈基础模型同场景仅覆盖43%真值表面，凸显专用优化与多视角数据的价值。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02378">Inside-out growth and the kiloparsec-scale star formation main sequence for low-surface-brightness disk galaxies in MaNGA</a><p>本文从MaNGA中按中心表面亮度阈值μ0(g)=22.0 mag arcsec^-2选出38个晚型、正面、盘主导的低表面亮度星系和216个高表面亮度星系，利用pipe3D恒星形成区图研究整体与分辨恒星形成主序及Σ*、ΣSFR、ΣsSFR径向轮廓。<br>
◆ 系统比较LSBG与HSBG的kpc尺度rSFMS，发现二者与全样本遵循同一整体和分辨SFMS，且μ0不影响SFMS与rSFMS斜率。<br>
◆ 揭示LSBG的ΣSFR梯度极平（约-0.1至-0.2），说明其全盘恒星形成近乎均匀。<br>
◆ 由正的ΣsSFR梯度发现LSBG呈“由内向外”增长。<br>
◆ 证明SFMS在千秒差距尺度仍成立，恒星形成活动受局部事件调控，并指出不同激发源处理会改变斜率，仅用恒星形成区更可取。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.01899">TAPVid-MV: A Benchmark for Tracking Any Point in 3D Across Multiple Views</a><p>本文提出了TAPVid-MV，这是首个针对多视角同步视频中长期3D点跟踪任务的基准，填补了现有基准仅支持单视频或静态多相机系统的空白。该基准包含284个序列、1142路校准相机流以及109769条点轨迹，覆盖室内外、机器人、驾驶、人体动作和合成场景等七个子集。数据构建利用各数据集特有的辅助模态生成轨迹，并通过人工逐条视觉验证，保证了标注质量。实验显示超过30种基线方法均无法接近解决该任务，且现有多视角点跟踪器并未稳定优于单目跟踪器，揭示了领域挑战的难度。通过在同一数据集上联合评估重建与点跟踪，该基准能够区分几何恢复误差与点对应误差，并识别出几何恢复是准确3D点跟踪的主要瓶颈。<br>
◆首个支持相机运动下多视角长期3D点跟踪的基准。<br>
◆联合分析重建与跟踪以定位误差来源。<br>
◆释放的标注可复用于2D/3D跟踪、未来预测和4D重建任务。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.01707">Linking neutral gas inflows and outflows to offsets in the star-forming main sequence and mass-metallicity relation</a><p>本文利用DESI DR2中约6000个有Na I D吸收的恒星形成星系，将中性气体流入/流出与恒星形成主序（SFMS）和质量-金属丰度关系（MZR）的群体偏移直接联系起来。<br>
◆ 首次在大样本中系统比较中性气体流宿主与质量、红移匹配控制样本，揭示气体流与SFMS及MZR散射的统计关联。<br>
◆ 区分慢流入、快流入与流出，发现慢流入宿主sSFR增强0.20-0.30 dex且无金属丰度偏移，暗示入流气体可能已富金属或长期混合。<br>
◆ 流出宿主sSFR增强0.25-0.40 dex且中心金属丰度升高0.04-0.06 dex，位于SFMS上1σ包络，支持反馈调节后续生长。<br>
◆ 快流入宿主SFR增强较弱且金属丰度略低，说明不同流速对应重子循环的不同阶段。<br>
◆ 气体流宿主还呈现Dn4000系统偏移，表明中性气体流通过重子循环贡献于星系尺度关系的散射。</p></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29211">Ground-to-Satellite Localization in Unconstrained Image Collections for 3D Scene Reconstruction</a><p>该论文针对无约束图像集合中实现度量精确、地理定位的3D场景重建难题，提出了一种基于跨视角（地面到卫星）定位的鲁棒层次化框架。<br>
◆ 提出层次化跨视角定位框架，通过粗到精的位姿假设生成策略，实现地面图像到卫星图像的可靠定位，突破了对全景图像和已知初始位置等严格条件的限制。<br>
◆ 利用Structure-from-Motion（SfM）模型提供的几何约束，结合核密度估计（KDE）对多个SfM模型中的噪声预测进行聚合，从而识别共识对齐并有效过滤异常值。<br>
◆ 借助卫星参考对齐实现了米制尺度估计、相似场景（doppelgänger）检测以及不连续SfM重建的合并。<br>
实验结果表明，该方法在具有挑战性的图像集合上能实现可靠的定位，生成比单纯使用SfM更完整、地理定位更精确的场景模型。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25483">Gaussian Splatting Underwater: A Controlled Cross-Regime Study</a> · <a href="https://github.com/olayasturias/uw3dgs">代码</a><p>本文针对水下三维重建中水体散射、浑浊度变化与光照不均等挑战，在统一协议下对五种公开的高斯泼溅方法进行了跨场景受控评测。<br>
◆首次建立水下高斯泼溅的受控跨场景评估框架，在共享位姿、初始化、预算和评估器条件下公平比较五种公开系统，覆盖不同浑浊度、光照衰减及工业勘测数据。<br>
研究发现水体能见度在渲染前就制约了结构从运动重建的帧注册率（清水99.5%，12 NTU时降至0.0%），即水清度问题先于渲染阶段出现。<br>
◆揭示了光照几何对介质建模的制约：在随相机移动的人工光源下，不含介质模型的泼溅方法反而优于介质感知方法。<br>
◆在工业勘测中，光度指标领先的方法几何精度垫底，而恢复预处理加普通3DGS的简单方案取得最佳几何重建，表明领域所报告的分数未能反映真实性能。<br>
场景构建、运行配置与评估代码均已在GitHub上开源。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23549">FixAnything: 3D-Consistent Rendering Refinement via Video Generative Priors</a><p>本文提出FixAnything，一个基于预训练视频生成模型的通用渲染修复框架，可对3DGS、NeRF、网格和点云等多种3D表示的渲染伪影进行统一修复，取代了以往针对特定表示的专用方案。其核心思想是将含噪渲染序列视为视频，利用视频生成模型中隐式蕴含的多视角一致性先验，将修复任务重新建模为视频到视频的转换问题，只需轻量微调即可适应不同场景。<br>
◆ 创新点一：提出统一的视频到视频翻译范式，利用预训练视频生成模型的隐式多视角先验，仅需极少量架构修改和轻量微调即可修复多种3D表示的渲染伪影。<br>
◆ 创新点二：设计二值掩码机制标记干净像素（如训练视角），使模型能将输出锚定到高质量输入区域，仅对伪影区域进行精修，从而精确控制需保留的场景结构。<br>
◆ 创新点三：引入基于相机位姿精度（通过SfM恢复）的直接偏好优化（DPO）奖励信号，鼓励模型生成支持下游三维重建的视角一致结果。<br>
该框架通过轻量微调在四种3D表示上稳定提升渲染质量，并可无缝集成未来更强的视频模型，无需重新设计架构。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23479">Geometry-Driven Opti-Acoustic Co-Registration and View-Invariant Reflectivity Mapping for Side-Scan Sonar</a><p>本文针对侧扫声呐(SSS)在水下测绘中面临的光学-声学跨模态对齐难题,提出了一种基于几何驱动的像素级协同配准与视角不变反射率映射框架,有效克服了传统手工描述子和深度学习匹配器因缺乏三维几何约束而难以弥合物理域鸿沟的瓶颈。该方法利用运动恢复结构(SfM)重建稠密三维海底网格作为视觉与声学域之间的几何锚点,并通过首次底回波(FBR)提取算法动态校正由未标定SfM引起的非线性高度漂移。论文还引入逆朗伯模型和双高斯加权函数来分离海底的本征反射率,成功消除了斜距传播损失和几何视角依赖效应。<br>
◆ 基于SfM三维网格重建的几何驱动协同配准框架,首次将三维几何约束作为光声跨模态对齐的核心锚点。<br>
◆ 提出首次底回波(FBR)提取算法,动态校正SfM重建导致的非线性高度漂移问题。<br>
◆ 设计逆朗伯模型结合双高斯加权函数,有效剥离斜距传播损失和视角依赖,获得本征海底反射率。<br>
◆ 实现全自动化、物理引导的像素级多模态数据集生成,无需人工标注,为底栖栖息地自监督学习奠定基础。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23012">Misanthrope: A Privacy-Preserving Keypoint Detector</a> · <a href="https://github.com/fratopa/misanthrope">代码</a><p>该论文提出了名为Misanthrope的隐私保护关键点检测器,旨在解决图像匹配中局部特征易受反演攻击而泄露人物隐私的问题。传统方法在事后对特征进行混淆处理,而Misanthrope从源头入手,通过自蒸馏训练让检测器主动避开人物区域的关键点检测,从而有效抵御反演攻击。<br>
◆ 提出Misanthrope模型,通过自蒸馏训练策略使关键点检测器避免在人物区域检测关键点,从源头而非事后处理的角度缓解反演攻击带来的隐私泄露风险。<br>
◆ 证明传统特征检测管道的反演图像可用于场景中人物的检测与再识别,验证了隐私威胁的真实性。<br>
◆ 在保持图像匹配性能与当前最优方法相当的同时,在人物作为干扰物的复杂场景(如摄影旅游和野外里程计)中表现更优,在Image Matching Challenge 2021摄影旅游测试集的9个场景中7个取得稀疏特征提取的领先成绩。</p></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2608.22054">Robust Global Structure-from-Motion via View Graph Pruning</a><p>本文针对全局SfM对视觉模糊匹配产生的错误边敏感、易导致相机位姿估计失败和重建伪影的问题，提出了一种基于子图引导的视图图剪枝框架。<br>
其核心思路是利用可靠子图的内部一致性来识别并剔除不可靠的连接，从而提升全局SfM的鲁棒性。<br>
◆ 提出将视图图划分为局部一致的子图，并在各子图内独立执行全局SfM以获得可靠的相机位姿估计，作为后续剪枝的可靠参考。<br>
◆ 设计基于RANSAC的跨子图边剪枝策略，利用子图间位姿一致性度量移除不一致的边连接，有效去除错误匹配。<br>
◆ 构建由粗到精的两阶段全局SfM流程：先子图内估计，再在精化后的视图图上执行最终全局重建。<br>
◆ 在模糊、序列化及无序图像数据集上的大量实验表明，该方法显著提升了全局SfM在挑战性场景下的鲁棒性；结合神经渲染的评估进一步证明，改进的相机估计能带来更高质量的新视角合成结果。</p></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2608.22039">ORBIT++: Benchmarking SfM in the Wild with 360° Video</a><p>本文针对复杂真实场景下Structure-from-Motion（SfM）方法缺乏可靠基准的问题，提出了ORBIT基准数据集，用于评估相机位姿估计的鲁棒性。研究的核心思想是利用在线360°全景视频作为数据源来构建具有挑战性的测试片段，同时实现可靠的地面真值轨迹恢复。实验表明，COLMAP以及近期基于优化和前馈的SfM方法在该基准上均难以准确估计相机位姿，揭示了现有方法在真实复杂场景中的局限性。<br>
◆ 创新点一：首次提出利用360°全景视频构建SfM基准的范式，利用全景视图提供更丰富的视觉上下文，即使存在模糊、动态物体也能稳定追踪相机运动。<br>
◆ 创新点二：通过追踪完整360°视频中的相机运动后，裁剪并重投影为透视视角片段作为基准，巧妙解决了困难场景下地面真值难以获取的难题。<br>
◆ 创新点三：系统性地揭示了当前主流SfM方法在包含复杂相机运动和动态场景的真实视频上的失效模式，为未来研究指明了改进方向。</p></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21468">3D Point Cloud from Close-Range Photogrammetry for Defect Characterisation of Rubberised Concrete</a><p>本文针对传统LiDAR/TLS系统在实验室细观缺陷分析中因激光光斑尺寸过大而无法识别微裂缝的局限，提出了一种基于近景摄影测量的橡胶化混凝土(RuC)表面缺陷三维表征方法。研究采用SfM与MVS算法，结合佳能单反相机与iPhone 16采集高分辨率图像集，并系统比较了两者的重建精度。<br>
◆ 首次将近景摄影测量SfM-MVS工作流适配于断裂形态复杂的橡胶化混凝土材料，验证了其在该细观尺度上的适用性。<br>
◆ 通过对比实验证明单反相机可实现亚毫米级重建精度，显著优于手机相机，为实验室细观监测提供了设备选型依据。<br>
◆ 提出了一种基于RGB引导的裂缝提取方法，能够有效从背景中分离并识别潜在裂缝区域，实现缺陷形态的结构化几何表达。<br>
◆ 建立了测试前后表面变形的量化分析流程，实现了对不同加载阶段表面位移的精确测量。<br>
该工作流程灵活高分辨率，可作为LiDAR的替代方案，为未来自动化三维特征表征与材料性能评估奠定了可靠的几何基础。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19693">RIPE++: Reinforced Keypoint Learning from Positive Pairs Only</a> · <a href="https://github.com/fraunhoferhhi/RIPEpp">代码</a><p>本文针对稀疏关键点提取与匹配中传统方法依赖精确位姿或深度监督的问题，提出RIPE++方法，核心在于重新设计强化学习奖励机制。<br>
◆奖励函数完全基于正样本对的几何一致性信号，同时推导奖励和惩罚，无需构建负样本对即可提供充分的判别性监督，显著提升训练稳定性。<br>
◆将同一RL目标扩展至匹配阶段，改造LightGlue用于弱监督训练，在MegaDepth1500上将AUC@5从56.58提升至59.65。<br>
◆仅需具有部分视觉重叠的正样本图像对即可完成全流程稀疏匹配管线的弱监督训练，大幅降低对监督信息的依赖。<br>
◆在标准基准上取得与全监督方法相当的竞争性结果，并成功应用于低纹理医学视频序列，验证了方法在标准SfM失效场景下的实用价值。</p></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18413">CoMVS-GS: Collaborative Multi-View Stereo and 3D Gaussian Splatting for Surface Reconstruction</a><p>CoMVS-GS提出了一种融合多视图立体视觉与3D高斯泼溅的通用表面重建框架,旨在解决弱观测和遮挡区域中高斯基元几何不一致、网格重建困难的问题。论文通过MVS密集点云初始化并预展平尺度、法线对齐方向,提供比稀疏SfM更强的几何先验,降低优化初期的歧义性。框架引入PatchMatch与3DGS的相互监督机制,使两者在深度和法线信息上相互促进,显著提升弱约束区域的几何精度。在表面提取阶段,采用Delaunay图割网格化替代传统的截断符号距离函数体素融合,降低对体素分辨率的敏感性,同时保持可见性一致的表面证据。实验表明,CoMVS-GS在物体级重建上保持竞争力,在户外大场景中显著提升了几何精度和网格紧凑性,并兼顾了高质量的渲染效果。<br>
◆ 基于MVS密集点云预展平尺度与法线对齐的高斯基元初始化策略,提供强几何先验以减少早期优化的歧义性。<br>
◆ PatchMatch-3DGS相互监督机制,通过高斯渲染的深度法线初始化PatchMatch精修,再用精修结果反向监督高斯优化。<br>
◆ 采用Delaunay图割网格化替代TSDF体素融合,降低对体素分辨率敏感性,同时保留可见性一致的表面证据。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.18038">Confining density functional approach to the QCD phase diagram at low temperatures and thermal twin stars</a><p>本文构建了一个基于密度泛函理论的温密核物质状态方程,并通过Maxwell构造在固定熵每重子条件下实现了到退禁闭夸克物质的相变,适用于超新星爆发、中子星并合以及Q球的宇宙学演化等场景。研究中采用了新近发展的禁闭密度泛函描述夸克物质,核物质部分则使用DD2类相对论密度泛函模型。<br>
◆ 首次提出并系统分析了有限温度下&quot;热双星&quot;现象,即在临界熵每重子值以上,TOV方程解序列出现不连通的第三族分支,这一现象在零温及强色超导模型中均不存在。<br>
◆ 将热双星的出现与Seidov引力不稳定性判据联系起来,发现后者可作为寻找临界熵的有效指南。<br>
◆ 创新性地提出热双星可作为大质量蓝超巨星核坍缩超新星可爆性的判据,认为该特征是混合状态方程模型可靠性的新约束条件。<br>
◆ 据此论证强色超导模型应被排除,而中等强度的双夸克配对模型仍需进一步检验其是否满足热双星约束。<br>
此外,文章还通过将对称核物质情形下的混合状态方程与Danielewicz等人的流约束对比,揭示了退禁闭起始密度对色超导存在与否的敏感性。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.18028">Initialization-Free Bundle Adjustment Revisited: A Controlled Experimental Study</a> · <a href="https://github.com/simonwebertum/InitFreeBA.git">代码</a><p>本文重新审视了无需初始化的光束法平差（InitFree BA）问题，针对当前基于物体空间误差（OSE）与可变投影（VarPro）的方法仅以优化成功度作为评估标准、而忽视低OSE目标值是否对应有效度量重建的局限，提出了系统性的实验分析与统一评估框架。<br>
◆ 提出结合C++实现与Blender合成数据集生成器的统一可控评估平台，提供精确真值及可调节的相机配置与观测密度<br>
◆ 揭示了&quot;优化-重建差距&quot;现象，即OSE目标值相近的射影解在度量升级后可能产生显著不同的欧式重建质量<br>
◆ 系统识别了影响重建成功的三大关键因素：初始化先验、路标点观测密度以及度量升级的稳定性<br>
◆ 指出InitFree BA的核心挑战并非最小化OSE目标函数，而是获取能够可靠升级为度量解的射影重建<br>
该工作通过基准测试、开源实现与深入分析，为这一计算机视觉领域尚未充分探索的问题奠定了更坚实的实验基础。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15251">Robust structure from motion for aerial-ground images via detector-free feature matching and multi-view track refinement</a><p>本文针对空地图像集成三维重建中因视点、尺度和旋转剧烈变化导致的特征匹配难题,提出了一种结合旋转鲁棒无检测器匹配网络与多视图轨迹优化的增量式SfM框架。核心创新包括:<br>
◆ 旋转感知特征提取模块,采用全向状态空间块(OSS Block)沿八个对称方向选择性扫描,建模长程空间依赖并合成旋转不变特征图。<br>
◆ 多尺度注意力变换,利用四叉树注意力构建层次化token金字塔,以线性复杂度隔离高关联区域并过滤无关区域。<br>
◆ 双向特征匹配,设计对称由粗到精的对齐策略,通过互最近邻约束计算双向Softmax置信度矩阵,并用MLP回归亚像素级坐标偏移。<br>
◆ 多视图轨迹优化,采用集成索引结构评估局部空间邻近性,将离散的子轨迹链接到最高置信度锚点,确保ISfM流程中特征的稳定可重复性。在真实空地数据集上的实验表明,该方法在5°位姿误差AUC指标上较LoFTR提升93.9%,在ISfM重建精度上提升27.6%至32.7%,为空地图像高精度集成三维重建提供了可靠方案。</p></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.12442">MV2: Multi-View Multi-Vehicle Driving Dataset for Novel View Synthesis</a> · <a href="https://mv2-dataset.github.io/">代码</a><p>本文针对真实驾驶场景中可微渲染与新视角合成（NVS）面临的稀疏视角、动态物体和单一轨迹等难题，提出了多视角多车辆（MV2）数据集与基准测试。<br>
◆核心创新点包括：首次引入由汽车、踏板车和无人机三种载具同步采集的驾驶数据，各载具沿不同但同步的轨迹行驶，使得在一个载具的相机流上训练、在另一载具上测试成为可能，从而支持大幅视角变化下的NVS评估。<br>
◆所有序列通过Structure-from-Motion注册，并利用人工像素级对应标注验证相机位姿，确保数据质量，最终构建了包含50个高质量场景、12000张图像的基准。<br>
◆在现有NVS与相机位姿估计方法的基准测试中发现，NVS性能随视角差异增大而显著下降，且前馈式位姿估计器明显落后于基于优化的方法，凸显了MV2作为驾驶NVS严格测试床的价值。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.21411">Social Graph Mamba: Forecasting Pedestrian Movements Based on Social Context</a><p>本文提出Social Graph Mamba（SGM）架构，将基于注意力的社会推理替换为作用于动态交互图上的选择性状态空间模型（SSM），从而在保持预测性能的同时将序列复杂度从二次降至线性，解决了传统注意力方法难以扩展的问题。该工作还针对现有方法忽视群体结构的现象，引入了社区感知机制来捕捉真实场景中的自然人群行为。<br>
◆ 引入动态交互图与社交三元组分解机制，将人群交互过程按序列逐步分解建模。<br>
◆ 设计社区感知模块，通过可微MinCut优化自动发现群体结构，并将群组归属信息同时融入嵌入空间与多模态解码器。<br>
◆ 在ETH/UCY、SDD标准基准上取得与注意力方法相当的预测准确率。<br>
◆ 首次将模型预测轨迹融入社会力模型（SFM），在真实机器人平台上完成物理部署验证，展示了方法的实用价值。</p></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06117">Confidence matters: Leveraging Multi-view Geometric Priors for GS-based Reconstruction</a><p>本文针对3D高斯溅射(3DGS)在几何重建尤其是高镜面物体上表现欠佳的问题，系统研究将预测的法线和深度图等几何先验融入3DGS框架的方案。<br>
◆研究发现多视图几何预测器（如视觉几何接地Transformer VGGT）显著优于单视图方案，关键在于多视图模型天然附带置信度图，可对每像素预测进行自适应加权。<br>
◆提出基于置信度的先验融合策略，将VGGT输出的法线、深度及其置信度作为软约束嵌入3DGS优化过程，使模型在高不确定性区域保持鲁棒。<br>
◆在标准基准上的大量实验表明，该方法在重建质量上获得一致提升，并对含镜面物体的复杂场景带来尤为显著的增益。<br>
该工作揭示了多视图几何先验及置信度机制是突破3DGS几何重建瓶颈的关键路径。</p></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.05215">VLAff: Vision-Language-Affordance Model for Unified Actionable Affordances</a><p>本文针对从人类视频学习机器人操作技能中存在的身体差异问题，提出了一套基于自我中心视频的可操作可供性学习框架。研究者利用三维结构恢复和手部网格重建技术，从人类视频中提取出视觉可供性、抓取可供性和轨迹可供性三种与身体无关的交互表征。<br>
◆提出统一的可供性提取框架，将人类视频转化为包含交互位置、抓取方式和运动路径的完整可供性表示。<br>
◆构建大规模数据集EgoAffordance，包含20.4万条片段、560万视觉可供性以及1160万抓取与轨迹可供性标注。<br>
◆设计基于视觉-语言大模型的基础模型VLAff，通过跨模态关联学习统一预测三类可供性，并结合三维场景信息直接生成可执行动作。<br>
◆在视觉可供性预测任务上达到最优性能，并成功应用于零样本机器人操作和可供性引导的机器人学习等实际场景。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.02404">Loggia dei Lanzi: AI Thermography Enhancement Comparisons through 3D Photogrammetry</a><p>本文以佛罗伦萨领主广场的佣兵凉廊为研究对象,于2025年12月使用FLIR T1020高清热像仪开展热成像调查,成功揭示了隐藏在灰泥层下的被封堵开口和材料过渡区域等建筑特征。在光束法平差(SfM)摄影测量流程中,系统比较了三种分辨率层级的图像——原生分辨率、FLIR硬件像素移位超分辨率(UltraMax)以及AI超分辨率模型,定量评估了不同增强方式对特征点检测和连接点生成的影响。<br>
◆首次在文化遗产热成像摄影测量工作流中,直接对比硬件微扫描(FLIR UltraMax)与AI超分辨率的实际效果差异。<br>
◆提出基于三档分辨率层级的定量评估方法,验证超分辨率细节能否转化为更密集、更精确的三维热模型。<br>
◆将研究数据整合进交互式三维档案框架及城市级扩展现实叠加应用,实现研究成果的开放共享与沉浸式展示。<br>
◆公开发布完整数据集,为人工智能与遗产热成像这一新兴交叉领域提供可复用的基准资源。</p></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.00950">Swimm3R: Splatting with Medium-aware SfM for Underwater 3D Reconstruction</a><p>本文提出Swimm3R，一个融合介质感知SfM与水下Beta泼溅的统一框架，旨在解决水下三维重建中因散射和衰减导致的失效问题。该方法将空中几何先验蒸馏到前馈骨干网络，并利用物理回归头同时预测水下图像形成参数、相机位姿以及恢复后的点云。针对水下场景的特殊性，进一步提出Underwater Beta Splatting，用Beta基元扩展高斯泼溅并引入散射感知几何梯度，从而实现稳定的水下几何表征。此外，作者构建了Barbados水下视频数据集用于评估。<br>
◆ 提出统一框架Swimm3R，首次将介质感知SfM与水下Beta泼溅相结合用于水下3D重建<br>
◆ 设计物理回归头，可联合预测水下成像参数、相机位姿及校正后的稠密点云<br>
◆ 提出Underwater Beta Splatting，用Beta基元替代高斯基元并加入散射感知几何梯度<br>
◆ 发布Barbados水下视频数据集，为复杂水下环境评估提供新基准<br>
实验结果表明，Swimm3R在强散射条件下能鲁棒恢复海底几何结构，重建质量较WaterSplatting平均PSNR提升1.47 dB，下游定位任务中RRA@15和RTA@15分别提升2.0和2.4个百分点。</p></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27194">VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion</a> · <a href="https://github.com/cvg/vidmap">代码</a><p>本文针对无约束视频的相机标定与度量位姿恢复问题,提出VidMap系统,旨在弥合现有SLAM与SfM方法之间的鸿沟。现有SLAM对初始化敏感、容易瞬态失败且通常依赖已知相机标定,而传统SfM虽支持全局优化但对视觉对称性和极端运动鲁棒性不足。本文方法将SLAM的强序列约束与离线SfM的灵活性及全局优化能力相结合,实现对任意长视频的度量重建。<br>
◆利用宽基线稠密图像匹配建立可靠的图像间关联<br>
◆将时间顺序作为一等公民用于可靠的回环检测<br>
◆在全局优化中引入单目度量深度先验以恢复尺度一致性<br>
在多个具有极端运动和视觉对称性的挑战性数据集上的实验表明,无论是否已知相机标定,该方法均显著优于当前最先进的SLAM和SfM方法。</p></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.26578">3DGBGS: 3D Granular Ball Gaussian Splatting for Compact Novel View Synthesis</a><p>本文针对基于锚点的三维高斯溅射方法中固定体素化难以适应非均匀点云分布的问题,提出3DGBGS框架,将粒度球计算思想引入三维高斯溅射中,实现了对SfM点云的自适应组织表示。方法使用较大的粒度球紧凑表示平滑冗余区域,使用较小的粒度球保留复杂几何和局部细节,从而缓解锚点数量、模型紧凑度与渲染质量之间的权衡矛盾。<br>
◆ 提出Granular Ball Anchor Initialization (GBAI),利用粒度球中心初始化锚点位置,实现紧凑的锚点布局。<br>
◆ 提出Granular Ball Scale Prior (GBSP),利用粒度球半径为高斯生成提供局部尺度先验,提升几何适应性。<br>
◆ 构建3DGBGS端到端框架,在四个基准数据集上将初始和最终锚点数量分别减少37.1%和10.0%,平均模型存储减少9.8%,同时保持相当的渲染质量。</p></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.25780">Macroscopic wall pressure and microscopic contact load in crowds without egress: social-group cohesion and boundary buffering</a><p>本文针对无疏散密集人群的机械安全风险，构建了耦合弹性重定向模型（ERM）与社会力模型（SFM）的分析框架，填补了传统疏散与避碰评估之外的力学风险研究空白。<br>
◆通过引入社会群体内聚力γ_g与墙体缓冲γ_w作为后碰撞参数，分别从宏观壁面线压力P_wall和微观最大碰撞冲量δp_max量化双重风险尺度。<br>
◆研究发现P_wall与δp_max之间存在权衡：群体内聚与壁面缓冲虽能降低壁压，但可能在中等等级引发高冲量危险窗口，γ_g→1时局部配对通过动能重分配降低冲量。<br>
◆通过有限尺度分析识别出两类相变边界——独立个体在γ_w=0.5处的磁化率跃迁相变，以及分组个体沿(1-γ_w)(1-γ_g)=0.5的磁化率发散相变并终止于临界点。<br>
◆这些相变行为仅在ERM与SFM耦合动力学中涌现，为高密度无疏散场所的人群风险缓解提供了机理性指导。</p></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.24409">Accuracy potential of visual localization exploiting high-end street-level imagery</a> · <a href="https://fhnw-muttenz-vl-dataset.github.io/">代码</a><p>本文针对视觉定位精度尚未系统评估的空白,提出了一套可扩展的视觉定位流程,并构建了公开的大规模基准数据集以验证其在测量级应用中的精度潜力。<br>
◆ 提出基于高分辨率街景影像的视觉定位流程,直接将精确地理参考影像作为场景表示,结合先验引导的参考候选筛选与在线局部SfM重建加PnP位姿估计,实现了可扩展的高精度定位。<br>
◆ 发布FHNW Muttenz数据集,覆盖10公里连续道路网,包含两次相隔约1.5年采集的高分辨率参考影像与查询序列,使用四种相机在五个场景获取数据,提供亚厘米级真值位姿。<br>
◆ 在该数据集上的实验表明,视觉定位中位精度可达平移1至5厘米、旋转0.05至0.1度,最优条件下分别低至1厘米和0.03度。<br>
研究表明视觉定位能够补充测量级GNSS定位,为消费级设备实现三维地理空间数据采集和全自动地理参考提供了可行路径。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.18005">Ergodicity of FIRE: star formation variations within and between simulated galaxies</a><p>本文研究了FIRE-2项目高分辨率模拟星系中恒星形成的遍历性,聚焦于星系偏离恒星形成主序(SFMS)的程度,以及集合平均与时间平均的恒星形成历史是否一致。<br>
◆研究发现无论采用何种SFMS定义和恒星形成示踪量,单个星系的SFMS偏差都随时间趋向遍历性行为。<br>
◆该趋势在不同形态星系中均成立,但核球主导的星系比盘主导星系表现出更小的SFMS偏差范围。<br>
◆基于短时标(10^7年)的恒星形成示踪量比长时标(10^9年)能更快地收敛到遍历性。<br>
◆研究还指出当前结论受限于样本规模,高红移演化以及活动星系核的影响有待进一步研究。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17604">Stability and Comfort in Mobile Robot-Pedestrian Interactions</a><p>本文针对公共空间移动机器人需保障行人舒适度的问题,为非完整约束移动机器人(NMR)提出了社会感知导航算法,通过理论分析、仿真标定与真实行人交互实验系统验证了其有效性。<br>
◆创新点一:将社会力模型(SFM)与投影碰撞时间社会力模型(TSFM)相结合,显式建模行人的主观安全感受,克服了传统导航算法将行人简单视为动态障碍的局限。<br>
◆创新点二:首次形式化NMR与行人及障碍物的交互过程,并在有界非被动行人假设下严格证明了系统的稳定性,填补了非完整约束机器人社会导航的理论空白。<br>
◆创新点三:构建兼顾舒适度与速度的混合代价函数进行模型标定,并通过问卷统计分析与遥控基线对比,验证了所提算法在改善行人舒适度方面相对于已有方法的显著优势。</p></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.15912">HETA++: Global Structure-from-Motion with Hybrid Explicit Translation Averaging</a><p>本文提出了一种新的混合显式平移平均框架HETA++,用于全局式SfM,旨在同时利用相对平移和特征轨迹,克服现有方法在共线相机运动下的退化问题以及对异常值的敏感性。<br>
◆首先利用全局相机旋转精化相对平移并剔除全局不一致的相对平移,提升输入数据的可靠性。<br>
◆接着采用基于凸距离的目标函数估计初始相机位置和三维点,再以非双线性角度目标函数进行精化,兼顾了收敛稳定性和几何一致性。<br>
◆针对平移平均阶段相机旋转固定导致精度受限的问题,提出通过有界角度精化和基于重投影的束调整,联合稳健地优化相机旋转与位置。<br>
◆在优化过程中筛选空间分布均衡的特征轨迹,既提升了效率也增强了鲁棒性,最终通过完整束调整获得高精度结果。<br>
大量实验表明,该方法在顺序和无序真实数据集上均优于当前最先进方法,在精度和计算效率方面均表现突出。</p></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.07168">NoDrift3R: Raymap-Guided Coupling for Drift-Robust Unposed Feed-Forward 3D Reconstruction</a> · <a href="https://xiangyu1sun.github.io/NoDrift3R-project-page/">代码</a><p>该论文针对无位姿前馈三维高斯溅射在长序列中因位姿漂移导致重建质量退化的问题，提出了一种几何与外观显式协同的新框架。作者识别出位姿累积漂移是制约性能的主要瓶颈，并指出SfM伪真值引入传感器噪声、纯渲染监督易陷入局部最优等矛盾。<br>
◆ 提出Raymap-Guided Coupling Module（RGC）模块，将高斯中心锚定到光线图诱导的几何上，在统一目标下联合优化RGB重建、光线图一致性与相机正则化，形成几何与外观之间的双向反馈循环。<br>
◆ 设计Dual-Frequency Viewpoint Scheduling策略，结合由易到难的间隔扩展与短间隔对回放，稳定长时序学习过程。<br>
在域内和跨域数据集上的大量实验表明，该方法在渲染质量与位姿估计上均取得一致提升，长序列鲁棒性显著增强，验证了几何-外观显式协同是实现可扩展、无漂移无位姿前馈三维重建的关键。</p></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14481">Immediate 3D Gaussian Splat Reconstruction of Unordered Input with Global Consistency</a><p>本文针对3D高斯溅射(3DGS)重建中乱序输入与即时反馈难以兼顾的问题，提出首个支持乱序图像输入并保持全局一致性的即时重建框架。该方法通过复用视觉位置识别模型与构建共视性图，实现乱序序列的快速匹配与高连通关键帧筛选，并结合GPU优化和精心设计的高斯基元放置策略，保证局部重建的效率与质量。<br>
◆ 提出基于视觉位置识别与共视性图的乱序图像快速匹配方法，并发现高连通关键帧的选择还能进一步提升有序序列的重建质量。<br>
◆ 提出基于共视性图的聚类式回环闭合策略，无需依赖顺序输入即可实现高效的全局一致性优化。<br>
◆ 引入渐进式层次结构，使方法能够扩展到包含数千张图像的大规模场景，同时兼顾效率与视觉质量。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.11285">SalientGS: Unified SfM-to-3DGS with Importance-Guided MCMC Gaussian Allocation</a> · <a href="https://github.com/Six-Bit-TX/SalientGS">代码</a><p>SalientGS提出了一种统一的SfM到3D高斯溅射（3DGS）的端到端重建流水线，旨在消除传统3D场景重建中昂贵的SfM预处理和冻结位姿接口的瓶颈。其核心创新在于引入了重要性引导的MCMC高斯分配策略，通过聚合多视图残差来计算每个高斯点的欠拟合度和冗余度信号。系统利用这些信号构建平滑的重要性加权采样分布，使得高斯点的生成和重定位偏向欠拟合区域，从而在不改基础随机梯度朗之万动力学的前提下，将渲染能力从已拟合良好的区域重新分配到欠拟合区域。SalientGS能够在15分钟内完成端到端重建，并在感知质量上达到最先进水平。<br>
◆统一了SfM与3DGS流水线，实现了无需外部预处理的高效端到端三维重建。<br>
◆通过多视图残差聚合定义高斯点的重要性信号（欠拟合度与冗余度），实现细粒度的容量分配。<br>
◆在保留SGLD框架的基础上，以重要性加权采样分布引导MCMC的生灭与重定位过程，避免了底层动力学修改。</p></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.10925">Mapping Pamir: Multi-Session Visual-Inertial SLAM and 3D Reconstruction of an Underwater Shipwreck</a><p>本文针对水下船骸等复杂环境的多会话三维重建难题，提出了一套基于低成本运动相机的多会话水下建图框架。该框架将SVIn2视觉惯性SLAM与COLMAP SfM相结合，利用SVIn2生成每段会话的相机轨迹与稀疏重建，再通过COLMAP进行全局优化并生成稠密三维模型。<br>
◆ 创新性地融合了潜水电脑的水深数据与视觉惯性信息，增强了水下场景的尺度估计与几何约束。<br>
◆ 提出利用固定位置的标定靶估计不同会话间的坐标变换矩阵，实现了多会话数据的统一配准。<br>
◆ 首次对巴巴多斯近海Pamir沉船的外部与可进入内部进行完整多会话建图，其中第三会话采用双相机不同视场配置以兼顾全局覆盖与细节捕获。</p></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.06143">Deep far-UV observations of the ELAIS N1 field using AstroSat: Source catalogue, spectral energy distribution modelling and star formation</a><p>本文利用AstroSat卫星上的紫外成像望远镜(UVIT)对ELAIS N1深场进行了F154W波段(far-UV)的深度观测,总曝光时间达30千秒,通过CCDLAB v3.0进行数据处理,获得了1637个3σ和458个5σ的FUV源目录,极限星等分别为25.69和25.13 mag(AB),为该天区提供了目前最深的FUV测光数据。<br>
◆ 基于多波段交叉匹配,结合光学和红外数据以及光谱/测光红移,采用多波段判据剔除活动星系核(AGN),构建了清洁的恒星形成星系样本。<br>
◆ 使用CIGALE进行SED建模,采用延迟型恒星形成历史(可叠加晚期暴发)、Bruzual &amp; Charlot恒星 population合成、Calzetti消光和SKIRTOR AGN模块,系统地推导了样本的恒星形成率(SFR)、总恒星质量和年轻恒星质量随红移的演化。<br>
研究发现SFR随红移单调上升,符合恒星形成主序(SFMS)的演化趋势,同时年轻质量与总质量比值在0&lt;z≲0.76范围内近似为常数,表明样本中的星系主要以自调节的稳态恒星形成为主,而非星暴主导的演化模式。</p></td></tr>
<tr><td>2026.07.11</td><td><a href="https://arxiv.org/pdf/2607.10374">Navigating the Crowd: Non-linear MPC with Social Forces Dynamics for Human-Aware Robot Navigation</a><p>本文针对人机共融环境中机器人安全且符合社会规范的导航问题，提出了SFM-NMPC框架，将社会力模型(SFM)与非线性模型预测控制(NMPC)深度融合。其核心思想是在优化循环内嵌入对周围行人运动轨迹的预测，使控制器能够联合预测人与机器人在预测时域内的运动，从而实现具有社会意识的规划。<br>
◆将社会力模型集成到NMPC的动态模型中，在优化循环内直接预测行人轨迹，实现人机轨迹的联合优化。<br>
◆设计了针对性的社会成本函数，引导优化过程产生尊重个人空间、符合人类舒适度要求的行为。<br>
◆在增加模型复杂度的同时，通过高效求解实现20Hz的实时控制，满足实际部署需求。<br>
◆在拥挤环境仿真中验证了方法在社会合规性指标上优于现有先进方法，并通过消融实验证明了嵌入式SFM动力学和社会成本项的贡献。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09507">DGSfM: Depth-Guided Scale-Aware Global Structure-from-Motion</a> · <a href="https://github.com/sithu31296/DGSfM">代码</a><p>本文提出DGSfM,一种深度感知的全局SfM流水线,旨在解决传统全局SfM在基线估计噪声和视图图约束弱时定位不稳定、以及视觉模糊对产生虚假边导致重建退化的问题。论文的核心思路是引入单目深度图作为可扩展先验,同时保留显式多视图优化。<br>
◆ 提出深度感知的相对位姿求解器,将原本尺度模糊的极线约束转化为尺度感知的相对位姿约束,使全局定位摆脱对噪声基线估计的依赖。<br>
◆ 通过视图图过滤和基于深度一致性的匹配剪枝,抑制在极线几何下看似合理但实际错误的边和匹配,提升鲁棒性。<br>
◆ 设计全局尺度平均和深度引导的位姿-点初始化策略,将各图像的单目深度图对齐到统一重建尺度,并为全局定位与光束法平差提供稳定初值。<br>
在ETH3D和IMC2021上的实验表明,DGSfM在稀疏和稠密匹配前端下均持续优于强基线全局SfM方法,在位姿精度上取得显著提升。代码已开源,具有较好的实用价值。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09503">What VGGT Knows About Overlap: Probing Geometric Foundation Models for Co-Visibility</a><p>针对3D重建中图像对共视性判断这一基础难题，本文首次揭示几何基础模型VGGT无需任何监督即可隐式编码共视性信息。<br>
◆ 发现VGGT内部存在类大语言模型的层次化表征结构：早期层构建三维场景表征，后期层专门作为共视性推理器。<br>
◆ 识别出第L17层作为稳定的&quot;负锚点&quot;，能一致地将非共视图像对分离路由，为几何基础模型的层专业化提供了任务驱动的实证证据。<br>
◆ 提出Co-VGGT方法，冻结VGGT主体，仅训练轻量化的层级混合专家头（参数少于7.5M），将每层视为针对不同输入对自适应加权的专门专家。<br>
◆ 在Co-VisiON基准上，Co-VGGT超越人工标注基线，比先前工作提升超过25%的图像对准确率和10%的多视角准确率，且预测高度校准（ECE=0.030），可直接作为边权重用于下游SfM和SLAM流程而无需后处理校正。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09225">Glob3R: Global Structure-from-Motion with 3D Foundation Models</a> · <a href="https://junyuandeng.github.io/Glob3r">代码</a><p>Glob3R提出了一种基于3D基础模型（如VGGT）的全局SfM风格重建方法，旨在解决现有前馈方法在大规模或无序图像集上精度不足、容易产生漂移和不一致性的问题。该方法冻结Pi3X骨干网络，新增轻量级稠密匹配头来预测参考帧与相邻视图之间的图像warp，并将其转化为稀疏但可靠的多视图特征轨迹，作为全局优化的对应约束。<br>
◆ 基于3D基础模型的前馈预测，并设计稠密匹配头将warps转化为多视图特征轨迹，提供全局优化的对应关系约束<br>
◆ 提出基于关键帧的滑动窗口关联策略，通过跨窗口传播轨迹和相对位姿，实现可扩展的大规模重建<br>
◆ 引入全局运动平均和光束法平差，对相机位姿进行全局优化以减少尺度不一致，并恢复稠密场景几何<br>
在室内、室外、大规模驾驶和无序SfM基准上的实验表明，Glob3R在鲁棒性和精度上均优于前馈基础模型基线和近期可扩展重建方法，同时比经典SfM流水线更稳健，其精化后的位姿还提升了神经渲染质量，验证了基础模型先验与全局几何优化相结合的优势。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09192">Empirical Pedestrian Safety Assessment in a Mobile Robot Using a Predictive Social Force Model</a><p>本文针对移动机器人在人行道与行人共享场景下的安全问题,系统比较了社会力模型(SFM)及其改进变体的安全性能。研究在非完整约束移动机器人平台上实现了SFM、TSFM、PSFM和PTSFM四种模型,并通过面对行人的真实实验场景,结合客观指标与主观问卷进行综合评估。实验结果表明,基于PTTC的导航方法能够显著提升安全性能,而预测机制的贡献有限且仅在部分子指标中偶有体现;Mann-Whitney检验显示主观评分在预测与非预测方法间无显著差异。<br>
创新点如下:<br>
◆提出预测型社会力模型PSFM,通过对有限时间范围内社会力向量进行预测积分,扩展了传统SFM的前瞻能力。<br>
◆提出预测型TSFM即PTSFM,将预测机制与PTTC安全约束相结合,构建双重安全增强的导航框架。<br>
◆首次在真实移动机器人平台上对SFM、TSFM、PSFM、PTSFM四种变体进行系统的客观与主观安全对比实验,填补了该领域实证研究的空白。<br>
◆建立了多维度评估体系,融合最小PTTC、平均速度、最小距离、横向距离、最大轨迹曲率等客观指标与李克特量表主观舒适度评分,实现了行人安全的主客观统一衡量。</p></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.08749">Deep Spectroscopic Follow-Up of Maisie&#x27;s Galaxy -- A Typical Galaxy in the Early Universe</a><p>本文对高红移星系Maisie&#x27;s Galaxy进行了深度光谱观测研究,结合JWST两个Cycle 3 NIRSpec G395M项目共19小时曝光以及MIRI/LRS观测数据。主要贡献和创新点包括:<br>
◆通过超深光谱观测获得了该星系更精确的红移测量值z = 11.408 ± 0.005,验证其为z&gt;10的遥远星系。<br>
◆首次基于[OII]双线测量了该星系的电子密度和恒星形成率,发现其位于恒星形成主序上,表明早期宇宙中存在典型而非极端的星系。<br>
◆通过[OIII]和[NeIII]发射线推导出log(Ne3O2)和log(O32)等关键电离参数,进一步估算了金属丰度约为0.17倍太阳丰度。<br>
◆将光谱测量结果与SED拟合结果进行比较,为早期星系性质的多方法交叉验证提供了重要参考。<br>
研究指出,未来需要对更多高红移星系开展更深的观测,以更全面地理解早期宇宙星系的平均性质,纠正以往因亮源主导而产生的偏差。</p></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2606.27071">PanoImager: Geometry-Guided Novel View Synthesis and Reconstruction from Sparse Panoramic Views</a><p>◆ PanoImager针对稀疏全景图在旋转主导、弱视差场景下SfM/SLAM初始化不稳定的问题，提出了一个无需SfM的三维重建框架。<br>
◆ 方法将全景图分解为局部透视视图，并利用前馈式位姿与深度先验提供初始几何约束。<br>
◆ 通过几何条件扩散模型合成辅助新视角，补充稀疏输入中缺失的观测信息。<br>
◆ 结合深度引导的3D Gaussian Splatting优化，提升跨视角一致性并稳定重建过程。<br>
◆ 实验表明，该方法在极端稀疏全景输入下具有更好的鲁棒性，可作为SfM/SLAM失败时的离线地图细化组件。</p></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07122">The MAGPI Survey: Evidence for Non-Universal Resolved Dust Attenuation Relations Beyond the Local Universe</a><p>本文基于MAGPI巡天(z=0.25-0.42)中178个星系的巴耳末减幅图,系统研究了中等红移下尘埃消光A_V与恒星形成率面密度Σ_SFR之间的空间分辨关系,并与本地MaNGA样本对比。<br>
◆ 研究发现两者均存在A_V-Σ_SFR正相关,但MAGPI星系在固定Σ_SFR下消光系统性偏高...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04722">Reference-Induced Consensus for Selective Posed-Reference Visual Localization</a> · <a href="https://github.com/SNU-DLLAB/ric_loc">代码</a><p>本文提出RIC-Loc,一种无需场景训练和无SfM点云地图的姿态参考视觉定位方法,利用冻结的VGGT网络对查询图像和选定参考图像预测相机位姿、深度及跨图像轨迹特征。<br>
◆每个参考图像独立诱导一个SE(3)位姿假设,通过鲁棒共识机制估计最终查询位姿,完全绕过传统2D-3D匹配与PnP求解流程<br>
◆保留的多假设结构衍生出两种可靠性评分:空间分散度评分和轨迹条件协方差评分,无需真值即可实现失败检测<br>
◆在室内、室外及大场景低纹理基准上,两种评分具有互补性:纹理丰富场景下联合策略最优,低纹理场景下协方差评分表现更佳<br>
◆基于假设的评分在失败检测任务中持续优于标准检索分数差和随机排序,且无需逐场景训练即可达到与结构化定位方法相当的精度<br>
◆为姿态参考视觉定位提供了一种有效的选择性运行机制,代码已开源。</p></td></tr>
<tr><td>2026.07.04</td><td><a href="https://arxiv.org/pdf/2607.03855">PRISM3D: Probabilistic Refinement and Robust Initialization for Physically Consistent Scene Modeling under Extreme Motion Blur</a><p>本文针对极端运动模糊图像下的盲三维场景重建难题,提出统一框架PRISM3D,突破了传统SfM在严重退化输入下失效的瓶颈。其核心创新与贡献如下:<br>
◆ 提出基于VGGSfM密集跟踪的鲁棒初始化策略,在特征匹配失败的极端模糊条件下恢复全局拓扑,是首个有效利用该范式从极端运动模糊引导3D高斯泼溅自举的工作。<br>
◆ 提出概率-物理耦合优化方案,采用MCMC进行几何概率致密化以稳健填充稀疏先验,同时通过连续贝塞尔轨迹建模物理图像形成过程,有效避免确定性优化发散。<br>
◆ 进一步提出多模态扩展PRISM3D-E,融合高时间分辨率事件流作为结构先验,显著提升重建保真度。<br>
◆ 同步贡献了PRISM3D-E基准数据集,填补了严重退化条件下配对事件流数据缺失的空白。<br>
大量实验表明,所提RGB单模态框架与多模态扩展均建立了新的最先进性能。</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03209">Fast 3D Foundation Model Initialized Gaussian Splatting</a><p>本文提出了一种无需传统SfM的快速3D高斯泼溅重建方法,利用3D基础模型进行相机位姿和点云的初始化,并通过深度引导损失函数联合优化位姿与高斯基元,显著提升了收敛速度。实验表明,该方法在Mip-NeRF 360、Tanks and Temples和RobustNeRF数据集上取得了23.61 dB PSNR和0.19 LPIPS的竞争性重建质量,同时将训练时间压缩至每个场景约三分钟,适用于机器人、VR和自动驾驶等近实时应用场景。<br>
◆ 采用3D基础模型替代传统SfM进行相机位姿和点云初始化,摆脱了对COLMAP等耗时预处理流程的依赖。<br>
◆ 提出深度引导损失函数,实现相机位姿与高斯基元的联合优化,即使在50-60张稀疏视角的粗略初始化下也能快速收敛。<br>
◆ 引入基于MLP的位姿精修模块,结合基础模型的深度监督,在稀疏视角场景下进一步提升重建质量。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.00579">EPO: Boosting 3D Foundation Models with Edge-based Pose Optimization</a><p>本文提出Edge-based Pose Optimization (EPO)，一种无轨迹的几何优化框架，用于提升3D基础模型生成的运动恢复结构重建质量。传统3D基础模型通过跳过特征提取与匹配实现快速推理，但几何精度不足；常规光束法平差后处理需重建特征轨迹，丧失了速度优势。<br>
◆ 创新性地以边缘图对齐作为几何优化的代理信号，完全绕开特征提取和轨迹构建过程，保留了基础模型的推理速度优势。<br>
◆ 设计了完全可微的优化框架，无需显式特征对应关系即可实现端到端的位姿精化。<br>
◆ 在多个数据集和任务上的实验表明，EPO在精度上匹配甚至超越类光束法平差方法，同时显著降低运行时间和内存占用。<br>
◆ 极小的内存占用使EPO可在消费级硬件上运行，突破了传统精化方法的硬件限制，具有更强的实用性和可及性。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2606.31979">Planar-SfM: Camera Pose Estimation via Homography Graph Embeddings</a><p>◆论文提出Planar-SfM，将传统SfM中被视为退化问题的平面场景转化为可利用的几何约束来源。<br>
◆其核心思想是利用多视图中每个可见平面，通过单应性分解独立估计相对相机位姿。<br>
◆方法构建基于单应性估计的位姿图，并引入谱嵌入来识别和剔除不可靠边。<br>
◆该框架可将几何与视觉一致性映射到实线上，从而高效提取最大一致生成树用于位姿恢复。<br>
◆实验表明，该方法在篮球场等高度平面场景中显著优于传统方法，同时在IMC Phototourism等通用三维场景中达到或超过现有最优水平。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2606.31077">AnyMatch: Supercharging Universal Multi-Modal Image Matching with Large-Scale Single-View Images</a><p>◆ AnyMatch提出一种利用海量单视图图像生成多模态匹配训练数据的新框架，显著降低对昂贵真实几何标注数据的依赖。<br>
◆ 它结合单目深度估计、3D重投影、扩散式修复和跨模态图像翻译，合成具有多视角、多模态特征的图像对。<br>
◆ 其关键创新在于通过显式3D重投影生成严格满足几何一致性的标注，避免SfM-MVS流程中的误差累积。<br>
◆ 该框架具备强可扩展性，可通过输入图像和相机参数控制场景多样性与匹配难度。<br>
◆ 作者构建了大规模合成数据集Any-syn，并验证其能显著提升LoFTR、EDM、RoMa等模型在多模态匹配任务中的泛化性和鲁棒性。</p></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30058">Emergence of a Shared Canonical Object Frame from In-the-Wild Videos</a> · <a href="https://github.com/Fischer-Tom/Emergent-Canonical-Frame/">代码</a><p>◆ 论文提出一种从野外物体视频中自监督学习共享规范物体坐标系的方法，避免了传统方法对人工规范姿态标注的依赖。<br>
◆ 核心创新是将所有训练序列通过共享几何瓶颈，即一个不含类别细节的粗略规范网格，从而促使不同实例对齐到共同框架。<br>
◆ 方法学习图像像素到规范网格的稠密对应关系，并利用SfM得到的噪声相机几何估计每个视频序列的对齐变换。<br>
◆ 共享规范框架并非显式监督得到，而是从多视角一致性和预训练特征提取器的语义先验中自然涌现。<br>
◆ 在16万个野外物体视频上训练后，该方法在类别级姿态估计基准上达到与依赖规范姿态监督的方法相竞争的性能，显著提升了可扩展性。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27345">RayPE: Ray-Space Positional Encoding for 3D-Aware Video Generation</a><p>论文核心贡献是提出RayPE，一种面向三维感知视频生成的射线空间位置编码模块。现有视频DiT仅在(u,v,t)采样网格上使用RoPE，缺乏对场景三维结构的显式建模，作者由此指出Plücker互反积在代数形式上与注意力点积同为双线性结构，进而将每条相机射线的6D Plücker坐标以加性方式注入自注意力的Query与Key。<br>
◆ 基于Plücker互反积与注意力点积的双线性类比，将6D射线坐标加性注入Q/K，使注意力分数自然分解为内容项、几何项与两组交叉项，实验验证各项均不可或缺。<br>
◆ 采用Query/Key翻转设计，使对称恒等配置与互反积严格对齐，保证编码的物理一致性。<br>
◆ 针对异构相机平移尺度（SfM、深度SLAM、度量尺度）问题，将射线方向与矩幅解耦，并以log幅值的可学习函数门控编码，结合RMSNorm与QKNorm对齐。<br>
◆ 模块新增参数小于0.1%，零初始化以保留预训练权重，可即插即用至预训练视频DiT，显著提升相机可控性、跨帧三维一致性与整体视频质量。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23649">The EDGE-CALIFA Survey: Star Formation Efficiency and Galaxy Quenching across 62 Main Sequence, Green Valley, and Red Galaxies</a><p>◆ 本文发布GBT-EDGE CO(1-0)巡天，首次用绿岸望远镜系统绘制62个近邻CALIFA星系的分子气体分布，覆盖主序、绿谷和红序星系。<br>
◆ 研究创新性地结合CO观测与CALIFA积分场光谱，统一估计分子气体质量、恒星形成率、金属丰度和恒星质量面密度。<br>
◆ 论文量化发现主序、绿谷和红色星系的分子气体耗尽时间依次显著增加，表明星系越偏离主序，恒星形成效率越低。<br>
◆ 通过测试多种CO-H2转换因子，作者证明SFE下降趋势具有稳健性，不依赖特定转换因子假设。<br>
◆ 核心结论是，部分淬火星系并非缺乏分子气体，而是保留可观气体储备但形成恒星效率低，可能源于低气体密度和形态淬火共同作用。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.22856">G-MASt3R-SfM: Graph-based View Pruning and Multi-stage Optimization for Robust SfM</a><p>◆ 提出G-MASt3R-SfM，一种面向鲁棒Structure from Motion的新流程，针对MASt3R在非重叠图像对上产生错误匹配的问题进行改进。<br>
◆ 设计Graph-based View Pruning模块，利用匹配置信度构建场景图，并通过几何一致性剪除异常视图和不可靠连接。<br>
◆ 提出Multi-Stage Optimization模块，从局部一致性逐步扩展到全局一致性，分阶段优化相机参数，降低外点对整体估计的影响。<br>
◆ 相比直接使用MASt3R匹配结果的MASt3R-SfM，该方法能更有效抑制错误对应关系带来的噪声和位姿退化。<br>
◆ 在ETH3D数据集上取得相机位姿估计和三维重建的先进精度，验证了其在复杂匹配条件下的鲁棒性和实用价值。</p></td></tr>
<tr><td>2026.06.20</td><td><a href="https://arxiv.org/pdf/2606.22091">ACEsplat: Accelerated 3D Gaussian Scene Regression via RGB and Poses Only</a><p>◆ACEsplat提出了一种仅依赖RGB图像和相机位姿的逐场景3D Gaussian Splatting重建框架，避免了SfM点云、深度图等外部几何先验。<br>
◆其核心创新是用自监督场景坐标回归模块在4–5分钟内构建内部几何先验，提升现场部署的鲁棒性。<br>
◆论文进一步设计轻量级高斯初始化头，将SCR特征与坐标先验融合，为后续3DGS优化提供更好的初始表示。<br>
◆在Wayspots、Cambridge Landmarks和RealEstate10K等数据集上，方法在静态视角渲染和稀疏视角新视角合成中取得有竞争力的画质。<br>
◆整个场景映射与3DGS重建可在单GPU上15–25分钟完成，适合机器人和混合现实中的快速场景搭建。</p></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.18153">Neural Tree Reconstruction for the Open Forest Observatory</a><p>◆本文面向开放森林观测站（OFO）的低成本无人机森林制图需求，指出现有基于传统运动恢复结构（SfM）的3D树木重建存在伪影多、细节不足和林下区域重建困难等问题。<br>
◆论文的核心贡献是探索将神经辐射场（NeRF）等神经3D重建方法引入OFO数据流程，以提升森林三维地图质量。<br>
◆其创新点在于利用NeRF对稀疏视角更鲁棒、可融入数据驱动先验的特点，改善传统航拍影像在复杂森林场景中的重建局限。<br>
◆论文强调高质量3D树木重建对下游生态与气候应用的重要性，如野火模拟、碳汇监测和再造林规划。<br>
◆此外，作者还提出未来将OFO平台扩展到支持更多先进3D视觉模型，为开放、可复用的森林制图工具链奠定基础。</p></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.11766">Fast Speech Foundation Model Distillation Using Interleaved Stacking</a><p>本文探索了语音基础模型蒸馏的训练加速问题，旨在加快模型部署速度。<br>
现有的堆叠方法虽然能通过逐渐增加模型深度来加速训练，但会导致模型性能下降。<br>
◆提出了一种名为交错堆叠的新型方法，在堆叠过程中始终保持层位置不变。<br>
◆该方法有效保留了语音基础模型每层编码的独特层特有知识，解决了传统堆叠导致的性能退化问题。<br>
在SUPERB基准上的实验验证了该方法能在加速蒸馏训练的同时有效保持模型性能。</p></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.20705">MotionPyramid: Hierarchical Motion Representation and Residual Interfaces</a><p>◆提出MotionPyramid，将类感知层级的表示思想引入运动控制，从数据中学习从即时电机命令到长时程行为片段的多层动作表征。<br>
◆方法以运动跟踪教师为起点，训练递归潜变量解码器，使高层潜变量可经低层展开为 temporally extended 的全身运动程序。<br>
◆预训练后的层级被冻结，并作为下游强化学习策略的多种动作接口，支持不同控制分辨率的复用。<br>
◆实验表明，粗粒度接口能加速早期学习并提升运动规律性，细粒度接口则保留反馈控制能力和最终任务精度。<br>
◆论文还提出Residual Interfaces，使策略可同时使用粗层运动程序与细层残差修正，在结构化抽象和可控性之间取得平衡。</p></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16638">MVM-IOD: An Industrial Object-Centric Benchmark Dataset for the Evaluation of 3D Reconstruction Methods</a><p>本文针对工业3D重建缺乏真实场景数据集的问题，提出了机器视觉测量工业物体数据集MVM-IOD，核心创新点如下：<br>
◆构建了首个面向典型工业物体的多视角基准数据集，包含9种物体与2种背景组合的18个场景，并提供高精度参考3D点云与相机位姿。<br>
◆设计了系统化的数据采集方案，利用工业机械臂末端搭载相机沿半球轨迹精准拍摄，真实还原工业视觉检测设定。<br>
◆全面评估了SfM、MVS、前馈模型及2D高斯溅射等现有先进方法，为工业场景的3D重建与位姿估计建立了基准。<br>
◆揭示了此类工业图像会导致前馈方法出现分布外问题，验证了简单预处理可缓解该问题，为工业应用前馈方法提供了重要警示。</p></td></tr>
<tr><td>2026.06.13</td><td><a href="https://arxiv.org/pdf/2606.15365">PEARLS: NuSTAR and XMM-Newton Extragalactic Survey of the JWST North Ecliptic Pole Time Domain Field VI: Multiwavelength SED Analysis</a><p>本文对北黄极时域场中261个X射线源（最高红移z~5）进行多波段SED建模分析，结合恒星形成主序（SFMS）和黑洞吸积率（BHAR）框架，揭示AGN活动与宿主星系恒星形成的瞬时关联，样本X射线源的SFR普遍低于SFMS而BHAR高于群体平均值，符合X射线选样本的预期特征。<br>
◆ 首次在X射线选大样本中发现SFR相对SFMS的偏离与比AGN光度（L_AGN/M_*）呈强正相关（ρ=+0.73），最高L_AGN/M_*的星系位于或高于SFMS。<br>
◆ 发现X射线光度与SFR的强相关性（ρ=+0.80），识别出恒星形成活跃且X射线明亮的&quot;冷类星体&quot;种群，对应剧烈短时标的吸积爆发。<br>
◆ 揭示低质量星系BHAR远高于其质量对应的群体平均值，呈&quot;生长爆发&quot;模式；高质量星系则处于&quot;维持模式&quot;吸积。<br>
◆ 证明传统AGN分类（遮蔽/无遮蔽/射电噪）无法区分这些演化相，凸显X射线视角在揭示SMBH与星系瞬时耦合方面的独特价值。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14534">A Lightweight Fiducial-Based Pipeline for 3D Hyperspectral Mapping of ex-vivo Lumpectomy Specimens</a><p>本文提出了一种全自动且无需标定的轻量级流程，通过消费级RGB图像和单次高光谱采集，生成离体乳房切除术标本的3D高光谱点云。<br>
◆采用深度学习运动恢复结构骨干网络进行3D几何重建，并通过四个ArUco标记角点一致性的自定义光束法平差，在度量参考系中实现稳定。<br>
◆提出无需恢复高光谱相机位姿的配准新方法，利用双模态可见的16个标记角点驱动平面单应性，并通过正交深度图查找恢复3D坐标。<br>
在离体标本评估中，该流程的中位3D配准误差低于1毫米，2D重投影误差低于0.02毫米。<br>
加速硬件下单标本处理时间不到4分钟，证明了将其应用于保乳手术术中切缘评估的可行性。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14389">MooMIns -- Monocular 3D Reconstruction and Object Pose Estimation from Multiple Instances</a><p>该论文针对单目图像同时进行3D重建与6D位姿估计的病态问题，提出MooMIns方法，利用工业料箱场景中单图隐含的同物体多视角信息实现联合重建与估计。<br>
◆反转高斯溅射公式，将传统的多相机渲染单一场景转变为单相机渲染多个物体实例。<br>
◆结合SAM3实例分割掩码与改进的运动恢复结构流程进行方法初始化。<br>
◆采用基于图像证据的纯几何重建，有效避免了深度学习单目深度估计因训练数据先验产生的幻觉问题。<br>
实验表明，该方法在合成与真实场景中均能准确重建未见物体并可靠估计各实例的6D位姿。</p></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.10350">Multi-Angular Reflectance Anisotropy Observed from UAV Multispectral Imagery</a><p>本文针对无人机多光谱影像因低空大视场产生的几何驱动辐射变异问题，提出了一种几何感知的多角度观测提取工作流程，从二向性反射分布函数视角量化观测几何效应。<br>
◆提出基于运动恢复结构优化相机参数，并将正射影像均一区域重投影到多视点原始子图像的方法，实现同目标多视角下多波段反射率与几何参数的联合提取。<br>
◆引入在观测天顶角与相对方位角域进行逐波段极坐标可视化的分析方法，直观揭示了几何效应对多角度反射率的影响规律。<br>
◆通过草地目标实验发现十个波段均存在显著反射率各向异性，红边与近红外波段的反射率变异性高达119%至137%。<br>
该研究证明了观测几何效应对辐射一致性具有不可忽视的影响，为无人机影像精准辐射校正提供了新依据。</p></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09218">Minimal Solvers for Full-DoF Motion Estimation from Asynchronous Differential SfM</a><p>本文提出了一种基于异步光流直接进行全自由度自运动估计的新框架，旨在联合恢复角速度和线速度，以解决事件相机异步数据流对传统同步算法的挑战。<br>
◆将微分对极约束解耦为独立的角速度和线速度分量，并推导了其面向异步数据的公式。<br>
◆通过引入旋转动力学的一阶近似将约束方程转化为多项式形式，推导出首个代数最小五点求解器。<br>
◆通过截断高阶角速度项，提出了一种加速求解器以满足高速场景的实时性需求。<br>
实验表明该异步方法在精度和对时空噪声的鲁棒性上优于传统同步方法，为高速机器人的连续时间运动估计奠定了基础。</p></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06695">S23DR 2026 Winning Solution</a><p>本文提出了S23DR 2026挑战赛的首胜方案，解决了从稀疏SfM、拟合深度和语义分割中进行结构化3D线框重建的问题。<br>
◆将顶点视为条件集，利用基于Perceiver风格场景标记的条件流匹配DiT，对64个顶点标记进行去噪。<br>
◆采用两阶段重建策略，首先通过全局通道预测粗略结构，接着利用裁剪外壳的第二通道进行细化。<br>
◆引入小型多样本一致性步骤，有效保持了随机采样器的稳定行为。<br>
该系统最终在私有排行榜上排名第一，取得了0.654的HSS成绩。</p></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03577">Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching</a><p>本文针对多模态大语言模型在宽基线匹配中缺乏系统评估与训练框架的问题，深入探索并提升了其复杂空间推理能力。<br>
◆构建了ReasonMatch-Bench基准，按视点位移和匹配粒度分层，揭示了当前模型在细粒度宽基线对应任务上远逊于人类的显著缺陷。<br>
◆建立了可扩展的数据生成流水线，从大规模RGB-D视频和SfM重建等3D语料库中自动提取宽基线视图对，提供多样且可验证的监督信号。<br>
◆提出了动态对应强化学习算法DCRL，结合图像级视点递进与点级对应课程，通过可验证奖励优化模型而无需显式思维链监督。<br>
实验表明，DCRL显著提升了宽基线匹配及跨基准的空间推理性能，同时维持了良好的通用视觉理解能力。</p></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03406">SAMatcher: Co-Visibility Modeling with Segment Anything for Robust Feature Matching</a><p>本文提出SAMatcher框架，将特征匹配转化为共可见性建模问题，突破了现有方法仅停留在像素级而缺乏跨视图共可见区域显式建模的局限。<br>
◆不同于直接匹配局部特征，该方法首创预测共可见区域掩码和边界框作为对应估计的结构化先验。<br>
◆基于SAM模型引入对称跨视图交互机制，实现了视图间的双向特征交换与跨视图语义对齐。<br>
◆提出统一监督方案，通过掩码学习、框回归及掩码框一致性约束联合优化掩码预测与框定位。<br>
实验表明该方法在大视角和尺度变化下显著优于现有方法，并证实单目分割模型可扩展至多视图推理，为图像匹配提供新视角。</p></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.02406">Edge Prediction for Roof Wireframe Reconstruction with Transformers</a><p>本文提出了一种受DETR启发的端到端Transformer编解码器架构，用于从稀疏SfM点云和地面语义数据中重建3D房屋屋顶线框模型。<br>
◆提出基于语义优先级对稀疏SfM点云进行动态下采样，并融合格式塔与ADE20k类别特征进行增强。<br>
◆将点云投影至冻结自编码器生成的潜特征图中提取额外格式塔特征编码，与点特征融合以丰富分割上下文。<br>
◆利用交叉注意力机制，将学习到的查询嵌入直接解码为3D线框边缘。<br>
该方法在HoHo 22k数据集上显著超越手工与学习基线，以0.6476的混合结构得分在S23DR挑战赛中夺得亚军。</p></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01939">SAVMap: Structure-Aided Visual Mapping of Large-Scale 2.5D Manhattan Wireframes from Panoramic Video</a><p>本文提出了SAVMap方法，仅利用全景视频相机作为传感器输入，即可生成工业仓库货架和照明设施的语义线框地图。<br>
◆结合语义分割网络前端，从全景视频校正图像中提取稀疏的语义结构特征点如货架角点和灯具中心，并在图像序列中对其进行跟踪。<br>
◆提出一种结合曼哈顿网格等现实世界几何关系的约束运动恢复结构算法，从而计算构成线框地图的精确三维点。<br>
该方法在拥有46排大型货架的仓库中得到了验证，仅用一小时全景视频便成功构建了超五千个货架元素的线框地图。<br>
实验结果表明，该地图相对于真实值的总体平均绝对误差仅为4.8厘米，展现了出色的可扩展性与高精度。</p></td></tr>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00450">Optimizing 3D Gaussian Splatting via Point Cloud Upsampling</a><p>本文旨在解决3D高斯溅射性能严重依赖初始种子点质量的问题，通过点云上采样优化其初始化过程。研究评估了线性插值、三角插值、样条表面重建、移动最小二乘和Voronoi生成等多种点云上采样方法。<br>
◆提出了一种深度引导的点提升方法，利用深度图保持与运动恢复结构重建的几何一致性。<br>
◆揭示了不同上采样策略的适用场景，如表面重建方法适用于有机细节场景，简单插值适用于分段平滑几何。<br>
◆证实深度引导方法在整个场景特别是无纹理区域能有效添加几何感知点。<br>
研究最终基于场景特征和计算约束，为选择合适的上采样方法提供了实用指南，推进了对点云初始化影响3DGS质量的理解。</p></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31414">Beyond Instance-Level Alignment and Uniformity: Semantic Factor Learning for Collaborative Filtering</a><p>本文提出SaFeAU框架，通过语义因子增强对齐与均匀性，解决传统协同过滤实例级学习导致的假阴性标签问题，使矩阵分解无需图邻域聚合即可捕获高阶协同过滤信号。<br>
◆提出语义因子路由，将物品表示解耦为独立的全局语义因子。<br>
◆设计语义因子匹配，识别与已交互物品共享语义因子的未交互物品作为潜在正样本，丰富稀疏监督信号。<br>
◆构建语义对齐，同时对观测和潜在正样本对进行对齐，并促进用户与物品表示的均匀性。<br>
实验表明，该框架在稀疏数据集上的推荐准确度和计算效率均优于现有的图卷积与矩阵分解方法。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30513">The JADES Mass-Metallicity and Fundamental Metallicity Relations at $z\gtrsim2$ Using New High-Redshift Metallicity Calibrations</a><p>◆本文利用JADES中601个恒星形成星系的JWST/NIRSpec叠加光谱，系统测量了1.4&lt;z&lt;7.0的质量-金属丰度关系和基本金属丰度关系。<br>
◆创新点在于采用基于高红移星系的最新强发射线金属丰度标定，降低了传统本地标定用于早期宇宙时的系统偏差。<br>
◆研究发现MZR斜率从本地到z≈5演化较弱，但归一化随红移平滑下降，表明星系气体金属富集随宇宙时间逐步增强。<br>
◆在z≳5，低质量星系金属丰度继续下降而高质量端相对稳定，导致MZR整体变陡，揭示早期低质量星系更受反馈和气体流动影响。<br>
◆论文还发现固定质量下金属丰度与SFMS偏移存在较弱反相关，说明FMR可能在z≈5已开始形成，并指出现有模拟尚难同时再现各红移的斜率和归一化。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30310">City-Mesh3R: Simulation-Ready City-Scale 3D Mesh Reconstruction from Multi-View Images</a><p>本文提出City-Mesh3R框架，实现从大规模无序图像直接重建适用于仿真的城市级高保真水密三维网格，克服了现有方法几何缺失和表面噪声的问题。<br>
◆采用基于分治策略的端到端图像到网格重建流程，取代传统的全局稀疏SfM初始化与分布式稠密重建，使模型可扩展至任意大规模场景。<br>
◆利用拓扑图像聚类进行聚类独立稀疏SfM与地图合并，无需穷举图像特征匹配即可构建稀疏城市地图。<br>
◆结合几何感知相机选择与曲率感知自适应顶点密度重网格化技术进行表面细化，有效保障网格几何规则且细节精细。<br>
◆通过空间分区与网格缝合技术无缝拼接局部网格，生成全局水密城市网格，验证了分布式端到端处理的卓越扩展性与重建保真度。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28125">CLEAR-NeRF: Collinearity and Local-region Enhanced Accurate 3D Reconstruction in Unbounded Scenes</a><p>本研究提出CLEAR-NeRF方法，将基于NeRF的三维重建应用于多关注区域的无界场景，提升了应对光照和位姿变化的鲁棒性，并确保了适用于数字孪生的度量精度。<br>
◆自动局部区域定位检测与重建，无需增加子模块即可无缝优先处理关注区域。<br>
◆共线性强制的射线采样，以学习平滑的平面和曲面。<br>
◆深度定位邻域点提取，有效抑制表面伪影。<br>
◆几何相关颜色聚合，缓解由光照和位姿引起的颜色变化。<br>
实验表明该方法的性能显著优于基线NeRF模型和传统SfM-MVS解决方案。</p></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26725">Joint 2D-3D Segmentation and Association in Street-level Imaging</a><p>本文提出了一种联合2D-3D分割与关联的统一框架，将视觉语义与多视图几何推理相结合以解析街景图像。<br>
◆提出基于零样本检测分割与运动恢复结构重建的跨视图对应方法，摆脱了传统对时序帧跟踪的依赖。<br>
◆设计了3D驱动的关联机制取代传统2D多目标跟踪，利用几何一致性在宽基线视角和多变条件下稳健保持目标身份。<br>
该流水线融合了2D纹理线索与全局3D上下文，具备高度扩展性且适用于多种对象类型。<br>
实验证明，该框架在真实序列覆盖度上大幅提升，在复杂城市场景中较纯2D跟踪方法实现了22%的性能增益。</p></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26103">Global Structure-from-Motion Meets Feedforward Reconstruction</a> · <a href="https://github.com/colmap/gluemap">代码</a><p>该论文深入分析了传统运动恢复结构方法在低纹理和对称等复杂场景易失败，而前馈重建方法虽能应对这些挑战却受限于可扩展性与精度的现状。<br>
为此，论文提出了一种全新的SfM流程，成功将传统方法与前馈方法的优势相结合。<br>
◆系统性分析了两类方法的局限性，并创新性地融合了传统SfM与前馈3D重建技术。<br>
◆设计出优势互补的全新管线，既具备前馈方法在退化场景下的强鲁棒性，又保留了传统方法在标准场景下的高精度与可扩展性。<br>
实验证明该方法在广泛场景中均达到了最先进水平，并且已将系统开源供社区使用。</p></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25294">Geometry-Aware Image Flow Matching</a><p>本文针对自然图像生成领域局限于欧几里得假设而忽略数据内在几何结构的问题展开研究。研究发现自然图像的语义信息主要编码在方向分量中，范数分量可由全局平均值近似，这表明自然图像能在超球面上被有效建模。<br>
◆提出球面最优传输流匹配方法，利用角距离实现几何感知的生成建模。<br>
◆提出球面流匹配方法，将动态过程直接约束在流形上进行求解。<br>
实验证明这些几何感知方法的性能显著优于欧几里得基线模型。本工作为弥合黎曼流形建模与自然图像生成之间的鸿沟提供了全新视角。</p></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23397">Joint Target-Less Intrinsic and Extrinsic Camera-LiDAR Calibration using Deep Point Correspondences</a><p>本文提出首个完全无需标定板的相机与激光雷达联合标定流程，突破了现有基于深度点对应的标定方法需已知内参的局限。该方法利用深度像素点对应关系，可同时估计包含径向与切向畸变的针孔相机内参以及相机与激光雷达的外参。<br>
◆通过运动恢复结构实现相机内参的自动初始化。<br>
◆将相机与激光雷达特征匹配推广至包含畸变且内参未知的原始图像。<br>
◆将对应点估计与内参及外参的联合非线性优化进行紧密耦合。<br>
在KITTI数据集上的实验表明，该联合标定方法在恢复精确内参的同时有效提升了外参的标定精度。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21599">JWST Advanced Deep Extragalactic Survey (JADES) Data Release 5: stellar population catalogue for galaxies in GOODS-N and GOODS-S</a><p>本文发布了JADES第五次数据释放的星系恒星种群星表，利用深空JWST成像和多波段数据对GOODS-N和GOODS-S区域约50万个源进行了均匀的贝叶斯物理性质推断。<br>
星表推导了恒星质量、恒星形成率及尘埃消光等参数的后验分布，推进了对z=1至9约35万个星系低质量极限的测量和近期恒星形成约束。<br>
◆创新性地采用随红移演化的星系主序先验来建模非参数化星系恒星形成历史，在保留非参数灵活性的同时为其提供了物理驱动的长期形状。<br>
◆该先验将恒星质量增长与恒星形成率相联系，允许数据支持下的显著偏离，有效缓解了暗弱源的非物理解并减少了红移、年龄、尘埃与金属丰度间的简并性。<br>
经过验证的公开星表为研究宇宙演化中星系生长、熄灭及恒星质量积累提供了可靠的统计样本。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21209">Sensitivity analysis of Stochastic Fluid Models: Stationary and transient quantities with applications</a><p>本文首次针对随机流体模型建立了敏感性分析的理论与结果。<br>
◆推导了该类模型中关键稳态量和瞬态量的敏感性分析表达式。<br>
◆构建数值算例验证了该方法在劣化系统与保险风险过程等排队系统中的应用潜力。<br>
◆为更广泛的马尔可夫调制模型的敏感性分析研究奠定了理论基础。<br>
这些成果不仅填补了随机流体模型敏感性分析的空白，也拓宽了相关理论在复杂系统中的应用边界。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21051">Transcoding a 3D Gaussian Splatting Model from a Plenoptic Point Cloud or Mesh without the Original Multi-view Images</a><p>本文提出了一种端到端的转码管线，在无法获取原始多视图图像的情况下，可直接从现有的全光点云或网格模型生成3D高斯溅射模型。<br>
◆提出一种自定义初始化策略，有效引导3DGS模型的学习过程。<br>
◆引入几何约束机制，确保最终生成的3DGS模型与输入的点云或网格表面紧密对齐。<br>
实验表明，该管线生成的3DGS模型不仅视觉质量高，其使用的高斯点数量也远少于原始密集点云。<br>
与传统SfM初始化方法相比，该自定义初始化显著加快了模型的收敛速度，并实现了更清晰的表面表示。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19797">Depth2Pose: A Pose-Based Benchmark for Monocular Depth Estimation without Ground-Truth Depth</a> · <a href="https://kocurvik.github.io/depth2pose">代码</a><p>该论文提出Depth2Pose框架，将单目深度估计的评估与下游几何任务结合，解决了传统深度误差指标无法反映深度对下游任务有用性的问题。<br>
◆提出以相对相机位姿估计精度作为任务驱动的深度质量代理指标，通过结合深度预测与特征对应关系来评估单目深度估计器。<br>
◆打破对昂贵逐像素真实深度标注的依赖，仅需通过运动恢复结构获取相机位姿即可评估，使框架适用于大尺度或严重遮挡等困难场景。<br>
◆构建了D2P数据集，包含常见训练数据分布之外的极具挑战性的场景。<br>
实验表明，在传统基准上表现优异的方法在相同数据集上位姿指标良好，却难以泛化到D2P数据集，该评估框架及代码已开源。</p></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2605.18052">Efficient 3D Content Reconstruction and Generation</a><p>该论文致力于推动自动3D内容创建技术的发展，以替代耗时的人工建模和扫描流程。论文的核心贡献涵盖了3D生成与3D重建这两个互补的研究范式。<br>
◆在3D生成方面，提出了Instant3D方法，创新性地将多视角扩散与前馈稀疏视角3D重建相结合，在5至20秒内即可生成高质量的3D资产。<br>
◆在3D重建方面，开发了FastMap运动恢复结构流程，通过广泛结合一阶优化与融合GPU内核，相比现有最优方法实现了高达10倍的加速。<br>
◆FastMap在实现极致加速的同时，依然保持了与之前方法相当的相机位姿估计精度和下游新视角合成质量。</p></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2605.17014">RHINO: Reconstructing Human Interactions with Novel Objects from Monocular Videos</a> · <a href="https://lxxue.github.io/RHINO">代码</a><p>本文提出了RHINO三步框架，从单目RGB视频中共同恢复人、未知物体和静态场景的3D重建，解决了深度模糊、遮挡和运动纠缠的难题。同时，该研究构建了包含手持单目视频与4D捕捉真值的新数据集，并在新视角合成与4D重建任务上超越了现有基线。<br>
◆利用3D感知基础模型稳定结构恢复，分别从前景和背景像素提取粗糙物体形状与表观运动以及场景形状与相机运动。<br>
◆通过估计人体并从表观运动中减去相机运动来提取物体真实运动，成功将人、物体和场景对齐到统一的世界坐标系中。<br>
◆采用具有逐组件符号距离场的组合式神经场细化形状，并引入可微接触先验吸引表面同时惩罚穿透，提升重建的物理合理性。</p></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2605.16964">SemaVoice: Semantic-Aware Continuous Autoregressive Speech Synthesis</a><p>现有连续自回归语音合成存在语义建模与连续语音表示不匹配的问题，导致模型过度关注低级声学纹理而牺牲高级语义连贯性，加剧了生成误差累积。为解决此问题，本文提出SemaVoice，一种面向高保真零样本文本转语音的语义感知连续自回归框架。<br>
◆引入语音基础模型引导的对齐机制，精炼连续语音表示以更好捕获局部语义一致性与全局结构关系。<br>
◆在自回归框架内采用块级扩散头，基于精炼后的表示条件进行高质量语音合成。<br>
实验表明，SemaVoice在Seed-TTS基准上取得1.71%的英文词错率，主客观评估均媲美前沿开源系统，且验证了该对齐机制在不同表示粒度下的显著提升效果。</p></td></tr>
<tr><td>2026.05.15</td><td><a href="https://arxiv.org/pdf/2605.16628">SCARED-C: Corrected Camera Poses for Endoscopic Depth Estimation</a><p>本论文指出了广泛使用的内窥镜深度估计基准SCARED数据集存在非关键帧位姿误差严重的问题，导致其可靠标注仅限35个关键帧。<br>
◆提出SCARED-C修正数据集，利用运动恢复结构系统COLMAP重新估计所有帧的相机位姿，有效消除了原数据集由机器人运动学引入的误差。<br>
◆设计了尺度恢复步骤，通过关键帧的真实深度图将重建结果对齐到度量空间，确保了深度数据的物理尺度准确性。<br>
◆大幅扩充了高质量的可用数据，将可靠的RGB-D图像对数量从原本的35个增加至17135个。<br>
该研究还通过立体视差评估和单目深度估计实验验证了修正位姿的有效性，并公开了数据集与代码。</p></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.14880">Denoising-GS: Gaussian Splatting with Spatial-aware Denoising</a><p>本文提出Denoising-GS框架，将3D高斯溅射的优化过程重新定义为基元去噪过程，解决了现有方法仅调整位置而忽略空间结构从而引入噪声的问题。<br>
◆设计了保留空间优化流的优化器，实现连贯且有方向性的去噪而非随机扰动。<br>
◆提出空间梯度去噪策略，结合基元的空间支撑确保梯度一致性更新。<br>
◆引入基于不确定性的去噪模块，通过估计基元的不确定性来修剪冗余和噪声基元。<br>
◆采用空间连贯性细化策略，在稀疏区域选择性地分裂基元以维持结构完整性。<br>
实验表明该方法在提升新视角合成保真度的同时保持了表示紧凑性，在多个基准上达到最佳性能。</p></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.14629">Efficient Dense Matching for Enhanced Gaussian Splatting Using AV1 Motion Vectors</a><p>本文针对3D高斯泼溅依赖初始点云质量且传统SfM管道计算成本高、无纹理区域点云稀疏的问题，提出了一种基于AV1的特征检测与匹配管道。<br>
◆利用AV1视频编解码器固有的运动向量进行特征匹配，绕过了计算昂贵的穷举匹配，同时保持了几何鲁棒性。<br>
◆该管道能生成比传统SfM密集最多八倍的点云，有效解决了无纹理区域的稀疏性问题。<br>
这种增强的密集初始化直接提升了3DGS的整体性能表现。<br>
实验表明，该方法使VMAF指标提升了9分，且达到基准质量所需的平均训练时间减少了63%，显著提高了重建效率和视觉保真度。</p></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.12774">WildPose: A Unified Framework for Robust Pose Estimation in the Wild</a><p>本文提出了WildPose，一个统一的单目位姿估计框架，有效解决了动态环境下的位姿估计难题，同时在纯静态和低自运动场景中保持SOTA性能。<br>
◆创新性地将前馈模型的丰富感知前端与可微束调整的端到端优化两种强大范式相连接。<br>
◆基于冻结的预训练MASt3R特征骨干构建了3D感知更新算子，强化了模型的3D空间理解与特征关联能力。<br>
◆设计了高容量运动掩码检测器，利用同一骨干网络提取的多级3D感知特征精准识别并屏蔽动态物体干扰。<br>
广泛的实验证明，该框架在动态、静态及低自运动等多种基准测试上均持续超越现有方法。</p></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.12437">3D Gaussian Splatting for Efficient Retrospective Dynamic Scene Novel View Synthesis with a Standardized Benchmark</a><p>本文针对同步多视角动态场景的回顾式新视角合成问题，提出在具备强几何约束的同步多视角设置下，无需使用显式时间耦合或复杂多体约束。<br>
◆提出一种无时间变形约束的3D高斯溅射方法，通过初始化起始时刻的SfM点云并随时间传播优化高斯，实现高效的动态场景新视角合成。<br>
◆构建基于Blender的动态多视角数据集生成框架，能生成高质量同步摄像机阵列并以标准格式导出，消除坐标系与数据流水线的不一致性。<br>
◆利用该框架创建动态基准测试套件，在受控条件下对代表性NeRF和3DGS方法进行标准化评估，推动动态新视角合成方法可复现性研究。<br>
研究表明，在同步多视角配置下仅用3D高斯溅射即可高效实现动态场景合成，同时提供的数据框架填补了该领域标准化基准的空白。</p></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.11691">Compositional Neural Operators for Multi-Dimensional Fluid Dynamics</a><p>本文针对科学基础模型预训练成本高且缺乏可解释性的问题，提出了用于二维流体动力学的组合神经算子框架。该框架的核心思想是将复杂偏微分方程分解并预训练为一系列基础物理算子。<br>
◆构建了包含对流、扩散、非线性对流专用算子及泊松求解器的模块化库，有效解决了不可压缩流体中的压力与速度耦合问题。<br>
◆设计了带有聚合器的适应模块，通过最小化数据损失和源自控制方程的物理残差来学习基础算子间的非线性相互作用。<br>
在对流扩散、伯格斯和纳维-斯托克斯方程上的实验表明，该方法显著提升了模型对新物理系统的适应性与可解释性，并促进了预训练模块的高效复用。</p></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.10204">3DReflecNet: A Large-Scale Dataset for 3D Reconstruction of Reflective, Transparent, and Low-Texture Objects</a><p>本文针对反射、透明和弱纹理物体3D重建的难题，提出了超大规模混合数据集3DReflecNet。<br>
◆构建了超22TB的大规模混合数据集，包含逾12万个基于物理渲染的合成实例与1千多个真实世界物体，总计超700万帧多视角图像。<br>
◆数据涵盖多种材质、复杂光照及广泛几何形态，并创新性地利用扩散模型管道从真实与LLM合成的2D图像生成3D形状。<br>
◆为图像匹配、运动恢复结构、新视角合成、反射去除和重照明五个核心任务设计了评估基准。<br>
大量实验证明现有先进方法在这些复杂材质下难以保持精度，凸显了该数据集对推动鲁棒3D视觉模型发展的重要价值。</p></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.10174">BathyFacto: Refraction-Aware Two-Media Neural Radiance Fields for Bathymetry</a><p>BathyFacto是一种集成于Nerfstudio的折射感知双介质神经辐射场方法，旨在解决浅水测深中水面折射导致的深度偏差，生成高精度水下点云。<br>
◆提出基于共享哈希网格密度场与介质条件颜色头的双段光线追踪机制，依斯涅尔定律将光线分为空气直线段与水中折射段渲染。<br>
◆设计折线密度包装...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.05.08</td><td><a href="https://arxiv.org/pdf/2605.07143">TriP: A Triangle Puzzle Approach to Robust Translation Averaging</a><p>本文提出了TriP，一种基于三角形的鲁棒平移平均框架，旨在从成对相对平移方向中恢复相机位置。<br>
◆利用三角形几何推断局部边尺度，并在对数域同步重叠三角形的尺度以恢复全局边长，通过高阶一致性有效对抗恶意与结构化腐蚀。<br>
◆无需额外反塌缩约束即可避免塌缩问题，因为对数尺度同步在构造上直接排除了退化的零尺度解。<br>
◆为精确的相机位置恢复提供了极强的理论保证。<br>
该方法完全可并行化且计算高效，能自然扩展至数百万相机的图。<br>
在合成和真实数据集上的实验表明，TriP大幅超越了所有现有的平移平均方法。</p></td></tr>
<tr><td>2026.05.06</td><td><a href="https://arxiv.org/pdf/2605.05351">egenioussBench: A New Dataset for Geospatial Visual Localisation</a> · <a href="https://github.com/fratopa/egenioussBench">代码</a><p>◆ We present egenioussBench, a visual localisation benchmark built on geospatial reference data: a city-scale airborne 3D mesh and a CityGML LoD2 model.<br>
◆ This pairing reflects deployable mapping assets and supports true scalability beyond traditional SfM-based approaches.<br>
◆ The query data comprise smartphone images with centimetre-accurate, map-independent ground truth obtained via PPK and GCP/CP-aided adjustment.</p></td></tr>
<tr><td>2026.05.03</td><td><a href="https://arxiv.org/pdf/2605.01852">DP-SfM: Dual-Pixel Structure-from-Motion without Scale Ambiguity</a> · <a href="https://github.com/lilika-makabe/dp-sfm-tpami.git">代码</a><p>◆ Multi-view 3D reconstruction, namely, structure-from-motion followed by multi-view stereo, is a fundamental component of 3D computer vision.<br>
◆ In general, multi-view 3D reconstruction suffers from an unknown scale ambiguity unless a reference object of known size is present in the scene.<br>
◆ In this article, we show that multi-view images captured using a dual-pixel (DP) sensor can automatically resolve the scale ambiguity, without requiring a reference object or prior calibration.</p></td></tr>
</tbody>
</table>

</details>

[2026-11](#m-2026-11) · [2026-10](#m-2026-10) · [2026-09](#m-2026-09) · [2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06) · [2026-05](#m-2026-05)

<h2 id="m-2026-11">2026-11 · 32 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 32 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41905">Scaffold3D: SfM-Conditioned Pointmap Prediction for Multi-View 3D Reconstruction</a> · <a href="https://ethz-vlg.github.io/scaffold3d">代码</a><p>论文提出Scaffold3D，一个以SfM为条件的多视图三维重建框架，将全局一致的SfM脚手架传播到稠密几何预测中。<br>
◆ 将图像patch对齐的SfM点token注入成对前馈pointmap预测器，在保留图像token推理能力的同时用显式SfM结构条件化稠密预测。<br>
◆ 针对成对pointmap在局部坐标系中预测的特点，采用全局对齐与SfM锚定项进行融合，提升多视图几何一致性。<br>
◆ 把SfM脚手架条件化确立为连接学习式pointmap预测与经典几何优化的实用接口。<br>
在ScanNet++、ETH3D、Tanks&amp;Temples及域外MV-dVRK上整体优于前馈重建、点token传播、深度补全和近期几何条件模型，低重叠与无重叠区域提升尤其明显。<br>
结果表明该方法在标准基准和跨域场景中均具竞争力，并为多视图三维重建提供了有效的SfM条件化范式。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41904">DesignOrbit: Exploring the Unseen Sides of a Design in Context from a Single Image</a><p>该论文针对建筑可视化中现有视频模型不足的问题，提出从单图及文本提示生成建筑在预期环境中360°轨道预可视化的DesignOrbit。<br>
◆ 系统提炼ArchVis输出需求，并据此设计新的训练流程。<br>
◆ 提出适合建筑师迭代设计流程的输入方式与上下文轨道视频生成模型。<br>
◆ 实现几何一致的未见侧面揭示，SfM评估中完整360°轨道成功率超最强基线3倍以上。<br>
◆ 真实建筑师用户研究中，DesignOrbit在超过90%的比较中被偏好。<br>
总体贡献在于将生成视频能力对齐实际ArchVis工作流，提升建筑方案快速原型与预可视化的可用性。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41374">Beyond Pairwise Similarity: Efficient Token Compression via Spatiotemporal Basis Construction in Video Large Language Models</a><p>论文指出仅靠token相似性不足以识别视频冗余，低相似token仍可能由其他token联合重构。为此提出免训练的MTRC压缩框架，通过构建紧凑时空基集合尽量保留视频信息。<br>
◆ 设计时间选择模块TSM，用前帧保留token重构当前帧，并将难以重构的token加入候选池。<br>
◆ 引入空间过滤模块SFM，用少量同帧token联合重构候选token，移除可共同表示的冗余内容。<br>
◆ 通过TSM与SFM协同实现更高效压缩，且无需训练即可适配VLLM。<br>
在四个基准和两个VLLM骨干上验证有效性与泛化性，LLaVA-OneVision上仅保留15%视觉token仍达未压缩模型100.2%平均准确率，并带来5.7倍LLM预填充加速。</p></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.39362">PerturbGS: Fast and Scalable Gaussian Splatting via Camera Perturbations</a><p>PerturbGS提出一种不依赖视角数量的快速可扩展3DGS重建框架，面向无位姿输入的稠密与稀疏视角。<br>
◆ 核心创新是将相机扰动作为暴露几何歧义的统一机制，在3DGS训练前和训练中均可使用。<br>
◆ 提出基于相机扰动的初始化CPI，通过扰动识别深度不一致点云并与重复点云一并剔除，获得紧凑初始化。<br>
◆ 提出基于相机扰动的自适应密度控制CPA，在输入与扰动视角下剪除低渲染贡献高斯，并按组致密化以抑制冗余增长。<br>
该框架在稠密视角下避免GPU显存耗尽，在稀疏视角下减少SfM配准失败及位姿和深度误差带来的伪影，生成更清晰的新视角。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.39121">Keystone: Proper Refinement Matters More Than Accurate SfM Initialization</a> · <a href="https://keystone-refine.github.io/">代码</a><p>论文提出Keystone，一个简单而通用的相机位姿精化框架，从任意方法（如VGGT等前馈重建网络）获得初始位姿，再利用局部特征匹配进行多轮三角化和Bundle Adjustment迭代优化。对于超出单次前馈处理范围的大场景，它将场景分成两组交叠块交替预测，并通过共享图像上的相似变换平均对齐到统一坐标系后整体精化。论文的核心发现是前馈位姿虽有噪声但已足够作为初始化，恰当的精化比追求高精度SfM初始化更重要。<br>
◆ 以多轮三角化和Bundle Adjustment统一精化前馈、经典及混合初始化，显著缩小不同初始化间的精度差距。<br>
◆ 设计交叠分块预测与相似变换平均对齐策略，使大场景和长视频能在统一框架中整体优化。<br>
◆ 证明含噪前馈位姿足以支撑高精度重建，并在镜头畸变、长视频等挑战场景中优于经典SfM和更复杂的混合流水线，为后续研究提供强基线。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36291">LiteCalib: Fast, Model-Agnostic Single-View Camera Calibration</a> · <a href="https://kocurvik.github.io/litecalib">代码</a><p>本文提出LiteCalib，一种快速且模型无关的单视图相机标定方法，核心是仅预测稀疏中间表示即可完成标定。<br>
◆ 发现稀疏中间表示足以拟合相机模型参数，替代已有方法依赖的稠密逐像素场，从而显著提升速度并保持精度。<br>
◆ 构建CommonsPano数据集，包含9891张宽松许可的公开全景图，并结合现有数据扩大训练规模。<br>
◆ 在直接标定精度以及相对位姿估计、SfM和三维重建等下游任务上系统评估，验证方法较此前最优方法更快且更准确。<br>
◆ 公开代码与数据集，便于复现和后续研究。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.30769">Observability limits of nonrigidity screening in structure from motion</a><p>论文针对稀疏SfM默认静态场景、但变形仍可能产生看似合理重建的问题，指出现有重投影误差汇总忽略了误差在点与视角间的排列信息。<br>
◆提出基于投影重投影残差的非刚性筛查诊断，先剔除可由小点/相机调整及随时间变化的简单空间趋势解释的成分，再衡量残差与固定时空模式的对齐。<br>
◆该诊断仅使用一次估计的SfM重建，定位为筛查证据而非物理变形估计。<br>
在四组合成管状数据中，它检出全部8个预设运动采集，而误差幅度汇总仅检出5或6个；每族阈值取其他三族最高静态分数，因此最高静态样本也会阳性。<br>
在20个外观与流程变化的重建变体中，同阈值下保持19个阳性、1个数值弃权。<br>
结果表明误差排列能揭示幅度汇总遗漏的不一致，可用估计相机、3D点和图像观测标记需进一步检查的合理重建。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34932">MERLoc: Robust Robot Localization in Dynamic Environments with Pose-Based Retrieval over 3D Gaussian Splatting References</a><p>MERLoc将单次度量3D高斯泼溅扫描转化为稠密的功能参考记忆，用于动态环境中的鲁棒机器人定位。<br>
◆在机器人可达空间按目标密度采样并离线渲染参考视角，预编码后使推理阶段无需参考编码器。<br>
◆采用基于位姿的检索，按空间邻近和观察方向选择参考，而非外观匹配，从而在存在先验时规避视觉歧义。<br>
◆渲染的参考记忆优于由Structure-from-Motion定位的真实图像缓存，减少对真实图像采集的依赖。<br>
◆在仿真和真实动态场景、一个经典与四个学习定位后端上，位姿检索多数匹配或优于外观检索，真实数据中九个后端/划分组合将位置RMSE降低15-60%。<br>
◆系统可在Jetson Orin NX上以5 Hz板载运行，并支持导航策略在有人员走动和物体挪动的走廊中成功通行。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34046">End-to-End Image-Goal Navigation for Agile Quadrotors via Recurrent State Distillation</a><p>本文提出首个面向未知三维环境的端到端图像目标导航策略，直接输出四旋翼推力与角速率，无需SLAM、VO、SfM等状态估计或独立速度控制器。<br>
◆创新点一：将单目图像目标导航从平面动作空间推进到敏捷四旋翼低级控制，实现图像到推力/角速率的直接映射。<br>
◆创新点二：设计四阶段训练流水线，融合几何与运动监督、特权教师蒸馏和端到端强化学习微调，训练递归视觉策略。<br>
◆创新点三：在未见环境中验证零样本真机部署，兼顾大规模仿真评测与真实室内飞行。<br>
在1000次未见环境飞行中达到82.3%成功率、成功飞行平均终端位置误差0.10米，真机未见室内25次试验零样本成功率84%。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33824">Revisiting Monocular In-Hand Object Scanning: Dataset, Pose Estimation, and Surface Reconstruction</a><p>本文针对单目手机视频的手持物体扫描（IHOS），提出数据集、位姿估计与表面重建一体化框架，以推动非专家用户的3D数字化。作者构建ToysRUs高质量数据集，包含4K超高清单目视频拍摄的多样小雕像，为IHOS提供真实基准。研究揭示IHOS中SfM面临连续帧基线小、大视角长程帧特征匹配稀疏及动态手部遮挡等关键挑战。<br>
◆提出按足够角度间隔采样子序列分别做SfM，并迭代拼接子轨迹为统一全局轨迹的位姿估计方案。<br>
◆提出遮挡感知2D Gaussian Splatting，通过不透明度渲染并在手部区域省略不透明度损失实现高保真表面重建。<br>
定量与定性实验表明，该框架在几何精度和光度保真度上显著优于神经隐式表示和3D基础模型等现有方法。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32231">ST-SfM: Spatio-Temporal Structure-from-Motion for Initialising 4D Gaussian Splatting</a><p>本文提出ST-SfM，一种面向同步标定多相机视频的稀疏时空SfM方法，为4D高斯泼溅提供包含运动信息的初始化。<br>
◆ 将场景分为静态与动态两分支，分别估计静态三维结构和动态四维点。<br>
◆ 静态分支在每相机时序中值图像上检测结构，经时序稳定性门控后沿极线匹配。<br>
◆ 动态分支以视频体中的时空兴趣点为候选，用HOG3D描述，并仅在极线与时间均一致的候选间匹配。<br>
◆ 采用拒绝不一致合并的并查集跟踪，并用RANSAC跨所有视角对三角化，得到静态3D点和含亚帧时间的动态4D点。<br>
用ST-SfM所得稀疏4D点云初始化4D高斯泼溅。<br>
在N3DV场景上，相较随机初始化，方法在PSNR、SSIM和LPIPS上均取得提升。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.38013">Depth Completion as In-Context Tabular Regression</a><p>本文把深度补全重新表述为上下文表格回归，提出无需补全专用训练、无参数更新的TabDepth，从图像与少量深度测量逐像素预测深度。<br>
◆仅用像素位置、颜色和自监督图像特征（均未见过深度），在NYUv2 500测量下取得0.117 m RMSE，接近零样本OMNI-DC的0.111 m并优于经典回归的0.168 m。<br>
◆可融合现成单目深度网络输出，在NYUv2、VOID及四个未见数据集的20种合成模式设置上超过OMNI-DC。<br>
◆无需任务特定改动即可处理深度超分辨和缺失区域。<br>
◆揭示精度取决于测量对场景的覆盖与一致性，并解释OMNI-DC在真实LiDAR和SfM输入上仍更准。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31516">InitFree-SfM: When Initialization-Free Bundle Adjustment meets Learned Structure-from-Motion</a><p>本文针对无初始化BA从随机初始化联合恢复位姿与结构时优化目标与重建精度不匹配的问题，指出现有InitFree BA在现代SfM基准上难以获得准确重建，并表明引入学习度量深度可显著提升实用性。<br>
◆提出完整无初始化SfM流程InitFree-SfM，融合学习对应、度量深度、深度一致轨迹构建与联合度量优化。<br>
◆提出深度增强OSE目标dOSE，在OSE方向约束之外增加地标沿视线方向的定位约束。<br>
实验表明该方法大幅优于现有InitFree BA，并在包括低重叠图像集的挑战场景中达到与成熟SfM流程相当的精度。<br>
分析进一步挑战以往对代理目标的过度强调，揭示几何约束对准确重建起核心作用，OSE优化带来额外提升。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26493">SGAR: Feed-Forward 3D Reconstruction via Sparse Geometry-Guided Attention</a><p>论文针对前馈三维重建中密集全局注意力随视图数平方增长的问题，提出从运动恢复结构视角看多数密集计算并不必要，因为三维结构源于二维几何匹配区域。<br>
◆提出SGAR，用几何相似性引导的稀疏注意力替代密集全局注意力，使每个patch token仅关注其他视图中少量相关token。<br>
◆设计轻量级可学习key选择模块，预测跨视图token的三维邻近关系，从而为稀疏注意力选取几何相关token。<br>
◆该方法具有通用性，可通过微调应用于不同前馈重建模型。<br>
实验表明SGAR在稠密和稀疏方法中速度最快、稀疏方法中最准确，在1000视图下比密集注意力快至多12倍并保持稳定位姿精度，同等时间预算下重建更完整几何。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26083">Reference-Twist-Based Velocity-Domain Spatiotemporal Calibration for mmWave Radar, Event Camera, and IMU</a><p>论文针对毫米波雷达、事件相机与IMU跨模态标定中目标、特征、点云或位姿关联难以建立的问题，提出参考twist条件下的速度域时空标定框架。该方法利用刚性套件共享运动，将雷达多普勒、事件法向流和惯性测量回归到同一可信参考体twist，联合估计相对旋转、杆臂、时间偏移及传感器偏置与尺度，无需人工靶标、运动恢复结构或跨模态点云配准。<br>
◆ 将参考体twist作为条件输入而非待标定传感器，建立参考条件化的速度域跨模态标定模型。<br>
◆ 对比联合估计与参考条件估计，推导条件可辨识性、CRLB级协方差和偏差界，并明确条件信息有效的工况。<br>
◆ 利用室内和森林轴分离运动数据系统评估初始化、时间对齐、运动退化、参考输入敏感性和残差一致性。<br>
由于参考不增加物理可观性，估计仍受参考精度、同步、运动激励和投影多样性约束。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23051">Refin3R: Geometry-Guided Refinement for Feed-Forward 3D Reconstruction</a><p>Refin3R针对前馈三维重建点图跨视角不一致且精度不足的问题，提出用SfM点精化点图并将SfM几何传播到图像网格。其双分支架构让2D分支借助几何感知骨干特征扩展SfM覆盖，3D分支对所有视图SfM点推理以捕获多视图结构，两分支双向交换信息并联合精化每个视图，输出密集准确点图。<br>
◆ 以SfM点引导前馈点图精化，并将SfM几何传播到图像网格，而非仅作辅助输入。<br>
◆ 设计2D-3D双分支架构，分别扩展SfM覆盖范围并推理多视图SfM结构。<br>
◆ 通过两分支双向信息交换实现逐视图联合精化，生成密集且准确的点图。<br>
实验表明，Refin3R在ScanNet++、ETH3D、Tanks&amp;Temples及域外人体和手术场景中精度持续领先，且快于最强几何引导基线。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20502">Pointillist Maize: 3D Reconstruction of Field-Grown Maize Using RGB UAV Imagery</a><p>本文评估消费级无人机RGB视频结合SfM与MVS能否重建田间玉米并恢复可识别器官，系统考察飞行轨迹与帧采样对重建质量的影响。<br>
◆验证了该流程可恢复叶片、茎、雄穗分枝、果穗、花丝和气生根等田间玉米器官级结构。<br>
◆通过等帧对比量化了单轨道与ribbon skirt轨迹在点云集中度、可见空洞和孤立散点之间的取舍。<br>
◆揭示增加蛇形航线和提高帧采样率能降低密植苗行渲染空洞，但也会因植株运动增加点云弥散。<br>
◆展示curlicue轨迹可在另一田块区分单株且无明显重复结构，同时指出土壤表面仍存在较大空洞。<br>
◆明确当前重建在定量表型前仍需独立几何验证，并给出采集策略、重建完整性与点弥散之间的权衡。</p></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2611.19901">Remember, Replay, Adapt: Learning from Past Experience in Online Vision-and-Language Navigation</a><p>论文针对在线VLN中已有反馈未被充分利用的问题，受人类情景记忆启发提出R2A在线适应框架，持续复用成功与失败导航经验进行策略学习。<br>
◆ 提出成功-失败记忆SFM，保留带反馈的成功和失败导航片段，并依据新指令检索任务相关经验，使历史反馈指导后续导航。<br>
◆ 提出先验锚定适应PAA，以冻结预训练策略为锚，相对其强化成功轨迹、抑制失败轨迹，并正则化行为漂移。<br>
二者结合实现了无需源域数据和专家监督的持续反馈复用与稳定策略适应。<br>
在REVERIE、R2R、R2R-CE及五个导航骨干上实验验证一致提升，REVERIE验证未见集上DUET的SR从46.98%升至69.84%，SPL从33.73%升至50.98%。</p></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18850">Interpreting JWST UV luminosity functions and angular correlation functions via a &quot;universal language&quot; for high-redshift galaxies</a><p>论文提出连接暗晕质量、恒星质量、恒星形成率和UV星等的“通用语言”，以跨模型与数据一致定义的条件分布链，并用五个流体模拟构建宽先验，联合z&gt;6 JWST的UV光度函数与角相关函数推断星系种群参数。<br>
◆ 建立可跨模型与观测同口径比较的柔性星系种群框架，缓解不同物理过程却给出相似压缩统计量而难以判别的问题。<br>
◆ 联合UV LF与质量完备的ACF进行贝叶斯推断，发现大SHMR弥散被ACF显著压低。<br>
◆ 在模拟先验下得到SFMS恒星形成时标约一个暗晕动力学时标，且SFMS弥散随恒星质量降低而增大，并量化其为固定暗晕质量下UV星等随机性的主源（MUV=-20处约61%，SHMR约36%）。<br>
◆ 贝叶斯模型选择未发现SHMR随红移演化或SFMS斜率偏离1的证据，且z~20预测UV LF比候选体估计低数个量级，指出z≥14 UV LF估计需达成共识。<br>
整体上，该工作提供了统一、可检验的高红移星系统计建模与解释框架。</p></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18256">Deep Bundle Adjustment</a> · <a href="https://cphjsn.github.io/deep-ba/">代码</a><p>DeepBA提出一种图神经网络，将捆绑调整摊销为可学习的图网络，从任意数量视图的2D匹配中恢复相机位姿、内参和场景结构。它不逐场景求解非线性最小二乘，而是基于几何残差迭代精化估计，并能从冷启动收敛。模型采用尺度不变监督（真值旋转、平移方向、内参及重投影自洽），可混合任意度量单位数据集，且与匹配器解耦。<br>
◆ 将BA摊销为学习式GNN，用几何残差迭代精化位姿、内参和结构，无需逐场景非线性优化与细致初始化。<br>
◆ 采用尺度不变监督和重投影自洽，支持任意度量单位数据集混合训练，并实现与匹配器解耦。<br>
◆ 仅2.04M参数即优于已有学习式SfM，在多数位姿指标和重建上领先，中等精度下与经典SfM相当、随视图数增加耗时反超，并接近VGGT等大模型但模块化更强。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11809">Budget-aware Correspondence-driven View Selection for Real-time 3D Perception of Mobile Robots</a><p>本文提出预算感知、对应关系驱动的视图采样算法BCVS，用于移动机器人实时3D感知中的在线图像序列过滤。<br>
◆ 不依赖完整SfM流程或相机位姿估计，仅用纯对应关系评分选择视图，在保持几何稳定性所需重叠的同时优先选择新颖视图。<br>
◆ 根据用户给定预算迭代选取最独特帧并抑制近重复帧，生成紧凑子集以保持连通性并最小化重建损失。<br>
◆ 算法CPU上可达22+ FPS，支持在线过滤，并在紧预算下优于CPU友好基线，预算增大时仍具竞争力。<br>
基准实验验证了BCVS在紧预算下的性能优势与可扩展性。<br>
大型航空和海洋机器人实地试验表明，其可减少最高16%冗余，同时保持稳健SfM配准和高质量3D重建。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11770">Towards Rotation-Only Imaging Geometry: Multi-View Pose Estimation</a><p>本文提出以旋转为核心的多视图位姿估计框架，将全局旋转估计与全局平移恢复统一到仅旋转成像几何中。<br>
◆提出GRAM，直接利用初始相对旋转和内点匹配，通过最小化边级旋转仅代数残差估计全局旋转。<br>
◆用单阶段替代传统两视图相对位姿优化加旋转平均流程，减少分步误差累积。<br>
◆将仅旋转成像几何扩展至多视图，提出MORE，以多视图旋转仅重投影误差非线性精化全局旋转。<br>
◆提出ART，从LiGT约束推导局部尺度三视图平移，并用加权最小二乘恢复全局平移。<br>
合成与真实实验验证了方法在精度、鲁棒性和效率上的优势。</p></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2611.10637">VAComp: View-Aware Full Projector Compensation</a> · <a href="https://realkaizhou.github.io/VAComp/">代码</a><p>VAComp是首个面向移动观看者、裸眼场景的视角感知全投影仪补偿框架，可在观看者移动时实现虚拟物体替代真实物体或视角一致的外观与材质修改。<br>
◆ 针对SfM全局尺度未知问题，引入度量标定作为参考恢复全局尺度。<br>
◆ 针对与投影仪反向相机的标定难题，设计分别面向RGB相机和深度相机的双棋盘标定方案。<br>
◆ 提出两种非迭代混合方法VAComp-SD和VAComp-SI，将基于2D高斯、视角条件化的几何校正与学习式光度补偿结合。<br>
◆ 两种方法均通过单次前向推理预测补偿图像，无需逐帧迭代优化，其中VAComp-SD支持实时更新，VAComp-SI达到交互级速率。<br>
真实实验验证两种方法具有有竞争力的补偿质量与运行效率。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.10241">OfficeTwin: Realizing 3D Reconstruction of Redundant Scenes through Partial Viewpoint Perception</a><p>OfficeTwin面向机器人原生采集的冗余办公场景，解决部分视角、弱纹理和重复结构下难以获得仿真可用3D模型的问题。它提出将不完整单目观测转化为仿真就绪数字孪生的机器人原生重建框架，并强调对象身份、物理属性与水密体积等下游需求。<br>
◆ 先施加度量与结构约束，使重建结果具备真实尺度和结构一致性。<br>
◆ 利用办公室重复隔间的结构冗余，将多次部分观测配准到共享规范帧，以互补信息恢复单视角遮挡几何，避免生成式幻觉。<br>
◆ 在真实办公室扫描中把每个隔间重建为独立、水密、度量的实体，性能优于前馈重建和生成式基线。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07498">Degree-Equalized View-Graph Selection under Tight Pair Budgets</a><p>本文针对SfM中全量图像对匹配呈二次增长、需在紧预算下筛选视图图的问题，指出一次性选择器常忽略各图像已获配度数，导致边集中在少数图像并影响重建。作者提出无需训练的贪心规则Degree-Equalized Allocation（DEAL），在选择过程中对端点已被充分覆盖的图像对进行指数式降权，以实现度数均衡的视图图选择。<br>
◆ 将“已分配度数”纳入预算化视图图选择，缓解覆盖选择器的度数集中问题。<br>
◆ 设计无训练的指数降权贪心分配规则，可直接增强同一先验下的一次性选择器。<br>
◆ 在九个1DSfM数据集B=2N上将同先验选择器从0.776提升到0.929，并在标准基准取得无训练选择器最高均值0.875。<br>
实验表明DEAL在共享后端下接近SfM监督边先验的平均注册图像比例（0.929对0.930），且无需训练。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06020">METRIC-GS: Selective Metric-Scale Estimation for 3D Gaussian Splatting</a><p>论文提出METRIC-GS，一种面向真实室内照片的3DGS选择性度量尺度估计器，从重建自身语义内容读取尺度，并在证据不足时显式拒绝。现有分位数启发式与度量深度对齐在真实采集上分别误差约27%和35-71%，难以可靠部署。<br>
◆ 选择性尺度估计与弃权机制：用inlier-mass检验将薄证据转为弃权，并作为路由到重型度量模型的条件。<br>
◆ 可见性感知投票与实例尺寸先验：冻结2D教师为高斯标注，融合门、桌、地板到天花板等类别尺寸先验。<br>
◆ 鲁棒最大似然融合：在实例级先验上稳健估计尺度，提升可作用场景数且不降部署精度。<br>
在ScanNet++ 47场景上，单估计器把平均误差从21.1%降至16.6%（实际作用28场景为9.3%，约11秒/场景），仅将弃权样本路由到MASt3R即可匹配全量运行且调用少60%；在自有手机和无人机采集上作用场景均提升、无退化，并指出前馈度量模型的公开分数并非部署估计。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05361">Visibility-Aware Reference Generation for Benchmarking Visual 3D Reconstruction in Vegetation-Rich Environments</a><p>本文面向植被丰富户外环境中视觉三维重建与深度估计缺乏几何真值、完整扫描成本高的问题，提出一套可复用的LiDAR参考生成流程，用于评估前馈视觉几何模型的零样本性能并与传统SfM方法对比。该流程复用现有多传感器定位数据集的相机图像、LiDAR扫描和参考位姿，生成逐视图深度图与可见参考点云。<br>
◆提出LargeDepth-Gap Visibility Score（LDGVS），用于累积LiDAR点云的逐点可见性过滤及Hidden Point Removal的自动尺度选择。<br>
◆构建结合HPR与LDGVS的可见参考点云生成方法，在TartanAirV2和TartanGround上相较Poisson表面重建，在相近绝对相对误差下保留约三倍点密度。<br>
◆将流程应用于BotanicGarden并系统比较深度估计与三维重建方法，揭示前馈方法稠密高效但重建可能出现重复结构，SfM几何更一致但稀疏且在植被场景更易失败。<br>
作者将发布基准工具包与数据集，为植被场景三维重建评测提供可复现参考。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05084">Sparse Anchors for Visual Multi-Session Registration in Changing Environments</a><p>本文面向环境显著变化下的视觉多会话配准，解决仅部分轨迹可获得可靠跨会话对应时，查询会话难以完整配准到参考地图的问题。方法以稀疏可靠绝对位姿约束为核心，并结合会话内相对位姿信息实现完整轨迹配准。<br>
◆提出稀疏绝对锚点与会话内相对位姿约束融合的配准框架，在跨会话可匹配内容有限时仍能恢复完整轨迹。<br>
◆利用序列一致性筛选视觉位置识别、局部特征匹配和几何验证产生的绝对对齐假设，剔除与共同查询—参考对齐不一致的假设并保留可靠锚点。<br>
◆将绝对锚点通过高斯特征场进行featuremetric细化，并与会话内相对位姿约束共同纳入鲁棒位姿图优化。<br>
在HILTI26建筑工地15组跨会话实验中，该方法取得1米内94.4%、5米内100.0%的召回率，显著优于独立图像定位和独立重建SfM几何直接配准，证明稀疏可靠锚点可实现准确且完整的轨迹配准。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03098">Ray-SCR: Generalizing Scene Coordinate Regression Across Camera Models</a> · <a href="https://jaeminch0.github.io/ray-scr-generalizing-scene-coordinate-regression-across-camera-models/">代码</a><p>针对现有场景坐标回归（SCR）模型在全景、鱼眼或强矫正等不同相机模型间泛化差的问题，论文提出轻量扩展Ray-SCR。该方法将局部视觉特征条件化到标定视线，并用浅层局部Transformer精炼邻域视线条件特征。<br>
◆ 在视线空间中直接构建监督，并以稀疏SfM点作为度量锚点，跨视角和跨相机模型连接观测。<br>
◆ 用全景建图序列构建单一场景表示，使模型能定位针孔、鱼眼和全景等差异显著相机拍摄的查询图像。<br>
◆ 在多种SCR架构及多相机数据集上显著提升跨相机泛化能力，取得 challenging 跨相机设置下的 state-of-the-art 定位性能。<br>
实验表明，Ray-SCR的核心贡献在于以视线条件化和射线空间监督统一跨相机表示，从而有效缓解视场、畸变和重采样导致的像素位置差异问题。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02937">RESONATE: a Real Social Navigation Testbed for Autonomous Service Robots</a><p>RESONATE提出了一个面向自主服务机器人真实社交导航的可复现测试床与基准。<br>
◆基于统一机器人平台、共享ROS 2软件栈、精确轨迹真值和结构化社交交互场景，构建了真实世界可复现基准。<br>
◆设计8类场景、每类5次重复和8种控制器配置，完成320次物理实验，并提供可复用基线与数据。<br>
◆融合定量导航与社交指标及参与者主观评估，联合衡量效率、安全、舒适和感知社交行为。<br>
◆实验揭示不同方法的场景依赖权衡，并识别DWA加高斯社会代价图较可靠、SFM-MPPI在鲁棒性、导航效率和社交接受度间平衡最佳。<br>
◆提供一致的评估协议、基线、数据和测试床，推动社交感知导航研究发展。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02857">Solv3R: 3D Looped Transformer as a Multi-view Solver</a> · <a href="https://ubc-vision.github.io/solv3r/">代码</a><p>论文提出Solv3R，一种循环Transformer，可学习从当前估计状态继续求解多视图几何，从而支持重建的扩展与细化。<br>
◆ 其更新算子与迭代次数无关，能联合更新已精炼视图和新引入视图，而不必区分各视图的“已求解”程度。<br>
◆ 通过训练该算子在持续迭代中保持准确重建并纠正不准确状态，模型可细化固定图像集合并融合新观测。<br>
◆ 已求解视图的表示可缓存并跨迭代复用为几何上下文，实现紧凑高效的键值缓存。<br>
◆ 单一学习求解器无需任务特定训练或模块，即可统一支持离线重建、增量重建、重定位和流式重建。<br>
作者还分析了求解器动态并与最先进方法比较，验证了上述多任务统一能力与效率优势。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.02203">Depth Anyviewpoint? Evaluating Monocular Depth Over Viewpoint Sequences</a><p>本文针对单目深度模型仅预测仿射不变深度、在视角变化下空间一致性与度量可解释性不足的问题，提出面向移动相机视频序列的系统评估方法。<br>
◆构建基于移动相机视频序列的单目深度评估协议，用于检验模型在视角变化下的预测一致性。<br>
◆利用structure from motion将模型输出锚定到场景度量深度，从而在真实视频上评估其度量对齐能力。<br>
◆在多样真实世界视频上开展实验，揭示现有单目深度基础模型在长时间跨度上保持时间与三维一致性的开放挑战。<br>
◆进一步指出将SfM直接作为单目深度度量接地工具所面临的困难。<br>
总体而言，论文建立了可操作的视角序列评测流程，并暴露了可广泛应用的单目深度基础模型在一致性与度量接地方面的关键缺口。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41905">Scaffold3D: SfM-Conditioned Pointmap Prediction for Multi-View 3D Reconstruction</a> · <a href="https://ethz-vlg.github.io/scaffold3d">代码</a><details><summary>摘要</summary>论文提出Scaffold3D，一个以SfM为条件的多视图三维重建框架，将全局一致的SfM脚手架传播到稠密几何预测中。<br>
◆ 将图像patch对齐的SfM点token注入成对前馈pointmap预测器，在保留图像token推理能力的同时用显式SfM结构条件化稠密预测。<br>
◆ 针对成对pointmap在局部坐标系中预测的特点，采用全局对齐与SfM锚定项进行融合，提升多视图几何一致性。<br>
◆ 把SfM脚手架条件化确立为连接学习式pointmap预测与经典几何优化的实用接口。<br>
在ScanNet++、ETH3D、Tanks&amp;Temples及域外MV-dVRK上整体优于前馈重建、点token传播、深度补全和近期几何条件模型，低重叠与无重叠区域提升尤其明显。<br>
结果表明该方法在标准基准和跨域场景中均具竞争力，并为多视图三维重建提供了有效的SfM条件化范式。</details></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41904">DesignOrbit: Exploring the Unseen Sides of a Design in Context from a Single Image</a><details><summary>摘要</summary>该论文针对建筑可视化中现有视频模型不足的问题，提出从单图及文本提示生成建筑在预期环境中360°轨道预可视化的DesignOrbit。<br>
◆ 系统提炼ArchVis输出需求，并据此设计新的训练流程。<br>
◆ 提出适合建筑师迭代设计流程的输入方式与上下文轨道视频生成模型。<br>
◆ 实现几何一致的未见侧面揭示，SfM评估中完整360°轨道成功率超最强基线3倍以上。<br>
◆ 真实建筑师用户研究中，DesignOrbit在超过90%的比较中被偏好。<br>
总体贡献在于将生成视频能力对齐实际ArchVis工作流，提升建筑方案快速原型与预可视化的可用性。</details></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41374">Beyond Pairwise Similarity: Efficient Token Compression via Spatiotemporal Basis Construction in Video Large Language Models</a><details><summary>摘要</summary>论文指出仅靠token相似性不足以识别视频冗余，低相似token仍可能由其他token联合重构。为此提出免训练的MTRC压缩框架，通过构建紧凑时空基集合尽量保留视频信息。<br>
◆ 设计时间选择模块TSM，用前帧保留token重构当前帧，并将难以重构的token加入候选池。<br>
◆ 引入空间过滤模块SFM，用少量同帧token联合重构候选token，移除可共同表示的冗余内容。<br>
◆ 通过TSM与SFM协同实现更高效压缩，且无需训练即可适配VLLM。<br>
在四个基准和两个VLLM骨干上验证有效性与泛化性，LLaVA-OneVision上仅保留15%视觉token仍达未压缩模型100.2%平均准确率，并带来5.7倍LLM预填充加速。</details></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.39362">PerturbGS: Fast and Scalable Gaussian Splatting via Camera Perturbations</a><details><summary>摘要</summary>PerturbGS提出一种不依赖视角数量的快速可扩展3DGS重建框架，面向无位姿输入的稠密与稀疏视角。<br>
◆ 核心创新是将相机扰动作为暴露几何歧义的统一机制，在3DGS训练前和训练中均可使用。<br>
◆ 提出基于相机扰动的初始化CPI，通过扰动识别深度不一致点云并与重复点云一并剔除，获得紧凑初始化。<br>
◆ 提出基于相机扰动的自适应密度控制CPA，在输入与扰动视角下剪除低渲染贡献高斯，并按组致密化以抑制冗余增长。<br>
该框架在稠密视角下避免GPU显存耗尽，在稀疏视角下减少SfM配准失败及位姿和深度误差带来的伪影，生成更清晰的新视角。</details></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.39121">Keystone: Proper Refinement Matters More Than Accurate SfM Initialization</a> · <a href="https://keystone-refine.github.io/">代码</a><details><summary>摘要</summary>论文提出Keystone，一个简单而通用的相机位姿精化框架，从任意方法（如VGGT等前馈重建网络）获得初始位姿，再利用局部特征匹配进行多轮三角化和Bundle Adjustment迭代优化。对于超出单次前馈处理范围的大场景，它将场景分成两组交叠块交替预测，并通过共享图像上的相似变换平均对齐到统一坐标系后整体精化。论文的核心发现是前馈位姿虽有噪声但已足够作为初始化，恰当的精化比追求高精度SfM初始化更重要。<br>
◆ 以多轮三角化和Bundle Adjustment统一精化前馈、经典及混合初始化，显著缩小不同初始化间的精度差距。<br>
◆ 设计交叠分块预测与相似变换平均对齐策略，使大场景和长视频能在统一框架中整体优化。<br>
◆ 证明含噪前馈位姿足以支撑高精度重建，并在镜头畸变、长视频等挑战场景中优于经典SfM和更复杂的混合流水线，为后续研究提供强基线。</details></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36291">LiteCalib: Fast, Model-Agnostic Single-View Camera Calibration</a> · <a href="https://kocurvik.github.io/litecalib">代码</a><details><summary>摘要</summary>本文提出LiteCalib，一种快速且模型无关的单视图相机标定方法，核心是仅预测稀疏中间表示即可完成标定。<br>
◆ 发现稀疏中间表示足以拟合相机模型参数，替代已有方法依赖的稠密逐像素场，从而显著提升速度并保持精度。<br>
◆ 构建CommonsPano数据集，包含9891张宽松许可的公开全景图，并结合现有数据扩大训练规模。<br>
◆ 在直接标定精度以及相对位姿估计、SfM和三维重建等下游任务上系统评估，验证方法较此前最优方法更快且更准确。<br>
◆ 公开代码与数据集，便于复现和后续研究。</details></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.30769">Observability limits of nonrigidity screening in structure from motion</a><details><summary>摘要</summary>论文针对稀疏SfM默认静态场景、但变形仍可能产生看似合理重建的问题，指出现有重投影误差汇总忽略了误差在点与视角间的排列信息。<br>
◆提出基于投影重投影残差的非刚性筛查诊断，先剔除可由小点/相机调整及随时间变化的简单空间趋势解释的成分，再衡量残差与固定时空模式的对齐。<br>
◆该诊断仅使用一次估计的SfM重建，定位为筛查证据而非物理变形估计。<br>
在四组合成管状数据中，它检出全部8个预设运动采集，而误差幅度汇总仅检出5或6个；每族阈值取其他三族最高静态分数，因此最高静态样本也会阳性。<br>
在20个外观与流程变化的重建变体中，同阈值下保持19个阳性、1个数值弃权。<br>
结果表明误差排列能揭示幅度汇总遗漏的不一致，可用估计相机、3D点和图像观测标记需进一步检查的合理重建。</details></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34932">MERLoc: Robust Robot Localization in Dynamic Environments with Pose-Based Retrieval over 3D Gaussian Splatting References</a><details><summary>摘要</summary>MERLoc将单次度量3D高斯泼溅扫描转化为稠密的功能参考记忆，用于动态环境中的鲁棒机器人定位。<br>
◆在机器人可达空间按目标密度采样并离线渲染参考视角，预编码后使推理阶段无需参考编码器。<br>
◆采用基于位姿的检索，按空间邻近和观察方向选择参考，而非外观匹配，从而在存在先验时规避视觉歧义。<br>
◆渲染的参考记忆优于由Structure-from-Motion定位的真实图像缓存，减少对真实图像采集的依赖。<br>
◆在仿真和真实动态场景、一个经典与四个学习定位后端上，位姿检索多数匹配或优于外观检索，真实数据中九个后端/划分组合将位置RMSE降低15-60%。<br>
◆系统可在Jetson Orin NX上以5 Hz板载运行，并支持导航策略在有人员走动和物体挪动的走廊中成功通行。</details></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34046">End-to-End Image-Goal Navigation for Agile Quadrotors via Recurrent State Distillation</a><details><summary>摘要</summary>本文提出首个面向未知三维环境的端到端图像目标导航策略，直接输出四旋翼推力与角速率，无需SLAM、VO、SfM等状态估计或独立速度控制器。<br>
◆创新点一：将单目图像目标导航从平面动作空间推进到敏捷四旋翼低级控制，实现图像到推力/角速率的直接映射。<br>
◆创新点二：设计四阶段训练流水线，融合几何与运动监督、特权教师蒸馏和端到端强化学习微调，训练递归视觉策略。<br>
◆创新点三：在未见环境中验证零样本真机部署，兼顾大规模仿真评测与真实室内飞行。<br>
在1000次未见环境飞行中达到82.3%成功率、成功飞行平均终端位置误差0.10米，真机未见室内25次试验零样本成功率84%。</details></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33824">Revisiting Monocular In-Hand Object Scanning: Dataset, Pose Estimation, and Surface Reconstruction</a><details><summary>摘要</summary>本文针对单目手机视频的手持物体扫描（IHOS），提出数据集、位姿估计与表面重建一体化框架，以推动非专家用户的3D数字化。作者构建ToysRUs高质量数据集，包含4K超高清单目视频拍摄的多样小雕像，为IHOS提供真实基准。研究揭示IHOS中SfM面临连续帧基线小、大视角长程帧特征匹配稀疏及动态手部遮挡等关键挑战。<br>
◆提出按足够角度间隔采样子序列分别做SfM，并迭代拼接子轨迹为统一全局轨迹的位姿估计方案。<br>
◆提出遮挡感知2D Gaussian Splatting，通过不透明度渲染并在手部区域省略不透明度损失实现高保真表面重建。<br>
定量与定性实验表明，该框架在几何精度和光度保真度上显著优于神经隐式表示和3D基础模型等现有方法。</details></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32231">ST-SfM: Spatio-Temporal Structure-from-Motion for Initialising 4D Gaussian Splatting</a><details><summary>摘要</summary>本文提出ST-SfM，一种面向同步标定多相机视频的稀疏时空SfM方法，为4D高斯泼溅提供包含运动信息的初始化。<br>
◆ 将场景分为静态与动态两分支，分别估计静态三维结构和动态四维点。<br>
◆ 静态分支在每相机时序中值图像上检测结构，经时序稳定性门控后沿极线匹配。<br>
◆ 动态分支以视频体中的时空兴趣点为候选，用HOG3D描述，并仅在极线与时间均一致的候选间匹配。<br>
◆ 采用拒绝不一致合并的并查集跟踪，并用RANSAC跨所有视角对三角化，得到静态3D点和含亚帧时间的动态4D点。<br>
用ST-SfM所得稀疏4D点云初始化4D高斯泼溅。<br>
在N3DV场景上，相较随机初始化，方法在PSNR、SSIM和LPIPS上均取得提升。</details></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.38013">Depth Completion as In-Context Tabular Regression</a><details><summary>摘要</summary>本文把深度补全重新表述为上下文表格回归，提出无需补全专用训练、无参数更新的TabDepth，从图像与少量深度测量逐像素预测深度。<br>
◆仅用像素位置、颜色和自监督图像特征（均未见过深度），在NYUv2 500测量下取得0.117 m RMSE，接近零样本OMNI-DC的0.111 m并优于经典回归的0.168 m。<br>
◆可融合现成单目深度网络输出，在NYUv2、VOID及四个未见数据集的20种合成模式设置上超过OMNI-DC。<br>
◆无需任务特定改动即可处理深度超分辨和缺失区域。<br>
◆揭示精度取决于测量对场景的覆盖与一致性，并解释OMNI-DC在真实LiDAR和SfM输入上仍更准。</details></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31516">InitFree-SfM: When Initialization-Free Bundle Adjustment meets Learned Structure-from-Motion</a><details><summary>摘要</summary>本文针对无初始化BA从随机初始化联合恢复位姿与结构时优化目标与重建精度不匹配的问题，指出现有InitFree BA在现代SfM基准上难以获得准确重建，并表明引入学习度量深度可显著提升实用性。<br>
◆提出完整无初始化SfM流程InitFree-SfM，融合学习对应、度量深度、深度一致轨迹构建与联合度量优化。<br>
◆提出深度增强OSE目标dOSE，在OSE方向约束之外增加地标沿视线方向的定位约束。<br>
实验表明该方法大幅优于现有InitFree BA，并在包括低重叠图像集的挑战场景中达到与成熟SfM流程相当的精度。<br>
分析进一步挑战以往对代理目标的过度强调，揭示几何约束对准确重建起核心作用，OSE优化带来额外提升。</details></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26493">SGAR: Feed-Forward 3D Reconstruction via Sparse Geometry-Guided Attention</a><details><summary>摘要</summary>论文针对前馈三维重建中密集全局注意力随视图数平方增长的问题，提出从运动恢复结构视角看多数密集计算并不必要，因为三维结构源于二维几何匹配区域。<br>
◆提出SGAR，用几何相似性引导的稀疏注意力替代密集全局注意力，使每个patch token仅关注其他视图中少量相关token。<br>
◆设计轻量级可学习key选择模块，预测跨视图token的三维邻近关系，从而为稀疏注意力选取几何相关token。<br>
◆该方法具有通用性，可通过微调应用于不同前馈重建模型。<br>
实验表明SGAR在稠密和稀疏方法中速度最快、稀疏方法中最准确，在1000视图下比密集注意力快至多12倍并保持稳定位姿精度，同等时间预算下重建更完整几何。</details></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26083">Reference-Twist-Based Velocity-Domain Spatiotemporal Calibration for mmWave Radar, Event Camera, and IMU</a><details><summary>摘要</summary>论文针对毫米波雷达、事件相机与IMU跨模态标定中目标、特征、点云或位姿关联难以建立的问题，提出参考twist条件下的速度域时空标定框架。该方法利用刚性套件共享运动，将雷达多普勒、事件法向流和惯性测量回归到同一可信参考体twist，联合估计相对旋转、杆臂、时间偏移及传感器偏置与尺度，无需人工靶标、运动恢复结构或跨模态点云配准。<br>
◆ 将参考体twist作为条件输入而非待标定传感器，建立参考条件化的速度域跨模态标定模型。<br>
◆ 对比联合估计与参考条件估计，推导条件可辨识性、CRLB级协方差和偏差界，并明确条件信息有效的工况。<br>
◆ 利用室内和森林轴分离运动数据系统评估初始化、时间对齐、运动退化、参考输入敏感性和残差一致性。<br>
由于参考不增加物理可观性，估计仍受参考精度、同步、运动激励和投影多样性约束。</details></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23051">Refin3R: Geometry-Guided Refinement for Feed-Forward 3D Reconstruction</a><details><summary>摘要</summary>Refin3R针对前馈三维重建点图跨视角不一致且精度不足的问题，提出用SfM点精化点图并将SfM几何传播到图像网格。其双分支架构让2D分支借助几何感知骨干特征扩展SfM覆盖，3D分支对所有视图SfM点推理以捕获多视图结构，两分支双向交换信息并联合精化每个视图，输出密集准确点图。<br>
◆ 以SfM点引导前馈点图精化，并将SfM几何传播到图像网格，而非仅作辅助输入。<br>
◆ 设计2D-3D双分支架构，分别扩展SfM覆盖范围并推理多视图SfM结构。<br>
◆ 通过两分支双向信息交换实现逐视图联合精化，生成密集且准确的点图。<br>
实验表明，Refin3R在ScanNet++、ETH3D、Tanks&amp;Temples及域外人体和手术场景中精度持续领先，且快于最强几何引导基线。</details></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20502">Pointillist Maize: 3D Reconstruction of Field-Grown Maize Using RGB UAV Imagery</a><details><summary>摘要</summary>本文评估消费级无人机RGB视频结合SfM与MVS能否重建田间玉米并恢复可识别器官，系统考察飞行轨迹与帧采样对重建质量的影响。<br>
◆验证了该流程可恢复叶片、茎、雄穗分枝、果穗、花丝和气生根等田间玉米器官级结构。<br>
◆通过等帧对比量化了单轨道与ribbon skirt轨迹在点云集中度、可见空洞和孤立散点之间的取舍。<br>
◆揭示增加蛇形航线和提高帧采样率能降低密植苗行渲染空洞，但也会因植株运动增加点云弥散。<br>
◆展示curlicue轨迹可在另一田块区分单株且无明显重复结构，同时指出土壤表面仍存在较大空洞。<br>
◆明确当前重建在定量表型前仍需独立几何验证，并给出采集策略、重建完整性与点弥散之间的权衡。</details></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2611.19901">Remember, Replay, Adapt: Learning from Past Experience in Online Vision-and-Language Navigation</a><details><summary>摘要</summary>论文针对在线VLN中已有反馈未被充分利用的问题，受人类情景记忆启发提出R2A在线适应框架，持续复用成功与失败导航经验进行策略学习。<br>
◆ 提出成功-失败记忆SFM，保留带反馈的成功和失败导航片段，并依据新指令检索任务相关经验，使历史反馈指导后续导航。<br>
◆ 提出先验锚定适应PAA，以冻结预训练策略为锚，相对其强化成功轨迹、抑制失败轨迹，并正则化行为漂移。<br>
二者结合实现了无需源域数据和专家监督的持续反馈复用与稳定策略适应。<br>
在REVERIE、R2R、R2R-CE及五个导航骨干上实验验证一致提升，REVERIE验证未见集上DUET的SR从46.98%升至69.84%，SPL从33.73%升至50.98%。</details></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18850">Interpreting JWST UV luminosity functions and angular correlation functions via a &quot;universal language&quot; for high-redshift galaxies</a><details><summary>摘要</summary>论文提出连接暗晕质量、恒星质量、恒星形成率和UV星等的“通用语言”，以跨模型与数据一致定义的条件分布链，并用五个流体模拟构建宽先验，联合z&gt;6 JWST的UV光度函数与角相关函数推断星系种群参数。<br>
◆ 建立可跨模型与观测同口径比较的柔性星系种群框架，缓解不同物理过程却给出相似压缩统计量而难以判别的问题。<br>
◆ 联合UV LF与质量完备的ACF进行贝叶斯推断，发现大SHMR弥散被ACF显著压低。<br>
◆ 在模拟先验下得到SFMS恒星形成时标约一个暗晕动力学时标，且SFMS弥散随恒星质量降低而增大，并量化其为固定暗晕质量下UV星等随机性的主源（MUV=-20处约61%，SHMR约36%）。<br>
◆ 贝叶斯模型选择未发现SHMR随红移演化或SFMS斜率偏离1的证据，且z~20预测UV LF比候选体估计低数个量级，指出z≥14 UV LF估计需达成共识。<br>
整体上，该工作提供了统一、可检验的高红移星系统计建模与解释框架。</details></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18256">Deep Bundle Adjustment</a> · <a href="https://cphjsn.github.io/deep-ba/">代码</a><details><summary>摘要</summary>DeepBA提出一种图神经网络，将捆绑调整摊销为可学习的图网络，从任意数量视图的2D匹配中恢复相机位姿、内参和场景结构。它不逐场景求解非线性最小二乘，而是基于几何残差迭代精化估计，并能从冷启动收敛。模型采用尺度不变监督（真值旋转、平移方向、内参及重投影自洽），可混合任意度量单位数据集，且与匹配器解耦。<br>
◆ 将BA摊销为学习式GNN，用几何残差迭代精化位姿、内参和结构，无需逐场景非线性优化与细致初始化。<br>
◆ 采用尺度不变监督和重投影自洽，支持任意度量单位数据集混合训练，并实现与匹配器解耦。<br>
◆ 仅2.04M参数即优于已有学习式SfM，在多数位姿指标和重建上领先，中等精度下与经典SfM相当、随视图数增加耗时反超，并接近VGGT等大模型但模块化更强。</details></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11809">Budget-aware Correspondence-driven View Selection for Real-time 3D Perception of Mobile Robots</a><details><summary>摘要</summary>本文提出预算感知、对应关系驱动的视图采样算法BCVS，用于移动机器人实时3D感知中的在线图像序列过滤。<br>
◆ 不依赖完整SfM流程或相机位姿估计，仅用纯对应关系评分选择视图，在保持几何稳定性所需重叠的同时优先选择新颖视图。<br>
◆ 根据用户给定预算迭代选取最独特帧并抑制近重复帧，生成紧凑子集以保持连通性并最小化重建损失。<br>
◆ 算法CPU上可达22+ FPS，支持在线过滤，并在紧预算下优于CPU友好基线，预算增大时仍具竞争力。<br>
基准实验验证了BCVS在紧预算下的性能优势与可扩展性。<br>
大型航空和海洋机器人实地试验表明，其可减少最高16%冗余，同时保持稳健SfM配准和高质量3D重建。</details></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11770">Towards Rotation-Only Imaging Geometry: Multi-View Pose Estimation</a><details><summary>摘要</summary>本文提出以旋转为核心的多视图位姿估计框架，将全局旋转估计与全局平移恢复统一到仅旋转成像几何中。<br>
◆提出GRAM，直接利用初始相对旋转和内点匹配，通过最小化边级旋转仅代数残差估计全局旋转。<br>
◆用单阶段替代传统两视图相对位姿优化加旋转平均流程，减少分步误差累积。<br>
◆将仅旋转成像几何扩展至多视图，提出MORE，以多视图旋转仅重投影误差非线性精化全局旋转。<br>
◆提出ART，从LiGT约束推导局部尺度三视图平移，并用加权最小二乘恢复全局平移。<br>
合成与真实实验验证了方法在精度、鲁棒性和效率上的优势。</details></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2611.10637">VAComp: View-Aware Full Projector Compensation</a> · <a href="https://realkaizhou.github.io/VAComp/">代码</a><details><summary>摘要</summary>VAComp是首个面向移动观看者、裸眼场景的视角感知全投影仪补偿框架，可在观看者移动时实现虚拟物体替代真实物体或视角一致的外观与材质修改。<br>
◆ 针对SfM全局尺度未知问题，引入度量标定作为参考恢复全局尺度。<br>
◆ 针对与投影仪反向相机的标定难题，设计分别面向RGB相机和深度相机的双棋盘标定方案。<br>
◆ 提出两种非迭代混合方法VAComp-SD和VAComp-SI，将基于2D高斯、视角条件化的几何校正与学习式光度补偿结合。<br>
◆ 两种方法均通过单次前向推理预测补偿图像，无需逐帧迭代优化，其中VAComp-SD支持实时更新，VAComp-SI达到交互级速率。<br>
真实实验验证两种方法具有有竞争力的补偿质量与运行效率。</details></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.10241">OfficeTwin: Realizing 3D Reconstruction of Redundant Scenes through Partial Viewpoint Perception</a><details><summary>摘要</summary>OfficeTwin面向机器人原生采集的冗余办公场景，解决部分视角、弱纹理和重复结构下难以获得仿真可用3D模型的问题。它提出将不完整单目观测转化为仿真就绪数字孪生的机器人原生重建框架，并强调对象身份、物理属性与水密体积等下游需求。<br>
◆ 先施加度量与结构约束，使重建结果具备真实尺度和结构一致性。<br>
◆ 利用办公室重复隔间的结构冗余，将多次部分观测配准到共享规范帧，以互补信息恢复单视角遮挡几何，避免生成式幻觉。<br>
◆ 在真实办公室扫描中把每个隔间重建为独立、水密、度量的实体，性能优于前馈重建和生成式基线。</details></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07498">Degree-Equalized View-Graph Selection under Tight Pair Budgets</a><details><summary>摘要</summary>本文针对SfM中全量图像对匹配呈二次增长、需在紧预算下筛选视图图的问题，指出一次性选择器常忽略各图像已获配度数，导致边集中在少数图像并影响重建。作者提出无需训练的贪心规则Degree-Equalized Allocation（DEAL），在选择过程中对端点已被充分覆盖的图像对进行指数式降权，以实现度数均衡的视图图选择。<br>
◆ 将“已分配度数”纳入预算化视图图选择，缓解覆盖选择器的度数集中问题。<br>
◆ 设计无训练的指数降权贪心分配规则，可直接增强同一先验下的一次性选择器。<br>
◆ 在九个1DSfM数据集B=2N上将同先验选择器从0.776提升到0.929，并在标准基准取得无训练选择器最高均值0.875。<br>
实验表明DEAL在共享后端下接近SfM监督边先验的平均注册图像比例（0.929对0.930），且无需训练。</details></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06020">METRIC-GS: Selective Metric-Scale Estimation for 3D Gaussian Splatting</a><details><summary>摘要</summary>论文提出METRIC-GS，一种面向真实室内照片的3DGS选择性度量尺度估计器，从重建自身语义内容读取尺度，并在证据不足时显式拒绝。现有分位数启发式与度量深度对齐在真实采集上分别误差约27%和35-71%，难以可靠部署。<br>
◆ 选择性尺度估计与弃权机制：用inlier-mass检验将薄证据转为弃权，并作为路由到重型度量模型的条件。<br>
◆ 可见性感知投票与实例尺寸先验：冻结2D教师为高斯标注，融合门、桌、地板到天花板等类别尺寸先验。<br>
◆ 鲁棒最大似然融合：在实例级先验上稳健估计尺度，提升可作用场景数且不降部署精度。<br>
在ScanNet++ 47场景上，单估计器把平均误差从21.1%降至16.6%（实际作用28场景为9.3%，约11秒/场景），仅将弃权样本路由到MASt3R即可匹配全量运行且调用少60%；在自有手机和无人机采集上作用场景均提升、无退化，并指出前馈度量模型的公开分数并非部署估计。</details></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05361">Visibility-Aware Reference Generation for Benchmarking Visual 3D Reconstruction in Vegetation-Rich Environments</a><details><summary>摘要</summary>本文面向植被丰富户外环境中视觉三维重建与深度估计缺乏几何真值、完整扫描成本高的问题，提出一套可复用的LiDAR参考生成流程，用于评估前馈视觉几何模型的零样本性能并与传统SfM方法对比。该流程复用现有多传感器定位数据集的相机图像、LiDAR扫描和参考位姿，生成逐视图深度图与可见参考点云。<br>
◆提出LargeDepth-Gap Visibility Score（LDGVS），用于累积LiDAR点云的逐点可见性过滤及Hidden Point Removal的自动尺度选择。<br>
◆构建结合HPR与LDGVS的可见参考点云生成方法，在TartanAirV2和TartanGround上相较Poisson表面重建，在相近绝对相对误差下保留约三倍点密度。<br>
◆将流程应用于BotanicGarden并系统比较深度估计与三维重建方法，揭示前馈方法稠密高效但重建可能出现重复结构，SfM几何更一致但稀疏且在植被场景更易失败。<br>
作者将发布基准工具包与数据集，为植被场景三维重建评测提供可复现参考。</details></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05084">Sparse Anchors for Visual Multi-Session Registration in Changing Environments</a><details><summary>摘要</summary>本文面向环境显著变化下的视觉多会话配准，解决仅部分轨迹可获得可靠跨会话对应时，查询会话难以完整配准到参考地图的问题。方法以稀疏可靠绝对位姿约束为核心，并结合会话内相对位姿信息实现完整轨迹配准。<br>
◆提出稀疏绝对锚点与会话内相对位姿约束融合的配准框架，在跨会话可匹配内容有限时仍能恢复完整轨迹。<br>
◆利用序列一致性筛选视觉位置识别、局部特征匹配和几何验证产生的绝对对齐假设，剔除与共同查询—参考对齐不一致的假设并保留可靠锚点。<br>
◆将绝对锚点通过高斯特征场进行featuremetric细化，并与会话内相对位姿约束共同纳入鲁棒位姿图优化。<br>
在HILTI26建筑工地15组跨会话实验中，该方法取得1米内94.4%、5米内100.0%的召回率，显著优于独立图像定位和独立重建SfM几何直接配准，证明稀疏可靠锚点可实现准确且完整的轨迹配准。</details></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03098">Ray-SCR: Generalizing Scene Coordinate Regression Across Camera Models</a> · <a href="https://jaeminch0.github.io/ray-scr-generalizing-scene-coordinate-regression-across-camera-models/">代码</a><details><summary>摘要</summary>针对现有场景坐标回归（SCR）模型在全景、鱼眼或强矫正等不同相机模型间泛化差的问题，论文提出轻量扩展Ray-SCR。该方法将局部视觉特征条件化到标定视线，并用浅层局部Transformer精炼邻域视线条件特征。<br>
◆ 在视线空间中直接构建监督，并以稀疏SfM点作为度量锚点，跨视角和跨相机模型连接观测。<br>
◆ 用全景建图序列构建单一场景表示，使模型能定位针孔、鱼眼和全景等差异显著相机拍摄的查询图像。<br>
◆ 在多种SCR架构及多相机数据集上显著提升跨相机泛化能力，取得 challenging 跨相机设置下的 state-of-the-art 定位性能。<br>
实验表明，Ray-SCR的核心贡献在于以视线条件化和射线空间监督统一跨相机表示，从而有效缓解视场、畸变和重采样导致的像素位置差异问题。</details></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02937">RESONATE: a Real Social Navigation Testbed for Autonomous Service Robots</a><details><summary>摘要</summary>RESONATE提出了一个面向自主服务机器人真实社交导航的可复现测试床与基准。<br>
◆基于统一机器人平台、共享ROS 2软件栈、精确轨迹真值和结构化社交交互场景，构建了真实世界可复现基准。<br>
◆设计8类场景、每类5次重复和8种控制器配置，完成320次物理实验，并提供可复用基线与数据。<br>
◆融合定量导航与社交指标及参与者主观评估，联合衡量效率、安全、舒适和感知社交行为。<br>
◆实验揭示不同方法的场景依赖权衡，并识别DWA加高斯社会代价图较可靠、SFM-MPPI在鲁棒性、导航效率和社交接受度间平衡最佳。<br>
◆提供一致的评估协议、基线、数据和测试床，推动社交感知导航研究发展。</details></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.02857">Solv3R: 3D Looped Transformer as a Multi-view Solver</a> · <a href="https://ubc-vision.github.io/solv3r/">代码</a><details><summary>摘要</summary>论文提出Solv3R，一种循环Transformer，可学习从当前估计状态继续求解多视图几何，从而支持重建的扩展与细化。<br>
◆ 其更新算子与迭代次数无关，能联合更新已精炼视图和新引入视图，而不必区分各视图的“已求解”程度。<br>
◆ 通过训练该算子在持续迭代中保持准确重建并纠正不准确状态，模型可细化固定图像集合并融合新观测。<br>
◆ 已求解视图的表示可缓存并跨迭代复用为几何上下文，实现紧凑高效的键值缓存。<br>
◆ 单一学习求解器无需任务特定训练或模块，即可统一支持离线重建、增量重建、重定位和流式重建。<br>
作者还分析了求解器动态并与最先进方法比较，验证了上述多任务统一能力与效率优势。</details></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.02203">Depth Anyviewpoint? Evaluating Monocular Depth Over Viewpoint Sequences</a><details><summary>摘要</summary>本文针对单目深度模型仅预测仿射不变深度、在视角变化下空间一致性与度量可解释性不足的问题，提出面向移动相机视频序列的系统评估方法。<br>
◆构建基于移动相机视频序列的单目深度评估协议，用于检验模型在视角变化下的预测一致性。<br>
◆利用structure from motion将模型输出锚定到场景度量深度，从而在真实视频上评估其度量对齐能力。<br>
◆在多样真实世界视频上开展实验，揭示现有单目深度基础模型在长时间跨度上保持时间与三维一致性的开放挑战。<br>
◆进一步指出将SfM直接作为单目深度度量接地工具所面临的困难。<br>
总体而言，论文建立了可操作的视角序列评测流程，并暴露了可广泛应用的单目深度基础模型在一致性与度量接地方面的关键缺口。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-10">2026-10 · 27 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 27 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41852">MFlowAudio: Efficient Text-to-Audio Synthesis via Mamba-based Stateful Flow Matching</a><p>MFlowAudio提出一种基于Mamba的潜在音频生成框架，将Flow Matching的连续时间建模与定制TCMamba主干结合，以解决Transformer扩散模型自注意力二次复杂度对长音频合成的瓶颈。<br>
◆设计TCMamba双扫描机制：TimeMamba以线性复杂度捕捉长程因果依赖，ChannelMamba建模谐波结构等跨通道相关性。<br>
◆提出Stateful Flow Matching范式，天然支持分块训练与流式生成，并保持O(1)缓存复杂度且不引入额外计算开销。<br>
◆设计新的引导机制，缓解提示词语义在线切换引发的向量场碰撞，实现细粒度可控合成。<br>
实验表明MFlowAudio生成保真度与先进基线相当，同时生成加速超过14.5%，并支持恒定1.8秒延迟的感知无缝流式合成。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41490">OASIS II: The Ionized Gas Traces Feedback-Driven Declines into the Quiet Side of Bursty Star Formation at z &gt; 4</a><p>本文用54个z&gt;4低质量星系的NIRSpec/PRISM光谱，比较Balmer线SFR与100 Myr恒星连续谱平均SFR，测量静息相进入时标及电离气体响应，发现静息期约100 Myr、恢复更快，且下降快于被动气体耗尽，支持反馈驱动。<br>
◆联合近期与100 Myr平均SFR识别mini-quenched和lulling星系，测得静息相约100 Myr且恢复快于下降。<br>
◆发现[OIII]/[OII]随SFMS位置下降，但更紧密追踪SFR10/SFR100，表明电离气体记录近期SFR变化。<br>
◆发现SFMS下方仍在上升的星系高电离，支持较少且较软电离光子照亮被早期恒星形成耗尽的气体。<br>
◆证明lulling星系ISM条件独特，并将静息相归因于驱逐或抑制气体的反馈，确立电离气体可示踪爆发周期位置。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41489">OASIS I: Spectroscopy of Mini-Quenched and Lulling Galaxies Constrains the Quiet Side of Bursty Star Formation at z &gt; 4</a><p>论文利用JWST Cycle 3 OASIS项目对z&gt;4星系开展28小时深曝光NIRSpec/PRISM光谱，系统搜寻爆发式恒星形成周期中被抑制的“安静”阶段，而非依赖偶然发现。<br>
◆系统识别3个mini-quenched星系（低于SFMS 1.2-1.7 dex且无Balmer发射）、5个lulling星系和17个近主序星系，覆盖完整爆发周期。<br>
◆证明光谱不可替代：10个测光候选中有7个并非抑制星系，测光会高估当前SFR且无法区分lulling与mini-quenched。<br>
◆发现抑制星系并不罕见，在非按恒星形成状态选择的样本中占z=4-5.5、logM*=8-9.5星系的29%，数密度约1.6×10^-3 Mpc^-3 dex^-1，远高于模拟预期且质量更高。<br>
◆揭示抑制阶段较持久：越低于SFMS的星系Balmer断裂和恒星年龄越老，lulling约30 Myr、mini-quenched超过100 Myr，且E(B-V)&lt;0.2符合气体库耗竭。<br>
结论是z&gt;4的抑制阶段既不罕见也不短暂，而是早期星系成长中常见且持续的一部分。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.40796">NGDEEP: Anchoring the $0.5 &lt; z &lt; 3.5$ Star-Forming Main Sequence at Low Stellar Masses with Ultradeep JWST/NIRISS WFSS</a><p>本文利用JWST/NIRISS WFSS在NGDEEP场对0.5&lt;z&lt;3.5星系开展超深Hα/Hβ光谱观测，探测到HUDF中暗至m_F150W约28等的星系，使低质量星系（z=0.5时logM*/M⊙≳7，z=3.5时≳8）的恒星形成研究成为可能。<br>
◆ 首次在如此低质量、宽红移范围内用Hα/Hβ锚定短时标（约10 Myr）的恒星形成主序，并对284个&gt;3σ探测星系测量尘埃校正SFR_Hα。<br>
◆ 发现Hα主序本征弥散约0.35–0.5 dex，在z&lt;2.5时比UV基（约100 Myr）主序高约0.2–0.4 dex，表明短时标星暴是弥散增大的重要来源。<br>
◆ 观测到的Hα主序弥散在1.5&lt;z&lt;2.5、logM*/M⊙&lt;9处比FIRE模拟预测高约0.25 dex，提示低质量星系在≲10 Myr尺度上比理论预期更具爆发性。<br>
这些结果为低质量星系短时标恒星形成历史及主序弥散起源提供了关键观测约束。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38836">Environmental Quenching of Satellite Galaxies out to z~0.4 with GAMA and DEVILS</a><p>本文利用GAMA与DEVILS在星系属性和环境度量上的一致处理，将卫星星系环境淬灭研究拓展到z~0.4，并降低跨巡天比较的系统偏差。<br>
◆ 实现GAMA与DEVILS之间采用一致样本选择和环境指标的跨红移卫星星系淬灭比较。<br>
◆ 以投影相空间作为入群时间代理，定量刻画淬灭比例演化及卫星星系相对恒星形成主序的偏离。<br>
◆ 测得卫星星系入群后恒星形成率相对SFMS以约0.14 dex/Gyr的速率持续下降。<br>
◆ 发现早型和晚型卫星星系均呈类似下降趋势，且两巡天间无显著红移演化，表明过去约45亿年群团环境对卫星恒星形成活动影响相当。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36876">HoloRecon: Incremental Reconstruction of Long-Range Panoramas with Global Consistency</a> · <a href="https://zhuoxiaoli.github.io/HoloRecon_page/">代码</a><p>本文提出HoloRecon，一个面向长序列全景场景的增量重建框架，将ORB稀疏全景建图前端与微调前馈重建模型耦合，以兼顾准确定位和全局一致稠密建图。<br>
◆ 利用前馈模型预测的局部几何对远距离回访的ORB特征匹配进行3D验证，从而在重复结构和部分重叠困难下建立长程相机约束。<br>
◆ 用稀疏地标校准预测深度，并将验证后的远距离连接加入全局位姿图优化，再用校正位姿更新稠密几何。<br>
◆ 提出PanoRecon七场景基准，涵盖重复建筑、大/小回环，并提供参考相机位姿与LiDAR几何用于全局一致性评测。<br>
该方法在评测中取得最低平均绝对轨迹误差和较高F-1 Score，验证了其长程全景重建的全局一致性。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.35554">Metric Scale for Insta360 Structure-from-Motion from the Camera&#x27;s Embedded IMU</a><p>本文评估Insta360 X5/X6内置1 kHz IMU作为自包含度量尺度来源，替代手机ARKit/ARCore位姿，通过线性视觉惯性对齐从SfM位姿恢复尺度。<br>
◆提出仅依赖360相机内置IMU的自包含度量尺度恢复方案，摆脱对外部手机位姿的依赖。<br>
◆完成IMU噪声、相机-IMU同步、加速度计尺度因子和偏置稳定性表征，并从数据估计相机-IMU旋转与帧时序。<br>
◆发现全测量共享重力和加速度计偏置会使尺度平均高估3.4%，提出分段独立估计再平均以消除偏差。<br>
◆在LiDAR、基准轨迹和生产测量中系统验证，惯性尺度平均绝对误差0.74%，优于手机尺度的1.94%。<br>
◆完成窗口构建消融及与单目度量深度网络比较，并分析生产数据中惯性尺度与手机尺度差异的来源。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35621">Synthetic Deformable Tubular Benchmark: A mechanically annotated dataset for evaluating deformable 3D reconstruction</a><p>本文提出合成可变形管状基准，并发布基于LumenMorph开源工具生成的5580张RGB图像及多条件场景、匹配外观变体和公开评估接口。<br>
◆公开接口系统提供相机位姿、几何、深度、形变场、持久材料对应和离散有限元记录，支持可复现的形变三维重建评测。<br>
◆持久三角身份与材料权重可跨帧追踪同一表面位置并查询其三维轨迹，且独立几何与机械检查用于核验标注和生成模型的一致性。<br>
◆通过SfM、光流和给定几何位移插值研究，该资源能区分配准覆盖与几何精度、揭示相机和表面运动效应，并检验机械先验的收益与失配。<br>
◆公共读取、评估契约和可配置生成器支持复用扩展，同时区分数据完整性、固定环境重复性和保留预测分数回放的验证范围，提供受控合成参考但不声称解剖或临床真实。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35522">Generative Structure from Motion with Native 3D Diffusion</a> · <a href="https://dotb1ue.github.io/GenSfm/">代码</a><p>GenSfM 将基于图像的3D重建与原生3D扩散模型统一起来，用于从少量未标定视图联合恢复物体3D结构和相机运动，避免重建与生成两阶段拼接导致的误差级联。<br>
◆ 提出多模态扩散Transformer，在共享自注意力下联合去噪形状潜变量与每视图位姿潜变量，使生成几何既受输入视图约束，又能借助物体级先验推断未观察区域。<br>
◆ 设计紧凑的3D原生UV-volume tokenization，使联合序列在增加视图时仍保持较小规模，提升多视图联合建模效率。<br>
◆ 引入位姿感知细化阶段，在恢复的相机位姿下采样逐体素图像特征，进一步优化几何与纹理。<br>
在Toys4k和GSO上使用4个未标定视图时，新视角PSNR提升3.2至4.5 dB，中位Chamfer距离降低2.8至3.8倍，输入视图位姿恢复达到96%以上Acc@5°，且无需外部位姿估计骨干、后处理优化或已知内参。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35501">Learning Scene Coordinate Reconstruction from Unposed Images via Pose Graph Optimization</a><p>论文提出一种混合框架，将位姿图优化（PGO）引入ACE-Zero，用于从无位姿图像中学习场景坐标重建并优化相机位姿。该方法针对ACE-Zero缺乏全局和多视图一致性约束、易产生位姿漂移和错位的问题，利用ACE-Zero预测的场景坐标直接构建位姿图并提取相对位姿约束。<br>
◆ 将PGO集成到ACE-Zero中，形成学习推理与全局几何优化互补的混合结构，以抑制错误优化和位姿漂移。<br>
◆ 直接从ACE-Zero输出构建位姿图，从预测场景坐标中提取相对位姿约束，避免依赖额外位姿标注。<br>
◆ 引入不确定性感知优化策略，利用对极几何和光流一致性等几何先验估计置信度，提高优化鲁棒性。<br>
实验表明，该方法提升了无监督结构运动恢复中位姿估计的鲁棒性和准确性，说明全局几何推理能有效补充学习式推理。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.34845">PosePlaner: Denoising Any Feed-Forward Pose Predictor from Pairwise Planar Geometry</a><p>现有前馈多视图位姿预测器将对应、几何与位姿纠缠在单次前向中，难以在测试时利用几何证据校正，主要依赖监督微调。本文提出PosePlaner，将位姿细化建模为条件生成，用流匹配重新耦合粗几何匹配与初始位姿，并融合多个位姿假设形成连续数据驱动的RANSAC式投票。<br>
◆ 以流匹配重新耦合对应与位姿，把位姿精化转化为条件生成问题。<br>
◆ 以粗几何匹配和初始位姿为条件，融合位姿假设得到单一精化估计，提供RANSAC投票的连续数据驱动类比。<br>
◆ 仅在两视图数据上高效训练，却能作为任意前馈n视图流式位姿估计器的周期精化器且无需重训。<br>
◆ 实验证明其能纠正前馈预测失败、提升基于对应求解器，并减少长流式序列的累积漂移。</p></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34403">No Cones, No Duals: A Fast and Scalable Solver for NRSfM</a><p>本文提出一种快速、可扩展的NRSfM求解器，避开传统SDP锥求解与ADMM形状恢复，从而克服长序列和密集轨迹下的扩展性瓶颈。<br>
◆ 旋转估计采用可微欧氏校正，直接优化每条序列的小规模因子，并用行极投影将相机块映射为最近的行正交矩阵。<br>
◆ 形状估计提出展开式谱近端求解器，在重排形状域中结合重投影梯度步与加权奇异值收缩。<br>
◆ 该求解器引入FISTA式重启与延续策略，并将经典谱收缩嵌入固定的可微求解框架，同时保持NRSfM几何约束。<br>
◆ 方法类别无关、无需外部训练数据，且自然映射到适合现代加速器的线性代数原语。<br>
在稀疏、密集、噪声、缺失数据和长序列基准上，它以有竞争力的精度实现显著加速，密集序列最高达7至1000倍运行时提升。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32976">FlexGlue: Sparse-to-Dense Feature Matching and Visual Disambiguation</a> · <a href="https://github.com/cvg/flexglue">代码</a><p>本文提出FlexGlue，一种面向非对称稀疏到稠密匹配与视觉消歧的神经网络，旨在同时解决稀疏匹配重复性不足、稠密匹配开销大以及仅用匹配对训练导致难以拒绝视觉对称误匹配的问题。<br>
◆ 采用稀疏到稠密匹配范式：仅输入第一幅图的点坐标，在第二幅图稠密像素中搜索有限对应，兼顾稀疏匹配的速度与稠密匹配的亚像素精度。<br>
◆ 将匹配与消歧统一在同一网络中：在估计对应坐标的同时判断并拒绝非匹配对，提高对视觉对称等错误配对的高精度拒绝能力。<br>
◆ 通过有限对应搜索实现快速且有效的匹配与消歧，在多个数据集上推进相对位姿估计的Pareto前沿，并在SfM和视觉定位中显著优于现有方法，代码已公开。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.25068">Localization and Neural Splatting on the Edge: An FPGA Scene Memory for Robots</a><p>LENS是部署在AMD KR260上的低功耗FPGA/ARM边缘场景记忆加速系统，将ACEsplat风格相机定位与近邻视图渲染带到无桌面GPU的机器人平台，核心不是提出新场景模型，而是让两个主导内核与板级数据路径协同设计。<br>
◆ 设计INT16 SCR加速器，在25.42 ms内保持DSAC*定位精度，解决SCR姿态敏感带来的边缘部署难题。<br>
◆ 设计位精确定点有序3DGS渲染器，将alpha透射率改写为log-sum-exp递推，并剔除可证明无用的流式高斯。<br>
◆ 全部延迟、功耗和质量结果均板级实测，实现相对Jetson Orin NX每瓦性能1.9至5.7倍提升，功耗约四分之一。<br>
渲染质量上，Cambridge达34.11 dB高于ACEsplat的33.20 dB，RealEstate10K达27.84 dB高于26.11 dB，十个Wayspots场景均达目标。<br>
其端上训练可达ACEsplat级质量，但时间和能耗仍不及GPU，指明未来训练加速器的边界。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31321">MVLoMa: Multi-View Local Feature Matching with Any Geometry Foundation Model</a><p>MVLoMa将局部特征匹配从图像对扩展到由中心图像和多个邻域构成的稀疏星图，用单次前向完成中心图与所有邻居的匹配，避免逐边重复计算并利用多视图互补几何证据。<br>
◆ 使用冻结的多视图几何基础模型联合描述星图内所有图像，并把跨视图几何上下文注入局部描述子。<br>
◆ 设计每视图自注意力和双向中心—邻域交叉注意力，在一次前向中联合匹配中心图与所有邻居。<br>
◆ 仅从深度有效且相互可见的稠密warp生成正对应，并显式惩罚违反对极几何的高置信匹配，同时支持DA3、π^3、VGGT、VGGT-Ω等冻结几何编码器。<br>
在HyperSim、ScanNet++、Mip-NeRF 360和Tanks and Temples的25视图星图上，该方法在三个阈值下取得最佳宏平均相对位姿AUC（58.65/85.41/90.99），匹配速度比顺序评估24条中心—邻域边快2.20倍。<br>
受控消融进一步分离了几何感知描述子、可见性过滤、几何负监督和联合多视图推理的贡献。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28190">CrossFit-GS: Out-of-Fold Pose Estimation for COLMAP-Free 3D Gaussian Splatting</a><p>CrossFit-GS提出一种延迟提交的渐进式无位姿3DGS框架，可在无COLMAP/SfM条件下从无位姿图像序列直接重建场景。<br>
◆将输入序列划分为交错子集并维护两个互补子图，使候选位姿在从未用目标帧优化过的冻结对侧子图上交叉细化，从而获得独立几何参考。<br>
◆引入棋盘验证和空间覆盖保障机制，拒绝不可靠位姿更新，仅将验证通过的位姿提交到所属子图，以打断畸变地图误差自增强循环。<br>
◆在轨迹精炼后丢弃中间子图，并利用固定的精炼位姿从头训练最终全局表示，避免中间误差残留。<br>
实验表明该方法在多个基准上显著降低累计轨迹漂移，并稳定提升相机位姿估计与新视角合成性能。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.21090">RoboCloth: A Large-Scale Real Cloth Material Dataset for Neural Reflectance Reconstruction</a><p>RoboCloth提出了一个大规模真实布料材质数据集，包含500种布料在机器人控制相机与光照下采集的约580张HDR帧，覆盖广视角-光照半球。数据经SfM细化相机位姿并对齐机器人坐标系，提供每材质稀疏几何和结构化逐点反射观测，可直接用于神经材质训练。论文设计两阶段神经重建流程，先训练共享MLP解码器学习布料材质先验，再冻结解码器并为目标材质拟合2048x2048密集潜纹理。在自留出材料和UBO2014基准上，该方法优于现有测量反射数据集训练的解码器及解析PBR拟合，并能迁移到未见采集系统。数据集、标定文件、观测张量和训练测试划分以CC BY 4.0在Hugging Face Hub发布。<br>
◆构建了机器人控制采集的大规模真实布料反射数据集，覆盖丰富视角-光照条件并提供标定与结构化观测。<br>
◆提出两阶段神经材质重建方法，利用数据先验实现密集潜纹理拟合和跨采集系统迁移。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23829">Ionic switching between supermagnetic states</a><p>论文首次展示利用室温锂离子传输，在不重新合成、不持续外部刺激下实现超铁磁态与超自旋玻璃态的可逆磁离子切换并可保持。<br>
◆ 提出通过NiO不完全锂化生成纳米Ni和Li2O，实现两种超磁态相互转化的新机制。<br>
◆ 揭示锂化形成碎片化纳米Ni网络增强偶极相互作用，稳定超铁磁态并提升室温磁矩与记忆。<br>
◆ 发现脱锂部分再生NiO驱动超自旋玻璃态，获得更高低温矫顽力和更尖锐温度选择性记忆，且多轮循环可逆。<br>
该工作建立了超磁态可逆切换的通用框架，为磁离子器件设计提供新思路。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19993">Why 3D Reconstruction Breaks Down on Under-Ice AUV Video, and How to Predict It</a><p>本文系统检验冰下AUV视频三维重建不准是方法缺陷还是采集系统固有限制，并在同一段南极Icefin/Kamb冰流视频上测试经典特征匹配SfM、可微分光度splatting、体深度融合和无位姿前馈基础模型四类方法。四类方法均失败，分别呈现近乎无配准、光度指标健康但几何破碎、持续覆盖伪影和跨块尺度不稳定，且都可归因于相机基线相对场景深度过小的同一采集机制。作者据此提出快速检测系统，能在几分钟内标记此类失败，避免数小时无效计算。<br>
◆ 首次统一评测四类代表性重建范式，揭示冰下AUV视频的共性失败与不同失效模式。<br>
◆ 将失败根源归因于小相机基线-场景深度比这一采集条件，而非单一算法缺陷。<br>
◆ 提出分钟级失败预警检测系统，显著减少无效算力消耗。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.19097">Benchmarking 3D Reconstruction for Under-Ice Robotic Perception in Arctic Environments</a><p>本文针对北极冰下机器人感知，提出一个基于视觉的冰下三维重建基准，以弥补多波束声纳缺乏光谱和高分辨率纹理信息、难以刻画冰底精细形态的不足。它利用MOSAiC航次的真实数据和Unreal Engine水下机器人模拟器的合成数据，连接声纳大尺度几何与视觉纹理及光学信息。<br>
◆ 构建真实与合成结合的冰下视觉三维重建数据与评测基准，覆盖北极冰下复杂环境。<br>
◆ 在稀疏视觉特征和退化传感条件下，系统评估Structure-from-Motion与单目深度估计两类方法。<br>
◆ 提出通过跨模态配准到向上多波束声纳的定量评价框架，实现视觉重建与声学几何参考的客观比较。</p></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.15157">RootSLAM: Square Root Bundle Adjustment for Visual-Inertial SLAM</a><p>RootSLAM是一个基于Basalt构建的多相机视觉惯性SLAM系统，在保持与当前最优方法相当精度的同时，最高可实现20倍加速。它面向资源受限环境，解决了高精度SLAM计算需求大的部署瓶颈。<br>
◆ 将Structure from Motion中的平方根光束法平差引入多相机视觉惯性SLAM，拓展了其适用场景。<br>
◆ 借助系统位姿图对平方根BA进行新重构，使全局优化器能以单精度浮点运行，性能提升一倍。<br>
◆ 提供详尽基准与消融实验，并开源地图管理、回环检测、位姿图优化和全局建图等完整实现。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.14090">When pose graphs are not enough: a failure analysis of pose-graph-based camera estimation for Gaussian splatting</a><p>本文面向房产高斯泼溅孪生中无人机固定航拍采集，构建专用PGO相机估计系统，检验仅优化位姿能否达到BA精度。<br>
◆ 首次系统性地开展基于位姿图的相机估计用于Gaussian splatting的失败分析，而非提出通用SfM工具。<br>
◆ 构建面向密集重叠、GPS与时间标签的专用PGO系统，并在速度上超越COLMAP。<br>
◆ 发现仅位姿优化虽快，却始终无法在估计质量上超过BA或COLMAP。<br>
◆ 揭示失败源于手工权重、贪婪合并、噪声GPS，以及SE(3)无尺度自由度和两视图边缺少多视图点耦合两个固有缺陷。<br>
◆ 指出可行设计必须引入Sim(3)约束、绝对GPS先验、保留结构和不确定性感知加权。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12394">Inflow-driven galaxy evolution - II: A hierarchy in the scaling relations of star-forming galaxies</a><p>本文用理想与宇宙学气体流模型统一建模重子循环，解释恒星形成星系三个核心标度关系及其高维关联如何从同一框架涌现。<br>
◆ 提出三个标度关系的层级结构：SFMS、气体与恒星质量比、质量金属度关系依次叠加，每一步引入新的散射来源。<br>
◆ 发现SFMS及其散射主要由宿主晕形成时间决定，仅弱依赖恒星形成效率和质量加载因子。<br>
◆ 证明气体与恒星质量比源于sSFR与恒星形成效率之比并继承其散射，MZR进一步由该比值与质量加载因子决定，相对贡献随星系处于入流驱动或平衡态而变。<br>
◆ 该层级自然导出恒星形成基本面、基本金属度关系及其气体对应，以及各关系与星系尺度的相关性，尺度通过恒星形成定律追踪恒星形成效率。<br>
◆ 提供单一框架将恒星形成星系的观测量与底层重子循环联系起来。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07788">Image-Space Refraction Correction for Underwater 3D Reconstruction: Warping Flat-Port Views into Pinhole Perspective</a><p>本文面向平口防水壳消费级相机在水下三维重建中因界面折射产生碗状变形、破坏度量精度的问题，提出图像空间物理折射校正。该方法在重建前将平口视角图像校正为针孔透视，属于下游无关的预处理，可直接接入现有重建与SLAM算法。<br>
◆ 创新性地将折射畸变通过光线追踪仿真建模，并在图像空间进行物理校正，而非依赖特定后端。<br>
◆ 把平口防水壳视图映射为理想针孔透视，从而在重建前消除主导折射畸变和碗状变形。<br>
◆ 在两组真实水下数据上验证，相比传统和折射SfM能去除变形、配准更多帧并保持低重投影误差。<br>
◆ 校正可泛化到多种三维重建和VSLAM后端，展示了对下游视觉管线的广泛适用性。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.05939">Structural Foundations of Nonlinear Systems with Unknown Inputs: The UID-Induced Normal Form and Minimal-Sensing Structure-from-Motion</a><p>本文首次为未知输入驱动的非线性系统状态估计给出了通用结构解，并提出UID诱导规范形。<br>
◆ 证明任意此类系统都可等价表示为UID诱导规范形，从而统一刻画未知输入对可观测动态的影响。<br>
◆ 将未知输入信息分解为与可观测动态结构解耦的方向，以及完全表征其可观测影响的分量。<br>
◆ 无需未知输入的模型或随机假设，即可统一实现未知输入解耦与重构。<br>
◆ 应用于此前未探索的最小Structure-from-Motion配置，仅用三个点特征和单轴陀螺仪实现递推状态估计。<br>
◆ 可恢复三维结构与相机运动至未知全局尺度，并通过真实数据验证该最小传感配置的可行性。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05310">Transferable Adversarial Robustness for Speech Foundation Models via Hierarchical Stabilization</a> · <a href="https://github.com/arefmousavi/hierarchical-robust-sfm">代码</a><p>本文提出一种面向冻结语音基础模型的可迁移对抗鲁棒性学习框架，无需在未来下游任务上生成对抗样本或微调骨干。<br>
◆ 将鲁棒性建模为冻结骨干表示稳定性与线性分类器决策边界间隔之间的交互，以此指导鲁棒化设计。<br>
◆ 提出层次稳定化，在多个隐藏层稳定表示而非仅最后一层，同时保持干净任务所需的表示。<br>
◆ 在干净适配选定层融合后固定该融合，仅扩大分类器间隔，实现无需下游对抗样本的轻量鲁棒精炼。<br>
在Wav2Vec2、HuBERT和WavLM Large上四个任务、30 dB自适应攻击下，12个骨干任务组合的鲁棒准确率平均提升46.4个百分点。<br>
间隔精炼再提升4.0个百分点鲁棒准确率，仅损失1.1个百分点干净准确率，表明鲁棒性可在任务未知前学习并迁移。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.01098">MVDG: Efficient Multi-view 3D Disambiguation on Unconstrained Real-World Images</a><p>MVDG针对真实场景中视觉相似3D表面的“幻影匹配”问题，提出基于3D基础模型VGGT的多视图3D消歧框架，可联合推理任意数量视图并单次编码解码，突破传统成对分类器的多视角上下文限制与O(n^2)推理瓶颈。<br>
◆ 利用3D感知多视图特征替代成对比较，实现可扩展的多视角上下文推理，显著提升下游SfM效率。<br>
◆ 发现直接微调VGGT在噪声监督下不稳定，受Doppelgangers标签模糊启发，从AerialMegaDepth构建伪成对训练集，并通过采样子集微调获得稳定优化和跨场景泛化。<br>
◆ 针对完整SfM评估昂贵的问题，提出用伪成对数据集高效验证，并建立常规SfM指标与伪成对分类准确率之间的预测关系。<br>
实验表明，MVDG在成对准确率相当的同时，提高了SfM精度和推理速度。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41852">MFlowAudio: Efficient Text-to-Audio Synthesis via Mamba-based Stateful Flow Matching</a><details><summary>摘要</summary>MFlowAudio提出一种基于Mamba的潜在音频生成框架，将Flow Matching的连续时间建模与定制TCMamba主干结合，以解决Transformer扩散模型自注意力二次复杂度对长音频合成的瓶颈。<br>
◆设计TCMamba双扫描机制：TimeMamba以线性复杂度捕捉长程因果依赖，ChannelMamba建模谐波结构等跨通道相关性。<br>
◆提出Stateful Flow Matching范式，天然支持分块训练与流式生成，并保持O(1)缓存复杂度且不引入额外计算开销。<br>
◆设计新的引导机制，缓解提示词语义在线切换引发的向量场碰撞，实现细粒度可控合成。<br>
实验表明MFlowAudio生成保真度与先进基线相当，同时生成加速超过14.5%，并支持恒定1.8秒延迟的感知无缝流式合成。</details></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41490">OASIS II: The Ionized Gas Traces Feedback-Driven Declines into the Quiet Side of Bursty Star Formation at z &gt; 4</a><details><summary>摘要</summary>本文用54个z&gt;4低质量星系的NIRSpec/PRISM光谱，比较Balmer线SFR与100 Myr恒星连续谱平均SFR，测量静息相进入时标及电离气体响应，发现静息期约100 Myr、恢复更快，且下降快于被动气体耗尽，支持反馈驱动。<br>
◆联合近期与100 Myr平均SFR识别mini-quenched和lulling星系，测得静息相约100 Myr且恢复快于下降。<br>
◆发现[OIII]/[OII]随SFMS位置下降，但更紧密追踪SFR10/SFR100，表明电离气体记录近期SFR变化。<br>
◆发现SFMS下方仍在上升的星系高电离，支持较少且较软电离光子照亮被早期恒星形成耗尽的气体。<br>
◆证明lulling星系ISM条件独特，并将静息相归因于驱逐或抑制气体的反馈，确立电离气体可示踪爆发周期位置。</details></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41489">OASIS I: Spectroscopy of Mini-Quenched and Lulling Galaxies Constrains the Quiet Side of Bursty Star Formation at z &gt; 4</a><details><summary>摘要</summary>论文利用JWST Cycle 3 OASIS项目对z&gt;4星系开展28小时深曝光NIRSpec/PRISM光谱，系统搜寻爆发式恒星形成周期中被抑制的“安静”阶段，而非依赖偶然发现。<br>
◆系统识别3个mini-quenched星系（低于SFMS 1.2-1.7 dex且无Balmer发射）、5个lulling星系和17个近主序星系，覆盖完整爆发周期。<br>
◆证明光谱不可替代：10个测光候选中有7个并非抑制星系，测光会高估当前SFR且无法区分lulling与mini-quenched。<br>
◆发现抑制星系并不罕见，在非按恒星形成状态选择的样本中占z=4-5.5、logM*=8-9.5星系的29%，数密度约1.6×10^-3 Mpc^-3 dex^-1，远高于模拟预期且质量更高。<br>
◆揭示抑制阶段较持久：越低于SFMS的星系Balmer断裂和恒星年龄越老，lulling约30 Myr、mini-quenched超过100 Myr，且E(B-V)&lt;0.2符合气体库耗竭。<br>
结论是z&gt;4的抑制阶段既不罕见也不短暂，而是早期星系成长中常见且持续的一部分。</details></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.40796">NGDEEP: Anchoring the $0.5 &lt; z &lt; 3.5$ Star-Forming Main Sequence at Low Stellar Masses with Ultradeep JWST/NIRISS WFSS</a><details><summary>摘要</summary>本文利用JWST/NIRISS WFSS在NGDEEP场对0.5&lt;z&lt;3.5星系开展超深Hα/Hβ光谱观测，探测到HUDF中暗至m_F150W约28等的星系，使低质量星系（z=0.5时logM*/M⊙≳7，z=3.5时≳8）的恒星形成研究成为可能。<br>
◆ 首次在如此低质量、宽红移范围内用Hα/Hβ锚定短时标（约10 Myr）的恒星形成主序，并对284个&gt;3σ探测星系测量尘埃校正SFR_Hα。<br>
◆ 发现Hα主序本征弥散约0.35–0.5 dex，在z&lt;2.5时比UV基（约100 Myr）主序高约0.2–0.4 dex，表明短时标星暴是弥散增大的重要来源。<br>
◆ 观测到的Hα主序弥散在1.5&lt;z&lt;2.5、logM*/M⊙&lt;9处比FIRE模拟预测高约0.25 dex，提示低质量星系在≲10 Myr尺度上比理论预期更具爆发性。<br>
这些结果为低质量星系短时标恒星形成历史及主序弥散起源提供了关键观测约束。</details></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38836">Environmental Quenching of Satellite Galaxies out to z~0.4 with GAMA and DEVILS</a><details><summary>摘要</summary>本文利用GAMA与DEVILS在星系属性和环境度量上的一致处理，将卫星星系环境淬灭研究拓展到z~0.4，并降低跨巡天比较的系统偏差。<br>
◆ 实现GAMA与DEVILS之间采用一致样本选择和环境指标的跨红移卫星星系淬灭比较。<br>
◆ 以投影相空间作为入群时间代理，定量刻画淬灭比例演化及卫星星系相对恒星形成主序的偏离。<br>
◆ 测得卫星星系入群后恒星形成率相对SFMS以约0.14 dex/Gyr的速率持续下降。<br>
◆ 发现早型和晚型卫星星系均呈类似下降趋势，且两巡天间无显著红移演化，表明过去约45亿年群团环境对卫星恒星形成活动影响相当。</details></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.36876">HoloRecon: Incremental Reconstruction of Long-Range Panoramas with Global Consistency</a> · <a href="https://zhuoxiaoli.github.io/HoloRecon_page/">代码</a><details><summary>摘要</summary>本文提出HoloRecon，一个面向长序列全景场景的增量重建框架，将ORB稀疏全景建图前端与微调前馈重建模型耦合，以兼顾准确定位和全局一致稠密建图。<br>
◆ 利用前馈模型预测的局部几何对远距离回访的ORB特征匹配进行3D验证，从而在重复结构和部分重叠困难下建立长程相机约束。<br>
◆ 用稀疏地标校准预测深度，并将验证后的远距离连接加入全局位姿图优化，再用校正位姿更新稠密几何。<br>
◆ 提出PanoRecon七场景基准，涵盖重复建筑、大/小回环，并提供参考相机位姿与LiDAR几何用于全局一致性评测。<br>
该方法在评测中取得最低平均绝对轨迹误差和较高F-1 Score，验证了其长程全景重建的全局一致性。</details></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.35554">Metric Scale for Insta360 Structure-from-Motion from the Camera&#x27;s Embedded IMU</a><details><summary>摘要</summary>本文评估Insta360 X5/X6内置1 kHz IMU作为自包含度量尺度来源，替代手机ARKit/ARCore位姿，通过线性视觉惯性对齐从SfM位姿恢复尺度。<br>
◆提出仅依赖360相机内置IMU的自包含度量尺度恢复方案，摆脱对外部手机位姿的依赖。<br>
◆完成IMU噪声、相机-IMU同步、加速度计尺度因子和偏置稳定性表征，并从数据估计相机-IMU旋转与帧时序。<br>
◆发现全测量共享重力和加速度计偏置会使尺度平均高估3.4%，提出分段独立估计再平均以消除偏差。<br>
◆在LiDAR、基准轨迹和生产测量中系统验证，惯性尺度平均绝对误差0.74%，优于手机尺度的1.94%。<br>
◆完成窗口构建消融及与单目度量深度网络比较，并分析生产数据中惯性尺度与手机尺度差异的来源。</details></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35621">Synthetic Deformable Tubular Benchmark: A mechanically annotated dataset for evaluating deformable 3D reconstruction</a><details><summary>摘要</summary>本文提出合成可变形管状基准，并发布基于LumenMorph开源工具生成的5580张RGB图像及多条件场景、匹配外观变体和公开评估接口。<br>
◆公开接口系统提供相机位姿、几何、深度、形变场、持久材料对应和离散有限元记录，支持可复现的形变三维重建评测。<br>
◆持久三角身份与材料权重可跨帧追踪同一表面位置并查询其三维轨迹，且独立几何与机械检查用于核验标注和生成模型的一致性。<br>
◆通过SfM、光流和给定几何位移插值研究，该资源能区分配准覆盖与几何精度、揭示相机和表面运动效应，并检验机械先验的收益与失配。<br>
◆公共读取、评估契约和可配置生成器支持复用扩展，同时区分数据完整性、固定环境重复性和保留预测分数回放的验证范围，提供受控合成参考但不声称解剖或临床真实。</details></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35522">Generative Structure from Motion with Native 3D Diffusion</a> · <a href="https://dotb1ue.github.io/GenSfm/">代码</a><details><summary>摘要</summary>GenSfM 将基于图像的3D重建与原生3D扩散模型统一起来，用于从少量未标定视图联合恢复物体3D结构和相机运动，避免重建与生成两阶段拼接导致的误差级联。<br>
◆ 提出多模态扩散Transformer，在共享自注意力下联合去噪形状潜变量与每视图位姿潜变量，使生成几何既受输入视图约束，又能借助物体级先验推断未观察区域。<br>
◆ 设计紧凑的3D原生UV-volume tokenization，使联合序列在增加视图时仍保持较小规模，提升多视图联合建模效率。<br>
◆ 引入位姿感知细化阶段，在恢复的相机位姿下采样逐体素图像特征，进一步优化几何与纹理。<br>
在Toys4k和GSO上使用4个未标定视图时，新视角PSNR提升3.2至4.5 dB，中位Chamfer距离降低2.8至3.8倍，输入视图位姿恢复达到96%以上Acc@5°，且无需外部位姿估计骨干、后处理优化或已知内参。</details></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35501">Learning Scene Coordinate Reconstruction from Unposed Images via Pose Graph Optimization</a><details><summary>摘要</summary>论文提出一种混合框架，将位姿图优化（PGO）引入ACE-Zero，用于从无位姿图像中学习场景坐标重建并优化相机位姿。该方法针对ACE-Zero缺乏全局和多视图一致性约束、易产生位姿漂移和错位的问题，利用ACE-Zero预测的场景坐标直接构建位姿图并提取相对位姿约束。<br>
◆ 将PGO集成到ACE-Zero中，形成学习推理与全局几何优化互补的混合结构，以抑制错误优化和位姿漂移。<br>
◆ 直接从ACE-Zero输出构建位姿图，从预测场景坐标中提取相对位姿约束，避免依赖额外位姿标注。<br>
◆ 引入不确定性感知优化策略，利用对极几何和光流一致性等几何先验估计置信度，提高优化鲁棒性。<br>
实验表明，该方法提升了无监督结构运动恢复中位姿估计的鲁棒性和准确性，说明全局几何推理能有效补充学习式推理。</details></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.34845">PosePlaner: Denoising Any Feed-Forward Pose Predictor from Pairwise Planar Geometry</a><details><summary>摘要</summary>现有前馈多视图位姿预测器将对应、几何与位姿纠缠在单次前向中，难以在测试时利用几何证据校正，主要依赖监督微调。本文提出PosePlaner，将位姿细化建模为条件生成，用流匹配重新耦合粗几何匹配与初始位姿，并融合多个位姿假设形成连续数据驱动的RANSAC式投票。<br>
◆ 以流匹配重新耦合对应与位姿，把位姿精化转化为条件生成问题。<br>
◆ 以粗几何匹配和初始位姿为条件，融合位姿假设得到单一精化估计，提供RANSAC投票的连续数据驱动类比。<br>
◆ 仅在两视图数据上高效训练，却能作为任意前馈n视图流式位姿估计器的周期精化器且无需重训。<br>
◆ 实验证明其能纠正前馈预测失败、提升基于对应求解器，并减少长流式序列的累积漂移。</details></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34403">No Cones, No Duals: A Fast and Scalable Solver for NRSfM</a><details><summary>摘要</summary>本文提出一种快速、可扩展的NRSfM求解器，避开传统SDP锥求解与ADMM形状恢复，从而克服长序列和密集轨迹下的扩展性瓶颈。<br>
◆ 旋转估计采用可微欧氏校正，直接优化每条序列的小规模因子，并用行极投影将相机块映射为最近的行正交矩阵。<br>
◆ 形状估计提出展开式谱近端求解器，在重排形状域中结合重投影梯度步与加权奇异值收缩。<br>
◆ 该求解器引入FISTA式重启与延续策略，并将经典谱收缩嵌入固定的可微求解框架，同时保持NRSfM几何约束。<br>
◆ 方法类别无关、无需外部训练数据，且自然映射到适合现代加速器的线性代数原语。<br>
在稀疏、密集、噪声、缺失数据和长序列基准上，它以有竞争力的精度实现显著加速，密集序列最高达7至1000倍运行时提升。</details></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32976">FlexGlue: Sparse-to-Dense Feature Matching and Visual Disambiguation</a> · <a href="https://github.com/cvg/flexglue">代码</a><details><summary>摘要</summary>本文提出FlexGlue，一种面向非对称稀疏到稠密匹配与视觉消歧的神经网络，旨在同时解决稀疏匹配重复性不足、稠密匹配开销大以及仅用匹配对训练导致难以拒绝视觉对称误匹配的问题。<br>
◆ 采用稀疏到稠密匹配范式：仅输入第一幅图的点坐标，在第二幅图稠密像素中搜索有限对应，兼顾稀疏匹配的速度与稠密匹配的亚像素精度。<br>
◆ 将匹配与消歧统一在同一网络中：在估计对应坐标的同时判断并拒绝非匹配对，提高对视觉对称等错误配对的高精度拒绝能力。<br>
◆ 通过有限对应搜索实现快速且有效的匹配与消歧，在多个数据集上推进相对位姿估计的Pareto前沿，并在SfM和视觉定位中显著优于现有方法，代码已公开。</details></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.25068">Localization and Neural Splatting on the Edge: An FPGA Scene Memory for Robots</a><details><summary>摘要</summary>LENS是部署在AMD KR260上的低功耗FPGA/ARM边缘场景记忆加速系统，将ACEsplat风格相机定位与近邻视图渲染带到无桌面GPU的机器人平台，核心不是提出新场景模型，而是让两个主导内核与板级数据路径协同设计。<br>
◆ 设计INT16 SCR加速器，在25.42 ms内保持DSAC*定位精度，解决SCR姿态敏感带来的边缘部署难题。<br>
◆ 设计位精确定点有序3DGS渲染器，将alpha透射率改写为log-sum-exp递推，并剔除可证明无用的流式高斯。<br>
◆ 全部延迟、功耗和质量结果均板级实测，实现相对Jetson Orin NX每瓦性能1.9至5.7倍提升，功耗约四分之一。<br>
渲染质量上，Cambridge达34.11 dB高于ACEsplat的33.20 dB，RealEstate10K达27.84 dB高于26.11 dB，十个Wayspots场景均达目标。<br>
其端上训练可达ACEsplat级质量，但时间和能耗仍不及GPU，指明未来训练加速器的边界。</details></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31321">MVLoMa: Multi-View Local Feature Matching with Any Geometry Foundation Model</a><details><summary>摘要</summary>MVLoMa将局部特征匹配从图像对扩展到由中心图像和多个邻域构成的稀疏星图，用单次前向完成中心图与所有邻居的匹配，避免逐边重复计算并利用多视图互补几何证据。<br>
◆ 使用冻结的多视图几何基础模型联合描述星图内所有图像，并把跨视图几何上下文注入局部描述子。<br>
◆ 设计每视图自注意力和双向中心—邻域交叉注意力，在一次前向中联合匹配中心图与所有邻居。<br>
◆ 仅从深度有效且相互可见的稠密warp生成正对应，并显式惩罚违反对极几何的高置信匹配，同时支持DA3、π^3、VGGT、VGGT-Ω等冻结几何编码器。<br>
在HyperSim、ScanNet++、Mip-NeRF 360和Tanks and Temples的25视图星图上，该方法在三个阈值下取得最佳宏平均相对位姿AUC（58.65/85.41/90.99），匹配速度比顺序评估24条中心—邻域边快2.20倍。<br>
受控消融进一步分离了几何感知描述子、可见性过滤、几何负监督和联合多视图推理的贡献。</details></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28190">CrossFit-GS: Out-of-Fold Pose Estimation for COLMAP-Free 3D Gaussian Splatting</a><details><summary>摘要</summary>CrossFit-GS提出一种延迟提交的渐进式无位姿3DGS框架，可在无COLMAP/SfM条件下从无位姿图像序列直接重建场景。<br>
◆将输入序列划分为交错子集并维护两个互补子图，使候选位姿在从未用目标帧优化过的冻结对侧子图上交叉细化，从而获得独立几何参考。<br>
◆引入棋盘验证和空间覆盖保障机制，拒绝不可靠位姿更新，仅将验证通过的位姿提交到所属子图，以打断畸变地图误差自增强循环。<br>
◆在轨迹精炼后丢弃中间子图，并利用固定的精炼位姿从头训练最终全局表示，避免中间误差残留。<br>
实验表明该方法在多个基准上显著降低累计轨迹漂移，并稳定提升相机位姿估计与新视角合成性能。</details></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.21090">RoboCloth: A Large-Scale Real Cloth Material Dataset for Neural Reflectance Reconstruction</a><details><summary>摘要</summary>RoboCloth提出了一个大规模真实布料材质数据集，包含500种布料在机器人控制相机与光照下采集的约580张HDR帧，覆盖广视角-光照半球。数据经SfM细化相机位姿并对齐机器人坐标系，提供每材质稀疏几何和结构化逐点反射观测，可直接用于神经材质训练。论文设计两阶段神经重建流程，先训练共享MLP解码器学习布料材质先验，再冻结解码器并为目标材质拟合2048x2048密集潜纹理。在自留出材料和UBO2014基准上，该方法优于现有测量反射数据集训练的解码器及解析PBR拟合，并能迁移到未见采集系统。数据集、标定文件、观测张量和训练测试划分以CC BY 4.0在Hugging Face Hub发布。<br>
◆构建了机器人控制采集的大规模真实布料反射数据集，覆盖丰富视角-光照条件并提供标定与结构化观测。<br>
◆提出两阶段神经材质重建方法，利用数据先验实现密集潜纹理拟合和跨采集系统迁移。</details></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23829">Ionic switching between supermagnetic states</a><details><summary>摘要</summary>论文首次展示利用室温锂离子传输，在不重新合成、不持续外部刺激下实现超铁磁态与超自旋玻璃态的可逆磁离子切换并可保持。<br>
◆ 提出通过NiO不完全锂化生成纳米Ni和Li2O，实现两种超磁态相互转化的新机制。<br>
◆ 揭示锂化形成碎片化纳米Ni网络增强偶极相互作用，稳定超铁磁态并提升室温磁矩与记忆。<br>
◆ 发现脱锂部分再生NiO驱动超自旋玻璃态，获得更高低温矫顽力和更尖锐温度选择性记忆，且多轮循环可逆。<br>
该工作建立了超磁态可逆切换的通用框架，为磁离子器件设计提供新思路。</details></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19993">Why 3D Reconstruction Breaks Down on Under-Ice AUV Video, and How to Predict It</a><details><summary>摘要</summary>本文系统检验冰下AUV视频三维重建不准是方法缺陷还是采集系统固有限制，并在同一段南极Icefin/Kamb冰流视频上测试经典特征匹配SfM、可微分光度splatting、体深度融合和无位姿前馈基础模型四类方法。四类方法均失败，分别呈现近乎无配准、光度指标健康但几何破碎、持续覆盖伪影和跨块尺度不稳定，且都可归因于相机基线相对场景深度过小的同一采集机制。作者据此提出快速检测系统，能在几分钟内标记此类失败，避免数小时无效计算。<br>
◆ 首次统一评测四类代表性重建范式，揭示冰下AUV视频的共性失败与不同失效模式。<br>
◆ 将失败根源归因于小相机基线-场景深度比这一采集条件，而非单一算法缺陷。<br>
◆ 提出分钟级失败预警检测系统，显著减少无效算力消耗。</details></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.19097">Benchmarking 3D Reconstruction for Under-Ice Robotic Perception in Arctic Environments</a><details><summary>摘要</summary>本文针对北极冰下机器人感知，提出一个基于视觉的冰下三维重建基准，以弥补多波束声纳缺乏光谱和高分辨率纹理信息、难以刻画冰底精细形态的不足。它利用MOSAiC航次的真实数据和Unreal Engine水下机器人模拟器的合成数据，连接声纳大尺度几何与视觉纹理及光学信息。<br>
◆ 构建真实与合成结合的冰下视觉三维重建数据与评测基准，覆盖北极冰下复杂环境。<br>
◆ 在稀疏视觉特征和退化传感条件下，系统评估Structure-from-Motion与单目深度估计两类方法。<br>
◆ 提出通过跨模态配准到向上多波束声纳的定量评价框架，实现视觉重建与声学几何参考的客观比较。</details></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.15157">RootSLAM: Square Root Bundle Adjustment for Visual-Inertial SLAM</a><details><summary>摘要</summary>RootSLAM是一个基于Basalt构建的多相机视觉惯性SLAM系统，在保持与当前最优方法相当精度的同时，最高可实现20倍加速。它面向资源受限环境，解决了高精度SLAM计算需求大的部署瓶颈。<br>
◆ 将Structure from Motion中的平方根光束法平差引入多相机视觉惯性SLAM，拓展了其适用场景。<br>
◆ 借助系统位姿图对平方根BA进行新重构，使全局优化器能以单精度浮点运行，性能提升一倍。<br>
◆ 提供详尽基准与消融实验，并开源地图管理、回环检测、位姿图优化和全局建图等完整实现。</details></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.14090">When pose graphs are not enough: a failure analysis of pose-graph-based camera estimation for Gaussian splatting</a><details><summary>摘要</summary>本文面向房产高斯泼溅孪生中无人机固定航拍采集，构建专用PGO相机估计系统，检验仅优化位姿能否达到BA精度。<br>
◆ 首次系统性地开展基于位姿图的相机估计用于Gaussian splatting的失败分析，而非提出通用SfM工具。<br>
◆ 构建面向密集重叠、GPS与时间标签的专用PGO系统，并在速度上超越COLMAP。<br>
◆ 发现仅位姿优化虽快，却始终无法在估计质量上超过BA或COLMAP。<br>
◆ 揭示失败源于手工权重、贪婪合并、噪声GPS，以及SE(3)无尺度自由度和两视图边缺少多视图点耦合两个固有缺陷。<br>
◆ 指出可行设计必须引入Sim(3)约束、绝对GPS先验、保留结构和不确定性感知加权。</details></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12394">Inflow-driven galaxy evolution - II: A hierarchy in the scaling relations of star-forming galaxies</a><details><summary>摘要</summary>本文用理想与宇宙学气体流模型统一建模重子循环，解释恒星形成星系三个核心标度关系及其高维关联如何从同一框架涌现。<br>
◆ 提出三个标度关系的层级结构：SFMS、气体与恒星质量比、质量金属度关系依次叠加，每一步引入新的散射来源。<br>
◆ 发现SFMS及其散射主要由宿主晕形成时间决定，仅弱依赖恒星形成效率和质量加载因子。<br>
◆ 证明气体与恒星质量比源于sSFR与恒星形成效率之比并继承其散射，MZR进一步由该比值与质量加载因子决定，相对贡献随星系处于入流驱动或平衡态而变。<br>
◆ 该层级自然导出恒星形成基本面、基本金属度关系及其气体对应，以及各关系与星系尺度的相关性，尺度通过恒星形成定律追踪恒星形成效率。<br>
◆ 提供单一框架将恒星形成星系的观测量与底层重子循环联系起来。</details></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07788">Image-Space Refraction Correction for Underwater 3D Reconstruction: Warping Flat-Port Views into Pinhole Perspective</a><details><summary>摘要</summary>本文面向平口防水壳消费级相机在水下三维重建中因界面折射产生碗状变形、破坏度量精度的问题，提出图像空间物理折射校正。该方法在重建前将平口视角图像校正为针孔透视，属于下游无关的预处理，可直接接入现有重建与SLAM算法。<br>
◆ 创新性地将折射畸变通过光线追踪仿真建模，并在图像空间进行物理校正，而非依赖特定后端。<br>
◆ 把平口防水壳视图映射为理想针孔透视，从而在重建前消除主导折射畸变和碗状变形。<br>
◆ 在两组真实水下数据上验证，相比传统和折射SfM能去除变形、配准更多帧并保持低重投影误差。<br>
◆ 校正可泛化到多种三维重建和VSLAM后端，展示了对下游视觉管线的广泛适用性。</details></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.05939">Structural Foundations of Nonlinear Systems with Unknown Inputs: The UID-Induced Normal Form and Minimal-Sensing Structure-from-Motion</a><details><summary>摘要</summary>本文首次为未知输入驱动的非线性系统状态估计给出了通用结构解，并提出UID诱导规范形。<br>
◆ 证明任意此类系统都可等价表示为UID诱导规范形，从而统一刻画未知输入对可观测动态的影响。<br>
◆ 将未知输入信息分解为与可观测动态结构解耦的方向，以及完全表征其可观测影响的分量。<br>
◆ 无需未知输入的模型或随机假设，即可统一实现未知输入解耦与重构。<br>
◆ 应用于此前未探索的最小Structure-from-Motion配置，仅用三个点特征和单轴陀螺仪实现递推状态估计。<br>
◆ 可恢复三维结构与相机运动至未知全局尺度，并通过真实数据验证该最小传感配置的可行性。</details></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05310">Transferable Adversarial Robustness for Speech Foundation Models via Hierarchical Stabilization</a> · <a href="https://github.com/arefmousavi/hierarchical-robust-sfm">代码</a><details><summary>摘要</summary>本文提出一种面向冻结语音基础模型的可迁移对抗鲁棒性学习框架，无需在未来下游任务上生成对抗样本或微调骨干。<br>
◆ 将鲁棒性建模为冻结骨干表示稳定性与线性分类器决策边界间隔之间的交互，以此指导鲁棒化设计。<br>
◆ 提出层次稳定化，在多个隐藏层稳定表示而非仅最后一层，同时保持干净任务所需的表示。<br>
◆ 在干净适配选定层融合后固定该融合，仅扩大分类器间隔，实现无需下游对抗样本的轻量鲁棒精炼。<br>
在Wav2Vec2、HuBERT和WavLM Large上四个任务、30 dB自适应攻击下，12个骨干任务组合的鲁棒准确率平均提升46.4个百分点。<br>
间隔精炼再提升4.0个百分点鲁棒准确率，仅损失1.1个百分点干净准确率，表明鲁棒性可在任务未知前学习并迁移。</details></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.01098">MVDG: Efficient Multi-view 3D Disambiguation on Unconstrained Real-World Images</a><details><summary>摘要</summary>MVDG针对真实场景中视觉相似3D表面的“幻影匹配”问题，提出基于3D基础模型VGGT的多视图3D消歧框架，可联合推理任意数量视图并单次编码解码，突破传统成对分类器的多视角上下文限制与O(n^2)推理瓶颈。<br>
◆ 利用3D感知多视图特征替代成对比较，实现可扩展的多视角上下文推理，显著提升下游SfM效率。<br>
◆ 发现直接微调VGGT在噪声监督下不稳定，受Doppelgangers标签模糊启发，从AerialMegaDepth构建伪成对训练集，并通过采样子集微调获得稳定优化和跨场景泛化。<br>
◆ 针对完整SfM评估昂贵的问题，提出用伪成对数据集高效验证，并建立常规SfM指标与伪成对分类准确率之间的预测关系。<br>
实验表明，MVDG在成对准确率相当的同时，提高了SfM精度和推理速度。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-09">2026-09 · 27 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 27 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39627">Introduction to Computer Vision</a><p>本书以代码优先方式系统介绍计算机视觉，覆盖经典二维图像处理、经典三维视觉与深度学习三大部分，共44个短章。<br>
◆ 采用从第一性原理逐章构建的代码优先教学法，让读者同时理解数学与真实数据上的具体行为。<br>
◆ 将经典二维处理、三维视觉和现代深度学习完整串联，覆盖卷积、特征、光流、立体、相机标定、SfM及CNN、检测与分割等。<br>
◆ 每个技术均用Python和NumPy或PyTorch直接实现，并与OpenCV或PyTorch库函数数值核对，强调可验证与可复现。<br>
◆ 借助AI辅助从开放课程笔记提炼材料，把大量工作代码压缩为简洁数学阐述，同时保留验证结果。<br>
本书可作为学生与从业者理解计算机视觉算法及其Python实现的自包含参考。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.18737">Geometry beneath the Waves: Dense Priors for Sparse-View Underwater 3D Gaussian Splatting</a><p>本文面向稀疏视角水下3D重建中散射、吸收和悬浮颗粒造成的特征与几何退化问题，提出利用领域自适应前馈几何先验增强3D高斯泼溅的框架。<br>
◆ 采用LoRA与教师—学生蒸馏适配VGGT，在合成退化水下图像上训练并保留干净几何监督，从而在不修改预训练预测头的前提下提升对水下外观畸变的鲁棒性。<br>
◆ 将预测的密集几何初始化中间3DGS表示，生成几何引导伪视角以增加视角重叠并强化特征轨迹，进而服务于后续RUSplatting优化。<br>
在SeaThru-NeRF上，该方法将RUSplatting的PSNR从24.37提升至27.11 dB，SSIM从0.7611提升至0.8634。<br>
在Submerged3D上，该方法取得最佳平均PSNR和LPIPS，验证了领域自适应几何先验对稀疏视角水下重建的有效性。<br>
总体而言，其核心贡献是把前馈几何基础模型的水下适配与密集先验驱动的3DGS流程结合，实现更稳健的稀疏视角水下三维重建与视角合成。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38525">Beyond Monoscopic Viewing: A Study on 3D Gaussian Splatting Quality in VR</a><p>本文在VR头显中立体渲染并评估3DGS重建，系统检验单目与立体观看下的感知质量差异。<br>
◆首次在HMD立体观看条件下复现3DGS在VR中的实际呈现，揭示有限视角捕获导致的局部漂浮物和错位结构在立体下更显著。<br>
◆设计受控实验仅替换初始化覆盖，比较SfM基线与SfM结合VGGT稠密网络的联合初始化，并固定其他训练因素以隔离初始化影响。<br>
◆通过用户研究量化单目与立体偏好，发现一致重建偏好由单目58.4%升至立体78.2%，且所有参与者一致。<br>
◆检验PSNR、SSIM、LPIPS及iSQoe、StereoQA等指标，发现它们仅显示微小差异且无法惩罚立体下显著伪影。<br>
结论表明单目评估和标准图像质量指标会显著低估VR中3DGS的感知伪影，立体评估对VR中的3DGS质量评价不可或缺。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36969">Prior-Driven Enhancements in 3D Gaussian Splatting: Normals and Depths Regularization</a><p>本文针对3DGS依赖SfM稀疏点云与视角相关属性、在复杂场景中易出现几何不准和视觉伪影的问题，提出引入几何先验的正则化优化方法。<br>
◆ 将表面法线先验融入优化，通过使高斯协方差与局部表面结构对齐，提升几何一致性。<br>
◆ 利用稠密深度先验并结合SfM初始点，增强逐像素深度估计，提高深度精度并减少歧义。<br>
该方法能更稳健地处理多样复杂真实场景，减少视觉扭曲并提升重建质量。<br>
作者在街景和高反射等挑战数据集及多个SfM流程上验证，显示良好环境兼容性与鲁棒性。<br>
实验表明该方法提升几何精度和视觉质量，为复杂环境实时3D场景渲染提供可靠方案。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.36374">OTT3R: Multi-View 3D Reconstruction and Fast Dataset Generation at 1% Compute</a> · <a href="https://github.com/TheFourthKaramazov/OTT3R">代码</a><p>OTT3R提出面向多视图3D重建与快速数据集生成的知识蒸馏框架，在仅2块GPU的单工作站上实现低成本训练与部署。<br>
◆ 将959M参数的π³蒸馏为102M学生模型，实现9.4倍压缩、最高7倍推理加速，训练计算仅为VGGT的1.6%。<br>
◆ 集成伪标签管线可替代COLMAP，高通量生成逐像素点图和SE(3)相机位姿，667K图像仅用两块消费级GPU 3.5小时，并在所有测试序列成功，包括COLMAP失败案例。<br>
◆ 通用学生模型在分布内单目深度上与教师持平，零样本在7-Scenes和DTU completion上优于COLMAP，但在分布外多视图几何上仍不能替代教师。<br>
◆ 领域专用学生仅以0.2%计算量进行专业化，即在7-Scenes上比COLMAP准4倍、吞吐高980倍，并接近教师completion。<br>
代码已开源，便于复现与后续研究。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35612">Remote Sensing Sparse-View 3D Gaussian Splatting via Depth Image-Based Rendering</a> · <a href="https://github.com/kanehub/DIBR-GS">代码</a><p>本文提出DIBR-GS，一种利用深度图像渲染生成伪视图、为稀疏观测遥感新视图合成提供跨视图一致性监督的神经高斯泼溅框架。<br>
◆ 利用DIBR生成伪视图，构建跨视图一致性监督，缓解稀疏观测下的几何约束不足问题。<br>
◆ 将单目深度先验与稀疏SfM重建对齐以构建可靠几何初始化，并把跨视图外观先验融入神经高斯表示。<br>
◆ 设计渐进式DIBR伪视图监督策略，为弱观测区域补充几何与外观约束，促进更完整重建。<br>
◆ 提出高度约束锚点增长策略，抑制不合理的高斯扩展。<br>
实验表明，仅用3个输入视图时该方法优于现有方法，PSNR提升6.83 dB，SSIM相对提升14%，LPIPS相对提升60%，并保持有竞争力的计算效率。</p></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2609.32455">QuacamFM: Quaternion-Constrained Flow Matching for Camera Pose Estimation</a><p>论文针对稀疏多视角相机位姿估计中几何约束不足、旋转不确定性难以建模的问题，提出QuacamFM。其核心思想是在生成式相机位姿估计中显式保持单位四元数约束，而不是把旋转当作无约束4D向量处理。<br>
◆ 提出四元数约束流匹配框架，使整个生成轨迹始终位于单位四元数流形上。<br>
◆ 设计基于球面线性插值的四元数流最优传输，获得更平滑、更优的生成轨迹。<br>
在CO3Dv2上，QuacamFM的相机位姿精度超过扩散模型和经典SfM方法。消融实验表明，它优于把标准流匹配直接用于4D四元数向量的做法。该方法还展现出跨数据集和野外样本的良好泛化能力。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30865">Reliability-Regulated Trajectory Optimization for Progressive COLMAP-Free 3D Gaussian Splatting</a> · <a href="https://github.com/Zijian1026/RRTO-CF3DGS">代码</a><p>本文针对无COLMAP渐进式3DGS中相机位姿跟踪易误差累积、早期偏差会污染后续初始化并永久固化的问题，提出可靠性调节的轨迹优化框架。<br>
◆ 构建自监督双向循环一致性机制，统一调节渐进相机轨迹估计，无需外部神经先验或离线预处理。<br>
◆ 在前向运动传播中，利用在线可靠性信号自适应门控刚性运动一阶运动学热启动，为后续成对配准提供方向先验并拦截不可信转换。<br>
◆ 在回溯轨迹校正中，用同一可靠性信号动态加权滑动窗口内相邻位姿的相对一致性约束，回溯整合并抑制渐进漂移。<br>
该框架通过统一可靠性调节器同时管理前瞻初始化和回溯校正，实现自包含的鲁棒轨迹优化。<br>
在Tanks and Temples和CO3D-V2上，方法显著提升相机轨迹精度与新视图渲染质量，优于现有无位姿基线。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28061">AstraLOD3: Zero-shot multimodal agentic reconstruction of LOD3 building models</a><p>本文提出AstraLOD3，探索通用多模态基础模型Astra在有限自主智能体框架下零样本重建LOD3建筑模型。<br>
◆ 将LOD3重建从固定专用流程重构为受约束的智能体过程，由Astra动态选择并执行Python与Blender程序。<br>
◆ 融合多视图图像、标定相机、过滤稀疏SfM点云和自然语言重建规范，实现多模态证据驱动的零样本重建。<br>
◆ 在35次运行含24栋基准建筑中取得平均FRDS 0.9647，几何一致性可与以往专用方法相媲美。<br>
◆ 通过受控消融揭示重建引导、证据模态、模型配置及运行随机性对结果的影响。<br>
未来将研究自适应细化、用户引导修正、任务特化及损伤感知重建。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24708">SPARSER: Sparse Variable Projection by Exploiting Separable Structure in Robotic Perception</a><p>论文提出SPARSER，一个面向机器人感知中规范对称非线性最小二乘问题的变量投影框架，联合利用可分离性与稀疏性，突破标准VarPro在全局平移旋转不变性下的限制。<br>
它通过解析消去线性变量（如视觉路标）实现降维，同时保留位姿等非线性变量，并可接入迭代NLS求解器。<br>
◆ 构造无矩阵Schur补算子，高效评估降维后的代价、梯度和Hessian向量乘积，避免显式构造大规模矩阵。<br>
◆ 刻画适用问题类别，识别可进一步解析简化的常见情形，并证明IRLS鲁棒代价仍能保留大部分可利用结构。<br>
◆ 在SLAM、SNL、SfM合成与真实基准上，CPU和GPU平均提速5至7倍，个别数据集超过40倍；在多机器人SLAM抗离群值场景中，鲁棒变体比先进GNC求解器快2至16倍。<br>
◆ 开源C++代码与全部数据集，推动变量投影在机器人感知中的实用化。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20589">RawSLAM: Online HDR Gaussian SLAM from Linear Radiance</a><p>RawSLAM是首个在线高斯SLAM框架，可直接在单曝光16位线性HDR图像上跟踪与建图，解决LDR输入在极端光照下漂移以及离线HDR流程依赖SfM、难适应大帧间运动的问题。<br>
◆ 提出架构无关的HDR高斯泼溅模块，用无MLP的对数参数化表示高斯颜色特征。<br>
◆ 引入Reinhard范围压缩光度目标。<br>
◆ 采用结构引导空间梯度加权，增强HDR跟踪与重建鲁棒性。<br>
这些组件使方法在轨迹和重建精度上优于直接HDR适配的MonoGS，并可原生渲染线性场景辐射；同一公式用于8位输入时约将MonoGS基线误差减半，且HDR高斯模块可迁移到SplaTAM、Gaussian SLAM和DROID-W，消除挑战光照下的跟踪失败。<br>
作者还发布RawSLAM数据集，含10个真实室内序列的16位RAW图像、对齐深度、IMU和OptiTrack位姿，代码与数据集将公开。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.20875">Cross-Lingual Parkinson&#x27;s Disease Severity Assessment Using Pre-trained Speech Embeddings: A Multi-Class Evaluation</a><p>本文针对语音基础模型在帕金森病严重程度跨语言多类评估中泛化性不足、标注数据有限且缺乏可解释性的问题，选取四个开源语音基础模型，在三个数据集上开展零样本与k-shot跨语言多类严重程度评估，并分析数据属性、预处理和适应策略的影响。<br>
◆ 系统评估四类开源预训练语音嵌入在跨语言帕金森病严重程度多类分类中的迁移能力，填补该场景下多类跨语言评估的空白。<br>
◆ 构建覆盖三个数据集、零样本与k-shot设置的跨语言多类评估框架，并揭示性能对数据集属性、预处理和适应策略高度敏感。<br>
◆ 发现预训练语音嵌入可实现有意义的跨语言迁移，同时将误分类归因于说话人差异和非典型语音模式，强调更鲁棒的特征建模与可解释性对临床可靠洞见的重要性。<br>
总体而言，该研究证明跨语言PD严重程度评估具有可行性，但稳健临床应用仍需进一步改进特征提取、模型适应与可解释方法。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19236">RAUL: Reference-Assisted Ureteroscopy Localization for Skill Assessment</a><p>论文针对输尿管镜手术缺乏客观导航技能量化指标的问题，提出仅用视频的参考辅助重建框架RAUL。它先由高质量参考探索视频生成参考重建，再将后续探索视频定位到该参考，从而恢复输尿管镜轨迹。<br>
◆ 首次实现无需外部追踪传感器的纯视频输尿管镜轨迹恢复，用于技能评估。<br>
◆ 提出参考辅助定位框架，将帧级定位覆盖率从50.5±14.9%提升至86.1±7.2%，平均平移误差仅0.5±0.1毫米。<br>
◆ 从体模轨迹中导出导航指标，可显著区分高、低经验住院医师。<br>
结论表明RAUL支持可扩展的自动化输尿管镜导航技能评估。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14956">CAL-MOS: Bridging Layers with Adapters for Robust MOS Prediction Across Speech Foundation Models</a><p>本文系统评测十种语音基础模型在四个MOS数据集上的层深选择与多层融合问题，覆盖全量微调、冻结编码器最后一层探测和朴素跨层加权聚合三种策略。实验发现最佳层强依赖骨干与数据集，朴素加权融合跨设置不稳定。为此作者提出CAL-MOS，在池化前用逐层适配器校准各层表征，以增强多层融合鲁棒性。<br>
◆ 首次跨十种SFM与四个MOS数据集系统揭示MOS预测最佳层的不确定性及朴素融合的不稳定性。<br>
◆ 提出逐层适配器校准聚合，将层间信息先校准再池化，提升跨骨干和跨数据集的融合可靠性。<br>
◆ 在保持骨干冻结的同时缩小与全量微调的差距，为高效鲁棒MOS预测提供新方案。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.04718">HiSfM: Disambiguating Structure-from-Motion via Scaffold-Anchored Hierarchical Reconstruction</a> · <a href="https://github.com/3dv-casia/HiSfM">代码</a><p>HiSfM提出了一种面向视觉模糊场景的分层粗到细SfM框架，通过构建稳定的脚手架锚点，在显著提升鲁棒性的同时大幅降低计算开销。<br>
◆ 利用几何启发式规则生成强局部社区，有效聚合冗余图像并减少无效约束。<br>
◆ 使用边不相交生成树（EDST）连接社区，形成紧凑且强壮的骨架，并通过双视图消歧器验证骨架边，以排除歧义匹配。<br>
◆ 在验证后的骨架上重建稳定脚手架作为场景锚点，再高效注册剩余图像并完成三角化，兼顾全局一致性与细粒度补全。<br>
实验表明，该方法在歧义聚焦基准和通用数据集上能避免歧义引发的重建失败，相比已有方法显著缩短运行时间，同时比激进稀疏化方法获得更高的重建完整性。</p></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.13903">SkyAnchor: Updating Metric-scale Aerial 3D Gaussian Scenes from Unposed Ground-View Sequences</a><p>本文研究如何用新采集、无位姿且未知全局尺度的地面序列更新已有航空3D高斯场景，核心思路是把已有航空SfM与3DGS当作固定支架，而非从头联合重建航空和地面影像。<br>
◆提出基于几何验证航空支撑的短帧组定位，生成稀疏锚点位姿，缓解单图跨视角定位脆弱问题。<br>
◆通过锚点约束子图并固定前后锚点进行增量配准与光束法平差，恢复完整地面轨迹，抑制长轨迹漂移。<br>
◆在保持航空视角的前提下插入过滤后的地面高斯，并进行轻量联合优化，实现街景外观更新且不破坏原航空渲染。<br>
在七个真实航空—地面场景上，方法获得准确的米制地面轨迹，并在航空与地面视角均取得强渲染质量。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12682">NOVA-GS: Noise-Aware View-Consistent Gaussian Splatting for Low-Light Novel View Synthesis</a> · <a href="https://shaurya2524.github.io/nova-gs/">代码</a><p>本文提出NOVA-GS，一种面向低光新视角合成的噪声感知统一3D高斯泼溅框架，将增强、去噪与几何优化整合于单流程，并利用VGGT前馈估计直接从退化输入获得稳健相机位姿与几何，无需SfM。<br>
◆ 结构感知增强模块进行曝光校正，提升低光图像可见性并保持结构信息。<br>
◆ 自监督盲点掩码去噪模块提供伪监督，在无干净标签下抑制传感器噪声。<br>
◆ 一致性驱动高斯泼溅优化强制跨视角几何相干，稳定重建与新视角合成。<br>
◆ 噪声引导球谐正则抑制噪声区域中视角相关伪影，改善光照与颜色一致性。<br>
实验表明该方法在多种真实低光数据集上提升几何保真度、颜色一致性和鲁棒性，且无需配对监督或良好光照参考。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.11766">Visual-SLAM for the detection of hidden tomatoes in greenhouses by Hierarchical Localization and GLOMAP for robotized harvesting</a><p>本文提出一种用于温室番茄机器人采摘的低成本单目Visual-SLAM系统，并在Agroconnect实验温室真实番茄串上验证。<br>
◆ 用单目相机替代LiDAR和立体相机，显著降低温室作物监测与建图成本。<br>
◆ 将Hierarchical Localization与基于Structure-From-Motion的GLOMAP结合，实现从图像采集到三维作物地图的完整流程。<br>
◆ 采用粗到精的层次定位策略，先全局检索生成位置假设，再在候选区域融合局部特征。<br>
◆ 能正确识别被遮挡、经典视觉难以触及的番茄簇，并重建其三维模型。<br>
重建结果通过人工真值测量果实尺寸、质心位置和朝向，确认了几何精度，为后续生长分析与农业管理优化奠定基础。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.09491">Learning Global Camera Poses from Noisy View-Graphs for Structure from Motion</a><p>本文提出一种基于可学习视图图聚合的深度全局SfM框架，用于从含噪视图图中估计全局一致相机位姿。<br>
◆ 采用置换等变、边条件图神经网络，以噪声相对位姿为输入直接输出全局相机外参。<br>
◆ 训练无需真值监督，仅依赖相对位姿一致性目标，降低对标注数据的依赖。<br>
◆ 网络输出后接三维点三角化和鲁棒光束法平差，形成完整全局SfM流程。<br>
◆ 方法高效、可扩展至千张以上图像，并对视图图密度具有鲁棒性。<br>
在MegaDepth、1DSfM、Strecha和BlendedMVS上，其旋转和平移精度优于以轨迹为中心的深度方法，能配准更多图像，并与先进经典流程竞争且速度更快。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.13263">Multi-View Structure-from-Motion Enables Oriented Projective Shape Analysis in Three Dimensions</a><p>本文针对经典投影形状分析仅能由单立体像对重建、方向信息可能翻转的问题，利用多视图SfM捆绑调整仅确定到保向投影变换的性质，实现三维有向投影形状分析。<br>
◆ 首次在三维中开展有向投影形状（OPS）分析，并计算外蕴总方差指数与进行统计推断。<br>
◆ 使用Agisoft Metashape Professional 2.3.0对三立方体对象构建8个SfM重建，并通过复现原立体构造验证实现。<br>
◆ 发现SfM数据高集中时OPS指数渐近为PS指数的一半，这是集中度导致的结构性结果而非对象属性。<br>
◆ 对q=14个非框架地标的蓝图假设均未被拒绝，且SfM重建比立体重建约集中26倍，显著提升重建精度。<br>
◆ 通过样本量、照片数量和框架排序分析，支持上述结论的稳健性。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.05210">BLASt3R: Bundle Adjustment of Any Image Set with Multi-View Matching and Monocular Priors</a><p>该论文提出BLASt3R，一种正则化束调整框架，统一处理在线VSLAM与离线无序图像集重建，无需切换系统或调整超参数。核心在于利用快速多视图匹配器获取跨视图对应关系，并结合单目深度先验进行初始化和约束优化。<br>
◆提出统一的正则化BA框架，将传统几何优化与学习式先验结合，同时支持标定和未标定场景。<br>
◆设计快速的多视图匹配策略，显著降低稠密对应估计的计算成本，满足在线实时性要求。<br>
◆利用单目先验作为正则化项，提高初始化鲁棒性并约束无纹理或弱几何区域的漂移。<br>
◆实验显示本方法在VSLAM中无需内参标定即可超越此前所有需标定的方法，在精度与速度上取得更优折中。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2608.29733">XDG: Accelerated Visual Disambiguation</a> · <a href="https://github.com/xtcpete/xdg">代码</a><p>这篇论文针对三维重建中视觉混淆（doppelganger问题）导致误匹配的挑战，提出了高效的视觉消歧模型XDG。作者指出，已有方法在基础模型顶部叠加沉重的Transformer分类器代价高昂，而3D基础模型本身已具备跨视角几何推理能力，因此应直接利用骨干网络表征。<br>
◆ 创新点1：基于Depth Anything 3这一3D基础模型进行微调，而非在其上重新学习成对推理逻辑，从而避免使用重型解码器。<br>
◆ 创新点2：采用轻量级LoRA适配器对基础模型进行参数高效微调，显著降低计算开销。<br>
◆ 创新点3：创新性地将基础模型中的相机令牌重新用作紧凑的成对分类令牌，配合小型MLP头即可预测图像对是否观测同一三维表面。<br>
实验结果表明，XDG在成对消歧和重建基准上与当前最优方法性能相当，同时推理速度提升超过3倍，在包含数千张图像的LaMAR场景中可节省超过10小时的消歧处理时间，展现了出色的精度-效率权衡，具备大规模SfM应用潜力。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02798">AutoCompass: Accurate Visual Localization on Public Maps by Learning from Weak Labels</a><p>AutoCompass提出了一种针对神经地图匹配器的新型监督训练方法,旨在解决训练数据中绝对位姿标签存在的噪声问题。该方法在多个驾驶和第一人称视角基准测试中均显著优于依赖高精度绝对位姿标签的传统训练方案。<br>
◆ 不需要显式的朝向标签:仅使用原始GPS位置标签进行训练,模型便能自动学习预测准确的朝向,证明了朝向监督的冗余性。<br>
◆ 引入位置容差区域机制:在原始GPS坐标周围定义合理的容差范围,有效提升了模型的位置定位精度。<br>
◆ 融合相对位姿作为更可靠的监督信号:当数据中存在通过SLAM或SfM获得的图像间相对位姿时,将其纳入训练,可提供比绝对位姿更精确的学习监督。<br>
◆ 整体框架降低了对高质量标注数据的依赖,使得在噪声较大或标注不精确的大规模地理参考图像数据集上训练高性能地图匹配模型成为可能。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02717">MV-dVRK: A Multi-Viewpoint Benchmark for Spatial Surgical Perception</a><p>◆ 提出MV-dVRK，首个结合多组曝光同步立体视角、精确表面几何与相机位姿的离体手术数据集。<br>
◆ 构建静态子集，提供经工业3D扫描仪验证的密集SfM参考几何、真值相机位姿及稀疏视角测试集。<br>
◆ 引入十段动态手术序列，覆盖不同任务、运动学复杂度与组织形变，支撑多视角手术感知研究。<br>
◆ 系统评测零样本单目、立体、多立体和多视角三维重建方法随视角数量增加的表现。<br>
◆ 发现双内窥镜下多立体重建覆盖率最高，第三视角时优化式多视角方法最佳，1毫米容差内覆盖67%真值表面并恢复高精度相对位姿。<br>
◆ 对比显示前馈基础模型同场景仅覆盖43%真值表面，凸显专用优化与多视角数据的价值。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02378">Inside-out growth and the kiloparsec-scale star formation main sequence for low-surface-brightness disk galaxies in MaNGA</a><p>本文从MaNGA中按中心表面亮度阈值μ0(g)=22.0 mag arcsec^-2选出38个晚型、正面、盘主导的低表面亮度星系和216个高表面亮度星系，利用pipe3D恒星形成区图研究整体与分辨恒星形成主序及Σ*、ΣSFR、ΣsSFR径向轮廓。<br>
◆ 系统比较LSBG与HSBG的kpc尺度rSFMS，发现二者与全样本遵循同一整体和分辨SFMS，且μ0不影响SFMS与rSFMS斜率。<br>
◆ 揭示LSBG的ΣSFR梯度极平（约-0.1至-0.2），说明其全盘恒星形成近乎均匀。<br>
◆ 由正的ΣsSFR梯度发现LSBG呈“由内向外”增长。<br>
◆ 证明SFMS在千秒差距尺度仍成立，恒星形成活动受局部事件调控，并指出不同激发源处理会改变斜率，仅用恒星形成区更可取。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.01899">TAPVid-MV: A Benchmark for Tracking Any Point in 3D Across Multiple Views</a><p>本文提出了TAPVid-MV，这是首个针对多视角同步视频中长期3D点跟踪任务的基准，填补了现有基准仅支持单视频或静态多相机系统的空白。该基准包含284个序列、1142路校准相机流以及109769条点轨迹，覆盖室内外、机器人、驾驶、人体动作和合成场景等七个子集。数据构建利用各数据集特有的辅助模态生成轨迹，并通过人工逐条视觉验证，保证了标注质量。实验显示超过30种基线方法均无法接近解决该任务，且现有多视角点跟踪器并未稳定优于单目跟踪器，揭示了领域挑战的难度。通过在同一数据集上联合评估重建与点跟踪，该基准能够区分几何恢复误差与点对应误差，并识别出几何恢复是准确3D点跟踪的主要瓶颈。<br>
◆首个支持相机运动下多视角长期3D点跟踪的基准。<br>
◆联合分析重建与跟踪以定位误差来源。<br>
◆释放的标注可复用于2D/3D跟踪、未来预测和4D重建任务。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.01707">Linking neutral gas inflows and outflows to offsets in the star-forming main sequence and mass-metallicity relation</a><p>本文利用DESI DR2中约6000个有Na I D吸收的恒星形成星系，将中性气体流入/流出与恒星形成主序（SFMS）和质量-金属丰度关系（MZR）的群体偏移直接联系起来。<br>
◆ 首次在大样本中系统比较中性气体流宿主与质量、红移匹配控制样本，揭示气体流与SFMS及MZR散射的统计关联。<br>
◆ 区分慢流入、快流入与流出，发现慢流入宿主sSFR增强0.20-0.30 dex且无金属丰度偏移，暗示入流气体可能已富金属或长期混合。<br>
◆ 流出宿主sSFR增强0.25-0.40 dex且中心金属丰度升高0.04-0.06 dex，位于SFMS上1σ包络，支持反馈调节后续生长。<br>
◆ 快流入宿主SFR增强较弱且金属丰度略低，说明不同流速对应重子循环的不同阶段。<br>
◆ 气体流宿主还呈现Dn4000系统偏移，表明中性气体流通过重子循环贡献于星系尺度关系的散射。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39627">Introduction to Computer Vision</a><details><summary>摘要</summary>本书以代码优先方式系统介绍计算机视觉，覆盖经典二维图像处理、经典三维视觉与深度学习三大部分，共44个短章。<br>
◆ 采用从第一性原理逐章构建的代码优先教学法，让读者同时理解数学与真实数据上的具体行为。<br>
◆ 将经典二维处理、三维视觉和现代深度学习完整串联，覆盖卷积、特征、光流、立体、相机标定、SfM及CNN、检测与分割等。<br>
◆ 每个技术均用Python和NumPy或PyTorch直接实现，并与OpenCV或PyTorch库函数数值核对，强调可验证与可复现。<br>
◆ 借助AI辅助从开放课程笔记提炼材料，把大量工作代码压缩为简洁数学阐述，同时保留验证结果。<br>
本书可作为学生与从业者理解计算机视觉算法及其Python实现的自包含参考。</details></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.18737">Geometry beneath the Waves: Dense Priors for Sparse-View Underwater 3D Gaussian Splatting</a><details><summary>摘要</summary>本文面向稀疏视角水下3D重建中散射、吸收和悬浮颗粒造成的特征与几何退化问题，提出利用领域自适应前馈几何先验增强3D高斯泼溅的框架。<br>
◆ 采用LoRA与教师—学生蒸馏适配VGGT，在合成退化水下图像上训练并保留干净几何监督，从而在不修改预训练预测头的前提下提升对水下外观畸变的鲁棒性。<br>
◆ 将预测的密集几何初始化中间3DGS表示，生成几何引导伪视角以增加视角重叠并强化特征轨迹，进而服务于后续RUSplatting优化。<br>
在SeaThru-NeRF上，该方法将RUSplatting的PSNR从24.37提升至27.11 dB，SSIM从0.7611提升至0.8634。<br>
在Submerged3D上，该方法取得最佳平均PSNR和LPIPS，验证了领域自适应几何先验对稀疏视角水下重建的有效性。<br>
总体而言，其核心贡献是把前馈几何基础模型的水下适配与密集先验驱动的3DGS流程结合，实现更稳健的稀疏视角水下三维重建与视角合成。</details></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38525">Beyond Monoscopic Viewing: A Study on 3D Gaussian Splatting Quality in VR</a><details><summary>摘要</summary>本文在VR头显中立体渲染并评估3DGS重建，系统检验单目与立体观看下的感知质量差异。<br>
◆首次在HMD立体观看条件下复现3DGS在VR中的实际呈现，揭示有限视角捕获导致的局部漂浮物和错位结构在立体下更显著。<br>
◆设计受控实验仅替换初始化覆盖，比较SfM基线与SfM结合VGGT稠密网络的联合初始化，并固定其他训练因素以隔离初始化影响。<br>
◆通过用户研究量化单目与立体偏好，发现一致重建偏好由单目58.4%升至立体78.2%，且所有参与者一致。<br>
◆检验PSNR、SSIM、LPIPS及iSQoe、StereoQA等指标，发现它们仅显示微小差异且无法惩罚立体下显著伪影。<br>
结论表明单目评估和标准图像质量指标会显著低估VR中3DGS的感知伪影，立体评估对VR中的3DGS质量评价不可或缺。</details></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36969">Prior-Driven Enhancements in 3D Gaussian Splatting: Normals and Depths Regularization</a><details><summary>摘要</summary>本文针对3DGS依赖SfM稀疏点云与视角相关属性、在复杂场景中易出现几何不准和视觉伪影的问题，提出引入几何先验的正则化优化方法。<br>
◆ 将表面法线先验融入优化，通过使高斯协方差与局部表面结构对齐，提升几何一致性。<br>
◆ 利用稠密深度先验并结合SfM初始点，增强逐像素深度估计，提高深度精度并减少歧义。<br>
该方法能更稳健地处理多样复杂真实场景，减少视觉扭曲并提升重建质量。<br>
作者在街景和高反射等挑战数据集及多个SfM流程上验证，显示良好环境兼容性与鲁棒性。<br>
实验表明该方法提升几何精度和视觉质量，为复杂环境实时3D场景渲染提供可靠方案。</details></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.36374">OTT3R: Multi-View 3D Reconstruction and Fast Dataset Generation at 1% Compute</a> · <a href="https://github.com/TheFourthKaramazov/OTT3R">代码</a><details><summary>摘要</summary>OTT3R提出面向多视图3D重建与快速数据集生成的知识蒸馏框架，在仅2块GPU的单工作站上实现低成本训练与部署。<br>
◆ 将959M参数的π³蒸馏为102M学生模型，实现9.4倍压缩、最高7倍推理加速，训练计算仅为VGGT的1.6%。<br>
◆ 集成伪标签管线可替代COLMAP，高通量生成逐像素点图和SE(3)相机位姿，667K图像仅用两块消费级GPU 3.5小时，并在所有测试序列成功，包括COLMAP失败案例。<br>
◆ 通用学生模型在分布内单目深度上与教师持平，零样本在7-Scenes和DTU completion上优于COLMAP，但在分布外多视图几何上仍不能替代教师。<br>
◆ 领域专用学生仅以0.2%计算量进行专业化，即在7-Scenes上比COLMAP准4倍、吞吐高980倍，并接近教师completion。<br>
代码已开源，便于复现与后续研究。</details></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35612">Remote Sensing Sparse-View 3D Gaussian Splatting via Depth Image-Based Rendering</a> · <a href="https://github.com/kanehub/DIBR-GS">代码</a><details><summary>摘要</summary>本文提出DIBR-GS，一种利用深度图像渲染生成伪视图、为稀疏观测遥感新视图合成提供跨视图一致性监督的神经高斯泼溅框架。<br>
◆ 利用DIBR生成伪视图，构建跨视图一致性监督，缓解稀疏观测下的几何约束不足问题。<br>
◆ 将单目深度先验与稀疏SfM重建对齐以构建可靠几何初始化，并把跨视图外观先验融入神经高斯表示。<br>
◆ 设计渐进式DIBR伪视图监督策略，为弱观测区域补充几何与外观约束，促进更完整重建。<br>
◆ 提出高度约束锚点增长策略，抑制不合理的高斯扩展。<br>
实验表明，仅用3个输入视图时该方法优于现有方法，PSNR提升6.83 dB，SSIM相对提升14%，LPIPS相对提升60%，并保持有竞争力的计算效率。</details></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2609.32455">QuacamFM: Quaternion-Constrained Flow Matching for Camera Pose Estimation</a><details><summary>摘要</summary>论文针对稀疏多视角相机位姿估计中几何约束不足、旋转不确定性难以建模的问题，提出QuacamFM。其核心思想是在生成式相机位姿估计中显式保持单位四元数约束，而不是把旋转当作无约束4D向量处理。<br>
◆ 提出四元数约束流匹配框架，使整个生成轨迹始终位于单位四元数流形上。<br>
◆ 设计基于球面线性插值的四元数流最优传输，获得更平滑、更优的生成轨迹。<br>
在CO3Dv2上，QuacamFM的相机位姿精度超过扩散模型和经典SfM方法。消融实验表明，它优于把标准流匹配直接用于4D四元数向量的做法。该方法还展现出跨数据集和野外样本的良好泛化能力。</details></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30865">Reliability-Regulated Trajectory Optimization for Progressive COLMAP-Free 3D Gaussian Splatting</a> · <a href="https://github.com/Zijian1026/RRTO-CF3DGS">代码</a><details><summary>摘要</summary>本文针对无COLMAP渐进式3DGS中相机位姿跟踪易误差累积、早期偏差会污染后续初始化并永久固化的问题，提出可靠性调节的轨迹优化框架。<br>
◆ 构建自监督双向循环一致性机制，统一调节渐进相机轨迹估计，无需外部神经先验或离线预处理。<br>
◆ 在前向运动传播中，利用在线可靠性信号自适应门控刚性运动一阶运动学热启动，为后续成对配准提供方向先验并拦截不可信转换。<br>
◆ 在回溯轨迹校正中，用同一可靠性信号动态加权滑动窗口内相邻位姿的相对一致性约束，回溯整合并抑制渐进漂移。<br>
该框架通过统一可靠性调节器同时管理前瞻初始化和回溯校正，实现自包含的鲁棒轨迹优化。<br>
在Tanks and Temples和CO3D-V2上，方法显著提升相机轨迹精度与新视图渲染质量，优于现有无位姿基线。</details></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28061">AstraLOD3: Zero-shot multimodal agentic reconstruction of LOD3 building models</a><details><summary>摘要</summary>本文提出AstraLOD3，探索通用多模态基础模型Astra在有限自主智能体框架下零样本重建LOD3建筑模型。<br>
◆ 将LOD3重建从固定专用流程重构为受约束的智能体过程，由Astra动态选择并执行Python与Blender程序。<br>
◆ 融合多视图图像、标定相机、过滤稀疏SfM点云和自然语言重建规范，实现多模态证据驱动的零样本重建。<br>
◆ 在35次运行含24栋基准建筑中取得平均FRDS 0.9647，几何一致性可与以往专用方法相媲美。<br>
◆ 通过受控消融揭示重建引导、证据模态、模型配置及运行随机性对结果的影响。<br>
未来将研究自适应细化、用户引导修正、任务特化及损伤感知重建。</details></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24708">SPARSER: Sparse Variable Projection by Exploiting Separable Structure in Robotic Perception</a><details><summary>摘要</summary>论文提出SPARSER，一个面向机器人感知中规范对称非线性最小二乘问题的变量投影框架，联合利用可分离性与稀疏性，突破标准VarPro在全局平移旋转不变性下的限制。<br>
它通过解析消去线性变量（如视觉路标）实现降维，同时保留位姿等非线性变量，并可接入迭代NLS求解器。<br>
◆ 构造无矩阵Schur补算子，高效评估降维后的代价、梯度和Hessian向量乘积，避免显式构造大规模矩阵。<br>
◆ 刻画适用问题类别，识别可进一步解析简化的常见情形，并证明IRLS鲁棒代价仍能保留大部分可利用结构。<br>
◆ 在SLAM、SNL、SfM合成与真实基准上，CPU和GPU平均提速5至7倍，个别数据集超过40倍；在多机器人SLAM抗离群值场景中，鲁棒变体比先进GNC求解器快2至16倍。<br>
◆ 开源C++代码与全部数据集，推动变量投影在机器人感知中的实用化。</details></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20589">RawSLAM: Online HDR Gaussian SLAM from Linear Radiance</a><details><summary>摘要</summary>RawSLAM是首个在线高斯SLAM框架，可直接在单曝光16位线性HDR图像上跟踪与建图，解决LDR输入在极端光照下漂移以及离线HDR流程依赖SfM、难适应大帧间运动的问题。<br>
◆ 提出架构无关的HDR高斯泼溅模块，用无MLP的对数参数化表示高斯颜色特征。<br>
◆ 引入Reinhard范围压缩光度目标。<br>
◆ 采用结构引导空间梯度加权，增强HDR跟踪与重建鲁棒性。<br>
这些组件使方法在轨迹和重建精度上优于直接HDR适配的MonoGS，并可原生渲染线性场景辐射；同一公式用于8位输入时约将MonoGS基线误差减半，且HDR高斯模块可迁移到SplaTAM、Gaussian SLAM和DROID-W，消除挑战光照下的跟踪失败。<br>
作者还发布RawSLAM数据集，含10个真实室内序列的16位RAW图像、对齐深度、IMU和OptiTrack位姿，代码与数据集将公开。</details></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.20875">Cross-Lingual Parkinson&#x27;s Disease Severity Assessment Using Pre-trained Speech Embeddings: A Multi-Class Evaluation</a><details><summary>摘要</summary>本文针对语音基础模型在帕金森病严重程度跨语言多类评估中泛化性不足、标注数据有限且缺乏可解释性的问题，选取四个开源语音基础模型，在三个数据集上开展零样本与k-shot跨语言多类严重程度评估，并分析数据属性、预处理和适应策略的影响。<br>
◆ 系统评估四类开源预训练语音嵌入在跨语言帕金森病严重程度多类分类中的迁移能力，填补该场景下多类跨语言评估的空白。<br>
◆ 构建覆盖三个数据集、零样本与k-shot设置的跨语言多类评估框架，并揭示性能对数据集属性、预处理和适应策略高度敏感。<br>
◆ 发现预训练语音嵌入可实现有意义的跨语言迁移，同时将误分类归因于说话人差异和非典型语音模式，强调更鲁棒的特征建模与可解释性对临床可靠洞见的重要性。<br>
总体而言，该研究证明跨语言PD严重程度评估具有可行性，但稳健临床应用仍需进一步改进特征提取、模型适应与可解释方法。</details></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19236">RAUL: Reference-Assisted Ureteroscopy Localization for Skill Assessment</a><details><summary>摘要</summary>论文针对输尿管镜手术缺乏客观导航技能量化指标的问题，提出仅用视频的参考辅助重建框架RAUL。它先由高质量参考探索视频生成参考重建，再将后续探索视频定位到该参考，从而恢复输尿管镜轨迹。<br>
◆ 首次实现无需外部追踪传感器的纯视频输尿管镜轨迹恢复，用于技能评估。<br>
◆ 提出参考辅助定位框架，将帧级定位覆盖率从50.5±14.9%提升至86.1±7.2%，平均平移误差仅0.5±0.1毫米。<br>
◆ 从体模轨迹中导出导航指标，可显著区分高、低经验住院医师。<br>
结论表明RAUL支持可扩展的自动化输尿管镜导航技能评估。</details></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14956">CAL-MOS: Bridging Layers with Adapters for Robust MOS Prediction Across Speech Foundation Models</a><details><summary>摘要</summary>本文系统评测十种语音基础模型在四个MOS数据集上的层深选择与多层融合问题，覆盖全量微调、冻结编码器最后一层探测和朴素跨层加权聚合三种策略。实验发现最佳层强依赖骨干与数据集，朴素加权融合跨设置不稳定。为此作者提出CAL-MOS，在池化前用逐层适配器校准各层表征，以增强多层融合鲁棒性。<br>
◆ 首次跨十种SFM与四个MOS数据集系统揭示MOS预测最佳层的不确定性及朴素融合的不稳定性。<br>
◆ 提出逐层适配器校准聚合，将层间信息先校准再池化，提升跨骨干和跨数据集的融合可靠性。<br>
◆ 在保持骨干冻结的同时缩小与全量微调的差距，为高效鲁棒MOS预测提供新方案。</details></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.04718">HiSfM: Disambiguating Structure-from-Motion via Scaffold-Anchored Hierarchical Reconstruction</a> · <a href="https://github.com/3dv-casia/HiSfM">代码</a><details><summary>摘要</summary>HiSfM提出了一种面向视觉模糊场景的分层粗到细SfM框架，通过构建稳定的脚手架锚点，在显著提升鲁棒性的同时大幅降低计算开销。<br>
◆ 利用几何启发式规则生成强局部社区，有效聚合冗余图像并减少无效约束。<br>
◆ 使用边不相交生成树（EDST）连接社区，形成紧凑且强壮的骨架，并通过双视图消歧器验证骨架边，以排除歧义匹配。<br>
◆ 在验证后的骨架上重建稳定脚手架作为场景锚点，再高效注册剩余图像并完成三角化，兼顾全局一致性与细粒度补全。<br>
实验表明，该方法在歧义聚焦基准和通用数据集上能避免歧义引发的重建失败，相比已有方法显著缩短运行时间，同时比激进稀疏化方法获得更高的重建完整性。</details></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.13903">SkyAnchor: Updating Metric-scale Aerial 3D Gaussian Scenes from Unposed Ground-View Sequences</a><details><summary>摘要</summary>本文研究如何用新采集、无位姿且未知全局尺度的地面序列更新已有航空3D高斯场景，核心思路是把已有航空SfM与3DGS当作固定支架，而非从头联合重建航空和地面影像。<br>
◆提出基于几何验证航空支撑的短帧组定位，生成稀疏锚点位姿，缓解单图跨视角定位脆弱问题。<br>
◆通过锚点约束子图并固定前后锚点进行增量配准与光束法平差，恢复完整地面轨迹，抑制长轨迹漂移。<br>
◆在保持航空视角的前提下插入过滤后的地面高斯，并进行轻量联合优化，实现街景外观更新且不破坏原航空渲染。<br>
在七个真实航空—地面场景上，方法获得准确的米制地面轨迹，并在航空与地面视角均取得强渲染质量。</details></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12682">NOVA-GS: Noise-Aware View-Consistent Gaussian Splatting for Low-Light Novel View Synthesis</a> · <a href="https://shaurya2524.github.io/nova-gs/">代码</a><details><summary>摘要</summary>本文提出NOVA-GS，一种面向低光新视角合成的噪声感知统一3D高斯泼溅框架，将增强、去噪与几何优化整合于单流程，并利用VGGT前馈估计直接从退化输入获得稳健相机位姿与几何，无需SfM。<br>
◆ 结构感知增强模块进行曝光校正，提升低光图像可见性并保持结构信息。<br>
◆ 自监督盲点掩码去噪模块提供伪监督，在无干净标签下抑制传感器噪声。<br>
◆ 一致性驱动高斯泼溅优化强制跨视角几何相干，稳定重建与新视角合成。<br>
◆ 噪声引导球谐正则抑制噪声区域中视角相关伪影，改善光照与颜色一致性。<br>
实验表明该方法在多种真实低光数据集上提升几何保真度、颜色一致性和鲁棒性，且无需配对监督或良好光照参考。</details></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.11766">Visual-SLAM for the detection of hidden tomatoes in greenhouses by Hierarchical Localization and GLOMAP for robotized harvesting</a><details><summary>摘要</summary>本文提出一种用于温室番茄机器人采摘的低成本单目Visual-SLAM系统，并在Agroconnect实验温室真实番茄串上验证。<br>
◆ 用单目相机替代LiDAR和立体相机，显著降低温室作物监测与建图成本。<br>
◆ 将Hierarchical Localization与基于Structure-From-Motion的GLOMAP结合，实现从图像采集到三维作物地图的完整流程。<br>
◆ 采用粗到精的层次定位策略，先全局检索生成位置假设，再在候选区域融合局部特征。<br>
◆ 能正确识别被遮挡、经典视觉难以触及的番茄簇，并重建其三维模型。<br>
重建结果通过人工真值测量果实尺寸、质心位置和朝向，确认了几何精度，为后续生长分析与农业管理优化奠定基础。</details></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.09491">Learning Global Camera Poses from Noisy View-Graphs for Structure from Motion</a><details><summary>摘要</summary>本文提出一种基于可学习视图图聚合的深度全局SfM框架，用于从含噪视图图中估计全局一致相机位姿。<br>
◆ 采用置换等变、边条件图神经网络，以噪声相对位姿为输入直接输出全局相机外参。<br>
◆ 训练无需真值监督，仅依赖相对位姿一致性目标，降低对标注数据的依赖。<br>
◆ 网络输出后接三维点三角化和鲁棒光束法平差，形成完整全局SfM流程。<br>
◆ 方法高效、可扩展至千张以上图像，并对视图图密度具有鲁棒性。<br>
在MegaDepth、1DSfM、Strecha和BlendedMVS上，其旋转和平移精度优于以轨迹为中心的深度方法，能配准更多图像，并与先进经典流程竞争且速度更快。</details></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.13263">Multi-View Structure-from-Motion Enables Oriented Projective Shape Analysis in Three Dimensions</a><details><summary>摘要</summary>本文针对经典投影形状分析仅能由单立体像对重建、方向信息可能翻转的问题，利用多视图SfM捆绑调整仅确定到保向投影变换的性质，实现三维有向投影形状分析。<br>
◆ 首次在三维中开展有向投影形状（OPS）分析，并计算外蕴总方差指数与进行统计推断。<br>
◆ 使用Agisoft Metashape Professional 2.3.0对三立方体对象构建8个SfM重建，并通过复现原立体构造验证实现。<br>
◆ 发现SfM数据高集中时OPS指数渐近为PS指数的一半，这是集中度导致的结构性结果而非对象属性。<br>
◆ 对q=14个非框架地标的蓝图假设均未被拒绝，且SfM重建比立体重建约集中26倍，显著提升重建精度。<br>
◆ 通过样本量、照片数量和框架排序分析，支持上述结论的稳健性。</details></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.05210">BLASt3R: Bundle Adjustment of Any Image Set with Multi-View Matching and Monocular Priors</a><details><summary>摘要</summary>该论文提出BLASt3R，一种正则化束调整框架，统一处理在线VSLAM与离线无序图像集重建，无需切换系统或调整超参数。核心在于利用快速多视图匹配器获取跨视图对应关系，并结合单目深度先验进行初始化和约束优化。<br>
◆提出统一的正则化BA框架，将传统几何优化与学习式先验结合，同时支持标定和未标定场景。<br>
◆设计快速的多视图匹配策略，显著降低稠密对应估计的计算成本，满足在线实时性要求。<br>
◆利用单目先验作为正则化项，提高初始化鲁棒性并约束无纹理或弱几何区域的漂移。<br>
◆实验显示本方法在VSLAM中无需内参标定即可超越此前所有需标定的方法，在精度与速度上取得更优折中。</details></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2608.29733">XDG: Accelerated Visual Disambiguation</a> · <a href="https://github.com/xtcpete/xdg">代码</a><details><summary>摘要</summary>这篇论文针对三维重建中视觉混淆（doppelganger问题）导致误匹配的挑战，提出了高效的视觉消歧模型XDG。作者指出，已有方法在基础模型顶部叠加沉重的Transformer分类器代价高昂，而3D基础模型本身已具备跨视角几何推理能力，因此应直接利用骨干网络表征。<br>
◆ 创新点1：基于Depth Anything 3这一3D基础模型进行微调，而非在其上重新学习成对推理逻辑，从而避免使用重型解码器。<br>
◆ 创新点2：采用轻量级LoRA适配器对基础模型进行参数高效微调，显著降低计算开销。<br>
◆ 创新点3：创新性地将基础模型中的相机令牌重新用作紧凑的成对分类令牌，配合小型MLP头即可预测图像对是否观测同一三维表面。<br>
实验结果表明，XDG在成对消歧和重建基准上与当前最优方法性能相当，同时推理速度提升超过3倍，在包含数千张图像的LaMAR场景中可节省超过10小时的消歧处理时间，展现了出色的精度-效率权衡，具备大规模SfM应用潜力。</details></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02798">AutoCompass: Accurate Visual Localization on Public Maps by Learning from Weak Labels</a><details><summary>摘要</summary>AutoCompass提出了一种针对神经地图匹配器的新型监督训练方法,旨在解决训练数据中绝对位姿标签存在的噪声问题。该方法在多个驾驶和第一人称视角基准测试中均显著优于依赖高精度绝对位姿标签的传统训练方案。<br>
◆ 不需要显式的朝向标签:仅使用原始GPS位置标签进行训练,模型便能自动学习预测准确的朝向,证明了朝向监督的冗余性。<br>
◆ 引入位置容差区域机制:在原始GPS坐标周围定义合理的容差范围,有效提升了模型的位置定位精度。<br>
◆ 融合相对位姿作为更可靠的监督信号:当数据中存在通过SLAM或SfM获得的图像间相对位姿时,将其纳入训练,可提供比绝对位姿更精确的学习监督。<br>
◆ 整体框架降低了对高质量标注数据的依赖,使得在噪声较大或标注不精确的大规模地理参考图像数据集上训练高性能地图匹配模型成为可能。</details></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02717">MV-dVRK: A Multi-Viewpoint Benchmark for Spatial Surgical Perception</a><details><summary>摘要</summary>◆ 提出MV-dVRK，首个结合多组曝光同步立体视角、精确表面几何与相机位姿的离体手术数据集。<br>
◆ 构建静态子集，提供经工业3D扫描仪验证的密集SfM参考几何、真值相机位姿及稀疏视角测试集。<br>
◆ 引入十段动态手术序列，覆盖不同任务、运动学复杂度与组织形变，支撑多视角手术感知研究。<br>
◆ 系统评测零样本单目、立体、多立体和多视角三维重建方法随视角数量增加的表现。<br>
◆ 发现双内窥镜下多立体重建覆盖率最高，第三视角时优化式多视角方法最佳，1毫米容差内覆盖67%真值表面并恢复高精度相对位姿。<br>
◆ 对比显示前馈基础模型同场景仅覆盖43%真值表面，凸显专用优化与多视角数据的价值。</details></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02378">Inside-out growth and the kiloparsec-scale star formation main sequence for low-surface-brightness disk galaxies in MaNGA</a><details><summary>摘要</summary>本文从MaNGA中按中心表面亮度阈值μ0(g)=22.0 mag arcsec^-2选出38个晚型、正面、盘主导的低表面亮度星系和216个高表面亮度星系，利用pipe3D恒星形成区图研究整体与分辨恒星形成主序及Σ*、ΣSFR、ΣsSFR径向轮廓。<br>
◆ 系统比较LSBG与HSBG的kpc尺度rSFMS，发现二者与全样本遵循同一整体和分辨SFMS，且μ0不影响SFMS与rSFMS斜率。<br>
◆ 揭示LSBG的ΣSFR梯度极平（约-0.1至-0.2），说明其全盘恒星形成近乎均匀。<br>
◆ 由正的ΣsSFR梯度发现LSBG呈“由内向外”增长。<br>
◆ 证明SFMS在千秒差距尺度仍成立，恒星形成活动受局部事件调控，并指出不同激发源处理会改变斜率，仅用恒星形成区更可取。</details></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.01899">TAPVid-MV: A Benchmark for Tracking Any Point in 3D Across Multiple Views</a><details><summary>摘要</summary>本文提出了TAPVid-MV，这是首个针对多视角同步视频中长期3D点跟踪任务的基准，填补了现有基准仅支持单视频或静态多相机系统的空白。该基准包含284个序列、1142路校准相机流以及109769条点轨迹，覆盖室内外、机器人、驾驶、人体动作和合成场景等七个子集。数据构建利用各数据集特有的辅助模态生成轨迹，并通过人工逐条视觉验证，保证了标注质量。实验显示超过30种基线方法均无法接近解决该任务，且现有多视角点跟踪器并未稳定优于单目跟踪器，揭示了领域挑战的难度。通过在同一数据集上联合评估重建与点跟踪，该基准能够区分几何恢复误差与点对应误差，并识别出几何恢复是准确3D点跟踪的主要瓶颈。<br>
◆首个支持相机运动下多视角长期3D点跟踪的基准。<br>
◆联合分析重建与跟踪以定位误差来源。<br>
◆释放的标注可复用于2D/3D跟踪、未来预测和4D重建任务。</details></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.01707">Linking neutral gas inflows and outflows to offsets in the star-forming main sequence and mass-metallicity relation</a><details><summary>摘要</summary>本文利用DESI DR2中约6000个有Na I D吸收的恒星形成星系，将中性气体流入/流出与恒星形成主序（SFMS）和质量-金属丰度关系（MZR）的群体偏移直接联系起来。<br>
◆ 首次在大样本中系统比较中性气体流宿主与质量、红移匹配控制样本，揭示气体流与SFMS及MZR散射的统计关联。<br>
◆ 区分慢流入、快流入与流出，发现慢流入宿主sSFR增强0.20-0.30 dex且无金属丰度偏移，暗示入流气体可能已富金属或长期混合。<br>
◆ 流出宿主sSFR增强0.25-0.40 dex且中心金属丰度升高0.04-0.06 dex，位于SFMS上1σ包络，支持反馈调节后续生长。<br>
◆ 快流入宿主SFR增强较弱且金属丰度略低，说明不同流速对应重子循环的不同阶段。<br>
◆ 气体流宿主还呈现Dn4000系统偏移，表明中性气体流通过重子循环贡献于星系尺度关系的散射。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-08">2026-08 · 19 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 19 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29211">Ground-to-Satellite Localization in Unconstrained Image Collections for 3D Scene Reconstruction</a><p>该论文针对无约束图像集合中实现度量精确、地理定位的3D场景重建难题，提出了一种基于跨视角（地面到卫星）定位的鲁棒层次化框架。<br>
◆ 提出层次化跨视角定位框架，通过粗到精的位姿假设生成策略，实现地面图像到卫星图像的可靠定位，突破了对全景图像和已知初始位置等严格条件的限制。<br>
◆ 利用Structure-from-Motion（SfM）模型提供的几何约束，结合核密度估计（KDE）对多个SfM模型中的噪声预测进行聚合，从而识别共识对齐并有效过滤异常值。<br>
◆ 借助卫星参考对齐实现了米制尺度估计、相似场景（doppelgänger）检测以及不连续SfM重建的合并。<br>
实验结果表明，该方法在具有挑战性的图像集合上能实现可靠的定位，生成比单纯使用SfM更完整、地理定位更精确的场景模型。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25483">Gaussian Splatting Underwater: A Controlled Cross-Regime Study</a> · <a href="https://github.com/olayasturias/uw3dgs">代码</a><p>本文针对水下三维重建中水体散射、浑浊度变化与光照不均等挑战，在统一协议下对五种公开的高斯泼溅方法进行了跨场景受控评测。<br>
◆首次建立水下高斯泼溅的受控跨场景评估框架，在共享位姿、初始化、预算和评估器条件下公平比较五种公开系统，覆盖不同浑浊度、光照衰减及工业勘测数据。<br>
研究发现水体能见度在渲染前就制约了结构从运动重建的帧注册率（清水99.5%，12 NTU时降至0.0%），即水清度问题先于渲染阶段出现。<br>
◆揭示了光照几何对介质建模的制约：在随相机移动的人工光源下，不含介质模型的泼溅方法反而优于介质感知方法。<br>
◆在工业勘测中，光度指标领先的方法几何精度垫底，而恢复预处理加普通3DGS的简单方案取得最佳几何重建，表明领域所报告的分数未能反映真实性能。<br>
场景构建、运行配置与评估代码均已在GitHub上开源。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23549">FixAnything: 3D-Consistent Rendering Refinement via Video Generative Priors</a><p>本文提出FixAnything，一个基于预训练视频生成模型的通用渲染修复框架，可对3DGS、NeRF、网格和点云等多种3D表示的渲染伪影进行统一修复，取代了以往针对特定表示的专用方案。其核心思想是将含噪渲染序列视为视频，利用视频生成模型中隐式蕴含的多视角一致性先验，将修复任务重新建模为视频到视频的转换问题，只需轻量微调即可适应不同场景。<br>
◆ 创新点一：提出统一的视频到视频翻译范式，利用预训练视频生成模型的隐式多视角先验，仅需极少量架构修改和轻量微调即可修复多种3D表示的渲染伪影。<br>
◆ 创新点二：设计二值掩码机制标记干净像素（如训练视角），使模型能将输出锚定到高质量输入区域，仅对伪影区域进行精修，从而精确控制需保留的场景结构。<br>
◆ 创新点三：引入基于相机位姿精度（通过SfM恢复）的直接偏好优化（DPO）奖励信号，鼓励模型生成支持下游三维重建的视角一致结果。<br>
该框架通过轻量微调在四种3D表示上稳定提升渲染质量，并可无缝集成未来更强的视频模型，无需重新设计架构。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23479">Geometry-Driven Opti-Acoustic Co-Registration and View-Invariant Reflectivity Mapping for Side-Scan Sonar</a><p>本文针对侧扫声呐(SSS)在水下测绘中面临的光学-声学跨模态对齐难题,提出了一种基于几何驱动的像素级协同配准与视角不变反射率映射框架,有效克服了传统手工描述子和深度学习匹配器因缺乏三维几何约束而难以弥合物理域鸿沟的瓶颈。该方法利用运动恢复结构(SfM)重建稠密三维海底网格作为视觉与声学域之间的几何锚点,并通过首次底回波(FBR)提取算法动态校正由未标定SfM引起的非线性高度漂移。论文还引入逆朗伯模型和双高斯加权函数来分离海底的本征反射率,成功消除了斜距传播损失和几何视角依赖效应。<br>
◆ 基于SfM三维网格重建的几何驱动协同配准框架,首次将三维几何约束作为光声跨模态对齐的核心锚点。<br>
◆ 提出首次底回波(FBR)提取算法,动态校正SfM重建导致的非线性高度漂移问题。<br>
◆ 设计逆朗伯模型结合双高斯加权函数,有效剥离斜距传播损失和视角依赖,获得本征海底反射率。<br>
◆ 实现全自动化、物理引导的像素级多模态数据集生成,无需人工标注,为底栖栖息地自监督学习奠定基础。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23012">Misanthrope: A Privacy-Preserving Keypoint Detector</a> · <a href="https://github.com/fratopa/misanthrope">代码</a><p>该论文提出了名为Misanthrope的隐私保护关键点检测器,旨在解决图像匹配中局部特征易受反演攻击而泄露人物隐私的问题。传统方法在事后对特征进行混淆处理,而Misanthrope从源头入手,通过自蒸馏训练让检测器主动避开人物区域的关键点检测,从而有效抵御反演攻击。<br>
◆ 提出Misanthrope模型,通过自蒸馏训练策略使关键点检测器避免在人物区域检测关键点,从源头而非事后处理的角度缓解反演攻击带来的隐私泄露风险。<br>
◆ 证明传统特征检测管道的反演图像可用于场景中人物的检测与再识别,验证了隐私威胁的真实性。<br>
◆ 在保持图像匹配性能与当前最优方法相当的同时,在人物作为干扰物的复杂场景(如摄影旅游和野外里程计)中表现更优,在Image Matching Challenge 2021摄影旅游测试集的9个场景中7个取得稀疏特征提取的领先成绩。</p></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2608.22054">Robust Global Structure-from-Motion via View Graph Pruning</a><p>本文针对全局SfM对视觉模糊匹配产生的错误边敏感、易导致相机位姿估计失败和重建伪影的问题，提出了一种基于子图引导的视图图剪枝框架。<br>
其核心思路是利用可靠子图的内部一致性来识别并剔除不可靠的连接，从而提升全局SfM的鲁棒性。<br>
◆ 提出将视图图划分为局部一致的子图，并在各子图内独立执行全局SfM以获得可靠的相机位姿估计，作为后续剪枝的可靠参考。<br>
◆ 设计基于RANSAC的跨子图边剪枝策略，利用子图间位姿一致性度量移除不一致的边连接，有效去除错误匹配。<br>
◆ 构建由粗到精的两阶段全局SfM流程：先子图内估计，再在精化后的视图图上执行最终全局重建。<br>
◆ 在模糊、序列化及无序图像数据集上的大量实验表明，该方法显著提升了全局SfM在挑战性场景下的鲁棒性；结合神经渲染的评估进一步证明，改进的相机估计能带来更高质量的新视角合成结果。</p></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2608.22039">ORBIT++: Benchmarking SfM in the Wild with 360° Video</a><p>本文针对复杂真实场景下Structure-from-Motion（SfM）方法缺乏可靠基准的问题，提出了ORBIT基准数据集，用于评估相机位姿估计的鲁棒性。研究的核心思想是利用在线360°全景视频作为数据源来构建具有挑战性的测试片段，同时实现可靠的地面真值轨迹恢复。实验表明，COLMAP以及近期基于优化和前馈的SfM方法在该基准上均难以准确估计相机位姿，揭示了现有方法在真实复杂场景中的局限性。<br>
◆ 创新点一：首次提出利用360°全景视频构建SfM基准的范式，利用全景视图提供更丰富的视觉上下文，即使存在模糊、动态物体也能稳定追踪相机运动。<br>
◆ 创新点二：通过追踪完整360°视频中的相机运动后，裁剪并重投影为透视视角片段作为基准，巧妙解决了困难场景下地面真值难以获取的难题。<br>
◆ 创新点三：系统性地揭示了当前主流SfM方法在包含复杂相机运动和动态场景的真实视频上的失效模式，为未来研究指明了改进方向。</p></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21468">3D Point Cloud from Close-Range Photogrammetry for Defect Characterisation of Rubberised Concrete</a><p>本文针对传统LiDAR/TLS系统在实验室细观缺陷分析中因激光光斑尺寸过大而无法识别微裂缝的局限，提出了一种基于近景摄影测量的橡胶化混凝土(RuC)表面缺陷三维表征方法。研究采用SfM与MVS算法，结合佳能单反相机与iPhone 16采集高分辨率图像集，并系统比较了两者的重建精度。<br>
◆ 首次将近景摄影测量SfM-MVS工作流适配于断裂形态复杂的橡胶化混凝土材料，验证了其在该细观尺度上的适用性。<br>
◆ 通过对比实验证明单反相机可实现亚毫米级重建精度，显著优于手机相机，为实验室细观监测提供了设备选型依据。<br>
◆ 提出了一种基于RGB引导的裂缝提取方法，能够有效从背景中分离并识别潜在裂缝区域，实现缺陷形态的结构化几何表达。<br>
◆ 建立了测试前后表面变形的量化分析流程，实现了对不同加载阶段表面位移的精确测量。<br>
该工作流程灵活高分辨率，可作为LiDAR的替代方案，为未来自动化三维特征表征与材料性能评估奠定了可靠的几何基础。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19693">RIPE++: Reinforced Keypoint Learning from Positive Pairs Only</a> · <a href="https://github.com/fraunhoferhhi/RIPEpp">代码</a><p>本文针对稀疏关键点提取与匹配中传统方法依赖精确位姿或深度监督的问题，提出RIPE++方法，核心在于重新设计强化学习奖励机制。<br>
◆奖励函数完全基于正样本对的几何一致性信号，同时推导奖励和惩罚，无需构建负样本对即可提供充分的判别性监督，显著提升训练稳定性。<br>
◆将同一RL目标扩展至匹配阶段，改造LightGlue用于弱监督训练，在MegaDepth1500上将AUC@5从56.58提升至59.65。<br>
◆仅需具有部分视觉重叠的正样本图像对即可完成全流程稀疏匹配管线的弱监督训练，大幅降低对监督信息的依赖。<br>
◆在标准基准上取得与全监督方法相当的竞争性结果，并成功应用于低纹理医学视频序列，验证了方法在标准SfM失效场景下的实用价值。</p></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18413">CoMVS-GS: Collaborative Multi-View Stereo and 3D Gaussian Splatting for Surface Reconstruction</a><p>CoMVS-GS提出了一种融合多视图立体视觉与3D高斯泼溅的通用表面重建框架,旨在解决弱观测和遮挡区域中高斯基元几何不一致、网格重建困难的问题。论文通过MVS密集点云初始化并预展平尺度、法线对齐方向,提供比稀疏SfM更强的几何先验,降低优化初期的歧义性。框架引入PatchMatch与3DGS的相互监督机制,使两者在深度和法线信息上相互促进,显著提升弱约束区域的几何精度。在表面提取阶段,采用Delaunay图割网格化替代传统的截断符号距离函数体素融合,降低对体素分辨率的敏感性,同时保持可见性一致的表面证据。实验表明,CoMVS-GS在物体级重建上保持竞争力,在户外大场景中显著提升了几何精度和网格紧凑性,并兼顾了高质量的渲染效果。<br>
◆ 基于MVS密集点云预展平尺度与法线对齐的高斯基元初始化策略,提供强几何先验以减少早期优化的歧义性。<br>
◆ PatchMatch-3DGS相互监督机制,通过高斯渲染的深度法线初始化PatchMatch精修,再用精修结果反向监督高斯优化。<br>
◆ 采用Delaunay图割网格化替代TSDF体素融合,降低对体素分辨率敏感性,同时保留可见性一致的表面证据。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.18038">Confining density functional approach to the QCD phase diagram at low temperatures and thermal twin stars</a><p>本文构建了一个基于密度泛函理论的温密核物质状态方程,并通过Maxwell构造在固定熵每重子条件下实现了到退禁闭夸克物质的相变,适用于超新星爆发、中子星并合以及Q球的宇宙学演化等场景。研究中采用了新近发展的禁闭密度泛函描述夸克物质,核物质部分则使用DD2类相对论密度泛函模型。<br>
◆ 首次提出并系统分析了有限温度下&quot;热双星&quot;现象,即在临界熵每重子值以上,TOV方程解序列出现不连通的第三族分支,这一现象在零温及强色超导模型中均不存在。<br>
◆ 将热双星的出现与Seidov引力不稳定性判据联系起来,发现后者可作为寻找临界熵的有效指南。<br>
◆ 创新性地提出热双星可作为大质量蓝超巨星核坍缩超新星可爆性的判据,认为该特征是混合状态方程模型可靠性的新约束条件。<br>
◆ 据此论证强色超导模型应被排除,而中等强度的双夸克配对模型仍需进一步检验其是否满足热双星约束。<br>
此外,文章还通过将对称核物质情形下的混合状态方程与Danielewicz等人的流约束对比,揭示了退禁闭起始密度对色超导存在与否的敏感性。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.18028">Initialization-Free Bundle Adjustment Revisited: A Controlled Experimental Study</a> · <a href="https://github.com/simonwebertum/InitFreeBA.git">代码</a><p>本文重新审视了无需初始化的光束法平差（InitFree BA）问题，针对当前基于物体空间误差（OSE）与可变投影（VarPro）的方法仅以优化成功度作为评估标准、而忽视低OSE目标值是否对应有效度量重建的局限，提出了系统性的实验分析与统一评估框架。<br>
◆ 提出结合C++实现与Blender合成数据集生成器的统一可控评估平台，提供精确真值及可调节的相机配置与观测密度<br>
◆ 揭示了&quot;优化-重建差距&quot;现象，即OSE目标值相近的射影解在度量升级后可能产生显著不同的欧式重建质量<br>
◆ 系统识别了影响重建成功的三大关键因素：初始化先验、路标点观测密度以及度量升级的稳定性<br>
◆ 指出InitFree BA的核心挑战并非最小化OSE目标函数，而是获取能够可靠升级为度量解的射影重建<br>
该工作通过基准测试、开源实现与深入分析，为这一计算机视觉领域尚未充分探索的问题奠定了更坚实的实验基础。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15251">Robust structure from motion for aerial-ground images via detector-free feature matching and multi-view track refinement</a><p>本文针对空地图像集成三维重建中因视点、尺度和旋转剧烈变化导致的特征匹配难题,提出了一种结合旋转鲁棒无检测器匹配网络与多视图轨迹优化的增量式SfM框架。核心创新包括:<br>
◆ 旋转感知特征提取模块,采用全向状态空间块(OSS Block)沿八个对称方向选择性扫描,建模长程空间依赖并合成旋转不变特征图。<br>
◆ 多尺度注意力变换,利用四叉树注意力构建层次化token金字塔,以线性复杂度隔离高关联区域并过滤无关区域。<br>
◆ 双向特征匹配,设计对称由粗到精的对齐策略,通过互最近邻约束计算双向Softmax置信度矩阵,并用MLP回归亚像素级坐标偏移。<br>
◆ 多视图轨迹优化,采用集成索引结构评估局部空间邻近性,将离散的子轨迹链接到最高置信度锚点,确保ISfM流程中特征的稳定可重复性。在真实空地数据集上的实验表明,该方法在5°位姿误差AUC指标上较LoFTR提升93.9%,在ISfM重建精度上提升27.6%至32.7%,为空地图像高精度集成三维重建提供了可靠方案。</p></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.12442">MV2: Multi-View Multi-Vehicle Driving Dataset for Novel View Synthesis</a> · <a href="https://mv2-dataset.github.io/">代码</a><p>本文针对真实驾驶场景中可微渲染与新视角合成（NVS）面临的稀疏视角、动态物体和单一轨迹等难题，提出了多视角多车辆（MV2）数据集与基准测试。<br>
◆核心创新点包括：首次引入由汽车、踏板车和无人机三种载具同步采集的驾驶数据，各载具沿不同但同步的轨迹行驶，使得在一个载具的相机流上训练、在另一载具上测试成为可能，从而支持大幅视角变化下的NVS评估。<br>
◆所有序列通过Structure-from-Motion注册，并利用人工像素级对应标注验证相机位姿，确保数据质量，最终构建了包含50个高质量场景、12000张图像的基准。<br>
◆在现有NVS与相机位姿估计方法的基准测试中发现，NVS性能随视角差异增大而显著下降，且前馈式位姿估计器明显落后于基于优化的方法，凸显了MV2作为驾驶NVS严格测试床的价值。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.21411">Social Graph Mamba: Forecasting Pedestrian Movements Based on Social Context</a><p>本文提出Social Graph Mamba（SGM）架构，将基于注意力的社会推理替换为作用于动态交互图上的选择性状态空间模型（SSM），从而在保持预测性能的同时将序列复杂度从二次降至线性，解决了传统注意力方法难以扩展的问题。该工作还针对现有方法忽视群体结构的现象，引入了社区感知机制来捕捉真实场景中的自然人群行为。<br>
◆ 引入动态交互图与社交三元组分解机制，将人群交互过程按序列逐步分解建模。<br>
◆ 设计社区感知模块，通过可微MinCut优化自动发现群体结构，并将群组归属信息同时融入嵌入空间与多模态解码器。<br>
◆ 在ETH/UCY、SDD标准基准上取得与注意力方法相当的预测准确率。<br>
◆ 首次将模型预测轨迹融入社会力模型（SFM），在真实机器人平台上完成物理部署验证，展示了方法的实用价值。</p></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06117">Confidence matters: Leveraging Multi-view Geometric Priors for GS-based Reconstruction</a><p>本文针对3D高斯溅射(3DGS)在几何重建尤其是高镜面物体上表现欠佳的问题，系统研究将预测的法线和深度图等几何先验融入3DGS框架的方案。<br>
◆研究发现多视图几何预测器（如视觉几何接地Transformer VGGT）显著优于单视图方案，关键在于多视图模型天然附带置信度图，可对每像素预测进行自适应加权。<br>
◆提出基于置信度的先验融合策略，将VGGT输出的法线、深度及其置信度作为软约束嵌入3DGS优化过程，使模型在高不确定性区域保持鲁棒。<br>
◆在标准基准上的大量实验表明，该方法在重建质量上获得一致提升，并对含镜面物体的复杂场景带来尤为显著的增益。<br>
该工作揭示了多视图几何先验及置信度机制是突破3DGS几何重建瓶颈的关键路径。</p></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.05215">VLAff: Vision-Language-Affordance Model for Unified Actionable Affordances</a><p>本文针对从人类视频学习机器人操作技能中存在的身体差异问题，提出了一套基于自我中心视频的可操作可供性学习框架。研究者利用三维结构恢复和手部网格重建技术，从人类视频中提取出视觉可供性、抓取可供性和轨迹可供性三种与身体无关的交互表征。<br>
◆提出统一的可供性提取框架，将人类视频转化为包含交互位置、抓取方式和运动路径的完整可供性表示。<br>
◆构建大规模数据集EgoAffordance，包含20.4万条片段、560万视觉可供性以及1160万抓取与轨迹可供性标注。<br>
◆设计基于视觉-语言大模型的基础模型VLAff，通过跨模态关联学习统一预测三类可供性，并结合三维场景信息直接生成可执行动作。<br>
◆在视觉可供性预测任务上达到最优性能，并成功应用于零样本机器人操作和可供性引导的机器人学习等实际场景。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.02404">Loggia dei Lanzi: AI Thermography Enhancement Comparisons through 3D Photogrammetry</a><p>本文以佛罗伦萨领主广场的佣兵凉廊为研究对象,于2025年12月使用FLIR T1020高清热像仪开展热成像调查,成功揭示了隐藏在灰泥层下的被封堵开口和材料过渡区域等建筑特征。在光束法平差(SfM)摄影测量流程中,系统比较了三种分辨率层级的图像——原生分辨率、FLIR硬件像素移位超分辨率(UltraMax)以及AI超分辨率模型,定量评估了不同增强方式对特征点检测和连接点生成的影响。<br>
◆首次在文化遗产热成像摄影测量工作流中,直接对比硬件微扫描(FLIR UltraMax)与AI超分辨率的实际效果差异。<br>
◆提出基于三档分辨率层级的定量评估方法,验证超分辨率细节能否转化为更密集、更精确的三维热模型。<br>
◆将研究数据整合进交互式三维档案框架及城市级扩展现实叠加应用,实现研究成果的开放共享与沉浸式展示。<br>
◆公开发布完整数据集,为人工智能与遗产热成像这一新兴交叉领域提供可复用的基准资源。</p></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.00950">Swimm3R: Splatting with Medium-aware SfM for Underwater 3D Reconstruction</a><p>本文提出Swimm3R，一个融合介质感知SfM与水下Beta泼溅的统一框架，旨在解决水下三维重建中因散射和衰减导致的失效问题。该方法将空中几何先验蒸馏到前馈骨干网络，并利用物理回归头同时预测水下图像形成参数、相机位姿以及恢复后的点云。针对水下场景的特殊性，进一步提出Underwater Beta Splatting，用Beta基元扩展高斯泼溅并引入散射感知几何梯度，从而实现稳定的水下几何表征。此外，作者构建了Barbados水下视频数据集用于评估。<br>
◆ 提出统一框架Swimm3R，首次将介质感知SfM与水下Beta泼溅相结合用于水下3D重建<br>
◆ 设计物理回归头，可联合预测水下成像参数、相机位姿及校正后的稠密点云<br>
◆ 提出Underwater Beta Splatting，用Beta基元替代高斯基元并加入散射感知几何梯度<br>
◆ 发布Barbados水下视频数据集，为复杂水下环境评估提供新基准<br>
实验结果表明，Swimm3R在强散射条件下能鲁棒恢复海底几何结构，重建质量较WaterSplatting平均PSNR提升1.47 dB，下游定位任务中RRA@15和RTA@15分别提升2.0和2.4个百分点。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29211">Ground-to-Satellite Localization in Unconstrained Image Collections for 3D Scene Reconstruction</a><details><summary>摘要</summary>该论文针对无约束图像集合中实现度量精确、地理定位的3D场景重建难题，提出了一种基于跨视角（地面到卫星）定位的鲁棒层次化框架。<br>
◆ 提出层次化跨视角定位框架，通过粗到精的位姿假设生成策略，实现地面图像到卫星图像的可靠定位，突破了对全景图像和已知初始位置等严格条件的限制。<br>
◆ 利用Structure-from-Motion（SfM）模型提供的几何约束，结合核密度估计（KDE）对多个SfM模型中的噪声预测进行聚合，从而识别共识对齐并有效过滤异常值。<br>
◆ 借助卫星参考对齐实现了米制尺度估计、相似场景（doppelgänger）检测以及不连续SfM重建的合并。<br>
实验结果表明，该方法在具有挑战性的图像集合上能实现可靠的定位，生成比单纯使用SfM更完整、地理定位更精确的场景模型。</details></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25483">Gaussian Splatting Underwater: A Controlled Cross-Regime Study</a> · <a href="https://github.com/olayasturias/uw3dgs">代码</a><details><summary>摘要</summary>本文针对水下三维重建中水体散射、浑浊度变化与光照不均等挑战，在统一协议下对五种公开的高斯泼溅方法进行了跨场景受控评测。<br>
◆首次建立水下高斯泼溅的受控跨场景评估框架，在共享位姿、初始化、预算和评估器条件下公平比较五种公开系统，覆盖不同浑浊度、光照衰减及工业勘测数据。<br>
研究发现水体能见度在渲染前就制约了结构从运动重建的帧注册率（清水99.5%，12 NTU时降至0.0%），即水清度问题先于渲染阶段出现。<br>
◆揭示了光照几何对介质建模的制约：在随相机移动的人工光源下，不含介质模型的泼溅方法反而优于介质感知方法。<br>
◆在工业勘测中，光度指标领先的方法几何精度垫底，而恢复预处理加普通3DGS的简单方案取得最佳几何重建，表明领域所报告的分数未能反映真实性能。<br>
场景构建、运行配置与评估代码均已在GitHub上开源。</details></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23549">FixAnything: 3D-Consistent Rendering Refinement via Video Generative Priors</a><details><summary>摘要</summary>本文提出FixAnything，一个基于预训练视频生成模型的通用渲染修复框架，可对3DGS、NeRF、网格和点云等多种3D表示的渲染伪影进行统一修复，取代了以往针对特定表示的专用方案。其核心思想是将含噪渲染序列视为视频，利用视频生成模型中隐式蕴含的多视角一致性先验，将修复任务重新建模为视频到视频的转换问题，只需轻量微调即可适应不同场景。<br>
◆ 创新点一：提出统一的视频到视频翻译范式，利用预训练视频生成模型的隐式多视角先验，仅需极少量架构修改和轻量微调即可修复多种3D表示的渲染伪影。<br>
◆ 创新点二：设计二值掩码机制标记干净像素（如训练视角），使模型能将输出锚定到高质量输入区域，仅对伪影区域进行精修，从而精确控制需保留的场景结构。<br>
◆ 创新点三：引入基于相机位姿精度（通过SfM恢复）的直接偏好优化（DPO）奖励信号，鼓励模型生成支持下游三维重建的视角一致结果。<br>
该框架通过轻量微调在四种3D表示上稳定提升渲染质量，并可无缝集成未来更强的视频模型，无需重新设计架构。</details></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23479">Geometry-Driven Opti-Acoustic Co-Registration and View-Invariant Reflectivity Mapping for Side-Scan Sonar</a><details><summary>摘要</summary>本文针对侧扫声呐(SSS)在水下测绘中面临的光学-声学跨模态对齐难题,提出了一种基于几何驱动的像素级协同配准与视角不变反射率映射框架,有效克服了传统手工描述子和深度学习匹配器因缺乏三维几何约束而难以弥合物理域鸿沟的瓶颈。该方法利用运动恢复结构(SfM)重建稠密三维海底网格作为视觉与声学域之间的几何锚点,并通过首次底回波(FBR)提取算法动态校正由未标定SfM引起的非线性高度漂移。论文还引入逆朗伯模型和双高斯加权函数来分离海底的本征反射率,成功消除了斜距传播损失和几何视角依赖效应。<br>
◆ 基于SfM三维网格重建的几何驱动协同配准框架,首次将三维几何约束作为光声跨模态对齐的核心锚点。<br>
◆ 提出首次底回波(FBR)提取算法,动态校正SfM重建导致的非线性高度漂移问题。<br>
◆ 设计逆朗伯模型结合双高斯加权函数,有效剥离斜距传播损失和视角依赖,获得本征海底反射率。<br>
◆ 实现全自动化、物理引导的像素级多模态数据集生成,无需人工标注,为底栖栖息地自监督学习奠定基础。</details></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23012">Misanthrope: A Privacy-Preserving Keypoint Detector</a> · <a href="https://github.com/fratopa/misanthrope">代码</a><details><summary>摘要</summary>该论文提出了名为Misanthrope的隐私保护关键点检测器,旨在解决图像匹配中局部特征易受反演攻击而泄露人物隐私的问题。传统方法在事后对特征进行混淆处理,而Misanthrope从源头入手,通过自蒸馏训练让检测器主动避开人物区域的关键点检测,从而有效抵御反演攻击。<br>
◆ 提出Misanthrope模型,通过自蒸馏训练策略使关键点检测器避免在人物区域检测关键点,从源头而非事后处理的角度缓解反演攻击带来的隐私泄露风险。<br>
◆ 证明传统特征检测管道的反演图像可用于场景中人物的检测与再识别,验证了隐私威胁的真实性。<br>
◆ 在保持图像匹配性能与当前最优方法相当的同时,在人物作为干扰物的复杂场景(如摄影旅游和野外里程计)中表现更优,在Image Matching Challenge 2021摄影旅游测试集的9个场景中7个取得稀疏特征提取的领先成绩。</details></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2608.22054">Robust Global Structure-from-Motion via View Graph Pruning</a><details><summary>摘要</summary>本文针对全局SfM对视觉模糊匹配产生的错误边敏感、易导致相机位姿估计失败和重建伪影的问题，提出了一种基于子图引导的视图图剪枝框架。<br>
其核心思路是利用可靠子图的内部一致性来识别并剔除不可靠的连接，从而提升全局SfM的鲁棒性。<br>
◆ 提出将视图图划分为局部一致的子图，并在各子图内独立执行全局SfM以获得可靠的相机位姿估计，作为后续剪枝的可靠参考。<br>
◆ 设计基于RANSAC的跨子图边剪枝策略，利用子图间位姿一致性度量移除不一致的边连接，有效去除错误匹配。<br>
◆ 构建由粗到精的两阶段全局SfM流程：先子图内估计，再在精化后的视图图上执行最终全局重建。<br>
◆ 在模糊、序列化及无序图像数据集上的大量实验表明，该方法显著提升了全局SfM在挑战性场景下的鲁棒性；结合神经渲染的评估进一步证明，改进的相机估计能带来更高质量的新视角合成结果。</details></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2608.22039">ORBIT++: Benchmarking SfM in the Wild with 360° Video</a><details><summary>摘要</summary>本文针对复杂真实场景下Structure-from-Motion（SfM）方法缺乏可靠基准的问题，提出了ORBIT基准数据集，用于评估相机位姿估计的鲁棒性。研究的核心思想是利用在线360°全景视频作为数据源来构建具有挑战性的测试片段，同时实现可靠的地面真值轨迹恢复。实验表明，COLMAP以及近期基于优化和前馈的SfM方法在该基准上均难以准确估计相机位姿，揭示了现有方法在真实复杂场景中的局限性。<br>
◆ 创新点一：首次提出利用360°全景视频构建SfM基准的范式，利用全景视图提供更丰富的视觉上下文，即使存在模糊、动态物体也能稳定追踪相机运动。<br>
◆ 创新点二：通过追踪完整360°视频中的相机运动后，裁剪并重投影为透视视角片段作为基准，巧妙解决了困难场景下地面真值难以获取的难题。<br>
◆ 创新点三：系统性地揭示了当前主流SfM方法在包含复杂相机运动和动态场景的真实视频上的失效模式，为未来研究指明了改进方向。</details></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21468">3D Point Cloud from Close-Range Photogrammetry for Defect Characterisation of Rubberised Concrete</a><details><summary>摘要</summary>本文针对传统LiDAR/TLS系统在实验室细观缺陷分析中因激光光斑尺寸过大而无法识别微裂缝的局限，提出了一种基于近景摄影测量的橡胶化混凝土(RuC)表面缺陷三维表征方法。研究采用SfM与MVS算法，结合佳能单反相机与iPhone 16采集高分辨率图像集，并系统比较了两者的重建精度。<br>
◆ 首次将近景摄影测量SfM-MVS工作流适配于断裂形态复杂的橡胶化混凝土材料，验证了其在该细观尺度上的适用性。<br>
◆ 通过对比实验证明单反相机可实现亚毫米级重建精度，显著优于手机相机，为实验室细观监测提供了设备选型依据。<br>
◆ 提出了一种基于RGB引导的裂缝提取方法，能够有效从背景中分离并识别潜在裂缝区域，实现缺陷形态的结构化几何表达。<br>
◆ 建立了测试前后表面变形的量化分析流程，实现了对不同加载阶段表面位移的精确测量。<br>
该工作流程灵活高分辨率，可作为LiDAR的替代方案，为未来自动化三维特征表征与材料性能评估奠定了可靠的几何基础。</details></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19693">RIPE++: Reinforced Keypoint Learning from Positive Pairs Only</a> · <a href="https://github.com/fraunhoferhhi/RIPEpp">代码</a><details><summary>摘要</summary>本文针对稀疏关键点提取与匹配中传统方法依赖精确位姿或深度监督的问题，提出RIPE++方法，核心在于重新设计强化学习奖励机制。<br>
◆奖励函数完全基于正样本对的几何一致性信号，同时推导奖励和惩罚，无需构建负样本对即可提供充分的判别性监督，显著提升训练稳定性。<br>
◆将同一RL目标扩展至匹配阶段，改造LightGlue用于弱监督训练，在MegaDepth1500上将AUC@5从56.58提升至59.65。<br>
◆仅需具有部分视觉重叠的正样本图像对即可完成全流程稀疏匹配管线的弱监督训练，大幅降低对监督信息的依赖。<br>
◆在标准基准上取得与全监督方法相当的竞争性结果，并成功应用于低纹理医学视频序列，验证了方法在标准SfM失效场景下的实用价值。</details></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18413">CoMVS-GS: Collaborative Multi-View Stereo and 3D Gaussian Splatting for Surface Reconstruction</a><details><summary>摘要</summary>CoMVS-GS提出了一种融合多视图立体视觉与3D高斯泼溅的通用表面重建框架,旨在解决弱观测和遮挡区域中高斯基元几何不一致、网格重建困难的问题。论文通过MVS密集点云初始化并预展平尺度、法线对齐方向,提供比稀疏SfM更强的几何先验,降低优化初期的歧义性。框架引入PatchMatch与3DGS的相互监督机制,使两者在深度和法线信息上相互促进,显著提升弱约束区域的几何精度。在表面提取阶段,采用Delaunay图割网格化替代传统的截断符号距离函数体素融合,降低对体素分辨率的敏感性,同时保持可见性一致的表面证据。实验表明,CoMVS-GS在物体级重建上保持竞争力,在户外大场景中显著提升了几何精度和网格紧凑性,并兼顾了高质量的渲染效果。<br>
◆ 基于MVS密集点云预展平尺度与法线对齐的高斯基元初始化策略,提供强几何先验以减少早期优化的歧义性。<br>
◆ PatchMatch-3DGS相互监督机制,通过高斯渲染的深度法线初始化PatchMatch精修,再用精修结果反向监督高斯优化。<br>
◆ 采用Delaunay图割网格化替代TSDF体素融合,降低对体素分辨率敏感性,同时保留可见性一致的表面证据。</details></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.18038">Confining density functional approach to the QCD phase diagram at low temperatures and thermal twin stars</a><details><summary>摘要</summary>本文构建了一个基于密度泛函理论的温密核物质状态方程,并通过Maxwell构造在固定熵每重子条件下实现了到退禁闭夸克物质的相变,适用于超新星爆发、中子星并合以及Q球的宇宙学演化等场景。研究中采用了新近发展的禁闭密度泛函描述夸克物质,核物质部分则使用DD2类相对论密度泛函模型。<br>
◆ 首次提出并系统分析了有限温度下&quot;热双星&quot;现象,即在临界熵每重子值以上,TOV方程解序列出现不连通的第三族分支,这一现象在零温及强色超导模型中均不存在。<br>
◆ 将热双星的出现与Seidov引力不稳定性判据联系起来,发现后者可作为寻找临界熵的有效指南。<br>
◆ 创新性地提出热双星可作为大质量蓝超巨星核坍缩超新星可爆性的判据,认为该特征是混合状态方程模型可靠性的新约束条件。<br>
◆ 据此论证强色超导模型应被排除,而中等强度的双夸克配对模型仍需进一步检验其是否满足热双星约束。<br>
此外,文章还通过将对称核物质情形下的混合状态方程与Danielewicz等人的流约束对比,揭示了退禁闭起始密度对色超导存在与否的敏感性。</details></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.18028">Initialization-Free Bundle Adjustment Revisited: A Controlled Experimental Study</a> · <a href="https://github.com/simonwebertum/InitFreeBA.git">代码</a><details><summary>摘要</summary>本文重新审视了无需初始化的光束法平差（InitFree BA）问题，针对当前基于物体空间误差（OSE）与可变投影（VarPro）的方法仅以优化成功度作为评估标准、而忽视低OSE目标值是否对应有效度量重建的局限，提出了系统性的实验分析与统一评估框架。<br>
◆ 提出结合C++实现与Blender合成数据集生成器的统一可控评估平台，提供精确真值及可调节的相机配置与观测密度<br>
◆ 揭示了&quot;优化-重建差距&quot;现象，即OSE目标值相近的射影解在度量升级后可能产生显著不同的欧式重建质量<br>
◆ 系统识别了影响重建成功的三大关键因素：初始化先验、路标点观测密度以及度量升级的稳定性<br>
◆ 指出InitFree BA的核心挑战并非最小化OSE目标函数，而是获取能够可靠升级为度量解的射影重建<br>
该工作通过基准测试、开源实现与深入分析，为这一计算机视觉领域尚未充分探索的问题奠定了更坚实的实验基础。</details></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15251">Robust structure from motion for aerial-ground images via detector-free feature matching and multi-view track refinement</a><details><summary>摘要</summary>本文针对空地图像集成三维重建中因视点、尺度和旋转剧烈变化导致的特征匹配难题,提出了一种结合旋转鲁棒无检测器匹配网络与多视图轨迹优化的增量式SfM框架。核心创新包括:<br>
◆ 旋转感知特征提取模块,采用全向状态空间块(OSS Block)沿八个对称方向选择性扫描,建模长程空间依赖并合成旋转不变特征图。<br>
◆ 多尺度注意力变换,利用四叉树注意力构建层次化token金字塔,以线性复杂度隔离高关联区域并过滤无关区域。<br>
◆ 双向特征匹配,设计对称由粗到精的对齐策略,通过互最近邻约束计算双向Softmax置信度矩阵,并用MLP回归亚像素级坐标偏移。<br>
◆ 多视图轨迹优化,采用集成索引结构评估局部空间邻近性,将离散的子轨迹链接到最高置信度锚点,确保ISfM流程中特征的稳定可重复性。在真实空地数据集上的实验表明,该方法在5°位姿误差AUC指标上较LoFTR提升93.9%,在ISfM重建精度上提升27.6%至32.7%,为空地图像高精度集成三维重建提供了可靠方案。</details></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.12442">MV2: Multi-View Multi-Vehicle Driving Dataset for Novel View Synthesis</a> · <a href="https://mv2-dataset.github.io/">代码</a><details><summary>摘要</summary>本文针对真实驾驶场景中可微渲染与新视角合成（NVS）面临的稀疏视角、动态物体和单一轨迹等难题，提出了多视角多车辆（MV2）数据集与基准测试。<br>
◆核心创新点包括：首次引入由汽车、踏板车和无人机三种载具同步采集的驾驶数据，各载具沿不同但同步的轨迹行驶，使得在一个载具的相机流上训练、在另一载具上测试成为可能，从而支持大幅视角变化下的NVS评估。<br>
◆所有序列通过Structure-from-Motion注册，并利用人工像素级对应标注验证相机位姿，确保数据质量，最终构建了包含50个高质量场景、12000张图像的基准。<br>
◆在现有NVS与相机位姿估计方法的基准测试中发现，NVS性能随视角差异增大而显著下降，且前馈式位姿估计器明显落后于基于优化的方法，凸显了MV2作为驾驶NVS严格测试床的价值。</details></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.21411">Social Graph Mamba: Forecasting Pedestrian Movements Based on Social Context</a><details><summary>摘要</summary>本文提出Social Graph Mamba（SGM）架构，将基于注意力的社会推理替换为作用于动态交互图上的选择性状态空间模型（SSM），从而在保持预测性能的同时将序列复杂度从二次降至线性，解决了传统注意力方法难以扩展的问题。该工作还针对现有方法忽视群体结构的现象，引入了社区感知机制来捕捉真实场景中的自然人群行为。<br>
◆ 引入动态交互图与社交三元组分解机制，将人群交互过程按序列逐步分解建模。<br>
◆ 设计社区感知模块，通过可微MinCut优化自动发现群体结构，并将群组归属信息同时融入嵌入空间与多模态解码器。<br>
◆ 在ETH/UCY、SDD标准基准上取得与注意力方法相当的预测准确率。<br>
◆ 首次将模型预测轨迹融入社会力模型（SFM），在真实机器人平台上完成物理部署验证，展示了方法的实用价值。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06117">Confidence matters: Leveraging Multi-view Geometric Priors for GS-based Reconstruction</a><details><summary>摘要</summary>本文针对3D高斯溅射(3DGS)在几何重建尤其是高镜面物体上表现欠佳的问题，系统研究将预测的法线和深度图等几何先验融入3DGS框架的方案。<br>
◆研究发现多视图几何预测器（如视觉几何接地Transformer VGGT）显著优于单视图方案，关键在于多视图模型天然附带置信度图，可对每像素预测进行自适应加权。<br>
◆提出基于置信度的先验融合策略，将VGGT输出的法线、深度及其置信度作为软约束嵌入3DGS优化过程，使模型在高不确定性区域保持鲁棒。<br>
◆在标准基准上的大量实验表明，该方法在重建质量上获得一致提升，并对含镜面物体的复杂场景带来尤为显著的增益。<br>
该工作揭示了多视图几何先验及置信度机制是突破3DGS几何重建瓶颈的关键路径。</details></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.05215">VLAff: Vision-Language-Affordance Model for Unified Actionable Affordances</a><details><summary>摘要</summary>本文针对从人类视频学习机器人操作技能中存在的身体差异问题，提出了一套基于自我中心视频的可操作可供性学习框架。研究者利用三维结构恢复和手部网格重建技术，从人类视频中提取出视觉可供性、抓取可供性和轨迹可供性三种与身体无关的交互表征。<br>
◆提出统一的可供性提取框架，将人类视频转化为包含交互位置、抓取方式和运动路径的完整可供性表示。<br>
◆构建大规模数据集EgoAffordance，包含20.4万条片段、560万视觉可供性以及1160万抓取与轨迹可供性标注。<br>
◆设计基于视觉-语言大模型的基础模型VLAff，通过跨模态关联学习统一预测三类可供性，并结合三维场景信息直接生成可执行动作。<br>
◆在视觉可供性预测任务上达到最优性能，并成功应用于零样本机器人操作和可供性引导的机器人学习等实际场景。</details></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.02404">Loggia dei Lanzi: AI Thermography Enhancement Comparisons through 3D Photogrammetry</a><details><summary>摘要</summary>本文以佛罗伦萨领主广场的佣兵凉廊为研究对象,于2025年12月使用FLIR T1020高清热像仪开展热成像调查,成功揭示了隐藏在灰泥层下的被封堵开口和材料过渡区域等建筑特征。在光束法平差(SfM)摄影测量流程中,系统比较了三种分辨率层级的图像——原生分辨率、FLIR硬件像素移位超分辨率(UltraMax)以及AI超分辨率模型,定量评估了不同增强方式对特征点检测和连接点生成的影响。<br>
◆首次在文化遗产热成像摄影测量工作流中,直接对比硬件微扫描(FLIR UltraMax)与AI超分辨率的实际效果差异。<br>
◆提出基于三档分辨率层级的定量评估方法,验证超分辨率细节能否转化为更密集、更精确的三维热模型。<br>
◆将研究数据整合进交互式三维档案框架及城市级扩展现实叠加应用,实现研究成果的开放共享与沉浸式展示。<br>
◆公开发布完整数据集,为人工智能与遗产热成像这一新兴交叉领域提供可复用的基准资源。</details></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.00950">Swimm3R: Splatting with Medium-aware SfM for Underwater 3D Reconstruction</a><details><summary>摘要</summary>本文提出Swimm3R，一个融合介质感知SfM与水下Beta泼溅的统一框架，旨在解决水下三维重建中因散射和衰减导致的失效问题。该方法将空中几何先验蒸馏到前馈骨干网络，并利用物理回归头同时预测水下图像形成参数、相机位姿以及恢复后的点云。针对水下场景的特殊性，进一步提出Underwater Beta Splatting，用Beta基元扩展高斯泼溅并引入散射感知几何梯度，从而实现稳定的水下几何表征。此外，作者构建了Barbados水下视频数据集用于评估。<br>
◆ 提出统一框架Swimm3R，首次将介质感知SfM与水下Beta泼溅相结合用于水下3D重建<br>
◆ 设计物理回归头，可联合预测水下成像参数、相机位姿及校正后的稠密点云<br>
◆ 提出Underwater Beta Splatting，用Beta基元替代高斯基元并加入散射感知几何梯度<br>
◆ 发布Barbados水下视频数据集，为复杂水下环境评估提供新基准<br>
实验结果表明，Swimm3R在强散射条件下能鲁棒恢复海底几何结构，重建质量较WaterSplatting平均PSNR提升1.47 dB，下游定位任务中RRA@15和RTA@15分别提升2.0和2.4个百分点。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-07">2026-07 · 26 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 26 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27194">VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion</a> · <a href="https://github.com/cvg/vidmap">代码</a><p>本文针对无约束视频的相机标定与度量位姿恢复问题,提出VidMap系统,旨在弥合现有SLAM与SfM方法之间的鸿沟。现有SLAM对初始化敏感、容易瞬态失败且通常依赖已知相机标定,而传统SfM虽支持全局优化但对视觉对称性和极端运动鲁棒性不足。本文方法将SLAM的强序列约束与离线SfM的灵活性及全局优化能力相结合,实现对任意长视频的度量重建。<br>
◆利用宽基线稠密图像匹配建立可靠的图像间关联<br>
◆将时间顺序作为一等公民用于可靠的回环检测<br>
◆在全局优化中引入单目度量深度先验以恢复尺度一致性<br>
在多个具有极端运动和视觉对称性的挑战性数据集上的实验表明,无论是否已知相机标定,该方法均显著优于当前最先进的SLAM和SfM方法。</p></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.26578">3DGBGS: 3D Granular Ball Gaussian Splatting for Compact Novel View Synthesis</a><p>本文针对基于锚点的三维高斯溅射方法中固定体素化难以适应非均匀点云分布的问题,提出3DGBGS框架,将粒度球计算思想引入三维高斯溅射中,实现了对SfM点云的自适应组织表示。方法使用较大的粒度球紧凑表示平滑冗余区域,使用较小的粒度球保留复杂几何和局部细节,从而缓解锚点数量、模型紧凑度与渲染质量之间的权衡矛盾。<br>
◆ 提出Granular Ball Anchor Initialization (GBAI),利用粒度球中心初始化锚点位置,实现紧凑的锚点布局。<br>
◆ 提出Granular Ball Scale Prior (GBSP),利用粒度球半径为高斯生成提供局部尺度先验,提升几何适应性。<br>
◆ 构建3DGBGS端到端框架,在四个基准数据集上将初始和最终锚点数量分别减少37.1%和10.0%,平均模型存储减少9.8%,同时保持相当的渲染质量。</p></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.25780">Macroscopic wall pressure and microscopic contact load in crowds without egress: social-group cohesion and boundary buffering</a><p>本文针对无疏散密集人群的机械安全风险，构建了耦合弹性重定向模型（ERM）与社会力模型（SFM）的分析框架，填补了传统疏散与避碰评估之外的力学风险研究空白。<br>
◆通过引入社会群体内聚力γ_g与墙体缓冲γ_w作为后碰撞参数，分别从宏观壁面线压力P_wall和微观最大碰撞冲量δp_max量化双重风险尺度。<br>
◆研究发现P_wall与δp_max之间存在权衡：群体内聚与壁面缓冲虽能降低壁压，但可能在中等等级引发高冲量危险窗口，γ_g→1时局部配对通过动能重分配降低冲量。<br>
◆通过有限尺度分析识别出两类相变边界——独立个体在γ_w=0.5处的磁化率跃迁相变，以及分组个体沿(1-γ_w)(1-γ_g)=0.5的磁化率发散相变并终止于临界点。<br>
◆这些相变行为仅在ERM与SFM耦合动力学中涌现，为高密度无疏散场所的人群风险缓解提供了机理性指导。</p></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.24409">Accuracy potential of visual localization exploiting high-end street-level imagery</a> · <a href="https://fhnw-muttenz-vl-dataset.github.io/">代码</a><p>本文针对视觉定位精度尚未系统评估的空白,提出了一套可扩展的视觉定位流程,并构建了公开的大规模基准数据集以验证其在测量级应用中的精度潜力。<br>
◆ 提出基于高分辨率街景影像的视觉定位流程,直接将精确地理参考影像作为场景表示,结合先验引导的参考候选筛选与在线局部SfM重建加PnP位姿估计,实现了可扩展的高精度定位。<br>
◆ 发布FHNW Muttenz数据集,覆盖10公里连续道路网,包含两次相隔约1.5年采集的高分辨率参考影像与查询序列,使用四种相机在五个场景获取数据,提供亚厘米级真值位姿。<br>
◆ 在该数据集上的实验表明,视觉定位中位精度可达平移1至5厘米、旋转0.05至0.1度,最优条件下分别低至1厘米和0.03度。<br>
研究表明视觉定位能够补充测量级GNSS定位,为消费级设备实现三维地理空间数据采集和全自动地理参考提供了可行路径。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.18005">Ergodicity of FIRE: star formation variations within and between simulated galaxies</a><p>本文研究了FIRE-2项目高分辨率模拟星系中恒星形成的遍历性,聚焦于星系偏离恒星形成主序(SFMS)的程度,以及集合平均与时间平均的恒星形成历史是否一致。<br>
◆研究发现无论采用何种SFMS定义和恒星形成示踪量,单个星系的SFMS偏差都随时间趋向遍历性行为。<br>
◆该趋势在不同形态星系中均成立,但核球主导的星系比盘主导星系表现出更小的SFMS偏差范围。<br>
◆基于短时标(10^7年)的恒星形成示踪量比长时标(10^9年)能更快地收敛到遍历性。<br>
◆研究还指出当前结论受限于样本规模,高红移演化以及活动星系核的影响有待进一步研究。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17604">Stability and Comfort in Mobile Robot-Pedestrian Interactions</a><p>本文针对公共空间移动机器人需保障行人舒适度的问题,为非完整约束移动机器人(NMR)提出了社会感知导航算法,通过理论分析、仿真标定与真实行人交互实验系统验证了其有效性。<br>
◆创新点一:将社会力模型(SFM)与投影碰撞时间社会力模型(TSFM)相结合,显式建模行人的主观安全感受,克服了传统导航算法将行人简单视为动态障碍的局限。<br>
◆创新点二:首次形式化NMR与行人及障碍物的交互过程,并在有界非被动行人假设下严格证明了系统的稳定性,填补了非完整约束机器人社会导航的理论空白。<br>
◆创新点三:构建兼顾舒适度与速度的混合代价函数进行模型标定,并通过问卷统计分析与遥控基线对比,验证了所提算法在改善行人舒适度方面相对于已有方法的显著优势。</p></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.15912">HETA++: Global Structure-from-Motion with Hybrid Explicit Translation Averaging</a><p>本文提出了一种新的混合显式平移平均框架HETA++,用于全局式SfM,旨在同时利用相对平移和特征轨迹,克服现有方法在共线相机运动下的退化问题以及对异常值的敏感性。<br>
◆首先利用全局相机旋转精化相对平移并剔除全局不一致的相对平移,提升输入数据的可靠性。<br>
◆接着采用基于凸距离的目标函数估计初始相机位置和三维点,再以非双线性角度目标函数进行精化,兼顾了收敛稳定性和几何一致性。<br>
◆针对平移平均阶段相机旋转固定导致精度受限的问题,提出通过有界角度精化和基于重投影的束调整,联合稳健地优化相机旋转与位置。<br>
◆在优化过程中筛选空间分布均衡的特征轨迹,既提升了效率也增强了鲁棒性,最终通过完整束调整获得高精度结果。<br>
大量实验表明,该方法在顺序和无序真实数据集上均优于当前最先进方法,在精度和计算效率方面均表现突出。</p></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.07168">NoDrift3R: Raymap-Guided Coupling for Drift-Robust Unposed Feed-Forward 3D Reconstruction</a> · <a href="https://xiangyu1sun.github.io/NoDrift3R-project-page/">代码</a><p>该论文针对无位姿前馈三维高斯溅射在长序列中因位姿漂移导致重建质量退化的问题，提出了一种几何与外观显式协同的新框架。作者识别出位姿累积漂移是制约性能的主要瓶颈，并指出SfM伪真值引入传感器噪声、纯渲染监督易陷入局部最优等矛盾。<br>
◆ 提出Raymap-Guided Coupling Module（RGC）模块，将高斯中心锚定到光线图诱导的几何上，在统一目标下联合优化RGB重建、光线图一致性与相机正则化，形成几何与外观之间的双向反馈循环。<br>
◆ 设计Dual-Frequency Viewpoint Scheduling策略，结合由易到难的间隔扩展与短间隔对回放，稳定长时序学习过程。<br>
在域内和跨域数据集上的大量实验表明，该方法在渲染质量与位姿估计上均取得一致提升，长序列鲁棒性显著增强，验证了几何-外观显式协同是实现可扩展、无漂移无位姿前馈三维重建的关键。</p></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14481">Immediate 3D Gaussian Splat Reconstruction of Unordered Input with Global Consistency</a><p>本文针对3D高斯溅射(3DGS)重建中乱序输入与即时反馈难以兼顾的问题，提出首个支持乱序图像输入并保持全局一致性的即时重建框架。该方法通过复用视觉位置识别模型与构建共视性图，实现乱序序列的快速匹配与高连通关键帧筛选，并结合GPU优化和精心设计的高斯基元放置策略，保证局部重建的效率与质量。<br>
◆ 提出基于视觉位置识别与共视性图的乱序图像快速匹配方法，并发现高连通关键帧的选择还能进一步提升有序序列的重建质量。<br>
◆ 提出基于共视性图的聚类式回环闭合策略，无需依赖顺序输入即可实现高效的全局一致性优化。<br>
◆ 引入渐进式层次结构，使方法能够扩展到包含数千张图像的大规模场景，同时兼顾效率与视觉质量。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.11285">SalientGS: Unified SfM-to-3DGS with Importance-Guided MCMC Gaussian Allocation</a> · <a href="https://github.com/Six-Bit-TX/SalientGS">代码</a><p>SalientGS提出了一种统一的SfM到3D高斯溅射（3DGS）的端到端重建流水线，旨在消除传统3D场景重建中昂贵的SfM预处理和冻结位姿接口的瓶颈。其核心创新在于引入了重要性引导的MCMC高斯分配策略，通过聚合多视图残差来计算每个高斯点的欠拟合度和冗余度信号。系统利用这些信号构建平滑的重要性加权采样分布，使得高斯点的生成和重定位偏向欠拟合区域，从而在不改基础随机梯度朗之万动力学的前提下，将渲染能力从已拟合良好的区域重新分配到欠拟合区域。SalientGS能够在15分钟内完成端到端重建，并在感知质量上达到最先进水平。<br>
◆统一了SfM与3DGS流水线，实现了无需外部预处理的高效端到端三维重建。<br>
◆通过多视图残差聚合定义高斯点的重要性信号（欠拟合度与冗余度），实现细粒度的容量分配。<br>
◆在保留SGLD框架的基础上，以重要性加权采样分布引导MCMC的生灭与重定位过程，避免了底层动力学修改。</p></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.10925">Mapping Pamir: Multi-Session Visual-Inertial SLAM and 3D Reconstruction of an Underwater Shipwreck</a><p>本文针对水下船骸等复杂环境的多会话三维重建难题，提出了一套基于低成本运动相机的多会话水下建图框架。该框架将SVIn2视觉惯性SLAM与COLMAP SfM相结合，利用SVIn2生成每段会话的相机轨迹与稀疏重建，再通过COLMAP进行全局优化并生成稠密三维模型。<br>
◆ 创新性地融合了潜水电脑的水深数据与视觉惯性信息，增强了水下场景的尺度估计与几何约束。<br>
◆ 提出利用固定位置的标定靶估计不同会话间的坐标变换矩阵，实现了多会话数据的统一配准。<br>
◆ 首次对巴巴多斯近海Pamir沉船的外部与可进入内部进行完整多会话建图，其中第三会话采用双相机不同视场配置以兼顾全局覆盖与细节捕获。</p></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.06143">Deep far-UV observations of the ELAIS N1 field using AstroSat: Source catalogue, spectral energy distribution modelling and star formation</a><p>本文利用AstroSat卫星上的紫外成像望远镜(UVIT)对ELAIS N1深场进行了F154W波段(far-UV)的深度观测,总曝光时间达30千秒,通过CCDLAB v3.0进行数据处理,获得了1637个3σ和458个5σ的FUV源目录,极限星等分别为25.69和25.13 mag(AB),为该天区提供了目前最深的FUV测光数据。<br>
◆ 基于多波段交叉匹配,结合光学和红外数据以及光谱/测光红移,采用多波段判据剔除活动星系核(AGN),构建了清洁的恒星形成星系样本。<br>
◆ 使用CIGALE进行SED建模,采用延迟型恒星形成历史(可叠加晚期暴发)、Bruzual &amp; Charlot恒星 population合成、Calzetti消光和SKIRTOR AGN模块,系统地推导了样本的恒星形成率(SFR)、总恒星质量和年轻恒星质量随红移的演化。<br>
研究发现SFR随红移单调上升,符合恒星形成主序(SFMS)的演化趋势,同时年轻质量与总质量比值在0&lt;z≲0.76范围内近似为常数,表明样本中的星系主要以自调节的稳态恒星形成为主,而非星暴主导的演化模式。</p></td></tr>
<tr><td>2026.07.11</td><td><a href="https://arxiv.org/pdf/2607.10374">Navigating the Crowd: Non-linear MPC with Social Forces Dynamics for Human-Aware Robot Navigation</a><p>本文针对人机共融环境中机器人安全且符合社会规范的导航问题，提出了SFM-NMPC框架，将社会力模型(SFM)与非线性模型预测控制(NMPC)深度融合。其核心思想是在优化循环内嵌入对周围行人运动轨迹的预测，使控制器能够联合预测人与机器人在预测时域内的运动，从而实现具有社会意识的规划。<br>
◆将社会力模型集成到NMPC的动态模型中，在优化循环内直接预测行人轨迹，实现人机轨迹的联合优化。<br>
◆设计了针对性的社会成本函数，引导优化过程产生尊重个人空间、符合人类舒适度要求的行为。<br>
◆在增加模型复杂度的同时，通过高效求解实现20Hz的实时控制，满足实际部署需求。<br>
◆在拥挤环境仿真中验证了方法在社会合规性指标上优于现有先进方法，并通过消融实验证明了嵌入式SFM动力学和社会成本项的贡献。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09507">DGSfM: Depth-Guided Scale-Aware Global Structure-from-Motion</a> · <a href="https://github.com/sithu31296/DGSfM">代码</a><p>本文提出DGSfM,一种深度感知的全局SfM流水线,旨在解决传统全局SfM在基线估计噪声和视图图约束弱时定位不稳定、以及视觉模糊对产生虚假边导致重建退化的问题。论文的核心思路是引入单目深度图作为可扩展先验,同时保留显式多视图优化。<br>
◆ 提出深度感知的相对位姿求解器,将原本尺度模糊的极线约束转化为尺度感知的相对位姿约束,使全局定位摆脱对噪声基线估计的依赖。<br>
◆ 通过视图图过滤和基于深度一致性的匹配剪枝,抑制在极线几何下看似合理但实际错误的边和匹配,提升鲁棒性。<br>
◆ 设计全局尺度平均和深度引导的位姿-点初始化策略,将各图像的单目深度图对齐到统一重建尺度,并为全局定位与光束法平差提供稳定初值。<br>
在ETH3D和IMC2021上的实验表明,DGSfM在稀疏和稠密匹配前端下均持续优于强基线全局SfM方法,在位姿精度上取得显著提升。代码已开源,具有较好的实用价值。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09503">What VGGT Knows About Overlap: Probing Geometric Foundation Models for Co-Visibility</a><p>针对3D重建中图像对共视性判断这一基础难题，本文首次揭示几何基础模型VGGT无需任何监督即可隐式编码共视性信息。<br>
◆ 发现VGGT内部存在类大语言模型的层次化表征结构：早期层构建三维场景表征，后期层专门作为共视性推理器。<br>
◆ 识别出第L17层作为稳定的&quot;负锚点&quot;，能一致地将非共视图像对分离路由，为几何基础模型的层专业化提供了任务驱动的实证证据。<br>
◆ 提出Co-VGGT方法，冻结VGGT主体，仅训练轻量化的层级混合专家头（参数少于7.5M），将每层视为针对不同输入对自适应加权的专门专家。<br>
◆ 在Co-VisiON基准上，Co-VGGT超越人工标注基线，比先前工作提升超过25%的图像对准确率和10%的多视角准确率，且预测高度校准（ECE=0.030），可直接作为边权重用于下游SfM和SLAM流程而无需后处理校正。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09225">Glob3R: Global Structure-from-Motion with 3D Foundation Models</a> · <a href="https://junyuandeng.github.io/Glob3r">代码</a><p>Glob3R提出了一种基于3D基础模型（如VGGT）的全局SfM风格重建方法，旨在解决现有前馈方法在大规模或无序图像集上精度不足、容易产生漂移和不一致性的问题。该方法冻结Pi3X骨干网络，新增轻量级稠密匹配头来预测参考帧与相邻视图之间的图像warp，并将其转化为稀疏但可靠的多视图特征轨迹，作为全局优化的对应约束。<br>
◆ 基于3D基础模型的前馈预测，并设计稠密匹配头将warps转化为多视图特征轨迹，提供全局优化的对应关系约束<br>
◆ 提出基于关键帧的滑动窗口关联策略，通过跨窗口传播轨迹和相对位姿，实现可扩展的大规模重建<br>
◆ 引入全局运动平均和光束法平差，对相机位姿进行全局优化以减少尺度不一致，并恢复稠密场景几何<br>
在室内、室外、大规模驾驶和无序SfM基准上的实验表明，Glob3R在鲁棒性和精度上均优于前馈基础模型基线和近期可扩展重建方法，同时比经典SfM流水线更稳健，其精化后的位姿还提升了神经渲染质量，验证了基础模型先验与全局几何优化相结合的优势。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09192">Empirical Pedestrian Safety Assessment in a Mobile Robot Using a Predictive Social Force Model</a><p>本文针对移动机器人在人行道与行人共享场景下的安全问题,系统比较了社会力模型(SFM)及其改进变体的安全性能。研究在非完整约束移动机器人平台上实现了SFM、TSFM、PSFM和PTSFM四种模型,并通过面对行人的真实实验场景,结合客观指标与主观问卷进行综合评估。实验结果表明,基于PTTC的导航方法能够显著提升安全性能,而预测机制的贡献有限且仅在部分子指标中偶有体现;Mann-Whitney检验显示主观评分在预测与非预测方法间无显著差异。<br>
创新点如下:<br>
◆提出预测型社会力模型PSFM,通过对有限时间范围内社会力向量进行预测积分,扩展了传统SFM的前瞻能力。<br>
◆提出预测型TSFM即PTSFM,将预测机制与PTTC安全约束相结合,构建双重安全增强的导航框架。<br>
◆首次在真实移动机器人平台上对SFM、TSFM、PSFM、PTSFM四种变体进行系统的客观与主观安全对比实验,填补了该领域实证研究的空白。<br>
◆建立了多维度评估体系,融合最小PTTC、平均速度、最小距离、横向距离、最大轨迹曲率等客观指标与李克特量表主观舒适度评分,实现了行人安全的主客观统一衡量。</p></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.08749">Deep Spectroscopic Follow-Up of Maisie&#x27;s Galaxy -- A Typical Galaxy in the Early Universe</a><p>本文对高红移星系Maisie&#x27;s Galaxy进行了深度光谱观测研究,结合JWST两个Cycle 3 NIRSpec G395M项目共19小时曝光以及MIRI/LRS观测数据。主要贡献和创新点包括:<br>
◆通过超深光谱观测获得了该星系更精确的红移测量值z = 11.408 ± 0.005,验证其为z&gt;10的遥远星系。<br>
◆首次基于[OII]双线测量了该星系的电子密度和恒星形成率,发现其位于恒星形成主序上,表明早期宇宙中存在典型而非极端的星系。<br>
◆通过[OIII]和[NeIII]发射线推导出log(Ne3O2)和log(O32)等关键电离参数,进一步估算了金属丰度约为0.17倍太阳丰度。<br>
◆将光谱测量结果与SED拟合结果进行比较,为早期星系性质的多方法交叉验证提供了重要参考。<br>
研究指出,未来需要对更多高红移星系开展更深的观测,以更全面地理解早期宇宙星系的平均性质,纠正以往因亮源主导而产生的偏差。</p></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2606.27071">PanoImager: Geometry-Guided Novel View Synthesis and Reconstruction from Sparse Panoramic Views</a><p>◆ PanoImager针对稀疏全景图在旋转主导、弱视差场景下SfM/SLAM初始化不稳定的问题，提出了一个无需SfM的三维重建框架。<br>
◆ 方法将全景图分解为局部透视视图，并利用前馈式位姿与深度先验提供初始几何约束。<br>
◆ 通过几何条件扩散模型合成辅助新视角，补充稀疏输入中缺失的观测信息。<br>
◆ 结合深度引导的3D Gaussian Splatting优化，提升跨视角一致性并稳定重建过程。<br>
◆ 实验表明，该方法在极端稀疏全景输入下具有更好的鲁棒性，可作为SfM/SLAM失败时的离线地图细化组件。</p></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07122">The MAGPI Survey: Evidence for Non-Universal Resolved Dust Attenuation Relations Beyond the Local Universe</a><p>本文基于MAGPI巡天(z=0.25-0.42)中178个星系的巴耳末减幅图,系统研究了中等红移下尘埃消光A_V与恒星形成率面密度Σ_SFR之间的空间分辨关系,并与本地MaNGA样本对比。<br>
◆ 研究发现两者均存在A_V-Σ_SFR正相关,但MAGPI星系在固定Σ_SFR下消光系统性偏高...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04722">Reference-Induced Consensus for Selective Posed-Reference Visual Localization</a> · <a href="https://github.com/SNU-DLLAB/ric_loc">代码</a><p>本文提出RIC-Loc,一种无需场景训练和无SfM点云地图的姿态参考视觉定位方法,利用冻结的VGGT网络对查询图像和选定参考图像预测相机位姿、深度及跨图像轨迹特征。<br>
◆每个参考图像独立诱导一个SE(3)位姿假设,通过鲁棒共识机制估计最终查询位姿,完全绕过传统2D-3D匹配与PnP求解流程<br>
◆保留的多假设结构衍生出两种可靠性评分:空间分散度评分和轨迹条件协方差评分,无需真值即可实现失败检测<br>
◆在室内、室外及大场景低纹理基准上,两种评分具有互补性:纹理丰富场景下联合策略最优,低纹理场景下协方差评分表现更佳<br>
◆基于假设的评分在失败检测任务中持续优于标准检索分数差和随机排序,且无需逐场景训练即可达到与结构化定位方法相当的精度<br>
◆为姿态参考视觉定位提供了一种有效的选择性运行机制,代码已开源。</p></td></tr>
<tr><td>2026.07.04</td><td><a href="https://arxiv.org/pdf/2607.03855">PRISM3D: Probabilistic Refinement and Robust Initialization for Physically Consistent Scene Modeling under Extreme Motion Blur</a><p>本文针对极端运动模糊图像下的盲三维场景重建难题,提出统一框架PRISM3D,突破了传统SfM在严重退化输入下失效的瓶颈。其核心创新与贡献如下:<br>
◆ 提出基于VGGSfM密集跟踪的鲁棒初始化策略,在特征匹配失败的极端模糊条件下恢复全局拓扑,是首个有效利用该范式从极端运动模糊引导3D高斯泼溅自举的工作。<br>
◆ 提出概率-物理耦合优化方案,采用MCMC进行几何概率致密化以稳健填充稀疏先验,同时通过连续贝塞尔轨迹建模物理图像形成过程,有效避免确定性优化发散。<br>
◆ 进一步提出多模态扩展PRISM3D-E,融合高时间分辨率事件流作为结构先验,显著提升重建保真度。<br>
◆ 同步贡献了PRISM3D-E基准数据集,填补了严重退化条件下配对事件流数据缺失的空白。<br>
大量实验表明,所提RGB单模态框架与多模态扩展均建立了新的最先进性能。</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03209">Fast 3D Foundation Model Initialized Gaussian Splatting</a><p>本文提出了一种无需传统SfM的快速3D高斯泼溅重建方法,利用3D基础模型进行相机位姿和点云的初始化,并通过深度引导损失函数联合优化位姿与高斯基元,显著提升了收敛速度。实验表明,该方法在Mip-NeRF 360、Tanks and Temples和RobustNeRF数据集上取得了23.61 dB PSNR和0.19 LPIPS的竞争性重建质量,同时将训练时间压缩至每个场景约三分钟,适用于机器人、VR和自动驾驶等近实时应用场景。<br>
◆ 采用3D基础模型替代传统SfM进行相机位姿和点云初始化,摆脱了对COLMAP等耗时预处理流程的依赖。<br>
◆ 提出深度引导损失函数,实现相机位姿与高斯基元的联合优化,即使在50-60张稀疏视角的粗略初始化下也能快速收敛。<br>
◆ 引入基于MLP的位姿精修模块,结合基础模型的深度监督,在稀疏视角场景下进一步提升重建质量。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.00579">EPO: Boosting 3D Foundation Models with Edge-based Pose Optimization</a><p>本文提出Edge-based Pose Optimization (EPO)，一种无轨迹的几何优化框架，用于提升3D基础模型生成的运动恢复结构重建质量。传统3D基础模型通过跳过特征提取与匹配实现快速推理，但几何精度不足；常规光束法平差后处理需重建特征轨迹，丧失了速度优势。<br>
◆ 创新性地以边缘图对齐作为几何优化的代理信号，完全绕开特征提取和轨迹构建过程，保留了基础模型的推理速度优势。<br>
◆ 设计了完全可微的优化框架，无需显式特征对应关系即可实现端到端的位姿精化。<br>
◆ 在多个数据集和任务上的实验表明，EPO在精度上匹配甚至超越类光束法平差方法，同时显著降低运行时间和内存占用。<br>
◆ 极小的内存占用使EPO可在消费级硬件上运行，突破了传统精化方法的硬件限制，具有更强的实用性和可及性。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2606.31979">Planar-SfM: Camera Pose Estimation via Homography Graph Embeddings</a><p>◆论文提出Planar-SfM，将传统SfM中被视为退化问题的平面场景转化为可利用的几何约束来源。<br>
◆其核心思想是利用多视图中每个可见平面，通过单应性分解独立估计相对相机位姿。<br>
◆方法构建基于单应性估计的位姿图，并引入谱嵌入来识别和剔除不可靠边。<br>
◆该框架可将几何与视觉一致性映射到实线上，从而高效提取最大一致生成树用于位姿恢复。<br>
◆实验表明，该方法在篮球场等高度平面场景中显著优于传统方法，同时在IMC Phototourism等通用三维场景中达到或超过现有最优水平。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2606.31077">AnyMatch: Supercharging Universal Multi-Modal Image Matching with Large-Scale Single-View Images</a><p>◆ AnyMatch提出一种利用海量单视图图像生成多模态匹配训练数据的新框架，显著降低对昂贵真实几何标注数据的依赖。<br>
◆ 它结合单目深度估计、3D重投影、扩散式修复和跨模态图像翻译，合成具有多视角、多模态特征的图像对。<br>
◆ 其关键创新在于通过显式3D重投影生成严格满足几何一致性的标注，避免SfM-MVS流程中的误差累积。<br>
◆ 该框架具备强可扩展性，可通过输入图像和相机参数控制场景多样性与匹配难度。<br>
◆ 作者构建了大规模合成数据集Any-syn，并验证其能显著提升LoFTR、EDM、RoMa等模型在多模态匹配任务中的泛化性和鲁棒性。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27194">VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion</a> · <a href="https://github.com/cvg/vidmap">代码</a><details><summary>摘要</summary>本文针对无约束视频的相机标定与度量位姿恢复问题,提出VidMap系统,旨在弥合现有SLAM与SfM方法之间的鸿沟。现有SLAM对初始化敏感、容易瞬态失败且通常依赖已知相机标定,而传统SfM虽支持全局优化但对视觉对称性和极端运动鲁棒性不足。本文方法将SLAM的强序列约束与离线SfM的灵活性及全局优化能力相结合,实现对任意长视频的度量重建。<br>
◆利用宽基线稠密图像匹配建立可靠的图像间关联<br>
◆将时间顺序作为一等公民用于可靠的回环检测<br>
◆在全局优化中引入单目度量深度先验以恢复尺度一致性<br>
在多个具有极端运动和视觉对称性的挑战性数据集上的实验表明,无论是否已知相机标定,该方法均显著优于当前最先进的SLAM和SfM方法。</details></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.26578">3DGBGS: 3D Granular Ball Gaussian Splatting for Compact Novel View Synthesis</a><details><summary>摘要</summary>本文针对基于锚点的三维高斯溅射方法中固定体素化难以适应非均匀点云分布的问题,提出3DGBGS框架,将粒度球计算思想引入三维高斯溅射中,实现了对SfM点云的自适应组织表示。方法使用较大的粒度球紧凑表示平滑冗余区域,使用较小的粒度球保留复杂几何和局部细节,从而缓解锚点数量、模型紧凑度与渲染质量之间的权衡矛盾。<br>
◆ 提出Granular Ball Anchor Initialization (GBAI),利用粒度球中心初始化锚点位置,实现紧凑的锚点布局。<br>
◆ 提出Granular Ball Scale Prior (GBSP),利用粒度球半径为高斯生成提供局部尺度先验,提升几何适应性。<br>
◆ 构建3DGBGS端到端框架,在四个基准数据集上将初始和最终锚点数量分别减少37.1%和10.0%,平均模型存储减少9.8%,同时保持相当的渲染质量。</details></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.25780">Macroscopic wall pressure and microscopic contact load in crowds without egress: social-group cohesion and boundary buffering</a><details><summary>摘要</summary>本文针对无疏散密集人群的机械安全风险，构建了耦合弹性重定向模型（ERM）与社会力模型（SFM）的分析框架，填补了传统疏散与避碰评估之外的力学风险研究空白。<br>
◆通过引入社会群体内聚力γ_g与墙体缓冲γ_w作为后碰撞参数，分别从宏观壁面线压力P_wall和微观最大碰撞冲量δp_max量化双重风险尺度。<br>
◆研究发现P_wall与δp_max之间存在权衡：群体内聚与壁面缓冲虽能降低壁压，但可能在中等等级引发高冲量危险窗口，γ_g→1时局部配对通过动能重分配降低冲量。<br>
◆通过有限尺度分析识别出两类相变边界——独立个体在γ_w=0.5处的磁化率跃迁相变，以及分组个体沿(1-γ_w)(1-γ_g)=0.5的磁化率发散相变并终止于临界点。<br>
◆这些相变行为仅在ERM与SFM耦合动力学中涌现，为高密度无疏散场所的人群风险缓解提供了机理性指导。</details></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.24409">Accuracy potential of visual localization exploiting high-end street-level imagery</a> · <a href="https://fhnw-muttenz-vl-dataset.github.io/">代码</a><details><summary>摘要</summary>本文针对视觉定位精度尚未系统评估的空白,提出了一套可扩展的视觉定位流程,并构建了公开的大规模基准数据集以验证其在测量级应用中的精度潜力。<br>
◆ 提出基于高分辨率街景影像的视觉定位流程,直接将精确地理参考影像作为场景表示,结合先验引导的参考候选筛选与在线局部SfM重建加PnP位姿估计,实现了可扩展的高精度定位。<br>
◆ 发布FHNW Muttenz数据集,覆盖10公里连续道路网,包含两次相隔约1.5年采集的高分辨率参考影像与查询序列,使用四种相机在五个场景获取数据,提供亚厘米级真值位姿。<br>
◆ 在该数据集上的实验表明,视觉定位中位精度可达平移1至5厘米、旋转0.05至0.1度,最优条件下分别低至1厘米和0.03度。<br>
研究表明视觉定位能够补充测量级GNSS定位,为消费级设备实现三维地理空间数据采集和全自动地理参考提供了可行路径。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.18005">Ergodicity of FIRE: star formation variations within and between simulated galaxies</a><details><summary>摘要</summary>本文研究了FIRE-2项目高分辨率模拟星系中恒星形成的遍历性,聚焦于星系偏离恒星形成主序(SFMS)的程度,以及集合平均与时间平均的恒星形成历史是否一致。<br>
◆研究发现无论采用何种SFMS定义和恒星形成示踪量,单个星系的SFMS偏差都随时间趋向遍历性行为。<br>
◆该趋势在不同形态星系中均成立,但核球主导的星系比盘主导星系表现出更小的SFMS偏差范围。<br>
◆基于短时标(10^7年)的恒星形成示踪量比长时标(10^9年)能更快地收敛到遍历性。<br>
◆研究还指出当前结论受限于样本规模,高红移演化以及活动星系核的影响有待进一步研究。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17604">Stability and Comfort in Mobile Robot-Pedestrian Interactions</a><details><summary>摘要</summary>本文针对公共空间移动机器人需保障行人舒适度的问题,为非完整约束移动机器人(NMR)提出了社会感知导航算法,通过理论分析、仿真标定与真实行人交互实验系统验证了其有效性。<br>
◆创新点一:将社会力模型(SFM)与投影碰撞时间社会力模型(TSFM)相结合,显式建模行人的主观安全感受,克服了传统导航算法将行人简单视为动态障碍的局限。<br>
◆创新点二:首次形式化NMR与行人及障碍物的交互过程,并在有界非被动行人假设下严格证明了系统的稳定性,填补了非完整约束机器人社会导航的理论空白。<br>
◆创新点三:构建兼顾舒适度与速度的混合代价函数进行模型标定,并通过问卷统计分析与遥控基线对比,验证了所提算法在改善行人舒适度方面相对于已有方法的显著优势。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.15912">HETA++: Global Structure-from-Motion with Hybrid Explicit Translation Averaging</a><details><summary>摘要</summary>本文提出了一种新的混合显式平移平均框架HETA++,用于全局式SfM,旨在同时利用相对平移和特征轨迹,克服现有方法在共线相机运动下的退化问题以及对异常值的敏感性。<br>
◆首先利用全局相机旋转精化相对平移并剔除全局不一致的相对平移,提升输入数据的可靠性。<br>
◆接着采用基于凸距离的目标函数估计初始相机位置和三维点,再以非双线性角度目标函数进行精化,兼顾了收敛稳定性和几何一致性。<br>
◆针对平移平均阶段相机旋转固定导致精度受限的问题,提出通过有界角度精化和基于重投影的束调整,联合稳健地优化相机旋转与位置。<br>
◆在优化过程中筛选空间分布均衡的特征轨迹,既提升了效率也增强了鲁棒性,最终通过完整束调整获得高精度结果。<br>
大量实验表明,该方法在顺序和无序真实数据集上均优于当前最先进方法,在精度和计算效率方面均表现突出。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.07168">NoDrift3R: Raymap-Guided Coupling for Drift-Robust Unposed Feed-Forward 3D Reconstruction</a> · <a href="https://xiangyu1sun.github.io/NoDrift3R-project-page/">代码</a><details><summary>摘要</summary>该论文针对无位姿前馈三维高斯溅射在长序列中因位姿漂移导致重建质量退化的问题，提出了一种几何与外观显式协同的新框架。作者识别出位姿累积漂移是制约性能的主要瓶颈，并指出SfM伪真值引入传感器噪声、纯渲染监督易陷入局部最优等矛盾。<br>
◆ 提出Raymap-Guided Coupling Module（RGC）模块，将高斯中心锚定到光线图诱导的几何上，在统一目标下联合优化RGB重建、光线图一致性与相机正则化，形成几何与外观之间的双向反馈循环。<br>
◆ 设计Dual-Frequency Viewpoint Scheduling策略，结合由易到难的间隔扩展与短间隔对回放，稳定长时序学习过程。<br>
在域内和跨域数据集上的大量实验表明，该方法在渲染质量与位姿估计上均取得一致提升，长序列鲁棒性显著增强，验证了几何-外观显式协同是实现可扩展、无漂移无位姿前馈三维重建的关键。</details></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14481">Immediate 3D Gaussian Splat Reconstruction of Unordered Input with Global Consistency</a><details><summary>摘要</summary>本文针对3D高斯溅射(3DGS)重建中乱序输入与即时反馈难以兼顾的问题，提出首个支持乱序图像输入并保持全局一致性的即时重建框架。该方法通过复用视觉位置识别模型与构建共视性图，实现乱序序列的快速匹配与高连通关键帧筛选，并结合GPU优化和精心设计的高斯基元放置策略，保证局部重建的效率与质量。<br>
◆ 提出基于视觉位置识别与共视性图的乱序图像快速匹配方法，并发现高连通关键帧的选择还能进一步提升有序序列的重建质量。<br>
◆ 提出基于共视性图的聚类式回环闭合策略，无需依赖顺序输入即可实现高效的全局一致性优化。<br>
◆ 引入渐进式层次结构，使方法能够扩展到包含数千张图像的大规模场景，同时兼顾效率与视觉质量。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.11285">SalientGS: Unified SfM-to-3DGS with Importance-Guided MCMC Gaussian Allocation</a> · <a href="https://github.com/Six-Bit-TX/SalientGS">代码</a><details><summary>摘要</summary>SalientGS提出了一种统一的SfM到3D高斯溅射（3DGS）的端到端重建流水线，旨在消除传统3D场景重建中昂贵的SfM预处理和冻结位姿接口的瓶颈。其核心创新在于引入了重要性引导的MCMC高斯分配策略，通过聚合多视图残差来计算每个高斯点的欠拟合度和冗余度信号。系统利用这些信号构建平滑的重要性加权采样分布，使得高斯点的生成和重定位偏向欠拟合区域，从而在不改基础随机梯度朗之万动力学的前提下，将渲染能力从已拟合良好的区域重新分配到欠拟合区域。SalientGS能够在15分钟内完成端到端重建，并在感知质量上达到最先进水平。<br>
◆统一了SfM与3DGS流水线，实现了无需外部预处理的高效端到端三维重建。<br>
◆通过多视图残差聚合定义高斯点的重要性信号（欠拟合度与冗余度），实现细粒度的容量分配。<br>
◆在保留SGLD框架的基础上，以重要性加权采样分布引导MCMC的生灭与重定位过程，避免了底层动力学修改。</details></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.10925">Mapping Pamir: Multi-Session Visual-Inertial SLAM and 3D Reconstruction of an Underwater Shipwreck</a><details><summary>摘要</summary>本文针对水下船骸等复杂环境的多会话三维重建难题，提出了一套基于低成本运动相机的多会话水下建图框架。该框架将SVIn2视觉惯性SLAM与COLMAP SfM相结合，利用SVIn2生成每段会话的相机轨迹与稀疏重建，再通过COLMAP进行全局优化并生成稠密三维模型。<br>
◆ 创新性地融合了潜水电脑的水深数据与视觉惯性信息，增强了水下场景的尺度估计与几何约束。<br>
◆ 提出利用固定位置的标定靶估计不同会话间的坐标变换矩阵，实现了多会话数据的统一配准。<br>
◆ 首次对巴巴多斯近海Pamir沉船的外部与可进入内部进行完整多会话建图，其中第三会话采用双相机不同视场配置以兼顾全局覆盖与细节捕获。</details></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.06143">Deep far-UV observations of the ELAIS N1 field using AstroSat: Source catalogue, spectral energy distribution modelling and star formation</a><details><summary>摘要</summary>本文利用AstroSat卫星上的紫外成像望远镜(UVIT)对ELAIS N1深场进行了F154W波段(far-UV)的深度观测,总曝光时间达30千秒,通过CCDLAB v3.0进行数据处理,获得了1637个3σ和458个5σ的FUV源目录,极限星等分别为25.69和25.13 mag(AB),为该天区提供了目前最深的FUV测光数据。<br>
◆ 基于多波段交叉匹配,结合光学和红外数据以及光谱/测光红移,采用多波段判据剔除活动星系核(AGN),构建了清洁的恒星形成星系样本。<br>
◆ 使用CIGALE进行SED建模,采用延迟型恒星形成历史(可叠加晚期暴发)、Bruzual &amp; Charlot恒星 population合成、Calzetti消光和SKIRTOR AGN模块,系统地推导了样本的恒星形成率(SFR)、总恒星质量和年轻恒星质量随红移的演化。<br>
研究发现SFR随红移单调上升,符合恒星形成主序(SFMS)的演化趋势,同时年轻质量与总质量比值在0&lt;z≲0.76范围内近似为常数,表明样本中的星系主要以自调节的稳态恒星形成为主,而非星暴主导的演化模式。</details></td></tr>
<tr><td>2026.07.11</td><td><a href="https://arxiv.org/pdf/2607.10374">Navigating the Crowd: Non-linear MPC with Social Forces Dynamics for Human-Aware Robot Navigation</a><details><summary>摘要</summary>本文针对人机共融环境中机器人安全且符合社会规范的导航问题，提出了SFM-NMPC框架，将社会力模型(SFM)与非线性模型预测控制(NMPC)深度融合。其核心思想是在优化循环内嵌入对周围行人运动轨迹的预测，使控制器能够联合预测人与机器人在预测时域内的运动，从而实现具有社会意识的规划。<br>
◆将社会力模型集成到NMPC的动态模型中，在优化循环内直接预测行人轨迹，实现人机轨迹的联合优化。<br>
◆设计了针对性的社会成本函数，引导优化过程产生尊重个人空间、符合人类舒适度要求的行为。<br>
◆在增加模型复杂度的同时，通过高效求解实现20Hz的实时控制，满足实际部署需求。<br>
◆在拥挤环境仿真中验证了方法在社会合规性指标上优于现有先进方法，并通过消融实验证明了嵌入式SFM动力学和社会成本项的贡献。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09507">DGSfM: Depth-Guided Scale-Aware Global Structure-from-Motion</a> · <a href="https://github.com/sithu31296/DGSfM">代码</a><details><summary>摘要</summary>本文提出DGSfM,一种深度感知的全局SfM流水线,旨在解决传统全局SfM在基线估计噪声和视图图约束弱时定位不稳定、以及视觉模糊对产生虚假边导致重建退化的问题。论文的核心思路是引入单目深度图作为可扩展先验,同时保留显式多视图优化。<br>
◆ 提出深度感知的相对位姿求解器,将原本尺度模糊的极线约束转化为尺度感知的相对位姿约束,使全局定位摆脱对噪声基线估计的依赖。<br>
◆ 通过视图图过滤和基于深度一致性的匹配剪枝,抑制在极线几何下看似合理但实际错误的边和匹配,提升鲁棒性。<br>
◆ 设计全局尺度平均和深度引导的位姿-点初始化策略,将各图像的单目深度图对齐到统一重建尺度,并为全局定位与光束法平差提供稳定初值。<br>
在ETH3D和IMC2021上的实验表明,DGSfM在稀疏和稠密匹配前端下均持续优于强基线全局SfM方法,在位姿精度上取得显著提升。代码已开源,具有较好的实用价值。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09503">What VGGT Knows About Overlap: Probing Geometric Foundation Models for Co-Visibility</a><details><summary>摘要</summary>针对3D重建中图像对共视性判断这一基础难题，本文首次揭示几何基础模型VGGT无需任何监督即可隐式编码共视性信息。<br>
◆ 发现VGGT内部存在类大语言模型的层次化表征结构：早期层构建三维场景表征，后期层专门作为共视性推理器。<br>
◆ 识别出第L17层作为稳定的&quot;负锚点&quot;，能一致地将非共视图像对分离路由，为几何基础模型的层专业化提供了任务驱动的实证证据。<br>
◆ 提出Co-VGGT方法，冻结VGGT主体，仅训练轻量化的层级混合专家头（参数少于7.5M），将每层视为针对不同输入对自适应加权的专门专家。<br>
◆ 在Co-VisiON基准上，Co-VGGT超越人工标注基线，比先前工作提升超过25%的图像对准确率和10%的多视角准确率，且预测高度校准（ECE=0.030），可直接作为边权重用于下游SfM和SLAM流程而无需后处理校正。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09225">Glob3R: Global Structure-from-Motion with 3D Foundation Models</a> · <a href="https://junyuandeng.github.io/Glob3r">代码</a><details><summary>摘要</summary>Glob3R提出了一种基于3D基础模型（如VGGT）的全局SfM风格重建方法，旨在解决现有前馈方法在大规模或无序图像集上精度不足、容易产生漂移和不一致性的问题。该方法冻结Pi3X骨干网络，新增轻量级稠密匹配头来预测参考帧与相邻视图之间的图像warp，并将其转化为稀疏但可靠的多视图特征轨迹，作为全局优化的对应约束。<br>
◆ 基于3D基础模型的前馈预测，并设计稠密匹配头将warps转化为多视图特征轨迹，提供全局优化的对应关系约束<br>
◆ 提出基于关键帧的滑动窗口关联策略，通过跨窗口传播轨迹和相对位姿，实现可扩展的大规模重建<br>
◆ 引入全局运动平均和光束法平差，对相机位姿进行全局优化以减少尺度不一致，并恢复稠密场景几何<br>
在室内、室外、大规模驾驶和无序SfM基准上的实验表明，Glob3R在鲁棒性和精度上均优于前馈基础模型基线和近期可扩展重建方法，同时比经典SfM流水线更稳健，其精化后的位姿还提升了神经渲染质量，验证了基础模型先验与全局几何优化相结合的优势。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09192">Empirical Pedestrian Safety Assessment in a Mobile Robot Using a Predictive Social Force Model</a><details><summary>摘要</summary>本文针对移动机器人在人行道与行人共享场景下的安全问题,系统比较了社会力模型(SFM)及其改进变体的安全性能。研究在非完整约束移动机器人平台上实现了SFM、TSFM、PSFM和PTSFM四种模型,并通过面对行人的真实实验场景,结合客观指标与主观问卷进行综合评估。实验结果表明,基于PTTC的导航方法能够显著提升安全性能,而预测机制的贡献有限且仅在部分子指标中偶有体现;Mann-Whitney检验显示主观评分在预测与非预测方法间无显著差异。<br>
创新点如下:<br>
◆提出预测型社会力模型PSFM,通过对有限时间范围内社会力向量进行预测积分,扩展了传统SFM的前瞻能力。<br>
◆提出预测型TSFM即PTSFM,将预测机制与PTTC安全约束相结合,构建双重安全增强的导航框架。<br>
◆首次在真实移动机器人平台上对SFM、TSFM、PSFM、PTSFM四种变体进行系统的客观与主观安全对比实验,填补了该领域实证研究的空白。<br>
◆建立了多维度评估体系,融合最小PTTC、平均速度、最小距离、横向距离、最大轨迹曲率等客观指标与李克特量表主观舒适度评分,实现了行人安全的主客观统一衡量。</details></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.08749">Deep Spectroscopic Follow-Up of Maisie&#x27;s Galaxy -- A Typical Galaxy in the Early Universe</a><details><summary>摘要</summary>本文对高红移星系Maisie&#x27;s Galaxy进行了深度光谱观测研究,结合JWST两个Cycle 3 NIRSpec G395M项目共19小时曝光以及MIRI/LRS观测数据。主要贡献和创新点包括:<br>
◆通过超深光谱观测获得了该星系更精确的红移测量值z = 11.408 ± 0.005,验证其为z&gt;10的遥远星系。<br>
◆首次基于[OII]双线测量了该星系的电子密度和恒星形成率,发现其位于恒星形成主序上,表明早期宇宙中存在典型而非极端的星系。<br>
◆通过[OIII]和[NeIII]发射线推导出log(Ne3O2)和log(O32)等关键电离参数,进一步估算了金属丰度约为0.17倍太阳丰度。<br>
◆将光谱测量结果与SED拟合结果进行比较,为早期星系性质的多方法交叉验证提供了重要参考。<br>
研究指出,未来需要对更多高红移星系开展更深的观测,以更全面地理解早期宇宙星系的平均性质,纠正以往因亮源主导而产生的偏差。</details></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2606.27071">PanoImager: Geometry-Guided Novel View Synthesis and Reconstruction from Sparse Panoramic Views</a><details><summary>摘要</summary>◆ PanoImager针对稀疏全景图在旋转主导、弱视差场景下SfM/SLAM初始化不稳定的问题，提出了一个无需SfM的三维重建框架。<br>
◆ 方法将全景图分解为局部透视视图，并利用前馈式位姿与深度先验提供初始几何约束。<br>
◆ 通过几何条件扩散模型合成辅助新视角，补充稀疏输入中缺失的观测信息。<br>
◆ 结合深度引导的3D Gaussian Splatting优化，提升跨视角一致性并稳定重建过程。<br>
◆ 实验表明，该方法在极端稀疏全景输入下具有更好的鲁棒性，可作为SfM/SLAM失败时的离线地图细化组件。</details></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07122">The MAGPI Survey: Evidence for Non-Universal Resolved Dust Attenuation Relations Beyond the Local Universe</a><details><summary>摘要</summary>本文基于MAGPI巡天(z=0.25-0.42)中178个星系的巴耳末减幅图,系统研究了中等红移下尘埃消光A_V与恒星形成率面密度Σ_SFR之间的空间分辨关系,并与本地MaNGA样本对比。<br>
◆ 研究发现两者均存在A_V-Σ_SFR正相关,但MAGPI星系在固定Σ_SFR下消光系统性偏高...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04722">Reference-Induced Consensus for Selective Posed-Reference Visual Localization</a> · <a href="https://github.com/SNU-DLLAB/ric_loc">代码</a><details><summary>摘要</summary>本文提出RIC-Loc,一种无需场景训练和无SfM点云地图的姿态参考视觉定位方法,利用冻结的VGGT网络对查询图像和选定参考图像预测相机位姿、深度及跨图像轨迹特征。<br>
◆每个参考图像独立诱导一个SE(3)位姿假设,通过鲁棒共识机制估计最终查询位姿,完全绕过传统2D-3D匹配与PnP求解流程<br>
◆保留的多假设结构衍生出两种可靠性评分:空间分散度评分和轨迹条件协方差评分,无需真值即可实现失败检测<br>
◆在室内、室外及大场景低纹理基准上,两种评分具有互补性:纹理丰富场景下联合策略最优,低纹理场景下协方差评分表现更佳<br>
◆基于假设的评分在失败检测任务中持续优于标准检索分数差和随机排序,且无需逐场景训练即可达到与结构化定位方法相当的精度<br>
◆为姿态参考视觉定位提供了一种有效的选择性运行机制,代码已开源。</details></td></tr>
<tr><td>2026.07.04</td><td><a href="https://arxiv.org/pdf/2607.03855">PRISM3D: Probabilistic Refinement and Robust Initialization for Physically Consistent Scene Modeling under Extreme Motion Blur</a><details><summary>摘要</summary>本文针对极端运动模糊图像下的盲三维场景重建难题,提出统一框架PRISM3D,突破了传统SfM在严重退化输入下失效的瓶颈。其核心创新与贡献如下:<br>
◆ 提出基于VGGSfM密集跟踪的鲁棒初始化策略,在特征匹配失败的极端模糊条件下恢复全局拓扑,是首个有效利用该范式从极端运动模糊引导3D高斯泼溅自举的工作。<br>
◆ 提出概率-物理耦合优化方案,采用MCMC进行几何概率致密化以稳健填充稀疏先验,同时通过连续贝塞尔轨迹建模物理图像形成过程,有效避免确定性优化发散。<br>
◆ 进一步提出多模态扩展PRISM3D-E,融合高时间分辨率事件流作为结构先验,显著提升重建保真度。<br>
◆ 同步贡献了PRISM3D-E基准数据集,填补了严重退化条件下配对事件流数据缺失的空白。<br>
大量实验表明,所提RGB单模态框架与多模态扩展均建立了新的最先进性能。</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03209">Fast 3D Foundation Model Initialized Gaussian Splatting</a><details><summary>摘要</summary>本文提出了一种无需传统SfM的快速3D高斯泼溅重建方法,利用3D基础模型进行相机位姿和点云的初始化,并通过深度引导损失函数联合优化位姿与高斯基元,显著提升了收敛速度。实验表明,该方法在Mip-NeRF 360、Tanks and Temples和RobustNeRF数据集上取得了23.61 dB PSNR和0.19 LPIPS的竞争性重建质量,同时将训练时间压缩至每个场景约三分钟,适用于机器人、VR和自动驾驶等近实时应用场景。<br>
◆ 采用3D基础模型替代传统SfM进行相机位姿和点云初始化,摆脱了对COLMAP等耗时预处理流程的依赖。<br>
◆ 提出深度引导损失函数,实现相机位姿与高斯基元的联合优化,即使在50-60张稀疏视角的粗略初始化下也能快速收敛。<br>
◆ 引入基于MLP的位姿精修模块,结合基础模型的深度监督,在稀疏视角场景下进一步提升重建质量。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.00579">EPO: Boosting 3D Foundation Models with Edge-based Pose Optimization</a><details><summary>摘要</summary>本文提出Edge-based Pose Optimization (EPO)，一种无轨迹的几何优化框架，用于提升3D基础模型生成的运动恢复结构重建质量。传统3D基础模型通过跳过特征提取与匹配实现快速推理，但几何精度不足；常规光束法平差后处理需重建特征轨迹，丧失了速度优势。<br>
◆ 创新性地以边缘图对齐作为几何优化的代理信号，完全绕开特征提取和轨迹构建过程，保留了基础模型的推理速度优势。<br>
◆ 设计了完全可微的优化框架，无需显式特征对应关系即可实现端到端的位姿精化。<br>
◆ 在多个数据集和任务上的实验表明，EPO在精度上匹配甚至超越类光束法平差方法，同时显著降低运行时间和内存占用。<br>
◆ 极小的内存占用使EPO可在消费级硬件上运行，突破了传统精化方法的硬件限制，具有更强的实用性和可及性。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2606.31979">Planar-SfM: Camera Pose Estimation via Homography Graph Embeddings</a><details><summary>摘要</summary>◆论文提出Planar-SfM，将传统SfM中被视为退化问题的平面场景转化为可利用的几何约束来源。<br>
◆其核心思想是利用多视图中每个可见平面，通过单应性分解独立估计相对相机位姿。<br>
◆方法构建基于单应性估计的位姿图，并引入谱嵌入来识别和剔除不可靠边。<br>
◆该框架可将几何与视觉一致性映射到实线上，从而高效提取最大一致生成树用于位姿恢复。<br>
◆实验表明，该方法在篮球场等高度平面场景中显著优于传统方法，同时在IMC Phototourism等通用三维场景中达到或超过现有最优水平。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2606.31077">AnyMatch: Supercharging Universal Multi-Modal Image Matching with Large-Scale Single-View Images</a><details><summary>摘要</summary>◆ AnyMatch提出一种利用海量单视图图像生成多模态匹配训练数据的新框架，显著降低对昂贵真实几何标注数据的依赖。<br>
◆ 它结合单目深度估计、3D重投影、扩散式修复和跨模态图像翻译，合成具有多视角、多模态特征的图像对。<br>
◆ 其关键创新在于通过显式3D重投影生成严格满足几何一致性的标注，避免SfM-MVS流程中的误差累积。<br>
◆ 该框架具备强可扩展性，可通过输入图像和相机参数控制场景多样性与匹配难度。<br>
◆ 作者构建了大规模合成数据集Any-syn，并验证其能显著提升LoFTR、EDM、RoMa等模型在多模态匹配任务中的泛化性和鲁棒性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 19 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 19 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30058">Emergence of a Shared Canonical Object Frame from In-the-Wild Videos</a> · <a href="https://github.com/Fischer-Tom/Emergent-Canonical-Frame/">代码</a><p>◆ 论文提出一种从野外物体视频中自监督学习共享规范物体坐标系的方法，避免了传统方法对人工规范姿态标注的依赖。<br>
◆ 核心创新是将所有训练序列通过共享几何瓶颈，即一个不含类别细节的粗略规范网格，从而促使不同实例对齐到共同框架。<br>
◆ 方法学习图像像素到规范网格的稠密对应关系，并利用SfM得到的噪声相机几何估计每个视频序列的对齐变换。<br>
◆ 共享规范框架并非显式监督得到，而是从多视角一致性和预训练特征提取器的语义先验中自然涌现。<br>
◆ 在16万个野外物体视频上训练后，该方法在类别级姿态估计基准上达到与依赖规范姿态监督的方法相竞争的性能，显著提升了可扩展性。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27345">RayPE: Ray-Space Positional Encoding for 3D-Aware Video Generation</a><p>论文核心贡献是提出RayPE，一种面向三维感知视频生成的射线空间位置编码模块。现有视频DiT仅在(u,v,t)采样网格上使用RoPE，缺乏对场景三维结构的显式建模，作者由此指出Plücker互反积在代数形式上与注意力点积同为双线性结构，进而将每条相机射线的6D Plücker坐标以加性方式注入自注意力的Query与Key。<br>
◆ 基于Plücker互反积与注意力点积的双线性类比，将6D射线坐标加性注入Q/K，使注意力分数自然分解为内容项、几何项与两组交叉项，实验验证各项均不可或缺。<br>
◆ 采用Query/Key翻转设计，使对称恒等配置与互反积严格对齐，保证编码的物理一致性。<br>
◆ 针对异构相机平移尺度（SfM、深度SLAM、度量尺度）问题，将射线方向与矩幅解耦，并以log幅值的可学习函数门控编码，结合RMSNorm与QKNorm对齐。<br>
◆ 模块新增参数小于0.1%，零初始化以保留预训练权重，可即插即用至预训练视频DiT，显著提升相机可控性、跨帧三维一致性与整体视频质量。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23649">The EDGE-CALIFA Survey: Star Formation Efficiency and Galaxy Quenching across 62 Main Sequence, Green Valley, and Red Galaxies</a><p>◆ 本文发布GBT-EDGE CO(1-0)巡天，首次用绿岸望远镜系统绘制62个近邻CALIFA星系的分子气体分布，覆盖主序、绿谷和红序星系。<br>
◆ 研究创新性地结合CO观测与CALIFA积分场光谱，统一估计分子气体质量、恒星形成率、金属丰度和恒星质量面密度。<br>
◆ 论文量化发现主序、绿谷和红色星系的分子气体耗尽时间依次显著增加，表明星系越偏离主序，恒星形成效率越低。<br>
◆ 通过测试多种CO-H2转换因子，作者证明SFE下降趋势具有稳健性，不依赖特定转换因子假设。<br>
◆ 核心结论是，部分淬火星系并非缺乏分子气体，而是保留可观气体储备但形成恒星效率低，可能源于低气体密度和形态淬火共同作用。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.22856">G-MASt3R-SfM: Graph-based View Pruning and Multi-stage Optimization for Robust SfM</a><p>◆ 提出G-MASt3R-SfM，一种面向鲁棒Structure from Motion的新流程，针对MASt3R在非重叠图像对上产生错误匹配的问题进行改进。<br>
◆ 设计Graph-based View Pruning模块，利用匹配置信度构建场景图，并通过几何一致性剪除异常视图和不可靠连接。<br>
◆ 提出Multi-Stage Optimization模块，从局部一致性逐步扩展到全局一致性，分阶段优化相机参数，降低外点对整体估计的影响。<br>
◆ 相比直接使用MASt3R匹配结果的MASt3R-SfM，该方法能更有效抑制错误对应关系带来的噪声和位姿退化。<br>
◆ 在ETH3D数据集上取得相机位姿估计和三维重建的先进精度，验证了其在复杂匹配条件下的鲁棒性和实用价值。</p></td></tr>
<tr><td>2026.06.20</td><td><a href="https://arxiv.org/pdf/2606.22091">ACEsplat: Accelerated 3D Gaussian Scene Regression via RGB and Poses Only</a><p>◆ACEsplat提出了一种仅依赖RGB图像和相机位姿的逐场景3D Gaussian Splatting重建框架，避免了SfM点云、深度图等外部几何先验。<br>
◆其核心创新是用自监督场景坐标回归模块在4–5分钟内构建内部几何先验，提升现场部署的鲁棒性。<br>
◆论文进一步设计轻量级高斯初始化头，将SCR特征与坐标先验融合，为后续3DGS优化提供更好的初始表示。<br>
◆在Wayspots、Cambridge Landmarks和RealEstate10K等数据集上，方法在静态视角渲染和稀疏视角新视角合成中取得有竞争力的画质。<br>
◆整个场景映射与3DGS重建可在单GPU上15–25分钟完成，适合机器人和混合现实中的快速场景搭建。</p></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.18153">Neural Tree Reconstruction for the Open Forest Observatory</a><p>◆本文面向开放森林观测站（OFO）的低成本无人机森林制图需求，指出现有基于传统运动恢复结构（SfM）的3D树木重建存在伪影多、细节不足和林下区域重建困难等问题。<br>
◆论文的核心贡献是探索将神经辐射场（NeRF）等神经3D重建方法引入OFO数据流程，以提升森林三维地图质量。<br>
◆其创新点在于利用NeRF对稀疏视角更鲁棒、可融入数据驱动先验的特点，改善传统航拍影像在复杂森林场景中的重建局限。<br>
◆论文强调高质量3D树木重建对下游生态与气候应用的重要性，如野火模拟、碳汇监测和再造林规划。<br>
◆此外，作者还提出未来将OFO平台扩展到支持更多先进3D视觉模型，为开放、可复用的森林制图工具链奠定基础。</p></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.11766">Fast Speech Foundation Model Distillation Using Interleaved Stacking</a><p>本文探索了语音基础模型蒸馏的训练加速问题，旨在加快模型部署速度。<br>
现有的堆叠方法虽然能通过逐渐增加模型深度来加速训练，但会导致模型性能下降。<br>
◆提出了一种名为交错堆叠的新型方法，在堆叠过程中始终保持层位置不变。<br>
◆该方法有效保留了语音基础模型每层编码的独特层特有知识，解决了传统堆叠导致的性能退化问题。<br>
在SUPERB基准上的实验验证了该方法能在加速蒸馏训练的同时有效保持模型性能。</p></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.20705">MotionPyramid: Hierarchical Motion Representation and Residual Interfaces</a><p>◆提出MotionPyramid，将类感知层级的表示思想引入运动控制，从数据中学习从即时电机命令到长时程行为片段的多层动作表征。<br>
◆方法以运动跟踪教师为起点，训练递归潜变量解码器，使高层潜变量可经低层展开为 temporally extended 的全身运动程序。<br>
◆预训练后的层级被冻结，并作为下游强化学习策略的多种动作接口，支持不同控制分辨率的复用。<br>
◆实验表明，粗粒度接口能加速早期学习并提升运动规律性，细粒度接口则保留反馈控制能力和最终任务精度。<br>
◆论文还提出Residual Interfaces，使策略可同时使用粗层运动程序与细层残差修正，在结构化抽象和可控性之间取得平衡。</p></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16638">MVM-IOD: An Industrial Object-Centric Benchmark Dataset for the Evaluation of 3D Reconstruction Methods</a><p>本文针对工业3D重建缺乏真实场景数据集的问题，提出了机器视觉测量工业物体数据集MVM-IOD，核心创新点如下：<br>
◆构建了首个面向典型工业物体的多视角基准数据集，包含9种物体与2种背景组合的18个场景，并提供高精度参考3D点云与相机位姿。<br>
◆设计了系统化的数据采集方案，利用工业机械臂末端搭载相机沿半球轨迹精准拍摄，真实还原工业视觉检测设定。<br>
◆全面评估了SfM、MVS、前馈模型及2D高斯溅射等现有先进方法，为工业场景的3D重建与位姿估计建立了基准。<br>
◆揭示了此类工业图像会导致前馈方法出现分布外问题，验证了简单预处理可缓解该问题，为工业应用前馈方法提供了重要警示。</p></td></tr>
<tr><td>2026.06.13</td><td><a href="https://arxiv.org/pdf/2606.15365">PEARLS: NuSTAR and XMM-Newton Extragalactic Survey of the JWST North Ecliptic Pole Time Domain Field VI: Multiwavelength SED Analysis</a><p>本文对北黄极时域场中261个X射线源（最高红移z~5）进行多波段SED建模分析，结合恒星形成主序（SFMS）和黑洞吸积率（BHAR）框架，揭示AGN活动与宿主星系恒星形成的瞬时关联，样本X射线源的SFR普遍低于SFMS而BHAR高于群体平均值，符合X射线选样本的预期特征。<br>
◆ 首次在X射线选大样本中发现SFR相对SFMS的偏离与比AGN光度（L_AGN/M_*）呈强正相关（ρ=+0.73），最高L_AGN/M_*的星系位于或高于SFMS。<br>
◆ 发现X射线光度与SFR的强相关性（ρ=+0.80），识别出恒星形成活跃且X射线明亮的&quot;冷类星体&quot;种群，对应剧烈短时标的吸积爆发。<br>
◆ 揭示低质量星系BHAR远高于其质量对应的群体平均值，呈&quot;生长爆发&quot;模式；高质量星系则处于&quot;维持模式&quot;吸积。<br>
◆ 证明传统AGN分类（遮蔽/无遮蔽/射电噪）无法区分这些演化相，凸显X射线视角在揭示SMBH与星系瞬时耦合方面的独特价值。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14534">A Lightweight Fiducial-Based Pipeline for 3D Hyperspectral Mapping of ex-vivo Lumpectomy Specimens</a><p>本文提出了一种全自动且无需标定的轻量级流程，通过消费级RGB图像和单次高光谱采集，生成离体乳房切除术标本的3D高光谱点云。<br>
◆采用深度学习运动恢复结构骨干网络进行3D几何重建，并通过四个ArUco标记角点一致性的自定义光束法平差，在度量参考系中实现稳定。<br>
◆提出无需恢复高光谱相机位姿的配准新方法，利用双模态可见的16个标记角点驱动平面单应性，并通过正交深度图查找恢复3D坐标。<br>
在离体标本评估中，该流程的中位3D配准误差低于1毫米，2D重投影误差低于0.02毫米。<br>
加速硬件下单标本处理时间不到4分钟，证明了将其应用于保乳手术术中切缘评估的可行性。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14389">MooMIns -- Monocular 3D Reconstruction and Object Pose Estimation from Multiple Instances</a><p>该论文针对单目图像同时进行3D重建与6D位姿估计的病态问题，提出MooMIns方法，利用工业料箱场景中单图隐含的同物体多视角信息实现联合重建与估计。<br>
◆反转高斯溅射公式，将传统的多相机渲染单一场景转变为单相机渲染多个物体实例。<br>
◆结合SAM3实例分割掩码与改进的运动恢复结构流程进行方法初始化。<br>
◆采用基于图像证据的纯几何重建，有效避免了深度学习单目深度估计因训练数据先验产生的幻觉问题。<br>
实验表明，该方法在合成与真实场景中均能准确重建未见物体并可靠估计各实例的6D位姿。</p></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.10350">Multi-Angular Reflectance Anisotropy Observed from UAV Multispectral Imagery</a><p>本文针对无人机多光谱影像因低空大视场产生的几何驱动辐射变异问题，提出了一种几何感知的多角度观测提取工作流程，从二向性反射分布函数视角量化观测几何效应。<br>
◆提出基于运动恢复结构优化相机参数，并将正射影像均一区域重投影到多视点原始子图像的方法，实现同目标多视角下多波段反射率与几何参数的联合提取。<br>
◆引入在观测天顶角与相对方位角域进行逐波段极坐标可视化的分析方法，直观揭示了几何效应对多角度反射率的影响规律。<br>
◆通过草地目标实验发现十个波段均存在显著反射率各向异性，红边与近红外波段的反射率变异性高达119%至137%。<br>
该研究证明了观测几何效应对辐射一致性具有不可忽视的影响，为无人机影像精准辐射校正提供了新依据。</p></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09218">Minimal Solvers for Full-DoF Motion Estimation from Asynchronous Differential SfM</a><p>本文提出了一种基于异步光流直接进行全自由度自运动估计的新框架，旨在联合恢复角速度和线速度，以解决事件相机异步数据流对传统同步算法的挑战。<br>
◆将微分对极约束解耦为独立的角速度和线速度分量，并推导了其面向异步数据的公式。<br>
◆通过引入旋转动力学的一阶近似将约束方程转化为多项式形式，推导出首个代数最小五点求解器。<br>
◆通过截断高阶角速度项，提出了一种加速求解器以满足高速场景的实时性需求。<br>
实验表明该异步方法在精度和对时空噪声的鲁棒性上优于传统同步方法，为高速机器人的连续时间运动估计奠定了基础。</p></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06695">S23DR 2026 Winning Solution</a><p>本文提出了S23DR 2026挑战赛的首胜方案，解决了从稀疏SfM、拟合深度和语义分割中进行结构化3D线框重建的问题。<br>
◆将顶点视为条件集，利用基于Perceiver风格场景标记的条件流匹配DiT，对64个顶点标记进行去噪。<br>
◆采用两阶段重建策略，首先通过全局通道预测粗略结构，接着利用裁剪外壳的第二通道进行细化。<br>
◆引入小型多样本一致性步骤，有效保持了随机采样器的稳定行为。<br>
该系统最终在私有排行榜上排名第一，取得了0.654的HSS成绩。</p></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03577">Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching</a><p>本文针对多模态大语言模型在宽基线匹配中缺乏系统评估与训练框架的问题，深入探索并提升了其复杂空间推理能力。<br>
◆构建了ReasonMatch-Bench基准，按视点位移和匹配粒度分层，揭示了当前模型在细粒度宽基线对应任务上远逊于人类的显著缺陷。<br>
◆建立了可扩展的数据生成流水线，从大规模RGB-D视频和SfM重建等3D语料库中自动提取宽基线视图对，提供多样且可验证的监督信号。<br>
◆提出了动态对应强化学习算法DCRL，结合图像级视点递进与点级对应课程，通过可验证奖励优化模型而无需显式思维链监督。<br>
实验表明，DCRL显著提升了宽基线匹配及跨基准的空间推理性能，同时维持了良好的通用视觉理解能力。</p></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03406">SAMatcher: Co-Visibility Modeling with Segment Anything for Robust Feature Matching</a><p>本文提出SAMatcher框架，将特征匹配转化为共可见性建模问题，突破了现有方法仅停留在像素级而缺乏跨视图共可见区域显式建模的局限。<br>
◆不同于直接匹配局部特征，该方法首创预测共可见区域掩码和边界框作为对应估计的结构化先验。<br>
◆基于SAM模型引入对称跨视图交互机制，实现了视图间的双向特征交换与跨视图语义对齐。<br>
◆提出统一监督方案，通过掩码学习、框回归及掩码框一致性约束联合优化掩码预测与框定位。<br>
实验表明该方法在大视角和尺度变化下显著优于现有方法，并证实单目分割模型可扩展至多视图推理，为图像匹配提供新视角。</p></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.02406">Edge Prediction for Roof Wireframe Reconstruction with Transformers</a><p>本文提出了一种受DETR启发的端到端Transformer编解码器架构，用于从稀疏SfM点云和地面语义数据中重建3D房屋屋顶线框模型。<br>
◆提出基于语义优先级对稀疏SfM点云进行动态下采样，并融合格式塔与ADE20k类别特征进行增强。<br>
◆将点云投影至冻结自编码器生成的潜特征图中提取额外格式塔特征编码，与点特征融合以丰富分割上下文。<br>
◆利用交叉注意力机制，将学习到的查询嵌入直接解码为3D线框边缘。<br>
该方法在HoHo 22k数据集上显著超越手工与学习基线，以0.6476的混合结构得分在S23DR挑战赛中夺得亚军。</p></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01939">SAVMap: Structure-Aided Visual Mapping of Large-Scale 2.5D Manhattan Wireframes from Panoramic Video</a><p>本文提出了SAVMap方法，仅利用全景视频相机作为传感器输入，即可生成工业仓库货架和照明设施的语义线框地图。<br>
◆结合语义分割网络前端，从全景视频校正图像中提取稀疏的语义结构特征点如货架角点和灯具中心，并在图像序列中对其进行跟踪。<br>
◆提出一种结合曼哈顿网格等现实世界几何关系的约束运动恢复结构算法，从而计算构成线框地图的精确三维点。<br>
该方法在拥有46排大型货架的仓库中得到了验证，仅用一小时全景视频便成功构建了超五千个货架元素的线框地图。<br>
实验结果表明，该地图相对于真实值的总体平均绝对误差仅为4.8厘米，展现了出色的可扩展性与高精度。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30058">Emergence of a Shared Canonical Object Frame from In-the-Wild Videos</a> · <a href="https://github.com/Fischer-Tom/Emergent-Canonical-Frame/">代码</a><details><summary>摘要</summary>◆ 论文提出一种从野外物体视频中自监督学习共享规范物体坐标系的方法，避免了传统方法对人工规范姿态标注的依赖。<br>
◆ 核心创新是将所有训练序列通过共享几何瓶颈，即一个不含类别细节的粗略规范网格，从而促使不同实例对齐到共同框架。<br>
◆ 方法学习图像像素到规范网格的稠密对应关系，并利用SfM得到的噪声相机几何估计每个视频序列的对齐变换。<br>
◆ 共享规范框架并非显式监督得到，而是从多视角一致性和预训练特征提取器的语义先验中自然涌现。<br>
◆ 在16万个野外物体视频上训练后，该方法在类别级姿态估计基准上达到与依赖规范姿态监督的方法相竞争的性能，显著提升了可扩展性。</details></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27345">RayPE: Ray-Space Positional Encoding for 3D-Aware Video Generation</a><details><summary>摘要</summary>论文核心贡献是提出RayPE，一种面向三维感知视频生成的射线空间位置编码模块。现有视频DiT仅在(u,v,t)采样网格上使用RoPE，缺乏对场景三维结构的显式建模，作者由此指出Plücker互反积在代数形式上与注意力点积同为双线性结构，进而将每条相机射线的6D Plücker坐标以加性方式注入自注意力的Query与Key。<br>
◆ 基于Plücker互反积与注意力点积的双线性类比，将6D射线坐标加性注入Q/K，使注意力分数自然分解为内容项、几何项与两组交叉项，实验验证各项均不可或缺。<br>
◆ 采用Query/Key翻转设计，使对称恒等配置与互反积严格对齐，保证编码的物理一致性。<br>
◆ 针对异构相机平移尺度（SfM、深度SLAM、度量尺度）问题，将射线方向与矩幅解耦，并以log幅值的可学习函数门控编码，结合RMSNorm与QKNorm对齐。<br>
◆ 模块新增参数小于0.1%，零初始化以保留预训练权重，可即插即用至预训练视频DiT，显著提升相机可控性、跨帧三维一致性与整体视频质量。</details></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23649">The EDGE-CALIFA Survey: Star Formation Efficiency and Galaxy Quenching across 62 Main Sequence, Green Valley, and Red Galaxies</a><details><summary>摘要</summary>◆ 本文发布GBT-EDGE CO(1-0)巡天，首次用绿岸望远镜系统绘制62个近邻CALIFA星系的分子气体分布，覆盖主序、绿谷和红序星系。<br>
◆ 研究创新性地结合CO观测与CALIFA积分场光谱，统一估计分子气体质量、恒星形成率、金属丰度和恒星质量面密度。<br>
◆ 论文量化发现主序、绿谷和红色星系的分子气体耗尽时间依次显著增加，表明星系越偏离主序，恒星形成效率越低。<br>
◆ 通过测试多种CO-H2转换因子，作者证明SFE下降趋势具有稳健性，不依赖特定转换因子假设。<br>
◆ 核心结论是，部分淬火星系并非缺乏分子气体，而是保留可观气体储备但形成恒星效率低，可能源于低气体密度和形态淬火共同作用。</details></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.22856">G-MASt3R-SfM: Graph-based View Pruning and Multi-stage Optimization for Robust SfM</a><details><summary>摘要</summary>◆ 提出G-MASt3R-SfM，一种面向鲁棒Structure from Motion的新流程，针对MASt3R在非重叠图像对上产生错误匹配的问题进行改进。<br>
◆ 设计Graph-based View Pruning模块，利用匹配置信度构建场景图，并通过几何一致性剪除异常视图和不可靠连接。<br>
◆ 提出Multi-Stage Optimization模块，从局部一致性逐步扩展到全局一致性，分阶段优化相机参数，降低外点对整体估计的影响。<br>
◆ 相比直接使用MASt3R匹配结果的MASt3R-SfM，该方法能更有效抑制错误对应关系带来的噪声和位姿退化。<br>
◆ 在ETH3D数据集上取得相机位姿估计和三维重建的先进精度，验证了其在复杂匹配条件下的鲁棒性和实用价值。</details></td></tr>
<tr><td>2026.06.20</td><td><a href="https://arxiv.org/pdf/2606.22091">ACEsplat: Accelerated 3D Gaussian Scene Regression via RGB and Poses Only</a><details><summary>摘要</summary>◆ACEsplat提出了一种仅依赖RGB图像和相机位姿的逐场景3D Gaussian Splatting重建框架，避免了SfM点云、深度图等外部几何先验。<br>
◆其核心创新是用自监督场景坐标回归模块在4–5分钟内构建内部几何先验，提升现场部署的鲁棒性。<br>
◆论文进一步设计轻量级高斯初始化头，将SCR特征与坐标先验融合，为后续3DGS优化提供更好的初始表示。<br>
◆在Wayspots、Cambridge Landmarks和RealEstate10K等数据集上，方法在静态视角渲染和稀疏视角新视角合成中取得有竞争力的画质。<br>
◆整个场景映射与3DGS重建可在单GPU上15–25分钟完成，适合机器人和混合现实中的快速场景搭建。</details></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.18153">Neural Tree Reconstruction for the Open Forest Observatory</a><details><summary>摘要</summary>◆本文面向开放森林观测站（OFO）的低成本无人机森林制图需求，指出现有基于传统运动恢复结构（SfM）的3D树木重建存在伪影多、细节不足和林下区域重建困难等问题。<br>
◆论文的核心贡献是探索将神经辐射场（NeRF）等神经3D重建方法引入OFO数据流程，以提升森林三维地图质量。<br>
◆其创新点在于利用NeRF对稀疏视角更鲁棒、可融入数据驱动先验的特点，改善传统航拍影像在复杂森林场景中的重建局限。<br>
◆论文强调高质量3D树木重建对下游生态与气候应用的重要性，如野火模拟、碳汇监测和再造林规划。<br>
◆此外，作者还提出未来将OFO平台扩展到支持更多先进3D视觉模型，为开放、可复用的森林制图工具链奠定基础。</details></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.11766">Fast Speech Foundation Model Distillation Using Interleaved Stacking</a><details><summary>摘要</summary>本文探索了语音基础模型蒸馏的训练加速问题，旨在加快模型部署速度。<br>
现有的堆叠方法虽然能通过逐渐增加模型深度来加速训练，但会导致模型性能下降。<br>
◆提出了一种名为交错堆叠的新型方法，在堆叠过程中始终保持层位置不变。<br>
◆该方法有效保留了语音基础模型每层编码的独特层特有知识，解决了传统堆叠导致的性能退化问题。<br>
在SUPERB基准上的实验验证了该方法能在加速蒸馏训练的同时有效保持模型性能。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.20705">MotionPyramid: Hierarchical Motion Representation and Residual Interfaces</a><details><summary>摘要</summary>◆提出MotionPyramid，将类感知层级的表示思想引入运动控制，从数据中学习从即时电机命令到长时程行为片段的多层动作表征。<br>
◆方法以运动跟踪教师为起点，训练递归潜变量解码器，使高层潜变量可经低层展开为 temporally extended 的全身运动程序。<br>
◆预训练后的层级被冻结，并作为下游强化学习策略的多种动作接口，支持不同控制分辨率的复用。<br>
◆实验表明，粗粒度接口能加速早期学习并提升运动规律性，细粒度接口则保留反馈控制能力和最终任务精度。<br>
◆论文还提出Residual Interfaces，使策略可同时使用粗层运动程序与细层残差修正，在结构化抽象和可控性之间取得平衡。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16638">MVM-IOD: An Industrial Object-Centric Benchmark Dataset for the Evaluation of 3D Reconstruction Methods</a><details><summary>摘要</summary>本文针对工业3D重建缺乏真实场景数据集的问题，提出了机器视觉测量工业物体数据集MVM-IOD，核心创新点如下：<br>
◆构建了首个面向典型工业物体的多视角基准数据集，包含9种物体与2种背景组合的18个场景，并提供高精度参考3D点云与相机位姿。<br>
◆设计了系统化的数据采集方案，利用工业机械臂末端搭载相机沿半球轨迹精准拍摄，真实还原工业视觉检测设定。<br>
◆全面评估了SfM、MVS、前馈模型及2D高斯溅射等现有先进方法，为工业场景的3D重建与位姿估计建立了基准。<br>
◆揭示了此类工业图像会导致前馈方法出现分布外问题，验证了简单预处理可缓解该问题，为工业应用前馈方法提供了重要警示。</details></td></tr>
<tr><td>2026.06.13</td><td><a href="https://arxiv.org/pdf/2606.15365">PEARLS: NuSTAR and XMM-Newton Extragalactic Survey of the JWST North Ecliptic Pole Time Domain Field VI: Multiwavelength SED Analysis</a><details><summary>摘要</summary>本文对北黄极时域场中261个X射线源（最高红移z~5）进行多波段SED建模分析，结合恒星形成主序（SFMS）和黑洞吸积率（BHAR）框架，揭示AGN活动与宿主星系恒星形成的瞬时关联，样本X射线源的SFR普遍低于SFMS而BHAR高于群体平均值，符合X射线选样本的预期特征。<br>
◆ 首次在X射线选大样本中发现SFR相对SFMS的偏离与比AGN光度（L_AGN/M_*）呈强正相关（ρ=+0.73），最高L_AGN/M_*的星系位于或高于SFMS。<br>
◆ 发现X射线光度与SFR的强相关性（ρ=+0.80），识别出恒星形成活跃且X射线明亮的&quot;冷类星体&quot;种群，对应剧烈短时标的吸积爆发。<br>
◆ 揭示低质量星系BHAR远高于其质量对应的群体平均值，呈&quot;生长爆发&quot;模式；高质量星系则处于&quot;维持模式&quot;吸积。<br>
◆ 证明传统AGN分类（遮蔽/无遮蔽/射电噪）无法区分这些演化相，凸显X射线视角在揭示SMBH与星系瞬时耦合方面的独特价值。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14534">A Lightweight Fiducial-Based Pipeline for 3D Hyperspectral Mapping of ex-vivo Lumpectomy Specimens</a><details><summary>摘要</summary>本文提出了一种全自动且无需标定的轻量级流程，通过消费级RGB图像和单次高光谱采集，生成离体乳房切除术标本的3D高光谱点云。<br>
◆采用深度学习运动恢复结构骨干网络进行3D几何重建，并通过四个ArUco标记角点一致性的自定义光束法平差，在度量参考系中实现稳定。<br>
◆提出无需恢复高光谱相机位姿的配准新方法，利用双模态可见的16个标记角点驱动平面单应性，并通过正交深度图查找恢复3D坐标。<br>
在离体标本评估中，该流程的中位3D配准误差低于1毫米，2D重投影误差低于0.02毫米。<br>
加速硬件下单标本处理时间不到4分钟，证明了将其应用于保乳手术术中切缘评估的可行性。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14389">MooMIns -- Monocular 3D Reconstruction and Object Pose Estimation from Multiple Instances</a><details><summary>摘要</summary>该论文针对单目图像同时进行3D重建与6D位姿估计的病态问题，提出MooMIns方法，利用工业料箱场景中单图隐含的同物体多视角信息实现联合重建与估计。<br>
◆反转高斯溅射公式，将传统的多相机渲染单一场景转变为单相机渲染多个物体实例。<br>
◆结合SAM3实例分割掩码与改进的运动恢复结构流程进行方法初始化。<br>
◆采用基于图像证据的纯几何重建，有效避免了深度学习单目深度估计因训练数据先验产生的幻觉问题。<br>
实验表明，该方法在合成与真实场景中均能准确重建未见物体并可靠估计各实例的6D位姿。</details></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.10350">Multi-Angular Reflectance Anisotropy Observed from UAV Multispectral Imagery</a><details><summary>摘要</summary>本文针对无人机多光谱影像因低空大视场产生的几何驱动辐射变异问题，提出了一种几何感知的多角度观测提取工作流程，从二向性反射分布函数视角量化观测几何效应。<br>
◆提出基于运动恢复结构优化相机参数，并将正射影像均一区域重投影到多视点原始子图像的方法，实现同目标多视角下多波段反射率与几何参数的联合提取。<br>
◆引入在观测天顶角与相对方位角域进行逐波段极坐标可视化的分析方法，直观揭示了几何效应对多角度反射率的影响规律。<br>
◆通过草地目标实验发现十个波段均存在显著反射率各向异性，红边与近红外波段的反射率变异性高达119%至137%。<br>
该研究证明了观测几何效应对辐射一致性具有不可忽视的影响，为无人机影像精准辐射校正提供了新依据。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09218">Minimal Solvers for Full-DoF Motion Estimation from Asynchronous Differential SfM</a><details><summary>摘要</summary>本文提出了一种基于异步光流直接进行全自由度自运动估计的新框架，旨在联合恢复角速度和线速度，以解决事件相机异步数据流对传统同步算法的挑战。<br>
◆将微分对极约束解耦为独立的角速度和线速度分量，并推导了其面向异步数据的公式。<br>
◆通过引入旋转动力学的一阶近似将约束方程转化为多项式形式，推导出首个代数最小五点求解器。<br>
◆通过截断高阶角速度项，提出了一种加速求解器以满足高速场景的实时性需求。<br>
实验表明该异步方法在精度和对时空噪声的鲁棒性上优于传统同步方法，为高速机器人的连续时间运动估计奠定了基础。</details></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06695">S23DR 2026 Winning Solution</a><details><summary>摘要</summary>本文提出了S23DR 2026挑战赛的首胜方案，解决了从稀疏SfM、拟合深度和语义分割中进行结构化3D线框重建的问题。<br>
◆将顶点视为条件集，利用基于Perceiver风格场景标记的条件流匹配DiT，对64个顶点标记进行去噪。<br>
◆采用两阶段重建策略，首先通过全局通道预测粗略结构，接着利用裁剪外壳的第二通道进行细化。<br>
◆引入小型多样本一致性步骤，有效保持了随机采样器的稳定行为。<br>
该系统最终在私有排行榜上排名第一，取得了0.654的HSS成绩。</details></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03577">Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching</a><details><summary>摘要</summary>本文针对多模态大语言模型在宽基线匹配中缺乏系统评估与训练框架的问题，深入探索并提升了其复杂空间推理能力。<br>
◆构建了ReasonMatch-Bench基准，按视点位移和匹配粒度分层，揭示了当前模型在细粒度宽基线对应任务上远逊于人类的显著缺陷。<br>
◆建立了可扩展的数据生成流水线，从大规模RGB-D视频和SfM重建等3D语料库中自动提取宽基线视图对，提供多样且可验证的监督信号。<br>
◆提出了动态对应强化学习算法DCRL，结合图像级视点递进与点级对应课程，通过可验证奖励优化模型而无需显式思维链监督。<br>
实验表明，DCRL显著提升了宽基线匹配及跨基准的空间推理性能，同时维持了良好的通用视觉理解能力。</details></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03406">SAMatcher: Co-Visibility Modeling with Segment Anything for Robust Feature Matching</a><details><summary>摘要</summary>本文提出SAMatcher框架，将特征匹配转化为共可见性建模问题，突破了现有方法仅停留在像素级而缺乏跨视图共可见区域显式建模的局限。<br>
◆不同于直接匹配局部特征，该方法首创预测共可见区域掩码和边界框作为对应估计的结构化先验。<br>
◆基于SAM模型引入对称跨视图交互机制，实现了视图间的双向特征交换与跨视图语义对齐。<br>
◆提出统一监督方案，通过掩码学习、框回归及掩码框一致性约束联合优化掩码预测与框定位。<br>
实验表明该方法在大视角和尺度变化下显著优于现有方法，并证实单目分割模型可扩展至多视图推理，为图像匹配提供新视角。</details></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.02406">Edge Prediction for Roof Wireframe Reconstruction with Transformers</a><details><summary>摘要</summary>本文提出了一种受DETR启发的端到端Transformer编解码器架构，用于从稀疏SfM点云和地面语义数据中重建3D房屋屋顶线框模型。<br>
◆提出基于语义优先级对稀疏SfM点云进行动态下采样，并融合格式塔与ADE20k类别特征进行增强。<br>
◆将点云投影至冻结自编码器生成的潜特征图中提取额外格式塔特征编码，与点特征融合以丰富分割上下文。<br>
◆利用交叉注意力机制，将学习到的查询嵌入直接解码为3D线框边缘。<br>
该方法在HoHo 22k数据集上显著超越手工与学习基线，以0.6476的混合结构得分在S23DR挑战赛中夺得亚军。</details></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01939">SAVMap: Structure-Aided Visual Mapping of Large-Scale 2.5D Manhattan Wireframes from Panoramic Video</a><details><summary>摘要</summary>本文提出了SAVMap方法，仅利用全景视频相机作为传感器输入，即可生成工业仓库货架和照明设施的语义线框地图。<br>
◆结合语义分割网络前端，从全景视频校正图像中提取稀疏的语义结构特征点如货架角点和灯具中心，并在图像序列中对其进行跟踪。<br>
◆提出一种结合曼哈顿网格等现实世界几何关系的约束运动恢复结构算法，从而计算构成线框地图的精确三维点。<br>
该方法在拥有46排大型货架的仓库中得到了验证，仅用一小时全景视频便成功构建了超五千个货架元素的线框地图。<br>
实验结果表明，该地图相对于真实值的总体平均绝对误差仅为4.8厘米，展现了出色的可扩展性与高精度。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-05">2026-05 · 27 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 27 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00450">Optimizing 3D Gaussian Splatting via Point Cloud Upsampling</a><p>本文旨在解决3D高斯溅射性能严重依赖初始种子点质量的问题，通过点云上采样优化其初始化过程。研究评估了线性插值、三角插值、样条表面重建、移动最小二乘和Voronoi生成等多种点云上采样方法。<br>
◆提出了一种深度引导的点提升方法，利用深度图保持与运动恢复结构重建的几何一致性。<br>
◆揭示了不同上采样策略的适用场景，如表面重建方法适用于有机细节场景，简单插值适用于分段平滑几何。<br>
◆证实深度引导方法在整个场景特别是无纹理区域能有效添加几何感知点。<br>
研究最终基于场景特征和计算约束，为选择合适的上采样方法提供了实用指南，推进了对点云初始化影响3DGS质量的理解。</p></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31414">Beyond Instance-Level Alignment and Uniformity: Semantic Factor Learning for Collaborative Filtering</a><p>本文提出SaFeAU框架，通过语义因子增强对齐与均匀性，解决传统协同过滤实例级学习导致的假阴性标签问题，使矩阵分解无需图邻域聚合即可捕获高阶协同过滤信号。<br>
◆提出语义因子路由，将物品表示解耦为独立的全局语义因子。<br>
◆设计语义因子匹配，识别与已交互物品共享语义因子的未交互物品作为潜在正样本，丰富稀疏监督信号。<br>
◆构建语义对齐，同时对观测和潜在正样本对进行对齐，并促进用户与物品表示的均匀性。<br>
实验表明，该框架在稀疏数据集上的推荐准确度和计算效率均优于现有的图卷积与矩阵分解方法。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30513">The JADES Mass-Metallicity and Fundamental Metallicity Relations at $z\gtrsim2$ Using New High-Redshift Metallicity Calibrations</a><p>◆本文利用JADES中601个恒星形成星系的JWST/NIRSpec叠加光谱，系统测量了1.4&lt;z&lt;7.0的质量-金属丰度关系和基本金属丰度关系。<br>
◆创新点在于采用基于高红移星系的最新强发射线金属丰度标定，降低了传统本地标定用于早期宇宙时的系统偏差。<br>
◆研究发现MZR斜率从本地到z≈5演化较弱，但归一化随红移平滑下降，表明星系气体金属富集随宇宙时间逐步增强。<br>
◆在z≳5，低质量星系金属丰度继续下降而高质量端相对稳定，导致MZR整体变陡，揭示早期低质量星系更受反馈和气体流动影响。<br>
◆论文还发现固定质量下金属丰度与SFMS偏移存在较弱反相关，说明FMR可能在z≈5已开始形成，并指出现有模拟尚难同时再现各红移的斜率和归一化。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30310">City-Mesh3R: Simulation-Ready City-Scale 3D Mesh Reconstruction from Multi-View Images</a><p>本文提出City-Mesh3R框架，实现从大规模无序图像直接重建适用于仿真的城市级高保真水密三维网格，克服了现有方法几何缺失和表面噪声的问题。<br>
◆采用基于分治策略的端到端图像到网格重建流程，取代传统的全局稀疏SfM初始化与分布式稠密重建，使模型可扩展至任意大规模场景。<br>
◆利用拓扑图像聚类进行聚类独立稀疏SfM与地图合并，无需穷举图像特征匹配即可构建稀疏城市地图。<br>
◆结合几何感知相机选择与曲率感知自适应顶点密度重网格化技术进行表面细化，有效保障网格几何规则且细节精细。<br>
◆通过空间分区与网格缝合技术无缝拼接局部网格，生成全局水密城市网格，验证了分布式端到端处理的卓越扩展性与重建保真度。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28125">CLEAR-NeRF: Collinearity and Local-region Enhanced Accurate 3D Reconstruction in Unbounded Scenes</a><p>本研究提出CLEAR-NeRF方法，将基于NeRF的三维重建应用于多关注区域的无界场景，提升了应对光照和位姿变化的鲁棒性，并确保了适用于数字孪生的度量精度。<br>
◆自动局部区域定位检测与重建，无需增加子模块即可无缝优先处理关注区域。<br>
◆共线性强制的射线采样，以学习平滑的平面和曲面。<br>
◆深度定位邻域点提取，有效抑制表面伪影。<br>
◆几何相关颜色聚合，缓解由光照和位姿引起的颜色变化。<br>
实验表明该方法的性能显著优于基线NeRF模型和传统SfM-MVS解决方案。</p></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26725">Joint 2D-3D Segmentation and Association in Street-level Imaging</a><p>本文提出了一种联合2D-3D分割与关联的统一框架，将视觉语义与多视图几何推理相结合以解析街景图像。<br>
◆提出基于零样本检测分割与运动恢复结构重建的跨视图对应方法，摆脱了传统对时序帧跟踪的依赖。<br>
◆设计了3D驱动的关联机制取代传统2D多目标跟踪，利用几何一致性在宽基线视角和多变条件下稳健保持目标身份。<br>
该流水线融合了2D纹理线索与全局3D上下文，具备高度扩展性且适用于多种对象类型。<br>
实验证明，该框架在真实序列覆盖度上大幅提升，在复杂城市场景中较纯2D跟踪方法实现了22%的性能增益。</p></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26103">Global Structure-from-Motion Meets Feedforward Reconstruction</a> · <a href="https://github.com/colmap/gluemap">代码</a><p>该论文深入分析了传统运动恢复结构方法在低纹理和对称等复杂场景易失败，而前馈重建方法虽能应对这些挑战却受限于可扩展性与精度的现状。<br>
为此，论文提出了一种全新的SfM流程，成功将传统方法与前馈方法的优势相结合。<br>
◆系统性分析了两类方法的局限性，并创新性地融合了传统SfM与前馈3D重建技术。<br>
◆设计出优势互补的全新管线，既具备前馈方法在退化场景下的强鲁棒性，又保留了传统方法在标准场景下的高精度与可扩展性。<br>
实验证明该方法在广泛场景中均达到了最先进水平，并且已将系统开源供社区使用。</p></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25294">Geometry-Aware Image Flow Matching</a><p>本文针对自然图像生成领域局限于欧几里得假设而忽略数据内在几何结构的问题展开研究。研究发现自然图像的语义信息主要编码在方向分量中，范数分量可由全局平均值近似，这表明自然图像能在超球面上被有效建模。<br>
◆提出球面最优传输流匹配方法，利用角距离实现几何感知的生成建模。<br>
◆提出球面流匹配方法，将动态过程直接约束在流形上进行求解。<br>
实验证明这些几何感知方法的性能显著优于欧几里得基线模型。本工作为弥合黎曼流形建模与自然图像生成之间的鸿沟提供了全新视角。</p></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23397">Joint Target-Less Intrinsic and Extrinsic Camera-LiDAR Calibration using Deep Point Correspondences</a><p>本文提出首个完全无需标定板的相机与激光雷达联合标定流程，突破了现有基于深度点对应的标定方法需已知内参的局限。该方法利用深度像素点对应关系，可同时估计包含径向与切向畸变的针孔相机内参以及相机与激光雷达的外参。<br>
◆通过运动恢复结构实现相机内参的自动初始化。<br>
◆将相机与激光雷达特征匹配推广至包含畸变且内参未知的原始图像。<br>
◆将对应点估计与内参及外参的联合非线性优化进行紧密耦合。<br>
在KITTI数据集上的实验表明，该联合标定方法在恢复精确内参的同时有效提升了外参的标定精度。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21599">JWST Advanced Deep Extragalactic Survey (JADES) Data Release 5: stellar population catalogue for galaxies in GOODS-N and GOODS-S</a><p>本文发布了JADES第五次数据释放的星系恒星种群星表，利用深空JWST成像和多波段数据对GOODS-N和GOODS-S区域约50万个源进行了均匀的贝叶斯物理性质推断。<br>
星表推导了恒星质量、恒星形成率及尘埃消光等参数的后验分布，推进了对z=1至9约35万个星系低质量极限的测量和近期恒星形成约束。<br>
◆创新性地采用随红移演化的星系主序先验来建模非参数化星系恒星形成历史，在保留非参数灵活性的同时为其提供了物理驱动的长期形状。<br>
◆该先验将恒星质量增长与恒星形成率相联系，允许数据支持下的显著偏离，有效缓解了暗弱源的非物理解并减少了红移、年龄、尘埃与金属丰度间的简并性。<br>
经过验证的公开星表为研究宇宙演化中星系生长、熄灭及恒星质量积累提供了可靠的统计样本。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21209">Sensitivity analysis of Stochastic Fluid Models: Stationary and transient quantities with applications</a><p>本文首次针对随机流体模型建立了敏感性分析的理论与结果。<br>
◆推导了该类模型中关键稳态量和瞬态量的敏感性分析表达式。<br>
◆构建数值算例验证了该方法在劣化系统与保险风险过程等排队系统中的应用潜力。<br>
◆为更广泛的马尔可夫调制模型的敏感性分析研究奠定了理论基础。<br>
这些成果不仅填补了随机流体模型敏感性分析的空白，也拓宽了相关理论在复杂系统中的应用边界。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21051">Transcoding a 3D Gaussian Splatting Model from a Plenoptic Point Cloud or Mesh without the Original Multi-view Images</a><p>本文提出了一种端到端的转码管线，在无法获取原始多视图图像的情况下，可直接从现有的全光点云或网格模型生成3D高斯溅射模型。<br>
◆提出一种自定义初始化策略，有效引导3DGS模型的学习过程。<br>
◆引入几何约束机制，确保最终生成的3DGS模型与输入的点云或网格表面紧密对齐。<br>
实验表明，该管线生成的3DGS模型不仅视觉质量高，其使用的高斯点数量也远少于原始密集点云。<br>
与传统SfM初始化方法相比，该自定义初始化显著加快了模型的收敛速度，并实现了更清晰的表面表示。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19797">Depth2Pose: A Pose-Based Benchmark for Monocular Depth Estimation without Ground-Truth Depth</a> · <a href="https://kocurvik.github.io/depth2pose">代码</a><p>该论文提出Depth2Pose框架，将单目深度估计的评估与下游几何任务结合，解决了传统深度误差指标无法反映深度对下游任务有用性的问题。<br>
◆提出以相对相机位姿估计精度作为任务驱动的深度质量代理指标，通过结合深度预测与特征对应关系来评估单目深度估计器。<br>
◆打破对昂贵逐像素真实深度标注的依赖，仅需通过运动恢复结构获取相机位姿即可评估，使框架适用于大尺度或严重遮挡等困难场景。<br>
◆构建了D2P数据集，包含常见训练数据分布之外的极具挑战性的场景。<br>
实验表明，在传统基准上表现优异的方法在相同数据集上位姿指标良好，却难以泛化到D2P数据集，该评估框架及代码已开源。</p></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2605.18052">Efficient 3D Content Reconstruction and Generation</a><p>该论文致力于推动自动3D内容创建技术的发展，以替代耗时的人工建模和扫描流程。论文的核心贡献涵盖了3D生成与3D重建这两个互补的研究范式。<br>
◆在3D生成方面，提出了Instant3D方法，创新性地将多视角扩散与前馈稀疏视角3D重建相结合，在5至20秒内即可生成高质量的3D资产。<br>
◆在3D重建方面，开发了FastMap运动恢复结构流程，通过广泛结合一阶优化与融合GPU内核，相比现有最优方法实现了高达10倍的加速。<br>
◆FastMap在实现极致加速的同时，依然保持了与之前方法相当的相机位姿估计精度和下游新视角合成质量。</p></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2605.17014">RHINO: Reconstructing Human Interactions with Novel Objects from Monocular Videos</a> · <a href="https://lxxue.github.io/RHINO">代码</a><p>本文提出了RHINO三步框架，从单目RGB视频中共同恢复人、未知物体和静态场景的3D重建，解决了深度模糊、遮挡和运动纠缠的难题。同时，该研究构建了包含手持单目视频与4D捕捉真值的新数据集，并在新视角合成与4D重建任务上超越了现有基线。<br>
◆利用3D感知基础模型稳定结构恢复，分别从前景和背景像素提取粗糙物体形状与表观运动以及场景形状与相机运动。<br>
◆通过估计人体并从表观运动中减去相机运动来提取物体真实运动，成功将人、物体和场景对齐到统一的世界坐标系中。<br>
◆采用具有逐组件符号距离场的组合式神经场细化形状，并引入可微接触先验吸引表面同时惩罚穿透，提升重建的物理合理性。</p></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2605.16964">SemaVoice: Semantic-Aware Continuous Autoregressive Speech Synthesis</a><p>现有连续自回归语音合成存在语义建模与连续语音表示不匹配的问题，导致模型过度关注低级声学纹理而牺牲高级语义连贯性，加剧了生成误差累积。为解决此问题，本文提出SemaVoice，一种面向高保真零样本文本转语音的语义感知连续自回归框架。<br>
◆引入语音基础模型引导的对齐机制，精炼连续语音表示以更好捕获局部语义一致性与全局结构关系。<br>
◆在自回归框架内采用块级扩散头，基于精炼后的表示条件进行高质量语音合成。<br>
实验表明，SemaVoice在Seed-TTS基准上取得1.71%的英文词错率，主客观评估均媲美前沿开源系统，且验证了该对齐机制在不同表示粒度下的显著提升效果。</p></td></tr>
<tr><td>2026.05.15</td><td><a href="https://arxiv.org/pdf/2605.16628">SCARED-C: Corrected Camera Poses for Endoscopic Depth Estimation</a><p>本论文指出了广泛使用的内窥镜深度估计基准SCARED数据集存在非关键帧位姿误差严重的问题，导致其可靠标注仅限35个关键帧。<br>
◆提出SCARED-C修正数据集，利用运动恢复结构系统COLMAP重新估计所有帧的相机位姿，有效消除了原数据集由机器人运动学引入的误差。<br>
◆设计了尺度恢复步骤，通过关键帧的真实深度图将重建结果对齐到度量空间，确保了深度数据的物理尺度准确性。<br>
◆大幅扩充了高质量的可用数据，将可靠的RGB-D图像对数量从原本的35个增加至17135个。<br>
该研究还通过立体视差评估和单目深度估计实验验证了修正位姿的有效性，并公开了数据集与代码。</p></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.14880">Denoising-GS: Gaussian Splatting with Spatial-aware Denoising</a><p>本文提出Denoising-GS框架，将3D高斯溅射的优化过程重新定义为基元去噪过程，解决了现有方法仅调整位置而忽略空间结构从而引入噪声的问题。<br>
◆设计了保留空间优化流的优化器，实现连贯且有方向性的去噪而非随机扰动。<br>
◆提出空间梯度去噪策略，结合基元的空间支撑确保梯度一致性更新。<br>
◆引入基于不确定性的去噪模块，通过估计基元的不确定性来修剪冗余和噪声基元。<br>
◆采用空间连贯性细化策略，在稀疏区域选择性地分裂基元以维持结构完整性。<br>
实验表明该方法在提升新视角合成保真度的同时保持了表示紧凑性，在多个基准上达到最佳性能。</p></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.14629">Efficient Dense Matching for Enhanced Gaussian Splatting Using AV1 Motion Vectors</a><p>本文针对3D高斯泼溅依赖初始点云质量且传统SfM管道计算成本高、无纹理区域点云稀疏的问题，提出了一种基于AV1的特征检测与匹配管道。<br>
◆利用AV1视频编解码器固有的运动向量进行特征匹配，绕过了计算昂贵的穷举匹配，同时保持了几何鲁棒性。<br>
◆该管道能生成比传统SfM密集最多八倍的点云，有效解决了无纹理区域的稀疏性问题。<br>
这种增强的密集初始化直接提升了3DGS的整体性能表现。<br>
实验表明，该方法使VMAF指标提升了9分，且达到基准质量所需的平均训练时间减少了63%，显著提高了重建效率和视觉保真度。</p></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.12774">WildPose: A Unified Framework for Robust Pose Estimation in the Wild</a><p>本文提出了WildPose，一个统一的单目位姿估计框架，有效解决了动态环境下的位姿估计难题，同时在纯静态和低自运动场景中保持SOTA性能。<br>
◆创新性地将前馈模型的丰富感知前端与可微束调整的端到端优化两种强大范式相连接。<br>
◆基于冻结的预训练MASt3R特征骨干构建了3D感知更新算子，强化了模型的3D空间理解与特征关联能力。<br>
◆设计了高容量运动掩码检测器，利用同一骨干网络提取的多级3D感知特征精准识别并屏蔽动态物体干扰。<br>
广泛的实验证明，该框架在动态、静态及低自运动等多种基准测试上均持续超越现有方法。</p></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.12437">3D Gaussian Splatting for Efficient Retrospective Dynamic Scene Novel View Synthesis with a Standardized Benchmark</a><p>本文针对同步多视角动态场景的回顾式新视角合成问题，提出在具备强几何约束的同步多视角设置下，无需使用显式时间耦合或复杂多体约束。<br>
◆提出一种无时间变形约束的3D高斯溅射方法，通过初始化起始时刻的SfM点云并随时间传播优化高斯，实现高效的动态场景新视角合成。<br>
◆构建基于Blender的动态多视角数据集生成框架，能生成高质量同步摄像机阵列并以标准格式导出，消除坐标系与数据流水线的不一致性。<br>
◆利用该框架创建动态基准测试套件，在受控条件下对代表性NeRF和3DGS方法进行标准化评估，推动动态新视角合成方法可复现性研究。<br>
研究表明，在同步多视角配置下仅用3D高斯溅射即可高效实现动态场景合成，同时提供的数据框架填补了该领域标准化基准的空白。</p></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.11691">Compositional Neural Operators for Multi-Dimensional Fluid Dynamics</a><p>本文针对科学基础模型预训练成本高且缺乏可解释性的问题，提出了用于二维流体动力学的组合神经算子框架。该框架的核心思想是将复杂偏微分方程分解并预训练为一系列基础物理算子。<br>
◆构建了包含对流、扩散、非线性对流专用算子及泊松求解器的模块化库，有效解决了不可压缩流体中的压力与速度耦合问题。<br>
◆设计了带有聚合器的适应模块，通过最小化数据损失和源自控制方程的物理残差来学习基础算子间的非线性相互作用。<br>
在对流扩散、伯格斯和纳维-斯托克斯方程上的实验表明，该方法显著提升了模型对新物理系统的适应性与可解释性，并促进了预训练模块的高效复用。</p></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.10204">3DReflecNet: A Large-Scale Dataset for 3D Reconstruction of Reflective, Transparent, and Low-Texture Objects</a><p>本文针对反射、透明和弱纹理物体3D重建的难题，提出了超大规模混合数据集3DReflecNet。<br>
◆构建了超22TB的大规模混合数据集，包含逾12万个基于物理渲染的合成实例与1千多个真实世界物体，总计超700万帧多视角图像。<br>
◆数据涵盖多种材质、复杂光照及广泛几何形态，并创新性地利用扩散模型管道从真实与LLM合成的2D图像生成3D形状。<br>
◆为图像匹配、运动恢复结构、新视角合成、反射去除和重照明五个核心任务设计了评估基准。<br>
大量实验证明现有先进方法在这些复杂材质下难以保持精度，凸显了该数据集对推动鲁棒3D视觉模型发展的重要价值。</p></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.10174">BathyFacto: Refraction-Aware Two-Media Neural Radiance Fields for Bathymetry</a><p>BathyFacto是一种集成于Nerfstudio的折射感知双介质神经辐射场方法，旨在解决浅水测深中水面折射导致的深度偏差，生成高精度水下点云。<br>
◆提出基于共享哈希网格密度场与介质条件颜色头的双段光线追踪机制，依斯涅尔定律将光线分为空气直线段与水中折射段渲染。<br>
◆设计折线密度包装...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.05.08</td><td><a href="https://arxiv.org/pdf/2605.07143">TriP: A Triangle Puzzle Approach to Robust Translation Averaging</a><p>本文提出了TriP，一种基于三角形的鲁棒平移平均框架，旨在从成对相对平移方向中恢复相机位置。<br>
◆利用三角形几何推断局部边尺度，并在对数域同步重叠三角形的尺度以恢复全局边长，通过高阶一致性有效对抗恶意与结构化腐蚀。<br>
◆无需额外反塌缩约束即可避免塌缩问题，因为对数尺度同步在构造上直接排除了退化的零尺度解。<br>
◆为精确的相机位置恢复提供了极强的理论保证。<br>
该方法完全可并行化且计算高效，能自然扩展至数百万相机的图。<br>
在合成和真实数据集上的实验表明，TriP大幅超越了所有现有的平移平均方法。</p></td></tr>
<tr><td>2026.05.06</td><td><a href="https://arxiv.org/pdf/2605.05351">egenioussBench: A New Dataset for Geospatial Visual Localisation</a> · <a href="https://github.com/fratopa/egenioussBench">代码</a><p>◆ We present egenioussBench, a visual localisation benchmark built on geospatial reference data: a city-scale airborne 3D mesh and a CityGML LoD2 model.<br>
◆ This pairing reflects deployable mapping assets and supports true scalability beyond traditional SfM-based approaches.<br>
◆ The query data comprise smartphone images with centimetre-accurate, map-independent ground truth obtained via PPK and GCP/CP-aided adjustment.</p></td></tr>
<tr><td>2026.05.03</td><td><a href="https://arxiv.org/pdf/2605.01852">DP-SfM: Dual-Pixel Structure-from-Motion without Scale Ambiguity</a> · <a href="https://github.com/lilika-makabe/dp-sfm-tpami.git">代码</a><p>◆ Multi-view 3D reconstruction, namely, structure-from-motion followed by multi-view stereo, is a fundamental component of 3D computer vision.<br>
◆ In general, multi-view 3D reconstruction suffers from an unknown scale ambiguity unless a reference object of known size is present in the scene.<br>
◆ In this article, we show that multi-view images captured using a dual-pixel (DP) sensor can automatically resolve the scale ambiguity, without requiring a reference object or prior calibration.</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00450">Optimizing 3D Gaussian Splatting via Point Cloud Upsampling</a><details><summary>摘要</summary>本文旨在解决3D高斯溅射性能严重依赖初始种子点质量的问题，通过点云上采样优化其初始化过程。研究评估了线性插值、三角插值、样条表面重建、移动最小二乘和Voronoi生成等多种点云上采样方法。<br>
◆提出了一种深度引导的点提升方法，利用深度图保持与运动恢复结构重建的几何一致性。<br>
◆揭示了不同上采样策略的适用场景，如表面重建方法适用于有机细节场景，简单插值适用于分段平滑几何。<br>
◆证实深度引导方法在整个场景特别是无纹理区域能有效添加几何感知点。<br>
研究最终基于场景特征和计算约束，为选择合适的上采样方法提供了实用指南，推进了对点云初始化影响3DGS质量的理解。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31414">Beyond Instance-Level Alignment and Uniformity: Semantic Factor Learning for Collaborative Filtering</a><details><summary>摘要</summary>本文提出SaFeAU框架，通过语义因子增强对齐与均匀性，解决传统协同过滤实例级学习导致的假阴性标签问题，使矩阵分解无需图邻域聚合即可捕获高阶协同过滤信号。<br>
◆提出语义因子路由，将物品表示解耦为独立的全局语义因子。<br>
◆设计语义因子匹配，识别与已交互物品共享语义因子的未交互物品作为潜在正样本，丰富稀疏监督信号。<br>
◆构建语义对齐，同时对观测和潜在正样本对进行对齐，并促进用户与物品表示的均匀性。<br>
实验表明，该框架在稀疏数据集上的推荐准确度和计算效率均优于现有的图卷积与矩阵分解方法。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30513">The JADES Mass-Metallicity and Fundamental Metallicity Relations at $z\gtrsim2$ Using New High-Redshift Metallicity Calibrations</a><details><summary>摘要</summary>◆本文利用JADES中601个恒星形成星系的JWST/NIRSpec叠加光谱，系统测量了1.4&lt;z&lt;7.0的质量-金属丰度关系和基本金属丰度关系。<br>
◆创新点在于采用基于高红移星系的最新强发射线金属丰度标定，降低了传统本地标定用于早期宇宙时的系统偏差。<br>
◆研究发现MZR斜率从本地到z≈5演化较弱，但归一化随红移平滑下降，表明星系气体金属富集随宇宙时间逐步增强。<br>
◆在z≳5，低质量星系金属丰度继续下降而高质量端相对稳定，导致MZR整体变陡，揭示早期低质量星系更受反馈和气体流动影响。<br>
◆论文还发现固定质量下金属丰度与SFMS偏移存在较弱反相关，说明FMR可能在z≈5已开始形成，并指出现有模拟尚难同时再现各红移的斜率和归一化。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30310">City-Mesh3R: Simulation-Ready City-Scale 3D Mesh Reconstruction from Multi-View Images</a><details><summary>摘要</summary>本文提出City-Mesh3R框架，实现从大规模无序图像直接重建适用于仿真的城市级高保真水密三维网格，克服了现有方法几何缺失和表面噪声的问题。<br>
◆采用基于分治策略的端到端图像到网格重建流程，取代传统的全局稀疏SfM初始化与分布式稠密重建，使模型可扩展至任意大规模场景。<br>
◆利用拓扑图像聚类进行聚类独立稀疏SfM与地图合并，无需穷举图像特征匹配即可构建稀疏城市地图。<br>
◆结合几何感知相机选择与曲率感知自适应顶点密度重网格化技术进行表面细化，有效保障网格几何规则且细节精细。<br>
◆通过空间分区与网格缝合技术无缝拼接局部网格，生成全局水密城市网格，验证了分布式端到端处理的卓越扩展性与重建保真度。</details></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28125">CLEAR-NeRF: Collinearity and Local-region Enhanced Accurate 3D Reconstruction in Unbounded Scenes</a><details><summary>摘要</summary>本研究提出CLEAR-NeRF方法，将基于NeRF的三维重建应用于多关注区域的无界场景，提升了应对光照和位姿变化的鲁棒性，并确保了适用于数字孪生的度量精度。<br>
◆自动局部区域定位检测与重建，无需增加子模块即可无缝优先处理关注区域。<br>
◆共线性强制的射线采样，以学习平滑的平面和曲面。<br>
◆深度定位邻域点提取，有效抑制表面伪影。<br>
◆几何相关颜色聚合，缓解由光照和位姿引起的颜色变化。<br>
实验表明该方法的性能显著优于基线NeRF模型和传统SfM-MVS解决方案。</details></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26725">Joint 2D-3D Segmentation and Association in Street-level Imaging</a><details><summary>摘要</summary>本文提出了一种联合2D-3D分割与关联的统一框架，将视觉语义与多视图几何推理相结合以解析街景图像。<br>
◆提出基于零样本检测分割与运动恢复结构重建的跨视图对应方法，摆脱了传统对时序帧跟踪的依赖。<br>
◆设计了3D驱动的关联机制取代传统2D多目标跟踪，利用几何一致性在宽基线视角和多变条件下稳健保持目标身份。<br>
该流水线融合了2D纹理线索与全局3D上下文，具备高度扩展性且适用于多种对象类型。<br>
实验证明，该框架在真实序列覆盖度上大幅提升，在复杂城市场景中较纯2D跟踪方法实现了22%的性能增益。</details></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26103">Global Structure-from-Motion Meets Feedforward Reconstruction</a> · <a href="https://github.com/colmap/gluemap">代码</a><details><summary>摘要</summary>该论文深入分析了传统运动恢复结构方法在低纹理和对称等复杂场景易失败，而前馈重建方法虽能应对这些挑战却受限于可扩展性与精度的现状。<br>
为此，论文提出了一种全新的SfM流程，成功将传统方法与前馈方法的优势相结合。<br>
◆系统性分析了两类方法的局限性，并创新性地融合了传统SfM与前馈3D重建技术。<br>
◆设计出优势互补的全新管线，既具备前馈方法在退化场景下的强鲁棒性，又保留了传统方法在标准场景下的高精度与可扩展性。<br>
实验证明该方法在广泛场景中均达到了最先进水平，并且已将系统开源供社区使用。</details></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25294">Geometry-Aware Image Flow Matching</a><details><summary>摘要</summary>本文针对自然图像生成领域局限于欧几里得假设而忽略数据内在几何结构的问题展开研究。研究发现自然图像的语义信息主要编码在方向分量中，范数分量可由全局平均值近似，这表明自然图像能在超球面上被有效建模。<br>
◆提出球面最优传输流匹配方法，利用角距离实现几何感知的生成建模。<br>
◆提出球面流匹配方法，将动态过程直接约束在流形上进行求解。<br>
实验证明这些几何感知方法的性能显著优于欧几里得基线模型。本工作为弥合黎曼流形建模与自然图像生成之间的鸿沟提供了全新视角。</details></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23397">Joint Target-Less Intrinsic and Extrinsic Camera-LiDAR Calibration using Deep Point Correspondences</a><details><summary>摘要</summary>本文提出首个完全无需标定板的相机与激光雷达联合标定流程，突破了现有基于深度点对应的标定方法需已知内参的局限。该方法利用深度像素点对应关系，可同时估计包含径向与切向畸变的针孔相机内参以及相机与激光雷达的外参。<br>
◆通过运动恢复结构实现相机内参的自动初始化。<br>
◆将相机与激光雷达特征匹配推广至包含畸变且内参未知的原始图像。<br>
◆将对应点估计与内参及外参的联合非线性优化进行紧密耦合。<br>
在KITTI数据集上的实验表明，该联合标定方法在恢复精确内参的同时有效提升了外参的标定精度。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21599">JWST Advanced Deep Extragalactic Survey (JADES) Data Release 5: stellar population catalogue for galaxies in GOODS-N and GOODS-S</a><details><summary>摘要</summary>本文发布了JADES第五次数据释放的星系恒星种群星表，利用深空JWST成像和多波段数据对GOODS-N和GOODS-S区域约50万个源进行了均匀的贝叶斯物理性质推断。<br>
星表推导了恒星质量、恒星形成率及尘埃消光等参数的后验分布，推进了对z=1至9约35万个星系低质量极限的测量和近期恒星形成约束。<br>
◆创新性地采用随红移演化的星系主序先验来建模非参数化星系恒星形成历史，在保留非参数灵活性的同时为其提供了物理驱动的长期形状。<br>
◆该先验将恒星质量增长与恒星形成率相联系，允许数据支持下的显著偏离，有效缓解了暗弱源的非物理解并减少了红移、年龄、尘埃与金属丰度间的简并性。<br>
经过验证的公开星表为研究宇宙演化中星系生长、熄灭及恒星质量积累提供了可靠的统计样本。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21209">Sensitivity analysis of Stochastic Fluid Models: Stationary and transient quantities with applications</a><details><summary>摘要</summary>本文首次针对随机流体模型建立了敏感性分析的理论与结果。<br>
◆推导了该类模型中关键稳态量和瞬态量的敏感性分析表达式。<br>
◆构建数值算例验证了该方法在劣化系统与保险风险过程等排队系统中的应用潜力。<br>
◆为更广泛的马尔可夫调制模型的敏感性分析研究奠定了理论基础。<br>
这些成果不仅填补了随机流体模型敏感性分析的空白，也拓宽了相关理论在复杂系统中的应用边界。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21051">Transcoding a 3D Gaussian Splatting Model from a Plenoptic Point Cloud or Mesh without the Original Multi-view Images</a><details><summary>摘要</summary>本文提出了一种端到端的转码管线，在无法获取原始多视图图像的情况下，可直接从现有的全光点云或网格模型生成3D高斯溅射模型。<br>
◆提出一种自定义初始化策略，有效引导3DGS模型的学习过程。<br>
◆引入几何约束机制，确保最终生成的3DGS模型与输入的点云或网格表面紧密对齐。<br>
实验表明，该管线生成的3DGS模型不仅视觉质量高，其使用的高斯点数量也远少于原始密集点云。<br>
与传统SfM初始化方法相比，该自定义初始化显著加快了模型的收敛速度，并实现了更清晰的表面表示。</details></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19797">Depth2Pose: A Pose-Based Benchmark for Monocular Depth Estimation without Ground-Truth Depth</a> · <a href="https://kocurvik.github.io/depth2pose">代码</a><details><summary>摘要</summary>该论文提出Depth2Pose框架，将单目深度估计的评估与下游几何任务结合，解决了传统深度误差指标无法反映深度对下游任务有用性的问题。<br>
◆提出以相对相机位姿估计精度作为任务驱动的深度质量代理指标，通过结合深度预测与特征对应关系来评估单目深度估计器。<br>
◆打破对昂贵逐像素真实深度标注的依赖，仅需通过运动恢复结构获取相机位姿即可评估，使框架适用于大尺度或严重遮挡等困难场景。<br>
◆构建了D2P数据集，包含常见训练数据分布之外的极具挑战性的场景。<br>
实验表明，在传统基准上表现优异的方法在相同数据集上位姿指标良好，却难以泛化到D2P数据集，该评估框架及代码已开源。</details></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2605.18052">Efficient 3D Content Reconstruction and Generation</a><details><summary>摘要</summary>该论文致力于推动自动3D内容创建技术的发展，以替代耗时的人工建模和扫描流程。论文的核心贡献涵盖了3D生成与3D重建这两个互补的研究范式。<br>
◆在3D生成方面，提出了Instant3D方法，创新性地将多视角扩散与前馈稀疏视角3D重建相结合，在5至20秒内即可生成高质量的3D资产。<br>
◆在3D重建方面，开发了FastMap运动恢复结构流程，通过广泛结合一阶优化与融合GPU内核，相比现有最优方法实现了高达10倍的加速。<br>
◆FastMap在实现极致加速的同时，依然保持了与之前方法相当的相机位姿估计精度和下游新视角合成质量。</details></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2605.17014">RHINO: Reconstructing Human Interactions with Novel Objects from Monocular Videos</a> · <a href="https://lxxue.github.io/RHINO">代码</a><details><summary>摘要</summary>本文提出了RHINO三步框架，从单目RGB视频中共同恢复人、未知物体和静态场景的3D重建，解决了深度模糊、遮挡和运动纠缠的难题。同时，该研究构建了包含手持单目视频与4D捕捉真值的新数据集，并在新视角合成与4D重建任务上超越了现有基线。<br>
◆利用3D感知基础模型稳定结构恢复，分别从前景和背景像素提取粗糙物体形状与表观运动以及场景形状与相机运动。<br>
◆通过估计人体并从表观运动中减去相机运动来提取物体真实运动，成功将人、物体和场景对齐到统一的世界坐标系中。<br>
◆采用具有逐组件符号距离场的组合式神经场细化形状，并引入可微接触先验吸引表面同时惩罚穿透，提升重建的物理合理性。</details></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2605.16964">SemaVoice: Semantic-Aware Continuous Autoregressive Speech Synthesis</a><details><summary>摘要</summary>现有连续自回归语音合成存在语义建模与连续语音表示不匹配的问题，导致模型过度关注低级声学纹理而牺牲高级语义连贯性，加剧了生成误差累积。为解决此问题，本文提出SemaVoice，一种面向高保真零样本文本转语音的语义感知连续自回归框架。<br>
◆引入语音基础模型引导的对齐机制，精炼连续语音表示以更好捕获局部语义一致性与全局结构关系。<br>
◆在自回归框架内采用块级扩散头，基于精炼后的表示条件进行高质量语音合成。<br>
实验表明，SemaVoice在Seed-TTS基准上取得1.71%的英文词错率，主客观评估均媲美前沿开源系统，且验证了该对齐机制在不同表示粒度下的显著提升效果。</details></td></tr>
<tr><td>2026.05.15</td><td><a href="https://arxiv.org/pdf/2605.16628">SCARED-C: Corrected Camera Poses for Endoscopic Depth Estimation</a><details><summary>摘要</summary>本论文指出了广泛使用的内窥镜深度估计基准SCARED数据集存在非关键帧位姿误差严重的问题，导致其可靠标注仅限35个关键帧。<br>
◆提出SCARED-C修正数据集，利用运动恢复结构系统COLMAP重新估计所有帧的相机位姿，有效消除了原数据集由机器人运动学引入的误差。<br>
◆设计了尺度恢复步骤，通过关键帧的真实深度图将重建结果对齐到度量空间，确保了深度数据的物理尺度准确性。<br>
◆大幅扩充了高质量的可用数据，将可靠的RGB-D图像对数量从原本的35个增加至17135个。<br>
该研究还通过立体视差评估和单目深度估计实验验证了修正位姿的有效性，并公开了数据集与代码。</details></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.14880">Denoising-GS: Gaussian Splatting with Spatial-aware Denoising</a><details><summary>摘要</summary>本文提出Denoising-GS框架，将3D高斯溅射的优化过程重新定义为基元去噪过程，解决了现有方法仅调整位置而忽略空间结构从而引入噪声的问题。<br>
◆设计了保留空间优化流的优化器，实现连贯且有方向性的去噪而非随机扰动。<br>
◆提出空间梯度去噪策略，结合基元的空间支撑确保梯度一致性更新。<br>
◆引入基于不确定性的去噪模块，通过估计基元的不确定性来修剪冗余和噪声基元。<br>
◆采用空间连贯性细化策略，在稀疏区域选择性地分裂基元以维持结构完整性。<br>
实验表明该方法在提升新视角合成保真度的同时保持了表示紧凑性，在多个基准上达到最佳性能。</details></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.14629">Efficient Dense Matching for Enhanced Gaussian Splatting Using AV1 Motion Vectors</a><details><summary>摘要</summary>本文针对3D高斯泼溅依赖初始点云质量且传统SfM管道计算成本高、无纹理区域点云稀疏的问题，提出了一种基于AV1的特征检测与匹配管道。<br>
◆利用AV1视频编解码器固有的运动向量进行特征匹配，绕过了计算昂贵的穷举匹配，同时保持了几何鲁棒性。<br>
◆该管道能生成比传统SfM密集最多八倍的点云，有效解决了无纹理区域的稀疏性问题。<br>
这种增强的密集初始化直接提升了3DGS的整体性能表现。<br>
实验表明，该方法使VMAF指标提升了9分，且达到基准质量所需的平均训练时间减少了63%，显著提高了重建效率和视觉保真度。</details></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.12774">WildPose: A Unified Framework for Robust Pose Estimation in the Wild</a><details><summary>摘要</summary>本文提出了WildPose，一个统一的单目位姿估计框架，有效解决了动态环境下的位姿估计难题，同时在纯静态和低自运动场景中保持SOTA性能。<br>
◆创新性地将前馈模型的丰富感知前端与可微束调整的端到端优化两种强大范式相连接。<br>
◆基于冻结的预训练MASt3R特征骨干构建了3D感知更新算子，强化了模型的3D空间理解与特征关联能力。<br>
◆设计了高容量运动掩码检测器，利用同一骨干网络提取的多级3D感知特征精准识别并屏蔽动态物体干扰。<br>
广泛的实验证明，该框架在动态、静态及低自运动等多种基准测试上均持续超越现有方法。</details></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.12437">3D Gaussian Splatting for Efficient Retrospective Dynamic Scene Novel View Synthesis with a Standardized Benchmark</a><details><summary>摘要</summary>本文针对同步多视角动态场景的回顾式新视角合成问题，提出在具备强几何约束的同步多视角设置下，无需使用显式时间耦合或复杂多体约束。<br>
◆提出一种无时间变形约束的3D高斯溅射方法，通过初始化起始时刻的SfM点云并随时间传播优化高斯，实现高效的动态场景新视角合成。<br>
◆构建基于Blender的动态多视角数据集生成框架，能生成高质量同步摄像机阵列并以标准格式导出，消除坐标系与数据流水线的不一致性。<br>
◆利用该框架创建动态基准测试套件，在受控条件下对代表性NeRF和3DGS方法进行标准化评估，推动动态新视角合成方法可复现性研究。<br>
研究表明，在同步多视角配置下仅用3D高斯溅射即可高效实现动态场景合成，同时提供的数据框架填补了该领域标准化基准的空白。</details></td></tr>
<tr><td>2026.05.12</td><td><a href="https://arxiv.org/pdf/2605.11691">Compositional Neural Operators for Multi-Dimensional Fluid Dynamics</a><details><summary>摘要</summary>本文针对科学基础模型预训练成本高且缺乏可解释性的问题，提出了用于二维流体动力学的组合神经算子框架。该框架的核心思想是将复杂偏微分方程分解并预训练为一系列基础物理算子。<br>
◆构建了包含对流、扩散、非线性对流专用算子及泊松求解器的模块化库，有效解决了不可压缩流体中的压力与速度耦合问题。<br>
◆设计了带有聚合器的适应模块，通过最小化数据损失和源自控制方程的物理残差来学习基础算子间的非线性相互作用。<br>
在对流扩散、伯格斯和纳维-斯托克斯方程上的实验表明，该方法显著提升了模型对新物理系统的适应性与可解释性，并促进了预训练模块的高效复用。</details></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.10204">3DReflecNet: A Large-Scale Dataset for 3D Reconstruction of Reflective, Transparent, and Low-Texture Objects</a><details><summary>摘要</summary>本文针对反射、透明和弱纹理物体3D重建的难题，提出了超大规模混合数据集3DReflecNet。<br>
◆构建了超22TB的大规模混合数据集，包含逾12万个基于物理渲染的合成实例与1千多个真实世界物体，总计超700万帧多视角图像。<br>
◆数据涵盖多种材质、复杂光照及广泛几何形态，并创新性地利用扩散模型管道从真实与LLM合成的2D图像生成3D形状。<br>
◆为图像匹配、运动恢复结构、新视角合成、反射去除和重照明五个核心任务设计了评估基准。<br>
大量实验证明现有先进方法在这些复杂材质下难以保持精度，凸显了该数据集对推动鲁棒3D视觉模型发展的重要价值。</details></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.10174">BathyFacto: Refraction-Aware Two-Media Neural Radiance Fields for Bathymetry</a><details><summary>摘要</summary>BathyFacto是一种集成于Nerfstudio的折射感知双介质神经辐射场方法，旨在解决浅水测深中水面折射导致的深度偏差，生成高精度水下点云。<br>
◆提出基于共享哈希网格密度场与介质条件颜色头的双段光线追踪机制，依斯涅尔定律将光线分为空气直线段与水中折射段渲染。<br>
◆设计折线密度包装...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.05.08</td><td><a href="https://arxiv.org/pdf/2605.07143">TriP: A Triangle Puzzle Approach to Robust Translation Averaging</a><details><summary>摘要</summary>本文提出了TriP，一种基于三角形的鲁棒平移平均框架，旨在从成对相对平移方向中恢复相机位置。<br>
◆利用三角形几何推断局部边尺度，并在对数域同步重叠三角形的尺度以恢复全局边长，通过高阶一致性有效对抗恶意与结构化腐蚀。<br>
◆无需额外反塌缩约束即可避免塌缩问题，因为对数尺度同步在构造上直接排除了退化的零尺度解。<br>
◆为精确的相机位置恢复提供了极强的理论保证。<br>
该方法完全可并行化且计算高效，能自然扩展至数百万相机的图。<br>
在合成和真实数据集上的实验表明，TriP大幅超越了所有现有的平移平均方法。</details></td></tr>
<tr><td>2026.05.06</td><td><a href="https://arxiv.org/pdf/2605.05351">egenioussBench: A New Dataset for Geospatial Visual Localisation</a> · <a href="https://github.com/fratopa/egenioussBench">代码</a><details><summary>摘要</summary>◆ We present egenioussBench, a visual localisation benchmark built on geospatial reference data: a city-scale airborne 3D mesh and a CityGML LoD2 model.<br>
◆ This pairing reflects deployable mapping assets and supports true scalability beyond traditional SfM-based approaches.<br>
◆ The query data comprise smartphone images with centimetre-accurate, map-independent ground truth obtained via PPK and GCP/CP-aided adjustment.</details></td></tr>
<tr><td>2026.05.03</td><td><a href="https://arxiv.org/pdf/2605.01852">DP-SfM: Dual-Pixel Structure-from-Motion without Scale Ambiguity</a> · <a href="https://github.com/lilika-makabe/dp-sfm-tpami.git">代码</a><details><summary>摘要</summary>◆ Multi-view 3D reconstruction, namely, structure-from-motion followed by multi-view stereo, is a fundamental component of 3D computer vision.<br>
◆ In general, multi-view 3D reconstruction suffers from an unknown scale ambiguity unless a reference object of known size is present in the scene.<br>
◆ In this article, we show that multi-view images captured using a dual-pixel (DP) sensor can automatically resolve the scale ambiguity, without requiring a reference object or prior calibration.</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
