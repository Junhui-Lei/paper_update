# VLM

[← 全部分组](../archive.md) · 共 **20** 篇

<details>
<summary><strong>展开本组摘要</strong> · 20 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16806">When State Becomes an Attack Surface: State-Semantic Injection in LLM-Driven Embodied Agents</a><p>这篇论文揭示了LLM驱动的具身智能体所面临的一种新型安全威胁——状态语义注入攻击。区别于以往针对用户输入的提示注入研究，本文发现智能体所依赖的环境状态信息本身也可被武器化，攻击者能够通过篡改场景描述、物体属性或空间关系等内容来操纵智能体的任务规划与行为决策。该攻击利用了具身智能体在任务执行中必须结合状态信息进行任务接地的内在特性，具有较高的隐蔽性与现实危害性。论文系统性地定义了此类攻击的威胁模型，并分析了其对SayCan、Code as Policies、VoxPoser等多种主流具身智能体架构的影响。该研究为具身智能体领域的安全防御机制设计提供了重要的理论基础与实践指引。<br>
◆ 首次提出&quot;状态语义注入&quot;这一新型攻击范式，将智能体安全研究从用户输入层面拓展到环境状态层面<br>
◆ 系统揭示了状态信息作为攻击面的安全风险，弥补了LLM具身智能体安全研究的空白<br>
◆ 针对多种主流具身智能体架构开展攻击分析与验证，证实了威胁的广泛适用性...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16805">Diagnosing Dense Same-Class Attribute Misbinding in Large Vision-Language Models</a><p>本论文针对大视觉语言模型在密集同类物体场景中将属性错误绑定到错误实例这一隐蔽问题,形式化定义了DSCAM(密集同类属性错绑)失败模式,揭示了传统问答准确率和物体幻觉指标都无法捕捉的盲区。<br>
◆ 提出InstaBind-Lite受控基准,包含524张图像、529组同类实体群、1773个标注实例和9580个确定性问题,通过源实例标注将错误区分为无支持生成、识别失败和跨实例属性转移三类。<br>
◆ 设计了绑定特异性指标,可量化属性转移的频率、邻接性、序数距离和干预效果,使原本模糊的错答变成可溯源的失败类别。<br>
◆ 在5个开源和2个商业API模型上评估,开源模型平均错绑率19.84%,API系统为7.55%,且80%以上可识别转移来源于相邻实例。<br>
◆ 实验表明定位优先和实例优先的干预策略仅对部分模型有效,InstaBind-Lite由此开启了&quot;模型是否真正知道每个属性归属于哪个实例&quot;这一传统基准无法测量的可靠性维度。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16794">Neurosymbolic Embodied Agents</a><p>本文针对语言模型生成的具身规划无法保证可执行性的问题，提出了一种神经符号智能体，将长周期家务任务分解为任务导向的视觉探索与受限符号规划两个阶段。第一阶段通过视觉语言模型和探索框架从第一人称观测与交互中获取目标相关谓词和实例绑定，生成符号化初始状态；第二阶段利用PDDL转移模型约束解码，使生成的动作token必须在可应用动作范围内扩展，并结合蒙特卡洛树搜索和域无关启发式评估可执行的后续规划。实验表明，在VirtualHome和ALFWorld上，4B至27B开源模型均能实现超过90%的成功率，且最小模型大幅超越27B直接视觉策略。<br>
◆ 提出&quot;视觉探索+符号规划&quot;两阶段解耦的神经符号具身智能体框架<br>
◆ 基于PDDL转移模型的约束解码机制，从结构上保证规划结果的环境可执行性<br>
◆ 揭示约束解码与搜索具有互补性，单独使用均解决不到三分之一任务，组合后超过95%<br>
◆ 相比扩展思维大幅减少生成token数，相比直接交互大幅减少模型可见图像数<br>
◆ 残差失败可明确归因于状态获取阶段而非规划生成，无需任何专门训练...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16284">TransAnyText: Translating Arbitrary Text in E-commerce Images via Structured Visual Generation</a><p>TransAnyText针对跨境电商图像翻译中准确性、视觉保真度和可编辑性难以兼得的难题，提出了一种结构化视觉代码框架。该方法将图像文本翻译重新定义为从源图像和目标语言生成可渲染的HTML补丁，将语义生成与像素渲染解耦：由视觉语言模型负责视觉理解、跨语言翻译和结构化代码生成，扩散模型负责背景修复和像素级精修，最后通过确定性渲染合成最终图像。论文还设计了包含监督微调、特权差距加权自蒸馏和带可验证奖励的强化学习的三阶段后训练框架，并发布了多语言数据集TransAnyDataset和基准TransAnyBench。实验表明该方法在翻译质量、视觉一致性和可编辑性方面优于级联管线、开源端到端模型和闭源图像编辑系统。<br>
◆将图像文本翻译重构为从源图像到可渲染HTML代码的生成任务，实现语义生成与像素渲染的解耦<br>
◆提出三阶段后训练框架，包含SFT建立图像到代码映射、PWSD强化风格与布局令牌学习、RLVR优化任务级性能<br>
◆发布多语言电商图像翻译数据集TransAnyDataset与评测基准TransAnyBench<br>
◆提供兼顾翻译准确性、视觉保真和输出可编辑性的统一解决方案...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16263">Seeing Before Answering: Training-Free Visual Layer Profiling for Vision-Language Models</a><p>该研究揭示了LLaVA类视觉语言模型默认使用视觉骨干网络倒数第二层的脆弱性：在2个VLM和7个基准的14个模型-任务对中，13个并非最优，最佳层因任务和骨干网络而异。<br>
◆提出将矩阵熵推广为视觉数据集熵VDE，仅用100个无标注样本即可预测各层性能，无需下游推理。<br>
◆发现投影前VDE能有效追踪逐层准确率，排名最高的层在LLaVA-Video上覆盖了oracle最佳层。<br>
◆揭示投影器虽重塑视觉几何但未抹除性能相关趋势，投影前VDE比投影后信号更强。<br>
◆证明Gromov-Wasserstein距离投影后失效，仅可作视觉-语言对齐诊断而非层选择器。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16188">AdaSprite: Resource-efficient Online Co-Adaptation for V2I Systems Under Large-scale Data Drifts</a><p>AdaSprite针对车路协同(V2I)场景中视觉语言模型面临的分钟到小时级大规模数据漂移问题,提出在边缘服务器上协同适配多个视觉混合专家(V-MoE)骨干网络,既避免云端卸载的延迟与隐私风险,又克服设备端方法的精度损失。<br>
◆ 通过协作式弹性扩展结合多级复用机制,优化专家生命周期,有效减少DRAM碎片化与负载不均。<br>
◆ 利用V-MoE可预测的激活模式实现高效内存I/O复用,缓解内存-计算瓶颈。<br>
◆ 引入双缓冲调度策略,充分利用专家稀疏性,降低异步适配带来的任务切换开销。<br>
该系统探索了边缘资源受限下并发任务数目的性能上界,在弱边缘设备上可支持多达17个并发V2I任务(基线仅6个),SLO达成率提升1.6倍,吞吐量提升2.1倍,并支持用户在精度与并发度之间进行秒级权衡。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16081">SafeGesture: Evaluating Fine-Grained Hand Gesture Understanding in Vision-Language Models through Scenario-Conditioned Safety Interpretation</a><p>本文提出了SafeGesture基准，用于评估视觉语言模型在安全关键场景下对细粒度手部手势的理解能力，包含6种HaGRID手势与8种操作场景的4,800个评估样本，并系统测试了五种代表性VLM。<br>
◆ 提出了SafeGesture基准，将手势识别与场景化安全推理结合，填补了VLM在安全关键操作场景中手势理解评估的空白。<br>
研究发现存在显著的感知-推理脱节现象：GPT-4o手势识别准确率高达98.4%，但安全推理准确率仅为53.3%，Qwen2.5-VL同样存在45个百分点的差距。<br>
◆ 揭示了&quot;感知-推理脱节&quot;现象，指出模型能准确识别手势却难以推理出场景适当的安全行动。<br>
实验发现多数模型几乎不使用不确定性标签，且仅靠场景多数类先验（无视觉输入）即可达到58.3%安全准确率，超过多数被测模型，暴露出严重的标签偏置问题。<br>
◆ 发现标签偏置的隐蔽性，证明高准确率可能掩盖模型依赖场景先验而非真正视觉理解的本质。<br>
进一步分析表明，提供真实手势作为文本仅带来0.4至3.2个百分点的提升，所有模型安全准确率均不超过56.2%，说明核心瓶颈在于场景条件下的安全推理能力，而非手势识别本身。<br>
◆ 明确指出瓶颈定位：场景条件安全推理是主要限制因素，而非视觉感知，为未来研究指明方向。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15962">SEER: Long-Context Reasoning via Selective Visual-Text Compression</a> · <a href="https://github.com/jiaweixu98/SEER">代码</a><p>SEER针对长上下文推理中注意力计算复杂度高的问题，提出一种选择性视觉-文本压缩框架。该方法通过视觉扫描定位查询相关图像，仅在必要时才回溯检索原始文本，从而兼顾视觉压缩的高效与文本推理的精度。<br>
◆ 提出选择性视觉-文本压缩策略，突破现有方法对全部内容统一压缩、牺牲关键信息精度的局限<br>
◆ 在工具交互轨迹上进行监督微调，使模型自适应学习何时调用选择、何时调用检索工具<br>
◆ 设计视觉扫描结合按需文本回溯的两阶段机制，融合视觉范式的高效与文本范式的精确<br>
实验表明，SEER在LongBench基准上达到51.11%的平均准确率，较视觉文本基线Glyph-9B提升2.33点、较Qwen3-8B提升3.49点，同时相对全文本基线保留了平均提示词节省量。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15913">Conjunctive Poisoning in AI Supply-Chain Applications</a> · <a href="https://github.com/N-H-Arif/llm_temp">代码</a><p>这篇论文揭示了AI供应链中一种被忽视的攻击面：提示包装器与配置元数据的联合投毒攻击。研究表明，恶意开发者可将看似无害的包装器与精心构造的元数据配对，在不修改模型权重、训练数据或推理后端的情况下确定性改变模型生成后的行为。<br>
◆ 提出&quot;合取投毒&quot;攻击模型，通过嵌入包装器标记与加密绑定元数据的双重门控机制实现隐蔽激活<br>
◆ 在15个开源与闭源LLM/VLM部署上系统评估该攻击的实际可行性<br>
◆ 证明现有防御措施（包括静态元数据检查、包装器扫描器、PromptShield和SigStore签名）均无法有效应对此类威胁<br>
◆ 设计轻量级中间件防御TIF-BAH，在推理时验证包装器完整性并记录行为证明<br>
研究强调包装器与元数据的交互构成现代AI部署中未受保护的新执行层，暴露出模型权重和提示级防御所无法覆盖的部署时行为风险。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15905">CLARA: Clip-Level Multimodal Alignment with VLM-Derived Rationales for Hateful Video Detection</a><p>该论文聚焦于仇恨视频检测任务,指出仇恨信号通常由语音、音频、视觉等多模态线索的复杂交互产生,且具有短暂、隐式且时序依赖的特点,传统视频级表征难以有效捕捉。针对这一挑战,作者提出了CLARA框架,将视频建模为细粒度片段序列,以更精准地定位时序化的仇恨信号。<br>
◆ 提出基于混合专家的片段编码器,实现多模态线索的自适应对齐,有效融合不同模态信息。<br>
◆ 设计局部-全局片段对比学习目标,联合建模短期线索与长距离时序依赖关系。<br>
◆ 引入由视觉语言模型生成的推理依据,并通过门控Transformer融入高层语义指导,增强模型对隐式仇恨含义的理解。<br>
在三个仇恨视频数据集上的大量实验表明,CLARA consistently超越现有最优方法,消融实验与参数分析进一步验证了各组件的有效性。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15710">Beyond Single Object: Learning 3D Relations with Large Language Models</a><p>该论文针对3D大语言模型（3D-LLMs）目前只能处理单物体或场景描述、难以进行多物体间细粒度比较的核心缺陷，提出了一套完整的解决方案。作者通过构建专门的多物体指令数据集和轻量级交互模型，使3D-LLM具备了几何推理和物体间关系理解能力，并在新设计的应用基准上显著超越现有3D和2D视觉语言模型。<br>
◆ 提出MO3D多物体3D指令数据集，专门要求细粒度的跨物体比较推理，弥补了现有3D-LLM数据在多物体关系建模上的空白。<br>
◆ 设计Multi-3DLLM模型，采用极简的Patch-Interaction Transformer（PIT），能够在保留局部几何细节的同时，显式建模物体间与物体内的交互关系。<br>
◆ 构建Mini-apps应用驱动基准（Shape Mating和Change Captioning），首次从几何理解与实际应用角度评测3D-LLM的多物体推理能力。<br>
◆ 实验证明现有3D-LLM和2D-VLM在多物体比较任务上均表现不佳，缺乏以比较为中心的设计和几何感知能力，而Multi-3DLLM在所有基线上取得领先，并展现出向单物体分类任务的正向迁移能力。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15698">ConceptFormer: Learning Adaptive Latent Concepts for Query-Document Alignment in Visual Document Retrieval</a> · <a href="https://github.com/Neuir/ConceptFormer">代码</a><p>视觉文档检索旨在从包含文本、布局、图表等丰富证据的文档集合中定位查询相关页面，现有方法依赖文本描述或局部视觉区域作为监督信号，难以充分捕捉复杂视觉结构。ConceptFormer提出了一种潜在概念表示学习框架，通过查询条件化的连续潜在概念桥接局部视觉证据与高层语义相关性，无需文本中间表示或原始视觉标注。<br>
◆ 提出基于查询条件化潜在概念的中间表示方法，动态建模查询与文档间的语义对齐，摆脱对文本代理或固定视觉区域的依赖<br>
◆ 训练阶段借助强视觉语言模型自适应确定潜在概念token数量，实现细粒度证据的灵活捕获<br>
◆ 在多个视觉文档检索基准上取得显著提升，平均NDCG@10相对最强视觉检索基线和最强OCR文本检索基线分别提升16.7%和22.1%<br>
◆ 分析表明潜在概念能有效连接局部视觉证据与高层语义，兼顾细粒度文本线索和复杂文档级视觉结构...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15605">AlloEgo-VLM: Disambiguating Allocentric and Egocentric Reference Frames in Vision-Language Models</a><p>本论文针对视觉语言模型在空间语义理解中面临的环境参照框架与自我参照框架歧义问题展开研究，揭示了现有VLM因训练数据不足而对隐含空间方向产生不一致响应的局限性。<br>
◆ 构建了名为AlloEgo-View的新数据集，采用结构化空间表示方法，包含图像、查询与视角特定答案的三元组，并详细标注参考对象、目标对象、方向、参照框架及视角类型。<br>
◆ 提出了AlloEgo-VLM消歧框架，可在查询模糊的情况下有效区分两种参照框架，并通过监督微调便捷集成到现有VLM中。<br>
◆ 将框架部署到基于NVIDIA Isaac Sim的机器人平台，在开放式物体搜索任务中验证了其真实场景下的可行性与实用价值。<br>
实验结果表明当前VLM在处理视角特定查询时存在明显不足，而AlloEgo-VLM展现了强大的参照框架消歧能力，为具身智能中的空间理解提供了新的解决思路。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15580">From Generalist to Specialist: A Context-Fusion Framework for Endoscopic Polyp Reporting with a Frozen VLM</a><p>本文提出了一种上下文融合框架,用于在冻结通用视觉语言模型的前提下实现内镜息肉报告的专科化,无需修改预训练权重即可引入可靠的专家知识。该框架融合两类上下文:由自监督息肉编码器检索的相关图像-报告对作为显式转导上下文,以及可学习的连续专家标记作为跨病例共享的隐式指令上下文。在2056张专家标注的公开内镜图像上的实验表明,该框架在数值、分类和报告生成指标上均显著优于直接冻结推理,在与通用VLM、任务专用预测器及权重适配方法的对比中取得了最强综合表现。该方法仅引入相当于冻结VLM参数量的0.006%的可训练参数,实现了极轻量级的专科适配。此外,当检索到的最相似案例包含正确目标类别时,框架可修正权重适配基线70.5%的错误,验证了显式证据对专科化的关键作用。<br>
◆ 提出上下文融合范式,通过隐式指令上下文与显式转导上下文的协同,在冻结VLM上实现专科化,避免权重修改导致的预训练能力损失<br>
◆ 设计自监督息肉编码器进行图像-报告对检索,提供查询特定的显式证据,实现零权重更新的知识注入<br>
◆ 引入可学习连续专家标记作为跨病例共享的隐式指令,大幅压缩可训练参数量至0.006%<br>
◆ 在统一接口下同时支持定量测量、Paris分类和形态学报告生成,验证了上下文融合作为通用VLM专科化策略的有效性...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15574">Catching Hallucinated Citations in Video-LLM Question Answering: A Self-Verification Pipeline and Verifier Ablation Study</a> · <a href="https://github.com/yogesh-iitj/grounded-video-qa">代码</a><p>本文针对视频问答系统中视觉语言模型常以高置信度生成带时间戳引用却未真正得到帧画面支持的问题，提出了一种检索增强生成加事后逐帧自验证的闭环流程。每个创新点如下：<br>
◆ 揭示了&quot;时间戳幻觉&quot;这一新型欺骗性错误：时间戳让用户感觉引用有依据，但实际上并未校验所述内容是否真实来自所引用帧。<br>
◆ 设计了完整自验证管线：检索增强语言模型先生成带时间戳引用答案，再对每条引用帧独立复核后才呈现给用户。<br>
◆ 通过三项验证设计的消融实验得出关键结论：直接询问视觉模型因迎合性完全失效（0%），盲目重新描述加通用大模型判断不稳定（0%–100%），改用小型自然语言推理模型则稳定捕获79%的伪造引用。<br>
◆ 在Apple Silicon的MLX与Google Colab的CUDA双平台上实现并开源了完整管线与评测工具，兼顾本地与云端部署。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15539">CrossView: Can Vision-Language Models Reason Across Cameras?</a> · <a href="https://utaustin-swarmlab.github.io/CrossView">代码</a><p>这篇论文针对当前视频理解基准测试局限于单摄像头场景的问题，提出了多摄像头视频理解这一全新研究方向。论文指出多摄像头推理并非单摄像头问题的简单扩展，而是面临上下文随视角数量扩展、遮挡处理、视角重要性判断以及跨视角证据融合等根本性挑战。为此，作者构建了CrossView基准，涵盖自动驾驶、安防监控、自我/外部视角视频和机器人四大领域，对多种模型进行了系统评估。实验结果显示，无论专有模型如GPT-5.2还是开源模型如Qwen3-VL，准确率均显著偏低，且开源模型差距明显。论文的核心创新点如下：<br>
◆首次将多摄像头视频推理明确定义为区别于传统单摄像头理解的独立问题，揭示其在上下文管理、遮挡推断和证据融合等方面的根本性差异<br>
◆构建了覆盖自动驾驶、安防监控、自我/外部视角和机器人四大真实场景的多摄像头视频问答基准数据集CrossView<br>
◆通过大规模实验系统揭示了现有视觉语言模型在多摄像头联合推理任务上的严重性能不足<br>
◆证实模型性能与其联合处理多视角信息的能力高度相关，为后续模型设计提供了明确方向<br>
◆开源了完整的代码与数据集，推动多摄像头视频理解领域的进一步研究...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15516">UniFed-VLM: Federated Instruction Tuning for Vision-Language Models with Multiple Heterogeneity</a> · <a href="https://github.com/wangpengyu2004/UniFed-VLM">代码</a><p>本文研究视觉语言模型(VLM)在联邦学习场景下进行指令微调所面临的多维异构性挑战,涵盖任务、模态和模型架构三个层面的异构。现有方法多基于简化假设,难以应对真实场景中复杂的联合异构问题。为此,作者提出了UniFed-VLM统一联邦指令微调框架,该框架包含联邦补偿子空间聚合(FedCSA)和两阶段协作蒸馏(TCoD)两个关键组件。FedCSA通过子空间对齐的参数高效适配器聚合机制,结合动态加权与补偿策略缓解异构性引起的参数冲突;TCoD则借助互蒸馏适配器(MDA)与基于专家混合的蒸馏策略,在异构模型间实现有效知识迁移。在多个基准数据集上的实验表明,该方法在多样化任务中取得了优于现有联邦学习方法的平均性能。<br>
◆ 首次系统研究任务、模态和模型架构联合异构下的VLM联邦指令微调问题<br>
◆ 提出FedCSA方法,通过子空间对齐的动态加权与补偿聚合缓解异构冲突<br>
◆ 设计TCoD两阶段协作蒸馏机制,结合MDA和MoE蒸馏策略实现跨异构模型知识迁移...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15425">NumerosityVLM: A Cognitively Inspired Benchmark for Interpreting Numerosity Representations in Vision-Language Models</a> · <a href="https://github.com/fuy3/NumerosityVLM-Benchmark">代码</a><p>核心贡献：本文针对视觉语言模型(VLMs)在数量感知能力上的不足，提出了认知启发的诊断基准NumerosityVLM，包含10800张合成图像，在六个受控条件下正交操控物体大小、空间排列和数量，并逐步剔除纹理、形状和颜色等因素。<br>
◆创新点一：将数量与相关视觉因素解耦，通过正交实验设计避免传统计数基准中数量与大小、密度等视觉线索的混淆，从而能够精准诊断模型的纯数量感知能力。<br>
◆创新点二：基于认知科学中人类婴儿前语言阶段即具备数量感知这一发现，构建了类人认知启发的评估范式，揭示当前VLMs在类人基础认知能力上的欠缺。<br>
◆创新点三：多因素分析发现模型架构是性能方差的最大解释因素(partial ω²=0.325)，远超视觉条件的影响。<br>
◆创新点四：通过层级探针分析发现，视觉编码器的早期阶段即出现线性可分的数量信号，且模型间性能差异主要源于语言模型组件，为架构改进提供了明确方向。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15410">FloodReasonBench: Benchmarking VLM Reasoning Segmentation for Embodied Flood Response at the Edge</a><p>本文提出FloodReasonBench,首个面向边缘端具身洪水响应的视觉语言模型推理分割基准。研究构建了源于真实场景的洪水专用推理分割数据集FloodResponseSeg,并在轻量视觉编码、分层分割推理与压缩中间表示等条件下对推理分割流水线进行系统刻画。实验基于NVIDIA Jetson AGX Xavier平台,揭示了推理精度、时延、能耗与通信开销之间的权衡关系。关键发现表明,通用预适应设置下精度随分区大幅波动,而洪水适配后跨分区精度范围显著收紧。<br>
◆ 提出FloodReasonBench基准,专门评估VLM推理分割在边缘具身洪水响应中的表现<br>
◆ 构建FloodResponseSeg数据集,源自真实洪水场景,涵盖响应相关标注目标<br>
◆ 首次在轻量视觉编码、分层分割推理、压缩中间表示下系统刻画推理分割流水线<br>
◆ 基于Jetson AGX Xavier实测,提供精度—时延—能耗—通信的端到端权衡分析<br>
◆ 发现洪水适配设计空间比通用预适应具有更紧凑的跨分区精度分布...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15269">Remember Smarter: Visual History Compressor and Hyperbolic Experience Space for Robotic Memory</a><p>针对长时序机器人策略需紧凑访问历史观测与可复用经验、且不扩张VLA上下文的挑战，本文提出即插即用模块Remember Smarter (RS)，包含视觉历史压缩与双曲经验记忆两条互补分支。<br>
◆ 视觉分支利用双向空间Mamba和因果时序Mamba对多视角patch历史进行压缩，并通过残差交叉注意力将压缩记忆暴露给面向动作的隐状态，同时保持VLM视觉token流不变。<br>
◆ 经验分支将成功的最终层VLM状态存储于Poincaré VAE空间进行层次化组织，并以异步方式将检索到的经验转化为测地线提示token，避免阻塞动作推理过程。<br>
该设计有效缓解了长时序任务中的上下文膨胀问题。当RS适配pi0时，在LIBERO-Plus上将总体成功率从53.6%提升至70.6%，并在真实机器人实验中显著增强了记忆保持与经验利用能力。</p></td></tr>
</tbody>
</table>

