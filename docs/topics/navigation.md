# Navigation

[← 全部分组](../archive.md) · 共 **210** 篇

[2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06) · [2026-05](#m-2026-05)

<h2 id="m-2026-08">2026-08 · 27 篇</h2>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16673">How Sampling Strategy Affects Imbalance Mitigation in LiDAR Segmentation: A Study of Structured vs. Random Point-Based Architectures</a><details><summary>摘要</summary>针对LiDAR点云语义分割中的类别不平衡问题，本文在DALES、S3DIS、STPLS3D三个数据集上系统比较了六种重加权方案和五种不平衡感知损失，并结合KPConv与RandLA-Net两种架构进行全面基准测试。研究发现传统的逆频率加权在某些场景下会使性能下降高达12%，颠覆了其在2D视觉中的传统认知。<br>
◆ 首次系统性地揭示了采样策略（结构化vs.随机）与不平衡缓解方法之间的复杂交互作用机制。<br>
◆ 通过损失景观分析，发现结构化采样下不平衡比率决定景观几何，而随机采样下景观对数据集几何高度敏感。<br>
◆ 证明均匀权重在结构化采样架构中与复杂损失差距小于2%，但在随机采样中差距可达4.6%。<br>
这些发现表明采样策略、不平衡程度与数据采集特性三者共同决定了有效的不平衡缓解方案，为不同点云架构下的策略选择提供了实用指导。</details></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15175">LAPF: LLM-Agent-Based Path Finder Using the UAVScenes Dataset</a><details><summary>摘要</summary>本文针对无人机在复杂城市场景下自主导航的难题，提出了基于LLM智能体的路径规划框架LAPF。现有优化、机器学习和强化学习方法泛化性差，而现有LLM辅助方法缺乏智能体功能，在记忆、规划和工具交互方面存在局限。LAPF在UAVScenes数据集上进行验证，通过闭环认知架构实现了从感知到动作的端到端自主决策。实验结果表明，LAPF在开放场景和障碍物场景中分别达到97.1%和98.1%的路径效率，显著优于纯CoT提示方法，且无任何钳位事件，表现出优异的近目标稳定性。<br>
◆ 构建集成感知、记忆、规划和动作模块的闭环认知架构，扩展了LLM辅助导航的智能体能力。<br>
◆ 引入先验导航经验与思维链推理机制，使智能体能够基于历史信息和逻辑推理进行路径决策。<br>
◆ 将每个检测到的危险与有界、度量中性的修正动作精确耦合，实现动态航点优化与环境反馈的持续融合。</details></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15048">Beyond Overt Reactions: Analyzing Subtle User Emotional Response to Unexpected In-Vehicle System Behavior</a><details><summary>摘要</summary>本文聚焦于全自动驾驶汽车意外行为引发的用户微妙情绪反应，弥补了现有数据集多关注强烈情绪和外部交通状况的研究空白。研究通过驾驶模拟器，结合语音交互与平板次要任务情境，系统性地诱导并采集了用户面对车辆意外行为时的惊讶、困惑与挫败感反应。通过整合视频、音频和心率多模态数据，深入分析了面部表情、言语和生理层面的细微行为模式，揭示了复杂交互场景下用户反应的复杂性与多变性。这些发现强调了车辆需要具备识别乘客微妙行为并自适应调整的能力，为改善自动驾驶用户体验提供了重要的设计依据。<br>
创新点：<br>
◆ 构建了首个针对全自动驾驶场景下用户微妙情绪反应的多模态数据集，整合面部、语言与生理信号<br>
◆ 在次要任务与语音交互并存的情境下研究意外事件引发的细微情绪变化，更贴近真实人车交互场景<br>
◆ 揭示了微妙情绪行为模式与规律，为车辆自适应识别乘客状态提供新思路...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.14531">Spatiotemporal Tube-Based Safety-Certificate for Autonomous Navigation of Articulated Vehicles</a><details><summary>摘要</summary>本文针对铰接车辆（如牵引半挂车、拖挂AGV、公路列车等）的自主导航难题，提出了一种基于时空管道的安全证书规划方法。核心思想是综合考虑铰接车辆各连接单元的运动学特性与摆动约束，为牵引车规划一条经过认证的路径，确保被牵引的整列挂车在允许修正范围内始终行驶于道路安全管道内。<br>
◆ 提出时空管道规划框架，将挂车摆动约束与运动学耦合关系纳入统一规划，生成可证明安全的牵引车参考路径。<br>
◆ 引入基于允许修正量的安全证书机制，使规划结果在修正范围内具备形式化安全保障。<br>
◆ 针对多类型铰接车辆（半挂车、全挂车、AGV列车等）提供通用规划方案。<br>
◆ 在复杂路况的卡车-挂车仿真中得到验证，证实方法在狭窄道路场景下的可行性与安全性。</details></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.14082">PILOT: Privileged Imitation Learning for End-to-End Motion Planning of Autonomous UAVs under Partial Observability</a><details><summary>摘要</summary>本文提出PILOT框架,一种面向部分可观测条件下视觉端到端无人机运动规划的特权模仿学习方法,通过双目标损失函数将计算密集的最优控制专家策略蒸馏到轻量级学生策略中,并在仿真实验中实现超过80%的计算开销降低,性能接近特权专家。<br>
◆ 提出约束感知的特权模仿学习框架,通过双目标损失函数将最优控制专家的安全性与动力学约束知识蒸馏至学生策略,使神经网络在无形式保证的情况下仍倾向于满足约束。<br>
◆ 设计基于时序卷积网络(TCN)的时空感知融合模块,融合历史深度图像与里程计信息推断任务相关的潜在上下文,以无持久地图记忆的方式增强空间感知能力。<br>
◆ 构建轨迹参数化层将网络输出映射为结构化轨迹,在训练阶段显式施加连续性、动力学一致性及障碍物软惩罚,鼓励对未见观测的约束满足。<br>
◆ 在四旋翼与固定翼飞机上的仿真以及室内外零样本实飞部署,验证了方法的跨平台泛化能力与工程实用性。</details></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.12917">Towards Socially Compliant Navigation in Deep Reinforcement Learning via Proxemics-Based Reward Modeling</a><details><summary>摘要</summary>本文针对拥挤环境中机器人导航的社会合规性问题,指出现有深度强化学习方法多侧重任务目标而忽视社交规范。为此,论文提出一种基于空间关系学的奖励函数设计,通过将霍尔个人空间理论建模为径向高斯混合场,并在机器人视野内计算局部社会代价。<br>
◆ 提出基于霍尔空间关系学的径向高斯混合场模型,将行人个人空间编码为连续可微的代价场,提升社会信号的可解释性。<br>
◆ 设计密集型社会奖励函数,兼顾导航效率与人际交互规范,弥补了任务导向奖励对社会合规目标表达不足的问题。<br>
◆ 所提奖励可模块化集成到多种深度强化学习导航框架,具备良好通用性。<br>
实验在多种人群密度与场景下进行评估,结果显示该方法在社会性指标上获得稳定提升,同时保持与基线奖励模型相当的导航性能,验证了方法的有效性与泛化能力。</details></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.11655">Motion-as-Prompt: Enhancing Motion Reasoning in Multimodal Large Language Models via Motion-Guided Cross-Frame Visual Prompting</a> · <a href="https://github.com/SunVictor23/MaP">代码</a><details><summary>摘要</summary>本文针对多模态大语言模型在视频运动推理任务中因稀疏均匀采样导致关键运动信息丢失的问题展开研究。现有方法在处理长视频时往往忽略采样帧之间的细微位移和交互，限制了模型对物体运动、碰撞及因果关系的理解。<br>
◆ 提出Motion-as-Prompt（MaP）框架，通过恢复稠密点轨迹并选择运动信息丰富的关键帧，将相邻采样帧间的运动轨迹直接标注在视觉输入上，使原本隐藏的位移、方向变化和物体交互变得对模型可见。<br>
◆ 该方法采用轨迹引导的跨帧视觉提示策略，无需对MLLM进行训练或修改架构，仅作为即插即用的提示机制增强模型对运动的感知能力。<br>
◆ 在CLEVRER和Something-Something-v2数据集上的实验表明，MaP显著提升了GPT-5.5等模型的运动推理准确率，分别获得4.2%和8.9%的提升，且不损害非运动类任务的性能，展现了良好的通用性与鲁棒性。</details></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.11597">IoT-Enabled Autonomous Maritime Navigation in Smart Ports: A Curriculum-Guided Shared Policy Learning Framework</a><details><summary>摘要</summary>该论文针对智能港口中IoT使能的自主海事设备在部分可观测、高密度通航环境下的可靠导航问题展开研究,提出了基于课程引导与共享循环策略的强化学习框架。该框架在边缘智能范式下采用集中训练、完全本地执行的策略,兼顾了部署可扩展性与端侧实时决策能力。实验在多个真实港口仿真环境中验证,所提方法在导航可靠性、避碰性能及训练稳定性方面均优于基线方法,并对未见的高密度场景具有良好泛化能力。<br>
◆ 提出课程引导强化学习框架,通过渐进式任务难度调度提升策略在密集交通场景下的学习效率与稳定性。<br>
◆ 设计共享循环策略结构,融合时序推理能力,有效应对部分可观测条件下的状态估计难题,同时支持跨任务规模化部署。<br>
◆ 构建集中离线训练与全本地执行的IoT边缘智能范式,解耦训练成本与推理时延,适配资源受限的海上嵌入式平台。<br>
◆ 在多个高保真港口环境中系统验证,证明方法对未见高密度场景具备强泛化能力,具备工程落地实用价值。</details></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.08323">MPPI Planning with Gaussian-Based Human Cost Function for Social Navigation</a><details><summary>摘要</summary>该论文针对拥挤环境中机器人安全导航问题，提出了一种基于预测高斯交互场(PGIF)的MPPI规划方法。传统MPPI将行人视为静态点障碍物，低估了动态场景中的风险，而PGIF将行人轨迹预测沿整个规划时域前向传播，构建与运动方向对齐的各向异性高斯排斥场。创新点总结如下：<br>
◆ 提出PGIF时空代价函数，将行人预测前向传播到完整规划时域，而非仅考虑当前位置<br>
◆ 采用各向异性高斯排斥场，其方向与行人运动方向对齐，速度越快前向扩散范围越大<br>
◆ 形成运动锥形危险区域，对进入行人行进路径的轨迹施加更强惩罚，从后方接近的轨迹惩罚较弱<br>
◆ 代价函数具有闭式解且完全可并行化，不增加额外计算开销，保持实时规划性能<br>
◆ 在300个随机人群场景、三个密度等级的实验中，PGIF-MPPI实现0%碰撞率，而vanilla MPPI最高达82%碰撞率<br>
该方法在保持实时性的同时显著提升了密集动态场景下的避障安全性，验证了时空预测与各向异性建模在社交导航中的有效性。</details></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.06833">Unordered Landmark Visual Navigation</a><details><summary>摘要</summary>本文针对图像目标导航依赖时序视频流或深度传感器等强先验的问题，提出无序地标视觉导航（ULVN）框架，仅依靠RGB图像即可在无时间顺序和里程计信息的条件下完成导航任务。该方法将建图、定位与规划统一整合，系统性地缓解了感知混淆、错误关联和建图失败等问题。<br>
◆ 基于几何校验与最大生成森林精炼的二维拓扑地图构建方法，直接从无序图像集合中生成鲁棒拓扑结构<br>
◆ 图信念传播滤波器结合熵自适应融合的全局定位机制，摆脱对序列启发式的依赖<br>
◆ 动态子目标规划策略，实现闭环导航中的稳定执行<br>
在仿真和真实场景中的大量实验表明，ULVN显著优于当前最优方法。</details></td></tr>
<tr><td>2026.08.09</td><td><a href="https://arxiv.org/pdf/2608.08939">Not an A11y: How Android Accessibility Exposes Mobile AI Agents to Indirect Prompt Injection</a><details><summary>摘要</summary>本文揭示了基于Android无障碍（A11y）树和视觉截图的自主移动AI代理框架存在系统性的间接提示注入安全漏洞。研究发现，恶意攻击者可以通过不可见的对抗性提示使MobileRun和Mobile-Use等代理放弃原始目标、突破上下文边界并执行未授权设备操作。<br>
◆ 首次系统性地证明了Android无障碍元数据与视觉输入结合会引入间接提示注入漏洞，导致目标劫持、上下文漂移和未授权操作等多种攻击场景。<br>
◆ 通过实证评估量化了攻击效果，MobileRun配合Gemma4:31B的攻击成功率达0.822，Mobile-Use配合Qwen3.6:35B降至0.150但仍存在上下文漂移问题。<br>
◆ 提出了针对移动代理的攻击分类法，涵盖视觉隐藏与完全暴露等多种攻击场景。<br>
◆ 指出当前移动代理架构将被动环境文本视为可信指令的缺陷，倡导采用零信任输入验证、专用安全代理和严格上下文隔离的防御机制。</details></td></tr>
<tr><td>2026.08.08</td><td><a href="https://arxiv.org/pdf/2608.08016">EgoTrack3D: A Modular Framework for Egocentric 3D Object Tracking</a><details><summary>摘要</summary>EgoTrack3D是一个面向自我中心RGB视频的模块化3D目标跟踪框架，旨在解决快速视角变化和部分遮挡下动态3D场景重建的难题。该方法将2D分割掩码提升到全局3D坐标系，并通过基于点的运动评分机制和基于体素的合并启发式策略来关联目标轨迹。论文的主要创新点如下：<br>
◆ 提出模块化框架，直接从自我中心RGB视频重建并维护动态3D场景表示，突破了现有方法主要针对显式交互或静态场景的局限。<br>
◆ 设计基于点的运动评分与基于体素的合并启发式相结合的关联机制，能够同时处理静态和动态目标的持续3D跟踪。<br>
◆ 在Aria Digital Twin数据集上，PCL指标相对最强基线提升11%，验证了框架在复杂动态场景中的准确性。<br>
◆ 在退化条件下用稀疏3D边界框估计替代稠密深度图，并结合交互引导的动态关联，展示了系统在真实部署约束下的鲁棒性。</details></td></tr>
<tr><td>2026.08.07</td><td><a href="https://arxiv.org/pdf/2608.07797">Drone-Assisted UAV-UGV Collaboration for Autonomous Navigation in Snow-Covered Terrain</a><details><summary>摘要</summary>本文针对高海拔积雪环境中传统导航方法失效的问题，提出了一种无人机-无人车协同的自主导航框架。该系统通过空中视角引导地面车辆在能见度低、地形不稳定的复杂场景中安全行驶。<br>
◆ 设计了一种定制化的高效U-Net语义分割网络，结合新颖的合成雪景数据增强策略，在满足实时性计算约束的同时实现了96.5%的道路分割精度。<br>
◆ 采用扩展卡尔曼滤波（EKF）融合机载GPS与IMU数据，将无人机定位的最大观测位置误差控制在±0.5米以内。<br>
◆ 基于YOLOv5目标检测与无人机RGB-D深度相机构建视觉跟踪流水线，实现对无人车位置的精准估计。<br>
◆ 提出结合分割信息的动态路径规划算法，能够针对积雪漂移实时调整路径，显著降低导航偏差。<br>
整体而言，该工作通过空中感知与地面执行的协同，有效解决了雪盖地形下的自主导航难题，验证了多平台协作在极端环境中的应用价值。</details></td></tr>
<tr><td>2026.08.07</td><td><a href="https://arxiv.org/pdf/2608.07751">CoCoNav: Conformal Control for Safe Robot Navigation in Crowds</a><details><summary>摘要</summary>CoCoNav提出一种结合在线共形校准与运行时认证规划的人群导航框架，旨在解决行人运动预测误差不确定且可能漂移下的安全高效导航问题。现有反应式方法易产生振荡行为，预测式规划器常将预测视为精确或采用受限误差模型，而将保守不确定性集作为硬约束还会导致模型预测控制不可行。<br>
◆ 提出一种面向特定预测时域的共形比例-积分控制器，自适应调节轨迹误差边界以调控长期经验覆盖率，使系统能响应预测误差的动态变化。<br>
◆ 设计&quot;先松弛后验证&quot;规划机制，通过软约束MPC生成名义轨迹以保证求解器可行性，再将名义轨迹与应急机动一起基于已校准边界进行运行前安全认证。<br>
仿真和四足机器人实验表明，CoCoNav在避碰安全、任务成功率和导航效率之间取得了优于对比基线的良好平衡。</details></td></tr>
<tr><td>2026.08.07</td><td><a href="https://arxiv.org/pdf/2608.06688">CrossTracer: Cross-Embodiment Navigation via VLA Model Reasoning and Trace Residuals Adapting</a><details><summary>摘要</summary>CrossTracer针对跨形态机器人导航中VLA模型忽略机器人本体运动约束的痛点,提出了一种基于自适应轨迹残差的两层框架,实现了语义推理与物理可行性之间的统一。框架将导航计划表示为归一化的图像平面航点,作为跨形态泛化的统一接口。<br>
◆ 提出VL-Tracer模块,基于预训练VLA模型根据自我中心观测和灵活的目标描述预测初始导航轨迹<br>
◆ 提出CE-Adapter细化模块,通过视觉可通行性线索、机器人本体身份和初始轨迹预测本体条件化的残差修正<br>
◆ 提出CE-RRT*算法,将全景分割转换为机器人条件化的可通行性代价图,自动生成成本最小化的像素空间轨迹,避免昂贵的人工标注<br>
◆ 构建NaviTrace基准,全面测试从观测、语言指令和机器人类型生成本体一致导航轨迹的能力,总分45.68超越Gemini-2.5-Pro达10.01分,提升28.1%<br>
◆ 在轮式和腿足机器人上完成真实部署,验证了导航成功率和执行效率的提升,体现了方法的实用价值。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06439">A Low-Latency ASIC Architecture for Real-Time Line Segment Detection</a><details><summary>摘要</summary>本文提出了一种面向实时线段检测的低延迟ASIC架构，基于步长算法并针对硬件实现进行了深度优化，旨在解决传统深度学习方法资源消耗大、经典算法延迟不稳定的难题。该架构采用全流水线设计，每个时钟周期处理一个像素，具有确定性延迟特性，在45nm CMOS工艺下实现VGA分辨率325 FPS、全高清48 FPS的吞吐量，功耗仅25.54 mW，面积为0.412 mm²。<br>
◆ 基于步长算法的硬件定制化设计，将五种ASIC优化技术融合：寄存器式行缓冲与数据复用、无乘法器MCM滤波、8类角度量化、类CAM的关联存储单周期匹配，以及优化的重复线段去除机制。<br>
◆ 全流水线单像素/周期处理架构，实现确定性低延迟，适合实时嵌入式视觉系统。<br>
◆ 在45nm工艺下相比90nm Line Hough变换ASIC，功耗降低49%，帧率提升超过1.6倍，125 MHz时VGA分辨率可达406 FPS，性能优势显著。<br>
◆ 以极小的芯片面积（0.412 mm²）和低功耗（25.54 mW）满足边缘计算场景对实时性、低功耗与小型化的综合需求。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.05746">Acoustic-driven millimetric helical robot: ultrasonic synergistic manipulation in confined fluidic environment</a><details><summary>摘要</summary>本文针对毫米尺度机器人在受限生物环境中声学驱动推进效率不足的问题，提出了一种协调多声场协同操控策略。该方法通过声辐射力与声学流动的协同作用，实现了毫米级螺旋机器人的可控运动，并显著提升了推进性能。通过多物理场仿真捕捉了复合声场下机器人的动力学行为，并在实验中验证了其平面导航、倾斜爬升和垂直运动等能力。半自主导航实验进一步证实了超声协同显著提升了机动性能，体外猪静脉血管测试表明该策略在生物相关受限条件下支持单向和往复运动。这些发现为声学微操控向毫米尺度拓展提供了机理依据，有助于推动需要灵活可控运动能力的生物医学应用。<br>
◆创新点1：提出协调多声场协同操控策略，将声辐射力与声学流动耦合，突破毫米尺度机器人在受限环境中推进效率不足的瓶颈。<br>
◆创新点2：通过多物理场仿真与实验相结合，系统揭示了复合声场下毫米级螺旋机器人的动力学机制。<br>
◆创新点3：在猪静脉血管等生物受限环境中验证了单向与往复运动能力，拓展了声学操控在生物医学领域的应用前景。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.05586">PathCover: A Fast Convex Decomposition along a Path via Randomized Iterative Space Partitioning (RISP) on Point Clouds</a><details><summary>摘要</summary>针对自主机器人导航中实时走廊生成的计算瓶颈,本文提出PathCover框架及其核心算法RISP,直接从原始点云数据构建凸多面体走廊。<br>
◆ 提出RISP随机化迭代空间划分算法,在温和概率消除条件下实现期望线性时间复杂度,比现有走廊生成方法快一个数量级,同时保持相当的走廊体积。<br>
◆ 沿任意无障碍参考路径生成重叠的无障碍凸多面体序列,可安全约束下游MPC和轨迹优化问题。<br>
◆ 数学上严格证明算法有限步终止,并保证沿参考路径的连续推进。<br>
◆ 在合成与真实LiDAR数据集上完成基准测试,并通过四旋翼高保真仿真与搭载实时LiDAR的四足机器人实物部署完成端到端验证,证实了算法的实时性与实用性。</details></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.04732">Toward Integrating Adaptive Experience Replay and Online Uncertainty Estimation in Safe Actor-Critic Optimal Control</a><details><summary>摘要</summary>本文针对安全强化学习中障碍物过滤、不确定性估计与经验回放通常被分开处理的问题，提出了一种集成式安全Actor-Critic最优控制架构。在该架构中，不确定性估计在线更新控制屏障函数所用的障碍几何形状，滤波干预与估计残差共同决定回放优先级，并且评论家从实际执行的动作而非标称动作中学习。作者在二维机器人导航任务中，对六种组件匹配的配置在相同训练预算、随机种子和扰动下进行了系统比较，包括中等后训练测试、十一级感知噪声扫描以及乘数为6.0的极端压力测试，在极端测试中集成配置在五个种子中均无接触并到达目标点。<br>
◆ 提出将不确定性估计、安全滤波与自适应经验回放耦合的集成安全Actor-Critic架构。<br>
◆ 利用在线不确定性估计动态更新控制屏障函数所用的障碍几何形状。<br>
◆ 基于滤波干预和估计残差自适应调整经验回放优先级。<br>
◆ 批评家从实际执行动作（而非标称动作）进行学习，更贴合真实控制行为。<br>
◆ 给出有限训练下的回放曝光界和考虑估计误差与可行性的鲁棒屏障条件。</details></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.04723">A Vision-based Control Framework for Real-time Autonomous UUV Operations</a><details><summary>摘要</summary>本文针对无人水下航行器(UUV)在动态、视觉挑战性水下环境中的自主作业需求,提出了一种全集成视觉驱动的实时定位、导航与建图一体化框架。该框架能够在真实运行中同时实现网相对定位和全局定位,并实时生成连续的三维环境地图,显著提升了系统的鲁棒性和适应性。研究团队通过合成数据集(含真值)以及UUV实船自主导航实验对所提方法进行了全面验证,实验结果证明了其实时性能与稳健性。<br>
本文的核心创新点可概括如下:<br>
◆ 构建了面向UUV的全集成视觉定位-导航-建图一体化流水线,实现了多任务协同运行的端到端框架。<br>
◆ 同步支持网相对定位与全局定位双模式,赋予UUV在网箱等受限场景与开阔水域的灵活作业能力。<br>
◆ 在动态、视觉退化等复杂水下条件下实现了连续三维地图的实时构建,提升了环境感知的时间连续性。<br>
◆ 通过合成数据与实船在线实验双重验证,兼顾了算法精度评估与工程落地可靠性,为海洋机器人现场部署提供了技术基础。</details></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.03490">Lightweight 3D Object Detection via Mamba-Based Knowledge Distillation</a><details><summary>摘要</summary>本文针对激光雷达三维目标检测中精度与计算效率难以平衡的问题，提出了一种基于Mamba的轻量化知识蒸馏框架。该方法通过选择性体素空间特征对齐，将强教师模型在目标级别的体素表征迁移到轻量级学生网络中，显著降低了计算开销。实验在公开数据集和真实场景数据上均验证了该方法在保持竞争精度的同时大幅减少计算量。<br>
◆ 提出基于Mamba的轻量化三维目标检测知识蒸馏框架，通过选择性体素空间特征对齐实现教师到学生的知识迁移。<br>
◆ 设计了多分支Mamba教师骨干网络，利用选择性状态空间的线性时间序列建模优势提取高效特征。<br>
◆ 提出了框感知的特征传递机制，通过空间对应的体素特征对齐实现精确的知识传递。<br>
◆ 构建了基于Mamba的投影模块，在教师与学生网络之间实现体素特征的高效对齐与融合。<br>
◆ 在公开数据集和真实数据上的实验表明，该方法在显著降低计算负载的同时保持了与先进方法相当的检测精度。</details></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.03244">UniNav: A Unified World-Action Diffusion Model for Visual Navigation</a><details><summary>摘要</summary>UniNav提出了一种统一的视觉导航框架，将未来视觉观测预测与路径点轨迹生成整合到单一扩散过程中，通过联合去噪视觉与动作token实现预测与决策的统一。<br>
◆核心创新是将世界模型与动作策略融合为单一Transformer扩散过程，同时生成未来图像观测和连续路径点轨迹，避免了传统世界模型所需的昂贵规划rollout。<br>
◆引入几何感知的相机token增强空间定位能力，使模型在复杂环境中具备更准确的空间理解。<br>
◆采用混合训练策略，同时利用带轨迹标注的导航数据和纯视频数据，使模型能够从多样化视频中学习而无需昂贵的动作标注。<br>
◆提出两种推理变体：UniNav-Full联合预测可解释的未来观测及对应轨迹，UniNav-Fast在推理时去除未来图像token以实现0.1秒低延迟的轨迹预测。<br>
在多个导航基准测试中，UniNav在ATE指标上均优于最强基线，实现了精度与效率的平衡。</details></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.07566">The Field Knows: Cross-Dimensional Geometry from Navigation to Black Holes</a><details><summary>摘要</summary>本文提出了一种统一的连续度量场框架，仅通过单一的因果对比损失进行训练，即可跨维度学习几何结构。该框架将场景编码为固定对称矩阵基的系数，组装为李代数元素后指数化，得到黎曼或洛伦兹度量场，从而在同一架构中实现从机器人避障路径规划到黑洞事件视界等多样化几何现象的涌现。<br>
◆ 创新点一：提出统一的连续度量场框架，用单一因果对比损失和同一架构跨维度学习几何结构，无需针对不同任务设计专用模型。<br>
◆ 创新点二：通过将对称矩阵基系数映射到李代数并指数化的方法，可灵活生成黎曼或洛伦兹度量，覆盖正定与不定签名几何。<br>
◆ 创新点三：框架展现出显著的零样本泛化能力，能够捕捉可迁移的几何本质而非记忆特定配置。<br>
◆ 创新点四：在黑洞场景中，因果损失自发演化出具有正确洛伦兹签名的类黑洞结构，表明几何与物理可由统一的学习过程涌现。</details></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.02530">Safe and robust tube-based path-following for robot navigation</a><details><summary>摘要</summary>该论文提出了一种基于Tube控制的安全鲁棒路径跟随导航框架，使机器人在未知且杂乱环境中能够同时实现避障反应式安全性和对目标路径的收敛保证。方法集成了人工矢量场引导与反步控制，构建了标称综合制导与控制方案，并利用障碍函数和李雅普诺夫理论给出了安全与稳定性的形式化证明，通过大量数值仿真验证了框架的有效性。<br>
◆ 提出基于Tube的控制策略，有效抑制未知但有界外部扰动对系统的影响，保证跟踪误差始终处于安全管内。<br>
◆ 设计平滑距离函数，实现连续控制律下的无缝避障，避免传统方法中控制不连续的问题。<br>
◆ 构建统一控制目标，在碰撞规避与路径跟随之间实现动态平衡。<br>
◆ 引入自适应控制分量，进一步增强对外部扰动的鲁棒性。</details></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.02428">DF$^3$: World Modeling via Decoder-Free Feature Forecasting in Autonomous Navigation</a><details><summary>摘要</summary>该论文针对自动驾驶场景中的世界建模与未来状态预测任务,指出传统像素级生成方法计算开销大,基于特征的方法仍依赖重型解码器,存在效率瓶颈。为此,作者提出Decoder-Free Feature Forecasting(DF³)框架,完全在潜在空间中建模世界演化并直接推导任务输出,无需任何解码器,实现了高效的感知与控制一体化。<br>
◆核心创新一是&quot;解码器自由&quot;设计:将可学习的空间查询注入冻结视觉基础模型的末端块,直接提取未来状态表征,从根本上消除了传统解码器带来的计算负担。<br>
◆核心创新二是运动感知的上下文融合机制(MACF):通过粗光流warp与细粒度潜在交叉相关性的统一结合,使查询与历史token表征显式对齐,从而精确预测下一帧特征。<br>
◆核心创新三是任务查询解耦策略:训练一组专用任务查询对预测特征进行探测,使感知预测与下游决策输出在统一框架内高效衔接,具备良好的灵活性。<br>
在公开基准和机器人仿真器的零样本部署实验中,DF³在性能与SOTA方法相当的同时,显著提升了推理效率,展现出在端到端自主导航中的实用价值。</details></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.01222">Resilient Consensus-Based Target Tracking under False Data Injection Attacks in Multi-Agent Networks</a><details><summary>摘要</summary>本文针对多智能体网络中分布式目标跟踪在虚假数据注入攻击下面临的脆弱性问题，提出了一种基于共识的弹性目标跟踪算法。该算法将近乎匀速运动模型与基于饱和度的滤波机制相结合，有效抑制测量中的脉冲式异常扰动，实现鲁棒的分布式状态估计。为应对对抗性攻击，研究引入了基于创新阈值动态检测与隔离机制，可在异常数据污染全局估计前识别并剔除可疑测量。仿真结果表明，增加网络连通性和共识迭代速率可提升估计精度与收敛速度，而合理调节的饱和滤波能在故障抑制与精确估计间取得良好平衡。在局部、协调式及瞬态虚假数据注入攻击下，所提机制能够成功识别被攻陷的智能体并阻止其数据破坏全局估计。整体而言，该研究提供了一种轻量化的容错方案，显著增强了分布式目标跟踪的准确性与抗攻击能力，且不带来过高的通信与计算开销。<br>
◆ 提出融合近匀速运动模型与饱和滤波的共识估计算法，提升对脉冲式测量扰动的鲁棒性。<br>
◆ 设计基于创新阈值的动态虚假数据注入检测与隔离机制，在数据融合前主动排除可疑测量。<br>
◆ 通过仿真验证算法在局部、协调及瞬态等多种攻击场景下的弹性与实用性。</details></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.00406">LOCUS-DT: Localization via Observation-Conditioned Uncertainty Scoring with Digital Twins</a><details><summary>摘要</summary>LOCUS-DT提出了一种基于数字孪生的室内定位框架，将快照定位问题建模为对发射机位置的后验推断，避免了传统单点估计在多模态似然分布下的局限性。系统利用已知环境的射线追踪数字孪�生成候选位置的合成多径剖面，并与实测信道剖面进行比对。<br>
◆ 核心创新在于设计了一种新颖的学习评分函数，仅比较固定数量的主导镜面路径，使其对数字孪生环境建模误差和物理信道估计误差均具有鲁棒性。<br>
◆ 框架在多种环境的集合上进行训练，确保了对未见布局的泛化能力。<br>
◆ 实验基于Sionna射线追踪后端验证，结果表明LOCUS-DT能够比高斯及高斯混合基准方法更准确地捕捉室内定位中固有的尖锐多模态后验结构，从而提升复杂遮挡与多径环境下的定位精度。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-07">2026-07 · 80 篇</h2>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2608.07542">An AI Scientist that Doesn&#x27;t Drift: Taste, Structure, and Falsifiable Findings in a Quadruped Navigation Research Loop</a><details><summary>摘要</summary>本文针对大语言模型驱动的自主研究循环容易陷入局部指标优化、偏离原始假设的&quot;漂移&quot;问题，提出了一种用于四足机器人导航策略泛化研究的新型AI科学家系统。该系统在Karpathy自研循环范式基础上增加了三个核心组件，从而在结构上保证了研究循环的严谨性。<br>
◆ 不可变实验卡片：每次迭代的假设与结果在固定模式下成对记录，被证伪的假设不可事后篡改，确保研究过程可追溯、可证伪。<br>
◆ 角色受限的子智能体：各子代理被严格限定为执行机械性操作，避免主观判断影响实验流程。<br>
◆ kkanbu偏好预言机：以类型化知识图谱形式承载用户研究品味，是系统中唯一被允许做出主观判断的组件，负责决定研究方向。<br>
实验通过在十一条研究线路上对比有无kkanbu的相同循环发现：两支均未漂移，各自主证伪约四分之三的假设，最优策略反而来自无预言机的一支；预言机改变的是研究方向而非分数，它独自探索了测试时自适应，并跨线路迁移了经验教训。文章最终指出，框架保证循环诚实，kkanbu决定循环看向何处。</details></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.28560">X-NavDP: Generalizing Navigation Diffusion Policy to Novel Behavior and Embodiments with Group Q-score Reweighted Matching</a> · <a href="https://yty-sky.github.io/x-navdp-project-page">代码</a><details><summary>摘要</summary>本文针对预训练导航扩散策略在新形态和复杂场景中泛化能力不足的问题，提出了一种数据高效的扩散强化学习后训练框架GQRM。由于扩散策略的似然难以计算，传统策略梯度方法在此场景下不稳定且探索效率低，研究者通过引入自举式探索策略和分组Q值归一化机制来稳定扩散策略的强化学习训练，并保留了预训练策略的先验知识。最终得到微调策略X-NavDP，在异构机器人形态的分布式在线RL训练后，仿真和真实场景中的跨形态视觉导航性能均达到最优水平，整体成功率从61.20%提升至84.28%，真实困难场景从10%提升至65%。<br>
◆自举式探索与行为扰动机制：在保留预训练策略先验的同时实现高效探索，避免破坏已有导航能力。<br>
◆分组Q值归一化与重加权得分匹配：通过计算每条轨迹在每个状态上的价值，实现稳定且高效的扩散策略强化学习更新。<br>
◆跨形态异构机器人协同训练框架：支持多种机器人形态同时进行分布式在线RL训练，显著提升策略对不同本体的泛化能力。</details></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.27922">Learning Social Robot Navigation By Sensing Human Legs</a><details><summary>摘要</summary>本文针对移动机器人在行人环境中导航的问题，指出传统方法将行人简化为圆形等几何形状，忽略了2D LiDAR近地面扫描时主要观测到的是腿部运动而非完整人体的关键事实。为此，作者提出了CALF（Convolutional Attention for Leg Features）端到端神经网络架构，结合卷积层、注意力机制和MLP直接从LiDAR扫描中解析腿部运动特征并生成安全导航指令。<br>
◆ 提出CALF网络架构，首次将卷积、注意力机制与MLP结合，直接从LiDAR扫描数据中学习腿部运动特征并输出导航策略，突破了将行人简化为几何形状的传统范式。<br>
◆ 构建LegNav轻量级2D仿真器，集成了2D LiDAR光线追踪与新颖的行人步态模型，为基于深度强化学习的端到端训练提供了高效平台。<br>
◆ 基于JAX实现LegNav，单消费级GPU一小时即可完成训练，并通过TurtleBot 4实现零样本真实场景部署，验证了方法的实用性和社交合规性。</details></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27418">Context-Informed Ship Trajectory Prediction via Conditional Attention</a><details><summary>摘要</summary>本文针对船舶长期轨迹预测这一海事安全关键问题，指出现有Transformer方法仅依赖历史运动学状态、将环境变量作为对等特征处理，忽略了天气对船舶动态的单向调制作用。提出Conditional Informer编码器-解码器架构，将轨迹预测重新建模为条件生成任务，核心包含两项创新。<br>
◆Conditional Attention机制：通过交叉注意力使船舶状态显式查询环境上下文，编码了环境调制船舶动态但不反之的物理先验，区别于传统的联合分布建模方式。<br>
◆Modality Masking训练策略：针对传感器间歇性失效场景，通过随机掩码环境模态防止模型走捷径学习，保障传感器回退时的预测鲁棒性。在AIS和ERA5数据上的大量实验表明，该方法在上下文可用时预测精度较基线提升15.4%，且在传感器回退时将误差降低近一个数量级。</details></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.19880">EA-Nav: Learning Safe Visual Navigation Policies with Embodiment Awareness</a><details><summary>摘要</summary>EA-Nav提出了一种基于模仿学习的跨具身视觉导航框架，旨在解决不同形态智能体因相同视觉观测对应不同动作而导致的动作歧义问题。该方法采用模块化的多阶段设计，在预训练阶段从互联网视频中构建跨具身导航数据集，并将具身几何信息作为条件令牌注入模型，从而有效降低动作预测的歧义性。在微调阶段，作者设计了基于解耦架构的多模态信息注入机制，通过轨迹增广策略生成高风险样本，分别训练空间感知与风险感知修正模块，使模型能够显式地融合具身几何信息以实现安全导航。<br>
◆ 从互联网视频中构建跨具身导航数据集，并引入具身几何作为条件令牌，缓解了相同观测下动作歧义的问题。<br>
◆ 提出基于解耦架构的多模态信息注入机制，将视觉、几何等异构信息分别处理后再融合，增强策略对不同具身的适应性。<br>
◆ 设计轨迹增广策略生成高风险样本，分别训练空间感知与风险感知修正子模块，将具身几何显式融入到安全导航决策中。</details></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.26165">DVPSFormer: Efficient Online Depth-aware Video Panoptic Segmentation for Autonomous Driving</a> · <a href="https://royyang0714.github.io/DVPSFormer">代码</a><details><summary>摘要</summary>这篇论文提出了DVPSFormer，一种面向自动驾驶的统一在线4D场景理解架构，旨在同时完成度量深度估计、语义分割和实例跟踪，解决现有深度感知视频全景分割方法计算开销大、依赖多阶段管线或离线跟踪的问题。<br>
◆ 显式场景离散化（ESD）机制：利用分割查询分别表征前景与背景区域，为深度解码提供结构化场景表示。<br>
◆ 离散到连续（D2C）深度头：基于ESD输出以单次前向解码度量深度，将语义学习与几何学习紧耦合并显著降低推理延迟。<br>
◆ 在线多数投票（OMV）机制：在实例跟踪阶段利用时序一致性精化分类结果，提升跟踪的稳定性与准确性。<br>
该方法在Cityscapes-DVPS和SemKITTI-DVPS基准上均刷新了最优性能，为在线机器人感知提供了一套高效且简洁的解决方案。</details></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.24409">Accuracy potential of visual localization exploiting high-end street-level imagery</a> · <a href="https://fhnw-muttenz-vl-dataset.github.io/">代码</a><details><summary>摘要</summary>本文针对视觉定位在测量级精度需求下的潜力尚未被系统研究这一空白,提出了一套完整的解决方案。研究的核心动机是现有公开户外数据集缺乏亚厘米级真值位姿,无法满足测绘级评估要求。<br>
主要创新点如下:<br>
◆ 提出了一种可扩展的视觉定位流水线,直接以高精度地理参考的街景图像作为场景表示,并融合先验引导的参考候选选取、即时局部SfM重建与PnP位姿估计,实现了高精度定位。<br>
◆ 发布并开源了FHNW Muttenz真实数据集,覆盖连续10公里街道网络,包含两次相隔约1.5年的移动测量采集数据、四种相机与五个典型场景,所有图像经过精确配准,可提供亚厘米级6自由度真值位姿。<br>
◆ 基于该数据集,首次系统评估了视觉定位达到1至5厘米平移精度和0.05至0.1度旋转精度的潜力,最佳条件下可达1厘米和0.03度,证明视觉定位可与测量级GNSS互补,为消费级设备实现全自动三维地理空间数据采集铺平道路。</details></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.20071">GaussianSeed: Hierarchical Gaussian Seeding for High-Resolution 3D Occupancy Prediction</a> · <a href="https://github.com/Athameral/GUSD">代码</a><details><summary>摘要</summary>该论文针对以视觉为中心的3D占据预测在高分辨率下计算成本过高的问题，提出了GaussianSeed框架。<br>
◆提出渐进式多尺度高斯占据预测框架，将高斯基元组织成由粗到细的层次结构，有效绕开了密集表征的内存瓶颈，实现了0.1米空间分辨率下的实时推理能力。<br>
◆构建了TJScenes全景六相机占据数据集，提供0.1米精细标注，可用于高分辨率几何感知的全面评估。在Occ3D-nuScenes和TJScenes上的大量实验表明，GaussianSeed在所有评估方法中延迟最低，同时保持极具竞争力的精度，推进了高分辨率3D占据预测的效率与质量前沿。该工作的核心价值在于为自动驾驶和机器人导航提供了一种高效且高质量的密集场景表征新范式。</details></td></tr>
<tr><td>2026.07.26</td><td><a href="https://arxiv.org/pdf/2607.23743">Learning Traversability-Aware Global Planners for Long Horizon Off-Road Navigation</a><details><summary>摘要</summary>这篇论文针对越野大范围自主导航难题,提出了一种融合航拍数据学习可通行性地图的全局规划方法。其核心思想是利用人类驾驶GPS轨迹作为监督信号,同时结合LiDAR自监督几何先验,从卫星影像、航空LiDAR和矢量地图中直接学习连续的越野可通行性表征。<br>
◆提出一种无需密集标注的可通行性学习范式,仅依赖人类轨迹监督与LiDAR几何先验即可训练,克服了航拍数据标注稀缺的瓶颈。<br>
◆发布了一个大规模公开数据集,涵盖299个场景约1244平方公里多样地形,并配有1130公里人类驾驶轨迹。<br>
◆在Clearpath Warthog实地测试中,七个路线上的规划路径长度仅比人类路径长3.66%,相比仅使用局部规划器减少约85%的人工干预,显著提升了长距离越野自主导航的可靠性。</details></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22226">Offline Vision-Language Navigation with Geometric Goal Localization for Outdoor Environments</a><details><summary>摘要</summary>本文针对户外视觉语言导航(VLN)系统过度依赖云端基础模型、无法离线运行的问题,提出了面向完全本地化部署的解决方案。<br>
◆ 首次系统性地对17个边缘可部署小型语言模型(SLM)与4个在线API在机器人导航指令分解任务上进行了基准测试,涵盖三种计算平台,准确率和延迟方面均提供了选型指导。<br>
◆ 提出了一种轻量级的语义-几何混合目标定位框架,融合开放词汇目标检测、提示式分割与LiDAR几何信息,可在几何观测不可靠时保持视觉方位引导。<br>
◆ 集成上述技术构建了Edge-BehAV系统,作为BehAV架构的完全本地化扩展,支持云独立的行为引导导航。<br>
实验结果表明,最佳离线SLM在指令分解性能上可与最强云端API媲美,运行速度约快9倍且无需网络;目标定位框架将平均目标距离误差从2.05米降至0.20米;完整系统在32次闭环户外试验中成功31次。</details></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22225">Safe Learning Predictive Control for Ego-World Robotic Systems</a><details><summary>摘要</summary>本文针对共享环境中自主导航的安全避障问题，提出了SOWL-MPC，一种基于学习的预测控制策略，应用于作者新提出的&quot;自我-世界&quot;机器人框架。系统仅依赖噪声状态测量，通过稀疏变分高斯过程（SVGP）推断世界机器人潜在控制策略的后验分布，并利用在线变分条件（OVC）方法随流式数据持续更新。学习的策略经非线性动力学的近似矩传播后输入到不确定性感知模型预测控制（MPC）中，从而实现自我机器人的安全机动。<br>
◆ 提出了&quot;自我-世界&quot;机器人框架这一新场景，其中世界机器人的控制策略完全未知，自我机器人需通过在线学习推断其行为以实现安全避障。<br>
◆ 融合稀疏变分高斯过程与在线变分条件机制，实现对潜在策略后验分布的实时流式更新，仅需噪声状态观测。<br>
◆ 通过非线性动力学的近似矩传播将学习到的不确定策略前向预测，并嵌入不确定性感知MPC，兼顾安全性与实时性。<br>
◆ 通过ROS 2大规模蒙特卡洛仿真及真实室内机器人硬件实验，验证了方法的实时可行性与安全保障。</details></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.21964">ACME: A Multi-Cultural, Multi-Embodiment Social-Navigation Dataset</a><details><summary>摘要</summary>该论文提出了ACME数据集，旨在解决现有社交导航数据集在文化、地理和交互多样性方面的不足，通过在5个国家8个地点使用7种机器人平台进行大规模采集。<br>
◆多文化多机器人形态：首次构建跨5国8地、涵盖7种机器人平台的大规模社交导航数据集，包含29.35小时机器人本体数据和43.5小时顶部行人追踪数据。<br>
◆显式人机交互：聚焦目标驱动的社交导航行为，并通过机器人语音主动与行人交互，区别于以往被动观察式的数据采集方式。<br>
◆多模态数据完备性：提供3D/2D场景特征、里程计、交互信息及人工标注的行人轨迹，同时支持人类可读和原始二进制两种数据格式以降低使用门槛。<br>
◆场景与行为多样性：经定性和定量分析验证，ACME包含更具挑战性的场景和更广泛的行人行为分布，有助于训练更鲁棒的社交导航策略和行人轨迹预测模型。</details></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21438">DAPM: UAV Monocular Depth Estimation from Any Height, Pitch, Roll and FOV</a> · <a href="https://github.com/ThisIsLT/DAPM">代码</a><details><summary>摘要</summary>本文针对无人机在高度、俯仰、滚转及视场角连续变化下的单目深度估计难题,提出DAPM框架,通过理论分析建立了无人机视角与观测距离之间的几何对应关系,实现了相机位姿与深度的联合估计。<br>
◆ 首次建立了无人机视角角度的量化表征体系,基于地平面参考推导出视角与视距的严格几何对应关系,为后续模块设计提供理论基础。<br>
◆ 提出理想地面深度(IGD)模块,利用推导的几何关系实施密集的相机位姿监督并增强深度特征表达。<br>
◆ 设计由粗到精的渐进式量化分箱(PQB)模块,通过渐进式监督和分层量化分箱策略,提升复杂航拍场景下的深度估计鲁棒性。<br>
◆ 发布UAPD数据集,涵盖位姿参数的全面连续分布,为评估方法在多变视角下的泛化能力提供基准。<br>
◆ 在UAPD数据集上的实验表明,DAPM在深度估计和相机位姿估计指标上均达到当前最优性能。</details></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21400">VoLN: Vision-Only Long-Horizon Navigation---Paradigm, Benchmark, and Method</a> · <a href="https://admire-ljb.github.io/VoLN-UAV/">代码</a><details><summary>摘要</summary>本文提出了一种全新的导航范式Vision-Only Long-Horizon Navigation (VoLN),将传统视觉语言导航(VLN)中由外部指令提供的路线相关信息,转化为由智能体在线检测和解读的场景内局部可观测线索,使其更贴近真实无GPS开放环境下的部署需求。<br>
◆ 提出VoLN新范式:以目标视图指定目的地,路线信息仅通过场景内局部可观测信标获取,智能体需在线检测、解释并选择信标,摆脱对外部指令空间先验的依赖。<br>
◆ 构建VoLN-UAV基准:包含7,210个航拍导航任务,融合长视野目标飞行、连续三维运动、大视角变化及上下文相关信标选择,覆盖五种测试环境。<br>
◆ 设计VoLN-MLLM基线方法:将自监督视觉特征与结构化语义空间对齐,基于观测历史、目标视图、检索的视觉语义token及本体感知预测短视野航点段。<br>
在Test-Unseen分割上,Easy、Normal、Hard难度成功率分别为7.4%、4.5%和1.8%,初步验证了VoLN的可行性,同时揭示了长视野证据整合、跨视角目标匹配及闭环稳定性等核心挑战。</details></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.20772">Socially Consistent Multi-Robot Navigation Using Decoupled Planning and Trajectory Coordination</a><details><summary>摘要</summary>本文针对人机共存环境中多机器人导航的社会一致性问题，提出了一种部分去中心化框架，将全局路径规划与轨迹协调解耦，以提升机器人行为的可预测性和社会合规性。现有方法多关注短时局部避障，缺乏长时序社会一致性机制，导致运动不可预测且效率低下。该工作通过在路径规划阶段引入宏观社会规范约束，从源头保证行为的可预测性，并利用多机器人共享路径构建社会图谱以强化路径一致性、降低重复规划开销。<br>
◆ 提出一种嵌入社会规范代价的改进A*路径规划器，将宏观社交礼仪编码到全局路径生成阶段，从规划源头保障路径的可预测性和社会合规性。<br>
◆ 引入跨机器人共享的社会图谱机制，通过复用已建立的社会路径强化路径一致性，显著减少未来规划计算量。<br>
◆ 将多机轨迹协调问题建模为混合整数凸规划问题，利用社会约束路径的涌现结构实现高效无冲突轨迹求解，能够良好扩展至大规模机器人集群并支持动态任务分配。</details></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.19971">Unified Prediction and Planning via Conflict-Aware Disjoint Parameter Training</a><details><summary>摘要</summary>本文针对拥挤环境中机器人导航的预测与规划耦合问题，提出了一种统一的紧凑模型框架。核心发现是当预测和规划任务共享参数时会出现&quot;技能冲突&quot;现象，即不同任务争夺相同权重导致模型无法充分专精化。<br>
◆ 提出了技能冲突概念，揭示了统一模型中预测与规划任务因参数重叠而产生的表征竞争问题。<br>
◆ 设计了基于模型合并的分离参数训练框架DPT，通过分布式参数学习让各任务在合并前占据不同关键参数区域，从而保留各自核心能力。<br>
◆ 采用稀疏合并策略，仅整合各任务最具影响力的参数而非全部参数，避免相邻特征干扰，提升表征效率。<br>
◆ 验证了DPT可与多种现有合并方法并行兼容，在JRDB和JTA等标准人群导航基准上均取得优越性能，证明了其通用性与有效性。</details></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.19850">SOPD-SocialNav: Selective On-Policy Distillation for Vision-Language Social Navigation</a><details><summary>摘要</summary>该论文针对视觉语言模型在社交机器人导航中部署困难的核心矛盾,提出了一种选择性在线策略蒸馏方法SOPD-SocialNav,旨在将大型教师VLM的社交导航知识高效迁移到轻量级学生VLM中,既保证模型可部署性又保留社交推理能力。<br>
◆ 提出基于熵的token选择机制,通过教师模型的不确定性识别具有社交语义价值的决策token,同时抑制来自低熵token(对应平凡导航状态)的梯度传播,从而实现有针对性的知识蒸馏。<br>
◆ 设计温度控制的Jensen-Shannon散度目标函数,在被选中的token上对齐学生与教师的分布,使蒸馏过程更加稳定且符合社交导航任务的实际需求。<br>
◆ 在SNEI和MUSON基准上的实验表明,SOPD在动作预测、感知一致性和推理一致性三个维度上均显著优于监督微调、离线蒸馏及标准在线蒸馏等基线方法。<br>
◆ 通过在Scout Mini机器人上的真实部署验证,在对话和排队等典型社交场景中,蒸馏后的轻量模型能够生成更加符合社会规范的导航行为,证明了方法的实用性和有效性。</details></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.19719">Koopman Dreamer: Spectrally Constrained Latent Dynamics for Stable World-Model Imagination</a><details><summary>摘要</summary>Koopman Dreamer将Koopman算子理论融入Dreamer框架，提出一种谱约束的确定性潜在动力学核心，旨在解决长视野潜在轨迹想象中误差累积与模态持久性难以直接控制的问题。<br>
◆ 采用二维旋转-缩放模块作为动力学骨架，通过有界半径显式约束阻尼、旋转和近周期模态。<br>
◆ 结合线性与低秩双线性动作项建模全局与状态依赖控制效应，并以随机状态调制补充局部修正信息。<br>
◆ 联合后验EMA教师目标、一步一致性、多步展开与开环观测预测进行训练，缓解后验训练与先验想象之间的分布不匹配。<br>
◆ 推导出多步展开误差上界，分离谱放大、双线性交互、随机失配与建模残差各自的贡献，阐明误差衰减与长期信息保留之间的权衡。<br>
◆ 在DeepMind Control Suite与UAV-LiDAR自主导航任务上的实验验证了模型在长视野潜在轨迹稳定性与闭环控制性能方面的优势。</details></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.19274">Eversion-based robots can enable safe access,steering and endoscopic imaging within the spinal subarachnoid space</a><details><summary>摘要</summary>该论文针对脊髓蛛网膜下腔内导航难题，提出一种直径2毫米的柔性外翻生长机器人平台，通过压力驱动的尖端外翻机制实现无摩擦扩展与转向，并集成微型内窥镜进行实时鞘内可视化。<br>
◆采用外翻生长机制，将运动局限于远端尖端，显著减少部署体与组织的相对滑动，从根本上降低界面摩擦和剪切损伤风险。<br>
◆结合计算建模、幻影体实验及完整人体尸体实验进行多层次机械验证，幻影实验中平均交互力较推送式降低65.2%，峰值力降低48%。<br>
◆在人体尸体中实现从标准腰椎入路跨越多个椎体水平150毫米受控延伸，术后解剖未观察到硬脊膜或神经结构宏观损伤。<br>
该研究首次在完整人类脊髓解剖中实现外翻机器人的机械表征与多模态验证，为未来鞘内干预技术奠定了量化和程序基础。</details></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.18887">NaviAIS: A Scenario-Level Vessel Trajectory Prediction Dataset withVectorized Lane Priors and the NaviLane Forecasting Framework</a><details><summary>摘要</summary>针对现有船舶轨迹预测数据集采样不统一、缺乏结构化航道信息的问题，本文提出了NaviAIS标准化场景级数据集与NaviLane预测框架两大贡献。NaviAIS将多船历史与未来轨迹组织在统一时间窗和局部坐标系下，并提供栅格化可航行地图、矢量化航道先验、航道图与结构化地图表示，弥补了公开AIS资源在环境感知与可复现性方面的不足。<br>
◆ 贡献一：NaviAIS数据集，在统一时间窗口与局部坐标系下组织多船轨迹，融合矢量化航道先验与结构化地图，同时支持矢量化航道、多场景覆盖与开放访问。<br>
◆ 贡献二：NaviLane预测框架，采用分层宏动作设计实现由粗到细的多模态轨迹生成。<br>
◆ 提出轨迹-地图联合编码机制，构建统一的场景表征。<br>
◆ 设计离散宏动作码本生成多模态候选轨迹，并结合残差细化模块提升局部几何与动力学一致性。<br>
◆ 引入基于世界模型的后果感知评估器，对候选轨迹按交互风险与环境可行性进行排序。实验证明该框架在单模态与多模态设置下均优于代表性基线，验证了结构化航道先验、分层多模态生成与后果感知评估的有效性。</details></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.18659">Broken Gates: Re-evaluating Web Bot Defenses in the Age of LLM Agents</a><details><summary>摘要</summary>本文针对大语言模型驱动的浏览器智能体对Web安全的威胁，系统评估了现有机器人防御机制的有效性。研究覆盖了7种商业验证码求解服务与6种LLM智能体在hCaptcha、reCaptcha v2/v3及Cloudflare Turnstile上的对抗表现，涉及云端、自托管、AI辅助及浏览器扩展等多种部署形态。<br>
◆ 证明交互式挑战型防御对商业求解服务几乎完全失效，后者以极低成本实现近乎100%的绕过率。<br>
◆ 表明LLM智能体在配备专用求解模块时同样能高效击败各类验证码挑战。<br>
◆ 通过细粒度交互轨迹分析，揭示非交互式防御（如reCaptcha v3）的韧性并不源于行为判别能力。<br>
◆ 发现行为特征几乎相同的两个智能体在非交互式防御下结果截然不同，证实执行环境的真实性才是决定性因素。<br>
◆ 指出当前非交互式防御的安全边界实际位于环境层，对机器人管理系统的设计与评估具有重要启示意义。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.18200">Learning Adaptive Safety Margins for Visual Navigation</a><details><summary>摘要</summary>本文针对室内杂乱环境中固定安全裕度难以兼顾保守与激进这一痛点，提出了一种基于上下文条件的安全评论器，用于对扩散规划器生成的轨迹候选进行自适应排序与可靠筛选。该评论器将安全裕度分解为三个互补目标：包含净空预算惩罚与控制屏障函数残差的安全项、融合平滑度与安全门控绕行比惩罚的效率项，以及将学习预算锚定于实际ESDF净空的距离约束匹配项，从而在抑制绕路的同时避免近边捷径和裕度坍塌。训练阶段先在仿真中利用特权ESDF几何训练评论器，再通过两阶段师生蒸馏迁移为仅依赖RGB-D的感知版选择器。实验在HM3D与MP3D的PointGoal导航及跨数据集场景下取得了最高的成功率和SPL，并零样本部署到Unitree G1人形机器人，无需任务级调参。<br>
◆ 提出上下文条件安全评论器，将自适应净空偏好分解为安全、效率与距离匹配三项耦合目标，缓解固定裕度在保守与激进之间的失衡。<br>
◆ 设计安全门控绕行比惩罚与控制屏障函数残差联动机制，显式抑制近边捷径并防止裕度坍塌。<br>
◆ 采用特权ESDF到纯感知的两阶段师生蒸馏，使评论器在仅输入RGB-D时仍逼近特权几何的评判能力。<br>
◆ 实现从仿真训练到Unitree G1人形机器人真实室内场景的零样本跨平台迁移，无需任务级参数调整。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17984">Distilling Global Traversability Priors for Image-based Affordance Prediction in Off-road Environments</a><details><summary>摘要</summary>该论文针对非结构化越野环境中自主导航存在的短视问题展开研究。传统基于LiDAR或相机构建的度量地图受限于深度感知范围,导致机器人在长距离任务中只能做出次优的局部决策。为解决这一瓶颈,作者提出直接从第一人称视角图像中提取长距离可通行性前沿,弥补了测距范围之外的信息缺失。<br>
◆ 利用卫星影像为图像/位姿数据集计算全局可行导航路径,以此作为监督信号训练网络,显著减少了对大量人工演示数据的依赖。<br>
◆ 将全局可通行性先验知识蒸馏到基于图像的affordance预测模型中,使机器人能够感知超视距的可通行区域。<br>
◆ 在多个离线基准测试中,所提方法相比现有方法性能提升超过10%,并在真实环境实验中有效减少了人工干预次数。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17852">Lifelong Localization in Dynamic Indoor Environments Combining Odometry with Sparse Distance Sampling</a><details><summary>摘要</summary>本文针对动态室内环境下的机器人终身定位问题,提出了一种结合里程计与稀疏距离采样的鲁棒定位框架。该方法利用少量距离样本为机器人位置提供鲁棒先验,能够实时解决&quot;机器人绑架&quot;问题,并在长时间运行中与里程计融合以收敛到真实位姿。<br>
◆ 基于真实环境数据建立动态障碍物模型,使定位框架能够适应环境变化,在静态和动态环境下均能保证收敛性。<br>
◆ 通过稀疏距离采样(仅16个样本)实现了与全LiDAR SLAM相当的定位精度,大幅降低传感器成本、存储空间和传输带宽需求,同时保护隐私。<br>
◆ 方法具有理论保证,在环境静态或动态变化已被正确学习时,均可证明收敛到机器人真实位姿。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17699">SLAM in Low-Light Environments: Project Report</a><details><summary>摘要</summary>本文针对低光照环境下RGB相机的SLAM性能问题，系统评估了六种代表性系统在LaMARia数据集五个不同难度序列上的表现，涵盖特征法、直接法、滤波法和学习法四大范式。实验发现，仅有Kimera-VIO能完整跟踪全部序列，DPVO和DPV-SLAM虽不丢失但绝对误差约100米，而ORB-SLAM3、DSO和OpenVINS在困难或低光序列上普遍失败或发散。<br>
◆首次对六种主流SLAM范式在低光环境下的鲁棒性进行统一基准对比，填补了该场景下评估体系的空白。<br>
◆提出低光稳定跟踪需同时具备惯性融合与全局优化两个条件的结论性判断，为系统设计提供明确指引。<br>
◆揭示纯视觉SLAM在极端光照下的能力边界，指出低光专用学习前端或多传感器互补是未来突破方向。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17646">Configuration-Induced Passive Self-Rotation for Perception-Enhanced Autonomous Flight</a><details><summary>摘要</summary>该论文针对受限与杂乱环境中自主飞行受限于机载传感器视场有限的问题，提出了一种构型诱导的被动自转三旋翼无人机以增强感知能力。研究首先指出，被动自转虽能扩展扫描视场覆盖，但存在扫描刷新率与飞行性能之间的固有权衡。核心思路是将后臂构型参数作为设计自由度来调节被动自转的工作点，从而在机体层级实现二者平衡。同时，论文构建了融合规划与控制的分层自主框架，保障持续自转条件下的敏捷鲁棒飞行。进一步地，针对航点巡检任务设计了引导点重规划策略以提升任务级覆盖。多场景真实飞行实验验证了该方法在高速轨迹跟踪、抗扰动与杂乱环境自主导航中的有效性。<br>
◆ 利用后臂构型参数调节被动自转工作点，为视场刷新率与飞行性能之间的权衡提供无需额外传感器的机体级调节机制。<br>
◆ 构建融合规划与控制的分层自主框架，支持持续被动自转下的敏捷鲁棒自主飞行。<br>
◆ 引入引导点重规划策略，针对航点巡检任务有效提升任务级感知覆盖质量。</details></td></tr>
<tr><td>2026.07.19</td><td><a href="https://arxiv.org/pdf/2607.17058">DROID-ANCHOR: Odometry-Anchored Recurrent Metric Depth Estimation</a><details><summary>摘要</summary>本文提出Metric-DROID，一种端到端的循环神经网络架构，旨在解决单目视觉SLAM系统中长期存在的尺度模糊和尺度漂移问题。核心思路是将本体感知里程计信息作为度量锚点融入DROID-SLAM框架，使视觉重建结果与真实物理尺度对齐，从而实现精确的度量深度估计，为自主机器人导航提供可靠的尺度基准。<br>
◆ LSTM更新算子：将高频里程计序列编码为空间特征图，为迭代优化过程提供持续的度量偏置信号。<br>
◆ 不确定性感知度量后端（BA_odom）：将里程计视为具有学习异方差协方差的几何锚点，通过回归时变度量不确定性Σₒ，自适应平衡视觉重投影残差与度量平移残差，有效抑制轮式滑动和传感器噪声的影响。<br>
◆ 选择性残差微调策略：在保留预训练几何先验的同时实现零样本度量对齐，避免传统微调对原始特征的破坏，提升泛化能力。</details></td></tr>
<tr><td>2026.07.18</td><td><a href="https://arxiv.org/pdf/2607.16956">G2-Nav: Grounded and Guarded Vision-Language Costmaps for Robot Social Navigation</a><details><summary>摘要</summary>G2-Nav提出了一种用于机器人社会导航的视觉语言代价地图框架,旨在解决现有VLM端到端方法不可预测以及指令跟随方法无法实现完全自主的问题。该框架将抽象的社会推理转化为可靠且可解释的视觉语言代价地图,让VLM评估可通行区域和社交目标,而非直接做出规划决策。<br>
◆ 将VLM的社会推理结果翻译为视觉语言代价地图,实现语义推理与规划解耦,提升可解释性和可靠性。<br>
◆ 利用VLM对上游追踪进行语义验证,并对开放集感知中的可通行区域与社交主体进行评估,增强真实场景鲁棒性。<br>
◆ 引入高频安全检查机制以应对系统延迟,在轨迹生成前提供安全防护,保障真实世界部署安全。<br>
通过真实环境实验验证,G2-Nav能够在非结构化场景中实现安全、高效且符合社会规范的自主导航,代码将开源。</details></td></tr>
<tr><td>2026.07.18</td><td><a href="https://arxiv.org/pdf/2607.16926">Splat-based 3D Scene Reconstruction with Extreme Motion-blur</a> · <a href="https://github.com/KAIST-VCLAB/gs-extreme-motion-blur">代码</a><details><summary>摘要</summary>本文针对低光环境下由长曝光时间引起的极端运动模糊问题，提出了一种基于高斯溅射的RGB-D三维场景重建方法。该方法将相机位姿估计与图像去模糊统一在高斯溅射框架下，通过光流与ICP对齐连续RGB-D帧，并利用深度信息优化高斯点位置以提升三维几何精度。<br>
◆ 提出基于光流与ICP的RGB-D帧对齐策略，在快速运动和有限视场条件下实现鲁棒的相机位姿估计。<br>
◆ 将高斯溅射与深度输入结合，通过调整高斯点位置优化深度对齐，同时增强场景表示能力。<br>
◆ 建模曝光期间的相机运动轨迹，通过对比输入模糊图像与一系列清晰渲染帧实现图像去模糊。<br>
◆ 构建了一个包含极端运动模糊的RGB-D基准数据集，并发布代码和数据集以推动相关研究。<br>
实验表明该方法在极端运动模糊条件下显著优于现有方法，对机器人、自动导航和增强现实等三维建图应用具有重要价值。</details></td></tr>
<tr><td>2026.07.18</td><td><a href="https://arxiv.org/pdf/2607.16920">A BIM-enabled, Agent-based Discrete-event Simulation Platform for Robotic Studies: A Method based on Graph Theory</a><details><summary>摘要</summary>本论文提出了一种基于BIM的智能体离散事件仿真平台,用于室内机器人在设施管理中的知识驱动导航与作业规划。针对现有导航方法(如SLAM和预设路径)仅能提供有限环境感知、无法获取建筑构件几何与语义信息的不足,作者将BIM的几何、语义和操作信息融入机器人决策过程。<br>
室内环境被离散化为网格单元,并映射为图节点,根据与建筑构件的空间关系分类为目标、障碍或常规节点,边权重表示节点间通行代价,从而借助图论算法(如最短路径搜索)实现避障与高效路径规划。仿真结果验证了该图表示在无碰撞导航中的有效性。<br>
同时,论文识别并解决了粗粒度离散化所导致的目标—障碍物栅格重叠问题,通过网格细化提升了空间精度与路径可行性。该平台支持机器人在部署前的虚拟评估,为BIM驱动的设施管理机器人系统奠定了基础。<br>
◆ 构建了BIM与智能体仿真耦合的框架,首次将构件级几何、语义和操作属性整合到机器人导航决策中。<br>
◆ 提出基于图论的室内环境离散化与节点分类方法,通过边权表达通行成本,实现知识驱动的无碰撞路径规划。<br>
◆ 揭示粗粒度网格中目标与障碍物重叠的固有缺陷,采用网格细化策略提升空间精度与路径可行性。<br>
◆ 搭建支持部署前虚拟测试的离散事件仿真平台,为BIM信息驱动的设施管理机器人系统提供研究基础。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.16366">PRISM: Multimodal Terrain Mapping for Rover Navigation in Unstructured Environments</a><details><summary>摘要</summary>PRISM是一个针对非结构化环境中漫游车导航的多模态地形感知与建图系统,旨在通过融合RGB、深度和热成像数据,提升复杂地形下的可通行性判断可靠性。该系统采用自研的定制传感器套件采集对齐的RGB-D-T四模态图像,并基于资源受限的嵌入式计算平台运行,可直接生成驱动自主导航的地形图。<br>
主要创新点如下:<br>
◆ 提出OmniUnet,一种基于视觉Transformer的新型多模态语义地形分割网络,专为RGB-D-T四模态融合而设计。<br>
◆ 构建定制化多模态传感器套件,实现RGB、深度与热成像的时空对齐采集。<br>
◆ 发布两个新标注的多模态地形数据集BASEPROD和LAENTIEC,为相关研究提供基准。<br>
◆ 实现了从感知、建图到GNC导航子系统的端到端集成,并通过真实野外物理实验验证了系统的实用性与鲁棒性。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.16128">Toward Semantic Communication for Real-time Mobile 3D Reconstruction</a><details><summary>摘要</summary>本文针对实时移动三维重建场景，提出了一种面向几何估计的语义通信框架。该工作指出，现有的语义通信方法多针对图像或单视图质量优化，缺乏对几何估计可靠性的显式建模，难以满足实时多视图一致性的严苛需求。为此，作者设计了语义收发器与置信度引导的几何估计联合优化机制，在噪声信道下显著提升了位姿估计精度与三维结构一致性。仿真结果表明，该框架在保持图像质量的同时，相比传统分离信源信道编码和现有语义通信方案具有明显优势。<br>
核心创新点如下：<br>
◆ 提出了首个面向实时移动三维重建任务的语义通信整体框架，弥补了现有SemCom方案在几何一致性保障上的空白。<br>
◆ 设计了同时输出重建图像与逐像素置信度图的语义收发器，将区域可靠性信息显式传递给下游几何估计模块。<br>
◆ 提出了置信度引导的几何估计方法，将置信度融入RANSAC位姿初始化与捆绑调整过程，有效抑制不可靠区域对位姿与重建的负面影响。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.15974">Embodied Active Learning under Limited Annotation and Navigation Budget for Object Detection</a> · <a href="https://mkabouri.github.io/embodied-active-learning-od">代码</a><details><summary>摘要</summary>本文提出了一种具身主动学习框架，在机器人导航时间和标注预算双重约束下，将目标检测器自适应到未知环境。该方法将批量主动学习思想引入具身场景，每轮使用有限导航预算采集候选样本，再以有限标注预算对最相关图像进行人工标注。<br>
◆ 核心创新在于利用空间一致性识别标签不一致的图像，从而定位检测器的失败案例，无需外部监督即可自动选取最有价值的训练样本。<br>
◆ 方法以最大化模型改进为目标，联合优化机器人导航轨迹选择与图像样本筛选，使主动采集过程直接针对检测器薄弱环节。<br>
◆ 在AI2-THOR仿真器大场景中系统对比了多种主动学习目标，并在真实环境中使用Boston Dynamics Spot机器人配合YOLOv5实时检测器完成了实地验证。<br>
实验结果表明，在相同预算条件下该方法取得了最高的检测准确率，证实了基于空间不一致性的引导策略在具身场景下的有效性和实用性。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.15828">Beyond Frontiers: Scene-Anomaly Guided Autonomous Exploration</a><details><summary>摘要</summary>本文针对未知三维环境自主探索任务，指出传统基于几何启发式的方法仅追求空间覆盖率而忽视重建质量，导致探索路径效率低下且重建精度受限。为此，作者提出了一种新范式：将自主探索重新定义为几何异常最小化问题，并设计实现了SCAGE（SCene Anomaly Guided Exploration）框架。<br>
◆核心创新一：提出场景异常引导的探索新范式，将探索目标从&quot;追逐未覆盖体积边界&quot;转变为&quot;主动识别并消除重建质量异常区域&quot;，实现了空间发现与高精度建图的有机统一。<br>
◆核心创新二：让机器人内置对标准室内建筑结构的基础先验知识，实时将采集的原始三维点云与学习到的结构先验进行比对，自动检测墙体碎片、家具残缺等几何不一致区域。<br>
◆核心创新三：利用异常区域作为引导信号，使机器人从最优视角主动前往调查并完善这些结构异常，从而显著提升轨迹效率与三维重建的完整性。<br>
◆核心创新四：框架直接对非结构化三维点云进行操作，无需依赖二维地图或语义标注，具备良好的通用性。<br>
实验结果表明，SCAGE在多个室内场景中均能实现约90%的体积覆盖率，同时在三维重建质量上优于当前最先进方法。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.15642">Difference-Based Relational Learning for Zero-Shot Object-Goal Visual Navigation With Direct Sim-to-Real Transfer</a><details><summary>摘要</summary>针对端到端深度强化学习在零样本目标视觉导航任务中面临的仿真到现实迁移鸿沟问题，特别是物体外观变化与相机视场受限带来的挑战，本文提出了一种时序差分关系网络T-DRN以实现稳健的零样本sim-to-real迁移。<br>
◆ 采用Siamese差分特征提取器，通过计算目标物体与观测物体之间的关联差异生成域无关的特征表征，有效缓解物体外观变化所引起的sim-to-real差距。<br>
◆ 设计双帧时序缓冲区，在窄视场条件下保持短时物体连续性，增强模型对视野受限场景的感知与决策能力。<br>
在AI2-THOR仿真环境中的大量实验表明，T-DRN在零样本泛化成功率方面显著优于多个强基线方法。<br>
进一步在真实轮式机器人平台上开展系统性验证，结果证明T-DRN在真实感知与执行约束下仍保持鲁棒性能，验证了直接sim-to-real迁移的可行性与实用价值。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.15589">MemoGuard: An Adaptive Runtime for Guarding Against Memory Traps in Communication-Limited Robot Navigation</a> · <a href="https://github.com/hetheiin/memoguard">代码</a><details><summary>摘要</summary>该论文针对通信受限机器人（如灾后巡检、搜救场景）在无法依赖远程算力时，使用情景记忆复用可能引入&quot;高相似但执行无效&quot;动作的安全隐患，提出了MemoGuard自适应运行时系统。其核心思想是在复用记忆前，依据拓扑、资源（电量）和历史结果三类契约对记忆进行校验，仅在校验失败时才调用本地推理兜底，从而在安全性与能耗之间取得平衡。论文在图结构走廊巡检仿真与NVIDIA Jetson AGX Xavier实物平台上均验证了有效性，相比纯相似度复用将电池安全违规降低76.6%，相比始终调用推理将回退次数减少21.4%，单次试验避免3.67秒与36.97焦耳的推理开销。<br>
◆ 首次形式化提出&quot;记忆陷阱&quot;概念，揭示高检索相似度并不保证执行有效性，弥合了相似度匹配与安全决策之间的鸿沟。<br>
◆ 设计基于拓扑、资源、结果三层契约的轻量级校验机制，实现记忆复用的自适应门控，无需额外模型即可拦截危险动作。<br>
◆ 提出安全性与效率的显式权衡框架，仅在契约校验失败时回退到本地大模型推理，显著降低通信受限机器人对算力的依赖。<br>
◆ 在真实边缘硬件上量化验证节能与加速效果，为资源受限场景下的记忆驱动自主决策提供了端到端可复现的工程方案。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.15542">ImprovedVBGS: Real-time Continual Variational Bayes Gaussian Splatting</a><details><summary>摘要</summary>本文针对机器人与自主导航中实时在线重建的需求，提出了ImprovedVBGS加速框架，旨在解决原始VBGS方法因逐帧迭代所有观测点而难以满足严格实时性、内存和延迟要求的瓶颈。该框架通过两项关键创新显著提升了持续变分高斯泼溅的运行效率，同时保持了重建质量。<br>
◆ 采用空间截断的变分推断策略，避免对全场景进行冗余计算，大幅降低单帧变分更新的计算开销。<br>
◆ 改进高斯点的重分配机制，引入前向传播与截断操作，并消除了代价高昂的动态重编译过程。<br>
在NeRF合成数据集上的实验表明，该方法在RTX 3070 Ti上将平均单帧延迟从约84.0秒降至约0.050秒，实现了约1680倍的加速比，同时维持了相当的重建精度。该工作为资源受限平台下的持续三维场景重建提供了一种高效实用的实时解决方案。</details></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.15483">Risk-Aware Preference Learning for Stochastic Outcomes</a><details><summary>摘要</summary>本文研究人机交互中从人类偏好学习奖励函数以对齐机器人行为的问题,指出主流方法基于期望效用(EU)理论假设人类线性聚合结果与概率,但行为经济学证据表明人类具有风险敏感性,会过度权衡罕见负面事件并表现损失厌恶。<br>
◆本文将累积前景理论(CPT)整合到Bradley-Terry偏好学习框架中,首次系统性地建模了人类在随机结果下的非线性风险态度。<br>
◆研究聚焦于社会机器人导航场景,该场景中碰撞等事故罕见但后果严重,正是风险敏感性发挥关键作用的典型应用。<br>
◆实验证明,在风险敏感用户生成的偏好下,基于CPT的学习器恢复的奖励函数具有显著更低的遗憾,优于传统EU基线方法。<br>
该工作强调了在涉及随机性与罕见高风险事件的机器人任务中,准确捕捉人类风险偏好的关键必要性。</details></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14643">NavCMPO: Critic-Guided MeanFlow Policy Optimization for Adaptive Navigation</a><details><summary>摘要</summary>NavCMPO是一个用于自适应导航的两阶段框架，旨在解决端到端扩散策略推理延迟高以及行为克隆受限于专家示范质量的难题。该方法在预训练阶段通过障碍物距离预测任务学习障碍感知的视觉表征，并结合少步MeanFlow轨迹生成将推理延迟从85ms降至60ms；在自适应阶段采用带行为克隆正则化的PPO进行微调，同时更新评论器以适应不同本体形态的观测变化。<br>
◆ 提出少步MeanFlow轨迹生成机制，显著降低扩散策略的推理延迟。<br>
◆ 设计障碍物距离预测预训练任务，使视觉表征显式编码障碍物空间信息。<br>
◆ 提出评论器引导的轨迹精炼方法CGTR，利用障碍点云监督信号修正中间轨迹，缓解少步生成带来的避障性能下降。<br>
◆ 提出融合行为克隆正则化的PPO微调策略，实现对新形态机器人的高效自适应。<br>
◆ 在InternVLA-N1基准上达到74.7%成功率，并在Unitree Go2上验证了有效的仿真到真机迁移能力。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.14424">ConFlow: Constraints-Guided Learning with Flow Matching for Motion Generation</a><details><summary>摘要</summary>ConFlow针对机器人运动生成中流匹配方法面临的训练-推理不一致问题,提出了一种约束引导的流匹配框架。论文指出传统方法仅在推理时施加约束,与训练阶段的优化目标存在偏差,导致约束满足效果有限。<br>
核心创新点包括:<br>
◆ 将可微分的障碍函数或代价函数直接整合进流匹配的训练目标,实现训练阶段的约束引导,缩小了训练与推理之间的差距。<br>
◆ 用条件高斯过程替代标准的高斯源分布,以更好地建模平滑性和边界条件等设计规范。<br>
◆ 利用不可行演示作为负监督信号,在不增加专家数据的前提下提升约束满足度。<br>
◆ 在双机器人导航任务上的实验表明,无论是否使用推理时引导,ConFlow均显著降低了碰撞率并提升了轨迹质量,验证了训练时约束整合的有效性。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13830">Recursive ArUco Markers: A Scalable Fiducial Marker Design for Unmanned Aerial Vehicle Landing Pads</a><details><summary>摘要</summary>本文针对无人机(UAV)自主着陆中传统视觉基准标记在远近距离均难以检测的问题,提出了一种新颖的递归ArUco标记设计。该方法允许将任何标准基准标记转换为具有任意递归深度的递归标记,通过改进检测过程中的位采样策略,在父标记的黑白位中嵌入完整的子标记,从而实现无限递归深度并显著扩展了可操作距离范围。<br>
◆ 创新点一:提出改进的位采样策略,将完整子标记同时嵌入父标记的黑色位和白色位中,实现任意深度的递归嵌套,使标记在不同高度和距离下均可被可靠检测。<br>
◆ 创新点二:不依赖标记中心区域的可见性,即使在发生部分遮挡的情况下仍能保持鲁棒检测,解决了现有递归与分形标记易受遮挡影响的缺陷。<br>
◆ 创新点三:所有递归尺度共享单一唯一标识符,既大幅扩展了可用字典容量,又支持多架无人机同时使用不同着陆点,克服了Fractal和Harco标记在结构与字典规模上的限制,适用于无人机集群协同着陆场景。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13624">From Language to Navigation Goals: A Vision-Language Approach for Semantic Navigation of Mobile Robots Using RGB-D Perception</a><details><summary>摘要</summary>本论文提出了一种基于自然语言的移动机器人语义导航框架，将用户口语指令转化为可执行的导航目标。系统采用模块化ROS 2架构，将语言理解、RGB-D视觉感知与Nav2导航栈有机结合，实现端到端的语义导航流程。<br>
◆ 提出基于视觉-语言的语义导航框架，将自然语言指令解析与RGB-D目标定位深度融合，仅通过语言即可驱动机器人到达指定目标。<br>
◆ 采用模块化ROS 2组件化设计，只需配置对应话题和服务即可跨平台移植，在TurtleBot3 Waffle和Unitree Go2等多种机器人上均能部署。<br>
◆ 引入上下文理解能力，不仅能处理&quot;去邮箱&quot;等直接命令，还能解析包含场景上下文的间接请求，并生成自然语言反馈。<br>
系统在仿真和真实环境中均验证了可行性和泛化能力，为非专业用户提供了直观的人机交互范式。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13584">Visual Place Recognition Using Rate-Encoded Spiking Neural Networks with Discrete STDP Learning</a><details><summary>摘要</summary>该论文针对基于STDP的无监督脉冲神经网络在视觉位置识别(VPR)中R@100P不足的问题，提出基于PyTorch和snnTorch的离散、张量化SNN-VPR流水线，并在100场景的Nordland数据集上以15个独立训练网络进行系统评估。<br>
◆ 提出闭式确定性张量化神经元分配方法，显著优于标准argmax的R@100P。<br>
◆ 证明每次查询后状态重置能普遍提升R@100P，与具体分配方式无关。<br>
◆ 速度补偿滑动窗口聚合在k=5时实现R@100P=100.00%，仅多0.20ms延迟。<br>
◆ 三项设计结合后在恒速遍历下达到完全可靠的闭环检测。<br>
然而各机制和实现差异的独立贡献尚未完全解耦，仍需进一步研究。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13553">Flow-aware Optimal Navigation in Unsteady Flows through Reinforcement Learning</a><details><summary>摘要</summary>本文针对非定常时变流体环境中自主机器人导航的难题，提出基于TD3强化学习的导航方法，在参数化混沌双涡流场中训练智能体到达任意目标位置，摆脱了传统最优控制对全局流动先验知识的依赖。<br>
◆系统比较了五种仿生观测策略（包括相对位置、局部速度、局部涡量及其短期记忆变体），揭示了不同感知模式在导航性能上的权衡规律。<br>
◆发现能够感知并记忆有限数量流速信息的智能体表现最优，而显式提供全局流动参数反而会降低导航性能。<br>
◆研究表明速度感知有利于能量效率优化，涡量感知则在结构映射和目标接近度方面更具优势。<br>
◆进一步指出基于强化学习的自主系统在仅使用隐式流动表征时能学习到更鲁棒和通用的策略，为仿生机器人导航从仿真过渡到真实环境提供了重要参考。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13405">WNOJ-LIO: A White-Noise-on-Jerk Motion-Prior EKF for High-Dynamic LiDAR-IMU Fusion</a> · <a href="https://github.com/LvJohny/wnoj-ekf-lio.git">代码</a><details><summary>摘要</summary>WNOJ-LIO提出了一种基于白噪声加加速度(WNOJ)运动先验的扩展卡尔曼滤波框架,专门应对高动态驾驶中LiDAR-IMU融合面临的扫描内运动畸变与振动噪声耦合两大挑战。该方法在R^3×SO(3)上构建解耦的WNOJ先验用于状态预测,并将IMU重新定位为高频测量源而非状态传播驱动,利用后验状态历史完成点云去畸变与点面配准更新。仿真与实车实验表明,该方法在加速度、角速度去噪及定位精度上均优于FAST-LIO基线。<br>
◆ 提出解耦的WNOJ运动先验,实现封闭形式协方差传播,弥合了批处理高斯过程轨迹先验与递归滤波之间的理论差距。<br>
◆ 重新定义IMU为高频测量源而非状态传播驱动,从机制上阻断惯性噪声向去畸变点云和扫描配准结果的传播路径。<br>
◆ 在53至208 km/h的真实赛车数据上系统验证,覆盖宽幅振动场景,综合评估了加速度、角速度、速度、姿态与位置等关键状态量的估计性能。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.12818">Breaking Déjà Vu: Independent Auditing of Visual Place Recognition through Vision-Language Reasoning</a><details><summary>摘要</summary>本文提出了一种名为视觉位置识别审计的新框架，用于独立验证视觉位置识别系统的检索结果。该方法利用视觉语言模型对查询图像和候选图像进行联合推理，实现实例级别的真伪判断，无需依赖特定架构的置信度度量、数据集相关的阈值或部署环境的先验知识。实验在六个基准数据集上评估，结合五种先进VPR方法和四种VLM，结果显示该方法在保持高于95%精确率和75%覆盖率的同时，将召回率@1平均提升13.6%，并将错误接受率降至12%。<br>
◆ 提出视觉位置识别审计范式，将VLM作为独立的后检索验证模块，摆脱对架构特定置信度和数据集阈值调优的依赖。<br>
◆ 利用VLM对查询与候选图像进行联合推理，实现无需先验环境知识的实例级真假匹配判断。<br>
◆ 在六数据集、五VPR方法、四VLM上系统验证，证明该方法在精度、召回率和错误接受率之间取得优越平衡。</details></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.13110">A Hybrid Mamba for Audio-Visual Navigation</a><details><summary>摘要</summary>本文提出Samba，一种用于音视频导航的混合Mamba架构，旨在突破自2020年以来以CNN和RNN为核心的骨干网络五年未变的局限。<br>
◆ 设计自适应选择机制的Mamba状态编码器(M-SE)，替代传统GRU进行时序聚合，更高效地建模动态多模态序列<br>
◆ 构建音频Mamba编码器(AME)，突破卷积算子难以捕获频谱图全局时频依赖的瓶颈<br>
实验表明，Samba在未听过的声源和未见过的场景中均展现出优异的泛化能力，在Matterport3D数据集上将导航成功率提升11.3%，在场景结构更精细的Replica数据集上提升更为显著，并以更低的计算成本实现了更强的具身表征能力，为音视频导航领域的范式演进提供了高鲁棒性的技术路径。</details></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12965">MAMMOTH: A Multi-Modal End-to-End Policy for Off-Road Mobility Robust to Missing Modality</a><details><summary>摘要</summary>本文针对非结构化越野环境中自主导航的鲁棒性问题,提出MAMMOTH(基于掩码多模态输入的越野可穿越性启发式导航)端到端导航策略。该方法融合RGB、热成像、3D点云和自车速度四种模态观测,并在训练阶段采用模态丢弃策略,使模型在推理时能应对部分模态缺失或传感器退化的情况。方法采用扩散策略学习物理可行驶轨迹与内在可穿越性启发式的联合条件分布,利用启发式引导生成更安全、更平滑的轨迹。<br>
创新点如下:<br>
◆提出多模态融合架构,联合整合RGB、热成像、3D点云和自车速度信息,弥补单一RGB模态在眩光、阴影和低光照条件下性能不足的问题。<br>
◆引入模态丢弃训练策略,使策略在推理阶段能鲁棒应对任意模态缺失或传感器故障,显著提升泛化能力。<br>
◆采用扩散策略联合建模轨迹与可穿越性启发式的条件分布,实现更安全、平滑且地形感知的规划。<br>
◆通过大量真实机器人实验在多种越野环境(含夜间场景)验证,证明在避障、地形规划和模态缺失泛化方面均显著优于现有方法。</details></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12861">Unveiling Complex Collective Behaviors from Simple Rewards</a><details><summary>摘要</summary>该论文针对多智能体强化学习策略黑箱化、难以解释的问题，提出两阶段EEC可解释框架，旨在揭示简单奖励驱动下复杂群体行为的隐藏机制。<br>
◆ 提出Agent Response Map（ARM）这一新颖分析工具，能够刻画智能体在空间中的决策模式，识别聚集与回避区域。<br>
◆ 利用ARM发现机器人会隐式学习环境的几何场结构，并将其作为协调运动的期望目标，揭示了奖励与行为之间的隐含关联。<br>
◆ 在合作多机器人形状装配任务中，ARM揭示未占用的目标内部区域为导航目的地，中心被占据后目标自动转向边界。<br>
◆ 在竞争性捕食者-猎物追逃任务中，意外发现猎物收敛于捕食者Voronoi图的边界。<br>
◆ 两类任务的实验共同验证了ARM能够挖掘MARL策略背后隐藏的几何结构。</details></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12811">PixelLoop: Shortcut Topological Navigation with Pixel-Level Loops</a> · <a href="https://pixelloop-nav.github.io/">代码</a><details><summary>摘要</summary>这篇论文提出了PixelLoop方法,聚焦于纯拓扑表示中闭环检测的作用,将闭环直接引入像素空间而非传统的图像级或位姿图层面,从而作为密集的拓扑捷径改变规划连通性和代价传播。<br>
◆核心创新是在像素级拓扑图中构建闭环,区别于稀疏的图像级边,使任意点到任意点的导航更加稳定,代价图与几何最短路径高度对齐。<br>
◆像素级闭环充当密集的拓扑捷径,能够显著提升利用捷径场景下的导航效率,这是图像级拓扑方法无法实现的独特优势。<br>
◆在仿真实验中,PixelLoop相比图像级相对基线在成功率和SPL指标上均取得了超过35%的绝对提升,优势在需要捷径利用的场景中最为明显。<br>
该方法在仿真和真实移动机器人部署中均得到验证,表明密集像素级闭环为拓扑视觉导航提供了实用且鲁棒的基础。</details></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12593">Improving Autonomous Nano-drones Performance via Automated End-to-End Optimization and Deployment of DNNs</a><details><summary>摘要</summary>本文针对亚10厘米级自主纳米无人机的视觉导航任务，提出了一套端到端自动化的CNN部署优化流程，将PULP-Dronet网络部署于Crazyflie 2.1纳米无人机上的超低功耗多核SoC任务计算机上。相比原始手工设计的CNN，该方法在保持预测精度的同时，实现了内存占用减半、推理速度提升1.6倍的显著效果，并大幅改善了实际飞行表现。<br>
◆ 构建了从训练到闭环评估的全流程自动化工具链，替代了传统易错且耗时的人工迭代开发流程。<br>
◆ 提出了针对ULP多核SoC的CNN自动压缩与部署优化方法，使计算功耗仅占无人机总功耗预算的1.6%以下。<br>
◆ 实现了多个关键飞行能力的突破：障碍物避障峰值制动速度达1.65 m/s、熟悉环境自由飞行速度提升至1.96 m/s（基线仅0.5 m/s）、以及包含90度转弯的路径跟踪。<br>
◆ 开源了整套兼容Crazyflie 2.1的即用型软件设计，为该领域后续研究与应用提供了可复现的基础平台。</details></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12370">StratMamba: Strategic and Reactive Stream Partitioning for Path-Efficient LiDAR-Based Obstacle Avoidance</a><details><summary>摘要</summary>StratMamba提出了一种基于双流Mamba的时序建模架构,旨在提升机器人在复杂障碍物环境中捕获长时程依赖关系的效率。该方法融合快衰减与慢衰减两种记忆机制,其中快衰减流处理高频LiDAR数据以实现反应式避障,慢衰减流则维护长时程目标信息以支持战略性规划。<br>
◆ 提出双流Mamba架构,融合快慢衰减记忆机制,分别处理反应式避障与战略性规划任务<br>
◆ 在IsaacLab、Gazebo仿真及Unitree GO1四足机器人上完成多场景验证,实现成功仿真到现实迁移<br>
◆ 性能全面超越LSTM、Transformer和Vanilla-Mamba基线,路径效率达0.915,导航速度提升5.0%<br>
实验结果表明,StratMamba具有最低的超时率与最高的路径最优性。在扩展LiDAR范围的真实测试中,该方法相比Vanilla-Mamba和Transformer表现出更强的鲁棒性,验证了双流分区策略能够有效平衡反应式安全与战略性导航。</details></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.12110">ACZ-GSeg: Adaptive Concentric Zone-based Two-stage Ground Segmentation for LiDAR Point Clouds</a><details><summary>摘要</summary>该论文针对复杂道路场景下LiDAR点云地面分割中因远距离点云稀疏、地面起伏及非地面结构干扰导致的欠分割问题，提出了一种基于自适应同心区域模型的两阶段地面分割方法ACZ-GSeg。其核心思路是首先构建自适应同心区域模型，根据距离动态调整每环扇区数量，使远近区域形成点云分布更均衡的局部区块。在此基础上设计两阶段分割流程：粗分割阶段引入最低高度种子约束与高度衰减加权，建立加权主成分分析平面拟合模型以提取地面候选点；细分割阶段利用反射强度一致性约束区分高置信地面点与不确定点，再结合邻域高度稳定性对不确定点进行精修。<br>
◆ 自适应同心区域模型，根据LiDAR距离远近动态分配扇区数量，缓解远端点云稀疏问题<br>
◆ 粗分割阶段提出最低高度种子约束结合高度衰减加权的加权PCA平面拟合方法<br>
◆ 细分割阶段融合反射强度一致性约束与局部高度稳定性约束的两级精修策略<br>
实验在SemanticKITTI和自采RUBY-PLUS数据集上分别取得97.66%和99.36%的F1分数，验证了该方法在保持地面召回率的同时有效降低了非地面点误分率，对稀疏长距离点云和复杂场景具有较强适应性。</details></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.12065">Enabling 24-hour Agricultural Robotics: Unsupervised Day-to-Night Cross-Modal Image Translation for Nighttime Visual Navigation</a> · <a href="https://github.com/mamorobel/AgriNight">代码</a><details><summary>摘要</summary>本文针对农业机器人夜间视觉导航难题,提出了一种无监督的日间到夜间跨模态图像翻译框架,将白天植物行的RGB图像转换为近红外夜间图像,从而可直接复用日间语义标签训练夜间感知模型,避免了昂贵的人工夜间标注。核心创新包括:<br>
◆ 利用预训练CLIP模型在翻译过程中保持语义一致性,使生成的夜间图像保留与日间图像一致的语义结构,显著提升下游分割任务的精度。<br>
◆ 引入可见性掩码以建模夜间NIR光照有限的有效范围,更真实地反映实际夜间成像条件。<br>
◆ 提出首个面向夜间农业视觉导航的基准数据集AgriNight,包含428张白天和549张夜间农田图像及像素级语义标注。<br>
◆ 通过大量对比实验和真实机器人夜间自主导航验证了方法的有效性,生成的夜间图像在质量和下游分割性能上均优于现有图像翻译方法,为农业机器人实现全天候作业提供了可行方案。</details></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11029">Learning to Navigate Efficiently with Only 0.58M Trainable Parameters</a><details><summary>摘要</summary>该论文挑战了视觉导航领域&quot;以规模换性能&quot;的范式，提出一种将解析计算与小型学习模块解耦的导航框架，仅用0.58M可训练参数便逼近当前最先进方法的性能。<br>
◆核心创新在于结构化分解：投影几何、占据和坐标变换等具有闭式解的操作以解析方式计算，作为三个小型学习模块之间的接口，分别完成目标定位、出行分布估计和轨迹残差生成。<br>
◆极致参数效率：在22.7M总参数中仅训练0.58M，训练数据仅需44k帧、单卡不到1小时，可训练参数比基线少233倍，且碰撞率最低、推理速度达50Hz。<br>
◆良好的可迁移性与可解释性：通过仅重训123k参数的出目标头即可迁移至无目标探索任务，且在传感器损坏时的失效模式透明、可通过解析方法修正。</details></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.10991">Think When It Matters: Conditional VLM Reasoning for Social Navigation with RL Policies</a><details><summary>摘要</summary>本文针对社交机器人导航中强化学习策略缺乏语义推理能力、而视觉语言模型推理速度慢难以实时部署的矛盾，提出了HUMA混合架构。核心思路是让反应式RL策略处理常规低密度导航任务，仅当人类进入机器人的近距敏感区域时，才激活经过后训练的高层VLM进行深度语义推理与条件干预。这种&quot;按需思考&quot;的设计既保留了RL的实时反应性，又获得了VLM的语义理解能力，显著降低了计算开销。<br>
◆ 提出了HUMA混合架构，动态融合RL策略的计算效率与VLM的深度语义理解能力。<br>
◆ 设计了基于人类接近区域的条件触发机制，仅在敏感场景下激活VLM推理，实现&quot;按需思考&quot;。<br>
◆ 采用后训练的高层VLM对RL策略进行条件化干预，兼顾推理速度与语义决策质量。<br>
◆ 在Social-MP3D和Social-HM3D基准上分别实现20%和3%的任务成功率提升，同时显著减少个人空间侵犯和碰撞，并在Mirokaï机器人上完成了真实环境部署验证。</details></td></tr>
<tr><td>2026.07.11</td><td><a href="https://arxiv.org/pdf/2607.10374">Navigating the Crowd: Non-linear MPC with Social Forces Dynamics for Human-Aware Robot Navigation</a><details><summary>摘要</summary>本文提出SFM-NMPC框架，将社会力模型嵌入到非线性模型预测控制中，解决拥挤环境中机器人的安全和社会合规导航问题。核心思想是把人类运动预测融入优化循环，通过将社会力模型作为周围代理的动力学模型，控制器在预测时域内联合预测人类和机器人轨迹，实现社会感知规划。<br>
主要创新点如下：<br>
◆ 将社会力模型直接嵌入NMPC的动态模型中，使人类运动预测成为优化的一部分，实现轨迹的联合预测。<br>
◆ 设计了一套针对性的社会成本函数，引导优化过程产生尊重个人空间、符合人类舒适度的行为。<br>
◆ 在提升模型复杂度的同时，实现了20Hz的实时运行，兼顾计算效率与社会合规性。<br>
◆ 在拥挤仿真场景中，在社会合规指标上超越现有先进方法，并通过消融实验验证了嵌入SFM动力学和社会成本项的关键作用。</details></td></tr>
<tr><td>2026.07.11</td><td><a href="https://arxiv.org/pdf/2607.10288">PIER-Flow: Physics-Informed Efficient Rectified Flow for Real-Time Mobile Robot Navigation</a><details><summary>摘要</summary>针对密集动态环境中自主导航对物理可行性与低延迟规划的矛盾，本文提出PIER-Flow框架，将MPC专家策略蒸馏为连续时间常微分方程，实现单步动作生成。<br>
◆ 将基于优化的MPC专家蒸馏为ODE形式的Rectified Flow策略，通过并行潜空间采样与轻量可行性选择实现单步动作生成，兼具多模态表达与毫秒级推理。<br>
◆ 引入物理信息训练目标，将运动学一致性作为约束嵌入学习过程，确保生成动作满足机器人可行性。<br>
◆ 设计异步动作分块架构以增强仿真到真实的迁移鲁棒性，缓解边缘设备推理延迟波动问题。<br>
实验显示PIER-Flow在仿真中达到98.85%成功率与零碰撞，推理仅约1.29毫秒，比MPC快37.2倍，比标准扩散模型快超800倍。<br>
在资源受限的边缘计算平台上实测稳定推理延迟约5.3毫秒，避免了基线方法的延迟尖峰与卡顿，具备实际部署价值。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09319">Differential Analysis of Multispectral Images for Terrain Identification</a><details><summary>摘要</summary>这篇论文针对自主机器人导航中地形理解的难题，提出了DRIFT，一个轻量级多光谱地形识别框架，旨在解决传统RGB感知在低光照、阴影和材料歧义下鲁棒性差的问题。核心思路是联合利用原始光谱波段与对光照不敏感的比值特征，并通过差分融合增强对噪声的鲁棒性。<br>
◆提出双流残差架构，将原始光谱波段与波段比值表示相结合，后者可有效衰减光照和传感器增益等乘性采集效应。<br>
◆设计差分融合分支，显式建模绝对波段线索与比值线索之间的差异，提升对噪声和不可靠光谱测量的鲁棒性。<br>
◆构建了新的油-土多光谱数据集，使用搭载MicaSense RedEdge-P相机的无人机采集。<br>
◆开展了草地上水-草受控实验，在变化光照及冷热水热扰动下系统分析NIR敏感效应。<br>
实验结果表明DRIFT在多个任务上稳定优于强基线方法，同时具备边缘部署的兼容性。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09261">Validating Virtual Reality for Studying Multimodal Human-Robot Interaction in Socially Aware Robot Navigation</a><details><summary>摘要</summary>该论文聚焦于验证虚拟现实(VR)能否真实再现真实环境中人机共导航时的多模态交互行为。研究团队开发了一个沉浸式VR原型系统,并通过21名被试的组内实验,对比了同一PR2移动机器人在动作捕捉真实场地与其VR复刻环境中的交互表现。<br>
◆ 首次系统性地验证了VR在社会感知机器人导航研究中保留多模态交互动态的可行性,填补了该领域实证依据的空白。<br>
◆ 采用组内实验设计,直接对比同一被试在真实场地与VR环境中的行为和主观感受,提高了实验内部效度。<br>
◆ 同时采集轨迹与头部朝向数据,从行为层面多维度验证VR与真实世界交互的一致性。<br>
◆ 选取正交交叉和擦肩而过两种典型共导航场景,涵盖面较广,具有一定代表性。<br>
实验结果表明,被试在VR和真实环境中对机器人社会感知能力的评价相似,且行为反应模式也保持一致,从而证明VR可以作为研究社会导航和HRI中多模态行为的可靠且灵活的平台。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09192">Empirical Pedestrian Safety Assessment in a Mobile Robot Using a Predictive Social Force Model</a><details><summary>摘要</summary>本文针对移动机器人在人行道与行人共存的场景，研究如何同时保障客观安全性与行人主观舒适感。作者在传统社会力模型(SFM)的基础上，引入了投影碰撞时间(PTTC)并结合有限时域内的预测社会力向量，提出了预测型SFM(PSFM)与预测型TSFM(PTSFM)两种改进模型，并在非完整约束移动机器人上完成了实机部署与志愿者面对场景实验。<br>
◆ 提出预测型社会力模型PSFM和PTSFM，在有限时域内对未来社会力向量进行积分以增强前瞻性<br>
◆ 首次将SFM、TSFM、PSFM、PTSFM四种变体在真实非完整约束移动机器人上进行系统性对比实验<br>
◆ 构建融合客观指标(最小PTTC、平均速度、最小距离、横向距离、最大轨迹曲率)与Likert量表主观评估的综合性安全评价体系<br>
实验结果表明，集成PTTC的导航方法能够显著提升安全指标；然而在单行人场景中，预测机制的额外收益有限，主观评分经Mann-Whitney检验无显著差异，说明PTTC是改善行人安全的关键因素，而预测项的贡献相对有限。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09130">Vascular Geometry Characterization for AI-Based Endovascular Navigation</a><details><summary>摘要</summary>本论文针对急性缺血性卒中机械取栓术中强化学习自主导航缺乏标准化难度评估框架的问题，基于61例患者CT血管造影数据，系统研究了血管几何特征对导航性能的影响。研究构建了自动化血管特征提取流程，定量测量了主动脉弓类型、牛角弓、迂曲度、发出角、反向曲率等关键指标，并采用Soft Actor-Critic算法进行120秒自主导航实验。结果表明血管几何形态显著影响导航难度：左侧牛角弓和II/III型主动脉弓分别使导航时间延长30.19秒和37.92秒，迂曲度大幅增加导航耗时并降低成功率；右侧II/III型弓增加45.94秒，每个反向曲率使导航时间延长3.96秒。研究首次证实血管几何特征是MT智能体导航难度的关键决定因素。<br>
◆创新点一：首次系统建立血管几何形态与强化学习导航难度之间的量化关联，揭示左右侧血管的关键影响因素差异。<br>
◆创新点二：提出自动化、可重复的血管特征定量分析管线，为未来标准化复杂度分级与RL模型评估奠定基础。</details></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.08359">FSD-VLN: Fast-Slow Dual-System Modeling for Aerial Long-Horizon Vision-Language Navigation</a><details><summary>摘要</summary>本文针对无人机长航时视觉语言导航（VLN）中全局多模态理解与序列动作生成之间的结构性错位问题，提出了FSD-VLN框架。该框架采用快慢双系统异步架构，将高层语义推理与低延迟飞行控制解耦，缓解了现有方法在长航时场景下轨迹抖动和决策延迟严重的问题。<br>
◆ 慢速流：基于预训练视觉语言模型提取稳定的语义先验信息，为导航决策提供可靠的全局语义支撑。<br>
◆ 快速流：采用扩散变换器（DiT）建模跨时间动作分布，生成时序一致的飞行控制指令，实现低延迟、高稳定性的动作输出。<br>
◆ 引入时间感知自适应优化器，稳定长序列训练过程并有效抑制梯度振荡。<br>
大规模低空仿真实验表明，该方法在未见场景上的导航成功率较现有最优方法提升最高达2倍，同时单步推理延迟和总任务运行时间均减少超过50%，验证了解耦式语义-控制建模的有效性，为长航时空中VLN提供了实用范式。</details></td></tr>
<tr><td>2026.07.09</td><td><a href="https://arxiv.org/pdf/2607.07370">Behavior Foundations for Quadruped Robots: ABot-C0 Technical Report</a><details><summary>摘要</summary>该论文提出ABot-C0四足机器人通用运动控制系统，构建了三大互补的行为基础：多源运动数据管线、跨任务的鲁棒策略学习以及统一部署栈。研究团队通过条件视频生成合成、动捕标注、遥操作和人工设计搭建数据金字塔，产出了16,074条物理可行的运动片段，为多样化运动学习提供了数据基础。基于大规模数据训练的Flow-Matching通用策略首次在四足机器人上验证了运动跟踪的缩放规律，表现出对未见动作的零样本泛化能力。<br>
◆ 通过条件视频生成合成、动捕、遥操作与人工设计四源融合，构建16,074条运动片段的数据金字塔，突破动物数据稀缺瓶颈。<br>
◆ 首次在四足平台上验证运动跟踪的缩放定律，Flow-Matching通用策略随训练规模提升而性能单调增长，并具备零样本跟踪未见动作的能力。<br>
◆ 采用三阶段特权到感知框架，结合时序LiDAR记忆与地形预测监督，实现复杂全地形鲁棒运动。<br>
◆ 提出多策略协同的部署栈，支持平滑行为切换、能量高效控制与安全机制，支撑城市自主导航与陪伴式多模态交互的实际应用。</details></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07873">STEMbot: A Compliant Robot for Under-Canopy Plant Navigation</a><details><summary>摘要</summary>针对有机农业中冠层下方害虫难以早期检测的问题，本文提出STEMbot微型攀爬机器人系统，通过自主攀爬植物枝干实现近距离害虫监测。<br>
◆ 提出融合PIN-SLAM几何流水线与语义OcTree的感知框架，在机器人攀爬过程中实现鲁棒定位与全局一致的稠密建图。<br>
◆ 提出流形约束A*规划器结合光线追踪目标指定方法，支持分支感知遍历及对叶背等遮挡目标区域的自主检查。<br>
系统采用柔顺机构可稳定攀附7-33毫米直径的枝干，并在四种不同植物上完成了自主导航硬件实验验证。<br>
几何重建结果与离线摄影测量基准对比的平均Chamfer距离小于1厘米，证明了系统的高保真建图能力与全局一致性。</details></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07460">Social-spatial dependencies for learning visual navigation</a><details><summary>摘要</summary>本文研究了社会性生物在视觉导航任务中的社会-空间依赖关系。研究团队训练了由独立神经网络控制的智能体，在不同社会情境中进行导航，社会依赖程度和策略选择由相对任务表现和空间效应决定。<br>
研究发现，当高质量社会信息增加时，智能体的导航策略会发生相变，从独立导航转向跟随行为，并在拥挤觅食区域演化出避碰策略。此外，在可预测的非平稳环境中，智能体会在远端和近端分别发展出独立与社会导航的行为混合模式。<br>
本研究的核心贡献与创新点如下：<br>
◆ 提出自下而上的研究框架，通过独立训练的神经网络智能体研究社会导航行为，避免了仅从群体行为出发的局限性。<br>
◆ 揭示了社会信息质量驱动的导航策略相变现象，从个体导航→跟随→避碰的阶段性转变。<br>
◆ 发现可预测环境动态会引发个体与社会导航的行为混合模式。<br>
◆ 强调社会-空间依赖关系对理解社会性生物行为的关键作用，挑战了仅分析个体行为的传统研究方法。</details></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07357">HumAIN: Human-Aware Implicit Social Robot Navigation</a><details><summary>摘要</summary>该论文提出HumAIN框架，旨在通过知识蒸馏将隐式社交线索融入机器人规划循环，实现对人类行为的敏感感知。系统首先训练一个基于Transformer的教师模型，融合历史图像、骨骼关键点、机器人状态和目标位置等多模态输入学习人类感知轨迹表示，再通过轨迹重建与潜在特征对齐的双目标优化，将知识蒸馏至轻量级学生模型以支持实时部署。<br>
◆ 创新点一：首次将步态、姿态等全身隐式社交线索整合至规划环节，有效桥接预测与规划模块之间的鸿沟。<br>
◆ 创新点二：采用师生蒸馏架构兼顾表征能力与推理效率，适合在资源受限的嵌入式平台上实时运行。<br>
◆ 创新点三：通过多模态融合策略使机器人具备自适应、鲁棒且社交合规的类人导航能力。<br>
实验结果表明，HumAIN在所有轨迹预测指标上平均较现有最优基线提升29.8%，验证了利用隐式全身线索提升导航感知能力的有效性与实用性。</details></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.06882">GemNav: Discrete-Token Visual Robot Navigation using a Multimodal Large Language Model</a><details><summary>摘要</summary>GemNav提出了一种基于冻结多模态大语言模型（MLLM）的视觉机器人导航策略，挑战了传统依赖专用视觉编码器、定制动作头和大规模跨形态数据集的范式。核心创新包括：<br>
◆仅在语言塔上使用低秩适配（LoRA）微调，无需辅助视觉编码器与连续回归头；<br>
◆将路径点和分类导航信号统一映射到语言模型头生成的离散token词表，并引入软解码辅助损失以恢复纯交叉熵训练丢失的度量结构。该方法仅在8.7小时的开源数据上训练，规模比现有方案小约三个数量级。策略在四个物理差异显著的未知环境中实现零样本部署，20次真实试验中均能在距目标0.25至0.42米内停止。此外，实验发现引入短时图像历史可提升离线指标，但对真实机器人表现无明显收益，表明在预训练视觉特征充分时，时序上下文存在收益上限。</details></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.05122">Green for Go, Red for No: Visual Grounding via Semantic Segmentation for VLA Navigation Policies</a><details><summary>摘要</summary>本文首次对VLA导航策略中的视觉接地方法进行了系统性实证评估，提出了一种基于SegFormer的实时语义分割接地方法，用绿色高亮可通行区域、红色标记不可通行区域，从而过滤感知干扰和模糊场景理解。<br>
◆ 基于SegFormer的实时分割接地方法，能够在像素级别直接标注可通行与不可通行区域，无需对VLA模型重新训练，计算开销低。<br>
◆ 探索了两种接地变体：仅观测分割以及观测与目标联合增强策略，并系统比较其效果差异。<br>
◆ 在Grand Tour数据集和OmniVLA模型上的实验表明，该方法在最远航点处将平均航点误差降低27%至44%，且对长指令的提升效果显著优于短指令。<br>
◆ 通过归一化误差分析揭示，接地的核心作用是作为轨迹长度正则化器，将预测路径长度缩短30%，但并未改善单位距离内的推理精度，说明该方法无法弥补分布外指令中缺失的训练信号。</details></td></tr>
<tr><td>2026.07.04</td><td><a href="https://arxiv.org/pdf/2607.03920">LH-AVLN: A Benchmark for Long-Horizon Audio-Visual-Language Navigation</a><details><summary>摘要</summary>该论文针对长时域具身导航任务中音频线索缺失的问题，提出了LH-AVLN基准，将多目标任务执行、异构目标描述与持续空间化声学提示相结合。智能体接收由2至4个子目标组成的全局任务，每个子目标可通过类别、自然语言描述或参考图像指定，并基于RGB-D、位姿和双耳音频在室内3D环境中导航，同时支持有序和无序两种任务模式。<br>
◆ 首次构建长时域音视觉语言导航基准，填补了现有长时域任务缺乏声学维度、音频导航任务仅限单一目标的空白。<br>
◆ 引入异构目标描述机制（类别、语言、参考图像）与空间化音频提示，使声音既可辅助非视距搜索，又可能随任务进展成为干扰。<br>
◆ 提出无训练的PAG-Nav基线方法，通过时序一致语义地图与渐进式目标状态规划，利用声音进行搜索并保留视觉语义验证完成判定。<br>
◆ 实证表明现有视觉语言、记忆型及音视觉智能体均难以完成完整任务，揭示了该方向存在巨大研究空间。</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03512">High-Precision Formation Control for Heterogeneous Multi-Robot Systems via Hierarchical Hybrid Physics-Informed Deep Reinforcement Learning</a><details><summary>摘要</summary>本文针对异构多机器人系统高精度编队控制难题，提出了一种分层混合物理信息深度强化学习框架HHy-PIDRL，旨在同时解决传统控制方法依赖精确模型和端到端强化学习样本效率低、收敛性差的问题。该框架采用双层结构：上层基于Soft Actor-Critic算法为阿克曼转向领航机器人设计自主导航策略网络，下层为全向跟随机器人融合物理前馈控制器、经典PD控制器与自适应DRL残差控制器，形成混合模型与强化学习协同的编队控制策略网络，并设计了分层奖励函数引导智能体学习精细稳定的控制策略。实验结果表明，所提方法在自主导航和编队控制任务中均达到100%的成功率，并通过消融实验验证了各模块的有效性。<br>
◆ 双层分层架构设计：将领航者自主导航与跟随者编队控制解耦为上下两层，分别采用SAC算法和混合HM-DRL策略，提高了系统响应速度与控制精度。<br>
◆ 混合模型与强化学习融合的编队控制器：将物理前馈控制、经典PD控制与DRL残差控制器相结合，兼顾模型可解释性与学习适应性。<br>
◆ 分层奖励函数设计：为全向跟随机器人定制独特的层次化奖励机制，有效引导智能体收敛至稳定精细的控制策略。</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03254">GDPR-Aware Trajectory Sharing for ISAC-Assisted Robot Navigation: A Case Study on FID-Constrained Collision Prediction</a><details><summary>摘要</summary>本文针对集成感知与通信（ISAC）辅助机器人导航中轨迹共享引发的隐私合规问题，提出了一种基于费雪信息密度（FID）约束的GDPR感知轨迹共享方案。核心思想是在共享感知估计前，根据局部信息内容量对其进行自适应扰动，从而同时满足GDPR第5(1)(c)条数据最小化与第5(1)(f)条完整性保护的要求。在真实行人轨迹数据上的实验表明，FID控制的共享机制相比固定误差扰动实现了严格更优的隐私-效用权衡，在相同漏检冲突率下，重建泄漏率和持续暴露长度均显著降低。研究将信息论度量（FID）作为隐私保护与合规设计之间的桥梁，为ISAC场景下隐私感知的数据处理提供了可量化的技术措施。<br>
◆ 提出FID约束的自适应轨迹扰动共享机制，根据局部信息密度动态调整扰动强度。<br>
◆ 将GDPR数据最小化与完整性原则形式化为信息论约束，实现合规性可量化验证。<br>
◆ 证明信息感知扰动在隐私-效用权衡上严格优于固定误差扰动方法。<br>
◆ 在真实行人轨迹实验中同时降低重建泄漏与持续暴露长度，验证实际有效性。</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03209">Fast 3D Foundation Model Initialized Gaussian Splatting</a><details><summary>摘要</summary>本文提出了一种无需传统SfM的快速3D高斯泼溅重建方法，利用3D基础模型进行相机位姿和点云初始化，并通过深度引导损失联合优化位姿与高斯基元，实现了从粗糙初始化的快速收敛。其核心创新点如下。<br>
◆ 首次将3D基础模型引入3DGS流程，摆脱对COLMAP等传统SfM方法的依赖，仅需50-60张输入视图即可获得可用重建结果。<br>
◆ 设计了深度引导损失函数，在联合优化相机位姿与高斯泼溅参数的过程中，利用基础模型提供的深度先验进行监督。<br>
◆ 提出了基于MLP的位姿精修模块，专门针对稀疏视图场景进一步提升相机位姿估计与重建质量。<br>
◆ 在Mip-NeRF 360、Tanks and Temples和RobustNeRF数据集上取得23.61 dB PSNR和0.19 LPIPS的竞争性表现，同时将训练时间压缩至每场景约3分钟，适合机器人、VR和自动驾驶等近实时应用。</details></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.02403">ACID: Action Consistency via Inverse Dynamics for Planning with World Models</a><details><summary>摘要</summary>本文针对动作条件世界模型在决策时规划中只评判终端状态、忽略中间过渡可行性的问题，提出了一种新的规划框架ACID。该框架通过逆动力学模型从预测的状态转移中反向推断动作，检验其能否恢复原始条件动作，从而约束预测轨迹与真实环境展开之间的一致性。<br>
◆ 提出循环动作一致性机制：利用逆动力学模型从预测转移反向推断动作，检测预测轨迹与真实环境展开的潜在偏差。<br>
◆ 设计尺度不变的自适应权重，将每步逆动力学残差融入规划代价，无需人工调参即可平衡一致性约束与目标达成。<br>
在四个动作条件世界模型、六个涵盖刚体与可形变物体操作、铰链控制和视觉导航任务上的实验表明，ACID能持续提升规划质量，并在显著减少规划计算量的同时达到与基线相当的准确率。</details></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.01925">SPLC: Social Preference Learning for Crowd Robot Navigation</a> · <a href="https://github.com/sklus949/SPLC">代码</a><details><summary>摘要</summary>本文针对人群环境中机器人离线强化学习的奖励设计难题，提出了SPLC社会偏好学习算法。该方法通过引入社会偏好反馈机制，利用原则化的偏好评价标准自动生成偏好数据，从而消除对人工设计奖励函数的依赖。<br>
◆引入社会偏好反馈机制，基于原则化评价标准自动生成偏好数据，摆脱对人工设计奖励函数的依赖。<br>
◆显式建模行人运动动态的内在复杂性，有效缓解奖励偏差问题，实现对广泛社会规范的系统化量化。<br>
◆与现有离线强化学习方法无缝集成后，在多项标准性能指标上持续超越当前最优基线方法。<br>
◆在TurtleBot4移动机器人平台上完成真实人机共存场景的实物实验验证，充分证明方法的实际部署有效性。<br>
该工作为人群机器人导航中社会合规行为的学习提供了一种数据驱动且具有强泛化能力的新范式。</details></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.01794">Lightweight Safe Reinforcement Learning for End-to-End UAV Navigation</a><details><summary>摘要</summary>本文针对密集环境中无人机自主导航面临的稀疏感知、安全探索不稳定以及计算负担大等挑战，提出了一种端到端的轻量化安全强化学习框架。该框架将感知与控制集成，通过非对称卷积和深度可分离卷积构建轻量网络，将稀疏观测编码为具有碰撞风险感知的特征，适用于机载部署。<br>
◆ 将任务建模为约束马尔可夫决策过程，并采用基于拉格朗日方法的安全PPO算法进行求解，通过分层控制架构实现安全约束下的策略学习，避免了传统安全RL中动作投影带来的不稳定性。<br>
◆ 设计了轻量化的感知网络，利用非对称卷积和深度可分离卷积高效编码稀疏观测，显著降低计算开销，适合嵌入式平台部署。<br>
◆ 引入课程学习策略，由易到难逐步提升训练难度，有效改善了训练稳定性。<br>
◆ 在不同障碍物密度和飞行速度下进行实验，结果表明该方法在成功率、安全性和效率上均优于现有强化学习基线。</details></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.01784">SpaceEra++: A Unified Framework Towards 3D Spatial Reasoning in Video</a><details><summary>摘要</summary>本文提出SpaceEra++框架，针对预训练视觉语言模型在3D空间推理中存在的空间不确定性和数据稀缺问题，在其前身SpaceEra基础上构建了一套涵盖数据构建、模型设计、训练优化和提示推理的完整系统。论文观察到原有框架面临扫描视频输入不足和推理约束薄弱两大新挑战，因此从输入和推理两个维度进行了关键改进。<br>
◆ 提出ScenePick帧采样策略，通过平衡空间覆盖范围与目标语义信息，生成既紧凑又全面的场景表征，有效缓解了视频输入信息不充分的问题。<br>
◆ 设计SpaceAlign方法，通过联合利用绝对坐标与相对空间关系施加成对目标约束，使优化目标与空间准确性保持一致，显著增强了模型的空间推理能力。<br>
在多个基准上的大量实验表明该方法相较强基线取得稳定提升，消融研究验证了各组件的独立贡献与协同效果。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.01515">Context-Triggered Robust MPC for Temporal Logic Specifications</a><details><summary>摘要</summary>本文研究离散时间线性系统在加性有界扰动下满足上下文相关线性时序逻辑(LTL)规约的鲁棒反馈控制综合问题。首先利用基于证书的条件保证可达-规避-停留(RAS)规约的几乎必然满足性,然后提出一种将鲁棒模型预测控制(MPC)与局部不变控制器相结合的切换控制架构,其中MPC值函数充当可达性证书,规避通过鲁棒约束实现,停留由局部控制器保证。为获得可计算的优化问题,采用凸对偶性将鲁棒约束转化为等价的确定性凸优化(凸二次规划或二阶锥规划)。在静态与动态环境下的机器人导航仿真验证了方法的有效性。<br>
◆ 基于证书的RAS规约几乎必然满足性条件,为上下文触发的时序逻辑综合提供了低层控制理论基础。<br>
◆ 切换控制架构融合鲁棒MPC与局部不变控制器,MPC值函数兼具可达性证书功能,鲁棒约束与局部控制分别保证规避与停留。<br>
◆ 利用凸对偶理论将鲁棒约束重构为确定性凸优化问题,显著提升了计算可处理性。<br>
◆ 相比Lyapunov方法具有更大的可行域,并天然支持动态环境与在线任务重配置。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.01410">BIFROST: Bridging Invariant Feature Representation for Observation-space Sim2Real Transfer</a><details><summary>摘要</summary>针对机器人策略学习中sim2real迁移因仿真与现实间视觉和动力学差异而失败的问题，本文提出BIFROST方法。<br>
◆该方法通过跨域双模拟目标学习共享历史编码器，将仿真与现实中产生等效长期行为的观测-动作序列映射到邻近的潜在状态，从而域不变地捕获任务共享结构。<br>
◆不同于现有方法针对单一差距使用独立适配模块再堆叠组合的策略，BIFROST直接在原始观测空间统一处理视觉与动力学双重差距。基于该编码器，仿真中训练的策略可零样本迁移到现实，无需额外微调或适配模块。实验在sim2sim视觉导航、sim2real接触丰富操作和视觉伺服任务中均验证了BIFROST的有效性，而域适应与协同训练基线在这些任务中均告失败。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.00673">Path Planning in Physically Viable World Models</a><details><summary>摘要</summary>本文针对机器人在非结构化户外环境中使用过时地图进行长时规划的问题，提出了一种物理可行的世界模型用于路径规划评估。该系统通过将重建的3D高斯泼溅场景与基于物理的仿真相结合，能够在不重新采集传感器数据或重建地图的情况下，生成同一环境的物理修改版本，从而支持&quot;假设&quot;查询。<br>
◆ 提出了物理可行的世界模型，将3D高斯泼溅场景重建与物理仿真深度融合，可针对未来地形变化生成物理修改后的环境副本<br>
◆ 设计了地形感知的规划器，能够综合考虑世界模型模拟的物理事件、障碍物和地形形变，在路径提交前评估其可行性<br>
◆ 在德州中部真实户外场地上，以多级严重程度的模拟洪水为干预条件进行系统验证<br>
实验结果表明，该方法能够暴露仅基于原始重建环境规划时无法发现的长期路径失效和重规划行为，使机器人和操作员在部署前即可评估未来地形变化对路径可行性的影响，从而在撤退与恢复受限的约束环境中显著提升任务决策的安全性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 68 篇</h2>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31941">LeCropFollow: Latent Space Planning for Navigation in Unstructured Crop Fields</a> · <a href="https://felipe-tommaselli.github.io/lecropfollow">代码</a><details><summary>摘要</summary>◆提出LeCropFollow框架，用学习到的潜在表示替代显式几何建模，面向不规则种植、断行等非结构化田间导航难题。<br>
◆将自监督语义热图提取器与TD-MPC2模型式强化学习规划器结合，使机器人能直接在潜在流形中优化轨迹。<br>
◆保留未压缩的语义热图信号，避免传统几何方法在降维为关键点或路径参考时丢失不确定性与语义上下文。<br>
◆实现从简化仿真到真实玉米田的零样本迁移，无需额外微调。<br>
◆田间实验表明，其在非结构化行间表现接近最优基线，并在种植缺口场景中显著降低语义失败率，相比关键点方法减少2.4倍。</details></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31131">Scenario Generation for Testing of Autonomous Driving Systems Using Real-World Failure Records</a> · <a href="https://github.com/anjaliParashar/crash2scenario">代码</a><details><summary>摘要</summary>◆ 论文提出利用真实世界ADS历史故障/事故记录生成仿真测试场景，将自然语言记录转化为可执行测试输入。<br>
◆ 核心创新是构建模块化LLM场景生成流水线，提取类别与上下文信息，并适配具体系统的测试约束。<br>
◆ 方法减少了人工设计场景模板的负担，同时突破传统仿真测试依赖固定场景表示的限制。<br>
◆ 在NHTSA ADS事故记录和Metadrive仿真器上验证，生成了涵盖4类道路、3类非自车运动及施工区异常的多样场景。<br>
◆ 实验表明，生成场景与测试条件一致，并在仅20个场景的有限预算下发现了自动驾驶导航系统的有意义失效。</details></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30698">Vision-Language Procedural Reasoning for Context-Aware Reward Modeling of Robotic Endovascular Guidewire Navigation</a><details><summary>摘要</summary>◆ 论文提出VL-PR框架，将视觉-语言程序推理引入机器人血管内导丝自主导航，以提升复杂血管环境中的上下文感知能力。<br>
◆ 其核心创新是不让多模态大模型直接输出底层控制，而是根据实时视觉观察推断导航阶段、解剖语境和任务进展。<br>
◆ 基于这些高层程序理解，系统动态调整不同奖励项的权重，实现上下文自适应奖励建模。<br>
◆ 该方法使单一策略能够在推进效率、安全性、稳定性等竞争目标之间灵活权衡，并处理复杂阶段切换。<br>
◆ 物理机器人平台实验表明，相比静态奖励方法，该框架提高了任务可靠性和导航效率，具备扩展到多任务血管介入流程的潜力。</details></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30575">MOAR Planner: Multi-Objective and Adaptive Risk-Aware Path Planning for Infrastructure Inspection with a UAV</a><details><summary>摘要</summary>◆提出MOAR路径规划器，面向基础设施巡检中无人机近障飞行需求，同时考虑安全、时间与能耗等多目标优化。<br>
◆引入风险感知代价函数，将预计算代价地图与天气、通信、电池等动态风险因素结合。<br>
◆提出“损伤成本”和“插入成本”概念，用于更细致地刻画路径风险和任务执行代价。<br>
◆设计自适应速度规划框架，使无人机可根据风险变化实时调整轨迹与飞行速度。<br>
◆通过仿真和真实飞行测试验证，结果表明该方法能实时生成覆盖多类指标表现范围约90%的可靠轨迹，提升关键巡检任务的自主性与鲁棒性。</details></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.29908">Pondering the Way: Spatial-perceiving World Action Model for Embodied Navigation</a><details><summary>摘要</summary>◆论文提出SWAM空间感知世界动作模型，将视觉导航从“候选轨迹验证”转为“任务目标驱动”的联合生成范式。<br>
◆SWAM仅需起点和目标RGB图像，即可单次推理同时生成中间RGB-D观测序列与对应动作轨迹，提升目标一致性和规划效率。<br>
◆模型在训练中利用深度伪标签学习空间先验，但推理阶段只依赖单目RGB输入，兼顾空间可行性与实际部署便利性。<br>
◆论文设计视觉引导的动作细化模块，使动作预测与视觉变化更精细对齐，减少轨迹与生成画面不一致的问题。<br>
◆还引入轨迹尺度正则化损失，增强不同导航距离下的预测稳定性，并在成功率、轨迹精度、推理效率和零样本泛化上优于现有两阶段方法。</details></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29222">CORE Planner: Contextual-memory Oriented Reinforcement-learning in Unknown Environments for Robot Navigation</a> · <a href="https://github.com/BBD00/core_planner">代码</a><details><summary>摘要</summary>◆ CORE Planner将传统规划的结构化表示与强化学习决策相结合，使机器人能在无先验地图的未知环境中高效导航到目标。<br>
◆ 方法采用稀疏可见性图表示环境，相比稠密栅格地图降低计算开销，同时保留关键拓扑信息。<br>
◆ 论文引入Transformer进行全局环境理解，并结合上下文记忆机制，缓解环境记忆不足和局部最优问题。<br>
◆ 提出的可见性图稀疏化方法提升了大规模复杂场景中的计算效率和可扩展性。<br>
◆ 该方法仅在图像仿真环境中训练即可实现零样本sim-to-real迁移，实验中路径长度较FAR Planner减少13%，较学习基线最高减少48%。</details></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29192">Empowering a Single-Frequency GNSS Receiver to Achieve High-Precision Positioning with Relative Observations</a><details><summary>摘要</summary>◆提出一种紧耦合状态估计框架，使低成本单频GNSS接收机可结合轮速计、相机、LiDAR等相对运动传感器实现高精度定位。<br>
◆设计滑动窗口因子图，将通用相对运动约束与由连续载波相位跟踪生成的全局“历元到锚点”约束统一融合。<br>
◆引入虚拟锚点机制，在首次观测卫星时锁定其状态作为参考，从而摆脱物理基站依赖。<br>
◆用单频多模态运动先验和鲁棒周跳恢复技术替代多频硬件冗余，保障廉价接收机的载波相位完整性。<br>
◆大量真实实验表明，该方法可将单频GNSS定位精度从数米提升到分米级，为自主导航提供低成本可靠替代方案。</details></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.28760">Vision-Language Models for Deployable Social Robot Navigation: Bridging Semantic Reasoning and Low-Level Control</a><details><summary>摘要</summary>◆本文系统梳理了视觉语言模型在社会机器人导航中的作用，强调其可补足传统导航在语义理解、常识推理和自然语言交互方面的不足。<br>
◆论文提出统一视角，将相关方法划分为高层VLM推理、低层规划控制，以及连接两者的中间机制三部分。<br>
◆其核心创新在于给出一条面向部署的结构化路线图，涵盖语义推理、评估器、空间 grounding、中间表示和控制模块。<br>
◆论文突出混合架构的重要性，指出VLM不能直接替代安全关键控制，而应与经典规划、避障和实时控制协同。<br>
◆此外，文章综述了SRN相关数据集与评测平台，并总结了可靠性、实时性、安全性和社会规范适配等开放挑战。</details></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.28746">He3-Seeker: Robotic Information Planning for Lunar Helium-3 Distribution Mapping</a> · <a href="https://github.com/OpenSpace-Lab/He3-Seeker">代码</a><details><summary>摘要</summary>◆论文首次形式化定义了月球氦-3主动探测与分布制图问题，针对传统遥感方法精度低、可靠性不足的缺陷提出新思路。<br>
◆提出He3-Seeker框架，通过多点钻探、采样与原位分析实现更直接的氦-3分布获取。<br>
◆引入机器人信息规划方法，指导机器人自主导航和主动感知，使采样路径更具信息增益。<br>
◆设计了基于低分辨率轨道遥感数据生成高可信参考氦-3分布的方法，用于算法评估。<br>
◆仿真实验证明He3-Seeker可快速、高保真地完成氦-3分布制图，并公开代码与仿真环境以促进复现。</details></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28152">Regularized Reward-Punishment Reinforcement Learning</a><details><summary>摘要</summary>◆ 论文提出KL-Coupled Policy Regularization（KCPR），让奖励策略与惩罚策略互为动态学习的先验，实现策略层面的直接协同。<br>
◆ 基于KCPR推导KL-Coupled Soft Optimality（KCSO），形成耦合软最优策略和KL正则化Bellman算子，使奖励与惩罚信息共同影响价值传播。<br>
◆ 作者进一步实现深度算法klDMP，用于在复杂环境中训练兼顾任务收益与安全约束的智能体。<br>
◆ 为提升稳定性，论文引入伴随先验软化机制，并研究分离回放缓冲区以平衡奖励和惩罚经验。<br>
◆ 在网格世界和Gazebo机器人导航实验中，klDMP相比DQN、SQL和softDMP表现出更好的安全性与学习稳定性，同时保持有竞争力的任务性能。</details></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27766">RS-Diffuser: Risk-Sensitive Diffusion Planning with Distributional Value Guidance</a><details><summary>摘要</summary>◆ 提出RS-Diffuser，将扩散式轨迹生成与风险敏感离线强化学习结合，面向安全关键场景处理罕见但灾难性的风险。<br>
◆ 方法学习未来状态轨迹扩散模型，并通过独立逆动力学模型将规划轨迹解码为动作，提高规划与控制的模块化能力。<br>
◆ 引入基于分位数回归的蒙特卡洛分布式价值评论器，用于估计候选轨迹的完整回报分布，而非仅关注期望回报。<br>
◆ 在采样去噪过程中加入CVaR等尾部风险目标的梯度引导，使生成轨迹可按风险偏好进行调整。<br>
◆ 单个训练好的模型仅需改变推理时风险参数，即可产生风险规避、风险中性或风险偏好行为。<br>
◆ 在风险敏感D4RL和机器人导航任务中取得领先表现，同时提升平均回报、最坏情况鲁棒性并减少安全违规。</details></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.26839">Ordinal Neural Collapse as a Representation Prior for Visual Navigation</a><details><summary>摘要</summary>论文提出ORION，针对端到端视觉导航中编码器仅受动作损失间接监督、易学到动作无关表征的问题，引入更具结构性的表征先验。<br>
◆ 将导航动作从Far Left到Far Right视为天然有序类别，显式利用动作间的序关系来组织视觉表征空间。<br>
◆ 鼓励各类别表征沿单一判别轴顺序排列，同时压制类内离轴方差，减少模糊场景下的动作不一致。<br>
◆ 将预训练编码器接入扩散式导航框架，并进行端到端微调，实现表征学习与策略生成的统一优化。<br>
◆ 在仿真和真实环境中均取得更高成功率和目标推进效果，尤其在复杂多岔路口等视觉干扰强场景中优势明显。</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.26265">NavIsaacLab: Generating Realistic Crowd via Parallel Robot Learning for Benchmarking Human-aware Navigation</a><details><summary>摘要</summary>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.26047">Learning Robot Visual Navigation in Crowds via Intention-Aware Scene Representations</a><details><summary>摘要</summary>◆论文提出iCrowdNav，一种面向拥挤人群的视觉导航方法，使机器人能从第一视角视觉观测中同时理解行人意图与环境结构约束。<br>
◆不同于将行人简化为2D点的传统方法，该方法利用更丰富的人体姿态、运动和场景视觉线索构建意图感知场景表征。<br>
◆其时空编码器用于提取场景占据信息，帮助机器人理解可通行空间和动态障碍分布。<br>
◆提出Intent-Interact Former，通过注意力机制建模人体姿态与人际交互，从而推断行人的运动意图。<br>
◆这些特征被融合为紧凑状态嵌入，用于深度强化学习策略训练，并在仿真和真实部署中均优于基线方法。</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.25629">Event-Adaptive Motion Planning with Distilled Vision-Language Model in Safety-Critical Situations</a><details><summary>摘要</summary>本文提出EAMP框架，面向安全关键导航中由动态智能体异常行为引发的语义事件，实现高层语义推理与低层运动控制的实时协同。<br>
◆设计提示可配置语义事件触发器PC-SET，仅在检测到短时行为异常时激活语义干预，避免频繁调用大VLM带来的控制延迟。<br>
◆提出事件触发的蒸馏SemNav-VLM，通过物理验证的语义蒸馏，将异常事件映射为离散策略级决策。<br>
◆构建语义模型预测控制SMPC，把策略决策转化为优化目标和几何参考的动态重配置。<br>
◆实验表明，EAMP在安全关键物流场景中提升动态安全裕度，同时保持实时效率，优于现有基线方法。</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.25504">GROVE: Grounded Pedestrian Simulation via Natural Language for Interactive Social Robot Navigation</a><details><summary>摘要</summary>◆提出GROVE，一个基于自然语言的行人仿真框架，可将文本提示直接转化为面向社交机器人导航的复杂场景。<br>
◆支持紧急、排队、常规等预设，也允许自由输入提示，从而降低手工构建行人场景的成本。<br>
◆通过长程人类行为、中程行人导航和短程人机社交交互等模块，分别保证仿真的真实性与合理性。<br>
◆各模块会根据文本意图进行调节，并动态选择合适的SotA方法，以刻画不同情境下的行人行为细节。<br>
◆系统已集成到Isaac Sim、Gazebo和RViz，并在住宅、医院、办公室等环境中验证，生成更真实、多样且具挑战性的社交导航测试场景。</details></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24234">From Open Waters to Enclosed Cabins: ProteusVPR for Cross-Scene Visual Place Recognition in Maritime Perception and Cabin Inspection</a><details><summary>摘要</summary>◆论文聚焦船舶开放甲板与封闭舱室之间的跨场景视觉地点识别难题，指出现有VPR方法在海事机器人巡检中泛化不足。<br>
◆提出ProteusVPR两阶段框架，先用任意标准VPR模型进行候选检索，再通过精细化模块提升定位精度。<br>
◆创新设计几何-视觉估计网络，融合检索图像与前两帧时序信息，并引入几何描述子、局部仿射坐标系和相机方位角编码。<br>
◆构建XHZ数据集，包含8K全景船载图像、多层舱室、甲板过渡区域及严格查询/数据库划分，支持更真实评测。<br>
◆实验表明ProteusVPR可稳定增强多种VPR骨干网络，平均定位误差降低超过60%，展现出强鲁棒性和实用价值。</details></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24180">Deep Learning Approaches for 3D Medical Scene Completion: From Geometric Modeling to Generative Paradigms</a><details><summary>摘要</summary>◆本文系统梳理了2016—2026年3D医学场景补全的发展脉络，覆盖从SSCNet体素语义补全到生成式扩散先验与高斯泼溅渲染结合的新范式。<br>
◆论文总结了体素网格、点云学习、隐式神经场、Transformer、扩散模型和3D高斯基元等表示范式的演进。<br>
◆其核心贡献是构建了较完整的分类体系，帮助理解不同方法在几何建模、语义补全和生成能力上的差异。<br>
◆论文强调了生成式模型与实时渲染技术融合对高质量、可交互3D场景补全的推动作用。<br>
◆最后，论文归纳了当前挑战，并提出下一代3D医学场景补全系统的研究方向。</details></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24101">NavWM: A Unified Navigation World Model for Foresight-Driven Planning</a><details><summary>摘要</summary>◆NavWM提出统一的导航世界模型，将感知、潜在世界推理、动作预测与可控视觉生成整合到同一框架中，缓解传统导航策略的短视决策问题。<br>
◆其核心创新是引入潜在世界token，用于提炼环境中的几何与语义先验，增强智能体对空间结构和时序动态的理解。<br>
◆论文设计了基于anchor的多模态轨迹预测机制，生成多样化候选动作，避免确定性策略导致的模式坍塌。<br>
◆NavWM将生成式世界模型用于闭环规划，通过“视觉预见”模拟未来状态并评估不同路径，从而选择更优导航决策。<br>
◆在多种机器人数据集上的实验表明，NavWM在高保真未来状态生成和零样本导航成功率上均显著优于现有方法。</details></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.23444">SkyJEPA: Learning Long-Horizon World Models for Zero-Shot Sim-to-Real Control of Quadrotors</a><details><summary>摘要</summary>◆提出SkyJEPA，将联合嵌入预测架构引入四旋翼高频实时控制，避免自回归预测误差随时间累积的问题。<br>
◆构建潜在空间动力学模型，实现面向长时域的稳定预测，提升无人机在不确定环境中的决策能力。<br>
◆设计物理启发式prober，将冻结的潜在表示映射为可解释状态，使长时域预测更具物理一致性。<br>
◆将学习到的世界模型与采样式最优控制结合，并部署在嵌入式硬件上实现实时控制。<br>
◆提出自动化、结构化数据生成流程，减少对昂贵且有风险的真实飞行数据采集依赖。<br>
◆通过开环预测和户外闭环实验验证其零样本仿真到现实迁移能力及跨工况泛化性能。</details></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23502">DVL-DeepONet: A Physics-Guided Operator Learning for Resilient Underwater Navigation</a><details><summary>摘要</summary>◆提出DVL-DeepONet，一种物理引导的深度神经算子框架，用于在DVL波束缺失、噪声干扰或传感器配置受限时实现鲁棒水下速度估计。<br>
◆该方法学习从时序惯性/DVL观测到AUV速度向量的非线性算子，突破传统模型在复杂海洋环境中对完整波束和精确传感器的依赖。<br>
◆引入DVL测量物理一致性约束，使网络预测不仅依赖数据驱动学习，还符合DVL几何与测量机理。<br>
◆设计了三类应用变体，分别支持惯性/DVL融合下的抗噪估计、仅DVL条件下的速度学习，以及缺失波束测量恢复。<br>
◆基于约10,000米真实AUV航行实验验证，结果显示其相较模型方法和学习基线整体性能提升约40%，增强了低成本和受损感知场景下的导航韧性。</details></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.22971">Humanoid-OmniOcc: Stereo-Based Full-View Occupancy Dataset for Embodied AI</a> · <a href="https://d-robotics-ai-lab.github.io/humanoid-omniocc">代码</a><details><summary>摘要</summary>◆提出Humanoid-OmniOcc，一个面向类人机器人具身智能的全景双目体素占据数据集，弥补现有自动驾驶数据集在视角、场景和几何先验上的局限。<br>
◆数据集覆盖15个多样化仿真室内场景和5个真实环境，包含超过15.5万样本，具备较强的场景与风格多样性。<br>
◆引入Real2Sim2Real闭环范式，用真实传感器规格构建物理准确仿真，再生成大规模标注数据并在真实采集上验证。<br>
◆提出Humanoid Surround Stereo-guided Occupancy模型，利用双目深度先验提升2D到3D占据预测的准确性。<br>
◆实验表明该方法优于单目基线，并能泛化到未见仿真场景和真实环境，验证了数据集与闭环设计的有效性。</details></td></tr>
<tr><td>2026.06.19</td><td><a href="https://arxiv.org/pdf/2606.21387">Long-Distance Real-World Navigation of the Legged-Wheeled Robot Go2-W Using Deep Reinforcement Learning</a><details><summary>摘要</summary>◆本文面向商用腿轮机器人Go2-W，构建了基于深度强化学习的运动控制器与自主导航系统，验证其在真实长距离场景中的可用性。<br>
◆作者将此前用于四足机器人的仅依赖本体感知的策略扩展到16自由度腿轮机器人，实现了无需外部地形感知的稳健运动控制。<br>
◆论文发现轮式运动会使负载集中于髋关节并导致过热，提出通过负载分配来抑制热集中、提升持续行驶能力的策略。<br>
◆系统在筑波挑战2025中完成约2.8公里自主导航，覆盖人行道、公园和楼梯等复杂环境。<br>
◆实验表明，该方法能在不因过热停机的情况下完成长距离真实世界导航，推进了腿轮机器人从实验室控制到实际应用的落地。</details></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20755">UNSEEN: Uncertainty-aware Navigation via Sparse Estimation in Unknown Environments</a><details><summary>摘要</summary>◆ UNSEEN提出一种仅依赖前置相机的统一导航框架，在未知环境中紧耦合定位、稀疏建图与规划，降低对多传感器和环境先验的依赖。<br>
◆ 其核心创新是显式建模并传播位姿、地图和感知质量的不确定性，使规划不只追求到达目标，也主动选择有利于估计的运动。<br>
◆ 系统以6Hz在线估计带不确定性的稀疏地图和机器人位姿，并在滚动时域内联合优化任务进展与定位精度。<br>
◆ 相比传统松耦合管线和只优化单模块的感知感知方法，UNSEEN将运动指令与视觉感知的相互影响纳入同一决策闭环。<br>
◆ 仿真和真实实验表明，UNSEEN-SLAM将绝对平移误差降低9.8%，UNSEEN-Plan最高提升45%估计精度，并实现100%任务成功率。</details></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20491">Fast Human Attention Prediction for Fixation-guided Active Perception in Autonomous Navigation</a><details><summary>摘要</summary>◆提出GazeLNN，一种面向机器人主动感知的轻量级人类扫描路径预测模型，用Liquid Neural Networks作为循环核心，并结合MobileNetV3提取视觉特征。<br>
◆模型以自回归方式根据当前图像和历史注视信息连续预测 fixation heatmap，从而模拟人类结构化视觉注意过程。<br>
◆在仅需0.61 GFLOPs的计算量下，GazeLNN在MIT Low Resolution数据集上达到0.47 ScanMatch，取得领先性能。<br>
◆相比现有循环式基线方法，该模型在多项指标上表现更优，同时将计算成本降低99.40%，推理速度最高提升6倍。<br>
◆论文进一步将GazeLNN嵌入强化学习训练的主动相机-机器人控制策略，实现由人类注视引导的自主导航感知，并在真实空中机器人上完成验证。</details></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20458">Slow Brain, Fast Planner: Latency-Resilient VLM-Augmented Urban Navigation</a><details><summary>摘要</summary>◆论文指出城市人行道导航中存在“轨迹评分鸿沟”：学习式规划器能生成好候选轨迹，但常因缺乏高层场景理解而选错。<br>
◆提出VLM-Planner接口，让视觉语言模型从规划器候选轨迹中选择更合理的索引，而非用端到端VLA模型替代原规划器。<br>
◆针对VLM 1–3秒推理延迟，设计无需训练的延迟鲁棒轨迹级融合层，将过期VLM选择通过几何相似度和指数衰减转化为实时评分。<br>
◆实验显示，在约2000个真实复杂场景中，VLM选择相比规划器原最优输出将ADE降低30%，尤其改善路口和行人交互等难例。<br>
◆仿真和实机验证表明，该方法在最高5秒延迟下仍保持80%以上成功率，并能在校园人行道上稳定运行。</details></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.19985">Vision-Reasoning-Guided Occlusion Removal from Light Fields</a><details><summary>摘要</summary>◆ 提出一种视觉推理引导的光场遮挡去除框架，将光场积分的物理可见性恢复能力与视觉语言模型的语义推理能力结合起来。<br>
◆ 方法先利用多视角光场积分抑制前景植被等密集遮挡，生成可见性增强的初始场景表示。<br>
◆ 引入视觉语言模型作为条件语义先验，在观测约束下修复退化结构并恢复细节，提升复杂自然场景中的重建质量。<br>
◆ 设计多样本融合策略，将多个生成假设聚合为一致结果，从而减少幻觉伪影并增强恢复稳定性。<br>
◆ 在合成和真实数据集上取得先进性能，在4个合成光场基准场景中获得最高平均SSIM，并展现出对结构化和非结构化采集条件的良好泛化能力。</details></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2606.19067">Sensor Configuration Matters: A Systematic Evaluation of Multimodal SLAM on Quadruped Robots</a><details><summary>摘要</summary>◆本文针对四足机器人在足端冲击、机械振动和快速旋转下SLAM性能不稳定的问题，系统评估了传感器硬件配置对多模态SLAM的影响。<br>
◆作者基于ANYmal D的GrandTour数据集，对视觉、视觉惯性、激光-视觉-惯性SLAM方法进行了统一比较。<br>
◆论文量化分析了相机模态、快门类型和IMU等级在定位精度、鲁棒性与计算资源消耗之间的权衡。<br>
◆实验发现，双目配置整体优于单目和RGB-D，全局快门相比卷帘快门更能减少运动导致的跟踪失败。<br>
◆一个关键发现是，在剧烈腿式运动中，标准惯性融合反而可能削弱以视觉为主的SLAM性能。<br>
◆论文最终给出了面向敏捷四足机器人的传感器载荷设计建议，为可靠自主导航提供了实践依据。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.17294">VISTA: Scale-Aware Visual Navigation via Action History Conditioning</a><details><summary>摘要</summary>◆VISTA针对视觉导航基础模型中“归一化动作”带来的尺度敏感问题，指出不同缩放因子会改变同一轨迹的真实几何形状，从而影响部署安全性与性能。<br>
◆论文提出将归一化动作历史与图像观测共同作为条件输入，使模型显式理解预测动作与机器人实际物理位移之间的关系。<br>
◆该方法提升了模型对不同机器人尺度、动作执行尺度和环境变化的适应能力，增强零样本部署鲁棒性。<br>
◆为应对视觉重复、特征不明显场景中的导航困难，VISTA引入DINOv3编码器，以获得更丰富的空间与几何表征。<br>
◆实验表明，VISTA在室外、森林和办公室等真实未见环境中实现100%目标预测准确率，并平均通过95%的检查点，体现出稳定路径跟随能力。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16953">SidewalkBench: Benchmarking Visual Navigation on Urban Sidewalks</a><details><summary>摘要</summary>本文提出了SidewalkBench，一个专为城市人行道视觉导航设计的综合基准，填补了该领域缺乏统一评估标准的空白。<br>
◆基于NVIDIA Isaac Sim构建，实现了对多样化高保真人行道环境（含程序生成和真实扫描场景）的GPU加速仿真。<br>
◆引入了丰富的基于事件的反应式行人行为及灵活高效的动画，支持在逼真的真实设定下进行模型标准化评估。<br>
研究在330个单元测试、800个行人反应场景和105个长视距场景上对9种模型进行了全面评估。<br>
结果揭示行人交互与长视距鲁棒性是现有模型的关键瓶颈，而利用合成数据扩大训练规模是极具前景的解决方案。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16474">MVOFormer: Flow-Semantic Transformer for Robust Monocular Visual Odometry</a><details><summary>摘要</summary>本文提出MVOFormer框架，旨在解决现有单目视觉里程计方法缺乏可解释互补特征或架构过于复杂的问题，从而显著提升鲁棒性与跨域泛化能力。<br>
◆提出流-语义双分支编码器，协同融合密集几何运动线索与面向对象的语义先验，显式区分静态结构与动态干扰物。<br>
◆设计迭代多模态解码器，实现由粗到细的位姿细化，并在融合多模态表征时动态抑制对不可靠区域的注意力。<br>
实验表明，在无需任何目标域微调的情况下，该方法展现出卓越的零样本泛化能力。<br>
在TartanAir和KITTI等多个基准测试中，MVOFormer显著超越了以往基于学习的帧间方法。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16400">SemGeoNav:A Safety-Guided Visual Navigation Approach with Semantic Reasoning and Geometric Planning</a><details><summary>摘要</summary>现有端到端视觉导航模型缺乏显式几何约束导致避障不可靠，而传统几何规划器难以处理高维视觉目标。为此，本文提出了一种新型分层视觉导航框架SemGeoNav，实现了基于图像的鲁棒导航并显著提升了避障能力。<br>
◆将端到端模型的高级语义推理与基于几何方法的可靠局部规划能力进行紧密集成。<br>
◆引入时间轨迹平滑机制以确保机器人连续且稳定的运动。<br>
真实环境中四足机器人的实验表明，SemGeoNav在成功率和导航时间上均优于ViNT和NoMaD等代表性方法。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16190">Embedded Arena: Iterative Optimization via Hardware Feedback</a><details><summary>摘要</summary>本文核心贡献是提出一种基于硬件在环的智能体框架，以替代人类专家自主完成边缘微控制器上的AI模型与固件协同优化。<br>
◆提出硬件在环的智能体竞技场机制，利用真实硬件的编译烧录与测量反馈，指导大语言模型进行模型与固件的闭环迭代协同优化。<br>
◆验证了纯大语言模型完全无法完成部署，而引入硬件反馈后仅需3次迭代即可成功部署，7次迭代即可超越人类专家水平。<br>
◆实现了极高的模型压缩比且精度损失极小，视觉模型压缩250倍而精度损失不足3.3%，音频模型压缩400倍，使商用微控制器能依靠太阳能实现无电池运行。<br>
该方法在麋鹿检测相机和语音转录可穿戴设备等真实系统中的成功应用，充分证明了其实用价值与工程意义。</details></td></tr>
<tr><td>2026.06.14</td><td><a href="https://arxiv.org/pdf/2606.15846">FlashNav: Ultra-Fast Policy Training for Robot Navigation within 20 Seconds</a><details><summary>摘要</summary>本文提出了FlashNav框架，首次将基于深度强化学习的机器人导航策略训练时间缩短至20秒以内。<br>
该框架训练出的策略能够成功迁移至真实的轮式和足式机器人，在静态与动态室内场景中均展现出可靠的避障能力。<br>
◆提出与导航MDP对齐的仿真理念，保留占据几何与测距感知等核心组件，移除冗余的渲染与高保真物理细节。<br>
◆设计基于批量位图仿真器的全GPU常驻训练流水线，结合FastDSAC学习器在GPU上生成海量并行导航交互数据。<br>
实验表明该框架在多种桌面GPU上均能实现数十秒内的极速训练，并在高端显卡上达到百分之百的成功率。</details></td></tr>
<tr><td>2026.06.14</td><td><a href="https://arxiv.org/pdf/2606.15691">Can Causal Models Enhance Robot Navigation? Online Causal Adaptation for Real-Robot Navigation</a><details><summary>摘要</summary>本文核心贡献在于成功将因果模型集成到真实机器人导航系统中，解决了因果模型在真实环境中部署研究不足的问题。<br>
◆提出将因果模型作为离线评估模块，能准确预测导航轨迹的能力，其预测结果与路径效率正相关且与人类标注高度一致。<br>
◆提出将因果模型作为在线自适应模块，在默认导航能力预测较低时进行干预，显著提升了转弯和避障等复杂场景的导航性能。<br>
实验表明因果模型在任务复杂性增加时对导航的增强尤为有效，而在基线已近最优的简单场景中提升有限。<br>
综上，本研究证明了用于行为解释的因果模型能够成功融入并增强真实机器人的导航系统。</details></td></tr>
<tr><td>2026.06.13</td><td><a href="https://arxiv.org/pdf/2606.15287">G2IA: Geometry-Guided Instance-Aware Retrieval and Refinement for Cross-Modal Place Recognition</a><details><summary>摘要</summary>本文提出了一种用于跨模态地点识别的几何引导实例感知框架G2IA，突破了传统单一全局描述符匹配的局限，有效应对图像与点云间的模态差异和感知歧义问题。<br>
◆在检索阶段，该框架创新性地将VGGT的视觉几何先验与实例特征相融合，构建出与激光雷达地图表征高度兼容的地点描述符。<br>
◆在精炼阶段，提出通过显式验证局部实例形状及其相对空间布局在跨模态间的一致性，对检索候选进行细粒度重排。<br>
实验证明，G2IA在不同定位阈值下均持续提升了图像到点云的地点识别性能。<br>
同时，该框架还展现出了优异的跨数据集泛化能力。</details></td></tr>
<tr><td>2026.06.13</td><td><a href="https://arxiv.org/pdf/2606.15251">Driving, Fast or Slow? Neuro-Symbolic Guidance for Motion Prediction in Multi-Modal Ground Mobility</a><details><summary>摘要</summary>本文提出轨迹合规塑造神经符号框架，通过可解释的概率一阶逻辑增强黑盒运动预测主干网络，解决了现有方法缺乏现实交通规则与行为约束显式编码的问题。<br>
◆提出智能体代码生成流水线，成功将交通规则的自然语言描述转化为概率运动预测的约束。<br>
◆引入反应式数据流推理引擎，能够在场景演进时高效维护并更新合规态势。<br>
◆设计神经置信度评分机制，通过上下文感知衰减合规信号，防止过度自信地误导主干网络的预测方向。<br>
在Argoverse 2基准上的实验表明，该框架能持续提升最先进预测主干的性能，是纯神经预测器的有效且高效的补充。</details></td></tr>
<tr><td>2026.06.13</td><td><a href="https://arxiv.org/pdf/2606.10449">GuideWalk: Learning Unified Autonomous Navigation and Locomotion for Humanoid Robots across Versatile Terrains</a><details><summary>摘要</summary>本文提出了GuideWalk，一个统一的端到端框架，将可穿越性感知的导航引导与地形自适应运动教师相结合，以解决人形机器人在复杂地形上难以协调避障与动态可行运动的导航挑战。<br>
◆提出一种提供显式速度引导的导航模块，将避障与地形条件解耦，从而实现跨多样环境的鲁棒规划。<br>
◆设计了复合教师蒸馏方案，将目标导向指令和动态一致动作聚合并蒸馏至单一策略中。<br>
◆结合强化学习和辅助行为克隆目标对蒸馏策略进行优化，在促进探索的同时保留了教师的优秀行为，进一步提升了鲁棒性。<br>
实验证明，GuideWalk能够在保持人形机器人稳定运动的同时，实现有效且稳健的导航。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14585">Sensitivity Shaping for Latent Modeling</a><details><summary>摘要</summary>本文针对生成式动力学模型中安全检测策略引发的分布外转换问题进行了研究。<br>
现有方法在动力学对关键动作局部不敏感时会失效，导致未支持的动作产生类似演示的预测，从而掩盖了真实的预测误差。<br>
◆揭示了现有固定动力学模型附加事后支持代理时，因局部控制不敏感导致分布外检测信号被抑制的失效机理。<br>
◆提出了支持条件控制灵敏度正则化方法，在高等支持训练区域促进动力学对控制输入变化的敏感局部响应。<br>
◆通过该正则化机制，有效保留了控制引起的变异，同时限制了因经验支持不足导致的不稳定外推。<br>
实验表明该方法显著提升了分布外检测的准确性和闭环规划的安全性。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.13990">SplatlessDF: Continuous Distance Field Mapping with Non-Splatting Gaussians</a><details><summary>摘要</summary>本文提出了SplatlessDF，一个从空间视角利用各向异性高斯元素的连续距离场建图框架。<br>
◆直接参数化高斯并优化恢复可微分距离场，支持在空间域查询距离和梯度，满足机器人导航等下游任务需求。<br>
◆将该方法与二维高斯泼溅耦合，构建仅基于高斯基元的统一框架，同时实现连续距离场学习、表面建模和光度渲染。<br>
◆提出独立距离场与联合渲染两种设置，独立模式提供高效准确的查询，联合模式在改善渲染几何的同时建模距离场。<br>
该研究证明了高斯表示不仅限于表面建模与渲染，在机器人导航建图中同样极具潜力。</details></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.13494">NavWAM: A Navigation World Action Model for Goal-Conditioned Visual Navigation</a> · <a href="https://dachii-azm.github.io/navwam/">代码</a><details><summary>摘要</summary>这篇论文针对目标条件视觉导航任务,提出了导航世界动作模型(NavWAM),将原本仅用于预测的导航世界模型升级为可直接驱动闭环控制的策略模型,解决了传统世界模型必须依赖外部规划器(如CEM采样搜索)才能转化为可执行动作的问题。作者通过仿真预训练与真实机器人适配相结合的方式构建该模型,并在离线基准测试和真实机器人闭环部署中验证其在图像目标导航任务上优于基于规划的世界模型基线及代表性直接导航策略。<br>
◆ 提出基于扩散Transformer的导航世界动作模型NavWAM,首次将未来观测预测、目标进度价值估计与动作序列统一编码到共享的潜在序列中进行联合学习。<br>
◆ 通过将未来预测与决定闭环行为的动作目标、价值目标联合训练,使视觉前瞻能力可直接用于机器人控制,无需额外规划模块。<br>
◆ 摆脱了对CEM式动作搜索的依赖,采用默认策略模式即可实现高效推理,在性能上反超基于规划的世界模型方法。<br>
◆ 设计了仿真预训练加真实机器人适配的两阶段训练流程,有效弥合了仿真到现实的差距,实现了真实场景下的闭环部署验证。</details></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.12349">Traceable Virtual Sea Trials in the Marine Robotics Unity Simulator for Manoeuvring Assessment of Unmanned Surface Vehicles</a><details><summary>摘要</summary>本文扩展了开源MARUS模拟器，提出一种标准化的虚拟海试框架，用于无人水面艇回转和Z形试验的自动执行与数据生成。<br>
◆开发了专门的TC与ZZ数据采集及后处理管道，生成面向系统辨识的即用型数据集，提升了模拟器操纵的重复性与可审计性。<br>
◆实现了可追溯的指令与执行日志记录，并自动提取符合IMO和ITTC标准的操纵性指标。<br>
◆针对差动推力转向提出了指令与执行的分离机制，将操纵输入记录为等效舵指令，实际执行记录为推力衍生的执行层代理。<br>
案例研究验证了该框架可生成符合IMO标准的可重复操纵行为，有效支持水动力导数辨识与数字孪生工作流。</details></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2606.11909">Embodied-BenchClaw: An Autonomous Multi-Agent System for Embodied Spatial Intelligence Benchmark Construction</a><details><summary>摘要</summary>本文针对现有具身空间智能基准构建费时费力且易饱和的问题，提出了Embodied-BenchClaw这一自主多智能体基准构建系统。<br>
◆提出了由规划、构建和评估三个智能体协调的五阶段自动化流水线，可根据用户评估意图端到端生成可更新的完整基准包。<br>
◆引入了可扩展的技能库，提升了基准构建的可复用性和组合性。<br>
◆设计了过程质量控制机制，确保基准构建过程可验证且可修复。<br>
通过实例化多种跨载体和空间能力的基准并结合全面实验验证，表明该系统能显著减少人工成本，构建出可靠、可维护且具诊断价值的具身空间基准。</details></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2606.11636">SAFER-Nav: Enhancing Safety for Visual Robot Navigation via Segmentation-Aware Fine-Tuning</a><details><summary>摘要</summary>◆论文提出SAFER-Nav，通过分割感知微调将障碍物边界和可通行自由空间显式融入视觉导航策略中。<br>
◆该方法针对仅依赖RGB输入的导航基础模型在陌生环境、未见障碍和分布偏移下容易产生不安全轨迹的问题。<br>
◆与外部轨迹修正或手工几何先验不同，SAFER-Nav让策略在训练阶段直接学习安全相关的空间结构表示。<br>
◆方法具有较强兼容性，可适配ViNT、NoMaD等不同RGB导航骨干模型。<br>
◆实验覆盖多种机器人平台、室内环境以及静态和动态障碍场景，结果显示其显著降低碰撞率。<br>
◆同时，SAFER-Nav在提升安全性的同时基本保持了原有的目标到达能力。</details></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2606.08744">MB-Loc: Multi-planar Bird&#x27;s-eye-view Localization in outdoor LiDAR scenes</a><details><summary>摘要</summary>本文提出了MB-Loc框架，解决了现有场景坐标回归方法计算效率低且对视角变化敏感的问题。<br>
◆提出2.5D多平面鸟瞰图表示法，将点云沿Z轴切片并映射带符号深度至2D平面，在保留3D几何的同时利用2D卷积提升计算效率。<br>
◆引入KL正则化潜在瓶颈模块，显式建模空间不确定性且不引入随机噪声，有效应对室外LiDAR的稀疏性。<br>
◆在平面投影前应用3D空间增强策略，迫使网络隐式学习视角不变特征，显著提升旋转鲁棒性。<br>
实验表明该方法在NCLT数据集上达到最优，且以实时推理速度实现了比传统3D架构更高的计算效率。</details></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.10903">AgniNav: Configuration-Driven Cross-Embodiment Local Planning for Robot Navigation</a><details><summary>摘要</summary>◆ AgniNav提出一种配置驱动的单目局部导航框架，使不同机器人形态间的迁移以“碰撞安全包络”为统一接口，而非依赖特定机体或相机安装。<br>
◆ 论文用高度、前长、后长、半宽四个可测参数描述机器人安全包络，其中高度用于条件化图像到伪激光扫描的感知网络。<br>
◆ 其余足迹参数被用于尺寸感知局部规划器，实现按机器人外形进行碰撞检测和轨迹选择。<br>
◆ 训练阶段利用彩色-深度配对数据生成高度条件化的列最小扫描标签，使同一图像可监督不同安全包络，无需为每种机器人重新采集数据。<br>
◆ 实验表明该方法可在Turtlebot2、Unitree Go2和K1人形机器人上零重训练部署，并在Jetson Orin上以30Hz运行，取得较高成功率和较低碰撞率。</details></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.10832">GUIDE: Goal-Initialized Directional Understanding for End-to-End Visual Navigation</a><details><summary>摘要</summary>传统基于学习的视觉导航依赖连续目标更新，不仅增加计算开销，且易在部分可观察下陷入局部短视与死胡同。为此，本文提出GUIDE框架，采用仅开局输入一次目标的目标初始化设定，培育机器人的内在方向感知以实现完全端到端的导航。<br>
◆提出空间锚点预测器，利用多频率本体感受历史提取自运动表征，从而维持长视野的空间上下文与持久方向感。<br>
◆结合原始深度流感知局部几何结构，使策略能够在无后续目标更新与先验地图的情况下克服短视行为。<br>
实验证明，GUIDE使四足机器人能在密集障碍与结构化迷宫中安全导航，验证了其可靠的自运动与方向感知能力。</details></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.10288">MARCH: Model-Assisted Reinforcement Learning for the Perceptive Control of Humanoids over Sparse Footholds</a><details><summary>摘要</summary>本文提出了一种模型辅助的强化学习框架MARCH，旨在解决人形机器人在稀疏落脚点上感知行走的难题，有效结合了基于模型方法的精确性与无模型方法的鲁棒性。<br>
◆利用简化模型生成安全参考轨迹，为安全关键的约束运动提供基础引导。<br>
◆构建基于控制李雅普诺夫函数的奖励机制，以此引导特权教师策略的训练，确保运动的安全与精确。<br>
◆将特权教师策略蒸馏为基于视觉的学生策略，实现从感知输入到动作控制的端到端部署。<br>
该框架不仅提高了样本效率并减少了对复杂学习课程的依赖，还能生成更平滑的步态并在踏脚石任务上达到与无模型基线相当的精度。<br>
该方法在仿真和实物中均得到验证，成功实现了Unitree G1人形机器人在带横向约束的稀疏落脚点上的安全导航。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.14763">Bayesian Optimization for Learning Nonlinear MPC in Autonomous Agent Navigation</a><details><summary>摘要</summary>◆提出一种无地图自主导航框架，将基于LiDAR的高斯占据表示、滚动时域A*反应式规划与非线性MPC紧密结合，实现动态未知环境中的实时避障与轨迹跟踪。<br>
◆在MPC中引入平滑sigmoid障碍物屏障，并通过CasADi/IPOPT求解，提高了碰撞约束处理的连续性与控制可实现性。<br>
◆采用基于TPE的离线贝叶斯优化，自动寻找对导航综合目标近优的控制器参数，缓解MPC参数敏感问题。<br>
◆利用高斯过程代理模型分析参数敏感性和优化景观，为参数选择提供可解释性。<br>
◆该方法具有机器人无关性，并在Unitree Go2仿真和实机上验证，显示仿真调参可有效迁移到硬件，部署成功率最高达90.0%，仿真指标平均提升38.9%。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09569">Efficient Minimal Solvers for Relative Pose Estimation in Autonomous Driving Applications</a><details><summary>摘要</summary>本文针对自动驾驶中相对位姿估计计算成本高且依赖大量特征匹配的局限，提出了一种基于新型平移参数化和一阶旋转近似的高效统一框架。<br>
◆提出结合惯性测量单元垂直方向先验的高效最小求解器。<br>
◆提出利用转向时旋转轴方向先验的高效最小求解器。<br>
◆提出针对地面车辆平面运动假设的高效最小求解器。<br>
这些方法通过减少所需的最小点对应数量并降低代数复杂度，显著加速了RANSAC流程中的假设生成。<br>
实验证明，与现有算法相比，所提求解器在速度和精度间取得了更优的平衡，高度适用于实时自动驾驶系统。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09294">Virtual-point-based Solutions to Handle Generalized Absolute Pose Problem</a><details><summary>摘要</summary>针对现有PnP求解器无法处理多相机系统多投影中心的问题，本文提出了一种基于虚拟点的公式化方法。<br>
◆创新地构建虚拟点公式，搭建了标准PnP与广义位姿问题之间的桥梁，提出可将现有PnP求解器转化为广义位姿求解器的统一流程。<br>
◆基于该框架推导出三种虚拟点广义位姿求解器，即基于Cayley参数化的VGPc、四元数参数化的VGPq和旋转矩阵参数化的VGPr。<br>
◆提出的求解器继承了原PnP算法的精度与效率并显著优于现有广义求解器，其中VGPc在异方差噪声下精度更高，VGPq保持全局最优，VGPr具备卓越计算效率且精度无损。<br>
这项工作为多相机广义绝对位姿估计提供了统一且高性能的解决方案。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09268">VGP-Nav: Metric-Aware Visual Geometric Perception for Robot Navigation</a><details><summary>摘要</summary>本文提出了VGP-Nav框架，仅依赖单目RGB输入即可同时实现机器人的全局定位与度量一致的障碍物感知。<br>
◆将基于定位的视觉几何锚定到由地平面几何推导出的物理尺度约束上，为单目感知提供了可靠的度量参考。<br>
◆在线解决单目尺度歧义问题，生成可直接用于下游规划的基于定位的度量障碍物表示。<br>
该方法避免了多传感器融合带来的复杂标定与高部署成本，克服了传统单目视觉系统无法兼顾全局定位与度量感知的缺陷。<br>
广泛实验证明该框架在多种环境中具有强泛化能力，并在真实移动机器人上成功部署，实现了低成本且安全的自主导航。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09139">A Geometric Framework for Absolute Pose and Velocity Estimation with Event Cameras</a> · <a href="https://github.com/Zibin6/EventPoseVelocity">代码</a><details><summary>摘要</summary>针对事件相机绝对位姿与速度同时估计的难题，本文提出了一种基于场景3D直线及其触发事件的几何框架。<br>
◆提出了两个核心几何约束：3D直线与其对应事件平面法向量的正交性，以及事件与其关联直线2D投影的共线性。<br>
◆针对绝对位姿估计，设计了高效的线性求解器和提供旋转全局最优解的多项式求解器。<br>
◆针对速度估计，开发了兼顾效率的线性求解器和提升精度的基于优化的求解器，以恢复角速度和线速度。<br>
该方法仅需最少三个事件与直线的对应关系即可独立确定6自由度绝对位姿或速度。<br>
实验表明该方法实现了目前最优性能，在精度和计算效率上均显著优于现有方法。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.07118">QuadVerse: An Integrated Framework Aligning Visual-Physical Reality for Quadruped Simulation</a><details><summary>摘要</summary>QuadVerse 是一个面向四足机器人仿真的集成框架,旨在解决仿真到现实(sim-to-real)迁移中视觉与动力学差距相互耦合、累积传播的问题。该框架以重建场景作为统一的校准基底,将视觉感知、物理交互与执行器动力学三方面对齐,从而显著缩小仿真与真实环境的差距。实验证明,QuadVerse 在重建质量与运动跟踪精度上均优于相关基线方法,并可在无需任务级真实环境采样的情况下,实现零样本视觉导航策略的稳健部署。<br>
核心贡献与创新点如下:<br>
◆ 提出 QuadVerse 集成框架,首次将视觉、接触物理与执行器动力学三类 sim-to-real 差距统一在同一校准基底上对齐,避免了传统方法分别处理所导致的误差累积与耦合问题。<br>
◆ 基于 RGB 视频构建几何约束的 3D 高斯泼溅(3DGS)场景,既支持批量化的高真实感第一视角渲染,又可提取带语义的可碰撞网格,实现&quot;视觉渲染&quot;与&quot;物理仿真&quot;的双重可用性。<br>
◆ 提出基于语义网格的接触校准方法:利用空间可变摩擦先验进行初始化,再通过轨迹后验搜索进行精细化优化,实现地形接触参数的精准建模。<br>
◆ 设计残差动力学补偿器,在已完成接触校准的地形上回放真实轨迹进行训练,有效解耦地形接触误差与执行器非理想特性,使补偿更具针对性。<br>
◆ 在上述基础上实现了无需任务级真实采样的零样本视觉导航策略部署,验证了该框架在真实机器人任务中的实用性与泛化能力。</details></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06130">Towards Realistic 3D Sonar Simulation</a><details><summary>摘要</summary>现有三维声纳仿真通常依赖几何驱动渲染，将其视为水下激光雷达，忽略了折射和多径干涉等基本声学现象。<br>
◆提出一种结合GPU加速图形引擎与物理声学传播原理的模块化真实三维声纳仿真架构。<br>
◆在NVIDIA Isaac Sim中实现了基于Water Linked 3D-15的体积三维声纳模型并集成到水下仿真框架中。<br>
◆通过硬件在环配置验证系统，在Jetson Orin Nano上运行改进的FastLIO2融合多源合成数据。<br>
最后通过与真实港口检测数据的对比，刻画了仿真与现实的差距，并为全声学驱动的体积感知指明了路线图。</details></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.05677">LongSpace: Exploring Long-Horizon Spatial Memory from Perception to Recall in Video</a><details><summary>摘要</summary>针对现有多模态大语言模型在长视距任务中缺乏对先前空间布局和视角变化等空间记忆进行检索与回忆的能力，本文进行了深入研究。<br>
◆提出LongSpace-Bench基准，这是一个基于房间漫游视频的长视距空间记忆评测数据集，全面覆盖场景感知、空间关系和空间记忆三大维度。<br>
◆提出LongSpace记忆框架，将长视频建模为序列块进行处理，突破了长视频空间推理的瓶颈。<br>
◆在解码器早期层引入3D结构线索，增强了模型对底层空间结构的感知与建模能力。<br>
◆构建层感知记忆机制，实现了问题引导下的精准空间信息检索与召回。<br>
实验表明该框架显著提升了长视频空间理解能力，证明了显式空间记忆是长视距视频模型的关键能力。</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.05437">Uncertainty-Aware Adaptive Sensor Fusion for Autonomous Navigation</a><details><summary>摘要</summary>本文提出一种结合混合深度学习与无迹卡尔曼滤波的方法，以提升视觉惯性里程计在自主导航中的姿态估计精度。该模型采用视觉Transformer网络提取IMU数据的时间依赖性，并利用多尺度卷积神经网络学习视觉数据的光流运动线索。<br>
◆提出自适应传感器融合模块，通过利用估计的不确定性对视觉和惯性特征进行动态加权，增强了复杂环境下的鲁棒性。<br>
◆设计新颖的不确定性感知损失函数，将预测不确定性显式融入学习过程，有效应对噪声或不完整的传感器输入。<br>
在KITTI数据集上的评估表明该方法在绝对轨迹与相对位姿误差上显著超越基线，且在A100上达155帧每秒的高效处理速度，极适于资源受限系统。</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04907">WAM-Nav: Asymmetric Latent World-Action Modeling for Unified Visual Navigation</a><details><summary>摘要</summary>本文提出WAM-Nav，一种用于具身视觉导航的潜在世界-动作模型，通过联合学习动作生成与潜在视觉预见，解决了现有反应式策略缺乏前瞻性和模块化方法易产生误差累积的问题。<br>
◆采用共享扩散Transformer进行非对称联合扩散，同时生成长视界动作与短视界视觉预见，有效降低了多步自回归带来的推理延迟与视觉误差累积。<br>
◆引入双流上下文条件机制，将片段级自运动历史与序列视觉观察相融合，促使生成更加平滑且一致的导航轨迹。<br>
◆设计统一目标对齐模块，保持不同目标类型的平衡表征，使单一策略即可同时支持图像目标、点目标及无目标探索任务。<br>
实验证实该模型泛化性优异，图像目标与点目标导航成功率分别提升15.7%和3.3%，并在真实场景中实现了85%的零样本迁移成功率。</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04871">Recent Advances and Trends in Learning-based 3D Representations</a><details><summary>摘要</summary>本文系统综述了基于学习的三维表示方法，涵盖从传统离散显式格式到新兴连续隐式场及基元泼溅的演进。论文详细阐述了各类表示的公式变体、优缺点及关键应用，并总结了开放挑战与未来方向。与广泛讨论三维重建的综述不同，本文核心贡献在于聚焦表示本身的演进。<br>
◆聚焦三维表示自身的演进过程，而非宽泛地讨论三维物体与场景重建。<br>
◆着重强调向隐式表示和基于基元的表示的范式转变。<br>
◆提供新兴三维格式如何从根本上改变三维与四维工作流的新颖视角。</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04569">MineXplore: An Open-Source Reinforcement Learning Exploration Benchmark for GNSS-Denied Underground Environment</a><details><summary>摘要</summary>本文提出了MineXplore，首个基于真实生产矿山几何结构且兼容GPU加速的开源强化学习探索基准，解决了地下无GNSS环境下缺乏高保真仿真平台的问题。<br>
◆提出六阶段轮廓到MJCF的转换流程，构建了超十万平方米的隧道网络，并引入八边形截面、激光雷达锯齿墙壁、多摩擦区、全局倾斜和周期性光照等真实矿井特征。<br>
◆通过高达0.9538的交并比和79.4%的六维表面纹理相似度，严格验证了环境重建的高几何与视觉保真度。<br>
◆基于RLlib的单智能体PPO基线实现了88.89%的最佳滚动覆盖率，证实该基准能支持在真实地下感知与拓扑约束下进行稳定且可复现的策略学习。<br>
MineXplore填补了开源生态系统的空白，为极端地下环境下的自主导航研究提供了标准化的测试平台。</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04534">MAD: Mapping-Aware World Models for Agile Quadrotor Flight</a><details><summary>摘要</summary>本文提出了MAD，一种用于敏捷四旋翼飞行的建图感知世界模型，解决了传统纯反应式方法在杂乱场景中面临的部分可视和高延迟问题。<br>
◆摒弃原始图像重建，通过学习循环潜在动力学来重建以机器人为中心的占据栅格图、可视栅格图及本体感受状态，强制潜在状态编码与避障直接相关的局部几何和可视历史。<br>
◆在DiffAero框架中利用GPU并行建图模块进行训练，为占据和可视状态提供高吞吐量的监督信号。<br>
基于该模型的智能体在导航和竞速任务中实现了更高的成功率和更快的飞行速度，展现出优越的跨任务迁移能力，并能生成可解释的地图预测和精准的自运动估计。<br>
策略成功部署于实体四旋翼，在有限感知下实现安全飞行，仿真与真实森林实验最高速度分别达9.66m/s和5.05m/s。<br>
这项工作证明了建图感知世界模型在模块化导航与端到端学习之间提供了实用的折中方案。</details></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03340">Autonomous Navigation System for Library Service Robot Based on Unitree Go2 Edu</a><details><summary>摘要</summary>本文提出了一种基于Unitree Go2 Edu四足机器人的ROS 2自主导航系统，专为图书馆狭窄过道和动态环境设计。该系统集成了4D激光雷达、深度相机和IMU，并融合了RTAB-Map视觉激光SLAM、AMCL与EKF定位以及基于Nav2的A*和DWA规划算法。<br>
◆突破传统将图书馆视为崎岖地形的假设，专注解决实际部署中的移动不连续性问题，如地面过渡、临时杂物和部分受阻通道，克服了低底盘轮式平台的局限。<br>
◆构建了针对四足机器人的多传感器融合与完整导航堆栈，实现了复杂室内场景下的精准建图、定位与动态避障。<br>
◆在真实图书馆中进行了严格验证，系统在静态、低密度动态和高密度动态场景下的导航成功率分别达到100%、96%和88%，且建图平均误差仅为3.7厘米，证明了其高效性与准确性。</details></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01951">Co-training with Ego-centric Video and Demonstration for Robot Navigation Task</a><details><summary>摘要</summary>现有的视觉语言动作模型依赖昂贵的真实机器人数据，且将第一人称人类视频应用于移动机器人导航面临视角变化的挑战。本文提出了一种将第一人称行走视频转换为移动机器人模仿学习数据集的框架。<br>
◆该方法通过估计人类视频中的相机运动，将其转换为与地面移动机器人兼容的动作表示。<br>
◆通过联合训练人类衍生数据与机器人收集数据，克服了单一数据源的局限，提升了模型的语言理解与动作生成鲁棒性。<br>
实验验证了第一人称人类视频作为移动机器人学习有效且可扩展数据源的潜力。</details></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01892">Adversarial Attacks on Robot Localization Systems via Deep Feature Perturbation</a><details><summary>摘要</summary>本文研究了基于深度学习的机器人定位系统面对对抗攻击的脆弱性，提出了一种针对视觉定位中乘积量化的对抗查询生成框架。<br>
◆提出轻量级乘积量化网络（LPQN）来扰动查询特征编码，误导检索过程返回语义无关的数据库条目。<br>
◆设计了前向与反向两阶段生成程序，前向传播扰动特征分布，反向传播通过优化细化扰动。<br>
◆LPQN的轻量化设计能够在极小的计算开销下，生成细微却高效的对抗性扰动。<br>
大量受控与真实机器人环境实验证明，该方法显著降低了定位系统性能，暴露了实际应用中的关键安全漏洞。</details></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01788">PlatonicNav: Unveiling Semantic Correspondence in Navigation with Platonic Topological Maps</a> · <a href="https://github.com/AIGeeksGroup/PlatonicNav">代码</a><details><summary>摘要</summary>本文将柏拉图表示假设扩展至具身导航领域，把纯视觉对象导航、跨模态对象导航和视觉语言导航统一为同一对象中心语义流形的三种接口，提出了免训练的PlatonicNav框架。该框架通过构建柏拉图拓扑图并融合几何与语义节点距离，在仿真基准和实体机器人上验证了其无需显式跨模态训练即可跨任务、跨模态与跨实体泛化的能力。<br>
◆提出免训练框架PlatonicNav，构建柏拉图拓扑图，融合自监督视觉编码器中的几何与语义节点距离。<br>
◆利用盲匹配机制实现语言目标对齐，无需任何配对的视觉-语言数据或显式跨模态监督。<br>
◆验证了独立训练的视觉与语言编码器共享通用语义结构，揭示了纯视觉建图即可实现语言对齐的潜力。</details></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01605">Embedding Semantic Risk into Distance Fields and CBFs for Online Monocular Safe Control</a><details><summary>摘要</summary>本文提出了一个在线单目感知到控制框架，将语义风险直接嵌入到控制障碍函数所使用的欧几里得符号距离场中，实现了语义感知的安全导航与遥操作。<br>
◆提出将语义信息直接编码到ESDF中，在控制优化前融合语义风险，使高风险物体在安全场中产生更大的空间影响。<br>
◆结合基础模型SLAM前端与逐帧语义分割，从单目RGB视频在线重建并融合具有像素级类别标签的密集3D几何结构。<br>
◆在ESDF计算前施加依赖类别的膨胀，并通过依赖类别的增益进一步调节CBF控制器的响应，改变了以往仅在下游调整控制器的方式。<br>
实验表明该框架能以10至20赫兹的频率在线运行，并在遥操作和自主导航中成功展现出语义感知的安全行为。</details></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.01545">Hierarchical Object Representation for Spatial Robot Perception: Points, Meshes, and Superquadrics</a> · <a href="https://github.com/perceptica-robotics/Hickory">代码</a><details><summary>摘要</summary>本文提出了一种用于空间机器人感知的层次化物体表示方法，解决了现有三维场景图中物体几何表示过于简化的问题。该表示方法能够支持高保真物体重建、鲁棒重定位与安全导航规划。<br>
◆设计了四层渐进式抽象的几何表示结构，从原始传感器数据逐步过渡到密集三维网格，最终提炼为超二次曲面解析基元，实现了稀疏且解析的几何表达。<br>
◆开发了直接从机器人RGB-D图像流构建该层次化表示的完整处理流程，验证了其在室内外开放集物体场景中的有效性。<br>
◆提出基于超二次曲面的地图对齐方法，在多种数据集上的表现超越了当前最先进方法ROMAN，并实现了密集环境下高效且解析的碰撞检查。</details></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2605.27095">Adversarial Dual On-Policy Distillation from Expressive Teacher</a> · <a href="https://github.com/vanzll/FA-OPD">代码</a><details><summary>摘要</summary>针对现有具身控制模仿学习方法仅依赖离线专家数据而缺乏在线纠正信号，且标准在线策略蒸馏无法适用于仅有演示场景的问题，本文提出了FA-OPD方法。该方法从演示中学习流匹配教师并与轻量级MLP学生共同训练，在学生交互过程中提供双通道互补信号。<br>
◆设计奖励通道，通过学习状态-动作对的专家相似性目标来驱动长视野策略优化，促进在线探索。<br>
◆设计动作通道，在学生实际访问的状态上提供密集的局部目标，稳定策略的利用。<br>
◆将双通道巧妙耦合，使奖励蒸馏能够泛化超越逐点演示，同时动作蒸馏将探索锚定在类专家行为附近。<br>
实验表明，在六个机器人导航、操作和运动基准测试中，FA-OPD超越了强基线，并在噪声或有限演示条件下展现出显著增强的鲁棒性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-05">2026-05 · 35 篇</h2>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.31</td><td><a href="https://arxiv.org/pdf/2606.01277">DeepIPCv3: Event-Aware Multi-Modal Sensor Fusion for Sudden Pedestrian Crossing Avoidance</a> · <a href="https://github.com/oskarnatan/DeepIPCv3">代码</a><details><summary>摘要</summary>本文提出了DeepIPCv3多模态自动驾驶框架，旨在解决传统帧传感器在突发行人穿越场景下存在的感知延迟和运动模糊问题。<br>
◆提出受Transformer启发的跨模态注意力机制，动态关联激光雷达的稠密三维空间几何与动态视觉传感器的微秒级异步事件流，在保留场景结构感知的同时优先处理高速动态更新。<br>
◆设计混合策略网络，将启发式轨迹跟踪与直接神经预测相结合，把融合后的潜表征精准映射为安全局部航点和可执行控制命令。<br>
◆构建涵盖正午和夜间挑战性条件的自定义多模态数据集进行严格离线评估，证明该融合方式能消除曝光失效与运动模糊，取得最低的轨迹和控制命令误差。<br>
该框架不受环境光照影响，能够实现高度敏捷且数学上有界的规避机动，相关代码即将开源。</details></td></tr>
<tr><td>2026.05.31</td><td><a href="https://arxiv.org/pdf/2606.00990">OSCAR: Obstacle Survival Curves for Adaptive Robot Navigation</a><details><summary>摘要</summary>该论文提出了OSCAR框架，解决移动机器人在图导航中遇到临时障碍物时等待与绕行决策效率低下的问题。传统方法通常采用固定规则，忽略了不同类型障碍物持续时间的差异。<br>
◆引入生存建模方法，利用在线经验学习基于障碍物类别的剩余清除时间分布，并创新性地处理了机器人提前绕行时产生的右删失观测数据。<br>
◆将生存模型集成到时间相关的图规划器中，为每个被阻塞的边动态计算耐心阈值，智能平衡等待与绕行的时间成本。<br>
◆框架具备持续更新能力，能够跨导航回合不断优化清除时间估计。实验表明，该方法在仿真中不到20次观测即可收敛至接近真实分布的Oracle水平，真实部署也验证了其在线学习与自适应优化的有效性。</details></td></tr>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00709">BEVIO: Efficient Bird&#x27;s-Eye-View based Sparse-Update Visual-Inertial Odometry for Lunar Day-Night Navigation</a><details><summary>摘要</summary>针对月球车在极端资源限制下视觉更新稀疏以及昼夜自照明导致特征关联困难的问题，本文提出了BEVIO算法。<br>
◆提出基于鸟瞰图的图像匹配方案，增强了对较大帧间运动的鲁棒性。<br>
◆在视觉外观发生显著变化时，依然能实现可靠的特征匹配，克服了昼夜及自照明环境的挑战。<br>
通过高保真月面仿真和半比例月球车真实长时昼夜部署实验进行了广泛评估。<br>
结果表明，该方法在视觉更新率低至0.25赫兹时仍能实现可靠的昼夜导航，非常适合算力与功耗受限的月球车。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2606.00297">Predicted-Flow Control Barrier Functions for Real-Time Safe Optimal Control</a><details><summary>摘要</summary>该论文针对传统控制屏障函数(CBF)难以构造且具有短视性的问题,提出了预测流控制屏障函数(P-CBF)框架,将CBF从当前状态的函数推广为有限预测时域内参数化控制规划下预测流的泛函,使安全保证覆盖整个预测时域,并通过单一凸优化(在多面体约束下退化为二次规划)统一了有限时域积分代价优化与安全认证,所提出的FlowBarrier算法在非完整地面机器人密集环境导航实验中相比非线性MPC和两种CBF安全滤波方法实现了最高目标到达率、零安全违例和最低计算耗时。<br>
◆ 提出预测流控制屏障函数(P-CBF)概念,将传统基于当前状态的CBF推广为基于参数化控制规划下预测流的泛函,克服了CBF的短视性缺陷。<br>
◆ 引入终端候选P-CBF机制,要求预测流在终端时刻进入备份安全集,从而解决了控制约束下P-CBF有效性难以保证的问题。<br>
◆ 创新性地提出规划时移(planning-time shift)概念,通过调节预测时域长度提供额外自由度,确保优化问题的可行性。<br>
◆ 实时控制量、控制规划参数与规划时移由单一凸优化联合求解,保证可行性并使关联安全集前向不变,在多面体控制约束下可简化为QP问题。<br>
◆ 实现了有限时域积分代价优化与全时域安全认证的统一框架,并通过FlowBarrier算法在100次实验中验证了其在到达率、安全性和计算效率上的全面优势。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31314">AR Forcing: Towards Long-Horizon Robot Navigation World Model</a><details><summary>摘要</summary>本文针对基于扩散的机器人导航世界模型中训练与推理存在的分布偏移导致长程预测不稳定的问题，提出了AR Forcing自回归训练策略。<br>
◆将标准扩散损失整合到自回归训练循环中，消除了并行监督与自回归推理之间的不一致。<br>
◆模型每一步利用自身预测更新上下文并优化单步噪声预测目标，使训练显式暴露于推理状态分布。<br>
◆无需引入额外判别器或分布匹配损失，保留了原始扩散框架与采样器，易于集成。<br>
实验表明，该方法在多域导航数据集上显著提升了长程导航的图像生成一致性与轨迹预测精度，增强了模型在复杂环境下的鲁棒性。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.30696">Geometry-Aware Control Barrier Functions for Collision Avoidance via Bernstein Polynomial Approximations</a><details><summary>摘要</summary>针对具有不规则几何形状机器人和障碍物的安全导航问题，传统控制障碍函数的形状代理往往过于保守或导致约束数激增。本文提出了一种基于伯恩斯坦多项式符号距离场的几何感知控制障碍函数。<br>
◆提出基于BP-SDF的统一表示方法，将障碍物与机器人统一建模，并以统一的最小距离来表示障碍函数。<br>
◆利用伯恩斯坦多项式的可微性，可以轻松地以闭环方式强制执行控制约束。<br>
仿真结果表明，该方法在单机器人导航和异构多机器人避碰场景中均能高效保障安全。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.29973">Replicable Simulation-Based Robot Validation through Provenance</a><details><summary>摘要</summary>该论文针对基于仿真的机器人测试可复现性不足的问题，提出将数据溯源与FAIR原则相结合以提升测试文档的透明度。<br>
◆提出将数据溯源与FAIR原则深度融合，通过追踪产物关联和添加关于文件来源与设计决策的机器可读元数据来保障验证的可复现性。<br>
◆强调溯源与元数据不应作为最终数据集的事后补充，而必须内嵌于生成数据集的测试流程中，从而实现测试证据的端到端重建。<br>
论文通过扩展现有仿真测试框架引入溯源跟踪与元数据收集机制，成功对移动机器人导航数据集进行了结构化溯源与FAIR元数据的丰富。<br>
最后，论文总结了集成过程中遇到的词汇对齐、属性选择与领域标准采用等障碍，并为在机器人验证工作流中实施以溯源为中心的FAIR元数据提供了可操作建议。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.26304">Collaborative Navigation and Exploration with $β$-Sparse Gaussian Processes</a><details><summary>摘要</summary>针对未知环境下异构机器人协同导航面临传感、通信和计算限制的问题，本文提出了一种领航机器人与移动传感器机器人的协同导航框架。该框架使传感器能在带宽受限的情况下，在线联合选择传输的地图点与导航动作，并预测未探索区域。<br>
◆提出β-稀疏高斯过程模型，这是一种用于任务感知诱导点选择的新颖且鲁棒的变分稀疏高斯过程模型。<br>
◆开发了一种动作选择策略，有效平衡了任务相关性与环境探索。<br>
仿真实验表明，该框架相比无通信场景可减少18%的路径成本，相比原始数据传输基线可减少76%的信息传输量。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30468">Learning-Based Navigation for Indoor Mobile Robots</a> · <a href="https://ntdathp.github.io/rl_robot_web/">代码</a><details><summary>摘要</summary>该论文提出了一种面向室内移动机器人的学习式导航框架,将全局规划与局部控制相结合,通过监督学习训练全局路径规划器,并采用行为克隆与强化学习相结合的方式优化局部规划器。该方法在仿真与真实室内环境中均得到验证,能够生成可行的全局路径并输出安全可靠的运动指令,实现避障与目标导向的自主导航,展示了学习式全局规划与强化学习精调局部控制相结合的有效性。<br>
核心贡献与创新点如下:<br>
◆ 提出了一种端到端的学习式室内导航框架,将神经网络全局规划器与学习式局部规划器有机整合,实现从路径生成到运动控制的统一学习方案。<br>
◆ 设计了基于代价感知A*专家轨迹监督训练的神经全局规划器,使网络在模仿专家的同时学习到代价信息,从而生成更优的全局路径。<br>
◆ 提出了Learning-Based DWA局部规划器,将传统动态窗口法的连续控制问题转化为在DWA动作格上的离散候选选择问题,既保留了DWA的可行性优势又引入了学习能力。<br>
◆ 采用两阶段训练策略,先通过行为克隆获得初始策略,再使用带可行性掩码的PPO进行强化学习精调,提升了训练稳定性与最终性能。<br>
◆ 引入可行性感知掩码机制,在强化学习过程中过滤不安全或不可行动作,保障了学习过程与执行阶段的安全性。<br>
◆ 在仿真与真实室内环境中均完成了系统部署与验证,并开源代码,体现了方法的实用性与可复现性。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.29937">Fisher-Preserving Guidance: Training-Free Manifold Constraints for Safe Diffusion Control</a><details><summary>摘要</summary>本文针对扩散模型在视觉导航中因更新偏离训练流形而导致轨迹不可靠的问题，提出了一种无需训练的推理方法。<br>
◆提出基于外积跨度投影的费雪保持引导机制，在优化任务目标的同时避免离分布动作引起的费雪漂移，确保更新不偏离流形。<br>
◆利用低秩雅可比分解计算费雪保持更新，每步仅需单次反向传播，满足实时应用要求。<br>
◆引入截断费雪去噪敏感度作为不确定性信号，以此实现鲁棒的多样本动作混合策略。<br>
实验表明，该方法在多种仿真和真实机器人导航任务中，无需额外训练即可显著优于强扩散策略基线。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.29599">How to Relieve Distribution Shifts in Semantic Segmentation for Off-Road Environments</a><details><summary>摘要</summary>本文针对越野环境语义分割中由域差异和传感器损坏引起的分布偏移问题，提出了ST-Seg框架。该框架通过显式扩展源分布来提升分割的鲁棒性和越野导航的安全性。<br>
◆提出风格扩展方法，通过生成多样化的逼真风格拓宽域覆盖范围，有效增强源域有限的风格信息。<br>
◆引入纹理正则化技术，利用深度纹理流形稳定受风格增强学习影响的局部纹理表示。<br>
◆打破以往在固定源分布内隐式泛化的局限，提供了一种直观且显式扩展源分布以应对分布偏移的新思路。<br>
实验证明该框架在多种分布偏移的目标域上均显著优于现有方法。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.29532">GUITestScape: Towards Open-set Evaluation on Exploratory GUI Testing</a><details><summary>摘要</summary>当前探索性GUI测试评估存在两大不足，即仅关注交互缺陷而忽视显示缺陷，且评估受限于预定义标注而无法区分不同的失效模式。<br>
◆提出交互式基准GUITestScape，涵盖61个真实安卓应用及508个交互与显示类型的预设缺陷，弥补了现有基准的缺陷类型局限。<br>
◆引入开放集评估器GUIJudge，将智能体的测试轨迹分解为独立可诊断的能力，实现了超越预定义标注的过程感知评估。<br>
实验表明，GUIJudge大幅优于所有基线，提供了可靠的评估结果。<br>
此外，基准测试揭示了现有模型在两类缺陷上的检测瓶颈，且将GUIJudge的验证器集成至现有智能体中无需重训即可显著提升其检测性能。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.26974">Trust, Geometry, and Rules: A Credibility-Aware Reinforcement Learning Framework for Safe USV Navigation under Uncertainty</a><details><summary>摘要</summary>本文针对无人水面艇在感知不确定性下安全且符合COLREGs规则的导航难题，提出了一种融合感知可信学习、几何安全屏蔽与连续规则感知嵌入的强化学习框架。<br>
◆可信度加权价值学习通过滤波协方差与经验误差的差异推导动态信任因子，调节评论家异方差损失，防止策略对噪声过拟合。<br>
◆协方差膨胀速度障碍将位置估计不确定性映射为角度裕度，构建保守的几何屏蔽以覆盖危险探索动作。<br>
◆风险感知的COLREGs责任嵌入将二元相遇责任松弛为连续规则信号，提供平滑扇区转换信息并抑制稀疏奖励引起的振荡。<br>
仿真实验表明，该框架能有效提升应对感知不一致的训练鲁棒性，并在避碰与规则合规性上显著优于基线方法。</details></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2606.00117">Ontology-Guided Reasoning for Affordance-Based Explanations of Robot Navigation</a><details><summary>摘要</summary>本文提出了一种基于本体引导推理的机器人导航可供性解释方法，使机器人在路线受阻时能推理环境物体的可供性与状态变化以寻找安全通过方式。<br>
◆构建局部可供性本体，对附近实体、可供性、可供性状态及定性空间关系进行统一的结构化表示。<br>
◆提出假设评估机制，通过评估假设的对象与可供性状态变化作为候选解释因子，生成语义基础扎实且具有可操作性的解释。<br>
◆突破传统局限，将可供性本体从单纯的环境语义描述提升为支持可解释性与可靠自主性的推理基础。<br>
在图书管理员机器人场景的测试中，该方法比纯语义基线更准确地识别解释因子，并在语义杂乱增加时保持强鲁棒性。</details></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28330">Chance-Constrained MPPI under State and Dynamic Object Prediction Uncertainty and the Evaluation of Collision Risk Calibration</a><details><summary>摘要</summary>现有机会约束MPPI控制隐式假设上游定位与感知不确定性已良好标定，但实际估计器常标定不当，导致过度自信引发安全违规或缺乏自信引发保守冻结。<br>
◆提出一种严谨的评估方法，应用严格评分规则来评估闭环执行期间预测碰撞风险的统计有效性。<br>
◆提出双不确定性机会约束管MPPI实时风险感知规划架构，通过单管无迹变换近似联合整合定位不确定性，并利用蒙特卡洛聚合整合动态障碍物预测不确定性。<br>
在高度杂乱环境中，该框架实现了稳健的失效缓解，能安全过渡至保守机动而不陷入死锁。<br>
其导航成功率较基线提升近28%，且旅行时间最短、社会作用力最小，证明可靠的概率安全性需要整个技术栈具备统计有效的不确定性估计。</details></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28110">STR Robot: Design of an Autonomous Mobile Robot from Simulation to Reality</a> · <a href="https://ntdathp.github.io/outdoor-robot-web">代码</a><details><summary>摘要</summary>本文核心贡献是实现了基于现有机械平台的自主移动机器人从仿真到现实的完整部署。研究未聚焦机械设计，而是重点开发了机载控制、自定位与自主导航系统。<br>
◆创新性地将机载感知与计算相结合，实现了无需外部辅助的机器人位姿估计与自主导航。<br>
◆验证了一套仿真优先的开发框架，即先在仿真中构建与测试整体系统，再成功部署至真实机器人，证明了仿真是开发可靠系统的有效基础。<br>
项目代码即将开源，为相关研究提供了可复用的资源。</details></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26473">Orion: Enabling Self-adaptive Memory Management for On-device Online Continual Learning</a><details><summary>摘要</summary>本文提出了Orion框架，旨在严格内存约束下协同优化在线持续学习的训练延迟、可塑性与稳定性，实现可行的设备端部署。<br>
◆提出基于木桶效应的统一运行时指标URGE，动态地为在线持续学习各组件重新分配内存。<br>
◆在操作系统和应用层面联合协调批处理、回放缓冲区和优化策略，以自适应应对动态内存压力与工作负载变化。<br>
◆引入系统级数据预取技术，最大化提升执行效率。<br>
实验证明，Orion能显著加速训练并保持性能平衡，同时运行时和能耗开销极低，是设备端持续学习的实用解决方案。</details></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.26348">RCSP: Risk-Sensitive Conjectural Scenario Planning for Safe Dynamic Robot Navigation</a><details><summary>摘要</summary>本文研究了动态导航中的预测性近距交错承诺问题，即当前安全速度可能使机器人驶入即将被移动障碍物封堵的通道，并提出了风险敏感推测场景规划方法RCSP。<br>
◆提出RCSP规划层，通过评估候选指令与短期障碍物未来轨迹的交互来提前预判风险。<br>
◆维持局部运动推测的轻量级信念，通过采样未来交互并惩罚高风险尾部实现风险敏感决策。<br>
◆结合局部安全检查层执行指令，可作为补充模块集成至现有导航技术栈中提升动态安全性。<br>
在MuJoCo和ROS2实验中RCSP实现了零碰撞并减少近距交错失败，但在严苛基准成功率上略逊于调优算法。<br>
该方法被定位为在动态瓶颈环境下有效补充现有导航系统的预测性风险模块。</details></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.26330">NightSight: Passive Computation for Navigation in Dark Using Events</a><details><summary>摘要</summary>本文针对小型无人机在完全黑暗环境中难以自主导航的挑战，提出了一种结合单目事件相机、编码孔径镜头和红外点投影仪的轻量级感知方案。<br>
◆提出基于结构光与编码光学的隐式几何编码机制，红外图案经编码孔径产生深度依赖的模糊特征以隐式编码场景几何。<br>
◆设计了极简的训练范式，仅用平面墙生成的合成数据训练卷积神经网络解码稠密深度图，即可实现对复杂真实场景的零样本泛化。<br>
◆构建了适用于资源受限平台的高效实时系统，在边缘计算设备上以20赫兹运行，2.5米内深度估计绝对误差仅7.0厘米。<br>
该研究还深入分析了不同编码孔径设计对深度估计性能的影响，展示了结构照明、编码光学与事件感知结合在暗光导航中的巨大潜力。</details></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25646">G-DRAGON: Geospatial Reasoning and Dynamic Planning for Retrieval-Augmented Outdoor Navigation</a><details><summary>摘要</summary>该论文提出了G-DRAGON框架，解决了户外导航中长距离全局规划与最后一步精细探索的挑战。<br>
◆基于轻量级大模型的生成式检索方法，将自然语言指令映射到本地OSM实体以获取准确坐标，有效缓解了云端大模型的幻觉问题。<br>
◆高级规划模块将全局拓扑路线与SLAM系统结合，把地理空间航点投影到机器人可导航坐标系，实现全局到局部的桥接。<br>
◆针对最后一步探索，框架无缝切换至基于边界的探索与开放集语义体素建图，精准定位开放词汇目标。<br>
实验表明该框架性能超越现有基线，并在真实世界无人车上成功完成长达500米的行人搜索任务。</details></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25279">GreenSeg: Ground Segmentation Algorithm for Agricultural Robots in Mediterranean Greenhouses using RGB-D Point Clouds</a><details><summary>摘要</summary>本文针对地中海温室环境通道狭窄、地形异构且塑料覆膜导致深度传感器产生严重光学干扰的问题，提出了基于RGB-D点云的GreenSeg地面分割算法，替代了昂贵的3D激光雷达方案。<br>
◆提出结合鲁棒全局平面拟合与表面曲率滤波的双层验证策略，以适应从混凝土到耕地等复杂的异构地形。<br>
◆引入基于种子点的区域生长约束，确保可行驶平面的空间连续性。<br>
在AGRICOBIOT I平台上四种不同太阳高度角的昼夜场景中进行的实验验证了该算法的有效性。<br>
结果表明，GreenSeg在走廊尽头关键旋转操作中表现优异，平均召回率和mIoU分别最高提升11.58%和19.24%，显著超越基准方法。<br>
这证实了该算法能够在预算受限且对光照敏感的非结构化动态农业环境中实现稳定安全的自主导航。</details></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25025">Micro-Swarm Locomotion Optimization in Dynamic Flow using Multi-Objective Multi-Agent Reinforcement Learning</a><details><summary>摘要</summary>本文提出了一个混合计算流体动力学与多目标多智能体强化学习框架，首次将高保真不可压缩Navier-Stokes求解器与分散式近端策略优化直接耦合，解决了动态生理流体环境下微型集群协调的难题。<br>
◆引入PCGrad梯度冲突解决机制，证明在同时优化上游前进、能量守恒和运动平滑度时，梯度冲突解决是该领域的结构性必要条件，有效避免了效率和平滑度奖励的崩溃。<br>
◆实现了多目标优化的卓越性能，收敛策略在前进奖励、能量效率和运动平滑度上均表现优异，而暴力基线的能量效率始终为负。<br>
◆揭示了三种涌现的物理行为，包括抑制前向流速的集体双层流体动力学节流阵型、利用逆流重定位的周期同步棘轮机制，以及接近目标时的个体化最终趋近策略。<br>
该研究确立了依赖时间的流体与智能体交互可直接纳入多目标强化学习循环，为生物医学导航和微流体控制等领域提供了基于物理的全新范式。</details></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25010">Performance Comparison of Classical and Neural Sampling Algorithms for Robotic Navigation</a><details><summary>摘要</summary>本文系统比较了经典算法RRT*与神经网络采样算法Neural RRT*及Neural Informed RRT*在机器人导航中的性能表现。实验在包含不同密度凸面和凹面障碍物的环境中进行综合评估。<br>
◆揭示了神经引导采样策略能显著提升路径质量，使路径缩短达14%，轨迹平滑度提高55%至75%。<br>
◆验证了Neural Informed RRT*算法在路径长度与轨迹平滑度上取得了最优综合性能。<br>
◆证明了即便计算时间略增，AI引导策略仍能有效提升机器人和无人机导航的可靠性与轨迹效率。</details></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25006">Convex-Neural RRT*: Fast and Reliable Learning-Guided Sampling for High-Quality Robot Path Planning</a><details><summary>摘要</summary>针对基于采样的机器人路径规划算法获取高质量解需大量迭代的问题，本文提出了Convex-Neural RRT*算法。<br>
◆引入神经引导机制预测高质量路径附近的信息丰富航点区域。<br>
◆从预测结果中提取凸候选区域，使规划器在聚焦几何相关区域探索的同时保留全局探索能力。<br>
实验表明，该算法相比神经引导变体和LTA*分别减少30%至75%和88%至98%的计算时间。<br>
同时，其路径长度比传统RRT*平均缩短约5%，整体成功率保持在99%以上，有效平衡了计算效率与求解质量。</details></td></tr>
<tr><td>2026.05.23</td><td><a href="https://arxiv.org/pdf/2605.24449">Vision-Guided Outdoor Flight and Obstacle Evasion via Reinforcement Learning</a><details><summary>摘要</summary>本文提出了一种基于立体视觉和视觉惯性里程计的感觉运动策略，解决了四旋翼在无GNSS和遥测信号环境下的自主导航与避障问题。<br>
◆设计了一种结合预训练自编码器感知头与LSTM规划控制网络的架构，可直接输出供商用无人机执行的速度指令。<br>
◆提出两阶段强化与特权学习训练范式，先利用全局规划器最优轨迹作为监督主干进行初始训练，再在课程环境中微调。<br>
◆通过引入领域随机化和奖励塑形技术，有效缩小了仿真到现实的差距，增强了策略对噪声和域偏移的鲁棒性。<br>
该方法在室外实验中实现了零样本迁移，成功在训练时未见过的障碍物环境和无人机平台上完成自主飞行任务。</details></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.24111">MASt3R-Nav: WayPixel Navigation in Relative 3D Maps</a><details><summary>摘要</summary>本文提出了一种基于像素相对连接性的新型地图表示，解决了传统3D地图需全局一致性以及拓扑图缺乏几何理解限制导航能力的问题。<br>
◆提出像素相对连接性地图表示，兼具几何准确性且无需全局几何一致性。<br>
◆基于3D图像匹配技术，利用图像对相对3D坐标系中的像素对应关系构建图像间连接性与地图。<br>
◆通过逼近和稀疏化图像内像素连接性进行全局路径规划，推导出WayPixel代价图表示。<br>
◆训练以该稠密像素级代价图为条件的控制器预测轨迹展开，证明相对几何代价图比图像及物体级的条件变量更准确。<br>
该导航系统在模拟器四种任务及真实世界演示中均得到验证，展现出强大的导航能力。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21680">Flying Together: Human-Guided Immersive Shared Control for Aerial Robot Teams in Unknown Environments</a><details><summary>摘要</summary>本文提出了一种基于虚拟现实的无人机团队共享控制框架，旨在解决自主多机器人在非结构化环境中难以适应未知条件和捕捉操作员意图的问题，实现实时用户引导探索。<br>
◆提出用户引导的基于运动基元的规划器，在持续融合操作员输入的同时计算连续无碰撞轨迹。<br>
◆结合导纳控制器，使操作员能灵活影响团队行为并引导无人机前往自主规划器易忽略的关注区域。<br>
◆构建支持物理与仿真无人机混合现实操作的双边VR界面，操作员可通过迁移点引导团队并获取即时视觉反馈。<br>
实验结果表明，该沉浸式人在回路系统有效改善了避障性能，保持了智能体间距，并显著降低了操作员负担。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.20837">ArchSIBench: Benchmarking the Architectural Spatial Intelligence of Vision-Language Models</a><details><summary>摘要</summary>本文提出了ArchSIBench基准，旨在填补现有视觉语言模型在高级建筑空间认知评估上的空白。<br>
◆创新性地融合建筑学、认知科学与心理学视角，构建了涵盖感知、推理、导航、变换和构型五个核心维度及十七个细粒度子任务的系统评估框架。<br>
◆通过建筑背景专家的精细手工标注，构建了包含三千个问答对的高质量专业数据集，确保了评估的权威性与准确性。<br>
◆基于该基准对多款模型进行全面评测，首次系统揭示了模型与人类在建筑空间智能上的差异，以及模型在不同能力维度上的显著波动。<br>
评测发现，最先进模型虽能接近未受专业训练的人类水平，但在空间变换和构型推理上与受过专业训练的建筑师仍存在明显差距。<br>
该研究为衡量和提升视觉语言模型的建筑空间智能提供了重要的系统资源与方向。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.20801">Q-SpiRL: Quantum Spiking Reinforcement Learning for Adaptive Robot Navigation</a><details><summary>摘要</summary>本文针对动态环境中自适应机器人导航的可靠性与轨迹效率问题，提出了Q-SpiRL量子脉冲强化学习框架。<br>
◆创新性地提出了量子增强脉冲神经网络作为核心架构，将脉冲驱动的时序处理与变分量子特征变换有效结合。<br>
◆构建了包含表格Q学习、经典MLP、经典SNN、量子MLP和QSNN五种智能体的统一训练与评估管线，并在多尺寸及动静障碍物混合的网格世界中进行了系统对比。<br>
◆实验表明QSNN在任务完成率、轨迹效率和运动平滑度间取得了最优的整体权衡，在最具挑战性的环境中成功率达99%且维持了高路径效率。<br>
◆在IBM真实量子硬件上的成功执行，验证了该混合策略在真实量子设备条件下实际部署的可行性。</details></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.20484">Enhancing Graph-Based SLAM in GNSS-Denied environments by leveraging leg odometry</a><details><summary>摘要</summary>本文针对足式机器人在GNSS拒止环境中因几何稀疏或重复场景导致激光雷达产生高程漂移的问题，提出了一种增强图优化SLAM的新架构。该方法通过融合本体感知的腿部里程计，有效弥补了外部感知传感器的垂直漂移缺陷。实验表明，在超过一公里的户外测试中，该方法将高程漂移从30多米降至30厘米以内，并使基线方法完全失效的场景成功收敛。<br>
◆在LIO-SAM框架中引入由腿部里程计驱动的并行运动学通道。<br>
◆通过带有选择性噪声模型的恒等相对位姿约束，将运动学通道与主激光雷达惯性通道耦合。<br>
◆挖掘用于步态控制的本体感知数据，为SLAM提供轻量且有效的垂直锚点。</details></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19990">Minimalist Visual Inertial Odometry</a><details><summary>摘要</summary>本文提出一种极简的平面视觉惯性里程计方法，证明仅用四个视觉测量值与IMU即可实现差速机器人的鲁棒运动估计，大幅降低了传统VIO处理高像素图像的资源消耗。<br>
◆创新性地使用四个朝下的光电二极管透过光学盖伯掩膜感知环境，产生直接编码速度的信号以替代传统相机。<br>
◆提出在物理仿真器中联合优化盖伯掩膜参数与时序卷积网络，使模型仅凭四个测量值即可解码出线速度。<br>
通过将解码的线速度与IMU的角速度结合即可生成连续轨迹。经室内外多地形测试，该系统无需真实数据微调即可准确跟踪真值，验证了极简感知实现高效里程计的可行性。</details></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19435">KappaPlace: Learning Hyperspherical Uncertainty for Visual Place Recognition via Prototype-Anchored Supervision</a> · <a href="https://github.com/mayayank95/UncertaintyAwareVPR">代码</a><details><summary>摘要</summary>针对现有视觉位置识别方法缺乏校准的不确定性估计这一问题，本文提出了KappaPlace框架以学习不确定性感知的表征。<br>
◆提出原型锚定监督策略，利用潜在类别代表作为概率优化目标的锚点。<br>
◆将图像描述子建模为von Mises-Fisher变量，通过轻量级模块预测浓度参数作为偶然不确定性的直接代理。<br>
◆推导出新颖的匹配级公式，突破了现有方法仅限查询视角的局限，能够量化特定查询与参考图对的匹配可靠性。<br>
该方法提供联合训练与后训练扩展两种模式，在五个基准上将期望校准误差降低高达百分之五十，同时保持或提升检索召回率。<br>
实验证明该框架为位置识别流程提供了鲁棒且校准良好的信号，保障了安全关键应用中的可靠决策。</details></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2605.18407">Qumus: Realization of An Embodied AI Quantum Material Experimentalist</a><details><summary>摘要</summary>本文介绍了首个AI量子材料实验学家Qumus，它是一个物理具身于机器人微型实验室的智能多模态多智能体系统，专用于原子级薄二维材料的创建与纳米加工。<br>
◆实现了从假设生成、方案规划到多步实验执行、结果分析与报告的全科学周期自主导航。<br>
◆首次达成了AI创造石墨烯，以及通过范德华堆叠制造原子层级场效应晶体管等复杂纳米器件的突破。<br>
◆具备自主纠错和闭环实验的卓越能力，有效整合了高层推理、多模态信息处理与实时物理执行。<br>
该成果为直接从量子世界学习的自我改进型具身AI系统建立了通用化框架，为加速量子材料与电子学等领域的发现开辟了新途径。</details></td></tr>
<tr><td>2026.05.16</td><td><a href="https://arxiv.org/pdf/2605.16979">NORM-Nav: Zero-Shot Mobile Robot Navigation with Natural Language Behavioral Constraints</a> · <a href="https://ei-nav.github.io/NORM-Nav">代码</a><details><summary>摘要</summary>本文提出NORM-Nav框架，解决了传统基于代价图的导航仅关注几何可行性而忽视社会行为规范的问题，实现了零样本自然语言行为约束的移动机器人导航。<br>
◆利用大语言模型解析自然语言指令生成结构化约束，并借助实时视觉与激光雷达感知完成约束落地。<br>
◆将行为约束编码为包含几何、语义、方向及速度线索的多层代价图，且与标准网格规划器直接兼容。<br>
仿真与真实世界实验证明，该框架有效提高了任务成功率。<br>
其生成的轨迹也显著比代表性基线方法更接近人类参考行为。</details></td></tr>
<tr><td>2026.05.13</td><td><a href="https://arxiv.org/pdf/2605.13741">LEXI-SG: Monocular 3D Scene Graph Mapping with Room-Guided Feed-Forward Reconstruction</a> · <a href="https://ori-drs.github.io/lexisg-web/">代码</a><details><summary>摘要</summary>近年来，场景图成为机器人导航的标准层次化表示，但多数方法依赖深度传感器。<br>
◆首次提出仅用单目RGB实现开放词汇密集3D场景图映射的系统LEXI‑SG。<br>
◆利用基础模型的语义先验将场景划分为房间，并在房间完整观测后进行前馈重建，避免滑动窗口尺度不一致。<br>
◆构建房间级因子图实现全局对齐，保持局部地图一致性和语义层次结构。<br>
◆在每个房间内支持开放词汇对象分割与跟踪，实现细粒度物体理解。<br>
实验在Habitat‑Matterport 3D和自采办公场景上验证，显示轨迹估计和密集重建精度提升，开放词汇分割性能具有竞争力。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
