# 3D Grounding 与度量空间

[← 全部分组](../archive.md) · 共 **187** 篇

<details>
<summary><strong>展开本组摘要</strong> · 187 篇</summary>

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
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47935">Reflex-RUA: Fast and Cost-Effective Robot Use Agents via Co-Evolved Wrappers and Mixture-of-Policies</a><p>本文针对机器人使用智能体中大模型每步调用慢且贵、分层方案存在指令失配与验证开销大的问题，提出Reflex-RUA高效分层框架。<br>
◆ 核心设计一：快慢混合策略，常规操作交给基于156万细粒度子任务训练的世界-动作模型ReflexWAM，遇错误、停滞或精度关键步骤时切换到慢速VLM驱动的3D定位分支。<br>
◆ 核心设计二：可学习包装器由两个轻量VLM组成，顾问提供分布内子任务表述以避免重试，快速裁判在线监控并仅在需要时唤醒System 2，降低执行开销。<br>
◆ 核心设计三：离线递归协同进化，外部智能体诊断失败以改进执行策略与诊断流程，数据飞轮利用闭环轨迹重训两个包装器模型。<br>
◆ 提供Turbo与Flash两种模式，前者由System 2决定分支切换以追求最高精度，后者默认走快速分支、仅在出错或停滞时启用慢分支。<br>
◆ 在RoboDojo上Turbo达80.1%成功率和83.5进度分，API成本较RoboProbe降86.9%、较HexaShell降31.9%；Flash达71.5%成功率和77.6进度分，成本降69.7%、运行时间降31.6%。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.47273">View-to-Reason: Endowing Unified Multimodal Models with 3D Geometric Awareness</a><p>本文针对多模态大模型二维能力强但三维空间推理弱的问题，提出V2R两阶段蒸馏框架，先教模型三维几何再迁移到仅凭图像推理的学生模型。<br>
◆ 第一阶段通过新视角合成训练模型：给定场景的少量带位姿视图，要求模型生成新相机视角下的场景外观，从而让几何信号直接塑造推理表征。<br>
◆ 第二阶段提出Look-Around蒸馏，去除推理时对相机位姿的依赖，将教师模型的空间知识迁移给学生模型。<br>
◆ 蒸馏过程中教师还生成中间视图，让学生模型能够“环顾”场景，增强空间理解。<br>
◆ 在多种空间推理和三维场景理解基准上的综合评估显示，该方法相对现有基线取得一致提升。</p></td></tr>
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
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34811">LiveRUA: Towards Real-Time, Physically Interactive Robot-Use Agents</a><p>本文针对机器人使用代理（RUA）在运动开始后即开环运行、无法感知干扰与语音指令的问题，提出LiveRUA异步三环框架，可将任意冻结规划器与轻量监控器及软停执行器配对，实现实时物理交互。<br>
◆ 方法核心是三个异步循环：冻结规划器、仅0.99%冻结视觉参数的LoRA遥测监控器，以及20-30 Hz首次触发软停与变量保持回退机制。<br>
◆ 在LIBERO-Live的40个任务、3个种子上实现0.0%误报率，零重训练即可从9B扩展到27B，移位成功率达54.2%，3D目标切换成功率达55.8%，比转录转发二值停止提升17.5个百分点。<br>
◆ 仅在仿真中训练即可零样本迁移至42个RoboDojo任务，误报率0.70%。<br>
◆ 在三项6-DoF真实机器人任务的90次试验中达到100%中断成功、0.0%误停，抢占触发时间156.8-229 ms，软停制动约200 ms。<br>
◆ 离线16 kHz音频分支达到98.11%准确率和77.7%停止召回率，验证了语音交互能力。</p></td></tr>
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
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2609.38966">Video2SwimFish: An Automated Pipeline for Reconstructing Controllable Fish Models and Biological Locomotion from Real Fish Videos</a> · <a href="https://hangongchen.github.io/video2swimfish-web/">代码</a><p>Video2SwimFish提出一个从真实鱼视频自动重建可控鱼模型并学习个体游泳策略的流程与基准，面向水下具身智能。<br>
◆ 它用VLM选择规范帧重建带真实尺度的可变形网格，并通过VLM actor-critic环生成适配个体形态的内部关节。<br>
◆ 它从观测中线曲率提取生物运动流形BLM，构建受真实鱼运动约束的低维动作空间，并为每条鱼学习个体游泳策略。<br>
◆ 它发布6物种120条鱼的同步俯视与前视视频，以及配套可控资产和个体游泳策略数据集。<br>
◆ 它建立评估任务成功与个体运动保真度的基准，覆盖轨迹跟随、视频无奖励行为迁移和BlueROV捕捉案例，保真度含轨迹形状、身体曲率与尾拍频率。<br>
实验发现任务成功与运动保真度未必同向提升，最高完成率方法并非最高保真度方法，忠实复现个体运动仍是开放挑战。</p></td></tr>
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
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.40471">Where Have I Been? Benchmarking Trajectory-Level Spatial Reasoning in Egocentric Walkthroughs</a><p>论文针对第一人称漫游中轨迹级空间推理难以仅凭最终答案评估的问题，提出Retrace基准与Tracer基线方法。<br>
◆ Retrace包含153个ScanNet++漫游场景、7类任务共8,458道选择题，核心是共享参考轨迹，将视频帧与人工复核的地点、按时间排序的重复到访及观测到的转移关联起来。<br>
◆ 该参考轨迹支持对显式空间预测（地点重建、路径规划、回访识别）进行评估，而不仅看最终答案。<br>
◆ Tracer结合外观、几何与相机位姿特征，并利用参考轨迹监督先预测任务相关空间事实再作答。<br>
◆ 在场景不重叠测试集上，Tracer以1.7B语言模型骨干达到56.6%答案准确率，优于九个零样本通用MLLM最佳的49.9%和三个3D感知基线最佳的49.1%。<br>
◆ 分析表明正确最终答案可能伴随错误的地点或转向序列等中间推理轨迹，说明需显式评估中间空间事实。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38666">S3AL: Scaling 3D Hand-Object Annotation for Mesh-Free Learning</a><p>针对野外视频中3D手-物交互标注重建不准确、优化成本高的问题，论文提出S3AL框架，以低于现有方法10倍以上的标注成本从单目视频中恢复密集3D标签。<br>
◆ 方法上融合预训练手部、深度与网格先验，并结合VLM验证实现度量尺度估计与姿态选择，再经接触感知优化、VLM过滤和时间细化生成高质量标注。<br>
◆ 在所有评估指标上超越深度辅助姿态跟踪器和单目HOI方法，标注质量显著更高且成本大幅降低。<br>
◆ 利用S3AL标注超100万野外帧，训练出一个无网格、以物体为中心的前馈3D表示预测器，输入RGB图像、物体掩码和估计手部姿态即可输出规范物体坐标系下的度量姿态与尺寸、细化手部姿态及手到物体表面的有符号距离。<br>
◆ 该预测器优于基于深度和网格的基线，并能零样本泛化到未见物体和第三人称视角，证明前馈视觉模型无需显式网格重建即可推断结构化3D手-物几何。</p></td></tr>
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
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33621">Greedy Decoding Hides Good Plans: Sample-and-Verify Planning for Vision-Language Driving Models</a> · <a href="https://github.com/hzxbzp/sample-and-verify">代码</a><p>论文指出，视觉语言驾驶规划器通常只评估贪心解码出的单条轨迹，但该轨迹可能并非模型输出分布中的最优选择。WOD-E2E和NAVSIM实验显示，贪心轨迹与最佳采样候选间存在稳定性能差距，说明规划误差可能来自轨迹选择而非生成。为此作者提出Sample-and-Verify（SaV），在冻结VLM规划器的前提下采样多条候选轨迹，并用轻量验证器选择最终轨迹。<br>
◆揭示贪心解码会掩盖模型分布中的优质规划，将问题重新定位为轨迹选择问题。<br>
◆提出免训练规划器的采样-验证框架，通过多候选采样释放现有VLM的规划潜力。<br>
◆设计基于轨迹运动学、候选集一致性/似然和自车运动特征的轻量验证器，从真实未来学习候选相对质量。实验上，SaV在WOD-E2E使ADE/FDE约降15%，在NAVSIM使ADE@4s降10-24%，且RFS和PDMS变化不一。</p></td></tr>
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
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.26994">SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction</a><p>SceneRuler针对视频定量物理推理中端到端模型缺乏显式度量尺度与物理一致性、错误不可检查的问题，提出通过最小充分重建恢复可测量物理场景并以该场景为证据回答问题。<br>
◆ 核心原则是最小充分重建：针对每个问题只构建足以测量所问量的最小场景，并以测量结果而非假设来检验充分性。<br>
◆ 场景以程序形式表达，由视觉语言模型写出结构、将量值留给测量，物理引导拟合依据运动定律测量这些量值，使重力本身可锚定度量尺度。<br>
◆ 方法将每个参数及所问量的读出标记为已确定或未确定，读出为空时说明场景未固定该量，最终答案始终由以场景为证据的模型给出。<br>
◆ 在QuantiPhy验证集上最终答案平均相对准确率达0.709，显著优于最强基线的0.624；在158个问题中重建确定了47个所问量，这些问题上最终答案准确率达0.781。<br>
◆ 因所有中间量均显式呈现，每个答案都可追溯至其背后的物体、尺度与运动，并已应用于自行采集的27个无真值野外视频。</p></td></tr>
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
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2603.09632">X-GS: An Extensible Framework for Perceiving and Thinking with 3D Gaussian Splatting</a> · <a href="https://github.com/yueen-ma/X-GS">代码</a><p>本文提出X-GS框架，旨在解决现有3D高斯泼溅方法孤立运行、难以支撑空间多模态任务的问题，通过将多种3DGS方法整合进视觉语言模型的感知模块实现空间感知与推理。<br>
◆ 框架由Perceiver和Thinker两大组件构成，Perceiver基于在线3DGS实现语义蒸馏SLAM，从未位姿视频流中输出语义高斯。<br>
◆ Perceiver引入近期视觉基础模型获取更强几何先验，并提出三项新优化以提升语义蒸馏效率。<br>
◆ Thinker将多种视觉语言模型与语义高斯对接，解锁3D视觉定位、场景描述等空间多模态能力。<br>
◆ 在多个基准上的实验验证了框架的效率及新解锁的多模态能力，代码已开源。</p></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11344">Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines</a> · <a href="https://github.com/tmlr-group/Spatial-Harness">代码</a><p>针对视觉语言模型空间推理依赖隐式场景解读、易受误读和想象偏差影响的问题，论文提出Spatial Harness，将场景表示为显式可执行的世界状态，并用物理引擎反馈为空间推理提供依据。<br>
◆ 通过Perceiver模块融合问题中的场景约束与专门视觉估计，把物体和相机统一置于共享坐标系中。<br>
◆ 将构建的状态实例化于物理引擎，由Reasoner执行视角变换，并利用计算测量和渲染视图指导推理。<br>
◆ 在MindCube等四个基准上评测开源与闭源视觉语言模型，MindCube上Qwen3.5-27B准确率从52.70%提升至71.14%，超过pySpatial 7.52个百分点。<br>
◆ 在相同标注物体与相机位姿下达到98.25%，远高于模型内部推理的71.81%。<br>
◆ 代码已公开。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07540">Action-Conditioned VLM Monitoring for Autonomous Vehicle Semantic Anomalies</a><p>论文研究自动驾驶中基于动作条件的语义异常监控问题，提出由VLM先预测场景所需动作、再与实际自车轨迹按显式兼容规则比对的两阶段监控方法。<br>
◆ 方法核心在于区分“场景视觉异常”与“行为是否恰当”，因为同一场景可同时容纳正常与异常行为，仅凭视觉异常无法确定监控标签。<br>
◆ 提出两阶段框架：VLM从隐藏结果的视频窗口预测场景所需动作，监控器再将其与实际自车运动轨迹进行兼容性比较。<br>
◆ 构建了包含112个配对场景、覆盖两类失败极性的六字段分类体系，其中42个源自已记录事故，并配套生成视频语料与估计轨迹。<br>
◆ 在15个场景家族、235个片段上，采用固定T-2.5秒窗口的两阶段协议达到83.0%准确率和0.773异常召回，优于单阶段纯视频基线的74.5%和0.536，特异性为0.880对0.928。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06007">MotoVerse: A Benchmark for Predictive Perception of Motorized Two-Wheelers in Dense Unstructured Traffic</a> · <a href="https://github.com/VarunIIITH/MotoVerse">代码</a><p>论文针对全球南方密集非结构化交通中机动两轮车（MTW）在预测感知研究中被忽视的问题，提出MotoVerse基准，从骑手第一视角构建含949段机动片段和超3.1万个周围交通参与者（含超1.6万辆MTW）轨迹标注的数据集。<br>
◆ 设计两个互补任务：骑手自身机动预判（ERMA）与周围交通参与者轨迹预测（TATP），并提供涵盖动态自车运动、弱交通结构和语境遮挡的MTW专属挑战分类体系以支持挑战感知评估。<br>
◆ 系统评测传统预测模型、通用视觉语言模型、驾驶专用视觉语言模型及视觉-语言-动作模型，揭示视频骨干网络在前五分之一机动片段即接近全观测精度，而零样本视觉语言模型需观测大部分片段。<br>
◆ 发现零样本视觉语言模型（无论通用还是驾驶专用）在两个任务上均接近简单基线，初步LoRA微调可显著提升机动预判但轨迹预测仍落后于传统模型。<br>
◆ 揭示骑手自身运动决定预测难度：所有模型（含静态基线）在左转时误差最高，且在动态自车运动下误差上升，为智能两轮车预测AI提供高挑战性公开基准。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.02026">Reconstruction as Spatial Evaluation: Diagnosing Cross-View Spatial Intelligence in Large Vision-Language Models</a><p>本文针对LVLM空间智能评估中静态基准与交互式具身评测脱节的问题，提出以多视角3D场景重建为核心的空间评估框架RECONSPATIAL，要求模型在相机锚定的共享度量坐标系中联合预测目标物体的有向3D边界框。<br>
◆ 基准覆盖室内、桌面和户外环境，用真实多视角图像与目标查询评测重建，并沿Structure（相对布局）和Metric（物理尺度与相机锚定定位）两轴评估。<br>
◆ 设计九项原子空间QA任务，分为几何感知与空间关系两类，用于探查联合重建所涉空间能力，并以离线导航将评估扩展到路径规划。<br>
◆ 评测18个前沿LVLM发现一致差距：相对场景结构远好于度量重建，即使GPT-6-Astra在Structure上达81.4%，Metric仅58.7%。<br>
◆ 诊断分析将原子空间能力与重建质量关联，表明关系一致性并不能保证度量精度；3D地图注入实验进一步分离场景构建与路径规划，揭示几何误差如何限制导航成功。<br>
◆ 空间微调在空间类与通用视觉语言基准上均带来广泛迁移提升。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2601.13401">SQuID: A Benchmark for Quantitative Spatial Reasoning on Satellite Imagery</a><p>论文针对视觉语言模型能流利描述卫星图像却难以完成计数建筑、测量森林面积和计算距离等定量空间推理的问题，提出SQuID基准及配套训练数据和模块化基线方法。<br>
◆ SQuID包含来自四个数据源、587张图像（0.3至1.0米地面采样距离）的2000道问题，覆盖三个难度层级的24种题型，答案由精选分割掩膜或人工共识计算，并按人工标注确定的容差范围评分。<br>
◆ 基准同时发布答案背后的参考掩膜以支持模块化系统评估，并提供基于不相交图像的75687对训练问答（SQuID-Train）。<br>
◆ 在15个评估系统中，最佳零样本端到端VLM仅达28.1%，遥感专用VLM得分更低；作者提出的QASR让LLM编写程序分割图像并用几何算子测量掩膜，达到42.0%。<br>
◆ 在1950道掩膜衍生问题上，QASR改用参考掩膜替代预测掩膜后准确率从42.2%升至82.6%，表明分割是其主要误差来源；Qwen2.5-VL-7B经SQuID-Train微调后从16.1%提升至40.7%。<br>
◆ 多条件问题（Tier 3）在所有设置下都最难，QASR使用参考掩膜时为62.0%，微调后仅13.2%，说明学习度量空间推理的端到端模型仍有很大提升空间。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2604.23018">AmaraSpatial-10K: A Spatially and Semantically Aligned 3D Dataset for Spatial Computing and Embodied AI</a><p>针对Web规模3D资产存在尺度任意、轴心错误、几何脆弱和纹理不全等缺陷，论文提出AmaraSpatial-10K数据集，包含10,071个经标准化、可直接使用的合成3D资产。<br>
◆ 每个资产以度量尺度、确定性锚定的.glb交付，含分离PBR贴图、凸碰撞包、配对参考图和多句文本元数据。<br>
◆ 提出可复用的3D资产库评测套件，包括连续尺度合理性评分SPS、关键词概念密度、锚点误差审计和跨模态CLIP一致性协议，并与Objaverse、HSSD、ABO、GSO对比。<br>
◆ 独立验证显示，ABO物体高度落入其尺度区间的比例为88.7-90.7%，314个分层抽样资产经三名非作者评分者审计，95.5%尺度合理、99.7%锚定正确。<br>
◆ 检索性能上CLIP Recall@5较Objaverse提升3.4倍（0.612 vs 0.181，中位排名267降至3）。<br>
◆ 在Habitat-Sim静态放置与碰撞测试中稳定率达99.1%，单次加载耗时降低约20倍，作为Holodeck资产库可直接替换并改善规划尺度匹配，盲评人类评分者在40组配对场景中27组偏好该数据集。<br>
◆ 受控消融表明检索增益主要归因于描述信息的丰富性。</p></td></tr>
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
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22700">Thinking from Above: Efficient Spatial Reasoning with Bird&#x27;s-Eye-View Visual Tokens</a><p>本文针对视频多模态大模型仅按时间组织观测、缺乏跨视角稳定空间上下文的问题，提出Cambrian-BEV，利用深度和相机位姿将各帧视觉特征反投影到共享鸟瞰图坐标系中聚合为空间token。<br>
◆ 方法上采用无参数几何token化：将每帧patch特征反投影至BEV网格，同一空间单元内特征取平均，使同一物理位置在不同视角和时间步的观测聚合成统一空间token。<br>
◆ 该表示兼具持久场景表达与高效压缩作用，128帧约10万个DINOv3 patch特征被压缩为固定27×27网格的729个BEV token，LLM预填充时间降低2.9倍，峰值内存降低3.6倍。<br>
◆ 架构改动极小，仅替换BEV token化，视觉编码器DINOv3冻结，仅训练多模态投影器和LLM。<br>
◆ 在VSI-Bench上达到63.48，较同条件微调的帧token基线提升8.5分且视觉token少12.6倍，房间尺寸和相对方向分别提升24.5和34.1分。<br>
◆ 在ReVSI上达到44.68，较对应基线提升4.5分。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22356">DK-VLM: Geometry as Position for Spatial Reasoning in Vision-Language Models</a> · <a href="https://sumuru789.github.io/DK-VLM-website/">代码</a><p>论文针对视觉语言模型在多视角3D空间关系理解及观察者移动后空间判断更新上的不足，提出DK-VLM，以双核注意力将几何信息作为位置而非融合特征引入注意力机制。<br>
◆ 设计双核注意力：语义核保留预训练模型的原始注意力与位置编码，几何核利用估计的3D点和相机位姿，通过点位移与相对视角变换直接调制注意力。<br>
◆ 引入可学习门控融合两个核的输出，使几何以“位置”形式进入注意力，避免与预训练语义表示对齐困难的问题。<br>
◆ 提出参考系组合（RC）监督，用经核验的单步标注生成逐步转向与朝向目标，训练模型在连续判断中更新参考系。<br>
◆ DK-VLM-8B在六个空间基准上取得最高平均分，并在VSI-Bench（74.33）和ReVSI-32（58.28）上取得最高总分。<br>
◆ RC监督进一步提升了多步空间推理能力，同时完整模型保持了通用视频理解性能。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20312">Reflect After Failure: Brain-Inspired Self-Evolving Agents for Embodied Spatial Intelligence</a><p>本文针对具身空间任务中执行失败难以归因、简单积累交互经验反而强化无效策略的问题，提出受大脑启发的自进化智能体HiMeco。<br>
◆ 受元认知监控和海马记忆巩固启发，通过海马-元认知反思机制诊断感知-探索-规划（PEP）环节的失败原因。<br>
◆ 对比多次执行尝试，提炼可复用的策略与避错指导，避免重复犯错。<br>
◆ 将交互程序抽象为参数化技能，借助证据契约和执行验证决定技能的保留与复用。<br>
◆ 策略与技能指导后续交互，记忆仅在轮次之间更新，模型参数保持冻结。<br>
◆ 在ESI-Bench上取得最先进性能，并在不进化的情况下使EmbSpatial-Bench准确率提升3.94个百分点。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19502">Holi-Spatial 360: Generative Reconstruction from Sparse Panoramas for Spatial Rendering and Intelligence</a><p>针对稀疏全景图难以重建多房间室内3D环境的问题，论文提出Holi-Spatial 360生成式重建与数据构建框架，将房地产全景图转化为带标注的多房间3D场景。<br>
◆ 提出对应引导几何优化，将前馈重建先验转化为可靠跨视角约束，构建连贯的3D高斯泼溅表示作为3D空间记忆。<br>
◆ 结合单图与视频生成先验恢复外观并补全连续轨迹，同时保留观测内容，支持任意RGB-D渲染。<br>
◆ 设计自动化数据构建流程，融合端到端3D定位与VLM验证，生成Holi360数据集，含超1K多房间3DGS场景、10万+实例标注和200万空间问答对。<br>
◆ 提出Holi360基准，用于评估VLM在真实多房间室内环境中的空间理解能力。<br>
◆ 实验表明该方法在稀疏全景输入下重建与构建质量优越，微调VLM后空间推理能力显著提升。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.11060">AffordDrive3D: Affordance-Aware World-Action Modeling with Spatial Understanding</a> · <a href="https://afforddrive3d.github.io/">代码</a><p>针对现有世界-动作模型仅用RGB外观或稠密几何建模未来、无法区分哪些区域与自车动作最相关的问题，论文提出AffordDrive3D，一种同时感知可行驶性与几何结构的世界-动作模型，联合学习未来动作相关区域与空间结构。<br>
◆ 创新点一：引入驾驶可负担性（affordance）建模，预测直接影晌自车运动的可行驶区域与碰撞关键区域，为策略提供驾驶相关线索。<br>
◆ 创新点二：基于VLM骨干网络捕捉场景语义与驾驶上下文以支撑可负担性预测，同时从RGB世界模型潜变量预测未来几何，实现语义与空间结构的联合建模。<br>
◆ 创新点三：将未来可负担性区域与其对应几何结构联合建模，使策略同时获得驾驶相关提示与空间布局信息。<br>
◆ 实验结果：在NAVSIM基准上取得91.3 PDMS和89.9 EPDMS，达到当前最优性能，验证了联合建模未来可负担性与几何对轨迹规划的有效性。<br>
◆ 项目主页已公开，代码与结果可供复现与进一步研究。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2608.02980">Qwen-3D: A Generalist 3D Vision-Language Model for Spatial Understanding</a><p>针对现有3D大模型在长视频扩展与稠密几何预测上落后于专用感知系统的问题，Qwen-3D提出以多视图几何线索压缩视觉信息、并用查询式分割解码器打通语言与三维场景的通用3D视觉语言模型。<br>
◆ 利用深度与相机位姿将多视角、多时刻观测融合为持久的世界对齐三维表征，实现静态场景的高效长时序推理。<br>
◆ 为视觉token引入3D旋转位置编码，使注意力直接在三维场景空间中运算，而非跨独立图像帧，从而支持可扩展的跨视角与时序推理。<br>
◆ 设计基于查询的分割解码器，将语言直接 grounding 到三维场景表征上，统一指代定位、实例分割与视觉问答，突破语言token传递几何预测的瓶颈。<br>
◆ 在多项基准上超越现有3D LMM并优于多个大型闭源2D模型，同时通过2D与3D数据联合训练保持标准2D视觉语言基准的强性能。</p></td></tr>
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
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12266">DVD: Dynamic Vector Decoding for Efficient MLLM-based Perception</a><p>针对现有MLLM感知方法依赖文本坐标表示导致token开销过大、固定范围量化受限于范围和精度（尤其3D无界空间与高定位精度需求）的问题，本文提出动态向量解码方法DVD，统一2D与3D感知任务的表示。<br>
◆ 将2D边界框、2D掩码和3D边界框等多种感知表示统一转换为1D向量序列，并映射为高维空间中的紧凑离散token。<br>
◆ 设计轻量级反tokenizer，将MLLM输出的token解码回原始2D和3D感知表示，实现与MLLM的无缝集成。<br>
◆ 在RefCOCO系列、SUN-RGBD、KITTI、Hypersim、nuScenes等2D和3D感知基准上验证，DVD在2D与3D任务中均取得更优性能。<br>
◆ 显著降低token开销和推理延迟，为MLLM集成感知能力提供了高效通用的框架。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.07460">ElasticFit: Fit-Aware 3D Object Insertion via VLM Reasoning and Generative Adaptation</a><p>论文针对3D场景插入物体时需同时满足局部几何适配、语义意图与物理合理性的问题，提出VLM引导的ElasticFit框架，核心是基于场景接地的结构化拟合线索实现适配感知的物体插入。<br>
◆ 创新提出场景接地表示：由VLM从语言指令和渲染观测中推断接地位置、占据体积、朝向及适配模式（刚性放置、均匀缩放、弹性拟合）等结构化拟合线索。<br>
◆ 将高层VLM推理转化为显式3D约束，用于条件化物体生成并指导下游几何拟合。<br>
◆ 流程为先生成场景条件物体先验，再重建3D并做模式特定的网格细化，同时强制碰撞避免、接触一致性与物理接地。<br>
◆ 固定资产基线对比中，空间关系成功率从50.8%提升至69.7%，支撑成功率从48.3%提升至91.7%。<br>
◆ 首次为复杂场景下的生成式“使其适配”插入提供新支持。</p></td></tr>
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
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35652">MM-ABC: Towards Generalist Mobile Manipulation via Seeing, Coordinating and Imagining</a><p>MM-ABC是面向通用移动操作的基础模型，围绕“看见、协调、想象”臂基协作，应对连续自运动空间感知与异构臂基动作协调两大挑战。<br>
◆ 采用稀疏多层级VLM特征进行空间感知，为移动操作提供更强的空间落地表示。<br>
◆ 引入仅训练时使用的未来分支，以世界想象和几何意图作为额外监督，提升感知、操作意图预测与整体学习信号。<br>
◆ 提出MM-APT，通过掩码联合注意力和干净动作x预测，协调分离的操作与移动动作流，增强跨流协作。<br>
◆ 在5000+小时、40万+回合、12个数据集、17种本体上预训练，并在多基准及真实移动操作任务中系统验证。<br>
实验显示其EBench成功率44.71%、RoboCasa365为61.2%、LIBERO为99.1%、LIBERO-Plus为82.8%、真实五任务平均83%，消融也证明关键设计有效。</p></td></tr>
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
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2606.19253">OneCanvas: 3D Scene Understanding via Panoramic Reprojection</a><p>OneCanvas针对现有VLM三维场景理解依赖复杂几何编码器或大训练预算的问题，提出将多视角patch特征聚合到单张等距柱状全景画布的统一表示方法。<br>
◆ 方法核心是将每个patch用深度和相机位姿反投影到3D世界坐标，再按该点相对画布原点的连续经纬度放置到画布上，不做栅格化或跨视角融合。<br>
◆ 为弥补世界坐标坍缩为角度坐标丢失的深度信息，为每个patch特征加入其度量坐标的3D位置嵌入，使所有帧的patch共享同一空间坐标系且无需改动骨干网络。<br>
◆ 预训练VLM像消费普通图像一样直接处理该表示，画布可居中于任意感兴趣的位姿，天然支持机器人与具身AI所需的特定视角情境推理。<br>
◆ 基于该表示引入空间预训练课程：将真实图像中的物体patch特征程序化放置到空白画布的指定3D位置，在线生成覆盖广泛空间推理任务的监督信号，并控制答案分布以减少空间推理捷径。<br>
◆ 实验上在SQA3D和VSI-Bench上取得最先进结果，并在SPBench上泛化到分布外数据，训练算力比性能最接近的竞争者少一个数量级。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30952">MVVBench: Benchmarking 4D Reasoning in Vision-Language Models</a><p>论文针对多视角视频理解中空间与时间证据需联合推理的问题，提出MVVBench基准，用真实多摄像机数据构建单视角不可解、需跨视角跨时间联合推理的4D多视角推理评测。<br>
◆ 问题设计保证单视角歧义性，多数还保证单时刻不可解，覆盖六类能力：隐式/显式属性识别、隐式/显式相对距离、相对相机位姿、组合计数，并配人工问答与严格验证。<br>
◆ 系统分析现有视觉语言模型成败原因，归纳出时间定位错误、跨视角身份断裂、多跳推理脆弱三类典型错误。<br>
◆ 提出推理时激发策略（任务特定思维链脚手架、结构化跨视角证据聚合），无需重训练即可显著提升多视角能力。<br>
◆ 初步证明可验证奖励的强化学习能激发基座模型部分潜在多视角能力，为训练时方法指明方向。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2602.00993">HERMES: A Holistic End-to-End Risk-Aware Multimodal Embodied System with Vision-Language Models for Long-Tail Autonomous Driving</a><p>本文针对混合交通与长尾安全关键场景下端到端自动驾驶规划可靠性不足的问题，提出风险感知的多模态端到端框架HERMES，将长尾语义知识显式融入轨迹规划。<br>
◆ 构建基础模型辅助的标注流程，生成结构化的长尾场景上下文与长尾规划上下文，捕捉以危险为中心的场景信息、机动意图和风险感知规划引导。<br>
◆ 设计三模态驾驶模块，通过意图感知与风险感知条件化，融合多视角视觉观测、自车历史运动与长尾语义指令来生成轨迹。<br>
◆ 在大规模真实世界长尾驾驶基准上实验，整体规划性能及多种安全关键场景均稳定优于近期代表性基线。<br>
◆ 消融实验验证了各主要组件的有效性及其互补作用。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.35823">CoVLM-Bench: A Real-World Benchmark for Cooperative Driving Question Answering and Planning</a><p>论文针对车路协同场景下视觉语言模型问答与轨迹规划缺乏联合评测的问题，提出真实世界基准CoVLM-Bench及统一基线CoVLM-Drive。<br>
◆ 构建了车端与路端配对场景的基准，包含2,196对帧和35,136条协同驾驶问答标注，并将问答与规划放在同一真实场景中联合评测。<br>
◆ 标注融合模型辅助起草、基于记录的计算与人工校验，提供场景化问答、三段式推理依据作为辅助监督，以及由真实自车运动推导的未来轨迹目标。<br>
◆ 规划任务在3秒时域内预测6个路点，直接利用配对视角输入视觉语言模型，无需转换为传统几何表示。<br>
◆ 提出统一基线CoVLM-Drive，直接使用配对视角同时完成协同驾驶问答与协同规划。<br>
◆ 实验表明问答适配提升答案准确率，CoVLM-Drive的FDE低于对比的V2X规划器，且问答初始化与推理监督各自都能降低规划误差。</p></td></tr>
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
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.16233">SceneBench: A Hierarchical Benchmark for Vision-Language Understanding of 3D Scenes</a><p>本文针对现有3D视觉语言基准依赖点云丢失纹理信息、标注忽略层级结构、任务局限于基础识别的问题，提出SceneBench——一个包含966个高斯泼溅重建逼真3D场景的层级化基准。<br>
◆ 采用人机协同标注流程，结合视觉语言模型与约1500小时人工迭代验证，生成超过18.3万个带文本描述和3D边界框的层级语义节点，覆盖场景、房间、功能区、物体组和单个物体五个层级。<br>
◆ 定义三类评估任务：存在性问答探测物体属性，空间智能问答涵盖计数、尺寸比较、距离和方向关系，以及需要跨语义层级多步推理的QRA三元组。<br>
◆ 实验显示当前先进视觉语言模型在基础识别任务上表现良好（检测准确率最高达85%），但在层级与组合推理上显著下降（计数任务降至60%），揭示了现有基准未能捕捉的局限。<br>
◆ SceneBench为在逼真3D环境中开发和评估细粒度空间推理模型提供了现实测试平台。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.04741">Where to Look Matters: Learning Influential Views for VLM-based 3D Visual Grounding</a> · <a href="https://ivsground.github.io/">代码</a><p>本文针对零样本3D视觉定位中依赖启发式规则选择相机视角、忽视定位相关性的问题，提出IVSGround框架，学习面向VLM的影响力视角选择。<br>
◆ 用轻量级视角选择器替代固定启发式规则，训练其识别能为定位提供判别性证据的视角。<br>
◆ 通过推理VLM反馈并采用两阶段拒绝采样生成训练监督信号，解决视角选择器缺乏监督的问题。<br>
◆ 推理时，选择器为每个候选对象预测查询条件化的影响力视角，再由冻结的推理VLM通过对比式定位进行评估。<br>
◆ 在ScanRefer和NR3D数据集上，IVSGround持续优于现有零样本管线，验证了“看哪里”对3D视觉定位的关键作用。</p></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2609.00242">CoLT-Drive: Counterfactual Long-Tail Benchmarking and Knowledge-Preserving Adaptation for Driving Affordance Prediction</a> · <a href="https://github.com/tangzhengxu/CoLT-Drive">代码</a><p>这篇论文指出长尾自动驾驶故障不应仅被归类为罕见物体识别错误，而应从决策层面重新审视，即模型是否理解罕见物体对自车可行高层动作的影响。作者将这一任务形式化为驾驶可供性预测（driving affordance prediction），即根据前视图像、自车运动历史和导航指令输出结构化的纵向-横向元动作对。<br>
◆构建了CoLT-Drive基准，包含3,536个反事实长尾样本，通过将罕见物体插入固定驾驶场景来评估模型在决策层面的预测能力。<br>
◆提出KPA知识保持自适应框架，包含三个组件：结构化的感知到决策提示、基于SLERP的专家合并、以及面向决策状态的RegMoE（基于LoRA的混合专家模块）。<br>
◆RegMoE能够根据不同驾驶决策状态分配轻量化的自适应容量，同时保留预训练模型的开世界知识。<br>
在域内驾驶数据划分和CoLT-Drive上的实验表明，KPA在CoLT-Drive上达到60.8%的动作对准确率，显著优于Qwen3-VL-2B基线（50.3%）和LoRA SFT（32.4%），同时保持有竞争力的域内准确率。</p></td></tr>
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
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18671">Vision-Language Models for Egocentric Video: From Hand-Object Interaction to Embodied AI</a><p>本文是第一篇系统综述以自我中心视频理解中视觉-语言模型（VLM）应用的论文，从传统识别架构到多模态基础模型及具身系统梳理了技术演进脉络。文章围绕任务、数据集、手物交互理解、时序推理、帧与片段选择、多模态表征学习、提示工程、语义对齐和模型适配等多个维度组织文献，特别关注图模型与物体中心推理在建模手-物-动作-场景关系中的作用。<br>
◆首次系统性地将VLM在自我中心视频理解中的研究划分为从识别到具身决策的完整演进路径，填补了该领域综述空白。<br>
◆重点关注图结构与物体中心推理机制在建模长时序手物交互关系中的关键作用。<br>
◆明确指出现有模型在识别可见物体方面表现良好，但在动态交互、动作演化与用户意图理解上仍存在显著不足。<br>
◆提出时序基础推理、交互感知监督、长视频高效处理、多模态融合、图增强表征、跨域泛化、隐私保护与可信评估八大未来优先方向。</p></td></tr>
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
<tr><td>2026.08.08</td><td><a href="https://arxiv.org/pdf/2608.08053">PhysX-CoT: Structured Physical Reasoning from a Single Image to Simulation-Ready 3D Assets</a><p>针对单图生成仿真就绪3D资产中推理隐式、部件布局与局部形状纠缠及物理状态缺乏监督的问题，PhysX-CoT将生成过程重塑为显式结构化的物理推理链，并配合解耦几何与对齐思维链的GRPO优化。<br>
◆ 提出有序可解析的部件级状态轨迹，覆盖分解、2D与3D定位、关系、粗几何和表面线索，并分别施加监督、用于几何条件化及作为奖励目标。<br>
◆ 将几何解耦为3D框承载布局、局部编码承载形状，缓解全局坐标流中布局与形状的纠缠。<br>
◆ 采用CoT对齐的GRPO，联合优化解析有效性、定位、几何、布局与物理一致性。<br>
◆ 在统一协议（同骨干、同数据、冻结解码器重训基线）下，在几何、尺度和物理属性指标上超越最接近的全任务基线。<br>
◆ Oracle、token匹配与状态顺序对照实验表明显式状态具有功能性而非装饰性；在Unreal Engine 5中生成资产以高有效率通过解析、碰撞与关节活动验证。</p></td></tr>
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
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2603.16461">GAP-MLLM: Geometry-Aligned Pre-training for Activating 3D Spatial Perception in Multimodal Large Language Models</a><p>本文针对多模态大语言模型仅靠RGB输入时3D空间感知薄弱的问题，提出几何对齐预训练范式GAP-MLLM以激活其结构感知能力。<br>
◆ 核心洞察：性能差距源于训练范式失配，即文本主导的微调未能激活模型内部的几何表征，而非几何先验不足。<br>
◆ 提出视觉提示联合任务，要求模型在预测语义标签的同时预测稀疏点图，从预训练阶段强制注入几何感知。<br>
◆ 设计多级渐进融合模块与token级门控机制，实现几何先验的自适应整合，且不抑制语义推理能力。<br>
◆ 实验表明该方法显著增强几何特征融合，在3D视觉定位、3D密集描述和3D视频目标检测任务上均取得一致性能提升。</p></td></tr>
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
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2601.13132">SplatReasoner: Enhancing Embodied Reasoning and Grounding by Novel View Synthesis</a><p>针对具身场景理解中固定视角RGB-D记忆因遮挡、截断和视野受限而遗漏关键证据的问题，论文提出SplatReasoner框架，将3D高斯泼溅引入视觉语言模型的推理过程。<br>
◆ 方法核心：给定用户对三维场景的查询，先检索相关观测，再利用3DGS合成以查询为条件的全新视角，揭示回答查询所需的视觉证据。<br>
◆ 创新点：把新视角合成从后处理环节前移到VLM推理流程中，使合成视角直接服务于查询回答与实体定位。<br>
◆ 该框架同时支持具身推理和三维实体定位两项任务，合成视角按查询条件自适应生成。<br>
◆ 实验表明，查询条件化的新视角合成在具身推理和3D定位上均优于固定视角记忆基线与语言嵌入3DGS基线。</p></td></tr>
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
<tr><td>2026.07.05</td><td><a href="https://arxiv.org/pdf/2607.04079">Seeing Once is Enough? Online Geometry-Aware Token Pruning for 3D Question Answering</a><p>本文针对3D问答中多视角输入导致推理计算开销大的问题，提出首个可无缝集成现有MLLM的在线几何感知token剪枝方法，无需额外训练且内存占用更低。<br>
◆ 核心思路是利用深度信息和相机位姿将每帧投影到共享体素空间，识别跨帧空间重叠区域。<br>
◆ 在图像token进入语言模型之前，选择性剪除冗余token，实现高效在线处理。<br>
◆ 该方法可减少多达50%的token使用量，同时保持较低内存消耗。<br>
◆ 将方法应用于Qwen2.5-VL-7B和Qwen3-VL-8B，在ScanQA、SQA3D和OpenEQA-HM3D基准上均取得性能提升。<br>
◆ 与依赖预处理的离线帧选择或token合并方案不同，本方法支持在线处理，无需预先处理全部帧。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2512.20907">PanoGrounder: Bridging 2D and 3D with Panoramic Scene Representations for VLM-based 3D Visual Grounding</a><p>针对传统3D视觉定位模型泛化性差、3D视觉语言数据稀缺的问题，本文提出PanoGrounder框架，将多模态全景场景表示与预训练2D视觉语言模型相结合以实现可泛化的3D视觉定位。<br>
◆ 方法核心是用全景渲染图作为2D与3D之间的中间表示，并融合3D语义与几何特征，使其既可直接输入VLM又因360度视野保留长距离物体间关系。<br>
◆ 设计了紧凑视角集合选择、逐视角文本查询定位、以及将各视角预测通过提升融合为单一3D边界框的三阶段流程。<br>
◆ 在ScanRefer和Nr3D上取得最先进结果，并能泛化到未见过的3D数据集和文本改写。</p></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31388">One Video, One World: Turning Monocular Video into Physical 4D Scenes</a><p>本文提出OVOW，这是首个免训练系统，可从单目视频重建实例级、可仿真的4D网格场景，解决现有4D重建输出缺乏水密拓扑、实例分离和物理接口的问题。<br>
◆ 方法上采用四阶段流水线：视觉语言模型发现、标注并运动分类所有实例，类别感知重建为刚性物体生成逐实例网格、为可变形物体生成拓扑一致的网格序列，迭代渲染匹配优化恢复度量尺度和6DoF位姿轨迹，物理接地装配强制地面接触和物体间支撑。<br>
◆ 关键创新是所有刚性和非刚性运动均通过直接顶点变形建模，无需类别先验或骨骼绑定，输出可直接用于物理仿真与编辑的水密网格场景。<br>
◆ 建立了首个结构化视频到4D评测基准，涵盖几何正确性、实例分离和物理合理性指标，超越视觉保真度；同一流水线还可规模化合成配对的视频到4D仿真数据。<br>
◆ 在两个合成基准（静态和4D）上，OVOW取得最佳整体布局与几何精度以及最低的光度和语义误差，单目视频运行速度比基线快一到两个数量级，下游物理仿真验证了其物理稳定性。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23270">BoxCtrl: 3D-Aware Visual Prompting for Geometric Image Editing</a><p>本文针对指令式图像编辑中三维几何变换（平移、缩放、旋转）难以精确一致的问题，提出BoxCtrl——一种3D感知视觉提示框架，通过将带RGB颜色的三维边界框投影到2D图像作为视觉提示来实现几何编辑。<br>
◆ 方法核心：用三个正交面分别涂以不同RGB颜色的3D边界框作为视觉提示，同时编码位置、尺寸和朝向，提供紧凑直观的上下文示例。<br>
◆ 关键创新：精心设计的边界框将几何控制与外观控制解耦，使模型能在潜空间中学习同色面之间的一致对应关系，从而精确理解几何意图。<br>
◆ 训练策略：采用两阶段范式，先用大规模合成数据做监督微调（SFT）获得基础编辑能力，再用非配对真实数据做在线强化学习（RL）弥合合成到真实的域差距。<br>
◆ 奖励设计：RL阶段使用评估几何精度和视觉保真度的奖励函数，显著提升几何精确性同时保持照片级真实质量。<br>
◆ 实验结果：在平移、旋转、缩放及复合编辑任务上均达到最先进性能，验证了方法的有效性。</p></td></tr>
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
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09142">Decoding Pedestrian Crossing Intention from Egocentric Vision via Vision Language Models</a><p>本文研究从第一人称视角短视频中解码行人过街意图，将任务建模为封闭式视觉问答并利用视觉语言模型进行预测。<br>
◆ 在零样本设置下对三类先进视觉语言模型进行基准测试，发现其仅略优于随机猜测，高层交通推理能力有限。<br>
◆ 采用参数高效微调将视觉语言模型适配到目标任务，微调后模型大幅超越零样本版本，并比专用Transformer基线准确率提升9%。<br>
◆ 引入自我运动、车辆运动和眼动注视等上下文线索可进一步提升预测性能。<br>
◆ 经眼动注视与自我运动引导的微调Qwen3-VL-2B模型相比Transformer基线准确率提升14.5%，刷新第一人称行人意图解码的最优结果。</p></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30307">Grounded 3D-Aware Spatial Vision-Language Modeling</a><p>论文针对空间理解中视觉语言模型缺乏显式视觉证据支撑的问题，提出GR3D统一框架，集成显式2D定位、隐式2D定位和单目3D定位三种互补的定位能力。<br>
◆ 提出隐式定位机制，在生成过程中识别实体提及并插入对应区域token，使模型在产出空间思维链时能即时引用视觉证据。<br>
◆ 设计区域提示的单目3D定位方法，从已定位区域查询预测相机视角下的3D边界框，并结合内参感知归一化和密集几何监督。<br>
◆ 三种定位能力协同将复杂空间理解问题分解为“先定位的2D感知、再3D推理”，形成有效的归纳偏置。<br>
◆ 在有定位和无定位的空间基准测试上均取得一致提升，证明定位不仅服务于定位任务本身，还能普遍增强VLM的空间理解能力。</p></td></tr>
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
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22036">GA-VLN: Geometry-Aware BEV Representation for Efficient Vision-Language Navigation</a><p>本文针对现有视觉语言导航方法依赖密集RGB视频导致令牌冗余、计算开销大且缺乏显式空间结构的问题，提出几何感知BEV表示GA-BEV及导航框架GA-VLN。<br>
◆ 方法核心是将RGB-D输入的视觉特征投影到三维空间并聚合为以智能体为中心的BEV空间地图，在保持几何一致性的同时减少令牌冗余。<br>
◆ 进一步引入预训练3D基础模型的特征注入BEV空间，补充从大规模三维重建任务中学到的隐式结构先验。<br>
◆ 显式深度投影与隐式学习先验互补，形成紧凑但空间表达力强的多模态特征表示，提升导航效率与性能。<br>
◆ 实验表明该方法仅使用导航数据即达到最先进结果，无需DAgger增强或混合VQA训练，验证了框架的鲁棒性与数据效率。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21788">SceneGraphGrounder: Zero-Shot 3D Visual Grounding via Structured Scene Graph Matching</a><p>SceneGraphGrounder针对零样本3D视觉定位中现有VLM方法依赖视角相关推理和隐式表示、空间一致性与可解释性不足的问题，提出将3D定位重构为在重建3D场景图上的结构化图匹配框架。<br>
◆ 引入视觉标记提示策略，使VLM能从2D视图推断物体间关系，并将其提升为融合空间与语义关系的持久3D场景图。<br>
◆ 针对查询构建查询图，与场景图进行约束对齐，从而保证多视角一致性并实现可解释的推理过程。<br>
◆ 在ScanRefer基准上，仅使用RGB-D输入即取得零样本方法中具有竞争力的性能。<br>
◆ 通过在移动机器人上的真实部署，验证了该方法在长时程物理环境中的鲁棒空间推理能力。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21747">Improving 3D Labeling in Self-Driving by Inferring Vehicle Information using Vision Language Models</a><p>本文针对自动驾驶3D车辆标注效率与质量问题，提出利用视觉语言模型零样本推断车辆品牌、型号、代际及3D边界框尺寸以辅助人工标注的方法。<br>
◆ 方法核心：用VLM从图像裁剪中同时推断车辆品牌型号代际并输出准确3D框尺寸，为手动标注提供初始种子。<br>
◆ 评估了迭代提示工程和不同VLM选择对车辆框推断与品牌型号代际识别的影响。<br>
◆ 与强基线相比，该方法不仅精度高，还能缓解VLM给出比初始激光雷达辅助人工标注更优尺寸的特定失败模式（如严重遮挡场景）。<br>
◆ 在公开和私有数据上的实验表明结论可泛化至不同标注者和数据集。<br>
◆ 结果表明将VLM集成到标注流程可减少人工标注时间并提升标注质量。</p></td></tr>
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
<tr><td>2026.04.23</td><td><a href="https://arxiv.org/pdf/2604.21160">Reinforcing 3D Understanding in Point-VLMs via Geometric Reward Credit Assignment</a><p>论文针对点云视觉语言模型中的几何幻觉问题，指出其根源是强化学习中的结构错位而非表示瓶颈，并提出几何奖励信用分配框架加以解决。<br>
◆ 该方法将整体监督信号解耦为特定领域的信号，并仅路由至对应的token片段，把模糊反馈转化为精确梯度更新，实现针对性结构对齐。<br>
◆ 引入重投影一致性项作为跨模态验证器，内化物理约束以惩罚物理上不可能的几何结构。<br>
◆ 在基于ShapeNetCore校准的基准上，3D KPA从0.64提升至0.93，3D边界框IoU达0.686，重投影一致性分数升至0.852。<br>
◆ 上述增益在保持稳健2D定位性能的同时取得，推动模型从生成看似合理的文本输出迈向物理可验证的空间预测。</p></td></tr>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.19105">EgoMotion: Hierarchical Reasoning and Diffusion for Egocentric Vision-Language Motion Generation</a><p>针对第一人称视觉语言运动生成中语义推理与运动学建模相互纠缠、梯度冲突导致多模态对齐和运动质量下降的问题，论文提出分层生成框架EgoMotion，将认知推理与运动控制解耦为两阶段处理。<br>
◆ 认知推理阶段用视觉语言模型将第一人称视觉与语言指令投影到离散运动原语空间，迫使模型学习目标一致的语义表示，弥合高层感知理解与低层动作执行之间的语义鸿沟。<br>
◆ 运动生成阶段以这些离散表征作为条件信号驱动扩散式运动生成器，在连续潜空间中迭代去噪，合成物理合理且时序连贯的三维人体运动轨迹。<br>
◆ 该设计借鉴生物认知推理与运动控制的解耦机制，从架构层面缓解推理与生成联合优化带来的梯度冲突。<br>
◆ 大量实验表明EgoMotion达到当前最优性能，生成的运动会话在语义对齐与运动学质量上均优于现有方法。</p></td></tr>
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
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.08921">TAIHRI: Task-Aware 3D Human Keypoints Localization for Close-Range Human-Robot Interaction</a> · <a href="https://github.com/Tencent/TAIHRI">代码</a><p>本文针对近距离人机交互中机器人更关注任务相关身体部位在自视角相机坐标系下精确度量定位的问题，提出首个面向近距离人机交互感知的视觉语言模型TAIHRI。<br>
◆ 方法核心是将3D关键点量化到有限交互空间，通过下一词元预测进行2D关键点推理，从而精确定位关键身体部位的3D空间坐标。<br>
◆ 模型能够理解用户的运动指令，并将机器人注意力引导至与任务最相关的关键点上。<br>
◆ 该方法可无缝适配自然语言控制或全局空间人体网格恢复等下游任务。<br>
◆ 在自视角交互基准上的实验表明，TAIHRI对任务关键身体部位的估计精度优于现有方法。<br>
◆ 该工作为具身人机交互领域开辟了新的研究路径。</p></td></tr>
<tr><td>2026.04.09</td><td><a href="https://arxiv.org/pdf/2604.07997">Few-Shot Incremental 3D Object Detection in Dynamic Indoor Environments</a> · <a href="https://github.com/zyrant/FI3Det">代码</a><p>本文针对动态室内环境中增量3D检测依赖新类大量标注的问题，提出FI3Det少样本增量3D检测框架，利用视觉语言模型学习未见类别知识以实现高效感知。<br>
◆ 在基阶段引入VLM引导的未知物体学习模块，利用VLM挖掘未知物体并提取2D语义特征与类无关3D边界框等综合表征。<br>
◆ 设计加权机制，根据空间位置和框内特征一致性对点级与框级特征贡献进行重加权，以缓解表征噪声。<br>
◆ 提出门控多模态原型印记模块，由对齐的2D语义与3D几何特征构建类别原型并计算分类分数，再通过多模态门控融合实现新物体检测。<br>
◆ 作为首个少样本增量3D目标检测框架，在ScanNet V2和SUN RGB-D上建立批处理与序列两种评估设置，实验结果一致且显著优于基线方法。</p></td></tr>
<tr><td>2026.03.27</td><td><a href="https://arxiv.org/pdf/2603.26837">SpatialAnt: Autonomous Zero-Shot Robot Navigation via Active Scene Reconstruction and Visual Anticipation</a><p>本文针对零样本视觉语言导航中自建场景重建不完整且含噪声、难以直接用于真实机器人部署的问题，提出SpatialAnt零样本导航框架，通过物理接地与视觉预判弥合不完美自重建与鲁棒执行之间的差距。<br>
◆ 提出物理接地策略，为单目视觉重建恢复绝对度量尺度，解决自建地图尺度缺失问题。<br>
◆ 提出视觉预判机制，不将噪声点云当作绝对空间参考，而是渲染未来观测以支持反事实推理，剪除与人类指令矛盾的路径。<br>
◆ 在仿真环境中显著超越现有零样本方法，R2R-CE成功率达66%，RxR-CE成功率达50.8%。<br>
◆ 在Hello Robot真实机器人上部署验证，在挑战性真实场景中取得52%的成功率，证实框架的效率与有效性。</p></td></tr>
<tr><td>2026.03.27</td><td><a href="https://arxiv.org/pdf/2603.26362">HandVQA: Diagnosing and Improving Fine-Grained Spatial Reasoning about Hands in Vision-Language Models</a><p>本文针对视觉语言模型在精细手部空间推理上的系统性缺陷，提出HandVQA大规模诊断基准，通过多选题形式评估模型对手部关节空间关系的理解。<br>
◆ 基于FreiHAND、InterHand2.6M、FPHA等高质量3D手部数据集构建了超过160万个受控多选题，覆盖角度、距离和相对位置等空间关系探测。<br>
◆ 对LLaVA、DeepSeek和Qwen-VL等主流模型在基座与LoRA微调设置下进行系统评测，揭示了幻觉手指部位、几何解读错误和泛化能力差等系统性局限。<br>
◆ 验证了从该基准学到的3D空间知识可零样本迁移至下游任务，在手势识别上提升10.33%、手物交互上提升2.63%，表明基准兼具诊断与改进路径的双重价值。</p></td></tr>
<tr><td>2026.03.26</td><td><a href="https://arxiv.org/pdf/2603.25791">ArtHOI: Taming Foundation Models for Monocular 4D Reconstruction of Hand-Articulated-Object Interactions</a><p>本文提出ArtHOI，首次实现从单目RGB视频重建4D人手-关节物体交互，采用基于优化的框架整合并精炼多个基础模型的先验。<br>
◆ 提出自适应采样精炼（ASR）方法，优化物体的度量尺度与位姿，将归一化网格锚定到世界空间。<br>
◆ 提出多模态大语言模型引导的手-物对齐方法，利用接触推理信息作为手-物网格组合优化的约束。<br>
◆ 贡献两个新数据集ArtHOI-RGBD和ArtHOI-Wild，用于全面评测该任务。<br>
◆ 大量实验验证ArtHOI在多样物体与交互场景下的鲁棒性与有效性。</p></td></tr>
<tr><td>2026.03.26</td><td><a href="https://arxiv.org/pdf/2603.25411">HiSpatial: Taming Hierarchical 3D Spatial Understanding in Vision-Language Models</a><p>论文针对视觉语言模型在3D空间理解上缺乏类人空间智能的问题，提出将3D空间理解学习分解为从几何感知到抽象空间推理四个递进层级的层次化框架，并据此构建自动化数据生成流程与RGB-D视觉语言模型。<br>
◆ 方法上提出四层级递进框架，将VLM的3D空间理解学习从几何感知逐步过渡到高级空间推理，为任务设计提供原则性指导。<br>
◆ 构建自动化流水线处理约500万张图像、超4500万个物体，生成覆盖多任务多场景的3D空间VQA对用于监督微调。<br>
◆ 开发RGB-D视觉语言模型，引入度量尺度点图作为辅助输入以进一步增强空间理解能力。<br>
◆ 实验表明该方法在多个空间理解与推理基准上达到最先进性能，超越专用空间模型及Gemini-2.5-pro、GPT-5等大型专有系统。<br>
◆ 分析揭示了各层级任务之间的明显依赖关系，为多层级任务设计如何促进3D空间智能涌现提供了新见解。</p></td></tr>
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
<tr><td>2026.03.17</td><td><a href="https://arxiv.org/pdf/2603.14497">WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning</a><p>针对自动驾驶中视觉语言模型空间理解不足与世界模型高层面语义推理欠缺的问题，论文提出WorldVLM混合架构，将视觉语言模型与世界模型统一起来以兼顾上下文推理与动态预测。<br>
◆ 核心方法是让高层视觉语言模型生成行为指令来引导驾驶世界模型，使驾驶决策既具备可解释性又具备上下文感知能力。<br>
◆ 架构设计上发挥两类模型的互补优势：视觉语言模型负责基于场景上下文的驾驶行为决策，世界模型负责内化环境动态并预测未来场景演化。<br>
◆ 论文系统评估了多种条件引导策略，即如何将视觉语言模型输出的行为指令有效注入世界模型进行条件化预测。<br>
◆ 研究还总结了该混合架构在设计与集成中面临的关键挑战，为后续融合VLM与WM的自动驾驶系统提供了实践洞察。<br>
◆ 整体创新在于首次将世界模型作为由VLM指令引导的可解释驾驶执行器，兼顾泛化能力与动态预测精度，为端到端自动驾驶提供新范式。</p></td></tr>
<tr><td>2026.03.11</td><td><a href="https://arxiv.org/pdf/2603.13399">FlowAD: Ego-Scene Interactive Modeling for Autonomous Driving</a><p>论文针对现有自动驾驶环境建模忽视自车运动对观测反馈的问题，提出自车-场景交互建模范式及基于场景流的通用框架FlowAD。<br>
◆ 创新性地将自车-场景交互表示为相对自车的场景流，使自车运动反馈能在特征学习模式中建模，并可直接利用现有日志回放数据集而非场景仿真。<br>
◆ 提出自车引导的场景划分方法，由自车前进方向和转向速度直接塑造基本流单元，以量化场景流并体现自车运动影响。<br>
◆ 基于流单元进行空间与时间流预测，建模场景流的空间位移与时间变化动态，并通过任务感知增强以对象级和区域级策略服务多种下游任务。<br>
◆ 提出Frames before Correct Planning（FCP）新指标以评估场景理解能力，在开环与闭环评测中验证了框架在感知、端到端规划与VLM分析上的通用性与有效性。<br>
◆ 实验显示FlowAD在nuScenes上较SparseDrive降低19%碰撞率、FCP提升1.39帧（60%），并在Bench2Drive上取得51.77的驾驶分数。</p></td></tr>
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
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2601.05611">FLARE: Learning Future-Aware Latent Representations from Vision-Language Models for Autonomous Driving</a><p>针对现有端到端自动驾驶方法依赖人工语言标注、离散语言token与连续驾驶轨迹不匹配的问题，本文提出FLARE框架，通过自监督未来特征预测激活预训练视觉语言模型的视觉语义能力，无需语言监督。<br>
◆ 摒弃文本对齐，引入自监督未来特征预测目标，迫使模型在潜在空间中直接预测场景动态与自车运动，从大规模无标注轨迹数据中学习鲁棒驾驶表征。<br>
◆ 将组相对策略优化（GRPO）融入规划过程，进一步细化决策质量。<br>
◆ 在NAVSIM基准上取得最先进性能，验证了通过预测性自监督而非显式语言生成来利用VLM知识的有效性。</p></td></tr>
<tr><td>2026.03.08</td><td><a href="https://arxiv.org/pdf/2603.07660">Holi-Spatial: Evolving Video Streams into Holistic 3D Spatial Intelligence</a><p>本文针对现有3D空间理解数据集依赖人工标注、规模受限且存在领域鸿沟的问题，提出Holi-Spatial——首个从原始视频全自动构建的大规模空间感知多模态数据集及其数据策管流程。<br>
◆ 提出全自动数据构建管线，无需人工干预即可从原始视频生成空间感知多模态数据，支持从3DGS重建与渲染深度图到对象级与关系级语义标注的多层次空间监督。<br>
◆ 构建Holi-Spatial-4M，包含12K优化3DGS场景、1.3M二维掩码、320K三维边界框、320K实例描述、1.2M三维定位实例及1.2M空间QA对，覆盖几何、关系与语义推理任务。<br>
◆ 在ScanNet、ScanNet++和DL3DV等数据集上，数据策管质量显著优于现有前馈与逐场景优化方法。<br>
◆ 使用该数据集微调视觉语言模型进行空间推理任务，模型性能获得大幅提升。</p></td></tr>
<tr><td>2026.03.02</td><td><a href="https://arxiv.org/pdf/2509.24385">Vid-LLM: A Compact Video-based 3D Multimodal LLM with Reconstruction-Reasoning Synergy</a><p>本文针对现有3D多模态大模型依赖3D数据输入、可扩展性与泛化性受限的问题，提出Vid-LLM，一种直接处理视频输入而无需外部3D数据的紧凑型3D多模态大模型。<br>
◆ 方法上直接利用几何先验提升场景感知性能，实现重建与推理的协同。<br>
◆ 设计跨任务适配器CTA模块，将3D几何先验与视觉语言表示紧凑对齐。<br>
◆ 引入度量深度模型，从重建结果中恢复真实尺度几何，保证几何一致性与完整性。<br>
◆ 采用两阶段蒸馏优化策略微调模型，实现快速收敛并稳定训练。<br>
◆ 在3D问答、3D密集描述和3D视觉定位等多项基准上验证了有效性，展现优越的多任务能力。</p></td></tr>
<tr><td>2026.03.01</td><td><a href="https://arxiv.org/pdf/2603.00905">pySpatial: Generating 3D Visual Programs for Zero-Shot Spatial Reasoning</a><p>pySpatial针对多模态大模型难以理解三维空间世界的问题，提出一个通过生成Python代码调用空间工具的视觉编程框架，实现零样本三维空间推理。<br>
◆ 方法核心：模型根据图像序列和自然语言查询，组合调用三维重建、相机位姿恢复、新视角渲染等空间工具函数，将原始二维输入转换为可探索的三维场景，使模型能在结构化空间表示上进行显式推理。<br>
◆ 零样本特性：整个框架无需梯度微调，完全在零样本设置下运行，降低了训练成本与数据依赖。<br>
◆ 基准测试表现：在MindCube和Omni3D-Bench两个挑战性基准上持续超越强MLLM基线，例如在MindCube上比GPT-4.1-mini高出12.94%。<br>
◆ 真实场景验证：开展真实世界室内导航实验，机器人利用pySpatial生成的路径规划成功穿越复杂环境，证明方法的实际有效性。</p></td></tr>
<tr><td>2026.02.26</td><td><a href="https://arxiv.org/pdf/2602.22549">DrivePTS: A Progressive Learning Framework with Textual and Structural Enhancement for Driving Scene Generation</a><p>本文针对驾驶场景生成中几何条件相互依赖导致独立控制失效、语义与结构细节不足的问题，提出渐进学习框架DrivePTS，通过文本与结构增强实现高保真可控生成。<br>
◆ 采用渐进学习策略缓解高清地图与3D边界框之间的条件依赖，并引入显式互信息约束加以强化。<br>
◆ 利用视觉语言模型生成覆盖六个语义方面的多视角分层描述，提供细粒度文本引导以改善背景建模。<br>
◆ 设计频率引导的结构损失，增强模型对高频元素的敏感度，提升前景结构保真度。<br>
◆ 实验表明该方法在生成多样驾驶场景的保真度与可控性上达到最新水平，并能成功生成此前方法失败的罕见场景，展现出强泛化能力。</p></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06041">Predicting Camera Pose from Perspective Descriptions for Spatial Reasoning</a><p>论文针对多模态大模型在多视角空间推理中难以建立跨视角3D一致理解并推理新视角的问题，提出姿态感知多图框架CAMCUE，以相机姿态作为跨视角融合与新视角推理的显式几何锚点。<br>
◆ 将每个视角的姿态注入视觉token，实现姿态感知的跨视角特征融合。<br>
◆ 将自然语言视角描述直接定位到目标相机姿态，避免测试时耗时的搜索匹配。<br>
◆ 生成姿态条件下的想象目标视图，辅助回答视角转换问题。<br>
◆ 构建CAMCUE-DATA数据集，含27,668条训练和508条测试实例，并提供人工标注视角描述以评估对自然语言的泛化。<br>
◆ 总体准确率提升9.06%，从自然语言描述预测目标姿态的旋转20°内准确率超90%、平移误差在0.5阈值内，推理时间由256.6秒降至1.45秒。</p></td></tr>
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
<tr><td>2026.01.19</td><td><a href="https://arxiv.org/pdf/2508.10427">STRIDE-QA: Visual Question Answering Dataset for Spatiotemporal Reasoning in Urban Driving Scenes</a><p>本文针对现有视觉语言模型因静态网络图文训练而难以进行精确时空推理的问题，提出STRIDE-QA——基于东京100小时多传感器驾驶数据构建的大规模城市驾驶场景时空推理VQA数据集。<br>
◆ 数据集规模达1600万问答对、27万帧，是城市驾驶时空推理领域最大的VQA数据集，覆盖多样且具有挑战性的真实驾驶条件。<br>
◆ 依托3D边界框、分割掩码和多目标轨迹等自动生成的密集标注，支持以物体为中心和以自我为中心两类推理。<br>
◆ 提出三项新颖QA任务，要求空间定位与时间预测，实现物理落地的推理评估。<br>
◆ 基准测试显示现有通用VLM表现接近零，尤其在预测一致性上几乎无得分。<br>
◆ 在STRIDE-QA上微调后，VLM空间定位成功率达55%、未来运动预测一致性达28%，较通用模型近乎零分显著提升，为安全关键自动驾驶系统提供可靠基础。</p></td></tr>
<tr><td>2026.01.16</td><td><a href="https://arxiv.org/pdf/2601.11442">Map2Thought: Explicit 3D Spatial Reasoning via Metric Cognitive Maps</a><p>论文针对3D视觉语言模型缺乏显式可解释空间推理的问题，提出Map2Thought框架，通过度量认知地图与认知思维链实现可解释的3D空间推理。<br>
◆ 提出Metric-CogMap统一空间表征，融合离散网格用于关系推理与连续度量尺度表示用于精确几何理解。<br>
◆ 提出Cog-CoT在Metric-CogMap基础上通过向量运算、包围盒距离和遮挡感知外观顺序等确定性操作进行显式几何推理，生成可解释的推理轨迹。<br>
◆ 实验表明该方法仅用一半监督数据即达59.9%准确率，接近全数据训练的60.9%基线。<br>
◆ 在VSI-Bench上于10%、25%、50%训练子集下分别持续超越最先进方法5.3%、4.8%和4.0%。</p></td></tr>
<tr><td>2026.01.12</td><td><a href="https://arxiv.org/pdf/2503.22976">From Flatland to Space: Teaching Vision-Language Models to Perceive and Reason in 3D</a><p>本文针对现有大型视觉语言模型空间感知能力不足、难以推理复杂三维场景的问题，提出不引入3D表示、而是利用空间相关图像数据释放模型潜力的方法。<br>
◆ 构建了基于三维真值场景数据的2D空间数据生成与标注流水线，可生成从基础感知到复杂推理的多样化空间任务。<br>
◆ 基于该流水线从多个公开数据集的数千场景中构建了大规模数据集SPAR-7M。<br>
◆ 提出SPAR-Bench基准，支持单视图和多视图输入，比现有空间基准更全面地评估空间能力。<br>
◆ 在SPAR-7M和大规模2D数据上训练后，模型在2D空间基准上达到最先进性能。<br>
◆ 在3D任务特定数据上进一步微调后取得有竞争力的结果，验证了数据集对增强空间推理的有效性。</p></td></tr>
<tr><td>2026.01.07</td><td><a href="https://arxiv.org/pdf/2601.03956">CoINS: Counterfactual Interactive Navigation via Skill-Aware VLM</a><p>本文针对现有VLM导航器仅能被动避障、缺乏对机器人物理能力理解而无法主动清理阻塞路径的问题，提出CoINS分层框架，通过技能感知VLM实现反事实交互导航。<br>
◆ 微调出InterNav-VLM模型，将技能可供性与具体约束参数融入输入上下文，并锚定到度量尺度环境表示中。<br>
◆ 通过在自建InterNav数据集上微调内化反事实推理逻辑，使模型隐式评估移除物体对导航连通性的因果效应，从而判断交互必要性与目标选择。<br>
◆ 利用强化学习构建综合技能库，引入面向可通行性的策略以操作多样物体完成路径清理，实现高层规划与底层执行的衔接。<br>
◆ 在Isaac Sim中提出系统化基准，同时评估交互导航的推理与执行两方面能力。<br>
◆ 仿真与真实实验表明CoINS显著优于代表性基线，总体成功率高17%，复杂长时程场景提升超80%。</p></td></tr>
<tr><td>2025.12.23</td><td><a href="https://arxiv.org/pdf/2512.20557">Learning to Reason in 4D: Dynamic Spatial Understanding for Vision Language Models</a><p>本文针对视觉语言模型在动态空间推理（DSR）上的不足，提出DSR Suite，从数据集、基准和模型三方面系统提升其能力。<br>
◆ 设计自动化流水线，利用视觉基础模型从真实视频中提取相机位姿、局部点云、物体掩码、朝向和3D轨迹等几何与运动信息，生成DSR-Train训练集和经人工精修的DSR-Bench评测基准。<br>
◆ 数据强调真实视频来源、物体与场景级3D要求、视角变换、多物体交互以及细粒度过程性答案，相比已有工作更贴近真实动态场景。<br>
◆ 提出轻量级几何选择模块（GSM），将问题语义与预训练4D重建先验结合，提取与问题相关的几何知识为紧凑几何token，避免无关信息干扰模型。<br>
◆ 实验表明，将DSR-Train与GSM集成到Qwen2.5-VL-7B后，其动态空间推理能力显著增强，同时在通用视频理解基准上保持原有准确率。</p></td></tr>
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
<tr><td>2025.12.08</td><td><a href="https://arxiv.org/pdf/2512.01821">Seeing through Imagination: Learning Scene Geometry via Implicit Spatial World Modeling</a><p>论文针对多模态大模型空间推理能力薄弱、仅靠文本描述调优导致“视觉文盲”的问题，提出MILO隐式空间世界建模范式，通过视觉生成器提供几何感知反馈，将符号推理隐式锚定于感知经验。<br>
◆ MILO模拟人类空间想象力，用视觉生成器为MLLM提供几何感知反馈，弥合文本符号与视觉表征之间的鸿沟。<br>
◆ 提出RePE相对位置编码方案，捕捉相机位姿的相对变换，性能优于绝对坐标系编码。<br>
◆ 构建GeoGen大规模几何感知生成数据集，含约2241个视频和67827个观测-动作-结果三元组，支撑模型训练。<br>
◆ 实验表明该方法在多个基线和基准上显著提升空间推理能力，增强对三维空间的整体理解。</p></td></tr>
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
<tr><td>2025.11.18</td><td><a href="https://arxiv.org/pdf/2511.11239">Beyond Flatlands: Unlocking Spatial Intelligence by Decoupling 3D Reasoning from Numerical Regression</a><p>本文针对现有视觉语言模型因输入阶段几何编码器计算昂贵与2D特征浅层化、输出阶段离散分词器无法生成精确连续数值的双重瓶颈而难以理解真实3D空间智能的问题，提出GEODE架构，通过解耦3D推理与数值生成加以解决。<br>
◆ 方法核心是为主VLM增加两个即插即用模块，实现空间推理与数值回归的分工协作。<br>
◆ 解耦推理模块DRM作为空间协处理器，通过交叉注意力对齐显式3D数据与2D视觉特征，并将空间思维链逻辑蒸馏为可注入的理由令牌。<br>
◆ 直接回归头DRH采用“嵌入即数值”范式，将专用控制令牌路由至轻量MLP，精确连续回归标量与3D边界框。<br>
◆ 两模块协同使1.5B参数模型充当高层语义调度器，在空间推理任务上达到可与7B以上模型媲美的先进性能。</p></td></tr>
<tr><td>2025.11.08</td><td><a href="https://arxiv.org/pdf/2505.01322">FreeInsert: Disentangled Text-Guided Object Insertion in 3D Gaussian Scene without Spatial Priors</a><p>本文针对3D场景文本驱动物体插入依赖2D掩码或3D包围盒等空间先验、难以保证插入物体一致性的问题，提出FreeInsert框架，利用MLLM、LGM和扩散模型将物体生成与空间放置解耦，实现无空间先验的无监督灵活插入。<br>
◆ 提出基于MLLM的解析器，从用户指令中提取物体类型、空间关系和附着区域等结构化语义，同时指导插入物体的3D一致性重建与自由度学习。<br>
◆ 利用MLLM的空间推理能力初始化物体的位姿与尺度，摆脱对人工空间先验的依赖。<br>
◆ 设计分层且具空间感知的细化阶段，融合空间语义与MLLM推断的先验以优化物体放置精度。<br>
◆ 使用插入物体图像提升外观质量，增强插入结果的视觉保真度。<br>
◆ 实验表明该方法在无空间先验条件下实现了语义连贯、空间精确、视觉逼真的3D物体插入，提供了更友好灵活的编辑体验。</p></td></tr>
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
<tr><td>2025.10.07</td><td><a href="https://arxiv.org/pdf/2510.21746">Avi: Action from Volumetric Inference</a> · <a href="https://avi-3drobot.github.io/">代码</a><p>针对现有VLA模型依赖2D视觉输入与端到端动作策略学习、缺乏3D空间推理能力的问题，本文提出Avi架构，将机器人动作生成重构为基于3D点云与语言场景理解的几何推理任务。<br>
◆ 方法核心：以3D多模态大语言模型为基础，输入3D点云与语言指令，直接生成下一时刻点云，再通过经典几何变换显式计算动作，而非训练动作token。<br>
◆ 不依赖此前动作token的预测，避免不透明策略学习，使高层语言指令与底层执行之间建立可解释的结构化推理链路。<br>
◆ 借助3D表示的空间推理，模型对遮挡、相机位姿变化和视角改变具有鲁棒性，并具备可泛化的行为表现。<br>
◆ 初步实验结果表明，3D视觉语言推理可作为可扩展、鲁棒机器人系统的基础范式。</p></td></tr>
<tr><td>2025.09.14</td><td><a href="https://arxiv.org/pdf/2509.22674">Pathological Truth Bias in Vision-Language Models</a><p>论文针对视觉语言模型在标准基准下难以暴露的系统性可信度缺陷，提出MATS多模态行为审计框架以检测模型是否拒绝视觉上被推翻的陈述，并设计空间一致性分数SCS与错误同意率IAR两项指标。<br>
◆ 方法要点：MATS通过构造视觉与文本相矛盾的空间陈述，量化模型对错误说法的接受倾向，SCS衡量模型判断与视觉证据的一致程度，IAR衡量模型错误同意被视觉反驳陈述的比例。<br>
◆ 主要结果：指令微调的生成式VLM（LLaVA 1.5、QwenVLchat）SCS极低、IAR很高，表现出病理性的真实性偏差；而对比式编码器（CLIP、SigLIP）鲁棒性明显更强。<br>
◆ 因果定位：激活修补将生成式模型的失败位点定位在中后期交叉注意力，对比式模型则定位在池化投影组件，揭示两类架构的失败机制不同。<br>
◆ 修复启示：这些失败位点为具体修复路径提供了依据，表明可通过针对性干预改善生成式VLM对视觉反证陈述的拒绝能力。</p></td></tr>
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
<tr><td>2025.08.26</td><td><a href="https://arxiv.org/pdf/2312.09625">Weakly-Supervised 3D Visual Grounding based on Visual Language Alignment</a><p>本文针对3D视觉定位中需大量边界框标注的问题，提出弱监督方法3D-VLA，基于视觉语言对齐实现文本到3D目标的定位。<br>
◆ 利用大规模视觉语言模型对齐文本与2D图像的语义能力，结合2D图像与3D点云的自然对应关系，隐式构建文本与3D点云的对应，训练中无需细粒度框标注。<br>
◆ 推理阶段仅凭学习到的文本-3D对应即可将文本查询定位到3D目标物体，无需2D图像输入。<br>
◆ 是首个引入大规模视觉语言模型以弱监督方式研究3D视觉定位的工作。<br>
◆ 在ReferIt3D和ScanRefer数据集上的大量实验表明，该方法达到与全监督方法相当甚至更优的结果。</p></td></tr>
<tr><td>2025.08.12</td><td><a href="https://arxiv.org/pdf/2508.09061">VLM-3D:End-to-End Vision-Language Models for Open-World 3D Perception</a><p>本文针对自动驾驶开放世界3D感知中未见类别识别难及现有VLM方法多阶段误差传播的问题，提出首个端到端框架VLM-3D，使视觉语言模型直接完成3D几何感知。<br>
◆ 采用LoRA低秩适配，以极低计算开销将VLM高效迁移至驾驶任务。<br>
◆ 设计联合语义-几何损失：早期用token级语义损失保证稳定收敛，后期引入3D IoU损失精化3D框预测。<br>
◆ 在nuScenes数据集上验证，联合损失使感知精度提升12.8%，充分证明方法的有效性与先进性。</p></td></tr>
<tr><td>2025.07.21</td><td><a href="https://arxiv.org/pdf/2507.15428">EgoPrune: Efficient Token Pruning for Egomotion Video Reasoning in Embodied Agent</a><p>本文针对第一人称视角（自运动）视频推理中视觉语言模型计算开销过大的问题，提出免训练的词元剪枝方法EgoPrune，利用自运动视频的时空连续性与运动约束提升推理效率。<br>
◆ 方法包含三个组件：基于EmbodiedR改进的关键帧选择器实现时间高效采样，透视感知冗余过滤（PARF）通过视角变换对齐视觉词元并去除冗余，基于最大边际相关（MMR）的词元选择器联合考虑视觉-文本相关性与帧内多样性。<br>
◆ 在两个自运动视频基准上，EgoPrune在各剪枝比例下均稳定优于现有免训练方法，同时显著降低FLOPs、内存占用与延迟。<br>
◆ 方法为免训练设计，无需额外微调即可适配现有视觉语言模型。<br>
◆ 在配备Jetson Orin NX 16GB边缘设备的具身智能体上完成部署，验证了其真实场景下的高效性与端侧自运动视频推理的适用性。</p></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.13363">Just Add Geometry: Gradient-Free Open-Vocabulary 3D Detection Without Human-in-the-Loop</a> · <a href="https://github.com/atharv0goel/open-world-3D-det">代码</a><p>本文针对3D目标检测受限于狭窄类别体系和昂贵人工标注的问题，提出利用2D视觉语言模型与几何信息实现无需人工标注、无需训练的开放词汇3D检测方法。<br>
◆ 使用2D视觉语言检测器生成文本条件候选框，并用SAM分割后结合相机几何与LiDAR或单目伪深度反投影到3D空间。<br>
◆ 提出基于DBSCAN聚类和旋转卡壳的几何膨胀策略，无需训练即可推断3D边界框。<br>
◆ 构建Pseudo-nuScenes数据集，通过雾增强和仅RGB输入模拟恶劣真实场景。<br>
◆ 实验表明该方法在LiDAR和纯RGB-D等多种设置下均取得有竞争力的定位性能，且保持免训练和开放词汇特性。<br>
◆ 开源代码与资源，凸显2D基础模型在可扩展3D感知中的潜力。</p></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.04509">MVL-Loc: Leveraging Vision-Language Model for Generalizable Multi-Scene Camera Relocalization</a><p>针对传统深度学习相机重定位方法仅限单场景、泛化性与鲁棒性不足的问题，本文提出MVL-Loc，一个利用视觉语言模型预训练世界知识并融合多模态数据的端到端多场景6-DoF相机重定位框架。<br>
◆ 方法上引入视觉语言模型的预训练世界知识，并结合多模态数据，实现室内外多场景的泛化能力。<br>
◆ 创新性地以自然语言作为指导工具，引导多场景学习过程，促进对复杂场景的语义理解并捕捉物体间的空间关系。<br>
◆ 框架为端到端设计，可同时适用于室内和室外环境，突破了传统单场景重定位方法的局限。<br>
◆ 在7Scenes和Cambridge Landmarks数据集上的大量实验表明，MVL-Loc在真实世界多场景相机重定位中具有鲁棒性并达到最先进性能。<br>
◆ 实验结果显示，该方法在位置估计和方向估计两方面的精度均得到提升。</p></td></tr>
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
<tr><td>2025.05.08</td><td><a href="https://arxiv.org/pdf/2505.04911">SpatialPrompting: Keyframe-driven Zero-Shot Spatial Reasoning with Off-the-Shelf Multimodal Large Language Models</a><p>本文针对现有3D空间推理方法依赖昂贵3D专用微调和点云等专用输入的问题，提出SpatialPrompting框架，利用现成多模态大语言模型的推理能力实现零样本3D空间推理。<br>
◆ 方法核心是关键的帧驱动提示生成策略，无需3D专用输入和微调。<br>
◆ 采用视觉语言相似度、马氏距离、视场角和图像清晰度等指标从图像序列中选取多样且信息丰富的关键帧。<br>
◆ 将关键帧与对应相机位姿数据结合，有效抽象空间关系并推断复杂3D结构。<br>
◆ 在ScanQA和SQA3D等基准数据集上多项指标达到最先进的零样本性能。<br>
◆ 提供了更简单、可扩展的替代方案，建立了利用直观视觉和位置线索进行灵活空间推理的新范式。</p></td></tr>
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
<tr><td>2025.04.04</td><td><a href="https://arxiv.org/pdf/2412.06613">3D Spatial Understanding in MLLMs: Disambiguation and Evaluation</a><p>本文针对多模态大模型在复杂三维环境中难以精确定位和消歧目标物体的问题，提出简单有效的技术来增强模型的情境物体定位与消歧能力。<br>
◆ 明确界定“情境物体定位与消歧”这一新挑战，其约束比传统三维密集描述更严格，尤其要求保证目标独占性。<br>
◆ 面向协作机器人场景，强调模型需在存在相似干扰物时生成清晰、具空间感知的指令以有效引导人类。<br>
◆ 提出简单而有效的模型增强技术，提升目标物体的定位与消歧能力。<br>
◆ 在传统句子相似度评估指标上达到最先进性能。<br>
◆ 通过三维视觉定位模型验证了模型三维空间理解能力的提升。</p></td></tr>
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
<tr><td>2025.02.13</td><td><a href="https://arxiv.org/pdf/2502.08903">3D-Grounded Vision-Language Framework for Robotic Task Planning: Automated Prompt Synthesis and Supervised Reasoning</a><p>本文针对多模态大模型缺乏三维场景定位能力、识别精度低且易产生幻觉等问题，提出一种融合2D提示合成模块与小型语言模型监督的3D视觉语言机器人任务规划框架。<br>
◆ 方法核心是通过将2D图像映射到点云实现自动提示合成，使仅基于2D图像和文本训练的VLM无需人工干预即可自主提取精确3D空间信息，显著增强场景理解能力。<br>
◆ 引入小型语言模型对VLM输出进行监督，有效抑制幻觉并确保生成可靠、可执行的机器人控制代码。<br>
◆ 框架无需在新环境中重新训练，提升了成本效率与运行鲁棒性。<br>
◆ 实验表明该方法任务成功率达96.0%，优于其他方法；消融实验显示移除2D提示合成模块或输出监督模块会导致成功率下降67%，验证了两个模块的关键作用。</p></td></tr>
</tbody>
</table>

