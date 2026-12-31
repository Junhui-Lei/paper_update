# 3D Grounding 与度量空间

[← 全部分组](../archive.md) · 共 **156** 篇

<details>
<summary><strong>展开本组摘要</strong> · 156 篇</summary>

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
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.19038">ArcheOne-3D: Grounding Any 3D Object in the Wild</a> · <a href="https://github.com/ArcheOne-AI/ArcheOne-3D">代码</a><p>论文针对现有MLLM以2D为中心、难以支撑3D空间智能的问题，提出ArcheOne-3D——首个3D原生的MLLM，可将图像与自然语言指令直接映射为结构化3D边界框实现指令引导的3D目标定位。<br>
◆ 方法核心是将MLLM范式从2D图像-语言理解扩展到指令引导的3D目标定位，直接输出3D包围盒，并可引入深度输入增强空间感知。<br>
◆ 提出了四类基于自然语言指令的3D定位任务，并兼顾标签与2D提示等常规任务，覆盖语义推理与空间理解。<br>
◆ 构建了大规模数据集，含85.8万图像与深度图、469万3D框和850万指令-响应对，平均每图5.47个框。<br>
◆ 在七种指令类型和四个定位基准上，ArcheOne-3D优于专用单目3D定位模型和空间理解模型，展现出强指令理解与空间定位能力。<br>
◆ 基于该模型构建的VLA在RoboTwin2.0上成功率提升4.2%，体现了其向下游任务迁移的潜力。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.14252">Follow the BEEP: Belief over Entities for Embodied Spatial Perception</a><p>论文提出BEEP，一种直接从RGB视图预测场景中实体状态分布的空间模型，解决具身空间感知中部分或完全不可见实体的度量估计问题。<br>
◆ 方法将场景状态建模为对实体的信念分布，根据查询指定物体、房间或相机集合，估计每个匹配实体的位置、尺寸和朝向等度量3D属性分布，即使实体仅部分可见或完全不可见。<br>
◆ 采用冻结的视觉语言模型智能体以该信念分布作为唯一接口进行空间推理和主动探索，分布扩散量化为估计不确定性，指导智能体何处查看及何时停止。<br>
◆ 模型仅用3D标注训练，在被动空间问答、无位姿RGB的3D定位、主动具身问答和目标导航等十三项基准中十二项领先。<br>
◆ 在新提出的BEEP-Bench及ReVSI、Multi3DRefer上分别超越最佳先前方法24.9、8.1和5.5个点。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17323">Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding</a> · <a href="https://insait-institute.github.io/EvidenceThinker/">代码</a><p>论文针对视频空间推理中模型仅靠最终答案监督、易利用训练分布偏差而忽视视觉证据的问题，提出“Thinking with Spatial Evidence”框架，通过显式监督任务驱动的3D证据定位与基于该证据的空间推理来学习空间问答。<br>
◆ 将空间问答分解为两阶段：先由视觉语言模型预测逐帧带方向的3D边界框作为任务驱动对象实例，再利用估计的相机位姿对齐融合到统一参考坐标系。<br>
◆ 第二阶段让视觉语言模型同时基于视频和预测的3D证据回答问题，实现证据定位与证据条件下的空间推理共享同一几何证据。<br>
◆ 证据定位采用结构化输出监督与多视角重投影目标相结合，强制跨视角几何一致性。<br>
◆ 问答阶段通过思维链监督将几何计算规则蒸馏进回答模型，并联合视频、问题和边界框生成回答。<br>
◆ 相比仅直接回答的基线，模型在ReVSI上提升13.1分，表明直接监督空间答案背后的3D证据能让模型不仅答对，还能识别并推理空间证据。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.06802">GRACE-VLA: Geometry-Guided Rapid and Adaptive Contact-Aware Execution for Flow-Matching Vision-Language-Action Models</a><p>论文针对流匹配VLA模型在3D定位、快速去噪与执行节拍上彼此割裂的问题，提出GRACE-VLA几何引导框架，以单一仅依赖观测的正运动学锚点统一实现接触精度提升与自适应执行地平线控制。<br>
◆ 方法核心是构建与自适应地平线上界对齐的观测级正运动学锚点，在冻结VLM下仅用3000步学习、无需深度编码器或流蒸馏，并以零初始化加性残差注入以锐化接触精度、稳定少步去噪。<br>
◆ 推理阶段引入亚毫秒级CPU HorizonRouterMLP，复用同一锚点与第1步欧拉草稿，在接触附近收缩地平线、在自由空间延长地平线。<br>
◆ 在π0.5 RoboMimic上五基线中综合排名第一且头部开销仅0.50ms，四随机种子Square成功率提升5.25个百分点。<br>
◆ 在ToolHang的1.25mm单侧间隙任务中，零样本LIBERO校准的HorizonRouterMLP较固定h=10稳定提升13.50个百分点，同时VLM调用减少超三分之一。<br>
◆ 在Clean LIBERO上π0.5达到5.52倍加速、211.1Hz摊销吞吐与98.25%成功率（LIBERO-Long达100%），单张RTX 4090即可运行。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2512.16561">N3D-VLM: Native 3D Grounding Enables Accurate Spatial Reasoning in Vision-Language Models</a> · <a href="https://n3d-vlm.github.io/">代码</a><p>针对多数多模态模型缺乏度量三维空间中显式物体级定位、难以理解三维场景空间关系与深度线索的问题，论文提出N3D-VLM统一框架，直接从RGB-D输入预测完整三维边界框并以其作为空间推理的显式中间表示。<br>
◆ 方法上不同于传统端到端图像到答案的模型，先在被指称物体的度量三维空间中完成定位，再基于自身预测的框进行推理，实现可解释的结构化空间理解。<br>
◆ 构建可扩展的数据构造流程，利用深度估计将大规模二维标注提升到三维空间，得到的数据集规模超过现有最大单图像三维检测数据集六倍以上。<br>
◆ 同时生成携带几何推导链式思维推理的空间问答数据，用于联合监督三维定位与空间推理两种能力。<br>
◆ 方法在多种单目深度估计器和含噪深度输入下保持稳健。<br>
◆ 实验表明该统一框架在所设评测协议下取得对比方法中最优的定位性能，并在三个空间推理基准上优于所评估的基线。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.11709">WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild</a><p>本文针对现有单目3D检测器仅支持类别名、点、框等简单直接提示、难以处理自然语言中隐式指代与多约束组合的问题，提出WorldGround3D任意提示单目3D定位系统，输入图像与自由形式语言查询即可识别全部目标并预测其度量3D框。<br>
◆ 开发WorldGround3D-Engine，将3D检测标注转化为带验证目标集的指代与推理查询，构建超100万查询的训练集WorldGround3D-1M。<br>
◆ 构建WorldGround3D-Bench，含1.7万条人工审核查询，覆盖外观、空间指代、意图与组合推理四类任务。<br>
◆ 训练基于VLM的WorldGround3D模型，可解析视觉与语言提示并并行解码完整目标集合。<br>
◆ 在WorldGround3D-Bench上取得领先结果，较最强基线提升14.3 ODS。<br>
◆ 泛化到常规3D检测：在Omni3D上与SOTA的WildDet3D持平，在WildDet3D-Bench及零样本迁移至Argoverse 2和ScanNet上均超越后者。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.02737">MEANDER: Diagnosing and Bridging the Motion-Geometry Gap in Vision-Language Models</a> · <a href="https://raphoo.github.io/MEANDER/">代码</a><p>本文针对视觉语言模型在跨视角3D运动轨迹推理中依赖2D图像线索与外观捷径的“运动-几何鸿沟”问题，提出MEANDER渲染管线与MapMaker几何前端方法。<br>
◆ 构建MEANDER管线，同步渲染第三人称、自我中心与移动相机下的人类轨迹，生成12K问答基准MEANDER-bench和120K标注视频MEANDER-data，覆盖外观、新视角、域、自我-他人视角与渲染五类偏移。<br>
◆ 评测19个开源与闭源VLM发现明显分化：前沿模型在外观偏移下准确率超97%，但在相机与自我-他人视角变化下骤降，开源模型（4B-30B）跌至或低于随机水平，且所有模型偏好屏幕空间而非自我中心描述。<br>
◆ 提出MapMaker模块化前端，结合几何视觉工具与两个轻量探针，将地平面、图像平面或相机自我运动重建为结构化文本地图。<br>
◆ 零样本接入9个冻结VLM后，MEANDER平均准确率提升6.8个百分点，六个外部运动、导航与驾驶基准平均提升5.8个百分点。<br>
◆ LoRA微调在零样本地图基础上再提升MEANDER准确率6.8至12.7个百分点，数据与权重将公开。</p></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09691">Despa: Resolving Spatial Collapse in VLMs via Depth-Grounded Geometry</a><p>本文针对视觉语言模型因2D投影歧义与2D位置偏置导致的空间坍缩问题，提出深度 grounded 的空间VLM方法Despa。<br>
◆ 核心创新是注入深度几何信息，设计了几何位置嵌入GPE与深度感知旋转位置嵌入DoPE两种机制。<br>
◆ 构建了SpaDataset（170万QA对）与SpaBench（2051个QA），覆盖三个难度等级和十个子任务，是目前最大的细粒度度量空间推理训练语料与评测套件。<br>
◆ 微调后的Despa-4B在SpaBench上比Qwen3-VL-235B-A22B高27.9%、比GPT-5.2高31.1%，全面超越通用、闭源与专用VLM。<br>
◆ 模型可泛化到MSMU（66.3%）、RefSpatial-U（42.4%）和多帧VSI-Bench（66.0%），并能稳定提升LLaVA-1.5、Qwen2.5-VL与Qwen3-VL等骨干。<br>
◆ 仅用4B规模模型即达成上述性能，验证了深度几何注入对解决空间坍缩的有效性与可扩展性。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03339">QGround: Condition-Wise Evidence Aggregation for 3D Grounding with 2D VLMs</a> · <a href="https://github.com/fereenwong/QGround">代码</a><p>论文针对2D视觉语言模型用于3D定位时如何将图像级证据转化为3D物体决策的决策建模问题，提出以条件化证据聚合重构该任务，并给出免训练的QGround实现。<br>
◆ 方法原则一：使用以物体为中心的自然图像而非渲染的候选图像作为视觉输入。<br>
◆ 方法原则二：将指代表达逐条件读取（类别、属性、关系线索），而非作为整体查询处理。<br>
◆ 方法原则三：以模型偏好而非硬性匹配输出作为定位证据，增强候选消歧能力。<br>
◆ 在ScanRefer和Nr3D数据集上实验表明定位性能提升，分析显示候选消歧更强、决策更可解释。<br>
◆ 提供开源代码，支持免训练部署。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.36849">SpatialToM: Modeling Multi-Agent Theory of Mind for Embodied Spatial Intelligence</a><p>本文提出SpatialToM，一个面向具身空间心理理论的多智能体基准，要求智能体从他人空间视角、观察历史和目标导向动作中重建其心理状态。<br>
◆ 首次将空间智能从自我中心感知拓展到主体间心理状态建模，系统评测多智能体空间心智理论。<br>
◆ 构建L0感知、L1认知、L2行动三层级共14类任务，覆盖视角可见性、知识信念归因与多智能体协调。<br>
◆ 在VirtualHome中基于不同智能体的感知、认知和行动经验生成1172个问题，强调经验差异与信息不对称。<br>
对先进视觉语言模型的评测显示，显式记忆和更密集观察仅在空间定位与知识归因上带来选择性收益，模型仍易出现感知错误和信念重建失败。<br>
提供真实物理记录后准确率从61.1%升至87.1%，但模型仍在信念不确定性、时空推理和协作行动上明显不足，揭示了“感知世界”与“理解他者心智”之间的关键差距。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02382">Resolving Set-Valued 3D Visual Grounding in 2D with One Vision-Language Model Call</a> · <a href="https://github.com/yathAg/set-valued-3dvg">代码</a><p>论文针对无名称3D视觉定位中的集合值定位问题，提出用单次视觉语言模型调用在2D空间完成解析而无需3D学习的方法。<br>
◆ 框架通过一次LoRA适配的视觉语言模型调用输出结构化定位记录，包含自由文本物体名称、选择模式（单个实例、若干特定实例或某类全部实例）及标识目标实例的图像点。<br>
◆ 模型仅从3D标注派生的图像空间目标学习，不使用3D损失也不访问场景类别列表，实现零3D监督的2D解析。<br>
◆ 冻结的视频分割模型SAM3跨视角跟踪命名物体，固定多视角几何将掩码提升到场景网格，由预测的模式和点确定最终实例集合。<br>
◆ 在SURPRISE3D上取得36.85 A25、22.85 A50和23.80 mIoU，三项指标均为已报告最高，A25超出最佳已发表结果12.87点，并比使用相同两个模型的端到端基线高7.98 A25点。<br>
◆  oracle分析表明2D分割是主要剩余瓶颈，上游预测和掩码正确时固定3D阶段几乎能恢复所有目标。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34862">BOP-Refer: Benchmark for Monocular 3D and 2D Object Grounding</a><p>本文提出BOP-Refer，这是首个面向日常与工业物体的单目3D和2D物体定位基准，数据来自9个BOP数据集。<br>
◆ 构建跨9个BOP数据集的统一评测基准，覆盖日常和工业物体，并配以VLM生成、人工验证的指代表达。<br>
◆ 利用物体3D模型和6DoF位姿标注推导出准确的3D与2D边界框真值，支持单目3D和2D grounding评估。<br>
◆ 系统评测Gemini、GPT、Claude、Qwen、Gemma等17个前沿VLM，揭示当前模型在3D定位上的明显短板。<br>
实验显示最佳模型Gemini 4 Carbon在2D达到72.6% AP_IoU2D，但3D仅12.4% AP_IoU3D，即使3D IoU阈值更宽松。<br>
误差分析表明预测3D框通常在图像中居中于目标，但深度偏差常超过物体尺寸，说明度量尺度估计及可靠物体尺寸先验是当前主要误差来源。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33991">QK-Bench: Benchmarking Quantitative Kinematic Understanding for Dynamic Spatial Intelligence</a><p>本文针对多模态大模型在动态空间理解中能识别运动方向却无法准确判断运动量级、速率、参考系依赖和未来空间演化的问题，提出定量运动学基准QK-Bench进行系统评测。<br>
◆ 构建包含379个视频、2341道多选题和17项任务的基准，覆盖以物体为中心的运动学、相机自运动运动学和多物体运动学关系三大类。<br>
◆ 利用隐藏几何与时间信号支持轨迹构建与筛选，并通过固定运动学规则将物理量映射为可验证答案，同时以轨迹和问题校验确保目标可靠性与采样帧的充分视觉支撑。<br>
◆ 所有模型统一采用单目RGB输入进行评测。<br>
◆ 实验显示当前模型存在显著局限：最强模型总体准确率仅41.2%，且空间类多模态大模型并未表现出一致优势。<br>
◆ 结果表明当前空间智能进展尚不能可靠迁移到定量运动学理解，这对避障、轨迹跟踪和反应式抓取等依赖运动量级与时序的应用具有警示意义。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2610.14679">HumanPhys: A Human-Centric Physical-World Perception Benchmark for Real-World Visual Reasoning</a><p>本文提出HumanPhys，一个以人为中心的真实世界物理感知基准及同管线生成的训练语料。它系统探测空间状态、运动学、眨眼事件、形变、光照和相机姿态六个维度，问题涵盖深度、人际距离、注视角、位移、速度、朝向步态轨迹、眨眼次数、接触形变强度及光照与相机自运动。所有标签均由传感器标定、源元数据或渲染器状态程序化生成，而非人工标注或基于基准帧的估计器。<br>
◆ 首次构建联合监督上述六类人类中心物理量的MLLM基准与训练语料，填补现有基准仅部分覆盖的空白。<br>
◆ 通过直接元数据或渲染器状态获得物理接地标签，避免标注偏差并支持可扩展生成。<br>
◆ 全面评测开源与闭源MLLM，发现六个能力维度仍具挑战且仅部分可分离，为多模态物理感知研究提供新基准。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.33143">ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification</a><p>论文提出ROAM-Bench，在机器人运动与碰撞约束下评估具身主动空间智能。<br>
◆创新在于用仿真状态与回合记录进行独立检查，将结果正确性与任务要求完成度解耦，并强化几何、覆盖和放置验证。<br>
◆构建了含250个手工验证任务、11类任务、5组任务和27个室内环境的基准，覆盖物体与房间搜索、计数、几何判断、方向推理和重定位。<br>
◆通过人类评测达到84%严格任务成功率且所有正确结果均满足检查，验证了评测协议的有效性。<br>
◆在七个前沿视觉语言模型上揭示两类互补失败模式：结果正确但要求未满足，以及虽通过更强检查却结果错误。<br>
◆利用oracle输入诊断表明更完整的目标观察与校准反馈能改善最终空间判断。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32218">PoseVLN: Learning Geometric State Evolution for Vision-Language Navigation</a><p>论文针对现有VLN方法将长时记忆、状态推理与未来预测分开建模、导致导航状态跨时间演化联系不足的问题，提出PoseVLN，以相机位姿作为连接过去、现在与未来状态的几何表示，联合学习导航决策与几何状态演化。<br>
◆ 将视觉记忆与当前观测统一组织在回合相对坐标系中，使历史感知与当前空间状态处于同一几何框架。<br>
◆ 联合预测未来K步导航动作与同一时间跨度内的局部ΔPose，实现动作与位姿变化的协同建模。<br>
◆ 将预测的ΔPose与当前轨迹级位姿复合得到未来位姿状态，并在导航过程中递归传播，形成从历史记忆到未来运动的连续几何状态演化。<br>
◆ 仅依赖单目RGB观测，在R2R-CE和RxR-CE Val-Unseen划分上分别比最强基线提升2.6和2.9个百分点的成功率。<br>
◆ 实验验证了显式建模几何状态演化的有效性，表明位姿感知的几何表示能够有效桥接VLN中的跨时间状态理解与决策。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2610.18356">Urbex: Agentic Spatial Grounding for City-Scale 3D Scenes</a><p>针对城市级3D grounding因依赖预计算实例提案而效率低下的问题，论文提出Urbex，一种将grounding转化为主动空间搜索的智能体视觉语言框架。<br>
◆ 将城市级3D场景表示为交互式多视图环境，允许VLM智能体查询地标、放大局部区域、渲染斜视角并提交grounded边界框。<br>
◆ 在CityRefer上用强化学习优化该工具使用策略，采用平滑定位奖励和轻量塑造奖励以实现高效探索。<br>
◆ 实验在CityRefer上取得最佳Hit@1和IoU，支持无需真值框的候选无关grounding。<br>
◆ 相比最强的城市级排序基线，Urbex运行速度显著更快。<br>
◆ 在STPLS3D-Refer上的零样本结果表明跨场景鲁棒性有所提升。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2606.31148">PruneGround: Plug-and-play Spatial Pruning for 3D Visual Grounding</a> · <a href="https://github.com/leduckhai/PruneGround">代码</a><p>本文针对3D视觉定位中全场景推理导致预测歧义和计算开销大的问题，提出即插即用框架PruneGround，通过语言引导的空间剪枝缩小搜索范围。<br>
◆ 提出语言引导空间剪枝LGSP，利用冻结视觉语言模型识别与语言相关区域，减少空间计算并将定位候选限制在更小搜索空间。<br>
◆ 提出多视角条件描述重构MCDR，将复杂表达分解为简化的目标-锚点关系，并通过多视角推理补充缺失空间线索。<br>
◆ 提出LLM-Grounder，将检测预训练的空间大语言模型改造为语言条件定位模型，在剪枝区域内对齐点云与语言表示。<br>
◆ 在三个主流点云基准上取得最先进结果，在ScanRefer全部三个设置及Nr3D/Sr3D十个设置中的九个上领先。<br>
◆ 代码与模型已公开，框架具有即插即用特性，可有效提升杂乱环境下的定位准确性与计算效率。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2604.00528">Think, Act, Build: An Agentic Framework with Vision Language Models for Zero-Shot 3D Visual Grounding</a><p>本文针对现有零样本3D视觉定位方法依赖预处理点云、将定位退化为候选匹配的静态流程问题，提出TAB动态智能体框架，将任务重构为直接在原始RGB-D流上运行的生成式2D到3D重建范式。<br>
◆ 核心思路是解耦任务：用2D视觉语言模型解析复杂空间语义，用确定性多视图几何实例化3D结构。<br>
◆ 视觉语言模型智能体在专门3D-VG技能引导下动态调用视觉工具，跨2D帧跟踪并重建目标。<br>
◆ 提出语义锚定几何扩展机制，先在参考视频片段中锚定目标，再用多视图几何将空间位置传播到未观测帧，克服语义跟踪导致的覆盖不足。<br>
◆ 通过相机参数聚合多视图特征直接构建目标3D表示，实现2D视觉线索到3D坐标的映射。<br>
◆ 发现并人工修正了现有基准中的参考歧义和类别错误等问题，在ScanRefer和Nr3D上仅用开源模型即显著超越先前零样本方法，甚至超过全监督基线。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.27915">StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning</a><p>本文提出StereoVLM，首个几何感知双目视觉语言模型，面向标定双目观测下的度量3D空间推理。<br>
◆ 设计从跨视图对应与视差估计到标定条件度量深度感知、再到语义空间推理的分层学习范式，使模型直接学习可迁移的3D表征。<br>
◆ 发现视差监督在未见环境中的泛化显著优于直接双目深度监督，为几何监督选择提供依据。<br>
◆ 构建Stereo3D-Bench三级基准，覆盖点级几何到物体级空间推理，StereoVLM-8B取得95.17%深度δ1和66.98物体级均分。<br>
◆ 干预实验证明性能提升依赖有效跨视图几何而非额外视觉token或语义先验，且分层几何监督在五个空间基准平均提升3.54分、RoboCasa操作成功率提升4.3个百分点。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.26994">SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction</a><p>SceneRuler针对视频定量物理推理中端到端模型缺乏显式度量尺度与物理一致性、错误不可检查的问题，提出通过最小充分重建恢复可测量物理场景并以该场景为证据回答问题。<br>
◆ 核心原则是最小充分重建：针对每个问题只构建足以测量所问量的最小场景，并以测量结果而非假设来检验充分性。<br>
◆ 场景以程序形式表达，由视觉语言模型写出结构、将量值留给测量，物理引导拟合依据运动定律测量这些量值，使重力本身可锚定度量尺度。<br>
◆ 方法将每个参数及所问量的读出标记为已确定或未确定，读出为空时说明场景未固定该量，最终答案始终由以场景为证据的模型给出。<br>
◆ 在QuantiPhy验证集上最终答案平均相对准确率达0.709，显著优于最强基线的0.624；在158个问题中重建确定了47个所问量，这些问题上最终答案准确率达0.781。<br>
◆ 因所有中间量均显式呈现，每个答案都可追溯至其背后的物体、尺度与运动，并已应用于自行采集的27个无真值野外视频。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25925">SpatialMem: Building Quantitative Spatial Reasoning Agents with Hierarchical Memory</a><p>本文针对视觉语言模型在定量空间推理中能力不足、现有工具调用流程僵化的问题，提出记忆框架SpatialMem，使VLM智能体能够积累工具使用经验并据此编排视觉专家完成空间推理任务。<br>
◆ 构建双层记忆结构，任务记忆捕捉工具编排流程，场景记忆捕捉工具选择策略。<br>
◆ 引入双状态轨迹优化过程，保留成功的工具使用经验并对次优轨迹进行修正。<br>
◆ 提出MetricBench基准，覆盖室内外场景和三类定量空间推理任务，弥补现有基准质量与覆盖不足。<br>
◆ 在MetricBench、Q-Spatial和SpatialRGPT-Bench上均取得最优结果，MetricBench上超越最佳VLM基线32%。<br>
◆ 记忆设计相较无记忆智能体在MetricBench上带来9.1%的绝对提升。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25722">DACA: Dual-Anchor Collaborative Agent for Zero-Shot 3D Visual Grounding</a> · <a href="https://github.com/liujia99/DACA">代码</a><p>论文针对现有零样本3D视觉定位代理采用单向流水线式工具调用、语义理解与几何重建分离导致误差累积且无法自主恢复的问题，提出双锚点协同代理DACA，将3D-VG重新解释为语义-几何双锚点协同推理范式。<br>
◆ 语义锚点工具持有目标视觉语义特征，通过光流与VLM局部验证实现高效目标跟踪。<br>
◆ 几何锚点工具持有目标3D空间几何特征，通过体素化与多关键点投影进行全局空间推理。<br>
◆ 两个组件通过标准化工具调用协议双向交换信息，自主决定下一步感知-动作，形成闭环优化。<br>
◆ 在ScanRefer和Nr3D基准上，零样本DACA分别取得73.6%的Acc@0.25和70.4%的总体准确率，远超最新零样本3D-VG方法。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24795">Ultimate3D: Teaching Multimodal LLMs 3D Camera-Object Relations by Large-Scale Visual Instruction Data</a><p>论文针对多模态大模型难以准确捕捉相机与物体关系（物体朝向、相机视角、镜头类型）的问题，提出基于3D资产合成生成大规模3D视觉指令数据的框架。<br>
◆ 构建合成生成流水线，以3D资产为输入，结合渲染与扩散图像生成模型，生成保留精确相机-物体关系的高逼真图像。<br>
◆ 利用大语言模型生成文本提示，用于引导视觉指令微调并控制图像生成过程。<br>
◆ 构建Ultimate3D数据集，包含24万条带精确相机-物体标注的VQA数据及对应基准。<br>
◆ 在该数据集上微调的MLLM在相机-物体关系识别任务上平均准确率提升29.7%，大幅超越商业模型。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2609.19911">CitySTAR: Structured and Topology-Aware Reasoning for Open-Vocabulary Urban 3D Grounding</a><p>论文将城市级开放词汇3D定位重构为结构化约束推理问题，提出免训练的CitySTAR框架，通过跨模态约束将自然语言意图与十亿级城市点云中的语义和几何结构相连接。<br>
◆ 将原始十亿级城市点云提升为开放词汇3D实例的可查询场景图，并借助CodeLLM驱动工具为节点属性和3D空间关系提供多模态证据。<br>
◆ 采用成对超图建模目标与上下文拓扑，并通过双向拓扑验证实现结构消歧。<br>
◆ 提出反射式跨模态定位模块，融合拓扑一致性与以候选为中心的2D视觉证据，在度量感知的3D上下文图上做出决策。<br>
◆ 构建增强基准CitySTAR-3D，提升语义覆盖、实例完整性、边界框保真度与空间关系复杂度。<br>
◆ 实验表明CitySTAR在开放世界城市3D定位上持续提升，同时保持较强的可解释性与泛化能力。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06007">MotoVerse: A Benchmark for Predictive Perception of Motorized Two-Wheelers in Dense Unstructured Traffic</a> · <a href="https://github.com/VarunIIITH/MotoVerse">代码</a><p>论文针对全球南方密集非结构化交通中机动两轮车（MTW）在预测感知研究中被忽视的问题，提出MotoVerse基准，从骑手第一视角构建含949段机动片段和超3.1万个周围交通参与者（含超1.6万辆MTW）轨迹标注的数据集。<br>
◆ 设计两个互补任务：骑手自身机动预判（ERMA）与周围交通参与者轨迹预测（TATP），并提供涵盖动态自车运动、弱交通结构和语境遮挡的MTW专属挑战分类体系以支持挑战感知评估。<br>
◆ 系统评测传统预测模型、通用视觉语言模型、驾驶专用视觉语言模型及视觉-语言-动作模型，揭示视频骨干网络在前五分之一机动片段即接近全观测精度，而零样本视觉语言模型需观测大部分片段。<br>
◆ 发现零样本视觉语言模型（无论通用还是驾驶专用）在两个任务上均接近简单基线，初步LoRA微调可显著提升机动预判但轨迹预测仍落后于传统模型。<br>
◆ 揭示骑手自身运动决定预测难度：所有模型（含静态基线）在左转时误差最高，且在动态自车运动下误差上升，为智能两轮车预测AI提供高挑战性公开基准。</p></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.01084">QVR3D: Query-Guided Visual Reasoning for Training-Free 3D Grounding</a> · <a href="https://github.com/jwliao1209/QVR3D">代码</a><p>本文针对免训练3D视觉定位中现有方法依赖场景变换或场景级帧选择、易在查询无关区域浪费视觉容量的问题，提出查询引导的视觉推理框架QVR3D，基于RGB-D观测并利用现成基础模型实现定位。<br>
◆ 核心洞察是有效定位应优先选择能为查询提供证据的观测，而非均匀表示整个场景。<br>
◆ 提出查询引导最大覆盖（QGMC）模块，选择互补且与查询相关的视角，提升帧利用效率。<br>
◆ 提出定位概率估计（GPE）模块，综合实例置信度、属性一致性和关系一致性进行推理。<br>
◆ 框架无需任务特定适配，同时支持单目标和多目标3D定位。<br>
◆ 在ScanRefer和Nr3D上取得最先进零样本性能，QGMC还在多个3D视觉语言任务中提升帧效率。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2601.13401">SQuID: A Benchmark for Quantitative Spatial Reasoning on Satellite Imagery</a><p>论文针对视觉语言模型能流利描述卫星图像却难以完成计数建筑、测量森林面积和计算距离等定量空间推理的问题，提出SQuID基准及配套训练数据和模块化基线方法。<br>
◆ SQuID包含来自四个数据源、587张图像（0.3至1.0米地面采样距离）的2000道问题，覆盖三个难度层级的24种题型，答案由精选分割掩膜或人工共识计算，并按人工标注确定的容差范围评分。<br>
◆ 基准同时发布答案背后的参考掩膜以支持模块化系统评估，并提供基于不相交图像的75687对训练问答（SQuID-Train）。<br>
◆ 在15个评估系统中，最佳零样本端到端VLM仅达28.1%，遥感专用VLM得分更低；作者提出的QASR让LLM编写程序分割图像并用几何算子测量掩膜，达到42.0%。<br>
◆ 在1950道掩膜衍生问题上，QASR改用参考掩膜替代预测掩膜后准确率从42.2%升至82.6%，表明分割是其主要误差来源；Qwen2.5-VL-7B经SQuID-Train微调后从16.1%提升至40.7%。<br>
◆ 多条件问题（Tier 3）在所有设置下都最难，QASR使用参考掩膜时为62.0%，微调后仅13.2%，说明学习度量空间推理的端到端模型仍有很大提升空间。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2606.22617">OmniSpace: Efficient Geometry Awareness for Autonomous Vehicles MLLMs</a><p>本文针对自动驾驶多模态大模型缺乏空间几何感知、现有方法依赖推理时3D辅助模型导致流程复杂和级联失败风险的问题，提出即插即用的OmniSpace范式，仅从纯2D观测实现几何感知空间推理。<br>
◆ 核心发现：当前MLLM的瓶颈在于跨视角对应关系弱和深度估计能力不足。<br>
◆ 方法创新一：设计Camera Pose Injector注入相机位姿信息，增强视角间几何关联。<br>
◆ 方法创新二：提出Multi-view Epipolar Attention模块，显式建模多视角对极几何约束。<br>
◆ 方法创新三：引入3D Geometric Distillation目标，将几何知识蒸馏到模型中，联合缓解上述两大局限。<br>
◆ 实验表现：在nuScenes、Bench2Drive规划基准及nuInstruct风险检测、Omnidrive语言任务和DriveBench泛化评测上均超越现有方法。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29716">Reconstruction-Augmented Visuomotor Pre-Training of 3D-Grounded Bimanual Dexterity from RGB-Only Human Videos</a><p>SpatialDex提出从仅RGB人类视频中进行重建增强的视觉运动预训练，以学习具备3D空间 grounding 的双臂灵巧操作。其核心是在学习人类行为的同时学习其空间上下文，先从视频重建场景几何并估计手部运动，再用手尺寸先验在共享视频级尺度上对齐。<br>
◆ 将重建几何同时作为策略输入和预测目标，使策略在预训练中显式学习空间结构。<br>
◆ 通过门控残差融合把预训练视觉语言模型的token网格 grounding 到重建几何中。<br>
◆ 以双腕预测轨迹为条件生成手指运动，并联合预测未来场景几何与腕/指动作。<br>
在100万人类视频片段上预训练、少量机器人演示微调后，该方法在九个仿真双臂灵巧任务上比SOTA高16.5分、六个真实任务高38.3分，且重建几何预训练比仅手运动预训练高14.2分。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2606.19340">ZeroDex: Zero-Shot Long-Horizon Dexterous Manipulation via Multi-View 3D-Grounded VLM Reasoning</a><p>ZeroDex面向零样本长时程灵巧操作，提出将语言指令通过标定多视角RGB图像落地为可执行三维任务规划的框架，核心是用多视角融合把VLM的二维定位能力提升到操作所需的度量三维量。<br>
◆ 将VLM在2D中的grounding能力通过多视角融合提升至3D，输出接触点、放置目标和工具运动锚点等度量三维量，而非图像空间关键点。<br>
◆ 执行由三维grounding驱动而非学习策略，因此保留VLM的开放世界泛化能力，无需采集示范或针对特定任务与本体做后训练。<br>
◆ VLM将复杂指令分解为原子任务序列，由小型可复用原语库执行，涵盖抓放与工具使用；工具使用通过检索对象中心的原子动作并对齐存储的6D工具轨迹到grounded关键点。<br>
◆ 灵巧执行时将提升的抓取关键点扩展为任务条件化的抓取可供性区域，并用臂手运动生成器产生可行的抓取-运动对。<br>
◆ 真实世界实验中三维grounding精度和任务成功率均优于单视角RGB-D的零样本视觉提示与约束基线，且无示范系统超过用100条任务示范微调的VLA策略。<br>
◆ 进一步展示长时程操作中通过执行验证与重规划从中间失败恢复，并泛化到新场景中的未见物体与工具使用任务。</p></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2610.24676">From Views to Worlds: Active Exploration over 3D Worlds for Vision-Language Models</a> · <a href="https://fangzhou2000.github.io/projects/v2w">代码</a><p>论文针对视觉语言模型受限于被动视角中心感知、难以进行3D空间推理的问题，提出主动探索框架View-to-World（V2W），使模型能从多视角图像出发主动探索3D世界。<br>
◆ 方法首先根据多视角图像重建包含几何、相机位姿和语言接地语义的显式3D世界，并通过视觉与语言接口呈现给VLM。<br>
◆ VLM通过多轮交互从构建的3D世界中迭代获取超越2D图像的空间证据，实现主动的世界中心空间推理。<br>
◆ 该框架可免训练集成到现有VLM中，并可通过强化学习优化探索策略进一步提升性能。<br>
◆ 在空间心理建模基准上的实验表明，V2W在免训练设置下显著提升VLM基线，学习探索策略后达到最先进性能，凸显主动探索对空间智能的重要性。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20312">Reflect After Failure: Brain-Inspired Self-Evolving Agents for Embodied Spatial Intelligence</a><p>本文针对具身空间任务中执行失败难以归因、简单积累交互经验反而强化无效策略的问题，提出受大脑启发的自进化智能体HiMeco。<br>
◆ 受元认知监控和海马记忆巩固启发，通过海马-元认知反思机制诊断感知-探索-规划（PEP）环节的失败原因。<br>
◆ 对比多次执行尝试，提炼可复用的策略与避错指导，避免重复犯错。<br>
◆ 将交互程序抽象为参数化技能，借助证据契约和执行验证决定技能的保留与复用。<br>
◆ 策略与技能指导后续交互，记忆仅在轮次之间更新，模型参数保持冻结。<br>
◆ 在ESI-Bench上取得最先进性能，并在不进化的情况下使EmbSpatial-Bench准确率提升3.94个百分点。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2607.02417">LIME: Learning Intent-aware Camera Motion from Egocentric Video</a><p>本文提出视觉语言条件相机运动生成任务，并设计了LIME模型，从第一人称视频中学习意图感知的相机运动。<br>
◆ 将相机运动建模为一等动作，给定当前RGB观测和自然语言意图，预测下一观测的相对目标相机位姿。<br>
◆ 通过事后标注从第一人称视频挖掘多意图相机运动监督，为每个相对SE(3)目标位姿配对合理意图与观测增益描述。<br>
◆ 模型结合自回归观测增益输出与连续流匹配位姿头，联合预测下一视图应揭示的内容并表征多假设目标视图。<br>
◆ 在视角预测实验和下游机器人任务中验证，LIME能从被动第一人称视频学习意图条件相机运动。<br>
◆ 将普通人录制视频转化为可复用的主动感知原语监督，支持通用视角选择、操作、具身问答和中距离导航。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16945">UniMetric: Universal Metric Scale Recovery for Visual Geometry Foundation Models</a><p>UniMetric针对视觉几何基础模型重建缺乏可靠度量尺度的问题，提出利用常见物体尺寸先验联合约束共享尺度的免训练通用尺度恢复框架。<br>
◆ 方法上通过视觉语言模型获取物体高度区间，并沿估计支撑面法线测量重建物体高度，将语义先验转化为尺度区间。<br>
◆ 采用凸目标函数全局协调各尺度区间，在区间重叠时得到联合可行尺度，否则给出唯一折中解，并将序列级尺度统一应用于点云和相机平移。<br>
◆ 实验证明结合多观测可提升尺度精度，且物体相对高度精确时效果更佳。<br>
◆ 提出MetricBench基准，涵盖十二个具身、驾驶和路侧子集，以传感器真值评估无真值对齐下的度量精度。<br>
◆ 在九个几何基础模型上，平均深度Abs Rel、重建Chamfer距离和轨迹误差分别降低54.2%、83.8%和65.6%，所有模型在三项任务上均获提升。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13849">HorizonNav: Geometry-Guided Video Diffusion for Anticipatory 3D Robot Navigation</a><p>HorizonNav 提出一种面向预见性机器人导航的视频扩散框架，可将单张RGB图像和文本提示转化为几何对齐的合理周边3D空间表示。<br>
◆ 用视觉语言模型理解场景并生成结构化提示，驱动视频扩散生成未来观测，形成从语言目标到预想环境的闭环。<br>
◆ 设计几何引导深度对齐，联合ORB-SLAM3相机位姿与三角化视觉地标约束多视角稠密深度，解决仅靠视频时序一致无法消除的几何不一致。<br>
◆ 构建视频生成、单目SLAM、稠密深度和三角化地标融合的完整导航管线，在无激光雷达下仍能获得可规划3D重建。<br>
◆ 在19场景中，规划可行场景从P20的13/19提升到P81的15/19，RRT成功从62/90提升到75/90。<br>
◆ 走廊研究显示6/25生成相机轨迹违反碰撞约束，RRT在5/6情况下恢复可行方案；15个走廊重建平均误差约0.30米，并主动暴露失败模式。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07982">M3SunAgent: Monocular 3D Spatial Understanding Agent for Metric Depth Estimation and 3D Visual Grounding</a><p>本文针对单目3D空间理解中度量深度估计与3D视觉定位任务分离、空间信息获取不灵活不对齐的问题，提出统一智能体M3SunAgent，以LLM作为任务规划器进行空间视觉编程并协调工具调用。<br>
◆ 方法核心是用LLM灵活生成结构化程序并调度检测、深度估计、VLM、反投影和维度提升等工具，实现两类互补任务的统一处理。<br>
◆ 针对实例级度量深度估计，智能体调用目标检测工具定位目标，在选定点估计深度并聚合为实例级深度预测。<br>
◆ 针对单目3D视觉定位，智能体用VLM工具定位目标并输出基础空间属性，再结合反投影与维度提升工具预测3D边界框。<br>
◆ 构建了包含2,910个样本的M3Sun Instance（M3SI）评测基准，用于两类任务的评估。<br>
◆ 实验中实例级深度估计取得对比模型最佳性能，52.61%的预测实例深度误差低于0.25；3D视觉定位达到41.73%的3D mIoU，超过SOTA模型MonoVLM 3.62%。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.04139">From Sight to Foresight: Predictive Spatial Reasoning in Vision-Language Models</a><p>论文针对现有视觉语言模型和空间推理基准主要关注已观测场景、缺乏对未来空间状态预测能力的问题，提出SpatialMind——一个具备度量尺度空间推理与未来预测能力的视觉语言模型。<br>
◆ 方法核心是度量深度适配器，将空间推理锚定到真实世界尺度，并设计渐进式状态链，以当前空间状态和观测到的动态作为未来预测的基础。<br>
◆ 模型在给定视频前缀后，可预测已观测帧和未观测未来帧中的距离、运动方向与空间关系。<br>
◆ 构建可扩展数据引擎，将实体描述锚定到度量几何以生成问答对和状态监督，并据此建立SpatialMind-30K数据集与SpatialMind-2K基准，覆盖驾驶与日常第一人称场景。<br>
◆ 基准涵盖三个层级共八项任务：当前状态理解、观测动态理解和未来预测。<br>
◆ 实验表明SpatialMind在本基准上显著优于通用模型和空间专用模型，同时在VSI-Bench、OSI-Bench和VLM4D上取得有竞争力的零样本表现。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02021">Task-Adaptive Grounded 3D-Programmers Using 2D VLMs</a><p>本文针对2D视觉语言模型3D理解能力受限于数据规模与推理能力的问题，提出不直接扩展模型到3D，而是通过3D grounding和迭代反馈让2D VLM可靠地操作3D场景。<br>
◆ 提出Canonical Coordinate Framing（CCF），作为统一视觉表示将输入输出锚定到共享欧氏坐标系，解决轴歧义、度量尺度不一致和浮动引用等3D grounding常见问题。<br>
◆ 提出Task-Adaptive Feedback（TAF），以任务自适应的动态反馈闭合推理循环，使2D VLM能在其原生视觉上下文中执行多样化的开放词汇任务。<br>
◆ 基于CCF与TAF构建3D-Prog框架，联合利用二者与强大VLM，无需任何重训练即可完成对象级和场景级的开放词汇3D理解、操作与生成。<br>
◆ 实验表明CCF与TAF联合使用可将2D VLM转化为几何感知的3D程序员，在多种3D任务上取得一致、可解释且高质量的结果。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2612.08017">EgoRecall: 3D Visual Grounding from Streaming Egocentric Observations</a><p>论文提出流式自我中心3D视觉定位任务，并构建首个基准EgoRecall以解决仅凭查询时刻部分观测历史解析指称表达的问题。<br>
◆ 任务定义要求智能体利用查询时可得的局部观测历史而非完整场景表示进行3D视觉定位，查询可依赖对象被遇到的时间、方式及空间关系。<br>
◆ 构建包含225万条带时间戳查询的基准，通过组合式DSL生成，涵盖观测历史、自我中心关系与异中心结构，查询可指向当前可见或先前观测对象，需持久场景记忆。<br>
◆ 评估VLM、3D和基于记忆的方法，采用分离感知与定位的协议，最强系统仅达14.1 F1，表明任务极具挑战性。<br>
◆ 实验表明建模观测历史和相机相对关系可提升性能，但不再可见的目标仍尤其困难。<br>
◆ 将开源代码和数据集。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38755">Agentic Relative Camera Pose Estimation via Learned Ranking and Verification</a><p>论文针对多样场景下单一相机位姿估计器难以最优的问题，提出PoseAgent智能体框架，通过可学习的排序与验证动态编排多个位姿估计器。<br>
◆ 核心观察：不同估计器在宽基线、弱纹理、外观变化和遮挡等挑战下表现互补，跨基准和单对图像存在显著性能差异。<br>
◆ 方法流程：先由画像智能体提取与位姿估计相关的外观、语义和几何特征（如场景类型），再由学习排序智能体预测各估计器的相对胜任度。<br>
◆ 执行与回退：运行排名最高的估计器，由学习验证智能体预测位姿误差；验证不通过时自适应调用排名较低的估计器，直至候选被接受或达到执行预算。<br>
◆ 验证创新：所提出的验证网络预测位姿误差的精度优于先前模型。<br>
◆ 实验结果：在ARKitScenes、MegaDepth、ScanNet++和RealEstate10K上，AUC@5度较最强单估计器最高提升4.2%。<br>
◆ 对比优势：在ARKitScenes上还优于基于VLM的智能体（含相同验证器和回退策略的VLM排序器），证明了学习排序与验证的有效性。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34148">Geometric Encoding for Spatial Reasoning in Vision-Language Models</a><p>本文针对视觉语言模型在视频空间推理（如距离、尺寸、跨帧物体身份）上远弱于物体识别的问题，提出Geometric Code感知到几何的流水线，用显式空间结构作为上下文增强推理。<br>
◆ 方法要点：感知层对单目RGB视频做物体分割分类，并恢复深度、相机位姿与内参。<br>
◆ 确定性几何引擎将输出反投影、合并、清洗为空间码，含物体位置、尺寸、计数、物体间距离、出现顺序和房间几何。<br>
◆ 空间码序列化进VLM提示词，可与视频并用或完全替代视频，且全流程无需训练或微调任何组件。<br>
◆ 在VSI-Bench上，2B和4B开源模型加入空间码后平均准确率比仅用帧的基线提升4.1分，绝对距离等数值估计任务提升最大（+24.1分）。<br>
◆ 结果表明，通过语言通道传递显式计算几何，可恢复小VLM无法仅从像素中提取的空间能力。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33109">Toward Comprehensive 3D Grounding: Orientation Grounding through Vision-Language Models</a><p>本文针对现有3D视觉语言模型仅关注物体位置而忽视朝向的问题，提出朝向定位任务并构建ReferOri数据集与OG-VLM模型。<br>
◆ 首次定义朝向定位任务，要求从语言或框查询预测物体的6D朝向与轴对称性，涵盖单视图和多视图场景。<br>
◆ 构建ReferOri数据集，包含331K多视图和387K单视图查询，通过可扩展重建、一致性检查与人工验证获得。<br>
◆ 提出OG-VLM模型，引入结构化框/朝向输出、符号与对称性令牌以及几何感知辅助损失。<br>
◆ 实验表明OG-VLM在单视图和多视图基准上显著优于朝向感知VLM基线，并在场景级指称基准上超越物体级朝向基础模型。<br>
◆ 下游结果验证了显式朝向定位对朝向相关空间推理的有效性，证明其是超越定位的独立可学习能力。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2607.03261">OmniLayout: A Schematic-Coupled Multimodal Benchmark for Constraint-Aware Geometric Reasoning in PCB Layout</a><p>本文针对大语言模型在严格空间与功能约束下的密集布局推理能力尚未被探索的问题，提出了首个面向PCB布局放置推理的基准OmniLayout，将原理图耦合的多模态信息与几何、布线、连接约束结合用于评测。<br>
◆ 构建了包含1681个工业级原理图耦合PCB布局的数据集，并设计四类任务：IC物理放置的几何推理（77.24K个受板边界约束的放置实例）、可布线性感知的放置推理、电气功能保持（原理图指定的连接与功能正确性）以及调用外部工具的工具增强智能体推理。<br>
◆ 实验揭示当前LLM在PCB布局放置上存在明显局限，包括几何推理能力薄弱、可布线性优化差以及电气功能保持不一致。<br>
◆ 创新点在于首次将原理图耦合信息与多模态约束引入布局基准，系统刻画了约束感知几何推理的评测维度。<br>
◆ 该基准为评估和推动LLM在EDA实际工作流中的约束推理能力提供了标准化测试平台。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2606.19253">OneCanvas: 3D Scene Understanding via Panoramic Reprojection</a><p>OneCanvas针对现有VLM三维场景理解依赖复杂几何编码器或大训练预算的问题，提出将多视角patch特征聚合到单张等距柱状全景画布的统一表示方法。<br>
◆ 方法核心是将每个patch用深度和相机位姿反投影到3D世界坐标，再按该点相对画布原点的连续经纬度放置到画布上，不做栅格化或跨视角融合。<br>
◆ 为弥补世界坐标坍缩为角度坐标丢失的深度信息，为每个patch特征加入其度量坐标的3D位置嵌入，使所有帧的patch共享同一空间坐标系且无需改动骨干网络。<br>
◆ 预训练VLM像消费普通图像一样直接处理该表示，画布可居中于任意感兴趣的位姿，天然支持机器人与具身AI所需的特定视角情境推理。<br>
◆ 基于该表示引入空间预训练课程：将真实图像中的物体patch特征程序化放置到空白画布的指定3D位置，在线生成覆盖广泛空间推理任务的监督信号，并控制答案分布以减少空间推理捷径。<br>
◆ 实验上在SQA3D和VSI-Bench上取得最先进结果，并在SPBench上泛化到分布外数据，训练算力比性能最接近的竞争者少一个数量级。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30056">M3GD: Multi-Modal Multi-View Geometric Diffusion for Camera--LiDAR Novel View Synthesis</a><p>M3GD针对机器人新视角合成中仅依赖图像、忽视LiDAR互补信息的问题，提出一种相机-LiDAR多模态生成式新视角合成表示方法，将独立预训练的2D图像与3D点云基础模型组合起来，无需单独预训练跨模态转换器。<br>
◆ 发现经相机投影后，冻结的LiDAR特征与图像特征具有显著共享空间结构，可自然构成跨模态表示。<br>
◆ 通过该结构以LiDAR为条件进行生成：将显式几何统计与学习到的点云描述符组合成图像潜空间网格上的视角对齐数据包，经轻量残差适配器注入多视角流匹配生成器，同时保持其潜空间、解码器和训练目标不变。<br>
◆ 在GrandTour数据集上，相比同一骨干的纯图像版本，M3GD提升了目标视角RGB与深度合成质量。<br>
◆ 消融实验表明增益来自像素对齐的LiDAR内容，且目标视角LiDAR作为几何查询将请求视角与源观测关联起来。<br>
◆ 在地面机器人上的部署验证了实际可行性，并可通过欧拉积分步数配置质量与成本的权衡。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29835">Retrieve-to-Localize: Bridging Large Language Models and LiDAR Geometry for Spatial Grounding</a><p>论文针对LiDAR空间感知中仅靠检测定位难以回答复杂空间关系并接地目标的问题，提出利用LLM语言先验理解复杂空间问题并在LiDAR几何中定位目标。为此构建SpatialLiDAR-QA，融合单步与多步关系接地及互补空间理解任务。并提出SpatialLiDAR-LM，将LiDAR点特征与LLM对齐，通过语言条件的位置感知提案检索和局部点细化实现坐标接地。<br>
◆构建SpatialLiDAR-QA数据集，支持单步与多步关系接地及辅助空间理解任务。<br>
◆提出SpatialLiDAR-LM，将LiDAR点特征与LLM语义空间对齐，并用语言条件的位置感知提案检索与局部点细化定位目标。<br>
◆其坐标直接来自局部LiDAR几何而非文本语言解码，在精确坐标预测上显著优于代表性LiDAR-language模型和多相机VLM。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25841">Metric-Bench: Exploring In-context Spatial Metric Reasoning in VLMs for Indoor Scenes</a><p>论文提出 Metric-Bench，一个利用图像内已知物理尺寸参考物来引导室内场景上下文空间度量推理的 VLM 基准。<br>
◆ 它通过参考物引导模型隐式学习无需相机内参的 2D 到 3D 映射，摆脱刚性像素级监督。<br>
◆ 作者提出 MetricReasoner，一种结合结构化提示与可验证数值奖励的参考物接地度量推理强化微调方法。<br>
实验显示该方法在 Metric-Bench 上显著提升空间度量理解，超过现有甚至更大专有模型 43.1%。<br>
它还提升下游具身性能，RoboSpatial 总体准确率较空间专用模型高 30.4%，ERQA 高 9.3%。<br>
同时在 V*Bench、BLINK 等通用基准上也取得增益，表明该适配不一定损害通用 VLM 能力。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19554">VABench: Measuring Embodied Spatial Intelligence through Visual Demonstrations, Active Perception, and Metric Control</a><p>论文针对通用多模态大模型在观测不完整条件下难以完成具身空间任务的问题，提出VABench基准，通过RGB演示、主动视角选择与度量笛卡尔指令评估“观察—推理—行动—修正”完整闭环。<br>
◆ 方法上不给模型特权物体位姿、 oracle轨迹或学习动作头，仅由模型无关的固定控制器执行模型指定的目标，模型须从演示学习流程、主动选相机视角、发出度量指令并依据执行反馈修正。<br>
◆ 基准含14个基础任务族（11单臂、3双臂）、7个留出几何布局变体及五物体长时程组合赛道，在每任务20个物理验证种子上做三次独立运行。<br>
◆ 最优模型目标定位达100.0%、空间关系达78.9%，但三运行宏平均任务成功率仅53.93±3.17%。<br>
◆ 主动相机控制显著优于被动多视角观测，一组成对比较中成功率由27.86%升至57.50%。<br>
◆ 留出几何迁移可使任务成功率下降超30个百分点，且无模型完成严格长时程回合，尽管部分进展可观。</p></td></tr>
<tr><td>2026.09.05</td><td><a href="https://arxiv.org/pdf/2609.06004">Geometry-Aware Test-Time Learning for Quantitative Spatial Reasoning</a><p>本文针对视觉语言模型在分布偏移下定量空间推理脆弱、缺乏3D监督导致预测不一致的问题，提出几何感知的测试时学习框架TTL-SR，利用几何一致性约束和无标签测试数据实现目标域自适应。<br>
◆ 通过为输入查询增广几何耦合的辅助查询，构建多视角几何约束信号。<br>
◆ 采用自适应几何触发机制过滤不可靠预测，生成结构化的token级伪标签。<br>
◆ 仅使用测试数据，在几何感知的多目标损失下更新模型参数，无需3D标注。<br>
◆ 在Q-Spatial-ScanNet数据集上，Qwen3-VL-4B-Instruct准确率提升6.47%，SpatialRGPT-VILA-1.5-8B提升9.41%。<br>
◆ 实验表明该方法有效缓解分布偏移下的空间推理脆弱性，显著提升定量空间推理性能。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.04741">Where to Look Matters: Learning Influential Views for VLM-based 3D Visual Grounding</a> · <a href="https://ivsground.github.io/">代码</a><p>本文针对零样本3D视觉定位中依赖启发式规则选择相机视角、忽视定位相关性的问题，提出IVSGround框架，学习面向VLM的影响力视角选择。<br>
◆ 用轻量级视角选择器替代固定启发式规则，训练其识别能为定位提供判别性证据的视角。<br>
◆ 通过推理VLM反馈并采用两阶段拒绝采样生成训练监督信号，解决视角选择器缺乏监督的问题。<br>
◆ 推理时，选择器为每个候选对象预测查询条件化的影响力视角，再由冻结的推理VLM通过对比式定位进行评估。<br>
◆ 在ScanRefer和NR3D数据集上，IVSGround持续优于现有零样本管线，验证了“看哪里”对3D视觉定位的关键作用。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28762">Inter-3D VQA: A Roadside Multimodal Benchmark for 3D Spatiotemporally Grounded Visual Question Answering</a> · <a href="https://github.com/ASU-Suo-Lab/Inter-3D-VQA">代码</a><p>本文针对现有VQA基准多基于自车视角或2D路侧视频、难以评估真实距离与轨迹等3D时空推理的问题，提出路侧多模态基准Inter-3D VQA及配套基线与评估框架。<br>
◆ 构建了基于同步点云与多视角图像的大规模路口路侧多模态基准，含407K问答对。<br>
◆ 问答覆盖车道级位置、目标关系、运动模式及近碰撞导向的交互推理。<br>
◆ 提出MLLM基线Inter-Geo，融合目标级与场景级对齐的LiDAR表征。<br>
◆ 提出统一评估框架Inter-Metrics，从文本一致性、数值准确性和语义正确性三方面评价。<br>
◆ 实验表明Inter-Geo优于基于图像的VLM，在空间与时间定位推理任务上优势尤为明显。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28718">RoboPhys-3D: A Comprehensive Embodied World Model Evaluation via 3D Reconstruction</a><p>本文针对视频世界模型在具身智能中缺乏统一三维评估标准的问题，提出了RoboPhys-3D基准，核心贡献与创新点如下：<br>
该基准基于RoboTwin 2.0构建，包含50个操作任务、5000个回合和25000段多视角真值视频，覆盖四种评估场景。<br>
◆创新点一：将生成视频与真值视频通过同一三维重建管线处理，从而分离出重建误差与生成误差，实现真正的3D几何一致性评估。<br>
◆创新点二：提出50个互补指标，涵盖像素保真度、三维几何一致性、状态级理解和任务级完备性四个层次，评估维度全面系统。<br>
◆创新点三：引入层次化的Average Full Score综合得分和任务对齐的RoboPhyscore紧凑得分，其中RoboPhyscore与人类评价高度一致（Pearson r=0.9761，Spearman ρ=0.8962），验证了其有效性。<br>
实验发现Cosmos 3表现最佳（RoboPhyscore 0.6330），但状态和执行层面的指标揭示了感知和VLM评判无法捕捉的深层失败，证明三维落地、执行感知的评估对EWM能力衡量至关重要。</p></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2609.27890">RelCheck: Dual-Evidence Spatial Grounding for VLM Hallucination Correction</a><p>本文针对多模态大模型的关系幻觉（空间或交互关系描述错误）缺乏后处理纠正方法的问题，提出免训练的后处理纠正流程RelCheck，通过融合双关系证据增强对象级视觉定位。<br>
◆ 方法要点：引入RelTR学习到的场景图三元组与基于边界框几何的确定性空间谓词，共同作为双关系证据，并结合Woodpecker式对象声明层构成三层视觉知识库。<br>
◆ 由语言模型纠正器利用该知识库重写幻觉文本，实现免训练的事后纠正。<br>
◆ 在LLaVA v1 13B上，MME幻觉总分达630.0，优于Woodpecker式基线的585.0。<br>
◆ 位置子任务提升最大（+31.7分，accuracy+从0.367升至0.600）。<br>
◆ 四组消融实验证实两个关系层各自独立贡献（McNemar p=0.025），表明结构化关系证据能有效改善当前MLLM最薄弱的空间推理纠正能力。</p></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2603.08131">UniGround: Universal 3D Visual Grounding via Training-Free Scene Parsing</a><p>论文针对3D视觉定位中候选生成与视觉证据两方面的瓶颈，提出零样本框架UniGround，通过全局候选过滤与上下文精确接地实现免训练场景解析。<br>
◆ 全局候选过滤模块从3D拓扑结构和多视角语义线索构建拓扑一致、类别无关的候选，无需数据集训练的3D检测器、任务特定候选监督或预设框与类别先验。<br>
◆ 上下文精确接地模块联合推理全局空间上下文与候选中心视觉证据，并通过闭环一致性验证可靠识别目标，缓解证据瓶颈。<br>
◆ 在ScanRefer上达到46.1%/34.1%的Acc@0.25/0.5，在EmbodiedScan的ARKitScenes子集上达到28.7%的Acc@0.25。<br>
◆ 实验表明该方法无需数据集特定3D先验即具竞争力，可跨数据集泛化到未见室内场景，并对真实重建噪声和实际域偏移具有鲁棒性。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10981">ThinkAfford: Affordance-Centric Reasoning for Fine-Grained 3D Grounding in Cluttered Scenes</a><p>ThinkAfford针对杂乱3D场景中任务驱动功能区域定位易漏检目标交互区、粒度不当及关系指令下语言 grounding 混淆相似物体的问题，提出将高召回功能提案生成与指令驱动推理相解耦的方法。<br>
◆ 提出功能提案生成模块，利用可学习功能提示与多级视觉特征预测交互条件热图，无需解析物体或部件名称即可提取可变数量的细粒度提案。<br>
◆ 设计视觉提示功能推理模块，基于带标签的提案叠加图结合完整指令进行“先思考后回答”的结构化推理，输出提案标识符。<br>
◆ 采用组相对策略优化，利用从提升的3D重叠度得到的提案级奖励，将提案选择与最终3D定位对齐。<br>
◆ 在SceneFun3D验证集上取得10.69% AP50和25.46% AP25，优于同类3D开放词汇及基于视觉语言模型的2D到3D基线。<br>
◆ 模块级诊断显示APG在25% IoU下召回率达77.5%，GRPO训练的VPAR在APG覆盖查询上选择准确率达72.1%，高于监督微调的63.4%。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.10278">Chain of Spatial Thoughts: Modality-Agnostic Spatial Grounding for Vision Language Models</a><p>本文针对视觉语言模型在空间推理任务中依赖额外空间编码器导致推理成本高的问题，提出了Space Tokens框架，将场景级3D几何信息和物体空间属性蒸馏为连续潜空间令牌，使其能够直接融入思维链推理过程，无需推理时增加额外模块。该方法具有架构无关性，可灵活扩展至其他模态，并支持将学习到的空间表示显式解码以验证其几何信息的有效性。实验表明，该方法在VSI-Bench基准上使Qwen3-VL-8B提升4.3%，在物体尺寸和房间尺寸估计任务上达到最先进水平。<br>
◆ 提出Space Tokens框架，将3D几何与物体空间属性蒸馏为连续潜空间令牌，无须额外推理模块即可增强VLM空间推理能力。<br>
◆ 设计架构无关的统一令牌接口，可扩展至多模态，并支持显式解码以验证空间表示的几何意义。<br>
◆ 将连续空间令牌融入思维链推理过程，实现可解释且计算高效的几何推理集成方案。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2609.26071">StrataVLA: Hierarchical and Efficient 3D Geometric Grounding for Vision-Language-Action Models</a><p>针对现有VLA模型3D空间感知不足且几何信息仅注入输入或动作专家、视觉语言主干缺乏持续空间信息的问题，本文提出StrataVLA，一个即插即用的分层几何接地框架，通过冻结几何基础模型提取RGB观测的共享几何特征，并用稀疏的层特定几何适配器让主干选定深度的视觉表示通过交叉注意力检索相关几何证据。<br>
◆ 分层注入机制：在视觉语言主干的多个选定深度而非仅输入或动作端注入几何特征，使主干在整个网络中获得持续的任务相关空间信息访问。<br>
◆ 即插即用设计：几何基础模型保持冻结，通过轻量级Geometry Adapter与现有VLA架构解耦接入，无需额外深度或点云输入。<br>
◆ 高效推理优化：结合任务感知路由与LRU特征缓存，利用操作任务中的时间冗余减少几何模型重复调用。<br>
◆ 实验结果：在LIBERO、SimplerEnv及真实机器人操作上均稳定优于强VLA基线，LIBERO平均成功率达98.53%，同时将几何模型调用次数最多降低88%。<br>
◆ 总体贡献：确立了分层几何注入作为实现空间接地机器人控制的有效且高效路径。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.01709">SpatialQuery: Benchmarking Geometry-Grounded Multi-Instance Spatial Reasoning in Vision-Language Models</a> · <a href="https://namhai1810.github.io/SpatialQuery/">代码</a><p>本文针对视觉语言模型在多实例同类别目标度量空间推理上的不可靠问题，提出免训练框架SpatialQuery与百万级基准SpatialQuery-1M，围绕最近实例距离查询展开研究。<br>
◆ 提出Scene Cubifying场景立方化方法，从单张RGB图像恢复实例级度量几何并转换为规范鸟瞰视图，以统一尺寸、类别编码的方块突出物体在地平面的相对位置。<br>
◆ 设计不确定性感知思维链提示，将几何推导出的逐实例不确定性注入VLM推理过程，无需任务特定微调或架构修改。<br>
◆ 构建SpatialQuery-1M基准，含来自200个室内场景的超一百万条纯RGB问答对，覆盖最近实例距离查询任务。<br>
◆ 实验显示SpatialQuery配合Qwen3-VL-8B取得Floor-MAE 0.259米、Unc-Acc@0.3米 90.5%、邻近判定准确率84.18%，优于微调空间专家模型、通用VLM及闭源前沿模型。</p></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.00518">GuideGround: VLM-guided Semantic Understanding and Viewpoint-aware Reasoning for 3D Visual Grounding</a><p>本文针对3D视觉定位中语义理解泛化性不足与多视角推理削弱视角特异性证据的问题，提出VLM引导的GuideGround框架，以互补而非替代任务专用定位模型的方式增强语义理解与视角推理。<br>
◆ 用VLM生成开放词汇的对象语义描述，替代原有的闭集对象分类辅助任务，提升细粒度语义理解与泛化能力。<br>
◆ 不再直接聚合多视角特征，而是保留每个视角的定位假设，并利用VLM在候选视角间显式验证假设，强化视角相关证据。<br>
◆ 在ReferIt3D基准上持续超越此前最先进方法，验证了框架的有效性。<br>
◆ 消融实验分别证实了所提语义理解策略与视角推理策略的有效性。</p></td></tr>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2505.18819">Parameter-Efficient CLIP Adaptation for 3D Understanding via Unified Tokenization</a><p>本文针对CLIP预训练于规则2D图像块、难以直接用于无序稀疏不规则点云的问题，提出参数高效的UTok3D框架，通过可被冻结CLIP视觉编码器解读的尺度归一化3D分词器实现3D理解。<br>
◆ 提出UTok3D分词器，估计输入自适应几何尺度，统一校准稀疏体素化、坐标归一化、token中心计算与3D位置编码，并用Hilbert排序序列化token。<br>
◆ 共享几何约定使跨度量尺度差异巨大的点云（物体形状、室内场景、户外LiDAR）联合训练成为可能。<br>
◆ 分词器无需3D标注，通过多视图图像基础模型特征的自监督跨模态蒸馏训练，结合局部超点对齐与Sinkhorn排序对比蒸馏。<br>
◆ 在ShapeNetPart、ScanNetV2、S3DIS、SemanticKITTI和nuScenes上验证，冻结CLIP视觉骨干可有效复用于无标注3D分割。</p></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21595">3D-Aware VLMs with Implicit and Explicit Geometries</a> · <a href="https://github.com/Vegetebird/VLM-IE3D">代码</a><p>本文针对现有视觉语言模型仅依赖二维视觉输入、难以完成精细空间理解与推理的3D任务这一问题，提出统一框架VLM-IE3D，从RGB视频中同时学习隐式和显式3D几何以增强模型的3D空间感知能力。<br>
◆ 提出隐式几何令牌IGT，从输入视频中捕捉高层次的几何先验信息。<br>
◆ 提出互补的显式几何令牌EGT，从重建的3D属性中编码精细的几何结构。<br>
◆ 设计3D感知适配器，将两类几何表示与2D视觉线索有效融合。<br>
◆ 该设计仅需RGB输入即可注入强3D归纳偏置，无需额外3D输入。<br>
◆ 实验表明其在3D视频检测、3D视觉定位、3D密集描述和空间推理等任务上均取得优越且一致的性能。</p></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2605.22819">Cambrian-P: Pose-Grounded Video Understanding</a><p>论文针对视频多模态大模型将帧视为孤立2D快照、缺乏跨帧共享空间坐标的问题，提出以相机位姿作为轻量监督信号，构建了带逐帧可学习相机token和位姿回归头的视频MLLM模型Cambrian-P。<br>
◆ 方法上为每帧引入可学习的相机token，并配合位姿回归头，使模型能显式编码各视角的位置与朝向，形成跨帧统一的空间坐标系。<br>
◆ 设计专门的采样方案，将位姿监督与帧采样结合，提升模型对视频空间结构的感知能力。<br>
◆ 在VSI-Bench等空间推理基准上取得4.5-6.5%的显著提升，并在另外八个空间与通用视频QA基准上展现良好泛化性。<br>
◆ 作为副产品，在ScanNet流式位姿估计任务上达到当前最优水平。<br>
◆ 使用野外视频的伪标注位姿训练还能进一步提升通用视频QA表现，说明位姿信号的价值超出空间推理本身，是视频模型理解物理世界的基础信号。</p></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2604.01848">Semantic Richness or Geometric Reasoning? The Fragility of VLM&#x27;s Visual Invariance</a><p>本文研究当前视觉语言模型在基本几何变换下的视觉不变性脆弱问题，通过对符号草图、自然照片和抽象艺术等多领域进行系统评估来揭示其空间推理缺陷。<br>
◆ 方法上覆盖旋转、缩放和恒等变换等基础几何操作，测试模型在变换后识别物体身份的能力。<br>
◆ 实验发现模型在语义内容稀疏时性能急剧下降，表明语义理解与空间推理之间存在系统性鸿沟。<br>
◆ 该缺陷跨架构、模型容量和提示策略普遍存在，说明问题具有根本性而非个别配置所致。<br>
◆ 核心创新在于揭示VLM缺乏鲁棒的空间不变性与等变性，强调未来多模态系统需加强几何基础。</p></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14997">AeroAct: Action-Centered World-Action Models for Language-Conditioned Quadrotor Flight</a><p>本文针对语言条件四旋翼飞行中离散动作或瞬时速度指令难以刻画动作对观测影响的问题，提出以动作为中心的世界-动作模型AeroAct，将预训练视频扩散Transformer适配为从第一视角视觉历史、本体感知和语言预测局部轨迹-动作块。<br>
◆ 训练时用未来第一视角帧作为稠密后果监督，部署时直接解码动作而无需生成未来视频，这是首个在真实空中飞行中实例化并验证的WAM。<br>
◆ 构建基于DiffAero并结合Isaac Lab与3D高斯泼溅渲染器的数据流水线，获得视觉、状态、语言与动力学可行动作对齐的数据。<br>
◆ 提出低成本手持采集设备，将相机观测与运动估计耦合以重建类飞行的第一视角轨迹。<br>
◆ 提出自引导过程，提升重叠轨迹块之间的时间一致性。<br>
◆ 闭环仿真与真实实验表明，时间视觉上下文可改善目标跟踪与物体搜索性能，且基于WAM的策略能在实体四旋翼上执行。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.12477">Self in Space: Benchmarking Self-Awareness and Spatial Cognition in UAV Embodied Intelligence</a><p>本文针对现有无人机具身智能评测偏重环境中心空间理解、忽视智能体自我表征的问题，提出统一“自我在空间中”框架的基准SIS-Bench及运动感知表征方法。<br>
◆ 构建SIS-Bench基准，围绕空间与自我两个互补维度，按感知、记忆、推理三级层次组织评测。<br>
◆ 基于1646段真实无人机视频，经任务条件化流程与专家验证生成4856组问答对，覆盖13项任务。<br>
◆ 评测发现当前多模态大模型在动态与智能体中心过程建模上存在根本局限，空间认知与自我意识明显失衡，且随认知层级升高性能逐步下降。<br>
◆ 提出融合光流与视觉特征的运动感知表征，显式建模智能体自身动态。<br>
◆ 实验表明建模智能体运动可一致提升感知与记忆表现，兼顾空间认知和自我意识，并可泛化至下游无人机决策任务。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2603.04277">VehAnchor: Metadata-Free Metric Scale Recovery from Vehicle Cues in Aerial Imagery</a><p>本文针对无人机在无GPS或通信受限环境下丢失相机元数据、无法恢复场景绝对度量尺度，以及现有视觉语言模型存在严重空间尺度幻觉的问题，提出VehAnchor——一种轻量、确定性的几何感知技能工具。<br>
◆ 方法核心是利用航拍图像中普遍存在的小型车辆作为环境锚点，通过有向边界框检测车辆，并用核密度估计稳健估计其模态像素长度。<br>
◆ 借助预先标定的参考车辆长度，将车辆像素长度转换为地面采样距离（GSD），实现无需元数据的度量尺度恢复。<br>
◆ 工具同时输出GSD估计值和综合置信度分数，使调用它的智能体能够自主判断是否信任该测量结果或回退到其他策略。<br>
◆ 在DOTA v1.5基准的306张图像上，VehAnchor取得6.87%的中位GSD误差。<br>
◆ 与SAM分割结合用于下游面积测量时，在100项基准上中位误差为19.7%，类别依赖性降低2.6倍，灾难性失败比最佳VLM基线少4倍。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2604.22851">EgoDyn-Bench: Evaluating Ego-Motion Understanding in Vision-Centric Foundation Models for Autonomous Driving</a> · <a href="https://tum-avs.github.io/EgoDyn-Bench-Website/">代码</a><p>本文针对视觉中心基础模型在自动驾驶中对自车运动物理逻辑理解不足的问题，提出EgoDyn-Bench诊断基准，通过确定性 oracle 将连续车辆运动学映射为离散运动概念，以分离模型的物理推理与视觉感知能力。<br>
◆ 构建了大规模评测基准，覆盖20余个模型，包括闭源多模态大模型、多尺度开源视觉语言模型及专用视觉语言动作模型。<br>
◆ 实验揭示显著的“感知瓶颈”：模型虽具备物理概念逻辑，却难以将其与视觉观测准确对齐，表现常低于经典非学习几何基线。<br>
◆ 该失败在不同模型规模和领域专用训练下普遍存在，表明当前架构在视觉感知与物理推理耦合上存在结构性缺陷。<br>
◆ 提供显式轨迹编码可显著恢复各模型的物理一致性，揭示视觉与语言的功能解耦：自车运动逻辑几乎完全来自语言模态，视觉观测贡献的时间信号可忽略。<br>
◆ 该工作提供了标准化诊断框架，并为实现物理对齐的具身智能指明了可行路径。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2512.23020">OpenGround: Planning-based Online Perception for Open-World 3D Visual Grounding</a> · <a href="https://why-102.github.io/openground.io/">代码</a><p>本文针对现有3D视觉定位方法泛化性差、零样本方法依赖预定义对象查找表且难以处理未定义目标和复杂查询的问题，提出了OpenGround——一种兼容近期零样本方法的开放世界3D视觉定位零样本框架。<br>
◆ 核心创新一：提出任务链规划（Task-Chain Planning），将查询分解为从上下文到目标的子目标计划，实现渐进式定位。<br>
◆ 核心创新二：提出上下文引导感知（Context-Guided Perception），在任务链上下文引导下在线感知新物体，突破预定义查找表限制。<br>
◆ 构建了新数据集OpenTarget，包含7000余个物体-描述对，用于模拟开放世界评估场景。<br>
◆ 实验表明OpenGround在Nr3D上取得有竞争力的性能，在ScanRefer上达到最先进水平。<br>
◆ 在OpenTarget上实现了17.6%的显著提升，验证了其在开放世界场景下的有效性。</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2601.22054">MetricAnything: Scaling Metric Depth Pretraining with Noisy Heterogeneous Sources</a> · <a href="http://metric-anything.github.io/metric-anything-io/">代码</a><p>针对异构传感器噪声、相机偏差和跨源3D数据度量模糊导致度量深度估计难以规模化的问题，论文提出MetricAnything，一个无需手工提示、相机特定建模或任务专用架构的可扩展预训练框架，从噪声多样的3D源中学习度量深度。<br>
◆ 核心创新是稀疏度量提示：通过随机掩码深度图构建通用接口，将空间推理与传感器和相机偏差解耦。<br>
◆ 使用约2000万图像-深度对，覆盖重建、采集和渲染的3D数据及1万种相机型号，首次在度量深度方向展示出清晰的规模化趋势。<br>
◆ 预训练模型在深度补全、超分辨率和雷达-相机融合等提示驱动任务上表现优异，蒸馏出的无提示学生模型在单目深度估计、相机内参恢复、单/多视图度量3D重建和VLA规划上达到最先进水平。<br>
◆ 将预训练ViT作为视觉编码器可显著提升多模态大语言模型的空间智能能力，表明度量深度估计能受益于驱动现代基础模型的规模化规律。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2512.20907">PanoGrounder: Bridging 2D and 3D with Panoramic Scene Representations for VLM-based 3D Visual Grounding</a><p>针对传统3D视觉定位模型泛化性差、3D视觉语言数据稀缺的问题，本文提出PanoGrounder框架，将多模态全景场景表示与预训练2D视觉语言模型相结合以实现可泛化的3D视觉定位。<br>
◆ 方法核心是用全景渲染图作为2D与3D之间的中间表示，并融合3D语义与几何特征，使其既可直接输入VLM又因360度视野保留长距离物体间关系。<br>
◆ 设计了紧凑视角集合选择、逐视角文本查询定位、以及将各视角预测通过提升融合为单一3D边界框的三阶段流程。<br>
◆ 在ScanRefer和Nr3D上取得最先进结果，并能泛化到未见过的3D数据集和文本改写。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20946">Scaling Diverse Language Generation for 3D Visual Grounding</a><p>针对3D视觉定位中描述多样性不足、现有方法在约束类型和语言使用上缺乏多样性的问题，本文提出ViGiL3D++，一种可扩展且场景无关的方法，通过结合场景图中的约束采样与LLM语言生成来生成多样的视觉定位查询。<br>
◆ 方法核心是将场景图约束采样与大语言模型语言生成相结合，实现可扩展、场景无关的多样化查询生成。<br>
◆ 相比现有规模化数据集，ViGiL3D++在约束类型和语言使用上展现出更高的多样性。<br>
◆ 在多个3DVG基准上提升了模型性能，验证了该方法对泛化能力的促进作用。<br>
◆ 同时揭示了当前视觉语言模型在3D视觉定位任务中的显著局限性。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.05833">Learning Geometric Representations from Videos for Spatial Intelligent Multimodal Large Language Models</a><p>针对多模态大语言模型缺乏内在三维空间感知、难以在视频帧间保持几何与空间一致性的问题，论文提出GeoVR框架，仅利用纯二维视频序列学习几何表征，通过重构MLLM内部的语义潜空间来激发空间智能。<br>
◆ 方法核心是重塑MLLM内部表征，而非进行表层特征混合，通过从预训练三维基础模型蒸馏几何知识实现。<br>
◆ 设计了由四个互补几何目标驱动的多目标学习策略：估计帧间相机位姿以编码视角动态变化。<br>
◆ 回归稠密深度图以锚定物理距离，并预测度量尺度因子以实现真实世界标定。<br>
◆ 蒸馏多尺度三维特征，以对齐模型的中间特征空间。<br>
◆ 在空间推理基准上的大量实验表明GeoVR达到最先进性能，为赋予基础模型空间智能建立了新范式。</p></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.17539">Reinforcing Dual-Path Reasoning in Spatial Vision Language Models</a><p>论文针对空间视觉语言模型在多步空间推理上的不足，提出SR-REAL统一框架，通过强化学习为模型配备语言推理与检测后推理两条互补路径。<br>
◆ 设计两条推理路径：纯语言逐步演绎的LOR，以及先通过区域token检测三维几何线索（中心或包围框）再做显式几何推断的DTR。<br>
◆ 采用两阶段训练：先以冷启动监督微调构建两条路径的思维链监督并打通区域到三维接口，再用准确率与格式奖励进行强化学习优化，DTR额外加入离散中心检测奖励精化几何对齐。<br>
◆ 单一RL训练模型可同时支持两条路径，DTR在区域感知任务上凭精确定位表现突出，LOR提升通用空间推理能力。<br>
◆ 联合训练两条路径可产生相互促进，高质量混合冷启动数据对稳定RL优化至关重要。<br>
◆ 模型无需逐任务调参即可跨数据集与领域泛化，验证了LOR与DTR之间的正向迁移。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2603.04976">3D-RFT: Reinforcement Fine-Tuning for Video-based 3D Scene Understanding</a><p>本文针对视频级3D场景理解中监督微调训练目标与评测指标错位的问题，提出3D-RFT框架，首次将可验证奖励强化学习扩展至视频3D感知与推理。<br>
◆ 方法上先用SFT激活3D感知多模态大模型，再以GRPO进行强化微调，并设计直接源自3D IoU和F1-Score等评测指标的任务专属可验证奖励函数，使优化目标与任务性能直接对齐。<br>
◆ 实验表明3D-RFT-4B在多种视频3D场景理解任务上达到最先进性能。<br>
◆ 该4B模型在3D视频检测、3D视觉定位和空间推理基准上显著超越更大模型如VG LLM-8B。<br>
◆ 论文还揭示了该方法鲁棒有效等良好性质，并给出训练策略与数据影响的实用洞见。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30307">Grounded 3D-Aware Spatial Vision-Language Modeling</a><p>论文针对空间理解中视觉语言模型缺乏显式视觉证据支撑的问题，提出GR3D统一框架，集成显式2D定位、隐式2D定位和单目3D定位三种互补的定位能力。<br>
◆ 提出隐式定位机制，在生成过程中识别实体提及并插入对应区域token，使模型在产出空间思维链时能即时引用视觉证据。<br>
◆ 设计区域提示的单目3D定位方法，从已定位区域查询预测相机视角下的3D边界框，并结合内参感知归一化和密集几何监督。<br>
◆ 三种定位能力协同将复杂空间理解问题分解为“先定位的2D感知、再3D推理”，形成有效的归纳偏置。<br>
◆ 在有定位和无定位的空间基准测试上均取得一致提升，证明定位不仅服务于定位任务本身，还能普遍增强VLM的空间理解能力。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30231">Beyond 3D VQAs: Injecting 3D Spatial Priors into Vision-Language Models for Enhanced Geometric Reasoning</a><p>本文针对视觉语言模型在3D空间推理上表现薄弱、依赖3D VQA微调易过拟合且集成专用3D编码器不灵活的问题，提出GASP框架，将几何空间先验直接注入LLM的Transformer层以增强几何推理能力。<br>
◆ 方法核心是在各层施加小型对应头作为深度监督信号，并采用双重训练目标：对真值点对应施加对比损失以增强2D视角不变性，同时用深度一致性监督消解3D几何歧义。<br>
◆ 诊断分析显示标准VLM内部对应匹配准确率极低，通常低于5%，说明其缺乏基础几何先验。<br>
◆ 训练后逐层对应准确率峰值提升至70%以上，时间鲁棒性保持超过85%，而基线仍低于5%。<br>
◆ 在下游空间基准上取得显著提升，All-Angles Bench提升18.2%，VSI-Bench提升29.0%，且全程未使用任何3D VQA训练数据。<br>
◆ 结果表明从基础几何先验学习是实现可靠3D空间推理的可推广路径。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.29074">Embodied3DBench: Benchmarking Low-Level Embodied Spatial Intelligence of Vision Language Models</a><p>论文针对当前视觉语言模型在三维具身环境中低层空间感知与交互理解能力不足的问题，提出以机器人为中心的基准Embodied3DBench及配套大规模训练数据方案。<br>
◆ 基准涵盖6类任务、12个子类、逾2.1万条高质量问答，分为空间结构理解（定位、空间关系预测、多视角对应）与交互导向感知（可供性预测、抓取点预测、轨迹预测）两大核心组。<br>
◆ 系统评测13个前沿模型，发现它们在物体间位置关系等高层空间推理上表现尚可，但在交互导向感知上明显脆弱，缺乏稳健的三维交互先验。<br>
◆ 为弥补该能力缺口，作者进一步合成含130万问答对的大规模训练数据集，微调后模型低层空间智能显著提升。<br>
◆ 该工作同时提供系统化评测框架与可扩展数据方案，填补了交互感知多模态系统评估的空白，并为后续发展设定了明确目标。</p></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25901">AgentGrounder: Zero-Shot 3D Visual Pointcloud Grounding using Multimodal Language Models</a> · <a href="https://github.com/be2rlab/AgentGrounder">代码</a><p>AgentGrounder针对零样本3D视觉定位中现有方法依赖预设多视角图像且3D分割语义与空间细节不足的问题，提出一种直接作用于彩色点云、无需任务特定3D训练的两阶段智能体框架。<br>
◆ 离线阶段利用3D模型构建对象查找表，包含实例ID、语义标签和3D边界框。<br>
◆ 在线阶段采用工具驱动的智能体分解查询，仅从查找表检索相关候选并执行几何评分。<br>
◆ 当需要颜色、材质或视角敏感线索时，按需触发图像渲染以补充视觉证据。<br>
◆ 该设计避免固定锚点匹配导致的级联错误，并通过减少无关对象提示提升上下文窗口效率。<br>
◆ 在ScanRefer和Nr3D零样本设置下分别取得+2.5%和+6.3%的Acc@0.5提升，Nr3D视角无关查询提升达+6.3%。</p></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25334">Dual-Pathway Geometry-Aware MLLM for Spatial Intelligence</a><p>针对现有MLLM仅能处理单一几何先验且依赖深度图或点云输入的问题，本文提出GAMSI，一个仅以RGB图像为输入、在统一自回归骨干内同时内化整体3D结构感知与细粒度度量尺度估计两种几何先验的双路径几何感知MLLM。<br>
◆ 提出度量-结构解耦查询（MSDQ），用两组可学习查询分别从共享视觉上下文中提取稠密度量信号与稀疏结构线索，并以任务解耦注意力掩码防止两条路径相互干扰。<br>
◆ 设计专家引导视觉定位（EVG）模块，将聚合线索投影回帧级视觉特征并与视觉基础模型对齐，且这些模型仅作为训练时监督而非模型输入，避免推理开销与上游泛化限制。<br>
◆ 构建多任务空间指令微调数据集MTS，包含152,776个样本、覆盖13种任务类型和三种视觉模态，整合自六个公开数据集。<br>
◆ 采用两阶段课程训练，GAMSI在七个空间智能基准上取得最先进性能。</p></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.18746">ESI-Bench: Towards Embodied Spatial Intelligence that Closes the Perception-Action Loop</a><p>论文针对现有空间智能评测假设“神谕观测”、忽视主动探索的问题，提出具身空间智能基准ESI-Bench，将观察者重构为行动者以闭合感知-行动环路。<br>
◆ 基于OmniGibson构建，覆盖10个任务类别、29个子类别，以Spelke核心知识系统为理论依据，要求智能体自主决定感知、移动、操作等能力的调用与排序。<br>
◆ 实验表明主动探索显著优于被动观测，智能体无需显式指令即可自发涌现空间策略，而随机多视角虽消耗大量图像却常引入噪声而非信号。<br>
◆ 多数失败源于“行动盲”：行动选择差导致观测差并引发级联错误，而非感知能力弱；不完美的3D表征比2D基线更有害，会扭曲空间关系。<br>
◆ 人类研究显示，人类会寻找证伪视角并在矛盾下修正信念，而模型无论证据质量如何都过早高置信度下结论，暴露出仅靠更好感知或更多具身交互都无法弥合的元认知鸿沟。</p></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2512.24331">Spatial-aware Vision Language Model for Autonomous Driving</a><p>针对现有视觉语言模型仅依赖2D图像导致度量空间推理与几何推断不可靠的问题，本文提出LVLDrive框架，通过引入LiDAR点云作为额外模态来增强模型的3D度量空间理解能力。<br>
◆ 提出LiDAR-视觉-语言融合框架，将点云输入与预训练VLM结合，提升自动驾驶场景下的空间感知能力。<br>
◆ 设计渐进融合Q-Former模块，增量式注入LiDAR特征，有效缓解异构3D数据对预训练VLM知识库的灾难性干扰。<br>
◆ 构建空间感知问答数据集SA-QA，显式训练模型的3D感知与度量空间推理能力。<br>
◆ 在驾驶基准实验中，LVLDrive在场景理解、度量空间感知和可靠驾驶决策方面均优于纯视觉对比方法。<br>
◆ 工作表明显式3D度量数据对构建可信的VLM自动驾驶系统具有必要性。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21788">SceneGraphGrounder: Zero-Shot 3D Visual Grounding via Structured Scene Graph Matching</a><p>SceneGraphGrounder针对零样本3D视觉定位中现有VLM方法依赖视角相关推理和隐式表示、空间一致性与可解释性不足的问题，提出将3D定位重构为在重建3D场景图上的结构化图匹配框架。<br>
◆ 引入视觉标记提示策略，使VLM能从2D视图推断物体间关系，并将其提升为融合空间与语义关系的持久3D场景图。<br>
◆ 针对查询构建查询图，与场景图进行约束对齐，从而保证多视角一致性并实现可解释的推理过程。<br>
◆ 在ScanRefer基准上，仅使用RGB-D输入即取得零样本方法中具有竞争力的性能。<br>
◆ 通过在移动机器人上的真实部署，验证了该方法在长时程物理环境中的鲁棒空间推理能力。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.20165">CaMo: Camera Motion Grounded Evaluation and Training for Vision-Language Models</a> · <a href="https://github.com/hsiangwei0903/CaMo">代码</a><p>论文指出现有空间视觉语言模型虽在问答基准上得分高，却缺乏对相机运动的基本理解，并提出SNS评估框架与CaMo模型来填补这一缺口。<br>
◆ 提出SNS（空间叙事评分）框架，要求模型生成显式空间叙事，同时涵盖场景语义与相机运动，再由冻结的代理大模型进行推理评判。<br>
◆ 在SNS下，当前最先进的空间VLM尽管直接问答准确率很高，性能却显著下降，暴露出其空间理解并非真正可迁移。<br>
◆ 提出CaMo，一个以相机运动为 grounded 的视觉语言模型，在SNS评估与直接空间问答准确率之间取得一致表现。<br>
◆ 结果表明，显式外化空间叙事对于评估VLM是否具备可迁移的3D空间理解至关重要。<br>
◆ 代码、数据与模型已开源发布。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19528">Towards Camera-Robust 3D Localization: Equation-Anchored Tool-Use for MLLMs</a><p>论文针对MLLM三维定位中相机内参歧义导致模型过拟合训练内参或仅将工具输出作参考提示的问题，提出公式锚定的工具使用框架，将空间工具重构为公式变量以实现相机信息的确定性传播。<br>
◆ 主动检索相机内参与多点度量深度，并在思维链中显式写出针孔反投影公式，将工具输出代入公式后再回归9自由度边界框。<br>
◆ 在3D目标检测和3D视觉定位任务上，于0.5倍至1.5倍重缩放相机内参条件下均优于仅RGB和工具增强基线。<br>
◆ 相机内参与训练尺度偏差越大时性能提升越显著，验证了框架对相机变化的鲁棒性。</p></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2605.18194">Beyond the Cartesian Illusion: Testing Two-Stage Multi-Modal Theory of Mind under Perceptual Bottlenecks</a><p>本文针对多模态大模型在具身空间推理中受“笛卡尔幻觉”制约、难以完成二阶心智理论推断的问题，提出基于感知瓶颈的两阶段空间推理评测任务与锚点式具身空间分解思维链方法。<br>
◆ 构建新颖的视听任务，要求智能体A预测智能体B对A相对位置的估计，从而检验模型在B的物理朝向与感官限制下的二阶信念推断能力。<br>
◆ 提出认知感官瓶颈模块，摒弃僵化的规则化坐标变换，改用数据驱动的模态加权方式处理感知受限情形。<br>
◆ 设计锚点式具身空间分解思维链，引导模型完成“几何到语义”的投影：先建立B的局部坐标系，再依据A是否落入B的视觉视锥动态调整视觉与听觉模态权重。<br>
◆ 实验表明当前MLLM在空间对称性与视野外歧义上存在根本困难，零样本基线准确率仅42%，而该感官受限推理链稳定优于纯自我中心与纯他者中心基线。<br>
◆ 工作系统刻画了MLLM空间推理的感知瓶颈，为具身AI中基于认知与模态感知的推理范式奠定基础。</p></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13321">HCSG: Human-Centric Semantic-Geometric Reasoning for Vision-Language Navigation</a> · <a href="https://haoxuanxu1024.github.io/HCSG/">代码</a><p>本文提出 HCSG，首个面向视觉‑语言导航的人类中心框架，旨在动态室内环境中实现安全、社交智能的导航。<br>
◆ 统一的人类理解模块融合几何预测与基于视觉‑语言模型的语义解释。<br>
◆ 将语义‑几何融合表示嵌入拓扑地图，实现指令条件的规划。<br>
◆ 引入社交距离损失约束，确保交互距离符合社会规范。<br>
◆ 在 HA‑VLNCE 基准上实现成功率提升 14%、碰撞率降低 34% 的显著改进。</p></td></tr>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.19105">EgoMotion: Hierarchical Reasoning and Diffusion for Egocentric Vision-Language Motion Generation</a><p>针对第一人称视觉语言运动生成中语义推理与运动学建模相互纠缠、梯度冲突导致多模态对齐和运动质量下降的问题，论文提出分层生成框架EgoMotion，将认知推理与运动控制解耦为两阶段处理。<br>
◆ 认知推理阶段用视觉语言模型将第一人称视觉与语言指令投影到离散运动原语空间，迫使模型学习目标一致的语义表示，弥合高层感知理解与低层动作执行之间的语义鸿沟。<br>
◆ 运动生成阶段以这些离散表征作为条件信号驱动扩散式运动生成器，在连续潜空间中迭代去噪，合成物理合理且时序连贯的三维人体运动轨迹。<br>
◆ 该设计借鉴生物认知推理与运动控制的解耦机制，从架构层面缓解推理与生成联合优化带来的梯度冲突。<br>
◆ 大量实验表明EgoMotion达到当前最优性能，生成的运动会话在语义对齐与运动学质量上均优于现有方法。</p></td></tr>
<tr><td>2026.04.14</td><td><a href="https://arxiv.org/pdf/2602.00181">CamReasoner: Reinforcing Camera Movement Understanding via Structured Spatial Reasoning</a><p>本文针对现有多模态模型将相机运动理解视为黑盒分类、依赖表层视觉模式而混淆物理不同运动的问题，提出CamReasoner框架，将相机运动理解重构为结构化推理过程。<br>
◆ 方法核心是Observation-Thinking-Answer（O-T-A）范式，强制模型先陈述时空观察，再在显式推理块中推断运动模式，从而衔接感知与电影逻辑。<br>
◆ 构建大规模推理轨迹套件，包含18k条SFT推理链和38k条RL反馈样本，用于培养结构化推理能力。<br>
◆ 首次将强化学习用于相机运动理解的逻辑对齐，使运动推断基于结构化视觉推理而非上下文猜测。<br>
◆ 基于Qwen2.5-VL-7B构建的CamReasoner-7B将二分类准确率从73.8%提升至78.4%，VQA准确率从60.9%提升至74.5%。<br>
◆ 在多个基准上持续优于专有和开源基线模型。</p></td></tr>
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.09535">EgoTL: Egocentric Think-Aloud Chains for Long-Horizon Tasks</a><p>论文针对VLM自动标注在长时程家务规划中标签噪声大、空间定位不准导致推理链幻觉、跳步和违背物理属性等问题，提出EgoTL数据采集与基准框架。<br>
◆ 构建自我中心视角的“先说后做”思考出声采集管线，以词级时间戳记录分步目标与口头推理。<br>
◆ 结合度量尺度空间估计、记忆库场景漫游以及片段级导航与操作动作标签，校准物体物理属性。<br>
◆ 基于EgoTL在三个层次、六个任务维度及超100项日常家务的分钟级长序列上评测VLM与世界模型。<br>
◆ 实验发现基础模型作为自我中心助手或开放世界模拟器仍存在明显不足。<br>
◆ 用与度量标签对齐的人类CoT微调基础模型后，长时程规划推理、逐步推理、指令遵循和空间定位均获提升。</p></td></tr>
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.09167">MAG-3D: Multi-Agent Grounded Reasoning for 3D Understanding</a><p>本文针对3D场景中视觉语言模型缺乏可泛化定位推理能力的问题，提出无需训练的多智能体框架MAG-3D，利用现成VLM完成开放式的3D定位与推理。<br>
◆ 提出规划智能体负责任务分解与全局推理流程调度，替代手工固定推理管线，提升灵活性。<br>
◆ 提出定位智能体从大规模3D观测中进行自由形式的3D物体定位与相关帧检索，为推理提供准确场景依据。<br>
◆ 提出编码智能体通过可执行程序进行几何推理与显式验证，增强空间关系判断的可靠性。<br>
◆ 整个框架无需任务特定训练或域内调优，即可跨多样场景实现零样本泛化。<br>
◆ 在挑战性3D基准上取得最先进性能，验证了多智能体协作设计在定位3D推理中的有效性。</p></td></tr>
<tr><td>2026.04.09</td><td><a href="https://arxiv.org/pdf/2604.07997">Few-Shot Incremental 3D Object Detection in Dynamic Indoor Environments</a> · <a href="https://github.com/zyrant/FI3Det">代码</a><p>本文针对动态室内环境中增量3D检测依赖新类大量标注的问题，提出FI3Det少样本增量3D检测框架，利用视觉语言模型学习未见类别知识以实现高效感知。<br>
◆ 在基阶段引入VLM引导的未知物体学习模块，利用VLM挖掘未知物体并提取2D语义特征与类无关3D边界框等综合表征。<br>
◆ 设计加权机制，根据空间位置和框内特征一致性对点级与框级特征贡献进行重加权，以缓解表征噪声。<br>
◆ 提出门控多模态原型印记模块，由对齐的2D语义与3D几何特征构建类别原型并计算分类分数，再通过多模态门控融合实现新物体检测。<br>
◆ 作为首个少样本增量3D目标检测框架，在ScanNet V2和SUN RGB-D上建立批处理与序列两种评估设置，实验结果一致且显著优于基线方法。</p></td></tr>
<tr><td>2026.03.25</td><td><a href="https://arxiv.org/pdf/2603.24684">KitchenTwin: Semantically and Geometrically Grounded 3D Kitchen Digital Twins</a><p>本文针对具身智能训练中稀疏单目视频重建的点云存在尺度模糊与坐标不一致、难以与局部物体网格可靠融合的问题，提出尺度感知的三维融合框架KitchenTwin，将视觉定位的物体网格与Transformer预测的全局点云配准，构建度量一致的数字孪生。<br>
◆ 提出VLM引导的几何锚点机制，通过视觉语言模型恢复真实世界度量尺度，解决跨网络坐标失配的根本问题。<br>
◆ 设计几何感知配准流程，显式引入重力对齐的竖直方向估计、曼哈顿世界结构约束和无碰撞局部优化，保证融合结果的物理合理性。<br>
◆ 在真实室内厨房环境中验证，跨网络物体对齐精度和几何一致性均有提升，下游的多基元拟合与度量测量任务受益。<br>
◆ 开源了带度量尺度、语义定位和配准物体网格标注的室内数字孪生数据集，为后续研究提供基准。</p></td></tr>
<tr><td>2026.03.24</td><td><a href="https://arxiv.org/pdf/2603.23676">Grounding Vision and Language to 3D Masks for Long-Horizon Box Rearrangement</a><p>本文针对仅依赖视觉观测、自然语言目标欠指定的多步3D箱子重排长程规划问题，提出将长程规划建模为成对3D掩码的序列反应式预测方法RAMP-3D。<br>
◆ 方法核心是把规划转化为对“选哪个物体”掩码和“放到哪个目标区域”掩码的逐步反应式预测，直接连接语言指代与3D几何。<br>
◆ 扩展现有3D视觉语言 grounding 模型，使其处理RGB-D观测与自然语言任务描述，反应式生成多步抓取放置动作。<br>
◆ 相比依赖脆弱关系符号化的符号规划器和2D VLM直接生成动作序列的方案，该方法能更好应对多物体、复杂3D几何与隐式语义约束。<br>
◆ 在仓库风格环境的11种任务变体、1至30个箱子及多样语言约束下评测，长程重排成功率达79.5%，显著优于2D VLM基线。<br>
◆ 结果确立了基于掩码的反应式策略作为符号流水线替代方案在长程3D规划中的潜力。</p></td></tr>
<tr><td>2026.03.18</td><td><a href="https://arxiv.org/pdf/2603.18002">Loc3R-VLM: Language-based Localization and 3D Reasoning with Vision-Language Models</a> · <a href="https://kevinqu7.github.io/loc3r-vlm">代码</a><p>本文针对多模态大模型在空间理解与视角感知推理上的不足，提出Loc3R-VLM框架，从单目视频输入为2D视觉语言模型赋予3D理解能力。<br>
◆ 方法上借鉴人类空间认知，采用两个联合目标：全局布局重建以构建场景结构的整体表征，显式情境建模以锚定自我中心视角，为感知与语言提供直接的3D空间监督。<br>
◆ 为保证几何一致性与度量尺度对齐，利用预训练3D基础模型提取的轻量级相机位姿先验。<br>
◆ 在基于语言的目标定位任务上取得最先进性能，并在情境化与通用3D问答基准上超越现有2D及视频方法，验证了该空间监督框架可实现强3D理解。</p></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2603.09079">GST-VLA: Structured Gaussian Spatial Tokens for 3D Depth-Aware Vision-Language-Action Models</a><p>GST-VLA针对现有VLA模型仅用2D patch token、缺乏内在几何结构的问题，提出以各向异性3D高斯基元构建结构化空间表示并结合深度感知思维链推理的方法。<br>
◆ 提出高斯空间分词器GST，将冻结的稠密深度与语义patch特征转换为128个3D高斯基元，每个由度量残差均值、对数尺度协方差和学习不透明度参数化，协方差特征结构编码局部表面朝向，不透明度提供逐基元几何置信度。<br>
◆ 采用带可学习查询的空间注意力池化，将固定token预算集中到几何显著区域而非均匀分布。<br>
◆ 提出3D深度感知思维链DA-CoT，以3D物体定位、抓取可供性接触几何、成对度量距离和粗SE(3)路点为显式生成目标监督训练，并在每个VLM transformer块加入交叉注意力子层以直接访问原始256基元高斯场。<br>
◆ 设计300M参数流匹配动作专家，含混合专家前馈子层，通过双交叉注意力融合VLM隐状态与DA-CoT输出，以条件ODE积分解码7自由度增量动作块，并以流匹配、思维链和深度三项复合损失分三阶段渐进训练。<br>
◆ 在LIBERO上达96.4%（+2.0%），在SimplerEnv上达80.2%（+5.4%），消融实验证实各GST组件、各DA-CoT思维及各训练阶段均有独立且协同的增益，且提升集中于精度要求高的任务。</p></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2510.16410">REALM: An MLLM-Agent Framework for Open World 3D Reasoning Segmentation and Editing on Gaussian Splatting</a> · <a href="https://ChangyueShi.github.io/REALM">代码</a><p>本文针对现有3D分割方法难以理解基于推理的模糊指令、而2D视觉语言模型缺乏内在3D空间理解的问题，提出REALM——一个无需大量3D专用后训练即可实现开放世界推理分割的MLLM智能体框架。<br>
◆ 方法核心是直接在3D高斯泼溅表示上分割，利用其逼真新视角渲染能力适配MLLM理解。<br>
◆ 提出全局到局部空间定位策略：先并行输入多张全局视图做粗定位并聚合响应，再合成近景新视角做细粒度局部分割，得到准确一致的3D掩码。<br>
◆ 在LERF、3D-OVS及新提出的REALM3D基准上，对显式和隐式指令均取得显著性能。<br>
◆ 框架还无缝支持物体移除、替换和风格迁移等3D交互任务，体现实用性与通用性。</p></td></tr>
<tr><td>2026.03.08</td><td><a href="https://arxiv.org/pdf/2603.07660">Holi-Spatial: Evolving Video Streams into Holistic 3D Spatial Intelligence</a><p>本文针对现有3D空间理解数据集依赖人工标注、规模受限且存在领域鸿沟的问题，提出Holi-Spatial——首个从原始视频全自动构建的大规模空间感知多模态数据集及其数据策管流程。<br>
◆ 提出全自动数据构建管线，无需人工干预即可从原始视频生成空间感知多模态数据，支持从3DGS重建与渲染深度图到对象级与关系级语义标注的多层次空间监督。<br>
◆ 构建Holi-Spatial-4M，包含12K优化3DGS场景、1.3M二维掩码、320K三维边界框、320K实例描述、1.2M三维定位实例及1.2M空间QA对，覆盖几何、关系与语义推理任务。<br>
◆ 在ScanNet、ScanNet++和DL3DV等数据集上，数据策管质量显著优于现有前馈与逐场景优化方法。<br>
◆ 使用该数据集微调视觉语言模型进行空间推理任务，模型性能获得大幅提升。</p></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2510.07181">TIGeR: Tool-Integrated Geometric Reasoning in Vision-Language Models for Robotics</a><p>针对视觉语言模型在机器人任务中几何推理精度不足、无法利用深度与标定等度量信息的问题，论文提出TIGeR框架，将模型从感知估计器转变为可通过外部工具执行精确计算的几何计算机。<br>
◆ 方法核心是让模型识别几何推理需求、生成计算代码并调用专用库完成精确运算，而非在神经网络内部强行内化复杂几何操作。<br>
◆ 构建了TIGeR-300K数据集，覆盖点变换、位姿估计与空间兼容性验证，包含工具调用序列与中间计算过程。<br>
◆ 采用监督微调加强化微调的两阶段训练流程，并提出分层奖励设计以优化工具调用行为。<br>
◆ 在几何推理基准上取得SOTA性能，并在真实机器人操作任务中实现厘米级精度。</p></td></tr>
<tr><td>2026.03.02</td><td><a href="https://arxiv.org/pdf/2509.24385">Vid-LLM: A Compact Video-based 3D Multimodal LLM with Reconstruction-Reasoning Synergy</a><p>本文针对现有3D多模态大模型依赖3D数据输入、可扩展性与泛化性受限的问题，提出Vid-LLM，一种直接处理视频输入而无需外部3D数据的紧凑型3D多模态大模型。<br>
◆ 方法上直接利用几何先验提升场景感知性能，实现重建与推理的协同。<br>
◆ 设计跨任务适配器CTA模块，将3D几何先验与视觉语言表示紧凑对齐。<br>
◆ 引入度量深度模型，从重建结果中恢复真实尺度几何，保证几何一致性与完整性。<br>
◆ 采用两阶段蒸馏优化策略微调模型，实现快速收敛并稳定训练。<br>
◆ 在3D问答、3D密集描述和3D视觉定位等多项基准上验证了有效性，展现优越的多任务能力。</p></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06041">Predicting Camera Pose from Perspective Descriptions for Spatial Reasoning</a><p>论文针对多模态大模型在多视角空间推理中难以建立跨视角3D一致理解并推理新视角的问题，提出姿态感知多图框架CAMCUE，以相机姿态作为跨视角融合与新视角推理的显式几何锚点。<br>
◆ 将每个视角的姿态注入视觉token，实现姿态感知的跨视角特征融合。<br>
◆ 将自然语言视角描述直接定位到目标相机姿态，避免测试时耗时的搜索匹配。<br>
◆ 生成姿态条件下的想象目标视图，辅助回答视角转换问题。<br>
◆ 构建CAMCUE-DATA数据集，含27,668条训练和508条测试实例，并提供人工标注视角描述以评估对自然语言的泛化。<br>
◆ 总体准确率提升9.06%，从自然语言描述预测目标姿态的旋转20°内准确率超90%、平移误差在0.5阈值内，推理时间由256.6秒降至1.45秒。</p></td></tr>
<tr><td>2026.02.05</td><td><a href="https://arxiv.org/pdf/2602.05570">TangramSR: Can Vision-Language Models Reason in Continuous Geometric Space?</a><p>论文针对视觉语言模型在连续几何空间推理中的系统性失败问题，提出受人类认知启发的测试时自精炼框架TangramSR，结合上下文学习与奖励引导反馈回路来迭代优化预测。<br>
◆ 方法核心是免训练的验证器-精炼器智能体，通过递归精炼循环依据几何一致性反馈迭代修正预测，无需任何参数更新。<br>
◆ 在五类代表性视觉语言模型上的实验显示，单块任务平均IoU仅0.41，两块组合任务降至0.23，远低于儿童水平。<br>
◆ 通过上下文学习与奖励反馈循环的测试时自精炼，中等三角形案例的IoU从0.63提升至0.932。<br>
◆ 该工作证明引入人类启发的迭代精炼机制能显著增强视觉语言模型的连续几何推理能力，推动自改进AI从理论走向实践。</p></td></tr>
<tr><td>2026.02.03</td><td><a href="https://arxiv.org/pdf/2602.03361">Z3D: Zero-Shot 3D Visual Grounding from Images</a> · <a href="https://github.com/col14m/z3d">代码</a><p>本文针对仅依赖多视角图像、无需几何监督或物体先验的零样本3D视觉定位问题，提出通用定位流程Z3D。<br>
◆ 方法可灵活处理多视角图像，并可选择性地融合相机位姿与深度图。<br>
◆ 识别出先前零样本方法导致性能显著下降的关键瓶颈，并针对性地加以解决。<br>
◆ 采用最先进的零样本3D实例分割方法生成高质量3D边界框候选。<br>
◆ 通过基于提示的分割进行高级推理，充分利用现代视觉语言模型的全部能力。<br>
◆ 在ScanRefer和Nr3D基准上实验表明，该方法在零样本方法中达到最先进性能。</p></td></tr>
<tr><td>2026.01.28</td><td><a href="https://arxiv.org/pdf/2509.09332">OmniEVA: Embodied Versatile Planner via Task-Adaptive 3D-Grounded and Embodiment-aware Reasoning</a><p>OmniEVA针对现有MLLM具身系统存在的几何适应性不足与具身约束缺失两大问题，提出了一种通过任务自适应3D grounding和具身感知推理实现多功能具身规划的方法。<br>
◆ 提出任务自适应3D grounding机制，通过门控路由器根据上下文需求对3D融合进行显式选择性调控，实现面向多样具身任务的上下文感知3D定位。<br>
◆ 提出具身感知推理框架，将任务目标与具身约束共同纳入推理循环，使规划决策兼具目标导向性与实际可执行性。<br>
◆ 在多个具身推理任务上取得最先进的通用具身推理性能。<br>
◆ 在广泛下游场景中展现出强泛化能力，并通过所提出的基础任务与复合任务基准验证了其稳健且多功能的规划能力。</p></td></tr>
<tr><td>2026.01.16</td><td><a href="https://arxiv.org/pdf/2601.11442">Map2Thought: Explicit 3D Spatial Reasoning via Metric Cognitive Maps</a><p>论文针对3D视觉语言模型缺乏显式可解释空间推理的问题，提出Map2Thought框架，通过度量认知地图与认知思维链实现可解释的3D空间推理。<br>
◆ 提出Metric-CogMap统一空间表征，融合离散网格用于关系推理与连续度量尺度表示用于精确几何理解。<br>
◆ 提出Cog-CoT在Metric-CogMap基础上通过向量运算、包围盒距离和遮挡感知外观顺序等确定性操作进行显式几何推理，生成可解释的推理轨迹。<br>
◆ 实验表明该方法仅用一半监督数据即达59.9%准确率，接近全数据训练的60.9%基线。<br>
◆ 在VSI-Bench上于10%、25%、50%训练子集下分别持续超越最先进方法5.3%、4.8%和4.0%。</p></td></tr>
<tr><td>2025.12.25</td><td><a href="https://arxiv.org/pdf/2512.21641">TrackTeller: Temporal Multimodal 3D Grounding for Behavior-Dependent Object References</a><p>本文针对动态3D驾驶场景中依赖近期运动或短期交互的行为指代对象难以仅凭静态外观与几何解析的问题，提出TrackTeller时序多模态3D grounding框架，统一融合LiDAR-图像、语言条件解码与时序推理。<br>
◆ 构建与文本语义对齐的共享UniScene表示，实现LiDAR与图像融合的场景级语义统一。<br>
◆ 生成语言感知的3D候选提案，将自然语言指代直接映射到三维候选对象。<br>
◆ 利用运动历史和短期动态信息对grounding决策进行时序精化，从而解析行为相关指代。<br>
◆ 在NuPrompt基准上持续优于强基线，平均多目标跟踪准确率相对提升70%。<br>
◆ 虚警频率降低3.15至3.4倍，验证了时序多模态融合对语言grounding跟踪的有效性。</p></td></tr>
<tr><td>2025.12.10</td><td><a href="https://arxiv.org/pdf/2512.09215">View-on-Graph: Zero-shot 3D Visual Grounding via Vision-Language Reasoning on Scene Graphs</a><p>本文针对零样本3D视觉定位中现有VLM+SI范式将空间信息编码为纠缠视觉输入、难以有效利用空间语义关系的问题，提出VLM x SI新范式及View-on-Graph方法。<br>
◆ 将3D空间信息外化为多模态多层场景图，使VLM能按需增量检索所需线索，而非一次性处理混杂视觉线索。<br>
◆ VLM作为主动智能体在场景图上选择性访问必要线索并逐步推理，降低推理难度并生成透明可解释的定位轨迹。<br>
◆ 通过结构化场景图组织3D上下文，提升空间与语义连贯性，避免密集纠缠视觉输入对VLM推理的干扰。<br>
◆ 主动探索场景图自然产生逐步推理痕迹，实现可解释的零样本3D视觉定位。<br>
◆ 大量实验表明VoG达到零样本3DVG最先进性能，验证结构化场景探索是推进零样本3DVG的有效策略。</p></td></tr>
<tr><td>2025.12.09</td><td><a href="https://arxiv.org/pdf/2512.08860">Tri-Bench: Stress-Testing VLM Reliability on Spatial Reasoning under Camera Tilt and Object Interference</a><p>本文针对视觉语言模型在真实场景变化下几何推理可靠性不足的问题，提出Tri-Bench基准，用平面三角形问题隔离相对几何推理，并施加相机倾斜与物体干扰两类压力因素进行评测。<br>
◆ 构建了紧凑的三角形推理基准，覆盖二值与连续目标共六类简单任务，并设计固定提示词含方框护栏以测试可验证性与可控性。<br>
◆ 评测四个近期VLM发现总体3D真值准确率仅约69%（最高75%、最低64%），而同一回答与图像平面2D投影更吻合，平均约72%。<br>
◆ 四个模型在少数形状类别（等边、等腰、直角三角形）上准确率均跌至约0%，显示严重的类别偏置。<br>
◆ 相机倾斜使整体准确率下降约4.1%，表明模型未能利用提示中显式的参考系线索而默认依赖2D图像平面线索。<br>
◆ 物体干扰对VLM准确率无显著影响，说明场景上下文干扰并非主要失效来源。</p></td></tr>
<tr><td>2025.12.01</td><td><a href="https://arxiv.org/pdf/2512.01223">S$^2$-MLLM: Boosting Spatial Reasoning Capability of MLLMs for 3D Visual Grounding with Structural Guidance</a><p>本文针对现有MLLM在3D视觉定位中依赖视角相关点云渲染导致效率低、空间推理受限的问题，提出S²-MLLM框架，通过隐式空间推理增强MLLM的3D空间理解能力。<br>
◆ 提出空间引导策略，利用前馈3D重建的结构感知能力，使模型在训练中习得3D结构理解，从而无需低效点云重建即可隐式推理3D场景。<br>
◆ 设计结构增强模块（SE），先通过视图内与视图间注意力捕捉视图内依赖和跨视图对应关系。<br>
◆ SE进一步融合多级位置编码，将视觉表征与空间位置及视角信息关联，实现更准确的结构理解。<br>
◆ 在ScanRefer、Nr3D和Sr3D数据集上取得显著优于现有方法的性能，同时兼顾泛化性与效率。<br>
◆ 整体框架统一了性能、泛化与效率，为MLLM的3D视觉定位提供了高效隐式推理新思路。</p></td></tr>
<tr><td>2025.12.01</td><td><a href="https://arxiv.org/pdf/2511.01755">3EED: Ground Everything Everywhere in 3D</a><p>针对现有3D视觉定位基准局限于室内、单平台和小规模的问题，本文提出3EED，一个涵盖车辆、无人机和四足平台RGB与LiDAR数据的多平台多模态3D定位基准。<br>
◆ 数据集包含超过128,000个物体和22,000条经验证的指代表达，覆盖多样户外场景，规模达现有数据集的10倍。<br>
◆ 提出可扩展标注流程，结合视觉语言模型提示与人工验证，确保高质量空间定位标注。<br>
◆ 提出平台感知归一化和跨模态对齐技术以支持跨平台学习，并建立域内与跨平台评测协议。<br>
◆ 实验揭示显著性能差距，凸显通用3D定位的挑战与机遇。<br>
◆ 数据集与评测工具包已公开发布，推动语言驱动的3D具身感知研究。</p></td></tr>
<tr><td>2025.10.28</td><td><a href="https://arxiv.org/pdf/2506.04897">From Objects to Anywhere: A Holistic Benchmark for Multi-level Visual Grounding in 3D Scenes</a><p>论文针对3D视觉定位局限于物体级、缺乏对场景中任意空间指代表达的评估问题，提出了Anywhere3D-Bench这一涵盖多层级3D视觉定位的整体基准。<br>
◆ 构建了包含2,886对指代表达-3D边界框的基准，覆盖人类活动区域、物体之外的空置空间、场景中单个物体以及细粒度物体部件四个定位层级。<br>
◆ 系统评估了多种当前最优的3D视觉定位方法以及大语言模型和多模态大模型在该基准上的表现。<br>
◆ 实验发现空间级和部件级定位挑战最大：空间级需要建模3D空间中的距离与空间关系等综合空间推理能力，部件级需要细粒度的物体组成感知能力。<br>
◆ 即使表现最好的Google Gemini-2.5-Pro和OpenAI o3，在空间级任务上准确率仅约30%、部件级约40%，显著低于区域级和物体级任务。<br>
◆ 结果揭示了当前模型在理解和推理物体级语义之外的3D场景能力上存在关键缺口。</p></td></tr>
<tr><td>2025.10.20</td><td><a href="https://arxiv.org/pdf/2510.18054">HouseTour: A Virtual Real Estate A(I)gent</a><p>本文提出HouseTour，旨在从现有3D空间的图像集合中生成空间感知的相机轨迹与自然语言摘要，解决现有视觉语言模型几何推理能力不足的问题。<br>
◆ 方法核心是利用扩散过程在已知相机位姿约束下生成平滑视频轨迹，并将轨迹信息融入VLM以实现3D grounding的描述生成。<br>
◆ 采用3D Gaussian splatting沿轨迹渲染新视角以合成最终视频，实现高质量视频创建。<br>
◆ 发布了HouseTour数据集，包含1200多个带相机位姿、3D重建和房产描述的房屋导览视频，支撑该任务研究。<br>
◆ 实验表明将3D相机轨迹纳入文本生成过程可优于各任务独立处理的方法，并提出了新的联合评估指标以衡量端到端性能。<br>
◆ 该工作可实现无需专业设备与技能的自动化专业级房产与旅游视频生成。</p></td></tr>
<tr><td>2025.10.19</td><td><a href="https://arxiv.org/pdf/2510.17034">Where, Not What: Compelling Video LLMs to Learn Geometric Causality for 3D-Grounding</a><p>本文针对多模态3D定位中视觉语言模型存在严重“2D语义偏差”、过度依赖2D图像特征而忽视3D几何输入的问题，提出名为What-Where表示重构（W2R2）的训练框架，通过解耦表示学习和针对性捷径抑制来重塑模型内部空间。<br>
◆ 该方法将2D特征指定为“What”语义识别的语义信标，将3D特征指定为“Where”定位的空间锚点，实现精确3D定位且无需修改推理架构。<br>
◆ 核心组件包括双目标损失函数，其中对齐损失用适配的交叉熵监督融合预测以促进多模态协同。<br>
◆ 伪标签损失通过基于间隔的机制惩罚过度有效的2D主导伪输出，从而抑制模型走捷径。<br>
◆ 在ScanRefer和ScanQA数据集上的实验表明，W2R2显著提升了定位精度和鲁棒性，尤其在杂乱户外场景中效果突出。</p></td></tr>
<tr><td>2025.10.14</td><td><a href="https://arxiv.org/pdf/2504.08307">DSM: Constructing a Diverse Semantic Map for 3D Visual Grounding</a><p>本文针对现有3D视觉定位方法或仅依赖几何视觉线索、或缺乏复杂推理所需多维属性的问题，提出多样化语义地图（DSM）框架，用VLM衍生的外观、物理属性和可供性等语义丰富几何模型。<br>
◆ 核心创新是DSM场景表示：通过时序滑动窗口融合多视角观测在线构建，形成持久且全面的世界模型。<br>
◆ 提出DSM-Grounding新范式，将定位从自由形式的VLM查询转变为语义丰富地图上的结构化推理，显著提升准确性与可解释性。<br>
◆ 在ScanRefer基准上取得IoU@0.5总体准确率59.06%的最优结果，超越其他方法10%。<br>
◆ 语义分割任务中DSM达到67.93%的F-mIoU，优于包括特权基线在内的所有对比方法。<br>
◆ 在实体机器人上成功部署于复杂导航与抓取任务，验证了框架在真实场景中的实用价值。</p></td></tr>
<tr><td>2025.09.12</td><td><a href="https://arxiv.org/pdf/2503.08336">Talk2PC: Enhancing 3D Visual Grounding through LiDAR and Radar Point Clouds Fusion for Autonomous Driving</a> · <a href="https://github.com/GuanRunwei/TPCNet">代码</a><p>本文针对现有3D视觉定位主要依赖2D视觉语言模型、缺乏深度与运动信息的问题，提出TPCNet，首次以提示引导的点云传感器组合范式融合激光雷达与4D毫米波雷达实现室外3D视觉定位。<br>
◆ 创新性地将激光雷达的细粒度3D几何信息与4D毫米波雷达的速度、运动趋势和反射强度相结合，为自然语言查询提供更灵活的定位条件。<br>
◆ 设计两阶段异构模态自适应融合范式，先通过双向智能体交叉注意力（BACA）用文本特征查询两类传感器特征，再以动态门控图融合（DGGF）模块定位查询关注的感兴趣区域。<br>
◆ 提出基于距自车最近物体边缘的C3D-RECHead，进一步提升定位精度。<br>
◆ 在Talk2Radar和Talk2Car数据集上取得最先进性能，验证了模型及各模块的有效性，并开源代码。</p></td></tr>
<tr><td>2025.09.08</td><td><a href="https://arxiv.org/pdf/2503.13111">MM-Spatial: Exploring 3D Spatial Understanding in Multimodal LLMs</a><p>本文针对多模态大模型在3D空间推理上的不足，利用大规模高质量室内3D场景数据与开放集标注，提出新的监督微调数据集和评测基准。<br>
◆ 构建Cubify Anything VQA数据集，覆盖空间关系预测、度量尺寸与距离估计、3D定位等多样空间任务。<br>
◆ 基于该数据训练通用多模态模型MM-Spatial，在3D空间理解基准（含自建基准）上取得最先进性能。<br>
◆ 引入度量深度和多视角输入可进一步提升3D理解效果。<br>
◆ 仅靠数据即可使模型获得与专用单目深度估计模型相当的深度感知能力。</p></td></tr>
<tr><td>2025.08.30</td><td><a href="https://arxiv.org/pdf/2509.00465">Embodied Spatial Intelligence: from Implicit Scene Modeling to Spatial Reasoning</a><p>该论文提出“具身空间智能”概念，旨在解决机器人依据自然语言指令在真实世界中感知与行动的难题，主要方法是从场景表征与空间推理两个维度弥合大语言模型与物理具身之间的鸿沟。<br>
◆ 在感知层面，利用隐式神经模型构建鲁棒、可扩展且精确的场景表征，涵盖自监督相机标定、高保真深度场生成和大规模场景重建三项贡献。<br>
◆ 在空间推理层面，提出新颖的导航基准测试，用于评估大语言模型的空间能力。<br>
◆ 提出将语言 grounding 到三维空间的方法，增强模型对空间关系的理解。<br>
◆ 引入状态反馈机制，改善长时程决策中的空间推理表现。<br>
◆ 整体工作为机器人稳健感知环境并智能执行复杂语言指令奠定了基础。</p></td></tr>
<tr><td>2025.08.28</td><td><a href="https://arxiv.org/pdf/2508.20758">SeqVLM: Proposal-Guided Multi-View Sequences Reasoning via VLM for Zero-Shot 3D Visual Grounding</a> · <a href="https://github.com/JiawLin/SeqVLM">代码</a><p>本文针对零样本3D视觉定位中单视图推理空间受限及上下文缺失与细节退化的问题，提出SeqVLM框架，利用带空间信息的多视图真实场景图像进行目标物体推理。<br>
◆ 通过3D语义分割网络生成3D实例提案，并经语义过滤仅保留语义相关候选，减少无关干扰。<br>
◆ 提出提案引导的多视图投影策略，将候选提案投影到真实场景图像序列，在点云转图像过程中保留空间关系与上下文细节。<br>
◆ 设计动态调度机制，迭代处理序列查询提示，缓解VLM计算过载并发挥其跨模态推理能力识别文本指定物体。<br>
◆ 在ScanRefer和Nr3D基准上取得零样本最优性能，Acc@0.25分别达55.6%和53.2%，较此前方法提升4.0%和5.2%。<br>
◆ 推动了3D视觉定位向更强泛化性与真实场景适用性发展。</p></td></tr>
<tr><td>2025.08.28</td><td><a href="https://arxiv.org/pdf/2502.01401">Language-to-Space Programming for Training-Free 3D Visual Grounding</a><p>论文针对训练无关3D视觉定位中LLM/VLM方法耗时长、token成本高或精度不足的问题，提出语言到空间编程方法LaSP，通过LLM生成代码分析物体间3D空间关系实现免训练定位。<br>
◆ 方法核心是引入LLM生成的代码来解析3D空间关系，替代直接推理，提升空间关系理解能力。<br>
◆ 设计了自动评估与优化代码的流水线，对生成的代码进行迭代筛选和改进，保证定位质量。<br>
◆ 在Nr3D基准上达到52.9%准确率，位居训练无关方法前列。<br>
◆ 大幅降低定位时间和token消耗，在性能与效率之间取得较好平衡。</p></td></tr>
<tr><td>2025.08.26</td><td><a href="https://arxiv.org/pdf/2508.19165">Dual Enhancement on 3D Vision-Language Perception for Monocular 3D Visual Grounding</a><p>本文针对单目3D视觉定位中预训练语言模型对文本数值量纲不敏感、3D理解薄弱的问题，提出3D文本增强与文本引导几何增强两种方法以提升3D感知能力。<br>
◆ 发现文本嵌入对数值大小敏感却忽略测量单位，等距映射不同单位会导致性能严重下降，揭示语言模型3D理解不足。<br>
◆ 提出3D文本增强（3DTE）预处理方法，通过增强文本查询中距离描述符的多样性，改善模型对不同单位映射关系的理解。<br>
◆ 提出文本引导几何增强（TGE）模块，将基础文本特征投影到几何一致空间，再用增强后的文本特征精确引导几何特征注意力。<br>
◆ 在Mono3DRefer数据集上通过大量对比与消融实验验证，方法显著优于先前工作，在Far场景取得11.94%的准确率提升并达到新SOTA。</p></td></tr>
<tr><td>2025.08.26</td><td><a href="https://arxiv.org/pdf/2312.09625">Weakly-Supervised 3D Visual Grounding based on Visual Language Alignment</a><p>本文针对3D视觉定位中需大量边界框标注的问题，提出弱监督方法3D-VLA，基于视觉语言对齐实现文本到3D目标的定位。<br>
◆ 利用大规模视觉语言模型对齐文本与2D图像的语义能力，结合2D图像与3D点云的自然对应关系，隐式构建文本与3D点云的对应，训练中无需细粒度框标注。<br>
◆ 推理阶段仅凭学习到的文本-3D对应即可将文本查询定位到3D目标物体，无需2D图像输入。<br>
◆ 是首个引入大规模视觉语言模型以弱监督方式研究3D视觉定位的工作。<br>
◆ 在ReferIt3D和ScanRefer数据集上的大量实验表明，该方法达到与全监督方法相当甚至更优的结果。</p></td></tr>
<tr><td>2025.08.15</td><td><a href="https://arxiv.org/pdf/2504.18684">SORT3D: Spatial Object-centric Reasoning Toolbox for Zero-Shot 3D Grounding Using Large Language Models</a> · <a href="https://github.com/nzantout/SORT3D">代码</a><p>本文针对三维环境中指代语言理解和零样本物体定位难题，提出SORT3D方法，融合二维物体属性、基于启发式的空间推理工具箱与大语言模型序列推理能力。<br>
◆ 方法利用二维数据中的丰富物体属性，结合空间关系与属性进行三维定位，无需文本到三维的训练数据即可零样本迁移到未见环境。<br>
◆ 核心创新是将启发式空间推理工具箱与LLM的序列推理能力相结合，实现以物体为中心的空间推理。<br>
◆ 在需要复杂视角依赖推理的零样本定位任务上，于两个基准测试中达到最先进性能。<br>
◆ 在两类自动驾驶车辆上实现实时运行，并验证了该方法可用于未见真实环境中的物体目标导航。<br>
◆ 系统流水线源代码已公开，促进了可复现与后续研究。</p></td></tr>
<tr><td>2025.07.21</td><td><a href="https://arxiv.org/pdf/2507.15428">EgoPrune: Efficient Token Pruning for Egomotion Video Reasoning in Embodied Agent</a><p>本文针对第一人称视角（自运动）视频推理中视觉语言模型计算开销过大的问题，提出免训练的词元剪枝方法EgoPrune，利用自运动视频的时空连续性与运动约束提升推理效率。<br>
◆ 方法包含三个组件：基于EmbodiedR改进的关键帧选择器实现时间高效采样，透视感知冗余过滤（PARF）通过视角变换对齐视觉词元并去除冗余，基于最大边际相关（MMR）的词元选择器联合考虑视觉-文本相关性与帧内多样性。<br>
◆ 在两个自运动视频基准上，EgoPrune在各剪枝比例下均稳定优于现有免训练方法，同时显著降低FLOPs、内存占用与延迟。<br>
◆ 方法为免训练设计，无需额外微调即可适配现有视觉语言模型。<br>
◆ 在配备Jetson Orin NX 16GB边缘设备的具身智能体上完成部署，验证了其真实场景下的高效性与端侧自运动视频推理的适用性。</p></td></tr>
<tr><td>2025.07.09</td><td><a href="https://arxiv.org/pdf/2507.06719">A Neural Representation Framework with LLM-Driven Spatial Reasoning for Open-Vocabulary 3D Visual Grounding</a><p>论文针对现有语言场方法难以准确处理含空间关系查询（如“椅子上的书”）的问题，提出SpatialReasoner框架，通过LLM驱动的空间推理构建视觉属性增强的层次化特征场来实现开放词汇3D视觉定位。<br>
◆ 微调LLM以捕捉语言查询中的空间关系，显式推断目标、锚点和空间关系的指令，实现语言侧的空间推理。<br>
◆ 引入不透明度和颜色等视觉属性构建层次化特征场，结合蒸馏CLIP特征与SAM提取的掩码，实现场景侧的空间推理。<br>
◆ 按层次化方式查询特征场，依据语言查询中的空间关系定位目标3D实例。<br>
◆ 实验表明该框架可无缝集成到不同神经表征中，在3D视觉定位任务上超越基线模型并增强其空间推理能力。</p></td></tr>
<tr><td>2025.07.07</td><td><a href="https://arxiv.org/pdf/2501.01366">ViGiL3D: A Linguistically Diverse Dataset for 3D Visual Grounding</a><p>论文针对现有3D视觉定位数据集未能覆盖英语提示语全部语言多样性的问题，提出了一个语言分析框架并构建了诊断数据集ViGiL3D。<br>
◆ 该框架用于系统分析3DVG提示的语言模式，识别现有数据集在语言多样性上的不足。<br>
◆ ViGiL3D是一个面向3D场景的多样化语言视觉定位诊断数据集，用于评估方法在多样语言模式下的表现。<br>
◆ 数据集覆盖更广泛的英语提示类型，能够测试模型对分布外提示的理解能力。<br>
◆ 实验评估了现有开放词汇3DVG方法，发现它们在理解和定位更具挑战性的分布外提示目标方面尚不熟练。<br>
◆ 结果表明当前方法离真实世界应用仍有差距，ViGiL3D为更全面评估3DVG语言理解能力提供了诊断工具。</p></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.13363">Just Add Geometry: Gradient-Free Open-Vocabulary 3D Detection Without Human-in-the-Loop</a> · <a href="https://github.com/atharv0goel/open-world-3D-det">代码</a><p>本文针对3D目标检测受限于狭窄类别体系和昂贵人工标注的问题，提出利用2D视觉语言模型与几何信息实现无需人工标注、无需训练的开放词汇3D检测方法。<br>
◆ 使用2D视觉语言检测器生成文本条件候选框，并用SAM分割后结合相机几何与LiDAR或单目伪深度反投影到3D空间。<br>
◆ 提出基于DBSCAN聚类和旋转卡壳的几何膨胀策略，无需训练即可推断3D边界框。<br>
◆ 构建Pseudo-nuScenes数据集，通过雾增强和仅RGB输入模拟恶劣真实场景。<br>
◆ 实验表明该方法在LiDAR和纯RGB-D等多种设置下均取得有竞争力的定位性能，且保持免训练和开放词汇特性。<br>
◆ 开源代码与资源，凸显2D基础模型在可扩展3D感知中的潜力。</p></td></tr>
<tr><td>2025.06.27</td><td><a href="https://arxiv.org/pdf/2506.21924">SPAZER: Spatial-Semantic Progressive Reasoning Agent for Zero-shot 3D Visual Grounding</a><p>论文针对零样本3D视觉定位中现有方法偏重空间或语义单一模态的问题，提出SPAZER——一种融合空间与语义的渐进式推理智能体，由VLM驱动实现无需3D标注训练的鲁棒定位。<br>
◆ 方法首先整体分析场景并从最优视角生成3D渲染图，为后续推理提供全局空间理解。<br>
◆ 在此基础上进行锚点引导的候选筛选，实现潜在目标的粗粒度定位。<br>
◆ 进一步检索相关2D相机图像，通过3D-2D联合决策高效确定最佳匹配物体，桥接空间与语义推理流。<br>
◆ 在ScanRefer和Nr3D基准上显著超越此前最优零样本方法，准确率分别提升9.0%和10.9%。</p></td></tr>
<tr><td>2025.06.09</td><td><a href="https://arxiv.org/pdf/2406.09401">MMScan: A Multi-Modal 3D Scene Dataset with Hierarchical Grounded Language Annotations</a> · <a href="https://github.com/OpenRobotLab/EmbodiedScan">代码</a><p>本文针对现有3D场景数据集仅支持对象属性或对象间空间关系理解、缺乏层次化语言标注的问题，构建了首个大规模多模态3D场景数据集与基准MMScan，采用自顶向下从区域到对象、从单目标到多目标关系的标注流程。<br>
◆ 数据集涵盖109k个对象和7.7k个区域的1.4M条元标注描述，以及超过3.04M个用于3D视觉定位和问答基准的多样化样本。<br>
◆ 标注流程利用强大视觉语言模型通过精心设计的提示高效初始化标注，并引入人工在环修正以确保标注自然、准确和全面。<br>
◆ 在多个基准上评估代表性基线并分析其在不同方面的能力，揭示了未来需解决的关键问题。<br>
◆ 利用该高质量数据集训练先进3D视觉定位模型和大语言模型，在现有基准和野外评估中均取得显著性能提升。</p></td></tr>
<tr><td>2025.05.29</td><td><a href="https://arxiv.org/pdf/2412.04383">SeeGround: See and Ground for Zero-Shot Open-Vocabulary 3D Visual Grounding</a><p>本文针对传统3D视觉定位依赖标注数据和预定义类别、难以扩展的问题，提出零样本开放词汇框架SeeGround，利用2D视觉语言模型实现3D场景中的文本引导物体定位。<br>
◆ 将3D场景表示为查询对齐的渲染图像与空间增强文本描述的混合形式，弥合3D数据与2D视觉语言模型输入格式之间的差距。<br>
◆ 提出视角适应模块，动态选择与查询相关的视点进行图像渲染。<br>
◆ 提出融合对齐模块，将2D图像与3D空间描述结合以增强物体定位能力。<br>
◆ 在ScanRefer和Nr3D数据集上大幅超越现有零样本方法，分别比此前最优方法提升7.7%和7.1%。<br>
◆ 性能超过弱监督方法并媲美部分全监督方法，验证了其在复杂3D视觉定位任务中的有效性。</p></td></tr>
<tr><td>2025.05.28</td><td><a href="https://arxiv.org/pdf/2505.22429">Zero-Shot 3D Visual Grounding from Vision-Language Models</a><p>论文针对现有3D视觉定位依赖标注3D数据和预定义类别、难以扩展到开放世界的问题，提出SeeGround零样本框架，利用2D视觉语言模型绕过3D专用训练。<br>
◆ 提出混合输入格式，将查询对齐的渲染视图与空间增强文本描述配对，弥合2D与3D模态差距。<br>
◆ 设计视角适配模块，根据查询动态选择最优观察视角。<br>
◆ 设计融合对齐模块，整合视觉与空间信号以提升定位精度。<br>
◆ 在ScanRefer和Nr3D上分别超越现有零样本基线7.7%和7.1%。<br>
◆ 性能甚至可媲美全监督方法，在挑战性条件下展现强泛化能力。</p></td></tr>
<tr><td>2025.05.26</td><td><a href="https://arxiv.org/pdf/2503.22436">NuGrounding: A Multi-View 3D Visual Grounding Framework in Autonomous Driving</a><p>本文针对自动驾驶多视角3D视觉定位中语言指令粗粒度、3D几何推理与语言理解融合不足的问题，提出NuGrounding基准与融合多模态大模型理解能力和专用检测模型定位能力的新范式。<br>
◆ 构建了首个面向自动驾驶多视角3D视觉定位的大规模基准NuGrounding，并提出层级定位方法生成多层级指令，全面覆盖人类指令模式。<br>
◆ 提出将多模态大模型的指令理解能力与专用检测模型的精确定位能力无缝结合的新范式。<br>
◆ 引入两个解耦任务令牌和上下文查询来聚合3D几何信息与语义指令，并通过融合解码器优化空间—语义特征融合以实现精确定位。<br>
◆ 实验表明该方法显著优于代表性3D场景理解方法改编的基线，精确率达0.59、召回率达0.64，分别提升50.8%和54.7%。</p></td></tr>
<tr><td>2025.05.22</td><td><a href="https://arxiv.org/pdf/2505.16602">MEgoHand: Multimodal Egocentric Hand-Object Interaction Motion Generation</a><p>本文针对第一人称手物交互运动生成中视角不稳、自遮挡、透视畸变及依赖预定义3D物体先验等问题，提出多模态框架MEgoHand，从第一人称RGB、文本和初始手部姿态合成物理合理的手物交互运动。<br>
◆ 采用双层架构：高层“大脑”利用视觉语言模型从视觉文本上下文推断运动先验，并结合单目深度估计器实现物体无关的空间推理。<br>
◆ 低层采用基于DiT的流匹配策略生成细粒度轨迹，并引入时间正交滤波提升稳定性。<br>
◆ 设计数据整理范式，包含Inverse MANO Retargeting网络与虚拟RGB-D渲染器，构建了含335万RGB-D帧、2.4万次交互、1200个物体的统一数据集。<br>
◆ 在五个域内和两个跨域数据集上验证有效性，手腕平移误差降低86.9%，关节旋转误差降低34.1%。<br>
◆ 实验表明该方法能准确建模细粒度手部关节结构，并在多样场景中具备稳健泛化能力。</p></td></tr>
<tr><td>2025.05.13</td><td><a href="https://arxiv.org/pdf/2505.08725">Extending Large Vision-Language Model for Diverse Interactive Tasks in Autonomous Driving</a> · <a href="https://github.com/zc-zhao/DriveMonkey">代码</a><p>论文针对现有大视觉语言模型在自动驾驶中仅关注前视图和局部目标、缺乏2D-3D映射及3D定位与指令理解融合不足的问题，提出NuInteract数据集与DriveMonkey框架。<br>
◆ 构建NuInteract大规模数据集，包含超过150万组多视图图像-语言对，覆盖密集场景描述与多样交互任务。<br>
◆ 提出DriveMonkey框架，通过一系列可学习查询将大视觉语言模型与空间处理器无缝集成。<br>
◆ 空间处理器设计为即插即用组件，可用预训练3D检测器初始化以增强3D感知能力。<br>
◆ 实验表明DriveMonkey优于通用大视觉语言模型，在3D视觉定位任务上取得9.86%的显著提升。<br>
◆ 数据集与代码将开源发布，推动自动驾驶多视图交互理解研究。</p></td></tr>
<tr><td>2025.05.08</td><td><a href="https://arxiv.org/pdf/2505.04965">DenseGrounding: Improving Dense Language-Vision Semantics for Ego-Centric 3D Visual Grounding</a><p>本文针对自我中心3D视觉定位中稀疏点云与多视角图像融合导致细粒度视觉语义丢失、以及任意语言描述带来文本语义上下文有限的问题，提出DenseGrounding方法以增强视觉与文本语义。<br>
◆ 视觉方面提出层次化场景语义增强器，通过捕捉细粒度全局场景特征并促进跨模态对齐来保留密集语义。<br>
◆ 文本方面提出语言语义增强器，利用大语言模型在训练时提供丰富上下文和多样化语言描述。<br>
◆ 实验表明整体准确率显著优于现有方法，在完整数据集和mini子集上分别提升5.81%和7.56%，推进了该任务的最优水平。<br>
◆ 该方法在CVPR 2024自动驾驶大挑战多视角3D视觉定位赛道获得第一名及创新奖，验证了有效性与鲁棒性。</p></td></tr>
<tr><td>2025.05.06</td><td><a href="https://arxiv.org/pdf/2406.07113">Beyond Bare Queries: Open-Vocabulary Object Grounding with 3D Scene Graph</a> · <a href="https://linukc.github.io/BeyondBareQueries/">代码</a><p>论文针对现有CLIP式开放词汇方法难以处理含对象关系歧义的复杂查询问题，提出模块化方法BBQ，构建带度量和语义空间边的3D场景图，并以大语言模型作为人机接口进行演绎式场景推理。<br>
◆ 采用鲁棒的DINO驱动关联构建以3D对象为中心的地图，并用结合2D视觉语言模型的先进光线投射算法将对象描述为图节点。<br>
◆ 通过演绎式场景推理算法利用空间关系解析复杂查询，对含多个同类实体的场景尤为有效。<br>
◆ 在Replica和ScanNet上开放词汇3D语义分割达到零样本方法领先水平。<br>
◆ 在Sr3D+、Nr3D和ScanRefer基准上显著优于现有最优方法，实现复杂查询下的对象定位。<br>
◆ 设计选择与软件实现带来显著数据处理速度提升，可在机器人机载计算机上运行，适用于智能机器人应用。</p></td></tr>
<tr><td>2025.04.27</td><td><a href="https://arxiv.org/pdf/2504.15280">Seeing from Another Perspective: Evaluating Multi-View Understanding in MLLMs</a> · <a href="https://danielchyeh.github.io/All-Angles-Bench/">代码</a><p>本文针对多模态大模型在多视角几何一致性与跨视角对应上的不足，提出All-Angles Bench基准以系统评估其多视角场景推理能力。<br>
◆ 构建了覆盖90个真实场景、逾2100条人工精标注问答对的多视角基准，包含计数、属性识别、相对距离、相对方向、物体操作和相机位姿估计六类任务。<br>
◆ 任务设计专门考察模型的几何对应能力与跨视角信息一致对齐能力，而非仅高层语义推理。<br>
◆ 对包括Gemini-2.0-Flash、Claude-3.7-Sonnet和GPT-4o在内的27个代表性MLLM进行评测并与人类对比，发现模型与人类水平存在显著差距。<br>
◆ 深入分析表明MLLM在两处尤为薄弱：部分遮挡视角下的跨视角对应，以及粗粒度相机位姿的建立。<br>
◆ 结论指出需引入领域特定改进或模块以增强多视角感知，并公开了基准与项目资源。</p></td></tr>
<tr><td>2025.03.30</td><td><a href="https://arxiv.org/pdf/2503.23297">ReasonGrounder: LVLM-Guided Hierarchical Feature Splatting for Open-Vocabulary 3D Visual Grounding and Reasoning</a><p>本文针对开放词汇3D视觉定位与推理中依赖3D标注微调和掩码提案、难以处理多样语义与常识推理的问题，提出LVLM引导的分层3D特征高斯场框架ReasonGrounder。<br>
◆ 利用大视觉语言模型解释隐式语言指令，实现开放词汇的3D定位与推理。<br>
◆ 采用分层3D特征高斯场按物理尺度自适应分组，结合SAM的2D分割掩码和多视角CLIP嵌入选择高斯组，实现遮挡物体的精确定位。<br>
◆ 支持显式和隐式语言理解，并能在新颖遮挡视角下完成定位。<br>
◆ 贡献ReasoningGD数据集，包含超过1万个场景和200万条标注，用于评估开放词汇3D定位与遮挡下的非模态感知。<br>
◆ 实验表明ReasonGrounder在真实场景中显著提升了3D定位精度。</p></td></tr>
<tr><td>2025.03.17</td><td><a href="https://arxiv.org/pdf/2503.13185">3DAxisPrompt: Promoting the 3D Grounding and Reasoning in GPT-4o</a><p>本文针对多模态大模型在真实场景中3D理解能力不足的问题，提出了一种名为3DAxisPrompt的视觉提示方法，通过结合3D坐标轴与SAM分割掩码为GPT-4o等模型提供显式几何先验，将其2D定位与推理能力扩展至3D场景。<br>
◆ 方法核心是利用3D坐标轴和SAM生成的掩码构建视觉提示，向MLLM注入几何先验信息。<br>
◆ 系统研究了多种视觉提示格式，揭示了GPT-4o作为代表性MLLM在3D理解上的潜力与局限。<br>
◆ 构建了覆盖ScanRefer、ScanNet、FMB和nuScene四个数据集的评估环境，涵盖多种3D任务。<br>
◆ 大量定量与定性实验验证了方法的有效性，表明模型能借助提示有效感知真实场景中物体的3D位置。<br>
◆ 研究发现单一提示工程策略无法在所有3D任务上持续取得最优效果，凸显了结合提示工程利用MLLM进行3D视觉定位与推理的可行性。</p></td></tr>
<tr><td>2025.03.09</td><td><a href="https://arxiv.org/pdf/2503.06435">OV-SCAN: Semantically Consistent Alignment for Novel Object Discovery in Open-Vocabulary 3D Object Detection</a><p>本文针对开放词汇3D目标检测中因3D与2D特征对语义不一致导致跨模态对齐困难的问题，提出OV-SCAN框架以实现语义一致对齐的新颖物体发现。<br>
◆ 核心策略一：发现精确的3D标注，为新颖物体提供高质量的三维监督信号。<br>
◆ 核心策略二：过滤低质量或损坏的对齐特征对，有效应对源自3D标注、遮挡和分辨率三类噪声。<br>
◆ 通过在nuScenes数据集上的大量实验验证，OV-SCAN取得了当前最优的检测性能。<br>
◆ 整体上，该工作将传统3D检测器与视觉语言模型连接，通过双重策略提升了开放词汇3D检测的鲁棒性与准确性。</p></td></tr>
<tr><td>2025.02.27</td><td><a href="https://arxiv.org/pdf/2502.19247">ProxyTransformation: Preshaping Point Cloud Manifold With Proxy Attention For 3D Visual Grounding</a><p>本文针对第一人称3D视觉定位中点云冗余背景与噪声干扰目标流形结构、现有增强方法难以满足实时性的问题，提出Proxy Transformation方法以高效改善点云流形。<br>
◆ 提出Deformable Point Clustering识别目标区域的点云子流形，为后续变换提供结构化基础。<br>
◆ 设计Proxy Attention模块，利用多模态代理引导点云变换，实现文本与图像信息的协同调控。<br>
◆ 构建子流形变换生成模块：文本信息全局引导各子流形的平移向量以优化目标区域相对空间关系，图像信息引导子流形内部线性变换以细化局部流形。<br>
◆ 实验表明方法显著优于现有方法，简单目标提升7.49%、困难目标提升4.60%，同时注意力块计算开销降低40.6%。<br>
◆ 结果确立了第一人称3D视觉定位的新SOTA，验证了方法的有效性与鲁棒性。</p></td></tr>
<tr><td>2025.02.13</td><td><a href="https://arxiv.org/pdf/2502.08903">3D-Grounded Vision-Language Framework for Robotic Task Planning: Automated Prompt Synthesis and Supervised Reasoning</a><p>本文针对多模态大模型缺乏三维场景定位能力、识别精度低且易产生幻觉等问题，提出一种融合2D提示合成模块与小型语言模型监督的3D视觉语言机器人任务规划框架。<br>
◆ 方法核心是通过将2D图像映射到点云实现自动提示合成，使仅基于2D图像和文本训练的VLM无需人工干预即可自主提取精确3D空间信息，显著增强场景理解能力。<br>
◆ 引入小型语言模型对VLM输出进行监督，有效抑制幻觉并确保生成可靠、可执行的机器人控制代码。<br>
◆ 框架无需在新环境中重新训练，提升了成本效率与运行鲁棒性。<br>
◆ 实验表明该方法任务成功率达96.0%，优于其他方法；消融实验显示移除2D提示合成模块或输出监督模块会导致成功率下降67%，验证了两个模块的关键作用。</p></td></tr>
</tbody>
</table>

</details>

[2026-12](#m-2026-12) · [2026-11](#m-2026-11) · [2026-10](#m-2026-10) · [2026-09](#m-2026-09) · [2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06) · [2026-05](#m-2026-05) · [2026-04](#m-2026-04) · [2026-03](#m-2026-03) · [2026-02](#m-2026-02) · [2026-01](#m-2026-01) · [2025-12](#m-2025-12) · [2025-10](#m-2025-10) · [2025-09](#m-2025-09) · [2025-08](#m-2025-08) · [2025-07](#m-2025-07) · [2025-06](#m-2025-06) · [2025-05](#m-2025-05) · [2025-04](#m-2025-04) · [2025-03](#m-2025-03) · [2025-02](#m-2025-02)

<h2 id="m-2026-12">2026-12 · 26 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 26 篇</summary>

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
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.19038">ArcheOne-3D: Grounding Any 3D Object in the Wild</a> · <a href="https://github.com/ArcheOne-AI/ArcheOne-3D">代码</a><p>论文针对现有MLLM以2D为中心、难以支撑3D空间智能的问题，提出ArcheOne-3D——首个3D原生的MLLM，可将图像与自然语言指令直接映射为结构化3D边界框实现指令引导的3D目标定位。<br>
◆ 方法核心是将MLLM范式从2D图像-语言理解扩展到指令引导的3D目标定位，直接输出3D包围盒，并可引入深度输入增强空间感知。<br>
◆ 提出了四类基于自然语言指令的3D定位任务，并兼顾标签与2D提示等常规任务，覆盖语义推理与空间理解。<br>
◆ 构建了大规模数据集，含85.8万图像与深度图、469万3D框和850万指令-响应对，平均每图5.47个框。<br>
◆ 在七种指令类型和四个定位基准上，ArcheOne-3D优于专用单目3D定位模型和空间理解模型，展现出强指令理解与空间定位能力。<br>
◆ 基于该模型构建的VLA在RoboTwin2.0上成功率提升4.2%，体现了其向下游任务迁移的潜力。</p></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.14252">Follow the BEEP: Belief over Entities for Embodied Spatial Perception</a><p>论文提出BEEP，一种直接从RGB视图预测场景中实体状态分布的空间模型，解决具身空间感知中部分或完全不可见实体的度量估计问题。<br>
◆ 方法将场景状态建模为对实体的信念分布，根据查询指定物体、房间或相机集合，估计每个匹配实体的位置、尺寸和朝向等度量3D属性分布，即使实体仅部分可见或完全不可见。<br>
◆ 采用冻结的视觉语言模型智能体以该信念分布作为唯一接口进行空间推理和主动探索，分布扩散量化为估计不确定性，指导智能体何处查看及何时停止。<br>
◆ 模型仅用3D标注训练，在被动空间问答、无位姿RGB的3D定位、主动具身问答和目标导航等十三项基准中十二项领先。<br>
◆ 在新提出的BEEP-Bench及ReVSI、Multi3DRefer上分别超越最佳先前方法24.9、8.1和5.5个点。</p></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17323">Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding</a> · <a href="https://insait-institute.github.io/EvidenceThinker/">代码</a><p>论文针对视频空间推理中模型仅靠最终答案监督、易利用训练分布偏差而忽视视觉证据的问题，提出“Thinking with Spatial Evidence”框架，通过显式监督任务驱动的3D证据定位与基于该证据的空间推理来学习空间问答。<br>
◆ 将空间问答分解为两阶段：先由视觉语言模型预测逐帧带方向的3D边界框作为任务驱动对象实例，再利用估计的相机位姿对齐融合到统一参考坐标系。<br>
◆ 第二阶段让视觉语言模型同时基于视频和预测的3D证据回答问题，实现证据定位与证据条件下的空间推理共享同一几何证据。<br>
◆ 证据定位采用结构化输出监督与多视角重投影目标相结合，强制跨视角几何一致性。<br>
◆ 问答阶段通过思维链监督将几何计算规则蒸馏进回答模型，并联合视频、问题和边界框生成回答。<br>
◆ 相比仅直接回答的基线，模型在ReVSI上提升13.1分，表明直接监督空间答案背后的3D证据能让模型不仅答对，还能识别并推理空间证据。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.06802">GRACE-VLA: Geometry-Guided Rapid and Adaptive Contact-Aware Execution for Flow-Matching Vision-Language-Action Models</a><p>论文针对流匹配VLA模型在3D定位、快速去噪与执行节拍上彼此割裂的问题，提出GRACE-VLA几何引导框架，以单一仅依赖观测的正运动学锚点统一实现接触精度提升与自适应执行地平线控制。<br>
◆ 方法核心是构建与自适应地平线上界对齐的观测级正运动学锚点，在冻结VLM下仅用3000步学习、无需深度编码器或流蒸馏，并以零初始化加性残差注入以锐化接触精度、稳定少步去噪。<br>
◆ 推理阶段引入亚毫秒级CPU HorizonRouterMLP，复用同一锚点与第1步欧拉草稿，在接触附近收缩地平线、在自由空间延长地平线。<br>
◆ 在π0.5 RoboMimic上五基线中综合排名第一且头部开销仅0.50ms，四随机种子Square成功率提升5.25个百分点。<br>
◆ 在ToolHang的1.25mm单侧间隙任务中，零样本LIBERO校准的HorizonRouterMLP较固定h=10稳定提升13.50个百分点，同时VLM调用减少超三分之一。<br>
◆ 在Clean LIBERO上π0.5达到5.52倍加速、211.1Hz摊销吞吐与98.25%成功率（LIBERO-Long达100%），单张RTX 4090即可运行。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2512.16561">N3D-VLM: Native 3D Grounding Enables Accurate Spatial Reasoning in Vision-Language Models</a> · <a href="https://n3d-vlm.github.io/">代码</a><p>针对多数多模态模型缺乏度量三维空间中显式物体级定位、难以理解三维场景空间关系与深度线索的问题，论文提出N3D-VLM统一框架，直接从RGB-D输入预测完整三维边界框并以其作为空间推理的显式中间表示。<br>
◆ 方法上不同于传统端到端图像到答案的模型，先在被指称物体的度量三维空间中完成定位，再基于自身预测的框进行推理，实现可解释的结构化空间理解。<br>
◆ 构建可扩展的数据构造流程，利用深度估计将大规模二维标注提升到三维空间，得到的数据集规模超过现有最大单图像三维检测数据集六倍以上。<br>
◆ 同时生成携带几何推导链式思维推理的空间问答数据，用于联合监督三维定位与空间推理两种能力。<br>
◆ 方法在多种单目深度估计器和含噪深度输入下保持稳健。<br>
◆ 实验表明该统一框架在所设评测协议下取得对比方法中最优的定位性能，并在三个空间推理基准上优于所评估的基线。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.11709">WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild</a><p>本文针对现有单目3D检测器仅支持类别名、点、框等简单直接提示、难以处理自然语言中隐式指代与多约束组合的问题，提出WorldGround3D任意提示单目3D定位系统，输入图像与自由形式语言查询即可识别全部目标并预测其度量3D框。<br>
◆ 开发WorldGround3D-Engine，将3D检测标注转化为带验证目标集的指代与推理查询，构建超100万查询的训练集WorldGround3D-1M。<br>
◆ 构建WorldGround3D-Bench，含1.7万条人工审核查询，覆盖外观、空间指代、意图与组合推理四类任务。<br>
◆ 训练基于VLM的WorldGround3D模型，可解析视觉与语言提示并并行解码完整目标集合。<br>
◆ 在WorldGround3D-Bench上取得领先结果，较最强基线提升14.3 ODS。<br>
◆ 泛化到常规3D检测：在Omni3D上与SOTA的WildDet3D持平，在WildDet3D-Bench及零样本迁移至Argoverse 2和ScanNet上均超越后者。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.02737">MEANDER: Diagnosing and Bridging the Motion-Geometry Gap in Vision-Language Models</a> · <a href="https://raphoo.github.io/MEANDER/">代码</a><p>本文针对视觉语言模型在跨视角3D运动轨迹推理中依赖2D图像线索与外观捷径的“运动-几何鸿沟”问题，提出MEANDER渲染管线与MapMaker几何前端方法。<br>
◆ 构建MEANDER管线，同步渲染第三人称、自我中心与移动相机下的人类轨迹，生成12K问答基准MEANDER-bench和120K标注视频MEANDER-data，覆盖外观、新视角、域、自我-他人视角与渲染五类偏移。<br>
◆ 评测19个开源与闭源VLM发现明显分化：前沿模型在外观偏移下准确率超97%，但在相机与自我-他人视角变化下骤降，开源模型（4B-30B）跌至或低于随机水平，且所有模型偏好屏幕空间而非自我中心描述。<br>
◆ 提出MapMaker模块化前端，结合几何视觉工具与两个轻量探针，将地平面、图像平面或相机自我运动重建为结构化文本地图。<br>
◆ 零样本接入9个冻结VLM后，MEANDER平均准确率提升6.8个百分点，六个外部运动、导航与驾驶基准平均提升5.8个百分点。<br>
◆ LoRA微调在零样本地图基础上再提升MEANDER准确率6.8至12.7个百分点，数据与权重将公开。</p></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09691">Despa: Resolving Spatial Collapse in VLMs via Depth-Grounded Geometry</a><p>本文针对视觉语言模型因2D投影歧义与2D位置偏置导致的空间坍缩问题，提出深度 grounded 的空间VLM方法Despa。<br>
◆ 核心创新是注入深度几何信息，设计了几何位置嵌入GPE与深度感知旋转位置嵌入DoPE两种机制。<br>
◆ 构建了SpaDataset（170万QA对）与SpaBench（2051个QA），覆盖三个难度等级和十个子任务，是目前最大的细粒度度量空间推理训练语料与评测套件。<br>
◆ 微调后的Despa-4B在SpaBench上比Qwen3-VL-235B-A22B高27.9%、比GPT-5.2高31.1%，全面超越通用、闭源与专用VLM。<br>
◆ 模型可泛化到MSMU（66.3%）、RefSpatial-U（42.4%）和多帧VSI-Bench（66.0%），并能稳定提升LLaVA-1.5、Qwen2.5-VL与Qwen3-VL等骨干。<br>
◆ 仅用4B规模模型即达成上述性能，验证了深度几何注入对解决空间坍缩的有效性与可扩展性。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03339">QGround: Condition-Wise Evidence Aggregation for 3D Grounding with 2D VLMs</a> · <a href="https://github.com/fereenwong/QGround">代码</a><p>论文针对2D视觉语言模型用于3D定位时如何将图像级证据转化为3D物体决策的决策建模问题，提出以条件化证据聚合重构该任务，并给出免训练的QGround实现。<br>
◆ 方法原则一：使用以物体为中心的自然图像而非渲染的候选图像作为视觉输入。<br>
◆ 方法原则二：将指代表达逐条件读取（类别、属性、关系线索），而非作为整体查询处理。<br>
◆ 方法原则三：以模型偏好而非硬性匹配输出作为定位证据，增强候选消歧能力。<br>
◆ 在ScanRefer和Nr3D数据集上实验表明定位性能提升，分析显示候选消歧更强、决策更可解释。<br>
◆ 提供开源代码，支持免训练部署。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.36849">SpatialToM: Modeling Multi-Agent Theory of Mind for Embodied Spatial Intelligence</a><p>本文提出SpatialToM，一个面向具身空间心理理论的多智能体基准，要求智能体从他人空间视角、观察历史和目标导向动作中重建其心理状态。<br>
◆ 首次将空间智能从自我中心感知拓展到主体间心理状态建模，系统评测多智能体空间心智理论。<br>
◆ 构建L0感知、L1认知、L2行动三层级共14类任务，覆盖视角可见性、知识信念归因与多智能体协调。<br>
◆ 在VirtualHome中基于不同智能体的感知、认知和行动经验生成1172个问题，强调经验差异与信息不对称。<br>
对先进视觉语言模型的评测显示，显式记忆和更密集观察仅在空间定位与知识归因上带来选择性收益，模型仍易出现感知错误和信念重建失败。<br>
提供真实物理记录后准确率从61.1%升至87.1%，但模型仍在信念不确定性、时空推理和协作行动上明显不足，揭示了“感知世界”与“理解他者心智”之间的关键差距。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02382">Resolving Set-Valued 3D Visual Grounding in 2D with One Vision-Language Model Call</a> · <a href="https://github.com/yathAg/set-valued-3dvg">代码</a><p>论文针对无名称3D视觉定位中的集合值定位问题，提出用单次视觉语言模型调用在2D空间完成解析而无需3D学习的方法。<br>
◆ 框架通过一次LoRA适配的视觉语言模型调用输出结构化定位记录，包含自由文本物体名称、选择模式（单个实例、若干特定实例或某类全部实例）及标识目标实例的图像点。<br>
◆ 模型仅从3D标注派生的图像空间目标学习，不使用3D损失也不访问场景类别列表，实现零3D监督的2D解析。<br>
◆ 冻结的视频分割模型SAM3跨视角跟踪命名物体，固定多视角几何将掩码提升到场景网格，由预测的模式和点确定最终实例集合。<br>
◆ 在SURPRISE3D上取得36.85 A25、22.85 A50和23.80 mIoU，三项指标均为已报告最高，A25超出最佳已发表结果12.87点，并比使用相同两个模型的端到端基线高7.98 A25点。<br>
◆  oracle分析表明2D分割是主要剩余瓶颈，上游预测和掩码正确时固定3D阶段几乎能恢复所有目标。</p></td></tr>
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
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.19038">ArcheOne-3D: Grounding Any 3D Object in the Wild</a> · <a href="https://github.com/ArcheOne-AI/ArcheOne-3D">代码</a><details><summary>摘要</summary>论文针对现有MLLM以2D为中心、难以支撑3D空间智能的问题，提出ArcheOne-3D——首个3D原生的MLLM，可将图像与自然语言指令直接映射为结构化3D边界框实现指令引导的3D目标定位。<br>
◆ 方法核心是将MLLM范式从2D图像-语言理解扩展到指令引导的3D目标定位，直接输出3D包围盒，并可引入深度输入增强空间感知。<br>
◆ 提出了四类基于自然语言指令的3D定位任务，并兼顾标签与2D提示等常规任务，覆盖语义推理与空间理解。<br>
◆ 构建了大规模数据集，含85.8万图像与深度图、469万3D框和850万指令-响应对，平均每图5.47个框。<br>
◆ 在七种指令类型和四个定位基准上，ArcheOne-3D优于专用单目3D定位模型和空间理解模型，展现出强指令理解与空间定位能力。<br>
◆ 基于该模型构建的VLA在RoboTwin2.0上成功率提升4.2%，体现了其向下游任务迁移的潜力。</details></td></tr>
<tr><td>2026.12.11</td><td><a href="https://arxiv.org/pdf/2612.14252">Follow the BEEP: Belief over Entities for Embodied Spatial Perception</a><details><summary>摘要</summary>论文提出BEEP，一种直接从RGB视图预测场景中实体状态分布的空间模型，解决具身空间感知中部分或完全不可见实体的度量估计问题。<br>
◆ 方法将场景状态建模为对实体的信念分布，根据查询指定物体、房间或相机集合，估计每个匹配实体的位置、尺寸和朝向等度量3D属性分布，即使实体仅部分可见或完全不可见。<br>
◆ 采用冻结的视觉语言模型智能体以该信念分布作为唯一接口进行空间推理和主动探索，分布扩散量化为估计不确定性，指导智能体何处查看及何时停止。<br>
◆ 模型仅用3D标注训练，在被动空间问答、无位姿RGB的3D定位、主动具身问答和目标导航等十三项基准中十二项领先。<br>
◆ 在新提出的BEEP-Bench及ReVSI、Multi3DRefer上分别超越最佳先前方法24.9、8.1和5.5个点。</details></td></tr>
<tr><td>2026.12.10</td><td><a href="https://arxiv.org/pdf/2612.17323">Thinking with Spatial Evidence: 3D-Grounded Evidence Learning for Video Spatial Understanding</a> · <a href="https://insait-institute.github.io/EvidenceThinker/">代码</a><details><summary>摘要</summary>论文针对视频空间推理中模型仅靠最终答案监督、易利用训练分布偏差而忽视视觉证据的问题，提出“Thinking with Spatial Evidence”框架，通过显式监督任务驱动的3D证据定位与基于该证据的空间推理来学习空间问答。<br>
◆ 将空间问答分解为两阶段：先由视觉语言模型预测逐帧带方向的3D边界框作为任务驱动对象实例，再利用估计的相机位姿对齐融合到统一参考坐标系。<br>
◆ 第二阶段让视觉语言模型同时基于视频和预测的3D证据回答问题，实现证据定位与证据条件下的空间推理共享同一几何证据。<br>
◆ 证据定位采用结构化输出监督与多视角重投影目标相结合，强制跨视角几何一致性。<br>
◆ 问答阶段通过思维链监督将几何计算规则蒸馏进回答模型，并联合视频、问题和边界框生成回答。<br>
◆ 相比仅直接回答的基线，模型在ReVSI上提升13.1分，表明直接监督空间答案背后的3D证据能让模型不仅答对，还能识别并推理空间证据。</details></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.06802">GRACE-VLA: Geometry-Guided Rapid and Adaptive Contact-Aware Execution for Flow-Matching Vision-Language-Action Models</a><details><summary>摘要</summary>论文针对流匹配VLA模型在3D定位、快速去噪与执行节拍上彼此割裂的问题，提出GRACE-VLA几何引导框架，以单一仅依赖观测的正运动学锚点统一实现接触精度提升与自适应执行地平线控制。<br>
◆ 方法核心是构建与自适应地平线上界对齐的观测级正运动学锚点，在冻结VLM下仅用3000步学习、无需深度编码器或流蒸馏，并以零初始化加性残差注入以锐化接触精度、稳定少步去噪。<br>
◆ 推理阶段引入亚毫秒级CPU HorizonRouterMLP，复用同一锚点与第1步欧拉草稿，在接触附近收缩地平线、在自由空间延长地平线。<br>
◆ 在π0.5 RoboMimic上五基线中综合排名第一且头部开销仅0.50ms，四随机种子Square成功率提升5.25个百分点。<br>
◆ 在ToolHang的1.25mm单侧间隙任务中，零样本LIBERO校准的HorizonRouterMLP较固定h=10稳定提升13.50个百分点，同时VLM调用减少超三分之一。<br>
◆ 在Clean LIBERO上π0.5达到5.52倍加速、211.1Hz摊销吞吐与98.25%成功率（LIBERO-Long达100%），单张RTX 4090即可运行。</details></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2512.16561">N3D-VLM: Native 3D Grounding Enables Accurate Spatial Reasoning in Vision-Language Models</a> · <a href="https://n3d-vlm.github.io/">代码</a><details><summary>摘要</summary>针对多数多模态模型缺乏度量三维空间中显式物体级定位、难以理解三维场景空间关系与深度线索的问题，论文提出N3D-VLM统一框架，直接从RGB-D输入预测完整三维边界框并以其作为空间推理的显式中间表示。<br>
◆ 方法上不同于传统端到端图像到答案的模型，先在被指称物体的度量三维空间中完成定位，再基于自身预测的框进行推理，实现可解释的结构化空间理解。<br>
◆ 构建可扩展的数据构造流程，利用深度估计将大规模二维标注提升到三维空间，得到的数据集规模超过现有最大单图像三维检测数据集六倍以上。<br>
◆ 同时生成携带几何推导链式思维推理的空间问答数据，用于联合监督三维定位与空间推理两种能力。<br>
◆ 方法在多种单目深度估计器和含噪深度输入下保持稳健。<br>
◆ 实验表明该统一框架在所设评测协议下取得对比方法中最优的定位性能，并在三个空间推理基准上优于所评估的基线。</details></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.11709">WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild</a><details><summary>摘要</summary>本文针对现有单目3D检测器仅支持类别名、点、框等简单直接提示、难以处理自然语言中隐式指代与多约束组合的问题，提出WorldGround3D任意提示单目3D定位系统，输入图像与自由形式语言查询即可识别全部目标并预测其度量3D框。<br>
◆ 开发WorldGround3D-Engine，将3D检测标注转化为带验证目标集的指代与推理查询，构建超100万查询的训练集WorldGround3D-1M。<br>
◆ 构建WorldGround3D-Bench，含1.7万条人工审核查询，覆盖外观、空间指代、意图与组合推理四类任务。<br>
◆ 训练基于VLM的WorldGround3D模型，可解析视觉与语言提示并并行解码完整目标集合。<br>
◆ 在WorldGround3D-Bench上取得领先结果，较最强基线提升14.3 ODS。<br>
◆ 泛化到常规3D检测：在Omni3D上与SOTA的WildDet3D持平，在WildDet3D-Bench及零样本迁移至Argoverse 2和ScanNet上均超越后者。</details></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.02737">MEANDER: Diagnosing and Bridging the Motion-Geometry Gap in Vision-Language Models</a> · <a href="https://raphoo.github.io/MEANDER/">代码</a><details><summary>摘要</summary>本文针对视觉语言模型在跨视角3D运动轨迹推理中依赖2D图像线索与外观捷径的“运动-几何鸿沟”问题，提出MEANDER渲染管线与MapMaker几何前端方法。<br>
◆ 构建MEANDER管线，同步渲染第三人称、自我中心与移动相机下的人类轨迹，生成12K问答基准MEANDER-bench和120K标注视频MEANDER-data，覆盖外观、新视角、域、自我-他人视角与渲染五类偏移。<br>
◆ 评测19个开源与闭源VLM发现明显分化：前沿模型在外观偏移下准确率超97%，但在相机与自我-他人视角变化下骤降，开源模型（4B-30B）跌至或低于随机水平，且所有模型偏好屏幕空间而非自我中心描述。<br>
◆ 提出MapMaker模块化前端，结合几何视觉工具与两个轻量探针，将地平面、图像平面或相机自我运动重建为结构化文本地图。<br>
◆ 零样本接入9个冻结VLM后，MEANDER平均准确率提升6.8个百分点，六个外部运动、导航与驾驶基准平均提升5.8个百分点。<br>
◆ LoRA微调在零样本地图基础上再提升MEANDER准确率6.8至12.7个百分点，数据与权重将公开。</details></td></tr>
<tr><td>2026.12.06</td><td><a href="https://arxiv.org/pdf/2612.09691">Despa: Resolving Spatial Collapse in VLMs via Depth-Grounded Geometry</a><details><summary>摘要</summary>本文针对视觉语言模型因2D投影歧义与2D位置偏置导致的空间坍缩问题，提出深度 grounded 的空间VLM方法Despa。<br>
◆ 核心创新是注入深度几何信息，设计了几何位置嵌入GPE与深度感知旋转位置嵌入DoPE两种机制。<br>
◆ 构建了SpaDataset（170万QA对）与SpaBench（2051个QA），覆盖三个难度等级和十个子任务，是目前最大的细粒度度量空间推理训练语料与评测套件。<br>
◆ 微调后的Despa-4B在SpaBench上比Qwen3-VL-235B-A22B高27.9%、比GPT-5.2高31.1%，全面超越通用、闭源与专用VLM。<br>
◆ 模型可泛化到MSMU（66.3%）、RefSpatial-U（42.4%）和多帧VSI-Bench（66.0%），并能稳定提升LLaVA-1.5、Qwen2.5-VL与Qwen3-VL等骨干。<br>
◆ 仅用4B规模模型即达成上述性能，验证了深度几何注入对解决空间坍缩的有效性与可扩展性。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03339">QGround: Condition-Wise Evidence Aggregation for 3D Grounding with 2D VLMs</a> · <a href="https://github.com/fereenwong/QGround">代码</a><details><summary>摘要</summary>论文针对2D视觉语言模型用于3D定位时如何将图像级证据转化为3D物体决策的决策建模问题，提出以条件化证据聚合重构该任务，并给出免训练的QGround实现。<br>
◆ 方法原则一：使用以物体为中心的自然图像而非渲染的候选图像作为视觉输入。<br>
◆ 方法原则二：将指代表达逐条件读取（类别、属性、关系线索），而非作为整体查询处理。<br>
◆ 方法原则三：以模型偏好而非硬性匹配输出作为定位证据，增强候选消歧能力。<br>
◆ 在ScanRefer和Nr3D数据集上实验表明定位性能提升，分析显示候选消歧更强、决策更可解释。<br>
◆ 提供开源代码，支持免训练部署。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2611.36849">SpatialToM: Modeling Multi-Agent Theory of Mind for Embodied Spatial Intelligence</a><details><summary>摘要</summary>本文提出SpatialToM，一个面向具身空间心理理论的多智能体基准，要求智能体从他人空间视角、观察历史和目标导向动作中重建其心理状态。<br>
◆ 首次将空间智能从自我中心感知拓展到主体间心理状态建模，系统评测多智能体空间心智理论。<br>
◆ 构建L0感知、L1认知、L2行动三层级共14类任务，覆盖视角可见性、知识信念归因与多智能体协调。<br>
◆ 在VirtualHome中基于不同智能体的感知、认知和行动经验生成1172个问题，强调经验差异与信息不对称。<br>
对先进视觉语言模型的评测显示，显式记忆和更密集观察仅在空间定位与知识归因上带来选择性收益，模型仍易出现感知错误和信念重建失败。<br>
提供真实物理记录后准确率从61.1%升至87.1%，但模型仍在信念不确定性、时空推理和协作行动上明显不足，揭示了“感知世界”与“理解他者心智”之间的关键差距。</details></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02382">Resolving Set-Valued 3D Visual Grounding in 2D with One Vision-Language Model Call</a> · <a href="https://github.com/yathAg/set-valued-3dvg">代码</a><details><summary>摘要</summary>论文针对无名称3D视觉定位中的集合值定位问题，提出用单次视觉语言模型调用在2D空间完成解析而无需3D学习的方法。<br>
◆ 框架通过一次LoRA适配的视觉语言模型调用输出结构化定位记录，包含自由文本物体名称、选择模式（单个实例、若干特定实例或某类全部实例）及标识目标实例的图像点。<br>
◆ 模型仅从3D标注派生的图像空间目标学习，不使用3D损失也不访问场景类别列表，实现零3D监督的2D解析。<br>
◆ 冻结的视频分割模型SAM3跨视角跟踪命名物体，固定多视角几何将掩码提升到场景网格，由预测的模式和点确定最终实例集合。<br>
◆ 在SURPRISE3D上取得36.85 A25、22.85 A50和23.80 mIoU，三项指标均为已报告最高，A25超出最佳已发表结果12.87点，并比使用相同两个模型的端到端基线高7.98 A25点。<br>
◆  oracle分析表明2D分割是主要剩余瓶颈，上游预测和掩码正确时固定3D阶段几乎能恢复所有目标。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-11">2026-11 · 15 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34862">BOP-Refer: Benchmark for Monocular 3D and 2D Object Grounding</a><p>本文提出BOP-Refer，这是首个面向日常与工业物体的单目3D和2D物体定位基准，数据来自9个BOP数据集。<br>
◆ 构建跨9个BOP数据集的统一评测基准，覆盖日常和工业物体，并配以VLM生成、人工验证的指代表达。<br>
◆ 利用物体3D模型和6DoF位姿标注推导出准确的3D与2D边界框真值，支持单目3D和2D grounding评估。<br>
◆ 系统评测Gemini、GPT、Claude、Qwen、Gemma等17个前沿VLM，揭示当前模型在3D定位上的明显短板。<br>
实验显示最佳模型Gemini 4 Carbon在2D达到72.6% AP_IoU2D，但3D仅12.4% AP_IoU3D，即使3D IoU阈值更宽松。<br>
误差分析表明预测3D框通常在图像中居中于目标，但深度偏差常超过物体尺寸，说明度量尺度估计及可靠物体尺寸先验是当前主要误差来源。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33991">QK-Bench: Benchmarking Quantitative Kinematic Understanding for Dynamic Spatial Intelligence</a><p>本文针对多模态大模型在动态空间理解中能识别运动方向却无法准确判断运动量级、速率、参考系依赖和未来空间演化的问题，提出定量运动学基准QK-Bench进行系统评测。<br>
◆ 构建包含379个视频、2341道多选题和17项任务的基准，覆盖以物体为中心的运动学、相机自运动运动学和多物体运动学关系三大类。<br>
◆ 利用隐藏几何与时间信号支持轨迹构建与筛选，并通过固定运动学规则将物理量映射为可验证答案，同时以轨迹和问题校验确保目标可靠性与采样帧的充分视觉支撑。<br>
◆ 所有模型统一采用单目RGB输入进行评测。<br>
◆ 实验显示当前模型存在显著局限：最强模型总体准确率仅41.2%，且空间类多模态大模型并未表现出一致优势。<br>
◆ 结果表明当前空间智能进展尚不能可靠迁移到定量运动学理解，这对避障、轨迹跟踪和反应式抓取等依赖运动量级与时序的应用具有警示意义。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2610.14679">HumanPhys: A Human-Centric Physical-World Perception Benchmark for Real-World Visual Reasoning</a><p>本文提出HumanPhys，一个以人为中心的真实世界物理感知基准及同管线生成的训练语料。它系统探测空间状态、运动学、眨眼事件、形变、光照和相机姿态六个维度，问题涵盖深度、人际距离、注视角、位移、速度、朝向步态轨迹、眨眼次数、接触形变强度及光照与相机自运动。所有标签均由传感器标定、源元数据或渲染器状态程序化生成，而非人工标注或基于基准帧的估计器。<br>
◆ 首次构建联合监督上述六类人类中心物理量的MLLM基准与训练语料，填补现有基准仅部分覆盖的空白。<br>
◆ 通过直接元数据或渲染器状态获得物理接地标签，避免标注偏差并支持可扩展生成。<br>
◆ 全面评测开源与闭源MLLM，发现六个能力维度仍具挑战且仅部分可分离，为多模态物理感知研究提供新基准。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.33143">ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification</a><p>论文提出ROAM-Bench，在机器人运动与碰撞约束下评估具身主动空间智能。<br>
◆创新在于用仿真状态与回合记录进行独立检查，将结果正确性与任务要求完成度解耦，并强化几何、覆盖和放置验证。<br>
◆构建了含250个手工验证任务、11类任务、5组任务和27个室内环境的基准，覆盖物体与房间搜索、计数、几何判断、方向推理和重定位。<br>
◆通过人类评测达到84%严格任务成功率且所有正确结果均满足检查，验证了评测协议的有效性。<br>
◆在七个前沿视觉语言模型上揭示两类互补失败模式：结果正确但要求未满足，以及虽通过更强检查却结果错误。<br>
◆利用oracle输入诊断表明更完整的目标观察与校准反馈能改善最终空间判断。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32218">PoseVLN: Learning Geometric State Evolution for Vision-Language Navigation</a><p>论文针对现有VLN方法将长时记忆、状态推理与未来预测分开建模、导致导航状态跨时间演化联系不足的问题，提出PoseVLN，以相机位姿作为连接过去、现在与未来状态的几何表示，联合学习导航决策与几何状态演化。<br>
◆ 将视觉记忆与当前观测统一组织在回合相对坐标系中，使历史感知与当前空间状态处于同一几何框架。<br>
◆ 联合预测未来K步导航动作与同一时间跨度内的局部ΔPose，实现动作与位姿变化的协同建模。<br>
◆ 将预测的ΔPose与当前轨迹级位姿复合得到未来位姿状态，并在导航过程中递归传播，形成从历史记忆到未来运动的连续几何状态演化。<br>
◆ 仅依赖单目RGB观测，在R2R-CE和RxR-CE Val-Unseen划分上分别比最强基线提升2.6和2.9个百分点的成功率。<br>
◆ 实验验证了显式建模几何状态演化的有效性，表明位姿感知的几何表示能够有效桥接VLN中的跨时间状态理解与决策。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2610.18356">Urbex: Agentic Spatial Grounding for City-Scale 3D Scenes</a><p>针对城市级3D grounding因依赖预计算实例提案而效率低下的问题，论文提出Urbex，一种将grounding转化为主动空间搜索的智能体视觉语言框架。<br>
◆ 将城市级3D场景表示为交互式多视图环境，允许VLM智能体查询地标、放大局部区域、渲染斜视角并提交grounded边界框。<br>
◆ 在CityRefer上用强化学习优化该工具使用策略，采用平滑定位奖励和轻量塑造奖励以实现高效探索。<br>
◆ 实验在CityRefer上取得最佳Hit@1和IoU，支持无需真值框的候选无关grounding。<br>
◆ 相比最强的城市级排序基线，Urbex运行速度显著更快。<br>
◆ 在STPLS3D-Refer上的零样本结果表明跨场景鲁棒性有所提升。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2606.31148">PruneGround: Plug-and-play Spatial Pruning for 3D Visual Grounding</a> · <a href="https://github.com/leduckhai/PruneGround">代码</a><p>本文针对3D视觉定位中全场景推理导致预测歧义和计算开销大的问题，提出即插即用框架PruneGround，通过语言引导的空间剪枝缩小搜索范围。<br>
◆ 提出语言引导空间剪枝LGSP，利用冻结视觉语言模型识别与语言相关区域，减少空间计算并将定位候选限制在更小搜索空间。<br>
◆ 提出多视角条件描述重构MCDR，将复杂表达分解为简化的目标-锚点关系，并通过多视角推理补充缺失空间线索。<br>
◆ 提出LLM-Grounder，将检测预训练的空间大语言模型改造为语言条件定位模型，在剪枝区域内对齐点云与语言表示。<br>
◆ 在三个主流点云基准上取得最先进结果，在ScanRefer全部三个设置及Nr3D/Sr3D十个设置中的九个上领先。<br>
◆ 代码与模型已公开，框架具有即插即用特性，可有效提升杂乱环境下的定位准确性与计算效率。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2604.00528">Think, Act, Build: An Agentic Framework with Vision Language Models for Zero-Shot 3D Visual Grounding</a><p>本文针对现有零样本3D视觉定位方法依赖预处理点云、将定位退化为候选匹配的静态流程问题，提出TAB动态智能体框架，将任务重构为直接在原始RGB-D流上运行的生成式2D到3D重建范式。<br>
◆ 核心思路是解耦任务：用2D视觉语言模型解析复杂空间语义，用确定性多视图几何实例化3D结构。<br>
◆ 视觉语言模型智能体在专门3D-VG技能引导下动态调用视觉工具，跨2D帧跟踪并重建目标。<br>
◆ 提出语义锚定几何扩展机制，先在参考视频片段中锚定目标，再用多视图几何将空间位置传播到未观测帧，克服语义跟踪导致的覆盖不足。<br>
◆ 通过相机参数聚合多视图特征直接构建目标3D表示，实现2D视觉线索到3D坐标的映射。<br>
◆ 发现并人工修正了现有基准中的参考歧义和类别错误等问题，在ScanRefer和Nr3D上仅用开源模型即显著超越先前零样本方法，甚至超过全监督基线。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.27915">StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning</a><p>本文提出StereoVLM，首个几何感知双目视觉语言模型，面向标定双目观测下的度量3D空间推理。<br>
◆ 设计从跨视图对应与视差估计到标定条件度量深度感知、再到语义空间推理的分层学习范式，使模型直接学习可迁移的3D表征。<br>
◆ 发现视差监督在未见环境中的泛化显著优于直接双目深度监督，为几何监督选择提供依据。<br>
◆ 构建Stereo3D-Bench三级基准，覆盖点级几何到物体级空间推理，StereoVLM-8B取得95.17%深度δ1和66.98物体级均分。<br>
◆ 干预实验证明性能提升依赖有效跨视图几何而非额外视觉token或语义先验，且分层几何监督在五个空间基准平均提升3.54分、RoboCasa操作成功率提升4.3个百分点。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.26994">SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction</a><p>SceneRuler针对视频定量物理推理中端到端模型缺乏显式度量尺度与物理一致性、错误不可检查的问题，提出通过最小充分重建恢复可测量物理场景并以该场景为证据回答问题。<br>
◆ 核心原则是最小充分重建：针对每个问题只构建足以测量所问量的最小场景，并以测量结果而非假设来检验充分性。<br>
◆ 场景以程序形式表达，由视觉语言模型写出结构、将量值留给测量，物理引导拟合依据运动定律测量这些量值，使重力本身可锚定度量尺度。<br>
◆ 方法将每个参数及所问量的读出标记为已确定或未确定，读出为空时说明场景未固定该量，最终答案始终由以场景为证据的模型给出。<br>
◆ 在QuantiPhy验证集上最终答案平均相对准确率达0.709，显著优于最强基线的0.624；在158个问题中重建确定了47个所问量，这些问题上最终答案准确率达0.781。<br>
◆ 因所有中间量均显式呈现，每个答案都可追溯至其背后的物体、尺度与运动，并已应用于自行采集的27个无真值野外视频。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25925">SpatialMem: Building Quantitative Spatial Reasoning Agents with Hierarchical Memory</a><p>本文针对视觉语言模型在定量空间推理中能力不足、现有工具调用流程僵化的问题，提出记忆框架SpatialMem，使VLM智能体能够积累工具使用经验并据此编排视觉专家完成空间推理任务。<br>
◆ 构建双层记忆结构，任务记忆捕捉工具编排流程，场景记忆捕捉工具选择策略。<br>
◆ 引入双状态轨迹优化过程，保留成功的工具使用经验并对次优轨迹进行修正。<br>
◆ 提出MetricBench基准，覆盖室内外场景和三类定量空间推理任务，弥补现有基准质量与覆盖不足。<br>
◆ 在MetricBench、Q-Spatial和SpatialRGPT-Bench上均取得最优结果，MetricBench上超越最佳VLM基线32%。<br>
◆ 记忆设计相较无记忆智能体在MetricBench上带来9.1%的绝对提升。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25722">DACA: Dual-Anchor Collaborative Agent for Zero-Shot 3D Visual Grounding</a> · <a href="https://github.com/liujia99/DACA">代码</a><p>论文针对现有零样本3D视觉定位代理采用单向流水线式工具调用、语义理解与几何重建分离导致误差累积且无法自主恢复的问题，提出双锚点协同代理DACA，将3D-VG重新解释为语义-几何双锚点协同推理范式。<br>
◆ 语义锚点工具持有目标视觉语义特征，通过光流与VLM局部验证实现高效目标跟踪。<br>
◆ 几何锚点工具持有目标3D空间几何特征，通过体素化与多关键点投影进行全局空间推理。<br>
◆ 两个组件通过标准化工具调用协议双向交换信息，自主决定下一步感知-动作，形成闭环优化。<br>
◆ 在ScanRefer和Nr3D基准上，零样本DACA分别取得73.6%的Acc@0.25和70.4%的总体准确率，远超最新零样本3D-VG方法。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24795">Ultimate3D: Teaching Multimodal LLMs 3D Camera-Object Relations by Large-Scale Visual Instruction Data</a><p>论文针对多模态大模型难以准确捕捉相机与物体关系（物体朝向、相机视角、镜头类型）的问题，提出基于3D资产合成生成大规模3D视觉指令数据的框架。<br>
◆ 构建合成生成流水线，以3D资产为输入，结合渲染与扩散图像生成模型，生成保留精确相机-物体关系的高逼真图像。<br>
◆ 利用大语言模型生成文本提示，用于引导视觉指令微调并控制图像生成过程。<br>
◆ 构建Ultimate3D数据集，包含24万条带精确相机-物体标注的VQA数据及对应基准。<br>
◆ 在该数据集上微调的MLLM在相机-物体关系识别任务上平均准确率提升29.7%，大幅超越商业模型。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2609.19911">CitySTAR: Structured and Topology-Aware Reasoning for Open-Vocabulary Urban 3D Grounding</a><p>论文将城市级开放词汇3D定位重构为结构化约束推理问题，提出免训练的CitySTAR框架，通过跨模态约束将自然语言意图与十亿级城市点云中的语义和几何结构相连接。<br>
◆ 将原始十亿级城市点云提升为开放词汇3D实例的可查询场景图，并借助CodeLLM驱动工具为节点属性和3D空间关系提供多模态证据。<br>
◆ 采用成对超图建模目标与上下文拓扑，并通过双向拓扑验证实现结构消歧。<br>
◆ 提出反射式跨模态定位模块，融合拓扑一致性与以候选为中心的2D视觉证据，在度量感知的3D上下文图上做出决策。<br>
◆ 构建增强基准CitySTAR-3D，提升语义覆盖、实例完整性、边界框保真度与空间关系复杂度。<br>
◆ 实验表明CitySTAR在开放世界城市3D定位上持续提升，同时保持较强的可解释性与泛化能力。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06007">MotoVerse: A Benchmark for Predictive Perception of Motorized Two-Wheelers in Dense Unstructured Traffic</a> · <a href="https://github.com/VarunIIITH/MotoVerse">代码</a><p>论文针对全球南方密集非结构化交通中机动两轮车（MTW）在预测感知研究中被忽视的问题，提出MotoVerse基准，从骑手第一视角构建含949段机动片段和超3.1万个周围交通参与者（含超1.6万辆MTW）轨迹标注的数据集。<br>
◆ 设计两个互补任务：骑手自身机动预判（ERMA）与周围交通参与者轨迹预测（TATP），并提供涵盖动态自车运动、弱交通结构和语境遮挡的MTW专属挑战分类体系以支持挑战感知评估。<br>
◆ 系统评测传统预测模型、通用视觉语言模型、驾驶专用视觉语言模型及视觉-语言-动作模型，揭示视频骨干网络在前五分之一机动片段即接近全观测精度，而零样本视觉语言模型需观测大部分片段。<br>
◆ 发现零样本视觉语言模型（无论通用还是驾驶专用）在两个任务上均接近简单基线，初步LoRA微调可显著提升机动预判但轨迹预测仍落后于传统模型。<br>
◆ 揭示骑手自身运动决定预测难度：所有模型（含静态基线）在左转时误差最高，且在动态自车运动下误差上升，为智能两轮车预测AI提供高挑战性公开基准。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34862">BOP-Refer: Benchmark for Monocular 3D and 2D Object Grounding</a><details><summary>摘要</summary>本文提出BOP-Refer，这是首个面向日常与工业物体的单目3D和2D物体定位基准，数据来自9个BOP数据集。<br>
◆ 构建跨9个BOP数据集的统一评测基准，覆盖日常和工业物体，并配以VLM生成、人工验证的指代表达。<br>
◆ 利用物体3D模型和6DoF位姿标注推导出准确的3D与2D边界框真值，支持单目3D和2D grounding评估。<br>
◆ 系统评测Gemini、GPT、Claude、Qwen、Gemma等17个前沿VLM，揭示当前模型在3D定位上的明显短板。<br>
实验显示最佳模型Gemini 4 Carbon在2D达到72.6% AP_IoU2D，但3D仅12.4% AP_IoU3D，即使3D IoU阈值更宽松。<br>
误差分析表明预测3D框通常在图像中居中于目标，但深度偏差常超过物体尺寸，说明度量尺度估计及可靠物体尺寸先验是当前主要误差来源。</details></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33991">QK-Bench: Benchmarking Quantitative Kinematic Understanding for Dynamic Spatial Intelligence</a><details><summary>摘要</summary>本文针对多模态大模型在动态空间理解中能识别运动方向却无法准确判断运动量级、速率、参考系依赖和未来空间演化的问题，提出定量运动学基准QK-Bench进行系统评测。<br>
◆ 构建包含379个视频、2341道多选题和17项任务的基准，覆盖以物体为中心的运动学、相机自运动运动学和多物体运动学关系三大类。<br>
◆ 利用隐藏几何与时间信号支持轨迹构建与筛选，并通过固定运动学规则将物理量映射为可验证答案，同时以轨迹和问题校验确保目标可靠性与采样帧的充分视觉支撑。<br>
◆ 所有模型统一采用单目RGB输入进行评测。<br>
◆ 实验显示当前模型存在显著局限：最强模型总体准确率仅41.2%，且空间类多模态大模型并未表现出一致优势。<br>
◆ 结果表明当前空间智能进展尚不能可靠迁移到定量运动学理解，这对避障、轨迹跟踪和反应式抓取等依赖运动量级与时序的应用具有警示意义。</details></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2610.14679">HumanPhys: A Human-Centric Physical-World Perception Benchmark for Real-World Visual Reasoning</a><details><summary>摘要</summary>本文提出HumanPhys，一个以人为中心的真实世界物理感知基准及同管线生成的训练语料。它系统探测空间状态、运动学、眨眼事件、形变、光照和相机姿态六个维度，问题涵盖深度、人际距离、注视角、位移、速度、朝向步态轨迹、眨眼次数、接触形变强度及光照与相机自运动。所有标签均由传感器标定、源元数据或渲染器状态程序化生成，而非人工标注或基于基准帧的估计器。<br>
◆ 首次构建联合监督上述六类人类中心物理量的MLLM基准与训练语料，填补现有基准仅部分覆盖的空白。<br>
◆ 通过直接元数据或渲染器状态获得物理接地标签，避免标注偏差并支持可扩展生成。<br>
◆ 全面评测开源与闭源MLLM，发现六个能力维度仍具挑战且仅部分可分离，为多模态物理感知研究提供新基准。</details></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.33143">ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification</a><details><summary>摘要</summary>论文提出ROAM-Bench，在机器人运动与碰撞约束下评估具身主动空间智能。<br>
◆创新在于用仿真状态与回合记录进行独立检查，将结果正确性与任务要求完成度解耦，并强化几何、覆盖和放置验证。<br>
◆构建了含250个手工验证任务、11类任务、5组任务和27个室内环境的基准，覆盖物体与房间搜索、计数、几何判断、方向推理和重定位。<br>
◆通过人类评测达到84%严格任务成功率且所有正确结果均满足检查，验证了评测协议的有效性。<br>
◆在七个前沿视觉语言模型上揭示两类互补失败模式：结果正确但要求未满足，以及虽通过更强检查却结果错误。<br>
◆利用oracle输入诊断表明更完整的目标观察与校准反馈能改善最终空间判断。</details></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32218">PoseVLN: Learning Geometric State Evolution for Vision-Language Navigation</a><details><summary>摘要</summary>论文针对现有VLN方法将长时记忆、状态推理与未来预测分开建模、导致导航状态跨时间演化联系不足的问题，提出PoseVLN，以相机位姿作为连接过去、现在与未来状态的几何表示，联合学习导航决策与几何状态演化。<br>
◆ 将视觉记忆与当前观测统一组织在回合相对坐标系中，使历史感知与当前空间状态处于同一几何框架。<br>
◆ 联合预测未来K步导航动作与同一时间跨度内的局部ΔPose，实现动作与位姿变化的协同建模。<br>
◆ 将预测的ΔPose与当前轨迹级位姿复合得到未来位姿状态，并在导航过程中递归传播，形成从历史记忆到未来运动的连续几何状态演化。<br>
◆ 仅依赖单目RGB观测，在R2R-CE和RxR-CE Val-Unseen划分上分别比最强基线提升2.6和2.9个百分点的成功率。<br>
◆ 实验验证了显式建模几何状态演化的有效性，表明位姿感知的几何表示能够有效桥接VLN中的跨时间状态理解与决策。</details></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2610.18356">Urbex: Agentic Spatial Grounding for City-Scale 3D Scenes</a><details><summary>摘要</summary>针对城市级3D grounding因依赖预计算实例提案而效率低下的问题，论文提出Urbex，一种将grounding转化为主动空间搜索的智能体视觉语言框架。<br>
◆ 将城市级3D场景表示为交互式多视图环境，允许VLM智能体查询地标、放大局部区域、渲染斜视角并提交grounded边界框。<br>
◆ 在CityRefer上用强化学习优化该工具使用策略，采用平滑定位奖励和轻量塑造奖励以实现高效探索。<br>
◆ 实验在CityRefer上取得最佳Hit@1和IoU，支持无需真值框的候选无关grounding。<br>
◆ 相比最强的城市级排序基线，Urbex运行速度显著更快。<br>
◆ 在STPLS3D-Refer上的零样本结果表明跨场景鲁棒性有所提升。</details></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2606.31148">PruneGround: Plug-and-play Spatial Pruning for 3D Visual Grounding</a> · <a href="https://github.com/leduckhai/PruneGround">代码</a><details><summary>摘要</summary>本文针对3D视觉定位中全场景推理导致预测歧义和计算开销大的问题，提出即插即用框架PruneGround，通过语言引导的空间剪枝缩小搜索范围。<br>
◆ 提出语言引导空间剪枝LGSP，利用冻结视觉语言模型识别与语言相关区域，减少空间计算并将定位候选限制在更小搜索空间。<br>
◆ 提出多视角条件描述重构MCDR，将复杂表达分解为简化的目标-锚点关系，并通过多视角推理补充缺失空间线索。<br>
◆ 提出LLM-Grounder，将检测预训练的空间大语言模型改造为语言条件定位模型，在剪枝区域内对齐点云与语言表示。<br>
◆ 在三个主流点云基准上取得最先进结果，在ScanRefer全部三个设置及Nr3D/Sr3D十个设置中的九个上领先。<br>
◆ 代码与模型已公开，框架具有即插即用特性，可有效提升杂乱环境下的定位准确性与计算效率。</details></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2604.00528">Think, Act, Build: An Agentic Framework with Vision Language Models for Zero-Shot 3D Visual Grounding</a><details><summary>摘要</summary>本文针对现有零样本3D视觉定位方法依赖预处理点云、将定位退化为候选匹配的静态流程问题，提出TAB动态智能体框架，将任务重构为直接在原始RGB-D流上运行的生成式2D到3D重建范式。<br>
◆ 核心思路是解耦任务：用2D视觉语言模型解析复杂空间语义，用确定性多视图几何实例化3D结构。<br>
◆ 视觉语言模型智能体在专门3D-VG技能引导下动态调用视觉工具，跨2D帧跟踪并重建目标。<br>
◆ 提出语义锚定几何扩展机制，先在参考视频片段中锚定目标，再用多视图几何将空间位置传播到未观测帧，克服语义跟踪导致的覆盖不足。<br>
◆ 通过相机参数聚合多视图特征直接构建目标3D表示，实现2D视觉线索到3D坐标的映射。<br>
◆ 发现并人工修正了现有基准中的参考歧义和类别错误等问题，在ScanRefer和Nr3D上仅用开源模型即显著超越先前零样本方法，甚至超过全监督基线。</details></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.27915">StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning</a><details><summary>摘要</summary>本文提出StereoVLM，首个几何感知双目视觉语言模型，面向标定双目观测下的度量3D空间推理。<br>
◆ 设计从跨视图对应与视差估计到标定条件度量深度感知、再到语义空间推理的分层学习范式，使模型直接学习可迁移的3D表征。<br>
◆ 发现视差监督在未见环境中的泛化显著优于直接双目深度监督，为几何监督选择提供依据。<br>
◆ 构建Stereo3D-Bench三级基准，覆盖点级几何到物体级空间推理，StereoVLM-8B取得95.17%深度δ1和66.98物体级均分。<br>
◆ 干预实验证明性能提升依赖有效跨视图几何而非额外视觉token或语义先验，且分层几何监督在五个空间基准平均提升3.54分、RoboCasa操作成功率提升4.3个百分点。</details></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.26994">SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction</a><details><summary>摘要</summary>SceneRuler针对视频定量物理推理中端到端模型缺乏显式度量尺度与物理一致性、错误不可检查的问题，提出通过最小充分重建恢复可测量物理场景并以该场景为证据回答问题。<br>
◆ 核心原则是最小充分重建：针对每个问题只构建足以测量所问量的最小场景，并以测量结果而非假设来检验充分性。<br>
◆ 场景以程序形式表达，由视觉语言模型写出结构、将量值留给测量，物理引导拟合依据运动定律测量这些量值，使重力本身可锚定度量尺度。<br>
◆ 方法将每个参数及所问量的读出标记为已确定或未确定，读出为空时说明场景未固定该量，最终答案始终由以场景为证据的模型给出。<br>
◆ 在QuantiPhy验证集上最终答案平均相对准确率达0.709，显著优于最强基线的0.624；在158个问题中重建确定了47个所问量，这些问题上最终答案准确率达0.781。<br>
◆ 因所有中间量均显式呈现，每个答案都可追溯至其背后的物体、尺度与运动，并已应用于自行采集的27个无真值野外视频。</details></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25925">SpatialMem: Building Quantitative Spatial Reasoning Agents with Hierarchical Memory</a><details><summary>摘要</summary>本文针对视觉语言模型在定量空间推理中能力不足、现有工具调用流程僵化的问题，提出记忆框架SpatialMem，使VLM智能体能够积累工具使用经验并据此编排视觉专家完成空间推理任务。<br>
◆ 构建双层记忆结构，任务记忆捕捉工具编排流程，场景记忆捕捉工具选择策略。<br>
◆ 引入双状态轨迹优化过程，保留成功的工具使用经验并对次优轨迹进行修正。<br>
◆ 提出MetricBench基准，覆盖室内外场景和三类定量空间推理任务，弥补现有基准质量与覆盖不足。<br>
◆ 在MetricBench、Q-Spatial和SpatialRGPT-Bench上均取得最优结果，MetricBench上超越最佳VLM基线32%。<br>
◆ 记忆设计相较无记忆智能体在MetricBench上带来9.1%的绝对提升。</details></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25722">DACA: Dual-Anchor Collaborative Agent for Zero-Shot 3D Visual Grounding</a> · <a href="https://github.com/liujia99/DACA">代码</a><details><summary>摘要</summary>论文针对现有零样本3D视觉定位代理采用单向流水线式工具调用、语义理解与几何重建分离导致误差累积且无法自主恢复的问题，提出双锚点协同代理DACA，将3D-VG重新解释为语义-几何双锚点协同推理范式。<br>
◆ 语义锚点工具持有目标视觉语义特征，通过光流与VLM局部验证实现高效目标跟踪。<br>
◆ 几何锚点工具持有目标3D空间几何特征，通过体素化与多关键点投影进行全局空间推理。<br>
◆ 两个组件通过标准化工具调用协议双向交换信息，自主决定下一步感知-动作，形成闭环优化。<br>
◆ 在ScanRefer和Nr3D基准上，零样本DACA分别取得73.6%的Acc@0.25和70.4%的总体准确率，远超最新零样本3D-VG方法。</details></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24795">Ultimate3D: Teaching Multimodal LLMs 3D Camera-Object Relations by Large-Scale Visual Instruction Data</a><details><summary>摘要</summary>论文针对多模态大模型难以准确捕捉相机与物体关系（物体朝向、相机视角、镜头类型）的问题，提出基于3D资产合成生成大规模3D视觉指令数据的框架。<br>
◆ 构建合成生成流水线，以3D资产为输入，结合渲染与扩散图像生成模型，生成保留精确相机-物体关系的高逼真图像。<br>
◆ 利用大语言模型生成文本提示，用于引导视觉指令微调并控制图像生成过程。<br>
◆ 构建Ultimate3D数据集，包含24万条带精确相机-物体标注的VQA数据及对应基准。<br>
◆ 在该数据集上微调的MLLM在相机-物体关系识别任务上平均准确率提升29.7%，大幅超越商业模型。</details></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2609.19911">CitySTAR: Structured and Topology-Aware Reasoning for Open-Vocabulary Urban 3D Grounding</a><details><summary>摘要</summary>论文将城市级开放词汇3D定位重构为结构化约束推理问题，提出免训练的CitySTAR框架，通过跨模态约束将自然语言意图与十亿级城市点云中的语义和几何结构相连接。<br>
◆ 将原始十亿级城市点云提升为开放词汇3D实例的可查询场景图，并借助CodeLLM驱动工具为节点属性和3D空间关系提供多模态证据。<br>
◆ 采用成对超图建模目标与上下文拓扑，并通过双向拓扑验证实现结构消歧。<br>
◆ 提出反射式跨模态定位模块，融合拓扑一致性与以候选为中心的2D视觉证据，在度量感知的3D上下文图上做出决策。<br>
◆ 构建增强基准CitySTAR-3D，提升语义覆盖、实例完整性、边界框保真度与空间关系复杂度。<br>
◆ 实验表明CitySTAR在开放世界城市3D定位上持续提升，同时保持较强的可解释性与泛化能力。</details></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06007">MotoVerse: A Benchmark for Predictive Perception of Motorized Two-Wheelers in Dense Unstructured Traffic</a> · <a href="https://github.com/VarunIIITH/MotoVerse">代码</a><details><summary>摘要</summary>论文针对全球南方密集非结构化交通中机动两轮车（MTW）在预测感知研究中被忽视的问题，提出MotoVerse基准，从骑手第一视角构建含949段机动片段和超3.1万个周围交通参与者（含超1.6万辆MTW）轨迹标注的数据集。<br>
◆ 设计两个互补任务：骑手自身机动预判（ERMA）与周围交通参与者轨迹预测（TATP），并提供涵盖动态自车运动、弱交通结构和语境遮挡的MTW专属挑战分类体系以支持挑战感知评估。<br>
◆ 系统评测传统预测模型、通用视觉语言模型、驾驶专用视觉语言模型及视觉-语言-动作模型，揭示视频骨干网络在前五分之一机动片段即接近全观测精度，而零样本视觉语言模型需观测大部分片段。<br>
◆ 发现零样本视觉语言模型（无论通用还是驾驶专用）在两个任务上均接近简单基线，初步LoRA微调可显著提升机动预判但轨迹预测仍落后于传统模型。<br>
◆ 揭示骑手自身运动决定预测难度：所有模型（含静态基线）在左转时误差最高，且在动态自车运动下误差上升，为智能两轮车预测AI提供高挑战性公开基准。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-10">2026-10 · 13 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 13 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.01084">QVR3D: Query-Guided Visual Reasoning for Training-Free 3D Grounding</a> · <a href="https://github.com/jwliao1209/QVR3D">代码</a><p>本文针对免训练3D视觉定位中现有方法依赖场景变换或场景级帧选择、易在查询无关区域浪费视觉容量的问题，提出查询引导的视觉推理框架QVR3D，基于RGB-D观测并利用现成基础模型实现定位。<br>
◆ 核心洞察是有效定位应优先选择能为查询提供证据的观测，而非均匀表示整个场景。<br>
◆ 提出查询引导最大覆盖（QGMC）模块，选择互补且与查询相关的视角，提升帧利用效率。<br>
◆ 提出定位概率估计（GPE）模块，综合实例置信度、属性一致性和关系一致性进行推理。<br>
◆ 框架无需任务特定适配，同时支持单目标和多目标3D定位。<br>
◆ 在ScanRefer和Nr3D上取得最先进零样本性能，QGMC还在多个3D视觉语言任务中提升帧效率。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2601.13401">SQuID: A Benchmark for Quantitative Spatial Reasoning on Satellite Imagery</a><p>论文针对视觉语言模型能流利描述卫星图像却难以完成计数建筑、测量森林面积和计算距离等定量空间推理的问题，提出SQuID基准及配套训练数据和模块化基线方法。<br>
◆ SQuID包含来自四个数据源、587张图像（0.3至1.0米地面采样距离）的2000道问题，覆盖三个难度层级的24种题型，答案由精选分割掩膜或人工共识计算，并按人工标注确定的容差范围评分。<br>
◆ 基准同时发布答案背后的参考掩膜以支持模块化系统评估，并提供基于不相交图像的75687对训练问答（SQuID-Train）。<br>
◆ 在15个评估系统中，最佳零样本端到端VLM仅达28.1%，遥感专用VLM得分更低；作者提出的QASR让LLM编写程序分割图像并用几何算子测量掩膜，达到42.0%。<br>
◆ 在1950道掩膜衍生问题上，QASR改用参考掩膜替代预测掩膜后准确率从42.2%升至82.6%，表明分割是其主要误差来源；Qwen2.5-VL-7B经SQuID-Train微调后从16.1%提升至40.7%。<br>
◆ 多条件问题（Tier 3）在所有设置下都最难，QASR使用参考掩膜时为62.0%，微调后仅13.2%，说明学习度量空间推理的端到端模型仍有很大提升空间。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2606.22617">OmniSpace: Efficient Geometry Awareness for Autonomous Vehicles MLLMs</a><p>本文针对自动驾驶多模态大模型缺乏空间几何感知、现有方法依赖推理时3D辅助模型导致流程复杂和级联失败风险的问题，提出即插即用的OmniSpace范式，仅从纯2D观测实现几何感知空间推理。<br>
◆ 核心发现：当前MLLM的瓶颈在于跨视角对应关系弱和深度估计能力不足。<br>
◆ 方法创新一：设计Camera Pose Injector注入相机位姿信息，增强视角间几何关联。<br>
◆ 方法创新二：提出Multi-view Epipolar Attention模块，显式建模多视角对极几何约束。<br>
◆ 方法创新三：引入3D Geometric Distillation目标，将几何知识蒸馏到模型中，联合缓解上述两大局限。<br>
◆ 实验表现：在nuScenes、Bench2Drive规划基准及nuInstruct风险检测、Omnidrive语言任务和DriveBench泛化评测上均超越现有方法。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29716">Reconstruction-Augmented Visuomotor Pre-Training of 3D-Grounded Bimanual Dexterity from RGB-Only Human Videos</a><p>SpatialDex提出从仅RGB人类视频中进行重建增强的视觉运动预训练，以学习具备3D空间 grounding 的双臂灵巧操作。其核心是在学习人类行为的同时学习其空间上下文，先从视频重建场景几何并估计手部运动，再用手尺寸先验在共享视频级尺度上对齐。<br>
◆ 将重建几何同时作为策略输入和预测目标，使策略在预训练中显式学习空间结构。<br>
◆ 通过门控残差融合把预训练视觉语言模型的token网格 grounding 到重建几何中。<br>
◆ 以双腕预测轨迹为条件生成手指运动，并联合预测未来场景几何与腕/指动作。<br>
在100万人类视频片段上预训练、少量机器人演示微调后，该方法在九个仿真双臂灵巧任务上比SOTA高16.5分、六个真实任务高38.3分，且重建几何预训练比仅手运动预训练高14.2分。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2606.19340">ZeroDex: Zero-Shot Long-Horizon Dexterous Manipulation via Multi-View 3D-Grounded VLM Reasoning</a><p>ZeroDex面向零样本长时程灵巧操作，提出将语言指令通过标定多视角RGB图像落地为可执行三维任务规划的框架，核心是用多视角融合把VLM的二维定位能力提升到操作所需的度量三维量。<br>
◆ 将VLM在2D中的grounding能力通过多视角融合提升至3D，输出接触点、放置目标和工具运动锚点等度量三维量，而非图像空间关键点。<br>
◆ 执行由三维grounding驱动而非学习策略，因此保留VLM的开放世界泛化能力，无需采集示范或针对特定任务与本体做后训练。<br>
◆ VLM将复杂指令分解为原子任务序列，由小型可复用原语库执行，涵盖抓放与工具使用；工具使用通过检索对象中心的原子动作并对齐存储的6D工具轨迹到grounded关键点。<br>
◆ 灵巧执行时将提升的抓取关键点扩展为任务条件化的抓取可供性区域，并用臂手运动生成器产生可行的抓取-运动对。<br>
◆ 真实世界实验中三维grounding精度和任务成功率均优于单视角RGB-D的零样本视觉提示与约束基线，且无示范系统超过用100条任务示范微调的VLA策略。<br>
◆ 进一步展示长时程操作中通过执行验证与重规划从中间失败恢复，并泛化到新场景中的未见物体与工具使用任务。</p></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2610.24676">From Views to Worlds: Active Exploration over 3D Worlds for Vision-Language Models</a> · <a href="https://fangzhou2000.github.io/projects/v2w">代码</a><p>论文针对视觉语言模型受限于被动视角中心感知、难以进行3D空间推理的问题，提出主动探索框架View-to-World（V2W），使模型能从多视角图像出发主动探索3D世界。<br>
◆ 方法首先根据多视角图像重建包含几何、相机位姿和语言接地语义的显式3D世界，并通过视觉与语言接口呈现给VLM。<br>
◆ VLM通过多轮交互从构建的3D世界中迭代获取超越2D图像的空间证据，实现主动的世界中心空间推理。<br>
◆ 该框架可免训练集成到现有VLM中，并可通过强化学习优化探索策略进一步提升性能。<br>
◆ 在空间心理建模基准上的实验表明，V2W在免训练设置下显著提升VLM基线，学习探索策略后达到最先进性能，凸显主动探索对空间智能的重要性。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20312">Reflect After Failure: Brain-Inspired Self-Evolving Agents for Embodied Spatial Intelligence</a><p>本文针对具身空间任务中执行失败难以归因、简单积累交互经验反而强化无效策略的问题，提出受大脑启发的自进化智能体HiMeco。<br>
◆ 受元认知监控和海马记忆巩固启发，通过海马-元认知反思机制诊断感知-探索-规划（PEP）环节的失败原因。<br>
◆ 对比多次执行尝试，提炼可复用的策略与避错指导，避免重复犯错。<br>
◆ 将交互程序抽象为参数化技能，借助证据契约和执行验证决定技能的保留与复用。<br>
◆ 策略与技能指导后续交互，记忆仅在轮次之间更新，模型参数保持冻结。<br>
◆ 在ESI-Bench上取得最先进性能，并在不进化的情况下使EmbSpatial-Bench准确率提升3.94个百分点。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2607.02417">LIME: Learning Intent-aware Camera Motion from Egocentric Video</a><p>本文提出视觉语言条件相机运动生成任务，并设计了LIME模型，从第一人称视频中学习意图感知的相机运动。<br>
◆ 将相机运动建模为一等动作，给定当前RGB观测和自然语言意图，预测下一观测的相对目标相机位姿。<br>
◆ 通过事后标注从第一人称视频挖掘多意图相机运动监督，为每个相对SE(3)目标位姿配对合理意图与观测增益描述。<br>
◆ 模型结合自回归观测增益输出与连续流匹配位姿头，联合预测下一视图应揭示的内容并表征多假设目标视图。<br>
◆ 在视角预测实验和下游机器人任务中验证，LIME能从被动第一人称视频学习意图条件相机运动。<br>
◆ 将普通人录制视频转化为可复用的主动感知原语监督，支持通用视角选择、操作、具身问答和中距离导航。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16945">UniMetric: Universal Metric Scale Recovery for Visual Geometry Foundation Models</a><p>UniMetric针对视觉几何基础模型重建缺乏可靠度量尺度的问题，提出利用常见物体尺寸先验联合约束共享尺度的免训练通用尺度恢复框架。<br>
◆ 方法上通过视觉语言模型获取物体高度区间，并沿估计支撑面法线测量重建物体高度，将语义先验转化为尺度区间。<br>
◆ 采用凸目标函数全局协调各尺度区间，在区间重叠时得到联合可行尺度，否则给出唯一折中解，并将序列级尺度统一应用于点云和相机平移。<br>
◆ 实验证明结合多观测可提升尺度精度，且物体相对高度精确时效果更佳。<br>
◆ 提出MetricBench基准，涵盖十二个具身、驾驶和路侧子集，以传感器真值评估无真值对齐下的度量精度。<br>
◆ 在九个几何基础模型上，平均深度Abs Rel、重建Chamfer距离和轨迹误差分别降低54.2%、83.8%和65.6%，所有模型在三项任务上均获提升。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13849">HorizonNav: Geometry-Guided Video Diffusion for Anticipatory 3D Robot Navigation</a><p>HorizonNav 提出一种面向预见性机器人导航的视频扩散框架，可将单张RGB图像和文本提示转化为几何对齐的合理周边3D空间表示。<br>
◆ 用视觉语言模型理解场景并生成结构化提示，驱动视频扩散生成未来观测，形成从语言目标到预想环境的闭环。<br>
◆ 设计几何引导深度对齐，联合ORB-SLAM3相机位姿与三角化视觉地标约束多视角稠密深度，解决仅靠视频时序一致无法消除的几何不一致。<br>
◆ 构建视频生成、单目SLAM、稠密深度和三角化地标融合的完整导航管线，在无激光雷达下仍能获得可规划3D重建。<br>
◆ 在19场景中，规划可行场景从P20的13/19提升到P81的15/19，RRT成功从62/90提升到75/90。<br>
◆ 走廊研究显示6/25生成相机轨迹违反碰撞约束，RRT在5/6情况下恢复可行方案；15个走廊重建平均误差约0.30米，并主动暴露失败模式。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07982">M3SunAgent: Monocular 3D Spatial Understanding Agent for Metric Depth Estimation and 3D Visual Grounding</a><p>本文针对单目3D空间理解中度量深度估计与3D视觉定位任务分离、空间信息获取不灵活不对齐的问题，提出统一智能体M3SunAgent，以LLM作为任务规划器进行空间视觉编程并协调工具调用。<br>
◆ 方法核心是用LLM灵活生成结构化程序并调度检测、深度估计、VLM、反投影和维度提升等工具，实现两类互补任务的统一处理。<br>
◆ 针对实例级度量深度估计，智能体调用目标检测工具定位目标，在选定点估计深度并聚合为实例级深度预测。<br>
◆ 针对单目3D视觉定位，智能体用VLM工具定位目标并输出基础空间属性，再结合反投影与维度提升工具预测3D边界框。<br>
◆ 构建了包含2,910个样本的M3Sun Instance（M3SI）评测基准，用于两类任务的评估。<br>
◆ 实验中实例级深度估计取得对比模型最佳性能，52.61%的预测实例深度误差低于0.25；3D视觉定位达到41.73%的3D mIoU，超过SOTA模型MonoVLM 3.62%。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.04139">From Sight to Foresight: Predictive Spatial Reasoning in Vision-Language Models</a><p>论文针对现有视觉语言模型和空间推理基准主要关注已观测场景、缺乏对未来空间状态预测能力的问题，提出SpatialMind——一个具备度量尺度空间推理与未来预测能力的视觉语言模型。<br>
◆ 方法核心是度量深度适配器，将空间推理锚定到真实世界尺度，并设计渐进式状态链，以当前空间状态和观测到的动态作为未来预测的基础。<br>
◆ 模型在给定视频前缀后，可预测已观测帧和未观测未来帧中的距离、运动方向与空间关系。<br>
◆ 构建可扩展数据引擎，将实体描述锚定到度量几何以生成问答对和状态监督，并据此建立SpatialMind-30K数据集与SpatialMind-2K基准，覆盖驾驶与日常第一人称场景。<br>
◆ 基准涵盖三个层级共八项任务：当前状态理解、观测动态理解和未来预测。<br>
◆ 实验表明SpatialMind在本基准上显著优于通用模型和空间专用模型，同时在VSI-Bench、OSI-Bench和VLM4D上取得有竞争力的零样本表现。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02021">Task-Adaptive Grounded 3D-Programmers Using 2D VLMs</a><p>本文针对2D视觉语言模型3D理解能力受限于数据规模与推理能力的问题，提出不直接扩展模型到3D，而是通过3D grounding和迭代反馈让2D VLM可靠地操作3D场景。<br>
◆ 提出Canonical Coordinate Framing（CCF），作为统一视觉表示将输入输出锚定到共享欧氏坐标系，解决轴歧义、度量尺度不一致和浮动引用等3D grounding常见问题。<br>
◆ 提出Task-Adaptive Feedback（TAF），以任务自适应的动态反馈闭合推理循环，使2D VLM能在其原生视觉上下文中执行多样化的开放词汇任务。<br>
◆ 基于CCF与TAF构建3D-Prog框架，联合利用二者与强大VLM，无需任何重训练即可完成对象级和场景级的开放词汇3D理解、操作与生成。<br>
◆ 实验表明CCF与TAF联合使用可将2D VLM转化为几何感知的3D程序员，在多种3D任务上取得一致、可解释且高质量的结果。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.01084">QVR3D: Query-Guided Visual Reasoning for Training-Free 3D Grounding</a> · <a href="https://github.com/jwliao1209/QVR3D">代码</a><details><summary>摘要</summary>本文针对免训练3D视觉定位中现有方法依赖场景变换或场景级帧选择、易在查询无关区域浪费视觉容量的问题，提出查询引导的视觉推理框架QVR3D，基于RGB-D观测并利用现成基础模型实现定位。<br>
◆ 核心洞察是有效定位应优先选择能为查询提供证据的观测，而非均匀表示整个场景。<br>
◆ 提出查询引导最大覆盖（QGMC）模块，选择互补且与查询相关的视角，提升帧利用效率。<br>
◆ 提出定位概率估计（GPE）模块，综合实例置信度、属性一致性和关系一致性进行推理。<br>
◆ 框架无需任务特定适配，同时支持单目标和多目标3D定位。<br>
◆ 在ScanRefer和Nr3D上取得最先进零样本性能，QGMC还在多个3D视觉语言任务中提升帧效率。</details></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2601.13401">SQuID: A Benchmark for Quantitative Spatial Reasoning on Satellite Imagery</a><details><summary>摘要</summary>论文针对视觉语言模型能流利描述卫星图像却难以完成计数建筑、测量森林面积和计算距离等定量空间推理的问题，提出SQuID基准及配套训练数据和模块化基线方法。<br>
◆ SQuID包含来自四个数据源、587张图像（0.3至1.0米地面采样距离）的2000道问题，覆盖三个难度层级的24种题型，答案由精选分割掩膜或人工共识计算，并按人工标注确定的容差范围评分。<br>
◆ 基准同时发布答案背后的参考掩膜以支持模块化系统评估，并提供基于不相交图像的75687对训练问答（SQuID-Train）。<br>
◆ 在15个评估系统中，最佳零样本端到端VLM仅达28.1%，遥感专用VLM得分更低；作者提出的QASR让LLM编写程序分割图像并用几何算子测量掩膜，达到42.0%。<br>
◆ 在1950道掩膜衍生问题上，QASR改用参考掩膜替代预测掩膜后准确率从42.2%升至82.6%，表明分割是其主要误差来源；Qwen2.5-VL-7B经SQuID-Train微调后从16.1%提升至40.7%。<br>
◆ 多条件问题（Tier 3）在所有设置下都最难，QASR使用参考掩膜时为62.0%，微调后仅13.2%，说明学习度量空间推理的端到端模型仍有很大提升空间。</details></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2606.22617">OmniSpace: Efficient Geometry Awareness for Autonomous Vehicles MLLMs</a><details><summary>摘要</summary>本文针对自动驾驶多模态大模型缺乏空间几何感知、现有方法依赖推理时3D辅助模型导致流程复杂和级联失败风险的问题，提出即插即用的OmniSpace范式，仅从纯2D观测实现几何感知空间推理。<br>
◆ 核心发现：当前MLLM的瓶颈在于跨视角对应关系弱和深度估计能力不足。<br>
◆ 方法创新一：设计Camera Pose Injector注入相机位姿信息，增强视角间几何关联。<br>
◆ 方法创新二：提出Multi-view Epipolar Attention模块，显式建模多视角对极几何约束。<br>
◆ 方法创新三：引入3D Geometric Distillation目标，将几何知识蒸馏到模型中，联合缓解上述两大局限。<br>
◆ 实验表现：在nuScenes、Bench2Drive规划基准及nuInstruct风险检测、Omnidrive语言任务和DriveBench泛化评测上均超越现有方法。</details></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29716">Reconstruction-Augmented Visuomotor Pre-Training of 3D-Grounded Bimanual Dexterity from RGB-Only Human Videos</a><details><summary>摘要</summary>SpatialDex提出从仅RGB人类视频中进行重建增强的视觉运动预训练，以学习具备3D空间 grounding 的双臂灵巧操作。其核心是在学习人类行为的同时学习其空间上下文，先从视频重建场景几何并估计手部运动，再用手尺寸先验在共享视频级尺度上对齐。<br>
◆ 将重建几何同时作为策略输入和预测目标，使策略在预训练中显式学习空间结构。<br>
◆ 通过门控残差融合把预训练视觉语言模型的token网格 grounding 到重建几何中。<br>
◆ 以双腕预测轨迹为条件生成手指运动，并联合预测未来场景几何与腕/指动作。<br>
在100万人类视频片段上预训练、少量机器人演示微调后，该方法在九个仿真双臂灵巧任务上比SOTA高16.5分、六个真实任务高38.3分，且重建几何预训练比仅手运动预训练高14.2分。</details></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2606.19340">ZeroDex: Zero-Shot Long-Horizon Dexterous Manipulation via Multi-View 3D-Grounded VLM Reasoning</a><details><summary>摘要</summary>ZeroDex面向零样本长时程灵巧操作，提出将语言指令通过标定多视角RGB图像落地为可执行三维任务规划的框架，核心是用多视角融合把VLM的二维定位能力提升到操作所需的度量三维量。<br>
◆ 将VLM在2D中的grounding能力通过多视角融合提升至3D，输出接触点、放置目标和工具运动锚点等度量三维量，而非图像空间关键点。<br>
◆ 执行由三维grounding驱动而非学习策略，因此保留VLM的开放世界泛化能力，无需采集示范或针对特定任务与本体做后训练。<br>
◆ VLM将复杂指令分解为原子任务序列，由小型可复用原语库执行，涵盖抓放与工具使用；工具使用通过检索对象中心的原子动作并对齐存储的6D工具轨迹到grounded关键点。<br>
◆ 灵巧执行时将提升的抓取关键点扩展为任务条件化的抓取可供性区域，并用臂手运动生成器产生可行的抓取-运动对。<br>
◆ 真实世界实验中三维grounding精度和任务成功率均优于单视角RGB-D的零样本视觉提示与约束基线，且无示范系统超过用100条任务示范微调的VLA策略。<br>
◆ 进一步展示长时程操作中通过执行验证与重规划从中间失败恢复，并泛化到新场景中的未见物体与工具使用任务。</details></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2610.24676">From Views to Worlds: Active Exploration over 3D Worlds for Vision-Language Models</a> · <a href="https://fangzhou2000.github.io/projects/v2w">代码</a><details><summary>摘要</summary>论文针对视觉语言模型受限于被动视角中心感知、难以进行3D空间推理的问题，提出主动探索框架View-to-World（V2W），使模型能从多视角图像出发主动探索3D世界。<br>
◆ 方法首先根据多视角图像重建包含几何、相机位姿和语言接地语义的显式3D世界，并通过视觉与语言接口呈现给VLM。<br>
◆ VLM通过多轮交互从构建的3D世界中迭代获取超越2D图像的空间证据，实现主动的世界中心空间推理。<br>
◆ 该框架可免训练集成到现有VLM中，并可通过强化学习优化探索策略进一步提升性能。<br>
◆ 在空间心理建模基准上的实验表明，V2W在免训练设置下显著提升VLM基线，学习探索策略后达到最先进性能，凸显主动探索对空间智能的重要性。</details></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20312">Reflect After Failure: Brain-Inspired Self-Evolving Agents for Embodied Spatial Intelligence</a><details><summary>摘要</summary>本文针对具身空间任务中执行失败难以归因、简单积累交互经验反而强化无效策略的问题，提出受大脑启发的自进化智能体HiMeco。<br>
◆ 受元认知监控和海马记忆巩固启发，通过海马-元认知反思机制诊断感知-探索-规划（PEP）环节的失败原因。<br>
◆ 对比多次执行尝试，提炼可复用的策略与避错指导，避免重复犯错。<br>
◆ 将交互程序抽象为参数化技能，借助证据契约和执行验证决定技能的保留与复用。<br>
◆ 策略与技能指导后续交互，记忆仅在轮次之间更新，模型参数保持冻结。<br>
◆ 在ESI-Bench上取得最先进性能，并在不进化的情况下使EmbSpatial-Bench准确率提升3.94个百分点。</details></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2607.02417">LIME: Learning Intent-aware Camera Motion from Egocentric Video</a><details><summary>摘要</summary>本文提出视觉语言条件相机运动生成任务，并设计了LIME模型，从第一人称视频中学习意图感知的相机运动。<br>
◆ 将相机运动建模为一等动作，给定当前RGB观测和自然语言意图，预测下一观测的相对目标相机位姿。<br>
◆ 通过事后标注从第一人称视频挖掘多意图相机运动监督，为每个相对SE(3)目标位姿配对合理意图与观测增益描述。<br>
◆ 模型结合自回归观测增益输出与连续流匹配位姿头，联合预测下一视图应揭示的内容并表征多假设目标视图。<br>
◆ 在视角预测实验和下游机器人任务中验证，LIME能从被动第一人称视频学习意图条件相机运动。<br>
◆ 将普通人录制视频转化为可复用的主动感知原语监督，支持通用视角选择、操作、具身问答和中距离导航。</details></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16945">UniMetric: Universal Metric Scale Recovery for Visual Geometry Foundation Models</a><details><summary>摘要</summary>UniMetric针对视觉几何基础模型重建缺乏可靠度量尺度的问题，提出利用常见物体尺寸先验联合约束共享尺度的免训练通用尺度恢复框架。<br>
◆ 方法上通过视觉语言模型获取物体高度区间，并沿估计支撑面法线测量重建物体高度，将语义先验转化为尺度区间。<br>
◆ 采用凸目标函数全局协调各尺度区间，在区间重叠时得到联合可行尺度，否则给出唯一折中解，并将序列级尺度统一应用于点云和相机平移。<br>
◆ 实验证明结合多观测可提升尺度精度，且物体相对高度精确时效果更佳。<br>
◆ 提出MetricBench基准，涵盖十二个具身、驾驶和路侧子集，以传感器真值评估无真值对齐下的度量精度。<br>
◆ 在九个几何基础模型上，平均深度Abs Rel、重建Chamfer距离和轨迹误差分别降低54.2%、83.8%和65.6%，所有模型在三项任务上均获提升。</details></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13849">HorizonNav: Geometry-Guided Video Diffusion for Anticipatory 3D Robot Navigation</a><details><summary>摘要</summary>HorizonNav 提出一种面向预见性机器人导航的视频扩散框架，可将单张RGB图像和文本提示转化为几何对齐的合理周边3D空间表示。<br>
◆ 用视觉语言模型理解场景并生成结构化提示，驱动视频扩散生成未来观测，形成从语言目标到预想环境的闭环。<br>
◆ 设计几何引导深度对齐，联合ORB-SLAM3相机位姿与三角化视觉地标约束多视角稠密深度，解决仅靠视频时序一致无法消除的几何不一致。<br>
◆ 构建视频生成、单目SLAM、稠密深度和三角化地标融合的完整导航管线，在无激光雷达下仍能获得可规划3D重建。<br>
◆ 在19场景中，规划可行场景从P20的13/19提升到P81的15/19，RRT成功从62/90提升到75/90。<br>
◆ 走廊研究显示6/25生成相机轨迹违反碰撞约束，RRT在5/6情况下恢复可行方案；15个走廊重建平均误差约0.30米，并主动暴露失败模式。</details></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07982">M3SunAgent: Monocular 3D Spatial Understanding Agent for Metric Depth Estimation and 3D Visual Grounding</a><details><summary>摘要</summary>本文针对单目3D空间理解中度量深度估计与3D视觉定位任务分离、空间信息获取不灵活不对齐的问题，提出统一智能体M3SunAgent，以LLM作为任务规划器进行空间视觉编程并协调工具调用。<br>
◆ 方法核心是用LLM灵活生成结构化程序并调度检测、深度估计、VLM、反投影和维度提升等工具，实现两类互补任务的统一处理。<br>
◆ 针对实例级度量深度估计，智能体调用目标检测工具定位目标，在选定点估计深度并聚合为实例级深度预测。<br>
◆ 针对单目3D视觉定位，智能体用VLM工具定位目标并输出基础空间属性，再结合反投影与维度提升工具预测3D边界框。<br>
◆ 构建了包含2,910个样本的M3Sun Instance（M3SI）评测基准，用于两类任务的评估。<br>
◆ 实验中实例级深度估计取得对比模型最佳性能，52.61%的预测实例深度误差低于0.25；3D视觉定位达到41.73%的3D mIoU，超过SOTA模型MonoVLM 3.62%。</details></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.04139">From Sight to Foresight: Predictive Spatial Reasoning in Vision-Language Models</a><details><summary>摘要</summary>论文针对现有视觉语言模型和空间推理基准主要关注已观测场景、缺乏对未来空间状态预测能力的问题，提出SpatialMind——一个具备度量尺度空间推理与未来预测能力的视觉语言模型。<br>
◆ 方法核心是度量深度适配器，将空间推理锚定到真实世界尺度，并设计渐进式状态链，以当前空间状态和观测到的动态作为未来预测的基础。<br>
◆ 模型在给定视频前缀后，可预测已观测帧和未观测未来帧中的距离、运动方向与空间关系。<br>
◆ 构建可扩展数据引擎，将实体描述锚定到度量几何以生成问答对和状态监督，并据此建立SpatialMind-30K数据集与SpatialMind-2K基准，覆盖驾驶与日常第一人称场景。<br>
◆ 基准涵盖三个层级共八项任务：当前状态理解、观测动态理解和未来预测。<br>
◆ 实验表明SpatialMind在本基准上显著优于通用模型和空间专用模型，同时在VSI-Bench、OSI-Bench和VLM4D上取得有竞争力的零样本表现。</details></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02021">Task-Adaptive Grounded 3D-Programmers Using 2D VLMs</a><details><summary>摘要</summary>本文针对2D视觉语言模型3D理解能力受限于数据规模与推理能力的问题，提出不直接扩展模型到3D，而是通过3D grounding和迭代反馈让2D VLM可靠地操作3D场景。<br>
◆ 提出Canonical Coordinate Framing（CCF），作为统一视觉表示将输入输出锚定到共享欧氏坐标系，解决轴歧义、度量尺度不一致和浮动引用等3D grounding常见问题。<br>
◆ 提出Task-Adaptive Feedback（TAF），以任务自适应的动态反馈闭合推理循环，使2D VLM能在其原生视觉上下文中执行多样化的开放词汇任务。<br>
◆ 基于CCF与TAF构建3D-Prog框架，联合利用二者与强大VLM，无需任何重训练即可完成对象级和场景级的开放词汇3D理解、操作与生成。<br>
◆ 实验表明CCF与TAF联合使用可将2D VLM转化为几何感知的3D程序员，在多种3D任务上取得一致、可解释且高质量的结果。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-09">2026-09 · 12 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 12 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2612.08017">EgoRecall: 3D Visual Grounding from Streaming Egocentric Observations</a><p>论文提出流式自我中心3D视觉定位任务，并构建首个基准EgoRecall以解决仅凭查询时刻部分观测历史解析指称表达的问题。<br>
◆ 任务定义要求智能体利用查询时可得的局部观测历史而非完整场景表示进行3D视觉定位，查询可依赖对象被遇到的时间、方式及空间关系。<br>
◆ 构建包含225万条带时间戳查询的基准，通过组合式DSL生成，涵盖观测历史、自我中心关系与异中心结构，查询可指向当前可见或先前观测对象，需持久场景记忆。<br>
◆ 评估VLM、3D和基于记忆的方法，采用分离感知与定位的协议，最强系统仅达14.1 F1，表明任务极具挑战性。<br>
◆ 实验表明建模观测历史和相机相对关系可提升性能，但不再可见的目标仍尤其困难。<br>
◆ 将开源代码和数据集。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38755">Agentic Relative Camera Pose Estimation via Learned Ranking and Verification</a><p>论文针对多样场景下单一相机位姿估计器难以最优的问题，提出PoseAgent智能体框架，通过可学习的排序与验证动态编排多个位姿估计器。<br>
◆ 核心观察：不同估计器在宽基线、弱纹理、外观变化和遮挡等挑战下表现互补，跨基准和单对图像存在显著性能差异。<br>
◆ 方法流程：先由画像智能体提取与位姿估计相关的外观、语义和几何特征（如场景类型），再由学习排序智能体预测各估计器的相对胜任度。<br>
◆ 执行与回退：运行排名最高的估计器，由学习验证智能体预测位姿误差；验证不通过时自适应调用排名较低的估计器，直至候选被接受或达到执行预算。<br>
◆ 验证创新：所提出的验证网络预测位姿误差的精度优于先前模型。<br>
◆ 实验结果：在ARKitScenes、MegaDepth、ScanNet++和RealEstate10K上，AUC@5度较最强单估计器最高提升4.2%。<br>
◆ 对比优势：在ARKitScenes上还优于基于VLM的智能体（含相同验证器和回退策略的VLM排序器），证明了学习排序与验证的有效性。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34148">Geometric Encoding for Spatial Reasoning in Vision-Language Models</a><p>本文针对视觉语言模型在视频空间推理（如距离、尺寸、跨帧物体身份）上远弱于物体识别的问题，提出Geometric Code感知到几何的流水线，用显式空间结构作为上下文增强推理。<br>
◆ 方法要点：感知层对单目RGB视频做物体分割分类，并恢复深度、相机位姿与内参。<br>
◆ 确定性几何引擎将输出反投影、合并、清洗为空间码，含物体位置、尺寸、计数、物体间距离、出现顺序和房间几何。<br>
◆ 空间码序列化进VLM提示词，可与视频并用或完全替代视频，且全流程无需训练或微调任何组件。<br>
◆ 在VSI-Bench上，2B和4B开源模型加入空间码后平均准确率比仅用帧的基线提升4.1分，绝对距离等数值估计任务提升最大（+24.1分）。<br>
◆ 结果表明，通过语言通道传递显式计算几何，可恢复小VLM无法仅从像素中提取的空间能力。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33109">Toward Comprehensive 3D Grounding: Orientation Grounding through Vision-Language Models</a><p>本文针对现有3D视觉语言模型仅关注物体位置而忽视朝向的问题，提出朝向定位任务并构建ReferOri数据集与OG-VLM模型。<br>
◆ 首次定义朝向定位任务，要求从语言或框查询预测物体的6D朝向与轴对称性，涵盖单视图和多视图场景。<br>
◆ 构建ReferOri数据集，包含331K多视图和387K单视图查询，通过可扩展重建、一致性检查与人工验证获得。<br>
◆ 提出OG-VLM模型，引入结构化框/朝向输出、符号与对称性令牌以及几何感知辅助损失。<br>
◆ 实验表明OG-VLM在单视图和多视图基准上显著优于朝向感知VLM基线，并在场景级指称基准上超越物体级朝向基础模型。<br>
◆ 下游结果验证了显式朝向定位对朝向相关空间推理的有效性，证明其是超越定位的独立可学习能力。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2607.03261">OmniLayout: A Schematic-Coupled Multimodal Benchmark for Constraint-Aware Geometric Reasoning in PCB Layout</a><p>本文针对大语言模型在严格空间与功能约束下的密集布局推理能力尚未被探索的问题，提出了首个面向PCB布局放置推理的基准OmniLayout，将原理图耦合的多模态信息与几何、布线、连接约束结合用于评测。<br>
◆ 构建了包含1681个工业级原理图耦合PCB布局的数据集，并设计四类任务：IC物理放置的几何推理（77.24K个受板边界约束的放置实例）、可布线性感知的放置推理、电气功能保持（原理图指定的连接与功能正确性）以及调用外部工具的工具增强智能体推理。<br>
◆ 实验揭示当前LLM在PCB布局放置上存在明显局限，包括几何推理能力薄弱、可布线性优化差以及电气功能保持不一致。<br>
◆ 创新点在于首次将原理图耦合信息与多模态约束引入布局基准，系统刻画了约束感知几何推理的评测维度。<br>
◆ 该基准为评估和推动LLM在EDA实际工作流中的约束推理能力提供了标准化测试平台。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2606.19253">OneCanvas: 3D Scene Understanding via Panoramic Reprojection</a><p>OneCanvas针对现有VLM三维场景理解依赖复杂几何编码器或大训练预算的问题，提出将多视角patch特征聚合到单张等距柱状全景画布的统一表示方法。<br>
◆ 方法核心是将每个patch用深度和相机位姿反投影到3D世界坐标，再按该点相对画布原点的连续经纬度放置到画布上，不做栅格化或跨视角融合。<br>
◆ 为弥补世界坐标坍缩为角度坐标丢失的深度信息，为每个patch特征加入其度量坐标的3D位置嵌入，使所有帧的patch共享同一空间坐标系且无需改动骨干网络。<br>
◆ 预训练VLM像消费普通图像一样直接处理该表示，画布可居中于任意感兴趣的位姿，天然支持机器人与具身AI所需的特定视角情境推理。<br>
◆ 基于该表示引入空间预训练课程：将真实图像中的物体patch特征程序化放置到空白画布的指定3D位置，在线生成覆盖广泛空间推理任务的监督信号，并控制答案分布以减少空间推理捷径。<br>
◆ 实验上在SQA3D和VSI-Bench上取得最先进结果，并在SPBench上泛化到分布外数据，训练算力比性能最接近的竞争者少一个数量级。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30056">M3GD: Multi-Modal Multi-View Geometric Diffusion for Camera--LiDAR Novel View Synthesis</a><p>M3GD针对机器人新视角合成中仅依赖图像、忽视LiDAR互补信息的问题，提出一种相机-LiDAR多模态生成式新视角合成表示方法，将独立预训练的2D图像与3D点云基础模型组合起来，无需单独预训练跨模态转换器。<br>
◆ 发现经相机投影后，冻结的LiDAR特征与图像特征具有显著共享空间结构，可自然构成跨模态表示。<br>
◆ 通过该结构以LiDAR为条件进行生成：将显式几何统计与学习到的点云描述符组合成图像潜空间网格上的视角对齐数据包，经轻量残差适配器注入多视角流匹配生成器，同时保持其潜空间、解码器和训练目标不变。<br>
◆ 在GrandTour数据集上，相比同一骨干的纯图像版本，M3GD提升了目标视角RGB与深度合成质量。<br>
◆ 消融实验表明增益来自像素对齐的LiDAR内容，且目标视角LiDAR作为几何查询将请求视角与源观测关联起来。<br>
◆ 在地面机器人上的部署验证了实际可行性，并可通过欧拉积分步数配置质量与成本的权衡。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29835">Retrieve-to-Localize: Bridging Large Language Models and LiDAR Geometry for Spatial Grounding</a><p>论文针对LiDAR空间感知中仅靠检测定位难以回答复杂空间关系并接地目标的问题，提出利用LLM语言先验理解复杂空间问题并在LiDAR几何中定位目标。为此构建SpatialLiDAR-QA，融合单步与多步关系接地及互补空间理解任务。并提出SpatialLiDAR-LM，将LiDAR点特征与LLM对齐，通过语言条件的位置感知提案检索和局部点细化实现坐标接地。<br>
◆构建SpatialLiDAR-QA数据集，支持单步与多步关系接地及辅助空间理解任务。<br>
◆提出SpatialLiDAR-LM，将LiDAR点特征与LLM语义空间对齐，并用语言条件的位置感知提案检索与局部点细化定位目标。<br>
◆其坐标直接来自局部LiDAR几何而非文本语言解码，在精确坐标预测上显著优于代表性LiDAR-language模型和多相机VLM。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25841">Metric-Bench: Exploring In-context Spatial Metric Reasoning in VLMs for Indoor Scenes</a><p>论文提出 Metric-Bench，一个利用图像内已知物理尺寸参考物来引导室内场景上下文空间度量推理的 VLM 基准。<br>
◆ 它通过参考物引导模型隐式学习无需相机内参的 2D 到 3D 映射，摆脱刚性像素级监督。<br>
◆ 作者提出 MetricReasoner，一种结合结构化提示与可验证数值奖励的参考物接地度量推理强化微调方法。<br>
实验显示该方法在 Metric-Bench 上显著提升空间度量理解，超过现有甚至更大专有模型 43.1%。<br>
它还提升下游具身性能，RoboSpatial 总体准确率较空间专用模型高 30.4%，ERQA 高 9.3%。<br>
同时在 V*Bench、BLINK 等通用基准上也取得增益，表明该适配不一定损害通用 VLM 能力。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19554">VABench: Measuring Embodied Spatial Intelligence through Visual Demonstrations, Active Perception, and Metric Control</a><p>论文针对通用多模态大模型在观测不完整条件下难以完成具身空间任务的问题，提出VABench基准，通过RGB演示、主动视角选择与度量笛卡尔指令评估“观察—推理—行动—修正”完整闭环。<br>
◆ 方法上不给模型特权物体位姿、 oracle轨迹或学习动作头，仅由模型无关的固定控制器执行模型指定的目标，模型须从演示学习流程、主动选相机视角、发出度量指令并依据执行反馈修正。<br>
◆ 基准含14个基础任务族（11单臂、3双臂）、7个留出几何布局变体及五物体长时程组合赛道，在每任务20个物理验证种子上做三次独立运行。<br>
◆ 最优模型目标定位达100.0%、空间关系达78.9%，但三运行宏平均任务成功率仅53.93±3.17%。<br>
◆ 主动相机控制显著优于被动多视角观测，一组成对比较中成功率由27.86%升至57.50%。<br>
◆ 留出几何迁移可使任务成功率下降超30个百分点，且无模型完成严格长时程回合，尽管部分进展可观。</p></td></tr>
<tr><td>2026.09.05</td><td><a href="https://arxiv.org/pdf/2609.06004">Geometry-Aware Test-Time Learning for Quantitative Spatial Reasoning</a><p>本文针对视觉语言模型在分布偏移下定量空间推理脆弱、缺乏3D监督导致预测不一致的问题，提出几何感知的测试时学习框架TTL-SR，利用几何一致性约束和无标签测试数据实现目标域自适应。<br>
◆ 通过为输入查询增广几何耦合的辅助查询，构建多视角几何约束信号。<br>
◆ 采用自适应几何触发机制过滤不可靠预测，生成结构化的token级伪标签。<br>
◆ 仅使用测试数据，在几何感知的多目标损失下更新模型参数，无需3D标注。<br>
◆ 在Q-Spatial-ScanNet数据集上，Qwen3-VL-4B-Instruct准确率提升6.47%，SpatialRGPT-VILA-1.5-8B提升9.41%。<br>
◆ 实验表明该方法有效缓解分布偏移下的空间推理脆弱性，显著提升定量空间推理性能。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.04741">Where to Look Matters: Learning Influential Views for VLM-based 3D Visual Grounding</a> · <a href="https://ivsground.github.io/">代码</a><p>本文针对零样本3D视觉定位中依赖启发式规则选择相机视角、忽视定位相关性的问题，提出IVSGround框架，学习面向VLM的影响力视角选择。<br>
◆ 用轻量级视角选择器替代固定启发式规则，训练其识别能为定位提供判别性证据的视角。<br>
◆ 通过推理VLM反馈并采用两阶段拒绝采样生成训练监督信号，解决视角选择器缺乏监督的问题。<br>
◆ 推理时，选择器为每个候选对象预测查询条件化的影响力视角，再由冻结的推理VLM通过对比式定位进行评估。<br>
◆ 在ScanRefer和NR3D数据集上，IVSGround持续优于现有零样本管线，验证了“看哪里”对3D视觉定位的关键作用。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2612.08017">EgoRecall: 3D Visual Grounding from Streaming Egocentric Observations</a><details><summary>摘要</summary>论文提出流式自我中心3D视觉定位任务，并构建首个基准EgoRecall以解决仅凭查询时刻部分观测历史解析指称表达的问题。<br>
◆ 任务定义要求智能体利用查询时可得的局部观测历史而非完整场景表示进行3D视觉定位，查询可依赖对象被遇到的时间、方式及空间关系。<br>
◆ 构建包含225万条带时间戳查询的基准，通过组合式DSL生成，涵盖观测历史、自我中心关系与异中心结构，查询可指向当前可见或先前观测对象，需持久场景记忆。<br>
◆ 评估VLM、3D和基于记忆的方法，采用分离感知与定位的协议，最强系统仅达14.1 F1，表明任务极具挑战性。<br>
◆ 实验表明建模观测历史和相机相对关系可提升性能，但不再可见的目标仍尤其困难。<br>
◆ 将开源代码和数据集。</details></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38755">Agentic Relative Camera Pose Estimation via Learned Ranking and Verification</a><details><summary>摘要</summary>论文针对多样场景下单一相机位姿估计器难以最优的问题，提出PoseAgent智能体框架，通过可学习的排序与验证动态编排多个位姿估计器。<br>
◆ 核心观察：不同估计器在宽基线、弱纹理、外观变化和遮挡等挑战下表现互补，跨基准和单对图像存在显著性能差异。<br>
◆ 方法流程：先由画像智能体提取与位姿估计相关的外观、语义和几何特征（如场景类型），再由学习排序智能体预测各估计器的相对胜任度。<br>
◆ 执行与回退：运行排名最高的估计器，由学习验证智能体预测位姿误差；验证不通过时自适应调用排名较低的估计器，直至候选被接受或达到执行预算。<br>
◆ 验证创新：所提出的验证网络预测位姿误差的精度优于先前模型。<br>
◆ 实验结果：在ARKitScenes、MegaDepth、ScanNet++和RealEstate10K上，AUC@5度较最强单估计器最高提升4.2%。<br>
◆ 对比优势：在ARKitScenes上还优于基于VLM的智能体（含相同验证器和回退策略的VLM排序器），证明了学习排序与验证的有效性。</details></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34148">Geometric Encoding for Spatial Reasoning in Vision-Language Models</a><details><summary>摘要</summary>本文针对视觉语言模型在视频空间推理（如距离、尺寸、跨帧物体身份）上远弱于物体识别的问题，提出Geometric Code感知到几何的流水线，用显式空间结构作为上下文增强推理。<br>
◆ 方法要点：感知层对单目RGB视频做物体分割分类，并恢复深度、相机位姿与内参。<br>
◆ 确定性几何引擎将输出反投影、合并、清洗为空间码，含物体位置、尺寸、计数、物体间距离、出现顺序和房间几何。<br>
◆ 空间码序列化进VLM提示词，可与视频并用或完全替代视频，且全流程无需训练或微调任何组件。<br>
◆ 在VSI-Bench上，2B和4B开源模型加入空间码后平均准确率比仅用帧的基线提升4.1分，绝对距离等数值估计任务提升最大（+24.1分）。<br>
◆ 结果表明，通过语言通道传递显式计算几何，可恢复小VLM无法仅从像素中提取的空间能力。</details></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33109">Toward Comprehensive 3D Grounding: Orientation Grounding through Vision-Language Models</a><details><summary>摘要</summary>本文针对现有3D视觉语言模型仅关注物体位置而忽视朝向的问题，提出朝向定位任务并构建ReferOri数据集与OG-VLM模型。<br>
◆ 首次定义朝向定位任务，要求从语言或框查询预测物体的6D朝向与轴对称性，涵盖单视图和多视图场景。<br>
◆ 构建ReferOri数据集，包含331K多视图和387K单视图查询，通过可扩展重建、一致性检查与人工验证获得。<br>
◆ 提出OG-VLM模型，引入结构化框/朝向输出、符号与对称性令牌以及几何感知辅助损失。<br>
◆ 实验表明OG-VLM在单视图和多视图基准上显著优于朝向感知VLM基线，并在场景级指称基准上超越物体级朝向基础模型。<br>
◆ 下游结果验证了显式朝向定位对朝向相关空间推理的有效性，证明其是超越定位的独立可学习能力。</details></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2607.03261">OmniLayout: A Schematic-Coupled Multimodal Benchmark for Constraint-Aware Geometric Reasoning in PCB Layout</a><details><summary>摘要</summary>本文针对大语言模型在严格空间与功能约束下的密集布局推理能力尚未被探索的问题，提出了首个面向PCB布局放置推理的基准OmniLayout，将原理图耦合的多模态信息与几何、布线、连接约束结合用于评测。<br>
◆ 构建了包含1681个工业级原理图耦合PCB布局的数据集，并设计四类任务：IC物理放置的几何推理（77.24K个受板边界约束的放置实例）、可布线性感知的放置推理、电气功能保持（原理图指定的连接与功能正确性）以及调用外部工具的工具增强智能体推理。<br>
◆ 实验揭示当前LLM在PCB布局放置上存在明显局限，包括几何推理能力薄弱、可布线性优化差以及电气功能保持不一致。<br>
◆ 创新点在于首次将原理图耦合信息与多模态约束引入布局基准，系统刻画了约束感知几何推理的评测维度。<br>
◆ 该基准为评估和推动LLM在EDA实际工作流中的约束推理能力提供了标准化测试平台。</details></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2606.19253">OneCanvas: 3D Scene Understanding via Panoramic Reprojection</a><details><summary>摘要</summary>OneCanvas针对现有VLM三维场景理解依赖复杂几何编码器或大训练预算的问题，提出将多视角patch特征聚合到单张等距柱状全景画布的统一表示方法。<br>
◆ 方法核心是将每个patch用深度和相机位姿反投影到3D世界坐标，再按该点相对画布原点的连续经纬度放置到画布上，不做栅格化或跨视角融合。<br>
◆ 为弥补世界坐标坍缩为角度坐标丢失的深度信息，为每个patch特征加入其度量坐标的3D位置嵌入，使所有帧的patch共享同一空间坐标系且无需改动骨干网络。<br>
◆ 预训练VLM像消费普通图像一样直接处理该表示，画布可居中于任意感兴趣的位姿，天然支持机器人与具身AI所需的特定视角情境推理。<br>
◆ 基于该表示引入空间预训练课程：将真实图像中的物体patch特征程序化放置到空白画布的指定3D位置，在线生成覆盖广泛空间推理任务的监督信号，并控制答案分布以减少空间推理捷径。<br>
◆ 实验上在SQA3D和VSI-Bench上取得最先进结果，并在SPBench上泛化到分布外数据，训练算力比性能最接近的竞争者少一个数量级。</details></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30056">M3GD: Multi-Modal Multi-View Geometric Diffusion for Camera--LiDAR Novel View Synthesis</a><details><summary>摘要</summary>M3GD针对机器人新视角合成中仅依赖图像、忽视LiDAR互补信息的问题，提出一种相机-LiDAR多模态生成式新视角合成表示方法，将独立预训练的2D图像与3D点云基础模型组合起来，无需单独预训练跨模态转换器。<br>
◆ 发现经相机投影后，冻结的LiDAR特征与图像特征具有显著共享空间结构，可自然构成跨模态表示。<br>
◆ 通过该结构以LiDAR为条件进行生成：将显式几何统计与学习到的点云描述符组合成图像潜空间网格上的视角对齐数据包，经轻量残差适配器注入多视角流匹配生成器，同时保持其潜空间、解码器和训练目标不变。<br>
◆ 在GrandTour数据集上，相比同一骨干的纯图像版本，M3GD提升了目标视角RGB与深度合成质量。<br>
◆ 消融实验表明增益来自像素对齐的LiDAR内容，且目标视角LiDAR作为几何查询将请求视角与源观测关联起来。<br>
◆ 在地面机器人上的部署验证了实际可行性，并可通过欧拉积分步数配置质量与成本的权衡。</details></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29835">Retrieve-to-Localize: Bridging Large Language Models and LiDAR Geometry for Spatial Grounding</a><details><summary>摘要</summary>论文针对LiDAR空间感知中仅靠检测定位难以回答复杂空间关系并接地目标的问题，提出利用LLM语言先验理解复杂空间问题并在LiDAR几何中定位目标。为此构建SpatialLiDAR-QA，融合单步与多步关系接地及互补空间理解任务。并提出SpatialLiDAR-LM，将LiDAR点特征与LLM对齐，通过语言条件的位置感知提案检索和局部点细化实现坐标接地。<br>
◆构建SpatialLiDAR-QA数据集，支持单步与多步关系接地及辅助空间理解任务。<br>
◆提出SpatialLiDAR-LM，将LiDAR点特征与LLM语义空间对齐，并用语言条件的位置感知提案检索与局部点细化定位目标。<br>
◆其坐标直接来自局部LiDAR几何而非文本语言解码，在精确坐标预测上显著优于代表性LiDAR-language模型和多相机VLM。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25841">Metric-Bench: Exploring In-context Spatial Metric Reasoning in VLMs for Indoor Scenes</a><details><summary>摘要</summary>论文提出 Metric-Bench，一个利用图像内已知物理尺寸参考物来引导室内场景上下文空间度量推理的 VLM 基准。<br>
◆ 它通过参考物引导模型隐式学习无需相机内参的 2D 到 3D 映射，摆脱刚性像素级监督。<br>
◆ 作者提出 MetricReasoner，一种结合结构化提示与可验证数值奖励的参考物接地度量推理强化微调方法。<br>
实验显示该方法在 Metric-Bench 上显著提升空间度量理解，超过现有甚至更大专有模型 43.1%。<br>
它还提升下游具身性能，RoboSpatial 总体准确率较空间专用模型高 30.4%，ERQA 高 9.3%。<br>
同时在 V*Bench、BLINK 等通用基准上也取得增益，表明该适配不一定损害通用 VLM 能力。</details></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19554">VABench: Measuring Embodied Spatial Intelligence through Visual Demonstrations, Active Perception, and Metric Control</a><details><summary>摘要</summary>论文针对通用多模态大模型在观测不完整条件下难以完成具身空间任务的问题，提出VABench基准，通过RGB演示、主动视角选择与度量笛卡尔指令评估“观察—推理—行动—修正”完整闭环。<br>
◆ 方法上不给模型特权物体位姿、 oracle轨迹或学习动作头，仅由模型无关的固定控制器执行模型指定的目标，模型须从演示学习流程、主动选相机视角、发出度量指令并依据执行反馈修正。<br>
◆ 基准含14个基础任务族（11单臂、3双臂）、7个留出几何布局变体及五物体长时程组合赛道，在每任务20个物理验证种子上做三次独立运行。<br>
◆ 最优模型目标定位达100.0%、空间关系达78.9%，但三运行宏平均任务成功率仅53.93±3.17%。<br>
◆ 主动相机控制显著优于被动多视角观测，一组成对比较中成功率由27.86%升至57.50%。<br>
◆ 留出几何迁移可使任务成功率下降超30个百分点，且无模型完成严格长时程回合，尽管部分进展可观。</details></td></tr>
<tr><td>2026.09.05</td><td><a href="https://arxiv.org/pdf/2609.06004">Geometry-Aware Test-Time Learning for Quantitative Spatial Reasoning</a><details><summary>摘要</summary>本文针对视觉语言模型在分布偏移下定量空间推理脆弱、缺乏3D监督导致预测不一致的问题，提出几何感知的测试时学习框架TTL-SR，利用几何一致性约束和无标签测试数据实现目标域自适应。<br>
◆ 通过为输入查询增广几何耦合的辅助查询，构建多视角几何约束信号。<br>
◆ 采用自适应几何触发机制过滤不可靠预测，生成结构化的token级伪标签。<br>
◆ 仅使用测试数据，在几何感知的多目标损失下更新模型参数，无需3D标注。<br>
◆ 在Q-Spatial-ScanNet数据集上，Qwen3-VL-4B-Instruct准确率提升6.47%，SpatialRGPT-VILA-1.5-8B提升9.41%。<br>
◆ 实验表明该方法有效缓解分布偏移下的空间推理脆弱性，显著提升定量空间推理性能。</details></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.04741">Where to Look Matters: Learning Influential Views for VLM-based 3D Visual Grounding</a> · <a href="https://ivsground.github.io/">代码</a><details><summary>摘要</summary>本文针对零样本3D视觉定位中依赖启发式规则选择相机视角、忽视定位相关性的问题，提出IVSGround框架，学习面向VLM的影响力视角选择。<br>
◆ 用轻量级视角选择器替代固定启发式规则，训练其识别能为定位提供判别性证据的视角。<br>
◆ 通过推理VLM反馈并采用两阶段拒绝采样生成训练监督信号，解决视角选择器缺乏监督的问题。<br>
◆ 推理时，选择器为每个候选对象预测查询条件化的影响力视角，再由冻结的推理VLM通过对比式定位进行评估。<br>
◆ 在ScanRefer和NR3D数据集上，IVSGround持续优于现有零样本管线，验证了“看哪里”对3D视觉定位的关键作用。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-08">2026-08 · 9 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 9 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28762">Inter-3D VQA: A Roadside Multimodal Benchmark for 3D Spatiotemporally Grounded Visual Question Answering</a> · <a href="https://github.com/ASU-Suo-Lab/Inter-3D-VQA">代码</a><p>本文针对现有VQA基准多基于自车视角或2D路侧视频、难以评估真实距离与轨迹等3D时空推理的问题，提出路侧多模态基准Inter-3D VQA及配套基线与评估框架。<br>
◆ 构建了基于同步点云与多视角图像的大规模路口路侧多模态基准，含407K问答对。<br>
◆ 问答覆盖车道级位置、目标关系、运动模式及近碰撞导向的交互推理。<br>
◆ 提出MLLM基线Inter-Geo，融合目标级与场景级对齐的LiDAR表征。<br>
◆ 提出统一评估框架Inter-Metrics，从文本一致性、数值准确性和语义正确性三方面评价。<br>
◆ 实验表明Inter-Geo优于基于图像的VLM，在空间与时间定位推理任务上优势尤为明显。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28718">RoboPhys-3D: A Comprehensive Embodied World Model Evaluation via 3D Reconstruction</a><p>本文针对视频世界模型在具身智能中缺乏统一三维评估标准的问题，提出了RoboPhys-3D基准，核心贡献与创新点如下：<br>
该基准基于RoboTwin 2.0构建，包含50个操作任务、5000个回合和25000段多视角真值视频，覆盖四种评估场景。<br>
◆创新点一：将生成视频与真值视频通过同一三维重建管线处理，从而分离出重建误差与生成误差，实现真正的3D几何一致性评估。<br>
◆创新点二：提出50个互补指标，涵盖像素保真度、三维几何一致性、状态级理解和任务级完备性四个层次，评估维度全面系统。<br>
◆创新点三：引入层次化的Average Full Score综合得分和任务对齐的RoboPhyscore紧凑得分，其中RoboPhyscore与人类评价高度一致（Pearson r=0.9761，Spearman ρ=0.8962），验证了其有效性。<br>
实验发现Cosmos 3表现最佳（RoboPhyscore 0.6330），但状态和执行层面的指标揭示了感知和VLM评判无法捕捉的深层失败，证明三维落地、执行感知的评估对EWM能力衡量至关重要。</p></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2609.27890">RelCheck: Dual-Evidence Spatial Grounding for VLM Hallucination Correction</a><p>本文针对多模态大模型的关系幻觉（空间或交互关系描述错误）缺乏后处理纠正方法的问题，提出免训练的后处理纠正流程RelCheck，通过融合双关系证据增强对象级视觉定位。<br>
◆ 方法要点：引入RelTR学习到的场景图三元组与基于边界框几何的确定性空间谓词，共同作为双关系证据，并结合Woodpecker式对象声明层构成三层视觉知识库。<br>
◆ 由语言模型纠正器利用该知识库重写幻觉文本，实现免训练的事后纠正。<br>
◆ 在LLaVA v1 13B上，MME幻觉总分达630.0，优于Woodpecker式基线的585.0。<br>
◆ 位置子任务提升最大（+31.7分，accuracy+从0.367升至0.600）。<br>
◆ 四组消融实验证实两个关系层各自独立贡献（McNemar p=0.025），表明结构化关系证据能有效改善当前MLLM最薄弱的空间推理纠正能力。</p></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2603.08131">UniGround: Universal 3D Visual Grounding via Training-Free Scene Parsing</a><p>论文针对3D视觉定位中候选生成与视觉证据两方面的瓶颈，提出零样本框架UniGround，通过全局候选过滤与上下文精确接地实现免训练场景解析。<br>
◆ 全局候选过滤模块从3D拓扑结构和多视角语义线索构建拓扑一致、类别无关的候选，无需数据集训练的3D检测器、任务特定候选监督或预设框与类别先验。<br>
◆ 上下文精确接地模块联合推理全局空间上下文与候选中心视觉证据，并通过闭环一致性验证可靠识别目标，缓解证据瓶颈。<br>
◆ 在ScanRefer上达到46.1%/34.1%的Acc@0.25/0.5，在EmbodiedScan的ARKitScenes子集上达到28.7%的Acc@0.25。<br>
◆ 实验表明该方法无需数据集特定3D先验即具竞争力，可跨数据集泛化到未见室内场景，并对真实重建噪声和实际域偏移具有鲁棒性。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10981">ThinkAfford: Affordance-Centric Reasoning for Fine-Grained 3D Grounding in Cluttered Scenes</a><p>ThinkAfford针对杂乱3D场景中任务驱动功能区域定位易漏检目标交互区、粒度不当及关系指令下语言 grounding 混淆相似物体的问题，提出将高召回功能提案生成与指令驱动推理相解耦的方法。<br>
◆ 提出功能提案生成模块，利用可学习功能提示与多级视觉特征预测交互条件热图，无需解析物体或部件名称即可提取可变数量的细粒度提案。<br>
◆ 设计视觉提示功能推理模块，基于带标签的提案叠加图结合完整指令进行“先思考后回答”的结构化推理，输出提案标识符。<br>
◆ 采用组相对策略优化，利用从提升的3D重叠度得到的提案级奖励，将提案选择与最终3D定位对齐。<br>
◆ 在SceneFun3D验证集上取得10.69% AP50和25.46% AP25，优于同类3D开放词汇及基于视觉语言模型的2D到3D基线。<br>
◆ 模块级诊断显示APG在25% IoU下召回率达77.5%，GRPO训练的VPAR在APG覆盖查询上选择准确率达72.1%，高于监督微调的63.4%。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.10278">Chain of Spatial Thoughts: Modality-Agnostic Spatial Grounding for Vision Language Models</a><p>本文针对视觉语言模型在空间推理任务中依赖额外空间编码器导致推理成本高的问题，提出了Space Tokens框架，将场景级3D几何信息和物体空间属性蒸馏为连续潜空间令牌，使其能够直接融入思维链推理过程，无需推理时增加额外模块。该方法具有架构无关性，可灵活扩展至其他模态，并支持将学习到的空间表示显式解码以验证其几何信息的有效性。实验表明，该方法在VSI-Bench基准上使Qwen3-VL-8B提升4.3%，在物体尺寸和房间尺寸估计任务上达到最先进水平。<br>
◆ 提出Space Tokens框架，将3D几何与物体空间属性蒸馏为连续潜空间令牌，无须额外推理模块即可增强VLM空间推理能力。<br>
◆ 设计架构无关的统一令牌接口，可扩展至多模态，并支持显式解码以验证空间表示的几何意义。<br>
◆ 将连续空间令牌融入思维链推理过程，实现可解释且计算高效的几何推理集成方案。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2609.26071">StrataVLA: Hierarchical and Efficient 3D Geometric Grounding for Vision-Language-Action Models</a><p>针对现有VLA模型3D空间感知不足且几何信息仅注入输入或动作专家、视觉语言主干缺乏持续空间信息的问题，本文提出StrataVLA，一个即插即用的分层几何接地框架，通过冻结几何基础模型提取RGB观测的共享几何特征，并用稀疏的层特定几何适配器让主干选定深度的视觉表示通过交叉注意力检索相关几何证据。<br>
◆ 分层注入机制：在视觉语言主干的多个选定深度而非仅输入或动作端注入几何特征，使主干在整个网络中获得持续的任务相关空间信息访问。<br>
◆ 即插即用设计：几何基础模型保持冻结，通过轻量级Geometry Adapter与现有VLA架构解耦接入，无需额外深度或点云输入。<br>
◆ 高效推理优化：结合任务感知路由与LRU特征缓存，利用操作任务中的时间冗余减少几何模型重复调用。<br>
◆ 实验结果：在LIBERO、SimplerEnv及真实机器人操作上均稳定优于强VLA基线，LIBERO平均成功率达98.53%，同时将几何模型调用次数最多降低88%。<br>
◆ 总体贡献：确立了分层几何注入作为实现空间接地机器人控制的有效且高效路径。</p></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.01709">SpatialQuery: Benchmarking Geometry-Grounded Multi-Instance Spatial Reasoning in Vision-Language Models</a> · <a href="https://namhai1810.github.io/SpatialQuery/">代码</a><p>本文针对视觉语言模型在多实例同类别目标度量空间推理上的不可靠问题，提出免训练框架SpatialQuery与百万级基准SpatialQuery-1M，围绕最近实例距离查询展开研究。<br>
◆ 提出Scene Cubifying场景立方化方法，从单张RGB图像恢复实例级度量几何并转换为规范鸟瞰视图，以统一尺寸、类别编码的方块突出物体在地平面的相对位置。<br>
◆ 设计不确定性感知思维链提示，将几何推导出的逐实例不确定性注入VLM推理过程，无需任务特定微调或架构修改。<br>
◆ 构建SpatialQuery-1M基准，含来自200个室内场景的超一百万条纯RGB问答对，覆盖最近实例距离查询任务。<br>
◆ 实验显示SpatialQuery配合Qwen3-VL-8B取得Floor-MAE 0.259米、Unc-Acc@0.3米 90.5%、邻近判定准确率84.18%，优于微调空间专家模型、通用VLM及闭源前沿模型。</p></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.00518">GuideGround: VLM-guided Semantic Understanding and Viewpoint-aware Reasoning for 3D Visual Grounding</a><p>本文针对3D视觉定位中语义理解泛化性不足与多视角推理削弱视角特异性证据的问题，提出VLM引导的GuideGround框架，以互补而非替代任务专用定位模型的方式增强语义理解与视角推理。<br>
◆ 用VLM生成开放词汇的对象语义描述，替代原有的闭集对象分类辅助任务，提升细粒度语义理解与泛化能力。<br>
◆ 不再直接聚合多视角特征，而是保留每个视角的定位假设，并利用VLM在候选视角间显式验证假设，强化视角相关证据。<br>
◆ 在ReferIt3D基准上持续超越此前最先进方法，验证了框架的有效性。<br>
◆ 消融实验分别证实了所提语义理解策略与视角推理策略的有效性。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28762">Inter-3D VQA: A Roadside Multimodal Benchmark for 3D Spatiotemporally Grounded Visual Question Answering</a> · <a href="https://github.com/ASU-Suo-Lab/Inter-3D-VQA">代码</a><details><summary>摘要</summary>本文针对现有VQA基准多基于自车视角或2D路侧视频、难以评估真实距离与轨迹等3D时空推理的问题，提出路侧多模态基准Inter-3D VQA及配套基线与评估框架。<br>
◆ 构建了基于同步点云与多视角图像的大规模路口路侧多模态基准，含407K问答对。<br>
◆ 问答覆盖车道级位置、目标关系、运动模式及近碰撞导向的交互推理。<br>
◆ 提出MLLM基线Inter-Geo，融合目标级与场景级对齐的LiDAR表征。<br>
◆ 提出统一评估框架Inter-Metrics，从文本一致性、数值准确性和语义正确性三方面评价。<br>
◆ 实验表明Inter-Geo优于基于图像的VLM，在空间与时间定位推理任务上优势尤为明显。</details></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28718">RoboPhys-3D: A Comprehensive Embodied World Model Evaluation via 3D Reconstruction</a><details><summary>摘要</summary>本文针对视频世界模型在具身智能中缺乏统一三维评估标准的问题，提出了RoboPhys-3D基准，核心贡献与创新点如下：<br>
该基准基于RoboTwin 2.0构建，包含50个操作任务、5000个回合和25000段多视角真值视频，覆盖四种评估场景。<br>
◆创新点一：将生成视频与真值视频通过同一三维重建管线处理，从而分离出重建误差与生成误差，实现真正的3D几何一致性评估。<br>
◆创新点二：提出50个互补指标，涵盖像素保真度、三维几何一致性、状态级理解和任务级完备性四个层次，评估维度全面系统。<br>
◆创新点三：引入层次化的Average Full Score综合得分和任务对齐的RoboPhyscore紧凑得分，其中RoboPhyscore与人类评价高度一致（Pearson r=0.9761，Spearman ρ=0.8962），验证了其有效性。<br>
实验发现Cosmos 3表现最佳（RoboPhyscore 0.6330），但状态和执行层面的指标揭示了感知和VLM评判无法捕捉的深层失败，证明三维落地、执行感知的评估对EWM能力衡量至关重要。</details></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2609.27890">RelCheck: Dual-Evidence Spatial Grounding for VLM Hallucination Correction</a><details><summary>摘要</summary>本文针对多模态大模型的关系幻觉（空间或交互关系描述错误）缺乏后处理纠正方法的问题，提出免训练的后处理纠正流程RelCheck，通过融合双关系证据增强对象级视觉定位。<br>
◆ 方法要点：引入RelTR学习到的场景图三元组与基于边界框几何的确定性空间谓词，共同作为双关系证据，并结合Woodpecker式对象声明层构成三层视觉知识库。<br>
◆ 由语言模型纠正器利用该知识库重写幻觉文本，实现免训练的事后纠正。<br>
◆ 在LLaVA v1 13B上，MME幻觉总分达630.0，优于Woodpecker式基线的585.0。<br>
◆ 位置子任务提升最大（+31.7分，accuracy+从0.367升至0.600）。<br>
◆ 四组消融实验证实两个关系层各自独立贡献（McNemar p=0.025），表明结构化关系证据能有效改善当前MLLM最薄弱的空间推理纠正能力。</details></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2603.08131">UniGround: Universal 3D Visual Grounding via Training-Free Scene Parsing</a><details><summary>摘要</summary>论文针对3D视觉定位中候选生成与视觉证据两方面的瓶颈，提出零样本框架UniGround，通过全局候选过滤与上下文精确接地实现免训练场景解析。<br>
◆ 全局候选过滤模块从3D拓扑结构和多视角语义线索构建拓扑一致、类别无关的候选，无需数据集训练的3D检测器、任务特定候选监督或预设框与类别先验。<br>
◆ 上下文精确接地模块联合推理全局空间上下文与候选中心视觉证据，并通过闭环一致性验证可靠识别目标，缓解证据瓶颈。<br>
◆ 在ScanRefer上达到46.1%/34.1%的Acc@0.25/0.5，在EmbodiedScan的ARKitScenes子集上达到28.7%的Acc@0.25。<br>
◆ 实验表明该方法无需数据集特定3D先验即具竞争力，可跨数据集泛化到未见室内场景，并对真实重建噪声和实际域偏移具有鲁棒性。</details></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10981">ThinkAfford: Affordance-Centric Reasoning for Fine-Grained 3D Grounding in Cluttered Scenes</a><details><summary>摘要</summary>ThinkAfford针对杂乱3D场景中任务驱动功能区域定位易漏检目标交互区、粒度不当及关系指令下语言 grounding 混淆相似物体的问题，提出将高召回功能提案生成与指令驱动推理相解耦的方法。<br>
◆ 提出功能提案生成模块，利用可学习功能提示与多级视觉特征预测交互条件热图，无需解析物体或部件名称即可提取可变数量的细粒度提案。<br>
◆ 设计视觉提示功能推理模块，基于带标签的提案叠加图结合完整指令进行“先思考后回答”的结构化推理，输出提案标识符。<br>
◆ 采用组相对策略优化，利用从提升的3D重叠度得到的提案级奖励，将提案选择与最终3D定位对齐。<br>
◆ 在SceneFun3D验证集上取得10.69% AP50和25.46% AP25，优于同类3D开放词汇及基于视觉语言模型的2D到3D基线。<br>
◆ 模块级诊断显示APG在25% IoU下召回率达77.5%，GRPO训练的VPAR在APG覆盖查询上选择准确率达72.1%，高于监督微调的63.4%。</details></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.10278">Chain of Spatial Thoughts: Modality-Agnostic Spatial Grounding for Vision Language Models</a><details><summary>摘要</summary>本文针对视觉语言模型在空间推理任务中依赖额外空间编码器导致推理成本高的问题，提出了Space Tokens框架，将场景级3D几何信息和物体空间属性蒸馏为连续潜空间令牌，使其能够直接融入思维链推理过程，无需推理时增加额外模块。该方法具有架构无关性，可灵活扩展至其他模态，并支持将学习到的空间表示显式解码以验证其几何信息的有效性。实验表明，该方法在VSI-Bench基准上使Qwen3-VL-8B提升4.3%，在物体尺寸和房间尺寸估计任务上达到最先进水平。<br>
◆ 提出Space Tokens框架，将3D几何与物体空间属性蒸馏为连续潜空间令牌，无须额外推理模块即可增强VLM空间推理能力。<br>
◆ 设计架构无关的统一令牌接口，可扩展至多模态，并支持显式解码以验证空间表示的几何意义。<br>
◆ 将连续空间令牌融入思维链推理过程，实现可解释且计算高效的几何推理集成方案。</details></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2609.26071">StrataVLA: Hierarchical and Efficient 3D Geometric Grounding for Vision-Language-Action Models</a><details><summary>摘要</summary>针对现有VLA模型3D空间感知不足且几何信息仅注入输入或动作专家、视觉语言主干缺乏持续空间信息的问题，本文提出StrataVLA，一个即插即用的分层几何接地框架，通过冻结几何基础模型提取RGB观测的共享几何特征，并用稀疏的层特定几何适配器让主干选定深度的视觉表示通过交叉注意力检索相关几何证据。<br>
◆ 分层注入机制：在视觉语言主干的多个选定深度而非仅输入或动作端注入几何特征，使主干在整个网络中获得持续的任务相关空间信息访问。<br>
◆ 即插即用设计：几何基础模型保持冻结，通过轻量级Geometry Adapter与现有VLA架构解耦接入，无需额外深度或点云输入。<br>
◆ 高效推理优化：结合任务感知路由与LRU特征缓存，利用操作任务中的时间冗余减少几何模型重复调用。<br>
◆ 实验结果：在LIBERO、SimplerEnv及真实机器人操作上均稳定优于强VLA基线，LIBERO平均成功率达98.53%，同时将几何模型调用次数最多降低88%。<br>
◆ 总体贡献：确立了分层几何注入作为实现空间接地机器人控制的有效且高效路径。</details></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.01709">SpatialQuery: Benchmarking Geometry-Grounded Multi-Instance Spatial Reasoning in Vision-Language Models</a> · <a href="https://namhai1810.github.io/SpatialQuery/">代码</a><details><summary>摘要</summary>本文针对视觉语言模型在多实例同类别目标度量空间推理上的不可靠问题，提出免训练框架SpatialQuery与百万级基准SpatialQuery-1M，围绕最近实例距离查询展开研究。<br>
◆ 提出Scene Cubifying场景立方化方法，从单张RGB图像恢复实例级度量几何并转换为规范鸟瞰视图，以统一尺寸、类别编码的方块突出物体在地平面的相对位置。<br>
◆ 设计不确定性感知思维链提示，将几何推导出的逐实例不确定性注入VLM推理过程，无需任务特定微调或架构修改。<br>
◆ 构建SpatialQuery-1M基准，含来自200个室内场景的超一百万条纯RGB问答对，覆盖最近实例距离查询任务。<br>
◆ 实验显示SpatialQuery配合Qwen3-VL-8B取得Floor-MAE 0.259米、Unc-Acc@0.3米 90.5%、邻近判定准确率84.18%，优于微调空间专家模型、通用VLM及闭源前沿模型。</details></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.00518">GuideGround: VLM-guided Semantic Understanding and Viewpoint-aware Reasoning for 3D Visual Grounding</a><details><summary>摘要</summary>本文针对3D视觉定位中语义理解泛化性不足与多视角推理削弱视角特异性证据的问题，提出VLM引导的GuideGround框架，以互补而非替代任务专用定位模型的方式增强语义理解与视角推理。<br>
◆ 用VLM生成开放词汇的对象语义描述，替代原有的闭集对象分类辅助任务，提升细粒度语义理解与泛化能力。<br>
◆ 不再直接聚合多视角特征，而是保留每个视角的定位假设，并利用VLM在候选视角间显式验证假设，强化视角相关证据。<br>
◆ 在ReferIt3D基准上持续超越此前最先进方法，验证了框架的有效性。<br>
◆ 消融实验分别证实了所提语义理解策略与视角推理策略的有效性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-07">2026-07 · 11 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 11 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2505.18819">Parameter-Efficient CLIP Adaptation for 3D Understanding via Unified Tokenization</a><p>本文针对CLIP预训练于规则2D图像块、难以直接用于无序稀疏不规则点云的问题，提出参数高效的UTok3D框架，通过可被冻结CLIP视觉编码器解读的尺度归一化3D分词器实现3D理解。<br>
◆ 提出UTok3D分词器，估计输入自适应几何尺度，统一校准稀疏体素化、坐标归一化、token中心计算与3D位置编码，并用Hilbert排序序列化token。<br>
◆ 共享几何约定使跨度量尺度差异巨大的点云（物体形状、室内场景、户外LiDAR）联合训练成为可能。<br>
◆ 分词器无需3D标注，通过多视图图像基础模型特征的自监督跨模态蒸馏训练，结合局部超点对齐与Sinkhorn排序对比蒸馏。<br>
◆ 在ShapeNetPart、ScanNetV2、S3DIS、SemanticKITTI和nuScenes上验证，冻结CLIP视觉骨干可有效复用于无标注3D分割。</p></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21595">3D-Aware VLMs with Implicit and Explicit Geometries</a> · <a href="https://github.com/Vegetebird/VLM-IE3D">代码</a><p>本文针对现有视觉语言模型仅依赖二维视觉输入、难以完成精细空间理解与推理的3D任务这一问题，提出统一框架VLM-IE3D，从RGB视频中同时学习隐式和显式3D几何以增强模型的3D空间感知能力。<br>
◆ 提出隐式几何令牌IGT，从输入视频中捕捉高层次的几何先验信息。<br>
◆ 提出互补的显式几何令牌EGT，从重建的3D属性中编码精细的几何结构。<br>
◆ 设计3D感知适配器，将两类几何表示与2D视觉线索有效融合。<br>
◆ 该设计仅需RGB输入即可注入强3D归纳偏置，无需额外3D输入。<br>
◆ 实验表明其在3D视频检测、3D视觉定位、3D密集描述和空间推理等任务上均取得优越且一致的性能。</p></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2605.22819">Cambrian-P: Pose-Grounded Video Understanding</a><p>论文针对视频多模态大模型将帧视为孤立2D快照、缺乏跨帧共享空间坐标的问题，提出以相机位姿作为轻量监督信号，构建了带逐帧可学习相机token和位姿回归头的视频MLLM模型Cambrian-P。<br>
◆ 方法上为每帧引入可学习的相机token，并配合位姿回归头，使模型能显式编码各视角的位置与朝向，形成跨帧统一的空间坐标系。<br>
◆ 设计专门的采样方案，将位姿监督与帧采样结合，提升模型对视频空间结构的感知能力。<br>
◆ 在VSI-Bench等空间推理基准上取得4.5-6.5%的显著提升，并在另外八个空间与通用视频QA基准上展现良好泛化性。<br>
◆ 作为副产品，在ScanNet流式位姿估计任务上达到当前最优水平。<br>
◆ 使用野外视频的伪标注位姿训练还能进一步提升通用视频QA表现，说明位姿信号的价值超出空间推理本身，是视频模型理解物理世界的基础信号。</p></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2604.01848">Semantic Richness or Geometric Reasoning? The Fragility of VLM&#x27;s Visual Invariance</a><p>本文研究当前视觉语言模型在基本几何变换下的视觉不变性脆弱问题，通过对符号草图、自然照片和抽象艺术等多领域进行系统评估来揭示其空间推理缺陷。<br>
◆ 方法上覆盖旋转、缩放和恒等变换等基础几何操作，测试模型在变换后识别物体身份的能力。<br>
◆ 实验发现模型在语义内容稀疏时性能急剧下降，表明语义理解与空间推理之间存在系统性鸿沟。<br>
◆ 该缺陷跨架构、模型容量和提示策略普遍存在，说明问题具有根本性而非个别配置所致。<br>
◆ 核心创新在于揭示VLM缺乏鲁棒的空间不变性与等变性，强调未来多模态系统需加强几何基础。</p></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14997">AeroAct: Action-Centered World-Action Models for Language-Conditioned Quadrotor Flight</a><p>本文针对语言条件四旋翼飞行中离散动作或瞬时速度指令难以刻画动作对观测影响的问题，提出以动作为中心的世界-动作模型AeroAct，将预训练视频扩散Transformer适配为从第一视角视觉历史、本体感知和语言预测局部轨迹-动作块。<br>
◆ 训练时用未来第一视角帧作为稠密后果监督，部署时直接解码动作而无需生成未来视频，这是首个在真实空中飞行中实例化并验证的WAM。<br>
◆ 构建基于DiffAero并结合Isaac Lab与3D高斯泼溅渲染器的数据流水线，获得视觉、状态、语言与动力学可行动作对齐的数据。<br>
◆ 提出低成本手持采集设备，将相机观测与运动估计耦合以重建类飞行的第一视角轨迹。<br>
◆ 提出自引导过程，提升重叠轨迹块之间的时间一致性。<br>
◆ 闭环仿真与真实实验表明，时间视觉上下文可改善目标跟踪与物体搜索性能，且基于WAM的策略能在实体四旋翼上执行。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.12477">Self in Space: Benchmarking Self-Awareness and Spatial Cognition in UAV Embodied Intelligence</a><p>本文针对现有无人机具身智能评测偏重环境中心空间理解、忽视智能体自我表征的问题，提出统一“自我在空间中”框架的基准SIS-Bench及运动感知表征方法。<br>
◆ 构建SIS-Bench基准，围绕空间与自我两个互补维度，按感知、记忆、推理三级层次组织评测。<br>
◆ 基于1646段真实无人机视频，经任务条件化流程与专家验证生成4856组问答对，覆盖13项任务。<br>
◆ 评测发现当前多模态大模型在动态与智能体中心过程建模上存在根本局限，空间认知与自我意识明显失衡，且随认知层级升高性能逐步下降。<br>
◆ 提出融合光流与视觉特征的运动感知表征，显式建模智能体自身动态。<br>
◆ 实验表明建模智能体运动可一致提升感知与记忆表现，兼顾空间认知和自我意识，并可泛化至下游无人机决策任务。</p></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2603.04277">VehAnchor: Metadata-Free Metric Scale Recovery from Vehicle Cues in Aerial Imagery</a><p>本文针对无人机在无GPS或通信受限环境下丢失相机元数据、无法恢复场景绝对度量尺度，以及现有视觉语言模型存在严重空间尺度幻觉的问题，提出VehAnchor——一种轻量、确定性的几何感知技能工具。<br>
◆ 方法核心是利用航拍图像中普遍存在的小型车辆作为环境锚点，通过有向边界框检测车辆，并用核密度估计稳健估计其模态像素长度。<br>
◆ 借助预先标定的参考车辆长度，将车辆像素长度转换为地面采样距离（GSD），实现无需元数据的度量尺度恢复。<br>
◆ 工具同时输出GSD估计值和综合置信度分数，使调用它的智能体能够自主判断是否信任该测量结果或回退到其他策略。<br>
◆ 在DOTA v1.5基准的306张图像上，VehAnchor取得6.87%的中位GSD误差。<br>
◆ 与SAM分割结合用于下游面积测量时，在100项基准上中位误差为19.7%，类别依赖性降低2.6倍，灾难性失败比最佳VLM基线少4倍。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2604.22851">EgoDyn-Bench: Evaluating Ego-Motion Understanding in Vision-Centric Foundation Models for Autonomous Driving</a> · <a href="https://tum-avs.github.io/EgoDyn-Bench-Website/">代码</a><p>本文针对视觉中心基础模型在自动驾驶中对自车运动物理逻辑理解不足的问题，提出EgoDyn-Bench诊断基准，通过确定性 oracle 将连续车辆运动学映射为离散运动概念，以分离模型的物理推理与视觉感知能力。<br>
◆ 构建了大规模评测基准，覆盖20余个模型，包括闭源多模态大模型、多尺度开源视觉语言模型及专用视觉语言动作模型。<br>
◆ 实验揭示显著的“感知瓶颈”：模型虽具备物理概念逻辑，却难以将其与视觉观测准确对齐，表现常低于经典非学习几何基线。<br>
◆ 该失败在不同模型规模和领域专用训练下普遍存在，表明当前架构在视觉感知与物理推理耦合上存在结构性缺陷。<br>
◆ 提供显式轨迹编码可显著恢复各模型的物理一致性，揭示视觉与语言的功能解耦：自车运动逻辑几乎完全来自语言模态，视觉观测贡献的时间信号可忽略。<br>
◆ 该工作提供了标准化诊断框架，并为实现物理对齐的具身智能指明了可行路径。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2512.23020">OpenGround: Planning-based Online Perception for Open-World 3D Visual Grounding</a> · <a href="https://why-102.github.io/openground.io/">代码</a><p>本文针对现有3D视觉定位方法泛化性差、零样本方法依赖预定义对象查找表且难以处理未定义目标和复杂查询的问题，提出了OpenGround——一种兼容近期零样本方法的开放世界3D视觉定位零样本框架。<br>
◆ 核心创新一：提出任务链规划（Task-Chain Planning），将查询分解为从上下文到目标的子目标计划，实现渐进式定位。<br>
◆ 核心创新二：提出上下文引导感知（Context-Guided Perception），在任务链上下文引导下在线感知新物体，突破预定义查找表限制。<br>
◆ 构建了新数据集OpenTarget，包含7000余个物体-描述对，用于模拟开放世界评估场景。<br>
◆ 实验表明OpenGround在Nr3D上取得有竞争力的性能，在ScanRefer上达到最先进水平。<br>
◆ 在OpenTarget上实现了17.6%的显著提升，验证了其在开放世界场景下的有效性。</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2601.22054">MetricAnything: Scaling Metric Depth Pretraining with Noisy Heterogeneous Sources</a> · <a href="http://metric-anything.github.io/metric-anything-io/">代码</a><p>针对异构传感器噪声、相机偏差和跨源3D数据度量模糊导致度量深度估计难以规模化的问题，论文提出MetricAnything，一个无需手工提示、相机特定建模或任务专用架构的可扩展预训练框架，从噪声多样的3D源中学习度量深度。<br>
◆ 核心创新是稀疏度量提示：通过随机掩码深度图构建通用接口，将空间推理与传感器和相机偏差解耦。<br>
◆ 使用约2000万图像-深度对，覆盖重建、采集和渲染的3D数据及1万种相机型号，首次在度量深度方向展示出清晰的规模化趋势。<br>
◆ 预训练模型在深度补全、超分辨率和雷达-相机融合等提示驱动任务上表现优异，蒸馏出的无提示学生模型在单目深度估计、相机内参恢复、单/多视图度量3D重建和VLA规划上达到最先进水平。<br>
◆ 将预训练ViT作为视觉编码器可显著提升多模态大语言模型的空间智能能力，表明度量深度估计能受益于驱动现代基础模型的规模化规律。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2512.20907">PanoGrounder: Bridging 2D and 3D with Panoramic Scene Representations for VLM-based 3D Visual Grounding</a><p>针对传统3D视觉定位模型泛化性差、3D视觉语言数据稀缺的问题，本文提出PanoGrounder框架，将多模态全景场景表示与预训练2D视觉语言模型相结合以实现可泛化的3D视觉定位。<br>
◆ 方法核心是用全景渲染图作为2D与3D之间的中间表示，并融合3D语义与几何特征，使其既可直接输入VLM又因360度视野保留长距离物体间关系。<br>
◆ 设计了紧凑视角集合选择、逐视角文本查询定位、以及将各视角预测通过提升融合为单一3D边界框的三阶段流程。<br>
◆ 在ScanRefer和Nr3D上取得最先进结果，并能泛化到未见过的3D数据集和文本改写。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2505.18819">Parameter-Efficient CLIP Adaptation for 3D Understanding via Unified Tokenization</a><details><summary>摘要</summary>本文针对CLIP预训练于规则2D图像块、难以直接用于无序稀疏不规则点云的问题，提出参数高效的UTok3D框架，通过可被冻结CLIP视觉编码器解读的尺度归一化3D分词器实现3D理解。<br>
◆ 提出UTok3D分词器，估计输入自适应几何尺度，统一校准稀疏体素化、坐标归一化、token中心计算与3D位置编码，并用Hilbert排序序列化token。<br>
◆ 共享几何约定使跨度量尺度差异巨大的点云（物体形状、室内场景、户外LiDAR）联合训练成为可能。<br>
◆ 分词器无需3D标注，通过多视图图像基础模型特征的自监督跨模态蒸馏训练，结合局部超点对齐与Sinkhorn排序对比蒸馏。<br>
◆ 在ShapeNetPart、ScanNetV2、S3DIS、SemanticKITTI和nuScenes上验证，冻结CLIP视觉骨干可有效复用于无标注3D分割。</details></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21595">3D-Aware VLMs with Implicit and Explicit Geometries</a> · <a href="https://github.com/Vegetebird/VLM-IE3D">代码</a><details><summary>摘要</summary>本文针对现有视觉语言模型仅依赖二维视觉输入、难以完成精细空间理解与推理的3D任务这一问题，提出统一框架VLM-IE3D，从RGB视频中同时学习隐式和显式3D几何以增强模型的3D空间感知能力。<br>
◆ 提出隐式几何令牌IGT，从输入视频中捕捉高层次的几何先验信息。<br>
◆ 提出互补的显式几何令牌EGT，从重建的3D属性中编码精细的几何结构。<br>
◆ 设计3D感知适配器，将两类几何表示与2D视觉线索有效融合。<br>
◆ 该设计仅需RGB输入即可注入强3D归纳偏置，无需额外3D输入。<br>
◆ 实验表明其在3D视频检测、3D视觉定位、3D密集描述和空间推理等任务上均取得优越且一致的性能。</details></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2605.22819">Cambrian-P: Pose-Grounded Video Understanding</a><details><summary>摘要</summary>论文针对视频多模态大模型将帧视为孤立2D快照、缺乏跨帧共享空间坐标的问题，提出以相机位姿作为轻量监督信号，构建了带逐帧可学习相机token和位姿回归头的视频MLLM模型Cambrian-P。<br>
◆ 方法上为每帧引入可学习的相机token，并配合位姿回归头，使模型能显式编码各视角的位置与朝向，形成跨帧统一的空间坐标系。<br>
◆ 设计专门的采样方案，将位姿监督与帧采样结合，提升模型对视频空间结构的感知能力。<br>
◆ 在VSI-Bench等空间推理基准上取得4.5-6.5%的显著提升，并在另外八个空间与通用视频QA基准上展现良好泛化性。<br>
◆ 作为副产品，在ScanNet流式位姿估计任务上达到当前最优水平。<br>
◆ 使用野外视频的伪标注位姿训练还能进一步提升通用视频QA表现，说明位姿信号的价值超出空间推理本身，是视频模型理解物理世界的基础信号。</details></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2604.01848">Semantic Richness or Geometric Reasoning? The Fragility of VLM&#x27;s Visual Invariance</a><details><summary>摘要</summary>本文研究当前视觉语言模型在基本几何变换下的视觉不变性脆弱问题，通过对符号草图、自然照片和抽象艺术等多领域进行系统评估来揭示其空间推理缺陷。<br>
◆ 方法上覆盖旋转、缩放和恒等变换等基础几何操作，测试模型在变换后识别物体身份的能力。<br>
◆ 实验发现模型在语义内容稀疏时性能急剧下降，表明语义理解与空间推理之间存在系统性鸿沟。<br>
◆ 该缺陷跨架构、模型容量和提示策略普遍存在，说明问题具有根本性而非个别配置所致。<br>
◆ 核心创新在于揭示VLM缺乏鲁棒的空间不变性与等变性，强调未来多模态系统需加强几何基础。</details></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14997">AeroAct: Action-Centered World-Action Models for Language-Conditioned Quadrotor Flight</a><details><summary>摘要</summary>本文针对语言条件四旋翼飞行中离散动作或瞬时速度指令难以刻画动作对观测影响的问题，提出以动作为中心的世界-动作模型AeroAct，将预训练视频扩散Transformer适配为从第一视角视觉历史、本体感知和语言预测局部轨迹-动作块。<br>
◆ 训练时用未来第一视角帧作为稠密后果监督，部署时直接解码动作而无需生成未来视频，这是首个在真实空中飞行中实例化并验证的WAM。<br>
◆ 构建基于DiffAero并结合Isaac Lab与3D高斯泼溅渲染器的数据流水线，获得视觉、状态、语言与动力学可行动作对齐的数据。<br>
◆ 提出低成本手持采集设备，将相机观测与运动估计耦合以重建类飞行的第一视角轨迹。<br>
◆ 提出自引导过程，提升重叠轨迹块之间的时间一致性。<br>
◆ 闭环仿真与真实实验表明，时间视觉上下文可改善目标跟踪与物体搜索性能，且基于WAM的策略能在实体四旋翼上执行。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.12477">Self in Space: Benchmarking Self-Awareness and Spatial Cognition in UAV Embodied Intelligence</a><details><summary>摘要</summary>本文针对现有无人机具身智能评测偏重环境中心空间理解、忽视智能体自我表征的问题，提出统一“自我在空间中”框架的基准SIS-Bench及运动感知表征方法。<br>
◆ 构建SIS-Bench基准，围绕空间与自我两个互补维度，按感知、记忆、推理三级层次组织评测。<br>
◆ 基于1646段真实无人机视频，经任务条件化流程与专家验证生成4856组问答对，覆盖13项任务。<br>
◆ 评测发现当前多模态大模型在动态与智能体中心过程建模上存在根本局限，空间认知与自我意识明显失衡，且随认知层级升高性能逐步下降。<br>
◆ 提出融合光流与视觉特征的运动感知表征，显式建模智能体自身动态。<br>
◆ 实验表明建模智能体运动可一致提升感知与记忆表现，兼顾空间认知和自我意识，并可泛化至下游无人机决策任务。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2603.04277">VehAnchor: Metadata-Free Metric Scale Recovery from Vehicle Cues in Aerial Imagery</a><details><summary>摘要</summary>本文针对无人机在无GPS或通信受限环境下丢失相机元数据、无法恢复场景绝对度量尺度，以及现有视觉语言模型存在严重空间尺度幻觉的问题，提出VehAnchor——一种轻量、确定性的几何感知技能工具。<br>
◆ 方法核心是利用航拍图像中普遍存在的小型车辆作为环境锚点，通过有向边界框检测车辆，并用核密度估计稳健估计其模态像素长度。<br>
◆ 借助预先标定的参考车辆长度，将车辆像素长度转换为地面采样距离（GSD），实现无需元数据的度量尺度恢复。<br>
◆ 工具同时输出GSD估计值和综合置信度分数，使调用它的智能体能够自主判断是否信任该测量结果或回退到其他策略。<br>
◆ 在DOTA v1.5基准的306张图像上，VehAnchor取得6.87%的中位GSD误差。<br>
◆ 与SAM分割结合用于下游面积测量时，在100项基准上中位误差为19.7%，类别依赖性降低2.6倍，灾难性失败比最佳VLM基线少4倍。</details></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2604.22851">EgoDyn-Bench: Evaluating Ego-Motion Understanding in Vision-Centric Foundation Models for Autonomous Driving</a> · <a href="https://tum-avs.github.io/EgoDyn-Bench-Website/">代码</a><details><summary>摘要</summary>本文针对视觉中心基础模型在自动驾驶中对自车运动物理逻辑理解不足的问题，提出EgoDyn-Bench诊断基准，通过确定性 oracle 将连续车辆运动学映射为离散运动概念，以分离模型的物理推理与视觉感知能力。<br>
◆ 构建了大规模评测基准，覆盖20余个模型，包括闭源多模态大模型、多尺度开源视觉语言模型及专用视觉语言动作模型。<br>
◆ 实验揭示显著的“感知瓶颈”：模型虽具备物理概念逻辑，却难以将其与视觉观测准确对齐，表现常低于经典非学习几何基线。<br>
◆ 该失败在不同模型规模和领域专用训练下普遍存在，表明当前架构在视觉感知与物理推理耦合上存在结构性缺陷。<br>
◆ 提供显式轨迹编码可显著恢复各模型的物理一致性，揭示视觉与语言的功能解耦：自车运动逻辑几乎完全来自语言模态，视觉观测贡献的时间信号可忽略。<br>
◆ 该工作提供了标准化诊断框架，并为实现物理对齐的具身智能指明了可行路径。</details></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2512.23020">OpenGround: Planning-based Online Perception for Open-World 3D Visual Grounding</a> · <a href="https://why-102.github.io/openground.io/">代码</a><details><summary>摘要</summary>本文针对现有3D视觉定位方法泛化性差、零样本方法依赖预定义对象查找表且难以处理未定义目标和复杂查询的问题，提出了OpenGround——一种兼容近期零样本方法的开放世界3D视觉定位零样本框架。<br>
◆ 核心创新一：提出任务链规划（Task-Chain Planning），将查询分解为从上下文到目标的子目标计划，实现渐进式定位。<br>
◆ 核心创新二：提出上下文引导感知（Context-Guided Perception），在任务链上下文引导下在线感知新物体，突破预定义查找表限制。<br>
◆ 构建了新数据集OpenTarget，包含7000余个物体-描述对，用于模拟开放世界评估场景。<br>
◆ 实验表明OpenGround在Nr3D上取得有竞争力的性能，在ScanRefer上达到最先进水平。<br>
◆ 在OpenTarget上实现了17.6%的显著提升，验证了其在开放世界场景下的有效性。</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2601.22054">MetricAnything: Scaling Metric Depth Pretraining with Noisy Heterogeneous Sources</a> · <a href="http://metric-anything.github.io/metric-anything-io/">代码</a><details><summary>摘要</summary>针对异构传感器噪声、相机偏差和跨源3D数据度量模糊导致度量深度估计难以规模化的问题，论文提出MetricAnything，一个无需手工提示、相机特定建模或任务专用架构的可扩展预训练框架，从噪声多样的3D源中学习度量深度。<br>
◆ 核心创新是稀疏度量提示：通过随机掩码深度图构建通用接口，将空间推理与传感器和相机偏差解耦。<br>
◆ 使用约2000万图像-深度对，覆盖重建、采集和渲染的3D数据及1万种相机型号，首次在度量深度方向展示出清晰的规模化趋势。<br>
◆ 预训练模型在深度补全、超分辨率和雷达-相机融合等提示驱动任务上表现优异，蒸馏出的无提示学生模型在单目深度估计、相机内参恢复、单/多视图度量3D重建和VLA规划上达到最先进水平。<br>
◆ 将预训练ViT作为视觉编码器可显著提升多模态大语言模型的空间智能能力，表明度量深度估计能受益于驱动现代基础模型的规模化规律。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2512.20907">PanoGrounder: Bridging 2D and 3D with Panoramic Scene Representations for VLM-based 3D Visual Grounding</a><details><summary>摘要</summary>针对传统3D视觉定位模型泛化性差、3D视觉语言数据稀缺的问题，本文提出PanoGrounder框架，将多模态全景场景表示与预训练2D视觉语言模型相结合以实现可泛化的3D视觉定位。<br>
◆ 方法核心是用全景渲染图作为2D与3D之间的中间表示，并融合3D语义与几何特征，使其既可直接输入VLM又因360度视野保留长距离物体间关系。<br>
◆ 设计了紧凑视角集合选择、逐视角文本查询定位、以及将各视角预测通过提升融合为单一3D边界框的三阶段流程。<br>
◆ 在ScanRefer和Nr3D上取得最先进结果，并能泛化到未见过的3D数据集和文本改写。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 4 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 4 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20946">Scaling Diverse Language Generation for 3D Visual Grounding</a><p>针对3D视觉定位中描述多样性不足、现有方法在约束类型和语言使用上缺乏多样性的问题，本文提出ViGiL3D++，一种可扩展且场景无关的方法，通过结合场景图中的约束采样与LLM语言生成来生成多样的视觉定位查询。<br>
◆ 方法核心是将场景图约束采样与大语言模型语言生成相结合，实现可扩展、场景无关的多样化查询生成。<br>
◆ 相比现有规模化数据集，ViGiL3D++在约束类型和语言使用上展现出更高的多样性。<br>
◆ 在多个3DVG基准上提升了模型性能，验证了该方法对泛化能力的促进作用。<br>
◆ 同时揭示了当前视觉语言模型在3D视觉定位任务中的显著局限性。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.05833">Learning Geometric Representations from Videos for Spatial Intelligent Multimodal Large Language Models</a><p>针对多模态大语言模型缺乏内在三维空间感知、难以在视频帧间保持几何与空间一致性的问题，论文提出GeoVR框架，仅利用纯二维视频序列学习几何表征，通过重构MLLM内部的语义潜空间来激发空间智能。<br>
◆ 方法核心是重塑MLLM内部表征，而非进行表层特征混合，通过从预训练三维基础模型蒸馏几何知识实现。<br>
◆ 设计了由四个互补几何目标驱动的多目标学习策略：估计帧间相机位姿以编码视角动态变化。<br>
◆ 回归稠密深度图以锚定物理距离，并预测度量尺度因子以实现真实世界标定。<br>
◆ 蒸馏多尺度三维特征，以对齐模型的中间特征空间。<br>
◆ 在空间推理基准上的大量实验表明GeoVR达到最先进性能，为赋予基础模型空间智能建立了新范式。</p></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.17539">Reinforcing Dual-Path Reasoning in Spatial Vision Language Models</a><p>论文针对空间视觉语言模型在多步空间推理上的不足，提出SR-REAL统一框架，通过强化学习为模型配备语言推理与检测后推理两条互补路径。<br>
◆ 设计两条推理路径：纯语言逐步演绎的LOR，以及先通过区域token检测三维几何线索（中心或包围框）再做显式几何推断的DTR。<br>
◆ 采用两阶段训练：先以冷启动监督微调构建两条路径的思维链监督并打通区域到三维接口，再用准确率与格式奖励进行强化学习优化，DTR额外加入离散中心检测奖励精化几何对齐。<br>
◆ 单一RL训练模型可同时支持两条路径，DTR在区域感知任务上凭精确定位表现突出，LOR提升通用空间推理能力。<br>
◆ 联合训练两条路径可产生相互促进，高质量混合冷启动数据对稳定RL优化至关重要。<br>
◆ 模型无需逐任务调参即可跨数据集与领域泛化，验证了LOR与DTR之间的正向迁移。</p></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2603.04976">3D-RFT: Reinforcement Fine-Tuning for Video-based 3D Scene Understanding</a><p>本文针对视频级3D场景理解中监督微调训练目标与评测指标错位的问题，提出3D-RFT框架，首次将可验证奖励强化学习扩展至视频3D感知与推理。<br>
◆ 方法上先用SFT激活3D感知多模态大模型，再以GRPO进行强化微调，并设计直接源自3D IoU和F1-Score等评测指标的任务专属可验证奖励函数，使优化目标与任务性能直接对齐。<br>
◆ 实验表明3D-RFT-4B在多种视频3D场景理解任务上达到最先进性能。<br>
◆ 该4B模型在3D视频检测、3D视觉定位和空间推理基准上显著超越更大模型如VG LLM-8B。<br>
◆ 论文还揭示了该方法鲁棒有效等良好性质，并给出训练策略与数据影响的实用洞见。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20946">Scaling Diverse Language Generation for 3D Visual Grounding</a><details><summary>摘要</summary>针对3D视觉定位中描述多样性不足、现有方法在约束类型和语言使用上缺乏多样性的问题，本文提出ViGiL3D++，一种可扩展且场景无关的方法，通过结合场景图中的约束采样与LLM语言生成来生成多样的视觉定位查询。<br>
◆ 方法核心是将场景图约束采样与大语言模型语言生成相结合，实现可扩展、场景无关的多样化查询生成。<br>
◆ 相比现有规模化数据集，ViGiL3D++在约束类型和语言使用上展现出更高的多样性。<br>
◆ 在多个3DVG基准上提升了模型性能，验证了该方法对泛化能力的促进作用。<br>
◆ 同时揭示了当前视觉语言模型在3D视觉定位任务中的显著局限性。</details></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.05833">Learning Geometric Representations from Videos for Spatial Intelligent Multimodal Large Language Models</a><details><summary>摘要</summary>针对多模态大语言模型缺乏内在三维空间感知、难以在视频帧间保持几何与空间一致性的问题，论文提出GeoVR框架，仅利用纯二维视频序列学习几何表征，通过重构MLLM内部的语义潜空间来激发空间智能。<br>
◆ 方法核心是重塑MLLM内部表征，而非进行表层特征混合，通过从预训练三维基础模型蒸馏几何知识实现。<br>
◆ 设计了由四个互补几何目标驱动的多目标学习策略：估计帧间相机位姿以编码视角动态变化。<br>
◆ 回归稠密深度图以锚定物理距离，并预测度量尺度因子以实现真实世界标定。<br>
◆ 蒸馏多尺度三维特征，以对齐模型的中间特征空间。<br>
◆ 在空间推理基准上的大量实验表明GeoVR达到最先进性能，为赋予基础模型空间智能建立了新范式。</details></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.17539">Reinforcing Dual-Path Reasoning in Spatial Vision Language Models</a><details><summary>摘要</summary>论文针对空间视觉语言模型在多步空间推理上的不足，提出SR-REAL统一框架，通过强化学习为模型配备语言推理与检测后推理两条互补路径。<br>
◆ 设计两条推理路径：纯语言逐步演绎的LOR，以及先通过区域token检测三维几何线索（中心或包围框）再做显式几何推断的DTR。<br>
◆ 采用两阶段训练：先以冷启动监督微调构建两条路径的思维链监督并打通区域到三维接口，再用准确率与格式奖励进行强化学习优化，DTR额外加入离散中心检测奖励精化几何对齐。<br>
◆ 单一RL训练模型可同时支持两条路径，DTR在区域感知任务上凭精确定位表现突出，LOR提升通用空间推理能力。<br>
◆ 联合训练两条路径可产生相互促进，高质量混合冷启动数据对稳定RL优化至关重要。<br>
◆ 模型无需逐任务调参即可跨数据集与领域泛化，验证了LOR与DTR之间的正向迁移。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2603.04976">3D-RFT: Reinforcement Fine-Tuning for Video-based 3D Scene Understanding</a><details><summary>摘要</summary>本文针对视频级3D场景理解中监督微调训练目标与评测指标错位的问题，提出3D-RFT框架，首次将可验证奖励强化学习扩展至视频3D感知与推理。<br>
◆ 方法上先用SFT激活3D感知多模态大模型，再以GRPO进行强化微调，并设计直接源自3D IoU和F1-Score等评测指标的任务专属可验证奖励函数，使优化目标与任务性能直接对齐。<br>
◆ 实验表明3D-RFT-4B在多种视频3D场景理解任务上达到最先进性能。<br>
◆ 该4B模型在3D视频检测、3D视觉定位和空间推理基准上显著超越更大模型如VG LLM-8B。<br>
◆ 论文还揭示了该方法鲁棒有效等良好性质，并给出训练策略与数据影响的实用洞见。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-05">2026-05 · 12 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 12 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30307">Grounded 3D-Aware Spatial Vision-Language Modeling</a><p>论文针对空间理解中视觉语言模型缺乏显式视觉证据支撑的问题，提出GR3D统一框架，集成显式2D定位、隐式2D定位和单目3D定位三种互补的定位能力。<br>
◆ 提出隐式定位机制，在生成过程中识别实体提及并插入对应区域token，使模型在产出空间思维链时能即时引用视觉证据。<br>
◆ 设计区域提示的单目3D定位方法，从已定位区域查询预测相机视角下的3D边界框，并结合内参感知归一化和密集几何监督。<br>
◆ 三种定位能力协同将复杂空间理解问题分解为“先定位的2D感知、再3D推理”，形成有效的归纳偏置。<br>
◆ 在有定位和无定位的空间基准测试上均取得一致提升，证明定位不仅服务于定位任务本身，还能普遍增强VLM的空间理解能力。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30231">Beyond 3D VQAs: Injecting 3D Spatial Priors into Vision-Language Models for Enhanced Geometric Reasoning</a><p>本文针对视觉语言模型在3D空间推理上表现薄弱、依赖3D VQA微调易过拟合且集成专用3D编码器不灵活的问题，提出GASP框架，将几何空间先验直接注入LLM的Transformer层以增强几何推理能力。<br>
◆ 方法核心是在各层施加小型对应头作为深度监督信号，并采用双重训练目标：对真值点对应施加对比损失以增强2D视角不变性，同时用深度一致性监督消解3D几何歧义。<br>
◆ 诊断分析显示标准VLM内部对应匹配准确率极低，通常低于5%，说明其缺乏基础几何先验。<br>
◆ 训练后逐层对应准确率峰值提升至70%以上，时间鲁棒性保持超过85%，而基线仍低于5%。<br>
◆ 在下游空间基准上取得显著提升，All-Angles Bench提升18.2%，VSI-Bench提升29.0%，且全程未使用任何3D VQA训练数据。<br>
◆ 结果表明从基础几何先验学习是实现可靠3D空间推理的可推广路径。</p></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.29074">Embodied3DBench: Benchmarking Low-Level Embodied Spatial Intelligence of Vision Language Models</a><p>论文针对当前视觉语言模型在三维具身环境中低层空间感知与交互理解能力不足的问题，提出以机器人为中心的基准Embodied3DBench及配套大规模训练数据方案。<br>
◆ 基准涵盖6类任务、12个子类、逾2.1万条高质量问答，分为空间结构理解（定位、空间关系预测、多视角对应）与交互导向感知（可供性预测、抓取点预测、轨迹预测）两大核心组。<br>
◆ 系统评测13个前沿模型，发现它们在物体间位置关系等高层空间推理上表现尚可，但在交互导向感知上明显脆弱，缺乏稳健的三维交互先验。<br>
◆ 为弥补该能力缺口，作者进一步合成含130万问答对的大规模训练数据集，微调后模型低层空间智能显著提升。<br>
◆ 该工作同时提供系统化评测框架与可扩展数据方案，填补了交互感知多模态系统评估的空白，并为后续发展设定了明确目标。</p></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25901">AgentGrounder: Zero-Shot 3D Visual Pointcloud Grounding using Multimodal Language Models</a> · <a href="https://github.com/be2rlab/AgentGrounder">代码</a><p>AgentGrounder针对零样本3D视觉定位中现有方法依赖预设多视角图像且3D分割语义与空间细节不足的问题，提出一种直接作用于彩色点云、无需任务特定3D训练的两阶段智能体框架。<br>
◆ 离线阶段利用3D模型构建对象查找表，包含实例ID、语义标签和3D边界框。<br>
◆ 在线阶段采用工具驱动的智能体分解查询，仅从查找表检索相关候选并执行几何评分。<br>
◆ 当需要颜色、材质或视角敏感线索时，按需触发图像渲染以补充视觉证据。<br>
◆ 该设计避免固定锚点匹配导致的级联错误，并通过减少无关对象提示提升上下文窗口效率。<br>
◆ 在ScanRefer和Nr3D零样本设置下分别取得+2.5%和+6.3%的Acc@0.5提升，Nr3D视角无关查询提升达+6.3%。</p></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25334">Dual-Pathway Geometry-Aware MLLM for Spatial Intelligence</a><p>针对现有MLLM仅能处理单一几何先验且依赖深度图或点云输入的问题，本文提出GAMSI，一个仅以RGB图像为输入、在统一自回归骨干内同时内化整体3D结构感知与细粒度度量尺度估计两种几何先验的双路径几何感知MLLM。<br>
◆ 提出度量-结构解耦查询（MSDQ），用两组可学习查询分别从共享视觉上下文中提取稠密度量信号与稀疏结构线索，并以任务解耦注意力掩码防止两条路径相互干扰。<br>
◆ 设计专家引导视觉定位（EVG）模块，将聚合线索投影回帧级视觉特征并与视觉基础模型对齐，且这些模型仅作为训练时监督而非模型输入，避免推理开销与上游泛化限制。<br>
◆ 构建多任务空间指令微调数据集MTS，包含152,776个样本、覆盖13种任务类型和三种视觉模态，整合自六个公开数据集。<br>
◆ 采用两阶段课程训练，GAMSI在七个空间智能基准上取得最先进性能。</p></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.18746">ESI-Bench: Towards Embodied Spatial Intelligence that Closes the Perception-Action Loop</a><p>论文针对现有空间智能评测假设“神谕观测”、忽视主动探索的问题，提出具身空间智能基准ESI-Bench，将观察者重构为行动者以闭合感知-行动环路。<br>
◆ 基于OmniGibson构建，覆盖10个任务类别、29个子类别，以Spelke核心知识系统为理论依据，要求智能体自主决定感知、移动、操作等能力的调用与排序。<br>
◆ 实验表明主动探索显著优于被动观测，智能体无需显式指令即可自发涌现空间策略，而随机多视角虽消耗大量图像却常引入噪声而非信号。<br>
◆ 多数失败源于“行动盲”：行动选择差导致观测差并引发级联错误，而非感知能力弱；不完美的3D表征比2D基线更有害，会扭曲空间关系。<br>
◆ 人类研究显示，人类会寻找证伪视角并在矛盾下修正信念，而模型无论证据质量如何都过早高置信度下结论，暴露出仅靠更好感知或更多具身交互都无法弥合的元认知鸿沟。</p></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2512.24331">Spatial-aware Vision Language Model for Autonomous Driving</a><p>针对现有视觉语言模型仅依赖2D图像导致度量空间推理与几何推断不可靠的问题，本文提出LVLDrive框架，通过引入LiDAR点云作为额外模态来增强模型的3D度量空间理解能力。<br>
◆ 提出LiDAR-视觉-语言融合框架，将点云输入与预训练VLM结合，提升自动驾驶场景下的空间感知能力。<br>
◆ 设计渐进融合Q-Former模块，增量式注入LiDAR特征，有效缓解异构3D数据对预训练VLM知识库的灾难性干扰。<br>
◆ 构建空间感知问答数据集SA-QA，显式训练模型的3D感知与度量空间推理能力。<br>
◆ 在驾驶基准实验中，LVLDrive在场景理解、度量空间感知和可靠驾驶决策方面均优于纯视觉对比方法。<br>
◆ 工作表明显式3D度量数据对构建可信的VLM自动驾驶系统具有必要性。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21788">SceneGraphGrounder: Zero-Shot 3D Visual Grounding via Structured Scene Graph Matching</a><p>SceneGraphGrounder针对零样本3D视觉定位中现有VLM方法依赖视角相关推理和隐式表示、空间一致性与可解释性不足的问题，提出将3D定位重构为在重建3D场景图上的结构化图匹配框架。<br>
◆ 引入视觉标记提示策略，使VLM能从2D视图推断物体间关系，并将其提升为融合空间与语义关系的持久3D场景图。<br>
◆ 针对查询构建查询图，与场景图进行约束对齐，从而保证多视角一致性并实现可解释的推理过程。<br>
◆ 在ScanRefer基准上，仅使用RGB-D输入即取得零样本方法中具有竞争力的性能。<br>
◆ 通过在移动机器人上的真实部署，验证了该方法在长时程物理环境中的鲁棒空间推理能力。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.20165">CaMo: Camera Motion Grounded Evaluation and Training for Vision-Language Models</a> · <a href="https://github.com/hsiangwei0903/CaMo">代码</a><p>论文指出现有空间视觉语言模型虽在问答基准上得分高，却缺乏对相机运动的基本理解，并提出SNS评估框架与CaMo模型来填补这一缺口。<br>
◆ 提出SNS（空间叙事评分）框架，要求模型生成显式空间叙事，同时涵盖场景语义与相机运动，再由冻结的代理大模型进行推理评判。<br>
◆ 在SNS下，当前最先进的空间VLM尽管直接问答准确率很高，性能却显著下降，暴露出其空间理解并非真正可迁移。<br>
◆ 提出CaMo，一个以相机运动为 grounded 的视觉语言模型，在SNS评估与直接空间问答准确率之间取得一致表现。<br>
◆ 结果表明，显式外化空间叙事对于评估VLM是否具备可迁移的3D空间理解至关重要。<br>
◆ 代码、数据与模型已开源发布。</p></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19528">Towards Camera-Robust 3D Localization: Equation-Anchored Tool-Use for MLLMs</a><p>论文针对MLLM三维定位中相机内参歧义导致模型过拟合训练内参或仅将工具输出作参考提示的问题，提出公式锚定的工具使用框架，将空间工具重构为公式变量以实现相机信息的确定性传播。<br>
◆ 主动检索相机内参与多点度量深度，并在思维链中显式写出针孔反投影公式，将工具输出代入公式后再回归9自由度边界框。<br>
◆ 在3D目标检测和3D视觉定位任务上，于0.5倍至1.5倍重缩放相机内参条件下均优于仅RGB和工具增强基线。<br>
◆ 相机内参与训练尺度偏差越大时性能提升越显著，验证了框架对相机变化的鲁棒性。</p></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2605.18194">Beyond the Cartesian Illusion: Testing Two-Stage Multi-Modal Theory of Mind under Perceptual Bottlenecks</a><p>本文针对多模态大模型在具身空间推理中受“笛卡尔幻觉”制约、难以完成二阶心智理论推断的问题，提出基于感知瓶颈的两阶段空间推理评测任务与锚点式具身空间分解思维链方法。<br>
◆ 构建新颖的视听任务，要求智能体A预测智能体B对A相对位置的估计，从而检验模型在B的物理朝向与感官限制下的二阶信念推断能力。<br>
◆ 提出认知感官瓶颈模块，摒弃僵化的规则化坐标变换，改用数据驱动的模态加权方式处理感知受限情形。<br>
◆ 设计锚点式具身空间分解思维链，引导模型完成“几何到语义”的投影：先建立B的局部坐标系，再依据A是否落入B的视觉视锥动态调整视觉与听觉模态权重。<br>
◆ 实验表明当前MLLM在空间对称性与视野外歧义上存在根本困难，零样本基线准确率仅42%，而该感官受限推理链稳定优于纯自我中心与纯他者中心基线。<br>
◆ 工作系统刻画了MLLM空间推理的感知瓶颈，为具身AI中基于认知与模态感知的推理范式奠定基础。</p></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13321">HCSG: Human-Centric Semantic-Geometric Reasoning for Vision-Language Navigation</a> · <a href="https://haoxuanxu1024.github.io/HCSG/">代码</a><p>本文提出 HCSG，首个面向视觉‑语言导航的人类中心框架，旨在动态室内环境中实现安全、社交智能的导航。<br>
◆ 统一的人类理解模块融合几何预测与基于视觉‑语言模型的语义解释。<br>
◆ 将语义‑几何融合表示嵌入拓扑地图，实现指令条件的规划。<br>
◆ 引入社交距离损失约束，确保交互距离符合社会规范。<br>
◆ 在 HA‑VLNCE 基准上实现成功率提升 14%、碰撞率降低 34% 的显著改进。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30307">Grounded 3D-Aware Spatial Vision-Language Modeling</a><details><summary>摘要</summary>论文针对空间理解中视觉语言模型缺乏显式视觉证据支撑的问题，提出GR3D统一框架，集成显式2D定位、隐式2D定位和单目3D定位三种互补的定位能力。<br>
◆ 提出隐式定位机制，在生成过程中识别实体提及并插入对应区域token，使模型在产出空间思维链时能即时引用视觉证据。<br>
◆ 设计区域提示的单目3D定位方法，从已定位区域查询预测相机视角下的3D边界框，并结合内参感知归一化和密集几何监督。<br>
◆ 三种定位能力协同将复杂空间理解问题分解为“先定位的2D感知、再3D推理”，形成有效的归纳偏置。<br>
◆ 在有定位和无定位的空间基准测试上均取得一致提升，证明定位不仅服务于定位任务本身，还能普遍增强VLM的空间理解能力。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30231">Beyond 3D VQAs: Injecting 3D Spatial Priors into Vision-Language Models for Enhanced Geometric Reasoning</a><details><summary>摘要</summary>本文针对视觉语言模型在3D空间推理上表现薄弱、依赖3D VQA微调易过拟合且集成专用3D编码器不灵活的问题，提出GASP框架，将几何空间先验直接注入LLM的Transformer层以增强几何推理能力。<br>
◆ 方法核心是在各层施加小型对应头作为深度监督信号，并采用双重训练目标：对真值点对应施加对比损失以增强2D视角不变性，同时用深度一致性监督消解3D几何歧义。<br>
◆ 诊断分析显示标准VLM内部对应匹配准确率极低，通常低于5%，说明其缺乏基础几何先验。<br>
◆ 训练后逐层对应准确率峰值提升至70%以上，时间鲁棒性保持超过85%，而基线仍低于5%。<br>
◆ 在下游空间基准上取得显著提升，All-Angles Bench提升18.2%，VSI-Bench提升29.0%，且全程未使用任何3D VQA训练数据。<br>
◆ 结果表明从基础几何先验学习是实现可靠3D空间推理的可推广路径。</details></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.29074">Embodied3DBench: Benchmarking Low-Level Embodied Spatial Intelligence of Vision Language Models</a><details><summary>摘要</summary>论文针对当前视觉语言模型在三维具身环境中低层空间感知与交互理解能力不足的问题，提出以机器人为中心的基准Embodied3DBench及配套大规模训练数据方案。<br>
◆ 基准涵盖6类任务、12个子类、逾2.1万条高质量问答，分为空间结构理解（定位、空间关系预测、多视角对应）与交互导向感知（可供性预测、抓取点预测、轨迹预测）两大核心组。<br>
◆ 系统评测13个前沿模型，发现它们在物体间位置关系等高层空间推理上表现尚可，但在交互导向感知上明显脆弱，缺乏稳健的三维交互先验。<br>
◆ 为弥补该能力缺口，作者进一步合成含130万问答对的大规模训练数据集，微调后模型低层空间智能显著提升。<br>
◆ 该工作同时提供系统化评测框架与可扩展数据方案，填补了交互感知多模态系统评估的空白，并为后续发展设定了明确目标。</details></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25901">AgentGrounder: Zero-Shot 3D Visual Pointcloud Grounding using Multimodal Language Models</a> · <a href="https://github.com/be2rlab/AgentGrounder">代码</a><details><summary>摘要</summary>AgentGrounder针对零样本3D视觉定位中现有方法依赖预设多视角图像且3D分割语义与空间细节不足的问题，提出一种直接作用于彩色点云、无需任务特定3D训练的两阶段智能体框架。<br>
◆ 离线阶段利用3D模型构建对象查找表，包含实例ID、语义标签和3D边界框。<br>
◆ 在线阶段采用工具驱动的智能体分解查询，仅从查找表检索相关候选并执行几何评分。<br>
◆ 当需要颜色、材质或视角敏感线索时，按需触发图像渲染以补充视觉证据。<br>
◆ 该设计避免固定锚点匹配导致的级联错误，并通过减少无关对象提示提升上下文窗口效率。<br>
◆ 在ScanRefer和Nr3D零样本设置下分别取得+2.5%和+6.3%的Acc@0.5提升，Nr3D视角无关查询提升达+6.3%。</details></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25334">Dual-Pathway Geometry-Aware MLLM for Spatial Intelligence</a><details><summary>摘要</summary>针对现有MLLM仅能处理单一几何先验且依赖深度图或点云输入的问题，本文提出GAMSI，一个仅以RGB图像为输入、在统一自回归骨干内同时内化整体3D结构感知与细粒度度量尺度估计两种几何先验的双路径几何感知MLLM。<br>
◆ 提出度量-结构解耦查询（MSDQ），用两组可学习查询分别从共享视觉上下文中提取稠密度量信号与稀疏结构线索，并以任务解耦注意力掩码防止两条路径相互干扰。<br>
◆ 设计专家引导视觉定位（EVG）模块，将聚合线索投影回帧级视觉特征并与视觉基础模型对齐，且这些模型仅作为训练时监督而非模型输入，避免推理开销与上游泛化限制。<br>
◆ 构建多任务空间指令微调数据集MTS，包含152,776个样本、覆盖13种任务类型和三种视觉模态，整合自六个公开数据集。<br>
◆ 采用两阶段课程训练，GAMSI在七个空间智能基准上取得最先进性能。</details></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.18746">ESI-Bench: Towards Embodied Spatial Intelligence that Closes the Perception-Action Loop</a><details><summary>摘要</summary>论文针对现有空间智能评测假设“神谕观测”、忽视主动探索的问题，提出具身空间智能基准ESI-Bench，将观察者重构为行动者以闭合感知-行动环路。<br>
◆ 基于OmniGibson构建，覆盖10个任务类别、29个子类别，以Spelke核心知识系统为理论依据，要求智能体自主决定感知、移动、操作等能力的调用与排序。<br>
◆ 实验表明主动探索显著优于被动观测，智能体无需显式指令即可自发涌现空间策略，而随机多视角虽消耗大量图像却常引入噪声而非信号。<br>
◆ 多数失败源于“行动盲”：行动选择差导致观测差并引发级联错误，而非感知能力弱；不完美的3D表征比2D基线更有害，会扭曲空间关系。<br>
◆ 人类研究显示，人类会寻找证伪视角并在矛盾下修正信念，而模型无论证据质量如何都过早高置信度下结论，暴露出仅靠更好感知或更多具身交互都无法弥合的元认知鸿沟。</details></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2512.24331">Spatial-aware Vision Language Model for Autonomous Driving</a><details><summary>摘要</summary>针对现有视觉语言模型仅依赖2D图像导致度量空间推理与几何推断不可靠的问题，本文提出LVLDrive框架，通过引入LiDAR点云作为额外模态来增强模型的3D度量空间理解能力。<br>
◆ 提出LiDAR-视觉-语言融合框架，将点云输入与预训练VLM结合，提升自动驾驶场景下的空间感知能力。<br>
◆ 设计渐进融合Q-Former模块，增量式注入LiDAR特征，有效缓解异构3D数据对预训练VLM知识库的灾难性干扰。<br>
◆ 构建空间感知问答数据集SA-QA，显式训练模型的3D感知与度量空间推理能力。<br>
◆ 在驾驶基准实验中，LVLDrive在场景理解、度量空间感知和可靠驾驶决策方面均优于纯视觉对比方法。<br>
◆ 工作表明显式3D度量数据对构建可信的VLM自动驾驶系统具有必要性。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21788">SceneGraphGrounder: Zero-Shot 3D Visual Grounding via Structured Scene Graph Matching</a><details><summary>摘要</summary>SceneGraphGrounder针对零样本3D视觉定位中现有VLM方法依赖视角相关推理和隐式表示、空间一致性与可解释性不足的问题，提出将3D定位重构为在重建3D场景图上的结构化图匹配框架。<br>
◆ 引入视觉标记提示策略，使VLM能从2D视图推断物体间关系，并将其提升为融合空间与语义关系的持久3D场景图。<br>
◆ 针对查询构建查询图，与场景图进行约束对齐，从而保证多视角一致性并实现可解释的推理过程。<br>
◆ 在ScanRefer基准上，仅使用RGB-D输入即取得零样本方法中具有竞争力的性能。<br>
◆ 通过在移动机器人上的真实部署，验证了该方法在长时程物理环境中的鲁棒空间推理能力。</details></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.20165">CaMo: Camera Motion Grounded Evaluation and Training for Vision-Language Models</a> · <a href="https://github.com/hsiangwei0903/CaMo">代码</a><details><summary>摘要</summary>论文指出现有空间视觉语言模型虽在问答基准上得分高，却缺乏对相机运动的基本理解，并提出SNS评估框架与CaMo模型来填补这一缺口。<br>
◆ 提出SNS（空间叙事评分）框架，要求模型生成显式空间叙事，同时涵盖场景语义与相机运动，再由冻结的代理大模型进行推理评判。<br>
◆ 在SNS下，当前最先进的空间VLM尽管直接问答准确率很高，性能却显著下降，暴露出其空间理解并非真正可迁移。<br>
◆ 提出CaMo，一个以相机运动为 grounded 的视觉语言模型，在SNS评估与直接空间问答准确率之间取得一致表现。<br>
◆ 结果表明，显式外化空间叙事对于评估VLM是否具备可迁移的3D空间理解至关重要。<br>
◆ 代码、数据与模型已开源发布。</details></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19528">Towards Camera-Robust 3D Localization: Equation-Anchored Tool-Use for MLLMs</a><details><summary>摘要</summary>论文针对MLLM三维定位中相机内参歧义导致模型过拟合训练内参或仅将工具输出作参考提示的问题，提出公式锚定的工具使用框架，将空间工具重构为公式变量以实现相机信息的确定性传播。<br>
◆ 主动检索相机内参与多点度量深度，并在思维链中显式写出针孔反投影公式，将工具输出代入公式后再回归9自由度边界框。<br>
◆ 在3D目标检测和3D视觉定位任务上，于0.5倍至1.5倍重缩放相机内参条件下均优于仅RGB和工具增强基线。<br>
◆ 相机内参与训练尺度偏差越大时性能提升越显著，验证了框架对相机变化的鲁棒性。</details></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2605.18194">Beyond the Cartesian Illusion: Testing Two-Stage Multi-Modal Theory of Mind under Perceptual Bottlenecks</a><details><summary>摘要</summary>本文针对多模态大模型在具身空间推理中受“笛卡尔幻觉”制约、难以完成二阶心智理论推断的问题，提出基于感知瓶颈的两阶段空间推理评测任务与锚点式具身空间分解思维链方法。<br>
◆ 构建新颖的视听任务，要求智能体A预测智能体B对A相对位置的估计，从而检验模型在B的物理朝向与感官限制下的二阶信念推断能力。<br>
◆ 提出认知感官瓶颈模块，摒弃僵化的规则化坐标变换，改用数据驱动的模态加权方式处理感知受限情形。<br>
◆ 设计锚点式具身空间分解思维链，引导模型完成“几何到语义”的投影：先建立B的局部坐标系，再依据A是否落入B的视觉视锥动态调整视觉与听觉模态权重。<br>
◆ 实验表明当前MLLM在空间对称性与视野外歧义上存在根本困难，零样本基线准确率仅42%，而该感官受限推理链稳定优于纯自我中心与纯他者中心基线。<br>
◆ 工作系统刻画了MLLM空间推理的感知瓶颈，为具身AI中基于认知与模态感知的推理范式奠定基础。</details></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13321">HCSG: Human-Centric Semantic-Geometric Reasoning for Vision-Language Navigation</a> · <a href="https://haoxuanxu1024.github.io/HCSG/">代码</a><details><summary>摘要</summary>本文提出 HCSG，首个面向视觉‑语言导航的人类中心框架，旨在动态室内环境中实现安全、社交智能的导航。<br>
◆ 统一的人类理解模块融合几何预测与基于视觉‑语言模型的语义解释。<br>
◆ 将语义‑几何融合表示嵌入拓扑地图，实现指令条件的规划。<br>
◆ 引入社交距离损失约束，确保交互距离符合社会规范。<br>
◆ 在 HA‑VLNCE 基准上实现成功率提升 14%、碰撞率降低 34% 的显著改进。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-04">2026-04 · 5 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 5 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.19105">EgoMotion: Hierarchical Reasoning and Diffusion for Egocentric Vision-Language Motion Generation</a><p>针对第一人称视觉语言运动生成中语义推理与运动学建模相互纠缠、梯度冲突导致多模态对齐和运动质量下降的问题，论文提出分层生成框架EgoMotion，将认知推理与运动控制解耦为两阶段处理。<br>
◆ 认知推理阶段用视觉语言模型将第一人称视觉与语言指令投影到离散运动原语空间，迫使模型学习目标一致的语义表示，弥合高层感知理解与低层动作执行之间的语义鸿沟。<br>
◆ 运动生成阶段以这些离散表征作为条件信号驱动扩散式运动生成器，在连续潜空间中迭代去噪，合成物理合理且时序连贯的三维人体运动轨迹。<br>
◆ 该设计借鉴生物认知推理与运动控制的解耦机制，从架构层面缓解推理与生成联合优化带来的梯度冲突。<br>
◆ 大量实验表明EgoMotion达到当前最优性能，生成的运动会话在语义对齐与运动学质量上均优于现有方法。</p></td></tr>
<tr><td>2026.04.14</td><td><a href="https://arxiv.org/pdf/2602.00181">CamReasoner: Reinforcing Camera Movement Understanding via Structured Spatial Reasoning</a><p>本文针对现有多模态模型将相机运动理解视为黑盒分类、依赖表层视觉模式而混淆物理不同运动的问题，提出CamReasoner框架，将相机运动理解重构为结构化推理过程。<br>
◆ 方法核心是Observation-Thinking-Answer（O-T-A）范式，强制模型先陈述时空观察，再在显式推理块中推断运动模式，从而衔接感知与电影逻辑。<br>
◆ 构建大规模推理轨迹套件，包含18k条SFT推理链和38k条RL反馈样本，用于培养结构化推理能力。<br>
◆ 首次将强化学习用于相机运动理解的逻辑对齐，使运动推断基于结构化视觉推理而非上下文猜测。<br>
◆ 基于Qwen2.5-VL-7B构建的CamReasoner-7B将二分类准确率从73.8%提升至78.4%，VQA准确率从60.9%提升至74.5%。<br>
◆ 在多个基准上持续优于专有和开源基线模型。</p></td></tr>
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.09535">EgoTL: Egocentric Think-Aloud Chains for Long-Horizon Tasks</a><p>论文针对VLM自动标注在长时程家务规划中标签噪声大、空间定位不准导致推理链幻觉、跳步和违背物理属性等问题，提出EgoTL数据采集与基准框架。<br>
◆ 构建自我中心视角的“先说后做”思考出声采集管线，以词级时间戳记录分步目标与口头推理。<br>
◆ 结合度量尺度空间估计、记忆库场景漫游以及片段级导航与操作动作标签，校准物体物理属性。<br>
◆ 基于EgoTL在三个层次、六个任务维度及超100项日常家务的分钟级长序列上评测VLM与世界模型。<br>
◆ 实验发现基础模型作为自我中心助手或开放世界模拟器仍存在明显不足。<br>
◆ 用与度量标签对齐的人类CoT微调基础模型后，长时程规划推理、逐步推理、指令遵循和空间定位均获提升。</p></td></tr>
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.09167">MAG-3D: Multi-Agent Grounded Reasoning for 3D Understanding</a><p>本文针对3D场景中视觉语言模型缺乏可泛化定位推理能力的问题，提出无需训练的多智能体框架MAG-3D，利用现成VLM完成开放式的3D定位与推理。<br>
◆ 提出规划智能体负责任务分解与全局推理流程调度，替代手工固定推理管线，提升灵活性。<br>
◆ 提出定位智能体从大规模3D观测中进行自由形式的3D物体定位与相关帧检索，为推理提供准确场景依据。<br>
◆ 提出编码智能体通过可执行程序进行几何推理与显式验证，增强空间关系判断的可靠性。<br>
◆ 整个框架无需任务特定训练或域内调优，即可跨多样场景实现零样本泛化。<br>
◆ 在挑战性3D基准上取得最先进性能，验证了多智能体协作设计在定位3D推理中的有效性。</p></td></tr>
<tr><td>2026.04.09</td><td><a href="https://arxiv.org/pdf/2604.07997">Few-Shot Incremental 3D Object Detection in Dynamic Indoor Environments</a> · <a href="https://github.com/zyrant/FI3Det">代码</a><p>本文针对动态室内环境中增量3D检测依赖新类大量标注的问题，提出FI3Det少样本增量3D检测框架，利用视觉语言模型学习未见类别知识以实现高效感知。<br>
◆ 在基阶段引入VLM引导的未知物体学习模块，利用VLM挖掘未知物体并提取2D语义特征与类无关3D边界框等综合表征。<br>
◆ 设计加权机制，根据空间位置和框内特征一致性对点级与框级特征贡献进行重加权，以缓解表征噪声。<br>
◆ 提出门控多模态原型印记模块，由对齐的2D语义与3D几何特征构建类别原型并计算分类分数，再通过多模态门控融合实现新物体检测。<br>
◆ 作为首个少样本增量3D目标检测框架，在ScanNet V2和SUN RGB-D上建立批处理与序列两种评估设置，实验结果一致且显著优于基线方法。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.19105">EgoMotion: Hierarchical Reasoning and Diffusion for Egocentric Vision-Language Motion Generation</a><details><summary>摘要</summary>针对第一人称视觉语言运动生成中语义推理与运动学建模相互纠缠、梯度冲突导致多模态对齐和运动质量下降的问题，论文提出分层生成框架EgoMotion，将认知推理与运动控制解耦为两阶段处理。<br>
◆ 认知推理阶段用视觉语言模型将第一人称视觉与语言指令投影到离散运动原语空间，迫使模型学习目标一致的语义表示，弥合高层感知理解与低层动作执行之间的语义鸿沟。<br>
◆ 运动生成阶段以这些离散表征作为条件信号驱动扩散式运动生成器，在连续潜空间中迭代去噪，合成物理合理且时序连贯的三维人体运动轨迹。<br>
◆ 该设计借鉴生物认知推理与运动控制的解耦机制，从架构层面缓解推理与生成联合优化带来的梯度冲突。<br>
◆ 大量实验表明EgoMotion达到当前最优性能，生成的运动会话在语义对齐与运动学质量上均优于现有方法。</details></td></tr>
<tr><td>2026.04.14</td><td><a href="https://arxiv.org/pdf/2602.00181">CamReasoner: Reinforcing Camera Movement Understanding via Structured Spatial Reasoning</a><details><summary>摘要</summary>本文针对现有多模态模型将相机运动理解视为黑盒分类、依赖表层视觉模式而混淆物理不同运动的问题，提出CamReasoner框架，将相机运动理解重构为结构化推理过程。<br>
◆ 方法核心是Observation-Thinking-Answer（O-T-A）范式，强制模型先陈述时空观察，再在显式推理块中推断运动模式，从而衔接感知与电影逻辑。<br>
◆ 构建大规模推理轨迹套件，包含18k条SFT推理链和38k条RL反馈样本，用于培养结构化推理能力。<br>
◆ 首次将强化学习用于相机运动理解的逻辑对齐，使运动推断基于结构化视觉推理而非上下文猜测。<br>
◆ 基于Qwen2.5-VL-7B构建的CamReasoner-7B将二分类准确率从73.8%提升至78.4%，VQA准确率从60.9%提升至74.5%。<br>
◆ 在多个基准上持续优于专有和开源基线模型。</details></td></tr>
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.09535">EgoTL: Egocentric Think-Aloud Chains for Long-Horizon Tasks</a><details><summary>摘要</summary>论文针对VLM自动标注在长时程家务规划中标签噪声大、空间定位不准导致推理链幻觉、跳步和违背物理属性等问题，提出EgoTL数据采集与基准框架。<br>
◆ 构建自我中心视角的“先说后做”思考出声采集管线，以词级时间戳记录分步目标与口头推理。<br>
◆ 结合度量尺度空间估计、记忆库场景漫游以及片段级导航与操作动作标签，校准物体物理属性。<br>
◆ 基于EgoTL在三个层次、六个任务维度及超100项日常家务的分钟级长序列上评测VLM与世界模型。<br>
◆ 实验发现基础模型作为自我中心助手或开放世界模拟器仍存在明显不足。<br>
◆ 用与度量标签对齐的人类CoT微调基础模型后，长时程规划推理、逐步推理、指令遵循和空间定位均获提升。</details></td></tr>
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.09167">MAG-3D: Multi-Agent Grounded Reasoning for 3D Understanding</a><details><summary>摘要</summary>本文针对3D场景中视觉语言模型缺乏可泛化定位推理能力的问题，提出无需训练的多智能体框架MAG-3D，利用现成VLM完成开放式的3D定位与推理。<br>
◆ 提出规划智能体负责任务分解与全局推理流程调度，替代手工固定推理管线，提升灵活性。<br>
◆ 提出定位智能体从大规模3D观测中进行自由形式的3D物体定位与相关帧检索，为推理提供准确场景依据。<br>
◆ 提出编码智能体通过可执行程序进行几何推理与显式验证，增强空间关系判断的可靠性。<br>
◆ 整个框架无需任务特定训练或域内调优，即可跨多样场景实现零样本泛化。<br>
◆ 在挑战性3D基准上取得最先进性能，验证了多智能体协作设计在定位3D推理中的有效性。</details></td></tr>
<tr><td>2026.04.09</td><td><a href="https://arxiv.org/pdf/2604.07997">Few-Shot Incremental 3D Object Detection in Dynamic Indoor Environments</a> · <a href="https://github.com/zyrant/FI3Det">代码</a><details><summary>摘要</summary>本文针对动态室内环境中增量3D检测依赖新类大量标注的问题，提出FI3Det少样本增量3D检测框架，利用视觉语言模型学习未见类别知识以实现高效感知。<br>
◆ 在基阶段引入VLM引导的未知物体学习模块，利用VLM挖掘未知物体并提取2D语义特征与类无关3D边界框等综合表征。<br>
◆ 设计加权机制，根据空间位置和框内特征一致性对点级与框级特征贡献进行重加权，以缓解表征噪声。<br>
◆ 提出门控多模态原型印记模块，由对齐的2D语义与3D几何特征构建类别原型并计算分类分数，再通过多模态门控融合实现新物体检测。<br>
◆ 作为首个少样本增量3D目标检测框架，在ScanNet V2和SUN RGB-D上建立批处理与序列两种评估设置，实验结果一致且显著优于基线方法。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-03">2026-03 · 8 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 8 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.03.25</td><td><a href="https://arxiv.org/pdf/2603.24684">KitchenTwin: Semantically and Geometrically Grounded 3D Kitchen Digital Twins</a><p>本文针对具身智能训练中稀疏单目视频重建的点云存在尺度模糊与坐标不一致、难以与局部物体网格可靠融合的问题，提出尺度感知的三维融合框架KitchenTwin，将视觉定位的物体网格与Transformer预测的全局点云配准，构建度量一致的数字孪生。<br>
◆ 提出VLM引导的几何锚点机制，通过视觉语言模型恢复真实世界度量尺度，解决跨网络坐标失配的根本问题。<br>
◆ 设计几何感知配准流程，显式引入重力对齐的竖直方向估计、曼哈顿世界结构约束和无碰撞局部优化，保证融合结果的物理合理性。<br>
◆ 在真实室内厨房环境中验证，跨网络物体对齐精度和几何一致性均有提升，下游的多基元拟合与度量测量任务受益。<br>
◆ 开源了带度量尺度、语义定位和配准物体网格标注的室内数字孪生数据集，为后续研究提供基准。</p></td></tr>
<tr><td>2026.03.24</td><td><a href="https://arxiv.org/pdf/2603.23676">Grounding Vision and Language to 3D Masks for Long-Horizon Box Rearrangement</a><p>本文针对仅依赖视觉观测、自然语言目标欠指定的多步3D箱子重排长程规划问题，提出将长程规划建模为成对3D掩码的序列反应式预测方法RAMP-3D。<br>
◆ 方法核心是把规划转化为对“选哪个物体”掩码和“放到哪个目标区域”掩码的逐步反应式预测，直接连接语言指代与3D几何。<br>
◆ 扩展现有3D视觉语言 grounding 模型，使其处理RGB-D观测与自然语言任务描述，反应式生成多步抓取放置动作。<br>
◆ 相比依赖脆弱关系符号化的符号规划器和2D VLM直接生成动作序列的方案，该方法能更好应对多物体、复杂3D几何与隐式语义约束。<br>
◆ 在仓库风格环境的11种任务变体、1至30个箱子及多样语言约束下评测，长程重排成功率达79.5%，显著优于2D VLM基线。<br>
◆ 结果确立了基于掩码的反应式策略作为符号流水线替代方案在长程3D规划中的潜力。</p></td></tr>
<tr><td>2026.03.18</td><td><a href="https://arxiv.org/pdf/2603.18002">Loc3R-VLM: Language-based Localization and 3D Reasoning with Vision-Language Models</a> · <a href="https://kevinqu7.github.io/loc3r-vlm">代码</a><p>本文针对多模态大模型在空间理解与视角感知推理上的不足，提出Loc3R-VLM框架，从单目视频输入为2D视觉语言模型赋予3D理解能力。<br>
◆ 方法上借鉴人类空间认知，采用两个联合目标：全局布局重建以构建场景结构的整体表征，显式情境建模以锚定自我中心视角，为感知与语言提供直接的3D空间监督。<br>
◆ 为保证几何一致性与度量尺度对齐，利用预训练3D基础模型提取的轻量级相机位姿先验。<br>
◆ 在基于语言的目标定位任务上取得最先进性能，并在情境化与通用3D问答基准上超越现有2D及视频方法，验证了该空间监督框架可实现强3D理解。</p></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2603.09079">GST-VLA: Structured Gaussian Spatial Tokens for 3D Depth-Aware Vision-Language-Action Models</a><p>GST-VLA针对现有VLA模型仅用2D patch token、缺乏内在几何结构的问题，提出以各向异性3D高斯基元构建结构化空间表示并结合深度感知思维链推理的方法。<br>
◆ 提出高斯空间分词器GST，将冻结的稠密深度与语义patch特征转换为128个3D高斯基元，每个由度量残差均值、对数尺度协方差和学习不透明度参数化，协方差特征结构编码局部表面朝向，不透明度提供逐基元几何置信度。<br>
◆ 采用带可学习查询的空间注意力池化，将固定token预算集中到几何显著区域而非均匀分布。<br>
◆ 提出3D深度感知思维链DA-CoT，以3D物体定位、抓取可供性接触几何、成对度量距离和粗SE(3)路点为显式生成目标监督训练，并在每个VLM transformer块加入交叉注意力子层以直接访问原始256基元高斯场。<br>
◆ 设计300M参数流匹配动作专家，含混合专家前馈子层，通过双交叉注意力融合VLM隐状态与DA-CoT输出，以条件ODE积分解码7自由度增量动作块，并以流匹配、思维链和深度三项复合损失分三阶段渐进训练。<br>
◆ 在LIBERO上达96.4%（+2.0%），在SimplerEnv上达80.2%（+5.4%），消融实验证实各GST组件、各DA-CoT思维及各训练阶段均有独立且协同的增益，且提升集中于精度要求高的任务。</p></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2510.16410">REALM: An MLLM-Agent Framework for Open World 3D Reasoning Segmentation and Editing on Gaussian Splatting</a> · <a href="https://ChangyueShi.github.io/REALM">代码</a><p>本文针对现有3D分割方法难以理解基于推理的模糊指令、而2D视觉语言模型缺乏内在3D空间理解的问题，提出REALM——一个无需大量3D专用后训练即可实现开放世界推理分割的MLLM智能体框架。<br>
◆ 方法核心是直接在3D高斯泼溅表示上分割，利用其逼真新视角渲染能力适配MLLM理解。<br>
◆ 提出全局到局部空间定位策略：先并行输入多张全局视图做粗定位并聚合响应，再合成近景新视角做细粒度局部分割，得到准确一致的3D掩码。<br>
◆ 在LERF、3D-OVS及新提出的REALM3D基准上，对显式和隐式指令均取得显著性能。<br>
◆ 框架还无缝支持物体移除、替换和风格迁移等3D交互任务，体现实用性与通用性。</p></td></tr>
<tr><td>2026.03.08</td><td><a href="https://arxiv.org/pdf/2603.07660">Holi-Spatial: Evolving Video Streams into Holistic 3D Spatial Intelligence</a><p>本文针对现有3D空间理解数据集依赖人工标注、规模受限且存在领域鸿沟的问题，提出Holi-Spatial——首个从原始视频全自动构建的大规模空间感知多模态数据集及其数据策管流程。<br>
◆ 提出全自动数据构建管线，无需人工干预即可从原始视频生成空间感知多模态数据，支持从3DGS重建与渲染深度图到对象级与关系级语义标注的多层次空间监督。<br>
◆ 构建Holi-Spatial-4M，包含12K优化3DGS场景、1.3M二维掩码、320K三维边界框、320K实例描述、1.2M三维定位实例及1.2M空间QA对，覆盖几何、关系与语义推理任务。<br>
◆ 在ScanNet、ScanNet++和DL3DV等数据集上，数据策管质量显著优于现有前馈与逐场景优化方法。<br>
◆ 使用该数据集微调视觉语言模型进行空间推理任务，模型性能获得大幅提升。</p></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2510.07181">TIGeR: Tool-Integrated Geometric Reasoning in Vision-Language Models for Robotics</a><p>针对视觉语言模型在机器人任务中几何推理精度不足、无法利用深度与标定等度量信息的问题，论文提出TIGeR框架，将模型从感知估计器转变为可通过外部工具执行精确计算的几何计算机。<br>
◆ 方法核心是让模型识别几何推理需求、生成计算代码并调用专用库完成精确运算，而非在神经网络内部强行内化复杂几何操作。<br>
◆ 构建了TIGeR-300K数据集，覆盖点变换、位姿估计与空间兼容性验证，包含工具调用序列与中间计算过程。<br>
◆ 采用监督微调加强化微调的两阶段训练流程，并提出分层奖励设计以优化工具调用行为。<br>
◆ 在几何推理基准上取得SOTA性能，并在真实机器人操作任务中实现厘米级精度。</p></td></tr>
<tr><td>2026.03.02</td><td><a href="https://arxiv.org/pdf/2509.24385">Vid-LLM: A Compact Video-based 3D Multimodal LLM with Reconstruction-Reasoning Synergy</a><p>本文针对现有3D多模态大模型依赖3D数据输入、可扩展性与泛化性受限的问题，提出Vid-LLM，一种直接处理视频输入而无需外部3D数据的紧凑型3D多模态大模型。<br>
◆ 方法上直接利用几何先验提升场景感知性能，实现重建与推理的协同。<br>
◆ 设计跨任务适配器CTA模块，将3D几何先验与视觉语言表示紧凑对齐。<br>
◆ 引入度量深度模型，从重建结果中恢复真实尺度几何，保证几何一致性与完整性。<br>
◆ 采用两阶段蒸馏优化策略微调模型，实现快速收敛并稳定训练。<br>
◆ 在3D问答、3D密集描述和3D视觉定位等多项基准上验证了有效性，展现优越的多任务能力。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.03.25</td><td><a href="https://arxiv.org/pdf/2603.24684">KitchenTwin: Semantically and Geometrically Grounded 3D Kitchen Digital Twins</a><details><summary>摘要</summary>本文针对具身智能训练中稀疏单目视频重建的点云存在尺度模糊与坐标不一致、难以与局部物体网格可靠融合的问题，提出尺度感知的三维融合框架KitchenTwin，将视觉定位的物体网格与Transformer预测的全局点云配准，构建度量一致的数字孪生。<br>
◆ 提出VLM引导的几何锚点机制，通过视觉语言模型恢复真实世界度量尺度，解决跨网络坐标失配的根本问题。<br>
◆ 设计几何感知配准流程，显式引入重力对齐的竖直方向估计、曼哈顿世界结构约束和无碰撞局部优化，保证融合结果的物理合理性。<br>
◆ 在真实室内厨房环境中验证，跨网络物体对齐精度和几何一致性均有提升，下游的多基元拟合与度量测量任务受益。<br>
◆ 开源了带度量尺度、语义定位和配准物体网格标注的室内数字孪生数据集，为后续研究提供基准。</details></td></tr>
<tr><td>2026.03.24</td><td><a href="https://arxiv.org/pdf/2603.23676">Grounding Vision and Language to 3D Masks for Long-Horizon Box Rearrangement</a><details><summary>摘要</summary>本文针对仅依赖视觉观测、自然语言目标欠指定的多步3D箱子重排长程规划问题，提出将长程规划建模为成对3D掩码的序列反应式预测方法RAMP-3D。<br>
◆ 方法核心是把规划转化为对“选哪个物体”掩码和“放到哪个目标区域”掩码的逐步反应式预测，直接连接语言指代与3D几何。<br>
◆ 扩展现有3D视觉语言 grounding 模型，使其处理RGB-D观测与自然语言任务描述，反应式生成多步抓取放置动作。<br>
◆ 相比依赖脆弱关系符号化的符号规划器和2D VLM直接生成动作序列的方案，该方法能更好应对多物体、复杂3D几何与隐式语义约束。<br>
◆ 在仓库风格环境的11种任务变体、1至30个箱子及多样语言约束下评测，长程重排成功率达79.5%，显著优于2D VLM基线。<br>
◆ 结果确立了基于掩码的反应式策略作为符号流水线替代方案在长程3D规划中的潜力。</details></td></tr>
<tr><td>2026.03.18</td><td><a href="https://arxiv.org/pdf/2603.18002">Loc3R-VLM: Language-based Localization and 3D Reasoning with Vision-Language Models</a> · <a href="https://kevinqu7.github.io/loc3r-vlm">代码</a><details><summary>摘要</summary>本文针对多模态大模型在空间理解与视角感知推理上的不足，提出Loc3R-VLM框架，从单目视频输入为2D视觉语言模型赋予3D理解能力。<br>
◆ 方法上借鉴人类空间认知，采用两个联合目标：全局布局重建以构建场景结构的整体表征，显式情境建模以锚定自我中心视角，为感知与语言提供直接的3D空间监督。<br>
◆ 为保证几何一致性与度量尺度对齐，利用预训练3D基础模型提取的轻量级相机位姿先验。<br>
◆ 在基于语言的目标定位任务上取得最先进性能，并在情境化与通用3D问答基准上超越现有2D及视频方法，验证了该空间监督框架可实现强3D理解。</details></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2603.09079">GST-VLA: Structured Gaussian Spatial Tokens for 3D Depth-Aware Vision-Language-Action Models</a><details><summary>摘要</summary>GST-VLA针对现有VLA模型仅用2D patch token、缺乏内在几何结构的问题，提出以各向异性3D高斯基元构建结构化空间表示并结合深度感知思维链推理的方法。<br>
◆ 提出高斯空间分词器GST，将冻结的稠密深度与语义patch特征转换为128个3D高斯基元，每个由度量残差均值、对数尺度协方差和学习不透明度参数化，协方差特征结构编码局部表面朝向，不透明度提供逐基元几何置信度。<br>
◆ 采用带可学习查询的空间注意力池化，将固定token预算集中到几何显著区域而非均匀分布。<br>
◆ 提出3D深度感知思维链DA-CoT，以3D物体定位、抓取可供性接触几何、成对度量距离和粗SE(3)路点为显式生成目标监督训练，并在每个VLM transformer块加入交叉注意力子层以直接访问原始256基元高斯场。<br>
◆ 设计300M参数流匹配动作专家，含混合专家前馈子层，通过双交叉注意力融合VLM隐状态与DA-CoT输出，以条件ODE积分解码7自由度增量动作块，并以流匹配、思维链和深度三项复合损失分三阶段渐进训练。<br>
◆ 在LIBERO上达96.4%（+2.0%），在SimplerEnv上达80.2%（+5.4%），消融实验证实各GST组件、各DA-CoT思维及各训练阶段均有独立且协同的增益，且提升集中于精度要求高的任务。</details></td></tr>
<tr><td>2026.03.10</td><td><a href="https://arxiv.org/pdf/2510.16410">REALM: An MLLM-Agent Framework for Open World 3D Reasoning Segmentation and Editing on Gaussian Splatting</a> · <a href="https://ChangyueShi.github.io/REALM">代码</a><details><summary>摘要</summary>本文针对现有3D分割方法难以理解基于推理的模糊指令、而2D视觉语言模型缺乏内在3D空间理解的问题，提出REALM——一个无需大量3D专用后训练即可实现开放世界推理分割的MLLM智能体框架。<br>
◆ 方法核心是直接在3D高斯泼溅表示上分割，利用其逼真新视角渲染能力适配MLLM理解。<br>
◆ 提出全局到局部空间定位策略：先并行输入多张全局视图做粗定位并聚合响应，再合成近景新视角做细粒度局部分割，得到准确一致的3D掩码。<br>
◆ 在LERF、3D-OVS及新提出的REALM3D基准上，对显式和隐式指令均取得显著性能。<br>
◆ 框架还无缝支持物体移除、替换和风格迁移等3D交互任务，体现实用性与通用性。</details></td></tr>
<tr><td>2026.03.08</td><td><a href="https://arxiv.org/pdf/2603.07660">Holi-Spatial: Evolving Video Streams into Holistic 3D Spatial Intelligence</a><details><summary>摘要</summary>本文针对现有3D空间理解数据集依赖人工标注、规模受限且存在领域鸿沟的问题，提出Holi-Spatial——首个从原始视频全自动构建的大规模空间感知多模态数据集及其数据策管流程。<br>
◆ 提出全自动数据构建管线，无需人工干预即可从原始视频生成空间感知多模态数据，支持从3DGS重建与渲染深度图到对象级与关系级语义标注的多层次空间监督。<br>
◆ 构建Holi-Spatial-4M，包含12K优化3DGS场景、1.3M二维掩码、320K三维边界框、320K实例描述、1.2M三维定位实例及1.2M空间QA对，覆盖几何、关系与语义推理任务。<br>
◆ 在ScanNet、ScanNet++和DL3DV等数据集上，数据策管质量显著优于现有前馈与逐场景优化方法。<br>
◆ 使用该数据集微调视觉语言模型进行空间推理任务，模型性能获得大幅提升。</details></td></tr>
<tr><td>2026.03.04</td><td><a href="https://arxiv.org/pdf/2510.07181">TIGeR: Tool-Integrated Geometric Reasoning in Vision-Language Models for Robotics</a><details><summary>摘要</summary>针对视觉语言模型在机器人任务中几何推理精度不足、无法利用深度与标定等度量信息的问题，论文提出TIGeR框架，将模型从感知估计器转变为可通过外部工具执行精确计算的几何计算机。<br>
◆ 方法核心是让模型识别几何推理需求、生成计算代码并调用专用库完成精确运算，而非在神经网络内部强行内化复杂几何操作。<br>
◆ 构建了TIGeR-300K数据集，覆盖点变换、位姿估计与空间兼容性验证，包含工具调用序列与中间计算过程。<br>
◆ 采用监督微调加强化微调的两阶段训练流程，并提出分层奖励设计以优化工具调用行为。<br>
◆ 在几何推理基准上取得SOTA性能，并在真实机器人操作任务中实现厘米级精度。</details></td></tr>
<tr><td>2026.03.02</td><td><a href="https://arxiv.org/pdf/2509.24385">Vid-LLM: A Compact Video-based 3D Multimodal LLM with Reconstruction-Reasoning Synergy</a><details><summary>摘要</summary>本文针对现有3D多模态大模型依赖3D数据输入、可扩展性与泛化性受限的问题，提出Vid-LLM，一种直接处理视频输入而无需外部3D数据的紧凑型3D多模态大模型。<br>
◆ 方法上直接利用几何先验提升场景感知性能，实现重建与推理的协同。<br>
◆ 设计跨任务适配器CTA模块，将3D几何先验与视觉语言表示紧凑对齐。<br>
◆ 引入度量深度模型，从重建结果中恢复真实尺度几何，保证几何一致性与完整性。<br>
◆ 采用两阶段蒸馏优化策略微调模型，实现快速收敛并稳定训练。<br>
◆ 在3D问答、3D密集描述和3D视觉定位等多项基准上验证了有效性，展现优越的多任务能力。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-02">2026-02 · 3 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 3 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06041">Predicting Camera Pose from Perspective Descriptions for Spatial Reasoning</a><p>论文针对多模态大模型在多视角空间推理中难以建立跨视角3D一致理解并推理新视角的问题，提出姿态感知多图框架CAMCUE，以相机姿态作为跨视角融合与新视角推理的显式几何锚点。<br>
◆ 将每个视角的姿态注入视觉token，实现姿态感知的跨视角特征融合。<br>
◆ 将自然语言视角描述直接定位到目标相机姿态，避免测试时耗时的搜索匹配。<br>
◆ 生成姿态条件下的想象目标视图，辅助回答视角转换问题。<br>
◆ 构建CAMCUE-DATA数据集，含27,668条训练和508条测试实例，并提供人工标注视角描述以评估对自然语言的泛化。<br>
◆ 总体准确率提升9.06%，从自然语言描述预测目标姿态的旋转20°内准确率超90%、平移误差在0.5阈值内，推理时间由256.6秒降至1.45秒。</p></td></tr>
<tr><td>2026.02.05</td><td><a href="https://arxiv.org/pdf/2602.05570">TangramSR: Can Vision-Language Models Reason in Continuous Geometric Space?</a><p>论文针对视觉语言模型在连续几何空间推理中的系统性失败问题，提出受人类认知启发的测试时自精炼框架TangramSR，结合上下文学习与奖励引导反馈回路来迭代优化预测。<br>
◆ 方法核心是免训练的验证器-精炼器智能体，通过递归精炼循环依据几何一致性反馈迭代修正预测，无需任何参数更新。<br>
◆ 在五类代表性视觉语言模型上的实验显示，单块任务平均IoU仅0.41，两块组合任务降至0.23，远低于儿童水平。<br>
◆ 通过上下文学习与奖励反馈循环的测试时自精炼，中等三角形案例的IoU从0.63提升至0.932。<br>
◆ 该工作证明引入人类启发的迭代精炼机制能显著增强视觉语言模型的连续几何推理能力，推动自改进AI从理论走向实践。</p></td></tr>
<tr><td>2026.02.03</td><td><a href="https://arxiv.org/pdf/2602.03361">Z3D: Zero-Shot 3D Visual Grounding from Images</a> · <a href="https://github.com/col14m/z3d">代码</a><p>本文针对仅依赖多视角图像、无需几何监督或物体先验的零样本3D视觉定位问题，提出通用定位流程Z3D。<br>
◆ 方法可灵活处理多视角图像，并可选择性地融合相机位姿与深度图。<br>
◆ 识别出先前零样本方法导致性能显著下降的关键瓶颈，并针对性地加以解决。<br>
◆ 采用最先进的零样本3D实例分割方法生成高质量3D边界框候选。<br>
◆ 通过基于提示的分割进行高级推理，充分利用现代视觉语言模型的全部能力。<br>
◆ 在ScanRefer和Nr3D基准上实验表明，该方法在零样本方法中达到最先进性能。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06041">Predicting Camera Pose from Perspective Descriptions for Spatial Reasoning</a><details><summary>摘要</summary>论文针对多模态大模型在多视角空间推理中难以建立跨视角3D一致理解并推理新视角的问题，提出姿态感知多图框架CAMCUE，以相机姿态作为跨视角融合与新视角推理的显式几何锚点。<br>
◆ 将每个视角的姿态注入视觉token，实现姿态感知的跨视角特征融合。<br>
◆ 将自然语言视角描述直接定位到目标相机姿态，避免测试时耗时的搜索匹配。<br>
◆ 生成姿态条件下的想象目标视图，辅助回答视角转换问题。<br>
◆ 构建CAMCUE-DATA数据集，含27,668条训练和508条测试实例，并提供人工标注视角描述以评估对自然语言的泛化。<br>
◆ 总体准确率提升9.06%，从自然语言描述预测目标姿态的旋转20°内准确率超90%、平移误差在0.5阈值内，推理时间由256.6秒降至1.45秒。</details></td></tr>
<tr><td>2026.02.05</td><td><a href="https://arxiv.org/pdf/2602.05570">TangramSR: Can Vision-Language Models Reason in Continuous Geometric Space?</a><details><summary>摘要</summary>论文针对视觉语言模型在连续几何空间推理中的系统性失败问题，提出受人类认知启发的测试时自精炼框架TangramSR，结合上下文学习与奖励引导反馈回路来迭代优化预测。<br>
◆ 方法核心是免训练的验证器-精炼器智能体，通过递归精炼循环依据几何一致性反馈迭代修正预测，无需任何参数更新。<br>
◆ 在五类代表性视觉语言模型上的实验显示，单块任务平均IoU仅0.41，两块组合任务降至0.23，远低于儿童水平。<br>
◆ 通过上下文学习与奖励反馈循环的测试时自精炼，中等三角形案例的IoU从0.63提升至0.932。<br>
◆ 该工作证明引入人类启发的迭代精炼机制能显著增强视觉语言模型的连续几何推理能力，推动自改进AI从理论走向实践。</details></td></tr>
<tr><td>2026.02.03</td><td><a href="https://arxiv.org/pdf/2602.03361">Z3D: Zero-Shot 3D Visual Grounding from Images</a> · <a href="https://github.com/col14m/z3d">代码</a><details><summary>摘要</summary>本文针对仅依赖多视角图像、无需几何监督或物体先验的零样本3D视觉定位问题，提出通用定位流程Z3D。<br>
◆ 方法可灵活处理多视角图像，并可选择性地融合相机位姿与深度图。<br>
◆ 识别出先前零样本方法导致性能显著下降的关键瓶颈，并针对性地加以解决。<br>
◆ 采用最先进的零样本3D实例分割方法生成高质量3D边界框候选。<br>
◆ 通过基于提示的分割进行高级推理，充分利用现代视觉语言模型的全部能力。<br>
◆ 在ScanRefer和Nr3D基准上实验表明，该方法在零样本方法中达到最先进性能。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-01">2026-01 · 2 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 2 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.01.28</td><td><a href="https://arxiv.org/pdf/2509.09332">OmniEVA: Embodied Versatile Planner via Task-Adaptive 3D-Grounded and Embodiment-aware Reasoning</a><p>OmniEVA针对现有MLLM具身系统存在的几何适应性不足与具身约束缺失两大问题，提出了一种通过任务自适应3D grounding和具身感知推理实现多功能具身规划的方法。<br>
◆ 提出任务自适应3D grounding机制，通过门控路由器根据上下文需求对3D融合进行显式选择性调控，实现面向多样具身任务的上下文感知3D定位。<br>
◆ 提出具身感知推理框架，将任务目标与具身约束共同纳入推理循环，使规划决策兼具目标导向性与实际可执行性。<br>
◆ 在多个具身推理任务上取得最先进的通用具身推理性能。<br>
◆ 在广泛下游场景中展现出强泛化能力，并通过所提出的基础任务与复合任务基准验证了其稳健且多功能的规划能力。</p></td></tr>
<tr><td>2026.01.16</td><td><a href="https://arxiv.org/pdf/2601.11442">Map2Thought: Explicit 3D Spatial Reasoning via Metric Cognitive Maps</a><p>论文针对3D视觉语言模型缺乏显式可解释空间推理的问题，提出Map2Thought框架，通过度量认知地图与认知思维链实现可解释的3D空间推理。<br>
◆ 提出Metric-CogMap统一空间表征，融合离散网格用于关系推理与连续度量尺度表示用于精确几何理解。<br>
◆ 提出Cog-CoT在Metric-CogMap基础上通过向量运算、包围盒距离和遮挡感知外观顺序等确定性操作进行显式几何推理，生成可解释的推理轨迹。<br>
◆ 实验表明该方法仅用一半监督数据即达59.9%准确率，接近全数据训练的60.9%基线。<br>
◆ 在VSI-Bench上于10%、25%、50%训练子集下分别持续超越最先进方法5.3%、4.8%和4.0%。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.01.28</td><td><a href="https://arxiv.org/pdf/2509.09332">OmniEVA: Embodied Versatile Planner via Task-Adaptive 3D-Grounded and Embodiment-aware Reasoning</a><details><summary>摘要</summary>OmniEVA针对现有MLLM具身系统存在的几何适应性不足与具身约束缺失两大问题，提出了一种通过任务自适应3D grounding和具身感知推理实现多功能具身规划的方法。<br>
◆ 提出任务自适应3D grounding机制，通过门控路由器根据上下文需求对3D融合进行显式选择性调控，实现面向多样具身任务的上下文感知3D定位。<br>
◆ 提出具身感知推理框架，将任务目标与具身约束共同纳入推理循环，使规划决策兼具目标导向性与实际可执行性。<br>
◆ 在多个具身推理任务上取得最先进的通用具身推理性能。<br>
◆ 在广泛下游场景中展现出强泛化能力，并通过所提出的基础任务与复合任务基准验证了其稳健且多功能的规划能力。</details></td></tr>
<tr><td>2026.01.16</td><td><a href="https://arxiv.org/pdf/2601.11442">Map2Thought: Explicit 3D Spatial Reasoning via Metric Cognitive Maps</a><details><summary>摘要</summary>论文针对3D视觉语言模型缺乏显式可解释空间推理的问题，提出Map2Thought框架，通过度量认知地图与认知思维链实现可解释的3D空间推理。<br>
◆ 提出Metric-CogMap统一空间表征，融合离散网格用于关系推理与连续度量尺度表示用于精确几何理解。<br>
◆ 提出Cog-CoT在Metric-CogMap基础上通过向量运算、包围盒距离和遮挡感知外观顺序等确定性操作进行显式几何推理，生成可解释的推理轨迹。<br>
◆ 实验表明该方法仅用一半监督数据即达59.9%准确率，接近全数据训练的60.9%基线。<br>
◆ 在VSI-Bench上于10%、25%、50%训练子集下分别持续超越最先进方法5.3%、4.8%和4.0%。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-12">2025-12 · 5 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 5 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.12.25</td><td><a href="https://arxiv.org/pdf/2512.21641">TrackTeller: Temporal Multimodal 3D Grounding for Behavior-Dependent Object References</a><p>本文针对动态3D驾驶场景中依赖近期运动或短期交互的行为指代对象难以仅凭静态外观与几何解析的问题，提出TrackTeller时序多模态3D grounding框架，统一融合LiDAR-图像、语言条件解码与时序推理。<br>
◆ 构建与文本语义对齐的共享UniScene表示，实现LiDAR与图像融合的场景级语义统一。<br>
◆ 生成语言感知的3D候选提案，将自然语言指代直接映射到三维候选对象。<br>
◆ 利用运动历史和短期动态信息对grounding决策进行时序精化，从而解析行为相关指代。<br>
◆ 在NuPrompt基准上持续优于强基线，平均多目标跟踪准确率相对提升70%。<br>
◆ 虚警频率降低3.15至3.4倍，验证了时序多模态融合对语言grounding跟踪的有效性。</p></td></tr>
<tr><td>2025.12.10</td><td><a href="https://arxiv.org/pdf/2512.09215">View-on-Graph: Zero-shot 3D Visual Grounding via Vision-Language Reasoning on Scene Graphs</a><p>本文针对零样本3D视觉定位中现有VLM+SI范式将空间信息编码为纠缠视觉输入、难以有效利用空间语义关系的问题，提出VLM x SI新范式及View-on-Graph方法。<br>
◆ 将3D空间信息外化为多模态多层场景图，使VLM能按需增量检索所需线索，而非一次性处理混杂视觉线索。<br>
◆ VLM作为主动智能体在场景图上选择性访问必要线索并逐步推理，降低推理难度并生成透明可解释的定位轨迹。<br>
◆ 通过结构化场景图组织3D上下文，提升空间与语义连贯性，避免密集纠缠视觉输入对VLM推理的干扰。<br>
◆ 主动探索场景图自然产生逐步推理痕迹，实现可解释的零样本3D视觉定位。<br>
◆ 大量实验表明VoG达到零样本3DVG最先进性能，验证结构化场景探索是推进零样本3DVG的有效策略。</p></td></tr>
<tr><td>2025.12.09</td><td><a href="https://arxiv.org/pdf/2512.08860">Tri-Bench: Stress-Testing VLM Reliability on Spatial Reasoning under Camera Tilt and Object Interference</a><p>本文针对视觉语言模型在真实场景变化下几何推理可靠性不足的问题，提出Tri-Bench基准，用平面三角形问题隔离相对几何推理，并施加相机倾斜与物体干扰两类压力因素进行评测。<br>
◆ 构建了紧凑的三角形推理基准，覆盖二值与连续目标共六类简单任务，并设计固定提示词含方框护栏以测试可验证性与可控性。<br>
◆ 评测四个近期VLM发现总体3D真值准确率仅约69%（最高75%、最低64%），而同一回答与图像平面2D投影更吻合，平均约72%。<br>
◆ 四个模型在少数形状类别（等边、等腰、直角三角形）上准确率均跌至约0%，显示严重的类别偏置。<br>
◆ 相机倾斜使整体准确率下降约4.1%，表明模型未能利用提示中显式的参考系线索而默认依赖2D图像平面线索。<br>
◆ 物体干扰对VLM准确率无显著影响，说明场景上下文干扰并非主要失效来源。</p></td></tr>
<tr><td>2025.12.01</td><td><a href="https://arxiv.org/pdf/2512.01223">S$^2$-MLLM: Boosting Spatial Reasoning Capability of MLLMs for 3D Visual Grounding with Structural Guidance</a><p>本文针对现有MLLM在3D视觉定位中依赖视角相关点云渲染导致效率低、空间推理受限的问题，提出S²-MLLM框架，通过隐式空间推理增强MLLM的3D空间理解能力。<br>
◆ 提出空间引导策略，利用前馈3D重建的结构感知能力，使模型在训练中习得3D结构理解，从而无需低效点云重建即可隐式推理3D场景。<br>
◆ 设计结构增强模块（SE），先通过视图内与视图间注意力捕捉视图内依赖和跨视图对应关系。<br>
◆ SE进一步融合多级位置编码，将视觉表征与空间位置及视角信息关联，实现更准确的结构理解。<br>
◆ 在ScanRefer、Nr3D和Sr3D数据集上取得显著优于现有方法的性能，同时兼顾泛化性与效率。<br>
◆ 整体框架统一了性能、泛化与效率，为MLLM的3D视觉定位提供了高效隐式推理新思路。</p></td></tr>
<tr><td>2025.12.01</td><td><a href="https://arxiv.org/pdf/2511.01755">3EED: Ground Everything Everywhere in 3D</a><p>针对现有3D视觉定位基准局限于室内、单平台和小规模的问题，本文提出3EED，一个涵盖车辆、无人机和四足平台RGB与LiDAR数据的多平台多模态3D定位基准。<br>
◆ 数据集包含超过128,000个物体和22,000条经验证的指代表达，覆盖多样户外场景，规模达现有数据集的10倍。<br>
◆ 提出可扩展标注流程，结合视觉语言模型提示与人工验证，确保高质量空间定位标注。<br>
◆ 提出平台感知归一化和跨模态对齐技术以支持跨平台学习，并建立域内与跨平台评测协议。<br>
◆ 实验揭示显著性能差距，凸显通用3D定位的挑战与机遇。<br>
◆ 数据集与评测工具包已公开发布，推动语言驱动的3D具身感知研究。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.12.25</td><td><a href="https://arxiv.org/pdf/2512.21641">TrackTeller: Temporal Multimodal 3D Grounding for Behavior-Dependent Object References</a><details><summary>摘要</summary>本文针对动态3D驾驶场景中依赖近期运动或短期交互的行为指代对象难以仅凭静态外观与几何解析的问题，提出TrackTeller时序多模态3D grounding框架，统一融合LiDAR-图像、语言条件解码与时序推理。<br>
◆ 构建与文本语义对齐的共享UniScene表示，实现LiDAR与图像融合的场景级语义统一。<br>
◆ 生成语言感知的3D候选提案，将自然语言指代直接映射到三维候选对象。<br>
◆ 利用运动历史和短期动态信息对grounding决策进行时序精化，从而解析行为相关指代。<br>
◆ 在NuPrompt基准上持续优于强基线，平均多目标跟踪准确率相对提升70%。<br>
◆ 虚警频率降低3.15至3.4倍，验证了时序多模态融合对语言grounding跟踪的有效性。</details></td></tr>
<tr><td>2025.12.10</td><td><a href="https://arxiv.org/pdf/2512.09215">View-on-Graph: Zero-shot 3D Visual Grounding via Vision-Language Reasoning on Scene Graphs</a><details><summary>摘要</summary>本文针对零样本3D视觉定位中现有VLM+SI范式将空间信息编码为纠缠视觉输入、难以有效利用空间语义关系的问题，提出VLM x SI新范式及View-on-Graph方法。<br>
◆ 将3D空间信息外化为多模态多层场景图，使VLM能按需增量检索所需线索，而非一次性处理混杂视觉线索。<br>
◆ VLM作为主动智能体在场景图上选择性访问必要线索并逐步推理，降低推理难度并生成透明可解释的定位轨迹。<br>
◆ 通过结构化场景图组织3D上下文，提升空间与语义连贯性，避免密集纠缠视觉输入对VLM推理的干扰。<br>
◆ 主动探索场景图自然产生逐步推理痕迹，实现可解释的零样本3D视觉定位。<br>
◆ 大量实验表明VoG达到零样本3DVG最先进性能，验证结构化场景探索是推进零样本3DVG的有效策略。</details></td></tr>
<tr><td>2025.12.09</td><td><a href="https://arxiv.org/pdf/2512.08860">Tri-Bench: Stress-Testing VLM Reliability on Spatial Reasoning under Camera Tilt and Object Interference</a><details><summary>摘要</summary>本文针对视觉语言模型在真实场景变化下几何推理可靠性不足的问题，提出Tri-Bench基准，用平面三角形问题隔离相对几何推理，并施加相机倾斜与物体干扰两类压力因素进行评测。<br>
◆ 构建了紧凑的三角形推理基准，覆盖二值与连续目标共六类简单任务，并设计固定提示词含方框护栏以测试可验证性与可控性。<br>
◆ 评测四个近期VLM发现总体3D真值准确率仅约69%（最高75%、最低64%），而同一回答与图像平面2D投影更吻合，平均约72%。<br>
◆ 四个模型在少数形状类别（等边、等腰、直角三角形）上准确率均跌至约0%，显示严重的类别偏置。<br>
◆ 相机倾斜使整体准确率下降约4.1%，表明模型未能利用提示中显式的参考系线索而默认依赖2D图像平面线索。<br>
◆ 物体干扰对VLM准确率无显著影响，说明场景上下文干扰并非主要失效来源。</details></td></tr>
<tr><td>2025.12.01</td><td><a href="https://arxiv.org/pdf/2512.01223">S$^2$-MLLM: Boosting Spatial Reasoning Capability of MLLMs for 3D Visual Grounding with Structural Guidance</a><details><summary>摘要</summary>本文针对现有MLLM在3D视觉定位中依赖视角相关点云渲染导致效率低、空间推理受限的问题，提出S²-MLLM框架，通过隐式空间推理增强MLLM的3D空间理解能力。<br>
◆ 提出空间引导策略，利用前馈3D重建的结构感知能力，使模型在训练中习得3D结构理解，从而无需低效点云重建即可隐式推理3D场景。<br>
◆ 设计结构增强模块（SE），先通过视图内与视图间注意力捕捉视图内依赖和跨视图对应关系。<br>
◆ SE进一步融合多级位置编码，将视觉表征与空间位置及视角信息关联，实现更准确的结构理解。<br>
◆ 在ScanRefer、Nr3D和Sr3D数据集上取得显著优于现有方法的性能，同时兼顾泛化性与效率。<br>
◆ 整体框架统一了性能、泛化与效率，为MLLM的3D视觉定位提供了高效隐式推理新思路。</details></td></tr>
<tr><td>2025.12.01</td><td><a href="https://arxiv.org/pdf/2511.01755">3EED: Ground Everything Everywhere in 3D</a><details><summary>摘要</summary>针对现有3D视觉定位基准局限于室内、单平台和小规模的问题，本文提出3EED，一个涵盖车辆、无人机和四足平台RGB与LiDAR数据的多平台多模态3D定位基准。<br>
◆ 数据集包含超过128,000个物体和22,000条经验证的指代表达，覆盖多样户外场景，规模达现有数据集的10倍。<br>
◆ 提出可扩展标注流程，结合视觉语言模型提示与人工验证，确保高质量空间定位标注。<br>
◆ 提出平台感知归一化和跨模态对齐技术以支持跨平台学习，并建立域内与跨平台评测协议。<br>
◆ 实验揭示显著性能差距，凸显通用3D定位的挑战与机遇。<br>
◆ 数据集与评测工具包已公开发布，推动语言驱动的3D具身感知研究。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-10">2025-10 · 4 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 4 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.10.28</td><td><a href="https://arxiv.org/pdf/2506.04897">From Objects to Anywhere: A Holistic Benchmark for Multi-level Visual Grounding in 3D Scenes</a><p>论文针对3D视觉定位局限于物体级、缺乏对场景中任意空间指代表达的评估问题，提出了Anywhere3D-Bench这一涵盖多层级3D视觉定位的整体基准。<br>
◆ 构建了包含2,886对指代表达-3D边界框的基准，覆盖人类活动区域、物体之外的空置空间、场景中单个物体以及细粒度物体部件四个定位层级。<br>
◆ 系统评估了多种当前最优的3D视觉定位方法以及大语言模型和多模态大模型在该基准上的表现。<br>
◆ 实验发现空间级和部件级定位挑战最大：空间级需要建模3D空间中的距离与空间关系等综合空间推理能力，部件级需要细粒度的物体组成感知能力。<br>
◆ 即使表现最好的Google Gemini-2.5-Pro和OpenAI o3，在空间级任务上准确率仅约30%、部件级约40%，显著低于区域级和物体级任务。<br>
◆ 结果揭示了当前模型在理解和推理物体级语义之外的3D场景能力上存在关键缺口。</p></td></tr>
<tr><td>2025.10.20</td><td><a href="https://arxiv.org/pdf/2510.18054">HouseTour: A Virtual Real Estate A(I)gent</a><p>本文提出HouseTour，旨在从现有3D空间的图像集合中生成空间感知的相机轨迹与自然语言摘要，解决现有视觉语言模型几何推理能力不足的问题。<br>
◆ 方法核心是利用扩散过程在已知相机位姿约束下生成平滑视频轨迹，并将轨迹信息融入VLM以实现3D grounding的描述生成。<br>
◆ 采用3D Gaussian splatting沿轨迹渲染新视角以合成最终视频，实现高质量视频创建。<br>
◆ 发布了HouseTour数据集，包含1200多个带相机位姿、3D重建和房产描述的房屋导览视频，支撑该任务研究。<br>
◆ 实验表明将3D相机轨迹纳入文本生成过程可优于各任务独立处理的方法，并提出了新的联合评估指标以衡量端到端性能。<br>
◆ 该工作可实现无需专业设备与技能的自动化专业级房产与旅游视频生成。</p></td></tr>
<tr><td>2025.10.19</td><td><a href="https://arxiv.org/pdf/2510.17034">Where, Not What: Compelling Video LLMs to Learn Geometric Causality for 3D-Grounding</a><p>本文针对多模态3D定位中视觉语言模型存在严重“2D语义偏差”、过度依赖2D图像特征而忽视3D几何输入的问题，提出名为What-Where表示重构（W2R2）的训练框架，通过解耦表示学习和针对性捷径抑制来重塑模型内部空间。<br>
◆ 该方法将2D特征指定为“What”语义识别的语义信标，将3D特征指定为“Where”定位的空间锚点，实现精确3D定位且无需修改推理架构。<br>
◆ 核心组件包括双目标损失函数，其中对齐损失用适配的交叉熵监督融合预测以促进多模态协同。<br>
◆ 伪标签损失通过基于间隔的机制惩罚过度有效的2D主导伪输出，从而抑制模型走捷径。<br>
◆ 在ScanRefer和ScanQA数据集上的实验表明，W2R2显著提升了定位精度和鲁棒性，尤其在杂乱户外场景中效果突出。</p></td></tr>
<tr><td>2025.10.14</td><td><a href="https://arxiv.org/pdf/2504.08307">DSM: Constructing a Diverse Semantic Map for 3D Visual Grounding</a><p>本文针对现有3D视觉定位方法或仅依赖几何视觉线索、或缺乏复杂推理所需多维属性的问题，提出多样化语义地图（DSM）框架，用VLM衍生的外观、物理属性和可供性等语义丰富几何模型。<br>
◆ 核心创新是DSM场景表示：通过时序滑动窗口融合多视角观测在线构建，形成持久且全面的世界模型。<br>
◆ 提出DSM-Grounding新范式，将定位从自由形式的VLM查询转变为语义丰富地图上的结构化推理，显著提升准确性与可解释性。<br>
◆ 在ScanRefer基准上取得IoU@0.5总体准确率59.06%的最优结果，超越其他方法10%。<br>
◆ 语义分割任务中DSM达到67.93%的F-mIoU，优于包括特权基线在内的所有对比方法。<br>
◆ 在实体机器人上成功部署于复杂导航与抓取任务，验证了框架在真实场景中的实用价值。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.10.28</td><td><a href="https://arxiv.org/pdf/2506.04897">From Objects to Anywhere: A Holistic Benchmark for Multi-level Visual Grounding in 3D Scenes</a><details><summary>摘要</summary>论文针对3D视觉定位局限于物体级、缺乏对场景中任意空间指代表达的评估问题，提出了Anywhere3D-Bench这一涵盖多层级3D视觉定位的整体基准。<br>
◆ 构建了包含2,886对指代表达-3D边界框的基准，覆盖人类活动区域、物体之外的空置空间、场景中单个物体以及细粒度物体部件四个定位层级。<br>
◆ 系统评估了多种当前最优的3D视觉定位方法以及大语言模型和多模态大模型在该基准上的表现。<br>
◆ 实验发现空间级和部件级定位挑战最大：空间级需要建模3D空间中的距离与空间关系等综合空间推理能力，部件级需要细粒度的物体组成感知能力。<br>
◆ 即使表现最好的Google Gemini-2.5-Pro和OpenAI o3，在空间级任务上准确率仅约30%、部件级约40%，显著低于区域级和物体级任务。<br>
◆ 结果揭示了当前模型在理解和推理物体级语义之外的3D场景能力上存在关键缺口。</details></td></tr>
<tr><td>2025.10.20</td><td><a href="https://arxiv.org/pdf/2510.18054">HouseTour: A Virtual Real Estate A(I)gent</a><details><summary>摘要</summary>本文提出HouseTour，旨在从现有3D空间的图像集合中生成空间感知的相机轨迹与自然语言摘要，解决现有视觉语言模型几何推理能力不足的问题。<br>
◆ 方法核心是利用扩散过程在已知相机位姿约束下生成平滑视频轨迹，并将轨迹信息融入VLM以实现3D grounding的描述生成。<br>
◆ 采用3D Gaussian splatting沿轨迹渲染新视角以合成最终视频，实现高质量视频创建。<br>
◆ 发布了HouseTour数据集，包含1200多个带相机位姿、3D重建和房产描述的房屋导览视频，支撑该任务研究。<br>
◆ 实验表明将3D相机轨迹纳入文本生成过程可优于各任务独立处理的方法，并提出了新的联合评估指标以衡量端到端性能。<br>
◆ 该工作可实现无需专业设备与技能的自动化专业级房产与旅游视频生成。</details></td></tr>
<tr><td>2025.10.19</td><td><a href="https://arxiv.org/pdf/2510.17034">Where, Not What: Compelling Video LLMs to Learn Geometric Causality for 3D-Grounding</a><details><summary>摘要</summary>本文针对多模态3D定位中视觉语言模型存在严重“2D语义偏差”、过度依赖2D图像特征而忽视3D几何输入的问题，提出名为What-Where表示重构（W2R2）的训练框架，通过解耦表示学习和针对性捷径抑制来重塑模型内部空间。<br>
◆ 该方法将2D特征指定为“What”语义识别的语义信标，将3D特征指定为“Where”定位的空间锚点，实现精确3D定位且无需修改推理架构。<br>
◆ 核心组件包括双目标损失函数，其中对齐损失用适配的交叉熵监督融合预测以促进多模态协同。<br>
◆ 伪标签损失通过基于间隔的机制惩罚过度有效的2D主导伪输出，从而抑制模型走捷径。<br>
◆ 在ScanRefer和ScanQA数据集上的实验表明，W2R2显著提升了定位精度和鲁棒性，尤其在杂乱户外场景中效果突出。</details></td></tr>
<tr><td>2025.10.14</td><td><a href="https://arxiv.org/pdf/2504.08307">DSM: Constructing a Diverse Semantic Map for 3D Visual Grounding</a><details><summary>摘要</summary>本文针对现有3D视觉定位方法或仅依赖几何视觉线索、或缺乏复杂推理所需多维属性的问题，提出多样化语义地图（DSM）框架，用VLM衍生的外观、物理属性和可供性等语义丰富几何模型。<br>
◆ 核心创新是DSM场景表示：通过时序滑动窗口融合多视角观测在线构建，形成持久且全面的世界模型。<br>
◆ 提出DSM-Grounding新范式，将定位从自由形式的VLM查询转变为语义丰富地图上的结构化推理，显著提升准确性与可解释性。<br>
◆ 在ScanRefer基准上取得IoU@0.5总体准确率59.06%的最优结果，超越其他方法10%。<br>
◆ 语义分割任务中DSM达到67.93%的F-mIoU，优于包括特权基线在内的所有对比方法。<br>
◆ 在实体机器人上成功部署于复杂导航与抓取任务，验证了框架在真实场景中的实用价值。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-09">2025-09 · 2 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 2 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.09.12</td><td><a href="https://arxiv.org/pdf/2503.08336">Talk2PC: Enhancing 3D Visual Grounding through LiDAR and Radar Point Clouds Fusion for Autonomous Driving</a> · <a href="https://github.com/GuanRunwei/TPCNet">代码</a><p>本文针对现有3D视觉定位主要依赖2D视觉语言模型、缺乏深度与运动信息的问题，提出TPCNet，首次以提示引导的点云传感器组合范式融合激光雷达与4D毫米波雷达实现室外3D视觉定位。<br>
◆ 创新性地将激光雷达的细粒度3D几何信息与4D毫米波雷达的速度、运动趋势和反射强度相结合，为自然语言查询提供更灵活的定位条件。<br>
◆ 设计两阶段异构模态自适应融合范式，先通过双向智能体交叉注意力（BACA）用文本特征查询两类传感器特征，再以动态门控图融合（DGGF）模块定位查询关注的感兴趣区域。<br>
◆ 提出基于距自车最近物体边缘的C3D-RECHead，进一步提升定位精度。<br>
◆ 在Talk2Radar和Talk2Car数据集上取得最先进性能，验证了模型及各模块的有效性，并开源代码。</p></td></tr>
<tr><td>2025.09.08</td><td><a href="https://arxiv.org/pdf/2503.13111">MM-Spatial: Exploring 3D Spatial Understanding in Multimodal LLMs</a><p>本文针对多模态大模型在3D空间推理上的不足，利用大规模高质量室内3D场景数据与开放集标注，提出新的监督微调数据集和评测基准。<br>
◆ 构建Cubify Anything VQA数据集，覆盖空间关系预测、度量尺寸与距离估计、3D定位等多样空间任务。<br>
◆ 基于该数据训练通用多模态模型MM-Spatial，在3D空间理解基准（含自建基准）上取得最先进性能。<br>
◆ 引入度量深度和多视角输入可进一步提升3D理解效果。<br>
◆ 仅靠数据即可使模型获得与专用单目深度估计模型相当的深度感知能力。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.09.12</td><td><a href="https://arxiv.org/pdf/2503.08336">Talk2PC: Enhancing 3D Visual Grounding through LiDAR and Radar Point Clouds Fusion for Autonomous Driving</a> · <a href="https://github.com/GuanRunwei/TPCNet">代码</a><details><summary>摘要</summary>本文针对现有3D视觉定位主要依赖2D视觉语言模型、缺乏深度与运动信息的问题，提出TPCNet，首次以提示引导的点云传感器组合范式融合激光雷达与4D毫米波雷达实现室外3D视觉定位。<br>
◆ 创新性地将激光雷达的细粒度3D几何信息与4D毫米波雷达的速度、运动趋势和反射强度相结合，为自然语言查询提供更灵活的定位条件。<br>
◆ 设计两阶段异构模态自适应融合范式，先通过双向智能体交叉注意力（BACA）用文本特征查询两类传感器特征，再以动态门控图融合（DGGF）模块定位查询关注的感兴趣区域。<br>
◆ 提出基于距自车最近物体边缘的C3D-RECHead，进一步提升定位精度。<br>
◆ 在Talk2Radar和Talk2Car数据集上取得最先进性能，验证了模型及各模块的有效性，并开源代码。</details></td></tr>
<tr><td>2025.09.08</td><td><a href="https://arxiv.org/pdf/2503.13111">MM-Spatial: Exploring 3D Spatial Understanding in Multimodal LLMs</a><details><summary>摘要</summary>本文针对多模态大模型在3D空间推理上的不足，利用大规模高质量室内3D场景数据与开放集标注，提出新的监督微调数据集和评测基准。<br>
◆ 构建Cubify Anything VQA数据集，覆盖空间关系预测、度量尺寸与距离估计、3D定位等多样空间任务。<br>
◆ 基于该数据训练通用多模态模型MM-Spatial，在3D空间理解基准（含自建基准）上取得最先进性能。<br>
◆ 引入度量深度和多视角输入可进一步提升3D理解效果。<br>
◆ 仅靠数据即可使模型获得与专用单目深度估计模型相当的深度感知能力。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-08">2025-08 · 6 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 6 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.08.30</td><td><a href="https://arxiv.org/pdf/2509.00465">Embodied Spatial Intelligence: from Implicit Scene Modeling to Spatial Reasoning</a><p>该论文提出“具身空间智能”概念，旨在解决机器人依据自然语言指令在真实世界中感知与行动的难题，主要方法是从场景表征与空间推理两个维度弥合大语言模型与物理具身之间的鸿沟。<br>
◆ 在感知层面，利用隐式神经模型构建鲁棒、可扩展且精确的场景表征，涵盖自监督相机标定、高保真深度场生成和大规模场景重建三项贡献。<br>
◆ 在空间推理层面，提出新颖的导航基准测试，用于评估大语言模型的空间能力。<br>
◆ 提出将语言 grounding 到三维空间的方法，增强模型对空间关系的理解。<br>
◆ 引入状态反馈机制，改善长时程决策中的空间推理表现。<br>
◆ 整体工作为机器人稳健感知环境并智能执行复杂语言指令奠定了基础。</p></td></tr>
<tr><td>2025.08.28</td><td><a href="https://arxiv.org/pdf/2508.20758">SeqVLM: Proposal-Guided Multi-View Sequences Reasoning via VLM for Zero-Shot 3D Visual Grounding</a> · <a href="https://github.com/JiawLin/SeqVLM">代码</a><p>本文针对零样本3D视觉定位中单视图推理空间受限及上下文缺失与细节退化的问题，提出SeqVLM框架，利用带空间信息的多视图真实场景图像进行目标物体推理。<br>
◆ 通过3D语义分割网络生成3D实例提案，并经语义过滤仅保留语义相关候选，减少无关干扰。<br>
◆ 提出提案引导的多视图投影策略，将候选提案投影到真实场景图像序列，在点云转图像过程中保留空间关系与上下文细节。<br>
◆ 设计动态调度机制，迭代处理序列查询提示，缓解VLM计算过载并发挥其跨模态推理能力识别文本指定物体。<br>
◆ 在ScanRefer和Nr3D基准上取得零样本最优性能，Acc@0.25分别达55.6%和53.2%，较此前方法提升4.0%和5.2%。<br>
◆ 推动了3D视觉定位向更强泛化性与真实场景适用性发展。</p></td></tr>
<tr><td>2025.08.28</td><td><a href="https://arxiv.org/pdf/2502.01401">Language-to-Space Programming for Training-Free 3D Visual Grounding</a><p>论文针对训练无关3D视觉定位中LLM/VLM方法耗时长、token成本高或精度不足的问题，提出语言到空间编程方法LaSP，通过LLM生成代码分析物体间3D空间关系实现免训练定位。<br>
◆ 方法核心是引入LLM生成的代码来解析3D空间关系，替代直接推理，提升空间关系理解能力。<br>
◆ 设计了自动评估与优化代码的流水线，对生成的代码进行迭代筛选和改进，保证定位质量。<br>
◆ 在Nr3D基准上达到52.9%准确率，位居训练无关方法前列。<br>
◆ 大幅降低定位时间和token消耗，在性能与效率之间取得较好平衡。</p></td></tr>
<tr><td>2025.08.26</td><td><a href="https://arxiv.org/pdf/2508.19165">Dual Enhancement on 3D Vision-Language Perception for Monocular 3D Visual Grounding</a><p>本文针对单目3D视觉定位中预训练语言模型对文本数值量纲不敏感、3D理解薄弱的问题，提出3D文本增强与文本引导几何增强两种方法以提升3D感知能力。<br>
◆ 发现文本嵌入对数值大小敏感却忽略测量单位，等距映射不同单位会导致性能严重下降，揭示语言模型3D理解不足。<br>
◆ 提出3D文本增强（3DTE）预处理方法，通过增强文本查询中距离描述符的多样性，改善模型对不同单位映射关系的理解。<br>
◆ 提出文本引导几何增强（TGE）模块，将基础文本特征投影到几何一致空间，再用增强后的文本特征精确引导几何特征注意力。<br>
◆ 在Mono3DRefer数据集上通过大量对比与消融实验验证，方法显著优于先前工作，在Far场景取得11.94%的准确率提升并达到新SOTA。</p></td></tr>
<tr><td>2025.08.26</td><td><a href="https://arxiv.org/pdf/2312.09625">Weakly-Supervised 3D Visual Grounding based on Visual Language Alignment</a><p>本文针对3D视觉定位中需大量边界框标注的问题，提出弱监督方法3D-VLA，基于视觉语言对齐实现文本到3D目标的定位。<br>
◆ 利用大规模视觉语言模型对齐文本与2D图像的语义能力，结合2D图像与3D点云的自然对应关系，隐式构建文本与3D点云的对应，训练中无需细粒度框标注。<br>
◆ 推理阶段仅凭学习到的文本-3D对应即可将文本查询定位到3D目标物体，无需2D图像输入。<br>
◆ 是首个引入大规模视觉语言模型以弱监督方式研究3D视觉定位的工作。<br>
◆ 在ReferIt3D和ScanRefer数据集上的大量实验表明，该方法达到与全监督方法相当甚至更优的结果。</p></td></tr>
<tr><td>2025.08.15</td><td><a href="https://arxiv.org/pdf/2504.18684">SORT3D: Spatial Object-centric Reasoning Toolbox for Zero-Shot 3D Grounding Using Large Language Models</a> · <a href="https://github.com/nzantout/SORT3D">代码</a><p>本文针对三维环境中指代语言理解和零样本物体定位难题，提出SORT3D方法，融合二维物体属性、基于启发式的空间推理工具箱与大语言模型序列推理能力。<br>
◆ 方法利用二维数据中的丰富物体属性，结合空间关系与属性进行三维定位，无需文本到三维的训练数据即可零样本迁移到未见环境。<br>
◆ 核心创新是将启发式空间推理工具箱与LLM的序列推理能力相结合，实现以物体为中心的空间推理。<br>
◆ 在需要复杂视角依赖推理的零样本定位任务上，于两个基准测试中达到最先进性能。<br>
◆ 在两类自动驾驶车辆上实现实时运行，并验证了该方法可用于未见真实环境中的物体目标导航。<br>
◆ 系统流水线源代码已公开，促进了可复现与后续研究。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.08.30</td><td><a href="https://arxiv.org/pdf/2509.00465">Embodied Spatial Intelligence: from Implicit Scene Modeling to Spatial Reasoning</a><details><summary>摘要</summary>该论文提出“具身空间智能”概念，旨在解决机器人依据自然语言指令在真实世界中感知与行动的难题，主要方法是从场景表征与空间推理两个维度弥合大语言模型与物理具身之间的鸿沟。<br>
◆ 在感知层面，利用隐式神经模型构建鲁棒、可扩展且精确的场景表征，涵盖自监督相机标定、高保真深度场生成和大规模场景重建三项贡献。<br>
◆ 在空间推理层面，提出新颖的导航基准测试，用于评估大语言模型的空间能力。<br>
◆ 提出将语言 grounding 到三维空间的方法，增强模型对空间关系的理解。<br>
◆ 引入状态反馈机制，改善长时程决策中的空间推理表现。<br>
◆ 整体工作为机器人稳健感知环境并智能执行复杂语言指令奠定了基础。</details></td></tr>
<tr><td>2025.08.28</td><td><a href="https://arxiv.org/pdf/2508.20758">SeqVLM: Proposal-Guided Multi-View Sequences Reasoning via VLM for Zero-Shot 3D Visual Grounding</a> · <a href="https://github.com/JiawLin/SeqVLM">代码</a><details><summary>摘要</summary>本文针对零样本3D视觉定位中单视图推理空间受限及上下文缺失与细节退化的问题，提出SeqVLM框架，利用带空间信息的多视图真实场景图像进行目标物体推理。<br>
◆ 通过3D语义分割网络生成3D实例提案，并经语义过滤仅保留语义相关候选，减少无关干扰。<br>
◆ 提出提案引导的多视图投影策略，将候选提案投影到真实场景图像序列，在点云转图像过程中保留空间关系与上下文细节。<br>
◆ 设计动态调度机制，迭代处理序列查询提示，缓解VLM计算过载并发挥其跨模态推理能力识别文本指定物体。<br>
◆ 在ScanRefer和Nr3D基准上取得零样本最优性能，Acc@0.25分别达55.6%和53.2%，较此前方法提升4.0%和5.2%。<br>
◆ 推动了3D视觉定位向更强泛化性与真实场景适用性发展。</details></td></tr>
<tr><td>2025.08.28</td><td><a href="https://arxiv.org/pdf/2502.01401">Language-to-Space Programming for Training-Free 3D Visual Grounding</a><details><summary>摘要</summary>论文针对训练无关3D视觉定位中LLM/VLM方法耗时长、token成本高或精度不足的问题，提出语言到空间编程方法LaSP，通过LLM生成代码分析物体间3D空间关系实现免训练定位。<br>
◆ 方法核心是引入LLM生成的代码来解析3D空间关系，替代直接推理，提升空间关系理解能力。<br>
◆ 设计了自动评估与优化代码的流水线，对生成的代码进行迭代筛选和改进，保证定位质量。<br>
◆ 在Nr3D基准上达到52.9%准确率，位居训练无关方法前列。<br>
◆ 大幅降低定位时间和token消耗，在性能与效率之间取得较好平衡。</details></td></tr>
<tr><td>2025.08.26</td><td><a href="https://arxiv.org/pdf/2508.19165">Dual Enhancement on 3D Vision-Language Perception for Monocular 3D Visual Grounding</a><details><summary>摘要</summary>本文针对单目3D视觉定位中预训练语言模型对文本数值量纲不敏感、3D理解薄弱的问题，提出3D文本增强与文本引导几何增强两种方法以提升3D感知能力。<br>
◆ 发现文本嵌入对数值大小敏感却忽略测量单位，等距映射不同单位会导致性能严重下降，揭示语言模型3D理解不足。<br>
◆ 提出3D文本增强（3DTE）预处理方法，通过增强文本查询中距离描述符的多样性，改善模型对不同单位映射关系的理解。<br>
◆ 提出文本引导几何增强（TGE）模块，将基础文本特征投影到几何一致空间，再用增强后的文本特征精确引导几何特征注意力。<br>
◆ 在Mono3DRefer数据集上通过大量对比与消融实验验证，方法显著优于先前工作，在Far场景取得11.94%的准确率提升并达到新SOTA。</details></td></tr>
<tr><td>2025.08.26</td><td><a href="https://arxiv.org/pdf/2312.09625">Weakly-Supervised 3D Visual Grounding based on Visual Language Alignment</a><details><summary>摘要</summary>本文针对3D视觉定位中需大量边界框标注的问题，提出弱监督方法3D-VLA，基于视觉语言对齐实现文本到3D目标的定位。<br>
◆ 利用大规模视觉语言模型对齐文本与2D图像的语义能力，结合2D图像与3D点云的自然对应关系，隐式构建文本与3D点云的对应，训练中无需细粒度框标注。<br>
◆ 推理阶段仅凭学习到的文本-3D对应即可将文本查询定位到3D目标物体，无需2D图像输入。<br>
◆ 是首个引入大规模视觉语言模型以弱监督方式研究3D视觉定位的工作。<br>
◆ 在ReferIt3D和ScanRefer数据集上的大量实验表明，该方法达到与全监督方法相当甚至更优的结果。</details></td></tr>
<tr><td>2025.08.15</td><td><a href="https://arxiv.org/pdf/2504.18684">SORT3D: Spatial Object-centric Reasoning Toolbox for Zero-Shot 3D Grounding Using Large Language Models</a> · <a href="https://github.com/nzantout/SORT3D">代码</a><details><summary>摘要</summary>本文针对三维环境中指代语言理解和零样本物体定位难题，提出SORT3D方法，融合二维物体属性、基于启发式的空间推理工具箱与大语言模型序列推理能力。<br>
◆ 方法利用二维数据中的丰富物体属性，结合空间关系与属性进行三维定位，无需文本到三维的训练数据即可零样本迁移到未见环境。<br>
◆ 核心创新是将启发式空间推理工具箱与LLM的序列推理能力相结合，实现以物体为中心的空间推理。<br>
◆ 在需要复杂视角依赖推理的零样本定位任务上，于两个基准测试中达到最先进性能。<br>
◆ 在两类自动驾驶车辆上实现实时运行，并验证了该方法可用于未见真实环境中的物体目标导航。<br>
◆ 系统流水线源代码已公开，促进了可复现与后续研究。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-07">2025-07 · 4 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 4 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.07.21</td><td><a href="https://arxiv.org/pdf/2507.15428">EgoPrune: Efficient Token Pruning for Egomotion Video Reasoning in Embodied Agent</a><p>本文针对第一人称视角（自运动）视频推理中视觉语言模型计算开销过大的问题，提出免训练的词元剪枝方法EgoPrune，利用自运动视频的时空连续性与运动约束提升推理效率。<br>
◆ 方法包含三个组件：基于EmbodiedR改进的关键帧选择器实现时间高效采样，透视感知冗余过滤（PARF）通过视角变换对齐视觉词元并去除冗余，基于最大边际相关（MMR）的词元选择器联合考虑视觉-文本相关性与帧内多样性。<br>
◆ 在两个自运动视频基准上，EgoPrune在各剪枝比例下均稳定优于现有免训练方法，同时显著降低FLOPs、内存占用与延迟。<br>
◆ 方法为免训练设计，无需额外微调即可适配现有视觉语言模型。<br>
◆ 在配备Jetson Orin NX 16GB边缘设备的具身智能体上完成部署，验证了其真实场景下的高效性与端侧自运动视频推理的适用性。</p></td></tr>
<tr><td>2025.07.09</td><td><a href="https://arxiv.org/pdf/2507.06719">A Neural Representation Framework with LLM-Driven Spatial Reasoning for Open-Vocabulary 3D Visual Grounding</a><p>论文针对现有语言场方法难以准确处理含空间关系查询（如“椅子上的书”）的问题，提出SpatialReasoner框架，通过LLM驱动的空间推理构建视觉属性增强的层次化特征场来实现开放词汇3D视觉定位。<br>
◆ 微调LLM以捕捉语言查询中的空间关系，显式推断目标、锚点和空间关系的指令，实现语言侧的空间推理。<br>
◆ 引入不透明度和颜色等视觉属性构建层次化特征场，结合蒸馏CLIP特征与SAM提取的掩码，实现场景侧的空间推理。<br>
◆ 按层次化方式查询特征场，依据语言查询中的空间关系定位目标3D实例。<br>
◆ 实验表明该框架可无缝集成到不同神经表征中，在3D视觉定位任务上超越基线模型并增强其空间推理能力。</p></td></tr>
<tr><td>2025.07.07</td><td><a href="https://arxiv.org/pdf/2501.01366">ViGiL3D: A Linguistically Diverse Dataset for 3D Visual Grounding</a><p>论文针对现有3D视觉定位数据集未能覆盖英语提示语全部语言多样性的问题，提出了一个语言分析框架并构建了诊断数据集ViGiL3D。<br>
◆ 该框架用于系统分析3DVG提示的语言模式，识别现有数据集在语言多样性上的不足。<br>
◆ ViGiL3D是一个面向3D场景的多样化语言视觉定位诊断数据集，用于评估方法在多样语言模式下的表现。<br>
◆ 数据集覆盖更广泛的英语提示类型，能够测试模型对分布外提示的理解能力。<br>
◆ 实验评估了现有开放词汇3DVG方法，发现它们在理解和定位更具挑战性的分布外提示目标方面尚不熟练。<br>
◆ 结果表明当前方法离真实世界应用仍有差距，ViGiL3D为更全面评估3DVG语言理解能力提供了诊断工具。</p></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.13363">Just Add Geometry: Gradient-Free Open-Vocabulary 3D Detection Without Human-in-the-Loop</a> · <a href="https://github.com/atharv0goel/open-world-3D-det">代码</a><p>本文针对3D目标检测受限于狭窄类别体系和昂贵人工标注的问题，提出利用2D视觉语言模型与几何信息实现无需人工标注、无需训练的开放词汇3D检测方法。<br>
◆ 使用2D视觉语言检测器生成文本条件候选框，并用SAM分割后结合相机几何与LiDAR或单目伪深度反投影到3D空间。<br>
◆ 提出基于DBSCAN聚类和旋转卡壳的几何膨胀策略，无需训练即可推断3D边界框。<br>
◆ 构建Pseudo-nuScenes数据集，通过雾增强和仅RGB输入模拟恶劣真实场景。<br>
◆ 实验表明该方法在LiDAR和纯RGB-D等多种设置下均取得有竞争力的定位性能，且保持免训练和开放词汇特性。<br>
◆ 开源代码与资源，凸显2D基础模型在可扩展3D感知中的潜力。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.07.21</td><td><a href="https://arxiv.org/pdf/2507.15428">EgoPrune: Efficient Token Pruning for Egomotion Video Reasoning in Embodied Agent</a><details><summary>摘要</summary>本文针对第一人称视角（自运动）视频推理中视觉语言模型计算开销过大的问题，提出免训练的词元剪枝方法EgoPrune，利用自运动视频的时空连续性与运动约束提升推理效率。<br>
◆ 方法包含三个组件：基于EmbodiedR改进的关键帧选择器实现时间高效采样，透视感知冗余过滤（PARF）通过视角变换对齐视觉词元并去除冗余，基于最大边际相关（MMR）的词元选择器联合考虑视觉-文本相关性与帧内多样性。<br>
◆ 在两个自运动视频基准上，EgoPrune在各剪枝比例下均稳定优于现有免训练方法，同时显著降低FLOPs、内存占用与延迟。<br>
◆ 方法为免训练设计，无需额外微调即可适配现有视觉语言模型。<br>
◆ 在配备Jetson Orin NX 16GB边缘设备的具身智能体上完成部署，验证了其真实场景下的高效性与端侧自运动视频推理的适用性。</details></td></tr>
<tr><td>2025.07.09</td><td><a href="https://arxiv.org/pdf/2507.06719">A Neural Representation Framework with LLM-Driven Spatial Reasoning for Open-Vocabulary 3D Visual Grounding</a><details><summary>摘要</summary>论文针对现有语言场方法难以准确处理含空间关系查询（如“椅子上的书”）的问题，提出SpatialReasoner框架，通过LLM驱动的空间推理构建视觉属性增强的层次化特征场来实现开放词汇3D视觉定位。<br>
◆ 微调LLM以捕捉语言查询中的空间关系，显式推断目标、锚点和空间关系的指令，实现语言侧的空间推理。<br>
◆ 引入不透明度和颜色等视觉属性构建层次化特征场，结合蒸馏CLIP特征与SAM提取的掩码，实现场景侧的空间推理。<br>
◆ 按层次化方式查询特征场，依据语言查询中的空间关系定位目标3D实例。<br>
◆ 实验表明该框架可无缝集成到不同神经表征中，在3D视觉定位任务上超越基线模型并增强其空间推理能力。</details></td></tr>
<tr><td>2025.07.07</td><td><a href="https://arxiv.org/pdf/2501.01366">ViGiL3D: A Linguistically Diverse Dataset for 3D Visual Grounding</a><details><summary>摘要</summary>论文针对现有3D视觉定位数据集未能覆盖英语提示语全部语言多样性的问题，提出了一个语言分析框架并构建了诊断数据集ViGiL3D。<br>
◆ 该框架用于系统分析3DVG提示的语言模式，识别现有数据集在语言多样性上的不足。<br>
◆ ViGiL3D是一个面向3D场景的多样化语言视觉定位诊断数据集，用于评估方法在多样语言模式下的表现。<br>
◆ 数据集覆盖更广泛的英语提示类型，能够测试模型对分布外提示的理解能力。<br>
◆ 实验评估了现有开放词汇3DVG方法，发现它们在理解和定位更具挑战性的分布外提示目标方面尚不熟练。<br>
◆ 结果表明当前方法离真实世界应用仍有差距，ViGiL3D为更全面评估3DVG语言理解能力提供了诊断工具。</details></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.13363">Just Add Geometry: Gradient-Free Open-Vocabulary 3D Detection Without Human-in-the-Loop</a> · <a href="https://github.com/atharv0goel/open-world-3D-det">代码</a><details><summary>摘要</summary>本文针对3D目标检测受限于狭窄类别体系和昂贵人工标注的问题，提出利用2D视觉语言模型与几何信息实现无需人工标注、无需训练的开放词汇3D检测方法。<br>
◆ 使用2D视觉语言检测器生成文本条件候选框，并用SAM分割后结合相机几何与LiDAR或单目伪深度反投影到3D空间。<br>
◆ 提出基于DBSCAN聚类和旋转卡壳的几何膨胀策略，无需训练即可推断3D边界框。<br>
◆ 构建Pseudo-nuScenes数据集，通过雾增强和仅RGB输入模拟恶劣真实场景。<br>
◆ 实验表明该方法在LiDAR和纯RGB-D等多种设置下均取得有竞争力的定位性能，且保持免训练和开放词汇特性。<br>
◆ 开源代码与资源，凸显2D基础模型在可扩展3D感知中的潜力。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-06">2025-06 · 2 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 2 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.06.27</td><td><a href="https://arxiv.org/pdf/2506.21924">SPAZER: Spatial-Semantic Progressive Reasoning Agent for Zero-shot 3D Visual Grounding</a><p>论文针对零样本3D视觉定位中现有方法偏重空间或语义单一模态的问题，提出SPAZER——一种融合空间与语义的渐进式推理智能体，由VLM驱动实现无需3D标注训练的鲁棒定位。<br>
◆ 方法首先整体分析场景并从最优视角生成3D渲染图，为后续推理提供全局空间理解。<br>
◆ 在此基础上进行锚点引导的候选筛选，实现潜在目标的粗粒度定位。<br>
◆ 进一步检索相关2D相机图像，通过3D-2D联合决策高效确定最佳匹配物体，桥接空间与语义推理流。<br>
◆ 在ScanRefer和Nr3D基准上显著超越此前最优零样本方法，准确率分别提升9.0%和10.9%。</p></td></tr>
<tr><td>2025.06.09</td><td><a href="https://arxiv.org/pdf/2406.09401">MMScan: A Multi-Modal 3D Scene Dataset with Hierarchical Grounded Language Annotations</a> · <a href="https://github.com/OpenRobotLab/EmbodiedScan">代码</a><p>本文针对现有3D场景数据集仅支持对象属性或对象间空间关系理解、缺乏层次化语言标注的问题，构建了首个大规模多模态3D场景数据集与基准MMScan，采用自顶向下从区域到对象、从单目标到多目标关系的标注流程。<br>
◆ 数据集涵盖109k个对象和7.7k个区域的1.4M条元标注描述，以及超过3.04M个用于3D视觉定位和问答基准的多样化样本。<br>
◆ 标注流程利用强大视觉语言模型通过精心设计的提示高效初始化标注，并引入人工在环修正以确保标注自然、准确和全面。<br>
◆ 在多个基准上评估代表性基线并分析其在不同方面的能力，揭示了未来需解决的关键问题。<br>
◆ 利用该高质量数据集训练先进3D视觉定位模型和大语言模型，在现有基准和野外评估中均取得显著性能提升。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.06.27</td><td><a href="https://arxiv.org/pdf/2506.21924">SPAZER: Spatial-Semantic Progressive Reasoning Agent for Zero-shot 3D Visual Grounding</a><details><summary>摘要</summary>论文针对零样本3D视觉定位中现有方法偏重空间或语义单一模态的问题，提出SPAZER——一种融合空间与语义的渐进式推理智能体，由VLM驱动实现无需3D标注训练的鲁棒定位。<br>
◆ 方法首先整体分析场景并从最优视角生成3D渲染图，为后续推理提供全局空间理解。<br>
◆ 在此基础上进行锚点引导的候选筛选，实现潜在目标的粗粒度定位。<br>
◆ 进一步检索相关2D相机图像，通过3D-2D联合决策高效确定最佳匹配物体，桥接空间与语义推理流。<br>
◆ 在ScanRefer和Nr3D基准上显著超越此前最优零样本方法，准确率分别提升9.0%和10.9%。</details></td></tr>
<tr><td>2025.06.09</td><td><a href="https://arxiv.org/pdf/2406.09401">MMScan: A Multi-Modal 3D Scene Dataset with Hierarchical Grounded Language Annotations</a> · <a href="https://github.com/OpenRobotLab/EmbodiedScan">代码</a><details><summary>摘要</summary>本文针对现有3D场景数据集仅支持对象属性或对象间空间关系理解、缺乏层次化语言标注的问题，构建了首个大规模多模态3D场景数据集与基准MMScan，采用自顶向下从区域到对象、从单目标到多目标关系的标注流程。<br>
◆ 数据集涵盖109k个对象和7.7k个区域的1.4M条元标注描述，以及超过3.04M个用于3D视觉定位和问答基准的多样化样本。<br>
◆ 标注流程利用强大视觉语言模型通过精心设计的提示高效初始化标注，并引入人工在环修正以确保标注自然、准确和全面。<br>
◆ 在多个基准上评估代表性基线并分析其在不同方面的能力，揭示了未来需解决的关键问题。<br>
◆ 利用该高质量数据集训练先进3D视觉定位模型和大语言模型，在现有基准和野外评估中均取得显著性能提升。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-05">2025-05 · 7 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 7 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.05.29</td><td><a href="https://arxiv.org/pdf/2412.04383">SeeGround: See and Ground for Zero-Shot Open-Vocabulary 3D Visual Grounding</a><p>本文针对传统3D视觉定位依赖标注数据和预定义类别、难以扩展的问题，提出零样本开放词汇框架SeeGround，利用2D视觉语言模型实现3D场景中的文本引导物体定位。<br>
◆ 将3D场景表示为查询对齐的渲染图像与空间增强文本描述的混合形式，弥合3D数据与2D视觉语言模型输入格式之间的差距。<br>
◆ 提出视角适应模块，动态选择与查询相关的视点进行图像渲染。<br>
◆ 提出融合对齐模块，将2D图像与3D空间描述结合以增强物体定位能力。<br>
◆ 在ScanRefer和Nr3D数据集上大幅超越现有零样本方法，分别比此前最优方法提升7.7%和7.1%。<br>
◆ 性能超过弱监督方法并媲美部分全监督方法，验证了其在复杂3D视觉定位任务中的有效性。</p></td></tr>
<tr><td>2025.05.28</td><td><a href="https://arxiv.org/pdf/2505.22429">Zero-Shot 3D Visual Grounding from Vision-Language Models</a><p>论文针对现有3D视觉定位依赖标注3D数据和预定义类别、难以扩展到开放世界的问题，提出SeeGround零样本框架，利用2D视觉语言模型绕过3D专用训练。<br>
◆ 提出混合输入格式，将查询对齐的渲染视图与空间增强文本描述配对，弥合2D与3D模态差距。<br>
◆ 设计视角适配模块，根据查询动态选择最优观察视角。<br>
◆ 设计融合对齐模块，整合视觉与空间信号以提升定位精度。<br>
◆ 在ScanRefer和Nr3D上分别超越现有零样本基线7.7%和7.1%。<br>
◆ 性能甚至可媲美全监督方法，在挑战性条件下展现强泛化能力。</p></td></tr>
<tr><td>2025.05.26</td><td><a href="https://arxiv.org/pdf/2503.22436">NuGrounding: A Multi-View 3D Visual Grounding Framework in Autonomous Driving</a><p>本文针对自动驾驶多视角3D视觉定位中语言指令粗粒度、3D几何推理与语言理解融合不足的问题，提出NuGrounding基准与融合多模态大模型理解能力和专用检测模型定位能力的新范式。<br>
◆ 构建了首个面向自动驾驶多视角3D视觉定位的大规模基准NuGrounding，并提出层级定位方法生成多层级指令，全面覆盖人类指令模式。<br>
◆ 提出将多模态大模型的指令理解能力与专用检测模型的精确定位能力无缝结合的新范式。<br>
◆ 引入两个解耦任务令牌和上下文查询来聚合3D几何信息与语义指令，并通过融合解码器优化空间—语义特征融合以实现精确定位。<br>
◆ 实验表明该方法显著优于代表性3D场景理解方法改编的基线，精确率达0.59、召回率达0.64，分别提升50.8%和54.7%。</p></td></tr>
<tr><td>2025.05.22</td><td><a href="https://arxiv.org/pdf/2505.16602">MEgoHand: Multimodal Egocentric Hand-Object Interaction Motion Generation</a><p>本文针对第一人称手物交互运动生成中视角不稳、自遮挡、透视畸变及依赖预定义3D物体先验等问题，提出多模态框架MEgoHand，从第一人称RGB、文本和初始手部姿态合成物理合理的手物交互运动。<br>
◆ 采用双层架构：高层“大脑”利用视觉语言模型从视觉文本上下文推断运动先验，并结合单目深度估计器实现物体无关的空间推理。<br>
◆ 低层采用基于DiT的流匹配策略生成细粒度轨迹，并引入时间正交滤波提升稳定性。<br>
◆ 设计数据整理范式，包含Inverse MANO Retargeting网络与虚拟RGB-D渲染器，构建了含335万RGB-D帧、2.4万次交互、1200个物体的统一数据集。<br>
◆ 在五个域内和两个跨域数据集上验证有效性，手腕平移误差降低86.9%，关节旋转误差降低34.1%。<br>
◆ 实验表明该方法能准确建模细粒度手部关节结构，并在多样场景中具备稳健泛化能力。</p></td></tr>
<tr><td>2025.05.13</td><td><a href="https://arxiv.org/pdf/2505.08725">Extending Large Vision-Language Model for Diverse Interactive Tasks in Autonomous Driving</a> · <a href="https://github.com/zc-zhao/DriveMonkey">代码</a><p>论文针对现有大视觉语言模型在自动驾驶中仅关注前视图和局部目标、缺乏2D-3D映射及3D定位与指令理解融合不足的问题，提出NuInteract数据集与DriveMonkey框架。<br>
◆ 构建NuInteract大规模数据集，包含超过150万组多视图图像-语言对，覆盖密集场景描述与多样交互任务。<br>
◆ 提出DriveMonkey框架，通过一系列可学习查询将大视觉语言模型与空间处理器无缝集成。<br>
◆ 空间处理器设计为即插即用组件，可用预训练3D检测器初始化以增强3D感知能力。<br>
◆ 实验表明DriveMonkey优于通用大视觉语言模型，在3D视觉定位任务上取得9.86%的显著提升。<br>
◆ 数据集与代码将开源发布，推动自动驾驶多视图交互理解研究。</p></td></tr>
<tr><td>2025.05.08</td><td><a href="https://arxiv.org/pdf/2505.04965">DenseGrounding: Improving Dense Language-Vision Semantics for Ego-Centric 3D Visual Grounding</a><p>本文针对自我中心3D视觉定位中稀疏点云与多视角图像融合导致细粒度视觉语义丢失、以及任意语言描述带来文本语义上下文有限的问题，提出DenseGrounding方法以增强视觉与文本语义。<br>
◆ 视觉方面提出层次化场景语义增强器，通过捕捉细粒度全局场景特征并促进跨模态对齐来保留密集语义。<br>
◆ 文本方面提出语言语义增强器，利用大语言模型在训练时提供丰富上下文和多样化语言描述。<br>
◆ 实验表明整体准确率显著优于现有方法，在完整数据集和mini子集上分别提升5.81%和7.56%，推进了该任务的最优水平。<br>
◆ 该方法在CVPR 2024自动驾驶大挑战多视角3D视觉定位赛道获得第一名及创新奖，验证了有效性与鲁棒性。</p></td></tr>
<tr><td>2025.05.06</td><td><a href="https://arxiv.org/pdf/2406.07113">Beyond Bare Queries: Open-Vocabulary Object Grounding with 3D Scene Graph</a> · <a href="https://linukc.github.io/BeyondBareQueries/">代码</a><p>论文针对现有CLIP式开放词汇方法难以处理含对象关系歧义的复杂查询问题，提出模块化方法BBQ，构建带度量和语义空间边的3D场景图，并以大语言模型作为人机接口进行演绎式场景推理。<br>
◆ 采用鲁棒的DINO驱动关联构建以3D对象为中心的地图，并用结合2D视觉语言模型的先进光线投射算法将对象描述为图节点。<br>
◆ 通过演绎式场景推理算法利用空间关系解析复杂查询，对含多个同类实体的场景尤为有效。<br>
◆ 在Replica和ScanNet上开放词汇3D语义分割达到零样本方法领先水平。<br>
◆ 在Sr3D+、Nr3D和ScanRefer基准上显著优于现有最优方法，实现复杂查询下的对象定位。<br>
◆ 设计选择与软件实现带来显著数据处理速度提升，可在机器人机载计算机上运行，适用于智能机器人应用。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.05.29</td><td><a href="https://arxiv.org/pdf/2412.04383">SeeGround: See and Ground for Zero-Shot Open-Vocabulary 3D Visual Grounding</a><details><summary>摘要</summary>本文针对传统3D视觉定位依赖标注数据和预定义类别、难以扩展的问题，提出零样本开放词汇框架SeeGround，利用2D视觉语言模型实现3D场景中的文本引导物体定位。<br>
◆ 将3D场景表示为查询对齐的渲染图像与空间增强文本描述的混合形式，弥合3D数据与2D视觉语言模型输入格式之间的差距。<br>
◆ 提出视角适应模块，动态选择与查询相关的视点进行图像渲染。<br>
◆ 提出融合对齐模块，将2D图像与3D空间描述结合以增强物体定位能力。<br>
◆ 在ScanRefer和Nr3D数据集上大幅超越现有零样本方法，分别比此前最优方法提升7.7%和7.1%。<br>
◆ 性能超过弱监督方法并媲美部分全监督方法，验证了其在复杂3D视觉定位任务中的有效性。</details></td></tr>
<tr><td>2025.05.28</td><td><a href="https://arxiv.org/pdf/2505.22429">Zero-Shot 3D Visual Grounding from Vision-Language Models</a><details><summary>摘要</summary>论文针对现有3D视觉定位依赖标注3D数据和预定义类别、难以扩展到开放世界的问题，提出SeeGround零样本框架，利用2D视觉语言模型绕过3D专用训练。<br>
◆ 提出混合输入格式，将查询对齐的渲染视图与空间增强文本描述配对，弥合2D与3D模态差距。<br>
◆ 设计视角适配模块，根据查询动态选择最优观察视角。<br>
◆ 设计融合对齐模块，整合视觉与空间信号以提升定位精度。<br>
◆ 在ScanRefer和Nr3D上分别超越现有零样本基线7.7%和7.1%。<br>
◆ 性能甚至可媲美全监督方法，在挑战性条件下展现强泛化能力。</details></td></tr>
<tr><td>2025.05.26</td><td><a href="https://arxiv.org/pdf/2503.22436">NuGrounding: A Multi-View 3D Visual Grounding Framework in Autonomous Driving</a><details><summary>摘要</summary>本文针对自动驾驶多视角3D视觉定位中语言指令粗粒度、3D几何推理与语言理解融合不足的问题，提出NuGrounding基准与融合多模态大模型理解能力和专用检测模型定位能力的新范式。<br>
◆ 构建了首个面向自动驾驶多视角3D视觉定位的大规模基准NuGrounding，并提出层级定位方法生成多层级指令，全面覆盖人类指令模式。<br>
◆ 提出将多模态大模型的指令理解能力与专用检测模型的精确定位能力无缝结合的新范式。<br>
◆ 引入两个解耦任务令牌和上下文查询来聚合3D几何信息与语义指令，并通过融合解码器优化空间—语义特征融合以实现精确定位。<br>
◆ 实验表明该方法显著优于代表性3D场景理解方法改编的基线，精确率达0.59、召回率达0.64，分别提升50.8%和54.7%。</details></td></tr>
<tr><td>2025.05.22</td><td><a href="https://arxiv.org/pdf/2505.16602">MEgoHand: Multimodal Egocentric Hand-Object Interaction Motion Generation</a><details><summary>摘要</summary>本文针对第一人称手物交互运动生成中视角不稳、自遮挡、透视畸变及依赖预定义3D物体先验等问题，提出多模态框架MEgoHand，从第一人称RGB、文本和初始手部姿态合成物理合理的手物交互运动。<br>
◆ 采用双层架构：高层“大脑”利用视觉语言模型从视觉文本上下文推断运动先验，并结合单目深度估计器实现物体无关的空间推理。<br>
◆ 低层采用基于DiT的流匹配策略生成细粒度轨迹，并引入时间正交滤波提升稳定性。<br>
◆ 设计数据整理范式，包含Inverse MANO Retargeting网络与虚拟RGB-D渲染器，构建了含335万RGB-D帧、2.4万次交互、1200个物体的统一数据集。<br>
◆ 在五个域内和两个跨域数据集上验证有效性，手腕平移误差降低86.9%，关节旋转误差降低34.1%。<br>
◆ 实验表明该方法能准确建模细粒度手部关节结构，并在多样场景中具备稳健泛化能力。</details></td></tr>
<tr><td>2025.05.13</td><td><a href="https://arxiv.org/pdf/2505.08725">Extending Large Vision-Language Model for Diverse Interactive Tasks in Autonomous Driving</a> · <a href="https://github.com/zc-zhao/DriveMonkey">代码</a><details><summary>摘要</summary>论文针对现有大视觉语言模型在自动驾驶中仅关注前视图和局部目标、缺乏2D-3D映射及3D定位与指令理解融合不足的问题，提出NuInteract数据集与DriveMonkey框架。<br>
◆ 构建NuInteract大规模数据集，包含超过150万组多视图图像-语言对，覆盖密集场景描述与多样交互任务。<br>
◆ 提出DriveMonkey框架，通过一系列可学习查询将大视觉语言模型与空间处理器无缝集成。<br>
◆ 空间处理器设计为即插即用组件，可用预训练3D检测器初始化以增强3D感知能力。<br>
◆ 实验表明DriveMonkey优于通用大视觉语言模型，在3D视觉定位任务上取得9.86%的显著提升。<br>
◆ 数据集与代码将开源发布，推动自动驾驶多视图交互理解研究。</details></td></tr>
<tr><td>2025.05.08</td><td><a href="https://arxiv.org/pdf/2505.04965">DenseGrounding: Improving Dense Language-Vision Semantics for Ego-Centric 3D Visual Grounding</a><details><summary>摘要</summary>本文针对自我中心3D视觉定位中稀疏点云与多视角图像融合导致细粒度视觉语义丢失、以及任意语言描述带来文本语义上下文有限的问题，提出DenseGrounding方法以增强视觉与文本语义。<br>
◆ 视觉方面提出层次化场景语义增强器，通过捕捉细粒度全局场景特征并促进跨模态对齐来保留密集语义。<br>
◆ 文本方面提出语言语义增强器，利用大语言模型在训练时提供丰富上下文和多样化语言描述。<br>
◆ 实验表明整体准确率显著优于现有方法，在完整数据集和mini子集上分别提升5.81%和7.56%，推进了该任务的最优水平。<br>
◆ 该方法在CVPR 2024自动驾驶大挑战多视角3D视觉定位赛道获得第一名及创新奖，验证了有效性与鲁棒性。</details></td></tr>
<tr><td>2025.05.06</td><td><a href="https://arxiv.org/pdf/2406.07113">Beyond Bare Queries: Open-Vocabulary Object Grounding with 3D Scene Graph</a> · <a href="https://linukc.github.io/BeyondBareQueries/">代码</a><details><summary>摘要</summary>论文针对现有CLIP式开放词汇方法难以处理含对象关系歧义的复杂查询问题，提出模块化方法BBQ，构建带度量和语义空间边的3D场景图，并以大语言模型作为人机接口进行演绎式场景推理。<br>
◆ 采用鲁棒的DINO驱动关联构建以3D对象为中心的地图，并用结合2D视觉语言模型的先进光线投射算法将对象描述为图节点。<br>
◆ 通过演绎式场景推理算法利用空间关系解析复杂查询，对含多个同类实体的场景尤为有效。<br>
◆ 在Replica和ScanNet上开放词汇3D语义分割达到零样本方法领先水平。<br>
◆ 在Sr3D+、Nr3D和ScanRefer基准上显著优于现有最优方法，实现复杂查询下的对象定位。<br>
◆ 设计选择与软件实现带来显著数据处理速度提升，可在机器人机载计算机上运行，适用于智能机器人应用。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-04">2025-04 · 1 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 1 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.04.27</td><td><a href="https://arxiv.org/pdf/2504.15280">Seeing from Another Perspective: Evaluating Multi-View Understanding in MLLMs</a> · <a href="https://danielchyeh.github.io/All-Angles-Bench/">代码</a><p>本文针对多模态大模型在多视角几何一致性与跨视角对应上的不足，提出All-Angles Bench基准以系统评估其多视角场景推理能力。<br>
◆ 构建了覆盖90个真实场景、逾2100条人工精标注问答对的多视角基准，包含计数、属性识别、相对距离、相对方向、物体操作和相机位姿估计六类任务。<br>
◆ 任务设计专门考察模型的几何对应能力与跨视角信息一致对齐能力，而非仅高层语义推理。<br>
◆ 对包括Gemini-2.0-Flash、Claude-3.7-Sonnet和GPT-4o在内的27个代表性MLLM进行评测并与人类对比，发现模型与人类水平存在显著差距。<br>
◆ 深入分析表明MLLM在两处尤为薄弱：部分遮挡视角下的跨视角对应，以及粗粒度相机位姿的建立。<br>
◆ 结论指出需引入领域特定改进或模块以增强多视角感知，并公开了基准与项目资源。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.04.27</td><td><a href="https://arxiv.org/pdf/2504.15280">Seeing from Another Perspective: Evaluating Multi-View Understanding in MLLMs</a> · <a href="https://danielchyeh.github.io/All-Angles-Bench/">代码</a><details><summary>摘要</summary>本文针对多模态大模型在多视角几何一致性与跨视角对应上的不足，提出All-Angles Bench基准以系统评估其多视角场景推理能力。<br>
◆ 构建了覆盖90个真实场景、逾2100条人工精标注问答对的多视角基准，包含计数、属性识别、相对距离、相对方向、物体操作和相机位姿估计六类任务。<br>
◆ 任务设计专门考察模型的几何对应能力与跨视角信息一致对齐能力，而非仅高层语义推理。<br>
◆ 对包括Gemini-2.0-Flash、Claude-3.7-Sonnet和GPT-4o在内的27个代表性MLLM进行评测并与人类对比，发现模型与人类水平存在显著差距。<br>
◆ 深入分析表明MLLM在两处尤为薄弱：部分遮挡视角下的跨视角对应，以及粗粒度相机位姿的建立。<br>
◆ 结论指出需引入领域特定改进或模块以增强多视角感知，并公开了基准与项目资源。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-03">2025-03 · 3 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 3 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.03.30</td><td><a href="https://arxiv.org/pdf/2503.23297">ReasonGrounder: LVLM-Guided Hierarchical Feature Splatting for Open-Vocabulary 3D Visual Grounding and Reasoning</a><p>本文针对开放词汇3D视觉定位与推理中依赖3D标注微调和掩码提案、难以处理多样语义与常识推理的问题，提出LVLM引导的分层3D特征高斯场框架ReasonGrounder。<br>
◆ 利用大视觉语言模型解释隐式语言指令，实现开放词汇的3D定位与推理。<br>
◆ 采用分层3D特征高斯场按物理尺度自适应分组，结合SAM的2D分割掩码和多视角CLIP嵌入选择高斯组，实现遮挡物体的精确定位。<br>
◆ 支持显式和隐式语言理解，并能在新颖遮挡视角下完成定位。<br>
◆ 贡献ReasoningGD数据集，包含超过1万个场景和200万条标注，用于评估开放词汇3D定位与遮挡下的非模态感知。<br>
◆ 实验表明ReasonGrounder在真实场景中显著提升了3D定位精度。</p></td></tr>
<tr><td>2025.03.17</td><td><a href="https://arxiv.org/pdf/2503.13185">3DAxisPrompt: Promoting the 3D Grounding and Reasoning in GPT-4o</a><p>本文针对多模态大模型在真实场景中3D理解能力不足的问题，提出了一种名为3DAxisPrompt的视觉提示方法，通过结合3D坐标轴与SAM分割掩码为GPT-4o等模型提供显式几何先验，将其2D定位与推理能力扩展至3D场景。<br>
◆ 方法核心是利用3D坐标轴和SAM生成的掩码构建视觉提示，向MLLM注入几何先验信息。<br>
◆ 系统研究了多种视觉提示格式，揭示了GPT-4o作为代表性MLLM在3D理解上的潜力与局限。<br>
◆ 构建了覆盖ScanRefer、ScanNet、FMB和nuScene四个数据集的评估环境，涵盖多种3D任务。<br>
◆ 大量定量与定性实验验证了方法的有效性，表明模型能借助提示有效感知真实场景中物体的3D位置。<br>
◆ 研究发现单一提示工程策略无法在所有3D任务上持续取得最优效果，凸显了结合提示工程利用MLLM进行3D视觉定位与推理的可行性。</p></td></tr>
<tr><td>2025.03.09</td><td><a href="https://arxiv.org/pdf/2503.06435">OV-SCAN: Semantically Consistent Alignment for Novel Object Discovery in Open-Vocabulary 3D Object Detection</a><p>本文针对开放词汇3D目标检测中因3D与2D特征对语义不一致导致跨模态对齐困难的问题，提出OV-SCAN框架以实现语义一致对齐的新颖物体发现。<br>
◆ 核心策略一：发现精确的3D标注，为新颖物体提供高质量的三维监督信号。<br>
◆ 核心策略二：过滤低质量或损坏的对齐特征对，有效应对源自3D标注、遮挡和分辨率三类噪声。<br>
◆ 通过在nuScenes数据集上的大量实验验证，OV-SCAN取得了当前最优的检测性能。<br>
◆ 整体上，该工作将传统3D检测器与视觉语言模型连接，通过双重策略提升了开放词汇3D检测的鲁棒性与准确性。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.03.30</td><td><a href="https://arxiv.org/pdf/2503.23297">ReasonGrounder: LVLM-Guided Hierarchical Feature Splatting for Open-Vocabulary 3D Visual Grounding and Reasoning</a><details><summary>摘要</summary>本文针对开放词汇3D视觉定位与推理中依赖3D标注微调和掩码提案、难以处理多样语义与常识推理的问题，提出LVLM引导的分层3D特征高斯场框架ReasonGrounder。<br>
◆ 利用大视觉语言模型解释隐式语言指令，实现开放词汇的3D定位与推理。<br>
◆ 采用分层3D特征高斯场按物理尺度自适应分组，结合SAM的2D分割掩码和多视角CLIP嵌入选择高斯组，实现遮挡物体的精确定位。<br>
◆ 支持显式和隐式语言理解，并能在新颖遮挡视角下完成定位。<br>
◆ 贡献ReasoningGD数据集，包含超过1万个场景和200万条标注，用于评估开放词汇3D定位与遮挡下的非模态感知。<br>
◆ 实验表明ReasonGrounder在真实场景中显著提升了3D定位精度。</details></td></tr>
<tr><td>2025.03.17</td><td><a href="https://arxiv.org/pdf/2503.13185">3DAxisPrompt: Promoting the 3D Grounding and Reasoning in GPT-4o</a><details><summary>摘要</summary>本文针对多模态大模型在真实场景中3D理解能力不足的问题，提出了一种名为3DAxisPrompt的视觉提示方法，通过结合3D坐标轴与SAM分割掩码为GPT-4o等模型提供显式几何先验，将其2D定位与推理能力扩展至3D场景。<br>
◆ 方法核心是利用3D坐标轴和SAM生成的掩码构建视觉提示，向MLLM注入几何先验信息。<br>
◆ 系统研究了多种视觉提示格式，揭示了GPT-4o作为代表性MLLM在3D理解上的潜力与局限。<br>
◆ 构建了覆盖ScanRefer、ScanNet、FMB和nuScene四个数据集的评估环境，涵盖多种3D任务。<br>
◆ 大量定量与定性实验验证了方法的有效性，表明模型能借助提示有效感知真实场景中物体的3D位置。<br>
◆ 研究发现单一提示工程策略无法在所有3D任务上持续取得最优效果，凸显了结合提示工程利用MLLM进行3D视觉定位与推理的可行性。</details></td></tr>
<tr><td>2025.03.09</td><td><a href="https://arxiv.org/pdf/2503.06435">OV-SCAN: Semantically Consistent Alignment for Novel Object Discovery in Open-Vocabulary 3D Object Detection</a><details><summary>摘要</summary>本文针对开放词汇3D目标检测中因3D与2D特征对语义不一致导致跨模态对齐困难的问题，提出OV-SCAN框架以实现语义一致对齐的新颖物体发现。<br>
◆ 核心策略一：发现精确的3D标注，为新颖物体提供高质量的三维监督信号。<br>
◆ 核心策略二：过滤低质量或损坏的对齐特征对，有效应对源自3D标注、遮挡和分辨率三类噪声。<br>
◆ 通过在nuScenes数据集上的大量实验验证，OV-SCAN取得了当前最优的检测性能。<br>
◆ 整体上，该工作将传统3D检测器与视觉语言模型连接，通过双重策略提升了开放词汇3D检测的鲁棒性与准确性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-02">2025-02 · 2 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 2 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.02.27</td><td><a href="https://arxiv.org/pdf/2502.19247">ProxyTransformation: Preshaping Point Cloud Manifold With Proxy Attention For 3D Visual Grounding</a><p>本文针对第一人称3D视觉定位中点云冗余背景与噪声干扰目标流形结构、现有增强方法难以满足实时性的问题，提出Proxy Transformation方法以高效改善点云流形。<br>
◆ 提出Deformable Point Clustering识别目标区域的点云子流形，为后续变换提供结构化基础。<br>
◆ 设计Proxy Attention模块，利用多模态代理引导点云变换，实现文本与图像信息的协同调控。<br>
◆ 构建子流形变换生成模块：文本信息全局引导各子流形的平移向量以优化目标区域相对空间关系，图像信息引导子流形内部线性变换以细化局部流形。<br>
◆ 实验表明方法显著优于现有方法，简单目标提升7.49%、困难目标提升4.60%，同时注意力块计算开销降低40.6%。<br>
◆ 结果确立了第一人称3D视觉定位的新SOTA，验证了方法的有效性与鲁棒性。</p></td></tr>
<tr><td>2025.02.13</td><td><a href="https://arxiv.org/pdf/2502.08903">3D-Grounded Vision-Language Framework for Robotic Task Planning: Automated Prompt Synthesis and Supervised Reasoning</a><p>本文针对多模态大模型缺乏三维场景定位能力、识别精度低且易产生幻觉等问题，提出一种融合2D提示合成模块与小型语言模型监督的3D视觉语言机器人任务规划框架。<br>
◆ 方法核心是通过将2D图像映射到点云实现自动提示合成，使仅基于2D图像和文本训练的VLM无需人工干预即可自主提取精确3D空间信息，显著增强场景理解能力。<br>
◆ 引入小型语言模型对VLM输出进行监督，有效抑制幻觉并确保生成可靠、可执行的机器人控制代码。<br>
◆ 框架无需在新环境中重新训练，提升了成本效率与运行鲁棒性。<br>
◆ 实验表明该方法任务成功率达96.0%，优于其他方法；消融实验显示移除2D提示合成模块或输出监督模块会导致成功率下降67%，验证了两个模块的关键作用。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.02.27</td><td><a href="https://arxiv.org/pdf/2502.19247">ProxyTransformation: Preshaping Point Cloud Manifold With Proxy Attention For 3D Visual Grounding</a><details><summary>摘要</summary>本文针对第一人称3D视觉定位中点云冗余背景与噪声干扰目标流形结构、现有增强方法难以满足实时性的问题，提出Proxy Transformation方法以高效改善点云流形。<br>
◆ 提出Deformable Point Clustering识别目标区域的点云子流形，为后续变换提供结构化基础。<br>
◆ 设计Proxy Attention模块，利用多模态代理引导点云变换，实现文本与图像信息的协同调控。<br>
◆ 构建子流形变换生成模块：文本信息全局引导各子流形的平移向量以优化目标区域相对空间关系，图像信息引导子流形内部线性变换以细化局部流形。<br>
◆ 实验表明方法显著优于现有方法，简单目标提升7.49%、困难目标提升4.60%，同时注意力块计算开销降低40.6%。<br>
◆ 结果确立了第一人称3D视觉定位的新SOTA，验证了方法的有效性与鲁棒性。</details></td></tr>
<tr><td>2025.02.13</td><td><a href="https://arxiv.org/pdf/2502.08903">3D-Grounded Vision-Language Framework for Robotic Task Planning: Automated Prompt Synthesis and Supervised Reasoning</a><details><summary>摘要</summary>本文针对多模态大模型缺乏三维场景定位能力、识别精度低且易产生幻觉等问题，提出一种融合2D提示合成模块与小型语言模型监督的3D视觉语言机器人任务规划框架。<br>
◆ 方法核心是通过将2D图像映射到点云实现自动提示合成，使仅基于2D图像和文本训练的VLM无需人工干预即可自主提取精确3D空间信息，显著增强场景理解能力。<br>
◆ 引入小型语言模型对VLM输出进行监督，有效抑制幻觉并确保生成可靠、可执行的机器人控制代码。<br>
◆ 框架无需在新环境中重新训练，提升了成本效率与运行鲁棒性。<br>
◆ 实验表明该方法任务成功率达96.0%，优于其他方法；消融实验显示移除2D提示合成模块或输出监督模块会导致成功率下降67%，验证了两个模块的关键作用。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
