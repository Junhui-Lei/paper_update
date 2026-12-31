# VLN

[← 全部分组](../archive.md) · 共 **524** 篇

<details>
<summary><strong>展开本组摘要</strong> · 524 篇</summary>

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
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32189">TriNav-UAV: Benchmarking Task-Dependent Behavior in Aerial Vision-Language Navigation</a><p>本文针对室内空中视觉语言导航中三类任务（类别目标导航、实例目标导航、路线跟随导航）通常在不同场景中独立评估、难以区分目标语义与场景变化对智能体行为影响的问题，提出了统一基准TriNav-UAV及导航框架HOVER。<br>
◆ 构建TriNav-UAV统一基准，通过配对轨迹将三类任务连接起来，提供同步的前视RGB-D与全向LiDAR观测，并附带轨迹对齐的物体状态关联信息。<br>
◆ 通过在不同任务间匹配场景与初始位姿，在物理条件固定的前提下隔离物体语义变化对智能体动作的影响，从而 disentangle 目标语义与场景变化的作用。<br>
◆ 行为评估发现，智能体虽能在不同任务要求下识别目标，却难以将目标识别转化为符合任务需求的导航决策，揭示了识别与决策之间的鸿沟。<br>
◆ 提出HOVER框架，利用互补的RGB-D与LiDAR信息生成任务条件化的空间证据先验，用以引导导航策略。<br>
◆ 在未见场景上的大量实验表明，HOVER在不同架构下均能提升导航性能，代码与数据集将公开释放。</p></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.11564">GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation</a><p>GEAR-Nav针对视觉语言导航VLA模型依赖昂贵机器人演示、且野外视频缺乏动作与目标标注的问题，提出利用无标注自我中心视频适配预训练VLA进行目标导航的方法。<br>
◆ 通过离线三维重建与度量目标定位构建解析训练能量，涵盖避碰、间隙、到达目标、进度和运动平滑五项约束。<br>
◆ 训练预言机对候选路径的路径点求能量梯度，并用线搜索选择修正步，动作头学习这些路径点更新以迭代精化采样初始路径。<br>
◆ 采用迭代数据集聚合，在模型诱导的中间路径上收集几何监督，扩展轨迹生成全过程的训练覆盖。<br>
◆ 将几何目标中的空间推理蒸馏进动作头，推理时仅用RGB观测和导航目标，无需场景重建、距离图或能量监督。<br>
◆ 在300对帧—目标上，14步精化将中位终点距离从8.87米降至1.26米；Isaac Sim成功率89.0%，真实世界无接触无安全干预成功率86.7%，无碰撞试验中平均最小间隙比VEGA高6.7厘米。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30655">AeroDive: Skydive as a Zero-Shot Pilot for Aerial Vision-Language Navigation</a> · <a href="https://github.com/Admire-ljb/AeroDive">代码</a><p>论文针对空中视觉语言导航中地标常在目标细节可见前离开视野的问题，提出零样本框架AeroDive，使Skydive能作为机器人代理操控模拟无人机完成导航。<br>
◆ 方法上，AeroDive将五个同步视图与运动反馈结合，让Skydive根据语言指令规划短路径、选择下降地点并做深度引导下降，靠近后决定是否停止。<br>
◆ 为支持连续飞行，作者从飞行员最早能融合所需视图的位置及推理与制动所需距离推导出速度上界。<br>
◆ 论文还将下降地点选择与最终悬停位置关联，并分析1750次决策以区分跟踪错误、错失接近和错误停止。<br>
◆ 在TravelUAV未见物体（UO）划分的评测任务上，AeroDive取得57.89%成功率和50.21%按路径长度加权的成功率（SPL）。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30215">WorldWalker: Embodied Navigation as a Subtask for General-Purpose Agents</a><p>本文针对现有具身导航系统交互循环固定、难以适应长程复杂导航与通用任务的问题，提出WorldWalker，通过扩展通用编程智能体构建导航能力框架，并结合SFT与闭环RL训练通用智能体完成具身导航。<br>
◆ 构建WorldWalker-Harness，将通用编程智能体扩展为可同时与物理世界和数字世界交互的导航框架，打破专用VLN系统的固定交互循环限制。<br>
◆ 采用图文交错导航轨迹与通用智能体数据的监督微调，再进行大规模模拟环境中的闭环强化学习，使导航成为通用智能体的一个子任务而非独立系统。<br>
◆ 在四个导航基准上，WorldWalker-122B平均成功率达83.4%，较基座模型Qwen3.5-122B-A10B的42.7%大幅提升，并超过GPT-6 Astra的79.2%。<br>
◆ 更高效的WorldWalker-35B经来自122B模型的在线策略蒸馏后再做闭环RL，平均成功率达81.7%，验证了方法的可扩展性与效率。</p></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.29957">Canvas-VLN: From Future Plans to Execution-Grounded Memories for Vision-Language Navigation</a> · <a href="https://github.com/Haidarshow/Canvas-VLN">代码</a><p>论文针对现有视觉语言导航方法将轨迹视为一次性动作输出、未来规划与历史执行经验处于不同表征空间的问题，提出统一的画布-轨迹导航框架Canvas-VLN，使像素轨迹同时充当监督目标、在线计划和导航记忆。<br>
◆ 核心创新是像素轨迹的三重角色统一：模型在当前导航画布上预测未来像素轨迹，局部控制器执行其短前缀，实现预测与执行的衔接。<br>
◆ 提出门控执行-轨迹记忆机制，将实际走过的路点重投影到历史锚点图像，依据可见性、路点预算和转向事件自适应提交局部轨迹段，并以显式转向状态连接历史锚点，在固定视觉记忆预算下维持长时程、执行落地（execution-grounded）的导航上下文。<br>
◆ 构建“预测-执行-回写”闭环：预测的未来轨迹经执行后转化为历史轨迹证据，并进一步指导下一步规划。<br>
◆ 仅使用官方R2R-CE和RxR-CE导航示范数据训练，无额外训练数据与DAgger增强，在R2R-CE Val-Unseen取得53.83%成功率，在RxR-CE Val-Unseen取得60.56%成功率。<br>
◆ 在仅用任务特定导航数据训练的方法中，于RxR-CE上刷新了当前最优水平（state of the art）。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28726">RAC-Nav: Benchmarking and Improving Social Robot Navigation in Dynamic Human Environments</a><p>论文针对社交机器人导航中到达率指标忽视避碰与规则遵守的问题，提出RAC-Nav框架，包含闭环基准RAC-NavBench与实时安全防护器RAC-Harness。<br>
◆ 基准覆盖32个室内外场景（170万平方米）、269条路线（15.8公里）和1614个PointGoal与VLN任务，分三档人群密度，评测25种专用策略、2个开源VLM、4个前沿LLM及人工遥操作。<br>
◆ 发现人群密度高时安全到达率骤降：中等人群中前沿LLM的PointGoal与VLN到达率分别为78.1%和61.7%，但无机器人主动接触的安全到达率仅21.1%和12.5%，低于人类VLN的28.1%。<br>
◆ 委托式控制虽可降低API成本至多62%，却普遍降低安全到达率；而10Hz预测性防护器无需调用LLM即可提升安全到达率。<br>
◆ 阻塞式执行下安全到达率从暂停推理的17.2%降至实时的6.3%，说明实时性至关重要。<br>
◆ RAC-Harness结合异步缓冲与该防护器且无需重训练，实时安全到达率提升5.2倍至32.8%（VLN 28.1%，与人类持平），暂停时提升2.7倍至46.9%，实时RAC-SR@80从4.7%升至25.0%，并已在四足与人形机器人上直接部署验证。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.13021">Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation</a><p>论文针对VLN中动作生成仅依赖静态历史摘要、 past观察与未来运动建模不足的问题，提出TriPNav时序框架，通过回顾、检查与前瞻三重时间视角增强VLM引导的轨迹策略。<br>
◆ 方法上不再简单缓存历史上下文，而是从过去记忆中检索与动作相关的证据，实现回顾性建模。<br>
◆ 同时基于任务先验预测未来表征，使策略能推理运动可能带来的感知后果，实现前瞻性建模。<br>
◆ 策略从过去、现在、未来三重时间视角联合生成动作，可恢复已不可见信息并生成时间上连贯的连续轨迹。<br>
◆ 在VLN-CE基准和真实环境部署中取得最优性能，并展现出良好的实际导航泛化能力。</p></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2607.08359">FSD-VLN: Fast-Slow Dual-System Modeling for Aerial Long-Horizon Vision-Language Navigation</a><p>本文针对无人机长航时视觉语言导航（VLN）中全局多模态理解与序列动作生成之间的结构性错位问题，提出了FSD-VLN框架。该框架采用快慢双系统异步架构，将高层语义推理与低延迟飞行控制解耦，缓解了现有方法在长航时场景下轨迹抖动和决策延迟严重的问题。<br>
◆ 慢速流：基于预训练视觉语言模型提取稳定的语义先验信息，为导航决策提供可靠的全局语义支撑。<br>
◆ 快速流：采用扩散变换器（DiT）建模跨时间动作分布，生成时序一致的飞行控制指令，实现低延迟、高稳定性的动作输出。<br>
◆ 引入时间感知自适应优化器，稳定长序列训练过程并有效抑制梯度振荡。<br>
大规模低空仿真实验表明，该方法在未见场景上的导航成功率较现有最优方法提升最高达2倍，同时单步推理延迟和总任务运行时间均减少超过50%，验证了解耦式语义-控制建模的有效性，为长航时空中VLN提供了实用范式。</p></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.18284">TERN: Training-Free, Interaction-Efficient Reasoning and Execution for Agentic Navigation</a><p>针对免训练智能体视觉语言导航中模型与环境反复交互导致token开销大的问题，论文提出TERN系统，将语义推理与几何执行解耦，仅用单一通用视觉语言模型完成导航。<br>
◆ 方法上无需额外学习组件，通过多视角观察与图像空间目标选择，使模型单次交互即可获取周边上下文并直接以可见目的地表达导航意图，无需检测、分割或路点预测网络。<br>
◆ 底层执行器利用几何信息将目标落地为可行的可导航运动，而模型保留对观察时机、目标选择、离散调整与停止的控制权。<br>
◆ 在R2R-CE和RxR-CE完整val-unseen划分上成功率分别达87.8%和93.9%，较最强基线提升6.3和3.5个百分点。<br>
◆ 在R2R-CE rand100受控消融中，完整接口将成功率从77%提升至88%，同时工具调用减少62%、输入token减少43%。<br>
◆ 结果表明，直接视觉目标选择配合几何执行即可实现高效智能体导航，无需辅助学习感知模块。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22486">PIVOT: Local Adaptation with Global Intent for Human-Aware Vision-Language Navigation</a><p>论文针对动态社会环境下的视觉语言导航中机器人需在响应人类交互的同时保持原始导航意图这一连接不足的问题，提出了意图保持框架PIVOT，围绕保留、预见、干预和重连四个环节组织。<br>
◆ 核心创新在于显式建立局部适应与持续任务执行之间的桥梁，而非单独优化多模态理解或人类感知导航。<br>
◆ 方法要点一是通过预见同一目标下不同执行路径的结果，指导局部干预决策。<br>
◆ 方法要点二是采用目标保持的重连机制，将局部适应后的状态与进行中的任务重新对齐，实现适应后继续导航。<br>
◆ 在HA-VLNCE基准上的大量实验表明，PIVOT在提升导航成功率与降低碰撞方面达到最先进性能。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22428">DiscVLN: Discriminative Multi-Trajectory Joint Decision-Making for Continuous Vision-and-Language Navigation</a><p>论文针对连续视觉语言导航中单路径自回归解码存在延迟高、忽略候选轨迹方向共识与备份续接的问题，提出判别式多轨迹联合决策框架DiscVLN。<br>
◆ 基于2.21B参数的d3-nano多模态决策模型，单次前向传播即对121个有效动作块打分，并复用原生选项读出，通过共享前缀概率求和统一训练监督与执行时切换。<br>
◆ 输入单轮指令、固定预算均匀采样的历史RGB视图与当前观测，实现多候选动作序列的联合评估而非逐token生成。<br>
◆ 在R2R-CE与RxR-CE上经监督模仿和在线DAgger微调后，引入Cache-Portfolio策略优化（CPPO）闭环优化有序轨迹组合。<br>
◆ 在R2R-CE和英文RxR-CE未见验证集上分别取得55.8%和52.6%的成功率。<br>
◆ 固定模型权重下将缓存容量从1扩至4，两基准成功率分别提升1.0和0.5个百分点，验证多轨迹联合决策优于单路径执行。</p></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22279">Bridging the Reachability-Completion Gap in Active UAV Vision-Language Navigation: A Benchmark and Framework</a><p>论文针对无人机视觉语言导航中“到达即成功”的评估盲区，提出“可达性—完成度差距”概念，并构建AirInspect基准与ActUAV框架以评估和弥合该差距。<br>
◆ 首次形式化可达性—完成度差距，指出导航到达不等于具身任务完成，弥补了现有以目的地到达为中心的评估缺陷。<br>
◆ 提出基于地标—目标—证据（L-T-E）协议的AirInspect基准，分别评估语义导航、视角细化与证据获取三个环节。<br>
◆ 提出分层主动感知方法ActUAV，将远程语义导航与近场优化解耦，并通过事件触发恢复和确定性几何门控实现协同。<br>
◆ 仿真实验表明ActUAV优于所测基线，同时AirInspect揭示了被导航中心指标掩盖的到达后证据获取失败，尤其在细粒度巡检场景中。<br>
◆ 研究强调具身视觉完成度评估应超越单纯到达，为无人机主动视觉语言导航提供了新的评测范式与方法基础。</p></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20732">Nav2Manip: Bridging Long-Horizon Navigation and Physical Manipulation with a Unified Model</a><p>本文提出Nav2Manip，旨在解决通用家用机器人中长程导航与物理操作分离导致的执行交接脆弱问题，通过统一模型实现从跨房间路线级语言指令到物理抓取的一体化视觉语言导航与操作。<br>
◆ 首次提出统一视觉语言导航与操作模型，连续跟随路线级语言指令完成跨房间导航至物理抓取全过程。<br>
◆ 提出非对称时序记忆机制，协调导航与操作对历史信息的不同需求，通过当前表示引导动作生成。<br>
◆ 提出相关性感知噪声强制方法，学习以观测为条件的全协方差高斯源用于流匹配，实现协调的全身动作生成。<br>
◆ 建立Nav2Manip-Bench基准，要求机器人在自然语言引导下导航至指定位置并物理抓取目标物体。<br>
◆ 仅用仿真数据训练，在基准上成功率较基线提升18.8个百分点，并零样本迁移至真实机器人无需微调。</p></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2612.20084">IndoorUAV-v2: Benchmarking Indoor Vision-Language UAV Navigation at Larger Scale and Higher Fidelity</a><p>针对室内无人机视觉语言导航基准场景多样性不足、数据规模有限且缺乏碰撞与气动建模的问题，本文提出大规模高保真基准IndoorUAV-v2，将多样真实室内环境与基于物理的飞行仿真相结合。<br>
◆ 利用2D高斯泼溅重建10000个室内场景并配对度量对齐的碰撞几何，集成到Unreal Engine 5中支持连续六自由度飞行动力学与刚体碰撞检测。<br>
◆ 通过自动化数据构建流水线生成270万条长时程跨区域VLN任务和310万条细粒度视觉语言动作任务，并提供分层指令标注。<br>
◆ 提出基线方法NavMaster，将高层多模态路径规划器与动作级仲裁策略耦合，实现路径规划与动作执行的结合。<br>
◆ 大量实验表明，在连续动力学下精确指令跟随与无碰撞飞行仍存在持续困难。<br>
◆ 据作者所知，该基准是迄今最大的室内视觉语言无人机导航数据集，为训练与评估提供场景更多样、物理更逼真的可扩展测试平台。</p></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2609.06251">MobileVLA-R1 2.0: RL-Enhanced Reasoning for Mobile Robot Control</a><p>针对现有VLA系统高层语义推理与底层运动控制脱节、难以兼顾长时程决策与精确动作的问题，论文提出RL增强的MobileVLA-R1 2.0框架，显式耦合结构化具身推理与可执行移动机器人控制。<br>
◆ 通过监督式思维链对齐与强化学习，学习具身轨迹上的多粒度推理，提升推理与动作的一致性，超越纯行为监督。<br>
◆ 引入推理条件化动作解码器，将多模态推理表征映射为任务级动作目标，再由机器人控制器转换为具体本体指令，实现统一的感知-推理-动作接口并解耦高层动作生成与机器人驱动。<br>
◆ 在VLN-CE、QUARD及Unitree Go2和G1实机部署上评测，覆盖语言导航、四足控制与人形移动操作任务。<br>
◆ 在VLN-CE上SR平均提升1.6点，在G1实机移动操作全任务成功率上较MobileVLA-R1提升10.0点，并展现稳健的长时程指令跟随与闭环执行能力。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18229">RPGNav: Reference-Route Progress Guidance for Online Topological Vision-Language Navigation</a><p>针对在线拓扑视觉语言导航中训练过度依赖逐步专家动作监督、未能充分利用参考轨迹顺序结构的问题，论文提出RPGNav框架，以节点级路线阶段监督增强在线拓扑规划。<br>
◆ RP-DAgger将参考轨迹的路线顺序转化为在线探索中新发现节点的辅助标签，与传统专家动作模仿形成互补监督。<br>
◆ RP-Planner学习指令条件表示，由辅助路线阶段预测与门控残差动作评分共享，使规划器内化路线排序线索以更明智地选择航点，且推理时无需参考轨迹。<br>
◆ 在R2R-CE和RxR-CE上的实验表明，导航成功率与参考路线保真度均持续提升，说明路线阶段监督不仅促进到达目标，还提升了对参考路线的忠实跟随。<br>
◆ 在Unitree G1人形机器人上的真实部署验证了RPGNav在顺序地标导航中的有效性，而基线方法在该场景下失败。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18219">ST2Nav: Learning Spatio-Temporal Relations for Topological Vision-and-Language Navigation</a><p>针对在线拓扑地图中首次发现顺序与最后观测顺序混杂、现有空间距离和步编码无法区分探索历史的问题，提出ST2Nav时空关系学习框架，将时序推理与拓扑规划相耦合。<br>
◆ 训练阶段引入掩码时序关系恢复（MTR），利用视觉-语言上下文重建被掩码节点对的离散化首次发现与最后观测间隔。<br>
◆ MTR不将时间戳视为静态查找索引，而是生成可微的软关系嵌入，与最短路径空间偏置一同注入时空图感知自注意力（ST-GASA）。<br>
◆ 该耦合使任务级导航梯度能在单次前向传播中直接正则化时序关系学习与上游节点表示。<br>
◆ 推理阶段绕过恢复头，直接查询已记录的关系，以可忽略的开销保留时空推理能力。<br>
◆ 在R2R-CE、RxR-CE及真实机器人实验中均较骨干方法取得一致性能提升。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18017">HeadFreeVLN: Bridging Actuation and Collision Gaps in Panoramic Vision-and-Language Navigation</a><p>HeadFreeVLN针对全景视觉语言导航在真实部署中因中途障碍和底盘转向漂移导致不可靠的问题，提出无需改架构或从头重训的避障框架。<br>
◆ 方法上，在参考路径上程序化放置障碍，利用现有导航网格合成历史一致的绕行轨迹，并对策略进行轻量后训练。<br>
◆ 部署时引入虚拟航向接口，循环平移360度全景以解耦策略航向与底盘偏航，实现零旋转直线运动。<br>
◆ 在留出障碍上，后训练将无碰撞成功率从39.6%提升至60.6%。<br>
◆ 在驱动噪声下，虚拟航向接口相比车体旋转提升无碰撞成功率11.0个百分点，并在噪声R2R-CE和RxR-CE上分别减少58%和56%的撞墙步数。<br>
◆ 在四轮转向机器人真实部署中，无碰撞成功率从0%提升至80%，车体旋转减少97.0%。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.17877">ViewFly: Semantic Viewpoint Goal Planning for Zero-Shot Aerial Vision-and-Language Navigation</a><p>本文针对零样本空中视觉语言导航中“到达目标不等于观察到目标”的问题，提出以语义视点目标为核心的ViewFly框架，将规划目标从物体位置转变为包含观察位置、终端朝向、观察距离和语言关系的视点。<br>
◆ 提出语义视点目标表示，在目标可见时采样关系条件视点并按几何评分，目标不可见时用同一表示生成搜索视点，从而兼顾“左前方”等空间关系约束。<br>
◆ 设计视点生命周期机制，锁定目标并仅在事件触发时调用视觉语言模型，每回合约调用6次，显著降低VLM调用开销。<br>
◆ 轻量规划器仅用仿真特权代价训练，无需语言数据、专家轨迹或人工标注，即可一次前向完成飞行到视点并对齐朝向。<br>
◆ 构建以关系为中心的基准ViewFly-Bench及视点感知评价指标，弥补现有评测忽视观察视角的不足。<br>
◆ 在ViewFly-Bench、UAV-ON和AerialVLN-S三个基准上均取得最佳成功率，验证了方法的零样本泛化能力。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17522">What Does GPT-6-Astra Score When Nothing Is Tailored to a Benchmark?</a><p>论文针对通用模型在机器人仿真中的得分受工具链和模拟器状态访问影响的问题，提出将每个基准作为独立主机上的服务运行，以隔离硬件与工具差异并评估原生策略。<br>
◆ 构建了starRoboEval评估框架，将基准以服务形式部署在独立主机上，智能体仅接收任务指令、相机图像和机器人状态，由服务执行动作并判定成功。<br>
◆ 在14个仿真基准上测试Native GPT-6-Astra Policy，涵盖桌面操作、家务任务、全身控制和导航，全程使用相同提示与决策循环，无示范数据或基准特定调优。<br>
◆ 在12个有参考结果的基准中，该策略在11个上低于已发表参考值，如LIBERO为34.5%对99.9%，RoboDojo为20.0%对68.9%。<br>
◆ 导航是唯一例外，在VLN-CE上373条路线中成功314条（84.2%），高于已发表的83.0%。<br>
◆ 结果为在相同基准条件下衡量智能体工具链改动对性能的影响提供了基线。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.16456">Adaptive Fast-Slow UAV Navigation with Scene Complexity Awareness</a><p>论文针对无人机视觉语言导航中统一使用复杂VLM推理带来不必要延迟与算力开销的问题，提出快慢分离的自适应导航框架。<br>
◆ 将导航解耦为慢系统高层航点决策与快系统低层飞行执行，慢系统按当前导航状态难度动态调整VLM推理预算。<br>
◆ 快系统负责航点间运动规划，将选定航点转化为安全可执行轨迹。<br>
◆ 引入场景复杂度评分来估计当前决策难度，据此协调快慢两系统的推理与执行。<br>
◆ 相比每步都做完整推理的慢系统基线，平均VLM推理时间减少49.4%，飞行时间减少65.2%。<br>
◆ 相比代表性先进方法，飞行速度达2.57倍且不牺牲导航成功率。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13264">Height-Aware World Modeling for Continuous Vision-and-Language Navigation</a><p>论文针对连续环境视觉语言导航中相机高度变化导致视觉表征不一致和性能下降的问题，提出将高度变化建模为统一具身过渡空间中的垂直具身动作，并设计高度感知世界建模框架HAWM。<br>
◆ 构建R2R-CE上的七高度评测协议，系统量化相机高度变化对导航性能的影响。<br>
◆ 提出动作条件潜在动力学模型，预测环境和表征在平面与垂直具身动作下的演化。<br>
◆ 设计观测-想象世界状态构建机制，将真实与想象证据组织到统一世界状态接口中，且不假设两者同等可靠。<br>
◆ 推理时无需额外视觉输入，智能体即可基于已有观测和想象证据进行推理。<br>
◆ 七高度协议下实验表明跨相机高度鲁棒性显著提升，并在多个VLN-CE骨干上取得一致增益。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12981">AeroWAM: Progress-Aware World Action Model for Long-Horizon Aerial Vision-Language Navigation</a><p>AeroWAM针对现有无人机视觉语言导航方法在受限杂乱环境中难以执行长时程指令的问题，提出一种带进度感知的世界动作模型。<br>
◆ 方法上构建紧凑时序视觉记忆，将历史观测压缩为带时间编码的视觉token，与当前指令经交叉注意力共同条件化扩散Transformer，生成具备历史感知的动作。<br>
◆ 联合预测终止信号、飞行动作与未来状态，使终止决策同时考虑已完成进度与预期运动结果，显著提升子指令完成预测的可靠性。<br>
◆ 在IndoorUAV基准上大幅优于现有方法，未见环境中长时程成功率提升26.27个百分点。<br>
◆ 采用激活引导剪枝与潜变量引导蒸馏降低推理成本，在Jetson Orin NX上达到1.3 Hz推理速率。<br>
◆ 实现全机载推理，在受限环境中按长时程语言指令完成连续平滑的真实飞行。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11683">STEMFly: Enhancing UAV Vision-Language Navigation via Sensor Grounding, Temporal Diversity and Episodic Memory</a><p>论文针对无人机视觉语言导航中仅依赖RGB输入、离散帧无法捕捉时序动态、缺乏情景记忆三大局限，提出统一框架STEMFly，通过传感器信号接地、时间多样性和情景记忆增强导航性能。<br>
◆ 引入多模态传感器线索并嵌入语义接地的语言表示，突破对纯RGB输入的依赖。<br>
◆ 基于视觉多样性选择信息量大的观测构建时间丰富序列，捕捉底层时序动态。<br>
◆ 引入情景记忆检索验证导航结果，产生更可靠的终止判断。<br>
◆ 修正OpenUAV基准的标注不一致问题并发布更新评测协议。<br>
◆ 在原始基准Test Unseen Object划分上成功率提升7.89%、SPL提升6.32%，导航误差降低9.25米，修正基准上同样验证一致提升。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2611.32400">Verify then Steer: Progress Hallucination-Aware Recovery for Continuous Vision-and-Language Navigation</a><p>论文针对连续视觉语言导航中智能体偏离路线后难以恢复的问题，提出进度幻觉这一失效模式，并设计PHAR测试时恢复框架。<br>
◆ 核心创新在于揭示进度幻觉现象：智能体将偏离路线的观测误判为任务进展，导致内部指令进度超前于实际阶段，从而无法依据早前子指令恢复。<br>
◆ 方法采用先验证再引导的范式，验证器检查视觉语言模型残差流表示以识别跨模态证据不匹配，并用分裂保形校准控制误报。<br>
◆ 触发警报后，引导模块使用上下文老虎机自适应选择指令进度的回退幅度，实现在线恢复。<br>
◆ 在R2R-CE和RxR-CE上实验表明，该框架可在测试时提升多种先进视觉语言导航方法的可靠性。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2611.30900">GlanceNav: Efficient Vision-and-Language Navigation with Streaming Memory and Counterfactual Rewind</a><p>针对多模态大模型视觉语言导航中历史帧重复编码、可用历史短和训练信号稀疏的问题，论文提出流式导航器GlanceNav，通过混合MLLM实现每帧仅编码一次、恒定单步开销的高效导航。<br>
◆ 方法核心是Gated DeltaNet循环状态贯穿整个回合，注意力层仅保留近期观测窗口和由状态变化量筛选的关键帧库，形成恒定大小记忆。<br>
◆ 该记忆支持与推理一致的整回合训练，并可常数时间复制，从而支撑反事实回溯CoRe强化学习阶段。<br>
◆ CoRe将偏离的轨迹回退到最接近目标的时刻，由专家修正少量动作，并按结果变化归因信用，实现高效纠错学习。<br>
◆ 仅在R2R-CE和RxR-CE训练集及1000条指令上训练，4B模型在val-unseen上分别达到71.9%和73.6%成功率。<br>
◆ 在R2R-CE上比最强无外部数据的单RGB方法高9.1个百分点，单步耗时104毫秒。</p></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.10030">NeuroSafeNav: Scene-Adaptive Neuro-Symbolic Navigation with Cascade Caching and Spatial Memory</a><p>NeuroSafeNav针对VLA模型在语言引导导航中易误识别地标、难以从局部观测估计障碍距离与可通行空间、重复推理带来延迟以及场景变化导致引导过期和路线阻塞等问题，提出一种场景自适应神经符号导航框架。<br>
◆ 提出神经符号场景 grounding，利用度量场景几何辅助视觉语言模型定位障碍并识别可通行空间。<br>
◆ 设计多级缓存与空间记忆机制，复用运动规划与语义上下文以减少冗余推理，按需刷新引导并保留视野外几何信息。<br>
◆ 引入安全感知重规划，在已观测自由空间内计算绕行或安排等待，并用反射护盾在每条运动指令前检查间隙与停止可行性。<br>
◆ 在DynaNav上，NeuroSafeNav相比先前方法取得更高成功率、更高SPL和更低碰撞率，同时延迟更低。</p></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09913">HumanWay: Human-Centric Social Reasoning and Trajectory-Guided Planning for Zero-Shot Vision-and-Language Navigation in Dynamic Multi-Human Environments</a><p>论文针对动态多人类环境中零样本视觉语言导航需同时实现安全避障与人类语义-运动-导航决策一致关联的问题，提出HumanWay框架以统一人类理解、运动预测与导航执行。<br>
◆ 提出以人为中心的预测性社会推理模块PHSR，融合人类活动语义、空间关系与预期运动，形成可执行的人类相关路点供多模态大模型高层决策。<br>
◆ 提出轨迹引导的人类感知规划模块TG-HAP，将时序一致的人类运动预测与预测感知规划耦合，使机器人能预判人机冲突并调整局部导航行为。<br>
◆ 在HA-VLNCE数据集上验证，成功率提升20%。<br>
◆ 碰撞率降低65%，总碰撞率降低93%。</p></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09613">AeroPilot: Unifying Aerial Vision-Language Navigation through Skill Composition</a> · <a href="https://lz6years.github.io/AeroPilot-Docs/">代码</a><p>AeroPilot针对现有空中视觉语言导航方法需针对不同基准定制模型或流程的问题，提出基于可复用技能与共享执行机制的统一智能体框架。<br>
◆ 将知识、感知、物理操作与进度控制组织为共享技能库，由多模态大语言模型根据指令和交互上下文选择并组合工具，通用运行时负责执行调用并返回反馈。<br>
◆ 为支持长程导航，按时间顺序关联观测、测量运动、工具调用及结果，并通过历史压缩、近期交互保留和视觉证据选择构建决策上下文。<br>
◆ 在UAV-Flow和AerialVLN-S上仅用前向观测即分别提升成功率12.09-13.19和3.41-5.72个百分点。<br>
◆ 在TravelUAV上总体成功率仅比已训练基线低0.29个百分点。<br>
◆ 消融实验验证了交互历史组织与可复用技能的贡献。</p></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2610.38318">What Should a Navigator Remember? Spatiotemporal Memory for Zero-Shot Vision-Language Navigation</a><p>论文针对长程视觉语言导航中因过早判定子目标完成而传播误差的问题，提出ST-VLN框架，将指令无关的观测摘要与指令条件决策分离，以研究导航器应保留哪些历史信息来估计指令进度。<br>
◆ 方法上设置观察者模块，保留近期视觉细节，并将较早观测按层级压缩为以位姿为锚点的摘要，决策模型再结合该历史、实测运动与当前视图判断子目标完成并选择下一路点。<br>
◆ 在R2R-CE val-unseen上，层级摘要取得26.3%成功率，优于仅保留最近八帧观测的19.0%和令牌受限全历史的16.7%。<br>
◆ 保留事件描述可提升成功率，显式识别缺失证据能在回放中纠正过早完成判定。<br>
◆ 与固定流水线相比，自主模块选择在JoyAI观察者配Qwen3-VL-8B导航器时降低成功率，但在两个角色均使用GPT-6.2-sol时提升成功率。<br>
◆ 四足机器人真实环境试验提供了零样本迁移到物理环境的证据。</p></td></tr>
<tr><td>2026.12.05</td><td><a href="https://arxiv.org/pdf/2612.08977">TRACE-J: Task-State Revision with Action-Conditioned Experience for Vision-and-Language Navigation</a><p>论文针对VLM基座视觉语言导航中候选路点选择存在的读出不可靠且耗时、任务状态错误持续传播、验证代价高三类耦合问题，提出TRACE-J框架，以动作条件化经验支持任务状态修订。<br>
◆ 提出顺序校准的Jev式决策（OC-Jev），通过首token打分与顺序校准聚合，缓解候选顺序偏差并降低推理延迟。<br>
◆ 构建可修订经验图（REG），将子任务状态与其支撑证据及前驱依赖关联，从而定位并修订受影响的任务状态。<br>
◆ 设计选择性完成验证（SCV），按需调度定向审查并在触发撤回前确认矛盾证据，降低全量复检开销。<br>
◆ 在R2R-CE全量val-unseen上达到54.2%成功率，较最强全量基线高5.3点，较最高子集基线高4.9点。<br>
◆ 在RxR-CE上达到44.79%成功率与56.60 nDTW，平均路点决策时间分别为0.43秒和0.45秒。</p></td></tr>
<tr><td>2026.12.05</td><td><a href="https://arxiv.org/pdf/2612.08956">LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation</a> · <a href="https://yangning-k.github.io/LoopVLN/">代码</a><p>针对现有agentic VLN将所有控制交给同一高层推理器、导致局部移动也需频繁调用昂贵模型的问题，论文提出LoopVLN双脑架构，将高层推理环与VLA执行环解耦耦合。<br>
◆ 内环由紧凑VLA策略在接收局部子目标后，基于实时观测自主预测短动作块并闭环调整运动，避免逐步调用大模型。<br>
◆ 为提升偏差鲁棒性，用扰动轨迹、专家重标注策略状态和显式完成监督构造子目标片段来训练内环策略。<br>
◆ 外环监控步级执行，在局部完成、中断或预算耗尽时接收执行报告，据此进行路线级重规划与回溯。<br>
◆ 在OpenNav-100上达到77.7%成功率，超最强基线6.0个百分点，同时高层VLM调用减少69.2%（3.2倍），中位回合时间缩短8.9倍。<br>
◆ 在R2R-CE val-unseen取得74.3% SR的SOTA，RxR-CE零样本SR达72.1%，并在Unitree G1人形机器人三个真实场景30次试验全部完成且无需真实世界微调。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.07064">Which Errors Change the Stop? Exact Stopping Diagnostics for Vision-and-Language Navigation</a><p>论文针对视觉语言导航中机器人何时停止以及哪些误差会改变停止决策的问题，提出基于固定轨迹的逐回合账本审计方法，将停止失败精确分解为三类并给出可部署停止的精确诊断。<br>
◆ 提出逐回合失败分解账本，区分未进入成功区域、进入但停在区域外、以及行进过远后停在区域内三种失败，实现成功率与SPL损失的精确逐回合分解。<br>
◆ 发现终点检索瓶颈在检索协议而非指令措辞：终端子句和显式地标查询均无法改善端点检索。<br>
◆ 揭示单调距离误差不改变离线最优停止，而13%的尺度低估会使因果阈值从129个成功停止骤降至20个（同一154条轨迹）。<br>
◆ 刻画阈值正确停止的尺度区间为并集，非空当且仅当估计最优值落在成功区域内；六个闭环 rollout 的可接受带仅3-7%宽且互不相交，无全局尺度适用，逐场景校准下学习估计损失11个百分点。<br>
◆ 目标偏移ε使停止提前ε，可修复视界为0.29米而实测检索误差达12.9米，从而将排序保真与可部署停止区分开，为每个VLN回合的最后决策提供精确记账。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.06975">How Far Can We Compress? On the Limits of KV Caching for Vision-and-Language Navigation</a><p>论文针对视觉语言导航智能体KV缓存压缩中“保留哪些条目”与“以何种精度存储”两个决策通常共用同一注意力重要性排序的假设，提出操作感知的压缩方法OpKV。<br>
◆ 发现条目可能删除代价高却能容忍低精度存储，注意力排名无法同时适配删除与量化两种不同操作。<br>
◆ 通过离线实验验证：将排序与具体操作匹配，可在相同操作数和字节数下将参考动作NLL降低2%至11%。<br>
◆ 提出免训练方法OpKV：用注意力分数指导删除，用基于模型已生成查询的注意力输出重建损失指导精度分配。<br>
◆ 在R2R-CE和RxR-CE共18,372次闭环执行中，三个框架上以约18倍名义视觉KV压缩率保留95.67%至101.97%的未压缩导航成功率。<br>
◆ 表明操作特定信号是超越共享注意力排名的KV缓存压缩互补维度。</p></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2605.15964">WorldVLN: Autoregressive World Action Model for Aerial Vision-Language Navigation</a> · <a href="https://embodiedcity.github.io/WorldVLN/">代码</a><p>本文将空中视觉语言导航重构为预测驱动的世界-动作问题，提出原生自回归世界动作模型WorldVLN，通过预测潜在世界状态演变并解码为可执行航点动作。<br>
◆ 方法上不生成完整视频片段，而是改造潜在自回归视频骨干预测短时域世界状态转移，直接解码为航点动作。<br>
◆ 执行动作段后将新观测编码回自回归上下文，实现闭环世界-动作预测。<br>
◆ 提出两阶段训练框架，先以指令条件导航动态 grounding 视频先验，再用Action-aware GRPO强化学习按下游rollout后果优化航点决策。<br>
◆ 在公开室外与室内基准上平均成功率较最强基线提升超过9个百分点，最难室内划分增益更大。<br>
◆ 实现向真实无人机部署的零样本迁移，展示了该方法在空间动作任务上的潜力。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05553">World as Interface: Unlocking Frontier Agents for Embodied Navigation through Interactive 3D Worlds</a><p>论文针对具身智能体需从零散观测中在脑内重建空间布局的问题，提出将持久化重建的三维世界作为可交互接口，让预训练前沿智能体主动探查与行动，并构建了免训练的3DWorld-Nav导航系统。<br>
◆ 方法核心是把整合多视角观测的负担外移到外部三维世界表示，智能体可自主决定查看何处、移动到哪。<br>
◆ 智能体通过渲染视图中的指点操作控制虚拟视角并选择物理目标点，无需任何导航专用模型训练。<br>
◆ 同一接口在语言引导导航、物体目标导航、序列多目标导航和具身问答四类任务上均取得强结果。<br>
◆ 消融实验表明，重建的三维视图优于仅用相机观测，而智能体主动控制视角探查还能带来额外增益。<br>
◆ 结论指出，智能体如何与累积的空间信息交互，其重要性可与信息如何表示本身相提并论。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05398">NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation</a><p>论文针对连续室内环境中的视觉语言导航问题，提出NavBrain-VLN系统，通过训练阶段的自进化学习与决策时的可选协同推理相结合来提升导航性能。<br>
◆ 训练采用难度引导的监督学习起步，利用策略执行识别并纠正错误，再以路线感知的在线强化学习重点攻克未解决的物理选择难题。<br>
◆ 系统在多源语料上训练，涵盖HM3D、MP3D、R2R、RxR和ScaleVLN共970,209条指令条件决策样本。<br>
◆ 推理时导航策略默认执行，并可请求冻结的通用VLM验证缓存提案或提供最多三个高层像素目标决策的有界修正。<br>
◆ 在R2R-CE val-unseen上，全景导航策略成功率达79.3%，协同推理提升至82.5%；在RxR-CE上分别为83.8%和87.7%。<br>
◆ 物理机器人测试中，仅用仿真训练、单前视图策略离线板载运行取得30次试验26次成功（86.7%），且未使用通用VLM辅助。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04110">SpatioSight: From Motion Intent to Spatially Informed Flight Actions for Aerial Vision-Language Navigation</a><p>针对空中视觉语言导航中直接预测模型隐含学习空间规律、未显式建模运动意图与场景几何关系的问题，论文提出SpatioSight，通过运动意图条件化的几何预测连接任务理解与连续飞行。<br>
◆ 从视觉语言上下文提取短时相对运动意图，并用轻量级空间世界模型预测对应的未来3D几何特征。<br>
◆ 将预测几何特征与语义上下文及当前状态融合，生成细粒度动作序列，显式对齐运动意图与场景几何。<br>
◆ 采用两阶段训练，将几何转移学习与导航策略适配分离，使策略能利用预测几何同时保留运动到几何的映射。<br>
◆ 在IndoorUAV-VLA、OpenFly和OpenFlyV2上分别取得49.53%、46.55%和60.00%的总成功率。<br>
◆ 相比最强基线分别提升7.77%、15.09%和21.73%，验证了显式空间建模对开放3D空间连续飞行的有效性。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03878">SURE: Dual-Source Uncertainty-Aware Historical Memory for Aerial Vision-Language Navigation</a><p>本文针对空中视觉语言导航中历史观测的语义歧义与几何不确定性会累积并干扰目标预测的问题，提出双源不确定性感知历史记忆模型SURE。<br>
◆ 提出语义对齐不确定性估计模块SAUE，通过RGB区域与指令特征间的熵正则化最优传输量化语义错配与对应歧义。<br>
◆ 提出几何一致性不确定性估计模块GCUE，利用指令条件化的深度证据评估隐式几何不确定性。<br>
◆ 两模块采用辅助跨模态排序目标联合训练，并将估计结果融合为联合可靠性分数，在历史聚合时降低不可靠观测的贡献。<br>
◆ 引入无训练参数的可信度引导时序目标更新机制RGTU，在推理阶段低可靠性时抑制目标突变。<br>
◆ 在CityNav基准所有评测划分上取得最先进导航性能，验证了不确定性感知历史记忆的有效性。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03001">AeroVLA+: A Minimalist End-to-End Vision-Language-Action Framework for UAV Navigation with Onboard Deployment</a><p>针对无人机视觉语言导航中现有分层方法依赖密集专家引导和辅助目标检测器、存在语义鸿沟的问题，本文提出极简端到端视觉-语言-动作框架AeroVLA。<br>
◆ 采用双视角感知策略，在保留前向导航与精确定位线索的同时降低视觉冗余。<br>
◆ 用传达目标大致相对方向的模糊提示替代逐步专家引导，提升导航自主性。<br>
◆ 将连续三自由度运动指令与内在着陆信号统一到单一控制空间，使策略无需外部检测器即可自主决定停止时机。<br>
◆ 在TravelUAV上于已见环境表现良好并对未见地图展现强泛化，同时系统分析了方向提示设计、粒度与表示及策略注意力。<br>
◆ Q8量化策略部署于Jetson Orin NX实现1.17 Hz推理，真实世界试验初步验证了无需微调的仿真到现实迁移。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.02981">ANCHOR: An Executive Runtime Harness for Zero-Shot Vision-Language Navigation and Mobile Manipulation</a><p>论文核心贡献是提出ANCHOR这一“验证后提交”的执行运行时harness，把任务状态追踪、视觉接地判断和不可逆物理动作调度等执行职责从VLA策略或文本记录中移出。<br>
◆ 采用无状态、可互换的VLM规划器，仅通过类型化语义原语行动，实现规划与具体执行解耦。<br>
◆ 设计几何适配器，将2D图像和地图点提升为3D度量目标，直接对接现成建图、导航、分割与抓取模块。<br>
◆ 提出可见性约束的全身逆运动学求解器，耦合基座放置与6DoF操作，缓解障碍膨胀导航和近距离感知的错配。<br>
◆ 用程序化转移规则从执行结果更新任务清单和不确定性感知空间记忆，并以多阶段视觉门控在运动前筛选错误接地、运动后审计轨迹。<br>
在零样本无演示设定下，ANCHOR将R2R-CE导航成功率从48.0%提升至63.0%，并在五个OmniGibson家庭任务上将平均部分完成q-score从26.6%提升至67.3%，超过2025 BEHAVIOR Challenge演示训练冠军。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2607.29600">HAM-VLN: Harnessing Hierarchical Agentic Memory for Zero-Shot Vision-and-Language Navigation</a><p>HAM-VLN针对零样本视觉语言导航中长时程记忆与推理瓶颈问题，提出一种决策耦合、智能体自撰写的分层记忆方法，构建持久且具深度锚定的世界图。<br>
◆ 方法核心是在选择下一动作的同一次模型调用中，同步记录房间类型、物体、导航进度与失败笔记等语义和反思信息，无需额外LLM调用。<br>
◆ 近期路径点在有限窗口内逐字保留，较旧历史仅通过按相关性、时效性和显著性评分的检索及一跳拓扑扩展重新进入上下文。<br>
◆ 该设计在提升多项导航指标的同时将上下文长度减少65%以上。<br>
◆ 实验在无训练条件下取得VLN-CE R2R成功率61.0%、VLN-CE RxR成功率52.7%、HM3D-v2 ObjectNav成功率79.7%。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01567">ArbiterVLN: Bounded Test-Time Arbitration for Vision-and-Language Navigation</a> · <a href="https://github.com/HYW1083/ArbiterVLN">代码</a><p>ArbiterVLN针对基于大视觉语言模型的VLN策略在测试时可能走错路或错停且纠错需重训练的问题，提出一种有界测试时仲裁方法，在不更新冻结策略的前提下提升其表现。<br>
◆ 方法核心是在每个决策步让策略自身生成的动作块与一小库候选动作块竞争，并由两个训练好的评审器评估候选。<br>
◆ Move评审器是小语言模型，接收与策略相同的指令和观测及策略隐藏状态，估计每个候选移动后距目标剩余动作数；Stop评审器预测当前位置停止成功的概率。<br>
◆ 仲裁以策略似然为先验，评审器只能在有界范围内上调或下调各候选似然，先验明显领先的选择不会被推翻，调整边界由各策略轨迹上最高两候选分差的分位数无标签设定。<br>
◆ 两个评审器仅用策略自身轨迹的7705个回合训练，约为R2R-CE和RxR-CE训练数据的四分之一。<br>
◆ 在R2R-CE和RxR-CE的val-unseen划分上，该方法使三个冻结策略的成功率提升1.9至4.4个百分点。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01281">HarnessNav-0: A Generalizable Agentic Framework for Interactive Vision-Language Navigation</a><p>本文针对现有导航方法多假设静态环境或仅支持有限交互、难以适用于复杂长时程任务的问题，提出可泛化的交互式导航智能体框架HarnessNav-0，采用分层Agent-Skill-Robot架构。<br>
◆ 智能体层负责解析指令与观测、维护语义拓扑图，并进行进度感知的任务分解与在线重规划。<br>
◆ 技能层动态组合可复用技能，机器人层将高层技能调用转化为平台特定的底层控制。<br>
◆ 通过对比实验、消融实验和真实世界实验验证了框架的有效性。<br>
◆ 在交互式导航基准上，纯导航任务成功率达34.1%，交互导航任务达22.73%，分别比对比模型高出13.1%和12.57%。<br>
◆ 结果表明该框架能有效支持跨多样场景与任务的长时程交互式导航。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01211">FaB-Fly: Foresight and Backtracking for Aerial Vision-and-Language Navigation</a><p>针对空中视觉语言导航中多个候选地标匹配同一描述、错误选择会累积导航误差的问题，论文提出零样本分层导航框架FaB-Fly，核心是结合前瞻选择与回溯纠错。<br>
◆ 前瞻机制利用视频世界模型，基于当前观测和候选对应的移动指令生成飞行视频，再由多模态大语言模型将预测视频与导航指令对应片段比对，从而选出目标。<br>
◆ 执行后回溯机制将实际观测到的飞行与同一段指令进行核验，若不匹配则让无人机返回上一决策点并尝试其他候选。<br>
◆ 该框架无需额外训练，属于零样本分层方法，将目标选择与执行验证解耦。<br>
◆ 在AerialVLN-S和AerialVLN-Fine数据集上，FaB-Fly的成功率优于基线方法。<br>
◆ 消融分析证实前瞻与回溯均有效，并显示性能与计算时间之间取得了良好权衡。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01187">CoReMem: Coverage-Aware Multi-Resolution Spatial Memory for Vision-Language Navigation</a><p>针对视觉语言导航中累积空间信息超出VLM有限上下文、难以兼顾全局覆盖与局部几何的问题，本文提出覆盖感知多分辨率空间记忆框架CoReMem，通过结构化鸟瞰表示与自适应空间组织在固定表示预算下利用长期空间信息。<br>
◆ 增量融合跨视角RGB-D观测至统一世界坐标系，构建持久的多分辨率BEV记忆。<br>
◆ 提出覆盖引导的由粗到细空间分配机制，在固定节点预算内保留已探索环境结构并自适应细化局部几何。<br>
◆ 设计以物体为中心、区域归属一致的语义记忆及类型感知空间交互编码器，将多尺度几何结构与跨视角语义关系整合为紧凑空间表示，用于条件化冻结的视觉语言导航策略。<br>
◆ 在R2R-CE和RxR-CE未见验证集上分别取得63.8%/57.6%和61.8%/53.5%的SR/SPL。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01147">ReGeoVLN: Reliability-Guided Geometric State Learning for Vision-Language Navigation</a><p>针对现有视觉语言导航方法缺乏对动作诱导几何状态变化的显式建模、且从RGB观测学习几何转移不可靠的问题，本文提出可靠性引导的几何状态学习框架ReGeoVLN。<br>
◆ 采用自适应特征融合，将VGGT的多视角几何特征与Qwen2.5-VL的语义特征结合，生成几何感知的导航表征。<br>
◆ 提出动作条件几何状态学习，以导航动作为条件预测后续几何状态，为动作相关的空间变化提供显式监督。<br>
◆ 针对几何目标可能含误差的问题，提出可靠性引导的转移监督，利用预测深度和相机运动通过深度重投影估计跨帧几何一致性，并自适应加权转移损失。<br>
◆ 转移目标和可靠性估计仅在训练阶段使用，推理时只需RGB观测和语言指令。<br>
◆ 在R2R-CE和RxR-CE基准上取得显著导航性能提升，验证了设计的有效性。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2610.02697">ScaffoldNav: Geometric Scaffolding for Efficient Vision-Language Navigation</a><p>ScaffoldNav针对VLN中Video-LLM导航策略缺乏3D几何先验且现有几何增强方案成本高的问题，提出用几何脚手架监督查询状态作为几何记忆的框架。<br>
◆ 每帧保留八个几何监督查询状态，跨完整导航历史形成几何记忆用于动作解码。<br>
◆ 用深度（距离与布局）、可通行性（潜在可行走面）和通道连通性（与路线延续相关的结构）三类当前视图目标监督这些状态。<br>
◆ 先离线学习紧凑深度分词器，再监督专用查询状态重建目标，训练后丢弃分词器、目标生成器和重建头，仅保留几何记忆机制供推理使用。<br>
◆ 推理时后续动作可访问当前视觉窗口之外的早期空间线索。<br>
◆ 在连续VLN基准上持续优于领先的纯视觉导航器，跨主干网络及真实部署均有效。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2607.11638">DA-Nav: Direction-Aware City-Scale Vision-Language Navigation</a><p>本文针对城市级户外导航依赖密集地图与昂贵监督的问题，提出方向感知视觉语言导航框架DA-Nav，利用商业导航工具的方向指令并将导航重构为自中心2D图像平面上的离散空间定位问题。<br>
◆ 提出DA-Nav框架，将导航任务转化为自中心图像平面上的离散空间定位，以桥接商业指令与可执行动作之间的鸿沟。<br>
◆ 设计包含偏差评估、动作预测和目标网格选择的思维链推理过程，实现鲁棒的轨迹恢复并缓解长时程误差累积。<br>
◆ 构建ReDA数据集，提供方向感知指令与恢复轨迹，增强空间定位能力并支撑思维链恢复推理。<br>
◆ 在CARLA未见城市环境中达到56.16%的成功率，超越现有最先进方法，并具备显著更强的恢复能力。<br>
◆ 无需微调即可适配四足与人形机器人，在复杂真实环境中实现稳定的公里级闭环户外导航。</p></td></tr>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41535">ScoutNav: Look-Act Decoupling for Cost-Efficient Agentic Vision-and-Language Navigation</a><p>ScoutNav针对工具调用型视觉语言模型在连续环境导航中每步需多轮昂贵API推理的问题，提出基于“观察-行动解耦”的智能体框架，按操作对轨迹的影响分配模型能力，本地收集证据、强模型负责决策。<br>
◆ 核心机制是本地Scout查询深度并回忆历史观测，直到提出移动或停止建议，再将控制权交给核心VLM Decider且不执行该建议。<br>
◆ Decider接收当前观测与含几何场景草图的紧凑证据包，可请求补充证据后再选动作，实现观察与行动分离。<br>
◆ 当航点未通过几何可行性检查时，有界本地修复在Decider意图方向内搜索可执行目标，无需导航专用训练或学习式路由模型。<br>
◆ 在R2R-CE val-unseen的Rand100协议上，成功率最高达86.0%，同时成本降低近一半。</p></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.39655">EmbodiedBrain: 3D Visual Harness for Embodied Agents</a><p>本文针对具身智能体如何利用现有视觉语言模型进行三维空间决策的问题，提出EmbodiedBrain这一三维视觉驾驭框架，通过模型管理的记忆库、灵活联合动作空间和可插拔任务接口实现通用具身决策。<br>
◆ 记忆库保留进度记录、物体位置、视觉证据与场景知识，并将存储位置在鸟瞰图（BEV）中与场景几何和交互历史共同可视化。<br>
◆ 联合动作空间使模型能主动管理记忆库，并通过在俯视图或BEV中指向来选择导航目标。<br>
◆ 可插拔任务接口将模型动作转化为任务特定操作，使框架适配多种具身任务。<br>
◆ 在视觉语言导航、物体目标导航、终身任务、具身问答和交互任务上取得有竞争力结果，且无需任务特定策略微调。<br>
◆ 在Unitree G1上的部署验证了其在需规划与记忆的真实长时程任务中的有效性，并进一步分析了其有效性的设计原则。</p></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.39306">RecurNav: A Vision-Language Navigation Harness with Recursively Evolving Spatio-temporal Memory</a><p>论文针对视觉语言导航中指令进度跟踪与失败经验利用不足的问题，提出无需训练的导航框架RecurNav，为冻结的视觉语言模型融合时空路径记忆与递归演化经验记忆。<br>
◆ 单次尝试内，路径记忆围绕当前子目标组织任务进度、视觉历史与局部几何信息，结合实测运动帮助导航器评估进度并纠偏。<br>
◆ 跨尝试通过递归自我改进将失败轨迹提炼为条件性教训，并用与蒸馏相同的轨迹观测和事件记录进行复核。<br>
◆ 框架检索相关案例与教训，用于指导子目标完成验证与停止判断，未解决路线在记忆更新后重试，最新失败再进入下一轮蒸馏与复核。<br>
◆ 使用GPT-6.1-sol时，OpenNav-100成功率达76%，RxR-CE的100条路线子集达67%，且比MIP Minimal少用37%的token。<br>
◆ 使用Qwen3.8-27B时，经验引导的重试使OpenNav-100累计成功率提升约15%。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.39103">ReCoNav: On-Demand Compensation for Quantized Vision-and-Language Navigation</a> · <a href="https://eatsolx.github.io/ReCoNav/">代码</a><p>本文针对低比特量化视觉语言导航模型因数值近似导致动作偏移和轨迹退化的问题，提出决策感知的保真度恢复框架ReCoNav，通过按需补偿在推理成本与导航性能间取得平衡。<br>
◆ 观察到未补偿与补偿预测的动作分歧随动作不确定性增大，据此在决策层面选择性恢复保真度，而非每一步都做补偿。<br>
◆ 在固定存储预算下，为低比特骨干网络加入激活加权低秩修正，并在各投影间分配秩。<br>
◆ 不确定性引导控制器在动作执行前对不确定候选进行补偿重算，若仍不确定则启用有状态延续机制，下一步直接开启补偿以避免冗余推理。<br>
◆ 在R2R和RxR闭环仿真中，跨五种模型配置保持接近全精度的导航成功率；在StreamVLN上仅补偿39.8%的决策即接近始终开启补偿的性能，平均决策延迟从2.89秒降至2.59秒（Jetson Orin NX 16GB）。<br>
◆ 完整量化StreamVLN部署将模型存储从14.96 GiB降至5.58 GiB，推理速度较全精度基线提升约20倍，并使超出设备内存的全精度SimpleVLN-9B实现端侧推理。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38940">MaRSNav: Context-Aware Spatial Memory Retrieval and Revisable Task State for Continuous Vision-and-Language Navigation</a><p>针对连续视觉语言导航中历史观测直接输入导致序列过长与注意力开销大、任务进度估计误差会传播的问题，论文提出统一框架MaRSNav，集成任务条件空间记忆检索、可修正子任务跟踪与具身导航预测。<br>
◆ 用冻结几何编码器从多视角历史构建外部空间记忆，VLM通过上下文条件化的解码器层交叉注意力进行检索，避免直接拼接历史观测。<br>
◆ 维护持久子任务状态跟踪导航进度，并在训练时施加扰动，鼓励模型修正不准确的进度估计，抑制误差传播。<br>
◆ 采用角色特定查询在单次前向中联合预测图像空间路点和局部轨迹，并辅以未来特征监督。<br>
◆ 仅在R2R-CE和RxR-CE导航示教数据上训练，不使用DAgger或额外导航数据，在各自val-unseen划分上成功率分别达65.4%和66.5%，优于多个使用超千万额外样本训练的方法。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38857">BeliefNav: Deferred-Commitment Beliefs with a Structured Decision Model for Recoverable Vision-and-Language Navigation</a> · <a href="https://github.com/yuminhhuang/BeliefNav">代码</a><p>BeliefNav针对视觉语言导航中智能体过早看到指令门洞而误判指令进度的问题，提出基于冻结导航骨干网络的延迟承诺信念方法，联合维护当前阶段与可能偏离路线视点的信念。<br>
◆ 方法核心是在每个视点用高斯混合模型保留两种路点评估之间的分歧，并通过射线引导比较修正或保留未决排序。<br>
◆ 引入中性参考校正分支带来的概率质量，并用自适应门控选择视点权重，无需调参截断阈值。<br>
◆ 在R2R-CE的100回合子集上达到50.0%成功率和29.8% SPL，较视觉重评估加历史传播提升18个百分点。<br>
◆ 基于状态的控制器使用VLM logits时成功率提升4个百分点，使用Jev时提升12个百分点。<br>
◆ 偏离后五步内，BeliefNav在49个回合中有13个返回参考路线，而基于历史的回溯在53个回合中仅4个。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38696">PAWN: Progress-Aware World Action Models for UAV Vision-and-Language Navigation</a><p>针对现有无人机视觉语言导航方法直接由当前观测生成动作序列、缺乏对动作执行后果建模的问题，本文提出进度感知世界动作模型PAWN，通过在执行前预判候选动作序列的导航进度与视觉状态变化来实现前瞻性决策。<br>
◆ 在共享视觉语言骨干上同时构建策略头与世界模型头，策略头生成多个候选动作序列，世界模型头以每个候选为条件联合预测执行后的未来任务进度与未来视觉隐变量。<br>
◆ 推理时选择预测进度最高的候选动作执行，使智能体在动作执行前即可基于预期导航结果做出决策。<br>
◆ 在AirNav和IndoorUAV数据集上，PAWN在所有对比方法中取得最优性能，消融实验进一步验证了各组件独立的贡献。<br>
◆ 真实无人机实验表明PAWN无需额外微调即可从仿真迁移到真实世界，验证了其实际部署可行性。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37434">What to Reinforce: Long-Horizon Value-Guided Preference Optimization for Test-Time Adaptation in Vision-Language Navigation</a><p>针对视觉语言导航测试时适应中仅凭成败监督难以判断哪些中间决策应强化或纠正的问题，本文提出多时域结果一致价值适应方法MOVA，通过学习长时域导航价值来指导决策级偏好优化。<br>
◆ 提出多时域价值学习，利用经验证导航经验构建跨多个时间尺度的候选级监督，无需细粒度动作标注即可实现判别性长时域价值估计。<br>
◆ 提出价值引导偏好适应，评估所学价值的可靠性，将终端反馈转化为决策级偏好，对成功轨迹进行有据可依的事后纠偏，对失败轨迹施加差异化负偏好。<br>
◆ 在REVERIE、R2R和R2R-CE三个基准上实验，导航成功率和路径效率均取得一致提升。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.36834">HoloNav-0: Specialist Foundation Models as Tools for Generalist Navigation</a><p>论文针对通用导航模型将全部能力耦合在端到端策略中、新增或改进单项能力需重新训练的问题，提出HoloNav-0统一导航架构，用独立预训练的专业基础模型作为外部工具扩展导航能力而无需重训决策模型。<br>
◆ 单个决策策略联合训练路径跟随与目标搜索，感知、前瞻、验证三类工具可独立替换或升级，决策模型保持固定。<br>
◆ 感知工具补全缺失深度并重建全景上下文，使同一检查点无需传感器微调即可适配全景与前向RGB及RGB-D配置。<br>
◆ 前瞻工具基于候选移动生成未来观测，验证工具对目标进行定位以校验决策模型的停止提议。<br>
◆ 在视觉语言导航与目标导航上以共享决策模型取得有竞争力的结果，R2R-CE val-unseen成功率达71.6%，HM3D-OVON val-unseen达56.7%。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.34655">Nav4Manip: From Navigation to Dexterous Mobile Manipulation through Co-Evolution</a> · <a href="https://nav4manip-web.github.io/">代码</a><p>论文针对移动操作中导航过于粗略且导航与操作能力孤立训练的问题，提出双向耦合协同演化系统Nav4Manip。<br>
◆ 系统包含两个互补架构：Nav4Manip-N学习长程导航并利用操作反馈优化策略，Nav4Manip-M训练世界-动作模型用于下游灵巧操作。<br>
◆ 导航模型采用三阶段训练：多任务协同微调学习导航行为与操作感知可负担性预测，拒绝采样微调筛除低质量路径，基于AI反馈的强化学习利用反事实偏好改进决策。<br>
◆ 构建Nav-N-Manip基准与Nav4Manip-Pairs大规模配对导航-操作轨迹及可负担性监督数据，支撑协同演化框架。<br>
◆ 在公开视觉语言导航基准和Nav-N-Manip上取得最先进性能，真实世界实验表明系统能完成多样化的长程灵巧移动操作任务。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36423">Do Navigation VLA Models Ground What They Are Told? An Empirical Audit of Landmark-Vision Alignment in VLN</a><p>论文针对导航VLA模型是否真正利用指令中的地标视觉信息这一问题，构建了包含7,228个样本的LandMarkVLN评测数据集，通过归因分析与匹配视觉干预两种手段对八个已发布模型进行实证审计。<br>
◆ 数据集每个样本包含导航指令、命名物理对象的地标短语、当前与历史观测、同实例地标掩码及局部参考动作，支持细粒度地标-视觉对齐检验。<br>
◆ 提出基于归因的视觉-动作（VxA）分析，检验视觉归因是否定位到指定地标，以及该定位是否在可接受局部动作中更频繁出现。<br>
◆ 60次VxA评估中仅2次支持正向的视觉-动作关联，表明模型行为与地标定位普遍脱节。<br>
◆ 匹配视觉干预比较编辑地标区域与编辑可比非地标区域引起的输出变化，并加入全帧编辑以区分地标特异性效应与一般视觉响应性。<br>
◆ 23个配置均对全帧编辑呈正向平均响应，但仅6个配置显示地标编辑响应大于匹配对照，说明可接受动作与广泛视觉敏感性本身并不足以证明模型依赖指令地标。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.35950">RevolveVLN: Evolving Egocentric Memory towards Spatial Intelligence in Vision-Language Navigation</a><p>论文针对几何增强VLN方法中历史帧绑定原始几何、与智能体仅隐式关联而限制空间智能的问题，提出RevolveVLN框架，将流式几何基础模型的实时更新能力转化为自演化自我中心记忆。<br>
◆ 核心创新是每步用最新的流式几何刷新历史观测的表征，并通过显式几何变换将其与智能体当前位姿关联起来。<br>
◆ 该设计使空间记忆随新观测和位姿变化持续演化，而非停留在静态几何附着的旧帧上。<br>
◆ 仅在R2R-CE和RxR-CE上用单目RGB训练，就在相同训练设置下取得新的最先进结果。<br>
◆ 适度扩展规模后，可匹配LightNav-0、Qwen-RobotNav等用多达30倍额外数据训练的大规模导航基础模型。<br>
◆ 在空间智能基准NavSpace上对所有模型（包括GPT-6.1-sol）均实现零样本提升。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.34249">Navigent: A Geometry-Grounded Agentic Framework for Vision Language Navigation</a> · <a href="https://marslab-navigent.github.io/navigent.github.io/">代码</a><p>本文针对通用多模态大模型视觉语言导航中长程执行可靠性不足的问题，提出以冻结MLLM为核心、几何锚定执行评判器GEC为关键的智能体导航框架Navigent。<br>
◆ GEC执行两类互补校验：动作-运动一致性比对实测位移与指令运动，运动-地标一致性在世界坐标系中跟踪智能体选定的视觉锚点与入口候选。<br>
◆ 检测到偏差时中断剩余动作序列，触发重新观察、局部调整或基于节点的恢复机制。<br>
◆ 引入历史视觉记忆支持长路线中的进度跟踪，并通过离线自改进流程分析成败轨迹以优化导航提示和GEC逻辑，同时保持模型权重不变。<br>
◆ 在R2R-CE验证未见集（1839条）上达到84.0%成功率和72.9% SPL，在RxR-CE验证未见集（3669条）上达到86.0%成功率和69.1% SPL。<br>
◆ 结果验证了几何锚定执行验证对可靠智能体导航的有效性。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2601.18188">NaVIDA: Vision-Language Navigation with Inverse Dynamics Augmentation</a> · <a href="https://github.com/waynechu1021/NAVIDA">代码</a><p>针对现有视觉语言导航方法缺乏动作驱动的视觉动态理解或依赖高维未来视觉预测的问题，本文提出NaVIDA框架，通过逆动力学将视觉变化直接映射到导航动作空间进行动态学习。<br>
◆ 核心创新是构建以动作为中心的动态学习框架，联合优化视觉动态理解与指令条件动作预测，共享表征提供结构化监督。<br>
◆ 引入分层概率动作分块机制，将轨迹组织为多步块，提供判别性更强、范围更长的视觉变化线索以扩展规划能力。<br>
◆ 实验表明NaVIDA以更少参数（3B对比8B）取得优于现有最先进方法的导航性能。<br>
◆ 真实机器人评估进一步验证了该方法在实际场景中的可行性与有效性。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34877">Towards Closing the Performance Gap in Cross-Modal Place Recognition</a> · <a href="https://github.com/oferidan1/CrossPlace">代码</a><p>本文针对跨模态地点识别中视觉语言模型远落后于单模态视觉地点识别基线的问题，提出两阶段框架CrossPlace，通过提升视觉token粒度、增强文本表示能力和局部跨模态匹配来缩小性能差距。<br>
◆ 第一阶段采用联合对齐的DINOv2-B/14视觉骨干与渐进微调的BGE-Large文本编码器进行全局检索。<br>
◆ 第二阶段使用轻量级token级交叉注意力重排序器对候选结果进行精化。<br>
◆ 系统分析表明视觉token密度带来最大性能提升，文本编码器容量与任务微调提供互补增益。<br>
◆ 将评估扩展至城市尺度和恶劣天气与光照条件，检验真实场景下的鲁棒性。<br>
◆ 在现有和新构建的所有基准上，Recall@1较先前跨模态方法取得两位数提升，缩小了与单模态文本检索及单模态视觉地点识别的差距。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34561">Compact Vision-Language Navigation in Continuous Environmentsvia On-Policy Training and Route-Bearing Output</a><p>本文针对连续环境中视觉语言导航策略依赖大模型、训练成本高的问题，提出一种仅20亿参数的单目RGB策略，通过在线策略训练与航向角输出实现高效导航。<br>
◆ 方法上采用Qwen3-VL-2B加低秩适配器，单次前向即可处理八帧记忆与当前视图，显著降低推理开销。<br>
◆ 创新性地将路线方向预测为智能体本体坐标系下的航向角，该表示对任意朝向均有定义，并由确定性控制器转换为运动。<br>
◆ 该设计支持对策略自身访问状态进行重标注，实现在线策略纠正，从而缓解模仿学习只覆盖专家状态的问题。<br>
◆ 在R2R-CE验证集上平均成功率约FinSR%，在RxR对应任务上约FinSR%（三个随机种子平均），航向解码在所有起始朝向下均优于图像平面路点扫描。<br>
◆ 推理仅需DecMs毫秒与InferGB GiB内存，单张12GB消费级GPU训练耗时CostTrainTyp GPU小时。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34115">A Simple Yet Effective Agent for Open-World Aerial Object Search</a><p>本文提出SimpleUAV，一种基于冻结现成视觉语言模型、无需任务训练的最小化开放世界空中目标搜索智能体。其核心贡献在于验证极简无训练设计在开放世界空中搜索中的有效性，并为判断额外架构复杂度是否必要建立强基线。<br>
◆将当前视角目标评估与历史条件动作选择解耦，融合新鲜候选证据与轻量搜索上下文。<br>
◆利用局部几何把视觉选择转化为有界直线运动，以深度检查终止受阻路段，并用执行反馈引导后续决策形成闭环。<br>
◆不依赖持久空间地图或任务特定策略训练，且少量基准适配即可迁移到空中视觉语言导航。<br>
SimpleUAV在UAV-ON和AerialDojo-200K上分别达到41.61%和11.98%成功率，显著高于此前最强基线的23.80%和3.20%，并在TravelUAV三个划分上至少提升19.66% Full SR。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33865">Measuring the Value of One Shared Image at Robot Handoffs in Vision-and-Language Navigation</a><p>本文研究视觉语言导航中主机器人无法继续时向接手机器人传递何种信息，通过在每个交接点向冻结接收器重放替代消息来测量单张共享图像的价值。<br>
◆ 在106个环境3920次自主出发中，传递主机器人最后动作块之前的视图使RxR每次交接成功率提升7.51个百分点，SAGE提升8.54个百分点，每次出发分别提升2.23和1.44个百分点。<br>
◆ 以主机器人继续模拟作为全历史上限，交接时主机器人中位累积41帧，发送一帧可分别恢复SAGE和RxR相对仅动作的全历史优势的24%和30%。<br>
◆ 相比SAGE中的估计进度提示，图像挽救了100条路线并逆转了54次成功；接近目标的接收器落在目标外的比例从63.1%降至51.7%。<br>
◆ 较早视图比交接时视图每次交接高6-7个百分点，约7 kB即可检测到增益，随机传输与学习发送器在大小分箱内几乎持平。<br>
◆ 精确路线特异性和受控起点图像增益尚未解决，但在必须交接时提供最后机动前接近过程的视图有助于接收器完成任务。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2610.05664">StageVLN: Spatial and Trajectory Auxiliary Guidance for Efficient Vision-Language Navigation</a><p>StageVLN提出一种视觉语言导航训练框架，用训练期特权空间与轨迹引导增强导航表示，同时保持部署时原始推理路径不变。<br>
◆ 引入冻结几何基础模型，向分层导航器状态提供多层级空间引导，注入场景几何信息而不增加推理模块。<br>
◆ 设计相对航向与专家路线进度目标，补充轨迹状态监督，强化方向感知与全局回合进度。<br>
◆ 所有辅助组件仅在训练阶段使用，部署时完全移除，避免深度估计、地图、点云或几何编码器的额外计算与内存开销。<br>
◆ 在R2R-CE验证未见集上，以4B参数骨干达到56.3% SR和51.4% SPL，且推理无需额外几何编码器。<br>
◆ 在RxR-CE上达到54.3% SR，无需额外导航训练数据或推理期几何编码器。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2503.11006">Fine-Grained Instruction-Guided Graph Reasoning for Vision-and-Language Navigation</a><p>本文针对视觉语言导航中视觉观察与语言指导对齐困难的问题，提出细粒度指令引导图推理框架FIGR，通过增强空间表征与指令理解提升导航性能。<br>
◆ 提出观察图交互机制，解耦角度与视觉线索，并利用几何嵌入强化有向边表示，实现更可靠的导航图空间推理。<br>
◆ 设计关键细节引导模块AOVG，通过上下文角色解析器动态识别位置、物体、空间关系等线索，避免精确字符串匹配，支持未见实体与组合表达。<br>
◆ 引入多语言语义适配器MSA，将不同语言表征映射到共享的导航语义空间，增强多语言指令处理能力。<br>
◆ 将结构化图推理与指令关键语义线索联合集成，显著提升智能体跟随复杂导航指令的能力。<br>
◆ 在验证未见集上，R2R达到67 SPL，RxR达到64.8 sDTW，分别超越SPENav 1个百分点和PRET 2.4个点。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32218">PoseVLN: Learning Geometric State Evolution for Vision-Language Navigation</a><p>论文针对现有VLN方法将长时记忆、状态推理与未来预测分开建模、导致导航状态跨时间演化联系不足的问题，提出PoseVLN，以相机位姿作为连接过去、现在与未来状态的几何表示，联合学习导航决策与几何状态演化。<br>
◆ 将视觉记忆与当前观测统一组织在回合相对坐标系中，使历史感知与当前空间状态处于同一几何框架。<br>
◆ 联合预测未来K步导航动作与同一时间跨度内的局部ΔPose，实现动作与位姿变化的协同建模。<br>
◆ 将预测的ΔPose与当前轨迹级位姿复合得到未来位姿状态，并在导航过程中递归传播，形成从历史记忆到未来运动的连续几何状态演化。<br>
◆ 仅依赖单目RGB观测，在R2R-CE和RxR-CE Val-Unseen划分上分别比最强基线提升2.6和2.9个百分点的成功率。<br>
◆ 实验验证了显式建模几何状态演化的有效性，表明位姿感知的几何表示能够有效桥接VLN中的跨时间状态理解与决策。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.27255">AceVLN: Asynchronous Cloud Edge Deployment of VLNs via Latent Scheduling and Compensation</a><p>论文针对云边异步双系统视觉语言导航中推理与通信延迟导致的潜在表征失配和导航错误问题，提出免训练框架AceVLN，通过主动潜在刷新与边缘端补偿实现动态适配。<br>
◆ 方法要点一：分析发现动作相关失配集中于紧凑的关键子空间，并可通过快系统特征漂移进行追踪，据此建立子空间解耦的失配建模。<br>
◆ 方法要点二：提出关键特征漂移熵以反映导航敏感性，指导自适应刷新调度，使系统在历史引导不足时主动更新导航信息。<br>
◆ 方法要点三：提出关键漂移连续性指标，判断近期潜在更新能否在延迟突增时支撑边缘端补偿，实现连续性引导的补偿机制。<br>
◆ 实验结果：相较最强基线，成功率提升1.7至2.4个百分点，同时摊销计算时间降低2.7%至10.0%，FLOPs降低18.4%至22.3%。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30310">Seeing Together, Acting Apart: Shared Environmental Understanding for Multi-Robot Navigation</a><p>论文提出“共享环境理解”这一与策略无关的表征，将多机器人局部自我中心观测聚合为共享潜在世界模型，使协作从策略空间前移到表征空间。<br>
◆ 该工作把多机器人协作重新定义为决策前的环境理解共享，从而支持在共享环境上下文下的去中心化决策。<br>
◆ 提出SEER框架，将多机器人观测组织为共享记忆，并通过时空相似性检索相关上下文。<br>
◆ SEER利用预测性潜在世界模型编码检索上下文，并将所得表征作为token注入下游导航智能体。<br>
实验表明SEER能捕捉与动作相关的环境结构，在专用VLN智能体和通用视觉语言模型智能体上均稳定提升导航性能，同时保持单智能体能力。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.27166">Mem-X: A Memory-Dependent Cross-Episode Benchmark for Vision-and-Language Navigation</a> · <a href="https://github.com/NJU-R-L-Group-Embodied-Lab/Mem-X">代码</a><p>本文针对现有跨回合视觉语言导航基准难以区分成功导航依赖历史记忆还是当前探索的问题，提出Mem-X基准以评估记忆依赖型跨回合VLN。<br>
◆ 方法上将会话内后续指令设计为引用先前回合遇到的对象或路线，并设置三个难度层级分别考察历史对象回忆、记忆内定位与情节索引、记忆外重定位与历史路线复现。<br>
◆ 在后两个层级中智能体仅获得回合内位姿而无跨回合帧间变换，必须自行建立与历史记忆的空间对应关系。<br>
◆ 数据集包含34个场景、710个会话共2071个回合，其中1204个为记忆依赖回合。<br>
◆ 提出模块化基线MemBridge，融合语义场景记忆、跨回合定位与由粗到细检索以支持现有VLN智能体。<br>
◆ 实验表明MemBridge带来性能提升，同时揭示记忆依赖导航仍有较大改进空间。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2604.24391">FreqCache: Frequency-Enhanced Token Caching for Efficient Streaming VLN Models</a><p>本文针对流式视觉语言导航中重叠视图重复编码及机器人运动导致可复用图像块位置偏移、边缘微小位移改变特征的问题，提出融合原始观测频域特征与token级冗余识别的流式缓存框架FreqCache。<br>
◆ 理论分析表明频域幅度与相位线索可恢复空间偏移的对应关系，局部高频特征能揭示结构敏感token，单帧谱熵可指导可复用图像块的预算分配。<br>
◆ 方法上提出频域增强的token对齐、选择性token刷新和自适应缓存预算三项机制，在保持导航性能的同时减少冗余计算。<br>
◆ 在R2R-CE上，FreqCache相较VLN-Cache将每步延迟降低6.7%至12.0%，相较原始模型推理最高加速1.64倍。<br>
◆ 在R2R-CE和RxR-CE两个基准上，成功率下降最多不超过0.7个百分点。</p></td></tr>
<tr><td>2026.11.21</td><td><a href="https://arxiv.org/pdf/2611.28796">NavDecision: Parallel Multi-Step Action Prediction with Persistent Self-Referential Learning for Vision-and-Language Navigation</a><p>针对自回归视觉语言导航模型推理开销大、决策模型难以兼顾短程动作连贯性与长程目标对齐的问题，本文提出高效多步决策模型NavDecision。<br>
◆ 创新性地提出并行多步动作预测（PMAP），从共享的视觉语言状态同时预测多个动作分布，减少逐步生成的开销。<br>
◆ 提出记忆增强自参照策略优化（M-SRPO），以成功轨迹为参照，从不成功轨迹中学习，提升策略优化效果。<br>
◆ 引入跨迭代成功记忆机制，持续累积历史成功轨迹，为训练提供更有信息量的反馈。<br>
◆ 在R2R-CE和RxR-CE上分别取得64.60%和64.57%的成功率（4B骨干网络）。<br>
◆ 相比现有自回归VLN方法，推理速度分别提升最高22.28倍和18.96倍，同时保持可比拟的导航性能。</p></td></tr>
<tr><td>2026.11.21</td><td><a href="https://arxiv.org/pdf/2611.28553">WorldWeave: Rethinking Embodied Navigation through Cross-Task World Modeling</a><p>论文针对移动具身智能体在导航与动态目标跟踪等任务中状态演化规律互补但缺乏跨任务联合世界建模的问题，提出跨任务世界模型WorldWeave，将共享预测动力学与任务特定适应相结合。<br>
◆ 方法核心是不以异构物理动作为条件，而是通过逆-前向动力学从观测到的状态变化中学习潜在动作，建立跨任务的共享状态转移表示。<br>
◆ 该共享转移表示支撑未来状态预测，并将预测结果自适应地融入任务特定表示，用于下游决策。<br>
◆ 研究选取视觉语言导航（VLN，面向静止目标的导航）与具身视觉跟踪（EVT，与移动目标交互）两类互补任务进行跨任务联合建模。<br>
◆ 在多个VLN和EVT基准上实验表明，WorldWeave相比专门化基线均取得一致提升，验证了跨任务世界建模的有效性。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27499">NavRSI: Recursive Harness Self-Improvement for Vision-and-Language Navigation</a><p>本文针对视觉语言导航中LLM导航性能高度依赖人工设计的交互框架这一问题，提出以框架为中心的递归自我改进方法NavRSI，通过闭环经验优化冻结LLM的导航行为。<br>
◆ 核心机制是每轮迭代收集导航轨迹与失败诊断，由设计智能体重写导航框架，仅保留有效修改，并使框架与设计经验协同进化。<br>
◆ 特权仿真诊断仅对设计智能体开放、对导航LLM不可见，使部署仅需单目RGB相机与基础动作，无需任务特定训练或额外导航工具。<br>
◆ 在来自四家厂商的多个LLM上取得一致提升，GPT-6-Astra在R2R-CE完整val-unseen划分上成功率达85.64%，超出此前最佳4.13%。<br>
◆ 在RxR-CE、NavRAG-CE及真实人形机器人上的评估进一步验证了方法的泛化能力。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27418">Beyond Future Views: Exploring Future-State World Models for Vision-Language Navigation</a><p>论文重新审视VLN中的未来表示问题，指出仅预测未来视图可能不足以刻画导航真正需要的未来信息。<br>
◆ 提出导航相关未来状态建模视角，受海马预测地图启发，将未来组织为目标导向的空间状态与路线结构。<br>
◆ 设计短时域路点与中时域走廊两种互补抽象，分别表示下一局部到达状态和未来路线的空间支撑。<br>
◆ 提出FS-Nav框架，从空间记忆和语言指令预测路点—走廊状态，并通过俯视与第一人称接口传递给VLM导航器。<br>
在标准VLN基准上取得state-of-the-art性能，验证了未来状态世界建模的有效性。<br>
论文强调，导航相关未来状态建模是VLN中表示未来的一种有前景方向。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27219">NavTTT: Adaptive Parametric Memory via Hierarchical Test-Time Training for Vision-and-Language Navigation</a><p>本文针对视觉语言导航中长时历史难以维持、现有测试时训练无法区分信息性与重复性视觉内容的问题，提出导航条件测试时训练方法NavTTT，引入自适应记忆形成与分层记忆整合机制。<br>
◆ 利用全局导航上下文对信息性视觉证据进行优先级筛选，并结合语言指令与空间信息构建具空间基础的记忆表征。<br>
◆ 通过回合局部非线性快权重存储上述表征为自适应参数记忆APM，将历史信息保留在视觉上下文之外以支持后续决策。<br>
◆ 在多个解码器深度上维护独立的快权重记忆，减少跨层耦合，防止误差或偏差在不同记忆层级间传播，同时使共享历史信息在各抽象层级得到独立表征。<br>
◆ 在VLN-CE基准上取得强劲的导航性能，并在真实机器人上实现了有效的指令跟随。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2609.08402">Towards Embodied Air-Ground Cooperative Object Search: Benchmark, Dataset and Agentic Method</a> · <a href="https://github.com/Yomier/AGOS-Bench">代码</a><p>本文针对城市空地协同目标搜索缺乏统一评测基准与闭环方法的问题，提出AGOS-Bench基准、AGOS-Dataset数据集和AGOS-Agent智能体方法。<br>
◆ 首次将空中发现与地面实例验证整合为闭环任务，突破现有基准只评测导航或检测单一环节的局限。<br>
◆ 设计九项指标评估搜索、协作与验证，能区分“已发现但未确认”和“从未发现”两种失败情形。<br>
◆ 数据集覆盖六张城市地图、2125个回合，含27720条训练样本和1100条专家轨迹，支持可见与未见测试设置。<br>
◆ AGOS-Agent结合算法覆盖与接近路由，并用事件驱动的多模态大模型判断完成目标验证与协作。<br>
◆ 未见测试集上零样本成功率达37.67%，比同信息同动作同提示的对照基线高7.00个百分点；LoRA微调后升至57.00%（+19.33个百分点），优于适配的AGC-VLN-OS（31.33%）和AeroDuo-OS（28.67%）。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26414">ZeroVLN: Learning to Navigate without Supervised Fine-Tuning of the VLM Brain</a><p>ZeroVLN针对现有视觉语言导航方法需对VLM大脑进行导航域微调、易损害通用视觉能力的问题，提出无需监督微调的慢-快导航框架。<br>
◆ 核心创新是让VLM大脑通过语义工具调用接口以自然语言向动作专家传达移动决策，而非直接预测几何目标，从而实现零导航域SFT。<br>
◆ 方法上先让动作专家学会执行这些语言移动请求，再通过闭环强化学习联合优化大脑的决策与动作专家的连续执行。<br>
◆ 在相同导航数据上训练，ZeroVLN在标准VLN-CE基准上显著优于代表性基于SFT的分层方法。<br>
◆ 该方法对大脑权重改动极小，基本保留其通用视觉能力。<br>
◆ 据作者所知，这是首个实现VLM大脑零导航域SFT的慢-快VLN框架，也是首个在VLN-CE中通过闭环智能体强化学习联合优化慢快策略的工作。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2602.07629">LCLA: Language-Conditioned Latent Alignment for Vision-Language Navigation</a><p>该论文针对视觉语言导航中感知与动作耦合导致策略优化不稳定、泛化能力受限的问题，提出LCLA框架，通过将感官观测对齐到专家策略的潜在表示来学习模块化感知-动作接口。<br>
◆ 方法上先用特权状态信息训练专家策略，得到足以支撑控制的潜在空间，随后冻结其潜在接口与动作头。<br>
◆ 再训练轻量适配器，借助冻结的视觉语言模型将原始视觉语言观测映射到专家潜在空间，把视动学习转化为监督式潜在对齐而非端到端策略优化。<br>
◆ 这种解耦在感知与控制之间建立稳定契约，使专家行为可跨传感模态和环境变化复用。<br>
◆ 在视觉语言室内导航任务上，对齐后的潜在空间取得强分布内性能，并对未见环境、光照条件和视角具备鲁棒零样本泛化。<br>
◆ 推理阶段保持轻量，验证了该方法在泛化性与部署效率上的综合优势。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24077">AeroRSI: Recursive Self-Improvement for Aerial Vision-Language Navigation</a> · <a href="https://github.com/starsholic/AeroRSI">代码</a><p>本文针对无人机视觉语言动作模型在闭环飞行中频繁失败、而人类难以大规模标注修复动作的问题，提出递归自我改进框架AeroRSI，让导航策略从自身失败中迭代学习。<br>
◆ 核心洞察是：失败策略应通过从候选修复动作继续飞行来判断其好坏，使采样动作乃至直接模仿有害的规则提案都能成为可靠监督。<br>
◆ 由于回合在首次失败处终止会掩盖后续失败，AeroRSI每轮刷新监督，锚定当前策略的失败、用续飞验证修复并蒸馏，同时保持其他行为不变。<br>
◆ 在TravelUAV上，三轮迭代将2B参数监督策略成功率从46.4%提升至67.5%，碰撞减半，同初始化下超越此前最优10.6个百分点，且无需额外人工标注或推理开销。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23930">A Hierarchical Onboard Vision-Language-Navigation Framework for Aerial Robots in Complex Environments</a> · <a href="https://wyz000.github.io/VLN-AR/">代码</a><p>本文针对无人机在复杂环境中受机载算力与三维数据匮乏限制、难以实现语义推理和长程导航的问题，提出分层视觉语言导航框架VLN-AR，将多模态推理与底层控制解耦。<br>
◆ 框架将高层多模态推理与低层控制分离，结构化预测三维位姿指令与导航意图，并转化为动力学可行的飞行动作。<br>
◆ 提出全自动基于3D高斯泼溅的数据生成流水线，可扩展地生成逼真无人机导航数据，缓解数据稀缺与域差距。<br>
◆ 采用渐进式三阶段训练策略，逐步增强语言 grounding、场景推理与复杂导航能力。<br>
◆ 引入轻量认知智能体，通过记忆感知的任务分解提升长程推理能力。<br>
◆ 设计令牌稀疏化与模型轻量化等机载优化技术，实现7.1至9.4倍加速，并在资源受限平台上保持高性能。<br>
◆ 仿真与真实无人机实验均显示，该方法相较现有方法取得显著提升。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2608.01802">CoNav-UAV: Cooperative Dual-Altitude Aerial Navigation via Stackelberg Learning</a><p>论文针对单无人机难以兼顾城市级探索与近距离避障接近的问题，提出CoNav-UAV双高度协同导航框架，将任务建模为高空领导者与低空跟随者之间的Stackelberg博弈。<br>
◆ 方法上，用Stackelberg博弈刻画两个智能体的序贯决策、非对称观测与效用，且双方仅依赖机载传感，无需特权感知。<br>
◆ 提出迭代Stackelberg学习：领导者基于预训练视觉语言能力并用记忆式上下文学习精炼，跟随者通过DAgger式专家蒸馏微调运动控制。<br>
◆ 交替更新使两个智能体持续适应彼此演化行为，实现相互适配而非独立训练。<br>
◆ 在AerialVLN三个高保真城市场景中优于单、双智能体基线，学习场景成功率最高提升30.8点，跨场景迁移最高提升9.0点。<br>
◆ 跨场景迁移时领导者复用记忆、跟随者所需目标场景数据减少2.6至3.7倍，消融实验验证了关键组件与相互适配的收益，且在不同VLM骨干上均一致有效。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22883">Fly as Instructed: Refining World-Action Policies for UAV Vision-Language Navigation</a><p>针对现有世界-动作模型偏重动作预测、难以可靠遵循指令并安全避障的问题，论文提出融合三种互补机制的世界-动作学习框架用于无人机视觉语言导航。<br>
◆ 方法要点一：构建语言条件动作接口，并通过针对性后训练提升动作对指令的响应能力。<br>
◆ 方法要点二：引入循环指令消耗预测，用于跟踪任务进度并判断任务终止时机。<br>
◆ 方法要点三：采用高斯场景后训练，结合轨迹模仿与可微几何反馈增强避障能力。<br>
◆ 实验结果表明，闭环评估与消融实验在顺序任务完成、安全到达目标与及时终止方面均有提升。<br>
◆ 此外，直接一步去噪降低了推理开销，室内外真实飞行验证了框架的有效性。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20676">Learning and Verifying Progress: Closed-Loop Agentic Planning with Progress-Enhanced Execution for Long-Horizon Vision-Language Navigation</a><p>本文针对长视野视觉语言导航中执行器因策略诱导状态偏移和停止信号不可靠导致误差跨子任务传播的问题，提出LeaP-VLN系统，通过计划-执行-验证-恢复闭环将进度感知执行与独立进度验证相结合。<br>
◆ 显式利用进度：引入进度验证器在智能体推进前验证子任务完成，并在路线偏离时触发双阶段恢复。<br>
◆ 隐式利用进度：通过进度推理与动作预测联合训练执行器，增强其进度感知和纠错控制能力。<br>
◆ 提出两阶段进度增强课程：先对专家演示做行为克隆，再在演示、专家动作纠正和进度推理监督上联合训练，使训练与闭环执行中的偏差对齐。<br>
◆ 策略生成轨迹让执行器同时暴露于子任务内漂移和子任务间状态偏移。<br>
◆ 在R2R-CE和RxR-CE上取得无需额外导航数据集训练的单目方法中最优成功率，真实世界实验进一步验证了长视野导航有效性。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20558">Vision-Language Grounded Semantic Navigation for Autonomous Mobile Robots</a><p>本文针对移动机器人在非结构化环境中理解自然语言指令并导航至目标的问题，提出一套基于ROS2的完整系统，将前沿探索、开放词汇目标检测与语义建图相结合实现端到端视觉语言接地导航。<br>
◆ 系统采用Grounding DINO进行开放词汇目标检测，结合深度信息完成三维定位并构建语义地图，无需任务特定训练。<br>
◆ 接收“去黄色箱子”等自然语言指令后，系统从RGB图像检测候选目标、估计世界坐标并生成导航目标，由Nav2栈执行。<br>
◆ 在Gazebo室内环境与TurtleBot3机器人上测试，系统自主探索房间，成功检测5个目标中的3个，并成功执行全部两条自然语言导航指令。<br>
◆ 结果表明开放词汇接地模型可集成到经典导航流程中，但性能受检测不确定性、深度定位误差和探索覆盖不完整限制。<br>
◆ 研究揭示了轻量级纯CPU架构部署视觉语言接地导航系统的可行性与当前局限。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.17442">Racing the Clock: Teaching VLNs Budget-Conditioned Object Search</a><p>论文研究行动预算如何影响视觉语言导航探索，并提出预算条件物体搜索任务，通过将专家设计视为场景抽象选择并用统一贝尔曼递归蒸馏专家来训练VLN。<br>
◆ 提出预算条件物体搜索任务，以几何视野与距离定义发现，用多实例发现提供比单目标成功更密集的评估信号。<br>
◆ 将专家设计统一为预算索引的贝尔曼递归，通过不同环境抽象得到知识不同的专家，包括掌握全部目标位置的对象级专家和仅保留房间连通与语义先验的房间级专家。<br>
◆ 在匹配训练条件下将两类专家蒸馏到Uni-NaVid，并对比贪婪前沿监督，仅改变声明预算即可改变学习轨迹。<br>
◆ 实验显示房间级监督在每个测试预算下平均收集率最高，2000步时找到72.7%可达目标，高于贪婪前沿68.5%、对象级65.5%和预训练VLN 44.8%。<br>
◆ 结论表明专家回报排名不能预测监督质量，应结合学生信息选择专家抽象而非仅看专家回报。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2610.24122">HAVANA: A Hierarchical Video-Action Model for Vision-Language Navigation</a><p>针对现有视频-动作模型在视觉语言导航中将未来视觉预测与动作生成耦合、忽视二者不同时间尺度需求的问题，本文提出HAVANA双系统视频-动作模型，将预测推理与反应式局部规划解耦。<br>
◆ 慢系统基于观测历史生成紧凑的语言条件潜在规划，供多个控制步骤复用，实现指令驱动的长程路线引导。<br>
◆ 快系统结合最新潜在规划与当前观测生成局部轨迹，持续适应新观测，实现短程路径规划。<br>
◆ 两系统异步执行，推理时无需重复预测未来视频，也无需生成未来视频，从而兼顾快速反应与计算效率。<br>
◆ 在OmniNavBench上取得优于先前基线的先进导航性能。<br>
◆ 零样本真实世界部署显示出对未见环境的稳健泛化能力。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2602.05827">Sparse Video Generation Propels Real-World Beyond-the-View Vision-Language Navigation</a><p>本文针对超越视野导航（BVN）任务中智能体需在无密集指令下定位远处未见目标的问题，提出将视频生成模型引入该领域并设计SparseVideoNav方法。<br>
◆ 指出视频生成模型天然适合长时域监督以对齐语言指令，首次将其用于视觉语言导航任务。<br>
◆ 提出稀疏未来视频生成策略，仅生成跨越20秒时域的稀疏未来轨迹，实现亚秒级轨迹推理，相比未优化版本提速27倍。<br>
◆ 在真实世界零样本实验中，SparseVideoNav在BVN任务上达到最先进LLM基线2.5倍的成功率。<br>
◆ 首次在具有挑战性的夜间场景中实现了该类导航能力。</p></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2611.19901">Remember, Replay, Adapt: Learning from Past Experience in Online Vision-and-Language Navigation</a><p>论文针对在线VLN中已有反馈未被充分利用的问题，受人类情景记忆启发提出R2A在线适应框架，持续复用成功与失败导航经验进行策略学习。<br>
◆ 提出成功-失败记忆SFM，保留带反馈的成功和失败导航片段，并依据新指令检索任务相关经验，使历史反馈指导后续导航。<br>
◆ 提出先验锚定适应PAA，以冻结预训练策略为锚，相对其强化成功轨迹、抑制失败轨迹，并正则化行为漂移。<br>
二者结合实现了无需源域数据和专家监督的持续反馈复用与稳定策略适应。<br>
在REVERIE、R2R、R2R-CE及五个导航骨干上实验验证一致提升，REVERIE验证未见集上DUET的SR从46.98%升至69.84%，SPL从33.73%升至50.98%。</p></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2609.20388">Navi-Agent: Unlocalized Monocular Navigation Agent</a><p>本文针对零样本连续环境视觉语言导航中依赖几何定位或坐标表示、难以在无全局坐标下维持持续空间感知的问题，提出Navi-Agent，一种从视觉观测与已执行运动历史构建无坐标空间状态的零样本导航智能体。<br>
◆ 将空间状态组织为导航拓扑，节点表示视觉地点、边表示运动转移，无需深度和全局一致坐标。<br>
◆ 基于该拓扑实现基于观测的近似自定位、任务进度验证和基于视觉重访的恢复机制。<br>
◆ 通过将指令分解为子目标、执行局部视觉导航并借助所构建空间状态核验已访问地点，实现闭环导航。<br>
◆ 在零样本VLN-CE基准和真实机器人平台上的实验表明，其在几何约束方法中达到最先进性能，并与依赖几何定位的方法保持竞争力。</p></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2611.19287">VLN-Flash: Parallel Action Decoding with Adaptive Execution for Vision-and-Language Navigation</a><p>针对视觉语言导航策略自回归生成动作序列时需等待依赖预测链的问题，论文提出免训练解码器VLN-Flash，通过单次前向传播并行评估完整动作前缀树来加速解码。<br>
◆ 核心方法：利用离散动作词表小的特点，在一次前向计算中并行打分所有短时域规划，并用分支专属注意力与匹配的token位置在精确算术下保持原策略对每个前缀的条件动作分布。<br>
◆ 自适应执行策略：依据逐步贪心前缀与其最强备选在每个深度上的分数差距，决定执行多少步动作，然后执行所选深度下联合分数最高的规划再重新观测。<br>
◆ 加速效果：在匹配输入上，VLN-Flash在Uni-NaVid和StreamVLN上相比原生自回归实现近3倍的动作解码加速。<br>
◆ 导航性能：在R2R-CE和RxR-CE上相比原生自回归解码器提升了成功率和SPL，成功率增益最高达2.7个百分点。<br>
◆ 实机验证：在Unitree GO2机器人上，VLN-Flash提升了导航成功率，并在扣除网络传输时间后将动作间平均等待时间减少约160毫秒。</p></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2610.23203">SimpleVLN: Towards Simple and Frontier Vision-Language Navigation</a><p>SimpleVLN针对现有视觉语言导航方法依赖任务专用架构、尚未充分释放原生多模态大模型导航潜力的问题，提出一个不改变模型架构的框架，从导航形式化、数据构造和优化策略三方面系统挖掘MLLM的导航能力。<br>
◆ 形式化层面：采用单轮决策输入配合固定预算的全局-局部记忆，在不使上下文无限增长的前提下高效利用导航历史，并通过动作分块实现单次模型调用输出多个原子动作。<br>
◆ 数据构造层面：结合专家示范与策略相关的DAgger经验，并开发可扩展的合成流水线，为强化学习生成大规模任务数据。<br>
◆ 优化层面：提出渐进式IL-DAgger-RL流程，从动作模仿逐步过渡到任务级结果优化。<br>
◆ 实验验证：在多个MLLM骨干和模型规模上实例化，证明方法具有通用性。<br>
◆ 主要结果：在R2R-CE和RxR-CE上分别达到76.7%和80.1%的成功率，显著优于现有方法，表明无需任务专用架构设计即可有效释放原生MLLM的导航能力。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.17330">ProtoVis-Nav: Prototypical Visual Imagination for Visual-Spatial Aligned UAV Navigation</a><p>本文针对无人机视觉语言导航中3D运动预测误差易导致导航失败的问题，提出原型视觉想象框架ProtoVis-Nav，通过让模型想象下一运动目标的局部视觉表征来提升导航精度。<br>
◆ 方法核心是预测特征原型并用其线性组合估计目标区域的视觉特征，使模型先“想象”下一位置的局部视觉表征再生成动作。<br>
◆ 预测的原型被用作上下文来生成最终动作，促进视觉上下文与航点输出之间的对齐。<br>
◆ 框架强制模型为预期运动想象与结果关联的局部视觉表示，弥补现有方法无法预判3D执行结果的不足。<br>
◆ 大量实验验证了框架的有效性，并显示相较现有基线取得显著提升。</p></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11510">Reaching Is Not Finding: Map-Anchored Visual Prompting for the Last Mile of Aerial Vision-Language Navigation</a><p>论文针对空中视觉语言导航中导航器“到达但未找到”目标的问题，提出即插即用的MAP-VP模块，在导航器停止后将指令中的地标轮廓绘制到当前视野，再由微调的4B视觉语言模型定位目标。<br>
◆ 核心洞察：现有导航器学到的是到达地标而非识别所描述物体，替换指令中的目标后导航器仍停在原处。<br>
◆ 方法要点：利用基准地图提供的地标轮廓，在无人机当前视图中叠加指令提及的地标，辅助模型相对地标定位目标，训练数据由基准标注自动生成。<br>
◆ 消融发现：单独绘制地标或单独微调效果有限，二者结合才显著有效。<br>
◆ 实验结果：无需重训导航器，在CityNav上六个导航器全部提升，HETT成功率从25.9%升至54.6%，FlightGPT从24.2%升至48.9%，约为原来的两倍。<br>
◆ 对比优势：CityNav官方基于检测器的最后一步仅提升不到两个百分点。</p></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2611.10366">CPNav: Calibrated Vision-Language Navigation for Object-Goal Search in Unseen Environments</a> · <a href="https://github.com/practice-lab-ucla/CPnav">代码</a><p>论文提出CPNav，一种面向未见环境中物体目标搜索的无地图视觉语言导航框架，核心是将碰撞感知规划与统计校准的VLM动作评分相结合。方法从RGB-D输入构建可导航地图、生成无碰撞运动基元，并查询两个VLM分别进行目标检测和动作评分。<br>
◆提出碰撞感知规划与校准VLM评分融合的无地图物体目标导航框架。<br>
◆利用共形预测对VLM动作分数进行离线校准，且模型无关，可包装任意VLM策略并提供用户指定风险下的有限样本保证。<br>
◆设计带回溯的树状探索过程获取oracle动作，并在在线阶段记录备选动作以支持回溯。实验表明，CPNav在Habitat仿真和真实机器人部署中均优于未校准基线，显著提升成功率和SPL。</p></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2602.15400">One Agent to Guide Them All: Empowering MLLMs for Vision-and-Language Navigation via Explicit World Representation</a> · <a href="https://zeruili22.github.io/GTA/">代码</a><p>论文针对视觉语言导航中智能体需兼顾高层语义理解与精确空间推理的问题，提出GTA框架，通过解耦设计将低层空间状态估计与高层语义规划分离。<br>
◆ 引入显式度量世界表示，融合累积几何信息与导航历史，并通过多模态接口暴露给MLLM用于决策。<br>
◆ 提出反事实分支推理机制，将预期结果与后续观测比对，在不一致时修正导航决策。<br>
◆ 世界表示将航点选择锚定在重建的度量几何上，增强空间 grounding。<br>
◆ 在R2R-CE val-unseen全量上达到48.8%成功率，在260回合英文RxR-CE子集上达46.2%，消融与共享回合对比支持有效性。<br>
◆ 展示了对轮式、四足和空中机器人的迁移能力。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.18696">ARC-VLN: Adaptive Recursive Computing-based Visual-Language Navigation</a><p>ARC-VLN针对空中视觉语言导航中模型存储与推理成本高的问题，提出基于共享参数语言骨干的令牌类型感知递归计算框架，在保持指令条件动作预测的同时实现轻量化。<br>
◆ 方法核心是按令牌类型差异化计算：文本与动作令牌保留全深度计算，视觉令牌自适应选择退出深度。<br>
◆ 早退视觉令牌的表示被保留，并通过活跃令牌压缩缩短后续递归块处理的序列长度。<br>
◆ 设计专门学习策略缓解路由塌缩到单一退出深度的问题，鼓励视觉令牌分布到多个退出深度。<br>
◆ 在OpenFly的Test-Seen和Test-Unseen子集上，ARC-VLN在所有对比方法中取得最低导航误差、最高成功率和最高SPL。<br>
◆ 同时降低了每条轨迹的平均决策步数、总浮点运算量、平均推理时间和推理时平均GPU显存占用，显示其作为轻量级VLN骨干的潜力。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2607.06724">EvoPlan: Evolutionary Neuro-Symbolic Robot Planning with Spatio-Temporal Guarantees</a> · <a href="https://nbhavyasai.github.io/evoplan/">代码</a><p>EvoPlan针对LLM规划器无法保证可执行性与安全性、经典PDDL规划器依赖完整问题描述且不善用LLM上下文修复能力的问题，提出一种融合神经与符号的进化式机器人规划框架，同时保证符号有效性与从数据中学习到的约束满足。<br>
◆ 离线阶段通过扰动演示提供负样本，用进化搜索从示范中挖掘单一的全局信号时序逻辑（STL）移动约束，无需编码规则即可刻画驾驶规则或社交导航偏好，并在Bench2Drive与HA-VLN-CE上用于屏蔽驾驶与导航策略。<br>
◆ 进化式PDDL规划器由LLM提出并修复计划、程序化验证器筛选存活方案，验证通过的计划部分随迭代逐步增长，在ALFWorld与NL-PDDL Blocksworld上目标词汇与动作模型一致时逼近经典规划，不一致时仍保持稳健。<br>
◆ 约束执行闭环中Nav2利用代价地图将计划落地为路径点并对照挖掘出的约束进行检查，违规与执行失败会更新PDDL问题以触发重规划。<br>
◆ 框架支持本地部署的开源权重模型，无需云服务，并在Gazebo仿真与Clearpath Jackal实体机器人上完成了全流程验证。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2610.21450">X-Fly: Learning to Reach and Stop in Full-Chunk Aerial Vision-Language Navigation</a><p>X-Fly面向全动作块空中视觉语言导航，旨在解决完整块执行虽降低查询成本，却使策略查询状态偏离专家演示、缺乏恢复与终止监督的问题。全块行为克隆在OpenFly test-seen上未停止失败占比达47.78%。<br>
◆ 提出Recovery DAgger，为学习者访问的决策状态标注平滑动作块，使其重接未来专家片段，并在首次进入目标区域时给出STOP标签。<br>
◆ 提出Flow-GRPO，利用同任务闭环结果联合精炼分块流控制器与伯努利STOP策略，并加入结果验证的停止监督。<br>
◆ 在每决策八个控制下，X-Fly将test-seen和test-unseen成功率分别提升至74.18%和51.73%，远超全块BC的16.45%/18.43%与DreamFly的32.04%/29.46%。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05129">WayTrace: A Map-to-Language-to-Trace Hierarchy for Embodied Urban Navigation</a><p>WayTrace提出“地图到语言到轨迹”的分层具身城市导航框架，将网页地图步行导航方向经语言接口转化为机器人运动。<br>
◆ 采用现成编排视觉语言模型读取逐向导航、卫星图和近期相机图像，每次只生成一个原子语言指令，如“向左过马路”。<br>
◆ 设计机载轨迹预测器，基于超过一百万张街景图像自动标注样本训练，在图像中为原子指令绘制可跟踪路径。<br>
◆ 使用强化学习策略跟踪预测路径，形成从语言命令到机器人运动的闭环执行。<br>
在长距离仿真中，WayTrace对GNSS噪声保持鲁棒，很少偏离人行横道或人行道，而点目标基线违规约多十倍。<br>
在轮腿机器人真实部署中，WayTrace以约1.1米/秒完成最长1.37公里的繁忙市中心、乡村小径和校园任务，并处理人行横道、楼梯和施工区域。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04972">Caging Vision-Language Navigation for Legged Robots via Barrier-Certified Safety Architecture</a><p>本文提出面向腿足机器人视觉语言导航的安全架构，核心是在保留端到端VLA规划能力的同时，为其增加物理接地与显式安全约束。<br>
◆ 将高层VLA规划器与低层物理接地层结合，利用高效状态估计、原位三维感知和SDF表示生成可执行轨迹。<br>
◆ 采用低维Bezier参数化MPPI规划器与离散指数屏障函数dEBF约束，在给定假设下提供可证明的避碰保证。<br>
◆ 构建模块化Legged-VLN系统，兼容多种VLM/VLA模型且不依赖具体机器人平台。<br>
◆ 通过人形与四足机器人真实实验验证了多样、高效且安全的视觉语言驱动导航能力。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2603.12696">HaltNav: Reactive Visual Halting over Lightweight Topological Priors for Robust Vision-Language Navigation</a><p>本文针对视觉语言导航在真实环境中因局部连通性变化导致全局规划脆弱的问题，提出分层导航框架HaltNav，将轻量级拓扑先验osmAG的全局规划与VLN的局部探索和指令 grounding 能力相结合。<br>
◆ 采用基于多模态大模型的brain模块，将全局路线转化为局部执行片段，为VLN执行器提供有先验依据的目标导向子指令。<br>
◆ 提出反应式视觉停机制（RVH），检测局部异常时中断控制循环、使osmAG中对应拓扑失效并触发重规划以绕行。<br>
◆ 设计数据合成流水线，利用生成模型向可导航场景注入真实障碍，显著丰富难负样本以高效训练停机制能力。<br>
◆ 实验表明该框架无需繁琐语言指令即可优于多个基线方法，并显著提升长程视觉语言导航在环境变化下的鲁棒性。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41446">Beyond Trial-and-Error: A Geospatial-Guided Active Reasoning Framework for Robust Aerial Vision-and-Language Navigation</a><p>本文针对空中视觉语言导航中目标小而模糊、现有反应式方法易被视觉相似干扰物误导的问题，提出GeoReasoner框架，将导航范式从反应式试错转变为地理空间引导的主动推理。<br>
◆ 首先通过预搜索地理空间推理获取区域级先验，约束目标假设空间，减少盲目搜索。<br>
◆ 其次开展假设驱动的主动探索，主动获取判别性证据以区分和修正竞争性目标假设。<br>
◆ 最后引入一致性感知的目标验证机制，在停止前对抗性评估多源互补证据，降低过早或错误确认目标的风险。<br>
◆ 在真实世界CityNav基准上，GeoReasoner在零样本空中VLN方法中取得新的SOTA，并与监督方法相比具有竞争力。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.33546">MOON: Learning When to Forget and How to Move On in Vision-and-Language Navigation</a> · <a href="https://github.com/AutoLab-SAI-SJTU/MOON">代码</a><p>论文针对视觉语言导航中错误动作导致偏离路线、历史信息引发行为惯性而难以恢复的问题，提出MOON框架，为冻结的VLN策略配备两个轻量模块以实现“知道何时遗忘、如何继续前进”。<br>
◆ 通过四组VLN策略的配对干预实验发现，偏离初期清空历史可使汇总成功率翻倍，而在路线上清空反而降低成功率，且偏离后期仅移除离路线帧帮助有限，揭示了行为惯性现象。<br>
◆ 设计偏离判断器决定何时遗忘，当预测智能体偏离路线时发出警报并清空历史。<br>
◆ 设计恢复策略，从警报状态出发用GRPO训练，学会如何前进，将仅靠采样发现的成功更多转化为单次贪婪 rollout 的成功。<br>
◆ 两个模块参数量不足基座1%，在R2R-CE和RxR-CE上取得对比方法中最高的R2R-CE成功率，分别将冻结基座成功率提升5.2和6.0个点。<br>
◆ 随机触发消融表明增益取决于清空历史的时机，且无需重训练即可零样本提升HM3D-OVON上的目标导航性能，说明偏离恢复关键在于知道何时遗忘。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39446">Ask to Evolve: A Unified Harness for Lifelong Embodied Navigation with Hybrid Action Space and Persistent Memory</a><p>论文针对具身智能体在物理世界中自主行动、主动交互与经验积累难以协同的问题，提出EvoLife统一导航框架，使多模态智能体能自主选择移动方式、主动提问并延续利用历史经验。<br>
◆ 方法上构建混合动作空间，同时支持路点导航、局部离散调整、像素级导航和目标导向导航，增强移动决策的灵活性。<br>
◆ 引入主动交互机制，智能体在遇到歧义或困难时可主动寻求澄清或帮助，平均每回合仅需1.87次交互。<br>
◆ 设计持久空间记忆，将观测与对话绑定到具体地点，保留有用经验以指导后续重访与任务执行。<br>
◆ 在四类任务家族的八个基准上验证，视觉语言导航与物体导航的四个百回合测试集首次访问成功率达100%。<br>
◆ 完整序列成功率在LHPR-VLN上达98%、GOAT-Bench上达94%，R2R重访场景SPL从82.23%提升至93.31%。<br>
◆ 多日物理导航实验进一步展示了探索、主动求助和重访记忆地点的能力，体现了经验积累与复用的有效性。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2608.07267">WNM-3D: A World Navigation Model with 3D Scene Conditioning for Closed-Loop VLN</a><p>本文针对连续视觉语言导航中生成式世界-动作模型缺乏几何感知条件的问题，提出WNM-3D，通过从单目RGB历史推断3D场景表示并以此条件化联合未来视角与动作生成。<br>
◆ 方法上使用冻结的前馈几何编码器从跨视角RGB历史提取几何表示，再由可训练的3D场景到Token适配器转换为定长场景前缀。<br>
◆ 通过块因果注意力使该前缀在联合去噪全程对每个未来视频-动作块持续可见，提供持久几何上下文。<br>
◆ 训练采用监督世界-动作学习、DAgger式策略访问状态适应以及反事实DanceGRPO精炼三阶段。<br>
◆ 在GN-Bench和VLN-CE上一致超越骨干匹配的WNM-2D对照，证实3D场景条件的增益跨视觉域成立。<br>
◆ 在GN-Bench上超越强VLN基线，并完成实体机器人闭环部署，消融支持适配器设计与DAgger-SFT和奖励引导精炼的互补作用。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38248">MATCH: Execution-Aware Hierarchical Reinforcement Learning for Vision-and-Language Navigation in Continuous Environment</a><p>针对VLN-CE中规划与执行割裂、执行器固定不变的问题，论文提出MATCH框架，联合学习语言条件规划器与目标条件原语动作执行器。<br>
◆ 构建执行感知拓扑图，表示依赖起点的执行选项，并融合执行器价值估计与已实现结果记忆，使规划器能选择执行请求并用有界连续偏移细化目标。<br>
◆ 设计转移感知稠密宏奖励，在参考路径有序进度与执行残差之间取得平衡，鼓励可执行请求而不以局部成功替代指令遵循。<br>
◆ 采用分阶段课程并最终同步进行on-policy更新，执行器在规划器生成的请求上学习，规划器则根据执行器当前行为调整请求。<br>
◆ 仅0.5B参数即在R2R-CE和RxR-CE基准上取得最先进性能，初步真实机器人部署也展示了实用潜力。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.35066">MemVLN: Streaming Episodic Memory for Vision-Language Navigation</a><p>本文针对VLM流式智能体在长时程视觉语言导航中难以维持持久情节记忆的问题，提出MemVLN流式情节记忆框架。<br>
◆ 构建有界压缩感知特征库，以时间步和动作推导的相对位姿标注，并通过交叉注意力生成紧凑记忆令牌。<br>
◆ 将记忆模块与冻结的预训练几何编码器配对，设计基于掩码的轨迹摘要任务和多粒度子轨迹分解，迫使模型仅凭情节记忆重建路线。<br>
◆ 仅在官方R2R/RxR轨迹上训练，即在标准VLN-CE基准多数指标上取得最先进性能。<br>
◆ 长时程分析揭示了情节记忆何时有用；物理场景30条指令episode中24条作示范后训练、6条留出测试。<br>
◆ 留出测试上成功率由VLM基线17%提升至40%，后训练进一步提升至47%。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2606.01621">Goal2Pixel: Grounding Goals to Pixels for Vision-Language Navigation</a> · <a href="https://baobao0926.github.io/Goal2Pixel/">代码</a><p>本文针对连续环境视觉语言导航中VLM动作预测接口歧义、短视且查询低效的问题，提出Goal2Pixel纯像素范式，将导航重构为可导航像素定位。<br>
◆ 以图像平面作为VLM推理与机器人运动的统一空间接口，预测可见可导航像素并反投影为三维路点，用左/右/下辅助区域编码转向与停止。<br>
◆ 提出可见性感知关键帧记忆ViKeyMem，支持长程导航，性能与效率权衡良好，训练成本降低超50%。<br>
◆ 引入语义嵌入和坐标感知辅助损失，使预训练VLM适配可导航像素定位。<br>
◆ 无外部数据训练下在R2R-CE和RxR-CE达竞争性SOTA，R2R-CE Val-Unseen达54.1% SR和52.5% SPL，每回合仅7.75次VLM调用。<br>
◆ 相比直接动作预测，SR提升21.2个百分点，VLM调用减少6倍。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2512.02631">SeeNav-Agent: Enhancing Vision-Language Navigation with Visual Prompt and Step-Level Policy Optimization</a><p>本文针对基于大视觉语言模型的视觉语言导航智能体在感知、推理和规划中易出错的问题，提出SeeNav-Agent框架。<br>
◆ 引入双视角视觉提示技术，减少视觉模块幻觉并增强对当前空间状态的理解。<br>
◆ 设计步骤级强化微调方法SRGPO，定义可验证的过程奖励并通过随机分组导航步骤实现高效步骤级优势估计。<br>
◆ SRGPO为强化微调提供稠密奖励信号，提升智能体规划能力。<br>
◆ 零样本视觉提示模块使GPT-4.1在Embench-Nav上达到86.7%导航成功率，超越现有最佳模型约20个百分点，在VLN-CE上较基模型提升11.1个百分点。<br>
◆ 视觉提示加SRGPO使Qwen2.5-VL-3B达到72.3%成功率，在Embench-Nav上超越最佳现有模型5.6个百分点，在VLN-CE上较基线提升8.9个百分点，且相比GRPO和GiGPO在训练稳定性、收敛效率和泛化能力上均有显著提升。</p></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34028">Explaining Navigation Decisions: Stage-Aware Visual Attribution for Vision-Language Navigation</a><p>针对VLN中当前动作证据分布于历史与当前观测、且对应不同指令阶段而现有方法存在“指令阶段不敏感”的问题，论文提出阶段感知归因框架。<br>
◆ 构建以动作为条件的时序指令—视觉归因，将跨观测证据与动作决策关联。<br>
◆ 将归因投影到指令空间估计阶段关联，并据此聚合相关历史证据以细化当前解释。<br>
◆ 引入指令引导的空间滤波器，抑制孤立响应并保留紧凑的指令相关区域。<br>
在多种VLN策略和基准上，该方法归因质量优于现有方法，并可作为失败案例分析工具。<br>
最后，论文在Unitree G1机器人上验证了其真实导航适用性。</p></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2609.20191">VLN on the Fly: An Onboard Vision-Language Navigation Stack for Aerial Robots</a><p>论文针对空中机器人机上视觉语言导航中计算受限、单阶段错误难隔离的问题，提出一种将 grounding、规划与控制保持为独立可检查阶段的模块化机上导航栈。<br>
◆ 方法上用量化 VLM 将指令定位到粗粒度图像格，再用深度提升为 3D 目标，实现语言到三维目标的可解释 grounding。<br>
◆ 规划阶段采用快速 B 样条规划器生成可行轨迹，控制阶段用预训练强化学习策略跨四旋翼跟踪轨迹并输出电机指令。<br>
◆ 结果为在受控室内环境中对三类日常指称物完成 15 次机上飞行，13 次成功到达目标，平均目标误差 5.72 cm。<br>
◆ 机上 GPU 平均利用率仅 39.3%，说明模块化栈在有限算力下仍可实时运行并保留可观测性与安全检查。<br>
◆ 另在 6 次杂乱环境试验中，该栈在机上感知门控下实现无碰撞轨迹跟踪，验证了其在杂乱场景中的实用性。</p></td></tr>
<tr><td>2026.10.24</td><td><a href="https://arxiv.org/pdf/2610.33794">One Scan is Enough: Demonstration-Free Adaptation for Language-Guided Navigation</a><p>论文针对语言引导导航策略在新建筑中部署时因布局、外观和语言漂移而性能下降、且人工遥操作示范难以规模化的问题，提出用一次简短的iPhone扫描替代人工示范实现无示范场景自适应。<br>
◆ Scan2Instruction将单次扫描编译为完整训练环境，自动合成带接地指令的可执行导航回合。<br>
◆ PRPT-KS直接从重建场景中读取闭式帕累托效用完成策略自适应，无需学习型评判器，也无需人工标注。<br>
◆ 在五个真实环境中，两套设计使RealNav达到85%的真机成功率，而用人工示范后训练的基线仅为49%。<br>
◆ 在同一建筑未扫描区域仍达到82%成功率，同一基线仅为41%。<br>
◆ 该工作将语言引导导航的无示范场景自适应从设想变为可运行现实。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32697">SP-Guide: Enhancing Aerial Vision-Language Navigation with Spatial Priors</a><p>本文针对空中视觉语言导航中跨模态空间对齐依赖稀疏导航监督学习的问题，提出基于Transformer的目标预测框架SP-Guide，通过引入物理空间先验增强对齐能力。<br>
◆ 提出空间先验跨模态编码器，将视点中心RGB观测与全局锚定历史地图进行显式空间对齐。<br>
◆ 设计指令增强解码器，强化语言指令对目标预测的引导作用。<br>
◆ 引入目标收敛过滤器，对终端目标进行精细化修正。<br>
◆ 在CityNav基准上成功率优于代表性基线，且在未见环境中提升最大。<br>
◆ 结果表明物理落地的空间先验为鲁棒空中视觉语言导航提供了有效归纳偏置。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31762">See What I Need, Dream What I Want: A Navigation Foundation Model on a Self-Constructed Representation Space</a><p>针对导航策略应基于何种视觉表征的问题，本文提出RepresentNav导航基础模型，通过策略自身目标从视觉基础模型构建自建表征空间。<br>
◆ 提出表示残差模块，用紧凑的三层Transformer对多个互补视觉基础模型全深度特征进行注意力融合，使策略学会按需“看见”导航所需信息。<br>
◆ 在同一表征空间中引入潜在思维链，在每次动作前预测下一时刻场景表征，并以JEPA架构与策略端到端联合训练，加入下一表征预测损失和目标正则化。<br>
◆ 在VLNVerse细粒度任务上成功率达83.80%，超越此前最优20.05个百分点；在EVT-Bench干扰跟踪任务上单相机达85.5%（+10.1），并在VLN-CE R2R、EVT-Bench及两个点目标基准上刷新最优。<br>
◆ 相同编码器下，自建空间明显优于简单拼接输出，并学会不均匀地加权各层特征；在其中“做梦”使碰撞减少四分之一。<br>
◆ 单个 dreamed 潜在向量可解码出下一时刻场景的深度、语义和3D占据，精度超过预训练编码器对真实未来帧的编码，且占据从未被监督，展现出紧凑潜在世界模型特性。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30643">Asking Less, Adapting Better: Feedback-Efficient Test-Time Adaptation for Vision-and-Language Navigation</a><p>本文针对视觉语言导航智能体在未知环境中因分布偏移导致性能下降、现有测试时适应方法易产生误差累积且反馈利用效率低的问题，提出反馈高效的测试时适应方法FETA，通过分层样本选择与差异感知优化提升反馈效率和优化可靠性。<br>
◆ 提出分层样本选择策略：先筛选归一化策略熵波动较大的轨迹，再在轨迹内用熵-梯度显著性准则定位关键动作，仅对该动作查询一次二值正确性反馈，减少不必要的人工干预。<br>
◆ 设计差异感知熵优化目标：仅在查询步骤更新策略，并根据预测与反馈差异自适应缩放权重，对差异更大的样本赋予更高相对权重，提升优化粒度匹配度与可靠性。<br>
◆ 实验在多个基准上达到最先进性能，且所需人工干预更少。<br>
◆ 方法在噪声反馈和持续适应设置下保持鲁棒性。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30609">KinoUAV: A Benchmark for Safe and Stable UAV Vision-Language Navigation with Kinodynamic Modeling</a><p>论文针对现有无人机视觉语言导航未显式引入运动动力学建模与安全距离、导致偏航率高碰撞多成功率低的问题，提出KinoUAV基准，包含数据集与KinoUAV-Agent。<br>
◆ 构建分层运动动力学轨迹生成流程，基于全局规划航点链并以加速度动作驱动，在速度、加速度和加加速度约束下分段生成轨迹，降低振荡提升稳定性。<br>
◆ 在数据集中引入方向自由空间距离（DFD）标签，描述安全运动决策所需的可用间隙。<br>
◆ KinoUAV-Agent预测DFD并据此生成安全动作，将感知与动作决策解耦，实现自主避障并提升导航安全性。<br>
◆ 提出Cruise-Seek任务，无人机先进入目标区域再搜索目标，降低搜索难度并提高导航成功率。<br>
◆ 实验表明KinoUAV-Agent优于现有方法，取得最高成功率，同时保持较低绝对偏航率与碰撞率，验证了运动动力学建模对安全稳定导航的有效性。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2508.07406">AgriVLN: Vision-and-Language Navigation for Agricultural Robots</a> · <a href="https://github.com/AlexTraveling/AgriVLN">代码</a><p>本文针对农业机器人缺乏专用视觉语言导航基准与方法的问题，构建了A2A基准并提出AgriVLN方法。<br>
◆ 构建A2A基准，包含6类农业场景的1560个导航回合，采用分步指令格式和连续动作环境。<br>
◆ 发现现有先进VLN方法在短指令上表现良好但在长指令上表现较差。<br>
◆ 设计STL模块，将复杂指令分解为简单子任务列表，帮助决策者聚焦当前短子任务而非整条长指令。<br>
◆ 将STL集成到NavGPT骨干网络形成AgriVLN，使成功率从0.33提升至0.47，导航误差仅从2.76米微增至2.91米。<br>
◆ 通过消融实验和案例研究讨论了AgriVLN在不同子任务数量和场景类别下的有效性与局限性。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27696">PanoGraphGS: Unifying Panoptic Segmentation and Hierarchical 3D Scene Graphs with Gaussian Splatting</a> · <a href="https://github.com/gaojh0333/PanoGraphGS">代码</a><p>本文针对3D场景图构建中跨视角语义与实例一致性难题，提出统一全景分割与分层3D场景图的PanoGraphGS框架，在共享高斯几何上联合学习语义与实例特征。<br>
◆ 采用原型语义学习和关联式实例学习，实现跨视角一致的全景预测，并支持新视角全景分割与高斯级直接全景解码。<br>
◆ 设计语义感知场景图模块，恢复楼层-房间-物品-对象的分层结构及其包含与空间关系。<br>
◆ 发布真实世界全景场景理解数据集NaviGS，提供3DGS、网格、RGB、语义和深度数据。<br>
◆ 在Replica和NaviGS上，对象节点准确率平均超越最强基线50个百分点以上。<br>
◆ 在2D全景分割上达到所评估方法中的最新水平，验证了分层3D场景理解与2D全景分割的有效性。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26545">ReInsVLN: Revisiting Historical Evidence for Training-Free Vision-and-Language Navigation</a><p>论文针对视觉语言导航中历史观测冗余且已保留信息未被充分利用的问题，提出免训练框架ReInsVLN，通过压缩记忆构建与定期历史回顾提醒提升冻结导航器的历史利用能力。<br>
◆ 提出诊断基准ReInsBench，通过受控延续试验发现历史回顾式重指令可利用现有任务上下文恢复导航失败。<br>
◆ 设计覆盖与指令感知压缩，结合时间冗余削减、覆盖感知保护和指令引导的token选择构造紧凑视觉上下文。<br>
◆ 提出遗忘启发式历史提醒，按预设调度引导导航器重访保留观测，且无需额外模型调用。<br>
◆ 在R2R Val-Unseen上，相比原生StreamVLN和InternVLA-N1成功率分别提升8.48和3.37个百分点，达到64.27%和64.44%。<br>
◆ 视觉压缩在基本保持导航性能的同时，将预填充延迟和KV缓存内存分别最多降低21.77%和32.25%。<br>
◆ 在人形与四足机器人真实试验中验证了其对顺序指令跟随和序数导航的适用性。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.25687">Revealing and Bridging the Physical Executability Gap in Vision-Language Navigation</a><p>论文指出现有连续视觉语言导航评估因仿真器宽松接触模型掩盖物理不可行动作，形成语义能力与具身实现间的物理可执行性鸿沟，并提出视觉-语义可通行性对齐框架VeSTA，使导航策略与物理可执行未来对齐。<br>
◆ 定义视觉-语义可通行性为预测指令条件下语义有效、几何可行且物理鲁棒轨迹的能力。<br>
◆ 提出轨迹相对组策略优化，利用严格接触反馈重塑候选轨迹分布，提升可执行支撑。<br>
◆ 设计可通行性风险评论器，学习风险调整的标量效用，用于多模态未来候选的风险感知选择。<br>
◆ 在R2R和RxR上实验表明现有VLN智能体高度依赖仿真器接触语义，严格接触评估下VeSTA显著减少碰撞失败并保持或提升到达成功率。<br>
◆ 受控真实机器人实验证明所学偏好可迁移至仿真之外。</p></td></tr>
<tr><td>2026.10.18</td><td><a href="https://arxiv.org/pdf/2610.25130">Structure over Reasoning: Unified Zero-Shot Navigation with a Small Vision-Language Model</a><p>论文提出“结构优先”的小视觉语言模型零样本导航框架，将小模型不可靠的路线推理转化为可累积的感知证据，并由地图结构完成导航决策。<br>
◆ 每步只向Qwen3-VL-4B询问方向感知与是否停止，并对含路线指令的视图增加门控前沿查询，答案仅作证据而非直接动作。<br>
◆ 在鸟瞰地图上构建路线盲语义场，用温度化更新累积方向分数，避免依赖小模型薄弱的路线推理。<br>
◆ 用骨架图提供前沿与测地距离，并以轨迹一致性门和预算强制返回组成两阶段终止器，将不可靠停止投票转为终止点。<br>
◆ 统一安装与预算下重跑基线，在VLNVerse两个粒度上平均成功率超过全部四个零样本基线，但最强粗粒度基线的配对区间含零。<br>
消融显示终止是主导杠杆，十三次让模型承担更多导航的尝试均无可靠增益，且智能体已在Unitree Go2四足机器人上以板外推理运行。</p></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2607.26148">Embodied Agents Take Control: Minimal-Interface Zero-Shot Agents Rival Industrial-Scale Policies in Vision-and-Language Navigation</a><p>本文研究通用多模态模型能否通过极简接口自主主导具身智能体的感知—行动—验证—自纠决策闭环，提出“智能体化具身控制”框架并系统评测十四个前沿模型。<br>
◆ 方法上让推理模型直接驱动每一步动作，保持推理与控制对齐，仅使用单目RGB和原始动作，在六个导航与具身问答基准上开展零样本评测。<br>
◆ 在100回合子集上，最佳智能体超越已发表成绩并接近或超过人类测试者，说明控制闭环的“主导者”至关重要。<br>
◆ 同一强模型下，SmartWay与O2C-Nav在R2R-CE上成功率明显更低，凸显交互结构设计的影响。<br>
◆ 轻量级mini-swe-agent框架与厂商框架表现相当，更强模型更受益于可选而非强制的路点提示。<br>
◆ 引入SLAM可将R2R-CE成功率提升至88%，但实体试验暴露出本体感知、执行反馈与持久空间理解方面的局限。</p></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2604.27620">SpaAct: Spatially-Activated Transition Learning with Curriculum Adaptation for Vision-Language Navigation</a><p>本文针对视觉语言导航中VLM缺乏动态空间感知的问题，提出SpaAct训练框架，通过空间激活任务与课程自适应实现VLM向VLN的有效适配。<br>
◆ 核心洞察是VLN适配需要赋予VLM两种互补能力：回溯动作推理（why）与前向转移预测（how）。<br>
◆ 设计两个空间激活任务：动作回溯要求模型从视觉转移推断已执行动作序列，未来帧选择要求模型基于历史和动作预测视觉转移，以轻量监督促进动态空间感知。<br>
◆ 提出TriPA三因子渐进自适应课程学习方法，按由易到难组织训练样本，使模型从基础运动逐步习得长程推理的导航技能。<br>
◆ 在标准VLN-CE基准上，SpaAct持续提升基于VLM的导航性能并达到最新最优结果，代码与模型将开源。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.22812">PASS-VLN: Passability-Aware Local-Command Vision-and-Language Navigation</a><p>本文针对现有视觉语言导航基准默认指令可执行、忽视机器人本体约束下局部通行与无碰撞执行的问题，提出PASS-VLN基准与模型，通过将机身宽度编码为障碍膨胀并融合几何、视觉与语言信息来生成离散潜在动作码，实现闭环局部执行。<br>
◆ 基准设计保持场景、指令、起始位姿和参考路线固定，仅改变机器人机身宽度，要求可通行时完成目标、受阻时提前停止，从而单独评估本体依赖的局部物理执行能力。<br>
◆ 模型在深度导出的局部鸟瞰图中以障碍膨胀编码机身宽度，融合几何与视觉语言上下文，预测离散潜在动作码供连续闭环执行。<br>
◆ 实验显示PASS-VLN较在本基准上微调的强VLN模型将无碰撞成功率提升约12个百分点，并能随本体约束调整前进与停止行为、泛化到未见机身宽度。<br>
◆ 与高层规划器集成时，PASS-VLN以更少局部指令取得更高成功率，真实世界部署也验证了其作为底层执行器的有效性。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2603.20804">Does Peer Observation Help? Vision-Sharing Collaboration for Vision-Language Navigation</a><p>本文针对视觉语言导航中智能体因部分可观测性只能依赖自身访问位置积累知识的局限，提出Co-VLN框架，系统探究并行导航智能体之间共享同伴观测能否及如何提升导航性能。<br>
◆ 框架设计极简且模型无关，当独立导航的智能体识别出共同经过的位置时，交换结构化感知记忆，从而在不增加额外探索成本的情况下扩展各自感知范围。<br>
◆ 在R2R基准上选取学习型DUET和零样本MapGPT两种代表性范式进行验证，结果显示视觉共享使两种范式均获得显著性能提升。<br>
◆ 通过大量分析实验系统揭示了同伴观测共享在视觉语言导航中的内在动态机制，为协作式具身导航后续研究奠定基础。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.07396">What the Elevation Map Cannot See: Semantic-Aware Locomotion and Execution-Aware Navigation for Humanoid Robot</a><p>针对现有VLN基准假设高程图可见所有危险且实际运动与期望一致的问题，论文构建了同时建模高程细微危险与执行偏差的仿真基准并提出闭环控制框架。<br>
◆ 基准引入语义上难以从高程图分辨的危险物（如倒瓶、手机、水渍）以及运动策略避障导致的指令-执行偏差。<br>
◆ 提出闭环VLN+运动控制框架，持续将高层导航与机器人实际状态重新对齐以抑制偏差累积。<br>
◆ 实验表明语义输入可减少与高程图难以表征危险的接触，抗偏差机制提升导航成功率。<br>
◆ 在Unitree G1实体人形机器人上验证了运动策略，并强调需联合评估路径完成与危险规避。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18478">MemoryVLN: From Ego-Aware Memory Representation to Cross-Context Memory Reuse in Vision-Language Navigation</a><p>论文提出MemoryVLN，一个面向视觉语言导航的统一记忆驱动系统，旨在解决LVLM在长时程导航中上下文长度受限、历史冗余和空间对齐不稳定等问题。<br>
◆ 提出长序列压缩，用遗忘曲线启发的时间采样，在有限token预算下保留近期密集证据和远期稀疏代表性观测。<br>
◆ 提出自我中心感知记忆表示，融合二维语义token、三维几何token和六维智能体位姿，使记忆同时编码看到什么和在哪里看到。<br>
◆ 提出分层记忆库，通过跨上下文热启动和置信度控制写回，维护episode内与上下文级记忆。<br>
◆ 提出记忆增强，依据当前导航状态检索Top-K相关记忆并与当前视觉token融合。<br>
在R2R-CE和RxR-CE上，该方法相比最先进基线在成功率上分别提升约2%和6.5%，验证了压缩、空间落地、选择性检索与复用历史经验的有效性。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2607.02417">LIME: Learning Intent-aware Camera Motion from Egocentric Video</a><p>本文提出视觉语言条件相机运动生成任务，并设计了LIME模型，从第一人称视频中学习意图感知的相机运动。<br>
◆ 将相机运动建模为一等动作，给定当前RGB观测和自然语言意图，预测下一观测的相对目标相机位姿。<br>
◆ 通过事后标注从第一人称视频挖掘多意图相机运动监督，为每个相对SE(3)目标位姿配对合理意图与观测增益描述。<br>
◆ 模型结合自回归观测增益输出与连续流匹配位姿头，联合预测下一视图应揭示的内容并表征多假设目标视图。<br>
◆ 在视角预测实验和下游机器人任务中验证，LIME能从被动第一人称视频学习意图条件相机运动。<br>
◆ 将普通人录制视频转化为可复用的主动感知原语监督，支持通用视角选择、操作、具身问答和中距离导航。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2609.39207">ASENA: Self-evolving Agents for Embodied Navigation</a><p>本文针对通用编码智能体难以直接驱动机器人完成具身导航与操作的问题，提出ASENA系统，通过统一机器人接口让智能体读取传感器、编写并执行程序、检查结果并修复失败，在固定模型权重下实现自我进化。<br>
◆ 方法上，ASENA让编码智能体在统一harness中编程控制人形机器人的导航、操作与交互，并持久化复用笔记和可执行技能。<br>
◆ 提出ASENA-VLN，一个4B单目导航策略，共享视觉语言解码器在路径指令、VQA和新构建的几何原子导航任务数据上训练，可预测长程与短程轨迹。<br>
◆ 作为独立策略，ASENA-VLN在R2R上成功率达68.7%，在RxR上达70.2%，均为当前最优。<br>
◆ 与编码智能体集成后，在两个智能体基准上成功率均提升11个百分点并缩短执行时间；经十轮100任务子集迭代，R2R成功率从72%升至98%，RxR从65%升至89%。<br>
◆ 在具身问答上以更少交互步数取得最优准确率，并在Unitree G1上无预建地图演示了搜索、视觉检查、空间推理、手势合成及取物搬运交接等移动操作。</p></td></tr>
<tr><td>2026.10.11</td><td><a href="https://arxiv.org/pdf/2610.15782">Data-Centric Recursive Self-Improvement for Navigation via Policy-Synchronized Language-Action Dual Bootstrapping</a><p>针对现有视觉语言导航数据合成中导航与指令生成模型分离、全轨迹固定模型标注导致监督滞后于策略演化的问题，论文提出RSI-Nav，一个基于策略同步的语言-动作双自举的数据中心递归自改进框架。<br>
◆ 核心创新是将视觉-语言到动作的指令跟随与视觉-动作到语言的指令生成统一在共享模型中，实现双向自举。<br>
◆ 方法上采用小分片渐进处理无标注轨迹：当前模型生成指令、执行评估目标完成度与路径效率、保留合格样本并立即更新，再处理下一分片。<br>
◆ 分片式更新使新生成的监督信号始终与演化中的策略保持同步，避免标注滞后。<br>
◆ 框架还融入空间理解数据，以增强导航所需的空间推理能力。<br>
◆ 实验结果显示，RSI-Nav在R2R-CE上达到68.6%成功率，在RxR-CE上达到72.4%成功率，同时指令生成效用更强，递归演化后空间理解也有适度提升。</p></td></tr>
<tr><td>2026.10.11</td><td><a href="https://arxiv.org/pdf/2610.15595">FireNav: Decision-Oriented Reconstruction Evidence Routing for Vision-Language Navigation in Indoor Fire Environments</a><p>本文针对室内火灾环境下视觉退化严重损害视觉语言导航的指令理解、路点预测与长程探索问题，提出面向决策的重建证据路由框架FireNav，将视觉恢复与导航效用对齐。<br>
◆ 构建FireVLN-Bench基准，提供保留任务语义的干净参考、安全监督及连续导航与机器人动力学执行的匹配设置。<br>
◆ 保留原生视觉token，将潜在重建特征作为辅助证据，由轻量路由器依据视觉特征、任务上下文和先前执行状态决定是否接纳该证据及其贡献强度。<br>
◆ 提出决策效用校准，在同一状态下比较有无候选证据时的动作预测损失，据此监督证据选择对路点、朝向和到达预测的贡献。<br>
◆ 实验表明FireNav在多种评估设置下的导航成功率和路径效率均持续优于最先进基线方法。</p></td></tr>
<tr><td>2026.10.11</td><td><a href="https://arxiv.org/pdf/2605.17249">SEDualVLN: A Spatially-Enhanced Dual-System Framework for Vision-Language Navigation</a><p>本文针对端到端VLM方法难以处理长时程导航且缺乏动态推理能力、零样本模块化方法空间 grounding 不足且推理耗时的问题，提出空间增强的双系统VLN框架SEDualVLN。<br>
◆ 系统1为增强全局与局部空间感知的VLM模型，负责高频动作生成。<br>
◆ 系统2将通用MLLM与建图模块结合，利用实时3D地图俯视图和渲染路径图像流进行低频路点规划。<br>
◆ 两系统利用互补的空间表示提升智能体的空间理解能力，通过快慢协同方式完成导航任务。<br>
◆ 在VLN-CE基准上取得最先进性能。<br>
◆ 消融实验验证了各系统与模块的有效性。</p></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.15038">Training-Free Multi-Agent Cooperative Embodied Search from Uncertain Vision-Language Priors</a><p>本文针对无地图环境下部分可观测且视觉语言先验不确定的多智能体多目标搜索问题，提出一种轻量、免训练、不确定性感知的协作框架，将高层语义推理与底层执行解耦。<br>
◆ 以可扩展图优化骨干替代端到端导航策略学习，多模态大模型仅作为假设生成器，输出语义区域、目标位置线索和可导航连接。<br>
◆ 将模型输出视为不确定先验，结合在线观测与图上下文证据进行在线修正，提升对错误推断的鲁棒性。<br>
◆ 协作导航建模为滚动时域多智能体混合整数线性规划，采用词典序目标：先最大化目标导向奖励，再最小化行程、不确定边使用与重复访问。<br>
◆ 在100个Matterport3D测试案例上，目标覆盖率与搜索效率优于代表性基线，共享信息与联合规划使智能体工作量更均衡。<br>
◆ 框架在抽象图上运行、不依赖具身策略参数，可扩展至不同智能体与目标数量，泛化到未见环境并兼容不同感知模块与底层控制器而无需重训练。</p></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.14702">BGC-Nav: Cross-Altitude Multi-UAV Collaborative Navigation via Belief-Guided Coupling</a> · <a href="https://github.com/uestchjw/BGC-Nav">代码</a><p>本文针对户外单无人机搜救中部分可观测导致导航困难、现有跨高度协作方法依赖精确定位和刚性目标分配的问题，提出免训练的跨高度协作框架BGC-Nav，通过信念引导耦合实现鲁棒导航。<br>
◆ 高层无人机维护编码任务条件先验的全局信念记忆，为低层智能体提供高层观测引导。<br>
◆ 低层智能体通过局部穷尽记忆、局部吸引增强和方向信念先验将全局信念融入决策。<br>
◆ 方向信念先验仅作为建议性偏置而非刚性指令，从而保留低层探索自主性。<br>
◆ 在ESARBench基准上，BGC-Nav持续优于最先进的单智能体和协作方法。<br>
◆ 框架无需训练即可部署，代码已开源。</p></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.14682">Successful but Unsafe: An Analytical Benchmark for Revealing Collisions in Vision-and-Language Navigation</a><p>论文针对视觉语言导航中仅用成功率与路径效率评估、忽视碰撞安全的问题，提出VLN-Safe基准，在滑动与阻挡两种评估机制下系统分析智能体的碰撞行为。<br>
◆ 基准设计滑动与阻挡两种互补评估机制：滑动沿用常见评测实践，阻挡使诱发碰撞的动作无法前进，更直接暴露不安全行为的后果。<br>
◆ 在R2R-CE上测试六个已发表智能体，滑动机制下38.5%至56.8%的成功片段含接触，切换为阻挡后成功率下降11.7至36.1个百分点。<br>
◆ 分析碰撞预警信号发现，深度几何与近期运动历史比策略衍生信号更具信息量，而策略偏好动作附近很少存在安全替代动作。<br>
◆ 提出免训练的碰撞防护器，否决高风险前进动作、执行逃离机动后交还控制权，在阻挡机制下将碰撞步数减少62%至98%，成功率提升6.9至29.3个百分点。<br>
◆ 在滑动机制下防护器保持成功率不变，同时将无碰撞成功占比提高4.1至12.4个百分点，揭示任务成功与碰撞安全导航之间存在显著差距。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13122">GuidedNav: Shaping Vision-Language Navigation Representations through Pre-action Attention and Spatial Guidance</a><p>本文针对视觉语言导航中端到端策略仅靠动作监督易过拟合、缺乏可泛化任务定位与几何理解的问题，提出GuidedNav统一框架，通过训练时引导显式塑造指令到动作的表征。<br>
◆ 方法核心是子任务与地标引导，将原生预动作注意力导向当前活跃指令片段和相关视觉区域，使动作预测基于当前目标证据。<br>
◆ 引入空间引导，使策略内部表征对齐能捕捉长时程上下文与局部空间结构的几何特征，强化导航几何理解。<br>
◆ 上述引导仅在训练阶段施加，推理时无需中间文本推理或在线几何编码，避免额外开销且推理更快。<br>
◆ 发布Guided-R2R和Guided-RxR两个富标注导航数据集，支持更具可解释性的VLN研究。<br>
◆ 在R2R-CE和RxR-CE val-unseen上相较最强先前单目RGB策略成功率分别提升8.1%和13.1%，达到同类最优并具现实迁移性。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13104">Robust Vision-Language Navigation with Awareness of Instruction-Execution Progress</a><p>本文针对视觉语言导航中已执行指令内容干扰后续决策的问题，提出耦合进度估计与导航决策的VLN-AIEP框架。<br>
◆ 方法通过将已访问轨迹与指令关联，抑制对应已执行内容的嵌入，再用待执行内容匹配候选位置。<br>
◆ 该耦合使正确导航决策依赖准确进度估计，从而让进度估计器直接从导航决策标签学习，无需显式进度标注。<br>
◆ 构建地标锚定的轨迹表示，编码指令所指地标的语义标签与视角相对几何，作为空间参照关联已访问轨迹与已执行指令。<br>
◆ 在R2R、RxR、CVDN和R2R-CE上的实验表明，该方法在多项指标上取得良好性能。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2603.13833">ImagiNav: Scalable Embodied Navigation via Generative Visual Prediction and Inverse Dynamics</a> · <a href="https://j1dan.github.io/ImagiNav">代码</a><p>针对视觉语言导航依赖昂贵且特定于本体的机器人数据、仿真场景多样性有限导致泛化困难的问题，本文提出ImagiNav，一种在视觉空间中进行导航规划的分层范式。<br>
◆ 该方法不直接预测路径点，而是根据语言指令合成未来的第一人称视角视频作为高层规划，再由逆动力学模型解析出度量轨迹用于执行。<br>
◆ 通过将规划与机器人执行解耦，该范式能够直接利用多样化的野外导航视频数据，无需机器人演示。<br>
◆ 作者开发了自动标注数据管线，提升了运动标注的准确性，为大规模数据利用提供支撑。<br>
◆ 实验表明ImagiNav在无需机器人演示的情况下实现了对机器人导航的强零样本迁移，展示了从无标注开放世界数据中学习导航的潜力。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2603.09163">SPAN-Nav: Generalized Spatial Awareness for Versatile Embodied Navigation</a><p>本文针对VLM具身导航中空间感知不足导致复杂环境路径规划不可靠的问题，提出端到端基础模型SPAN-Nav，通过RGB视频流注入通用3D空间感知能力。<br>
◆ 利用大规模室内外环境上的占据预测任务提取空间先验，实现跨场景空间感知泛化。<br>
◆ 提出紧凑空间表示，发现单个token即可封装导航所需的粗粒度空间线索，大幅降低计算负担。<br>
◆ 借鉴思维链机制，用该单空间token将空间线索显式注入动作推理，端到端完成空间感知与决策。<br>
◆ 通过多任务协同训练从通用空间先验中捕获任务自适应线索，使缺乏显式空间监督的任务也能获得鲁棒空间感知。<br>
◆ 构建420万条占据标注的大规模数据集覆盖室内外多类导航任务，并在三个基准上取得SOTA，真实世界实验验证了泛化性与实用可靠性。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10635">Speaking the Navigator&#x27;s Language: Trajectory-Grounded Instruction Translation for Frozen Aerial VLN Agents</a><p>论文针对空中视觉语言导航中用户简短意图指令与导航器训练所用详细轨迹指令之间的“指令鸿沟”问题，提出轨迹锚定的指令翻译器TGIT，在冻结导航器前提下将弱指令翻译为可执行指令。<br>
◆ 方法核心是利用语言模型参照人类风格示例，将原始详细指令转换为配对的意图中心弱指令，以规模化构造翻译器训练数据。<br>
◆ TGIT作为前端模块保持导航器冻结，通过导航器的轨迹执行结果学习如何把弱输入翻译成智能体可执行的指令。<br>
◆ 在冻结的OpenFly导航器上，原始指令成功率从31.03%降至11.33%，弱指令训练后提升至15.27%，经TGIT翻译后弱输入成功率达37.93%。<br>
◆ 翻译器可零样本迁移到真实人类指令，成功率从11.33%提升至32.51%，并在留出OpenFly上从4.95%提升至20.79%。<br>
◆ 该方法还在CityNav和AirVLN上取得恢复性提升，表明其具有跨数据集泛化能力。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10421">AirGroundVLN: A Large-Scale Benchmark for Goal-Oriented Air-Ground Collaborative Vision-and-Language Navigation</a><p>论文针对空地协同目标导向视觉语言导航缺乏大规模基准及跨平台时空一致性难保持、非对称空间可观测性限制规划可靠性等问题，提出AirGroundVLN基准与AG-CoNAV参考框架。<br>
◆ 构建AirGroundVLN基准，含10281个导航回合、955个目标实例，覆盖19个Unreal Engine环境，提供已见/未见划分和空中可见性评估协议。<br>
◆ 提出时空锚定协同记忆（SACM），在空地观测间维护并检索空间一致的历史上下文，缓解跨平台跨时间的上下文断裂。<br>
◆ 提出空中引导区域到局部规划（AGRLP），将区域级空中引导与细粒度地面导航相结合，应对空地感知非对称性。<br>
◆ 大量实验验证AG-CoNAV的有效性，并确立AirGroundVLN作为未来研究的综合基准。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2609.35965">Systematic Multi-Agent Vision-and-Language Navigation: Formulation, Benchmark, and Method</a> · <a href="https://xyz9911.github.io/mavln">代码</a><p>本文首次将多智能体视觉语言导航系统化形式化为带依赖与资源约束的协调问题，并提出基准MAVLN与协调导航系统TRISS。<br>
◆ 形式化定义：将多智能体VLN建模为受约束协调问题，任务包含带依赖关系及存在锁、持有链等资源约束的子任务。<br>
◆ 基准构建：通过四阶段可验证流程生成MAVLN数据集，涵盖145个场景、11,724个回合，支持最多4个智能体及三种指令模式，并配套约束感知评测指标。<br>
◆ 方法创新：TRISS耦合基于LLM的子任务调度器、将各智能体探索转化为团队知识的共享拓扑记忆，以及将并发意图落实为无碰撞路径的冲突感知执行机制。<br>
◆ 实验结论：大量实验确立TRISS为综合基线，并揭示调度、规划与执行各环节仍有显著提升空间，凸显MAVLN约束下多智能体协调的挑战。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2608.09196">SAIN: Structure-Aware Interactive Navigation with Active Dialogue Grounding for Mobile Robot</a> · <a href="https://zorattc.github.io/SAIN/">代码</a><p>论文针对交互式实例目标导航中模糊指令需主动提问、现有方法仅将答案作瞬时文本提示的问题，提出零样本框架SAIN，将主动对话转化为持久导航状态。<br>
◆ 核心创新是将对话回答编译为目标证据、路径级走廊记忆和物体候选标签，而非一次性文本线索。<br>
◆ 这些状态分别存入结构化数值、房间、图与物体四类记忆，并交由统一策略用于前沿排序和最终目标接近。<br>
◆ 在VL-LN IIGN基准上，SAIN将成功率SR从20.2提升至25.4，SPL从13.07提升至14.17，超过最强已报道的对话基线。<br>
◆ 整个方法无需任务特定策略训练，证明了对话到状态转换是一种有效的零样本长时程交互导航机制。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08941">SPW-Nav: A Streaming Panoramic World Model for Language-Guided Navigation</a><p>本文针对现有全景生成器只能沿预设轨迹生成、交互式世界模型仅能在透视视角下执行低级动作的问题，提出流式全景世界模型SPW-Nav，可根据语言指令实时从单张全景图生成一分钟2K 360度视频。<br>
◆ 将前序生成全景图中的每条指令解读为相机运动，实现语言驱动的全景视频流式生成。<br>
◆ 提出球面旋转解耦，在球面上精确施加旋转；配合位姿对齐条件，使长序列中平移输入保持有界。<br>
◆ 设计多项记忆机制与少步生成器，可在指令变化时持续延续场景。<br>
◆ 构建SPW-NavSet数据集，包含带相机轨迹和经核验指令的全景视频。<br>
◆ 实验表明其在相机跟随准确性和视频质量上优于先前全景生成器，并支持实时指令切换。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07558">Seeing the Invisible: Physics-Guided Visual Prompting for Temperature- and Radiation-Aware VLA Navigation</a><p>论文针对安全关键场景中RGB相机无法感知辐射与温度等不可见风险、且传统方案需为每类风险重新训练模型的问题，提出物理引导视觉提示（PG-VP）这一即插即用多模态感知模块，复用冻结VLA模型已有的避障能力来规避不可见危害。<br>
◆ 方法核心是物理引导风险评估：检测到近端辐射或热源后，判定规避方向并在连续帧上叠加移动的虚拟障碍物（动态视觉提示），使导航策略自然绕行。<br>
◆ 不同危害类型共用同一虚拟障碍物，提示模式固定，新增传感器无需改动模型；无危害时不渲染任何内容，策略行为与原始模型完全一致。<br>
◆ 在OmniNav的R2R-CE与RxR-CE val-unseen划分上，分别以84.9%和83.2%的比例引导策略采取预期低风险动作，导航成功率仅下降6.8和7.9个百分点。<br>
◆ 在真实机器人上针对实际热源与辐射源测试，全程无需再训练，最差10%平均轨迹安全性分别提升63.45%和32.59%。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07192">Sim-to-Real Transfer of Vision-Language Navigation in Continuous Environments Using an Ackermann-Steered Mobile Robot</a><p>本文提出一种面向连续环境的视觉语言导航系统，并在自建阿克曼转向移动机器人上实现仿真到现实的迁移，摆脱传统方法对导航图、360度视图和完美定位的依赖。系统将视觉输入与自然语言指令映射到共享嵌入空间，采用跨模态注意力架构在仿真数据上训练，再用真实机器人采集的相机与LiDAR数据轻量微调，结合线性光度调整和少量回合完成域适应。<br>
◆ 在连续环境中不依赖导航图、360度视图和完美定位，完成视觉语言导航的仿真到现实迁移。<br>
◆ 提出基于跨模态注意力的视觉语言对齐架构，并用自建阿克曼转向机器人采集真实数据微调，结合线性光度调整与少量回合适应。<br>
◆ 实现离线专用硬件部署，并通过SPL和nDTW验证真实环境导航的鲁棒性与适应性。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05024">LightVLN: Efficient Aerial Vision-and-Language Navigation with Compact Memory and History-Guided Local Aggregation</a><p>针对空中视觉语言导航模型依赖大模型和密集视觉历史导致计算内存开销高、难以机载部署的问题，论文提出轻量级历史感知导航框架LightVLN，结合0.5B紧凑语言骨干与历史及当前观测的紧凑表示实现高效导航。<br>
◆ 利用策略已计算的视觉特征将每帧历史压缩为单个token，最多16帧历史仅占16个token，显著降低历史存储开销。<br>
◆ 提出历史与指令条件化的局部聚合机制，将当前观测从256个视觉token压缩至32个，同时保留导航相关空间信息，使观测派生token总数不超过48个。<br>
◆ 在OpenFly数据集上取得50.93% Test-Seen和36.14% Test-Unseen成功率，多数指标超越所评估的7B语言骨干基线，并在AerialVLN-S Val-Seen上达到25.83%成功率。<br>
◆ 在重建的未见校园环境中部署于DJI M350 RTK与Jetson Orin NX 16GB，完成闭环机载计算硬件在环评估，实现14.61 Hz模型推理和11.13 Hz端到端决策更新，验证了该方法的高效性与实用性。</p></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2609.18581">GroundingVLN: Reasoning and Acting with Grounding for Vision-Language Navigation</a> · <a href="https://github.com/Teacher-Tom/GroundingVLN">代码</a><p>针对现有VLN中语义推理与空间执行脱节、推理未锚定视觉证据且高层决策缺精确空间目标的难题，论文提出GroundingVLN，以视觉 grounding 作为推理与行动的共享接口。<br>
◆ 推理时锚定：在结构化推理中将任务相关视觉证据绑定到精确图像位置，实现 grounding reasoning。<br>
◆ 行动时锚定：预测与进度对齐的像素目标，并由几何规划器转化为底层动作，实现 acting through grounding。<br>
◆ 数据与训练：构建时序对齐的 GroundingCOTVLN-188K，并提出 GEAR 强化学习对齐 grounded reasoning、空间决策与下游执行。<br>
实验表明其在 R2R-CE 和 RxR-CE 达 69.9% 与 75.1% SR，仅用最强基线 0.9% 训练数据，且仅用 R2R 训练即可在 RxR-CE 获 59.9% SR，超出最强基线 20.1%。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2606.10577">AgenticNav: Zero-Shot Vision-and-Language Navigation as a Tool-Calling Harness</a><p>论文针对零样本连续环境视觉语言导航中依赖路径点预测器限制动作空间、深度利用不足及长历史文本淹没上下文的问题，提出AgenticNav，将导航建模为视觉语言模型与环境之间的工具调用接口。<br>
◆ 核心创新是把动作、深度和记忆封装为可调用工具，模型不再从预测路径点中选择，而是直接在RGB观测中选取目标像素并转换为可执行动作。<br>
◆ 深度以按需调用的像素深度工具暴露，模型仅在关键位置请求精确度量距离。<br>
◆ 记忆采用推理文本历史加紧凑地图图像的智能体记忆架构，并配以回忆工具，使模型能选择性重访过去视觉观测。<br>
◆ 在R2R-CE上取得同VLM对比下的零样本SOTA，成功率76%、SPL 66.50%。<br>
◆ 消融实验验证了工具与记忆设计的有效性，骨干评估显示随VLM能力提升导航增益更一致，两个真实机器人平台的实验进一步证明其零样本泛化与适应性。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.00878">UniTrackPLA: Unified Panorama-Language-Action Model for Instruction-Guided Navigation and Dynamic Person Tracking</a> · <a href="https://tw5775.github.io/UniTrackPLA">代码</a><p>论文针对现有具身机器人难以在任意初始目标方位下统一完成语言导航与动态人物跟踪的问题，提出全景-语言-动作统一模型UniTrackPLA，通过全景感知编码与共享视觉语言骨干实现全向闭环控制。<br>
◆ 提出全景感知编码PAE，保留全景透视视图的时序与方位结构，使透视预训练视觉编码器能处理全向观测。<br>
◆ 共享视觉语言骨干将指令锚定于全景上下文，并同时为导航与跟踪任务预测连续的机器人中心路点块。<br>
◆ 提出世界-动作一致性WAC，预测动作条件下的未来视觉状态并在线校验路点前缀，一致时复用可靠动作，不一致时触发重规划。<br>
◆ 构建OmniTrackNav-Bench基准，含5000条仿真跟踪轨迹、10000条仿真VLN路线和96条真实路线，提供919978个路点监督实例。<br>
◆ 实验显示跟踪SR从23.50%提升至35.00%，Omni-VLN的SR/SPL从13.00%/12.77%提升至19.75%/19.29%，加入76条真实路线后留出EP@0.2m从42.92%升至92.08%，并在Go2-W机器人上验证了室内外统一全景跟踪与导航。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2609.09158">TANGO: Humanoid Navigation in Cluttered Environments with a Whole-Body Vision-Language-Action Model</a><p>本文研究杂乱室内环境中的类人机器人语言条件导航问题，提出首个全身视觉-语言-动作导航框架TANGO，直接由语言指令和第一视角RGB观测预测29自由度关节空间动作。<br>
◆ 方法上突破传统2D路径规划范式，强调连续几何感知的全身协调适应，包括手臂摆放、躯干调整与步态调制。<br>
◆ 训练完全在仿真中完成，通过全局路径规划、运动学全身动作生成、障碍感知动作编辑和强化学习跟踪合成多样无碰撞通行行为。<br>
◆ 该流程为学习语言条件全身策略提供动态可行的动作监督信号。<br>
◆ 仿真实验显示其在视觉-语言导航上达到最先进性能，并在需障碍协商的困难场景中优于强模块化基线。<br>
◆ 在Unitree G1机器人上零样本部署，未经任何真实导航数据训练即实现稳健的语言引导杂乱场景通行。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39915">NavHarness: Adaptive Goals for Agentic Vision-Language Navigation</a><p>针对通用多模态智能体在视觉语言导航中局部动作选择与长程路线不一致且交互历史累积导致推理开销大的问题，论文提出NavHarness智能体导航框架，通过自适应目标设定与动态验证实现路线一致性并压缩上下文。<br>
◆ 框架包含目标智能体、验证智能体、记忆智能体和视觉运动智能体四个组件，目标智能体依据指令、当前观测与执行历史生成自适应目标。<br>
◆ 视觉运动智能体执行导航动作以达成各目标，验证智能体使用针对具体目标的验证问题动态判断观测结果是否满足完成条件。<br>
◆ 经核验的目标完成标记作为边界，记忆智能体据此压缩对应多模态交互历史，同时保留后续导航所需信息以降低推理开销。<br>
◆ 在R2R-CE和RxR-CE基准上评估导航性能，并在三种模型骨干上检验框架变体，同时分析执行过程中的上下文演化。<br>
◆ 真实世界评估中在八条挑战性路线上各测试三次，取得83.3%成功率和1.51米导航误差。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39579">AVERT-VLN: Abstention-aware Visual Error Recovery and Training for Vision-and-Language Navigation</a><p>本文针对未知环境中视觉语言导航智能体易偏离指令执行的问题，提出AVERT-VLN闭环框架，通过插件式视觉语言Monitor实现在线人工辅助恢复与离线偏好学习。<br>
◆ 构建LOSTNAV DATASET，含2万条反事实风险轨迹和基于规则的偏差标签，用于训练Monitor识别执行偏差。<br>
◆ Monitor与导航决策生成分离，先在大规模正常轨迹上微调评估指令进度，再联合正常与风险轨迹微调以识别语义偏差。<br>
◆ 运行时采用异步边车监控评估执行状态，当控制器接受LOST判定时暂停自主执行并请求人工指导恢复。<br>
◆ 提出轨迹锚定偏好学习，将偏差相关失败转化为共享决策上下文下的决策级偏好对，仅对需纠正的决策施加监督。<br>
◆ 在R2R-CE和RxR-CE的val-unseen划分上分别达到76.2%和66.3%的成功率，且该监控与恢复接口在三种导航架构上均提升成功率。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37591">Credit-Guided Policy Improvement for Test-time Adaptive Vision-Language Navigation</a><p>针对测试时自适应视觉语言导航中分布偏移导致动作偏好失真、更新可靠性难以保证的问题，论文提出信用引导策略改进方法CGPI，从动作引发的观测转移中恢复相对参考的有符号决策信用。<br>
◆ 无需外部结果反馈，利用执行动作产生的即时观测转移作为局部后果证据，提取有符号、参考相对的决策信用，直接判断动作是否支持指令引导的目标进展。<br>
◆ 保持预训练导航策略冻结，仅用该信用提出轻量级自适应更新，避免破坏原有策略能力。<br>
◆ 通过历史信用支持的交互对候选更新进行验证，仅在获得支持时保留更新，否则回滚，解决纠正信号不等于可靠更新的难题。<br>
◆ 在多个评估的VLN基准和导航骨干网络上取得一致增益，验证方法跨模型与跨基准的有效性。<br>
◆ 定性机器人试验进一步展示零样本仿真到真实迁移的可行性。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37353">Seek Before You Move: Evidence Seeking for Progress Grounding in Vision-Language Navigation</a><p>论文针对视觉语言导航中智能体在证据不足时仍自信前进的“进度近视”问题，提出SeekVLN证据寻求框架，将语义进度推理与主动获取任务相关观测相结合。<br>
◆ 方法采用两阶段训练：第一阶段通过未来引导反向生成（FRG）利用未来专家动作扩充离线轨迹，加入补充视角和证据标注，经监督微调建立证据寻求与进度推理的先验，无需额外专家交互。<br>
◆ 第二阶段引入反事实对比策略优化（C2PO）进行强化微调，通过将各证据寻求分支与同一状态下的反事实直接导航分支对比，用对比奖励依据后续导航收益为寻求决策分配信用。<br>
◆ 实验在模拟基准上达到最先进性能，在R2R-CE和RxR-CE上成功率分别比基座模型提升12.7%和7.5%。<br>
◆ 模拟与真实世界评估均展现出类人的证据寻求行为，实现更可靠的进度 grounding。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37187">InsightMap: Structured Spatial Modeling for Embodied Multimodal Reasoning</a><p>InsightMap针对语言引导导航中部分观测与持久空间表征难以关联、动作对表征影响难以学习的问题，提出以俯视地图作为显式空间记忆和动作条件预测目标的统一框架。<br>
◆ 方法核心是将历史视图与带标注的地图位置关联，并通过共享多模态骨干网络联合学习导航动作预测和动作后地图生成。<br>
◆ 地图预测作为辅助训练监督，导航推理则从观测到的空间上下文解码动作，形成表示与决策的相互增强。<br>
◆ 构建对齐的RGB-D数据管线，以统一接口支持导航、视觉问答、情境推理和3D定位等多类任务。<br>
◆ 在R2R-CE和RxR-CE未见验证集上分别达到56.9%和54.9%的成功率，加入地图预测监督使R2R-CE成功率提升4.3个百分点、SPL提升3.2个百分点。<br>
◆ 静态空间任务上ScanQA达103.7 CIDEr、SQA3D精确匹配60.1%、ScanRefer在0.5 IoU下定位准确率53.1%，并在Unitree Go2的走廊、实验室和办公室环境中优于NaVid和NaVILA。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35570">EdgeVLN: Runtime-Aware Deployment Ready Quantized Vision Language Navigation Model</a><p>论文针对VLN模型在内存和功耗受限机器人边缘设备上难以部署的问题，提出运行时感知、可部署的量化VLN模型EdgeVLN，将量化StreamVLN与轻量因果Transformer停止模块LATTE结合，并通过自研llama.cpp VLN驱动实现流式上下文重建与内存token剪枝。<br>
◆ 方法要点：系统刻画预训练StreamVLN在不同权重精度（8至2比特）与多种推理运行时下的表现，确定可行工作点，并利用量化释放的预算复用主干隐藏状态，LATTE无需第二视觉编码器或额外主干前向。<br>
◆ 实验在R2R VLN-CE val-unseen全部1839个回合上进行，评估六种主干精度与七种候选停止头，并在Jetson Orin NX 16GB上测量延迟、能耗与常驻内存。<br>
◆ LATTE在部署的4比特模型上取得最高成功率58.02%，超过BF16基线且每步仅增加0.013秒延迟。<br>
◆ 四种4比特格式成功率几乎相同，但单步能耗因执行路径相差36.8倍；仅IQ4 NL配合该驱动可装下板卡，常驻内存11.35GB，比流式存储BF16快20.8倍、省能13.3倍，INT2则性能崩溃。<br>
◆ 结论表明运行时选择、内存token剪枝与量化三者结合对高效边缘部署至关重要。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34969">NavJev: Efficient Vision-Language Navigation via Action-Centric Visual Compression and Discriminative Action-Semantic Memory</a> · <a href="https://kai-sheng-caesar.github.io/NavJev/">代码</a><p>本文针对零样本视觉语言导航中逐步调用多模态大模型导致推理延迟高的问题，提出NavJev框架，将在线导航从反复多模态生成重构为紧凑视觉压缩加轻量类型化动作选择。<br>
◆ 提出动作中心视觉压缩（ACVC），融合路点几何、BLIP描述和RAM语义标签，将候选动作表示为紧凑特征。<br>
◆ 提出判别式动作语义记忆（DASM），过滤共享语义并在导航步间保留判别性动作证据。<br>
◆ 基于上述表示，Jev直接对可用动作集执行结构化概率决策，避免每步自回归多模态推理。<br>
◆ 在R2R-CE上取得27.0%成功率和22.4% SPL，每步仅0.65秒，显著降低推理延迟与成本。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34759">PanoVLN: Towards Effective Panoramic Vision-and-Language Navigation</a><p>PanoVLN探索全景视觉语言导航，认为更完整的视觉上下文应带来更好决策，但简单将透视图像替换为全景增益有限。论文诊断出充分利用更广视野需同时改进动作预测、训练监督和视觉表示。<br>
◆ 提出置信度引导执行策略，动态决定单张全景预测的动作序列中执行多少步后再重规划，以支持更长时程规划和大转向。<br>
◆ 构建含频繁分支点和清晰指令的训练路线，为复杂路口选择提供针对性监督。<br>
◆ 融合RGB全景的语义与几何特征，在不增加视觉token的情况下建模跨视角空间关系。<br>
基于4B骨干和仅RGB输入，PanoVLN在R2R-CE和RxR-CE Val-Unseen成功率上分别超越此前SOTA 11.9%和8.7%，四足真实实验也显示导航更快且停顿更少。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34163">Reliability-Aware Sparse Route Memory for Round-Trip Vision-Language Navigation</a><p>论文针对往返式视觉语言导航中返程阶段的定向可观测性、偏差恢复和终止稳定性问题，提出一种可靠性感知的稀疏路径记忆方法。<br>
◆ 将已执行去程轨迹记录为有序几何锚点，并通过结构化提示、动作级仲裁和终端验证实现反向查询。<br>
◆ 在NaVILA与仿真Unitree Go2的50组反向配对回合中，仅靠语言的返程成功率为22.0%，在线系统达到55.1%。<br>
◆ 使用精确路径信息时同一接口可达86.0%，表明有效返程需同时具备准确信息与一致行动。<br>
◆ 剩余在线差距主要源于几何证据可靠性不足，无法授权干预。<br>
◆ 研究将信息质量、行为一致性与在线可靠性区分为长时程导航中的独立限制。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33581">ForeFly: A Dual-Horizon World Action Model for Aerial Vision-Language Navigation</a> · <a href="https://github.com/kunhuiW/ForeFly">代码</a><p>针对现有空中视觉语言导航方法多为反应式或仅限单时域预测、忽视不同时间尺度互补未来线索的问题，本文提出ForeFly双时域潜在世界动作模型，同时预测近端未来以保持局部连续性和自适应路线关键未来以提供长程引导。<br>
◆ 采用时域特定的前瞻查询，分别以近期视觉记忆和路线关键视觉记忆进行初始化，为未来预测提供历史感知上下文。<br>
◆ 提出前瞻引导动作细化模块FGAR，非对称地利用近端前瞻增强局部动作、利用路线关键前瞻进行特征级校正和路线级引导。<br>
◆ 在TravelUAV和UAV-ON两个基准上，ForeFly在已见和未见场景中均持续优于强基线，验证了双时域前瞻与FGAR学习的有效性。</p></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2609.32855">FINE: Future-Informed Navigation Encoding for Data-Efficient Vision-Language Navigation</a> · <a href="https://finevln.github.io/">代码</a><p>本文针对视觉语言导航策略在新环境中适配成本高、标准训练未充分利用轨迹中未来观测信息的问题，提出FINE框架，从已有示范中提取未来信息作为潜在监督。<br>
◆ 引入显式地标token，按指令指定的地标顺序训练其预测未来地标区域，同时覆盖语义2D图像块特征空间和视角相关的3D几何特征空间。<br>
◆ 引入隐式未来token，利用视频世界模型生成同场景的反事实未来，学习区分实际到达的地标状态与合理但未发生的未来。<br>
◆ 在R2R-CE和RxR-CE验证集未见环境上，全量数据下使InternVLA-N1成功率分别提升2.6和4.5个百分点。<br>
◆ 示范数据越少收益越显著：70%数据预算下成功率提升6.8个百分点，挽回约三分之一的性能损失，体现出良好的数据效率。</p></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2608.09467">RefineFly: Failure-Aware Post-Training for Aerial Vision-Language Navigation</a><p>本文针对无人机视觉语言导航中端到端策略因行为克隆监督不足而难以纠正闭环执行错误的问题，提出失败感知的强化学习后训练框架RefineFly。<br>
◆ 基于token级PPO，在双阶段场景课程中维护动态失败记忆，持续从尚未解决的任务中学习。<br>
◆ 通过阶段特定的参考正则化约束策略偏移，缓解训练过程中的策略漂移。<br>
◆ 在TravelUAV基准的三个划分上均优于所有对比方法，成功率较AerialVLA提升3.12至8.37个百分点。<br>
◆ 总rollout预算约为训练集规模的30%，显示出较高的采样效率。<br>
◆ 消融实验表明持续失败学习的收益因评估划分而异，而双阶段场景课程提升整体性能，凸显训练分布对从失败中学习的重要性。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31507">SatNav: A Scalable Benchmark for Long-Horizon UAV Vision-Language Navigation from Satellite Imagery</a> · <a href="https://eku127.github.io/SatNav/">代码</a><p>论文提出 SatNav，一个基于高分辨率卫星影像构建的可扩展城市级无人机视觉语言导航长时程基准。<br>
◆ 利用卫星裁剪近似无人机下视观测，并通过自动化线索到回合流水线生成 118K 回合、59 场景、18 城市、平均轨迹 379 米的数据。<br>
◆ 设计 Boundary、Landmark、Route 三类任务，分别考察循环进度跟踪、地标空间定位与带计数线索的路线跟随，压力测试长时记忆与地理空间推理。<br>
◆ 提出模块化框架 SwiftVLN，支持可切换记忆组件，并系统开展记忆设计消融。<br>
◆ 通过卫星到无人机迁移实验，证明卫星训练模型可运行于真实飞行无人机观测，展示实用相关性。<br>
对经典 VLN 智能体和基于 LVLM 的最新智能体的评测表明，城市尺度导航仍具挑战，而 SatNav 为可扩展长时程 UAV VLN 研究提供了新平台。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30770">NavGen: Visual Generative Models as a Scalable Data Engine for Embodied 3D Navigation</a><p>针对具身3D导航中模拟数据存在视觉sim-to-real gap、真实飞行数据采集成本高的问题，本文提出用高保真视觉生成模型作为可扩展数据引擎，并构建了文本到视频的数据生成管线NavGen。<br>
◆ 提出NavGen管线，可生成覆盖室内外场景的多样化视觉语言导航（VLN）片段，并设计风格多样化方法以扩展难以采集的长尾数据，最终数据集规模约40万条导航片段。<br>
◆ 在多项指标上与现有无人机导航数据集对比，基于该数据训练的模型随数据规模扩大而持续提升，整体优于现有数据集训练的模型。<br>
◆ 将训练模型以世界-动作模型范式部署到真实飞行实验，在多种导航任务与环境中取得75%的成功率，验证了真实世界迁移能力。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30735">Praxis: Distilling Physical Interaction Priors from Egocentric Videos for Generalizable Whole-Body Manipulation</a><p>论文针对移动人形机器人在对象位姿与接触条件变化下难以兼顾可达工作空间与精细手物交互的问题，提出Praxis框架，将单段第一人称视频演示中的物理交互先验与闭环姿态校准及在线感知相结合。<br>
◆ 方法上协调导航、姿态校准与灵巧操作三阶段：视觉语言引导导航至目标、闭环姿态校准对齐手臂-手部工作空间、上下身同步的灵巧操作。<br>
◆ 在线视觉反馈在新位姿与场景下重新定位演示的交互几何，触觉反馈则根据实际接触条件自适应调整手部动作。<br>
◆ 每项操作技能仅需一段人类演示即可指定，无需针对任务重新训练操作策略。<br>
◆ 在五个长时程操作任务上验证了空间、视觉与跨对象泛化能力，并能在三个阶段均从外部物理扰动中恢复。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.29861">GPT-6-Astra Lights Up Embodied Navigation: Evaluation in Zero-Shot Vision-and-Language Navigation in Continuous Environments</a><p>本文研究通用基础模型GPT-6-Astra能否仅凭自身感知、推理与决策能力在未知环境中完成导航，采用极简接口在连续环境零样本视觉语言导航（VLN-CE）任务中进行评估。<br>
◆ 方法上仅使用单目RGB观测，由模型自主决定何时观察、如何移动、何时停止，无需导航专用微调、航点预测器或预建场景地图。<br>
◆ 实验显示在R2R-CE-100上GPT-6-Astra（超强推理）成功率达81.3%，分别超过最强已报道零样本和基于训练方法15.3和9.2个百分点。<br>
◆ 模型展现出多阶段指令理解、环境感知与路线调整方面的潜力。<br>
◆ 但即使超强推理仍存在执行失败与目标验证失败的问题。<br>
◆ 结果提示应将通用模型能力与导航专用专业知识相结合，未来需探究通用模型可直接承担的指令解析、空间理解与决策环节及专用学习可扩展的能力边界。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2607.02222">CoFL-S: Spatially Queryable Sector Flow Fields for Local Language-Conditioned Navigation</a> · <a href="https://github.com/ut-dragon-lab/CoFL">代码</a><p>针对视觉语言导航中底层动作表征研究不足的问题，论文提出CoFL-S框架，通过在机器人局部可见扇区上预测语言条件流场并滚动展开生成连续轨迹。<br>
◆ 将原本整段指令配动作序列的VLN-CE数据转化为帧级局部监督，对齐子指令与匹配的动作、轨迹及稠密流场目标。<br>
◆ 提出连续时间Habitat基准，通过共享速度指令控制器执行所有方法，实现与指令分解无关的闭环比较，并支持不同规划频率评估。<br>
◆ 在匹配编码器和训练设置下，CoFL-S在各规划频率上持续优于基线方法。<br>
◆ 零样本真实世界闭环部署进一步验证了其相对基线的优势，超越仿真环境。<br>
◆ 论文公开了项目网站与代码资源，便于复现与后续研究。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2603.06480">History-Conditioned Spatio-Temporal Visual Token Pruning for Efficient Vision-Language Navigation</a> · <a href="https://wqtwjt1996.github.io/publications/2026-vln.html">代码</a><p>针对VLA导航模型计算开销大、延迟高的问题，本文提出一种免训练的历史条件化时空视觉token剪枝框架，通过注意力重要性筛选与查询引导的时空过滤实现即插即用的高效推理。<br>
◆ 对当前视图执行空间token选择，同时对历史记忆进行时空压缩，从而支持长horizon导航并减少冗余计算。<br>
◆ 方法完全免训练、不修改预训练模型，可即插即用地集成到现有VLA系统中。<br>
◆ 在标准VLN基准上显著优于现有剪枝策略，即使在极端剪枝条件下仍能保持优越的导航准确率，同时维持极具竞争力的推理效率。<br>
◆ 在Unitree Go2四足机器人上的真实部署验证了该方法在实际机器人约束下可实现可靠、低延迟的指令跟随导航。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28296">Talk2Escape: Conversational Grounding for Vision-and-Language Navigation</a><p>论文针对视觉语言导航中单轮开环范式易因感知混叠、传感器噪声和里程计漂移导致任务失败的问题，提出Talk2Escape——一种主动式、模型无关的对话干预框架，将导航重构为闭环交互过程。<br>
◆ 核心方法是通过轻量级视觉语言模块持续监测智能体的运动学状态，在检测到局部绕圈或轨迹严重偏离时触发对话干预。<br>
◆ 该模块将原始自我中心观测转化为简洁、有依据的查询，向算法预言机或人类在环请求针对性纠正反馈，实现错误恢复。<br>
◆ 框架模型无关，可即插即用地增强多种基础导航智能体，无需重新训练底层策略。<br>
◆ 在R2R-CE、RxR-CE和VLNVerse等高保真模拟器中均取得一致提升，R2R-CE成功率达66.0%，超越当前监督与零样本SOTA方法。<br>
◆ 在Unitree Go2四足机器人上验证了仿真到真实的迁移，证明主动对话能显著提升物理环境中的导航鲁棒性。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.23407">OmniEcho: Audio-Visual Spatial Understanding for Omni-Modal Embodied Agents</a> · <a href="https://github.com/PKU-VaLuE-Lab/OmniEcho/tree/main">代码</a><p>本文针对具身智能体难以理解和利用空间音频的问题，提出统一基准OmniEchoBench与空间感知全模态模型OmniEcho，以评估并建模具身场景下的空间音频理解能力。<br>
◆ 构建OmniEchoBench基准，涵盖6项任务、197个真实空间音视频场景、2972个问答对和900个导航样本，采集自30个真实环境的一阶Ambisonics音频。<br>
◆ 设计可控空间音频渲染流水线，保持声源、视觉观测与智能体轨迹之间的几何一致性，实现可扩展的训练监督。<br>
◆ 提出OmniEcho模型，引入FOA空间编码器与预训练语义音频通路，实现空间感知的全模态融合。<br>
◆ 实验表明OmniEcho在空间音视频感知任务上达到最先进性能，声音引导导航性能接近传统视觉语言导航水平。<br>
◆ 结果证明空间音频可作为具身场景推理与导航的有效信号，同时指出细粒度空间定位与距离估计是重要开放挑战。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26408">SparseNav: Instruction-conditioned Sparse Semantic Perception for Training-Free Vision-Language Navigation</a><p>SparseNav提出一种无需训练、指令条件化的稀疏语义感知框架，用于基于地图的视觉语言导航。它遵循“少即是多”原则，仅维护轻量几何BEV地图和稀疏地标记忆，按当前活跃子指令按需获取语义，避免无关物体带来的感知成本与表示杂乱。<br>
◆ 提出指令条件化按需感知：仅当查询地标可见且其度量位置能辅助下一步决策时，才调用开放词汇分割。<br>
◆ 设计指令管理器，持续跟踪导航进度并识别活跃地标查询，使感知与语言指令动态对齐。<br>
◆ 构建稀疏地标记忆，支持VLM在混合前沿与局部方向航点候选中选择，实现无训练规划与语义grounding结合。<br>
◆ 无需额外训练即在R2R-CE和RxR-CE Val-Unseen达42.8%和40.7%，消融验证各组件，并完成Unitree Go2四足机器人无预建地图室内部署验证。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24576">What do VLM-Based Vision-Language Navigation Models Rely on: Interpreting and Steering Policy Behavior</a><p>本文研究基于VLM的视觉语言导航模型的可解释性与可操控性，关注其决策依赖哪些模态及内部机制。<br>
作者使用干预式指标，因果度量视觉观测、指令和视觉记忆对导航决策的影响，发现策略对所有输入模态均敏感而非依赖单一模态。<br>
结果还表明，智能体编码导航进度并保留VLM骨干的语义结构，可通过内部激活进行概念级操控。<br>
◆ 提出干预式因果度量，量化视觉、指令与视觉记忆对VLM-VLN导航决策的影响。<br>
◆ 揭示VLN策略编码导航进度和语义结构，并支持通过内部激活实现概念级行为操控。<br>
◆ 提取抽象行为的激活向量，可零样本迁移到分布外真实场景，无需微调即提升性能。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24189">A Topological Representation with Object-Path Graphs for Open-Vocabulary Instance Navigation</a><p>针对现有视觉语言导航中语义记忆与下游导航脱节、仍依赖稠密度量地图的问题，本文提出一种物体—路径图拓扑表示，将开放词汇语义推理与拓扑导航统一到单一轻量框架中。<br>
◆ 该物体—路径图在单一拓扑结构内联合支持语义定位、基于图的定位与导航，无需分离的语义模块与度量地图。<br>
◆ 提出结合全局路径规划与局部节点间执行的导航策略，通过轻量节点定位和语义视觉伺服直接在图上完成导航，无需稠密度量重建。<br>
◆ 利用层次化图结构实现开放词汇物体定位，在HM3D和Replica数据集上取得有竞争力的定位与导航性能。<br>
◆ 真实机器人实验进一步验证了该框架的实用性与可行性。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23423">RiverVLN: Phase-Grounded Temporal Vision--Language Navigation for Unmanned Surface Vehicles</a><p>论文针对内河无人艇长时程视觉语言导航中连续运动、惯性大、地标稀疏模糊等难题，提出首个面向连续内河运动的USV VLN基准RiverVLN及相位锚定时间导航框架PGT-NAV。<br>
◆ 将整条长指令转化为有序、可视觉验证的语义相位序列，而非直接映射指令到运动。<br>
◆ 通过视觉与运动证据在线维护当前激活相位，形成显式语义进度状态。<br>
◆ 将该进度状态与视觉-运动历史及相位特定锚定融合，预测六个局部SE(2)位姿增量。<br>
◆ 采用预测-执行-再观察闭环，结合地图安全层重规划，实现持续导航。<br>
◆ 实验表明其显著降低位置与航向递归漂移，Unity-ROS闭环平均成功率达0.79。<br>
◆ 未见过的桥洞穿越试验与真实USV实验验证了相位锚定表示可迁移至实艇部署。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21504">DPed-VLN: A Benchmark for Socially Compliant Vision-and-Language Navigation in Dynamic Pedestrian Environments</a><p>本文提出DPed-VLN，一个基于Habitat 3.0的动态行人视觉语言导航基准，包含33,093个导航回合、全局与先验增强配对指令、ORCA控制人形行人、社会约束专家路径，以及联合评估导航效率与社交安全的指标。<br>
◆ 将动态行人线索通过先验增强指令与普通目标导向路线引导分离，支持受控分析。<br>
◆ 采用ORCA控制人形行人与社会约束专家路径，并设计兼顾效率与安全的评价体系。<br>
◆ 提出DPet动态行人感知策略网络，以强化学习和模仿学习训练。<br>
◆ 将NaVILA、StreamVLN等VLM导航模型经LoRA适配到该基准，实验显示适配可提升成功与安全指标，尤其降低StreamVLN碰撞率。<br>
实验表明，DPet-RL在SR、SPL和STL上取得最高结果，验证该基准对社会合规动态行人VLN研究的价值。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21316">NaViRrator: Robot Navigation from Human-Readable Maps through a Learned Visual Route</a><p>本文提出NaViRrator，将人类可读地图上用户指定的起点和终点转化为预训练VLN策略可用的导航指令。<br>
◆ RouteScribe分离路线推断与语言描述，先在地图图像坐标中生成显式路线脚手架，再由预训练VLM转换为导航指令。<br>
◆ 提出起终点连线条件流匹配SGL-CFM，将直线起终点航点序列变形为地图条件路线。<br>
◆ 执行时VLN策略仅接收指令和第一视角观测，地图与脚手架留在上游，支持替换执行器而无需重训地图到语言模块。<br>
真实实验表明其成功率和SPL优于直接地图生成指令、A*脚手架及Gaussian-source CFM。<br>
定性结果显示它能呈现更清晰显著转弯并更好保持预期动作序列，验证路线锚定语言是连接人类可读地图与预训练导航策略的模块化接口。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.20116">How Far Can GPT-6-Astra Go? Evaluating Capabilities in Zero-Shot Vision-and-Language Navigation</a><p>本文研究GPT-6-Astra在零样本连续环境视觉语言导航中的能力边界，采用观察—决策—执行的通用工作流并通过直接API调用完成导航，不依赖专用智能体框架或导航微调。<br>
◆ 方法上每个请求接收筛选后的观测、执行反馈和保留的进度记录，评估覆盖包含上下文管理与动作控制的完整系统。<br>
◆ 在R2R-CE val-unseen的50个回合上取得52.0%成功率、48.9% SPL和70.8% nDTW。<br>
◆ 分析发现模型能借助观测与历史将地标和先前动作关联到指令，并会请求额外视角、修正不确定判断。<br>
◆ 结果显示任务理解与自主完成之间存在差距，例如能识别未完成的穿越却持续旋转。<br>
◆ 终止时36.0%回合以工作流接受的STOP成功，另有16.0%在步数上限时满足距离标准，核心挑战在于将正确的局部判断转化为持续进展和恰当停止。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19824">TADreamer: Zero-Shot Language-Guided 3D Navigation for Terrestrial-Aerial Bimodal Robots via Video Imagination</a><p>TADreamer提出一种面向陆空双模态机器人的零样本语言引导3D导航框架，无需任务特定训练或微调，即可把视频想象转化为可执行导航参考。<br>
◆ 利用视觉语言模型将机载观测与指令转为导航提示，筛选有效生成视频，并在需要时提供纠正反馈以触发重生成。<br>
◆ 将所选视频重建为带地面或空中模式标签的3D航点，使视频想象具备可规划的运动语义。<br>
◆ 设计两阶段校准，先用视场约束初始化尺度，再通过点云配准到实测几何，细化轴相关尺度、旋转和平移，缓解尺度模糊与几何畸变。<br>
◆ 将校准航点和模式标签接入结合实测几何的规划器，实现陆空双模态机器人在真实场景中的导航执行。<br>
真实实验中，七类室内外场景均可在两轮内获得可用视频；相比NavDreamer，平均绝对深度误差降低87.7%，平均绝对相对深度误差降低86.3%。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18789">AdaGeoVLN: Selective Geometry Across Representation Depth and Navigation Time for Vision-Language Navigation</a> · <a href="https://humanoid-research.github.io/adageovln/">代码</a><p>AdaGeoVLN提出一种流式视觉语言导航框架，核心是联合利用表示深度与导航时间上的几何信息。<br>
◆ 提出分层GFM-VLM融合，将GFM早期、中期、后期表示耦合到连续策略阶段，而非反复注入终端特征。<br>
◆ 设计导航感知GFM记忆，按指令相关性、几何置信度和转移新颖性保留历史VGGT全局注意力KV状态，并设置每层有界预算。<br>
◆ 保留状态在融合前为后续观测提供几何上下文，且仅用单RGB流、无需额外导航专用外部数据。<br>
在R2R-CE和RxR-CE上取得强性能。消融表明，多深度耦合明显优于匹配位置的终端特征重复注入，有界保留在保持性能的同时大幅减少GFM-KV内存。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18326">UAVs Meet Embodied Intelligence: Bridging Human Intents and Flying Dynamics Via Harnessing Physical-Digital AI Agents</a><p>本文针对无人机自主性从任务专用感知控制向理解人类意图、开放环境推理与飞行动力学约束下行为组织的转变，提出UAV具身智能（UAV EI）概念并区分其系统实现EI UAV，核心方法是构建5+5框架统一描述该领域。<br>
◆ 提出5+5框架：以五个能力维度刻画UAV EI，以五个架构层（物理具身、通用认知、具身技能、外部交互、系统驾驭）刻画EI UAV系统实现。<br>
◆ 基于该框架系统综述具身形态、具身感知、世界模型、具身规划、视觉语言导航、具身操作与具身协作等方向的最新进展。<br>
◆ 识别长时程自主、预测性物理推理、测试时技能获取与自主能力演化四项关键挑战。<br>
◆ 论证通过物理-数字AI智能体的持续耦合（数字智能与物理感知、动力学、行动和反馈闭环）是实现自适应且持续演化无人机自主性的系统级路径。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17499">ENCP: Episode-Normalized Conformal Prediction for Vision-and-Language Navigation</a><p>论文针对视觉语言导航中标准保形预测因序列依赖和变长回合而无法兑现覆盖保证的问题，提出回合归一化保形预测（ENCP）方法。<br>
◆ 方法核心是用策略的残差置信度对非一致性分数进行重新缩放，并在每个回合只校准一个最大分数。<br>
◆ 在可交换的校准回合与测试回合假设下，该构造保证回合内每一步的覆盖概率至少为1-α，同时允许回合内各步之间存在依赖关系。<br>
◆ 在R2R和REVERIE数据集上，跨四种VLN策略和三种非一致性分数进行评估，ENCP在已见到未见场景的泛化评测中均达到全部报告的逐步覆盖目标。<br>
◆ 结果表明ENCP能提供与模型无关的不确定性估计，有助于判断VLN智能体何时应转交更强的预测器，包括寻求人类协助。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15142">C$^2$Nav: Compare Before You Commit for Zero-Shot Vision-and-Language Navigation</a><p>C2Nav提出一种让VLM只比较控制器构造备选、而把几何量、阈值、动作幅度与执行留给物理侧的互补型模型-机器人接口，并实现为免训练框架。<br>
◆ 看：对经过物理校验的候选视角做序数Gaze Election，把选择转化为相对比较而非直接输出路点或朝向。<br>
◆ 记：维护紧凑路线草图，并比较相邻指令段假设，以支持长程导航中的指令分解与状态追踪。<br>
◆ 到：结合犹豫阶梯、回看比较和可撤销回退，将停止判断变为可复核、可撤回的决策。<br>
在OpenNav R2R-CE 100上，C2Nav搭配Qwen3-VL-8B-Instruct达到41.0% OSR、31.0% SR、16.7% SPL，搭配GPT-5.5达到54.0% OSR、44.0% SR、29.0% SPL。<br>
消融和角色反转显示，去掉三大模块或把比较式回答换成基数/绝对式回答都会显著降低SR，说明受约束决策接口与更强VLM推理互补而非可互换。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15098">LG-VLN: A Zero-Shot Vision-and-Language Navigation Framework with LangGraph State Orchestration</a><p>本文针对连续环境视觉语言导航中依赖LiDAR或全景相机、几何与语义表征分离导致长轨迹空间语义不一致的问题，提出仅用单目RGB的零样本框架LG-VLN，以共享视觉特征和LangGraph状态编排实现导航。<br>
◆ 方法上，用在线前馈三维重建网络预测深度、相机位姿和稠密点云，支持智能体位姿估计与全局地图融合。<br>
◆ 几何与导航共享稠密CleanDIFT特征，通过语义一致性拒绝错误帧间对应，并以目标实例约束定义视觉参考。<br>
◆ 将视觉相似度与局部BLIP-2图文相关性结合构建语义价值图，引导路径规划。<br>
◆ 用LangGraph将指令解析、几何感知、语义价值更新、路径规划、动作执行和失败恢复建模为带条件转移与持久状态的有向状态图，支持模块化恢复。<br>
◆ 在R2R-CE val-unseen固定550回合子集上取得21.3%成功率和12.1%SPL，消融表明共享语义特征有益，融合视觉相似度与图文相关性进一步提升。</p></td></tr>
<tr><td>2026.09.13</td><td><a href="https://arxiv.org/pdf/2607.01043">DART-VLN: Test-Time Memory Decay and Anti-Loop Regularization for Discrete Vision-Language Navigation</a><p>本文针对离散视觉语言导航中记忆读取的陈旧历史证据与动作选择时的低效局部回退两类推理期失败，提出无需训练的推理期框架DART-VLN，结合测试时记忆衰减与防循环正则化。<br>
◆ 测试时记忆衰减在不修改记忆槽存储内容的前提下，对陈旧和冗余记忆槽重新加权，以缓解记忆读取中的过期证据问题。<br>
◆ 防循环正则化是一种轻量的下一跳惩罚机制，用于抑制立即反向回退，减少局部来回折返。<br>
◆ 框架不引入任何可学习参数，也不改动导航骨干网络，属于纯推理期控制方法。<br>
◆ 在R2R和REVERIE上，记忆衰减在保持或提升任务性能的同时降低了运行时间。<br>
◆ 加入防循环正则化后轨迹进一步缩短、局部回退减少，在评估的GridMM变体中取得导航质量与效率的最佳整体平衡，表明轻量推理期控制无需重训练即可提升记忆型离散VLN的可靠性与效率。</p></td></tr>
<tr><td>2026.09.10</td><td><a href="https://arxiv.org/pdf/2609.12285">AnchorVLN: Geometry-Anchored Vision-Language Grounding Reasoning for Open-Vocabulary Navigation</a><p>AnchorVLN面向无地图、开放词汇的未见室内视觉语言导航，要求智能体遵循自然语言、定位物体并回答空间问题。现有多模态VLM虽具开放词汇接地与零样本推理，却难以直接从图像稳定输出距离、方位和比较关系等度量量。该工作提出AnchorVLN，核心规则是VLM提出语义、几何决定度量。<br>
◆ 以EMBODIED-NAV-MCP形式实现，作为由VLM智能体通过紧凑可调用工具驱动的MCP服务器。<br>
◆ 工具模式不接受米制距离或弧度方位，从而在不修改下游自主栈的前提下强制语义-几何边界。<br>
◆ 在CMU VLN Challenge 2026上验证：完整系统指令跟随达64.4%，缺控制器建模降13.3个百分点；物体指代中几何锚定使10/45题超过重叠阈值，直接坐标估计为0/45，中位中心误差从3.37米降至2.48米。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08442">AirAnchor: Bridging Local and Global Spatial Information for Zero-Shot Aerial Vision-and-Language Navigation</a><p>本文针对零样本空中视觉语言导航中现有方法仅依赖单一空间尺度（局部在线表示或全局离线记忆）的问题，提出AirAnchor新范式，通过空间锚点桥接局部与全局空间信息并整合到统一导航框架中。<br>
◆ 提出查询驱动的空间锚点定位模块，从视觉观测中识别决策相关锚点并组织为局部空间表示，支持即时动作接地。<br>
◆ 设计持久对象空间记忆模块，增量维护对象知识库作为全局空间记忆，并检索地标相关空间先验以支持长程路径规划。<br>
◆ 构建空间信息增强的导航智能体，将局部与全局空间信息显式融合进智能体框架进行决策，实现全面的空间接地。<br>
◆ 在AerialVLN基准上的大量实验表明，AirAnchor显著优于现有零样本基线，验证了该范式的有效性与效率。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.03483">Air-Ground Collaborative Vision-and-Language Navigation via Shared Bird&#x27;s-Eye Maps</a> · <a href="https://github.com/ZSN2024/AGC-VLN">代码</a><p>本文针对空地协同视觉语言导航(AGC-VLN)这一尚未充分探索的任务,提出了首个无需训练的基线方法AGC-VLN。研究观察到现有单智能体训练方法缺乏协作机制,而CARLA-Air评测显示五个先进VLA模型均未表现出稳定的协作行为,甚至朴素的语义通信或双向耦合反而会降低性能。其核心思路是:利用训练免费方法将导航分解为VLM语义推理与确定性几何执行,从而暴露出一个协作接口——由UAV在鸟瞰视角下渲染UGV位姿与目标位置,生成带有距离标注的CAR/GOAL标记共享鸟瞰图。<br>
◆ 首个空地协同VLN训练免费基线AGC-VLN,建立了统一的协作框架<br>
◆ 提出以共享鸟瞰图作为协作接口,通过CAR/GOAL标记与距离标签将UGV的位姿和VLM锚定目标可视化<br>
◆ 设计了3D-SPF算法,在UAV下视视角中对目标进行空间搜索与定位<br>
◆ 充分利用UAV全局视野与UGV道路跟随执行能力的互补性,实现闭环控制下的协同导航<br>
在CARLA-Air的Town10HD场景100个闭环回合中,AGC-VLN达到77.0%的联合成功率,较最弱单体(UAV)提升27.0%,并超越最强单智能体基线Travel UAV达24.0个百分点。</p></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06476">One MLLM, One Call: Efficient Zero-Shot Vision-and-Language Navigation via Spatial-Aware Waypoints</a> · <a href="https://github.com/kkpsq/O2C-Nav-Code">代码</a><p>针对零样本连续环境视觉语言导航中现有方法依赖预训练路径点预测器或每步多次查询大模型导致推理延迟和计算开销过高的问题，本文提出O2C-Nav框架，每步仅调用一次大模型即可完成导航决策。<br>
◆ 提出免训练的结构化路径点生成器，并设计一种抽象表示，将稀疏且具历史感知的候选路径点直接投影为RGB图像上的视觉标记。<br>
◆ 大模型每步只需选择一个路径点或生成后备目标边界框，再由底层快速 marching 方法（FMM）规划器将所选目标转化为可执行的避障路径。<br>
◆ 该范式为大模型提供具体的空间感知和显式记忆，同时显著降低视觉处理负载。<br>
◆ 在R2R-CE和RxR-CE基准上的大量实验表明，O2C-Nav优于当前最先进的零样本方法，展现了实时机器人部署的潜力。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.02350">LookStep: Efficient Vision-Language Navigation with Linguistic Foresight and Event Driven Memory</a> · <a href="https://github.com/kunyang-YU/LookStep">代码</a><p>针对现有视觉语言导航方法依赖下一步动作预测与认知地图导致数据和计算开销大的问题，论文提出LookStep端到端统一框架。<br>
◆ 创新性地结合语言中心的未来状态建模，利用语言标签为每个候选动作生成粗粒度导航进度与未来状态。<br>
◆ 提出事件驱动的滚动记忆机制，自主决定是否将观测写入有界记忆并赋予语义角色，避免累积历史帧和外部3D工具。<br>
◆ 在VLN-CE任务相同训练设置下优于现有方法，R2R-CE Val-Unseen成功率达49.7%。<br>
◆ 实现更高的内存效率和更少的数据使用，体现资源高效的导航能力。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03906">Revisiting Topological Graphs for Macro Action based Closed-loop Reinforcement Learning of Vision Language Navigation in Continuous Environment</a><p>论文针对连续环境中视觉语言导航闭环强化学习存在的模仿学习分布偏移与微动作空间样本效率低问题，提出将导航任务重构为分层马尔可夫决策过程并基于拓扑图宏动作进行闭环强化学习的方法。<br>
◆ 将VLN-CE显式解耦为高层规划与底层控制，通过抽象环境拓扑图使高层策略在前沿节点宏动作空间上决策，显著压缩决策视野。<br>
◆ 采用免训练底层控制器作为高层宏动作的状态转移，使闭环强化学习变得可行且高效。<br>
◆ 提出动作感知价值头，在动态前沿动作空间下有效评估状态价值，支撑基于图的PPO优化。<br>
◆ 大量实验验证了该架构的有效性，并在R2R-CE和RxR-CE基准上取得最先进性能。</p></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.00920">VerNav: Verifier-First Low-Latency Vision-and-Language Navigation</a><p>VerNav针对LLM-based视觉语言导航中每步自回归生成导致决策延迟累积的问题，提出一种验证器优先的低延迟框架。<br>
◆ 核心方法是用批量动作验证替代每步自回归生成，仅在验证器不确定时调用基于熵的自适应生成器产生紧凑状态证据，从而大幅降低决策阶段延迟。<br>
◆ 提出两阶段对齐方案：VPO在静态验证器训练中改进局部动作偏好对齐，步级强化微调在多步导航rollout中提供密集进度奖励。<br>
◆ 在R2R基准上，仅用验证器的决策路径在代表性LLM-based VLN智能体中取得有竞争力的导航性能。<br>
◆ 与自回归方法相比，每步平均决策阶段LLM延迟降低超过10倍。</p></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29114">CGFM-Nav: Cognitive Graph-Field Memory for Semantic-Guided Lifelong Multimodal Embodied Navigation</a><p>本文针对视觉-语言导航中环境表示难以同时支持显式语义记忆和连续探索引导的挑战,提出了认知图场记忆CGFM及其导航框架CGFM-Nav。CGFM将物体、空间关系和视觉观测组织为多模态场景图,实现目标检索和长时序推理;在无可靠目标匹配时,将图结构证据投影为目标条件语义前沿场,引导智能体向语义有前景的边界和区域探索。CGFM-Nav以基础模型Qwen3-VL-8B为骨干,融合任务相关子图选择、VLM推理与验证反馈形成闭环决策。在GOAT-Bench上的实验表明,总体成功率从53.2%提升至63.0%,SPL从30.0%提升至39.6%,验证了显式语义记忆与语义引导探索结合的有效性。<br>
◆ 提出认知图场记忆CGFM,将显式关系记忆与连续空间直觉耦合,统一支持语义记忆和探索引导。<br>
◆ 构建多模态场景图组织物体、空间关系和视觉观测,实现跨任务目标检索与长时序推理。<br>
◆ 设计目标条件语义前沿场,在无可靠目标匹配时引导探索朝向语义有前景区域。<br>
◆ 提出CGFM-Nav框架,集成子图选择、VLM推理与验证反馈形成闭环决策机制。<br>
◆ 在GOAT-Bench上以Qwen3-VL-8B为骨干实现显著性能提升,验证方法有效性。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.07557">AeroDPO: Unleashing Lightweight UAV Navigation with High-Fidelity Perception and Automated Preference Optimization</a><p>本文针对无人机视觉语言导航中轻量模型依赖海量参数、纯行为克隆缺乏负反馈导致碰撞率高的问题，提出AeroDPO自动化偏好优化框架。<br>
◆ 跨尺度评估揭示感知质量远比语言推理能力关键，配备高保真视觉输入的2B轻量模型即可匹配7B基线的整体成功率。<br>
◆ 针对纯行为克隆在分布外场景碰撞率高的鲁棒性缺陷，提出零成本自动化直接偏好优化流水线，由确定性物理仿真状态回滚驱动。<br>
◆ 检测到碰撞时自动回退环境提取因果推理错误作为被拒动作，并施加解耦特权干预合成避障优选机动，再用离线视觉语言检查器过滤视觉歧义。<br>
◆ 借助该自动化数据飞轮，2B模型在未建图场景成功率提升至49.16%并大幅抑制碰撞率，确立了自主空中智能体的新最优水平。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2606.02519">IMAC-AgriVLN: Can Agricultural Vision-and-Language Navigation Agents be Aware of Instruction Mistakes?</a> · <a href="https://github.com/AlexTraveling/IMAC-AgriVLN">代码</a><p>本文针对农业视觉语言导航智能体默认指令正确、无法应对错误指令的问题，提出A2A-MI基准和IMAC模块，构建IMAC-AgriVLN方法以检测并纠正指令错误。<br>
◆ 构建A2A-MI基准，在A2A基础上插入三类指令错误，用于评估农业VLN智能体的指令纠错意识。<br>
◆ 评测多种先进农业VLN智能体，发现性能普遍显著下降，如AgriVLN平均成功率下降57%、导航误差增加9%，表明其缺乏对指令错误的感知能力。<br>
◆ 提出IMAC模块，联合分析指令与图像，推理指令是否存在错误并在需要时尝试纠正。<br>
◆ 将IMAC集成到AgriVLN主干构建IMAC-AgriVLN，成功率从0.10提升至0.14，导航误差从4.81米降至4.79米，验证了其增强指令错误鲁棒性的有效性。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22896">SuperMap: A Spatio-Temporal SLAM System for Visual-Language Navigation</a><p>本文针对人机共处环境中机器人导航面临的开放词汇感知与长期环境变化下的语义一致性挑战，提出SuperMap时空SLAM系统。系统融合高频几何SLAM与异步开放词汇感知，生成可查询的4D场景图表示，可与视觉-语言大模型自然对接实现组合查询。<br>
◆ 一致性驱动的建图引擎：结合3D感知实例关联与重激活机制，通过存在性与标签置信度的原则性更新，在遮挡、目标消失与场景变化下维持稳定身份并剪枝过时信息。<br>
◆ 异步解耦架构：将高频几何建图与稀疏开放词汇识别解耦，避免直接集成带来的身份漂移与语义陈旧问题。<br>
系统在含目标出现、消失与迁移的动态场景基准和真实机器人上完成验证，并以开源方式发布完整系统，为社区提供可部署的开放词汇时空建图基线。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22678">RACO: Reliability-Aware Coarse-Goal Optimization for Inspection-Oriented UAV Vision-Language Navigation</a><p>论文针对巡检型无人机视觉语言导航中粗目标预测常被视为可靠、易漂向相似干扰物导致误确认的问题，提出可靠性感知的自适应由粗到细导航框架RACO。<br>
◆ 构建LG-UVI评测设置，从CityNav/CityRefer派生，引入目标物体、困难干扰物、类型感知巡检区域及巡检区域到达与物体级确认诊断指标，系统评估该问题。<br>
◆ 将粗目标视为运行时假设而非固定航点，利用物体级候选锚点在阶段一前及阶段一到阶段二边界检查并纠正粗定位。<br>
◆ 采用尺度自适应终端精化，利用运行时可见的几何与锚点证据处理终端近失情况。<br>
◆ 在统一在线评测协议下，验证集未见和测试集未见上的SR较复现的HETT基线分别提升9.53和7.98个百分点。<br>
◆ 同时提升巡检区域到达率并降低错误确认风险，表明粗目标可靠性优化是现有由粗到细UAV-VLN策略的有效补充。</p></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2607.10744">Traj-VLN: Learning Pixel-Space Interaction via Autoregressive Trajectory Generation</a><p>本文针对视觉语言模型在连续环境导航中难以理解沿深度方向进入图像的空间交互这一问题，提出通过自回归轨迹生成让模型直接在二维像素空间学习导航交互，而无需引入深度或三维几何信息。<br>
◆ 方法核心是将VLN任务分解为子任务序列，给定语言指令和历史观测后，模型顺序预测一系列像素坐标，从当前观测底部中心出发绘制轨迹。<br>
◆ 该设计规避了VLM预训练中很少接触深度和3D几何信息的局限，改用像素空间轨迹监督替代离散动作学习。<br>
◆ 实验进一步验证像素空间轨迹监督相比像素目标监督能显著提升VLN性能。<br>
◆ 旗舰模型在相对有限的算力和训练数据下达到了最先进的性能水平。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2510.14357">SUM-AgriVLN: Spatial Understanding Memory for Agricultural Vision-and-Language Navigation</a> · <a href="https://github.com/AlexTraveling/SUM-AgriVLN">代码</a><p>本文针对农业视觉语言导航中重复指令被当作独立回合、忽视历史空间记忆的问题，提出SUM空间理解记忆模块并集成到AgriVLN主干构建SUM-AgriVLN方法。<br>
◆ 通过三维重建执行空间理解，并利用二维表示保存过去场景的空间记忆。<br>
◆ 该记忆辅助决策器在当前回合中回忆场景的空间特征，实现跨回合记忆复用。<br>
◆ 在A2A基准上，成功率SR从0.47提升至0.54，导航误差NE仅从2.91米微增至2.93米。<br>
◆ 以极小精度代价换取显著成功率提升，取得农业VLN领域的最先进性能。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17318">If, Then, Otherwise: Diagnosing Conditional Branching in Vision-Language Navigation</a><p>本文针对视觉语言导航智能体在条件分支指令下难以诊断失败原因的问题，提出场景图驱动的CondVLN基准，通过程序化生成可验证的3D场景图谓词条件分支指令来系统评估智能体逻辑决策能力。<br>
◆ 方法上，CondVLN程序化生成超过11,500条条件指令，覆盖AI2-THOR、Matterport3D、Gibson和ReplicaCAD四个环境，并可控制分支深度、依赖链长度、空间组合、证据可观测性和指令长度等变量。<br>
◆ 评测上引入分支选择准确率和条件成功率两项分支专属诊断指标，配合标准VLN指标，可区分感知、定位、导航与逻辑决策等不同失败来源。<br>
◆ 实验发现，VLN-Zero、NaVid、NaVILA和Open-Nav四个先进智能体在条件分支下暴露出标准成功率与路径长度无法捕捉的失败：它们能看似合理地导航，却选择了与观测场景条件不一致的分支。<br>
◆ 作者还提出轻量级神经符号分支选择模型，将条件定位与导航执行分离，性能提升约2倍，为衡量具身智能体能否在正确条件下遵循正确指令提供了可复用测试平台。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2503.14229">HA-VLN 2.0: An Open Benchmark and Leaderboard for Human-Aware Navigation in Discrete and Continuous Environments with Dynamic Multi-Human Interactions</a><p>本文针对视觉语言导航在动态拥挤环境中缺乏社会感知约束的问题，提出统一基准HA-VLN 2.0，涵盖离散与连续环境及多人类交互场景。<br>
◆ 方法上建立了标准化任务与指标，同时衡量目标达成精度和个人空间遵守程度。<br>
◆ 构建HAPS 2.0数据集与模拟器，支持多人类交互、户外场景及更细粒度的语言-动作对齐。<br>
◆ 在16,844条社会性指令上进行基准测试，发现主流智能体在人类动态和部分可观测条件下性能显著下降。<br>
◆ 通过真实机器人实验验证了仿真到现实的迁移能力，并开放排行榜以支持透明比较。<br>
◆ 结果表明显式社会建模可提升导航鲁棒性并减少碰撞，凸显以人为本方法的必要性。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2606.22424">FlowDec: Temporal Conditional Flow Decorruptor for Robust Continuous Vision-Language Navigation</a><p>论文针对连续环境视觉语言导航中视觉损坏导致大模型性能严重下降的问题，提出面向大模型导航的图像恢复框架FlowDec。<br>
◆ 创新性地设计混合时序条件策略，使生成流路径与历史上下文对齐，增强时序一致性。<br>
◆ 提出动作质心引导滤波机制，动态评估并整合生成输出，提升恢复结果的可靠性。<br>
◆ 在导航准确性和生成延迟两方面均优于现有最先进去损坏方法，兼顾鲁棒性与效率。<br>
◆ 为不可预测真实环境下的具身导航建立了稳健高效的鲁棒导航新范式。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2506.02917">Language-Guided Generation for Personalized Inspection Planning</a><p>本文针对已知场景中基于文本描述的高效巡检规划问题，提出一种免训练、由视觉语言模型引导的轨迹生成方法。<br>
◆ 从文本描述中提取兴趣点，并筛选使兴趣点显著且符合提示中空间约束的航点集合。<br>
◆ 通过与视觉语言模型交互迭代优化轨迹，持续保持兴趣点的可见性与突出性。<br>
◆ 将访问顺序求解建模为旅行商问题，在满足文本隐含顺序约束下找到最高效的巡检顺序。<br>
◆ 最后进行轨迹优化，生成适用于空中与水下载具的光滑可执行巡检路径。<br>
◆ 在手工构建和真实扫描环境中评估，结果表明该方法能有效生成符合用户指令的巡检规划轨迹。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15284">VTInstructor: Visual Trajectory Prompting for Navigation Instruction Generation in Continuous Environments</a><p>本文针对连续环境中仅凭第一视角RGB视频生成导航指令时轨迹线索难以恢复的问题，提出首个面向连续环境的视觉语言导航指令生成框架VTInstructor，核心是将隐式轨迹几何转化为显式视觉轨迹提示。<br>
◆ EDTC将长RGB轨迹压缩为导航关键帧，VTP在这些锚点上叠加路径、转向与目标线索，VTMod将轨迹信号注入视觉编码器，VT-GRPO在训练中校准空间注入，全程无需导航图、预建地图或场景重建。<br>
◆ 在R2R-CE和RxR-CE Val Unseen基准上，所有标准NLG指标均达到新最优，分别超越最强基线+0.357和+0.109 CIDEr。<br>
◆ 生成的指令使冻结跟随者的成功率提升至63.3%，较最佳竞争指令来源提高14.7个百分点。<br>
◆ 在下游导航任务中提供一致的+3 SR数据增强收益。</p></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.13923">OpenBelief-Nav: Evidence-Preserving Object Memory for Open-Vocabulary Language-Guided Navigation</a> · <a href="https://openbelief-nav.github.io/">代码</a><p>本文针对开放词汇语言引导导航中物体记忆过早融合特征或固化语义标签、导致少数任务相关假设丢失的问题，提出证据保留型物体记忆OpenBelief-Nav。<br>
◆ 方法核心是保留观测级短语、可靠性线索和帧掩码溯源信息，同时维护独立的几何与视觉聚合表示。<br>
◆ 将语义相关短语整合为与词表无关的物体信念，支持固定词表投影和自由形式检索两类任务读出。<br>
◆ 在五个ScanNet200和八个Replica场景上，完整信念投影的mIoU分别为0.2742和0.2912，优于匹配的早期固化读出的0.2393和0.2701。<br>
◆ 在78次HM3D-YCB导航试验中，共识检索与早期固化检索各成功60/78，信念加权检索为58/78，DualMap为55/78。<br>
◆ 在20次Unitree G1运行（10组匹配评估）中，允许最多两次验证候选尝试的修正策略将目标确认成功率从6/10提升至8/10。</p></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.12835">AirForesight: Current-to-Future Spatial Map Imagination with Cross-Space Planning Consistency for UAV-VLN</a><p>论文针对UAV-VLN中现有方法直接由视觉语言映射到动作、缺乏显式场景 grounding 与未来感知空间推理的问题，提出AirForesight当前到未来空间地图想象框架。<br>
◆ 从多视角观测学习结构化当前地图表示，并联合用当前地图重建与未来轨迹预测监督，使表示同时编码当前场景结构和未来运动意图。<br>
◆ 在结构化因果注意力下将当前空间知识传播到未来地图推理，聚合当前与未来表示以预测下一3D航点。<br>
◆ 引入跨空间规划一致性损失，约束预测的地图空间轨迹方向与由真实航点位移导出的专家动作方向一致，增强空间想象与导航的相关性。<br>
◆ 在OpenUAV和AerialVLN-S数据集上实验及大量消融表明框架性能强，验证了有效性与稳定性。</p></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.12308">DreamFly: Causal Memory and Receding-Horizon Diffusion Planning for Aerial Vision-Language Navigation</a><p>针对空中视觉语言导航中历史上下文有限、规划视野短和终止判断不可靠的问题，论文提出基于扩散模型的DreamFly框架，联合建模历史记忆、未来动作结构与显式终止判断。<br>
◆ 提出因果对齐的历史记忆机制，仅利用当前决策步之前的观测增强视觉表征，实现时序推理且不泄露未来信息。<br>
◆ 将导航建模为滚动时域扩散规划，采用“预测K步、只执行一步”的策略，既利用未来动作作为辅助规划目标，又保持闭环视觉反馈。<br>
◆ 提出LiteStop模块，从初始全掩码状态的动作logits直接估计停止概率，将显式终止与动作生成解耦。<br>
◆ 在OpenFly基准上，测试可见/不可见环境分别达到32.04%/29.46%的成功率和28.22%/23.54%的SPL，两项指标均优于所有对比方法，并取得最低导航误差。<br>
◆ 实验结果验证了联合建模历史上下文、未来动作结构和显式终止对空中视觉语言导航的有效性。</p></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.11901">DaViNCi: A Dataset Towards Outdoor Vision-and-Language Navigation with Continuous Actions and Dynamic Elements</a> · <a href="https://xzh0312.github.io/DaViNCi/">代码</a><p>针对现有室外VLN数据集依赖固定离散拓扑图、难以对齐真实动态环境的问题，本文提出首个同时引入连续动作与动态元素的室外VLN数据集DaViNCi。<br>
◆ 智能体在室外环境中采用连续动作移动，并需应对不可预测的动态元素，突破了离散拓扑图限制。<br>
◆ 数据集包含六张不同地图，共6,933条轨迹。<br>
◆ 对比实验显示，在离散环境下成功率较此前数据集下降超过10%，连续设定下下降更显著。<br>
◆ 论文明确了动作粒度与动态元素的影响，验证了数据集推动室外VLN走向更真实环境的实用价值。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09564">From Semantic Grounding to Decision Optimization: A Unified Framework for Long-Horizon UAV Vision-Language Navigation</a><p>本文针对无人机视觉语言导航中指令地标视觉 grounding 弱、长时历史利用不足及局部陷阱下决策不稳定三个耦合问题，提出一个从语义 grounding 到决策优化的统一框架。<br>
◆ 设计指令 grounding 的语义增强模块，将对象级语义与相对空间线索注入当前观测状态，强化指令相关地标的视觉表征。<br>
◆ 提出相关性感知的动态时序聚合策略，对完整历史缓存重新加权，并将少量高相关帧转化为结构化地标提示输入解码器。<br>
◆ 构建拓扑感知决策方法，结合局部最优认知与组相对策略优化，并引入进度、目标、语义和路径合规四类奖励以稳定长时决策。<br>
◆ 在 AerialVLN 和 OpenFly 两个基准上实验表明，该方法取得当前最优性能，验证了统一框架的有效性。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09270">GRASP: Granularity-Aware Region Alignment and Semantic Prototype Learning for Fine-Grained Cross-Modal Understanding in Drone Views</a> · <a href="https://github.com/UCAS-JC/GRASP">代码</a><p>本文针对无人机视角下细粒度跨模态理解中的跨模态焦点错位与视觉同构问题，提出GRASP框架，通过区域聚焦对齐与语义扰动增强匹配两种策略提升判别能力。<br>
◆ 提出区域聚焦对齐RFA，促进以对象为中心的跨模态对齐并抑制背景干扰，缓解宏观层面的焦点错位。<br>
◆ 提出语义扰动增强匹配SPEM，利用前景纯化的语义原型码本SPC构造语义扰动负样本，增强细粒度语义区分能力以应对视觉同构。<br>
◆ 在GeoText-1652基准和未见过的ERA数据集上实验，GRASP在无人机视角细粒度图文检索中取得有竞争力的性能。<br>
◆ 验证了该框架对航拍场景跨模态理解的有效性，代码已开源。</p></td></tr>
<tr><td>2026.08.09</td><td><a href="https://arxiv.org/pdf/2608.08596">Goal-oriented Navigation Instruction Generation with Tour Video Priors</a><p>本文针对目标导向的导航指令生成任务，提出VideoNIG，从第一视角漫游视频、初始观测及文本或视觉目标直接生成导航指令，无需依赖图或地图等中间表示，并设计两阶段课程学习框架解决该问题。<br>
◆ 构建了VideoNIG任务及受控仿真基准，包含连续室内环境中的6万段漫游视频和3.7万个难度递进的多模态提示。<br>
◆ 提出诊断式评估协议，综合文本相似度、基于选择的空间一致性测试和下游导航执行三类指标。<br>
◆ 设计两阶段课程学习框架，先通过动作预热实现空间动作与视角对齐，再按轨迹探索难度递增进行复杂度渐进训练。<br>
◆ 实验表明现有MLLM在该任务上表现困难，而所提方法在多项互补诊断指标上显著提升指令质量。<br>
◆ 将生成的指令接入VLN智能体后可执行端到端导航，验证了该任务形式的可行性。</p></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2603.19229">NavTrust: Benchmarking Trustworthiness for Embodied Navigation</a> · <a href="https://navtrust.github.io/">代码</a><p>NavTrust针对具身导航在真实环境中输入模态易受干扰但现有评估多基于理想条件的问题，提出了一个统一基准，系统性地对RGB、深度和指令进行现实场景下的损坏与变化评估。<br>
◆ 首次在统一框架下对具身导航智能体同时引入多样化的RGB-深度损坏和指令变化，覆盖视觉语言导航与目标导航两类任务。<br>
◆ 对七种先进方法进行广泛评估，发现现实损坏下性能显著下降，揭示了关键的鲁棒性缺口。<br>
◆ 系统评估了四种不同的缓解策略以增强对RGB-深度和指令损坏的鲁棒性。<br>
◆ 基于Uni-NaVid和ETPNav模型在真实移动机器人上部署验证，观察到对损坏的鲁棒性有所提升。</p></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.00970">FreqNav: Stage-Wise Frequency Routing for Object-Oriented Aerial Vision-Language Navigation</a><p>本文针对空中视觉语言导航中长时程闭环控制下感知需求随阶段动态变化、现有方法用相同视觉token建模导致无关物体与背景干扰的问题，提出轻量级频率路由自适应感知框架FreqNav，将导航建模为从低频空间结构到高频局部细节的频率偏好转移。<br>
◆ 提出频率Token路由器，从双视角观测中按当前导航阶段选择与阶段相关的视觉表征，并在固定计算预算下跨频率分量动态重分配视觉token。<br>
◆ 设计阶段依赖的定位模块，通过显式监督锚定视觉证据，增强目标定位的准确性。<br>
◆ 采用Diffusion Transformer预测平滑轨迹以实现连续控制，形成完整的轻量级频率路由感知与规划流程。<br>
◆ 实验表明FreqNav在多项指标上优于强基线，同时推理速度提升约3倍。<br>
◆ 真实场景部署验证了其在长时程空中自主导航中的有效性、效率与实用潜力。</p></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.07548">SC$^{2}$-WM: A Self-Correcting World Model with Closed-Loop Feedback for Vision-and-Language Navigation in Continuous Environments</a> · <a href="https://github.com/sunrise-ikun/SC2_WM">代码</a><p>该论文针对连续环境视觉语言导航中现有方法多为开环执行、缺乏推理时内部状态漂移检测与纠正机制的问题，提出自纠正世界模型框架SC²-WM，通过引入内部反馈实现闭环决策。<br>
◆ 方法核心是从世界模型的前瞻预测中导出反馈信号，在动作执行前进行状态级规划精炼，形成闭环纠错。<br>
◆ 进一步提出条件世界感知自适应机制，当反馈表明模型容量不足时，在测试时选择性更新世界模型以实现模型级纠正。<br>
◆ 该框架将状态级规划修正与模型级自适应更新相结合，兼顾推理时的决策纠错与模型能力的动态补充。<br>
◆ 在标准VLN-CE基准上的实验表明，该方法提升了导航鲁棒性与泛化能力。</p></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2603.27577">Structured Observation Language for Efficient and Generalizable Vision-Language Navigation</a><p>针对现有视觉语言导航方法依赖大规模视觉预训练、环境泛化性差的问题，本文提出SOL-Nav框架，将第一人称视觉观测转化为紧凑的结构化语言描述以实现高效可泛化的导航。<br>
◆ 方法核心是将RGB-D图像划分为N×N网格，逐格提取语义、颜色和深度等代表性信息并组织成结构化文本。<br>
◆ 将该结构化文本与自然语言指令拼接，作为纯语言输入送入预训练语言模型，无需视觉编码器。<br>
◆ 在R2R、RxR等标准VLN基准和真实场景部署中验证了方法的有效性。<br>
◆ 显著减小模型规模并降低对训练数据的依赖，充分发挥了预训练语言模型的推理与表征能力。<br>
◆ 对未见环境表现出强泛化能力，在光照、纹理等环境变化下保持稳健。</p></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.28474">TEA-AgriVLN: Traversability Estimation Alarm for Agricultural Vision-and-Language Navigation</a> · <a href="https://github.com/AlexTraveling/TEA-AgriVLN">代码</a><p>本文针对农业场景视觉语言导航中可通行性模糊的问题，提出TEA可通行性估计告警模块并集成到AgriVLN主干构建TEA-AgriVLN方法。<br>
◆ 指出室内外差异：室内可通行性易分类，农业场景因作物状态和机器人类型不同而模糊，如未成熟玉米地对机器狗可通行但对人不可通行。<br>
◆ 提出TEA模块，对相机图像估计可通行性，当预测动作与可通行性地图不一致时告警决策者重新思考。<br>
◆ 将TEA集成到AgriVLN主干形成TEA-AgriVLN方法。<br>
◆ 在A2A基准上成功率从0.47提升至0.54，导航误差从2.91米降至2.70米，达到农业VLN-CE领域最优性能。<br>
◆ 通过消融实验和案例分析讨论了TEA在不同地面类别和场景类别上的有效性与局限性。</p></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2508.00288">UAV-ON: A Benchmark for Open-World Object Goal Navigation with Aerial Agents</a><p>本文针对无人机在开放环境中缺乏可扩展自主导航基准的问题，提出UAV-ON基准，将空中智能体的目标导航从依赖序列语言指令的VLN范式转向基于高层语义目标的大规模ObjectNav任务。<br>
◆ 构建14个高保真Unreal Engine环境，涵盖城市、自然和混合场景，具有多样语义区域与复杂空间布局。<br>
◆ 定义1270个带标注目标物体，每个配备实例级指令，编码类别、物理尺度和视觉描述符，支持具身推理并引入现实歧义。<br>
◆ 提出模块化基线Aerial ObjectNav Agent（AOA），融合指令语义与第一人称观测进行长时程目标导向探索。<br>
◆ 实验表明所有基线方法在该设定下均表现困难，凸显空中导航与语义目标 grounding 叠加带来的挑战。<br>
◆ 该基准旨在推动基于语义目标描述的可扩展无人机自主性研究。</p></td></tr>
<tr><td>2026.07.26</td><td><a href="https://arxiv.org/pdf/2607.23504">MemVLN: Episodic and Procedural Memory for Vision-and-Language Navigation</a><p>本文针对连续环境视觉语言导航中长时视觉历史维护与低延迟动作执行的矛盾，提出MemVLN框架，通过情节记忆与程序记忆协同实现实时高效导航。<br>
◆ 提出金字塔分辨率的情节记忆管理机制，将计算集中于即时感知同时保留压缩的长期历史信息。<br>
◆ 引入程序记忆，采用紧凑的中层原子动作词汇表绕过自回归解码延迟，实现快速动作输出。<br>
◆ 系统由视觉编码器处理连续观测、大语言模型解析指令并生成动作，兼顾轨迹一致性与推理效率。<br>
◆ 在VLN-CE基准上，MemVLN-4B较Qwen3-VL-4B基线在R2R提升5.8%成功率、RxR提升9.7%成功率。<br>
◆ 推理速度达14 FPS，实现7倍延迟加速，同时取得当前最优性能。</p></td></tr>
<tr><td>2026.07.26</td><td><a href="https://arxiv.org/pdf/2603.14807">HiMemVLN: Enhancing Reliability of Open-Source Zero-Shot Vision-and-Language Navigation with Hierarchical Memory System</a> · <a href="https://github.com/lvkailin0118/HiMemVLN">代码</a><p>本文针对开源零样本视觉语言导航中因“导航健忘”导致性能远逊于闭源模型的问题，提出将分层记忆系统融入多模态大模型的HiMemVLN方法。<br>
◆ 通过分析导航过程首次识别出“导航健忘”这一关键问题，指出其导致导航失败并拉大开源与闭源方法的差距。<br>
◆ 设计分层记忆系统，增强视觉感知回忆与长期定位能力，从而缓解健忘问题并提升导航性能。<br>
◆ 在仿真和真实环境中进行大量实验，验证方法有效性。<br>
◆ 实验表明HiMemVLN性能达到开源最先进方法的近两倍，显著提升了开源零样本导航的可靠性。</p></td></tr>
<tr><td>2026.07.25</td><td><a href="https://arxiv.org/pdf/2607.23181">Towards Dual-Brain Minimal Sufficient Representation for Vision-Language Navigation</a><p>论文针对连续环境视觉语言导航中现有方法保留过多任务无关细节、泛化弱且计算负担大的问题，提出基于最小充分性原则的BrainNav框架。<br>
◆ 方法核心是逻辑锚点模型，实现指令感知的选择性感知以抑制环境噪声。<br>
◆ 设计极简约束对齐模块作为紧凑跨模态瓶颈，高效同步离散语言意图与连续潜在动态并过滤冗余信息。<br>
◆ 构建压缩世界模型，在低秩紧凑潜在空间中预测动作条件状态，增强鲁棒性与效率。<br>
◆ 实验在R2R-CE val-unseen上SR/SPL较先前SOTA提升2.0%/1.0，在RxR-CE val-unseen上提升0.94%/0.78。<br>
◆ 结果表明最小充分世界表征为鲁棒视觉语言导航提供了有效基础。</p></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22226">Offline Vision-Language Navigation with Geometric Goal Localization for Outdoor Environments</a><p>本文针对户外视觉语言导航(VLN)系统过度依赖云端基础模型、无法离线运行的问题,提出了面向完全本地化部署的解决方案。<br>
◆ 首次系统性地对17个边缘可部署小型语言模型(SLM)与4个在线API在机器人导航指令分解任务上进行了基准测试,涵盖三种计算平台,准确率和延迟方面均提供了选型指导。<br>
◆ 提出了一种轻量级的语义-几何混合目标定位框架,融合开放词汇目标检测、提示式分割与LiDAR几何信息,可在几何观测不可靠时保持视觉方位引导。<br>
◆ 集成上述技术构建了Edge-BehAV系统,作为BehAV架构的完全本地化扩展,支持云独立的行为引导导航。<br>
实验结果表明,最佳离线SLM在指令分解性能上可与最强云端API媲美,运行速度约快9倍且无需网络;目标定位框架将平均目标距离误差从2.05米降至0.20米;完整系统在32次闭环户外试验中成功31次。</p></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21400">VoLN: Vision-Only Long-Horizon Navigation---Paradigm, Benchmark, and Method</a> · <a href="https://admire-ljb.github.io/VoLN-UAV/">代码</a><p>本文提出了一种全新的导航范式Vision-Only Long-Horizon Navigation (VoLN),将传统视觉语言导航(VLN)中由外部指令提供的路线相关信息,转化为由智能体在线检测和解读的场景内局部可观测线索,使其更贴近真实无GPS开放环境下的部署需求。<br>
◆ 提出VoLN新范式:以目标视图指定目的地,路线信息仅通过场景内局部可观测信标获取,智能体需在线检测、解释并选择信标,摆脱对外部指令空间先验的依赖。<br>
◆ 构建VoLN-UAV基准:包含7,210个航拍导航任务,融合长视野目标飞行、连续三维运动、大视角变化及上下文相关信标选择,覆盖五种测试环境。<br>
◆ 设计VoLN-MLLM基线方法:将自监督视觉特征与结构化语义空间对齐,基于观测历史、目标视图、检索的视觉语义token及本体感知预测短视野航点段。<br>
在Test-Unseen分割上,Easy、Normal、Hard难度成功率分别为7.4%、4.5%和1.8%,初步验证了VoLN的可行性,同时揭示了长视野证据整合、跨视角目标匹配及闭环稳定性等核心挑战。</p></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.18042">Anticipate Before Acting: Future-State-Conditioned Vision-Language Navigation</a><p>论文针对端到端视觉语言导航中行为克隆仅监督下一动作、策略状态缺乏对未来视觉结果预测性从而限制长程决策的问题，提出未来状态条件化导航方法FSC-VLN。<br>
◆ 通过特权输入诊断发现专家轨迹的未来图像能显著提升导航，说明未来观测含丰富可操作线索，但部署时不可用，据此设计仅训练时使用未来监督的可部署模型。<br>
◆ 方法在因果策略中增加未来查询token，训练时将未来查询表示对齐到冻结的Δ步后视觉嵌入，推理时仅需过去与当前观测，保持基线推理模式。<br>
◆ 该设计仅增加两个可学习前缀token，开销极小，且通过双查询结构分离未来查询与动作查询。<br>
◆ 在R2R val-unseen上，两种训练数据设置下SR/OSR/SPL均优于StreamVLN式基线，长程回合增益更大，消融实验支持双查询设计。</p></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.19695">NavVerse: Benchmarking Indoor-to-Outdoor Embodied Navigation in Continuous Robot Simulation</a><p>论文针对现有基准将室内外导航割裂评估、且忽视机器人实际执行的问题，提出物理仿真基准NavVerse用于室内到室外具身导航的连续评测。<br>
◆ 构建包含100个室内场景、50个城市场景和50个室内外贯通场景的基准，覆盖1万条任务回合，涉及物体导航、视觉语言导航和地点导航三类任务。<br>
◆ 所有智能体通过可执行的机器人接口进行评估，采用任务成功率、路径效率与安全性三类指标，使出口寻找、边界穿越和运动学失败等问题可被直接观测。<br>
◆ 零样本实验显示端到端VLA成功率最高，模块化方法安全性最佳，但现有方法均远未解决跨场景导航。<br>
◆ PlaceNav任务中从室外到室内外场景的性能明显下降，表明跨环境适应仍是主要瓶颈。</p></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.19288">No Training, Better Flights: Test-Time Scaled VLMs for UAV Navigation</a><p>论文针对无人机视觉语言导航中单次推理易产生次优或不安全轨迹的问题，提出一种无需额外训练的测试时缩放方法以提升导航推理性能。<br>
◆ 方法通过迭代精炼引导模型重新评估初始导航计划，无需改变底层模型参数即可实现更准确安全的规划。<br>
◆ 首先生成多个并行候选方案，再执行自纠正步骤，实现更深层、更稳健的规划。<br>
◆ 设计多准则评分函数，从安全性、目标对齐和前进进度三个维度评估精炼后的候选方案。<br>
◆ 该组合使冻结的无人机导航VLM具备自纠正能力，生成更准确可靠的飞行计划。<br>
◆ 在该任务上取得了最先进的性能表现。</p></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.11063">AdvNav: Behavior-Guided Black-Box Adversarial Attacks on Vision-Language Navigation</a><p>本文针对视觉语言导航系统在真实部署中难以获取白盒梯度、现有黑盒攻击又难以应对多步时序决策的问题，提出行为引导的黑盒对抗攻击框架AdvNav，仅利用可观测的输入输出扰动第一人称视角。<br>
◆ 设计双粒度行为反馈作为无梯度搜索的代理目标，从智能体自身输出中提取轨迹级性能分数、动作级奖励分数和偏差指示，分别刻画整体导航退化、潜在决策风险和偏离程度。<br>
◆ 提出混合优化策略，通过自适应更新启发式调节扰动强度，并利用遗传算法演化噪声空间结构，迭代搜索最具破坏性的噪声配置。<br>
◆ 在R2R数据集上对基于Transformer的HAMT和基于LLM的MapGPT（各含两种骨干）进行评估，攻击成功率分别达到49.70%、65.96%和87.30%。<br>
◆ 结果验证了AdvNav的有效性与通用性，揭示了VLN模型的关键感知脆弱性，并为未来鲁棒VLN模型设计提供启示。</p></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2602.15875">Fly0: Persistent Metric Anchoring for Zero-Shot Aerial Vision-Language Navigation</a> · <a href="https://github.com/xuzhenxing1/Fly0">代码</a><p>Fly0针对现有视觉语言导航中语义理解与控制精度难以兼顾、直接用多模态大模型做底层控制导致高延迟和轨迹振荡的问题，提出将语义推理与几何规划解耦的导航框架。<br>
◆ 方法采用三阶段流水线：由多模态大模型将自然语言指令定位为2D像素坐标，再通过深度数据将目标投影到3D空间，最后由几何规划器生成无碰撞轨迹。<br>
◆ 该机制在视觉目标丢失时仍能保持导航鲁棒性，并因无需持续推理而降低计算开销、提升系统稳定性。<br>
◆ 仿真与真实环境实验表明，Fly0在非结构化环境中成功率提升超过20%，导航误差降低约50%，优于现有最先进基线。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17806">PGN: Design and Implementation of a Vision-Language Navigation System Based on Pangu Multimodal Foundation Model</a><p>论文针对视觉语言导航中多模态大模型适配所需的视觉语言对齐、紧凑时序输入与动作空间 grounding 问题，提出基于 OpenPangu-7B 的离线导航动作预测系统 PGN。<br>
◆ 采用两阶段训练：第一阶段用 Q-Former 和两层 MLP 投影器将冻结的 EVA-ViT-G/14 视觉编码器与冻结语言主干对齐。<br>
◆ 第二阶段用五帧观测窗口、随 epoch 变化的时间采样和“先推理后动作”输出格式，在专家轨迹上微调，冻结视觉通路并仅更新三个结构 token 嵌入与 LoRA 适配器。<br>
◆ 工程实现结合混合精度、选择性 FP32 计算与 DeepSpeed ZeRO-2，部署于八张昇腾 910B NPU。<br>
◆ 在 500 条留出专家轨迹的教师强制开环评测中，V9 取得 62.29% 归一化动作匹配率和 100.00% 非空率。<br>
◆ 作者明确指出这些指标仅衡量离线专家动作对齐，而非闭环导航成功率，误差累积与目标完成评估留作未来工作。</p></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17767">VLN-AVP: Zero-Shot Vision-Language Navigation with Hybrid Long-Short-Term Memory for Autonomous Valet Parking</a><p>本文针对自动泊车系统依赖预建地图、难以泛化到 unseen 环境和开放词汇目标的问题，提出零样本视觉语言导航框架 VLN-AVP，将 BEV 模型的精确空间感知与 VLM 的通用智能相结合。<br>
◆ 框架无需预建地图，能理解停车场景的语义环境上下文，并支持按自然语言指令进行直观导航。<br>
◆ 提出混合记忆系统：短期感知记忆跟踪语义视觉线索，弥补 VLM 单帧推理的不足；长期拓扑记忆从历史经验中促进稳定策略学习。<br>
◆ 构建 VLN-AVP 数据集与基准，包含 10 个高保真停车场景和 1000 多个导航回合，是迄今车库场景最多、首个地下停车场 VLN 基准。<br>
◆ 仿真实验中成功率较 VLN 方法提升超 25%，较其他自动驾驶方法提升超 15%。<br>
◆ 真实车辆实验取得领先成功率，验证了实际可行性。</p></td></tr>
<tr><td>2026.07.18</td><td><a href="https://arxiv.org/pdf/2607.16806">Token-Wise Latent Streaming from Slow Reasoners to Fast Planners for Dynamic Vision Language Navigation</a> · <a href="https://hutslib.github.io/SPARK-VLN/">代码</a><p>本文针对动态社交环境中视觉语言导航的语言推理慢与实时安全规划需求之间的矛盾及观测陈旧问题，提出双系统框架SPARK-VLN，将慢速VLM推理器的知识流式传输给快速流匹配专家规划器。<br>
◆ 核心观察是VLM在推理完成前，其中间隐藏状态已编码与动作相关的意图，因此可在token生成过程中持续提供新鲜引导。<br>
◆ 方法包含三个模块：Token-Wise Hidden Streamer提取token生成过程中的中间隐藏状态，Sequence-to-Slot Latent Bridge将其投影为固定大小的潜在槽，Evolving Latent Conditioner将其注入专家规划器。<br>
◆ 提出以人为中心的动态社交视觉语言导航基准，在整个推理过程中保持行人与机器人活跃，并报告导航成功率、社交合规性、人机碰撞及显式陈旧统计。<br>
◆ 实验表明SPARK-VLN在提升导航成功率与社交合规性的同时保持了推理效率。</p></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.12630">Instance-Enriched Semantic Maps for Visual Language Navigation</a> · <a href="https://rcilab.github.io/iesm_vln">代码</a><p>本文针对视觉语言导航中现有语义地图缺乏实例级细节、对多样化查询鲁棒性不足的问题，提出实例丰富语义地图统一框架。<br>
◆ 方法一：基于开放词汇全景分割构建实例级2.5D丰富信息地图，保留垂直区分并捕捉小物体，存储多样语义属性与融入房间级上下文的自然语言描述。<br>
◆ 方法二：基于LLM的目标选择实现鲁棒查询处理，动态将查询路由至类型专用专家并通过分数级融合整合输出，使不同查询表述下目标选择一致。<br>
◆ 方法三：存储高效的语义表示，相比3D场景图方法减少约96%存储，同时保留足够导航空间信息。<br>
◆ 结果一：2.5D表示在预测归一化AUC上比3D基线提升超过27%。<br>
◆ 结果二：导航实验中，物体检索提升超过17%，导航成功率提升超过23%。</p></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14997">AeroAct: Action-Centered World-Action Models for Language-Conditioned Quadrotor Flight</a><p>本文针对语言条件四旋翼飞行中离散动作或瞬时速度指令难以刻画动作对观测影响的问题，提出以动作为中心的世界-动作模型AeroAct，将预训练视频扩散Transformer适配为从第一视角视觉历史、本体感知和语言预测局部轨迹-动作块。<br>
◆ 训练时用未来第一视角帧作为稠密后果监督，部署时直接解码动作而无需生成未来视频，这是首个在真实空中飞行中实例化并验证的WAM。<br>
◆ 构建基于DiffAero并结合Isaac Lab与3D高斯泼溅渲染器的数据流水线，获得视觉、状态、语言与动力学可行动作对齐的数据。<br>
◆ 提出低成本手持采集设备，将相机观测与运动估计耦合以重建类飞行的第一视角轨迹。<br>
◆ 提出自引导过程，提升重叠轨迹块之间的时间一致性。<br>
◆ 闭环仿真与真实实验表明，时间视觉上下文可改善目标跟踪与物体搜索性能，且基于WAM的策略能在实体四旋翼上执行。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13461">Joint On-and-Off Policy Learning for Vision-and-Language Navigation</a> · <a href="https://qingrongh.github.io/JOP-VLN">代码</a><p>本文针对现有VLM-based VLN方法中模仿学习与强化学习两种范式彼此割裂的问题，提出JOP-VLN框架，将离策略模仿学习与在策略探索融合为三阶段训练流程。<br>
◆ 第一阶段在专家示范上做模仿学习，使智能体获得基础导航能力。<br>
◆ 第二阶段利用DAgger生成启发式探索轨迹并用于模仿学习，提升错误恢复能力。<br>
◆ 第三阶段构建联合离策略与在策略学习框架，采用高熵轨迹采样提高强化学习训练效率，并设计优先纠错的轨迹排序策略实现有效纠错。<br>
◆ 在VLN-CE R2R和RxR基准上分别达到69.9%和68.0%的成功率，在R2R上刷新了当前最优结果。</p></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12680">ReflectVLN: Training Vision-Language Navigation Agents with Reflective Reasoning</a> · <a href="https://github.com/AIprogrammer/ReflectVLN">代码</a><p>针对现有视觉语言导航方法缺乏显式闭环机制来跟踪语义进度、诊断执行失败和从长时程误差累积中恢复的问题，本文提出ReflectVLN智能体框架，通过双向交互的意图智能体与执行智能体组织决策。<br>
◆ 意图智能体负责任务分解与反思，生成可执行的子任务描述作为纠正计划；执行智能体据此在当前观测下将子任务落地为短时程动作，并监控子目标进度与偏离行为。<br>
◆ 框架实现闭环双向通信：执行智能体发出进度与偏差信号触发按需反思和子任务更新，意图智能体返回结构化指导以重新调节后续动作实现恢复。<br>
◆ 提出动作链式思维（Action-CoT）训练方案，采用路径条件化的双查询机制生成动作，促进时间连贯决策并提供可解释的中间推理依据。<br>
◆ 在标准VLN基准上，ReflectVLN在受限数据预算下提升了成功率和路径效率，训练成本更优，推理时高层意图调用次数更少，并提供可解释的中间决策。</p></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2502.00931">VL-Nav: Neuro-Symbolic Reasoning-based Vision-Language Navigation</a><p>本文针对复杂抽象指令下机器人在未知大规模环境中易迷失、目标识别失败的问题，提出神经符号视觉语言导航系统VL-Nav，通过神经推理与符号引导融合实现任务分解与高效探索。<br>
◆ 提出NeSy任务规划器，结合符号化3D场景图与图像记忆系统增强视觉语言模型的任务分解与重规划能力。<br>
◆ 设计NeSy探索系统，将神经语义线索与符号启发式函数耦合，高效收集任务相关信息并减少重复往返。<br>
◆ 在DARPA TIAMAT挑战任务中，室内成功率83.4%、室外75%，验证了系统的有效性。<br>
◆ 真实世界实验成功率达86.3%，并完成483米长距离导航挑战。<br>
◆ 在三维多楼层场景中对复杂指令进行了验证，展示了系统的泛化与扩展能力。</p></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.09792">A Comprehensive Survey and Systematic Real-World Evaluation of Embodied Vision-and-Language Navigation</a><p>本文针对具身视觉语言导航（VLN）领域缺乏系统方法分类与真实世界验证的问题，通过全面综述与实机评测相结合的方式展开研究。<br>
◆ 提出沿动作范式（分层与单体框架）和模型范式（判别式与生成式）两个正交维度对现有VLN方法进行系统分类，并分析各自优劣。<br>
◆ 在实体机器人平台上对代表性VLN系统配置开展系统性真实世界评测，覆盖十个多样化真实场景。<br>
◆ 实验揭示仿真与真实部署间存在显著性能差距：代表性单体纯RGB方法仿真成功率为61%，真实世界降至22%。<br>
◆ 分层框架在真实世界中取得51%的成功率，表明其在评测设定下具有更强的鲁棒性。<br>
◆ 指出感知、决策与控制方面的关键挑战，为未来研究指明方向。</p></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.08504">Early to Share, Late to Save: Synchronisation-Driven Communication Gating in Bandwidth-Constrained Cooperative VLN</a> · <a href="https://github.com/AravG13/bandwidth-constrained-cooperative-vln">代码</a><p>论文针对带宽受限场景下的协作视觉语言导航问题，提出带宽受限协作VLN设定及轻量级监督门控方法“后见门控”，通过导航失败事后标注通信关键步骤以避免REINFORCE的高方差。<br>
◆ 后见门控直接从失败轨迹中事后标注通信关键步，实现轻量监督训练，规避了强化学习策略梯度的高方差问题。<br>
◆ 发现反直觉规律：训练后的门控在回合早期步骤更频繁触发，且智能体更自信时反而更常通信，该模式在所有带宽预算（B∈{1,3,5}）下一致成立。<br>
◆ 提出循环隐状态对齐机制解释该现象：早期通信注入的轨迹表征会通过后续GRU更新持续累积放大。<br>
◆ 实验显示B=3次传输即可获得+0.072累积对齐增益，接近无约束通信的+0.078，对齐效率比随机门控高260%、比基于熵的门控高320%。<br>
◆ 确立了带宽受限具身智能体的新通信范式：早期同步表征，后期独立导航。</p></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2507.05240">StreamVLN: Streaming Vision-and-Language Navigation via SlowFast Context Modeling</a> · <a href="https://streamvln.github.io/">代码</a><p>StreamVLN针对真实场景中VLN智能体需处理连续视觉流并低延迟生成动作的问题，提出一种基于慢-快混合上下文建模的流式导航框架。<br>
◆ 采用快流对话上下文，通过多轮对话的滑动窗口支持响应式动作生成，保证实时交互能力。<br>
◆ 设计慢更新记忆上下文，利用3D感知的token剪枝策略压缩历史视觉状态，实现长时程上下文建模。<br>
◆ 通过KV缓存复用实现有界上下文大小和推理成本的实时对话，支持长视频流处理。<br>
◆ 在VLN-CE基准上取得最先进性能，兼具低延迟、鲁棒性与部署效率。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2603.21046">SpatialFly: Implicit 3D Prior-Guided Visual Reparameterization for Continuous UAV Vision-and-Language Navigation</a><p>SpatialFly针对无人机视觉语言导航中2D视觉感知与3D轨迹决策空间之间的结构表征失配问题，提出一种无需显式3D重建的几何引导空间表征框架。<br>
◆ 方法核心是几何引导的2D自适应表征机制，仅基于RGB观测运行。<br>
◆ 几何先验注入模块将全局结构线索注入2D语义token，提供场景级几何引导。<br>
◆ 几何感知重参数化模块通过几何条件化的跨模态注意力和门控残差融合，对视觉token进行自适应重参数化。<br>
◆ 在已见和未见环境中均持续优于最先进UAV VLN基线，在未见Full划分上NE降低4.03米、SR提升1.27%。<br>
◆ 轨迹级分析表明其生成的轨迹具有更好的路径对齐性和更平滑稳定的运动。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2602.14401">pFedNavi: Structure-Aware Personalized Federated Vision-Language Navigation for Embodied AI</a><p>针对联邦视觉语言导航中跨客户端环境与指令风格高度异构导致单一全局模型次优的问题，论文提出结构感知且动态自适应的个性化联邦学习框架pFedNavi。<br>
◆ 核心思想是“在关键处个性化”，通过逐层混合系数自适应识别客户端专属层。<br>
◆ 对选定组件（如编码器-解码器投影层和环境敏感解码器层）进行细粒度参数融合，平衡全局知识共享与本地特化。<br>
◆ 在R2R和RxR两个标准VLN基准上，使用ResNet和CLIP视觉表示进行评估。<br>
◆ 所有指标上均持续优于基于FedAvg的VLN基线，导航成功率最高提升7.5%，轨迹保真度最高提升7.8%。<br>
◆ 在非IID条件下收敛速度提升1.38倍。</p></td></tr>
<tr><td>2026.07.04</td><td><a href="https://arxiv.org/pdf/2607.03792">From Region Arrival to Instance-Level Grounding in Vision-and-Language Navigation</a><p>本文针对视觉语言导航中智能体虽满足传统成功标准却缺乏可靠物体级定位的问题，提出将最后三米定位鸿沟形式化并给出REALM精炼模块与REVERIE-AIM数据集。<br>
◆ 论文形式化定义了“最后三米定位鸿沟”，指出现有评估主要奖励停在3米半径内而忽略最终朝向与目标可见性，并引入邻近精度、目标可见性和最终视角定位三项实例级指标加以量化。<br>
◆ 提出REALM模块，这是一种即插即用、与架构无关的精炼模块，将细粒度目标接近与长程导航解耦，并采用可见性感知的停止策略减少过早终止、改善最终视角对齐。<br>
◆ 构建REVERIE-AIM数据集，提供物体实例级目标以及18万个短程训练样本，专门用于最后阶段的目标接近训练。<br>
◆ 在四种不同VLN骨干模型上的广泛实验表明，REALM一致提升了邻近精度和视觉定位成功率，验证了其广泛适用性。</p></td></tr>
<tr><td>2026.07.04</td><td><a href="https://arxiv.org/pdf/2604.26946">Three-Step Nav: A Hierarchical Global-Local Planner for Zero-Shot Vision-and-Language Navigation</a> · <a href="https://github.com/ZoeyZheng0/3-step-Nav">代码</a><p>本文针对MLLM驱动的零样本视觉语言导航智能体易偏离路线、过早停止且成功率低的问题，提出三视图协议的三步导航规划器Three-Step Nav。<br>
◆ 第一步“前瞻”提取全局地标并勾勒粗略计划，提供宏观方向约束。<br>
◆ 第二步“看当下”将当前视觉观测与下一子目标对齐，实现细粒度引导。<br>
◆ 第三步“回看”审计整条轨迹，在停止前纠正累积漂移。<br>
◆ 方法无需梯度更新或任务特定微调，可低开销嵌入现有VLN流程。<br>
◆ 在R2R-CE和RxR-CE数据集上取得零样本最优性能，代码已开源。</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03146">Exp2VLA: Enabling Vision-Language-Action for Drone Navigation from Expert Demonstrations</a><p>该论文针对无人机难以实际部署视觉-语言-动作模型的问题，提出专家蒸馏流水线Exp2VLA，将强化学习、遥操作等专家行为转化为训练数据以微调紧凑VLA模型。<br>
◆ 核心方法是将已有控制策略蒸馏为统一的语言引导导航模型，降低系统集成与部署新行为的门槛。<br>
◆ 支持从多种专家来源获取行为数据，无需为每种任务手工设计专用控制模块。<br>
◆ 在多物体场景的sim-to-sim与simulation-in-the-loop实验中，微调模型能处理多样化语义指令。<br>
◆ 模型可泛化到未见过的目标组合，验证了专家策略蒸馏的有效性。<br>
◆ 该框架展示了机电系统从专用控制模块向灵活可复用机器人智能演进的路径。</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2603.19822">HUGE-Bench: A Benchmark for High-Level UAV Vision-Language-Action Tasks</a><p>本文针对现有无人机视觉语言导航基准侧重长程逐步路线描述、难以诊断真实场景中简短高层指令执行的问题，提出HUGE-Bench高层无人机视觉语言动作任务基准，检验智能体能否理解简洁语言并安全执行复杂多阶段轨迹。<br>
◆ 构建4个真实数字孪生场景、8类高层任务和256万米轨迹的大规模基准。<br>
◆ 采用对齐的3D高斯泼溅与网格联合表示，兼顾照片级渲染与可碰撞几何，支持可扩展生成和碰撞感知评估。<br>
◆ 提出面向过程和碰撞感知的指标，评估过程保真度、终端准确性和安全性。<br>
◆ 代表性先进VLA模型实验显示，模型在高层语义完成和安全执行上存在明显差距。<br>
◆ 该基准可作为诊断高层无人机自主能力的重要测试平台。</p></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.01754">Path-level Hindsight Instructions for Semantic Exploration in Vision-Language Navigation</a><p>本文针对视觉语言导航中在线策略探索导致轨迹偏离专家示范、执行视觉流与原始语言指令语义失配的问题，提出Phi-Nav统一在线策略框架，利用事后推理将指令与智能体实际探索路径对齐。<br>
◆ 方法采用三阶段双监督循环：智能体先进行预言机引导的在线策略探索并采样轨迹，同时从专家动作反馈中学习。<br>
◆ 事后说话者模块基于采集的视觉观测合成路径级事后指令，使指令与真实探索路径语义匹配。<br>
◆ 智能体进行第二次模仿学习，将合成的轨迹-指令对作为额外专家示范，把语义无标注的移动转化为密集训练信号。<br>
◆ 在R2R-CE和RxR-CE基准上取得有竞争力的性能，且仅需现有基线所用专家示范的一小部分。<br>
◆ 结果凸显了语义探索在视觉语言导航中的必要性，Phi-Nav为有限数据下训练具身智能体提供了有效方案。</p></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2606.31654">DynFly: Dynamic-Aware Continuous Trajectory Generation for UAV Vision-Language Navigation in Urban Environments</a><p>本文针对现有UAV-VLN方法仅预测离散动作或稀疏路径点、导航意图到可执行飞行动作之间连续过渡建模薄弱的问题，提出DynFly动态感知连续轨迹生成框架，以连接高层导航推理与可执行无人机运动。<br>
◆ 设计轻量轨迹生成层，用B样条控制点空间表示专家轨迹，并通过Spline-DiT生成器结合流匹配学习条件轨迹生成。<br>
◆ 引入面向无人机的动态感知监督，覆盖位置、有限差分速度、有限差分加速度、航向一致性和局部目标对齐，使生成轨迹更符合无人机运动特性。<br>
◆ 该框架可与现有UAV-VLN框架集成，同时保留其原有视觉语言推理流程。<br>
◆ 在OpenUAV基准的Test Unseen Full划分上，相比最强基线提升4.69 NDTW、2.40 SDTW、2.14 SR点和4.87 OSR点，并降低NE 4.51米。<br>
◆ 实验表明DynFly同时提升了导航性能与轨迹质量。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2604.16993">Rule-VLN: Bridging Perception and Compliance via Semantic Reasoning and Geometric Rectification</a><p>论文针对现有视觉语言导航智能体过度追求几何可达性而忽视语义规则的问题，提出Rule-VLN基准与语义导航修正模块SNRM。<br>
◆ 构建首个大规模城市规则合规导航基准Rule-VLN，覆盖2.9万节点环境，将177类监管规则注入8000个受限节点，设四级课程挑战细粒度视觉与行为约束。<br>
◆ 提出通用零样本模块SNRM，为预训练智能体赋予安全意识，无需额外训练即可部署。<br>
◆ SNRM融合由粗到细的视觉感知VLM框架与认知心智地图，实现动态绕行规划。<br>
◆ 实验表明Rule-VLN对当前最先进模型构成严峻挑战，而SNRM显著恢复导航能力，将CVR降低19.26%，TC提升5.97%。</p></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30367">FutureNav: Unified World-Action Modeling for Vision-and-Language Navigation</a><p>本文针对视觉语言导航中智能体缺乏显式世界状态建模与未来演化预测的问题，提出基于视觉语言模型的统一世界-动作建模框架FutureNav，联合编码文本、视觉与空间特征并输入大语言模型进行联合优化。<br>
◆ 设计四个协同优化目标：动作策略目标用于导航动作预测，逆动力学与正动力学目标用于建模状态转移，未来生成目标用于预测未来空间状态。<br>
◆ 该统一架构在显式建模世界的同时增强了动作预测能力，且不牺牲推理速度。<br>
◆ 仅用4B规模骨干网络，FutureNav在多个VLN基准上达到最先进性能，显著超越先前VLN方法。<br>
◆ 工作为面向VLN的未来世界-动作模型开辟了道路，作者将开源代码与模型以支持后续研究。</p></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30151">AERIS: Aerial-Edge Role-Driven Intelligence at Runtime via Orchestrated Language-Model Swarm</a><p>论文针对无人机等空中平台在心跳约束调度和有限算力下难以实际部署大语言模型的问题，提出AERIS边缘部署框架，将专用小语言模型与轻量感知控制模块组织为运行时可实例化的角色并动态重绑定。<br>
◆ 通过角色化组织与运行时动态重绑定，在资源变化时把智能能力推向边缘端。<br>
◆ 提出注意力子目标对齐机制，通过在消息中标注当前活跃指令步骤实现长程指令分解，逐步逼近长期目标。<br>
◆ 在高保真无人机视觉语言导航基准上验证，心跳定时执行机制下低频规划器与高频控制器维持稳定的感知-决策-控制闭环，支持实时闭环运行。<br>
◆ 通过两项真实世界实验（规划与快速响应）进一步验证可部署性，并提供演示视频。</p></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2512.10310">Efficient-VLN: A Simple yet Strong Baseline for Efficient Vision-Language Navigation</a><p>本文针对多模态大模型视觉语言导航中推理延迟高、训练动作泄漏和自纠正数据采集探索次优等问题，提出高效鲁棒的基线Efficient-VLN，通过三项简单有效的机制系统解决。<br>
◆ 推理阶段采用KV缓存复用与连续RoPE，每步仅处理新观测帧，实现实时推理。<br>
◆ 训练阶段提出带动作隔离掩码的打包训练，在加速吞吐的同时防止动作泄漏，缩小训练与推理差距。<br>
◆ 数据采集阶段采用自适应DAgger动态平衡自主探索与专家引导，在不增加计算成本下提升纠错能力。<br>
◆ 实验在R2R-CE和RxR-CE基准分别达到73.2%和75.6%成功率，显著推进最先进水平。<br>
◆ 相比此前最先进的StreamVLN降低28%延迟，为流式MLLM导航建立新范式。</p></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2603.05377">OpenFrontier: General Navigation with Visual-Language Grounded Frontiers</a><p>论文针对开放世界导航中传统方法依赖稠密三维重建与手工目标度量、现有视觉语言导航与视觉语言动作模型又需交互训练或任务微调的问题，提出将导航建模为稀疏子目标识别与到达问题，并以视觉前沿作为语义锚点的OpenFrontier框架。<br>
◆ 核心洞察是为高层语义先验提供视觉锚定目标，即可实现高效的目标条件导航。<br>
◆ 方法上选取视觉前沿作为语义锚点，无需任务特定训练或微调，可无缝集成多种视觉语言先验模型。<br>
◆ 系统设计轻量，不需要稠密三维语义建图、任务特定策略训练或模型微调。<br>
◆ 在多个导航基准上验证，展现出强零样本性能。<br>
◆ 在移动机器人上实现有效真实世界部署。</p></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.28397">CLOSER-VLN: Closed-Loop Self-Verified Retrieval-Augmented Reasoning for Aerial Vision-Language Navigation</a><p>本文针对空中视觉语言导航中开环决策易导致误差累积和目标丢失的问题，提出免训练策略的闭环自验证检索增强推理方法CLOSER及CLOSER-VLN框架。<br>
◆ 方法核心是执行动作前依次进行动作推理、可靠性验证、定向检索和动作纠正的闭环流程。<br>
◆ 设计分层推理器基于可用信息生成候选动作，实现候选动作的初步生成。<br>
◆ 构建多维动作验证器评估推理器所生成动作的可靠性，判断是否需要纠正。<br>
◆ 提出验证触发的多模态检索器，仅在验证失败时从记忆库检索定向示例进行动作纠正。<br>
◆ 在CityNav基准测试中，CLOSER-VLN在test-unseen划分上取得32.01%的成功率和21.28%的SPL，验证了闭环推理的有效性。</p></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2604.17473">Dual-Anchoring: Addressing State Drift in Vision-Language Navigation</a><p>本文针对视觉语言导航中长场景下的状态漂移问题，提出双锚定框架，通过显式锚定指令进度与历史表征来提升导航性能。<br>
◆ 将状态漂移归因于两类认知缺陷：进度漂移（无法区分已完成与剩余子目标）和记忆漂移（历史表征退化导致丢失已访问地标）。<br>
◆ 提出指令进度锚定，监督智能体生成结构化文本标记，明确划分已完成与剩余子目标，以缓解进度漂移。<br>
◆ 提出记忆地标锚定，利用以地标为中心的世界模型回溯预测SAM提取的物体中心嵌入，迫使智能体显式验证过往观测并保留地标表征。<br>
◆ 构建了两个数据集：360万条含显式进度描述的样本和93.7万条用于回溯验证的接地地标数据。<br>
◆ 仿真与真实环境实验表明，该方法成功率提升15.2%，长时程轨迹上提升达24.7%。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20479">GroundControl: Anticipating Navigation Failures in Vision-Language Agents via Trajectory-Consistent Uncertainty Estimates</a><p>论文针对视觉语言导航智能体执行中可预测的轨迹级失败（如振荡、停滞、低效绕路），提出轨迹一致的不确定性估计器GroundControl，通过建模偏离目标导向距离动态来预判失败。<br>
◆ 用恒速卡尔曼滤波建模距离到目标的演化，结合归一化新息统计与进度、单调性、路径效率、振荡等互补轨迹特征。<br>
◆ 不确定性分数反映导航行为的几何与时间不一致性，而非局部动作熵或瞬时预测分散度。<br>
◆ 提出选择性风险—覆盖率导航（SRCN）协议，用风险—覆盖率曲线及AURC/E-AURC独立于任务成功率评估不确定性质量。<br>
◆ 在五个EB-Navigation划分（N=300回合）上，基于成功的选择性风险下达到近Oracle排序，GPT-4o的加权平均E-AURC_SR为0.0024，显著优于熵、共形和启发式基线。<br>
◆ 在基于SPL的选择性评估中，跨模型和划分均取得最低AURC与E-AURC，表明该信号可解释且鲁棒地预判导航失败。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20045">See-and-Reach: Precise Vision-Language Navigation for UAVs within the Field of View</a> · <a href="https://github.com/xuefanfu/3DG-VLN">代码</a><p>本文针对无人机视觉语言导航中长程搜索与末端到达耦合评估、难以单独检验目标进入视野后精确到达能力的问题，提出目标可见导航任务UAV-VLN-FOV及3DG-VLN框架。<br>
◆ 提出UAV-VLN-FOV任务，将“看见并到达”阶段单独隔离，实现对末端到达能力的诊断性评估。<br>
◆ 3DG-VLN采用动态3D方向线索引导的航点预测，自适应处理高分辨率前视与下视观测以保留细粒度视觉与几何细节。<br>
◆ 在闭环导航中在线更新目标相对方向，保持空间对齐并减少累积方向漂移。<br>
◆ 构建含2717条轨迹的高分辨率基准，提供目标导向高层指令、前视与下视自我中心观测及连续3D航点标注。<br>
◆ 实验显示3DG-VLN成功率较竞争基线提升13.82%，真实场景试验验证了其实用潜力。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.19948">Advancing DialNav through Automatic Embodied Dialog Augmentation</a><p>本文针对DialNav框架训练数据稀缺（仅2K回合）导致性能受限的问题，提出自动生成流水线并构建大规模RAINbow数据集（238K回合）以提升具身导航中的对话-执行能力。<br>
◆ 提出自动生成流水线，将现有VLN数据集转换为多轮对话，低成本高质量地构建了238K回合的RAINbow训练数据集。<br>
◆ 引入双策略训练方案，使导航训练与动态对话-导航循环相对齐，提升模型在交互过程中的一致性。<br>
◆ 设计利用VLN知识的定位模型，作为互补增强模块进一步释放数据潜力。<br>
◆ 模型在Val Seen上成功率达58.24（提升89%），在Val Unseen上达29.05（提升100%），显著超越基线并刷新最优结果。</p></td></tr>
<tr><td>2026.06.13</td><td><a href="https://arxiv.org/pdf/2602.00222">MapDream: Task-Driven Map Learning for Vision-Language Navigation</a><p>本文针对视觉语言导航中现有地图多依赖手工构建、与导航策略脱节的问题，提出MapDream框架，将地图构建建模为自回归鸟瞰图图像合成，实现任务驱动的地图学习。<br>
◆ 核心思想是地图应由导航目标直接塑造的可学习表示，而非详尽的场景重建，只保留导航关键的可供性信息。<br>
◆ 方法上提出地图在环框架，联合学习地图生成与动作预测，将环境上下文蒸馏为紧凑的三通道BEV地图。<br>
◆ 采用监督预训练初始化可靠的“地图到控制”接口，并利用自回归设计支持端到端联合优化与强化学习微调。<br>
◆ 在R2R-CE和RxR-CE基准上取得单目设置下的最先进性能，验证了任务驱动生成式地图学习的有效性。</p></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.08992">SpaceVLN: A Zero-Shot Vision-and-Language Navigation Agent with Online Spatial Cognitive Memory and Reasoning</a><p>本文针对连续环境视觉语言导航中智能体忽视空间结构、仅依赖局部视觉与线性历史推理的问题，提出SpaceVLN零样本导航智能体，以空间认知记忆与任务引导空间推理为核心方法。<br>
◆ 方法上构建分阶段闭环框架，围绕可验证的空间—地标阶段组织规划与执行，将探索区域逐步抽象为空间路点并动态维护子任务地标证据，形成分层空间认知记忆。<br>
◆ 提出空间思维链（Spatial-CoT），融合任务进度推理与空间感知、分析和预测，实现任务引导的空间推理。<br>
◆ 该统一阶段接口使SpaceVLN在无需任务特定策略训练的情况下，同时支持视觉语言导航与物体目标导航。<br>
◆ 在R2R-CE、RxR-CE、GN-Bench和HM3D-OVON上均取得最先进的零样本性能，并通过真实机器人部署验证了实用性。</p></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.01205">ImagineUAV: Aerial Vision-Language Navigation via World-Action Modeling and Kinodynamic Planning</a><p>针对无人机视觉语言导航中VLA模型因几何不一致和动力学失配导致的脆弱性问题，论文提出ImagineUAV，一个基于级联世界-动作建模的想象驱动框架。<br>
◆ 核心方法是用潜在视频扩散模型生成指令条件下的未来观测，显式想象环境演化，再由动作提取器从中推断6-DoF运动，替代直接回归。<br>
◆ 引入运动动力学规划器将估计运动细化为无碰撞轨迹，弥补几何与动力学不一致。<br>
◆ 采用步蒸馏推理流水线保证实时执行。<br>
◆ 模型仅1.3B参数，在基准测试和真实飞行中均优于现有VLN和VLA基线，验证了想象驱动空中导航的实用性。</p></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2508.13446">CAST: Counterfactual Labels Improve Instruction Following in Vision-Language-Action Models</a><p>论文针对现有视觉-语言-动作模型难以遵循细粒度指令的问题，提出利用视觉-语言模型为已有机器人数据集生成反事实标签以增强语言锚定多样性的方法。<br>
◆ 核心创新是无需额外数据采集，通过反事实重标注扩充现有数据集，提升相似观测下细粒度任务的语言多样性与语义粒度。<br>
◆ 方法利用视觉-语言模型自动生成反事实标签，为相同或相似观测构造不同语言指令，强化模型对指令语义的区分能力。<br>
◆ 在三种室内外环境的视觉-语言导航实验中，反事实重标注显著提升指令遵循能力，成功率相较未增强数据训练的VLA翻倍。<br>
◆ 在操作类VLA任务中，该方法在含干扰物场景下同样带来性能提升，验证了跨任务类型的通用性。<br>
◆ 整体上，该方法在不增加机器人数据采集成本的前提下超越了现有最先进方法，为提升VLA指令遵循提供了有效且可扩展的路径。</p></td></tr>
<tr><td>2026.06.07</td><td><a href="https://arxiv.org/pdf/2605.10376">SleepWalk: A Three-Tier Benchmark for Stress-Testing Instruction-Guided Vision-Language Navigation</a><p>本文针对视觉语言模型能否将语言可靠地落地为三维环境中空间连贯且可执行的动作这一问题，提出了SleepWalk基准，通过文本生成并筛选可导航的单场景3D世界来评估指令引导的轨迹预测。<br>
◆ 与以往跨房间长程探索的导航基准不同，SleepWalk聚焦局部、以交互为中心的具身推理，要求模型根据渲染视觉观测和自然语言指令预测既尊重场景几何、避免碰撞又终止于可交互位置的轨迹。<br>
◆ 基准覆盖多样室内外环境，并按空间与时间难度将任务分为三个层级，以细粒度分析组合复杂度上升时的语言落地能力。<br>
◆ 采用标准化的逐点评判评估协议，在2472个精选3D环境上对三个前沿视觉语言模型进行评测，每个场景配有九条指令。<br>
◆ 结果显示模型在遮挡、交互约束和多步指令下出现系统性空间推理失败，且性能随任务难度升高而下降，说明当前模型仅能部分生成空间连贯、可执行且与意图动作对齐的轨迹。</p></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2605.06317">NavOne: One-Step Global Planning for Vision-Language Navigation on Top-Down Maps</a><p>针对现有视觉语言导航方法因逐步式范式导致误差累积和效率受限、且已有地图方法存在离散瓶颈的问题，本文提出俯视地图视觉语言导航新范式，将导航重构为预建俯视地图上的一步全局路径规划问题，并构建了R2R-TopDown数据集与NavOne统一框架。<br>
◆ 提出Top-Down VLN任务范式，把导航从自中心逐步决策转变为在预建俯视地图上的一次性全局路径规划，并配套构建R2R-TopDown数据集支撑该范式。<br>
◆ 设计NavOne统一框架，通过单次端到端前向传播直接预测多模态地图上的稠密路径概率，避免离散路径提案评分带来的瓶颈。<br>
◆ 提出Top-Down Map Fuser实现多模态地图的联合表征融合，并扩展Attention Residuals以支持空间感知的深度混合。<br>
◆ 实验表明NavOne在地图类VLN方法中达到最先进性能，规划阶段相比现有地图基线提速8倍，相比自中心方法提速80倍，实现高效全局导航。</p></td></tr>
<tr><td>2026.06.05</td><td><a href="https://arxiv.org/pdf/2606.07244">Beyond Waypoints: A Trajectory-Centric Waypointing Paradigm for Vision-Language Navigation</a><p>本文针对VLN-CE中传统三阶段框架因路点预测与底层控制解耦而导致路点不可达及规划控制不一致的问题，提出以轨迹为中心的路点范式Trajectory Waypoint，将每个候选路点锚定在可执行轨迹上。<br>
◆ 设计轨迹路点预测器，采用TSDF引导的扩散策略生成轨迹，使轨迹主动避开障碍物，从根本上保证预测路点的可达性。<br>
◆ 提出轨迹增强导航器，将关联轨迹作为额外信息注入高层规划，实现语义决策与底层执行的严格一致。<br>
◆ 在VLN-CE基准上的大量实验表明，该范式相较基线方法取得了更优性能。</p></td></tr>
<tr><td>2026.06.05</td><td><a href="https://arxiv.org/pdf/2606.06836">Think Like a Pilot: Fine-Grained Long-Horizon UAV Navigation</a><p>论文针对语言引导无人机在长时程语义指令下需输出平滑、物理可行的连续飞控指令，而现有基准多为离散粗动作、VLA任务偏短促原子机动的空白，提出FLIGHT基准与FLIGHT VLA异步架构。<br>
◆ 构建FLIGHT基准，含细粒度VLN与长时程Flow两个子集，融合多阶段指令与密集6-DoF轨迹标注，填补细粒度长时程无人机导航评测缺口。<br>
◆ 提出异步FLIGHT VLA架构，将低频流式领航VLM（负责任务状态推理与规划）与高频扩散动作模型（负责连续控制）解耦，兼顾实时推理与高频精确控制。<br>
◆ 引入显式Pilot Reasoning文本监督，总结当前飞行状态并预判下一子目标，使智能体具备飞行中任务执行状态推理能力。<br>
◆ 闭环评测中，FLIGHT VLA在多阶段完成度、子目标遵循与终端控制上持续超越代表性VLN与VLA基线。<br>
◆ 训练出的流式领航推理VLM还提升了无人机视频推理表现，验证了该设计的有效性。</p></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03682">GN0: Toward a Unified Paradigm for Generation, Evaluation, and Policy Learning in Visual-Language Navigation</a><p>论文针对视觉语言导航中数据匮乏与质量不足制约泛化及长程能力的问题，提出GN0统一范式，覆盖数据生成、仿真评估与策略学习全流程。<br>
◆ 构建GN-Matrix大规模导航数据集，通过多样3D场景与自动化流水线生成高质量导航数据。<br>
◆ 基于3D高斯泼溅引擎开发高保真仿真平台，支持交互漫游与碰撞感知导航。<br>
◆ 提出首个基于BEV并引入动态3DGS虚拟人的GN-Bench基准，用于人机交互评估。<br>
◆ 设计RL驱动的导航基础模型BAE，经监督学习与DAgger暴露于 rollout 状态后打破专家分布局限，支持下游RL探索。<br>
◆ GN-BAE将3DGS渲染的BEV表征作为紧凑记忆，激发视觉语言模型的潜在空间推理能力。<br>
◆ 在GN-Bench与VLN-CE上评估，GN0优于现有最先进VLN方法，形成数据、仿真与学习统一框架。</p></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01565">Hierarchical Semantic-Augmented Navigation: Optimal Transport and Graph-Driven Reasoning for Vision-Language Navigation</a><p>本文针对连续环境视觉语言导航中长程任务场景理解有限、规划效率低和决策框架不稳健的问题，提出分层语义增强导航（HSAN）框架。<br>
◆ 构建动态分层语义场景图，利用视觉语言模型捕获从物体到区域到地带的多层级环境表示，实现精细空间推理。<br>
◆ 提出基于最优传输的拓扑规划器，以Kantorovich对偶为理论基础，在语义相关性与空间可达性之间取得平衡，并具备最优性理论保证。<br>
◆ 设计图感知强化学习策略，实现精确的低层控制，在导航子目标的同时稳健避障。<br>
◆ 融合谱图理论、最优传输与多模态学习，克服了以往静态地图与启发式规划的不足。<br>
◆ 在多个挑战性VLN-CE数据集上取得最先进性能，导航成功率显著提升，并对未见环境展现出良好泛化能力。</p></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2605.30280">Qwen-VLA: Unifying Vision-Language-Action Modeling across Tasks, Environments, and Robot Embodiments</a><p>本文针对具身智能领域模型碎片化、跨任务与环境及机器人形态泛化能力有限的问题，提出统一视觉-语言-动作基础模型Qwen-VLA，通过DiT动作解码器将Qwen视觉语言建模栈扩展至连续动作与轨迹生成。<br>
◆ 采用大规模联合预训练，融合机器人操作轨迹、人类第一视角演示、仿真数据、视觉语言导航数据、轨迹监督及辅助视觉语言数据等多源数据。<br>
◆ 引入具身感知提示条件，用机器人特定文本描述指定当前形态与控制约定，支持多种机器人平台。<br>
◆ 将操作、导航与轨迹预测统一为动作与轨迹预测框架，实现跨形态、跨任务、跨环境的可迁移视觉定位、空间推理与连续动作生成。<br>
◆ 在LIBERO达97.9%、Simpler-WidowX达73.7%、RoboTwin-Easy/Hard达86.1%/87.2%，R2R的OSR为69.0%、RxR的SR为59.6%。<br>
◆ 真实ALOHA实验平均OOD成功率达76.9%，DOMINO动态操作零样本成功率达26.6%，并在场景布局、背景、光照、物体配置与机器人形态变化下展现一致的多任务性能与分布外泛化能力。</p></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31121">TARIC: Memory-Augmented Traversability-Aware Outdoor VLN under Interrupted Semantic Cues</a><p>论文针对户外长距离视觉语言导航中语义线索中断导致智能体退化为回溯、航向振荡或盲目探索的问题，提出统一导航框架TARIC，通过维持可通行性一致的可执行引导来度过长时间无线索阶段。<br>
◆ 方法从可见性门控的目标或探索线索中提取语义方位，并利用实时近场可通行性剖面将其落地为可执行航向，实现目标一致的可通行引导而非仅做拒绝式安全过滤。<br>
◆ 为防绕行期间引导退化，将间歇性2D证据提升为世界对齐的3D线索记忆，并采用不确定性感知读出机制，保证机器人移动中引导持续可达且稳定。<br>
◆ 实验在四足与轮式平台600至1000米路线上评估，仿真成功率比最强基线提升超10个百分点。<br>
◆ 真实世界成功率达40%，最强基线为17.5%，且在长时间无线索区间内鲁棒性显著更高。</p></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2602.02459">TIC-VLA: A Think-in-Control Vision-Language-Action Model for Robot Navigation in Dynamic Environments</a> · <a href="https://ucla-mobility.github.io/TIC-VLA/">代码</a><p>论文针对动态环境中VLA模型因语义推理延迟而假设推理与控制时间对齐的问题，提出TIC-VLA延迟感知框架，显式建模行动生成过程中的延迟语义推理。<br>
◆ 提出延迟语义-控制接口，将延迟的视觉语言语义状态和显式延迟元数据与当前观测共同作为动作生成条件，使策略能补偿异步推理。<br>
◆ 设计延迟一致性训练流程，在模仿学习和在线强化学习中注入推理延迟，使训练与异步部署对齐。<br>
◆ 构建DynaNav仿真套件，用于动态环境中语言引导导航的物理精确、照片级真实感评估。<br>
◆ 仿真和真实机器人实验表明，TIC-VLA在数秒推理延迟下仍保持稳健实时控制，并持续优于先前VLA模型。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28237">POINav: Benchmarking and Enhancing Final-Meters Arrival in Real-World Vision-Language Navigation</a><p>论文针对真实世界POI目标导航中“最后几米”精准到达难题，提出POINav基准与Brain-Action框架以弥合仿真到现实的差距。<br>
◆ 构建POINav-Bench，首个面向真实世界POI目标导航闭环评测的基准，基于3D高斯泼溅重建11个商业区，覆盖126,398平方米、163个POI，并配备可通行性感知标注与参考轨迹。<br>
◆ 提出POINav Brain-Action框架，由Brain模块进行POI grounding推理，引导Action模块预测连续航点以支持真实世界执行。<br>
◆ 构建POINav-Dataset，包含7万组真实世界招牌-入口配对数据，为POI定位提供训练支撑。<br>
◆ 实验表明该框架为提升真实世界POI目标导航精度提供了可行路径。</p></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.27582">Uni-LaViRA: Language-Vision-Robot Actions Translation for Unified Embodied Navigation</a><p>本文针对具身导航中依赖大规模机器人轨迹训练视觉语言动作模型的问题，提出Uni-LaViRA统一智能体架构，通过将导航决策归结为语言-视觉-机器人动作翻译，使预训练多模态大模型无需机器人数据即可零样本完成导航任务。<br>
◆ 核心洞察：导航的语言动作输出语义级方向指令、视觉动作输出像素级视觉目标，二者均落在预训练MLLM的天然输出流形内，因此可由智能体推理而非从机器人数据中学习。<br>
◆ 架构统一性：同一套架构零样本覆盖VLN-CE、ObjectNav、EQA、Aerial-VLN四类任务，并适配轮式、四足、人形及自研无人机四种异构真实机器人。<br>
◆ TODO List Memory机制：每步重写待完成子目标的结构化清单，将未完成项重新送入智能体最近注意力窗口，缓解长程导航中的目标遗忘。<br>
◆ Second Chance Backtrack机制：将机器人回滚至出错前状态，并基于失败子轨迹条件化下一步规划，把单次导航转变为自纠错过程。<br>
◆ 实验结果：零训练条件下在VLN-CE R2R达60.7% SR、RxR达51.3%、HM3D-v2达77.7%、HM3D-OVON达60.0%、MP3D-EQA达54.7%、OpenUAV达40.0%，匹配甚至超越消耗数百万样本与数千GPU小时的近期导航基础模型。</p></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26500">3D Gaussian Map with Open-Set Semantic Grouping for Vision-Language Navigation</a><p>本文针对视觉语言导航中现有场景表示忽视复杂三维几何与丰富语义、难以泛化到未见环境的问题，提出一种以可微三维高斯集合表示环境的三维高斯地图及相应导航策略。<br>
◆ 在线构建自我中心场景地图：从稀疏伪激光雷达点云初始化三维高斯，为场景理解提供几何先验。<br>
◆ 提出开放集语义分组操作，按物体实例或开放世界中的stuff类别对高斯进行分组，形成统一的三维高斯地图。<br>
◆ 设计多层级动作预测策略，融合多粒度空间-语义线索辅助智能体决策。<br>
◆ 在R2R、R4R和REVERIE三个公开基准上的大量实验验证了方法的有效性。</p></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2606.00095">Bridging the 2D-3D Gap: A Hierarchical Semantic-Geometric Map for Vision Language Navigation</a> · <a href="https://github.com/Teacher-Tom/HSGM_public">代码</a><p>针对视觉语言导航中VLM擅长2D理解但缺乏3D空间推理与动作因果建模的语义-几何鸿沟，本文提出分层语义-几何地图HSGM，将3D几何信息转化为VLM可理解的结构化表示。<br>
◆ HSGM采用多通道俯视地图，分几何层（可通行区域与障碍）、语义层（物体及其关系）和决策层（高层任务推理与目标选择）三级组织。<br>
◆ 导航中VLM作为高层语义规划器，依据HSGM空间布局选择几何有效路点，底层由经典路径规划算法执行无碰撞移动，实现语义推理与动作执行解耦。<br>
◆ 将复杂指令分解为子任务，缓解长程导航中的进度遗忘与幻觉问题。<br>
◆ 在R2R-CE和RxR-CE基准上，零样本框架达到最先进性能，甚至优于部分监督方法。</p></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25646">G-DRAGON: Geospatial Reasoning and Dynamic Planning for Retrieval-Augmented Outdoor Navigation</a><p>本文提出了G-DRAGON框架，这是一种用于户外开放世界导航的检索增强系统，有效解决了长距离全局规划与精细最后一公里探索的双重挑战。<br>
◆提出了基于轻量级大语言模型的生成式检索方法，将自然语言指令映射到本地OSM实体，避免了云端大模型的事实幻觉并生成准确的全局坐标。<br>
◆设计了高级规划模块，成功将全局拓扑路线与SLAM系统桥接，把地理空间路径点投影到机器人的可导航坐标系中。<br>
◆针对最后一公里探索，结合前沿探索与开放集语义体素建图技术，实现了对开放词汇目标的精准定位。<br>
实验证明该框架在仿真中超越了现有基线，并在真实世界无人地面车辆上成功完成了长达500米的行人搜索任务。</p></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23257">Turning Adaptation into Assets: Cross-Domain Bridging for Online Vision-Language Navigation</a><p>针对视觉语言导航在非平稳环境下的测试时适配易发生灾难性遗忘与负迁移的问题，本文提出IDEA框架，将在线适配转化为可累积、可组合的知识资产。<br>
◆ 方法核心是引入经Fisher引导加权方案优化的软提示，以捕获可迁移知识，并为其附加域坐标形成动态资产库。<br>
◆ 基于该资产库，IDEA通过将目标域投影到历史知识的凸包上构建跨域桥梁，实现历史知识的复用与组合。<br>
◆ 资产库的演化支撑桥梁构建，而桥梁又为资产优化提供更优初始化，二者形成互补闭环，缓解遗忘与负迁移。<br>
◆ 在REVERIE、R2R和R2R-CE三个基准上，IDEA一致优于现有方法，验证了其有效性。<br>
◆ 实验结果展示了通过资产共享实现免训练适配的能力，将适配过程从孤立的临时更新转变为持续的资产积累。</p></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22816">AwareVLN: Reasoning with Self-awareness for Vision-Language Navigation</a> · <a href="https://gwxuan.github.io/AwareVLN/">代码</a><p>本文针对现有视觉语言导航方法缺乏对智能体、指令与场景关系显式可解释理解的问题，提出AwareVLN框架，以全端到端、数据驱动的方式为导航模型装备自感知推理机制。<br>
◆ 核心创新之一是结构化推理模块，能够培养智能体的空间自感知和任务导向自感知能力，使其理解自身状态与任务进度。<br>
◆ 核心创新之二是带进度划分的自动数据引擎，为自感知推理机制提供有效训练支持，无需额外3D传感器或启发式规划。<br>
◆ 方法在保持大规模视觉语言预训练兼容性的同时，实现了可解释的推理过程，弥合了端到端VLM推理与显式场景地图规划之间的差距。<br>
◆ 在Habitat模拟器的多个数据集上开展大量实验，结果表明AwareVLN显著优于此前最先进的视觉语言导航方法。</p></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22036">GA-VLN: Geometry-Aware BEV Representation for Efficient Vision-Language Navigation</a><p>本文针对现有视觉语言导航方法依赖密集RGB视频导致令牌冗余、计算开销大且缺乏显式空间结构的问题，提出几何感知BEV表示GA-BEV及导航框架GA-VLN。<br>
◆ 方法核心是将RGB-D输入的视觉特征投影到三维空间并聚合为以智能体为中心的BEV空间地图，在保持几何一致性的同时减少令牌冗余。<br>
◆ 进一步引入预训练3D基础模型的特征注入BEV空间，补充从大规模三维重建任务中学到的隐式结构先验。<br>
◆ 显式深度投影与隐式学习先验互补，形成紧凑但空间表达力强的多模态特征表示，提升导航效率与性能。<br>
◆ 实验表明该方法仅使用导航数据即达到最先进结果，无需DAgger增强或混合VQA训练，验证了框架的鲁棒性与数据效率。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.17776">CosFly-Track: A Large-Scale Multi-Modal Dataset for UAV Visual Tracking via Multi-Constraint Trajectory Optimization</a><p>本文针对无人机视觉跟踪缺乏专用训练数据的问题，提出CosFlyTrack大规模多模态数据集及可扩展生成管线。<br>
◆ 数据集包含约12000条专家与扰动无人机轨迹，源自6000条行人路径，共240万时间步（约334小时）。<br>
◆ 提供七个对齐数据通道：RGB、度量深度、语义分割、六自由度无人机位姿、带可见性标志的目标状态、中英双语指令及轨迹对元数据。<br>
◆ 提出MuCO多约束优化器，在连续三维空间中直接规划，利用BVH加速碰撞与可见性查询，联合约束目标可见性、视角质量、避障、平滑性与运动学可行性。<br>
◆ 避免网格规划器的离散化伪影与后处理平滑问题，生成高质量专家轨迹。<br>
◆ 在七个视觉语言模型上微调，跟踪性能达78.3%至95.6% SR@1米，较零样本基线提升53至69个百分点。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19634">P2DNav: Panorama-to-Downview Reasoning for Zero-shot Vision-and-Language Navigation</a><p>本文针对零样本视觉语言导航中现有方法依赖路径点预测模块、高层方向推理与细粒度局部定位纠缠导致决策易错不稳定的问题，提出分层框架P2DNav。<br>
◆ 核心创新是全景到俯视图（P2D）两阶段决策：先在全景图中选择与指令相关的方向，再在该方向的俯视RGB观测中预测像素级目标点，实现方向推理与局部定位的解耦。<br>
◆ 提出滑动窗口对话记忆（SDM），将导航历史组织为多轮对话上下文并保留近期视觉观测，支持长程导航。<br>
◆ 设计反思重定向机制（RRM），根据俯视观测评估局部定位可靠性，必要时返回全景方向选择阶段进行反思性重定向。<br>
◆ 在R2R-CE基准上，相比SOTA零样本路径点方法和无路径点方法，成功率分别提升146.6%和58.9%，验证了P2D、SDM和RRM的有效性。</p></td></tr>
<tr><td>2026.05.17</td><td><a href="https://arxiv.org/pdf/2604.21363">A Deployable Embodied Vision-Language Navigation System with Hierarchical Cognition and Context-Aware Exploration</a> · <a href="https://github.com/xukuanHIT/HiCo-Nav">代码</a><p>论文针对具身视觉语言导航在真实机器人平台上推理能力与部署效率难以兼顾的问题，提出一种可部署的分层认知与上下文感知探索系统。<br>
◆ 系统将导航分解为快速感知-动作层与深度推理层，二者以不同时间尺度异步运行，并通过共享记忆层高效交互。<br>
◆ 为支持长时程推理，方法增量构建紧凑记忆图，并逐步将分解后的子图输入视觉语言模型进行推理。<br>
◆ 将探索问题建模为加权旅行修理工问题，联合考虑推理结果与候选区域的空间分布来指导探索。<br>
◆ 在仿真和真实环境中均取得优于现有视觉语言导航方法的导航成功率与效率，同时在资源受限硬件上保持实时性能。<br>
◆ 系统代码与真实世界实验已开源，体现了面向实际部署的可行性与工程价值。</p></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2605.16899">LASAR: Towards Spatio-temporal Reasoning with Latent Cognitive Map</a><p>论文针对具身智能体是否真正构建空间内部模型而非仅模仿专家轨迹的问题，提出LASAR架构与ST-CRL对比学习目标，通过双记忆系统与时空上下文表征学习迫使智能体编码细粒度空间关系。<br>
◆ 提出LASAR架构，采用双记忆系统同时维护情节经验与语义认知地图，使智能体能从长程碎片化经验中形成内部空间模型。<br>
◆ 设计ST-CRL对比学习目标，利用仿真中标注的时空上下文生成认知查询，构建样本对进行对比训练，从经验中形成认知地图。<br>
◆ 在VLN-CE和VSI-Bench基准的零样本泛化上取得2%-3.5%的提升。<br>
◆ 实验证明所构建的认知地图具有较高的自一致性，验证了智能体确实形成连贯的空间内部表征。</p></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2603.16947">LightZeroNav: Zero-Shot Vision Language Navigation in Continuous Environments Based on Lightweight VLMs</a><p>本文针对轻量级视觉语言模型在连续环境零样本视觉语言导航中推理能力有限、长程导航不可靠的问题，提出LightZeroNav方法，仅依赖RGB观测和Qwen3-VL-8B轻量骨干网络实现零样本导航。<br>
◆ 针对多源输入信息冗余问题，设计了轻量化的输入处理机制以减少冗余信息干扰。<br>
◆ 针对噪声文本记忆导致的进度估计不准确问题，改进了进度估计方式以提升长程导航的可靠性。<br>
◆ 针对动作执行与阶段转换任务纠缠问题，将二者解耦以降低轻量模型的任务负担。<br>
◆ 无需任务特定训练、图搜索或路点预测器，仅用RGB观测和8B参数开源模型即达到与GPT-4o（约200B参数）相当的竞争力表现。<br>
◆ 实验验证了该方法在零样本VLN-CE任务中的有效性，展示了轻量VLM在该场景下的应用潜力。</p></td></tr>
<tr><td>2026.05.15</td><td><a href="https://arxiv.org/pdf/2601.03707">AirNav: A Large-Scale UAV Vision-and-Language Navigation Dataset with Natural and Diverse Instructions</a><p>针对现有无人机视觉语言导航基准难以同时提供真实航拍场景、自然过程级指令和足够规模的问题，本文提出基于真实城市航拍数据构建的大规模基准AirNav，并配套提出导航模型AirVLN-R1。<br>
◆ 通过人类与大模型协作的流程，结合10种用户画像生成自然且多样的导航指令，构建了包含13.7万条导航样本的大规模数据集。<br>
◆ 在统一指标和开源实现下，系统评测了从传统模型到多模态大语言模型的代表性方法，提供了全面的基准对比。<br>
◆ 提出AirVLN-R1模型，通过监督微调与强化微调两阶段训练，在test-unseen划分上取得51.82%的成功率，达到当前最优性能。<br>
◆ 在实体无人机平台上开展了真实世界实验，初步验证了仿真到现实的迁移可行性。<br>
◆ 数据集与代码已公开，为无人机视觉语言导航研究提供了可复现的基准支持。</p></td></tr>
<tr><td>2026.05.15</td><td><a href="https://arxiv.org/pdf/2506.14009">GRaD-Nav++: Vision-Language Model Enabled Visual Drone Navigation with Gaussian Radiance Fields and Differentiable Dynamics</a><p>本文针对无人机在非结构化环境中实时理解并执行自然语言指令的难题，提出轻量级全机载视觉-语言-动作框架GRaD-Nav++，通过3D高斯泼溅光真实模拟器与可微强化学习训练底层控制策略。<br>
◆ 核心创新是采用混合专家（MoE）动作头，自适应分配计算以提升泛化能力并缓解遗忘。<br>
◆ 框架完全机载运行，不依赖外部基础设施，可实时跟随自然语言命令。<br>
◆ 多任务泛化实验中，仿真环境训练任务成功率达83%、未见任务75%，真机部署分别为67%和50%。<br>
◆ 多环境适配实验中，跨多种仿真环境平均成功率81%，跨真实场景平均成功率67%。<br>
◆ 结果确立了全机载VLA飞行的新基准，证明紧凑高效模型可实现可靠的语言引导导航。</p></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.14801">Exploring Bottlenecks in VLM-LLM Navigation: How 3D Scene Understanding Capability Impacts Zero-Shot VLN</a><p>本文针对零样本视觉语言导航中3D感知模型追求像素级精度与具身导航实时计算限制之间的核心矛盾，通过量化3D场景理解能力对导航性能的实际影响来揭示系统瓶颈。<br>
◆ 基于典型VLM-LLM框架，为慢速LLM规划器（依赖拓扑映射语义）和快速反应导航器（利用空间坐标与边界框执行决策）两个核心子系统分别提出统计成功率上限。<br>
◆ 使用当前最先进的3D场景理解模型进行评测，验证了所提出的成功率上限。<br>
◆ 实验揭示了感知饱和现象，即感知精度超过一定阈值后，导航成功率的提升出现边际递减。<br>
◆ 研究表明面向VLN的3D场景理解应放弃严格的像素级精度，转而优先关注导航相关的核心词汇和准确的边界框比例。</p></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13328">What Limits Vision-and-Language Navigation ?</a> · <a href="https://yunheng-wang.github.io/stereonav-public.github.io">代码</a><p>该论文针对视觉语言导航（VLN）智能体从仿真到真实部署时因感知不稳定和指令欠明确导致的性能退化问题，提出StereoNav视觉-语言-动作框架。<br>
◆ 核心观点：性能瓶颈在于缺乏鲁棒的空间定位与跨域先验，而非模型规模或数据量不足。<br>
◆ 创新点一：引入目标-位置先验作为持久桥梁，提供跨域不变的稳定视觉引导，在指令模糊时仍能有效定位。<br>
◆ 创新点二：利用立体视觉构建语义与几何的统一表示，通过增强深度感知来缓解运动模糊和光照变化等视觉干扰。<br>
◆ 实验在R2R-CE和RxR-CE上取得最先进的自身视角RGB性能，SR/SPL分别达81.1%/68.3%和67.5%/52.0%，且参数量和训练数据显著少于扩展式方法。<br>
◆ 真实机器人部署验证StereoNav在复杂非结构化环境中大幅提升导航可靠性。</p></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13321">HCSG: Human-Centric Semantic-Geometric Reasoning for Vision-Language Navigation</a> · <a href="https://haoxuanxu1024.github.io/HCSG/">代码</a><p>本文提出 HCSG，首个面向视觉‑语言导航的人类中心框架，旨在动态室内环境中实现安全、社交智能的导航。<br>
◆ 统一的人类理解模块融合几何预测与基于视觉‑语言模型的语义解释。<br>
◆ 将语义‑几何融合表示嵌入拓扑地图，实现指令条件的规划。<br>
◆ 引入社交距离损失约束，确保交互距离符合社会规范。<br>
◆ 在 HA‑VLNCE 基准上实现成功率提升 14%、碰撞率降低 34% 的显著改进。</p></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2508.07642">Breaking Down and Building Up: Mixture of Skill-Based Vision-and-Language Navigation Agents</a><p>本文针对视觉语言导航在复杂时空推理和未见场景中泛化能力不足的问题，提出模块化框架SkillNav，将技能结构化推理引入Transformer导航智能体。<br>
◆ 方法将导航任务分解为可解释的原子技能（如垂直移动、区域识别、停止暂停），每个技能由专门的子智能体负责处理。<br>
◆ 构建合成数据流水线，自动生成多样且语言自然的技能特定指令-轨迹对，无需人工标注即可支持针对性技能训练。<br>
◆ 提出无需训练的基于视觉语言模型的路由器，通过将子目标与视觉观察和历史动作对齐，在每个时间步动态选择最合适的智能体。<br>
◆ 在常用基准上取得有竞争力的结果，并在GSA-R2R基准（含新颖指令风格和未见环境）上实现了最先进的泛化性能。</p></td></tr>
<tr><td>2026.05.10</td><td><a href="https://arxiv.org/pdf/2605.09441">Beyond Isolation: A Unified Benchmark for General-Purpose Navigation</a><p>针对现有具身导航评测协议碎片化、孤立考察单一技能且局限于特定机器人形态的问题，本文提出OmniNavBench，一个面向跨技能协调与跨形态泛化的统一导航基准。<br>
◆ 提出复合指令范式，在单回合内交错编排点导航、视觉语言导航、物体导航、社交导航、人类跟随与具身问答六类子任务，迫使智能体在探索、交互与社交合规间连续切换。<br>
◆ 构建跨形态仿真平台，支持人形、四足与轮式机器人的泛化测试，提供模块化传感器接口，并整合170个融合合成资产与真实扫描的环境。<br>
◆ 摒弃最短路径式示教，通过人工遥操作采集1779条专家轨迹，捕捉探索性扫视与预判性避障等行为细节，提升示范质量。<br>
◆ 实验表明，现有宣称统一设计的方法仍难以应对复合交错导航任务，暴露出当前能力与真实部署需求之间的关键差距，确立了该基准作为下一代通用导航智能体测试平台的价值。</p></td></tr>
<tr><td>2026.05.09</td><td><a href="https://arxiv.org/pdf/2605.09053">LCGNav: Local Candidate-Aware Geometric Enhancement for General Topological Planning in Vision-Language Navigation</a> · <a href="https://github.com/shannanshouyin/LCGNav">代码</a><p>针对在线拓扑VLN中局部深度信息冗余及拓扑图增长导致前沿候选关注减弱的问题，本文提出模块化局部几何增强框架LCGNav。<br>
◆ 将候选深度视图显式转换为3D点云，并基于智能体可达范围进行物理截断，实现更紧凑的局部几何建模。<br>
◆ 引入保维局部融合策略与瞬态状态退化机制，仅对当前相关幽灵节点施加几何增强，且不改变原规划器接口。<br>
◆ 在R2R-CE和RxR-CE上验证LCGNav可作为跨架构增强模块，以低额外训练成本持续提升多种在线拓扑基线的关键指标。<br>
◆ 与ETP-R1集成后，在R2R-CE和RxR-CE的val-unseen划分上取得对比在线拓扑方法中的最佳性能。</p></td></tr>
<tr><td>2026.05.09</td><td><a href="https://arxiv.org/pdf/2502.13451">MapNav: A Novel Memory Representation via Annotated Semantic Maps for Vision-and-Language Navigation</a><p>针对传统视觉语言导航方法依赖历史观测导致存储与计算开销大的问题，本文提出MapNav，一种以标注语义地图替代历史帧的新型端到端导航模型。<br>
◆ MapNav在每个回合开始时构建自上而下的语义地图，并在每个时间步更新，实现精确物体映射与结构化导航信息组织。<br>
◆ 通过为关键区域添加显式文本标签，将抽象语义转化为清晰的导航线索，生成标注语义地图（ASM）作为智能体输入。<br>
◆ 利用视觉语言模型（VLM）强大的端到端能力赋能导航决策，形成完整的导航框架。<br>
◆ 在仿真和真实环境中均取得最先进（SOTA）性能，验证了方法的有效性。<br>
◆ 将开源ASM生成代码与数据集，为导航领域提供新的记忆表示方法与可复现资源。</p></td></tr>
<tr><td>2026.05.07</td><td><a href="https://arxiv.org/pdf/2602.11183">Mitigating Error Accumulation in Continuous Navigation via Memory-Augmented Kalman Filtering</a><p>本文针对无人机连续视觉语言导航中步进式航位推算导致误差累积与状态漂移的问题，提出将序列预测建模为递归贝叶斯状态估计的NeuroKalman框架。<br>
◆ 将导航解耦为先验预测与似然校正两个互补过程，前者基于运动动力学，后者利用历史观测进行误差修正。<br>
◆ 数学上将测量似然核密度估计与基于注意力的检索机制相关联，使系统能借助检索到的历史锚点校正潜在表示而无需梯度更新。<br>
◆ 在TravelUAV基准上的实验表明，仅用10%训练数据微调即显著超越强基线，并有效抑制漂移累积。</p></td></tr>
<tr><td>2026.05.02</td><td><a href="https://arxiv.org/pdf/2605.01477">Action Agent: Agentic Video Generation Meets Flow-Constrained Diffusion</a><p>本文针对多形态机器人语言引导导航中轨迹想象与执行耦合的问题，提出Action Agent两阶段框架，将智能体式导航视频生成与流约束扩散控制相结合。<br>
◆ 第一阶段由LLM作为编排模块，选择视频扩散模型并通过迭代验证优化提示、积累跨任务记忆，从语言和图像输入生成物理合理的第一人称导航视频，将50个导航任务的成功率从单次生成的35%提升至86%。<br>
◆ 第二阶段提出FlowDiT（流约束扩散Transformer），将优化后的目标视频与语言指令通过动作空间去噪扩散转化为连续速度指令，融合DINOv2视觉特征、学习到的光流自运动表征和CLIP语言嵌入以实现语义停止。<br>
◆ 模型在RECON户外导航数据集上预训练，并在Isaac Sim采集的203条Unitree G1人形机器人片段上微调以校准速度动力学。<br>
◆ 单个43M参数检查点实现仿真中73.2%导航成功率和真实Unitree G1在未见室内环境下64.7%任务完成率（开环执行），运行频率达40至47 Hz。<br>
◆ 在Unitree G1人形机器人（真实硬件）、无人机和轮式移动机器人（Isaac Sim）三种形态上验证，表明将轨迹想象与执行解耦是语言引导导航的可扩展且形态感知的范式。</p></td></tr>
<tr><td>2026.04.30</td><td><a href="https://arxiv.org/pdf/2604.27578">World2Minecraft: Occupancy-Driven Simulated Scenes Construction</a> · <a href="https://world2minecraft.github.io/">代码</a><p>本文针对具身智能仿真环境存在数据污染和灵活性不足的问题，提出World2Minecraft框架，基于3D语义占用预测将真实场景转换为结构化Minecraft环境以支持视觉语言导航等下游任务。<br>
◆ 创新性地利用3D语义占用预测驱动真实场景到Minecraft环境的转换，构建可自定义、可编辑的仿真平台。<br>
◆ 发现重建质量高度依赖占用预测精度，而现有模型受数据稀缺和泛化能力不足的限制。<br>
◆ 提出低成本、自动化、可扩展的数据采集流水线，用于构建定制化占用数据集。<br>
◆ 发布MinecraftOcc大规模数据集，包含156个室内场景的100,165张图像，实验证明其对现有数据集形成关键补充并对当前SOTA方法构成显著挑战。</p></td></tr>
<tr><td>2026.04.29</td><td><a href="https://arxiv.org/pdf/2603.07080">VLN-Cache: Enabling Token Caching for VLN Models with Visual/Semantic Dynamics Awareness</a><p>本文针对VLN模型推理成本高、现有token缓存方法因静态相机和固定语义焦点假设而在导航中失效的问题，提出视觉与语义动态感知的免训练缓存框架VLN-Cache。<br>
◆ 识别出两类失效模式：视角移动导致token位置错配的视觉动态，以及任务阶段推进导致缓存状态过时的语义动态。<br>
◆ 提出视图对齐重映射机制，恢复帧间几何对应关系，避免按位置匹配时内容错位。<br>
◆ 设计任务相关性显著性过滤器，在语义转换处否决缓存复用，防止陈旧状态被继续使用。<br>
◆ 引入层自适应熵策略，动态平衡各层的复用预算。<br>
◆ 在R2R-CE仿真基准上实现最高1.52倍加速，同时保持有竞争力的导航成功率。</p></td></tr>
<tr><td>2026.04.29</td><td><a href="https://arxiv.org/pdf/2603.02854">CoFL: Continuous Flow Fields for Language-Conditioned Navigation</a><p>本文针对现有语言条件导航系统依赖模块化流水线或轨迹生成器、且每条场景-指令标注仅用于监督单一起点轨迹的问题，提出端到端策略CoFL，将BEV观测与语言指令映射为连续流场以实现导航。<br>
◆ 方法核心创新：将导航重定义为工作空间条件化的场学习而非起点条件化的轨迹预测，在任意BEV位置学习局部运动向量，使每条场景-指令标注转化为稠密空间控制监督。<br>
◆ 轨迹可由任意起点通过数值积分预测场生成，支持简单实时展开与闭环恢复。<br>
◆ 构建了超过50万对BEV图像-指令的数据集，基于Matterport3D和ScanNet语义地图程序化标注流场与轨迹。<br>
◆ 在严格未见场景上，CoFL在导航精度和安全性上显著优于模块化VLM规划器与轨迹生成策略，同时保持实时推理。<br>
◆ 在真实世界多布局实验中零样本部署，保持可行闭环控制并取得高成功率。</p></td></tr>
<tr><td>2026.04.28</td><td><a href="https://arxiv.org/pdf/2604.25161">Where Did It Go Wrong? Capability-Oriented Failure Attribution for Vision-and-Language Navigation Agents</a><p>本文针对视觉语言导航智能体因多能力耦合导致故障难以定位归因的问题，提出一种面向能力的测试方法，通过自适应测试生成、能力预言机和反馈归因机制实现故障检测与能力级归因。<br>
◆ 方法创新一：基于种子选择与变异的自适应测试用例生成，提升测试覆盖与针对性。<br>
◆ 方法创新二：设计能力预言机，用于识别感知、记忆、规划、决策等能力特定的错误。<br>
◆ 方法创新三：引入反馈机制，将失败归因到具体能力并指导后续测试生成，形成闭环。<br>
◆ 实验结果表明，该方法比现有先进基线发现更多失败案例，并更准确 pinpoint 能力级缺陷。<br>
◆ 相比系统级测试，本方法提供更具可解释性和可操作性的改进指导，适用于安全关键场景。</p></td></tr>
<tr><td>2026.04.24</td><td><a href="https://arxiv.org/pdf/2604.01907">Lifting Unlabeled Internet-level Data for 3D Scene Understanding</a><p>本文针对带标注3D场景数据稀缺昂贵、而互联网无标注视频丰富的矛盾，提出通过精心设计的数据引擎自动生成训练数据，以支撑端到端3D场景理解模型。<br>
◆ 方法上利用网络采集的无标注视频自动生成训练数据，并与人工标注数据集协同训练端到端模型。<br>
◆ 识别并分析了自动数据生成中的瓶颈，揭示了决定从无标注数据中学习效率与效果的关键因素。<br>
◆ 在覆盖低层感知到高层推理的三类任务上验证，包括3D目标检测、实例分割，以及3D空间视觉问答和视觉语言导航。<br>
◆ 实验表明，仅用生成数据训练的模型具备强零样本性能，微调后还能进一步提升。<br>
◆ 结果证明利用现成网络数据可有效增强场景理解系统能力，为缓解3D标注瓶颈提供了可行路径。</p></td></tr>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.19536">LiveVLN: Breaking the Stop-and-Go Loop in Vision-Language Navigation</a> · <a href="https://github.com/NIneeeeeem/LiveVLN">代码</a><p>论文针对视觉语言导航中感知-推理-执行阻塞导致的停走式延迟问题，提出无需训练的LiveVLN框架，通过多步动作延续实现更连续的具身导航。<br>
◆ 核心创新是让执行与新观测处理重叠进行，在当前可执行动作前缀耗尽前提前交付刷新后的未来动作，使运动过程中动作持续可用。<br>
◆ 该方法在运行时生效，可与兼容的预训练VLM导航器集成，无需额外训练成本。<br>
◆ 在R2R和RxR基准上保持原有性能，同时减少等待时间并提升动作可用性。<br>
◆ 真实部署中平均回合等待时间最多降低77.7%，StreamVLN和NaVIDA的墙面时钟回合时间分别缩短12.6%和19.6%。</p></td></tr>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.19064">The Essence of Balance for Self-Improving Agents in Vision-and-Language Navigation</a><p>本文针对视觉语言导航中自改进智能体难以平衡行为多样性与学习稳定性的问题，提出即插即用的稳定性-多样性平衡机制SDB。<br>
◆ SDB通过指令条件隐藏态的受控偏移，将每个决策步扩展为多个潜在行为假设，从而在保持指令一致性的同时增加探索多样性。<br>
◆ 设计可靠性感知的软评估与聚合机制，在学习中保留多样且符合指令的候选行为，避免不可靠假设干扰学习信号。<br>
◆ 引入显式正则项约束假设间交互，防止假设多样性过度漂移或过早坍缩，在不丢弃训练信号的前提下稳定自改进过程。<br>
◆ 在R2R、SOON和REVERIE三个基准上取得一致提升，例如REVERIE val-unseen上SPL由33.73升至35.93，OSR由51.07升至54.25。</p></td></tr>
<tr><td>2026.04.20</td><td><a href="https://arxiv.org/pdf/2604.18223">Instruction-as-State: Environment-Guided and State-Conditioned Semantic Understanding for Embodied Navigation</a><p>本文针对视觉语言导航中指令语义随视觉上下文动态变化、而现有模型将指令编码为静态全局表示的问题，提出将指令理解建模为随感知状态逐步演化的“指令即状态”变量，并设计S-EGIU框架实现状态条件化的指令理解。<br>
◆ 核心思想是把指令理解视为一种决策相关、token级的动态状态，使其在导航过程中依据智能体的感知状态逐步更新，而非一次性编码为固定表示。<br>
◆ 方法采用由粗到细的两阶段框架：粗阶段激活与当前观测语义对齐的指令片段，细阶段通过观测引导的token grounding与上下文建模对该片段进行语义精炼。<br>
◆ 两阶段协同使指令状态在导航全程持续根据感知状态更新，从而实现指令与观测的动态纠缠。<br>
◆ 实验在多个VLN基准上取得一致的效率与性能提升，其中REVERIE Test Unseen的SPL提升2.68%。<br>
◆ 结果验证了动态指令—感知纠缠建模对具身导航语义理解的有效性。</p></td></tr>
<tr><td>2026.04.19</td><td><a href="https://arxiv.org/pdf/2604.17190">LookasideVLN: Direction-Aware Aerial Vision-and-Language Navigation</a><p>针对现有空中视觉语言导航方法因依赖地标描述而忽视方向线索、导致指令理解浅且计算开销大的问题，本文提出LookasideVLN新范式，利用自然语言中的方向线索实现更准确的空间推理与更高计算效率。<br>
◆ 提出自我中心侧视图谱（ELG），动态编码与指令相关的地标及其方向关系。<br>
◆ 构建空间地标知识库（SLKB），从先验导航经验中提供轻量级记忆检索。<br>
◆ 设计侧视多模态大模型导航智能体，对齐用户指令、视觉观测与ELG中的地标方向信息以进行路径规划。<br>
◆ 实验表明LookasideVLN显著优于最先进的CityNavAgent，即使仅使用单层前瞻也能取得优势。<br>
◆ 证明利用方向线索是空中视觉语言导航中强大且高效的策略。</p></td></tr>
<tr><td>2026.04.19</td><td><a href="https://arxiv.org/pdf/2604.10533">VLN-NF: Feasibility-Aware Vision-and-Language Navigation with False-Premise Instructions</a> · <a href="https://vln-nf.github.io/">代码</a><p>本文针对传统视觉语言导航假设指令可行、目标必然存在的问题，提出VLN-NF基准与ROAM方法，使智能体能够处理虚假前提指令并显式输出NOT-FOUND。<br>
◆ 构建了VLN-NF基准，通过LLM改写指令并用VLM验证目标缺失，生成看似合理但事实错误的目标指令。<br>
◆ 提出REV-SPL指标，联合评估房间到达、探索覆盖与决策正确性。<br>
◆ 提出ROAM两阶段混合方法，结合监督式房间级导航与LLM/VLM驱动的房间内探索，并以自由空间净空先验引导。<br>
◆ 实验表明ROAM在对比方法中取得最佳REV-SPL，而基线方法常探索不足并在不可靠指令下过早终止。</p></td></tr>
<tr><td>2026.04.19</td><td><a href="https://arxiv.org/pdf/2603.02972">TagaVLM: Topology-Aware Global Action Reasoning for Vision-Language Navigation</a> · <a href="https://apex-bjut.github.io/Taga-VLM">代码</a><p>论文针对视觉语言导航中VLM因静态预训练与动态具身导航任务存在架构失配、现有方法将空间信息转为文本导致隐式推理的问题，提出TagaVLM端到端框架，将拓扑结构显式注入VLM主干。<br>
◆ 提出空间拓扑感知残差注意力（STAR-Att），将拓扑边信息直接融入VLM自注意力机制，实现内在空间推理并保留预训练知识。<br>
◆ 设计交错导航提示（Interleaved Navigation Prompt），增强节点级视觉-文本对齐，提升拓扑节点信息表达。<br>
◆ 借助嵌入的拓扑图实现全局动作推理，支持稳健的路径纠错。<br>
◆ 在R2R基准未见环境中取得大模型类方法最优性能，成功率51.09%、SPL 47.18，较先前工作提升3.39%成功率和9.08 SPL。<br>
◆ 结果表明，对较小开源VLM进行针对性增强在具身空间推理上可优于单纯扩大模型规模。</p></td></tr>
<tr><td>2026.04.18</td><td><a href="https://arxiv.org/pdf/2604.17019">Mini-BEHAVIOR-Gran: Revealing U-Shaped Effects of Instruction Granularity on Language-Guided Embodied Agents</a><p>论文针对语言引导具身智能中指令粒度缺乏控制的问题，提出Mini-BEHAVIOR-Gran基准，在Mini-BEHAVIOR基础上为每个任务提供从高层目标到逐步指导的多种指令变体，以开展受控粒度研究。<br>
◆ 比较四种跨任务粒度量化指标（词元数、实体数、动作动词数、规划宽度），发现规划宽度与智能体性能相关性最一致。<br>
◆ 用规划宽度组织训练与评估，揭示指令粒度与性能之间存在非单调的U形关系，在精细与粗粒度两端均出现性能峰值。<br>
◆ 进一步分析表明，粗粒度端的性能回升与浅层grounding相关，智能体学到的是视觉主导策略。</p></td></tr>
<tr><td>2026.04.17</td><td><a href="https://arxiv.org/pdf/2604.16298">FineCog-Nav: Integrating Fine-grained Cognitive Modules for Zero-shot Multimodal UAV Navigation</a> · <a href="https://smartdianlab.github.io/projects-FineCogNav">代码</a><p>本文针对无人机视觉语言导航中零样本方法受限于大模型依赖、通用提示和模块协同松散的问题，提出受人类认知启发的自顶向下框架FineCog-Nav，将导航组织为细粒度认知模块。<br>
◆ 方法上将导航分解为语言处理、感知、注意力、记忆、想象、推理和决策七个模块，每个模块由中等规模基础模型驱动并配备角色特定提示与结构化输入输出协议，实现有效协作与可解释性提升。<br>
◆ 构建了AerialVLN-Fine基准，包含从AerialVLN衍生的300条轨迹，具备句子级指令-轨迹对齐及含显式视觉终点和地标引用的精炼指令。<br>
◆ 实验表明FineCog-Nav在指令遵循、长时程规划和未见环境泛化方面持续优于零样本基线。<br>
◆ 结果验证了细粒度认知模块化在零样本空中导航中的有效性。</p></td></tr>
<tr><td>2026.04.15</td><td><a href="https://arxiv.org/pdf/2604.13654">Vision-and-Language Navigation for UAVs: Progress, Challenges, and a Research Roadmap</a><p>本文针对无人机视觉语言导航（UAV-VLN）缺乏系统梳理的问题，采用结构化综述方法，从任务定义到最新进展进行全面分析并提出研究路线图。<br>
◆ 建立了方法论分类体系，梳理了从早期模块化与深度学习方法到由大基础模型驱动的当代智能体系统的技术演进脉络。<br>
◆ 系统评述了视觉语言模型、视觉语言动作模型以及生成式世界模型与VLA架构融合的最新趋势，强调物理落地推理能力。<br>
◆ 全面梳理了支撑标准化研究的仿真器、数据集与评估指标生态资源。<br>
◆ 批判性分析了阻碍实际部署的四大挑战：仿真到现实差距、动态户外环境下的鲁棒感知、语言歧义推理以及资源受限硬件上的大模型高效部署。<br>
◆ 基于现有基准与局限的综合分析，提出了面向多智能体集群协同和空地协作机器人等前沿方向的前瞻性研究路线图。</p></td></tr>
<tr><td>2026.04.15</td><td><a href="https://arxiv.org/pdf/2512.08639">Aerial Vision-Language Navigation with a Unified Framework for Spatial, Temporal and Embodied Reasoning</a> · <a href="https://github.com/return-sleep/AeroAct">代码</a><p>本文针对无人机视觉语言导航中现有方法依赖全景图像、深度或里程计导致系统复杂昂贵的问题，提出仅依赖单目RGB观测与自然语言指令的统一导航框架。<br>
◆ 将导航建模为下一词元预测问题，通过提示引导的多任务学习联合优化空间感知、轨迹推理与动作预测。<br>
◆ 提出关键帧选择策略，保留语义信息丰富的帧以减少视觉冗余。<br>
◆ 设计动作合并与标签重加权机制，缓解长尾监督不平衡并促进多任务稳定协同训练。<br>
◆ 在AerialVLN和OpenFly基准上验证有效性，单目RGB设置下在已见与未见环境中均显著优于现有RGB基线，并缩小与全景RGB-D方法的差距。<br>
◆ 消融实验进一步证实任务设计与架构选择的贡献，代码已公开。</p></td></tr>
<tr><td>2026.04.14</td><td><a href="https://arxiv.org/pdf/2604.12486">DeCoNav: Dialog enhanced Long-Horizon Collaborative Vision-Language Navigation</a><p>本文针对长时程协作视觉语言导航中现有基准缺乏严格同步双机器人执行、协调策略静态难以适应新证据的问题，提出去中心化框架DeCoNav，将事件触发对话与动态任务分配及重规划相结合以实现实时自适应协调。<br>
◆ 提出DeCoNav去中心化框架，机器人通过对话交换紧凑语义状态，无需中央控制器。<br>
◆ 设计事件触发对话机制，在新证据、不确定性或冲突等信息性事件出现时触发对话，动态重新分配子目标并在同步执行下重规划。<br>
◆ 在DeCoNavBench的176个HM3D场景、1213个任务上实现，双成功率（BSR）提升69.2%。<br>
◆ 验证了对话驱动、动态重分配规划对多机器人协作的有效性。</p></td></tr>
<tr><td>2026.04.14</td><td><a href="https://arxiv.org/pdf/2511.17097">Progress-Think: Semantic Progress Reasoning for Vision-Language Navigation</a><p>本文针对视觉语言导航中智能体难以理解长程指令进展的问题，提出Progress-Think框架，通过从视觉观测预测指令风格的语义进展来提升导航准确性。<br>
◆ 核心洞察是观测序列与指令序列具有单调协同推进特性，语义进展比数值预测更能一致地表征导航进程。<br>
◆ 提出三阶段框架：自对齐进展预训练通过视觉历史与指令前缀的可微对齐引导推理模块，无需昂贵标注。<br>
◆ 进展引导策略预训练将学到的进展状态注入导航上下文，引导策略生成一致动作。<br>
◆ 进展-策略协同微调使用定制的进展感知强化目标联合优化两个模块。<br>
◆ 在R2R-CE和RxR-CE上取得最先进的成功率和效率，证明语义进展能更一致地表征导航推进。</p></td></tr>
<tr><td>2026.04.12</td><td><a href="https://arxiv.org/pdf/2602.05467">MerNav: A Highly Generalizable Memory-Execute-Review Framework for Zero-Shot Object Goal Navigation</a> · <a href="https://qidekang.github.io/MerNav.github.io/">代码</a><p>论文针对现有视觉语言导航方法难以同时兼顾成功率和泛化性的问题，提出记忆-执行-审查框架MerNav，用于零样本物体目标导航。<br>
◆ 框架由三部分组成：分层记忆模块提供信息支持，执行模块负责常规决策与动作，审查模块处理异常情况并纠正行为。<br>
◆ 在4个数据集上，TF和零样本设置下平均成功率分别比所有基线绝对提升7%和5%。<br>
◆ 在最常用的HM3D_v0.1和更具挑战的开放词汇数据集HM3D_OVON上，零样本设置下成功率分别提升8%和6%。<br>
◆ 在MP3D和HM3D_OVON上不仅超越所有TF方法，还超越所有SFT方法，在成功率和泛化性上实现全面领先。<br>
◆ 已将MerNav部署于人形机器人并在真实世界开展实验验证。</p></td></tr>
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.08883">HTNav: A Hybrid Navigation Framework with Tiered Structure for Urban Aerial Vision-and-Language Navigation</a><p>本文针对城市空中视觉语言导航中 unseen 场景泛化不足、长程路径规划次优和空间连续性理解不够的问题，提出融合模仿学习与强化学习的混合导航框架 HTNav。<br>
◆ 采用 IL-RL 混合框架与分阶段训练机制，在保证基础导航策略稳定的同时增强环境探索能力。<br>
◆ 引入分层决策机制，实现宏观路径规划与细粒度动作控制的协同交互。<br>
◆ 设计地图表征学习模块，加深对开放域空间连续性的理解。<br>
◆ 在 CityNav 基准上于所有场景层级和任务难度均取得 state-of-the-art 性能。<br>
◆ 实验表明该框架显著提升了复杂城市环境下的导航精度与鲁棒性。</p></td></tr>
<tr><td>2026.04.09</td><td><a href="https://arxiv.org/pdf/2604.07957">WorldMAP: Bootstrapping Vision-Language Navigation Trajectory Prediction with Generative World Models</a><p>本文针对单视角自我中心观测下视觉语言模型轨迹预测不稳定、世界模型难以直接提供可落地导航监督的问题，提出WorldMAP师生框架，将世界模型生成的未来视频转化为结构化监督信号以训练轨迹预测模型。<br>
◆ 创新性地构建世界模型驱动的教师模块，从生成视频中建立持久语义-空间记忆，并定位任务相关目标与障碍物。<br>
◆ 教师模块通过显式规划生成轨迹伪标签，将想象出的未来转化为可落地的导航监督信号。<br>
◆ 设计轻量级学生模型，配备多假设轨迹预测头，可直接从视觉-语言输入预测导航轨迹。<br>
◆ 在Target-Bench上取得最优ADE和FDE，相比最佳基线ADE降低18.0%、FDE降低42.1%。<br>
◆ 将小型开源视觉语言模型的DTW性能提升至可与专有模型竞争的水平。<br>
◆ 结果表明世界模型在具身导航中的价值更在于合成结构化监督，而非直接提供可执行的想象证据。</p></td></tr>
<tr><td>2026.04.09</td><td><a href="https://arxiv.org/pdf/2604.07705">Vision-Language Navigation for Aerial Robots: Towards the Era of Large Language Models</a><p>本文针对空中视觉语言导航（Aerial VLN）领域缺乏系统性梳理的问题，采用批判性综述方法，重点分析大语言模型与视觉语言模型在该领域的近期融合进展。<br>
◆ 首次形式化界定Aerial VLN问题，并提出单指令与对话式两种交互范式作为基础分类轴。<br>
◆ 构建五类架构分类体系：序列到序列与注意力方法、端到端LLM/VLM方法、分层方法、多智能体方法及对话式导航方法，并逐一分析设计逻辑与技术权衡。<br>
◆ 系统评估数据集、仿真平台与评价指标等评测基础设施，指出其在规模、环境多样性、真实世界落地与指标覆盖方面的不足。<br>
◆ 在共享基准上汇总跨方法比较，剖析离散与连续动作、端到端与分层设计、仿真到现实差距等关键架构权衡。<br>
◆ 综合提出七个具体开放问题，涵盖长时程指令 grounding、视角鲁棒性、可扩展空间表征、连续6-DoF动作执行、机载部署、基准标准化与多无人机集群导航。</p></td></tr>
<tr><td>2026.04.06</td><td><a href="https://arxiv.org/pdf/2604.04664">ROSClaw: A Hierarchical Semantic-Physical Framework for Heterogeneous Multi-Agent Collaboration</a><p>ROSClaw针对异构多智能体协作中语义理解与物理执行脱节、长时序任务困难及模块化流程成本高的问题，提出一个统一的视觉语言模型控制器框架，将策略学习与任务执行集成于一体。<br>
◆ 利用异构机器人的e-URDF表示作为物理约束，构建仿真到现实的拓扑映射，实现仿真与真实智能体物理状态的实时访问。<br>
◆ 引入数据采集与状态累积机制，在真实执行中存储机器人状态、多模态观测和执行轨迹，支持后续迭代式策略优化。<br>
◆ 部署时由统一智能体维持推理与执行的语义连续性，并动态分配任务特定控制给不同智能体，提升多策略执行鲁棒性。<br>
◆ 建立自主闭环框架，减少对机器人特定开发流程的依赖，支持硬件级验证、SDK级控制程序自动生成和工具化执行，实现跨平台快速迁移与技能持续改进。</p></td></tr>
<tr><td>2026.04.03</td><td><a href="https://arxiv.org/pdf/2604.03139">FSUNav: A Cerebrum-Cerebellum Architecture for Fast, Safe, and Universal Zero-Shot Goal-Oriented Navigation</a><p>本文针对视觉语言导航中异构机器人兼容性差、实时性与安全性不足以及开放词汇泛化能力弱的问题，提出FSUNav——一种融合视觉语言模型的“大脑-小脑”架构，实现快速、安全、通用的零样本目标导向导航。<br>
◆ 小脑模块采用基于深度强化学习的高频端到端通用局部规划器，统一支持人形、四足、轮式等异构平台，提升导航效率并显著降低碰撞风险。<br>
◆ 大脑模块构建三层推理模型，利用视觉语言模型实现端到端检测与验证机制，无需预定义ID即可完成零样本开放词汇目标导航，提升仿真与真实环境中的任务成功率。<br>
◆ 框架支持文本、目标描述和图像等多模态输入，进一步增强泛化性、实时性、安全性与鲁棒性。<br>
◆ 在MP3D、HM3D和OVON基准上，FSUNav在物体导航、实例图像导航和任务导航上均取得最先进性能，显著优于现有方法。<br>
◆ 在多种机器人平台上的真实部署进一步验证了其鲁棒性与实际适用性。</p></td></tr>
<tr><td>2026.04.02</td><td><a href="https://arxiv.org/pdf/2604.02318">Stop Wandering: Efficient Vision-Language Navigation via Metacognitive Reasoning</a><p>论文针对免训练视觉语言导航代理因贪婪前沿选择与被动空间记忆导致的局部振荡和重复访问等低效行为，提出元认知导航代理MetaNav，通过空间记忆、历史感知规划与反思性纠正实现高效导航。<br>
◆ 空间记忆模块构建持久的三维语义地图，为代理提供稳定的环境表征基础。<br>
◆ 历史感知规划对重复访问施加惩罚，从而抑制冗余回访并提升探索效率。<br>
◆ 反思性纠正机制检测探索停滞，并利用大语言模型生成纠正规则以指导后续前沿选择。<br>
◆ 在GOAT-Bench、HM3D-OVON和A-EQA三个基准上取得最先进性能，同时将视觉语言模型查询量减少20.7%。<br>
◆ 实验表明元认知推理能显著提升免训练导航代理的鲁棒性与效率。</p></td></tr>
<tr><td>2026.03.31</td><td><a href="https://arxiv.org/pdf/2603.29165">LatentPilot: Scene-Aware Vision-and-Language Navigation by Dreaming Ahead with Latent Visual Reasoning</a><p>论文针对现有视觉语言导航模型只利用过去和当前观测、忽视动作引发的未来视觉动态的问题，提出LatentPilot新范式，训练时利用未来观测学习动作条件下的视觉动态，推理时无需未来帧。<br>
◆ 提出飞轮式训练机制，迭代收集在线策略轨迹并重训练模型以匹配智能体行为分布，偏离过大时触发专家接管。<br>
◆ 无显式监督地学习视觉潜在token，在连续潜在空间中全局注意力交互并跨步传递，作为当前输出和下一步输入，使智能体能够前瞻想象并推理动作对后续观测的影响。<br>
◆ 在R2R-CE、RxR-CE和R2R-PE基准上取得新的SOTA结果。<br>
◆ 多环境真实机器人测试表明LatentPilot对场景中环境-动作动态具有更优理解能力。</p></td></tr>
<tr><td>2026.03.30</td><td><a href="https://arxiv.org/pdf/2510.08553">Dream to Recall: Imagination-Guided Experience Retrieval for Memory-Persistent Vision-and-Language Navigation</a><p>论文针对记忆持久型视觉语言导航中记忆访问机制低效且忽视导航行为模式的问题，提出以想象力作为检索机制的记忆框架Memoir。<br>
◆ 设计语言条件世界模型，通过想象未来导航状态同时完成经验编码存储与生成检索查询的双重功能。<br>
◆ 构建混合视点级记忆，将环境观测与行为模式统一锚定到视点，支持观测与行为历史的混合检索。<br>
◆ 提出经验增强导航模型，通过专用编码器整合检索到的环境与行为知识以辅助决策。<br>
◆ 在10个不同测试场景的记忆持久型VLN基准上全面验证，IR2R任务SPL较最佳基线提升5.4%，训练加速8.3倍，推理内存降低74%。<br>
◆ 分析表明想象力引导的预测式检索范式仍有较大提升空间（73.3%对比93.4%上界），验证了环境与行为记忆联合检索的有效性。</p></td></tr>
<tr><td>2026.03.27</td><td><a href="https://arxiv.org/pdf/2603.26859">Beyond Textual Knowledge-Leveraging Multimodal Knowledge Bases for Enhancing Vision-and-Language Navigation</a> · <a href="https://github.com/yds3/IPM-BTK/">代码</a><p>本文针对视觉语言导航中难以捕捉关键语义线索并与视觉观测精准对齐的问题，提出BTK框架，将环境特定文本知识与生成式图像知识库协同整合。<br>
◆ 使用Qwen3-4B提取目标相关短语，并利用Flux-Schnell构建R2R-GP和REVERIE-GP两个大规模图像知识库。<br>
◆ 借助BLIP-2从全景视图构建大规模文本知识库，提供环境特定的语义线索。<br>
◆ 通过目标感知增强器和知识增强器有效融合多模态知识库，显著提升语义 grounding 与跨模态对齐能力。<br>
◆ 在R2R（7,189条轨迹）和REVERIE（21,702条指令）数据集上显著超越现有基线，测试未见集SR分别提升5%和2.07%，SPL分别提升4%和3.69%。</p></td></tr>
<tr><td>2026.03.27</td><td><a href="https://arxiv.org/pdf/2603.26837">SpatialAnt: Autonomous Zero-Shot Robot Navigation via Active Scene Reconstruction and Visual Anticipation</a><p>本文针对零样本视觉语言导航中自建场景重建不完整且含噪声、难以直接用于真实机器人部署的问题，提出SpatialAnt零样本导航框架，通过物理接地与视觉预判弥合不完美自重建与鲁棒执行之间的差距。<br>
◆ 提出物理接地策略，为单目视觉重建恢复绝对度量尺度，解决自建地图尺度缺失问题。<br>
◆ 提出视觉预判机制，不将噪声点云当作绝对空间参考，而是渲染未来观测以支持反事实推理，剪除与人类指令矛盾的路径。<br>
◆ 在仿真环境中显著超越现有零样本方法，R2R-CE成功率达66%，RxR-CE成功率达50.8%。<br>
◆ 在Hello Robot真实机器人上部署验证，在挑战性真实场景中取得52%的成功率，证实框架的效率与有效性。</p></td></tr>
<tr><td>2026.03.26</td><td><a href="https://arxiv.org/pdf/2603.13133">DecoVLN: Decoupling Observation, Reasoning, and Correction for Vision-and-Language Navigation</a><p>论文针对长程视觉语言导航中的长期记忆构建与复合误差两大挑战，提出DecoVLN解耦观测、推理与校正的框架，实现鲁棒流式感知与闭环控制。<br>
◆ 将长期记忆构建建模为优化问题，提出自适应精炼机制，通过迭代优化统一评分函数从历史候选池中选帧。<br>
◆ 该评分函数联合平衡三个准则：与指令的语义相关性、与已选记忆的视觉多样性、对历史轨迹的时间覆盖度。<br>
◆ 提出状态-动作对级别的校正微调策略，利用状态间测地距离精确量化偏离专家轨迹的程度。<br>
◆ 智能体在可信区域内收集高质量状态-动作对，过滤低相关污染数据，提升纠错效率与稳定性。<br>
◆ 大量实验验证了DecoVLN的有效性，并已在真实环境中完成部署。</p></td></tr>
<tr><td>2026.03.26</td><td><a href="https://arxiv.org/pdf/2509.06644">T-araVLN: Translator for Agricultural Robotic Agents on Vision-and-Language Navigation</a> · <a href="https://github.com/AlexTraveling/T-araVLN">代码</a><p>本文针对农业机器人视觉语言导航中复杂指令易被误解的问题，提出T-araVLN方法，通过构建指令翻译器模块将噪声和错误指令转化为精炼准确的表示。<br>
◆ 该方法在AgriVLN基础上引入指令翻译器，专门处理复杂农业导航指令的理解偏差。<br>
◆ 核心创新是将原始噪声指令翻译为精确表示，提升机器人对复杂语言指令的解析能力。<br>
◆ 在A2A基准上评估，成功率从0.47提升至0.63，导航误差从2.91米降至2.28米。<br>
◆ 实验结果表明该方法在农业视觉语言导航领域达到当前最优性能。</p></td></tr>
<tr><td>2026.03.22</td><td><a href="https://arxiv.org/pdf/2603.21269">DyGeoVLN: Infusing Dynamic Geometry Foundation Model into Vision-Language Navigation</a><p>针对现有视觉语言导航方法依赖静态场景假设、难以在动态真实环境中泛化的问题，本文提出DyGeoVLN框架，将动态几何基础模型融入VLN系统以实现显式三维空间表征与视觉语义推理。<br>
◆ 通过跨分支特征融合将动态几何基础模型注入VLN框架，增强三维空间感知与视觉语义推理能力。<br>
◆ 提出无需位姿且自适应分辨率的新型token剪枝策略，可去除时空冗余token以压缩长时程动态导航中的历史信息并降低推理成本。<br>
◆ 在多个基准测试上取得最先进性能，并在真实环境中展现出强鲁棒性。</p></td></tr>
<tr><td>2026.03.20</td><td><a href="https://arxiv.org/pdf/2603.19602">CeRLP: A Cross-embodiment Robot Local Planning Framework for Visual Navigation</a><p>本文针对跨形态机器人视觉导航中因机器人与相机配置差异导致任务失败的问题，提出CeRLP局部规划框架，将视觉信息抽象为统一几何表示以适配异构机器人。<br>
◆ 提出深度估计尺度校正方法，利用离线预校准解决单目深度估计的尺度模糊问题，恢复精确的度量深度图像。<br>
◆ 设计视觉到扫描抽象模块，将不同视觉输入投影为高度自适应激光扫描，使策略对异构机器人具有鲁棒性。<br>
◆ 框架无需跨机器人大量数据采集或耗时微调，并显式考虑机器人几何尺寸，适用于不同物理尺寸、相机参数和相机类型的机器人。<br>
◆ 仿真实验表明CeRLP优于对比方法，验证了其作为局部规划器的鲁棒避障能力。<br>
◆ 大量真实实验验证了其在点对点导航和视觉语言导航任务中的有效性，展示了跨机器人与相机配置的泛化能力。</p></td></tr>
<tr><td>2026.03.20</td><td><a href="https://arxiv.org/pdf/2601.09111">Towards Open Environments and Instructions: General Vision-Language Navigation via Fast-Slow Interactive Reasoning</a><p>本文针对传统视觉语言导航在开放环境中泛化能力不足的问题，提出面向通用场景适应的slow4fast-VLN框架，通过快慢交互推理实现开放环境下的通用导航。<br>
◆ 提出GSA-VLN任务，引入多样化环境和不一致指令，突破传统闭集假设对导航泛化的限制。<br>
◆ 构建快慢交互推理框架：快推理模块以端到端策略网络实时输出动作，并在历史仓库中积累执行记录形成记忆。<br>
◆ 慢推理模块对快推理产生的记忆进行深度反思，提取可增强决策泛化能力的经验，并以结构化方式存储。<br>
◆ 不同于将快慢推理视为独立机制的传统方法，该框架实现快慢交互，用慢推理经验持续优化快推理模块，提升决策精度与泛化能力。<br>
◆ 大量实验验证了该方法在未见场景下持续适应并高效执行导航任务的优越性。</p></td></tr>
<tr><td>2026.03.19</td><td><a href="https://arxiv.org/pdf/2603.19166">Meanings and Measurements: Multi-Agent Probabilistic Grounding for Vision-Language Navigation</a><p>本文针对现有视觉语言模型在物理空间中难以处理复杂度量-语义语言查询的问题，提出MAPG多智能体概率 grounding 框架，将语言查询分解为结构化子组件并由VLM分别 grounding 后概率组合，生成度量一致的可执行三维决策。<br>
◆ 核心方法：MAPG将自然语言目标拆解为语义引用、空间关系和度量约束等子组件，分别调用VLM进行 grounding，再通过概率组合得到物理一致的决策。<br>
◆ 实证发现：现有基于VLM的 grounding 方法在复杂度量-语义查询上表现不佳，论文通过实验明确揭示了这一能力缺口。<br>
◆ 实验结果：在HM-EQA基准上，MAPG相比强基线取得一致性性能提升。<br>
◆ 新基准贡献：提出MAPG-Bench，专门用于评估度量-语义目标 grounding，填补现有语言 grounding 评测的空白。<br>
◆ 真实迁移：在具备结构化场景表示时，MAPG可迁移到真实机器人演示，超越仿真环境验证有效性。</p></td></tr>
<tr><td>2026.03.18</td><td><a href="https://arxiv.org/pdf/2603.17670">AgentVLN: Towards Agentic Vision-and-Language Navigation</a> · <a href="https://github.com/Allenxinn/AgentVLN">代码</a><p>论文针对现有视觉语言导航系统空间感知有限、2D-3D表征失配和单目尺度模糊的问题，提出可部署于边缘平台的AgentVLN框架，将VLN建模为部分可观测半马尔可夫决策过程并采用VLM-as-Brain范式。<br>
◆ 通过即插即用技能库将高层语义推理与感知规划解耦，实现高效具身导航。<br>
◆ 设计跨空间表征映射，将感知层3D拓扑路点投影到图像平面，生成像素对齐的视觉提示供VLM使用。<br>
◆ 引入上下文感知自纠正与主动探索策略，从遮挡中恢复并抑制长轨迹上的误差累积。<br>
◆ 提出查询驱动的感知思维链QD-PCoT，赋予智能体主动寻求几何深度信息的元认知能力。<br>
◆ 构建大规模指令微调数据集AgentVLN-Instruct，支持基于目标可见性的动态阶段路由。<br>
◆ 在长程VLN基准上持续超越先前SOTA方法，为下一代具身导航模型的轻量化部署提供实用范式。</p></td></tr>
<tr><td>2026.03.18</td><td><a href="https://arxiv.org/pdf/2603.17459">P$^{3}$Nav: End-to-End Perception, Prediction and Planning for Vision-and-Language Navigation</a><p>本文针对现有视觉语言导航方法过度依赖历史上下文、缺乏场景理解与预测能力的问题，提出端到端框架P³Nav，将感知、预测与规划统一于一条流水线中。<br>
◆ 在感知层面，从物体级与地图级两个视角提取互补线索，增强智能体对场景的理解能力。<br>
◆ 在预测层面，通过预测未来航点建模智能体的潜在未来状态，使其在导航中具备对候选位置的内在感知。<br>
◆ 进一步基于预测航点 forecasting 语义地图线索，实现前瞻性规划，减少对纯历史上下文的严格依赖。<br>
◆ 整合感知与预测线索，由整体规划模块完成视觉语言导航任务。<br>
◆ 在REVERIE、R2R-CE和RxR-CE三个基准上取得新的最先进性能。</p></td></tr>
<tr><td>2026.03.18</td><td><a href="https://arxiv.org/pdf/2603.17437">FloorPlan-VLN: A New Paradigm for Floor Plan Guided Vision-Language Navigation</a><p>论文针对现有视觉语言导航需跟随冗长指令、忽略全局空间先验的问题，提出FloorPlan-VLN新范式，利用结构化语义平面图作为全局空间先验实现简洁指令导航，并构建数据集与FP-Nav方法。<br>
◆ 构建FloorPlan-VLN数据集，含72个场景逾1万条轨迹，配对100多张语义标注平面图与省略逐步指引的简洁指令。<br>
◆ 提出FP-Nav方法，采用双视角时空对齐视频序列与辅助推理任务，对齐观测、平面图与指令。<br>
◆ 在新基准上显著超越适配的先进VLN基线，导航成功率相对提升超60%。<br>
◆ 通过噪声建模与真实部署验证FP-Nav对驱动漂移和平面图扭曲的可行性与鲁棒性。</p></td></tr>
<tr><td>2026.03.18</td><td><a href="https://arxiv.org/pdf/2509.24910">Learning Goal-Oriented Vision-and-Language Navigation with Self-Improving Demonstrations at Scale</a><p>本文针对目标导向视觉语言导航中现有方法仅依赖最短路径轨迹、缺乏有效探索先验的问题，提出SID方法，即利用自改进演示进行可扩展学习。<br>
◆ 方法先在最短路数据上训练初始智能体，再用该智能体生成新的探索轨迹，形成更强的探索策略演示。<br>
◆ 新轨迹用于训练更好的智能体，后者再产出更高质量的演示，构成迭代自改进训练闭环。<br>
◆ 该自改进流程易于扩展到新环境，生成的演示具有高度可迁移性，可提升多类视觉语言导航任务的性能上限。<br>
◆ 实验表明SID显著增强导航智能体的探索能力与泛化性，在REVERIE、SOON等目标导向基准上取得新最优性能。<br>
◆ 在SOON未见验证集上成功率达50.9%，比此前领先方法高出13.9%，并展现出对物体目标导航和VLN-CE的良好迁移性。</p></td></tr>
<tr><td>2026.03.16</td><td><a href="https://arxiv.org/pdf/2603.15370">Trajectory-Diversity-Driven Robust Vision-and-Language Navigation</a><p>本文针对视觉语言导航中模仿学习泛化性差、对执行扰动鲁棒性不足的问题，提出基于群体相对策略优化的强化学习框架NavGRPO，通过轨迹多样性探索学习目标导向的导航策略。<br>
◆ 方法上采用Group Relative Policy Optimization，通过组内性能比较优化策略，无需额外价值网络，使智能体能够区分超越专家路径的有效策略。<br>
◆ 通过探索多样化轨迹并利用组内相对比较进行优化，摆脱了对专家路径的单一依赖，增强了策略的泛化能力。<br>
◆ 在ScaleVLN基础上构建，在R2R和REVERIE基准的未见环境中分别取得+3.0%和+1.71%的SPL提升。<br>
◆ 在极端早期阶段扰动下，相比基线取得+14.89%的SPL增益，验证了目标导向强化学习训练能显著提升导航策略的鲁棒性。</p></td></tr>
<tr><td>2026.03.15</td><td><a href="https://arxiv.org/pdf/2603.14363">AerialVLA: A Vision-Language-Action Model for UAV Navigation via Minimalist End-to-End Control</a><p>本文针对无人机视觉语言导航中现有分层方法依赖密集先验引导和辅助目标检测器、存在语义鸿沟且自主性受限的问题，提出AerialVLA——一个将原始视觉观测与模糊语言指令直接映射为连续物理控制信号的极简端到端视觉-语言-动作框架。<br>
◆ 提出精简的双视角感知策略，在保留前向导航与精确定位关键线索的同时减少视觉冗余，并有利于未来仿真到现实的迁移。<br>
◆ 设计仅依赖机载传感器的模糊方向提示机制，完全消除对密集先验引导的依赖，恢复真正的自主性。<br>
◆ 构建统一控制空间，将连续三自由度运动指令与内在着陆信号相结合，使智能体无需外部目标检测器即可完成精确着陆。<br>
◆ 在TravelUAV基准上于已见环境取得最先进性能，并在未见场景中泛化表现优异，成功率接近领先基线的三倍。<br>
◆ 实验验证了以自主性为中心的极简范式比复杂模块化系统能捕获更鲁棒的视觉-运动表征。</p></td></tr>
<tr><td>2026.03.15</td><td><a href="https://arxiv.org/pdf/2603.14276">All-day Multi-scenes Lifelong Vision-and-Language Navigation with Tucker Adaptation</a><p>论文针对全天候多场景终身视觉语言导航（AML-VLN）中微调导致灾难性遗忘的问题，提出Tucker适配（TuKA）方法，将多层级导航知识表示为高阶张量并用Tucker分解解耦为共享子空间与场景专用专家。<br>
◆ 形式化定义了全天候多场景终身VLN问题，突破现有二维矩阵适配器（如LoRA）难以捕捉跨场景多层级导航知识的局限。<br>
◆ 提出TuKA，利用高阶张量建模多层级导航知识，通过Tucker分解将其解耦为共享子空间和场景特定专家，实现参数高效适配。<br>
◆ 引入解耦知识增量学习策略，巩固共享子空间同时约束专用专家，实现解耦的终身学习。<br>
◆ 基于TuKA构建导航智能体AlldayWalker，可在多导航场景中持续学习，实现全天候多场景导航。<br>
◆ 大量实验表明AlldayWalker持续优于当前最先进基线方法。</p></td></tr>
<tr><td>2026.03.15</td><td><a href="https://arxiv.org/pdf/2603.05530">ProFocus: Proactive Perception and Focused Reasoning in Vision-and-Language Navigation</a><p>论文针对视觉语言导航中被动处理冗余视觉输入、无差别对待历史上下文导致的感知低效与推理失焦问题，提出免训练渐进式框架ProFocus，通过LLM与VLM协作统一主动感知与聚焦推理。<br>
◆ 主动感知方面，将全景观测转化为结构化自我中心语义地图，由编排智能体识别缺失视觉信息并生成带焦点区域的定向视觉查询，引导感知智能体获取所需观测。<br>
◆ 聚焦推理方面，提出分支多样化蒙特卡洛树搜索（BD-MCTS），从大量历史候选中筛选top-k高价值航点，使决策智能体聚焦于这些航点关联的历史上下文而非平均对待所有历史。<br>
◆ 实验在R2R和REVERIE基准上验证有效性，取得零样本方法中的最先进性能。</p></td></tr>
<tr><td>2026.03.11</td><td><a href="https://arxiv.org/pdf/2603.10682">OnFly: Onboard Zero-Shot Aerial Vision-Language Navigation toward Safety and Efficiency</a> · <a href="https://github.com/Robotics-STAR-Lab/OnFly">代码</a><p>本文针对现有零样本空中视觉语言导航中单流VLM决策不稳定、长时程进度监测不可靠以及安全与效率难以兼顾的问题，提出全机载实时框架OnFly。<br>
◆ 采用共享感知的双智能体架构，将高频目标生成与低频进度监测解耦，从而稳定决策过程。<br>
◆ 设计混合关键帧-近帧记忆机制，在保持KV缓存前缀稳定的同时保留全局轨迹上下文，支持带终止与恢复信号的可靠长时程监测。<br>
◆ 引入语义-几何验证器，利用VLM特征与深度线索对预测目标进行指令一致性和几何安全修正，并由滚动时域规划器生成满足几何安全约束的无碰撞优化轨迹。<br>
◆ 仿真中将任务成功率从最强基线26.4%提升至67.8%，全机载真实飞行验证了实时部署可行性。</p></td></tr>
<tr><td>2026.03.11</td><td><a href="https://arxiv.org/pdf/2603.07181">FreeFly-Thinking : Aligning Chain-of-Thought Reasoning with Continuous UAV Navigation</a><p>本文针对现有无人机视觉语言导航模型多为黑盒、缺乏显式推理且研究集中于室内场景的问题，提出FreeFly-Thinking端到端框架，将无人机第一视角图像与自然语言指令转化为一系列导航动作。<br>
◆ 基于OpenFly提出的城市建筑环境构建了面向导航任务的无人机数据集。<br>
◆ 引入自然语言思维链，使导航决策过程具备显式推理能力。<br>
◆ 采用两阶段训练策略，先进行监督微调，再进行强化微调。<br>
◆ 在未见测试集上取得强劲性能，展现出无人机导航的鲁棒性与高效性。<br>
◆ 整体实现了从感知到动作的端到端对齐，推动了复杂户外场景下的无人机视觉语言导航研究。</p></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2603.09961">BEACON: Language-Conditioned Navigation Affordance Prediction under Occlusion</a> · <a href="https://xin-yu-gao.github.io/beacon">代码</a><p>论文针对现有视觉语言空间定位方法依赖图像空间像素预测、难以推断被家具或行人遮挡区域目标位置的问题，提出BEACON方法，通过预测包含遮挡区域的局部自中心鸟瞰图可通行性热力图来实现语言条件局部导航。<br>
◆ 方法将空间线索注入视觉语言模型，并将其输出与深度导出的鸟瞰图特征融合，从机器人四周环视RGB-D观测中生成鸟瞰图热力图。<br>
◆ 采用自中心鸟瞰图空间建模范式，覆盖有界局部区域及其中被遮挡的部分，突破了图像空间预测与可见像素绑定的局限。<br>
◆ 在Habitat模拟器中构建了遮挡感知数据集，并通过详细实验分析验证了鸟瞰图空间公式及各模块设计选择的合理性。<br>
◆ 在目标位置被遮挡的验证子集上，该方法跨测地线阈值的平均准确率相比最先进的图像空间基线提升了22.74个百分点。</p></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2603.09740">Let&#x27;s Reward Step-by-Step: Step-Aware Contrastive Alignment for Vision-Language Navigation in Continuous Environments</a><p>针对VLN-CE中SFT易累积错误、RFT仅依赖稀疏结果奖励导致步级信用分配不足的问题，本文提出Step-Aware Contrastive Alignment（SACA）框架，从非完美轨迹中提取稠密监督信号。<br>
◆ 核心组件是Perception-Grounded Step-Aware审计器，逐步评估导航进展，将失败轨迹拆解为有效前缀与精确偏离点。<br>
◆ 基于上述信号设计Scenario-Conditioned Group Construction机制，动态将批次路由至专门的再采样与优化策略。<br>
◆ 该框架兼顾泛化能力、错误恢复与训练稳定性，缓解失败主导批次中的梯度信号坍塌。<br>
◆ 在VLN-CE基准上取得状态最优性能。</p></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2603.09259">Implicit Geometry Representations for Vision-and-Language Navigation from Web Videos</a><p>论文针对VLN仿真数据集多样性与可扩展性不足的问题，提出基于网络室内漫游视频的大规模视频-指令框架，使智能体从真实人类行走示范中学习。<br>
◆ 构建了融合开放式描述增强轨迹与3D重建动作增强轨迹的视频-指令框架，提供更丰富的空间与语义监督。<br>
◆ 引入隐式几何表示，直接从RGB帧提取空间线索，无需脆弱的3D重建，显著提升数据利用率并减少重建失败造成的不可用数据。<br>
◆ 在CVDN、SOON、R2R和REVERIE四个VLN基准上取得新的最先进性能。<br>
◆ 支持构建鲁棒的零样本导航智能体，推动具身导航向可扩展、可泛化、真实可用的方向发展。</p></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2510.08173">NavSpace: How Navigation Agents Follow Spatial Intelligence Instructions</a><p>本文针对现有导航基准偏重语义理解、缺乏对智能体空间感知与推理能力系统评估的问题，提出NavSpace基准并提出空间智能导航模型SNav。<br>
◆ NavSpace包含六类任务和1228个轨迹-指令对，专门用于探测导航智能体的空间智能。<br>
◆ 论文在该基准上全面评估了22个导航智能体，涵盖当前最先进的导航模型和多模态大语言模型。<br>
◆ 评估结果揭示了具身导航中空间智能的真实状况，弥补了以往基准的评估盲区。<br>
◆ 作者提出新模型SNav，在NavSpace基准和真实机器人测试中均优于现有导航智能体。<br>
◆ SNav为未来空间智能导航研究建立了强有力的基线。</p></td></tr>
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2603.08475">R2F: Repurposing Ray Frontiers for LLM-free Object Navigation</a><p>针对零样本开放词汇物体导航中依赖大模型反复查询导致延迟高、难以实时部署的问题，论文提出R2F框架，将射线前沿重新利用为无需LLM的导航范式。<br>
◆ 核心创新是把前沿区域重新解释为带方向条件的显式语义假设，直接作为导航目标，取代大模型的高层决策。<br>
◆ 将沿超范围射线累积的语言对齐特征稀疏存储在前沿，每个区域维护多个方向嵌入以编码可能的未见内容。<br>
◆ 导航由此简化为基于嵌入的前沿评分与目标跟踪，嵌入经典建图与规划流程，消除迭代式大模型推理。<br>
◆ 进一步提出R2F-VLN轻量扩展，仅用句法解析与关系验证处理自由形式语言指令，无需额外VLM或LLM组件。<br>
◆ Habitat-sim与真实机器人实验表明其零样本性能达到有竞争力的SOTA水平，且实现实时执行，运行速度较基于VLM的方案最高快6倍。</p></td></tr>
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2603.08007">ViSA-Enhanced Aerial VLN: A Visual-Spatial Reasoning Enhanced Framework for Aerial Vision-Language Navigation</a><p>针对现有空中视觉语言导航方法依赖检测与规划流水线、将开放词汇检测转化为离散文本场景图，导致空间推理能力不足和语言歧义的问题，本文提出ViSA增强框架，使视觉语言模型无需额外训练即可直接在图像平面上进行推理。<br>
◆ 设计了包含三阶段协作的架构，利用结构化视觉提示引导视觉语言模型进行直接空间推理。<br>
◆ 无需额外训练或构建复杂中间表征，规避了传统离散场景图带来的信息损失与歧义。<br>
◆ 在CityNav基准上的综合评估表明，ViSA增强方法相比完全训练的SOTA方法成功率提升70.3%。<br>
◆ 结果说明该框架具备作为空中视觉语言导航系统骨干的巨大潜力。</p></td></tr>
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2603.07997">CMMR-VLN: Vision-and-Language Navigation via Continual Multimodal Memory Retrieval</a><p>针对现有基于大语言模型的视觉语言导航缺乏选择性调用先验经验能力、在长程陌生场景中表现受限的问题，本文提出CMMR-VLN框架，为LLM智能体赋予结构化记忆与反思能力。<br>
◆ 构建以全景视觉图像和显著地标为索引的多模态经验记忆，用于导航过程中检索相关经验。<br>
◆ 提出检索增强生成流程，模拟经验丰富的人类导航者利用先验知识的方式。<br>
◆ 引入基于反思的记忆更新策略，选择性存储完整成功路径以及失败案例中的关键初始错误。<br>
◆ 仿真测试中，相较NavGPT、MapGPT和DiscussNav，平均成功率分别提升52.9%、20.9%和20.9%。<br>
◆ 真实环境测试中，相较上述三个基线分别提升200%、50%和50%，表明该框架作为骨干VLN框架具有较大潜力。</p></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2603.03745">RAGNav: A Retrieval-Augmented Topological Reasoning Framework for Multi-Goal Visual-Language Navigation</a><p>针对多目标视觉语言导航中通用RAG易产生空间幻觉与规划漂移的问题，本文提出RAGNav框架，通过双基记忆系统将语义推理与物理结构相桥接。<br>
◆ 创新性构建双基记忆系统，融合底层拓扑地图维护物理连通性与高层语义森林实现分层环境抽象。<br>
◆ 提出锚点引导的条件检索机制，支持候选目标的快速筛选与语义噪声消除。<br>
◆ 引入拓扑邻居分数传播机制，利用拓扑邻域的物理关联进行语义校准，增强目标间可达性推理与顺序规划效率。<br>
◆ 实验结果表明RAGNav在复杂多目标导航任务中取得当前最优性能。</p></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2603.03739">PROSPECT: Unified Streaming Vision-Language Navigation via Semantic--Spatial Fusion and Latent Predictive Representation</a><p>针对MLLM在VLN中缺乏环境动态预测与空间结构建模的问题，PROSPECT提出统一流式导航智能体，将流式VLA策略与潜在预测表征学习相耦合，实现语义与空间融合的零样本导航。<br>
◆ 方法上采用CUT3R作为流式3D空间编码器生成长上下文绝对尺度空间特征，并通过交叉注意力与SigLIP语义特征融合。<br>
◆ 训练中引入可学习的流查询token，查询流式上下文并预测下一步2D与3D潜在特征（而非像素或显式模态），由冻结的SigLIP和CUT3R教师潜在空间监督。<br>
◆ 预测分支仅塑造内部表征而不增加推理开销，实现无额外成本的环境动态感知。<br>
◆ 在VLN-CE基准与真实机器人部署中达到SOTA性能，并在多样光照下展现更强的长程鲁棒性。</p></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2510.25191">SoraNav: Adaptive UAV Task-Centric Navigation via Zeroshot VLM Reasoning</a><p>本文针对无人机自然语言导航中零样本视觉语言模型空间推理不足、输出模糊且难以保证几何可行性的问题，提出SoraNav框架，实现面向任务的自适应无人机导航。<br>
◆ 提出多模态视觉标注（MVA），将3D几何先验直接编码进VLM的2D视觉输入，弥合空间与语义之间的鸿沟。<br>
◆ 设计自适应决策（ADM）策略，依据探索历史校验VLM建议，并在必要时无缝切换至基于几何的探索，避免死胡同与重复访问。<br>
◆ 在自研PX4微型无人机上完成真实部署，验证了框架的鲁棒性。<br>
◆ 2.5D场景下成功率提升25.7%、导航效率（SPL）提升17.3%；复杂3D场景下成功率提升39.3%、SPL提升24.7%，显著优于现有基线。</p></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2510.19655">LaViRA: Language-Vision-Robot Actions Translation for Zero-Shot Vision Language Navigation in Continuous Environments</a> · <a href="https://robo-lavira.github.io/lavira-zs-vln/">代码</a><p>本文针对零样本连续环境视觉语言导航中现有方法难以兼顾场景泛化与模型推理能力的问题，提出LaViRA框架，通过将动作分解为语言、视觉、机器人三层由粗到细的层级结构来实现导航。<br>
◆ 方法核心创新是模块化分解动作：语言动作负责高层规划，视觉动作负责中层感知定位，机器人动作负责底层控制，从而在每一阶段发挥不同规模多模态大语言模型的独特优势。<br>
◆ 该分解使系统兼具强推理、强感知定位与实用控制能力，避免了依赖环境特定路点预测器导致的泛化受限问题，也克服了导航过程中大模型推理能力利用不足的缺陷。<br>
◆ 在VLN-CE基准上，LaViRA显著超越现有最先进方法，在未见环境中展现出更优的泛化性能。<br>
◆ 框架同时保持透明性与高效性，便于真实世界部署，并提供了公开项目页面。</p></td></tr>
<tr><td>2026.03.03</td><td><a href="https://arxiv.org/pdf/2603.03024">MA-CoNav: A Master-Slave Multi-Agent Framework with Hierarchical Collaboration and Dual-Level Reflection for Long-Horizon Embodied VLN</a><p>本文针对单智能体在长程视觉语言导航中因认知过载导致的感知失真与决策漂移问题，提出主从式多智能体协作导航框架MA-CoNav。<br>
◆ 采用主从分层协作架构，将感知、规划、执行与记忆功能解耦并分配给专业化智能体，主智能体负责全局编排。<br>
◆ 从属智能体组明确分工：观测智能体生成环境描述，规划智能体负责任务分解与动态验证，执行智能体同步建图与动作，记忆智能体管理结构化经验。<br>
◆ 引入局部-全局双阶段反思机制，动态优化整个导航流程。<br>
◆ 在Limo Pro机器人采集的真实室内数据集上实验，全程未进行场景特定微调，结果在多项指标上全面优于现有主流VLN方法。</p></td></tr>
<tr><td>2026.03.02</td><td><a href="https://arxiv.org/pdf/2603.01477">SFCo-Nav: Efficient Zero-Shot Visual Language Navigation via Collaboration of Slow LLM and Fast Attributed Graph Alignment</a><p>针对零样本视觉语言导航中逐步VLM-LLM推理导致的高延迟与计算开销问题，SFCo-Nav提出一种受慢快认知协作启发的零样本VLN框架，通过慢速LLM规划器与快速反应式导航器的异步协作实现高效导航。<br>
◆ 慢速LLM规划器生成战略性子目标链，每个子目标关联一个想象物体图，提供高层语义引导。<br>
◆ 快速反应式导航器负责实时构建感知物体图并执行子目标，承担低层高频决策。<br>
◆ 轻量异步慢快桥接模块对齐结构化的属性想象图与感知图以估计导航置信度，仅在必要时触发慢速LLM规划器，这是首个支持按内部置信度异步触发LLM的慢快协作零样本VLN系统。<br>
◆ 在R2R和REVERIE基准上，SFCo-Nav达到或超过先前最优零样本VLN成功率，同时每条轨迹总token消耗降低50%以上，运行速度提升3.5倍以上。<br>
◆ 在酒店套房的腿式机器人上完成实机演示，验证了其在室内环境中的高效性与实用性。</p></td></tr>
<tr><td>2026.03.02</td><td><a href="https://arxiv.org/pdf/2504.08806">Endowing Embodied Agents with Spatial Reasoning Capabilities for Vision-and-Language Navigation</a><p>针对模拟环境中VLN能力迁移到真实场景时出现严重空间幻觉、机器人失去有效空间感知的问题，论文提出仿生空间认知导航框架BrainNav，受生物空间认知理论与认知地图理论启发。<br>
◆ 框架融合双地图（坐标地图与拓扑地图）和双朝向（相对朝向与绝对朝向）策略，通过动态场景捕捉与路径规划实现实时导航。<br>
◆ 设计五个核心模块——海马记忆枢纽、视觉皮层感知引擎、顶叶空间构建器、前额叶决策中心和小脑运动执行单元，模拟生物认知功能以降低空间幻觉并增强适应性。<br>
◆ 在零样本真实实验室环境中使用Limo Pro机器人进行验证，BrainNav兼容GPT-4，无需微调即超越现有SOTA的VLN-CE方法。<br>
◆ 创新点在于将生物空间认知机制系统化嵌入具身智能体，以双地图与双朝向协同解决真实场景空间感知退化问题。</p></td></tr>
<tr><td>2026.03.01</td><td><a href="https://arxiv.org/pdf/2502.18041">Openfly: A comprehensive platform for aerial vision-language navigation</a><p>该论文针对室外空中视觉语言导航缺乏基准数据的问题，提出OpenFly平台，集成多种渲染引擎、自动化工具链、大规模数据集及导航模型OpenFly-Agent。<br>
◆ 平台整合Unreal Engine、GTA V、Google Earth和3D高斯泼溅等多种渲染引擎，其中3D高斯泼溅支持真实到仿真渲染，提升了环境真实感。<br>
◆ 开发高度自动化的空中VLN数据采集工具链，涵盖点云获取、场景语义分割、飞行轨迹生成和指令生成等环节。<br>
◆ 基于该工具链构建大规模空中VLN数据集，包含10万条轨迹，覆盖18个场景中不同高度和长度的飞行任务。<br>
◆ 提出关键帧感知的导航模型OpenFly-Agent，在飞行过程中重点关注关键观测信息。<br>
◆ 通过大量实验评估近期多种VLN方法，验证了OpenFly平台和OpenFly-Agent的优越性，且工具链、数据集和代码将开源。</p></td></tr>
<tr><td>2026.02.27</td><td><a href="https://arxiv.org/pdf/2602.23937">Enhancing Vision-Language Navigation with Multimodal Event Knowledge from Real-World Indoor Tour Videos</a><p>本文针对视觉语言导航中粗粒度指令与长程推理难题，提出以事件为中心的多模态知识增强策略，通过挖掘真实室内视频中的事件知识并融合特征来提升导航性能。<br>
◆ 构建了首个大规模多模态时空知识图谱YE-KG，包含超过8.6万个节点和8.3万条边，来源于真实室内导览视频。<br>
◆ 利用多模态大语言模型（LLaVa、GPT4）将非结构化视频流抽取为结构化的语义-动作-效果事件，作为显式情景记忆。<br>
◆ 提出STE-VLN模型，通过由粗到细的分层检索机制将知识图谱集成到导航模型中，使智能体能够检索因果事件序列并与自我中心视觉观测动态融合。<br>
◆ 在REVERIE、R2R和R2R-CE三个基准上验证了事件中心策略的有效性，在多种动作空间下均优于当前最先进方法。<br>
◆ 论文公开了数据和代码，为后续研究提供了可复现的资源支持。</p></td></tr>
<tr><td>2026.02.25</td><td><a href="https://arxiv.org/pdf/2509.22548">JanusVLN: Decoupling Semantics and Spatiality with Dual Implicit Memory for Vision-Language Navigation</a> · <a href="https://miv-xjtu.github.io/JanusVLN.github.io/">代码</a><p>本文针对现有视觉语言导航方法依赖显式语义记忆导致空间信息丢失、计算冗余和内存膨胀的问题，提出JanusVLN框架，以双隐式神经记忆分别建模空间几何与视觉语义信息。<br>
◆ 框架将多模态大语言模型扩展以融合空间几何编码器的3D先验知识，增强仅基于RGB输入的空间推理能力。<br>
◆ 将空间几何与视觉语义编码器的历史键值缓存构建为双隐式记忆，仅保留初始与滑动窗口token的KV，避免冗余计算并实现高效增量更新。<br>
◆ 实验表明JanusVLN超越20余种近期方法达到SOTA，成功率较使用多数据类型输入的方法提升10.5-35.5，较使用更多RGB训练数据的方法提升3.6-10.8。<br>
◆ 该双隐式神经记忆作为新范式，为未来视觉语言导航研究探索了有前景的新方向。</p></td></tr>
<tr><td>2026.02.20</td><td><a href="https://arxiv.org/pdf/2602.18424">CapNav: Benchmarking Vision Language Models on Capability-conditioned Indoor Navigation</a> · <a href="https://github.com/makeabilitylab/CapNav">代码</a><p>本文针对现有视觉语言导航评测忽略智能体移动能力约束的问题，提出CapNav基准，用能力条件化室内导航任务评估视觉语言模型。<br>
◆ 构建CapNav基准，定义五类代表性人与机器人智能体，每类标注物理尺寸、移动能力与环境交互能力，让导航决策受智能体能力约束。<br>
◆ 提供45个真实室内场景、473个导航任务和2365个问答对，用于测试模型能否依据智能体能力在室内环境中完成通行与决策。<br>
◆ 评测13个现代视觉语言模型，发现随着移动约束收紧，模型导航性能急剧下降，即使最先进模型也难以处理需要空间维度推理的障碍类型。<br>
◆ 结论讨论能力感知导航的意义，并指出未来视觉语言模型在具身空间推理方面的发展机会，基准已开源。</p></td></tr>
<tr><td>2026.02.20</td><td><a href="https://arxiv.org/pdf/2507.08831">View Invariant Learning for Vision-Language Navigation in Continuous Environments</a> · <a href="https://github.com/realjoshqsun/V2-VLNCE">代码</a><p>论文针对连续环境视觉语言导航（VLNCE）中现有方法对相机视角变化敏感的问题，提出更通用的V²-VLNCE场景及视角不变后训练框架VIL，使现有导航策略对相机高度和视角变化更鲁棒。<br>
◆ 方法上采用对比学习框架学习稀疏且视角不变的特征表示。<br>
◆ 引入教师-学生框架改进航点预测模块，由视角依赖的教师模型向视角不变的学生模型蒸馏知识。<br>
◆ 采用端到端训练范式联合优化各组件，可作为即插即用的后训练方法。<br>
◆ 在R2R-CE和RxR-CE两个标准数据集上，V²-VLNCE场景下成功率比现有最优方法提升8-15%。<br>
◆ 在标准VLNCE设置下性能不降反升，RxR-CE数据集上所有指标均达最优。<br>
◆ 在模拟真实机器人相机配置及两个物理环境的实机验证中均表现出一致性能提升。</p></td></tr>
<tr><td>2026.02.17</td><td><a href="https://arxiv.org/pdf/2602.15724">Learning to Retrieve Navigable Candidates for Efficient Vision-and-Language Navigation</a><p>论文针对基于LLM的视觉语言导航中决策效率低、需重复理解指令并推理冗长候选方向的问题，提出一种不修改或微调底层语言模型的检索增强框架。<br>
◆ 方法包含两个互补层次的检索：回合级使用指令嵌入检索器选取语义相似的成功导航轨迹作为上下文示例，为指令 grounding 提供任务先验。<br>
◆ 步骤级使用模仿学习训练的候选检索器在LLM推理前剪除无关可导航方向，降低动作歧义和提示复杂度。<br>
◆ 两个检索模块均轻量、模块化，且独立于LLM训练，无需改动语言模型本身。<br>
◆ 在Room-to-Room基准上，方法在已见和未见环境中均一致提升了成功率、Oracle成功率和SPL。<br>
◆ 消融实验表明指令级示例检索与候选剪枝分别对全局引导和逐步决策效率带来互补收益，说明检索增强决策支持是提升LLM导航的有效且可扩展策略。</p></td></tr>
<tr><td>2026.02.10</td><td><a href="https://arxiv.org/pdf/2602.09657">AutoFly: Vision-Language-Action Model for UAV Autonomous Navigation in the Wild</a><p>本文针对真实户外未知环境中无人机缺乏精细导航指令、需依靠粗粒度引导自主规划避障的问题，提出端到端视觉-语言-动作模型AutoFly。<br>
◆ 方法上引入伪深度编码器，从RGB输入中提取深度感知特征以增强空间推理能力。<br>
◆ 采用渐进式两阶段训练策略，有效对齐视觉、深度与语言表征同动作策略。<br>
◆ 构建新型自主导航数据集，将范式从指令跟随转向自主行为建模，强调连续避障、自主规划与识别流程并整合真实世界数据。<br>
◆ 实验表明AutoFly相比当前最优VLA基线成功率提升3.9%，且在仿真与真实环境中表现一致。</p></td></tr>
<tr><td>2026.02.07</td><td><a href="https://arxiv.org/pdf/2511.18845">UNeMo: Collaborative Visual-Language Reasoning and Navigation via a Multimodal World Model</a><p>本文针对视觉语言导航中推理局限于语言模态且推理模块与导航策略分离优化的问题，提出UNeMo框架实现视觉状态推理与导航决策的协同优化。<br>
◆ 提出多模态世界模型MWM，以视觉特征、语言指令和导航动作为输入，联合预测后续视觉状态，实现跨模态推理。<br>
◆ 设计层级预测-反馈机制HPN，第一层用当前视觉语言特征生成动作，MWM推断动作后视觉状态以指导第二层精细决策。<br>
◆ 形成动态双向促进机制，MWM推理优化导航策略，策略决策反馈提升MWM推理准确性。<br>
◆ 在R2R和REVERIE数据集上，未见场景导航准确率分别超越最先进方法2.1%和0.7%，验证了有效性。</p></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06356">Nipping the Drift in the Bud: Retrospective Rectification for Robust Vision-Language Navigation</a><p>本文针对视觉语言导航模仿学习中的暴露偏差及现有DAgger类方法引发的指令-状态错位问题，提出在线框架BudVLN，通过构建匹配当前状态分布的监督信号来缓解分布偏移。<br>
◆ 识别出指令-状态错位这一关键局限：从偏离轨迹状态强制学习恢复动作会产生与原指令语义冲突的监督信号。<br>
◆ 提出在线框架BudVLN，从同策略 rollout 中学习，使监督信号与当前状态分布对齐。<br>
◆ 设计回顾性校正机制，结合反事实重锚定与决策条件监督合成，利用测地线 oracle 从有效历史状态出发合成纠正轨迹，保证语义一致性。<br>
◆ 在R2R-CE和RxR-CE基准上实验表明，BudVLN持续缓解分布偏移，并在成功率和SPL上均达到最先进性能。</p></td></tr>
<tr><td>2026.02.05</td><td><a href="https://arxiv.org/pdf/2602.05789">Allocentric Perceiver: Disentangling Allocentric Reasoning from Egocentric Visual Priors via Frame Instantiation</a><p>本文针对视觉语言模型在需要显式视角转换的他心空间查询上表现脆弱的问题，提出免训练策略Allocentric Perceiver。<br>
◆ 方法核心是利用现成几何专家从单张或多张图像中恢复度量三维状态，再根据指令语义意图实例化查询条件的他心参考系。<br>
◆ 通过确定性地将重建几何变换到目标坐标系，并以结构化、几何接地的表征提示主干VLM，将心理旋转从隐式推理转移到显式计算。<br>
◆ 在多个主干模型家族和空间推理基准上评估，他心任务获得约10%的一致且显著提升，同时保持较强的自我中心性能。<br>
◆ 结果超越空间感知微调模型以及当前最优的开源和专有模型，验证了该免训练策略的有效性与通用性。</p></td></tr>
<tr><td>2026.02.05</td><td><a href="https://arxiv.org/pdf/2602.05552">VLN-Pilot: Large Vision-Language Model as an Autonomous Indoor Drone Operator</a><p>本文针对GPS拒止室内环境下无人机自主导航问题，提出VLN-Pilot框架，让大型视觉语言模型充当“人类飞行员”角色，通过多模态推理理解自然语言指令并规划执行飞行轨迹。<br>
◆ 方法上，VLN-Pilot将语言驱动的语义理解与视觉感知相结合，突破传统基于规则或几何路径规划的限制，实现上下文感知的高层飞行行为，且几乎无需任务特定工程。<br>
◆ 框架支持全自主指令跟随，能推理空间关系、避障并对突发事件动态响应，替代传统人工遥控飞行员。<br>
◆ 在自建逼真室内仿真基准上验证，VLLM驱动的智能体在复杂指令跟随任务（含多语义目标的长程导航）中取得高成功率。<br>
◆ 实验表明该方法可显著降低操作员工作负荷，提升受限室内环境下的安全性与任务灵活性，为巡检、搜救和设施监控等场景提供可扩展的人性化无人机控制方案。</p></td></tr>
<tr><td>2026.02.04</td><td><a href="https://arxiv.org/pdf/2512.10322">User-Feedback-Driven Adaptation for Vision-and-Language Navigation</a><p>本文针对离线训练后视觉语言导航智能体缺乏可靠监督、环境驱动自监督信号噪声大且易放大错误的问题，提出以用户反馈（回合级成功确认与目标级纠正）作为主要通用监督信号的范式转变及相应学习框架。<br>
◆ 提出用户反馈驱动的学习范式，利用意图对齐且原位一致的用户反馈替代内部置信度信号，直接纠正智能体与指令的脱节。<br>
◆ 设计拓扑感知轨迹构建流程，在增量构建的拓扑图上生成可行路径，将稀疏的目标级纠正提升为稠密的路径级监督，实现无需逐步示范的样本高效模仿学习。<br>
◆ 开发持久记忆库机制用于热启动初始化，支持跨导航会话复用已获取的拓扑结构与缓存表示。<br>
◆ 在GSA-R2R基准上实验表明，该方法能将稀疏交互转化为鲁棒监督，持续优于环境驱动基线，并在多样指令风格下展现强适应性。</p></td></tr>
<tr><td>2026.01.29</td><td><a href="https://arxiv.org/pdf/2601.21751">Dynamic Topology Awareness: Breaking the Granularity Rigidity in Vision-Language Navigation</a> · <a href="https://github.com/shannanshouyin/DGNav">代码</a><p>本文针对连续环境视觉语言导航中现有拓扑规划方法因固定几何阈值采样导致“粒度刚性”的问题，提出动态拓扑导航框架DGNav，通过上下文感知机制实时调节地图密度与连通性。<br>
◆ 提出场景感知自适应策略，依据预测航点的离散程度动态调整图构建阈值，在复杂环境中实现“按需加密”。<br>
◆ 设计动态图Transformer，融合视觉、语言与几何线索重建图连通性并生成动态边权重，以过滤拓扑噪声并增强指令遵循。<br>
◆ 在R2R-CE和RxR-CE基准上实验表明，DGNav具有更优导航性能与强泛化能力。<br>
◆ 消融实验证实该框架在导航效率与安全探索之间实现了最优权衡。</p></td></tr>
<tr><td>2026.01.27</td><td><a href="https://arxiv.org/pdf/2405.07060">Memory-Maze: Scenario Driven Visual Language Navigation Benchmark for Guiding Blind People</a><p>论文针对现有视觉语言导航模型难以理解盲人引路场景中源于人类记忆、常含停顿错误和细节遗漏的路线指令这一问题，提出了模拟盲人问路场景的Memory-Maze基准。<br>
◆ 构建了迷宫式结构化虚拟环境，并采集了来自人类记忆的新型路线指令数据，填补了现有基准缺乏自然环境中记忆型指令的空白。<br>
◆ 分析表明，记忆型指令数据比传统指令更长，用词更加多样。<br>
◆ 通过评估最先进模型及作者提出的模块化感知与控制基线模型，证明了处理记忆型指令中的错误与歧义具有挑战性。</p></td></tr>
<tr><td>2026.01.26</td><td><a href="https://arxiv.org/pdf/2601.18492">DV-VLN: Dual Verification for Reliable LLM-Based Vision-and-Language Navigation</a> · <a href="https://github.com/PlumJun/DV-VLN">代码</a><p>本文针对LLM-based视觉语言导航中单次动作决策易受局部不匹配和中间推理误差影响、导致误差累积与可靠性下降的问题，提出DV-VLN框架，采用“先生成再验证”范式提升导航可靠性。<br>
◆ 方法上，先对开源LLaMA-2骨干进行参数高效的域内适配，生成结构化的导航思维链。<br>
◆ 提出双通道验证机制：真假验证（TFV）与掩码实体验证（MEV），从两个互补角度检验候选动作。<br>
◆ 通过聚合多次采样中的验证成功次数来选择动作，并给出可解释的评分用于重排序。<br>
◆ 在R2R、RxR英文子集和REVERIE上，DV-VLN稳定优于直接预测和仅采样基线。<br>
◆ 在纯语言VLN智能体中取得有竞争力的性能，并与多种跨模态系统相比展现出良好前景。</p></td></tr>
<tr><td>2026.01.23</td><td><a href="https://arxiv.org/pdf/2601.13976">FantasyVLN: Unified Multimodal Chain-of-Thought Reasoning for Vision-Language Navigation</a><p>FantasyVLN针对现有视觉语言导航中显式思维链（CoT）方法存在的空间 grounding 不足、标注稀疏易过拟合以及多模态 CoT 生成想象视觉导致 token 膨胀、难以实时导航的问题，提出一种统一的隐式推理框架，在不增加显式 token 开销的前提下保留 CoT 推理收益。<br>
◆ 方法上，利用预训练的视觉自回归模型（VAR）将想象视觉 token 编码到紧凑的潜在空间，用于 CoT 推理训练。<br>
◆ 提出统一的 multi-CoT 策略，使模型在文本、视觉和多模态 CoT 三种模式下联合学习推理表示。<br>
◆ 推理阶段模型直接完成指令到动作的映射，同时仍受益于推理感知的表征，实现推理感知与实时导航的兼顾。<br>
◆ 在 LH-VLN 数据集上的大量实验表明，该方法在提升成功率与效率的同时，相较显式 CoT 方法将推理延迟降低了一个数量级。</p></td></tr>
<tr><td>2026.01.23</td><td><a href="https://arxiv.org/pdf/2512.10360">CLASH: Collaborative Large-Small Hierarchical Framework for Continuous Vision-and-Language Navigation</a><p>本文针对视觉语言导航中大型模型推理强但任务表现不及专用小模型的问题，提出CLASH协作大小模型分层框架用于连续环境导航。<br>
◆ 设计反应式小模型规划器（RSMP），采用基于因果学习的双分支架构提升泛化能力。<br>
◆ 构建反思式大模型推理器（RLMR），利用全景视觉提示与思维链推理实现可解释的空间理解与导航。<br>
◆ 提出不确定性感知协作机制（UCM），自适应融合大小模型的决策输出。<br>
◆ 避障方面，仿真中用完全可学习的点目标策略替代规则控制器，实机部署中设计基于LiDAR的聚类模块生成可通行航点并配合在线SLAM局部控制器。<br>
◆ 在VLN-CE榜单取得第一名的最优结果，test-unseen集上SR和SPL显著超越此前最优方法，真实世界实验验证了其鲁棒性与有效性。</p></td></tr>
<tr><td>2026.01.23</td><td><a href="https://arxiv.org/pdf/2512.10046">SimWorld-Robotics: Synthesizing Photorealistic and Dynamic Urban Environments for Multimodal Robot Navigation and Collaboration</a><p>本文针对通用机器人研究集中于室内场景、缺乏大规模真实城市环境仿真平台的问题，提出基于Unreal Engine 5的SimWorld-Robotics仿真平台，用于城市环境中的多模态机器人导航与协作研究。<br>
◆ 平台通过程序化生成无限数量的逼真城市场景，并填充行人和交通系统等动态元素，在真实感、复杂度和可扩展性上超越已有城市仿真。<br>
◆ 平台支持多机器人控制与通信，为多智能体协作研究提供基础能力。<br>
◆ 构建了两个挑战性基准：多模态指令跟随任务（机器人在行人和交通中按视觉语言导航指令到达目的地）和多智能体搜索任务（两个机器人通过通信协作定位并会合）。<br>
◆ 两个基准综合评估多模态指令落地、大环境三维空间推理、含人车环境下的安全长程导航、多机器人协作和具身通信等关键能力。<br>
◆ 实验表明当前先进模型（包括视觉语言模型）在这些任务上表现不佳，缺乏城市环境所需的稳健感知、推理与规划能力。</p></td></tr>
<tr><td>2026.01.19</td><td><a href="https://arxiv.org/pdf/2601.12766">Spatial-VLN: Zero-Shot Vision-and-Language Navigation With Explicit Spatial Perception and Exploration</a> · <a href="https://yueluhhxx.github.io/Spatial-VLN-web/">代码</a><p>本文针对零样本视觉语言导航在连续环境中空间感知不足的问题，提出Spatial-VLN感知引导探索框架，通过显式空间感知与探索机制应对门交互、多房间导航和模糊指令执行三类空间挑战。<br>
◆ 提出空间感知增强模块，融合全景滤波与门/区域专用专家，生成跨视角一致的空间连贯感知表征。<br>
◆ 设计探索式多专家推理模块，利用并行LLM专家分别处理航点级语义与区域级空间转移，并在专家预测分歧时触发查询探索机制主动探测关键区域以消解感知歧义。<br>
◆ 在VLN-CE基准上仅使用低成本LLM即取得最先进性能。<br>
◆ 引入基于价值的航点采样策略有效弥合Sim2Real差距，真实世界实验验证了框架在复杂环境中的泛化性与鲁棒性。</p></td></tr>
<tr><td>2026.01.12</td><td><a href="https://arxiv.org/pdf/2601.07375">GROKE: Vision-Free Navigation Instruction Evaluation via Graph Reasoning on OpenStreetMap</a><p>本文针对导航指令评估中传统指标无法衡量空间指令功能效用、视觉仿真评估成本高且受感知误差干扰的问题，提出GROKE——一个基于OpenStreetMap、无需视觉与训练的分层LLM图推理评估框架。<br>
◆ 方法上采用分层架构，结合子指令规划与拓扑图导航，利用OSM可见地标与拓扑结构进行功能可导航性评估。<br>
◆ 通过系统消融实验证明，结构化JSON与文本格式的空间信息显著优于网格化与视觉图表示。<br>
◆ 在Map2Seq数据集上，相比启发式与采样基线，导航误差降低68.5%。<br>
◆ 以代理指标（执行成功率、轨迹保真度、决策模式）刻画指令功能可导航性，形成可扩展、可解释的无视觉依赖评估范式。</p></td></tr>
<tr><td>2026.01.11</td><td><a href="https://arxiv.org/pdf/2601.06806">SpatialNav: Leveraging Spatial Scene Graphs for Zero-Shot Vision-and-Language Navigation</a><p>论文针对零样本视觉语言导航智能体缺乏空间知识、探索效率低的问题，提出先充分探索环境并构建空间场景图SSG以显式捕获全局空间结构与语义，并基于此设计零样本导航智能体SpatialNav。<br>
◆ 方法要点一：构建空间场景图SSG，显式编码已探索环境的全局空间结构与语义信息。<br>
◆ 方法要点二：SpatialNav集成以智能体为中心的空间地图、罗盘对齐的视觉表示和远程目标定位策略，实现高效导航。<br>
◆ 实验结果一：在离散和连续环境中均显著优于现有零样本智能体。<br>
◆ 实验结果二：明显缩小了与最先进学习型方法之间的性能差距，凸显全局空间表示对可泛化导航的重要性。</p></td></tr>
<tr><td>2026.01.08</td><td><a href="https://arxiv.org/pdf/2601.04699">SeqWalker: Sequential-Horizon Vision-and-Language Navigation with Hierarchical Planning</a><p>本文针对序贯视界视觉语言导航（SH-VLN）中多任务长指令导致的信息过载与性能下降问题，提出基于分层规划框架的导航模型SeqWalker。<br>
◆ 提出高层规划器，根据智能体当前视觉观察动态从全局指令中选取上下文相关的子指令，降低认知负荷。<br>
◆ 提出底层规划器，引入探索-验证策略，利用指令内在逻辑结构进行轨迹纠错。<br>
◆ 扩展IVLN数据集并建立新的SH-VLN评测基准，填补该场景的评估空白。<br>
◆ 大量实验表明SeqWalker在SH-VLN任务上优于现有模型，验证了分层规划与探索-验证策略的有效性。</p></td></tr>
<tr><td>2026.01.06</td><td><a href="https://arxiv.org/pdf/2512.24851">VLN-MME: Diagnosing MLLMs as Language-guided Visual Navigation agents</a><p>论文针对多模态大模型作为语言引导视觉导航智能体的能力缺乏系统评估的问题，提出了统一可扩展的评测框架VLN-MME，将传统导航数据集桥接为标准化基准以零样本方式探测MLLM。<br>
◆ 框架采用高度模块化、易访问的设计，简化评测流程，支持跨不同MLLM架构、智能体设计和导航任务的结构化比较与组件级消融实验。<br>
◆ 实验发现，用思维链推理和自我反思增强基线智能体反而导致性能意外下降。<br>
◆ 这表明MLLM在具身导航中上下文感知能力差，虽能遵循指令并组织输出，但三维空间推理保真度低。<br>
◆ 该工作为系统评估通用MLLM在具身导航中的表现奠定基础，揭示了其序列决策能力的局限，并为MLLM作为具身智能体的后训练提供重要指导。</p></td></tr>
<tr><td>2026.01.06</td><td><a href="https://arxiv.org/pdf/2411.18539">AdaVLN: Towards Visual Language Navigation in Continuous Indoor Environments with Moving Humans</a><p>论文针对传统视觉语言导航仅考虑静态环境、忽视真实场景中动态行人障碍的问题，提出自适应视觉语言导航任务AdaVLN，并构建配套仿真器与数据集以缩小仿真到现实的差距。<br>
◆ 提出AdaVLN任务扩展，要求机器人在含动态移动人类障碍的复杂三维室内环境中依据自然语言指令导航，更贴近真实世界场景。<br>
◆ 发布AdaVLN仿真器，支持将完整动画人体模型直接嵌入Matterport3D等常用数据集，便于构建动态障碍环境。<br>
◆ 为导航任务和仿真器引入“冻结时间”机制，在智能体推理期间暂停世界状态更新，确保不同硬件下比较公平且实验可复现。<br>
◆ 发布AdaR2R数据集，为动态人类障碍下的视觉语言导航研究提供标准化评测基准。<br>
◆ 在多个基线模型上进行评估，分析了AdaVLN引入的独特挑战，并展示了其弥合VLN研究仿真到现实差距的潜力。</p></td></tr>
<tr><td>2026.01.05</td><td><a href="https://arxiv.org/pdf/2601.01872">CausalNav: A Long-term Embodied Navigation System for Autonomous Mobile Robots in Dynamic Outdoor Scenarios</a><p>本文针对大规模户外动态环境中语言引导自主导航的语义推理、动态适应与长期稳定性难题，提出首个面向动态户外环境的场景图语义导航框架CausalNav。<br>
◆ 利用大语言模型构建多层级语义场景图（Embodied Graph），分层融合粗粒度地图数据与细粒度物体实体，形成可检索知识库。<br>
◆ 将场景图作为检索增强生成（RAG）的知识源，支持开放词汇查询下的语义导航与长程规划。<br>
◆ 融合实时感知与离线地图数据，使场景图能在不同空间粒度上支撑动态户外环境的鲁棒导航。<br>
◆ 在场景图构建与分层规划模块中显式处理动态物体，并在时间窗口内持续更新场景图以反映环境变化、支持实时语义导航。<br>
◆ 仿真与真实环境实验均表明，该方法在鲁棒性和效率上优于现有方案。</p></td></tr>
<tr><td>2026.01.01</td><td><a href="https://arxiv.org/pdf/2512.03958">MDE-AgriVLN: Agricultural Vision-and-Language Navigation with Monocular Depth Estimation</a> · <a href="https://github.com/AlexTraveling/MDE-AgriVLN">代码</a><p>本文针对农业机器人单目视觉空间感知受限的问题，提出MDE-AgriVLN方法，通过单目深度估计从RGB图像生成深度特征以辅助多模态导航决策。<br>
◆ 提出MDE模块，从单目RGB图像中生成深度特征，弥补农业机器人缺乏双目视觉的空间感知不足。<br>
◆ 将深度特征融入多模态推理决策流程，增强语言指令引导下的导航决策能力。<br>
◆ 在A2A农业视觉语言导航基准上验证，成功率从0.23提升至0.32，导航误差从4.43米降至4.08米。<br>
◆ 在农业VLN领域取得当前最优性能，代码已开源。</p></td></tr>
<tr><td>2025.12.26</td><td><a href="https://arxiv.org/pdf/2512.22010">LongFly: Long-Horizon UAV Vision-and-Language Navigation with Spatiotemporal Context Integration</a><p>针对长时程无人机视觉语言导航中时空上下文建模困难、语义对齐不准和路径规划不稳的问题，本文提出LongFly时空上下文建模框架，将碎片化历史数据转化为结构化紧凑表示。<br>
◆ 提出基于槽位的历史图像压缩模块，动态将多视角历史观测蒸馏为固定长度上下文表示，降低冗余与信息密度。<br>
◆ 设计时空轨迹编码模块，同时捕获无人机轨迹的时间动态与空间结构，增强长时程轨迹表征能力。<br>
◆ 构建提示引导的多模态融合模块，将历史时空上下文与当前观测整合，支持时间推理与稳健航点预测。<br>
◆ 实验表明LongFly在成功率上超越现有最优无人机VLN基线7.89%，在路径长度加权成功率上提升6.33%。<br>
◆ 该性能优势在已见与未见环境中均保持一致，验证了框架的泛化性与稳定性。</p></td></tr>
<tr><td>2025.12.24</td><td><a href="https://arxiv.org/pdf/2512.20940">ETP-R1: Evolving Topological Planning with Reinforcement Fine-tuning for Vision-Language Navigation in Continuous Environments</a> · <a href="https://github.com/Cepillar/ETP-R1">代码</a><p>本文针对图式VLN-CE方法在大规模数据利用与先进训练范式上落后于LVLM方法的问题，提出ETP-R1框架，将数据扩展与强化微调范式引入图式VLN-CE模型。<br>
◆ 利用Gemini API构建高质量大规模预训练数据集，包含多样、低幻觉的拓扑轨迹指令，为图式策略提供语言到拓扑路径的丰富监督。<br>
◆ 统一R2R与RxR任务数据进行联合预训练，进一步夯实模型基础。<br>
◆ 提出三阶段训练范式，并首次将基于GRPO算法的闭环在线强化微调应用于图式VLN-CE模型。<br>
◆ 在R2R-CE和RxR-CE基准上所有主要指标均取得新的最先进性能，验证了方法的有效性。</p></td></tr>
<tr><td>2025.12.22</td><td><a href="https://arxiv.org/pdf/2512.19024">IndoorUAV: Benchmarking Vision-Language UAV Navigation in Continuous Indoor Environments</a><p>本文针对室内无人机视觉语言导航研究不足的问题，提出IndoorUAV基准与配套导航方法。<br>
◆ 基于Habitat模拟器构建了超过1000个多样化室内3D场景，并模拟真实无人机飞行动力学采集导航轨迹。<br>
◆ 设计了自动化标注流水线，为每条轨迹生成不同粒度的自然语言指令，共获得超过16000条高质量轨迹。<br>
◆ 构建了面向长时程导航的IndoorUAV-VLN子集，并通过语义显著关键帧切分与指令重生成形成面向短时程规划的IndoorUAV-VLA子集。<br>
◆ 提出IndoorUAV-Agent导航模型，利用任务分解与多模态推理完成室内无人机视觉语言导航。</p></td></tr>
<tr><td>2025.12.22</td><td><a href="https://arxiv.org/pdf/2512.19021">VLNVerse: A Benchmark for Vision-Language Navigation with Versatile, Embodied, Realistic Simulation and Evaluation</a><p>针对现有视觉语言导航基准局限于固定小规模数据集、物理仿真简陋、任务碎片化且数据规模难以满足大模型预训练需求的问题，本文提出大规模可扩展基准VLNVerse，将VLN重新定义为可扩展的全栈具身AI问题。<br>
◆ 通用性：将此前碎片化的多项VLN任务统一到单一框架中，并提供可扩展的工具包供研究者使用。<br>
◆ 具身性：摒弃不可触摸、可瞬移的“幽灵”智能体，支持全运动学，并依托稳健物理引擎实现逼真仿真。<br>
◆ 利用该基准的规模与多样性，对从经典模型到基于MLLM的智能体等现有方法开展全面评估。<br>
◆ 提出一种新颖的统一多任务模型，能够处理基准内的所有任务。<br>
◆ 旨在缩小仿真导航与现实世界泛化之间的差距，为社区提供推动可扩展、通用具身移动智能体研究的关键工具。</p></td></tr>
<tr><td>2025.12.20</td><td><a href="https://arxiv.org/pdf/2511.13524">FreeAskWorld: An Interactive and Closed-Loop Simulator for Human-Centric Embodied AI</a><p>针对具身智能仿真平台难以刻画以人为中心的复杂社会行为的问题，论文提出FreeAskWorld交互式闭环仿真框架，融合大语言模型进行高层行为规划与语义交互，并基于意图与社交认知理论构建可扩展的人机仿真环境。<br>
◆ 引入模块化数据生成流水线，支持多样化具身任务并生成可扩展的真实人机交互仿真场景。<br>
◆ 将经典视觉语言导航任务扩展为交互增强的方向询问设定，使智能体能够主动寻求并理解导航指引。<br>
◆ 公开大规模基准数据集，包含重建环境、六类任务、16类核心物体、63429个标注样本帧及超过17小时交互数据。<br>
◆ 在开环与闭环设置下对VLN模型和人类参与者进行基准测试，微调后的模型在语义理解与交互能力上优于原始模型。<br>
◆ 提出交互本身可作为额外信息模态的重要观点，证明社会性仿真框架能推动具身智能向高层规划与自然人机交互发展。</p></td></tr>
<tr><td>2025.12.19</td><td><a href="https://arxiv.org/pdf/2512.18028">Embodied4C: Measuring What Matters for Embodied Vision-Language Navigation</a><p>本文针对现有视觉语言导航基准难以揭示具身性（平台、传感器配置与模态对齐）如何影响感知、推理与控制的问题，提出闭环基准Embodied4C，将其设计为具身推理的图灵测试。<br>
◆ 覆盖自动驾驶汽车、空中无人机和机械臂三类异构具身平台，包含约1.1K道单次推理问题和58个目标导向导航任务。<br>
◆ 联合评估语义、空间、时间与物理四个基础推理维度，并通过动态传感器配置和环境变化探测跨平台泛化能力。<br>
◆ 引入域外查询以针对抽象与跨情境推理，防止模型对特定具身平台过拟合。<br>
◆ 在十个先进视觉语言模型和四个具身控制基线上的评测表明，跨模态对齐与指令微调比模型规模更重要。<br>
◆ 空间与时间推理仍是可靠具身能力的主要瓶颈。</p></td></tr>
<tr><td>2025.12.17</td><td><a href="https://arxiv.org/pdf/2512.14222">History-Enhanced Two-Stage Transformer for Aerial Vision-and-Language Navigation</a><p>本文针对现有无人机空中视觉语言导航代理采用单一粒度框架、难以兼顾全局环境推理与局部场景理解的问题，提出历史增强两阶段Transformer（HETT）框架，通过由粗到细的导航流程融合两方面能力。<br>
◆ 第一阶段融合空间地标与历史上下文预测粗粒度目标位置，第二阶段通过细粒度视觉分析精炼动作。<br>
◆ 设计历史网格地图，将视觉特征动态聚合为结构化空间记忆，增强全面场景感知能力。<br>
◆ 人工精修CityNav数据集标注以提升数据质量。<br>
◆ 在精修后的CityNav数据集上，HETT取得显著性能提升，消融实验验证了各组件的有效性。</p></td></tr>
<tr><td>2025.12.15</td><td><a href="https://arxiv.org/pdf/2510.21307">Towards Physically Executable 3D Gaussian for Embodied Navigation</a><p>论文针对3D高斯泼溅缺乏细粒度语义和物理可执行性、难以支撑视觉语言导航的问题，提出SAGE-3D范式，将3DGS升级为语义与物理对齐的可执行导航环境。<br>
◆ 提出以物体为中心的语义 grounding 模块，为3DGS添加物体级细粒度标注，弥补语义缺失。<br>
◆ 设计物理感知执行联合模块，将碰撞物体嵌入3DGS并构建丰富物理接口，实现可执行性。<br>
◆ 发布InteriorGS数据集，包含1K个带物体标注的3DGS室内场景数据。<br>
◆ 推出SAGE-Bench，首个基于3DGS的VLN基准，含2M条VLN数据。<br>
◆ 实验表明3DGS场景数据更难收敛但泛化性强，在VLN-CE Unseen任务上将基线性能提升31%。</p></td></tr>
<tr><td>2025.12.15</td><td><a href="https://arxiv.org/pdf/2506.01950">DualMap: Online Open-Vocabulary Semantic Mapping for Natural Language Navigation in Dynamic Changing Scenes</a> · <a href="https://eku127.github.io/DualMap/">代码</a><p>DualMap针对动态变化场景中机器人开放词汇语义建图与自然语言导航问题，提出一种在线双地图语义建图系统，结合混合分割前端与双地图表示实现高效场景理解与目标导航。<br>
◆ 提出混合分割前端与物体级状态检查机制，省去先前方法所需的高成本3D物体合并，实现高效在线场景建图。<br>
◆ 设计双地图表示：全局抽象地图用于高层候选选择，局部具体地图用于精确到达目标，有效管理与更新环境动态变化。<br>
◆ 在仿真和真实场景实验中，于3D开放词汇分割、高效场景建图和在线语言引导导航方面均达到当前最优性能。</p></td></tr>
<tr><td>2025.12.14</td><td><a href="https://arxiv.org/pdf/2512.12622">D3D-VLP: Dynamic 3D Vision-Language-Planning Model for Embodied Grounding and Navigation</a><p>针对具身智能中端到端模型缺乏可解释性与显式3D推理、模块化系统忽视组件间协同的问题，本文提出动态3D视觉-语言-规划模型D3D-VLP，将规划、定位、导航与问答统一于单一3D-VLM与思维链流程。<br>
◆ 提出动态3D思维链（3D CoT），在单一模型中统一规划、定位、导航和问答，实现显式3D推理与可解释性。<br>
◆ 提出碎片化监督协同学习策略（SLFS），利用掩码自回归损失从海量部分标注混合数据中学习，使各CoT组件相互增强并隐式互相监督。<br>
◆ 构建大规模数据集，包含来自5K真实扫描和20K合成场景的1000万混合样本，兼容RL和DAgger等在线学习方法。<br>
◆ 在多个基准上取得最先进结果，包括视觉语言导航（R2R-CE、REVERIE-CE、NavRAG-CE）、目标导航（HM3D-OVON）及任务导向序列定位与导航（SG3D）。<br>
◆ 真实世界移动操作实验进一步验证了模型的有效性。</p></td></tr>
<tr><td>2025.12.09</td><td><a href="https://arxiv.org/pdf/2512.08186">Ground Slow, Move Fast: A Dual-System Foundation Model for Generalizable Vision-and-Language Navigation</a><p>针对现有视觉语言导航方法因端到端短视动作预测导致运动碎片化、高延迟和动态避障能力不足的问题，本文提出首个双系统VLN基础模型DualVLN，将高层推理与低层动作执行协同解耦。<br>
◆ 系统2为基于VLM的全局规划器，通过图像锚定推理“慢思考”预测中期航点目标，保持VLM的泛化能力。<br>
◆ 系统1为轻量级多模态条件扩散Transformer策略，利用显式像素目标和系统2的潜在特征“快执行”，生成平滑精确轨迹。<br>
◆ 双系统解耦训练使VLM保留泛化性，同时系统1实现可解释且有效的局部导航与实时自适应决策。<br>
◆ 在所有VLN基准上均超越已有方法，真实世界实验验证了长程规划鲁棒性与动态环境中的实时适应性。</p></td></tr>
<tr><td>2025.12.02</td><td><a href="https://arxiv.org/pdf/2504.09843">ST-Booster: An Iterative SpatioTemporal Perception Booster for Vision-and-Language Navigation in Continuous Environments</a><p>本文针对连续环境视觉语言导航中异质视觉记忆导致全局空间关联弱、三维重建累积误差引入结构噪声影响局部感知的问题，提出迭代式时空增强器ST-Booster，通过多粒度感知与指令感知推理提升导航性能。<br>
◆ 提出层级时空编码模块HSTE，用拓扑图编码长期全局记忆，用网格图捕捉短期局部细节。<br>
◆ 提出多粒度对齐融合模块MGAF，通过几何感知知识融合将双地图表示与指令对齐，并经预训练任务迭代精化表示。<br>
◆ 提出值引导航点生成模块VGWG，在推理阶段生成引导注意力热图，显式建模环境与指令相关性以优化航点选择。<br>
◆ 大量对比实验与性能分析表明，ST-Booster优于现有最先进方法，尤其在复杂、易受干扰的环境中表现突出。</p></td></tr>
<tr><td>2025.11.29</td><td><a href="https://arxiv.org/pdf/2511.07710">Cross Modal Fine-Grained Alignment via Granularity-Aware and Region-Uncertain Modeling</a><p>本文针对细粒度图文对齐中跨模态注意力噪声大、区域-词对应关系建模过于简化的问题，提出融合显著性感知、粒度感知与区域级不确定性建模的统一方法。<br>
◆ 指出现有方法缺乏稳健的模态内显著性评估机制，导致复杂场景泛化能力差。<br>
◆ 提出利用模态特定偏置识别显著特征，避免依赖脆弱的跨模态注意力。<br>
◆ 引入粒度感知建模，增强对视觉区域与文本词元重要性的细粒度刻画。<br>
◆ 将区域特征表示为高斯混合分布，以捕捉区域-词一对多和多对一对应中的细粒度不确定性。<br>
◆ 在Flickr30K和MS-COCO上跨多种骨干架构取得最先进性能，显著提升对齐的鲁棒性与可解释性。</p></td></tr>
<tr><td>2025.11.27</td><td><a href="https://arxiv.org/pdf/2508.02549">MonoDream: Monocular Vision-Language Navigation with Panoramic Dreaming</a><p>MonoDream针对单目视觉语言导航性能落后于全景RGB-D方法的问题，提出一种轻量级VLA框架，使单目智能体学习统一导航表征。<br>
◆ 构建统一导航表征UNR，联合对齐导航相关视觉语义（全局布局、深度、未来线索）与语言 grounding 的动作意图，提升动作预测可靠性。<br>
◆ 提出潜在全景 dreaming 任务LPD，仅基于单目输入监督UNR，训练模型预测当前与未来步骤的全景RGB和深度观测的潜在特征。<br>
◆ 在多个VLN基准上实验，MonoDream持续提升单目导航性能，并显著缩小与全景方法之间的差距。</p></td></tr>
<tr><td>2025.11.25</td><td><a href="https://arxiv.org/pdf/2509.13733">FSR-VLN: Fast and Slow Reasoning for Vision-Language Navigation with Hierarchical Multi-modal Scene Graph</a><p>针对现有视觉语言导航方法在长距离空间推理中成功率低、推理延迟高的问题，本文提出FSR-VLN系统，将分层多模态场景图与快慢导航推理相结合。<br>
◆ 构建分层多模态场景图，支持从粗粒度房间定位到细粒度目标视角与物体识别的渐进式检索。<br>
◆ 设计快慢推理机制，先通过快速匹配高效筛选候选房间、视角和物体，再由视觉语言模型驱动精化完成最终目标选择。<br>
◆ 仅在快速直觉失败时激活慢推理，在四个室内数据集上均取得检索成功率SOTA，相比基于VLM的方法在巡游视频上响应时间降低82%。<br>
◆ 在Unitree-G1人形机器人上集成语音交互、规划与控制模块，实现自然语言交互与实时导航。</p></td></tr>
<tr><td>2025.11.23</td><td><a href="https://arxiv.org/pdf/2508.01766">VPN: Visual Prompt Navigation</a> · <a href="https://github.com/farlit/VPN">代码</a><p>本文针对语言指令在具身导航中歧义大、冗长的问题，提出视觉提示导航VPN新范式，让智能体仅凭用户在2D俯视地图上标注的视觉轨迹完成导航。<br>
◆ 视觉提示以俯视图上的轨迹标记提供直观且具空间依据的引导，不依赖语言指令，降低非专家用户使用门槛和解释歧义。<br>
◆ 在离散与连续导航设置下构建VPN任务，扩展R2R和R2R-CE生成R2R-VP与R2R-CE-VP两个新数据集。<br>
◆ 提出专用基线网络VPNet，并设计视图级增强（改变初始朝向与提示方向）和轨迹级增强（引入大规模3D场景多样轨迹）两种数据增强策略。<br>
◆ 大量实验系统评估视觉提示形式、俯视地图格式和数据增强策略对导航性能的影响。</p></td></tr>
<tr><td>2025.11.21</td><td><a href="https://arxiv.org/pdf/2511.06182">OpenVLN: Open-world Aerial Vision-Language Navigation</a><p>论文针对户外空中视觉语言导航中数据获取困难与长时程轨迹规划要求高的问题，提出数据高效的开放世界空中视觉语言导航框架OpenVLN。<br>
◆ 重构强化学习框架以优化视觉语言模型，利用基于规则策略在有限训练数据下高效微调模型。<br>
◆ 引入长时程规划器进行轨迹合成，通过基于价值的奖励动态生成精确的无人机动作。<br>
◆ 在TravelUAV基准上进行充分导航实验，覆盖不同数据规模与奖励设置。<br>
◆ 相比基线方法，成功率最高提升4.34%，Oracle成功率提升6.19%，路径长度加权成功率提升4.07%。<br>
◆ 验证了该框架在复杂空中环境中部署长时程无人机导航的有效性。</p></td></tr>
<tr><td>2025.11.19</td><td><a href="https://arxiv.org/pdf/2511.14161">RoboTidy : A 3D Gaussian Splatting Household Tidying Benchmark for Embodied Navigation and Action</a><p>针对现有家庭整理基准无法建模用户偏好、不支持移动性且泛化性差的问题，论文提出RoboTidy，一个面向语言引导家庭整理任务的统一基准，支持VLA与VLN训练和评估。<br>
◆ 构建了500个逼真的3D高斯泼溅（3DGS）家庭场景，涵盖500个物体与容器，并支持碰撞检测。<br>
◆ 将整理任务形式化为“Action (Object, Container)”列表，提供6.4k条高质量操作演示轨迹和1.5k条导航轨迹，兼顾少样本与大规模训练。<br>
◆ 在真实世界中部署RoboTidy进行物体整理，建立了端到端的家庭整理基准。<br>
◆ 该基准为语言引导机器人提供了可扩展的评估平台，弥补了具身AI中整体化、真实化评估的关键空白。</p></td></tr>
<tr><td>2025.11.18</td><td><a href="https://arxiv.org/pdf/2511.14131">Run, Ruminate, and Regulate: A Dual-process Thinking System for Vision-and-Language Navigation</a><p>论文针对LLM在视觉语言导航中空间理解不足且计算开销大的问题，提出R3双过程思维框架，以零样本方式融合LLM泛化能力与VLN领域专长。<br>
◆ 框架包含Runner、Ruminator和Regulator三个核心模块，分别承担常规高效导航、多模态CoT结构化推理以及进度监控与思维模式调度。<br>
◆ Runner是轻量Transformer专家模型，保证常规情况下的高效准确导航。<br>
◆ Ruminator以强大多模态LLM为骨干，通过链式思维提示激发结构化推理。<br>
◆ Regulator依据三项标准监控导航进度并切换思维模式，使两个模块协同工作。<br>
◆ 在REVERIE基准上，R3的SPL和RGSPL分别超过最先进方法3.28%和3.30%，验证了其在困难VLN任务中的有效性。</p></td></tr>
<tr><td>2025.11.17</td><td><a href="https://arxiv.org/pdf/2511.13132">Shedding Light on VLN Robustness: A Black-box Framework for Indoor Lighting-based Adversarial Attack</a><p>本文针对现有VLN对抗评估依赖不自然纹理扰动、缺乏现实相关性的问题，提出基于室内光照的黑盒攻击框架ILA，通过操控全局照明干扰VLN智能体。<br>
◆ 创新性地聚焦室内光照这一被忽视但影响导航的内在场景属性，以真实家居照明规律为依据设计攻击方式。<br>
◆ 提出两种攻击模式：SILA在整个回合保持光照强度恒定，DILA在关键时刻开关灯以制造突变光照。<br>
◆ 作为黑盒框架，无需访问模型内部参数即可实施攻击，具备实际部署可行性。<br>
◆ 在两个先进VLN模型和三个导航任务上评估，ILA显著提高失败率并降低轨迹效率。<br>
◆ 揭示了VLN智能体对现实室内光照变化的脆弱性，为鲁棒性研究提供新视角。</p></td></tr>
<tr><td>2025.11.14</td><td><a href="https://arxiv.org/pdf/2512.00041">VISTAv2: World Imagination for Indoor Vision-and-Language Navigation</a><p>VISTAv2针对连续真实空间视觉语言导航中现有图像想象方法缺乏在线动作条件预测和显式规划价值的问题，提出以生成式世界模型滚动预测未来视角并投射为在线价值图进行规划的方法。<br>
◆ 采用动作感知的条件扩散Transformer视频预测器，基于历史观测、候选动作序列和指令合成短时程未来自我中心视角。<br>
◆ 通过视觉语言评分器将预测未来与自然语言指令对齐，并用可微的想象到价值头融合多次滚动输出想象价值图。<br>
◆ 不替换原规划器，而是将在线价值图在分数层面与基础目标融合，提供可达性和风险感知引导。<br>
◆ 在VAE潜空间中进行滚动并结合蒸馏采样器和稀疏解码，使推理可在单块消费级GPU上运行。<br>
◆ 在MP3D和RoboTHOR上优于强基线，消融实验表明动作条件想象、指令引导价值融合和在线价值图规划均至关重要，提供了实用且可解释的鲁棒VLN路径。</p></td></tr>
<tr><td>2025.11.13</td><td><a href="https://arxiv.org/pdf/2412.06465">Agent Journey Beyond RGB: Hierarchical Semantic-Spatial Representation Enrichment for Vision-and-Language Navigation</a><p>本文针对视觉语言导航中辅助模态常被简单拼接、未充分发挥各自作用的问题，提出分层语义理解与空间感知（SUSA）架构，使智能体能在多尺度上感知并定位环境。<br>
◆ 提出文本语义理解（TSU）模块，通过生成视图级描述捕获细粒度语义，缩小指令与环境之间的模态差距，支持局部动作预测。<br>
◆ 提出深度增强空间感知（DSP）模块，增量构建轨迹级深度探索地图，提供全局空间布局的粗粒度表示。<br>
◆ 两模块互补形成分层表示增强，兼顾局部细粒度语义与全局空间结构，而非简单拼接多模态特征。<br>
◆ 在REVERIE、R2R和SOON等离散VLN基准上显著优于基线，并在连续R2R-CE基准上表现出更好的泛化能力。</p></td></tr>
<tr><td>2025.11.06</td><td><a href="https://arxiv.org/pdf/2512.00027">A Survey on Improving Human Robot Collaboration through Vision-and-Language Navigation</a><p>本文针对视觉语言导航（VLN）中双向沟通、歧义消解和多智能体协同决策不足的问题，通过系统综述约200篇相关文献，梳理了机器人领域VLN的最新进展并提出了改进多机器人协作的研究方向。<br>
◆ 综述覆盖约200篇文献，全面刻画了VLN与机器人交叉领域的研究现状。<br>
◆ 指出当前模型在双向沟通、歧义消解和多智能体协同决策方面存在明显短板。<br>
◆ 倡导未来VLN系统借助先进自然语言理解技术支持主动澄清、实时反馈和情境推理。<br>
◆ 提出采用动态角色分配的去中心化决策框架，以实现可扩展、高效的多机器人协作。<br>
◆ 认为这些创新可显著提升人机交互，并推动医疗、物流和灾害响应等场景的实际部署。</p></td></tr>
<tr><td>2025.11.04</td><td><a href="https://arxiv.org/pdf/2503.18065">Unseen from Seen: Rewriting Observation-Instruction Using Foundation Models for Augmenting Vision-Language Navigation</a> · <a href="https://github.com/SaDil13/VLN-RAM">代码</a><p>本文针对视觉语言导航数据稀缺且现有增强方法依赖仿真器或高成本网络数据的问题，提出重写驱动的增强范式RAM，直接重写人工标注训练数据生成未见观测-指令对。<br>
◆ 提出对象增强观测重写，结合视觉语言模型与大型语言模型生成富含对象的场景描述，再用文生图模型合成多样物体与空间布局的观测。<br>
◆ 提出观测对比指令重写，要求大语言模型推理原始与新观测之间的差异，生成与观测对齐的重写指令。<br>
◆ 设计先混合后聚焦的训练策略与随机观测裁剪方案，在提升数据分布多样性的同时抑制增强数据噪声。<br>
◆ 在离散环境R2R、REVERIE、R4R及连续环境R2R-CE上实验，方法性能优越且泛化能力显著。</p></td></tr>
<tr><td>2025.11.02</td><td><a href="https://arxiv.org/pdf/2511.00933">Fast-SmartWay: Panoramic-Free End-to-End Zero-Shot Vision-and-Language Navigation</a><p>本文针对现有零样本VLN-CE方法依赖全景观测与两阶段航点预测器导致高延迟的问题，提出端到端框架Fast-SmartWay，无需全景视图和航点预测器即可直接由MLLM预测动作。<br>
◆ 仅使用三张前向RGB-D图像结合自然语言指令，实现MLLM直接动作预测，消除全景输入与两阶段流水线。<br>
◆ 提出不确定性感知推理模块，其中包含消歧模块以避免局部最优。<br>
◆ 引入未来-过去双向推理机制，实现全局一致的规划决策。<br>
◆ 在仿真与真实机器人环境中验证，显著降低每步延迟，性能与全景基线相当或更优。<br>
◆ 结果证明该方法在真实世界零样本具身导航中具有实用性与有效性。</p></td></tr>
<tr><td>2025.11.02</td><td><a href="https://arxiv.org/pdf/2510.25760">Multimodal Spatial Reasoning in the Large Model Era: A Survey and Benchmarks</a> · <a href="https://github.com/zhengxuJosh/Awesome-Spatial-Reasoning">代码</a><p>本文针对大模型时代多模态空间推理缺乏系统综述与公开基准的问题，全面梳理了多模态大语言模型在空间推理领域的最新进展，并推出开放评测基准。<br>
◆ 综述涵盖通用空间推理的后训练技术、可解释性与模型架构，并系统分类近期MLLM相关研究。<br>
◆ 内容从经典2D任务扩展到空间关系推理、场景与布局理解，以及3D空间中的视觉问答与定位。<br>
◆ 回顾具身智能进展，包括视觉语言导航与动作模型，并探讨音频、第一人称视频等新兴模态带来的新空间理解能力。<br>
◆ 提出并开源面向多模态空间推理的评测基准，配套代码与实现已在GitHub公开，为后续研究提供可复现的评估基础。<br>
◆ 整体为多模态空间推理领域建立了系统性基础与研究方向指引。</p></td></tr>
<tr><td>2025.10.31</td><td><a href="https://arxiv.org/pdf/2403.15049">Continual Vision-and-Language Navigation</a><p>本文针对视觉语言导航智能体在部署后持续遇到新环境时传统“一次训练、一次部署”策略不现实的问题，提出持续视觉语言导航（CVLN）范式及两种基线方法。<br>
◆ 提出CVLN范式，使智能体能在多个场景域中增量学习和适应，包含基于初始指令的指令跟随设置和基于对话的对话引导导航设置。<br>
◆ 设计Perplexity Replay（PerpR）基线，通过重放困难回合来高效利用回放记忆。<br>
◆ 设计Episodic Self-Replay（ESR）基线，在训练中存储并重访动作logits以巩固历史知识。<br>
◆ 实验表明现有持续学习方法在CVLN中表现不佳，而PerpR和ESR通过高效利用回放记忆取得更好性能。</p></td></tr>
<tr><td>2025.10.27</td><td><a href="https://arxiv.org/pdf/2511.00033">STRIDER: Navigation via Instruction-Aligned Structural Decision Space Optimization</a><p>本文针对零样本连续环境视觉语言导航中动作与空间结构及任务意图难以对齐的问题，提出STRIDER框架，通过融合空间布局先验与动态任务反馈来系统优化决策空间。<br>
◆ 提出结构化路径点生成器，利用空间结构约束动作空间，提升决策的结构化程度。<br>
◆ 提出任务对齐调节器，根据任务进度动态调整行为，确保长程导航中的语义对齐。<br>
◆ 两大模块协同工作，将空间约束与反馈引导结合，弥补以往方法缺乏结构化决策和反馈整合的不足。<br>
◆ 在R2R-CE和RxR-CE基准上显著超越强SOTA方法。<br>
◆ 成功率从29%提升至35%，相对提升20.7%，验证了空间约束决策与反馈引导执行对零样本VLN-CE导航保真度的有效性。</p></td></tr>
<tr><td>2025.10.25</td><td><a href="https://arxiv.org/pdf/2404.17922">Open-Set 3D Semantic Instance Maps for Vision Language Navigation -- O3D-SIM</a> · <a href="https://smart-wheelchair-rrc.github.io/o3d-sim-webpage">代码</a><p>本文针对视觉语言导航中实例级语义地图缺乏三维开放集识别能力的问题，提出O3D-SIM方法，利用基础模型构建带实例级嵌入的三维点云语义实例地图。<br>
◆ 将此前SI Maps的实例级语义地图方法从二维扩展至三维，提升流程鲁棒性与定量定性表现。<br>
◆ 借助基础模型完成物体识别、图像分割与特征提取，构建含实例级嵌入的三维点云地图，以支持自然语言指令查询。<br>
◆ 实例级嵌入带来语义理解能力，使语言与图像对齐嵌入可识别封闭集方法无法识别的物体，实现开放集识别。<br>
◆ 定量实验表明语言引导任务的成功率较此前方法有所提升。<br>
◆ 定性观察显示能更清晰地辨识实例，并借助基础模型与语言-图像对齐嵌入识别新物体。</p></td></tr>
<tr><td>2025.10.18</td><td><a href="https://arxiv.org/pdf/2510.16457">NavQ: Learning a Q-Model for Foresighted Vision-and-Language Navigation</a><p>本文针对目标导向视觉语言导航中现有方法仅依赖历史信息、忽视动作长期后果的问题，提出NavQ方法，利用Q学习从大规模无标注轨迹数据中训练Q模型以学习室内场景布局与物体关系的通用知识。<br>
◆ 方法核心是训练一个Q模型为每个候选动作生成Q特征，表征执行该动作后可能观测到的潜在未来信息，弥补传统方法缺乏前瞻性的不足。<br>
◆ 设计跨模态未来编码器，将任务无关的Q特征与导航指令融合，生成反映未来前景的动作得分。<br>
◆ 将未来导向得分与基于历史信息的原始得分结合，采用A*式搜索策略，有效探索更可能通向目的地的区域。<br>
◆ 在多个常用目标导向VLN数据集上进行大量实验，验证了所提方法的有效性。</p></td></tr>
<tr><td>2025.10.14</td><td><a href="https://arxiv.org/pdf/2506.01551">EvolveNav: Empowering LLM-Based Vision-Language Navigation via Self-Improving Embodied Reasoning</a> · <a href="https://github.com/expectorlin/EvolveNav">代码</a><p>针对LLM视觉语言导航中直接映射学习困难、决策不可解释及纯CoT监督易过拟合的问题，本文提出EvolveNav自改进具身推理范式。<br>
◆ 提出两阶段训练流程：先以形式化CoT标签进行监督微调，激活模型导航推理能力并提升推理速度。<br>
◆ 设计自反思后训练阶段，迭代使用模型自身推理输出作为自丰富CoT标签，增强监督多样性。<br>
◆ 引入自反思辅助任务，通过对比错误推理模式引导模型学习正确推理路径。<br>
◆ 在R2R、REVERIE、CVDN、SOON等基准上，任务特定与跨任务训练范式均持续优于已有LLM视觉语言导航方法。<br>
◆ 兼顾导航决策准确性与可解释性，实现可适应、可泛化的导航推理。</p></td></tr>
<tr><td>2025.10.14</td><td><a href="https://arxiv.org/pdf/2505.11886">Aux-Think: Exploring Reasoning Strategies for Data-Efficient Vision-Language Navigation</a><p>本文针对视觉语言导航中推理策略作用不明的问题，首次系统评估了无思考、前思考和后思考三种策略，并提出Aux-Think框架。<br>
◆ 发现推理时推理崩溃现象：在线推理反而降低导航准确率，揭示将推理融入导航任务的困难。<br>
◆ 提出Aux-Think框架：通过思维链监督训练模型内化结构化推理模式，但在线预测时直接输出动作、不做推理。<br>
◆ 发布R2R-CoT-320k数据集，是首个面向视觉语言导航的思维链标注数据集，支撑该框架训练。<br>
◆ 实验表明Aux-Think大幅减少训练开销，并在相同数据规模下取得最佳性能。</p></td></tr>
<tr><td>2025.10.10</td><td><a href="https://arxiv.org/pdf/2508.06944">AMFT: Aligning LLM Reasoners by Meta-Learning the Optimal Imitation-Exploration Balance</a> · <a href="https://github.com/hlxtsyj/AMFT">代码</a><p>本文针对大模型推理微调中SFT与RL两阶段流程易导致灾难性遗忘且模仿与探索难以权衡的问题，提出单阶段算法AMFT，通过元学习动态平衡两类奖励信号。<br>
◆ 理论上将SFT和RL重新表述为互补的隐式奖励信号，而非割裂的训练方法。<br>
◆ 核心是元梯度自适应权重控制器，把SFT-RL平衡作为可学习参数，以前瞻方式优化长期任务表现。<br>
◆ 引入策略熵正则化保证训练稳定，使模型自主发现有效的训练课程。<br>
◆ 在数学推理、抽象视觉推理（General Points）和视觉语言导航（V-IRL）等基准上均达到新的最优水平，并展现出更强的分布外泛化能力。<br>
◆ 消融实验与训练动态分析证实元学习控制器对稳定性、样本效率和性能至关重要，为LLM对齐提供了更原则化的范式。</p></td></tr>
<tr><td>2025.10.10</td><td><a href="https://arxiv.org/pdf/2506.19433">Mem4Nav: Boosting Vision-and-Language Navigation in Urban Environments with a Hierarchical Spatial-Cognition Long-Short Memory System</a> · <a href="https://github.com/tsinghua-fib-lab/Mem4Nav">代码</a><p>论文针对城市大规模视觉语言导航中智能体难以在长时程内统一记忆与空间推理的问题，提出可增强任意VLN主干的分层空间认知长短记忆系统Mem4Nav。<br>
◆ 方法上融合稀疏八叉树做细粒度体素索引与语义拓扑图表达高层地标连通性，并以可逆Transformer将两者存为可训练记忆token。<br>
◆ 长期记忆在八叉树与图节点上压缩保留历史观测，短期记忆以相对坐标缓存近期多模态条目，支持实时避障与局部规划。<br>
◆ 每步用短期记忆检索大幅剪枝动态上下文，需深层历史时无损解码长期记忆token重建过去嵌入。<br>
◆ 在Touchdown和Map2Seq上跨模块化、提示式LLM与步进注意力MLLM三种主干评测，任务完成率提升7-13个百分点，nDTW提升超10个百分点，SPD显著降低。<br>
◆ 消融实验证实分层地图与双记忆模块均不可或缺，代码已开源。</p></td></tr>
<tr><td>2025.10.01</td><td><a href="https://arxiv.org/pdf/2510.01388">VENTURA: Adapting Image Diffusion Models for Unified Task Conditioned Navigation</a><p>VENTURA针对视觉语言模型难以直接迁移到机器人导航的问题，提出通过微调互联网预训练图像扩散模型生成图像空间路径掩码来实现统一任务条件导航。<br>
◆ 方法核心是用扩散模型在图像空间生成视觉规划路径掩码，而非直接预测低层动作，从而捕捉细粒度、上下文感知的导航行为。<br>
◆ 引入轻量级行为克隆策略将视觉规划落地为可执行轨迹，形成遵循自然语言指令并生成多样机器人行为的接口。<br>
◆ 训练监督来自自监督跟踪模型推导的路径掩码，配合VLM增强的描述文本，避免人工像素标注和高度工程化的数据采集。<br>
◆ 真实世界评估中在物体到达、避障和地形偏好任务上优于先进基础模型基线，成功率提升33%，碰撞减少54%，且覆盖已见与未见场景。<br>
◆ 系统可泛化到不同任务的未见组合，展现出涌现的组合能力。</p></td></tr>
<tr><td>2025.10.01</td><td><a href="https://arxiv.org/pdf/2510.00604">Disentangling Foreground and Background for vision-Language Navigation via Online Augmentation</a><p>本文针对视觉语言导航中前景与背景信息作用未被充分探索的问题，提出共识驱动的在线特征增强策略COFA，通过交替利用前景和背景特征提升导航泛化能力。<br>
◆ 该方法首先利用语义增强的地标识别将视觉观测解耦为前景和背景两类候选增强特征，前景提供语义线索，背景提供空间连通性信息。<br>
◆ 随后设计共识驱动的在线增强策略，依据多样化指令和导航位置对两阶段投票结果进行特征偏好整合，引导智能体融合前景与背景信息。<br>
◆ 在REVERIE和R2R数据集上的实验表明，该在线前景-背景增强策略有效提升了基线模型的泛化性能，并达到当前最优水平。</p></td></tr>
<tr><td>2025.09.30</td><td><a href="https://arxiv.org/pdf/2509.25655">Landmark-Guided Knowledge for Vision-and-Language Navigation</a><p>本文针对视觉语言导航中因缺乏常识推理导致指令与环境信息难以匹配的问题，提出地标引导知识方法，引入外部知识库辅助导航。<br>
◆ 构建包含63万条语言描述的知识库，通过知识匹配将环境子视图与知识库对齐，提取相关描述性知识。<br>
◆ 设计地标引导知识机制，利用指令中的地标信息引导智能体聚焦知识库中最相关部分，减少引入外部知识带来的数据偏差。<br>
◆ 提出知识引导动态增强方法，有效融合语言、知识、视觉与历史信息。<br>
◆ 在R2R和REVERIE数据集上超越现有最优方法，导航误差、成功率和路径效率均显著提升。</p></td></tr>
<tr><td>2025.09.29</td><td><a href="https://arxiv.org/pdf/2509.25139">Vision-and-Language Navigation with Analogical Textual Descriptions in LLMs</a><p>本文针对现有零样本LLM视觉语言导航智能体难以兼顾视觉细节与高层语义的问题，提出利用多视角类比文本描述增强智能体上下文理解的方法。<br>
◆ 方法核心是引入来自多个视角的文本描述，促进跨图像的类比推理，弥补单纯场景描述过于简化或原始图像缺乏抽象语义的不足。<br>
◆ 通过基于文本的类比推理，智能体增强了全局场景理解与空间推理能力，从而做出更准确的动作决策。<br>
◆ 在R2R数据集上的实验表明，该方法显著提升了导航性能。<br>
◆ 创新点在于将类比文本描述与LLM推理结合，实现视觉与语言的高层语义对齐。</p></td></tr>
<tr><td>2025.09.29</td><td><a href="https://arxiv.org/pdf/2509.24387">AdaNav: Adaptive Reasoning with Uncertainty for Vision-Language Navigation</a> · <a href="https://github.com/xinding-sys/AdaNav">代码</a><p>本文针对视觉语言导航中固定步数推理导致性能次优与计算浪费的问题，提出基于不确定性的自适应推理框架AdaNav。<br>
◆ 核心组件为不确定性自适应推理模块UAR，作为轻量插件可根据不确定性动态触发推理。<br>
◆ 引入动作熵作为UAR的策略先验，并通过启发式到强化学习的渐进训练方法，使智能体在具身任务严格数据限制下学习难度感知的推理策略。<br>
◆ 仅用6K训练样本，AdaNav在R2R val-unseen上成功率提升20%，在RxR-CE上提升11.7%，真实场景提升11.4%。<br>
◆ 性能大幅超越百万级数据训练的闭源模型，体现了高效自适应推理的优势。</p></td></tr>
<tr><td>2025.09.29</td><td><a href="https://arxiv.org/pdf/2509.24321">SONAR: Semantic-Object Navigation with Aggregated Reasoning through a Cross-Modal Inference Paradigm</a><p>本文针对未知环境中视觉语言导航任务里现有模块化方法泛化差、VLM方法在语义线索弱时表现不佳的问题，提出跨模态聚合推理方法SONAR。<br>
◆ 方法核心是融合基于语义图的目标预测模块与基于视觉语言模型的价值图模块，实现不同语义线索强度下的鲁棒导航。<br>
◆ 通过该跨模态范式有效平衡了模型的泛化能力与场景适应性。<br>
◆ 在目标定位方面提出多尺度语义图与置信图融合策略，以缓解目标物体的误检测问题。<br>
◆ 在Gazebo仿真器中使用最具挑战性的Matterport 3D数据集进行评测。<br>
◆ 实验结果显示SONAR达到38.4%的成功率和17.7%的SPL。</p></td></tr>
<tr><td>2025.09.26</td><td><a href="https://arxiv.org/pdf/2509.22653">See, Point, Fly: A Learning-Free VLM Framework for Universal Unmanned Aerial Navigation</a><p>本文针对无人机视觉语言导航中自由指令与任意环境下的通用导航问题，提出免训练的See, Point, Fly框架，将动作预测从文本生成重构为二维空间定位任务。<br>
◆ 核心创新是将VLM用于将模糊语言指令迭代分解为图像上的二维路点标注，并结合预测的飞行距离转换为三维位移向量作为无人机动作指令。<br>
◆ 框架自适应调整飞行距离以提升导航效率，并采用闭环控制方式，使无人机能够在动态环境中跟踪动态目标。<br>
◆ 在DRL仿真基准上刷新最优结果，较此前最佳方法绝对领先63%。<br>
◆ 在多项真实世界评估中大幅超越强基线，并通过消融实验验证了设计选择的有效性。<br>
◆ 框架对多种不同VLM均表现出良好泛化能力。</p></td></tr>
<tr><td>2025.09.26</td><td><a href="https://arxiv.org/pdf/2507.13019">Rethinking the Embodied Gap in Vision-and-Language Navigation: A Holistic Study of Physical and Visual Disparities</a> · <a href="https://crystalsixone.github.io/vln_pe.github.io/">代码</a><p>论文针对视觉语言导航研究中理想化假设与物理实体部署脱节的问题，提出物理逼真的VLN-PE平台并系统评估多种导航方法。<br>
◆ 构建VLN-PE平台，支持人形、四足和轮式机器人，首次在物理机器人设置中系统评估以自我为中心的VLN方法。<br>
◆ 评估涵盖三类技术路线：单步离散动作预测分类模型、密集路点预测扩散模型、以及无需训练的地图基LLM结合路径规划。<br>
◆ 实验揭示因机器人观测空间受限、环境光照变化及碰撞摔倒等物理挑战导致性能显著下降。<br>
◆ 暴露了腿式机器人在复杂环境中的运动约束问题，且平台可扩展集成MP3D以外的新场景。<br>
◆ 尽管当前模型物理部署泛化能力弱，VLN-PE为提升跨具身整体适应性提供了新路径。</p></td></tr>
<tr><td>2025.09.24</td><td><a href="https://arxiv.org/pdf/2509.20499">Boosting Zero-Shot VLN via Abstract Obstacle Map-Based Waypoint Prediction with TopoGraph-and-VisitInfo-Aware Prompting</a><p>本文针对连续环境下的零样本视觉语言导航问题，提出一种将抽象障碍地图航点预测器与多模态大语言模型相结合的零样本框架。<br>
◆ 方法核心是简化的航点预测器在抽象障碍地图上生成线性可达航点，避免复杂感知，实现高效局部路径规划。<br>
◆ 创新性地将航点纳入动态更新的拓扑图，并显式记录访问信息，使智能体能够推理空间结构与探索历史。<br>
◆ 将拓扑图和访问信息编码进提示词，引导MLLM兼顾探索与纠错，赋予其局部路径规划能力以修正错误。<br>
◆ 在R2R-CE和RxR-CE基准上取得41%和36%的成功率，均达到零样本状态下的最先进水平，超越此前方法。</p></td></tr>
<tr><td>2025.09.23</td><td><a href="https://arxiv.org/pdf/2509.18610">SINGER: An Onboard Generalist Vision-Language Navigation Policy for Drones</a><p>本文针对开放词汇自主无人机导航缺乏大规模示范、实时控制要求高且依赖外部定位的问题，提出仅靠机载感知与计算的通用视觉语言导航策略SINGER。<br>
◆ 构建基于高斯泼溅的照片级语言嵌入飞行模拟器，以极小仿真到现实差距高效生成训练数据。<br>
◆ 设计受RRT启发的多轨迹生成专家，提供无碰撞导航示范。<br>
◆ 训练轻量级端到端视觉运动策略，实现实时闭环控制。<br>
◆ 硬件飞行实验表明策略可零样本迁移到未见环境和未见语言描述目标物体。<br>
◆ 在约70万至100万条语言条件视觉运动数据上训练后，相比速度控制语义引导基线，到达查询目标平均提升23.33%，目标保持在视野内平均提升16.67%，碰撞减少10%。</p></td></tr>
<tr><td>2025.09.23</td><td><a href="https://arxiv.org/pdf/2509.18592">VLN-Zero: Rapid Exploration and Cache-Enabled Neurosymbolic Vision-Language Planning for Zero-Shot Transfer in Robot Navigation</a> · <a href="https://vln-zero.github.io/">代码</a><p>本文针对未知环境中视觉语言导航依赖穷举探索或刚性策略、泛化差且计算低效的问题，提出两阶段框架VLN-Zero，用视觉语言模型构建符号场景图并实现零样本神经符号导航。<br>
◆ 探索阶段用结构化提示引导VLM搜索信息丰富且多样的轨迹，生成紧凑的场景图表示。<br>
◆ 部署阶段由神经符号规划器基于场景图和环境观测推理生成可执行计划。<br>
◆ 引入缓存使能的执行模块，复用已计算的任务-位置轨迹以加速适应。<br>
◆ 在多样环境中成功率比最先进零样本模型高2倍，优于多数微调基线，到达目标时间减半且VLM调用平均减少55%。</p></td></tr>
<tr><td>2025.09.22</td><td><a href="https://arxiv.org/pdf/2509.17941">ComposableNav: Instruction-Following Navigation in Dynamic Environments via Composable Diffusion</a><p>本文针对动态环境中机器人需遵循含多种规格组合的指令导航问题，提出基于可组合扩散模型的ComposableNav方法。<br>
◆ 核心思想是将指令分解为独立运动基元，每个基元对应一个扩散模型，部署时并行组合以应对训练中未见的新规格组合。<br>
◆ 采用两阶段训练：先监督预训练学习动态导航基础扩散模型，再用强化学习微调将其塑造成不同运动基元，避免对单个基元演示数据的依赖。<br>
◆ 仿真与真实实验表明，该方法能生成满足多样且未见规格组合的轨迹，显著优于非组合式VLM策略和代价地图组合基线。</p></td></tr>
<tr><td>2025.09.22</td><td><a href="https://arxiv.org/pdf/2509.15250">Walk and Read Less: Improving the Efficiency of Vision-and-Language Navigation via Tuning-Free Multimodal Token Pruning</a><p>本文针对视觉语言导航在资源受限环境下运行成本高、现有token剪枝忽视导航特定挑战导致剪枝信息损失反而增加行走步数的问题，提出免调参的导航感知剪枝方法NAP。<br>
◆ 利用导航特定特征将token预过滤为前景和背景，例如根据智能体能否朝某方向导航来筛选图像视图。<br>
◆ 借助大语言模型提取与导航相关的指令信息，辅助识别重要token。<br>
◆ 过滤后仅对背景token进行剪枝，从而最小化信息损失。<br>
◆ 通过移除低重要性导航节点来抑制回溯，避免导航路径长度增加。<br>
◆ 在标准VLN基准上，NAP显著优于先前工作，在节省超过50% FLOPS的同时保持更高的成功率。</p></td></tr>
<tr><td>2025.09.16</td><td><a href="https://arxiv.org/pdf/2509.12618">ActiveVLN: Towards Active Exploration via Multi-Turn RL in Vision-and-Language Navigation</a><p>针对现有VLN方法依赖模仿学习与DAgger导致数据成本高、且已有RL方法缺乏动态环境交互与开放探索能力的问题，本文提出ActiveVLN框架，通过多轮强化学习实现主动探索。<br>
◆ 采用两阶段训练：第一阶段用少量专家轨迹进行模仿学习以启动智能体，第二阶段让智能体迭代预测并执行动作、自动收集多样轨迹，并通过GRPO目标优化多轮 rollout。<br>
◆ 引入动态早停策略剪枝长尾或易失败轨迹，并辅以工程优化，提升RL训练效率。<br>
◆ 实验表明ActiveVLN相对IL基线的性能提升幅度大于DAgger和已有RL后训练方法。<br>
◆ 尽管使用更小的模型，仍达到与当前最优方法相当的竞争力，代码与数据将开源。</p></td></tr>
<tr><td>2025.09.16</td><td><a href="https://arxiv.org/pdf/2509.12129">Embodied Navigation Foundation Model</a><p>本文针对具身导航中视觉语言模型泛化受限、任务与本体架构割裂的问题，提出跨本体跨任务的导航基础模型NavFoM，基于八百万导航样本统一训练四足机器人、无人机、轮式机器人和车辆等多类本体。<br>
◆ 构建统一架构处理来自不同相机配置与导航时域的多元导航输入，覆盖视觉语言导航、目标搜索、目标跟踪与自动驾驶等多样任务。<br>
◆ 引入标识符令牌嵌入本体的相机视角信息与任务的时间上下文，以适配多样的相机设置与时域需求。<br>
◆ 采用动态调整的采样策略在有限令牌预算下控制全部观测令牌，满足真实部署需求。<br>
◆ 在多个公开基准上无需任务特定微调即取得最先进或极具竞争力的性能，跨多种导航任务与本体均表现优异。<br>
◆ 真实世界实验进一步验证了模型的强泛化能力与实际适用性。</p></td></tr>
<tr><td>2025.09.14</td><td><a href="https://arxiv.org/pdf/2509.11197">DreamNav: A Trajectory-Based Imaginative Framework for Zero-Shot Vision-and-Language Navigation</a><p>针对零样本连续环境视觉语言导航中感知成本高、动作语义失配和规划短视的问题，DreamNav提出基于轨迹的想象框架，统一轨迹级规划与主动想象并仅使用第一人称输入。<br>
◆ 提出EgoView Corrector对齐视角并稳定第一人称感知，降低感知成本。<br>
◆ 用Trajectory Predictor进行全局轨迹级规划替代点级动作选择，更好对齐指令语义。<br>
◆ 提出Imagination Predictor赋予智能体前瞻性思维能力，实现长时程预判规划。<br>
◆ 在VLN-CE和真实世界测试中取得新的零样本SOTA，SR和SPL分别超越最强第一人称基线最高7.49%和18.15%。<br>
◆ 是首个仅用第一人称输入即统一轨迹级规划与主动想象的零样本VLN方法。</p></td></tr>
<tr><td>2025.09.12</td><td><a href="https://arxiv.org/pdf/2509.10454">GC-VLN: Instruction as Graph Constraints for Training-free Vision-and-Language Navigation</a><p>本文针对现有零样本视觉语言导航方法多局限于离散环境或需无监督训练、难以泛化到真实场景的问题，提出一种无需训练的训练无关框架GC-VLN，将导航指令分解为显式空间约束并以图约束优化方式求解导航路径。<br>
◆ 核心创新在于将指令中的空间关系形式化为图约束优化问题，通过约束求解解码空间语义，实现零样本适应未见环境。<br>
◆ 构建覆盖VLN指令中各类空间关系的空间约束库，并将人类指令分解为含路点节点、物体节点和边的有向无环图，作为查询检索约束库以建立图约束。<br>
◆ 由约束求解器求解图约束优化以确定路点位置，从而获得机器人导航路径与最终目标，并构建导航树与回溯机制处理无解或多解情况。<br>
◆ 在标准基准上相比最先进零样本VLN方法在成功率和导航效率上取得显著提升。<br>
◆ 真实世界实验表明该框架可有效泛化到新环境与新指令集，为更鲁棒自主的导航框架铺路。</p></td></tr>
<tr><td>2025.09.10</td><td><a href="https://arxiv.org/pdf/2508.16654">MSNav: Zero-Shot Vision-and-Language Navigation with Dynamic Memory and LLM Spatial Reasoning</a><p>针对现有视觉语言导航中单一LLM端到端决策存在空间推理弱、跨模态对齐差和长程任务记忆过载的问题，本文提出MSNav框架，将记忆、空间和决策三个模块融合为协同架构，实现零样本鲁棒导航。<br>
◆ 记忆模块采用动态地图记忆与选择性节点剪枝，缓解长程探索中的记忆过载问题。<br>
◆ 空间模块负责空间推理与物体关系推断，提升终点识别能力；为此构建了指令-物体-空间（I-O-S）数据集，并将Qwen3-4B微调为Qwen-Spatial，在物体列表抽取的F1和NDCG上超越主流商用LLM。<br>
◆ 决策模块基于LLM进行路径规划，输出稳健的动作执行。<br>
◆ 在R2R和REVERIE数据集上取得最先进性能，成功率（SR）和按路径长度加权的成功率（SPL）均有显著提升。</p></td></tr>
<tr><td>2025.08.29</td><td><a href="https://arxiv.org/pdf/2509.00210">Beyond Pixels: Introducing Geometric-Semantic World Priors for Video-based Embodied Models via Spatio-temporal Alignment</a><p>针对现有视觉语言模型在动态开放场景中时空推理与物理世界理解不足的问题，论文提出VEME跨模态对齐方法，通过学习以自我为中心、以经验为中心的世界模型来提升未知场景中的泛化能力。<br>
◆ 构建跨模态对齐框架，将物体、空间表征和视觉语义与时空线索桥接，增强VLM的上下文学习能力。<br>
◆ 设计由世界嵌入激活的动态隐式认知地图，实现任务相关的几何-语义记忆召回。<br>
◆ 提出基于指令的导航与推理框架，利用具身先验支持长期规划与高效探索。<br>
◆ 通过嵌入几何感知的时空情节经验，显著提升动态环境中的推理与规划能力。<br>
◆ 在VSI-Bench和VLN-CE上相比传统方法取得1%-3%的准确率与探索效率提升。</p></td></tr>
<tr><td>2025.08.26</td><td><a href="https://arxiv.org/pdf/2507.13152">SE-VLN: A Self-Evolving Vision-Language Navigation Framework Based on Multimodal Large Language Models</a><p>本文针对现有视觉语言导航方法受限于大模型固定知识库与推理能力、缺乏高效进化能力的问题，提出首个由多模态大模型驱动的自进化VLN框架SE-VLN，使智能体能在测试过程中持续进化。<br>
◆ 设计分层记忆模块，将成功与失败案例转化为可复用知识，为后续决策提供经验支撑。<br>
◆ 提出检索增强的思维推理模块，通过检索历史经验实现多步决策，提升指令理解与任务推理能力。<br>
◆ 引入反思模块，使智能体能够基于执行反馈实现持续进化。<br>
◆ 在R2R和REVERSE数据集未见环境中分别取得57%和35.2%的导航成功率，较当前最优方法绝对提升23.9%和15.0%。<br>
◆ 性能随经验库规模增长而提升，验证了其作为自进化VLN智能体框架的巨大潜力。</p></td></tr>
<tr><td>2025.08.21</td><td><a href="https://arxiv.org/pdf/2508.15232">AeroDuo: Aerial Duo for UAV-based Vision and Language Navigation</a><p>本文针对无人机视觉语言导航中轨迹长、机动复杂导致性能不可靠且依赖人工干预或过细指令的问题，提出双高度无人机协同导航任务DuAl-VLN及协同框架AeroDuo。<br>
◆ 提出DuAl-VLN新任务：高空无人机负责广域环境推理，低空无人机负责精确导航，以兼顾多粒度视角与可学习运动空间。<br>
◆ 构建HaL-13k数据集，含13,838条高低空协同演示轨迹及目标导向语言指令，并提供未见地图与未见目标验证集以系统评估泛化能力。<br>
◆ 提出AeroDuo框架：高空无人机集成多模态大模型Pilot-LLM进行目标推理，低空无人机采用轻量多阶段策略完成导航与目标定位。<br>
◆ 两机仅交换极少量坐标信息即可协同，在保证效率的同时整合互补优势，实现可靠的无人机视觉语言导航。</p></td></tr>
<tr><td>2025.08.14</td><td><a href="https://arxiv.org/pdf/2508.10416">CorrectNav: Self-Correction Flywheel Empowers Vision-Language-Action Navigation Model</a><p>论文针对现有视觉语言动作导航模型执行指令时易偏离正确轨迹且缺乏纠错能力的问题，提出自纠正飞轮这一新型后训练范式，将训练集上的错误轨迹视为宝贵数据来源而非缺陷。<br>
◆ 方法要点一：开发识别错误轨迹中偏离行为的方法，并设计自动化技术为感知和行动生成自纠正数据，作为模型持续训练的燃料。<br>
◆ 方法要点二：在训练集上重新评估模型以发现新的错误轨迹，使自纠正飞轮循环运转，经多轮迭代逐步增强基于单目RGB的VLA导航模型CorrectNav。<br>
◆ 实验结果一：在R2R-CE和RxR-CE基准上分别达到65.1%和69.3%的成功率，较此前最佳VLA导航模型提升8.2%和16.4%，取得新的最优水平。<br>
◆ 实验结果二：真实机器人测试覆盖多种室内外环境，验证了模型在纠错、动态避障和长指令跟随方面的优越能力。</p></td></tr>
<tr><td>2025.08.13</td><td><a href="https://arxiv.org/pdf/2508.09444">DAgger Diffusion Navigation: DAgger Boosted Diffusion Policy for Vision-Language Navigation</a> · <a href="https://github.com/Tokishx/DifNav">代码</a><p>本文针对VLN-CE中两阶段航点规划框架存在的全局次优化和依赖首阶段航点质量的瓶颈问题，提出端到端优化的DAgger Diffusion Navigation（DifNav）策略，将航点生成与规划统一为单一扩散策略。<br>
◆ 采用条件扩散策略直接在连续导航空间建模未来动作的多模态分布，无需航点预测器即可捕捉多种指令跟随行为。<br>
◆ 使用DAgger进行在线策略训练与专家轨迹增强，聚合数据微调策略，缓解模仿学习的复合误差并提升长时程空间推理与错误恢复能力。<br>
◆ 在基准数据集上，即使不含航点预测器，该方法在导航性能上仍显著优于此前最先进的两阶段航点模型。</p></td></tr>
<tr><td>2025.08.12</td><td><a href="https://arxiv.org/pdf/2508.09262">Harnessing Input-Adaptive Inference for Efficient VLN</a> · <a href="https://github.com/secure-ai-systems-group/adaptive-vision-and-language-navigation">代码</a><p>该论文针对历史感知多模态Transformer模型在视觉语言导航中计算量大的问题，提出了一种输入自适应导航方法以提升推理效率。<br>
◆ 指出现有输入自适应机制无法在不显著降低性能的前提下减少计算，因此设计了三个不同层级的自适应算法。<br>
◆ 在空间效率层面，选择性处理智能体每次观测中的全景视图，减少冗余视觉输入。<br>
◆ 在模型内部效率层面，提出基于重要性的自适应阈值方法用于早退机制，动态跳过不必要的计算层。<br>
◆ 在时间效率层面，引入缓存机制避免对智能体已见过的视图重复处理。<br>
◆ 在七个VLN基准上对三种现成智能体进行评测，在标准与连续环境中均实现超过2倍的计算量削减。</p></td></tr>
<tr><td>2025.08.11</td><td><a href="https://arxiv.org/pdf/2410.08500">Exploring Spatial Representation to Enhance LLM Reasoning in Aerial Vision-Language Navigation</a><p>本文针对空中视觉语言导航中复杂空间关系难以推理的问题，提出一种无需训练的零样本框架，利用大语言模型作为动作预测智能体。<br>
◆ 创新性地设计了语义-拓扑-度量表示（STMR），通过提取指令相关语义掩码并投影到俯视地图，呈现周围地标的拓扑与空间信息。<br>
◆ 该俯视地图在导航过程中动态增长，每步从中提取以无人机为中心的局部地图并转化为带距离度量的矩阵表示。<br>
◆ 将矩阵表示作为文本提示输入大语言模型，实现依据指令进行动作预测，全程无需额外训练。<br>
◆ 在真实与仿真环境中验证有效性，简单和复杂导航任务的成功率分别比现有最优方法绝对提升26.8%和5.8%。<br>
◆ 方法展现出较强的鲁棒性，且数据集与代码即将开源。</p></td></tr>
<tr><td>2025.08.04</td><td><a href="https://arxiv.org/pdf/2508.02917">Following Route Instructions using Large Vision-Language Models: A Comparison between Low-level and Panoramic Action Spaces</a><p>本文旨在探究现成大视觉语言模型能否有效支持视觉语言导航任务，并比较低层动作空间与全景动作空间的性能差异，方法是对开源Qwen2.5-VL-3B-Instruct在R2R数据集上微调后分别评估两类动作空间。<br>
◆ 研究问题一：检验未经架构修改或模拟器训练的现成LVLM能否胜任VLN任务，填补现有系统多依赖导航专用模型的空白。<br>
◆ 研究问题二：考察同一模型能否同时支持含自视角与原子动作的低层动作空间，以及含离散可导航视点的全景动作空间。<br>
◆ 方法上仅对Qwen2.5-VL-3B-Instruct做微调，不改变模型架构，也不进行基于模拟器的训练。<br>
◆ 实验在Room-to-Room数据集上跨两种动作范式评估，最优模型在R2R测试集上取得41%的成功率。<br>
◆ 结果表明现成LVLM确实能学会VLN任务，但性能仍落后于专为导航设计的模型。</p></td></tr>
<tr><td>2025.08.02</td><td><a href="https://arxiv.org/pdf/2406.14240">CityNav: A Large-Scale Dataset for Real-World Aerial Navigation</a><p>本文针对真实城市环境下空中视觉语言导航数据稀缺、视觉与地理信息难以融合的问题，提出首个大规模真实世界空中VLN数据集CityNav并提供地理语义图辅助方法。<br>
◆ 数据集包含32637条人工示范轨迹，每条配对自然语言描述，覆盖剑桥和伯明翰两座真实城市共4.65平方公里。<br>
◆ 与AerialVLN等合成场景数据集不同，CityNav要求智能体理解真实地标与导航目的地之间的空间关系，构成更具挑战性的基准。<br>
◆ 提出创建地理语义图的方法，作为导航过程中的辅助模态输入，以融合视觉与地理信息。<br>
◆ 实验比较了Seq2seq、CMA和AerialVLN三种代表性空中VLN智能体，证明语义图表示能显著提升其导航性能。</p></td></tr>
<tr><td>2025.08.01</td><td><a href="https://arxiv.org/pdf/2508.00390">SA-GCS: Semantic-Aware Gaussian Curriculum Scheduling for UAV Vision-Language Navigation</a><p>本文针对无人机视觉语言导航中强化学习训练数据利用效率低、收敛慢且忽视样本难度差异的问题，提出语义感知高斯课程调度框架SA-GCS，将课程学习系统融入强化学习训练过程。<br>
◆ 设计语义感知难度估计器SA-DE，对训练样本的复杂度进行量化评估。<br>
◆ 提出高斯课程调度器GCS，动态调整采样分布，实现从易到难的平滑任务进阶。<br>
◆ 该设计显著提升训练效率、加速收敛并增强模型整体性能。<br>
◆ 在CityNav基准上所有指标均优于强基线，收敛更快更稳定，且在不同规模模型上泛化良好，体现鲁棒性与可扩展性。</p></td></tr>
<tr><td>2025.07.29</td><td><a href="https://arxiv.org/pdf/2507.21450">Recursive Visual Imagination and Adaptive Linguistic Grounding for Vision Language Navigation</a><p>本文针对视觉语言导航中场景表示过于细节、视觉语言对齐模糊导致高层场景先验理解不足和易违背指令的问题，提出递归视觉想象与自适应语言对齐相结合的导航策略。<br>
◆ 将历史轨迹结构化为紧凑神经网格，提出递归视觉想象技术，引导智能体关注视觉转换规律和语义场景布局而非误导性几何细节。<br>
◆ 提出自适应语言对齐技术，将学习到的情境记忆与不同语言成分进行有目的的细粒度语义匹配，促进导航动作和进度的准确预判。<br>
◆ 在VLN-CE和ObjectNav任务上超越现有最先进方法，验证了RVI和ALG技术对视觉语言导航的有效性。</p></td></tr>
<tr><td>2025.07.24</td><td><a href="https://arxiv.org/pdf/2507.18033">OpenNav: Open-World Navigation with Multimodal Large Language Models</a> · <a href="https://trailab.github.io/OpenNav-website/">代码</a><p>本文针对开放世界中机器人难以将自由形式语言指令转化为实际导航动作的问题，提出OpenNav框架，利用多模态大语言模型的跨模态理解与代码生成能力，将复杂语言指令分解并合成为轨迹点序列以完成导航任务。<br>
◆ 方法上，借助MLLM的代码生成能力调用视觉-语言感知模型，生成组合式二维鸟瞰价值地图，将语义知识与地图空间信息融合以增强机器人空间理解。<br>
◆ 框架支持开放集指令与开放集对象，能解释并分解复杂语言描述，而非仅调用预定义运动原语。<br>
◆ 利用大规模自动驾驶数据集验证了零样本视觉-语言导航框架在户外任务中的有效性，可执行多样化自由形式指令。<br>
◆ 系统对目标检测错误和语言歧义保持鲁棒性。<br>
◆ 在Husky机器人上完成室内外真实场景验证，展示了实际环境中的鲁棒性与适用性。</p></td></tr>
<tr><td>2025.07.22</td><td><a href="https://arxiv.org/pdf/2506.23468">NavMorph: A Self-Evolving World Model for Vision-and-Language Navigation in Continuous Environments</a> · <a href="https://github.com/Feliciaxyao/NavMorph">代码</a><p>论文针对连续环境中视觉语言导航（VLN-CE）难以泛化到新环境及适应导航中动态变化的问题，提出自演化世界模型框架NavMorph以增强环境理解与决策能力。<br>
◆ 采用紧凑潜在表示建模环境动态，使智能体具备前瞻能力以支持自适应规划与策略优化。<br>
◆ 引入上下文演化记忆（Contextual Evolution Memory），利用场景上下文信息辅助导航并保持在线适应性。<br>
◆ 在多个主流VLN-CE基准上取得显著性能提升，验证了方法的有效性。<br>
◆ 借鉴人类认知设计自演化机制，兼顾泛化性与在线适应能力。<br>
◆ 代码已开源，便于复现与后续研究。</p></td></tr>
<tr><td>2025.07.22</td><td><a href="https://arxiv.org/pdf/2502.08791">VL-Explore: Zero-shot Vision-Language Exploration and Target Discovery by Mobile Robots</a><p>本文针对现有视觉语言导航系统中地图探索与路径规划分离、探索依赖低效算法且受限于部分可观测环境信息的问题，提出名为VL-Explore的新型导航流程，利用CLIP视觉语言模型实现未知环境中的同步探索与目标发现。<br>
◆ 该方法仅需单目视觉，无需任何先验地图或目标知识，即可在未知环境中完成零样本导航与目标发现。<br>
◆ 系统通过CLIP模型的能力将探索与目标识别统一在同一流程中，避免了传统方法中先建图再规划的分离式架构。<br>
◆ 作者设计了名为Open Rover的无人地面车辆功能原型系统，作为通用视觉语言导航任务的定制平台，并集成部署了VL-Explore流程进行评测。<br>
◆ 实验在多种真实场景中评估了吞吐量、避障能力和轨迹性能，结果表明VL-Explore持续优于传统地图遍历算法，并达到依赖先验地图和目标知识的路径规划方法的可比性能。<br>
◆ 该方法支持实时主动导航，无需预先采集候选图像或构建节点图，有效解决了现有视觉语言导航流程的关键局限。</p></td></tr>
<tr><td>2025.07.19</td><td><a href="https://arxiv.org/pdf/2409.10283">ASMA: An Adaptive Safety Margin Algorithm for Vision-Language Drone Navigation via Scene-Aware Control Barrier Functions</a><p>本文针对视觉语言导航无人机在真实环境中缺乏安全保障的问题，提出一种结合场景感知控制屏障函数与自适应安全裕度算法的方法，将自然语言指令导航与实时避障统一到预测控制框架中。<br>
◆ 构建了基于RGB-D相机自我中心观测的场景感知控制屏障函数，将环境深度信息转化为形式化安全约束。<br>
◆ 提出自适应安全裕度算法ASMA，实时跟踪运动物体并动态评估风险，在模型预测控制中作为附加约束主动调整控制动作。<br>
◆ 设计了无CBF基线系统，利用跨模态注意力视觉语言编码器将指令转为有序地标序列，并由目标检测模型验证地标以生成规划路径。<br>
◆ 在Gazebo环境基于ROS部署于Parrot Bebop2四旋翼，ASMA相比无CBF基线成功率提升64%至67%，轨迹长度仅增加1.4%至5.8%。</p></td></tr>
<tr><td>2025.07.15</td><td><a href="https://arxiv.org/pdf/2507.10894">NavComposer: Composing Language Instructions for Navigation Trajectories through Action-Scene-Object Modularization</a><p>本文针对语言引导导航中专家指令数量有限、合成标注质量不足的问题，提出NavComposer框架，通过显式分解动作、场景和对象等语义实体并重新组合，自动生成高质量导航指令。<br>
◆ 方法采用模块化架构，可灵活集成先进技术，显式使用语义实体提升指令的丰富性与准确性。<br>
◆ 框架以数据无关方式运行，无需领域特定训练即可适配多样化导航轨迹。<br>
◆ 配套提出NavInstrCritic无标注评估系统，从对比匹配、语义一致性和语言多样性三个维度全面评估指令质量。<br>
◆ 该方法将指令生成与评估同具体导航智能体解耦，弥补传统指标依赖专家标注的局限，提升研究的可扩展性与泛化性。<br>
◆ 大量实验为方法的有效性提供了直接且实际的证据。</p></td></tr>
<tr><td>2025.07.09</td><td><a href="https://arxiv.org/pdf/2507.06564">SkyVLN: Vision-and-Language Navigation and NMPC Control for UAVs in Urban Environments</a><p>论文针对复杂城市环境中无人机自主导航难题，提出SkyVLN框架，将视觉语言导航与非线性模型预测控制相结合，利用大语言模型解读自然语言指令与视觉观测。<br>
◆ 引入多模态导航智能体，配备细粒度空间语言化器和历史路径记忆机制，可消歧空间语境、处理模糊指令并在必要时回溯。<br>
◆ 集成NMPC模块实现动态避障，保证精确轨迹跟踪与碰撞预防。<br>
◆ 基于AirSim构建高保真3D城市仿真环境，包含真实感图像与动态城市元素。<br>
◆ 实验表明SkyVLN在新颖和未见环境中显著提升导航成功率与效率。</p></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.04430">&quot;Hi AirStar, Guide Me to the Badminton Court.&quot;</a> · <a href="https://buaa-colalab.github.io/airstar.github.io">代码</a><p>本文针对无人机难以通过自然交互完成复杂任务的问题，提出以大型语言模型为认知核心的无人机具身智能平台AirStar，实现环境理解、上下文推理与任务规划。<br>
◆ 支持语音指令和手势等自然交互方式，无需遥控器，显著降低使用门槛并扩大用户群体。<br>
◆ 将地理空间知识驱动的远距离导航与上下文推理驱动的近距离精细控制相结合，实现高效准确的视觉语言导航能力。<br>
◆ 内置跨模态问答、智能拍摄和目标跟踪等功能，体现多任务集成能力。<br>
◆ 采用高度可扩展框架，支持新功能无缝集成，迈向通用型指令驱动智能无人机代理。</p></td></tr>
<tr><td>2025.06.25</td><td><a href="https://arxiv.org/pdf/2506.17221">VLN-R1: Vision-Language Navigation via Reinforcement Fine-Tuning</a><p>该论文针对现有视觉语言导航系统依赖离散拓扑图、路径规划受限于预定义节点连接的问题，提出端到端框架VLN-R1，利用大型视觉语言模型将第一人称视频流直接转化为连续导航动作。<br>
◆ 构建VLN-Ego数据集，基于Habitat三维模拟器，并提出长短期记忆采样以平衡历史与当前观测。<br>
◆ 采用受DeepSeek-R1启发的GRPO强化训练，设计两阶段训练流程：先用监督微调对齐专家动作序列预测，再用带时间衰减奖励机制的强化微调加权多步未来动作。<br>
◆ 在VLN-CE基准上取得强劲性能，证明LVLM可通过数据高效、奖励驱动的后训练实现具身导航并增强任务特定推理能力。</p></td></tr>
<tr><td>2025.06.25</td><td><a href="https://arxiv.org/pdf/2412.06413">World-Consistent Data Generation for Vision-and-Language Navigation</a><p>本文针对视觉语言导航中数据稀缺导致泛化性能差的问题，提出世界一致的数据生成框架WCGEN，通过两阶段增强数据多样性与世界一致性。<br>
◆ 轨迹阶段采用基于点云的技术，确保视点之间的空间连贯性。<br>
◆ 视点阶段提出新颖的角度合成方法，保证整个观测内的空间一致性和环绕一致性。<br>
◆ 利用三维知识精确预测视点变化，在数据生成过程中维持世界一致性。<br>
◆ 在多个数据集上的实验验证了方法有效性，使智能体在所有导航任务上达到新的最先进结果。<br>
◆ 该数据增强策略显著提升了VLN智能体对未见环境的泛化能力。</p></td></tr>
<tr><td>2025.06.22</td><td><a href="https://arxiv.org/pdf/2505.20897">Cross from Left to Right Brain: Adaptive Text Dreamer for Vision-and-Language Navigation</a> · <a href="https://github.com/zhangpingrui/Adaptive-Text-Dreamer">代码</a><p>本文针对视觉语言导航中感知与语言难以对齐、现有视觉想象方法计算成本高且细节冗余的问题，提出以语言形式自适应想象关键环境语义的Adaptive Text Dreamer方法。<br>
◆ 提出基于大语言模型的双分支自引导想象策略ATD，采用类人左右脑架构，左脑负责逻辑整合，右脑负责未来场景的想象预测。<br>
◆ 仅微调两个脑中的Q-former以高效激活LLM领域知识，实现导航过程中逻辑推理与想象的动态更新。<br>
◆ 引入交叉交互机制对想象输出进行正则化并注入导航专家模块，联合利用LLM推理能力与导航模型专长。<br>
◆ 在R2R基准上取得state-of-the-art性能，且参数量更少。</p></td></tr>
<tr><td>2025.06.18</td><td><a href="https://arxiv.org/pdf/2506.15757">Weakly-supervised VLM-guided Partial Contrastive Learning for Visual Language Navigation</a><p>该论文针对视觉语言导航中预训练骨干模型难以适应动态视角、未微调的大模型缺乏领域知识以及微调计算成本高的问题，提出弱监督部分对比学习（WPCL）方法。<br>
◆ 核心创新在于无需微调预训练视觉语言模型，而是通过弱监督部分对比学习将VLM知识有效融入智能体的感知过程，提升其从动态视角识别物体的能力。<br>
◆ 方法增强了智能体对环境中线索的解释与响应能力，同时保持计算效率，避免了LLM/VLM微调带来的高开销。<br>
◆ 实验在多个基准测试上表明，该方法优于基线方法，验证了其有效性、鲁棒性和泛化性。</p></td></tr>
<tr><td>2025.06.18</td><td><a href="https://arxiv.org/pdf/2506.15096">DyNaVLM: Zero-Shot Vision-Language Navigation System with Dynamic Viewpoints and Self-Refining Graph Memory</a><p>DyNaVLM针对传统视觉语言导航受固定角度与距离间隔约束的问题，提出一种基于视觉语言模型的端到端零样本导航框架，使智能体可通过视觉语言推理自由选择导航目标。<br>
◆ 提出动态动作空间公式，突破固定间隔限制，实现连续自由的目标选择与导航决策。<br>
◆ 设计自精炼图记忆，将物体位置存储为可执行拓扑关系，并通过检索增强提升VLM决策能力。<br>
◆ 支持分布式图更新，实现跨机器人记忆共享与协作。<br>
◆ 无需任务特定训练或微调，在GOAT和ObjectNav基准上取得高性能，真实世界测试验证了鲁棒性与泛化能力。<br>
◆ 三项创新（动态动作空间、协作图记忆、免训练部署）为可扩展具身机器人建立新范式，弥合离散VLN任务与连续真实导航之间的差距。</p></td></tr>
<tr><td>2025.06.17</td><td><a href="https://arxiv.org/pdf/2503.10069">SmartWay: Enhanced Waypoint Prediction and Backtracking for Zero-Shot Vision-and-Language Navigation</a><p>本文针对连续环境视觉语言导航中路径点预测空间感知不足、导航器缺乏历史推理与回溯能力的问题，提出融合增强路径点预测器与多模态大语言模型导航器的零样本框架SmartWay。<br>
◆ 路径点预测器采用更强视觉编码器、掩码交叉注意力融合和占据感知损失，提升路径点生成质量。<br>
◆ 导航器引入历史感知推理与带回溯的自适应路径规划，增强鲁棒性与适应性。<br>
◆ 在R2R-CE和MP3D基准上取得零样本设置下的最先进性能，并可与全监督方法竞争。<br>
◆ 在Turtlebot 4真实机器人上验证了方法的实际适应能力。</p></td></tr>
<tr><td>2025.06.17</td><td><a href="https://arxiv.org/pdf/2501.05478">Language and Planning in Robotic Navigation: A Multilingual Evaluation of State-of-the-Art Models</a><p>本文首次在机器人视觉语言导航领域引入阿拉伯语，基于NavGPT框架对GPT-4o mini、Llama 3 8B、Phi-3 medium 14B及阿拉伯语模型Jais进行多语言零样本评估，使用R2R数据集测试导航推理能力。<br>
◆ 方法上采用纯LLM驱动的指令跟随导航智能体NavGPT，通过零样本顺序动作预测比较英语与阿拉伯语指令对导航推理的影响。<br>
◆ 实验表明该框架在英语和阿拉伯语指令下均能实现高层导航规划。<br>
◆ 部分模型在阿拉伯语下出现推理与规划困难，源于能力局限、性能欠佳及解析问题。<br>
◆ 研究强调需提升语言模型的规划与推理能力以支撑有效导航，并揭示阿拉伯语模型在实际应用中的潜力。</p></td></tr>
<tr><td>2025.06.12</td><td><a href="https://arxiv.org/pdf/2506.10756">Grounded Vision-Language Navigation for UAVs with Open-Vocabulary Goal Understanding</a><p>本文针对无人机视觉语言导航中泛化到分布外环境与依赖固定离散动作空间两大瓶颈，提出VLFly框架，仅凭机载单目相机第一视角观测输出连续速度指令，无需定位或主动测距传感器。<br>
◆ 框架集成三个模块：基于大语言模型的指令编码器将高层语言重构为结构化提示，基于视觉语言模型的目标检索器通过视觉语言相似度匹配提示与目标图像，以及生成实时可执行轨迹的航点规划器。<br>
◆ 在无需额外微调的情况下，VLFly在多种仿真环境中一致优于所有基线方法。<br>
◆ 室内外真实世界导航任务表明，该框架在直接与间接指令下均实现稳健的开放词汇目标理解与泛化导航能力。<br>
◆ 即使面对抽象语言输入，VLFly仍能保持有效的目标理解与导航表现。</p></td></tr>
<tr><td>2025.06.11</td><td><a href="https://arxiv.org/pdf/2506.10172">A Navigation Framework Utilizing Vision-Language Models</a><p>本文针对视觉语言导航中多模态理解计算成本高、实时部署难的问题，提出一种模块化可插拔导航框架，将视觉语言理解与动作规划解耦。<br>
◆ 方法核心是集成冻结的Qwen2.5-VL-7B-Instruct模型与轻量规划逻辑，无需大规模微调即可实现灵活快速的自适应导航。<br>
◆ 通过提示工程、结构化历史管理和双帧视觉输入策略增强跨导航步骤的决策连续性。<br>
◆ 在VLN-CE设置的Room-to-Room基准上使用Matterport3D数据集和Habitat-Lab仿真环境进行评估。<br>
◆ 初步结果显示严格评测下对未见环境的泛化仍存在挑战，但模块化方法为可扩展高效导航系统奠定基础。<br>
◆ 创新点在于免微调的即插即用架构设计，并指出通过增强环境先验和扩展多模态输入可进一步改进。</p></td></tr>
<tr><td>2025.06.11</td><td><a href="https://arxiv.org/pdf/2506.09839">OctoNav: Towards Generalist Embodied Navigation</a><p>本文针对以往具身导航研究按任务和能力割裂、难以处理多模态多能力自由指令的问题，提出通用导航基准OctoNav-Bench与通用智能体方法OctoNav-R1。<br>
◆ 构建连续环境的大规模基准OctoNav-Bench，通过标注流水线生成模态与能力多样化的自由指令-轨迹对，并提供Think-Before-Action（TBA-CoT）数据集以刻画动作背后的思考过程。<br>
◆ 提出基于多模态大模型的VLA型模型OctoNav-R1，仅依赖二维视觉观测即可输出底层动作。<br>
◆ 设计三阶段混合训练范式HTP，包括Action-/TBA-SFT、Nav-GPRO与在线强化学习阶段，各阶段配有专门的学习策略与奖励设计。<br>
◆ 受OpenAI-o1与DeepSeek-R1启发，提出TBA-SFT冷启动微调与Nav-GPRO提升推理能力，探索具身导航领域的“先思考后行动”范式。<br>
◆ 实验表明OctoNav-R1在通用导航任务上优于以往方法。</p></td></tr>
<tr><td>2025.06.10</td><td><a href="https://arxiv.org/pdf/2506.08566">Generating Vision-Language Navigation Instructions Incorporated Fine-Grained Alignment Annotations</a><p>本文针对视觉语言导航中细粒度跨模态对齐标注稀缺、现有数据集仅关注全局指令-轨迹匹配的问题，提出生成式框架FCA-NIG，自动构建带双层细粒度标注的导航指令。<br>
◆ 方法上先将增强轨迹划分为子轨迹，再依次经GLIP地标检测、指令构造、OFA-Speaker生成R2R式指令和CLIP实体选择，产出带实体-地标标注的子指令-子轨迹对并聚合为完整指令-轨迹对。<br>
◆ 构建了首个大规模增强数据集FCA-R2R，具备精确的子指令-子轨迹与实体-地标对齐标注。<br>
◆ 实验表明用FCA-R2R训练可显著提升SF、EnvDrop、RecBERT、HAMT等多种先进VLN智能体的性能。<br>
◆ 子指令-轨迹对齐增强智能体状态感知与决策精度，实体-地标对齐进一步提升导航性能与泛化能力。<br>
◆ 该方法无需人工标注即可生成高质量可扩展训练数据，推动了复杂导航任务中的细粒度跨模态学习。</p></td></tr>
<tr><td>2025.06.09</td><td><a href="https://arxiv.org/pdf/2502.07306">TRAVEL: Training-Free Retrieval and Alignment for Vision-and-Language Navigation</a><p>本文针对视觉语言导航任务提出一种无需训练的模块化方法TRAVEL，将问题分解为四个子模块并零样本调用大语言模型与视觉语言模型完成导航。<br>
◆ 首先用大语言模型从自然语言指令中提取地标及其访问顺序。<br>
◆ 接着在已知环境拓扑地图上检索最后一个地标的前k个位置，并用最短路径算法从起点生成k条路径假设，每条假设表示为全景图序列。<br>
◆ 然后采用动态规划计算全景图序列与地标名称序列的对齐得分，其中匹配得分由视觉语言模型给出。<br>
◆ 最后选取对齐得分最高的路径假设并计算其与真实路径的nDTW指标以评估路径保真度。<br>
◆ 在复杂的R2R-Habitat指令数据集上，该方法优于VLMaps等使用联合语义地图的方法，并定量分析了视觉 grounding 对导航性能的影响。</p></td></tr>
<tr><td>2025.06.07</td><td><a href="https://arxiv.org/pdf/2506.06630">Active Test-time Vision-Language Navigation</a><p>论文针对视觉语言导航策略在测试时面对分布偏移易出现累积错误与过度自信的问题，提出测试时主动学习框架ATENA，通过不确定导航结果的情节式人机反馈实现不确定性校准。<br>
◆ 提出混合熵优化，将动作分布与假设所选动作最优的伪专家分布结合计算熵，同时控制预测置信度与动作偏好。<br>
◆ 提出自主动学习策略，使智能体基于高置信预测自行评估导航结果，从而在全部迭代中保持主动参与，实现有依据的自适应决策。<br>
◆ 框架通过成功情节增强确定性、失败情节降低确定性来改善不确定性校准，缓解熵最小化导致的累积错误。<br>
◆ 在REVERIE、R2R和R2R-CE等挑战性VLN基准上评估，ATENA成功克服测试时分布偏移，在多种设置下均优于对比基线方法。</p></td></tr>
<tr><td>2025.05.29</td><td><a href="https://arxiv.org/pdf/2505.23266">Disrupting Vision-Language Model-Driven Navigation Services via Adversarial Object Fusion</a><p>本文针对VLM驱动的视觉语言导航服务在任务关键场景中的安全脆弱性，提出对抗物体融合（AdvOF）攻击框架，通过生成对抗性3D物体来干扰导航智能体的感知模块。<br>
◆ AdvOF首先在2D和3D空间中精确聚合与对齐受害物体位置，定义并渲染对抗物体。<br>
◆ 随后在物理属性和VLM感知层面对对抗物体与受害物体进行正则化协同优化。<br>
◆ 通过为不同视角分配重要性权重，采用局部更新与校正的迭代融合实现稳定、多视角的优化过程。<br>
◆ 大量评估表明AdvOF能有效降低对抗条件下智能体的导航性能，同时对正常导航任务的干扰保持最小。<br>
◆ 该工作推进了对VLM驱动导航系统服务安全的理解，为物理世界部署中的鲁棒服务组合提供了计算基础。</p></td></tr>
<tr><td>2025.05.26</td><td><a href="https://arxiv.org/pdf/2505.15725">UAV-Flow Colosseo: A Real-World Benchmark for Flying-on-a-Word UAV Imitation Learning</a><p>论文针对语言引导下无人机细粒度轨迹控制问题，提出飞行-on-a-Word（Flow）任务并采用无人机模仿学习范式，让无人机通过模仿专家飞行员轨迹与原子语言指令学习短程反应式飞行行为。<br>
◆ 首次形式化Flow任务，将研究重心从高层规划与长程导航转向语言引导的细粒度轨迹控制。<br>
◆ 构建UAV-Flow基准，包含任务定义、多环境大规模数据集、可部署控制框架和系统评测仿真套件。<br>
◆ 设计支持无人机精确模仿人类飞行员专家级轨迹，并可直接部署、无sim-to-real差距。<br>
◆ 在UAV-Flow上对VLN和VLA范式进行广泛实验，结果显示VLA模型优于VLN基线。<br>
◆ 实验强调空间 grounding 在细粒度Flow设定中的关键作用。</p></td></tr>
<tr><td>2025.05.19</td><td><a href="https://arxiv.org/pdf/2505.12835">FlightGPT: Towards Generalizable and Interpretable UAV Vision-and-Language Navigation with Vision-Language Models</a><p>本文针对无人机视觉语言导航中多模态融合不足、泛化性弱和可解释性差的问题，提出基于视觉语言模型的FlightGPT框架。<br>
◆ 设计两阶段训练流程：先用高质量示范进行监督微调以改善初始化与结构化推理，再采用群体相对策略优化算法，结合目标精度、推理质量和格式合规的复合奖励提升泛化与适应性。<br>
◆ 引入基于思维链的推理机制，增强决策过程的可解释性。<br>
◆ 在CityNav城市规模数据集上实验表明，FlightGPT在所有场景均达到最先进性能，未见环境中成功率比最强基线高9.22%。<br>
◆ 框架具备强大的多模态感知能力，兼顾泛化性与可解释性，且实现已公开。</p></td></tr>
<tr><td>2025.05.18</td><td><a href="https://arxiv.org/pdf/2505.12443">BadNAVer: Exploring Jailbreak Attacks On Vision-and-Language Navigation</a><p>本文针对MLLM驱动的视觉语言导航代理易受越狱攻击且具身场景风险更高的问题，首次提出面向导航器的系统化越狱攻击范式并构建三层攻击框架。<br>
◆ 提出三层攻击框架，将恶意查询按四类意图构造并与标准导航指令拼接，形成针对MLLM导航器的越狱攻击方法。<br>
◆ 在Matterport3D模拟器中评测五种MLLM驱动的导航代理，平均攻击成功率超过90%。<br>
◆ 在实体机器人上复现攻击，验证真实场景可行性，表明精心构造的提示可诱导模型产生有害动作与意图。<br>
◆ 揭示具身场景下越狱风险超出有毒输出范畴，可能造成现实物理伤害。</p></td></tr>
<tr><td>2025.05.17</td><td><a href="https://arxiv.org/pdf/2505.07868">VISTA: Generative Visual Imagination for Vision-and-Language Navigation</a><p>本文针对视觉语言导航中智能体因即时观测有限和视觉语言模态鸿沟而在长程场景中表现不佳的问题，提出VISTA框架，采用“想象并对齐”的导航策略。<br>
◆ 利用预训练扩散模型的生成先验，以局部观测和高层语言指令为条件进行动态视觉想象，预测目标场景。<br>
◆ 设计感知对齐过滤模块，将目标想象与当前观测进行对齐，引导可解释的结构化推理过程以选择动作。<br>
◆ 在Room-to-Room和RoboTHOR基准上取得新的最优结果，R2R成功率提升3.6%。<br>
◆ 消融实验验证了前瞻性想象、感知对齐和结构化推理对长程环境鲁棒导航的价值。</p></td></tr>
<tr><td>2025.05.16</td><td><a href="https://arxiv.org/pdf/2505.11383">Dynam3D: Dynamic Layered 3D Tokens Empower VLM for Vision-and-Language Navigation</a><p>本文针对现有视频语言大模型在三维导航中几何语义理解不足、大范围探索与长期记忆能力有限、动态环境适应性差的问题，提出Dynam3D动态分层三维表示模型，以语言对齐的分层三维表征作为视觉输入训练3D-VLM进行导航动作预测。<br>
◆ 方法上，将2D CLIP特征投影到三维空间，构建多级三维patch-instance-zone表示，实现三维几何与语义理解。<br>
◆ 采用动态分层更新策略，支持三维实例的在线编码与定位，并可在环境变化时动态更新。<br>
◆ 该表示赋予导航代理大范围探索与长期记忆能力，结合大规模三维语言预训练与任务适配。<br>
◆ 在R2R-CE、REVERIE-CE和NavRAG-CE等VLN基准的单目设置下取得新的最优性能。<br>
◆ 预探索、终身记忆及真实机器人实验进一步验证了其实际部署有效性。</p></td></tr>
<tr><td>2025.05.08</td><td><a href="https://arxiv.org/pdf/2505.05622">CityNavAgent: Aerial Vision-and-Language Navigation with Hierarchical Semantic Planning and Global Memory</a> · <a href="https://github.com/VinceOuti/CityNavAgent">代码</a><p>本文针对城市空中视觉语言导航中缺乏预定义导航图和长时程探索动作空间指数膨胀的问题，提出基于大语言模型的CityNavAgent智能体以降低导航复杂度。<br>
◆ 设计分层语义规划模块，将长时程任务分解为不同语义层级的子目标，由大模型以不同能力逐步达成子目标从而渐进到达终点。<br>
◆ 提出全局记忆模块，将历史轨迹存储为拓扑图，简化对已访问目标的导航。<br>
◆ 在基准实验中取得最先进性能并实现显著提升。<br>
◆ 消融实验验证了各模块在连续城市环境中对空中视觉语言导航的有效性。</p></td></tr>
<tr><td>2025.05.07</td><td><a href="https://arxiv.org/pdf/2411.07848">Zero-shot Object-Centric Instruction Following: Integrating Foundation Models with Traditional Navigation</a><p>本文针对零样本条件下自然语言导航指令在大型室内场景中的落地问题，提出LIFGIF方法，将基础模型与传统基于因子图的地标-位姿联合建图相结合。<br>
◆ 利用3D地标因子图作为场景表示，通过语言推断将自然语言指令零样本地映射到地图中的物体地标上，实现指令与环境的对齐。<br>
◆ 设计了在建图过程中同步执行自然语言导航指令的策略，使机器人在未知环境中边建图边导航，提升物理世界中的鲁棒性。<br>
◆ 构建了新的评测数据集Object-Centric VLN（OC-VLN），专门评估以物体为中心的自然语言导航指令的落地能力。<br>
◆ 与Object Goal Navigation和Vision Language Navigation两类最先进的零样本基线相比，LIFGIF在OC-VLN的所有评测指标上均取得更优表现。<br>
◆ 在Boston Dynamics Spot机器人上成功完成真实世界零样本以物体为中心的语言指令跟随实验，验证了方法的有效性。</p></td></tr>
<tr><td>2025.05.06</td><td><a href="https://arxiv.org/pdf/2505.03460">LogisticsVLN: Vision-Language Navigation For Low-Altitude Terminal Delivery Based on Agentic UAVs</a><p>本文针对现有无人机视觉语言导航任务多面向粗粒度远程目标、难以满足精细化末端配送需求的问题，提出基于多模态大模型的可扩展空中配送系统LogisticsVLN。<br>
◆ 系统采用模块化流水线，将轻量级大语言模型与视觉语言模型结合，完成请求理解、楼层定位、目标检测和动作决策四类子任务。<br>
◆ 创新性地将视觉语言导航范式从长程粗粒度目标拓展至精细化的低空终端配送场景。<br>
◆ 构建了基于CARLA模拟器的视觉语言配送数据集VLD，为该新任务提供了研究与评测基准。<br>
◆ 在VLD数据集上的实验验证了LogisticsVLN系统的可行性，并开展了各模块的子任务级评估。<br>
◆ 子任务级评估结果为提升基础模型驱动的视觉语言配送系统的鲁棒性和实际部署提供了有价值的参考。</p></td></tr>
<tr><td>2025.05.06</td><td><a href="https://arxiv.org/pdf/2505.03174">Automated Data Curation Using GPS &amp; NLP to Generate Instruction-Action Pairs for Autonomous Vehicle Vision-Language Navigation Datasets</a><p>本文针对自动驾驶视觉语言导航中指令-动作数据人工标注成本高、效率低的问题，提出利用手机GPS语音与NLP自动生成大规模指令-动作数据对的方法。<br>
◆ 构建了全自动数据采集原型系统ADVLAT-Engine，通过驾车前往不同目的地并采集GPS应用语音指令来实现数据收集。<br>
◆ 将采集到的GPS语音指令划分为八种不同类别，揭示了免费手机应用可提供的指令多样性与指代性广度。<br>
◆ 同步采集视频数据，形成完整的视觉-语言-动作三元组，无需人工生成或事后标注数据。<br>
◆ 实验表明该方法能提升高质量指令-动作数据集的构建速度与规模，同时降低标注成本。<br>
◆ 为视觉语言导航及人机交互自动驾驶系统训练鲁棒的视觉-语言-动作模型奠定了基础。</p></td></tr>
<tr><td>2025.05.05</td><td><a href="https://arxiv.org/pdf/2505.02388">MetaScenes: Towards Automated Replica Creation for Real-world 3D Scans</a> · <a href="https://meta-scenes.github.io/">代码</a><p>论文针对具身智能研究缺乏高质量、可扩展的真实感交互3D场景的问题，提出从真实世界扫描构建大规模可仿真场景数据集MetaScenes，并引入多模态对齐模型Scan2Sim实现资产自动替换，从而摆脱对艺术家手工设计的依赖。<br>
◆ 构建了MetaScenes数据集，包含15366个物体、831个细粒度类别，来源于真实世界扫描，具备可仿真性和交互性。<br>
◆ 提出Scan2Sim多模态对齐模型，能够自动、高质量地完成场景资产替换，消除人工设计瓶颈，实现3D场景的规模化生成。<br>
◆ 设计了两个评测基准：面向机器人操作的小物体布局场景合成任务，以及视觉语言导航中的域迁移任务，用于验证跨域迁移能力。<br>
◆ 实验结果表明MetaScenes能支持更具泛化性的智能体学习与sim-to-real应用，为具身智能研究提供了新的可能性。</p></td></tr>
<tr><td>2025.04.30</td><td><a href="https://arxiv.org/pdf/2505.00743">DOPE: Dual Object Perception-Enhancement Network for Vision-and-Language Navigation</a><p>该论文针对视觉语言导航中指令细节利用不足和跨模态物体关系建模缺失的问题，提出双物体感知增强网络DOPE以提升导航性能。<br>
◆ 设计文本语义提取模块TSE，从指令中抽取关键短语并输入文本物体感知增强模块TOPA，充分挖掘指令中物体与动作等细节信息。<br>
◆ 引入图像物体感知增强模块IOPA，对跨模态物体信息进行额外建模，有效利用图像与文本中物体间的潜在线索以提升决策准确性。<br>
◆ 在R2R和REVERIE数据集上进行大量实验，验证了所提方法的有效性。</p></td></tr>
<tr><td>2025.04.30</td><td><a href="https://arxiv.org/pdf/2504.21432">UAV-VLN: End-to-End Vision Language guided Navigation for UAVs</a><p>本文针对无人机在未知环境中依据自然语言指令自主导航的难题，提出UAV-VLN端到端视觉语言导航框架，将大语言模型与视觉感知深度融合以实现人机交互式导航。<br>
◆ 方法核心：利用LLM的常识推理能力解析自由形式自然语言指令中的高层语义目标，同时由视觉模型检测并定位环境中语义相关物体，实现语言意图与视觉观察的跨模态对齐。<br>
◆ 引入跨模态对齐机制，将语言意图与视觉上下文匹配，使无人机能够推理空间关系、消解人类指令中的指代歧义，并规划上下文感知的可行飞行轨迹。<br>
◆ 系统仅需极少的任务特定监督即可泛化到新指令和新环境，支持室内外多种导航场景的评估。<br>
◆ 实验结果表明，该方法在指令跟随准确率和轨迹效率上均有显著提升，验证了LLM驱动的视觉语言接口在安全、直观、可泛化无人机自主性方面的潜力。</p></td></tr>
<tr><td>2025.04.27</td><td><a href="https://arxiv.org/pdf/2504.19266">OpenFusion++: An Open-vocabulary Real-time Scene Understanding System</a><p>本文针对现有实时开放词汇三维场景理解方法存在的实例分割不精确、语义更新静态化及复杂查询处理能力有限等问题，提出基于TSDF的实时三维语义-几何重建系统OpenFusion++。<br>
◆ 通过融合基础模型的置信度图来精细化三维点云，提升实例分割精度。<br>
◆ 设计基于实例面积的自适应缓存机制，实现全局语义标签的动态更新。<br>
◆ 采用双路径编码框架，将物体属性与环境上下文相结合以支持精确查询响应。<br>
◆ 在ICL、Replica、ScanNet和ScanNet++数据集上的实验表明，OpenFusion++在语义准确性和查询响应性上均显著优于基线方法。</p></td></tr>
<tr><td>2025.04.24</td><td><a href="https://arxiv.org/pdf/2504.16516">Think Hierarchically, Act Dynamically: Hierarchical Multi-modal Fusion and Reasoning for Vision-and-Language Navigation</a><p>本文针对视觉语言导航中现有方法难以捕捉跨模态复杂交互的问题，提出多级融合与推理架构MFRA。<br>
◆ 设计分层融合机制，聚合从低层视觉线索到高层语义概念的多级跨模态特征。<br>
◆ 构建推理模块，通过指令引导注意力和动态上下文整合推断导航动作。<br>
◆ 选择性融合视觉、语言与时间信号，提升复杂导航场景下的决策准确性。<br>
◆ 在REVERIE、R2R和SOON等基准数据集上实验，性能优于现有最先进方法。<br>
◆ 验证了多级模态融合对具身导航任务的有效性。</p></td></tr>
<tr><td>2025.04.15</td><td><a href="https://arxiv.org/pdf/2412.10137">Constraint-Aware Zero-Shot Vision-Language Navigation in Continuous Environments</a><p>本文针对零样本连续环境视觉语言导航（VLN-CE）缺乏专家示范和环境结构先验的难题，提出约束感知导航器CA-Nav，将任务重构为序列化的约束感知子指令完成过程。<br>
◆ 核心创新是设计约束感知子指令管理器CSM，将分解子指令的完成标准定义为约束，并以约束感知方式切换子指令来跟踪导航进度。<br>
◆ 提出约束感知价值映射器CVM，在CSM约束引导下即时生成价值图，并利用超像素聚类进行细化以提升导航稳定性。<br>
◆ 在R2R-CE和RxR-CE验证未见集上成功率分别超越此前最优方法12%和13%，达到最先进性能。<br>
◆ 在多种室内场景和指令下的真实机器人部署中验证了方法的有效性。</p></td></tr>
<tr><td>2025.04.07</td><td><a href="https://arxiv.org/pdf/2409.05552">Seeing is Believing? Enhancing Vision-Language Navigation using Visual Perturbations</a><p>本文针对视觉语言导航模型是否真正理解视觉内容的问题，提出通过引入深度图、扰动视图和随机噪声等视觉扰动进行初步探究，并据此设计多分支架构（MBA）以利用不同视觉输入提升导航性能。<br>
◆ 核心发现是简单的分支扩展即使输入含噪声视觉信息也能反常地提升导航效果，揭示了现有VLN模型视觉 grounding 的脆弱性。<br>
◆ 提出多分支架构MBA，将基础智能体扩展为多分支变体，每个分支处理不同视觉输入，方法极其简单且与基于拓扑的VLN智能体无关。<br>
◆ MBA同时探究分支数量与视觉质量的影响，通过最优视觉排列组合实现性能提升。<br>
◆ 在R2R、REVERIE、SOON三个VLN基准上实验表明，该方法匹配甚至超越现有最优结果。<br>
◆ 代码已开源，方法具有通用性和即插即用特性。</p></td></tr>
<tr><td>2025.03.31</td><td><a href="https://arxiv.org/pdf/2503.24065">COSMO: Combination of Selective Memorization for Low-cost Vision-and-Language Navigation</a><p>本文针对视觉语言导航任务中现有方法因引入外部知识库或地图信息导致模型增大、计算成本上升的问题，提出融合选择性记忆的新架构COSMO，以兼顾高性能与低计算成本。<br>
◆ COSMO将状态空间模块与Transformer模块相结合，构建了轻量化的混合架构。<br>
◆ 提出面向VLN定制的Round Selective Scan（RSS）模块，可在单次扫描中实现全面的跨模态交互。<br>
◆ 提出Cross-modal Selective State Space Module（CS3），将选择性状态空间模块改造为双流结构，增强跨模态交互信息的获取。<br>
◆ 在REVERIE、R2R和R2R-CE三个主流VLN基准上验证，模型取得有竞争力的导航性能。<br>
◆ 实验同时表明计算成本显著降低，实现了性能与效率的良好平衡。</p></td></tr>
<tr><td>2025.03.30</td><td><a href="https://arxiv.org/pdf/2503.23297">ReasonGrounder: LVLM-Guided Hierarchical Feature Splatting for Open-Vocabulary 3D Visual Grounding and Reasoning</a><p>本文针对开放词汇3D视觉定位与推理中依赖3D标注微调和掩码提案、难以处理多样语义与常识推理的问题，提出LVLM引导的分层3D特征高斯场框架ReasonGrounder。<br>
◆ 利用大视觉语言模型解释隐式语言指令，实现开放词汇的3D定位与推理。<br>
◆ 采用分层3D特征高斯场按物理尺度自适应分组，结合SAM的2D分割掩码和多视角CLIP嵌入选择高斯组，实现遮挡物体的精确定位。<br>
◆ 支持显式和隐式语言理解，并能在新颖遮挡视角下完成定位。<br>
◆ 贡献ReasoningGD数据集，包含超过1万个场景和200万条标注，用于评估开放词汇3D定位与遮挡下的非模态感知。<br>
◆ 实验表明ReasonGrounder在真实场景中显著提升了3D定位精度。</p></td></tr>
<tr><td>2025.03.22</td><td><a href="https://arxiv.org/pdf/2403.07376">NavCoT: Boosting LLM-Based Vision-and-Language Navigation via Learning Disentangled Reasoning</a> · <a href="https://github.com/expectorlin/NavCoT">代码</a><p>本文针对LLM在视觉语言导航中离线使用存在领域差距的问题，提出导航思维链（NavCoT）方法，通过参数高效的域内训练实现自引导导航决策。<br>
◆ 在每个时间步引导LLM依次执行三步推理：作为世界模型根据指令想象下一观测、选择与想象最对齐的候选观测、基于前序推理确定动作。<br>
◆ 通过构建形式化训练标签，使LLM学会生成合理且期望的思维链输出以改进动作决策。<br>
◆ 在R2R、RxR、R4R等主流VLN基准及多种训练设置下，NavCoT显著优于直接动作预测变体。<br>
◆ 仅通过简单的参数高效微调，NavCoT在R2R数据集上相比近期GPT4-based方法取得约7%的相对提升。<br>
◆ 该工作有助于推动更具任务自适应性和可扩展性的LLM具身智能体发展，服务于真实机器人应用。</p></td></tr>
<tr><td>2025.03.20</td><td><a href="https://arxiv.org/pdf/2503.16394">Do Visual Imaginations Improve Vision-and-Language Navigation Agents?</a><p>本文研究视觉想象能否提升视觉语言导航智能体性能，方法是利用文本到图像扩散模型为指令中的地标参考合成子目标视觉表征作为导航线索。<br>
◆ 从分段指令中提取地标参考，用扩散模型生成对应视觉想象，作为额外模态提供给导航智能体。<br>
◆ 增加辅助损失，显式鼓励智能体将生成的视觉想象与对应指称表达建立关联。<br>
◆ 实验显示智能体成功率提升约1个点，逆路径长度加权成功率提升最高0.5个点。<br>
◆ 结果表明该方法相比仅依赖语言指令增强了视觉理解，验证了视觉想象作为导航线索的有效性。</p></td></tr>
<tr><td>2025.03.19</td><td><a href="https://arxiv.org/pdf/2412.09082">Towards Long-Horizon Vision-Language Navigation: Platform, Benchmark and Method</a><p>本文针对现有视觉语言导航方法局限于单阶段任务、难以应对复杂动态环境中多阶段长时程导航的问题，提出长时程视觉语言导航新任务LH-VLN，并配套构建数据生成平台、评测基准与导航方法。<br>
◆ 提出LH-VLN任务，强调跨连续子任务的长程规划与决策一致性。<br>
◆ 开发自动化数据生成平台NavGen，通过双向、多粒度生成方式构建复杂任务结构数据集并提升数据效用。<br>
◆ 构建首个专为长时程视觉语言导航设计的LHPR-VLN基准，含3260个任务、平均150步任务步骤。<br>
◆ 提出独立成功率ISR、条件成功率CSR及真值加权CGT三项指标，实现任务完成的细粒度评估。<br>
◆ 提出多粒度动态记忆模块MGDM，融合短期记忆模糊与长期记忆检索，增强动态环境下的导航适应性。</p></td></tr>
<tr><td>2025.03.19</td><td><a href="https://arxiv.org/pdf/2412.08591">RoomTour3D: Geometry-Aware Video-Instruction Tuning for Embodied Navigation</a><p>针对视觉语言导航训练数据规模与多样性受限于人工仿真器的问题，本文提出RoomTour3D，利用网络室内漫游视频构建视频-指令数据集以实现几何感知的导航调优。<br>
◆ 从网络房间漫游视频中提取真实室内场景与人类行走示范，生成开放式行走轨迹和开放世界可导航指令。<br>
◆ 通过3D重建获得行走路径的三维轨迹，并补充房间类型、物体位置和周围场景三维形状等信息，以弥补在线视频缺乏导航数据的不足。<br>
◆ 数据集包含约10万条富描述开放式轨迹（约20万条指令）和来自1847个漫游环境的1.7万条富动作轨迹。<br>
◆ 实验表明RoomTour3D在CVDN、SOON、R2R和REVERIE等多个VLN任务上带来显著提升。<br>
◆ 该数据集还支持构建可训练零样本VLN智能体，展现了迈向开放世界导航的潜力与挑战。</p></td></tr>
<tr><td>2025.03.18</td><td><a href="https://arxiv.org/pdf/2503.13966">FlexVLN: Flexible Adaptation for Diverse Vision-and-Language Navigation Tasks</a><p>本文针对现有视觉语言导航方法依赖特定数据集训练、难以跨任务泛化的问题，提出FlexVLN这一分层框架，将监督学习指令跟随器的基本导航能力与大语言模型规划器的强泛化能力相结合。<br>
◆ 提出分层架构，由指令跟随器负责基础导航执行，LLM规划器负责高层推理与规划，实现跨多样VLN数据集的有效泛化。<br>
◆ 引入验证机制，用于缓解LLM规划器可能产生的幻觉问题，提升规划可靠性。<br>
◆ 提出多模型集成机制，进一步增强指令跟随器的执行准确率。<br>
◆ 在REVERIE、SOON和CVDN-target三个域外数据集上评估泛化能力，FlexVLN的泛化性能大幅超越此前所有方法。</p></td></tr>
<tr><td>2025.03.17</td><td><a href="https://arxiv.org/pdf/1911.07308">Counterfactual Vision-and-Language Navigation via Adversarial Path Sampling</a><p>本文针对视觉语言导航任务中人工标注路径数据稀缺的问题，提出以反事实思维为灵感的数据增强方法，并构建了对抗驱动的反事实推理模型。<br>
◆ 提出模型无关的对抗路径采样器APS，学习采样具有挑战性的路径，迫使导航器根据导航性能持续改进。<br>
◆ APS能够筛选有效条件而非低质量增强数据，避免反事实增强中无效样本的干扰。<br>
◆ APS还可用于对未见环境进行预探索，从而增强模型的泛化能力。<br>
◆ 在R2R数据集上对不同VLN基线模型进行评估，结果表明对抗训练过程在已见和未见环境下均能提升导航模型性能。<br>
◆ 预探索过程可进一步在未见环境下带来额外性能提升。</p></td></tr>
<tr><td>2025.03.16</td><td><a href="https://arxiv.org/pdf/2411.16053">UnitedVLN: Generalizable Gaussian Splatting for Continuous Vision-Language Navigation</a><p>针对连续视觉语言导航中视觉遮挡与盲区导致导航困难、现有预测未来环境的方法缺乏外观级信息或高层语义的问题，本文提出基于3D高斯泼溅的可泛化预训练范式UnitedVLN，通过统一渲染高保真360度视觉图像与语义特征来帮助智能体探索未来环境。<br>
◆ 方法要点一：采用先搜索后查询的采样策略，提升神经基元的利用效率。<br>
◆ 方法要点二：提出分离后统一渲染方案，将外观信息与语义信息融合以增强导航鲁棒性。<br>
◆ 创新点：首次将3DGS预训练范式引入VLN-CE，实现外观与语义的统一渲染，弥补RGB方法与特征方法各自的不足。<br>
◆ 实验表明UnitedVLN在现有VLN-CE基准上优于当前最先进方法。</p></td></tr>
<tr><td>2025.03.14</td><td><a href="https://arxiv.org/pdf/2503.11091">Aerial Vision-and-Language Navigation with Grid-based View Selection and Map Construction</a><p>本文针对空中视觉语言导航中路径长、三维场景复杂且垂直与水平动作耦合被忽视的问题，提出基于网格的视角选择框架与地图构建方法。<br>
◆ 将空中VLN的动作预测形式化为网格视角选择任务，并在预测垂直动作时显式考虑其与水平动作的耦合，从而实现有效的高度调整。<br>
◆ 引入基于网格的鸟瞰图地图，用于融合导航历史中的视觉信息、提供场景上下文并减轻障碍物影响。<br>
◆ 采用跨模态Transformer显式对齐长导航历史与语言指令。<br>
◆ 大量实验验证了该方法在空中VLN任务上的优越性。</p></td></tr>
<tr><td>2025.03.13</td><td><a href="https://arxiv.org/pdf/2503.09938">PanoGen++: Domain-Adapted Text-Guided Panoramic Environment Generation for Vision-and-Language Navigation</a><p>本文针对视觉语言导航任务中训练数据稀缺的问题，提出PanoGen++框架，利用领域自适应文本引导的全景环境生成来扩充训练数据。<br>
◆ 方法上，PanoGen++将预训练扩散模型与领域特定微调相结合，并采用低秩适应等参数高效技术降低计算成本。<br>
◆ 框架设计了两种环境生成设置：掩码图像修复用于最大化新颖环境的创造，递归图像外扩用于帮助智能体学习全景图内的空间关系。<br>
◆ 在R2R、R4R和CVDN三个数据集上的实验表明，该方法显著提升了导航性能。<br>
◆ 具体结果包括：R2R测试排行榜成功率提升2.44%，R4R未见验证集提升0.63%，CVDN未见验证集目标进展提升0.75米。<br>
◆ 总体而言，PanoGen++增强了训练环境的多样性与相关性，从而改善了视觉语言导航任务的泛化能力和有效性。</p></td></tr>
<tr><td>2025.03.07</td><td><a href="https://arxiv.org/pdf/2502.11142">NavRAG: Generating User Demand Instructions for Embodied Navigation through Retrieval-Augmented LLM</a><p>本文针对视觉语言导航（VLN）训练数据人工标注成本高、现有轨迹转指令数据与用户简洁表达习惯不匹配且缺乏全局上下文的问题，提出检索增强生成框架NavRAG，用大语言模型生成符合用户需求的导航指令。<br>
◆ 方法上，NavRAG利用LLM构建分层场景描述树，从全局布局到局部细节实现3D场景理解。<br>
◆ 通过模拟具有不同需求的多种用户角色，从场景树中检索相关信息，再由LLM生成多样化指令。<br>
◆ 创新点在于以用户需求为导向生成指令，而非简单将轨迹视频翻译为逐步指令，更贴合真实交流风格并兼顾高层任务规划。<br>
◆ 实验上，在861个场景中标注了超过200万条导航指令，并评估了数据质量及所训练模型的导航性能。</p></td></tr>
<tr><td>2025.02.28</td><td><a href="https://arxiv.org/pdf/2412.08467">Bootstrapping Language-Guided Navigation Learning with Self-Refining Data Flywheel</a><p>本文针对具身智能中语言导航训练数据质量不足的问题，提出自精炼数据飞轮方法，通过指令生成器与导航器协作迭代优化数据池，无需人工标注。<br>
◆ 方法核心是让基座生成器先构建初始数据池训练基座导航器，再用导航器过滤数据池，得到高保真数据训练更好的生成器，生成器再产出更高质量数据供下一轮导航器训练，形成数据自精炼闭环。<br>
◆ 实验表明，经过数轮飞轮迭代，导航器在经典R2R测试集上将性能边界从70% SPL提升至78%，首次超越人类水平（76%）。<br>
◆ 指令生成器同步提升，SPICE指标从23.5升至26.2，优于此前所有视觉语言导航指令生成方法。<br>
◆ 方法通过增加环境与指令多样性验证了可扩展性，且预训练导航器在多种下游导航任务上泛化能力显著，均大幅超越现有最优方法。</p></td></tr>
<tr><td>2025.02.26</td><td><a href="https://arxiv.org/pdf/2502.19024">Ground-level Viewpoint Vision-and-Language Navigation in Continuous Environments</a><p>本文针对VLN中人类视角指令与四足机器人低高度视野之间的不匹配问题，提出地面视角导航（GVNav）方法以缓解真实机器人部署中的泛化差距。<br>
◆ 首次指出真实机器人部署中因视觉观测高度不同而导致的VLN泛化鸿沟，这是该工作的核心创新定位。<br>
◆ 采用加权历史观测构建丰富的时空上下文来跟随指令，通过对不同视角下相同特征分配适当权重，有效处理单元内特征冲突，帮助低高度机器人克服视觉遮挡和感知不匹配。<br>
◆ 从HM3D和Gibson数据集迁移连通图作为额外资源，增强空间先验并更全面地表征真实场景，从而提升路点预测器在真实环境中的性能与泛化能力。<br>
◆ 大量实验表明，GVNav在仿真环境和四足机器人真实部署中均显著提升了导航性能。</p></td></tr>
<tr><td>2025.02.17</td><td><a href="https://arxiv.org/pdf/2412.04453">NaVILA: Legged Robot Vision-Language-Action Model for Navigation</a> · <a href="https://navila-bot.github.io/">代码</a><p>本文针对足式机器人视觉语言导航中从人类语言指令到低层关节动作难以直接映射的问题，提出NaVILA两层框架，将视觉语言动作模型与运动技能统一起来。<br>
◆ 方法核心是分层设计：VLA不直接预测低层动作，而是先生成带空间信息的中层语言动作（如“向前移动75厘米”），再交由视觉运动强化学习策略执行。<br>
◆ 该中层语言动作表示充当VLA与运动控制之间的接口，使语言指令能逐级转化为可执行的腿部动作。<br>
◆ 在现有导航基准上，NaVILA显著优于先前方法，验证了分层框架的有效性。<br>
◆ 作者还用IsaacLab构建了新基准，涵盖更真实场景与低层控制，并开展了真实机器人实验，同样展现出上述优势。</p></td></tr>
<tr><td>2025.02.11</td><td><a href="https://arxiv.org/pdf/2409.18794">Open-Nav: Exploring Zero-Shot Vision-and-Language Navigation in Continuous Environment with Open-Source LLMs</a><p>本文针对传统视觉语言导航依赖领域数据集监督训练、闭源大模型零样本方案成本高且存在数据泄露风险的问题，提出Open-Nav，探索利用开源大语言模型在连续环境中实现零样本视觉语言导航。<br>
◆ 采用时空思维链推理方法，将导航任务分解为指令理解、进度估计和决策三个子步骤。<br>
◆ 通过引入细粒度物体与空间知识增强场景感知，提升大模型在导航中的推理能力。<br>
◆ 在仿真与真实环境中均开展实验，验证了方法有效性。<br>
◆ 实验表明Open-Nav性能与使用闭源大模型相当，具竞争力。</p></td></tr>
<tr><td>2025.01.29</td><td><a href="https://arxiv.org/pdf/2501.17403">General Scene Adaptation for Vision-and-Language Navigation</a><p>论文针对现有视觉语言导航任务仅评估一次性指令执行、缺乏对持续环境适应能力的不足，提出新任务GSA-VLN及配套数据集与适配方法。<br>
◆ 提出GSA-VLN任务，要求智能体在特定场景中执行导航指令的同时持续适应环境以提升长期性能。<br>
◆ 构建GSA-R2R数据集，大幅扩展R2R的环境数量与指令多样性，支持ID和OOD场景下的适应性评估。<br>
◆ 设计三阶段指令编排管线，利用LLM refined说话人生成指令，并通过角色扮演技术改写为多种说话风格。<br>
◆ 提出GR-DUET方法，结合基于记忆的导航图与环境特定训练策略。<br>
◆ 在GSA-R2R各划分上取得state-of-the-art结果，验证了数据集与方法有效性。</p></td></tr>
<tr><td>2025.01.21</td><td><a href="https://arxiv.org/pdf/2408.11051">FLAME: Learning to Navigate with Multimodal LLM in Urban Environments</a><p>本文针对多模态大模型在城市场景视觉语言导航任务中表现不足的问题，提出FLAME智能体架构与三阶段调优方法。<br>
◆ 设计面向城市VLN的多模态大模型智能体架构，可高效处理多视角观测信息。<br>
◆ 提出三阶段调优技术：街景描述的单感知调优、路线总结的多感知调优，以及VLN数据集上的端到端训练。<br>
◆ 自动合成增强数据集，降低对人工标注的依赖。<br>
◆ 在Touchdown数据集上任务完成率较现有最优方法提升7.3%，验证了方法有效性。<br>
◆ 展示了多模态大模型在复杂具身导航任务中的应用潜力，推动具身智能发展。</p></td></tr>
<tr><td>2025.01.15</td><td><a href="https://arxiv.org/pdf/2403.10700">Mind the Error! Detection and Localization of Instruction Errors in Vision-and-Language Navigation</a> · <a href="https://intelligolabs.github.io/R2RIE-CE">代码</a><p>本文针对连续环境视觉语言导航中人类指令可能含错但现有基准均假设指令精确的问题，首次构建含多种指令错误的基准数据集，并形式化定义指令错误检测与定位任务，提出基于跨模态Transformer的检测定位方法。<br>
◆ 构建了考虑人类潜在失误成因、涵盖多种指令错误类型的新基准数据集，弥补现有VLN-CE基准不涉及错误指令的空白。<br>
◆ 形式化定义了指令错误检测与定位任务，并在该基准上建立了评估协议。<br>
◆ 提出基于跨模态Transformer架构的有效方法，在错误检测与定位上优于基线。<br>
◆ 实验显示现有最先进VLN-CE方法在该基准上成功率最多下降25%，暴露其对错误指令的脆弱性。<br>
◆ 所提方法还在R2R-CE和RxR-CE验证集中发现错误，证明其可推广用于其他任务。</p></td></tr>
</tbody>
</table>

</details>

[2026-12](#m-2026-12) · [2026-11](#m-2026-11) · [2026-10](#m-2026-10) · [2026-09](#m-2026-09) · [2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06) · [2026-05](#m-2026-05) · [2026-04](#m-2026-04) · [2026-03](#m-2026-03) · [2026-02](#m-2026-02) · [2026-01](#m-2026-01) · [2025-12](#m-2025-12) · [2025-11](#m-2025-11) · [2025-10](#m-2025-10) · [2025-09](#m-2025-09) · [2025-08](#m-2025-08) · [2025-07](#m-2025-07) · [2025-06](#m-2025-06) · [2025-05](#m-2025-05) · [2025-04](#m-2025-04) · [2025-03](#m-2025-03) · [2025-02](#m-2025-02) · [2025-01](#m-2025-01)

<h2 id="m-2026-12">2026-12 · 73 篇</h2>

[展开本月摘要 · 73 篇](./vln/摘要.md#m-2026-12)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.49133">Do We Need Agents at Test Time? Rethinking Agentic Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.49133">摘要</a></td></tr>
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47997">RG-VLN: Benchmarking Underspecified Request Grounding in Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.47997">摘要</a></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.46016">Patch2Fly: Aligning Visual Tokens with Action Space for Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.46016">摘要</a></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2605.26503">Uncertainty-Aware Gaussian Map for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2605.26503">摘要</a></td></tr>
<tr><td>2026.12.28</td><td><a href="https://arxiv.org/pdf/2612.45603">GATOR: What Makes Conversations Successful in Collaborative Navigation?</a> · <a href="./vln/摘要.md#p-2612.45603">摘要</a></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2609.33097">Query, Align, and Distill: Navigation-Aware Cross-Modal Interaction for Efficient Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.33097">摘要</a></td></tr>
<tr><td>2026.12.27</td><td><a href="https://arxiv.org/pdf/2605.19600">FlyMirage: A Fully Automated Generation Pipeline for Diverse and Scalable UAV Flight Data via Generative World Model</a> · <a href="https://lij1500.github.io/flymirage_website/">代码</a> · <a href="./vln/摘要.md#p-2605.19600">摘要</a></td></tr>
<tr><td>2026.12.26</td><td><a href="https://arxiv.org/pdf/2609.32292">Affordance-Conditioned Decision Making: Bridging the Semantic-Spatial Gap in Zero-Shot Cross-Floor Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.32292">摘要</a></td></tr>
<tr><td>2026.12.25</td><td><a href="https://arxiv.org/pdf/2606.01788">PlatonicNav: Unveiling Semantic Correspondence in Navigation with Platonic Topological Maps</a> · <a href="https://github.com/AIGeeksGroup/PlatonicNav">代码</a> · <a href="./vln/摘要.md#p-2606.01788">摘要</a></td></tr>
<tr><td>2026.12.24</td><td><a href="https://arxiv.org/pdf/2608.12860">HumanoidVLN: A Physics-Grounded Simulator and Benchmark for Vision-Language Navigation Across Diverse Humanoid Embodiments</a> · <a href="https://humanoid-vln.github.io/">代码</a> · <a href="./vln/摘要.md#p-2608.12860">摘要</a></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38133">ResetGuard: Preparing Context Resets Ahead of Demand in On-Device Streaming Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.38133">摘要</a></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.38127">Propose, then Execute: A Fine-Tuned VLM Navigator with a Lattice Map Executor for Human-Aware VLN</a> · <a href="./vln/摘要.md#p-2612.38127">摘要</a></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2612.34840">OrbitVLN: Circular Spatial Reasoning for Panoramic Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.34840">摘要</a></td></tr>
<tr><td>2026.12.23</td><td><a href="https://arxiv.org/pdf/2606.28049">AirGroundBench: How Well Do Multimodal Large Language Models Perceive, Align, Reason, and Act in Air-Ground Embodied Environments?</a> · <a href="./vln/摘要.md#p-2606.28049">摘要</a></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.37792">NavInOne: Joint Capability Learning for Sequential Multi-Object Navigation</a> · <a href="./vln/摘要.md#p-2612.37792">摘要</a></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36646">Grounding Visual Evidence for Long-Range Language-Conditioned Navigation</a> · <a href="./vln/摘要.md#p-2612.36646">摘要</a></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.36200">SkyWard: Learning Visual Lookahead Risk When Local Geometry Fails in UAV-VLN</a> · <a href="./vln/摘要.md#p-2612.36200">摘要</a></td></tr>
<tr><td>2026.12.22</td><td><a href="https://arxiv.org/pdf/2612.30218">Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness</a> · <a href="https://github.com/I-ESC/Etak">代码</a> · <a href="./vln/摘要.md#p-2612.30218">摘要</a></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.35640">Reactive Control for Discrete Action Vision-Language Navigation: Bridging CoT-VLN Planners and Safe Execution</a> · <a href="./vln/摘要.md#p-2612.35640">摘要</a></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34907">ConfluxNav: Unifying RL Specialists via On-Policy Distillation for Generalist Embodied Navigation</a> · <a href="./vln/摘要.md#p-2612.34907">摘要</a></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34667">Angular Low-Frequency Modeling and Action Refinement for General Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.34667">摘要</a></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.33969">Let Tokens Compete Across Frames: Event-Structured Visual Memory Compression for VLN</a> · <a href="./vln/摘要.md#p-2612.33969">摘要</a></td></tr>
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2608.03143">From Routes to Steps: Separating Semantic Progress from Local Execution in Long-Horizon Vision-and-Language Navigation</a> · <a href="https://sisyphus-hxy.github.io/Route2Step/">代码</a> · <a href="./vln/摘要.md#p-2608.03143">摘要</a></td></tr>
<tr><td>2026.12.20</td><td><a href="https://arxiv.org/pdf/2612.28974">FedHVLN: Bridging Heterogeneous Models for Federated Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.28974">摘要</a></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.32189">TriNav-UAV: Benchmarking Task-Dependent Behavior in Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.32189">摘要</a></td></tr>
<tr><td>2026.12.19</td><td><a href="https://arxiv.org/pdf/2612.11564">GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.11564">摘要</a></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30655">AeroDive: Skydive as a Zero-Shot Pilot for Aerial Vision-Language Navigation</a> · <a href="https://github.com/Admire-ljb/AeroDive">代码</a> · <a href="./vln/摘要.md#p-2612.30655">摘要</a></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.30215">WorldWalker: Embodied Navigation as a Subtask for General-Purpose Agents</a> · <a href="./vln/摘要.md#p-2612.30215">摘要</a></td></tr>
<tr><td>2026.12.18</td><td><a href="https://arxiv.org/pdf/2612.29957">Canvas-VLN: From Future Plans to Execution-Grounded Memories for Vision-Language Navigation</a> · <a href="https://github.com/Haidarshow/Canvas-VLN">代码</a> · <a href="./vln/摘要.md#p-2612.29957">摘要</a></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.28726">RAC-Nav: Benchmarking and Improving Social Robot Navigation in Dynamic Human Environments</a> · <a href="./vln/摘要.md#p-2612.28726">摘要</a></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2612.13021">Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.13021">摘要</a></td></tr>
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2607.08359">FSD-VLN: Fast-Slow Dual-System Modeling for Aerial Long-Horizon Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.08359">摘要</a></td></tr>
<tr><td>2026.12.16</td><td><a href="https://arxiv.org/pdf/2612.18284">TERN: Training-Free, Interaction-Efficient Reasoning and Execution for Agentic Navigation</a> · <a href="./vln/摘要.md#p-2612.18284">摘要</a></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22486">PIVOT: Local Adaptation with Global Intent for Human-Aware Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.22486">摘要</a></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22428">DiscVLN: Discriminative Multi-Trajectory Joint Decision-Making for Continuous Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.22428">摘要</a></td></tr>
<tr><td>2026.12.14</td><td><a href="https://arxiv.org/pdf/2612.22279">Bridging the Reachability-Completion Gap in Active UAV Vision-Language Navigation: A Benchmark and Framework</a> · <a href="./vln/摘要.md#p-2612.22279">摘要</a></td></tr>
<tr><td>2026.12.13</td><td><a href="https://arxiv.org/pdf/2612.20732">Nav2Manip: Bridging Long-Horizon Navigation and Physical Manipulation with a Unified Model</a> · <a href="./vln/摘要.md#p-2612.20732">摘要</a></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2612.20084">IndoorUAV-v2: Benchmarking Indoor Vision-Language UAV Navigation at Larger Scale and Higher Fidelity</a> · <a href="./vln/摘要.md#p-2612.20084">摘要</a></td></tr>
<tr><td>2026.12.12</td><td><a href="https://arxiv.org/pdf/2609.06251">MobileVLA-R1 2.0: RL-Enhanced Reasoning for Mobile Robot Control</a> · <a href="./vln/摘要.md#p-2609.06251">摘要</a></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18229">RPGNav: Reference-Route Progress Guidance for Online Topological Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.18229">摘要</a></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18219">ST2Nav: Learning Spatio-Temporal Relations for Topological Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.18219">摘要</a></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.18017">HeadFreeVLN: Bridging Actuation and Collision Gaps in Panoramic Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.18017">摘要</a></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.17877">ViewFly: Semantic Viewpoint Goal Planning for Zero-Shot Aerial Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.17877">摘要</a></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17522">What Does GPT-6-Astra Score When Nothing Is Tailored to a Benchmark?</a> · <a href="./vln/摘要.md#p-2612.17522">摘要</a></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.16456">Adaptive Fast-Slow UAV Navigation with Scene Complexity Awareness</a> · <a href="./vln/摘要.md#p-2612.16456">摘要</a></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.13264">Height-Aware World Modeling for Continuous Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.13264">摘要</a></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12981">AeroWAM: Progress-Aware World Action Model for Long-Horizon Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.12981">摘要</a></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.11683">STEMFly: Enhancing UAV Vision-Language Navigation via Sensor Grounding, Temporal Diversity and Episodic Memory</a> · <a href="./vln/摘要.md#p-2612.11683">摘要</a></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2611.32400">Verify then Steer: Progress Hallucination-Aware Recovery for Continuous Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.32400">摘要</a></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2611.30900">GlanceNav: Efficient Vision-and-Language Navigation with Streaming Memory and Counterfactual Rewind</a> · <a href="./vln/摘要.md#p-2611.30900">摘要</a></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.10030">NeuroSafeNav: Scene-Adaptive Neuro-Symbolic Navigation with Cascade Caching and Spatial Memory</a> · <a href="./vln/摘要.md#p-2612.10030">摘要</a></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09913">HumanWay: Human-Centric Social Reasoning and Trajectory-Guided Planning for Zero-Shot Vision-and-Language Navigation in Dynamic Multi-Human Environments</a> · <a href="./vln/摘要.md#p-2612.09913">摘要</a></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09613">AeroPilot: Unifying Aerial Vision-Language Navigation through Skill Composition</a> · <a href="https://lz6years.github.io/AeroPilot-Docs/">代码</a> · <a href="./vln/摘要.md#p-2612.09613">摘要</a></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2610.38318">What Should a Navigator Remember? Spatiotemporal Memory for Zero-Shot Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.38318">摘要</a></td></tr>
<tr><td>2026.12.05</td><td><a href="https://arxiv.org/pdf/2612.08977">TRACE-J: Task-State Revision with Action-Conditioned Experience for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.08977">摘要</a></td></tr>
<tr><td>2026.12.05</td><td><a href="https://arxiv.org/pdf/2612.08956">LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation</a> · <a href="https://yangning-k.github.io/LoopVLN/">代码</a> · <a href="./vln/摘要.md#p-2612.08956">摘要</a></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.07064">Which Errors Change the Stop? Exact Stopping Diagnostics for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.07064">摘要</a></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2612.06975">How Far Can We Compress? On the Limits of KV Caching for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.06975">摘要</a></td></tr>
<tr><td>2026.12.04</td><td><a href="https://arxiv.org/pdf/2605.15964">WorldVLN: Autoregressive World Action Model for Aerial Vision-Language Navigation</a> · <a href="https://embodiedcity.github.io/WorldVLN/">代码</a> · <a href="./vln/摘要.md#p-2605.15964">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05553">World as Interface: Unlocking Frontier Agents for Embodied Navigation through Interactive 3D Worlds</a> · <a href="./vln/摘要.md#p-2612.05553">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05398">NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.05398">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04110">SpatioSight: From Motion Intent to Spatially Informed Flight Actions for Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.04110">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03878">SURE: Dual-Source Uncertainty-Aware Historical Memory for Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.03878">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03001">AeroVLA+: A Minimalist End-to-End Vision-Language-Action Framework for UAV Navigation with Onboard Deployment</a> · <a href="./vln/摘要.md#p-2612.03001">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.02981">ANCHOR: An Executive Runtime Harness for Zero-Shot Vision-Language Navigation and Mobile Manipulation</a> · <a href="./vln/摘要.md#p-2612.02981">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2607.29600">HAM-VLN: Harnessing Hierarchical Agentic Memory for Zero-Shot Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.29600">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01567">ArbiterVLN: Bounded Test-Time Arbitration for Vision-and-Language Navigation</a> · <a href="https://github.com/HYW1083/ArbiterVLN">代码</a> · <a href="./vln/摘要.md#p-2612.01567">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01281">HarnessNav-0: A Generalizable Agentic Framework for Interactive Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.01281">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01211">FaB-Fly: Foresight and Backtracking for Aerial Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.01211">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01187">CoReMem: Coverage-Aware Multi-Resolution Spatial Memory for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.01187">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01147">ReGeoVLN: Reliability-Guided Geometric State Learning for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2612.01147">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2610.02697">ScaffoldNav: Geometric Scaffolding for Efficient Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.02697">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2607.11638">DA-Nav: Direction-Aware City-Scale Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.11638">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-11">2026-11 · 56 篇</h2>

[展开本月摘要 · 56 篇](./vln/摘要.md#m-2026-11)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.41535">ScoutNav: Look-Act Decoupling for Cost-Efficient Agentic Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.41535">摘要</a></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.39655">EmbodiedBrain: 3D Visual Harness for Embodied Agents</a> · <a href="./vln/摘要.md#p-2611.39655">摘要</a></td></tr>
<tr><td>2026.11.29</td><td><a href="https://arxiv.org/pdf/2611.39306">RecurNav: A Vision-Language Navigation Harness with Recursively Evolving Spatio-temporal Memory</a> · <a href="./vln/摘要.md#p-2611.39306">摘要</a></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.39103">ReCoNav: On-Demand Compensation for Quantized Vision-and-Language Navigation</a> · <a href="https://eatsolx.github.io/ReCoNav/">代码</a> · <a href="./vln/摘要.md#p-2611.39103">摘要</a></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38940">MaRSNav: Context-Aware Spatial Memory Retrieval and Revisable Task State for Continuous Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.38940">摘要</a></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38857">BeliefNav: Deferred-Commitment Beliefs with a Structured Decision Model for Recoverable Vision-and-Language Navigation</a> · <a href="https://github.com/yuminhhuang/BeliefNav">代码</a> · <a href="./vln/摘要.md#p-2611.38857">摘要</a></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38696">PAWN: Progress-Aware World Action Models for UAV Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.38696">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37434">What to Reinforce: Long-Horizon Value-Guided Preference Optimization for Test-Time Adaptation in Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.37434">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.36834">HoloNav-0: Specialist Foundation Models as Tools for Generalist Navigation</a> · <a href="./vln/摘要.md#p-2611.36834">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.34655">Nav4Manip: From Navigation to Dexterous Mobile Manipulation through Co-Evolution</a> · <a href="https://nav4manip-web.github.io/">代码</a> · <a href="./vln/摘要.md#p-2611.34655">摘要</a></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36423">Do Navigation VLA Models Ground What They Are Told? An Empirical Audit of Landmark-Vision Alignment in VLN</a> · <a href="./vln/摘要.md#p-2611.36423">摘要</a></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.35950">RevolveVLN: Evolving Egocentric Memory towards Spatial Intelligence in Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.35950">摘要</a></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.34249">Navigent: A Geometry-Grounded Agentic Framework for Vision Language Navigation</a> · <a href="https://marslab-navigent.github.io/navigent.github.io/">代码</a> · <a href="./vln/摘要.md#p-2611.34249">摘要</a></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2601.18188">NaVIDA: Vision-Language Navigation with Inverse Dynamics Augmentation</a> · <a href="https://github.com/waynechu1021/NAVIDA">代码</a> · <a href="./vln/摘要.md#p-2601.18188">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34877">Towards Closing the Performance Gap in Cross-Modal Place Recognition</a> · <a href="https://github.com/oferidan1/CrossPlace">代码</a> · <a href="./vln/摘要.md#p-2611.34877">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34561">Compact Vision-Language Navigation in Continuous Environmentsvia On-Policy Training and Route-Bearing Output</a> · <a href="./vln/摘要.md#p-2611.34561">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34115">A Simple Yet Effective Agent for Open-World Aerial Object Search</a> · <a href="./vln/摘要.md#p-2611.34115">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33865">Measuring the Value of One Shared Image at Robot Handoffs in Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.33865">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2610.05664">StageVLN: Spatial and Trajectory Auxiliary Guidance for Efficient Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.05664">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2503.11006">Fine-Grained Instruction-Guided Graph Reasoning for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2503.11006">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32218">PoseVLN: Learning Geometric State Evolution for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.32218">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.27255">AceVLN: Asynchronous Cloud Edge Deployment of VLNs via Latent Scheduling and Compensation</a> · <a href="./vln/摘要.md#p-2611.27255">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30310">Seeing Together, Acting Apart: Shared Environmental Understanding for Multi-Robot Navigation</a> · <a href="./vln/摘要.md#p-2611.30310">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.27166">Mem-X: A Memory-Dependent Cross-Episode Benchmark for Vision-and-Language Navigation</a> · <a href="https://github.com/NJU-R-L-Group-Embodied-Lab/Mem-X">代码</a> · <a href="./vln/摘要.md#p-2611.27166">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2604.24391">FreqCache: Frequency-Enhanced Token Caching for Efficient Streaming VLN Models</a> · <a href="./vln/摘要.md#p-2604.24391">摘要</a></td></tr>
<tr><td>2026.11.21</td><td><a href="https://arxiv.org/pdf/2611.28796">NavDecision: Parallel Multi-Step Action Prediction with Persistent Self-Referential Learning for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.28796">摘要</a></td></tr>
<tr><td>2026.11.21</td><td><a href="https://arxiv.org/pdf/2611.28553">WorldWeave: Rethinking Embodied Navigation through Cross-Task World Modeling</a> · <a href="./vln/摘要.md#p-2611.28553">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27499">NavRSI: Recursive Harness Self-Improvement for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.27499">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27418">Beyond Future Views: Exploring Future-State World Models for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.27418">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27219">NavTTT: Adaptive Parametric Memory via Hierarchical Test-Time Training for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.27219">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2609.08402">Towards Embodied Air-Ground Cooperative Object Search: Benchmark, Dataset and Agentic Method</a> · <a href="https://github.com/Yomier/AGOS-Bench">代码</a> · <a href="./vln/摘要.md#p-2609.08402">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26414">ZeroVLN: Learning to Navigate without Supervised Fine-Tuning of the VLM Brain</a> · <a href="./vln/摘要.md#p-2611.26414">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2602.07629">LCLA: Language-Conditioned Latent Alignment for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2602.07629">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24077">AeroRSI: Recursive Self-Improvement for Aerial Vision-Language Navigation</a> · <a href="https://github.com/starsholic/AeroRSI">代码</a> · <a href="./vln/摘要.md#p-2611.24077">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23930">A Hierarchical Onboard Vision-Language-Navigation Framework for Aerial Robots in Complex Environments</a> · <a href="https://wyz000.github.io/VLN-AR/">代码</a> · <a href="./vln/摘要.md#p-2611.23930">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2608.01802">CoNav-UAV: Cooperative Dual-Altitude Aerial Navigation via Stackelberg Learning</a> · <a href="./vln/摘要.md#p-2608.01802">摘要</a></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22883">Fly as Instructed: Refining World-Action Policies for UAV Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.22883">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20676">Learning and Verifying Progress: Closed-Loop Agentic Planning with Progress-Enhanced Execution for Long-Horizon Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.20676">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20558">Vision-Language Grounded Semantic Navigation for Autonomous Mobile Robots</a> · <a href="./vln/摘要.md#p-2611.20558">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.17442">Racing the Clock: Teaching VLNs Budget-Conditioned Object Search</a> · <a href="./vln/摘要.md#p-2611.17442">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2610.24122">HAVANA: A Hierarchical Video-Action Model for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.24122">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2602.05827">Sparse Video Generation Propels Real-World Beyond-the-View Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2602.05827">摘要</a></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2611.19901">Remember, Replay, Adapt: Learning from Past Experience in Online Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.19901">摘要</a></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2609.20388">Navi-Agent: Unlocalized Monocular Navigation Agent</a> · <a href="./vln/摘要.md#p-2609.20388">摘要</a></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2611.19287">VLN-Flash: Parallel Action Decoding with Adaptive Execution for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.19287">摘要</a></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2610.23203">SimpleVLN: Towards Simple and Frontier Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.23203">摘要</a></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.17330">ProtoVis-Nav: Prototypical Visual Imagination for Visual-Spatial Aligned UAV Navigation</a> · <a href="./vln/摘要.md#p-2611.17330">摘要</a></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11510">Reaching Is Not Finding: Map-Anchored Visual Prompting for the Last Mile of Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.11510">摘要</a></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2611.10366">CPNav: Calibrated Vision-Language Navigation for Object-Goal Search in Unseen Environments</a> · <a href="https://github.com/practice-lab-ucla/CPnav">代码</a> · <a href="./vln/摘要.md#p-2611.10366">摘要</a></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2602.15400">One Agent to Guide Them All: Empowering MLLMs for Vision-and-Language Navigation via Explicit World Representation</a> · <a href="https://zeruili22.github.io/GTA/">代码</a> · <a href="./vln/摘要.md#p-2602.15400">摘要</a></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.18696">ARC-VLN: Adaptive Recursive Computing-based Visual-Language Navigation</a> · <a href="./vln/摘要.md#p-2611.18696">摘要</a></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2607.06724">EvoPlan: Evolutionary Neuro-Symbolic Robot Planning with Spatio-Temporal Guarantees</a> · <a href="https://nbhavyasai.github.io/evoplan/">代码</a> · <a href="./vln/摘要.md#p-2607.06724">摘要</a></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2610.21450">X-Fly: Learning to Reach and Stop in Full-Chunk Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.21450">摘要</a></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05129">WayTrace: A Map-to-Language-to-Trace Hierarchy for Embodied Urban Navigation</a> · <a href="./vln/摘要.md#p-2611.05129">摘要</a></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04972">Caging Vision-Language Navigation for Legged Robots via Barrier-Certified Safety Architecture</a> · <a href="./vln/摘要.md#p-2611.04972">摘要</a></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2603.12696">HaltNav: Reactive Visual Halting over Lightweight Topological Priors for Robust Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.12696">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-10">2026-10 · 50 篇</h2>

[展开本月摘要 · 50 篇](./vln/摘要.md#m-2026-10)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41446">Beyond Trial-and-Error: A Geospatial-Guided Active Reasoning Framework for Robust Aerial Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.41446">摘要</a></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.33546">MOON: Learning When to Forget and How to Move On in Vision-and-Language Navigation</a> · <a href="https://github.com/AutoLab-SAI-SJTU/MOON">代码</a> · <a href="./vln/摘要.md#p-2610.33546">摘要</a></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39446">Ask to Evolve: A Unified Harness for Lifelong Embodied Navigation with Hybrid Action Space and Persistent Memory</a> · <a href="./vln/摘要.md#p-2610.39446">摘要</a></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2608.07267">WNM-3D: A World Navigation Model with 3D Scene Conditioning for Closed-Loop VLN</a> · <a href="./vln/摘要.md#p-2608.07267">摘要</a></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38248">MATCH: Execution-Aware Hierarchical Reinforcement Learning for Vision-and-Language Navigation in Continuous Environment</a> · <a href="./vln/摘要.md#p-2610.38248">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.35066">MemVLN: Streaming Episodic Memory for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.35066">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2606.01621">Goal2Pixel: Grounding Goals to Pixels for Vision-Language Navigation</a> · <a href="https://baobao0926.github.io/Goal2Pixel/">代码</a> · <a href="./vln/摘要.md#p-2606.01621">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2512.02631">SeeNav-Agent: Enhancing Vision-Language Navigation with Visual Prompt and Step-Level Policy Optimization</a> · <a href="./vln/摘要.md#p-2512.02631">摘要</a></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34028">Explaining Navigation Decisions: Stage-Aware Visual Attribution for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.34028">摘要</a></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2609.20191">VLN on the Fly: An Onboard Vision-Language Navigation Stack for Aerial Robots</a> · <a href="./vln/摘要.md#p-2609.20191">摘要</a></td></tr>
<tr><td>2026.10.24</td><td><a href="https://arxiv.org/pdf/2610.33794">One Scan is Enough: Demonstration-Free Adaptation for Language-Guided Navigation</a> · <a href="./vln/摘要.md#p-2610.33794">摘要</a></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32697">SP-Guide: Enhancing Aerial Vision-Language Navigation with Spatial Priors</a> · <a href="./vln/摘要.md#p-2610.32697">摘要</a></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31762">See What I Need, Dream What I Want: A Navigation Foundation Model on a Self-Constructed Representation Space</a> · <a href="./vln/摘要.md#p-2610.31762">摘要</a></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30643">Asking Less, Adapting Better: Feedback-Efficient Test-Time Adaptation for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.30643">摘要</a></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30609">KinoUAV: A Benchmark for Safe and Stable UAV Vision-Language Navigation with Kinodynamic Modeling</a> · <a href="./vln/摘要.md#p-2610.30609">摘要</a></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2508.07406">AgriVLN: Vision-and-Language Navigation for Agricultural Robots</a> · <a href="https://github.com/AlexTraveling/AgriVLN">代码</a> · <a href="./vln/摘要.md#p-2508.07406">摘要</a></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27696">PanoGraphGS: Unifying Panoptic Segmentation and Hierarchical 3D Scene Graphs with Gaussian Splatting</a> · <a href="https://github.com/gaojh0333/PanoGraphGS">代码</a> · <a href="./vln/摘要.md#p-2610.27696">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26545">ReInsVLN: Revisiting Historical Evidence for Training-Free Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.26545">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.25687">Revealing and Bridging the Physical Executability Gap in Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.25687">摘要</a></td></tr>
<tr><td>2026.10.18</td><td><a href="https://arxiv.org/pdf/2610.25130">Structure over Reasoning: Unified Zero-Shot Navigation with a Small Vision-Language Model</a> · <a href="./vln/摘要.md#p-2610.25130">摘要</a></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2607.26148">Embodied Agents Take Control: Minimal-Interface Zero-Shot Agents Rival Industrial-Scale Policies in Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.26148">摘要</a></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2604.27620">SpaAct: Spatially-Activated Transition Learning with Curriculum Adaptation for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2604.27620">摘要</a></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.22812">PASS-VLN: Passability-Aware Local-Command Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.22812">摘要</a></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2603.20804">Does Peer Observation Help? Vision-Sharing Collaboration for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.20804">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.07396">What the Elevation Map Cannot See: Semantic-Aware Locomotion and Execution-Aware Navigation for Humanoid Robot</a> · <a href="./vln/摘要.md#p-2610.07396">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18478">MemoryVLN: From Ego-Aware Memory Representation to Cross-Context Memory Reuse in Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.18478">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2607.02417">LIME: Learning Intent-aware Camera Motion from Egocentric Video</a> · <a href="./vln/摘要.md#p-2607.02417">摘要</a></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2609.39207">ASENA: Self-evolving Agents for Embodied Navigation</a> · <a href="./vln/摘要.md#p-2609.39207">摘要</a></td></tr>
<tr><td>2026.10.11</td><td><a href="https://arxiv.org/pdf/2610.15782">Data-Centric Recursive Self-Improvement for Navigation via Policy-Synchronized Language-Action Dual Bootstrapping</a> · <a href="./vln/摘要.md#p-2610.15782">摘要</a></td></tr>
<tr><td>2026.10.11</td><td><a href="https://arxiv.org/pdf/2610.15595">FireNav: Decision-Oriented Reconstruction Evidence Routing for Vision-Language Navigation in Indoor Fire Environments</a> · <a href="./vln/摘要.md#p-2610.15595">摘要</a></td></tr>
<tr><td>2026.10.11</td><td><a href="https://arxiv.org/pdf/2605.17249">SEDualVLN: A Spatially-Enhanced Dual-System Framework for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2605.17249">摘要</a></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.15038">Training-Free Multi-Agent Cooperative Embodied Search from Uncertain Vision-Language Priors</a> · <a href="./vln/摘要.md#p-2610.15038">摘要</a></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.14702">BGC-Nav: Cross-Altitude Multi-UAV Collaborative Navigation via Belief-Guided Coupling</a> · <a href="https://github.com/uestchjw/BGC-Nav">代码</a> · <a href="./vln/摘要.md#p-2610.14702">摘要</a></td></tr>
<tr><td>2026.10.10</td><td><a href="https://arxiv.org/pdf/2610.14682">Successful but Unsafe: An Analytical Benchmark for Revealing Collisions in Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.14682">摘要</a></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13122">GuidedNav: Shaping Vision-Language Navigation Representations through Pre-action Attention and Spatial Guidance</a> · <a href="./vln/摘要.md#p-2610.13122">摘要</a></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13104">Robust Vision-Language Navigation with Awareness of Instruction-Execution Progress</a> · <a href="./vln/摘要.md#p-2610.13104">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2603.13833">ImagiNav: Scalable Embodied Navigation via Generative Visual Prediction and Inverse Dynamics</a> · <a href="https://j1dan.github.io/ImagiNav">代码</a> · <a href="./vln/摘要.md#p-2603.13833">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2603.09163">SPAN-Nav: Generalized Spatial Awareness for Versatile Embodied Navigation</a> · <a href="./vln/摘要.md#p-2603.09163">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10635">Speaking the Navigator&#x27;s Language: Trajectory-Grounded Instruction Translation for Frozen Aerial VLN Agents</a> · <a href="./vln/摘要.md#p-2610.10635">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10421">AirGroundVLN: A Large-Scale Benchmark for Goal-Oriented Air-Ground Collaborative Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2610.10421">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2609.35965">Systematic Multi-Agent Vision-and-Language Navigation: Formulation, Benchmark, and Method</a> · <a href="https://xyz9911.github.io/mavln">代码</a> · <a href="./vln/摘要.md#p-2609.35965">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2608.09196">SAIN: Structure-Aware Interactive Navigation with Active Dialogue Grounding for Mobile Robot</a> · <a href="https://zorattc.github.io/SAIN/">代码</a> · <a href="./vln/摘要.md#p-2608.09196">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08941">SPW-Nav: A Streaming Panoramic World Model for Language-Guided Navigation</a> · <a href="./vln/摘要.md#p-2610.08941">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07558">Seeing the Invisible: Physics-Guided Visual Prompting for Temperature- and Radiation-Aware VLA Navigation</a> · <a href="./vln/摘要.md#p-2610.07558">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07192">Sim-to-Real Transfer of Vision-Language Navigation in Continuous Environments Using an Ackermann-Steered Mobile Robot</a> · <a href="./vln/摘要.md#p-2610.07192">摘要</a></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05024">LightVLN: Efficient Aerial Vision-and-Language Navigation with Compact Memory and History-Guided Local Aggregation</a> · <a href="./vln/摘要.md#p-2610.05024">摘要</a></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2609.18581">GroundingVLN: Reasoning and Acting with Grounding for Vision-Language Navigation</a> · <a href="https://github.com/Teacher-Tom/GroundingVLN">代码</a> · <a href="./vln/摘要.md#p-2609.18581">摘要</a></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2606.10577">AgenticNav: Zero-Shot Vision-and-Language Navigation as a Tool-Calling Harness</a> · <a href="./vln/摘要.md#p-2606.10577">摘要</a></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.00878">UniTrackPLA: Unified Panorama-Language-Action Model for Instruction-Guided Navigation and Dynamic Person Tracking</a> · <a href="https://tw5775.github.io/UniTrackPLA">代码</a> · <a href="./vln/摘要.md#p-2610.00878">摘要</a></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2609.09158">TANGO: Humanoid Navigation in Cluttered Environments with a Whole-Body Vision-Language-Action Model</a> · <a href="./vln/摘要.md#p-2609.09158">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-09">2026-09 · 41 篇</h2>

[展开本月摘要 · 41 篇](./vln/摘要.md#m-2026-09)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39915">NavHarness: Adaptive Goals for Agentic Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.39915">摘要</a></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39579">AVERT-VLN: Abstention-aware Visual Error Recovery and Training for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.39579">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37591">Credit-Guided Policy Improvement for Test-time Adaptive Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.37591">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37353">Seek Before You Move: Evidence Seeking for Progress Grounding in Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.37353">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37187">InsightMap: Structured Spatial Modeling for Embodied Multimodal Reasoning</a> · <a href="./vln/摘要.md#p-2609.37187">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35570">EdgeVLN: Runtime-Aware Deployment Ready Quantized Vision Language Navigation Model</a> · <a href="./vln/摘要.md#p-2609.35570">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34969">NavJev: Efficient Vision-Language Navigation via Action-Centric Visual Compression and Discriminative Action-Semantic Memory</a> · <a href="https://kai-sheng-caesar.github.io/NavJev/">代码</a> · <a href="./vln/摘要.md#p-2609.34969">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34759">PanoVLN: Towards Effective Panoramic Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.34759">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34163">Reliability-Aware Sparse Route Memory for Round-Trip Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.34163">摘要</a></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33581">ForeFly: A Dual-Horizon World Action Model for Aerial Vision-Language Navigation</a> · <a href="https://github.com/kunhuiW/ForeFly">代码</a> · <a href="./vln/摘要.md#p-2609.33581">摘要</a></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2609.32855">FINE: Future-Informed Navigation Encoding for Data-Efficient Vision-Language Navigation</a> · <a href="https://finevln.github.io/">代码</a> · <a href="./vln/摘要.md#p-2609.32855">摘要</a></td></tr>
<tr><td>2026.09.26</td><td><a href="https://arxiv.org/pdf/2608.09467">RefineFly: Failure-Aware Post-Training for Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2608.09467">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31507">SatNav: A Scalable Benchmark for Long-Horizon UAV Vision-Language Navigation from Satellite Imagery</a> · <a href="https://eku127.github.io/SatNav/">代码</a> · <a href="./vln/摘要.md#p-2609.31507">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30770">NavGen: Visual Generative Models as a Scalable Data Engine for Embodied 3D Navigation</a> · <a href="./vln/摘要.md#p-2609.30770">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30735">Praxis: Distilling Physical Interaction Priors from Egocentric Videos for Generalizable Whole-Body Manipulation</a> · <a href="./vln/摘要.md#p-2609.30735">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.29861">GPT-6-Astra Lights Up Embodied Navigation: Evaluation in Zero-Shot Vision-and-Language Navigation in Continuous Environments</a> · <a href="./vln/摘要.md#p-2609.29861">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2607.02222">CoFL-S: Spatially Queryable Sector Flow Fields for Local Language-Conditioned Navigation</a> · <a href="https://github.com/ut-dragon-lab/CoFL">代码</a> · <a href="./vln/摘要.md#p-2607.02222">摘要</a></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2603.06480">History-Conditioned Spatio-Temporal Visual Token Pruning for Efficient Vision-Language Navigation</a> · <a href="https://wqtwjt1996.github.io/publications/2026-vln.html">代码</a> · <a href="./vln/摘要.md#p-2603.06480">摘要</a></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28296">Talk2Escape: Conversational Grounding for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.28296">摘要</a></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.23407">OmniEcho: Audio-Visual Spatial Understanding for Omni-Modal Embodied Agents</a> · <a href="https://github.com/PKU-VaLuE-Lab/OmniEcho/tree/main">代码</a> · <a href="./vln/摘要.md#p-2609.23407">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26408">SparseNav: Instruction-conditioned Sparse Semantic Perception for Training-Free Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.26408">摘要</a></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24576">What do VLM-Based Vision-Language Navigation Models Rely on: Interpreting and Steering Policy Behavior</a> · <a href="./vln/摘要.md#p-2609.24576">摘要</a></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24189">A Topological Representation with Object-Path Graphs for Open-Vocabulary Instance Navigation</a> · <a href="./vln/摘要.md#p-2609.24189">摘要</a></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23423">RiverVLN: Phase-Grounded Temporal Vision--Language Navigation for Unmanned Surface Vehicles</a> · <a href="./vln/摘要.md#p-2609.23423">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21504">DPed-VLN: A Benchmark for Socially Compliant Vision-and-Language Navigation in Dynamic Pedestrian Environments</a> · <a href="./vln/摘要.md#p-2609.21504">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21316">NaViRrator: Robot Navigation from Human-Readable Maps through a Learned Visual Route</a> · <a href="./vln/摘要.md#p-2609.21316">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.20116">How Far Can GPT-6-Astra Go? Evaluating Capabilities in Zero-Shot Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.20116">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19824">TADreamer: Zero-Shot Language-Guided 3D Navigation for Terrestrial-Aerial Bimodal Robots via Video Imagination</a> · <a href="./vln/摘要.md#p-2609.19824">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18789">AdaGeoVLN: Selective Geometry Across Representation Depth and Navigation Time for Vision-Language Navigation</a> · <a href="https://humanoid-research.github.io/adageovln/">代码</a> · <a href="./vln/摘要.md#p-2609.18789">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18326">UAVs Meet Embodied Intelligence: Bridging Human Intents and Flying Dynamics Via Harnessing Physical-Digital AI Agents</a> · <a href="./vln/摘要.md#p-2609.18326">摘要</a></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17499">ENCP: Episode-Normalized Conformal Prediction for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.17499">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15142">C$^2$Nav: Compare Before You Commit for Zero-Shot Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.15142">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15098">LG-VLN: A Zero-Shot Vision-and-Language Navigation Framework with LangGraph State Orchestration</a> · <a href="./vln/摘要.md#p-2609.15098">摘要</a></td></tr>
<tr><td>2026.09.13</td><td><a href="https://arxiv.org/pdf/2607.01043">DART-VLN: Test-Time Memory Decay and Anti-Loop Regularization for Discrete Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.01043">摘要</a></td></tr>
<tr><td>2026.09.10</td><td><a href="https://arxiv.org/pdf/2609.12285">AnchorVLN: Geometry-Anchored Vision-Language Grounding Reasoning for Open-Vocabulary Navigation</a> · <a href="./vln/摘要.md#p-2609.12285">摘要</a></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08442">AirAnchor: Bridging Local and Global Spatial Information for Zero-Shot Aerial Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.08442">摘要</a></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.03483">Air-Ground Collaborative Vision-and-Language Navigation via Shared Bird&#x27;s-Eye Maps</a> · <a href="https://github.com/ZSN2024/AGC-VLN">代码</a> · <a href="./vln/摘要.md#p-2609.03483">摘要</a></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06476">One MLLM, One Call: Efficient Zero-Shot Vision-and-Language Navigation via Spatial-Aware Waypoints</a> · <a href="https://github.com/kkpsq/O2C-Nav-Code">代码</a> · <a href="./vln/摘要.md#p-2609.06476">摘要</a></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.02350">LookStep: Efficient Vision-Language Navigation with Linguistic Foresight and Event Driven Memory</a> · <a href="https://github.com/kunyang-YU/LookStep">代码</a> · <a href="./vln/摘要.md#p-2609.02350">摘要</a></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03906">Revisiting Topological Graphs for Macro Action based Closed-loop Reinforcement Learning of Vision Language Navigation in Continuous Environment</a> · <a href="./vln/摘要.md#p-2609.03906">摘要</a></td></tr>
<tr><td>2026.09.01</td><td><a href="https://arxiv.org/pdf/2609.00920">VerNav: Verifier-First Low-Latency Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2609.00920">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-08">2026-08 · 23 篇</h2>

[展开本月摘要 · 23 篇](./vln/摘要.md#m-2026-08)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29114">CGFM-Nav: Cognitive Graph-Field Memory for Semantic-Guided Lifelong Multimodal Embodied Navigation</a> · <a href="./vln/摘要.md#p-2608.29114">摘要</a></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.07557">AeroDPO: Unleashing Lightweight UAV Navigation with High-Fidelity Perception and Automated Preference Optimization</a> · <a href="./vln/摘要.md#p-2608.07557">摘要</a></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2606.02519">IMAC-AgriVLN: Can Agricultural Vision-and-Language Navigation Agents be Aware of Instruction Mistakes?</a> · <a href="https://github.com/AlexTraveling/IMAC-AgriVLN">代码</a> · <a href="./vln/摘要.md#p-2606.02519">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22896">SuperMap: A Spatio-Temporal SLAM System for Visual-Language Navigation</a> · <a href="./vln/摘要.md#p-2608.22896">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22678">RACO: Reliability-Aware Coarse-Goal Optimization for Inspection-Oriented UAV Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2608.22678">摘要</a></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2607.10744">Traj-VLN: Learning Pixel-Space Interaction via Autoregressive Trajectory Generation</a> · <a href="./vln/摘要.md#p-2607.10744">摘要</a></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2510.14357">SUM-AgriVLN: Spatial Understanding Memory for Agricultural Vision-and-Language Navigation</a> · <a href="https://github.com/AlexTraveling/SUM-AgriVLN">代码</a> · <a href="./vln/摘要.md#p-2510.14357">摘要</a></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17318">If, Then, Otherwise: Diagnosing Conditional Branching in Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2608.17318">摘要</a></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2503.14229">HA-VLN 2.0: An Open Benchmark and Leaderboard for Human-Aware Navigation in Discrete and Continuous Environments with Dynamic Multi-Human Interactions</a> · <a href="./vln/摘要.md#p-2503.14229">摘要</a></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2606.22424">FlowDec: Temporal Conditional Flow Decorruptor for Robust Continuous Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2606.22424">摘要</a></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2506.02917">Language-Guided Generation for Personalized Inspection Planning</a> · <a href="./vln/摘要.md#p-2506.02917">摘要</a></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15284">VTInstructor: Visual Trajectory Prompting for Navigation Instruction Generation in Continuous Environments</a> · <a href="./vln/摘要.md#p-2608.15284">摘要</a></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.13923">OpenBelief-Nav: Evidence-Preserving Object Memory for Open-Vocabulary Language-Guided Navigation</a> · <a href="https://openbelief-nav.github.io/">代码</a> · <a href="./vln/摘要.md#p-2608.13923">摘要</a></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.12835">AirForesight: Current-to-Future Spatial Map Imagination with Cross-Space Planning Consistency for UAV-VLN</a> · <a href="./vln/摘要.md#p-2608.12835">摘要</a></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.12308">DreamFly: Causal Memory and Receding-Horizon Diffusion Planning for Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2608.12308">摘要</a></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.11901">DaViNCi: A Dataset Towards Outdoor Vision-and-Language Navigation with Continuous Actions and Dynamic Elements</a> · <a href="https://xzh0312.github.io/DaViNCi/">代码</a> · <a href="./vln/摘要.md#p-2608.11901">摘要</a></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09564">From Semantic Grounding to Decision Optimization: A Unified Framework for Long-Horizon UAV Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2608.09564">摘要</a></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09270">GRASP: Granularity-Aware Region Alignment and Semantic Prototype Learning for Fine-Grained Cross-Modal Understanding in Drone Views</a> · <a href="https://github.com/UCAS-JC/GRASP">代码</a> · <a href="./vln/摘要.md#p-2608.09270">摘要</a></td></tr>
<tr><td>2026.08.09</td><td><a href="https://arxiv.org/pdf/2608.08596">Goal-oriented Navigation Instruction Generation with Tour Video Priors</a> · <a href="./vln/摘要.md#p-2608.08596">摘要</a></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2603.19229">NavTrust: Benchmarking Trustworthiness for Embodied Navigation</a> · <a href="https://navtrust.github.io/">代码</a> · <a href="./vln/摘要.md#p-2603.19229">摘要</a></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.00970">FreqNav: Stage-Wise Frequency Routing for Object-Oriented Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2608.00970">摘要</a></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.07548">SC$^{2}$-WM: A Self-Correcting World Model with Closed-Loop Feedback for Vision-and-Language Navigation in Continuous Environments</a> · <a href="https://github.com/sunrise-ikun/SC2_WM">代码</a> · <a href="./vln/摘要.md#p-2608.07548">摘要</a></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2603.27577">Structured Observation Language for Efficient and Generalizable Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.27577">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-07">2026-07 · 32 篇</h2>

[展开本月摘要 · 32 篇](./vln/摘要.md#m-2026-07)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.28474">TEA-AgriVLN: Traversability Estimation Alarm for Agricultural Vision-and-Language Navigation</a> · <a href="https://github.com/AlexTraveling/TEA-AgriVLN">代码</a> · <a href="./vln/摘要.md#p-2607.28474">摘要</a></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2508.00288">UAV-ON: A Benchmark for Open-World Object Goal Navigation with Aerial Agents</a> · <a href="./vln/摘要.md#p-2508.00288">摘要</a></td></tr>
<tr><td>2026.07.26</td><td><a href="https://arxiv.org/pdf/2607.23504">MemVLN: Episodic and Procedural Memory for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.23504">摘要</a></td></tr>
<tr><td>2026.07.26</td><td><a href="https://arxiv.org/pdf/2603.14807">HiMemVLN: Enhancing Reliability of Open-Source Zero-Shot Vision-and-Language Navigation with Hierarchical Memory System</a> · <a href="https://github.com/lvkailin0118/HiMemVLN">代码</a> · <a href="./vln/摘要.md#p-2603.14807">摘要</a></td></tr>
<tr><td>2026.07.25</td><td><a href="https://arxiv.org/pdf/2607.23181">Towards Dual-Brain Minimal Sufficient Representation for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.23181">摘要</a></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22226">Offline Vision-Language Navigation with Geometric Goal Localization for Outdoor Environments</a> · <a href="./vln/摘要.md#p-2607.22226">摘要</a></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21400">VoLN: Vision-Only Long-Horizon Navigation---Paradigm, Benchmark, and Method</a> · <a href="https://admire-ljb.github.io/VoLN-UAV/">代码</a> · <a href="./vln/摘要.md#p-2607.21400">摘要</a></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.18042">Anticipate Before Acting: Future-State-Conditioned Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.18042">摘要</a></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.19695">NavVerse: Benchmarking Indoor-to-Outdoor Embodied Navigation in Continuous Robot Simulation</a> · <a href="./vln/摘要.md#p-2607.19695">摘要</a></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.19288">No Training, Better Flights: Test-Time Scaled VLMs for UAV Navigation</a> · <a href="./vln/摘要.md#p-2607.19288">摘要</a></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.11063">AdvNav: Behavior-Guided Black-Box Adversarial Attacks on Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.11063">摘要</a></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2602.15875">Fly0: Persistent Metric Anchoring for Zero-Shot Aerial Vision-Language Navigation</a> · <a href="https://github.com/xuzhenxing1/Fly0">代码</a> · <a href="./vln/摘要.md#p-2602.15875">摘要</a></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17806">PGN: Design and Implementation of a Vision-Language Navigation System Based on Pangu Multimodal Foundation Model</a> · <a href="./vln/摘要.md#p-2607.17806">摘要</a></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17767">VLN-AVP: Zero-Shot Vision-Language Navigation with Hybrid Long-Short-Term Memory for Autonomous Valet Parking</a> · <a href="./vln/摘要.md#p-2607.17767">摘要</a></td></tr>
<tr><td>2026.07.18</td><td><a href="https://arxiv.org/pdf/2607.16806">Token-Wise Latent Streaming from Slow Reasoners to Fast Planners for Dynamic Vision Language Navigation</a> · <a href="https://hutslib.github.io/SPARK-VLN/">代码</a> · <a href="./vln/摘要.md#p-2607.16806">摘要</a></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.12630">Instance-Enriched Semantic Maps for Visual Language Navigation</a> · <a href="https://rcilab.github.io/iesm_vln">代码</a> · <a href="./vln/摘要.md#p-2607.12630">摘要</a></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14997">AeroAct: Action-Centered World-Action Models for Language-Conditioned Quadrotor Flight</a> · <a href="./vln/摘要.md#p-2607.14997">摘要</a></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13461">Joint On-and-Off Policy Learning for Vision-and-Language Navigation</a> · <a href="https://qingrongh.github.io/JOP-VLN">代码</a> · <a href="./vln/摘要.md#p-2607.13461">摘要</a></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12680">ReflectVLN: Training Vision-Language Navigation Agents with Reflective Reasoning</a> · <a href="https://github.com/AIprogrammer/ReflectVLN">代码</a> · <a href="./vln/摘要.md#p-2607.12680">摘要</a></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2502.00931">VL-Nav: Neuro-Symbolic Reasoning-based Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2502.00931">摘要</a></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.09792">A Comprehensive Survey and Systematic Real-World Evaluation of Embodied Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.09792">摘要</a></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.08504">Early to Share, Late to Save: Synchronisation-Driven Communication Gating in Bandwidth-Constrained Cooperative VLN</a> · <a href="https://github.com/AravG13/bandwidth-constrained-cooperative-vln">代码</a> · <a href="./vln/摘要.md#p-2607.08504">摘要</a></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2507.05240">StreamVLN: Streaming Vision-and-Language Navigation via SlowFast Context Modeling</a> · <a href="https://streamvln.github.io/">代码</a> · <a href="./vln/摘要.md#p-2507.05240">摘要</a></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2603.21046">SpatialFly: Implicit 3D Prior-Guided Visual Reparameterization for Continuous UAV Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.21046">摘要</a></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2602.14401">pFedNavi: Structure-Aware Personalized Federated Vision-Language Navigation for Embodied AI</a> · <a href="./vln/摘要.md#p-2602.14401">摘要</a></td></tr>
<tr><td>2026.07.04</td><td><a href="https://arxiv.org/pdf/2607.03792">From Region Arrival to Instance-Level Grounding in Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.03792">摘要</a></td></tr>
<tr><td>2026.07.04</td><td><a href="https://arxiv.org/pdf/2604.26946">Three-Step Nav: A Hierarchical Global-Local Planner for Zero-Shot Vision-and-Language Navigation</a> · <a href="https://github.com/ZoeyZheng0/3-step-Nav">代码</a> · <a href="./vln/摘要.md#p-2604.26946">摘要</a></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03146">Exp2VLA: Enabling Vision-Language-Action for Drone Navigation from Expert Demonstrations</a> · <a href="./vln/摘要.md#p-2607.03146">摘要</a></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2603.19822">HUGE-Bench: A Benchmark for High-Level UAV Vision-Language-Action Tasks</a> · <a href="./vln/摘要.md#p-2603.19822">摘要</a></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.01754">Path-level Hindsight Instructions for Semantic Exploration in Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2607.01754">摘要</a></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2606.31654">DynFly: Dynamic-Aware Continuous Trajectory Generation for UAV Vision-Language Navigation in Urban Environments</a> · <a href="./vln/摘要.md#p-2606.31654">摘要</a></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2604.16993">Rule-VLN: Bridging Perception and Compliance via Semantic Reasoning and Geometric Rectification</a> · <a href="./vln/摘要.md#p-2604.16993">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 20 篇</h2>

[展开本月摘要 · 20 篇](./vln/摘要.md#m-2026-06)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30367">FutureNav: Unified World-Action Modeling for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2606.30367">摘要</a></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30151">AERIS: Aerial-Edge Role-Driven Intelligence at Runtime via Orchestrated Language-Model Swarm</a> · <a href="./vln/摘要.md#p-2606.30151">摘要</a></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2512.10310">Efficient-VLN: A Simple yet Strong Baseline for Efficient Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2512.10310">摘要</a></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2603.05377">OpenFrontier: General Navigation with Visual-Language Grounded Frontiers</a> · <a href="./vln/摘要.md#p-2603.05377">摘要</a></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.28397">CLOSER-VLN: Closed-Loop Self-Verified Retrieval-Augmented Reasoning for Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2606.28397">摘要</a></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2604.17473">Dual-Anchoring: Addressing State Drift in Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2604.17473">摘要</a></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20479">GroundControl: Anticipating Navigation Failures in Vision-Language Agents via Trajectory-Consistent Uncertainty Estimates</a> · <a href="./vln/摘要.md#p-2606.20479">摘要</a></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20045">See-and-Reach: Precise Vision-Language Navigation for UAVs within the Field of View</a> · <a href="https://github.com/xuefanfu/3DG-VLN">代码</a> · <a href="./vln/摘要.md#p-2606.20045">摘要</a></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.19948">Advancing DialNav through Automatic Embodied Dialog Augmentation</a> · <a href="./vln/摘要.md#p-2606.19948">摘要</a></td></tr>
<tr><td>2026.06.13</td><td><a href="https://arxiv.org/pdf/2602.00222">MapDream: Task-Driven Map Learning for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2602.00222">摘要</a></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.08992">SpaceVLN: A Zero-Shot Vision-and-Language Navigation Agent with Online Spatial Cognitive Memory and Reasoning</a> · <a href="./vln/摘要.md#p-2606.08992">摘要</a></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.01205">ImagineUAV: Aerial Vision-Language Navigation via World-Action Modeling and Kinodynamic Planning</a> · <a href="./vln/摘要.md#p-2606.01205">摘要</a></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2508.13446">CAST: Counterfactual Labels Improve Instruction Following in Vision-Language-Action Models</a> · <a href="./vln/摘要.md#p-2508.13446">摘要</a></td></tr>
<tr><td>2026.06.07</td><td><a href="https://arxiv.org/pdf/2605.10376">SleepWalk: A Three-Tier Benchmark for Stress-Testing Instruction-Guided Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2605.10376">摘要</a></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2605.06317">NavOne: One-Step Global Planning for Vision-Language Navigation on Top-Down Maps</a> · <a href="./vln/摘要.md#p-2605.06317">摘要</a></td></tr>
<tr><td>2026.06.05</td><td><a href="https://arxiv.org/pdf/2606.07244">Beyond Waypoints: A Trajectory-Centric Waypointing Paradigm for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2606.07244">摘要</a></td></tr>
<tr><td>2026.06.05</td><td><a href="https://arxiv.org/pdf/2606.06836">Think Like a Pilot: Fine-Grained Long-Horizon UAV Navigation</a> · <a href="./vln/摘要.md#p-2606.06836">摘要</a></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03682">GN0: Toward a Unified Paradigm for Generation, Evaluation, and Policy Learning in Visual-Language Navigation</a> · <a href="./vln/摘要.md#p-2606.03682">摘要</a></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01565">Hierarchical Semantic-Augmented Navigation: Optimal Transport and Graph-Driven Reasoning for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2606.01565">摘要</a></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2605.30280">Qwen-VLA: Unifying Vision-Language-Action Modeling across Tasks, Environments, and Robot Embodiments</a> · <a href="./vln/摘要.md#p-2605.30280">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-05">2026-05 · 26 篇</h2>

[展开本月摘要 · 26 篇](./vln/摘要.md#m-2026-05)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31121">TARIC: Memory-Augmented Traversability-Aware Outdoor VLN under Interrupted Semantic Cues</a> · <a href="./vln/摘要.md#p-2605.31121">摘要</a></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2602.02459">TIC-VLA: A Think-in-Control Vision-Language-Action Model for Robot Navigation in Dynamic Environments</a> · <a href="https://ucla-mobility.github.io/TIC-VLA/">代码</a> · <a href="./vln/摘要.md#p-2602.02459">摘要</a></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28237">POINav: Benchmarking and Enhancing Final-Meters Arrival in Real-World Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2605.28237">摘要</a></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.27582">Uni-LaViRA: Language-Vision-Robot Actions Translation for Unified Embodied Navigation</a> · <a href="./vln/摘要.md#p-2605.27582">摘要</a></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26500">3D Gaussian Map with Open-Set Semantic Grouping for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2605.26500">摘要</a></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2606.00095">Bridging the 2D-3D Gap: A Hierarchical Semantic-Geometric Map for Vision Language Navigation</a> · <a href="https://github.com/Teacher-Tom/HSGM_public">代码</a> · <a href="./vln/摘要.md#p-2606.00095">摘要</a></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25646">G-DRAGON: Geospatial Reasoning and Dynamic Planning for Retrieval-Augmented Outdoor Navigation</a> · <a href="./vln/摘要.md#p-2605.25646">摘要</a></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23257">Turning Adaptation into Assets: Cross-Domain Bridging for Online Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2605.23257">摘要</a></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22816">AwareVLN: Reasoning with Self-awareness for Vision-Language Navigation</a> · <a href="https://gwxuan.github.io/AwareVLN/">代码</a> · <a href="./vln/摘要.md#p-2605.22816">摘要</a></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22036">GA-VLN: Geometry-Aware BEV Representation for Efficient Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2605.22036">摘要</a></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.17776">CosFly-Track: A Large-Scale Multi-Modal Dataset for UAV Visual Tracking via Multi-Constraint Trajectory Optimization</a> · <a href="./vln/摘要.md#p-2605.17776">摘要</a></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19634">P2DNav: Panorama-to-Downview Reasoning for Zero-shot Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2605.19634">摘要</a></td></tr>
<tr><td>2026.05.17</td><td><a href="https://arxiv.org/pdf/2604.21363">A Deployable Embodied Vision-Language Navigation System with Hierarchical Cognition and Context-Aware Exploration</a> · <a href="https://github.com/xukuanHIT/HiCo-Nav">代码</a> · <a href="./vln/摘要.md#p-2604.21363">摘要</a></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2605.16899">LASAR: Towards Spatio-temporal Reasoning with Latent Cognitive Map</a> · <a href="./vln/摘要.md#p-2605.16899">摘要</a></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2603.16947">LightZeroNav: Zero-Shot Vision Language Navigation in Continuous Environments Based on Lightweight VLMs</a> · <a href="./vln/摘要.md#p-2603.16947">摘要</a></td></tr>
<tr><td>2026.05.15</td><td><a href="https://arxiv.org/pdf/2601.03707">AirNav: A Large-Scale UAV Vision-and-Language Navigation Dataset with Natural and Diverse Instructions</a> · <a href="./vln/摘要.md#p-2601.03707">摘要</a></td></tr>
<tr><td>2026.05.15</td><td><a href="https://arxiv.org/pdf/2506.14009">GRaD-Nav++: Vision-Language Model Enabled Visual Drone Navigation with Gaussian Radiance Fields and Differentiable Dynamics</a> · <a href="./vln/摘要.md#p-2506.14009">摘要</a></td></tr>
<tr><td>2026.05.14</td><td><a href="https://arxiv.org/pdf/2605.14801">Exploring Bottlenecks in VLM-LLM Navigation: How 3D Scene Understanding Capability Impacts Zero-Shot VLN</a> · <a href="./vln/摘要.md#p-2605.14801">摘要</a></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13328">What Limits Vision-and-Language Navigation ?</a> · <a href="https://yunheng-wang.github.io/stereonav-public.github.io">代码</a> · <a href="./vln/摘要.md#p-2605.13328">摘要</a></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13321">HCSG: Human-Centric Semantic-Geometric Reasoning for Vision-Language Navigation</a> · <a href="https://haoxuanxu1024.github.io/HCSG/">代码</a> · <a href="./vln/摘要.md#p-2605.13321">摘要</a></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2508.07642">Breaking Down and Building Up: Mixture of Skill-Based Vision-and-Language Navigation Agents</a> · <a href="./vln/摘要.md#p-2508.07642">摘要</a></td></tr>
<tr><td>2026.05.10</td><td><a href="https://arxiv.org/pdf/2605.09441">Beyond Isolation: A Unified Benchmark for General-Purpose Navigation</a> · <a href="./vln/摘要.md#p-2605.09441">摘要</a></td></tr>
<tr><td>2026.05.09</td><td><a href="https://arxiv.org/pdf/2605.09053">LCGNav: Local Candidate-Aware Geometric Enhancement for General Topological Planning in Vision-Language Navigation</a> · <a href="https://github.com/shannanshouyin/LCGNav">代码</a> · <a href="./vln/摘要.md#p-2605.09053">摘要</a></td></tr>
<tr><td>2026.05.09</td><td><a href="https://arxiv.org/pdf/2502.13451">MapNav: A Novel Memory Representation via Annotated Semantic Maps for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2502.13451">摘要</a></td></tr>
<tr><td>2026.05.07</td><td><a href="https://arxiv.org/pdf/2602.11183">Mitigating Error Accumulation in Continuous Navigation via Memory-Augmented Kalman Filtering</a> · <a href="./vln/摘要.md#p-2602.11183">摘要</a></td></tr>
<tr><td>2026.05.02</td><td><a href="https://arxiv.org/pdf/2605.01477">Action Agent: Agentic Video Generation Meets Flow-Constrained Diffusion</a> · <a href="./vln/摘要.md#p-2605.01477">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-04">2026-04 · 24 篇</h2>

[展开本月摘要 · 24 篇](./vln/摘要.md#m-2026-04)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.04.30</td><td><a href="https://arxiv.org/pdf/2604.27578">World2Minecraft: Occupancy-Driven Simulated Scenes Construction</a> · <a href="https://world2minecraft.github.io/">代码</a> · <a href="./vln/摘要.md#p-2604.27578">摘要</a></td></tr>
<tr><td>2026.04.29</td><td><a href="https://arxiv.org/pdf/2603.07080">VLN-Cache: Enabling Token Caching for VLN Models with Visual/Semantic Dynamics Awareness</a> · <a href="./vln/摘要.md#p-2603.07080">摘要</a></td></tr>
<tr><td>2026.04.29</td><td><a href="https://arxiv.org/pdf/2603.02854">CoFL: Continuous Flow Fields for Language-Conditioned Navigation</a> · <a href="./vln/摘要.md#p-2603.02854">摘要</a></td></tr>
<tr><td>2026.04.28</td><td><a href="https://arxiv.org/pdf/2604.25161">Where Did It Go Wrong? Capability-Oriented Failure Attribution for Vision-and-Language Navigation Agents</a> · <a href="./vln/摘要.md#p-2604.25161">摘要</a></td></tr>
<tr><td>2026.04.24</td><td><a href="https://arxiv.org/pdf/2604.01907">Lifting Unlabeled Internet-level Data for 3D Scene Understanding</a> · <a href="./vln/摘要.md#p-2604.01907">摘要</a></td></tr>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.19536">LiveVLN: Breaking the Stop-and-Go Loop in Vision-Language Navigation</a> · <a href="https://github.com/NIneeeeeem/LiveVLN">代码</a> · <a href="./vln/摘要.md#p-2604.19536">摘要</a></td></tr>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.19064">The Essence of Balance for Self-Improving Agents in Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2604.19064">摘要</a></td></tr>
<tr><td>2026.04.20</td><td><a href="https://arxiv.org/pdf/2604.18223">Instruction-as-State: Environment-Guided and State-Conditioned Semantic Understanding for Embodied Navigation</a> · <a href="./vln/摘要.md#p-2604.18223">摘要</a></td></tr>
<tr><td>2026.04.19</td><td><a href="https://arxiv.org/pdf/2604.17190">LookasideVLN: Direction-Aware Aerial Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2604.17190">摘要</a></td></tr>
<tr><td>2026.04.19</td><td><a href="https://arxiv.org/pdf/2604.10533">VLN-NF: Feasibility-Aware Vision-and-Language Navigation with False-Premise Instructions</a> · <a href="https://vln-nf.github.io/">代码</a> · <a href="./vln/摘要.md#p-2604.10533">摘要</a></td></tr>
<tr><td>2026.04.19</td><td><a href="https://arxiv.org/pdf/2603.02972">TagaVLM: Topology-Aware Global Action Reasoning for Vision-Language Navigation</a> · <a href="https://apex-bjut.github.io/Taga-VLM">代码</a> · <a href="./vln/摘要.md#p-2603.02972">摘要</a></td></tr>
<tr><td>2026.04.18</td><td><a href="https://arxiv.org/pdf/2604.17019">Mini-BEHAVIOR-Gran: Revealing U-Shaped Effects of Instruction Granularity on Language-Guided Embodied Agents</a> · <a href="./vln/摘要.md#p-2604.17019">摘要</a></td></tr>
<tr><td>2026.04.17</td><td><a href="https://arxiv.org/pdf/2604.16298">FineCog-Nav: Integrating Fine-grained Cognitive Modules for Zero-shot Multimodal UAV Navigation</a> · <a href="https://smartdianlab.github.io/projects-FineCogNav">代码</a> · <a href="./vln/摘要.md#p-2604.16298">摘要</a></td></tr>
<tr><td>2026.04.15</td><td><a href="https://arxiv.org/pdf/2604.13654">Vision-and-Language Navigation for UAVs: Progress, Challenges, and a Research Roadmap</a> · <a href="./vln/摘要.md#p-2604.13654">摘要</a></td></tr>
<tr><td>2026.04.15</td><td><a href="https://arxiv.org/pdf/2512.08639">Aerial Vision-Language Navigation with a Unified Framework for Spatial, Temporal and Embodied Reasoning</a> · <a href="https://github.com/return-sleep/AeroAct">代码</a> · <a href="./vln/摘要.md#p-2512.08639">摘要</a></td></tr>
<tr><td>2026.04.14</td><td><a href="https://arxiv.org/pdf/2604.12486">DeCoNav: Dialog enhanced Long-Horizon Collaborative Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2604.12486">摘要</a></td></tr>
<tr><td>2026.04.14</td><td><a href="https://arxiv.org/pdf/2511.17097">Progress-Think: Semantic Progress Reasoning for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2511.17097">摘要</a></td></tr>
<tr><td>2026.04.12</td><td><a href="https://arxiv.org/pdf/2602.05467">MerNav: A Highly Generalizable Memory-Execute-Review Framework for Zero-Shot Object Goal Navigation</a> · <a href="https://qidekang.github.io/MerNav.github.io/">代码</a> · <a href="./vln/摘要.md#p-2602.05467">摘要</a></td></tr>
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.08883">HTNav: A Hybrid Navigation Framework with Tiered Structure for Urban Aerial Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2604.08883">摘要</a></td></tr>
<tr><td>2026.04.09</td><td><a href="https://arxiv.org/pdf/2604.07957">WorldMAP: Bootstrapping Vision-Language Navigation Trajectory Prediction with Generative World Models</a> · <a href="./vln/摘要.md#p-2604.07957">摘要</a></td></tr>
<tr><td>2026.04.09</td><td><a href="https://arxiv.org/pdf/2604.07705">Vision-Language Navigation for Aerial Robots: Towards the Era of Large Language Models</a> · <a href="./vln/摘要.md#p-2604.07705">摘要</a></td></tr>
<tr><td>2026.04.06</td><td><a href="https://arxiv.org/pdf/2604.04664">ROSClaw: A Hierarchical Semantic-Physical Framework for Heterogeneous Multi-Agent Collaboration</a> · <a href="./vln/摘要.md#p-2604.04664">摘要</a></td></tr>
<tr><td>2026.04.03</td><td><a href="https://arxiv.org/pdf/2604.03139">FSUNav: A Cerebrum-Cerebellum Architecture for Fast, Safe, and Universal Zero-Shot Goal-Oriented Navigation</a> · <a href="./vln/摘要.md#p-2604.03139">摘要</a></td></tr>
<tr><td>2026.04.02</td><td><a href="https://arxiv.org/pdf/2604.02318">Stop Wandering: Efficient Vision-Language Navigation via Metacognitive Reasoning</a> · <a href="./vln/摘要.md#p-2604.02318">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-03">2026-03 · 35 篇</h2>

[展开本月摘要 · 35 篇](./vln/摘要.md#m-2026-03)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.03.31</td><td><a href="https://arxiv.org/pdf/2603.29165">LatentPilot: Scene-Aware Vision-and-Language Navigation by Dreaming Ahead with Latent Visual Reasoning</a> · <a href="./vln/摘要.md#p-2603.29165">摘要</a></td></tr>
<tr><td>2026.03.30</td><td><a href="https://arxiv.org/pdf/2510.08553">Dream to Recall: Imagination-Guided Experience Retrieval for Memory-Persistent Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2510.08553">摘要</a></td></tr>
<tr><td>2026.03.27</td><td><a href="https://arxiv.org/pdf/2603.26859">Beyond Textual Knowledge-Leveraging Multimodal Knowledge Bases for Enhancing Vision-and-Language Navigation</a> · <a href="https://github.com/yds3/IPM-BTK/">代码</a> · <a href="./vln/摘要.md#p-2603.26859">摘要</a></td></tr>
<tr><td>2026.03.27</td><td><a href="https://arxiv.org/pdf/2603.26837">SpatialAnt: Autonomous Zero-Shot Robot Navigation via Active Scene Reconstruction and Visual Anticipation</a> · <a href="./vln/摘要.md#p-2603.26837">摘要</a></td></tr>
<tr><td>2026.03.26</td><td><a href="https://arxiv.org/pdf/2603.13133">DecoVLN: Decoupling Observation, Reasoning, and Correction for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.13133">摘要</a></td></tr>
<tr><td>2026.03.26</td><td><a href="https://arxiv.org/pdf/2509.06644">T-araVLN: Translator for Agricultural Robotic Agents on Vision-and-Language Navigation</a> · <a href="https://github.com/AlexTraveling/T-araVLN">代码</a> · <a href="./vln/摘要.md#p-2509.06644">摘要</a></td></tr>
<tr><td>2026.03.22</td><td><a href="https://arxiv.org/pdf/2603.21269">DyGeoVLN: Infusing Dynamic Geometry Foundation Model into Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.21269">摘要</a></td></tr>
<tr><td>2026.03.20</td><td><a href="https://arxiv.org/pdf/2603.19602">CeRLP: A Cross-embodiment Robot Local Planning Framework for Visual Navigation</a> · <a href="./vln/摘要.md#p-2603.19602">摘要</a></td></tr>
<tr><td>2026.03.20</td><td><a href="https://arxiv.org/pdf/2601.09111">Towards Open Environments and Instructions: General Vision-Language Navigation via Fast-Slow Interactive Reasoning</a> · <a href="./vln/摘要.md#p-2601.09111">摘要</a></td></tr>
<tr><td>2026.03.19</td><td><a href="https://arxiv.org/pdf/2603.19166">Meanings and Measurements: Multi-Agent Probabilistic Grounding for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.19166">摘要</a></td></tr>
<tr><td>2026.03.18</td><td><a href="https://arxiv.org/pdf/2603.17670">AgentVLN: Towards Agentic Vision-and-Language Navigation</a> · <a href="https://github.com/Allenxinn/AgentVLN">代码</a> · <a href="./vln/摘要.md#p-2603.17670">摘要</a></td></tr>
<tr><td>2026.03.18</td><td><a href="https://arxiv.org/pdf/2603.17459">P$^{3}$Nav: End-to-End Perception, Prediction and Planning for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.17459">摘要</a></td></tr>
<tr><td>2026.03.18</td><td><a href="https://arxiv.org/pdf/2603.17437">FloorPlan-VLN: A New Paradigm for Floor Plan Guided Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.17437">摘要</a></td></tr>
<tr><td>2026.03.18</td><td><a href="https://arxiv.org/pdf/2509.24910">Learning Goal-Oriented Vision-and-Language Navigation with Self-Improving Demonstrations at Scale</a> · <a href="./vln/摘要.md#p-2509.24910">摘要</a></td></tr>
<tr><td>2026.03.16</td><td><a href="https://arxiv.org/pdf/2603.15370">Trajectory-Diversity-Driven Robust Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.15370">摘要</a></td></tr>
<tr><td>2026.03.15</td><td><a href="https://arxiv.org/pdf/2603.14363">AerialVLA: A Vision-Language-Action Model for UAV Navigation via Minimalist End-to-End Control</a> · <a href="./vln/摘要.md#p-2603.14363">摘要</a></td></tr>
<tr><td>2026.03.15</td><td><a href="https://arxiv.org/pdf/2603.14276">All-day Multi-scenes Lifelong Vision-and-Language Navigation with Tucker Adaptation</a> · <a href="./vln/摘要.md#p-2603.14276">摘要</a></td></tr>
<tr><td>2026.03.15</td><td><a href="https://arxiv.org/pdf/2603.05530">ProFocus: Proactive Perception and Focused Reasoning in Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.05530">摘要</a></td></tr>
<tr><td>2026.03.11</td><td><a href="https://arxiv.org/pdf/2603.10682">OnFly: Onboard Zero-Shot Aerial Vision-Language Navigation toward Safety and Efficiency</a> · <a href="https://github.com/Robotics-STAR-Lab/OnFly">代码</a> · <a href="./vln/摘要.md#p-2603.10682">摘要</a></td></tr>
<tr><td>2026.03.11</td><td><a href="https://arxiv.org/pdf/2603.07181">FreeFly-Thinking : Aligning Chain-of-Thought Reasoning with Continuous UAV Navigation</a> · <a href="./vln/摘要.md#p-2603.07181">摘要</a></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2603.09961">BEACON: Language-Conditioned Navigation Affordance Prediction under Occlusion</a> · <a href="https://xin-yu-gao.github.io/beacon">代码</a> · <a href="./vln/摘要.md#p-2603.09961">摘要</a></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2603.09740">Let&#x27;s Reward Step-by-Step: Step-Aware Contrastive Alignment for Vision-Language Navigation in Continuous Environments</a> · <a href="./vln/摘要.md#p-2603.09740">摘要</a></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2603.09259">Implicit Geometry Representations for Vision-and-Language Navigation from Web Videos</a> · <a href="./vln/摘要.md#p-2603.09259">摘要</a></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2510.08173">NavSpace: How Navigation Agents Follow Spatial Intelligence Instructions</a> · <a href="./vln/摘要.md#p-2510.08173">摘要</a></td></tr>
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2603.08475">R2F: Repurposing Ray Frontiers for LLM-free Object Navigation</a> · <a href="./vln/摘要.md#p-2603.08475">摘要</a></td></tr>
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2603.08007">ViSA-Enhanced Aerial VLN: A Visual-Spatial Reasoning Enhanced Framework for Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.08007">摘要</a></td></tr>
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2603.07997">CMMR-VLN: Vision-and-Language Navigation via Continual Multimodal Memory Retrieval</a> · <a href="./vln/摘要.md#p-2603.07997">摘要</a></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2603.03745">RAGNav: A Retrieval-Augmented Topological Reasoning Framework for Multi-Goal Visual-Language Navigation</a> · <a href="./vln/摘要.md#p-2603.03745">摘要</a></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2603.03739">PROSPECT: Unified Streaming Vision-Language Navigation via Semantic--Spatial Fusion and Latent Predictive Representation</a> · <a href="./vln/摘要.md#p-2603.03739">摘要</a></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2510.25191">SoraNav: Adaptive UAV Task-Centric Navigation via Zeroshot VLM Reasoning</a> · <a href="./vln/摘要.md#p-2510.25191">摘要</a></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2510.19655">LaViRA: Language-Vision-Robot Actions Translation for Zero-Shot Vision Language Navigation in Continuous Environments</a> · <a href="https://robo-lavira.github.io/lavira-zs-vln/">代码</a> · <a href="./vln/摘要.md#p-2510.19655">摘要</a></td></tr>
<tr><td>2026.03.03</td><td><a href="https://arxiv.org/pdf/2603.03024">MA-CoNav: A Master-Slave Multi-Agent Framework with Hierarchical Collaboration and Dual-Level Reflection for Long-Horizon Embodied VLN</a> · <a href="./vln/摘要.md#p-2603.03024">摘要</a></td></tr>
<tr><td>2026.03.02</td><td><a href="https://arxiv.org/pdf/2603.01477">SFCo-Nav: Efficient Zero-Shot Visual Language Navigation via Collaboration of Slow LLM and Fast Attributed Graph Alignment</a> · <a href="./vln/摘要.md#p-2603.01477">摘要</a></td></tr>
<tr><td>2026.03.02</td><td><a href="https://arxiv.org/pdf/2504.08806">Endowing Embodied Agents with Spatial Reasoning Capabilities for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2504.08806">摘要</a></td></tr>
<tr><td>2026.03.01</td><td><a href="https://arxiv.org/pdf/2502.18041">Openfly: A comprehensive platform for aerial vision-language navigation</a> · <a href="./vln/摘要.md#p-2502.18041">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-02">2026-02 · 11 篇</h2>

[展开本月摘要 · 11 篇](./vln/摘要.md#m-2026-02)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.02.27</td><td><a href="https://arxiv.org/pdf/2602.23937">Enhancing Vision-Language Navigation with Multimodal Event Knowledge from Real-World Indoor Tour Videos</a> · <a href="./vln/摘要.md#p-2602.23937">摘要</a></td></tr>
<tr><td>2026.02.25</td><td><a href="https://arxiv.org/pdf/2509.22548">JanusVLN: Decoupling Semantics and Spatiality with Dual Implicit Memory for Vision-Language Navigation</a> · <a href="https://miv-xjtu.github.io/JanusVLN.github.io/">代码</a> · <a href="./vln/摘要.md#p-2509.22548">摘要</a></td></tr>
<tr><td>2026.02.20</td><td><a href="https://arxiv.org/pdf/2602.18424">CapNav: Benchmarking Vision Language Models on Capability-conditioned Indoor Navigation</a> · <a href="https://github.com/makeabilitylab/CapNav">代码</a> · <a href="./vln/摘要.md#p-2602.18424">摘要</a></td></tr>
<tr><td>2026.02.20</td><td><a href="https://arxiv.org/pdf/2507.08831">View Invariant Learning for Vision-Language Navigation in Continuous Environments</a> · <a href="https://github.com/realjoshqsun/V2-VLNCE">代码</a> · <a href="./vln/摘要.md#p-2507.08831">摘要</a></td></tr>
<tr><td>2026.02.17</td><td><a href="https://arxiv.org/pdf/2602.15724">Learning to Retrieve Navigable Candidates for Efficient Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2602.15724">摘要</a></td></tr>
<tr><td>2026.02.10</td><td><a href="https://arxiv.org/pdf/2602.09657">AutoFly: Vision-Language-Action Model for UAV Autonomous Navigation in the Wild</a> · <a href="./vln/摘要.md#p-2602.09657">摘要</a></td></tr>
<tr><td>2026.02.07</td><td><a href="https://arxiv.org/pdf/2511.18845">UNeMo: Collaborative Visual-Language Reasoning and Navigation via a Multimodal World Model</a> · <a href="./vln/摘要.md#p-2511.18845">摘要</a></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06356">Nipping the Drift in the Bud: Retrospective Rectification for Robust Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2602.06356">摘要</a></td></tr>
<tr><td>2026.02.05</td><td><a href="https://arxiv.org/pdf/2602.05789">Allocentric Perceiver: Disentangling Allocentric Reasoning from Egocentric Visual Priors via Frame Instantiation</a> · <a href="./vln/摘要.md#p-2602.05789">摘要</a></td></tr>
<tr><td>2026.02.05</td><td><a href="https://arxiv.org/pdf/2602.05552">VLN-Pilot: Large Vision-Language Model as an Autonomous Indoor Drone Operator</a> · <a href="./vln/摘要.md#p-2602.05552">摘要</a></td></tr>
<tr><td>2026.02.04</td><td><a href="https://arxiv.org/pdf/2512.10322">User-Feedback-Driven Adaptation for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2512.10322">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-01">2026-01 · 14 篇</h2>

[展开本月摘要 · 14 篇](./vln/摘要.md#m-2026-01)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.01.29</td><td><a href="https://arxiv.org/pdf/2601.21751">Dynamic Topology Awareness: Breaking the Granularity Rigidity in Vision-Language Navigation</a> · <a href="https://github.com/shannanshouyin/DGNav">代码</a> · <a href="./vln/摘要.md#p-2601.21751">摘要</a></td></tr>
<tr><td>2026.01.27</td><td><a href="https://arxiv.org/pdf/2405.07060">Memory-Maze: Scenario Driven Visual Language Navigation Benchmark for Guiding Blind People</a> · <a href="./vln/摘要.md#p-2405.07060">摘要</a></td></tr>
<tr><td>2026.01.26</td><td><a href="https://arxiv.org/pdf/2601.18492">DV-VLN: Dual Verification for Reliable LLM-Based Vision-and-Language Navigation</a> · <a href="https://github.com/PlumJun/DV-VLN">代码</a> · <a href="./vln/摘要.md#p-2601.18492">摘要</a></td></tr>
<tr><td>2026.01.23</td><td><a href="https://arxiv.org/pdf/2601.13976">FantasyVLN: Unified Multimodal Chain-of-Thought Reasoning for Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2601.13976">摘要</a></td></tr>
<tr><td>2026.01.23</td><td><a href="https://arxiv.org/pdf/2512.10360">CLASH: Collaborative Large-Small Hierarchical Framework for Continuous Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2512.10360">摘要</a></td></tr>
<tr><td>2026.01.23</td><td><a href="https://arxiv.org/pdf/2512.10046">SimWorld-Robotics: Synthesizing Photorealistic and Dynamic Urban Environments for Multimodal Robot Navigation and Collaboration</a> · <a href="./vln/摘要.md#p-2512.10046">摘要</a></td></tr>
<tr><td>2026.01.19</td><td><a href="https://arxiv.org/pdf/2601.12766">Spatial-VLN: Zero-Shot Vision-and-Language Navigation With Explicit Spatial Perception and Exploration</a> · <a href="https://yueluhhxx.github.io/Spatial-VLN-web/">代码</a> · <a href="./vln/摘要.md#p-2601.12766">摘要</a></td></tr>
<tr><td>2026.01.12</td><td><a href="https://arxiv.org/pdf/2601.07375">GROKE: Vision-Free Navigation Instruction Evaluation via Graph Reasoning on OpenStreetMap</a> · <a href="./vln/摘要.md#p-2601.07375">摘要</a></td></tr>
<tr><td>2026.01.11</td><td><a href="https://arxiv.org/pdf/2601.06806">SpatialNav: Leveraging Spatial Scene Graphs for Zero-Shot Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2601.06806">摘要</a></td></tr>
<tr><td>2026.01.08</td><td><a href="https://arxiv.org/pdf/2601.04699">SeqWalker: Sequential-Horizon Vision-and-Language Navigation with Hierarchical Planning</a> · <a href="./vln/摘要.md#p-2601.04699">摘要</a></td></tr>
<tr><td>2026.01.06</td><td><a href="https://arxiv.org/pdf/2512.24851">VLN-MME: Diagnosing MLLMs as Language-guided Visual Navigation agents</a> · <a href="./vln/摘要.md#p-2512.24851">摘要</a></td></tr>
<tr><td>2026.01.06</td><td><a href="https://arxiv.org/pdf/2411.18539">AdaVLN: Towards Visual Language Navigation in Continuous Indoor Environments with Moving Humans</a> · <a href="./vln/摘要.md#p-2411.18539">摘要</a></td></tr>
<tr><td>2026.01.05</td><td><a href="https://arxiv.org/pdf/2601.01872">CausalNav: A Long-term Embodied Navigation System for Autonomous Mobile Robots in Dynamic Outdoor Scenarios</a> · <a href="./vln/摘要.md#p-2601.01872">摘要</a></td></tr>
<tr><td>2026.01.01</td><td><a href="https://arxiv.org/pdf/2512.03958">MDE-AgriVLN: Agricultural Vision-and-Language Navigation with Monocular Depth Estimation</a> · <a href="https://github.com/AlexTraveling/MDE-AgriVLN">代码</a> · <a href="./vln/摘要.md#p-2512.03958">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-12">2025-12 · 12 篇</h2>

[展开本月摘要 · 12 篇](./vln/摘要.md#m-2025-12)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.12.26</td><td><a href="https://arxiv.org/pdf/2512.22010">LongFly: Long-Horizon UAV Vision-and-Language Navigation with Spatiotemporal Context Integration</a> · <a href="./vln/摘要.md#p-2512.22010">摘要</a></td></tr>
<tr><td>2025.12.24</td><td><a href="https://arxiv.org/pdf/2512.20940">ETP-R1: Evolving Topological Planning with Reinforcement Fine-tuning for Vision-Language Navigation in Continuous Environments</a> · <a href="https://github.com/Cepillar/ETP-R1">代码</a> · <a href="./vln/摘要.md#p-2512.20940">摘要</a></td></tr>
<tr><td>2025.12.22</td><td><a href="https://arxiv.org/pdf/2512.19024">IndoorUAV: Benchmarking Vision-Language UAV Navigation in Continuous Indoor Environments</a> · <a href="./vln/摘要.md#p-2512.19024">摘要</a></td></tr>
<tr><td>2025.12.22</td><td><a href="https://arxiv.org/pdf/2512.19021">VLNVerse: A Benchmark for Vision-Language Navigation with Versatile, Embodied, Realistic Simulation and Evaluation</a> · <a href="./vln/摘要.md#p-2512.19021">摘要</a></td></tr>
<tr><td>2025.12.20</td><td><a href="https://arxiv.org/pdf/2511.13524">FreeAskWorld: An Interactive and Closed-Loop Simulator for Human-Centric Embodied AI</a> · <a href="./vln/摘要.md#p-2511.13524">摘要</a></td></tr>
<tr><td>2025.12.19</td><td><a href="https://arxiv.org/pdf/2512.18028">Embodied4C: Measuring What Matters for Embodied Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2512.18028">摘要</a></td></tr>
<tr><td>2025.12.17</td><td><a href="https://arxiv.org/pdf/2512.14222">History-Enhanced Two-Stage Transformer for Aerial Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2512.14222">摘要</a></td></tr>
<tr><td>2025.12.15</td><td><a href="https://arxiv.org/pdf/2510.21307">Towards Physically Executable 3D Gaussian for Embodied Navigation</a> · <a href="./vln/摘要.md#p-2510.21307">摘要</a></td></tr>
<tr><td>2025.12.15</td><td><a href="https://arxiv.org/pdf/2506.01950">DualMap: Online Open-Vocabulary Semantic Mapping for Natural Language Navigation in Dynamic Changing Scenes</a> · <a href="https://eku127.github.io/DualMap/">代码</a> · <a href="./vln/摘要.md#p-2506.01950">摘要</a></td></tr>
<tr><td>2025.12.14</td><td><a href="https://arxiv.org/pdf/2512.12622">D3D-VLP: Dynamic 3D Vision-Language-Planning Model for Embodied Grounding and Navigation</a> · <a href="./vln/摘要.md#p-2512.12622">摘要</a></td></tr>
<tr><td>2025.12.09</td><td><a href="https://arxiv.org/pdf/2512.08186">Ground Slow, Move Fast: A Dual-System Foundation Model for Generalizable Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2512.08186">摘要</a></td></tr>
<tr><td>2025.12.02</td><td><a href="https://arxiv.org/pdf/2504.09843">ST-Booster: An Iterative SpatioTemporal Perception Booster for Vision-and-Language Navigation in Continuous Environments</a> · <a href="./vln/摘要.md#p-2504.09843">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-11">2025-11 · 14 篇</h2>

[展开本月摘要 · 14 篇](./vln/摘要.md#m-2025-11)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.11.29</td><td><a href="https://arxiv.org/pdf/2511.07710">Cross Modal Fine-Grained Alignment via Granularity-Aware and Region-Uncertain Modeling</a> · <a href="./vln/摘要.md#p-2511.07710">摘要</a></td></tr>
<tr><td>2025.11.27</td><td><a href="https://arxiv.org/pdf/2508.02549">MonoDream: Monocular Vision-Language Navigation with Panoramic Dreaming</a> · <a href="./vln/摘要.md#p-2508.02549">摘要</a></td></tr>
<tr><td>2025.11.25</td><td><a href="https://arxiv.org/pdf/2509.13733">FSR-VLN: Fast and Slow Reasoning for Vision-Language Navigation with Hierarchical Multi-modal Scene Graph</a> · <a href="./vln/摘要.md#p-2509.13733">摘要</a></td></tr>
<tr><td>2025.11.23</td><td><a href="https://arxiv.org/pdf/2508.01766">VPN: Visual Prompt Navigation</a> · <a href="https://github.com/farlit/VPN">代码</a> · <a href="./vln/摘要.md#p-2508.01766">摘要</a></td></tr>
<tr><td>2025.11.21</td><td><a href="https://arxiv.org/pdf/2511.06182">OpenVLN: Open-world Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2511.06182">摘要</a></td></tr>
<tr><td>2025.11.19</td><td><a href="https://arxiv.org/pdf/2511.14161">RoboTidy : A 3D Gaussian Splatting Household Tidying Benchmark for Embodied Navigation and Action</a> · <a href="./vln/摘要.md#p-2511.14161">摘要</a></td></tr>
<tr><td>2025.11.18</td><td><a href="https://arxiv.org/pdf/2511.14131">Run, Ruminate, and Regulate: A Dual-process Thinking System for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2511.14131">摘要</a></td></tr>
<tr><td>2025.11.17</td><td><a href="https://arxiv.org/pdf/2511.13132">Shedding Light on VLN Robustness: A Black-box Framework for Indoor Lighting-based Adversarial Attack</a> · <a href="./vln/摘要.md#p-2511.13132">摘要</a></td></tr>
<tr><td>2025.11.14</td><td><a href="https://arxiv.org/pdf/2512.00041">VISTAv2: World Imagination for Indoor Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2512.00041">摘要</a></td></tr>
<tr><td>2025.11.13</td><td><a href="https://arxiv.org/pdf/2412.06465">Agent Journey Beyond RGB: Hierarchical Semantic-Spatial Representation Enrichment for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2412.06465">摘要</a></td></tr>
<tr><td>2025.11.06</td><td><a href="https://arxiv.org/pdf/2512.00027">A Survey on Improving Human Robot Collaboration through Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2512.00027">摘要</a></td></tr>
<tr><td>2025.11.04</td><td><a href="https://arxiv.org/pdf/2503.18065">Unseen from Seen: Rewriting Observation-Instruction Using Foundation Models for Augmenting Vision-Language Navigation</a> · <a href="https://github.com/SaDil13/VLN-RAM">代码</a> · <a href="./vln/摘要.md#p-2503.18065">摘要</a></td></tr>
<tr><td>2025.11.02</td><td><a href="https://arxiv.org/pdf/2511.00933">Fast-SmartWay: Panoramic-Free End-to-End Zero-Shot Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2511.00933">摘要</a></td></tr>
<tr><td>2025.11.02</td><td><a href="https://arxiv.org/pdf/2510.25760">Multimodal Spatial Reasoning in the Large Model Era: A Survey and Benchmarks</a> · <a href="https://github.com/zhengxuJosh/Awesome-Spatial-Reasoning">代码</a> · <a href="./vln/摘要.md#p-2510.25760">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-10">2025-10 · 10 篇</h2>

[展开本月摘要 · 10 篇](./vln/摘要.md#m-2025-10)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.10.31</td><td><a href="https://arxiv.org/pdf/2403.15049">Continual Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2403.15049">摘要</a></td></tr>
<tr><td>2025.10.27</td><td><a href="https://arxiv.org/pdf/2511.00033">STRIDER: Navigation via Instruction-Aligned Structural Decision Space Optimization</a> · <a href="./vln/摘要.md#p-2511.00033">摘要</a></td></tr>
<tr><td>2025.10.25</td><td><a href="https://arxiv.org/pdf/2404.17922">Open-Set 3D Semantic Instance Maps for Vision Language Navigation -- O3D-SIM</a> · <a href="https://smart-wheelchair-rrc.github.io/o3d-sim-webpage">代码</a> · <a href="./vln/摘要.md#p-2404.17922">摘要</a></td></tr>
<tr><td>2025.10.18</td><td><a href="https://arxiv.org/pdf/2510.16457">NavQ: Learning a Q-Model for Foresighted Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2510.16457">摘要</a></td></tr>
<tr><td>2025.10.14</td><td><a href="https://arxiv.org/pdf/2506.01551">EvolveNav: Empowering LLM-Based Vision-Language Navigation via Self-Improving Embodied Reasoning</a> · <a href="https://github.com/expectorlin/EvolveNav">代码</a> · <a href="./vln/摘要.md#p-2506.01551">摘要</a></td></tr>
<tr><td>2025.10.14</td><td><a href="https://arxiv.org/pdf/2505.11886">Aux-Think: Exploring Reasoning Strategies for Data-Efficient Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2505.11886">摘要</a></td></tr>
<tr><td>2025.10.10</td><td><a href="https://arxiv.org/pdf/2508.06944">AMFT: Aligning LLM Reasoners by Meta-Learning the Optimal Imitation-Exploration Balance</a> · <a href="https://github.com/hlxtsyj/AMFT">代码</a> · <a href="./vln/摘要.md#p-2508.06944">摘要</a></td></tr>
<tr><td>2025.10.10</td><td><a href="https://arxiv.org/pdf/2506.19433">Mem4Nav: Boosting Vision-and-Language Navigation in Urban Environments with a Hierarchical Spatial-Cognition Long-Short Memory System</a> · <a href="https://github.com/tsinghua-fib-lab/Mem4Nav">代码</a> · <a href="./vln/摘要.md#p-2506.19433">摘要</a></td></tr>
<tr><td>2025.10.01</td><td><a href="https://arxiv.org/pdf/2510.01388">VENTURA: Adapting Image Diffusion Models for Unified Task Conditioned Navigation</a> · <a href="./vln/摘要.md#p-2510.01388">摘要</a></td></tr>
<tr><td>2025.10.01</td><td><a href="https://arxiv.org/pdf/2510.00604">Disentangling Foreground and Background for vision-Language Navigation via Online Augmentation</a> · <a href="./vln/摘要.md#p-2510.00604">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-09">2025-09 · 16 篇</h2>

[展开本月摘要 · 16 篇](./vln/摘要.md#m-2025-09)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.09.30</td><td><a href="https://arxiv.org/pdf/2509.25655">Landmark-Guided Knowledge for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2509.25655">摘要</a></td></tr>
<tr><td>2025.09.29</td><td><a href="https://arxiv.org/pdf/2509.25139">Vision-and-Language Navigation with Analogical Textual Descriptions in LLMs</a> · <a href="./vln/摘要.md#p-2509.25139">摘要</a></td></tr>
<tr><td>2025.09.29</td><td><a href="https://arxiv.org/pdf/2509.24387">AdaNav: Adaptive Reasoning with Uncertainty for Vision-Language Navigation</a> · <a href="https://github.com/xinding-sys/AdaNav">代码</a> · <a href="./vln/摘要.md#p-2509.24387">摘要</a></td></tr>
<tr><td>2025.09.29</td><td><a href="https://arxiv.org/pdf/2509.24321">SONAR: Semantic-Object Navigation with Aggregated Reasoning through a Cross-Modal Inference Paradigm</a> · <a href="./vln/摘要.md#p-2509.24321">摘要</a></td></tr>
<tr><td>2025.09.26</td><td><a href="https://arxiv.org/pdf/2509.22653">See, Point, Fly: A Learning-Free VLM Framework for Universal Unmanned Aerial Navigation</a> · <a href="./vln/摘要.md#p-2509.22653">摘要</a></td></tr>
<tr><td>2025.09.26</td><td><a href="https://arxiv.org/pdf/2507.13019">Rethinking the Embodied Gap in Vision-and-Language Navigation: A Holistic Study of Physical and Visual Disparities</a> · <a href="https://crystalsixone.github.io/vln_pe.github.io/">代码</a> · <a href="./vln/摘要.md#p-2507.13019">摘要</a></td></tr>
<tr><td>2025.09.24</td><td><a href="https://arxiv.org/pdf/2509.20499">Boosting Zero-Shot VLN via Abstract Obstacle Map-Based Waypoint Prediction with TopoGraph-and-VisitInfo-Aware Prompting</a> · <a href="./vln/摘要.md#p-2509.20499">摘要</a></td></tr>
<tr><td>2025.09.23</td><td><a href="https://arxiv.org/pdf/2509.18610">SINGER: An Onboard Generalist Vision-Language Navigation Policy for Drones</a> · <a href="./vln/摘要.md#p-2509.18610">摘要</a></td></tr>
<tr><td>2025.09.23</td><td><a href="https://arxiv.org/pdf/2509.18592">VLN-Zero: Rapid Exploration and Cache-Enabled Neurosymbolic Vision-Language Planning for Zero-Shot Transfer in Robot Navigation</a> · <a href="https://vln-zero.github.io/">代码</a> · <a href="./vln/摘要.md#p-2509.18592">摘要</a></td></tr>
<tr><td>2025.09.22</td><td><a href="https://arxiv.org/pdf/2509.17941">ComposableNav: Instruction-Following Navigation in Dynamic Environments via Composable Diffusion</a> · <a href="./vln/摘要.md#p-2509.17941">摘要</a></td></tr>
<tr><td>2025.09.22</td><td><a href="https://arxiv.org/pdf/2509.15250">Walk and Read Less: Improving the Efficiency of Vision-and-Language Navigation via Tuning-Free Multimodal Token Pruning</a> · <a href="./vln/摘要.md#p-2509.15250">摘要</a></td></tr>
<tr><td>2025.09.16</td><td><a href="https://arxiv.org/pdf/2509.12618">ActiveVLN: Towards Active Exploration via Multi-Turn RL in Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2509.12618">摘要</a></td></tr>
<tr><td>2025.09.16</td><td><a href="https://arxiv.org/pdf/2509.12129">Embodied Navigation Foundation Model</a> · <a href="./vln/摘要.md#p-2509.12129">摘要</a></td></tr>
<tr><td>2025.09.14</td><td><a href="https://arxiv.org/pdf/2509.11197">DreamNav: A Trajectory-Based Imaginative Framework for Zero-Shot Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2509.11197">摘要</a></td></tr>
<tr><td>2025.09.12</td><td><a href="https://arxiv.org/pdf/2509.10454">GC-VLN: Instruction as Graph Constraints for Training-free Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2509.10454">摘要</a></td></tr>
<tr><td>2025.09.10</td><td><a href="https://arxiv.org/pdf/2508.16654">MSNav: Zero-Shot Vision-and-Language Navigation with Dynamic Memory and LLM Spatial Reasoning</a> · <a href="./vln/摘要.md#p-2508.16654">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-08">2025-08 · 10 篇</h2>

[展开本月摘要 · 10 篇](./vln/摘要.md#m-2025-08)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.08.29</td><td><a href="https://arxiv.org/pdf/2509.00210">Beyond Pixels: Introducing Geometric-Semantic World Priors for Video-based Embodied Models via Spatio-temporal Alignment</a> · <a href="./vln/摘要.md#p-2509.00210">摘要</a></td></tr>
<tr><td>2025.08.26</td><td><a href="https://arxiv.org/pdf/2507.13152">SE-VLN: A Self-Evolving Vision-Language Navigation Framework Based on Multimodal Large Language Models</a> · <a href="./vln/摘要.md#p-2507.13152">摘要</a></td></tr>
<tr><td>2025.08.21</td><td><a href="https://arxiv.org/pdf/2508.15232">AeroDuo: Aerial Duo for UAV-based Vision and Language Navigation</a> · <a href="./vln/摘要.md#p-2508.15232">摘要</a></td></tr>
<tr><td>2025.08.14</td><td><a href="https://arxiv.org/pdf/2508.10416">CorrectNav: Self-Correction Flywheel Empowers Vision-Language-Action Navigation Model</a> · <a href="./vln/摘要.md#p-2508.10416">摘要</a></td></tr>
<tr><td>2025.08.13</td><td><a href="https://arxiv.org/pdf/2508.09444">DAgger Diffusion Navigation: DAgger Boosted Diffusion Policy for Vision-Language Navigation</a> · <a href="https://github.com/Tokishx/DifNav">代码</a> · <a href="./vln/摘要.md#p-2508.09444">摘要</a></td></tr>
<tr><td>2025.08.12</td><td><a href="https://arxiv.org/pdf/2508.09262">Harnessing Input-Adaptive Inference for Efficient VLN</a> · <a href="https://github.com/secure-ai-systems-group/adaptive-vision-and-language-navigation">代码</a> · <a href="./vln/摘要.md#p-2508.09262">摘要</a></td></tr>
<tr><td>2025.08.11</td><td><a href="https://arxiv.org/pdf/2410.08500">Exploring Spatial Representation to Enhance LLM Reasoning in Aerial Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2410.08500">摘要</a></td></tr>
<tr><td>2025.08.04</td><td><a href="https://arxiv.org/pdf/2508.02917">Following Route Instructions using Large Vision-Language Models: A Comparison between Low-level and Panoramic Action Spaces</a> · <a href="./vln/摘要.md#p-2508.02917">摘要</a></td></tr>
<tr><td>2025.08.02</td><td><a href="https://arxiv.org/pdf/2406.14240">CityNav: A Large-Scale Dataset for Real-World Aerial Navigation</a> · <a href="./vln/摘要.md#p-2406.14240">摘要</a></td></tr>
<tr><td>2025.08.01</td><td><a href="https://arxiv.org/pdf/2508.00390">SA-GCS: Semantic-Aware Gaussian Curriculum Scheduling for UAV Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2508.00390">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-07">2025-07 · 8 篇</h2>

[展开本月摘要 · 8 篇](./vln/摘要.md#m-2025-07)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.07.29</td><td><a href="https://arxiv.org/pdf/2507.21450">Recursive Visual Imagination and Adaptive Linguistic Grounding for Vision Language Navigation</a> · <a href="./vln/摘要.md#p-2507.21450">摘要</a></td></tr>
<tr><td>2025.07.24</td><td><a href="https://arxiv.org/pdf/2507.18033">OpenNav: Open-World Navigation with Multimodal Large Language Models</a> · <a href="https://trailab.github.io/OpenNav-website/">代码</a> · <a href="./vln/摘要.md#p-2507.18033">摘要</a></td></tr>
<tr><td>2025.07.22</td><td><a href="https://arxiv.org/pdf/2506.23468">NavMorph: A Self-Evolving World Model for Vision-and-Language Navigation in Continuous Environments</a> · <a href="https://github.com/Feliciaxyao/NavMorph">代码</a> · <a href="./vln/摘要.md#p-2506.23468">摘要</a></td></tr>
<tr><td>2025.07.22</td><td><a href="https://arxiv.org/pdf/2502.08791">VL-Explore: Zero-shot Vision-Language Exploration and Target Discovery by Mobile Robots</a> · <a href="./vln/摘要.md#p-2502.08791">摘要</a></td></tr>
<tr><td>2025.07.19</td><td><a href="https://arxiv.org/pdf/2409.10283">ASMA: An Adaptive Safety Margin Algorithm for Vision-Language Drone Navigation via Scene-Aware Control Barrier Functions</a> · <a href="./vln/摘要.md#p-2409.10283">摘要</a></td></tr>
<tr><td>2025.07.15</td><td><a href="https://arxiv.org/pdf/2507.10894">NavComposer: Composing Language Instructions for Navigation Trajectories through Action-Scene-Object Modularization</a> · <a href="./vln/摘要.md#p-2507.10894">摘要</a></td></tr>
<tr><td>2025.07.09</td><td><a href="https://arxiv.org/pdf/2507.06564">SkyVLN: Vision-and-Language Navigation and NMPC Control for UAVs in Urban Environments</a> · <a href="./vln/摘要.md#p-2507.06564">摘要</a></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.04430">&quot;Hi AirStar, Guide Me to the Badminton Court.&quot;</a> · <a href="https://buaa-colalab.github.io/airstar.github.io">代码</a> · <a href="./vln/摘要.md#p-2507.04430">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-06">2025-06 · 13 篇</h2>

[展开本月摘要 · 13 篇](./vln/摘要.md#m-2025-06)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.06.25</td><td><a href="https://arxiv.org/pdf/2506.17221">VLN-R1: Vision-Language Navigation via Reinforcement Fine-Tuning</a> · <a href="./vln/摘要.md#p-2506.17221">摘要</a></td></tr>
<tr><td>2025.06.25</td><td><a href="https://arxiv.org/pdf/2412.06413">World-Consistent Data Generation for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2412.06413">摘要</a></td></tr>
<tr><td>2025.06.22</td><td><a href="https://arxiv.org/pdf/2505.20897">Cross from Left to Right Brain: Adaptive Text Dreamer for Vision-and-Language Navigation</a> · <a href="https://github.com/zhangpingrui/Adaptive-Text-Dreamer">代码</a> · <a href="./vln/摘要.md#p-2505.20897">摘要</a></td></tr>
<tr><td>2025.06.18</td><td><a href="https://arxiv.org/pdf/2506.15757">Weakly-supervised VLM-guided Partial Contrastive Learning for Visual Language Navigation</a> · <a href="./vln/摘要.md#p-2506.15757">摘要</a></td></tr>
<tr><td>2025.06.18</td><td><a href="https://arxiv.org/pdf/2506.15096">DyNaVLM: Zero-Shot Vision-Language Navigation System with Dynamic Viewpoints and Self-Refining Graph Memory</a> · <a href="./vln/摘要.md#p-2506.15096">摘要</a></td></tr>
<tr><td>2025.06.17</td><td><a href="https://arxiv.org/pdf/2503.10069">SmartWay: Enhanced Waypoint Prediction and Backtracking for Zero-Shot Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2503.10069">摘要</a></td></tr>
<tr><td>2025.06.17</td><td><a href="https://arxiv.org/pdf/2501.05478">Language and Planning in Robotic Navigation: A Multilingual Evaluation of State-of-the-Art Models</a> · <a href="./vln/摘要.md#p-2501.05478">摘要</a></td></tr>
<tr><td>2025.06.12</td><td><a href="https://arxiv.org/pdf/2506.10756">Grounded Vision-Language Navigation for UAVs with Open-Vocabulary Goal Understanding</a> · <a href="./vln/摘要.md#p-2506.10756">摘要</a></td></tr>
<tr><td>2025.06.11</td><td><a href="https://arxiv.org/pdf/2506.10172">A Navigation Framework Utilizing Vision-Language Models</a> · <a href="./vln/摘要.md#p-2506.10172">摘要</a></td></tr>
<tr><td>2025.06.11</td><td><a href="https://arxiv.org/pdf/2506.09839">OctoNav: Towards Generalist Embodied Navigation</a> · <a href="./vln/摘要.md#p-2506.09839">摘要</a></td></tr>
<tr><td>2025.06.10</td><td><a href="https://arxiv.org/pdf/2506.08566">Generating Vision-Language Navigation Instructions Incorporated Fine-Grained Alignment Annotations</a> · <a href="./vln/摘要.md#p-2506.08566">摘要</a></td></tr>
<tr><td>2025.06.09</td><td><a href="https://arxiv.org/pdf/2502.07306">TRAVEL: Training-Free Retrieval and Alignment for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2502.07306">摘要</a></td></tr>
<tr><td>2025.06.07</td><td><a href="https://arxiv.org/pdf/2506.06630">Active Test-time Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2506.06630">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-05">2025-05 · 11 篇</h2>

[展开本月摘要 · 11 篇](./vln/摘要.md#m-2025-05)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.05.29</td><td><a href="https://arxiv.org/pdf/2505.23266">Disrupting Vision-Language Model-Driven Navigation Services via Adversarial Object Fusion</a> · <a href="./vln/摘要.md#p-2505.23266">摘要</a></td></tr>
<tr><td>2025.05.26</td><td><a href="https://arxiv.org/pdf/2505.15725">UAV-Flow Colosseo: A Real-World Benchmark for Flying-on-a-Word UAV Imitation Learning</a> · <a href="./vln/摘要.md#p-2505.15725">摘要</a></td></tr>
<tr><td>2025.05.19</td><td><a href="https://arxiv.org/pdf/2505.12835">FlightGPT: Towards Generalizable and Interpretable UAV Vision-and-Language Navigation with Vision-Language Models</a> · <a href="./vln/摘要.md#p-2505.12835">摘要</a></td></tr>
<tr><td>2025.05.18</td><td><a href="https://arxiv.org/pdf/2505.12443">BadNAVer: Exploring Jailbreak Attacks On Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2505.12443">摘要</a></td></tr>
<tr><td>2025.05.17</td><td><a href="https://arxiv.org/pdf/2505.07868">VISTA: Generative Visual Imagination for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2505.07868">摘要</a></td></tr>
<tr><td>2025.05.16</td><td><a href="https://arxiv.org/pdf/2505.11383">Dynam3D: Dynamic Layered 3D Tokens Empower VLM for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2505.11383">摘要</a></td></tr>
<tr><td>2025.05.08</td><td><a href="https://arxiv.org/pdf/2505.05622">CityNavAgent: Aerial Vision-and-Language Navigation with Hierarchical Semantic Planning and Global Memory</a> · <a href="https://github.com/VinceOuti/CityNavAgent">代码</a> · <a href="./vln/摘要.md#p-2505.05622">摘要</a></td></tr>
<tr><td>2025.05.07</td><td><a href="https://arxiv.org/pdf/2411.07848">Zero-shot Object-Centric Instruction Following: Integrating Foundation Models with Traditional Navigation</a> · <a href="./vln/摘要.md#p-2411.07848">摘要</a></td></tr>
<tr><td>2025.05.06</td><td><a href="https://arxiv.org/pdf/2505.03460">LogisticsVLN: Vision-Language Navigation For Low-Altitude Terminal Delivery Based on Agentic UAVs</a> · <a href="./vln/摘要.md#p-2505.03460">摘要</a></td></tr>
<tr><td>2025.05.06</td><td><a href="https://arxiv.org/pdf/2505.03174">Automated Data Curation Using GPS &amp; NLP to Generate Instruction-Action Pairs for Autonomous Vehicle Vision-Language Navigation Datasets</a> · <a href="./vln/摘要.md#p-2505.03174">摘要</a></td></tr>
<tr><td>2025.05.05</td><td><a href="https://arxiv.org/pdf/2505.02388">MetaScenes: Towards Automated Replica Creation for Real-world 3D Scans</a> · <a href="https://meta-scenes.github.io/">代码</a> · <a href="./vln/摘要.md#p-2505.02388">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-04">2025-04 · 6 篇</h2>

[展开本月摘要 · 6 篇](./vln/摘要.md#m-2025-04)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.04.30</td><td><a href="https://arxiv.org/pdf/2505.00743">DOPE: Dual Object Perception-Enhancement Network for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2505.00743">摘要</a></td></tr>
<tr><td>2025.04.30</td><td><a href="https://arxiv.org/pdf/2504.21432">UAV-VLN: End-to-End Vision Language guided Navigation for UAVs</a> · <a href="./vln/摘要.md#p-2504.21432">摘要</a></td></tr>
<tr><td>2025.04.27</td><td><a href="https://arxiv.org/pdf/2504.19266">OpenFusion++: An Open-vocabulary Real-time Scene Understanding System</a> · <a href="./vln/摘要.md#p-2504.19266">摘要</a></td></tr>
<tr><td>2025.04.24</td><td><a href="https://arxiv.org/pdf/2504.16516">Think Hierarchically, Act Dynamically: Hierarchical Multi-modal Fusion and Reasoning for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2504.16516">摘要</a></td></tr>
<tr><td>2025.04.15</td><td><a href="https://arxiv.org/pdf/2412.10137">Constraint-Aware Zero-Shot Vision-Language Navigation in Continuous Environments</a> · <a href="./vln/摘要.md#p-2412.10137">摘要</a></td></tr>
<tr><td>2025.04.07</td><td><a href="https://arxiv.org/pdf/2409.05552">Seeing is Believing? Enhancing Vision-Language Navigation using Visual Perturbations</a> · <a href="./vln/摘要.md#p-2409.05552">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-03">2025-03 · 12 篇</h2>

[展开本月摘要 · 12 篇](./vln/摘要.md#m-2025-03)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.03.31</td><td><a href="https://arxiv.org/pdf/2503.24065">COSMO: Combination of Selective Memorization for Low-cost Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2503.24065">摘要</a></td></tr>
<tr><td>2025.03.30</td><td><a href="https://arxiv.org/pdf/2503.23297">ReasonGrounder: LVLM-Guided Hierarchical Feature Splatting for Open-Vocabulary 3D Visual Grounding and Reasoning</a> · <a href="./vln/摘要.md#p-2503.23297">摘要</a></td></tr>
<tr><td>2025.03.22</td><td><a href="https://arxiv.org/pdf/2403.07376">NavCoT: Boosting LLM-Based Vision-and-Language Navigation via Learning Disentangled Reasoning</a> · <a href="https://github.com/expectorlin/NavCoT">代码</a> · <a href="./vln/摘要.md#p-2403.07376">摘要</a></td></tr>
<tr><td>2025.03.20</td><td><a href="https://arxiv.org/pdf/2503.16394">Do Visual Imaginations Improve Vision-and-Language Navigation Agents?</a> · <a href="./vln/摘要.md#p-2503.16394">摘要</a></td></tr>
<tr><td>2025.03.19</td><td><a href="https://arxiv.org/pdf/2412.09082">Towards Long-Horizon Vision-Language Navigation: Platform, Benchmark and Method</a> · <a href="./vln/摘要.md#p-2412.09082">摘要</a></td></tr>
<tr><td>2025.03.19</td><td><a href="https://arxiv.org/pdf/2412.08591">RoomTour3D: Geometry-Aware Video-Instruction Tuning for Embodied Navigation</a> · <a href="./vln/摘要.md#p-2412.08591">摘要</a></td></tr>
<tr><td>2025.03.18</td><td><a href="https://arxiv.org/pdf/2503.13966">FlexVLN: Flexible Adaptation for Diverse Vision-and-Language Navigation Tasks</a> · <a href="./vln/摘要.md#p-2503.13966">摘要</a></td></tr>
<tr><td>2025.03.17</td><td><a href="https://arxiv.org/pdf/1911.07308">Counterfactual Vision-and-Language Navigation via Adversarial Path Sampling</a> · <a href="./vln/摘要.md#p-1911.07308">摘要</a></td></tr>
<tr><td>2025.03.16</td><td><a href="https://arxiv.org/pdf/2411.16053">UnitedVLN: Generalizable Gaussian Splatting for Continuous Vision-Language Navigation</a> · <a href="./vln/摘要.md#p-2411.16053">摘要</a></td></tr>
<tr><td>2025.03.14</td><td><a href="https://arxiv.org/pdf/2503.11091">Aerial Vision-and-Language Navigation with Grid-based View Selection and Map Construction</a> · <a href="./vln/摘要.md#p-2503.11091">摘要</a></td></tr>
<tr><td>2025.03.13</td><td><a href="https://arxiv.org/pdf/2503.09938">PanoGen++: Domain-Adapted Text-Guided Panoramic Environment Generation for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2503.09938">摘要</a></td></tr>
<tr><td>2025.03.07</td><td><a href="https://arxiv.org/pdf/2502.11142">NavRAG: Generating User Demand Instructions for Embodied Navigation through Retrieval-Augmented LLM</a> · <a href="./vln/摘要.md#p-2502.11142">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-02">2025-02 · 4 篇</h2>

[展开本月摘要 · 4 篇](./vln/摘要.md#m-2025-02)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.02.28</td><td><a href="https://arxiv.org/pdf/2412.08467">Bootstrapping Language-Guided Navigation Learning with Self-Refining Data Flywheel</a> · <a href="./vln/摘要.md#p-2412.08467">摘要</a></td></tr>
<tr><td>2025.02.26</td><td><a href="https://arxiv.org/pdf/2502.19024">Ground-level Viewpoint Vision-and-Language Navigation in Continuous Environments</a> · <a href="./vln/摘要.md#p-2502.19024">摘要</a></td></tr>
<tr><td>2025.02.17</td><td><a href="https://arxiv.org/pdf/2412.04453">NaVILA: Legged Robot Vision-Language-Action Model for Navigation</a> · <a href="https://navila-bot.github.io/">代码</a> · <a href="./vln/摘要.md#p-2412.04453">摘要</a></td></tr>
<tr><td>2025.02.11</td><td><a href="https://arxiv.org/pdf/2409.18794">Open-Nav: Exploring Zero-Shot Vision-and-Language Navigation in Continuous Environment with Open-Source LLMs</a> · <a href="./vln/摘要.md#p-2409.18794">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-01">2025-01 · 3 篇</h2>

[展开本月摘要 · 3 篇](./vln/摘要.md#m-2025-01)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.01.29</td><td><a href="https://arxiv.org/pdf/2501.17403">General Scene Adaptation for Vision-and-Language Navigation</a> · <a href="./vln/摘要.md#p-2501.17403">摘要</a></td></tr>
<tr><td>2025.01.21</td><td><a href="https://arxiv.org/pdf/2408.11051">FLAME: Learning to Navigate with Multimodal LLM in Urban Environments</a> · <a href="./vln/摘要.md#p-2408.11051">摘要</a></td></tr>
<tr><td>2025.01.15</td><td><a href="https://arxiv.org/pdf/2403.10700">Mind the Error! Detection and Localization of Instruction Errors in Vision-and-Language Navigation</a> · <a href="https://intelligolabs.github.io/R2RIE-CE">代码</a> · <a href="./vln/摘要.md#p-2403.10700">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