</details>

[2026-12](#m-2026-12) · [2026-11](#m-2026-11) · [2026-10](#m-2026-10) · [2026-09](#m-2026-09) · [2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06) · [2026-05](#m-2026-05) · [2026-04](#m-2026-04) · [2026-03](#m-2026-03) · [2026-02](#m-2026-02) · [2026-01](#m-2026-01) · [2025-12](#m-2025-12) · [2025-11](#m-2025-11) · [2025-10](#m-2025-10) · [2025-09](#m-2025-09) · [2025-08](#m-2025-08) · [2025-07](#m-2025-07) · [2025-06](#m-2025-06) · [2025-05](#m-2025-05) · [2025-04](#m-2025-04) · [2025-03](#m-2025-03) · [2025-02](#m-2025-02)

<h2 id="m-2026-12">2026-12 · 29 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 29 篇</summary>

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
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47935">Reflex-RUA: Fast and Cost-Effective Robot Use Agents via Co-Evolved Wrappers and Mixture-of-Policies</a><p>本文针对机器人使用智能体中大模型每步调用慢且贵、分层方案存在指令失配与验证开销大的问题，提出Reflex-RUA高效分层框架。<br>
◆ 核心设计一：快慢混合策略，常规操作交给基于156万细粒度子任务训练的世界-动作模型ReflexWAM，遇错误、停滞或精度关键步骤时切换到慢速VLM驱动的3D定位分支。<br>
◆ 核心设计二：可学习包装器由两个轻量VLM组成，顾问提供分布内子任务表述以避免重试，快速裁判在线监控并仅在需要时唤醒System 2，降低执行开销。<br>
◆ 核心设计三：离线递归协同进化，外部智能体诊断失败以改进执行策略与诊断流程，数据飞轮利用闭环轨迹重训两个包装器模型。<br>
◆ 提供Turbo与Flash两种模式，前者由System 2决定分支切换以追求最高精度，后者默认走快速分支、仅在出错或停滞时启用慢分支。<br>
◆ 在RoboDojo上Turbo达80.1%成功率和83.5进度分，API成本较RoboProbe降86.9%、较HexaShell降31.9%；Flash达71.5%成功率和77.6进度分，成本降69.7%、运行时间降31.6%。</p></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.47273">View-to-Reason: Endowing Unified Multimodal Models with 3D Geometric Awareness</a><p>本文针对多模态大模型二维能力强但三维空间推理弱的问题，提出V2R两阶段蒸馏框架，先教模型三维几何再迁移到仅凭图像推理的学生模型。<br>
◆ 第一阶段通过新视角合成训练模型：给定场景的少量带位姿视图，要求模型生成新相机视角下的场景外观，从而让几何信号直接塑造推理表征。<br>
◆ 第二阶段提出Look-Around蒸馏，去除推理时对相机位姿的依赖，将教师模型的空间知识迁移给学生模型。<br>
◆ 蒸馏过程中教师还生成中间视图，让学生模型能够“环顾”场景，增强空间理解。<br>
◆ 在多种空间推理和三维场景理解基准上的综合评估显示，该方法相对现有基线取得一致提升。</p></td></tr>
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
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34811">LiveRUA: Towards Real-Time, Physically Interactive Robot-Use Agents</a><p>本文针对机器人使用代理（RUA）在运动开始后即开环运行、无法感知干扰与语音指令的问题，提出LiveRUA异步三环框架，可将任意冻结规划器与轻量监控器及软停执行器配对，实现实时物理交互。<br>
◆ 方法核心是三个异步循环：冻结规划器、仅0.99%冻结视觉参数的LoRA遥测监控器，以及20-30 Hz首次触发软停与变量保持回退机制。<br>
◆ 在LIBERO-Live的40个任务、3个种子上实现0.0%误报率，零重训练即可从9B扩展到27B，移位成功率达54.2%，3D目标切换成功率达55.8%，比转录转发二值停止提升17.5个百分点。<br>
◆ 仅在仿真中训练即可零样本迁移至42个RoboDojo任务，误报率0.70%。<br>
◆ 在三项6-DoF真实机器人任务的90次试验中达到100%中断成功、0.0%误停，抢占触发时间156.8-229 ms，软停制动约200 ms。<br>
◆ 离线16 kHz音频分支达到98.11%准确率和77.7%停止召回率，验证了语音交互能力。</p></td></tr>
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
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2609.38966">Video2SwimFish: An Automated Pipeline for Reconstructing Controllable Fish Models and Biological Locomotion from Real Fish Videos</a> · <a href="https://hangongchen.github.io/video2swimfish-web/">代码</a><p>Video2SwimFish提出一个从真实鱼视频自动重建可控鱼模型并学习个体游泳策略的流程与基准，面向水下具身智能。<br>
◆ 它用VLM选择规范帧重建带真实尺度的可变形网格，并通过VLM actor-critic环生成适配个体形态的内部关节。<br>
◆ 它从观测中线曲率提取生物运动流形BLM，构建受真实鱼运动约束的低维动作空间，并为每条鱼学习个体游泳策略。<br>
◆ 它发布6物种120条鱼的同步俯视与前视视频，以及配套可控资产和个体游泳策略数据集。<br>
◆ 它建立评估任务成功与个体运动保真度的基准，覆盖轨迹跟随、视频无奖励行为迁移和BlueROV捕捉案例，保真度含轨迹形状、身体曲率与尾拍频率。<br>
实验发现任务成功与运动保真度未必同向提升，最高完成率方法并非最高保真度方法，忠实复现个体运动仍是开放挑战。</p></td></tr>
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
<tr><td>2026.12.30</td><td><a href="https://arxiv.org/pdf/2612.47935">Reflex-RUA: Fast and Cost-Effective Robot Use Agents via Co-Evolved Wrappers and Mixture-of-Policies</a><details><summary>摘要</summary>本文针对机器人使用智能体中大模型每步调用慢且贵、分层方案存在指令失配与验证开销大的问题，提出Reflex-RUA高效分层框架。<br>
◆ 核心设计一：快慢混合策略，常规操作交给基于156万细粒度子任务训练的世界-动作模型ReflexWAM，遇错误、停滞或精度关键步骤时切换到慢速VLM驱动的3D定位分支。<br>
◆ 核心设计二：可学习包装器由两个轻量VLM组成，顾问提供分布内子任务表述以避免重试，快速裁判在线监控并仅在需要时唤醒System 2，降低执行开销。<br>
◆ 核心设计三：离线递归协同进化，外部智能体诊断失败以改进执行策略与诊断流程，数据飞轮利用闭环轨迹重训两个包装器模型。<br>
◆ 提供Turbo与Flash两种模式，前者由System 2决定分支切换以追求最高精度，后者默认走快速分支、仅在出错或停滞时启用慢分支。<br>
◆ 在RoboDojo上Turbo达80.1%成功率和83.5进度分，API成本较RoboProbe降86.9%、较HexaShell降31.9%；Flash达71.5%成功率和77.6进度分，成本降69.7%、运行时间降31.6%。</details></td></tr>
<tr><td>2026.12.29</td><td><a href="https://arxiv.org/pdf/2612.47273">View-to-Reason: Endowing Unified Multimodal Models with 3D Geometric Awareness</a><details><summary>摘要</summary>本文针对多模态大模型二维能力强但三维空间推理弱的问题，提出V2R两阶段蒸馏框架，先教模型三维几何再迁移到仅凭图像推理的学生模型。<br>
◆ 第一阶段通过新视角合成训练模型：给定场景的少量带位姿视图，要求模型生成新相机视角下的场景外观，从而让几何信号直接塑造推理表征。<br>
◆ 第二阶段提出Look-Around蒸馏，去除推理时对相机位姿的依赖，将教师模型的空间知识迁移给学生模型。<br>
◆ 蒸馏过程中教师还生成中间视图，让学生模型能够“环顾”场景，增强空间理解。<br>
◆ 在多种空间推理和三维场景理解基准上的综合评估显示，该方法相对现有基线取得一致提升。</details></td></tr>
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
<tr><td>2026.12.21</td><td><a href="https://arxiv.org/pdf/2612.34811">LiveRUA: Towards Real-Time, Physically Interactive Robot-Use Agents</a><details><summary>摘要</summary>本文针对机器人使用代理（RUA）在运动开始后即开环运行、无法感知干扰与语音指令的问题，提出LiveRUA异步三环框架，可将任意冻结规划器与轻量监控器及软停执行器配对，实现实时物理交互。<br>
◆ 方法核心是三个异步循环：冻结规划器、仅0.99%冻结视觉参数的LoRA遥测监控器，以及20-30 Hz首次触发软停与变量保持回退机制。<br>
◆ 在LIBERO-Live的40个任务、3个种子上实现0.0%误报率，零重训练即可从9B扩展到27B，移位成功率达54.2%，3D目标切换成功率达55.8%，比转录转发二值停止提升17.5个百分点。<br>
◆ 仅在仿真中训练即可零样本迁移至42个RoboDojo任务，误报率0.70%。<br>
◆ 在三项6-DoF真实机器人任务的90次试验中达到100%中断成功、0.0%误停，抢占触发时间156.8-229 ms，软停制动约200 ms。<br>
◆ 离线16 kHz音频分支达到98.11%准确率和77.7%停止召回率，验证了语音交互能力。</details></td></tr>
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
<tr><td>2026.12.17</td><td><a href="https://arxiv.org/pdf/2609.38966">Video2SwimFish: An Automated Pipeline for Reconstructing Controllable Fish Models and Biological Locomotion from Real Fish Videos</a> · <a href="https://hangongchen.github.io/video2swimfish-web/">代码</a><details><summary>摘要</summary>Video2SwimFish提出一个从真实鱼视频自动重建可控鱼模型并学习个体游泳策略的流程与基准，面向水下具身智能。<br>
◆ 它用VLM选择规范帧重建带真实尺度的可变形网格，并通过VLM actor-critic环生成适配个体形态的内部关节。<br>
◆ 它从观测中线曲率提取生物运动流形BLM，构建受真实鱼运动约束的低维动作空间，并为每条鱼学习个体游泳策略。<br>
◆ 它发布6物种120条鱼的同步俯视与前视视频，以及配套可控资产和个体游泳策略数据集。<br>
◆ 它建立评估任务成功与个体运动保真度的基准，覆盖轨迹跟随、视频无奖励行为迁移和BlueROV捕捉案例，保真度含轨迹形状、身体曲率与尾拍频率。<br>
实验发现任务成功与运动保真度未必同向提升，最高完成率方法并非最高保真度方法，忠实复现个体运动仍是开放挑战。</details></td></tr>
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

<h2 id="m-2026-11">2026-11 · 19 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 19 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.40471">Where Have I Been? Benchmarking Trajectory-Level Spatial Reasoning in Egocentric Walkthroughs</a><p>论文针对第一人称漫游中轨迹级空间推理难以仅凭最终答案评估的问题，提出Retrace基准与Tracer基线方法。<br>
◆ Retrace包含153个ScanNet++漫游场景、7类任务共8,458道选择题，核心是共享参考轨迹，将视频帧与人工复核的地点、按时间排序的重复到访及观测到的转移关联起来。<br>
◆ 该参考轨迹支持对显式空间预测（地点重建、路径规划、回访识别）进行评估，而不仅看最终答案。<br>
◆ Tracer结合外观、几何与相机位姿特征，并利用参考轨迹监督先预测任务相关空间事实再作答。<br>
◆ 在场景不重叠测试集上，Tracer以1.7B语言模型骨干达到56.6%答案准确率，优于九个零样本通用MLLM最佳的49.9%和三个3D感知基线最佳的49.1%。<br>
◆ 分析表明正确最终答案可能伴随错误的地点或转向序列等中间推理轨迹，说明需显式评估中间空间事实。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38666">S3AL: Scaling 3D Hand-Object Annotation for Mesh-Free Learning</a><p>针对野外视频中3D手-物交互标注重建不准确、优化成本高的问题，论文提出S3AL框架，以低于现有方法10倍以上的标注成本从单目视频中恢复密集3D标签。<br>
◆ 方法上融合预训练手部、深度与网格先验，并结合VLM验证实现度量尺度估计与姿态选择，再经接触感知优化、VLM过滤和时间细化生成高质量标注。<br>
◆ 在所有评估指标上超越深度辅助姿态跟踪器和单目HOI方法，标注质量显著更高且成本大幅降低。<br>
◆ 利用S3AL标注超100万野外帧，训练出一个无网格、以物体为中心的前馈3D表示预测器，输入RGB图像、物体掩码和估计手部姿态即可输出规范物体坐标系下的度量姿态与尺寸、细化手部姿态及手到物体表面的有符号距离。<br>
◆ 该预测器优于基于深度和网格的基线，并能零样本泛化到未见物体和第三人称视角，证明前馈视觉模型无需显式网格重建即可推断结构化3D手-物几何。</p></td></tr>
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
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33621">Greedy Decoding Hides Good Plans: Sample-and-Verify Planning for Vision-Language Driving Models</a> · <a href="https://github.com/hzxbzp/sample-and-verify">代码</a><p>论文指出，视觉语言驾驶规划器通常只评估贪心解码出的单条轨迹，但该轨迹可能并非模型输出分布中的最优选择。WOD-E2E和NAVSIM实验显示，贪心轨迹与最佳采样候选间存在稳定性能差距，说明规划误差可能来自轨迹选择而非生成。为此作者提出Sample-and-Verify（SaV），在冻结VLM规划器的前提下采样多条候选轨迹，并用轻量验证器选择最终轨迹。<br>
◆揭示贪心解码会掩盖模型分布中的优质规划，将问题重新定位为轨迹选择问题。<br>
◆提出免训练规划器的采样-验证框架，通过多候选采样释放现有VLM的规划潜力。<br>
◆设计基于轨迹运动学、候选集一致性/似然和自车运动特征的轻量验证器，从真实未来学习候选相对质量。实验上，SaV在WOD-E2E使ADE/FDE约降15%，在NAVSIM使ADE@4s降10-24%，且RFS和PDMS变化不一。</p></td></tr>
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
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.26994">SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction</a><p>SceneRuler针对视频定量物理推理中端到端模型缺乏显式度量尺度与物理一致性、错误不可检查的问题，提出通过最小充分重建恢复可测量物理场景并以该场景为证据回答问题。<br>
◆ 核心原则是最小充分重建：针对每个问题只构建足以测量所问量的最小场景，并以测量结果而非假设来检验充分性。<br>
◆ 场景以程序形式表达，由视觉语言模型写出结构、将量值留给测量，物理引导拟合依据运动定律测量这些量值，使重力本身可锚定度量尺度。<br>
◆ 方法将每个参数及所问量的读出标记为已确定或未确定，读出为空时说明场景未固定该量，最终答案始终由以场景为证据的模型给出。<br>
◆ 在QuantiPhy验证集上最终答案平均相对准确率达0.709，显著优于最强基线的0.624；在158个问题中重建确定了47个所问量，这些问题上最终答案准确率达0.781。<br>
◆ 因所有中间量均显式呈现，每个答案都可追溯至其背后的物体、尺度与运动，并已应用于自行采集的27个无真值野外视频。</p></td></tr>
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
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2603.09632">X-GS: An Extensible Framework for Perceiving and Thinking with 3D Gaussian Splatting</a> · <a href="https://github.com/yueen-ma/X-GS">代码</a><p>本文提出X-GS框架，旨在解决现有3D高斯泼溅方法孤立运行、难以支撑空间多模态任务的问题，通过将多种3DGS方法整合进视觉语言模型的感知模块实现空间感知与推理。<br>
◆ 框架由Perceiver和Thinker两大组件构成，Perceiver基于在线3DGS实现语义蒸馏SLAM，从未位姿视频流中输出语义高斯。<br>
◆ Perceiver引入近期视觉基础模型获取更强几何先验，并提出三项新优化以提升语义蒸馏效率。<br>
◆ Thinker将多种视觉语言模型与语义高斯对接，解锁3D视觉定位、场景描述等空间多模态能力。<br>
◆ 在多个基准上的实验验证了框架的效率及新解锁的多模态能力，代码已开源。</p></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11344">Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines</a> · <a href="https://github.com/tmlr-group/Spatial-Harness">代码</a><p>针对视觉语言模型空间推理依赖隐式场景解读、易受误读和想象偏差影响的问题，论文提出Spatial Harness，将场景表示为显式可执行的世界状态，并用物理引擎反馈为空间推理提供依据。<br>
◆ 通过Perceiver模块融合问题中的场景约束与专门视觉估计，把物体和相机统一置于共享坐标系中。<br>
◆ 将构建的状态实例化于物理引擎，由Reasoner执行视角变换，并利用计算测量和渲染视图指导推理。<br>
◆ 在MindCube等四个基准上评测开源与闭源视觉语言模型，MindCube上Qwen3.5-27B准确率从52.70%提升至71.14%，超过pySpatial 7.52个百分点。<br>
◆ 在相同标注物体与相机位姿下达到98.25%，远高于模型内部推理的71.81%。<br>
◆ 代码已公开。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07540">Action-Conditioned VLM Monitoring for Autonomous Vehicle Semantic Anomalies</a><p>论文研究自动驾驶中基于动作条件的语义异常监控问题，提出由VLM先预测场景所需动作、再与实际自车轨迹按显式兼容规则比对的两阶段监控方法。<br>
◆ 方法核心在于区分“场景视觉异常”与“行为是否恰当”，因为同一场景可同时容纳正常与异常行为，仅凭视觉异常无法确定监控标签。<br>
◆ 提出两阶段框架：VLM从隐藏结果的视频窗口预测场景所需动作，监控器再将其与实际自车运动轨迹进行兼容性比较。<br>
◆ 构建了包含112个配对场景、覆盖两类失败极性的六字段分类体系，其中42个源自已记录事故，并配套生成视频语料与估计轨迹。<br>
◆ 在15个场景家族、235个片段上，采用固定T-2.5秒窗口的两阶段协议达到83.0%准确率和0.773异常召回，优于单阶段纯视频基线的74.5%和0.536，特异性为0.880对0.928。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06007">MotoVerse: A Benchmark for Predictive Perception of Motorized Two-Wheelers in Dense Unstructured Traffic</a> · <a href="https://github.com/VarunIIITH/MotoVerse">代码</a><p>论文针对全球南方密集非结构化交通中机动两轮车（MTW）在预测感知研究中被忽视的问题，提出MotoVerse基准，从骑手第一视角构建含949段机动片段和超3.1万个周围交通参与者（含超1.6万辆MTW）轨迹标注的数据集。<br>
◆ 设计两个互补任务：骑手自身机动预判（ERMA）与周围交通参与者轨迹预测（TATP），并提供涵盖动态自车运动、弱交通结构和语境遮挡的MTW专属挑战分类体系以支持挑战感知评估。<br>
◆ 系统评测传统预测模型、通用视觉语言模型、驾驶专用视觉语言模型及视觉-语言-动作模型，揭示视频骨干网络在前五分之一机动片段即接近全观测精度，而零样本视觉语言模型需观测大部分片段。<br>
◆ 发现零样本视觉语言模型（无论通用还是驾驶专用）在两个任务上均接近简单基线，初步LoRA微调可显著提升机动预判但轨迹预测仍落后于传统模型。<br>
◆ 揭示骑手自身运动决定预测难度：所有模型（含静态基线）在左转时误差最高，且在动态自车运动下误差上升，为智能两轮车预测AI提供高挑战性公开基准。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.02026">Reconstruction as Spatial Evaluation: Diagnosing Cross-View Spatial Intelligence in Large Vision-Language Models</a><p>本文针对LVLM空间智能评估中静态基准与交互式具身评测脱节的问题，提出以多视角3D场景重建为核心的空间评估框架RECONSPATIAL，要求模型在相机锚定的共享度量坐标系中联合预测目标物体的有向3D边界框。<br>
◆ 基准覆盖室内、桌面和户外环境，用真实多视角图像与目标查询评测重建，并沿Structure（相对布局）和Metric（物理尺度与相机锚定定位）两轴评估。<br>
◆ 设计九项原子空间QA任务，分为几何感知与空间关系两类，用于探查联合重建所涉空间能力，并以离线导航将评估扩展到路径规划。<br>
◆ 评测18个前沿LVLM发现一致差距：相对场景结构远好于度量重建，即使GPT-6-Astra在Structure上达81.4%，Metric仅58.7%。<br>
◆ 诊断分析将原子空间能力与重建质量关联，表明关系一致性并不能保证度量精度；3D地图注入实验进一步分离场景构建与路径规划，揭示几何误差如何限制导航成功。<br>
◆ 空间微调在空间类与通用视觉语言基准上均带来广泛迁移提升。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.30</td><td><a href="https://arxiv.org/pdf/2611.40471">Where Have I Been? Benchmarking Trajectory-Level Spatial Reasoning in Egocentric Walkthroughs</a><details><summary>摘要</summary>论文针对第一人称漫游中轨迹级空间推理难以仅凭最终答案评估的问题，提出Retrace基准与Tracer基线方法。<br>
◆ Retrace包含153个ScanNet++漫游场景、7类任务共8,458道选择题，核心是共享参考轨迹，将视频帧与人工复核的地点、按时间排序的重复到访及观测到的转移关联起来。<br>
◆ 该参考轨迹支持对显式空间预测（地点重建、路径规划、回访识别）进行评估，而不仅看最终答案。<br>
◆ Tracer结合外观、几何与相机位姿特征，并利用参考轨迹监督先预测任务相关空间事实再作答。<br>
◆ 在场景不重叠测试集上，Tracer以1.7B语言模型骨干达到56.6%答案准确率，优于九个零样本通用MLLM最佳的49.9%和三个3D感知基线最佳的49.1%。<br>
◆ 分析表明正确最终答案可能伴随错误的地点或转向序列等中间推理轨迹，说明需显式评估中间空间事实。</details></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.38666">S3AL: Scaling 3D Hand-Object Annotation for Mesh-Free Learning</a><details><summary>摘要</summary>针对野外视频中3D手-物交互标注重建不准确、优化成本高的问题，论文提出S3AL框架，以低于现有方法10倍以上的标注成本从单目视频中恢复密集3D标签。<br>
◆ 方法上融合预训练手部、深度与网格先验，并结合VLM验证实现度量尺度估计与姿态选择，再经接触感知优化、VLM过滤和时间细化生成高质量标注。<br>
◆ 在所有评估指标上超越深度辅助姿态跟踪器和单目HOI方法，标注质量显著更高且成本大幅降低。<br>
◆ 利用S3AL标注超100万野外帧，训练出一个无网格、以物体为中心的前馈3D表示预测器，输入RGB图像、物体掩码和估计手部姿态即可输出规范物体坐标系下的度量姿态与尺寸、细化手部姿态及手到物体表面的有符号距离。<br>
◆ 该预测器优于基于深度和网格的基线，并能零样本泛化到未见物体和第三人称视角，证明前馈视觉模型无需显式网格重建即可推断结构化3D手-物几何。</details></td></tr>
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
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33621">Greedy Decoding Hides Good Plans: Sample-and-Verify Planning for Vision-Language Driving Models</a> · <a href="https://github.com/hzxbzp/sample-and-verify">代码</a><details><summary>摘要</summary>论文指出，视觉语言驾驶规划器通常只评估贪心解码出的单条轨迹，但该轨迹可能并非模型输出分布中的最优选择。WOD-E2E和NAVSIM实验显示，贪心轨迹与最佳采样候选间存在稳定性能差距，说明规划误差可能来自轨迹选择而非生成。为此作者提出Sample-and-Verify（SaV），在冻结VLM规划器的前提下采样多条候选轨迹，并用轻量验证器选择最终轨迹。<br>
◆揭示贪心解码会掩盖模型分布中的优质规划，将问题重新定位为轨迹选择问题。<br>
◆提出免训练规划器的采样-验证框架，通过多候选采样释放现有VLM的规划潜力。<br>
◆设计基于轨迹运动学、候选集一致性/似然和自车运动特征的轻量验证器，从真实未来学习候选相对质量。实验上，SaV在WOD-E2E使ADE/FDE约降15%，在NAVSIM使ADE@4s降10-24%，且RFS和PDMS变化不一。</details></td></tr>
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
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.26994">SceneRuler: Measuring Physical Quantities in Video via Minimal Sufficient Reconstruction</a><details><summary>摘要</summary>SceneRuler针对视频定量物理推理中端到端模型缺乏显式度量尺度与物理一致性、错误不可检查的问题，提出通过最小充分重建恢复可测量物理场景并以该场景为证据回答问题。<br>
◆ 核心原则是最小充分重建：针对每个问题只构建足以测量所问量的最小场景，并以测量结果而非假设来检验充分性。<br>
◆ 场景以程序形式表达，由视觉语言模型写出结构、将量值留给测量，物理引导拟合依据运动定律测量这些量值，使重力本身可锚定度量尺度。<br>
◆ 方法将每个参数及所问量的读出标记为已确定或未确定，读出为空时说明场景未固定该量，最终答案始终由以场景为证据的模型给出。<br>
◆ 在QuantiPhy验证集上最终答案平均相对准确率达0.709，显著优于最强基线的0.624；在158个问题中重建确定了47个所问量，这些问题上最终答案准确率达0.781。<br>
◆ 因所有中间量均显式呈现，每个答案都可追溯至其背后的物体、尺度与运动，并已应用于自行采集的27个无真值野外视频。</details></td></tr>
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
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2603.09632">X-GS: An Extensible Framework for Perceiving and Thinking with 3D Gaussian Splatting</a> · <a href="https://github.com/yueen-ma/X-GS">代码</a><details><summary>摘要</summary>本文提出X-GS框架，旨在解决现有3D高斯泼溅方法孤立运行、难以支撑空间多模态任务的问题，通过将多种3DGS方法整合进视觉语言模型的感知模块实现空间感知与推理。<br>
◆ 框架由Perceiver和Thinker两大组件构成，Perceiver基于在线3DGS实现语义蒸馏SLAM，从未位姿视频流中输出语义高斯。<br>
◆ Perceiver引入近期视觉基础模型获取更强几何先验，并提出三项新优化以提升语义蒸馏效率。<br>
◆ Thinker将多种视觉语言模型与语义高斯对接，解锁3D视觉定位、场景描述等空间多模态能力。<br>
◆ 在多个基准上的实验验证了框架的效率及新解锁的多模态能力，代码已开源。</details></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11344">Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines</a> · <a href="https://github.com/tmlr-group/Spatial-Harness">代码</a><details><summary>摘要</summary>针对视觉语言模型空间推理依赖隐式场景解读、易受误读和想象偏差影响的问题，论文提出Spatial Harness，将场景表示为显式可执行的世界状态，并用物理引擎反馈为空间推理提供依据。<br>
◆ 通过Perceiver模块融合问题中的场景约束与专门视觉估计，把物体和相机统一置于共享坐标系中。<br>
◆ 将构建的状态实例化于物理引擎，由Reasoner执行视角变换，并利用计算测量和渲染视图指导推理。<br>
◆ 在MindCube等四个基准上评测开源与闭源视觉语言模型，MindCube上Qwen3.5-27B准确率从52.70%提升至71.14%，超过pySpatial 7.52个百分点。<br>
◆ 在相同标注物体与相机位姿下达到98.25%，远高于模型内部推理的71.81%。<br>
◆ 代码已公开。</details></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07540">Action-Conditioned VLM Monitoring for Autonomous Vehicle Semantic Anomalies</a><details><summary>摘要</summary>论文研究自动驾驶中基于动作条件的语义异常监控问题，提出由VLM先预测场景所需动作、再与实际自车轨迹按显式兼容规则比对的两阶段监控方法。<br>
◆ 方法核心在于区分“场景视觉异常”与“行为是否恰当”，因为同一场景可同时容纳正常与异常行为，仅凭视觉异常无法确定监控标签。<br>
◆ 提出两阶段框架：VLM从隐藏结果的视频窗口预测场景所需动作，监控器再将其与实际自车运动轨迹进行兼容性比较。<br>
◆ 构建了包含112个配对场景、覆盖两类失败极性的六字段分类体系，其中42个源自已记录事故，并配套生成视频语料与估计轨迹。<br>
◆ 在15个场景家族、235个片段上，采用固定T-2.5秒窗口的两阶段协议达到83.0%准确率和0.773异常召回，优于单阶段纯视频基线的74.5%和0.536，特异性为0.880对0.928。</details></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06007">MotoVerse: A Benchmark for Predictive Perception of Motorized Two-Wheelers in Dense Unstructured Traffic</a> · <a href="https://github.com/VarunIIITH/MotoVerse">代码</a><details><summary>摘要</summary>论文针对全球南方密集非结构化交通中机动两轮车（MTW）在预测感知研究中被忽视的问题，提出MotoVerse基准，从骑手第一视角构建含949段机动片段和超3.1万个周围交通参与者（含超1.6万辆MTW）轨迹标注的数据集。<br>
◆ 设计两个互补任务：骑手自身机动预判（ERMA）与周围交通参与者轨迹预测（TATP），并提供涵盖动态自车运动、弱交通结构和语境遮挡的MTW专属挑战分类体系以支持挑战感知评估。<br>
◆ 系统评测传统预测模型、通用视觉语言模型、驾驶专用视觉语言模型及视觉-语言-动作模型，揭示视频骨干网络在前五分之一机动片段即接近全观测精度，而零样本视觉语言模型需观测大部分片段。<br>
◆ 发现零样本视觉语言模型（无论通用还是驾驶专用）在两个任务上均接近简单基线，初步LoRA微调可显著提升机动预判但轨迹预测仍落后于传统模型。<br>
◆ 揭示骑手自身运动决定预测难度：所有模型（含静态基线）在左转时误差最高，且在动态自车运动下误差上升，为智能两轮车预测AI提供高挑战性公开基准。</details></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.02026">Reconstruction as Spatial Evaluation: Diagnosing Cross-View Spatial Intelligence in Large Vision-Language Models</a><details><summary>摘要</summary>本文针对LVLM空间智能评估中静态基准与交互式具身评测脱节的问题，提出以多视角3D场景重建为核心的空间评估框架RECONSPATIAL，要求模型在相机锚定的共享度量坐标系中联合预测目标物体的有向3D边界框。<br>
◆ 基准覆盖室内、桌面和户外环境，用真实多视角图像与目标查询评测重建，并沿Structure（相对布局）和Metric（物理尺度与相机锚定定位）两轴评估。<br>
◆ 设计九项原子空间QA任务，分为几何感知与空间关系两类，用于探查联合重建所涉空间能力，并以离线导航将评估扩展到路径规划。<br>
◆ 评测18个前沿LVLM发现一致差距：相对场景结构远好于度量重建，即使GPT-6-Astra在Structure上达81.4%，Metric仅58.7%。<br>
◆ 诊断分析将原子空间能力与重建质量关联，表明关系一致性并不能保证度量精度；3D地图注入实验进一步分离场景构建与路径规划，揭示几何误差如何限制导航成功。<br>
◆ 空间微调在空间类与通用视觉语言基准上均带来广泛迁移提升。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-10">2026-10 · 20 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 20 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2601.13401">SQuID: A Benchmark for Quantitative Spatial Reasoning on Satellite Imagery</a><p>论文针对视觉语言模型能流利描述卫星图像却难以完成计数建筑、测量森林面积和计算距离等定量空间推理的问题，提出SQuID基准及配套训练数据和模块化基线方法。<br>
◆ SQuID包含来自四个数据源、587张图像（0.3至1.0米地面采样距离）的2000道问题，覆盖三个难度层级的24种题型，答案由精选分割掩膜或人工共识计算，并按人工标注确定的容差范围评分。<br>
◆ 基准同时发布答案背后的参考掩膜以支持模块化系统评估，并提供基于不相交图像的75687对训练问答（SQuID-Train）。<br>
◆ 在15个评估系统中，最佳零样本端到端VLM仅达28.1%，遥感专用VLM得分更低；作者提出的QASR让LLM编写程序分割图像并用几何算子测量掩膜，达到42.0%。<br>
◆ 在1950道掩膜衍生问题上，QASR改用参考掩膜替代预测掩膜后准确率从42.2%升至82.6%，表明分割是其主要误差来源；Qwen2.5-VL-7B经SQuID-Train微调后从16.1%提升至40.7%。<br>
◆ 多条件问题（Tier 3）在所有设置下都最难，QASR使用参考掩膜时为62.0%，微调后仅13.2%，说明学习度量空间推理的端到端模型仍有很大提升空间。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2604.23018">AmaraSpatial-10K: A Spatially and Semantically Aligned 3D Dataset for Spatial Computing and Embodied AI</a><p>针对Web规模3D资产存在尺度任意、轴心错误、几何脆弱和纹理不全等缺陷，论文提出AmaraSpatial-10K数据集，包含10,071个经标准化、可直接使用的合成3D资产。<br>
◆ 每个资产以度量尺度、确定性锚定的.glb交付，含分离PBR贴图、凸碰撞包、配对参考图和多句文本元数据。<br>
◆ 提出可复用的3D资产库评测套件，包括连续尺度合理性评分SPS、关键词概念密度、锚点误差审计和跨模态CLIP一致性协议，并与Objaverse、HSSD、ABO、GSO对比。<br>
◆ 独立验证显示，ABO物体高度落入其尺度区间的比例为88.7-90.7%，314个分层抽样资产经三名非作者评分者审计，95.5%尺度合理、99.7%锚定正确。<br>
◆ 检索性能上CLIP Recall@5较Objaverse提升3.4倍（0.612 vs 0.181，中位排名267降至3）。<br>
◆ 在Habitat-Sim静态放置与碰撞测试中稳定率达99.1%，单次加载耗时降低约20倍，作为Holodeck资产库可直接替换并改善规划尺度匹配，盲评人类评分者在40组配对场景中27组偏好该数据集。<br>
◆ 受控消融表明检索增益主要归因于描述信息的丰富性。</p></td></tr>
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
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22700">Thinking from Above: Efficient Spatial Reasoning with Bird&#x27;s-Eye-View Visual Tokens</a><p>本文针对视频多模态大模型仅按时间组织观测、缺乏跨视角稳定空间上下文的问题，提出Cambrian-BEV，利用深度和相机位姿将各帧视觉特征反投影到共享鸟瞰图坐标系中聚合为空间token。<br>
◆ 方法上采用无参数几何token化：将每帧patch特征反投影至BEV网格，同一空间单元内特征取平均，使同一物理位置在不同视角和时间步的观测聚合成统一空间token。<br>
◆ 该表示兼具持久场景表达与高效压缩作用，128帧约10万个DINOv3 patch特征被压缩为固定27×27网格的729个BEV token，LLM预填充时间降低2.9倍，峰值内存降低3.6倍。<br>
◆ 架构改动极小，仅替换BEV token化，视觉编码器DINOv3冻结，仅训练多模态投影器和LLM。<br>
◆ 在VSI-Bench上达到63.48，较同条件微调的帧token基线提升8.5分且视觉token少12.6倍，房间尺寸和相对方向分别提升24.5和34.1分。<br>
◆ 在ReVSI上达到44.68，较对应基线提升4.5分。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22356">DK-VLM: Geometry as Position for Spatial Reasoning in Vision-Language Models</a> · <a href="https://sumuru789.github.io/DK-VLM-website/">代码</a><p>论文针对视觉语言模型在多视角3D空间关系理解及观察者移动后空间判断更新上的不足，提出DK-VLM，以双核注意力将几何信息作为位置而非融合特征引入注意力机制。<br>
◆ 设计双核注意力：语义核保留预训练模型的原始注意力与位置编码，几何核利用估计的3D点和相机位姿，通过点位移与相对视角变换直接调制注意力。<br>
◆ 引入可学习门控融合两个核的输出，使几何以“位置”形式进入注意力，避免与预训练语义表示对齐困难的问题。<br>
◆ 提出参考系组合（RC）监督，用经核验的单步标注生成逐步转向与朝向目标，训练模型在连续判断中更新参考系。<br>
◆ DK-VLM-8B在六个空间基准上取得最高平均分，并在VSI-Bench（74.33）和ReVSI-32（58.28）上取得最高总分。<br>
◆ RC监督进一步提升了多步空间推理能力，同时完整模型保持了通用视频理解性能。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20312">Reflect After Failure: Brain-Inspired Self-Evolving Agents for Embodied Spatial Intelligence</a><p>本文针对具身空间任务中执行失败难以归因、简单积累交互经验反而强化无效策略的问题，提出受大脑启发的自进化智能体HiMeco。<br>
◆ 受元认知监控和海马记忆巩固启发，通过海马-元认知反思机制诊断感知-探索-规划（PEP）环节的失败原因。<br>
◆ 对比多次执行尝试，提炼可复用的策略与避错指导，避免重复犯错。<br>
◆ 将交互程序抽象为参数化技能，借助证据契约和执行验证决定技能的保留与复用。<br>
◆ 策略与技能指导后续交互，记忆仅在轮次之间更新，模型参数保持冻结。<br>
◆ 在ESI-Bench上取得最先进性能，并在不进化的情况下使EmbSpatial-Bench准确率提升3.94个百分点。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19502">Holi-Spatial 360: Generative Reconstruction from Sparse Panoramas for Spatial Rendering and Intelligence</a><p>针对稀疏全景图难以重建多房间室内3D环境的问题，论文提出Holi-Spatial 360生成式重建与数据构建框架，将房地产全景图转化为带标注的多房间3D场景。<br>
◆ 提出对应引导几何优化，将前馈重建先验转化为可靠跨视角约束，构建连贯的3D高斯泼溅表示作为3D空间记忆。<br>
◆ 结合单图与视频生成先验恢复外观并补全连续轨迹，同时保留观测内容，支持任意RGB-D渲染。<br>
◆ 设计自动化数据构建流程，融合端到端3D定位与VLM验证，生成Holi360数据集，含超1K多房间3DGS场景、10万+实例标注和200万空间问答对。<br>
◆ 提出Holi360基准，用于评估VLM在真实多房间室内环境中的空间理解能力。<br>
◆ 实验表明该方法在稀疏全景输入下重建与构建质量优越，微调VLM后空间推理能力显著提升。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.11060">AffordDrive3D: Affordance-Aware World-Action Modeling with Spatial Understanding</a> · <a href="https://afforddrive3d.github.io/">代码</a><p>针对现有世界-动作模型仅用RGB外观或稠密几何建模未来、无法区分哪些区域与自车动作最相关的问题，论文提出AffordDrive3D，一种同时感知可行驶性与几何结构的世界-动作模型，联合学习未来动作相关区域与空间结构。<br>
◆ 创新点一：引入驾驶可负担性（affordance）建模，预测直接影晌自车运动的可行驶区域与碰撞关键区域，为策略提供驾驶相关线索。<br>
◆ 创新点二：基于VLM骨干网络捕捉场景语义与驾驶上下文以支撑可负担性预测，同时从RGB世界模型潜变量预测未来几何，实现语义与空间结构的联合建模。<br>
◆ 创新点三：将未来可负担性区域与其对应几何结构联合建模，使策略同时获得驾驶相关提示与空间布局信息。<br>
◆ 实验结果：在NAVSIM基准上取得91.3 PDMS和89.9 EPDMS，达到当前最优性能，验证了联合建模未来可负担性与几何对轨迹规划的有效性。<br>
◆ 项目主页已公开，代码与结果可供复现与进一步研究。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2608.02980">Qwen-3D: A Generalist 3D Vision-Language Model for Spatial Understanding</a><p>针对现有3D大模型在长视频扩展与稠密几何预测上落后于专用感知系统的问题，Qwen-3D提出以多视图几何线索压缩视觉信息、并用查询式分割解码器打通语言与三维场景的通用3D视觉语言模型。<br>
◆ 利用深度与相机位姿将多视角、多时刻观测融合为持久的世界对齐三维表征，实现静态场景的高效长时序推理。<br>
◆ 为视觉token引入3D旋转位置编码，使注意力直接在三维场景空间中运算，而非跨独立图像帧，从而支持可扩展的跨视角与时序推理。<br>
◆ 设计基于查询的分割解码器，将语言直接 grounding 到三维场景表征上，统一指代定位、实例分割与视觉问答，突破语言token传递几何预测的瓶颈。<br>
◆ 在多项基准上超越现有3D LMM并优于多个大型闭源2D模型，同时通过2D与3D数据联合训练保持标准2D视觉语言基准的强性能。</p></td></tr>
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
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12266">DVD: Dynamic Vector Decoding for Efficient MLLM-based Perception</a><p>针对现有MLLM感知方法依赖文本坐标表示导致token开销过大、固定范围量化受限于范围和精度（尤其3D无界空间与高定位精度需求）的问题，本文提出动态向量解码方法DVD，统一2D与3D感知任务的表示。<br>
◆ 将2D边界框、2D掩码和3D边界框等多种感知表示统一转换为1D向量序列，并映射为高维空间中的紧凑离散token。<br>
◆ 设计轻量级反tokenizer，将MLLM输出的token解码回原始2D和3D感知表示，实现与MLLM的无缝集成。<br>
◆ 在RefCOCO系列、SUN-RGBD、KITTI、Hypersim、nuScenes等2D和3D感知基准上验证，DVD在2D与3D任务中均取得更优性能。<br>
◆ 显著降低token开销和推理延迟，为MLLM集成感知能力提供了高效通用的框架。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.07460">ElasticFit: Fit-Aware 3D Object Insertion via VLM Reasoning and Generative Adaptation</a><p>论文针对3D场景插入物体时需同时满足局部几何适配、语义意图与物理合理性的问题，提出VLM引导的ElasticFit框架，核心是基于场景接地的结构化拟合线索实现适配感知的物体插入。<br>
◆ 创新提出场景接地表示：由VLM从语言指令和渲染观测中推断接地位置、占据体积、朝向及适配模式（刚性放置、均匀缩放、弹性拟合）等结构化拟合线索。<br>
◆ 将高层VLM推理转化为显式3D约束，用于条件化物体生成并指导下游几何拟合。<br>
◆ 流程为先生成场景条件物体先验，再重建3D并做模式特定的网格细化，同时强制碰撞避免、接触一致性与物理接地。<br>
◆ 固定资产基线对比中，空间关系成功率从50.8%提升至69.7%，支撑成功率从48.3%提升至91.7%。<br>
◆ 首次为复杂场景下的生成式“使其适配”插入提供新支持。</p></td></tr>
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
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2601.13401">SQuID: A Benchmark for Quantitative Spatial Reasoning on Satellite Imagery</a><details><summary>摘要</summary>论文针对视觉语言模型能流利描述卫星图像却难以完成计数建筑、测量森林面积和计算距离等定量空间推理的问题，提出SQuID基准及配套训练数据和模块化基线方法。<br>
◆ SQuID包含来自四个数据源、587张图像（0.3至1.0米地面采样距离）的2000道问题，覆盖三个难度层级的24种题型，答案由精选分割掩膜或人工共识计算，并按人工标注确定的容差范围评分。<br>
◆ 基准同时发布答案背后的参考掩膜以支持模块化系统评估，并提供基于不相交图像的75687对训练问答（SQuID-Train）。<br>
◆ 在15个评估系统中，最佳零样本端到端VLM仅达28.1%，遥感专用VLM得分更低；作者提出的QASR让LLM编写程序分割图像并用几何算子测量掩膜，达到42.0%。<br>
◆ 在1950道掩膜衍生问题上，QASR改用参考掩膜替代预测掩膜后准确率从42.2%升至82.6%，表明分割是其主要误差来源；Qwen2.5-VL-7B经SQuID-Train微调后从16.1%提升至40.7%。<br>
◆ 多条件问题（Tier 3）在所有设置下都最难，QASR使用参考掩膜时为62.0%，微调后仅13.2%，说明学习度量空间推理的端到端模型仍有很大提升空间。</details></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2604.23018">AmaraSpatial-10K: A Spatially and Semantically Aligned 3D Dataset for Spatial Computing and Embodied AI</a><details><summary>摘要</summary>针对Web规模3D资产存在尺度任意、轴心错误、几何脆弱和纹理不全等缺陷，论文提出AmaraSpatial-10K数据集，包含10,071个经标准化、可直接使用的合成3D资产。<br>
◆ 每个资产以度量尺度、确定性锚定的.glb交付，含分离PBR贴图、凸碰撞包、配对参考图和多句文本元数据。<br>
◆ 提出可复用的3D资产库评测套件，包括连续尺度合理性评分SPS、关键词概念密度、锚点误差审计和跨模态CLIP一致性协议，并与Objaverse、HSSD、ABO、GSO对比。<br>
◆ 独立验证显示，ABO物体高度落入其尺度区间的比例为88.7-90.7%，314个分层抽样资产经三名非作者评分者审计，95.5%尺度合理、99.7%锚定正确。<br>
◆ 检索性能上CLIP Recall@5较Objaverse提升3.4倍（0.612 vs 0.181，中位排名267降至3）。<br>
◆ 在Habitat-Sim静态放置与碰撞测试中稳定率达99.1%，单次加载耗时降低约20倍，作为Holodeck资产库可直接替换并改善规划尺度匹配，盲评人类评分者在40组配对场景中27组偏好该数据集。<br>
◆ 受控消融表明检索增益主要归因于描述信息的丰富性。</details></td></tr>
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
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22700">Thinking from Above: Efficient Spatial Reasoning with Bird&#x27;s-Eye-View Visual Tokens</a><details><summary>摘要</summary>本文针对视频多模态大模型仅按时间组织观测、缺乏跨视角稳定空间上下文的问题，提出Cambrian-BEV，利用深度和相机位姿将各帧视觉特征反投影到共享鸟瞰图坐标系中聚合为空间token。<br>
◆ 方法上采用无参数几何token化：将每帧patch特征反投影至BEV网格，同一空间单元内特征取平均，使同一物理位置在不同视角和时间步的观测聚合成统一空间token。<br>
◆ 该表示兼具持久场景表达与高效压缩作用，128帧约10万个DINOv3 patch特征被压缩为固定27×27网格的729个BEV token，LLM预填充时间降低2.9倍，峰值内存降低3.6倍。<br>
◆ 架构改动极小，仅替换BEV token化，视觉编码器DINOv3冻结，仅训练多模态投影器和LLM。<br>
◆ 在VSI-Bench上达到63.48，较同条件微调的帧token基线提升8.5分且视觉token少12.6倍，房间尺寸和相对方向分别提升24.5和34.1分。<br>
◆ 在ReVSI上达到44.68，较对应基线提升4.5分。</details></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22356">DK-VLM: Geometry as Position for Spatial Reasoning in Vision-Language Models</a> · <a href="https://sumuru789.github.io/DK-VLM-website/">代码</a><details><summary>摘要</summary>论文针对视觉语言模型在多视角3D空间关系理解及观察者移动后空间判断更新上的不足，提出DK-VLM，以双核注意力将几何信息作为位置而非融合特征引入注意力机制。<br>
◆ 设计双核注意力：语义核保留预训练模型的原始注意力与位置编码，几何核利用估计的3D点和相机位姿，通过点位移与相对视角变换直接调制注意力。<br>
◆ 引入可学习门控融合两个核的输出，使几何以“位置”形式进入注意力，避免与预训练语义表示对齐困难的问题。<br>
◆ 提出参考系组合（RC）监督，用经核验的单步标注生成逐步转向与朝向目标，训练模型在连续判断中更新参考系。<br>
◆ DK-VLM-8B在六个空间基准上取得最高平均分，并在VSI-Bench（74.33）和ReVSI-32（58.28）上取得最高总分。<br>
◆ RC监督进一步提升了多步空间推理能力，同时完整模型保持了通用视频理解性能。</details></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20312">Reflect After Failure: Brain-Inspired Self-Evolving Agents for Embodied Spatial Intelligence</a><details><summary>摘要</summary>本文针对具身空间任务中执行失败难以归因、简单积累交互经验反而强化无效策略的问题，提出受大脑启发的自进化智能体HiMeco。<br>
◆ 受元认知监控和海马记忆巩固启发，通过海马-元认知反思机制诊断感知-探索-规划（PEP）环节的失败原因。<br>
◆ 对比多次执行尝试，提炼可复用的策略与避错指导，避免重复犯错。<br>
◆ 将交互程序抽象为参数化技能，借助证据契约和执行验证决定技能的保留与复用。<br>
◆ 策略与技能指导后续交互，记忆仅在轮次之间更新，模型参数保持冻结。<br>
◆ 在ESI-Bench上取得最先进性能，并在不进化的情况下使EmbSpatial-Bench准确率提升3.94个百分点。</details></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19502">Holi-Spatial 360: Generative Reconstruction from Sparse Panoramas for Spatial Rendering and Intelligence</a><details><summary>摘要</summary>针对稀疏全景图难以重建多房间室内3D环境的问题，论文提出Holi-Spatial 360生成式重建与数据构建框架，将房地产全景图转化为带标注的多房间3D场景。<br>
◆ 提出对应引导几何优化，将前馈重建先验转化为可靠跨视角约束，构建连贯的3D高斯泼溅表示作为3D空间记忆。<br>
◆ 结合单图与视频生成先验恢复外观并补全连续轨迹，同时保留观测内容，支持任意RGB-D渲染。<br>
◆ 设计自动化数据构建流程，融合端到端3D定位与VLM验证，生成Holi360数据集，含超1K多房间3DGS场景、10万+实例标注和200万空间问答对。<br>
◆ 提出Holi360基准，用于评估VLM在真实多房间室内环境中的空间理解能力。<br>
◆ 实验表明该方法在稀疏全景输入下重建与构建质量优越，微调VLM后空间推理能力显著提升。</details></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.11060">AffordDrive3D: Affordance-Aware World-Action Modeling with Spatial Understanding</a> · <a href="https://afforddrive3d.github.io/">代码</a><details><summary>摘要</summary>针对现有世界-动作模型仅用RGB外观或稠密几何建模未来、无法区分哪些区域与自车动作最相关的问题，论文提出AffordDrive3D，一种同时感知可行驶性与几何结构的世界-动作模型，联合学习未来动作相关区域与空间结构。<br>
◆ 创新点一：引入驾驶可负担性（affordance）建模，预测直接影晌自车运动的可行驶区域与碰撞关键区域，为策略提供驾驶相关线索。<br>
◆ 创新点二：基于VLM骨干网络捕捉场景语义与驾驶上下文以支撑可负担性预测，同时从RGB世界模型潜变量预测未来几何，实现语义与空间结构的联合建模。<br>
◆ 创新点三：将未来可负担性区域与其对应几何结构联合建模，使策略同时获得驾驶相关提示与空间布局信息。<br>
◆ 实验结果：在NAVSIM基准上取得91.3 PDMS和89.9 EPDMS，达到当前最优性能，验证了联合建模未来可负担性与几何对轨迹规划的有效性。<br>
◆ 项目主页已公开，代码与结果可供复现与进一步研究。</details></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2608.02980">Qwen-3D: A Generalist 3D Vision-Language Model for Spatial Understanding</a><details><summary>摘要</summary>针对现有3D大模型在长视频扩展与稠密几何预测上落后于专用感知系统的问题，Qwen-3D提出以多视图几何线索压缩视觉信息、并用查询式分割解码器打通语言与三维场景的通用3D视觉语言模型。<br>
◆ 利用深度与相机位姿将多视角、多时刻观测融合为持久的世界对齐三维表征，实现静态场景的高效长时序推理。<br>
◆ 为视觉token引入3D旋转位置编码，使注意力直接在三维场景空间中运算，而非跨独立图像帧，从而支持可扩展的跨视角与时序推理。<br>
◆ 设计基于查询的分割解码器，将语言直接 grounding 到三维场景表征上，统一指代定位、实例分割与视觉问答，突破语言token传递几何预测的瓶颈。<br>
◆ 在多项基准上超越现有3D LMM并优于多个大型闭源2D模型，同时通过2D与3D数据联合训练保持标准2D视觉语言基准的强性能。</details></td></tr>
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
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12266">DVD: Dynamic Vector Decoding for Efficient MLLM-based Perception</a><details><summary>摘要</summary>针对现有MLLM感知方法依赖文本坐标表示导致token开销过大、固定范围量化受限于范围和精度（尤其3D无界空间与高定位精度需求）的问题，本文提出动态向量解码方法DVD，统一2D与3D感知任务的表示。<br>
◆ 将2D边界框、2D掩码和3D边界框等多种感知表示统一转换为1D向量序列，并映射为高维空间中的紧凑离散token。<br>
◆ 设计轻量级反tokenizer，将MLLM输出的token解码回原始2D和3D感知表示，实现与MLLM的无缝集成。<br>
◆ 在RefCOCO系列、SUN-RGBD、KITTI、Hypersim、nuScenes等2D和3D感知基准上验证，DVD在2D与3D任务中均取得更优性能。<br>
◆ 显著降低token开销和推理延迟，为MLLM集成感知能力提供了高效通用的框架。</details></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.07460">ElasticFit: Fit-Aware 3D Object Insertion via VLM Reasoning and Generative Adaptation</a><details><summary>摘要</summary>论文针对3D场景插入物体时需同时满足局部几何适配、语义意图与物理合理性的问题，提出VLM引导的ElasticFit框架，核心是基于场景接地的结构化拟合线索实现适配感知的物体插入。<br>
◆ 创新提出场景接地表示：由VLM从语言指令和渲染观测中推断接地位置、占据体积、朝向及适配模式（刚性放置、均匀缩放、弹性拟合）等结构化拟合线索。<br>
◆ 将高层VLM推理转化为显式3D约束，用于条件化物体生成并指导下游几何拟合。<br>
◆ 流程为先生成场景条件物体先验，再重建3D并做模式特定的网格细化，同时强制碰撞避免、接触一致性与物理接地。<br>
◆ 固定资产基线对比中，空间关系成功率从50.8%提升至69.7%，支撑成功率从48.3%提升至91.7%。<br>
◆ 首次为复杂场景下的生成式“使其适配”插入提供新支持。</details></td></tr>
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

<h2 id="m-2026-09">2026-09 · 13 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 13 篇</summary>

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
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35652">MM-ABC: Towards Generalist Mobile Manipulation via Seeing, Coordinating and Imagining</a><p>MM-ABC是面向通用移动操作的基础模型，围绕“看见、协调、想象”臂基协作，应对连续自运动空间感知与异构臂基动作协调两大挑战。<br>
◆ 采用稀疏多层级VLM特征进行空间感知，为移动操作提供更强的空间落地表示。<br>
◆ 引入仅训练时使用的未来分支，以世界想象和几何意图作为额外监督，提升感知、操作意图预测与整体学习信号。<br>
◆ 提出MM-APT，通过掩码联合注意力和干净动作x预测，协调分离的操作与移动动作流，增强跨流协作。<br>
◆ 在5000+小时、40万+回合、12个数据集、17种本体上预训练，并在多基准及真实移动操作任务中系统验证。<br>
实验显示其EBench成功率44.71%、RoboCasa365为61.2%、LIBERO为99.1%、LIBERO-Plus为82.8%、真实五任务平均83%，消融也证明关键设计有效。</p></td></tr>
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
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2606.19253">OneCanvas: 3D Scene Understanding via Panoramic Reprojection</a><p>OneCanvas针对现有VLM三维场景理解依赖复杂几何编码器或大训练预算的问题，提出将多视角patch特征聚合到单张等距柱状全景画布的统一表示方法。<br>
◆ 方法核心是将每个patch用深度和相机位姿反投影到3D世界坐标，再按该点相对画布原点的连续经纬度放置到画布上，不做栅格化或跨视角融合。<br>
◆ 为弥补世界坐标坍缩为角度坐标丢失的深度信息，为每个patch特征加入其度量坐标的3D位置嵌入，使所有帧的patch共享同一空间坐标系且无需改动骨干网络。<br>
◆ 预训练VLM像消费普通图像一样直接处理该表示，画布可居中于任意感兴趣的位姿，天然支持机器人与具身AI所需的特定视角情境推理。<br>
◆ 基于该表示引入空间预训练课程：将真实图像中的物体patch特征程序化放置到空白画布的指定3D位置，在线生成覆盖广泛空间推理任务的监督信号，并控制答案分布以减少空间推理捷径。<br>
◆ 实验上在SQA3D和VSI-Bench上取得最先进结果，并在SPBench上泛化到分布外数据，训练算力比性能最接近的竞争者少一个数量级。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30952">MVVBench: Benchmarking 4D Reasoning in Vision-Language Models</a><p>论文针对多视角视频理解中空间与时间证据需联合推理的问题，提出MVVBench基准，用真实多摄像机数据构建单视角不可解、需跨视角跨时间联合推理的4D多视角推理评测。<br>
◆ 问题设计保证单视角歧义性，多数还保证单时刻不可解，覆盖六类能力：隐式/显式属性识别、隐式/显式相对距离、相对相机位姿、组合计数，并配人工问答与严格验证。<br>
◆ 系统分析现有视觉语言模型成败原因，归纳出时间定位错误、跨视角身份断裂、多跳推理脆弱三类典型错误。<br>
◆ 提出推理时激发策略（任务特定思维链脚手架、结构化跨视角证据聚合），无需重训练即可显著提升多视角能力。<br>
◆ 初步证明可验证奖励的强化学习能激发基座模型部分潜在多视角能力，为训练时方法指明方向。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2602.00993">HERMES: A Holistic End-to-End Risk-Aware Multimodal Embodied System with Vision-Language Models for Long-Tail Autonomous Driving</a><p>本文针对混合交通与长尾安全关键场景下端到端自动驾驶规划可靠性不足的问题，提出风险感知的多模态端到端框架HERMES，将长尾语义知识显式融入轨迹规划。<br>
◆ 构建基础模型辅助的标注流程，生成结构化的长尾场景上下文与长尾规划上下文，捕捉以危险为中心的场景信息、机动意图和风险感知规划引导。<br>
◆ 设计三模态驾驶模块，通过意图感知与风险感知条件化，融合多视角视觉观测、自车历史运动与长尾语义指令来生成轨迹。<br>
◆ 在大规模真实世界长尾驾驶基准上实验，整体规划性能及多种安全关键场景均稳定优于近期代表性基线。<br>
◆ 消融实验验证了各主要组件的有效性及其互补作用。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.35823">CoVLM-Bench: A Real-World Benchmark for Cooperative Driving Question Answering and Planning</a><p>论文针对车路协同场景下视觉语言模型问答与轨迹规划缺乏联合评测的问题，提出真实世界基准CoVLM-Bench及统一基线CoVLM-Drive。<br>
◆ 构建了车端与路端配对场景的基准，包含2,196对帧和35,136条协同驾驶问答标注，并将问答与规划放在同一真实场景中联合评测。<br>
◆ 标注融合模型辅助起草、基于记录的计算与人工校验，提供场景化问答、三段式推理依据作为辅助监督，以及由真实自车运动推导的未来轨迹目标。<br>
◆ 规划任务在3秒时域内预测6个路点，直接利用配对视角输入视觉语言模型，无需转换为传统几何表示。<br>
◆ 提出统一基线CoVLM-Drive，直接使用配对视角同时完成协同驾驶问答与协同规划。<br>
◆ 实验表明问答适配提升答案准确率，CoVLM-Drive的FDE低于对比的V2X规划器，且问答初始化与推理监督各自都能降低规划误差。</p></td></tr>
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
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.16233">SceneBench: A Hierarchical Benchmark for Vision-Language Understanding of 3D Scenes</a><p>本文针对现有3D视觉语言基准依赖点云丢失纹理信息、标注忽略层级结构、任务局限于基础识别的问题，提出SceneBench——一个包含966个高斯泼溅重建逼真3D场景的层级化基准。<br>
◆ 采用人机协同标注流程，结合视觉语言模型与约1500小时人工迭代验证，生成超过18.3万个带文本描述和3D边界框的层级语义节点，覆盖场景、房间、功能区、物体组和单个物体五个层级。<br>
◆ 定义三类评估任务：存在性问答探测物体属性，空间智能问答涵盖计数、尺寸比较、距离和方向关系，以及需要跨语义层级多步推理的QRA三元组。<br>
◆ 实验显示当前先进视觉语言模型在基础识别任务上表现良好（检测准确率最高达85%），但在层级与组合推理上显著下降（计数任务降至60%），揭示了现有基准未能捕捉的局限。<br>
◆ SceneBench为在逼真3D环境中开发和评估细粒度空间推理模型提供了现实测试平台。</p></td></tr>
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
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35652">MM-ABC: Towards Generalist Mobile Manipulation via Seeing, Coordinating and Imagining</a><details><summary>摘要</summary>MM-ABC是面向通用移动操作的基础模型，围绕“看见、协调、想象”臂基协作，应对连续自运动空间感知与异构臂基动作协调两大挑战。<br>
◆ 采用稀疏多层级VLM特征进行空间感知，为移动操作提供更强的空间落地表示。<br>
◆ 引入仅训练时使用的未来分支，以世界想象和几何意图作为额外监督，提升感知、操作意图预测与整体学习信号。<br>
◆ 提出MM-APT，通过掩码联合注意力和干净动作x预测，协调分离的操作与移动动作流，增强跨流协作。<br>
◆ 在5000+小时、40万+回合、12个数据集、17种本体上预训练，并在多基准及真实移动操作任务中系统验证。<br>
实验显示其EBench成功率44.71%、RoboCasa365为61.2%、LIBERO为99.1%、LIBERO-Plus为82.8%、真实五任务平均83%，消融也证明关键设计有效。</details></td></tr>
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
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2606.19253">OneCanvas: 3D Scene Understanding via Panoramic Reprojection</a><details><summary>摘要</summary>OneCanvas针对现有VLM三维场景理解依赖复杂几何编码器或大训练预算的问题，提出将多视角patch特征聚合到单张等距柱状全景画布的统一表示方法。<br>
◆ 方法核心是将每个patch用深度和相机位姿反投影到3D世界坐标，再按该点相对画布原点的连续经纬度放置到画布上，不做栅格化或跨视角融合。<br>
◆ 为弥补世界坐标坍缩为角度坐标丢失的深度信息，为每个patch特征加入其度量坐标的3D位置嵌入，使所有帧的patch共享同一空间坐标系且无需改动骨干网络。<br>
◆ 预训练VLM像消费普通图像一样直接处理该表示，画布可居中于任意感兴趣的位姿，天然支持机器人与具身AI所需的特定视角情境推理。<br>
◆ 基于该表示引入空间预训练课程：将真实图像中的物体patch特征程序化放置到空白画布的指定3D位置，在线生成覆盖广泛空间推理任务的监督信号，并控制答案分布以减少空间推理捷径。<br>
◆ 实验上在SQA3D和VSI-Bench上取得最先进结果，并在SPBench上泛化到分布外数据，训练算力比性能最接近的竞争者少一个数量级。</details></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30952">MVVBench: Benchmarking 4D Reasoning in Vision-Language Models</a><details><summary>摘要</summary>论文针对多视角视频理解中空间与时间证据需联合推理的问题，提出MVVBench基准，用真实多摄像机数据构建单视角不可解、需跨视角跨时间联合推理的4D多视角推理评测。<br>
◆ 问题设计保证单视角歧义性，多数还保证单时刻不可解，覆盖六类能力：隐式/显式属性识别、隐式/显式相对距离、相对相机位姿、组合计数，并配人工问答与严格验证。<br>
◆ 系统分析现有视觉语言模型成败原因，归纳出时间定位错误、跨视角身份断裂、多跳推理脆弱三类典型错误。<br>
◆ 提出推理时激发策略（任务特定思维链脚手架、结构化跨视角证据聚合），无需重训练即可显著提升多视角能力。<br>
◆ 初步证明可验证奖励的强化学习能激发基座模型部分潜在多视角能力，为训练时方法指明方向。</details></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2602.00993">HERMES: A Holistic End-to-End Risk-Aware Multimodal Embodied System with Vision-Language Models for Long-Tail Autonomous Driving</a><details><summary>摘要</summary>本文针对混合交通与长尾安全关键场景下端到端自动驾驶规划可靠性不足的问题，提出风险感知的多模态端到端框架HERMES，将长尾语义知识显式融入轨迹规划。<br>
◆ 构建基础模型辅助的标注流程，生成结构化的长尾场景上下文与长尾规划上下文，捕捉以危险为中心的场景信息、机动意图和风险感知规划引导。<br>
◆ 设计三模态驾驶模块，通过意图感知与风险感知条件化，融合多视角视觉观测、自车历史运动与长尾语义指令来生成轨迹。<br>
◆ 在大规模真实世界长尾驾驶基准上实验，整体规划性能及多种安全关键场景均稳定优于近期代表性基线。<br>
◆ 消融实验验证了各主要组件的有效性及其互补作用。</details></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.35823">CoVLM-Bench: A Real-World Benchmark for Cooperative Driving Question Answering and Planning</a><details><summary>摘要</summary>论文针对车路协同场景下视觉语言模型问答与轨迹规划缺乏联合评测的问题，提出真实世界基准CoVLM-Bench及统一基线CoVLM-Drive。<br>
◆ 构建了车端与路端配对场景的基准，包含2,196对帧和35,136条协同驾驶问答标注，并将问答与规划放在同一真实场景中联合评测。<br>
◆ 标注融合模型辅助起草、基于记录的计算与人工校验，提供场景化问答、三段式推理依据作为辅助监督，以及由真实自车运动推导的未来轨迹目标。<br>
◆ 规划任务在3秒时域内预测6个路点，直接利用配对视角输入视觉语言模型，无需转换为传统几何表示。<br>
◆ 提出统一基线CoVLM-Drive，直接使用配对视角同时完成协同驾驶问答与协同规划。<br>
◆ 实验表明问答适配提升答案准确率，CoVLM-Drive的FDE低于对比的V2X规划器，且问答初始化与推理监督各自都能降低规划误差。</details></td></tr>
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
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.16233">SceneBench: A Hierarchical Benchmark for Vision-Language Understanding of 3D Scenes</a><details><summary>摘要</summary>本文针对现有3D视觉语言基准依赖点云丢失纹理信息、标注忽略层级结构、任务局限于基础识别的问题，提出SceneBench——一个包含966个高斯泼溅重建逼真3D场景的层级化基准。<br>
◆ 采用人机协同标注流程，结合视觉语言模型与约1500小时人工迭代验证，生成超过18.3万个带文本描述和3D边界框的层级语义节点，覆盖场景、房间、功能区、物体组和单个物体五个层级。<br>
◆ 定义三类评估任务：存在性问答探测物体属性，空间智能问答涵盖计数、尺寸比较、距离和方向关系，以及需要跨语义层级多步推理的QRA三元组。<br>
◆ 实验显示当前先进视觉语言模型在基础识别任务上表现良好（检测准确率最高达85%），但在层级与组合推理上显著下降（计数任务降至60%），揭示了现有基准未能捕捉的局限。<br>
◆ SceneBench为在逼真3D环境中开发和评估细粒度空间推理模型提供了现实测试平台。</details></td></tr>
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
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2609.00242">CoLT-Drive: Counterfactual Long-Tail Benchmarking and Knowledge-Preserving Adaptation for Driving Affordance Prediction</a> · <a href="https://github.com/tangzhengxu/CoLT-Drive">代码</a><p>这篇论文指出长尾自动驾驶故障不应仅被归类为罕见物体识别错误，而应从决策层面重新审视，即模型是否理解罕见物体对自车可行高层动作的影响。作者将这一任务形式化为驾驶可供性预测（driving affordance prediction），即根据前视图像、自车运动历史和导航指令输出结构化的纵向-横向元动作对。<br>
◆构建了CoLT-Drive基准，包含3,536个反事实长尾样本，通过将罕见物体插入固定驾驶场景来评估模型在决策层面的预测能力。<br>
◆提出KPA知识保持自适应框架，包含三个组件：结构化的感知到决策提示、基于SLERP的专家合并、以及面向决策状态的RegMoE（基于LoRA的混合专家模块）。<br>
◆RegMoE能够根据不同驾驶决策状态分配轻量化的自适应容量，同时保留预训练模型的开世界知识。<br>
在域内驾驶数据划分和CoLT-Drive上的实验表明，KPA在CoLT-Drive上达到60.8%的动作对准确率，显著优于Qwen3-VL-2B基线（50.3%）和LoRA SFT（32.4%），同时保持有竞争力的域内准确率。</p></td></tr>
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
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18671">Vision-Language Models for Egocentric Video: From Hand-Object Interaction to Embodied AI</a><p>本文是第一篇系统综述以自我中心视频理解中视觉-语言模型（VLM）应用的论文，从传统识别架构到多模态基础模型及具身系统梳理了技术演进脉络。文章围绕任务、数据集、手物交互理解、时序推理、帧与片段选择、多模态表征学习、提示工程、语义对齐和模型适配等多个维度组织文献，特别关注图模型与物体中心推理在建模手-物-动作-场景关系中的作用。<br>
◆首次系统性地将VLM在自我中心视频理解中的研究划分为从识别到具身决策的完整演进路径，填补了该领域综述空白。<br>
◆重点关注图结构与物体中心推理机制在建模长时序手物交互关系中的关键作用。<br>
◆明确指出现有模型在识别可见物体方面表现良好，但在动态交互、动作演化与用户意图理解上仍存在显著不足。<br>
◆提出时序基础推理、交互感知监督、长视频高效处理、多模态融合、图增强表征、跨域泛化、隐私保护与可信评估八大未来优先方向。</p></td></tr>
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
<tr><td>2026.08.08</td><td><a href="https://arxiv.org/pdf/2608.08053">PhysX-CoT: Structured Physical Reasoning from a Single Image to Simulation-Ready 3D Assets</a><p>针对单图生成仿真就绪3D资产中推理隐式、部件布局与局部形状纠缠及物理状态缺乏监督的问题，PhysX-CoT将生成过程重塑为显式结构化的物理推理链，并配合解耦几何与对齐思维链的GRPO优化。<br>
◆ 提出有序可解析的部件级状态轨迹，覆盖分解、2D与3D定位、关系、粗几何和表面线索，并分别施加监督、用于几何条件化及作为奖励目标。<br>
◆ 将几何解耦为3D框承载布局、局部编码承载形状，缓解全局坐标流中布局与形状的纠缠。<br>
◆ 采用CoT对齐的GRPO，联合优化解析有效性、定位、几何、布局与物理一致性。<br>
◆ 在统一协议（同骨干、同数据、冻结解码器重训基线）下，在几何、尺度和物理属性指标上超越最接近的全任务基线。<br>
◆ Oracle、token匹配与状态顺序对照实验表明显式状态具有功能性而非装饰性；在Unreal Engine 5中生成资产以高有效率通过解析、碰撞与关节活动验证。</p></td></tr>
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
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2609.00242">CoLT-Drive: Counterfactual Long-Tail Benchmarking and Knowledge-Preserving Adaptation for Driving Affordance Prediction</a> · <a href="https://github.com/tangzhengxu/CoLT-Drive">代码</a><details><summary>摘要</summary>这篇论文指出长尾自动驾驶故障不应仅被归类为罕见物体识别错误，而应从决策层面重新审视，即模型是否理解罕见物体对自车可行高层动作的影响。作者将这一任务形式化为驾驶可供性预测（driving affordance prediction），即根据前视图像、自车运动历史和导航指令输出结构化的纵向-横向元动作对。<br>
◆构建了CoLT-Drive基准，包含3,536个反事实长尾样本，通过将罕见物体插入固定驾驶场景来评估模型在决策层面的预测能力。<br>
◆提出KPA知识保持自适应框架，包含三个组件：结构化的感知到决策提示、基于SLERP的专家合并、以及面向决策状态的RegMoE（基于LoRA的混合专家模块）。<br>
◆RegMoE能够根据不同驾驶决策状态分配轻量化的自适应容量，同时保留预训练模型的开世界知识。<br>
在域内驾驶数据划分和CoLT-Drive上的实验表明，KPA在CoLT-Drive上达到60.8%的动作对准确率，显著优于Qwen3-VL-2B基线（50.3%）和LoRA SFT（32.4%），同时保持有竞争力的域内准确率。</details></td></tr>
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
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18671">Vision-Language Models for Egocentric Video: From Hand-Object Interaction to Embodied AI</a><details><summary>摘要</summary>本文是第一篇系统综述以自我中心视频理解中视觉-语言模型（VLM）应用的论文，从传统识别架构到多模态基础模型及具身系统梳理了技术演进脉络。文章围绕任务、数据集、手物交互理解、时序推理、帧与片段选择、多模态表征学习、提示工程、语义对齐和模型适配等多个维度组织文献，特别关注图模型与物体中心推理在建模手-物-动作-场景关系中的作用。<br>
◆首次系统性地将VLM在自我中心视频理解中的研究划分为从识别到具身决策的完整演进路径，填补了该领域综述空白。<br>
◆重点关注图结构与物体中心推理机制在建模长时序手物交互关系中的关键作用。<br>
◆明确指出现有模型在识别可见物体方面表现良好，但在动态交互、动作演化与用户意图理解上仍存在显著不足。<br>
◆提出时序基础推理、交互感知监督、长视频高效处理、多模态融合、图增强表征、跨域泛化、隐私保护与可信评估八大未来优先方向。</details></td></tr>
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
<tr><td>2026.08.08</td><td><a href="https://arxiv.org/pdf/2608.08053">PhysX-CoT: Structured Physical Reasoning from a Single Image to Simulation-Ready 3D Assets</a><details><summary>摘要</summary>针对单图生成仿真就绪3D资产中推理隐式、部件布局与局部形状纠缠及物理状态缺乏监督的问题，PhysX-CoT将生成过程重塑为显式结构化的物理推理链，并配合解耦几何与对齐思维链的GRPO优化。<br>
◆ 提出有序可解析的部件级状态轨迹，覆盖分解、2D与3D定位、关系、粗几何和表面线索，并分别施加监督、用于几何条件化及作为奖励目标。<br>
◆ 将几何解耦为3D框承载布局、局部编码承载形状，缓解全局坐标流中布局与形状的纠缠。<br>
◆ 采用CoT对齐的GRPO，联合优化解析有效性、定位、几何、布局与物理一致性。<br>
◆ 在统一协议（同骨干、同数据、冻结解码器重训基线）下，在几何、尺度和物理属性指标上超越最接近的全任务基线。<br>
◆ Oracle、token匹配与状态顺序对照实验表明显式状态具有功能性而非装饰性；在Unreal Engine 5中生成资产以高有效率通过解析、碰撞与关节活动验证。</details></td></tr>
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

<h2 id="m-2026-07">2026-07 · 12 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 12 篇</summary>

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
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2603.16461">GAP-MLLM: Geometry-Aligned Pre-training for Activating 3D Spatial Perception in Multimodal Large Language Models</a><p>本文针对多模态大语言模型仅靠RGB输入时3D空间感知薄弱的问题，提出几何对齐预训练范式GAP-MLLM以激活其结构感知能力。<br>
◆ 核心洞察：性能差距源于训练范式失配，即文本主导的微调未能激活模型内部的几何表征，而非几何先验不足。<br>
◆ 提出视觉提示联合任务，要求模型在预测语义标签的同时预测稀疏点图，从预训练阶段强制注入几何感知。<br>
◆ 设计多级渐进融合模块与token级门控机制，实现几何先验的自适应整合，且不抑制语义推理能力。<br>
◆ 实验表明该方法显著增强几何特征融合，在3D视觉定位、3D密集描述和3D视频目标检测任务上均取得一致性能提升。</p></td></tr>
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
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2601.13132">SplatReasoner: Enhancing Embodied Reasoning and Grounding by Novel View Synthesis</a><p>针对具身场景理解中固定视角RGB-D记忆因遮挡、截断和视野受限而遗漏关键证据的问题，论文提出SplatReasoner框架，将3D高斯泼溅引入视觉语言模型的推理过程。<br>
◆ 方法核心：给定用户对三维场景的查询，先检索相关观测，再利用3DGS合成以查询为条件的全新视角，揭示回答查询所需的视觉证据。<br>
◆ 创新点：把新视角合成从后处理环节前移到VLM推理流程中，使合成视角直接服务于查询回答与实体定位。<br>
◆ 该框架同时支持具身推理和三维实体定位两项任务，合成视角按查询条件自适应生成。<br>
◆ 实验表明，查询条件化的新视角合成在具身推理和3D定位上均优于固定视角记忆基线与语言嵌入3DGS基线。</p></td></tr>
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
<tr><td>2026.07.05</td><td><a href="https://arxiv.org/pdf/2607.04079">Seeing Once is Enough? Online Geometry-Aware Token Pruning for 3D Question Answering</a><p>本文针对3D问答中多视角输入导致推理计算开销大的问题，提出首个可无缝集成现有MLLM的在线几何感知token剪枝方法，无需额外训练且内存占用更低。<br>
◆ 核心思路是利用深度信息和相机位姿将每帧投影到共享体素空间，识别跨帧空间重叠区域。<br>
◆ 在图像token进入语言模型之前，选择性剪除冗余token，实现高效在线处理。<br>
◆ 该方法可减少多达50%的token使用量，同时保持较低内存消耗。<br>
◆ 将方法应用于Qwen2.5-VL-7B和Qwen3-VL-8B，在ScanQA、SQA3D和OpenEQA-HM3D基准上均取得性能提升。<br>
◆ 与依赖预处理的离线帧选择或token合并方案不同，本方法支持在线处理，无需预先处理全部帧。</p></td></tr>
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
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2603.16461">GAP-MLLM: Geometry-Aligned Pre-training for Activating 3D Spatial Perception in Multimodal Large Language Models</a><details><summary>摘要</summary>本文针对多模态大语言模型仅靠RGB输入时3D空间感知薄弱的问题，提出几何对齐预训练范式GAP-MLLM以激活其结构感知能力。<br>
◆ 核心洞察：性能差距源于训练范式失配，即文本主导的微调未能激活模型内部的几何表征，而非几何先验不足。<br>
◆ 提出视觉提示联合任务，要求模型在预测语义标签的同时预测稀疏点图，从预训练阶段强制注入几何感知。<br>
◆ 设计多级渐进融合模块与token级门控机制，实现几何先验的自适应整合，且不抑制语义推理能力。<br>
◆ 实验表明该方法显著增强几何特征融合，在3D视觉定位、3D密集描述和3D视频目标检测任务上均取得一致性能提升。</details></td></tr>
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
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2601.13132">SplatReasoner: Enhancing Embodied Reasoning and Grounding by Novel View Synthesis</a><details><summary>摘要</summary>针对具身场景理解中固定视角RGB-D记忆因遮挡、截断和视野受限而遗漏关键证据的问题，论文提出SplatReasoner框架，将3D高斯泼溅引入视觉语言模型的推理过程。<br>
◆ 方法核心：给定用户对三维场景的查询，先检索相关观测，再利用3DGS合成以查询为条件的全新视角，揭示回答查询所需的视觉证据。<br>
◆ 创新点：把新视角合成从后处理环节前移到VLM推理流程中，使合成视角直接服务于查询回答与实体定位。<br>
◆ 该框架同时支持具身推理和三维实体定位两项任务，合成视角按查询条件自适应生成。<br>
◆ 实验表明，查询条件化的新视角合成在具身推理和3D定位上均优于固定视角记忆基线与语言嵌入3DGS基线。</details></td></tr>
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
<tr><td>2026.07.05</td><td><a href="https://arxiv.org/pdf/2607.04079">Seeing Once is Enough? Online Geometry-Aware Token Pruning for 3D Question Answering</a><details><summary>摘要</summary>本文针对3D问答中多视角输入导致推理计算开销大的问题，提出首个可无缝集成现有MLLM的在线几何感知token剪枝方法，无需额外训练且内存占用更低。<br>
◆ 核心思路是利用深度信息和相机位姿将每帧投影到共享体素空间，识别跨帧空间重叠区域。<br>
◆ 在图像token进入语言模型之前，选择性剪除冗余token，实现高效在线处理。<br>
◆ 该方法可减少多达50%的token使用量，同时保持较低内存消耗。<br>
◆ 将方法应用于Qwen2.5-VL-7B和Qwen3-VL-8B，在ScanQA、SQA3D和OpenEQA-HM3D基准上均取得性能提升。<br>
◆ 与依赖预处理的离线帧选择或token合并方案不同，本方法支持在线处理，无需预先处理全部帧。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2512.20907">PanoGrounder: Bridging 2D and 3D with Panoramic Scene Representations for VLM-based 3D Visual Grounding</a><details><summary>摘要</summary>针对传统3D视觉定位模型泛化性差、3D视觉语言数据稀缺的问题，本文提出PanoGrounder框架，将多模态全景场景表示与预训练2D视觉语言模型相结合以实现可泛化的3D视觉定位。<br>
◆ 方法核心是用全景渲染图作为2D与3D之间的中间表示，并融合3D语义与几何特征，使其既可直接输入VLM又因360度视野保留长距离物体间关系。<br>
◆ 设计了紧凑视角集合选择、逐视角文本查询定位、以及将各视角预测通过提升融合为单一3D边界框的三阶段流程。<br>
◆ 在ScanRefer和Nr3D上取得最先进结果，并能泛化到未见过的3D数据集和文本改写。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 7 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 7 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31388">One Video, One World: Turning Monocular Video into Physical 4D Scenes</a><p>本文提出OVOW，这是首个免训练系统，可从单目视频重建实例级、可仿真的4D网格场景，解决现有4D重建输出缺乏水密拓扑、实例分离和物理接口的问题。<br>
◆ 方法上采用四阶段流水线：视觉语言模型发现、标注并运动分类所有实例，类别感知重建为刚性物体生成逐实例网格、为可变形物体生成拓扑一致的网格序列，迭代渲染匹配优化恢复度量尺度和6DoF位姿轨迹，物理接地装配强制地面接触和物体间支撑。<br>
◆ 关键创新是所有刚性和非刚性运动均通过直接顶点变形建模，无需类别先验或骨骼绑定，输出可直接用于物理仿真与编辑的水密网格场景。<br>
◆ 建立了首个结构化视频到4D评测基准，涵盖几何正确性、实例分离和物理合理性指标，超越视觉保真度；同一流水线还可规模化合成配对的视频到4D仿真数据。<br>
◆ 在两个合成基准（静态和4D）上，OVOW取得最佳整体布局与几何精度以及最低的光度和语义误差，单目视频运行速度比基线快一到两个数量级，下游物理仿真验证了其物理稳定性。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23270">BoxCtrl: 3D-Aware Visual Prompting for Geometric Image Editing</a><p>本文针对指令式图像编辑中三维几何变换（平移、缩放、旋转）难以精确一致的问题，提出BoxCtrl——一种3D感知视觉提示框架，通过将带RGB颜色的三维边界框投影到2D图像作为视觉提示来实现几何编辑。<br>
◆ 方法核心：用三个正交面分别涂以不同RGB颜色的3D边界框作为视觉提示，同时编码位置、尺寸和朝向，提供紧凑直观的上下文示例。<br>
◆ 关键创新：精心设计的边界框将几何控制与外观控制解耦，使模型能在潜空间中学习同色面之间的一致对应关系，从而精确理解几何意图。<br>
◆ 训练策略：采用两阶段范式，先用大规模合成数据做监督微调（SFT）获得基础编辑能力，再用非配对真实数据做在线强化学习（RL）弥合合成到真实的域差距。<br>
◆ 奖励设计：RL阶段使用评估几何精度和视觉保真度的奖励函数，显著提升几何精确性同时保持照片级真实质量。<br>
◆ 实验结果：在平移、旋转、缩放及复合编辑任务上均达到最先进性能，验证了方法的有效性。</p></td></tr>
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
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09142">Decoding Pedestrian Crossing Intention from Egocentric Vision via Vision Language Models</a><p>本文研究从第一人称视角短视频中解码行人过街意图，将任务建模为封闭式视觉问答并利用视觉语言模型进行预测。<br>
◆ 在零样本设置下对三类先进视觉语言模型进行基准测试，发现其仅略优于随机猜测，高层交通推理能力有限。<br>
◆ 采用参数高效微调将视觉语言模型适配到目标任务，微调后模型大幅超越零样本版本，并比专用Transformer基线准确率提升9%。<br>
◆ 引入自我运动、车辆运动和眼动注视等上下文线索可进一步提升预测性能。<br>
◆ 经眼动注视与自我运动引导的微调Qwen3-VL-2B模型相比Transformer基线准确率提升14.5%，刷新第一人称行人意图解码的最优结果。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31388">One Video, One World: Turning Monocular Video into Physical 4D Scenes</a><details><summary>摘要</summary>本文提出OVOW，这是首个免训练系统，可从单目视频重建实例级、可仿真的4D网格场景，解决现有4D重建输出缺乏水密拓扑、实例分离和物理接口的问题。<br>
◆ 方法上采用四阶段流水线：视觉语言模型发现、标注并运动分类所有实例，类别感知重建为刚性物体生成逐实例网格、为可变形物体生成拓扑一致的网格序列，迭代渲染匹配优化恢复度量尺度和6DoF位姿轨迹，物理接地装配强制地面接触和物体间支撑。<br>
◆ 关键创新是所有刚性和非刚性运动均通过直接顶点变形建模，无需类别先验或骨骼绑定，输出可直接用于物理仿真与编辑的水密网格场景。<br>
◆ 建立了首个结构化视频到4D评测基准，涵盖几何正确性、实例分离和物理合理性指标，超越视觉保真度；同一流水线还可规模化合成配对的视频到4D仿真数据。<br>
◆ 在两个合成基准（静态和4D）上，OVOW取得最佳整体布局与几何精度以及最低的光度和语义误差，单目视频运行速度比基线快一到两个数量级，下游物理仿真验证了其物理稳定性。</details></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23270">BoxCtrl: 3D-Aware Visual Prompting for Geometric Image Editing</a><details><summary>摘要</summary>本文针对指令式图像编辑中三维几何变换（平移、缩放、旋转）难以精确一致的问题，提出BoxCtrl——一种3D感知视觉提示框架，通过将带RGB颜色的三维边界框投影到2D图像作为视觉提示来实现几何编辑。<br>
◆ 方法核心：用三个正交面分别涂以不同RGB颜色的3D边界框作为视觉提示，同时编码位置、尺寸和朝向，提供紧凑直观的上下文示例。<br>
◆ 关键创新：精心设计的边界框将几何控制与外观控制解耦，使模型能在潜空间中学习同色面之间的一致对应关系，从而精确理解几何意图。<br>
◆ 训练策略：采用两阶段范式，先用大规模合成数据做监督微调（SFT）获得基础编辑能力，再用非配对真实数据做在线强化学习（RL）弥合合成到真实的域差距。<br>
◆ 奖励设计：RL阶段使用评估几何精度和视觉保真度的奖励函数，显著提升几何精确性同时保持照片级真实质量。<br>
◆ 实验结果：在平移、旋转、缩放及复合编辑任务上均达到最先进性能，验证了方法的有效性。</details></td></tr>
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
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09142">Decoding Pedestrian Crossing Intention from Egocentric Vision via Vision Language Models</a><details><summary>摘要</summary>本文研究从第一人称视角短视频中解码行人过街意图，将任务建模为封闭式视觉问答并利用视觉语言模型进行预测。<br>
◆ 在零样本设置下对三类先进视觉语言模型进行基准测试，发现其仅略优于随机猜测，高层交通推理能力有限。<br>
◆ 采用参数高效微调将视觉语言模型适配到目标任务，微调后模型大幅超越零样本版本，并比专用Transformer基线准确率提升9%。<br>
◆ 引入自我运动、车辆运动和眼动注视等上下文线索可进一步提升预测性能。<br>
◆ 经眼动注视与自我运动引导的微调Qwen3-VL-2B模型相比Transformer基线准确率提升14.5%，刷新第一人称行人意图解码的最优结果。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-05">2026-05 · 11 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 11 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30307">Grounded 3D-Aware Spatial Vision-Language Modeling</a><p>论文针对空间理解中视觉语言模型缺乏显式视觉证据支撑的问题，提出GR3D统一框架，集成显式2D定位、隐式2D定位和单目3D定位三种互补的定位能力。<br>
◆ 提出隐式定位机制，在生成过程中识别实体提及并插入对应区域token，使模型在产出空间思维链时能即时引用视觉证据。<br>
◆ 设计区域提示的单目3D定位方法，从已定位区域查询预测相机视角下的3D边界框，并结合内参感知归一化和密集几何监督。<br>
◆ 三种定位能力协同将复杂空间理解问题分解为“先定位的2D感知、再3D推理”，形成有效的归纳偏置。<br>
◆ 在有定位和无定位的空间基准测试上均取得一致提升，证明定位不仅服务于定位任务本身，还能普遍增强VLM的空间理解能力。</p></td></tr>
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
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22036">GA-VLN: Geometry-Aware BEV Representation for Efficient Vision-Language Navigation</a><p>本文针对现有视觉语言导航方法依赖密集RGB视频导致令牌冗余、计算开销大且缺乏显式空间结构的问题，提出几何感知BEV表示GA-BEV及导航框架GA-VLN。<br>
◆ 方法核心是将RGB-D输入的视觉特征投影到三维空间并聚合为以智能体为中心的BEV空间地图，在保持几何一致性的同时减少令牌冗余。<br>
◆ 进一步引入预训练3D基础模型的特征注入BEV空间，补充从大规模三维重建任务中学到的隐式结构先验。<br>
◆ 显式深度投影与隐式学习先验互补，形成紧凑但空间表达力强的多模态特征表示，提升导航效率与性能。<br>
◆ 实验表明该方法仅使用导航数据即达到最先进结果，无需DAgger增强或混合VQA训练，验证了框架的鲁棒性与数据效率。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21788">SceneGraphGrounder: Zero-Shot 3D Visual Grounding via Structured Scene Graph Matching</a><p>SceneGraphGrounder针对零样本3D视觉定位中现有VLM方法依赖视角相关推理和隐式表示、空间一致性与可解释性不足的问题，提出将3D定位重构为在重建3D场景图上的结构化图匹配框架。<br>
◆ 引入视觉标记提示策略，使VLM能从2D视图推断物体间关系，并将其提升为融合空间与语义关系的持久3D场景图。<br>
◆ 针对查询构建查询图，与场景图进行约束对齐，从而保证多视角一致性并实现可解释的推理过程。<br>
◆ 在ScanRefer基准上，仅使用RGB-D输入即取得零样本方法中具有竞争力的性能。<br>
◆ 通过在移动机器人上的真实部署，验证了该方法在长时程物理环境中的鲁棒空间推理能力。</p></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21747">Improving 3D Labeling in Self-Driving by Inferring Vehicle Information using Vision Language Models</a><p>本文针对自动驾驶3D车辆标注效率与质量问题，提出利用视觉语言模型零样本推断车辆品牌、型号、代际及3D边界框尺寸以辅助人工标注的方法。<br>
◆ 方法核心：用VLM从图像裁剪中同时推断车辆品牌型号代际并输出准确3D框尺寸，为手动标注提供初始种子。<br>
◆ 评估了迭代提示工程和不同VLM选择对车辆框推断与品牌型号代际识别的影响。<br>
◆ 与强基线相比，该方法不仅精度高，还能缓解VLM给出比初始激光雷达辅助人工标注更优尺寸的特定失败模式（如严重遮挡场景）。<br>
◆ 在公开和私有数据上的实验表明结论可泛化至不同标注者和数据集。<br>
◆ 结果表明将VLM集成到标注流程可减少人工标注时间并提升标注质量。</p></td></tr>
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
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22036">GA-VLN: Geometry-Aware BEV Representation for Efficient Vision-Language Navigation</a><details><summary>摘要</summary>本文针对现有视觉语言导航方法依赖密集RGB视频导致令牌冗余、计算开销大且缺乏显式空间结构的问题，提出几何感知BEV表示GA-BEV及导航框架GA-VLN。<br>
◆ 方法核心是将RGB-D输入的视觉特征投影到三维空间并聚合为以智能体为中心的BEV空间地图，在保持几何一致性的同时减少令牌冗余。<br>
◆ 进一步引入预训练3D基础模型的特征注入BEV空间，补充从大规模三维重建任务中学到的隐式结构先验。<br>
◆ 显式深度投影与隐式学习先验互补，形成紧凑但空间表达力强的多模态特征表示，提升导航效率与性能。<br>
◆ 实验表明该方法仅使用导航数据即达到最先进结果，无需DAgger增强或混合VQA训练，验证了框架的鲁棒性与数据效率。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21788">SceneGraphGrounder: Zero-Shot 3D Visual Grounding via Structured Scene Graph Matching</a><details><summary>摘要</summary>SceneGraphGrounder针对零样本3D视觉定位中现有VLM方法依赖视角相关推理和隐式表示、空间一致性与可解释性不足的问题，提出将3D定位重构为在重建3D场景图上的结构化图匹配框架。<br>
◆ 引入视觉标记提示策略，使VLM能从2D视图推断物体间关系，并将其提升为融合空间与语义关系的持久3D场景图。<br>
◆ 针对查询构建查询图，与场景图进行约束对齐，从而保证多视角一致性并实现可解释的推理过程。<br>
◆ 在ScanRefer基准上，仅使用RGB-D输入即取得零样本方法中具有竞争力的性能。<br>
◆ 通过在移动机器人上的真实部署，验证了该方法在长时程物理环境中的鲁棒空间推理能力。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21747">Improving 3D Labeling in Self-Driving by Inferring Vehicle Information using Vision Language Models</a><details><summary>摘要</summary>本文针对自动驾驶3D车辆标注效率与质量问题，提出利用视觉语言模型零样本推断车辆品牌、型号、代际及3D边界框尺寸以辅助人工标注的方法。<br>
◆ 方法核心：用VLM从图像裁剪中同时推断车辆品牌型号代际并输出准确3D框尺寸，为手动标注提供初始种子。<br>
◆ 评估了迭代提示工程和不同VLM选择对车辆框推断与品牌型号代际识别的影响。<br>
◆ 与强基线相比，该方法不仅精度高，还能缓解VLM给出比初始激光雷达辅助人工标注更优尺寸的特定失败模式（如严重遮挡场景）。<br>
◆ 在公开和私有数据上的实验表明结论可泛化至不同标注者和数据集。<br>
◆ 结果表明将VLM集成到标注流程可减少人工标注时间并提升标注质量。</details></td></tr>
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
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-04">2026-04 · 6 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 6 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.04.23</td><td><a href="https://arxiv.org/pdf/2604.21160">Reinforcing 3D Understanding in Point-VLMs via Geometric Reward Credit Assignment</a><p>论文针对点云视觉语言模型中的几何幻觉问题，指出其根源是强化学习中的结构错位而非表示瓶颈，并提出几何奖励信用分配框架加以解决。<br>
◆ 该方法将整体监督信号解耦为特定领域的信号，并仅路由至对应的token片段，把模糊反馈转化为精确梯度更新，实现针对性结构对齐。<br>
◆ 引入重投影一致性项作为跨模态验证器，内化物理约束以惩罚物理上不可能的几何结构。<br>
◆ 在基于ShapeNetCore校准的基准上，3D KPA从0.64提升至0.93，3D边界框IoU达0.686，重投影一致性分数升至0.852。<br>
◆ 上述增益在保持稳健2D定位性能的同时取得，推动模型从生成看似合理的文本输出迈向物理可验证的空间预测。</p></td></tr>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.19105">EgoMotion: Hierarchical Reasoning and Diffusion for Egocentric Vision-Language Motion Generation</a><p>针对第一人称视觉语言运动生成中语义推理与运动学建模相互纠缠、梯度冲突导致多模态对齐和运动质量下降的问题，论文提出分层生成框架EgoMotion，将认知推理与运动控制解耦为两阶段处理。<br>
◆ 认知推理阶段用视觉语言模型将第一人称视觉与语言指令投影到离散运动原语空间，迫使模型学习目标一致的语义表示，弥合高层感知理解与低层动作执行之间的语义鸿沟。<br>
◆ 运动生成阶段以这些离散表征作为条件信号驱动扩散式运动生成器，在连续潜空间中迭代去噪，合成物理合理且时序连贯的三维人体运动轨迹。<br>
◆ 该设计借鉴生物认知推理与运动控制的解耦机制，从架构层面缓解推理与生成联合优化带来的梯度冲突。<br>
◆ 大量实验表明EgoMotion达到当前最优性能，生成的运动会话在语义对齐与运动学质量上均优于现有方法。</p></td></tr>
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
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.08921">TAIHRI: Task-Aware 3D Human Keypoints Localization for Close-Range Human-Robot Interaction</a> · <a href="https://github.com/Tencent/TAIHRI">代码</a><p>本文针对近距离人机交互中机器人更关注任务相关身体部位在自视角相机坐标系下精确度量定位的问题，提出首个面向近距离人机交互感知的视觉语言模型TAIHRI。<br>
◆ 方法核心是将3D关键点量化到有限交互空间，通过下一词元预测进行2D关键点推理，从而精确定位关键身体部位的3D空间坐标。<br>
◆ 模型能够理解用户的运动指令，并将机器人注意力引导至与任务最相关的关键点上。<br>
◆ 该方法可无缝适配自然语言控制或全局空间人体网格恢复等下游任务。<br>
◆ 在自视角交互基准上的实验表明，TAIHRI对任务关键身体部位的估计精度优于现有方法。<br>
◆ 该工作为具身人机交互领域开辟了新的研究路径。</p></td></tr>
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
<tr><td>2026.04.23</td><td><a href="https://arxiv.org/pdf/2604.21160">Reinforcing 3D Understanding in Point-VLMs via Geometric Reward Credit Assignment</a><details><summary>摘要</summary>论文针对点云视觉语言模型中的几何幻觉问题，指出其根源是强化学习中的结构错位而非表示瓶颈，并提出几何奖励信用分配框架加以解决。<br>
◆ 该方法将整体监督信号解耦为特定领域的信号，并仅路由至对应的token片段，把模糊反馈转化为精确梯度更新，实现针对性结构对齐。<br>
◆ 引入重投影一致性项作为跨模态验证器，内化物理约束以惩罚物理上不可能的几何结构。<br>
◆ 在基于ShapeNetCore校准的基准上，3D KPA从0.64提升至0.93，3D边界框IoU达0.686，重投影一致性分数升至0.852。<br>
◆ 上述增益在保持稳健2D定位性能的同时取得，推动模型从生成看似合理的文本输出迈向物理可验证的空间预测。</details></td></tr>
<tr><td>2026.04.21</td><td><a href="https://arxiv.org/pdf/2604.19105">EgoMotion: Hierarchical Reasoning and Diffusion for Egocentric Vision-Language Motion Generation</a><details><summary>摘要</summary>针对第一人称视觉语言运动生成中语义推理与运动学建模相互纠缠、梯度冲突导致多模态对齐和运动质量下降的问题，论文提出分层生成框架EgoMotion，将认知推理与运动控制解耦为两阶段处理。<br>
◆ 认知推理阶段用视觉语言模型将第一人称视觉与语言指令投影到离散运动原语空间，迫使模型学习目标一致的语义表示，弥合高层感知理解与低层动作执行之间的语义鸿沟。<br>
◆ 运动生成阶段以这些离散表征作为条件信号驱动扩散式运动生成器，在连续潜空间中迭代去噪，合成物理合理且时序连贯的三维人体运动轨迹。<br>
◆ 该设计借鉴生物认知推理与运动控制的解耦机制，从架构层面缓解推理与生成联合优化带来的梯度冲突。<br>
◆ 大量实验表明EgoMotion达到当前最优性能，生成的运动会话在语义对齐与运动学质量上均优于现有方法。</details></td></tr>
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
<tr><td>2026.04.10</td><td><a href="https://arxiv.org/pdf/2604.08921">TAIHRI: Task-Aware 3D Human Keypoints Localization for Close-Range Human-Robot Interaction</a> · <a href="https://github.com/Tencent/TAIHRI">代码</a><details><summary>摘要</summary>本文针对近距离人机交互中机器人更关注任务相关身体部位在自视角相机坐标系下精确度量定位的问题，提出首个面向近距离人机交互感知的视觉语言模型TAIHRI。<br>
◆ 方法核心是将3D关键点量化到有限交互空间，通过下一词元预测进行2D关键点推理，从而精确定位关键身体部位的3D空间坐标。<br>
◆ 模型能够理解用户的运动指令，并将机器人注意力引导至与任务最相关的关键点上。<br>
◆ 该方法可无缝适配自然语言控制或全局空间人体网格恢复等下游任务。<br>
◆ 在自视角交互基准上的实验表明，TAIHRI对任务关键身体部位的估计精度优于现有方法。<br>
◆ 该工作为具身人机交互领域开辟了新的研究路径。</details></td></tr>
<tr><td>2026.04.09</td><td><a href="https://arxiv.org/pdf/2604.07997">Few-Shot Incremental 3D Object Detection in Dynamic Indoor Environments</a> · <a href="https://github.com/zyrant/FI3Det">代码</a><details><summary>摘要</summary>本文针对动态室内环境中增量3D检测依赖新类大量标注的问题，提出FI3Det少样本增量3D检测框架，利用视觉语言模型学习未见类别知识以实现高效感知。<br>
◆ 在基阶段引入VLM引导的未知物体学习模块，利用VLM挖掘未知物体并提取2D语义特征与类无关3D边界框等综合表征。<br>
◆ 设计加权机制，根据空间位置和框内特征一致性对点级与框级特征贡献进行重加权，以缓解表征噪声。<br>
◆ 提出门控多模态原型印记模块，由对齐的2D语义与3D几何特征构建类别原型并计算分类分数，再通过多模态门控融合实现新物体检测。<br>
◆ 作为首个少样本增量3D目标检测框架，在ScanNet V2和SUN RGB-D上建立批处理与序列两种评估设置，实验结果一致且显著优于基线方法。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-03">2026-03 · 15 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.03.27</td><td><a href="https://arxiv.org/pdf/2603.26837">SpatialAnt: Autonomous Zero-Shot Robot Navigation via Active Scene Reconstruction and Visual Anticipation</a><p>本文针对零样本视觉语言导航中自建场景重建不完整且含噪声、难以直接用于真实机器人部署的问题，提出SpatialAnt零样本导航框架，通过物理接地与视觉预判弥合不完美自重建与鲁棒执行之间的差距。<br>
◆ 提出物理接地策略，为单目视觉重建恢复绝对度量尺度，解决自建地图尺度缺失问题。<br>
◆ 提出视觉预判机制，不将噪声点云当作绝对空间参考，而是渲染未来观测以支持反事实推理，剪除与人类指令矛盾的路径。<br>
◆ 在仿真环境中显著超越现有零样本方法，R2R-CE成功率达66%，RxR-CE成功率达50.8%。<br>
◆ 在Hello Robot真实机器人上部署验证，在挑战性真实场景中取得52%的成功率，证实框架的效率与有效性。</p></td></tr>
<tr><td>2026.03.27</td><td><a href="https://arxiv.org/pdf/2603.26362">HandVQA: Diagnosing and Improving Fine-Grained Spatial Reasoning about Hands in Vision-Language Models</a><p>本文针对视觉语言模型在精细手部空间推理上的系统性缺陷，提出HandVQA大规模诊断基准，通过多选题形式评估模型对手部关节空间关系的理解。<br>
◆ 基于FreiHAND、InterHand2.6M、FPHA等高质量3D手部数据集构建了超过160万个受控多选题，覆盖角度、距离和相对位置等空间关系探测。<br>
◆ 对LLaVA、DeepSeek和Qwen-VL等主流模型在基座与LoRA微调设置下进行系统评测，揭示了幻觉手指部位、几何解读错误和泛化能力差等系统性局限。<br>
◆ 验证了从该基准学到的3D空间知识可零样本迁移至下游任务，在手势识别上提升10.33%、手物交互上提升2.63%，表明基准兼具诊断与改进路径的双重价值。</p></td></tr>
<tr><td>2026.03.26</td><td><a href="https://arxiv.org/pdf/2603.25791">ArtHOI: Taming Foundation Models for Monocular 4D Reconstruction of Hand-Articulated-Object Interactions</a><p>本文提出ArtHOI，首次实现从单目RGB视频重建4D人手-关节物体交互，采用基于优化的框架整合并精炼多个基础模型的先验。<br>
◆ 提出自适应采样精炼（ASR）方法，优化物体的度量尺度与位姿，将归一化网格锚定到世界空间。<br>
◆ 提出多模态大语言模型引导的手-物对齐方法，利用接触推理信息作为手-物网格组合优化的约束。<br>
◆ 贡献两个新数据集ArtHOI-RGBD和ArtHOI-Wild，用于全面评测该任务。<br>
◆ 大量实验验证ArtHOI在多样物体与交互场景下的鲁棒性与有效性。</p></td></tr>
<tr><td>2026.03.26</td><td><a href="https://arxiv.org/pdf/2603.25411">HiSpatial: Taming Hierarchical 3D Spatial Understanding in Vision-Language Models</a><p>论文针对视觉语言模型在3D空间理解上缺乏类人空间智能的问题，提出将3D空间理解学习分解为从几何感知到抽象空间推理四个递进层级的层次化框架，并据此构建自动化数据生成流程与RGB-D视觉语言模型。<br>
◆ 方法上提出四层级递进框架，将VLM的3D空间理解学习从几何感知逐步过渡到高级空间推理，为任务设计提供原则性指导。<br>
◆ 构建自动化流水线处理约500万张图像、超4500万个物体，生成覆盖多任务多场景的3D空间VQA对用于监督微调。<br>
◆ 开发RGB-D视觉语言模型，引入度量尺度点图作为辅助输入以进一步增强空间理解能力。<br>
◆ 实验表明该方法在多个空间理解与推理基准上达到最先进性能，超越专用空间模型及Gemini-2.5-pro、GPT-5等大型专有系统。<br>
◆ 分析揭示了各层级任务之间的明显依赖关系，为多层级任务设计如何促进3D空间智能涌现提供了新见解。</p></td></tr>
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
<tr><td>2026.03.17</td><td><a href="https://arxiv.org/pdf/2603.14497">WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning</a><p>针对自动驾驶中视觉语言模型空间理解不足与世界模型高层面语义推理欠缺的问题，论文提出WorldVLM混合架构，将视觉语言模型与世界模型统一起来以兼顾上下文推理与动态预测。<br>
◆ 核心方法是让高层视觉语言模型生成行为指令来引导驾驶世界模型，使驾驶决策既具备可解释性又具备上下文感知能力。<br>
◆ 架构设计上发挥两类模型的互补优势：视觉语言模型负责基于场景上下文的驾驶行为决策，世界模型负责内化环境动态并预测未来场景演化。<br>
◆ 论文系统评估了多种条件引导策略，即如何将视觉语言模型输出的行为指令有效注入世界模型进行条件化预测。<br>
◆ 研究还总结了该混合架构在设计与集成中面临的关键挑战，为后续融合VLM与WM的自动驾驶系统提供了实践洞察。<br>
◆ 整体创新在于首次将世界模型作为由VLM指令引导的可解释驾驶执行器，兼顾泛化能力与动态预测精度，为端到端自动驾驶提供新范式。</p></td></tr>
<tr><td>2026.03.11</td><td><a href="https://arxiv.org/pdf/2603.13399">FlowAD: Ego-Scene Interactive Modeling for Autonomous Driving</a><p>论文针对现有自动驾驶环境建模忽视自车运动对观测反馈的问题，提出自车-场景交互建模范式及基于场景流的通用框架FlowAD。<br>
◆ 创新性地将自车-场景交互表示为相对自车的场景流，使自车运动反馈能在特征学习模式中建模，并可直接利用现有日志回放数据集而非场景仿真。<br>
◆ 提出自车引导的场景划分方法，由自车前进方向和转向速度直接塑造基本流单元，以量化场景流并体现自车运动影响。<br>
◆ 基于流单元进行空间与时间流预测，建模场景流的空间位移与时间变化动态，并通过任务感知增强以对象级和区域级策略服务多种下游任务。<br>
◆ 提出Frames before Correct Planning（FCP）新指标以评估场景理解能力，在开环与闭环评测中验证了框架在感知、端到端规划与VLM分析上的通用性与有效性。<br>
◆ 实验显示FlowAD在nuScenes上较SparseDrive降低19%碰撞率、FCP提升1.39帧（60%），并在Bench2Drive上取得51.77的驾驶分数。</p></td></tr>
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
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2601.05611">FLARE: Learning Future-Aware Latent Representations from Vision-Language Models for Autonomous Driving</a><p>针对现有端到端自动驾驶方法依赖人工语言标注、离散语言token与连续驾驶轨迹不匹配的问题，本文提出FLARE框架，通过自监督未来特征预测激活预训练视觉语言模型的视觉语义能力，无需语言监督。<br>
◆ 摒弃文本对齐，引入自监督未来特征预测目标，迫使模型在潜在空间中直接预测场景动态与自车运动，从大规模无标注轨迹数据中学习鲁棒驾驶表征。<br>
◆ 将组相对策略优化（GRPO）融入规划过程，进一步细化决策质量。<br>
◆ 在NAVSIM基准上取得最先进性能，验证了通过预测性自监督而非显式语言生成来利用VLM知识的有效性。</p></td></tr>
<tr><td>2026.03.08</td><td><a href="https://arxiv.org/pdf/2603.07660">Holi-Spatial: Evolving Video Streams into Holistic 3D Spatial Intelligence</a><p>本文针对现有3D空间理解数据集依赖人工标注、规模受限且存在领域鸿沟的问题，提出Holi-Spatial——首个从原始视频全自动构建的大规模空间感知多模态数据集及其数据策管流程。<br>
◆ 提出全自动数据构建管线，无需人工干预即可从原始视频生成空间感知多模态数据，支持从3DGS重建与渲染深度图到对象级与关系级语义标注的多层次空间监督。<br>
◆ 构建Holi-Spatial-4M，包含12K优化3DGS场景、1.3M二维掩码、320K三维边界框、320K实例描述、1.2M三维定位实例及1.2M空间QA对，覆盖几何、关系与语义推理任务。<br>
◆ 在ScanNet、ScanNet++和DL3DV等数据集上，数据策管质量显著优于现有前馈与逐场景优化方法。<br>
◆ 使用该数据集微调视觉语言模型进行空间推理任务，模型性能获得大幅提升。</p></td></tr>
<tr><td>2026.03.02</td><td><a href="https://arxiv.org/pdf/2509.24385">Vid-LLM: A Compact Video-based 3D Multimodal LLM with Reconstruction-Reasoning Synergy</a><p>本文针对现有3D多模态大模型依赖3D数据输入、可扩展性与泛化性受限的问题，提出Vid-LLM，一种直接处理视频输入而无需外部3D数据的紧凑型3D多模态大模型。<br>
◆ 方法上直接利用几何先验提升场景感知性能，实现重建与推理的协同。<br>
◆ 设计跨任务适配器CTA模块，将3D几何先验与视觉语言表示紧凑对齐。<br>
◆ 引入度量深度模型，从重建结果中恢复真实尺度几何，保证几何一致性与完整性。<br>
◆ 采用两阶段蒸馏优化策略微调模型，实现快速收敛并稳定训练。<br>
◆ 在3D问答、3D密集描述和3D视觉定位等多项基准上验证了有效性，展现优越的多任务能力。</p></td></tr>
<tr><td>2026.03.01</td><td><a href="https://arxiv.org/pdf/2603.00905">pySpatial: Generating 3D Visual Programs for Zero-Shot Spatial Reasoning</a><p>pySpatial针对多模态大模型难以理解三维空间世界的问题，提出一个通过生成Python代码调用空间工具的视觉编程框架，实现零样本三维空间推理。<br>
◆ 方法核心：模型根据图像序列和自然语言查询，组合调用三维重建、相机位姿恢复、新视角渲染等空间工具函数，将原始二维输入转换为可探索的三维场景，使模型能在结构化空间表示上进行显式推理。<br>
◆ 零样本特性：整个框架无需梯度微调，完全在零样本设置下运行，降低了训练成本与数据依赖。<br>
◆ 基准测试表现：在MindCube和Omni3D-Bench两个挑战性基准上持续超越强MLLM基线，例如在MindCube上比GPT-4.1-mini高出12.94%。<br>
◆ 真实场景验证：开展真实世界室内导航实验，机器人利用pySpatial生成的路径规划成功穿越复杂环境，证明方法的实际有效性。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.03.27</td><td><a href="https://arxiv.org/pdf/2603.26837">SpatialAnt: Autonomous Zero-Shot Robot Navigation via Active Scene Reconstruction and Visual Anticipation</a><details><summary>摘要</summary>本文针对零样本视觉语言导航中自建场景重建不完整且含噪声、难以直接用于真实机器人部署的问题，提出SpatialAnt零样本导航框架，通过物理接地与视觉预判弥合不完美自重建与鲁棒执行之间的差距。<br>
◆ 提出物理接地策略，为单目视觉重建恢复绝对度量尺度，解决自建地图尺度缺失问题。<br>
◆ 提出视觉预判机制，不将噪声点云当作绝对空间参考，而是渲染未来观测以支持反事实推理，剪除与人类指令矛盾的路径。<br>
◆ 在仿真环境中显著超越现有零样本方法，R2R-CE成功率达66%，RxR-CE成功率达50.8%。<br>
◆ 在Hello Robot真实机器人上部署验证，在挑战性真实场景中取得52%的成功率，证实框架的效率与有效性。</details></td></tr>
<tr><td>2026.03.27</td><td><a href="https://arxiv.org/pdf/2603.26362">HandVQA: Diagnosing and Improving Fine-Grained Spatial Reasoning about Hands in Vision-Language Models</a><details><summary>摘要</summary>本文针对视觉语言模型在精细手部空间推理上的系统性缺陷，提出HandVQA大规模诊断基准，通过多选题形式评估模型对手部关节空间关系的理解。<br>
◆ 基于FreiHAND、InterHand2.6M、FPHA等高质量3D手部数据集构建了超过160万个受控多选题，覆盖角度、距离和相对位置等空间关系探测。<br>
◆ 对LLaVA、DeepSeek和Qwen-VL等主流模型在基座与LoRA微调设置下进行系统评测，揭示了幻觉手指部位、几何解读错误和泛化能力差等系统性局限。<br>
◆ 验证了从该基准学到的3D空间知识可零样本迁移至下游任务，在手势识别上提升10.33%、手物交互上提升2.63%，表明基准兼具诊断与改进路径的双重价值。</details></td></tr>
<tr><td>2026.03.26</td><td><a href="https://arxiv.org/pdf/2603.25791">ArtHOI: Taming Foundation Models for Monocular 4D Reconstruction of Hand-Articulated-Object Interactions</a><details><summary>摘要</summary>本文提出ArtHOI，首次实现从单目RGB视频重建4D人手-关节物体交互，采用基于优化的框架整合并精炼多个基础模型的先验。<br>
◆ 提出自适应采样精炼（ASR）方法，优化物体的度量尺度与位姿，将归一化网格锚定到世界空间。<br>
◆ 提出多模态大语言模型引导的手-物对齐方法，利用接触推理信息作为手-物网格组合优化的约束。<br>
◆ 贡献两个新数据集ArtHOI-RGBD和ArtHOI-Wild，用于全面评测该任务。<br>
◆ 大量实验验证ArtHOI在多样物体与交互场景下的鲁棒性与有效性。</details></td></tr>
<tr><td>2026.03.26</td><td><a href="https://arxiv.org/pdf/2603.25411">HiSpatial: Taming Hierarchical 3D Spatial Understanding in Vision-Language Models</a><details><summary>摘要</summary>论文针对视觉语言模型在3D空间理解上缺乏类人空间智能的问题，提出将3D空间理解学习分解为从几何感知到抽象空间推理四个递进层级的层次化框架，并据此构建自动化数据生成流程与RGB-D视觉语言模型。<br>
◆ 方法上提出四层级递进框架，将VLM的3D空间理解学习从几何感知逐步过渡到高级空间推理，为任务设计提供原则性指导。<br>
◆ 构建自动化流水线处理约500万张图像、超4500万个物体，生成覆盖多任务多场景的3D空间VQA对用于监督微调。<br>
◆ 开发RGB-D视觉语言模型，引入度量尺度点图作为辅助输入以进一步增强空间理解能力。<br>
◆ 实验表明该方法在多个空间理解与推理基准上达到最先进性能，超越专用空间模型及Gemini-2.5-pro、GPT-5等大型专有系统。<br>
◆ 分析揭示了各层级任务之间的明显依赖关系，为多层级任务设计如何促进3D空间智能涌现提供了新见解。</details></td></tr>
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
<tr><td>2026.03.17</td><td><a href="https://arxiv.org/pdf/2603.14497">WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning</a><details><summary>摘要</summary>针对自动驾驶中视觉语言模型空间理解不足与世界模型高层面语义推理欠缺的问题，论文提出WorldVLM混合架构，将视觉语言模型与世界模型统一起来以兼顾上下文推理与动态预测。<br>
◆ 核心方法是让高层视觉语言模型生成行为指令来引导驾驶世界模型，使驾驶决策既具备可解释性又具备上下文感知能力。<br>
◆ 架构设计上发挥两类模型的互补优势：视觉语言模型负责基于场景上下文的驾驶行为决策，世界模型负责内化环境动态并预测未来场景演化。<br>
◆ 论文系统评估了多种条件引导策略，即如何将视觉语言模型输出的行为指令有效注入世界模型进行条件化预测。<br>
◆ 研究还总结了该混合架构在设计与集成中面临的关键挑战，为后续融合VLM与WM的自动驾驶系统提供了实践洞察。<br>
◆ 整体创新在于首次将世界模型作为由VLM指令引导的可解释驾驶执行器，兼顾泛化能力与动态预测精度，为端到端自动驾驶提供新范式。</details></td></tr>
<tr><td>2026.03.11</td><td><a href="https://arxiv.org/pdf/2603.13399">FlowAD: Ego-Scene Interactive Modeling for Autonomous Driving</a><details><summary>摘要</summary>论文针对现有自动驾驶环境建模忽视自车运动对观测反馈的问题，提出自车-场景交互建模范式及基于场景流的通用框架FlowAD。<br>
◆ 创新性地将自车-场景交互表示为相对自车的场景流，使自车运动反馈能在特征学习模式中建模，并可直接利用现有日志回放数据集而非场景仿真。<br>
◆ 提出自车引导的场景划分方法，由自车前进方向和转向速度直接塑造基本流单元，以量化场景流并体现自车运动影响。<br>
◆ 基于流单元进行空间与时间流预测，建模场景流的空间位移与时间变化动态，并通过任务感知增强以对象级和区域级策略服务多种下游任务。<br>
◆ 提出Frames before Correct Planning（FCP）新指标以评估场景理解能力，在开环与闭环评测中验证了框架在感知、端到端规划与VLM分析上的通用性与有效性。<br>
◆ 实验显示FlowAD在nuScenes上较SparseDrive降低19%碰撞率、FCP提升1.39帧（60%），并在Bench2Drive上取得51.77的驾驶分数。</details></td></tr>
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
<tr><td>2026.03.09</td><td><a href="https://arxiv.org/pdf/2601.05611">FLARE: Learning Future-Aware Latent Representations from Vision-Language Models for Autonomous Driving</a><details><summary>摘要</summary>针对现有端到端自动驾驶方法依赖人工语言标注、离散语言token与连续驾驶轨迹不匹配的问题，本文提出FLARE框架，通过自监督未来特征预测激活预训练视觉语言模型的视觉语义能力，无需语言监督。<br>
◆ 摒弃文本对齐，引入自监督未来特征预测目标，迫使模型在潜在空间中直接预测场景动态与自车运动，从大规模无标注轨迹数据中学习鲁棒驾驶表征。<br>
◆ 将组相对策略优化（GRPO）融入规划过程，进一步细化决策质量。<br>
◆ 在NAVSIM基准上取得最先进性能，验证了通过预测性自监督而非显式语言生成来利用VLM知识的有效性。</details></td></tr>
<tr><td>2026.03.08</td><td><a href="https://arxiv.org/pdf/2603.07660">Holi-Spatial: Evolving Video Streams into Holistic 3D Spatial Intelligence</a><details><summary>摘要</summary>本文针对现有3D空间理解数据集依赖人工标注、规模受限且存在领域鸿沟的问题，提出Holi-Spatial——首个从原始视频全自动构建的大规模空间感知多模态数据集及其数据策管流程。<br>
◆ 提出全自动数据构建管线，无需人工干预即可从原始视频生成空间感知多模态数据，支持从3DGS重建与渲染深度图到对象级与关系级语义标注的多层次空间监督。<br>
◆ 构建Holi-Spatial-4M，包含12K优化3DGS场景、1.3M二维掩码、320K三维边界框、320K实例描述、1.2M三维定位实例及1.2M空间QA对，覆盖几何、关系与语义推理任务。<br>
◆ 在ScanNet、ScanNet++和DL3DV等数据集上，数据策管质量显著优于现有前馈与逐场景优化方法。<br>
◆ 使用该数据集微调视觉语言模型进行空间推理任务，模型性能获得大幅提升。</details></td></tr>
<tr><td>2026.03.02</td><td><a href="https://arxiv.org/pdf/2509.24385">Vid-LLM: A Compact Video-based 3D Multimodal LLM with Reconstruction-Reasoning Synergy</a><details><summary>摘要</summary>本文针对现有3D多模态大模型依赖3D数据输入、可扩展性与泛化性受限的问题，提出Vid-LLM，一种直接处理视频输入而无需外部3D数据的紧凑型3D多模态大模型。<br>
◆ 方法上直接利用几何先验提升场景感知性能，实现重建与推理的协同。<br>
◆ 设计跨任务适配器CTA模块，将3D几何先验与视觉语言表示紧凑对齐。<br>
◆ 引入度量深度模型，从重建结果中恢复真实尺度几何，保证几何一致性与完整性。<br>
◆ 采用两阶段蒸馏优化策略微调模型，实现快速收敛并稳定训练。<br>
◆ 在3D问答、3D密集描述和3D视觉定位等多项基准上验证了有效性，展现优越的多任务能力。</details></td></tr>
<tr><td>2026.03.01</td><td><a href="https://arxiv.org/pdf/2603.00905">pySpatial: Generating 3D Visual Programs for Zero-Shot Spatial Reasoning</a><details><summary>摘要</summary>pySpatial针对多模态大模型难以理解三维空间世界的问题，提出一个通过生成Python代码调用空间工具的视觉编程框架，实现零样本三维空间推理。<br>
◆ 方法核心：模型根据图像序列和自然语言查询，组合调用三维重建、相机位姿恢复、新视角渲染等空间工具函数，将原始二维输入转换为可探索的三维场景，使模型能在结构化空间表示上进行显式推理。<br>
◆ 零样本特性：整个框架无需梯度微调，完全在零样本设置下运行，降低了训练成本与数据依赖。<br>
◆ 基准测试表现：在MindCube和Omni3D-Bench两个挑战性基准上持续超越强MLLM基线，例如在MindCube上比GPT-4.1-mini高出12.94%。<br>
◆ 真实场景验证：开展真实世界室内导航实验，机器人利用pySpatial生成的路径规划成功穿越复杂环境，证明方法的实际有效性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-02">2026-02 · 3 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 3 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.02.26</td><td><a href="https://arxiv.org/pdf/2602.22549">DrivePTS: A Progressive Learning Framework with Textual and Structural Enhancement for Driving Scene Generation</a><p>本文针对驾驶场景生成中几何条件相互依赖导致独立控制失效、语义与结构细节不足的问题，提出渐进学习框架DrivePTS，通过文本与结构增强实现高保真可控生成。<br>
◆ 采用渐进学习策略缓解高清地图与3D边界框之间的条件依赖，并引入显式互信息约束加以强化。<br>
◆ 利用视觉语言模型生成覆盖六个语义方面的多视角分层描述，提供细粒度文本引导以改善背景建模。<br>
◆ 设计频率引导的结构损失，增强模型对高频元素的敏感度，提升前景结构保真度。<br>
◆ 实验表明该方法在生成多样驾驶场景的保真度与可控性上达到最新水平，并能成功生成此前方法失败的罕见场景，展现出强泛化能力。</p></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06041">Predicting Camera Pose from Perspective Descriptions for Spatial Reasoning</a><p>论文针对多模态大模型在多视角空间推理中难以建立跨视角3D一致理解并推理新视角的问题，提出姿态感知多图框架CAMCUE，以相机姿态作为跨视角融合与新视角推理的显式几何锚点。<br>
◆ 将每个视角的姿态注入视觉token，实现姿态感知的跨视角特征融合。<br>
◆ 将自然语言视角描述直接定位到目标相机姿态，避免测试时耗时的搜索匹配。<br>
◆ 生成姿态条件下的想象目标视图，辅助回答视角转换问题。<br>
◆ 构建CAMCUE-DATA数据集，含27,668条训练和508条测试实例，并提供人工标注视角描述以评估对自然语言的泛化。<br>
◆ 总体准确率提升9.06%，从自然语言描述预测目标姿态的旋转20°内准确率超90%、平移误差在0.5阈值内，推理时间由256.6秒降至1.45秒。</p></td></tr>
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
<tr><td>2026.02.26</td><td><a href="https://arxiv.org/pdf/2602.22549">DrivePTS: A Progressive Learning Framework with Textual and Structural Enhancement for Driving Scene Generation</a><details><summary>摘要</summary>本文针对驾驶场景生成中几何条件相互依赖导致独立控制失效、语义与结构细节不足的问题，提出渐进学习框架DrivePTS，通过文本与结构增强实现高保真可控生成。<br>
◆ 采用渐进学习策略缓解高清地图与3D边界框之间的条件依赖，并引入显式互信息约束加以强化。<br>
◆ 利用视觉语言模型生成覆盖六个语义方面的多视角分层描述，提供细粒度文本引导以改善背景建模。<br>
◆ 设计频率引导的结构损失，增强模型对高频元素的敏感度，提升前景结构保真度。<br>
◆ 实验表明该方法在生成多样驾驶场景的保真度与可控性上达到最新水平，并能成功生成此前方法失败的罕见场景，展现出强泛化能力。</details></td></tr>
<tr><td>2026.02.06</td><td><a href="https://arxiv.org/pdf/2602.06041">Predicting Camera Pose from Perspective Descriptions for Spatial Reasoning</a><details><summary>摘要</summary>论文针对多模态大模型在多视角空间推理中难以建立跨视角3D一致理解并推理新视角的问题，提出姿态感知多图框架CAMCUE，以相机姿态作为跨视角融合与新视角推理的显式几何锚点。<br>
◆ 将每个视角的姿态注入视觉token，实现姿态感知的跨视角特征融合。<br>
◆ 将自然语言视角描述直接定位到目标相机姿态，避免测试时耗时的搜索匹配。<br>
◆ 生成姿态条件下的想象目标视图，辅助回答视角转换问题。<br>
◆ 构建CAMCUE-DATA数据集，含27,668条训练和508条测试实例，并提供人工标注视角描述以评估对自然语言的泛化。<br>
◆ 总体准确率提升9.06%，从自然语言描述预测目标姿态的旋转20°内准确率超90%、平移误差在0.5阈值内，推理时间由256.6秒降至1.45秒。</details></td></tr>
<tr><td>2026.02.03</td><td><a href="https://arxiv.org/pdf/2602.03361">Z3D: Zero-Shot 3D Visual Grounding from Images</a> · <a href="https://github.com/col14m/z3d">代码</a><details><summary>摘要</summary>本文针对仅依赖多视角图像、无需几何监督或物体先验的零样本3D视觉定位问题，提出通用定位流程Z3D。<br>
◆ 方法可灵活处理多视角图像，并可选择性地融合相机位姿与深度图。<br>
◆ 识别出先前零样本方法导致性能显著下降的关键瓶颈，并针对性地加以解决。<br>
◆ 采用最先进的零样本3D实例分割方法生成高质量3D边界框候选。<br>
◆ 通过基于提示的分割进行高级推理，充分利用现代视觉语言模型的全部能力。<br>
◆ 在ScanRefer和Nr3D基准上实验表明，该方法在零样本方法中达到最先进性能。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-01">2026-01 · 5 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 5 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.01.28</td><td><a href="https://arxiv.org/pdf/2509.09332">OmniEVA: Embodied Versatile Planner via Task-Adaptive 3D-Grounded and Embodiment-aware Reasoning</a><p>OmniEVA针对现有MLLM具身系统存在的几何适应性不足与具身约束缺失两大问题，提出了一种通过任务自适应3D grounding和具身感知推理实现多功能具身规划的方法。<br>
◆ 提出任务自适应3D grounding机制，通过门控路由器根据上下文需求对3D融合进行显式选择性调控，实现面向多样具身任务的上下文感知3D定位。<br>
◆ 提出具身感知推理框架，将任务目标与具身约束共同纳入推理循环，使规划决策兼具目标导向性与实际可执行性。<br>
◆ 在多个具身推理任务上取得最先进的通用具身推理性能。<br>
◆ 在广泛下游场景中展现出强泛化能力，并通过所提出的基础任务与复合任务基准验证了其稳健且多功能的规划能力。</p></td></tr>
<tr><td>2026.01.19</td><td><a href="https://arxiv.org/pdf/2508.10427">STRIDE-QA: Visual Question Answering Dataset for Spatiotemporal Reasoning in Urban Driving Scenes</a><p>本文针对现有视觉语言模型因静态网络图文训练而难以进行精确时空推理的问题，提出STRIDE-QA——基于东京100小时多传感器驾驶数据构建的大规模城市驾驶场景时空推理VQA数据集。<br>
◆ 数据集规模达1600万问答对、27万帧，是城市驾驶时空推理领域最大的VQA数据集，覆盖多样且具有挑战性的真实驾驶条件。<br>
◆ 依托3D边界框、分割掩码和多目标轨迹等自动生成的密集标注，支持以物体为中心和以自我为中心两类推理。<br>
◆ 提出三项新颖QA任务，要求空间定位与时间预测，实现物理落地的推理评估。<br>
◆ 基准测试显示现有通用VLM表现接近零，尤其在预测一致性上几乎无得分。<br>
◆ 在STRIDE-QA上微调后，VLM空间定位成功率达55%、未来运动预测一致性达28%，较通用模型近乎零分显著提升，为安全关键自动驾驶系统提供可靠基础。</p></td></tr>
<tr><td>2026.01.16</td><td><a href="https://arxiv.org/pdf/2601.11442">Map2Thought: Explicit 3D Spatial Reasoning via Metric Cognitive Maps</a><p>论文针对3D视觉语言模型缺乏显式可解释空间推理的问题，提出Map2Thought框架，通过度量认知地图与认知思维链实现可解释的3D空间推理。<br>
◆ 提出Metric-CogMap统一空间表征，融合离散网格用于关系推理与连续度量尺度表示用于精确几何理解。<br>
◆ 提出Cog-CoT在Metric-CogMap基础上通过向量运算、包围盒距离和遮挡感知外观顺序等确定性操作进行显式几何推理，生成可解释的推理轨迹。<br>
◆ 实验表明该方法仅用一半监督数据即达59.9%准确率，接近全数据训练的60.9%基线。<br>
◆ 在VSI-Bench上于10%、25%、50%训练子集下分别持续超越最先进方法5.3%、4.8%和4.0%。</p></td></tr>
<tr><td>2026.01.12</td><td><a href="https://arxiv.org/pdf/2503.22976">From Flatland to Space: Teaching Vision-Language Models to Perceive and Reason in 3D</a><p>本文针对现有大型视觉语言模型空间感知能力不足、难以推理复杂三维场景的问题，提出不引入3D表示、而是利用空间相关图像数据释放模型潜力的方法。<br>
◆ 构建了基于三维真值场景数据的2D空间数据生成与标注流水线，可生成从基础感知到复杂推理的多样化空间任务。<br>
◆ 基于该流水线从多个公开数据集的数千场景中构建了大规模数据集SPAR-7M。<br>
◆ 提出SPAR-Bench基准，支持单视图和多视图输入，比现有空间基准更全面地评估空间能力。<br>
◆ 在SPAR-7M和大规模2D数据上训练后，模型在2D空间基准上达到最先进性能。<br>
◆ 在3D任务特定数据上进一步微调后取得有竞争力的结果，验证了数据集对增强空间推理的有效性。</p></td></tr>
<tr><td>2026.01.07</td><td><a href="https://arxiv.org/pdf/2601.03956">CoINS: Counterfactual Interactive Navigation via Skill-Aware VLM</a><p>本文针对现有VLM导航器仅能被动避障、缺乏对机器人物理能力理解而无法主动清理阻塞路径的问题，提出CoINS分层框架，通过技能感知VLM实现反事实交互导航。<br>
◆ 微调出InterNav-VLM模型，将技能可供性与具体约束参数融入输入上下文，并锚定到度量尺度环境表示中。<br>
◆ 通过在自建InterNav数据集上微调内化反事实推理逻辑，使模型隐式评估移除物体对导航连通性的因果效应，从而判断交互必要性与目标选择。<br>
◆ 利用强化学习构建综合技能库，引入面向可通行性的策略以操作多样物体完成路径清理，实现高层规划与底层执行的衔接。<br>
◆ 在Isaac Sim中提出系统化基准，同时评估交互导航的推理与执行两方面能力。<br>
◆ 仿真与真实实验表明CoINS显著优于代表性基线，总体成功率高17%，复杂长时程场景提升超80%。</p></td></tr>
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
<tr><td>2026.01.19</td><td><a href="https://arxiv.org/pdf/2508.10427">STRIDE-QA: Visual Question Answering Dataset for Spatiotemporal Reasoning in Urban Driving Scenes</a><details><summary>摘要</summary>本文针对现有视觉语言模型因静态网络图文训练而难以进行精确时空推理的问题，提出STRIDE-QA——基于东京100小时多传感器驾驶数据构建的大规模城市驾驶场景时空推理VQA数据集。<br>
◆ 数据集规模达1600万问答对、27万帧，是城市驾驶时空推理领域最大的VQA数据集，覆盖多样且具有挑战性的真实驾驶条件。<br>
◆ 依托3D边界框、分割掩码和多目标轨迹等自动生成的密集标注，支持以物体为中心和以自我为中心两类推理。<br>
◆ 提出三项新颖QA任务，要求空间定位与时间预测，实现物理落地的推理评估。<br>
◆ 基准测试显示现有通用VLM表现接近零，尤其在预测一致性上几乎无得分。<br>
◆ 在STRIDE-QA上微调后，VLM空间定位成功率达55%、未来运动预测一致性达28%，较通用模型近乎零分显著提升，为安全关键自动驾驶系统提供可靠基础。</details></td></tr>
<tr><td>2026.01.16</td><td><a href="https://arxiv.org/pdf/2601.11442">Map2Thought: Explicit 3D Spatial Reasoning via Metric Cognitive Maps</a><details><summary>摘要</summary>论文针对3D视觉语言模型缺乏显式可解释空间推理的问题，提出Map2Thought框架，通过度量认知地图与认知思维链实现可解释的3D空间推理。<br>
◆ 提出Metric-CogMap统一空间表征，融合离散网格用于关系推理与连续度量尺度表示用于精确几何理解。<br>
◆ 提出Cog-CoT在Metric-CogMap基础上通过向量运算、包围盒距离和遮挡感知外观顺序等确定性操作进行显式几何推理，生成可解释的推理轨迹。<br>
◆ 实验表明该方法仅用一半监督数据即达59.9%准确率，接近全数据训练的60.9%基线。<br>
◆ 在VSI-Bench上于10%、25%、50%训练子集下分别持续超越最先进方法5.3%、4.8%和4.0%。</details></td></tr>
<tr><td>2026.01.12</td><td><a href="https://arxiv.org/pdf/2503.22976">From Flatland to Space: Teaching Vision-Language Models to Perceive and Reason in 3D</a><details><summary>摘要</summary>本文针对现有大型视觉语言模型空间感知能力不足、难以推理复杂三维场景的问题，提出不引入3D表示、而是利用空间相关图像数据释放模型潜力的方法。<br>
◆ 构建了基于三维真值场景数据的2D空间数据生成与标注流水线，可生成从基础感知到复杂推理的多样化空间任务。<br>
◆ 基于该流水线从多个公开数据集的数千场景中构建了大规模数据集SPAR-7M。<br>
◆ 提出SPAR-Bench基准，支持单视图和多视图输入，比现有空间基准更全面地评估空间能力。<br>
◆ 在SPAR-7M和大规模2D数据上训练后，模型在2D空间基准上达到最先进性能。<br>
◆ 在3D任务特定数据上进一步微调后取得有竞争力的结果，验证了数据集对增强空间推理的有效性。</details></td></tr>
<tr><td>2026.01.07</td><td><a href="https://arxiv.org/pdf/2601.03956">CoINS: Counterfactual Interactive Navigation via Skill-Aware VLM</a><details><summary>摘要</summary>本文针对现有VLM导航器仅能被动避障、缺乏对机器人物理能力理解而无法主动清理阻塞路径的问题，提出CoINS分层框架，通过技能感知VLM实现反事实交互导航。<br>
◆ 微调出InterNav-VLM模型，将技能可供性与具体约束参数融入输入上下文，并锚定到度量尺度环境表示中。<br>
◆ 通过在自建InterNav数据集上微调内化反事实推理逻辑，使模型隐式评估移除物体对导航连通性的因果效应，从而判断交互必要性与目标选择。<br>
◆ 利用强化学习构建综合技能库，引入面向可通行性的策略以操作多样物体完成路径清理，实现高层规划与底层执行的衔接。<br>
◆ 在Isaac Sim中提出系统化基准，同时评估交互导航的推理与执行两方面能力。<br>
◆ 仿真与真实实验表明CoINS显著优于代表性基线，总体成功率高17%，复杂长时程场景提升超80%。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-12">2025-12 · 6 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 6 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.12.23</td><td><a href="https://arxiv.org/pdf/2512.20557">Learning to Reason in 4D: Dynamic Spatial Understanding for Vision Language Models</a><p>本文针对视觉语言模型在动态空间推理（DSR）上的不足，提出DSR Suite，从数据集、基准和模型三方面系统提升其能力。<br>
◆ 设计自动化流水线，利用视觉基础模型从真实视频中提取相机位姿、局部点云、物体掩码、朝向和3D轨迹等几何与运动信息，生成DSR-Train训练集和经人工精修的DSR-Bench评测基准。<br>
◆ 数据强调真实视频来源、物体与场景级3D要求、视角变换、多物体交互以及细粒度过程性答案，相比已有工作更贴近真实动态场景。<br>
◆ 提出轻量级几何选择模块（GSM），将问题语义与预训练4D重建先验结合，提取与问题相关的几何知识为紧凑几何token，避免无关信息干扰模型。<br>
◆ 实验表明，将DSR-Train与GSM集成到Qwen2.5-VL-7B后，其动态空间推理能力显著增强，同时在通用视频理解基准上保持原有准确率。</p></td></tr>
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
<tr><td>2025.12.08</td><td><a href="https://arxiv.org/pdf/2512.01821">Seeing through Imagination: Learning Scene Geometry via Implicit Spatial World Modeling</a><p>论文针对多模态大模型空间推理能力薄弱、仅靠文本描述调优导致“视觉文盲”的问题，提出MILO隐式空间世界建模范式，通过视觉生成器提供几何感知反馈，将符号推理隐式锚定于感知经验。<br>
◆ MILO模拟人类空间想象力，用视觉生成器为MLLM提供几何感知反馈，弥合文本符号与视觉表征之间的鸿沟。<br>
◆ 提出RePE相对位置编码方案，捕捉相机位姿的相对变换，性能优于绝对坐标系编码。<br>
◆ 构建GeoGen大规模几何感知生成数据集，含约2241个视频和67827个观测-动作-结果三元组，支撑模型训练。<br>
◆ 实验表明该方法在多个基线和基准上显著提升空间推理能力，增强对三维空间的整体理解。</p></td></tr>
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
<tr><td>2025.12.23</td><td><a href="https://arxiv.org/pdf/2512.20557">Learning to Reason in 4D: Dynamic Spatial Understanding for Vision Language Models</a><details><summary>摘要</summary>本文针对视觉语言模型在动态空间推理（DSR）上的不足，提出DSR Suite，从数据集、基准和模型三方面系统提升其能力。<br>
◆ 设计自动化流水线，利用视觉基础模型从真实视频中提取相机位姿、局部点云、物体掩码、朝向和3D轨迹等几何与运动信息，生成DSR-Train训练集和经人工精修的DSR-Bench评测基准。<br>
◆ 数据强调真实视频来源、物体与场景级3D要求、视角变换、多物体交互以及细粒度过程性答案，相比已有工作更贴近真实动态场景。<br>
◆ 提出轻量级几何选择模块（GSM），将问题语义与预训练4D重建先验结合，提取与问题相关的几何知识为紧凑几何token，避免无关信息干扰模型。<br>
◆ 实验表明，将DSR-Train与GSM集成到Qwen2.5-VL-7B后，其动态空间推理能力显著增强，同时在通用视频理解基准上保持原有准确率。</details></td></tr>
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
<tr><td>2025.12.08</td><td><a href="https://arxiv.org/pdf/2512.01821">Seeing through Imagination: Learning Scene Geometry via Implicit Spatial World Modeling</a><details><summary>摘要</summary>论文针对多模态大模型空间推理能力薄弱、仅靠文本描述调优导致“视觉文盲”的问题，提出MILO隐式空间世界建模范式，通过视觉生成器提供几何感知反馈，将符号推理隐式锚定于感知经验。<br>
◆ MILO模拟人类空间想象力，用视觉生成器为MLLM提供几何感知反馈，弥合文本符号与视觉表征之间的鸿沟。<br>
◆ 提出RePE相对位置编码方案，捕捉相机位姿的相对变换，性能优于绝对坐标系编码。<br>
◆ 构建GeoGen大规模几何感知生成数据集，含约2241个视频和67827个观测-动作-结果三元组，支撑模型训练。<br>
◆ 实验表明该方法在多个基线和基准上显著提升空间推理能力，增强对三维空间的整体理解。</details></td></tr>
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

<h2 id="m-2025-11">2025-11 · 2 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 2 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.11.18</td><td><a href="https://arxiv.org/pdf/2511.11239">Beyond Flatlands: Unlocking Spatial Intelligence by Decoupling 3D Reasoning from Numerical Regression</a><p>本文针对现有视觉语言模型因输入阶段几何编码器计算昂贵与2D特征浅层化、输出阶段离散分词器无法生成精确连续数值的双重瓶颈而难以理解真实3D空间智能的问题，提出GEODE架构，通过解耦3D推理与数值生成加以解决。<br>
◆ 方法核心是为主VLM增加两个即插即用模块，实现空间推理与数值回归的分工协作。<br>
◆ 解耦推理模块DRM作为空间协处理器，通过交叉注意力对齐显式3D数据与2D视觉特征，并将空间思维链逻辑蒸馏为可注入的理由令牌。<br>
◆ 直接回归头DRH采用“嵌入即数值”范式，将专用控制令牌路由至轻量MLP，精确连续回归标量与3D边界框。<br>
◆ 两模块协同使1.5B参数模型充当高层语义调度器，在空间推理任务上达到可与7B以上模型媲美的先进性能。</p></td></tr>
<tr><td>2025.11.08</td><td><a href="https://arxiv.org/pdf/2505.01322">FreeInsert: Disentangled Text-Guided Object Insertion in 3D Gaussian Scene without Spatial Priors</a><p>本文针对3D场景文本驱动物体插入依赖2D掩码或3D包围盒等空间先验、难以保证插入物体一致性的问题，提出FreeInsert框架，利用MLLM、LGM和扩散模型将物体生成与空间放置解耦，实现无空间先验的无监督灵活插入。<br>
◆ 提出基于MLLM的解析器，从用户指令中提取物体类型、空间关系和附着区域等结构化语义，同时指导插入物体的3D一致性重建与自由度学习。<br>
◆ 利用MLLM的空间推理能力初始化物体的位姿与尺度，摆脱对人工空间先验的依赖。<br>
◆ 设计分层且具空间感知的细化阶段，融合空间语义与MLLM推断的先验以优化物体放置精度。<br>
◆ 使用插入物体图像提升外观质量，增强插入结果的视觉保真度。<br>
◆ 实验表明该方法在无空间先验条件下实现了语义连贯、空间精确、视觉逼真的3D物体插入，提供了更友好灵活的编辑体验。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.11.18</td><td><a href="https://arxiv.org/pdf/2511.11239">Beyond Flatlands: Unlocking Spatial Intelligence by Decoupling 3D Reasoning from Numerical Regression</a><details><summary>摘要</summary>本文针对现有视觉语言模型因输入阶段几何编码器计算昂贵与2D特征浅层化、输出阶段离散分词器无法生成精确连续数值的双重瓶颈而难以理解真实3D空间智能的问题，提出GEODE架构，通过解耦3D推理与数值生成加以解决。<br>
◆ 方法核心是为主VLM增加两个即插即用模块，实现空间推理与数值回归的分工协作。<br>
◆ 解耦推理模块DRM作为空间协处理器，通过交叉注意力对齐显式3D数据与2D视觉特征，并将空间思维链逻辑蒸馏为可注入的理由令牌。<br>
◆ 直接回归头DRH采用“嵌入即数值”范式，将专用控制令牌路由至轻量MLP，精确连续回归标量与3D边界框。<br>
◆ 两模块协同使1.5B参数模型充当高层语义调度器，在空间推理任务上达到可与7B以上模型媲美的先进性能。</details></td></tr>
<tr><td>2025.11.08</td><td><a href="https://arxiv.org/pdf/2505.01322">FreeInsert: Disentangled Text-Guided Object Insertion in 3D Gaussian Scene without Spatial Priors</a><details><summary>摘要</summary>本文针对3D场景文本驱动物体插入依赖2D掩码或3D包围盒等空间先验、难以保证插入物体一致性的问题，提出FreeInsert框架，利用MLLM、LGM和扩散模型将物体生成与空间放置解耦，实现无空间先验的无监督灵活插入。<br>
◆ 提出基于MLLM的解析器，从用户指令中提取物体类型、空间关系和附着区域等结构化语义，同时指导插入物体的3D一致性重建与自由度学习。<br>
◆ 利用MLLM的空间推理能力初始化物体的位姿与尺度，摆脱对人工空间先验的依赖。<br>
◆ 设计分层且具空间感知的细化阶段，融合空间语义与MLLM推断的先验以优化物体放置精度。<br>
◆ 使用插入物体图像提升外观质量，增强插入结果的视觉保真度。<br>
◆ 实验表明该方法在无空间先验条件下实现了语义连贯、空间精确、视觉逼真的3D物体插入，提供了更友好灵活的编辑体验。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-10">2025-10 · 5 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 5 篇</summary>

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
<tr><td>2025.10.07</td><td><a href="https://arxiv.org/pdf/2510.21746">Avi: Action from Volumetric Inference</a> · <a href="https://avi-3drobot.github.io/">代码</a><p>针对现有VLA模型依赖2D视觉输入与端到端动作策略学习、缺乏3D空间推理能力的问题，本文提出Avi架构，将机器人动作生成重构为基于3D点云与语言场景理解的几何推理任务。<br>
◆ 方法核心：以3D多模态大语言模型为基础，输入3D点云与语言指令，直接生成下一时刻点云，再通过经典几何变换显式计算动作，而非训练动作token。<br>
◆ 不依赖此前动作token的预测，避免不透明策略学习，使高层语言指令与底层执行之间建立可解释的结构化推理链路。<br>
◆ 借助3D表示的空间推理，模型对遮挡、相机位姿变化和视角改变具有鲁棒性，并具备可泛化的行为表现。<br>
◆ 初步实验结果表明，3D视觉语言推理可作为可扩展、鲁棒机器人系统的基础范式。</p></td></tr>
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
<tr><td>2025.10.07</td><td><a href="https://arxiv.org/pdf/2510.21746">Avi: Action from Volumetric Inference</a> · <a href="https://avi-3drobot.github.io/">代码</a><details><summary>摘要</summary>针对现有VLA模型依赖2D视觉输入与端到端动作策略学习、缺乏3D空间推理能力的问题，本文提出Avi架构，将机器人动作生成重构为基于3D点云与语言场景理解的几何推理任务。<br>
◆ 方法核心：以3D多模态大语言模型为基础，输入3D点云与语言指令，直接生成下一时刻点云，再通过经典几何变换显式计算动作，而非训练动作token。<br>
◆ 不依赖此前动作token的预测，避免不透明策略学习，使高层语言指令与底层执行之间建立可解释的结构化推理链路。<br>
◆ 借助3D表示的空间推理，模型对遮挡、相机位姿变化和视角改变具有鲁棒性，并具备可泛化的行为表现。<br>
◆ 初步实验结果表明，3D视觉语言推理可作为可扩展、鲁棒机器人系统的基础范式。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-09">2025-09 · 3 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 3 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.09.14</td><td><a href="https://arxiv.org/pdf/2509.22674">Pathological Truth Bias in Vision-Language Models</a><p>论文针对视觉语言模型在标准基准下难以暴露的系统性可信度缺陷，提出MATS多模态行为审计框架以检测模型是否拒绝视觉上被推翻的陈述，并设计空间一致性分数SCS与错误同意率IAR两项指标。<br>
◆ 方法要点：MATS通过构造视觉与文本相矛盾的空间陈述，量化模型对错误说法的接受倾向，SCS衡量模型判断与视觉证据的一致程度，IAR衡量模型错误同意被视觉反驳陈述的比例。<br>
◆ 主要结果：指令微调的生成式VLM（LLaVA 1.5、QwenVLchat）SCS极低、IAR很高，表现出病理性的真实性偏差；而对比式编码器（CLIP、SigLIP）鲁棒性明显更强。<br>
◆ 因果定位：激活修补将生成式模型的失败位点定位在中后期交叉注意力，对比式模型则定位在池化投影组件，揭示两类架构的失败机制不同。<br>
◆ 修复启示：这些失败位点为具体修复路径提供了依据，表明可通过针对性干预改善生成式VLM对视觉反证陈述的拒绝能力。</p></td></tr>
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
<tr><td>2025.09.14</td><td><a href="https://arxiv.org/pdf/2509.22674">Pathological Truth Bias in Vision-Language Models</a><details><summary>摘要</summary>论文针对视觉语言模型在标准基准下难以暴露的系统性可信度缺陷，提出MATS多模态行为审计框架以检测模型是否拒绝视觉上被推翻的陈述，并设计空间一致性分数SCS与错误同意率IAR两项指标。<br>
◆ 方法要点：MATS通过构造视觉与文本相矛盾的空间陈述，量化模型对错误说法的接受倾向，SCS衡量模型判断与视觉证据的一致程度，IAR衡量模型错误同意被视觉反驳陈述的比例。<br>
◆ 主要结果：指令微调的生成式VLM（LLaVA 1.5、QwenVLchat）SCS极低、IAR很高，表现出病理性的真实性偏差；而对比式编码器（CLIP、SigLIP）鲁棒性明显更强。<br>
◆ 因果定位：激活修补将生成式模型的失败位点定位在中后期交叉注意力，对比式模型则定位在池化投影组件，揭示两类架构的失败机制不同。<br>
◆ 修复启示：这些失败位点为具体修复路径提供了依据，表明可通过针对性干预改善生成式VLM对视觉反证陈述的拒绝能力。</details></td></tr>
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

<h2 id="m-2025-08">2025-08 · 4 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 4 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
<tr><td>2025.08.26</td><td><a href="https://arxiv.org/pdf/2312.09625">Weakly-Supervised 3D Visual Grounding based on Visual Language Alignment</a><p>本文针对3D视觉定位中需大量边界框标注的问题，提出弱监督方法3D-VLA，基于视觉语言对齐实现文本到3D目标的定位。<br>
◆ 利用大规模视觉语言模型对齐文本与2D图像的语义能力，结合2D图像与3D点云的自然对应关系，隐式构建文本与3D点云的对应，训练中无需细粒度框标注。<br>
◆ 推理阶段仅凭学习到的文本-3D对应即可将文本查询定位到3D目标物体，无需2D图像输入。<br>
◆ 是首个引入大规模视觉语言模型以弱监督方式研究3D视觉定位的工作。<br>
◆ 在ReferIt3D和ScanRefer数据集上的大量实验表明，该方法达到与全监督方法相当甚至更优的结果。</p></td></tr>
<tr><td>2025.08.12</td><td><a href="https://arxiv.org/pdf/2508.09061">VLM-3D:End-to-End Vision-Language Models for Open-World 3D Perception</a><p>本文针对自动驾驶开放世界3D感知中未见类别识别难及现有VLM方法多阶段误差传播的问题，提出首个端到端框架VLM-3D，使视觉语言模型直接完成3D几何感知。<br>
◆ 采用LoRA低秩适配，以极低计算开销将VLM高效迁移至驾驶任务。<br>
◆ 设计联合语义-几何损失：早期用token级语义损失保证稳定收敛，后期引入3D IoU损失精化3D框预测。<br>
◆ 在nuScenes数据集上验证，联合损失使感知精度提升12.8%，充分证明方法的有效性与先进性。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
<tr><td>2025.08.26</td><td><a href="https://arxiv.org/pdf/2312.09625">Weakly-Supervised 3D Visual Grounding based on Visual Language Alignment</a><details><summary>摘要</summary>本文针对3D视觉定位中需大量边界框标注的问题，提出弱监督方法3D-VLA，基于视觉语言对齐实现文本到3D目标的定位。<br>
◆ 利用大规模视觉语言模型对齐文本与2D图像的语义能力，结合2D图像与3D点云的自然对应关系，隐式构建文本与3D点云的对应，训练中无需细粒度框标注。<br>
◆ 推理阶段仅凭学习到的文本-3D对应即可将文本查询定位到3D目标物体，无需2D图像输入。<br>
◆ 是首个引入大规模视觉语言模型以弱监督方式研究3D视觉定位的工作。<br>
◆ 在ReferIt3D和ScanRefer数据集上的大量实验表明，该方法达到与全监督方法相当甚至更优的结果。</details></td></tr>
<tr><td>2025.08.12</td><td><a href="https://arxiv.org/pdf/2508.09061">VLM-3D:End-to-End Vision-Language Models for Open-World 3D Perception</a><details><summary>摘要</summary>本文针对自动驾驶开放世界3D感知中未见类别识别难及现有VLM方法多阶段误差传播的问题，提出首个端到端框架VLM-3D，使视觉语言模型直接完成3D几何感知。<br>
◆ 采用LoRA低秩适配，以极低计算开销将VLM高效迁移至驾驶任务。<br>
◆ 设计联合语义-几何损失：早期用token级语义损失保证稳定收敛，后期引入3D IoU损失精化3D框预测。<br>
◆ 在nuScenes数据集上验证，联合损失使感知精度提升12.8%，充分证明方法的有效性与先进性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-07">2025-07 · 3 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 3 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.07.21</td><td><a href="https://arxiv.org/pdf/2507.15428">EgoPrune: Efficient Token Pruning for Egomotion Video Reasoning in Embodied Agent</a><p>本文针对第一人称视角（自运动）视频推理中视觉语言模型计算开销过大的问题，提出免训练的词元剪枝方法EgoPrune，利用自运动视频的时空连续性与运动约束提升推理效率。<br>
◆ 方法包含三个组件：基于EmbodiedR改进的关键帧选择器实现时间高效采样，透视感知冗余过滤（PARF）通过视角变换对齐视觉词元并去除冗余，基于最大边际相关（MMR）的词元选择器联合考虑视觉-文本相关性与帧内多样性。<br>
◆ 在两个自运动视频基准上，EgoPrune在各剪枝比例下均稳定优于现有免训练方法，同时显著降低FLOPs、内存占用与延迟。<br>
◆ 方法为免训练设计，无需额外微调即可适配现有视觉语言模型。<br>
◆ 在配备Jetson Orin NX 16GB边缘设备的具身智能体上完成部署，验证了其真实场景下的高效性与端侧自运动视频推理的适用性。</p></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.13363">Just Add Geometry: Gradient-Free Open-Vocabulary 3D Detection Without Human-in-the-Loop</a> · <a href="https://github.com/atharv0goel/open-world-3D-det">代码</a><p>本文针对3D目标检测受限于狭窄类别体系和昂贵人工标注的问题，提出利用2D视觉语言模型与几何信息实现无需人工标注、无需训练的开放词汇3D检测方法。<br>
◆ 使用2D视觉语言检测器生成文本条件候选框，并用SAM分割后结合相机几何与LiDAR或单目伪深度反投影到3D空间。<br>
◆ 提出基于DBSCAN聚类和旋转卡壳的几何膨胀策略，无需训练即可推断3D边界框。<br>
◆ 构建Pseudo-nuScenes数据集，通过雾增强和仅RGB输入模拟恶劣真实场景。<br>
◆ 实验表明该方法在LiDAR和纯RGB-D等多种设置下均取得有竞争力的定位性能，且保持免训练和开放词汇特性。<br>
◆ 开源代码与资源，凸显2D基础模型在可扩展3D感知中的潜力。</p></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.04509">MVL-Loc: Leveraging Vision-Language Model for Generalizable Multi-Scene Camera Relocalization</a><p>针对传统深度学习相机重定位方法仅限单场景、泛化性与鲁棒性不足的问题，本文提出MVL-Loc，一个利用视觉语言模型预训练世界知识并融合多模态数据的端到端多场景6-DoF相机重定位框架。<br>
◆ 方法上引入视觉语言模型的预训练世界知识，并结合多模态数据，实现室内外多场景的泛化能力。<br>
◆ 创新性地以自然语言作为指导工具，引导多场景学习过程，促进对复杂场景的语义理解并捕捉物体间的空间关系。<br>
◆ 框架为端到端设计，可同时适用于室内和室外环境，突破了传统单场景重定位方法的局限。<br>
◆ 在7Scenes和Cambridge Landmarks数据集上的大量实验表明，MVL-Loc在真实世界多场景相机重定位中具有鲁棒性并达到最先进性能。<br>
◆ 实验结果显示，该方法在位置估计和方向估计两方面的精度均得到提升。</p></td></tr>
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
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.13363">Just Add Geometry: Gradient-Free Open-Vocabulary 3D Detection Without Human-in-the-Loop</a> · <a href="https://github.com/atharv0goel/open-world-3D-det">代码</a><details><summary>摘要</summary>本文针对3D目标检测受限于狭窄类别体系和昂贵人工标注的问题，提出利用2D视觉语言模型与几何信息实现无需人工标注、无需训练的开放词汇3D检测方法。<br>
◆ 使用2D视觉语言检测器生成文本条件候选框，并用SAM分割后结合相机几何与LiDAR或单目伪深度反投影到3D空间。<br>
◆ 提出基于DBSCAN聚类和旋转卡壳的几何膨胀策略，无需训练即可推断3D边界框。<br>
◆ 构建Pseudo-nuScenes数据集，通过雾增强和仅RGB输入模拟恶劣真实场景。<br>
◆ 实验表明该方法在LiDAR和纯RGB-D等多种设置下均取得有竞争力的定位性能，且保持免训练和开放词汇特性。<br>
◆ 开源代码与资源，凸显2D基础模型在可扩展3D感知中的潜力。</details></td></tr>
<tr><td>2025.07.06</td><td><a href="https://arxiv.org/pdf/2507.04509">MVL-Loc: Leveraging Vision-Language Model for Generalizable Multi-Scene Camera Relocalization</a><details><summary>摘要</summary>针对传统深度学习相机重定位方法仅限单场景、泛化性与鲁棒性不足的问题，本文提出MVL-Loc，一个利用视觉语言模型预训练世界知识并融合多模态数据的端到端多场景6-DoF相机重定位框架。<br>
◆ 方法上引入视觉语言模型的预训练世界知识，并结合多模态数据，实现室内外多场景的泛化能力。<br>
◆ 创新性地以自然语言作为指导工具，引导多场景学习过程，促进对复杂场景的语义理解并捕捉物体间的空间关系。<br>
◆ 框架为端到端设计，可同时适用于室内和室外环境，突破了传统单场景重定位方法的局限。<br>
◆ 在7Scenes和Cambridge Landmarks数据集上的大量实验表明，MVL-Loc在真实世界多场景相机重定位中具有鲁棒性并达到最先进性能。<br>
◆ 实验结果显示，该方法在位置估计和方向估计两方面的精度均得到提升。</details></td></tr>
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
<tr><td>2025.05.08</td><td><a href="https://arxiv.org/pdf/2505.04911">SpatialPrompting: Keyframe-driven Zero-Shot Spatial Reasoning with Off-the-Shelf Multimodal Large Language Models</a><p>本文针对现有3D空间推理方法依赖昂贵3D专用微调和点云等专用输入的问题，提出SpatialPrompting框架，利用现成多模态大语言模型的推理能力实现零样本3D空间推理。<br>
◆ 方法核心是关键的帧驱动提示生成策略，无需3D专用输入和微调。<br>
◆ 采用视觉语言相似度、马氏距离、视场角和图像清晰度等指标从图像序列中选取多样且信息丰富的关键帧。<br>
◆ 将关键帧与对应相机位姿数据结合，有效抽象空间关系并推断复杂3D结构。<br>
◆ 在ScanQA和SQA3D等基准数据集上多项指标达到最先进的零样本性能。<br>
◆ 提供了更简单、可扩展的替代方案，建立了利用直观视觉和位置线索进行灵活空间推理的新范式。</p></td></tr>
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
<tr><td>2025.05.08</td><td><a href="https://arxiv.org/pdf/2505.04911">SpatialPrompting: Keyframe-driven Zero-Shot Spatial Reasoning with Off-the-Shelf Multimodal Large Language Models</a><details><summary>摘要</summary>本文针对现有3D空间推理方法依赖昂贵3D专用微调和点云等专用输入的问题，提出SpatialPrompting框架，利用现成多模态大语言模型的推理能力实现零样本3D空间推理。<br>
◆ 方法核心是关键的帧驱动提示生成策略，无需3D专用输入和微调。<br>
◆ 采用视觉语言相似度、马氏距离、视场角和图像清晰度等指标从图像序列中选取多样且信息丰富的关键帧。<br>
◆ 将关键帧与对应相机位姿数据结合，有效抽象空间关系并推断复杂3D结构。<br>
◆ 在ScanQA和SQA3D等基准数据集上多项指标达到最先进的零样本性能。<br>
◆ 提供了更简单、可扩展的替代方案，建立了利用直观视觉和位置线索进行灵活空间推理的新范式。</details></td></tr>
<tr><td>2025.05.06</td><td><a href="https://arxiv.org/pdf/2406.07113">Beyond Bare Queries: Open-Vocabulary Object Grounding with 3D Scene Graph</a> · <a href="https://linukc.github.io/BeyondBareQueries/">代码</a><details><summary>摘要</summary>论文针对现有CLIP式开放词汇方法难以处理含对象关系歧义的复杂查询问题，提出模块化方法BBQ，构建带度量和语义空间边的3D场景图，并以大语言模型作为人机接口进行演绎式场景推理。<br>
◆ 采用鲁棒的DINO驱动关联构建以3D对象为中心的地图，并用结合2D视觉语言模型的先进光线投射算法将对象描述为图节点。<br>
◆ 通过演绎式场景推理算法利用空间关系解析复杂查询，对含多个同类实体的场景尤为有效。<br>
◆ 在Replica和ScanNet上开放词汇3D语义分割达到零样本方法领先水平。<br>
◆ 在Sr3D+、Nr3D和ScanRefer基准上显著优于现有最优方法，实现复杂查询下的对象定位。<br>
◆ 设计选择与软件实现带来显著数据处理速度提升，可在机器人机载计算机上运行，适用于智能机器人应用。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2025-04">2025-04 · 2 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 2 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2025.04.27</td><td><a href="https://arxiv.org/pdf/2504.15280">Seeing from Another Perspective: Evaluating Multi-View Understanding in MLLMs</a> · <a href="https://danielchyeh.github.io/All-Angles-Bench/">代码</a><p>本文针对多模态大模型在多视角几何一致性与跨视角对应上的不足，提出All-Angles Bench基准以系统评估其多视角场景推理能力。<br>
◆ 构建了覆盖90个真实场景、逾2100条人工精标注问答对的多视角基准，包含计数、属性识别、相对距离、相对方向、物体操作和相机位姿估计六类任务。<br>
◆ 任务设计专门考察模型的几何对应能力与跨视角信息一致对齐能力，而非仅高层语义推理。<br>
◆ 对包括Gemini-2.0-Flash、Claude-3.7-Sonnet和GPT-4o在内的27个代表性MLLM进行评测并与人类对比，发现模型与人类水平存在显著差距。<br>
◆ 深入分析表明MLLM在两处尤为薄弱：部分遮挡视角下的跨视角对应，以及粗粒度相机位姿的建立。<br>
◆ 结论指出需引入领域特定改进或模块以增强多视角感知，并公开了基准与项目资源。</p></td></tr>
<tr><td>2025.04.04</td><td><a href="https://arxiv.org/pdf/2412.06613">3D Spatial Understanding in MLLMs: Disambiguation and Evaluation</a><p>本文针对多模态大模型在复杂三维环境中难以精确定位和消歧目标物体的问题，提出简单有效的技术来增强模型的情境物体定位与消歧能力。<br>
◆ 明确界定“情境物体定位与消歧”这一新挑战，其约束比传统三维密集描述更严格，尤其要求保证目标独占性。<br>
◆ 面向协作机器人场景，强调模型需在存在相似干扰物时生成清晰、具空间感知的指令以有效引导人类。<br>
◆ 提出简单而有效的模型增强技术，提升目标物体的定位与消歧能力。<br>
◆ 在传统句子相似度评估指标上达到最先进性能。<br>
◆ 通过三维视觉定位模型验证了模型三维空间理解能力的提升。</p></td></tr>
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
<tr><td>2025.04.04</td><td><a href="https://arxiv.org/pdf/2412.06613">3D Spatial Understanding in MLLMs: Disambiguation and Evaluation</a><details><summary>摘要</summary>本文针对多模态大模型在复杂三维环境中难以精确定位和消歧目标物体的问题，提出简单有效的技术来增强模型的情境物体定位与消歧能力。<br>
◆ 明确界定“情境物体定位与消歧”这一新挑战，其约束比传统三维密集描述更严格，尤其要求保证目标独占性。<br>
◆ 面向协作机器人场景，强调模型需在存在相似干扰物时生成清晰、具空间感知的指令以有效引导人类。<br>
◆ 提出简单而有效的模型增强技术，提升目标物体的定位与消歧能力。<br>
◆ 在传统句子相似度评估指标上达到最先进性能。<br>
◆ 通过三维视觉定位模型验证了模型三维空间理解能力的提升。</details></td></tr>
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

<h2 id="m-2025-02">2025-02 · 1 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 1 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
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
<tr><td>2025.02.13</td><td><a href="https://arxiv.org/pdf/2502.08903">3D-Grounded Vision-Language Framework for Robotic Task Planning: Automated Prompt Synthesis and Supervised Reasoning</a><details><summary>摘要</summary>本文针对多模态大模型缺乏三维场景定位能力、识别精度低且易产生幻觉等问题，提出一种融合2D提示合成模块与小型语言模型监督的3D视觉语言机器人任务规划框架。<br>
◆ 方法核心是通过将2D图像映射到点云实现自动提示合成，使仅基于2D图像和文本训练的VLM无需人工干预即可自主提取精确3D空间信息，显著增强场景理解能力。<br>
◆ 引入小型语言模型对VLM输出进行监督，有效抑制幻觉并确保生成可靠、可执行的机器人控制代码。<br>
◆ 框架无需在新环境中重新训练，提升了成本效率与运行鲁棒性。<br>
◆ 实验表明该方法任务成功率达96.0%，优于其他方法；消融实验显示移除2D提示合成模块或输出监督模块会导致成功率下降67%，验证了两个模块的关键作用。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
