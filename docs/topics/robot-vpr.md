# Robot VPR

[← 全部分组](../archive.md) · 共 **29** 篇

<details>
<summary><strong>展开本组摘要</strong> · 29 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09360">Precision-Weighted Visual-Language Reranking for Visual Place Recognition: A Controlled Evaluation</a><p>本文系统评估面向视觉地点识别的精度加权视觉语言重排PWF，核心贡献是提出并受控检验一种无需学习融合网络的源校准自适应加权方法。<br>
◆提出PWF，从视觉统计不确定性与语言不确定性推导查询特定视觉语言权重，在视觉候选集内重排检索结果。<br>
◆设计严格受控评估协议，仅在MSLS-val校准后冻结参数，并在MSLS held-out、AmsterTime和Nordland-aligned上跨EigenPlaces与CosPlace骨干验证。<br>
◆引入语言不确定性LU并检验其与语言排序误差的关系，同时分析候选集正样本数的混杂影响。<br>
◆使用target-oracle常量权重包络诊断自适应加权收益，发现多数自适应结果可由数据集特定常量权重匹配或接近。<br>
实验表明PWF仅在部分设置提升检索，不能稳定优于源调常量融合或调优sigmoid门控基线，LU的预测关联也不跨数据集一致，因而未证实不确定性自适应加权具有一致优势。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37888">Localization Is Sufficient for GPS-Denied Aerial Navigation</a><p>论文将无GPS无人机闭环导航形式化为连续POMDP，在未知起点、无预设航线、定位链无惯性里程计且无训练条件下，仅凭序列观测和预获取参考图到达已知目标。<br>
◆提出有限样本信念集中界，揭示定位精度由地形显著性与参考图陈旧性之差决定，控制器只能通过选择裕度采样位置影响收敛速率。<br>
◆给出匹配下界，证明裕度近均匀时绕行收益受地图决定因子限制、陈旧性主导时绕行完全无效，并指出裕度剧变区间可能受益但现有基准未覆盖。<br>
◆实证表明定位是约束瓶颈，提出以现成基础模型描述子加权粒子滤波并直接指向目标的零训练方案，在SwissView和xBD上达到0.91/0.60，优于最强RL基线0.76/0.36和SLAM+A流程的0.51/0.08，且地图老化时优势扩大。<br>
◆发现四种主动定位机制在两基准上无提升且常降低效率，支持理论预测。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.35750">LAPSE: An Egocentric Indoor Benchmark for Continual Visual Place Recognition across Scenes and Illumination</a><p>LAPSE是一个面向室内跨场景与跨光照的自我中心持续视觉位置识别基准，弥补室内VPR评测不足。作者用四足机器人自主采集五个日常场景，其中四个场景分别有亮/暗两次遍历，另有一条仅亮走廊；真值由每次遍历重定位到先验LiDAR地图获得，并用独立AprilTag参考验证轨迹精度。对2016—2026年十三种方法的评测显示，同场景同条件检索结果紧密聚集，而亮到暗跨会话检索精度更低且方法间差异扩大一倍以上；数据集和评测代码将发布。<br>
◆ 提出面向室内跨场景与跨光照的自我中心持续VPR基准LAPSE。<br>
◆ 构建四足机器人自主采集的亮/暗配对遍历与仅亮走廊多场景数据。<br>
◆ 采用LiDAR地图重定位真值并用AprilTag独立验证，支持以场景和光照为序列轴的持续VPR评测。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2608.06847">What Should Visual Place Recognition Be Invariant To? Rethinking Condition Invariance in Visual Place Recognition</a><p>这篇论文针对长期视觉位置识别（VPR）中的关键问题展开研究，指出当前VPR方法在匹配过程中容易受光照、天气、季节等条件信息干扰，可能依据条件相似性而非地点身份进行检索。<br>
◆ 提出Distractor-Augmented Recall（DAR）评估指标，通过向数据库注入干扰图像来分离和量化干扰物的影响，揭示现有方法在标准Recall@1下的排名与DAR@1排名存在显著差异。<br>
◆ 提出对VPR描述子进行条件抑制，采用INLP和LEACE方法去除描述子中编码的照明、天气、季节等条件信息。<br>
◆ 在11种VPR方法和6个数据集上的实验表明，条件抑制普遍提升DAR@1性能而不降低标准R@1，证实抗干扰鲁棒性与标准检索性能是相互独立的维度。<br>
该研究的核心贡献在于揭示了VPR模型&quot;识别地点还是识别条件&quot;这一被忽视的问题，为构建更鲁棒的VPR系统提供了新的评估框架和解决方案。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.21996">Beyond Appearance: Where Forest Visual Place Recognition Actually Fails</a><p>本文在WildCross基准上以MegaLoc为外观基线，系统评估时序、语言、结构与几何上下文能否超越纯外观森林视觉位置识别，并分析各表示的失效边界。<br>
◆ 构建统一评估框架，联合考察score/descriptor序列匹配、视觉语言描述与重排、场景图及LiDAR深度茎干图等多类上下文表示。<br>
◆ 发现同向重访中score-space序列匹配在高精度区显著优于单帧基线，100%精度下召回率由50.9%升至71.6%，而descriptor-space反而降至36.5%。<br>
◆ 揭示其余上下文缺乏稳定增益：描述地点判别力有限、重排受初始候选表约束、茎干图即使有LiDAR深度仍较弱。<br>
结论表明森林VPR的瓶颈不仅在外观相似，更在于上下文表示的判别力与候选覆盖不足。</p></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2607.12818">Breaking Déjà Vu: Independent Auditing of Visual Place Recognition through Vision-Language Reasoning</a><p>本文针对真实部署中VPR匹配阈值依赖标注验证数据、环境变化下不可靠的问题，提出独立的后检索验证框架Visual Place Recognition Auditing。<br>
◆ 将视觉语言模型引入VPR验证，通过联合推理查询图像与候选图像实现实例级匹配审核，而非依赖传统置信度或固定阈值。<br>
◆ 该方法无需架构特定置信度、数据集相关阈值或部署环境先验知识，可作为独立模块对现有VPR方法进行事后验证。<br>
◆ 在六个基准数据集上结合五种先进VPR方法和四种视觉语言模型进行系统评估。<br>
结果显示，该方法相较先进方法平均提升recall@1 13.6%，将误接受率降至12%，同时保持精度高于95%、覆盖率高于75%。<br>
这提升了环境变化和安全关键场景下VPR部署的可靠性。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05084">Sparse Anchors for Visual Multi-Session Registration in Changing Environments</a><p>论文面向变化环境下的视觉多会话注册，将新查询会话轨迹对齐到已有参考地图，解决显著视觉与结构变化导致跨会话对应仅部分可用的问题。<br>
◆提出以稀疏但可靠的绝对位姿锚点结合会话内相对位姿约束，通过鲁棒位姿图优化完成整条查询轨迹的注册。<br>
◆利用视觉地点识别、局部特征匹配和几何验证生成绝对对齐假设，并用序列一致性剔除不一致假设以保留锚点。<br>
◆采用高斯特征场上的特征度量对齐对锚点进行细化，提高绝对约束精度。<br>
◆在HILTI26的15个跨会话实验上验证，1米召回率达94.4%、5米召回率达100.0%，优于独立图像定位和直接SfM几何注册。<br>
总体贡献是证明即使仅部分查询会话存在可靠跨会话对应，稀疏可靠锚点也能实现准确且完整的轨迹注册。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35642">VPR-Space: A Benchmark for Visual Place Recognition in Space Analog Domains</a> · <a href="https://github.com/rfechner/VPR-Space}$">代码</a><p>论文提出VPR-Space，一个面向地外表面及太空模拟域的视觉地点识别新基准，用于评估VPR在特征贫乏环境中的能力。<br>
◆收集了16个基于太空模拟域现有数据的VPR数据库-查询数据集，覆盖环境、视角变化和光照条件等多类挑战。<br>
◆提出一种面向下游SLAM价值的VPR真值生成方法，利用先进相对位姿估计器集成性能构建GT矩阵，替代固定位姿阈值判定。<br>
◆系统评估了9种先进VPR方法，结果显示现有方法仍有较大提升空间，并为未来研究指明方向。<br>
该工作还公开了数据集预发布版本，为月球或火星等极端环境下的VPR与SLAM研究提供评测基础。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16022">Removing the Compute Bottleneck for Event-based Visual Place Recognition with Spiking Neural Networks</a><p>本文针对事件视觉地点识别下游仍采用稠密类帧计算、丢失低延迟优势的问题，提出在普通CPU上数十微秒内完成查询的稀疏脉冲神经网络方案。<br>
◆ 采用加性STDP训练两层SNN，使权重矩阵形成强双峰分布，便于激进幅度剪枝。<br>
◆ 推理时仅读取查询活跃像素对应的剪枝权重，避免稠密计算和无效访存。<br>
◆ 由于存活权重幅度接近均匀，神经元打分简化为匹配突触的整数计数，而非加权求和，从而降低单查询延迟。<br>
◆ 该稀疏计算规模小到可常驻CPU片上高速缓存，支持低延迟执行。<br>
在三个事件VPR基准上，该方法召回超过LENS，延迟降低5.5至6.2倍至数十微秒，并匹配稠密版本和SAD基线召回，同时读取权重少10倍，表明事件输入与学习权重的稀疏性已可用于传统处理器低延迟推理。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09631">Fast and Robust Teach-and-Repeat Navigation Using MixVPR Visual Place Recognition*</a><p>本文针对现有深度学习 teach-and-repeat 导航计算量大、实际部署受限的问题，提出了基于 MixVPR 视觉地点识别的新型导航系统。该系统面向长期移动机器人导航，可在非结构化和动态环境中完成定位与重复路径跟踪。<br>
◆ 将现代视觉地点识别方法 MixVPR 引入 teach-and-repeat 框架，实现快速且鲁棒的视觉定位。<br>
◆ 在保持与先进系统相当的导航精度和鲁棒性同时，显著降低计算与硬件需求。<br>
◆ 通过真实室内外环境测试验证了系统的通用性，使其适合多种机器人平台和实际应用。<br>
实验表明，该系统兼具高精度、强鲁棒性和低部署门槛，为实用化 teach-and-repeat 导航提供了高效方案。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34702">MarsLab: A Martian Rover Simulator for Planetary Rover Autonomous Navigation</a> · <a href="https://kimhoyun-robotair.github.io/MarsLab/">代码</a><p>MarsLab是面向火星车自主导航的开源ROS2原生模拟器，用于在部署前研究非结构化地形、光照变化、大气尘埃和通信受限等条件。<br>
◆ 它将HiRISE衍生地形与程序化地形结合，并支持岩石、陨石坑、太阳光照和大气尘埃等参数化定制。<br>
◆ 它在NVIDIA Isaac Sim中运行毅力号级火星车，并通过标准ROS2话题发布RGB、深度、RGB-D点云、LiDAR、IMU、轮式里程计和GT位姿。<br>
◆ 它提供统一SLAM基准，覆盖不同传感模态、尘埃水平、场景几何和路线长度。<br>
◆ 它提供VPR基准，在重复火星基地遍历中考察光照与尘埃变化下的地点识别。<br>
最后，它用共享GT轨迹在同一模拟器中比较轨迹级估计与图像级地点识别，并开源项目页面。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.27370">Geometry-Conditioned Visual Place Recognition in Natural Environments</a><p>本文提出面向自然环境的视觉地点识别方法，利用几何结构比视觉外观更持久的特性，应对重复植被、稀疏地标和显著视角变化。<br>
◆ 提出Depth-Aware Distillation，用几何基础模型推断几何并条件化视觉基础模型的token表示，且无需深度传感器。<br>
◆ 不把几何作为额外输入模态，而是将图像对齐深度投影到VFM token空间，通过通道式几何条件调制视觉表示。<br>
◆ 设计两阶段教师引导学习，先将几何条件表示锚定到预训练外观空间，再精炼以增强地点判别能力。<br>
在WildCross基准上，DAD将平均跨序列Recall@1从61.41%提升至66.37%，Recall@5从65.86%提升至72.49%，逆序和长期外观变化下增益最大。<br>
结果表明，GFM派生几何能在外观不可靠时为VPR提供持久的结构先验。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26766">TM-APR: Thermal Temporal-Memory Localization via Analytic Online Adaptation</a><p>本文提出TM-APR，面向热视觉位置识别实现鲁棒域不变地点识别与在线自适应定位。<br>
◆ 首次将解析类增量学习ACIL与域不变VPR结合，发现无梯度矩阵更新可构成优于传统微调的强基线。<br>
◆ 建立ACIL与现代控制理论的代数等价关系，突破其线性假设对极端非线性热波动的脆弱性。<br>
◆ 将无迹传播U-ACIL、高斯混合划分GMM-ACIL与极小极大H∞优化H∞-ACIL直接嵌入ACIL更新循环。<br>
◆ 保证O(1)闭式矩阵更新并绕过反向传播，使在线学习延迟严格低于传感器采集间隔。<br>
该框架消除实时SLAM轨迹跳变，为热VPR在线部署提供高效、鲁棒的新范式。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2607.04745">Route-MHT: Multimodal Transformer Guardrails for Thermal Visual Place Recognition</a><p>本文针对热红外视觉位置识别（TIR-VPR）在分布外条件下产生的过度自信强制匹配失败问题，提出了一种名为轨迹锚定优化（TAO）的新型后端处理方法。TAO将传统多假设跟踪（MHT）中指数级复杂度的并行轨迹评估问题，转化为批量化SE(2) Procrustes对齐问题，通过张量级向量化与单次调用的批量SVD计算，绕开动态树扩展过程，实现了严格的每帧O(KN)实时性能。在零泄漏评估协议下，论文揭示了一个关键发现：在5米以下的微观尺度，由于局部视觉歧义性，被动几何后端无法数学分离度量定位误差与连贯性幻觉；而在宏观尺度上，K=100条分散假设会打破滑动窗口内的刚性时序共视约束，使联合优化残差急剧上升。TAO由此构建了一个10米的宏观收敛盆地，能够可靠地隔离灾难性拓扑断裂并抑制关键误接受。<br>
◆ 提出TAO框架，将多假设跟踪的组合爆炸问题转化为批量化SE(2) Procrustes对齐，实现O(KN)严格实时的每帧执行复杂度。<br>
◆ 揭示了5米微观尺度下几何一致性的固有盲区，明确界定10米宏观收敛盆地为幻觉检测的有效工作区间。<br>
◆ 在零泄漏评估协议下，证明了多视图几何一致性可作为高效的失效安全滤波器，有效抑制过自信的误匹配。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21219">Multi-viewpoint Geo-localization with Event Cameras</a> · <a href="https://github.com/AdamDHines/megaevent">代码</a><p>本文提出MegaEvent，一个面向多视角变化的事件相机视觉位置识别系统，旨在解决事件定位器视角鲁棒性不足与相关数据集稀缺问题。<br>
◆ 将五个大规模带地理标签的帧式定位数据集通过Image-to-Event转换为合成事件流，用于预训练事件ViT骨干的微调。<br>
◆ 采用多损失函数训练，使MegaEvent学习对视角变化鲁棒的场所识别特征。<br>
◆ 提出Springfield-Event-VPR数据集，包含3.7km步行路线、三种相机朝向，总计11.1km，用于挑战多视角定位。<br>
◆ 在三个事件定位数据集上取得平均82% Recall@1，领先次优事件方法20个召回点，并优于帧式VPR直接用于事件帧8至26个召回点；在新数据集上领先最强基线9个召回点。<br>
代码已开源。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17168">HuMemSLAM: Efficient Human-Inspired Semantic Place Recognition for Robust Visual SLAM</a><p>本文提出受人类记忆与感知启发的语义位置识别方法HuMem-VPR，并将其集成到ORB-SLAM3形成HuMemSLAM。<br>
◆利用自下而上感知证据与自上而下上下文推理的双向关系，实现高层次场景理解。<br>
◆在真实图像基准上取得最高综合检索准确率，在CARLA基准上保持竞争力，且延迟约为所评估先进VPR方法的二分之一至三分之一。<br>
◆将HuMem-VPR与ORB-SLAM3集成，在多种数据集族和在线实验中显著提升集成Recall@1。<br>
◆在提升检索性能的同时减少提交给几何后端的候选提案，提高SLAM效率与鲁棒性。<br>
总体而言，该方法兼顾高检索精度与低延迟，增强视觉SLAM在感知歧义和感知变化下的鲁棒性。</p></td></tr>
<tr><td>2026.09.05</td><td><a href="https://arxiv.org/pdf/2609.02319">From Multi-Fisheye Sensing to Panoramic Perception: A Parallax-Aware Onboard Platform for Ultra-Low-Altitude UAVs</a> · <a href="https://github.com/DUNDAI1998/parallax-aware-uav-panorama.git">代码</a><p>该论文针对超低空无人机在复杂近场环境下的全景感知需求,提出了一套从多鱼眼采集到视差感知全景重建的端到端机载平台,集成定制碳纤维机身、四个同步鱼眼相机、NVIDIA Jetson Orin NX 计算单元以及 GNSS 接收器,可在板上将四路鱼眼流融合为统一的 1280×640 等距柱状全景(ERP)接口。其核心方法是一种视差感知的全景生成流水线,为每个重叠区按内容自适应地选择投影深度,并结合受控拼接缝与光度融合,在精度与部署两个层面提供差异化配置。在基于 18 组野外序列、超过五万组四视图样本的评测中,精度配置相较固定深度将远场 P90 特征错位降低 41.6%,部署配置在 20 Hz 节奏下以 13.29 W 平均功耗稳定运行于 19.99 fps,八扇区 ERP 采样下白天视觉位置识别 Recall@5 达 90.8%。<br>
主要创新点如下:<br>
◆ 视差感知全景生成流水线,按重叠区域逐块选择投影深度并联合优化拼接缝与光度融合,以缓解近距离视差造成的伪影与错位。<br>
◆ 双配置架构:精度配置引入内容自适应拼接缝搜索与验证门控残差网格;部署配置采用裕度门控的逐缝更新以满足传感器级实时运行。<br>
◆ 一体化机载硬件平台,碳纤维机身同步集成多鱼眼感知、嵌入式计算与飞控/GNSS,实现板上面向超低空场景的全景输出。<br>
◆ 开放的标准化 ERP 视觉接口,便于下游任务(如视觉位置识别)直接复用,无需针对鱼眼布局做定制开发。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2606.01734">FlatVPR: Plug-and-play Geo-linear Residual Adapter for Geometric Rectification of Foundation Model Feature Manifolds</a><p>本文提出FlatVPR，一种即插即用的几何线性残差适配器，用于解决视觉位置识别中地图轻量化与定位精度的矛盾。研究发现DINOv2等基础模型的特征流形存在显著曲率，物理空间的均匀线性运动在特征空间映射为非线性轨迹，限制了稀疏锚点条件下的可靠重建。<br>
◆ 设计基于残差变换的轻量化适配器Res(·)，对基础特征进行几何校正，无需重新训练整个基础模型即可即插即用。<br>
◆ 提出Pullback Flatness Loss（拉回平坦损失），通过最小化中间特征与相邻锚点连线之间的偏差，显式抑制流形的内蕴曲率。<br>
◆ 利用相邻锚点间的线性插值重建伪描述符，使任意中间位置特征可被几何一致地近似表示。<br>
◆ 构建EM框架，将建图过程解耦为连续的M步（流形自适应）与概念性的E步（最优锚点选择准则）。<br>
◆ 在NCLT数据集的100米超稀疏锚点间隔及极端季节变化场景下均实现显著的定位性能提升。</p></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06021">Topometric Autonomous Vehicle Localization by Combining Visual Embeddings and Feed-Forward 3D Models</a><p>本文提出一种结合视觉嵌入与前馈三维几何模型的拓扑度量自动驾驶车辆定位框架，兼顾地图紧凑性、外观鲁棒性与度量精度。<br>
◆提出自动离线建图工具，建模场景不同区域中拓扑位置与外观的交互关系。<br>
◆构建在线粒子滤波，融合里程计与地点信念，为FF3D推理选择受控图像集并估计度量位姿。<br>
◆将概率VPR与FF3D度量估计迭代结合，把神经度量估计有效融入基于外观的概率定位。<br>
◆框架保持模块化，描述子提取器与FF3D模型可互换，并在三个基准上显著优于现有外观方法。<br>
分析表明，序列信念可缓解感知混叠导致的严重定位失败。</p></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.04764">SLAM: Structured and Localized Analytic Manifold Adaptation for Forgetting-Immune and Domain-Robust Lifelong VPR</a><p>针对长期VPR中ACIL虽具O(1)无遗忘适应却易受非线性域偏移影响的问题，论文提出ACIL-Domain以锁定自相关状态并构建规范不变特征流形。<br>
◆ 提出解耦域对齐D-DA，将潜在特征分离为ACIL-D内的不变语义与可变风格向量，并进行方向投影。<br>
◆ 揭示递归ACIL更新与EKF协方差传播的代数同构，建立控制论框架SLAM，实现结构化、局部化流形适应。<br>
◆ 融合动态温度缩放GMM隔离拓扑非线性、无迹扰动传播抑制特征变化，并用极小极大H∞准则约束最坏噪声累积。<br>
在非平稳NCLT数据集上，完整SLAM取得27.7%全类准确率，U+H变体达29.0%，并保证完全遗忘免疫。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13584">Visual Place Recognition Using Rate-Encoded Spiking Neural Networks with Discrete STDP Learning</a><p>论文提出一种基于PyTorch与snnTorch的离散、张量原生STDP-SNN视觉位置识别流水线，并在100-place Nordland数据集上用15个独立训练网络评估。研究重点分析神经元分配、状态重置和滑动窗口聚合三项推理阶段设计决策对R@100P的影响。<br>
◆ 采用闭式、确定性的张量流水线完成神经元分配，其R@100P显著高于标准argmax方法，但部分增益来自与既往连续时间模型的实现差异。<br>
◆ 每次查询后进行状态重置可在不同神经元分配方式下一致提升R@100P。<br>
◆ 对连续k帧进行速度补偿滑动窗口聚合，在恒速遍历且k=5时达到100.00%的R@100P，仅增加0.20 ms延迟。<br>
总体而言，论文揭示了STDP-SNN-VPR推理阶段设计对召回精度的重要影响，但各机制贡献与实现差异仅部分解耦，仍需进一步研究。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2606.24234">From Open Waters to Enclosed Cabins: ProteusVPR for Cross-Scene Visual Place Recognition in Maritime Perception and Cabin Inspection</a><p>论文聚焦海事感知与舱室巡检中开放甲板到封闭舱室的跨场景视觉位置识别难题，提出ProteusVPR。<br>
◆ 构建XHZ船载8K全景数据集，覆盖多层舱室、甲板过渡区，并严格分离查询与数据库以支持严谨评测。<br>
◆ 提出两阶段检索-精化框架，第一阶段用标准VPR模型初始检索，第二阶段进行几何-视觉联合精化。<br>
◆ 设计几何-视觉估计网络，融合检索图像与两帧前序图像，引入几何描述子、局部仿射坐标系和相机方位编码实现精确定位。<br>
◆ 在多个VPR骨干上实验，平均定位误差降低超过60%，验证其在跨场景海事环境中的鲁棒有效性。</p></td></tr>
<tr><td>2026.06.14</td><td><a href="https://arxiv.org/pdf/2606.15898">VL2Spike: Spike-driven Distillation from VLMs for Low-Power Visual Perception in Embodied AI</a><p>论文提出VL2Spike，一种面向具身AI低功耗视觉感知的脉冲驱动知识蒸馏框架，将视觉语言模型的多模态知识迁移到紧凑Spikformer中。该框架在保持脉冲神经网络事件驱动与稀疏计算能效优势的同时，缓解纯脉冲架构学习能力受限和优化困难的问题。<br>
◆ 提出时空视觉脉冲蒸馏（SVS），通过VLM图像特征与脉冲token的共享流形对齐，以及膜电位和脉冲率的热启动时间一致性，使蒸馏过程匹配脉冲动力学。<br>
◆ 设计脉冲原型引导的语言蒸馏（SPL），将Spikformer的类原型和logits与可提示VLM文本嵌入对齐，引入语言语义监督。<br>
实验表明，VL2Spike在三个静态数据集上平均提升6.81%且仅消耗15.7%能量，并在机器人视觉位置识别任务上提升6.63%。这些结果说明该方法为低功耗具身视觉感知提供了实用路径。</p></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.13206">Visual Place Recognition in Forests with Depth-Aware Distillation</a><p>本文针对森林视觉地点识别中重复植被、弱结构和跨遍历外观变化等挑战，提出一种轻量级深度感知蒸馏框架。<br>
◆ 将深度几何线索注入基于DINOv2的地点识别模型，同时保持其预训练描述子空间不变。<br>
◆ 采用深度感知蒸馏作为核心机制，使模型在仅外观方法之上获得更强外观变化鲁棒性。<br>
◆ 在WildCross基准上验证，相较外观对应模型取得稳定性能增益。<br>
◆ 证明深度是自然环境中地点识别的重要互补模态，并为更鲁棒的森林感知提供新方向。</p></td></tr>
<tr><td>2026.05.31</td><td><a href="https://arxiv.org/pdf/2606.00936">One Channel to Rule Them All: Rethinking Input Representation for Visual Place Recognition</a><p>论文挑战了视觉位置识别中颜色输入必要的默认假设，系统研究色度信息在多种训练方式、架构和基准中的作用。<br>
◆ 首次跨训练范式、模型架构和标准基准系统评估色度信息对全局VPR的影响。<br>
◆ 发现灰度通常匹配RGB，并在严重外观变化下优于RGB，颜色仅在持续且具判别性的色度线索存在时有明显增益。<br>
◆ 全灰度MixVPR在所选基准平均Recall@1达82.4%，超过RGB的81.2%。<br>
◆ 轻量灰度变体可减少约60%参数并超越更重RGB模型，还降低存储和带宽需求。<br>
结论是全局VPR场景受光照、天气、季节和地点变化影响，颜色贡献有限，灰度单通道足以可靠识别地点。</p></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.30769">DisPlace: Discriminative Place Projections for Multi-Reference Visual Place Recognition</a><p>本文针对视觉位置识别(VPR)中多参考图像融合的难题,提出了一种名为DisPlace的新框架。核心思想是将多参考描述子的融合建模为广义特征值问题,旨在最大化不同地点之间的可分离性,同时抑制同一地点在不同参考遍历中由于光照、视角变化引起的描述子差异。与现有方法不同,DisPlace不再保留描述子整体方差,而是区分哪些维度组合保留了稳定的位置身份,哪些维度仅反映条件或视角的特定变化。<br>
◆提出将多参考描述子融合形式化为广义特征值问题,直接优化类间可分性与类内一致性,而非传统的方差保留策略。<br>
◆利用跨参考遍历的变化来识别保留位置身份的关键维度组合,有效分离位置判别信息与环境/视角变化信息。<br>
◆在Oxford RobotCar、Nordland、Pittsburgh30k和Google Landmarks v2四个基准上,配合六种先进VPR描述子均取得一致提升,在49/54外观变化场景中优于七种基线方法。<br>
◆融合后输出单一紧凑的地点表示,推理时存储开销低于所有对比的融合方法,具备实际部署优势。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28048">SAFEVPR: Patch-Based Conformal Verification for Safe Cross-Condition Sequence Visual Place Recognition</a> · <a href="https://github.com/Hasar12139/SafeVPR">代码</a><p>SAFEVPR是首个面向跨条件序列视觉位置识别的安全验证框架，利用共形预测做出可靠的接受/拒绝决策，应对条件偏移下校准与部署数据交换性被破坏的难题。<br>
◆ 提出用基于冻结DINOv2 ViT特征的互近邻块匹配分数替代传统骨干网络余弦相似度，增强跨条件匹配的判别鲁棒性。<br>
◆ 采用Mondrian共形Learn-Then-Test策略，按分数箱分别拟合并经Bonferroni校正的阈值，提供更细致的FDR控制。<br>
◆ 揭示了原始判别能力AUROC不足以保证共形有效性：AnyLoc-VLAD和SuperPoint+LightGlue虽AUROC相当却在相同校准下失败更多场景。<br>
在Oxford RobotCar、NCLT、St Lucia三数据集的23个跨条件测试中，SAFEVPR在目标FDR为0.10下全部经验有效，平均接受FDR仅0.014、TPR达0.75，并能在纹理匮乏的重复场景中安全弃权而非冒险接受。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.20551">Faster or Stronger: Towards Flexible Visual Place Recognition via Weighted Aggregation and Token Pruning</a><p>本文针对视觉位置识别(VPR)任务中现有的ViT特征聚合方法对所有patch token聚类一视同仁、忽略不同区域贡献差异的问题,以及ViT骨干网络特征提取计算开销大、影响实际部署效率的问题,提出了两个互补的方法。<br>
◆ WeiAD(加权聚合描述子):在聚类聚合阶段为不同聚类簇分配不同权重,生成更具区分度的全局特征表示,提升VPR识别精度。<br>
◆ WeiToP(VPR导向的token剪枝框架):通过自蒸馏机制,利用聚合阶段得到的token重要性监督一个轻量剪枝模块,作用于早期Transformer层,实现推理时的按需token剪枝,无需额外训练即可灵活调控精度-效率权衡。<br>
整体方法在精度和效率上均优于现有同类方法,特别适合大规模VPR部署和资源受限的边缘设备。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19435">KappaPlace: Learning Hyperspherical Uncertainty for Visual Place Recognition via Prototype-Anchored Supervision</a> · <a href="https://github.com/mayayank95/UncertaintyAwareVPR">代码</a><p>KappaPlace提出了一种用于视觉位置识别（VPR）的不确定性感知表征学习框架，旨在解决现有方法在预测可靠性方面的校准不足问题，从而提升机器人安全决策能力。该方法通过将图像描述子建模为超球面上的von Mises-Fisher（vMF）分布，并引入原型锚定监督策略，利用潜在类别代表作为概率目标，预测浓度参数作为固有不确定性的直接代理。其核心创新点如下：<br>
◆ 采用原型锚定监督机制，以类别潜在代表为锚点驱动概率目标学习，提升表征的判别性与稳定性。<br>
◆ 在超球面上以vMF分布建模描述子，并通过轻量模块预测浓度参数，将不确定性估计与表征学习统一在同一框架内。<br>
◆ 提出新颖的匹配级不确定性公式，突破传统方法仅限查询中心视角的局限，可定量评估具体查询-参考对的可靠性。<br>
◆ 支持联合训练以及冻结骨干网络下的训练后扩展，灵活适配不同部署场景。<br>
在五个基准测试中，KappaPlace将期望校准误差最多降低50%，同时保持或提升了检索召回率，为VPR流水线提供了鲁棒且良好校准的决策信号。</p></td></tr>
</tbody>
</table>

