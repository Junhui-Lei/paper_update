# Robot Visual Semantic Recognition

[← 全部分组](../archive.md) · 共 **72** 篇

<details>
<summary><strong>展开本组摘要</strong> · 72 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06159">RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model</a><p>本文提出RoboMo，一个条件驱动的全身运动生成与控制框架，旨在从高层任务指令实现自主稳定的类人机器人全身运动，减少对预规划轨迹或遥操作的依赖。<br>
◆采用模态特定表示分别提取文本语义与音乐分层时序特征，并以其引导潜在空间条件扩散模型去噪生成潜在运动序列。<br>
◆设计运动掩码机制统一条件运动生成与运动预测，从而支持长时程全身运动生成。<br>
◆提出语义分解与上下文条件运动预测，将长文本指令拆分为局部语义段，并生成具有平滑过渡的连续运动段。<br>
◆构建由运动跟踪策略引导的可微机器人世界模型，对生成运动进行动力学rollout，并将跟踪误差反传以把运动分布优化至动态可行区域。<br>
文本驱动运动与音乐驱动舞蹈实验验证了方法能生成多样、长时程全身运动，仿真和真机结果进一步表明物理反馈优化提升了生成运动的物理可执行性。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03469">Efficient Multi-View 3D Perception by Dynamic Layer Selection (DLS3D)</a><p>针对多视角3D感知中ViT主干计算量大、现有token选择仍保留全部层的问题，论文提出DLS3D。<br>
◆ 通过分析ViT各层特征表示，揭示显著层间冗余，将效率优化从token级扩展到层选择级。<br>
◆ 提出相似性感知的动态层选择方法，在推理时按任务相关性选择层，减少激活参数与计算量。<br>
在3D目标检测中，DLS3D在三种方法上降低激活参数34%至42%、GFLOPs 9%至22%、推理延迟19%至22%，性能与SOTA token选择方法相当。<br>
在BEV语义分割中，它降低激活参数27%、推理延迟24%，mIoU保持相当。<br>
总体而言，该方法无需改变现有架构即可加速多视角3D感知，为高效部署提供了新思路。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02676">Investigating the Robustness of Multi-Model Driving Perception to a Joint Physical Patch</a><p>本文提出并演示一种面向多任务驾驶感知的物理对抗贴片系统，证明单个可打印路面伪影能同时破坏光流、单目深度估计和语义分割。作者在扩散模型潜空间优化贴片，使其外观自然可打印并保持跨任务对抗效果，同时用机器人小车实时展示三类模型输出与同步感知失效。<br>
◆ 提出单一物理贴片跨任务联合攻击多模型感知流水线。<br>
◆ 利用扩散模型潜空间优化兼顾视觉合理性与可打印性。<br>
◆ 构建实时机器人演示验证光流、深度和分割同步失效。<br>
◆ 强调从多任务系统层面而非孤立模型评估物理对抗鲁棒性。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02243">What and Where: Side-Decoupled Language-Image Pre-Training</a><p>论文针对CLIP式视觉编码器在物理世界中语义与空间能力相互牵制的问题，提出受生物视觉“what/where”分离通路启发的SdLIP视觉基础模型。<br>
◆ 在单一编码器内将视觉表示解耦为完整patch tokens与少量可学习composer tokens，避免语义和空间信息在同一token中相互挤占。<br>
◆ 让composer tokens与patch tokens交互，并通过图文对上的captioning监督与语言对齐，承担语义“what”表示。<br>
◆ 保留patch tokens并通过与预训练SSL backbone进行空间对齐，维持空间“where”信息。<br>
该方法在深度估计和语义分割上超过DINOv3，在通用VQA上匹配SigLIP2，并取得最佳整体空间智能且显著提升机器人智能。<br>
这些结果表明，在一个编码器内将“what”和“where”解耦到互补token集合，是面向物理智能增强视觉表示的有效路径。</p></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.40163">Filtering Framework for Aircraft Localization During Taxiing Using Semantic Segmentation</a><p>本文提出面向机场滑行阶段的视觉定位端到端框架，将语义分割与贝叶斯滤波结合，为不依赖卫星导航的备份定位提供概率化绝对位置估计和校准不确定性。<br>
◆ 创新性地先用主成分分析压缩高维分割掩码，再送入滤波器，降低维度并保留关键信息。<br>
◆ 采用事后多元Student-t分布迁移对位置估计进行概率校准，使报告的不确定性更可靠。<br>
◆ 发布首个公开的基于视觉的机场场面定位数据集，包含1万对静态图像-掩码和120条轨迹。<br>
◆ 在60条模拟测试轨迹上取得中位横向误差0.07米、纵向误差1.95米和期望校准误差0.045，验证了精度与校准性能。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38897">TriLICT: Native LiDAR Image and Camera Fusion for Robust Semantic Segmentation</a><p>论文提出TriLICT，一种面向鲁棒语义分割的原生LiDAR图像与相机融合框架。<br>
◆创新性地系统探索原生多通道LiDAR图像与RGB图像的融合语义分割，突破传统3D点云到2D图像投影的局限。<br>
◆提出TriLICT双流Transformer架构，通过并行编码器分别处理三通道LiDAR图像和相机RGB输入，实现有效的密集预测融合。<br>
◆系统训练并评估不同模态组合及昼夜场景，验证LiDAR主动感知在夜间RGB退化时具有显著互补优势。<br>
◆构建并公开一个同步RGB与多通道LiDAR图像的标注语义分割数据集，促进多模态感知研究。<br>
实验表明，在ViT-Base/16骨干下夜间mIoU由52.6%提升至74.0%，白天性能与RGB基线相当。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.38219">Perception Modules Meet End-to-End Driving</a><p>本文提出一种连接模块化与端到端自动驾驶的方法，将感知模块作为训练阶段的教师，把视觉骨干网络token压缩为紧凑且面向驾驶的表示，从而在不增加推理时感知模块的情况下提升端到端驾驶模型。<br>
其核心机制是利用感知监督蒸馏驾驶相关视觉信息，并保持方法对驾驶模型骨干的通用性。<br>
◆ 语义分割引导：采用门控自编码器从图像patch token中去除与驾驶无关的背景成分。<br>
◆ 目标检测引导：将检测对象和规划轨迹相似的场景级register token在表示空间中拉近。<br>
作者在ViT和ResNet-34六种端到端模型上验证方法有效性，NAVSIM实验显示所有模型一致提升，如DrivoR提升1.4 EPDMS、DiffusionDrive提升1.0 EPDMS。<br>
同时，该方法推理开销极小，说明感知教师可在训练期增强端到端模型而无需部署时额外感知计算。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.38061">CoHiD: Confidence-Aware Hyperbolic Image-to-LiDAR Distillation for LiDAR Representation Learning</a><p>CoHiD提出一种面向LiDAR表征学习的置信度感知双曲图像到LiDAR蒸馏框架，在不依赖密集3D标注的情况下，将预训练视觉基础模型的语义知识迁移到LiDAR表征中。<br>
◆ 创新性地将跨模态特征嵌入单位Poincaré球的双曲空间，并以双曲径向距离作为置信度代理，从而突出信息量高的教师信号、抑制不确定监督。<br>
◆ 设计像素到点、超像素到超点以及全局对齐三种互补尺度的蒸馏，实现细粒度、区域级和场景级语义知识的选择性结构化迁移。<br>
◆ 通过超像素到超点对齐降低对单点对应误差的敏感性，增强跨模态语义一致性与蒸馏鲁棒性。<br>
在五个大规模自动驾驶基准设置上的实验表明，CoHiD提升了下游LiDAR语义分割性能，并在数据损坏和跨域偏移下表现出更强鲁棒性。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34020">Ask to Land: Learning a Mask-Conditioned Open-Vocabulary Landing Policy via Differentiable Physics</a><p>本文提出Ask to Land，一种掩码条件框架，使四旋翼能根据自然语言描述降落到静态或随机运动的各类平台。<br>
◆ 将冻结的开放词汇感知前端YOLO-World与MobileSAM同可微物理学习控制策略集成，实现语言提示到闭环降落的端到端衔接。<br>
◆ 以实时、任务无关的语义分割掩码作为策略输入，不依赖文本嵌入或类别标签，无需目标特定微调即可选择并降落到提示目标。<br>
◆ 利用BPTT优化控制策略，并设计兼顾视觉对齐、高度自适应下降速度和稳定控制的奖励函数。<br>
◆ 策略在下降过程中持续跟踪动态目标运动，支持随机移动平台的闭环着陆。<br>
真实世界部署验证了方法对多种用户指定静态与移动物体的有效着陆能力。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.33498">A 3D Simulator for Passive SPAD Imaging</a><p>本文提出面向被动SPAD成像的3D仿真管线，可生成带相机运动与语义标签的真实光子探测数据，为低光感知模型提供合成训练来源。<br>
◆ 将可控场景几何与运动同传感器观测模型耦合，显式建模光子散粒噪声、暗计数和空间串扰。<br>
◆ 通过标定光子计数比较和三项下游任务的零样本仿真到真实迁移，验证仿真管线的有效性。<br>
◆ 仅用合成SPAD数据训练的分类器在低于2 lux真实低光记录上无需微调即达高精度；仅用仿真相机扫掠训练的模型在0.5和5.0 lux、20度和30度真实旋转估计中平均绝对旋转误差小于1度；合成稠密标签训练的语义分割模型可直接用于真实低光记录。<br>
该模拟器因此为真实SPAD感知提供了实用的带标注训练数据来源。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24840">Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving</a> · <a href="https://github.com/binayksingh/does-action-matter">代码</a><p>论文核心贡献是提出并检验动作条件语义预测是否真正依赖动作，而非仅评估预测精度与规划性能。作者比较特征级与输入级动作条件模型和无动作输入的相同模型，用测试时动作干预和分割指标量化动作依赖性，并在合成环境、Cityscapes、BDD100K及跨车辆平台上验证。实验表明执行动作带来的mIoU提升有限，而错误动作会显著降低性能甚至低于无动作模型；真实数据上特征级条件比输入级条件更依赖动作约1.6倍，说明精度增益不能代表动作依赖强度。<br>
◆提出以测试时动作干预衡量动作条件世界模型依赖性的评估框架。<br>
◆系统比较特征级与输入级动作条件方式，并揭示真实数据与合成环境中的依赖差异。<br>
◆发现预测精度与动作依赖强度解耦，为自动驾驶世界模型评估提供新准则。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24579">ALIVE: Bring Foundation Features to Life with Events</a><p>论文提出ALIVE，一种基于事件的方法，在两次图像观测之间增量更新视觉基础模型特征，避免反复运行昂贵的图像编码器。<br>
◆ 利用后续事件对冻结DINOv3编码器提取的多层锚点图像特征进行传输与校正，实现基础模型特征的持续刷新。<br>
◆ 设计轻量级特征更新器，仅用合成数据端到端训练，无需下游任务监督，并可零适配直接迁移到真实事件流。<br>
◆ 在检测、语义分割和深度估计等五个任务-数据集设置中，ALIVE在所有指标上均优于所有评估的基于事件方法。<br>
在DSEC上，当锚点帧已过时200ms，ALIVE使检测提升30.9 mAP、分割提升11.6 mIoU、深度AbsRel改善15.9%。<br>
相比图像重编码，ALIVE减少82.4% FLOPs并将延迟降低2.5倍。</p></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.14025">HiPFuse: Real-Time LiDAR Semantic Segmentation for Robotic Perception on Edge Devices</a> · <a href="https://github.com/haiyang2022/HiPFuse">代码</a><p>本文提出HiPFuse，一种面向边缘设备机器人实时感知的点-BEV融合LiDAR语义分割框架，在单帧扫描中兼顾点级细节与二维空间上下文。<br>
◆ 设计跨水平尺度的点与高度划分BEV特征交换机制，减少BEV列内不同标签表面混合。<br>
◆ 采用固定高度分配保留独立垂直聚合组，并用同一3D单元目标对初始BEV特征进行辅助监督。<br>
◆ 引入双尺度BEV上下文模块，从更粗网格获取更广空间上下文。<br>
在SemanticKITTI和MCD上分别达到63.7%和62.5% mIoU，Jetson AGX Orin上达14.2和22.4 FPS，超过10 Hz扫描率，并验证室内适用性。<br>
仅替换固定机器人系统中的基线语义前端，即可使两个室外序列ATE RMSE平均降低10.6%，SemanticKITTI闭环召回提升8.7个百分点，语义地图道路标注更连续。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.10182">ATLAS: A Multi-Procedure Benchmark and Context-Aware Model for Surgical Anatomy Segmentation</a> · <a href="https://github.com/TimJaspers0801/ATLAS">代码</a><p>本文针对微创手术解剖识别受限于小型单术式数据集和自然场景分割方法的问题，提出跨术式数据集与上下文感知视频分割模型。<br>
◆ 构建ATLAS-120k数据集：含100段手术视频、121,018帧、14种腹腔镜与机器人辅助术式及41类，标注流程融合人工标注、跟踪传播和外科医生审核。<br>
◆ 提出ATLAS模型：基于域内基础模型嵌入，加入术式与手术阶段上下文查询，并用帧间查询传播形成短期记忆。<br>
实验表明ATLAS在分割精度和时序一致性上优于自然图像及域内基础模型，ViT-L达Dice 0.70且76.2 FPS实时；消融验证上下文查询提升精度、查询传播提升时序一致性。<br>
它还能零样本在CholecSeg8k上匹配专用模型，并在AutoLaparo阶段识别上优于SurgeNet初始化，相关权重、标注和工具已开源。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05569">Role-based Effectiveness of an Epistemic Uncertainty Estimate in Training Models for Semantic Segmentation of 3D LiDAR Point Clouds</a><p>本文系统研究认知不确定性估计在3D LiDAR点云语义分割训练中的多重作用，而不仅将其用于提升精度。<br>
◆首次将显式建模的认知不确定性同时作为额外输入特征和逐样本置信权重引入分割训练，比较其不同角色效果。<br>
◆在四个跨机载与移动采集的大规模LiDAR基准上，采用空间不相交训练测试划分，并对比PointNet++、RandLA-Net及其不确定性增强版本进行统一评估。<br>
◆实验表明不确定性感知建模可提升平均IoU，并恢复基线完全漏判的少数类。<br>
◆在一半配置中，该方法还改善了预测误差与估计不确定性之间的对齐，以Patch Accuracy versus Patch Uncertainty衡量。<br>
总体贡献是揭示不确定性可作为分割流程中的多角色信息，而不仅是精度提升装置。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39848">LiDAR-SHIELD: A Fully Dockerized Adversarial Robustness Assessment Framework for LiDAR-Based 3D Perception Models</a> · <a href="https://github.com/alexandrosgk/LiDAR-shield">代码</a><p>LiDAR-SHIELD是面向LiDAR 3D感知模型的全Docker化统一对抗鲁棒性评估框架，用于部署前系统压力测试。<br>
◆ 它逆转传统流程，不把目标模型装入工具包，而通过/info、/forward、/gradient三个轻量HTTP端点暴露任意模型。<br>
◆ 新模型或数据集接入仅需一个加载函数或适配器，显著降低模型特定集成与环境重建成本。<br>
◆ 同一引擎-服务协议同时支持3D语义分割和3D目标检测，并可覆盖异构LiDAR骨干。<br>
◆ 集成任务感知的先进攻击：分割用PGD和Square Attack，检测用点扰动、点移除、点注入和LiDAttack。<br>
◆ 全Docker化统一碎片化攻击实现，提升可复现性与部署便利性，并系统暴露角落案例和漏洞，代码已开源。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.22225">Safe and Fuel-Efficient Motion Planning for Lunar Propulsive Drones</a><p>本文提出面向月球推进无人机的自主运动规划框架，通过视觉引导最优控制在指定航点间完成安全且省燃料的跳跃。<br>
◆ 统一融合全局航点规划、抛物线跳跃最优控制与自主改向着陆，兼顾任务连续性与安全性。<br>
◆ 构建面向月面航拍图像的定制语义分割模型，用于识别障碍并评估候选着陆点安全性。<br>
◆ 提出快速计算可达地形的方法，以判断航点或着陆点是否安全可达。<br>
◆ 采用模型预测控制鲁棒跟踪跳跃轨迹，引导无人机飞向安全着陆点并降低跟踪误差。<br>
在高保真月球仿真中，该框架生成了安全、省燃料且可快速低误差跟踪的跳跃轨迹。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31186">RaSFNet: Ray-aligned and Scan-aware Fusion Network for LiDAR Semantic Segmentation</a><p>针对投影式LiDAR语义分割中多点聚合遮蔽几何差异、跨扫描区域空间关系建模不足及点-投影特征交互易混淆不同距离信息的问题，论文提出融合点云几何与LiDAR扫描特性的RaSFNet。<br>
◆ 提出射线对齐几何分布编码RAGDE，在射线对齐坐标系中刻画每个视锥内的点分布，增强几何差异表达。<br>
◆ 设计扫描拓扑感知Mamba模块STAM，按LiDAR方位角采样模式组织视锥特征并捕获跨扫描区域的长程依赖。<br>
◆ 提出距离约束的点-视锥融合机制RCPFF，利用共享距离信息引导点特征与视锥特征交换并保持空间对应。<br>
RaSFNet在SemanticKITTI和nuScenes验证集上分别取得70.2%和77.7%的mIoU，表现出有竞争力的分割性能。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.29845">RangeNav: Task-Aligned LiDAR Range-Image Pretraining for Robot Navigation</a> · <a href="https://rangenav.github.io/">代码</a><p>本文提出RangeNav，一个仅183k参数、完全基于合成数据预训练的紧凑型LiDAR距离图像编码器，用于提升机器人在密集人群和杂乱场景中的360度导航感知与策略学习效率。<br>
◆ 采用各向异性卷积和循环填充，专门处理距离图像的极端长宽比与方位接缝问题。<br>
◆ 设计导航对齐的预训练目标，联合距离重建、语义分割和鸟瞰图预测，再将编码器冻结用于强化学习策略。<br>
◆ 以轻量化架构支持大规模并行仿真训练，并具备从仿真到真实机器人部署的零样本迁移能力。<br>
仿真实验表明，加入语义和BEV监督较仅重建基线在程序生成训练环境和分布外真实测试环境中分别平均提升32.03和23.73个百分点。<br>
在Unitree B2-W四足机器人上的零样本真实部署显示，其能在密集人群、低光和施工区中稳健导航，优于有限视场深度策略。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29374">AOV-GS: Active Open-Vocabulary Semantic Mapping with 3D Gaussian Splatting</a> · <a href="https://github.com/OptimusFaber/AOV-GS">代码</a><p>AOV-GS面向人本环境机器人建图，提出无需人工掩码和闭集类别的主动开放词汇语义建图系统，兼顾几何导航与开放词汇查询。<br>
◆ 利用冻结SAM实例分割与CLIP掩码嵌入计算语义新颖度，对几何候选视角重排序，使探索偏向语义信息丰富区域。<br>
◆ 在粗探索和建图全程复用冻结SAM/CLIP提供实例掩码与语言对齐嵌入，避免监督语义分割和手工标注。<br>
◆ 离线将轻量场景特定语言场直接拟合到采集的CLIP嵌入而非人工掩码，从而支持新视角开放词汇文本查询分割。<br>
实验在Replica和Matterport3D上以相同SAM-CLIP感知栈比较，语言场mIoU分别提升1.3和1.8个百分点，CorrCLIP下Replica达35.6%，同时新视角PSNR相当且Replica深度L1改善。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21207">SpaceCache: Intermediate Feature Reuse for Efficient Semantic Segmentation on Point Cloud Streams</a><p>该论文面向点云流语义分割，发现连续帧高度重叠且点云Transformer中间特征对相同空间区域跨帧语义一致，尤其深层阶段。<br>
◆ 提出免训练的SpaceCache，跨帧直接复用中间特征，无需重新训练或微调。<br>
◆ 设计跳过式计算：已观察区域token跳过若干Transformer块并读取缓存特征，仅计算剩余token，再恢复完整token布局用于密集预测。<br>
◆ 引入轻量缓存管理，通过限制条目年龄和淘汰低置信条目，保证复用特征可靠。<br>
◆ 与token merging不同，其token选择代价极低，且缓存操作每个编码器阶段仅执行一次。<br>
在nuScenes、Waymo、ScanNet及Utonia、LitePT-B上，SpaceCache最高达1.65倍加速，mIoU下降不足1点，并持续优于token merging方法。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.10359">MultiFly: A Real-World Multimodal Aerial Dataset with Annotation-Efficient Label Transfer and Cross-Modal Semantic Consistency</a> · <a href="https://github.com/markus-42/multifly">代码</a><p>本文提出MultiFly，一个面向低空无人机语义感知的真实世界多模态数据集，覆盖RGB、热红外、LiDAR和雷达。<br>
◆ 数据集包含四个郊区场景的17,272个同步样本，提供15类逐帧语义标注以及标定和GNSS-RTK/IMU测量。<br>
◆ 提出标注高效标签迁移方法，仅用115张人工标注RGB图像，通过共享几何表示将标签传播到全部四种模态。<br>
◆ 该方法额外生成17,157张RGB、17,272张热红外、8.4亿LiDAR点和340万雷达点的语义标签，迁移标注平均一致率达89.93%，六种模态对平均语义一致性达90.94%。<br>
◆ 建立四种模态的语义分割基准，揭示密集LiDAR与稀疏雷达数据需要不同架构行为。<br>
综上，MultiFly是首个公开的真实低空航空多模态基准，为可扩展多模态空中感知提供基础。</p></td></tr>
<tr><td>2026.10.11</td><td><a href="https://arxiv.org/pdf/2610.15522">GNFormer: Gaussian Neural Field Transformer for Efficient Camera-based Occupancy Prediction</a><p>本文提出用于相机占据预测的GNFormer，核心是解决现有高斯方法基元利用率低与表达力不足的问题。<br>
◆ 提出Gaussian Neural Field（GNF）三维表示，由高斯基元与神经网络联合参数化占据场，高斯基元定义空间支撑并提供特征，神经网络负责更表达力强的语义占据解码。<br>
◆ 开发Gaussian Neural Field Transformer（GNFormer），一种简洁灵活的框架，可直接预测GNF并完成相机占据预测。<br>
◆ 在Occ-ScanNet、SSCBench-KITTI-360和nuScenes-SurroundOcc上，GNFormer在对比单帧方法中取得最高IoU、mIoU和最快推理速度。<br>
◆ 实验仅用256个室内和1024个室外高斯基元即可表示场景，显著少于先前高斯方法，并提升基元利用率。<br>
本文主要贡献是提出GNF与GNFormer，实现高效、准确的相机占据预测。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.04607">ForeAct3D: Policy-Grounded Future World Modeling for VLA Policies</a> · <a href="https://github.com/anthonytao80-crypto/ForeAct3D">代码</a><p>ForeAct3D提出一种嵌入VLA策略、由策略动作接地的未来世界建模框架，训练时用未来语义3D预测和物理约束塑造动作生成表征，推理时无需未来预测。<br>
◆ 用可学习几何查询从策略表征解码当前与未来的深度、语义分割和相机位姿，构建语义3D场景状态。<br>
◆ 将未来查询条件于策略生成的动作块，使未来预测与实际计划执行的交互直接绑定。<br>
◆ 引入背景静态性和实例级刚性的物理一致性约束，并把腕部相机位姿锚定到末端执行器运动学。<br>
训练中这些目标共同塑造动作生成共享表征；无机器人预训练时LIBERO平均成功率98.3%，CALVIN平均任务长度3.73，真实世界成功率从6.7%升至37.8%，消融证明语义3D监督、物理一致性和动作条件均有效。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.03622">CORNAV: Construction-Aware Reasoning for Robot Navigation on Active Worksites</a><p>施工行业长期面临劳动力短缺、低生产率和事故率高等问题，但现有语言导航只依赖语义场景理解，缺少建筑图纸、进度和安全约束等施工上下文，难以在活跃工地安全导航。为此，论文提出 CORNAV，一种仅用二维 CAD 图纸和项目进度、无需 BIM 的蓝图接地且日程感知导航框架。<br>
◆ 将建筑蓝图与层级开放词汇三维场景图对齐，用对象查询接地提升永久建筑特征的定位与任务成功率。<br>
◆ 把项目进度转化为随时间变化的导航约束，使机器人能响应动态施工状态。<br>
◆ 融合 LLM 安全验证与 A* 规划，规划前拒绝危险请求，并强制排除区、优先避开高风险区。<br>
在室内办公室和真实工地实验中，蓝图接地将任务成功率从 13.0% 提升至 72.2%，日程感知消除所有硬区违规，安全模块能正确拒绝因进度误标产生的危险请求。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.03248">EmbPASS: Towards Cross-Embodiment Open Panoramic Segmentation</a> · <a href="https://github.com/guopj1/EmbPASS">代码</a><p>论文针对异质具身平台在观察视点与空间布局上的差异所导致的跨具身观察偏移，提出跨具身开放全景分割这一新任务，以推动一致可靠的全景感知研究。<br>
◆ 提出跨具身开放全景分割任务，系统定义并研究异质具身观测下的全景语义分割问题。<br>
◆ 构建 EmbPASS 多平台全景语义分割基准，覆盖车辆、无人机、可穿戴设备与四足平台，并采用统一语义分类体系。<br>
◆ 提出 EPONet 开放词汇全景语义分割网络，融合关系感知度量适配器 RAMA 与内容自适应语义迁移 CAST，增强异质观测下的空间建模和语义迁移。<br>
实验表明 EPONet 在 EmbPASS 上取得 35.82% mIoU 的最佳平台均衡性能，超过最强基线 1.10%，并在现有全景分割基准上保持竞争力。<br>
源码与 EmbPASS 基准将公开。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.00855">Lang3DSeg: Annotation-Free Open-Vocabulary 3D Segmentation with Point Transformers</a><p>Lang3DSeg 提出一种无需人工标注的开放词汇室外3D LiDAR语义分割框架，首次以点Transformer为主干并完全从头训练。<br>
◆ 首次把点Transformer用于室外稀疏、无界的LiDAR开放词汇分割，突破体素稀疏卷积和室内点Transformer的局限。<br>
◆ 针对2D到3D标签投影的深度歧义，使用显式类别优先规则合成掩码，避免物体后方点被误赋标签。<br>
◆ 在投影实例深度分布的第一个间隙处截断，直接修正投影误差，而非在配准序列中平均。<br>
该方法在nuScenes验证集达到52.8% mIoU，在SemanticKITTI达到41.4%，为已发表无标注方法最高。<br>
每次分割仅用单帧LiDAR，推理实时且无需运行视觉语言模型。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.27218">NaviScale: Generating Large-Scale Semantic Map Datasets for Object Navigation</a><p>NaviScale提出面向语义地图ObjectNav的大规模数据生成框架，预测器仅需部分与完整语义地图配对训练，无需为每个样本重建完整3D环境。<br>
◆ 组合真实住宅平面图与MP3D、HM3DSem的房间级语义和障碍地图，低成本生成大规模多样化语义地图数据。<br>
◆ 房间间缩放改变平面图结构，提升平面图级布局多样性。<br>
◆ 房间内缩放按房间类别匹配不同房间地图，填充同一固定平面图以增加房间组合多样性。<br>
◆ VisRC通过射线投射将组合地图转为部分观测，并显式考虑视场、感知范围和遮挡。<br>
生成192,000张语义地图、24,000个平面图和12,794处房产；在HM3D达64.3% SR/34.8% SPL，MP3D达43.1% SR/16.8% SPL，且不改变预测架构，并验证地图质量、语义分割误差和实机部署。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38620">HIGS: Hierarchical Implicit Grids for Joint Geometric and Semantic Scene Understanding</a><p>本文提出HIGS，一种面向联合几何与语义场景理解的分层隐式网格表示，核心是用多分辨率子图和统一查询解码机制同时支持几何与语义特征。<br>
◆ 采用多分辨率重叠子图分解与分层局部优化，使大规模场景的隐式表示具备可扩展计算能力。<br>
◆ 设计统一查询与解码流程，将可学习地图特征转换为几何和语义输出，训练与推理机制一致。<br>
◆ 引入特征编码器预测初始分层网格特征，显著减少子图特征从头优化所需时间。<br>
◆ 在隐式特征空间内对齐并融合子图，避免解码最终输出，从而加速估计漂移校正。<br>
◆ 将几何特征与视觉语言潜特征嵌入地图，支持SDF构建和开放词汇物体定位，提升计算内存效率并保持估计精度。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37602">When to Adapt: Multi-Signal Domain Shift Detection for Efficient Training-Free Adaptation in Open-Vocabulary Segmentation</a><p>针对开放词汇分割在真实机器人长期任务中易受域偏移影响、逐帧自适应开销大的问题，论文提出一种面向无训练持续测试时自适应的多信号域偏移检测方法。<br>
◆ 融合视觉变化、适配器失配和语义漂移三类互补信号，更全面地判断域偏移。<br>
◆ 利用连续帧的时间一致性监测域偏移，仅在确有需要时触发自适应，避免逐帧调整。<br>
◆ 将按需触发机制用于开放词汇分割的无训练自适应，在保持精度的同时显著减少适配次数。<br>
论文在涵盖室内外环境及真实机器人数据的基准上验证了有效性，提升了长期真实部署的实用性与可行性。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37419">Towards Spatial Perception for Heterogeneous Robot Collaboration in Subterranean Mining Environments</a><p>论文提出PERSEPHONE任务中连接Explorer与Inspector异构机器人的机载感知流水线，解决单一平台难以兼顾长距离移动与高精度传感的问题。<br>
◆ 构建Explorer建图并生成3D场景图、Inspector据此规划近距离检查视点的异构协作感知闭环。<br>
◆ 采用零样本视觉语言语义分割，直接从自然语言提示检测矿床，降低对目标域标注的依赖。<br>
◆ 设计从原始检测到可执行检查目标的几何抽象，涵盖逐视图包围盒生成、跨视图合并、平面拟合和多边形提取。<br>
◆ 在地下测试设施和活跃菱镁矿中针对铁脉与菱镁矿化完成现场验证，表明其在感知退化条件下有效。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34719">ExcavaTwin: Training-Free Geometry-Guided Semantic Elevation Mapping for Autonomous Excavation</a><p>ExcavaTwin提出一种无需挖掘专用训练、纯视觉且几何引导的语义高程建图框架，用于自主挖掘中联合表达地形几何与任务相关语义。<br>
◆利用冻结视觉模型从多视图RGB图像中重建场景几何并获取语义观测，避免依赖挖掘场景的专门训练。<br>
◆从重建结果中推导地形与非地形几何支撑，以几何先验约束非结构化环境中的语义判断。<br>
◆设计几何约束的多视图语义融合机制，抑制不合理预测并恢复不完整语义观测。<br>
◆将融合后的几何—语义状态投影为任务导向的语义高程图，实现面向挖掘任务的空间表征。<br>
在公开数据集和真实挖掘场景中验证了可靠的几何与语义感知，真实系统平均更新间隔约1.4秒，动态修改区域平均高程误差为12.74厘米，较大误差主要出现在快速地形变化和机器运动引起的瞬态视觉扰动中。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33432">TC-ADA: One-Shot Active Domain Adaptation for Semantic Segmentation</a> · <a href="https://github.com/ywher/TC-ADA">代码</a><p>本文研究语义分割中标签高效的主动域适应，提出实用的单轮图像级设定：一次性选取并密集标注固定目标子集，随后连续适配。为此提出TC-ADA，将整图主动采集与目标校准适配进行联合设计。<br>
◆ 采用单轮图像级主动选择，避免传统多轮采集、标注和重训练流程。<br>
◆ 第一阶段融合视觉基础模型的视觉表示与固定无监督域适应模型的语义预测，在无目标标注下选择兼具代表性和信息量的目标图像。<br>
◆ 第二阶段联合利用有标注源数据、有标注目标数据和剩余无标注目标数据，并在目标标签有限时校准源域与目标域监督。<br>
在五个合成到真实及真实到真实驾驶迁移中，TC-ADA持续优于代表性主动域适应基线。<br>
仅用23至46张标注目标图像（Mapillary为140张），其mIoU与目标域全监督仅差1.9个百分点。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33230">AevaScenes: An FMCW LiDAR Dataset and Benchmark for Long-Range Perception</a><p>◆ 本文提出AevaScenes，一个面向长距离感知的FMCW LiDAR数据集与基准。<br>
◆ 数据集包含575个序列、5.75万帧、超800万个3D框，覆盖16类检测目标和24类逐点语义，由六台商用FMCW LiDAR和六台4K相机在八个湾区城市采集，含237个夜间序列，标注延伸至400米。<br>
◆ 基准定义3D目标检测、场景流估计和语义分割三项任务，其中检测与场景流按三个距离区间评估至400米，并提供公开评测服务器。<br>
◆ 研究发现逐点径向Doppler速度为长距离感知提供关键运动线索，使远距离车辆和行人检测AP最高提升2倍，低延迟单帧设置下尤为显著。<br>
◆ 研究还表明Doppler测量在所有距离区间显著提升场景流精度，并已公开数据集与基准以推动后续研究。</p></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2609.32405">Toward On-Chip Training of Spiking Neural Networks for Dense Event-Based Vision</a><p>提出DELL，将局部学习扩展到事件相机密集视觉预测，用块级局部密集监督替代全局梯度传播，并采用全脉冲U形架构。<br>
◆ 设计可学习、空间结构化的局部头，在每个块按合适分辨率监督并保留块内时间动态。<br>
◆ 用块级解耦训练降低BPTT内存需求，块分离起到正则化作用而非约束。<br>
◆ 以可学习局部头替代DECOLLE固定随机读出，适配密集回归并恢复其性能损失。<br>
在DSEC光流上训练峰值内存较端到端BPTT降低39.6%，精度提升至1.670 px（端到端1.941 px），且所有光流指标优于端到端。<br>
在语义分割上缩小大部分差距但仍落后端到端数mIoU；骨干仅2.3M参数，较最强SNN基线少24倍，仍具竞争力。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28360">Privacy-Preserving Semantic Segmentation from High-Resolution Depth and Ultra-Low-Resolution RGB</a><p>本文针对移动机器人摄像头隐私风险，提出高分辨率深度与超低分辨率RGB相结合的非对称隐私保护感知设定，在保留密集几何的同时限制细粒度外观，从源头降低视觉隐私暴露。<br>
◆ 提出HR深度与ULR RGB的非对称传感范式，在几何可用性与隐私保护之间取得平衡。<br>
◆ 设计HR几何引导的联合2D框架，同时进行语义导向RGB重建和RGB-D分割，缓解模态信息失衡。<br>
◆ 构建端到端2D到3D分割流程，整合2D语义特征以提升场景级3D理解一致性。<br>
◆ 通过隐私可恢复性分析、跨数据集零样本迁移和真机object-goal navigation验证隐私、泛化与实用性。<br>
在ScanNet上，该方法取得隐私保护方法中最佳2D和3D分割性能，并最强零样本迁移至SUN RGB-D与SceneNN。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26408">SparseNav: Instruction-conditioned Sparse Semantic Perception for Training-Free Vision-Language Navigation</a><p>SparseNav提出一种免训练、指令条件下的稀疏语义感知框架，用于视觉语言导航，遵循“少即是多”原则。它仅持续维护轻量级几何BEV地图和稀疏地标记忆，并按需获取语义，避免无关对象累积带来的计算浪费和表示干扰。<br>
◆ 通过指令管理器跟踪导航进度并识别当前活跃的地标查询，实现以子指令决定什么值得定位。<br>
◆ 采用指令条件感知机制，仅在查询地标可见且其度量位置能影响下一步决策时，才调用开放词汇分割。<br>
◆ 地标记忆支持VLM在混合前沿与局部方向路点候选中进行选择，无需额外训练。<br>
在R2R-CE和RxR-CE Val-Unseen上分别达到42.8%和40.7%成功率，并成功部署于Unitree Go2四足机器人，在无预建地图的多种室内环境中验证有效。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.25290">Impact of Data Compression on Downstream AI Tasks: A Study using Teleoperated Driving over 5G</a><p>本文研究5G远程驾驶中传感器数据压缩对边缘或云端下游AI任务性能的影响。作者以目标识别和语义分割为例，覆盖视频、LiDAR单模态及视频加LiDAR多模态，分析压缩对AI性能的作用。结果显示，有损压缩通常降低AI任务性能，且敏感度因数据源类型和压缩程度而异，并可为多模态视觉任务找到经验最优权衡点。<br>
◆ 系统量化传感器压缩对远程驾驶下游AI任务的影响，连接通信约束与安全告警。<br>
◆ 联合比较视频、LiDAR及多模态数据，揭示不同数据源对压缩的差异化敏感度。<br>
◆ 为多模态视觉任务识别出压缩率与AI性能的经验最优权衡点，支撑远程驾驶压缩策略。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23673">Which Terrain Is Better? Preference Learning with VLM Prototypes for Off-Road Traversability Ranking</a><p>论文将越野可通行性从语义类别或freespace置信度转为视觉可通行性排序，用区域比较监督偏好方向。<br>
◆ 提出TravPro，把标准标注转化为有序区域对，并在冻结视觉语言模型的patch token上训练小型读出器。<br>
◆ 将VLM token一次性聚类为固定原型库，让读出器为每个原型学习偏好分数。<br>
◆ 以读出器为教师，把稀疏比较生成密集偏好伪标签，并蒸馏到RGB学生，同时学习非地面掩码排除障碍和背景。<br>
在五个未见域上，TravPro平均成对准确率达0.915，最强基线为0.783，能产生对表面条件敏感而按类赋值无法表达的排序。<br>
同一VLM和同一监督若仅用提示或当作密集目标并不能得到该排序，关键在如何使用。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21716">AgenticSwarm: Semantic Perception and Adaptive Task Allocation for Heterogeneous Multi-UAV Missions</a><p>AgenticSwarm提出面向异构多无人机任务的智能体框架，将语义感知、约束任务分配与自适应执行统一起来。<br>
◆它用智能体解析航拍图像和自然语言指令，构建连接感知对象、区域、任务需求、能力约束与任务依赖的落地任务表示。<br>
◆它在分配前纳入障碍感知路径可行性、能耗和保护返航要求，实现受约束的可行任务分配。<br>
◆它在无人机故障、电池退化或任务变更时，从当前系统状态重建剩余任务，同时保留已完成工作和侦察进度。<br>
◆它采用SAM3感知管线，相比Grounding DINO+SAM2.1，类感知召回提高25.2个百分点，语义标签准确率提高29.5个百分点，并在五个Gazebo环境和室内真实环境验证。<br>
消融显示，残差任务重规划使平均重复工作从0%升至61.7%，事件后恢复时间增加58.6%。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.19542">PerSeM: Persistent Semantic Memory for Long-Horizon Open-Vocabulary UAV Mapping</a><p>PerSeM是一种免训练的持久语义记忆框架，面向长时程开放词汇无人机建图，旨在解决逐帧语义预测在重复观测和视角变化下的时序不一致问题。<br>
◆将逐帧开放词汇语义观测关联到持久世界空间体素，并通过多数投票构建世界一致的语义记忆。<br>
◆提出历史保留空间细化、信任感知回放与上下文引导验证，对不确定记忆进行保守精炼，避免错误固化。<br>
◆在Forest和UAVScenes上，持久3D记忆相较逐帧预测显著提升语义正确性与时序稳定性。<br>
◆作为强持久记忆基线，PerSeM在全部五个UAVScenes序列上仍取得一致额外提升，且无需重训练或额外神经网络推理。<br>
◆独立区域分析显示，增益集中于语义困难且时序不稳定区域，说明保守精炼对不确定记忆尤其有效。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.22353">PAANI : On Device Visual Evidence Fusion and Explainable Guidance for River Robot Simulation</a><p>PAANI提出面向资源受限河流机器人的端侧感知到引导架构，在Arduino UNO Q上融合YOLO11n检测与MobileNetV3 Small分割，并输出可检查建议。<br>
◆用有界跟踪和显式走廊策略融合水面标签、接受检测、紧迫性与掩膜不确定性，让每条建议暴露其证据和策略原因。<br>
◆通过ROS 2把本地AI管线接入独立Gazebo船、定位与控制测试台，形成可复用仿真验证闭环。<br>
◆在10000张WaterScenes和1127张MaSTr1325上训练，FP32 ONNX仅14.817 MB，检测mAP约0.737至0.739，分割mIoU 0.9750。<br>
◆五分钟UNO Q录制显示端到端延迟中位467.8 ms、95分位580.3 ms，并诊断黑输入误分类和采样率不匹配。<br>
结果表明该工作提供了可检查、可复用的边缘机器人基础，但模型精度与板载执行尚不等于已验证的水上避碰能力。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19216">4D Radar Perception Algorithms for Autonomous Driving: A Review</a><p>本文系统综述面向自动驾驶的4D毫米波雷达感知算法，按感知任务与算法演进梳理领域发展。<br>
◆ 提出以任务演进为主线，从信号处理、目标检测延伸到语义分割、运动估计、占据预测和动态场景重建。<br>
◆ 系统比较仅雷达学习、多模态融合、跨模态监督与知识蒸馏三类范式。<br>
◆ 重点分析高度、多普勒测量和雷达物理先验在不同感知任务中的利用方式。<br>
◆ 汇总现有数据集的任务覆盖、输入数据、标注与评估协议，明确各方向的经验支撑。<br>
◆ 给出从稀疏目标感知走向动态空间理解的任务导向视角，并总结挑战与未来方向。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12826">CoralscapesV2: Panoptic and Fine-Grained Visual Scene Understanding in Coral Reefs</a><p>CoralscapesV2是面向珊瑚礁通用视觉场景理解的数据集扩展，旨在支持大规模生态监测与保护。该数据集扩大了规模、范围和标签完整性与质量，并将语义分割类别从39类扩展到95个细粒度类别。<br>
◆ 将珊瑚礁语义分割类别从39类扩展到95个细粒度视觉类别。<br>
◆ 提供约6.5万条鱼类实例掩码标注，并借助视频确保标注完整性，揭示仅用静态图像标注鱼类不足。<br>
◆ 构建首个珊瑚礁全景分割数据集，覆盖多种野外场景，形成具挑战性的语义与实例分割基准。<br>
它推动珊瑚礁通用全景分割，可用于底栖覆盖制图、鱼类行为与鱼礁互动自动量化理解，助力珊瑚礁监测规模化。</p></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.09881">CLFTv2: Efficient Camera-LiDAR Fusion for Semantic Segmentation via Hierarchical Feature Pyramids</a><p>CLFTv2提出一种面向自动驾驶语义分割的高效相机-LiDAR分层融合框架，旨在提升弱势道路使用者召回并缓解类别不平衡。<br>
◆ 以Swin多尺度编码器替代全局ViT注意力，利用移位窗口注意力在多尺度上提取几何线索。<br>
◆ 采用轻量FPN式残差解码器，在2D透视域进行逐尺度残差融合，避免查询匹配解码器的高计算开销。<br>
◆ 通过模态隔离研究指出，ViT全局感受野仅在LiDAR返回密集时带来更强融合增益。<br>
在ZOD、Waymo等三个驾驶数据集上，CLFTv2-Large于ZOD达53.5% mIoU，行人IoU由35.5%升至44.9%，Waymo达61.7% mIoU；相比基于Swin的Mask2Former适配，所需GFLOPs约少29%，吞吐量高2.2倍且总体精度相当。<br>
这些结果表明，分层局部注意力融合是实时车载感知中替代全局注意力和查询式解码器的可扩展高效方案，代码已公开。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03970">Automated Weld Seam Recognition and 3D Mapping for Robotic Post Processing Using Photogrammetry and Semantic Segmentation</a><p>该论文提出一种面向机器人后处理作业的焊缝自动识别与三维映射视觉流程，核心贡献在于将语义分割与摄影测量技术结合，实现大型工件焊缝的近似定位，为后续高精度测量提供高效预处理阶段。其方法通过多视角图像采集、像素级焊缝分割、摄影测量三维重建以及焊缝标签向模型投影，完成从二维图像到三维空间的焊缝映射。<br>
◆提出将低成本的摄影测量作为高成本激光扫描的前置环节，显著减少扫描数据量与整体采集时间。<br>
◆采用语义分割网络直接从二维图像提取焊缝区域，避免了对完整三维点云做无关处理。<br>
◆实现了焊缝识别结果与三维重建模型的自动对齐，无需额外配准步骤。<br>
◆该流程针对大型工件设计，有效解决全表面高精度扫描效率低、数据冗余大的工程难题。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.13232">What Does the Encoder Actually Decide? A Controlled Comparison of Vision Backbones on Joint Tree Segmentation and Stereo Depth</a><p>论文在固定数据集、解码器、损失、训练计划和评估的前提下，仅替换视觉编码器，用单编码器硬参数共享网络联合完成树木语义分割与立体深度估计，量化编码器选择对细薄植被任务的影响。<br>
◆ 提出控制变量式骨干横向比较，覆盖CNN、Transformer、混合、MLP-mixer、状态空间模型等约2500万参数预算架构，并从零训练。<br>
◆ 设计联合分割与立体深度的共享评估协议，深度仅在树像素评价，分割用边界F1和背景IoU抑制“全标为树”的捷径。<br>
◆ 发现最强编码器多为卷积和混合架构，而非纯Transformer，多个普通ViT从零训练会显著崩溃。<br>
◆ 发现参数量不能预测质量，小模型可超过大两个数量级的模型，且分割与深度排名强一致，说明两任务无冲突。<br>
◆ 揭示K/N编码器退化为全树分割，该失败被边界F1暴露却被区域IoU掩盖。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02861">Towards Trustworthy Autonomous Robots: An Explainable AI-Based Decision Framework</a><p>该论文针对深度学习驱动的自主机器人面临的可审计性挑战，提出了TRACE（透明推理可信执行架构）决策框架，旨在确保每一个自主行为都能通过文档化的因果链条回溯到传感器证据。框架将决策过程组织为四个可审计层级：语义感知、信念推理、动作合成与执行验证，形成端到端可追溯链路。<br>
◆ 提出四层可审计决策架构TRACE，将感知、推理、规划与执行各环节均纳入因果链记录，实现从传感器输入到动作输出的全程证据贯通。<br>
◆ 设计模型无关的集成方案，可兼容CNN、Transformer等学习式感知模块，在保留决策级可审计性的同时不牺牲模型灵活性。<br>
◆ 首次系统定义三项可量化审计指标——证据可追溯性、决策可重构性与时序连续性，弥补了LIME等事后归因方法缺乏决策级重建所需产物结构的不足。<br>
◆ 在仓储机器人导航场景的500个仿真决策周期中，框架在三项指标上分别达到98.6%、99.0%和98.1%，并满足欧盟AI法案对高风险系统透明性的合规要求，为安全关键自主系统的可解释AI提供了实用路径。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02830">Toward Robust LiDAR Semantic Segmentation for Real-World Deployment: Evaluation under Coarse Labels, Adverse Conditions, and Domain Shifts</a><p>这篇论文针对LiDAR语义分割在真实场景部署中的可靠性问题,提出了一个结构化的评估协议,旨在系统衡量模型的部署就绪度。该协议从三个互补维度展开评估:与自动驾驶安全优先级对齐的粗粒度标签评估、八种LiDAR退化扰动下的鲁棒性测试,以及跨数据集的域泛化能力,并结合嵌入式Jetson AGX Orin平台的推理速度进行综合考量。<br>
◆ 提出了统一的三维度评估协议,涵盖安全语义标签粒度、传感器退化鲁棒性和跨域泛化能力,弥补了现有评估仅关注干净单一域基准的不足。<br>
◆ 设计了八种LiDAR损坏类型,模拟大气、几何和传感器退化等真实世界条件。<br>
◆ 在嵌入式Jetson AGX Orin平台上直接测量推理速度,反映实际部署约束。<br>
研究发现,细粒度基准排名并不总是反映安全相关性能,所有方法在扰动下均出现显著退化且鲁棒性呈现架构依赖性,当前域泛化能力仍不足以支持可靠部署,暴露了基准性能与部署就绪度之间的具体差距,为更贴合实际的LiDAR语义分割评估提供了参考协议。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.05521">Situation Awareness for Intelligent Data Distribution in Connected Vehicles</a> · <a href="https://github.com/akshaynarla/DySi_Select">代码</a><p>本论文针对车载传感器视野受限及遮挡导致感知质量下降的问题，提出一种基于鸟瞰图的车载交通情境识别概念，用于智能数据分发。通过结合目标检测与语义分割理解车辆周围环境，再利用Cam2BEV投影网络和情境识别神经网络构成的情境识别模块，判断当前交通场景。研究在CARLA模拟器上利用内置RGB相机和语义分割相机进行了验证，并在Cityscapes和nuScenes真实城市驾驶数据集上检验了模块的可移植性。结果表明，该情境识别方法能依据当前交通态势优先处理相关数据，从而实现高效的传感器数据管理。其核心创新在于将鸟瞰图投影变换与神经网络结合用于交通情境分类，而非简单的目标级感知。<br>
◆ 提出将Cam2BEV投影网络与情境识别网络串联，直接从多视角图像生成统一鸟瞰情境表示，提升对复杂道路上下文的语义理解。<br>
◆ 设计分层处理流程：先做目标检测和语义分割获取局部细节，再通过投影变换获得全局空间关系，最终输出可指导数据选择的情境类别。<br>
◆ 跨仿真与实际数据集验证了情境识别模块的领域可迁移性，证明其具备面向真实车联网部署的潜力。<br>
◆ 开创性将“情境感知”与“数据分发决策”关联，为按需式V2X通信减少冗余传输提供了新思路。</p></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29315">SGE: Semantically-Guided Exploration for Unstructured Environments via Image-Space Waypoint Sampling</a><p>SGE提出了一种面向地面车辆在非结构化环境中探索的模块化框架,其核心创新在于将像素级语义分割深度融合到基于采样的路径点选择与滚动时域路径优化中。该方法直接在图像空间评估候选探索目标,通过综合考虑地形可通行性、障碍物距离、感兴趣目标及深度探索奖励的语义感知效用函数,实现超越传统纯几何方法的探索决策。<br>
◆ 在图像空间直接进行语义感知的候选路点效用评估,集成可通行性、障碍接近度、目标语义与深度探索奖励<br>
◆ 采样路点投影到三维后通过实时旅行商问题(TSP)排序,实现滚动时域目标选择<br>
◆ 引入临时禁忌区域机制处理导航失败,以及基于图的回溯策略实现已探索区域的高效重定位<br>
◆ 支持语义任务偏好引导,这是纯几何方法无法实现的能力<br>
框架在标准化仿真基准上与前沿探索规划器对比表现出竞争力,并通过室内校园建筑、石灰岩矿和煤矿等多平台真实实验验证了跨场景的鲁棒性与适应性。</p></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29003">RoSe-SLAM: Robust Semantic-Aware Gaussian Splatting SLAM from Dynamic Monocular Videos</a><p>RoSe-SLAM针对动态非结构化环境中传统SLAM因静态假设导致的精度退化问题，提出了一种基于高斯泼溅的鲁棒语义感知单目SLAM系统，利用2D基础模型的语义特征实现对未标定单目输入的整体语义理解，从而在动态场景下实现精确的相机跟踪与高质量几何重建。系统将丰富的语义特征蒸馏到高斯场中，有效识别动态干扰物并实现语义感知的多视角一致性。<br>
◆提出空间-时间运动掩码生成模块，同时支持长期运动监测与短期瞬态动态捕捉，实现动态物体与静态背景的鲁棒有效解耦。<br>
◆设计遮挡感知的关键帧选择机制，以遮挡程度作为关键帧筛选的度量标准，提升全局束调整的效率与鲁棒性。<br>
◆引入多视角语义一致性模块，结合几何运动线索与语义先验，动态过滤不可靠观测，重建准确的静态场景几何结构。<br>
在TUM、Bonn和Wild-Mocap等动态基准数据集上的大量实验表明，该方法在长时动态室内环境中的轨迹估计与静态场景建图性能均优于现有动态RGB SLAM基线方法。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25642">EgoNav: Bridging Learned Waypoints and Geometry-Aware Local Control for Robust Indoor Navigation</a><p>EgoNav是面向室内机器人图像目标导航的层次化系统，旨在解决学习型路标预测器可能违反几何约束或偏离全局路径的难题。该系统通过语义分割生成可通行区域的候选路径点，并从几何安全性、方向一致性以及对学习先验的忠实度三个维度对其进行评分筛选，从而获得既保留导航直觉又满足物理可行性的精细化路标。在执行层面，本文提出了一种自适应局部路径规划器，能够根据路标精炼的结果动态调整规划参数，使机器人在狭窄空间中也能安全通行。<br>
核心创新点如下：<br>
◆ 提出层次化路标精炼框架，将学习型路标预测与基于几何约束的候选筛选相结合，有效缓解预测器输出违反物理约束的问题。<br>
◆ 设计多准则评分机制，从可通行区域语义分割中生成候选点，并综合几何安全、方向一致性和先验忠实度进行选择。<br>
◆ 引入自适应局部路径规划器，根据路标精炼结果动态调节规划参数，提升系统在复杂狭窄环境中的鲁棒性。<br>
◆ 在Habitat仿真平台和真实人形机器人上均验证了方法在成功率和路径效率方面优于现有基线。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23290">Spotter: Efficient Urban Visual Localization via Geo-Referenced Facade Landmarks in GPS-Degraded Environments</a><p>Spotter是一个针对城市GPS信号退化环境下的视觉定位框架，利用建筑立面作为可靠的全局地理参考，同时保留在可用时融合GPS信号的能力。<br>
◆ 离线阶段通过语义分割立面并结合多视角立体重深度与地图数据，从Google街景全景图构建紧凑的度量数据库<br>
◆ 运行时采用级联检索与几何验证流水线，实现细粒度全局相机定位的实时匹配<br>
◆ 发布了在巴塞罗那多个区域使用可穿戴智能眼镜采集的行人序列数据集作为基准<br>
◆ 在该数据集上，Spotter性能优于基于视觉里程计的基线方法，定位精度达到当前最优地图匹配方法的水平，同时帧率显著更高，整体框架适合边缘设备实时部署。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22679">Contextrast++: Robust Multi-Scale Contextual Contrastive Learning for Semantic Segmentation</a><p>Contextrast++是一种用于语义分割的鲁棒对比学习方法，旨在同时解决多尺度上下文建模与长尾分布两大难题。该方法由上下文对比学习（CCL）和边界感知负样本（BANE）采样两大核心组件构成。<br>
◆ 提出自适应融合模块，动态平衡局部与全局特征集成，增强上下文感知表征能力<br>
◆ 设计像素到锚点（PA）损失与锚点到锚点（AA）损失，前者利用多尺度融合特征改善表征学习，后者借助存储类别平衡代表性锚点的内存库，有效缓解长尾分布问题<br>
◆ 提出边界感知负样本（BANE）采样策略，从易误分类的边界区域选取困难负样本，细化分割细节<br>
在多个公开数据集上的广泛实验表明，Contextrast++显著优于现有基于对比学习的先进方法，且在推理阶段不引入额外计算开销。</p></td></tr>
<tr><td>2026.08.23</td><td><a href="https://arxiv.org/pdf/2608.28665">Understanding Temporal Semantic Stability in Open-Vocabulary UAV Perception through Metric 3D Fusion</a><p>无人机开放词汇分割在连续观测中常出现时间语义不一致问题。本文通过度量三维融合将逐帧预测关联到持久世界空间位置，系统研究开放词汇无人机感知中的时间语义稳定性。<br>
◆ 提出基于体素的评估框架，联合刻画最终语义一致性、语义信念漂移(SBD)、观测持久性(OP)及语义不确定性四个维度。<br>
◆ 强调观测持久性作为长时程语义可靠性评估的关键调节变量，揭示仅依赖聚合世界空间一致性指标会高估真实稳定性。<br>
实验在UAVid-3D数据集上验证，发现显著帧间语义闪烁现象，且结论在多种分割骨干网络、体素分辨率、几何关联与时间采样密度下保持一致。持续性分层分析表明，反复观测的体素暴露出更大语义分歧，而信念漂移随证据累积而下降。研究表明语义一致性必须与观测支持联合解读，才能准确反映长时程感知可靠性。</p></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21276">The Coastline as a Structural Constraint: Harnessing Scene Geometry for Autonomous Surface Vessel Localization</a><p>本文针对GPS拒止环境下自主水面船的定位问题，提出了两套互补的定位框架，充分挖掘海岸线与水面几何结构作为全局参考信息源的潜力。第一个框架基于LiDAR观测，通过水面几何估计船体的横滚、俯仰和升沉运动，并直接将岸线观测与卫星海岸线地图配准以恢复全局位置和航向。第二个框架仅依赖被动图像，利用语义分割检测岸线与地平线，从单目图像中推断岸线距离，并将短期局部子地图与卫星海岸线地图配准，在分层因子图中进行融合。<br>
◆创新点一：提出利用水面与岸线双重几何作为结构约束，实现LiDAR下姿态与全局位姿的联合估计。<br>
◆创新点二：设计仅依赖单目相机的海岸定位流程，通过几何推理从图像恢复岸线距离并构建局部子地图。<br>
◆创新点三：构建分层因子图融合机制，将岸线观测与卫星海岸线地图进行全局配准，有效抑制长期漂移。<br>
◆创新点四：验证了零样本基础模型在不同海岸环境中提取岸线观测的可靠性。在三个真实海岸数据集上的实验表明，LiDAR流程持续优于基线方法，单目架构保持有界长期漂移，证明海岸几何是GPS拒止下海上定位的可靠全局参考信息源。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16264">Cyclops: LiDAR as a Camera That Dreams in Color</a><p>论文提出Cyclops框架,通过将稀疏非重复扫描LiDAR强度数据转化为RGB视频,实现无需相机的全天候感知任务,有效弥合了LiDAR数据与RGB视觉模型之间的模态鸿沟,在低光和高动态范围场景中显著优于传统相机方案。<br>
◆利用冻结的预训练稠化模块,将稀疏LiDAR强度投影转化为密集表示,作为几何信息丰富的源条件输入。<br>
◆在潜空间采用Latent Bridge Matching (LBM)与学习的速度场,经少量ODE积分步骤即可将密集强度潜变量映射至目标RGB分布,大幅提升推理效率。<br>
◆通过时序注意力层注入先验帧上下文信息,有效缓解生成视频中的帧间闪烁现象。<br>
◆将速度场建模为可微终端奖励优化的策略,沿ODE轨迹进行反向传播以增强终端帧的生成保真度。<br>
◆在语义分割、车道检测和点云着色等多项任务上,所合成RGB使标准RGB感知模型在多种光照条件下均显著超越LiDAR基线与传统相机表现。</p></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.13095">Semantic Radiance Fields as Simulators for Spatial Reasoning in Real-World Scenes</a><p>这篇论文提出将语义辐射场（SRF）作为空间推理智能体的模拟器，以弥合合成模拟器语义真值精确但失真、现实重建模拟器外观真实但缺乏语义标注的鸿沟。研究人员通过将预训练视觉模型的二维语义分割提升到三维辐射场中，构建出一种能够同时编码几何、外观与类别语义的统一表征。<br>
◆ 创新点一：利用预训练模型的二维语义分割结果反投影到三维辐射场，实现几何、外观与语义信息的端到端联合编码。<br>
◆ 创新点二：SRF在单一表征内同时支持新视角合成、语义查询和自由空间占据查询，无需依赖多个独立模块。<br>
◆ 创新点三：仅需带位姿的RGB图像即可重建真实场景，使模拟器在保持真实外观的同时获得准确的逐类语义真值。<br>
◆ 创新点四：以果园苹果采摘任务为例，演示SRF可同时为物理引擎提供相机渲染、语义标注和占据空间信息。<br>
该方法为训练和评估空间推理模型提供了一种高效、可扩展的真实环境生成方案，在具身智能与三维场景理解领域具有重要应用价值。</p></td></tr>
<tr><td>2026.08.07</td><td><a href="https://arxiv.org/pdf/2608.07079">LifelongCrossNav: Persistent 3D Semantic Memory for Cross-Floor Multi-Object Navigation</a> · <a href="https://flageval-baai.github.io/LifelongCrossNavPage">代码</a><p>本文提出LifelongCrossNav框架,首次将持续性3D语义记忆与跨楼层导航统一用于序列多目标ObjectNav任务,解决了传统方法将二者分开处理的问题。<br>
◆核心创新是构建了共享的稀疏3D语义体素记忆,增量累积几何结构、可通行性状态和视觉语言特征,使后续目标查询可复用已有场景信息而无需重建地图。<br>
◆针对跨楼层导航提出支撑感知的3D可通行性映射、楼梯专用感知及方向感知的楼梯穿越机制,实现稳定的多楼层探索。<br>
◆设计了统一导航策略,协同处理同楼层前沿探索、实时与历史兴趣点检索、楼梯导航与目标物体接近等多种行为。<br>
◆同时发布HM3D-MFMON基准,包含必须完成至少一次楼层切换才能完成全部子任务的子集,专门评估跨楼层序列导航能力。实验表明该方法在多楼层场景中显著优于平面持续语义地图基线。</p></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.04425">SSC: A Verifiable Structured Representation for Bimanual Manipulation Labelling</a><p>本文提出了一种用于双手操作标注的可验证结构化表示方法SSC（Structured Subtask Chain），旨在解决长时序操作任务中子任务标注的可读性与自动验证之间的矛盾。SSC将演示分解为一系列结构化子任务模板（SST）条目，每个条目包含核心动作成分（主语、谓语、宾语）、灵活的修饰条件、独立的基座运动字段以及后置状态场景图。<br>
◆ 创新点一：设计了兼顾自然语言可读性与机器可验证性的状态转移表示格式，弥补了纯语言描述难以验证与刚性模板过度切分之间的空白。<br>
◆ 创新点二：构建了基于视觉-语言模型的三项辅助功能，包括将SST渲染为自然语言、依据四条状态转移规则检查链条逻辑一致性、以及通过查询级联补全未指定字段。<br>
◆ 创新点三：在BEHAVIOR-1K基准上实例化完整流程，完成50个任务、3条演示、2357个动作单元的标注，并系统评估了13个主流VLM作为验证器的性能，同时报告了标注异常情况，推动了该领域标注质量评估的发展。</p></td></tr>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2608.00284">Hybrid Attention Estimation Pipeline for Adaptive HRI Using an Expressive Robotic Head</a><p>本文提出一种基于InMoov仿生机器人头部的混合视觉注意力估计管道，应用于人机交互中的自适应行为调控。该方法将快速几何感知层与基于视觉语言模型的语义感知层解耦并行：几何层提供高频人脸和头部姿态信息用于时间节奏控制，语义层仅输入第一人称图像即可输出注视机器人、使用手机或注意力分散等上下文标签。两层信号通过有限状态机融合，实现激活、等待、交互恢复和返回休眠等自适应交互策略。实验在10名参与者40次试验中验证，系统能够可靠启动交互，并在自适应干扰条件下表现出稳定的暂停行为，同时两层输出信息互为补充且非冗余。<br>
◆创新点一：提出几何与语义解耦的双层混合注意力估计架构，二者输出互补且不冗余。<br>
◆创新点二：将视觉语言模型作为独立语义感知模块，无需定制训练即可识别多类注意力上下文。<br>
◆创新点三：通过有限状态机将注意力信号映射为可解释的自适应人机交互调控策略。</p></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.28623">PAC-MAN: Perception-Aware CBF-RL for Whole-Body Safety in Humanoid Dodgeball</a><p>核心贡献：论文提出PAC-MAN框架，将控制屏障函数（CBF）安全约束与真实部署场景的机载感知相结合，用于人形机器人的全身躲避球任务，弥合了训练时特权状态与部署时机载视觉之间的差距。<br>
◆ 提出感知感知的CBF-RL框架，使策略仅依靠头戴相机的分割深度图像即可完成躲避，验证了固定机载相机的充足性。<br>
◆ 设计联合CBF与连杆CBF两种安全结构，并系统分析感知可观测性对屏障效能的影响，发现联合CBF在球状态精确时最优，而在固定相机下性能下降。<br>
◆ 引入对抗运动先验正则化，生成自然且具备规避反射的全身动作，并通过任意连杆接触基准进行严格评估。<br>
◆ 零样本将轻量级Link-CBF策略部署到Unitree G1真实机器人，在95%的投球中成功躲避，并能通过语义分割区分不同球类，展示了实际鲁棒性。</p></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.26165">DVPSFormer: Efficient Online Depth-aware Video Panoptic Segmentation for Autonomous Driving</a> · <a href="https://royyang0714.github.io/DVPSFormer">代码</a><p>这篇论文提出了DVPSFormer，一种面向自动驾驶的在线深度感知视频全景分割统一架构，旨在解决现有方法计算开销大、依赖多阶段流水线或离线跟踪、难以满足实时决策需求的问题。<br>
◆ 提出显式场景离散化（ESD）机制，利用分割查询表征前景与背景区域，并结合离散到连续（D2C）深度头在单次前向传播中解码度量深度，紧密耦合语义与几何学习并显著降低延迟。<br>
◆ 提出在线多数投票（OMV）机制，利用时序一致性在实例跟踪过程中精化分类结果。<br>
◆ 在Cityscapes-DVPS和SemKITTI-DVPS基准上取得新的最优性能，提供了一种简洁高效的在线机器人感知方案。</p></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.14675">An Intelligent-Cloud Edge Multimodal Interaction System for Robots</a><p>本文针对复杂环境下机器人人机交互面临的挑战，提出了一种云-边端多模态交互系统框架。该框架将增强型YOLO手势检测器与协同工作的大语言模型(LLM)和视觉语言模型(VLM)智能体相结合，在云端完成手势检测、场景理解、多模态融合与动作规划，而边缘端TonyPi机器人负责数据采集、通信与动作执行。系统在公开手势数据集和自建数据集上分别取得了98.9%和95.0%的精确率，并在30名参与者评估中获得3.69/5的平均满意度，验证了整体方案的可行性。<br>
本文的核心创新点如下：<br>
◆ 提出YOLO-DC手势检测器，在颈部网络引入卷积块注意力模块(CBAM)以增强特征判别能力，同时将边界框回归损失替换为DIoU损失，提升了对小目标或部分遮挡手势的定位精度。<br>
◆ 构建云-边端协同的多模态交互架构，将LLM与VLM智能体进行功能分工与协调，实现了手势检测、场景理解与任务规划的高效融合，有效缓解了机器人机载算力受限的问题。<br>
◆ 设计面向真实机器人平台的端到端交互流程，并通过单动作、复合动作及视觉依赖任务的分层评估，系统性地验证了框架在不同复杂度任务下的鲁棒性与实用性。</p></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.16012">DPNeXt: A Lightweight Multi-Scale Feature Fusion Framework for Efficient ViT-Based Multi-Task Dense Prediction</a> · <a href="https://github.com/kangjehun/DPNeXt">代码</a><p>本文针对机器人感知系统中多任务密集预测(语义分割与深度估计)的解码瓶颈,提出轻量化框架DPNeXt,在多个基准上取得领先性能并显著降低参数量。<br>
◆ 提出DPNeXt解码器,采用双路深度可分离倒置瓶颈结构,实现以融合为中心的解码与独立任务模块化,高效利用冻结的视觉基础模型特征。<br>
◆ 设计多任务边界引导(MTBG)策略,通过对称的边界聚焦监督缓解任务间负迁移,无需额外标注或推理开销即可增强几何一致性。<br>
实验表明,DPNeXt-S在Cityscapes上超越此前最优多任务模型,DPNeXt-B在NYUv2上同时取得最佳分割与深度估计结果。<br>
相比标准DPT,DPNeXt-S可训练参数量减少78.6%,并在资源受限的笔记本硬件上实现最快的推理速度。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13624">From Language to Navigation Goals: A Vision-Language Approach for Semantic Navigation of Mobile Robots Using RGB-D Perception</a><p>本文提出了一种基于自然语言驱动的移动机器人语义导航框架，核心目标是将用户的口头指令转化为可执行的目标位置并自主导航至目标处。系统采用模块化的ROS 2架构，将语言理解、RGB-D视觉感知和Nav2导航栈有机结合，通过配置话题和服务即可跨平台部署。给定如&quot;去邮箱&quot;这类自然语言指令后，框架首先识别所引用的目标物体，再利用深度相机估计其空间位置，最终生成导航目标并执行。<br>
◆创新点在于将大语言模型语义解析与实时RGB-D视觉定位深度融合，实现了从自由文本到物理空间动作的端到端映射。<br>
◆第二个创新点体现在框架的高度模块化与可移植性，仅需话题配置即可适配TurtleBot3 Waffle和Unitree Go2等异构平台。<br>
◆第三个创新点是系统不仅支持直接命令，还能理解上下文请求并生成自然语言反馈，为非专家用户提供了直观的人机交互范式。实验在仿真和真实环境中均验证了系统的可行性与鲁棒性。</p></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.12065">Enabling 24-hour Agricultural Robotics: Unsupervised Day-to-Night Cross-Modal Image Translation for Nighttime Visual Navigation</a> · <a href="https://github.com/mamorobel/AgriNight">代码</a><p>本论文针对农业机器人夜间视觉导航中标注数据稀缺的问题，提出了一套完整的解决方案。研究的核心是无监督的昼夜跨模态图像翻译框架，能够将白天的RGB植物行图像转换为近红外夜间图像，从而复用白天标注训练夜间感知模型。该方法通过集成预训练的CLIP模型来保持翻译过程中的语义一致性，并引入可见性掩码以适应近红外照明在夜间的有限有效范围。<br>
◆ 提出无需像素级监督的白天到夜间无监督跨模态图像翻译框架，实现白天语义标签直接复用训练夜间感知模型。<br>
◆ 引入预训练CLIP模型，在图像翻译过程中保持语义一致性，确保关键作物和行间结构不丢失。<br>
◆ 设计可见性掩码机制，专门处理近红外照明在夜间场景中有效范围有限的问题。<br>
◆ 发布AgriNight数据集，包含428张白天和549张夜间图像及其像素级语义标注，成为首个夜间农业视觉导航基准。<br>
◆ 开展真实机器人的夜间自主导航实验，验证了所提方法在下游语义分割和实际部署中的有效性。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.05122">Green for Go, Red for No: Visual Grounding via Semantic Segmentation for VLA Navigation Policies</a><p>本文针对视觉-语言-动作(VLA)导航模型易受感知干扰和场景歧义影响的问题,首次对视觉接地方法在VLA导航策略中的效果进行了实证评估。研究提出了一种基于语义分割的实时接地方法,利用SegFormer将可通行区域标记为绿色、不可通行区域标记为红色,并考察了仅观测分割和观测-目标联合增强两种变体。在OmniVLA与Grand Tour数据集上的实验表明,视觉接地使最远路点的平均误差降低27%至44%,且指令越长改善越显著,但对图像目标几乎无提升。归一化误差分析揭示,接地主要起到轨迹长度正则化的作用,可使预测路径长度缩短30%,但并未提升单位距离内的推理能力。<br>
◆首次系统评估视觉接地对VLA导航策略的提升效果。<br>
◆提出基于SegFormer的实时语义分割接地方法,通过绿/红颜色编码直观区分可通行区域。<br>
◆设计观测分割与观测-目标联合增强两种接地变体,实现即插即用且无需模型重训练。<br>
◆发现接地作为轨迹长度正则化器,通过缩短预测路径而非改进逐点推理来降低导航误差。<br>
◆揭示该方法在分布外指令场景下存在局限,无法弥补训练信号的缺失。</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03553">iVISION-2DCD: A Long-Term Change Detection Dataset for Large-Scale Outdoor Construction Monitoring</a><p>本文针对建筑工地自动化监测中二维变化检测缺乏公开基准的难题,提出了大规模合成数据集iVISION-2DCD。该数据集基于稠密LiDAR点云生成,提供照片级真实感图像和精确变化标注,系统性定义了视点鲁棒的2DCD任务。<br>
◆ 利用合成数据生成方法规避无人机在建筑工地作业的安全限制与视角受限问题,实现大规模数据制备<br>
◆ 提出新颖的视图合成技术,有效解决双时相对齐和视点多样性等核心挑战<br>
◆ 设计半自动语义分割与变化标签生成流程,在保证标注精度的同时保留真实世界的困难样本<br>
基准评估实验表明,当前最先进的2DCD算法在该数据集上仍面临显著挑战,为计算机视觉和机器人社区提供了新的研究方向。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.00978">Privacy-Preserving Depth-Only Open-Vocabulary 3D Semantic Segmentation Via Uncertainty-Guided Test-Time Optimization</a><p>本文针对隐私保护场景下深度图三维语义分割的开放词汇识别难题，提出了一种无需额外训练的不确定性引导测试时优化框架UTTO。现有的开放词汇三维语义分割方法大多依赖RGB图像提供语义线索，容易泄露隐私敏感的视觉信息，而仅使用深度几何又因缺乏外观线索导致语义预测不确定、可靠性差。UTTO的核心思想是将模型预测的不确定性转化为引导信号，自动识别出不可靠的语义响应区域，并结合基础模型提供的语义先验进行正则化优化，从而在测试阶段持续提升分割质量。<br>
◆ 提出隐私保护条件下深度图驱动的开放词汇三维语义分割新任务设定，摆脱对RGB图像的依赖。<br>
◆ 设计不确定性引导机制，将预测不确定性转化为识别不可靠语义响应的有效信号。<br>
◆ 引入基础模型语义先验对不可靠区域进行正则化精炼，无需额外训练即可优化分割结果。<br>
◆ 在ScanNet20、ScanNet40和ScanNet200等多个基准上一致超越代表性基线方法。</p></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.27317">OctoSense: Self-Supervised Learning for Multimodal Robot Perception</a><p>本文提出OctoSense，一个面向机器人多模态感知的开源传感器平台和自监督学习框架。其核心是构建了集成立体RGB、事件相机、LiDAR、热成像、IMU、RTK-GPS及本体感知（汽车CAN总线和四足机器人关节角度）的异构传感器套件，并发布了59小时跨昼夜、多场景的时间同步数据集，特别包含传感器严重退化的情况。<br>
◆ 提出多模态自监督学习框架，采用&quot;晚期融合&quot;掩码自编码器架构，通过模态专用分词器处理不同传感器在时空特性、频率、延迟和噪声上的差异。<br>
◆ 设计模态专用token缓存机制，可在推理时实时处理新到来的异构测量数据，显著提升流式推理效率。<br>
◆ 推理速度极快，在NVIDIA 5090上仅需6.68毫秒，在Orin NX上也只需112毫秒。<br>
◆ 在光流、深度估计、语义分割、自运动（平移、旋转、转向角）等任务上优于现有纯图像基础模型。<br>
◆ 在夜间及传感器退化场景下仍能保持鲁棒预测能力，展现了多模态融合的实用价值。</p></td></tr>
</tbody>
</table>