</details>


<h2 id="m-2026-08">2026-08 · 20 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 20 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16806">When State Becomes an Attack Surface: State-Semantic Injection in LLM-Driven Embodied Agents</a><p>这篇论文揭示了LLM驱动的具身智能体所面临的一种新型安全威胁——状态语义注入攻击。区别于以往针对用户输入的提示注入研究，本文发现智能体所依赖的环境状态信息本身也可被武器化，攻击者能够通过篡改场景描述、物体属性或空间关系等内容来操纵智能体的任务规划与行为决策。该攻击利用了具身智能体在任务执行中必须结合状态信息进行任务接地的内在特性，具有较高的隐蔽性与现实危害性。论文系统性地定义了此类攻击的威胁模型，并分析了其对SayCan、Code as Policies、VoxPoser等多种主流具身智能体架构的影响。该研究为具身智能体领域的安全防御机制设计提供了重要的理论基础与实践指引。<br>
◆ 首次提出&quot;状态语义注入&quot;这一新型攻击范式，将智能体安全研究从用户输入层面拓展到环境状态层面<br>
◆ 系统揭示了状态信息作为攻击面的安全风险，弥补了LLM具身智能体安全研究的空白<br>
◆ 针对多种主流具身智能体架构开展攻击分析与验证，证实了威胁的广泛适用性...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16805">Diagnosing Dense Same-Class Attribute Misbinding in Large Vision-Language Models</a><p>本论文针对大视觉语言模型在密集同类物体场景中将属性错误绑定到错误实例这一隐蔽问题,形式化定义了DSCAM(密集同类属性错绑)失败模式,揭示了传统问答准确率和物体幻觉指标都无法捕捉的盲区。<br>
◆ 提出InstaBind-Lite受控基准,包含524张图像、529组同类实体群、1773个标注实例和9580个确定性问题,通过源实例标注将错误区分为无支持生成、识别失败和跨实例属性转移三类。<br>
◆ 设计了绑定特异性指标,可量化属性转移的频率、邻接性、序数距离和干预效果,使原本模糊的错答变成可溯源的失败类别。<br>
◆ 在5个开源和2个商业API模型上评估,开源模型平均错绑率19.84%,API系统为7.55%,且80%以上可识别转移来源于相邻实例。<br>
◆ 实验表明定位优先和实例优先的干预策略仅对部分模型有效,InstaBind-Lite由此开启了&quot;模型是否真正知道每个属性归属于哪个实例&quot;这一传统基准无法测量的可靠性维度。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16794">Neurosymbolic Embodied Agents</a><p>本文针对语言模型生成的具身规划无法保证可执行性的问题，提出了一种神经符号智能体，将长周期家务任务分解为任务导向的视觉探索与受限符号规划两个阶段。第一阶段通过视觉语言模型和探索框架从第一人称观测与交互中获取目标相关谓词和实例绑定，生成符号化初始状态；第二阶段利用PDDL转移模型约束解码，使生成的动作token必须在可应用动作范围内扩展，并结合蒙特卡洛树搜索和域无关启发式评估可执行的后续规划。实验表明，在VirtualHome和ALFWorld上，4B至27B开源模型均能实现超过90%的成功率，且最小模型大幅超越27B直接视觉策略。<br>
◆ 提出&quot;视觉探索+符号规划&quot;两阶段解耦的神经符号具身智能体框架<br>
◆ 基于PDDL转移模型的约束解码机制，从结构上保证规划结果的环境可执行性<br>
◆ 揭示约束解码与搜索具有互补性，单独使用均解决不到三分之一任务，组合后超过95%<br>
◆ 相比扩展思维大幅减少生成token数，相比直接交互大幅减少模型可见图像数<br>
◆ 残差失败可明确归因于状态获取阶段而非规划生成，无需任何专门训练...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16284">TransAnyText: Translating Arbitrary Text in E-commerce Images via Structured Visual Generation</a><p>TransAnyText针对跨境电商图像翻译中准确性、视觉保真度和可编辑性难以兼得的难题，提出了一种结构化视觉代码框架。该方法将图像文本翻译重新定义为从源图像和目标语言生成可渲染的HTML补丁，将语义生成与像素渲染解耦：由视觉语言模型负责视觉理解、跨语言翻译和结构化代码生成，扩散模型负责背景修复和像素级精修，最后通过确定性渲染合成最终图像。论文还设计了包含监督微调、特权差距加权自蒸馏和带可验证奖励的强化学习的三阶段后训练框架，并发布了多语言数据集TransAnyDataset和基准TransAnyBench。实验表明该方法在翻译质量、视觉一致性和可编辑性方面优于级联管线、开源端到端模型和闭源图像编辑系统。<br>
◆将图像文本翻译重构为从源图像到可渲染HTML代码的生成任务，实现语义生成与像素渲染的解耦<br>
◆提出三阶段后训练框架，包含SFT建立图像到代码映射、PWSD强化风格与布局令牌学习、RLVR优化任务级性能<br>
◆发布多语言电商图像翻译数据集TransAnyDataset与评测基准TransAnyBench<br>
◆提供兼顾翻译准确性、视觉保真和输出可编辑性的统一解决方案...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16263">Seeing Before Answering: Training-Free Visual Layer Profiling for Vision-Language Models</a><p>该研究揭示了LLaVA类视觉语言模型默认使用视觉骨干网络倒数第二层的脆弱性：在2个VLM和7个基准的14个模型-任务对中，13个并非最优，最佳层因任务和骨干网络而异。<br>
◆提出将矩阵熵推广为视觉数据集熵VDE，仅用100个无标注样本即可预测各层性能，无需下游推理。<br>
◆发现投影前VDE能有效追踪逐层准确率，排名最高的层在LLaVA-Video上覆盖了oracle最佳层。<br>
◆揭示投影器虽重塑视觉几何但未抹除性能相关趋势，投影前VDE比投影后信号更强。<br>
◆证明Gromov-Wasserstein距离投影后失效，仅可作视觉-语言对齐诊断而非层选择器。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16188">AdaSprite: Resource-efficient Online Co-Adaptation for V2I Systems Under Large-scale Data Drifts</a><p>AdaSprite针对车路协同(V2I)场景中视觉语言模型面临的分钟到小时级大规模数据漂移问题,提出在边缘服务器上协同适配多个视觉混合专家(V-MoE)骨干网络,既避免云端卸载的延迟与隐私风险,又克服设备端方法的精度损失。<br>
◆ 通过协作式弹性扩展结合多级复用机制,优化专家生命周期,有效减少DRAM碎片化与负载不均。<br>
◆ 利用V-MoE可预测的激活模式实现高效内存I/O复用,缓解内存-计算瓶颈。<br>
◆ 引入双缓冲调度策略,充分利用专家稀疏性,降低异步适配带来的任务切换开销。<br>
该系统探索了边缘资源受限下并发任务数目的性能上界,在弱边缘设备上可支持多达17个并发V2I任务(基线仅6个),SLO达成率提升1.6倍,吞吐量提升2.1倍,并支持用户在精度与并发度之间进行秒级权衡。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16081">SafeGesture: Evaluating Fine-Grained Hand Gesture Understanding in Vision-Language Models through Scenario-Conditioned Safety Interpretation</a><p>本文提出了SafeGesture基准，用于评估视觉语言模型在安全关键场景下对细粒度手部手势的理解能力，包含6种HaGRID手势与8种操作场景的4,800个评估样本，并系统测试了五种代表性VLM。<br>
◆ 提出了SafeGesture基准，将手势识别与场景化安全推理结合，填补了VLM在安全关键操作场景中手势理解评估的空白。<br>
研究发现存在显著的感知-推理脱节现象：GPT-4o手势识别准确率高达98.4%，但安全推理准确率仅为53.3%，Qwen2.5-VL同样存在45个百分点的差距。<br>
◆ 揭示了&quot;感知-推理脱节&quot;现象，指出模型能准确识别手势却难以推理出场景适当的安全行动。<br>
实验发现多数模型几乎不使用不确定性标签，且仅靠场景多数类先验（无视觉输入）即可达到58.3%安全准确率，超过多数被测模型，暴露出严重的标签偏置问题。<br>
◆ 发现标签偏置的隐蔽性，证明高准确率可能掩盖模型依赖场景先验而非真正视觉理解的本质。<br>
进一步分析表明，提供真实手势作为文本仅带来0.4至3.2个百分点的提升，所有模型安全准确率均不超过56.2%，说明核心瓶颈在于场景条件下的安全推理能力，而非手势识别本身。<br>
◆ 明确指出瓶颈定位：场景条件安全推理是主要限制因素，而非视觉感知，为未来研究指明方向。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15962">SEER: Long-Context Reasoning via Selective Visual-Text Compression</a> · <a href="https://github.com/jiaweixu98/SEER">代码</a><p>SEER针对长上下文推理中注意力计算复杂度高的问题，提出一种选择性视觉-文本压缩框架。该方法通过视觉扫描定位查询相关图像，仅在必要时才回溯检索原始文本，从而兼顾视觉压缩的高效与文本推理的精度。<br>
◆ 提出选择性视觉-文本压缩策略，突破现有方法对全部内容统一压缩、牺牲关键信息精度的局限<br>
◆ 在工具交互轨迹上进行监督微调，使模型自适应学习何时调用选择、何时调用检索工具<br>
◆ 设计视觉扫描结合按需文本回溯的两阶段机制，融合视觉范式的高效与文本范式的精确<br>
实验表明，SEER在LongBench基准上达到51.11%的平均准确率，较视觉文本基线Glyph-9B提升2.33点、较Qwen3-8B提升3.49点，同时相对全文本基线保留了平均提示词节省量。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15913">Conjunctive Poisoning in AI Supply-Chain Applications</a> · <a href="https://github.com/N-H-Arif/llm_temp">代码</a><p>这篇论文揭示了AI供应链中一种被忽视的攻击面：提示包装器与配置元数据的联合投毒攻击。研究表明，恶意开发者可将看似无害的包装器与精心构造的元数据配对，在不修改模型权重、训练数据或推理后端的情况下确定性改变模型生成后的行为。<br>
◆ 提出&quot;合取投毒&quot;攻击模型，通过嵌入包装器标记与加密绑定元数据的双重门控机制实现隐蔽激活<br>
◆ 在15个开源与闭源LLM/VLM部署上系统评估该攻击的实际可行性<br>
◆ 证明现有防御措施（包括静态元数据检查、包装器扫描器、PromptShield和SigStore签名）均无法有效应对此类威胁<br>
◆ 设计轻量级中间件防御TIF-BAH，在推理时验证包装器完整性并记录行为证明<br>
研究强调包装器与元数据的交互构成现代AI部署中未受保护的新执行层，暴露出模型权重和提示级防御所无法覆盖的部署时行为风险。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15905">CLARA: Clip-Level Multimodal Alignment with VLM-Derived Rationales for Hateful Video Detection</a><p>该论文聚焦于仇恨视频检测任务,指出仇恨信号通常由语音、音频、视觉等多模态线索的复杂交互产生,且具有短暂、隐式且时序依赖的特点,传统视频级表征难以有效捕捉。针对这一挑战,作者提出了CLARA框架,将视频建模为细粒度片段序列,以更精准地定位时序化的仇恨信号。<br>
◆ 提出基于混合专家的片段编码器,实现多模态线索的自适应对齐,有效融合不同模态信息。<br>
◆ 设计局部-全局片段对比学习目标,联合建模短期线索与长距离时序依赖关系。<br>
◆ 引入由视觉语言模型生成的推理依据,并通过门控Transformer融入高层语义指导,增强模型对隐式仇恨含义的理解。<br>
在三个仇恨视频数据集上的大量实验表明,CLARA consistently超越现有最优方法,消融实验与参数分析进一步验证了各组件的有效性。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15710">Beyond Single Object: Learning 3D Relations with Large Language Models</a><p>该论文针对3D大语言模型（3D-LLMs）目前只能处理单物体或场景描述、难以进行多物体间细粒度比较的核心缺陷，提出了一套完整的解决方案。作者通过构建专门的多物体指令数据集和轻量级交互模型，使3D-LLM具备了几何推理和物体间关系理解能力，并在新设计的应用基准上显著超越现有3D和2D视觉语言模型。<br>
◆ 提出MO3D多物体3D指令数据集，专门要求细粒度的跨物体比较推理，弥补了现有3D-LLM数据在多物体关系建模上的空白。<br>
◆ 设计Multi-3DLLM模型，采用极简的Patch-Interaction Transformer（PIT），能够在保留局部几何细节的同时，显式建模物体间与物体内的交互关系。<br>
◆ 构建Mini-apps应用驱动基准（Shape Mating和Change Captioning），首次从几何理解与实际应用角度评测3D-LLM的多物体推理能力。<br>
◆ 实验证明现有3D-LLM和2D-VLM在多物体比较任务上均表现不佳，缺乏以比较为中心的设计和几何感知能力，而Multi-3DLLM在所有基线上取得领先，并展现出向单物体分类任务的正向迁移能力。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15698">ConceptFormer: Learning Adaptive Latent Concepts for Query-Document Alignment in Visual Document Retrieval</a> · <a href="https://github.com/Neuir/ConceptFormer">代码</a><p>视觉文档检索旨在从包含文本、布局、图表等丰富证据的文档集合中定位查询相关页面，现有方法依赖文本描述或局部视觉区域作为监督信号，难以充分捕捉复杂视觉结构。ConceptFormer提出了一种潜在概念表示学习框架，通过查询条件化的连续潜在概念桥接局部视觉证据与高层语义相关性，无需文本中间表示或原始视觉标注。<br>
◆ 提出基于查询条件化潜在概念的中间表示方法，动态建模查询与文档间的语义对齐，摆脱对文本代理或固定视觉区域的依赖<br>
◆ 训练阶段借助强视觉语言模型自适应确定潜在概念token数量，实现细粒度证据的灵活捕获<br>
◆ 在多个视觉文档检索基准上取得显著提升，平均NDCG@10相对最强视觉检索基线和最强OCR文本检索基线分别提升16.7%和22.1%<br>
◆ 分析表明潜在概念能有效连接局部视觉证据与高层语义，兼顾细粒度文本线索和复杂文档级视觉结构...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15605">AlloEgo-VLM: Disambiguating Allocentric and Egocentric Reference Frames in Vision-Language Models</a><p>本论文针对视觉语言模型在空间语义理解中面临的环境参照框架与自我参照框架歧义问题展开研究，揭示了现有VLM因训练数据不足而对隐含空间方向产生不一致响应的局限性。<br>
◆ 构建了名为AlloEgo-View的新数据集，采用结构化空间表示方法，包含图像、查询与视角特定答案的三元组，并详细标注参考对象、目标对象、方向、参照框架及视角类型。<br>
◆ 提出了AlloEgo-VLM消歧框架，可在查询模糊的情况下有效区分两种参照框架，并通过监督微调便捷集成到现有VLM中。<br>
◆ 将框架部署到基于NVIDIA Isaac Sim的机器人平台，在开放式物体搜索任务中验证了其真实场景下的可行性与实用价值。<br>
实验结果表明当前VLM在处理视角特定查询时存在明显不足，而AlloEgo-VLM展现了强大的参照框架消歧能力，为具身智能中的空间理解提供了新的解决思路。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15580">From Generalist to Specialist: A Context-Fusion Framework for Endoscopic Polyp Reporting with a Frozen VLM</a><p>本文提出了一种上下文融合框架,用于在冻结通用视觉语言模型的前提下实现内镜息肉报告的专科化,无需修改预训练权重即可引入可靠的专家知识。该框架融合两类上下文:由自监督息肉编码器检索的相关图像-报告对作为显式转导上下文,以及可学习的连续专家标记作为跨病例共享的隐式指令上下文。在2056张专家标注的公开内镜图像上的实验表明,该框架在数值、分类和报告生成指标上均显著优于直接冻结推理,在与通用VLM、任务专用预测器及权重适配方法的对比中取得了最强综合表现。该方法仅引入相当于冻结VLM参数量的0.006%的可训练参数,实现了极轻量级的专科适配。此外,当检索到的最相似案例包含正确目标类别时,框架可修正权重适配基线70.5%的错误,验证了显式证据对专科化的关键作用。<br>
◆ 提出上下文融合范式,通过隐式指令上下文与显式转导上下文的协同,在冻结VLM上实现专科化,避免权重修改导致的预训练能力损失<br>
◆ 设计自监督息肉编码器进行图像-报告对检索,提供查询特定的显式证据,实现零权重更新的知识注入<br>
◆ 引入可学习连续专家标记作为跨病例共享的隐式指令,大幅压缩可训练参数量至0.006%<br>
◆ 在统一接口下同时支持定量测量、Paris分类和形态学报告生成,验证了上下文融合作为通用VLM专科化策略的有效性...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15574">Catching Hallucinated Citations in Video-LLM Question Answering: A Self-Verification Pipeline and Verifier Ablation Study</a> · <a href="https://github.com/yogesh-iitj/grounded-video-qa">代码</a><p>本文针对视频问答系统中视觉语言模型常以高置信度生成带时间戳引用却未真正得到帧画面支持的问题，提出了一种检索增强生成加事后逐帧自验证的闭环流程。每个创新点如下：<br>
◆ 揭示了&quot;时间戳幻觉&quot;这一新型欺骗性错误：时间戳让用户感觉引用有依据，但实际上并未校验所述内容是否真实来自所引用帧。<br>
◆ 设计了完整自验证管线：检索增强语言模型先生成带时间戳引用答案，再对每条引用帧独立复核后才呈现给用户。<br>
◆ 通过三项验证设计的消融实验得出关键结论：直接询问视觉模型因迎合性完全失效（0%），盲目重新描述加通用大模型判断不稳定（0%–100%），改用小型自然语言推理模型则稳定捕获79%的伪造引用。<br>
◆ 在Apple Silicon的MLX与Google Colab的CUDA双平台上实现并开源了完整管线与评测工具，兼顾本地与云端部署。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15539">CrossView: Can Vision-Language Models Reason Across Cameras?</a> · <a href="https://utaustin-swarmlab.github.io/CrossView">代码</a><p>这篇论文针对当前视频理解基准测试局限于单摄像头场景的问题，提出了多摄像头视频理解这一全新研究方向。论文指出多摄像头推理并非单摄像头问题的简单扩展，而是面临上下文随视角数量扩展、遮挡处理、视角重要性判断以及跨视角证据融合等根本性挑战。为此，作者构建了CrossView基准，涵盖自动驾驶、安防监控、自我/外部视角视频和机器人四大领域，对多种模型进行了系统评估。实验结果显示，无论专有模型如GPT-5.2还是开源模型如Qwen3-VL，准确率均显著偏低，且开源模型差距明显。论文的核心创新点如下：<br>
◆首次将多摄像头视频推理明确定义为区别于传统单摄像头理解的独立问题，揭示其在上下文管理、遮挡推断和证据融合等方面的根本性差异<br>
◆构建了覆盖自动驾驶、安防监控、自我/外部视角和机器人四大真实场景的多摄像头视频问答基准数据集CrossView<br>
◆通过大规模实验系统揭示了现有视觉语言模型在多摄像头联合推理任务上的严重性能不足<br>
◆证实模型性能与其联合处理多视角信息的能力高度相关，为后续模型设计提供了明确方向<br>
◆开源了完整的代码与数据集，推动多摄像头视频理解领域的进一步研究...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15516">UniFed-VLM: Federated Instruction Tuning for Vision-Language Models with Multiple Heterogeneity</a> · <a href="https://github.com/wangpengyu2004/UniFed-VLM">代码</a><p>本文研究视觉语言模型(VLM)在联邦学习场景下进行指令微调所面临的多维异构性挑战,涵盖任务、模态和模型架构三个层面的异构。现有方法多基于简化假设,难以应对真实场景中复杂的联合异构问题。为此,作者提出了UniFed-VLM统一联邦指令微调框架,该框架包含联邦补偿子空间聚合(FedCSA)和两阶段协作蒸馏(TCoD)两个关键组件。FedCSA通过子空间对齐的参数高效适配器聚合机制,结合动态加权与补偿策略缓解异构性引起的参数冲突;TCoD则借助互蒸馏适配器(MDA)与基于专家混合的蒸馏策略,在异构模型间实现有效知识迁移。在多个基准数据集上的实验表明,该方法在多样化任务中取得了优于现有联邦学习方法的平均性能。<br>
◆ 首次系统研究任务、模态和模型架构联合异构下的VLM联邦指令微调问题<br>
◆ 提出FedCSA方法,通过子空间对齐的动态加权与补偿聚合缓解异构冲突<br>
◆ 设计TCoD两阶段协作蒸馏机制,结合MDA和MoE蒸馏策略实现跨异构模型知识迁移...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15425">NumerosityVLM: A Cognitively Inspired Benchmark for Interpreting Numerosity Representations in Vision-Language Models</a> · <a href="https://github.com/fuy3/NumerosityVLM-Benchmark">代码</a><p>核心贡献：本文针对视觉语言模型(VLMs)在数量感知能力上的不足，提出了认知启发的诊断基准NumerosityVLM，包含10800张合成图像，在六个受控条件下正交操控物体大小、空间排列和数量，并逐步剔除纹理、形状和颜色等因素。<br>
◆创新点一：将数量与相关视觉因素解耦，通过正交实验设计避免传统计数基准中数量与大小、密度等视觉线索的混淆，从而能够精准诊断模型的纯数量感知能力。<br>
◆创新点二：基于认知科学中人类婴儿前语言阶段即具备数量感知这一发现，构建了类人认知启发的评估范式，揭示当前VLMs在类人基础认知能力上的欠缺。<br>
◆创新点三：多因素分析发现模型架构是性能方差的最大解释因素(partial ω²=0.325)，远超视觉条件的影响。<br>
◆创新点四：通过层级探针分析发现，视觉编码器的早期阶段即出现线性可分的数量信号，且模型间性能差异主要源于语言模型组件，为架构改进提供了明确方向。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15410">FloodReasonBench: Benchmarking VLM Reasoning Segmentation for Embodied Flood Response at the Edge</a><p>本文提出FloodReasonBench,首个面向边缘端具身洪水响应的视觉语言模型推理分割基准。研究构建了源于真实场景的洪水专用推理分割数据集FloodResponseSeg,并在轻量视觉编码、分层分割推理与压缩中间表示等条件下对推理分割流水线进行系统刻画。实验基于NVIDIA Jetson AGX Xavier平台,揭示了推理精度、时延、能耗与通信开销之间的权衡关系。关键发现表明,通用预适应设置下精度随分区大幅波动,而洪水适配后跨分区精度范围显著收紧。<br>
◆ 提出FloodReasonBench基准,专门评估VLM推理分割在边缘具身洪水响应中的表现<br>
◆ 构建FloodResponseSeg数据集,源自真实洪水场景,涵盖响应相关标注目标<br>
◆ 首次在轻量视觉编码、分层分割推理、压缩中间表示下系统刻画推理分割流水线<br>
◆ 基于Jetson AGX Xavier实测,提供精度—时延—能耗—通信的端到端权衡分析<br>
◆ 发现洪水适配设计空间比通用预适应具有更紧凑的跨分区精度分布...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15269">Remember Smarter: Visual History Compressor and Hyperbolic Experience Space for Robotic Memory</a><p>针对长时序机器人策略需紧凑访问历史观测与可复用经验、且不扩张VLA上下文的挑战，本文提出即插即用模块Remember Smarter (RS)，包含视觉历史压缩与双曲经验记忆两条互补分支。<br>
◆ 视觉分支利用双向空间Mamba和因果时序Mamba对多视角patch历史进行压缩，并通过残差交叉注意力将压缩记忆暴露给面向动作的隐状态，同时保持VLM视觉token流不变。<br>
◆ 经验分支将成功的最终层VLM状态存储于Poincaré VAE空间进行层次化组织，并以异步方式将检索到的经验转化为测地线提示token，避免阻塞动作推理过程。<br>
该设计有效缓解了长时序任务中的上下文膨胀问题。当RS适配pi0时，在LIBERO-Plus上将总体成功率从53.6%提升至70.6%，并在真实机器人实验中显著增强了记忆保持与经验利用能力。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16806">When State Becomes an Attack Surface: State-Semantic Injection in LLM-Driven Embodied Agents</a><details><summary>摘要</summary>这篇论文揭示了LLM驱动的具身智能体所面临的一种新型安全威胁——状态语义注入攻击。区别于以往针对用户输入的提示注入研究，本文发现智能体所依赖的环境状态信息本身也可被武器化，攻击者能够通过篡改场景描述、物体属性或空间关系等内容来操纵智能体的任务规划与行为决策。该攻击利用了具身智能体在任务执行中必须结合状态信息进行任务接地的内在特性，具有较高的隐蔽性与现实危害性。论文系统性地定义了此类攻击的威胁模型，并分析了其对SayCan、Code as Policies、VoxPoser等多种主流具身智能体架构的影响。该研究为具身智能体领域的安全防御机制设计提供了重要的理论基础与实践指引。<br>
◆ 首次提出&quot;状态语义注入&quot;这一新型攻击范式，将智能体安全研究从用户输入层面拓展到环境状态层面<br>
◆ 系统揭示了状态信息作为攻击面的安全风险，弥补了LLM具身智能体安全研究的空白<br>
◆ 针对多种主流具身智能体架构开展攻击分析与验证，证实了威胁的广泛适用性...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16805">Diagnosing Dense Same-Class Attribute Misbinding in Large Vision-Language Models</a><details><summary>摘要</summary>本论文针对大视觉语言模型在密集同类物体场景中将属性错误绑定到错误实例这一隐蔽问题,形式化定义了DSCAM(密集同类属性错绑)失败模式,揭示了传统问答准确率和物体幻觉指标都无法捕捉的盲区。<br>
◆ 提出InstaBind-Lite受控基准,包含524张图像、529组同类实体群、1773个标注实例和9580个确定性问题,通过源实例标注将错误区分为无支持生成、识别失败和跨实例属性转移三类。<br>
◆ 设计了绑定特异性指标,可量化属性转移的频率、邻接性、序数距离和干预效果,使原本模糊的错答变成可溯源的失败类别。<br>
◆ 在5个开源和2个商业API模型上评估,开源模型平均错绑率19.84%,API系统为7.55%,且80%以上可识别转移来源于相邻实例。<br>
◆ 实验表明定位优先和实例优先的干预策略仅对部分模型有效,InstaBind-Lite由此开启了&quot;模型是否真正知道每个属性归属于哪个实例&quot;这一传统基准无法测量的可靠性维度。</details></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16794">Neurosymbolic Embodied Agents</a><details><summary>摘要</summary>本文针对语言模型生成的具身规划无法保证可执行性的问题，提出了一种神经符号智能体，将长周期家务任务分解为任务导向的视觉探索与受限符号规划两个阶段。第一阶段通过视觉语言模型和探索框架从第一人称观测与交互中获取目标相关谓词和实例绑定，生成符号化初始状态；第二阶段利用PDDL转移模型约束解码，使生成的动作token必须在可应用动作范围内扩展，并结合蒙特卡洛树搜索和域无关启发式评估可执行的后续规划。实验表明，在VirtualHome和ALFWorld上，4B至27B开源模型均能实现超过90%的成功率，且最小模型大幅超越27B直接视觉策略。<br>
◆ 提出&quot;视觉探索+符号规划&quot;两阶段解耦的神经符号具身智能体框架<br>
◆ 基于PDDL转移模型的约束解码机制，从结构上保证规划结果的环境可执行性<br>
◆ 揭示约束解码与搜索具有互补性，单独使用均解决不到三分之一任务，组合后超过95%<br>
◆ 相比扩展思维大幅减少生成token数，相比直接交互大幅减少模型可见图像数<br>
◆ 残差失败可明确归因于状态获取阶段而非规划生成，无需任何专门训练...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16284">TransAnyText: Translating Arbitrary Text in E-commerce Images via Structured Visual Generation</a><details><summary>摘要</summary>TransAnyText针对跨境电商图像翻译中准确性、视觉保真度和可编辑性难以兼得的难题，提出了一种结构化视觉代码框架。该方法将图像文本翻译重新定义为从源图像和目标语言生成可渲染的HTML补丁，将语义生成与像素渲染解耦：由视觉语言模型负责视觉理解、跨语言翻译和结构化代码生成，扩散模型负责背景修复和像素级精修，最后通过确定性渲染合成最终图像。论文还设计了包含监督微调、特权差距加权自蒸馏和带可验证奖励的强化学习的三阶段后训练框架，并发布了多语言数据集TransAnyDataset和基准TransAnyBench。实验表明该方法在翻译质量、视觉一致性和可编辑性方面优于级联管线、开源端到端模型和闭源图像编辑系统。<br>
◆将图像文本翻译重构为从源图像到可渲染HTML代码的生成任务，实现语义生成与像素渲染的解耦<br>
◆提出三阶段后训练框架，包含SFT建立图像到代码映射、PWSD强化风格与布局令牌学习、RLVR优化任务级性能<br>
◆发布多语言电商图像翻译数据集TransAnyDataset与评测基准TransAnyBench<br>
◆提供兼顾翻译准确性、视觉保真和输出可编辑性的统一解决方案...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16263">Seeing Before Answering: Training-Free Visual Layer Profiling for Vision-Language Models</a><details><summary>摘要</summary>该研究揭示了LLaVA类视觉语言模型默认使用视觉骨干网络倒数第二层的脆弱性：在2个VLM和7个基准的14个模型-任务对中，13个并非最优，最佳层因任务和骨干网络而异。<br>
◆提出将矩阵熵推广为视觉数据集熵VDE，仅用100个无标注样本即可预测各层性能，无需下游推理。<br>
◆发现投影前VDE能有效追踪逐层准确率，排名最高的层在LLaVA-Video上覆盖了oracle最佳层。<br>
◆揭示投影器虽重塑视觉几何但未抹除性能相关趋势，投影前VDE比投影后信号更强。<br>
◆证明Gromov-Wasserstein距离投影后失效，仅可作视觉-语言对齐诊断而非层选择器。</details></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16188">AdaSprite: Resource-efficient Online Co-Adaptation for V2I Systems Under Large-scale Data Drifts</a><details><summary>摘要</summary>AdaSprite针对车路协同(V2I)场景中视觉语言模型面临的分钟到小时级大规模数据漂移问题,提出在边缘服务器上协同适配多个视觉混合专家(V-MoE)骨干网络,既避免云端卸载的延迟与隐私风险,又克服设备端方法的精度损失。<br>
◆ 通过协作式弹性扩展结合多级复用机制,优化专家生命周期,有效减少DRAM碎片化与负载不均。<br>
◆ 利用V-MoE可预测的激活模式实现高效内存I/O复用,缓解内存-计算瓶颈。<br>
◆ 引入双缓冲调度策略,充分利用专家稀疏性,降低异步适配带来的任务切换开销。<br>
该系统探索了边缘资源受限下并发任务数目的性能上界,在弱边缘设备上可支持多达17个并发V2I任务(基线仅6个),SLO达成率提升1.6倍,吞吐量提升2.1倍,并支持用户在精度与并发度之间进行秒级权衡。</details></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16081">SafeGesture: Evaluating Fine-Grained Hand Gesture Understanding in Vision-Language Models through Scenario-Conditioned Safety Interpretation</a><details><summary>摘要</summary>本文提出了SafeGesture基准，用于评估视觉语言模型在安全关键场景下对细粒度手部手势的理解能力，包含6种HaGRID手势与8种操作场景的4,800个评估样本，并系统测试了五种代表性VLM。<br>
◆ 提出了SafeGesture基准，将手势识别与场景化安全推理结合，填补了VLM在安全关键操作场景中手势理解评估的空白。<br>
研究发现存在显著的感知-推理脱节现象：GPT-4o手势识别准确率高达98.4%，但安全推理准确率仅为53.3%，Qwen2.5-VL同样存在45个百分点的差距。<br>
◆ 揭示了&quot;感知-推理脱节&quot;现象，指出模型能准确识别手势却难以推理出场景适当的安全行动。<br>
实验发现多数模型几乎不使用不确定性标签，且仅靠场景多数类先验（无视觉输入）即可达到58.3%安全准确率，超过多数被测模型，暴露出严重的标签偏置问题。<br>
◆ 发现标签偏置的隐蔽性，证明高准确率可能掩盖模型依赖场景先验而非真正视觉理解的本质。<br>
进一步分析表明，提供真实手势作为文本仅带来0.4至3.2个百分点的提升，所有模型安全准确率均不超过56.2%，说明核心瓶颈在于场景条件下的安全推理能力，而非手势识别本身。<br>
◆ 明确指出瓶颈定位：场景条件安全推理是主要限制因素，而非视觉感知，为未来研究指明方向。</details></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15962">SEER: Long-Context Reasoning via Selective Visual-Text Compression</a> · <a href="https://github.com/jiaweixu98/SEER">代码</a><details><summary>摘要</summary>SEER针对长上下文推理中注意力计算复杂度高的问题，提出一种选择性视觉-文本压缩框架。该方法通过视觉扫描定位查询相关图像，仅在必要时才回溯检索原始文本，从而兼顾视觉压缩的高效与文本推理的精度。<br>
◆ 提出选择性视觉-文本压缩策略，突破现有方法对全部内容统一压缩、牺牲关键信息精度的局限<br>
◆ 在工具交互轨迹上进行监督微调，使模型自适应学习何时调用选择、何时调用检索工具<br>
◆ 设计视觉扫描结合按需文本回溯的两阶段机制，融合视觉范式的高效与文本范式的精确<br>
实验表明，SEER在LongBench基准上达到51.11%的平均准确率，较视觉文本基线Glyph-9B提升2.33点、较Qwen3-8B提升3.49点，同时相对全文本基线保留了平均提示词节省量。</details></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15913">Conjunctive Poisoning in AI Supply-Chain Applications</a> · <a href="https://github.com/N-H-Arif/llm_temp">代码</a><details><summary>摘要</summary>这篇论文揭示了AI供应链中一种被忽视的攻击面：提示包装器与配置元数据的联合投毒攻击。研究表明，恶意开发者可将看似无害的包装器与精心构造的元数据配对，在不修改模型权重、训练数据或推理后端的情况下确定性改变模型生成后的行为。<br>
◆ 提出&quot;合取投毒&quot;攻击模型，通过嵌入包装器标记与加密绑定元数据的双重门控机制实现隐蔽激活<br>
◆ 在15个开源与闭源LLM/VLM部署上系统评估该攻击的实际可行性<br>
◆ 证明现有防御措施（包括静态元数据检查、包装器扫描器、PromptShield和SigStore签名）均无法有效应对此类威胁<br>
◆ 设计轻量级中间件防御TIF-BAH，在推理时验证包装器完整性并记录行为证明<br>
研究强调包装器与元数据的交互构成现代AI部署中未受保护的新执行层，暴露出模型权重和提示级防御所无法覆盖的部署时行为风险。</details></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15905">CLARA: Clip-Level Multimodal Alignment with VLM-Derived Rationales for Hateful Video Detection</a><details><summary>摘要</summary>该论文聚焦于仇恨视频检测任务,指出仇恨信号通常由语音、音频、视觉等多模态线索的复杂交互产生,且具有短暂、隐式且时序依赖的特点,传统视频级表征难以有效捕捉。针对这一挑战,作者提出了CLARA框架,将视频建模为细粒度片段序列,以更精准地定位时序化的仇恨信号。<br>
◆ 提出基于混合专家的片段编码器,实现多模态线索的自适应对齐,有效融合不同模态信息。<br>
◆ 设计局部-全局片段对比学习目标,联合建模短期线索与长距离时序依赖关系。<br>
◆ 引入由视觉语言模型生成的推理依据,并通过门控Transformer融入高层语义指导,增强模型对隐式仇恨含义的理解。<br>
在三个仇恨视频数据集上的大量实验表明,CLARA consistently超越现有最优方法,消融实验与参数分析进一步验证了各组件的有效性。</details></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15710">Beyond Single Object: Learning 3D Relations with Large Language Models</a><details><summary>摘要</summary>该论文针对3D大语言模型（3D-LLMs）目前只能处理单物体或场景描述、难以进行多物体间细粒度比较的核心缺陷，提出了一套完整的解决方案。作者通过构建专门的多物体指令数据集和轻量级交互模型，使3D-LLM具备了几何推理和物体间关系理解能力，并在新设计的应用基准上显著超越现有3D和2D视觉语言模型。<br>
◆ 提出MO3D多物体3D指令数据集，专门要求细粒度的跨物体比较推理，弥补了现有3D-LLM数据在多物体关系建模上的空白。<br>
◆ 设计Multi-3DLLM模型，采用极简的Patch-Interaction Transformer（PIT），能够在保留局部几何细节的同时，显式建模物体间与物体内的交互关系。<br>
◆ 构建Mini-apps应用驱动基准（Shape Mating和Change Captioning），首次从几何理解与实际应用角度评测3D-LLM的多物体推理能力。<br>
◆ 实验证明现有3D-LLM和2D-VLM在多物体比较任务上均表现不佳，缺乏以比较为中心的设计和几何感知能力，而Multi-3DLLM在所有基线上取得领先，并展现出向单物体分类任务的正向迁移能力。</details></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15698">ConceptFormer: Learning Adaptive Latent Concepts for Query-Document Alignment in Visual Document Retrieval</a> · <a href="https://github.com/Neuir/ConceptFormer">代码</a><details><summary>摘要</summary>视觉文档检索旨在从包含文本、布局、图表等丰富证据的文档集合中定位查询相关页面，现有方法依赖文本描述或局部视觉区域作为监督信号，难以充分捕捉复杂视觉结构。ConceptFormer提出了一种潜在概念表示学习框架，通过查询条件化的连续潜在概念桥接局部视觉证据与高层语义相关性，无需文本中间表示或原始视觉标注。<br>
◆ 提出基于查询条件化潜在概念的中间表示方法，动态建模查询与文档间的语义对齐，摆脱对文本代理或固定视觉区域的依赖<br>
◆ 训练阶段借助强视觉语言模型自适应确定潜在概念token数量，实现细粒度证据的灵活捕获<br>
◆ 在多个视觉文档检索基准上取得显著提升，平均NDCG@10相对最强视觉检索基线和最强OCR文本检索基线分别提升16.7%和22.1%<br>
◆ 分析表明潜在概念能有效连接局部视觉证据与高层语义，兼顾细粒度文本线索和复杂文档级视觉结构...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15605">AlloEgo-VLM: Disambiguating Allocentric and Egocentric Reference Frames in Vision-Language Models</a><details><summary>摘要</summary>本论文针对视觉语言模型在空间语义理解中面临的环境参照框架与自我参照框架歧义问题展开研究，揭示了现有VLM因训练数据不足而对隐含空间方向产生不一致响应的局限性。<br>
◆ 构建了名为AlloEgo-View的新数据集，采用结构化空间表示方法，包含图像、查询与视角特定答案的三元组，并详细标注参考对象、目标对象、方向、参照框架及视角类型。<br>
◆ 提出了AlloEgo-VLM消歧框架，可在查询模糊的情况下有效区分两种参照框架，并通过监督微调便捷集成到现有VLM中。<br>
◆ 将框架部署到基于NVIDIA Isaac Sim的机器人平台，在开放式物体搜索任务中验证了其真实场景下的可行性与实用价值。<br>
实验结果表明当前VLM在处理视角特定查询时存在明显不足，而AlloEgo-VLM展现了强大的参照框架消歧能力，为具身智能中的空间理解提供了新的解决思路。</details></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15580">From Generalist to Specialist: A Context-Fusion Framework for Endoscopic Polyp Reporting with a Frozen VLM</a><details><summary>摘要</summary>本文提出了一种上下文融合框架,用于在冻结通用视觉语言模型的前提下实现内镜息肉报告的专科化,无需修改预训练权重即可引入可靠的专家知识。该框架融合两类上下文:由自监督息肉编码器检索的相关图像-报告对作为显式转导上下文,以及可学习的连续专家标记作为跨病例共享的隐式指令上下文。在2056张专家标注的公开内镜图像上的实验表明,该框架在数值、分类和报告生成指标上均显著优于直接冻结推理,在与通用VLM、任务专用预测器及权重适配方法的对比中取得了最强综合表现。该方法仅引入相当于冻结VLM参数量的0.006%的可训练参数,实现了极轻量级的专科适配。此外,当检索到的最相似案例包含正确目标类别时,框架可修正权重适配基线70.5%的错误,验证了显式证据对专科化的关键作用。<br>
◆ 提出上下文融合范式,通过隐式指令上下文与显式转导上下文的协同,在冻结VLM上实现专科化,避免权重修改导致的预训练能力损失<br>
◆ 设计自监督息肉编码器进行图像-报告对检索,提供查询特定的显式证据,实现零权重更新的知识注入<br>
◆ 引入可学习连续专家标记作为跨病例共享的隐式指令,大幅压缩可训练参数量至0.006%<br>
◆ 在统一接口下同时支持定量测量、Paris分类和形态学报告生成,验证了上下文融合作为通用VLM专科化策略的有效性...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15574">Catching Hallucinated Citations in Video-LLM Question Answering: A Self-Verification Pipeline and Verifier Ablation Study</a> · <a href="https://github.com/yogesh-iitj/grounded-video-qa">代码</a><details><summary>摘要</summary>本文针对视频问答系统中视觉语言模型常以高置信度生成带时间戳引用却未真正得到帧画面支持的问题，提出了一种检索增强生成加事后逐帧自验证的闭环流程。每个创新点如下：<br>
◆ 揭示了&quot;时间戳幻觉&quot;这一新型欺骗性错误：时间戳让用户感觉引用有依据，但实际上并未校验所述内容是否真实来自所引用帧。<br>
◆ 设计了完整自验证管线：检索增强语言模型先生成带时间戳引用答案，再对每条引用帧独立复核后才呈现给用户。<br>
◆ 通过三项验证设计的消融实验得出关键结论：直接询问视觉模型因迎合性完全失效（0%），盲目重新描述加通用大模型判断不稳定（0%–100%），改用小型自然语言推理模型则稳定捕获79%的伪造引用。<br>
◆ 在Apple Silicon的MLX与Google Colab的CUDA双平台上实现并开源了完整管线与评测工具，兼顾本地与云端部署。</details></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15539">CrossView: Can Vision-Language Models Reason Across Cameras?</a> · <a href="https://utaustin-swarmlab.github.io/CrossView">代码</a><details><summary>摘要</summary>这篇论文针对当前视频理解基准测试局限于单摄像头场景的问题，提出了多摄像头视频理解这一全新研究方向。论文指出多摄像头推理并非单摄像头问题的简单扩展，而是面临上下文随视角数量扩展、遮挡处理、视角重要性判断以及跨视角证据融合等根本性挑战。为此，作者构建了CrossView基准，涵盖自动驾驶、安防监控、自我/外部视角视频和机器人四大领域，对多种模型进行了系统评估。实验结果显示，无论专有模型如GPT-5.2还是开源模型如Qwen3-VL，准确率均显著偏低，且开源模型差距明显。论文的核心创新点如下：<br>
◆首次将多摄像头视频推理明确定义为区别于传统单摄像头理解的独立问题，揭示其在上下文管理、遮挡推断和证据融合等方面的根本性差异<br>
◆构建了覆盖自动驾驶、安防监控、自我/外部视角和机器人四大真实场景的多摄像头视频问答基准数据集CrossView<br>
◆通过大规模实验系统揭示了现有视觉语言模型在多摄像头联合推理任务上的严重性能不足<br>
◆证实模型性能与其联合处理多视角信息的能力高度相关，为后续模型设计提供了明确方向<br>
◆开源了完整的代码与数据集，推动多摄像头视频理解领域的进一步研究...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15516">UniFed-VLM: Federated Instruction Tuning for Vision-Language Models with Multiple Heterogeneity</a> · <a href="https://github.com/wangpengyu2004/UniFed-VLM">代码</a><details><summary>摘要</summary>本文研究视觉语言模型(VLM)在联邦学习场景下进行指令微调所面临的多维异构性挑战,涵盖任务、模态和模型架构三个层面的异构。现有方法多基于简化假设,难以应对真实场景中复杂的联合异构问题。为此,作者提出了UniFed-VLM统一联邦指令微调框架,该框架包含联邦补偿子空间聚合(FedCSA)和两阶段协作蒸馏(TCoD)两个关键组件。FedCSA通过子空间对齐的参数高效适配器聚合机制,结合动态加权与补偿策略缓解异构性引起的参数冲突;TCoD则借助互蒸馏适配器(MDA)与基于专家混合的蒸馏策略,在异构模型间实现有效知识迁移。在多个基准数据集上的实验表明,该方法在多样化任务中取得了优于现有联邦学习方法的平均性能。<br>
◆ 首次系统研究任务、模态和模型架构联合异构下的VLM联邦指令微调问题<br>
◆ 提出FedCSA方法,通过子空间对齐的动态加权与补偿聚合缓解异构冲突<br>
◆ 设计TCoD两阶段协作蒸馏机制,结合MDA和MoE蒸馏策略实现跨异构模型知识迁移...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15425">NumerosityVLM: A Cognitively Inspired Benchmark for Interpreting Numerosity Representations in Vision-Language Models</a> · <a href="https://github.com/fuy3/NumerosityVLM-Benchmark">代码</a><details><summary>摘要</summary>核心贡献：本文针对视觉语言模型(VLMs)在数量感知能力上的不足，提出了认知启发的诊断基准NumerosityVLM，包含10800张合成图像，在六个受控条件下正交操控物体大小、空间排列和数量，并逐步剔除纹理、形状和颜色等因素。<br>
◆创新点一：将数量与相关视觉因素解耦，通过正交实验设计避免传统计数基准中数量与大小、密度等视觉线索的混淆，从而能够精准诊断模型的纯数量感知能力。<br>
◆创新点二：基于认知科学中人类婴儿前语言阶段即具备数量感知这一发现，构建了类人认知启发的评估范式，揭示当前VLMs在类人基础认知能力上的欠缺。<br>
◆创新点三：多因素分析发现模型架构是性能方差的最大解释因素(partial ω²=0.325)，远超视觉条件的影响。<br>
◆创新点四：通过层级探针分析发现，视觉编码器的早期阶段即出现线性可分的数量信号，且模型间性能差异主要源于语言模型组件，为架构改进提供了明确方向。</details></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15410">FloodReasonBench: Benchmarking VLM Reasoning Segmentation for Embodied Flood Response at the Edge</a><details><summary>摘要</summary>本文提出FloodReasonBench,首个面向边缘端具身洪水响应的视觉语言模型推理分割基准。研究构建了源于真实场景的洪水专用推理分割数据集FloodResponseSeg,并在轻量视觉编码、分层分割推理与压缩中间表示等条件下对推理分割流水线进行系统刻画。实验基于NVIDIA Jetson AGX Xavier平台,揭示了推理精度、时延、能耗与通信开销之间的权衡关系。关键发现表明,通用预适应设置下精度随分区大幅波动,而洪水适配后跨分区精度范围显著收紧。<br>
◆ 提出FloodReasonBench基准,专门评估VLM推理分割在边缘具身洪水响应中的表现<br>
◆ 构建FloodResponseSeg数据集,源自真实洪水场景,涵盖响应相关标注目标<br>
◆ 首次在轻量视觉编码、分层分割推理、压缩中间表示下系统刻画推理分割流水线<br>
◆ 基于Jetson AGX Xavier实测,提供精度—时延—能耗—通信的端到端权衡分析<br>
◆ 发现洪水适配设计空间比通用预适应具有更紧凑的跨分区精度分布...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15269">Remember Smarter: Visual History Compressor and Hyperbolic Experience Space for Robotic Memory</a><details><summary>摘要</summary>针对长时序机器人策略需紧凑访问历史观测与可复用经验、且不扩张VLA上下文的挑战，本文提出即插即用模块Remember Smarter (RS)，包含视觉历史压缩与双曲经验记忆两条互补分支。<br>
◆ 视觉分支利用双向空间Mamba和因果时序Mamba对多视角patch历史进行压缩，并通过残差交叉注意力将压缩记忆暴露给面向动作的隐状态，同时保持VLM视觉token流不变。<br>
◆ 经验分支将成功的最终层VLM状态存储于Poincaré VAE空间进行层次化组织，并以异步方式将检索到的经验转化为测地线提示token，避免阻塞动作推理过程。<br>
该设计有效缓解了长时序任务中的上下文膨胀问题。当RS适配pi0时，在LIBERO-Plus上将总体成功率从53.6%提升至70.6%，并在真实机器人实验中显著增强了记忆保持与经验利用能力。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
