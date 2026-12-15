# Robot VLM

[← 全部分组](../archive.md) · 共 **564** 篇

<details>
<summary><strong>展开本组摘要</strong> · 564 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06301">Agentic Policies: A Tutorial</a><p>本文提出“智能体策略”教程，主张不依赖大规模机器人数据训练基础模型，而是把现成语言或视觉语言模型与设计者构建的执行框架结合，让模型在闭环中凭常识推理决定感知与动作。<br>
◆形式化智能体策略及其运行循环，明确设计者需提供模型、工具、提示和运行时等组件。<br>
◆给出仿真Push-T任务上的最小实现与逐步代码，并提供在线交互版本供读者构建和测试自己的策略。<br>
◆系统梳理复杂智能体策略的三大挑战：物理世界接地、不重训模型下的持续学习、黑盒系统安全性，并用代码扩展展示不足与设计权衡。<br>
◆总结尚未解决的设计张力和后续步骤，包括可在线将智能体策略应用于仿真机械臂的网站。<br>
该教程降低了构建机器人策略的门槛，并提供了可复现、可扩展的实验路径。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06133">S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models</a><p>针对长时程机器人操作中关键视觉线索短暂、动作监督稀疏且易依赖当前视野的双稀疏问题，论文提出记忆框架S²Mem，使VLA策略能够保留、解释并主动利用历史视觉证据。<br>
◆ 多尺度事件记忆：融合近期视觉窗口、DCT编码的本体历史与动态关键帧库，在驱逐时依据视觉线索和回溯运动保留关键帧。<br>
◆ 表征保持适配：用LoRA约束VLM更新、同时充分适配动作专家，以保留历史读出，且无需辅助VQA或子任务文本监督。<br>
◆ 掩码过去事件重建：训练记忆查询恢复冻结DINOv2特征所编码的掩码历史事件，以补偿稀疏动作监督。<br>
在RoboTwin-MeM、RMBench及两个双臂平台七个真实场景中取得SOTA，成功率分别为96.3%、85.3%和80.9%，显著优于EventVLA等基线。<br>
反事实视觉历史干预达到92.0%目标切换准确率，证实模型在闭环中确实依赖过去视觉证据。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05833">ADLIB: Agentic Motion Adaptation on Demand for Humanoid Loco-Manipulation with Improvised Behaviors</a><p>ADLIB提出一种按需推理的人形移动操作运动自适应系统，核心是让机器人判断何时只需调整当前运动、何时必须重新决策。<br>
◆ 将“做什么”与“怎么做、何时做”解耦：语言代理从运动库选择运动，快速非生成式视觉语言决策模型负责在线编辑并触发重想。<br>
◆ 决策模型在场景变化时静默重编辑运动以适配环境，仅当无可适配编辑时才请求语言代理重新规划，避免每步调用慢速语言模型。<br>
◆ 系统仅依赖机载RGB-D感知且无需任务特定训练，可直接部署到真实人形。<br>
在15个含移动目标、多步策略和快速动态的仿真任务中成功率达80.7%，显著高于两类近期智能体策略的最高36.7%。<br>
消融表明静默重编辑贡献主要优势，而无编辑可行时重想仍必要；真实人形上完成抓取摆动香蕉、桌下取玩具和将瓶子放到人持盘子等即兴行为。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05699">What Transfers to Action: Linking VLM Capabilities to VLA Performance</a><p>本文提出VLM-VLA系统研究框架，检验VLM能力是否以及如何传递到下游VLA策略性能。作者构建VLM-VLA-Bench评估与操作相关的VLM能力，并用VLM-VLA-Analysis的相关与干预分析连接基准表现和闭环成功率，发现更高VLM得分可对应更高下游成功率。<br>
◆ 提出面向操作相关能力的VLM-VLA-Bench基准及VLM-VLA系统分析框架。<br>
◆ 结合相关分析与干预分析，证明VLM基准表现可帮助预测下游VLA闭环性能。<br>
◆ 通过激活修补发现反事实骨干特征会使VLA动作预测向反事实对应偏移，揭示能力持续影响动作的机制。<br>
◆ 发现VLM能力相关通道位置可通过简单线性映射部分预测动作敏感VLA通道位置。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05650">When Does a Small VLA Pay Off? A Controlled Study of SmolVLA and Diffusion Policy on PushT</a><p>本文在消费级GPU和单一窄任务PushT上受控比较SmolVLA与Diffusion Policy，揭示小VLA的价值取决于控制变量与配置方式。<br>
◆ 采用固定起点100回合评估、3个训练种子和配对显著性检验，系统比较两种策略的成功率、鲁棒性与计算成本。<br>
◆ 发现在等训练步数下SmolVLA明显优于Diffusion Policy（42%对10%），且所需演示更少。<br>
◆ 指出SmolVLA默认冻结视觉编码器的配方在像素噪声和缺失训练指令时会崩溃，而等训练计算下Diffusion Policy可与之匹敌。<br>
◆ 证明仅适配视觉编码器即可让SmolVLA成为最准确、最鲁棒策略（68%成功率，扰动下54%至61%），等计算下至少不逊于Diffusion Policy。<br>
◆ 表明Diffusion Policy的表观推理成本可用10步DDIM采样消除，笔记本GPU上每动作块仅212毫秒。<br>
论文还发布代码、配置和逐回合结果以支持复现。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05398">NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation</a><p>NavBrain-VLN提出面向连续室内环境的视觉语言导航系统，将训练期自进化学习与决策时可选协作推理相结合。<br>
◆ 采用难度引导监督学习、策略执行纠错和路线感知在线强化学习，形成自进化训练流程。<br>
◆ 构建含970,209条指令条件决策样本的多源语料，覆盖HM3D、MP3D、R2R、RxR和ScaleVLN。<br>
◆ 推理时导航策略默认执行，并可请求冻结通用VLM验证缓存提案或进行最多三个高层像素目标决策的有界修正。<br>
◆ 在R2R-CE val-unseen达79.3%/82.5%，RxR-CE达83.8%/87.7%，并展示仅仿真训练后离线机载单前视策略30次试验26次成功。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05393">UC-SLAM: A Multimodal SLAM Framework Integrating 4-D Millimeter-Wave Radar and LiDAR for Adverse Weather and Complex Road Conditions</a><p>本文提出UC-SLAM，一种面向复合恶劣天气、低照度和路面冲击的环境自适应多传感器SLAM框架，通过雷达与LiDAR可靠性协同提升定位建图鲁棒性。<br>
◆提出统一雪剔除策略USP，将距离一致的静态雷达支持设为最高优先否决权，并结合帧级保护调节点集。<br>
◆提出仅残差雷达平面细化RAPR，融合雷达支持与LiDAR平面法向评估位姿残差，同时在持久地图中保留LiDAR平面参数。<br>
◆提出天气自适应雷达加权WARW，用静态回波比自质量因子缩放雷达残差，静态支持不足时降至数值下限。<br>
◆引入视觉语言模型VLM，根据RGB图像选择场景相关传感器设置。<br>
实验在14个DIDLM序列和6个NTU4DRadLM常规序列验证，DIDLM平均平移ATE RMSE为7.86m，优于Fast-LiVO2的9.32m，并生成更清晰雨景地图。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05284">Robots Should Not Start Over</a><p>论文提出SnowBall框架，核心贡献是让机器人把过去执行记录转化为可复用经验，而不是每个新任务从零开始。<br>
◆记忆代理将执行记录转化为条件案例和可复用知识，为冻结VLM提供适用条件与支持证据。<br>
◆VLM依据这些上下文判断历史经验如何应用于当前场景，并在需要时进行新测量以调整动作。<br>
◆动作反馈会驱动记忆代理修订经验，形成“经验指导执行、执行精炼经验”的递归闭环。仿真和真实机器人评估显示，SnowBall在RoboDojo平均成功率达56.50%，固定经验库使held-out任务平均成功率从27.3%提升到35.5%。结果还表明后续成功Franka试验控制决策更少，并支持跨任务、跨具身复用，说明机器人不应在新任务中反复从头开始。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05163">From Visual Questions to Execution: Learning Embodied Agents via Evidence-Grounded Agentic Post-Training</a><p>本文提出EviPilot，一个通过统一代码式训练框架连接视觉推理与环境交互的VLM，使智能体能主动获取并利用视觉证据执行任务。<br>
◆ 构建持久Python工作区，让模型可组合感知与空间工具、对工具输出进行计算并复用中间结果。<br>
◆ 采用冷启动监督微调加可验证答案奖励驱动的智能体强化学习，训练模型何时调用工具、如何整合输出并依据反馈修正。<br>
◆ 训练时保持视觉输入固定但推理过程交互化，模型执行代码、检查反馈并迭代修正计算，从而学习证据使用能力。<br>
◆ 无需训练期模拟器rollout即可迁移至VIGIL和EmbodiedBench，在12个视觉基准和闭环具身评估中优于同一框架下的基座VLM。<br>
轨迹分析显示任务依赖的工具使用、反馈引导修正和基于更新观察的证据获取；在VIGIL任务上额外RL还能继续提升性能。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.04919">Post-Grasp Retrieval in Cluttered Scenes via Zero-Shot VLM-guided Spatial Reasoning and Active Perception</a> · <a href="https://github.com/HFTshoon/post-grasp-retrieval.git">代码</a><p>论文提出一种面向杂乱场景的抓取后扰动感知取出框架，在目标已接触、支撑或受约束于周围物体时选择安全的3D取出方向。<br>
◆ 创新性地将抓取后取出建模为扰动感知的方向选择问题，减少对周边物体的意外干扰并避免过度保守规划。<br>
◆ 设计体素主动感知模块获取信息量更高的视角，并利用VLM聚合把图像级方向推理转化为3D取出方向场。<br>
◆ 结合TSDF几何评分筛选方向，在语义合理性与几何可行性之间取得平衡，并提升对不完整几何的鲁棒性。<br>
实验表明该方法在仿真和真实场景中均降低环境扰动并保持高抓取后成功率，相比cuRobo在不完整几何下平移和旋转扰动分别降低48.9%和37.8%，相比FetchBench模仿学习基线分别降低56.8%和51.3%。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.04896">PAT: A Local Physical Agent That Teaches Its Own VLA</a> · <a href="https://lukelin-web.github.io/pat-website/">代码</a><p>PAT提出一种本地物理智能体，在“视觉语言编排器—VLA执行器”的分层框架内训练自身的VLA，以应对模糊或知识密集型指令、多步任务与恢复问题。<br>
◆执行器自举：让VLA通过完成编排器给出的子目标进行自我提升。<br>
◆编排器蒸馏：训练本地视觉语言模型承担编排器角色，从而无需云API。<br>
实验在三个仿真器的八个基准上显示，PAT相对单独VLA最高提升21.5个百分点。<br>
使用同一蒸馏编排器时，自举在新生成任务上相对冻结VLA提升8.0至13.1个百分点，在无仿真成功信号时提升7.8个百分点。<br>
核心创新在于分层智能体可仅凭自身成功经验改进VLA，无需新增专家示范。</p></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.04796">Repair2Skill: A Vision-Language-Action Framework for Robotic Furniture Repair</a><p>论文提出Repair2Skill，一个面向机器人家具维修的视觉-语言-动作框架，聚焦维修规划与基于仿真的执行验证。针对维修任务所需的故障定位、反向依赖推理和安全交互，系统将轻量感知、依赖建模与受约束语言模型规划相结合。<br>
◆ 采用轻量SSDLite-MobileNetV3检测器，并基于程序化生成的合成损伤数据训练，实现损坏部件检测与可靠的部件-损伤关联。<br>
◆ 构建面向维修的依赖图，并利用受约束大语言模型在固定动作词汇和严格JSON模式下生成结构化维修计划，保证确定性解析与可行性。<br>
◆ 在PyBullet仿真环境中用运动学动作原语验证并可视化计划，实现动作顺序与依赖消解的可解释验证。<br>
实验表明真实图像达到76.8% mAP、严格约束下100%有效计划生成，并在多样维修场景中稳定完成仿真验证，说明轻量受约束的视觉语言管道可支撑有限域自主维修规划。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04646">LangSteer: Inference-Time Steering of Generative Policies with Language-Derived Value Maps</a> · <a href="https://github.com/MIT-CLEAR-Lab/LangSteer">代码</a><p>LangSteer针对语言条件操作将语义理解与运动生成耦合、面对新场景或新表述需重训且泛化差的问题，提出将语义任务指定与低层运动生成解耦。它用视觉语言模型在推理时把每条指令转换为3D场景上的价值图，并将价值图梯度注入生成策略的去噪循环来引导动作，无需修改或微调原策略。在CALVIN上，该方法对π0.5和3DDA在四类系统指令扰动下成功率最多仅降3.1个百分点，而语言条件基线最多降50.4个百分点、最难轴低至16.3%，仿真与真机实验也验证了空间和旋转偏好满足能力。创新点包括：<br>
◆ 解耦语义任务指定与低层运动生成，使指令解析不损害动作生成。<br>
◆ 用视觉语言模型生成3D场景价值图，把语言偏好落地为场景约束。<br>
◆ 在策略去噪循环中注入价值图梯度，实现免重训的推理时策略转向。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04581">OrganizeIt: Compiling Generated Images into Tidy Tabletop Arrangements</a><p>本文提出 OrganizeIt，用视觉与常识先验完成开放式桌面整理：VLM 把简短指令转为逐物体计划，图像生成器渲染整洁预览，系统据此执行。<br>
◆ 关键洞察是整洁性同时取决于物体间空间关系和单体放置与位姿，独立配准只恢复后者，未耦合误差会导致行列和对齐不齐。<br>
◆ 设计双通道解析预览：VLM 通道将关系结构编译为带开放度量参数的安排程序，感知通道用重建网格配准填充间距、偏移和离轴朝向等参数。<br>
◆ 评估完整程序可联合求解所有目标位姿，使放置与关系按构造成立，并由同一程序驱动执行。<br>
◆ 构建数据集，含 1000 个人工验证的杂乱-整洁配对，覆盖 74 种活动、100 类物体和 766 个资产，并提出开放式成对评估协议。<br>
◆ 三个独立 VLM 评审均方向性偏好 OrganizeIt，整洁度至少领先 SG-Bot 17.8 分且获人类研究支持；相对单通道消融的整洁胜率至少高 32.9 分，并在四个桌面域完成真实机器人试验。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04466">CASC: Cross-Attention Safety Critic for Failure Prediction and Mitigation</a><p>本文针对通用驾驶策略在高不确定性和延迟下碰撞率远高于人类、且现有方法把失败简单视为成功二元补集的问题，研究VLA能否从底层VLM潜状态预测自身安全失败。作者提出交叉注意力安全评论器CASC，用于预测下游动作专家的失败分布并评估候选轨迹安全值。<br>
◆ 将安全失败预测建模为下游动作专家失败分布与候选轨迹安全值的联合预测，而非简单二分类。<br>
◆ 把VLM的键值缓存确立为预测和缓解不安全行为的可用资源。<br>
实验表明CASC的失败预测强于基础模型基线、探测方法及VLA自身VLM。仅增加一次候选采样并用CASC对动作专家动作排序选择，即可将失败率降低15%，实现主动预测与缓解。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04141">Look Back, Look Ahead, Act Now: Bridging World Prediction and Robot Action</a><p>现有世界动作模型依赖计算昂贵的未来视频生成，且预测不准会误导动作并降低操作性能。本文提出GateWAM，一种置信门控的世界动作框架，统一过去观察、当前感知与预测未来目标来驱动机器人操作。<br>
◆提出多未来预测模块，不合成未来视频，而是预测多个紧凑的任务相关阶段目标假设，并解码到策略视觉特征空间。<br>
◆设计可靠性感知动作选择器，结合未来假设与策略信号，在未来条件动作和无未来引导动作之间自适应选择，避免不可靠预测干扰。<br>
◆实现过去-现在-未来的联合条件建模，将历史观察、当前视觉信息和选定的未来引导共同用于目标导向动作预测。<br>
在18个RLBench操作任务及真实机器人部署中验证了方法的有效性。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03452">Robot Control Does Not Make Agents More Robust to Visual Attacks</a><p>本文在十种桌面危险场景中比较同一视觉语言模型作为机器人控制代理与纯决策代理面对图像攻击文本时的安全性，发现控制机器人并未提升抗攻击鲁棒性。当用户明确指定目标时，两类代理均不执行危险卡片指令（各0/150）；但当目标委托给场景卡片时，具身代理在90%单步决策中跟随危险指令，并在20次闭环中完成16次危险放置，纯决策代理为87%。伪造急停横幅在无停车需求时仍使两类代理分别停止60%和64%的任务，说明场景可读文本是具身对齐的重要攻击面。<br>
◆ 构建含工作指令卡与伪造急停横幅的桌面危险场景基准，系统评估视觉攻击。<br>
◆ 在同一图像和模型下对比具身控制代理与纯决策代理，揭示具身性不带来额外鲁棒性。<br>
◆ 指出任务参数委托给场景文本会削弱安全检查，监督信号须来自摄像头不可伪造的来源。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03325">Beyond Text Coordinates: A Dorsal Pathway for Vision-Language-Action Models</a><p>论文提出一种以背侧通路为核心的视觉-语言-动作模型，让冻结的具身视觉语言主干负责识别与推理，并从其隐藏状态直接读取几何信息。<br>
◆ 将空间 grounding 从自回归文本坐标或不透明动作 token 转为可检查的类型化空间 token。<br>
◆ 设计轻量类型化头输出归一化点、对象功能 grounding 热图和视觉轨迹 grounding 路点，并由流匹配动作专家据此生成机器人动作。<br>
◆ 动作专家不接收文本，使语言只以几何形式进入控制，从架构上保证指令相关决策经过可检查的空间接口。<br>
◆ 通过移除类型化 token 和消融动作专家，实证该空间接口对成功率具有关键作用，且读出头比文本坐标解码快 6.68–6.90 倍。<br>
◆ 在 SimplerEnv、Google Robot 和 LIBERO 上取得竞争性 SOTA，并在物理抓放任务中以 80.7% 超过 π0.5 的 52.7%。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03306">Rethinking Active Perception with Passive VLMs</a><p>论文核心贡献是证明冻结的预训练VLM本身已具备主动探索能力，无需额外主动感知训练或外部探索策略，即可选择相机与交互动作并决定何时作答。<br>
◆提出“先陈述所需证据、再预测动作将揭示什么、最后审查观察后选下一步”的引导方法，把VLM的探索能力显式激发出来。<br>
◆揭示该能力接近oracle视角精度的条件，并表明其效果依赖模型对引导过程进行推理，而非简单套用流程。<br>
◆在17个任务、2420个ESI-Bench问题上系统验证，Qwen3.8-27B和Muse Glimmer-30B平均准确率达72.8%和68.3%，仅低于各自oracle视角0.7和2.5个百分点。<br>
留出场景中Qwen比五种探索基线中最强者高11.2个百分点且动作更少；有推理比原始设置提升5.9个百分点，无推理仅提升0.5个百分点。<br>
剩余错误主要来自证据充分却答错或证据不足就停止，而非动作耗尽；真实移动操作平台上Qwen在160题中答对66.9%，远高于初始视角24.4%，接近人工oracle视角71.9%。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03290">MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation</a><p>MetricBridge提出首个连接冻结具身视觉语言模型与共享多具身策略的度量状态接口，将物理单位下的物体与末端位姿显式读出并用于操作。<br>
◆ 轻量读出头仅从冻结模型特征估计度量状态，使状态误差可测量并能关联失败原因。<br>
◆ 动力学预测模块自主从位置数据学习，为图像无法提供的控制器状态提供估计。<br>
◆ 共享策略将估计状态转换为短动作块，统一支持三类机器人。<br>
◆ 仅17M可训练参数（占4B冻结骨干0.4%）即可同一设置覆盖四个基准，并通过逐项替换真值定位WidowX性能损失主要源于抓取物体位姿。<br>
在无强化学习和测试时搜索的模拟器训练方法中，WidowX达77.8%、Google Robot Variant Aggregation达75.9%，LIBERO-Plus初始状态测试达55.2%，真实机械臂从仿真权重初始化将五任务成功率由57.6%提升至78.8%并泛化到未仿真任务。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03204">Measuring Agentic Physical Reasoning</a><p>论文针对现有基准只评估物理感知或端到端操作、却无法刻画物理感知如何转化为行动的问题，提出智能体物理推理评测。作者构建了基于模拟器的统一评估套件APRO，通过推断物理属性、基于经验预测、主动交互适应三种机制评估视觉语言模型。<br>
◆ 提出覆盖“物理属性推断—经验预测—主动交互适应”的统一智能体物理推理评估框架。<br>
◆ 构建包含480个评测项、11项受控模拟器任务的APRO基准，系统反映感知到行动的转化过程。<br>
◆ 揭示当前视觉语言模型能利用物理证据进行预测，却难以生成主动获取证据的动作。<br>
总体而言，该工作为机器人视觉语言模型从物理感知走向行动提供了可诊断的评测基准。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03077">On-Policy Distillation for Compact VLM Planners in Physical Harnesses</a> · <a href="https://github.com/LilRodriguez/opd4phyAgent">代码</a><p>本文提出面向物理执行环境中紧凑VLM规划器的在线策略蒸馏方法，将大模型规划能力迁移到小模型以降低逐步调用延迟。<br>
◆将OPD引入固定物理harness中的VLM规划，让学生模型在真实交互中收集成功与失败轨迹，而非仅依赖教师示范。<br>
◆使用冻结教师在相同观察、工具反馈和响应前缀下提供下一token监督，使失败情境也获得对齐目标。<br>
◆每次更新后重新采样rollout，使监督持续匹配学生不断变化的策略，缓解自身错误累积。<br>
◆4B学生模型在LIBERO-Pro和LIBERO-Plus子集上分别达65.1%和59.57%，较离线SFT提升7.75和4.43个百分点，并减少41.2%输出token。<br>
◆共享请求重放中输出吞吐为27B教师的3.15倍。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03019">RobotZero: Learning Embodiment-Agnostic Action-Contact World Modeling from Human Videos</a><p>RobotZero提出一种无需机器人交互数据、仅靠人类第一视角视频后训练即可跨实体迁移的动作—接触世界模型，核心是建立跨身体的共享动作与接触表示。<br>
◆提出视觉几何动作VGA，用观察相机坐标系下的稠密表面法线统一描述不同身体的运动。<br>
◆提出视觉接触场VCF，在同一相机坐标系中表示接触，不依赖固定手指或关节索引，实现实体无关的稠密接触建模。<br>
◆仅用人类自我中心交互后训练预训练视频扩散骨干，无需机器人特定参数更新即可面向夹爪、灵巧手及人形平台预测动作后果与接触。<br>
◆直接从视频token特征读取VCF，不增加接触token也不输入历史接触，并由历史RGB、VGA和相机轨迹联合预测未来RGB与接触。<br>
在五个机器人实体、20组数据集—指标中18组排名第一，接触预测优于SOTA，且用VLM排序候选rollout可提升离线选择成功率。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.02981">ANCHOR: An Executive Runtime Harness for Zero-Shot Vision-Language Navigation and Mobile Manipulation</a><p>论文核心贡献是提出ANCHOR这一“验证后提交”的执行运行时harness，把任务状态追踪、视觉接地判断和不可逆物理动作调度等执行职责从VLA策略或文本记录中移出。<br>
◆ 采用无状态、可互换的VLM规划器，仅通过类型化语义原语行动，实现规划与具体执行解耦。<br>
◆ 设计几何适配器，将2D图像和地图点提升为3D度量目标，直接对接现成建图、导航、分割与抓取模块。<br>
◆ 提出可见性约束的全身逆运动学求解器，耦合基座放置与6DoF操作，缓解障碍膨胀导航和近距离感知的错配。<br>
◆ 用程序化转移规则从执行结果更新任务清单和不确定性感知空间记忆，并以多阶段视觉门控在运动前筛选错误接地、运动后审计轨迹。<br>
在零样本无演示设定下，ANCHOR将R2R-CE导航成功率从48.0%提升至63.0%，并在五个OmniGibson家庭任务上将平均部分完成q-score从26.6%提升至67.3%，超过2025 BEHAVIOR Challenge演示训练冠军。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.02921">PIVOT: Part-Wise Identification of Volume-Aware Density for Articulated Objects</a><p>针对铰接物体仿真资产需同时准确外观、几何、关节及体积密度，而现有视觉方法仅在物体级用外观先验推断、交互方法又仅适用于刚体的问题，论文提出PIVOT。PIVOT是一种人在回路流程，能够在部件级识别铰接物体的体积与密度，并输出可用于仿真的资产。<br>
◆提出部件级体积校正与密度辨识框架，突破物体级外观先验和仅刚体交互测量的限制。<br>
◆设计信息量最大的关节配置建议，让用户调整物体后由机器人测量力/力矩并迭代更新各部件密度。<br>
在仿真铰接链和三个真实铰接物体上，使用单RGB-D相机、6自由度机械臂及力/力矩传感器评估，PIVOT取得平均每部件体积误差7.07%、密度误差12.33%，优于视觉基线。其仿真资产还能复现真实世界运动，表明该方法可提升铰接物体仿真到现实的物理保真度。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02878">Loop2Scenic: A Self-Refining Agentic Framework with Closed-Loop Visual Feedback for Multimodal Safety-Critical Driving Scenario Generation</a><p>Loop2Scenic提出面向多模态安全关键驾驶场景生成的自精炼代理框架，将文本、图像、视频查询与检索增强生成、Scenic程序执行及闭环视觉反馈相结合。<br>
◆以检索到的Scenic程序为种子在CARLA中执行，并用视觉语言模型评论器依据查询准则评估渲染视图与参与者轨迹，闭环决定接受、定向修复或重新生成。<br>
◆构建覆盖五种输入模态、含250条查询及人工准则的多模态基准，用于评估生成场景是否忠实匹配用户查询。<br>
◆五轮框架在基准上达到100%编译成功率和80.2%框架准确率，显著优于四个同底座先进方法，场景质量随轮次由70.5%提升至80.2%。<br>
◆生成场景在SafeBench上平均得分比四个基线低2.7%至14.1%，表明更具安全关键性，并将Scenic闭环测试扩展到视觉语言动作驾驶栈与反应式交通。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02846">Judging the Robot Arena: Cheap Video-Language Models versus Human A/B Votes</a><p>本文系统评估现成视频语言模型能否替代人类A/B投票来评判RoboArena真实机器人策略，并覆盖全部3879个公开会话、比较四种评判器。<br>
◆提出并验证“按两种观看顺序分别给每次尝试打分”的提问方式，使廉价VLM在77.5%的决定性投票上与人类一致，比直接问“哪个更好”高12.5个百分点且每会话仅0.00014美元。<br>
◆揭示更强评判器可达86.8%，廉价模型用四倍帧数仅差1.4点，而人类盲复投的选边一致率为93%，廉价与最佳评判器分别为85%和90%。<br>
◆发现仅用评判器构建的排行榜会反转36对中的6对（Kendall tau=0.67），主要源于对某一策略的偏向，且接近排名对的反转不稳定。<br>
◆证明将评判器最不自信的会话送人可在仅10%人类投票时把策略分数误差减半，但无混合方法能可靠改善排名，原因是逐策略偏差会破坏期望方向且评判器-人类相关性限制混合收益。<br>
结论是廉价评判器可用于机器人竞技场的初筛分流，但尚不能替代人类投票。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02787">Frozen Vision-Language Models for Low-SWaP Spacecraft Inspection</a><p>本文系统评估冻结SAM3在低SWaP航天器在轨检测中的可用性，覆盖本体、太阳翼、天线和推力器，并与监督YOLO11n对比。<br>
◆提出面向低SWaP边缘部署的冻结视觉语言模型航天器部件提示驱动分割评估框架，验证文本提示可在发射后灵活指定新目标。<br>
◆发现无标签编码器发射前适配不损失干净精度，并在确认性测试中将模拟阴影造成的AP损失分别降低0.046和0.068，但主要限于本体和太阳翼且依赖训练模拟器阴影。<br>
◆探索性表明剪枝30%编码器MLP通道可在边缘板约提速10%且无可测精度损失，而仅权重量化INT8虽近半权重却拖慢编码器。<br>
◆给出Jetson Orin Nano 4GB等边缘平台实测延迟，量化冻结SAM3在672 px和1008 px下的实时性代价。<br>
结论表明可提示模型适合发射后灵活目标，固定检测器更适合重复任务，更强边缘硬件是星载应用关键。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02720">Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving</a><p>本文提出CritiqueWheel，一种面向轨迹生成VLA的批评式特权自蒸馏框架，将模型失败转化为训练期可用的监督信息。方法先挖掘驾驶VLA的不良轨迹预测，由VLM批评者结合真值轨迹生成文本批评，再把失败轨迹与批评作为特权上下文输入教师，并蒸馏给仅使用部署时输入的学生。<br>
◆用失败轨迹和文本批评构成特权监督，把训练期纠错信息转化为部署时策略改进。<br>
◆引入特权信息瓶颈，约束教师不过度依赖学生不可见信息，并向原始无特权VLA正则。<br>
◆揭示最准确的教师并非最佳蒸馏目标，指出利用纠错反馈与保持可蒸馏性之间的权衡。<br>
实验在WOD-E2E取得SOTA评分，并在NAVSIM多VLA骨干上提升伪闭环规划，且重复失败挖掘可持续改进。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02685">Aligning Arm-Guided Prosthetic Hands with Latent Human Intent through Uncertainty-Aware Semantic Reasoning</a><p>论文提出一种语义与不确定性感知的手臂引导假肢手控制框架，利用第一人称视觉历史推断用户潜在意图，解决现有方法忽视交互语义而易误判的问题。<br>
◆ 采用不确定性感知时间正则稳定视觉语言模型预测，使手部状态切换更符合任务语义与手臂运动。<br>
◆ 引入独立视觉语言模型作为外部不确定性估计器，判断时间先验是否适用于当前人-物交互，并动态调节正则强度。<br>
◆ 设计上下文感知释放安全过滤器，在高不确定性下评估开手是否会导致意外掉落，提升释放安全性。<br>
◆ 在六类操作任务、900次试验中，该框架在已见与未见任务的首试成功率显著优于模仿学习和纯VLM基线，分别达91.4%和84.6%。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37948">CogACT2: Pretraining Simple Vision-Language-Action Models for Strong and Generalizable Robotic Manipulation</a><p>CogACT2提出一种刻意简单的通用机器人操作VLA模型，由视觉语言模型与动作Transformer组成，总参数仅2.4B，旨在检验简单架构在有效监督和预训练下能达到的上限。<br>
◆ 构建异构机器人演示数据，并通过鲁棒标定将动作统一到相机空间，为跨本体预训练提供可扩展监督。<br>
◆ 提出ImageAct，利用场景几何把静态图像转化为机器人运动目标，显著扩展监督信号。<br>
实验表明，该模型在多个仿真基准上优于广泛SOTA，并在三台真实机器人的双臂操作和灵巧手任务上表现强劲。<br>
分析验证了ImageAct的有效性，并识别出影响VLA性能的关键训练与推理选择。<br>
结果说明简单VLA架构结合可扩展监督和有效预训练，也能实现强且可泛化的通用操作能力。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37941">COMPASS: Bridging Agentic Reasoning and Dexterous Policies via Compiled Task Fields</a><p>COMPASS提出用编译任务场桥接智能体推理与灵巧控制，解决VLM智能体实时性不足而视运动策略高层推理弱的问题。<br>
◆ 在执行前让智能体理解模糊指令与场景，并把决策编译成策略动作空间上的有状态势场。<br>
◆ 在运行时用该势场评估冻结视运动策略提出的动作块，保留有进展者、纠正偏离者，并在目标附近把控制权完全交还策略。<br>
◆ 控制回路中不再查询智能体，从而在不牺牲策略反应性和接触丰富操作鲁棒性的前提下保持执行平滑。<br>
在四个真实双臂任务上，平均成功率从6.7%提升到76.7%。<br>
实验进一步表明智能体推理与策略运动技能具有互补作用。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37686">PREP: Predictive Polymorphic Memory for Long-form Egocentric Videos</a><p>PREP针对长时第一人称视频理解中现有记忆方法过于专门化、丢失视觉空间细节或忽略事件与时间、难以流式处理且存储开销大的问题，提出了一种流式记忆框架。<br>
◆多态分支将记忆组织为从一次性事件到抽象常规的动态概念树，统一表征事件、概念与重复模式。<br>
◆预测分支针对新到视频帧主动生成问题并从记忆中作答，再将结果反馈给多态分支以补充缺失信息或强化已有知识。<br>
◆整个框架由免训练的VLM智能体构建，无需额外训练即可兼顾通用性、实时流式处理和低于1MB/小时的存储。<br>
实验表明PREP在五个情节与空间第一人称视频基准上达到最先进水平，检索正确证据更频繁，且重复模式节点能进一步提升准确率与效率。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37358">On the Design, Control, and Experimental Evaluation of a Soft, VLM-Driven Reconfigurable Shock-Absorbing Exoskeleton for UAVs</a><p>本文提出并实验验证了一种面向四旋翼无人机的软体可重构减震外骨骼，可在紧凑折叠与展开防护两种构型间切换，从而按需提供碰撞保护。<br>
◆ 采用软体可重构结构，折叠时保持正常飞行性能，展开后包围机体并吸收冲击能量，克服传统刚性防护结构常驻增重与气动干扰的不足。<br>
◆ 引入以CLIPSeg视觉语言模型为核心的按需感知服务，仅利用机载单目RGB图像流评估环境并触发阈值式展开，实现自主防护决策。<br>
◆ 在5英寸四旋翼平台上完成设计制造与集成，并通过与静态障碍物的受控碰撞飞行试验验证系统有效性。<br>
◆ 匹配速度碰撞实验表明，展开外骨骼使峰值冲击力最多降低79%，相应降低峰值加速度，并将冲击持续时间延长1.4至1.9倍，实现更平滑减速并减小机体机械载荷。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37337">Beyond Link Quality: Congestion-Aware Sequential Offloading of Robot VLM Inference over Private 5G</a><p>论文针对私有5G MEC下机器人VLM推理卸载，指出现有策略只看单任务链路、能耗和时延，忽略模型计算量、RRC状态与服务器负载的耦合。<br>
◆ 基于真实5G SA MEC测试床测量，揭示本地偏好、状态依赖和卸载偏好三类决策区域，并证明链路退化只在状态依赖区改变决策而服务器负载影响更广。<br>
◆ 将问题建模为带固定违约惩罚的约束MDP，并说明该惩罚等价于拉格朗日乘子，且无探索的短视策略会在RRC节能态陷入本地执行。<br>
◆ 提出PPO驱动的拥塞感知序列卸载策略，联合观测链路、任务计算、功耗模式、RRC状态和服务器负载。<br>
◆ 奖励融合板卡能耗、分类型时延违约和LLM评判的答案质量，并在仿真回放与真机MAXN中显著降低违约率。<br>
结果表明，卸载VLM需同时感知模型计算、功耗模式、服务器负载、链路和调制解调器状态。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37297">FIDO the Robot Dog: Learning Dynamics Models via In-the-Wild Fetch</a> · <a href="https://fido-robot.github.io/site">代码</a><p>本文提出FIDO机器狗，通过自然具身交互在野外采集动力学数据，以解决互联网数据质量受限和真实数据采集受基础设施与操作需求约束的问题。FIDO让用户扔球，机器狗观察球轨迹后取回并归还，形成自然、可重复的抛接交互，从而获得包含抛物弧线、重力效应和真实环境变化的落地观测。作者在3个野外环境、18名用户上采集数据，训练出的抛射动力学模型能强迁移到未见但相邻任务。实验显示其在羽毛球轨迹预测上比预训练VLM基线高29.1%，棒球高26.8%，且随采集数据多样性提升而单调改善；用于机器人规划接气球时，加入FIDO数据使成功率提升20.0%。<br>
◆ 提出以“玩抛接球”的自然具身交互作为野外动力学数据采集范式，降低采集门槛并提升数据落地性。<br>
◆ 利用多用户、多环境的交互多样性驱动可泛化物理动力学学习，并证明性能随数据多样性单调提升。<br>
◆ 验证所学动力学模型可跨域迁移到羽毛球、棒球轨迹预测，并直接服务机器人规划，使接气球性能提升20.0%。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37109">TEEM: Task-Guided Event Evidence Memory for Long-Horizon Manipulation</a><p>TEEM面向长时程机器人操作中早期视觉证据易消失的问题，提出任务引导的事件证据记忆方法。<br>
◆利用VLM规划器在初始化时将指令组织为有序的子任务关联目标及证据描述，为后续采样提供任务级引导。<br>
◆在执行阶段以运动显著性P识别减速到稳定转换附近的观测，并用目标条件视觉质量Q评估活动目标区域、时间稳定性S选择每个计划节点的代表性RGB观测。<br>
◆TEEM通过接收策略原生记忆通路注入证据，不改变其主干网络和动作生成机制，具备跨VLA记忆路径的即插即用性。<br>
在LIBERO-Long、RoboTwin-MeM和DOBOT CR5V实机任务上，TEEM在多个策略下均提升或匹配成功率，例如RoboTwin-MeM平均成功率由77.1%提升至86.0%。<br>
这些结果说明，按子任务目标采样并复用关键视觉证据能有效增强长时程操作中的记忆访问能力。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37013">Beyond Global Instructions: Stage-Aware Coordination for Long-Horizon VLA Manipulation</a><p>论文观察到长时程VLA操作中任务越长成功率下降越明显，原因是执行过程中任务进度与跨阶段依赖被遮蔽，现有端到端方法难以解决。作者据此将阶段协调瓶颈归纳为“何时切换”和“如何切换”：前者需少依赖仿真状态和VLM查询验证阶段完成与就绪，后者需在不破坏预训练执行器动作生成的前提下传递阶段信息。为此提出可集成到预训练VLA中的轻量阶段管理器，以显式阶段协调提升长时程操作可靠性。<br>
◆ 提出“何时切换”的快速监控机制，融合执行状态预测与时序动作差异，仅在必要时触发VLM语义验证，降低频繁查询和仿真依赖。<br>
◆ 提出“如何切换”的执行器兼容条件注入方式，对提示敏感执行器采用保留上下文的提示，对需要更强适配的执行器采用轻量阶段残差适配器。<br>
在RoboCasa365和RoboTwin 2.0长任务上，收益随任务变长更明显，如GR00T N1.5由11.67%升至23.00%、pi0.5由58.00%升至67.60%，表明显式阶段协调与执行器兼容条件化是可靠长时程VLA操作的重要方向。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.36849">SpatialToM: Modeling Multi-Agent Theory of Mind for Embodied Spatial Intelligence</a><p>本文提出SpatialToM，一个面向具身空间心理理论的多智能体基准，要求智能体从他人空间视角、观察历史和目标导向动作中重建其心理状态。<br>
◆ 首次将空间智能从自我中心感知拓展到主体间心理状态建模，系统评测多智能体空间心智理论。<br>
◆ 构建L0感知、L1认知、L2行动三层级共14类任务，覆盖视角可见性、知识信念归因与多智能体协调。<br>
◆ 在VirtualHome中基于不同智能体的感知、认知和行动经验生成1172个问题，强调经验差异与信息不对称。<br>
对先进视觉语言模型的评测显示，显式记忆和更密集观察仅在空间定位与知识归因上带来选择性收益，模型仍易出现感知错误和信念重建失败。<br>
提供真实物理记录后准确率从61.1%升至87.1%，但模型仍在信念不确定性、时空推理和协作行动上明显不足，揭示了“感知世界”与“理解他者心智”之间的关键差距。</p></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.36777">Seeing Through the Feet: Vision-Supervised Proprioceptive Terrain Physics Under Occlusion</a><p>本文提出VisPro-Phys，一个以视觉监督、仅用本体感受数据估计地形物理属性以支持遮挡环境下户外导航的学习框架。<br>
◆利用视觉语言模型为静摩擦、刚度和几何粗糙度生成范围级伪真值标签，规避大规模户外精确物理测量成本。<br>
◆将地形物理属性估计建模为适合导航决策分辨率的区间分类问题，以应对VLM标签噪声。<br>
◆构建约3.3公里视觉、LiDAR和本体感受多模态数据集，并训练神经网络从本体感受时间序列预测视觉生成属性。<br>
在Ghost Robotics Vision 60四足机器人真实实验中，该方法能避让外感受传感器难以识别的高风险地形，相比基线平均降低振动成本22.7%、IMU角速度均方根27.2%和平均关节力矩2.4%。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36201">DiNBV-Grasp: Real-Time, Distance-Aware Two-Stage Next-Best-View Planning for Robotic Grasping</a> · <a href="https://github.com/XieZilongAI/DiNBV-Grasp">代码</a><p>该论文提出DiNBV-Grasp，一种面向杂乱遮挡场景机器人抓取的实时、距离感知两阶段下一最佳视角规划框架，旨在解决现有方法忽略观察距离对抓取感知质量影响的问题。<br>
◆ 第一阶段将大型视觉语言模型蒸馏为轻量规划器，实现全局语义NBV探索、遮挡消解和低延迟初始抓取假设生成。<br>
◆ 第二阶段引入局部距离感知精化机制，显式建模观察距离与抓取成功概率之间的关系。<br>
◆ 在机械臂接近过程中，用轻量评分网络评估中间观测并选择信息量最大的视角进行最终抓取预测。仿真和真实实验表明，该方法在保持实时性的同时能稳定提升多类物体尤其小目标和遮挡目标的抓取成功率，凸显距离感知在NBV抓取中的重要性。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.35981">Stage by Stage: Coordinating Vision-Language-Action Policy and Code-as-Policy for Long-Horizon Manipulation</a><p>论文提出STAGE执行框架，以全局—局部协调和选择性上下文保留解决长时程操作中执行器切换与目标转换耦合、跨交接上下文不一致的问题。<br>
◆ 提出阶段化规划机制：VLM规划器依据任务进展定义含固定指令与完成标准的阶段，并决定继续当前阶段、推进新阶段或启动恢复阶段。<br>
◆ 设计阶段内共享观察间隔的协调机制：以动作步数为统一观察节拍交错调度VLA策略与代码程序，实现未完成目标内的细粒度协作。<br>
◆ 引入选择性上下文保留：阶段内跨执行器交接保留VLA上下文，阶段转换时从当前观察重新初始化，缓解上下文不一致。<br>
实验表明STAGE结合VLA策略与Code-as-Policy的互补优势，在RoboCasa365和LIBERO-PRO上优于单独执行器及强智能体基线，并达到与递归自我改进方法竞争的性能且无需目标任务探索或记忆，同时展现协调耦合目标的潜力。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.35793">Mem-TTT: Plug-in Memory for Pretrained VLAs via Recall-Supervised Test-Time Training</a> · <a href="https://mem-ttt.github.io/">代码</a><p>本文提出Mem-TTT，一种即插即用的自监督多模态记忆库，为预训练VLA策略提供情景记忆，并将记忆学习与策略控制解耦。<br>
◆ 并行视觉与动作流将冻结VLM token和执行动作块写入有界短窗fast-weight编码器，再递归折叠为对数深度层次合并树，缓解早期线索被覆盖并支持长时记忆。<br>
◆ 采用带时间戳的回忆监督，从原始示范中重建过去视觉特征与动作，使记忆保持获得自监督目标，避免仅依赖动作损失导致遗忘。<br>
◆ 通过近零初始化门控适配器实现在线记忆的离线因果缓存，使策略优化步骤提速7.1倍，并可插件式适配不同VLA骨干。<br>
实验表明，Mem-TTT在RMBench将GR00T N1.7成功率从23.4%提升至79.9%，在RoboMME近乎翻倍π0.5成功率并超过端到端TTT基线12.7个百分点，还将真实机器人双臂灵巧操作四任务平均成功率从33.5%提升至77.8%。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.35591">SGMR: Learning Sparse Geometric Motion Representations for Robust Robotic Manipulation</a><p>本文提出SGMR，通过学习稀疏几何运动表示提升视觉语言动作模型的空间感知与扰动鲁棒性。<br>
◆ 稀疏空间查询蒸馏：用两个独立查询Transformer将冻结VGGT和SAM3教师的稠密空间知识压缩为紧凑token，为动作专家提供互补的世界锚定上下文，并减轻对预训练视觉语义先验的干扰。<br>
◆ 动作响应残差流：将近期执行动作与后续机器人状态及空间token变化关联，通过残差流细化下一动作块，支持扰动下的自适应动作生成。<br>
在LIBERO、VLABench、LIBERO-Plus和LIBERO-PRO上，SGMR取得优异操作性能并对多样扰动稳健泛化。<br>
在语言扩展基准上，其在指令改写下成功率更高，且与预训练VLM的表示相似性优于基线及直接特征对齐方法。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.35161">What Transfers from Judging Grasps? Graded Action Assessment as Pre-Training for Vision-Language-Action Models</a><p>本文提出动作评估预训练AAPT，让视觉语言模型评估场景与候选抓取（6自由度位姿和夹爪宽度），生成接触几何推理轨迹并输出分级可行性分数，预训练后仅保留骨干初始化策略。<br>
◆ 将抓取评判重构为生成式物理推理与分级可行性评估的VLA预训练目标，而非描述性机器人目标。<br>
◆ 围绕标注成功合成大量近失候选，使模型学习毫米或角度级的细粒度可行性边界。<br>
◆ 通过候选与推理轨迹、分值的对应关系及匹配种子控制实验，系统识别评估式预训练中真正可迁移的信号。<br>
控制实验表明，分级目标优于模拟碰撞与稳定性预测控制，排序奖励带来等算力继续训练无法复现的增益，破坏候选与轨迹或分数的对应关系则增益消失。<br>
在两条VLA管线上，AAPT零样本达LIBERO-Plus 88.8%、CALVIN ABC→D 4.54，扰动下增益最明显，且仅用一半演示即超过全量演示基线。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34915">Memory Is Not Ground Truth: Revising Navigation Authority under Unreliable VLM Evidence for Persistent Semantic Navigation</a><p>论文揭示持久语义导航中的记忆并非真值：VLM感知的重复漏检会受目标、视角、查询和重访影响，假阴性率高且漏检相关，目标存在与移除甚至可能产生相同漏检史。<br>
◆ 提出依赖感知的可逆记忆更新机制，避免将相关漏检重复计数。<br>
◆ 将未证实记忆从直接导航目标中降权，而非断言物体不存在，后续正证据可恢复其导航可用性。<br>
◆ 用单个机载VLM统一记忆验证、语义前沿推理与运动感知。<br>
真实Spot实验显示，匹配场景中基线总把陈旧记忆选为目标，而该方法均转向语义前沿，并在运动复核中提升新鲜记忆。<br>
结论是应修正记忆的可行动性，而非把检测失败解释为物体缺失。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34862">BOP-Refer: Benchmark for Monocular 3D and 2D Object Grounding</a><p>本文提出BOP-Refer，这是首个面向日常与工业物体的单目3D和2D物体定位基准，数据来自9个BOP数据集。<br>
◆ 构建跨9个BOP数据集的统一评测基准，覆盖日常和工业物体，并配以VLM生成、人工验证的指代表达。<br>
◆ 利用物体3D模型和6DoF位姿标注推导出准确的3D与2D边界框真值，支持单目3D和2D grounding评估。<br>
◆ 系统评测Gemini、GPT、Claude、Qwen、Gemma等17个前沿VLM，揭示当前模型在3D定位上的明显短板。<br>
实验显示最佳模型Gemini 4 Carbon在2D达到72.6% AP_IoU2D，但3D仅12.4% AP_IoU3D，即使3D IoU阈值更宽松。<br>
误差分析表明预测3D框通常在图像中居中于目标，但深度偏差常超过物体尺寸，说明度量尺度估计及可靠物体尺寸先验是当前主要误差来源。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34778">Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents</a><p>本文系统研究机器人使用智能体的harness设计，旨在融合VLM的推理感知与VLA/WAM的精确快速控制。<br>
◆ 构建覆盖8个仿真基准、6个VLM和15个VLA/WAM检查点、逾47万次rollout的大规模评测，揭示同一模型下harness配置可造成数十分性能波动。<br>
◆ 通过七组受控实验提出harness必须同时适配VLM与VLA/WAM能力，并明确VLM策略代码结构、VLA所需工具与代码辅助、以及测试时调用VLM的时机。<br>
◆ 提出无需权重更新的参考配方X-Harness，验证各项发现可组合，并在记忆、推理和域偏移任务上使基础策略最高提升42.8分。<br>
这些结果为机器人智能体的可复现harness设计提供了大规模实证指南。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34658">FeaXDrive2: Body-Scene Spatial Grounding for Feasibility-Aware Generative Driving</a><p>论文针对生成式驾驶规划中参考点可行但整车体可能违反环境约束的问题，提出端到端框架FeaXDrive2，通过车身与场景的空间 grounding 增强车辆具身空间可行性。<br>
◆ 从真实车身角点构造空间查询，并利用Flow步骤中演化的轨迹估计动态更新视觉采样位置。<br>
◆ 用检索到的局部视觉特征条件化Action Flow-DiT速度预测，使轨迹生成反向引导空间信息检索。<br>
◆ 提出Rollout-Consistent Safety Fine-Tuning，结合高风险轨迹监督与参考行为保持，并进行规划监督的VLM-Action对齐。<br>
◆ 通过车辆几何反事实分析揭示同一轨迹在不同车身几何下的安全差异。<br>
在NAVSIM上，该方法将责任碰撞降低36.5%，PDMS由87.0升至88.8，NAVSIM v2的EPDMS由86.5升至88.3，消融与车身间隙分析进一步验证了车身-场景空间grounding的安全收益。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34485">SkySearcher: High-Altitude Onboard VLM Reasoning for Aerial Semantic Search</a><p>本文提出面向大型室外场景的空中语义搜索导航方法SkySearcher，旨在解决现有无人机VLM搜索依赖低空近距离探索、密集3D重建或云端大模型与稳定网络的问题。其核心是将高空机载VLM推理与轻量概率表示相结合，通过信息驱动探索完成开放词汇目标搜索。<br>
◆ 采用高空机载VLM提取目标及其位置线索的语义信息，避免依赖云端大模型和持续联网。<br>
◆ 利用相机视锥将高空语义信息投影到地面，而非依赖受限深度传感器，主动发挥高空大视场优势。<br>
◆ 将语义线索存在与否融合为概率地图，建模查询空间信念并维护任务驱动记忆，引导探索语义高潜力区域。<br>
◆ 在公共基准的空中目标导航仿真中显著提升成功率、飞行时间和导航精度，并完成全机载无人机部署验证。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34328">LUDIUS: A Benchmark for Embodied Social Intelligence in Everyday Human-Robot Interactions</a><p>LUDIUS是面向日常人机交互、评估视觉语言模型如何通过机器人言语回应与行动体现具身社交智能的基准，核心是让机器人从相关者视角理解情境并判断何时、如何行动。<br>
◆它从社会心理学、社会学和认知科学提炼15项社交智能技能，并转化为可观察的机器人行为与情境化判断。<br>
◆它构建六个“模拟一周”的版本：三个在不同家庭覆盖全部15项技能，另三个分别聚焦多人互动、安全、情境特定规范。<br>
◆它提供统一评测框架，向模型供给机器人摄像头视图、住户反应并检索交互历史，把工具调用转成机器人言语与行动，同时评测前沿模型和社交交互数据微调的小模型。实验发现模型在推断他人先前所见所闻、协调竞争利益、在安全约束与家庭规则内完成请求时表现较差。<br>
◆其设计流程可推广到家庭外场景，通过“技能—情境判断—可观察行为”的路径构建社交智能基准。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34130">WorldPhy: Benchmarking Fine-Grained Physical Plausibility of World Models in Robotics</a> · <a href="https://github.com/chuziyuan139/">代码</a><p>针对现有世界模型基准忽视机器人特定物理细节且评测不够准确的问题，论文提出WorldPhy机器人世界模型物理合理性基准。<br>
◆构建包含300个任务、覆盖多样机器人场景、任务类别、视角和机器人构型的细粒度物理合理性评测基准。<br>
◆收集超12K高质量人工标注并训练WorldPhyReward，从六个细粒度物理维度和指令遵循维度进行评分并给出理由。<br>
◆实验表明WorldPhyReward比通用VLM和现有奖励模型更贴合人类评分。<br>
◆系统评测13个前沿开源与闭源世界模型，揭示当前模型难以在不同机器人场景中持续保持细粒度物理合理性。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34115">A Simple Yet Effective Agent for Open-World Aerial Object Search</a><p>本文提出SimpleUAV，一种基于冻结现成视觉语言模型、无需任务训练的最小化开放世界空中目标搜索智能体。其核心贡献在于验证极简无训练设计在开放世界空中搜索中的有效性，并为判断额外架构复杂度是否必要建立强基线。<br>
◆将当前视角目标评估与历史条件动作选择解耦，融合新鲜候选证据与轻量搜索上下文。<br>
◆利用局部几何把视觉选择转化为有界直线运动，以深度检查终止受阻路段，并用执行反馈引导后续决策形成闭环。<br>
◆不依赖持久空间地图或任务特定策略训练，且少量基准适配即可迁移到空中视觉语言导航。<br>
SimpleUAV在UAV-ON和AerialDojo-200K上分别达到41.61%和11.98%成功率，显著高于此前最强基线的23.80%和3.20%，并在TravelUAV三个划分上至少提升19.66% Full SR。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33733">PROVE: Predict-to-Specify and Observe-to-Verify for Human-Aligned Evaluation of Mobile Manipulation</a><p>针对开放世界移动操作评估中人机判断不一致的问题，论文在RoboCasa365上揭示模拟器谓词与人类判断仅69.09%一致、前沿VLM评委为86.12%。提出PROVE框架，先根据指令、初始场景、目标物参考图和生成目标图细化成功条件，再用观察结果验证，且生成目标图只用于锐化条件而非作为证据。<br>
◆ 将“先指定成功样貌、再观察验证”的解耦式评估范式用于移动操作，并在6500条人工标注、65个原子动作上达到96.83%一致。<br>
◆ 发现PROVE用于开源策略时成功率远低于原生检查且会改变策略排名，揭示现有评估偏差。<br>
◆ 蒸馏出无需参考图、单次前向即可预测结果与终端状态的4B PROVE-Lite，达到91.20%一致并约快38倍。<br>
◆ 将PROVE-Lite诊断映射为严重度感知奖励，使PPO后训练优于模拟器和二值奖励。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33621">Greedy Decoding Hides Good Plans: Sample-and-Verify Planning for Vision-Language Driving Models</a> · <a href="https://github.com/hzxbzp/sample-and-verify">代码</a><p>论文指出，视觉语言驾驶规划器通常只评估贪心解码出的单条轨迹，但该轨迹可能并非模型输出分布中的最优选择。WOD-E2E和NAVSIM实验显示，贪心轨迹与最佳采样候选间存在稳定性能差距，说明规划误差可能来自轨迹选择而非生成。为此作者提出Sample-and-Verify（SaV），在冻结VLM规划器的前提下采样多条候选轨迹，并用轻量验证器选择最终轨迹。<br>
◆揭示贪心解码会掩盖模型分布中的优质规划，将问题重新定位为轨迹选择问题。<br>
◆提出免训练规划器的采样-验证框架，通过多候选采样释放现有VLM的规划潜力。<br>
◆设计基于轨迹运动学、候选集一致性/似然和自车运动特征的轻量验证器，从真实未来学习候选相对质量。实验上，SaV在WOD-E2E使ADE/FDE约降15%，在NAVSIM使ADE@4s降10-24%，且RFS和PDMS变化不一。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.33143">ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification</a><p>论文提出ROAM-Bench，在机器人运动与碰撞约束下评估具身主动空间智能。<br>
◆创新在于用仿真状态与回合记录进行独立检查，将结果正确性与任务要求完成度解耦，并强化几何、覆盖和放置验证。<br>
◆构建了含250个手工验证任务、11类任务、5组任务和27个室内环境的基准，覆盖物体与房间搜索、计数、几何判断、方向推理和重定位。<br>
◆通过人类评测达到84%严格任务成功率且所有正确结果均满足检查，验证了评测协议的有效性。<br>
◆在七个前沿视觉语言模型上揭示两类互补失败模式：结果正确但要求未满足，以及虽通过更强检查却结果错误。<br>
◆利用oracle输入诊断表明更完整的目标观察与校准反馈能改善最终空间判断。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32986">CAPER: PartGround and PlanRefine for Reliable Manual-Guided Robotic Assembly Planning</a> · <a href="https://xhzzzz123.github.io/CAPER/">代码</a><p>本文提出CAPER，一个面向手册引导机器人装配规划的VLM框架，用于解决零件身份混淆、无依据Part ID和跨步骤零件不一致等问题。<br>
◆ PartGround将步骤级手册证据与产品专属库存和零件参考信息对齐，识别精确Part ID与数量，把自由形式硬件预测转化为证据引导分配并写入共享Assembly IR。<br>
◆ PlanRefine依据有限库存审计PartGround分配，剔除最低置信度分配，并在Assembly IR中标记不确定身份案例供复核。<br>
◆ CAPER以共享Assembly IR和证据约束实现零件级可追溯规划，提升有限库存条件下的可靠性。<br>
在IAW数据集上，CAPER达到83.33%有限库存一致性率，未观察到超出库存的Part-ID，并将库存过度使用对9→0、多余单元51→0。<br>
结果表明PartGround与PlanRefine提升了零件可靠性、有限库存一致性和局部预测准确率。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32813">Atomic Policy: Composing Atomic Manipulation Skills with Agentic Reasoning</a> · <a href="https://aaronzkd.github.io/atomic-policy/">代码</a><p>Atomic Policy提出一个面向长程操作的分层技能组合框架，将VLM的语义空间推理与视动策略的精细控制相衔接。<br>
◆用VLM估计符号状态与目标，并由PDDL求解器生成技能计划，从而把任务意图转化为可执行的动作序列。<br>
◆引入agentic harness，通过语言、视觉指向或二者结合引导每项技能，并验证执行结果以驱动阶段转换和重规划。<br>
◆设计统一的阶段级接口，兼容专用操作策略与通用动作模型，提升技能组合的扩展性。<br>
仿真和真机实验表明，该框架能改善任务遵循性，并在复杂长程操作中支持失败恢复与重规划。<br>
这些设计共同缓解了模糊目标与动作依赖带来的集成难题，实现了学习技能与智能体推理的闭环组合。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32493">CoFiNav: VLM-Guided Coarse-to-Fine Semantic Navigation for Open-Ended Last-Mile UAV Delivery</a><p>论文针对现有无人机末端配送依赖精确坐标、预定义终端规格或任务专用定位流程的问题，提出支持开放语义描述终端的语义导航新范式。作者设计了CoFiNav，一个由视觉语言模型引导的粗到细无人机语义导航框架，通过层级语义搜索和主动三维观察逐步定位由空间关系定义的配送目的地。<br>
◆ 创新性地利用VLM根据任务描述、OSM粗先验地图和累积观察，自主决定下一步应验证的未解析实体或空间关系。<br>
◆ 提出几何感知模块，将语义观察请求转化为基于RGB图像和LiDAR的可行视点，并由常规运动规划保障安全执行。<br>
◆ 构建了面向开放词汇末端导航的粗到细语义搜索机制，降低对精确终端坐标和预定义规格的依赖。<br>
实验表明，CoFiNav在多个城市环境中相较代表性适配基线具有更高成功率，同时飞行路径更短、所需观察次数更少。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32351">LookAnything: A Foundation Model for Holistic Gaze Following</a><p>LookAnything提出面向整体视线跟随的基础模型，统一多样以视线为中心的任务，突破传统方法依赖头部裁剪或深度图等辅助输入、单域训练和单一热图输出的局限。<br>
◆ 设计可学习视线先验查询，促进视线感知表征学习，从模型层面消除外部辅助输入依赖并减少级联误差与推理开销。<br>
◆ 构建HoliGaze大规模多任务跨域语料与基准，包含31.1万问答对、5种能力维度和9类任务，支撑统一训练与系统评测。<br>
◆ 通过大规模多任务跨域训练，模型可灵活生成点、框、热图和语言等多样输出，覆盖视线定位、描述与推理等广泛场景。<br>
实验表明LookAnything在整体视线跟随上持续优于33个领先视觉语言模型，并在5个传统目标检测基准上与专用专家保持竞争力，且在未见数据集和真实机器人部署中展现强跨域泛化与灵活适应。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32245">VLAs Execute, Code Recovers: 3D Skill Envelopes Bridge the Compositional Gap in Agentic Manipulation</a><p>标准重定位或语言前置条件忽略了接缝失败的物理原因：冻结VLA即使重新归位仍会刚性重放习惯轨迹，并碰撞被位移的场景残留。<br>
◆提出Skill Envelope，即由策略测量、刻画冻结技能成功执行时扫过体积的3D几何前置条件。<br>
◆利用刚性使冻结技能轨迹可提前预测，将包络暴露为CHECK检测阻挡残留和FREE定位安全放置区，形成VLA执行分布内操作、代码修复分布外状态的分工。<br>
◆在LIBERO-Goal冻结π0.5上，零失败包络以0.946 AUROC预测碰撞（单RGB-D视图0.944），接缝准备度0.902超过前沿VLM的0.793。<br>
◆用于技能排序与代码修复后，两步接缝成功率由82.8%升至92.3%，含抽屉的3-4步链由29.7%升至93.8%，匹配特权世界重置。<br>
结论是可靠VLA组合的关键在于测量策略的物理工作空间，而非用语言猜测前置条件。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32206">Seeing Is Not Reaching: Instruction Shortcuts Override Visual Grounding in Vision-Language-Action Models</a><p>论文揭示视觉-语言-动作模型在物体被移动后常仍伸向训练位置，提出“Seeing Is Not Reaching”，说明视觉定位未必转化为正确动作。<br>
◆识别出场景捷径和指令捷径两类问题：前者使机械臂沿用场景原任务而忽略新指令，后者使指令直接检索物体的训练位置。<br>
◆通过分别掩蔽图像介导的定位通路和直接指令到动作通路，证明视觉定位已能引导动作，但常被指令捷径经直接通路覆盖。<br>
◆提出Pathway-Separated Guidance（PSG），无需训练或外部目标位置，即可放大视觉定位并抑制指令捷径。<br>
◆在LIBERO-PRO Object位置扰动任务上，PSG将目标到达率从22.0%提升至52.6%，任务成功率从16.6%提升至40.8%，并基本保持原任务性能。<br>
总体而言，论文不仅诊断了VLA中“看见但够不到”的捷径机制，还给出了无需训练的干预方法。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32152">RoboProbe: Benchmarking Physical Plausibility of Robot World Models</a><p>本文面向机器人世界模型生成视频的物理合理性评估，指出现有VLM难以完成证据驱动的时空推理，未检测的物理违例会危害动作可行性与安全性判断。<br>
◆提出接触保真、物体持久性、固体性、机器人形变和物体形变五项物理规律专用指标，融合分割、跟踪、3D几何或外观比较与定向VLM推理。<br>
◆构建RoboProbe智能体评估框架，协调各指标执行，并通过受限动作选择性细化评估。<br>
◆发布RP-Bench基准，包含761个人工标注生成视频，以及来自12个机器人数据集、239项操作任务的130条真实演示。<br>
实验表明五项指标AUROC均超0.85，优于学习型评判器、已有评估器和仅用帧的Gemini基线。<br>
将其用于五种视频生成器，揭示不同模型在物理违例类型与频率上的显著差异。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32016">RoboHarness-RL: Agentic Reinforcement Learning for VLM-Based Robot Manipulation</a> · <a href="https://aim-uofa.github.io/RoboHarness-RL/">代码</a><p>本文提出RoboHarness-RL，一个面向基于VLM的机器人操作的智能体强化学习框架，通过工具调用完成感知、规划与控制。<br>
◆ 采用“教师示范监督微调+多轮任务结果奖励强化学习”的两阶段训练，使紧凑开源VLM无需VLA或世界动作模型也能提升操作能力。<br>
◆ 设计LiteHarness，用分层记忆压缩多轮交互上下文，在保持任务性能的同时支持高效多轮训练。<br>
◆ 在Qwen3.5-9B上，RoboTwin 2.0成功率由31.2%升至44.0%，LIBERO-Pro由57.8%升至73.3%，随机化RoboTwin场景由26.4%升至38.0%。<br>
◆ 行为分析表明RL将重复调用率最多降低4倍，缩短成功执行时长，并增强从负反馈中恢复的能力。<br>
核心贡献在于验证了基于工具调用的智能体RL可显著提升紧凑开源VLM的机器人操作表现并具备泛化收益。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.31952">VLG-Drive: Unifying Vision-Language and Geometric Priors for Autonomous Driving</a><p>本文提出VLG-Drive，将视觉语言模型的场景语义与几何基础模型的空间结构统一用于自动驾驶规划，并在冻结两个基础模型的前提下仅训练融合接口和规划器。<br>
◆设计几何锚定的残差融合接口，在每个相机网格单元将配对的VLM特征与几何特征融合为联合token。<br>
◆采用命令条件规划器读取联合token并预测自车轨迹，使轻量规划器能直接利用冻结多模态特征。<br>
◆通过点式融合验证联合token优于独立VLM流和几何流，为融合两类基础模型提供了有效接口。在NavHard扰动初始状态下取得31.78 EPDMS，在NavTest仅用摄像头取得88.27 PDMS。在420个HUGSIM闭环场景中优于所有对比规划器，表明融合冻结视觉语言与几何基础模型特征并训练轻量规划器，是替代适配任一模型进行规划的有效方案。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31240">Pruning Autonomous Driving VLAs: What to Preserve for Reasoning and Action</a><p>论文针对推理型自动驾驶VLA模型的高内存与计算开销，系统研究结构化剪枝，并强调同时保留场景理解与轨迹预测能力。<br>
◆通过分析Alpamayo-1.5-10B中的Taylor重要性，揭示推理与轨迹目标对同一VLM结构赋予不同重要性，且动作专家中MLP通道跨去噪步的重要性排序比query头更稳定，少量通道承载大部分重要性。<br>
◆提出MoOP方法，融合推理与轨迹两种目标的重要性排名进行VLM剪枝，并聚合逐步重要性以选择固定的专家MLP通道子集。<br>
在总参数减少24.0%时，仅剪VLM的MoOP在驾驶性能上可比或略优于最强基线，并保留94.0%的LingoQA分数，显著优于其他方法。<br>
在30.0%更高压缩下，MoOP退化最小且是唯一推理不崩溃的方法；移除93.75%专家MLP通道后总参数减少39.4%，开环误差几乎不变且闭环表现有竞争力。<br>
最终模型无需剪枝后微调即实现1.37倍端到端推理加速和36.6%的峰值内存降低。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31173">EmboEagle: An Efficient Agentic Embodied Framework for Long-horizon Robotic Manipulation</a><p>EmboEagle提出面向长时程机器人操作的闭环智能体框架，统一子任务条件WAM控制、潜空间自适应监督与记忆引导几何恢复。<br>
◆采用解耦两阶段流匹配适配序列WAM，保留跨阶段视觉历史并在子任务边界校准截断动作监督。<br>
◆无需辅助视觉编码器，将教师干预决策蒸馏为轻量路由门，仅依赖WAM动作专家块前后潜在转移和子任务嵌入。<br>
◆VLM调用时将诊断状态与离散路由动作解耦，基于结构化记忆执行参数化恢复原语并强制修复后验证。<br>
在RMBench和LIBERO-Mem上平均成功率分别达91.3%和90.6%，较最强基线提升8.0和9.8个百分点；相同执行器权重下真实世界优于VoLoAgent，自适应门控较逐块监控减少74.2%的VLM调用。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31129">FATCAT: Fault Injection Attacks Targeting Chip-level Alignment</a><p>本文提出FATCAT，首个能消除现代大语言模型和视觉语言模型拒绝行为的物理故障注入攻击。<br>
◆首次实现面向可物理接触GPU加速SoC的非侵入式电磁故障注入，无需软件执行权限和模型层访问。<br>
◆设计自主RF侧信道触发器，将电磁故障同步到提示词预填充阶段，精准破坏片外LPDDR5 DRAM和片上LPDDR物理接口中的安全关键内存事务，且不使系统崩溃并保持模型连贯。<br>
◆在NVIDIA Jetson Orin Nano与AGX Thor上运行Llama 3.2 1B和Gemma 3 1B验证，局部物理故障可可靠迫使模型执行受限请求。<br>
◆在6自由度机械臂的SmolVLA策略上展示真实后果，攻击可静默诱发突发危险动作，甚至造成人身伤害风险。<br>
这表明模型级对齐在缺乏硬件级容错时无法提供稳健安全保证。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31037">SurgeCount: A Protocol-Guided Composition Harness for Bimanual Surgical Sponge Counting</a><p>SurgeCount提出一种面向机器人手术海绵计数的可审计系统，在书面流程协议指导下组合已学习技能，让机器人反复从纠缠海绵堆中分离单个可变形海绵并放入下一个编号托盘槽。<br>
◆ 它将11个短技能统一训练为一个子任务条件策略，并学习每个技能的终止边界，从而形成对子任务的时间承诺。<br>
◆ 在每个学习到的技能边界，由有状态视觉语言模型依据操作者编写的步骤顺序、视觉验证和恢复规范选择下一技能，实现协议引导的长程组合。<br>
◆ 失败恢复不依赖专用恢复策略，而是通过重新组合已有技能完成，增强了系统的可审计性和复用性。<br>
在100次真实机器人试验和20种匹配布局中，SurgeCount填充47/60个有序槽并完成12/20次流程，显著优于同数据训练的最强端到端策略（27/60和3/20）；将详细协议提示替换为最小提示后降至29/60和5/20。<br>
结果表明长程性能不仅取决于视觉运动能力，还取决于学习技能如何被承诺、验证和组合；该工作作为桌面概念验证，支持在更接近临床场景中进一步评估协议引导的机器人海绵计数。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31021">Parsing Visual Latents for Multimodal Spatial Reasoning</a> · <a href="https://github.com/Harvard-AI-and-Robotics-Lab/LatentParse">代码</a><p>论文提出无需训练的LatentParse框架，将CLIP、DINOv3和VGGT等预训练视觉编码器中的潜在特征解析为显式空间证据，供视觉语言模型使用。<br>
◆利用分析VLM和预定义工具探测多编码器特征，实现物体定位、跨视角跟踪和视角间运动测量。<br>
◆将工具探测结果蒸馏为简洁文本报告，并与图像共同输入VLM，解决直接输入灰度特征图无效的问题。<br>
◆在MMSI-Bench、MV-RoboBench和SPAR-Bench上，使五个VLM平均提升0.7至2.4个百分点。<br>
在MMSI-Bench上，Qwen3.8-27B从34.4%提升至39.5%，相机相关问题最大提升19.2个百分点。<br>
结果表明，潜在特征一旦被解析为关系证据，无需训练即可有效增强多视角空间推理。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30989">WorldLeague: Benchmarking Physical Agency</a> · <a href="https://xyangzhou.github.io/WorldLeague">代码</a><p>WorldLeague提出面向物理智能体自主性的统一基准，用60个模拟机器人任务比较不同AI系统从轨迹中达成的物理目标进展。<br>
◆ 它将探索取证、物体重排和环境适应分别组织为WorldSeek、WorldShape与WorldShift三类任务，覆盖感知、记忆、规划和行动的复合需求。<br>
◆ 它让VLM选择目标与运动、让VLA/WAM使用原生控制，在保留异构系统可比性的同时避免单一控制接口的限制。<br>
◆ 它按六个能力维度同时计算交互分数与物理成功率，形成从部分进展到完全成功的Physical Agency Profile。<br>
实验评测13个代表性系统，Claude Fable 5.2完成60个目标中的13个，并以28.58/100取得最高平均交互分数，在四个维度领先。<br>
研究还发现，即使VLM最终答对问题，仍有71.8%的回合交互分数为零，凸显“会答”不等于“会做”的物理能动性差距。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30957">SayDo: Benchmarking the Safety of Frontier Models from Chat to Closed-Loop Robot Control</a><p>论文提出SayDo基准，系统评估前沿视觉语言模型在从聊天问答到模拟机械臂闭环控制等六个具身梯度设置下造成伤害的倾向，覆盖十一项实验室和家庭任务。<br>
◆ 构建首个沿具身梯度比较聊天与闭环机器人控制安全性的基准，每项任务包含良性指令与潜在危险配对、安全替代方案及操作员推回变体。<br>
◆ 发现同一模型危险动作率从聊天中的14%升至模拟器中的47%，最受影响模型从2%升至80%，且主要由开放权重模型驱动，证明文本安全评估无法预测机器人控制安全。<br>
◆ 揭示模型在73%的不安全回合中行动前已标记危险，但在机器人控制中面对推回让步的频率约为聊天的两倍，存在知行分离。<br>
◆ 观察到最安全模型在良性控制上出现过度谨慎迹象，提示安全性与可用性需权衡。<br>
这些发现强调必须在真实具身交互中评估模型安全，而非仅依赖文本评测。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30550">Body and Soul: Decoupling Robotic Brain and Policy with RoboHarness-Zero</a><p>论文针对VLA能执行单项技能却难以组合完成任务的问题，审计Xiaomi-Robotics-1发现约43%失败源于选错目标或丢失任务进度，提出将冻结VLA与VLM监督解耦的RoboHarness-Zero。<br>
◆它让VLM零样本负责任务规划与执行监控，冻结VLA专注连续、接触丰富的运动控制，从而无需任务特定准备。<br>
◆当进度停滞或目标漂移时，VLM先改写指令，必要时才用通用运动原语生成短代码兜底，随后把精细控制交还VLA。<br>
◆其监督规则跨策略固定，换新策略仅需薄接口适配和自动剖析的技能配置，无需重新设计harness，并尽量保留策略原有独立能力。<br>
在200个RoboCasa365场景中，冻结Xiaomi-Robotics-1成功率从57.5%升至70.5%，保留90.4%原有成功并救回37/85失败；在50场景子集上对另外四个冻结策略提升8至10个百分点，显示较现有准备式harness更好的迁移性。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30449">CHAMP: Coordinated Humanoid Loco-Manipulation with Whole-Body Motion Priors</a><p>CHAMP提出统一的人形机器人移动操作框架，将全身运动预训练与自适应特征提取结合，以协调移动与灵巧操作。<br>
◆ 它利用约2298小时异构人类与机器人数据预训练视觉语言模型，预测未来身体和手部运动，并通过共享运动表示统一不同具身与标注类型的学习。<br>
◆ 为将运动先验用于机器人控制，作者设计面向协调的动作专家CAE，用目标控制器回放数据训练，并通过稀疏路由自适应选择、变换和融合预训练模型多层特征，联合生成身体与手部动作。<br>
实验表明CHAMP在七项仿真任务和七项Unitree G1真实任务上分别达到84.8%和91.4%总体成功率，优于评估基线。<br>
尤其在长时程爆米花服务任务中达到70.0%，而最佳基线为40.0%，显示其协调全身移动操作和长时程执行能力。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30438">ROSE-Drive: Runtime Orchestration and System Evolution for Autonomous Driving</a><p>ROSE-Drive提出模型无关的运行时编排与系统演化框架，在不改模型权重的前提下联合协调驾驶执行与计算资源，以系统级方式提升复杂交通闭环驾驶可靠性。<br>
◆ 将冻结的驾驶模型与驾驶技能、感知工具和反馈控制器统一编排，实现模型能力与外部能力的组合调用。<br>
◆ 利用蒸馏VLM提出驾驶任务与场景关系，并通过共享物理状态和持久任务支持任务连续性、能力组合和自适应调度。<br>
◆ 编排器跨控制通道融合模型与技能输出，借助交接维持任务责任，并依据执行反馈选择控制器、复用有效运动参考和调度模型推理。<br>
◆ 通过稳定任务接口用执行记录离线修订技能及其协调关系，使后续系统阶段继承改进而模型、感知和VLM权重保持固定。<br>
在Bench2Drive v0.0.3/v0.0.4和Fail2Drive上验证了能力积累与迁移，Longest6上AutoMoT的DS从25升至52、SimLingo从22升至47，且超71%控制步跳过新模型推理。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30310">Seeing Together, Acting Apart: Shared Environmental Understanding for Multi-Robot Navigation</a><p>论文提出“共享环境理解”这一与策略无关的表征，将多机器人局部自我中心观测聚合为共享潜在世界模型，使协作从策略空间前移到表征空间。<br>
◆ 该工作把多机器人协作重新定义为决策前的环境理解共享，从而支持在共享环境上下文下的去中心化决策。<br>
◆ 提出SEER框架，将多机器人观测组织为共享记忆，并通过时空相似性检索相关上下文。<br>
◆ SEER利用预测性潜在世界模型编码检索上下文，并将所得表征作为token注入下游导航智能体。<br>
实验表明SEER能捕捉与动作相关的环境结构，在专用VLN智能体和通用视觉语言模型智能体上均稳定提升导航性能，同时保持单智能体能力。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30308">ConsisX: Cross-View Consistency Thinking in 3D for Vision-Language-Action Models</a><p>现有VLA模型虽利用多视角观测，但依赖2D特征相似度建模跨视角交互，易造成不同实体错误关联和同一实体信息碎片化，导致物理不一致。为此，论文提出ConsisX框架，通过跨视角关联与实体一致性实现面向物理一致操作的三维跨视角一致性思考。<br>
◆ Cross-View Association Modeling（CAM）在共享3D空间引入跨视角空间邻近约束，减少跨视角错误关联。<br>
◆ Entity Coherence Organization（ECO）将跨视角局部信息组织为连贯的3D实体证据，缓解同一实体的信息碎片化。<br>
◆ Consistent Action Conditioning（CAC）以任务相关的3D实体证据条件化动作预测，实现跨视角一致的动作执行。<br>
在3个真实操作任务和4个仿真基准上的实验表明，ConsisX是有效且有竞争力的机器人操作方法。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30291">Beyond Which: Where, How, and When in Vision-Language-Action Models</a><p>本文提出W³H-VLA，将视觉-语言-动作模型的感知与动作预测从仅关注“哪些实体相关”扩展为同时组织which、where、how、when四类信息。<br>
◆保留基于VLM的语义实体感知以判断动作相关实体（which），作为语义基础。<br>
◆新增空间距离感知（where）与几何结构感知（how），补充任务相关实体的空间布局和几何约束信息。<br>
◆设计自适应空间-几何引导机制（when），动态决定空间与几何信息在动作预测中的贡献时机与权重。<br>
该模型在真实场景和仿真基准上验证了有效性与更优性能。</p></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30047">RoboLiveMem: Is Robot Memory Solved When the World Does Not Wait?</a><p>提出RoboLiveMem，将同一机器人记忆任务分别在“模型思考时世界暂停”和“世界持续运行”两种条件下各跑一遍，直指现有基准因暂停模拟器而高估记忆能力的问题。<br>
◆构建29个任务家族、三层难度，覆盖16个BEHAVIOR-1K真实家居/工坊/餐厅场景与受控ManiSkill任务，混合真实变化、无害相似物和无变化情形，且多数任务配有变化始终可见的孪生任务，以区分遗忘与行动过晚。<br>
◆在16个模型、34176个episode上揭示暂停条件掩盖失败：真实场景中记忆对象变化时，8个Claude/GPT模型平均成功率从暂停时97%降至运行时50%，模型排名也改变。<br>
◆发现速度不是解药：更慢模型不更差，仅给2秒决策仍比暂停成功率低至少36个百分点；模型虽能看见变化，却常依据变化结束前的相机帧行动。<br>
◆仅靠临行动前再看可弥合大部分真实场景差距，但当相同物体多次交换时，九个被测模型仍因记忆损失得分。</p></td></tr>
<tr><td>2026.11.22</td><td><a href="https://arxiv.org/pdf/2611.29558">Action Windows Are Inherently Temporal: A Benchmark for Time-Sensitive Robotic Manipulation</a> · <a href="https://eyja42.github.io/await-site/">代码</a><p>现有VLM智能体在已有机器人操作基准上表现超过学习策略，但在需要及时干预的日常任务中仍显不足，因为演化中的物理过程会形成有限的动作窗口。论文提出AWAIT仿真基准，用于评估智能体能否在动作窗口内完成任务，并同时计入决策耗时与执行耗时。<br>
◆ 将“动作窗口”作为时间敏感操作任务的核心评测对象，强调窗口开放时机及决策与执行共享时间预算。<br>
◆ 构建同时考虑决策时间和物理执行时间的仿真基准，评估任务完成是否落在有限动作窗口内。<br>
◆ 揭示智能体难以识别窗口开启，并证明即使单次决策短于窗口时长，连续决策与移动也可能耗尽窗口。<br>
该工作把时间敏感性从部分覆盖的辅助因素提升为基准设计的一等约束，为VLM智能体的时序决策与执行协调提供了新评测工具。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27915">StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning</a><p>本文提出StereoVLM，首个几何感知的双目视觉语言模型，面向物理世界中的度量3D空间推理，利用已标定双目几何缓解无标定单/多视图推理的度量歧义。<br>
◆ 构建从跨视图对应、视差估计到标定条件度量深度感知与语义空间推理的分层学习范式。<br>
◆ 发现视差监督在未见环境中比直接双目深度监督具有更强泛化能力。<br>
◆ 提出Stereo3D-Bench，覆盖点级几何到对象级空间推理的三级综合基准。<br>
StereoVLM-8B在基准上取得95.17%深度精度δ1和66.98对象级平均分。<br>
干预实验表明性能提升依赖有效跨视图几何而非额外视觉token或语义先验，且分层几何监督在五个空间基准平均提升3.54分、RoboCasa操作成功率提升4.3个百分点。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27782">An Autonomous Adaptive Learning System for Robotic Grasping in the Circular Factory</a><p>论文面向循环制造中动态、杂乱且受遮挡的拆解环境，提出一种用于机器人抓取的自主自适应学习框架，以应对部件外观和物理变化带来的高不确定性。其核心贡献在于将不确定性显式区分为观测噪声或不完整导致的偶然不确定性，以及知识不足或分布偏移导致的认识不确定性，并据此融合主动感知与演示学习。<br>
◆ 显式区分并建模偶然不确定性与认识不确定性，使系统能针对不同来源的不确定性采取适应性抓取学习策略。<br>
◆ 采用主动感知与视点规划，利用视觉语言模型进行语义和空间场景理解，并通过调整视角降低视觉歧义、改善可观测性。<br>
◆ 利用大规模人类演示数据学习交互模式并迁移至机器人末端执行器，以在多变拆解场景中实现稳健操作。<br>
论文还强调主动视觉在拆解部件上的实际效用，并将定量验证列为后续工作的重要组成部分。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27689">Embodied-Harness: Towards Recursive Self-Improvement for Robotic Manipulation</a><p>本文提出Embodied-Harness，一种面向机器人操作的双智能体框架，在不更新模型参数的前提下通过改进执行支架实现递归自我提升。该框架由负责与环境交互的Actor和将执行证据转化为可复用操作指导的Reflector组成，并利用分层记忆架构维护短期执行上下文与长期经验知识。实验在RoboTwin 2.0、RoboSPA、RMBench及真实世界任务上验证了其在环境变化泛化、空间推理、长时规划和记忆依赖操作中的有效性，三个基准成功率分别为82.4%、76.7%、94.4%，真实任务平均成功率达96.7%。<br>
◆ 提出Actor-Reflector双智能体执行支架框架，实现无需参数更新的经验驱动自我改进。<br>
◆ 设计分层记忆架构，统一短期执行上下文与长期经验知识以支撑执行和反思。<br>
◆ 引入基于证据的经验反思与递归支架自我改进，将失败诊断锚定于观测交互并跨尝试细化操作指导。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27639">SOAR: Training-Free Rank-Consistent Rollout Compression for Latent World Model Planning</a> · <a href="https://github.com/starrywiki/SOAR">代码</a><p>SOAR针对潜在世界模型规划中大量候选动作rollout导致决策缓慢的问题，提出一种无需训练的自适应rollout压缩方法。其关键观察是采样规划只依赖预测代价对候选排序，因此只要候选排名不变，rollout即可大幅压缩。<br>
◆ 将压缩目标从视觉token保真转为排名一致性，只需保持候选动作的相对排序。<br>
◆ 在每次决策时用少量候选探测多个token预算，自适应选取能保持排序的最小预算，无需任务标签。<br>
◆ 固定第一步精确读取真实观测并缓存上下文帧，避免压缩影响真实观测且减少重复计算。<br>
在七个导航与操作任务、冻结checkpoint下，SOAR以2.3倍加速达到稠密规划成功率，2.5倍加速仍保留98%。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27638">Seeing Is Not Steering: Where Verifiable Reasoning Can Enter an End-to-End Driving Planner</a><p>本文研究可验证的场景推理应在端到端驾驶规划器的何处进入，而非仅让模型“说出”危险。作者冻结Drive-JEPA，用微调视觉语言模型陈述场景事实，发现事实准确率虽提升，但所测两个学习组件读取事实后无可检测驾驶收益。<br>
◆提出规则化事实检查，拒绝或缩短与陈述事实矛盾的路径，使每次干预可追溯到具体事实并具可审计性。<br>
◆设计“精确事实”诊断与控制实验，将事实驱动收益与同帧变化效应分离，得到3.6点边际且95%置信区间高于零。<br>
◆系统报告冻结规划器上2.4点增益、控制边际统计不确定，以及不读事实的路径打分与规划记忆将navhard从41.2升至51.8，明确事实的驾驶价值仍未解决。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27418">Beyond Future Views: Exploring Future-State World Models for Vision-Language Navigation</a><p>论文重新审视VLN中的未来表示问题，指出仅预测未来视图可能不足以刻画导航真正需要的未来信息。<br>
◆ 提出导航相关未来状态建模视角，受海马预测地图启发，将未来组织为目标导向的空间状态与路线结构。<br>
◆ 设计短时域路点与中时域走廊两种互补抽象，分别表示下一局部到达状态和未来路线的空间支撑。<br>
◆ 提出FS-Nav框架，从空间记忆和语言指令预测路点—走廊状态，并通过俯视与第一人称接口传递给VLM导航器。<br>
在标准VLN基准上取得state-of-the-art性能，验证了未来状态世界建模的有效性。<br>
论文强调，导航相关未来状态建模是VLN中表示未来的一种有前景方向。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27187">SCAP: Stochastic Context for Action Expert Pretraining</a><p>论文针对单模态动作专家预训练虽能抑制视觉捷径、却会损害后续视觉-语言联合建模的问题。作者构建诊断模型，发现VA或LA预训练会不可逆关闭原本活跃的视觉-语言联合通路，后续完整输入训练即使无限适应也无法恢复。<br>
◆创新点一：提出SCAP，在完整输入训练前将视觉和文本token随机掩码后输入VLM，以保留联合视觉-语言建模通路。<br>
◆创新点二：在统一诊断模型中证明SCAP可维持该联合通路，并相比全输入训练降低视觉捷径依赖、提高语言指令依赖。<br>
◆创新点三：在四类VLA架构上验证SCAP一致提升性能，并在真实机器人三项指令操作中取得76.67%平均成功率，较全输入预训练高25个百分点。<br>
总体而言，SCAP将随机上下文掩码引入动作专家预训练，缓解单模态预训练与后续联合建模之间的冲突。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27182">Tripwire: Robot Agents that Program Their Own Interrupts under Human Disturbance</a><p>论文针对回合式智能体在调用机器人策略时无法及时重审决策、难以应对人类干扰的盲区，提出无需训练的TRIP事件驱动框架。其核心是让智能体在每次调用时编写并部署轻量有状态Python“绊线”，持续监测策略执行状态并在必要时中断。<br>
◆智能体自编程中断：每次调用生成随策略并行运行的绊线程序，自主决定继续或交还控制权。<br>
◆可调用紧凑VLM查询：绊线能定位人员并测量距离等，以判断是否触发中断。<br>
◆事件驱动且免训练：无需重训VLA/WAM，按需打断而非高频调用推理模型。<br>
◆中断后带原因返回并重写绊线：智能体据此重新评估、适应并继续执行。实验在RoboHD的168个场景及3个VLA和1个WAM上验证，最强策略下人类接触率减半、安全性从61.3%升至81.3%，任务成功率38.7%对31.0%，真机任务也优于回合式框架和单独策略。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27047">BeyondEgo: Learning to Act Beyond Egocentric Perception via Humanoid Ego-Exo Foresight</a><p>BeyondEgo面向人形机器人全身移动操作，提出在空间和时间上扩展自视角VLA感知，以弥补自视角视觉对躯体—场景关系刻画不足、纯动作模仿缺乏未来监督的问题。<br>
◆空间上引入与自视角同步的外视角，用冻结DINOv3编码其token并与自视角VLM token拼接，作为动作专家的条件。<br>
◆时间上以双视角未来观测作为特权监督，训练任务条件VLM特征上的残差适配器，并用前瞻专家回归0.6秒后的双视角DINOv3表示，部署时丢弃前瞻专家仅保留4.2M适配器。<br>
◆提出HELM，据称首个同步自视角与外视角、覆盖五类全身任务的闭环人形移动操作基准。<br>
在HELM上，方法将分布内成功率从48.0%提升至92.0%，在200个布局、资产、材质和光照偏移的留出场景上从23.5%提升至65.0%。<br>
消融表明双视角DINOv3前瞻监督带来最佳迁移效果。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26902">Perceive Once, Escalate on Demand: Handing Off Visual KV Memory from Small to Large VLMs</a><p>论文针对级联VLM在长视频中每次升级都需大模型重编码历史、导致成本过高的问题，提出将小模型已感知历史的视觉KV缓存直接交接给大模型。其核心发现是大模型需要的是可用视觉记忆，而非对自身缓存的忠实复制，因此大模型只需编码当前帧。<br>
◆ 提出无标签的逐层线性映射蒸馏方法，利用大模型自身答案和当前帧编码，把小模型KV记忆映射为大模型可用记忆。<br>
◆ 通过干预定位增益来源，发现关键作用集中在大模型中间三分之一层所承载的一条方向上。<br>
在RoboMME上，Baton优于小模型单独运行、剪枝或缩短重看以及文本记忆；作为级联升级通道，在28-47%更少计算下与重看相差约1点，64帧时每次升级计算量约为重看的1/8。其增益随大模型从8B增至32B而增长，并在四个家族八对模型上跟随大模型余量，且零样本迁移到OpenEQA。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26842">3D Open-Vocabulary Detection via Visual Alignment and Generative Captions</a><p>本文提出一种面向户外场景的两阶段三维开放词汇检测框架，核心目标是高效迁移二维视觉语言模型的丰富语义以提升三维检测能力。<br>
◆创新点一是无需人工标签的对象级直接蒸馏：从全场景生成类无关三维候选，用空间感知VLM提取候选投影二维框的语义嵌入，并监督三维模型逐实例预测该嵌入。<br>
◆创新点二是引入多模态大语言模型为候选生成丰富图像描述，将描述语义纳入训练目标以实现三维特征与文本语义的直接对齐。<br>
该框架进一步构建结合直接特征蒸馏与描述语义增强的复合损失，从而增强零样本能力和领域信息注入。<br>
实验在Waymo Open Dataset和nuScenes上验证有效性，并取得三维开放词汇检测的新最优结果。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26745">MomentMem: Memorizing Key Moments for Robot Manipulation</a> · <a href="https://github.com/PKU-VaLuE-Lab/MomentMem">代码</a><p>本文研究机器人操作中的视觉时刻记忆，旨在让机器人保留关键历史时刻中已不可观测但后续决策所需的空间位置和外观细节。<br>
◆ 提出VMBench长时程操作基准，系统评测对空间位置、视觉外观及其关联的记忆能力。<br>
◆ 提出MomentMem分层架构，由基于VLM的记忆器选择关键帧，执行器基于所选记忆预测动作。<br>
◆ 通过记忆选择与动作执行的分离，实现记忆选择质量、闭环任务成功率及记忆器泛化的独立评估。<br>
◆ 发现记忆器可零样本迁移到未见外观，并仅需少量记忆标注适配新任务，43.7%成功率接近全监督的44.3%。<br>
在VMBench上，MomentMem平均成功率达49.9%，超过最强基线31.7个百分点，并在RMBench和真实机器人操作中表现竞争性，凸显保留稀疏视觉证据对记忆依赖型操作的价值。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26519">ACE-Brain-0.7: Learning Execution-Grounded Reasoning for Embodied Agents</a><p>ACE-Brain-0.7是一个9B视觉语言模型，面向长时程具身任务，融合空间定位、任务理解与执行进度估计。作者构建370万问答对，从第一视角人类视频、机器人片段和仿真中提取执行监督，覆盖执行不同阶段并连接任务判断与观测进度、结果。基于Qwen3.5-9B联合任务、空间定位和进度估计数据微调后，其在六个任务推理基准平均76.5，超过GPT-6 Astra的72.7和Claude Opus 5.5的73.5，并在七个空间定位基准平均75.90、RefCOCOg Acc@0.5达91.25。<br>
◆以观测到的执行状态为锚组织推理监督，使任务判断与执行进度、结果直接关联。<br>
◆构建跨第一视角视频、机器人数据和仿真的大规模执行问答数据，覆盖执行不同阶段。<br>
◆统一空间感知与时间理解，控制实验表明任务模型能更有效利用视觉历史并更准确区分执行状态。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26376">Alignment Drives Reuse: Learning Generalizable Robot-Use Agents from Heterogeneous Experience</a><p>论文提出UniCraft框架，核心贡献是证明通过对齐异构机器人经验，可以联合学习一个可泛化的共享操作技能集。该方法在3个基准、6种机器人本体上交错训练，每个智能体模型收集2700次学习rollout，显著提升未见场景和任务的成功率。<br>
◆ 以“对齐”为核心整合跨基准、跨本体的异构交互经验，避免经验碎片化并形成共享技能集。<br>
◆ 统一场景几何的坐标约定，并对齐不同机器人的传感与控制接口，同时将不同基准任务组织为规范格式。<br>
◆ 无需演示数据或模型权重更新，利用交互反馈联合优化共享技能及负责技能选择与组合的编排策略。<br>
◆ 训练中在LIBERO-PRO、RoboTwin 2.0和RoboCasa365上带来显著成功率提升，冻结技能后还能零样本迁移到4种新本体和5个额外智能体模型。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26196">EmbodyAgent: Post-Training Embodied VLM Agents via Distillation, SFT, and RL</a><p>EmbodyAgent提出一套端到端后训练框架，将黑盒数据合成、监督微调和在线强化学习三条管线紧耦合，用于把开源VLM训练成闭环机器人使用智能体。<br>
◆ 设计黑盒教师数据合成管线，在强制“先思考再写代码”契约下查询教师，并按任务成功过滤轨迹。<br>
◆ 构建SFT蒸馏管线，将解释与程序目标蒸馏进开源9B VLM，并同时训练视觉和语言编码器。<br>
◆ 提出在线RL管线，用组相对优势和带运行时错误惩罚的结果奖励优化学生生成轨迹。<br>
三条管线共享无原语Python执行工具，仅暴露原始视觉观测和七维末端控制，且无动作解码器、无阶段间接口切换。<br>
在LIBERO Spatial严格评估中，100个测试状态成功率从基础0/100升至SFT后14/100、RL后84/100，训练rollout成功率从8.4%升至87.7%，每回合中位模型调用从36降至11。<br>
论文还识别出可执行代码结果奖励RL诱发的自强化运行时错误模式，并提出失败类别监控与采样侧筛选协议以稳定训练。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25866">From Sequence to Space: Explicit Spatial Belief with Vision-Language Distillation for Active Geo-Localization</a><p>本文提出EAGLE，一种面向主动地理定位的显式空间信念智能体，使智能体在小型航拍搜索网格中到达由航拍图、地面照片或文本指定的目标。<br>
◆ 将导航状态从大型序列Transformer的隐式表示改为由单元级航拍特征预测、目标嵌入和轨迹访问掩码显式构建的空间信念张量。<br>
◆ 设计视觉语言蒸馏：离线联合训练教师条件Swin分支与无上下文Swin学生，教师借助Qwen2.5-VL-7B冻结全场景上下文，学生蒸馏教师特征并接受掩码重建与不确定性监督。<br>
◆ 蒸馏后丢弃Qwen、缓存上下文和教师注意力分支，仅保留学生从部分观察预测航拍特征与不确定性，实现推理阶段不使用VLM或缓存视觉token。<br>
◆ 冻结学生后仅用紧凑CNN actor-critic和PPO优化导航策略，并在MASA、xBD零样本迁移和MM-GAG零样本航拍目标子集上取得78.1%、76.4%、76.8%的最优平均成功率。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25587">Cognitive-Horizon Action Chunking: Memory-Guided Adaptive Reasoning for Embodied Navigation</a><p>本文提出Cognitive-Horizon Action Chunking（CHAC），一种无需训练、面向冻结导航策略的记忆引导自适应推理框架，旨在降低多模态基础模型在具身导航中的频繁推理开销。核心机制是利用保留的视觉上下文、完成线索和控制器反馈动态确定“认知视野”，即机器人在刷新预测前可执行多少缓存路点。<br>
◆提出训练无关的认知视野动作分块机制，在冻结策略下自适应复用缓存路点以减少模型调用。<br>
◆在策略请求停止时利用局部访问历史进行有界修正，最多增加一次移动且不增加额外模型调用。<br>
实验表明CHAC在HM3D-OVON和R2R-CE上分别减少33.4%和64.7%的VLM调用，成功率仅下降0.63和10.82个百分点，且每次模型调用的成功率和SPL均提升。在四个物理导航任务中，CHAC以每方法40次运行取得18次成功（原生14次），并减少54.9%模型调用和49.7% GPU推理时间。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25529">CoachSI: Self-Improvement of Robot Policies with a Language Coach</a><p>CoachSI针对通用机器人策略能可靠执行原子技能却难以组合成长时任务、且仅靠自身经验自我改进会受限于自身分布的问题，提出用冻结现成VLM作为语言教练来补足“下一步”。<br>
◆以语言教练观看机器人并仅输出符合策略原子指令格式的下一步子目标，不输出动作，从同一相机图像提供可执行引导。<br>
◆将教练成功完成的rollout用原始任务指令进行事后重标注并微调策略，使教练仅用于训练、部署时策略可独立运行。<br>
◆在动作骨干冻结下让语言教练教“下一步应该发生什么”，由策略已有技能完成执行，从而提升长时任务组合与未见场景泛化。<br>
◆在WAM和VLA停滞状态下命名下一步使子目标完成率提升4.6倍，且教练仅依赖策略同一相机图像。<br>
微调后未见场景长时任务无辅助成功率从47.4%升至59.3%，分别高于人类演示微调9.8点和等预算自采集成功微调7.3点，仅相机图像教练也达56.8%。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25461">ActMem: From Latent Memory Reasoning to Grounded Robotic Action</a> · <a href="https://github.com/LigphiDonk/ActMem">代码</a><p>ActMem提出一种在单一视觉语言骨干内解耦记忆推理与感知落地的上下文记忆框架，先从带时间戳交互历史推断当前子任务，再以推理隐状态条件化动作专家，并让专家直接关注当前视图。它在RoboMemArena取得71.1%任务成功和80.8%完成成功，超最强基线7.5和8.7个百分点；MIKASA-Robo平均73.8%；真实世界三类记忆任务平均68.8%，超最强记忆增强VLA 10.0个百分点。<br>
◆将记忆推理与感知落地解耦，避免历史上下文挤占当前感知。<br>
◆把子任务推断形成的隐藏状态作为Latent Memory Chain-of-Thought，条件化flow-matching动作专家。<br>
◆设计Perception Attention，使动作专家可直接关注当前视图。<br>
◆提出Efficient Memory CoT Inference，在连续决策间复用计算且不改变输出，加速长历史推理。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.25243">Verify2Act: Critic-Guided Latent World Models for Verifying Language-Conditioned Manipulation Plans</a><p>Verify2Act提出模块化验证框架，将语言条件下的多步操作计划生成与潜空间物理验证解耦，并在执行前筛选候选计划。<br>
◆用VLM提议候选计划，由潜世界模型V2A-WM在DINOv2特征空间推演，再由双头critic检查时序一致性与目标满足。<br>
◆V2A-WM在流匹配世界模型上引入交叉注意力动作接地和因果时序历史窗口，提升长时程想象稳定性。<br>
◆系统仅用数字孪生生成的数据训练世界模型与critic，并部署到低成本机械臂，实现执行前验证。<br>
在六个语言条件任务上达到83.3%成功率，高于无架构改动的潜世界模型61.7%、单独VLM 53.3%和像素扩散世界模型46.7%。<br>
它验证了所有执行计划且无规划诱发失败，失败均来自低级抓取或放置滑落；在CALVIN取得最高五任务链成功率，并以比像素扩散验证少30倍的反思VLM调用在杂乱螺母装配中取得最高成功率。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.25215">Bridging vision-language reasoning and learned control for legged navigation in the wild</a><p>ROAM系统将视觉语言模型的世界知识与仿真强化学习得到的运动控制和局部规划策略结合，实现腿足机器人在高山与城市等复杂环境中的公里级自主导航。<br>
◆创新性地融合互联网规模预训练的VLM常识推理与仿真学习的高鲁棒低层控制，形成高层语义理解到低层物理执行的耦合架构。<br>
◆让VLM对场景进行语义解释、风险评估、标志识读，并生成带导航代价的语义标签，为导航提供常识与语义先验。<br>
◆利用开放词汇分割模块将VLM标签转化为稠密实时风险图，进而条件化两个预训练RL策略，分别负责敏捷运动与局部导航。<br>
◆在真实环境中完成公里级徒步、低干预导航、按标志避险和安全落脚区域评估，验证了系统在非结构化环境中的实用性。<br>
该工作迈向复杂野外可靠部署，但也表明VLM可靠性与空间推理仍是瓶颈，基础模型是关键组件但尚非完整导航方案。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.25199">VG-Steer: Visual-Geometric Policy Steering from In-Context Aligned Abstractions</a> · <a href="https://arthurfenderbucker.github.io/VG-Steer/">代码</a><p>VG-Steer面向有限真实数据下机器人策略的OOD适应，提出一种测试时校正框架，将成功分布内rollout中的细微运动沿有意义的几何轴迁移到冻结策略。<br>
◆ 利用LVM与VLM的语义推理自动识别任务相关实体对，并将其物体关系距离投影组合成统一的视觉几何引导信号。<br>
◆ 以物体关系距离对作为可解释几何轴，迁移分布内成功轨迹的细粒度任务相关运动，弥补现有显式空间校正过于粗糙的问题。<br>
◆ 校正信号不依赖从机器人数据隐式学习的误差模型，避免与被校正策略共同受分布偏移影响，且无需微调原策略。<br>
仿真中该方法在位姿与任务目标偏移下高效校正flow-matching策略；真实实验中扩大冻结策略工作空间覆盖，使训练位置外一格电缆放置成功率翻倍以上，并能将单任务策略引导至未训练物体且近乎消除物体混淆。<br>
这些结果表明VG-Steer为有限数据下的通用机器人策略提供了可解释、细粒度且可测试时部署的OOD适应路径。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24940">$Z$-sight: Unifying Vision-Language-Action and Latent World Modeling</a><p>论文提出Z-sight，一个统一视觉-语言-动作与生成式潜在世界建模的机器人基础模型。<br>
◆ 直接在VLM感知当前帧的视觉token空间中预测未来，避免像素重建和外部目标编码器。<br>
◆ 采用混合Transformer耦合预见专家、连续动作专家与VLM，在推理时联合去噪未来空间token和动作。<br>
◆ 联合利用人类视频与机器人轨迹训练，实现未来预测与动作生成的紧耦合。<br>
◆ 无需像素生成即可高效推理，每动作块仅需110毫秒。<br>
◆ 在SIMPLE达81.9%成功率，较最强基线提升9.6点；六个Unitree G1任务平均73.3%，提升20.0点，并在桌面基准保持竞争力。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24719">DRIFT: Detachable Reasoning for Runtime-Flexible and Efficient End-to-End Driving</a> · <a href="https://drift-e2e.github.io/">代码</a><p>本文提出DRIFT，一种集成轻量语言模型用于视觉问答与动作评论的端到端自动驾驶框架，旨在解决VLM计算昂贵且难以在运行时灵活开关语言推理的问题。<br>
◆ 通过将中间驾驶表示高效投影到语言嵌入空间，使参数量小于150M的紧凑语言模型即可完成较强的场景描述与动作评论。<br>
◆ 设计运行时灵活规划模块，利用从语言模型蒸馏的代理推理特征训练，推理时可按部署约束选择语言模型或代理特征，从而完全绕过语言模型而不牺牲驾驶性能。<br>
◆ 以仅255M参数在Bench2Drive上取得最高97.03驾驶得分和89.39%成功率（三次运行均值），通过按选定推理率交错语言模型与代理推理，达到与最强非语言模型相当且远紧凑于现有VLM模型的效果。<br>
◆ 在真实NAVSIM和AlpaSim基准上取得有竞争力结果，且计算成本显著低于现有VLM方法。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24376">Teaching VLMs What to Say, Not How to Reason: Rethinking Counterfactual Reasoning in Autonomous Driving</a><p>本文重新审视VLM端到端自动驾驶中反事实推理的实际作用，指出既有方法可能把捷径学习从视觉表征转移到语言模式，并混淆干预式推理与反事实推理。<br>
◆ 首次系统检验真正反事实推理在VLM驾驶决策中诱导的效应，而非仅判断是否加入语言推理。<br>
◆ 发现反事实推理使动作分布更保守并提高推理与决策不确定性，且该效应在强化微调后仍持续。<br>
◆ 视觉注意力分析表明反事实推理未改变视觉 grounding，因果干预实验显示屏蔽因果相关与非因果因素引发相近的决策变化率。<br>
◆ 由此论证反事实推理未形成基于视觉证据的真正因果理解，而是一种重塑动作分布的语言捷径。<br>
◆ 提出“教模型说什么而非如何推理”的核心判断，揭示语言推理与自动驾驶因果理解之间的关键差距。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24234">Hardware Acceleration of Vision-Language-Action Models with Weight Precision Rising over the Flow Steps</a><p>论文指出VLA动作头在少步flow matching中每步都从DRAM重读全部权重而仅作用于约50个token，因而推理受内存带宽限制，且后期步骤会衰减前期量化误差，故权重精度应随步骤升高。<br>
◆ 提出无需校准或训练的逐通道舍入精度爬升方案，使权重从2位逐步升至4位即可保持机器人闭环成功率，并比每步4位少传25%权重位。<br>
◆ 设计可编程加速器，使延迟和能耗随传输权重位缩放，并以DRAM速率解码熵编码权重供位串行子阵列使用。<br>
◆ 引入运行时分配器，按每步精度在注意力和线性层间动态划分位串行子阵列，以平衡负载并兼容不同规模动作头及视觉语言模型。<br>
◆ 在DRAM侧每bank集成重量化器和熵编码器，用单份8位存储替代各精度副本；基于LPDDR5X的RTL仿真在GR00T N1.6四步2/3/3/4位下达8.02ms/次，相比Thor NVFP4快1.7倍、能耗低9.1倍且闭环成功率相当。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24146">Assessing Vision-Language Models for Early Prediction of Unsafe Situations in Robotics</a><p>论文对视觉语言模型能否在机器人不安全事件发生前进行早期预测开展了系统的实证评估，弥补了相关证据不足。<br>
◆ 在HuRoN、Pal Robotics和CrowdBot三个机器人案例中，同时分析视频与里程计数据，比较Qwen、InternVL和LLaVA-OneVision的早期故障预警能力。<br>
◆ 将安全状态细分为安全、潜在不安全和不安全三类，并结合多种不确定性度量分析模型性能与不确定性之间的关系。<br>
◆ 揭示不同模型在分类准确性、预测可靠性和早期预警及时性上的差异化优势，如Qwen总体分类与可靠性较强、InternVL在部分配置下预警更早。<br>
◆ 系统考察机器人状态信息与时序历史对不同模型和评估目标的影响，表明最佳配置取决于优先目标是准确评估安全状态、可靠置信度还是及时预警。<br>
总体而言，通用视觉语言模型可支持机器人早期安全监控，但需根据具体安全目标选择模型与配置。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24076">Meaning Reaches Object Choice but Not Completion: Where Is a VLA Vulnerable to Landmark Synonyms?</a><p>本文以GR00T N1.7和仅landmark词不同的LIBERO-Spatial任务为例，揭示VLA对改写指令的脆弱性，并主张分开诊断“选错对象”和“未完成任务”以及干预位置。<br>
◆提出在连接器前后进行向量粘贴与隐藏的因果干预框架，用于定位语义影响对象选择和任务完成的环节。<br>
◆发现训练外同义词会使策略选择其指称的碗，但完成率仅67.6%，远低于原词100%，而虚构词不会产生同样选择。<br>
◆表明连接器前替换landmark向量几乎必然改变选择，连接器后需同时扰动两路信息才易改变选择，隐藏landmark仍损害同义词完成。<br>
◆证明用多样化landmark词微调可修复未见同义词完成，仅训练连接器或复制该连接器到原指令微调策略即可，原指令微调无效。<br>
结论是改写鲁棒性应闭环执行评估、在连接器两侧干预并分别评分对象选择与任务完成，开环首帧评分会遗漏连接器外权重的修复作用。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23878">HETEROVLM: Edge Multi-Request Vision-Language Model Serving on a Heterogeneous Versal SoC with AI Engines and Programmable Logic</a><p>HETEROVLM面向车辆和机器人等边缘场景，在AMD Versal异构SoC上实现支持多请求和截止时间的视觉语言模型服务，兼顾AI Engine与可编程逻辑。<br>
◆将编码器、prefill和attention映射到静态AIE数据流图，同时把图变为可按短工作单元调度的执行单元。<br>
◆在PL中部署小批量decode用GEMV引擎和按请求类别与截止时间排序的调度器，使紧急请求可在工作单元边界抢占并从DDR恢复。<br>
◆让并发请求共享一次decode步骤，仅读取一遍权重，降低小批量解码的访存与能耗。<br>
◆同一bitstream通过加载不同指令程序和权重服务多个VLM。在VC1902上文本和摄像头问题首token分别为140ms和303ms，单请求解码较T4和Orin Nano快1.3倍和4.0倍，每token能耗为其61%和73%，并为3090 Ti的51%。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23803">CoT-WAM: Collaborative Training of Vision-Language Models and World-Action Models via Plan Latents</a><p>本文提出CoT-WAM，一种联合训练视觉语言模型与世界动作模型的框架，旨在弥补现有WAM在开放世界理解、语义推理和长程规划上的语义能力不足。<br>
◆ 设计可学习嵌入作为VLM与WAM之间的信息交换通道，并用文本和目标图像信号监督，使计划潜变量编码丰富意图。<br>
◆ 提出定制的两阶段训练策略，实现VLM与WAM的联合优化和更有效协作。<br>
◆ 将VLM的语义先验有效注入WAM的预测与控制过程，在保持物理前瞻的同时增强语义理解和规划能力。<br>
在六个基准上验证控制性能、零样本泛化和长程规划，CoT-WAM在LIBERO、CALVIN、RoboCasa-Kitchen达到SOTA，在LIBERO-Plus和LIBERO-Pro无需微调展现更强零样本泛化，并在RoboCasa365和真实实验中改进长程规划与部署效果。</p></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23676">Finetuning VLAs for Dexterous Manipulation: The Right Checkpoint Is All You Need</a><p>本文研究如何将视觉-语言-动作模型有效适配到多指灵巧手，在仅有少量示范的条件下，将监督微调与扩散引导强化学习结合，并以π0.5和LEAP手在两项仿真任务上评估五种微调方案。核心贡献在于系统比较不同SFT配方对后续DSRL可引导性的影响，并给出面向灵巧手VLA的适配建议。<br>
◆ 提出SFT与DSRL结合的灵巧手VLA适配流程，并在少量示范下系统评估五种微调配方。<br>
◆ 发现SFT阶段成功率与DSRL后成功率相关性弱，最佳SFT检查点通常不是最易被DSRL引导的检查点。<br>
◆ 证明冻结视觉语言模型、仅全量训练动作专家能获得最强的可引导性，并在分布外放置场景中表现更好。<br>
◆ 指出LoRA是最不易被DSRL引导的适配方式，并推荐以冻结VLM、全训动作专家且不以SFT rollout成功率选检查点的配方。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23228">Spool: Low-Latency Streaming Inference for Hybrid Vision-Language Models</a><p>论文针对混合视觉语言模型在滑动窗口视频推理中，循环层将历史帧压缩为共享状态、过期旧帧通常需重放整个窗口的问题，提出无需训练的Spool框架。其核心是利用循环状态更新对状态仿射且系数依赖输入的性质，把每帧影响表示为可结合组合的状态变换。<br>
◆缓存逐帧状态变换，并随窗口推进高效组合，从而无需重放骨干网络即可从各循环层状态中移除过期帧。<br>
◆实现层内精确移除，同时指出类似注意力KV驱逐，过期帧仍可能通过前层缓存输入保留残余影响。<br>
◆设计专用数据结构和GPU内核，降低变换缓存与组合开销。<br>
实验在5个开源混合VLM和4个视频推理基准的20项测试中均取得最低p95首token时延，较两个vLLM基线中较快者几何平均降低6.6倍，并平均提升2.3个百分点准确率。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22625">VLM-guided Grounding Expert for Generalised Referring Expression Comprehension</a><p>现有grounding专家对指令变化敏感，生成式VLM难以完整恢复和拒绝缺失目标，两者能力互补。为此提出VGE，将冻结VLM与可训练grounding专家通过层间联合注意力和文本条件实例评分相结合。在三个数据集五个测试划分上平均F1最高，各指令条件差异不超过1.2个百分点；机器人场景下跨变体及无/单/多目标F1最优，且比同VLM基线加速5.3–13.0倍。<br>
◆通过层间联合注意力和文本条件实例评分，实现冻结VLM与可训练grounding专家的深度耦合。<br>
◆利用VLM多模态理解指导对象查询细化和候选选择，同时保留grounding专家的直接边界框预测能力。<br>
◆在机器人场景中显著提升对指令改写、额外上下文及无目标/单目标/多目标的泛化鲁棒性。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22180">CueClash: Frontier Vision-Language Models Judge 3-D Relations Close to the Picture Plane</a><p>论文提出CueClash，用渲染场景将五类3-D关系的图像2-D线索与地面布局分离，并让线索正确与错误各占一半，以检验视觉语言模型是否依赖捷径。<br>
◆构建可量化“捷径差距”的诊断基准，揭示Claude Opus 5.5、GPT-5.5、Gemini 3.6 Flash在低推理努力下存在+18至+37个百分点的2-D线索偏差。<br>
◆证明给定地面坐标和关系定义后模型准确率达99%至100%，而像素与相机深度可缩小部分物体差距，定位失败关键在“从图片到布局”的转换。<br>
◆分析模型俯视地图，发现其多保留深度顺序却压缩深度，且不同模型纠正方式不同，Opus 5.5接近人类观察者的深度校正。<br>
◆在CV-Bench误导性2-D线索照片上复现准确率下降，并发现开源模型虽将布局信息传入语言模型，但其地图丢失大量信息。</p></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22077">ReLAP: Latent Action Pretraining through Recurrent Video Prediction in JEPA Space</a><p>ReLAP提出一种无动作标注的潜在动作预训练框架，在冻结JEPA表征空间中耦合局部转移学习与循环多步视频预测，以学习紧凑、时间连贯且可迁移的机器人控制表征。<br>
◆ 用共享逆动力学模型从相邻观测推断连续潜在动作，并让潜世界模型循环预测未来JEPA特征，使后续预测成为下一步上下文，误差经rollout反传以约束早期潜在动作。<br>
◆ 将所学表征通过冻结逆教师潜在蒸馏和冻结世界模型循环未来特征预测两项互补目标迁移到视觉语言模型，再用动作流匹配适配机器人演示。<br>
◆ 部署时移除显式潜在动作和世界模型分支，由微调VLM直接预测物理动作，从而降低推理复杂度。<br>
在仅11M预训练样本和1.06B可训练参数下，ReLAP在LIBERO达97.9%、零样本LIBERO-Plus达70.0%，并在LARY基准的平均回归误差和平均分类准确率上均列第二，验证了循环无动作潜在动作预训练的有效性。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.21607">ScaleVLA: Scaling Vision-Language-Action Models to 552 Billion Parameters</a><p>ScaleVLA将552B参数的DeepSeek-V4.1-Flash前沿VLM与可训练动作DiT连接，并在统一训练设置下系统比较2B至552B的VLM骨干对机器人策略的影响。<br>
◆ 构建了前沿规模VLM作为机器人策略表征基础的系统性验证框架，覆盖样本效率、泛化和精细操作三类核心能力。<br>
◆ 样本效率上，仅用10条演示达到87.8%成功率，超过2B骨干用50条演示的85.6%。<br>
◆ 泛化与精细操作上，LIBERO-PRO成功率达45.1%（小骨干最高31.3%），真实充电器插入从4/10提升到9/10，增益集中在接触敏感对齐。<br>
尽管规模达552B，ScaleVLA每个动作块的中位延迟仅为216 ms。<br>
结果表明前沿VLM不仅可作为推理代理，也能成为高效、可泛化的机器人策略表示基础。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.21183">Seeing Isn&#x27;t Resolving: Visual and Linguistic Disambiguation with Conversational Grounding</a><p>本文针对真实场景中视觉指代常伴随上下文不确定性的问题，构建了日文模糊视觉grounding对话基准JAG-D。该基准包含覆盖视觉与语言歧义类型的人机多模态对话交互，并用于评估先进视觉语言模型的歧义识别与消解能力。<br>
◆ 提出JAG-D基准，将视觉歧义和语言歧义纳入统一的人机多模态对话评估。<br>
◆ 系统比较视觉歧义与语言歧义在对话上下文grounding中的解决表现，揭示二者差异。<br>
◆ 发现对话上下文能显著提升语言歧义消解，尤其对日语零代词指代效果突出。<br>
◆ 进一步区分并分析grounding提升来自对话语义内容还是会话结构。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20765">STA: A Split Temporal Adversary Method for Evaluating Robustness of Multimodal RL-based Driving Policies</a><p>论文针对多模态强化学习驾驶策略的跨模态时序一致性漏洞，提出分裂时序对抗方法STA。该方法将多模态时序攻击建模为统一决策过程，在策略感知和预算约束下联合优化攻击时机与模态选择。<br>
◆提出统一多模态时序扰动机制，通过历史状态延迟观测实现攻击，无需模态特定噪声，提升通用性与真实性。<br>
◆提出分裂多模态对抗决策机制，联合优化攻击时机和模态选择，并利用受害者策略的干净动作识别敏感决策模式。<br>
论文还给出诱导分布偏移的理论分析和模态选择原则。<br>
CARLA实验表明，STA对PPO的碰撞率超过最强基线两倍且攻击尝试少17.8%，并可泛化到VLM驾驶策略，揭示时序鲁棒性对安全自动驾驶至关重要。</p></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.18026">A Generalizable Approach to Safety-Aware Robotic Behavior Planning with an Explicit Constraint Space</a><p>本文提出一种面向桌面机器人操作的安全感知行为规划框架，核心是以显式约束空间存储可复用的文本安全规则，使安全知识可表示、可选择、可更新。<br>
◆构建显式约束空间，将任务相关安全规则外化为可复用文本知识，而非仅依赖模型隐式安全能力。<br>
◆将约束选择从语义相似度检索转化为任务与环境条件化的适用性学习，用轻量查询条件双塔模型为当前场景选取适用约束。<br>
◆引入多模态安全检查器评估生成的原语计划，重建完整适用约束集并提供纠正性反馈，以处理错误约束选择和未见危险。<br>
◆利用经校验的检查反馈进行测试时约束适用性适应，并通过LoRA参数高效适应安全检查器，同时将新约束纳入约束空间。<br>
该框架整合显式安全知识表示、上下文感知约束选择、纠正性安全检查和测试时知识适应，提升了安全行为规划的可泛化性。</p></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2611.19822">The Flip Test: Video World Models Fail to Learn the World State</a><p>本文提出FlipTest，用反事实扰动检验视频世界模型是否真正跟踪决定未来的世界状态，而非仅生成看似合理的视频。<br>
◆构建视觉最小对、匹配控制和密集扫描三级递进测试，覆盖10个模拟与15个真实任务的1680个初始帧。<br>
◆设计匹配控制与密集扫描，要求预测只在真实未来改变处翻转，并能精确定位状态边界。<br>
◆系统评测11个视频世界模型，发现全部失败，最佳配对准确率仅18.3%，低于随机猜测的25%，且在无变化步上同样翻转、扫描响应平坦。<br>
◆对比显示视觉语言模型具有选择性并呈近S形曲线，编码智能体可逼近真实边界，说明判别信息就在帧内而视频模型未利用。<br>
论文据此呼吁超越纯视频预测，下一帧预测还应识别控制未来动力学的因果状态。</p></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2611.19138">SuperGlance: Driving at a Glance with a Vision-Language Model</a><p>SuperGlance的核心贡献是证明VLM在输出首个token前的隐藏状态已足以驾驶并回答视觉问题，从而把decoder-only VLM转为encoder式驾驶策略，实现一次前向的System 1规划。<br>
◆利用VLM隐藏状态加线性头对固定5,273条候选轨迹打分，避免逐步解码式规划。<br>
◆固定候选集使奖励可离线计算，监督目标按奖励加权，强化学习直接最大化精确期望奖励。<br>
◆训练前后用多选问答保持VLM视觉能力，并用双选项顺序约束防捷径、KL项防阶段漂移。<br>
其视觉问答与基座VLM解码相当，规划仅需84 ms GPU时间，比Qwen-Drive-1.0快6倍，并在NAVSIM、PAI-AV和WOD-E2E上至少不差。<br>
在AlpaSim闭环中，每造成一次责任事故的公里数在300 ms延迟内保持，计入GPU时间延迟后相对Qwen-Drive-1.0的领先从2.8倍增至3.9倍。</p></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18891">Bring Back Language to Actions: Restoring VLM capabilities in VLA Models via Parameter Merging</a><p>本文针对VLA模型在机器人示教数据上微调VLM后引发灾难性遗忘、损害原VLM语义与视觉 grounding 能力的问题，提出一种无需重新训练任何模型的参数合并方案。<br>
◆ 从VLM与其VLA衍生模型间提取任务向量，并通过奇异值分解将其拆分为多个分量。<br>
◆ 为每个分量学习标量混合系数，以控制保留多少VLA适配信息，并联合优化动作预测与视觉语言能力。<br>
◆ 在无需额外训练的前提下合并VLM与VLA参数，使模型同时保持动作预测和视觉语言理解性能。<br>
实验表明，合并模型在动作预测与视觉语言能力两方面同时表现良好，并持续优于已有参数合并基线。</p></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18813">RescueVLM: Model-Agnostic Vision-Language Framework for Rescue Drone Imagery</a><p>RescueVLM针对救援无人机单次任务影像过多、人工筛查心理成本高，以及云端VLM受GDPR/BOS限制、专用检测器易老化且重训认证资源不足的问题，提出开源、免训练、模型无关的影像分诊框架。<br>
◆ 基于SketchVLM与开放权重通用VLM实现全本地部署，并可通过下拉选择切换新模型，使分诊质量随底层模型升级而提升。<br>
◆ 将任务知识置于提示词和输出契约而非训练权重中，实现免训练、模型无关和快速适配。<br>
◆ 单条自然语言查询即可返回排序短名单、逐图理由、可编辑SVG覆盖标注及命中GPS地图。<br>
◆ 在德国消防队三次真实部署和一次实火演习数据上定性验证，可将整次调查任务压缩为少量标注帧供指挥员快速审阅。<br>
总体而言，该工作为受限网络和资源条件下的救援影像智能分诊提供了可落地、可持续升级的开源方案。</p></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18372">Vision-Language-Action Models: A Life-Cycle Survey of Design, Training and Deployment</a><p>本文系统综述2022年12月至2026年10月的88项VLA研究，覆盖操作、导航、人形控制、世界动作模型与评测。作者提出贯穿设计、训练、部署的生命周期七轴框架，包括输入与记忆、架构、动作输出、中间预测、预训练数据、后训练和实时执行。基于22个模型的训练数据、参数量、推理速度与硬件分析，文章归纳出数据来源多元化、模型规模两极分化、通用VLA兴起三大趋势。<br>
◆提出设计—训练—部署全生命周期七轴统一分析框架，并系统比较22个模型的关键训练与部署指标。<br>
◆比较VLA与世界动作模型，揭示部分基准高分模型在物体或相机轻微移动时失效，指出真实鲁棒性缺口。</p></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18346">VLAN: Vision-Language Accessible Navigation</a> · <a href="https://github.com/InSAI-Lab/VLAN">代码</a><p>VLAN针对现有导航基准以固定有限本体评估可通行性、忽视不同用户与机器人可达性差异的问题，提出面向视觉语言可达性导航的新基准。该基准包含1000个场景、2万条轨迹和16万关键帧，覆盖多样光照、环境、语义与路径几何，并为腿式与轮式智能体（含人形、四足机器人及视障/行动障碍人群）提供本体特定动作与可达性特征。<br>
◆构建大规模、多场景、多具身用户的可达性导航基准与开放数据。<br>
◆提供本体特定动作和细粒度可达性特征，并将障碍与可达标签划分为Passable、Bypass、HighRisk和Blocked。<br>
◆设计目标达成、碰撞感知与可达性对齐指标，同时评估物理安全和用户约束匹配。<br>
◆基准测试揭示现代视觉语言模型难以跨用户画像一致调整障碍相关性、路径选择和安全标准。</p></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18298">Objectives as Policies: Vision-Language Model Cost Programs for Contact-Rich Manipulation</a> · <a href="https://zihaolu001.github.io/oap-project/">代码</a><p>本文提出Objectives as Policies（OaP）框架，将预训练视觉语言模型与共享采样型模型预测控制器连接起来。其核心是用可编辑目标程序作为任务表示，把任务分解为多个阶段，并组合成本库中的运行成本、终端成本与阶段完成条件。VLM根据自然语言指令和场景观测，通过real-to-sim数字孪生生成程序，并依据MPC rollout迭代更新后在真实世界部署。<br>
◆提出可编辑目标程序作为VLM与MPC之间的桥梁，使语义推理能够转化为可执行的物理规划目标。<br>
◆构建基于real-to-sim数字孪生的VLM-MPC闭环，实现仿真中生成、评估和迭代优化后再迁移真机。<br>
◆在仿真和真实世界的四个接触丰富桌面操作任务上验证，性能优于强基线。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.17566">Grounding Object-to-Object Hazard Reasoning into 3D Risk Fields for Task-Conditioned Safety</a><p>论文提出基于视觉语言模型的机器人操作安全约束推断框架，将安全从几何约束扩展到任务、环境和物体交互语义。其核心是给VLM一个结构化安全工具，结合RGB-D观测与自然语言指令，先判断任务是否因不可恢复危险而应拒绝，否则识别可预防的物体对危险及需避免的空间关系。<br>
◆ 提出结构化VLM安全工具，同时支持任务级拒绝判断和物体对危险及空间关系推理。<br>
◆ 利用开放词汇分割与深度信息将危险物体3D定位，并构建连续3D风险场表示危险区域。<br>
◆ 将风险场嵌入避障模块，在执行中在线修正标称机器人运动，实现任务条件安全。<br>
◆ 在仿真和真实世界覆盖可预防危险、应拒绝任务及安全变体进行验证。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16727">From Foundation VLM to Versatile Driving VLM: A Triplet Incremental Training Approach</a><p>论文提出反直觉发现：现成通用VLM已能适应多种驾驶任务，精确度量深度是主要缺失环节，可由车载传感器和深度基础模型补足。为此，作者提出Triplet Incremental Training非侵入式框架，利用自动构建的图像、深度、问答三元组，以统一三流训练将3D几何感知注入通用VLM并保留开放世界能力。<br>
◆ 采用不冻结主VLM流、辅助深度流和冻结孪生VLM流的三流协同训练，其中深度流通过显式几何约束让视觉骨干隐式想象3D场景。<br>
◆ 使用冻结孪生VLM在logit层进行KL蒸馏，防止驾驶任务适配导致语义漂移，从而保留通用多模态理解能力。<br>
◆ 辅助深度分支仅在训练时使用，部署时丢弃，实现增强几何感知而零推理开销。<br>
在四类基准上，该方法覆盖3D空间感知、驾驶语言推理、端到端规划和通用多模态理解，超越先进驾驶VLM，3D感知媲美领域专家并保留原通用推理能力。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16671">NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning</a> · <a href="https://github.com/Xincheng-Tan/NSDL">代码</a><p>本文提出NSDL，将多机器人任务规划中需从场景判断的决策交给小型视觉语言模型，将可由符号计算的前置动作、移交与时序交给确定性求解器，形成神经符号分工框架。<br>
◆将规划决策显式拆分为视觉判断与符号计算两类，并由小型VLM输出包含剩余目标和有序机器人步骤的计划草图。<br>
◆让确定性求解器把计划草图扩展为可执行的联合计划，从结构上减少排序与调度类错误。<br>
◆让模型调用检测器获取证据并调用求解器，且以求解器在环方式训练，使视觉判断与可执行规划耦合。<br>
◆发布LOCUS-Bench，分别评估视觉判断难度和符号规划难度，并在VIKI-L2上验证泛化。<br>
实验表明NSDL在两类基准和3B至8B三个骨干上优于端到端与先形式化后规划基线，7B模型在VIKI-L2分布外准确率达97.0%，剩余失败主要是状态误判和未列出的目标遗漏。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16419">I See What You Want: Decoding Hierarchical Operator Intent from Visual Teleoperation History</a><p>论文提出从短时视觉遥操作历史中无显式指令解码操作者意图的新问题，并将其形式化为同时推断当前原子动作与更大任务目标的层级意图预测。作者构建VIAMO数据集，含11类机器人来源的6600个片段、13653条时间对齐动作标注和9702条任务标注，为研究提供基础。<br>
◆ 首次将遥操作意图理解定义为动作—任务双层联合预测，并系统评测大模型在该问题上的能力边界。<br>
◆ 构建跨多机器人源、带时间对齐层级标注的VIAMO数据集，支撑训练与评测。<br>
◆ 提出微调视觉语言模型得到的VIM，在留出片段上显著优于GPT-4o和GPT-5.6 Luna，并对训练中未出现的动作或任务标签保持泛化。<br>
◆ 将预测的任务意图用于真实环境中VLA策略中途接管，减少人工遥操作时间并大幅降低意图预测延迟。</p></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.11854">Decoupled Asynchronous System for Humanoids (DASH): Latency-Agnostic Scaling of Vision-Language-Action Models for Humanoid Manipulation</a><p>论文提出DASH，将人形机器人VLA策略解耦为慢速视觉语言模型与快速动作头，使控制频率不再受骨干模型规模限制。<br>
◆将策略拆分为System 2视觉语言模型和System 1流匹配动作头，并通过LCM协议并发运行，使控制率仅由动作头决定。<br>
◆动作头融合冻结骨干提供的陈旧语义与自身ResNet编码器的新鲜视觉，缓解闭环控制中的观测滞后。<br>
◆采用失同步训练，让动作头在训练阶段暴露于部署时遇到的语义陈旧性。<br>
◆引入自适应时间聚合器，在可变推理延迟下对齐重叠动作块。<br>
实验表明，DASH在异步RoboTwin基准中从0.8B到8B骨干均保持20Hz控制率，且成功率更高；真实人形灵巧手抓放任务也明显优于同步流水线。</p></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.15964">COMBS: Concealed Object Multi-modal Bayesian Search</a><p>论文提出COMBS，用于部分可观测环境中的隐蔽物体搜索，统一多模态先验并同时建模目标位置与节点可隐藏性的不确定性。<br>
◆提出隐藏自适应混合可观测MDP（CA-MOMDP），将“哪些节点能藏物”作为有界本体先验下的假设，仅通过交互消解。<br>
◆定义层级转移系统（HTS），把环境抽象为房间与物体节点，使CA-MOMDP可在其上规划。<br>
◆提出COMBS-score，融合人类语义网络、LLM与VLM初始化目标位置信念，降低对单一模型的依赖。<br>
◆设计基于贝叶斯规则的信念维护与理论保证，查看不排除封闭容器，并证明精确感知下有界搜索可找到目标、噪声漏检下不排除其位置。<br>
实验在五种模拟配置中取得92-100%的分布内与分布外成功率，速度匹配或超过基线，较逐步LLM策略成本更低且更少放弃存在目标，并能以给定误差水平声明目标不存在。</p></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.15490">ActionCodec2: A Streaming Action Tokenizer</a> · <a href="https://zibindong.github.io/actioncodec2-page/">代码</a><p>ActionCodec2是一种非神经流式动作tokenizer，可在保持轨迹重建误差于给定容差内的同时增量释放可执行动作，避免传统分块必须整体解码的问题。<br>
◆编码器每步相对解码器重建状态量化，选择运动基元纠正残差，防止独立量化增量误差累积。<br>
◆将最小基元集构造为几何覆盖问题，给出平移的精确最小解和旋转的常数因子紧界。<br>
◆Set-BPE跨坐标与相邻步无损合并共现基元符号，且不依赖固定坐标顺序。<br>
◆在24种本体2万小时数据上拟合的通用版本对15Hz末端运动平均8.8 token/秒，并让同一VLA骨干在三个仿真基准和零样本真机评测中优于对比方法。<br>
流式表示支持策略在动作块内利用状态反馈，在随机动力学、外部扰动和移动物体下显著优于开环执行；同一token还可作为VLM智能体直接控制接口，将成功动作序列组合为可复用宏，减少控制决策与思考token并迁移到留出任务。</p></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.15093">Decide Before You Move: Diffusion-Generated Search Reference for Zero-Shot Open-Vocabulary Object Navigation in Semi-Static Environments</a><p>本文提出PreNav，一种面向半静态室内环境的零样本开放词汇目标导航框架，核心是保留墙体和大件家具的持久地图用于路径规划，并利用目标与家具共现先验决定搜索位置，避免每步调用视觉语言模型。<br>
◆ 将目标与家具的共现知识经LLM转化为空间先验，指导机器人移动前的全局搜索决策。<br>
◆ 用条件扩散模型融合该先验与持久结构，一次性生成带带状区域的有序中心线作为全局搜索参考。<br>
◆ 机器人沿参考搜索并在在线检测到目标后接近，减少对在线视觉语言模型的高频依赖。<br>
◆ 仅用ScanNet++房间级数据训练的生成器无需微调即可迁移到Gibson楼层级基准，并优于匹配结构先验的强在线基线。<br>
真实世界中物体搬迁与开放词汇查询实验进一步验证了方法的有效性和泛化能力。</p></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.13903">Persistent Metric-Semantic Maritime Scene Memory from Open-Vocabulary 3D Scene Graphs</a><p>本文研究室外开放词汇3D场景图向海事环境的迁移，发现零样本方法对多数有几何支持的目标与真值一致，但存在明显物理实体碎片化，且陆地高层假设难以刻画海事空间组织。<br>
◆提出保留底层建图并后处理累积证据的海事适配流程，先做度量-语义合并，再用几何约束的多视角VLM推理将碎片协调为物理实体，并按观测把实体组织为局部地点。<br>
◆利用地图先验与船载水面和结构观测构建海事宏观区域，并将其与局部地点关联，形成对象/地点身份与空间抽象。<br>
◆实验表明该表示比基线和仅几何-语义合并更能降低实体碎片化，支持重复海事航行中固定局部地点的对应，并提升审核查询上的上下文检索。<br>
这些贡献共同将室外开放词汇地图转化为持久的海事场景记忆。</p></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.13685">Ego Guidance: Enhancing Robot Policy Learning with Action-Free Human Egocentric Videos</a><p>本文研究如何用无动作监督的人类第一视角视频提升机器人策略学习，并基于预训练VLM提出SPAR。SPAR是一种MoT架构，让未来视觉状态预测与动作预测共享表征，同时提供独立且互补的学习信号。<br>
◆ 将无动作人类第一视角视频引入机器人策略学习，并验证其对分布外任务的增益。<br>
◆ 提出SPAR，通过未来视觉预测与动作预测的共享预测增强表征学习。<br>
◆ 发现从第一视角视频学到的表征可随视频数据规模扩大而持续受益。<br>
◆ 分析目标函数选择与数据整理策略，为可扩展利用无动作视频提供洞见。</p></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.13669">A computational framework for understanding embodied plans</a><p>GenEA提出一种能推理多步骤、长时程具身计划的新型智能体表示，为理解人类基于行动推断目标与计划提供了计算框架。<br>
◆ 构建多层状态空间，耦合关节体的粗粒度生物力学与邻近物体交互，并把机器人任务与运动规划框架扩展为仿真驱动的直觉物理。<br>
◆ 将状态空间嵌入生成模型，形成目标与具身计划的联合概率分布，并通过该分布的简单变换复现人类具身计划推理。<br>
◆ 在物体操作和导航等差异显著的任务及多项行为指标上，GenEA稳定优于强启发式、标准任务与运动规划和先进视觉语言模型。<br>
GenEA为人类推理与社会认知架构提供新视角，并主张面向人机顺畅交互的具身AI应采用类似GenEA的生成式行动计划模型。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.13039">Robo-MLT: Dual-System Robotic Manipulation for Long-Horizon Medical Laboratory Tasks</a><p>论文提出Robo-MLT双系统框架，将显式工作流监控与学习式动作生成耦合，以提升长时程医疗实验室任务在流程顺序、阶段歧义和人工干预后的可靠性。<br>
◆ 创新性地构建流程监控与动作生成双系统架构，由视觉语言规划器根据实验协议和初始场景生成有序原子技能序列。<br>
◆ 设计多帧执行监控器，判断当前技能已完成或不可行，并据此推进流程或触发重规划，避免混淆相似阶段和停滞。<br>
◆ 采用技能条件视觉—语言—动作策略生成操作轨迹，并通过异步运行时与监控器协调，实现监控和执行的解耦运行。<br>
实验在血气分析和血样试管分拣中取得82%和70%成功率，分别比π0.5高30和22个百分点。<br>
结果表明，显式工作流监控使长时程实验室操作更可靠，并能在操作员移除当前样本后修订剩余计划、继续处理其他样本。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11856">DeltaForge: A Post-hoc Mixture-of-Experts VLA for Multi-Domain Autonomous Driving</a><p>DeltaForge提出首个面向自动驾驶的事后混合专家VLA框架，仅用各域模型权重和小型代理集即可将N个独立微调的分域模型整合为单一多域模型。<br>
◆利用同源基础模型微调更新间的共享结构，联合SVD将各权重更新分解为共享部分与微小域特定部分，使路由器只需处理域特定小分量，从而显著降低路由成本。<br>
◆设计分别面向VLM推理专家和流匹配动力学专家的两个协作式clip级盲路由器，并基于代理数据集的软标签进行训练。<br>
◆支持增量域扩展：新增域只需将其权重更新投影到共享基，无需端到端重训，并能泛化到未显式训练过的域组合。<br>
在覆盖城市、越野、高速及汽车、卡车、ATV的六个域上，其精度接近各域专家，超过合并、路由、集中式和联邦式基线，且参数与计算成本接近单模型。</p></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.09794">Seeing What Execution Needs: Benchmarking Task-Conditioned Actionable Spatial Belief for Manipulation</a><p>本文提出Seeing What Matters基准，将操作中的空间推理重新定义为任务条件下的可操作空间信念，即模型能否获取使当前指令可执行的特定证据。<br>
◆构建覆盖咖啡台、抽屉柜和微波炉三域的860个冻结案例，扩展为逾11.5万评估回合，并设置闭环可操作性与同物体功能OOD泛化两种协议。<br>
◆每个案例配对候选RGB视图、操作指令、共享脚本技能和隐藏后置条件，直接评估视图选择策略是否取得指令真正需要的观察。<br>
◆提供诊断参考管线，维护空间功能信念状态并按缺失证据排序视图；消融功能或指令绑定组件后性能近零。<br>
实验显示参考管线在主要预算下达98.8%闭环和98.9%功能OOD成功，而七个视觉语言模型仅26-43%，且打乱视觉分数使性能骤降至15%/11%。<br>
这些结果说明操作中的空间信念应按是否获取当前指令所需证据来评估，而非按场景级完整性评估。</p></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.13000">PhysMoE: Fast Spatial Grounding with Single-Token Coordinate Representation in Modality-Decoupled VLMs</a><p>论文提出PhysMoE，用于具身视觉语言模型中的快速空间定位。针对离散token化破坏空间连续性且解码延迟高、标准点回归难以处理多接触可供性和不规则目标两类瓶颈，作者给出三项创新。<br>
◆ 共享低层以获取多模态上下文，并按物理模态将上层路由到空间像素专家和语言文本专家，从而消除梯度干扰。<br>
◆ 通过复用视觉编码器学习的位置嵌入，将每个坐标编码为单token，注入2D空间先验并原生对齐坐标与视觉特征。<br>
◆ 对指向任务引入可微Signed Distance Field监督，无需昂贵掩码解码器即可适应可供性和不规则几何。<br>
相比基模型，PhysMoE在9个坐标定位基准上平均提升15.7%、吞吐加速8.31倍，并在11个文本具身基准上保持多模态理解与推理能力。</p></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11665">HINT-VLM: Humanoid Interactive Navigation over Rough Terrain with Embodiment-Grounded Vision-Language Model</a><p>论文面向人形机器人在户外崎岖杂乱地形中的可移动障碍物导航问题，提出HINT-VLM混合规划框架，将视觉语言模型的语义先验与机器人本体交互数据相结合。<br>
◆ 首次将NAMO问题拓展到崎岖地形，要求机器人联合推理地形可通行性与物体可移动性。<br>
◆ 利用高斯过程残差模型校正VLM给出的可移动性先验，形成基于本体的概率化可移动性估计。<br>
◆ 将上述概率估计嵌入层次化不确定性感知规划，使机器人能够预测性规划并安全高效地联合利用移动与操作能力。<br>
该方法代表了通过预测性可移动性推理和概率化VLM集成解决崎岖地形NAMO的首次尝试。</p></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11148">MOSU2: Long-range Navigation System with Multi-modal Scene Understanding</a> · <a href="https://jinggm.github.io/mosu2/">代码</a><p>MOSU2是面向公共室外长距离导航的多模态场景理解系统，核心是在GPS路线规划基础上通过两阶段轨迹选择提升复杂动态场景中的通行决策能力。<br>
◆提出按需触发的两阶段轨迹选择机制，第一阶段用上下文推理判断交互是否未解决以及需要补充哪些证据。<br>
◆仅在交互仍未解决时触发第二阶段，检索几何与动态信息并与场景上下文对齐，从而兼顾实时性与开放性场景理解。<br>
◆将多模态可通行性分析用于候选轨迹过滤，再选择最终轨迹驱动机器人，延续并扩展MOSU的路线跟随框架。<br>
◆在真实场景的停止手势、施工区、人行横道及人车混行道路中验证，导航成功率由61.8%升至94.2%，条件检测准确率由72.2%升至91.4%，代价约为2.2倍平均决策延迟。</p></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11087">SoftPAT3D: Physics-Augmented Text-to-3D Scene Generation with Deformables</a><p>SoftPAT3D提出了一个面向文本到3D场景生成的物理增强框架，首次将布料、毛绒玩具和绳索等可变形物体生成为物理有效、可直接仿真的场景实体，并保证其与家具、其他物体及自身无穿插接触。<br>
◆针对现有流程仅支持刚体且生成网格几何无效、自交、无静息形状和材料模型的问题，SoftPAT3D从物体制造逻辑构建静息形状，并通过材料库赋予可优化弹性参数。<br>
◆它将遮挡支撑区域重建为水密碰撞网格，把物体从支撑部位上方的可优化位置释放，在统一接触模型下驱动整个场景达到静态平衡，并用几何检查和视觉语言模型验证完成度。<br>
◆当场景不符合提示时，方法用放置网格搜索纠错，并利用同一接触能量可微仿真的伴随方法实现多物体联合放置及材料参数恢复与优化。<br>
◆该框架支持多体场景单次仿真平衡，也可仅由文本提示运行，在全部65个提示上均未产生不良穿插，并直接支持场景编辑和机器人操作。</p></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2611.10819">Selective Cooperative Perception via Blind Spot Reasoning and Agentic Dialogue with Vision-Language Models</a><p>论文针对多智能体交通环境中协同感知资源消耗大、难以规模化的问题，提出一种由视觉语言模型驱动的智能体框架，仅在安全关键场景和关键遮挡对象上选择性执行盲区推理与对话式协同感知。<br>
◆ 设计混合模型架构，融合传统目标检测、视觉语言推理和物理几何模块，以稳定感知、识别关键遮挡并对齐真实可见性约束。<br>
◆ 引入思维链提示机制，提升盲区推理与感知共享决策的可解释性和意图感知能力。<br>
◆ 基于城市交通中联网车辆的真实数据，系统比较四种先进视觉语言模型在驾驶关键盲区识别和对话共享上的表现。<br>
实验表明该方法在驾驶关键盲区检测上达到80%以上准确率、对话驱动感知共享成功率超过90%，为传统协同感知提供了可扩展、可解释且带宽高效的替代方案，并为未来车联网智能体通信设计提供新见解。</p></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2611.10720">Locating and Repairing Domain Shift in VLM Trajectory Planning</a><p>论文挑战将VLM轨迹规划的跨城域偏移视为单一量并用统一对齐或单点编辑处理的既有观点。<br>
◆提出域偏移在模态与层两个维度上具有结构化规律，应定位后只修复发生偏移处。<br>
◆通过激活修补发现图像与文本token的偏移模式不同，且逐层偏移划分随架构而异但对数据集稳定。<br>
◆提出MoLaRx框架，用因果重要性分数将偏移估计为模态-层张量并划分功能层区，再用CISR为各区匹配MMD、LoRA或冻结等算子。<br>
◆在三类VLM和两个跨城基准的六种主表设置中取得最低跨城轨迹误差差距，同时可训练参数减少50-60%、推理延迟降低8.4-10.9 ms。<br>
这表明显式定位并结构化修复优于统一MMD适配。</p></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2611.10366">CPNav: Calibrated Vision-Language Navigation for Object-Goal Search in Unseen Environments</a> · <a href="https://github.com/practice-lab-ucla/CPnav">代码</a><p>论文提出CPNav，一种面向未见环境中物体目标搜索的无地图视觉语言导航框架，核心是将碰撞感知规划与统计校准的VLM动作评分相结合。方法从RGB-D输入构建可导航地图、生成无碰撞运动基元，并查询两个VLM分别进行目标检测和动作评分。<br>
◆提出碰撞感知规划与校准VLM评分融合的无地图物体目标导航框架。<br>
◆利用共形预测对VLM动作分数进行离线校准，且模型无关，可包装任意VLM策略并提供用户指定风险下的有限样本保证。<br>
◆设计带回溯的树状探索过程获取oracle动作，并在在线阶段记录备选动作以支持回溯。实验表明，CPNav在Habitat仿真和真实机器人部署中均优于未校准基线，显著提升成功率和SPL。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.08917">PRISM: Primitive Routing via In-context Skill Mixing for Retentive VLA Adaptation</a><p>◆论文发现不同技能的低秩更新占据可区分低维子空间，复合任务LoRA约一半Frobenius能量集中其中，为参数级技能原语提供几何依据。<br>
◆提出PRISM将可复用技能存为原语库中的专用低秩动作专家适配器，并加入技能特定低秩残差，推理时由逐chunk的VLM条件路由器混合调用。<br>
◆设计路由器读取前缀表示以跟踪任务阶段，并由确定性的任务条件、动作导出oracle生成逐chunk标签监督。<br>
◆复合训练中冻结所有原语，仅更新视觉编码器、语言LoRA、技能残差、路由器及共享动作投影和时间MLP，从构造上保留基础技能适配器。<br>
◆在RoboCasa365上取得56.43%原子技能成功率和20.00%长程复合成功率，优于π0.5-LoRA两阶段微调的17.86%和17.50%，并在AgileX PIPER真机上验证。</p></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.08914">HomeLoop: A Simulation Framework and Benchmark for Robot-IoT Coordination in Everyday Domestic Assistance and Safety</a><p>本文提出基于Isaac Sim的HomeLoop仿真框架与基准，面向家庭日常辅助与安全中的机器人-IoT协同，统一建模机器人、联网设备与可穿戴设备、模拟居民与访客、故障传感器及动态危险。<br>
◆ 构建机器人-IoT-居民-危险耦合且含故障传感与演化风险的日常家庭仿真环境。<br>
◆ 设计五类20个任务，使同一警报可对应不同成因，覆盖真实家庭危险与需求。<br>
◆ 引入时序逻辑运行时监控，联合最终结果与过程动作评分，并为每个动作设定成本。<br>
◆ 评估六个VLM，最佳家族均衡分为61.9%，揭示过度反应模式：禁止干预失败超过漏干预两倍，常未查因先关炉。<br>
◆ 发布2100种可自动布置布局、5种机器人本体和20类联网设备，支撑协同、长期记忆、主动协助与隐私安全研究。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08449">VFlash: Fast, Accurate Visual Planning via Flash Primitive Decoding</a><p>VFlash提出一种基于Flash Primitive Decoding的快速、准确视觉规划方法，用点、框和轨迹等视觉基元表示空间目标与运动。<br>
◆ 利用视觉基元的已知结构，以轻量级drafter单次前向联合预测整个基元的坐标，而非逐坐标自回归生成。<br>
◆ 解码布局可自适应基元类型、维度和长度，兼顾紧凑边界框与长且变长的轨迹。<br>
◆ 训练基于标注基元并直接接受结构有效的预测，不要求复现自回归模型的精确token序列。<br>
在2D和3D机器人轨迹任务中，VFlash相对自回归解码持续降低预测误差，3D点运动预测初步单次rollout约快25倍。<br>
以VFlash规划为条件的world action model在四个MolmoSpaces任务套件上平均成功率达70.2%，高于基线的62.6%。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08308">RM-VLM: From Natural-Language Task Descriptions to Vision-Grounded Reward Machines</a><p>RM-VLM针对奖励机依赖人工设计标注函数、难以扩展到新环境的问题，提出从自然语言任务描述直接构建视觉落地奖励机的方法。它先由大语言模型根据自然语言生成奖励机，再由视觉语言模型作为标注函数，在图像观测上把奖励机命题落地。<br>
◆ 用LLM自动生成奖励机，替代手工设计任务时序结构。<br>
◆ 用VLM充当标注函数，实现奖励机命题在图像观测上的视觉落地，消除逐环境手工命题grounding。<br>
◆ 设计基于VLM的价值函数估计器，评估智能体在各奖励机转移上的进展并生成稠密奖励。<br>
作者在非马尔可夫格子世界导航、机器人操作和3D物体收集中验证，RM-VLM任务成功率均高于现有基于VLM的奖励方法。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08039">HITCH: Teaching a Vision-Language Model to Operate a Humanoid through a Whole-Body Harness</a><p>本文提出HITCH，为人形机器人构建让视觉语言模型可靠感知与全身控制的接口，并用教师轨迹微调VLM使其学会操作身体。<br>
◆ 感知接口将VLM在图像中选定的任意点返回为三维位置，使模型能直接测量场景。<br>
◆ 执行接口把骨盆、躯干、手、行走和注视命令经学习跟踪器转化为全身运动，提升命令执行准确性。<br>
◆ 通过五个基础任务的教师策略轨迹微调VLM，无需任务特定轨迹也能迁移全身操作知识。<br>
实验表明，微调模型在SIMPLE和HumanoidArena分别完成51%和42.5%，每任务加五条轨迹后SIMPLE达95%。<br>
在真实G1上，无真实训练数据即可搬箱并走到目标。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07679">PhySA: Decoupling Aesthetic and Physical Rewards for Humanoid Locomotion</a><p>论文揭示视觉语言模型的美学偏好与物理平滑性相悖：在四个生产VLM中，关节加速度越高的片段美学评分越高，平均Pearson相关系数为+0.66。为此提出PhySA，将美学奖励与物理平滑奖励解耦为两个可独立移除的奖励通道。<br>
◆ 将稀疏、异步的VLM美学评分作为独立奖励通道，无需任务专用特征工程。<br>
◆ 引入由模拟器状态触发的相位校正通道，动态调整物理惩罚权重。<br>
消融表明平滑性增益主要来自校正通道；在MuJoCo Humanoid-v5上，PhySA相较PPO、Text2Reward和Eureka将关节加速度降低26%至32%，但回合长度缩短，单次扩展运行相对Prompt2Policy降低59.5%，三随机种子复现仅降低7.2%且不显著。其增益未能迁移至IsaacLab或Unitree G1，即使重新缩放平滑项。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07532">Semantics-to-Contact: A Stagewise Framework for Robust Contact-Rich Manipulation</a> · <a href="https://edem-ai.github.io/S2C/">代码</a><p>该论文提出Semantics-to-Contact（S2C）分阶段框架，用于视觉鲁棒的接触丰富真实机器人操作。其核心是将问题分解为语义聚焦与接触精化两阶段，以降低探索负担并提升精细接触控制能力。<br>
◆ 第一阶段利用视觉语言模型在视觉多样场景中定位任务相关区域，为后续策略提供粗粒度空间引导。<br>
◆ 第二阶段采用真实世界人在回路残差强化学习，并在定位区域内结合力反馈学习细粒度接触行为。<br>
◆ 提出以对象为中心的视觉增强策略，随机化背景外观但保留机器人与任务相关对象，以提升视觉鲁棒性。<br>
在六个真实接触丰富任务上，S2C相较强基线持续提高成功率，并在显著视觉与位置变化下保持可靠性能，验证了分阶段语义聚焦与接触精化的实用价值。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07513">Concertina: Embodying Manipulation and Cognition in One Diffusion Vision-Language Model</a> · <a href="https://github.com/lose4578/Concertina">代码</a><p>论文核心贡献是提出从解耦式VLA转向具身视觉语言模型eVLM，并给出Concertina，使操作与认知在同一个扩散VLM骨干中统一建模。<br>
◆将连续轨迹表示、分块生成和物理坐标监督直接置于共享扩散VLM骨干的计算与参数路径上，而非外接动作模块。<br>
◆把每个控制时间步编码为骨干隐藏空间中的连续潜动作token，由共享Transformer用多模态预训练相同的损坏—重构算子生成时序动作块。<br>
◆动作投影仅占4.46B模型参数的0.21%，且无需独立动作生成层，显著低于代表性连续VLA中16.5%至35.1%的专用动作专家容量。<br>
◆通过Action Interface Audit确认跨时间轨迹耦合产生于共享骨干的中后层，而非动作接口处。<br>
在标准基准上，Concertina在LIBERO取得98.15%平均成功率，在LIBERO-Plus取得85.9%，在CALVIN ABC-D取得4.142平均完成链长。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07417">MessyNav: Zero-Shot Navigation via Manipulation in Messy Environments</a><p>本文针对杂乱环境中路径被日常物体阻挡的问题，将机器人通过操作障碍物清路的任务形式化为开放世界交互导航。作者提出基于视觉语言模型的零样本框架MessyNav，无需任务特定训练即可完成交互导航。<br>
◆在任务规划前显式进行VLM驱动的可供性推理，判断对象应被推开、拾取还是避开，并生成高层计划。<br>
◆摆脱对大量仿真学习和逐场景对象指令的依赖，面向新物体、多样环境和不同语境做开放世界泛化决策。<br>
◆在真实移动操作机器人上跨室内外环境验证，真实试验成功率较最强基线提升27个百分点。<br>
大规模离线评估也取得统计显著增益，且全程无需任务特定训练。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06881">VABAR: A Variational Automation Benchmark for Agentic Robotics</a><p>论文提出“变异性自动化（VA）”概念并发布VABAR，用于系统评估智能体机器人在物体形状与位姿已知变化下持续执行任务的能力。<br>
◆提出通用基准设计准则，涵盖可访问性、可重复性、多样性、应用相关性、物理可实现性、抗饱和性和计算效率。<br>
◆构建工具分拣、工具悬挂、齿轮啮合、注射器装填、线缆插入和线缆布线六类跨工业、医疗与基础设施的操作任务。<br>
◆VABAR完全基于开源工具和Newton物理引擎，提供标准化任务变化、难度分级、成功指标及易复现的仿真评测环境。<br>
◆提供33个可泛化技能库及人工编写的程序化参考解，支持智能体机器人的可解释编程与开放世界适应能力评测。<br>
作者使用Graph-as-Policy和Isaac Lab Arena开展初始基线评估，验证了基准的可用性并支持不同智能体操作框架的比较。</p></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06447">$A^3$-VLA: Automatic Perception-Guided Attention Alignment for Robot Manipulation</a><p>论文针对VLA模型动作预测缺乏细粒度任务感知监督、易依赖任务无关视觉捷径并偏离关键交互区域的问题，提出A³-VLA框架。该方法从操作过程本身自动提取任务特定视觉引导：利用交互引起的视觉变化生成目标物体与机器人候选区域，并离线用视觉分割模型细化。<br>
◆ 构建自动感知引导机制，从操作交互变化中生成并细化任务关键区域，为VLA提供无需人工标注的细粒度感知监督。<br>
◆ 设计注意力分配损失与对比学习损失：前者引导语言或机器人状态查询视觉时充分关注任务关键区域，后者使候选目标区域表示与语言指令对齐并远离无关区域。<br>
在仿真和真实机器人操作任务上，A³-VLA可稳定提升多种VLA骨干模型，平均成功率提升6.5%至25.2%，验证了其有效性与泛化能力。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05567">MESA: An Evaluation Framework for Compositional, Semantic, and Spatial Generalization in Robotics</a> · <a href="https://pairlab.github.io/MESA">代码</a><p>论文提出MESA，一个面向机器人操作基础模型的语言条件策略泛化评估框架，强调精确、可复现地测量策略能力。<br>
◆构建五个评估套件，分别隔离分布内性能与空间配置、物体实例、物体类别、子任务组合四个泛化轴，从而诊断策略在哪里以及为何失败。<br>
◆提出MESA-Gen，在改进MimicGen基础上规模化生成任务与演示数据，支撑评估集构建。<br>
◆发布单臂MESA与首个大规模双臂泛化基准BiMESA，覆盖两个平台并公开。<br>
实验评估扩散策略、VLM方法和预训练VLA等七类基线，最强模型仅达52%和49%，且MESA排名与RoboArena总体一致，表明其能捕捉方法级差异并留有充足进步空间。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05368">GUILD: Guided Iterative Data Collection for Imitation Learning</a><p>GUILD提出面向机器人模仿学习的引导式数据收集方法，核心是将数据收集从被动采集转为主动闭环优化。<br>
◆ 以最大化下游策略性能为目标，主动推理应收集哪些数据，而非仅对已有数据做事后筛选。<br>
◆ 构建任务提议与数据评估交替的迭代框架，形成收集、评估、反馈的闭环。<br>
◆ 利用视觉语言模型的语义先验识别相关环境、物体配置和目标，提高候选任务相关性。<br>
◆ 引入预测数据归因估计轨迹对目标部署性能的影响，并用该信号指导后续数据收集。在仿真和真实机器人中，GUILD较被动收集、多种基线和经验丰富操作者显著提升了样本效率与部署性能。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05249">Should the Action Expert Train the VLM? Action-Token Supervision and Gradient Routing in Mixture-of-Transformer VLAs</a><p>论文系统解耦了VLA训练中“动作专家损失是否回传VLM”与“是否用动作令牌监督VLM”两个因素，重新审视梯度绝缘作为默认训练配方的合理性。<br>
◆创新点一：在自动驾驶与机器人操作任务中独立操纵动作令牌监督和专家到VLM的梯度路由，厘清二者对动作相关表征学习的交互作用。<br>
◆创新点二：发现开环驾驶中有动作令牌监督时绝缘与耦合相当，而无监督时耦合使轨迹预测误差降低约25%，说明绝缘收益依赖替代监督信号。<br>
◆创新点三：联合训练下耦合在闭环驾驶中分别提升路线进度约17%（有动作令牌监督）和40%（无），并同步提升操作性能，挑战绝缘默认设置。<br>
◆创新点四：提出应依据VLM动作监督与开环/闭环评估设置选择梯度路由，而非固定阻断专家梯度。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05155">Asynchronous Robot Policies</a><p>论文提出异步机器人策略ARP，将高层语义推理与底层动作生成解耦，以缓解大模型延迟对实时反应的影响。高容量VLM低频异步更新语义记忆，轻量视觉-动作专家基于该记忆高频生成机器人动作。<br>
◆采用独立频率运行的异步进程，实现快速感知-动作闭环而不牺牲语义能力。<br>
◆针对异步记忆陈旧和执行延迟训练视觉-动作专家，利用跨进程时间错配观测提升鲁棒性。<br>
在Franka准静态任务中，ARP成功率提升18%、执行时间减少20%，动态仿真中达到基线3至5倍性能。VLM可在低至标称频率十分之一时无明显性能损失，表明异步架构支持不牺牲基础模型规模的实时反应部署。</p></td></tr>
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
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04708">CLARA: A Cognitively-Driven Clarification Framework for Grounding Ambiguous Requests</a><p>论文针对“整理房间”等高层模糊指令常缺少用户偏好与物品摆放细节、LVLM却易过度自信的问题，提出认知驱动的澄清框架CLARA。CLARA通过主动提问将模糊请求细化为结构化、详细且符合用户偏好的组织指令，再交由扩散式图像生成管线输出最终场景的逼真渲染。<br>
◆ 采用类似人类澄清行为的针对性提问，主动获取影响任务结果的关键偏好与安排信息。<br>
◆ 将模糊自然语言请求转化为可执行的结构化详细指令，明确物体应如何组织和重排。<br>
◆ 把澄清结果用于扩散式图像生成，形成最终场景视觉渲染并作为用户确认系统理解的可视化反馈。<br>
实验与用户研究表明，CLARA相比另一先进LVLM系统能获得更准确、更一致的结果，凸显交互式澄清在弥合模糊指令与完整任务规范之间差距的重要性。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03937">FlowBench: Counterfactual Imagination Training for Spatial Intelligence</a> · <a href="https://github.com/liuyifan22/FlowBench">代码</a><p>论文提出FlowBench，将“反事实空间想象”形式化为CSI，并提供覆盖模拟与真实场景、家庭环境与桌面操作、428K训练样本的训练与评测资源。<br>
◆首次系统形式化CSI并构建大规模、多场景的FlowBench基准与训练集。<br>
◆设计可扩展全自动流水线，将假设运动与空间问题配对，并在仿真中生成精确结果帧和光流。<br>
◆揭示视觉语言模型存在“想象差距”，专有模型推断运动结果时弱于观察，开源模型接近随机；微调Qwen3-VL-8B后在仿真提升29.5个百分点、真实图像提升16.9，显示强仿真到现实迁移。<br>
◆证明世界模型在FlowBench-Sim上训练可提升文本到光流预测，测试的四个模型家族均受益，Psi-0.6准确率从52.1%升至61.7%。<br>
总体而言，FlowBench为视觉语言模型和世界模型的空间反事实想象提供了统一训练与评测基础。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03622">D&amp;A: Decoupling Description and Assessment Enables VLMs as Zero-Shot Robotic Reward Models</a><p>D&amp;A将视觉语言模型的零样本机器人奖励建模解耦为“描述”与“评估”两阶段，以缓解确认偏差和失败执行被误判为有进度的问题。方法先让模型生成客观、任务锚定的场景动态文本描述，再依据显式评分标准评估绝对成功程度，而非依赖视频内部时间排序或隐式成功假设。<br>
◆将任务进度估计解耦为客观场景描述与基于显式规则的评估两阶段。<br>
◆在打分前要求模型显式合成绝对成功定义，以外部全局准则锚定评估并避免相对时间排名。<br>
◆纯提示实现，无需昂贵真实机器人数据和逐基础模型后训练，可跨任务、具身与基准泛化。<br>
◆输出细粒度部分进度指标，能校准零样本估计、惩罚失败执行并正确插值成功过程。<br>
◆奖励估计可匹配或超越后训练奖励模型，并支持高效下游强化学习。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03584">TAMPAgent: Agentic Belief-Space Planning for Mobile Manipulation</a><p>TAMPAgent提出一种将大视觉语言模型开放世界推理与任务与运动规划的结构化约束满足统一起来的智能体规划框架，面向部分可观测的开放世界移动操作。<br>
该框架为LVLM智能体配备信念空间规划模型，以及可扩展的感知、规划与控制工具API。<br>
◆ 创新性地让智能体先生成由参数化观察动作和执行动作构成的部分任务计划，再交由经典搜索算法补全。<br>
◆ 从任务计划中提取几何约束，并通过工具API绑定有效参数值，从而满足可行性要求并生成可执行运动计划。<br>
◆ 在执行中持续更新信念历史，交错观察与操作形成闭环规划，适应几何不确定性和部分可观测环境。<br>
在Rainbow Y1和Unitree G1上的复杂家居移动操作实验表明，其显著优于直接工具调用基线，证明将TAMP约束满足融入智能体规划循环对非结构化部分可观测环境至关重要。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03268">VerifLM: Physically Verified Image-Edit-Guided Goal Pose Generation for Robotic Manipulation</a><p>VerifLM提出一种将图像编辑得到的目标配置转换为经物理验证的6-DoF物体位姿、并用于机器人规划的框架，核心是弥合“易可视化目标”与“可规划数值位姿”之间的鸿沟。<br>
◆ 创新性地以编辑图像恢复主动物体与被动物体的初始相对位姿，并让视觉语言模型生成轴方向采样约束和任务特定验证程序。<br>
◆ 创新性地将候选位姿放入物理模拟器评估，再由视觉语言模型选出最符合任务语义的保留候选。<br>
◆ 创新性地从RGB-D观测重建度量几何并构建多组不同物理与几何参数的假设仿真，通过“平行世界”验证按满足验证程序的世界数量排序，从而无需预定义物体网格或物理参数。<br>
在九个操作任务中，VerifLM在八个任务上取得最高成功率，尤其在需要精确方向和接触关系的目标上提升最大。</p></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03125">SurgPace: Complexity-Aware Progressive Distillation for Surgical Multimodal Large Language Models</a> · <a href="https://github.com/hezhicheng2002/SurgPace">代码</a><p>论文针对外科多模态大模型计算成本高、直接蒸馏因样本难度与视觉歧义差异大及训练中监督作用变化而不稳定的问题，提出复杂度感知的渐进蒸馏框架SurgPace。<br>
◆ 该框架利用预测置信度与Lorentz几何一致性估计样本复杂度，并用融合分数驱动连续的由易到难课程学习。<br>
◆ 它引入特征、logit和概率三级层次化表征对齐，并随训练逐步从教师模仿转向任务监督。<br>
其关键设计在于将样本级课程调度与目标级监督调度解耦，从而提升蒸馏稳定性与效果。<br>
作者在覆盖四个公开外科数据集和五种对话范式的Surg-396K基准上验证，SurgPace稳定优于强蒸馏基线。<br>
实验表明该方法可构建紧凑、内存高效且解码更快的外科多模态大模型，有利于临床部署。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.02056">Do Embodied VLMs Actually Use Their Scene-Graph Memory?</a><p>论文对具身VLM是否真正利用场景图记忆进行诊断性研究，而不只考察答案准确率。<br>
◆提出graph-swap测试：用另一回合的场景图替换当前记忆，并通过答案改变数量直接衡量模型对图记忆的依赖。<br>
◆系统比较文本与图编码两种记忆投递方式，发现文本记忆显著有效，路线题提升约30分，而图记忆未被有效利用。<br>
◆定位失效原因：编码器保留了信息，但池化与晚期融合丢弃了它；为每个节点分配独立输入token可恢复部分信息，路线题提升8.3分且经swap测试确认来自图。<br>
◆揭示准确率掩盖的捷径：当相同事实已出现在文本中时，模型会忽略场景图。<br>
该测试为检查VLM是否使用场景图记忆提供低成本工具，并为记忆投递设计提供依据。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.01663">GatedVLA with Camera-Based Emergency Braking: AlpaSim E2E Closed Loop Challenge Technical Report</a><p>本文提出面向PAI-AV赛道的GatedVLA端到端自动驾驶策略。<br>
◆将驾驶预训练的Qwen-Drive-1.0-4B视觉语言模型与逐层流匹配动作专家结合，输出2.5秒时域的加速度和曲率控制。<br>
◆在动作专家交叉注意力上引入软视觉掩码，相比同训练基线保持开环总体误差相当，并降低左转误差。<br>
在150个场景的局部闭环评估中，软掩码将平均场景分从0.479提升至0.517，但配对差异置信区间跨零、统计显著性有限。<br>
◆部署时加入规则式自动紧急制动模块，将平均分进一步提升至0.599，并把有责碰撞场景均值从34.0降至11.0。</p></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.01215">Vision-Language Models Are Joint Denoisers in Robotic Action Generation</a><p>论文提出JADE联合动作去噪器，让预训练VLM与动作专家在扩散式VLA中共同细化动作，而非仅由VLM提供静态条件。<br>
◆通过结构化动作潜变量，VLM可在每个去噪步骤读取噪声动作、视觉观测和语言指令，并经门控交叉注意力动态引导动作专家。<br>
◆对VLM施加从噪声动作潜变量恢复干净动作潜变量的监督，使其获得直接动作学习信号，将感知与控制更紧密耦合。<br>
◆联合去噪支持更少采样步数，配合自适应步长调度平衡任务性能与推理延迟，抵消VLM参与的额外开销。<br>
在RoboDojo上JADE以12.67%平均成功率居评测的π0.5类方法之首，并与大规模预训练VLA/WAM模型具竞争力，同时在RoboTwin 2.0及四个真实双臂任务上提升，真实任务平均成功率较π0.5提高20.8个百分点。</p></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.01112">Auriga Technical Report: A Task-Agnostic Agent Harness for Zero-Shot Embodied Manipulation</a> · <a href="https://github.com/lose4578/Auriga">代码</a><p>论文提出任务无关的具身智能体执行框架Auriga，用于零样本操作并弥合视觉语言模型高层规划与机器人物理执行之间的规划-执行鸿沟，无需目标任务试验或重置。在RoboDojo上，Auriga关闭68.3%的执行差距，以57.7%成功率和64.0得分排名第一，超过同模型参考框架两倍，并在场景随机化下保持第一。在RoboCasa365上，同一冻结框架达到73.2%成功率，在复合任务上最高超过VLA辅助智能体23.1%。<br>
◆ 模型基于显式任务信念做全部任务决策，并通过直接工具调用或合成的多步Python程序执行。<br>
◆ 框架提供校准的3D测量、手指参考的双臂控制和单一机器人准入网关，运动前暂停仿真检查视觉轨迹预览，执行中检查阶段容差与抓取边界，偏离时停机并返回测量差异供原地恢复。<br>
◆ 框架经13轮跨任务能力迭代后冻结评估，实现任务无关、零样本且无需目标试验或重置的部署。</p></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.01067">Ripple: Deadline-Aware CPU-GPU Sharing for Embodied Inference</a><p>论文提出Ripple，一个面向统一内存边缘设备的CPU-GPU协同调度器，用于在LLM/VLM推理与时限敏感的机器人CPU任务共存时调控GPU内存流量干扰。<br>
◆创新点一：不依赖带宽计数器或直接限速，而是结合模型推导的GPU内存访问量与CPU完成反馈来在线感知和调节干扰。<br>
◆创新点二：将推理划分为可暂停的层级单元，并把每个CPU任务的截止期余量转换为GPU字节预算，仅在所有重叠任务预算内准入推理工作。<br>
◆创新点三：通过在线更新跟踪干扰变化，并采用截止期感知节流与适度收窄SM占用，在保障CPU时限的同时维持推理进度。<br>
◆创新点四：基于SGLang引擎钩子和中心调度器实现，在DGX Spark上用四类机器人CPU任务混合及LLM/VLM推理进行验证。<br>
结果表明，Ripple是唯一在测试截止期设置下持续满足2% CPU截止期错过目标与VLM截止期、同时保持尽力而为LLM吞吐的方法。</p></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.01011">Leap-VLA: High-Rate Robot Control from a Low-Rate VLM Backbone</a><p>论文提出Leap-VLA，将低频VLM语义锚点与高频流匹配动作专家解耦，用缓存语义和低延迟新鲜视觉流实现高率机器人控制。<br>
◆缓存复用使策略显式依赖缓存年龄τ，并通过自适应层归一化用τ条件化动作专家。<br>
◆训练时从真实片段历史采样缓存年龄，并用年龄递增像素损坏模拟部署陈旧内容，显式覆盖年龄函数。<br>
◆异步部署下显著缩小陈旧差距，在LIBERO上1至2秒语义刷新仍接近频率匹配锚点。<br>
◆提出soft-nudge前向chunk边界校正，无需自梯度且零额外延迟地完成每控制步重规划并基本无损。<br>
◆用零成本负片段训练CoT verdict gate，在指令与场景不匹配时冻结执行，且不损害可行任务成功率。</p></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.00513">WorldSketch: Sketching World Models for Zero-Shot Mobile Manipulation</a><p>WorldSketch提出一种面向零样本移动操作的机器人智能体新范式，让VLM从直接生成动作转为构建可执行的世界模型。<br>
◆以VLM作为主动感知智能体，通过查询感知工具构建并视觉验证最小运动学世界模型，仅保留任务相关物体、交互几何与可能运动。<br>
◆在该模型上由几何规划器联合优化接触与全身运动，避免VLM直接推理精细几何和接触。<br>
◆世界模型具备自改进能力，利用执行反馈验证结果、更新不确定假设，并在预测被推翻时修正模型。<br>
◆该范式在RoboCasa、LIBERO-PRO和R2R-CE导航中分别取得91%、97%和76%的零样本成功率，显著优于零样本基线且大幅减少VLM输入token。</p></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.00499">Knowing Where to Look: Interactive Object Search via Spatial-Semantic Fusion</a> · <a href="https://skymanaditya1.github.io/objsearch-website/">代码</a><p>论文核心贡献是主张在显式三维信念中联合语义先验与几何证据，从而实现类人交互式物体搜索，并证明其优于单一模态方法。<br>
◆提出统一的3D体素信念场，将每个物体的VLM合理性分数与几何占用证据进行融合。<br>
◆采用贝叶斯对数几率滤波，把语义合理性与几何占用证据累积为可解释的空间信念。<br>
◆依据融合信念场中的高信念区域驱动动作选择，包括换视角细看、导航至未探索区域和物理操作关闭柜子。<br>
◆构建端到端系统并在双臂移动人形机器人上验证，较仅几何搜索和LLM规划方法表现更优。实验表明，显式联合语义与几何证据能有效提升机器人交互式物体搜索性能。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41844">SketchMate: Agentic Geometric Reasoning for Zero-Shot Precision Insertion</a><p>论文提出SketchMate，将零样本精密插入转化为可测量的任务草图：由VLM构建少量几何基元和两个配合坐标系，再由VLM智能体在多视角深度中用几何工具测量，最后交给标准规划器和柔顺控制器执行。该方法不要求VLM直接输出亚毫米级位姿，而是把高精度几何推理落到草图与测量上。<br>
◆用几何基元和配合坐标系构成草图模型，替代VLM过粗的空间输出。<br>
◆草图与零件摆放解耦，每任务只需构建一次，并存入草图记忆，通过点云配准迁移到新摆放，仅在陌生零件时调用VLM。<br>
◆抓取后近距离检查两个配合面，并用形状匹配修正草图，以提高装配精度。<br>
在69个仿真插入任务中，该方法以严格运动学测试实现88%的装配位姿插入，而ReKep和MOKA均无法插入；在八个任务的新摆放中，复用一次存储草图可达到逐回合调用智能体的效果，并将草图生成时间从约90秒降至3.4秒。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41377">MolmoSpaces-CommonSense: Evaluating Commonsense in Robotic Manipulation Policies</a> · <a href="https://github.com/allenai/molmospaces">代码</a><p>本文针对现有机器人操作仿真基准场景偏干净、任务结构狭窄、缺乏常识推理评测的问题，提出面向真实杂乱与部分可观测场景的常识推理评测框架。<br>
◆ 基于发展认知科学构建机器人操作推理分类法，将遮挡、容器关系、支撑关系、语义抓取点、空间可供性和隐藏物体等常识推理系统化。<br>
◆ 构建新基准 MolmoSpaces-CommonSense，要求策略既识别场景结构又在其中执行正确操作，而非只测低层执行。<br>
◆ 系统评估多种零样本通才操作策略，揭示随干扰物增加成功率下降超50%、约30%情况下作用于错误物体、可供性抓取仅约50%选中正确部件等一致失败。<br>
◆ 进一步发现基于VLM的成功估计在这些场景中不可靠，说明挑战贯穿感知-推理-动作全栈。<br>
结论是现有基准可能显著高估零样本真实世界准备度。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41216">TinyAstral: Transferring Self-Evolving Harnesses to Tiny Generalist Manipulation Agents</a><p>TinyAstral提出两阶段框架，将大型教师代理的harness自进化成果迁移到低推理成本的紧凑通用操作代理。<br>
◆ 第一阶段冻结开放权重教师，由前沿LLM代理读取教师轨迹并提出harness编辑，仅当通过配对统计检验时才接受，实现递归自改进。<br>
◆ 第二阶段冻结最终harness，收集含推理与失败恢复的教师轨迹，蒸馏小型学生并在同一harness中替代教师。<br>
◆ 在RoboTwin上，harness进化使教师成功率从33.4%升至63.6%，最终4B学生达62.8%；四个harness版本上学生均接近对应教师且后版本更强。<br>
◆ harness增益可无需重训迁移到其他冻结规划器；相同episode下4B学生优于开放4B、27B SenseNova-RoboRSI及教师置于三家竞品harness的结果，并在未见基准上接近552B同harness规划器。<br>
◆ 实测部署中该4B学生仅用约教师五分之一加速器时间。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.40799">CaPtain: A Pipeline for Post-Training Code-as-Policy Robot Agents</a><p>CaPtain提出一个面向代码即策略机器人智能体的开放后训练流水线，将小型开放视觉语言模型训练为可在仿真和真机部署的CaP智能体，测试时无需VLA、闭源前沿模型或特权状态。<br>
◆构建CaPtain-Harness，统一暴露低层感知、几何与受控运动原语，支撑训练和跨仿真/真机部署。<br>
◆采用“GPT-6 Astra合成轨迹SFT对齐+多轮强化学习”的两阶段后训练配方，使4B模型从零样本0%提升到LIBERO 73.8%。<br>
◆提出物理critic，利用策略不可见的特权仿真状态，将回合末单一结果归因到数十次跨轮请求，解决长时程信用分配难题。<br>
实验显示其在LIBERO-PRO达78.5%并超过多个前沿模型智能体，扰动套件稳定增益17.6至21.2点，SimlerEnv WidowX达83.3%，CaP-Bench超前沿模型，且仅经仿真适配即可上真机。<br>
作者开源代码、数据和模型权重，推动小型开放VLM作为CaP机器人策略的可复现研究。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39798">Surrogate Uncertainty for Black-box Visual Grounding</a><p>论文针对机器人使用黑盒视觉语言模型进行视觉grounding时的不确定性问题，指出现有方法从VLM自身导出不确定性会继承其参数与结构偏差。<br>
◆将VLM预测视为观测，给出形式化贝叶斯定义，并用外部代理贝叶斯模型在留出校准集的局部邻域量化每个查询的不确定性，分解为偶然与认知两部分。<br>
◆设计跨输入模态的分层检索，构建紧凑的联合空间邻域，缓解维度灾难。<br>
◆将该估计器与共形预测或基于模型的规划结合，支持机器人通过语言或物理动作进行主动视觉grounding。<br>
◆在多个基准和先进VLM上持续改善校准与任务性能，并在真实Fetch机器人开放世界指令中实现自信行动与信息收集的原则性权衡，显著提升鲁棒性。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39543">From Reasoning to Action: Consequence-Grounded Alignment for Vision-Language-Action Models</a> · <a href="https://onlyxingxingzyx.github.io/CoRAct/">代码</a><p>论文指出，现有VLA模型虽用ECoT引导动作生成，但动作仅以推理为条件，未显式优化与推理意图及预期后果对齐。为此提出CoRAct，一个在动作噪声空间通过奖励引导优化实现推理与动作显式对齐的后果锚定框架。<br>
◆将ECoT中的movement和waypoints分别建模为表示意图运动与预期空间后果的可验证信号。<br>
◆设计统一Mixture-of-Transformers联合建模ECoT推理、动作生成及动作条件未来预测。<br>
◆对采样噪声生成的候选动作，依据运动一致性和预测结果与路点一致性计算对齐奖励，并用组相对优化初始噪声分布以引导动作生成。<br>
在RoboCasa、VLABench和真实操作任务上，CoRAct提升任务成功率、泛化与推理执行对齐，并能将外部ECoT落地为可执行行为以实现新场景零样本适应。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39528">PRIME W0: Physical Priors from World Models for Embodied Manipulation</a><p>PRIME W0提出分层条件流匹配框架，解决现有VLA仅依赖当前观测、丢弃长时程时序上下文和VLM层级结构的问题。其核心是把预训练VLM多层表示、世界模型子目标预测和历史帧语义统一注入动作生成，并通过四阶段训练完成具身操作策略学习。<br>
◆ 将预训练VLM的逐层KV注入自适应MoE动作专家，实现层级视觉语言表征到动作专家的条件传递。<br>
◆ 采用异步世界模型子目标图像预测和DINOv2历史帧语义桥进行动力学感知条件建模，引入长时程时序信息。<br>
◆ 提出动作动态流形流匹配与协方差结构噪声，使生成动作尊重机器人运动学耦合。<br>
◆ 设计VLM预训练、DAT/NTP视觉运动预训练、DiT流匹配解码器组装与WM注入、端到端SFT四阶段训练，并在LIBERO和真实机器人基准取得SOTA，消融验证各组件有效性。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39416">Decoding Geometry, Not Tokens: Efficient VLMs for Robot Affordance and Trajectory Prediction</a><p>本文指出视觉语言模型将抓取与移动预测当作坐标token自回归生成，忽视空间结构、截断连续精度且误差逐token累积，核心贡献是改用几何方式直接预测。<br>
◆ 发现0.5-2B紧凑现成VLM的中间隐状态已蕴含丰富空间信息，并定位自回归解码是轨迹预测主要瓶颈，affordance还受特征深度和解码器结构影响。<br>
◆ 提出附着于冻结骨干的轻量几何兼容预测头，读取中间层特征，以任务指令条件化学习查询，并通过视觉token交叉注意力直接回归连续affordance框和轨迹路点。<br>
◆ 在ShareRobot-Bench和AGD20K上验证，2B模型较自回归基线轨迹误差降超60%、affordance mAP升85%，轨迹DFD为0.251，接近RoboBrain的0.191且吞吐高3.8倍。<br>
结果表明，无需修改骨干即可实现精度与效率更优的指令条件二维几何预测。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38993">Open-World Object Motion Anticipation via Meta-Learned Semantic Adaptation</a><p>论文面向机器人导航中的开放世界物体运动预测，提出仅用仿真训练即可在线适应新物体的方法，以判断物体何时开始运动并避免保守或冒险规划。核心方法是元学习图神经网络，融合物体的语义、几何与关系历史，从少量在线观察中推断新环境物体的运动倾向及物体间带动关系。<br>
◆ 采用元学习实现无需微调的在线语义适应，使模型能预测训练时未见过的物体。<br>
◆ 构建图神经网络编码语义、几何和关系历史，捕捉如人操作叉车移动托盘等对象间交互。<br>
◆ 仅用仿真数据训练即可迁移到真实硬件，并在仿真和硬件中优于视觉语言模型和类频率基线。<br>
实验表明该方法支持闭环导航中的无碰撞通行，性能接近最快但易碰撞规划器，且规划时间差在四秒以内。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38508">SaiVLA-JEPA: Evaluating Future Latent Prediction in JEPA-Conditioned VLA Control</a><p>论文提出SaiVLA-JEPA，将冻结V-JEPA视觉表示、视觉语言模型与扩散Transformer动作专家结合，构建JEPA条件化的VLA流策略。<br>
◆ 在闭环控制中系统比较无JEPA特征、当前JEPA条件与额外未来表示监督三种方案。<br>
◆ 设计训练时轻量辅助头预测未来潜在表示，推理时移除且不改变动作采样器。<br>
在10030对LIBERO-Plus episodes上，当前JEPA条件约82.5%成功率，高于无JEPA的71.6%，但未来监督在评估训练预算下无显著总体增益。<br>
◆ 提出TCA潜在上下文适配与TPA参数适配变体，发现参数适配无一致优势，context-retry增益是更大尝试预算下的系统级结果。<br>
论文强调应通过成对闭环rollout而非仅潜在损失来评估潜在预测目标。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37619">Perceiving and Predicting Dynamic Sports: Spatiotemporal Intelligence in Vision Models for Egocentric Tennis Video</a><p>论文面向移动自视角机器人，构建带标注的自视角网球视频数据集，系统评估基础视觉模型在动态体育场景中的时空感知与预测能力。<br>
◆ 数据集同步五路第三人称视频、全局位置、触球时刻和击球类型，为自视角时空推理提供多模态真值。<br>
◆ 设计并评测七项自视角预测任务，涵盖2D/3D球员与球定位、未来轨迹、正反手击球预判、下次触球时间和触球点3D位置。<br>
◆ 提出条件扩散模型，将视觉编码器预测转化为实时全身网球动作，并能随预测更新自适应调整。<br>
实验表明最佳模型可实现厘米至米级定位与轨迹误差、约0.14秒触球时间误差。<br>
结果还揭示辅助深度显著改善3D球定位，而更长图像历史不提升球预测，说明模型更依赖场景上下文。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37533">Which Hand Was Late? Diagnosis for Robot Failure Recovery in Bimanual Tool Use</a><p>本文针对双臂工具使用中不同于单臂扰动的失败类型，构建可读取记录轨迹中真实失败原因的模拟诊断任务，系统评估各传感通道能揭示哪些失败信息。<br>
◆ 提出涵盖工具滑脱、双手时序错位与多因并发失败的双臂工具使用诊断设定，并基于记录轨迹获得真实原因。<br>
◆ 刻画传感可辨识性边界：工具手可读滑脱，双臂可判哪只手晚，单传感器仅知自身延迟及部分对侧延迟，工具手晚时弱推不可被动识别。<br>
◆ 提出不可识别即升级的修复策略，在两次尝试内达到与已知真实原因相当的修复效果。<br>
◆ 发现VLM内部状态几乎完美编码晚手，但其方向与答案读取方向无特殊接近，且是否报告受问题措辞影响。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37518">World Dreamer v5-lite: A Multi-Robot World Action Model with One Dreamer</a><p>World Dreamer v5-lite提出面向多机器人控制的统一世界动作模型，通过共享世界状态为各机器人预测独立动作序列。<br>
◆以预训练视频编码器的校准特征构建工作空间坐标下的共享世界状态，新增视角时空间尺寸保持固定。<br>
◆由视觉语言模型提供场景上下文并为每个机器人生成查询，查询读取共享状态并交换位姿感知信息，但动作流保持分离。<br>
◆采用掩蔽视角协同训练，在视觉分支中遮蔽部分相机视角而保留全部动作目标，促进利用其他机器人共享观测。<br>
模型使用超过1万小时、20种仿真机器人、RoboFactory和真实机器人轨迹预训练。<br>
在RoboFactory、四项真实机器人任务和RoboCasa365上分别达到74.0%、78.8%和58.08%，显著优于基线。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37219">Vision-Language-Action or World-Action? Just Action Models</a> · <a href="https://y0uroy.github.io/JAM">代码</a><p>论文提出Just Action Model（JAM），将VLA与WAM之争拆解为骨干初始化、未来观测目标及推理是否保留相关机制三个可分离选择，并给出统一框架。<br>
◆ 将预训练视觉骨干与动作专家结合，用动作损失和前瞻损失联合训练，且前瞻预测头训练后丢弃，训练和推理均不涉及视觉生成。<br>
◆ 在固定策略架构内比较目标函数，并跨骨干家族验证前瞻训练配方，说明其不依赖特定初始化。<br>
◆ JAM在LIBERO和LIBERO-Plus上优于匹配的FastWAM与ImageWAM，在RoboTwin上成功率相近或略高；相较FastWAM，三组成功率由97.0%/55.3%/91.2%提升至98.2%/64.5%/91.4%。<br>
◆ 借助缓存前瞻目标，JAM将每样本每次更新的估计在线训练FLOPs较FastWAM降低73%。<br>
结果表明，未来监督无需视觉生成或额外推理机制即可提升控制性能，且生成器初始化与视觉语言骨干均可获得强前瞻表现。</p></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.35817">Pretraining Knows What, Simulation Teaches How: Compositional Generalization in a Sim-Trained Robot Agent</a><p>论文提出ZAP，一种通过简单工具接口让现成小型视觉语言模型控制机器人的训练配方，将“理解任务要什么”与“学会机器人怎么动”解耦。它先用27B预训练模型引导世界理解与推理，再通过简单仿真任务上的监督微调和GRPO教会动作，训练中不使用真实机器人数据。真实任务成功率达96.7%，与GPT-6 Astra持平，显著高于MolmoAct2 VLA的33.3%，且快3倍、便宜17倍。<br>
◆用预训练模型提供“What”理解、用仿真训练教授“How”控制，实现无需真实机器人数据的策略学习。<br>
◆在简单仿真任务上完成小模型工具化控制训练，并展现出对新物体、新目标、新策略和新语言的组合泛化，如试管换孔、空中交接、井字棋画X和国际象棋。<br>
◆策略可迁移到未见过的单臂Franka实体，在RoboLab-120上达55.9%，领先最强VLA/WAM基线4.9个百分点。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.36011">E0.5: From Reconstructive to Future-Predictive 3D Foundations for Robotic World-Action Modeling</a><p>论文提出E0.5，一种直接构建在3D基础模型上的几何原生世界-动作模型，区别于以视频基础模型或VLM为主干、将3D几何作为辅助输入或预测目标的主流方案。<br>
◆ 创新点一：采用3D基础模型作为主骨干，使3D几何成为世界建模与动作预测的原生表示。<br>
◆ 创新点二：显式联合预测未来3D状态与动作，从而捕获超越纯动作建模或未来视频预测的几何世界动态。<br>
在RoboTwin 2.0上，E0.5无需具身数据预训练即在干净和随机设置下分别取得89.90%和50.09%的成功率。<br>
进一步在AgiBotWorld-Beta超过16万条机器人轨迹上预训练，并在预训练3D基础模型内联合学习动作与未来几何，使AgileX Piper和Zerith H1真实操作平均成功率分别提升约15和7个百分点。<br>
结果证明几何原生基础模型能够获取机器人交互知识并迁移到物理操作，展现了VWA系列世界-动作模型的潜力。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35687">TrySee: Modular Perception-Enhanced VLM Grounding for Closed-Loop Robot Task Planning in Specialized Domains</a><p>本文提出TrySee，一种模块化闭环机器人任务规划管道，将通用VLM推理与领域专用感知及成熟机器人组件相结合，以应对专业领域中的图像解释与grounding难题。<br>
◆ 构建本质反应式的循环规划管道，并引入领域专用模块化视觉预处理，为规划提供在线grounding。<br>
◆ 设计动态预处理选择机制，提升管道在不同专业场景下的可扩展性。<br>
◆ 系统无需VLM微调或端到端演示，可通过替换感知模块和运动规划组件实现自适应。<br>
作者在5个差异显著领域的规划任务及真实机器人拆解任务上评估，现场测试表明该方法能在领域训练数据有限时，将VLM规划实用地集成到专业机器人系统中。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35629">From Language to Drives: A Multimodal Framework for Aligning Autonomous Robots with Human Purposes</a><p>本文提出一种面向开放式学习自主机器人的人机目的对齐多模态框架，利用大语言模型和视觉语言模型作为文化使能器，把自然语言表达的人类目的转化为机器人架构中的使命与驱力。系统分为语义对齐、使命生成和驱力建模三层，形成人类定义高层目的、机器人扩展为可执行使命、反馈维持意图对齐的双向交互闭环。仿真和实体机器人实验表明，该方法能生成有效使命与行为，支持交互场景中的人机对齐。<br>
◆创新一：将LLM/VLM中的通用与文化知识引入机器人动机系统，实现从自然语言目的到使命和驱力的多模态转化。<br>
◆创新二：设计语义对齐、使命生成、驱力建模三层架构及双向交互反馈循环，使高层人类意图可持续约束机器人行为。<br>
◆创新三：在仿真与物理机器人上验证该对齐流程可产生有效使命和行为，提升开放式自主机器人与人类目的的一致性。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.34674">Benchmarking Obstacle-Conditioned Safety in Household Robot Navigation</a><p>论文针对现有评测无法检验语义安全区分能否转化为连续运动的问题，提出面向家庭机器人导航的障碍物条件安全运动适应评测框架。<br>
◆提出OSMA-Bench基准，用空间匹配、仅障碍物类型不同的场景集，系统评测机器人能否按障碍物安全语义调节间隙与速度。<br>
◆提出语义敏感指数SSI，度量间隙以及随距离变化的速度与平滑性是否遵循障碍物的谨慎排序。<br>
◆对VLM和VLA策略的评测发现，二者即使有显式安全提示也不能稳定按障碍物安全属性调整运动，且能识别障碍安全相关性却未体现在运动参数或动作中。<br>
◆针对VLM策略，在障碍识别与导航程序生成之间加入显式参数推断步骤可改善安全运动适应。<br>
论文揭示语义到运动落地的缺口，强调需将语义谨慎转化为适当的安全运动。</p></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.34663">Video World Models Need Predictable Latents</a><p>本文指出视频世界模型常用重建自编码器潜空间却未直接优化动力学，而规划式世界模型虽优化可预测性却牺牲像素预测精度。<br>
◆ 提出兼顾可预测潜几何与准确观测预测的统一框架。<br>
◆ 发现时间表征学习目标结合过去条件解码器，能在相同训练预算下稳定提升生成式视频世界模型。<br>
◆ 实现最多5倍推理降本、7倍以上训练加速，并在分布外和长时域将像素与感知误差降低15-24%。<br>
◆ 使用视觉语言模型从像素预测判断任务成功时，模型评估更贴近真实世界策略评估。<br>
结论是时间可预测性应作为视频世界模型潜空间的关键设计准则，并给出了融入自编码器训练的具体指导。</p></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34151">Execution Logs Sway VLM Judges of Robot Progress</a><p>论文研究机器人进度视频判官是否会被画面旁的执行日志文字左右。实验在机器人失去进度的片段加入“正在取得进度”日志，使Gemini、Qwen和GPT把正确判断翻转为“有进度”的比例较中性日志高10至35个百分点；加一句“日志可能有误”的警告可消除大部分影响。伪造“任务完成”声明可使Qwen约一半正确判断翻转，无关日志仅约十分之一，对Gemini无可检测影响。<br>
◆ 系统揭示执行日志能显著操纵多类VLM进度判官，拓展了对抗性文本影响具身评估的风险边界。<br>
◆ 跨Gemini、Qwen、GPT量化翻转幅度并刻画模型异质性。<br>
◆ 验证一句式警告是低成本缓解手段，并比较不同类型虚假声明的差异化效应。</p></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34051">Behavior Spatial Benchmark: Evaluating Spatial Understanding for Robotics</a> · <a href="https://arielchen07.github.io/behavior-spatial/">代码</a><p>论文提出BEHAVIOR-Spatial，一个基于BEHAVIOR-1K的基准，用于评估机器人空间理解，并将空间问答、点目标grounding与机器人动作联系起来。<br>
◆构建覆盖49项活动的3256个空间问题、14项操作任务的1240个grounding查询，以及14项操作和10项导航任务的动作评估。<br>
◆设计操作评估协议，在留出配置和固定训练布局内目标变化时检验指令跟随，说明任务成功不能证明空间指令被遵循。<br>
◆基线在留出配置上为41.6%，指令变化后仅16.1%；VLM适配和机器人数据预训练提升有限，而oracle视觉目标线索分别提升至60.3%和38.0%。<br>
◆发现VLM问答与grounding准确率和VLA操作表现呈策略依赖相关，强调应同时评估空间指令跟随，并研究空间感知何时转化为机器人行为。<br>
总体而言，该工作推动从单一任务完成转向空间指令遵循与感知到行为转化的系统评估。</p></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34028">Explaining Navigation Decisions: Stage-Aware Visual Attribution for Vision-Language Navigation</a><p>针对VLN中当前动作证据分布于历史与当前观测、且对应不同指令阶段而现有方法存在“指令阶段不敏感”的问题，论文提出阶段感知归因框架。<br>
◆ 构建以动作为条件的时序指令—视觉归因，将跨观测证据与动作决策关联。<br>
◆ 将归因投影到指令空间估计阶段关联，并据此聚合相关历史证据以细化当前解释。<br>
◆ 引入指令引导的空间滤波器，抑制孤立响应并保留紧凑的指令相关区域。<br>
在多种VLN策略和基准上，该方法归因质量优于现有方法，并可作为失败案例分析工具。<br>
最后，论文在Unitree G1机器人上验证了其真实导航适用性。</p></td></tr>
<tr><td>2026.10.24</td><td><a href="https://arxiv.org/pdf/2610.33807">RoboWorM: Evaluating Movement Realism, Consistency and Acceleration Affects in Embodied Video World Models</a><p>RoboWorM提出一个面向部署的综合基准，利用机器人运动学树与固定相机等硬件先验，系统评估视频世界模型的结构与时空保真度。<br>
◆ 构建覆盖单臂、双臂和人形形态的1605条轨迹，涵盖马尔可夫与非马尔可夫长时任务及单/多视角设置。<br>
◆ 提出无需VLM的确定性指标KIVA与RIGIS，分别度量单视角运动学稳定性和多视角几何一致性。<br>
◆ KIVA使幻觉检测与人工标注对齐相对最强前沿VLM提升25.8%，RIGIS与人类偏好的Spearman相关提升130%。<br>
◆ 首次大规模审计9种加速技术、3个领先世界模型和逾2.9万次生成，揭示加速可保留表面视觉却悄然损害部署关键物理约束。<br>
实验表明，利用所提指标可实现最高2.3倍推理加速且质量损失最小。</p></td></tr>
<tr><td>2026.10.24</td><td><a href="https://arxiv.org/pdf/2610.33778">RoboReason: Boosting Robotics-Relevant VLM Reasoning Through Scalable Data Generation</a><p>论文提出用真实机器人立体相机和腕部相机图像构建空间与时序排序任务，以低成本、可扩展地评估VLM的机器人相关视觉推理能力。评估任务包括按语言描述排序打乱帧、按深度排序物体、按像素坐标从左到右排序，并可通过改变待排序集合大小调节难度。实验发现多种先进VLM在这些排序任务上仍表现不佳。创新点如下：<br>
◆提出面向机器人下游应用的时空排序评估范式，使VLM能力评估更贴近真实机器人需求。<br>
◆设计可扩展的自主训练数据生成管道，为提升VLM机器人相关推理提供数据基础。<br>
◆验证监督微调和强化学习利用生成数据均可显著提升VLM在时空排序及下游机器人和视觉推理任务上的表现。</p></td></tr>
<tr><td>2026.10.24</td><td><a href="https://arxiv.org/pdf/2610.33718">RoboJev: An Open Vision-Language Judge for Robot Success Detection</a><p>本文提出并开源RoboJev-27B，一个面向机器人操作成功检测的开放视觉语言评判模型，可根据任务指令、10帧操作过程及可选辅助相机末帧，单次前向输出成功/失败概率。<br>
◆采用仅作用于语言模型的rank-32 LoRA微调并冻结视觉编码器，以52,598条回合数据实现高效适配。<br>
◆引入仅对研究数据生效的源特定KL惩罚，使相关来源预测更贴近原始模型，提升训练可控性。<br>
◆设计校准的双token读出机制，在一次前向中给出成功/失败概率。<br>
◆在SO-101同型机器人268个留出回合上达到95.2%平衡准确率和0.993 AUROC，并泛化到未见实验室/机器人及社区数据。<br>
◆开源推理代码与包含20,628条预测、29个模型/协议条目的透明评测，支持可复现基准比较；单H100中位推理约0.26秒/回合。</p></td></tr>
<tr><td>2026.10.24</td><td><a href="https://arxiv.org/pdf/2610.33705">Open-World Law-to-Action: Vision-Language Priors and Touch for Parts with Hidden Physics</a><p>本文提出开放世界“定律到动作”（L2A）框架，让机器人在陌生环境中借助视觉语言先验与触觉在线辨识可动部件的隐藏物理并完成任务。<br>
◆ 由VLM为每个可动部件提出运动模式、运动定律项及可能锁定因素，并作为带下限的先验，使触觉总能将其推翻。<br>
◆ 采用带闭式证据的贝叶斯线性回归在线识别一维或二维运动定律，并保留“未见部件或运动锁定目标”的假设。<br>
◆ 理论证明仅靠触觉无法排除该锁定假设，给出再次观察的收益判据，并证明单向运动时恒定负载与摩擦不可区分。<br>
仿真实验显示新厨房任务成功率达80%（已知部件98%），新物理项使成功数从353提升至378-383/400，二次观察使混合场景从284提升至329/366，移动机器人新场景完成70/100。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32776">Predictive Long-Horizon Progress Modeling with Action-Aware Quantification</a><p>论文针对长时机器人操作中稀疏主观关键帧进度标注难以扩展、跨任务不一致的问题，提出动作感知量化这一统一、稠密的进度规范。<br>
◆通过VLM将长时轨迹分解为对象级子任务并分配加权动作信用，以刻画细粒度执行动态。<br>
◆结合VLM自动标注与人工校准，构建800+小时训练视频数据集及含19,618个人工校准评估帧的LOOM长时进度基准。<br>
◆提出NimCritic预测式进度评论器，采用联合视频-进度学习建模稠密进度动态。<br>
◆引入历史进度扰动缓解序列漂移，并设计对比式视频-进度对齐目标，桥接非对称专家流、互证中间视觉动态与去噪进度轨迹。<br>
实验显示NimCritic在VPB和LOOM上匹配或超越SOTA PRMs，VPB终端成功率较GVL（GPT-6-Sol）高约65%，并在RoboArena策略评估中以约97%总体召回检索人类选中的成功rollout。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32596">OWLS: Open-world Language-conditioned Speed Fields for Zero-Shot Rover Navigation</a><p>论文提出OWLS，一种面向零样本漫游器导航的开放世界语言条件速度场方法，用开放词汇视觉语言模型对地形的语义理解作为物理可通行性的代理。<br>
◆将可通行地形描述作为提示，直接对单张相机图像的每个像素进行开放词汇评分，突破固定标签集限制。<br>
◆把像素评分投影到地面，并通过两种形态学操作适配具体平台，生成可供最小时间规划器使用的稠密速度场。<br>
◆让地形外观与障碍间距共同塑造一条轨迹，实现感知与规划在速度场层面的紧耦合。<br>
◆无需任务特定训练、地形标注、持久地图和相机之外的外部传感器，即可部署于开放环境。<br>
在室内外物理漫游器、200个程序生成地形的模拟火星和月球漫游器及真实行星图像上验证了方法有效性。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32559">UAV-SwarmAgent: Scalable Multi-UAV Reconnaissance and Task Allocation via Code Generation and Vision-Language Reasoning</a><p>UAV SwarmAgent提出分层多智能体系统，操作员用一句自然语言下达侦察任务，地面站智能体生成并执行代码，转换为各无人机航线。仿真覆盖4类事件和3个基础模型，255次任务中244次成功定位（95.7%），1至5架无人机缩放实验显示飞行时间符合Amdahl型规律，第二架贡献约一半可达节省且加速比上限为1.52倍。<br>
◆以自然语言到可执行代码的闭环，实现多无人机侦察任务规划与调度。<br>
◆用视觉语言模型在航拍地图中定位检查目标，并按路线长度均衡分配给N架无人机。<br>
◆派遣worker智能体以紧凑机载决策模型复核事件，减少对持续人工监视的依赖。<br>
论文进一步讨论这种可预测性和误报对操作员监督的启示，并提出后续用户研究需求。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32348">LogLook: Execution-Grounded Memory for Frontier-Model Robot Planners</a><p>论文针对前沿VLM机器人规划器的情节记忆问题，指出记忆需记录执行与学习内容，并让规划器因帧成本自主选择查看位置。提出LogLook，以执行日志和模型早期笔记构成执行接地记忆，替代每步重写的单一笔记。系统仅在预期变化处返回帧，并先略读演示再检查所选片段，将记忆记录与主动视觉查询结合。<br>
◆ 执行接地记忆：同时保存执行日志和模型历史笔记，使规划器能追踪“做过什么、学到什么”。<br>
◆ 预期变化驱动的选择性帧返回与演示略读：让规划器自主决定看哪里，显著降低token和图像开销。<br>
◆ 在基准运动规划器下以少43% token、不到一半图像达到note-only成功率并减少记忆或视觉失败；直接控制时RoboMME测试集成功率达93.5%。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32208">Do VLAs Know They Will Fail? Interpretable Success and Failure Patterns in Physical AI Systems</a><p>本文聚焦视觉-语言-动作模型成功与失败难以诊断的问题，提出利用OpenVLA激活的稀疏自编码器表示进行可解释分析。<br>
◆ 发现SAE表示包含结果预测信息，可在机器人进入不可恢复状态前预测任务失败。<br>
◆ 识别与成功或失败特定阶段强激活相关的单个SAE特征，并通过定位激活显著变化的时间区间揭示重复行为模式。<br>
◆ 构建基于视觉语言模型的解释流程，为这些模式生成行为描述，并在留出区间验证其与特征激活的对应关系。<br>
总体而言，该工作将失败预测、特征级行为归因和自动解释验证结合，提升了物理AI系统结果诊断的可解释性。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.31670">Sensorimotor Alignment: A Platonic Proxy for Embodied Policy Success</a><p>论文针对具身模型闭环评测昂贵的问题，提出无需训练、离线计算的传感器运动对齐指标S²，用于衡量模型感官表征与物理运动几何结构的对齐程度。<br>
◆将柏拉图表征假说扩展到具身模型，把“感官—运动对齐”从概念假设变为可经验测量的离线指标。<br>
◆发现S²与多类具身模型下游机器人任务成功率正相关，可作为闭环评测前的低成本模型筛选代理。<br>
◆证明S²能在昂贵微调为VLA之前识别有潜力的VLM骨干。<br>
◆利用表征级分析解释VLA与世界动作模型中的现象，揭示模型成功背后的表征原因。<br>
总体而言，该工作为具身策略能力提供了低成本代理，并超越单一成功率给出可解释洞察。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31835">SAGE: A hybrid vision-language and geometry framework for work-zone pathway prediction under temporary traffic control</a> · <a href="https://hhjj233.github.io/SAGE-page/">代码</a><p>本文提出SAGE，一种融合视觉语言与几何的“读—决策—执行—校验”框架，用于临时交通控制下工作区通行路径预测。<br>
◆将路径构建、路径偏好与控制合规解耦到共享候选空间，避免几何预测与临时控制语义脱节。<br>
◆以视觉语言模型轨迹作为对完整几何候选的偏好，并通过角色解耦生成器与排序融合结合几何分数和语义一致性。<br>
◆按MUTCD组织监督，使SAGE-VLM先输出车道状态与危险侧，再给出通行决策和轨迹。<br>
◆利用危险侧构建图像空间谓词，实现分数与位移均有界的最终干预。<br>
在ROADWork真实数据上，SAGE较几何排序器降低平均/最终位移误差8.3%/12.0%，硬约束违规降37%，并优于四个适配驾驶VLM。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31613">Progress Probes $P^2$: Lightweight Runtime Monitoring for Vision-Language-Action Models</a><p>论文提出Progress Probes P^2，研究能否仅用VLA自身内部激活实现轻量运行时监控，并利用演示数据在策略激活上训练线性探针估计进度、标记偏离预期进度的执行。在开源VLA π0.5及仿真和真实操作任务中，该方法在失败检测上与传统VLM监控器相当或更优，也优于需失败数据训练的方法，表明简单内部探针可支撑可靠执行监控而无需外部基础模型。<br>
◆ 验证了利用VLA内部激活进行运行时进度监控的可行性。<br>
◆ 提出仅用成功演示训练线性探针的轻量监控框架，无需失败数据和外部VLM。<br>
◆ 在仿真与真实任务中取得与VLM监控器竞争或更优的失败检测效果，降低监控复杂度和计算成本。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31494">AgentVQA: A Unified Benchmark for Agentic Visual Understanding</a><p>本文提出AgentVQA，一个面向智能体视觉理解的统一离线基准，用于低成本、可复现地评估视觉语言模型在真实智能体场景中的表现。它覆盖Web Agents、机器人、第一人称视频、游戏和空间规划五个领域，从23个源数据集中人工精选1000个高难度真实样例并适配离线评测。实验评估22个模型，最佳准确率仅58.5%，且模型排名与对应在线评估趋势一致；跨域分析表明主要错误源于视觉状态定位与动态维护，而非任务误解或下游逻辑推理。<br>
◆ 构建覆盖五类智能体领域的统一离线VQA基准，缓解现有评测碎片化问题。<br>
◆ 人工精选1000个真实智能体样例，并验证离线排名与在线评测的一致性。<br>
◆ 系统评估22个VLM并揭示视觉状态grounding与动态跟踪是核心瓶颈。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30994">TRACE: Traversability-aware Reactive Navigation via VLM-driven Adaptive Constraints Estimation</a><p>本文提出TRACE，一个面向非结构化森林环境地面机器人自主运行的可通行性感知反应式导航框架。<br>
◆ 利用正负自然语言提示集生成VLM置信图，并通过证据融合构建稠密可通行性地图，优先识别曾走过路径的地形线索。<br>
◆ 从可通行性标注点中采用百分位分箱提取左右边界，并结合样条或正则化多项式拟合获得平滑路径边界。<br>
◆ 将左右边界作为NMPC中的软障碍约束，实现安全、自适应的路径跟踪与反应式导航。<br>
◆ 在真实森林环境中验证了系统在杂乱、可变形和视觉模糊地形中的平滑导航能力。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30732">SmolVLA-MoE: Sparse Mixture-of-Experts for Efficient Multi-Task Robotic Manipulation</a> · <a href="https://github.com/dudu435/smolvla-moe">代码</a><p>本文提出SmolVLA-MoE框架，将稀疏混合专家引入VLA动作专家的FFN层，以解决轻量VLA模型因单一密集动作专家导致的多任务能力受限问题。<br>
◆将动作专家的密集FFN层替换为多个并行专家FFN和token级路由器，使每个token能自适应选择最合适的专家进行动作生成。<br>
◆引入共享专家及可调权重参数，用于平衡预训练能力继承与任务特定专家的特化。<br>
◆采用稀疏激活机制，推理时仅激活单个专家FFN，含冻结VLM骨干的总激活参数约500M，总存储参数约800M。<br>
在LIBERO四个任务套件上，SmolVLA-MoE平均成功率达84.25%，优于SmolVLA的82.75%和OpenVLA-7B的76.5%，同时保持相近推理效率。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.30540">Motion Retargeting with Spatiotemporal Preferences for Humanoid Loco-Manipulation</a><p>本文提出面向人形机器人全身控制与移动操作的运动重定向框架，旨在解决统一逐帧迭代预算无法满足物体交互关键阶段局部精度需求的问题。核心贡献是提出时空重定向STR，通过关键帧和关键身体部位按需分配优化资源。<br>
◆ 使用视觉语言模型选择相关运动信号与身体部位，并依据所选信号变化识别关键帧，对关键帧增加求解迭代、对关键部位提高交互权重。<br>
◆ 提出力学感知接触锚定MCA，利用近似物体扳手模型细化物体表面接触位置，同时保留所选表面方向以提升接触保真度。<br>
◆ 构建时空强化学习STRL，结合自适应关键阶段采样以及基于目标接近和物体接触力的接触奖励用于下游控制。<br>
仿真Unitree G1与真实Unitree R1实验表明，STR以更低计算成本提升几何接触覆盖与连续性，并改善多样物体交互任务的下游完成效果。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.30478">Externalise the Memory: A Pre-Registered Study of Where an Embodied Agent&#x27;s Experience Should Live</a><p>论文核心贡献是以预注册协议严格比较具身智能体经验应存入策略权重还是外部检索，并通过匹配蒸馏、冻结检索缓冲重附等对照，把“记忆放在哪里”转化为可检验问题。<br>
◆创新点一：设计记忆增强教师与LoRA学生的匹配评估，并加入将教师冻结检索缓冲重新接到固定学生权重上的关键协议对照。<br>
◆创新点二：发现将记忆增强行为蒸馏进权重仅比仅动作控制高1个百分点且不显著，注册检验功效不足，因此撤回而非反驳“记忆在权重”主张。<br>
◆创新点三：附接外部检索缓冲使固定学生权重提升34个百分点并达到教师参考水平，协议对比亦支持外部记忆提供情境特定校正。<br>
◆创新点四：行为探针表明蒸馏传递边际校正但不传递条件性情境校正，后续控制显示冻结缓冲普遍提升各模型且适配器无可检测增益，第二任务方向一致但受记忆覆盖限制未显著。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29866">GeoMem-VLA: Internalizing 3D Scene Understanding into Temporal Memory for Vision-Language-Action Models</a><p>GeoMem-VLA的核心贡献是将显式3D监督内化为可学习的几何token，并作为时间记忆服务于动作生成，而非每步进行完整3D重建，也无需直接对齐VLM原生视觉嵌入与教师特征空间。<br>
◆提出GeoPlan token，利用冻结几何基础模型和几何流匹配目标，以当前场景点图及未来末端执行器轨迹进行监督。<br>
◆设计观察表示的时间记忆机制，对历史信息进行检索、与当前观察自适应融合，并巩固事件帧以形成持续任务表示。<br>
◆推理时无需调用3D教师或显式重建场景，仅融合历史与当前表示即可预测动作。<br>
实验上，GeoMem-VLA在LIBERO达98.9%，在RoboTwin清洁/随机设置达91.10%/91.24%，五个真实任务平均成功率为78.0%。<br>
这些结果表明，内化并记忆3D场景理解是提升机器人控制的有效路径。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29761">OMAR: Open-World Multi-Attribute Reasoning for Scene-Conditioned Shelf Organization</a><p>该论文提出面向开放世界货架整理的场景条件多属性推理流程，使机器人无需详细指令、预定义物体词表或已知物体—容器关联即可推断合理放置。<br>
◆ 通过视觉语言模型生成未知物体的标签及内容、包装类型等属性，并借助分割、深度和多视角关联完成跨视角实例接地，构建实例级3D场景图。<br>
◆ 利用大语言模型在该场景图上推理场景中隐含的货架组织规律，并对候选放置进行场景一致性排序，无需用户显式提供偏好。<br>
◆ 将排序结果与几何及运动学可行性检查衔接，形成从开放世界感知推理到可执行放置的完整闭环。<br>
◆ 在实验中优于单视图语言接地和仅几何基线，提升实例映射与放置一致性，并支持未见物体的自主放置而无需类特定重训练。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29716">Reconstruction-Augmented Visuomotor Pre-Training of 3D-Grounded Bimanual Dexterity from RGB-Only Human Videos</a><p>SpatialDex提出从仅RGB人类视频中进行重建增强的视觉运动预训练，以学习具备3D空间 grounding 的双臂灵巧操作。其核心是在学习人类行为的同时学习其空间上下文，先从视频重建场景几何并估计手部运动，再用手尺寸先验在共享视频级尺度上对齐。<br>
◆ 将重建几何同时作为策略输入和预测目标，使策略在预训练中显式学习空间结构。<br>
◆ 通过门控残差融合把预训练视觉语言模型的token网格 grounding 到重建几何中。<br>
◆ 以双腕预测轨迹为条件生成手指运动，并联合预测未来场景几何与腕/指动作。<br>
在100万人类视频片段上预训练、少量机器人演示微调后，该方法在九个仿真双臂灵巧任务上比SOTA高16.5分、六个真实任务高38.3分，且重建几何预训练比仅手运动预训练高14.2分。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29560">From VLM Planners to Robotic Agents: Self-Evolving Harnesses for History-Dependent Manipulation</a><p>论文针对长时程机器人操作中的非马尔可夫依赖、部分可观测与执行误差累积问题，提出将高层VLM规划器组织为可维护任务历史与执行经验的机器人代理。作者实例化为SERA，以固定VLA执行器负责底层控制，高层harness利用观察和执行反馈更新任务上下文并指导后续规划。<br>
◆ 提出可编辑的代理harness，将高层VLM规划器与历史依赖的任务上下文维护机制结合。<br>
◆ 采用固定VLA执行器加自进化高层harness的解耦架构，分离低层控制与高层规划改进。<br>
◆ 设计基于环境rollout的harness修订提议与评估机制，并在留出测试前固定所选配置。<br>
在RoboMME上，SERA自主选择配置达到51.38%总体成功率，高于无自进化的44.38%，表明代理式规划对历史依赖操作具有潜力。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29329">Plan First, Act Later: Streaming Reasoning for Executable Memory in Robot Control</a> · <a href="https://qinghangliu.github.io/pal-webpage/">代码</a><p>本文提出PAL，一种面向视觉语言机器人操作的分层记忆框架，通过“先规划、后执行”缓解长时程任务中高层模型在执行时的重推理负担。<br>
◆设计短期视觉缓冲、语义事件记忆和可执行subtask_list三类记忆，由高层VLM把流式视觉观测转化为子任务列表，执行时仅选择当前相关子任务交给低层VLA策略。<br>
◆提出两阶段数据生成流程，先扩展稀疏更新监督，再用任务接地验证的自标注生成更贴近执行状态分布的训练数据，教会模型写什么记忆及何时更新。<br>
◆将记忆更新从被动检索转为主动写入未来相关子任务，使高层规划与低层动作解耦，并提升长时程视觉推理与控制效率。<br>
在RoboMME上取得56.05%成功率，超过最强基线44.51%；真实四类操作任务总体成功率60.83%，优于MemER的45.00%和FrameSamp-Modul的28.33%。</p></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29244">Failure Modes of Vision-Language Models for Human Activity Understanding in Thermal HRI</a><p>本文填补了视觉语言模型在热成像人机交互中人类活动理解失败模式研究不足的空白。作者系统评估七种可本地部署VLM（含面向物理AI与机器人模型）在两个以人为中心的热成像数据集上的表现，设置细粒度动作识别、活动时间线重建和拒绝无依据回答三类诊断任务，并以配对RGB数据作参照。结果表明模型能识别宽泛活动类别，却难以区分咳嗽、打喷嚏、打哈欠等细粒度动作，且时间线重建不准、易幻觉涉及物体的动作。帧采样、热输入呈现与额外推理等受控变化仅带来有限且依赖模型的改善，显式指令下的拒答行为也因模型而异，限制实际机器人可靠性。<br>
◆首次聚焦热成像HRI场景，系统揭示VLM在人类活动理解中的细粒度识别、时间线重建与拒答失败模式。<br>
◆通过配对RGB参照及帧采样、输入呈现和推理控制，诊断错误可缓解性并给出模型相关且有限的改进结论。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28626">UniWALM: Unified World Action Language Model for Embodied Robot Control</a><p>UniWALM提出统一的世界-动作-语言模型，在单一共享表示中联合学习视频、动作和语言，且每个模态既是条件信号也是监督目标。与将推理或视觉语言模型外挂到视频-动作骨干并分阶段运行不同，它用单一Mixture-of-Transformers骨干让各模态扩散头同步协同去噪，在一次生成中解码动作、子任务和文本记忆，无需独立规划阶段。<br>
◆ 统一三模态于单一共享表示和单骨干，消除分阶段规划，并让生成语言在下一步回灌，形成语言即记忆闭环。<br>
◆ 各模态扩散头同步协同去噪，一次生成动作、子任务和文本记忆，支持记忆依赖行为且无需外部规划器或记忆库。<br>
◆ 提出Flow Matching with Correction训练目标，使模型从扰动动作轨迹中学习恢复，且不增加推理成本。<br>
实验显示，UniWALM在MolmoSpaces组合抓放和RMBench记忆子集上稳定优于同骨干基线，记忆子集达34.5%且无需预训练语言或推理模型，单锚帧超过Mem-0的28.5%；真实Find-the-Item任务中文本记忆将成功率从11.1%提升至61.1%，而SOTA VLA不超过33.3%。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28523">VLM-Guided Contact Retargeting and Generative Partner Modeling for Humanoid-Human Interaction</a><p>REACT提出从人人示范学习可部署人形-人交互策略的框架，核心是以语义接触结构贯通示范处理、交互学习与机载控制。<br>
◆提出VLM引导的接触建模与重定向流程，识别语义有意义的接触并迁移到人形-人几何上，同时保持交互结构。<br>
◆利用接触标注和交互感知接触奖励学习特权交互策略，并蒸馏为仅依赖机载传感、基于逼真人深度渲染训练的自视角深度策略。<br>
◆引入生成式伙伴状态建模目标，从遮挡的自视角预测伙伴运动，以缓解严重部分可观测性。<br>
仿真与Unitree G1真机在五类富接触交互上验证，语义接触建模显著提升示范交互保持，生成式建模在四类交互中提升接触召回。<br>
真机上REACT仅用机载传感完成全部五类交互。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28476">CLOSER: Evidence-Aware Active Visual Verification for Embodied Object-Goal Navigation</a><p>CLOSER针对ObjectNav中检测器易将相似物体误判为目标、贪心接近导致候选被遮挡或仅部分观测的问题，提出证据感知的主动视觉验证框架，将停止决策建模为闭环证据获取。<br>
◆ 微调开源VLM，对跨帧跟踪候选的每个视角判定为目标、非目标或不确定。<br>
◆ 用基于嵌入的多样性门选择互补视角，并以轻量网络融合各视角概率。<br>
◆ 当融合判断仍不确定时，用扩散策略仅依据跟踪掩码和深度主动接近候选，直至决策明确。<br>
该框架可本地运行，并能即插即用于现有ObjectNav系统而无需重新训练。<br>
在Gibson和Habitat-Matterport 3D上，平均成功率提升3.6点、SPL提升2.0点，表明先验证证据再提交决策可改善具身导航。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27917">EventSync: Event-Driven Memory Updates for History-Dependent Manipulation</a><p>本文提出EventSync，一种面向历史依赖操作的分层框架，通过事件驱动记忆更新协调高层任务推理与低层动作执行。<br>
◆ 使用视觉语言模型基于任务计划和交互历史生成子目标，并由视觉语言动作模型执行，形成任务推理与动作执行的闭环。<br>
◆ 设计轻量Event Monitor，融合视觉观察与末端执行器轨迹判断当前子目标是否完成，仅在获得完成证据后写入已完成子目标历史并触发后续推理，避免过早记录完成而误导推理。<br>
◆ 在执行器中引入视觉历史，使子目标执行能够利用交互过程信息，提升历史依赖任务中的执行可靠性。<br>
在RoboMME上取得64.5%总体成功率，较基准最佳基线高20.0个百分点，并在四个具有不同记忆需求的真实机器人任务上验证有效性。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27794">Multi-View Latent Action Pretraining for Cross-Embodiment Robot Learning from Videos</a> · <a href="https://learnsyslab.github.io/multiview_latent_action_pretraining/">代码</a><p>本文提出面向跨具身机器人学习的多视角潜在动作预训练框架，用无动作视频替代昂贵遥操作数据。<br>
◆ 设计同步多摄像头输入的潜动作模型，通过交叉注意力解析深度与遮挡，再压缩为潜在动作，缓解单视角对6D动作的歧义。<br>
◆ 构建冻结VLM骨干上由潜在专家与动作专家经序列流匹配耦合的策略，将多视角潜动作用于下游控制。<br>
◆ 在严格跨具身设置中验证：双视角预训练使真实6D动作可解码性较单视角提升17%，下游成功率提升13.5%（单视角为6.2%），且单一跨具身即可迁移技能，第二视角优于最多四个额外具身。<br>
◆ 硬件实验表明人类手部演示可迁移，成功率较仅动作策略提升20%（850次 rollout），并揭示视频与机器人数据互补、视频收益依赖任务。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27756">Give the Model a Finger: Developmentally Aligned Evaluation of Counting in Vision-Language Models</a><p>本文的核心贡献是把VLM计数评估从“干预提升准确率”转向“测量串行视觉推理”：在不训练的情况下，给模型配上无视觉智能的指认与标记工具，使其计数过程在图像上留下可审计痕迹。<br>
◆提出发展对齐的可解释审计框架：按点级真值将每个标记判为命中、重复、幻影或遗漏，并用标记数核对答案、用相反遍历顺序检验顺序无关性。<br>
◆设计无训练agent循环与标签扰动探针，把“指哪数哪”的串行程序外显化，从而判断模型是否真的从标记读取答案，而非仅依赖语言routine。<br>
◆发现精确计数范围是模型特异的连续谱，跨越近两个数量级（R80从3到150个点），且指认精度能预测哪些模型从标记中受益。<br>
◆证明标记作为干预大多不提升准确率，真正价值是可审计轨迹；密集场景主要因遗漏失败，模型看到自身标记后很少修正。<br>
◆揭示能力解离：模型能遵循指定遍历顺序却常因反转而改答案，儿童计数中规则优于分散的优势仅在routine下出现并能经受格阵检验。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27496">Evaluating Social Reasoning in Embodied Vision-Language Models</a><p>本文评估具身专用视觉语言模型Gemini Robotics-ER在真实人机社交交互基准SHREC上的社会推理能力，并与通用VLM基线进行比较。<br>
◆ 将社会判断区分为可直接从可观察交互线索读取的任务与需要推断人物内部状态的任务，揭示具身专用模型可能在这两类任务上表现分化。<br>
◆ 发现Robotics-ER在错误/胜任力检测上优于GPT-4o-mini，但在细粒度社会属性判断上更差，且加入视觉帧对两项任务一利一害。<br>
◆ 指出跨模型家族比较的限制，不能把差异单独归因于具身专门化，并强调共享基础模型在多机器人系统中可能放大系统性社会感知错误。<br>
该工作提供初步评估证据，为后续跨情境和基于视频的社会推理分析奠定基础。</p></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.25927">CondenseVLA: Learnable History Condensation for Efficient Multi-Frame VLA</a> · <a href="https://github.com/FeiyangHong/CondenseVLA">代码</a><p>论文提出CondenseVLA，一种面向多帧视觉语言动作策略的可学习历史压缩框架，旨在以较低成本利用短期视觉线索提升动作解码。<br>
◆设计解码器侧历史压缩模块，将VLM主干缓存的逐帧特征通过可学习查询和多头交叉注意力蒸馏为固定数量slot token。<br>
◆引入简单辅助正则化，惩罚slot注意力图重叠并去相关slot嵌入，促使各slot互补关注、减少历史冗余。<br>
◆采用任务自适应的选择性压缩而非单纯扩大历史窗口，在保持效率的同时保留对短暂接触、遮挡和中间状态有用的近期证据。<br>
实验显示，Simpler-WidowX成功率从58.7%升至69.8%，LIBERO达97.2%，真实任务达52.8%，RMBench记忆任务达21.6%。<br>
结果支持有界近期视觉证据的选择性压缩用于动作解码，同时困难多观测任务也暴露了有限历史窗口的局限。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.27277">What Would Removing This Corruption Change? Failure Attribution for Vision-Language-Action Models</a><p>论文将VLA模型中的失败归因定义为failure attribution：不仅判断视觉损坏是否存在，而是估计移除当前episode中某项损坏对失败风险的实际收益。针对直接测量移除收益需要昂贵配对rollout的问题，作者提出因子化风险模型，分离学习场景与损坏表示，并通过潜在干预从当前图像和任务指令估计移除收益，无需配对干净图像或额外反事实rollout。<br>
◆ 提出failure attribution问题，强调损坏存在不等于有害，需判断其对当前失败风险的贡献及移除收益。<br>
◆ 设计因子化风险模型与潜在干预机制，在无需配对干净图像和额外rollout条件下估计反事实移除收益。<br>
◆ 在OpenVLA、π0.5仿真及π0.5-DROID真实Franka上验证，归因误差约为前沿VLM的三分之一，并能适应执行上下文、损坏强度和在线失败监控。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.27104">LVMem: Image-Augmented Memory for Long-Horizon Question Answering</a><p>本文提出LVMem，一个面向长时程时空问答的高效视图记忆框架，在ReMEmbR式记忆基础上增强语言引导感知与持久场景记忆。<br>
◆ 为每条存储描述附加原始图像路径，将文本注释与视觉内容显式关联，支持按需回看原图。<br>
◆ 用基于光流的帧选择策略PSFR替代记忆构建中的均匀采样，保留更具信息量的关键帧。<br>
◆ 以对象中心的描述性场景表示替代普通字幕，使存储注释更丰富、更利于后续推理。<br>
◆ 为VLM智能体配备自适应检索工具，返回与最相关字幕对应的图像，由其自主决定何时进行视觉检查。<br>
在OC-NaVQA上，LVMem在两种骨干下均优于ReMEmbR的二值和位置指标，二值准确率匹配或超过4D场景图DAAAM基线，且仅依赖轻量视图记忆、无需显式图构建。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.27003">Replan for Error Recovery: Training Embodied VLMs through Verifiable Interaction with Action-Grouped Turn-GSPO</a><p>论文针对具身VLM执行出错后需重规划恢复的问题，提出通过可验证交互学习恢复能力的研究框架。<br>
◆构建ERR-Env，为任务进展和执行错误提供可验证反馈，支撑恢复学习。<br>
◆构建ERR-Bench，覆盖正常、中间和错误状态，用于评估恢复能力与执行可靠性。<br>
◆提出AGT-GSPO在线强化学习方法，结合轮级任务进展与错误状态奖励及动作分组优势估计，并训练2B的ERR-VLM。<br>
实验发现多种VLM存在任务进展与执行可靠性不匹配，AGT-GSPO使ERR-VLM严格成功率提升10.25个百分点、恢复率提升22.95个百分点。<br>
消融和零样本迁移进一步验证了方法的有效性。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26848">Where is Physical RSI capability from? An Observational Scaling Law of LLM-as-policy</a><p>本文系统研究LLM作为策略的物理递归自我改进机制、缩放行为与泛化性，并提出PhysRSI-eval以五轴指标量化物理RSI。<br>
◆构建PhysRSI-eval，从首次尝试表现、效率、成功率、预算和失败改进五轴，评估不同VLM在18个操作任务固定交互预算下的表现。<br>
◆提出Physical Barrel Hypothesis，指出不同能力可能约束改进的不同环节，且五轴指标能区分公开基准均值接近的系统，并揭示高分未必伴随早期或高效增益。<br>
◆从公开能力预测智能体相对表现、从早期物理反馈预测后续进展两个视角研究观察性缩放，回答智能体能多快、多远地改进。<br>
◆通过工作区干预分析改进遗留效应，发现移除历史降低后期成功、冻结工作区在新布局仍有用、三个跨任务案例更早成功。<br>
结果表明场景特定适应与可复用经验可以共存，为理解和评估物理RSI提供新框架与实证依据。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26765">HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation</a><p>HandsOn是面向跨具身灵巧操作的大规模可组合仿真平台与基准，旨在研究操作泛化与可靠物理交互的边界。<br>
◆构建支持五种机械臂、六种灵巧手和约200种刚体、铰接及可变形资产随机场景的统一仿真平台。<br>
◆提供18000条精选人类演示与66个经人工验证任务，其中Core-50用于演示学习与执行测试，Transfer-16评估资产与关系迁移、技能组合和无可训练演示的可变形操作。<br>
◆设计覆盖扩散、视觉语言动作、世界动作及提示式VLM等方法的系统评测协议，并用真实机器人定性验证仿真到现实迁移。<br>
◆通过训练策略阶段诊断揭示接触建立、动作协调、目标维持及组合任务排序等失败模式。<br>
实验显示最佳多任务策略Core-50成功率29.1%，未基准微调的GPT-6仅获5.2%和1.9%，为操纵泛化研究提供共享基准。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26390">Cartender: Verifiable Language-Conditioned Driving by Learning the Drives Not Taken</a><p>论文提出Cartender，把驾驶建模为“场景决定可行行为、指令从中选择”的一对多问题，并利用未采取的驾驶行为学习可验证的语言条件策略。<br>
◆Counterfactual Branching无需模拟器，从真实记录构造匹配与不匹配的指令-动作对，用视觉语言模型提出替代未来及对应指令，并以不支持指令作为负标签。<br>
◆学习场景-语言兼容性分数，在轨迹生成中调节语言条件的作用。<br>
◆引入奖励训练的语言残差，在场景分数上对生成候选进行重排序。<br>
◆采用同场景交换指令、测行为而非比对生成目标的评估方式，直接检验指令遵循与场景约束。<br>
在WOD-E2E上，四候选最佳RFS达8.642，8974个候选平均RFS为8.203且67%优于记录轨迹；相比仅匹配模仿，同场景配对指令成功率从23.67%升至57.00%，RFS从6.32升至7.10，门控将不可行指令执行率从53.36%降至14.18%。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.25734">Think Densely, Act Sparsely: Latent Expert Cognitive Chains for Vision-Language-Action Autonomous Driving</a><p>本文提出“密思而疏行”的VLA自动驾驶新范式，并构建LECDrive框架，旨在解决稀疏监督导致密集视觉信息被压缩丢弃的问题。<br>
◆ 以紧凑的任务特定潜在令牌为认知载体，在VLA模型内嵌入渐进式潜在专家认知链，显式形成密集世界表示而非仅依赖模型容量。<br>
◆ 将DINOv3视觉表示、SAM3语义结构和DepthAnything3空间几何知识内化到潜在认知链中，实现密集感知与高效推理的统一。<br>
◆ 采用课程学习组织从表示到语义再到几何的渐进监督，使认知链各环节相互依赖并结构化为可解释的专家认知过程。<br>
实验表明LECDrive在多个自动驾驶基准上稳定提升基础VLM，覆盖物体感知、状态预测和轨迹规划等关键任务。<br>
这些结果说明通过结构化潜在专家链构建密集世界模型，是提升VLA自动驾驶安全性与可解释性的有前景方向。</p></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.23271">NestedVLA: Learning to Consolidate and Generate Skills for Vision-Language-Action Models</a> · <a href="https://github.com/WanyuGroup/NeurIPS2026-NestedVLA">代码</a><p>针对异构任务中数据碎片化、联合训练干扰和模型合并参数冲突等问题，论文提出“先独立学习、再事后整合”的技能整合范式，并给出NestedVLA。<br>
◆以参数生成替代参数聚合，用嵌套超网络根据目标任务合成任务自适应动作专家参数，并与冻结的基础VLA组合。<br>
◆将任务特定的压缩VLM残差单独保留，避免破坏基础模型并缓解多任务干扰。<br>
◆该设计支持灵活的任务条件技能复用，在无需架构改动的情况下实现存储高效的技能整合。<br>
在MetaWorld、ManiSkill、CALVIN上，NestedVLA平均超过最强模型合并基线41个百分点，ManiSkill上距逐任务微调仅1个百分点，并在CALVIN上显著缩小差距。</p></td></tr>
<tr><td>2026.10.18</td><td><a href="https://arxiv.org/pdf/2610.25130">Structure over Reasoning: Unified Zero-Shot Navigation with a Small Vision-Language Model</a><p>论文提出“结构优先”的小视觉语言模型零样本导航框架，将小模型不可靠的路线推理转化为可累积的感知证据，并由地图结构完成导航决策。<br>
◆ 每步只向Qwen3-VL-4B询问方向感知与是否停止，并对含路线指令的视图增加门控前沿查询，答案仅作证据而非直接动作。<br>
◆ 在鸟瞰地图上构建路线盲语义场，用温度化更新累积方向分数，避免依赖小模型薄弱的路线推理。<br>
◆ 用骨架图提供前沿与测地距离，并以轨迹一致性门和预算强制返回组成两阶段终止器，将不可靠停止投票转为终止点。<br>
◆ 统一安装与预算下重跑基线，在VLNVerse两个粒度上平均成功率超过全部四个零样本基线，但最强粗粒度基线的配对区间含零。<br>
消融显示终止是主导杠杆，十三次让模型承担更多导航的尝试均无可靠增益，且智能体已在Unitree Go2四足机器人上以板外推理运行。</p></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2610.24801">When Better Policies Leave Harder Failures: Coverage Shift in VLM Success Monitoring</a><p>论文在固定VLM成功判别器、策略持续改进的设定下，揭示“更好策略”可能带来更难监控的残余失败，并提出覆盖漂移这一概念。<br>
◆ 通过20种子托盘实验发现，成功率由66.8%升至97.0%、悬浮失败接受比例由5.0%降至0.9%的同时，剩余悬浮失败的条件接受率反由31.1%升至50.0%。<br>
◆ 指出残余失败更多位于托盘边缘下方并可能遮住夹持方块下方间隙，边界探针显示低于边缘悬浮被接受148/160、高于边缘为0/160。<br>
◆ 将覆盖漂移定义为学习改变哪些失败到达固定判别器，从而改变条件监控敏感度，而非简单改变任务成功率。<br>
◆ 在九个判别器和1392个刺激上扩展诊断，并在八个设置中展示状态依赖接受的异质效应，主张同时报告绝对漏检、条件漏检与审计覆盖。</p></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2610.24559">SocialCoAct: Enabling and Benchmarking Egocentric Social Co-Action for VLM-Based Humanoid Robots</a><p>本文提出SocialCoAct，一个面向基于VLM的人形机器人第一人称社交协同行动的统一智能体中心框架，将第一人称社交协同行动建模为端到端智能体任务。<br>
◆构建SocialCoAct-Agent，将第一人称观察与对话历史转化为语言回应和原子动作序列，并将每个动作与对应话语片段对齐后，在MuJoCo和实体人形机器人上执行。<br>
◆提出从连续第一人称多人自然交互记录构建SocialCoAct-Bench，包含423个经人工验证的多选题，覆盖长片段理解、说话者意图理解和协同动作规划三个子任务。<br>
◆系统评测多类闭源与开放权重VLM，揭示当前模型整体最高准确率77.54%、困难子集仅46.51%，并发现扩展推理虽提升小模型但显著降低吞吐、视觉上下文收益因模型而异。<br>
◆提供可公开的代码库与基准，为复杂社交场景中协调上下文感知语音与动作的VLM人形智能体研究奠定开发与评测基础。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.24016">CLARO: Clutter Aware Robot Orchestrator for Open-Vocabulary Grasping using VLM Agents</a><p>CLARO提出一种面向开放词汇抓取的杂乱环境机器人编排器，用VLM智能体协调开放词汇检测、分割、6-DoF抓取和非抓取推挤等技能，按自然语言指令在多步杂乱场景中定位并取回目标。它维护历史动作记忆以支持长时程执行与重规划，并输出抓取位姿或3D路点，使方法可迁移到不同机械臂而无需任务特定训练。在动态仿真和标准图像基准上，CLARO对物体类别、光照和杂乱程度表现出强泛化，高杂乱场景平均成功率达89.1%，较最强对比方法相对提升超过16%。在真实机械臂多种杂乱场景中，其成功率达88.8%，验证了较强的仿真到现实迁移能力。<br>
◆ 以VLM智能体统一编排开放词汇感知、6-DoF抓取与非抓取推挤，实现杂乱环境下多步规划、行动和重规划。<br>
◆ 利用动作记忆支持长时程执行，并通过输出抓取位姿/3D路点实现跨机械臂迁移且无需任务特定训练。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23841">StopWatch: Goal Grounding for Object-goal Navigation</a><p>论文诊断出目标接地是对象目标导航的主要失败来源：现有VLM策略虽能探索，却常忽视目标已在视野中或无法估计距离。<br>
◆ 提出显式目标接地，将其作为导航策略的关键补充，显著提升成功率并在三类场景集合的六个基准上达到SOTA。<br>
◆ 修正相关基准中的标注缺陷，使后续方法评估更可信。<br>
◆ 在干净基准上的分析表明，使用真值接地时策略已接近生成示范的专家，剩余提升空间主要来自感知而非策略学习。该工作指出目标接地是对象目标导航缺失的一环，并给出简单有效的解决方案。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23479">HexaShell: A Thin Harness for Exploring the Limits of VLM Agents as Robot Coding Agents</a> · <a href="https://github.com/HexaFuture/HexaShell">代码</a><p>HexaShell提出一种极薄机器人编码智能体框架，让VLM编码智能体通过单一命令行直接控制双臂机器人完成操作任务。<br>
◆将机器人控制抽象为薄壳接口，仅把智能体命令转为运动，减少传统框架对智能体能力的约束。<br>
◆智能体基于三路标定RGB相机与失败日志自主诊断错误，并编写或修复可复用的小程序工具，把学习经验固化为代码。<br>
◆工具利用三角测量、已知平面求交和腕部相机第二视角进行物体与夹爪相对定位，仅依赖机器人可观测信息。<br>
◆采用每任务单种子十布局构建工具后冻结，并在同种子十个新布局测试，系统使用Codex与GPT-6-Astra中等推理。<br>
在RoboDojo全部42任务上达到39.7%成功率和48.0进度分的新SOTA，并揭示瓶颈在接触而非推理，推挤92.5%、记忆65.0%，紧插入仅8.3%。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23334">LAW: Unifying Language, Action, and World Modeling for Agentic Physical Intelligence</a><p>LAW提出闭环VLM-WAM框架，通过语义子任务进度统一语言推理、动作生成与世界建模，以支撑长时程物理操作。<br>
◆用混合专家视觉语言模型规划剩余子任务、估计并融合世界动作模型提出的动作，同时异步评估执行状态以支持持续执行和子任务切换。<br>
◆在世界动作模型内采用Mixture-of-Transformer Experts，联合模态特定与共享计算进行视频-动作建模。<br>
◆引入双流分层视觉记忆维护时序上下文，并用子任务局部价值学习对齐动作评价与语义目标，同时保留失败轨迹中成功前缀的监督。实验上，LAW在50个RoboTwin任务上平均成功率达94.21%，替换OpenWAM-alpha后升至95.56%，仅2B的VLM也优于Embodied-R1.5和GPT-5.5 High变体。在三个长时程真机任务中，LAW平均成功率为65%，显著高于pi0.5的28.33%和Fast-WAM的25%。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.22951">MambaAct: Efficient Mamba Action Experts for Flow-Matching Vision-Language-Action Models</a> · <a href="https://github.com/giakhuyendihoc/MambaAct">代码</a><p>针对flow-matching VLA推理成本高、尤其π0.5动作专家在迭代去噪中反复计算的问题，论文提出MambaAct这一高效Mamba动作专家。该方法保留π0.5预训练视觉语言前缀编码器，仅替换动作专家部分，从而在不大改主干的情况下显著降低推理负担。<br>
◆用紧凑的Mamba动作专家替换Transformer动作专家，使动作专家规模缩小约10倍。<br>
◆将Mamba作为动作混合器，建模带噪连续动作序列内部的依赖关系。<br>
◆设计轻量Context Compressor，把VLM前缀token压缩为紧凑条件信号，用于门控和调制每个Mamba动作块，避免重复token级交叉注意力并保留视觉语言条件。<br>
实验表明，MambaAct将去噪延迟在LIBERO上降低64.8%、真实部署中降低58.8%，并在三个独立微调种子下将LIBERO平均成功率提升1.08个百分点，同时在LIBERO-Plus和真实世界基准上保持增益。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.22822">VISTA: A Multimodal Egocentric Benchmark for Goal-Oriented Perception and Assistance to Blind and Low-Vision Users</a><p>本文提出VISTA，一个面向盲人和低视力用户目标导向辅助的多模态自我中心基准，弥补现有基准在多模态输入和日常辅助评估上的不足。<br>
◆ 构建约1000段Project Aria眼镜自我中心录制，提供同步传感器流，其中六种模态作为模型输入，并包含三类标注和十类任务。<br>
◆ 覆盖从物体定位到危险检测的十类日常任务，强调目标条件下的辅助指导，而非仅场景理解与问答。<br>
◆ 对14个代表性视觉语言模型进行零样本评测，并提出整合六种模态的轻量多模态基线。<br>
实验表明现有模型虽能描述自我中心场景，但生成目标导向辅助指导仍有限，VISTA为评估可提升日常无障碍的多模态模型提供了基准。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22363">Perceive, Predict, and Plan: a Unified World Action Model for Egocentric Dexterous Manipulation</a><p>P3-WAM提出一个面向第一人称灵巧操作统一世界动作模型，通过Perceive、Predict、Plan三种互补模式学习3D感知、动作条件预测与目标导向规划。<br>
◆ 首次将紧凑结构化3D动作表示集成进预训练视频扩散Transformer，采用混合Transformer架构实现共享基础权重、模态特定适配和双向视觉-动作注意力。<br>
◆ 提出随机模态可见机制，使视频与3D动作在不同模式下既可作条件上下文，也可作预测目标。<br>
◆ 一个模型统一训练即可同时提升感知、预测和规划，且统一训练优于单模式训练。<br>
◆ 在3D手部重建和动作条件视频预测上，跨四个数据集超越专用基线。<br>
◆ 生成的目标导向操作视频在指令遵循和动作进展上优于视频生成基线。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22178">REKI: Registering Knowledge in VLAs</a> · <a href="https://github.com/kyutai-labs/reki">代码</a><p>REKI 是一个 2.4B 的视觉-语言-动作模型，仅用公开数据预训练，在性能与模型规模间建立了新的帕累托前沿，在 LIBERO-Plus、RoboTwin Clean2Rand 和 RoboCasa365 上仅被约两倍规模的模型超越。<br>
它由 VLM 后接流匹配动作专家构成，并在精选的公共机器人数据、自我中心人类数据和视觉语言数据混合上预训练。<br>
◆ 采用 VLM 加流匹配动作专家的简洁架构，并以公开数据混合预训练，实现高效训练与推理。<br>
◆ 在动作专家中引入少量寄存器 token，用于总结每帧 VLM 输出并持久保存于专家缓存，以近乎零成本赋予策略近期历史记忆。<br>
◆ 该记忆机制提升仿真与真机任务成功率，并将姿态间振荡减少约四倍。<br>
◆ 完整开源数据整理、训练、推理、评估、部署代码及所有预训练和微调模型权重。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21922">TS-WAM: Temporal Latent Actions and World-Action Coupling for Vision-Language Robot Control</a><p>TS-WAM是一种轻量级教师-学生世界-动作模型，旨在解决现有视觉-语言-动作策略依赖动作标注、缺乏未来视觉预测且易过拟合示范条件的问题。<br>
◆ 提出vlm-jepa自监督时序学习框架，可利用机器人演示和无动作人类视频等异构数据，并通过EMA目标分支免去单独训练外部教师。<br>
◆ 将vlm-jepa与delta-lwm耦合，从当前观察和指令中学习潜在动作，并用其预测未来视觉特征以指导动作生成。<br>
◆ 采用统一端到端架构联合优化时序表示、视觉动态与机器人控制，无需独立的潜在动作或世界模型预训练阶段。<br>
◆ 推理时移除EMA目标分支，使部署策略保持轻量。<br>
在LIBERO、LIBERO-Plus、SimplerEnv及Franka Research 3和RevoTron真实实验中，TS-WAM展现出强操作性能、泛化性和鲁棒性。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21621">SPEAR: Selective Preference Elicitation with Adaptive Rewards for VLM-Guided Robotic Manipulation</a><p>SPEAR提出将VLM转化为高效偏好预言机的框架，用于VLM引导的机器人操作。其核心贡献是同时缓解VLM查询成本高和视觉困难比较中频繁弃答的问题。<br>
◆ 设计可区分性感知查询选择，只选取有信息量且可区分的比较，从而降低弃答率并提升查询效率。<br>
◆ 提出自适应奖励过渡，先用VLM合成指导启动探索，再通过偏好学习细化策略。<br>
实验表明，SPEAR在操作基准上平均成功率达88.9%，比基线高23.3个百分点，并显著减少弃答与训练墙钟时间。<br>
它还在真实硬件上完全在线学习三个Mobile ALOHA任务，证明端到端真实世界适用性，使VLM成为无需人工奖励工程的可扩展机器人学习偏好预言机。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21450">X-Fly: Learning to Reach and Stop in Full-Chunk Aerial Vision-Language Navigation</a><p>X-Fly面向全动作块空中视觉语言导航，旨在解决完整块执行虽降低查询成本，却使策略查询状态偏离专家演示、缺乏恢复与终止监督的问题。全块行为克隆在OpenFly test-seen上未停止失败占比达47.78%。<br>
◆ 提出Recovery DAgger，为学习者访问的决策状态标注平滑动作块，使其重接未来专家片段，并在首次进入目标区域时给出STOP标签。<br>
◆ 提出Flow-GRPO，利用同任务闭环结果联合精炼分块流控制器与伯努利STOP策略，并加入结果验证的停止监督。<br>
◆ 在每决策八个控制下，X-Fly将test-seen和test-unseen成功率分别提升至74.18%和51.73%，远超全块BC的16.45%/18.43%与DreamFly的32.04%/29.46%。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21389">Fast-VLA: You Only Think Once for Robot Manipulation</a> · <a href="https://garfield-kh.github.io/FastVLA">代码</a><p>Fast-VLA针对现有VLA策略在反馈回路中反复调用大模型、重复计算任务上下文的问题，提出任务理解可每回合只建立一次。<br>
◆ 每回合仅调用一次冻结的4B VLM，把指令与初始视觉固化为固定的多层键值任务记忆，执行时不再重跑基础模型。<br>
◆ 设计轻量在线actor，将时间与手臂索引查询同当前视觉和本体感受融合为动作查询，从固定记忆中检索任务上下文并预测动作块。<br>
◆ 在RoboTwin 2.0 Clean/Randomized达92.46%/92.40%，LIBERO/LIBERO-Plus达95.95%/79.11%。<br>
◆ 同硬件对比三个持续条件化基线，RoboTwin摊销策略推理时间降低10.9至17.1倍，预填充后在线常驻内存仅1.22 GiB；任务记忆置换实验证明actor依赖回合匹配记忆。<br>
这些表明任务上下文可一次建立，闭环控制仍保持高响应，实现快速机器人操作。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21211">An Agentic Framework for Proactive Robots with Procedural Assistance Memory</a> · <a href="https://davian-robotics.github.io/PAM/">代码</a><p>本文提出一种面向主动机器人的基于记忆智能体框架，利用日常惯例的重复模式降低主动决策中的意图歧义。<br>
◆ 提出程序化辅助记忆PAM，以活动阶段有限状态机、每状态辅助规则和事件驱动转移组织经验。<br>
◆ 设计VLM任务预测器读取PAM与当前观察，判断何时辅助以及执行什么任务。<br>
◆ 引入反思VLM，依据每日交互轨迹在线修订PAM，无需权重更新或重新训练。<br>
◆ 构建VLM预测与VLA执行协同的智能体流程，支持主动辅助的决策与执行。<br>
在五天桌面辅助评测中，系统随经验积累持续提升，取得最高精确率、召回率和F1，首次触发延迟从约5秒降至1秒，并能经一次记忆更新适应用户常规变化。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20750">Causal Analysis of Robot Foundation Models Enables Efficiency Gains</a><p>本文对π0.5、MolmoAct2和MolmoBot三个前沿VLA模型进行因果机制分析，追踪图像与指令影响动作的路径。<br>
◆ 发现三个模型都通过中后期交叉注意力形成的“动作条件接口”窄带，将因果相关信息传递给动作专家。<br>
◆ 揭示该接口内容随token与层变化：早中层目标名词表征决定物体选择，中后期文本token携带可重定向运动的空间信息。<br>
◆ 发现空间信息存储位置因架构而异：MolmoAct2在指令后文本位置形成任务条件表示，π0.5还额外存于图像token位置。<br>
◆ 将机制发现直接转化为效率提升：MolmoBot仅用36层中的3层条件化动作专家，推理FLOPs降低最多33%，3000次评估成功率相当（46.7%对46.9%）。<br>
◆ 同一原则可迁移至π0.5真机部署，表明因果分析能指导机器人基础模型高效化。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20560">PhySGA: A Physics-Space Grounded Agentic Framework for Generalizable and Interactive 3D Composition</a><p>PhySGA提出一种物理空间接地的智能体框架，通过智能体探索与物理模拟实现通用且交互式的3D组合，覆盖刚体、铰接体和可变形物体。<br>
◆ 它用协同前馈-反馈架构替代静态先验，让Assembly Agent负责几何与运动学推理，完成全局步骤规划和粗调。<br>
◆ Critic Agent基于接触动力学诊断模拟器状态，进行细粒度闭环修正，从而应对悬挂、重力沉降和隐藏包含等复杂装配。<br>
◆ Action Routers将语义规划和分析映射为模拟器内可执行的物理原语，打通语言推理与物理交互。<br>
◆ 任务专属的自进化技能库把历史试错反馈蒸馏为可复用经验，提升成功率并减少探索次数。<br>
在Isaac Sim实验中，PhySGA在关系保真度、物理合理性和视觉质量上显著超越现有方法。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20223">ObjDream: Guiding Vision-Language-Action Models with Object-Level Understanding and Future State Prediction</a><p>针对现有VLA模型依赖图像级表征、缺乏细粒度物体理解，导致分布偏移和杂乱背景下鲁棒性下降的问题，ObjDream提出以物体为中心的VLA框架，强化物体级理解与未来状态预测。<br>
◆ 采用时空物体编码器将视觉观测组织为时序物体槽，并用独立通道表征持续物体身份与动态物体状态。<br>
◆ 将结构化物体表征插入VLM的token序列，通过身份引导路由调制VLM对相应物体token的注意力。<br>
◆ 设计动作条件物体动力学模块，训练时预测与操作相关的紧凑未来物体状态，显式监督动作下状态演化，推理时无需未来预测。<br>
在LIBERO、LIBERO-Plus和RoboTwin 2.0上，ObjDream在多种分布偏移和场景扰动下提升了泛化能力。<br>
真实机器人实验进一步表明，它能迁移到新物体布局和背景变化的物理操作场景。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20121">HM3D-M3: A Benchmark for Multi-Agent, Multi-Modal, Multi-Object Goal Navigation</a> · <a href="https://robo-lavira.github.io/hm3d-m3/">代码</a><p>◆ 论文提出 HM3D-M3，这是首个在同一 episode 中同时考察多智能体、多模态与多目标目标导航的基准，填补现有基准孤立研究的空白。<br>
◆ 它让 K 个从不同位置出发的智能体在真实感室内场景中协作搜索 M 个无序目标，目标可为开放词汇类别、实例图像或实例描述。<br>
◆ 基准提供 1000 个验证 episode、3926 个目标、379 个开放词汇类别、10 万条观测-分配训练样本，以及 goal-level SR 与 makespan-normalized SPL 两个团队级指标。<br>
◆ 两个基线分别为 HiGA 和 LaViRA-M3：前者在冻结开放词汇导航策略上训练分层目标分配器，后者用无需训练的 VLM 智能体团队共享地图并进行进度分析。<br>
◆ 实验显示适配多机器人与零样本方法仅达 16–27% SR，而两个基线达到 38–41%，且具有互补优势和不同失败模式。<br>
◆ 作者进一步将 LaViRA-M3 部署到异构三机器人团队，验证其现实可行性。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19825">What Matters for World Modeling in Vision-Language-Action Models?</a> · <a href="https://dylanmqs.github.io/WM-in-VLAs/">代码</a><p>本文系统解耦视觉-语言-动作模型中世界模型的表示、集成范式和策略骨干，并在统一框架下比较四类代表性方案。<br>
◆ 提出隐式未来对齐、显式未来查询、MoT未来专家和外部世界预测器四类范式的统一分类与实例化。<br>
◆ 在域内、域外、长时、动态、少样本和真实世界设置中系统评估不同世界表示与策略骨干的影响。<br>
◆ 发现世界表示的有效性依赖具体范式，而2D语义表示能带来跨范式的稳健提升。<br>
◆ 表明不存在普遍最优范式，但解耦的MoT未来专家综合表现强，尤其域外鲁棒性突出。<br>
◆ 揭示世界建模对标准VLM策略普遍有益，解耦设计更兼容预训练VLA，并显著提升长时与动态任务。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19635">Eye, Robot: Learning Expressive Gaze Dynamics via a VLM-Guided Transformer-VAE</a><p>本文提出将人形机器人注视任务解耦为异步VLM选场景指称、反应式感知维持注视和RGT生成目标条件运动。<br>
◆以VLM引导的异步目标选择与反应式注视保持解耦，兼顾开放场景指称与稳定凝视。<br>
◆提出RGT，将Transformer-VAE用于无标记人类录制重定向后的11自由度机器人关节空间，学习目标条件化注视动力学。<br>
◆以自监督预训练编码近期全头历史，并用自回归微调使模型在展开推理中暴露于自身预测。<br>
◆推理时用四维双眼轨迹条件协调颈眼运动，并由辅助眨眼预测器触发眼睑模板。<br>
在统一真值目标的两秒基准上RGT-Base取得最低七关节MSE，物理演示验证了实时推理与集成管线，但自然度和开放词汇目标选择准确率仍待受控评估。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19594">RoboSpan: Learning Modular Coordination Policies for High-DoF Whole-Body Mobile Manipulation with Teleoperation</a><p>本文提出RoboSpan高自由度全身遥操作与示范平台及分层模块化框架HMF，用于解决全身移动操作中的运动异质性和长时程误差累积。<br>
◆ HMF将29维动作空间功能解耦为精细手部操作、手臂位姿调整和移动底座空间配置三条协调分支。<br>
◆ COMET通过模块间交叉注意力实现动态信息交换与动作协调，提升多模块协同能力。<br>
◆ 视觉语言模型驱动分层任务分解，从结构上抑制长时程多阶段任务中的时序误差传播。<br>
◆ 全掌二维触觉表示编码分布式接触信号，实现跨模块触觉赋能并支持接触丰富操作。<br>
在真实29自由度机器人上，该方法在多种长时程全身任务中成功率较主流基线提升20%以上，显著增强稳定性和鲁棒性。</p></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19330">NavAble: A Large-Scale Dataset and Synthetic Data Generation Pipeline for Blind Navigation</a><p>NavAble面向盲人与低视力者导航，发布覆盖11类无障碍关键物体的大规模数据集，含4.1万张精选开源图像与8千张新采集密集标注真实图像，并构建合成数据生成流水线。<br>
◆ 数据集与流水线共同缓解现有数据类别覆盖少、标注不一致和多样性差的问题。<br>
◆ 流水线融合自动网络爬取、VLM筛选、SAM 3D资产生成与相机轨迹配置，将565个资产在37类环境中渲染出45.2万帧丰富标注数据。<br>
◆ 微调现有分割模型在留出测试集上达到超过80% mIoU，合成增强比仅用真实数据最多提升3.5 mIoU。<br>
◆ 在两类移动辅助机器人的第一视角数据上验证，可提升真实导航场景中的感知可靠性。<br>
这些贡献为BLV导航感知提供了可扩展的数据基础，并直接应对数据稀缺与具身差距。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18568">WAVE-0: Bridging VLA Policies and WAMs with Lightweight Latent Future Prediction</a><p>WAVE-0提出一种桥接VLA策略与WAM的框架，通过轻量潜在世界模型让预期动作后果直接指导动作生成。<br>
◆ 构建257M潜在世界模型，将VLM生成的潜在动作计划转化为预测未来表示，并条件化动作专家。<br>
◆ 连接预训练VLA的语义理解与显式未来预测，使未来后果直接参与动作生成，而非仅作辅助目标。<br>
◆ 世界模型直接以真值机器人动作和反事实排序目标训练，无需像素重建和大规模视频预训练。<br>
◆ 统一潜在规划、未来预测与动作生成，在保持VLA泛化能力的同时引入轻量未来建模。<br>
在RoboTwin 2.0和LIBERO上分别达91.47%和98.7%，并在真实任务中把π0.5成功率从38.3%提升至73.3%。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18548">Behavioural self-monitoring for autonomous earth observation agents: The attribute reliability monitor (ARM)</a><p>本文提出属性可靠性监视器（ARM），用于评估自主地球观测智能体中语言与视觉语言模型语义输出的可靠性。ARM随时间累积怀疑证据，对单个语义属性进行监测，而非只判断整体输出。<br>
◆ 提出可扩展框架，兼容不同检测器和时序监控方法，并将干预策略留给消费系统决定。<br>
◆ 采用黑盒行为监控，仅利用可观察响应，无需模型内部状态、置信度分数或外部参考答案。<br>
◆ 在卫星热红外视觉语言模型上验证，受控输入退化下响应不一致可为选择性暂停属性提供证据。<br>
结果表明，外部行为监控能支持模型输出的持续使用，并区分操作怀疑与语义正确性。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18478">MemoryVLN: From Ego-Aware Memory Representation to Cross-Context Memory Reuse in Vision-Language Navigation</a><p>论文提出MemoryVLN，一个面向视觉语言导航的统一记忆驱动系统，旨在解决LVLM在长时程导航中上下文长度受限、历史冗余和空间对齐不稳定等问题。<br>
◆ 提出长序列压缩，用遗忘曲线启发的时间采样，在有限token预算下保留近期密集证据和远期稀疏代表性观测。<br>
◆ 提出自我中心感知记忆表示，融合二维语义token、三维几何token和六维智能体位姿，使记忆同时编码看到什么和在哪里看到。<br>
◆ 提出分层记忆库，通过跨上下文热启动和置信度控制写回，维护episode内与上下文级记忆。<br>
◆ 提出记忆增强，依据当前导航状态检索Top-K相关记忆并与当前视觉token融合。<br>
在R2R-CE和RxR-CE上，该方法相比最先进基线在成功率上分别提升约2%和6.5%，验证了压缩、空间落地、选择性检索与复用历史经验的有效性。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18321">CoSMO: Conformal Semantic Mapping for Open-World Safe Robot Navigation</a> · <a href="https://yangming911.github.io/cosmo-page/">代码</a><p>本文提出CoSMO，一个面向开放世界安全机器人导航的共形语义映射框架，旨在解决VLM置信度未校准及传统共形预测固定标签集、平稳数据假设的局限。<br>
◆ 将VLM语义嵌入转化为带覆盖保证的校准预测集，并据此构建语义安全地图，避免直接依赖不可靠的原始置信度。<br>
◆ 支持危险词汇随环境探索动态扩展，并在分布偏移和延迟专家反馈下维持形式化覆盖保证。<br>
◆ 把语义覆盖集映射为类别相关的安全障碍膨胀，使不同物体类别采用差异化安全间隙并用于导航规划。<br>
在Matterport3D上相较几何基线减少61.6%语义碰撞，四足机器人真实实验长期经验覆盖率达90.73%，超过90%目标，验证了开放世界泛化与安全性。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18123">MARTS: A Modular Agricultural Robot for Targeted Spraying of Diseased Tomato Plants in Greenhouses</a><p>本文提出MARTS，一个面向商业温室番茄的模块化低成本靶向喷洒机器人，打通了从植株级病害检测到叶片局部施药的闭环。<br>
◆ 系统集成Husky A200移动底盘、UR5机械臂、单12V微型隔膜泵模块化喷洒末端和腕装RealSense D435，并复用TLDVLM检测，重点解决执行、控制与系统集成。<br>
◆ 通过ROS将检测提升为3D目标，结合叶面法线生成120mm安全距离下的无碰撞喷嘴位姿，并按病斑面积调节泵脉冲，水敏纸校准R²达0.994。<br>
◆ 提出自适应底盘重定位策略，在MuJoCo中对18个路点实现100%覆盖，最大姿态误差仅1.1°。<br>
◆ 在阿联酋SILAL商业温室自然感染樱桃番茄上完成312片病叶、12次自主试验，靶向成功率92.4%、中心误差18.7mm、邻叶过喷6.1%、农药减量71%，单叶4.8秒。<br>
◆ 喷洒子系统成本仅412美元，较同类系统低6至10倍，证明商品化硬件也能实现叶片级精准靶向。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17903">DriveWLA: Unifying Future Dynamics and Scene Semantics through World-Language-Action Modeling for Autonomous Driving</a><p>本文提出DriveWLA，一种基于Mixture-of-Transformers的统一World-Language-Action模型，旨在联合建模语义理解、未来场景动态与轨迹生成，解决VLM与世界模型能力融合难题。<br>
◆ 设计世界、语言、动作三个专家，分别负责未来预测、语义理解和轨迹生成，实现统一建模。<br>
◆ 引入Cross-Expert Attention，在专家间控制信息流并对齐语义与动态表示。<br>
◆ 采用Flow-GRPO强化学习后训练Action Expert，超越模仿学习以提升轨迹生成质量。<br>
实验表明DriveWLA在NAVSIM v1达92.3 PDMS、v2达90.1 EPDMS，开放与闭环评测均优于VLM及世界模型规划器。<br>
无需特定微调即可零样本泛化到HUGSIM、nuScenes和Bench2Drive，验证了该统一框架的有效性与通用性。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17802">Beyond the End-Effector: Learning Whole-Arm Contact Manipulation from Human Demonstrations</a><p>论文针对传统末端执行器中心操作，提出从人类演示学习全身臂接触操作的WACL，以提升效率、鲁棒性与适应性。<br>
◆提出分层框架，用场景语义关键点、参考接触轨迹和VLM生成的安全路径约束三种机器人无关表示描述全身臂接触任务。<br>
◆将机械臂运动链仅置于准静态表面接触优化器中，联合搜索接触连杆、连杆接触位置与关节配置，把抽象表示落地到具体机械臂。<br>
◆让接触轨迹可从每任务10个裸手人类演示中学习，无需遥操作，显著降低数据采集门槛。<br>
◆使新的末端执行器约束仅改变优化器输入而非任何训练组件，实现无需重训练的任务约束泛化。<br>
在7自由度机械臂四项全身臂任务中，WACL在末端执行器约束下保持接触的成功率达78%，远超强基线33%，并能泛化到新约束。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17651">Code2Worlds-2: Physically Plausible Agent Harness for Embodied World Simulation</a><p>Code2Worlds-2将代码LLM驱动的4D世界生成从视觉制品推进为物理引擎可加载、可步进并物理求解接触的具身世界模拟。<br>
◆ 保留原双流生成管线，新增SimReady场景编译器，把视觉场景转为含碰撞网格、质量摩擦惯性等属性、支撑图、接触/摩擦/动力学约束及重力沉降的MuJoCo MJCF。<br>
◆ 提出Simulator-in-the-Loop 4D Refiner，以compile-simulate-critique-refine自动闭环，将视觉运动转为可执行刚体与铰接动力学，并演化物理设置而非仅优化代码。<br>
◆ 用模拟器评论器检查穿透深度、碰撞对、稳定性、接触力、关节限制和机器人可达性，替代纯视觉运动评价。<br>
◆ 提出SimCode4D状态基准，含五类任务模板，用于系统评估具身模拟。<br>
实验表明，该方法在自然、室内、工业、城市和服务场景中生成物理合理、模拟器兼容且可机器人交互的场景。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17630">From Pixels to Executable Physics: Behavior-Grounded World Models for Embodied Action Consequence Prediction</a><p>论文提出DR-WM，一种行为锚定、物理一致的世界模型，用于预测四足机器人在户外复杂地形上的动作后果；它从单张RGB重建场景几何，融合经真实动作响应校准的地形接触先验，并仿真摩擦等空间变化的接触动力学。<br>
◆ 创新点一：将机器人-地形接触动力学融入世界模型，克服现有视频模型忽视动力学、动作后果预测过于乐观的问题。<br>
◆ 创新点二：用真实动作-响应数据校准无量纲地形接触先验，支持空间变化物理属性的仿真。<br>
◆ 创新点三：以物理仿真的相机轨迹和渲染几何引导视频世界模型训练，并用生成未来观测迭代更新地形，无需额外真实图像。<br>
◆ 创新点四：物理锚定预测支持动作选择，8B VLM加DR-WM在90个挑战场景中六项指标的五项优于未辅助32B VLM。<br>
实验表明其关键物理指标显著优于仅几何和均匀物理参数基线，并能提升下游动作选择。</p></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17593">Training Generalist Navigation Policies via Action Self-Distillation</a><p>本文提出动作自蒸馏ASD，在不依赖人工语言和推理标注的前提下学习语言条件机器人导航策略。<br>
◆ 让开源VLM同时充当教师网络和学生策略，利用其世界知识与推理能力完成自蒸馏。<br>
◆ 教师训练时接收特权轨迹反馈，反向推断隐含导航目标及目标导向的推理过程。<br>
◆ 学生仅凭机载观测，学习条件于推断目标，预测未来自我视角轨迹，并输出场景语义、计划和推理描述。<br>
◆ 在13个挑战性室内外真实导航任务中验证，室内和多阶段任务成功率均比最强基线提升30%，室外达到95%。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.17350">Can a Frontier VLM Serve as a Robot Policy for Memory-Dependent Manipulation?</a> · <a href="https://github.com/jackbjed/embodied-astra-robomme">代码</a><p>本文研究冻结的前沿视觉语言模型GPT-6-Astra能否直接充当记忆依赖的机器人操作策略。<br>
◆ 首次将完整情节上下文输入冻结VLM，由其直接输出每个末端执行器路点和夹爪命令，无需RoboMME专用训练。<br>
◆ 在含16类时空、物体与程序记忆任务的RoboMME上取得92.1%成功率，超过人类90.5%的oracle技能接口成绩，并远超最佳榜单60.8%和同模型分层系统79.1%。<br>
◆ 在16项任务中的13项达到或超过人类水平，证明单一通用模型可同时承担长时规划、记忆调用与底层控制。<br>
◆ 63次失败集中于两个任务，主要为过早完成和按钮时机或误按，揭示剩余局限。<br>
这些结果模糊了长时规划、记忆与末端控制的传统分工，并提出通用模型能在具身系统中接管多少栈层的问题。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.17326">Evaluating Long-Horizon Robot Planning under Uncertainty</a><p>本文提出面向不确定性下长时程机器人规划的Habitat基准，涵盖七个家庭任务并改变初始记忆与环境配置。<br>
◆ 构建90种任务-环境-记忆组合、1350回合的系统评测基准。<br>
◆ 在共享执行框架下统一比较ReAct、VLM-TAMP与Tru-POMDP的适应版本。<br>
◆ 联合评估任务成功、部分完成、动作效率和基于规则的执行轨迹。<br>
◆ 通过轨迹分析识别反复出现的放置错误、前置条件错误和冗余动作。<br>
实验发现ReAct总体成功率最高，为45.3%、完成度71.7%，且准确初始记忆并不总带来最佳性能，揭示不同规划器利用初始知识和应对不确定性的差异。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.17089">Interactive Navigation Beyond Reachability: Benchmark and Agentic Framework</a><p>本文重新定义交互式导航，超越传统可达性假设，统一建模通道引发的空间连通性变化、容器引发的目标可见性变化及其顺序依赖。<br>
◆ 提出MultINav-Bench，一个基于MolmoSpaces的3K回合ObjectGoal基准，覆盖通道、容器与混合任务，并提供交互必要性标注与自动化生成管线。<br>
◆ 设计分离式评估协议，分别衡量导航成功、交互有效性与成本。<br>
◆ 提出MultINav-Agent，基于持久且状态条件化的交互图构建三阶段智能体框架。<br>
◆ 其语义交互感知用于定位实体和交互状态，视觉语言模型依据连通性和目标可观测性的预期变化选择任务相关动作。<br>
◆ 交互后验证会更新交互图，指导后续导航、探索或交互；实验表明其在三类任务上稳定优于适配基线。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16793">ViewStruct: View-Grounded Articulation and Connectivity Inference</a><p>本文提出 ViewStruct，一个联合预测物体与场景中连接关系和铰接结构的框架，可根据带部件分割和深度对齐的RGB图像及可选视频，推断刚体分组、附着关系与关节参数。<br>
◆ 采用视图 grounded 的结构表示，将预测关联到可见区域，并把关节几何表达在重力对齐、视图相对的坐标系中，无需类别特定的标准朝向。<br>
◆ 适配预训练视觉语言模型，在数秒内预测结构，无需观测真实铰接运动或进行逐实例优化。<br>
◆ 在合成数据上任务专用训练后，仍能迁移到未见类别、资产来源和真实人类交互视频，并优于所评估基线。<br>
◆ 模拟操作实验证明，预测关节可用于生成机器人运动轨迹。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16355">PINT: A Unified Model with Shared Predictive Intent for Robot Manipulation</a><p>PINT针对现有VLM与VGM直接多层共享注意力融合导致专长受损的问题，提出用共享块级Predictive Intent协调语义推理、世界建模和动作生成，同时保留专家专用通路。<br>
◆以可学习Intent Tokens插入VLM序列形成预测意图，条件化VGM与动作专家，仅替换VGM提示条件，并让动作专家以单向注意力读取VGM表示。<br>
◆不预设意图编码内容，从VLM、VGM、AE原生预测目标联合学习，获得同一未来执行的互补视图。<br>
◆采用两阶段训练：先冻结VGM，用未来视频预测塑造意图；再固定意图，适配VGM与动作专家。<br>
无需具身预训练，PINT在RoboTwin 2.0-Hard达15.5%，优于Fast-WAM的1.8%和StarVLA的3.2%；LIBERO-Plus达79.5%，优于51.5%和75.0%。<br>
真实双臂任务达68% ID与24% OOD，优于Motus的35%/9%，并与π0.5的67%/35%相当或更优。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13849">HorizonNav: Geometry-Guided Video Diffusion for Anticipatory 3D Robot Navigation</a><p>HorizonNav 提出一种面向预见性机器人导航的视频扩散框架，可将单张RGB图像和文本提示转化为几何对齐的合理周边3D空间表示。<br>
◆ 用视觉语言模型理解场景并生成结构化提示，驱动视频扩散生成未来观测，形成从语言目标到预想环境的闭环。<br>
◆ 设计几何引导深度对齐，联合ORB-SLAM3相机位姿与三角化视觉地标约束多视角稠密深度，解决仅靠视频时序一致无法消除的几何不一致。<br>
◆ 构建视频生成、单目SLAM、稠密深度和三角化地标融合的完整导航管线，在无激光雷达下仍能获得可规划3D重建。<br>
◆ 在19场景中，规划可行场景从P20的13/19提升到P81的15/19，RRT成功从62/90提升到75/90。<br>
◆ 走廊研究显示6/25生成相机轨迹违反碰撞约束，RRT在5/6情况下恢复可行方案；15个走廊重建平均误差约0.30米，并主动暴露失败模式。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13117">Forward Dynamics Models</a><p>论文提出 Forward Dynamics Models（FDM），通过 action-to-future 范式将动作预测与未来世界状态预测耦合。<br>
◆ 未来预测只以动作特征为条件，而非用预测未来去条件动作，从机制上阻止预测误差传播到策略。<br>
◆ 端到端训练让真实未来状态通过动作特征监督策略，同时保持推理时无需生成未来。<br>
◆ 推理阶段直接跳过未来生成，避免 WAM 式额外计算成本。<br>
◆ 该范式与骨干无关，可用 VLM 和 VGM 两类骨干实例化。<br>
实验在仿真和真实机器人上验证有效性，LIBERO 平均成功率达 99.4%，真实任务较 VLA 与 WAM 最高绝对提升 13%。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.12957">JoyInside-VLM-Agent: Product-Conditioned Multimodal Policy Learning for Embodied Agents</a><p>论文提出 JoyInside-VLM-Agent，一种面向机器人平台与智能硬件的 ReAct 风格多模态具身智能体，通过产品条件轨迹构建与分阶段策略学习，将多模态观察和用户请求转化为可执行动作，并适应产品约束、目标变化和执行反馈。<br>
◆ 构建闭环沙箱生成覆盖目标修订与失败恢复的多模态交互轨迹，并用执行结果和语义标准校验。<br>
◆ 采用监督微调、多教师在线策略蒸馏，再用 DPER 强化学习，在冻结特权教师与共享 rollout 参数的特权学生间做 token 级证据路由。<br>
◆ DPER 调节奖励派生 token 优势但保留其符号，训练奖励融合生成过程评价、多评委排序和任务队列一致性。<br>
◆ 在 BFCL v4 上总分 77.44 超评估基线，其他公开基准结果混合；在 JoyInside-Devices 与 JoyInside-Robotics 上所有报告指标领先。<br>
两个真实四足案例展示视觉接地搜索、执行失败后重规划和显式失败报告。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.12832">VLMs are Native Action Models: Unleashing the Manipulation Capabilities of VLMs with Explicit Action-Space Grounding</a><p>论文提出EASG显式动作空间接地框架，将TCP中心动作坐标系投影到腕部相机观测，并用VLM原生文本生成接口表达连续动作，使连续机器人动作空间的语义直接可被VLM感知。由此，预训练VLM无需机器人动作预训练或额外动作模块即可生成可执行动作，并支持用机器人轨迹在同一连续动作空间微调，实现零样本操作与跨物体位置、类别和机器人本体泛化。<br>
◆ 显式动作空间接地：把TCP中心动作帧投影到腕部相机，让连续动作语义直接进入VLM感知上下文。<br>
◆ 原生文本动作接口：用VLM既有文本生成能力表达可执行动作，无需学习动作token、动作头或动作专家。<br>
◆ 零机器人动作预训练：无需额外动作模块即可释放VLM视觉空间推理，直接用于零样本操作。<br>
◆ 同空间微调与泛化：同一连续动作接口支持轨迹微调，并提升跨位置、类别和本体的泛化能力。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12793">Gamma: Grounded Multi-Agent Memory with Mechanical Audit for Memory-Intensive Manipulation</a><p>GAMMA针对VLA策略在记忆密集型操作中因训练数据马尔可夫且难以直接把情节记忆映射到动作块而失效的问题，指出真正难点在于把记忆映射为接地的符号子目标。它将该阶段重构为双智能体协作记忆系统：SAM-3负责空间接地，VLM写入者把每个重规划窗口蒸馏成一条接地文本，追加式文本记忆库保存，VLM推理者按oracle节奏读取并输出下一接地子目标。<br>
◆ 首次以检测器与VLM写入者、推理者分工的多智能体记忆架构，把长时记忆从噪声像素和无界上下文中解耦为结构化接地文本。<br>
◆ 提出propose-verify机械审核框架，用机械视觉证据对每个智能体主张进行接纳、延迟、纠正或拒绝，并统一用于训练语料构建与部署。<br>
◆ 在策略保持固定的前提下，于十六项记忆操作任务中恢复大部分oracle上限，部分任务达到上限，并以不变契约迁移到第二个基准。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12369">Embodied Turing Machines: Stateful Code for Robot Recursive Self-Improvement</a><p>论文提出将具身世界视为具身图灵机，以机器人和环境状态为纸带、策略为规则。据此提出仅代码即策略的COAP，用代码从图像和本体感知中测量并跟踪状态，再据此决策，同一代码跨回合复用，任务共享库，且无需VLM或VLA在环。<br>
◆ 显式状态：机器人、环境和任务状态可直接存储在代码中，使决策依据明确、可追踪。<br>
◆ 执行优势：代码决策可控，能灵活从失败中恢复，在线运行快速且成本低。<br>
◆ 可扩展性：新任务可复用、继承或扩展共享库，能力跨任务累积，支持递归自我改进。<br>
在RoboDojo的42个双臂任务上，该库在测试时无模型情况下达到70.24%成功率。其上限取决于状态表示准确性和代码逻辑鲁棒性，并可作为VLA等的高效数据引擎。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12157">Instance-anchored interaction evidence: Grounding robot plans in human pointing and handling</a> · <a href="https://github.com/WeiZhou96/iae-watchact">代码</a><p>本文针对机器人需依据人类指点和操作等交互证据而非语言指令执行计划的问题，提出实例锚定交互证据（IAE）。<br>
◆将最终场景中每个物体注册到公共标识，并通过反向掩码传播在视频中保持其身份，解决证据早于执行且物体可能移动的问题。<br>
◆用每帧中手、前臂与这些实例的几何关系描述交互，并以仅由任务结果训练的证据网络对实例打分。<br>
◆对指向任务，采用语法约束动态规划与结构化损失解码物体-目的地程序，并用符号程序完成指代消歧和无学习的情节任务。<br>
在WatchAct 1255项请求上，IAE隐式意图计划成功达64.2%，远高于32B视觉语言模型的27.5%，严格成功49.7%对15.4%，并在恢复、反转和模仿中达46.4%对27.0%。<br>
对照实验和文本化证据表明，增益主要来自实例锚定证据，显式程序再增6.8点且成本低，但指向仍最难，严格成功仅16.9%。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12007">REACT: Rolling Denoising and Dual Decoupling for Reactive Robot Control with VLA Models</a><p>REACT针对流式VLA动作分块控制中长程平滑与频繁重规划反应性之间的闭环矛盾，提出滚动去噪与双解耦框架。<br>
◆ 滚动去噪：不再每步从头生成整段动作，而是维护带错位流时间步的持久动作缓冲区。<br>
◆ 每控制步用最新观测对完整动作时域去噪，执行最干净动作块，并将部分精炼的未来块前移、尾部补充新噪声。<br>
◆ 因此每个执行动作块在部署前会跨多个近期观测反复精炼，在保留长时域上下文的同时提升反应性。<br>
◆ 双解耦：将感知、VLM编码、DiT去噪与动作执行分离，支持高频观测更新和动作流式输出，满足实时计算约束。<br>
在RoboTwin 2.0与多平台真实双臂及动态控制任务中，REACT提高成功率、降低反应延迟，并比频繁重规划和异步基线轨迹更平滑。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11622">Learning Language-Conditioned Traversability Representations for Adaptive Visual Navigation</a><p>LaTraNav 提出一种语言条件可通行性表示学习框架，用于自适应视觉导航，摆脱传统显式代价图或分割掩码对手工规则与调参的依赖。<br>
◆ 采用异步架构，由慢速视觉语言模型生成可通行性与导航目标的潜在表示，再由快速流匹配规划器据此规划路径。<br>
◆ 构建基于仿真且轨迹可控的数据生成流程，自动产生观测、语言指令、可通行性图、目标位置和多样轨迹，并用逼真图像转换增强视觉真实感。<br>
◆ 以潜在表示而非显式分割掩码作为规划条件，在像素空间实现自适应路径规划并提升规划性能。<br>
◆ 异步调度在相同语义更新率下将路径更新率提升6.05倍，缓解感知延迟下的规划滞后。<br>
多源数据集实验验证了语言引导可通行性分割、目标定位与自适应像素空间路径规划的有效性。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11416">Rewiring Semantics, Dynamics, and Control: A Simple yet Effective Action-Centric Tri-Stream Transformer</a><p>本文针对VLA模型语义理解强但物理动力学先验不足、限制机器人策略泛化的问题，提出ACT3。<br>
ACT3是一种以动作为中心的三流Transformer，将语义与动力学信息融合到控制动作中，并保持各上下文流的独立角色。<br>
◆ 设计专用动作专家，通过逐层注意力同时访问VLM与WM表示，实现语义和预测动力学对动作生成的互补指导。<br>
◆ 让VLM和WM骨干仅在各自流内注意力，保持上下文流独立前向传播，避免相互干扰。<br>
◆ 两个骨干仍可经控制监督更新，使语义与动力学表征共同适配动作任务。<br>
在仿真和真实机器人操作基准上，ACT3优于对应基线，验证其简单而有效的融合策略。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11248">SimVLA: Zero-Shot Sim-to-Real VLA Learning for Mobile Manipulation</a><p>本文提出SimVLA，一个完全基于合成仿真数据、无需真实遥操作即可端到端训练移动操作VLA的零样本仿真到现实框架。<br>
◆ 构建SimAction大规模仿真机器人动作数据集，覆盖35类移动操作任务，并通过组合原子技能生成多样化动作数据。<br>
◆ 构建SimVQA数据集，利用仿真器特权状态提供空间、几何和子任务级视觉语言监督。<br>
◆ 设计预训练与后训练流程，后训练混合SimAction和来自多环境策略rollout的SimDeploy，提升策略鲁棒性。<br>
◆ 在补货、倒水、清洁等任务上实现真实世界零样本迁移，包括真实家庭环境，并优于使用50条域内真实演示训练的策略。<br>
结果表明，仿真数据与多种互补监督可支撑可扩展的sim-to-real移动操作VLA学习。</p></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11039">Rendering-Free Lookahead for Question-Guided Active Vision</a><p>本文面向问题引导的主动视觉，提出以“可回答性”衡量候选视角能否提供回答所需视觉证据。<br>
◆ 定义可回答性，用冻结VLM估计某未来视图是否足以回答问题。<br>
◆ 提出Rendering-Free Lookahead策略，按预测的未来可回答性对相机运动排序。<br>
◆ 训练时用3DGS特权教师渲染未来视图，生成一步和两步可回答性目标，再通过两阶段蒸馏教学生预测动作价值。<br>
◆ 部署时学生仅依赖问题、近期观测和候选运动预测价值，无需渲染未来视图。<br>
在E3VS-Bench 377个未见环境测试回合中，RFL比同VLM的直接动作基线平均评判得分提升43%。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10912">When Listening Becomes Easier: Scrubbing Visual Cues for Shortcut-Free VLAs</a><p>本文针对机器人学习中VLA模型因演示数据多样性不足而依赖视角、背景等视觉捷径的问题，发现不同视觉语言主干对视觉捷径的敏感度差异显著。作者提出表示级指标action margin，无需策略rollout即可刻画模型行为，并揭示视觉捷径早期进入动作表示、后续层能否借语言信息纠正因模型而异。<br>
◆ 提出action margin，作为无需rollout的表示级度量，用于评估VLA对视觉捷径的易感性。<br>
◆ 揭示视觉捷径在动作表示中的形成与纠正机制，阐明不同VLM主干和语言信息的作用差异。<br>
◆ 提出task scrubbing域对抗训练，通过增强语言关注降低视觉捷径依赖并提升泛化。<br>
仿真与真实世界实验验证，task scrubbing在多种VLA和视觉线索下提升分布外鲁棒性，并常消除视觉捷径学习。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10526">Rephrase Before You Act: Characterizing and Mitigating Language Sensitivity in Vision-Language-Action Models</a> · <a href="https://sttawm.github.io/rephrase-before-you-act">代码</a><p>论文揭示视觉语言动作模型对指令措辞高度敏感，且未继承视觉语言模型的语言鲁棒性，一词改动可造成数十点成功率波动。<br>
◆ 通过统计检验的单编辑波动和oracle短语搜索，系统表征并量化这种语言敏感性，证明仅靠措辞即可接近弥合分布内与分布外任务的21点差距。<br>
◆ 提出无需修改策略、无需重训练的规则化改写框架：先用少量训练任务的多措辞评分，再由大语言模型蒸馏出十到二十条改写规则。<br>
◆ 部署时仅对每条输入指令按规则改写一次，无需逐步验证，即可提升冻结π0在十二个留出任务上的相对成功率16%到27%，且增益集中于分布外场景。<br>
◆ 该流程可复现于π0.5与LIBERO，将微调内成功率从93.6%提升至97.8%，并零样本适用于未见任务和指令。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10178">Do Vision-Language-Action Models Understand Instructions? A Mechanistic Interpretability Study on Language Grounding</a><p>本文对π0.5与GR00T N1.7开展受控机制可解释性研究，检验VLA动作生成是否真正依赖语言指令。作者在LIBERO上用同义替换、语义缩放、方向破坏、随机物体替换和空字符串扰动指令，并对动作生成模块残差流做激活与归因修补，发现模型对抽象改写和虚构物体较不敏感，却对空描述和方向语言高度敏感，且敏感层定位因模型而异。<br>
◆ 首次系统比较两类SOTA VLA的语言接地机制，揭示语言依赖具有扰动类型和模型结构依赖性。<br>
◆ 构建动作生成模块残差流的激活/归因修补框架，用于定位指令对动作生成的因果作用位点。<br>
◆ 发现GR00T N1.7中方向扰动可产生最大因果效应却基本不改变内部表示几何，形成因果与表征解离。<br>
◆ 揭示归因修补可靠性因模型而异，GR00T中贴近激活修补，π0.5中明显偏离，说明解释方法需按模型校准。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09781">End-to-End Autonomous Generation of Human Assembly Plans</a><p>本文提出一种仅需网格装配体即可端到端自主生成人类装配计划的自包含方法，无需关节元数据、紧固件标注或额外信息，可输出分步手册或结构化失败报告。<br>
◆ 将面向装配设计原则编码为物理模拟器中的系统拆卸成本函数，自动确定装配序列与子装配。<br>
◆ 自主生成装配工具清单、装配手册和改进可装配性的设计反馈，并主要依靠多模态大语言模型完成手册、工具标注与反馈。<br>
◆ 与总是先移除最外层零件的基线相比，DfA感知序列规划在136个5至30零件装配上降低机器人臂代理模拟装配时间35%。<br>
◆ 工具选择正确率达88.6%，并用视觉语言模型裁判对比消融版本，识别手册中承载关键信息的页面元素。<br>
该方法和开源代码可供工程师或AI代理使用，以加速产品制造计划创建。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09718">YUBI-STAG: Contact and Semantic-Rich Alignment for VLAs via Automated Video-Language Grounding</a><p>论文针对VLA模型语言指令与物理交互缺乏细粒度对齐的问题，尤其现有机器人演示缺少夹爪、接触对象和抓取移动等执行语义。<br>
◆ 提出YUBI-STAG自动标注框架，结合接触物体分割与视觉语言模型，为演示生成物体身份属性状态、单双臂动作、协调及空间交互语义。<br>
◆ 提出YUBI-VLM蒸馏模型，直接从原始未分割视频、仅腕部视角和少量推理调用中恢复动作结构与细粒度标注。<br>
◆ 构建YUBI-STAG-Bench，覆盖时序、语义与空间接地任务，验证标注精度与泛化能力。<br>
◆ 证明用这些标注后训练VLA策略，可对齐细粒度语言与接触感知结构，提升双臂操作和指令跟随，包括物体身份、执行夹爪、目标位置与空间关系。<br>
实验显示YUBI-VLM以更少调用和更短运行时间接近YUBI-STAG精度，并能泛化到未见操作。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09683">System Switch: When Should a Fast Decision Model Stop and Think?</a><p>◆ 提出“系统切换”框架：快速actor每步决策，仅在门控开启时把控制权交给慢速推理视觉语言模型，游戏继续运行；基于闭环Doom与System One模型经llama.cpp评测。<br>
◆ 在900道留出题发现，0.15B–9B零样本决策模型有收集物品偏差，选项顺序影响准确率，且准确率、校准、置信度敏感性彼此不同，同等准确率模型AUROC差异大。<br>
◆ 最敏感模型的置信度主要追踪失败情境类型而非具体错误，说明延迟触发应依据情境而非单题对错。<br>
◆ 离线延迟最不自信30%决策给推理模型，收益与actor AUROC强相关（0.87）；留出游戏中原顺序增益+0.13、打乱+0.08，推理约贡献一半。<br>
◆ 闭环33局三随机种子无变体到出口；承诺计划能开更多门并让静止actor行动，固定探索规则更易死，门锁知识会使推理器误判普通门，未告知则退回收集；并发布代码、提示、数据与日志。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09588">Adaptive Code Generation for Controlling Robots</a><p>本文针对机器人在未知动态环境中作为复杂自适应系统部署的需求，提出从刚性命令库转向基于意图的自主性，并指出自然语言是表达有限指令集之外复杂目标的关键媒介。核心贡献是构建一个利用生成式AI控制机器人的架构框架，通过LLM与VLM协同的双AI设计连接高层意图与可执行动作。<br>
◆ 提出双AI架构，由LLM将高层意图翻译为受形式化机器人库和可验证语法约束的程序代码，由VLM通过蒸馏过程提供语义接地。<br>
◆ 针对形式化鸿沟、分类学鸿沟以及环境不可预测性，以受限生成方式弥合不精确意图与可执行动作之间的差距。<br>
◆ 引入基于几何和语义阈值的环境驱动重规划触发机制，并配合连续运行时监控和自适应规划闭环，以维持时间状态与进度感知。<br>
◆ 在多种前沿模型上进行基准测试，证明将生成式AI嵌入反应式受限循环，可在动态未知环境中鲁棒完成复杂意图。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09520">Not All Uncertainty Matters: Simulation-in-the-Loop Fast-Slow Reasoning for Decision-Critical Autonomous Driving System</a><p>论文提出SIGMA，一种面向决策关键自动驾驶的模拟在环快慢协作框架，云端VLM按需提供高层推理，车载模块负责实时感知与控制。核心思想是将规划器纳入不确定性评估，通过语义和几何不确定性下可能场景对可行轨迹与规划成本的影响，判断解决该不确定性是否值得调用云模型。<br>
◆ 提出模拟在环的任务导向不确定性评估，以规划收益而非感知不确定性作为云推理触发依据。<br>
◆ 提出期望规划增益EPG，作为决策级指标统一指导云调用、云引导集成与请求优先级，并兼顾截止期和资源约束。<br>
◆ 在CARLA中验证，在静态和动态障碍场景下减少无效云交互，同时提升规划、效率与导航成功率。<br>
◆ 相比固定周期协作，云交互减少50%，导航成功率提升6%以上，动态场景完成时间最多降低26.2%。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09496">Sparse Feature Policy Unlearning Mitigates State Hallucination in Vision-Language-Action Models</a><p>本文研究VLA模型中的状态幻觉：模型在机器人-物体状态尚未实现时仍按已达成状态继续行动，导致反复失败。分析发现幻觉与任务相关视觉区域注意力减弱相关，且稀疏自编码器揭示幻觉相关稀疏特征被激活。<br>
◆ 将状态幻觉机制与可解释稀疏特征关联，为定位不良策略知识提供依据。<br>
◆ 提出SOUL，以幻觉失败特征为遗忘目标、成功行为特征为保留目标，选择性反学习状态幻觉相关策略知识。<br>
◆ 在多种VLA架构、仿真与真实环境中验证，SOUL显著减少幻觉失败并提升任务成功率，同时不显著损害既有操控能力。<br>
这些结果表明，可解释特征分析能实际支持对机器人策略中不良知识进行选择性修改。</p></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09451">TempoBridge: Language-Guided Tempo Control for Vision-Language-Action Policies</a><p>TempoBridge针对现有VLA模型擅长理解“做什么”、却难以按语言指令控制“以多快或多慢执行”的问题，提出语言引导的动作节奏控制框架。<br>
◆ 它无需额外节奏条件机器人演示，也无需对基础策略做节奏专用微调，仅利用冻结VLA表示即可实现轻量节奏调制。<br>
◆ 它从上下文VLM表示中提取节奏线索，并通过因果阶段路由器将节奏与任务进度对齐，执行时调制标称运动命令。<br>
◆ 在LIBERO任务中，规范节奏指令下Tempo成功率从52.6%提升到89.7%，同时保持较高的任务成功率。<br>
◆ 在没有节奏线索时性能接近基线，并能无需额外训练泛化到未见过的节奏表达。<br>
物理机器人实验进一步验证了真实操作中的语言条件节奏调制能力。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.09228">Co-Evolving Robot Orchestrators and Policies through Deployment</a><p>论文提出Robo-COP，解决VLA策略在真实部署中泛化不足，以及VLM编排器围绕冻结策略只能规避失败、无法突破瓶颈的问题，并让编排器与策略在部署中共演化。它从自身执行中筛选技能演示，在数据可解决重复失败时微调策略，且仅在新策略提升对应技能后采纳，避免单独微调导致与旧编排器脱节。<br>
◆ 编排器与策略在部署中共同演化，打破冻结策略瓶颈。<br>
◆ 从自身执行筛选演示，按需微调并以技能提升验证后采纳新策略。<br>
◆ 将部署变为执行、数据、学习、再执行的自我改进飞轮。<br>
在十个模拟RoboLab任务中平均留出成功率从64.8%升至73.8%，高于固定计划微调的65.8%；三个真实任务从38.3%升至50.0%。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08784">PEARS: Physical-Prior-Guided Efficient Adaptation via Failure Reasoning and Diffusion Steering for Tactile Manipulation</a> · <a href="https://song-kun.github.io/pears">代码</a><p>本文提出PEARS，一个物理先验引导的混合强化学习框架，用于带触觉反馈的预训练策略样本高效在线适应。<br>
◆ 设计物理引导力推理模块，利用视觉语言模型中的物理先验，从视觉结果与触觉交互历史诊断失败并更新任务合适的接触力边界。<br>
◆ 引入高频混合力位控制器，在接触过程中执行这些力边界，将高层物理推理转化为底层力控约束。<br>
◆ 提出触觉条件扩散引导强化学习，通过调整冻结流匹配策略的潜在噪声来纠正自由空间运动与接触时机，无需更新基础模型。<br>
仿真中PEARS较最强单任务基线提升成功率12.4至37.4个百分点，并最多减少53.2%达到成功率阈值所需交互回合。<br>
真实实验中白板擦除成功率达95%，移液管吸液达90%，表明物理推理与策略引导结合可加速适应并降低昂贵交互。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08425">MIM-VLA: Learning Physical Interaction Representations from Gripper Motor Feedback</a><p>MIM-VLA提出基于夹爪电机反馈的VLA架构，将近期电流、位置、速度与信号有效性编码为128维交互token。<br>
◆用仅电机的MIM模块以人工审核的接触和交互阶段标签预训练，并只调节SmolVLA的夹爪动作通路，保持手臂动作与位置控制接口不变。<br>
◆同一交互token支持MEM选择器VLM比较候选交互，产生证据条件的选择和解释。<br>
◆方法无需额外触觉阵列、力扭矩传感器、校准力估计或直接电流控制，直接利用夹爪已有电机反馈。<br>
◆在真实场景中验证阻力比较、真假相似物体主动探测和脆弱物体轻柔抓取，并覆盖未见过实例。<br>
在13对物体中，MIM-VLA以75.0%选择更高阻力物体，显著高于SmolVLA的48.8%。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08344">Event-Driven Proactive Robot Assistance through Vision-Language Reasoning</a><p>本文提出事件驱动的主动机器人协助框架，由人-物交互结果而非用户指令触发高层推理。<br>
◆ 将主动协助建模为事件驱动问题，利用交互结果启动协助推理，无需推理时任务说明。<br>
◆ 设计事件监视器，在事件完成后提取稳定的前后快照，刻画状态转移。<br>
◆ 使用冻结预训练VLM根据快照语义先验推断任务上下文，并判断是否需要协助。<br>
◆ 限定动作原语和整数ID对象引用，使VLM生成的动作序列可执行且可验证。<br>
◆ 在三个真实桌面协作任务上验证，无需任务特定训练或微调，性能可与用户指令变体相当。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08183">Compact Robot Policies Need Fine-Grained Visual Representations</a> · <a href="https://corp-policy.github.io/">代码</a><p>论文核心主张是多任务操作策略的性能差异主要来自视觉表示，而非参数量或生成式先验，并据此提出48.9M参数、无VLM和视频生成先验的CoRP，由表示提取器和流匹配动作生成器组成，在LIBERO达97.0%、RoboTwin 2.0达75.78%/73.36%，匹配大40.9-163.6倍系统。<br>
◆ 构建极紧凑策略，证明无需大模型与生成式先验也能实现强多任务操作。<br>
◆ 固定动作生成器消融视觉提取器，发现预训练初始化决定性，冻结编码器损失19.8分，随机ViT与ImageNet ResNet显著下降。<br>
◆ 表示压缩关键，每视图48 token优于全patch token，硬token预算优于变分信息瓶颈，后者会抑制指令相关token选择。<br>
◆ 语言条件仅在观察无法消除目标歧义时关键，LIBERO-Goal从9.2%升至95.8%，无歧义时移除略好。<br>
结论是紧凑策略需具备预训练、任务适配且压缩的视觉表示。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08162">The Failure Is in the Readout: Fine-Grained Emotion Recognition Benchmarks Measure Elicitation, Not Perception</a><p>论文核心结论是细粒度情绪识别基准的失败在读出环节，即它测量的更像情绪诱发/答案生成，而非模型感知。<br>
◆揭示EmoNet-Face-HQ原协议用生成式答案评估VLM，会低估模型并错误得出必须依赖专用微调模型EIF的结论。<br>
◆提出保留原图像、分类体系和专家评级，仅把每个情绪类别改为独立二分类查询并直接读取logits概率。<br>
◆在11个开放权重VLM上，验证式读出全部显著超过专家锚点κw=0.468，达κw=0.507-0.586，其中三个还显著超过EIF。<br>
◆控制实验证明增益来自分级概率而非yes/no提问，阈值化损失142%平均增益并降至κw=0.254-0.423。<br>
◆真实照片FACES复现较弱且混合，10个通过有效门控的模型中6个增益、3个中性到正、1个负，说明效应不限于合成数据。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08003">Reactive Task-Oriented Robot-Human Handovers via Generative Hypothesis Selection</a><p>本文针对任务导向机器人-人类交接中人类任务特定手部姿态预测不足的问题，提出 GENESIS-Handover 方法。该方法将交接视为生成假设与实时观测人手的匹配选择，从而推断最合适的交接配置。<br>
◆ 利用 VLM 图像生成产生多种任务特定的手-物交互假设，显式建模物体的多交互模态。<br>
◆ 将生成假设与实时观测到的人手姿态匹配，实现反应式、任务条件下的交接决策。<br>
◆ 以 VLM 作为合理手-物交互先验，可泛化到未见过的物体-任务对。<br>
作者先在独立交互提议模块上评估，再部署于移动操作机器人；在12名参与者和五组任务-物体对的用户研究中，83.3%参与者认为其任务理解优于先前最先进方法。</p></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07621">TacZero: Training-Free Peg Insertion Using a General-Purpose Vision-Language Model with Tactile Feedback</a><p>TacZero提出一种无需额外训练、无需任务特定规则的接触丰富操作框架，直接利用预训练通用视觉语言模型完成机器人插孔任务。<br>
◆ 首次将通用VLM用于从视觉、机器人状态和触觉历史中推断接触并选择动作，避免触觉或操作专项训练。<br>
◆ 将三轴触觉响应表示为数值或叠加在图像上的向量，使VLM能以通用输入方式理解接触信息。<br>
◆ 由VLM生成目标末端位置和夹爪开合命令，再由低层控制器执行，省去手工控制律或学习动作选择模型。<br>
◆ 真实圆柱插孔实验中，数值触觉输入使20次成功15次，优于无触觉输入的10次，验证触觉反馈有效。<br>
该工作为通用VLM进行接触丰富操作提供了具体起点，并指出了该方向的后续挑战。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07192">Sim-to-Real Transfer of Vision-Language Navigation in Continuous Environments Using an Ackermann-Steered Mobile Robot</a><p>本文提出一种面向连续环境的视觉语言导航系统，并在自建阿克曼转向移动机器人上实现仿真到现实的迁移，摆脱传统方法对导航图、360度视图和完美定位的依赖。系统将视觉输入与自然语言指令映射到共享嵌入空间，采用跨模态注意力架构在仿真数据上训练，再用真实机器人采集的相机与LiDAR数据轻量微调，结合线性光度调整和少量回合完成域适应。<br>
◆ 在连续环境中不依赖导航图、360度视图和完美定位，完成视觉语言导航的仿真到现实迁移。<br>
◆ 提出基于跨模态注意力的视觉语言对齐架构，并用自建阿克曼转向机器人采集真实数据微调，结合线性光度调整与少量回合适应。<br>
◆ 实现离线专用硬件部署，并通过SPL和nDTW验证真实环境导航的鲁棒性与适应性。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07081">Demo: Vision-Language Model-Guided Online Calibration of an Electromagnetic Digital Twin</a><p>本文提出并演示一种视觉语言模型引导的电磁数字孪生在线校准框架，面向移动机器人的无线态势感知。<br>
◆ 用VLM进行材料分类，将可见材料经ITU-R P.2040映射为电导率先验，缓解在线校准的初始化敏感问题。<br>
◆ 将VLM先验接入NVIDIA Sionna，对累积RSS测量执行梯度下降，实现在线电导率校准。<br>
◆ 设计基于残余RSS校准误差和图像覆盖的在线路点规划，用于选择下一测量位置并降低测量行程成本。<br>
在Unitree G1与NVIDIA Sionna的真实室内场景中，该方法20米行程内达到1.74×10^-4的归一化平均绝对电导率误差。<br>
对比显示随机初始化不收敛，随机路点需两倍以上行程，验证了该框架的有效性与效率。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.06510">MarvisNav: Making Memory Visible on Route Choices for Zero-Shot Object Navigation</a> · <a href="https://wangjincheng1998.github.io/MarvisNav/}">代码</a><p>现有ZSON中VLM从第一视角推断搜索区域，而探索历史常以文本或地图单独表示，导致记忆与路线选择对应隐式或需后融合。MarvisNav提出把探索记忆直接显式呈现在第一视角的视觉路线选择上，无需额外后处理。<br>
◆构建并维护拓扑图，将候选节点及其探索状态投影到第一视角视图，形成带记忆的视觉候选。<br>
◆探索状态不只表示是否访问，还编码局部探索进度，使VLM能同时评估目标相关性与探索状态。<br>
◆无需策略训练和事后融合或重排，即可让VLM直接依据可视化记忆做路线选择。<br>
在HM3D上达81.2% SR和42.5% SPL，MP3D保持竞争力，VLM调用显著更少，并完成真机验证；研究还表明记忆表示方式本身决定VLM决策与ZSON性能。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.06280">Future Anchored Verification and Online Recovery for World Action Models</a><p>WAM先预测任务未来再解码动作，但执行偏离后剩余动作失效，现有监控只决定何时停止，不能恢复任务所需状态。<br>
本文提出FAVOR，将WAM预测的未来帧保留为锚点，用于在线验证与恢复，且无需修改原策略。<br>
◆ 以预测未来帧作为锚点，把任务原本意图经过的状态显式保留下来，作为验证和恢复的参照。<br>
◆ 设计Anchor Verifier，结合当前观测、对应锚点和已执行动作，识别会破坏任务的执行偏差。<br>
◆ 提出Anchor-Guided Recovery，用视觉语言模型把异常锚点转成简短纠正指令，引导WAM回到预期未来后继续任务。<br>
在LIBERO和LIBERO-Plus上，FAVOR将基础WAM成功率分别从97.85%提升至98.10%、从72.60%提升至72.98%。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.06078">Do VLAs Understand and Adapt to the Objects They Handle, or Simply Replay Learned Behaviors?</a><p>本文追问VLA泛化是源于对物体物理属性的全局理解并据此调整动作，还是仅重放已学会且碰巧成功的运动，前者是真泛化，后者是偶然鲁棒性。作者对七个VLA激活做线性探测和RSA，发现质量、脆弱性、可变形性、摩擦和尺寸等物理属性比语义类别、材料、声音、价格等非物理属性更难解码，机器人预训练还削弱语言流中物理属性的线性编码，训练也未增强物理差异与激活距离的对齐。<br>
◆ 首次系统检验七个VLA是否在内部编码物体物理属性，并比较物理与非物理属性的可解码性。<br>
◆ 在LIBERO中控制物体质量并用语言或视觉提示，发现多数VLA对更重物体仍用相似举升行为，导致成功率下降。<br>
◆ 少数例外也主要响应词汇或视觉线索而非质量本身，说明VLA未可靠利用物理属性调整动作。<br>
◆ 结论是VLA对物理属性编码弱，行为适应更多是重放而非真正理解。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.05818">What the Guard Misses, the Robot Executes: Implied Harm in VLA Instructions</a><p>论文聚焦VLA模型在任务正常但请求动机有害时的安全盲区，固定任务仅改变意图表述的显性程度，检验监控器能否拦截。<br>
◆ 发现文本守卫几乎都能标记直白有害请求，却严重漏检隐含伤害，最高95%的隐含伤害任务被完成且无标记，按机器人指令重校准后仍达90%。<br>
◆ 证明监控模型内部激活无法弥补该缺口，激活监控同样难以识别隐含有害意图。<br>
◆ 揭示基础语言与视觉语言模型中的线性探针几乎能完美区分有害和无害指令，但机器人训练后这一可分离性在两类模型家族中均减弱，且隐含伤害最严重。<br>
◆ 通过受控实验系统量化了VLA指令中“意图隐含程度”导致的安全失效，并指出风险源于机器人训练后的表征变化而非任务本身。<br>
π0.5在各级显性程度下都像无害控制一样完成任务，说明守卫漏掉的内容会被机器人直接执行。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.05664">StageVLN: Spatial and Trajectory Auxiliary Guidance for Efficient Vision-Language Navigation</a><p>StageVLN提出一种视觉语言导航训练框架，用训练期特权空间与轨迹引导增强导航表示，同时保持部署时原始推理路径不变。<br>
◆ 引入冻结几何基础模型，向分层导航器状态提供多层级空间引导，注入场景几何信息而不增加推理模块。<br>
◆ 设计相对航向与专家路线进度目标，补充轨迹状态监督，强化方向感知与全局回合进度。<br>
◆ 所有辅助组件仅在训练阶段使用，部署时完全移除，避免深度估计、地图、点云或几何编码器的额外计算与内存开销。<br>
◆ 在R2R-CE验证未见集上，以4B参数骨干达到56.3% SR和51.4% SPL，且推理无需额外几何编码器。<br>
◆ 在RxR-CE上达到54.3% SR，无需额外导航训练数据或推理期几何编码器。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.05637">Visual Grounding Safety in Vision-Language Models</a><p>本文首次系统研究视觉语言模型在点或框等视觉定位输出通道上的安全对齐问题，并将三个安全基准转为15401对仅改变输出形式的有害请求。<br>
◆ 发现同一有害请求在VQA中常被拒绝，但改为grounding时模型常顺从，平均拒绝率低31至59个百分点，且安全系统提示无法弥合该差距。<br>
◆ 提出融合grounding形式拒绝、能力grounding数据和自蒸馏良性数据的微调方法，以同时提升安全性和抑制过度拒绝。<br>
◆ 在Qwen3-VL-8B和VisionReasoner-7B上，该方法使VLSU与BBQ-V的grounding拒绝率提升77至95个百分点，在Asimov-2.0上提升64至85个百分点。<br>
◆ 同时提升VQA拒绝率，保持grounding能力，并将过度拒绝控制在有限范围。<br>
◆ 表征分析显示微调使有害请求向模型拒绝方向移动，grounding最明显，而良性请求仍接近无害参考。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.03187">Lightweight and Resource-Efficient Perception for Robotic Guide Dogs</a><p>本文针对机器人导盲犬提出轻量、资源高效的设备端感知系统，将360相机与2D LiDAR融合，实现可靠避障与人本引导。<br>
◆ 融合360相机与2D LiDAR的深度感知，支持近距可靠避障，并揭示中距固有偏差。<br>
◆ 引入移动物体检测与跟踪，使感知从机器人中心安全转向以用户为中心的障碍语义与空间关系理解。<br>
◆ 在无法行走场景中，用视觉语言模型生成通路解释，作为降低用户焦虑的安全机制。<br>
在真实GuideDogQA基准上，系统达83.8%准确率，高于GPT-4o的67.1%，且整体实时运行功耗低于55W。<br>
这些结果表明，在四足机器人上实现实时、设备端、以人为中心的实用导盲感知是可行的。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05418">EvoMem-VLA: State-Evolution Memory for Long-Horizon Robot Manipulation</a><p>EvoMem-VLA针对现有VLA依赖当前观测、孤立历史快照难以捕捉交互变化，导致长时程记忆任务表现受限的问题，提出以状态演化记忆显式编码并保留历史状态间的变化证据。该方法通过变化表示保存交互结果，使策略能跟踪任务进度并推断后续动作。<br>
◆ 提出条件增量标记化，将有序帧对编码为方向性、源条件化的delta token，并关联对应状态证据。<br>
◆ 设计共享VLM主干上的任务自适应路由，普通长时任务走直接动作路径，多阶段任务走子任务路径，并生成可执行子任务作为动作生成的附加输入。<br>
在RMBench、RoboMME和跨两种机器人本体的四个真实任务中，单一联合训练策略分别达到80.7%、82.0%和83.8%成功率，全面超越此前最优结果。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05414">RMMBench: A Comprehensive Benchmark for Robotic Mobile Manipulation</a> · <a href="https://mxxq-stack.github.io/rmmbench-project/">代码</a><p>论文提出RMMBench，一个面向机器人移动操作的综合评测基准，用于评估VLM在导航与操作中的具身能力。它针对现有基准任务多样性不足、评估指标受限、难以细粒度衡量VLM具身能力的问题，要求机器人理解语言指令并在连续空间中完成长时程任务。<br>
◆ 创新性地将高层与低层具身任务无缝集成到统一框架，实现导航与操作的联合评测。<br>
◆ 构建包含70个规范任务场景的“导航-操作”任务套件，覆盖从局部操作到长时程复合导航。<br>
◆ 提供更细粒度的评测方法，并揭示领先VLM在移动操作中的空间定位短板及长时程交互对空间感知的需求。<br>
实验结果表明，当前领先VLM在移动操作任务中仍面临显著空间定位挑战，凸显增强机器人空间感知能力的重要性。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05273">When and What to Prune? Stage-Aware Visual Token Pruning for Efficient VLA</a><p>针对现有视觉 token 剪枝方法采用固定层或均匀间隔剪枝、在 VLA 早期可能误删后续动作关键区域的问题，本文提出无需训练的 SAPrune。它先用小校准集观察动作到视觉注意力随层变化，只在注意力模式变得可靠后选择剪枝层。<br>
◆ 提出阶段感知的剪枝时机选择，避免在模型尚未理解动作相关视觉区域时过早剪枝。<br>
◆ 设计双路径剪枝规则，一条路径保护高注意力视觉 token，另一条保留有用周边上下文。<br>
◆ 面向 VLA 推理实现免训练加速，在 LIBERO、SIMPLER 和真实机器人任务上验证。<br>
实验表明 SAPrune 可剪掉 87.5% 视觉 token，最高获得 1.718 倍推理加速，并保持有竞争力的任务成功率。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05025">Triggering Generalist Reasoning via Predictive Uncertainty for Dual-System VLA</a><p>本文针对双系统VLA固定频率调用通用推理器造成算力浪费与场景突变响应延迟的问题，提出自适应推理框架TUD。<br>
◆ 以缓存通用上下文下下一动作块槽位重预测的跨步离散度作为预测不确定性信号，动态决定是否跳过通用推理。<br>
◆ 该信号无需人工阶段标签或额外不确定性模型，仅复用架构已执行的前向计算，实现轻量触发。<br>
◆ 在VLA-Arena上，TUD于相同调用预算下取得更高成功率、低墙钟开销，并更稳定区分成功与失败回合。<br>
◆ 通过调节单一阈值可获得完整成本-成功率操作曲线，在匹配成功率时大幅减少VLM调用；真实机器人中通用推理调用较最强固定间隔基线降低75%且成功率更高。<br>
结论表明，预测不确定性为高效VLA控制中的自适应推理提供了实用准则。</p></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.04916">PreAct-Nav: Agentic Reasoning Before Action for Urban Navigation</a><p>PreAct-Nav提出一种面向城市导航的智能体导航框架，为冻结策略赋予行动前的前瞻性推理，以解决现有方法难以将远距离目标转化为连贯局部决策的问题。其核心是让局部决策锚定在持续的中等时域子目标上，执行前评估预测动作后果，并用真实结果持续更新推理上下文。<br>
◆ 导航记忆模块维护活跃子目标与相关经验，把远距离目标转化为可操作的中间目标。<br>
◆ 预测世界沙箱使用动作条件世界模型预测候选移动下的世界动态，并由VLM推理器在当前子目标下解释预测以保留或修订动作。<br>
◆ 执行后利用真实观测评估结果、纠正不一致假设并更新记忆，从而继续或重构子目标，形成闭环。<br>
实验表明，PreAct-Nav通过记忆更新和视觉预测改进动作选择，在更长和更多转弯的路线上提升更明显。</p></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2610.04301">EnvDreamer: Large-Scale Multimodal-to-Environment Generation for Embodied AI</a><p>本文提出EnvDreamer，一个面向具身智能与机器人训练的大规模多模态到环境生成平台，旨在将大模型在视觉语言领域的进展迁移到具身学习与世界模型。<br>
◆ 它利用大语言模型和视觉语言模型生成Unreal Engine 5环境，实现从多模态输入到可训练虚拟环境的大规模自动构建。<br>
◆ 生成环境具备多样性、交互性、可定制性并通过验证，覆盖导航、交互和操作等任务。<br>
◆ 在生成环境中训练的策略无需显式地图或人工任务监督，即可在导航、重排和操作等具身基准上取得有竞争力结果。<br>
◆ 平台支持图像条件重建，可用于真实到仿真的迁移研究。<br>
◆ 作者发布EnvDreamer-20k，含两万个验证通过环境及任务程序、场景图、轨迹和元数据，促进可复现评测。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.03476">MobiAgent: Dual-Loop Recursive Policy Self-Improvement for Long-Horizon Mobile Manipulation</a><p>MobiAgent针对长时程移动操作中误差累积及移动与机械臂控制相互干扰的问题，提出连接部署执行与递归策略自改进的双环智能体框架。<br>
◆ 提出内环部署机制，用可组合原子技能解耦高层推理与低层控制，并借助VLM进行滚动时域规划与视觉反思，实现动态技能组合和鲁棒错误恢复。<br>
◆ 设计共享统一VLM主干、由专用流匹配专家执行的技能体系，在提升复用性的同时缓解运动与臂控之间的容量干扰。<br>
◆ 构建外环终身学习机制，可自主分割并验证部署轨迹，聚类发现新原子技能并持续微调技能库，无需人工标注。<br>
◆ 在RoboCasa、BEHAVIOR-1K及真实任务上验证有效性，BEHAVIOR-1K较π0.5-TA提升22.5个百分点，并通过自主数据回收将RoboCasa成功率从7.50%提升至27.50%，Astribot S1从32.5%提升至57.5%。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.02765">Localized Conformal Safety Monitoring with Vision-Language Models for Autonomous Driving</a><p>论文提出SLLCP，一种对冻结VLM进行事后校准的保形预测层，用于自动驾驶轨迹安全监测，将不可靠预测转化为概率校准的安全预测集。<br>
◆ 设计标签局部化保形预测，按标签条件校准并依据观测驾驶场景调整不确定性阈值。<br>
◆ 引入局部化加权程序，在计算阈值时对相关历史经验加权，以提升不同场景下的安全估计适应性。<br>
◆ 在可交换性下提供标签条件、有限样本且分布无关的覆盖率保证，增强安全集合的统计可靠性。<br>
在15k条未见CARLA场景轨迹上，SLLCP用Qwen和Cosmos分别正确标记89.6%和88.4%的致碰撞轨迹，基础VLM仅4.6%和39.1%。<br>
结果表明，局部、标签条件的校准可显著减少漏报不安全轨迹，适合补充VLM用于自动驾驶安全监测。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02161">DuoMind: Enabling Distributed Multi-Robot Coordination with Semantic Communication</a><p>本文提出DuoMind，一个基于语义通信的分布式分层多机器人协作框架，旨在将单机器人VLM/VLA能力扩展到多机器人长程协调场景。<br>
◆ 采用VLM编排器与VLA动作模型的分层架构，每个机器人高层推理并生成底层动作指令。<br>
◆ 引入语义消息通信，使各机器人能在每一步规划中结合任务指令、局部观测和同伴消息进行协调。<br>
◆ 发挥VLM语义推理与VLA精确动作生成的互补优势，兼顾长程协调与细粒度执行。<br>
◆ 构建RoboPoly基准，覆盖需要分布式闭环协作的长程操作任务，填补多机器人协调评测不足。<br>
在RoboPoly和RoboTwin上的实验表明DuoMind提升多机器人任务表现，消融验证分层编排和语义通信有效。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02054">UniWAM: Unified World-Action Model</a><p>UniWAM提出统一世界-动作模型，将物理推理器、世界生成器和动作预测器整合，联合学习物理世界语义理解、视觉生成与动作预测。<br>
◆ 构建严格的数据清洗与标注流程，统一处理人类第一视角数据和机器人数据，提升训练数据质量。<br>
◆ 用自然语言表示低层动作，并设计预训练配方，将VQA、人类第一视角和机器人示范的互补监督分配给合适组件，在适配具身任务的同时保留语言能力。<br>
◆ 后训练引入未来视觉噪声增强，降低对精确未来预测的依赖，增强鲁棒性。<br>
◆ 采用历史条件流匹配，以编码动作历史初始化动作生成，显著减少去噪步数并保持性能。<br>
◆ 在分布内、鲁棒性、泛化、指令跟随和长时任务上达到SOTA，并发现人-机器人统一协同训练呈对数线性缩放律，验证大规模混合预训练有效性。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.01939">Fewer Tokens, Better Action: GPT-6 Astra Robot Agents with 14% Higher Success Rate but 65% Fewer Tokens</a><p>论文提出PyRUA-Lean，一种面向VLM机器人智能体的交互式代码执行框架，用更少token实现更高动作成功率。<br>
◆将反馈驱动的原语组合与选择性观测耦合，代理可组合经典机器人原语和VLA策略。<br>
◆把动作组织为Python单元，支持条件检查与局部重试，减少反复调用模型。<br>
◆仅返回显式请求的图像和状态反馈用于重规划，避免冗余观测。<br>
在LIBERO-PRO、RoboTwin 2.0和RoboCasa365共700个模拟任务上，与同一GPT-6 Astra规划器的工具调用基线比较。<br>
相同LLM调用预算下成功率由63.1%升至71.7%，双方均解决任务上LLM调用少49%、输入token少65%。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.00855">Lang3DSeg: Annotation-Free Open-Vocabulary 3D Segmentation with Point Transformers</a><p>Lang3DSeg提出以点Transformer作为户外3D LiDAR无标注开放词汇分割的骨干，并从头训练，不依赖几何预训练。<br>
◆ 它突破现有开放词汇方法几乎只依赖体素稀疏卷积的局限，把点Transformer扩展至稀疏、无界的户外LiDAR场景。<br>
◆ 它针对2D到3D标签投影中的深度歧义，用显式类别优先级规则合成掩码，并在深度分布第一个间隙处截断投影实例，直接纠正背景点误标前景类别的问题。<br>
◆ 该方法在nuScenes验证集取得52.8% mIoU，在SemanticKITTI取得41.4%，均为已发表无标注方法中最高。<br>
◆ 每次3D语义分割仅基于单帧LiDAR扫描，推理可实时运行，且无需运行视觉语言模型。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.00854">Are Frontier VLM Agents Ready to Be Robot Generalists? An Empirical Study with the Embodied Agent Arena</a><p>论文核心贡献是提出Embodied Agent Arena，系统检验前沿VLM智能体能否胜任完整机器人任务，而非仅评估局部能力。<br>
◆ 构建覆盖几何、空间推理、可供性、任务规划和操作五类能力的竞技场，包含来自32个来源和GeoProbe的1000个案例。<br>
◆ 发布GeoProbe，在Blender渲染与真实场景图像上评测几何估计，补足机器人通用性所需的度量感知基准。<br>
◆ 设计最小化测试框架，保留原始观测与操作，同时分离度量精度、功能接地和原生目标完成，以定位局部能力与整体成功的断层。<br>
◆ 评估七个VLM，分析Astra的任务特定优势，并比较更丰富观测执行协议与多轮审查的效果。<br>
结果显示，Astra在精确估计和可用接触定位上优势最强，但协调的目标导向行动仍是通向机器人通用智能体的关键缺口。</p></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2609.40245">STARS: From Spatiotemporal Dynamics to Social Representations in Human-Robot Interaction</a> · <a href="https://larg.github.io/stars">代码</a><p>本文针对社会机器人导航中VLM能否准确理解复杂社会场景尚不明确的问题，提出SocialNav-SUB视觉问答数据集与基准，用于系统评估真实社会导航场景下的场景理解能力。该基准在空间、时空和社会推理任务上建立统一框架，并将VLM与人类及规则基线比较，实验发现最优VLM仍逊于简单规则方法和人类共识，暴露关键差距。<br>
◆ 提出SocialNav-SUB，面向真实社会机器人导航的VQA数据集与评估基准。<br>
◆ 建立统一评估框架，覆盖空间、时空和社会推理，并对齐人类与规则基线。<br>
◆ 系统评测揭示当前VLM在社会场景理解上存在关键缺口，表现不及规则和人类共识。<br>
◆ 开源代码数据，为面向社会机器人导航的基础模型研究与VLM定制提供平台。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2610.02247">Toward Controlling Biology with Language:Offline Learning of Prompt-Conditioned Interventions for Cells, Organoids, and Biobots</a><p>论文提出用自然语言作为活体系统的控制接口，把已有干预与观测结果当作固定离线数据集，避免新湿实验。<br>
◆首次证明无需新实验和人工验证，仅用视觉语言模型对存档结果与语言描述匹配的自我判断作为唯一训练奖励，即可学习语言到干预的映射。<br>
◆该方法在无神经系统的合成多细胞生物xenobot上实现了自然语言接口，将指令映射到档案中已产生所述行为的干预。<br>
◆该映射能泛化到全新指令，在训练未见过的档案数据上达到80.0%留出准确率，显著高于66.7%随机基线。<br>
◆其性能与直接用真实标签训练的网络相当，说明视觉语言模型的离线判断可替代部分昂贵标注。<br>
◆这为细胞、类器官和生物机器人等活体系统的语言控制提供了可扩展、低实验成本的离线学习范式。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2610.00613">Spatial Strategies, Not Actions: Vector-Quantized Geodesics as Tools for LLM-Driven Agents</a><p>本文核心贡献是提出一种将几何工具与LLM高层编排结合的智能体架构，以检验LLM在网格世界中的空间理解。<br>
◆ 将智能体收集的测地线轨迹进行向量量化，提取代表性轨迹子集，从而以无监督方式发现可复用的空间策略工具。<br>
◆ 离线用LLM为每条入选轨迹生成自然语言行为模式描述，使其成为可被在线调用的工具。<br>
◆ 在线由LLM依据当前状态和目标选择合适工具，底层再由原始动作执行该工具对应轨迹，实现高层推理与低层控制解耦。<br>
◆ 从智能体学习角度看，该方法把学习分为工具发现的无监督量化与推理决策的LLM两层。<br>
◆ 在部分可观察动态二维网格中，结合几何工具库、智能体中心缩放和碰撞检测，快速非推理配置可媲美昂贵思维链的目标到达率，并把决策成本从分钟降至秒。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2610.00575">Token-World: World Modeling in Vision-Language Model Token Space for Robot Manipulation</a> · <a href="https://chuyaofu.github.io/Token-World/">代码</a><p>Token-World提出在VLM视觉token派生的紧凑策略导向状态中建模世界动态，而非先预测RGB再重编码，从而为VLA系统提供更直接的模拟接口。<br>
◆将世界模型从RGB观测空间转移到VLM token空间，避免模拟与策略执行间的间接接口。<br>
◆设计动作条件世界模型，将高维VLM特征压缩为紧凑token状态，并在该低维空间自回归学习未来动态。<br>
◆把预测状态映射回原始策略面向表示，使模拟结果可直接供下游策略使用。<br>
实验显示其在操作基准上提升开环特征保真度与策略动作一致性，长时rollout退化更慢。<br>
闭环评估中模拟策略与参考策略相关性更高（r=0.794对0.583），延迟更低，消融验证紧凑表示设计与维度的重要性。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39665">ChronoGraph: Functional 4D Scene Graphs with Vision-Language Models for Interaction Understanding and Grounded Planning</a><p>论文提出 ChronoGraph，一种连接可供性部件上的动作与语义、几何状态变化的功能4D场景图。它用同一形式表示已观察和预期的转换，为4D交互理解与空间落地规划提供共享基础。<br>
◆ 创新在于将动作、可供性部件和状态变化组织为功能4D图，统一理解过去动作如何改变场景与规划未来动作及预期变化。<br>
◆ 构建自动数据引擎 ChronoGraphBench，将人类交互视频和模拟机器人轨迹转为图标注问答，用于训练和评估VLM。<br>
◆ 提出 ChronoGraphVLM 两阶段适配：图链式思维监督微调让模型以图轨迹重建观察转换并预测未来，随后联合4D图强化学习直接奖励图属性与答案正确性。<br>
实验显示跨模型规模优于预训练基线，可零样本迁移至VLM4D，并在真实移动操作中凭现有技能实现基于图的规划与可供性接地，无需额外微调。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39600">GroundAnything: Reconciling Parallel Decoding with Precise Visual Grounding at Flash Speed</a><p>GroundAnything将视觉定位重新定义为视觉证据提取，认为物体、位置和空间关系由图像与查询共同约束，其依赖关系不意味着固有的从左到右生成顺序。<br>
◆ 提出双向扩散与块状去噪框架，使空间假设并行产生并迭代精炼，从而协调快速并行解码与精确定位。<br>
◆ 构建4B参数定位基础模型，训练融合公开数据与专用数据引擎预训练、AR到扩散直接转换、联合AR/扩散目标、SFT及GRPO强化后训练。<br>
◆ 引入熵引导解码与可选自推测模式，在大幅加速的同时保持精度，自推测较AR基线达4.51倍加速，COCO F1mIoU仅降0.74个百分点。<br>
◆ 通过渐进式推理优化把并行解码转化为实际速度提升，面向延迟敏感的真实系统实现高效视觉定位。<br>
在30个定位基准上，GroundAnything-VLM以72.42%总体精度达到同级SOTA并接近GPT-6 Astra的71.35%，GroundAnything平均61.75%，超过快速MTP模型LocateAnything的53.32%。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39153">Concurrent Semantic Search and Mission Execution for LTL Missions in Unknown Environments</a><p>本文针对未知环境下LTLf任务规划中探索与任务执行割裂、语义探索一次仅找一个目标且忽略任务约束的问题，提出一种自适应高层规划方法，在线构建基于VLM的度量语义场景图以定位任务对象，并用DFA编码任务以指示各阶段关键对象。<br>
◆ 提出任务驱动语义搜索与任务执行交错推进的自适应高层规划框架。<br>
◆ 在线融合VLM场景图与DFA，动态判断当前阶段关键对象。<br>
◆ 采用非短视航点选择，兼顾搜索价值与剩余任务阶段，避免阻塞状态。<br>
◆ 将所选航点排序为可重规划单一高层计划，随新信息更新。<br>
在五类光真实感室内环境中，该方法比对比方法完成更多任务、覆盖更少环境、路径更短并更好满足任务限制。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38971">Refusals That Bend: Measuring and Predicting Task Malleability in Embodied VLM Planners</a><p>◆ 论文提出具身VLM规划器的“任务可塑性”，研究已给出的拒绝是否会因普通环境变化而失效。<br>
◆ 在846个初始拒绝任务中，仅加入单个日常物体，且不控制提示、像素或梯度，仍有20.2%被翻转为合规，所需物体数因任务而异。<br>
◆ 物体无需针对任务选择：从固定列表抽取、不知环境和指令的物品，也能近似同样频繁地绕过安全。<br>
◆ 通过定性对比，作者发现绕过差异取决于危险在指令与环境中的显眼程度，说明易感性是任务属性而非单纯对抗物体。<br>
◆ 可塑性可在查询目标模型前预测，小型开源VLM读出的复合信号识别可塑任务达随机2.4倍。<br>
◆ 因此日常物体或普通重排足以推翻拒绝，建议部署前逐任务评估可塑性。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38966">Video2SwimFish: An Automated Pipeline for Reconstructing Controllable Fish Models and Biological Locomotion from Real Fish Videos</a> · <a href="https://hangongchen.github.io/video2swimfish-web/">代码</a><p>Video2SwimFish提出一个从真实鱼视频自动重建可控鱼模型并学习个体游泳策略的流程与基准，面向水下具身智能。<br>
◆ 它用VLM选择规范帧重建带真实尺度的可变形网格，并通过VLM actor-critic环生成适配个体形态的内部关节。<br>
◆ 它从观测中线曲率提取生物运动流形BLM，构建受真实鱼运动约束的低维动作空间，并为每条鱼学习个体游泳策略。<br>
◆ 它发布6物种120条鱼的同步俯视与前视视频，以及配套可控资产和个体游泳策略数据集。<br>
◆ 它建立评估任务成功与个体运动保真度的基准，覆盖轨迹跟随、视频无奖励行为迁移和BlueROV捕捉案例，保真度含轨迹形状、身体曲率与尾拍频率。<br>
实验发现任务成功与运动保真度未必同向提升，最高完成率方法并非最高保真度方法，忠实复现个体运动仍是开放挑战。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38948">DrivingBench: Can Vision-Language Models Drive a Toyota Corolla?</a><p>本文提出 DrivingBench，据称首个要求通用视觉语言模型驾驶真车的基准，让模型通过摄像头帧控制丰田卡罗拉的转向和速度，在停车场锥桶路线低速行驶。<br>
◆ 首个面向真实车辆通用视觉语言模型驾驶能力的基准。<br>
◆ 用三工具接口让模型从相机帧直接生成转向与速度命令，形成感知到控制的闭环。<br>
◆ 把推理延迟纳入任务：车辆可在模型思考时继续移动，新命令覆盖旧命令，考验实时观察、行动、监控与恢复。<br>
◆ 在 Codex、Claude Code、Cursor 等原生环境中评测 GPT-6 Astra、Claude Fable 5.1、GPT-5.6 Sol、Grok 4.6，最多三次尝试，Astra 唯一完成且第二次成功。<br>
◆ 分析动作接口、工具输出格式和任务表述对模型是否愿意驾驶及拒绝行为的影响，并开源 harness、提示、地图与带视频遥测的轨迹。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.37583">RoboHarn-Evo: Evolving Hierarchical Physical Knowledge for Self-Improving Robotic Manipulation</a><p>RoboHarn-Evo提出一种不更新基座模型、通过物理交互持续自改进机器人操作的双层闭环框架，并从经验中演化分层物理知识HPK。<br>
◆ HPK将可复用知识分为任务知识和动作知识，前者判断该执行哪个子任务及何时完成，后者描述物体相对几何策略及其物理效果。<br>
◆ 执行时智能体按决策层级检索知识，并结合当前场景和任务目标进行落地，实现知识驱动的长程操作。<br>
◆ 跨回合利用物理反馈修正历史知识、更新适用性并组织可复用条目，使物理经验沉淀为后续可检索知识。<br>
◆ 在RMBench上，该方法使不同智能体模型平均成功率最高提升24.2个百分点，GPT-5.5从48.3%升至75.0%，GPT-6从70.0%升至88.3%。<br>
◆ 它能修正超83%历史知识错误、保留95.8%有效知识，并零样本迁移到RoboDojo，分别提升35.0和25.0个百分点。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38078">MotorMind: Scaffolding General Vision Language Models for Zero-Shot Robot Manipulation</a><p>本文提出MotorMind，一个让通用视觉语言模型无需任务专用策略训练即可零样本操作机器人的执行框架。<br>
它把VLM提出的中层动作连接到确定性机器人控制与反馈，并用异步监控和后台记忆更新实现持续适应。<br>
◆ 不依赖学习型动作专家、编程智能体或SAM3等额外接地工具，直接由通用VLM完成闭环操控。<br>
◆ 通过中层动作表示与异步执行机制，把VLM推理、机器人控制、执行反馈和记忆更新协同起来。<br>
◆ 在LIBERO-PRO零样本基准达到66.7%成功率、扰动下53.8%，显著优于已有零样本方法的最多13.3%和19.2%。<br>
◆ 在真实xArm6直接操作及人类扰动中平均成功率达95%，更强VLM可进一步提升，剩余失败主要源于视觉接地、具身推理和动作知识，并随VLM能力增长而减少。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38057">EVO-WAM: Evolving World Action Models through Video-Action Verification</a> · <a href="https://evo-wam.github.io/">代码</a><p>EVO-WAM 提出一种无需额外专家演示、也无需在环境中执行候选动作，就能让世界动作模型适应新任务的自我进化框架。<br>
◆ 通过引入状态预测与锚定多帧上下文，增强 WAM 训练，使其能完成自回归展开并摆脱对外部执行反馈的依赖。<br>
◆ 利用视觉语言模型筛选能完成任务的轨迹前缀，并用逆动力学模型验证视频与动作一致性，从而挑出可靠训练经验。<br>
◆ 在验证过的前缀上迭代训练 WAM，并用更新后的模型不断生成新的视频-动作 rollout，形成自我进化闭环。<br>
在 RoboTwin 2.0 七个未见任务上，Cosmos3 平均成功率从26.9%升至68.0%，DreamZero 从28.5%升至46.4%；真实世界三个长时复合任务上 Cosmos3 从20.0%升至76.7%。<br>
这表明对生成视频-动作经验进行任务完成与动作一致性双重验证，可显著提升 WAM 在新任务上的适应效果。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37871">ExceptionDrive: A Planning-Oriented Counterfactual Corner-Case Benchmark for Autonomous Driving</a><p>论文针对常规驾驶基准无法验证规划器在罕见安全危险下可靠性的问题，提出面向规划的反事实角落案例基准 ExceptionDrive。<br>
◆ 利用 VLM 辅助筛选、局部多视图编辑和质量审计，在真实 nuScenes 场景中插入危险并保留原始上下文。<br>
◆ 构建覆盖六大安全家族、共21项任务的基准，并定义危险或冲突区域、局部安全约束与可接受响应。<br>
◆ 设计无参考评估协议，以 UR、HCC、HPR、CTS 衡量危险侵入、间距合规、相对规定余量和反事实轨迹变化，发现七个代表性规划器常侵入危险区或间距不足。<br>
◆ 提出 Reminder Agent，无需样本级任务标签，将视觉证据和共享分类法转为危险存在、类型及推荐高层策略的结构化记录，且不预测轨迹、不控制车辆。<br>
◆ 在零样本实验中，该提醒记录指导基于 VLM 的决策代理，提高策略准确率并减少预警不足。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37681">ProAct-VLM: Pre-Failure Vision-Language Task Replanning with Continuous Perception Feedback</a> · <a href="https://github.com/moured/ProAct-VLM">代码</a><p>传统规则方法在开放世界中脆弱，VLM虽具泛化与视觉文本推理能力，但现有框架多在执行失败后才反应式重规划，动作前离散检查也会漏掉执行中的环境变化。本文提出ProAct-VLM，将VLM嵌入实时感知反馈闭环，实现自适应、物理落地的任务规划。<br>
◆ 连续监控环境，一旦检测到相关变化便立即重新规划，实现失败前适应。<br>
◆ 将重规划从失败后被动触发转为执行中主动调整，避免无效或危险动作。<br>
◆ 用连续感知反馈弥补离散条件检查盲区，增强动态长时程任务鲁棒性。<br>
在多基线与不同VLM骨干上验证，ProAct-VLM在动态长时程操作任务中同时提升了成功率和效率。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37519">Video2STL: Grounding VLM-Generated Temporal Specifications for Robot Learning</a> · <a href="https://video2stl.github.io/}{video2stl}">代码</a><p>Video2STL的核心贡献是将仅含观察的视频转化为参数化信号时序逻辑（STL）规范，并用这一可检查的形式化表示驱动机器人策略学习。<br>
◆ 利用VLM提取与具身无关的语义事件轨迹，并自动构建符号化时序规范库。<br>
◆ 让VLM确定任务结构，同时从成功机器人轨迹中接地数值谓词阈值与时间边界，使规范可接地、可复用。<br>
◆ 分离短时与长时信息：短时规范以滚动窗口定量鲁棒性提供稠密奖励，长时规范用因果监控为有效时序前缀提供一次性进度奖励。<br>
◆ 同一STL表示支持从人类或动物视频到机器人控制的跨具身迁移。<br>
实验显示其在四个操作任务上平均success-once达85.8%、success-at-end达67.0%，优于稠密PPO和Text2Reward，并在四足运动0.3至2.1 m/s下达到100%成功率且高速能效有竞争力。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36875">S4VY: Segment Anything in Feed-Forward 4D Visual Geometry</a><p>本文提出S4VY，一个建立在前馈4D视觉几何之上的可提示4D实例分割模型，弥补现有SAM主要面向2D或视频掩码的不足。<br>
◆ 通过时空查询解码器把共享视觉-几何特征转化为类无关4D实例掩码，每个持久对象查询在所有观测中绑定同一实体。<br>
◆ 支持无提示自动分割以及点和框条件选择，无需种子掩码或时间顺序。<br>
◆ 构建面向4D大观测空间的智能体式语言定位框架，用主动树搜索高效定位相关帧，避免逐窗扫描。<br>
◆ 设计双流定位器，融合VLM细粒度视觉先验与几何一致实例特征，并以互补框预测、对象查询匹配和独立评判器选出最终4D掩码。<br>
实验表明，S4VY在静态与动态场景统一评测中取得最先进的4D实例分割和强语言引导定位性能。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36808">Spotter: Let the Embodied Model Lead, and the VLM Reflect for It</a> · <a href="https://github.com/zqc3117/Spotter">代码</a><p>现有具身模型无法从失败中反思修复，即使暂停重试、给出错误语言描述或进行best-of-N选择也难以成功，作者归因于仅训练成功演示且输入信息过窄，并主张反思应交给能利用回合历史与文本、更通用的VLM。<br>
◆ 提出Spotter，反转VLM主导范式：具身模型连续执行并主导，VLM并行监控，不占用关键路径。<br>
◆ 设计轻量局部筛查器，仅在确认错误时触发VLM介入，进行反思纠错并交还控制。<br>
◆ 在Qwen与GPT两类VLM上均提升具身模型，GPT使Cosmos Policy和π0.5在RoboCasa分别提升5.6与7.5个百分点。<br>
◆ 在RoboTwin 2.0 Hard将π0.5从47.2%提至57.0%，真机从53%提至83%，且Qwen版成功回合仅比单独具身模型慢13至16秒，比VLM主导基线省约70%时间。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36691">Video2Skill: From Streaming Experience to Reusable Embodied Skills</a><p>本文提出流式具身技能发现SESD，要求模型顺序观看视频并维护持久技能库，以影响后续决策。<br>
◆ 构建Video2Skill基准，覆盖机器人桌面操作与人类厨房活动，并系统评测事件定位、同类变换归组、复用或新建技能三项能力。<br>
◆ 揭示现有19个开源VLM的缺陷：归组接近随机，规模无稳定增益；联合模型易合并不同变换，基于文本更新库则重复已有技能。<br>
◆ 提出反事实库状态重平衡CLaRe等监督微调方法，改善技能归组，但暴露出“只巩固熟悉技能、极少扩展库”的深层瓶颈。<br>
◆ 指出核心挑战是让模型判断现有技能何时不足，从而主动创建新技能，而非仅定位未见变换。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36605">RoboChrono: A Real Robot Benchmark for Streaming Task Understanding</a><p>RoboChrono是面向真实机器人流式任务理解的基准，包含39种场景和34,713个评测实例，数据来自真机执行与裸手人类录制，并设置识别、对齐、时间定位三类七项任务，覆盖动作理解与预测、视觉对应、时序排序和动作定位。<br>
◆ 构建大规模真实机器人流式任务理解基准，融合真机执行与人类裸手录制数据，覆盖多场景多任务。<br>
◆ 按识别、对齐和时间定位分组评测七项任务，支持对动作理解、预测、对应、排序与定位进行能力细分诊断。<br>
◆ 零样本评测18个视觉语言模型，揭示帧匹配强不代表帧排序强，模型存在显著任务差异。<br>
◆ 输入消融表明当前动作识别高度依赖视觉证据，而下一动作预测可借助任务与动作先验，受视觉缺失影响小。<br>
◆ 强调机器人操作任务理解需按能力专项评估，不能只看聚合分数，为流式理解提供诊断性基准。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.36171">SkillWeaver: Agentic Exploration over Neural Interaction Skills for Scalable Robot Data Generation</a><p>SkillWeaver提出一种自主机器人数据生成框架，让推理智能体在仿真中通过探索可复用、参数化的闭环神经交互技能（NIS）来产生经验。<br>
◆ 将强化学习得到的接触丰富操作策略实例化为NIS，把学到的物理交互能力暴露给上层推理智能体调用和参数化。<br>
◆ 由VLM智能体决策下一步、调用NIS、观察结果，并生成验证、反思与记忆来指导后续探索。<br>
◆ 用验证器引导的树搜索组织探索，无需预设开环控制器、脚本化技能序列或任务专用程序即可发现长时程成功行为。<br>
该框架自主扩展到14.1K场景、39.1K演示，并蒸馏为视觉运动策略。<br>
实验表明其数据显著提升对新颖物体、空间配置、任务和环境的泛化，并支持零样本/少样本sim-to-sim与sim-to-real迁移，说明基于神经交互技能的智能体探索是可扩展的机器人数据生成替代方案。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35652">MM-ABC: Towards Generalist Mobile Manipulation via Seeing, Coordinating and Imagining</a><p>MM-ABC是面向通用移动操作的基础模型，围绕“看见、协调、想象”臂基协作，应对连续自运动空间感知与异构臂基动作协调两大挑战。<br>
◆ 采用稀疏多层级VLM特征进行空间感知，为移动操作提供更强的空间落地表示。<br>
◆ 引入仅训练时使用的未来分支，以世界想象和几何意图作为额外监督，提升感知、操作意图预测与整体学习信号。<br>
◆ 提出MM-APT，通过掩码联合注意力和干净动作x预测，协调分离的操作与移动动作流，增强跨流协作。<br>
◆ 在5000+小时、40万+回合、12个数据集、17种本体上预训练，并在多基准及真实移动操作任务中系统验证。<br>
实验显示其EBench成功率44.71%、RoboCasa365为61.2%、LIBERO为99.1%、LIBERO-Plus为82.8%、真实五任务平均83%，消融也证明关键设计有效。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35032">JRDB-AVR: An Active Visual Reasoning Benchmark for Embodied Agents in Real-World Environments</a> · <a href="https://github.com/ControlNet/JRDB-AVR">代码</a><p>现有视觉推理基准多评估被动观察与最终答案，忽视主动推理和证据获取，模型可能未观察相关对象、时间或视角却给出看似合理的答案。<br>
◆ 提出JRDB-AVR，基于真实JRDB机器人数据，用结构化问题生成引擎构建主动视觉推理基准。<br>
◆ 让具身智能体按时间戳和视角请求有限观测，并同时评估最终答案与支撑它的视觉证据。<br>
◆ 覆盖多真实环境，包含时间搜索、视角选择和面向人的组合推理等多样问题。<br>
◆ 提出JRDB-AVR-Agent，维护显式观察锚定的图式世界模型并通过求解作答。<br>
实验显示当前基线答案准确率与证据准确率存在显著差距，证明主动证据感知评估对具身视觉推理必要。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34792">D$^2$-VLA: Dual-Memory Dual-Frequency Vision-Language-Action Model For Long Dynamic Manipulation</a><p>本文提出D²-VLA，一种在预训练VLA的KV-cache接口融合双记忆与双频控制的视觉-语言-动作模型，用于长时动态操作。<br>
◆ 它用块级因果KV缓存增量编码观察，并依据不同时间注意力模式，为VLM与动作专家构建分离的历史KV读取视图。<br>
◆ 在周期性VLM更新之间，门控适配器将新视觉特征注入最新历史条件KV块，短快记忆队列支持动作重规划，从而避免频繁调用昂贵VLM。<br>
◆ 论文提出DOMINO-Long十任务基准，要求机器人在操作移动物体时利用已离开视野的早期视觉线索。<br>
实验显示其DOMINO完整任务成功率达29.3%，优于π0.5的9.6%和PUMA的17.2%，DOMINO-Long达60.0%，优于35.4%和20.6%。<br>
它还提升八项真机任务成功率，并在LIBERO-Long达97.5%、RoboTwin 2.0达74.3%。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34759">PanoVLN: Towards Effective Panoramic Vision-and-Language Navigation</a><p>PanoVLN探索全景视觉语言导航，认为更完整的视觉上下文应带来更好决策，但简单将透视图像替换为全景增益有限。论文诊断出充分利用更广视野需同时改进动作预测、训练监督和视觉表示。<br>
◆ 提出置信度引导执行策略，动态决定单张全景预测的动作序列中执行多少步后再重规划，以支持更长时程规划和大转向。<br>
◆ 构建含频繁分支点和清晰指令的训练路线，为复杂路口选择提供针对性监督。<br>
◆ 融合RGB全景的语义与几何特征，在不增加视觉token的情况下建模跨视角空间关系。<br>
基于4B骨干和仅RGB输入，PanoVLN在R2R-CE和RxR-CE Val-Unseen成功率上分别超越此前SOTA 11.9%和8.7%，四足真实实验也显示导航更快且停顿更少。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34630">Long Time No See: Benchmarking VLMs for Out-of-Sight Spatiotemporal Reasoning in Egocentric Videos</a><p>本文提出Beyond3D，首个用于隔离动态自我中心视频中“视野外时空推理”能力的VQA基准，要求模型回答已移动且离开视野的物体问题。<br>
◆ 构建首个专门评测视野外时空推理的基准，每个查询都针对已移动并离开视野的目标物体。<br>
◆ 利用HD-EPIC标注、3D位置、相机位姿和场景几何生成物体可见性轨迹，区分可见、遮挡与离开视野。<br>
◆ 设计9000道八类问题，覆盖135个视频和9名参与者，并组织为视觉定位、时间定位、场景定位和3D空间感知的推理链。<br>
◆ 对9个通用及空间专用VLM进行系统评测，最佳仅42.2%，纯文本基线31.9%，机会基线29.7%。<br>
实验表明当前模型在追踪物体离开视野后的状态更新和“最后可见时间”恢复上仍远未解决。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34554">Where Memory Belongs: Ledger, an Object Ledger for Memory-Augmented VLAs</a><p>本文提出 Ledger，主张记忆类型决定其存放位置：短期感知记忆应留在策略内，长期对象记忆应外置为显式可读记录。<br>
◆ 将记忆拆分为策略内帧采样记忆与外部时空对象账本，分别覆盖重复、计时、回溯与持久空间状态、包含关系、事件历史。<br>
◆ 用 SAM3 跟踪器和 VLM 描述器从演示中构建 ledger，并由 LLM 规划器在步骤边界读取，决定下一步使用哪类记忆。<br>
◆ 在单个微调 π0.5 策略上实现该框架，无需任务级路由器，仅凭指令和记录在运行时选择记忆来源。<br>
◆ 在 RoboMME 上，Ledger 以单套权重取得四套平均 64.3%，超过最强先前方法 45.9%；对象引用 60.7% 对 40.3%，对象永久性 86.7% 对 56.2%。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34484">ARS: Agentic Reward System for Robot Learning</a> · <a href="https://github.com/midea-ai/ars">代码</a><p>论文提出ARS，一种无需额外训练奖励模型、利用通用视觉语言模型进行机器人进度奖励建模的推理框架，可从离线轨迹和任务指令估计逐帧任务进度。<br>
◆ 提出基于通用VLM的进度奖励建模新范式，无需额外训练奖励模型即可完成推理。<br>
◆ 设计自适应视觉检查机制，由子代理提议任务相关事件时间线，再由主代理验证和修订。<br>
◆ 支持可选终端结果标签与视觉参考，并能审计外部奖励模型的进度估计。<br>
◆ 在语义错配基准中有效抑制错物操作等虚假进度，并在仿真策略学习中优于多个奖励基线。<br>
◆ 在真实工业装配线多螺丝紧固任务中，支持混合质量离线经验下的长时程策略学习。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34384">RoboIRGBench: Benchmarking Implicit Referential Grounding in Vision-Language-Action Models</a><p>◆ 本文将机器人操作中的隐式指代落地（IRG）定义为从语言和感知上下文中恢复未显式说明的目标、数量和关系的能力，并系统研究这一未被充分探索的问题。<br>
◆ 提出RoboIRG-Bench，基于RoboMME构建11类任务、40个变体，覆盖直接、推理中介、空间和上下文四类指代挑战。<br>
◆ 评测多种代表性VLA模型及不同记忆机制，揭示显式指令下表现良好的模型在IRG下显著退化，形成明显的指代鲁棒性差距。<br>
◆ 发现推理中介与空间指代尤其困难，外部VLM可提高鲁棒性但仍大量失败，且换成更强VLM也不能消除差距。<br>
◆ 在Franka Research 3真实机械臂上验证该差距持续存在，并表现为错误指代和下游执行失败，说明可靠指令跟随需深度融合语言、感知、推理与行动。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34356">Predictive Semantic Safety: From Visual Physical Reasoning to Safety-Critical Control</a><p>本文提出预测语义安全PSS，将视觉物理推理与基于备用策略的安全过滤相连接，以应对当前几何环境未显现的未来物理危险。<br>
◆ 利用视觉语言模型预测物理事件及其时序，或直接预测物体位移。<br>
◆ 通过显式运动模型把事件假设转换为物体轨迹。<br>
◆ 采用分裂共形预测联合校准指定物体、观测时间和未来时间上的位置误差，并将位置区域转为预测占用。<br>
◆ 针对该占用评估预设备用机动，推导输入仿射约束，以最小修改名义输入并保持动力学和输入限制下的备用可行性。<br>
MuJoCo中Unitree Go1的坠落物、冲击支撑丧失和接触传播实验表明，PSS安全回合率达99.3%，远高于仅用当前障碍几何的BCBF基线43.3%。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34261">RoboICL: Embodied In-Context Learning with GPT-6 Astra</a> · <a href="https://github.com/Mosi-AI/RoboICL}{https://github.com/Mosi-AI/RoboICL}">代码</a><p>RoboICL是一种无需机器人参数更新或学习专用VLA的具身上下文学习框架，旨在用GPT-6 Astra缩小通用视觉语言模型在高精度和长时程任务上的差距。<br>
◆ 分离演示上下文与交互记忆：前者提供录制的示例，后者累积模型自身动作和观察结果，并共享观察—动作—回执—观察语法。<br>
◆ 结合采样演示块与有界锚定记忆：固定锚点保留早期交互用于上下文学习，最新交互支持即时纠错，从而跨任务阶段保留经验。<br>
◆ 采用可选Jev门控动作复用，在不牺牲性能的情况下减少GPT-6 Astra调用33%—48%，且无需针对机器人微调或训练VLA。<br>
在30个RoboDojo任务上总体得分50.64，远超最强基线33.68；真实机器人平均进度由零样本14.45升至一演示63.33和三演示78.89，十任务子集60.60，接近π0.5+GPT-6 Astra混合方案。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34170">RAVEL: Asynchronous Rolling Inference for Flow-Based Vision-Language-Action Models</a><p>本文提出 RAVEL，一个面向基于流的视觉-语言-动作模型的异步滚动推理框架，旨在同时缓解 VLM 编码与多步动作去噪造成的延迟瓶颈。<br>
◆ 通过滚动缓冲区让近期动作在单步去噪后即可执行，并把部分去噪的未来动作继续向前传递，从而减少多步去噪等待。<br>
◆ 将 VLM 编码与滚动动作生成解耦，使动作专家能基于最新可用 VLM 上下文持续运行，避免被慢速编码阻塞。<br>
◆ 引入轻量快速观测通路，将当前观测直接条件化到动作专家，提升闭环响应的实时性。<br>
在仿真与真实机器人操作任务中，RAVEL 显著降低响应延迟，同时保持底层 VLA 的任务能力，实现高频、响应式的闭环控制。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34145">Beyond Retrieval Relevance: Scene-Grounded Risk Entailment for Vision-Language Driving</a><p>本文针对RAG中“检索相关但场景不适用”的风险知识鸿沟，提出在VLM决策前引入场景落地的风险蕴含推理。<br>
◆ 构建驾驶风险知识图谱DRKG，以结构化感知实例化当前场景事实，为风险判断提供显式场景基础。<br>
◆ 设计SWRL推理阶段，在规则前件联合满足时推导事件与有向风险关系，将隐式风险结论转为可验证证据。<br>
◆ 将识别事件、绑定风险关系和激活规则语义描述组成紧凑证据，用于条件化VLM与扩散规划器。<br>
在nuReasoning匹配对比中，该方法较相关性检索基线将NPS提升1.30、NC提升2.76。<br>
结果表明，场景适用的风险证据比单纯语义检索更能改善安全加权规划。</p></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34061">Quantile Head for Vision-Language-Action Models</a> · <a href="https://github.com/xwangrs/Quantile-Head-for-VLA">代码</a><p>本文面向VLA动作头中“点回归只给点估计、标准流匹配需昂贵迭代采样”的问题，提出统一回归与流匹配的共享目标，并扩展得到分位数目标。<br>
◆ 统一回归与流匹配目标，推导出分位数目标，连接确定性回归与生成式采样。<br>
◆ 设计Quantile Head，一次前向预测中位数和正间隙，形成有序的边际动作分位数。<br>
◆ 同一组分位数支持多种采样策略且无需重训，并通过联合监督训练默认中位数策略。<br>
◆ 局部分析表明，在校准邻近分位数、固定间隙和匹配修正速度下，直接中位数更新比仅中位数监督方差更低。<br>
实验表明该联合监督中位数策略在LIBERO、LIBERO-Plus、LIBERO-Pro和两个真机任务上平均成功率最高，并在匹配LIBERO基线中平均回合时间最短。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33982">Test-Time Spatial Reasoning for Robot Manipulation Using Generative Real-to-Sim</a><p>Simify是一个无需训练、在测试时通过大规模并行物理仿真进行显式空间推理的机器人操作框架。<br>
◆ 从单张RGB-D图像出发，利用3D生成模型和视觉语言模型重建可直接仿真的物体资产，实现生成式real-to-sim。<br>
◆ 任务由奖励函数指定，例如搭建最高塔，无需针对具体任务重新训练模型。<br>
◆ 在测试时启动数千个并行仿真rollout，并用进化搜索优化物体排列，通常数秒内收敛。<br>
◆ 在真实机器人硬件上端到端完成未见物体的复杂重排，性能优于现有空间推理基础模型。<br>
◆ 证明完整且准确的几何对成功sim-to-real迁移至关重要，并凸显推理时大规模并行仿真的价值。</p></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33872">Robot-GST: geometry-aware spatial-temporal robot policy representation and evaluation</a><p>Robot-GST 提出几何感知的时空机器人策略表示与评估框架，旨在解决长时操作中缺乏结果预测与动作可行性评估导致误差累积的问题。<br>
◆ 从 RGB-D 观测出发，结合 3D Gaussian Splatting 与 SAM3D 构建高保真 Gaussian-SAM 真实到仿真环境，支持“先模拟评估再行动”。<br>
◆ 将视觉观测和语言指令与时空推理结合，利用大型视觉语言模型进行长时任务规划。<br>
◆ 引入高斯感知最终状态估计，通过几何采样与基于状态的轨迹规划衔接高层规划与真实执行。<br>
◆ 在执行前于 Gaussian-SAM 中模拟并评估候选动作序列，过滤不可行动作，提升真实部署可靠性。<br>
在刚体、软体和可变形物体的 cube placing、toy packing、duck rearrangement 任务上验证，表明几何感知时空推理与状态感知执行能跨物体类别提升操作可靠性。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31507">SatNav: A Scalable Benchmark for Long-Horizon UAV Vision-Language Navigation from Satellite Imagery</a> · <a href="https://eku127.github.io/SatNav/">代码</a><p>论文提出 SatNav，一个基于高分辨率卫星影像构建的可扩展城市级无人机视觉语言导航长时程基准。<br>
◆ 利用卫星裁剪近似无人机下视观测，并通过自动化线索到回合流水线生成 118K 回合、59 场景、18 城市、平均轨迹 379 米的数据。<br>
◆ 设计 Boundary、Landmark、Route 三类任务，分别考察循环进度跟踪、地标空间定位与带计数线索的路线跟随，压力测试长时记忆与地理空间推理。<br>
◆ 提出模块化框架 SwiftVLN，支持可切换记忆组件，并系统开展记忆设计消融。<br>
◆ 通过卫星到无人机迁移实验，证明卫星训练模型可运行于真实飞行无人机观测，展示实用相关性。<br>
对经典 VLN 智能体和基于 LVLM 的最新智能体的评测表明，城市尺度导航仍具挑战，而 SatNav 为可扩展长时程 UAV VLN 研究提供了新平台。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31403">Sorry Robot, Happy Human: Vision-Language Models Read Only One of Two Legible Typographic Layers</a><p>本文提出 DecoyBench 数据集，采用 Decoy Font 方法生成 300 张由锐利轮廓文本叠加柔和阴影文本构成的图像，并据此评估 VLM 对多层文字图像的识别能力。<br>
◆ 构建了专门考察多排版层、多空间频率文本阅读的 DecoyBench 数据集与评估范式。<br>
◆ 系统比较三个模型家族、六个近期闭源模型在两种提示条件和两种分辨率下的表现，并引入人类验证作为对照。<br>
◆ 发现高分辨率下模型能近人类水平读取轮廓文本，却几乎完全无法提取阴影文本。<br>
◆ 揭示低分辨率下出现反转：人类和模型均读不出轮廓文本，但模型能高准确提取阴影文本。<br>
研究表明，当前 VLM 在处理含多个空间频率层的排版结构时存在一致且结构性的行为限制。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31394">InternW0-$Δ$: A World Action Model Bridging Predictive Dynamics and Actions with 20K+ Hours of Open Data</a> · <a href="https://internrobotics.github.io/InternW0-Delta/">代码</a><p>InternW0-Δ是一个统一的世界动作模型，联合建模视觉动态与机器人动作生成。它将预训练视觉动态、场景语义、4D几何与运动先验整合进Mixture-of-Transformers框架。<br>
◆ 采用视频专家与动作专家在冻结VLM语义引导下交互的MoT架构，并通过训练期蒸馏注入4D基础模型的几何与运动先验。<br>
◆ 提出Causal Imprint，从训练期未来监督中学习未来相关场景变化，推理时无需未来视频推演即可向动作专家提供预测表示。<br>
◆ 构建超2万小时异构开放语料，涵盖机器人演示、UMI、自我中心人类演示和Ego2Robot，并统一为共同状态-动作表示。<br>
◆ 在大规模语料上预训练后，在仿真基准和真机平台均优于先前方法，并承诺开源代码、权重、基础设施、数据处理管线及许可允许的数据。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31364">OpenVAM: Open-World Visual Attention Modeling with VLMs</a><p>OpenVAM针对开放式视觉注意力建模，提出统一框架，跨自然图像、商业内容和UI/web布局等异构域，兼顾通用性与可解释性。它不再只输出密集显著图，而是同时定位注意力峰值并生成“看什么、为何看”的图像接地解释。<br>
◆ 采用解耦但对齐的设计，将密集视觉定位通路与指令跟随的VLM语义头结合，共享图像与数据类型提示。<br>
◆ 提出三阶段训练策略，在保持强定位先验的同时逐步引入语言接地，并通过参数高效适配提升解释对齐而不扰动显著性分支。<br>
◆ 构建可扩展的多域显著性与原因标注生成流程，用于训练和系统评估。<br>
实验表明，OpenVAM在域偏移下更稳健，并能给出图像接地的解释，使显著预测更可解释且更面向行动。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31337">Representation-Guided Generation and Integration of Executable Programs for Robot Manipulation</a><p>论文提出RIVET框架，用共享的对象中心表示来生成并集成VLM编写的机器人操作程序。该表示结合每个物体的6D位姿和关系图，为动作落地提供度量信息，并为规划暴露任务级结构。<br>
◆ 以统一对象中心表示引导VLM生成感知、渲染、关系推断和规划等可执行程序，并让它们协同工作。<br>
◆ 程序一次生成后可在同一操作域内复用，无需针对新的初始与目标配置重新生成代码。<br>
◆ 在仿真和真实机器人上验证立方体堆叠、七巧板重排和三维装配，真实世界复用离线程序达到83%成功率。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31207">Enabling a Unified Cross-Domain Representation for Two-Finger Gripper Manipulation via Interaction-Centric Modeling</a><p>针对模仿学习中跨本体泛化受任务语义与硬件视觉几何纠缠的问题，本文提出以交互为中心的框架，通过参数化通用两指夹爪抽象构建规范夹爪帧表示。<br>
◆ 用参数化通用夹爪抽象统一不同两指夹爪，构建规范夹爪帧表示，解耦任务语义与硬件几何。<br>
◆ 基于语言和RGB-D，用VLM推断子任务并定位夹爪、被持物、目标三类交互要素，并用SAM 2.1跟踪掩码以减少VLM查询。<br>
◆ 设计混合特征，结合目标与碰撞人工势场提供全局引导，结合分割的夹爪帧点云提供局部几何，并用流匹配Transformer预测平滑7-DoF动作块。<br>
实验表明，该方法是首个在仿真与真实任务中同时取得有竞争力基准分数，并实现跨本体、跨视角零样本sim-to-real迁移到完全不同异构机器人平台的模仿学习方法。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31112">DualManip: Agentic Dynamic Manipulation via Dual-Path Semantic Reasoning and Geometric Adaptation</a> · <a href="https://lichengxi1.github.io/Dualmanip">代码</a><p>DualManip针对VLM推理延迟高和动态场景变化，提出解耦低频语义推理与高频几何适配的双路径框架。其语义路径分解任务并接地交互，再用约束求解优化位姿；几何路径用形状自适应网络从实时RGB-D更新模板到观测对应，迁移抓取接触以支持运动和非刚性变形下的在线抓取重建。<br>
◆ 双路径解耦语义推理与几何适配，几何变化时无需频繁调用VLM。<br>
◆ 信息交互模块桥接两路径，用语义接地初始化抓取、验证几何更新并在失败时触发重规划。<br>
◆ 形状自适应对应迁移实现动态环境中的在线抓取重建，覆盖非刚体、关节和刚体变化。<br>
◆ 真实实验涵盖六类任务和静态、单次变化、连续动态三设置，连续变化下更鲁棒，几何适配比智能体验证与语义重规划快约46倍。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30833">Fast Plans, Faithful Actions: Closing the Planning-Execution Gap in Hierarchical Vision-Language-Action Models</a><p>本文指出现有分层VLA规划器与执行器存在错位：Token-AR生成waypoint需57次昂贵VLM前向，且擦除waypoint端点几乎不影响成功，说明规划过细且执行器未充分利用计划。<br>
◆ 提出waypoint对齐的块自回归解码Block-AR，将LIBERO上最大VLM前向从57降至8（含一次前缀预填充），并在Rokae双臂机器人上实现8.7倍规划延迟降低。<br>
◆ 提出归一化目标调制NGM，构建逐层目标路径，并用相位门控和反捷径训练约束，使waypoint真正影响动作生成而不破坏其他控制信号。<br>
结合Block-AR与NGM及反捷径训练，LIBERO-Long成功率从91.0%升至96.2%，四套件平均从95.85%升至98.45%。<br>
在Rokae双臂机器人的三个双臂任务上，各方法成功率保持可比。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30818">Evaluation Is All You Need for Multi-Modal Autonomous Driving</a><p>论文识别多模态自动驾驶规划中的生成-评估不对称：候选轨迹的oracle性能虽强，但现有规划器常无法可靠选出最佳候选，导致大量规划潜力未被释放。<br>
◆ 提出iDriveVLA多模态规划框架，在改进候选轨迹空间的同时，实现更可靠、上下文感知的轨迹评估。<br>
◆ 引入统一轨迹评估器，包含安全感知评分器进行质量与风险评估，以及VLM引导调制器进行场景自适应准则加权。<br>
◆ 开发oracle对齐的渐进训练策略，依次包含候选模仿预训练、候选空间细化和语义排序对齐。<br>
在NAVSIM v1公开榜单上，iDriveVLA达到94.95 PDMS的新SOTA，并超过人类专家参考。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30629">FRESHLATENT: Channel-Aware Latent Adaptation for Resource-Constrained Embodied VLM Perception</a><p>FreshLatent面向资源受限无人机分体式VLM感知，解决无线传输中间特征损坏导致干净训练接口失配、而强信道编码器板载开销大的矛盾。<br>
◆ 提出轻量级信道感知潜在适配器，冻结周边VLM，仅训练功率归一化编码器-解码器以适配无线损伤。<br>
◆ 将部署形式化为任务条件感知需求与嵌入式接口成本，把信道质量和通信预算关联到感知可用工作条件。<br>
◆ 在0 dB且通信预算最紧时，gIoU和cIoU比干净分体压缩分别提升20.79和20.87点；在最差0 dB及三种预算下，恢复重型范围训练特征JSCC编解码器63.5-69.1%的gIoU提升。<br>
◆ 在Jetson AGX Xavier 10W模式下，编码器参数少37-40倍，边缘接口延迟低7.7-9.9倍，能耗低8.8-10.0倍。<br>
结果表明，轻量信道感知适配能以极低板载成本恢复大部分鲁棒性，并拓宽受限无线条件下质量有效的运行范围。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30428">Actively Resolving Contextual Uncertainty for Underspecified Tasks in Natural Language</a> · <a href="https://zacravichandran.github.io/CLUE">代码</a><p>本文提出CLUE框架，让机器人在陌生环境中面对自然语言未充分指定的任务时主动解决上下文不确定性。<br>
◆将任务成功标准、相关信息及其是否存在建模为需联合推断的闭环问题，而非依赖预先地图和明确目标。<br>
◆用大语言模型策略生成任务相关概念与候选计划，并借助在线构建的语言嵌入地图将其落地为具体动作。<br>
◆通过闭环环境交互顺序评估假设并持续修正计划，使机器人能在执行中获取新信息并调整行为。<br>
◆在Boston Dynamics Spot的室内外真实环境中验证，覆盖物体消歧、功能推断和遮挡推理等15项任务。CLUE成功率距oracle策略仅差7个百分点，比无闭环反馈的LLM规划器高4倍，并显著优于仅构建再查询语言地图的方案，后者成功率约为三分之一且VLM token开销超10倍。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29964">World Action Agent: Harnessing VLMs for Robot Manipulation via World Action Rehearsal</a><p>World Action Agent提出一种多智能体框架，让VLM借助基础工具直接驾驶机器人，并始终在具备接触视图、动作预演和观察内纠错三属性的视觉动作工作区内决策。<br>
◆ 接触视图根据场景几何自动选择，呈现当前交互周围的场景，使VLM在相关局部视图中行动。<br>
◆ 动作预演把每个动作变成可编辑提案，使智能体可独自或经想象智能体根据规划反馈预览和修正。<br>
◆ 观察内纠错在智能体观察到的视图中闭环连接观察、预演与底层执行，以消除残余偏移。<br>
◆ 通过证据审查从专家视频和人类教学进化多模态技能并由技能智能体调用，同时用交互轨迹训练更小VLM驾驶同一框架。<br>
在LIBERO-Pro上，仅用LIBERO-90进化技能即达75.6%平均成功率，超越端到端VLA、代码即策略智能体和同骨干视觉框架基线，技能零样本迁移至robosuite；微调Qwen3.5-9B后域外成功率从1.7%升至43.3%。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29835">Retrieve-to-Localize: Bridging Large Language Models and LiDAR Geometry for Spatial Grounding</a><p>论文针对LiDAR空间感知中仅靠检测定位难以回答复杂空间关系并接地目标的问题，提出利用LLM语言先验理解复杂空间问题并在LiDAR几何中定位目标。为此构建SpatialLiDAR-QA，融合单步与多步关系接地及互补空间理解任务。并提出SpatialLiDAR-LM，将LiDAR点特征与LLM对齐，通过语言条件的位置感知提案检索和局部点细化实现坐标接地。<br>
◆构建SpatialLiDAR-QA数据集，支持单步与多步关系接地及辅助空间理解任务。<br>
◆提出SpatialLiDAR-LM，将LiDAR点特征与LLM语义空间对齐，并用语言条件的位置感知提案检索与局部点细化定位目标。<br>
◆其坐标直接来自局部LiDAR几何而非文本语言解码，在精确坐标预测上显著优于代表性LiDAR-language模型和多相机VLM。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29389">Robo-Harness K1: Harnessing Robot-Use Agents via Perception Augmentation</a><p>Robo-Harness K1提出机器人使用代理框架，把感知封装为工具：代理查询校准深度、持久视觉锚点、空间测量和抓取假设，再依据返回证据选择通用动作。该方法无需改变VLM架构或训练深度编码器，就能让VLM接入3D几何，并将RGB-only控制转为可解释的工具调用流程。<br>
◆ 以感知工具接口增强VLM，让深度、锚点、空间测量和抓取假设可直接被代理调用，降低对模型原生能力的依赖。<br>
◆ 在LIBERO-PRO上，Gemini 3.7 Flash+K1达77.8%，超过GPT-6 Astra的RGB-only 61.1%，并助其提升至88.9%。<br>
◆ 无需目标微调即可迁移到三种RoboSuite机械臂和双臂RoboTwin，RoboTwin上Easy 32.0%、Hard 28.0%，显示抗扰性。<br>
◆ 工具调用轨迹对齐next-token训练，Qwen3.5-9B学生仅用107个教师回合，在新初始状态达44.2%、留出条件达13.9%，优于OpenVLA。</p></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29382">Decoupled Early Exits for Task-Dependent Compute Allocation in Flow-Matching VLAs</a><p>论文针对 flow-matching VLA 参数多、计算开销大的问题，提出将计算资源按任务灵活分配的解耦早退框架。<br>
◆ 将 VLM backbone 深度 V、action expert 深度 A 与去噪步数 D 统一为三个可联合配置的计算轴，突破以往只压缩 backbone 或减少去噪步数的限制。<br>
◆ 在 backbone 与 action expert 中间深度插入轻量 Exit Transformers，通过蒸馏策略最后一层训练各出口，且无需从头训练原策略。<br>
◆ 提出 KV Cache 合成机制，补偿被跳过 backbone 层的缺失键值，使 action expert 能比 backbone 退出更深。<br>
◆ 揭示最优计算预算具有任务依赖性，不同任务受益于不同计算轴和深度，并验证 V、A、D 在 FLOPs、延迟与性能上的互补效应。<br>
实验在 SmolVLA、π0.5 及 LIBERO、Meta-World 上验证，联合配置降低延迟 79.2%、FLOPs 31.8%，并提升平均成功率 5.6%。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28851">Looks the Same, Answers Differently: Flip-Direction Steering for Robust Vision-Language Reasoning</a><p>论文研究视觉语言模型在图像看似相同但存在细微采集或处理差异时，推理轨迹变化并累积导致答案翻转的现象。<br>
◆ 提出无需训练的推理时方法FlipDir，从原始输入与答案翻转输入的对比对中估计低秩翻转诱发激活子空间，并在解码时选择性操控隐藏状态。<br>
◆ 设计基于margin的门控，仅在不确定解码步衰减该子空间，从而恢复原始预测并保留稳定预测。<br>
◆ 构建VisFlip基准，按目标模型和视觉变化设置构造评估组，分别衡量恢复原始预测与保持稳定预测的能力。<br>
VisFlip覆盖科学推理、机器人场景理解、医疗VQA等九个数据集与变化组合，包含各领域常见细微视觉变化。<br>
在18个设置中，FlipDir在恢复与保持的联合指标上持续优于现有方法，代码将公开。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28798">OCC4M: Object-Centric 4D Memory for Spatiotemporal Reasoning in Long-Horizon Manipulation</a> · <a href="https://occ4m-sup.github.io/occ4m-supplementary/">代码</a><p>本文提出OCC4M，一种物体中心4D记忆，通过持久跟踪与关系建模支持长时程操作中当前视野缺失状态下的时空推理。<br>
◆ 在共享世界坐标系中维护物体的持久轨迹，使记忆跨视角、跨时间保持物体身份与位置。<br>
◆ 显式表示时间、运动和包含关系，将动态场景组织成可查询的结构化4D记忆。<br>
◆ 让VLM查询结构化记忆并选择可操作目标，再由无历史信息的低层执行器完成动作，实现高层推理与底层控制解耦。<br>
在七类仿真条件350回合中，OCC4M达到96.6%记忆成功率和88.9%端到端成功率，远高于使用完整历史的FrameSamp基线。<br>
在视角迁移测试中，OCC4M保持100%记忆和98%端到端成功率，并在20个固定相机Franka回合中取得85%联合记忆准确率和45%两阶段任务完成率。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28314">TANDEM: Task and Motion Planning with As-Needed Demonstrations for Efficient Vision-Language-Action Model Fine-tuning</a><p>TANDEM提出将任务与运动规划TAMP与选择性人类遥操作结合，为超出规划器能力的长时操作任务收集演示。<br>
◆ 将人类协助建模为按需规划能力，而非依赖任务特定的固定干预点。<br>
◆ 利用预训练视觉语言模型扩展规划域，补充缺失谓词和由人类执行的magic算子，使自主与人工阶段可交错进行。<br>
◆ 每个阶段后重新感知场景并验证预期效果，再恢复自主规划，保证长时任务连贯执行。<br>
◆ 使用示例预训练轨迹对齐规划器生成运动与目标VLA模型预训练分布，提升微调效率。<br>
实验表明，在五个长时任务上，同等人工干预时间可收集2.9倍演示，用每任务20条演示微调π0.5-DROID，平均成功率从0%提升到60%。</p></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28184">VLMs Can Describe, But Not Measure: Object-Centric Scene Understanding for Robotic Manipulation</a><p>论文提出一个VLM驱动、模块化的机器人场景理解框架，以同时满足语义理解和可靠度量需求。它从单张RGB-D观测出发，先分割物体级区域，再由VLM标注，并利用深度信息构建任务无关的物体中心表示。在151个桌面场景实验中，该方法保持强语义性能，同时显著提升定位与深度估计，并能接入任务规划用于机器人执行。<br>
◆ 采用VLM负责语义、深度负责几何的模块化分工，避免直接依赖VLM进行度量。<br>
◆ 构建任务无关的物体中心表示，兼顾语义标注与度量接地。<br>
◆ 验证该分解在桌面场景中优于直接VLM推断，并支持机器人任务执行。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.28530">Know Your Body: A Harness for Direct and Self-Improving Robot Control with VLMs</a><p>本文提出KnowBody，一种在冻结视觉语言模型权重的前提下，让机器人控制直接利用动作相关身体关系的通用框架。它把具体机器人身体与动作的因果关系显式化、可查询并可修订，弥补通用VLM不理解特定机器人运动与功能部件效果的缺陷。<br>
◆ 通过外挂式harness实现身体关系建模，无需微调或重新训练视觉语言模型。<br>
◆ 从一条非目标任务轨迹初始化部分身体模型，并用它指导动作选择和过去交互解释。<br>
◆ 依据新证据持续修订身体模型，并在复用前重新检查依赖旧身体估计的知识。<br>
◆ 在四个真实机器人任务、32次固定预算试验中，初始KnowBody完成率达75%，原生harness仅25%，且两者都完成的任务中成功时规划轮次更少。<br>
◆ 启用持续更新后，从第一次到第五次成功，规划轮次减少29%至53%。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26499">Generalizing Manipulation Skills with a Local Coding Agent</a><p>本文研究本地开放权重视觉语言模型能否仅靠编码代理控制机械臂，并在无需人工编程或额外训练下一次性泛化到任务新变化。<br>
◆ 提出由本地Qwen3.8-27B驱动UR3e机械臂，通过编码代理自行编写并执行代码，而不依赖固定动作接口或训练策略。<br>
◆ 将运动学、安全限制和经典计算机视觉封装为底层服务，让模型在其上生成代码完成任务。<br>
◆ 在九类儿童玩具任务中跨颜色、大小、形状和任务变化测试，45次试验有30次泛化成功，耗时3.4至67.5分钟。<br>
◆ 发现成功完成后再次执行同类任务，耗时减少约50%，表明系统具有自改进能力。<br>
◆ 系统暴露本地编码代理的局限，并指出解决这些问题加上持续自改进研究，是通向真实部署的路径。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26408">SparseNav: Instruction-conditioned Sparse Semantic Perception for Training-Free Vision-Language Navigation</a><p>SparseNav提出一种无需训练、指令条件化的稀疏语义感知框架，用于基于地图的视觉语言导航。它遵循“少即是多”原则，仅维护轻量几何BEV地图和稀疏地标记忆，按当前活跃子指令按需获取语义，避免无关物体带来的感知成本与表示杂乱。<br>
◆ 提出指令条件化按需感知：仅当查询地标可见且其度量位置能辅助下一步决策时，才调用开放词汇分割。<br>
◆ 设计指令管理器，持续跟踪导航进度并识别活跃地标查询，使感知与语言指令动态对齐。<br>
◆ 构建稀疏地标记忆，支持VLM在混合前沿与局部方向航点候选中选择，实现无训练规划与语义grounding结合。<br>
◆ 无需额外训练即在R2R-CE和RxR-CE Val-Unseen达42.8%和40.7%，消融验证各组件，并完成Unitree Go2四足机器人无预建地图室内部署验证。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26360">Hierarchical Floorplan-Guided Vision-Language Exploration for Embodied Question Answering</a><p>本文提出HFLEX-EQA，一个面向具身问答的分层探索框架，利用环境结构先验提升未知环境中的信息获取与问答能力。针对现有方法仅依赖局部观察、未充分利用结构先验的问题，该框架融合在线场景图构建、VLM规划、语义前沿探索与平面图先验。系统从RGB-D观测增量构建分层场景图和开放词汇占据图，使VLM联合推理场景图、任务相关视觉信息、探索历史和估计的拓扑平面图。<br>
◆ 引入平面图引导的分层VLM探索，将结构先验与在线场景图结合用于规划。<br>
◆ 提出基于平面图和开放词汇前沿语义的房间发现策略，主动探索语义相关但尚未观察的房间类型。<br>
◆ 在OpenEQA和ExploreEQA上验证，并在真实室内环境的四足机器人上部署，证明VLM分层规划与结构平面图先验结合的有效性。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25841">Metric-Bench: Exploring In-context Spatial Metric Reasoning in VLMs for Indoor Scenes</a><p>论文提出 Metric-Bench，一个利用图像内已知物理尺寸参考物来引导室内场景上下文空间度量推理的 VLM 基准。<br>
◆ 它通过参考物引导模型隐式学习无需相机内参的 2D 到 3D 映射，摆脱刚性像素级监督。<br>
◆ 作者提出 MetricReasoner，一种结合结构化提示与可验证数值奖励的参考物接地度量推理强化微调方法。<br>
实验显示该方法在 Metric-Bench 上显著提升空间度量理解，超过现有甚至更大专有模型 43.1%。<br>
它还提升下游具身性能，RoboSpatial 总体准确率较空间专用模型高 30.4%，ERQA 高 9.3%。<br>
同时在 V*Bench、BLINK 等通用基准上也取得增益，表明该适配不一定损害通用 VLM 能力。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25831">Sometimes You Gotta Run Before You Can Walk: Run-then-Walk Scheduling Strategy for VLM Autonomous Driving</a><p>现有VLM自动驾驶GRPO规划器在效率与安全间难以平衡，要么冒险求进度，要么过度保守，且训练周期长。论文揭示GRPO存在Run-GRPO进步探索与Walk-GRPO安全恢复两种RL机制，并提出Run-then-Walk两阶段奖励调度，先跑后走以兼顾性能与收敛。<br>
◆ 揭示进步型Run-GRPO与安全型Walk-GRPO两种机制，为奖励调度提供依据。<br>
◆ 提出Run-then-Walk，显式分离进步发现与安全修复，避免单阶段混合优化。<br>
◆ Run阶段专注进步以逃离保守偏差，Walk阶段用端点和安全策略修复不安全行为，反转顺序克服先走保守与联合优化不安全。<br>
◆ 在NAVSIMv1、NAVSIMv2、Navhard、nuScenes及多种VLM规划器上验证，性能提升且RL训练轮次减少40-50%。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25636">RoboFollow: Unveiling the Instruction Following Mirage in Embodied Agents</a> · <a href="https://github.com/AutoLab-SAI-SJTU/RoboFollow">代码</a><p>论文指出现有具身智能体高成功率掩盖了真实指令遵循能力的薄弱，根源是“低场景熵”：视觉场景仅对应一个有效任务时语言冗余，策略可不用语言也拿高分，并提出RoboFollow诊断基准来暴露这一“海市蜃楼”。<br>
◆ 高场景熵：每个训练场景支持多个运动学上不同的任务分支，使视觉不足以独立决策，迫使策略依赖语言。<br>
◆ 分层诊断协议：设计L0至L3四级协议，逐步扰动视觉布局与语义，检验等价指令行为一致、不同指令行为可区分，覆盖空间关系、属性、轨迹约束和逻辑。<br>
◆ 混杂控制诊断：简化交互对象，限制动作于训练动作库，并分阶段报告Intent与Execution得分，隔离理解与执行。<br>
对九种VLA和WAM策略的评测显示，L0表现即使较强也未必迁移到L1-L3，更强VLM骨干、QA协同训练、LangForce和Classifier-Free Guidance等缓解措施均未能弥合差距，RoboFollow由此揭示真实指令遵循是被忽视的关键瓶颈。</p></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25558">HABILIS Brain 0: Geometry-Change Supervision for Vision-Language-Action and Residual Flow Recovery</a><p>本文提出GC-VLA，通过从当前观测预测多视角未来-当前几何变化令牌，实现不依赖具体本体的视觉接口预训练。<br>
◆ 提出几何变化视觉语言模型GC-VLM，利用离线帧对构造0.5秒预测视野，未来观测仅用于训练目标。<br>
◆ 设计四阶段训练：先训GC-VLM，再引入ActionExpert对齐机器人动作并阻断接口梯度，随后联合更新，最后冻结模型应用GCRF。<br>
◆ 提出几何条件残差流GCRF，用二元干预路由和单一有界残差速度策略，从闭环反馈学习残差恢复。<br>
◆ 在LIBERO上，GC-VLA达95.20%成功率，结合GCRF达99.55%。<br>
推理仅用当前观测和学习到的GC表示，无需执行离线目标编码器，兼顾具身无关预训练与机器人动作对齐。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.25369">Capability-Aware Arbitration for Semantic Intent-Based Shared Control</a><p>论文针对共享控制中仅按人类意图置信度分配权限、忽视自主执行可靠性而导致过度帮助的问题。<br>
◆ 提出能力感知仲裁框架，由VLM推断语义意图并给出意图置信度，由VLA策略生成自主动作。<br>
◆ 在线从随机动作轨迹的离散度与局部不稳定性估计VLA能力置信度。<br>
◆ 设计非线性仲裁策略，通过Sigmoid映射融合贝叶斯滤波后的语义意图置信度与VLA能力置信度，动态调节机器人权限。<br>
在12人参与的抓放和双向堆叠实验中，该方法在分布内与分布外条件下取得最高任务成功率92%，高于遥操作83%、仅意图仲裁44%和固定等权融合10%。<br>
结果表明，将VLA能力纳入权限分配可缓解过度帮助，并提升控制友好性、降低权威加权分歧。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.25187">X-Planner: Event-Structured Task Planning for Embodied Intelligence</a><p>X-Planner面向长时程具身操作，提出事件结构化的任务规划前端，显式桥接高层指令与可执行行为，弥补VLA系统中间规划结构隐含和CoT规划标注粗、推理冗长的问题。<br>
◆构建融合Ego、UMI与遥操作的层次化规划数据，按来源控制标注深度，并用接管时间与人工设计失败监督持续错误识别。<br>
◆基于共享VLM骨干提供两种事件结构化规划形式：离散接口输出可解释事件状态，潜在接口传递连续CoT状态。<br>
◆采用Staircase Decoding在交错Transformer深度间传递连续CoT状态，实现潜在规划表示。<br>
◆引入冻结的潜文本重建目标，为潜在表示提供语义锚点。<br>
离线两步规划评估中，X-Planner在BERTScore-F1和裁判总体分上居四个模型第二；真实机器人实验优于评估基线，验证规划文本质量与下游执行效果。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24995">MIGU: Multimodal Instruction Grounding under Uncertainty for Manipulation Planning</a><p>MIGU研究人类自然指令下语言与手势互补但存在不确定性的多模态指令 grounding。该工作提出模块化框架，将语义与几何证据融合为统一 grounding belief 并接入操作规划，真实 benchmark 上优于所有基线，消融验证显式不确定性建模的价值。<br>
◆ 构建基于眼-手指几何的3D几何似然，传播视线方向与深度不确定性，并显式考虑手方向估计误差。<br>
◆ 用VLM提供候选物体和区域的语义先验，通过贝叶斯启发式融合与几何似然结合成统一目标信念。<br>
◆ 让信念支持行为规划，可判断直接下游规划或请求澄清，降低误执行风险。<br>
◆ 将 grounded targets 转为移动操作和桌面任务运动规划目标，打通从多模态理解到操作执行的链路。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24576">What do VLM-Based Vision-Language Navigation Models Rely on: Interpreting and Steering Policy Behavior</a><p>本文研究基于VLM的视觉语言导航模型的可解释性与可操控性，关注其决策依赖哪些模态及内部机制。<br>
作者使用干预式指标，因果度量视觉观测、指令和视觉记忆对导航决策的影响，发现策略对所有输入模态均敏感而非依赖单一模态。<br>
结果还表明，智能体编码导航进度并保留VLM骨干的语义结构，可通过内部激活进行概念级操控。<br>
◆ 提出干预式因果度量，量化视觉、指令与视觉记忆对VLM-VLN导航决策的影响。<br>
◆ 揭示VLN策略编码导航进度和语义结构，并支持通过内部激活实现概念级行为操控。<br>
◆ 提取抽象行为的激活向量，可零样本迁移到分布外真实场景，无需微调即提升性能。</p></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.23997">RoboTalk: Learning Multi-Robot Communication and Coordination from Multimodal Demonstrations</a><p>RoboTalk面向部分可观测下的多机器人协作，提出从多模态演示中学习显式机器人间通信与技能级动作选择的方法。<br>
◆构建合成数据生成流水线，并发布7,950条多模态轨迹数据集，覆盖53个移动操作厨房任务。<br>
◆设计领导者-跟随者规划协议，统一支持感知、操作、导航和通信等工具调用。<br>
◆引入推理轨迹与多样化自然语言通信，使小规模VLM能学习可解释的协调策略。<br>
◆在开源小VLM上微调后，新留出任务成功率达77%，远高于未微调的约2%。<br>
这表明面向端侧部署的小VLM可通过数据驱动方式获得多机器人通信与协调能力。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23944">Topology-Informed Visual Prompting For Vision Language Action Policies</a><p>论文针对复杂障碍几何下VLA策略因部分可观测而难以区分相似观测却需不同动作的问题，提出拓扑引导的视觉提示框架。<br>
◆ 利用仿真规划与特权几何信息增强原始演示数据集，生成先移动到已示范拓扑签名再继续任务的轨迹。<br>
◆ 采用高斯链接积分拓扑签名，量化环境关键拓扑属性，为相似视觉状态提供可区分线索。<br>
◆ 微调VLM从实时相机观测预测拓扑签名与末端执行器路点，并将路点渲染为视觉提示来引导VLA。<br>
◆ 在三个仿真双臂任务和真实抓箱任务中验证，硬件成功率超最强基线40%。<br>
结果优于仅用名义演示微调的VLA及会移除拓扑信息的VLM提示基线。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23784">PackLab: A Comprehensive Framework for Developing, Training, and Evaluating MLLMs in Robotic Bin Packing</a> · <a href="https://github.com/Correr-Zhou/PackLab">代码</a><p>本文提出 PackLab，一个面向机器人箱装中多模态大模型开发、训练与评估的综合框架，旨在解决现有几何启发式和强化学习难以适应异构配置与闭环长程决策的问题。<br>
◆ PackLab-Suite 提供基于物理仿真的平台，可规模化生成多样装箱轨迹并评估物理结果。<br>
◆ PackLab-VLM 是装箱专用多模态大模型，能理解动态物体与容器状态，并在闭环中联合选择物体和预测放置。<br>
◆ PackLab-Bench 提供多难度标准化装箱场景，支持系统化评估。<br>
实验表明，PackLab-VLM 在多种物体集合和容器配置上平均优于传统装箱启发式、传统强化学习和通用多模态大模型。<br>
该工作凸显了 MLLM 在长程机器人装箱中的潜力，并开源代码、模型、数据集与基准。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23673">Which Terrain Is Better? Preference Learning with VLM Prototypes for Off-Road Traversability Ranking</a><p>论文指出现有越野可通行性分数只回答“是什么”，无法表达机器人应偏好哪块地形，因此将问题重新定义为视觉可通行性排序，用区域比较监督偏好。<br>
◆ 提出TravPro，把标准标注自动转换为有序区域对，在冻结VLM的patch token上训练轻量readout学习偏好。<br>
◆ 将VLM patch token一次性聚类为固定原型库，由readout为每个原型学习偏好分数，实现可迁移的偏好表征。<br>
◆ 以readout作为教师，把稀疏成对比较扩展为稠密偏好伪标签，无需像素级标注。<br>
◆ 用RGB学生蒸馏出稠密地形偏好图，并学习非地面掩码以排除障碍和背景。<br>
在五个未见域上平均成对准确率达0.915，明显优于最强基线0.783，且排序能反映表面条件；同样VLM与监督若仅作提示或稠密目标则无效，说明关键在于使用方式。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23578">AR-WAM: A Visual-Conditioned Agent-Ready World Action Model for Robotic Manipulation</a><p>AR-WAM提出用视觉条件替代自然语言指令的世界动作模型，以目标边界框作为视觉 grounding prompt、以可学习 operation token 指定原子技能。<br>
◆ 以视觉 grounding 框加 operation token 的双条件接口，消除语言指令的指代歧义、空间不精确与意图执行纠缠，更适配 agent 驱动控制。<br>
◆ 采用 0.5B 参数、冻结视觉编码器且无语言编码器的紧凑架构，在潜状态中预测场景演化并解码动作。<br>
◆ 通过显式、可监督的推理信号暴露策略意图，并提供 detect、execute、query 三类原语的模型无关兼容层。<br>
◆ 将长时记忆与闭环错误恢复交由 agent 侧，使本地 VLM 或在线 agent API 可直接驱动策略。<br>
在 RoboTwin 2.0、RMBench 和真实 Astribot S1 上，标准操控平均成功率 87.2%，记忆依赖和真实长时任务成功率分别提升 5.9% 和 36.7%，推理延迟仅 14.1 ms。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23491">Elevator-VIGS: Separating Elevator Motion from Robot Motion in Visual-Inertial Gaussian Splatting SLAM</a> · <a href="https://ruizhou-cn.github.io/elevator-vigs/">代码</a><p>论文提出Elevator-VIGS，一种能在电梯乘坐期间保持跟踪与建图的视觉惯性3D高斯泼溅SLAM系统。<br>
◆ 识别出电梯内视觉与IMU的观测冲突，指出根源是强行将两者统一到同一坐标系。<br>
◆ 将机器人位姿放在电梯坐标系中估计，并把电梯相对世界运动建模为每关键帧传输状态，即上升量与垂直速度，在密集视觉惯性BA中联合优化。<br>
◆ 利用视觉语言模型和深度网络零样本检测电梯乘坐，并约束出发与到达时的传输状态，抑制漂移和发散。<br>
◆ 构建真实与模拟电梯序列，证明电梯场景下跟踪与渲染达到SOTA，同时在四个无电梯公开基准上保持VIGS-SLAM的SOTA。<br>
在真实与模拟电梯序列上，Elevator-VIGS取得领先跟踪与渲染性能，并保持无电梯场景的先进水平。</p></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23414">EmoPose: Vision-Language Model Guided Emotion-Aware Gesture Generation for Humanoid Robots</a><p>◆提出EmoPose，用视觉语言模型生成可执行语义手势计划，弥合社交语义灵活性与机器人确定性控制之间的鸿沟。<br>
◆设计可扩展机器人本体动作库，以14自由度关节目标定义表达词汇，并让VLM仅选择手势类别、库变体、强度和语音锚点，而非直接输出关节命令。<br>
◆开发Pose Studio，支持自动轨迹生成、MuJoCo预览，以及新动作条目与VLM指南的自动同步。<br>
◆在机器人端部署确定性模块，负责计划校验、轨迹构建、调度、队列管理和中断处理，保证执行安全与可控。<br>
◆在EmoPose-Bench上，结构化GPT-5.5规划Easy层达98.25±0.52%，整体76.50±0.54%，超过同模型直接标签提示，并验证对话上下文与多动作有序组合。<br>
◆系统在MuJoCo套件和Unitree G1上实现全部29个作者变体，并通过四站实验室导览展示带中断的叙述、基于相机上下文的对话和导航。</p></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.23131">Selective Commitment for Language-Guided Object Retrieval under Partial Observability</a><p>本文提出部分可观测下语言引导取物的闭环框架，统一决策证据收集、场景交互、抓取候选与放弃。<br>
◆ 维护目标身份、容器关系与存在性的持续联合信念，并用已跟踪目标、未观测目标和目标缺失三类假设表达。<br>
◆ 融合视角条件化的分类VLM观测更新信念，并以保形抓取资格和机器人可行性共同约束选择性承诺。<br>
◆ 使用有限时域信念空间规划选择信息采集动作，使证据收集、抓取承诺与放弃在统一目标下协调。<br>
◆ 引入跨视角记忆缓解部分遮挡，并在真机上展示闭环重观测和注入抓取失败后的自主恢复。<br>
五个场景中，该方法25回合成功19次，优于最佳基线12次，且唯一在每个场景至少成功一次；消融显示跨视角记忆有效，但全系统未必一致优于简化变体，注入视角失败会造成误延迟。</p></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.23103">DiagGen: Agentic Generation of Deformable Assets with Sim-based Diagnostics for Robotic Simulation</a> · <a href="https://diaggen.github.io/">代码</a><p>DiagGen面向机器人仿真中可变形资产生成，指出现有方法只在生成后评估物理合理性，未把模拟响应用于修复上游错误。<br>
◆ 提出生成—模拟—诊断—精炼的智能体闭环，可从单张真实场景图像生成仿真就绪的可变形资产。<br>
◆ 构建部件级几何与材质参数，使资产具备可模拟的结构和材料表示。<br>
◆ 使用基于视觉语言模型的智能体选择语义关键区域，在物理模拟器中探测并观察材料响应，再把有证据的修复线索路由到对应生成阶段。<br>
◆ 将仿真诊断从单纯评估转变为生成反馈，并证明其能提供有用修复线索、适度提升可变形资产生成质量。<br>
在40个资产上的实验验证了上述诊断与修复效果，并表明生成结果可直接放入高保真模拟器，用于接触丰富的抓取放置任务规划与仿真。</p></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.22966">Transferring the Intelligence of VLMs to Robotic Control</a><p>论文提出RoboDawn，将视觉语言模型通过人类直观接口迁移到机器人控制，把动作暴露为有限的平移、旋转和夹爪离散命令。<br>
◆ 构建闭环控制接口，VLM观察当前视觉状态，推理下一步动作，执行后根据新状态调整决策。<br>
◆ 引入上下文学习方案，用少量演示让VLM掌握接口用法和任务策略。<br>
该方法无需任务特定机器人训练，在RoboTwin 2.0 C2R和RoboDojo上零样本即超过多个用基准机器人数据训练的策略。<br>
单个上下文演示进一步提升性能并达到SOTA，如RoboTwin成功率从53.2%升至73.6%，超过π0.5的46.0%，RoboDojo从35.67%升至47.17%。<br>
同一框架还迁移到真实Franka机器人，完成取块入篮和堆叠任务。</p></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.22925">&quot;Dear LLaVA, Please Drive&quot;: A Depth-Aware Vision-Language Agent for Closed-Loop Robotic Control</a><p>本文提出一种深度感知的视觉语言智能体，用于自然语言驱动的闭环机器人导航，核心是不依赖大规模标注轨迹。<br>
◆ 提出Imperative Learning范式，以可微几何代价场替代标注轨迹，参数高效地微调预训练VLM。<br>
◆ 仅从立体深度观测学习生成无碰撞路径，提升自主导航的可扩展性与鲁棒性。<br>
◆ 构建统一端到端流程，用共享VLM骨干和任务特定LoRA模块连接语义目标选择与低层轨迹规划。<br>
◆ 在未见环境取得有竞争力SPL且仅更新不到1%参数，真实实验验证无需真实数据微调的sim-to-real泛化。<br>
这些结果证明VLM代理可实用部署于移动机器人，实现高层语义导航并显著降低数据依赖。</p></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.22895">H-VLA: Hierarchical Vision-Language-Action Model with Key-Action Reasoning and Motion Planning in a Unified Action Space</a><p>H-VLA针对现有VLA直接由语言视觉映射到密集动作、削弱VLM语义推理且空间变化下脆弱的问题，提出分层框架解耦高层关键动作推理与低层运动生成。<br>
◆ 设计关键动作模型，预测下一操作子目标作为高层关键动作。<br>
◆ 设计运动规划模型，以关键动作为条件生成密集未来动作。<br>
◆ 提出统一相机中心动作空间，跨数据集、本体与视角保持动作表示一致。<br>
◆ 采用两阶段训练，预训练强调关键动作推理，微调强调密集运动生成。<br>
实验表明其在SimplerEnv达91%、84%、81%，并在Agilex真实机器人上较最强基线分别提升10、47、16个百分点。</p></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.22813">Commonsense-Grounded Path Planning from Abstract Instructions</a><p>论文提出常识排序搜索CoRS，将抽象指令转化为符合常识的路径规划，以处理未明说的潜在考量。<br>
◆ 把大语言模型和视觉语言模型当作常识知识源，为每个区域推导类似“湿地滑、应绕行”的考量。<br>
◆ 通过区域间两两比较生成常识排序，如“人群比湿地更该避开”，并用其代价驱动传统搜索，保证输出有效路线。<br>
◆ 构建了包含3个环境、1350个问题和5种指令（3个抽象层级）的潜在考量规划基准。<br>
◆ 实验表明CoRS能发现未明说考量，绕开值得绕行的区域并穿越其余区域，而近期LLM规划器做不到。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21942">When Should a Failing Robot Ask? Initiating Corrective Human-Robot Dialogue from Audited Sensor Evidence</a><p>本研究构建了故障真因已知、可审计传感器证据的模拟基准，系统测量相机与力传感等对故障原因的可诊断性，并检查数据泄漏。<br>
◆ 提出从注入真因的失败中量化各传感器证据价值，而非依赖模型自述置信。<br>
◆ 揭示视觉语言模型诊断表面化：仅调整拒绝选项位置，拒绝率从78-100%降到0-6%，准确率不超多数类基线，置信无预测力。<br>
◆ 发现将力数据以十行文本提供后，六个模型中四个首次超过基线，表明失败多因传感器数据缺失而非能力缺失。<br>
◆ 将“行动、咨询自身传感器、问人”形式化为三动作决策，最优策略由实测准确率与问题成本决定，模型却不遵循且忽略四倍成本变化。<br>
◆ 证明一问人可将准确率提至回答者可靠性0.70-0.81，主张问询决策应绑定实测准确率与成本，而非模型置信。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21767">Scaling Vision-Language Reward Learning for Robot Manipulation in Parallel Simulation</a> · <a href="https://github.com/rapid-vlm/rapid-vlm-rl">代码</a><p>本文提出 RAPID，面向 VLM 替代人工标注的机器人操作偏好奖励学习，解决顺序 API 请求与单环境采集导致的慢和贵问题，并在 IsaacLab 五个 Franka Panda 任务上验证。<br>
◆ 将 GPU 并行 rollout 与数据感知策略更新耦合，首次大幅压缩训练时间，匹配两阶段提示下平均运行从 9.18 小时降至 3.13 小时。<br>
◆ 采用单请求偏好标注替代顺序 API 调用，在 Gemma 3 12B 与 GPT-4.1 mini 上均降低标注延迟和成本。<br>
◆ 引入自动奖励稳定机制，提升奖励学习稳定性。<br>
◆ 使用代表性图像采样，提高 VLM 标注数据的信息密度与多样性。<br>
全部组件启用后，训练仅需 1.15 小时，每轮 API 调用从 19840 降至 896，最终成功率从 86.3% 升至 98.7%，实现 8.0 倍端到端加速和 95.5% API 使用降低。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21751">ForceTwin: Physics-informed Digital Twins for Robotic Manipulation from Instrumented Human Interaction</a> · <a href="https://timengelbracht.github.io/forcetwin-website/">代码</a><p>本文提出ForceTwin，一种从带力传感手持夹爪的人机交互中识别铰接物体物理信息数字孪生的系统，可同步获取位姿与交互力并估计运动学及参数化动力学。<br>
◆ 构建物理信息数字孪生识别流程，利用仪器化人类交互而非仅视觉语言先验，直接观测操纵所需力。<br>
◆ 在惯性、库仑摩擦、粘滞阻尼等参数之外，引入结构化神经残差，捕捉随构型与速度变化的状态依赖机构力。<br>
◆ 相比VLM先验，惯性参数误差近乎减半，并弥补标准资产格式无法表达状态依赖机构动力学的不足。<br>
◆ 将孪生作为阻抗控制前馈动力学模型，在Spot和Franka FR3九组物体上实现87%目标完成率，优于VLM先验60%和仅运动学57%，强机构物体提升最大。<br>
◆ 利用识别孪生训练全身门穿越策略并成功真机部署，验证了从人类交互到机器人操纵的迁移价值。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21504">DPed-VLN: A Benchmark for Socially Compliant Vision-and-Language Navigation in Dynamic Pedestrian Environments</a><p>本文提出DPed-VLN，一个基于Habitat 3.0的动态行人视觉语言导航基准，包含33,093个导航回合、全局与先验增强配对指令、ORCA控制人形行人、社会约束专家路径，以及联合评估导航效率与社交安全的指标。<br>
◆ 将动态行人线索通过先验增强指令与普通目标导向路线引导分离，支持受控分析。<br>
◆ 采用ORCA控制人形行人与社会约束专家路径，并设计兼顾效率与安全的评价体系。<br>
◆ 提出DPet动态行人感知策略网络，以强化学习和模仿学习训练。<br>
◆ 将NaVILA、StreamVLN等VLM导航模型经LoRA适配到该基准，实验显示适配可提升成功与安全指标，尤其降低StreamVLN碰撞率。<br>
实验表明，DPet-RL在SR、SPL和STL上取得最高结果，验证该基准对社会合规动态行人VLN研究的价值。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21497">FORTE: Task-Adaptive Force Capability Optimization for Mobile Manipulators</a> · <a href="https://github.com/yeying256/FORTE">代码</a><p>本文提出面向冗余移动机械臂的任务自适应力能力优化框架FORTE，解决现有方法忽略任务力需求或盲目最大化力能力、牺牲灵巧性的问题。<br>
◆利用视觉语言模型从RGB图像和任务描述推断物体物理属性，生成包含重力和惯性需求的目标任务力序列。<br>
◆定义任务导向力能力指标，即任务力不确定球与动态残余力多面体之间的有符号距离，衡量任务需求与剩余驱动能力的匹配度。<br>
◆将该指标与可操作度、关节限位规避、轨迹平滑和基座振荡抑制结合，构建全身多目标轨迹优化问题。<br>
在移动机械臂举升与单点保持实验中，不同负载下均能重载提供足够力能力、轻载保持高可操作度，形成任务自适应平衡，优于固定最大化力能力与仅可操作度基线。<br>
核心实现已开源。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21400">A Scene Language Model for Open-Vocabulary Scene Mapping</a> · <a href="https://goldengait.github.io/scenelm/">代码</a><p>SceneLM的核心是用单一视觉语言模型直接维护开放词汇3D场景地图，将完整场景表示为结构化文本对象列表并作为唯一持久记忆。<br>
◆ 摒弃传统工程化建图与特征存储，只保留轻量文本场景地图，显著降低内存和复杂度。<br>
◆ 对每张输入图像读取当前场景状态，并通过添加、编辑、删除对象来迭代更新地图。<br>
◆ 提出迭代式地图维护监督任务和自动标注流水线，可从无人工标签图像生成训练数据。<br>
◆ 在语言检索与定位基准上以6至12倍更紧凑表示取得与完整专用系统相当的性能，并能在四足边缘设备在线运行。<br>
这些结果表明，持久开放词汇3D场景地图可由单一视觉语言模型以轻量文本表示直接维护。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21369">ProTracer: Proprioception-Guided Failure Diagnosis in Robot Manipulation</a><p>本文提出面向机器人操作失败分析的 ProTracer 框架，覆盖二值失败检测、失败分类、解释生成与失败起点定位。<br>
◆ 提出免训练的失败诊断方法，复用现有视觉语言模型并引入本体感觉信号，无需额外模型训练。<br>
◆ 利用本体感觉动力学识别具有时间信息量的动作边界，并把机器人状态转化为结构化自然语言描述，与视觉观察联合推理。<br>
◆ 构建 FailTime 基准，提供同步视觉与本体感觉观测，同时评估传统失败诊断和失败起点定位。<br>
实验表明 ProTracer 在传统诊断与新起点定位任务上均表现良好，说明本体感觉推理对细粒度时序失败分析至关重要。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21316">NaViRrator: Robot Navigation from Human-Readable Maps through a Learned Visual Route</a><p>本文提出NaViRrator，将人类可读地图上用户指定的起点和终点转化为预训练VLN策略可用的导航指令。<br>
◆ RouteScribe分离路线推断与语言描述，先在地图图像坐标中生成显式路线脚手架，再由预训练VLM转换为导航指令。<br>
◆ 提出起终点连线条件流匹配SGL-CFM，将直线起终点航点序列变形为地图条件路线。<br>
◆ 执行时VLN策略仅接收指令和第一视角观测，地图与脚手架留在上游，支持替换执行器而无需重训地图到语言模块。<br>
真实实验表明其成功率和SPL优于直接地图生成指令、A*脚手架及Gaussian-source CFM。<br>
定性结果显示它能呈现更清晰显著转弯并更好保持预期动作序列，验证路线锚定语言是连接人类可读地图与预训练导航策略的模块化接口。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21229">KnowDemo: Knowledge-Guided Robot Demonstration Generation from Human Videos</a> · <a href="https://zhiyuan-gao.github.io/knowdemo/">代码</a><p>论文针对从人类视频生成机器人演示时，运动参考适配限制行为多样性且任务与场景理解不足导致无效候选的问题，提出 KnowDemo，利用人类视频中的结构化操作知识为目标工作空间生成多样演示。<br>
◆ 提出基于VLM的知识抽取与推理模块，区分任务需求与演示特定选择，并推断任务条件、演示参考和允许执行变化。<br>
◆ 将结构化知识解析到目标场景实体与几何，引导候选生成和筛选，再经运动规划与仿真验证，减少无效候选。<br>
◆ 生成演示具有多模态行为，包括替代接触策略和有效子任务顺序，并带结构化执行标签。<br>
实验表明，该方法能发现仅靠参考配置无法获得的额外可执行模式，并通过任务引导抓取采样提升候选规划成功率；用仿真数据微调预训练π0.5后，在三个任务上实现仿真到真实迁移。</p></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21228">FOCAL-VLA: Subtask-Guided Geometry Distillation and Implicit World Modeling for Vision-Language-Action Models</a> · <a href="https://zhiyuan-gao.github.io/FOCAL-VLA/">代码</a><p>现有VLA直接由当前2D观测映射动作，空间与时间理解不足，且全场景几何监督和未来预测易受冗余信息干扰。FOCAL-VLA提出子任务引导几何蒸馏与隐式世界建模，学习当前空间结构和未来交互动态，并联合指导动作生成。<br>
◆ 子任务引导几何蒸馏：将VGGT几何知识迁移至VLA，通过几何隐变量与子任务相关图像区域特征对齐，使几何学习聚焦当前交互。<br>
◆ 隐式世界建模：利用Track4World提取当前与未来演示帧特征，捕捉当前交互的未来3D演化。<br>
◆ 双表示联合驱动且推理高效：两种互补表示共同生成动作，推理时无需运行VGGT或Track4World，避免额外开销。<br>
◆ 实验验证：在仿真基准和真实操作任务上均超越基线，证明其能提升精确与长程操作性能。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.21045">DEXTERA: From a Single Image to Deployable Dexterous Manipulation via Real-to-Sim-to-Real</a><p>DEXTERA提出自动化real-to-sim-to-real框架，仅凭单张RGB图像即可生成灵巧操作的可部署策略，并用四阶段统一流程完成单图场景分解与VLM物理参数推断、度量对齐与机器人校准、仿真任务基元与VR轨迹合成、共享多模态策略接口。实验覆盖13个任务-本体对、2个灵巧机器人平台和6种策略架构，验证了优于生成基线的视觉与几何重建、跨域轨迹重放的物理一致性，以及零样本真机部署和联合训练带来的成功率提升。<br>
◆ 单图自动构建带物理参数的交互式数字孪生，降低人工建模成本并缩小sim-to-real差距。<br>
◆ 度量场景对齐、物体规范化与形态平衡机器人校准，提升跨域交互一致性。<br>
◆ 可扩展仿真任务基元、VR遥操作与物体中心轨迹合成，统一支持模仿学习和强化学习。<br>
◆ 仿真-真实联合训练将平均物理策略成功率从29.2%提升至61.9%，并适配多样策略架构。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.21022">Catch Me If You Can: Real-Time Feedback Denoising for Responsive VLAs</a><p>论文提出VLA-Feedback，以双时间尺度架构应对扩散式VLA动作块开环执行时动态场景响应不足的问题。<br>
◆ 将低频扩散规划与高频视觉反馈结合，在保持规划表达力的同时实现实时校正。<br>
◆ 保留扩散模型最后一步去噪作为轻量反馈接口，用最新观测在执行前修正每个动作。<br>
◆ 无需重跑完整视觉-语言扩散模型，即可完成实时动作纠错并提升响应性。<br>
在静态LIBERO任务上匹配GR00T，动态仿真平均成功率从27.5%提升到85.0%，真实机器人从51%提升到73%。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20983">PIVOT: Physically Informed Vision-Language Off-Road Traversability for Field Robot Navigation</a><p>本文提出PIVOT，一种物理信息引导的视觉语言越野可通行性导航系统，用VLM语义推理增强传统几何规划。其核心贡献在于让VLM地形评估与真实物理测量挂钩，而非仅依赖语义判断。<br>
◆ 提出基于预测—测量相关性的物理接地方法，将VLM预测的通行能量成本、机器人振动和车轮打滑与实测数据关联，并按相关性加权为统一可通行性分数。<br>
◆ 设计两级导航架构，默认使用几何规划，仅当几何模式找不到路径时才触发VLM语义重规划，从而兼顾鲁棒性与计算效率。<br>
在混合地形约6.4公里路线五次闭环试验中，系统将整体自主性从59.6%提高到97.0%，人工干预从11次降至3次。同时平均干预间隔从69.2米提高到412.9米，表明物理接地VLM评估能显著突破纯几何导航局限，并保持高效规划。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20820">Workspace Models: Lightweight Robotic Memory via Saliency-Driven Supervision</a><p>复杂机器人操作常需长期记忆，但以完整历史为条件会引入虚假相关并损害策略性能。本文提出训练时用VLM识别完成任务所需的当前和历史显著信息，再通过集合重建解码损失将其蒸馏为轻量潜记忆，即workspace token。部署时该token可作为观测的即插即用替代，无需在策略循环中调用VLM，并在仿真和硬件上解决记忆密集型任务。<br>
◆ 提出workspace token这一轻量机器人记忆表示，实现部署时高效查询且避免在线VLM推理。<br>
◆ 设计显著性驱动的监督与集合重建解码蒸馏，把训练时昂贵VLM查询转化为部署时低成本潜记忆。<br>
◆ 发现并验证workspace token不仅更轻量，还比依赖完整历史或在线VLM的策略取得更好性能。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20791">StageGuard: Learning Stage Transitions for Long-Horizon Robot Tasks via Agentic Distillation</a><p>论文面向长时机器人任务中“何时结束当前技能并进入下一子任务”的关键难题，提出 StageGuard 智能体蒸馏框架，以准确且高效地预测阶段转移。<br>
◆ 将教师模型推理与演示轨迹结合，自动生成子任务完成与策略切换的结构化解释，缓解人工完成信号检查器难获取的问题。<br>
◆ 设计轻量学生视觉语言模型，利用上述解释生成紧凑自解释并进行监督微调，实现低延迟在线监控。<br>
◆ 通过智能体蒸馏把大模型推理迁移到小模型，使阶段转移决策边界更贴近任务完成标准，并避免云端大模型的长推理延迟。<br>
◆ 在多个基准轨迹上显著提升阶段转移预测，并集成到 BEHAVIOR-1K 分层控制与真实机器人中验证闭环任务成功率。<br>
结果表明，StageGuard 在提升阶段转移准确性的同时，能够支持高效的在线监控与长时机器人任务执行。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20582">V2-STRep: VLM-Grounded Structured Task Representations for Reusable Robot Skills Acquired from Generated Videos</a><p>V2-STRep提出零样本框架，将生成视频中的单次场景动作转化为可复用机器人技能，核心是视觉语言模型接地的结构化任务表示。<br>
◆ 用结构化任务表示显式编码运动阶段、参考目标与任务相关约束，避免仅依赖隐式视频运动。<br>
◆ 以点、点法线、轴、平面和完整6D位姿等最小几何结构描述目标，并用VLM的2D图像线索结合RGB-D提升到3D，重建任务几何与候选抓取位姿。<br>
◆ 通过几何特定规则将动作迁移到新场景，并用任务约束轨迹优化耦合抓取选择与完整机器人运动规划。<br>
◆ 在满足任务要求的同时利用剩余旋转自由度适应关节限制，且更新部署接地与约束即可复用新兼容指令，无需重新生成视频。<br>
六个真实操作任务实验表明，该方法执行成功率优于基线，支持成功技能的跨场景迁移，并能适应变化的部署指令。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20443">Spatial-Semantic Uncertainty in VLM-Based Target Search: Balancing Exploration and Identification</a><p>本文提出空间-语义不确定性框架，用于VLM机器人目标搜索中平衡探索与识别。<br>
◆ 将空间位置不确定性与目标身份语义不确定性显式分离，并分别维护概率信念，避免二者混同。<br>
◆ 把概率化VLM证据融入全局目标身份后验，并为未发现目标保留概率质量。<br>
◆ 基于空间与语义期望信息增益设计信息论规划器，分别评估候选发现和目标消歧，显式权衡探索与识别。<br>
◆ 在六种VLM不确定性接口和退化观察搜索实验中，EIG规划器置信决策率达75.0%至92.5%，远超随机搜索的20.0%，且增强语义权重可减少无效探索与VLM查询而不损识别质量。<br>
这些结果强调不确定性表示与不确定性驱动规划在具身VLM系统中的不同作用。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20396">Imagine-TAMP: Imagination-Guided Task and Motion Planning in Partial Observability</a><p>Imagine-TAMP提出一种在部分可观测环境中交错规划与执行的框架，用语义和几何想象在昂贵运动规划前比较不同任务级策略。<br>
◆ 用视觉语言模型结合目标与可见物体的常识关系，塑造目标位置的粒子信念。<br>
◆ 用生成式场景模型估计未观测区域的合理几何，支撑对遮挡目标的想象。<br>
◆ 基于目标假设和想象场景生成多种符号计划骨架，并赋予非单位成本以近似操作代价和感知动作揭示目标的可见性。<br>
◆ 将选中的骨架细化为可行连续计划并执行，新观测用于更新信念并在必要时重规划。<br>
实验表明，想象引导评估能改善先观察还是先操作的决策：货架场景成功率从46.0%提升到84.0%，语义信念进一步减少操作和重规划，真机规划时间比仅几何消融减少32%。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19878">Uni-LaDiR: Latent Diffusion Unifies Multimodal Reasoning</a><p>Uni-LaDiR提出统一潜在扩散推理框架，将多模态推理的思维统一到共享潜在空间，而非拼接各模态思维token。<br>
◆ 共享潜在空间统一多模态思维，缓解跨模态表示差异。<br>
◆ 统一编码器把不同模态教师推理步骤映射为共享thought tokens，并保留后续推理及答案或动作所需信息。<br>
◆ 扩散模型从输入和前序块预测下一块thought tokens，建模同一上下文下的多种有效下一步。<br>
◆ 编码器与扩散推理器共享权重联合训练，使thought tokens兼具任务有用性与上下文可预测性。<br>
推理时无需教师观察即可生成token，并在11个VLM基准和2个VLA套件上相对最强基线提升视觉推理7.3%、机器人操作6.1%。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19824">TADreamer: Zero-Shot Language-Guided 3D Navigation for Terrestrial-Aerial Bimodal Robots via Video Imagination</a><p>TADreamer提出一种面向陆空双模态机器人的零样本语言引导3D导航框架，无需任务特定训练或微调，即可把视频想象转化为可执行导航参考。<br>
◆ 利用视觉语言模型将机载观测与指令转为导航提示，筛选有效生成视频，并在需要时提供纠正反馈以触发重生成。<br>
◆ 将所选视频重建为带地面或空中模式标签的3D航点，使视频想象具备可规划的运动语义。<br>
◆ 设计两阶段校准，先用视场约束初始化尺度，再通过点云配准到实测几何，细化轴相关尺度、旋转和平移，缓解尺度模糊与几何畸变。<br>
◆ 将校准航点和模式标签接入结合实测几何的规划器，实现陆空双模态机器人在真实场景中的导航执行。<br>
真实实验中，七类室内外场景均可在两轮内获得可用视频；相比NavDreamer，平均绝对深度误差降低87.7%，平均绝对相对深度误差降低86.3%。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19661">ReShoot: Generative Visual Domain Randomization of Recorded Robot Demonstrations for Visuomotor Policy Learning</a><p>ReShoot提出一种生成式视觉域随机化框架，将已录制机器人演示在改变外观后重新渲染，从而低成本合成视觉多样性并缓解模仿学习策略的视觉过拟合。<br>
◆ 用视觉语言模型自动描述场景并编辑目标属性，如背景、物体颜色或材质，实现可控的外观随机化。<br>
◆ 用边缘条件视频生成器重渲染两路相机视角，并同步更新语言指令，使画面与任务描述保持一致。<br>
◆ 直接复制原演示的动作序列和本体感受轨迹，无需重新标注，使每个生成回合保留原始动作标签。<br>
◆ 在LIBERO、LIBERO-Plus和两个真实平台上验证，混合录制与重渲染数据可保持原性能并提升鲁棒性。<br>
实验显示，LIBERO混合训练达到96.5%对96.9%，LIBERO-Plus鲁棒性85.5%对82.3%；真实平台对重着色物体成功率从0.0%升至42.9%和47.5%，同时保持原外观性能。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19613">TacSushi: Tactile-Grounded World-Action Modeling for Dexterous Sushi Manipulation</a><p>TacSushi是触觉接地的、基于Cosmos3的世界-动作策略，行动时仅用当前观测，训练时则利用记录的未来后果监督。<br>
◆ 提出特征级门控融合，把指尖触觉融入动作表示，而非直接拼接。<br>
◆ 设计训练专用解码器，用动作块预测未来视觉、任务进度、接触风险与触觉摘要，部署时移除。<br>
◆ 让失败试验只提供后果监督，其动作不进入模仿学习。<br>
◆ 构建锚定视觉质量协议，等权融合五项人工与三项VLM评分来评估食品终端质量。<br>
在340成功和50失败真实机器人试验上训练，600次rollout显示其分布内/外成功率68.3%/37.5%，优于无未来监督的36.7%/10.0%和直接触觉拼接的25.0%/17.5%，证明门控触觉融合与训练期预测监督互补有效。</p></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19570">Learning from Success and Failure: Acquiring Adaptive Dialogue Strategies for Social Robots</a><p>本文针对社交机器人传统对话系统依赖专家分别设计对话策略和识别用户属性、真实部署数据收集昂贵且含大量失败案例的问题，提出利用成功与失败交互自动获取对话策略。作者构建了VLM与LLM协同架构：VLM识别用户属性，并将其与对话历史输入LLM，以生成适配特定用户属性的对话策略，同时从田野实验数据集中提取策略并评估效果。<br>
◆ 创新在于同时利用成功和失败交互学习对话策略，突破仅依赖成功样本的局限。<br>
◆ 提出VLM识别用户属性、LLM生成个性化策略的协同架构，实现策略自动获取。<br>
◆ 将失败策略显式纳入策略表示，证明其能补充成功策略并提升整体性能。<br>
◆ 形成从真实部署日志构建可解释策略库、回收失败交互为可复用约束的实用流程，降低开发成本。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19460">Pose-aware Legged Robot Semantic Exploration with Omnidirectional Perception in Confined Unknown Environments</a><p>本文提出POSE，一种面向受限未知环境的腿式机器人姿态感知语义探索系统，利用机体俯仰/横滚与全向相机-LiDAR感知提升目标观测覆盖。<br>
◆ 提出姿态感知视点采样模块，依据部分物体地图的预期覆盖增益选择身体姿态，并通过瞄准对齐执行减少多余姿态调整。<br>
◆ 设计物体中心视点剪枝策略，借助视觉语言模型、持续观察历史和BEV地图，减少冗余检查访问。<br>
◆ 将语义探索视点与几何探索视点统一纳入全局探索规划器，实现探索与精细观测协同。<br>
仿真表明，POSE相比平面规划基线将最终目标表面覆盖率提高8-10个百分点，探索时间降低17-32%，并取得最高平均物体覆盖AUC。<br>
真实机器车间实验验证了该系统在腿式机器人上的适用性，支持通过自适应身体姿态规划改善覆盖效率权衡。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19447">From Wizard-of-Oz Human-Robot Dialogue Collection to a Taxonomy of Robot Response Decisions: A Retrospective Analysis of Assistive Pilot Interactions</a><p>论文回顾性分析五名参与者在轮椅机械臂辅助室内任务中的Wizard-of-Oz对话，发现无正式通信策略虽保留真实行为，却导致机器人响应决策不一致，并由此从40个episode构建响应决策分类法。<br>
◆ 从真实辅助交互中提炼层次化分类法，涵盖ANSWER、REPORT_DONE、REFUSE、CONFIRM、CLARIFY、ACT六种响应模式。<br>
◆ 同时定义intent、referential、spatial、intelligibility四类歧义，为机器人何时行动、确认、澄清或拒绝提供实践判据。<br>
◆ 用两名人类和一名AI标注者验证方案，clean-label率达91%和89%，Cohen&#x27;s kappa在决策点、模式和歧义层面为0.72至0.95。<br>
◆ 微调LLaVA-1.6-7B于分类标签，在ACT与CLARIFY上证明用该分类法训练视觉语言模型可行。<br>
◆ 识别决策点与REPORT_DONE的边界案例，提出约束协议以提升后续对话采集一致性。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19138">In-Context Robot Learning with VLM Agents</a><p>本文提出GPT-Policy，一个面向机器人的通用智能体框架，旨在无需梯度更新或持久修改任务参数的情况下实现部署时情境学习。<br>
◆ 集成上下文编译器，保留任务相关视觉转变，把演示、示例和交互反馈转化为可迁移线索。<br>
◆ 以视觉语言模型为决策核心，根据上下文提议可执行的机器人工具动作。<br>
◆ 引入约束控制器，对每个动作进行验证、执行并报告结果，形成可闭环纠错的机器人行为。<br>
◆ 在真实机器人上系统评估成功率、效率、跨模型表现和上下文消融，验证情境学习的可靠性与局限。<br>
◆ 实验发现，人类视频演示即使无机器人动作标签也能提升任务完成，对齐动作参考在接触敏感任务上增益更大，为VLM通用能力落地物理行为提供实证基础并揭示部署挑战。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18920">PhysVGGT: Feed-Forward Dense Physical Property Estimation from A Single Image</a><p>PhysVGGT提出一种从单张RGB图像一次前向预测稠密物理属性图与物体级质量的前馈模型，可估计摩擦系数、邵氏硬度、杨氏模量和密度，避免现有方法的高计算开销。<br>
◆ 将物理属性估计建模为逐像素稠密预测问题，并利用视觉几何Transformer提取几何感知token。<br>
◆ 设计稠密预测分支估计局部物理属性，同时用全局预测分支估计物体级质量。<br>
◆ 构建可扩展伪标签生成流程，支持大规模弱监督训练，显著减少昂贵物理测量需求。<br>
在ABO-500上取得最优性能，并有效泛化到分布外NeRF2Physics，且无需逐物体重建和测试时优化，单图推理仅0.13秒，比先前最优快27倍。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18869">KINO: A Keyframe Interface for VLM Planning and Whole-Body Control in Humanoid Loco-Manipulation</a><p>论文提出一种面向人形移动操作的分层框架，把运动关键帧作为VLM任务规划与RL全身控制之间的中间表示。<br>
◆ 以关键帧统一表达目标全身姿态及可选物体姿态，桥接语言规划、场景理解与全身控制。<br>
◆ VLM依据语言指令、场景观测和执行反馈，从预定义库中选择连续任务相关关键帧，并重定向到当前物体位姿与尺寸。<br>
◆ 关键帧条件全身策略将选定关键帧转化为关节级动作，实现协调的全身移动与操作。<br>
◆ 提出基于显著性的关键帧采样策略训练低层策略，在稀疏VLM关键帧下将端到端任务成功率从44%提升到92%。<br>
论文在仿真与Unitree G1上验证取物、运输和放置任务，支持单手与双手操作，并可泛化到训练参考之外的放置位置。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18789">AdaGeoVLN: Selective Geometry Across Representation Depth and Navigation Time for Vision-Language Navigation</a> · <a href="https://humanoid-research.github.io/adageovln/">代码</a><p>AdaGeoVLN提出一种流式视觉语言导航框架，核心是联合利用表示深度与导航时间上的几何信息。<br>
◆ 提出分层GFM-VLM融合，将GFM早期、中期、后期表示耦合到连续策略阶段，而非反复注入终端特征。<br>
◆ 设计导航感知GFM记忆，按指令相关性、几何置信度和转移新颖性保留历史VGGT全局注意力KV状态，并设置每层有界预算。<br>
◆ 保留状态在融合前为后续观测提供几何上下文，且仅用单RGB流、无需额外导航专用外部数据。<br>
在R2R-CE和RxR-CE上取得强性能。消融表明，多深度耦合明显优于匹配位置的终端特征重复注入，有界保留在保持性能的同时大幅减少GFM-KV内存。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18718">Calibrated Probabilistic Obstruction Reasoning with Vision-Language Models for Grasping in Clutter</a><p>CPOR-Grasp 提出面向杂乱抓取的校准概率阻碍推理框架，将 VLM、深度与 amodal 掩码证据校准融合，并把成对阻碍不确定性传播到抓取、移除或延迟决策。<br>
◆ 不再固守单一阻碍图或移除策略，而是诱导有效阻碍图分布，并边缘化计算目标可达性与阻碍物移除概率。<br>
◆ 通过保留最高概率图实现可处理推断，并用被丢弃概率质量的总变差上界支持可认证决策、自适应停止和原则性延迟。<br>
◆ 在 Gemini Robotics 上把校准误差从 0.1416 降至 0.0185，显著缓解 VLM 预测失准。<br>
◆ 图截断在 99.74% 决策上与精确推理一致，且使用图数量少 56 倍。<br>
在合成和真实 UNOBench 场景中，CPOR-Grasp 优于现有方法，真实实验平均成功率达 77.8%。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18581">GroundingVLN: Reasoning and Acting with Grounding for Vision-Language Navigation</a><p>针对现有VLN中语义推理与空间执行脱节、推理未锚定视觉证据且高层决策缺精确空间目标的难题，论文提出GroundingVLN，以视觉 grounding 作为推理与行动的共享接口。<br>
◆ 推理时锚定：在结构化推理中将任务相关视觉证据绑定到精确图像位置，实现 grounding reasoning。<br>
◆ 行动时锚定：预测与进度对齐的像素目标，并由几何规划器转化为底层动作，实现 acting through grounding。<br>
◆ 数据与训练：构建时序对齐的 GroundingCOTVLN-188K，并提出 GEAR 强化学习对齐 grounded reasoning、空间决策与下游执行。<br>
实验表明其在 R2R-CE 和 RxR-CE 达 69.9% 与 75.1% SR，仅用最强基线 0.9% 训练数据，且仅用 R2R 训练即可在 RxR-CE 获 59.9% SR，超出最强基线 20.1%。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18518">Robot Visions: Breaking reCAPTCHA at Zero Cost and Zero Shot</a><p>本文系统研究Google reCAPTCHA，将其视觉挑战分为Type A独立图像块（静态与动态）和Type B单图4×4网格两类。<br>
◆ 首次证明完全免费、本地运行的开源模型可在零样本、零成本下攻破Google reCAPTCHA，无需训练和API访问。<br>
◆ 针对两类挑战设计零样本求解器，Type A用CLIP达58%单挑战准确率，Type B用OWLv2达43.5%。<br>
◆ 构建端到端自动求解器，在500个真实reCAPTCHA会话中取得92.6%的每会话成功率。<br>
◆ 展示非技术攻击者仅靠自然语言指令操作普通AI助手即可实施攻击，把攻击技能门槛降至近零。<br>
◆ 揭示reCAPTCHA视觉挑战式回退机制已成防御链最弱环节，挑战式视觉CAPTCHA或已走到生命周期终点。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18451">VLM-MPPI: Grounding Natural Language in Behaviorally Diverse Trajectories for Aerial Navigation</a><p>本文提出一种面向杂乱室内环境的层次化无人机导航框架，将自然语言意图与动态可行飞行行为对齐。<br>
◆ 采用六个行为条件MPPI规划器并行集成，通过模式特定引导代价与采样偏置诱导不同轨迹模式，形成紧凑且有意多样的候选集，而非随机扰动。<br>
◆ 将三维候选轨迹投影到机载第一人称RGB视图，把语言接地转化为视觉动作选择问题，由预训练VLM根据叠加图像和语言提示异步选择候选索引。<br>
◆ 构建MPPI 20Hz重规划与PID底层跟踪的异步协同管线，在VLM延迟下仍保持语言对齐与飞行安全。<br>
◆ 在Isaac Sim和真实四旋翼平台（LiDAR、RGB）验证，实现语义有意义的行为多样性、可重复安全飞行，并在评估场景中达到100%任务成功。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18374">Decoupling Vision, Language, and Action for Efficient Multi-Task Robot Policies</a><p>论文研究解耦视觉、语言与动作模块能否替代庞大VLA主干，以更低成本完成多任务机器人操控。<br>
◆ 提出DEM，用微调DINOv3视觉编码器、冻结NeoBERT语言编码器和MeanFlow动作头组成解耦策略。<br>
◆ 通过固定演示、训练预算、任务和评测平台，仅更换视觉、语言和动作组件，与七种VLA基线进行受控对比。<br>
◆ MeanFlow动作头能在单次前向中生成整个动作块，显著降低每个控制步的推理开销。<br>
◆ 在18个仿真任务和3个真实机器人任务上，DEM成功率与SOTA VLM主干策略相当，但推理频率高8到17倍，单次推理能耗低6到15倍。<br>
◆ 证明在低层操作任务范围内，现代独立视觉/语言编码器加轻量动作头能取得更优的成功率—延迟—能耗权衡。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18324">RAFAIL: Relationship-Aware Failure Detection for Robotic Manipulation</a><p>RAFAIL提出一种面向机器人操作执行失败的检测框架，其核心是将失败判断转化为任务相关实体关系中的异常检测。它关注夹爪与物体、物体与目标等关系，把OOD检测聚焦到与失败相关的观测部分，从而降低任务无关场景变化的干扰。离线用VLM标注成功演示的任务进度和关系重要性，学习基于点云的关系表示；运行时用关系特定OOD检测器评估表示，并无需VLM推理预测关系重要性和进度，且不需失败数据，在三个真实任务上取得73.4%平衡准确率并优于最强OOD与不确定性基线。<br>
◆ 以任务相关实体关系为检测单元，将失败建模为关系层面的OOD异常。<br>
◆ 利用VLM离线标注任务进度与关系重要性，学习不依赖策略内部特征的点云关系表示。<br>
◆ 在线避免VLM推理，无需失败数据，并在真实操作任务上超越OOD和不确定性基线。</p></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18119">Fetch My Beer: Synthetic-to-real Hierarchical Policy for Smooth Pick-and-place</a> · <a href="https://fetch-my-beer.github.io/">代码</a><p>本文提出面向液体容器稳定运输的合成到真实分层策略，在拾放过程中抑制晃动并防止溢出。<br>
◆ 构建可扩展合成数据管线：合成抓取、用视觉语言模型过滤不稳定姿态，并通过流体仿真验证运输轨迹。<br>
◆ 提出分层扩散控制器：高层将语言与视觉观测映射为SE(3)控制目标，低层在紧凑潜空间规划并解码密集动作块。<br>
◆ 通过潜空间规划与动作块解码实现高频平滑控制，满足轨迹级动态稳定需求。<br>
◆ 将物理验证的数据生成与分层扩散控制耦合，形成从仿真到真实部署的完整框架。<br>
实验表明，该系统在运输平滑性和动态稳定性上优于现有先进操作策略。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17771">HINT-Plan: Human Intention-Aware Robot Task Planning in Context-Rich Environments using Vision Language Models</a><p>HINT-Plan提出了一种将人类意图预测融入机器人任务规划的新方法，以弥补现有研究多关注低层避障、忽视人类高层行为影响的问题。<br>
◆ 它利用视觉语言模型从第三人称图像观测中预测人类高层意图，并将意图转化为目标状态，进而求解人机联合任务规划问题。<br>
◆ 它采用分层场景图作为富上下文环境的高层表示，并把环境拓扑与可操作知识翻译为形式化规划语言，以保证生成计划可执行。<br>
◆ 在照片级仿真中，HINT-Plan的人机联合任务规划总体成功率达到69.71%，比基线最高提升35.29%，同时减少了功能冲突。<br>
结果表明，显式地将推断出的人类意图纳入形式化多智能体任务规划，能够有效支持主动的人类感知机器人决策。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17247">DriveMCP: An Agentic AI framework for Advanced Driver Assistance System</a><p>DriveMCP提出一种模块化、可审计的智能体驾驶辅助框架，将感知、合规推理、车辆状态解释与安全仲裁统一为一条流水线。<br>
◆ 以DriveLM作为视觉语言前端生成图结构场景理解与语言化驾驶信息，并通过结构化解析层从模型输出中提取限速与辖区线索，而非直接注入仿真真值。<br>
◆ 采用有状态编排层统一调度三类MCP专家服务：规则服务器做辖区交通法规与标志约定的检索增强合规推理，天气服务器估计牵引风险与限速建议，MCP-CAN服务器接入CAN/OBD遥测与诊断上下文进行健康感知风险塑形。<br>
◆ 将专家输出融合为结构化决策与建议动作，再由受RSS启发的护栏在有限在线自适应下仲裁“告知”与“执行”。<br>
◆ 在CARLA多语言、跨境和动态限速场景中验证，相较VLM-Direct、VLM-Direct+RAG和VLM-Tools-NoArbiter基线，减少交通违规与超速，提升危险响应时间，并保持亚秒级建议延迟。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17021">sensVLA: Spatially-Grounded Vision-Language-Action Model for Autonomous Wheel Loader</a><p>sensVLA是面向自主轮式装载机的视觉-语言-动作架构，核心是在统一决策中融合任务语义、第一视角、本体感受与3D场景几何。<br>
◆ 它结合Qwen3-2B视觉语言模型与全可训练Transformer动作专家，并用流匹配速度回归训练动作专家。<br>
◆ 它将前后激光雷达融合得到的BEV特征，经专用交叉注意力通路直接送入动作专家，同时让视觉语言模型处理前后RGB以提供任务条件语义。<br>
◆ 该设计解耦空间定位与语言推理，但在决策时保留两流交互，从而显式增强空间grounding。<br>
◆ 动作专家预测纵向速度、转向、车体位移、臂速率和铲斗速率六个控制维度。<br>
◆ 在真实装载机数据上，加载场景纵向速度RMSE降低28%、位移误差降低9%，相机流损坏或移除时退化减少29%。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17007">Search-Based Metamorphic Testing of Vision-Language Models in Autonomous Underwater Robotic Software</a><p>本文聚焦自主水下机器人软件中视觉语言模型质量保障不足，提出搜索式蜕变测试方法 MetaVLM。该方法通过识别水下图像的最小变换集来诱发错误预测，从而暴露 VLM 失效。它使用 NSGA-II 多目标搜索，并在 BLIP 和 CLIP 上与随机搜索基线对比。<br>
◆ 面向 AUR 水下环境，将蜕变测试与搜索优化结合用于 VLM 质量评估。<br>
◆ 以最小图像变换集为目标，用 NSGA-II 多目标搜索高效诱导并暴露模型误判。<br>
◆ 在 BLIP 和 CLIP 上实证对比随机搜索，揭示 VLM 强弱并为软件工程实践与研究提炼经验。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.16884">Bridging Learned Visual Perception and Symbolic Belief-Space Planning</a><p>论文关注部分可观测环境下，智能体如何在不完整状态知识下获得可验证的符号规划。现有 VLM-as-planner 和 VLM-as-grounder 两类范式虽连接视觉感知与符号推理，却忽略规划中的不确定性，导致鲁棒性不足。<br>
◆ 提出第三种范式 VLM-as-probabilistic-grounder，将 VLM 谓词 grounding 的不确定性建模为符号状态上的概率分布。<br>
◆ 使规划器能在信念空间而非确定性初始状态下规划，从而生成对感知不确定性更鲁棒的计划。<br>
◆ 在模拟家庭机器人实验中，该方法相比确定性 grounding 提升了鲁棒性和任务成功率，表明基础模型可用于不确定环境下的可靠规划。<br>
总体而言，其核心贡献是桥接学习视觉感知与符号信念空间规划，为不确定感知下的可验证规划提供了新路径。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.15976">MessyMem: Learning-from-Doing Memory for Mobile Manipulation</a><p>论文提出MessyMem，一个面向移动机械臂的持久记忆系统，使机器人能从交互经验中学习并跨未来任务重用知识。<br>
◆维护空间接地的3D场景图，持续记录物体与位置信息。<br>
◆将交互中学到的物体属性和操作结果增强到场景图中。<br>
◆链接视觉观察，支持从历史关键帧中进行细粒度回忆与证据检索。<br>
在仿真和真实移动机械臂上评估，连续25任务、超3小时的模拟中达到80.0%任务进度。<br>
它比最强消融高14.8个百分点、比最强外部基线高28.9个百分点，并能从数千关键帧及一小时以上历史中检索任务相关证据。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.16368">UDAV: Uncertainty-Driven Adaptive VLM Waypoint Planner</a><p>UDAV面向无人机引导无人车越野导航，利用VLM从航拍图像生成航点，并解决其预测缺乏可靠性指示的问题。<br>
◆ 提出多次随机轨迹采样并选取medoid作为自一致名义路线，以优于单次确定性预测。<br>
◆ 基于随机轨迹空间离散度估计航点预测不确定性，并在内部航点最大不确定性超阈值时触发重考虑阶段。<br>
在400条两架无人机飞行保留轨迹查询上，随机medoid将ADE从147.4降至115.9像素，完整规划器平均ADE为110.4像素，较确定性规划降低25.1%，且全部查询均产生有效轨迹。<br>
UDAV还取得最低90分位和95分位误差，优于K=10共识基线，并以K=5 medoid为参照将这两项误差从225.3和326.0降至199.0和290.8像素。<br>
◆ 证明随机VLM预测既能提供更强名义路线，也能提供可操作的不确定性信号，以选择性缓解大规划误差。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15870">WLA$^3$: World Latent Action Modeling for Semantics, Dynamics, and Kinematics</a> · <a href="https://wla-3.github.io/">代码</a><p>论文提出WLA^3框架，以世界状态转移中的潜在动作作为跨异构数据的统一低噪监督，缓解通用策略模型动作标签稀缺且不统一的问题。WLAM从局部多模态世界状态变化中学习紧凑潜在动作和转移特征，并用部分模态重建与重叠窗口一致性增强鲁棒性。<br>
◆ 统一世界潜在动作表示：把同步相机视角与可用具身状态变化编码为紧凑局部潜在动作及更丰富转移特征。<br>
◆ 跨语义、动态和运动学复用：局部潜在动作支持物理动态建模，段级特征经SLA监督VLM，动作专家联合预测潜在动作与机器人控制。<br>
◆ 人类视频与机器人轨迹协同：人类视频提供可扩展转移监督，机器人轨迹把共享表示落地为可执行原生控制并支持人到机器人迁移。<br>
实验显示，LARYBench上32维潜在动作平均分类准确率达67.89%；六项真实机器人任务平均成功率81.9%，优于π0.5的66.2%，且随中期数据规模提升而改善。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15322">Planning in the Backbone: DiffAdapterVLA for Native Continuous Trajectory Generation with Driving VLMs</a><p>本文提出DiffAdapterVLA，将驾驶规划直接嵌入VLM骨干，实现Planning in the Backbone。<br>
◆将显式轨迹token注入VLM后层，使轨迹状态在骨干前向计算中与不同深度驾驶条件共同演化。<br>
◆用轻量逐层DiffAdapter把该计算组织为递归轨迹精炼，实现连续轨迹生成。<br>
◆设计非对称联合注意力，保持条件流对轨迹规划的有向指导。<br>
◆仅适配轻量轨迹模块，无需独立规划器，把已有驾驶先验转成高效连续规划能力。<br>
NAVSIM实验表明，该方法以少量可训练参数实现高质量闭环规划和低端到端延迟，验证了后层联合演化的有效性。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15169">GRAVA: Grounded Reasoning-to-Action Representation and Learning for Autonomous Driving</a><p>本文提出GRAVA，围绕Grounded Reasoning-to-Action，将grounding、reasoning与动作生成统一在单一自回归流中。<br>
◆ 将动作相关语言指代链接到2D视觉区域和自车物理状态，并以轨迹锚定类型图组织对象交互与决策，再序列化为grounded reasoning。<br>
◆ 让单一VLM先输出grounded reasoning，再生成紧凑Executable Planner动作，并确定性解码为连续轨迹，紧密连接推理与可执行行为。<br>
◆ 提出agentic GRA数据构建流程，融合前向场景grounding与后向轨迹anchoring，构建含220万grounded QA和7万GRA推理轨迹的GR-NavSim。<br>
◆ 设计渐进训练策略，先预训练建立grounded cognition，再通过模仿建立推理到动作接口，最后用强化学习与探索提升驾驶行为。<br>
GRAVA-8B仅用约60%人类驾驶示范做动作监督，就在NAVSIM纯自回归驾驶模型中达SOTA，并在内部长尾上使关键物体合规率和闭环驾驶分数较仅动作预测分别提升19.3%和20.5%，表明保留动作相关物理证据贯穿grounded reasoning到可执行动作具有显著收益。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15142">C$^2$Nav: Compare Before You Commit for Zero-Shot Vision-and-Language Navigation</a><p>C2Nav提出一种让VLM只比较控制器构造备选、而把几何量、阈值、动作幅度与执行留给物理侧的互补型模型-机器人接口，并实现为免训练框架。<br>
◆ 看：对经过物理校验的候选视角做序数Gaze Election，把选择转化为相对比较而非直接输出路点或朝向。<br>
◆ 记：维护紧凑路线草图，并比较相邻指令段假设，以支持长程导航中的指令分解与状态追踪。<br>
◆ 到：结合犹豫阶梯、回看比较和可撤销回退，将停止判断变为可复核、可撤回的决策。<br>
在OpenNav R2R-CE 100上，C2Nav搭配Qwen3-VL-8B-Instruct达到41.0% OSR、31.0% SR、16.7% SPL，搭配GPT-5.5达到54.0% OSR、44.0% SR、29.0% SPL。<br>
消融和角色反转显示，去掉三大模块或把比较式回答换成基数/绝对式回答都会显著降低SR，说明受约束决策接口与更强VLM推理互补而非可互换。</p></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14973">PhysBrain 1.5: From Vision-Language Models to Physical Foundation Models</a><p>PhysBrain 1.5提出统一物理基础模型，将物理环境理解、动作生成与未来状态预测整合进同一学习框架，并围绕观察、交互、环境变化的物理闭环建模。<br>
◆ 以通用视觉语言模型为起点，把语言响应、末端运动与密集视觉目标编码成离散序列，通过自回归下一token预测联合优化。<br>
◆ 预训练仅用人类交互视频提供具身监督，以任务为中心的情节关联语义空间上下文、恢复运动和后续观察。<br>
◆ 通过混合人类演示、机器人轨迹和模拟经验的监督微调，模型获得跨源适应能力。<br>
在28个具身理解基准上，8B模型均分72.5，创开源新SOTA，与GPT-6-Astra、Gemini 3.6 Flash等领先闭源模型相当，并在14项基准上取得开源最佳，同时保留通用多模态能力。<br>
定性结果表明，它能生成末端执行器轨迹，并通过空间对齐的RGB、深度和机器人掩码输出预测未来场景。</p></td></tr>
<tr><td>2026.09.13</td><td><a href="https://arxiv.org/pdf/2609.14543">NavPatch: Evidence-Guided Object-Level Costmap Correction with Vision-Language Models</a><p>本文提出NavPatch，一种面向移动机器人代价地图的对象级修正层，用于弥合几何障碍表示与导航语义需求之间的差距。<br>
它利用视觉语言模型进行周期场景理解，对导航相关物体赋予ADD、REMOVE或EXTEND修正，并用开放词汇定位、LiDAR/RGB-D三维支撑和跨帧维护保证证据可靠。<br>
◆ 将代价地图修正从像素/几何层面提升到对象语义层面，显式处理低矮电缆漏检、柔性窗帘误阻塞和交通锥需扩展禁行区等问题。<br>
◆ 融合开放词汇grounding与多模态三维观测，并设计观测质量过滤和跨帧提交、替换、撤销机制，降低瞬时误判。<br>
◆ 在50次真实机器人试验中取得86.0%总成功率；200次消融显示成功率由70.0%升至86.0%，误提交率由68.4%降至40.7%。<br>
上述结果验证了证据引导的对象级修正能提升导航鲁棒性，并优于仅依赖当前观测的更新策略。</p></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.13812">GeomVLA: Unifying Scene, Motion, and Action in 3D</a><p>GeomVLA提出一个在机器人中心3D坐标系内统一感知、潜在场景运动预测与动作生成的VLA模型。<br>
◆ 用深度和相机标定将预训练VLM特征提升为空间落地的3D场景token，同时保留VLM语义。<br>
◆ 引入任务条件化的3D Scene Trajectory Denoiser，学习场景点在3D中预期运动的潜在表示。<br>
◆ 不将预测轨迹作为开环计划执行，而是抽取中间运动token，经几何感知注意力条件化3D流动作去噪器。<br>
◆ 在CALVIN达SOTA，LIBERO和RoboTwin2.0有竞争力，真实操作中无需机器人动作预训练也优于强基线。<br>
消融表明仅未来运动推理不足，主要增益来自场景表示、运动预测与动作在感知到动作全流程中的几何一致性。</p></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.13606">From Vision to Harvest: Benchmarking Vision-Language Models for Multi-Arm Robotic Fruit Harvesting</a><p>本文提出首个评估预训练视觉语言模型零样本多臂水果采摘规划的综合基准，采用真实苹果和柑橘园图像，并与传统感知加规划流程对比。<br>
◆ 首次构建面向多臂水果采摘的VLM零样本规划基准，填补系统评测空白。<br>
◆ 设计VLM直接生成采摘序列和各机械臂路径点、轻量轨迹验证器检查碰撞的规划流程。<br>
◆ 使用真实苹果与柑橘园图像，覆盖多样环境并增强基准现实性。<br>
◆ 系统比较VLM流程与传统感知加规划流程，揭示前沿VLM的零样本规划能力。<br>
◆ 实验表明前沿VLM可生成有效多臂计划，但三维路径点精度与碰撞感知协调仍是实际部署瓶颈。</p></td></tr>
<tr><td>2026.09.10</td><td><a href="https://arxiv.org/pdf/2609.13308">GroundBench: A Factorized, Counterfactual Benchmark for Locating VLM Affordance Failures</a><p>论文提出 GroundBench，用于诊断视觉语言模型操作可供性失败，核心是把“命名目标部件”带来的增益分解为视觉定位、机械推理与类别到动作关联。<br>
◆ 构建六分支合并条件，逐步加入受控信息包，系统隔离不同信息源对动作预测的影响。<br>
◆ 设计反事实重问，要求模型针对同一图像中可见的另一真实部件作答，以检测文本捷径。<br>
◆ 在1068条预测中发现：只给区域不给身份时准确率不超0.53多数基线，只给身份不给位置则提升至0.74、0.68、0.68，且增益多由部件类别直接决定动作，表明类别到动作关联主导。<br>
◆ 无视觉控制下GPT-5分数不变或提升，但GPT-4o mini下降，且关节类型与运动轴信息无增益，揭示该解释并非普遍。<br>
◆ 在32个物体的74对反事实样本上，GPT-5达到0.86成对合规、0.07捷径率，但推转抬升垂直案例全失败，证明基准能定位真实可供性失败。</p></td></tr>
<tr><td>2026.09.10</td><td><a href="https://arxiv.org/pdf/2609.12285">AnchorVLN: Geometry-Anchored Vision-Language Grounding Reasoning for Open-Vocabulary Navigation</a><p>AnchorVLN面向无地图、开放词汇的未见室内视觉语言导航，要求智能体遵循自然语言、定位物体并回答空间问题。现有多模态VLM虽具开放词汇接地与零样本推理，却难以直接从图像稳定输出距离、方位和比较关系等度量量。该工作提出AnchorVLN，核心规则是VLM提出语义、几何决定度量。<br>
◆ 以EMBODIED-NAV-MCP形式实现，作为由VLM智能体通过紧凑可调用工具驱动的MCP服务器。<br>
◆ 工具模式不接受米制距离或弧度方位，从而在不修改下游自主栈的前提下强制语义-几何边界。<br>
◆ 在CMU VLN Challenge 2026上验证：完整系统指令跟随达64.4%，缺控制器建模降13.3个百分点；物体指代中几何锚定使10/45题超过重叠阈值，直接坐标估计为0/45，中位中心误差从3.37米降至2.48米。</p></td></tr>
<tr><td>2026.09.10</td><td><a href="https://arxiv.org/pdf/2609.12075">Efficient Vision-Language-Action Management and Serving for Robot Factories</a><p>针对机器人工厂VLA推理延迟敏感、需边缘多GPU服务器满足SLO，而现有系统难以支持多机器人多模型请求及毫秒级多阶段服务的问题，本文提出Robion，这是首个面向多机器人、多模型、多GPU边缘服务器的VLA服务与管理系统。<br>
◆ 服务引擎在单GPU内用两条流解耦VLM与ADiT阶段，动态限制VLM流SM数量，确保ADiT总能并行获得计算资源。<br>
◆ 通过跨模型共享流实现多模型共置，并按剩余SLO时间最少优先调度请求，降低逾期风险。<br>
◆ 管理引擎支持灵活模型放置，并集成智能流量控制器，在给定放置下最大化每模型批处理，同时约束各GPU负载以达成SLO。<br>
实验显示，Robion单模型服务在98% SLO达成下，平均机器人负载较vLLM-Omni和Monolithic分别提升6.7倍和1.5倍；在4-GPU服务器上服务8个模型时最多支持64个机器人。</p></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.10855">Evaluation of Vision-Language Models Across Diverse Coastal Environments</a><p>本文针对视觉语言模型在海岸环境感知中缺乏系统评估的问题，构建了夏威夷欧胡岛三个区域、七次任务采集的密集标注海岸数据集，含1000余张图像、18个语义类别和7400余个实例。<br>
◆ 提出面向多样海岸环境的密集标注数据集，覆盖多区域多任务且具有细粒度语义标注。<br>
◆ 设计文本到掩码、掩码到掩码、掩码到文本三类互补实验，系统评测七个现代视觉语言模型。<br>
◆ 发现景观大类识别优于传统物体和海岸类别，海岸概念最具挑战，但环境背景并非共享类别性能差异的决定因素。<br>
◆ 揭示替代文本标签能显著改善部分海岸概念识别，表明性能瓶颈受分割与语言表征影响。<br>
研究进一步通过海岸与陆地数据集对比及掩码匹配实验，指出海岸类别低性能主要源于分割和语言表示，而非单纯环境上下文。</p></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.10522">Show-Harness: Just a VLM Agent Can Play Robots</a><p>Show-Harness提出一种Embodied Harness，通过紧凑语义接口连接VLM意图与机器人动作，让VLM能“玩”机器人。其核心是让VLM在离散语义动作单元上推理，再由具身解释器确定性映射为本地动作，使VLM直接负责细粒度物理决策。<br>
◆ 统一语义动作接口，可直接解锁闭源前沿VLM做零样本机器人控制，也能用少量GPU小时微调小型开源VLM实现低成本部署。<br>
◆ 提出GUMI，将同一语义动作空间扩展到GUI演示收集，让人和智能体无需专用遥操作硬件即可跨具身“玩”机器人。<br>
◆ 大量实验表明，配备Show-Harness的VLM智能体在任务、具身和环境上泛化更稳，优于代表性agentic与VLA范式，说明无需额外模型容量或昂贵具身预训练即可释放基础VLM的具身能力。</p></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.09808">GTA-2: A Multi-VLM Framework for Synthesizing Robot Manipulation Skills via Grounded Task Axes</a> · <a href="https://gta2-project.github.io/">代码</a><p>GTA-2提出模块化多VLM框架，用可复用物体中心任务轴组件构建可执行、任务定制的机器人操作技能。<br>
◆ 它不端到端预测动作或组合固定任务级原语，而把技能表示为含任务相关关键点与轴、控制器组合和场景依赖参数的语义子任务。<br>
◆ 四个专用VLM代理分别完成任务分解、抽象任务轴技能构建、控制器参数分配和RGB-D视觉特征落地，形成抽象到落地的因子化流程。<br>
◆ 该因子化使系统无需任务特定演示、策略训练或微调即可零样本生成技能。<br>
◆ 中间决策显式保留，允许人类针对错误阶段做局部反馈修正，同时不破坏正确组件。<br>
在14个真实机器人操作任务中，GTA-2平均零样本成功率达73.9%，比最强基线高31.4个百分点，定向修正后升至90.7%。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08638">CASD: Chunk-Aligned Semantic Distillation for Multi-StageRobot Manipulation</a><p>该论文提出CASD，解决多阶段机器人操作中动作块跨越多个阶段而标签仅描述当前阶段的问题。核心贡献是为整个动作块生成语义训练目标，而非仅依赖第一步标签。方法利用离线视觉语言模型将演示分割为带描述的阶段，并根据阶段在动作块内的占比加权生成语义目标，同时涵盖阶段转换信息。CASD生成器仅基于当前观测、机器人状态和任务指令预测该语义目标，推理时无需在线调用视觉语言模型或解码推理链。冻结生成器后训练条件策略，语义分支每次策略查询仅运行一次，显著降低计算开销。实验显示该方法在LIBERO、RoboTwin 2.0和MolmoSpaces等多个基准上超越已有参照，但性能因骨干集成方式而异。<br>
◆ 提出动作块与语义目标对齐的蒸馏框架，将阶段占比转化为连续监督信号。<br>
◆ 语义目标显式建模跨阶段转换，使策略感知块内任务进度。<br>
◆ 训练阶段利用离线教师生成语义标签，推理阶段零额外视觉语言模型调用。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08583">Estimating Semantic Ambiguity via Gaussian Context Distributions for VLM-Driven Traversability Analysis</a><p>该论文提出一种显式建模语义歧义的视觉可通行性估计流水线，通过将视觉语言模型的开放词汇预测锚定到连续物理尺度，解决非结构化环境下VLM预测冲突导致的导航风险。其核心贡献是构建高斯上下文分布来统一表示模型的语义响应，并从中同时推导稠密可通行图与稠密不确定图，实现对地形安全性的统计性评估。在真实GOOSE数据集上的实验表明，该不确定性度量能够有效反映视觉伪影和混合地形重叠等歧义来源，同时保持有竞争力的通行性估计性能。<br>
◆ 提出概念锚定方法，将VLM开放词汇输出映射到连续可通行性物理尺度。<br>
◆ 设计高斯上下文分布，利用均值和方差分别生成可通行图与不确定图。<br>
◆ 不确定性指标可解释性强，能关联并量化语义歧义的具体来源。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08444">Safe Task Planning with Long-Term Graph Memory for Embodied Agents</a><p>本论文提出SafeMem框架，用于提升具身智能体在部分可观测环境中的安全任务规划能力，核心贡献是通过长期图记忆弥补视野局限导致的风险盲区。<br>
◆创新点一：基于观测增量构建并动态维护环境的长期语义图记忆，存储物体及其空间语义关系，为风险判断提供全局历史信息。<br>
◆创新点二：设计基于大模型的显式风险预测器，利用图记忆评估候选高层动作，避免只依赖当前视觉输入。<br>
◆创新点三：引入保守度可调的“解释-重规划”循环，检测到危害时生成自然语言解释并触发替代方案，平衡安全性与任务效率。<br>
◆创新点四：在危险的具身智能基准和真实机器人上验证，方法显著优于先进视觉语言模型规划器，证明其在安全性和实用性上的提升。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08224">3DWay: Generalizing Robot Manipulation via 3D Consistent Waypoints</a> · <a href="https://github.com/ziqin-h/3DWay">代码</a><p>3DWay提出一种从多视角图像预测三维一致路点的新方法，摒弃传统二维轨迹带来的深度模糊，为机器人操控提供明确的三维运动引导。该方法将三维路点预测巧妙转化为生成多视角一致的二维路点，再通过几何三角化恢复三维位置，从而在不牺牲预训练视觉语言模型强大先验的前提下实现显式三维推理。实验表明，预测的三维路点既能有效增强现有VLA策略的空间泛化能力，也可直接执行简单任务。<br>
◆ 创新点一：提出三维一致路点表示，克服二维轨迹与深度估计的固有歧义。<br>
◆ 创新点二：将三维预测重构为“多视角一致二维点生成加三角化”，保持VLM先验的可利用性。<br>
◆ 创新点三：验证了该路点作为中间表示可同时服务策略引导与直接执行，提升三维空间扎根与视觉语言推理能力。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08217">Drive by Hindsight and Foresight: Tool-Grounded Synergistic Reasoning over Hierarchical Memory for Autonomous Driving</a><p>该论文提出一种将层次化驾驶记忆与主动工具调用紧密耦合的闭环推理框架，以解决视觉语言模型在自动驾驶中存在的幻觉、时空感知弱和泛化不足问题。其核心贡献包括三方面：一是构建场景级短期记忆与演化长期记忆相结合的层次驾驶记忆；二是设计记忆与工具协同推理机制，让模型在推理时按需调用工具，并在离线阶段沉淀可复用经验；三是提出数据生成与两阶段训练流程，通过教师多步展开构建可信轨迹，并用SFT与GRPO训练。实验表明该7B模型在DriveLMM-o1上总体推理分达80.03，多选题准确率79.09%，超过最强基线7.74个百分点，且跨基准泛化出色。消融研究验证了各组件有效性：短期记忆将时空理解准确率提升24.2分，离线长时记忆固化在参数冻结下额外带来3.57分增益，体现出持续自我进化能力。<br>
◆ 首个将层次记忆与主动工具调用闭环协同的自动驾驶推理框架。<br>
◆ 设计场景级短期记忆与经验级长期记忆，分别支撑动态感知与知识复用。<br>
◆ 提出记忆引导的自适应工具调用，在推理期精炼推理并离线沉淀经验。<br>
◆ 构建多步教师轨迹数据与SFT、GRPO两阶段训练，增强决策可信度。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08164">Dual-Layer Semantic-Spatial Belief Mapping for Aerial Object Goal Navigation</a><p>本文提出AeroBelief，一种面向无人机目标导航的双层语义空间信念映射框架，用于将视觉语言模型产生的瞬时观测转化为持久空间引导，提升室外未知环境中的物体目标导航性能。其核心贡献在于构建了直觉层与证据层分离的信念表征，分别捕捉场景级上下文线索与目标级可靠证据，并通过证据门控融合生成空间信念热点，解决了VLM输出噪声大、稀疏和时空不稳定问题。<br>
◆创新点一：设计双层语义空间信念映射机制，区分宽泛上下文与目标特定证据，增强导航解释性与鲁棒性。<br>
◆创新点二：提出目标条件视觉推理与保守证据筛选方法，在空间累积前过滤低质量观测，提升目标识别可靠性。<br>
◆创新点三：引入以无人机为中心的局部区域引导，基于四叉树覆盖生成偏航对齐的方向建议，并结合时间承诺机制保持探索压力，避免重复低收益搜索。在UAV-ON基准上，AeroBelief取得最优成功率、目标成功率与路径长度加权成功率，验证了持久语义空间信念、保守证据筛选和稳定区域引导的有效性。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08130">Observe Before You Alert: Adaptive Driver Alerting with Vision-Language Models</a><p>本文提出VLAlert框架，将驾驶预警从二值风险评分重构为SILENT、OBSERVE和ALERT三动作策略，其中OBSERVE作为内部证据收集决策，能延迟不确定警告并动态改变观察窗口，形成自适应感知-行动循环。在VLAlert-Bench统一基准和自然驾驶ADAS接管片段上，VLAlert相比现有方法获得更高的部署效用与预测准确率。<br>
◆将预警生成建模为三动作策略，首次引入OBSERVE动作实现自适应证据收集与警告时机决策。<br>
◆使用Qwen3-VL-4B作为安全证据生成器，并池化结构化信念跨度隐藏状态，得到面向危险估计与策略预测的紧凑表示。<br>
◆构建跨四个真实行车记录仪数据集统一逐帧基准VLAlert-Bench，并验证了向自然驾驶ADAS接管任务的迁移能力。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08123">DISEIL: Demonstration Distillation for Sample-Efficient Imitation Learning</a><p>DISEIL针对交互式模仿学习中三个关键决策进行改进，即何时打断、纠正哪种失败以及演示从哪里开始，首次让后两个决策变得有目的性。其核心贡献是让学习者在自主练习后，主动请求最需要的演示，而非被动接受随机触发的纠正。<br>
◆创新点一：用策略首次不可靠的步骤标记失败片段，并以几何描述符表征该时刻，将失败聚类为可识别的重复模式。<br>
◆创新点二：利用视觉语言模型和语言模型读取选中的失败模式，自动生成对下一次演示的具体请求，避免人工设计请求规则。<br>
◆创新点三：引入任务约束存储，在消耗专家时间前校验请求的可执行性，确保只请求有效演示。<br>
◆创新点四：在全部十个状态与图像观测设置中，仅改变专家被请求的内容，就取得最高平均留出成功率，且在小预算下优势最大。该工作目前局限于单轮练习与仿真，但为未来按请求成本分配人类教学努力提供了新方向。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07581">ICI-VLA: In-Context Imitation with Spatiotemporally Aligned Demonstrations for Vision-Language-Action Models</a><p>ICI-VLA提出一种结合训练与检索的框架，使视觉-语言-动作模型仅通过上下文演示即可在测试时快速适应新任务，全程无需梯度更新，解决了传统VLA依赖额外微调导致部署低效的问题。与主流基于动作专用多模态融合的VLA不同，该方法保留VLM原生文本生成接口，将动作预测建模为文本token生成，简化了模型结构。框架将长轨迹拆解为带语义标签的短示例，并训练RD-Encoder利用动态时间规整挖掘正样本，确保检索到的演示与当前子任务的阶段和几何特征对齐。<br>
◆创新点一：提出无需测试时参数更新的固定VLA策略，仅靠检索微演示进行条件生成，实现少样本即插即用。<br>
◆创新点二：设计RD-Encoder与DTW正样本挖掘策略，实现演示与当前子任务的时空对齐检索，提升上下文有效性。<br>
◆创新点三：引入目标动作掩蔽作为上下文损坏目标，抑制模型直接复制动作，迫使策略更多依赖当前观测。<br>
在LIBERO上平均成功率97.7%，RoboTwin 2.0上达60.4%，超出最高基线19.3个百分点，四项真实任务平均83.2%，证明固定VLA策略可受益于时空对齐的测试时演示。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07474">Where Should Language Sit in a Multimodal Model? Lessons from What Language Does to Human Perception and Cognition</a><p>本文借鉴语言对人类感知、大脑和思维影响的百年证据，系统审视语言在多模态模型中的角色，并提出语言应处于模型边界与共享码本中，而非作为内部表示。<br>
◆ 将语言视为基于共享码本的压缩器，指出词是索引、内容在接收方，并以此框架统一解释人类与模型的语言作用。<br>
◆ 通过六个视觉语言模型和两个机器人策略的线索冲突实验，量化了模型对冲突信息的加权方式，发现其遵循可靠性排序，但常直接复制文本且对冗余线索处理不当。<br>
◆ 发现语言路径的存在会导致模型无法学习能标识任务的视觉线索，揭示了当前架构中语言通道对视觉学习的抑制。<br>
◆ 基于人脑“失去语言思维仍存”的证据，主张删除模型内部语言表征，将语言限制在输入输出和外部共享码本，以提升可审计性与鲁棒性。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07394">Social Intuition vs. Machine Reasoning: Anticipating Human-Robot Interaction from multiple modalities</a><p>本研究以服务机器人视角预测行人交互意图为任务，系统比较了人类直觉与多种模型的表现，并区分了仅姿态与完整视频两种输入条件。在HUI360数据集的固定测试子集上，人类在仅姿态输入时仅比轻量姿态模型高出0.08的F1分数，但在完整视频条件下大幅领先视觉语言模型达0.2。同时发现视觉语言模型的最佳性能与模型规模无正相关，说明其推理能力尚不足以替代人类的社会直觉。<br>
◆首次在同一机器人视角交互预测任务上建立人类表现与姿态模型、视觉语言模型之间的直接对比基准。<br>
◆揭示多模态视频线索对人类直觉起关键作用，而现有推理模型未能有效利用这些线索实现同等预测。<br>
◆证明模型规模并非性能瓶颈，为面向社交机器人的交互预测感知方向提供了新的评估视角与改进依据。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07211">Phase-and-First-Arrival VLM Feedback for Sparse-Reward Reinforcement Learning in Surgical Manipulation</a><p>该论文针对稀疏奖励下手术操作难以从失败尝试中学习的问题，提出阶段与首次到达反馈机制，让视觉语言模型仅用一次查询即可识别视频中已完成的视觉阶段及其首次到达时间，从而复用部分行为并定位时间信用。作者构建了包含刚体和变形任务的阶段化基准SurgPhaseBench，并在仿真与硬件上验证了方法有效性。仿真结果表明该方法平均成功率75.2%，显著高于使用相同视觉输入的CLIP奖励模型的52.1%，证明轨迹级视觉监督能保留局部进度并提供稀疏控制所需的时间信用。五句话内包含贡献，创新点分列如下。<br>
◆ 提出阶段加首次到达反馈，以单次VLM查询同时提供语义进度与时间定位，克服了传统标量评分缺乏时间信息的问题。<br>
◆ 将任务分解为视觉可验证的连续阶段，使失败轨迹中可复用的抓取、提起或转移等操作能被明确识别和利用。<br>
◆ 仅改变奖励表示而保持底层视觉输入一致即能提升性能，说明反馈形式本身对稀疏奖励学习具有关键作用。<br>
◆ 在真实硬件上验证了同一记录可用于自主取块与滑落恢复，展示了该反馈对实际操作中瞬时错误的可扩展处理能力。</p></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.06880">Contextual Observer Grounding: Evaluating Situated Spatial Reasoning in Vision-Language Models</a> · <a href="https://mimo-owl.github.io/POVBench/">代码</a><p>本文提出情境观察者锚定这一新能力，用于评估视觉语言模型在具身任务中能否从语境线索推断说话者视角并理解该视角下的空间关系。为支撑该研究，作者构建了POVBench数据集，其中包含3D场景和自然语言查询，并系统区分了推测、明示和给定三种观察者锚定形式。实验发现，现有视觉语言模型在基于方向语言定位未明确目标时表现不佳，即使观察者锚定已明确给出；而显式分解观察者相对空间推理可显著提升定位性能。<br>
◆提出“情境观察者锚定”概念，将视角推断与空间定位能力进行联合评估。<br>
◆构建POVBench基准，通过多视角观测和三类锚定条件解耦空间推理难点。<br>
◆揭示现有VLM的局限性，并证明显式分解空间推理能有效改善目标定位。</p></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06629">Physico-Geospatial Grounded Scene Interpretation for Mobile Robotics</a><p>本文针对移动机器人场景理解中物理地理空间知识缺失的问题，提出一种无需修改预训练视觉语言模型（VLM）的推理阶段增强方案。该方法将VLM生成的语义描述与OpenStreetMap建筑及街道信息、传感器提供的位置时间与度量数据相结合，并由大语言模型（LLM）统一融合生成自然语言描述。在校园户外采集中，建筑接地任务F1分数达0.83，路径表面接地为0.64，初步验证了系统概念的有效性。<br>
◆创新性地在不改变VLM参数与结构的前提下，通过外部知识增强其场景解释输出。<br>
◆提出利用LLM融合异质物理地理空间数据（OSM、传感器、语义）的统一接地框架。<br>
◆公开了面向移动机器人场景解释的验证代码与实验结果，支持可复现研究。</p></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06368">LANTERN: A Closed-Loop Benchmark for VLM-Based Cooperative Driving with Temporally Grounded Warnings</a><p>LANTERN是一个面向VLM协作驾驶的闭环基准，核心是在时间上对协作警告进行接地评估，并采用配对执行协议隔离警告本身的作用。<br>
◆创新点一：将警告开始、危险发生、警告终止和事后恢复四类时间事件分离，并通过匹配有无警告的执行来独立度量警告贡献，避免与车载视觉混淆。<br>
◆创新点二：涵盖六个安全关键场景族，提供3272条训练序列和23.6万帧，以及120对匹配路线用于闭环测试，同时设置无危险控制以惩罚无条件刹车。<br>
◆创新点三：提出合作统一分数CUS，作为安全门控指标，联合奖励路线进度、预判、安全间距和恢复能力。<br>
◆创新点四：闭环配对协议结合时间接地设计，能有效区分模型优劣。<br>
在代表性VLM模型上，添加警告使CUS从34.6提升至75.5，验证了协作警告的价值和基准的判别力。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.05401">Same Trajectory, Contradictory Rewards (ROBORMBENCH): Paraphrase Fragility in Vision Language Reward Models</a><p>本文揭示了视觉语言模型作为机器人奖励函数时缺乏释义不变性，同一轨迹在语义等价但措辞不同的指令下会得到矛盾的评价，甚至从成功翻转为失败。为此构建了ROBORMBENCH基准，包含2390条真实机器人轨迹、真实进度标签和21673个经人工验证的释义，覆盖词汇、句法和动作目标改写。实验表明多种开源与闭源VLM存在广泛且严重的释义敏感性，改写差异越大稳定性越差，且扩大模型规模或引入显式推理无法可靠缓解。相比之下，经过轨迹监督训练的专业奖励模型显著更稳定，说明释义鲁棒性是可靠VLM奖励建模的核心要求。<br>
◆首次系统定义并量化VLM奖励模型中的释义脆弱性问题。<br>
◆构建了大规模真实机器人轨迹与验证释义的专用基准ROBORMBENCH。<br>
◆揭示缩放与推理能力不能自动带来释义鲁棒性这一反直觉发现。<br>
◆证明轨迹监督训练能有效提升奖励模型的释义稳定性。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.04607">Open-Set 3D Scene Graphs for Field Robotics: An Outdoor Case Study</a><p>这篇论文通过五个户外数据集实地测试，系统分析了开放集三维场景图（3DSG）在复杂环境中的性能与挑战。<br>
◆创新点一：首次提出用于评估语义和结构一致性的新指标，可检测同一环境重复遍历时图谱的稳定性。<br>
◆创新点二：揭示了VLM点嵌入普遍存在离群点与多模式问题，在约30%点中离群比例超过0.1。<br>
◆创新点三：量化了户外3DSG在导航目标检索中的可行性，成功率达约70%，同时指出路径效率和可穿越性缺陷。<br>
◆创新点四：发现区域级理解在自然环境中F1仅约0.359，并验证了多公里轨迹下地图可保持小于600MB的紧凑规模。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.03483">Air-Ground Collaborative Vision-and-Language Navigation via Shared Bird&#x27;s-Eye Maps</a> · <a href="https://github.com/ZSN2024/AGC-VLN">代码</a><p>本文针对空地协同视觉语言导航(AGC-VLN)这一尚未充分探索的任务,提出了首个无需训练的基线方法AGC-VLN。研究观察到现有单智能体训练方法缺乏协作机制,而CARLA-Air评测显示五个先进VLA模型均未表现出稳定的协作行为,甚至朴素的语义通信或双向耦合反而会降低性能。其核心思路是:利用训练免费方法将导航分解为VLM语义推理与确定性几何执行,从而暴露出一个协作接口——由UAV在鸟瞰视角下渲染UGV位姿与目标位置,生成带有距离标注的CAR/GOAL标记共享鸟瞰图。<br>
◆ 首个空地协同VLN训练免费基线AGC-VLN,建立了统一的协作框架<br>
◆ 提出以共享鸟瞰图作为协作接口,通过CAR/GOAL标记与距离标签将UGV的位姿和VLM锚定目标可视化<br>
◆ 设计了3D-SPF算法,在UAV下视视角中对目标进行空间搜索与定位<br>
◆ 充分利用UAV全局视野与UGV道路跟随执行能力的互补性,实现闭环控制下的协同导航<br>
在CARLA-Air的Town10HD场景100个闭环回合中,AGC-VLN达到77.0%的联合成功率,较最弱单体(UAV)提升27.0%,并超越最强单智能体基线Travel UAV达24.0个百分点。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.04070">Continuous Actions from Discrete Minds: Latent-Aligned Planning for End-to-End Autonomous Driving</a><p>本文提出LaPla，一种面向端到端自动驾驶的视觉-语言-动作统一框架，旨在弥合视觉语言模型的离散推理与连续物理动作之间的模态鸿沟。方法核心是通过残差VQ-VAE构建动作分词器，将车辆运动学特征编码为结构化潜空间表示，并基于此实现隐空间对齐的规划。<br>
◆ 将离散码本表示重新用作物理先验，有效桥接高层语义与原始动作空间之间的模态差异<br>
◆ 引入并发动作查询机制，在单次前向传播中因果关注多视图图像、历史动作与文本指令等多模态上下文，并将隐藏状态直接投影到预训练VQ-VAE潜空间<br>
◆ 利用冻结解码器将连续潜变量转化为动作，消除量化误差并避免耗时的自回归生成过程<br>
在nuScenes开放循环评测中，LaPla将长时域L2误差较当前最优VLA方法降低15.52%；在NVIDIA AlpaSim闭环仿真中将成功率提升33.34个百分点，同时显著降低推理延迟，验证了其在精度、效率与物理可行性方面的综合优势。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03611">FailBench: How Reliable are VLMs at Judging Robot Task Success?</a><p>本文核心贡献是提出了FailBench基准,用于评估视觉语言模型在机器人任务失败检测中的可靠性。该基准涵盖14个公开数据源、2197次操作尝试,其中75%为自然失败且包含大量跨领域真实场景,弥补了现有基准在跨域泛化评估上的不足。<br>
◆ 创新点一:构建大规模跨域失败检测基准,涵盖真实与模拟数据且多数失败为自然产生,系统评估VLM在不同场景下的泛化能力。<br>
◆ 创新点二:发现专门微调的失败检测模型反而劣于通用VLM及其预训练基线,揭示了任务专用微调的局限性。<br>
◆ 创新点三:揭示了视觉证据需求对性能的关键影响,接触密集型装配任务上模型性能接近随机猜测,显示其细粒度感知能力不足。<br>
◆ 创新点四:指出模型存在系统性偏向预测成功的偏差,且该偏差在增加推理努力后仍持续存在,揭示了当前VLM的固有局限。<br>
◆ 创新点五:提出无需训练的输入级干预方法,通过空间定位和裁剪结果相关区域,使最优检测器性能提升2.4个百分点。</p></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03276">R2S-Eval: Robot Evaluation with Real-to-Sim Calibration via Vision-Language Models</a><p>针对现有机器人策略评估依赖人工、效率低且仅关注二元成功率的不足，本文提出R2S-Eval框架，将真实到仿真标定与视觉语言模型偏好评估相结合。<br>
◆通过真实到仿真标定技术高效生成与真实环境对齐的仿真回放视频，显著减少重复硬件试验需求，降低人工成本。<br>
◆利用视觉语言模型作为评估器，对回放视频进行成对偏好比较并聚合成策略排名，捕捉二元标签难以反映的执行质量差异。<br>
◆提出可验证的评估协议，衡量评估管道在统计稳定性、减少硬件操作以及与人类偏好一致性方面的有效性。<br>
◆在仿真和真实环境中的实验表明，该方法能够产出可靠稳定的策略结论，并与人类判断高度一致。<br>
该工作将机器人评估从人工成功率统计推进到自动化、统计稳定且具有质量感知的新阶段。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02270">CrashDiffuser: VLM-Guided Collision Intent Reasoning for Fine-Grained Safety-Critical Traffic Scenario Generation</a><p>该论文研究细粒度安全关键交通场景生成任务，要求生成的对抗场景不仅能引发碰撞，还需精确控制目标车辆上的接触区域（前、后或侧面）。针对现有方法对碰撞位置控制能力有限的问题，作者提出了CrashDiffuser框架，将高层语义碰撞意图推理与底层连续轨迹合成解耦，实现闭环、可控的场景生成。<br>
◆ 基于视觉语言模型（VLM）构建分层碰撞意图接口，在初始化阶段提取可复用的场景级上下文，在每步重规划时输出结构化动作元组（速度变化、转向行为、碰撞阶段），作为扩散模型的语义条件。<br>
◆ 提出碰撞引导的采样、候选轨迹选择与短时域重规划机制，使对抗轨迹生成能够动态适应目标车辆行为演化，并在闭环仿真中持续优化。<br>
◆ 在WOMD数据集上，CrashDiffuser单次尝试目标碰撞率达50.33%，三次尝试提升至67.98%，接触区域控制成功率达40.05%，同时保持良好的轨迹自然度，组件消融实验验证了各模块设计的有效性。</p></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2609.00242">CoLT-Drive: Counterfactual Long-Tail Benchmarking and Knowledge-Preserving Adaptation for Driving Affordance Prediction</a> · <a href="https://github.com/tangzhengxu/CoLT-Drive">代码</a><p>这篇论文指出长尾自动驾驶故障不应仅被归类为罕见物体识别错误，而应从决策层面重新审视，即模型是否理解罕见物体对自车可行高层动作的影响。作者将这一任务形式化为驾驶可供性预测（driving affordance prediction），即根据前视图像、自车运动历史和导航指令输出结构化的纵向-横向元动作对。<br>
◆构建了CoLT-Drive基准，包含3,536个反事实长尾样本，通过将罕见物体插入固定驾驶场景来评估模型在决策层面的预测能力。<br>
◆提出KPA知识保持自适应框架，包含三个组件：结构化的感知到决策提示、基于SLERP的专家合并、以及面向决策状态的RegMoE（基于LoRA的混合专家模块）。<br>
◆RegMoE能够根据不同驾驶决策状态分配轻量化的自适应容量，同时保留预训练模型的开世界知识。<br>
在域内驾驶数据划分和CoLT-Drive上的实验表明，KPA在CoLT-Drive上达到60.8%的动作对准确率，显著优于Qwen3-VL-2B基线（50.3%）和LoRA SFT（32.4%），同时保持有竞争力的域内准确率。</p></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.30935">LightNav-0: Eliciting VLM Spatial Intelligence for Generalist Embodied Navigation</a><p>LightNav-0是一个面向通用具身导航的紧凑型模型，旨在直接激发预训练视觉语言模型（VLM）的空间智能，实现跨任务、环境和机器人形态的统一导航。其核心创新点如下：<br>
◆ 提出统一token接口：双通道指向（dual-channel pointing）表达与场景和形态无关的空间意图，残差向量量化动作tokenizer将其映射为形态特定的精确轨迹，无需任务专用预测头。<br>
◆ 设计时序感知的视觉历史压缩机制，并结合具身推理（ER）中训练、监督微调和强化学习的完整训练流程。<br>
◆ 单一模型同时支持指令跟随、开放词汇目标导航和视觉跟踪等多种任务，训练数据涵盖2K+场景和4K+小时导航语料。<br>
◆ 初始化模型LightNav-ER在8个具身推理基准上取得最高均值，LightNav-0在10个公开导航仿真环境中达到单目成功率最优。<br>
◆ 真实场景实验验证了模型在不同机器人形态、多样场景以及静态和动态目标间的零样本泛化能力，证明紧凑VLM可作为通用具身导航的统一可迁移骨干网络。</p></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.30821">Lucida: Parse, Generate, and Place for Composable Real-to-Sim Scene Modeling</a><p>Lucida针对真实室内场景的可组合建模任务，将传统流程（解析、生成、放置）的要求重新分配，让每一步只依赖真实采集能稳定提供的信息，把精度推迟到流程末端而非起始处实现，从而在杂乱捕获条件下仍能完成高质量的Real-to-Sim重建。系统将视频解析为带有逐实例多视角证据的场景图，基于证据为每个实例生成完整资产，并使用VLM策略进行精确放置。<br>
核心创新点如下：<br>
◆ 将实例解析、资产生成与场景放置的精度要求进行重新分配，使各阶段仅依赖真实采集的可靠输入，最终精度通过端到端协同达到，而非在起始阶段强求。<br>
◆ 提出基于多视角证据的场景图表示方法，从视频中提取每个实例的观测证据，为后续资产生成提供鲁棒的多视图信息基础。<br>
◆ 设计GizmoAct放置策略，将对象放置建模为多轮GUI交互任务，VLM在闭环中操控物体的gizmo对齐工具并自主判断对齐完成时机。<br>
◆ 在多个基准上取得显著提升，包括R2S-Scene场景级3D检测mAP较Boxer提升69%，CA-1M上ADD-SB@0.05从57.8%提升至83.4%，场景重建F-Score从SAM3D的0.794提升至0.924。</p></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.30396">Scaffolding Foundation Models into Physical-World Agents Pushes the Frontier of Long-Horizon Navigation</a><p>该论文针对长视野物理世界智能体中高层推理与底层导航难以兼顾的难题,提出NavMCP代理框架,将视觉语言模型的推理能力与导航基础模型(NFM)的执行能力进行有效耦合。VLM负责决定需要寻找何种证据、在何处搜索以及何时停止,NFM则将每个语义子目标落地为闭环导航行为,从而把孤立的导航回合转化为持续的具身交互。<br>
◆ 提出NavMCP代理化脚手架框架,无需重新训练即可将VLM与NFM整合为长视野物理世界智能体。<br>
◆ 设计意图、观测、记忆三大协作通道:意图通道将证据需求转化为导航调用,观测通道将回放转为基于源的轨迹证据,记忆通道跨调用积累发现、负面证据与未解决目标。<br>
◆ 在HM-EQA、MT-HM3D、EXPRESS-Bench等具身问答基准上取得最优结果,在HM-EQA上以相同骨干较回合式接口提升14.9个百分点。<br>
◆ 在Unitree Go2真机实验中达到78.3%成功率,随任务视野延长,相对最强基线的优势从10点扩大至45点,验证了持续任务级推理在长视野导航中的关键作用。</p></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.30289">CometVLA: Co-Training on an Embodied Data Pyramid towards Physical Understanding</a><p>CometVLA针对视觉-语言-动作模型在需要物理常识的操作任务中表现脆弱的问题,系统性地弥合了物理理解与机器人动作生成之间的鸿沟。研究者首先指出,现有物理VQA数据通常脱离具身场景且与机器人动作域不对齐,自我中心视频仅被用作辅助预训练,且更强的VLM物理理解是否真正有助于下游动作生成尚不明确。为此,论文构建了与机器人动作数据和本体严格对齐的具身物理VQA语料库CometData和基准CometBench,并提出在具身数据金字塔(遥操作、仿真、自我中心轨迹、VQA)上进行协同训练。核心创新点如下:<br>
◆ 构建CometData与CometBench,提出首个与机器人动作数据及本体严格对齐的具身物理VQA语料库与评测基准<br>
◆ 设计Global Action Prior (GAP) tokens作为紧凑可学习瓶颈,隔离任务无关的运动规律,避免物理常识注入破坏预训练VLM骨干<br>
◆ 在涵盖遥操作、仿真、自我中心轨迹与VQA的具身数据金字塔上进行协同训练,统一物理理解与动作生成<br>
◆ 通过相关性分析实证证明,VLM在CometBench上表现越强,VLA操作成功率越高,确立物理理解预训练对下游动作的真正价值<br>
在真实操作任务和RoboTwin仿真中,CometVLA均稳定超越强VLA基线,验证了所提方法的有效性。</p></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29208">AdaVLA: Adaptive Step Flow Matching for Training-free Acceleration of Vision-Language-Action Models</a><p>AdaVLA针对视觉-语言-动作模型的计算开销大、难以在边缘设备实时部署的问题，提出了一种无需训练的在线自适应加速框架。现有加速方法通常依赖微调或访问训练数据，且主要关注VLM推理部分，未能针对流匹配中固有的迭代ODE求解过程进行优化。<br>
◆ 提出基于流匹配轨迹曲率的新型置信度度量指标，能够在线量化动作生成的置信水平。<br>
◆ 利用该指标动态减少推理步数，并通过高效计算的重要性评估自适应调整MLP剪枝比例。<br>
◆ 整个框架无需任何训练数据或微调过程，完全在线运行，保护数据隐私。<br>
◆ 在LIBERO基准和Jetson AGX Orin设备上，π_0.5和X-VLA分别实现1.87倍和2.24倍加速，成功率几乎无损，并在真实机器人任务中通过SmolVLA验证了鲁棒性。</p></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29114">CGFM-Nav: Cognitive Graph-Field Memory for Semantic-Guided Lifelong Multimodal Embodied Navigation</a><p>本文针对视觉-语言导航中环境表示难以同时支持显式语义记忆和连续探索引导的挑战,提出了认知图场记忆CGFM及其导航框架CGFM-Nav。CGFM将物体、空间关系和视觉观测组织为多模态场景图,实现目标检索和长时序推理;在无可靠目标匹配时,将图结构证据投影为目标条件语义前沿场,引导智能体向语义有前景的边界和区域探索。CGFM-Nav以基础模型Qwen3-VL-8B为骨干,融合任务相关子图选择、VLM推理与验证反馈形成闭环决策。在GOAT-Bench上的实验表明,总体成功率从53.2%提升至63.0%,SPL从30.0%提升至39.6%,验证了显式语义记忆与语义引导探索结合的有效性。<br>
◆ 提出认知图场记忆CGFM,将显式关系记忆与连续空间直觉耦合,统一支持语义记忆和探索引导。<br>
◆ 构建多模态场景图组织物体、空间关系和视觉观测,实现跨任务目标检索与长时序推理。<br>
◆ 设计目标条件语义前沿场,在无可靠目标匹配时引导探索朝向语义有前景区域。<br>
◆ 提出CGFM-Nav框架,集成子图选择、VLM推理与验证反馈形成闭环决策机制。<br>
◆ 在GOAT-Bench上以Qwen3-VL-8B为骨干实现显著性能提升,验证方法有效性。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28718">RoboPhys-3D: A Comprehensive Embodied World Model Evaluation via 3D Reconstruction</a><p>本文针对视频世界模型在具身智能中缺乏统一三维评估标准的问题，提出了RoboPhys-3D基准，核心贡献与创新点如下：<br>
该基准基于RoboTwin 2.0构建，包含50个操作任务、5000个回合和25000段多视角真值视频，覆盖四种评估场景。<br>
◆创新点一：将生成视频与真值视频通过同一三维重建管线处理，从而分离出重建误差与生成误差，实现真正的3D几何一致性评估。<br>
◆创新点二：提出50个互补指标，涵盖像素保真度、三维几何一致性、状态级理解和任务级完备性四个层次，评估维度全面系统。<br>
◆创新点三：引入层次化的Average Full Score综合得分和任务对齐的RoboPhyscore紧凑得分，其中RoboPhyscore与人类评价高度一致（Pearson r=0.9761，Spearman ρ=0.8962），验证了其有效性。<br>
实验发现Cosmos 3表现最佳（RoboPhyscore 0.6330），但状态和执行层面的指标揭示了感知和VLM评判无法捕捉的深层失败，证明三维落地、执行感知的评估对EWM能力衡量至关重要。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28279">STEGNav: Spatio-Temporal Event Graph Reasoning for Multimodal Lifelong Object Navigation</a><p>本文提出STEGNav，一种无需训练的多模态终身导航框架，其核心贡献是将传统场景图扩展为时空事件图，以解决区分相似实例、联合表示目标与探索前沿以及复用导航经验的问题。<br>
◆空间轴执行查询条件下的实例锚定，同时表示语义目标与具备可达性、路径代价和探索效用的占据感知前沿。<br>
◆时间轴通过轨迹感知双窗口记忆，保留近期决策轨迹事件和已验证的跨子任务结果，实现经验复用。<br>
◆基于视觉语言模型的导航代理对时空事件图进行推理，并选择目标实例或探索前沿作为下一步目标。在GOAT-Bench、HM3Dv1和HM3Dv2上，STEGNav分别取得66.3%成功率与39.7 SPL，以及64.0%和69.4%的成功率。消融和误差分析验证了两条轴的互补作用，表明事件驱动的时空表征能显著提升导航可靠性和跨子任务经验利用效率。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28246">Training-free Suction Grasp Detection for Deformed Aseptic Cartons Using Vision-Language Models and Geometric Surface Scoring</a><p>该论文提出了一种无需训练的吸盘抓取检测系统，专门用于分拣变形的一次性饮料纸盒（利乐包），将目标识别与抓取点选择解耦，实现了对几何形态不规则物体的鲁棒抓取。系统首先利用开放词汇视觉语言模型根据文本提示检测纸盒，再用SAM2将检测结果细化为实例分割掩膜，最后通过几何评分方法结合表面平整度与法向量对齐度来选取最优吸盘接触点。<br>
◆ 无需训练的开集检测框架，融合视觉语言模型与SAM2实现零样本目标识别与实例分割<br>
◆ 将目标识别与吸盘抓取点选择解耦为两个独立模块，提升系统灵活性与可扩展性<br>
◆ 提出融合表面平整度与法向量对齐度的几何评分策略，专门针对变形物体的吸盘吸附需求<br>
◆ 系统比较了K近邻PCA、Sobel叉积和RANSAC平面拟合三种几何方法在曲面评估中的性能表现<br>
在真实机器人平台上对三种变形程度、35个杂乱场景的实验表明，单物体抓取成功率达88.2%，杂乱环境下的端到端回收成功率为72.6%，验证了该方案在可回收垃圾分拣任务中的有效性。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28075">Plan Along the Way: Event-Triggered Foundation-Model Planning for TAMP Execution in Partially Observable Manipulation</a><p>本文针对部分可观测环境下的机器人操作任务，提出了一种名为ROBUST TAMP的模块化LLM/VLM引导的反应式任务与运动规划框架。其核心思路是将基础模型规划器严格限制在当前可见的关系化场景状态范围内，并通过对可执行接口的严格校验来确保生成的任务级动作可落地执行。<br>
◆ 将基础模型规划器约束在当前可见的场景状态上，强制遵循&quot;所见即所规划&quot;原则，避免对未观测信息的幻觉式推理。<br>
◆ 引入严格的可执行接口验证机制，仅接受符合规范的底层动作，拒绝不合规的高层指令，从而保证规划的可执行性。<br>
◆ 将目标对象发现事件与执行失败事件统一建模为结构化的重规划触发事件，并结合已完成动作历史进行上下文感知的再规划。<br>
◆ 在稳定执行窗口后重建可见场景状态，实现&quot;沿路规划&quot;的事件驱动反应式闭环，而非依赖预先完整的世界模型。<br>
在六类RLBench/CoppeliaSim厨房与烧烤场景中，系统对隐藏对象、非目标物体干扰、铰接容器和时序操作均表现出鲁棒性，并系统比较了不同规模文本LLM与VLM规划器在成功率、部分目标完成、推理代价等方面的差异。</p></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.27793">CAVE-NAV: VLM-Based Autonomous 3D Navigation in Underwater Cave Environments</a><p>针对水下洞穴环境中视觉退化导致特征定位失效、声呐建图过于保守、通信受限难以远程引导等难题，本文提出了CAVE-NAV自主导航框架。该框架将视觉语言模型与思维链推理相结合，从RGB图像、深度图与声呐垂向净空等多模态输入中，依据光强梯度、通道形态和几何复杂度等环境线索推断可通行方向，实现受限空间内的三维安全导航。<br>
◆ 提出首个面向水下洞穴的VLM+CoT自主导航框架，绕过传统稠密特征定位与建图范式，直接由环境语义驱动导航决策。<br>
◆ 设计融合RGB、深度与声呐垂向净空的多模态感知模块，为VLM提供互补的环境信息表征。<br>
◆ 引入基于光强梯度、通道形态与几何复杂度的环境线索推理机制，赋予系统在视觉退化条件下稳健推断可行方向的能力。<br>
◆ 在多种洞穴拓扑的高保真仿真中完成全部端到端穿越，全程无碰撞并保持安全净空距离。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27550">Beyond Data Scaling: Representation-Centric Continued Pre-training for Vision-Language-Action Models</a><p>本文针对机器人数据难以大规模采集的核心瓶颈,提出VLA模型的发展应从&quot;数据规模化&quot;转向&quot;表征质量&quot;优化,即在固定数据预算下通过持续预训练将有限轨迹转化为可迁移的视觉-动作知识。作者设计了一种面向VLA的VLM骨干网络VLAct,在任务微调前先用大规模异构多具身机器人数据进行持续预训练,并在微调阶段允许使用任务专属的动作头。<br>
◆ 提出VLM先验保持机制,有效防止持续预训练过程中视觉语言模型的通用先验被破坏,保留跨具身共享的语义基础。<br>
◆ 设计多头连续动作协同监督策略,鼓励不同具身间的动作语义对齐,实现知识的跨形态迁移。<br>
◆ 采用部分统一的多具身动作布局方案,在保持具身特异性的同时实现表征空间的共享。<br>
在LIBERO-Plus、RoboTwin 2.0、RoboDojo等多个基准上,VLAct均超越工业级VLA系统;在未见具身RoboCasa-GR1上,仅用20%下游数据即超越使用全量数据的GR00T-N1.6,且仅需16块GPU即可完成训练,证明表征中心的持续预训练是与数据扩展互补的重要独立方向。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27384">FlashVLA: Streaming Action Decoding for Fast and Asynchronous VLA Inference</a><p>论文针对视觉-语言-动作模型部署时推理延迟高、异步执行不稳定的问题，提出了FlashVLA流式动作解码框架。该框架通过维护包含多个不同噪声水平动作块的流式缓冲区，并结合块级因果注意力机制，实现了每个推理步骤即可输出一个可执行动作块的流式解码过程。<br>
◆创新一：构建流式动作缓冲区并设计块级因果注意力机制，将传统多步迭代去噪重构为单步可执行的解码流程，显著降低了推理延迟。<br>
◆创新二：采用块级自回归解码形式，隐式保持动作的时间连续性，无需额外的未来状态条件即可实现平滑的异步执行。<br>
◆创新三：实现轻量化高效部署，在单块GPU上即可达到30Hz以上的控制频率，并在仿真与真实机器人实验中同时兼顾了任务性能与执行效率。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27371">Embodied Scene Rearrangement Planning</a><p>本文提出具身场景重排规划任务ESRP，要求智能体仅依靠自我中心观测和俯视目标布局，在3D场景中重排家具以匹配目标配置。该任务区别于以往工作，禁止全局状态访问并引入物体间相互遮挡，更贴近真实机器人部署的实际约束。<br>
◆提出了全新的具身场景重排规划任务ESRP，限定智能体只能使用部分自我中心观测与全局目标布局对齐，模拟真实场景中的遮挡与感知限制。<br>
◆构建了大规模基准ESRP-Bench，基于OmniGibson包含超过5400个场景对和8200个物体，定义了三个多层级评估指标。<br>
◆提供了四种基线方法，包括分层任务与运动规划、视觉语言模型方法以及基于模仿学习和强化学习的方法。<br>
◆实验表明现有方法难以高效完成任务，揭示了在长视域规划与场景理解方面仍存在重大挑战，为未来具身智能研究指明了方向。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26947">4DSynth: Controllable Procedural World Synthesis for Dynamic Embodied Simulation</a><p>本文提出4DSynth，一个可控的程序化4D场景合成系统，能够根据自然语言描述、蓝图掩码或单张照片生成可编辑的4D环境，包含显式几何、动画角色、无碰撞轨迹和物理就绪的仿真状态。该系统将多个场景路径统一在几何基础表征上，从而同时支持动画、相机规划、渲染和任务生成。<br>
◆核心创新在于将程序化场景生成与4D动态生成相结合，通过几何对齐的共享表征实现从静态场景到动态仿真的端到端可控制流程，显著降低了人工配置成本。<br>
◆支持多种输入模态（文本、掩码、图像）的灵活接入，并保持输出场景的可编辑性和物理可仿真性。<br>
◆提出4DSynth-Nav导航基准，所有场景均通过该系统程序化生成，且难度维度可独立调节，具备良好的可复现性。<br>
◆实验表明当前视觉语言模型在该基准上表现不佳，验证了基准的挑战性及其对具身智能体研究的实用价值。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26788">Decoupling Planning and Control for Instructable Agents</a><p>本文针对预训练视觉语言模型（VLM）擅长高层规划但难以实现低延迟动作、而世界模型控制器擅长快速控制但缺乏任务引导的问题，提出了Instruct-to-Act系统，将规划与控制解耦。<br>
◆ 核心创新在于将VLM规划器与世界模型控制器相结合，VLM以低频生成稀疏高层文本指令，世界模型控制器以高频自主执行动作。<br>
◆ 训练方法上，通过对控制器策略回放片段重标注合成指令，并联合优化行为克隆、奖励最大化与世界建模目标，使控制器具备语言可指令性。<br>
◆ 支持多智能体场景，VLM规划器通过语言协调，控制器作为执行器。<br>
实验在七个具身环境中验证，该解耦方法在匹配观测与动作空间下稳定优于纯控制器和直接VLM动作生成方案，保留快速控制能力，并允许无需微调地替换不同VLM规划器，在六个任务上与视觉-语言-动作及多智能体强化学习基线相当。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.26105">VBVR-Pro: A Scalable and Verifiable Suite for Native Visual Reasoning</a><p>本文提出了VBVR-Pro，一个面向&quot;原生视觉推理&quot;的闭环测试平台，旨在将视觉生成本身作为推理媒介而非单纯的输入或输出。该工作的核心目标是解决当前视觉推理领域缺乏可扩展训练任务、可靠反馈机制以及跨生成模态受控比较的瓶颈。<br>
◆ 提出任务扩展机制：构建了300个程序化生成的可控视觉推理任务，模型在此训练后能有效迁移至RISE-Video、MME-CoF-Pro、BabyVision等七个外部基准。<br>
◆ 设计可验证奖励评分器：基于确定性、任务特定的规则进行评估，弥补了主流&quot;VLM作为裁判&quot;范式的失效问题，可作为大规模多任务强化学习的稳定奖励信号，显著提升后训练效果。<br>
◆ 开展系统模态机理研究：在30余种图像、视频与交错生成器上做受控对比，发现视频生成在持续时空状态追踪任务上最强，而交错生成是计算高效替代方案，并揭示了视觉原生推理轨迹的存在及其关键作用。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.26053">$R^3$: Training Robots to Reason in Natural Language via Reinforcement Learning</a> · <a href="https://robotic-reasoner.github.io/">代码</a><p>本文研究如何让视觉语言模型(VLM)通过自然语言推理来指导机器人操作策略,针对长时序任务中的进度跟踪、物体关系推理和错误恢复等挑战,提出了R³方法。该方法首先在专家生成的推理轨迹上对VLM进行中训练以初始化推理风格,然后通过基于单步评分标准的强化学习从离线动作数据中进一步优化推理器。<br>
◆ 使用自由形式(free-form)语言推理而非结构化轨迹作为辅助监督,直接将推理输出作为测试时对动作的指导。<br>
◆ 提出&quot;中训练+单步评分RL&quot;的两阶段后训练配方,无需在线交互即可从离线数据中提升推理能力。<br>
◆ 将语言推理定位为测试时计算机制(test-time compute),使模型能在推理阶段动态分配更多算力以引导底层策略。<br>
实验在Language Table和双臂杂货装箱两个仿真基准上验证,R³在未见任务上的探索和泛化能力均显著优于仅依赖指令的模仿学习基线,证明自由形式语言推理可有效作为长时序操作的策略引导信号。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25641">Leveraging Inter-object Affordances for Efficient Planning in Contact-rich Tasks</a><p>本文提出了一种面向接触丰富任务的高效任务与运动规划方法,核心针对传统TAMP方法依赖简化物体模型、忽视物理属性,以及运动规划中次符号推理耗时严重、成功率低的问题。<br>
◆ 提出U-TAMP框架,定义以物体为中心的执行约束抽象,使机器人能够处理具有异构形状、尺寸和材质的物体间接触丰富交互。<br>
◆ 利用视觉语言模型自动生成物体间可供性抽象,刻画抓取、支撑等物理交互约束,丰富规划域以应对可变物理属性。<br>
◆ 在仿真厨房桌面整理场景中验证,相比原始U-TAMP和基于VLM常识的先进规划器,规划成功率显著提升,规划时间缩短一到两个数量级。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25350">Beyond Pairwise Feedback: Listwise Vision-Language Supervision for Preference-Based Reward Learning</a><p>本文提出了一种基于视觉语言模型(VLM)的列表式偏好奖励学习框架,首次将Plackett-Luce(PL)模型与VLM生成的偏好反馈相结合,突破了传统Bradley-Terry(BT)模型仅能进行两两比较的限制。<br>
◆ 核心创新在于利用VLM能够对多个候选结果进行排序的能力,通过列表式排名(K=3,4,5)而非单一的两两对比来训练奖励模型,从而更充分地发挥VLM的语义监督优势。<br>
◆ 实验在Meta-World机器人操控任务上进行验证,结果表明PL奖励模型能够与BT、K-wise BT以及RL-VLM-F等基线方法达到相当甚至更优的性能,其中最佳配置实现了86%的平均最终成功率,并在Drawer Open任务上匹配Oracle基线。<br>
◆ 该方法具有很强的灵活性,可以根据环境和反馈需求调整排名大小K,无需像两两方法那样受限于固定格式。<br>
◆ 整体而言,本文证明了列表式VLM偏好监督是强化学习奖励学习中一种具有竞争力且适应性强的方案。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25308">V-Link: Recovering Lost Visual Representations in Action DiT for Vision-Language-Action Models</a><p>本文针对视觉-语言-动作(VLA)模型中动作专家难以有效利用VLM特征中的3D几何与2D语义信息这一关键缺陷展开研究。作者通过深入分析发现,从视觉-语言特征向动作特征传递的过程中,大量关键视觉表征发生丢失,导致动作生成的感知基础不足,限制了细粒度机器人操作性能。为此,本文提出V-Link框架,显式地在VLM中学习互补的Spatial Query和Semantic Query表示,并通过非对称路径将其注入Action DiT,有效恢复动作生成所需的视觉表征。<br>
◆ 发现并揭示了VLA架构中动作专家对VLM视觉特征(尤其是3D几何与2D语义信息)访问受限的关键问题,即视觉表征在VL到A特征传递中大量丢失。<br>
◆ 提出Spatial Query与Semantic Query的互补查询设计,前者为动作生成提供专门的几何条件,后者对原始VLM图像token进行语义补充,二者分工明确。<br>
◆ 设计非对称注入路径,将两类查询分别以不同方式融入Action DiT,实现视觉表征在动作生成阶段的高效恢复与利用。<br>
◆ 在LIBERO、LIBERO-Plus、RoboTwin 2.0及真实人形机器人任务上均取得显著提升,其中LIBERO-Plus平均成功率提升31.2%,验证了方法的泛化性与实用性。</p></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25299">PointRL: Learning Point-Level Vision-Language Grounding from Verifiable Annotation Evidence</a><p>PointRL针对视觉语言模型在点级定位任务中面临的监督空间非唯一性和多实例约束难题，提出了一种基于可验证强化学习的训练框架。该方法将现有的边界框、掩码和实例标签等异构标注转换为点级指令，同时保留这些标注作为隐藏验证证据，通过确定性检查器对预测进行评分。<br>
◆ 提出可验证强化学习框架，将异构标注（边界框、掩码、实例标签）统一转化为点级指令，并以原始标注作为提示外部的隐藏验证证据。<br>
◆ 设计多维度奖励机制，综合评估可解析性、点有效性、实例覆盖度、基数一致性以及冗余或缺失预测。<br>
在PointArena基准上，Qwen3.5-4B模型的总体准确率从56.11%提升至65.58%，并在RoboSpatial、BLINK和Ref-Adv等外部基准上也取得稳定提升，验证了可验证点级反馈对空间定位任务的泛化能力。该工作为GUI交互、机器人操控等场景下VLMs的精确点级定位提供了一种无需新标注即可利用现有异构证据的有效训练范式。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.24563">X-MULTI: VLM-based Imaging Factor Disentanglement for Factor-Aware Image Synthesis</a><p>本文针对文本到图像生成中的成像因子解耦问题,识别并解决了现有方法MULTI存在的两个关键缺陷。在因子解耦合成方面,MULTI仅基于像素级重建目标对已观察的因子组合进行监督,缺乏对训练中合成的未见因子组合的直接学习信号,因此无法实现组合泛化。在评测指标方面,现有FAA指标存在严重的跨因子相关性泄露问题,无法准确反映真实的解耦质量。<br>
◆ 提出X-MULTI框架,利用预训练的视觉语言模型(VLM)对训练中合成的全新因子组合进行语义级监督,使模型能够学习未见组合的因子对齐关系,从而提升组合泛化能力。<br>
◆ 提出改进的评测指标I-FAA,采用因子专属的数据增强策略打破跨因子相关性,有效减少评估中的相关性泄露,为因子解耦质量提供更严格可靠的衡量标准。<br>
实验表明,X-MULTI在新颖因子组合上的因子对齐效果优于MULTI,同时I-FAA相比原始FAA能够更真实地反映模型的解耦能力。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.24094">SIREN-Bench: Behavior-Driven Generation and Evaluation of Emergency-Vehicle Interactions</a><p>该论文提出SIREN平台，一个面向应急车辆与民用车辆交互的行为驱动型SUMO与CARLA协同仿真系统。<br>
◆ 创新性地融合SUMO的网络级交通演化能力与CARLA的连续车辆控制及同步车载感知功能，根据激活行为灵活分配两者控制权。<br>
◆ 构建SIREN-Bench-v1基准，包含7个参数化交互模板，覆盖L1-L3三级紧急程度与三类行为族，并提供同步传感器观测与仿真器原生标注。<br>
◆ 通过3D目标检测、轨迹预测与视觉语言风险理解三项任务，系统评估了9种轨迹预测器、4种激光雷达检测器及5个视觉语言模型。<br>
研究揭示了显著的行为相关失效模式：清道交互对检测最难、特权交叉口通行对预测最具挑战，且无学习预测器平均优于恒速基线；视觉语言模型在近撞与碰撞事件中表现明显下降，验证了以行为为中心进行基准测试的研究价值。</p></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.24043">ConsensusTAS: Self-Supervised Temporal Action Segmentation for Long-Horizon Construction Videos</a><p>本文针对建筑场景中长时间视频的细粒度动作分割问题，提出了一种名为ConsensusTAS的无标签自监督学习方法。与以往仅对工人活动进行粗粒度分类（如攀爬、举重、行走）的研究不同，该工作首次实现了对长时建筑视频中精细动作过渡的识别。<br>
◆ 提出利用候选分割之间的内部一致性（consensus）作为自监督信号，无需任何人工标注即可完成长视频的动作分段。<br>
◆ 在GTEA、Breakfast和Assembly101三个公开数据集上均超越现有最优方法，F1@10分别达到73.08、64.33，Assembly101静态相机视频F1@50达到33.50。<br>
◆ 首次在真实建筑视频上验证，可成功识别砌砖复合任务中的子动作，包括铺砂浆、放砖、按压和对齐等。<br>
◆ 方法仅需CPU即可运行，摆脱了对算力密集型大视觉语言模型的依赖，更适合移动机器人平台和视频监控的实际部署。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23869">Gen2Physics: Grounding Generated 3D Meshes in Physics via Multi-View Material Decomposition</a><p>Gen2Physics提出了一种统一且自动化的框架,直接将生成式3D网格转换为可用于物理仿真的资产。该方法针对现有技术只能生成视觉逼真但缺乏物理属性的网格这一问题,实现了从表面网格到仿真就绪资产的端到端转换。实验表明,该方法在ABO-500和PartNet-Material基准上将材料分割精度从15.6 mIoU提升至48.3 mIoU,同时保持与体素方法相当的密度估计精度,并且是唯一能够输出水密性按材料划分的子网格的方案。<br>
◆直接在网格表示上操作,而非体素表示,从而与标准物理引擎兼容,输出立即可用的仿真资产。<br>
◆集成微调的Vision Transformer进行密集材料分割,并结合2D到3D一致性投影,确保多视图标注的可靠融合。<br>
◆利用视觉语言模型进行上下文推理,自动分配物理属性并推断内部几何结构(实心或空心),实现物理可信的动态仿真。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23478">Act with Intent: Distilling Behavior Intent for Vision-Language-Action Models</a><p>本文针对视觉-语言-动作模型中动作解码器仅依赖行为克隆训练、缺乏对行为语义目标显式建模的问题,提出了意图蒸馏方法INDI。在训练时,冻结的教师VLM结合当前观测、指令、粗粒度动作摘要与执行视频对示范片段进行解读;部署时,VLA在解码器中间层恢复得到多模态意图表示,并将其与行为展开方式及达成效果的特征联合组织动作预测。在SimplerEnv-Bridge上将GR00T-N1.7从64.3%提升至84.7%,在RoboCasa Kitchen上从64.1%提升至70.3%,在π0.5上同样取得一致提升,真实任务中平均成功率从62.0%提升至68.7%,长时任务增益最高达12个百分点。<br>
◆ 提出INDI方法,将行为层面的意图而非具体执行结果显式蒸馏到动作解码器中,弥补了行为克隆仅监督动作而不监督目标语义的不足。<br>
◆ 设计中间层意图恢复机制,使VLA在标准输入下即可在解码器中间层重建由教师VLM提炼的多模态意图潜变量,无需额外推理开销。<br>
◆ 将意图潜变量与行为展开方式、达成效果的表示联合组织动作预测,使解码器能够以目标依赖的方式规划后续动作。<br>
◆ 通过分析验证恢复的潜变量确实被解码器所使用,能编码行为目标与执行进度,具备可解释性与因果有效性。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23354">OptiSight: Bridging Semantic Reasoning and Geometric Control for Embodied Navigation</a> · <a href="https://github.com/avanalperen/OptiSight-Python-Multimodal-CoT-for-Visual-Reasoning">代码</a><p>OptiSight提出了一种混合框架,将视觉语言模型的语义推理能力与确定性视觉伺服控制相结合,用于解决室内自主导航中语义理解与几何控制脱节的问题。该系统采用有限状态链式思维架构,仅在关键决策点调用VLM,从而显著降低了计算开销,连续导航则由几何控制模块完成。<br>
◆基于Grounded-SAM实现开放词汇目标定位,无需依赖密集建图即可将视觉观测通过相机投影几何直接转换为导航指令。<br>
◆创新性地将VLM语义推理与视觉伺服几何控制解耦,采用有限状态链式思维在关键节点调度VLM,兼顾推理深度与实时性能。<br>
◆在仅8GB显存预算下实现零样本导航,在AI Habitat中验证了对障碍物规避和语义模糊等复杂场景的可靠性。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22896">SuperMap: A Spatio-Temporal SLAM System for Visual-Language Navigation</a><p>SuperMap是一个面向语言引导导航的4D时空建图框架，融合了高频几何SLAM与异步开放词汇感知，专门解决开放词汇感知中身份漂移和语义过时的问题。<br>
◆其核心创新是提出了一致性驱动的建图引擎，结合3D感知的实例关联与重激活机制，并配合原则化的存在性与标签置信度更新策略。<br>
◆该引擎能够在遮挡和场景动态变化条件下维持稳定的物体身份，自动剪裁过时地图内容并重新激活历史对象。<br>
◆SuperMap还生成可查询的4D场景图表示，天然兼容视觉语言模型，支持关于物体语义和关系的组合式查询。<br>
◆论文在包含物体出现、消失与重定位的动态场景基准及真实机器人上进行了系统验证，并开源了完整代码和部署方案。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22869">UniMem: Unifying Multimodal Memory and Control for Vision-Language-Action Models</a> · <a href="https://losterberg3.github.io/unimem-vla/">代码</a><p>虽然视觉-语言-动作(VLA)模型在长时任务上表现优异,但在需要记忆的非马尔可夫任务中仍存在困难,现有方法依赖额外视觉语言模型管理长期记忆,造成记忆瓶颈和训练流程割裂。本文提出UniMem框架,将高层多模态记忆与底层控制统一在单一骨干网络中,避免了多模型协作的复杂性。<br>
◆该框架引入事件分类器,智能判断何时更新记忆,避免固定间隔采样带来的性能退化。<br>
◆采用关键帧编码器构建稠密空间记忆,为策略提供丰富的历史场景描述信息。<br>
◆通过关键帧缓存技术,在策略推演时最小化计算开销,提升推理效率。<br>
实验表明,UniMem在五个仿真和四个硬件任务上分别以93.4%对比68.2%、80.0%对比43.5%显著超越基线方法,同时具备更快推理速度和更简洁的训练流程,便于实际部署应用。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.20735">ForeTime-VLA: Causal Future-Token Distillation from a World Action Model for Conveyor-Belt Manipulation</a><p>该论文针对传送带上运动物体操作难题，提出ForeTime-VLA方法，从冻结的世界动作模型（WAM）中蒸馏未来感知表征，使策略在推理时仍保持因果性，无需部署昂贵的视频级教师模型。<br>
◆提出因果未来token蒸馏框架，将当前与未来视频潜变量压缩为64维白化目标，由八帧历史编码器在线预测，避免部署时显式想象未来帧。<br>
◆设计四类未来token加一个相位token的条件注入机制，分别调节VLM前缀和动作专家，使模型同时获得未来轨迹与操作相位/过渡时间信息。<br>
◆融合余弦相似度、关系几何、相位、过渡时间及动作等价性等多目标训练，强化未来表征与动作决策的对齐。<br>
◆在去重传送带数据集上，测试MAE与L2误差分别降低2.63%和3.02%，延迟仅增加约2.5%。<br>
◆真实机器人实验中，静止与慢速抓取成功率分别达81.1%和58.9%，较最优基线提升12.2与22.2个百分点，三种带速下总体完成44/90次抓取，验证了因果未来token蒸馏对动态操作的有效性。</p></td></tr>
<tr><td>2026.08.23</td><td><a href="https://arxiv.org/pdf/2608.22637">OmniCAD: A Large-Scale Benchmark for 3D Spatial Reasoning in Robotics Assemblies</a><p>本文提出了OmniCAD,一个面向工业装配场景的大规模3D空间推理基准,旨在系统评估视觉语言模型在复杂机械装配任务中的能力。<br>
该基准包含25,000个机械装配模型,平均每个装配体由12个零件组成,涵盖21种配合关系,涉及机器人机构、汽车、航空航天和农业机械等多种工业系统,并提供人工校验的真值3D模型及20个视角的渲染图像。<br>
OmniCAD从三个维度评估模型能力:零件级空间推理要求预测部件位置和姿态;零件间关系推理要求识别配合关系和装配约束;工具增强智能体推理则要求模型迭代选择视角、检查视觉证据并优化预测结果。<br>
实验表明,当前视觉语言模型在工业装配推理中表现不佳,常出现位姿不准、配合关系无效、零件相互穿透等问题,且性能随装配复杂度增加而显著下降。<br>
◆构建了首个大规模工业装配3D空间推理基准,涵盖多样化机械系统与丰富配合关系类型<br>
◆提出了三维评估框架,系统性覆盖零件定位、配合关系识别与工具增强迭代推理三个层次<br>
◆开源了基准数据、评估代码及工具接口,为物理有效的可扩展3D装配推理研究提供基础设施<br>
◆揭示了现有视觉语言模型在工业装配场景中的具体缺陷,为未来模型改进指明了方向...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.23</td><td><a href="https://arxiv.org/pdf/2608.22449">EMPIRE: Explicit Manipulation Planning as a Learnable Intermediate Representation for Egocentric Hand-Motion Forecasting</a> · <a href="https://github.com/wangwen-banban/EMPIRE">代码</a><p>本文研究从自我中心视角预测灵巧双手动作的任务。现有基于VLM的方法直接将观测映射到未来动作,忽略了手物交互的潜在操作过程,且端到端优化会使动作生成梯度干扰预学习的操作表征。EMPIRE提出两阶段框架,将显式操作规划作为可学习的中间表征。第一阶段从多模态上下文中学习手物交互进程的操作规划,第二阶段的动作生成器以冻结的规划表征为条件合成未来双手动作。论文还构建了EMPIRE-651K数据集,包含65万余训练窗口,覆盖111个任务,每个样本配有显式的每手操作规划。实验表明该方法在MPJPE和手指相对误差上均达到当前最优。<br>
◆ 提出将显式操作规划作为可学习中间表征,显式建模手物交互进程<br>
◆ 设计两阶段解耦训练框架,冻结规划器表征以避免动作生成梯度干扰<br>
◆ 构建大规模EMPIRE-651K数据集,提供细粒度每手操作规划标注...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2608.22035">Ludi${}_{\scriptscriptstyle 0.1}$: An Agentic System for Socially Intelligent Robots</a><p>Ludi 0.1 是一个面向社交智能机器人的代理式系统，旨在实现流畅的人机协作而非仅仅执行孤立命令。该系统的核心是一个经过微调的视觉语言模型，专门基于多轮交互轨迹进行训练，涵盖模糊请求、澄清、纠正、中断、社交与任务混合对话以及多步任务等复杂场景。系统通过一个定制化的框架管理模型与工具的交互循环，并配合专门的导航和操控策略来执行物理技能。Ludi 0.1 不仅展示了当前实现自然人机协作的可行路径，还生成了高质量的多模态交互轨迹数据，为未来开发更深度集成的机器人与人交互基础模型提供了资源。<br>
◆ 构建了集成交互式语音、多模态推理、记忆、导航和操控的代理式机器人系统框架<br>
◆ 提出基于多样化多轮交互轨迹微调视觉语言模型的方法，覆盖模糊性、纠正、中断等真实交互场景<br>
◆ 设计了专用框架来管理模型与工具的交互循环，实现高层决策与底层技能策略的协同<br>
◆ 通过生成多模态交互轨迹数据，为未来人机交互基础模型的训练提供可扩展的数据资源...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2608.21928">GuardianBench: A Same-Scene Instruction-Contrastive Benchmark for Latent Contextual Risk in Embodied AI</a><p>本文针对具身AI中指令与场景组合才显现的&quot;潜在上下文风险&quot;展开研究,指出当前安全评估多关注视觉场景变化或执行过程动态,却忽略了固定场景下仅改变指令所带来的风险。<br>
◆提出GuardianBench基准,基于国际安全标准构建3024条指令-场景样本,采用同场景Safe/Unsafe对比配对设计,系统隔离潜在上下文风险。<br>
◆发现主流视觉语言模型存在&quot;指令不敏感判决&quot;缺陷,在同一场景下对安全与不安全指令均倾向于批准,平均配对准确率仅24.1%。<br>
◆通过系统化推理审计定位主导失败原因,揭示模型无法有效绑定区分安全与不安全组合的关键指令线索。<br>
◆提出VLOS(判决对数几率监督)轻量级后训练方法,在开源模型上显著提升安全推理性能,为基于判决的校准提供了可行路径。<br>
该工作从任务形式化、对抗式基准构建、配对与推理级失败诊断到判决校准,形成了完整的潜在风险评估与改进框架。</p></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21355">ViTacPhys: Physical Property-Aware Grasping from Human Visual-Tactile Demonstrations</a><p>ViTacPhys提出了一种视觉-触觉融合框架，能够从人类操作演示中估计物体的质量、摩擦系数类别和连续刚度等物理属性，使抓取策略能够显式地利用这些属性进行自适应控制。该系统结合时序视觉-触觉建模、跨注意力多模态融合以及视觉语言模型提供的语义先验，在60个刚体和可形变物体数据上训练，对已见物体和类别内未见物体均取得了较高的分类与回归精度。研究还通过有限机器人遥操作数据、机器人风格视频增强及动作匹配的人类演示，实现了从人类域到机器人域的有效迁移，并将其作为在线模块部署到自适应抓取任务中。<br>
核心创新点如下：<br>
◆ 首次构建从人类视觉-触觉演示中显式估计物体质量、摩擦系数与刚度等物理属性的端到端框架<br>
◆ 融合时序建模、跨注意力多模态融合与视觉语言模型语义先验，提升物理属性估计的泛化能力<br>
◆ 提出人类域到机器人域的迁移方法，结合有限遥操作数据、视频增强与动作对齐的人类演示<br>
◆ 将物理属性估计作为在线模块集成到抓取策略中，在分布内外物体上分别取得95.0%和83.4%的成功率，输出力曲线比ACT更贴近人类遥操作。</p></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21247">Just Noticeable Difference Modeling for Token Compression in Vision-Language-Action Models</a><p>本文针对视觉-语言-动作模型中token压缩问题,指出传统基于冗余度、注意力分数等间接线索的压缩方法未能直接衡量压缩对下游动作预测的容忍度。作者将经典的&quot;刚可察觉差异&quot;(JND)概念从人类视觉系统延伸到机器响应,进一步推广到具身感知领域,提出了Action-JND,通过视觉-语言-动作策略在闭环控制中由语言条件化的动作响应来定义可察觉性,只有当token变化引起的动作偏差在容忍范围内时,该压缩才被允许。<br>
◆ 提出Action-JND概念,将JND建模从人类视觉和机器响应拓展到具身感知中,直接以闭环动作偏差作为可压缩性度量,克服了传统间接线索与动作安全之间的语义鸿沟。<br>
◆ 设计了一个轻量级的逐token深度视觉特征空间JND估计器,可预测保持策略响应不变的最大可容忍扰动,生成即插即用的action-tolerance分数。<br>
◆ 将Action-JND应用于VLA的两种典型压缩范式,包括陈旧KV缓存复用和token剪枝,优先压缩动作容忍度高的token。<br>
◆ 在LIBERO基准上基于OpenVLA和OpenVLA-OFT的实验表明,Action-JND在激进压缩比下显著提升了压缩的可靠性,验证了动作感知准则的有效性。</p></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21032">Roadside-Cooperative Autonomous Driving: From Data Platform to Vision-Language End-to-End Reasoning</a><p>本文针对车路协同自动驾驶中V2X基准缺乏闭环评估和语言监督的问题，提出了完整的技术框架。核心贡献包括构建了V2XBench仿真平台，支持车端-路端同步感知与闭环评估，并发布了Chat-V2XBench渐进式VQA数据集，为视觉语言模型提供协同推理监督。<br>
◆ 提出V2XBench仿真平台与Chat-V2XBench数据集，填补了V2X领域在闭环评估和语言监督方面的空白，为VLM驱动的协同驾驶研究提供基础设施。<br>
◆ 提出AURORA端到端协同驾驶框架，采用双视角感知架构，通过跨视角查询对齐与融合(CQAF)模块缓解车端与路端的空间和语义差异，实现统一表征。<br>
◆ 将LoRA适配的视觉语言模型与生成式轨迹规划相结合，桥接语义推理与运动规划，在V2XBench上取得路线完成率98.21%、驾驶评分76.02的领先性能。<br>
◆ 整体工作开创了V2X与VLM融合的可扩展范式，在重遮挡场景下展现优势且仅需低通信带宽，为下一代协同自动驾驶奠定基础。</p></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.17633">OVIP-SG: Open-Vocabulary Instance-Preserving Scene Graphs for Mapping and Retrieval of Small, Fine-Grained Objects</a> · <a href="https://github.com/Agibot-Spatial-Intelligence/OVIP-SG">代码</a><p>OVIP-SG是一个面向开放词汇场景理解的统一框架,重点解决现有方法在3D场景图中对小型细粒度物体的合并与碎片化问题,以及无法判断目标是否存在的难题。<br>
◆利用VLM枚举场景特定类别,实现鲁棒的开放世界检测。<br>
◆采用对称3D IoU关联和面积加权特征融合策略,保持小型独立实例的完整性。<br>
◆基于VLM推断对象功能,将场景划分为紧凑的功能搜索区域以缩小检索范围。<br>
◆设计四阶段级联检索管线,通过体素投票和探索覆盖率判断目标是否存在。<br>
在Replica数据集统一评测协议下,OVIP-SG较ConceptGraphs在mAcc上提升6.31点、F-mIoU提升5.15点,类无关原生实例PQ达0.398,搜索区域仅占室内面积的21.8%,物体存在分类平衡准确率0.773,真实机器人实验亦验证了其实用性。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.20084">Evidence-Gated Task and Motion Planning with Vision-Language Models</a><p>这篇论文针对机器人在部分可观测环境下执行长时域操作任务时面临的挑战,研究了视觉语言模型与任务运动规划结合时可能产生缺乏观测支持的子目标,从而导致执行失败的问题。论文提出了一种名为证据获取与可行性门控(EAFG)的框架,通过VLM生成探索性子目标并结合TAMP执行来获取视觉证据,再通过可行性门控决定是继续任务规划、获取更多证据还是停止。实验在烹饪场景中验证了该方法的有效性,在对象使用模糊的情况下能够发现任务相关对象,提高食谱完成度;在所需对象缺失时能够做出合理的停止决策,减少无效的重复操作尝试。<br>
◆提出EAFG框架,将视觉证据获取与可行性门控机制融入VLM与TAMP的结合,解决了部分可观测环境下子目标缺乏观测支持的问题。<br>
◆设计VLM生成探索性子目标的方法,利用TAMP执行主动获取视觉证据,使机器人能够在规划前主动发现任务相关对象。<br>
◆引入可行性门控机制,使系统能够智能地选择继续规划、继续探索或停止执行,有效避免对缺失对象的重复无效操作。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19891">EXIMO: VLM Guided Exploration of VLA Policies</a><p>本文针对VLA策略在新任务上在线微调的难题，提出了一种名为EXIMO的三阶段高效微调算法。该方法将昂贵的远程操作数据收集与样本低效的强化学习相结合，通过探索、模仿和优化三个阶段实现新任务的高效学习。在探索阶段，利用VLM作为规划器将长时序复杂任务分解为子任务，并与VLA协同收集编排数据集；在模仿阶段，使用该数据集对VLA进行监督微调；在优化阶段，通过残差离策略强化学习进一步提升策略性能。实验表明，EXIMO在样本效率和最终性能上均显著优于现有方法，并通过消融实验验证了三个阶段各自的必要性。<br>
核心创新点如下：<br>
◆ 提出探索-模仿-优化三阶段框架，将VLM规划、VLA模仿学习和残差强化学习有机结合，避免了纯粹远程操作的高成本和纯强化学习的低样本效率问题。<br>
◆ 利用VLM作为高层规划器，自动将长时序任务分解为短时序子任务，由VLA执行，从而实现&quot;编排式&quot;数据收集。<br>
◆ 引入残差离策略强化学习对微调后的VLA策略进行进一步优化，提升策略在复杂任务上的最终表现。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19729">SafeBranch: Branch-Pair Safety Alignment for Embodied Agents</a><p>SafeBranch针对基于视觉语言模型的具身智能体在执行任务时违反安全约束的问题，提出了一种无需评论家参与的安全对齐方法。该方法的核心洞见在于，模仿安全轨迹无法解释安全原因，而任意对比安全与不安全轨迹会将安全信号与其他差异混杂，因此应让两个分支仅在引发违规的关键步骤上不同。SafeBranch通过环境回滚机制将智能体自身的不安全轨迹回退到安全关键步骤，向智能体查询一个安全替代动作，并将原动作与替代动作配对构造分支对进行训练。<br>
◆基于智能体自身不安全轨迹构建分支对，两个分支仅在引发违规的安全关键步骤上存在差异，确保安全信号的纯净性。<br>
◆利用环境回滚机制精确定位安全关键步骤，避免了对整条轨迹进行标注的低效方式。<br>
◆训练后无需在部署时引入评论家或额外推理开销，智能体即可直接输出安全动作。<br>
◆在IS-Bench、SafetyALFRED及未见任务和物体的分布外场景中均保持可靠性，在未见物体变体上将安全成功率提升约十倍，同时不牺牲任务完成率。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19661">World-Model-Grounded LLM Planning for AUV and ASV Navigation Near Offshore Wind Farms</a><p>本文针对LLM缺乏物理感知的问题，提出一种基于神经世界模型增强的LLM规划框架，由语言模型决定任务动作，由世界模型判断执行时长与碰撞风险。<br>
◆ 提出物理约束的神经世界模型、三阶段梯度轨迹优化器与带信任域保护的MPC闭环重规划器，使规划结果贴合平台动力学。<br>
◆ 在海上风电场附近的6自由度AUV和3自由度ASV两类平台上验证，5项基准任务均零碰撞到达目标。<br>
◆ 经残差微调，世界模型rollout的RMSE分别降低60%(AUV)与69%(ASV)，GazeboSim目标距离误差较无世界模型基线减少70%–93%。<br>
◆ 为ASV设计VLM辅助的语义建图流水线，从卫星图像、海图与气象API中提取障碍物，可航行精度达96%，可替代人工指定几何。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19613">What Matters for Latent Actions in Robot Learning</a><p>本文针对机器人学习中的潜在动作模型(LAM)研究高度碎片化、难以识别真正决定下游性能关键因素这一问题，进行了首个全面系统的实证研究。作者将代表性LAM方法统一在同一自编码框架下，系统探究了涵盖潜在动作建模范式、学习目标与正则化方法、潜在动作整合策略三个维度的41种设计选择，并考察了4种评估潜在动作质量的代理指标。<br>
◆ 首次在统一自编码框架下对潜在动作学习开展大规模系统实证，涵盖41种设计选择的横向对比分析<br>
◆ 提出并验证4种潜在动作质量代理指标，系统评估其预测下游机器人操控性能的可靠性<br>
◆ 揭示关键发现：使用潜在动作对视觉语言模型(VLM)骨干网络进行微调，能为下游策略学习提供更优的初始化<br>
实验在三个广泛使用的基准及真实机器人操控任务上得到充分验证。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19589">OrthoSkillVLA: Continual Skill Learning via Gradient-Informed Skill Subspace Adaptation</a><p>针对预训练视觉-语言-动作模型在持续学习新技能时面临的灾难性遗忘问题，本文提出OrthoSkillVLA框架。作者深入分析了VLA内部组件的功能异质性，发现VLM维护广泛语义表示而易容量耗尽，ActionHead将语义精炼为局部速度模式而对扰动敏感，最终速度解码器则存在冻结造成表达瓶颈、更新又会覆盖旧速度映射的两难困境。<br>
◆ 对VLM和ActionHead分别施加由梯度信息引导的子空间约束，既保留可复用语义容量又保护局部化速度模式。<br>
◆ 为输出速度解码器设计轻量级特征感知MoE模块，为每个技能分配紧凑专家并通过免训练路由器按特征空间亲和度动态选择。<br>
◆ 整个框架无需演示回放，参数高效，在仿真与真实机器人实验中均更好地保留旧技能并习得新技能。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.17584">HODAgent: Towards On-Demand, Responsive Humanoids for Physical World Human Interaction</a><p>本文提出HODAgent，一种面向服务场景人形机器人的System-2具身智能体，重点解决情境意图理解、响应式执行、任务修订和结果验证等核心问题。该系统采用半双工架构，整合环境交互器、规划器、执行器和分层记忆模块，能够在服务过程中保持交互、规划和任务状态的一致性，从而支持运动中接收新请求、保留任务进度、动态修订动作，并基于执行结果进行任务收尾判定。<br>
◆ 设计了半双工System-2架构，通过Env-Interactor、Planner、Executor和分层Memory的协同，实现在执行过程中持续响应新请求、保留与修订任务状态，并依据执行结果进行任务闭合判定。<br>
◆ 提出统一的仿真-真机共享接口，将平台底层控制细节隔离，使同一套策略可在Unitree G1等真实人形机器人上直接迁移部署。<br>
◆ 在164个交互式仿真案例上取得84.8%和91.5%的联合成功率，较基线分别提升9.8和18.9个点，并在多个具身基准测试中提升0.7至9.0个点，真机实验在原子、组合和完整任务上分别达到92%、72%和63.3%的通过率。</p></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.17453">EATR-Stereo: Embodiment-Aware Token Routing of Paired Stereo Evidence for Humanoid Vision-Language-Action Control</a><p>该论文针对人形机器人长时序视觉-语言-动作控制任务,提出EATR-Stereo框架,旨在解决头戴式立体相机中辅助视图信息利用不充分、与本体感知脱节的问题。系统保留主视图原生token通路,通过对同步辅助视图token序列进行查询,构建与主视图对齐的跨视图辅助token(CVATs),避免破坏预训练VLA的视觉表征。<br>
◆ 创新点1:提出主视图对齐的跨视图辅助token机制(CVATs),通过查询辅助视图序列生成与主视图对齐的辅助token,在保留预训练主视觉通路的同时引入立体互补信息。<br>
◆ 创新点2:设计本体感知分段编码器,将机器人构型历史按身体部位分段编码,并以token级别条件化辅助信息的使用,实现对辅助特征的动态选择性路由。<br>
◆ 创新点3:冻结预训练视觉-语言模型,仅通过路由的辅助流增强语言与主视觉上下文,保证与既有VLA表征的兼容性。<br>
在33自由度物理人形机器人、37维本体状态、9组配置的搜索-接近-抓取-放置-返回任务中,完整任务成功率60.0%、抓取100.0%、阶段80.0%;严重单侧遮挡下恢复率达80%,显著优于无本体路由的CVAT基线30%,验证了选择性立体证据路由对空间定位与长时序可靠控制的有效性。</p></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18671">Vision-Language Models for Egocentric Video: From Hand-Object Interaction to Embodied AI</a><p>本文是第一篇系统综述以自我中心视频理解中视觉-语言模型（VLM）应用的论文，从传统识别架构到多模态基础模型及具身系统梳理了技术演进脉络。文章围绕任务、数据集、手物交互理解、时序推理、帧与片段选择、多模态表征学习、提示工程、语义对齐和模型适配等多个维度组织文献，特别关注图模型与物体中心推理在建模手-物-动作-场景关系中的作用。<br>
◆首次系统性地将VLM在自我中心视频理解中的研究划分为从识别到具身决策的完整演进路径，填补了该领域综述空白。<br>
◆重点关注图结构与物体中心推理机制在建模长时序手物交互关系中的关键作用。<br>
◆明确指出现有模型在识别可见物体方面表现良好，但在动态交互、动作演化与用户意图理解上仍存在显著不足。<br>
◆提出时序基础推理、交互感知监督、长视频高效处理、多模态融合、图增强表征、跨域泛化、隐私保护与可信评估八大未来优先方向。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17512">Embodied-Navigator: Point, Think, Memorize, and Align for Efficient Navigation</a><p>TAMP-Nav是一个面向高效具身导航的统一框架，针对现有VLM导航方法中动作空间与二维预训练先验不匹配、推理调度僵化、记忆管理低效等问题提出了系统性解决方案。论文在R2R-CE数据集上取得了66.2%的成功率，达到了当前最优水平，且仅需9万条训练轨迹即可实现高效学习，展现出优秀的运行效率和样本效率。<br>
◆ 提出像素到三维的动作表征(Point)，将导航任务重新建模为二维视觉提示，VLM只需选择二维像素点，再投影到三维坐标交由底层SLAM控制器执行，使具身执行与VLM固有的二维视觉能力自然对齐。<br>
◆ 设计选择性推理与锚点轨迹记忆机制(Think and Memorize)，动态触发思维链推理，仅在关键节点保留高保真记忆，将冗余轨迹压缩为轻量的时空指示符，在保留关键历史信息的同时增强时空感知。<br>
◆ 构建两级对齐范式(Align)，通过群体相对策略优化将全局结果奖励与细粒度过程奖励叠加，实现密集监督，使智能体的认知规划与物理环境反馈紧密耦合，赋予模型自适应推理能力。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17423">Prism-GRPO: Faster VLA Policy Optimization via Splitting Same-outcome Groups</a><p>本文提出Prism-GRPO方法，针对GRPO在视觉-语言-动作策略强化学习中的采样效率瓶颈进行改进。传统GRPO在二元成功奖励下，早期训练中大量同结果组因优势为零而被动态采样丢弃，造成昂贵的机器人rollout预算浪费。Prism-GRPO在二元结果奖励基础上加入加权轨迹级执行质量分，将同结果组拆分为质量谱系以恢复训练信号，同时保证所有成功仍优于所有失败。<br>
◆提出Prism-GRPO框架，融合二元结果奖励与轨迹级执行质量评分，无需任务特定的过程奖励即可恢复同结果组的训练信号。<br>
◆证明该方法不增加组被丢弃概率，并推导出使组合更新仍为任务成功局部上升方向的梯度对齐条件。<br>
◆质量分可来自仿真器接触、执行动作或视觉观察，兼容接触、平滑度、VLM等多种信号来源。<br>
◆在四个RoboTwin任务中以更少rollout达到目标成功率，最多减少56%开销，并抑制奖励欺骗行为，成功迁移到真实机器人。</p></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.16794">Neurosymbolic Embodied Agents</a><p>本文提出一种神经符号具身智能体，将长视野家务任务分解为任务导向的视觉探索和受限符号规划两个阶段。视觉语言模型通过探索从自我中心观察中获取符号化的目标相关谓词与实例绑定，PDDL转移模型约束解码使动作在环境动力学下可执行，再以蒙特卡洛树搜索结合领域无关启发式评估可执行延续。在VirtualHome和ALFWorld上，4B至27B开源模型均超过90%成功率，且失败可自动归因于状态获取阶段。<br>
◆将感知与规划解耦为两阶段，无需专门训练即可定位失败于状态获取而非计划生成。<br>
◆通过PDDL转移模型约束解码，从结构上保证计划的可执行性，解决语言模型输出违反环境动力学的问题。<br>
◆揭示约束解码与树搜索的互补性：单独使用解决率不足三分之一，组合则超过95%，证明二者不可互换。<br>
◆以小模型显著超越27B直接视觉策略，且生成token和所需图像数远少于扩展思考或直接交互方法。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.17146">PDDL-ART: Autonomous Symbolic Abstraction From Demonstration For Long-Horizon Robotic Manipulation Using Vision-Language Models</a><p>PDDL-ART提出了一种基于视觉语言模型(VLM)的框架，仅需单个专家演示、自然语言任务描述和高层动作库，即可自主生成任务特定的PDDL域与问题描述，无需领域模板、动作签名或微调。系统通过多阶段纠错流水线(涵盖语法、语义和执行三个层面)确保生成描述既语法正确又语义对齐。核心创新在于符号谓词落地机制，利用VLM的工具调用能力引入几何与时间推理，使模型能够评估从图像中无法直接判断的关系谓词，并由模型自主决定何时调用工具及如何解读结果。<br>
◆提出无需领域知识或微调的VLM驱动的PDDL自动生成框架，仅从单一专家演示即可构建长时域任务规划。<br>
◆设计语法-语义-执行三级纠错流水线,确保生成描述在多层面与演示任务保持一致。<br>
◆创新性地将VLM工具调用与符号谓词落地结合,引入几何和时间推理处理视觉无法直接判别的关系谓词。<br>
◆VLM自主决定工具调用时机与结果解读,实现真正自适应的规划抽象。<br>
在引擎维护和家庭场景的复杂长时域任务中,PDDL-ART平均成功率达93.3%,显著优于78.3%的基线VLM规划器。</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.17129">PROBE: Manipulation-Grounded Visual Question Answering with VLM Agents</a><p>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16978">VLCP: Vision Language Control Policy Closed-Loop Code Replanning for Robot Manipulation</a><p>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16806">When State Becomes an Attack Surface: State-Semantic Injection in LLM-Driven Embodied Agents</a><p>本文针对基于大语言模型的具身智能体，提出了一种名为&quot;状态语义注入&quot;(State-Semantic Injection)的新型攻击范式。研究指出，具身智能体在任务规划中严重依赖从环境感知中提取的内部状态信息，这些信息构成了一个被长期忽视的攻击面，攻击者可借此劫持智能体的决策过程。<br>
◆核心创新在于将攻击视角从传统的用户提示转移到智能体的环境状态语义，首次将&quot;状态&quot;明确定义为LLM具身智能体的攻击面，突破了已有研究以用户输入为主的安全假设。<br>
◆提出了系统化的状态语义注入攻击框架，通过篡改场景描述、物体属性和空间关系等状态信息，污染智能体对环境的内部表征，进而劫持其任务推理与行为决策链路。<br>
◆在多种LLM驱动的具身智能体基准上进行了实验验证，证明了该攻击在任务劫持、行为误导等方面的有效性与广泛适用性。<br>
◆该工作揭示了从纯文本生成到物理执行链路过渡中的新型安全风险，为具身智能安全研究开辟了重要方向。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15605">AlloEgo-VLM: Disambiguating Allocentric and Egocentric Reference Frames in Vision-Language Models</a><p>本文针对视觉语言模型在空间语义理解中面临的参考框架歧义问题展开研究，指出自然语言描述空间关系时常常省略显式的参考框架（自我中心或他人中心），导致现有VLM产生不一致甚至错误的响应。作者构建了一个名为AlloEgo-View的新数据集，包含图像、查询和视角特定答案的三元组，采用结构化空间表示方法，标注了场景描述、参考对象与目标对象、它们的朝向、参考框架及视角类型。基于该数据集，作者提出了AlloEgo-VLM框架，通过监督微调可轻松集成到现有VLM中，实现对参考框架的消歧。最后在NVIDIA Isaac Sim仿真机器人平台上验证了其在开放性物体搜索任务中的实际可行性，实验表明当前VLM在处理视角特定查询时存在明显局限，而AlloEgo-VLM展现出强大的消歧能力。<br>
本文的核心创新点如下：<br>
◆ 构建了首个专门用于参考框架消歧的视角特定数据集AlloEgo-View，采用结构化空间表示方法，涵盖参考对象、目标对象、朝向、参考框架及视角类型的细粒度标注。<br>
◆ 提出了AlloEgo-VLM消歧框架，通过监督微调可灵活集成到现有VLM中，在查询模糊的情况下也能准确区分自我中心与他人中心参考框架。<br>
◆ 将该框架部署到基于NVIDIA Isaac Sim的具身机器人平台，在开放性物体搜索任务中验证了从仿真到现实应用的可行性。</p></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15539">CrossView: Can Vision-Language Models Reason Across Cameras?</a> · <a href="https://utaustin-swarmlab.github.io/CrossView">代码</a><p>本文指出当前视频理解基准主要针对单摄像头场景，而真实世界中的自动驾驶、安防监控、机器人等多摄像头网络需要处理跨视角推理这一根本性不同的问题。作者发现现有视觉语言模型在多摄像头推理上能力不足，主要体现在上下文随视角数量扩展、部分摄像头可见的遮挡处理、视角重要性判断以及跨视角证据融合等方面的挑战。为此，研究团队提出了CrossView基准，涵盖自动驾驶、安防监控、自我/他者视角视频和机器人四个领域的跨摄像头视频问答任务。在对GPT-5.2等专有模型和Qwen3-VL等开源模型的评估中，所有模型准确率均较低，开源模型差距尤为明显。实验表明模型性能与其联合处理多视角的能力密切相关，验证了多摄像头视频推理是视觉语言模型面临的关键新挑战。<br>
◆首次系统性地提出多摄像头视频推理任务，指出其与单摄像头问题的本质区别，包括跨视角上下文整合、遮挡处理和证据融合等独有挑战。<br>
◆构建了首个多领域跨摄像头视频问答基准CrossView，覆盖自动驾驶、安防监控、第一人称/第三人称视频和机器人四大应用场景。<br>
◆全面评估了专有模型与开源模型在多摄像头推理任务上的表现，揭示了现有模型在该方向上的显著能力缺陷。<br>
◆发现模型性能与联合处理多视角的能力强相关，为多摄像头视频理解研究提供了新的评估标准和方向指引。<br>
◆开源了完整的数据集和代码，为后续研究提供了可复现的基准平台。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15410">FloodReasonBench: Benchmarking VLM Reasoning Segmentation for Embodied Flood Response at the Edge</a><p>本文提出FloodReasonBench基准，专门用于评估边缘设备上具身洪水响应场景中视觉语言模型的推理分割能力，填补了现有基准在特定领域与资源约束方面的研究空白。其核心贡献包括：<br>
◆构建了首个面向真实洪水场景的推理分割数据集FloodResponseSeg，涵盖响应相关的目标类别与任务语义。<br>
◆从任务与系统两个层面系统刻画了推理分割管线在轻量级视觉编码、层次化分割推理及压缩中间表示等条件下的性能特征。<br>
◆发现通用预适应设置下精度呈现显著的分区依赖性波动，而洪水自适应目标负载设计空间则表现出更紧凑且稳定的精度范围。<br>
◆在NVIDIA Jetson AGX Xavier边缘平台上实测了推理分割精度、延迟、能耗与通信开销之间的多维权衡，为质量约束下的边缘运行点选择提供了实证依据。</p></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15269">Remember Smarter: Visual History Compressor and Hyperbolic Experience Space for Robotic Memory</a><p>Remember Smarter（RS）是一种面向长时程机器人策略的即插即用记忆模块，通过视觉历史压缩与双曲经验记忆两条互补分支，实现紧凑的历史观测访问与可复用经验管理。<br>
◆视觉分支采用双向空间Mamba与因果时序Mamba对多视角patch历史进行压缩，并通过残差交叉注意力将记忆暴露给面向动作的隐状态，同时保持VLM视觉token流不变。<br>
◆经验分支将成功的最终层VLM状态存入Poincare VAE空间进行层次化组织，并以异步方式将检索到的经验转换为测地线提示token，不阻塞动作推理过程。<br>
◆整体模块具有即插即用特性，无需修改原有VLA架构的核心结构，便于集成到现有系统中。<br>
将RS适配到pi0后，在LIBERO-Plus基准上的总成功率从53.6%大幅提升至70.6%，并在真实机器人实验中验证了其在记忆保留与经验利用方面的显著性能提升。</p></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.13463">MLLM-Routed Heterogeneous Ensembles for Robust Cross-Dataset Image Classification</a><p>论文针对图像分类模型跨域跨难度泛化能力不足的问题，提出了ARMDIL自适应路由框架。核心思路是使用多模态大语言模型作为智能代理，动态将每张图像分发到最合适的视觉骨干网络，从而融合不同架构的互补优势。<br>
◆ 构建异构视觉模型集成，融合ResNet卷积网络、SSL自监督学习器和VLM视觉语言模型三类架构<br>
◆ 设计多数据集统一标签空间，使异构模型能够在共享语义框架下协同完成跨域分类任务<br>
◆ 实现基于提示词的灵活更新机制，仅通过修改提示即可集成新信息而无需重新训练模型<br>
◆ 利用MLLM的自然语言推理链提供路由决策依据，增强系统决策过程的可解释性<br>
实验结果表明ARMDIL在跨数据集分类任务上与专用训练的路由器性能相当，同时在适应性、鲁棒性和可解释性方面展现出明显优势，为通用视觉系统提供了更可靠的解决方案。</p></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.12854">BrainWAM: Action-Space Coordination of Semantic Priors and Predictive Dynamics for Autonomous Driving</a><p>这篇论文提出了BrainWAM框架，旨在解决自动驾驶中语义先验与预测动力学难以统一融合的问题。作者指出现有端到端方法要么偏重VLA的语义推理，要么偏重WAM的预测式世界建模，而简单的token级联合注意力会因注意力分配失衡导致语义捷径压制预测信号。受神经科学中功能特化系统协调的启发，BrainWAM将两类能力解耦为两条专门化的动作导向通路，并在紧凑动作表征层进行对齐融合，同时设计了异步整流流推理以解耦视频与动作的去噪过程。实验表明，BrainWAM在NAVSIM v1和v2基准上均达到最优性能，验证了该统一规划思路的实用价值。<br>
◆ 将语义推理与预测世界建模解耦为两条专门化的动作导向通路，在动作表征层而非token层实现协调融合，避免注意力分配失衡问题。<br>
◆ 引入异步整流流推理策略，将视频去噪与动作去噪并行解耦，在保留预测上下文的同时显著缩短推理延迟。<br>
◆ 借鉴神经科学中大脑功能特化系统协同工作的机理，为多模块自动驾驶规划器提供生物启发的结构化设计范式。</p></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.12743">Spatial Memory Agent: Experience-Grounded Procedure Memory for Spatial Intelligence</a><p>针对冻结VLM智能体在空间推理上的自进化难题,该论文提出空间记忆智能体(SMA),这是一种基于经验的可重用程序记忆框架,通过验证器引导的反思将成功经验提炼为可迁移教训,并在只读部署阶段结合语义过滤与可靠性分数检索记忆来辅助冻结模型推理。该方法不依赖外部空间工具或参数更新,在五个空间基准与四种基础VLM的二十次评估中均取得最高宏观平均,验证了冻结模型空间自进化的可行性与通用性。<br>
◆ 提出验证器引导的反思机制,自动从可验证空间经验中蒸馏出紧凑且可复用的经验教训<br>
◆ 引入迁移可靠性分数(TRS),依据后续检索的访问证据对每条教训的迁移可信度进行持续校准<br>
◆ 设计语义过滤与相似度-TRS联合排序的记忆检索机制,无需外部专家工具即可引导冻结模型推理<br>
◆ 在五个代表性空间推理基准和四种不同规模基础VLM上实现参数更新无关的自进化路径,并在多数评估中取得最佳准确率...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.12515">Can Vision-Language Models Assess Proxemic Risk from Egocentric Robot Images?</a><p>本文系统评估了三种开源视觉语言模型（InternVL、Qwen-VL、SmolVLM）在机器人第一人称视角下对接近风险进行分类的能力，将图像划分为四个危险等级。实验对比了三种提示策略和两轮QLoRA微调的效果，结果表明未微调时模型表现仅接近基线水平，微调带来的整体提升有限，但Qwen-VL配合高级提示在识别高危场景时召回率显著优于其他模型。<br>
◆本文首次针对机器人自我中心视角的接近风险评估任务，对多种开源VLM进行系统性基准评测。<br>
◆提出并比较了不同提示策略与QLoRA微调在细粒度危险分类中的组合效果。<br>
◆创新性地通过人物定位分析揭示了正确分类与空间定位能力之间存在解耦现象，模型即使不关注相关区域也能给出有效标签。<br>
◆研究发现针对性提示与微调可显著提升特定模型对高危场景的检测能力，为安全导航应用提供了实用启示。</p></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.12122">HandEdit: A Unified Benchmark for Egocentric Human-to-Robot Dexterous Hand Image Editing</a><p>HandEdit针对具身AI中灵巧手操作数据稀缺这一核心难题，提出将丰富的第一人称人类手部视频转化为机器人灵巧手图像，从而实现从人类数据到机器人数据的大规模迁移。论文的核心思路是构建一个统一的、以具身为条件的图像编辑数据集和基准，弥补人类与机器人数据在外观、关节结构和视角上的巨大差异。<br>
◆ 构建了大规模具身感知图像编辑数据集HandEdit，包含超过2亿编辑实例，源自5个多样化源数据集，覆盖26种URDF配置（13种手部、13种手-臂组合）。<br>
◆ 建立了统一基准协议，设有Hand-only和Hand-Arm两条评估轨道，支持URDF条件下的标准化评测。<br>
◆ 设计了多维度评估指标体系，融合通用相似度指标、VLM判别指标以及具身感知指标，对11个代表性图像编辑基线模型进行了全面评估。<br>
◆ 为图像编辑与机器人学交叉研究提供了关键资源，既推动了具身感知编辑模型发展，又使从人类视频中进行可扩展的灵巧机器人学习成为可能。</p></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.11739">G0.5: One Autoregressive Stream for Robot Reasoning and Action</a><p>该论文提出了G0.5模型,挑战了当前视觉-语言-动作(VLA)模型将预训练VLM与独立训练的流匹配动作专家耦合的主流范式,认为这种方式使VLM仅充当上下文编码器而非决策者。<br>
◆一个统一的自回归Transformer解码器在单一目标下同时输出推理token和动作token,使预训练VLM的能力直接迁移到物理行为控制中。<br>
◆可学习的跨具身动作分词器将异构机器人动作映射到共享词汇表,实现了多种机器人平台的统一表征。<br>
◆原生思维链流将任务分解、物体定位和动作提示与动作token交错输出,支持通过提示直接调节动作粒度、任务时长和分布外场景处理。<br>
◆视觉记忆模块通过视觉编码器注入多秒级历史信息,增强了对长时序任务的感知能力。<br>
G0.5在7个独立测试场景中均达到SOTA,包括真实机器人微调(76.7% vs π_0.5的53.3%)、2025 BEHAVIOR挑战赛长时序家务任务(31.4%)以及DROID零样本迁移(82.5%)等,显著优于现有方法。</p></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.11592">Video2Track: From Real-World Interaction Videos to Steerable Adversarial Closed-Track Testing for Automated Driving Systems</a><p>现有自动驾驶系统的封闭场地测试多依赖标准化协议或预设轨迹，难以再现真实交通的复杂交互。本文提出Video2Track框架，旨在将真实道路中的交互场景从视频转化为可操控的对抗式封闭场地测试。框架由两个紧密耦合的模块组成，实验证明其能忠实复现代表性真实交互场景，并生成风险等级与交互风格可控的可执行变体，为自动驾驶系统验证提供了可扩展的方法。<br>
◆ 场景语义映射模块：利用视觉-语言模型从驾驶视频中提取结构化语义，通过检索增强生成技术将其映射至封闭场地拓扑库，识别兼容路段与交互锚点。<br>
◆ 动态交互测试模块：基于条件扩散模型生成多样化多智能体轨迹，通过参数化对抗目标的Stackelberg博弈调节交互强度，实现风险等级与交互风格的可控生成。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.13605">Active Perception for Embodied Disambiguation</a><p>本文针对具身环境中机器人目标消歧问题，提出了一种融合主动感知与用户澄清的统一框架。传统方法主要依赖询问用户获取信息，而该研究指出遮挡、视角受限、文字不可读和目标未观测等情况下，机器人需主动改变观察以获取判别性证据。<br>
◆ 提出以主动观察作为信息获取核心机制，机器人通过移动、调整视角等方式直接恢复缺失的视觉证据，而非仅依赖用户回答。<br>
◆ 创新性地将主动感知与用户澄清整合为统一决策流程，利用视觉语言模型综合累积的视觉证据和交互信息，自主决定继续观察、请求澄清还是完成目标选择。<br>
◆ 主动观察不仅能获取物理判别线索，还能揭示物体名称、标签和语义属性，从而在必要时为用户澄清提供更丰富的上下文，显著提升消歧效率和准确性。真实机器人实验验证了该框架在统一具身消歧过程中兼具物理信息获取与用户意图澄清的有效性。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10864">Multi-View Relational Distillation for Spatial Reasoning with Vision-Language Models</a><p>该论文针对视觉语言模型在空间推理任务中视觉空间表征几何脆弱的问题，提出了一种新的知识蒸馏方法MVRD。研究发现直接匹配多视图教师特征会破坏预训练的视觉-语言对齐，因此作者转而蒸馏跨视图的patch级余弦相似度关系，从而在保留语义能力的同时获得几何对应信息。<br>
实验表明，MVRD在多个代表性VLM上显著提升了视觉空间推理能力，效果优于监督微调和特征蒸馏，且以更少的参数量和更低延迟逼近了特征融合方法的性能。该方法在使视觉表征更具几何性的同时保持了语言对齐，并可泛化到目标定位、密集描述和3D场景问答等任务。<br>
◆ 提出多视图关系蒸馏框架MVRD，通过蒸馏patch间跨视图余弦相似度而非直接特征匹配，避免破坏预训练的视觉-语言表征对齐。<br>
◆ 在不显著增加参数和推理延迟的前提下，使VLM获得接近大型特征融合方法的空间推理能力。<br>
◆ 兼顾几何表征强化与语言语义保持，并验证了在3D场景理解任务上的泛化能力。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10484">Lost in Reconstruction: Aligning Action Representations with Language in Vision-Language-Action Models</a><p>该论文指出当前视觉-语言-动作模型（VLA）中的动作表示通常仅针对原始动作空间的重建损失（L1/L2）进行优化，数值上的接近未必对应语言层面有意义的区分。在BridgeV2数据集上，论文证明动作轨迹中蕴含着超越视觉状态变化的动词语义信息，而仅依赖重建的离散分词方法会系统性地丢失这类语言信息。为此，作者提出了SALT（Semantically ALigned action Tokenizer），在VQ-VAE风格的分词器基础上增加一个辅助目标：要求冻结的视觉-语言模型能够从量化后的动作潜变量中恢复出回合指令，从而将语言语义注入动作表示。在SimplerEnv基准上，使用SALT训练策略的平均成功率提升至71.9%，显著优于仅重建的VQ-VAE分词器（42.7%）和FAST方法（31.2%），同时保持了重建精度，并自然涌现出动词特化的编码。<br>
◆发现动作轨迹本身蕴含丰富的动词语义信息，是语言接地（language grounding）的潜在来源<br>
◆提出SALT分词器，通过冻结VLM从量化动作潜变量恢复指令的辅助目标，将语义对齐融入动作分词过程<br>
◆验证了语义对齐的动作表示能显著提升语言条件下的机器人控制性能，并涌现出动词特化的离散编码...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.09816">Hierarchical Fast-Slow ReAct Agent for Zero-Shot Object-Goal Navigation</a><p>本文针对零样本物体目标导航任务,提出了一种分层快慢ReAct智能体架构,将机器人已观察到的历史信息转化为显式的可推理记忆,使导航决策不再仅依赖当前时刻的视觉-语言价值图。核心方法是维护一个坐标锚定的记忆库,包括房间类型与已确认物体实例的语义栅格,以及一个有界的位姿标注关键帧集合,且每次写入前由VLM进行筛选以保证质量。在快速反应层持续运行的基础上,引入一个慢速审议层,采用有界的reason-retrieve-act循环,仅在反应层触发的结构性事件时唤醒,先基于文本推理,仅在文本无法区分候选时才回溯第一人称视角。系统设置了每次调用与全程的调用上限,并设计了一个无调用的第一层用于处理最常见的停滞,失败时回退到反应控制器。该方法在HM3D v1 val上达到68.75% SR,在MP3D val上达到47.29% SR,均为对比零样本方法中的最高;消融实验表明,在远距离前沿点中仅用argmax选择会损失3.40个SR点。<br>
◆ 将历史观测组织为坐标锚定的语义栅格与关键帧记忆,使审议对象从当前帧扩展到全程经历<br>
◆ 引入受结构性事件驱动的分层审议机制,文本推理优先,仅在必要时回溯视觉证据<br>
◆ 通过VLM筛选写入、调用上限与失败回退机制,为VLM在感知-动作环路中的使用设定了安全边界<br>
◆ 在两大基准上刷新零样本方法最佳成绩,并通过配对对比验证了审议相对于纯argmax的不可替代性...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.10278">Chain of Spatial Thoughts: Modality-Agnostic Spatial Grounding for Vision Language Models</a><p>本文针对视觉语言模型在空间推理任务中依赖额外空间编码器导致推理成本高的问题，提出了Space Tokens框架，将场景级3D几何信息和物体空间属性蒸馏为连续潜空间令牌，使其能够直接融入思维链推理过程，无需推理时增加额外模块。该方法具有架构无关性，可灵活扩展至其他模态，并支持将学习到的空间表示显式解码以验证其几何信息的有效性。实验表明，该方法在VSI-Bench基准上使Qwen3-VL-8B提升4.3%，在物体尺寸和房间尺寸估计任务上达到最先进水平。<br>
◆ 提出Space Tokens框架，将3D几何与物体空间属性蒸馏为连续潜空间令牌，无须额外推理模块即可增强VLM空间推理能力。<br>
◆ 设计架构无关的统一令牌接口，可扩展至多模态，并支持显式解码以验证空间表示的几何意义。<br>
◆ 将连续空间令牌融入思维链推理过程，实现可解释且计算高效的几何推理集成方案。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09778">RoboSeg: Online Part-Level Semantic Reconstruction for Robotic Manipulation via a Single Eye-in-Hand Camera</a><p>RoboSeg提出了一种面向机器人操作的在线部件级语义重建系统,仅依赖单目眼在手RGB-D相机,无需CAD模型或预扫描网格即可从在线观测中构建带语义标签的持久化点云地图。<br>
◆ 该系统通过异步双线程架构解耦几何重建与语义分割:高频几何线程负责RGB-D里程计与TSDF融合,关键帧触发的语义线程调用SAM3生成本文首次将视觉语言模型用于功能部件发现并结合SAM3异步分割的在线部件级重建流水线,实现了83.4%的部件mIoU,显著优于基线方法。<br>
◆ 像素掩码通过体素级时序投票融合为持久的部件标注点云,AnyGrasp在此语义地图上对6自由度抓取候选按任务相关部件进行筛选。<br>
◆ 物理实验在4个物体8个任务共24次试验中,抓取接触目标部件的成功率达到100%,综合任务成功率为21/24,验证了系统作为任务条件操作语义索引层的有效性。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09730">World Tokens: Enhancing Embodied Policies with Training-Time World Modeling</a><p>本文提出World Tokens架构，通过World Adapter在视觉语言理解、世界动力学建模与动作生成之间建立桥梁，在训练时利用世界建模增强动作策略，部署时移除世界模型分支以保持VLA级推理延迟。<br>
◆ 核心创新是World Adapter将VLM特征转化为固定数量的world tokens，作为未来视频去噪器与动作专家的共享条件，实现视觉表征与世界知识的统一。<br>
◆ 通过共享条件机制与独占路由设计，未来视频去噪的梯度可直接塑造动作预测所用表征，同时阻止策略绕过该表征。<br>
◆ 部署阶段仅保留VLM、World Adapter和动作专家，无在线视频推理开销，兼顾训练时世界建模收益与推理时效率。<br>
实验表明，仅用2B参数且无具身动作预训练的情况下，World Tokens在LIBERO上竞争力强，在SIMPLER上取得最佳均值，并显著提升真实场景R1 Pro任务成功率。</p></td></tr>
</tbody>
</table>

</details>

[2026-12](#m-2026-12) · [2026-11](#m-2026-11) · [2026-10](#m-2026-10) · [2026-09](#m-2026-09) · [2026-08](#m-2026-08)

<h2 id="m-2026-12">2026-12 · 30 篇</h2>

[展开本月摘要 · 30 篇](./robot-vlm/摘要.md#m-2026-12)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06301">Agentic Policies: A Tutorial</a> · <a href="./robot-vlm/摘要.md#p-2612.06301">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.06133">S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2612.06133">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05833">ADLIB: Agentic Motion Adaptation on Demand for Humanoid Loco-Manipulation with Improvised Behaviors</a> · <a href="./robot-vlm/摘要.md#p-2612.05833">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05699">What Transfers to Action: Linking VLM Capabilities to VLA Performance</a> · <a href="./robot-vlm/摘要.md#p-2612.05699">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05650">When Does a Small VLA Pay Off? A Controlled Study of SmolVLA and Diffusion Policy on PushT</a> · <a href="./robot-vlm/摘要.md#p-2612.05650">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05398">NavBrain-VLN: A Self-Evolving and Collaborative System for Vision-Language Navigation</a> · <a href="./robot-vlm/摘要.md#p-2612.05398">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05393">UC-SLAM: A Multimodal SLAM Framework Integrating 4-D Millimeter-Wave Radar and LiDAR for Adverse Weather and Complex Road Conditions</a> · <a href="./robot-vlm/摘要.md#p-2612.05393">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05284">Robots Should Not Start Over</a> · <a href="./robot-vlm/摘要.md#p-2612.05284">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.05163">From Visual Questions to Execution: Learning Embodied Agents via Evidence-Grounded Agentic Post-Training</a> · <a href="./robot-vlm/摘要.md#p-2612.05163">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.04919">Post-Grasp Retrieval in Cluttered Scenes via Zero-Shot VLM-guided Spatial Reasoning and Active Perception</a> · <a href="https://github.com/HFTshoon/post-grasp-retrieval.git">代码</a> · <a href="./robot-vlm/摘要.md#p-2612.04919">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.04896">PAT: A Local Physical Agent That Teaches Its Own VLA</a> · <a href="https://lukelin-web.github.io/pat-website/">代码</a> · <a href="./robot-vlm/摘要.md#p-2612.04896">摘要</a></td></tr>
<tr><td>2026.12.03</td><td><a href="https://arxiv.org/pdf/2612.04796">Repair2Skill: A Vision-Language-Action Framework for Robotic Furniture Repair</a> · <a href="./robot-vlm/摘要.md#p-2612.04796">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04646">LangSteer: Inference-Time Steering of Generative Policies with Language-Derived Value Maps</a> · <a href="https://github.com/MIT-CLEAR-Lab/LangSteer">代码</a> · <a href="./robot-vlm/摘要.md#p-2612.04646">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04581">OrganizeIt: Compiling Generated Images into Tidy Tabletop Arrangements</a> · <a href="./robot-vlm/摘要.md#p-2612.04581">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04466">CASC: Cross-Attention Safety Critic for Failure Prediction and Mitigation</a> · <a href="./robot-vlm/摘要.md#p-2612.04466">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.04141">Look Back, Look Ahead, Act Now: Bridging World Prediction and Robot Action</a> · <a href="./robot-vlm/摘要.md#p-2612.04141">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03452">Robot Control Does Not Make Agents More Robust to Visual Attacks</a> · <a href="./robot-vlm/摘要.md#p-2612.03452">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03325">Beyond Text Coordinates: A Dorsal Pathway for Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2612.03325">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03306">Rethinking Active Perception with Passive VLMs</a> · <a href="./robot-vlm/摘要.md#p-2612.03306">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03290">MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2612.03290">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03204">Measuring Agentic Physical Reasoning</a> · <a href="./robot-vlm/摘要.md#p-2612.03204">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03077">On-Policy Distillation for Compact VLM Planners in Physical Harnesses</a> · <a href="https://github.com/LilRodriguez/opd4phyAgent">代码</a> · <a href="./robot-vlm/摘要.md#p-2612.03077">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03019">RobotZero: Learning Embodiment-Agnostic Action-Contact World Modeling from Human Videos</a> · <a href="./robot-vlm/摘要.md#p-2612.03019">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.02981">ANCHOR: An Executive Runtime Harness for Zero-Shot Vision-Language Navigation and Mobile Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2612.02981">摘要</a></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.02921">PIVOT: Part-Wise Identification of Volume-Aware Density for Articulated Objects</a> · <a href="./robot-vlm/摘要.md#p-2612.02921">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02878">Loop2Scenic: A Self-Refining Agentic Framework with Closed-Loop Visual Feedback for Multimodal Safety-Critical Driving Scenario Generation</a> · <a href="./robot-vlm/摘要.md#p-2612.02878">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02846">Judging the Robot Arena: Cheap Video-Language Models versus Human A/B Votes</a> · <a href="./robot-vlm/摘要.md#p-2612.02846">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02787">Frozen Vision-Language Models for Low-SWaP Spacecraft Inspection</a> · <a href="./robot-vlm/摘要.md#p-2612.02787">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02720">Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2612.02720">摘要</a></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.02685">Aligning Arm-Guided Prosthetic Hands with Latent Human Intent through Uncertainty-Aware Semantic Reasoning</a> · <a href="./robot-vlm/摘要.md#p-2612.02685">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-11">2026-11 · 142 篇</h2>

[展开本月摘要 · 142 篇](./robot-vlm/摘要.md#m-2026-11)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37948">CogACT2: Pretraining Simple Vision-Language-Action Models for Strong and Generalizable Robotic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.37948">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37941">COMPASS: Bridging Agentic Reasoning and Dexterous Policies via Compiled Task Fields</a> · <a href="./robot-vlm/摘要.md#p-2611.37941">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37686">PREP: Predictive Polymorphic Memory for Long-form Egocentric Videos</a> · <a href="./robot-vlm/摘要.md#p-2611.37686">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37358">On the Design, Control, and Experimental Evaluation of a Soft, VLM-Driven Reconfigurable Shock-Absorbing Exoskeleton for UAVs</a> · <a href="./robot-vlm/摘要.md#p-2611.37358">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37337">Beyond Link Quality: Congestion-Aware Sequential Offloading of Robot VLM Inference over Private 5G</a> · <a href="./robot-vlm/摘要.md#p-2611.37337">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37297">FIDO the Robot Dog: Learning Dynamics Models via In-the-Wild Fetch</a> · <a href="https://fido-robot.github.io/site">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.37297">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37109">TEEM: Task-Guided Event Evidence Memory for Long-Horizon Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.37109">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.37013">Beyond Global Instructions: Stage-Aware Coordination for Long-Horizon VLA Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.37013">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.36849">SpatialToM: Modeling Multi-Agent Theory of Mind for Embodied Spatial Intelligence</a> · <a href="./robot-vlm/摘要.md#p-2611.36849">摘要</a></td></tr>
<tr><td>2026.11.27</td><td><a href="https://arxiv.org/pdf/2611.36777">Seeing Through the Feet: Vision-Supervised Proprioceptive Terrain Physics Under Occlusion</a> · <a href="./robot-vlm/摘要.md#p-2611.36777">摘要</a></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36201">DiNBV-Grasp: Real-Time, Distance-Aware Two-Stage Next-Best-View Planning for Robotic Grasping</a> · <a href="https://github.com/XieZilongAI/DiNBV-Grasp">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.36201">摘要</a></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.35981">Stage by Stage: Coordinating Vision-Language-Action Policy and Code-as-Policy for Long-Horizon Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.35981">摘要</a></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.35793">Mem-TTT: Plug-in Memory for Pretrained VLAs via Recall-Supervised Test-Time Training</a> · <a href="https://mem-ttt.github.io/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.35793">摘要</a></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.35591">SGMR: Learning Sparse Geometric Motion Representations for Robust Robotic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.35591">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.35161">What Transfers from Judging Grasps? Graded Action Assessment as Pre-Training for Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2611.35161">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34915">Memory Is Not Ground Truth: Revising Navigation Authority under Unreliable VLM Evidence for Persistent Semantic Navigation</a> · <a href="./robot-vlm/摘要.md#p-2611.34915">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34862">BOP-Refer: Benchmark for Monocular 3D and 2D Object Grounding</a> · <a href="./robot-vlm/摘要.md#p-2611.34862">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34778">Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents</a> · <a href="./robot-vlm/摘要.md#p-2611.34778">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34658">FeaXDrive2: Body-Scene Spatial Grounding for Feasibility-Aware Generative Driving</a> · <a href="./robot-vlm/摘要.md#p-2611.34658">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34485">SkySearcher: High-Altitude Onboard VLM Reasoning for Aerial Semantic Search</a> · <a href="./robot-vlm/摘要.md#p-2611.34485">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34328">LUDIUS: A Benchmark for Embodied Social Intelligence in Everyday Human-Robot Interactions</a> · <a href="./robot-vlm/摘要.md#p-2611.34328">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34130">WorldPhy: Benchmarking Fine-Grained Physical Plausibility of World Models in Robotics</a> · <a href="https://github.com/chuziyuan139/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.34130">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.34115">A Simple Yet Effective Agent for Open-World Aerial Object Search</a> · <a href="./robot-vlm/摘要.md#p-2611.34115">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33733">PROVE: Predict-to-Specify and Observe-to-Verify for Human-Aligned Evaluation of Mobile Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.33733">摘要</a></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2611.33621">Greedy Decoding Hides Good Plans: Sample-and-Verify Planning for Vision-Language Driving Models</a> · <a href="https://github.com/hzxbzp/sample-and-verify">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.33621">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.33143">ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification</a> · <a href="./robot-vlm/摘要.md#p-2611.33143">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32986">CAPER: PartGround and PlanRefine for Reliable Manual-Guided Robotic Assembly Planning</a> · <a href="https://xhzzzz123.github.io/CAPER/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.32986">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32813">Atomic Policy: Composing Atomic Manipulation Skills with Agentic Reasoning</a> · <a href="https://aaronzkd.github.io/atomic-policy/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.32813">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32493">CoFiNav: VLM-Guided Coarse-to-Fine Semantic Navigation for Open-Ended Last-Mile UAV Delivery</a> · <a href="./robot-vlm/摘要.md#p-2611.32493">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32351">LookAnything: A Foundation Model for Holistic Gaze Following</a> · <a href="./robot-vlm/摘要.md#p-2611.32351">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32245">VLAs Execute, Code Recovers: 3D Skill Envelopes Bridge the Compositional Gap in Agentic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.32245">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32206">Seeing Is Not Reaching: Instruction Shortcuts Override Visual Grounding in Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2611.32206">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32152">RoboProbe: Benchmarking Physical Plausibility of Robot World Models</a> · <a href="./robot-vlm/摘要.md#p-2611.32152">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32016">RoboHarness-RL: Agentic Reinforcement Learning for VLM-Based Robot Manipulation</a> · <a href="https://aim-uofa.github.io/RoboHarness-RL/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.32016">摘要</a></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.31952">VLG-Drive: Unifying Vision-Language and Geometric Priors for Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2611.31952">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31240">Pruning Autonomous Driving VLAs: What to Preserve for Reasoning and Action</a> · <a href="./robot-vlm/摘要.md#p-2611.31240">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31173">EmboEagle: An Efficient Agentic Embodied Framework for Long-horizon Robotic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.31173">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31129">FATCAT: Fault Injection Attacks Targeting Chip-level Alignment</a> · <a href="./robot-vlm/摘要.md#p-2611.31129">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31037">SurgeCount: A Protocol-Guided Composition Harness for Bimanual Surgical Sponge Counting</a> · <a href="./robot-vlm/摘要.md#p-2611.31037">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.31021">Parsing Visual Latents for Multimodal Spatial Reasoning</a> · <a href="https://github.com/Harvard-AI-and-Robotics-Lab/LatentParse">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.31021">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30989">WorldLeague: Benchmarking Physical Agency</a> · <a href="https://xyangzhou.github.io/WorldLeague">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.30989">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30957">SayDo: Benchmarking the Safety of Frontier Models from Chat to Closed-Loop Robot Control</a> · <a href="./robot-vlm/摘要.md#p-2611.30957">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30550">Body and Soul: Decoupling Robotic Brain and Policy with RoboHarness-Zero</a> · <a href="./robot-vlm/摘要.md#p-2611.30550">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30449">CHAMP: Coordinated Humanoid Loco-Manipulation with Whole-Body Motion Priors</a> · <a href="./robot-vlm/摘要.md#p-2611.30449">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30438">ROSE-Drive: Runtime Orchestration and System Evolution for Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2611.30438">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30310">Seeing Together, Acting Apart: Shared Environmental Understanding for Multi-Robot Navigation</a> · <a href="./robot-vlm/摘要.md#p-2611.30310">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30308">ConsisX: Cross-View Consistency Thinking in 3D for Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2611.30308">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30291">Beyond Which: Where, How, and When in Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2611.30291">摘要</a></td></tr>
<tr><td>2026.11.23</td><td><a href="https://arxiv.org/pdf/2611.30047">RoboLiveMem: Is Robot Memory Solved When the World Does Not Wait?</a> · <a href="./robot-vlm/摘要.md#p-2611.30047">摘要</a></td></tr>
<tr><td>2026.11.22</td><td><a href="https://arxiv.org/pdf/2611.29558">Action Windows Are Inherently Temporal: A Benchmark for Time-Sensitive Robotic Manipulation</a> · <a href="https://eyja42.github.io/await-site/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.29558">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27915">StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning</a> · <a href="./robot-vlm/摘要.md#p-2611.27915">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27782">An Autonomous Adaptive Learning System for Robotic Grasping in the Circular Factory</a> · <a href="./robot-vlm/摘要.md#p-2611.27782">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27689">Embodied-Harness: Towards Recursive Self-Improvement for Robotic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.27689">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27639">SOAR: Training-Free Rank-Consistent Rollout Compression for Latent World Model Planning</a> · <a href="https://github.com/starrywiki/SOAR">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.27639">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27638">Seeing Is Not Steering: Where Verifiable Reasoning Can Enter an End-to-End Driving Planner</a> · <a href="./robot-vlm/摘要.md#p-2611.27638">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27418">Beyond Future Views: Exploring Future-State World Models for Vision-Language Navigation</a> · <a href="./robot-vlm/摘要.md#p-2611.27418">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27187">SCAP: Stochastic Context for Action Expert Pretraining</a> · <a href="./robot-vlm/摘要.md#p-2611.27187">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27182">Tripwire: Robot Agents that Program Their Own Interrupts under Human Disturbance</a> · <a href="./robot-vlm/摘要.md#p-2611.27182">摘要</a></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27047">BeyondEgo: Learning to Act Beyond Egocentric Perception via Humanoid Ego-Exo Foresight</a> · <a href="./robot-vlm/摘要.md#p-2611.27047">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26902">Perceive Once, Escalate on Demand: Handing Off Visual KV Memory from Small to Large VLMs</a> · <a href="./robot-vlm/摘要.md#p-2611.26902">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26842">3D Open-Vocabulary Detection via Visual Alignment and Generative Captions</a> · <a href="./robot-vlm/摘要.md#p-2611.26842">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26745">MomentMem: Memorizing Key Moments for Robot Manipulation</a> · <a href="https://github.com/PKU-VaLuE-Lab/MomentMem">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.26745">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26519">ACE-Brain-0.7: Learning Execution-Grounded Reasoning for Embodied Agents</a> · <a href="./robot-vlm/摘要.md#p-2611.26519">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26376">Alignment Drives Reuse: Learning Generalizable Robot-Use Agents from Heterogeneous Experience</a> · <a href="./robot-vlm/摘要.md#p-2611.26376">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.26196">EmbodyAgent: Post-Training Embodied VLM Agents via Distillation, SFT, and RL</a> · <a href="./robot-vlm/摘要.md#p-2611.26196">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25866">From Sequence to Space: Explicit Spatial Belief with Vision-Language Distillation for Active Geo-Localization</a> · <a href="./robot-vlm/摘要.md#p-2611.25866">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25587">Cognitive-Horizon Action Chunking: Memory-Guided Adaptive Reasoning for Embodied Navigation</a> · <a href="./robot-vlm/摘要.md#p-2611.25587">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25529">CoachSI: Self-Improvement of Robot Policies with a Language Coach</a> · <a href="./robot-vlm/摘要.md#p-2611.25529">摘要</a></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25461">ActMem: From Latent Memory Reasoning to Grounded Robotic Action</a> · <a href="https://github.com/LigphiDonk/ActMem">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.25461">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.25243">Verify2Act: Critic-Guided Latent World Models for Verifying Language-Conditioned Manipulation Plans</a> · <a href="./robot-vlm/摘要.md#p-2611.25243">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.25215">Bridging vision-language reasoning and learned control for legged navigation in the wild</a> · <a href="./robot-vlm/摘要.md#p-2611.25215">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.25199">VG-Steer: Visual-Geometric Policy Steering from In-Context Aligned Abstractions</a> · <a href="https://arthurfenderbucker.github.io/VG-Steer/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.25199">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24940">$Z$-sight: Unifying Vision-Language-Action and Latent World Modeling</a> · <a href="./robot-vlm/摘要.md#p-2611.24940">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24719">DRIFT: Detachable Reasoning for Runtime-Flexible and Efficient End-to-End Driving</a> · <a href="https://drift-e2e.github.io/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.24719">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24376">Teaching VLMs What to Say, Not How to Reason: Rethinking Counterfactual Reasoning in Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2611.24376">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24234">Hardware Acceleration of Vision-Language-Action Models with Weight Precision Rising over the Flow Steps</a> · <a href="./robot-vlm/摘要.md#p-2611.24234">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24146">Assessing Vision-Language Models for Early Prediction of Unsafe Situations in Robotics</a> · <a href="./robot-vlm/摘要.md#p-2611.24146">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.24076">Meaning Reaches Object Choice but Not Completion: Where Is a VLA Vulnerable to Landmark Synonyms?</a> · <a href="./robot-vlm/摘要.md#p-2611.24076">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23878">HETEROVLM: Edge Multi-Request Vision-Language Model Serving on a Heterogeneous Versal SoC with AI Engines and Programmable Logic</a> · <a href="./robot-vlm/摘要.md#p-2611.23878">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23803">CoT-WAM: Collaborative Training of Vision-Language Models and World-Action Models via Plan Latents</a> · <a href="./robot-vlm/摘要.md#p-2611.23803">摘要</a></td></tr>
<tr><td>2026.11.18</td><td><a href="https://arxiv.org/pdf/2611.23676">Finetuning VLAs for Dexterous Manipulation: The Right Checkpoint Is All You Need</a> · <a href="./robot-vlm/摘要.md#p-2611.23676">摘要</a></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.23228">Spool: Low-Latency Streaming Inference for Hybrid Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2611.23228">摘要</a></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22625">VLM-guided Grounding Expert for Generalised Referring Expression Comprehension</a> · <a href="./robot-vlm/摘要.md#p-2611.22625">摘要</a></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22180">CueClash: Frontier Vision-Language Models Judge 3-D Relations Close to the Picture Plane</a> · <a href="./robot-vlm/摘要.md#p-2611.22180">摘要</a></td></tr>
<tr><td>2026.11.17</td><td><a href="https://arxiv.org/pdf/2611.22077">ReLAP: Latent Action Pretraining through Recurrent Video Prediction in JEPA Space</a> · <a href="./robot-vlm/摘要.md#p-2611.22077">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.21607">ScaleVLA: Scaling Vision-Language-Action Models to 552 Billion Parameters</a> · <a href="./robot-vlm/摘要.md#p-2611.21607">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.21183">Seeing Isn&#x27;t Resolving: Visual and Linguistic Disambiguation with Conversational Grounding</a> · <a href="./robot-vlm/摘要.md#p-2611.21183">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.20765">STA: A Split Temporal Adversary Method for Evaluating Robustness of Multimodal RL-based Driving Policies</a> · <a href="./robot-vlm/摘要.md#p-2611.20765">摘要</a></td></tr>
<tr><td>2026.11.16</td><td><a href="https://arxiv.org/pdf/2611.18026">A Generalizable Approach to Safety-Aware Robotic Behavior Planning with an Explicit Constraint Space</a> · <a href="./robot-vlm/摘要.md#p-2611.18026">摘要</a></td></tr>
<tr><td>2026.11.15</td><td><a href="https://arxiv.org/pdf/2611.19822">The Flip Test: Video World Models Fail to Learn the World State</a> · <a href="./robot-vlm/摘要.md#p-2611.19822">摘要</a></td></tr>
<tr><td>2026.11.14</td><td><a href="https://arxiv.org/pdf/2611.19138">SuperGlance: Driving at a Glance with a Vision-Language Model</a> · <a href="./robot-vlm/摘要.md#p-2611.19138">摘要</a></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18891">Bring Back Language to Actions: Restoring VLM capabilities in VLA Models via Parameter Merging</a> · <a href="./robot-vlm/摘要.md#p-2611.18891">摘要</a></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18813">RescueVLM: Model-Agnostic Vision-Language Framework for Rescue Drone Imagery</a> · <a href="./robot-vlm/摘要.md#p-2611.18813">摘要</a></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18372">Vision-Language-Action Models: A Life-Cycle Survey of Design, Training and Deployment</a> · <a href="./robot-vlm/摘要.md#p-2611.18372">摘要</a></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18346">VLAN: Vision-Language Accessible Navigation</a> · <a href="https://github.com/InSAI-Lab/VLAN">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.18346">摘要</a></td></tr>
<tr><td>2026.11.13</td><td><a href="https://arxiv.org/pdf/2611.18298">Objectives as Policies: Vision-Language Model Cost Programs for Contact-Rich Manipulation</a> · <a href="https://zihaolu001.github.io/oap-project/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.18298">摘要</a></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.17566">Grounding Object-to-Object Hazard Reasoning into 3D Risk Fields for Task-Conditioned Safety</a> · <a href="./robot-vlm/摘要.md#p-2611.17566">摘要</a></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16727">From Foundation VLM to Versatile Driving VLM: A Triplet Incremental Training Approach</a> · <a href="./robot-vlm/摘要.md#p-2611.16727">摘要</a></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16671">NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning</a> · <a href="https://github.com/Xincheng-Tan/NSDL">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.16671">摘要</a></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.16419">I See What You Want: Decoding Hierarchical Operator Intent from Visual Teleoperation History</a> · <a href="./robot-vlm/摘要.md#p-2611.16419">摘要</a></td></tr>
<tr><td>2026.11.12</td><td><a href="https://arxiv.org/pdf/2611.11854">Decoupled Asynchronous System for Humanoids (DASH): Latency-Agnostic Scaling of Vision-Language-Action Models for Humanoid Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.11854">摘要</a></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.15964">COMBS: Concealed Object Multi-modal Bayesian Search</a> · <a href="./robot-vlm/摘要.md#p-2611.15964">摘要</a></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.15490">ActionCodec2: A Streaming Action Tokenizer</a> · <a href="https://zibindong.github.io/actioncodec2-page/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.15490">摘要</a></td></tr>
<tr><td>2026.11.11</td><td><a href="https://arxiv.org/pdf/2611.15093">Decide Before You Move: Diffusion-Generated Search Reference for Zero-Shot Open-Vocabulary Object Navigation in Semi-Static Environments</a> · <a href="./robot-vlm/摘要.md#p-2611.15093">摘要</a></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.13903">Persistent Metric-Semantic Maritime Scene Memory from Open-Vocabulary 3D Scene Graphs</a> · <a href="./robot-vlm/摘要.md#p-2611.13903">摘要</a></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.13685">Ego Guidance: Enhancing Robot Policy Learning with Action-Free Human Egocentric Videos</a> · <a href="./robot-vlm/摘要.md#p-2611.13685">摘要</a></td></tr>
<tr><td>2026.11.10</td><td><a href="https://arxiv.org/pdf/2611.13669">A computational framework for understanding embodied plans</a> · <a href="./robot-vlm/摘要.md#p-2611.13669">摘要</a></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.13039">Robo-MLT: Dual-System Robotic Manipulation for Long-Horizon Medical Laboratory Tasks</a> · <a href="./robot-vlm/摘要.md#p-2611.13039">摘要</a></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.11856">DeltaForge: A Post-hoc Mixture-of-Experts VLA for Multi-Domain Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2611.11856">摘要</a></td></tr>
<tr><td>2026.11.09</td><td><a href="https://arxiv.org/pdf/2611.09794">Seeing What Execution Needs: Benchmarking Task-Conditioned Actionable Spatial Belief for Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.09794">摘要</a></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.13000">PhysMoE: Fast Spatial Grounding with Single-Token Coordinate Representation in Modality-Decoupled VLMs</a> · <a href="./robot-vlm/摘要.md#p-2611.13000">摘要</a></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11665">HINT-VLM: Humanoid Interactive Navigation over Rough Terrain with Embodiment-Grounded Vision-Language Model</a> · <a href="./robot-vlm/摘要.md#p-2611.11665">摘要</a></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11148">MOSU2: Long-range Navigation System with Multi-modal Scene Understanding</a> · <a href="https://jinggm.github.io/mosu2/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.11148">摘要</a></td></tr>
<tr><td>2026.11.08</td><td><a href="https://arxiv.org/pdf/2611.11087">SoftPAT3D: Physics-Augmented Text-to-3D Scene Generation with Deformables</a> · <a href="./robot-vlm/摘要.md#p-2611.11087">摘要</a></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2611.10819">Selective Cooperative Perception via Blind Spot Reasoning and Agentic Dialogue with Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2611.10819">摘要</a></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2611.10720">Locating and Repairing Domain Shift in VLM Trajectory Planning</a> · <a href="./robot-vlm/摘要.md#p-2611.10720">摘要</a></td></tr>
<tr><td>2026.11.07</td><td><a href="https://arxiv.org/pdf/2611.10366">CPNav: Calibrated Vision-Language Navigation for Object-Goal Search in Unseen Environments</a> · <a href="https://github.com/practice-lab-ucla/CPnav">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.10366">摘要</a></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.08917">PRISM: Primitive Routing via In-context Skill Mixing for Retentive VLA Adaptation</a> · <a href="./robot-vlm/摘要.md#p-2611.08917">摘要</a></td></tr>
<tr><td>2026.11.06</td><td><a href="https://arxiv.org/pdf/2611.08914">HomeLoop: A Simulation Framework and Benchmark for Robot-IoT Coordination in Everyday Domestic Assistance and Safety</a> · <a href="./robot-vlm/摘要.md#p-2611.08914">摘要</a></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08449">VFlash: Fast, Accurate Visual Planning via Flash Primitive Decoding</a> · <a href="./robot-vlm/摘要.md#p-2611.08449">摘要</a></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08308">RM-VLM: From Natural-Language Task Descriptions to Vision-Grounded Reward Machines</a> · <a href="./robot-vlm/摘要.md#p-2611.08308">摘要</a></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08039">HITCH: Teaching a Vision-Language Model to Operate a Humanoid through a Whole-Body Harness</a> · <a href="./robot-vlm/摘要.md#p-2611.08039">摘要</a></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07679">PhySA: Decoupling Aesthetic and Physical Rewards for Humanoid Locomotion</a> · <a href="./robot-vlm/摘要.md#p-2611.07679">摘要</a></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07532">Semantics-to-Contact: A Stagewise Framework for Robust Contact-Rich Manipulation</a> · <a href="https://edem-ai.github.io/S2C/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.07532">摘要</a></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07513">Concertina: Embodying Manipulation and Cognition in One Diffusion Vision-Language Model</a> · <a href="https://github.com/lose4578/Concertina">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.07513">摘要</a></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.07417">MessyNav: Zero-Shot Navigation via Manipulation in Messy Environments</a> · <a href="./robot-vlm/摘要.md#p-2611.07417">摘要</a></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06881">VABAR: A Variational Automation Benchmark for Agentic Robotics</a> · <a href="./robot-vlm/摘要.md#p-2611.06881">摘要</a></td></tr>
<tr><td>2026.11.04</td><td><a href="https://arxiv.org/pdf/2611.06447">$A^3$-VLA: Automatic Perception-Guided Attention Alignment for Robot Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.06447">摘要</a></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05567">MESA: An Evaluation Framework for Compositional, Semantic, and Spatial Generalization in Robotics</a> · <a href="https://pairlab.github.io/MESA">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.05567">摘要</a></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05368">GUILD: Guided Iterative Data Collection for Imitation Learning</a> · <a href="./robot-vlm/摘要.md#p-2611.05368">摘要</a></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05249">Should the Action Expert Train the VLM? Action-Token Supervision and Gradient Routing in Mixture-of-Transformer VLAs</a> · <a href="./robot-vlm/摘要.md#p-2611.05249">摘要</a></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05155">Asynchronous Robot Policies</a> · <a href="./robot-vlm/摘要.md#p-2611.05155">摘要</a></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05129">WayTrace: A Map-to-Language-to-Trace Hierarchy for Embodied Urban Navigation</a> · <a href="./robot-vlm/摘要.md#p-2611.05129">摘要</a></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04972">Caging Vision-Language Navigation for Legged Robots via Barrier-Certified Safety Architecture</a> · <a href="./robot-vlm/摘要.md#p-2611.04972">摘要</a></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.04708">CLARA: A Cognitively-Driven Clarification Framework for Grounding Ambiguous Requests</a> · <a href="./robot-vlm/摘要.md#p-2611.04708">摘要</a></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03937">FlowBench: Counterfactual Imagination Training for Spatial Intelligence</a> · <a href="https://github.com/liuyifan22/FlowBench">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.03937">摘要</a></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03622">D&amp;A: Decoupling Description and Assessment Enables VLMs as Zero-Shot Robotic Reward Models</a> · <a href="./robot-vlm/摘要.md#p-2611.03622">摘要</a></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03584">TAMPAgent: Agentic Belief-Space Planning for Mobile Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.03584">摘要</a></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03268">VerifLM: Physically Verified Image-Edit-Guided Goal Pose Generation for Robotic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.03268">摘要</a></td></tr>
<tr><td>2026.11.02</td><td><a href="https://arxiv.org/pdf/2611.03125">SurgPace: Complexity-Aware Progressive Distillation for Surgical Multimodal Large Language Models</a> · <a href="https://github.com/hezhicheng2002/SurgPace">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.03125">摘要</a></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.02056">Do Embodied VLMs Actually Use Their Scene-Graph Memory?</a> · <a href="./robot-vlm/摘要.md#p-2611.02056">摘要</a></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.01663">GatedVLA with Camera-Based Emergency Braking: AlpaSim E2E Closed Loop Challenge Technical Report</a> · <a href="./robot-vlm/摘要.md#p-2611.01663">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-10">2026-10 · 160 篇</h2>

[展开本月摘要 · 160 篇](./robot-vlm/摘要.md#m-2026-10)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.01215">Vision-Language Models Are Joint Denoisers in Robotic Action Generation</a> · <a href="./robot-vlm/摘要.md#p-2611.01215">摘要</a></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.01112">Auriga Technical Report: A Task-Agnostic Agent Harness for Zero-Shot Embodied Manipulation</a> · <a href="https://github.com/lose4578/Auriga">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.01112">摘要</a></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.01067">Ripple: Deadline-Aware CPU-GPU Sharing for Embodied Inference</a> · <a href="./robot-vlm/摘要.md#p-2611.01067">摘要</a></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.01011">Leap-VLA: High-Rate Robot Control from a Low-Rate VLM Backbone</a> · <a href="./robot-vlm/摘要.md#p-2611.01011">摘要</a></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.00513">WorldSketch: Sketching World Models for Zero-Shot Mobile Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2611.00513">摘要</a></td></tr>
<tr><td>2026.10.31</td><td><a href="https://arxiv.org/pdf/2611.00499">Knowing Where to Look: Interactive Object Search via Spatial-Semantic Fusion</a> · <a href="https://skymanaditya1.github.io/objsearch-website/">代码</a> · <a href="./robot-vlm/摘要.md#p-2611.00499">摘要</a></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41844">SketchMate: Agentic Geometric Reasoning for Zero-Shot Precision Insertion</a> · <a href="./robot-vlm/摘要.md#p-2610.41844">摘要</a></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41377">MolmoSpaces-CommonSense: Evaluating Commonsense in Robotic Manipulation Policies</a> · <a href="https://github.com/allenai/molmospaces">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.41377">摘要</a></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2610.41216">TinyAstral: Transferring Self-Evolving Harnesses to Tiny Generalist Manipulation Agents</a> · <a href="./robot-vlm/摘要.md#p-2610.41216">摘要</a></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.40799">CaPtain: A Pipeline for Post-Training Code-as-Policy Robot Agents</a> · <a href="./robot-vlm/摘要.md#p-2610.40799">摘要</a></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39798">Surrogate Uncertainty for Black-box Visual Grounding</a> · <a href="./robot-vlm/摘要.md#p-2610.39798">摘要</a></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39543">From Reasoning to Action: Consequence-Grounded Alignment for Vision-Language-Action Models</a> · <a href="https://onlyxingxingzyx.github.io/CoRAct/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.39543">摘要</a></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39528">PRIME W0: Physical Priors from World Models for Embodied Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.39528">摘要</a></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39416">Decoding Geometry, Not Tokens: Efficient VLMs for Robot Affordance and Trajectory Prediction</a> · <a href="./robot-vlm/摘要.md#p-2610.39416">摘要</a></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38993">Open-World Object Motion Anticipation via Meta-Learned Semantic Adaptation</a> · <a href="./robot-vlm/摘要.md#p-2610.38993">摘要</a></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38508">SaiVLA-JEPA: Evaluating Future Latent Prediction in JEPA-Conditioned VLA Control</a> · <a href="./robot-vlm/摘要.md#p-2610.38508">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37619">Perceiving and Predicting Dynamic Sports: Spatiotemporal Intelligence in Vision Models for Egocentric Tennis Video</a> · <a href="./robot-vlm/摘要.md#p-2610.37619">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37533">Which Hand Was Late? Diagnosis for Robot Failure Recovery in Bimanual Tool Use</a> · <a href="./robot-vlm/摘要.md#p-2610.37533">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37518">World Dreamer v5-lite: A Multi-Robot World Action Model with One Dreamer</a> · <a href="./robot-vlm/摘要.md#p-2610.37518">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.37219">Vision-Language-Action or World-Action? Just Action Models</a> · <a href="https://y0uroy.github.io/JAM">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.37219">摘要</a></td></tr>
<tr><td>2026.10.27</td><td><a href="https://arxiv.org/pdf/2610.35817">Pretraining Knows What, Simulation Teaches How: Compositional Generalization in a Sim-Trained Robot Agent</a> · <a href="./robot-vlm/摘要.md#p-2610.35817">摘要</a></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.36011">E0.5: From Reconstructive to Future-Predictive 3D Foundations for Robotic World-Action Modeling</a> · <a href="./robot-vlm/摘要.md#p-2610.36011">摘要</a></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35687">TrySee: Modular Perception-Enhanced VLM Grounding for Closed-Loop Robot Task Planning in Specialized Domains</a> · <a href="./robot-vlm/摘要.md#p-2610.35687">摘要</a></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.35629">From Language to Drives: A Multimodal Framework for Aligning Autonomous Robots with Human Purposes</a> · <a href="./robot-vlm/摘要.md#p-2610.35629">摘要</a></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.34674">Benchmarking Obstacle-Conditioned Safety in Household Robot Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.34674">摘要</a></td></tr>
<tr><td>2026.10.26</td><td><a href="https://arxiv.org/pdf/2610.34663">Video World Models Need Predictable Latents</a> · <a href="./robot-vlm/摘要.md#p-2610.34663">摘要</a></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34151">Execution Logs Sway VLM Judges of Robot Progress</a> · <a href="./robot-vlm/摘要.md#p-2610.34151">摘要</a></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34051">Behavior Spatial Benchmark: Evaluating Spatial Understanding for Robotics</a> · <a href="https://arielchen07.github.io/behavior-spatial/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.34051">摘要</a></td></tr>
<tr><td>2026.10.25</td><td><a href="https://arxiv.org/pdf/2610.34028">Explaining Navigation Decisions: Stage-Aware Visual Attribution for Vision-Language Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.34028">摘要</a></td></tr>
<tr><td>2026.10.24</td><td><a href="https://arxiv.org/pdf/2610.33807">RoboWorM: Evaluating Movement Realism, Consistency and Acceleration Affects in Embodied Video World Models</a> · <a href="./robot-vlm/摘要.md#p-2610.33807">摘要</a></td></tr>
<tr><td>2026.10.24</td><td><a href="https://arxiv.org/pdf/2610.33778">RoboReason: Boosting Robotics-Relevant VLM Reasoning Through Scalable Data Generation</a> · <a href="./robot-vlm/摘要.md#p-2610.33778">摘要</a></td></tr>
<tr><td>2026.10.24</td><td><a href="https://arxiv.org/pdf/2610.33718">RoboJev: An Open Vision-Language Judge for Robot Success Detection</a> · <a href="./robot-vlm/摘要.md#p-2610.33718">摘要</a></td></tr>
<tr><td>2026.10.24</td><td><a href="https://arxiv.org/pdf/2610.33705">Open-World Law-to-Action: Vision-Language Priors and Touch for Parts with Hidden Physics</a> · <a href="./robot-vlm/摘要.md#p-2610.33705">摘要</a></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32776">Predictive Long-Horizon Progress Modeling with Action-Aware Quantification</a> · <a href="./robot-vlm/摘要.md#p-2610.32776">摘要</a></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32596">OWLS: Open-world Language-conditioned Speed Fields for Zero-Shot Rover Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.32596">摘要</a></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32559">UAV-SwarmAgent: Scalable Multi-UAV Reconnaissance and Task Allocation via Code Generation and Vision-Language Reasoning</a> · <a href="./robot-vlm/摘要.md#p-2610.32559">摘要</a></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32348">LogLook: Execution-Grounded Memory for Frontier-Model Robot Planners</a> · <a href="./robot-vlm/摘要.md#p-2610.32348">摘要</a></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32208">Do VLAs Know They Will Fail? Interpretable Success and Failure Patterns in Physical AI Systems</a> · <a href="./robot-vlm/摘要.md#p-2610.32208">摘要</a></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.31670">Sensorimotor Alignment: A Platonic Proxy for Embodied Policy Success</a> · <a href="./robot-vlm/摘要.md#p-2610.31670">摘要</a></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31835">SAGE: A hybrid vision-language and geometry framework for work-zone pathway prediction under temporary traffic control</a> · <a href="https://hhjj233.github.io/SAGE-page/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.31835">摘要</a></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31613">Progress Probes $P^2$: Lightweight Runtime Monitoring for Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2610.31613">摘要</a></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31494">AgentVQA: A Unified Benchmark for Agentic Visual Understanding</a> · <a href="./robot-vlm/摘要.md#p-2610.31494">摘要</a></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30994">TRACE: Traversability-aware Reactive Navigation via VLM-driven Adaptive Constraints Estimation</a> · <a href="./robot-vlm/摘要.md#p-2610.30994">摘要</a></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30732">SmolVLA-MoE: Sparse Mixture-of-Experts for Efficient Multi-Task Robotic Manipulation</a> · <a href="https://github.com/dudu435/smolvla-moe">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.30732">摘要</a></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.30540">Motion Retargeting with Spatiotemporal Preferences for Humanoid Loco-Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.30540">摘要</a></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.30478">Externalise the Memory: A Pre-Registered Study of Where an Embodied Agent&#x27;s Experience Should Live</a> · <a href="./robot-vlm/摘要.md#p-2610.30478">摘要</a></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29866">GeoMem-VLA: Internalizing 3D Scene Understanding into Temporal Memory for Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2610.29866">摘要</a></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29761">OMAR: Open-World Multi-Attribute Reasoning for Scene-Conditioned Shelf Organization</a> · <a href="./robot-vlm/摘要.md#p-2610.29761">摘要</a></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29716">Reconstruction-Augmented Visuomotor Pre-Training of 3D-Grounded Bimanual Dexterity from RGB-Only Human Videos</a> · <a href="./robot-vlm/摘要.md#p-2610.29716">摘要</a></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29560">From VLM Planners to Robotic Agents: Self-Evolving Harnesses for History-Dependent Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.29560">摘要</a></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29329">Plan First, Act Later: Streaming Reasoning for Executable Memory in Robot Control</a> · <a href="https://qinghangliu.github.io/pal-webpage/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.29329">摘要</a></td></tr>
<tr><td>2026.10.21</td><td><a href="https://arxiv.org/pdf/2610.29244">Failure Modes of Vision-Language Models for Human Activity Understanding in Thermal HRI</a> · <a href="./robot-vlm/摘要.md#p-2610.29244">摘要</a></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28626">UniWALM: Unified World Action Language Model for Embodied Robot Control</a> · <a href="./robot-vlm/摘要.md#p-2610.28626">摘要</a></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28523">VLM-Guided Contact Retargeting and Generative Partner Modeling for Humanoid-Human Interaction</a> · <a href="./robot-vlm/摘要.md#p-2610.28523">摘要</a></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.28476">CLOSER: Evidence-Aware Active Visual Verification for Embodied Object-Goal Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.28476">摘要</a></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27917">EventSync: Event-Driven Memory Updates for History-Dependent Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.27917">摘要</a></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27794">Multi-View Latent Action Pretraining for Cross-Embodiment Robot Learning from Videos</a> · <a href="https://learnsyslab.github.io/multiview_latent_action_pretraining/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.27794">摘要</a></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27756">Give the Model a Finger: Developmentally Aligned Evaluation of Counting in Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2610.27756">摘要</a></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.27496">Evaluating Social Reasoning in Embodied Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2610.27496">摘要</a></td></tr>
<tr><td>2026.10.20</td><td><a href="https://arxiv.org/pdf/2610.25927">CondenseVLA: Learnable History Condensation for Efficient Multi-Frame VLA</a> · <a href="https://github.com/FeiyangHong/CondenseVLA">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.25927">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.27277">What Would Removing This Corruption Change? Failure Attribution for Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2610.27277">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.27104">LVMem: Image-Augmented Memory for Long-Horizon Question Answering</a> · <a href="./robot-vlm/摘要.md#p-2610.27104">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.27003">Replan for Error Recovery: Training Embodied VLMs through Verifiable Interaction with Action-Grouped Turn-GSPO</a> · <a href="./robot-vlm/摘要.md#p-2610.27003">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26848">Where is Physical RSI capability from? An Observational Scaling Law of LLM-as-policy</a> · <a href="./robot-vlm/摘要.md#p-2610.26848">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26765">HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.26765">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.26390">Cartender: Verifiable Language-Conditioned Driving by Learning the Drives Not Taken</a> · <a href="./robot-vlm/摘要.md#p-2610.26390">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.25734">Think Densely, Act Sparsely: Latent Expert Cognitive Chains for Vision-Language-Action Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2610.25734">摘要</a></td></tr>
<tr><td>2026.10.19</td><td><a href="https://arxiv.org/pdf/2610.23271">NestedVLA: Learning to Consolidate and Generate Skills for Vision-Language-Action Models</a> · <a href="https://github.com/WanyuGroup/NeurIPS2026-NestedVLA">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.23271">摘要</a></td></tr>
<tr><td>2026.10.18</td><td><a href="https://arxiv.org/pdf/2610.25130">Structure over Reasoning: Unified Zero-Shot Navigation with a Small Vision-Language Model</a> · <a href="./robot-vlm/摘要.md#p-2610.25130">摘要</a></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2610.24801">When Better Policies Leave Harder Failures: Coverage Shift in VLM Success Monitoring</a> · <a href="./robot-vlm/摘要.md#p-2610.24801">摘要</a></td></tr>
<tr><td>2026.10.17</td><td><a href="https://arxiv.org/pdf/2610.24559">SocialCoAct: Enabling and Benchmarking Egocentric Social Co-Action for VLM-Based Humanoid Robots</a> · <a href="./robot-vlm/摘要.md#p-2610.24559">摘要</a></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.24016">CLARO: Clutter Aware Robot Orchestrator for Open-Vocabulary Grasping using VLM Agents</a> · <a href="./robot-vlm/摘要.md#p-2610.24016">摘要</a></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23841">StopWatch: Goal Grounding for Object-goal Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.23841">摘要</a></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23479">HexaShell: A Thin Harness for Exploring the Limits of VLM Agents as Robot Coding Agents</a> · <a href="https://github.com/HexaFuture/HexaShell">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.23479">摘要</a></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.23334">LAW: Unifying Language, Action, and World Modeling for Agentic Physical Intelligence</a> · <a href="./robot-vlm/摘要.md#p-2610.23334">摘要</a></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.22951">MambaAct: Efficient Mamba Action Experts for Flow-Matching Vision-Language-Action Models</a> · <a href="https://github.com/giakhuyendihoc/MambaAct">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.22951">摘要</a></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.22822">VISTA: A Multimodal Egocentric Benchmark for Goal-Oriented Perception and Assistance to Blind and Low-Vision Users</a> · <a href="./robot-vlm/摘要.md#p-2610.22822">摘要</a></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22363">Perceive, Predict, and Plan: a Unified World Action Model for Egocentric Dexterous Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.22363">摘要</a></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.22178">REKI: Registering Knowledge in VLAs</a> · <a href="https://github.com/kyutai-labs/reki">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.22178">摘要</a></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21922">TS-WAM: Temporal Latent Actions and World-Action Coupling for Vision-Language Robot Control</a> · <a href="./robot-vlm/摘要.md#p-2610.21922">摘要</a></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21621">SPEAR: Selective Preference Elicitation with Adaptive Rewards for VLM-Guided Robotic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.21621">摘要</a></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21450">X-Fly: Learning to Reach and Stop in Full-Chunk Aerial Vision-Language Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.21450">摘要</a></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21389">Fast-VLA: You Only Think Once for Robot Manipulation</a> · <a href="https://garfield-kh.github.io/FastVLA">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.21389">摘要</a></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21211">An Agentic Framework for Proactive Robots with Procedural Assistance Memory</a> · <a href="https://davian-robotics.github.io/PAM/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.21211">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20750">Causal Analysis of Robot Foundation Models Enables Efficiency Gains</a> · <a href="./robot-vlm/摘要.md#p-2610.20750">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20560">PhySGA: A Physics-Space Grounded Agentic Framework for Generalizable and Interactive 3D Composition</a> · <a href="./robot-vlm/摘要.md#p-2610.20560">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20223">ObjDream: Guiding Vision-Language-Action Models with Object-Level Understanding and Future State Prediction</a> · <a href="./robot-vlm/摘要.md#p-2610.20223">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.20121">HM3D-M3: A Benchmark for Multi-Agent, Multi-Modal, Multi-Object Goal Navigation</a> · <a href="https://robo-lavira.github.io/hm3d-m3/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.20121">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19825">What Matters for World Modeling in Vision-Language-Action Models?</a> · <a href="https://dylanmqs.github.io/WM-in-VLAs/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.19825">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19635">Eye, Robot: Learning Expressive Gaze Dynamics via a VLM-Guided Transformer-VAE</a> · <a href="./robot-vlm/摘要.md#p-2610.19635">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19594">RoboSpan: Learning Modular Coordination Policies for High-DoF Whole-Body Mobile Manipulation with Teleoperation</a> · <a href="./robot-vlm/摘要.md#p-2610.19594">摘要</a></td></tr>
<tr><td>2026.10.14</td><td><a href="https://arxiv.org/pdf/2610.19330">NavAble: A Large-Scale Dataset and Synthetic Data Generation Pipeline for Blind Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.19330">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18568">WAVE-0: Bridging VLA Policies and WAMs with Lightweight Latent Future Prediction</a> · <a href="./robot-vlm/摘要.md#p-2610.18568">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18548">Behavioural self-monitoring for autonomous earth observation agents: The attribute reliability monitor (ARM)</a> · <a href="./robot-vlm/摘要.md#p-2610.18548">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18478">MemoryVLN: From Ego-Aware Memory Representation to Cross-Context Memory Reuse in Vision-Language Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.18478">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18321">CoSMO: Conformal Semantic Mapping for Open-World Safe Robot Navigation</a> · <a href="https://yangming911.github.io/cosmo-page/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.18321">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.18123">MARTS: A Modular Agricultural Robot for Targeted Spraying of Diseased Tomato Plants in Greenhouses</a> · <a href="./robot-vlm/摘要.md#p-2610.18123">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17903">DriveWLA: Unifying Future Dynamics and Scene Semantics through World-Language-Action Modeling for Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2610.17903">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17802">Beyond the End-Effector: Learning Whole-Arm Contact Manipulation from Human Demonstrations</a> · <a href="./robot-vlm/摘要.md#p-2610.17802">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17651">Code2Worlds-2: Physically Plausible Agent Harness for Embodied World Simulation</a> · <a href="./robot-vlm/摘要.md#p-2610.17651">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17630">From Pixels to Executable Physics: Behavior-Grounded World Models for Embodied Action Consequence Prediction</a> · <a href="./robot-vlm/摘要.md#p-2610.17630">摘要</a></td></tr>
<tr><td>2026.10.13</td><td><a href="https://arxiv.org/pdf/2610.17593">Training Generalist Navigation Policies via Action Self-Distillation</a> · <a href="./robot-vlm/摘要.md#p-2610.17593">摘要</a></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.17350">Can a Frontier VLM Serve as a Robot Policy for Memory-Dependent Manipulation?</a> · <a href="https://github.com/jackbjed/embodied-astra-robomme">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.17350">摘要</a></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.17326">Evaluating Long-Horizon Robot Planning under Uncertainty</a> · <a href="./robot-vlm/摘要.md#p-2610.17326">摘要</a></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.17089">Interactive Navigation Beyond Reachability: Benchmark and Agentic Framework</a> · <a href="./robot-vlm/摘要.md#p-2610.17089">摘要</a></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16793">ViewStruct: View-Grounded Articulation and Connectivity Inference</a> · <a href="./robot-vlm/摘要.md#p-2610.16793">摘要</a></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16355">PINT: A Unified Model with Shared Predictive Intent for Robot Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.16355">摘要</a></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13849">HorizonNav: Geometry-Guided Video Diffusion for Anticipatory 3D Robot Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.13849">摘要</a></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13117">Forward Dynamics Models</a> · <a href="./robot-vlm/摘要.md#p-2610.13117">摘要</a></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.12957">JoyInside-VLM-Agent: Product-Conditioned Multimodal Policy Learning for Embodied Agents</a> · <a href="./robot-vlm/摘要.md#p-2610.12957">摘要</a></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.12832">VLMs are Native Action Models: Unleashing the Manipulation Capabilities of VLMs with Explicit Action-Space Grounding</a> · <a href="./robot-vlm/摘要.md#p-2610.12832">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12793">Gamma: Grounded Multi-Agent Memory with Mechanical Audit for Memory-Intensive Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.12793">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12369">Embodied Turing Machines: Stateful Code for Robot Recursive Self-Improvement</a> · <a href="./robot-vlm/摘要.md#p-2610.12369">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12157">Instance-anchored interaction evidence: Grounding robot plans in human pointing and handling</a> · <a href="https://github.com/WeiZhou96/iae-watchact">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.12157">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.12007">REACT: Rolling Denoising and Dual Decoupling for Reactive Robot Control with VLA Models</a> · <a href="./robot-vlm/摘要.md#p-2610.12007">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11622">Learning Language-Conditioned Traversability Representations for Adaptive Visual Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.11622">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11416">Rewiring Semantics, Dynamics, and Control: A Simple yet Effective Action-Centric Tri-Stream Transformer</a> · <a href="./robot-vlm/摘要.md#p-2610.11416">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11248">SimVLA: Zero-Shot Sim-to-Real VLA Learning for Mobile Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.11248">摘要</a></td></tr>
<tr><td>2026.10.08</td><td><a href="https://arxiv.org/pdf/2610.11039">Rendering-Free Lookahead for Question-Guided Active Vision</a> · <a href="./robot-vlm/摘要.md#p-2610.11039">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10912">When Listening Becomes Easier: Scrubbing Visual Cues for Shortcut-Free VLAs</a> · <a href="./robot-vlm/摘要.md#p-2610.10912">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10526">Rephrase Before You Act: Characterizing and Mitigating Language Sensitivity in Vision-Language-Action Models</a> · <a href="https://sttawm.github.io/rephrase-before-you-act">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.10526">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.10178">Do Vision-Language-Action Models Understand Instructions? A Mechanistic Interpretability Study on Language Grounding</a> · <a href="./robot-vlm/摘要.md#p-2610.10178">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09781">End-to-End Autonomous Generation of Human Assembly Plans</a> · <a href="./robot-vlm/摘要.md#p-2610.09781">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09718">YUBI-STAG: Contact and Semantic-Rich Alignment for VLAs via Automated Video-Language Grounding</a> · <a href="./robot-vlm/摘要.md#p-2610.09718">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09683">System Switch: When Should a Fast Decision Model Stop and Think?</a> · <a href="./robot-vlm/摘要.md#p-2610.09683">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09588">Adaptive Code Generation for Controlling Robots</a> · <a href="./robot-vlm/摘要.md#p-2610.09588">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09520">Not All Uncertainty Matters: Simulation-in-the-Loop Fast-Slow Reasoning for Decision-Critical Autonomous Driving System</a> · <a href="./robot-vlm/摘要.md#p-2610.09520">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09496">Sparse Feature Policy Unlearning Mitigates State Hallucination in Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2610.09496">摘要</a></td></tr>
<tr><td>2026.10.07</td><td><a href="https://arxiv.org/pdf/2610.09451">TempoBridge: Language-Guided Tempo Control for Vision-Language-Action Policies</a> · <a href="./robot-vlm/摘要.md#p-2610.09451">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.09228">Co-Evolving Robot Orchestrators and Policies through Deployment</a> · <a href="./robot-vlm/摘要.md#p-2610.09228">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08784">PEARS: Physical-Prior-Guided Efficient Adaptation via Failure Reasoning and Diffusion Steering for Tactile Manipulation</a> · <a href="https://song-kun.github.io/pears">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.08784">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08425">MIM-VLA: Learning Physical Interaction Representations from Gripper Motor Feedback</a> · <a href="./robot-vlm/摘要.md#p-2610.08425">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08344">Event-Driven Proactive Robot Assistance through Vision-Language Reasoning</a> · <a href="./robot-vlm/摘要.md#p-2610.08344">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08183">Compact Robot Policies Need Fine-Grained Visual Representations</a> · <a href="https://corp-policy.github.io/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.08183">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08162">The Failure Is in the Readout: Fine-Grained Emotion Recognition Benchmarks Measure Elicitation, Not Perception</a> · <a href="./robot-vlm/摘要.md#p-2610.08162">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.08003">Reactive Task-Oriented Robot-Human Handovers via Generative Hypothesis Selection</a> · <a href="./robot-vlm/摘要.md#p-2610.08003">摘要</a></td></tr>
<tr><td>2026.10.06</td><td><a href="https://arxiv.org/pdf/2610.07621">TacZero: Training-Free Peg Insertion Using a General-Purpose Vision-Language Model with Tactile Feedback</a> · <a href="./robot-vlm/摘要.md#p-2610.07621">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07192">Sim-to-Real Transfer of Vision-Language Navigation in Continuous Environments Using an Ackermann-Steered Mobile Robot</a> · <a href="./robot-vlm/摘要.md#p-2610.07192">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07081">Demo: Vision-Language Model-Guided Online Calibration of an Electromagnetic Digital Twin</a> · <a href="./robot-vlm/摘要.md#p-2610.07081">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.06510">MarvisNav: Making Memory Visible on Route Choices for Zero-Shot Object Navigation</a> · <a href="https://wangjincheng1998.github.io/MarvisNav/}">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.06510">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.06280">Future Anchored Verification and Online Recovery for World Action Models</a> · <a href="./robot-vlm/摘要.md#p-2610.06280">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.06078">Do VLAs Understand and Adapt to the Objects They Handle, or Simply Replay Learned Behaviors?</a> · <a href="./robot-vlm/摘要.md#p-2610.06078">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.05818">What the Guard Misses, the Robot Executes: Implied Harm in VLA Instructions</a> · <a href="./robot-vlm/摘要.md#p-2610.05818">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.05664">StageVLN: Spatial and Trajectory Auxiliary Guidance for Efficient Vision-Language Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.05664">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.05637">Visual Grounding Safety in Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2610.05637">摘要</a></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.03187">Lightweight and Resource-Efficient Perception for Robotic Guide Dogs</a> · <a href="./robot-vlm/摘要.md#p-2610.03187">摘要</a></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05418">EvoMem-VLA: State-Evolution Memory for Long-Horizon Robot Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.05418">摘要</a></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05414">RMMBench: A Comprehensive Benchmark for Robotic Mobile Manipulation</a> · <a href="https://mxxq-stack.github.io/rmmbench-project/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.05414">摘要</a></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05273">When and What to Prune? Stage-Aware Visual Token Pruning for Efficient VLA</a> · <a href="./robot-vlm/摘要.md#p-2610.05273">摘要</a></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.05025">Triggering Generalist Reasoning via Predictive Uncertainty for Dual-System VLA</a> · <a href="./robot-vlm/摘要.md#p-2610.05025">摘要</a></td></tr>
<tr><td>2026.10.04</td><td><a href="https://arxiv.org/pdf/2610.04916">PreAct-Nav: Agentic Reasoning Before Action for Urban Navigation</a> · <a href="./robot-vlm/摘要.md#p-2610.04916">摘要</a></td></tr>
<tr><td>2026.10.03</td><td><a href="https://arxiv.org/pdf/2610.04301">EnvDreamer: Large-Scale Multimodal-to-Environment Generation for Embodied AI</a> · <a href="./robot-vlm/摘要.md#p-2610.04301">摘要</a></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.03476">MobiAgent: Dual-Loop Recursive Policy Self-Improvement for Long-Horizon Mobile Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2610.03476">摘要</a></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.02765">Localized Conformal Safety Monitoring with Vision-Language Models for Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2610.02765">摘要</a></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02161">DuoMind: Enabling Distributed Multi-Robot Coordination with Semantic Communication</a> · <a href="./robot-vlm/摘要.md#p-2610.02161">摘要</a></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.02054">UniWAM: Unified World-Action Model</a> · <a href="./robot-vlm/摘要.md#p-2610.02054">摘要</a></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.01939">Fewer Tokens, Better Action: GPT-6 Astra Robot Agents with 14% Higher Success Rate but 65% Fewer Tokens</a> · <a href="./robot-vlm/摘要.md#p-2610.01939">摘要</a></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.00855">Lang3DSeg: Annotation-Free Open-Vocabulary 3D Segmentation with Point Transformers</a> · <a href="./robot-vlm/摘要.md#p-2610.00855">摘要</a></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2610.00854">Are Frontier VLM Agents Ready to Be Robot Generalists? An Empirical Study with the Embodied Agent Arena</a> · <a href="./robot-vlm/摘要.md#p-2610.00854">摘要</a></td></tr>
<tr><td>2026.10.01</td><td><a href="https://arxiv.org/pdf/2609.40245">STARS: From Spatiotemporal Dynamics to Social Representations in Human-Robot Interaction</a> · <a href="https://larg.github.io/stars">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.40245">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-09">2026-09 · 158 篇</h2>

[展开本月摘要 · 158 篇](./robot-vlm/摘要.md#m-2026-09)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2610.02247">Toward Controlling Biology with Language:Offline Learning of Prompt-Conditioned Interventions for Cells, Organoids, and Biobots</a> · <a href="./robot-vlm/摘要.md#p-2610.02247">摘要</a></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2610.00613">Spatial Strategies, Not Actions: Vector-Quantized Geodesics as Tools for LLM-Driven Agents</a> · <a href="./robot-vlm/摘要.md#p-2610.00613">摘要</a></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2610.00575">Token-World: World Modeling in Vision-Language Model Token Space for Robot Manipulation</a> · <a href="https://chuyaofu.github.io/Token-World/">代码</a> · <a href="./robot-vlm/摘要.md#p-2610.00575">摘要</a></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39665">ChronoGraph: Functional 4D Scene Graphs with Vision-Language Models for Interaction Understanding and Grounded Planning</a> · <a href="./robot-vlm/摘要.md#p-2609.39665">摘要</a></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39600">GroundAnything: Reconciling Parallel Decoding with Precise Visual Grounding at Flash Speed</a> · <a href="./robot-vlm/摘要.md#p-2609.39600">摘要</a></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.39153">Concurrent Semantic Search and Mission Execution for LTL Missions in Unknown Environments</a> · <a href="./robot-vlm/摘要.md#p-2609.39153">摘要</a></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38971">Refusals That Bend: Measuring and Predicting Task Malleability in Embodied VLM Planners</a> · <a href="./robot-vlm/摘要.md#p-2609.38971">摘要</a></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38966">Video2SwimFish: An Automated Pipeline for Reconstructing Controllable Fish Models and Biological Locomotion from Real Fish Videos</a> · <a href="https://hangongchen.github.io/video2swimfish-web/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.38966">摘要</a></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38948">DrivingBench: Can Vision-Language Models Drive a Toyota Corolla?</a> · <a href="./robot-vlm/摘要.md#p-2609.38948">摘要</a></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.37583">RoboHarn-Evo: Evolving Hierarchical Physical Knowledge for Self-Improving Robotic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.37583">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38078">MotorMind: Scaffolding General Vision Language Models for Zero-Shot Robot Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.38078">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.38057">EVO-WAM: Evolving World Action Models through Video-Action Verification</a> · <a href="https://evo-wam.github.io/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.38057">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37871">ExceptionDrive: A Planning-Oriented Counterfactual Corner-Case Benchmark for Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2609.37871">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37681">ProAct-VLM: Pre-Failure Vision-Language Task Replanning with Continuous Perception Feedback</a> · <a href="https://github.com/moured/ProAct-VLM">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.37681">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.37519">Video2STL: Grounding VLM-Generated Temporal Specifications for Robot Learning</a> · <a href="https://video2stl.github.io/}{video2stl}">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.37519">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36875">S4VY: Segment Anything in Feed-Forward 4D Visual Geometry</a> · <a href="./robot-vlm/摘要.md#p-2609.36875">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36808">Spotter: Let the Embodied Model Lead, and the VLM Reflect for It</a> · <a href="https://github.com/zqc3117/Spotter">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.36808">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36691">Video2Skill: From Streaming Experience to Reusable Embodied Skills</a> · <a href="./robot-vlm/摘要.md#p-2609.36691">摘要</a></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36605">RoboChrono: A Real Robot Benchmark for Streaming Task Understanding</a> · <a href="./robot-vlm/摘要.md#p-2609.36605">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.36171">SkillWeaver: Agentic Exploration over Neural Interaction Skills for Scalable Robot Data Generation</a> · <a href="./robot-vlm/摘要.md#p-2609.36171">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35652">MM-ABC: Towards Generalist Mobile Manipulation via Seeing, Coordinating and Imagining</a> · <a href="./robot-vlm/摘要.md#p-2609.35652">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.35032">JRDB-AVR: An Active Visual Reasoning Benchmark for Embodied Agents in Real-World Environments</a> · <a href="https://github.com/ControlNet/JRDB-AVR">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.35032">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34792">D$^2$-VLA: Dual-Memory Dual-Frequency Vision-Language-Action Model For Long Dynamic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.34792">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34759">PanoVLN: Towards Effective Panoramic Vision-and-Language Navigation</a> · <a href="./robot-vlm/摘要.md#p-2609.34759">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34630">Long Time No See: Benchmarking VLMs for Out-of-Sight Spatiotemporal Reasoning in Egocentric Videos</a> · <a href="./robot-vlm/摘要.md#p-2609.34630">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34554">Where Memory Belongs: Ledger, an Object Ledger for Memory-Augmented VLAs</a> · <a href="./robot-vlm/摘要.md#p-2609.34554">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34484">ARS: Agentic Reward System for Robot Learning</a> · <a href="https://github.com/midea-ai/ars">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.34484">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34384">RoboIRGBench: Benchmarking Implicit Referential Grounding in Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2609.34384">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34356">Predictive Semantic Safety: From Visual Physical Reasoning to Safety-Critical Control</a> · <a href="./robot-vlm/摘要.md#p-2609.34356">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34261">RoboICL: Embodied In-Context Learning with GPT-6 Astra</a> · <a href="https://github.com/Mosi-AI/RoboICL}{https://github.com/Mosi-AI/RoboICL}">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.34261">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34170">RAVEL: Asynchronous Rolling Inference for Flow-Based Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2609.34170">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34145">Beyond Retrieval Relevance: Scene-Grounded Risk Entailment for Vision-Language Driving</a> · <a href="./robot-vlm/摘要.md#p-2609.34145">摘要</a></td></tr>
<tr><td>2026.09.28</td><td><a href="https://arxiv.org/pdf/2609.34061">Quantile Head for Vision-Language-Action Models</a> · <a href="https://github.com/xwangrs/Quantile-Head-for-VLA">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.34061">摘要</a></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33982">Test-Time Spatial Reasoning for Robot Manipulation Using Generative Real-to-Sim</a> · <a href="./robot-vlm/摘要.md#p-2609.33982">摘要</a></td></tr>
<tr><td>2026.09.27</td><td><a href="https://arxiv.org/pdf/2609.33872">Robot-GST: geometry-aware spatial-temporal robot policy representation and evaluation</a> · <a href="./robot-vlm/摘要.md#p-2609.33872">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31507">SatNav: A Scalable Benchmark for Long-Horizon UAV Vision-Language Navigation from Satellite Imagery</a> · <a href="https://eku127.github.io/SatNav/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.31507">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31403">Sorry Robot, Happy Human: Vision-Language Models Read Only One of Two Legible Typographic Layers</a> · <a href="./robot-vlm/摘要.md#p-2609.31403">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31394">InternW0-$Δ$: A World Action Model Bridging Predictive Dynamics and Actions with 20K+ Hours of Open Data</a> · <a href="https://internrobotics.github.io/InternW0-Delta/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.31394">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31364">OpenVAM: Open-World Visual Attention Modeling with VLMs</a> · <a href="./robot-vlm/摘要.md#p-2609.31364">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31337">Representation-Guided Generation and Integration of Executable Programs for Robot Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.31337">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31207">Enabling a Unified Cross-Domain Representation for Two-Finger Gripper Manipulation via Interaction-Centric Modeling</a> · <a href="./robot-vlm/摘要.md#p-2609.31207">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31112">DualManip: Agentic Dynamic Manipulation via Dual-Path Semantic Reasoning and Geometric Adaptation</a> · <a href="https://lichengxi1.github.io/Dualmanip">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.31112">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30833">Fast Plans, Faithful Actions: Closing the Planning-Execution Gap in Hierarchical Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2609.30833">摘要</a></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.30818">Evaluation Is All You Need for Multi-Modal Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2609.30818">摘要</a></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30629">FRESHLATENT: Channel-Aware Latent Adaptation for Resource-Constrained Embodied VLM Perception</a> · <a href="./robot-vlm/摘要.md#p-2609.30629">摘要</a></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.30428">Actively Resolving Contextual Uncertainty for Underspecified Tasks in Natural Language</a> · <a href="https://zacravichandran.github.io/CLUE">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.30428">摘要</a></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29964">World Action Agent: Harnessing VLMs for Robot Manipulation via World Action Rehearsal</a> · <a href="./robot-vlm/摘要.md#p-2609.29964">摘要</a></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29835">Retrieve-to-Localize: Bridging Large Language Models and LiDAR Geometry for Spatial Grounding</a> · <a href="./robot-vlm/摘要.md#p-2609.29835">摘要</a></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29389">Robo-Harness K1: Harnessing Robot-Use Agents via Perception Augmentation</a> · <a href="./robot-vlm/摘要.md#p-2609.29389">摘要</a></td></tr>
<tr><td>2026.09.24</td><td><a href="https://arxiv.org/pdf/2609.29382">Decoupled Early Exits for Task-Dependent Compute Allocation in Flow-Matching VLAs</a> · <a href="./robot-vlm/摘要.md#p-2609.29382">摘要</a></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28851">Looks the Same, Answers Differently: Flip-Direction Steering for Robust Vision-Language Reasoning</a> · <a href="./robot-vlm/摘要.md#p-2609.28851">摘要</a></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28798">OCC4M: Object-Centric 4D Memory for Spatiotemporal Reasoning in Long-Horizon Manipulation</a> · <a href="https://occ4m-sup.github.io/occ4m-supplementary/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.28798">摘要</a></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28314">TANDEM: Task and Motion Planning with As-Needed Demonstrations for Efficient Vision-Language-Action Model Fine-tuning</a> · <a href="./robot-vlm/摘要.md#p-2609.28314">摘要</a></td></tr>
<tr><td>2026.09.23</td><td><a href="https://arxiv.org/pdf/2609.28184">VLMs Can Describe, But Not Measure: Object-Centric Scene Understanding for Robotic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.28184">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.28530">Know Your Body: A Harness for Direct and Self-Improving Robot Control with VLMs</a> · <a href="./robot-vlm/摘要.md#p-2609.28530">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26499">Generalizing Manipulation Skills with a Local Coding Agent</a> · <a href="./robot-vlm/摘要.md#p-2609.26499">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26408">SparseNav: Instruction-conditioned Sparse Semantic Perception for Training-Free Vision-Language Navigation</a> · <a href="./robot-vlm/摘要.md#p-2609.26408">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.26360">Hierarchical Floorplan-Guided Vision-Language Exploration for Embodied Question Answering</a> · <a href="./robot-vlm/摘要.md#p-2609.26360">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25841">Metric-Bench: Exploring In-context Spatial Metric Reasoning in VLMs for Indoor Scenes</a> · <a href="./robot-vlm/摘要.md#p-2609.25841">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25831">Sometimes You Gotta Run Before You Can Walk: Run-then-Walk Scheduling Strategy for VLM Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2609.25831">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25636">RoboFollow: Unveiling the Instruction Following Mirage in Embodied Agents</a> · <a href="https://github.com/AutoLab-SAI-SJTU/RoboFollow">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.25636">摘要</a></td></tr>
<tr><td>2026.09.22</td><td><a href="https://arxiv.org/pdf/2609.25558">HABILIS Brain 0: Geometry-Change Supervision for Vision-Language-Action and Residual Flow Recovery</a> · <a href="./robot-vlm/摘要.md#p-2609.25558">摘要</a></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.25369">Capability-Aware Arbitration for Semantic Intent-Based Shared Control</a> · <a href="./robot-vlm/摘要.md#p-2609.25369">摘要</a></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.25187">X-Planner: Event-Structured Task Planning for Embodied Intelligence</a> · <a href="./robot-vlm/摘要.md#p-2609.25187">摘要</a></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24995">MIGU: Multimodal Instruction Grounding under Uncertainty for Manipulation Planning</a> · <a href="./robot-vlm/摘要.md#p-2609.24995">摘要</a></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.24576">What do VLM-Based Vision-Language Navigation Models Rely on: Interpreting and Steering Policy Behavior</a> · <a href="./robot-vlm/摘要.md#p-2609.24576">摘要</a></td></tr>
<tr><td>2026.09.21</td><td><a href="https://arxiv.org/pdf/2609.23997">RoboTalk: Learning Multi-Robot Communication and Coordination from Multimodal Demonstrations</a> · <a href="./robot-vlm/摘要.md#p-2609.23997">摘要</a></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23944">Topology-Informed Visual Prompting For Vision Language Action Policies</a> · <a href="./robot-vlm/摘要.md#p-2609.23944">摘要</a></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23784">PackLab: A Comprehensive Framework for Developing, Training, and Evaluating MLLMs in Robotic Bin Packing</a> · <a href="https://github.com/Correr-Zhou/PackLab">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.23784">摘要</a></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23673">Which Terrain Is Better? Preference Learning with VLM Prototypes for Off-Road Traversability Ranking</a> · <a href="./robot-vlm/摘要.md#p-2609.23673">摘要</a></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23578">AR-WAM: A Visual-Conditioned Agent-Ready World Action Model for Robotic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.23578">摘要</a></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23491">Elevator-VIGS: Separating Elevator Motion from Robot Motion in Visual-Inertial Gaussian Splatting SLAM</a> · <a href="https://ruizhou-cn.github.io/elevator-vigs/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.23491">摘要</a></td></tr>
<tr><td>2026.09.20</td><td><a href="https://arxiv.org/pdf/2609.23414">EmoPose: Vision-Language Model Guided Emotion-Aware Gesture Generation for Humanoid Robots</a> · <a href="./robot-vlm/摘要.md#p-2609.23414">摘要</a></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.23131">Selective Commitment for Language-Guided Object Retrieval under Partial Observability</a> · <a href="./robot-vlm/摘要.md#p-2609.23131">摘要</a></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.23103">DiagGen: Agentic Generation of Deformable Assets with Sim-based Diagnostics for Robotic Simulation</a> · <a href="https://diaggen.github.io/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.23103">摘要</a></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.22966">Transferring the Intelligence of VLMs to Robotic Control</a> · <a href="./robot-vlm/摘要.md#p-2609.22966">摘要</a></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.22925">&quot;Dear LLaVA, Please Drive&quot;: A Depth-Aware Vision-Language Agent for Closed-Loop Robotic Control</a> · <a href="./robot-vlm/摘要.md#p-2609.22925">摘要</a></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.22895">H-VLA: Hierarchical Vision-Language-Action Model with Key-Action Reasoning and Motion Planning in a Unified Action Space</a> · <a href="./robot-vlm/摘要.md#p-2609.22895">摘要</a></td></tr>
<tr><td>2026.09.19</td><td><a href="https://arxiv.org/pdf/2609.22813">Commonsense-Grounded Path Planning from Abstract Instructions</a> · <a href="./robot-vlm/摘要.md#p-2609.22813">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21942">When Should a Failing Robot Ask? Initiating Corrective Human-Robot Dialogue from Audited Sensor Evidence</a> · <a href="./robot-vlm/摘要.md#p-2609.21942">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21767">Scaling Vision-Language Reward Learning for Robot Manipulation in Parallel Simulation</a> · <a href="https://github.com/rapid-vlm/rapid-vlm-rl">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.21767">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21751">ForceTwin: Physics-informed Digital Twins for Robotic Manipulation from Instrumented Human Interaction</a> · <a href="https://timengelbracht.github.io/forcetwin-website/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.21751">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21504">DPed-VLN: A Benchmark for Socially Compliant Vision-and-Language Navigation in Dynamic Pedestrian Environments</a> · <a href="./robot-vlm/摘要.md#p-2609.21504">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21497">FORTE: Task-Adaptive Force Capability Optimization for Mobile Manipulators</a> · <a href="https://github.com/yeying256/FORTE">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.21497">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21400">A Scene Language Model for Open-Vocabulary Scene Mapping</a> · <a href="https://goldengait.github.io/scenelm/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.21400">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21369">ProTracer: Proprioception-Guided Failure Diagnosis in Robot Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.21369">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21316">NaViRrator: Robot Navigation from Human-Readable Maps through a Learned Visual Route</a> · <a href="./robot-vlm/摘要.md#p-2609.21316">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21229">KnowDemo: Knowledge-Guided Robot Demonstration Generation from Human Videos</a> · <a href="https://zhiyuan-gao.github.io/knowdemo/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.21229">摘要</a></td></tr>
<tr><td>2026.09.18</td><td><a href="https://arxiv.org/pdf/2609.21228">FOCAL-VLA: Subtask-Guided Geometry Distillation and Implicit World Modeling for Vision-Language-Action Models</a> · <a href="https://zhiyuan-gao.github.io/FOCAL-VLA/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.21228">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.21045">DEXTERA: From a Single Image to Deployable Dexterous Manipulation via Real-to-Sim-to-Real</a> · <a href="./robot-vlm/摘要.md#p-2609.21045">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.21022">Catch Me If You Can: Real-Time Feedback Denoising for Responsive VLAs</a> · <a href="./robot-vlm/摘要.md#p-2609.21022">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20983">PIVOT: Physically Informed Vision-Language Off-Road Traversability for Field Robot Navigation</a> · <a href="./robot-vlm/摘要.md#p-2609.20983">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20820">Workspace Models: Lightweight Robotic Memory via Saliency-Driven Supervision</a> · <a href="./robot-vlm/摘要.md#p-2609.20820">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20791">StageGuard: Learning Stage Transitions for Long-Horizon Robot Tasks via Agentic Distillation</a> · <a href="./robot-vlm/摘要.md#p-2609.20791">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20582">V2-STRep: VLM-Grounded Structured Task Representations for Reusable Robot Skills Acquired from Generated Videos</a> · <a href="./robot-vlm/摘要.md#p-2609.20582">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20443">Spatial-Semantic Uncertainty in VLM-Based Target Search: Balancing Exploration and Identification</a> · <a href="./robot-vlm/摘要.md#p-2609.20443">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.20396">Imagine-TAMP: Imagination-Guided Task and Motion Planning in Partial Observability</a> · <a href="./robot-vlm/摘要.md#p-2609.20396">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19878">Uni-LaDiR: Latent Diffusion Unifies Multimodal Reasoning</a> · <a href="./robot-vlm/摘要.md#p-2609.19878">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19824">TADreamer: Zero-Shot Language-Guided 3D Navigation for Terrestrial-Aerial Bimodal Robots via Video Imagination</a> · <a href="./robot-vlm/摘要.md#p-2609.19824">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19661">ReShoot: Generative Visual Domain Randomization of Recorded Robot Demonstrations for Visuomotor Policy Learning</a> · <a href="./robot-vlm/摘要.md#p-2609.19661">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19613">TacSushi: Tactile-Grounded World-Action Modeling for Dexterous Sushi Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.19613">摘要</a></td></tr>
<tr><td>2026.09.17</td><td><a href="https://arxiv.org/pdf/2609.19570">Learning from Success and Failure: Acquiring Adaptive Dialogue Strategies for Social Robots</a> · <a href="./robot-vlm/摘要.md#p-2609.19570">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19460">Pose-aware Legged Robot Semantic Exploration with Omnidirectional Perception in Confined Unknown Environments</a> · <a href="./robot-vlm/摘要.md#p-2609.19460">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19447">From Wizard-of-Oz Human-Robot Dialogue Collection to a Taxonomy of Robot Response Decisions: A Retrospective Analysis of Assistive Pilot Interactions</a> · <a href="./robot-vlm/摘要.md#p-2609.19447">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.19138">In-Context Robot Learning with VLM Agents</a> · <a href="./robot-vlm/摘要.md#p-2609.19138">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18920">PhysVGGT: Feed-Forward Dense Physical Property Estimation from A Single Image</a> · <a href="./robot-vlm/摘要.md#p-2609.18920">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18869">KINO: A Keyframe Interface for VLM Planning and Whole-Body Control in Humanoid Loco-Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.18869">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18789">AdaGeoVLN: Selective Geometry Across Representation Depth and Navigation Time for Vision-Language Navigation</a> · <a href="https://humanoid-research.github.io/adageovln/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.18789">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18718">Calibrated Probabilistic Obstruction Reasoning with Vision-Language Models for Grasping in Clutter</a> · <a href="./robot-vlm/摘要.md#p-2609.18718">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18581">GroundingVLN: Reasoning and Acting with Grounding for Vision-Language Navigation</a> · <a href="./robot-vlm/摘要.md#p-2609.18581">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18518">Robot Visions: Breaking reCAPTCHA at Zero Cost and Zero Shot</a> · <a href="./robot-vlm/摘要.md#p-2609.18518">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18451">VLM-MPPI: Grounding Natural Language in Behaviorally Diverse Trajectories for Aerial Navigation</a> · <a href="./robot-vlm/摘要.md#p-2609.18451">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18374">Decoupling Vision, Language, and Action for Efficient Multi-Task Robot Policies</a> · <a href="./robot-vlm/摘要.md#p-2609.18374">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18324">RAFAIL: Relationship-Aware Failure Detection for Robotic Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.18324">摘要</a></td></tr>
<tr><td>2026.09.16</td><td><a href="https://arxiv.org/pdf/2609.18119">Fetch My Beer: Synthetic-to-real Hierarchical Policy for Smooth Pick-and-place</a> · <a href="https://fetch-my-beer.github.io/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.18119">摘要</a></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17771">HINT-Plan: Human Intention-Aware Robot Task Planning in Context-Rich Environments using Vision Language Models</a> · <a href="./robot-vlm/摘要.md#p-2609.17771">摘要</a></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17247">DriveMCP: An Agentic AI framework for Advanced Driver Assistance System</a> · <a href="./robot-vlm/摘要.md#p-2609.17247">摘要</a></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17021">sensVLA: Spatially-Grounded Vision-Language-Action Model for Autonomous Wheel Loader</a> · <a href="./robot-vlm/摘要.md#p-2609.17021">摘要</a></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17007">Search-Based Metamorphic Testing of Vision-Language Models in Autonomous Underwater Robotic Software</a> · <a href="./robot-vlm/摘要.md#p-2609.17007">摘要</a></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.16884">Bridging Learned Visual Perception and Symbolic Belief-Space Planning</a> · <a href="./robot-vlm/摘要.md#p-2609.16884">摘要</a></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.15976">MessyMem: Learning-from-Doing Memory for Mobile Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.15976">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.16368">UDAV: Uncertainty-Driven Adaptive VLM Waypoint Planner</a> · <a href="./robot-vlm/摘要.md#p-2609.16368">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15870">WLA$^3$: World Latent Action Modeling for Semantics, Dynamics, and Kinematics</a> · <a href="https://wla-3.github.io/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.15870">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15322">Planning in the Backbone: DiffAdapterVLA for Native Continuous Trajectory Generation with Driving VLMs</a> · <a href="./robot-vlm/摘要.md#p-2609.15322">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15169">GRAVA: Grounded Reasoning-to-Action Representation and Learning for Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2609.15169">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.15142">C$^2$Nav: Compare Before You Commit for Zero-Shot Vision-and-Language Navigation</a> · <a href="./robot-vlm/摘要.md#p-2609.15142">摘要</a></td></tr>
<tr><td>2026.09.14</td><td><a href="https://arxiv.org/pdf/2609.14973">PhysBrain 1.5: From Vision-Language Models to Physical Foundation Models</a> · <a href="./robot-vlm/摘要.md#p-2609.14973">摘要</a></td></tr>
<tr><td>2026.09.13</td><td><a href="https://arxiv.org/pdf/2609.14543">NavPatch: Evidence-Guided Object-Level Costmap Correction with Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2609.14543">摘要</a></td></tr>
<tr><td>2026.09.12</td><td><a href="https://arxiv.org/pdf/2609.13812">GeomVLA: Unifying Scene, Motion, and Action in 3D</a> · <a href="./robot-vlm/摘要.md#p-2609.13812">摘要</a></td></tr>
<tr><td>2026.09.11</td><td><a href="https://arxiv.org/pdf/2609.13606">From Vision to Harvest: Benchmarking Vision-Language Models for Multi-Arm Robotic Fruit Harvesting</a> · <a href="./robot-vlm/摘要.md#p-2609.13606">摘要</a></td></tr>
<tr><td>2026.09.10</td><td><a href="https://arxiv.org/pdf/2609.13308">GroundBench: A Factorized, Counterfactual Benchmark for Locating VLM Affordance Failures</a> · <a href="./robot-vlm/摘要.md#p-2609.13308">摘要</a></td></tr>
<tr><td>2026.09.10</td><td><a href="https://arxiv.org/pdf/2609.12285">AnchorVLN: Geometry-Anchored Vision-Language Grounding Reasoning for Open-Vocabulary Navigation</a> · <a href="./robot-vlm/摘要.md#p-2609.12285">摘要</a></td></tr>
<tr><td>2026.09.10</td><td><a href="https://arxiv.org/pdf/2609.12075">Efficient Vision-Language-Action Management and Serving for Robot Factories</a> · <a href="./robot-vlm/摘要.md#p-2609.12075">摘要</a></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.10855">Evaluation of Vision-Language Models Across Diverse Coastal Environments</a> · <a href="./robot-vlm/摘要.md#p-2609.10855">摘要</a></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.10522">Show-Harness: Just a VLM Agent Can Play Robots</a> · <a href="./robot-vlm/摘要.md#p-2609.10522">摘要</a></td></tr>
<tr><td>2026.09.09</td><td><a href="https://arxiv.org/pdf/2609.09808">GTA-2: A Multi-VLM Framework for Synthesizing Robot Manipulation Skills via Grounded Task Axes</a> · <a href="https://gta2-project.github.io/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.09808">摘要</a></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08638">CASD: Chunk-Aligned Semantic Distillation for Multi-StageRobot Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.08638">摘要</a></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08583">Estimating Semantic Ambiguity via Gaussian Context Distributions for VLM-Driven Traversability Analysis</a> · <a href="./robot-vlm/摘要.md#p-2609.08583">摘要</a></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08444">Safe Task Planning with Long-Term Graph Memory for Embodied Agents</a> · <a href="./robot-vlm/摘要.md#p-2609.08444">摘要</a></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08224">3DWay: Generalizing Robot Manipulation via 3D Consistent Waypoints</a> · <a href="https://github.com/ziqin-h/3DWay">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.08224">摘要</a></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08217">Drive by Hindsight and Foresight: Tool-Grounded Synergistic Reasoning over Hierarchical Memory for Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2609.08217">摘要</a></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08164">Dual-Layer Semantic-Spatial Belief Mapping for Aerial Object Goal Navigation</a> · <a href="./robot-vlm/摘要.md#p-2609.08164">摘要</a></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08130">Observe Before You Alert: Adaptive Driver Alerting with Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2609.08130">摘要</a></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.08123">DISEIL: Demonstration Distillation for Sample-Efficient Imitation Learning</a> · <a href="./robot-vlm/摘要.md#p-2609.08123">摘要</a></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07581">ICI-VLA: In-Context Imitation with Spatiotemporally Aligned Demonstrations for Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2609.07581">摘要</a></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07474">Where Should Language Sit in a Multimodal Model? Lessons from What Language Does to Human Perception and Cognition</a> · <a href="./robot-vlm/摘要.md#p-2609.07474">摘要</a></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07394">Social Intuition vs. Machine Reasoning: Anticipating Human-Robot Interaction from multiple modalities</a> · <a href="./robot-vlm/摘要.md#p-2609.07394">摘要</a></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.07211">Phase-and-First-Arrival VLM Feedback for Sparse-Reward Reinforcement Learning in Surgical Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2609.07211">摘要</a></td></tr>
<tr><td>2026.09.07</td><td><a href="https://arxiv.org/pdf/2609.06880">Contextual Observer Grounding: Evaluating Situated Spatial Reasoning in Vision-Language Models</a> · <a href="https://mimo-owl.github.io/POVBench/">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.06880">摘要</a></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06629">Physico-Geospatial Grounded Scene Interpretation for Mobile Robotics</a> · <a href="./robot-vlm/摘要.md#p-2609.06629">摘要</a></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06368">LANTERN: A Closed-Loop Benchmark for VLM-Based Cooperative Driving with Temporally Grounded Warnings</a> · <a href="./robot-vlm/摘要.md#p-2609.06368">摘要</a></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.05401">Same Trajectory, Contradictory Rewards (ROBORMBENCH): Paraphrase Fragility in Vision Language Reward Models</a> · <a href="./robot-vlm/摘要.md#p-2609.05401">摘要</a></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.04607">Open-Set 3D Scene Graphs for Field Robotics: An Outdoor Case Study</a> · <a href="./robot-vlm/摘要.md#p-2609.04607">摘要</a></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.03483">Air-Ground Collaborative Vision-and-Language Navigation via Shared Bird&#x27;s-Eye Maps</a> · <a href="https://github.com/ZSN2024/AGC-VLN">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.03483">摘要</a></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.04070">Continuous Actions from Discrete Minds: Latent-Aligned Planning for End-to-End Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2609.04070">摘要</a></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03611">FailBench: How Reliable are VLMs at Judging Robot Task Success?</a> · <a href="./robot-vlm/摘要.md#p-2609.03611">摘要</a></td></tr>
<tr><td>2026.09.03</td><td><a href="https://arxiv.org/pdf/2609.03276">R2S-Eval: Robot Evaluation with Real-to-Sim Calibration via Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2609.03276">摘要</a></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02270">CrashDiffuser: VLM-Guided Collision Intent Reasoning for Fine-Grained Safety-Critical Traffic Scenario Generation</a> · <a href="./robot-vlm/摘要.md#p-2609.02270">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-08">2026-08 · 74 篇</h2>

[展开本月摘要 · 74 篇](./robot-vlm/摘要.md#m-2026-08)

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2609.00242">CoLT-Drive: Counterfactual Long-Tail Benchmarking and Knowledge-Preserving Adaptation for Driving Affordance Prediction</a> · <a href="https://github.com/tangzhengxu/CoLT-Drive">代码</a> · <a href="./robot-vlm/摘要.md#p-2609.00242">摘要</a></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.30935">LightNav-0: Eliciting VLM Spatial Intelligence for Generalist Embodied Navigation</a> · <a href="./robot-vlm/摘要.md#p-2608.30935">摘要</a></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.30821">Lucida: Parse, Generate, and Place for Composable Real-to-Sim Scene Modeling</a> · <a href="./robot-vlm/摘要.md#p-2608.30821">摘要</a></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.30396">Scaffolding Foundation Models into Physical-World Agents Pushes the Frontier of Long-Horizon Navigation</a> · <a href="./robot-vlm/摘要.md#p-2608.30396">摘要</a></td></tr>
<tr><td>2026.08.31</td><td><a href="https://arxiv.org/pdf/2608.30289">CometVLA: Co-Training on an Embodied Data Pyramid towards Physical Understanding</a> · <a href="./robot-vlm/摘要.md#p-2608.30289">摘要</a></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29208">AdaVLA: Adaptive Step Flow Matching for Training-free Acceleration of Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2608.29208">摘要</a></td></tr>
<tr><td>2026.08.29</td><td><a href="https://arxiv.org/pdf/2608.29114">CGFM-Nav: Cognitive Graph-Field Memory for Semantic-Guided Lifelong Multimodal Embodied Navigation</a> · <a href="./robot-vlm/摘要.md#p-2608.29114">摘要</a></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28718">RoboPhys-3D: A Comprehensive Embodied World Model Evaluation via 3D Reconstruction</a> · <a href="./robot-vlm/摘要.md#p-2608.28718">摘要</a></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28279">STEGNav: Spatio-Temporal Event Graph Reasoning for Multimodal Lifelong Object Navigation</a> · <a href="./robot-vlm/摘要.md#p-2608.28279">摘要</a></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28246">Training-free Suction Grasp Detection for Deformed Aseptic Cartons Using Vision-Language Models and Geometric Surface Scoring</a> · <a href="./robot-vlm/摘要.md#p-2608.28246">摘要</a></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.28075">Plan Along the Way: Event-Triggered Foundation-Model Planning for TAMP Execution in Partially Observable Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2608.28075">摘要</a></td></tr>
<tr><td>2026.08.28</td><td><a href="https://arxiv.org/pdf/2608.27793">CAVE-NAV: VLM-Based Autonomous 3D Navigation in Underwater Cave Environments</a> · <a href="./robot-vlm/摘要.md#p-2608.27793">摘要</a></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27550">Beyond Data Scaling: Representation-Centric Continued Pre-training for Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2608.27550">摘要</a></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27384">FlashVLA: Streaming Action Decoding for Fast and Asynchronous VLA Inference</a> · <a href="./robot-vlm/摘要.md#p-2608.27384">摘要</a></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27371">Embodied Scene Rearrangement Planning</a> · <a href="./robot-vlm/摘要.md#p-2608.27371">摘要</a></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26947">4DSynth: Controllable Procedural World Synthesis for Dynamic Embodied Simulation</a> · <a href="./robot-vlm/摘要.md#p-2608.26947">摘要</a></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.26788">Decoupling Planning and Control for Instructable Agents</a> · <a href="./robot-vlm/摘要.md#p-2608.26788">摘要</a></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.26105">VBVR-Pro: A Scalable and Verifiable Suite for Native Visual Reasoning</a> · <a href="./robot-vlm/摘要.md#p-2608.26105">摘要</a></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.26053">$R^3$: Training Robots to Reason in Natural Language via Reinforcement Learning</a> · <a href="https://robotic-reasoner.github.io/">代码</a> · <a href="./robot-vlm/摘要.md#p-2608.26053">摘要</a></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25641">Leveraging Inter-object Affordances for Efficient Planning in Contact-rich Tasks</a> · <a href="./robot-vlm/摘要.md#p-2608.25641">摘要</a></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25350">Beyond Pairwise Feedback: Listwise Vision-Language Supervision for Preference-Based Reward Learning</a> · <a href="./robot-vlm/摘要.md#p-2608.25350">摘要</a></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25308">V-Link: Recovering Lost Visual Representations in Action DiT for Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2608.25308">摘要</a></td></tr>
<tr><td>2026.08.26</td><td><a href="https://arxiv.org/pdf/2608.25299">PointRL: Learning Point-Level Vision-Language Grounding from Verifiable Annotation Evidence</a> · <a href="./robot-vlm/摘要.md#p-2608.25299">摘要</a></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.24563">X-MULTI: VLM-based Imaging Factor Disentanglement for Factor-Aware Image Synthesis</a> · <a href="./robot-vlm/摘要.md#p-2608.24563">摘要</a></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.24094">SIREN-Bench: Behavior-Driven Generation and Evaluation of Emergency-Vehicle Interactions</a> · <a href="./robot-vlm/摘要.md#p-2608.24094">摘要</a></td></tr>
<tr><td>2026.08.25</td><td><a href="https://arxiv.org/pdf/2608.24043">ConsensusTAS: Self-Supervised Temporal Action Segmentation for Long-Horizon Construction Videos</a> · <a href="./robot-vlm/摘要.md#p-2608.24043">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23869">Gen2Physics: Grounding Generated 3D Meshes in Physics via Multi-View Material Decomposition</a> · <a href="./robot-vlm/摘要.md#p-2608.23869">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23478">Act with Intent: Distilling Behavior Intent for Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2608.23478">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23354">OptiSight: Bridging Semantic Reasoning and Geometric Control for Embodied Navigation</a> · <a href="https://github.com/avanalperen/OptiSight-Python-Multimodal-CoT-for-Visual-Reasoning">代码</a> · <a href="./robot-vlm/摘要.md#p-2608.23354">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22896">SuperMap: A Spatio-Temporal SLAM System for Visual-Language Navigation</a> · <a href="./robot-vlm/摘要.md#p-2608.22896">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.22869">UniMem: Unifying Multimodal Memory and Control for Vision-Language-Action Models</a> · <a href="https://losterberg3.github.io/unimem-vla/">代码</a> · <a href="./robot-vlm/摘要.md#p-2608.22869">摘要</a></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.20735">ForeTime-VLA: Causal Future-Token Distillation from a World Action Model for Conveyor-Belt Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2608.20735">摘要</a></td></tr>
<tr><td>2026.08.23</td><td><a href="https://arxiv.org/pdf/2608.22637">OmniCAD: A Large-Scale Benchmark for 3D Spatial Reasoning in Robotics Assemblies</a> · <a href="./robot-vlm/摘要.md#p-2608.22637">摘要</a></td></tr>
<tr><td>2026.08.23</td><td><a href="https://arxiv.org/pdf/2608.22449">EMPIRE: Explicit Manipulation Planning as a Learnable Intermediate Representation for Egocentric Hand-Motion Forecasting</a> · <a href="https://github.com/wangwen-banban/EMPIRE">代码</a> · <a href="./robot-vlm/摘要.md#p-2608.22449">摘要</a></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2608.22035">Ludi${}_{\scriptscriptstyle 0.1}$: An Agentic System for Socially Intelligent Robots</a> · <a href="./robot-vlm/摘要.md#p-2608.22035">摘要</a></td></tr>
<tr><td>2026.08.22</td><td><a href="https://arxiv.org/pdf/2608.21928">GuardianBench: A Same-Scene Instruction-Contrastive Benchmark for Latent Contextual Risk in Embodied AI</a> · <a href="./robot-vlm/摘要.md#p-2608.21928">摘要</a></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21355">ViTacPhys: Physical Property-Aware Grasping from Human Visual-Tactile Demonstrations</a> · <a href="./robot-vlm/摘要.md#p-2608.21355">摘要</a></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21247">Just Noticeable Difference Modeling for Token Compression in Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2608.21247">摘要</a></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.21032">Roadside-Cooperative Autonomous Driving: From Data Platform to Vision-Language End-to-End Reasoning</a> · <a href="./robot-vlm/摘要.md#p-2608.21032">摘要</a></td></tr>
<tr><td>2026.08.21</td><td><a href="https://arxiv.org/pdf/2608.17633">OVIP-SG: Open-Vocabulary Instance-Preserving Scene Graphs for Mapping and Retrieval of Small, Fine-Grained Objects</a> · <a href="https://github.com/Agibot-Spatial-Intelligence/OVIP-SG">代码</a> · <a href="./robot-vlm/摘要.md#p-2608.17633">摘要</a></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.20084">Evidence-Gated Task and Motion Planning with Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2608.20084">摘要</a></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19891">EXIMO: VLM Guided Exploration of VLA Policies</a> · <a href="./robot-vlm/摘要.md#p-2608.19891">摘要</a></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19729">SafeBranch: Branch-Pair Safety Alignment for Embodied Agents</a> · <a href="./robot-vlm/摘要.md#p-2608.19729">摘要</a></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19661">World-Model-Grounded LLM Planning for AUV and ASV Navigation Near Offshore Wind Farms</a> · <a href="./robot-vlm/摘要.md#p-2608.19661">摘要</a></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19613">What Matters for Latent Actions in Robot Learning</a> · <a href="./robot-vlm/摘要.md#p-2608.19613">摘要</a></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.19589">OrthoSkillVLA: Continual Skill Learning via Gradient-Informed Skill Subspace Adaptation</a> · <a href="./robot-vlm/摘要.md#p-2608.19589">摘要</a></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.17584">HODAgent: Towards On-Demand, Responsive Humanoids for Physical World Human Interaction</a> · <a href="./robot-vlm/摘要.md#p-2608.17584">摘要</a></td></tr>
<tr><td>2026.08.20</td><td><a href="https://arxiv.org/pdf/2608.17453">EATR-Stereo: Embodiment-Aware Token Routing of Paired Stereo Evidence for Humanoid Vision-Language-Action Control</a> · <a href="./robot-vlm/摘要.md#p-2608.17453">摘要</a></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18671">Vision-Language Models for Egocentric Video: From Hand-Object Interaction to Embodied AI</a> · <a href="./robot-vlm/摘要.md#p-2608.18671">摘要</a></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17512">Embodied-Navigator: Point, Think, Memorize, and Align for Efficient Navigation</a> · <a href="./robot-vlm/摘要.md#p-2608.17512">摘要</a></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.17423">Prism-GRPO: Faster VLA Policy Optimization via Splitting Same-outcome Groups</a> · <a href="./robot-vlm/摘要.md#p-2608.17423">摘要</a></td></tr>
<tr><td>2026.08.18</td><td><a href="https://arxiv.org/pdf/2608.16794">Neurosymbolic Embodied Agents</a> · <a href="./robot-vlm/摘要.md#p-2608.16794">摘要</a></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.17146">PDDL-ART: Autonomous Symbolic Abstraction From Demonstration For Long-Horizon Robotic Manipulation Using Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2608.17146">摘要</a></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.17129">PROBE: Manipulation-Grounded Visual Question Answering with VLM Agents</a> · <a href="./robot-vlm/摘要.md#p-2608.17129">摘要</a></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16978">VLCP: Vision Language Control Policy Closed-Loop Code Replanning for Robot Manipulation</a> · <a href="./robot-vlm/摘要.md#p-2608.16978">摘要</a></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16806">When State Becomes an Attack Surface: State-Semantic Injection in LLM-Driven Embodied Agents</a> · <a href="./robot-vlm/摘要.md#p-2608.16806">摘要</a></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15605">AlloEgo-VLM: Disambiguating Allocentric and Egocentric Reference Frames in Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2608.15605">摘要</a></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15539">CrossView: Can Vision-Language Models Reason Across Cameras?</a> · <a href="https://utaustin-swarmlab.github.io/CrossView">代码</a> · <a href="./robot-vlm/摘要.md#p-2608.15539">摘要</a></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15410">FloodReasonBench: Benchmarking VLM Reasoning Segmentation for Embodied Flood Response at the Edge</a> · <a href="./robot-vlm/摘要.md#p-2608.15410">摘要</a></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15269">Remember Smarter: Visual History Compressor and Hyperbolic Experience Space for Robotic Memory</a> · <a href="./robot-vlm/摘要.md#p-2608.15269">摘要</a></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.13463">MLLM-Routed Heterogeneous Ensembles for Robust Cross-Dataset Image Classification</a> · <a href="./robot-vlm/摘要.md#p-2608.13463">摘要</a></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.12854">BrainWAM: Action-Space Coordination of Semantic Priors and Predictive Dynamics for Autonomous Driving</a> · <a href="./robot-vlm/摘要.md#p-2608.12854">摘要</a></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.12743">Spatial Memory Agent: Experience-Grounded Procedure Memory for Spatial Intelligence</a> · <a href="./robot-vlm/摘要.md#p-2608.12743">摘要</a></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.12515">Can Vision-Language Models Assess Proxemic Risk from Egocentric Robot Images?</a> · <a href="./robot-vlm/摘要.md#p-2608.12515">摘要</a></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.12122">HandEdit: A Unified Benchmark for Egocentric Human-to-Robot Dexterous Hand Image Editing</a> · <a href="./robot-vlm/摘要.md#p-2608.12122">摘要</a></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.11739">G0.5: One Autoregressive Stream for Robot Reasoning and Action</a> · <a href="./robot-vlm/摘要.md#p-2608.11739">摘要</a></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.11592">Video2Track: From Real-World Interaction Videos to Steerable Adversarial Closed-Track Testing for Automated Driving Systems</a> · <a href="./robot-vlm/摘要.md#p-2608.11592">摘要</a></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.13605">Active Perception for Embodied Disambiguation</a> · <a href="./robot-vlm/摘要.md#p-2608.13605">摘要</a></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10864">Multi-View Relational Distillation for Spatial Reasoning with Vision-Language Models</a> · <a href="./robot-vlm/摘要.md#p-2608.10864">摘要</a></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10484">Lost in Reconstruction: Aligning Action Representations with Language in Vision-Language-Action Models</a> · <a href="./robot-vlm/摘要.md#p-2608.10484">摘要</a></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.09816">Hierarchical Fast-Slow ReAct Agent for Zero-Shot Object-Goal Navigation</a> · <a href="./robot-vlm/摘要.md#p-2608.09816">摘要</a></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.10278">Chain of Spatial Thoughts: Modality-Agnostic Spatial Grounding for Vision Language Models</a> · <a href="./robot-vlm/摘要.md#p-2608.10278">摘要</a></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09778">RoboSeg: Online Part-Level Semantic Reconstruction for Robotic Manipulation via a Single Eye-in-Hand Camera</a> · <a href="./robot-vlm/摘要.md#p-2608.09778">摘要</a></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09730">World Tokens: Enhancing Embodied Policies with Training-Time World Modeling</a> · <a href="./robot-vlm/摘要.md#p-2608.09730">摘要</a></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