</details>

[2026-12](#m-2026-12) · [2026-11](#m-2026-11) · [2026-10](#m-2026-10) · [2026-09](#m-2026-09) · [2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06)

<h2 id="m-2026-12">2026-12 · 4 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 4 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06159">RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model</a><p>本文提出RoboMo，一个条件驱动的全身运动生成与控制框架，旨在从高层任务指令实现自主稳定的类人机器人全身运动，减少对预规划轨迹或遥操作的依赖。<br>
◆采用模态特定表示分别提取文本语义与音乐分层时序特征，并以其引导潜在空间条件扩散模型去噪生成潜在运动序列。<br>
◆设计运动掩码机制统一条件运动生成与运动预测，从而支持长时程全身运动生成。<br>
◆提出语义分解与上下文条件运动预测，将长文本指令拆分为局部语义段，并生成具有平滑过渡的连续运动段。<br>
◆构建由运动跟踪策略引导的可微机器人世界模型，对生成运动进行动力学rollout，并将跟踪误差反传以把运动分布优化至动态可行区域。<br>
文本驱动运动与音乐驱动舞蹈实验验证了方法能生成多样、长时程全身运动，仿真和真机结果进一步表明物理反馈优化提升了生成运动的物理可执行性。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03469">Efficient Multi-View 3D Perception by Dynamic Layer Selection (DLS3D)</a><p>针对多视角3D感知中ViT主干计算量大、现有token选择仍保留全部层的问题，论文提出DLS3D。<br>
◆ 通过分析ViT各层特征表示，揭示显著层间冗余，将效率优化从token级扩展到层选择级。<br>
◆ 提出相似性感知的动态层选择方法，在推理时按任务相关性选择层，减少激活参数与计算量。<br>
在3D目标检测中，DLS3D在三种方法上降低激活参数34%至42%、GFLOPs 9%至22%、推理延迟19%至22%，性能与SOTA token选择方法相当。<br>
在BEV语义分割中，它降低激活参数27%、推理延迟24%，mIoU保持相当。<br>
总体而言，该方法无需改变现有架构即可加速多视角3D感知，为高效部署提供了新思路。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02676">Investigating the Robustness of Multi-Model Driving Perception to a Joint Physical Patch</a><p>本文提出并演示一种面向多任务驾驶感知的物理对抗贴片系统，证明单个可打印路面伪影能同时破坏光流、单目深度估计和语义分割。作者在扩散模型潜空间优化贴片，使其外观自然可打印并保持跨任务对抗效果，同时用机器人小车实时展示三类模型输出与同步感知失效。<br>
◆ 提出单一物理贴片跨任务联合攻击多模型感知流水线。<br>
◆ 利用扩散模型潜空间优化兼顾视觉合理性与可打印性。<br>
◆ 构建实时机器人演示验证光流、深度和分割同步失效。<br>
◆ 强调从多任务系统层面而非孤立模型评估物理对抗鲁棒性。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02243">What and Where: Side-Decoupled Language-Image Pre-Training</a><p>论文针对CLIP式视觉编码器在物理世界中语义与空间能力相互牵制的问题，提出受生物视觉“what/where”分离通路启发的SdLIP视觉基础模型。<br>
◆ 在单一编码器内将视觉表示解耦为完整patch tokens与少量可学习composer tokens，避免语义和空间信息在同一token中相互挤占。<br>
◆ 让composer tokens与patch tokens交互，并通过图文对上的captioning监督与语言对齐，承担语义“what”表示。<br>
◆ 保留patch tokens并通过与预训练SSL backbone进行空间对齐，维持空间“where”信息。<br>
该方法在深度估计和语义分割上超过DINOv3，在通用VQA上匹配SigLIP2，并取得最佳整体空间智能且显著提升机器人智能。<br>
这些结果表明，在一个编码器内将“what”和“where”解耦到互补token集合，是面向物理智能增强视觉表示的有效路径。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06159">RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model</a><details><summary>摘要</summary>本文提出RoboMo，一个条件驱动的全身运动生成与控制框架，旨在从高层任务指令实现自主稳定的类人机器人全身运动，减少对预规划轨迹或遥操作的依赖。<br>
◆采用模态特定表示分别提取文本语义与音乐分层时序特征，并以其引导潜在空间条件扩散模型去噪生成潜在运动序列。<br>
◆设计运动掩码机制统一条件运动生成与运动预测，从而支持长时程全身运动生成。<br>
◆提出语义分解与上下文条件运动预测，将长文本指令拆分为局部语义段，并生成具有平滑过渡的连续运动段。<br>
◆构建由运动跟踪策略引导的可微机器人世界模型，对生成运动进行动力学rollout，并将跟踪误差反传以把运动分布优化至动态可行区域。<br>
文本驱动运动与音乐驱动舞蹈实验验证了方法能生成多样、长时程全身运动，仿真和真机结果进一步表明物理反馈优化提升了生成运动的物理可执行性。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03469">Efficient Multi-View 3D Perception by Dynamic Layer Selection (DLS3D)</a><details><summary>摘要</summary>针对多视角3D感知中ViT主干计算量大、现有token选择仍保留全部层的问题，论文提出DLS3D。<br>
◆ 通过分析ViT各层特征表示，揭示显著层间冗余，将效率优化从token级扩展到层选择级。<br>
◆ 提出相似性感知的动态层选择方法，在推理时按任务相关性选择层，减少激活参数与计算量。<br>
在3D目标检测中，DLS3D在三种方法上降低激活参数34%至42%、GFLOPs 9%至22%、推理延迟19%至22%，性能与SOTA token选择方法相当。<br>
在BEV语义分割中，它降低激活参数27%、推理延迟24%，mIoU保持相当。<br>
总体而言，该方法无需改变现有架构即可加速多视角3D感知，为高效部署提供了新思路。</details></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02676">Investigating the Robustness of Multi-Model Driving Perception to a Joint Physical Patch</a><details><summary>摘要</summary>本文提出并演示一种面向多任务驾驶感知的物理对抗贴片系统，证明单个可打印路面伪影能同时破坏光流、单目深度估计和语义分割。作者在扩散模型潜空间优化贴片，使其外观自然可打印并保持跨任务对抗效果，同时用机器人小车实时展示三类模型输出与同步感知失效。<br>
◆ 提出单一物理贴片跨任务联合攻击多模型感知流水线。<br>
◆ 利用扩散模型潜空间优化兼顾视觉合理性与可打印性。<br>
◆ 构建实时机器人演示验证光流、深度和分割同步失效。<br>
◆ 强调从多任务系统层面而非孤立模型评估物理对抗鲁棒性。</details></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02243">What and Where: Side-Decoupled Language-Image Pre-Training</a><details><summary>摘要</summary>论文针对CLIP式视觉编码器在物理世界中语义与空间能力相互牵制的问题，提出受生物视觉“what/where”分离通路启发的SdLIP视觉基础模型。<br>
◆ 在单一编码器内将视觉表示解耦为完整patch tokens与少量可学习composer tokens，避免语义和空间信息在同一token中相互挤占。<br>
◆ 让composer tokens与patch tokens交互，并通过图文对上的captioning监督与语言对齐，承担语义“what”表示。<br>
◆ 保留patch tokens并通过与预训练SSL backbone进行空间对齐，维持空间“where”信息。<br>
该方法在深度估计和语义分割上超过DINOv3，在通用VQA上匹配SigLIP2，并取得最佳整体空间智能且显著提升机器人智能。<br>
这些结果表明，在一个编码器内将“what”和“where”解耦到互补token集合，是面向物理智能增强视觉表示的有效路径。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-11">2026-11 · 11 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 11 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.40163">Filtering Framework for Aircraft Localization During Taxiing Using Semantic Segmentation</a><p>本文提出面向机场滑行阶段的视觉定位端到端框架，将语义分割与贝叶斯滤波结合，为不依赖卫星导航的备份定位提供概率化绝对位置估计和校准不确定性。<br>
◆ 创新性地先用主成分分析压缩高维分割掩码，再送入滤波器，降低维度并保留关键信息。<br>
◆ 采用事后多元Student-t分布迁移对位置估计进行概率校准，使报告的不确定性更可靠。<br>
◆ 发布首个公开的基于视觉的机场场面定位数据集，包含1万对静态图像-掩码和120条轨迹。<br>
◆ 在60条模拟测试轨迹上取得中位横向误差0.07米、纵向误差1.95米和期望校准误差0.045，验证了精度与校准性能。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38897">TriLICT: Native LiDAR Image and Camera Fusion for Robust Semantic Segmentation</a><p>论文提出TriLICT，一种面向鲁棒语义分割的原生LiDAR图像与相机融合框架。<br>
◆创新性地系统探索原生多通道LiDAR图像与RGB图像的融合语义分割，突破传统3D点云到2D图像投影的局限。<br>
◆提出TriLICT双流Transformer架构，通过并行编码器分别处理三通道LiDAR图像和相机RGB输入，实现有效的密集预测融合。<br>
◆系统训练并评估不同模态组合及昼夜场景，验证LiDAR主动感知在夜间RGB退化时具有显著互补优势。<br>
◆构建并公开一个同步RGB与多通道LiDAR图像的标注语义分割数据集，促进多模态感知研究。<br>
实验表明，在ViT-Base/16骨干下夜间mIoU由52.6%提升至74.0%，白天性能与RGB基线相当。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.38219">Perception Modules Meet End-to-End Driving</a><p>本文提出一种连接模块化与端到端自动驾驶的方法，将感知模块作为训练阶段的教师，把视觉骨干网络token压缩为紧凑且面向驾驶的表示，从而在不增加推理时感知模块的情况下提升端到端驾驶模型。<br>
其核心机制是利用感知监督蒸馏驾驶相关视觉信息，并保持方法对驾驶模型骨干的通用性。<br>
◆ 语义分割引导：采用门控自编码器从图像patch token中去除与驾驶无关的背景成分。<br>
◆ 目标检测引导：将检测对象和规划轨迹相似的场景级register token在表示空间中拉近。<br>
作者在ViT和ResNet-34六种端到端模型上验证方法有效性，NAVSIM实验显示所有模型一致提升，如DrivoR提升1.4 EPDMS、DiffusionDrive提升1.0 EPDMS。<br>
同时，该方法推理开销极小，说明感知教师可在训练期增强端到端模型而无需部署时额外感知计算。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.38061">CoHiD: Confidence-Aware Hyperbolic Image-to-LiDAR Distillation for LiDAR Representation Learning</a><p>CoHiD提出一种面向LiDAR表征学习的置信度感知双曲图像到LiDAR蒸馏框架，在不依赖密集3D标注的情况下，将预训练视觉基础模型的语义知识迁移到LiDAR表征中。<br>
◆ 创新性地将跨模态特征嵌入单位Poincaré球的双曲空间，并以双曲径向距离作为置信度代理，从而突出信息量高的教师信号、抑制不确定监督。<br>
◆ 设计像素到点、超像素到超点以及全局对齐三种互补尺度的蒸馏，实现细粒度、区域级和场景级语义知识的选择性结构化迁移。<br>
◆ 通过超像素到超点对齐降低对单点对应误差的敏感性，增强跨模态语义一致性与蒸馏鲁棒性。<br>
在五个大规模自动驾驶基准设置上的实验表明，CoHiD提升了下游LiDAR语义分割性能，并在数据损坏和跨域偏移下表现出更强鲁棒性。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34020">Ask to Land: Learning a Mask-Conditioned Open-Vocabulary Landing Policy via Differentiable Physics</a><p>本文提出Ask to Land，一种掩码条件框架，使四旋翼能根据自然语言描述降落到静态或随机运动的各类平台。<br>
◆ 将冻结的开放词汇感知前端YOLO-World与MobileSAM同可微物理学习控制策略集成，实现语言提示到闭环降落的端到端衔接。<br>
◆ 以实时、任务无关的语义分割掩码作为策略输入，不依赖文本嵌入或类别标签，无需目标特定微调即可选择并降落到提示目标。<br>
◆ 利用BPTT优化控制策略，并设计兼顾视觉对齐、高度自适应下降速度和稳定控制的奖励函数。<br>
◆ 策略在下降过程中持续跟踪动态目标运动，支持随机移动平台的闭环着陆。<br>
真实世界部署验证了方法对多种用户指定静态与移动物体的有效着陆能力。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.33498">A 3D Simulator for Passive SPAD Imaging</a><p>本文提出面向被动SPAD成像的3D仿真管线，可生成带相机运动与语义标签的真实光子探测数据，为低光感知模型提供合成训练来源。<br>
◆ 将可控场景几何与运动同传感器观测模型耦合，显式建模光子散粒噪声、暗计数和空间串扰。<br>
◆ 通过标定光子计数比较和三项下游任务的零样本仿真到真实迁移，验证仿真管线的有效性。<br>
◆ 仅用合成SPAD数据训练的分类器在低于2 lux真实低光记录上无需微调即达高精度；仅用仿真相机扫掠训练的模型在0.5和5.0 lux、20度和30度真实旋转估计中平均绝对旋转误差小于1度；合成稠密标签训练的语义分割模型可直接用于真实低光记录。<br>
该模拟器因此为真实SPAD感知提供了实用的带标注训练数据来源。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24840">Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving</a> · <a href="https://github.com/binayksingh/does-action-matter">代码</a><p>论文核心贡献是提出并检验动作条件语义预测是否真正依赖动作，而非仅评估预测精度与规划性能。作者比较特征级与输入级动作条件模型和无动作输入的相同模型，用测试时动作干预和分割指标量化动作依赖性，并在合成环境、Cityscapes、BDD100K及跨车辆平台上验证。实验表明执行动作带来的mIoU提升有限，而错误动作会显著降低性能甚至低于无动作模型；真实数据上特征级条件比输入级条件更依赖动作约1.6倍，说明精度增益不能代表动作依赖强度。<br>
◆提出以测试时动作干预衡量动作条件世界模型依赖性的评估框架。<br>
◆系统比较特征级与输入级动作条件方式，并揭示真实数据与合成环境中的依赖差异。<br>
◆发现预测精度与动作依赖强度解耦，为自动驾驶世界模型评估提供新准则。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24579">ALIVE: Bring Foundation Features to Life with Events</a><p>论文提出ALIVE，一种基于事件的方法，在两次图像观测之间增量更新视觉基础模型特征，避免反复运行昂贵的图像编码器。<br>
◆ 利用后续事件对冻结DINOv3编码器提取的多层锚点图像特征进行传输与校正，实现基础模型特征的持续刷新。<br>
◆ 设计轻量级特征更新器，仅用合成数据端到端训练，无需下游任务监督，并可零适配直接迁移到真实事件流。<br>
◆ 在检测、语义分割和深度估计等五个任务-数据集设置中，ALIVE在所有指标上均优于所有评估的基于事件方法。<br>
在DSEC上，当锚点帧已过时200ms，ALIVE使检测提升30.9 mAP、分割提升11.6 mIoU、深度AbsRel改善15.9%。<br>
相比图像重编码，ALIVE减少82.4% FLOPs并将延迟降低2.5倍。</p></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.14025">HiPFuse: Real-Time LiDAR Semantic Segmentation for Robotic Perception on Edge Devices</a> · <a href="https://github.com/haiyang2022/HiPFuse">代码</a><p>本文提出HiPFuse，一种面向边缘设备机器人实时感知的点-BEV融合LiDAR语义分割框架，在单帧扫描中兼顾点级细节与二维空间上下文。<br>
◆ 设计跨水平尺度的点与高度划分BEV特征交换机制，减少BEV列内不同标签表面混合。<br>
◆ 采用固定高度分配保留独立垂直聚合组，并用同一3D单元目标对初始BEV特征进行辅助监督。<br>
◆ 引入双尺度BEV上下文模块，从更粗网格获取更广空间上下文。<br>
在SemanticKITTI和MCD上分别达到63.7%和62.5% mIoU，Jetson AGX Orin上达14.2和22.4 FPS，超过10 Hz扫描率，并验证室内适用性。<br>
仅替换固定机器人系统中的基线语义前端，即可使两个室外序列ATE RMSE平均降低10.6%，SemanticKITTI闭环召回提升8.7个百分点，语义地图道路标注更连续。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.10182">ATLAS: A Multi-Procedure Benchmark and Context-Aware Model for Surgical Anatomy Segmentation</a> · <a href="https://github.com/TimJaspers0801/ATLAS">代码</a><p>本文针对微创手术解剖识别受限于小型单术式数据集和自然场景分割方法的问题，提出跨术式数据集与上下文感知视频分割模型。<br>
◆ 构建ATLAS-120k数据集：含100段手术视频、121,018帧、14种腹腔镜与机器人辅助术式及41类，标注流程融合人工标注、跟踪传播和外科医生审核。<br>
◆ 提出ATLAS模型：基于域内基础模型嵌入，加入术式与手术阶段上下文查询，并用帧间查询传播形成短期记忆。<br>
实验表明ATLAS在分割精度和时序一致性上优于自然图像及域内基础模型，ViT-L达Dice 0.70且76.2 FPS实时；消融验证上下文查询提升精度、查询传播提升时序一致性。<br>
它还能零样本在CholecSeg8k上匹配专用模型，并在AutoLaparo阶段识别上优于SurgeNet初始化，相关权重、标注和工具已开源。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05569">Role-based Effectiveness of an Epistemic Uncertainty Estimate in Training Models for Semantic Segmentation of 3D LiDAR Point Clouds</a><p>本文系统研究认知不确定性估计在3D LiDAR点云语义分割训练中的多重作用，而不仅将其用于提升精度。<br>
◆首次将显式建模的认知不确定性同时作为额外输入特征和逐样本置信权重引入分割训练，比较其不同角色效果。<br>
◆在四个跨机载与移动采集的大规模LiDAR基准上，采用空间不相交训练测试划分，并对比PointNet++、RandLA-Net及其不确定性增强版本进行统一评估。<br>
◆实验表明不确定性感知建模可提升平均IoU，并恢复基线完全漏判的少数类。<br>
◆在一半配置中，该方法还改善了预测误差与估计不确定性之间的对齐，以Patch Accuracy versus Patch Uncertainty衡量。<br>
总体贡献是揭示不确定性可作为分割流程中的多角色信息，而不仅是精度提升装置。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.40163">Filtering Framework for Aircraft Localization During Taxiing Using Semantic Segmentation</a><details><summary>摘要</summary>本文提出面向机场滑行阶段的视觉定位端到端框架，将语义分割与贝叶斯滤波结合，为不依赖卫星导航的备份定位提供概率化绝对位置估计和校准不确定性。<br>
◆ 创新性地先用主成分分析压缩高维分割掩码，再送入滤波器，降低维度并保留关键信息。<br>
◆ 采用事后多元Student-t分布迁移对位置估计进行概率校准，使报告的不确定性更可靠。<br>
◆ 发布首个公开的基于视觉的机场场面定位数据集，包含1万对静态图像-掩码和120条轨迹。<br>
◆ 在60条模拟测试轨迹上取得中位横向误差0.07米、纵向误差1.95米和期望校准误差0.045，验证了精度与校准性能。</details></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38897">TriLICT: Native LiDAR Image and Camera Fusion for Robust Semantic Segmentation</a><details><summary>摘要</summary>论文提出TriLICT，一种面向鲁棒语义分割的原生LiDAR图像与相机融合框架。<br>
◆创新性地系统探索原生多通道LiDAR图像与RGB图像的融合语义分割，突破传统3D点云到2D图像投影的局限。<br>
◆提出TriLICT双流Transformer架构，通过并行编码器分别处理三通道LiDAR图像和相机RGB输入，实现有效的密集预测融合。<br>
◆系统训练并评估不同模态组合及昼夜场景，验证LiDAR主动感知在夜间RGB退化时具有显著互补优势。<br>
◆构建并公开一个同步RGB与多通道LiDAR图像的标注语义分割数据集，促进多模态感知研究。<br>
实验表明，在ViT-Base/16骨干下夜间mIoU由52.6%提升至74.0%，白天性能与RGB基线相当。</details></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.38219">Perception Modules Meet End-to-End Driving</a><details><summary>摘要</summary>本文提出一种连接模块化与端到端自动驾驶的方法，将感知模块作为训练阶段的教师，把视觉骨干网络token压缩为紧凑且面向驾驶的表示，从而在不增加推理时感知模块的情况下提升端到端驾驶模型。<br>
其核心机制是利用感知监督蒸馏驾驶相关视觉信息，并保持方法对驾驶模型骨干的通用性。<br>
◆ 语义分割引导：采用门控自编码器从图像patch token中去除与驾驶无关的背景成分。<br>
◆ 目标检测引导：将检测对象和规划轨迹相似的场景级register token在表示空间中拉近。<br>
作者在ViT和ResNet-34六种端到端模型上验证方法有效性，NAVSIM实验显示所有模型一致提升，如DrivoR提升1.4 EPDMS、DiffusionDrive提升1.0 EPDMS。<br>
同时，该方法推理开销极小，说明感知教师可在训练期增强端到端模型而无需部署时额外感知计算。</details></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.38061">CoHiD: Confidence-Aware Hyperbolic Image-to-LiDAR Distillation for LiDAR Representation Learning</a><details><summary>摘要</summary>CoHiD提出一种面向LiDAR表征学习的置信度感知双曲图像到LiDAR蒸馏框架，在不依赖密集3D标注的情况下，将预训练视觉基础模型的语义知识迁移到LiDAR表征中。<br>
◆ 创新性地将跨模态特征嵌入单位Poincaré球的双曲空间，并以双曲径向距离作为置信度代理，从而突出信息量高的教师信号、抑制不确定监督。<br>
◆ 设计像素到点、超像素到超点以及全局对齐三种互补尺度的蒸馏，实现细粒度、区域级和场景级语义知识的选择性结构化迁移。<br>
◆ 通过超像素到超点对齐降低对单点对应误差的敏感性，增强跨模态语义一致性与蒸馏鲁棒性。<br>
在五个大规模自动驾驶基准设置上的实验表明，CoHiD提升了下游LiDAR语义分割性能，并在数据损坏和跨域偏移下表现出更强鲁棒性。</details></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34020">Ask to Land: Learning a Mask-Conditioned Open-Vocabulary Landing Policy via Differentiable Physics</a><details><summary>摘要</summary>本文提出Ask to Land，一种掩码条件框架，使四旋翼能根据自然语言描述降落到静态或随机运动的各类平台。<br>
◆ 将冻结的开放词汇感知前端YOLO-World与MobileSAM同可微物理学习控制策略集成，实现语言提示到闭环降落的端到端衔接。<br>
◆ 以实时、任务无关的语义分割掩码作为策略输入，不依赖文本嵌入或类别标签，无需目标特定微调即可选择并降落到提示目标。<br>
◆ 利用BPTT优化控制策略，并设计兼顾视觉对齐、高度自适应下降速度和稳定控制的奖励函数。<br>
◆ 策略在下降过程中持续跟踪动态目标运动，支持随机移动平台的闭环着陆。<br>
真实世界部署验证了方法对多种用户指定静态与移动物体的有效着陆能力。</details></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.33498">A 3D Simulator for Passive SPAD Imaging</a><details><summary>摘要</summary>本文提出面向被动SPAD成像的3D仿真管线，可生成带相机运动与语义标签的真实光子探测数据，为低光感知模型提供合成训练来源。<br>
◆ 将可控场景几何与运动同传感器观测模型耦合，显式建模光子散粒噪声、暗计数和空间串扰。<br>
◆ 通过标定光子计数比较和三项下游任务的零样本仿真到真实迁移，验证仿真管线的有效性。<br>
◆ 仅用合成SPAD数据训练的分类器在低于2 lux真实低光记录上无需微调即达高精度；仅用仿真相机扫掠训练的模型在0.5和5.0 lux、20度和30度真实旋转估计中平均绝对旋转误差小于1度；合成稠密标签训练的语义分割模型可直接用于真实低光记录。<br>
该模拟器因此为真实SPAD感知提供了实用的带标注训练数据来源。</details></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24840">Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving</a> · <a href="https://github.com/binayksingh/does-action-matter">代码</a><details><summary>摘要</summary>论文核心贡献是提出并检验动作条件语义预测是否真正依赖动作，而非仅评估预测精度与规划性能。作者比较特征级与输入级动作条件模型和无动作输入的相同模型，用测试时动作干预和分割指标量化动作依赖性，并在合成环境、Cityscapes、BDD100K及跨车辆平台上验证。实验表明执行动作带来的mIoU提升有限，而错误动作会显著降低性能甚至低于无动作模型；真实数据上特征级条件比输入级条件更依赖动作约1.6倍，说明精度增益不能代表动作依赖强度。<br>
◆提出以测试时动作干预衡量动作条件世界模型依赖性的评估框架。<br>
◆系统比较特征级与输入级动作条件方式，并揭示真实数据与合成环境中的依赖差异。<br>
◆发现预测精度与动作依赖强度解耦，为自动驾驶世界模型评估提供新准则。</details></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24579">ALIVE: Bring Foundation Features to Life with Events</a><details><summary>摘要</summary>论文提出ALIVE，一种基于事件的方法，在两次图像观测之间增量更新视觉基础模型特征，避免反复运行昂贵的图像编码器。<br>
◆ 利用后续事件对冻结DINOv3编码器提取的多层锚点图像特征进行传输与校正，实现基础模型特征的持续刷新。<br>
◆ 设计轻量级特征更新器，仅用合成数据端到端训练，无需下游任务监督，并可零适配直接迁移到真实事件流。<br>
◆ 在检测、语义分割和深度估计等五个任务-数据集设置中，ALIVE在所有指标上均优于所有评估的基于事件方法。<br>
在DSEC上，当锚点帧已过时200ms，ALIVE使检测提升30.9 mAP、分割提升11.6 mIoU、深度AbsRel改善15.9%。<br>
相比图像重编码，ALIVE减少82.4% FLOPs并将延迟降低2.5倍。</details></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.14025">HiPFuse: Real-Time LiDAR Semantic Segmentation for Robotic Perception on Edge Devices</a> · <a href="https://github.com/haiyang2022/HiPFuse">代码</a><details><summary>摘要</summary>本文提出HiPFuse，一种面向边缘设备机器人实时感知的点-BEV融合LiDAR语义分割框架，在单帧扫描中兼顾点级细节与二维空间上下文。<br>
◆ 设计跨水平尺度的点与高度划分BEV特征交换机制，减少BEV列内不同标签表面混合。<br>
◆ 采用固定高度分配保留独立垂直聚合组，并用同一3D单元目标对初始BEV特征进行辅助监督。<br>
◆ 引入双尺度BEV上下文模块，从更粗网格获取更广空间上下文。<br>
在SemanticKITTI和MCD上分别达到63.7%和62.5% mIoU，Jetson AGX Orin上达14.2和22.4 FPS，超过10 Hz扫描率，并验证室内适用性。<br>
仅替换固定机器人系统中的基线语义前端，即可使两个室外序列ATE RMSE平均降低10.6%，SemanticKITTI闭环召回提升8.7个百分点，语义地图道路标注更连续。</details></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.10182">ATLAS: A Multi-Procedure Benchmark and Context-Aware Model for Surgical Anatomy Segmentation</a> · <a href="https://github.com/TimJaspers0801/ATLAS">代码</a><details><summary>摘要</summary>本文针对微创手术解剖识别受限于小型单术式数据集和自然场景分割方法的问题，提出跨术式数据集与上下文感知视频分割模型。<br>
◆ 构建ATLAS-120k数据集：含100段手术视频、121,018帧、14种腹腔镜与机器人辅助术式及41类，标注流程融合人工标注、跟踪传播和外科医生审核。<br>
◆ 提出ATLAS模型：基于域内基础模型嵌入，加入术式与手术阶段上下文查询，并用帧间查询传播形成短期记忆。<br>
实验表明ATLAS在分割精度和时序一致性上优于自然图像及域内基础模型，ViT-L达Dice 0.70且76.2 FPS实时；消融验证上下文查询提升精度、查询传播提升时序一致性。<br>
它还能零样本在CholecSeg8k上匹配专用模型，并在AutoLaparo阶段识别上优于SurgeNet初始化，相关权重、标注和工具已开源。</details></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05569">Role-based Effectiveness of an Epistemic Uncertainty Estimate in Training Models for Semantic Segmentation of 3D LiDAR Point Clouds</a><details><summary>摘要</summary>本文系统研究认知不确定性估计在3D LiDAR点云语义分割训练中的多重作用，而不仅将其用于提升精度。<br>
◆首次将显式建模的认知不确定性同时作为额外输入特征和逐样本置信权重引入分割训练，比较其不同角色效果。<br>
◆在四个跨机载与移动采集的大规模LiDAR基准上，采用空间不相交训练测试划分，并对比PointNet++、RandLA-Net及其不确定性增强版本进行统一评估。<br>
◆实验表明不确定性感知建模可提升平均IoU，并恢复基线完全漏判的少数类。<br>
◆在一半配置中，该方法还改善了预测误差与估计不确定性之间的对齐，以Patch Accuracy versus Patch Uncertainty衡量。<br>
总体贡献是揭示不确定性可作为分割流程中的多角色信息，而不仅是精度提升装置。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-10">2026-10 · 12 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 12 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39848">LiDAR-SHIELD: A Fully Dockerized Adversarial Robustness Assessment Framework for LiDAR-Based 3D Perception Models</a> · <a href="https://github.com/alexandrosgk/LiDAR-shield">代码</a><p>LiDAR-SHIELD是面向LiDAR 3D感知模型的全Docker化统一对抗鲁棒性评估框架，用于部署前系统压力测试。<br>
◆ 它逆转传统流程，不把目标模型装入工具包，而通过/info、/forward、/gradient三个轻量HTTP端点暴露任意模型。<br>
◆ 新模型或数据集接入仅需一个加载函数或适配器，显著降低模型特定集成与环境重建成本。<br>
◆ 同一引擎-服务协议同时支持3D语义分割和3D目标检测，并可覆盖异构LiDAR骨干。<br>
◆ 集成任务感知的先进攻击：分割用PGD和Square Attack，检测用点扰动、点移除、点注入和LiDAttack。<br>
◆ 全Docker化统一碎片化攻击实现，提升可复现性与部署便利性，并系统暴露角落案例和漏洞，代码已开源。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.22225">Safe and Fuel-Efficient Motion Planning for Lunar Propulsive Drones</a><p>本文提出面向月球推进无人机的自主运动规划框架，通过视觉引导最优控制在指定航点间完成安全且省燃料的跳跃。<br>
◆ 统一融合全局航点规划、抛物线跳跃最优控制与自主改向着陆，兼顾任务连续性与安全性。<br>
◆ 构建面向月面航拍图像的定制语义分割模型，用于识别障碍并评估候选着陆点安全性。<br>
◆ 提出快速计算可达地形的方法，以判断航点或着陆点是否安全可达。<br>
◆ 采用模型预测控制鲁棒跟踪跳跃轨迹，引导无人机飞向安全着陆点并降低跟踪误差。<br>
在高保真月球仿真中，该框架生成了安全、省燃料且可快速低误差跟踪的跳跃轨迹。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31186">RaSFNet: Ray-aligned and Scan-aware Fusion Network for LiDAR Semantic Segmentation</a><p>针对投影式LiDAR语义分割中多点聚合遮蔽几何差异、跨扫描区域空间关系建模不足及点-投影特征交互易混淆不同距离信息的问题，论文提出融合点云几何与LiDAR扫描特性的RaSFNet。<br>
◆ 提出射线对齐几何分布编码RAGDE，在射线对齐坐标系中刻画每个视锥内的点分布，增强几何差异表达。<br>
◆ 设计扫描拓扑感知Mamba模块STAM，按LiDAR方位角采样模式组织视锥特征并捕获跨扫描区域的长程依赖。<br>
◆ 提出距离约束的点-视锥融合机制RCPFF，利用共享距离信息引导点特征与视锥特征交换并保持空间对应。<br>
RaSFNet在SemanticKITTI和nuScenes验证集上分别取得70.2%和77.7%的mIoU，表现出有竞争力的分割性能。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.29845">RangeNav: Task-Aligned LiDAR Range-Image Pretraining for Robot Navigation</a> · <a href="https://rangenav.github.io/">代码</a><p>本文提出RangeNav，一个仅183k参数、完全基于合成数据预训练的紧凑型LiDAR距离图像编码器，用于提升机器人在密集人群和杂乱场景中的360度导航感知与策略学习效率。<br>
◆ 采用各向异性卷积和循环填充，专门处理距离图像的极端长宽比与方位接缝问题。<br>
◆ 设计导航对齐的预训练目标，联合距离重建、语义分割和鸟瞰图预测，再将编码器冻结用于强化学习策略。<br>
◆ 以轻量化架构支持大规模并行仿真训练，并具备从仿真到真实机器人部署的零样本迁移能力。<br>
仿真实验表明，加入语义和BEV监督较仅重建基线在程序生成训练环境和分布外真实测试环境中分别平均提升32.03和23.73个百分点。<br>
在Unitree B2-W四足机器人上的零样本真实部署显示，其能在密集人群、低光和施工区中稳健导航，优于有限视场深度策略。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29374">AOV-GS: Active Open-Vocabulary Semantic Mapping with 3D Gaussian Splatting</a> · <a href="https://github.com/OptimusFaber/AOV-GS">代码</a><p>AOV-GS面向人本环境机器人建图，提出无需人工掩码和闭集类别的主动开放词汇语义建图系统，兼顾几何导航与开放词汇查询。<br>
◆ 利用冻结SAM实例分割与CLIP掩码嵌入计算语义新颖度，对几何候选视角重排序，使探索偏向语义信息丰富区域。<br>
◆ 在粗探索和建图全程复用冻结SAM/CLIP提供实例掩码与语言对齐嵌入，避免监督语义分割和手工标注。<br>
◆ 离线将轻量场景特定语言场直接拟合到采集的CLIP嵌入而非人工掩码，从而支持新视角开放词汇文本查询分割。<br>
实验在Replica和Matterport3D上以相同SAM-CLIP感知栈比较，语言场mIoU分别提升1.3和1.8个百分点，CorrCLIP下Replica达35.6%，同时新视角PSNR相当且Replica深度L1改善。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21207">SpaceCache: Intermediate Feature Reuse for Efficient Semantic Segmentation on Point Cloud Streams</a><p>该论文面向点云流语义分割，发现连续帧高度重叠且点云Transformer中间特征对相同空间区域跨帧语义一致，尤其深层阶段。<br>
◆ 提出免训练的SpaceCache，跨帧直接复用中间特征，无需重新训练或微调。<br>
◆ 设计跳过式计算：已观察区域token跳过若干Transformer块并读取缓存特征，仅计算剩余token，再恢复完整token布局用于密集预测。<br>
◆ 引入轻量缓存管理，通过限制条目年龄和淘汰低置信条目，保证复用特征可靠。<br>
◆ 与token merging不同，其token选择代价极低，且缓存操作每个编码器阶段仅执行一次。<br>
在nuScenes、Waymo、ScanNet及Utonia、LitePT-B上，SpaceCache最高达1.65倍加速，mIoU下降不足1点，并持续优于token merging方法。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.10359">MultiFly: A Real-World Multimodal Aerial Dataset with Annotation-Efficient Label Transfer and Cross-Modal Semantic Consistency</a> · <a href="https://github.com/markus-42/multifly">代码</a><p>本文提出MultiFly，一个面向低空无人机语义感知的真实世界多模态数据集，覆盖RGB、热红外、LiDAR和雷达。<br>
◆ 数据集包含四个郊区场景的17,272个同步样本，提供15类逐帧语义标注以及标定和GNSS-RTK/IMU测量。<br>
◆ 提出标注高效标签迁移方法，仅用115张人工标注RGB图像，通过共享几何表示将标签传播到全部四种模态。<br>
◆ 该方法额外生成17,157张RGB、17,272张热红外、8.4亿LiDAR点和340万雷达点的语义标签，迁移标注平均一致率达89.93%，六种模态对平均语义一致性达90.94%。<br>
◆ 建立四种模态的语义分割基准，揭示密集LiDAR与稀疏雷达数据需要不同架构行为。<br>
综上，MultiFly是首个公开的真实低空航空多模态基准，为可扩展多模态空中感知提供基础。</p></td></tr>
<tr><td>2026.10.11</td><td><a href="https://arxiv.org/pdf/2610.15522">GNFormer: Gaussian Neural Field Transformer for Efficient Camera-based Occupancy Prediction</a><p>本文提出用于相机占据预测的GNFormer，核心是解决现有高斯方法基元利用率低与表达力不足的问题。<br>
◆ 提出Gaussian Neural Field（GNF）三维表示，由高斯基元与神经网络联合参数化占据场，高斯基元定义空间支撑并提供特征，神经网络负责更表达力强的语义占据解码。<br>
◆ 开发Gaussian Neural Field Transformer（GNFormer），一种简洁灵活的框架，可直接预测GNF并完成相机占据预测。<br>
◆ 在Occ-ScanNet、SSCBench-KITTI-360和nuScenes-SurroundOcc上，GNFormer在对比单帧方法中取得最高IoU、mIoU和最快推理速度。<br>
◆ 实验仅用256个室内和1024个室外高斯基元即可表示场景，显著少于先前高斯方法，并提升基元利用率。<br>
本文主要贡献是提出GNF与GNFormer，实现高效、准确的相机占据预测。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.04607">ForeAct3D: Policy-Grounded Future World Modeling for VLA Policies</a> · <a href="https://github.com/anthonytao80-crypto/ForeAct3D">代码</a><p>ForeAct3D提出一种嵌入VLA策略、由策略动作接地的未来世界建模框架，训练时用未来语义3D预测和物理约束塑造动作生成表征，推理时无需未来预测。<br>
◆ 用可学习几何查询从策略表征解码当前与未来的深度、语义分割和相机位姿，构建语义3D场景状态。<br>
◆ 将未来查询条件于策略生成的动作块，使未来预测与实际计划执行的交互直接绑定。<br>
◆ 引入背景静态性和实例级刚性的物理一致性约束，并把腕部相机位姿锚定到末端执行器运动学。<br>
训练中这些目标共同塑造动作生成共享表征；无机器人预训练时LIBERO平均成功率98.3%，CALVIN平均任务长度3.73，真实世界成功率从6.7%升至37.8%，消融证明语义3D监督、物理一致性和动作条件均有效。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.03622">CORNAV: Construction-Aware Reasoning for Robot Navigation on Active Worksites</a><p>施工行业长期面临劳动力短缺、低生产率和事故率高等问题，但现有语言导航只依赖语义场景理解，缺少建筑图纸、进度和安全约束等施工上下文，难以在活跃工地安全导航。为此，论文提出 CORNAV，一种仅用二维 CAD 图纸和项目进度、无需 BIM 的蓝图接地且日程感知导航框架。<br>
◆ 将建筑蓝图与层级开放词汇三维场景图对齐，用对象查询接地提升永久建筑特征的定位与任务成功率。<br>
◆ 把项目进度转化为随时间变化的导航约束，使机器人能响应动态施工状态。<br>
◆ 融合 LLM 安全验证与 A* 规划，规划前拒绝危险请求，并强制排除区、优先避开高风险区。<br>
在室内办公室和真实工地实验中，蓝图接地将任务成功率从 13.0% 提升至 72.2%，日程感知消除所有硬区违规，安全模块能正确拒绝因进度误标产生的危险请求。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.03248">EmbPASS: Towards Cross-Embodiment Open Panoramic Segmentation</a> · <a href="https://github.com/guopj1/EmbPASS">代码</a><p>论文针对异质具身平台在观察视点与空间布局上的差异所导致的跨具身观察偏移，提出跨具身开放全景分割这一新任务，以推动一致可靠的全景感知研究。<br>
◆ 提出跨具身开放全景分割任务，系统定义并研究异质具身观测下的全景语义分割问题。<br>
◆ 构建 EmbPASS 多平台全景语义分割基准，覆盖车辆、无人机、可穿戴设备与四足平台，并采用统一语义分类体系。<br>
◆ 提出 EPONet 开放词汇全景语义分割网络，融合关系感知度量适配器 RAMA 与内容自适应语义迁移 CAST，增强异质观测下的空间建模和语义迁移。<br>
实验表明 EPONet 在 EmbPASS 上取得 35.82% mIoU 的最佳平台均衡性能，超过最强基线 1.10%，并在现有全景分割基准上保持竞争力。<br>
源码与 EmbPASS 基准将公开。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.00855">Lang3DSeg: Annotation-Free Open-Vocabulary 3D Segmentation with Point Transformers</a><p>Lang3DSeg 提出一种无需人工标注的开放词汇室外3D LiDAR语义分割框架，首次以点Transformer为主干并完全从头训练。<br>
◆ 首次把点Transformer用于室外稀疏、无界的LiDAR开放词汇分割，突破体素稀疏卷积和室内点Transformer的局限。<br>
◆ 针对2D到3D标签投影的深度歧义，使用显式类别优先规则合成掩码，避免物体后方点被误赋标签。<br>
◆ 在投影实例深度分布的第一个间隙处截断，直接修正投影误差，而非在配准序列中平均。<br>
该方法在nuScenes验证集达到52.8% mIoU，在SemanticKITTI达到41.4%，为已发表无标注方法最高。<br>
每次分割仅用单帧LiDAR，推理实时且无需运行视觉语言模型。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39848">LiDAR-SHIELD: A Fully Dockerized Adversarial Robustness Assessment Framework for LiDAR-Based 3D Perception Models</a> · <a href="https://github.com/alexandrosgk/LiDAR-shield">代码</a><details><summary>摘要</summary>LiDAR-SHIELD是面向LiDAR 3D感知模型的全Docker化统一对抗鲁棒性评估框架，用于部署前系统压力测试。<br>
◆ 它逆转传统流程，不把目标模型装入工具包，而通过/info、/forward、/gradient三个轻量HTTP端点暴露任意模型。<br>
◆ 新模型或数据集接入仅需一个加载函数或适配器，显著降低模型特定集成与环境重建成本。<br>
◆ 同一引擎-服务协议同时支持3D语义分割和3D目标检测，并可覆盖异构LiDAR骨干。<br>
◆ 集成任务感知的先进攻击：分割用PGD和Square Attack，检测用点扰动、点移除、点注入和LiDAttack。<br>
◆ 全Docker化统一碎片化攻击实现，提升可复现性与部署便利性，并系统暴露角落案例和漏洞，代码已开源。</details></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.22225">Safe and Fuel-Efficient Motion Planning for Lunar Propulsive Drones</a><details><summary>摘要</summary>本文提出面向月球推进无人机的自主运动规划框架，通过视觉引导最优控制在指定航点间完成安全且省燃料的跳跃。<br>
◆ 统一融合全局航点规划、抛物线跳跃最优控制与自主改向着陆，兼顾任务连续性与安全性。<br>
◆ 构建面向月面航拍图像的定制语义分割模型，用于识别障碍并评估候选着陆点安全性。<br>
◆ 提出快速计算可达地形的方法，以判断航点或着陆点是否安全可达。<br>
◆ 采用模型预测控制鲁棒跟踪跳跃轨迹，引导无人机飞向安全着陆点并降低跟踪误差。<br>
在高保真月球仿真中，该框架生成了安全、省燃料且可快速低误差跟踪的跳跃轨迹。</details></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31186">RaSFNet: Ray-aligned and Scan-aware Fusion Network for LiDAR Semantic Segmentation</a><details><summary>摘要</summary>针对投影式LiDAR语义分割中多点聚合遮蔽几何差异、跨扫描区域空间关系建模不足及点-投影特征交互易混淆不同距离信息的问题，论文提出融合点云几何与LiDAR扫描特性的RaSFNet。<br>
◆ 提出射线对齐几何分布编码RAGDE，在射线对齐坐标系中刻画每个视锥内的点分布，增强几何差异表达。<br>
◆ 设计扫描拓扑感知Mamba模块STAM，按LiDAR方位角采样模式组织视锥特征并捕获跨扫描区域的长程依赖。<br>
◆ 提出距离约束的点-视锥融合机制RCPFF，利用共享距离信息引导点特征与视锥特征交换并保持空间对应。<br>
RaSFNet在SemanticKITTI和nuScenes验证集上分别取得70.2%和77.7%的mIoU，表现出有竞争力的分割性能。</details></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.29845">RangeNav: Task-Aligned LiDAR Range-Image Pretraining for Robot Navigation</a> · <a href="https://rangenav.github.io/">代码</a><details><summary>摘要</summary>本文提出RangeNav，一个仅183k参数、完全基于合成数据预训练的紧凑型LiDAR距离图像编码器，用于提升机器人在密集人群和杂乱场景中的360度导航感知与策略学习效率。<br>
◆ 采用各向异性卷积和循环填充，专门处理距离图像的极端长宽比与方位接缝问题。<br>
◆ 设计导航对齐的预训练目标，联合距离重建、语义分割和鸟瞰图预测，再将编码器冻结用于强化学习策略。<br>
◆ 以轻量化架构支持大规模并行仿真训练，并具备从仿真到真实机器人部署的零样本迁移能力。<br>
仿真实验表明，加入语义和BEV监督较仅重建基线在程序生成训练环境和分布外真实测试环境中分别平均提升32.03和23.73个百分点。<br>
在Unitree B2-W四足机器人上的零样本真实部署显示，其能在密集人群、低光和施工区中稳健导航，优于有限视场深度策略。</details></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29374">AOV-GS: Active Open-Vocabulary Semantic Mapping with 3D Gaussian Splatting</a> · <a href="https://github.com/OptimusFaber/AOV-GS">代码</a><details><summary>摘要</summary>AOV-GS面向人本环境机器人建图，提出无需人工掩码和闭集类别的主动开放词汇语义建图系统，兼顾几何导航与开放词汇查询。<br>
◆ 利用冻结SAM实例分割与CLIP掩码嵌入计算语义新颖度，对几何候选视角重排序，使探索偏向语义信息丰富区域。<br>
◆ 在粗探索和建图全程复用冻结SAM/CLIP提供实例掩码与语言对齐嵌入，避免监督语义分割和手工标注。<br>
◆ 离线将轻量场景特定语言场直接拟合到采集的CLIP嵌入而非人工掩码，从而支持新视角开放词汇文本查询分割。<br>
实验在Replica和Matterport3D上以相同SAM-CLIP感知栈比较，语言场mIoU分别提升1.3和1.8个百分点，CorrCLIP下Replica达35.6%，同时新视角PSNR相当且Replica深度L1改善。</details></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21207">SpaceCache: Intermediate Feature Reuse for Efficient Semantic Segmentation on Point Cloud Streams</a><details><summary>摘要</summary>该论文面向点云流语义分割，发现连续帧高度重叠且点云Transformer中间特征对相同空间区域跨帧语义一致，尤其深层阶段。<br>
◆ 提出免训练的SpaceCache，跨帧直接复用中间特征，无需重新训练或微调。<br>
◆ 设计跳过式计算：已观察区域token跳过若干Transformer块并读取缓存特征，仅计算剩余token，再恢复完整token布局用于密集预测。<br>
◆ 引入轻量缓存管理，通过限制条目年龄和淘汰低置信条目，保证复用特征可靠。<br>
◆ 与token merging不同，其token选择代价极低，且缓存操作每个编码器阶段仅执行一次。<br>
在nuScenes、Waymo、ScanNet及Utonia、LitePT-B上，SpaceCache最高达1.65倍加速，mIoU下降不足1点，并持续优于token merging方法。</details></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.10359">MultiFly: A Real-World Multimodal Aerial Dataset with Annotation-Efficient Label Transfer and Cross-Modal Semantic Consistency</a> · <a href="https://github.com/markus-42/multifly">代码</a><details><summary>摘要</summary>本文提出MultiFly，一个面向低空无人机语义感知的真实世界多模态数据集，覆盖RGB、热红外、LiDAR和雷达。<br>
◆ 数据集包含四个郊区场景的17,272个同步样本，提供15类逐帧语义标注以及标定和GNSS-RTK/IMU测量。<br>
◆ 提出标注高效标签迁移方法，仅用115张人工标注RGB图像，通过共享几何表示将标签传播到全部四种模态。<br>
◆ 该方法额外生成17,157张RGB、17,272张热红外、8.4亿LiDAR点和340万雷达点的语义标签，迁移标注平均一致率达89.93%，六种模态对平均语义一致性达90.94%。<br>
◆ 建立四种模态的语义分割基准，揭示密集LiDAR与稀疏雷达数据需要不同架构行为。<br>
综上，MultiFly是首个公开的真实低空航空多模态基准，为可扩展多模态空中感知提供基础。</details></td></tr>
<tr><td>2026.10.11</td><td><a href="https://arxiv.org/pdf/2610.15522">GNFormer: Gaussian Neural Field Transformer for Efficient Camera-based Occupancy Prediction</a><details><summary>摘要</summary>本文提出用于相机占据预测的GNFormer，核心是解决现有高斯方法基元利用率低与表达力不足的问题。<br>
◆ 提出Gaussian Neural Field（GNF）三维表示，由高斯基元与神经网络联合参数化占据场，高斯基元定义空间支撑并提供特征，神经网络负责更表达力强的语义占据解码。<br>
◆ 开发Gaussian Neural Field Transformer（GNFormer），一种简洁灵活的框架，可直接预测GNF并完成相机占据预测。<br>
◆ 在Occ-ScanNet、SSCBench-KITTI-360和nuScenes-SurroundOcc上，GNFormer在对比单帧方法中取得最高IoU、mIoU和最快推理速度。<br>
◆ 实验仅用256个室内和1024个室外高斯基元即可表示场景，显著少于先前高斯方法，并提升基元利用率。<br>
本文主要贡献是提出GNF与GNFormer，实现高效、准确的相机占据预测。</details></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.04607">ForeAct3D: Policy-Grounded Future World Modeling for VLA Policies</a> · <a href="https://github.com/anthonytao80-crypto/ForeAct3D">代码</a><details><summary>摘要</summary>ForeAct3D提出一种嵌入VLA策略、由策略动作接地的未来世界建模框架，训练时用未来语义3D预测和物理约束塑造动作生成表征，推理时无需未来预测。<br>
◆ 用可学习几何查询从策略表征解码当前与未来的深度、语义分割和相机位姿，构建语义3D场景状态。<br>
◆ 将未来查询条件于策略生成的动作块，使未来预测与实际计划执行的交互直接绑定。<br>
◆ 引入背景静态性和实例级刚性的物理一致性约束，并把腕部相机位姿锚定到末端执行器运动学。<br>
训练中这些目标共同塑造动作生成共享表征；无机器人预训练时LIBERO平均成功率98.3%，CALVIN平均任务长度3.73，真实世界成功率从6.7%升至37.8%，消融证明语义3D监督、物理一致性和动作条件均有效。</details></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.03622">CORNAV: Construction-Aware Reasoning for Robot Navigation on Active Worksites</a><details><summary>摘要</summary>施工行业长期面临劳动力短缺、低生产率和事故率高等问题，但现有语言导航只依赖语义场景理解，缺少建筑图纸、进度和安全约束等施工上下文，难以在活跃工地安全导航。为此，论文提出 CORNAV，一种仅用二维 CAD 图纸和项目进度、无需 BIM 的蓝图接地且日程感知导航框架。<br>
◆ 将建筑蓝图与层级开放词汇三维场景图对齐，用对象查询接地提升永久建筑特征的定位与任务成功率。<br>
◆ 把项目进度转化为随时间变化的导航约束，使机器人能响应动态施工状态。<br>
◆ 融合 LLM 安全验证与 A* 规划，规划前拒绝危险请求，并强制排除区、优先避开高风险区。<br>
在室内办公室和真实工地实验中，蓝图接地将任务成功率从 13.0% 提升至 72.2%，日程感知消除所有硬区违规，安全模块能正确拒绝因进度误标产生的危险请求。</details></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.03248">EmbPASS: Towards Cross-Embodiment Open Panoramic Segmentation</a> · <a href="https://github.com/guopj1/EmbPASS">代码</a><details><summary>摘要</summary>论文针对异质具身平台在观察视点与空间布局上的差异所导致的跨具身观察偏移，提出跨具身开放全景分割这一新任务，以推动一致可靠的全景感知研究。<br>
◆ 提出跨具身开放全景分割任务，系统定义并研究异质具身观测下的全景语义分割问题。<br>
◆ 构建 EmbPASS 多平台全景语义分割基准，覆盖车辆、无人机、可穿戴设备与四足平台，并采用统一语义分类体系。<br>
◆ 提出 EPONet 开放词汇全景语义分割网络，融合关系感知度量适配器 RAMA 与内容自适应语义迁移 CAST，增强异质观测下的空间建模和语义迁移。<br>
实验表明 EPONet 在 EmbPASS 上取得 35.82% mIoU 的最佳平台均衡性能，超过最强基线 1.10%，并在现有全景分割基准上保持竞争力。<br>
源码与 EmbPASS 基准将公开。</details></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.00855">Lang3DSeg: Annotation-Free Open-Vocabulary 3D Segmentation with Point Transformers</a><details><summary>摘要</summary>Lang3DSeg 提出一种无需人工标注的开放词汇室外3D LiDAR语义分割框架，首次以点Transformer为主干并完全从头训练。<br>
◆ 首次把点Transformer用于室外稀疏、无界的LiDAR开放词汇分割，突破体素稀疏卷积和室内点Transformer的局限。<br>
◆ 针对2D到3D标签投影的深度歧义，使用显式类别优先规则合成掩码，避免物体后方点被误赋标签。<br>
◆ 在投影实例深度分布的第一个间隙处截断，直接修正投影误差，而非在配准序列中平均。<br>
该方法在nuScenes验证集达到52.8% mIoU，在SemanticKITTI达到41.4%，为已发表无标注方法最高。<br>
每次分割仅用单帧LiDAR，推理实时且无需运行视觉语言模型。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-09">2026-09 · 23 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 23 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.27218">NaviScale: Generating Large-Scale Semantic Map Datasets for Object Navigation</a><p>NaviScale提出面向语义地图ObjectNav的大规模数据生成框架，预测器仅需部分与完整语义地图配对训练，无需为每个样本重建完整3D环境。<br>
◆ 组合真实住宅平面图与MP3D、HM3DSem的房间级语义和障碍地图，低成本生成大规模多样化语义地图数据。<br>
◆ 房间间缩放改变平面图结构，提升平面图级布局多样性。<br>
◆ 房间内缩放按房间类别匹配不同房间地图，填充同一固定平面图以增加房间组合多样性。<br>
◆ VisRC通过射线投射将组合地图转为部分观测，并显式考虑视场、感知范围和遮挡。<br>
生成192,000张语义地图、24,000个平面图和12,794处房产；在HM3D达64.3% SR/34.8% SPL，MP3D达43.1% SR/16.8% SPL，且不改变预测架构，并验证地图质量、语义分割误差和实机部署。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38620">HIGS: Hierarchical Implicit Grids for Joint Geometric and Semantic Scene Understanding</a><p>本文提出HIGS，一种面向联合几何与语义场景理解的分层隐式网格表示，核心是用多分辨率子图和统一查询解码机制同时支持几何与语义特征。<br>
◆ 采用多分辨率重叠子图分解与分层局部优化，使大规模场景的隐式表示具备可扩展计算能力。<br>
◆ 设计统一查询与解码流程，将可学习地图特征转换为几何和语义输出，训练与推理机制一致。<br>
◆ 引入特征编码器预测初始分层网格特征，显著减少子图特征从头优化所需时间。<br>
◆ 在隐式特征空间内对齐并融合子图，避免解码最终输出，从而加速估计漂移校正。<br>
◆ 将几何特征与视觉语言潜特征嵌入地图，支持SDF构建和开放词汇物体定位，提升计算内存效率并保持估计精度。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37602">When to Adapt: Multi-Signal Domain Shift Detection for Efficient Training-Free Adaptation in Open-Vocabulary Segmentation</a><p>针对开放词汇分割在真实机器人长期任务中易受域偏移影响、逐帧自适应开销大的问题，论文提出一种面向无训练持续测试时自适应的多信号域偏移检测方法。<br>
◆ 融合视觉变化、适配器失配和语义漂移三类互补信号，更全面地判断域偏移。<br>
◆ 利用连续帧的时间一致性监测域偏移，仅在确有需要时触发自适应，避免逐帧调整。<br>
◆ 将按需触发机制用于开放词汇分割的无训练自适应，在保持精度的同时显著减少适配次数。<br>
论文在涵盖室内外环境及真实机器人数据的基准上验证了有效性，提升了长期真实部署的实用性与可行性。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37419">Towards Spatial Perception for Heterogeneous Robot Collaboration in Subterranean Mining Environments</a><p>论文提出PERSEPHONE任务中连接Explorer与Inspector异构机器人的机载感知流水线，解决单一平台难以兼顾长距离移动与高精度传感的问题。<br>
◆ 构建Explorer建图并生成3D场景图、Inspector据此规划近距离检查视点的异构协作感知闭环。<br>
◆ 采用零样本视觉语言语义分割，直接从自然语言提示检测矿床，降低对目标域标注的依赖。<br>
◆ 设计从原始检测到可执行检查目标的几何抽象，涵盖逐视图包围盒生成、跨视图合并、平面拟合和多边形提取。<br>
◆ 在地下测试设施和活跃菱镁矿中针对铁脉与菱镁矿化完成现场验证，表明其在感知退化条件下有效。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34719">ExcavaTwin: Training-Free Geometry-Guided Semantic Elevation Mapping for Autonomous Excavation</a><p>ExcavaTwin提出一种无需挖掘专用训练、纯视觉且几何引导的语义高程建图框架，用于自主挖掘中联合表达地形几何与任务相关语义。<br>
◆利用冻结视觉模型从多视图RGB图像中重建场景几何并获取语义观测，避免依赖挖掘场景的专门训练。<br>
◆从重建结果中推导地形与非地形几何支撑，以几何先验约束非结构化环境中的语义判断。<br>
◆设计几何约束的多视图语义融合机制，抑制不合理预测并恢复不完整语义观测。<br>
◆将融合后的几何—语义状态投影为任务导向的语义高程图，实现面向挖掘任务的空间表征。<br>
在公开数据集和真实挖掘场景中验证了可靠的几何与语义感知，真实系统平均更新间隔约1.4秒，动态修改区域平均高程误差为12.74厘米，较大误差主要出现在快速地形变化和机器运动引起的瞬态视觉扰动中。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33432">TC-ADA: One-Shot Active Domain Adaptation for Semantic Segmentation</a> · <a href="https://github.com/ywher/TC-ADA">代码</a><p>本文研究语义分割中标签高效的主动域适应，提出实用的单轮图像级设定：一次性选取并密集标注固定目标子集，随后连续适配。为此提出TC-ADA，将整图主动采集与目标校准适配进行联合设计。<br>
◆ 采用单轮图像级主动选择，避免传统多轮采集、标注和重训练流程。<br>
◆ 第一阶段融合视觉基础模型的视觉表示与固定无监督域适应模型的语义预测，在无目标标注下选择兼具代表性和信息量的目标图像。<br>
◆ 第二阶段联合利用有标注源数据、有标注目标数据和剩余无标注目标数据，并在目标标签有限时校准源域与目标域监督。<br>
在五个合成到真实及真实到真实驾驶迁移中，TC-ADA持续优于代表性主动域适应基线。<br>
仅用23至46张标注目标图像（Mapillary为140张），其mIoU与目标域全监督仅差1.9个百分点。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33230">AevaScenes: An FMCW LiDAR Dataset and Benchmark for Long-Range Perception</a><p>◆ 本文提出AevaScenes，一个面向长距离感知的FMCW LiDAR数据集与基准。<br>
◆ 数据集包含575个序列、5.75万帧、超800万个3D框，覆盖16类检测目标和24类逐点语义，由六台商用FMCW LiDAR和六台4K相机在八个湾区城市采集，含237个夜间序列，标注延伸至400米。<br>
◆ 基准定义3D目标检测、场景流估计和语义分割三项任务，其中检测与场景流按三个距离区间评估至400米，并提供公开评测服务器。<br>
◆ 研究发现逐点径向Doppler速度为长距离感知提供关键运动线索，使远距离车辆和行人检测AP最高提升2倍，低延迟单帧设置下尤为显著。<br>
◆ 研究还表明Doppler测量在所有距离区间显著提升场景流精度，并已公开数据集与基准以推动后续研究。</p></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2609.32405">Toward On-Chip Training of Spiking Neural Networks for Dense Event-Based Vision</a><p>提出DELL，将局部学习扩展到事件相机密集视觉预测，用块级局部密集监督替代全局梯度传播，并采用全脉冲U形架构。<br>
◆ 设计可学习、空间结构化的局部头，在每个块按合适分辨率监督并保留块内时间动态。<br>
◆ 用块级解耦训练降低BPTT内存需求，块分离起到正则化作用而非约束。<br>
◆ 以可学习局部头替代DECOLLE固定随机读出，适配密集回归并恢复其性能损失。<br>
在DSEC光流上训练峰值内存较端到端BPTT降低39.6%，精度提升至1.670 px（端到端1.941 px），且所有光流指标优于端到端。<br>
在语义分割上缩小大部分差距但仍落后端到端数mIoU；骨干仅2.3M参数，较最强SNN基线少24倍，仍具竞争力。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28360">Privacy-Preserving Semantic Segmentation from High-Resolution Depth and Ultra-Low-Resolution RGB</a><p>本文针对移动机器人摄像头隐私风险，提出高分辨率深度与超低分辨率RGB相结合的非对称隐私保护感知设定，在保留密集几何的同时限制细粒度外观，从源头降低视觉隐私暴露。<br>
◆ 提出HR深度与ULR RGB的非对称传感范式，在几何可用性与隐私保护之间取得平衡。<br>
◆ 设计HR几何引导的联合2D框架，同时进行语义导向RGB重建和RGB-D分割，缓解模态信息失衡。<br>
◆ 构建端到端2D到3D分割流程，整合2D语义特征以提升场景级3D理解一致性。<br>
◆ 通过隐私可恢复性分析、跨数据集零样本迁移和真机object-goal navigation验证隐私、泛化与实用性。<br>
在ScanNet上，该方法取得隐私保护方法中最佳2D和3D分割性能，并最强零样本迁移至SUN RGB-D与SceneNN。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26408">SparseNav: Instruction-conditioned Sparse Semantic Perception for Training-Free Vision-Language Navigation</a><p>SparseNav提出一种免训练、指令条件下的稀疏语义感知框架，用于视觉语言导航，遵循“少即是多”原则。它仅持续维护轻量级几何BEV地图和稀疏地标记忆，并按需获取语义，避免无关对象累积带来的计算浪费和表示干扰。<br>
◆ 通过指令管理器跟踪导航进度并识别当前活跃的地标查询，实现以子指令决定什么值得定位。<br>
◆ 采用指令条件感知机制，仅在查询地标可见且其度量位置能影响下一步决策时，才调用开放词汇分割。<br>
◆ 地标记忆支持VLM在混合前沿与局部方向路点候选中进行选择，无需额外训练。<br>
在R2R-CE和RxR-CE Val-Unseen上分别达到42.8%和40.7%成功率，并成功部署于Unitree Go2四足机器人，在无预建地图的多种室内环境中验证有效。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.25290">Impact of Data Compression on Downstream AI Tasks: A Study using Teleoperated Driving over 5G</a><p>本文研究5G远程驾驶中传感器数据压缩对边缘或云端下游AI任务性能的影响。作者以目标识别和语义分割为例，覆盖视频、LiDAR单模态及视频加LiDAR多模态，分析压缩对AI性能的作用。结果显示，有损压缩通常降低AI任务性能，且敏感度因数据源类型和压缩程度而异，并可为多模态视觉任务找到经验最优权衡点。<br>
◆ 系统量化传感器压缩对远程驾驶下游AI任务的影响，连接通信约束与安全告警。<br>
◆ 联合比较视频、LiDAR及多模态数据，揭示不同数据源对压缩的差异化敏感度。<br>
◆ 为多模态视觉任务识别出压缩率与AI性能的经验最优权衡点，支撑远程驾驶压缩策略。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23673">Which Terrain Is Better? Preference Learning with VLM Prototypes for Off-Road Traversability Ranking</a><p>论文将越野可通行性从语义类别或freespace置信度转为视觉可通行性排序，用区域比较监督偏好方向。<br>
◆ 提出TravPro，把标准标注转化为有序区域对，并在冻结视觉语言模型的patch token上训练小型读出器。<br>
◆ 将VLM token一次性聚类为固定原型库，让读出器为每个原型学习偏好分数。<br>
◆ 以读出器为教师，把稀疏比较生成密集偏好伪标签，并蒸馏到RGB学生，同时学习非地面掩码排除障碍和背景。<br>
在五个未见域上，TravPro平均成对准确率达0.915，最强基线为0.783，能产生对表面条件敏感而按类赋值无法表达的排序。<br>
同一VLM和同一监督若仅用提示或当作密集目标并不能得到该排序，关键在如何使用。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21716">AgenticSwarm: Semantic Perception and Adaptive Task Allocation for Heterogeneous Multi-UAV Missions</a><p>AgenticSwarm提出面向异构多无人机任务的智能体框架，将语义感知、约束任务分配与自适应执行统一起来。<br>
◆它用智能体解析航拍图像和自然语言指令，构建连接感知对象、区域、任务需求、能力约束与任务依赖的落地任务表示。<br>
◆它在分配前纳入障碍感知路径可行性、能耗和保护返航要求，实现受约束的可行任务分配。<br>
◆它在无人机故障、电池退化或任务变更时，从当前系统状态重建剩余任务，同时保留已完成工作和侦察进度。<br>
◆它采用SAM3感知管线，相比Grounding DINO+SAM2.1，类感知召回提高25.2个百分点，语义标签准确率提高29.5个百分点，并在五个Gazebo环境和室内真实环境验证。<br>
消融显示，残差任务重规划使平均重复工作从0%升至61.7%，事件后恢复时间增加58.6%。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.19542">PerSeM: Persistent Semantic Memory for Long-Horizon Open-Vocabulary UAV Mapping</a><p>PerSeM是一种免训练的持久语义记忆框架，面向长时程开放词汇无人机建图，旨在解决逐帧语义预测在重复观测和视角变化下的时序不一致问题。<br>
◆将逐帧开放词汇语义观测关联到持久世界空间体素，并通过多数投票构建世界一致的语义记忆。<br>
◆提出历史保留空间细化、信任感知回放与上下文引导验证，对不确定记忆进行保守精炼，避免错误固化。<br>
◆在Forest和UAVScenes上，持久3D记忆相较逐帧预测显著提升语义正确性与时序稳定性。<br>
◆作为强持久记忆基线，PerSeM在全部五个UAVScenes序列上仍取得一致额外提升，且无需重训练或额外神经网络推理。<br>
◆独立区域分析显示，增益集中于语义困难且时序不稳定区域，说明保守精炼对不确定记忆尤其有效。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.22353">PAANI : On Device Visual Evidence Fusion and Explainable Guidance for River Robot Simulation</a><p>PAANI提出面向资源受限河流机器人的端侧感知到引导架构，在Arduino UNO Q上融合YOLO11n检测与MobileNetV3 Small分割，并输出可检查建议。<br>
◆用有界跟踪和显式走廊策略融合水面标签、接受检测、紧迫性与掩膜不确定性，让每条建议暴露其证据和策略原因。<br>
◆通过ROS 2把本地AI管线接入独立Gazebo船、定位与控制测试台，形成可复用仿真验证闭环。<br>
◆在10000张WaterScenes和1127张MaSTr1325上训练，FP32 ONNX仅14.817 MB，检测mAP约0.737至0.739，分割mIoU 0.9750。<br>
◆五分钟UNO Q录制显示端到端延迟中位467.8 ms、95分位580.3 ms，并诊断黑输入误分类和采样率不匹配。<br>
结果表明该工作提供了可检查、可复用的边缘机器人基础，但模型精度与板载执行尚不等于已验证的水上避碰能力。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19216">4D Radar Perception Algorithms for Autonomous Driving: A Review</a><p>本文系统综述面向自动驾驶的4D毫米波雷达感知算法，按感知任务与算法演进梳理领域发展。<br>
◆ 提出以任务演进为主线，从信号处理、目标检测延伸到语义分割、运动估计、占据预测和动态场景重建。<br>
◆ 系统比较仅雷达学习、多模态融合、跨模态监督与知识蒸馏三类范式。<br>
◆ 重点分析高度、多普勒测量和雷达物理先验在不同感知任务中的利用方式。<br>
◆ 汇总现有数据集的任务覆盖、输入数据、标注与评估协议，明确各方向的经验支撑。<br>
◆ 给出从稀疏目标感知走向动态空间理解的任务导向视角，并总结挑战与未来方向。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12826">CoralscapesV2: Panoptic and Fine-Grained Visual Scene Understanding in Coral Reefs</a><p>CoralscapesV2是面向珊瑚礁通用视觉场景理解的数据集扩展，旨在支持大规模生态监测与保护。该数据集扩大了规模、范围和标签完整性与质量，并将语义分割类别从39类扩展到95个细粒度类别。<br>
◆ 将珊瑚礁语义分割类别从39类扩展到95个细粒度视觉类别。<br>
◆ 提供约6.5万条鱼类实例掩码标注，并借助视频确保标注完整性，揭示仅用静态图像标注鱼类不足。<br>
◆ 构建首个珊瑚礁全景分割数据集，覆盖多种野外场景，形成具挑战性的语义与实例分割基准。<br>
它推动珊瑚礁通用全景分割，可用于底栖覆盖制图、鱼类行为与鱼礁互动自动量化理解，助力珊瑚礁监测规模化。</p></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.09881">CLFTv2: Efficient Camera-LiDAR Fusion for Semantic Segmentation via Hierarchical Feature Pyramids</a><p>CLFTv2提出一种面向自动驾驶语义分割的高效相机-LiDAR分层融合框架，旨在提升弱势道路使用者召回并缓解类别不平衡。<br>
◆ 以Swin多尺度编码器替代全局ViT注意力，利用移位窗口注意力在多尺度上提取几何线索。<br>
◆ 采用轻量FPN式残差解码器，在2D透视域进行逐尺度残差融合，避免查询匹配解码器的高计算开销。<br>
◆ 通过模态隔离研究指出，ViT全局感受野仅在LiDAR返回密集时带来更强融合增益。<br>
在ZOD、Waymo等三个驾驶数据集上，CLFTv2-Large于ZOD达53.5% mIoU，行人IoU由35.5%升至44.9%，Waymo达61.7% mIoU；相比基于Swin的Mask2Former适配，所需GFLOPs约少29%，吞吐量高2.2倍且总体精度相当。<br>
这些结果表明，分层局部注意力融合是实时车载感知中替代全局注意力和查询式解码器的可扩展高效方案，代码已公开。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03970">Automated Weld Seam Recognition and 3D Mapping for Robotic Post Processing Using Photogrammetry and Semantic Segmentation</a><p>该论文提出一种面向机器人后处理作业的焊缝自动识别与三维映射视觉流程，核心贡献在于将语义分割与摄影测量技术结合，实现大型工件焊缝的近似定位，为后续高精度测量提供高效预处理阶段。其方法通过多视角图像采集、像素级焊缝分割、摄影测量三维重建以及焊缝标签向模型投影，完成从二维图像到三维空间的焊缝映射。<br>
◆提出将低成本的摄影测量作为高成本激光扫描的前置环节，显著减少扫描数据量与整体采集时间。<br>
◆采用语义分割网络直接从二维图像提取焊缝区域，避免了对完整三维点云做无关处理。<br>
◆实现了焊缝识别结果与三维重建模型的自动对齐，无需额外配准步骤。<br>
◆该流程针对大型工件设计，有效解决全表面高精度扫描效率低、数据冗余大的工程难题。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.13232">What Does the Encoder Actually Decide? A Controlled Comparison of Vision Backbones on Joint Tree Segmentation and Stereo Depth</a><p>论文在固定数据集、解码器、损失、训练计划和评估的前提下，仅替换视觉编码器，用单编码器硬参数共享网络联合完成树木语义分割与立体深度估计，量化编码器选择对细薄植被任务的影响。<br>
◆ 提出控制变量式骨干横向比较，覆盖CNN、Transformer、混合、MLP-mixer、状态空间模型等约2500万参数预算架构，并从零训练。<br>
◆ 设计联合分割与立体深度的共享评估协议，深度仅在树像素评价，分割用边界F1和背景IoU抑制“全标为树”的捷径。<br>
◆ 发现最强编码器多为卷积和混合架构，而非纯Transformer，多个普通ViT从零训练会显著崩溃。<br>
◆ 发现参数量不能预测质量，小模型可超过大两个数量级的模型，且分割与深度排名强一致，说明两任务无冲突。<br>
◆ 揭示K/N编码器退化为全树分割，该失败被边界F1暴露却被区域IoU掩盖。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02861">Towards Trustworthy Autonomous Robots: An Explainable AI-Based Decision Framework</a><p>该论文针对深度学习驱动的自主机器人面临的可审计性挑战，提出了TRACE（透明推理可信执行架构）决策框架，旨在确保每一个自主行为都能通过文档化的因果链条回溯到传感器证据。框架将决策过程组织为四个可审计层级：语义感知、信念推理、动作合成与执行验证，形成端到端可追溯链路。<br>
◆ 提出四层可审计决策架构TRACE，将感知、推理、规划与执行各环节均纳入因果链记录，实现从传感器输入到动作输出的全程证据贯通。<br>
◆ 设计模型无关的集成方案，可兼容CNN、Transformer等学习式感知模块，在保留决策级可审计性的同时不牺牲模型灵活性。<br>
◆ 首次系统定义三项可量化审计指标——证据可追溯性、决策可重构性与时序连续性，弥补了LIME等事后归因方法缺乏决策级重建所需产物结构的不足。<br>
◆ 在仓储机器人导航场景的500个仿真决策周期中，框架在三项指标上分别达到98.6%、99.0%和98.1%，并满足欧盟AI法案对高风险系统透明性的合规要求，为安全关键自主系统的可解释AI提供了实用路径。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02830">Toward Robust LiDAR Semantic Segmentation for Real-World Deployment: Evaluation under Coarse Labels, Adverse Conditions, and Domain Shifts</a><p>这篇论文针对LiDAR语义分割在真实场景部署中的可靠性问题,提出了一个结构化的评估协议,旨在系统衡量模型的部署就绪度。该协议从三个互补维度展开评估:与自动驾驶安全优先级对齐的粗粒度标签评估、八种LiDAR退化扰动下的鲁棒性测试,以及跨数据集的域泛化能力,并结合嵌入式Jetson AGX Orin平台的推理速度进行综合考量。<br>
◆ 提出了统一的三维度评估协议,涵盖安全语义标签粒度、传感器退化鲁棒性和跨域泛化能力,弥补了现有评估仅关注干净单一域基准的不足。<br>
◆ 设计了八种LiDAR损坏类型,模拟大气、几何和传感器退化等真实世界条件。<br>
◆ 在嵌入式Jetson AGX Orin平台上直接测量推理速度,反映实际部署约束。<br>
研究发现,细粒度基准排名并不总是反映安全相关性能,所有方法在扰动下均出现显著退化且鲁棒性呈现架构依赖性,当前域泛化能力仍不足以支持可靠部署,暴露了基准性能与部署就绪度之间的具体差距,为更贴合实际的LiDAR语义分割评估提供了参考协议。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.05521">Situation Awareness for Intelligent Data Distribution in Connected Vehicles</a> · <a href="https://github.com/akshaynarla/DySi_Select">代码</a><p>本论文针对车载传感器视野受限及遮挡导致感知质量下降的问题，提出一种基于鸟瞰图的车载交通情境识别概念，用于智能数据分发。通过结合目标检测与语义分割理解车辆周围环境，再利用Cam2BEV投影网络和情境识别神经网络构成的情境识别模块，判断当前交通场景。研究在CARLA模拟器上利用内置RGB相机和语义分割相机进行了验证，并在Cityscapes和nuScenes真实城市驾驶数据集上检验了模块的可移植性。结果表明，该情境识别方法能依据当前交通态势优先处理相关数据，从而实现高效的传感器数据管理。其核心创新在于将鸟瞰图投影变换与神经网络结合用于交通情境分类，而非简单的目标级感知。<br>
◆ 提出将Cam2BEV投影网络与情境识别网络串联，直接从多视角图像生成统一鸟瞰情境表示，提升对复杂道路上下文的语义理解。<br>
◆ 设计分层处理流程：先做目标检测和语义分割获取局部细节，再通过投影变换获得全局空间关系，最终输出可指导数据选择的情境类别。<br>
◆ 跨仿真与实际数据集验证了情境识别模块的领域可迁移性，证明其具备面向真实车联网部署的潜力。<br>
◆ 开创性将“情境感知”与“数据分发决策”关联，为按需式V2X通信减少冗余传输提供了新思路。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.27218">NaviScale: Generating Large-Scale Semantic Map Datasets for Object Navigation</a><details><summary>摘要</summary>NaviScale提出面向语义地图ObjectNav的大规模数据生成框架，预测器仅需部分与完整语义地图配对训练，无需为每个样本重建完整3D环境。<br>
◆ 组合真实住宅平面图与MP3D、HM3DSem的房间级语义和障碍地图，低成本生成大规模多样化语义地图数据。<br>
◆ 房间间缩放改变平面图结构，提升平面图级布局多样性。<br>
◆ 房间内缩放按房间类别匹配不同房间地图，填充同一固定平面图以增加房间组合多样性。<br>
◆ VisRC通过射线投射将组合地图转为部分观测，并显式考虑视场、感知范围和遮挡。<br>
生成192,000张语义地图、24,000个平面图和12,794处房产；在HM3D达64.3% SR/34.8% SPL，MP3D达43.1% SR/16.8% SPL，且不改变预测架构，并验证地图质量、语义分割误差和实机部署。</details></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38620">HIGS: Hierarchical Implicit Grids for Joint Geometric and Semantic Scene Understanding</a><details><summary>摘要</summary>本文提出HIGS，一种面向联合几何与语义场景理解的分层隐式网格表示，核心是用多分辨率子图和统一查询解码机制同时支持几何与语义特征。<br>
◆ 采用多分辨率重叠子图分解与分层局部优化，使大规模场景的隐式表示具备可扩展计算能力。<br>
◆ 设计统一查询与解码流程，将可学习地图特征转换为几何和语义输出，训练与推理机制一致。<br>
◆ 引入特征编码器预测初始分层网格特征，显著减少子图特征从头优化所需时间。<br>
◆ 在隐式特征空间内对齐并融合子图，避免解码最终输出，从而加速估计漂移校正。<br>
◆ 将几何特征与视觉语言潜特征嵌入地图，支持SDF构建和开放词汇物体定位，提升计算内存效率并保持估计精度。</details></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37602">When to Adapt: Multi-Signal Domain Shift Detection for Efficient Training-Free Adaptation in Open-Vocabulary Segmentation</a><details><summary>摘要</summary>针对开放词汇分割在真实机器人长期任务中易受域偏移影响、逐帧自适应开销大的问题，论文提出一种面向无训练持续测试时自适应的多信号域偏移检测方法。<br>
◆ 融合视觉变化、适配器失配和语义漂移三类互补信号，更全面地判断域偏移。<br>
◆ 利用连续帧的时间一致性监测域偏移，仅在确有需要时触发自适应，避免逐帧调整。<br>
◆ 将按需触发机制用于开放词汇分割的无训练自适应，在保持精度的同时显著减少适配次数。<br>
论文在涵盖室内外环境及真实机器人数据的基准上验证了有效性，提升了长期真实部署的实用性与可行性。</details></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37419">Towards Spatial Perception for Heterogeneous Robot Collaboration in Subterranean Mining Environments</a><details><summary>摘要</summary>论文提出PERSEPHONE任务中连接Explorer与Inspector异构机器人的机载感知流水线，解决单一平台难以兼顾长距离移动与高精度传感的问题。<br>
◆ 构建Explorer建图并生成3D场景图、Inspector据此规划近距离检查视点的异构协作感知闭环。<br>
◆ 采用零样本视觉语言语义分割，直接从自然语言提示检测矿床，降低对目标域标注的依赖。<br>
◆ 设计从原始检测到可执行检查目标的几何抽象，涵盖逐视图包围盒生成、跨视图合并、平面拟合和多边形提取。<br>
◆ 在地下测试设施和活跃菱镁矿中针对铁脉与菱镁矿化完成现场验证，表明其在感知退化条件下有效。</details></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34719">ExcavaTwin: Training-Free Geometry-Guided Semantic Elevation Mapping for Autonomous Excavation</a><details><summary>摘要</summary>ExcavaTwin提出一种无需挖掘专用训练、纯视觉且几何引导的语义高程建图框架，用于自主挖掘中联合表达地形几何与任务相关语义。<br>
◆利用冻结视觉模型从多视图RGB图像中重建场景几何并获取语义观测，避免依赖挖掘场景的专门训练。<br>
◆从重建结果中推导地形与非地形几何支撑，以几何先验约束非结构化环境中的语义判断。<br>
◆设计几何约束的多视图语义融合机制，抑制不合理预测并恢复不完整语义观测。<br>
◆将融合后的几何—语义状态投影为任务导向的语义高程图，实现面向挖掘任务的空间表征。<br>
在公开数据集和真实挖掘场景中验证了可靠的几何与语义感知，真实系统平均更新间隔约1.4秒，动态修改区域平均高程误差为12.74厘米，较大误差主要出现在快速地形变化和机器运动引起的瞬态视觉扰动中。</details></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33432">TC-ADA: One-Shot Active Domain Adaptation for Semantic Segmentation</a> · <a href="https://github.com/ywher/TC-ADA">代码</a><details><summary>摘要</summary>本文研究语义分割中标签高效的主动域适应，提出实用的单轮图像级设定：一次性选取并密集标注固定目标子集，随后连续适配。为此提出TC-ADA，将整图主动采集与目标校准适配进行联合设计。<br>
◆ 采用单轮图像级主动选择，避免传统多轮采集、标注和重训练流程。<br>
◆ 第一阶段融合视觉基础模型的视觉表示与固定无监督域适应模型的语义预测，在无目标标注下选择兼具代表性和信息量的目标图像。<br>
◆ 第二阶段联合利用有标注源数据、有标注目标数据和剩余无标注目标数据，并在目标标签有限时校准源域与目标域监督。<br>
在五个合成到真实及真实到真实驾驶迁移中，TC-ADA持续优于代表性主动域适应基线。<br>
仅用23至46张标注目标图像（Mapillary为140张），其mIoU与目标域全监督仅差1.9个百分点。</details></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33230">AevaScenes: An FMCW LiDAR Dataset and Benchmark for Long-Range Perception</a><details><summary>摘要</summary>◆ 本文提出AevaScenes，一个面向长距离感知的FMCW LiDAR数据集与基准。<br>
◆ 数据集包含575个序列、5.75万帧、超800万个3D框，覆盖16类检测目标和24类逐点语义，由六台商用FMCW LiDAR和六台4K相机在八个湾区城市采集，含237个夜间序列，标注延伸至400米。<br>
◆ 基准定义3D目标检测、场景流估计和语义分割三项任务，其中检测与场景流按三个距离区间评估至400米，并提供公开评测服务器。<br>
◆ 研究发现逐点径向Doppler速度为长距离感知提供关键运动线索，使远距离车辆和行人检测AP最高提升2倍，低延迟单帧设置下尤为显著。<br>
◆ 研究还表明Doppler测量在所有距离区间显著提升场景流精度，并已公开数据集与基准以推动后续研究。</details></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2609.32405">Toward On-Chip Training of Spiking Neural Networks for Dense Event-Based Vision</a><details><summary>摘要</summary>提出DELL，将局部学习扩展到事件相机密集视觉预测，用块级局部密集监督替代全局梯度传播，并采用全脉冲U形架构。<br>
◆ 设计可学习、空间结构化的局部头，在每个块按合适分辨率监督并保留块内时间动态。<br>
◆ 用块级解耦训练降低BPTT内存需求，块分离起到正则化作用而非约束。<br>
◆ 以可学习局部头替代DECOLLE固定随机读出，适配密集回归并恢复其性能损失。<br>
在DSEC光流上训练峰值内存较端到端BPTT降低39.6%，精度提升至1.670 px（端到端1.941 px），且所有光流指标优于端到端。<br>
在语义分割上缩小大部分差距但仍落后端到端数mIoU；骨干仅2.3M参数，较最强SNN基线少24倍，仍具竞争力。</details></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28360">Privacy-Preserving Semantic Segmentation from High-Resolution Depth and Ultra-Low-Resolution RGB</a><details><summary>摘要</summary>本文针对移动机器人摄像头隐私风险，提出高分辨率深度与超低分辨率RGB相结合的非对称隐私保护感知设定，在保留密集几何的同时限制细粒度外观，从源头降低视觉隐私暴露。<br>
◆ 提出HR深度与ULR RGB的非对称传感范式，在几何可用性与隐私保护之间取得平衡。<br>
◆ 设计HR几何引导的联合2D框架，同时进行语义导向RGB重建和RGB-D分割，缓解模态信息失衡。<br>
◆ 构建端到端2D到3D分割流程，整合2D语义特征以提升场景级3D理解一致性。<br>
◆ 通过隐私可恢复性分析、跨数据集零样本迁移和真机object-goal navigation验证隐私、泛化与实用性。<br>
在ScanNet上，该方法取得隐私保护方法中最佳2D和3D分割性能，并最强零样本迁移至SUN RGB-D与SceneNN。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26408">SparseNav: Instruction-conditioned Sparse Semantic Perception for Training-Free Vision-Language Navigation</a><details><summary>摘要</summary>SparseNav提出一种免训练、指令条件下的稀疏语义感知框架，用于视觉语言导航，遵循“少即是多”原则。它仅持续维护轻量级几何BEV地图和稀疏地标记忆，并按需获取语义，避免无关对象累积带来的计算浪费和表示干扰。<br>
◆ 通过指令管理器跟踪导航进度并识别当前活跃的地标查询，实现以子指令决定什么值得定位。<br>
◆ 采用指令条件感知机制，仅在查询地标可见且其度量位置能影响下一步决策时，才调用开放词汇分割。<br>
◆ 地标记忆支持VLM在混合前沿与局部方向路点候选中进行选择，无需额外训练。<br>
在R2R-CE和RxR-CE Val-Unseen上分别达到42.8%和40.7%成功率，并成功部署于Unitree Go2四足机器人，在无预建地图的多种室内环境中验证有效。</details></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.25290">Impact of Data Compression on Downstream AI Tasks: A Study using Teleoperated Driving over 5G</a><details><summary>摘要</summary>本文研究5G远程驾驶中传感器数据压缩对边缘或云端下游AI任务性能的影响。作者以目标识别和语义分割为例，覆盖视频、LiDAR单模态及视频加LiDAR多模态，分析压缩对AI性能的作用。结果显示，有损压缩通常降低AI任务性能，且敏感度因数据源类型和压缩程度而异，并可为多模态视觉任务找到经验最优权衡点。<br>
◆ 系统量化传感器压缩对远程驾驶下游AI任务的影响，连接通信约束与安全告警。<br>
◆ 联合比较视频、LiDAR及多模态数据，揭示不同数据源对压缩的差异化敏感度。<br>
◆ 为多模态视觉任务识别出压缩率与AI性能的经验最优权衡点，支撑远程驾驶压缩策略。</details></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23673">Which Terrain Is Better? Preference Learning with VLM Prototypes for Off-Road Traversability Ranking</a><details><summary>摘要</summary>论文将越野可通行性从语义类别或freespace置信度转为视觉可通行性排序，用区域比较监督偏好方向。<br>
◆ 提出TravPro，把标准标注转化为有序区域对，并在冻结视觉语言模型的patch token上训练小型读出器。<br>
◆ 将VLM token一次性聚类为固定原型库，让读出器为每个原型学习偏好分数。<br>
◆ 以读出器为教师，把稀疏比较生成密集偏好伪标签，并蒸馏到RGB学生，同时学习非地面掩码排除障碍和背景。<br>
在五个未见域上，TravPro平均成对准确率达0.915，最强基线为0.783，能产生对表面条件敏感而按类赋值无法表达的排序。<br>
同一VLM和同一监督若仅用提示或当作密集目标并不能得到该排序，关键在如何使用。</details></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21716">AgenticSwarm: Semantic Perception and Adaptive Task Allocation for Heterogeneous Multi-UAV Missions</a><details><summary>摘要</summary>AgenticSwarm提出面向异构多无人机任务的智能体框架，将语义感知、约束任务分配与自适应执行统一起来。<br>
◆它用智能体解析航拍图像和自然语言指令，构建连接感知对象、区域、任务需求、能力约束与任务依赖的落地任务表示。<br>
◆它在分配前纳入障碍感知路径可行性、能耗和保护返航要求，实现受约束的可行任务分配。<br>
◆它在无人机故障、电池退化或任务变更时，从当前系统状态重建剩余任务，同时保留已完成工作和侦察进度。<br>
◆它采用SAM3感知管线，相比Grounding DINO+SAM2.1，类感知召回提高25.2个百分点，语义标签准确率提高29.5个百分点，并在五个Gazebo环境和室内真实环境验证。<br>
消融显示，残差任务重规划使平均重复工作从0%升至61.7%，事件后恢复时间增加58.6%。</details></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.19542">PerSeM: Persistent Semantic Memory for Long-Horizon Open-Vocabulary UAV Mapping</a><details><summary>摘要</summary>PerSeM是一种免训练的持久语义记忆框架，面向长时程开放词汇无人机建图，旨在解决逐帧语义预测在重复观测和视角变化下的时序不一致问题。<br>
◆将逐帧开放词汇语义观测关联到持久世界空间体素，并通过多数投票构建世界一致的语义记忆。<br>
◆提出历史保留空间细化、信任感知回放与上下文引导验证，对不确定记忆进行保守精炼，避免错误固化。<br>
◆在Forest和UAVScenes上，持久3D记忆相较逐帧预测显著提升语义正确性与时序稳定性。<br>
◆作为强持久记忆基线，PerSeM在全部五个UAVScenes序列上仍取得一致额外提升，且无需重训练或额外神经网络推理。<br>
◆独立区域分析显示，增益集中于语义困难且时序不稳定区域，说明保守精炼对不确定记忆尤其有效。</details></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.22353">PAANI : On Device Visual Evidence Fusion and Explainable Guidance for River Robot Simulation</a><details><summary>摘要</summary>PAANI提出面向资源受限河流机器人的端侧感知到引导架构，在Arduino UNO Q上融合YOLO11n检测与MobileNetV3 Small分割，并输出可检查建议。<br>
◆用有界跟踪和显式走廊策略融合水面标签、接受检测、紧迫性与掩膜不确定性，让每条建议暴露其证据和策略原因。<br>
◆通过ROS 2把本地AI管线接入独立Gazebo船、定位与控制测试台，形成可复用仿真验证闭环。<br>
◆在10000张WaterScenes和1127张MaSTr1325上训练，FP32 ONNX仅14.817 MB，检测mAP约0.737至0.739，分割mIoU 0.9750。<br>
◆五分钟UNO Q录制显示端到端延迟中位467.8 ms、95分位580.3 ms，并诊断黑输入误分类和采样率不匹配。<br>
结果表明该工作提供了可检查、可复用的边缘机器人基础，但模型精度与板载执行尚不等于已验证的水上避碰能力。</details></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19216">4D Radar Perception Algorithms for Autonomous Driving: A Review</a><details><summary>摘要</summary>本文系统综述面向自动驾驶的4D毫米波雷达感知算法，按感知任务与算法演进梳理领域发展。<br>
◆ 提出以任务演进为主线，从信号处理、目标检测延伸到语义分割、运动估计、占据预测和动态场景重建。<br>
◆ 系统比较仅雷达学习、多模态融合、跨模态监督与知识蒸馏三类范式。<br>
◆ 重点分析高度、多普勒测量和雷达物理先验在不同感知任务中的利用方式。<br>
◆ 汇总现有数据集的任务覆盖、输入数据、标注与评估协议，明确各方向的经验支撑。<br>
◆ 给出从稀疏目标感知走向动态空间理解的任务导向视角，并总结挑战与未来方向。</details></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.12826">CoralscapesV2: Panoptic and Fine-Grained Visual Scene Understanding in Coral Reefs</a><details><summary>摘要</summary>CoralscapesV2是面向珊瑚礁通用视觉场景理解的数据集扩展，旨在支持大规模生态监测与保护。该数据集扩大了规模、范围和标签完整性与质量，并将语义分割类别从39类扩展到95个细粒度类别。<br>
◆ 将珊瑚礁语义分割类别从39类扩展到95个细粒度视觉类别。<br>
◆ 提供约6.5万条鱼类实例掩码标注，并借助视频确保标注完整性，揭示仅用静态图像标注鱼类不足。<br>
◆ 构建首个珊瑚礁全景分割数据集，覆盖多种野外场景，形成具挑战性的语义与实例分割基准。<br>
它推动珊瑚礁通用全景分割，可用于底栖覆盖制图、鱼类行为与鱼礁互动自动量化理解，助力珊瑚礁监测规模化。</details></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.09881">CLFTv2: Efficient Camera-LiDAR Fusion for Semantic Segmentation via Hierarchical Feature Pyramids</a><details><summary>摘要</summary>CLFTv2提出一种面向自动驾驶语义分割的高效相机-LiDAR分层融合框架，旨在提升弱势道路使用者召回并缓解类别不平衡。<br>
◆ 以Swin多尺度编码器替代全局ViT注意力，利用移位窗口注意力在多尺度上提取几何线索。<br>
◆ 采用轻量FPN式残差解码器，在2D透视域进行逐尺度残差融合，避免查询匹配解码器的高计算开销。<br>
◆ 通过模态隔离研究指出，ViT全局感受野仅在LiDAR返回密集时带来更强融合增益。<br>
在ZOD、Waymo等三个驾驶数据集上，CLFTv2-Large于ZOD达53.5% mIoU，行人IoU由35.5%升至44.9%，Waymo达61.7% mIoU；相比基于Swin的Mask2Former适配，所需GFLOPs约少29%，吞吐量高2.2倍且总体精度相当。<br>
这些结果表明，分层局部注意力融合是实时车载感知中替代全局注意力和查询式解码器的可扩展高效方案，代码已公开。</details></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03970">Automated Weld Seam Recognition and 3D Mapping for Robotic Post Processing Using Photogrammetry and Semantic Segmentation</a><details><summary>摘要</summary>该论文提出一种面向机器人后处理作业的焊缝自动识别与三维映射视觉流程，核心贡献在于将语义分割与摄影测量技术结合，实现大型工件焊缝的近似定位，为后续高精度测量提供高效预处理阶段。其方法通过多视角图像采集、像素级焊缝分割、摄影测量三维重建以及焊缝标签向模型投影，完成从二维图像到三维空间的焊缝映射。<br>
◆提出将低成本的摄影测量作为高成本激光扫描的前置环节，显著减少扫描数据量与整体采集时间。<br>
◆采用语义分割网络直接从二维图像提取焊缝区域，避免了对完整三维点云做无关处理。<br>
◆实现了焊缝识别结果与三维重建模型的自动对齐，无需额外配准步骤。<br>
◆该流程针对大型工件设计，有效解决全表面高精度扫描效率低、数据冗余大的工程难题。</details></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.13232">What Does the Encoder Actually Decide? A Controlled Comparison of Vision Backbones on Joint Tree Segmentation and Stereo Depth</a><details><summary>摘要</summary>论文在固定数据集、解码器、损失、训练计划和评估的前提下，仅替换视觉编码器，用单编码器硬参数共享网络联合完成树木语义分割与立体深度估计，量化编码器选择对细薄植被任务的影响。<br>
◆ 提出控制变量式骨干横向比较，覆盖CNN、Transformer、混合、MLP-mixer、状态空间模型等约2500万参数预算架构，并从零训练。<br>
◆ 设计联合分割与立体深度的共享评估协议，深度仅在树像素评价，分割用边界F1和背景IoU抑制“全标为树”的捷径。<br>
◆ 发现最强编码器多为卷积和混合架构，而非纯Transformer，多个普通ViT从零训练会显著崩溃。<br>
◆ 发现参数量不能预测质量，小模型可超过大两个数量级的模型，且分割与深度排名强一致，说明两任务无冲突。<br>
◆ 揭示K/N编码器退化为全树分割，该失败被边界F1暴露却被区域IoU掩盖。</details></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02861">Towards Trustworthy Autonomous Robots: An Explainable AI-Based Decision Framework</a><details><summary>摘要</summary>该论文针对深度学习驱动的自主机器人面临的可审计性挑战，提出了TRACE（透明推理可信执行架构）决策框架，旨在确保每一个自主行为都能通过文档化的因果链条回溯到传感器证据。框架将决策过程组织为四个可审计层级：语义感知、信念推理、动作合成与执行验证，形成端到端可追溯链路。<br>
◆ 提出四层可审计决策架构TRACE，将感知、推理、规划与执行各环节均纳入因果链记录，实现从传感器输入到动作输出的全程证据贯通。<br>
◆ 设计模型无关的集成方案，可兼容CNN、Transformer等学习式感知模块，在保留决策级可审计性的同时不牺牲模型灵活性。<br>
◆ 首次系统定义三项可量化审计指标——证据可追溯性、决策可重构性与时序连续性，弥补了LIME等事后归因方法缺乏决策级重建所需产物结构的不足。<br>
◆ 在仓储机器人导航场景的500个仿真决策周期中，框架在三项指标上分别达到98.6%、99.0%和98.1%，并满足欧盟AI法案对高风险系统透明性的合规要求，为安全关键自主系统的可解释AI提供了实用路径。</details></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02830">Toward Robust LiDAR Semantic Segmentation for Real-World Deployment: Evaluation under Coarse Labels, Adverse Conditions, and Domain Shifts</a><details><summary>摘要</summary>这篇论文针对LiDAR语义分割在真实场景部署中的可靠性问题,提出了一个结构化的评估协议,旨在系统衡量模型的部署就绪度。该协议从三个互补维度展开评估:与自动驾驶安全优先级对齐的粗粒度标签评估、八种LiDAR退化扰动下的鲁棒性测试,以及跨数据集的域泛化能力,并结合嵌入式Jetson AGX Orin平台的推理速度进行综合考量。<br>
◆ 提出了统一的三维度评估协议,涵盖安全语义标签粒度、传感器退化鲁棒性和跨域泛化能力,弥补了现有评估仅关注干净单一域基准的不足。<br>
◆ 设计了八种LiDAR损坏类型,模拟大气、几何和传感器退化等真实世界条件。<br>
◆ 在嵌入式Jetson AGX Orin平台上直接测量推理速度,反映实际部署约束。<br>
研究发现,细粒度基准排名并不总是反映安全相关性能,所有方法在扰动下均出现显著退化且鲁棒性呈现架构依赖性,当前域泛化能力仍不足以支持可靠部署,暴露了基准性能与部署就绪度之间的具体差距,为更贴合实际的LiDAR语义分割评估提供了参考协议。</details></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.05521">Situation Awareness for Intelligent Data Distribution in Connected Vehicles</a> · <a href="https://github.com/akshaynarla/DySi_Select">代码</a><details><summary>摘要</summary>本论文针对车载传感器视野受限及遮挡导致感知质量下降的问题，提出一种基于鸟瞰图的车载交通情境识别概念，用于智能数据分发。通过结合目标检测与语义分割理解车辆周围环境，再利用Cam2BEV投影网络和情境识别神经网络构成的情境识别模块，判断当前交通场景。研究在CARLA模拟器上利用内置RGB相机和语义分割相机进行了验证，并在Cityscapes和nuScenes真实城市驾驶数据集上检验了模块的可移植性。结果表明，该情境识别方法能依据当前交通态势优先处理相关数据，从而实现高效的传感器数据管理。其核心创新在于将鸟瞰图投影变换与神经网络结合用于交通情境分类，而非简单的目标级感知。<br>
◆ 提出将Cam2BEV投影网络与情境识别网络串联，直接从多视角图像生成统一鸟瞰情境表示，提升对复杂道路上下文的语义理解。<br>
◆ 设计分层处理流程：先做目标检测和语义分割获取局部细节，再通过投影变换获得全局空间关系，最终输出可指导数据选择的情境类别。<br>
◆ 跨仿真与实际数据集验证了情境识别模块的领域可迁移性，证明其具备面向真实车联网部署的潜力。<br>
◆ 开创性将“情境感知”与“数据分发决策”关联，为按需式V2X通信减少冗余传输提供了新思路。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-08">2026-08 · 11 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 11 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29315">SGE: Semantically-Guided Exploration for Unstructured Environments via Image-Space Waypoint Sampling</a><p>SGE提出了一种面向地面车辆在非结构化环境中探索的模块化框架,其核心创新在于将像素级语义分割深度融合到基于采样的路径点选择与滚动时域路径优化中。该方法直接在图像空间评估候选探索目标,通过综合考虑地形可通行性、障碍物距离、感兴趣目标及深度探索奖励的语义感知效用函数,实现超越传统纯几何方法的探索决策。<br>
◆ 在图像空间直接进行语义感知的候选路点效用评估,集成可通行性、障碍接近度、目标语义与深度探索奖励<br>
◆ 采样路点投影到三维后通过实时旅行商问题(TSP)排序,实现滚动时域目标选择<br>
◆ 引入临时禁忌区域机制处理导航失败,以及基于图的回溯策略实现已探索区域的高效重定位<br>
◆ 支持语义任务偏好引导,这是纯几何方法无法实现的能力<br>
框架在标准化仿真基准上与前沿探索规划器对比表现出竞争力,并通过室内校园建筑、石灰岩矿和煤矿等多平台真实实验验证了跨场景的鲁棒性与适应性。</p></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29003">RoSe-SLAM: Robust Semantic-Aware Gaussian Splatting SLAM from Dynamic Monocular Videos</a><p>RoSe-SLAM针对动态非结构化环境中传统SLAM因静态假设导致的精度退化问题，提出了一种基于高斯泼溅的鲁棒语义感知单目SLAM系统，利用2D基础模型的语义特征实现对未标定单目输入的整体语义理解，从而在动态场景下实现精确的相机跟踪与高质量几何重建。系统将丰富的语义特征蒸馏到高斯场中，有效识别动态干扰物并实现语义感知的多视角一致性。<br>
◆提出空间-时间运动掩码生成模块，同时支持长期运动监测与短期瞬态动态捕捉，实现动态物体与静态背景的鲁棒有效解耦。<br>
◆设计遮挡感知的关键帧选择机制，以遮挡程度作为关键帧筛选的度量标准，提升全局束调整的效率与鲁棒性。<br>
◆引入多视角语义一致性模块，结合几何运动线索与语义先验，动态过滤不可靠观测，重建准确的静态场景几何结构。<br>
在TUM、Bonn和Wild-Mocap等动态基准数据集上的大量实验表明，该方法在长时动态室内环境中的轨迹估计与静态场景建图性能均优于现有动态RGB SLAM基线方法。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25642">EgoNav: Bridging Learned Waypoints and Geometry-Aware Local Control for Robust Indoor Navigation</a><p>EgoNav是面向室内机器人图像目标导航的层次化系统，旨在解决学习型路标预测器可能违反几何约束或偏离全局路径的难题。该系统通过语义分割生成可通行区域的候选路径点，并从几何安全性、方向一致性以及对学习先验的忠实度三个维度对其进行评分筛选，从而获得既保留导航直觉又满足物理可行性的精细化路标。在执行层面，本文提出了一种自适应局部路径规划器，能够根据路标精炼的结果动态调整规划参数，使机器人在狭窄空间中也能安全通行。<br>
核心创新点如下：<br>
◆ 提出层次化路标精炼框架，将学习型路标预测与基于几何约束的候选筛选相结合，有效缓解预测器输出违反物理约束的问题。<br>
◆ 设计多准则评分机制，从可通行区域语义分割中生成候选点，并综合几何安全、方向一致性和先验忠实度进行选择。<br>
◆ 引入自适应局部路径规划器，根据路标精炼结果动态调节规划参数，提升系统在复杂狭窄环境中的鲁棒性。<br>
◆ 在Habitat仿真平台和真实人形机器人上均验证了方法在成功率和路径效率方面优于现有基线。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23290">Spotter: Efficient Urban Visual Localization via Geo-Referenced Facade Landmarks in GPS-Degraded Environments</a><p>Spotter是一个针对城市GPS信号退化环境下的视觉定位框架，利用建筑立面作为可靠的全局地理参考，同时保留在可用时融合GPS信号的能力。<br>
◆ 离线阶段通过语义分割立面并结合多视角立体重深度与地图数据，从Google街景全景图构建紧凑的度量数据库<br>
◆ 运行时采用级联检索与几何验证流水线，实现细粒度全局相机定位的实时匹配<br>
◆ 发布了在巴塞罗那多个区域使用可穿戴智能眼镜采集的行人序列数据集作为基准<br>
◆ 在该数据集上，Spotter性能优于基于视觉里程计的基线方法，定位精度达到当前最优地图匹配方法的水平，同时帧率显著更高，整体框架适合边缘设备实时部署。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22679">Contextrast++: Robust Multi-Scale Contextual Contrastive Learning for Semantic Segmentation</a><p>Contextrast++是一种用于语义分割的鲁棒对比学习方法，旨在同时解决多尺度上下文建模与长尾分布两大难题。该方法由上下文对比学习（CCL）和边界感知负样本（BANE）采样两大核心组件构成。<br>
◆ 提出自适应融合模块，动态平衡局部与全局特征集成，增强上下文感知表征能力<br>
◆ 设计像素到锚点（PA）损失与锚点到锚点（AA）损失，前者利用多尺度融合特征改善表征学习，后者借助存储类别平衡代表性锚点的内存库，有效缓解长尾分布问题<br>
◆ 提出边界感知负样本（BANE）采样策略，从易误分类的边界区域选取困难负样本，细化分割细节<br>
在多个公开数据集上的广泛实验表明，Contextrast++显著优于现有基于对比学习的先进方法，且在推理阶段不引入额外计算开销。</p></td></tr>
<tr><td>2026.08.23</td><td><a href="https://arxiv.org/pdf/2608.28665">Understanding Temporal Semantic Stability in Open-Vocabulary UAV Perception through Metric 3D Fusion</a><p>无人机开放词汇分割在连续观测中常出现时间语义不一致问题。本文通过度量三维融合将逐帧预测关联到持久世界空间位置，系统研究开放词汇无人机感知中的时间语义稳定性。<br>
◆ 提出基于体素的评估框架，联合刻画最终语义一致性、语义信念漂移(SBD)、观测持久性(OP)及语义不确定性四个维度。<br>
◆ 强调观测持久性作为长时程语义可靠性评估的关键调节变量，揭示仅依赖聚合世界空间一致性指标会高估真实稳定性。<br>
实验在UAVid-3D数据集上验证，发现显著帧间语义闪烁现象，且结论在多种分割骨干网络、体素分辨率、几何关联与时间采样密度下保持一致。持续性分层分析表明，反复观测的体素暴露出更大语义分歧，而信念漂移随证据累积而下降。研究表明语义一致性必须与观测支持联合解读，才能准确反映长时程感知可靠性。</p></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21276">The Coastline as a Structural Constraint: Harnessing Scene Geometry for Autonomous Surface Vessel Localization</a><p>本文针对GPS拒止环境下自主水面船的定位问题，提出了两套互补的定位框架，充分挖掘海岸线与水面几何结构作为全局参考信息源的潜力。第一个框架基于LiDAR观测，通过水面几何估计船体的横滚、俯仰和升沉运动，并直接将岸线观测与卫星海岸线地图配准以恢复全局位置和航向。第二个框架仅依赖被动图像，利用语义分割检测岸线与地平线，从单目图像中推断岸线距离，并将短期局部子地图与卫星海岸线地图配准，在分层因子图中进行融合。<br>
◆创新点一：提出利用水面与岸线双重几何作为结构约束，实现LiDAR下姿态与全局位姿的联合估计。<br>
◆创新点二：设计仅依赖单目相机的海岸定位流程，通过几何推理从图像恢复岸线距离并构建局部子地图。<br>
◆创新点三：构建分层因子图融合机制，将岸线观测与卫星海岸线地图进行全局配准，有效抑制长期漂移。<br>
◆创新点四：验证了零样本基础模型在不同海岸环境中提取岸线观测的可靠性。在三个真实海岸数据集上的实验表明，LiDAR流程持续优于基线方法，单目架构保持有界长期漂移，证明海岸几何是GPS拒止下海上定位的可靠全局参考信息源。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16264">Cyclops: LiDAR as a Camera That Dreams in Color</a><p>论文提出Cyclops框架,通过将稀疏非重复扫描LiDAR强度数据转化为RGB视频,实现无需相机的全天候感知任务,有效弥合了LiDAR数据与RGB视觉模型之间的模态鸿沟,在低光和高动态范围场景中显著优于传统相机方案。<br>
◆利用冻结的预训练稠化模块,将稀疏LiDAR强度投影转化为密集表示,作为几何信息丰富的源条件输入。<br>
◆在潜空间采用Latent Bridge Matching (LBM)与学习的速度场,经少量ODE积分步骤即可将密集强度潜变量映射至目标RGB分布,大幅提升推理效率。<br>
◆通过时序注意力层注入先验帧上下文信息,有效缓解生成视频中的帧间闪烁现象。<br>
◆将速度场建模为可微终端奖励优化的策略,沿ODE轨迹进行反向传播以增强终端帧的生成保真度。<br>
◆在语义分割、车道检测和点云着色等多项任务上,所合成RGB使标准RGB感知模型在多种光照条件下均显著超越LiDAR基线与传统相机表现。</p></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.13095">Semantic Radiance Fields as Simulators for Spatial Reasoning in Real-World Scenes</a><p>这篇论文提出将语义辐射场（SRF）作为空间推理智能体的模拟器，以弥合合成模拟器语义真值精确但失真、现实重建模拟器外观真实但缺乏语义标注的鸿沟。研究人员通过将预训练视觉模型的二维语义分割提升到三维辐射场中，构建出一种能够同时编码几何、外观与类别语义的统一表征。<br>
◆ 创新点一：利用预训练模型的二维语义分割结果反投影到三维辐射场，实现几何、外观与语义信息的端到端联合编码。<br>
◆ 创新点二：SRF在单一表征内同时支持新视角合成、语义查询和自由空间占据查询，无需依赖多个独立模块。<br>
◆ 创新点三：仅需带位姿的RGB图像即可重建真实场景，使模拟器在保持真实外观的同时获得准确的逐类语义真值。<br>
◆ 创新点四：以果园苹果采摘任务为例，演示SRF可同时为物理引擎提供相机渲染、语义标注和占据空间信息。<br>
该方法为训练和评估空间推理模型提供了一种高效、可扩展的真实环境生成方案，在具身智能与三维场景理解领域具有重要应用价值。</p></td></tr>
<tr><td>2026.08.07</td><td><a href="https://arxiv.org/pdf/2608.07079">LifelongCrossNav: Persistent 3D Semantic Memory for Cross-Floor Multi-Object Navigation</a> · <a href="https://flageval-baai.github.io/LifelongCrossNavPage">代码</a><p>本文提出LifelongCrossNav框架,首次将持续性3D语义记忆与跨楼层导航统一用于序列多目标ObjectNav任务,解决了传统方法将二者分开处理的问题。<br>
◆核心创新是构建了共享的稀疏3D语义体素记忆,增量累积几何结构、可通行性状态和视觉语言特征,使后续目标查询可复用已有场景信息而无需重建地图。<br>
◆针对跨楼层导航提出支撑感知的3D可通行性映射、楼梯专用感知及方向感知的楼梯穿越机制,实现稳定的多楼层探索。<br>
◆设计了统一导航策略,协同处理同楼层前沿探索、实时与历史兴趣点检索、楼梯导航与目标物体接近等多种行为。<br>
◆同时发布HM3D-MFMON基准,包含必须完成至少一次楼层切换才能完成全部子任务的子集,专门评估跨楼层序列导航能力。实验表明该方法在多楼层场景中显著优于平面持续语义地图基线。</p></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.04425">SSC: A Verifiable Structured Representation for Bimanual Manipulation Labelling</a><p>本文提出了一种用于双手操作标注的可验证结构化表示方法SSC（Structured Subtask Chain），旨在解决长时序操作任务中子任务标注的可读性与自动验证之间的矛盾。SSC将演示分解为一系列结构化子任务模板（SST）条目，每个条目包含核心动作成分（主语、谓语、宾语）、灵活的修饰条件、独立的基座运动字段以及后置状态场景图。<br>
◆ 创新点一：设计了兼顾自然语言可读性与机器可验证性的状态转移表示格式，弥补了纯语言描述难以验证与刚性模板过度切分之间的空白。<br>
◆ 创新点二：构建了基于视觉-语言模型的三项辅助功能，包括将SST渲染为自然语言、依据四条状态转移规则检查链条逻辑一致性、以及通过查询级联补全未指定字段。<br>
◆ 创新点三：在BEHAVIOR-1K基准上实例化完整流程，完成50个任务、3条演示、2357个动作单元的标注，并系统评估了13个主流VLM作为验证器的性能，同时报告了标注异常情况，推动了该领域标注质量评估的发展。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29315">SGE: Semantically-Guided Exploration for Unstructured Environments via Image-Space Waypoint Sampling</a><details><summary>摘要</summary>SGE提出了一种面向地面车辆在非结构化环境中探索的模块化框架,其核心创新在于将像素级语义分割深度融合到基于采样的路径点选择与滚动时域路径优化中。该方法直接在图像空间评估候选探索目标,通过综合考虑地形可通行性、障碍物距离、感兴趣目标及深度探索奖励的语义感知效用函数,实现超越传统纯几何方法的探索决策。<br>
◆ 在图像空间直接进行语义感知的候选路点效用评估,集成可通行性、障碍接近度、目标语义与深度探索奖励<br>
◆ 采样路点投影到三维后通过实时旅行商问题(TSP)排序,实现滚动时域目标选择<br>
◆ 引入临时禁忌区域机制处理导航失败,以及基于图的回溯策略实现已探索区域的高效重定位<br>
◆ 支持语义任务偏好引导,这是纯几何方法无法实现的能力<br>
框架在标准化仿真基准上与前沿探索规划器对比表现出竞争力,并通过室内校园建筑、石灰岩矿和煤矿等多平台真实实验验证了跨场景的鲁棒性与适应性。</details></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29003">RoSe-SLAM: Robust Semantic-Aware Gaussian Splatting SLAM from Dynamic Monocular Videos</a><details><summary>摘要</summary>RoSe-SLAM针对动态非结构化环境中传统SLAM因静态假设导致的精度退化问题，提出了一种基于高斯泼溅的鲁棒语义感知单目SLAM系统，利用2D基础模型的语义特征实现对未标定单目输入的整体语义理解，从而在动态场景下实现精确的相机跟踪与高质量几何重建。系统将丰富的语义特征蒸馏到高斯场中，有效识别动态干扰物并实现语义感知的多视角一致性。<br>
◆提出空间-时间运动掩码生成模块，同时支持长期运动监测与短期瞬态动态捕捉，实现动态物体与静态背景的鲁棒有效解耦。<br>
◆设计遮挡感知的关键帧选择机制，以遮挡程度作为关键帧筛选的度量标准，提升全局束调整的效率与鲁棒性。<br>
◆引入多视角语义一致性模块，结合几何运动线索与语义先验，动态过滤不可靠观测，重建准确的静态场景几何结构。<br>
在TUM、Bonn和Wild-Mocap等动态基准数据集上的大量实验表明，该方法在长时动态室内环境中的轨迹估计与静态场景建图性能均优于现有动态RGB SLAM基线方法。</details></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25642">EgoNav: Bridging Learned Waypoints and Geometry-Aware Local Control for Robust Indoor Navigation</a><details><summary>摘要</summary>EgoNav是面向室内机器人图像目标导航的层次化系统，旨在解决学习型路标预测器可能违反几何约束或偏离全局路径的难题。该系统通过语义分割生成可通行区域的候选路径点，并从几何安全性、方向一致性以及对学习先验的忠实度三个维度对其进行评分筛选，从而获得既保留导航直觉又满足物理可行性的精细化路标。在执行层面，本文提出了一种自适应局部路径规划器，能够根据路标精炼的结果动态调整规划参数，使机器人在狭窄空间中也能安全通行。<br>
核心创新点如下：<br>
◆ 提出层次化路标精炼框架，将学习型路标预测与基于几何约束的候选筛选相结合，有效缓解预测器输出违反物理约束的问题。<br>
◆ 设计多准则评分机制，从可通行区域语义分割中生成候选点，并综合几何安全、方向一致性和先验忠实度进行选择。<br>
◆ 引入自适应局部路径规划器，根据路标精炼结果动态调节规划参数，提升系统在复杂狭窄环境中的鲁棒性。<br>
◆ 在Habitat仿真平台和真实人形机器人上均验证了方法在成功率和路径效率方面优于现有基线。</details></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23290">Spotter: Efficient Urban Visual Localization via Geo-Referenced Facade Landmarks in GPS-Degraded Environments</a><details><summary>摘要</summary>Spotter是一个针对城市GPS信号退化环境下的视觉定位框架，利用建筑立面作为可靠的全局地理参考，同时保留在可用时融合GPS信号的能力。<br>
◆ 离线阶段通过语义分割立面并结合多视角立体重深度与地图数据，从Google街景全景图构建紧凑的度量数据库<br>
◆ 运行时采用级联检索与几何验证流水线，实现细粒度全局相机定位的实时匹配<br>
◆ 发布了在巴塞罗那多个区域使用可穿戴智能眼镜采集的行人序列数据集作为基准<br>
◆ 在该数据集上，Spotter性能优于基于视觉里程计的基线方法，定位精度达到当前最优地图匹配方法的水平，同时帧率显著更高，整体框架适合边缘设备实时部署。</details></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22679">Contextrast++: Robust Multi-Scale Contextual Contrastive Learning for Semantic Segmentation</a><details><summary>摘要</summary>Contextrast++是一种用于语义分割的鲁棒对比学习方法，旨在同时解决多尺度上下文建模与长尾分布两大难题。该方法由上下文对比学习（CCL）和边界感知负样本（BANE）采样两大核心组件构成。<br>
◆ 提出自适应融合模块，动态平衡局部与全局特征集成，增强上下文感知表征能力<br>
◆ 设计像素到锚点（PA）损失与锚点到锚点（AA）损失，前者利用多尺度融合特征改善表征学习，后者借助存储类别平衡代表性锚点的内存库，有效缓解长尾分布问题<br>
◆ 提出边界感知负样本（BANE）采样策略，从易误分类的边界区域选取困难负样本，细化分割细节<br>
在多个公开数据集上的广泛实验表明，Contextrast++显著优于现有基于对比学习的先进方法，且在推理阶段不引入额外计算开销。</details></td></tr>
<tr><td>2026.08.23</td><td><a href="https://arxiv.org/pdf/2608.28665">Understanding Temporal Semantic Stability in Open-Vocabulary UAV Perception through Metric 3D Fusion</a><details><summary>摘要</summary>无人机开放词汇分割在连续观测中常出现时间语义不一致问题。本文通过度量三维融合将逐帧预测关联到持久世界空间位置，系统研究开放词汇无人机感知中的时间语义稳定性。<br>
◆ 提出基于体素的评估框架，联合刻画最终语义一致性、语义信念漂移(SBD)、观测持久性(OP)及语义不确定性四个维度。<br>
◆ 强调观测持久性作为长时程语义可靠性评估的关键调节变量，揭示仅依赖聚合世界空间一致性指标会高估真实稳定性。<br>
实验在UAVid-3D数据集上验证，发现显著帧间语义闪烁现象，且结论在多种分割骨干网络、体素分辨率、几何关联与时间采样密度下保持一致。持续性分层分析表明，反复观测的体素暴露出更大语义分歧，而信念漂移随证据累积而下降。研究表明语义一致性必须与观测支持联合解读，才能准确反映长时程感知可靠性。</details></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21276">The Coastline as a Structural Constraint: Harnessing Scene Geometry for Autonomous Surface Vessel Localization</a><details><summary>摘要</summary>本文针对GPS拒止环境下自主水面船的定位问题，提出了两套互补的定位框架，充分挖掘海岸线与水面几何结构作为全局参考信息源的潜力。第一个框架基于LiDAR观测，通过水面几何估计船体的横滚、俯仰和升沉运动，并直接将岸线观测与卫星海岸线地图配准以恢复全局位置和航向。第二个框架仅依赖被动图像，利用语义分割检测岸线与地平线，从单目图像中推断岸线距离，并将短期局部子地图与卫星海岸线地图配准，在分层因子图中进行融合。<br>
◆创新点一：提出利用水面与岸线双重几何作为结构约束，实现LiDAR下姿态与全局位姿的联合估计。<br>
◆创新点二：设计仅依赖单目相机的海岸定位流程，通过几何推理从图像恢复岸线距离并构建局部子地图。<br>
◆创新点三：构建分层因子图融合机制，将岸线观测与卫星海岸线地图进行全局配准，有效抑制长期漂移。<br>
◆创新点四：验证了零样本基础模型在不同海岸环境中提取岸线观测的可靠性。在三个真实海岸数据集上的实验表明，LiDAR流程持续优于基线方法，单目架构保持有界长期漂移，证明海岸几何是GPS拒止下海上定位的可靠全局参考信息源。</details></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16264">Cyclops: LiDAR as a Camera That Dreams in Color</a><details><summary>摘要</summary>论文提出Cyclops框架,通过将稀疏非重复扫描LiDAR强度数据转化为RGB视频,实现无需相机的全天候感知任务,有效弥合了LiDAR数据与RGB视觉模型之间的模态鸿沟,在低光和高动态范围场景中显著优于传统相机方案。<br>
◆利用冻结的预训练稠化模块,将稀疏LiDAR强度投影转化为密集表示,作为几何信息丰富的源条件输入。<br>
◆在潜空间采用Latent Bridge Matching (LBM)与学习的速度场,经少量ODE积分步骤即可将密集强度潜变量映射至目标RGB分布,大幅提升推理效率。<br>
◆通过时序注意力层注入先验帧上下文信息,有效缓解生成视频中的帧间闪烁现象。<br>
◆将速度场建模为可微终端奖励优化的策略,沿ODE轨迹进行反向传播以增强终端帧的生成保真度。<br>
◆在语义分割、车道检测和点云着色等多项任务上,所合成RGB使标准RGB感知模型在多种光照条件下均显著超越LiDAR基线与传统相机表现。</details></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.13095">Semantic Radiance Fields as Simulators for Spatial Reasoning in Real-World Scenes</a><details><summary>摘要</summary>这篇论文提出将语义辐射场（SRF）作为空间推理智能体的模拟器，以弥合合成模拟器语义真值精确但失真、现实重建模拟器外观真实但缺乏语义标注的鸿沟。研究人员通过将预训练视觉模型的二维语义分割提升到三维辐射场中，构建出一种能够同时编码几何、外观与类别语义的统一表征。<br>
◆ 创新点一：利用预训练模型的二维语义分割结果反投影到三维辐射场，实现几何、外观与语义信息的端到端联合编码。<br>
◆ 创新点二：SRF在单一表征内同时支持新视角合成、语义查询和自由空间占据查询，无需依赖多个独立模块。<br>
◆ 创新点三：仅需带位姿的RGB图像即可重建真实场景，使模拟器在保持真实外观的同时获得准确的逐类语义真值。<br>
◆ 创新点四：以果园苹果采摘任务为例，演示SRF可同时为物理引擎提供相机渲染、语义标注和占据空间信息。<br>
该方法为训练和评估空间推理模型提供了一种高效、可扩展的真实环境生成方案，在具身智能与三维场景理解领域具有重要应用价值。</details></td></tr>
<tr><td>2026.08.07</td><td><a href="https://arxiv.org/pdf/2608.07079">LifelongCrossNav: Persistent 3D Semantic Memory for Cross-Floor Multi-Object Navigation</a> · <a href="https://flageval-baai.github.io/LifelongCrossNavPage">代码</a><details><summary>摘要</summary>本文提出LifelongCrossNav框架,首次将持续性3D语义记忆与跨楼层导航统一用于序列多目标ObjectNav任务,解决了传统方法将二者分开处理的问题。<br>
◆核心创新是构建了共享的稀疏3D语义体素记忆,增量累积几何结构、可通行性状态和视觉语言特征,使后续目标查询可复用已有场景信息而无需重建地图。<br>
◆针对跨楼层导航提出支撑感知的3D可通行性映射、楼梯专用感知及方向感知的楼梯穿越机制,实现稳定的多楼层探索。<br>
◆设计了统一导航策略,协同处理同楼层前沿探索、实时与历史兴趣点检索、楼梯导航与目标物体接近等多种行为。<br>
◆同时发布HM3D-MFMON基准,包含必须完成至少一次楼层切换才能完成全部子任务的子集,专门评估跨楼层序列导航能力。实验表明该方法在多楼层场景中显著优于平面持续语义地图基线。</details></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.04425">SSC: A Verifiable Structured Representation for Bimanual Manipulation Labelling</a><details><summary>摘要</summary>本文提出了一种用于双手操作标注的可验证结构化表示方法SSC（Structured Subtask Chain），旨在解决长时序操作任务中子任务标注的可读性与自动验证之间的矛盾。SSC将演示分解为一系列结构化子任务模板（SST）条目，每个条目包含核心动作成分（主语、谓语、宾语）、灵活的修饰条件、独立的基座运动字段以及后置状态场景图。<br>
◆ 创新点一：设计了兼顾自然语言可读性与机器可验证性的状态转移表示格式，弥补了纯语言描述难以验证与刚性模板过度切分之间的空白。<br>
◆ 创新点二：构建了基于视觉-语言模型的三项辅助功能，包括将SST渲染为自然语言、依据四条状态转移规则检查链条逻辑一致性、以及通过查询级联补全未指定字段。<br>
◆ 创新点三：在BEHAVIOR-1K基准上实例化完整流程，完成50个任务、3条演示、2357个动作单元的标注，并系统评估了13个主流VLM作为验证器的性能，同时报告了标注异常情况，推动了该领域标注质量评估的发展。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-07">2026-07 · 10 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 10 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2608.00284">Hybrid Attention Estimation Pipeline for Adaptive HRI Using an Expressive Robotic Head</a><p>本文提出一种基于InMoov仿生机器人头部的混合视觉注意力估计管道，应用于人机交互中的自适应行为调控。该方法将快速几何感知层与基于视觉语言模型的语义感知层解耦并行：几何层提供高频人脸和头部姿态信息用于时间节奏控制，语义层仅输入第一人称图像即可输出注视机器人、使用手机或注意力分散等上下文标签。两层信号通过有限状态机融合，实现激活、等待、交互恢复和返回休眠等自适应交互策略。实验在10名参与者40次试验中验证，系统能够可靠启动交互，并在自适应干扰条件下表现出稳定的暂停行为，同时两层输出信息互为补充且非冗余。<br>
◆创新点一：提出几何与语义解耦的双层混合注意力估计架构，二者输出互补且不冗余。<br>
◆创新点二：将视觉语言模型作为独立语义感知模块，无需定制训练即可识别多类注意力上下文。<br>
◆创新点三：通过有限状态机将注意力信号映射为可解释的自适应人机交互调控策略。</p></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.28623">PAC-MAN: Perception-Aware CBF-RL for Whole-Body Safety in Humanoid Dodgeball</a><p>核心贡献：论文提出PAC-MAN框架，将控制屏障函数（CBF）安全约束与真实部署场景的机载感知相结合，用于人形机器人的全身躲避球任务，弥合了训练时特权状态与部署时机载视觉之间的差距。<br>
◆ 提出感知感知的CBF-RL框架，使策略仅依靠头戴相机的分割深度图像即可完成躲避，验证了固定机载相机的充足性。<br>
◆ 设计联合CBF与连杆CBF两种安全结构，并系统分析感知可观测性对屏障效能的影响，发现联合CBF在球状态精确时最优，而在固定相机下性能下降。<br>
◆ 引入对抗运动先验正则化，生成自然且具备规避反射的全身动作，并通过任意连杆接触基准进行严格评估。<br>
◆ 零样本将轻量级Link-CBF策略部署到Unitree G1真实机器人，在95%的投球中成功躲避，并能通过语义分割区分不同球类，展示了实际鲁棒性。</p></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.26165">DVPSFormer: Efficient Online Depth-aware Video Panoptic Segmentation for Autonomous Driving</a> · <a href="https://royyang0714.github.io/DVPSFormer">代码</a><p>这篇论文提出了DVPSFormer，一种面向自动驾驶的在线深度感知视频全景分割统一架构，旨在解决现有方法计算开销大、依赖多阶段流水线或离线跟踪、难以满足实时决策需求的问题。<br>
◆ 提出显式场景离散化（ESD）机制，利用分割查询表征前景与背景区域，并结合离散到连续（D2C）深度头在单次前向传播中解码度量深度，紧密耦合语义与几何学习并显著降低延迟。<br>
◆ 提出在线多数投票（OMV）机制，利用时序一致性在实例跟踪过程中精化分类结果。<br>
◆ 在Cityscapes-DVPS和SemKITTI-DVPS基准上取得新的最优性能，提供了一种简洁高效的在线机器人感知方案。</p></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.14675">An Intelligent-Cloud Edge Multimodal Interaction System for Robots</a><p>本文针对复杂环境下机器人人机交互面临的挑战，提出了一种云-边端多模态交互系统框架。该框架将增强型YOLO手势检测器与协同工作的大语言模型(LLM)和视觉语言模型(VLM)智能体相结合，在云端完成手势检测、场景理解、多模态融合与动作规划，而边缘端TonyPi机器人负责数据采集、通信与动作执行。系统在公开手势数据集和自建数据集上分别取得了98.9%和95.0%的精确率，并在30名参与者评估中获得3.69/5的平均满意度，验证了整体方案的可行性。<br>
本文的核心创新点如下：<br>
◆ 提出YOLO-DC手势检测器，在颈部网络引入卷积块注意力模块(CBAM)以增强特征判别能力，同时将边界框回归损失替换为DIoU损失，提升了对小目标或部分遮挡手势的定位精度。<br>
◆ 构建云-边端协同的多模态交互架构，将LLM与VLM智能体进行功能分工与协调，实现了手势检测、场景理解与任务规划的高效融合，有效缓解了机器人机载算力受限的问题。<br>
◆ 设计面向真实机器人平台的端到端交互流程，并通过单动作、复合动作及视觉依赖任务的分层评估，系统性地验证了框架在不同复杂度任务下的鲁棒性与实用性。</p></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.16012">DPNeXt: A Lightweight Multi-Scale Feature Fusion Framework for Efficient ViT-Based Multi-Task Dense Prediction</a> · <a href="https://github.com/kangjehun/DPNeXt">代码</a><p>本文针对机器人感知系统中多任务密集预测(语义分割与深度估计)的解码瓶颈,提出轻量化框架DPNeXt,在多个基准上取得领先性能并显著降低参数量。<br>
◆ 提出DPNeXt解码器,采用双路深度可分离倒置瓶颈结构,实现以融合为中心的解码与独立任务模块化,高效利用冻结的视觉基础模型特征。<br>
◆ 设计多任务边界引导(MTBG)策略,通过对称的边界聚焦监督缓解任务间负迁移,无需额外标注或推理开销即可增强几何一致性。<br>
实验表明,DPNeXt-S在Cityscapes上超越此前最优多任务模型,DPNeXt-B在NYUv2上同时取得最佳分割与深度估计结果。<br>
相比标准DPT,DPNeXt-S可训练参数量减少78.6%,并在资源受限的笔记本硬件上实现最快的推理速度。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13624">From Language to Navigation Goals: A Vision-Language Approach for Semantic Navigation of Mobile Robots Using RGB-D Perception</a><p>本文提出了一种基于自然语言驱动的移动机器人语义导航框架，核心目标是将用户的口头指令转化为可执行的目标位置并自主导航至目标处。系统采用模块化的ROS 2架构，将语言理解、RGB-D视觉感知和Nav2导航栈有机结合，通过配置话题和服务即可跨平台部署。给定如&quot;去邮箱&quot;这类自然语言指令后，框架首先识别所引用的目标物体，再利用深度相机估计其空间位置，最终生成导航目标并执行。<br>
◆创新点在于将大语言模型语义解析与实时RGB-D视觉定位深度融合，实现了从自由文本到物理空间动作的端到端映射。<br>
◆第二个创新点体现在框架的高度模块化与可移植性，仅需话题配置即可适配TurtleBot3 Waffle和Unitree Go2等异构平台。<br>
◆第三个创新点是系统不仅支持直接命令，还能理解上下文请求并生成自然语言反馈，为非专家用户提供了直观的人机交互范式。实验在仿真和真实环境中均验证了系统的可行性与鲁棒性。</p></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.12065">Enabling 24-hour Agricultural Robotics: Unsupervised Day-to-Night Cross-Modal Image Translation for Nighttime Visual Navigation</a> · <a href="https://github.com/mamorobel/AgriNight">代码</a><p>本论文针对农业机器人夜间视觉导航中标注数据稀缺的问题，提出了一套完整的解决方案。研究的核心是无监督的昼夜跨模态图像翻译框架，能够将白天的RGB植物行图像转换为近红外夜间图像，从而复用白天标注训练夜间感知模型。该方法通过集成预训练的CLIP模型来保持翻译过程中的语义一致性，并引入可见性掩码以适应近红外照明在夜间的有限有效范围。<br>
◆ 提出无需像素级监督的白天到夜间无监督跨模态图像翻译框架，实现白天语义标签直接复用训练夜间感知模型。<br>
◆ 引入预训练CLIP模型，在图像翻译过程中保持语义一致性，确保关键作物和行间结构不丢失。<br>
◆ 设计可见性掩码机制，专门处理近红外照明在夜间场景中有效范围有限的问题。<br>
◆ 发布AgriNight数据集，包含428张白天和549张夜间图像及其像素级语义标注，成为首个夜间农业视觉导航基准。<br>
◆ 开展真实机器人的夜间自主导航实验，验证了所提方法在下游语义分割和实际部署中的有效性。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.05122">Green for Go, Red for No: Visual Grounding via Semantic Segmentation for VLA Navigation Policies</a><p>本文针对视觉-语言-动作(VLA)导航模型易受感知干扰和场景歧义影响的问题,首次对视觉接地方法在VLA导航策略中的效果进行了实证评估。研究提出了一种基于语义分割的实时接地方法,利用SegFormer将可通行区域标记为绿色、不可通行区域标记为红色,并考察了仅观测分割和观测-目标联合增强两种变体。在OmniVLA与Grand Tour数据集上的实验表明,视觉接地使最远路点的平均误差降低27%至44%,且指令越长改善越显著,但对图像目标几乎无提升。归一化误差分析揭示,接地主要起到轨迹长度正则化的作用,可使预测路径长度缩短30%,但并未提升单位距离内的推理能力。<br>
◆首次系统评估视觉接地对VLA导航策略的提升效果。<br>
◆提出基于SegFormer的实时语义分割接地方法,通过绿/红颜色编码直观区分可通行区域。<br>
◆设计观测分割与观测-目标联合增强两种接地变体,实现即插即用且无需模型重训练。<br>
◆发现接地作为轨迹长度正则化器,通过缩短预测路径而非改进逐点推理来降低导航误差。<br>
◆揭示该方法在分布外指令场景下存在局限,无法弥补训练信号的缺失。</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03553">iVISION-2DCD: A Long-Term Change Detection Dataset for Large-Scale Outdoor Construction Monitoring</a><p>本文针对建筑工地自动化监测中二维变化检测缺乏公开基准的难题,提出了大规模合成数据集iVISION-2DCD。该数据集基于稠密LiDAR点云生成,提供照片级真实感图像和精确变化标注,系统性定义了视点鲁棒的2DCD任务。<br>
◆ 利用合成数据生成方法规避无人机在建筑工地作业的安全限制与视角受限问题,实现大规模数据制备<br>
◆ 提出新颖的视图合成技术,有效解决双时相对齐和视点多样性等核心挑战<br>
◆ 设计半自动语义分割与变化标签生成流程,在保证标注精度的同时保留真实世界的困难样本<br>
基准评估实验表明,当前最先进的2DCD算法在该数据集上仍面临显著挑战,为计算机视觉和机器人社区提供了新的研究方向。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.00978">Privacy-Preserving Depth-Only Open-Vocabulary 3D Semantic Segmentation Via Uncertainty-Guided Test-Time Optimization</a><p>本文针对隐私保护场景下深度图三维语义分割的开放词汇识别难题，提出了一种无需额外训练的不确定性引导测试时优化框架UTTO。现有的开放词汇三维语义分割方法大多依赖RGB图像提供语义线索，容易泄露隐私敏感的视觉信息，而仅使用深度几何又因缺乏外观线索导致语义预测不确定、可靠性差。UTTO的核心思想是将模型预测的不确定性转化为引导信号，自动识别出不可靠的语义响应区域，并结合基础模型提供的语义先验进行正则化优化，从而在测试阶段持续提升分割质量。<br>
◆ 提出隐私保护条件下深度图驱动的开放词汇三维语义分割新任务设定，摆脱对RGB图像的依赖。<br>
◆ 设计不确定性引导机制，将预测不确定性转化为识别不可靠语义响应的有效信号。<br>
◆ 引入基础模型语义先验对不可靠区域进行正则化精炼，无需额外训练即可优化分割结果。<br>
◆ 在ScanNet20、ScanNet40和ScanNet200等多个基准上一致超越代表性基线方法。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2608.00284">Hybrid Attention Estimation Pipeline for Adaptive HRI Using an Expressive Robotic Head</a><details><summary>摘要</summary>本文提出一种基于InMoov仿生机器人头部的混合视觉注意力估计管道，应用于人机交互中的自适应行为调控。该方法将快速几何感知层与基于视觉语言模型的语义感知层解耦并行：几何层提供高频人脸和头部姿态信息用于时间节奏控制，语义层仅输入第一人称图像即可输出注视机器人、使用手机或注意力分散等上下文标签。两层信号通过有限状态机融合，实现激活、等待、交互恢复和返回休眠等自适应交互策略。实验在10名参与者40次试验中验证，系统能够可靠启动交互，并在自适应干扰条件下表现出稳定的暂停行为，同时两层输出信息互为补充且非冗余。<br>
◆创新点一：提出几何与语义解耦的双层混合注意力估计架构，二者输出互补且不冗余。<br>
◆创新点二：将视觉语言模型作为独立语义感知模块，无需定制训练即可识别多类注意力上下文。<br>
◆创新点三：通过有限状态机将注意力信号映射为可解释的自适应人机交互调控策略。</details></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.28623">PAC-MAN: Perception-Aware CBF-RL for Whole-Body Safety in Humanoid Dodgeball</a><details><summary>摘要</summary>核心贡献：论文提出PAC-MAN框架，将控制屏障函数（CBF）安全约束与真实部署场景的机载感知相结合，用于人形机器人的全身躲避球任务，弥合了训练时特权状态与部署时机载视觉之间的差距。<br>
◆ 提出感知感知的CBF-RL框架，使策略仅依靠头戴相机的分割深度图像即可完成躲避，验证了固定机载相机的充足性。<br>
◆ 设计联合CBF与连杆CBF两种安全结构，并系统分析感知可观测性对屏障效能的影响，发现联合CBF在球状态精确时最优，而在固定相机下性能下降。<br>
◆ 引入对抗运动先验正则化，生成自然且具备规避反射的全身动作，并通过任意连杆接触基准进行严格评估。<br>
◆ 零样本将轻量级Link-CBF策略部署到Unitree G1真实机器人，在95%的投球中成功躲避，并能通过语义分割区分不同球类，展示了实际鲁棒性。</details></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.26165">DVPSFormer: Efficient Online Depth-aware Video Panoptic Segmentation for Autonomous Driving</a> · <a href="https://royyang0714.github.io/DVPSFormer">代码</a><details><summary>摘要</summary>这篇论文提出了DVPSFormer，一种面向自动驾驶的在线深度感知视频全景分割统一架构，旨在解决现有方法计算开销大、依赖多阶段流水线或离线跟踪、难以满足实时决策需求的问题。<br>
◆ 提出显式场景离散化（ESD）机制，利用分割查询表征前景与背景区域，并结合离散到连续（D2C）深度头在单次前向传播中解码度量深度，紧密耦合语义与几何学习并显著降低延迟。<br>
◆ 提出在线多数投票（OMV）机制，利用时序一致性在实例跟踪过程中精化分类结果。<br>
◆ 在Cityscapes-DVPS和SemKITTI-DVPS基准上取得新的最优性能，提供了一种简洁高效的在线机器人感知方案。</details></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.14675">An Intelligent-Cloud Edge Multimodal Interaction System for Robots</a><details><summary>摘要</summary>本文针对复杂环境下机器人人机交互面临的挑战，提出了一种云-边端多模态交互系统框架。该框架将增强型YOLO手势检测器与协同工作的大语言模型(LLM)和视觉语言模型(VLM)智能体相结合，在云端完成手势检测、场景理解、多模态融合与动作规划，而边缘端TonyPi机器人负责数据采集、通信与动作执行。系统在公开手势数据集和自建数据集上分别取得了98.9%和95.0%的精确率，并在30名参与者评估中获得3.69/5的平均满意度，验证了整体方案的可行性。<br>
本文的核心创新点如下：<br>
◆ 提出YOLO-DC手势检测器，在颈部网络引入卷积块注意力模块(CBAM)以增强特征判别能力，同时将边界框回归损失替换为DIoU损失，提升了对小目标或部分遮挡手势的定位精度。<br>
◆ 构建云-边端协同的多模态交互架构，将LLM与VLM智能体进行功能分工与协调，实现了手势检测、场景理解与任务规划的高效融合，有效缓解了机器人机载算力受限的问题。<br>
◆ 设计面向真实机器人平台的端到端交互流程，并通过单动作、复合动作及视觉依赖任务的分层评估，系统性地验证了框架在不同复杂度任务下的鲁棒性与实用性。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.16012">DPNeXt: A Lightweight Multi-Scale Feature Fusion Framework for Efficient ViT-Based Multi-Task Dense Prediction</a> · <a href="https://github.com/kangjehun/DPNeXt">代码</a><details><summary>摘要</summary>本文针对机器人感知系统中多任务密集预测(语义分割与深度估计)的解码瓶颈,提出轻量化框架DPNeXt,在多个基准上取得领先性能并显著降低参数量。<br>
◆ 提出DPNeXt解码器,采用双路深度可分离倒置瓶颈结构,实现以融合为中心的解码与独立任务模块化,高效利用冻结的视觉基础模型特征。<br>
◆ 设计多任务边界引导(MTBG)策略,通过对称的边界聚焦监督缓解任务间负迁移,无需额外标注或推理开销即可增强几何一致性。<br>
实验表明,DPNeXt-S在Cityscapes上超越此前最优多任务模型,DPNeXt-B在NYUv2上同时取得最佳分割与深度估计结果。<br>
相比标准DPT,DPNeXt-S可训练参数量减少78.6%,并在资源受限的笔记本硬件上实现最快的推理速度。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13624">From Language to Navigation Goals: A Vision-Language Approach for Semantic Navigation of Mobile Robots Using RGB-D Perception</a><details><summary>摘要</summary>本文提出了一种基于自然语言驱动的移动机器人语义导航框架，核心目标是将用户的口头指令转化为可执行的目标位置并自主导航至目标处。系统采用模块化的ROS 2架构，将语言理解、RGB-D视觉感知和Nav2导航栈有机结合，通过配置话题和服务即可跨平台部署。给定如&quot;去邮箱&quot;这类自然语言指令后，框架首先识别所引用的目标物体，再利用深度相机估计其空间位置，最终生成导航目标并执行。<br>
◆创新点在于将大语言模型语义解析与实时RGB-D视觉定位深度融合，实现了从自由文本到物理空间动作的端到端映射。<br>
◆第二个创新点体现在框架的高度模块化与可移植性，仅需话题配置即可适配TurtleBot3 Waffle和Unitree Go2等异构平台。<br>
◆第三个创新点是系统不仅支持直接命令，还能理解上下文请求并生成自然语言反馈，为非专家用户提供了直观的人机交互范式。实验在仿真和真实环境中均验证了系统的可行性与鲁棒性。</details></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.12065">Enabling 24-hour Agricultural Robotics: Unsupervised Day-to-Night Cross-Modal Image Translation for Nighttime Visual Navigation</a> · <a href="https://github.com/mamorobel/AgriNight">代码</a><details><summary>摘要</summary>本论文针对农业机器人夜间视觉导航中标注数据稀缺的问题，提出了一套完整的解决方案。研究的核心是无监督的昼夜跨模态图像翻译框架，能够将白天的RGB植物行图像转换为近红外夜间图像，从而复用白天标注训练夜间感知模型。该方法通过集成预训练的CLIP模型来保持翻译过程中的语义一致性，并引入可见性掩码以适应近红外照明在夜间的有限有效范围。<br>
◆ 提出无需像素级监督的白天到夜间无监督跨模态图像翻译框架，实现白天语义标签直接复用训练夜间感知模型。<br>
◆ 引入预训练CLIP模型，在图像翻译过程中保持语义一致性，确保关键作物和行间结构不丢失。<br>
◆ 设计可见性掩码机制，专门处理近红外照明在夜间场景中有效范围有限的问题。<br>
◆ 发布AgriNight数据集，包含428张白天和549张夜间图像及其像素级语义标注，成为首个夜间农业视觉导航基准。<br>
◆ 开展真实机器人的夜间自主导航实验，验证了所提方法在下游语义分割和实际部署中的有效性。</details></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.05122">Green for Go, Red for No: Visual Grounding via Semantic Segmentation for VLA Navigation Policies</a><details><summary>摘要</summary>本文针对视觉-语言-动作(VLA)导航模型易受感知干扰和场景歧义影响的问题,首次对视觉接地方法在VLA导航策略中的效果进行了实证评估。研究提出了一种基于语义分割的实时接地方法,利用SegFormer将可通行区域标记为绿色、不可通行区域标记为红色,并考察了仅观测分割和观测-目标联合增强两种变体。在OmniVLA与Grand Tour数据集上的实验表明,视觉接地使最远路点的平均误差降低27%至44%,且指令越长改善越显著,但对图像目标几乎无提升。归一化误差分析揭示,接地主要起到轨迹长度正则化的作用,可使预测路径长度缩短30%,但并未提升单位距离内的推理能力。<br>
◆首次系统评估视觉接地对VLA导航策略的提升效果。<br>
◆提出基于SegFormer的实时语义分割接地方法,通过绿/红颜色编码直观区分可通行区域。<br>
◆设计观测分割与观测-目标联合增强两种接地变体,实现即插即用且无需模型重训练。<br>
◆发现接地作为轨迹长度正则化器,通过缩短预测路径而非改进逐点推理来降低导航误差。<br>
◆揭示该方法在分布外指令场景下存在局限,无法弥补训练信号的缺失。</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03553">iVISION-2DCD: A Long-Term Change Detection Dataset for Large-Scale Outdoor Construction Monitoring</a><details><summary>摘要</summary>本文针对建筑工地自动化监测中二维变化检测缺乏公开基准的难题,提出了大规模合成数据集iVISION-2DCD。该数据集基于稠密LiDAR点云生成,提供照片级真实感图像和精确变化标注,系统性定义了视点鲁棒的2DCD任务。<br>
◆ 利用合成数据生成方法规避无人机在建筑工地作业的安全限制与视角受限问题,实现大规模数据制备<br>
◆ 提出新颖的视图合成技术,有效解决双时相对齐和视点多样性等核心挑战<br>
◆ 设计半自动语义分割与变化标签生成流程,在保证标注精度的同时保留真实世界的困难样本<br>
基准评估实验表明,当前最先进的2DCD算法在该数据集上仍面临显著挑战,为计算机视觉和机器人社区提供了新的研究方向。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.00978">Privacy-Preserving Depth-Only Open-Vocabulary 3D Semantic Segmentation Via Uncertainty-Guided Test-Time Optimization</a><details><summary>摘要</summary>本文针对隐私保护场景下深度图三维语义分割的开放词汇识别难题，提出了一种无需额外训练的不确定性引导测试时优化框架UTTO。现有的开放词汇三维语义分割方法大多依赖RGB图像提供语义线索，容易泄露隐私敏感的视觉信息，而仅使用深度几何又因缺乏外观线索导致语义预测不确定、可靠性差。UTTO的核心思想是将模型预测的不确定性转化为引导信号，自动识别出不可靠的语义响应区域，并结合基础模型提供的语义先验进行正则化优化，从而在测试阶段持续提升分割质量。<br>
◆ 提出隐私保护条件下深度图驱动的开放词汇三维语义分割新任务设定，摆脱对RGB图像的依赖。<br>
◆ 设计不确定性引导机制，将预测不确定性转化为识别不可靠语义响应的有效信号。<br>
◆ 引入基础模型语义先验对不可靠区域进行正则化精炼，无需额外训练即可优化分割结果。<br>
◆ 在ScanNet20、ScanNet40和ScanNet200等多个基准上一致超越代表性基线方法。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 1 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 1 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.27317">OctoSense: Self-Supervised Learning for Multimodal Robot Perception</a><p>本文提出OctoSense，一个面向机器人多模态感知的开源传感器平台和自监督学习框架。其核心是构建了集成立体RGB、事件相机、LiDAR、热成像、IMU、RTK-GPS及本体感知（汽车CAN总线和四足机器人关节角度）的异构传感器套件，并发布了59小时跨昼夜、多场景的时间同步数据集，特别包含传感器严重退化的情况。<br>
◆ 提出多模态自监督学习框架，采用&quot;晚期融合&quot;掩码自编码器架构，通过模态专用分词器处理不同传感器在时空特性、频率、延迟和噪声上的差异。<br>
◆ 设计模态专用token缓存机制，可在推理时实时处理新到来的异构测量数据，显著提升流式推理效率。<br>
◆ 推理速度极快，在NVIDIA 5090上仅需6.68毫秒，在Orin NX上也只需112毫秒。<br>
◆ 在光流、深度估计、语义分割、自运动（平移、旋转、转向角）等任务上优于现有纯图像基础模型。<br>
◆ 在夜间及传感器退化场景下仍能保持鲁棒预测能力，展现了多模态融合的实用价值。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.27317">OctoSense: Self-Supervised Learning for Multimodal Robot Perception</a><details><summary>摘要</summary>本文提出OctoSense，一个面向机器人多模态感知的开源传感器平台和自监督学习框架。其核心是构建了集成立体RGB、事件相机、LiDAR、热成像、IMU、RTK-GPS及本体感知（汽车CAN总线和四足机器人关节角度）的异构传感器套件，并发布了59小时跨昼夜、多场景的时间同步数据集，特别包含传感器严重退化的情况。<br>
◆ 提出多模态自监督学习框架，采用&quot;晚期融合&quot;掩码自编码器架构，通过模态专用分词器处理不同传感器在时空特性、频率、延迟和噪声上的差异。<br>
◆ 设计模态专用token缓存机制，可在推理时实时处理新到来的异构测量数据，显著提升流式推理效率。<br>
◆ 推理速度极快，在NVIDIA 5090上仅需6.68毫秒，在Orin NX上也只需112毫秒。<br>
◆ 在光流、深度估计、语义分割、自运动（平移、旋转、转向角）等任务上优于现有纯图像基础模型。<br>
◆ 在夜间及传感器退化场景下仍能保持鲁棒预测能力，展现了多模态融合的实用价值。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