</details>

[2026-12](#m-2026-12) · [2026-11](#m-2026-11) · [2026-10](#m-2026-10) · [2026-09](#m-2026-09) · [2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06) · [2026-05](#m-2026-05)

<h2 id="m-2026-12">2026-12 · 1 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 1 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09360">Precision-Weighted Visual-Language Reranking for Visual Place Recognition: A Controlled Evaluation</a><p>本文系统评估面向视觉地点识别的精度加权视觉语言重排PWF，核心贡献是提出并受控检验一种无需学习融合网络的源校准自适应加权方法。<br>
◆提出PWF，从视觉统计不确定性与语言不确定性推导查询特定视觉语言权重，在视觉候选集内重排检索结果。<br>
◆设计严格受控评估协议，仅在MSLS-val校准后冻结参数，并在MSLS held-out、AmsterTime和Nordland-aligned上跨EigenPlaces与CosPlace骨干验证。<br>
◆引入语言不确定性LU并检验其与语言排序误差的关系，同时分析候选集正样本数的混杂影响。<br>
◆使用target-oracle常量权重包络诊断自适应加权收益，发现多数自适应结果可由数据集特定常量权重匹配或接近。<br>
实验表明PWF仅在部分设置提升检索，不能稳定优于源调常量融合或调优sigmoid门控基线，LU的预测关联也不跨数据集一致，因而未证实不确定性自适应加权具有一致优势。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09360">Precision-Weighted Visual-Language Reranking for Visual Place Recognition: A Controlled Evaluation</a><details><summary>摘要</summary>本文系统评估面向视觉地点识别的精度加权视觉语言重排PWF，核心贡献是提出并受控检验一种无需学习融合网络的源校准自适应加权方法。<br>
◆提出PWF，从视觉统计不确定性与语言不确定性推导查询特定视觉语言权重，在视觉候选集内重排检索结果。<br>
◆设计严格受控评估协议，仅在MSLS-val校准后冻结参数，并在MSLS held-out、AmsterTime和Nordland-aligned上跨EigenPlaces与CosPlace骨干验证。<br>
◆引入语言不确定性LU并检验其与语言排序误差的关系，同时分析候选集正样本数的混杂影响。<br>
◆使用target-oracle常量权重包络诊断自适应加权收益，发现多数自适应结果可由数据集特定常量权重匹配或接近。<br>
实验表明PWF仅在部分设置提升检索，不能稳定优于源调常量融合或调优sigmoid门控基线，LU的预测关联也不跨数据集一致，因而未证实不确定性自适应加权具有一致优势。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-11">2026-11 · 6 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 6 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37888">Localization Is Sufficient for GPS-Denied Aerial Navigation</a><p>论文将无GPS无人机闭环导航形式化为连续POMDP，在未知起点、无预设航线、定位链无惯性里程计且无训练条件下，仅凭序列观测和预获取参考图到达已知目标。<br>
◆提出有限样本信念集中界，揭示定位精度由地形显著性与参考图陈旧性之差决定，控制器只能通过选择裕度采样位置影响收敛速率。<br>
◆给出匹配下界，证明裕度近均匀时绕行收益受地图决定因子限制、陈旧性主导时绕行完全无效，并指出裕度剧变区间可能受益但现有基准未覆盖。<br>
◆实证表明定位是约束瓶颈，提出以现成基础模型描述子加权粒子滤波并直接指向目标的零训练方案，在SwissView和xBD上达到0.91/0.60，优于最强RL基线0.76/0.36和SLAM+A流程的0.51/0.08，且地图老化时优势扩大。<br>
◆发现四种主动定位机制在两基准上无提升且常降低效率，支持理论预测。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.35750">LAPSE: An Egocentric Indoor Benchmark for Continual Visual Place Recognition across Scenes and Illumination</a><p>LAPSE是一个面向室内跨场景与跨光照的自我中心持续视觉位置识别基准，弥补室内VPR评测不足。作者用四足机器人自主采集五个日常场景，其中四个场景分别有亮/暗两次遍历，另有一条仅亮走廊；真值由每次遍历重定位到先验LiDAR地图获得，并用独立AprilTag参考验证轨迹精度。对2016—2026年十三种方法的评测显示，同场景同条件检索结果紧密聚集，而亮到暗跨会话检索精度更低且方法间差异扩大一倍以上；数据集和评测代码将发布。<br>
◆ 提出面向室内跨场景与跨光照的自我中心持续VPR基准LAPSE。<br>
◆ 构建四足机器人自主采集的亮/暗配对遍历与仅亮走廊多场景数据。<br>
◆ 采用LiDAR地图重定位真值并用AprilTag独立验证，支持以场景和光照为序列轴的持续VPR评测。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2608.06847">What Should Visual Place Recognition Be Invariant To? Rethinking Condition Invariance in Visual Place Recognition</a><p>这篇论文针对长期视觉位置识别（VPR）中的关键问题展开研究，指出当前VPR方法在匹配过程中容易受光照、天气、季节等条件信息干扰，可能依据条件相似性而非地点身份进行检索。<br>
◆ 提出Distractor-Augmented Recall（DAR）评估指标，通过向数据库注入干扰图像来分离和量化干扰物的影响，揭示现有方法在标准Recall@1下的排名与DAR@1排名存在显著差异。<br>
◆ 提出对VPR描述子进行条件抑制，采用INLP和LEACE方法去除描述子中编码的照明、天气、季节等条件信息。<br>
◆ 在11种VPR方法和6个数据集上的实验表明，条件抑制普遍提升DAR@1性能而不降低标准R@1，证实抗干扰鲁棒性与标准检索性能是相互独立的维度。<br>
该研究的核心贡献在于揭示了VPR模型&quot;识别地点还是识别条件&quot;这一被忽视的问题，为构建更鲁棒的VPR系统提供了新的评估框架和解决方案。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.21996">Beyond Appearance: Where Forest Visual Place Recognition Actually Fails</a><p>本文在WildCross基准上以MegaLoc为外观基线，系统评估时序、语言、结构与几何上下文能否超越纯外观森林视觉位置识别，并分析各表示的失效边界。<br>
◆ 构建统一评估框架，联合考察score/descriptor序列匹配、视觉语言描述与重排、场景图及LiDAR深度茎干图等多类上下文表示。<br>
◆ 发现同向重访中score-space序列匹配在高精度区显著优于单帧基线，100%精度下召回率由50.9%升至71.6%，而descriptor-space反而降至36.5%。<br>
◆ 揭示其余上下文缺乏稳定增益：描述地点判别力有限、重排受初始候选表约束、茎干图即使有LiDAR深度仍较弱。<br>
结论表明森林VPR的瓶颈不仅在外观相似，更在于上下文表示的判别力与候选覆盖不足。</p></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2607.12818">Breaking Déjà Vu: Independent Auditing of Visual Place Recognition through Vision-Language Reasoning</a><p>本文针对真实部署中VPR匹配阈值依赖标注验证数据、环境变化下不可靠的问题，提出独立的后检索验证框架Visual Place Recognition Auditing。<br>
◆ 将视觉语言模型引入VPR验证，通过联合推理查询图像与候选图像实现实例级匹配审核，而非依赖传统置信度或固定阈值。<br>
◆ 该方法无需架构特定置信度、数据集相关阈值或部署环境先验知识，可作为独立模块对现有VPR方法进行事后验证。<br>
◆ 在六个基准数据集上结合五种先进VPR方法和四种视觉语言模型进行系统评估。<br>
结果显示，该方法相较先进方法平均提升recall@1 13.6%，将误接受率降至12%，同时保持精度高于95%、覆盖率高于75%。<br>
这提升了环境变化和安全关键场景下VPR部署的可靠性。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05084">Sparse Anchors for Visual Multi-Session Registration in Changing Environments</a><p>论文面向变化环境下的视觉多会话注册，将新查询会话轨迹对齐到已有参考地图，解决显著视觉与结构变化导致跨会话对应仅部分可用的问题。<br>
◆提出以稀疏但可靠的绝对位姿锚点结合会话内相对位姿约束，通过鲁棒位姿图优化完成整条查询轨迹的注册。<br>
◆利用视觉地点识别、局部特征匹配和几何验证生成绝对对齐假设，并用序列一致性剔除不一致假设以保留锚点。<br>
◆采用高斯特征场上的特征度量对齐对锚点进行细化，提高绝对约束精度。<br>
◆在HILTI26的15个跨会话实验上验证，1米召回率达94.4%、5米召回率达100.0%，优于独立图像定位和直接SfM几何注册。<br>
总体贡献是证明即使仅部分查询会话存在可靠跨会话对应，稀疏可靠锚点也能实现准确且完整的轨迹注册。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37888">Localization Is Sufficient for GPS-Denied Aerial Navigation</a><details><summary>摘要</summary>论文将无GPS无人机闭环导航形式化为连续POMDP，在未知起点、无预设航线、定位链无惯性里程计且无训练条件下，仅凭序列观测和预获取参考图到达已知目标。<br>
◆提出有限样本信念集中界，揭示定位精度由地形显著性与参考图陈旧性之差决定，控制器只能通过选择裕度采样位置影响收敛速率。<br>
◆给出匹配下界，证明裕度近均匀时绕行收益受地图决定因子限制、陈旧性主导时绕行完全无效，并指出裕度剧变区间可能受益但现有基准未覆盖。<br>
◆实证表明定位是约束瓶颈，提出以现成基础模型描述子加权粒子滤波并直接指向目标的零训练方案，在SwissView和xBD上达到0.91/0.60，优于最强RL基线0.76/0.36和SLAM+A流程的0.51/0.08，且地图老化时优势扩大。<br>
◆发现四种主动定位机制在两基准上无提升且常降低效率，支持理论预测。</details></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.35750">LAPSE: An Egocentric Indoor Benchmark for Continual Visual Place Recognition across Scenes and Illumination</a><details><summary>摘要</summary>LAPSE是一个面向室内跨场景与跨光照的自我中心持续视觉位置识别基准，弥补室内VPR评测不足。作者用四足机器人自主采集五个日常场景，其中四个场景分别有亮/暗两次遍历，另有一条仅亮走廊；真值由每次遍历重定位到先验LiDAR地图获得，并用独立AprilTag参考验证轨迹精度。对2016—2026年十三种方法的评测显示，同场景同条件检索结果紧密聚集，而亮到暗跨会话检索精度更低且方法间差异扩大一倍以上；数据集和评测代码将发布。<br>
◆ 提出面向室内跨场景与跨光照的自我中心持续VPR基准LAPSE。<br>
◆ 构建四足机器人自主采集的亮/暗配对遍历与仅亮走廊多场景数据。<br>
◆ 采用LiDAR地图重定位真值并用AprilTag独立验证，支持以场景和光照为序列轴的持续VPR评测。</details></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2608.06847">What Should Visual Place Recognition Be Invariant To? Rethinking Condition Invariance in Visual Place Recognition</a><details><summary>摘要</summary>这篇论文针对长期视觉位置识别（VPR）中的关键问题展开研究，指出当前VPR方法在匹配过程中容易受光照、天气、季节等条件信息干扰，可能依据条件相似性而非地点身份进行检索。<br>
◆ 提出Distractor-Augmented Recall（DAR）评估指标，通过向数据库注入干扰图像来分离和量化干扰物的影响，揭示现有方法在标准Recall@1下的排名与DAR@1排名存在显著差异。<br>
◆ 提出对VPR描述子进行条件抑制，采用INLP和LEACE方法去除描述子中编码的照明、天气、季节等条件信息。<br>
◆ 在11种VPR方法和6个数据集上的实验表明，条件抑制普遍提升DAR@1性能而不降低标准R@1，证实抗干扰鲁棒性与标准检索性能是相互独立的维度。<br>
该研究的核心贡献在于揭示了VPR模型&quot;识别地点还是识别条件&quot;这一被忽视的问题，为构建更鲁棒的VPR系统提供了新的评估框架和解决方案。</details></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.21996">Beyond Appearance: Where Forest Visual Place Recognition Actually Fails</a><details><summary>摘要</summary>本文在WildCross基准上以MegaLoc为外观基线，系统评估时序、语言、结构与几何上下文能否超越纯外观森林视觉位置识别，并分析各表示的失效边界。<br>
◆ 构建统一评估框架，联合考察score/descriptor序列匹配、视觉语言描述与重排、场景图及LiDAR深度茎干图等多类上下文表示。<br>
◆ 发现同向重访中score-space序列匹配在高精度区显著优于单帧基线，100%精度下召回率由50.9%升至71.6%，而descriptor-space反而降至36.5%。<br>
◆ 揭示其余上下文缺乏稳定增益：描述地点判别力有限、重排受初始候选表约束、茎干图即使有LiDAR深度仍较弱。<br>
结论表明森林VPR的瓶颈不仅在外观相似，更在于上下文表示的判别力与候选覆盖不足。</details></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2607.12818">Breaking Déjà Vu: Independent Auditing of Visual Place Recognition through Vision-Language Reasoning</a><details><summary>摘要</summary>本文针对真实部署中VPR匹配阈值依赖标注验证数据、环境变化下不可靠的问题，提出独立的后检索验证框架Visual Place Recognition Auditing。<br>
◆ 将视觉语言模型引入VPR验证，通过联合推理查询图像与候选图像实现实例级匹配审核，而非依赖传统置信度或固定阈值。<br>
◆ 该方法无需架构特定置信度、数据集相关阈值或部署环境先验知识，可作为独立模块对现有VPR方法进行事后验证。<br>
◆ 在六个基准数据集上结合五种先进VPR方法和四种视觉语言模型进行系统评估。<br>
结果显示，该方法相较先进方法平均提升recall@1 13.6%，将误接受率降至12%，同时保持精度高于95%、覆盖率高于75%。<br>
这提升了环境变化和安全关键场景下VPR部署的可靠性。</details></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05084">Sparse Anchors for Visual Multi-Session Registration in Changing Environments</a><details><summary>摘要</summary>论文面向变化环境下的视觉多会话注册，将新查询会话轨迹对齐到已有参考地图，解决显著视觉与结构变化导致跨会话对应仅部分可用的问题。<br>
◆提出以稀疏但可靠的绝对位姿锚点结合会话内相对位姿约束，通过鲁棒位姿图优化完成整条查询轨迹的注册。<br>
◆利用视觉地点识别、局部特征匹配和几何验证生成绝对对齐假设，并用序列一致性剔除不一致假设以保留锚点。<br>
◆采用高斯特征场上的特征度量对齐对锚点进行细化，提高绝对约束精度。<br>
◆在HILTI26的15个跨会话实验上验证，1米召回率达94.4%、5米召回率达100.0%，优于独立图像定位和直接SfM几何注册。<br>
总体贡献是证明即使仅部分查询会话存在可靠跨会话对应，稀疏可靠锚点也能实现准确且完整的轨迹注册。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-10">2026-10 · 3 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 3 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35642">VPR-Space: A Benchmark for Visual Place Recognition in Space Analog Domains</a> · <a href="https://github.com/rfechner/VPR-Space}$">代码</a><p>论文提出VPR-Space，一个面向地外表面及太空模拟域的视觉地点识别新基准，用于评估VPR在特征贫乏环境中的能力。<br>
◆收集了16个基于太空模拟域现有数据的VPR数据库-查询数据集，覆盖环境、视角变化和光照条件等多类挑战。<br>
◆提出一种面向下游SLAM价值的VPR真值生成方法，利用先进相对位姿估计器集成性能构建GT矩阵，替代固定位姿阈值判定。<br>
◆系统评估了9种先进VPR方法，结果显示现有方法仍有较大提升空间，并为未来研究指明方向。<br>
该工作还公开了数据集预发布版本，为月球或火星等极端环境下的VPR与SLAM研究提供评测基础。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16022">Removing the Compute Bottleneck for Event-based Visual Place Recognition with Spiking Neural Networks</a><p>本文针对事件视觉地点识别下游仍采用稠密类帧计算、丢失低延迟优势的问题，提出在普通CPU上数十微秒内完成查询的稀疏脉冲神经网络方案。<br>
◆ 采用加性STDP训练两层SNN，使权重矩阵形成强双峰分布，便于激进幅度剪枝。<br>
◆ 推理时仅读取查询活跃像素对应的剪枝权重，避免稠密计算和无效访存。<br>
◆ 由于存活权重幅度接近均匀，神经元打分简化为匹配突触的整数计数，而非加权求和，从而降低单查询延迟。<br>
◆ 该稀疏计算规模小到可常驻CPU片上高速缓存，支持低延迟执行。<br>
在三个事件VPR基准上，该方法召回超过LENS，延迟降低5.5至6.2倍至数十微秒，并匹配稠密版本和SAD基线召回，同时读取权重少10倍，表明事件输入与学习权重的稀疏性已可用于传统处理器低延迟推理。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09631">Fast and Robust Teach-and-Repeat Navigation Using MixVPR Visual Place Recognition*</a><p>本文针对现有深度学习 teach-and-repeat 导航计算量大、实际部署受限的问题，提出了基于 MixVPR 视觉地点识别的新型导航系统。该系统面向长期移动机器人导航，可在非结构化和动态环境中完成定位与重复路径跟踪。<br>
◆ 将现代视觉地点识别方法 MixVPR 引入 teach-and-repeat 框架，实现快速且鲁棒的视觉定位。<br>
◆ 在保持与先进系统相当的导航精度和鲁棒性同时，显著降低计算与硬件需求。<br>
◆ 通过真实室内外环境测试验证了系统的通用性，使其适合多种机器人平台和实际应用。<br>
实验表明，该系统兼具高精度、强鲁棒性和低部署门槛，为实用化 teach-and-repeat 导航提供了高效方案。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35642">VPR-Space: A Benchmark for Visual Place Recognition in Space Analog Domains</a> · <a href="https://github.com/rfechner/VPR-Space}$">代码</a><details><summary>摘要</summary>论文提出VPR-Space，一个面向地外表面及太空模拟域的视觉地点识别新基准，用于评估VPR在特征贫乏环境中的能力。<br>
◆收集了16个基于太空模拟域现有数据的VPR数据库-查询数据集，覆盖环境、视角变化和光照条件等多类挑战。<br>
◆提出一种面向下游SLAM价值的VPR真值生成方法，利用先进相对位姿估计器集成性能构建GT矩阵，替代固定位姿阈值判定。<br>
◆系统评估了9种先进VPR方法，结果显示现有方法仍有较大提升空间，并为未来研究指明方向。<br>
该工作还公开了数据集预发布版本，为月球或火星等极端环境下的VPR与SLAM研究提供评测基础。</details></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16022">Removing the Compute Bottleneck for Event-based Visual Place Recognition with Spiking Neural Networks</a><details><summary>摘要</summary>本文针对事件视觉地点识别下游仍采用稠密类帧计算、丢失低延迟优势的问题，提出在普通CPU上数十微秒内完成查询的稀疏脉冲神经网络方案。<br>
◆ 采用加性STDP训练两层SNN，使权重矩阵形成强双峰分布，便于激进幅度剪枝。<br>
◆ 推理时仅读取查询活跃像素对应的剪枝权重，避免稠密计算和无效访存。<br>
◆ 由于存活权重幅度接近均匀，神经元打分简化为匹配突触的整数计数，而非加权求和，从而降低单查询延迟。<br>
◆ 该稀疏计算规模小到可常驻CPU片上高速缓存，支持低延迟执行。<br>
在三个事件VPR基准上，该方法召回超过LENS，延迟降低5.5至6.2倍至数十微秒，并匹配稠密版本和SAD基线召回，同时读取权重少10倍，表明事件输入与学习权重的稀疏性已可用于传统处理器低延迟推理。</details></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09631">Fast and Robust Teach-and-Repeat Navigation Using MixVPR Visual Place Recognition*</a><details><summary>摘要</summary>本文针对现有深度学习 teach-and-repeat 导航计算量大、实际部署受限的问题，提出了基于 MixVPR 视觉地点识别的新型导航系统。该系统面向长期移动机器人导航，可在非结构化和动态环境中完成定位与重复路径跟踪。<br>
◆ 将现代视觉地点识别方法 MixVPR 引入 teach-and-repeat 框架，实现快速且鲁棒的视觉定位。<br>
◆ 在保持与先进系统相当的导航精度和鲁棒性同时，显著降低计算与硬件需求。<br>
◆ 通过真实室内外环境测试验证了系统的通用性，使其适合多种机器人平台和实际应用。<br>
实验表明，该系统兼具高精度、强鲁棒性和低部署门槛，为实用化 teach-and-repeat 导航提供了高效方案。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-09">2026-09 · 7 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 7 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34702">MarsLab: A Martian Rover Simulator for Planetary Rover Autonomous Navigation</a> · <a href="https://kimhoyun-robotair.github.io/MarsLab/">代码</a><p>MarsLab是面向火星车自主导航的开源ROS2原生模拟器，用于在部署前研究非结构化地形、光照变化、大气尘埃和通信受限等条件。<br>
◆ 它将HiRISE衍生地形与程序化地形结合，并支持岩石、陨石坑、太阳光照和大气尘埃等参数化定制。<br>
◆ 它在NVIDIA Isaac Sim中运行毅力号级火星车，并通过标准ROS2话题发布RGB、深度、RGB-D点云、LiDAR、IMU、轮式里程计和GT位姿。<br>
◆ 它提供统一SLAM基准，覆盖不同传感模态、尘埃水平、场景几何和路线长度。<br>
◆ 它提供VPR基准，在重复火星基地遍历中考察光照与尘埃变化下的地点识别。<br>
最后，它用共享GT轨迹在同一模拟器中比较轨迹级估计与图像级地点识别，并开源项目页面。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.27370">Geometry-Conditioned Visual Place Recognition in Natural Environments</a><p>本文提出面向自然环境的视觉地点识别方法，利用几何结构比视觉外观更持久的特性，应对重复植被、稀疏地标和显著视角变化。<br>
◆ 提出Depth-Aware Distillation，用几何基础模型推断几何并条件化视觉基础模型的token表示，且无需深度传感器。<br>
◆ 不把几何作为额外输入模态，而是将图像对齐深度投影到VFM token空间，通过通道式几何条件调制视觉表示。<br>
◆ 设计两阶段教师引导学习，先将几何条件表示锚定到预训练外观空间，再精炼以增强地点判别能力。<br>
在WildCross基准上，DAD将平均跨序列Recall@1从61.41%提升至66.37%，Recall@5从65.86%提升至72.49%，逆序和长期外观变化下增益最大。<br>
结果表明，GFM派生几何能在外观不可靠时为VPR提供持久的结构先验。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26766">TM-APR: Thermal Temporal-Memory Localization via Analytic Online Adaptation</a><p>本文提出TM-APR，面向热视觉位置识别实现鲁棒域不变地点识别与在线自适应定位。<br>
◆ 首次将解析类增量学习ACIL与域不变VPR结合，发现无梯度矩阵更新可构成优于传统微调的强基线。<br>
◆ 建立ACIL与现代控制理论的代数等价关系，突破其线性假设对极端非线性热波动的脆弱性。<br>
◆ 将无迹传播U-ACIL、高斯混合划分GMM-ACIL与极小极大H∞优化H∞-ACIL直接嵌入ACIL更新循环。<br>
◆ 保证O(1)闭式矩阵更新并绕过反向传播，使在线学习延迟严格低于传感器采集间隔。<br>
该框架消除实时SLAM轨迹跳变，为热VPR在线部署提供高效、鲁棒的新范式。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2607.04745">Route-MHT: Multimodal Transformer Guardrails for Thermal Visual Place Recognition</a><p>本文针对热红外视觉位置识别（TIR-VPR）在分布外条件下产生的过度自信强制匹配失败问题，提出了一种名为轨迹锚定优化（TAO）的新型后端处理方法。TAO将传统多假设跟踪（MHT）中指数级复杂度的并行轨迹评估问题，转化为批量化SE(2) Procrustes对齐问题，通过张量级向量化与单次调用的批量SVD计算，绕开动态树扩展过程，实现了严格的每帧O(KN)实时性能。在零泄漏评估协议下，论文揭示了一个关键发现：在5米以下的微观尺度，由于局部视觉歧义性，被动几何后端无法数学分离度量定位误差与连贯性幻觉；而在宏观尺度上，K=100条分散假设会打破滑动窗口内的刚性时序共视约束，使联合优化残差急剧上升。TAO由此构建了一个10米的宏观收敛盆地，能够可靠地隔离灾难性拓扑断裂并抑制关键误接受。<br>
◆ 提出TAO框架，将多假设跟踪的组合爆炸问题转化为批量化SE(2) Procrustes对齐，实现O(KN)严格实时的每帧执行复杂度。<br>
◆ 揭示了5米微观尺度下几何一致性的固有盲区，明确界定10米宏观收敛盆地为幻觉检测的有效工作区间。<br>
◆ 在零泄漏评估协议下，证明了多视图几何一致性可作为高效的失效安全滤波器，有效抑制过自信的误匹配。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21219">Multi-viewpoint Geo-localization with Event Cameras</a> · <a href="https://github.com/AdamDHines/megaevent">代码</a><p>本文提出MegaEvent，一个面向多视角变化的事件相机视觉位置识别系统，旨在解决事件定位器视角鲁棒性不足与相关数据集稀缺问题。<br>
◆ 将五个大规模带地理标签的帧式定位数据集通过Image-to-Event转换为合成事件流，用于预训练事件ViT骨干的微调。<br>
◆ 采用多损失函数训练，使MegaEvent学习对视角变化鲁棒的场所识别特征。<br>
◆ 提出Springfield-Event-VPR数据集，包含3.7km步行路线、三种相机朝向，总计11.1km，用于挑战多视角定位。<br>
◆ 在三个事件定位数据集上取得平均82% Recall@1，领先次优事件方法20个召回点，并优于帧式VPR直接用于事件帧8至26个召回点；在新数据集上领先最强基线9个召回点。<br>
代码已开源。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17168">HuMemSLAM: Efficient Human-Inspired Semantic Place Recognition for Robust Visual SLAM</a><p>本文提出受人类记忆与感知启发的语义位置识别方法HuMem-VPR，并将其集成到ORB-SLAM3形成HuMemSLAM。<br>
◆利用自下而上感知证据与自上而下上下文推理的双向关系，实现高层次场景理解。<br>
◆在真实图像基准上取得最高综合检索准确率，在CARLA基准上保持竞争力，且延迟约为所评估先进VPR方法的二分之一至三分之一。<br>
◆将HuMem-VPR与ORB-SLAM3集成，在多种数据集族和在线实验中显著提升集成Recall@1。<br>
◆在提升检索性能的同时减少提交给几何后端的候选提案，提高SLAM效率与鲁棒性。<br>
总体而言，该方法兼顾高检索精度与低延迟，增强视觉SLAM在感知歧义和感知变化下的鲁棒性。</p></td></tr>
<tr><td>2026.09.05</td><td><a href="https://arxiv.org/pdf/2609.02319">From Multi-Fisheye Sensing to Panoramic Perception: A Parallax-Aware Onboard Platform for Ultra-Low-Altitude UAVs</a> · <a href="https://github.com/DUNDAI1998/parallax-aware-uav-panorama.git">代码</a><p>该论文针对超低空无人机在复杂近场环境下的全景感知需求,提出了一套从多鱼眼采集到视差感知全景重建的端到端机载平台,集成定制碳纤维机身、四个同步鱼眼相机、NVIDIA Jetson Orin NX 计算单元以及 GNSS 接收器,可在板上将四路鱼眼流融合为统一的 1280×640 等距柱状全景(ERP)接口。其核心方法是一种视差感知的全景生成流水线,为每个重叠区按内容自适应地选择投影深度,并结合受控拼接缝与光度融合,在精度与部署两个层面提供差异化配置。在基于 18 组野外序列、超过五万组四视图样本的评测中,精度配置相较固定深度将远场 P90 特征错位降低 41.6%,部署配置在 20 Hz 节奏下以 13.29 W 平均功耗稳定运行于 19.99 fps,八扇区 ERP 采样下白天视觉位置识别 Recall@5 达 90.8%。<br>
主要创新点如下:<br>
◆ 视差感知全景生成流水线,按重叠区域逐块选择投影深度并联合优化拼接缝与光度融合,以缓解近距离视差造成的伪影与错位。<br>
◆ 双配置架构:精度配置引入内容自适应拼接缝搜索与验证门控残差网格;部署配置采用裕度门控的逐缝更新以满足传感器级实时运行。<br>
◆ 一体化机载硬件平台,碳纤维机身同步集成多鱼眼感知、嵌入式计算与飞控/GNSS,实现板上面向超低空场景的全景输出。<br>
◆ 开放的标准化 ERP 视觉接口,便于下游任务(如视觉位置识别)直接复用,无需针对鱼眼布局做定制开发。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34702">MarsLab: A Martian Rover Simulator for Planetary Rover Autonomous Navigation</a> · <a href="https://kimhoyun-robotair.github.io/MarsLab/">代码</a><details><summary>摘要</summary>MarsLab是面向火星车自主导航的开源ROS2原生模拟器，用于在部署前研究非结构化地形、光照变化、大气尘埃和通信受限等条件。<br>
◆ 它将HiRISE衍生地形与程序化地形结合，并支持岩石、陨石坑、太阳光照和大气尘埃等参数化定制。<br>
◆ 它在NVIDIA Isaac Sim中运行毅力号级火星车，并通过标准ROS2话题发布RGB、深度、RGB-D点云、LiDAR、IMU、轮式里程计和GT位姿。<br>
◆ 它提供统一SLAM基准，覆盖不同传感模态、尘埃水平、场景几何和路线长度。<br>
◆ 它提供VPR基准，在重复火星基地遍历中考察光照与尘埃变化下的地点识别。<br>
最后，它用共享GT轨迹在同一模拟器中比较轨迹级估计与图像级地点识别，并开源项目页面。</details></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.27370">Geometry-Conditioned Visual Place Recognition in Natural Environments</a><details><summary>摘要</summary>本文提出面向自然环境的视觉地点识别方法，利用几何结构比视觉外观更持久的特性，应对重复植被、稀疏地标和显著视角变化。<br>
◆ 提出Depth-Aware Distillation，用几何基础模型推断几何并条件化视觉基础模型的token表示，且无需深度传感器。<br>
◆ 不把几何作为额外输入模态，而是将图像对齐深度投影到VFM token空间，通过通道式几何条件调制视觉表示。<br>
◆ 设计两阶段教师引导学习，先将几何条件表示锚定到预训练外观空间，再精炼以增强地点判别能力。<br>
在WildCross基准上，DAD将平均跨序列Recall@1从61.41%提升至66.37%，Recall@5从65.86%提升至72.49%，逆序和长期外观变化下增益最大。<br>
结果表明，GFM派生几何能在外观不可靠时为VPR提供持久的结构先验。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26766">TM-APR: Thermal Temporal-Memory Localization via Analytic Online Adaptation</a><details><summary>摘要</summary>本文提出TM-APR，面向热视觉位置识别实现鲁棒域不变地点识别与在线自适应定位。<br>
◆ 首次将解析类增量学习ACIL与域不变VPR结合，发现无梯度矩阵更新可构成优于传统微调的强基线。<br>
◆ 建立ACIL与现代控制理论的代数等价关系，突破其线性假设对极端非线性热波动的脆弱性。<br>
◆ 将无迹传播U-ACIL、高斯混合划分GMM-ACIL与极小极大H∞优化H∞-ACIL直接嵌入ACIL更新循环。<br>
◆ 保证O(1)闭式矩阵更新并绕过反向传播，使在线学习延迟严格低于传感器采集间隔。<br>
该框架消除实时SLAM轨迹跳变，为热VPR在线部署提供高效、鲁棒的新范式。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2607.04745">Route-MHT: Multimodal Transformer Guardrails for Thermal Visual Place Recognition</a><details><summary>摘要</summary>本文针对热红外视觉位置识别（TIR-VPR）在分布外条件下产生的过度自信强制匹配失败问题，提出了一种名为轨迹锚定优化（TAO）的新型后端处理方法。TAO将传统多假设跟踪（MHT）中指数级复杂度的并行轨迹评估问题，转化为批量化SE(2) Procrustes对齐问题，通过张量级向量化与单次调用的批量SVD计算，绕开动态树扩展过程，实现了严格的每帧O(KN)实时性能。在零泄漏评估协议下，论文揭示了一个关键发现：在5米以下的微观尺度，由于局部视觉歧义性，被动几何后端无法数学分离度量定位误差与连贯性幻觉；而在宏观尺度上，K=100条分散假设会打破滑动窗口内的刚性时序共视约束，使联合优化残差急剧上升。TAO由此构建了一个10米的宏观收敛盆地，能够可靠地隔离灾难性拓扑断裂并抑制关键误接受。<br>
◆ 提出TAO框架，将多假设跟踪的组合爆炸问题转化为批量化SE(2) Procrustes对齐，实现O(KN)严格实时的每帧执行复杂度。<br>
◆ 揭示了5米微观尺度下几何一致性的固有盲区，明确界定10米宏观收敛盆地为幻觉检测的有效工作区间。<br>
◆ 在零泄漏评估协议下，证明了多视图几何一致性可作为高效的失效安全滤波器，有效抑制过自信的误匹配。</details></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21219">Multi-viewpoint Geo-localization with Event Cameras</a> · <a href="https://github.com/AdamDHines/megaevent">代码</a><details><summary>摘要</summary>本文提出MegaEvent，一个面向多视角变化的事件相机视觉位置识别系统，旨在解决事件定位器视角鲁棒性不足与相关数据集稀缺问题。<br>
◆ 将五个大规模带地理标签的帧式定位数据集通过Image-to-Event转换为合成事件流，用于预训练事件ViT骨干的微调。<br>
◆ 采用多损失函数训练，使MegaEvent学习对视角变化鲁棒的场所识别特征。<br>
◆ 提出Springfield-Event-VPR数据集，包含3.7km步行路线、三种相机朝向，总计11.1km，用于挑战多视角定位。<br>
◆ 在三个事件定位数据集上取得平均82% Recall@1，领先次优事件方法20个召回点，并优于帧式VPR直接用于事件帧8至26个召回点；在新数据集上领先最强基线9个召回点。<br>
代码已开源。</details></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17168">HuMemSLAM: Efficient Human-Inspired Semantic Place Recognition for Robust Visual SLAM</a><details><summary>摘要</summary>本文提出受人类记忆与感知启发的语义位置识别方法HuMem-VPR，并将其集成到ORB-SLAM3形成HuMemSLAM。<br>
◆利用自下而上感知证据与自上而下上下文推理的双向关系，实现高层次场景理解。<br>
◆在真实图像基准上取得最高综合检索准确率，在CARLA基准上保持竞争力，且延迟约为所评估先进VPR方法的二分之一至三分之一。<br>
◆将HuMem-VPR与ORB-SLAM3集成，在多种数据集族和在线实验中显著提升集成Recall@1。<br>
◆在提升检索性能的同时减少提交给几何后端的候选提案，提高SLAM效率与鲁棒性。<br>
总体而言，该方法兼顾高检索精度与低延迟，增强视觉SLAM在感知歧义和感知变化下的鲁棒性。</details></td></tr>
<tr><td>2026.09.05</td><td><a href="https://arxiv.org/pdf/2609.02319">From Multi-Fisheye Sensing to Panoramic Perception: A Parallax-Aware Onboard Platform for Ultra-Low-Altitude UAVs</a> · <a href="https://github.com/DUNDAI1998/parallax-aware-uav-panorama.git">代码</a><details><summary>摘要</summary>该论文针对超低空无人机在复杂近场环境下的全景感知需求,提出了一套从多鱼眼采集到视差感知全景重建的端到端机载平台,集成定制碳纤维机身、四个同步鱼眼相机、NVIDIA Jetson Orin NX 计算单元以及 GNSS 接收器,可在板上将四路鱼眼流融合为统一的 1280×640 等距柱状全景(ERP)接口。其核心方法是一种视差感知的全景生成流水线,为每个重叠区按内容自适应地选择投影深度,并结合受控拼接缝与光度融合,在精度与部署两个层面提供差异化配置。在基于 18 组野外序列、超过五万组四视图样本的评测中,精度配置相较固定深度将远场 P90 特征错位降低 41.6%,部署配置在 20 Hz 节奏下以 13.29 W 平均功耗稳定运行于 19.99 fps,八扇区 ERP 采样下白天视觉位置识别 Recall@5 达 90.8%。<br>
主要创新点如下:<br>
◆ 视差感知全景生成流水线,按重叠区域逐块选择投影深度并联合优化拼接缝与光度融合,以缓解近距离视差造成的伪影与错位。<br>
◆ 双配置架构:精度配置引入内容自适应拼接缝搜索与验证门控残差网格;部署配置采用裕度门控的逐缝更新以满足传感器级实时运行。<br>
◆ 一体化机载硬件平台,碳纤维机身同步集成多鱼眼感知、嵌入式计算与飞控/GNSS,实现板上面向超低空场景的全景输出。<br>
◆ 开放的标准化 ERP 视觉接口,便于下游任务(如视觉位置识别)直接复用,无需针对鱼眼布局做定制开发。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-08">2026-08 · 2 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 2 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2606.01734">FlatVPR: Plug-and-play Geo-linear Residual Adapter for Geometric Rectification of Foundation Model Feature Manifolds</a><p>本文提出FlatVPR，一种即插即用的几何线性残差适配器，用于解决视觉位置识别中地图轻量化与定位精度的矛盾。研究发现DINOv2等基础模型的特征流形存在显著曲率，物理空间的均匀线性运动在特征空间映射为非线性轨迹，限制了稀疏锚点条件下的可靠重建。<br>
◆ 设计基于残差变换的轻量化适配器Res(·)，对基础特征进行几何校正，无需重新训练整个基础模型即可即插即用。<br>
◆ 提出Pullback Flatness Loss（拉回平坦损失），通过最小化中间特征与相邻锚点连线之间的偏差，显式抑制流形的内蕴曲率。<br>
◆ 利用相邻锚点间的线性插值重建伪描述符，使任意中间位置特征可被几何一致地近似表示。<br>
◆ 构建EM框架，将建图过程解耦为连续的M步（流形自适应）与概念性的E步（最优锚点选择准则）。<br>
◆ 在NCLT数据集的100米超稀疏锚点间隔及极端季节变化场景下均实现显著的定位性能提升。</p></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06021">Topometric Autonomous Vehicle Localization by Combining Visual Embeddings and Feed-Forward 3D Models</a><p>本文提出一种结合视觉嵌入与前馈三维几何模型的拓扑度量自动驾驶车辆定位框架，兼顾地图紧凑性、外观鲁棒性与度量精度。<br>
◆提出自动离线建图工具，建模场景不同区域中拓扑位置与外观的交互关系。<br>
◆构建在线粒子滤波，融合里程计与地点信念，为FF3D推理选择受控图像集并估计度量位姿。<br>
◆将概率VPR与FF3D度量估计迭代结合，把神经度量估计有效融入基于外观的概率定位。<br>
◆框架保持模块化，描述子提取器与FF3D模型可互换，并在三个基准上显著优于现有外观方法。<br>
分析表明，序列信念可缓解感知混叠导致的严重定位失败。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2606.01734">FlatVPR: Plug-and-play Geo-linear Residual Adapter for Geometric Rectification of Foundation Model Feature Manifolds</a><details><summary>摘要</summary>本文提出FlatVPR，一种即插即用的几何线性残差适配器，用于解决视觉位置识别中地图轻量化与定位精度的矛盾。研究发现DINOv2等基础模型的特征流形存在显著曲率，物理空间的均匀线性运动在特征空间映射为非线性轨迹，限制了稀疏锚点条件下的可靠重建。<br>
◆ 设计基于残差变换的轻量化适配器Res(·)，对基础特征进行几何校正，无需重新训练整个基础模型即可即插即用。<br>
◆ 提出Pullback Flatness Loss（拉回平坦损失），通过最小化中间特征与相邻锚点连线之间的偏差，显式抑制流形的内蕴曲率。<br>
◆ 利用相邻锚点间的线性插值重建伪描述符，使任意中间位置特征可被几何一致地近似表示。<br>
◆ 构建EM框架，将建图过程解耦为连续的M步（流形自适应）与概念性的E步（最优锚点选择准则）。<br>
◆ 在NCLT数据集的100米超稀疏锚点间隔及极端季节变化场景下均实现显著的定位性能提升。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06021">Topometric Autonomous Vehicle Localization by Combining Visual Embeddings and Feed-Forward 3D Models</a><details><summary>摘要</summary>本文提出一种结合视觉嵌入与前馈三维几何模型的拓扑度量自动驾驶车辆定位框架，兼顾地图紧凑性、外观鲁棒性与度量精度。<br>
◆提出自动离线建图工具，建模场景不同区域中拓扑位置与外观的交互关系。<br>
◆构建在线粒子滤波，融合里程计与地点信念，为FF3D推理选择受控图像集并估计度量位姿。<br>
◆将概率VPR与FF3D度量估计迭代结合，把神经度量估计有效融入基于外观的概率定位。<br>
◆框架保持模块化，描述子提取器与FF3D模型可互换，并在三个基准上显著优于现有外观方法。<br>
分析表明，序列信念可缓解感知混叠导致的严重定位失败。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-07">2026-07 · 3 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 3 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.04764">SLAM: Structured and Localized Analytic Manifold Adaptation for Forgetting-Immune and Domain-Robust Lifelong VPR</a><p>针对长期VPR中ACIL虽具O(1)无遗忘适应却易受非线性域偏移影响的问题，论文提出ACIL-Domain以锁定自相关状态并构建规范不变特征流形。<br>
◆ 提出解耦域对齐D-DA，将潜在特征分离为ACIL-D内的不变语义与可变风格向量，并进行方向投影。<br>
◆ 揭示递归ACIL更新与EKF协方差传播的代数同构，建立控制论框架SLAM，实现结构化、局部化流形适应。<br>
◆ 融合动态温度缩放GMM隔离拓扑非线性、无迹扰动传播抑制特征变化，并用极小极大H∞准则约束最坏噪声累积。<br>
在非平稳NCLT数据集上，完整SLAM取得27.7%全类准确率，U+H变体达29.0%，并保证完全遗忘免疫。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13584">Visual Place Recognition Using Rate-Encoded Spiking Neural Networks with Discrete STDP Learning</a><p>论文提出一种基于PyTorch与snnTorch的离散、张量原生STDP-SNN视觉位置识别流水线，并在100-place Nordland数据集上用15个独立训练网络评估。研究重点分析神经元分配、状态重置和滑动窗口聚合三项推理阶段设计决策对R@100P的影响。<br>
◆ 采用闭式、确定性的张量流水线完成神经元分配，其R@100P显著高于标准argmax方法，但部分增益来自与既往连续时间模型的实现差异。<br>
◆ 每次查询后进行状态重置可在不同神经元分配方式下一致提升R@100P。<br>
◆ 对连续k帧进行速度补偿滑动窗口聚合，在恒速遍历且k=5时达到100.00%的R@100P，仅增加0.20 ms延迟。<br>
总体而言，论文揭示了STDP-SNN-VPR推理阶段设计对召回精度的重要影响，但各机制贡献与实现差异仅部分解耦，仍需进一步研究。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2606.24234">From Open Waters to Enclosed Cabins: ProteusVPR for Cross-Scene Visual Place Recognition in Maritime Perception and Cabin Inspection</a><p>论文聚焦海事感知与舱室巡检中开放甲板到封闭舱室的跨场景视觉位置识别难题，提出ProteusVPR。<br>
◆ 构建XHZ船载8K全景数据集，覆盖多层舱室、甲板过渡区，并严格分离查询与数据库以支持严谨评测。<br>
◆ 提出两阶段检索-精化框架，第一阶段用标准VPR模型初始检索，第二阶段进行几何-视觉联合精化。<br>
◆ 设计几何-视觉估计网络，融合检索图像与两帧前序图像，引入几何描述子、局部仿射坐标系和相机方位编码实现精确定位。<br>
◆ 在多个VPR骨干上实验，平均定位误差降低超过60%，验证其在跨场景海事环境中的鲁棒有效性。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.04764">SLAM: Structured and Localized Analytic Manifold Adaptation for Forgetting-Immune and Domain-Robust Lifelong VPR</a><details><summary>摘要</summary>针对长期VPR中ACIL虽具O(1)无遗忘适应却易受非线性域偏移影响的问题，论文提出ACIL-Domain以锁定自相关状态并构建规范不变特征流形。<br>
◆ 提出解耦域对齐D-DA，将潜在特征分离为ACIL-D内的不变语义与可变风格向量，并进行方向投影。<br>
◆ 揭示递归ACIL更新与EKF协方差传播的代数同构，建立控制论框架SLAM，实现结构化、局部化流形适应。<br>
◆ 融合动态温度缩放GMM隔离拓扑非线性、无迹扰动传播抑制特征变化，并用极小极大H∞准则约束最坏噪声累积。<br>
在非平稳NCLT数据集上，完整SLAM取得27.7%全类准确率，U+H变体达29.0%，并保证完全遗忘免疫。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13584">Visual Place Recognition Using Rate-Encoded Spiking Neural Networks with Discrete STDP Learning</a><details><summary>摘要</summary>论文提出一种基于PyTorch与snnTorch的离散、张量原生STDP-SNN视觉位置识别流水线，并在100-place Nordland数据集上用15个独立训练网络评估。研究重点分析神经元分配、状态重置和滑动窗口聚合三项推理阶段设计决策对R@100P的影响。<br>
◆ 采用闭式、确定性的张量流水线完成神经元分配，其R@100P显著高于标准argmax方法，但部分增益来自与既往连续时间模型的实现差异。<br>
◆ 每次查询后进行状态重置可在不同神经元分配方式下一致提升R@100P。<br>
◆ 对连续k帧进行速度补偿滑动窗口聚合，在恒速遍历且k=5时达到100.00%的R@100P，仅增加0.20 ms延迟。<br>
总体而言，论文揭示了STDP-SNN-VPR推理阶段设计对召回精度的重要影响，但各机制贡献与实现差异仅部分解耦，仍需进一步研究。</details></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2606.24234">From Open Waters to Enclosed Cabins: ProteusVPR for Cross-Scene Visual Place Recognition in Maritime Perception and Cabin Inspection</a><details><summary>摘要</summary>论文聚焦海事感知与舱室巡检中开放甲板到封闭舱室的跨场景视觉位置识别难题，提出ProteusVPR。<br>
◆ 构建XHZ船载8K全景数据集，覆盖多层舱室、甲板过渡区，并严格分离查询与数据库以支持严谨评测。<br>
◆ 提出两阶段检索-精化框架，第一阶段用标准VPR模型初始检索，第二阶段进行几何-视觉联合精化。<br>
◆ 设计几何-视觉估计网络，融合检索图像与两帧前序图像，引入几何描述子、局部仿射坐标系和相机方位编码实现精确定位。<br>
◆ 在多个VPR骨干上实验，平均定位误差降低超过60%，验证其在跨场景海事环境中的鲁棒有效性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 2 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 2 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.14</td><td><a href="https://arxiv.org/pdf/2606.15898">VL2Spike: Spike-driven Distillation from VLMs for Low-Power Visual Perception in Embodied AI</a><p>论文提出VL2Spike，一种面向具身AI低功耗视觉感知的脉冲驱动知识蒸馏框架，将视觉语言模型的多模态知识迁移到紧凑Spikformer中。该框架在保持脉冲神经网络事件驱动与稀疏计算能效优势的同时，缓解纯脉冲架构学习能力受限和优化困难的问题。<br>
◆ 提出时空视觉脉冲蒸馏（SVS），通过VLM图像特征与脉冲token的共享流形对齐，以及膜电位和脉冲率的热启动时间一致性，使蒸馏过程匹配脉冲动力学。<br>
◆ 设计脉冲原型引导的语言蒸馏（SPL），将Spikformer的类原型和logits与可提示VLM文本嵌入对齐，引入语言语义监督。<br>
实验表明，VL2Spike在三个静态数据集上平均提升6.81%且仅消耗15.7%能量，并在机器人视觉位置识别任务上提升6.63%。这些结果说明该方法为低功耗具身视觉感知提供了实用路径。</p></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.13206">Visual Place Recognition in Forests with Depth-Aware Distillation</a><p>本文针对森林视觉地点识别中重复植被、弱结构和跨遍历外观变化等挑战，提出一种轻量级深度感知蒸馏框架。<br>
◆ 将深度几何线索注入基于DINOv2的地点识别模型，同时保持其预训练描述子空间不变。<br>
◆ 采用深度感知蒸馏作为核心机制，使模型在仅外观方法之上获得更强外观变化鲁棒性。<br>
◆ 在WildCross基准上验证，相较外观对应模型取得稳定性能增益。<br>
◆ 证明深度是自然环境中地点识别的重要互补模态，并为更鲁棒的森林感知提供新方向。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.14</td><td><a href="https://arxiv.org/pdf/2606.15898">VL2Spike: Spike-driven Distillation from VLMs for Low-Power Visual Perception in Embodied AI</a><details><summary>摘要</summary>论文提出VL2Spike，一种面向具身AI低功耗视觉感知的脉冲驱动知识蒸馏框架，将视觉语言模型的多模态知识迁移到紧凑Spikformer中。该框架在保持脉冲神经网络事件驱动与稀疏计算能效优势的同时，缓解纯脉冲架构学习能力受限和优化困难的问题。<br>
◆ 提出时空视觉脉冲蒸馏（SVS），通过VLM图像特征与脉冲token的共享流形对齐，以及膜电位和脉冲率的热启动时间一致性，使蒸馏过程匹配脉冲动力学。<br>
◆ 设计脉冲原型引导的语言蒸馏（SPL），将Spikformer的类原型和logits与可提示VLM文本嵌入对齐，引入语言语义监督。<br>
实验表明，VL2Spike在三个静态数据集上平均提升6.81%且仅消耗15.7%能量，并在机器人视觉位置识别任务上提升6.63%。这些结果说明该方法为低功耗具身视觉感知提供了实用路径。</details></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.13206">Visual Place Recognition in Forests with Depth-Aware Distillation</a><details><summary>摘要</summary>本文针对森林视觉地点识别中重复植被、弱结构和跨遍历外观变化等挑战，提出一种轻量级深度感知蒸馏框架。<br>
◆ 将深度几何线索注入基于DINOv2的地点识别模型，同时保持其预训练描述子空间不变。<br>
◆ 采用深度感知蒸馏作为核心机制，使模型在仅外观方法之上获得更强外观变化鲁棒性。<br>
◆ 在WildCross基准上验证，相较外观对应模型取得稳定性能增益。<br>
◆ 证明深度是自然环境中地点识别的重要互补模态，并为更鲁棒的森林感知提供新方向。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-05">2026-05 · 5 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 5 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.31</td><td><a href="https://arxiv.org/pdf/2606.00936">One Channel to Rule Them All: Rethinking Input Representation for Visual Place Recognition</a><p>论文挑战了视觉位置识别中颜色输入必要的默认假设，系统研究色度信息在多种训练方式、架构和基准中的作用。<br>
◆ 首次跨训练范式、模型架构和标准基准系统评估色度信息对全局VPR的影响。<br>
◆ 发现灰度通常匹配RGB，并在严重外观变化下优于RGB，颜色仅在持续且具判别性的色度线索存在时有明显增益。<br>
◆ 全灰度MixVPR在所选基准平均Recall@1达82.4%，超过RGB的81.2%。<br>
◆ 轻量灰度变体可减少约60%参数并超越更重RGB模型，还降低存储和带宽需求。<br>
结论是全局VPR场景受光照、天气、季节和地点变化影响，颜色贡献有限，灰度单通道足以可靠识别地点。</p></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.30769">DisPlace: Discriminative Place Projections for Multi-Reference Visual Place Recognition</a><p>本文针对视觉位置识别(VPR)中多参考图像融合的难题,提出了一种名为DisPlace的新框架。核心思想是将多参考描述子的融合建模为广义特征值问题,旨在最大化不同地点之间的可分离性,同时抑制同一地点在不同参考遍历中由于光照、视角变化引起的描述子差异。与现有方法不同,DisPlace不再保留描述子整体方差,而是区分哪些维度组合保留了稳定的位置身份,哪些维度仅反映条件或视角的特定变化。<br>
◆提出将多参考描述子融合形式化为广义特征值问题,直接优化类间可分性与类内一致性,而非传统的方差保留策略。<br>
◆利用跨参考遍历的变化来识别保留位置身份的关键维度组合,有效分离位置判别信息与环境/视角变化信息。<br>
◆在Oxford RobotCar、Nordland、Pittsburgh30k和Google Landmarks v2四个基准上,配合六种先进VPR描述子均取得一致提升,在49/54外观变化场景中优于七种基线方法。<br>
◆融合后输出单一紧凑的地点表示,推理时存储开销低于所有对比的融合方法,具备实际部署优势。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28048">SAFEVPR: Patch-Based Conformal Verification for Safe Cross-Condition Sequence Visual Place Recognition</a> · <a href="https://github.com/Hasar12139/SafeVPR">代码</a><p>SAFEVPR是首个面向跨条件序列视觉位置识别的安全验证框架，利用共形预测做出可靠的接受/拒绝决策，应对条件偏移下校准与部署数据交换性被破坏的难题。<br>
◆ 提出用基于冻结DINOv2 ViT特征的互近邻块匹配分数替代传统骨干网络余弦相似度，增强跨条件匹配的判别鲁棒性。<br>
◆ 采用Mondrian共形Learn-Then-Test策略，按分数箱分别拟合并经Bonferroni校正的阈值，提供更细致的FDR控制。<br>
◆ 揭示了原始判别能力AUROC不足以保证共形有效性：AnyLoc-VLAD和SuperPoint+LightGlue虽AUROC相当却在相同校准下失败更多场景。<br>
在Oxford RobotCar、NCLT、St Lucia三数据集的23个跨条件测试中，SAFEVPR在目标FDR为0.10下全部经验有效，平均接受FDR仅0.014、TPR达0.75，并能在纹理匮乏的重复场景中安全弃权而非冒险接受。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.20551">Faster or Stronger: Towards Flexible Visual Place Recognition via Weighted Aggregation and Token Pruning</a><p>本文针对视觉位置识别(VPR)任务中现有的ViT特征聚合方法对所有patch token聚类一视同仁、忽略不同区域贡献差异的问题,以及ViT骨干网络特征提取计算开销大、影响实际部署效率的问题,提出了两个互补的方法。<br>
◆ WeiAD(加权聚合描述子):在聚类聚合阶段为不同聚类簇分配不同权重,生成更具区分度的全局特征表示,提升VPR识别精度。<br>
◆ WeiToP(VPR导向的token剪枝框架):通过自蒸馏机制,利用聚合阶段得到的token重要性监督一个轻量剪枝模块,作用于早期Transformer层,实现推理时的按需token剪枝,无需额外训练即可灵活调控精度-效率权衡。<br>
整体方法在精度和效率上均优于现有同类方法,特别适合大规模VPR部署和资源受限的边缘设备。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19435">KappaPlace: Learning Hyperspherical Uncertainty for Visual Place Recognition via Prototype-Anchored Supervision</a> · <a href="https://github.com/mayayank95/UncertaintyAwareVPR">代码</a><p>KappaPlace提出了一种用于视觉位置识别（VPR）的不确定性感知表征学习框架，旨在解决现有方法在预测可靠性方面的校准不足问题，从而提升机器人安全决策能力。该方法通过将图像描述子建模为超球面上的von Mises-Fisher（vMF）分布，并引入原型锚定监督策略，利用潜在类别代表作为概率目标，预测浓度参数作为固有不确定性的直接代理。其核心创新点如下：<br>
◆ 采用原型锚定监督机制，以类别潜在代表为锚点驱动概率目标学习，提升表征的判别性与稳定性。<br>
◆ 在超球面上以vMF分布建模描述子，并通过轻量模块预测浓度参数，将不确定性估计与表征学习统一在同一框架内。<br>
◆ 提出新颖的匹配级不确定性公式，突破传统方法仅限查询中心视角的局限，可定量评估具体查询-参考对的可靠性。<br>
◆ 支持联合训练以及冻结骨干网络下的训练后扩展，灵活适配不同部署场景。<br>
在五个基准测试中，KappaPlace将期望校准误差最多降低50%，同时保持或提升了检索召回率，为VPR流水线提供了鲁棒且良好校准的决策信号。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.31</td><td><a href="https://arxiv.org/pdf/2606.00936">One Channel to Rule Them All: Rethinking Input Representation for Visual Place Recognition</a><details><summary>摘要</summary>论文挑战了视觉位置识别中颜色输入必要的默认假设，系统研究色度信息在多种训练方式、架构和基准中的作用。<br>
◆ 首次跨训练范式、模型架构和标准基准系统评估色度信息对全局VPR的影响。<br>
◆ 发现灰度通常匹配RGB，并在严重外观变化下优于RGB，颜色仅在持续且具判别性的色度线索存在时有明显增益。<br>
◆ 全灰度MixVPR在所选基准平均Recall@1达82.4%，超过RGB的81.2%。<br>
◆ 轻量灰度变体可减少约60%参数并超越更重RGB模型，还降低存储和带宽需求。<br>
结论是全局VPR场景受光照、天气、季节和地点变化影响，颜色贡献有限，灰度单通道足以可靠识别地点。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.30769">DisPlace: Discriminative Place Projections for Multi-Reference Visual Place Recognition</a><details><summary>摘要</summary>本文针对视觉位置识别(VPR)中多参考图像融合的难题,提出了一种名为DisPlace的新框架。核心思想是将多参考描述子的融合建模为广义特征值问题,旨在最大化不同地点之间的可分离性,同时抑制同一地点在不同参考遍历中由于光照、视角变化引起的描述子差异。与现有方法不同,DisPlace不再保留描述子整体方差,而是区分哪些维度组合保留了稳定的位置身份,哪些维度仅反映条件或视角的特定变化。<br>
◆提出将多参考描述子融合形式化为广义特征值问题,直接优化类间可分性与类内一致性,而非传统的方差保留策略。<br>
◆利用跨参考遍历的变化来识别保留位置身份的关键维度组合,有效分离位置判别信息与环境/视角变化信息。<br>
◆在Oxford RobotCar、Nordland、Pittsburgh30k和Google Landmarks v2四个基准上,配合六种先进VPR描述子均取得一致提升,在49/54外观变化场景中优于七种基线方法。<br>
◆融合后输出单一紧凑的地点表示,推理时存储开销低于所有对比的融合方法,具备实际部署优势。</details></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28048">SAFEVPR: Patch-Based Conformal Verification for Safe Cross-Condition Sequence Visual Place Recognition</a> · <a href="https://github.com/Hasar12139/SafeVPR">代码</a><details><summary>摘要</summary>SAFEVPR是首个面向跨条件序列视觉位置识别的安全验证框架，利用共形预测做出可靠的接受/拒绝决策，应对条件偏移下校准与部署数据交换性被破坏的难题。<br>
◆ 提出用基于冻结DINOv2 ViT特征的互近邻块匹配分数替代传统骨干网络余弦相似度，增强跨条件匹配的判别鲁棒性。<br>
◆ 采用Mondrian共形Learn-Then-Test策略，按分数箱分别拟合并经Bonferroni校正的阈值，提供更细致的FDR控制。<br>
◆ 揭示了原始判别能力AUROC不足以保证共形有效性：AnyLoc-VLAD和SuperPoint+LightGlue虽AUROC相当却在相同校准下失败更多场景。<br>
在Oxford RobotCar、NCLT、St Lucia三数据集的23个跨条件测试中，SAFEVPR在目标FDR为0.10下全部经验有效，平均接受FDR仅0.014、TPR达0.75，并能在纹理匮乏的重复场景中安全弃权而非冒险接受。</details></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.20551">Faster or Stronger: Towards Flexible Visual Place Recognition via Weighted Aggregation and Token Pruning</a><details><summary>摘要</summary>本文针对视觉位置识别(VPR)任务中现有的ViT特征聚合方法对所有patch token聚类一视同仁、忽略不同区域贡献差异的问题,以及ViT骨干网络特征提取计算开销大、影响实际部署效率的问题,提出了两个互补的方法。<br>
◆ WeiAD(加权聚合描述子):在聚类聚合阶段为不同聚类簇分配不同权重,生成更具区分度的全局特征表示,提升VPR识别精度。<br>
◆ WeiToP(VPR导向的token剪枝框架):通过自蒸馏机制,利用聚合阶段得到的token重要性监督一个轻量剪枝模块,作用于早期Transformer层,实现推理时的按需token剪枝,无需额外训练即可灵活调控精度-效率权衡。<br>
整体方法在精度和效率上均优于现有同类方法,特别适合大规模VPR部署和资源受限的边缘设备。</details></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19435">KappaPlace: Learning Hyperspherical Uncertainty for Visual Place Recognition via Prototype-Anchored Supervision</a> · <a href="https://github.com/mayayank95/UncertaintyAwareVPR">代码</a><details><summary>摘要</summary>KappaPlace提出了一种用于视觉位置识别（VPR）的不确定性感知表征学习框架，旨在解决现有方法在预测可靠性方面的校准不足问题，从而提升机器人安全决策能力。该方法通过将图像描述子建模为超球面上的von Mises-Fisher（vMF）分布，并引入原型锚定监督策略，利用潜在类别代表作为概率目标，预测浓度参数作为固有不确定性的直接代理。其核心创新点如下：<br>
◆ 采用原型锚定监督机制，以类别潜在代表为锚点驱动概率目标学习，提升表征的判别性与稳定性。<br>
◆ 在超球面上以vMF分布建模描述子，并通过轻量模块预测浓度参数，将不确定性估计与表征学习统一在同一框架内。<br>
◆ 提出新颖的匹配级不确定性公式，突破传统方法仅限查询中心视角的局限，可定量评估具体查询-参考对的可靠性。<br>
◆ 支持联合训练以及冻结骨干网络下的训练后扩展，灵活适配不同部署场景。<br>
在五个基准测试中，KappaPlace将期望校准误差最多降低50%，同时保持或提升了检索召回率，为VPR流水线提供了鲁棒且良好校准的决策信号。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
