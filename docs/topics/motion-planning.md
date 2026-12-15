# Motion Planning

[← 全部分组](../archive.md) · 共 **313** 篇

[2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06) · [2026-05](#m-2026-05)

<h2 id="m-2026-08">2026-08 · 54 篇</h2>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16853">FlexWorm: Primitive-augmented Hybrid Contact-motion Planning for Suction-based Multi-segment Deformable Robots</a><details><summary>摘要</summary>本文针对多段吸附式软机器人在复杂环境中依赖人工设计步态的问题，提出了FlexWorm规划框架，实现了在三维复杂曲面上的自主导航。该框架将离散的吸附切换与连续的形变规划统一建模，在几何、碰撞和准静态可行性约束下生成可行运动序列，且与具体驱动方式解耦。<br>
◆ 提出块式逆运动学混合搜索（IKHS），采用最佳优先搜索遍历吸附转移序列，仅在诱导出的自由块上求解逆运动学，显著降低搜索空间。<br>
◆ 在IKHS基础上提出原始动作增强的混合搜索（PaHS），利用学习的观测-原始动作嵌入快速检索经过验证的短运动片段作为局部候选，检索失败时回退至IKHS。<br>
◆ 在仿真多种地形中，规划成功率、转移质量和效率均优于对照基线，PaHS在保持成功率的同时大幅缩短规划时间。<br>
◆ 在气动多段软机器人上完成重复硬件实验，验证了在驱动与吸附不确定性下的可执行性和在线恢复能力。</details></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16741">Semantic- and Density-Aware Planning for Accessibility-Preserving Multi-Object Placement</a><details><summary>摘要</summary>本文针对家庭服务机器人在线多物体上架场景，指出已有方法难以同时兼顾语义组织、空间密集利用与机械臂可达性。论文提出语义-密度放置规划方法SDPP，融合语义相似度与空间邻近性对候选位姿排序，并利用可达性地图过滤不可达位姿。<br>
◆ 提出语义-密度评分机制，在未知未来物体的在线条件下联合优化语义一致性与货架高密度占用。<br>
◆ 设计可达性地图AM，运动规划前过滤不可达候选，并对降低剩余工作空间的放置施加惩罚以保留后续操作空间。<br>
◆ 仿真结果显示SDPP在语义放置质量上显著超越现有基线，并取得最高平均货架密度，同时AM大幅缩短可行位姿搜索时间；家庭货架实物实验验证了整套流程的实际可部署性。</details></td></tr>
<tr><td>2026.08.17</td><td><a href="https://arxiv.org/pdf/2608.16326">KC-BFPRL: Knowledge-Guided Multi-UAV Collaboration for Grassland Restoration via Bilevel Formerpointer-Based Reinforcement Learning</a><details><summary>摘要</summary>本文针对大规模草地生态修复中多无人机协同的恢复区域最大化问题RAMP，提出了知识引导的双层FormerPointer强化学习框架KC-BFPRL。框架采用层次化分解策略，将复杂组合优化问题拆解为全局任务分配与局部修复规划，后者又细分为上层轨迹规划和下层修复区域分配，从而逐级降低求解难度。<br>
◆ 基于Transformer编码器融合静态环境特征与动态无人机状态，实现异构信息的统一表征。<br>
◆ 采用Pointer Network解码器结合鲁棒的Actor-Critic训练框架，提升序列决策能力与策略稳定性。<br>
◆ 嵌入生态优先级规则与启发式逻辑作为结构化热启动，有效解决强化学习冷启动问题并严格保证约束满足。<br>
实验结果表明，KC-BFPRL在最具挑战性的U8-R160场景下达到0.00%的最优性差距，运行速度比MAPDP快近三倍，充分验证了其在鲁棒性、可扩展性和实时性方面的优势。</details></td></tr>
<tr><td>2026.08.16</td><td><a href="https://arxiv.org/pdf/2608.15968">Tabletop Pen Manipulation With a Vision-Guided 4-DoF Arm</a><details><summary>摘要</summary>本文针对低成本四自由度机械臂（缺少腕部旋转关节）在任意姿态物体抓取中理论欠驱动的问题，提出了一种视觉感知与运动规划融合的解决方案。系统利用固定俯视相机采集桌面图像，由YOLO11n-OBB定向检测器识别书写工具的类别、位置和朝向，再结合相机内参和ArUco参考位姿将像素坐标转换为机器人坐标系下的位姿，同时通过颜色分类器完成颜色判定。核心策略是根据目标朝向选择动作：接近机械臂默认接近方向的目标直接抓取，角度偏差较大的目标则通过多次&quot;矫正扫掠&quot;逐步调整姿态直到可抓取。在七种书写工具上完成的326次运动实验中，196次为直接抓取、130次为矫正扫掠，最大可修正90度姿态偏差，证明通过任务感知的巧妙工程设计可有效补偿缺失的腕部旋转自由度。<br>
◆ 融合YOLO11n-OBB定向目标检测与ArUco位姿标定，实现低成本视觉到机器人坐标的精确映射<br>
◆ 提出基于朝向分级的混合运动策略，将直接抓取与迭代矫正扫掠相结合<br>
◆ 验证在4-DoF欠驱动平台上可完成传统需5-DoF的桌面分拣任务，兼具经济性与实用性...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.15</td><td><a href="https://arxiv.org/pdf/2608.15440">Accelerating Mixed Discrete-Continuous Motion Planning via Neural Graphs of Convex Sets</a> · <a href="https://neural-gcs.github.io/">代码</a><details><summary>摘要</summary>该论文针对运动规划中离散决策与连续轨迹耦合所带来的计算瓶颈,提出一种基于学习的加速方法,将传统GCS(Graphs of Convex Sets)框架中耗时的凸松弛步骤替换为神经网络预测,大幅提升在线重规划的效率。<br>
◆ 采用图注意力网络(GAT)进行单次前向传播,预测图中高概率候选路径,取代标准GCS中昂贵的凸松弛过程<br>
◆ 设计轻量级排序网络按估计轨迹代价对候选排序,结合顺序评估与早停机制高效恢复近优运动规划解<br>
◆ 在3D四旋翼避障、7自由度机械臂运动规划及平面接触推物等多样化机器人任务中验证方法通用性<br>
◆ 相比标准GCS实现最高达两个数量级的加速,同时保持100%成功率,仅以解的少量次优性为代价...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.14531">Spatiotemporal Tube-Based Safety-Certificate for Autonomous Navigation of Articulated Vehicles</a><details><summary>摘要</summary>本文针对铰接式车辆（如牵引半挂车、卡车拖车、自动导引车及公路列车等）在狭窄路径下自主导航的难题，提出了一种基于时空管的安全证书规划方法。该方法通过利用铰接链节间的运动学特性与摆动约束，为牵引车规划出一条经过认证的路径，确保被牵引的挂车系列始终保持在道路走廊范围内。核心思想是结合可允许的修正量对时空管进行修正，从而为整车在给定路线上提供路线安全证书。该规划方法在复杂路径下的卡车-拖车导航仿真中得到了验证。<br>
◆ 提出时空管（spatiotemporal tube）规划框架，将铰接车辆的链节运动学与摆动约束统一纳入路径安全约束中。<br>
◆ 通过可允许修正量对时空管进行修正，使得仅需规划牵引车的轨迹即可保证整个挂车链节位于安全走廊内。<br>
◆ 为铰接式车辆自主导航提供了一种可认证的安全证书方法，能够在复杂狭窄路径下保证规划路径的安全性。</details></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.14466">Expected Free Energy-based Informative Path Planning for Robotic Mars Exploration</a><details><summary>摘要</summary>本文针对火星探索等未知环境下机器人自主探测任务,提出基于期望自由能(Expected Free Energy, EFE)的统一信息路径规划方法。该方法将主动推断中的EFE作为动作选择准则,首次将信息获取与目标搜寻两类目标融合于同一优化框架中,弥补了传统信息论方法仅优化单一目标的不足。机器人通过高斯过程建立对信息场的信念,并在严格路径长度预算约束下规划连续轨迹,通过最小化期望自由能实现高效探测。<br>
◆ 提出以期望自由能为统一目标的信息路径规划准则,首次将信息建图精度与高价值区域定位融合为单一优化目标,克服了传统方法只能兼顾单一目标的局限。<br>
◆ 构建基于高斯过程的信息场信念表示,并在硬性路径长度约束下进行连续轨迹规划,显式建模并平衡测量代价与行进代价。<br>
◆ 在多组仿真实验中验证,该方法在相同预算设置下同时获得更准确的后验信息地图和更高的高价值区域定位准确率,优于多种信息论基线方法。<br>
◆ 该统一且易调参的原则性策略降低了实际部署时的参数整定难度,有利于资源受限环境下自主机器人的工程化应用。</details></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.14448">Control-Informed Constraint Adaptation in Minimum-Time Trajectory Planning for Autonomous Racing</a><details><summary>摘要</summary>这篇论文针对自动驾驶赛车在极限动态下轨迹规划保守、控制误差被忽视导致性能损失的问题，提出了一种控制信息驱动的在线轨迹规划框架，通过运行时测量系统性的跟踪偏差，动态调整空间赛道约束并迭代扩展自由空间规划区域，使规划器在保持时间最优的同时补偿累积执行误差。<br>
◆ 控制误差反馈机制：将控制层产生的系统性跟踪偏差实时反馈至规划层，打破传统模块化架构中规划与控制之间的信息壁垒。<br>
◆ 约束动态自适应：根据实测跟踪误差动态调整空间赛道约束，迭代扩大可用规划区域，让规划器主动&quot;学习&quot;自身执行偏差。<br>
◆ 时间最优保持：在补偿误差的同时维持时间最优性，既保证安全性又挖掘极限性能。<br>
该方法在高保真闭环仿真中得到验证，在不增加计算负担（中位运行时间25毫秒）的前提下，单圈时间减少1.8秒，证明了该方法能系统性地释放模块化架构此前无法触及的性能。</details></td></tr>
<tr><td>2026.08.14</td><td><a href="https://arxiv.org/pdf/2608.14082">PILOT: Privileged Imitation Learning for End-to-End Motion Planning of Autonomous UAVs under Partial Observability</a><details><summary>摘要</summary>PILOT提出了一种面向部分可观测环境下基于视觉的无人机端到端运动规划框架，通过特权模仿学习将计算密集的最优控制专家策略蒸馏到学生策略中。该方法在仿真中对四旋翼和固定翼飞机均实现了与特权专家相当的性能，并减少了超过80%的计算开销，同时在室内外实现了零样本部署，验证了跨域泛化能力。<br>
◆ 提出特权模仿学习框架，通过双目标损失函数将最优控制专家策略蒸馏为学生策略，兼顾规划性能与安全动态约束正则化。<br>
◆ 设计基于时序卷积网络(TCN)的时空感知融合模块，从历史深度图像和里程计中推理任务相关隐式上下文，无需维护持久地图即可缓解部分可观测性问题。<br>
◆ 引入轨迹参数化层，将网络输出映射为结构化轨迹，训练中显式施加连续性、动态一致性及障碍软惩罚，鼓励对未见观测的约束满足。</details></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.12877">ReflectFact: Self-Reflective Agents for Improving Comprehension and Reasoning in Multi-Hop Fact Verification</a><details><summary>摘要</summary>该论文针对多跳事实验证中多智能体方法的两大缺陷——智能体缺乏全局目标感知导致推理偏离,以及参数化知识与外部证据冲突影响判断,提出了名为ReflectFact的自反思智能体框架。<br>
◆ 显式推理路径规划:通过解析隐含实体、将声明拆解为子问题并整合已验证事实,构建基于证据的推理路径,避免推理方向偏离。<br>
◆ 证据漂移验证:当智能体回答仅复述其参数化先验时,要求其引用支持证据重新作答,从而校准证据偏离,确保理解的证据基础性。<br>
◆ 推理反思验证:从全局任务视角对每一步推理进行复审,发现不一致时重新生成步骤,以纠正位置偏差和替换偏差等推理缺陷。<br>
最终聚合经校验的推理链得出可靠结论,在HOVER和EX-FEVER数据集上分别超越最强基线3.32%和2.78%,达到当前最优性能,有效弥补了现有方法在理解与推理上的不足。</details></td></tr>
<tr><td>2026.08.13</td><td><a href="https://arxiv.org/pdf/2608.10383">Real-World Cooperative Bimanual Dexterous Grasp of Large Objects from Single-View Observations</a><details><summary>摘要</summary>本文针对大型物体双臂灵巧协作抓取这一难题,提出了一套完整的真实世界抓取框架。现有研究多聚焦于顺序操作而非协作抓取,且受限于仿真环境,主要瓶颈在于难以获取完整三维模型并生成物理可行的抓取动作。该工作通过构建包含关节角、视觉观测与力信号的多模态数据集,训练了基于DDPM的抓取生成模块,能够从分割点云直接预测关节级抓取配置。框架整合了运动规划与在线抓取细化策略,仅依赖单视角输入即可合成可执行的双臂抓取,显著降低了对完整三维模型的依赖。在双臂机器人平台上的实验表明,该方法对未见过的不同几何与位姿物体均具有较高的成功抓取率。<br>
◆ 首次在真实世界中实现面向大型物体的双臂协作灵巧抓取,突破了现有研究多停留在仿真或顺序操作层面的局限。<br>
◆ 提出基于DDPM的抓取生成模块,直接从分割点云预测关节级抓取配置,无需完整三维模型,仅凭单视角观测即可工作。<br>
◆ 设计了融合运动规划与在线抓取细化的执行策略,通过力信号反馈保证抓取的物理稳定性与可执行性。</details></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2608.12198">Learning-Based Behavior Planning for Automated Driving: Real-World Integration and Deployment</a><details><summary>摘要</summary>本论文针对自动驾驶中学习型运动规划方法缺乏可解释性和难以保证安全性的问题，提出了一种混合规划架构，将机器学习的数据驱动优势与经典方法的可验证性和确定性相结合。核心思路是用深度神经网络理解复杂交通场景并提出驾驶行为建议，再由基于优化的监督层对建议进行验证，并强制施加可行驶性与安全约束。文章在真实城市数据上进行了开环研究评估驾驶行为，讨论了实现稳定闭环运行的系统集成要点，并报告了在研究车辆karl上的实车部署结果。<br>
◆ 提出混合规划架构，将学习型行为建议与基于优化的安全监督相结合，兼顾性能与可验证性<br>
◆ 设计深度神经网络用于复杂交通场景理解与驾驶行为提议<br>
◆ 构建基于优化的监督层，显式强制可行驶性和安全约束，提升安全性与可解释性<br>
◆ 完成从开环评估到闭环系统集成再到真实道路部署的完整验证链条...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.11175">Risk-Aware Kinodynamic Motion Planning Under Uncertainty For Safe Navigation on Planetary Environments</a><details><summary>摘要</summary>本文针对行星环境中自主机器人在未知地形力学和感知不确定性下的安全运动规划问题，提出了一种风险感知的运动学动力学运动规划方法。该方法分两步进行：首先采用基于采样的AO-RRT规划器生成动力学可行且风险感知的渐进最优轨迹，然后以此为初解，通过序列凸规划（SCP）将其进一步优化为非线性优化问题。<br>
◆ 采用条件风险价值（CVaR）作为风险量化指标，使规划器能够显式地考虑最坏情况下的尾部风险，而不仅依赖期望代价。<br>
◆ 提出AO-RRT与SCP相结合的两阶段框架，将采样规划的速度与凸优化的局部精炼能力统一在同一流程中，保证了动力学可行性、风险感知与渐进最优性。<br>
◆ 将该方法部署于真实硬件平台上，在行星地形仿真与实验中均验证了轨迹风险降低超过97%，证明了方法的实用性与鲁棒性。</details></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.10990">On the Sequential topological complexity of directed (parametrized) motion planning algorithms</a><details><summary>摘要</summary>本文针对运动规划问题中需要系统依次穿越多个预设中间状态、且动力学受方向性约束并依赖外部参数的情形，引入了有向(参数化)拓扑复杂度的序列类比(sequential analogue)。作者系统地建立了该新不变量的基础理论框架，推导出若干基本性质，并在多类典型空间上完成了具体计算。<br>
◆首次提出&quot;有向参数化拓扑复杂度的序列类比&quot;这一新概念，将经典拓扑复杂度从单步规划推广到多步顺序规划，并融合有向动力学与参数依赖性。<br>
◆证明了该不变量对底空间上的有向结构敏感——同一拓扑空间赋予不同的有向结构时，可获得不同的复杂度数值，从而突破了传统拓扑复杂度仅依赖底空间拓扑的局限。<br>
◆为研究受约束、序列化的机器人运动规划问题提供了新的代数拓扑工具，兼具理论深度与可计算性。</details></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.10220">Whole-Body Planning for Humanoids Navigating Confined Spaces via Self-Collision Avoidance References</a><details><summary>摘要</summary>该论文针对仿人机器人在高度受限环境中的运动规划问题，提出了一套三阶段全身规划框架。研究核心是将运动学路径规划直接建立在可达刚性体体积空间上，而非传统的粒子抽象样条方法，从而有效避免陷入局部最优。<br>
◆ 提出基于可达性约束的可微碰撞避免规划框架，直接在刚性体可达体积空间进行运动学路径搜索，生成体积感知引导轨迹。<br>
◆ 设计三阶段级联规划流程，将运动学引导作为高质量参考输入到全阶轨迹优化器，解决长视野下复杂自碰撞约束的优化难题。<br>
◆ 采用残差强化学习策略在线跟踪参考规划，在物理仿真域随机化下实现鲁棒执行。<br>
◆ 在Unitree G1平台上完成三组超NIST应急响应标准的密闭空间测试任务，约束比Cr小于1.5，实现12至18秒含复杂手脚接触的可行轨迹生成，标准基线方法均告失败。</details></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.10107">4D-WAM: 4D Consistent World Modeling for Autonomous Driving</a><details><summary>摘要</summary>该论文针对自动驾驶世界-动作模型（WAM）仅基于2D视频训练、缺乏4D场景理解从而导致预测与规划不一致的问题，提出了4D-WAM框架。其核心思路是在训练阶段引入几何基础模型，对WAM预测的未来帧进行4D感知响应，并据此定义4D一致性损失，从而在不增加推理成本的前提下引导模型学习物理一致的4D场景表示。<br>
◆创新点一：提出基于几何基础模型的训练时4D一致性监督机制，使模型能够理解、表示并预测4D一致的驾驶场景演化。<br>
◆创新点二：发现WAM中的&quot;早期决策&quot;现象，揭示驾驶决策主要在早期高噪声阶段形成。<br>
◆创新点三：提出面向决策的时间步采样策略，将4D监督集中作用于决策形成的关键阶段，进一步提升轨迹规划性能。<br>
大量实验表明，4D-WAM能够有效建模4D一致的场景演化，并在NAVSIM-v1和NAVSIM-v2基准上取得了当前最优性能。</details></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09876">Energy-Structured Latent World Models with Neural Time Fields for Physically Constistent Open-World Motion Planning</a><details><summary>摘要</summary>本文针对具身AI中物理一致的运动规划难题，提出能量结构化潜在世界模型（ELWM），通过将能量与动量显式嵌入潜在状态，结合耗散与控制端口保证严格因果转换，使模型能够从多模态RGB-D与惯性交互数据中学习可复用的物理知识，从而实现物理一致的未来预测。<br>
◆ 提出Energy-Structured Latent World Model (ELWM)，将能量与动量显式编码进潜在状态，通过耗散与控制端口约束状态转移，从根本上解决现有潜在模型物理隐式吸收、无法形成可复用知识的问题。<br>
◆ 构建Physics-Conditioned Neural Time Fields (PC-NTF)，将ELWM通过Eikonal方程融入到达时间场，生成物理信息驱动的导航策略，桥接预测式世界模型与安全可行的运动规划。<br>
◆ 在保留场景的实验中全面优于基线方法：0.8秒运动预测NRMSE由0.36降至0.29，导航成功率从81.3%提升至89.7%，SPL从0.64提升至0.73，物理碰撞率从12.1%降至5.8%，Eikonal残差从0.083降至0.031。</details></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09860">Entanglement-Free Trajectory Planning for Tethered Mobile Robots with a Slack Tether</a><details><summary>摘要</summary>本文针对带有松弛缆绳的系缆移动机器人，提出了一种能够在运动规划全过程中考虑缆绳缠绕状态的规划算法，能够在含静态障碍物的环境中计算出动态可行且避免缠绕的轨迹。该方法的核心思路是将缠绕避免约束整合到规划管线的每一个阶段，而非仅在轨迹优化阶段进行处理。算法采用三步式管线：首先构建系缆机器人无缠绕构型空间的拓扑模型，然后基于该模型生成满足无缠绕约束的候选路径，最后通过求解同伦约束的轨迹生成问题得到动态可行的最终轨迹。<br>
◆ 构建了系缆机器人无缠绕构型空间的拓扑模型，为路径搜索提供几何基础。<br>
◆ 基于拓扑模型生成满足无缠绕约束的候选路径集合，确保路径层面的安全性。<br>
◆ 通过同伦约束的轨迹生成，将拓扑层面的缠绕避免与动态可行性相结合。<br>
仿真结果表明，该方法能够有效避免缠绕约束的违反，生成更安全可靠的运动轨迹。</details></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09591">FactorDrive: Adaptive Multi-Step Reasoning Driven by Planning-Critical Factors for End-to-End Autonomous Driving</a><details><summary>摘要</summary>该论文针对端到端自动驾驶中视觉语言模型空间物理证据融合不足、推理适应性粗糙以及推理路径优化未充分探索等问题，提出FactorDrive框架，以规划关键因子(PCFs)驱动自适应多步推理。<br>
◆构建PCF-CoT思维链数据集，将规划推理锚定于轨迹相关的空间物理证据，并围绕场景特定PCFs组织推理过程，使推理路径的组成与深度能够适配不同规划需求。<br>
◆设计质量搜索引导的分组相对策略优化方法(QS-GRPO)，将蒙特卡洛树搜索与轨迹级规划奖励结合，自动发现并优化具有更高规划质量的推理路径。<br>
◆在nuScenes开放环和NAVSIM闭环导向基准上均取得最先进的规划性能。</details></td></tr>
<tr><td>2026.08.09</td><td><a href="https://arxiv.org/pdf/2608.08814">360CityArena: A Realistic Virtual Urban Navigation Benchmark for Embodied Agents</a><details><summary>摘要</summary>360CityArena是一个基于360度视频构建的高真实感城市导航基准，用于评估具身智能体在城市环境中的探索与推理能力。针对现有户外基准在真实感和场景复杂度方面的不足，该工作以日本东京秋叶原地区为蓝本，利用602段360度视频重建了覆盖85条街道的城市场景，并精心设计了175个人工编写的任务。<br>
◆基于真实360度视频重建高保真城市环境，覆盖东京秋叶原85条街道<br>
◆构建175个人工编写任务，涵盖环境理解、路径推理和空间推理三大类别<br>
◆任务系统性地覆盖定位、地标搜索、路径规划等城市探索核心能力<br>
实验结果显示，即便是当前最强的Gemini 2.5 Flash模型，在该基准上的表现也远低于人类水平（17.1%对比77.3%），揭示了城市尺度具身导航与空间推理仍存在重大挑战。</details></td></tr>
<tr><td>2026.08.09</td><td><a href="https://arxiv.org/pdf/2608.08773">PEEL: Parallel Extraction for Long-Horizon Disassembly Planning via Scale-Invariant Sampling</a><details><summary>摘要</summary>PEEL提出了一种用于长视野多部件物体拆卸的并行规划算法，旨在解决狭窄通道下无碰撞拆卸序列的计算难题。算法采用尺度不变采样方案，通过burn-in阶段估计物体尺度，并利用方向采样器高效完成单物体运动规划。<br>
◆创新点一：尺度不变采样机制，结合burn-in阶段尺度估计与方向采样器，显著提升狭窄通道下的规划效率。<br>
◆创新点二：多臂赌博机RRT（MAB-RRT）规划器，根据奖励信号自适应切换不同采样器，增强了算法的鲁棒性。<br>
◆创新点三：并行运行批量规划器以构建有序拆卸图，明确部件移除顺序，支持长视野拆卸任务。实验表明，MAB-RRT在76个装配体上实现100%单部件拆卸成功率，并在Fetch机械臂上成功解决4个包含10至17个部件的复杂长视野拆卸问题。</details></td></tr>
<tr><td>2026.08.08</td><td><a href="https://arxiv.org/pdf/2608.08175">AOC-CBS: Anytime-Optimal Continuous-time Conflict-Based Search for Generalised Multi-Agent Path Finding</a><details><summary>摘要</summary>本文针对多智能体路径规划（MAPF）传统假设的局限，提出了一种广义MAPF问题表述，取消了离散时间、同质智能体、单一目标以及到达目标后必须停留等限制，能够处理异构车队、非几何冲突、任务序列及完成后继续移动等复杂情形。<br>
◆ 提出AOC-CBS算法，一种针对广义MAPF的精确且完备的求解器，具备任意时刻最优性保证，在运行过程中持续输出已知最优性间隙上界的可行解。<br>
◆ 引入新的修复函数——Tier-Prioritized Safe Interval Path Planning（分层优先安全区间路径规划），可与多种修复函数组合使用。<br>
◆ 支持多核并行计算，扩展了问题求解规模。<br>
实验表明，AOC-CBS在求解最优解时与精确求解器OC-CBS表现相当，而在允许有界最优性间隙时，可将可求解规模从数十个智能体扩展到数百个，并在混合非凸智能体沿光滑动力学可行轨迹运动的场景中得到了验证。</details></td></tr>
<tr><td>2026.08.08</td><td><a href="https://arxiv.org/pdf/2608.08070">SurgWMBench: A Vision-Based Benchmark for World-Modeling Surgical Instrument Motion Planning</a><details><summary>摘要</summary>这篇论文指出现有手术视频理解方法侧重于阶段识别，而运动预测方法缺乏对视觉状态演化的联合建模，手术世界模型评估又过度依赖FVD等生成质量指标，与实际运动规划需求严重脱节。为此，作者提出SurgWMBench基准，基于术中图像序列和历史器械轨迹，评估近期器械运动预测的几何准确性、时间连贯性及在连续展开或输入扰动下的稳定性。<br>
◆ 构建了首个面向手术世界模型运动规划能力的视觉基准，填补了该领域缺乏公开数据集和标准化评估协议的结构性空白。<br>
◆ 强调运动几何精度与时间一致性评估，直接衡量预测轨迹是否可执行，而非仅关注视觉生成质量。<br>
◆ 引入稳定性评估维度，测试模型在持续展开和输入扰动下的鲁棒性，提升下游规划任务的实用性。<br>
该工作为手术世界模型从视觉生成向可行动规划的发展提供了关键评测基础设施。</details></td></tr>
<tr><td>2026.08.07</td><td><a href="https://arxiv.org/pdf/2608.07797">Drone-Assisted UAV-UGV Collaboration for Autonomous Navigation in Snow-Covered Terrain</a><details><summary>摘要</summary>本文提出了一种面向高海拔积雪地形的无人机-无人车协同导航框架,针对传统方法因能见度低和地面不稳定而失效的问题。系统采用无人机在空中进行道路分割与定位,引导地面无人车安全行驶。<br>
◆ 设计了一种定制化的轻量U-Net网络,在满足实时计算约束的同时,通过新型合成积雪数据增强策略,将道路分割精度提升至96.5%。<br>
◆ 部署扩展卡尔曼滤波器融合机载GPS与IMU数据,将无人机定位最大误差控制在±0.5米以内。<br>
◆ 基于YOLOv5目标检测与无人机RGB-D相机深度数据构建视觉跟踪管道,实现对无人车位置的精准估计。<br>
◆ 提出结合分割结果的动态路径规划算法,可针对积雪漂移实时调整路线,使无人车在能见度受阻的测试环境中以最小偏差完成导航任务,验证了空地协同方案在极端环境下的有效性与鲁棒性。</details></td></tr>
<tr><td>2026.08.07</td><td><a href="https://arxiv.org/pdf/2608.07707">Hölder Signed Distance: A Differentiable, Signed, Parallelizable Metric for Robotics</a><details><summary>摘要</summary>本文针对机器人运动规划与控制中凸多面体间的距离计算问题，提出了一种新型可微符号距离度量Hölder signed distance。现有欧几里得符号距离函数(SDF)并非处处可微，而其他可微替代方案往往牺牲可微性、符号信息或计算效率。该方法的核心思想是首先提出Hölder意义下的可微最小和最大算子，然后用它们替换经典SDF公式中的min-max运算，从而获得全程可微且保持符号信息的距离函数。<br>
◆ 提出Hölder最小算子和Hölder最大算子，作为传统min-max算子的可微替代，使距离计算在所有点处均可微。<br>
◆ 基于上述算子构造凸多面体间的Hölder符号距离，保持符号信息的同时实现全空间可微。<br>
◆ 采用闭式计算而非迭代算法，避免了收敛性问题，并天然适合GPU并行化，大幅提升计算效率。<br>
◆ 通过运行时对比和机械臂控制实验验证了该方法在实时优化中的实用性和优越性能。</details></td></tr>
<tr><td>2026.08.07</td><td><a href="https://arxiv.org/pdf/2608.07075">Detection and Ranging of Transient Extrinsic Contacts Based on 6D Dynamic Tactile Sensing</a> · <a href="https://humitlab.github.io/TECDAR/">代码</a><details><summary>摘要</summary>本文针对机器人在精细操作中难以感知抓取物体与环境之间瞬时微小碰撞的问题，提出了TECDAR（瞬态外部接触检测与测距）方法。<br>
◆ 创新地采用尺寸仅2.5×3 mm的6D IMU作为动态触觉传感器核心，以7 kHz采样率捕获亚毫秒级指尖形变，数据流仅84 KB/s，兼顾高带宽与紧凑数据量。<br>
◆ 提出了融合触觉数据与机器人位姿的扩展卡尔曼滤波（EKF）算法，可在180 ms内达到毫米级的外部接触定位精度。<br>
◆ 实验结果表明，在线接触和点接触任务中平均定位精度约7 mm，并支持毫秒级轨迹修正以及纯触觉环境探索与建图。<br>
该方法有望在精密装配、手术辅助以及触觉主导的自主探索等场景中发挥重要作用。</details></td></tr>
<tr><td>2026.08.07</td><td><a href="https://arxiv.org/pdf/2608.07005">Real-time Whole-Body Motion Planning for Mobile Manipulators Carrying Arbitrarily Shaped Payloads via Kinematically-Coupled SVSDF</a><details><summary>摘要</summary>本文针对移动操作机器人携带大尺寸非凸负载在复杂环境中的实时全身运动规划问题，提出了一种三段式规划框架。整体框架由前端的链式分解核碰撞检测、中端的轨迹预处理与直接执行以及后端的轨迹优化组成，能够在保证几何精度的同时实现实时规划。<br>
◆ 提出链式分解的核碰撞检测方法，精确保留机器人与负载的真实几何形状，采用紧凑存储和快速位级查询机制。<br>
◆ 设计中端轨迹预处理模块，将前端路径转化为满足平滑性与可行性的连续轨迹，若无碰撞则直接执行以绕过代价高昂的后端优化。<br>
◆ 提出运动学耦合的平滑体积有符号距离场（KC-SVSDF），沿运动学链传播避障梯度，生成协调一致的全身逃逸方向。<br>
通过消融实验、与现有先进基线方法的对比基准以及差速驱动移动操作机器人的真实场景实验，验证了该框架能够可靠地携带大型非凸负载穿越狭窄通道和复杂环境。</details></td></tr>
<tr><td>2026.08.07</td><td><a href="https://arxiv.org/pdf/2608.06994">Decoupling Intention from Trajectory: A Representational Deduction Framework for World Action Models</a><details><summary>摘要</summary>该论文针对世界动作模型(WAMs)中高层物理状态演化与底层动作轨迹生成之间的表征纠缠问题,提出了PILOT框架及其核心的表征演绎(Representational Deduction, RD)机制。RD通过将动作分支显式建模为潜在状态转移token,并以思维链(CoT)形式保留在推理空间中,引导细粒度运动轨迹生成,从而实现了高层运动意图与底层轨迹细节的解耦。<br>
◆ 提出表征演绎框架,通过CoT引导显式解耦高层运动语义与底层轨迹细节,显著增强模型的物理可解释性<br>
◆ 引入丰富的状态转移监督信号,有效缓解动作生成中的稀疏监督难题,可作为高效的小样本真实机器人微调策略<br>
◆ 该方法具备优异的架构兼容性与可扩展性,能够便捷迁移至主流的WAM架构体系<br>
实验结果表明,RD不仅显著提升了复杂机器人操作任务中的成功率和泛化能力,还展现了良好的实用部署潜力。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06648">Plan-and-Avoid: Real-Time Aircraft Trajectory Coordination in a Multi-Agent Environment</a><details><summary>摘要</summary>本文提出了一种实时&quot;计划与避让&quot;（Plan-and-Avoid, PAA）框架，用于在多智能体空域环境中围绕已声明的优先飞行轨迹进行协同协调。框架首先通过应急着陆规划器生成候选优先轨迹，并预测周围交通对安全间隔的不确定性违反情况；当优先轨迹单独无法维持间隔时，PAA会向附近航空器发出符合其飞行约束的单向避让建议，以保障所有飞机的安全间隔。<br>
◆ 提出了一个通用的&quot;计划与避让&quot;协同框架，围绕任意声明的优先轨迹实现实时多机空域协调，适用场景涵盖紧急任务、受限机动性和运营优先级等多种情况。<br>
◆ 结合不确定性感知的安全间隔预测与车辆运动学约束，生成切实可行的单向避让建议，确保建议不仅满足间隔要求也符合飞机操控能力。<br>
◆ 利用华盛顿特区真实ADS-B交通数据进行大规模验证，涵盖900多个强制着陆案例和140小时模拟飞行，575个冲突全部生成可行建议。<br>
◆ 端到端响应时间最坏仅5.7秒（含1秒双向数据链延迟），其中93.5%的建议满足RTCA DO-365标准的35秒时间阈值，证明了框架的低延迟和实际可用性。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06525">A Precise Treatment of Soft Quotient Topology and Soft Covering Maps</a><details><summary>摘要</summary>本文系统建立了软商拓扑的基础理论框架,给出了软商拓扑的普适性质,并深入探讨了全局软拓扑与其参数切片之间的关系,指出仅依靠切片层次的商性质不足以刻画软商结构。研究还构建了相应的软商空间,并对软群作用及其轨道空间进行了细致分析。<br>
◆ 提出了一套系统化的软商拓扑构造理论,并证明其满足普适性质,填补了该领域基础理论的空白。<br>
◆ 揭示了参数切片商行为与全局软商之间的本质差异,明确指出切片层次的商性质不能充分表征软商结构。<br>
◆ 针对现有文献中软覆盖映射定义不一致的问题,给出了精确且自洽的严格定义。<br>
◆ 将理论框架应用于多智能体运动规划,有效降低了参数不确定性下的组合复杂度,展现了广泛的实际应用价值。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06434">Fast and Accurate: An Adaptive VLA Inference Framework through Environment-aware Model Selection</a><details><summary>摘要</summary>该论文提出了一种名为EMS（环境感知模型选择）的自适应VLA推理框架，旨在同时满足具身智能对长时域推理与实时闭环响应的需求。与现有紧耦合的双系统VLA架构不同，EMS将大型推理系统与轻量级反应系统完全解耦，并通过基于强化学习的切换策略根据实时反馈动态选择调用哪个系统，从而实现慢系统的稀疏使用，提升运行效率。<br>
◆ 完全解耦且模块化的双系统架构，支持即插即用的模型替换，摆脱了端到端联合训练的束缚<br>
◆ 基于强化学习的环境感知自适应切换策略，动态平衡预训练知识利用与运行时效率<br>
◆ 轻量级反应系统实现高频闭环控制，在保持任务成功率的同时显著提升推理速度<br>
在LIBERO基准测试中，EMS以93.4 Hz的有效动作频率达到了与大型基线相当的成功率，并在真实双臂操控任务中进一步验证了框架良好的可扩展性与泛化能力。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.05830">Coordinated Multi-Robot Disassembly for Makespan Optimization of Large-Scale Assemblies</a><details><summary>摘要</summary>本文提出了一种名为CoMuDi的协调多机器人拆卸规划方法，旨在解决大型装配体拆卸过程中多机器人在受限工作空间内的协调任务与运动规划问题。CoMuDi以机器人团队、装配体及依赖图作为输入，生成包含抓取、放置和退出动作的复合任务，并通过时间约束传播机制使每个机器人尽早开始和结束任务，同时避免与邻近机器人发生碰撞。将时空RRT*（ST-RRT*）规划器集成到CoMuDi中，使个体任务的到达时间最小化，从而降低整体完工时间。实验对比了CoMuDi结合ST-RRT*与普通RRT*在不同时间约束下的表现，证明前者具有更高的成功率和更短的makespan。在多达49个零件和9个机器人的六种装配场景中验证表明，CoMuDi能够可靠地求解大规模拆卸问题，并生成低空闲时间的机器人路径。<br>
◆ 提出CoMuDi框架，通过依赖图驱动的复合任务生成与时间约束传播机制，实现多机器人拆卸任务的高效协调与碰撞避免。<br>
◆ 将ST-RRT*运动规划器与高层任务协调深度集成，在最小化个体任务到达时间的同时优化整体完工时间。<br>
◆ 在包含最多49个零件和9个机器人的大规模装配场景中验证了方法的可扩展性与可靠性，相比传统RRT*显著提升成功率和效率。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.05718">Iterative Hybrid Discrete-Continuous Viewpoint Planning for UAV Photogrammetry</a><details><summary>摘要</summary>无人机摄影测量需要适应复杂场景几何,传统飞行模式易产生局部重建误差。本文提出基于代理重建的迭代混合离散-连续视点规划方法,综合摄影测量启发式评分与聚类CMA-ES优化,自动识别弱观测区域,生成并迭代精炼候选视点,同时移除冗余视点。<br>
◆融合离散采样与连续优化两种范式,使近距离细节视点与广域覆盖视点协同工作,平衡局部重建质量与全局图像网络鲁棒性。<br>
◆构建点级与集合级双层评价体系,前者融合前向性、成像距离、视差与多视角观测数,后者评估可见性、图像对重叠度与图连通性。<br>
◆采用迭代反馈机制,从当前代理重建中持续发现弱观测区域并更新视点集合,形成闭环优化流程。<br>
三组合成场景实验验证了该方法在重建精度和完整性上均优于现有无人机路径规划方法。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.05673">A Unified Framework for Trajectory Prediction with Explicit Planning and Reaction Decomposition</a> · <a href="https://github.com/11isnotavailable/INTraJ">代码</a><details><summary>摘要</summary>本文针对轨迹预测中社会影响力功能角色区分不足的问题，提出了一个统一框架INTraJ。该方法将社会交互分解为&quot;规划&quot;和&quot;反应&quot;两个阶段：首先利用未来社会信息构建参考轨迹，再通过完整上下文预测与参考轨迹的残差恢复局部调整。<br>
◆ 核心创新在于显式分解社会影响为规划与反应两个阶段，模拟人类先规划后调整的认知过程。<br>
◆ 框架同时支持多目标和单目标两种预测范式，具有良好的通用性。<br>
◆ 引入参考轨迹与残差建模机制，使长时域预测的稳定性和一致性显著提升。<br>
◆ 在Argoverse 2、ETH/UCY、SDD等四个标准基准上取得多个场景下的最优性能，尤其在FDE和长时域指标上表现突出。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.05586">PathCover: A Fast Convex Decomposition along a Path via Randomized Iterative Space Partitioning (RISP) on Point Clouds</a><details><summary>摘要</summary>该论文提出PathCover框架,旨在解决自主机器人导航中实时生成无障碍走廊的效率瓶颈问题。<br>
◆ 提出随机迭代空间分割(RISP)算法,能够在期望线性时间内直接从原始点云数据构建凸多面体,显著降低计算复杂度。<br>
◆ 通过数学证明保证算法在有限步内终止,并沿任意无障碍参考路径持续推进,保证走廊生成的可靠性和连续性。<br>
◆ 生成重叠的无障碍凸多面体序列,可安全约束下游模型预测控制(MPC)和轨迹优化任务。<br>
◆ 在合成和真实LiDAR数据集上的基准测试显示,相比现有最先进方法实现了一个数量级的速度提升,同时保持相当的走廊体积。<br>
◆ 通过高保真四旋翼仿真和在四足机器人上的物理部署验证了完整流水线,使用实时LiDAR感知在受限环境中导航,证明方法的实用性和实时性。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.02304">TRACE: Ergodic Trajectory Optimization for Active Scene Reconstruction</a> · <a href="https://github.com/spikelab-jhu/trace-active-reconstruction">代码</a><details><summary>摘要</summary>本文针对主动场景重建中贪心下一最佳视角方法因短视规划导致效率低下的问题,提出基于遍历性覆盖的全局轨迹优化框架TRACE。<br>
◆ 将主动重建重新建模为遍历性覆盖问题,使传感器轨迹的时间平均空间统计量匹配由地图导出的目标信息分布,实现全局结构感知的路径规划。<br>
◆ 在线从地图的不确定性与可见性中推导目标信息分布,让规划器动态响应建图状态变化。<br>
◆ 提出核遍历性水平规划器,结合梯度流与足迹消减机制,生成长视域且信息高效的轨迹。<br>
◆ 打通建图与轨迹优化的闭环,避免感知资源在视点间转移过程中的浪费。<br>
在Replica数据集上,TRACE相比NBV基线在PSNR上提升1.5 dB,验证了所提方法的有效性。</details></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.06421">The Reeb Structure of Bend Distance in Grid Domains: Cycle Bounds with Holes, Exact Sector Geometry on Disks, and the Two-Port Constant $c_2^\square=3$</a><details><summary>摘要</summary>本文研究带洞网格域上弯曲距离的Reeb结构理论及其在协同运动规划中的应用。作者将单端口扇区分解从无洞情形推广到带洞网格域，揭示扇区图本质上是弯曲距离分段仿射函数Reeb多重图的平行边投影，从而获得循环秩严格上界β₁(Γ_p)≤h及至多h个顶点的线性时间可计算反馈集。在无洞立方盘上证明两端口公共细化的树宽恰为c₂^□=3。同时指出端点约定的精度至关重要：原始字面定义下单个无洞单位方格的扇区图为C₃，直接否证单端口树引理；本文采用的增强约定恰为源文献分层算法所计算的度量。本文尚未获得f(k,h)n^O(1)算法，仅提供结构性基础与证伪工具。<br>
创新点：<br>
◆ 将单端口扇区分解推广到带洞网格域，建立Reeb结构对应关系<br>
◆ 证明带h洞域的循环秩上界β₁≤h及线性时间可计算反馈集<br>
◆ 在无洞盘上证明两端口细化树宽恰为c₂^□=3<br>
◆ 给出原始端点定义的C₃反例，揭示约定精度为算法正确性关键...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.05313">Failing Gracefully: Mitigating Impact of Inevitable Robot Failures</a><details><summary>摘要</summary>本文针对服务机器人在家庭环境中不可避免的故障问题，提出了一种全新的安全规划框架。现有研究多聚焦于故障检测与恢复，而本文创新性地从&quot;故障影响&quot;的角度入手，将故障视为规划阶段必须考虑的约束条件。<br>
◆ 提出了一种新颖的安全评估公式，综合量化故障发生时机器人与周围实体发生影响性交互的概率及其后果严重程度，使机器人能够在任务效率与安全性之间做出更合理的规划决策。<br>
◆ 提出了基于概率与严重性联合度量的影响评估方法，将抽象的&quot;故障后果&quot;转化为可计算的规划目标，从而支持机器人在任务执行前主动规避高风险行为。<br>
◆ 开发了FailBench仿真基准，基于MuJoCo构建，可系统模拟感知异常、执行器故障等多种故障模式下的机器人与环境交互，为安全规划算法与学习策略的评估提供统一平台。<br>
总体而言，本文将故障应对从&quot;事后处理&quot;前移至&quot;事前规划&quot;，为家庭服务机器人在不可避免故障下的安全可靠部署提供了理论基础与实验工具。</details></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.04434">OmniRouting: A Semantic-Coupled Multimodal Benchmark for Constraint-Aware Spatial Reasoning in PCB Routing</a><details><summary>摘要</summary>OmniRouting是首个面向PCB布线推理的大规模基准测试,旨在评估大语言模型在严格几何、拓扑和电气约束下处理复杂布线问题的能力。该基准包含1681个工业级原理图耦合PCB设计,涵盖板几何、组件布局、焊盘位置、网络表、叠层信息及布线约束等真实工业数据。<br>
◆首创了面向EDA领域的语义耦合多模态基准,首次将PCB布线作为约束感知空间推理任务进行系统评估。<br>
◆设计了四个递进式任务层级,涵盖几何布线、设计规则感知、电气功能保持及工具增强代理式布线,全面衡量模型在物理、规则与电气三个维度的推理能力。<br>
◆揭示了当前多模态大模型在路径规划、设计规则遵循和电气功能保持方面的显著不足,为未来研究提供了重要参考。<br>
该工作填补了LLM在工业级EDA布线推理领域的评估空白,并将开源全部数据、代码与工具接口以促进后续研究。</details></td></tr>
<tr><td>2026.08.05</td><td><a href="https://arxiv.org/pdf/2608.04420">SCOPE: Field-of-View-Aware Path Planning in Unknown 3D Environments via Safety-Volume Certification</a><details><summary>摘要</summary>SCOPE提出了一种面向有限视场传感器的安全路径规划框架，要求机器人在执行每个运动前必须对其膨胀后的完整体积进行观测并验证为自由空间。该方法在未知体素地图中提出在线安全体积认证机制，构建认证图结构，其顶点恰好对应具有完全已知自由安全体积的位置。<br>
◆核心创新是引入安全体积认证概念，将规划解耦为乐观目标导向引导与认证执行两部分，把乐观路径上的首个未认证点转化为显式观测义务。<br>
◆提出基于目标中心的视点搜索方法，并递归清除中间未认证的视点可达性，形成系统的观测规划递归结构。<br>
◆设计认证预览机制与观测感知的轨迹优化后端，实现平滑执行，并证明在理想条件下具有条件完备性。<br>
实验在三个未知3D环境的60个随机任务中全部到达目标，进入非认证膨胀空间接近零，预览机制使任务时间平均缩短27%，并在真实机器人上得到验证。</details></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.03408">Flying over The Uncertain Nature (FORTUNE): Intelligent and Humanistic 3D Path Planning for Low-Altitude Collaboration</a><details><summary>摘要</summary>FORTUNE提出了一种面向低空协同感知的3D多无人机路径规划与任务分配框架，旨在解决城市动态环境下异构时空需求、环境不确定性和以人为本的操作约束等关键挑战。该工作将地面兴趣点(PoI)需求统一建模为持续型、可预测型和突发型三类，并引入高度相关的社会与环境成本(如噪声暴露和公共安全风险),以平衡感知性能与社会合规性。<br>
◆ 构建统一的时空需求建模框架,首次将持续性、可预测和突发三类PoI需求纳入同一优化问题,并叠加高度相关的社会与环境代价。<br>
◆ 提出Transformer驱动的离线预测机制,精准预估Type-II PoI的激活时间窗,提升规划的前瞻性与协调性。<br>
◆ 设计增强型麻雀搜索算法,通过优先级感知的解码策略和危险感知进化机制,高效求解大规模混合整数非线性问题。<br>
◆ 搭建分层离线-在线架构,在线轻量化模块能够动态响应突发需求,同时保持全局任务的一致性与稳定性。<br>
◆ 在真实交通数据和合成场景上的实验表明,FORTUNE在有效性、可扩展性和实际适用性方面均优于现有先进方法。</details></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.03159">Accelerating Human-Aware Robot Trajectory Generation via Diffusion and Consistency Distillation</a><details><summary>摘要</summary>本文针对人机交互场景中非冗余机械臂的约束运动规划问题，提出了一种结合扩散模型与一致性蒸馏的轨迹生成框架。首先利用RRT和RRT*算法生成满足碰撞避免与自碰撞避免约束的轨迹数据集，据此训练扩散模型以通过引导采样生成符合约束的关节空间轨迹。为克服扩散模型迭代采样推理时间长的瓶颈，进一步引入一致性蒸馏技术将推理过程大幅压缩。该方法在损失函数中加入了关节加权的jerk正则化项，惩罚关节加速度的突变，从而生成更加平滑的轨迹。仿真结果表明，一致性模型能够在100毫秒内生成150条候选轨迹，并保持较高的任务成功率，同时显著降低关节和末端执行器的jerk值。<br>
◆ 将RRT/RRT*生成的约束满足轨迹与扩散模型结合，解决非冗余机械臂在HRI中难以同时处理安全与运动学约束的问题。<br>
◆ 引入一致性蒸馏技术，将迭代扩散采样的推理时间压缩至100毫秒以内，支持实时生成大量候选轨迹。<br>
◆ 在损失函数中加入关节加权jerk正则化项，有效平滑关节加速度变化，提升轨迹的动态品质。</details></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.03084">SUV: Future Scene Understanding as Video Generation for End-to-End Driving</a><details><summary>摘要</summary>本文提出SUV框架，将端到端自动驾驶中的未来场景理解问题重新定义为视频生成任务。<br>
◆创新点一：摒弃任务特定的视觉预测头，采用预训练视频基础模型作为共享视频专家，统一预测未来外观、语义、相对深度和实例动态四种信息流。<br>
◆创新点二：设计联合视频-动作注意力机制，使动作规划模块能够关注所有未来视频流的隐式表征，并直接生成自车轨迹。<br>
◆创新点三：实验表明结构化的未来监督和直接访问未来流能够显著提升轨迹规划质量。总体而言，SUV仅依赖单前视摄像头且无需候选轨迹选择，在NAVSIM-v2的navtest和navhard上分别取得91.0 EPDMS和36.9的当前最优成绩，并在长尾WOD-E2E基准上达到具有竞争力的7.94 RFS。</details></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.02834">Biconvex Optimization for Smooth Minimum-Time Trajectories around Convex Obstacles</a> · <a href="https://wernerpe.github.io/bmtp-website/">代码</a><details><summary>摘要</summary>本文提出了一种用于凸障碍物环境下最小时间运动规划的双凸优化方法，具备收敛保证、随时性及任意阶导数约束支持能力。作者通过变量替换将最小时间目标与所有导数约束联合凸化，并以时变分离超平面处理避障，将问题转化为双凸程序，通过交替计算最大间隔分离平面与优化轨迹来求解。<br>
◆ 通过变量变换实现最小时间目标与任意阶导数约束的联合凸化，大幅扩展了可处理问题的范围<br>
◆ 引入时变分离超平面与双凸优化交替迭代，仅为当前迭代发生碰撞的障碍物添加平面，使轨迹可跳跃绕障并逃离局部极小值<br>
◆ 从简单无碰撞折线出发即可保证全局收敛，对不良初始化具有显著鲁棒性<br>
在无人机导航与双臂卸料实验中，该方法以接近现有最优分解式规划器的计算时间生成了高质量轨迹，同时能处理更广泛的问题类别。</details></td></tr>
<tr><td>2026.08.03</td><td><a href="https://arxiv.org/pdf/2608.01636">A Forward-Inverse Dynamic Game Framework for Enhanced Multi-Agent Trajectory Planning</a><details><summary>摘要</summary>本文研究非线性动力学系统中多智能体轨迹规划的反馈纳什均衡求解问题,针对现有方法假设完全理性且依赖固定正则化的不足,提出了一种前向-逆向动态博弈的统一框架。<br>
◆ 提出带状态依赖权重的KL正则化动态博弈方法,自适应平衡最优性与行为先验,有效刻画有限理性与空间变化的交互强度。<br>
◆ 开发基于最大熵逆强化学习与物理信息正则化的上下文感知逆博弈模块,在保持前向博弈结构一致性的同时从演示数据中推断未知代价参数。<br>
◆ 证明正则化局部博弈的逐次迭代良态性,并在有界名义轨迹更新条件下论证自适应权重函数的Lipschitz连续性,提供理论保障。<br>
协同导航与汇车场景下的数值仿真与多机器人实验验证了所提框架在安全关键任务中的有效性与实用性。</details></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.01381">DreamTrajectory: Trajectory-Guided Action Generation with World Model Alignment for Mobile Manipulation</a><details><summary>摘要</summary>DreamTrajectory 是一个面向语言条件移动操作的轨迹引导框架，旨在解决现有视觉-语言-动作策略在协调底盘与机械臂运动时缺乏显式任务空间规划以及开环执行导致规划与实际运动偏差累积两大问题。该方法通过在单一动作专家中联合预测意图级别的末端执行器轨迹和全身动作块，使轨迹显式引导底盘-机械臂动作生成，并利用轻量级轨迹世界模型预测候选动作块将产生的轨迹，进而在测试时通过搜索-预测-评分流程挑选与规划轨迹最一致的候选动作。实验表明该方法在 MS-HAB 基准上将平均成功率从 32.3% 提升至 47.5%，经测试时精炼后进一步达到 54.8%，并在三个真实移动操作任务上分别取得 63.3%、81.7% 和 90.0% 的成功率，在接触丰富的关节物体任务上提升最为显著。<br>
◆ 在单个动作专家中联合预测意图级末端轨迹与全身动作块，使轨迹显式引导底盘与机械臂的协调动作生成。<br>
◆ 引入轻量级轨迹世界模型，预测候选动作块将实际产生的轨迹，缩小规划与执行之间的运动偏差。<br>
◆ 设计测试时搜索-预测-评分流程，从多个候选中筛选与规划轨迹最对齐的动作，提升执行可靠性。</details></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.01201">PRISM: Privileged Probabilistic Latent Supervision for End-to-End Autonomous Driving Motion Planning</a><details><summary>摘要</summary>本文针对端到端自动驾驶系统中输出监督难以有效训练深层隐藏层的问题，提出了一种基于特权信息的概率潜在监督方法PRISM。区别于现有依赖视觉语言模型进行潜在特征监督的工作，PRISM从理论层面深入剖析了此类方法性能增益的真实来源，并设计了更简洁有效的替代方案。<br>
◆ 理论发现VLM监督的收益本质源于训练过程中模型与真实标注数据之间形成的潜在连接，而非VLM本身的推理能力。<br>
◆ 提出概率深度监督框架，将模型中间潜在变量视为可重参数化分布，直接利用未来真实轨迹作为特权信息进行正则化。<br>
◆ 通过证据下界（ELBO）对整体架构进行优化，无需引入额外的VLM推理过程。<br>
◆ 在nuScenes数据集的实验中，使用相同训练数据和端到端架构，规划L2误差降低8%，碰撞率减少3%，且仅带来可忽略的计算开销。</details></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.01178">DynActiveGS: Active Gaussian Splatting for Dynamic Scene Reconstruction</a><details><summary>摘要</summary>DynActiveGS提出了一种面向动态环境的主动重建框架，核心目标是在存在运动干扰的条件下实现高质量的三维场景重建。该方法基于3D高斯溅射（3DGS）构建场景表示，并通过在线不确定性预测和不确定性加权优化策略，有效抑制被运动污染的观测数据对重建质量的影响。<br>
创新点方面：<br>
◆ 显式分解不确定性为结构不确定性和运动引起的不确定性，使系统能够区分欠重建的静态区域和因运动导致的不可靠区域。<br>
◆ 基于双重不确定性场进行动态感知的视点选择，优先选择信息丰富且观测稳定的视角，提升探索效率。<br>
◆ 设计动态约束的路径规划机制，在自主探索过程中主动规避运动区域，保证采集数据的可靠性。<br>
◆ 构建统一的闭环流水线，整合重建、不确定性估计、视点选择与路径规划，实现端到端的鲁棒主动重建。<br>
该方法在多个动态基准数据集上的实验表明，在重建精度、完整性、渲染质量和探索效率方面均优于现有主动重建基线方法。</details></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.01172">Complete Motion Planning using Workspace-Fibered Decomposition for nR-Planar Manipulator</a><details><summary>摘要</summary>该论文针对nR平面冗余机械臂在复杂环境中的运动规划问题，提出了一种基于工作空间纤维分解的递归规划框架，避免在高维完整构型空间中直接搜索。<br>
◆提出工作空间纤维分解方法，将n维构型空间规划问题降维为低维非冗余子链可达工作空间的逐步构造，并通过冗余方向纤维递归提升<br>
◆在引入冗余自由度之前利用最小非冗余子链精确刻画可达性，实现对起始构型连通分量的早期不可行性检测<br>
◆设计增量式纤维提升过程，结合雅可比行列式连续性约束保证局部逆运动学分支一致性，从而正确传递无碰撞连通结构<br>
实验结果表明，该方法在保持规划完整性的同时，显著降低了碰撞检测的计算复杂度。</details></td></tr>
<tr><td>2026.08.02</td><td><a href="https://arxiv.org/pdf/2608.01027">Sampling-Based Visibility Task Planning</a><details><summary>摘要</summary>本文针对机器人任务与运动规划（TAMP）中可见性类工具（摄像头、闪光灯、定向天线等）的规划难题，指出传统基于距离度量的启发式方法因无法有效处理视场约束而失效。作者提出两种新型采样算法 VisPRM 和 VisRRT，专门解决可见性任务的规划问题。<br>
◆ VisPRM 利用环境层次化分解与&quot;可见性完整性&quot;概念，高效采样具有清晰视线到目标的构型，显著提升采样质量。<br>
◆ VisRRT 引入专门的逆运动学求解器，使机器人在适当时机能够&quot;瞥视&quot;目标方向，从而快速发现关键构型。<br>
◆ 论文系统性地解决了视场约束下传统 PRM、RRT 和 VIR 算法性能退化的问题，拓展了 TAMP 在感知型设备中的适用性。<br>
通过仿真与真实物理实验，验证了所提算法在成功率与运行时间上均优于现有方法的改进版本，证明了方法的有效性与实用性。</details></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.00829">GeminiPainter&#x27;s sequence-formed pipeline comprised of perception, cognition, planning, and action stages</a><details><summary>摘要</summary>这篇论文提出了GeminiPainter系统，一个融合实时人脸检测、AI素描生成与机器人绘制的自主肖像画生成系统，采用了感知-认知-规划-动作的序列化流水线架构。该系统从视频帧中提取人脸区域，通过Gemini Vision API将其转化为极简单线素描，再利用基于图论的路径规划优化笔画顺序，最终在6自由度协作机械臂上完成平滑绘制。<br>
◆ 提出感知-认知-规划-动作四阶段流水线框架，将计算机视觉、神经艺术抽象、运动优化与机器人控制进行系统性整合。<br>
◆ 引入Gemini Vision API实现极简单线人脸素描的AI自动生成，简化传统肖像绘制的复杂流程。<br>
◆ 采用基于图论的路径规划方法优化笔画执行顺序，提升机械臂绘制效率与轨迹平滑性。<br>
◆ 在6自由度协作机械臂上实现完整闭环，将抽象AI艺术输出转化为可执行的物理绘制动作。<br>
◆ 通过用户评分验证系统效果，素描质量、执行表现和用户体验均获得4分以上的高评价，证明该方案的可行性与艺术表现力。</details></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.00822">RIT*: Riemannian Informed Trees for Cost-Adaptive Optimal Motion Planning</a> · <a href="https://muhayyuddin.github.io/ritstar/">代码</a><details><summary>摘要</summary>RIT*是一种基于黎曼几何的批处理知情运动规划框架，将传统欧几里得基元替换为黎曼基元，以适应空间变化的代价度量。<br>
◆提出代价一致的黎曼知情集，比欧几里得知情集更紧致，能更快聚焦低代价区域。<br>
◆在搜索过程中采用各向异性距离度量进行最近邻查找，并通过级联方案高效评估边代价。<br>
◆引入碰撞自适应度量精化CARM方法，从碰撞反馈中在线学习障碍物邻近度代价场，降低对先验度量设计的依赖。<br>
◆在2-D到14-D的多类环境中，RIT*在低维和度量恒定场景下与BIT*持平，但在高维各向异性场景中显著优于欧几里得基线，其中14-DOF双臂规划任务代价改进达24.8%至63.5%。</details></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.00792">StochSIPP: Safe Interval Path Planning in Stochastic Dynamic Environments</a><details><summary>摘要</summary>StochSIPP是一种针对随机动态环境下安全路径规划的确切应急规划器，其核心思想是将安全区间路径规划(SIPP)与有界AND/OR搜索相结合，以处理具有不确定边和顶点状态的时间路网。该方法在执行过程中通过本地观测揭示状态信息，并利用SIPP生成到下一观测点或目标点的认证安全宏动作。<br>
◆ 提出基于SIPP的认证安全宏动作生成机制，将连续时间安全区间与不确定性观测相结合，确保规划动作在已知信息下满足安全约束。<br>
◆ 引入乐观与鲁棒SIPP松弛作为可采纳的下界和上界，对缓存的动作-观测图进行有界AND/OR搜索，从而在期望到达时间意义上选择最优策略。<br>
◆ 在观测精确、确定安全区间真正安全且执行遵循规划时序的条件下，所生成策略具有可证明的无碰撞性，并在正确独立概率和完备动作生成下最小化期望到达时间。<br>
◆ 实验表明该方法在受控路网实例上保持了安全固定路径基线的高成功率，同时缩短了到达时间，并解决了保守固定路径规划器无法求解的门控场景。<br>
◆ 可扩展性研究揭示了随着同时观测的不确定状态数量增加，计算量呈快速增长趋势，揭示了方法的适用边界。</details></td></tr>
<tr><td>2026.08.01</td><td><a href="https://arxiv.org/pdf/2608.00625">Learning-Based Motion Planning for Dynamic Environments: From Foundational Algorithms to Emerging Paradigms</a><details><summary>摘要</summary>本文综述了2015至2025年间动态环境中基于学习的运动规划方法，系统回顾了该领域从经典规划算法到新兴学习范式的发展脉络。论文首先梳理了经典规划方法作为学习扩展的算法基础和参考框架，随后深入分析了学习技术如何融入并增强传统规划流程。文章针对动态环境中的多智能体交互、预测不确定性和安全约束等核心挑战进行了全面讨论，涵盖了自动驾驶、服务机器人、仓储物流、人机协作和人群导航等广泛应用场景。<br>
核心创新点如下：<br>
◆ 提出了基于学习角色的分类法，将现有方法系统划分为直接策略学习、学习增强的经典规划、混合规划以及训练增强四大类别。<br>
◆ 建立了学习与传统规划方法之间的桥梁分析框架，明确阐释了学习技术在规划流程各环节中的参与机制和集成方式。<br>
◆ 综合分析了观测表示、预测不确定性、交互建模、规划器集成、安全约束和训练策略等关键因素对学习式运动规划性能的影响。<br>
◆ 总结了从仿真到现实的迁移、安全可认证规划、密集人群导航、感知规划耦合以及具身智能等未来研究方向与开放挑战。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-07">2026-07 · 103 篇</h2>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2608.00320">Neural operator learning for collision-aware trajectory planning of spacecraft swarms</a><details><summary>摘要</summary>本文针对拥挤轨道中航天器集群轨迹规划的难题,提出基于神经算子的碰撞感知规划框架,核心创新包括:<br>
◆ 提出置换等变神经算子,将航天器、目标与碎片分布一次性映射为整个集群的碰撞感知轨迹。<br>
◆ 引入批量Gauss-Newton精修模块,在神经算子输出后施加精确轨道动力学约束,保证物理可行性。<br>
◆ 采用无最优轨迹标签的自监督训练范式,结合物理目标与针对自身推演生成的对抗威胁,提升对最坏情形的鲁棒性。<br>
◆ 训练于10个航天器,零样本泛化到1000个航天器在11000余个目标中的场景,精度匹配逐体最优控制求解器,并显著降低集群内部接近距离,优于碎片盲基线。<br>
该方法为拥挤轨道中的快速可扩展最优控制提供了物理驱动的算子学习新途径。</details></td></tr>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2608.00206">Motion Planning for Mobile Manipulators Navigating Doorways via Model Predictive Control</a><details><summary>摘要</summary>该论文针对移动机械手在人类环境中通过门这一基础任务,提出了一种基于非线性模型预测控制(MPC)的运动规划框架。核心思想是将机器人和门建模为耦合的动力学系统,在统一的优化框架中同时规划移动底盘和机械臂的轨迹,能够自主完成推门和拉门两种操作。<br>
◆ 将机器人与门建模为耦合动力学系统,在统一非线性MPC框架内实现底盘与机械臂的协同运动规划,同时处理推门和拉门两种场景。<br>
◆ 提出基于惩罚项的操纵可行性约束方法,无需在规划器中显式建立机械臂的运动学模型,降低了计算复杂度。<br>
◆ 生成的轨迹具有动态可行性且无碰撞,通过仿真和真实硬件实验验证了方法在实际门框穿越任务中的有效性。</details></td></tr>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2607.29513">Homotopy-Aware Corridor Generation without Predefined Reference Paths</a><details><summary>摘要</summary>本文提出了一种无需预定义参考路径的安全走廊生成框架，用于机器人无碰撞运动规划。<br>
◆ 核心创新是采用基于凸集图(GCS)的参考路径无关框架，直接将走廊构建为凸集序列，使走廊结构从自由空间表示中自然涌现，避免了参考路径对几何形状的偏差及对同伦类的隐式限制。<br>
◆ 扩展了基于可见性的形变方法，从路径推广到凸集序列，能够融合拓扑冗余的走廊同时保留不同的替代方案，实现了同伦感知的探索。<br>
◆ 提出自适应多尺度GCS，结合基于采样的细粒度图支持局部更新，以及基于可见性的粗粒度图实现紧凑全局探索，两层保持拓扑一致性，可在环境不确定下增量更新而无需重建完整图。<br>
数值实验和地面与空中机器人的硬件部署验证了框架在高效构图、稳定轨迹性能以及短时长同伦感知轨迹方面的优势。</details></td></tr>
<tr><td>2026.07.31</td><td><a href="https://arxiv.org/pdf/2607.28947">Overcoming the Weakest-Link Effect in LLM-Driven Program Optimization via Heterogeneous Edit Recombination</a><details><summary>摘要</summary>本文批评了现有基于&quot;文本梯度&quot;引导的LLM程序优化方法，指出在程序-评分映射复杂时梯度估计会失效，转而提出直接利用LLM先验知识生成原子编辑的零阶优化策略。<br>
◆该研究揭示了零阶搜索中的&quot;最弱环节效应&quot;：当一组编辑被整体接受或拒绝时，单个有害编辑会抵消其余所有有益编辑的贡献，导致搜索效率低下。<br>
◆为此提出HERO程序优化器，通过提示LLM生成多样化且非重叠的原子编辑，再依据评估器分数系统性地筛选与组合，形成连贯的程序改进，从而突破最弱环节瓶颈。HERO在算法问题、策略游戏、智能体系统设计与机器人路径规划等异质任务上均得到广泛验证。实验结果表明，HERO能够发现更高质量的程序，收敛速度显著优于现有LLM优化器，同时消耗更少的token，展现出优异的通用性与效率。</details></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.26424">Fully distributed singularity-free prescribed-time stabilization of the continuous-time generalized adaptive Bellman-Ford algorithm</a><details><summary>摘要</summary>该论文针对连续时间广义自适应Bellman-Ford算法(GABF)在分布式最短路径问题中的应用展开研究。现有文献仅关注渐近稳定性,缺乏对收敛速度的分析,限制了其实际应用。为此,论文提出了两种控制策略,实现了GABF的预定时间稳定性,使算法能够在用户预先指定的时间内收敛到稳态值。<br>
论文的核心创新点如下:<br>
◆ 提出了两种新颖的控制策略,首次实现GABF算法的预定时间稳定化,收敛时间可由用户根据需求自由设定。<br>
◆ 所设计的控制律具备完全分布式和避免奇异性的特点,不依赖全局信息,提升了算法的可扩展性和鲁棒性。<br>
◆ 将所提方法应用于时间依赖最短路径问题,并结合真实机器人机械臂数据和基于学习的路径规划场景进行仿真验证,展示了算法的实际有效性和广泛适用性。</details></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.22241">AgentHOI: Multi-Agent Reasoning for Human-Object-Interaction Video Generation via Implicit Representation Alignment</a> · <a href="https://github.com/bone-11/agenthoi">代码</a><details><summary>摘要</summary>本文针对人-物交互(HOI)视频生成任务展开研究,指出现有方法过度依赖显式运动控制信号,导致难以泛化到多样化的物体和交互场景。AgentHOI提出&quot;先思考后生成&quot;的框架,利用多智能体推理机制分别处理感知、交互和运动规划,将高层文本意图与物理执行有效衔接。<br>
◆ 设计了基于多智能体推理的思考-生成框架,分别从感知、交互、运动规划三个维度协作生成交互计划,显式建模HOI的逻辑结构。<br>
◆ 提出隐式文本-运动对齐策略,将预训练文本到运动模型的先验知识蒸馏到视频扩散模型中,使推理阶段无需显式运动输入即可生成合理的交互动作。<br>
◆ 实现了纯文本驱动的HOI视频生成,显著提升了交互自然度、物体外观保真度以及对复杂指令(如穿戴、骑行等)的遵循能力。</details></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.26910">CinemaTraj: Composing Atomic Camera Trajectories for 3D Scenes with LLM Agents</a><details><summary>摘要</summary>本文针对从自然语言自动生成3D场景电影化相机轨迹的难题,提出了CinemaTraj框架。其核心思想是将相机轨迹规划重新定义为由语言引导的空间推理任务,结合LLM智能体与结构化3D场景图。<br>
◆创新点一:将复杂提示分解为原子化电影运动序列(推拉、环绕、升降、摇移、俯仰、变焦、弧线运动),实现语义化轨迹组合。<br>
◆创新点二:设计新颖的参数化轨迹表示,兼具电影表现力与可优化性,支持碰撞避免约束求解。<br>
◆创新点三:以3D场景图作为结构化空间先验,为LLM智能体提供精确的几何与语义知识,解决现有方法缺乏3D空间感知的问题。<br>
◆创新点四:同步生成与相机运动对齐的语音旁白和字幕,产出带解说的完整电影化视频。<br>
在ScanNet++真实环境上的实验表明,该方法在提示对齐、轨迹质量与安全性指标上均优于现有方法。</details></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.26802">Risk-Aware Motion Planning with Learned Trajectory Primitives and Probabilistic Safety Assessment</a><details><summary>摘要</summary>本文提出了一种基于径向基函数网络（RBFN）的运动规划框架，旨在实现安全高效的城市自动驾驶。该方法将RBFN生成的候选轨迹、解析碰撞概率评估与基于优化的轨迹精炼相结合，兼顾了学习方法的表达能力与优化方法的可解释性。网络学习加加速度最小的轨迹作为运动基元，使模型预测控制（MPC）能在更小且动态一致的搜索空间内求解。候选轨迹通过精确的概率风险度量进行筛选，在保证安全性和约束满足的同时降低了求解器复杂度。在多种城市驾驶场景中的评估表明，该方法相比基准方法具有更强的风险感知能力，车辆限值违反次数更少。<br>
◆ 提出基于RBFN的运动基元学习机制，生成加加速度最小的jerk-minimal轨迹，有效缩减MPC搜索空间。<br>
◆ 引入解析碰撞概率评估作为概率风险度量，用于候选轨迹的筛选与排序。<br>
◆ 将学习得到的轨迹基元嵌入基于优化的运动规划框架，融合学习能力与优化的可解释性。<br>
◆ 通过概率安全评估与约束精炼的协同设计，在降低求解复杂度的同时保证安全性和约束满足。</details></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.26460">RLMM-Flow: A Flow-based Mobile Manipulation Framework with Latent-Space Reinforcement Learning</a><details><summary>摘要</summary>本文提出RLMM-Flow框架,将基于流的专家策略预训练与潜空间强化学习后训练相结合,用于移动操作中满足多约束的全身动作生成。该方法先从专家示教中学习一个捕捉多模态运动先验的流策略,再冻结该策略,改用潜空间转向网络调整其初始噪声以生成更高价值的动作片段。<br>
◆ 提出流策略冻结+潜空间转向的训练范式,既保留示教的多模态时序一致性,又通过强化学习突破示教分布的性能上限<br>
◆ 设计动作空间critic预热机制,在联合训练潜空间critic与actor前先用动作空间价值估计稳定高维潜空间优化<br>
◆ 提出由粗到细的潜空间转向策略,控制粒度从时间步共享的潜变量逐步扩展到全维残差表示<br>
实验在移动操作运动规划基准上验证,该方法在任务成功率、避障和轨迹质量上均优于纯模仿流策略和现有强化学习后训练基线,同时保持基于流模型的快速推理速度。</details></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.26345">MetaKoopman: Bayesian Meta-Learning of Koopman Operators for Modeling Structured Dynamics under Distribution Shifts</a> · <a href="https://mahmoud-selim.github.io/MetaKoopman/">代码</a><details><summary>摘要</summary>该论文针对分布漂移下非线性动态建模的难题,提出了MetaKoopman框架,通过对Koopman算子进行贝叶斯元学习,实现基于线性潜在表示的动力学建模与预测。<br>
◆ 在Koopman算子上构建矩阵正态-逆Wishart(MNIW)先验,支持基于近期轨迹片段的闭式贝叶斯更新,无需依赖梯度优化。<br>
◆ 推导出未来状态轨迹的后验预测分布的解析形式,同时量化认知不确定性和偶然不确定性。<br>
◆ 在自动驾驶卡车挂车系统及多种仿真控制任务上验证,涵盖雪、冰、混合摩擦等复杂冬季工况。<br>
◆ 在多步预测精度、不确定性校准和分布漂移鲁棒性方面均优于现有方法,并在真实车辆上实现了紧急避障等极限牵引场景下的可行运动规划。</details></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.25993">Beyond Zooming: Learning Multi-Tool Visual Reasoning for Ultra-High-Resolution Remote Sensing</a><details><summary>摘要</summary>本文针对超高分辨率遥感图像中证据稀疏且空间分散的难题,发现单一zoom-in工具仅能处理简单和中等难度任务,在需要全局搜索、多区域比较、路径规划等复杂任务上表现饱和。为此构建了大规模地理空间多工具视觉推理数据集GeoMTVR,包含13K超高分辨率视觉问答样本,涵盖交错推理轨迹、多样化视觉工具调用及返回的视觉观察。<br>
◆ 构建GeoMTVR数据集,支持问题分解、工具选择、区域检查、目标级定位、辅助视觉推理及跨工具证据整合<br>
◆ 提出工具注意力聚焦的强化学习算法,将优化集中在何时调用工具、选择何种工具、应用位置及如何解读输出等关键决策上<br>
◆ 研发GeoLens多工具视觉推理模型,结合监督微调与强化学习<br>
实验表明GeoLens在精度、证据定位和工具使用轨迹效率上均优于直接推理和单工具zoom-in基线方法。</details></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.25984">Schrödinger&#x27;s Cat: Probabilistic Representation and Prediction of Potential Scene Kinematics</a><details><summary>摘要</summary>本文提出GARFIELD模型（Goal-Aware Representations of Future kInEmatic Latent Distributions），旨在解决从部分观测预测多种可能未来的难题，区别于现有外观主导的视频预测或仅采样少量轨迹的方法。<br>
◆ 核心创新之一：构建结构化时空潜在表示，将未来运动的多模态分布联合编码到潜空间中，并配合确定性密度解码器直接访问运动分布，避免了昂贵的蒙特卡洛采样。<br>
◆ 核心创新之二：支持可选的时空稀疏约束输入，使不确定性能够精准定位到具体场景元素和时间步，并可随约束增加实现渐进式细化。<br>
实验结果表明，该方法在运动规划任务上与大型视频生成模型性能相当，但轨迹采样速度提升97倍，运动密度估计速度提升两个数量级，从而支持交互式探索和不确定性感知规划。</details></td></tr>
<tr><td>2026.07.28</td><td><a href="https://arxiv.org/pdf/2607.25397">Decompose and Reorganize: Planning with Primitives and Visuomotor Policies Learned from Demonstrations</a> · <a href="https://dr-lfd.github.io/DR-LfD-website">代码</a><details><summary>摘要</summary>本文提出DR-LfD框架，将任务与运动规划(TAMP)与模仿学习有机结合，旨在解决长时域灵巧操作任务中高层推理与精细执行的难题。该方法根据接触关系将人类演示分解为原子技能，并以视觉运动策略或物体中心原语的形式进行复现，使技能的启动、终止与约束条件以TAMP兼容方式建模。<br>
◆ 基于接触关系将演示分解为原子技能，显著降低数据需求，使演示负担从技能序列的指数级增长转变为与技能类型数量呈线性关系。<br>
◆ 将视觉运动策略无缝集成到TAMP门控决策系统中，融合了TAMP的符号规划能力与模仿学习的视觉反馈优势。<br>
◆ 技能以TAMP兼容形式表达约束条件，支持跨来源技能的灵活重组，增强了空间泛化能力和多阶段操作的适应性。<br>
◆ 通过大量真实场景与仿真基准测试，验证了框架在多步骤、未见过的设置以及物理约束任务中的优异表现。</details></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.25138">Reactive 3D Motion Planning for a Franka Arm via Star-World Workspace Reshaping</a><details><summary>摘要</summary>本文研究Star-World工作空间整形方法在Franka Panda机械臂三维反应式控制中的应用，旨在解决安全膨胀导致的障碍物重叠从而违反模块化规划器不相交假设的问题。该方法在每次更新时将相交的膨胀障碍聚类为星形代理，再由基于动力学的末端执行器控制器求解，并利用零空间人工势场实现机械臂本体协同避障。在六个PyBullet场景的对比实验中，整形方法在五个场景成功到达目标，优于未整形基线的四个场景，且单次工作空间更新仅需0.68至8.70毫秒。<br>
◆ 提出Star-World工作空间整形策略，将重叠的膨胀障碍替换为星形代理，以恢复反应式规划器所需的不相交假设条件。<br>
◆ 将零空间人工势场与基于动力学的末端控制器结合，实现冗余机械臂末端与臂体的同步避障。<br>
◆ 通过整形与未整形障碍表示的对比实验，揭示该方法从二维工作空间几何迁移到三维逆运动学控制时的实际局限，包括路径长度增加、出现近平衡点以及过度合并阻塞可通行通道等问题。</details></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.25056">Hybrid Artificial Potential Fields and Spatio-Temporal Transformers for Real-Time AUV Path Planning</a><details><summary>摘要</summary>本文针对自主水下航行器在复杂非结构化环境中的实时路径规划问题，系统比较了13种算法（涵盖A*、Dijkstra等图搜索方法，RRT*等采样方法，PSO、GA等元启发式方法以及学习架构）的性能，并在5个高分辨率水下地形场景中进行评估。主要创新点如下：<br>
◆ 提出将人工势场法（APF）与时空Transformer（ST-Transformer）相结合的混合路径规划框架，融合了反应式避障与全局路径优化的双重优势。<br>
◆ 构建了涵盖四类方法的大规模基准对比实验，量化分析了各算法在路径最优性、避碰性能与计算开销之间的权衡关系。<br>
◆ 实验结果表明该混合方法在任务完成率100%的前提下，平均路径长度最短（943.15单位），碰撞率低（0.031），计算时间仅0.96秒，整体性能优于单一学习模型与经典算法。<br>
◆ 揭示了经典算法延迟高、元启发式方法轨迹复杂等局限，为资源受限的水下系统在动态任务中的算法选择提供了实用指导。</details></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.25053">Motion Generation With Environmental Constraints</a><details><summary>摘要</summary>本文针对高维复杂环境下机器人运动规划面临的难题，提出了一种名为&quot;环境约束利用&quot;（Environmental Constraint Exploitation, ECE）的替代方法。传统方法强调避碰以确保安全，但ECE反其道而行，主动利用机器人与环境的接触来降低规划维度和计算复杂度，使运动规划问题得到简化。<br>
◆ 提出环境约束利用（ECE）新范式，主张通过有意识地利用环境接触代替单纯避碰，从根源上降低规划问题的维度与计算负担。<br>
◆ 将ECE融入运动规划算法，引导探索偏向任务相关区域，提升搜索效率。<br>
◆ 利用接触实现不确定性缩减，增强执行阶段的鲁棒性与适应性。<br>
◆ 在基于RRT的规划器上系统评估ECE的优势，并完成真实场景应用验证，证明其实用价值。<br>
◆ 整合并拓展了相关前期工作，形成了ECE在复杂环境中简化规划、提升性能与适应性的完整方法体系。</details></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.24369">Model Predictive Planner for UAV Navigation in Non-Convex Air Corridors</a><details><summary>摘要</summary>本文针对无人机在非凸城市空中走廊中的运动规划问题，提出了一种基于混合整数跟踪模型预测控制(MPC)的运动规划框架。该方法将走廊可行性与动态一致性约束统一在单一的优化问题中，避免了传统分层规划中多个模块之间的不一致问题。<br>
◆ 采用混合整数MPC框架，在单一优化问题中同时满足走廊约束和动态可行性约束。<br>
◆ 提出基于最短路径思想的偏移代价函数，并结合可行性约束嵌入到规划问题中，确保轨迹收敛至目标点。<br>
◆ 有效缓解了非凸几何结构引发的局部极小值问题，无需依赖外部全局规划阶段。<br>
◆ 数值仿真验证了所提方法能生成动力学有效的轨迹，完整满足走廊约束并可靠收敛到目标。该框架为城市空中交通中的复杂走廊规划问题提供了一种高效且自洽的解决方案。</details></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.24233">Quality-Adaptive Multi-UAV 3D Reconstruction with Sparse Workload Redistribution</a><details><summary>摘要</summary>本文针对多无人机协同三维重建中的在线协调难题,提出了一种质量自适应的去中心化决策策略,能够以用户指定的保真度构建三维地图。该方法通过将基于TSDF置信度的质量准则融入视点生成与信息增益估计,使生成的视点与期望的保真度目标保持一致。<br>
◆ 提出了基于TSDF置信度的质量导向准则,集成到视点生成和信息增益估计中,实现用户自定义保真度的三维重建。<br>
◆ 设计了两级协调机制:在视点评估中加入惩罚因子以鼓励无人机局部分散,避免重复探索。<br>
◆ 提出基于正则化聚类和最优任务分配的全局不平衡修正机制,仅在检测到相对于高信息区域的负载失衡时触发,实现稀疏的工作负载再分配。<br>
仿真结果表明,该方法在路径效率上优于当前最先进的无人机群探索方法,同时在覆盖率和精度方面获得了更高保真度的重建结果,且代码已开源。</details></td></tr>
<tr><td>2026.07.27</td><td><a href="https://arxiv.org/pdf/2607.23930">Bridging Reinforcement Learning and Optimal Control via Feasible Action Mapping</a><details><summary>摘要</summary>本文提出可行动作最优控制框架FAOC，将强化学习与最优控制融合以应对受约束动力系统的控制难题。该方法旨在同时满足复杂任务求解与递归可行性及安全约束的竞争性要求。<br>
◆ 设计了基于优化的可行动作映射算法，将RL智能体的抽象动作转换为状态相关的OCP可行参数集，严格保证动力学约束的满足<br>
◆ 抽象动作空间无需依赖专家或启发式设计，且OCP公式不受RL可行性保证能力的限制<br>
在机器人乒乓球实时运动规划任务中验证，FAOC在样本效率和闭环性能上均优于现有基线方法。</details></td></tr>
<tr><td>2026.07.26</td><td><a href="https://arxiv.org/pdf/2607.23867">BC-NMPC: Battery-Constrained NMPC with Propulsion Prediction and Replanning for High-Speed Flight</a><details><summary>摘要</summary>该论文针对高速敏捷飞行中无人机因电池放电导致最大可用推力下降、轨迹跟踪性能恶化的问题，提出了一种将电池与推进系统模型集成到非线性模型预测控制（NMPC）框架中的新方法BC-NMPC。该方法能够在控制过程中实时预测电压、消耗电流、功率和最大可用推力，从而主动规划推力衰减带来的影响。论文同时设计了一种基于推力极限演化的飞行中轨迹重规划算法，使无人机能够动态调整飞行路径以适应推力变化。<br>
◆ 在NMPC框架中集成电池与推进系统动力学模型，实现电压、电流、功率及最大推力的在线实时预测。<br>
◆ 显式建模电池放电引起的最大可用推力动态变化，将其纳入预测控制的约束条件中。<br>
◆ 提出基于实时推力极限演化的在线轨迹重规划算法，使控制器在飞行过程中动态调整参考轨迹。<br>
◆ 模型精度通过真实飞行实验验证，重规划算法通过仿真评估，在复杂障碍环境中实现跟踪RMSE降低6倍、飞行距离增加46%、飞行时间增加100%的显著性能提升。</details></td></tr>
<tr><td>2026.07.26</td><td><a href="https://arxiv.org/pdf/2607.23734">TRUAV: Distributed Multi-Agent Reinforcement Learning for Trajectory Planning and Routing Enhancement in UAV-Aided IoT-Enabled VANETs</a><details><summary>摘要</summary>本文针对城市环境下UAV辅助IoT车载自组网(VANETs)中的轨迹规划与路由增强问题,提出了基于独立表格Q学习的分布式多智能体强化学习框架TRUAV,旨在解决传统集中式方法因需全局状态聚合而难以适用于带宽和能量受限场景的难题。TRUAV的核心思想是每个UAV仅基于本地可观测信息(包括车辆密度、数据包队列状态及邻居UAV位置)进行自主决策,完全消除了全局状态交换的需求,具备良好的可扩展性和实用性。论文设计了一种受势位博弈启发的奖励机制,在鼓励智能体之间保持空间分布多样性的同时,综合考虑路由质量和能量消耗,实现轨迹规划与路由性能的联合优化。在包含200辆移动车辆的大规模城市仿真中,TRUAV的网络覆盖率和分组投递比与集中式深度强化学习方法相当,但在中继时延和能量效率方面表现更优。<br>
本文主要创新点如下:<br>
◆ 提出基于独立表格Q学习的分布式多智能体强化学习框架,实现UAV轨迹规划与路由增强的完全去中心化协同,无需全局网络状态信息交换,有效降低通信开销。<br>
◆ 设计势位博弈启发的奖励函数,兼顾空间分布多样性、路由感知定位和能量消耗,实现多目标联合优化,确保多智能体策略收敛至均衡。<br>
◆ 通过仅依赖本地观测(车辆密度、队列状态、邻居位置)即可获得与集中式深度强化学习相当的覆盖和投递性能,同时在时延与能耗方面表现更优,验证了轻量级表格方法的实用可行性。</details></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22409">Conformal Constraint Tightening for Chance-Constrained Motion Planning with Unknown Dynamics</a><details><summary>摘要</summary>本文针对具有未知动力学和近似名义模型的自主机器人运动规划问题，提出了一种基于共形预测的约束收紧方法，以在真实系统上获得概率性任务完成保证。核心思想是利用共形预测对名义模型与真实系统之间的轨迹偏差提供概率性界，并将机会约束问题转化为名义模型下的确定性收紧问题。<br>
◆创新点一：提出了与具体规划器无关的(planner-agnostic)约束收紧框架，能够方便地集成到多种现有运动规划算法中，具有良好的通用性。<br>
◆创新点二：基于共形预测理论给出了在规划问题分布上成立的轨迹偏差概率界，并理论证明了在名义模型下求解收紧问题等价于在真实系统上以规定概率满足原约束的充分条件。<br>
◆创新点三：通过理论分析和仿真实验验证了该方法的有效性，结果表明在保持概率保证的同时显著提升了任务完成率，相较于纯名义模型规划具有明显优势。</details></td></tr>
<tr><td>2026.07.24</td><td><a href="https://arxiv.org/pdf/2607.22166">Learning Spatiotemporal Decision Priors for Efficient Path Planning under Partial Observability</a><details><summary>摘要</summary>本文针对部分可观测性下路径规划效率低下的问题，提出了一种先验引导的学习框架ImiPath。该框架从演示轨迹中提炼可复用的时空决策先验，并将其作为基于经验的方向性启发式嵌入传统规划器，引导搜索朝向可靠且有潜力的区域推进，从而显著减少冗余节点扩展并缓解局部短视搜索问题。<br>
◆ 构建融合环境空间信息与历史轨迹时序信息的局部时空观测表征，统一编码局部感知与历史经验。<br>
◆ 设计时空注意力策略网络STAPNet，将局部观测表征高效转化为可迁移的决策先验。<br>
◆ 将决策先验作为方向性启发式嵌入异构规划器，实现对多种传统搜索算法的即插即用增强。<br>
◆ 在磁控微机器人平台上完成物理实验验证，证明了框架的实际部署能力与跨场景适应性。</details></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21341">Grasp, Handover, Rotate: Bimanual Object Reorientation via Compositional Diffusion and Energy-Based Optimization</a><details><summary>摘要</summary>本文针对双臂物体重定向任务中直接放置受限时难以兼顾多目标优化的难题，提出了BiCompoDiff框架，将抓取选择、交接、重抓取与运动规划在统一框架下联合求解。该方法结合预训练抓取扩散模型与基于能量的双臂规划模型，在反向扩散过程中通过梯度引导注入碰撞避免、轨迹平滑、可微分逆运动学、交接可行性与重抓取安全等多重约束，并利用退火MCMC采样在复合能量景观上精修抓取姿态。实验表明，该方法在多种仿真家庭场景中比基于采样的强基线方法成功率提升超过20%，轨迹平滑度提升最高达37%，且通过真实环境验证了良好的仿真到现实迁移能力。<br>
◆ 提出BiCompoDiff组合式扩散与能量优化框架，首次将抓取选择、交接、重抓取与运动规划进行端到端联合优化。<br>
◆ 设计基于能量的梯度引导机制，在反向扩散过程中融合碰撞、平滑性、交接可行性与重抓取安全性等多重约束。<br>
◆ 引入退火MCMC采样在复合能量景观上对抓取姿态进行后验精修，提升解的可行性与多样性。<br>
◆ 通过可微分逆运动学显式优化关节位移，实现显著的轨迹平滑性提升。<br>
◆ 框架具备良好的仿真到现实迁移能力，在真实场景中验证了鲁棒性。</details></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.21281">HGeo-TopoMap: Boosting Topological Mapping with Hierarchical Geometric Priors</a> · <a href="https://github.com/lynn-yu/HGeo-TopoMap">代码</a><details><summary>摘要</summary>本文针对自动驾驶拓扑建图中车道中心线因缺乏显式标识而难以检测的问题，提出了HGeo-TopoMap方法，通过显式先验地图与隐式空间关系分层提升拓扑建图性能。<br>
◆设计了几何自适应学习模块，对逆透视变换获得的道路结构地图进行离散化语义与空间特征编码，并结合先验掩码注意力机制选择性地聚焦于信息丰富的区域。<br>
◆提出了几何一致性学习模块，利用中心线的几何属性与空间关系，在几何感知解码器中将具有相同朝向的中心线实例特征进行对齐，从而强化空间一致性。<br>
该方法在OpenLane-V2数据集的中心线、车道段及鲁棒性基准上均取得显著提升，在标准与挑战性条件下均优于基线方法，展现出更强的鲁棒性。代码与模型权重已开源。</details></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.17521">GeoWorldAD: Geometry World Action Model for Autonomous Driving</a><details><summary>摘要</summary>本文提出GeoWorldAD，一种基于几何世界模型的自动驾驶动作决策框架，旨在解决现有视觉/视频动作模型缺乏显式几何约束和未来感知的问题。核心思路是将轨迹规划建立在以自车为中心的3D空间几何基础上，并利用潜在的未来几何令牌预测短时域场景演化，从而在安全避障与驾驶效率之间取得更好平衡。<br>
◆在以自车坐标系对齐的3D空间中进行轨迹规划，引入显式几何约束提升安全性。<br>
◆设计潜在未来几何令牌机制，预测周围交通参与者和自由空间的演化趋势，避免决策过于保守。<br>
◆提出渐进式多尺度几何聚合与迭代轨迹精炼策略，高效融合当前与未来几何信息。<br>
◆在NAVSIM v1和v2基准上取得最优性能，验证了显式3D几何建模和未来世界建模对自动驾驶安全与效率的有效性。</details></td></tr>
<tr><td>2026.07.23</td><td><a href="https://arxiv.org/pdf/2607.16619">SAGE: A Socially-Aware Generative Engine for Heterogeneous Multi-Agent Navigation</a><details><summary>摘要</summary>该论文提出SAGE，一种面向异构多智能体导航的社会感知生成引擎，旨在解决开放人机环境中不同动力学与角色参与者之间的安全合规导航难题。SAGE将机器人与周围实体表示为有向异构图，通过异构图变换器编码类型特定的非对称交互，并基于扩散生成模块联合建模实体未来轨迹与机器人规划。核心创新如下：<br>
◆ 构建异构图变换器HGT，显式建模不同类型智能体间的非对称交互关系，区分动力学、自主性与社会角色差异。<br>
◆ 采用基于扩散的生成模块，将多智能体轨迹预测与机器人规划统一在同一框架内联合推理。<br>
◆ 提出免训练的安全-社会能量引导机制，融合碰撞、运动学、任务进度与角色条件社会合规等可微分约束。<br>
◆ 引导机制支持显式调控安全-精度-任务权衡且无需重训，可扩展至最多20台机器人的团队规模。</details></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.20772">Socially Consistent Multi-Robot Navigation Using Decoupled Planning and Trajectory Coordination</a><details><summary>摘要</summary>本文针对人类中心环境中多机器人导航问题，提出了一种部分去中心化的社会一致性导航框架，通过解耦全局路径规划与轨迹协调来解决现有方法缺乏长期社会一致性和可预测性的不足。<br>
◆ 改进A*路径规划器，将宏观社会规范（如靠右行驶、保持距离等）嵌入代价函数，使生成的路径本身即符合社会预期，从源头提升机器人行为的可预测性。<br>
◆ 引入多机器人共享的&quot;社会图&quot;机制，机器人协作记录已建立的社会化路线，强制路径一致性并显著减少未来规划的计算开销。<br>
◆ 利用社会约束路径的涌现结构，将多机器人轨迹协调问题建模为混合整数凸规划（MICP），高效求解无冲突轨迹，并支持大规模机器人集群和动态任务分配。<br>
该方法通过在路径规划阶段就注入社会约束，从根本上简化了原本复杂的多机器人协调问题，实验表明生成的路径在安全、效率和社会合规性方面均表现优异。</details></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.20743">Self-Supervised Bio-Inspired Robotic Trajectory Planning with Obstacle Avoidance</a><details><summary>摘要</summary>本文针对机器人轨迹规划问题，提出了一种受神经科学启发的自监督学习框架，并在含障碍物的环境中进行了测试验证。该方法以正向模型和逆向模型作为内部监督信号，无需依赖专家演示或大规模探索，从而提升了样本效率和泛化能力。实验结果表明该方法的可行性，但同时也揭示出规划器倾向于&quot;利用&quot;而非真正学习前向-逆向模型所提供的学习信号。为解决这一问题，文章进一步提出了若干额外的训练策略与缓解方案并进行了评估。<br>
◆ 受神经科学启发的自监督学习框架，以前向与逆向模型作为内部监督机制，无需专家演示即可实现轨迹规划。<br>
◆ 将该框架扩展至含障碍物的环境，验证其在复杂场景下的可行性与泛化能力。<br>
◆ 识别出规划器对前向-逆向学习信号的&quot;利用&quot;倾向，并针对性地提出了改进的训练机制与缓解策略。</details></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.20352">Distributed Motion Planning with Safety Guarantees for Self-Reconfiguring Robotic Boats</a><details><summary>摘要</summary>本文针对水面自重构机器人艇队的形状组装与重构问题，提出了一种结合分布式模型预测控制（MPC）与控制屏障函数（CBFs）的混合规划框架。在给定目标形状与智能体分配的情况下，分布式MPC通过交替方向乘子法（ADMM）进行局部优化与信息交换，生成协调一致的轨迹；同时分布式CBF滤波器实时执行避碰约束，确保多艇之间的安全交互。论文的核心创新点如下：<br>
◆ 提出将分布式MPC与CBFs相融合的混合框架，兼顾轨迹预测优化与形式化安全保证，克服了底层非凸优化带来的局部极小值问题。<br>
◆ 设计基于ADMM的分布式MPC协同求解方法，使各智能体仅通过局部通信即可完成形状形成与重构任务。<br>
◆ 引入分布式CBF实时安全滤波器，在不破坏MPC可行性的前提下强制执行艇间避碰约束。<br>
◆ 通过25个智能体的仿真与4艘实物机器艇的实验，验证了框架在可扩展性与实际部署中的有效性。</details></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.20061">ReferTrack: Referring Then Tracking for Embodied Visual Tracking</a> · <a href="https://github.com/MedlarTea/referTrack">代码</a><details><summary>摘要</summary>ReferTrack针对具身视觉跟踪任务,提出&quot;先指代、再跟踪&quot;的范式,使用单台前向摄像头即可完成自然语言描述目标的持续追踪。该方法将目标识别与轨迹规划解耦,先从候选边界框中选定目标,再基于图像级的选择结果解码跟踪航点,从而避免了在抽象空间潜变量中难以监督的链式推理问题。<br>
◆ 引入滑动窗口队列存储历史选定的边界框,并通过时序-视角-边界框指示符(TVBI)令牌将几何特征注入视觉历史,以保留目标运动线索。<br>
◆ 构建Refer-QA数据集并联合训练,显著提升模型对指代性目标的选择能力。<br>
◆ 在EVT-Bench三个测试集上取得单目SOTA,成功率达89.4%、73.3%和74.1%,在重识别任务上匹配甚至超越多摄像头方法。<br>
◆ 成功在四足和人形机器人上完成真实环境部署,验证了仿真到现实的鲁棒迁移能力。</details></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.19971">Unified Prediction and Planning via Conflict-Aware Disjoint Parameter Training</a><details><summary>摘要</summary>本文针对拥挤环境中社会机器人导航的两个耦合任务——周围智能体运动预测与自车安全规划，提出了一种统一的紧凑型模型框架。其核心问题在于共享编码器中预测任务与规划任务因目标差异产生严重的表征冲突，导致模型难以针对各任务充分特化。作者将这一现象命名为&quot;技能冲突&quot;，即不同任务因参数区域重叠而相互竞争权重。<br>
◆ 本文首先识别并形式化&quot;技能冲突&quot;现象，揭示了统一多任务模型中任务间参数竞争导致性能下降的根本原因。<br>
◆ 提出基于模型合并的分布式参数训练框架DPT，通过分离各任务的关键参数区域后再合并，保留各任务核心能力的同时缓解冲突。<br>
◆ 发现稀疏合并策略优于全参数合并，仅整合各任务最具影响力的参数可避免相邻特征干扰并集中表征能力。<br>
◆ DPT可与多种现有合并方法并行使用，具备良好的通用性。<br>
在JRDB和JTA等标准人群导航基准上的实验表明，该框架在保障安全导航的同时显著提升资源受限边缘设备的部署效率，验证了方法的有效性与通用性。</details></td></tr>
<tr><td>2026.07.22</td><td><a href="https://arxiv.org/pdf/2607.19650">Remote ID Spoofing-Aware Trajectory Planning for Small Unmanned Aerial Systems</a><details><summary>摘要</summary>本文针对小型无人机系统在远程识别(RID)位置欺骗攻击下的安全飞行问题，提出了一种去中心化的欺骗感知轨迹规划框架。传统规划器默认RID广播信息可信，在遭受欺骗攻击时容易导致间隔丧失和空中相撞，而该方法将RID信息视为不可信数据，通过邻居飞行器的接收信号强度(RSS)测量来评估广播可信度并概率性定位欺骗源。其创新点包括：<br>
◆ 将RID广播视为不可信信息，结合物理层信号强度观测进行欺骗检测与概率性欺骗源定位<br>
◆ 利用机会约束规划将欺骗定位不确定性转化为风险有界的不安全区域<br>
◆ 将风险模型集成到基于马尔可夫决策过程(MDP)的单智能体规划器中，实现实时去中心化防撞<br>
◆ 在多机包裹配送仿真中显著降低近距空中相撞事件，同时保持适合实时执行的计算效率<br>
该框架在保障任务目标的同时提升了系统可扩展性，为无人机空域安全提供了新的解决方案。</details></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.19306">From Distances to Trajectories: Real-Time Signed Distance Function Mapping and Distance-Accelerated Motion Planning for UAVs</a><details><summary>摘要</summary>这篇论文针对无人机在杂乱环境中的自主飞行问题,提出将建图与运动规划围绕有符号距离场(SDF)这一统一表征进行协同设计,改变了两者作为独立阶段、依赖占据栅格的传统思路。<br>
◆ 在建图方面,提出Octree REsidual Network(OREN),将显式八叉树先验与隐式神经残差相结合,既能利用体素方法的高效性,又具备神经方法的精度与可微性,实现了从点云在线重建SDF。<br>
◆ 在规划方面,提出Bubble*搜索算法,利用距离信息生成最大无碰撞气泡,具备终止性、完备性和失败检测的形式化保证,通过气泡图显著减少碰撞检测次数,直接输出安全走廊用于轨迹优化。<br>
◆ 将OREN与Bubble*集成部署在四旋翼上,在未知室内环境实现了实时自主导航。<br>
实验表明OREN将SDF估计精度提升22%,Bubble*在约90米杂乱环境中的规划时间仅需1至3秒,而基线方法最多需要10秒。</details></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.19196">STL-GCS: A Planner-Controller Framework for Signal Temporal Logic via Graphs of Time-varying Convex Sets</a><details><summary>摘要</summary>本文针对凸谓词上的信号时序逻辑（STL）规范，提出统一的规划-控制框架STL-GCS，将高层时序任务与底层跟踪控制整合在同一凸集理论下。<br>
◆ 将STL任务编码为构型空间的时变凸集，并证明其前向不变性蕴含以给定鲁棒裕度满足规范，进而在时间-构型联合空间中与凸集图（GCS）框架融合，形成时空凸集上的最短路径规划。<br>
◆ 采用B样条参数化轨迹，使STL满足性、避障与平滑性约束在连续时间上得以高效表达与求解。<br>
◆ 在控制层复用同一时变凸集设计反馈控制器，使系统能在跟踪误差与模型失配下优先保证STL规范的满足。<br>
仿真与空间机器人平台的真实实验验证了该方法的有效性和工程实用性。</details></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.18855">Pose-Parameterized Motion Planning and CBF-QP Self-Collision Filtering for a Long-Reach Drilling Boom</a><details><summary>摘要</summary>本文针对Sandvik SB60长臂钻机的自主运动控制需求，提出了一种融合位姿参数化规划与胶囊型控制屏障函数二次规划(CBF-QP)的自碰撞规避方法。该方法采用固定的任务参数集，可自动生成路径点、绕行轨迹、时间参考和链式运动，无需针对每个目标重新调参。系统采用离线与在线相结合的两阶段架构：离线阶段使用23个杆段到身体区域距离筛选候选路径点，在线阶段在实测状态逆运动学中通过9个胶囊构成的全身模型和14组胶囊对约束来过滤关节速度。<br>
◆ 创新点一：将位姿参数化规划与胶囊型CBF-QP相结合，应用于长臂钻机的自主运动控制与自碰撞规避。<br>
◆ 创新点二：采用固定任务参数集生成路径点、绕行和时序参考，免去目标特定的参数重调。<br>
◆ 创新点三：构建九胶囊全身模型，将CBF-QP集成到实测状态逆运动学中实现关节速度的实时安全滤波。<br>
◆ 创新点四：通过23段杆-体距离离线筛选与14组胶囊约束在线过滤的协同设计，实现离线规划与在线执行的闭环防碰撞。<br>
◆ 创新点五：在Simscape Multibody仿真模型上对五目标定向受限与三目标全位姿两种钻孔任务进行大规模验证，实现零IK失败和毫米级位置精度。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.18060">RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning</a><details><summary>摘要</summary>针对长时序机器人任务需要多样化能力而单一策略难以可靠完成的问题，论文提出RoboHarness统一框架，将VLA、RL、TAMP等异构机器人控制系统封装为可复用的智能体技能。<br>
◆ 多模态执行记忆机制：通过积累跨策略执行轨迹，动态刻画各策略的能力边界与适用条件，实现能力感知的任务分解与路由。<br>
◆ Memory Bridge策略交接机制：检索下一策略相关执行轨迹，估计其分布内状态区域并引导机器人平稳过渡，避免联合重训练。<br>
◆ 通用兼容性：框架设计兼容导航策略、模型预测控制、世界-动作模型等多种策略类型，具备广泛适用性。<br>
在三个公开基准、500个定制任务和135次真实机器人实验中验证了零样本长时序规划与分布外鲁棒性的显著提升。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17898">Manifold-Guided Motion Planning for Tight Assemblies</a><details><summary>摘要</summary>本文针对刚体紧密装配运动规划问题，提出了一种基于关键流形引导的采样规划方法CMG-RRT。研究的核心观察是，在紧密装配任务中，可行解路径通常位于或接近&quot;关键流形&quot;——即配置空间中至少存在一个接触点的位姿集合。基于此，CMG-RRT通过层次化细分配置空间，将采样自适应地偏向关键流形的邻域，从而高效探索狭窄通道。<br>
◆ 创新点一：提出&quot;关键流形&quot;概念，将紧密装配问题中的可行路径结构化表征，揭示了接触构型在解空间中的核心地位。<br>
◆ 创新点二：设计层次细分采样偏置机制，使RRT在近乎零间隙的困难区域能够保持有效探索。<br>
◆ 创新点三：在标准间隙假设下证明算法具有概率完备性。<br>
◆ 创新点四：在多个旋转装配基准测试中实现100%成功率，并首次全自动求解Elk解缠绕难题。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17818">Task-Space Constrained Stochastic Trajectory Optimization for Time-Optimal Forestry Crane Motion Planning</a><details><summary>摘要</summary>本文针对自主林业起重机在液压泵流量约束下的高效避障时间最优运动规划问题，对现有的基于路径点的随机轨迹优化算法(VP-STO)进行了关键扩展。该方法的核心思想是将严格的末端关节空间约束替换为任务空间约束，从而联合优化轨迹与冗余自由度的末端构型。具体创新点如下：<br>
◆将固定末端关节构型约束松弛为任务空间约束，使规划器能够自适应调整末端构型以适应环境相关的运动与液压流量分配。<br>
◆通过构型空间分解对方法进行形式化描述，并针对林业起重机运动学推导出具体的可达性约束。<br>
◆实现了轨迹与冗余自由度末端构型的联合优化，显著提升了泵流量的均衡利用。<br>
实验结果表明，该方法在多个规划目标和路径点配置下平均缩短轨迹时长12-15%，并改善了泵流量利用效率。该方法已通过完整的原木装载循环在真实林业起重机上完成了实际部署验证，证明了其工程实用性。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17542">Finite-Time Curvature-Constrained Vector Field for Saturation-Free Motion Planning of Nonholonomic Robots</a><details><summary>摘要</summary>本文针对非完整移动机器人运动规划中曲率约束与执行器饱和难以兼顾的难题，提出了一种结合有限时间曲率受限向量场（FT-C2VF）与无饱和控制律的统一框架。该框架可根据任务目标实现有限时间收敛至目标位姿或周期穿越目标位姿。<br>
◆FT-C2VF通过互补增益设计，使积分曲线曲率连续、有界且随径向比单调递减，从向量场层面天然保证曲率约束，避免了传统方法依赖输入饱和的处理方式。<br>
◆所提控制律几乎全局C1光滑，无需雅可比信息即可跟踪FT-C2VF，并在理论层面确保控制输入始终在执行器限幅之内，实现真正意义上的无饱和跟踪。<br>
◆借助动力系统分析证明了目标平衡点的几乎全局有限时间稳定性，弥补了现有向量场方法仅能保证渐近收敛的不足。<br>
仿真与户外阿克曼转向车辆实验均验证了所提方法在跟踪精度、收敛速度及曲率平滑性方面优于代表性向量场方法，具有良好的工程实用性。</details></td></tr>
<tr><td>2026.07.20</td><td><a href="https://arxiv.org/pdf/2607.17476">Disturbance-Aware Flight for Aerial Robots in Narrow Space</a><details><summary>摘要</summary>针对四旋翼飞行器在狭窄空间内飞行面临的强气动扰动和空间受限问题，本文提出扰动感知规划与控制框架（DAPCF），将在线扰动估计融入规划与控制闭环。该框架依次通过双回路观测器实时估计扰动、利用扰动风险函数自适应调节参考速度，并通过基于电机动力学的非线性模型预测控制器实现扰动补偿下的鲁棒轨迹跟踪。<br>
◆双回路观测器基于里程计和电机转速实时估计六自由度扰动力与力矩。<br>
◆扰动风险函数根据扰动估计自适应调节规划器参考速度，扰动大时主动降速，扰动小时恢复速度。<br>
◆基于电机动力学的非线性模型预测控制器（MDNMPC）集成扰动补偿，显著提升扰动下的轨迹跟踪鲁棒性。<br>
实验表明，对角线长度仅0.39米的四旋翼可成功穿越宽度仅0.6米的直线、倾斜与弯曲隧道，在成功率和飞行效率上均超越人类飞行员。</details></td></tr>
<tr><td>2026.07.19</td><td><a href="https://arxiv.org/pdf/2607.17085">Planning for Mission Efficiency, Robustness, and Resilience for Unmanned Autonomous Systems (UASs) in Contested Environments</a><details><summary>摘要</summary>本文针对无人机集群在对抗性环境下的路径规划问题，研究了任务效率、鲁棒性和恢复力的综合优化。传统路径规划多关注效率指标，而本文创新性地将鲁棒性（抵御中断能力）和恢复力（中断后恢复能力）显式纳入规划框架。针对异构威胁环境下的区域覆盖任务，提出了允许无人机在航点位置重叠以及动态任务自适应调整的策略。<br>
◆ 在路径规划中引入鲁棒性与恢复力维度，弥补了现有研究仅关注效率的不足<br>
◆ 提出航点重叠分配机制，使多架无人机能够协同覆盖关键区域，增强抗干扰能力<br>
◆ 设计动态任务自适应策略，使系统在中断后能够实时调整路径以恢复任务执行<br>
◆ 在异构威胁场景下系统比较了效率型、鲁棒型、恢复力型三种策略的成败概率<br>
实验结果表明，鲁棒型策略显著优于纯效率型策略，而恢复力型策略在三者中表现最佳，为未来无人机任务规划中显式整合鲁棒性与恢复力提供了有前景的研究方向。</details></td></tr>
<tr><td>2026.07.18</td><td><a href="https://arxiv.org/pdf/2607.16614">An Indoor Navigation System for the Visually Impaired based on UWB Positioning and D* Lite Path Planning Algorithm</a><details><summary>摘要</summary>本文针对视障人士在室内复杂环境中的导航难题，提出了一种基于超宽带（UWB）定位技术与D* Lite路径规划算法相结合的室内导航系统。该系统利用UWB传感器在GPS信号缺失的室内环境中实现高精度定位，解决了传统定位技术精度不足的问题。D* Lite算法的引入使系统能够根据环境变化快速重规划路径，有效应对动态障碍物，显著提升了导航的实时性和灵活性。实验结果表明，该系统运行可靠、延迟低，能够为视障用户在复杂室内空间中的安全通行提供有力保障。<br>
◆ 采用UWB超宽带技术实现室内高精度定位，克服了GPS信号不可用环境下传统定位手段精度受限的问题。<br>
◆ 引入D* Lite增量式路径规划算法，支持动态环境下的快速路径重规划，显著提升对动态障碍物的响应能力。<br>
◆ 将UWB定位与D* Lite算法深度融合，构建了低延迟、高可靠的视障人士室内导航完整解决方案。<br>
◆ 系统设计兼顾安全性与灵活性，验证了在复杂室内场景中辅助视障用户独立通行的实用价值。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.16508">Differentiable Reinforcement Learning for Path Tracking by an Agile Fish-Like Robot</a><details><summary>摘要</summary>本文针对类鱼机器人流体-结构相互作用难以精确建模、非线性欠驱动动力学控制困难的问题，提出了一种基于可微强化学习的路径跟踪方法。研究团队首先开发了一个计算高效的类鱼机器人运动仿真平台，弥补了现有仿真环境在速度与精度上的不足。在此基础上，方法将PID控制与可微强化学习相结合，通过时间反向传播和课程学习策略训练PID的可变增益，实现了运动控制与路径跟踪的端到端优化。最终，该方法成功实现了从仿真到真实物理平台的策略迁移，实验结果与仿真表现出良好的一致性，验证了所提方法的有效性和实用性。<br>
◆ 开发了适用于类鱼机器人的高效近似仿真平台，解决了流体-结构相互作用难以精确建模且计算开销大的难题。<br>
◆ 将传统PID控制与可微强化学习相结合，通过时间反向传播端到端优化PID可变增益，兼具经典控制的稳定性与学习的适应性。<br>
◆ 采用课程学习策略对控制策略进行训练，提高了训练的收敛速度与最终性能。<br>
◆ 实现了仿真到真实平台的无缝策略迁移，物理实验与仿真结果高度吻合，证明了方法的实用价值。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.16421">When to Plan: Learning to Select Between Reactive Control and Deliberative Planning</a><details><summary>摘要</summary>本文研究人工智能体如何在快速反应式决策和慢速审慎规划之间进行切换，即元推理能力的学习问题。作者将反应式决策建模为直接从状态映射到动作的策略，而将基于模型的决策时规划作为补充手段，二者各有优劣。<br>
◆ 提出一种基于强化学习的元推理策略训练方法，通过条件化反应式策略的不确定性分数来动态分配计算资源，使智能体能够预测何时需要调用规划。<br>
◆ 在运动规划和导航环境中验证了该方法的有效性，表明元智能体能够学习判断反应式策略何时足够好、何时需要决策时规划。<br>
◆ 随着反应式策略性能的提升，元智能体能够自适应地逐渐转向完全反应式控制，体现出灵活的计算分配机制。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.15969">Vessel Trajectory Prediction using COLREGs-aware Optimal Planning</a><details><summary>摘要</summary>本文提出了一种基于最优规划的船舶轨迹预测方法，核心思想是将预测问题转化为从每艘周围船舶视角出发的序列轨迹规划任务。该方法分两步执行：首先利用A*搜索在考虑静态障碍物的前提下生成可行的初始轨迹作为热启动，随后通过数值优化器对该轨迹进行精细调整以确保符合国际海上避碰规则（COLREGs）。与基于学习的预测方法相比，本方法仅需输入周围船舶的当前位置、速度以及预期目的地（这些信息均可从AIS消息中直接获取），无需依赖长时段的历史观测数据，因此能够实现更快速的预测响应。论文还基于真实AIS数据构建了多种实际海上场景对所提方法进行了验证。整体而言，该工作将避碰规则显式嵌入到优化规划框架中，兼顾了物理可行性与规则合规性。<br>
◆ 创新点一：采用A*搜索与数值优化相结合的两阶段框架，先快速生成避开静态障碍的初始轨迹，再通过优化保证COLREGs合规。<br>
◆ 创新点二：将轨迹预测重新建模为从每艘周围船舶视角出发的序列规划问题，使多船交互场景下的预测更加合理。<br>
◆ 创新点三：仅依赖AIS消息中的当前位置、速度与目的地信息即可完成预测，无需长时历史数据，显著提升预测速度。<br>
◆ 创新点四：在真实AIS数据构建的实际场景上对方法进行了实证验证，增强了方法的实用性与可信度。</details></td></tr>
<tr><td>2026.07.17</td><td><a href="https://arxiv.org/pdf/2607.13154">Worlds in One Demo: A Synthetic Data Engine for Learning Open-World Mobile Manipulation</a><details><summary>摘要</summary>本文针对开放世界移动操作策略学习所需海量数据的问题,提出了WANDA系统,通过单个真实演示即可扩展出大量多样化训练数据,显著降低了数据采集成本。核心思路是先从源RGBD观测中重建高斯泼溅背景和机器人-物体交互轨迹作为世界基底,再通过对接触丰富的交互片段进行空间重排与全身运动规划,链式生成全新轨迹。论文还提出纠正式状态扩展技术增强长时序鲁棒性,并利用日常照片生成多样化3D世界以实现跨环境泛化,最终通过渲染网格与高斯泼溅背景合成实现照片级真实观测。<br>
◆提出基于单个演示的可扩展合成数据引擎WANDA,通过空间重排接触片段和全身运动规划实现轨迹自动扩展<br>
◆设计纠正式状态扩展方法,在不同阶段增加机器人与物体状态多样性以提升长时序鲁棒性<br>
◆利用日常照片生成多样化3D世界背景,实现跨环境场景泛化<br>
◆结合高斯泼溅背景与渲染网格实现照片级真实观测合成<br>
◆天然支持跨形态数据生成,可在形态不同的移动机械臂上零样本部署...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.15508">Multi-Objective Kinodynamic Motion Planning with Asymptotic Pareto Optimality</a><details><summary>摘要</summary>本文研究运动学动力学约束下的多目标运动规划问题,系统涵盖字典序优化、约束优化与Pareto前沿优化三类问题。研究首先证明传统代价标量化方法在连续域系统中难以保证正确性,进而提出基于稳定稀疏RRT的统一算法框架,核心是用局部Pareto最优代表集替代单一代表节点,并衍生出lexSST、coSST和poSST三种具体算法,辅以完整性与渐近最优性证明及大量仿真实验。<br>
◆ 揭示代价标量化方法在连续域多目标运动规划中的理论局限性<br>
◆ 提出统一的SST扩展框架,引入局部Pareto最优代表集结构<br>
◆ 针对三类问题分别设计lexSST、coSST、poSST三种具体算法<br>
◆ 提供算法完整性与渐近最优性的严格理论保证<br>
◆ 通过广泛仿真实验验证所提方法的实用性与有效性...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.15182">Stigmergic Graph Memory: An Environment-Aware Approach for Many-to-Many Multi-Agent Pickup and Delivery</a><details><summary>摘要</summary>本文针对自动化履约仓库中多对多多智能体取送货（MAPD）问题，提出了一种基于环境感知的方法Stigmergic Graph Memory（SGM）。现有图引导方法主要在目标确定后影响路径规划，而请求的端点选择缺乏对近期交通状况的感知。SGM作为一层有界的衰减记忆层，在仓库节点和有向边上记录近期执行信号，用于对可行端点和路径偏好进行排序，同时不改变碰撞约束或规划器的有效性。<br>
◆提出在规划器外部维护一个有界、衰减的记忆层，将环境反馈编码为节点和边上的执行信号，使记忆随时间自然淡化并控制资源占用。<br>
◆将记忆机制与碰撞规划解耦，仅在端点选择和路径偏好排序阶段利用记忆，不破坏原规划器的可行性与完备性。<br>
◆在五种仓库布局、三种负载、每种条件下25个随机种子的全面实验中，在全部15种地图-负载组合上均优于重构的多对多分配基线，配对吞吐量提升达20.5%至36.7%。<br>
该工作表明近期执行记忆可通过塑形哪些可行目标进入规划器来提升吞吐，而不仅限于优化既定目标间的行进方式。</details></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.15129">Catch, Throw, Repeat: Planning for Human-Robot Partner Juggling</a><details><summary>摘要</summary>本文针对人机动态物体交换这一难题,聚焦于人机协作抛接球任务,提出了一种实时规划与控制架构,使机器人能够与人类伙伴完成多球同步抛接。系统的核心在于将预测性球体追踪、基于多重打靶法的自适应在线轨迹优化以及基于状态机的协调逻辑有机结合,实现了对人类动作不确定性的鲁棒适应。<br>
◆ 基于多重打靶法的自适应在线轨迹优化,能够实时预测并调整机器人的接球与抛球动作,确保在人类运动存在变异性时仍保持同步<br>
◆ 基于状态机的多球协调逻辑,实现了多球级联模式下的任务切换与节奏控制,支持机器人与人类共享三球级联<br>
◆ 集成预测性球体追踪与反馈控制,显著提升了系统在感知、时机和接触交互不确定性下的可靠性<br>
在8名不同水平参与者(从初学者到专家)的用户研究中,所有参与者在10分钟内均超过此前公开报道的最佳成绩,其中一人将共享三球级联接球的连续记录提升5倍至20次,另一人在单球回传任务中实现了40次连续接球的100%成功率,充分验证了该架构在真实人机协作中的有效性。</details></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14725">BridgeFlow: Fast and Robust SE(2)-Equivariant Motion Planning with Flow Matching</a><details><summary>摘要</summary>BridgeFlow提出了一种快速且严格SE(2)等变的生成式运动规划框架,旨在解决现有学习型规划器在等变性与推理速度之间的两难困境。该方法通过轻量级的任务中心化规范化模块实现精确的空间等变性,无需依赖计算昂贵的专用等变网络,即可使用标准架构完成泛化。<br>
◆ 设计了任务中心化规范化模块(task-centric canonicalization),以轻量化方式实现严格SE(2)等变性,使标准网络架构即可获得空间泛化能力。<br>
◆ 采用布朗桥信息先验与上下文感知小批量最优传输相结合,构建拉直化的向量场,最小化传输成本并稳定训练过程。<br>
◆ 引入无分类器引导(Classifier-Free Guidance)显式嵌入环境感知,提升轨迹生成对复杂环境的适应性。<br>
◆ 在密集2D环境与7自由度Franka机械臂上的实验表明,推理速度提升最高达15倍,有效轨迹率比现有最优扩散基线提高2倍,并能稳健泛化到完全未见过的环境与任意空间变换。</details></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14507">DRIFT: Drift and Aggregation for Motion Planning</a><details><summary>摘要</summary>DRIFT是一种用于端到端轨迹规划的固定深度规划器，针对多假设行为表达与单一可执行轨迹输出的矛盾问题提出解决方案。论文的核心在于将紧凑轨迹潜在空间中的一步漂移生成与场景感知的提议聚合相结合，实现高效的多假设运动规划。<br>
◆ 一步漂移潜在空间生成：DRIFT解码器基于预训练视觉编码器特征，单次批量生成48个提议特征（32个α=0.5、16个α=0.9），无需迭代采样，实现高效并行推理。<br>
◆ 轻量级聚合头设计：聚合头直接融合提议特征与场景、导航及自车状态信息，无需轨迹级质量标签即可预测最终轨迹，简化训练流程。<br>
◆ 地图边界正则化器：利用可行驶区域多边形对路点施加惩罚，鼓励规划轨迹贴合可行驶边界，提升合规性。<br>
◆ 在NAVSIM navtest基准上达到89.6 PDMS与90.4 EPDMS，提议生成与聚合模块在RTX 4090上仅需10.82毫秒，全模型推理66.43毫秒，验证了多假设规划的高效可行性。</details></td></tr>
<tr><td>2026.07.16</td><td><a href="https://arxiv.org/pdf/2607.14455">Motion Planning with Model-Based Diffusion via Constraint Optimization and Adaptive Scheduling</a><details><summary>摘要</summary>该论文提出MD-COAS方法,用于解决高度非凸约束环境下的单机器人运动规划问题。该方法基于模型扩散框架,将运动规划重新建模为轨迹优化问题,通过已知动力学模型解析估计得分函数来引导扩散去噪过程,从而无需示教学习即可生成低代价且满足约束的轨迹。针对现有方法在安全约束处理上的不足,论文提出了两项核心创新:<br>
◆将非精确增广拉格朗日方法(iALM)的软扩散先验与基于凸可行集(CFS)的硬投影算子统一到同一框架中,实现软硬约束的协同优化;<br>
◆提出自适应调度机制,将安全约束执行强度与扩散调度过程联合优化,使约束强度能够随扩散进程动态调整。在随机生成的二维非凸环境基准和七自由度机械臂避障任务上的实验表明,该方法在安全性、成功率、收敛速度和最终代价方面均优于现有基线规划器。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.14245">Information-Theoretic Adaptive Cooling for Deterministic MPPI via Entropy Feedback</a><details><summary>摘要</summary>本文研究确定性模型预测路径积分(MPPI)控制中的温度冷却调度问题,传统方法依赖预设的开环冷却方案,效率与鲁棒性受限。为此,本文提出一种基于信息论的自适应冷却框架ITAC,利用重要性权重的香农熵作为在线反馈信号来动态调节温度,实现权重分散时快速推进、权重集中时谨慎冷却。<br>
◆核心创新是提出以重要性权重熵为反馈信号的自适应冷却机制,替代传统的开环冷却方案,使冷却速率能够响应当前采样状态。<br>
◆证明了ITAC方案的渐近收敛性,并推导出关键熵阈值,形成光滑屏障以防止重要性权重过早退化。<br>
◆在非光滑信号时序逻辑运动规划任务上的实验验证表明,该方法在保持MPPI无导数特性的同时,显著提高了采样效率并实现了相比现有基线更快的收敛速度。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13926">S-squared-VLA: Decoupling Semantic and Spatial Streams in Vision-Language-Action Models for Autonomous Driving</a><details><summary>摘要</summary>该论文针对自动驾驶VLA模型中语义-物理鸿沟及空间表征塌缩问题，提出S-squared-VLA框架，显式解耦语义与空间两条流，以解决统一策略中细粒度空间几何先验被不可逆破坏的瓶颈。<br>
◆ 语义流采用层次化桥接机制，从VLM中提取多尺度特征用于高层驾驶意图推理，保持了语言模型的语义理解能力<br>
◆ 空间流绕过自回归语言瓶颈，直接保留视觉编码器的未压缩空间特征，并通过辅助感知监督任务显式注入丰富几何先验<br>
◆ 双流规划适配器利用级联注意力机制融合高层语义意图与精确空间约束，实现连续轨迹的精准输出<br>
在NAVSIM闭环基准测试中，该方法在纯监督微调设置下取得87.1的PDMS分数和98.4的最高无碰撞率，刷新了VLA模型在该任务上的SOTA。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13853">Merging Reaction to Cognition: A Hybrid Cognitive Strategy for Odour Source Localisation in Natural Environments</a><details><summary>摘要</summary>针对自然湍流环境下气味源定位难题，本文提出了一种融合反应式行为与认知信念规划的新型混合策略。该方法在认知框架基础上，通过检测触发的切换机制，形式化地实现了横风探索与趋源运动之间的过渡，优先考虑源邻近性而非单纯的信息增益。<br>
◆ 创新点一：突破传统生物启发式与认知式方法的二元对立，将反应式行为显式嵌入信念驱动的运动规划中，形成统一的混合策略框架。<br>
◆ 创新点二：设计检测触发的状态切换机制，理论依据来源于马尔可夫链分析所揭示的检测后趋源运动概率显著提升的规律。<br>
◆ 创新点三：行为参数直接从信念度量推导，具备自适应反应能力，无需针对特定场景进行人工调参。<br>
◆ 创新点四：在三种湍流仿真条件及葡萄牙蒙德戈河自主水面艇实地实验中均得到验证，行进距离减少最高达50%，成功率86%，平均定位误差仅3.2米。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13789">Dynamical Vehicle Orienteering Problem for Multi-Rotor Unmanned Aerial Vehicles</a><details><summary>摘要</summary>本文针对多旋翼无人机的飞行规划问题，提出了动力学车辆定向问题（DVOP），将经典定向问题（OP）推广到同时考虑外部力与车辆主动力的三维点质量模型（PMM）场景，约束包括最大速度、最大加速度及重力加速度，并以最大飞行时间作为旅行预算。核心贡献在于将奖励最大化与时间最优轨迹规划耦合求解，避免了传统图问题简化带来的建模失真。<br>
◆ 提出了一种新的问题建模DVOP，将车辆动力学（速度、加速度、重力约束）显式纳入定向问题。<br>
◆ 设计了基于分支定界（BnB）的精确求解框架，融合非线性规划（NLP）与混合整数线性规划（MILP），其中MILP通过目标三元组的时间最优轨迹基元构建紧致奖励上界。<br>
◆ 提出基于大邻域搜索（LNS）的元启发式方法，利用受限推力分解快速计算高质量PMM轨迹，为BnB提供初始奖励界并扩展问题规模可解性。<br>
◆ 在基准实例上较运动学定向问题最优解最高提升37%，并通过真实多旋翼无人机部署验证了所提轨迹的工程可行性。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13626">Unifying Decision-Making and Trajectory-Planning in Unsignalized Intersections Using Time-Varying Potential Fields</a><details><summary>摘要</summary>本文针对无信号交叉路口场景，提出了一种将决策与轨迹规划统一处理的自动驾驶框架。该方法将时变人工势场融入有限时域最优控制问题，借助短时域运动预测与专门的冲突区占用系数刻画碰撞风险，从而在统一的优化框架内同步完成通行决策与轨迹生成。仿真结果在多车交通场景中验证了所提方法能够输出可行且安全的参考轨迹。<br>
主要创新点如下：<br>
◆ 提出时变人工势场与有限时域最优控制相结合的方法，将决策与轨迹规划统一在同一优化框架中，消除了传统分层架构中两者衔接的时序与一致性问题。<br>
◆ 引入冲突区占用系数，对车辆在交叉口内部冲突区域的占用状态进行量化，使势场能够显式表征交叉口特有的空间冲突风险。<br>
◆ 将短时域运动预测嵌入最优控制过程，使控制器能够前瞻性地评估他车行为变化，从而提升复杂多车交互场景下的安全性与适应性。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13510">Influence of Magnetospheric Plasma Environment on Surface Charging of the Lunar South Pole</a><details><summary>摘要</summary>本文针对月球南极表面充电问题，构建了基于LRO/LOLA高程数据的高保真地形模型(86°S–90°S)，并采用有限元–BP神经网络耦合方法，结合月球相位依赖的太阳风与地球磁层等离子体参数，模拟了半个轨道周期内的表面充电演化过程。<br>
◆ 首次将高保真南极地形与动态磁层等离子环境相结合，系统揭示了地形遮蔽效应对表面电势分布的调控规律。<br>
◆ 提出有限元与BP神经网络的耦合计算方案，提升了复杂地形下充电模拟的精度与效率。<br>
◆ 阐明了月球穿越磁层不同区域时表面电势与电场的变化特征，发现从太阳风到等离子体片过程中电势降低、电场增强的总体趋势。<br>
◆ 发现仅在等离子体片相邻的磁尾瓣区出现电势短暂回升和电场减弱现象，等离子体片内电势最低可达约-1000 V，峰值电场约5 V/m。<br>
◆ 识别出风向上游地形带高电势、背风屏蔽区低电势的分布模式，指出环形山背风壁上下游及坑底–坑壁交界处存在显著电场增强。<br>
研究成果可为月面着陆点选择、巡视器路径规划及设备静电防护提供重要参考。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13478">VAMP-MR: Vector-Accelerated Motion Planning and Execution for Multi-Robot-Arms</a> · <a href="https://vamp-mr.github.io/vamp-mr">代码</a><details><summary>摘要</summary>这篇论文针对多机械臂运动规划中计算效率低、难以实时部署的关键难题，提出了一套名为VAMP-MR的向量加速运动规划系统。核心思路是将经典规划算法与基于CPU SIMD指令的向量化碰撞检测技术相结合，从根本上加速规划过程中的主要瓶颈环节。<br>
◆ 设计了一套新的多机械臂运动规划器套件，能够实现近实时的无碰撞运动生成，适用于安全执行的多臂制造任务。<br>
◆ 引入基于CPU SIMD指令的向量化碰撞检测技术，显著提升了碰撞检查这一核心瓶颈步骤的执行效率。<br>
◆ 在多臂操作任务的运动规划与执行后处理阶段均实现了最高达两个数量级的加速比，大幅提升了系统整体性能。<br>
◆ 采用经典规划算法与向量化加速相结合的方法，在保证运动质量的同时兼顾了实时性与可部署性。<br>
◆ 开源了完整实现代码，降低了多机械臂规划与操作研究的门槛，促进了相关领域的科研与应用发展。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.13354">A Hybrid Sampling-Based Trajectory Planner with Game-Theoretic Guidance for Autonomous Racing</a><details><summary>摘要</summary>该论文针对自动驾驶赛车场景中车辆极限动力学与多智能体战略决策难以兼顾的问题，提出了一种融合博弈论引导与采样规划器的混合轨迹规划架构。基于α-势能博弈框架，研究者利用离线学习的势能函数建模多智能体交互，并通过在线梯度优化动态调整交互参数，生成&quot;交互参考路径&quot;，再将其作为动态代价偏置注入高频采样规划器中，从而在保持计算效率的同时实现战略性行为。<br>
核心贡献与创新点如下：<br>
◆ 提出了一种博弈论与采样规划器深度融合的混合架构，将战略交互推理与鲁棒轨迹生成相结合，规避了完整动态博弈求解的高计算负担。<br>
◆ 引入基于离线学习的势能函数来刻画多智能体交互，并设计在线梯度优化机制动态精化交互参数，生成&quot;交互参考路径&quot;。<br>
◆ 将交互参考路径作为动态代价偏置嵌入采样规划器，使车辆能够在不求解完整博弈的前提下展现阻挡等防御性策略行为。<br>
◆ 在Yas Marina赛道的高保真仿真中验证了该方法，结果表明其能有效激发博弈驱动的战略性行为，同时满足高频实时规划的计算需求。</details></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12732">Globalized Constrained Stein Variational Inference for Diverse Feasible Robot Motion Planning</a><details><summary>摘要</summary>本文针对机器人运动规划中多模态采样的难题,提出了一种约束型Stein变分推理方法SteinSQP,能够在严格满足碰撞避免、关节限制、接触条件和动力学一致性等硬约束的同时,生成多样化且低成本的运动轨迹集合。传统的概率规划方法难以同时兼顾多样性和可行性,而SteinSQP通过将约束直接嵌入到核空间中的序列二次规划(SQP)子问题,使粒子群在演化过程中始终保持可行。<br>
◆ 将约束条件嵌入到Stein变分推理的核空间SQP子问题中,提出Stein-Newton子问题的约束变分推断框架,确保采样过程中每个粒子都满足硬约束。<br>
◆ 设计了GPU友好的无矩阵原始-对偶求解算法,通过批量并行更新实现粒子集的高效同步演化,显著提升大规模机器人的计算效率。<br>
◆ 提出基于集合层面的价值函数,联合平衡目标值、约束违反和粒子多样性,实现方法的全局化收敛,避免陷入局部可行解。<br>
◆ 在五个约束运动规划任务上的实验表明,SteinSQP相比一阶约束Stein方法和串行多启动非线性规划,具有更快的迭代收敛速度、更高的粒子可行性,并在机器人级复杂任务上实现更快的批量求解时间。</details></td></tr>
<tr><td>2026.07.14</td><td><a href="https://arxiv.org/pdf/2607.12423">Model-Based Diffusion Optimal Control for Multi-Robot Motion Planning</a><details><summary>摘要</summary>本文提出了一种名为MDOC（Model-Based Diffusion Optimal Control）的模型驱动扩散最优控制方法，用于解决连续环境中多机器人运动规划问题。针对现有基于扩散模型的方法依赖大量演示数据、难以严格保证动力学可行性和安全性约束的局限，MDOC通过将已知动力学模型与受控制屏障函数（CBF）约束的投影机制相结合，在无需任何训练数据的前提下高效生成动态可行且安全无碰撞的轨迹。该方法通过冲突基搜索（CBS）自然地扩展到多机器人协同规划场景，显著缓解了联合轨迹空间的组合爆炸问题。实验结果表明，MDOC在采样效率、轨迹几何平滑性、规划成功率以及计算时间方面均优于代表性基线方法。<br>
主要创新点如下：<br>
◆ 提出无需演示数据的模型驱动扩散规划框架，利用已知动力学模型生成动态可行轨迹，克服了数据驱动的扩散方法对大规模数据集的依赖。<br>
◆ 设计了基于控制屏障函数（CBF）约束投影的安全机制，在扩散采样过程中严格保证硬安全约束的满足。<br>
◆ 将安全机制与冲突基搜索（CBS）相结合，使该方法能够自然地扩展到多机器人规划场景。<br>
◆ 在多项仿真实验中综合优于基线方法，体现在采样效率、平滑性、成功率以及计算时间上的全面提升。</details></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11657">Trajectory Planning and Certification for 3-DOF Robot Manipulators Using Real Quantifier Elimination Based on Comprehensive Gröbner Systems</a><details><summary>摘要</summary>本文针对3自由度机械臂的轨迹规划与解的认证问题，提出了一种基于Comprehensive Gröbner Systems的实量词消去（CGS-QE）算法及其实现。该方法的核心思路是将末端执行器坐标作为参数，计算参数化系统的CGS，从而避免了沿轨迹逐点重复计算Gröbner基的耗时操作。在轨迹规划阶段，通过一次CGS计算即可高效求解逆运动学问题；在解认证阶段，CGS-QE方法能够严格证明沿直线段或三次自然样条轨迹的任意点都存在逆运动学解。该算法在计算机代数系统Risa/Asir中实现，兼具代数严格性与计算效率。<br>
◆将末端执行器坐标作为参数，通过计算一次Comprehensive Gröbner System替代沿轨迹逐点重复计算Gröbner基，显著提升轨迹规划效率。<br>
◆基于CGS-QE方法实现逆运动学解的严格数学认证，确保沿直线段或三次自然样条轨迹的任意点均存在有效解。<br>
◆在Risa/Asir计算机代数系统中完成完整算法实现，为机械臂轨迹规划提供了兼顾代数严谨性与实用性的工具。</details></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11442">Velocity Scheduled Flow Matching</a><details><summary>摘要</summary>本文提出速度调度流匹配（VSFM），核心思想是将传统流匹配中恒定的条件速度目标 x1-x0 替换为可调的速度剖面 v(t)(x1-x0)，其中 v(t) 为满足归一化条件的非负函数。研究选取了六种来自运动规划的剖面进行分析。<br>
◆ 在推理阶段，预训练的线性流匹配模型无需重新训练，仅通过在非均匀 τ 网格上积分 ODE 即可切换任意剖面，CIFAR-10 上 FID 最多降低 19.8%。<br>
◆ 在训练阶段采用刹车剖面从头训练，在 4 NFE 条件下进一步降低 FID 达 17.4%。<br>
◆ 上述增益均可由欧拉积分器在诱导网格上的局部截断误差理论统一解释。<br>
◆ 该方法将采样精度问题转化为离散化策略选择，兼具灵活性与零额外成本的优势。</details></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11386">From Sketch Prior to Trajectories: A Mission-Oriented Coordinated Navigation Framework for Indoor UAV Swarm</a><details><summary>摘要</summary>本文针对室内无人机集群任务导向的协同导航问题，提出了一种利用草图先验的协同导航框架。核心思路是观察到室内任务多在固定高度层执行，将任务级区域转移视为平面连接性问题。<br>
◆ 利用草图先验（楼层平面图、CAD布局等）指导多无人机室内任务，提出任务导向的可通行性表征方法，通过在线观测进行拓扑对齐，将先验与实时感知融合。<br>
◆ 提出分层2D-3D协同导航框架：2D引导路径规划生成任务导向的引导路径，3D轨迹优化基于引导路径生成动力学可行且无碰撞的轨迹。<br>
◆ 框架支持通信可用与通信丢失两种条件下的协同导航，增强了系统的鲁棒性。<br>
◆ 通过多楼层仿真验证了系统对分层室内结构的可扩展性，并在实际多房间室内环境中进行了实验验证。<br>
该工作将先验知识、拓扑对齐、分层规划有机结合，为室内无人机集群执行巡检、巡逻、物流等任务提供了完整的解决方案。</details></td></tr>
<tr><td>2026.07.13</td><td><a href="https://arxiv.org/pdf/2607.11340">CR-Solver: GPU-Accelerated Kinematics Solver for Tendon-driven Continuum Robots</a><details><summary>摘要</summary>针对现有运动规划库多基于刚体假设、难以适用于连续体机器人的问题，本文提出了CR-Solver，一种基于优化的两阶段运动生成求解器，专门面向腱驱动连续体机器人。该方法将逆运动学、路径跟随和轨迹规划统一在同一约束非线性优化框架内，避免了多模块拼接带来的误差传递和接口不一致问题。<br>
◆ 创新点：在一个统一的约束非线性优化框架中同时完成逆运动学、路径跟随与轨迹规划，替代了传统分散的多模块方法。<br>
◆ 创新点：基于GPU并行加速优化求解过程，相较传统CPU求解器获得显著速度提升。<br>
◆ 创新点：在三项任务上系统验证，成功率持续高于95%，并保持毫米级定位精度。<br>
◆ 创新点：采用纯Python实现并开源，降低了连续体机器人高性能运动规划的使用门槛与扩展成本。</details></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.10649">Coverage Path Planning: Classical Foundations, Recent Advances, and Future Directions</a><details><summary>摘要</summary>本文是一篇关于覆盖路径规划（CPP）的综合性综述，回顾了125篇代表性文献，系统梳理了该领域从经典方法到最新研究的演变脉络。作者将CPP方法归纳为六大类别：单机器人CPP、多机器人CPP、三维CPP、约束型CPP、基于学习的CPP以及视觉CPP，并对每类方法的规划公式、代表性算法、优势与局限性进行了深入分析。<br>
◆ 提出了基于环境知识、工作空间几何、机器人约束、感知目标和协调需求的多维度分类分析框架<br>
◆ 系统性地将传统经典方法与2015至2026年间的前沿研究相结合，揭示CPP从二维单机器人到复杂三维、多智能体及学习驱动范式的演进规律<br>
◆ 首次全面涵盖视觉覆盖、平台约束覆盖等新兴方向，填补了现有综述在视觉与约束场景方面的空白<br>
◆ 指出了可扩展在线规划、多机器人协调、3D与视觉覆盖、统一平台约束与资源感知覆盖以及学习增强覆盖等未来开放挑战，为后续研究指明方向。</details></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.10630">World Models as Adversaries: Multi-Agent Self-Play Fine-Tuning for Robust Motion Planning</a><details><summary>摘要</summary>论文针对密集交通中罕见关键场景数据不足的问题，将对抗鲁棒规划建模为约束 min-max 对弈，提出对抗世界建模（AWM）多智能体自博弈微调框架。由于精确求解博弈不可行，方法采用原理化的解耦求解器。<br>
◆ 将规划器自身的预测世界模型转化为角色条件化的对抗体，通过反事实信用分配学习稀疏、场景自适应的攻击联盟。<br>
◆ 外层最大化中，自车规划器求解遗憾感知的鲁棒最优响应，结合尾部风险加权与参考锚定信赖域，提升困难场景恢复能力的同时保持名义驾驶行为。<br>
◆ 框架无需外部场景生成器或启发式扰动，易与现代自回归规划器直接集成。<br>
在 nuPlan 和 InterPlan 基准上的实验表明，方法能生成可迁移的对抗交互，并在常规与长尾高交互场景下均取得具竞争力的闭环性能，理论分析也证实了解耦求解器与各优化组件的合理性。</details></td></tr>
<tr><td>2026.07.12</td><td><a href="https://arxiv.org/pdf/2607.10565">BucketKD: A Safety-Aware Bucket-Based Knowledge Distillation Framework for End-to-End Motion Planning</a><details><summary>摘要</summary>本文针对端到端运动规划模型难以部署在资源受限平台的问题，提出了BucketKD框架，通过知识蒸馏实现紧凑且安全感知的规划器。传统方法依赖简化的规划状态表征，而该工作将关键环境变量离散化为自适应桶，能够在保持效率的同时捕获更丰富的场景语义。<br>
◆提出基于桶的知识蒸馏框架BucketKD，通过将关键环境变量离散化为自适应桶，保留了比简化状态表征更丰富的场景语义信息，同时兼顾计算效率。<br>
◆设计了安全感知的路径点注意力机制，利用交通领域广泛使用的碰撞时间(TTC)公式，综合考虑障碍物距离和相对运动来评估每个路径点的风险等级。<br>
◆在CARLA仿真器与Bench2Drive数据集上的大量实验表明，BucketKD在规划精度和安全性方面均显著优于当前最优方法，同时保持了较高的模型压缩比。</details></td></tr>
<tr><td>2026.07.11</td><td><a href="https://arxiv.org/pdf/2607.10438">Large Language Model Enhanced Differentiable Trajectory Planning for IoT-Enabled Autonomous Driving</a><details><summary>摘要</summary>本文针对IoT自动驾驶规划中模仿学习覆盖复杂交互不足、与下游约束优化一致性弱、实时场景语义利用不充分等问题，提出了一种大语言模型增强的可微轨迹规划框架。该方法以周围智能体轨迹作为额外规划监督来扩充训练分布，并结合复杂度自适应的异步LLM语义增强模块，在可控在线开销下提取高层场景特征，最后通过可微优化模块以显式残差惩罚精修轨迹并回传梯度到上游规划器。在nuPlan闭环非反应式与反应式Hard20基准上分别取得83.63和78.29的最佳综合得分，并在CARLA-ROS实车测试中验证了在线实时闭环部署能力。<br>
◆ 周围智能体中心的数据增强策略：将周围车辆轨迹重组为额外规划监督，在不采集新数据的前提下改善训练分布对长尾交互的覆盖。<br>
◆ 复杂度感知的异步LLM语义增强模块：根据场景复杂度自适应调用LLM提取高层语义特征，兼顾语义理解与实时在线开销控制。<br>
◆ 可微优化精修模块：引入显式残差惩罚对生成轨迹进行约束精修，并将优化梯度反向传播至上游规划器，实现端到端联合训练。</details></td></tr>
<tr><td>2026.07.11</td><td><a href="https://arxiv.org/pdf/2607.10372">Robotic Contextual Awareness for Human-Robot Collaboration and Environmental Understanding</a><details><summary>摘要</summary>本文针对自主移动机器人在动态人本环境中的情境感知难题，提出了两条互补的研究路线。第一条路线聚焦于人机协作中的人体重识别与跟踪，使移动机器人能够识别特定目标人物，从而实现有针对性的协作而忽略无关个体。第二条路线致力于提升机器人对环境的整体感知能力，融合几何信息与语义信息以增强理解深度。几何信息支撑运动规划与避障，语义信息则为更高级的人机交互提供丰富语境。<br>
◆提出基于视觉的人体重识别与跟踪方法，使移动机器人能够在多人场景中锁定特定目标人物并维持持续识别，从而支持有针对性的人机协作。<br>
◆构建融合几何与语义的双重环境感知框架，既能精确建模空间结构以保障导航与避障安全，又能赋予环境高层语义以支持复杂交互。<br>
◆将人体级交互理解与环境级场景理解相结合，形成面向人机协作的完整情境感知系统，推动机器人与人类、环境的自然共融。</details></td></tr>
<tr><td>2026.07.11</td><td><a href="https://arxiv.org/pdf/2607.10336">PrismAD: Decoupled Planning via Semantic Mixture-of-Planners for End-to-End Autonomous Driving</a><details><summary>摘要</summary>PrismAD是一个基于语义规划器混合(Semantic Mixture-of-Planners)的解耦式端到端自动驾驶框架。其核心思想是解决现有规划器将异构场景令牌聚合到耦合表示空间、导致单一规划分支需同时建模智能体交互、道路几何和驾驶意图的问题。该框架将场景令牌按交互、几何和意图进行语义分组，并分配给具有相同架构但独立参数的规划专家，由语义感知路由器自适应融合专家预测。在nuScenes开环数据集和NeuroNCAP闭环基准上的实验表明该方法具有竞争力。<br>
◆ 提出语义规划器混合架构，将场景令牌按交互、几何、意图三组语义划分，分配给独立参数的规划专家进行专业化建模。<br>
◆ 引入语义感知路由器，为运动预测和自车规划分别生成路由权重，自适应聚合多专家输出。<br>
◆ 采用稀疏Top-K激活结合噪声门控机制，提升路由鲁棒性并减少不必要的专家计算开销。</details></td></tr>
<tr><td>2026.07.11</td><td><a href="https://arxiv.org/pdf/2607.10161">Millimeter Wave Radar: From Synthetic Aperture to Probabilistic Mapping</a> · <a href="https://github.com/rpl-cmu/rpm">代码</a><details><summary>摘要</summary>本文针对自主机器人在烟雾、雾霭等恶劣环境下的鲁棒概率建图难题，提出了一套基于毫米波雷达的完整解决方案。研究的核心贡献在于将合成孔径雷达(SAR)处理与概率建模相结合，建立了从原始雷达信号到概率占据地图的端到端流水线，有效克服了毫米波雷达数据稀疏、噪声大等固有问题。作者在多种室内场景中开展了广泛的实验验证，并通过下游路径规划任务评估建图质量，同时系统分析了关键参数及天线阵列配置对建图性能的影响。此外，该工作揭示了SAR概率建图在实际机器人部署中的有效性与局限性。为推动后续研究，团队还开源了级联毫米波雷达数据集及配套的GPU加速信号处理工具链。<br>
◆ 提出了从原始毫米波雷达信号到概率占据地图的完整处理流水线，融合SAR成像与概率建模两大模块。<br>
◆ 设计了基于路径规划性能的建图质量评估方法，将下游任务表现作为衡量建图优劣的关键指标。<br>
◆ 系统性地研究了天线阵列配置及关键参数对概率建图性能的影响，为实际部署提供了配置依据。<br>
◆ 开源了级联毫米波雷达数据集和GPU加速信号处理流水线，促进了相关研究的可复现性与广泛应用。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09911">Diffusion for Long-Horizon Multi-Robot Path Planning in Human-Shared Environments</a><details><summary>摘要</summary>该论文提出了一种名为Multi-Robot Rolling Diffusion（MRRD）的新型框架，用于在人类共享环境中实现大规模机器人团队的实时长视野路径规划。该方法针对现有生成式规划器路径时长固定、计算延迟高、难以适应不同目标距离和实时部署的问题进行了改进。<br>
核心创新点包括：<br>
◆ 采用滚动视野方案以适应人类运动的有限预测视野，实现长视野导航。<br>
◆ 通过并行化扩散推理实现可扩展的人类风格路径生成，并结合基于冲突搜索的机制解决机器人间碰撞。<br>
◆ 引入基于紧迫度的时序条件生成变速路径，并采用差异化引导项同时最大化对人类的社交感知和机器人间的高效协调。<br>
实验结果表明，MRRD能在密集人群环境中实时扩展至15个机器人，在安全性和任务成功率方面均显著优于现有基线方法。</details></td></tr>
<tr><td>2026.07.10</td><td><a href="https://arxiv.org/pdf/2607.09336">Shortcut Trajectory Planning for Efficient Offline Reinforcement Learning</a><details><summary>摘要</summary>本文针对离线强化学习中基于扩散模型的轨迹规划推理成本高的问题,提出了一种Shortcut Trajectory Planning(STP)框架。该方法将shortcut模型作为高效轨迹生成器,绕过了传统一致性模型所需的两阶段师生蒸馏流程,大幅简化了训练过程。<br>
◆ 采用单阶段训练方式学习条件shortcut轨迹模型,避免了教师-学生蒸馏带来的训练成本和稳定性问题。<br>
◆ 通过步长条件化机制支持可调节的单步和少步推理,显著降低了在线规划时的计算延迟。<br>
◆ 引入可行性感知的Critic修正机制来选择候选规划,提升了生成轨迹在环境约束下的可执行性。<br>
在D4RL涵盖运动、导航、操作和灵巧控制的多个标准基准上,STP在取得强劲性能的同时简化了生成式规划的训练流程。</details></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07844">Shift &amp; Drift: A Zero-Shot Benchmark for Generalizable and Robust Autonomous Driving Motion Planning</a><details><summary>摘要</summary>本文提出Shift &amp; Drift双轨基准测试，用于评估自动驾驶运动规划器在分布偏移下的泛化性和鲁棒性。研究发现，尽管基于大规模数据集(如nuPlan)训练的闭环规划器在分布内表现良好，但在面对新城市拓扑和执行扰动时的泛化能力与恢复机制仍缺乏系统研究。<br>
◆ 构建了语义偏移轨道(Semantic Shift Track)，通过新颖的转换流水线将DeepScenario Open 3D航拍数据集集成到nuPlan仿真框架中，提供1182个涵盖德国四城及旧金山的零样本评估场景，重点测试密集行人-骑行者交互场景。<br>
◆ 设计了状态分布漂移轨道(State-Distribution Drift Track)，通过向自车动力学注入随机扰动，量化规划器对累积执行错误的鲁棒性。<br>
◆ 系统评估了模仿学习与强化学习等多种规划范式的失效模式，揭示了模仿学习在语义偏移(尤其在行人密集环境)下表现显著下降，且在时间相关执行噪声下持续漂移。<br>
◆ 发现强化学习规划器在两个轨道上均表现出更优雅的性能退化，验证了模仿保真度与闭环韧性之间存在经验性权衡，为可靠部署提供了严格评测基准。</details></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07357">HumAIN: Human-Aware Implicit Social Robot Navigation</a><details><summary>摘要</summary>本文提出HumAIN框架，针对社会机器人导航中人类行为感知问题，将人体骨骼等隐式社交线索融入规划过程。核心创新包括：<br>
◆提出基于知识蒸馏的师生架构，教师模型采用Transformer融合历史图像、骨骼关键点、机器人状态和目标点等多模态信息，学习人类感知的轨迹规划表征。<br>
◆通过轨迹重建与潜在特征对齐双重优化，将知识蒸馏到轻量级学生模型，仅需最少输入即可推理复杂社交动态，实现资源受限平台上的实时部署。<br>
◆强调利用步态、姿态等全身隐式线索进行社交合规导航。实验表明，HumAIN在所有轨迹预测指标上平均比现有最优方法提升29.8%，验证了隐式人体线索在实现类人导航感知方面的有效性。</details></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.07139">Disturbance-aware Motion Planning for Over-actuated Underwater Vehicles Exploiting Actuation Redundancy for High-fidelity 3D Reconstruction</a><details><summary>摘要</summary>本文针对水下机器人在精细目标附近作业时推进器扰动降低成像质量的问题，提出了一种感知感知的运动规划方法，通过利用八推进器ROV的过驱动冗余特性，在满足运动约束的同时搜索推力分配零空间以最小化任务相关区域的预测扰动。<br>
◆ 核心创新在于揭示并利用了作动-感知耦合机制，将传统的以载体为中心的控制目标扩展为兼顾感知质量的联合优化框架。<br>
◆ 基于作动盘理论构建了带方向衰减的推进器尾流代理模型，并经PIV实验高精度验证（R²达0.99）。<br>
◆ 设计了实时冗余求解分配器，以10 Hz（45 ms/求解）的频率在线优化推力配置。<br>
◆ 在440次试验中将目标区域颗粒速度降低67%，3D重建RMSE提升55%，并支持自主扫描与操作员辅助巡检两种模式。</details></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.06989">Ace! Motion Planning of Professional-Level Table Tennis Serves with a Robot Arm</a><details><summary>摘要</summary>该论文针对机器人乒乓球研究中被忽视的发球任务，提出了一种结合运动基元、模型预测控制（MPC）与贝叶斯优化的发球规划方法，填补了相关研究空白。通过该方法，机械臂能够从无旋转的球中产生多样化的旋转，并实现精确瞄准，满足官方比赛规则要求。实验结果表明，该系统可生成高达550 rad/s的旋转和6.7 m/s的球速，旋转与速度的多样性可灵活控制。<br>
◆ 研究视角新颖：聚焦于此前研究较少的发球任务，而非主流的接球回击，揭示了发球在物理建模与控制方面的独特挑战。<br>
◆ 融合多方法：首次将运动基元、模型预测控制与贝叶斯优化相结合，实现发球动作的高效规划与多目标优化。<br>
◆ 解决高难度物理问题：实现从无旋球中产生高旋转（最高550 rad/s），突破了机械臂发球的关键技术瓶颈。<br>
◆ 性能达到专业水平：球速与旋转多样性可媲美甚至超越人类精英选手，验证了方法在真实比赛场景中的实用性。</details></td></tr>
<tr><td>2026.07.08</td><td><a href="https://arxiv.org/pdf/2607.05544">Dynamic Evaluation of Classical and Control-Aware Optimal Trajectory Planning in Robot Manipulators</a><details><summary>摘要</summary>本文针对机械臂轨迹规划中经典方法仅考虑运动学而忽略动力学与控制代价的问题,提出了一种控制感知的最优轨迹规划框架。核心思路是在有限时域优化中显式纳入机械臂动力学模型与执行器力矩约束,使生成的轨迹在闭环非线性执行下具有更优的跟踪精度与能效表现。<br>
◆ 创新点一:提出控制感知的最优轨迹规划框架,在有限时域内联合优化轨迹形状与执行器力矩分布,克服经典多项式轨迹仅追求运动学平滑而忽视动力学代价的局限。<br>
◆ 创新点二:引入中点线性化策略以提升大范围点对点运动中动力学近似的精度,缓解传统单点线性化在长距离运动中产生的偏差。<br>
◆ 创新点三:构建统一的公平评估框架,使所有规划器在完全一致的闭环非线性动力学、控制器结构与执行器约束下执行,从而能够隔离并真实反映轨迹生成方法本身对执行性能的影响。<br>
◆ 创新点四:基于非线性简化UR5模型的仿真表明,该方法在跟踪误差、修正力矩与闭环执行代价上均显著优于三次、五次及梯形等经典方法,验证了运动学平滑并不等价于动力学高效的关键结论。</details></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06499">Clustering-Embedded Model Predictive Path Integral Control: Avoiding Averaging-Induced Failure and Enabling Efficient Cluster Selection for Dynamic Obstacles</a><details><summary>摘要</summary>本文针对采样式运动规划方法MPPI在复杂环境中因加权平均不兼容轨迹而导致的&quot;平均化失效&quot;问题,提出了聚类嵌入式MPPI(CE-MPPI)框架。该方法从架构层面重构了MPPI的控制律,不再仅是抑制干扰,而是通过高保真剪枝与聚类阶段,将可行轨迹模式从不可行的噪声滚动轨迹中分离出来。<br>
◆在采样后引入基于密度的DBSCAN聚类,并结合从碰撞参考点中提取的创新几何方向特征,实现对可行轨迹模式的精准聚类与筛选。<br>
◆设计了智能选择逻辑,在静态场景中以最小代价为优化目标,在动态场景中则主动朝与障碍物运动方向相反的方向进行避让。<br>
◆在JAX加速的2D仿真中有效缓解了障碍物前方的犹豫行为,并避免了在动态环境中与移动障碍物的持续耦合。<br>
◆在基于Isaac Gym和CUDA并行化部署的6自由度UR5e机械臂真实实验中,到达目标时间减少48%,末端执行器路径缩短12%,验证了方法的实用性与高效性。</details></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06278">Quality-Aware Personalized AI Service Provisioning in UAV-Assisted 6G Networks</a><details><summary>摘要</summary>该论文针对6G网络中AI服务需同时兼顾传统质量（如延迟）与AI服务质量（QoAIS）的双重挑战。现有方法忽视了QoAIS（特别是动态空地场景下的输出保真度、连续性与个性化）保障。论文提出HyPE混合预测-上下文学习框架，融合移动性预测、LLM推理决策与启发式服务放置路由。作者构建了联合UAV轨迹规划、服务放置与路由的优化问题，并给出可扩展的近最优求解方案。仿真验证表明，HyPE在端到端延迟、覆盖率和QoAIS连续个性化方面均优于现有基线方法。<br>
◆ 创新点：提出融合移动性预测的时空请求分布前瞻机制，为动态环境下的资源调度提供基础。<br>
◆ 创新点：引入LLM学习增强推理，灵活优化UAV轨迹与推理任务分配决策。<br>
◆ 创新点：结合预/后处理启发式策略实现服务放置与路由，保障QoAIS驱动的连续个性化。<br>
◆ 创新点：构建传统质量与QoAIS双维度联合优化模型，平衡多目标服务质量。</details></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06123">MP-MPPI: A Motion Primitive Guided Sampling-Based Optimizer for Model Predictive Control</a><details><summary>摘要</summary>本文提出了一种将运动基元与模型预测路径积分（MPPI）相结合的新型采样优化方法MP-MPPI，旨在解决传统MPPI在路径规划能力上的局限性。该方法在实时采样优化循环中同时评估运动基元与扰动控制序列，实现了对控制空间的结构化探索与全局最优解的快速收敛。作者将该算法部署在四旋翼飞行器仿真平台上，并在包含障碍物的导航任务中进行了验证。<br>
◆ 将运动基元引入MPPI框架，形成结构化采样与随机扰动采样相结合的混合采样策略，提升了算法对复杂控制空间的探索能力。<br>
◆ 通过在单次优化循环中并行评估运动基元与扰动控制序列，加快了向全局最优解的收敛速度，同时保持了采样式控制器原有的实时性与反应性。<br>
◆ 在四旋翼仿真平台上验证了算法在障碍物场导航任务中的有效性，证明了该方法在增强探索的同时不牺牲实时控制所需的快速响应特性。</details></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.05869">GraspIT: A Dataset Bridging the Sim-to-Real gap and back for Validated Grasping SE(3) Pose Generation</a><details><summary>摘要</summary>GraspIT针对机器人抓取任务中仿真与真实数据难以联合提供逼真观测与物理验证标注的难题,构建了一个大规模RGB-D抓取数据集。该数据集基于NVIDIA Isaac Sim搭建,采用四阶段物理滑移测试对Franka Panda并行实例进行抓取质量评估,超越了传统力闭合判据,并融入了轨迹可达性检查。在约230万个候选抓取中,83%被判定为优质抓取(s≥0.50),剩余17%通过力闭合但未通过滑移测试的样本被作为分级困难负样本。<br>
◆ 提出四阶段物理滑移测试机制,结合力闭合、连续质量评分与轨迹可达性,提供更可靠的抓取物理验证。<br>
◆ 构建Real↔Sim双向闭环标注流程,将仿真标签反向投影到100个真实场景,实现仿真到真实再到仿真的桥接。<br>
◆ 提供约31.6万组带标注的RGB-D帧,覆盖1035个仿真场景与100个真实场景,包含实例掩码、6自由度位姿、物理属性及打分抓取。<br>
◆ 所有工具开源并提供Docker容器化支持,Isaac Sim中的轨迹规划还可流式输出高分辨率演示数据,服务于桌面操作策略学习与行为克隆。</details></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.05369">GaP: A Graph-as-Policy Multi-Agent Self-Learning Harness For Variational Automation Tasks</a> · <a href="https://graph-robots.github.io/gap">代码</a><details><summary>摘要</summary>本文针对&quot;变分自动化&quot;(VA)任务中物体几何与位姿变化大、模型无关策略难以保证可靠性的问题，提出了Graph-as-Policy (GaP) 框架。GaP是一个多智能体编码系统，从模块化开放机器人技能库(MORSL)中选取感知、规划和控制节点，自动生成有向计算图，并构建内部仿真环境并行演练不同图结构与参数，通过迭代优化提升任务成功率和吞吐量。该方法在4个仿真和4个真实场景的8个新VA基准上验证，显著优于现有基线。<br>
核心创新点：<br>
◆ 提出Graph-as-Policy范式，将机器人策略建模为可解释的有向计算图，融合了TAMP任务规划与ROS控制的可解释性与模型无关策略的开放适应性。<br>
◆ 设计多智能体编码协同框架，由多个智能体共同生成、组合并优化计算图节点结构，替代传统端到端黑盒策略。<br>
◆ 构建模块化开放机器人技能库MORSL，提供可复用的感知、规划与控制原语，支持图结构的灵活组装与扩展。<br>
◆ 引入内部仿真环境并行排练机制，在多样化任务实例上迭代精化图结构与参数，实现自我学习与可靠性持续提升。</details></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04906">RL-Ballast: Ship Ballast Water Path Planning and Clog Prediction via Reinforcement Learning</a><details><summary>摘要</summary>本文针对智能船舶压载水系统在阀门故障和管道堵塞时自适应能力不足的问题，提出了一种基于图深度强化学习的RL-Ballast框架，用于压载水路径规划与传感器稀疏条件下的堵塞诊断。<br>
◆ 将阀门排列组合转化为基于图论与深度优先搜索的54条可行流体传输路径，作为强化学习的动作空间<br>
◆ 利用帧堆叠的液舱液位与动作结果近似部分可观测环境，避免显式建模高维POMDP<br>
◆ 推理阶段引入失败动作记忆与动态动作掩码，防止重复无效动作并支持即时重路由<br>
◆ 累积失败传输历史对可疑阀门或管段排序，实现无需密集仪器的诊断评分<br>
蒙特卡洛仿真表明该方法可完成全部单点堵塞场景，平均决策步数由61.0降至41.5，故障评分在串行不可区分条件下达到100%的Top-3命中率。</details></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04689">A Reliable Context-Aware and Temporal Planning Framework for Autonomous Driving</a><details><summary>摘要</summary>针对城市密集交通中传感器退化导致规划不稳定的问题，本文提出了一种可靠的上下文感知与时序规划框架RCT-AD。该框架基于共享的鸟瞰图（BEV）空间，通过显式建模特征质量与时序一致性来提升自动驾驶的安全性和一致性。主要创新点如下：<br>
◆ 提出可靠的上下文感知模块，对每帧观测进行可靠性评分，并通过质量门控的FILO（先进后出）记忆机制选择性保留可信特征，利用可靠的历史上下文重建退化观测，避免损坏输入破坏场景表示。<br>
◆ 设计时序轨迹规划器，捕捉长期依赖与多智能体交互，生成更平滑且安全感知的行驶轨迹。<br>
◆ 引入联合检测与分割头，将语义和运动线索注入共享BEV空间，增强场景理解能力。<br>
在nuScenes基准上的实验表明，RCT-AD在感知精度、运动预测和规划鲁棒性上均优于近期端到端基线，同时保持适合实时部署的计算效率。</details></td></tr>
<tr><td>2026.07.05</td><td><a href="https://arxiv.org/pdf/2607.04259">Integrated Graph Search and Model Predictive Control for Smooth and Efficient Path Planning in Autonomous Vehicles</a><details><summary>摘要</summary>本文提出一种将图搜索与模型预测控制(MPC)相结合的自动驾驶路径规划框架,先利用Dijkstra算法在离散网格上获得粗路径,再据此构建空间变化的凸侧向安全走廊,将离散的避障决策转化为MPC的连续可行性约束。主要创新点包括:<br>
◆ 提出序列式规划框架,显式利用图搜索粗路径引导MPC精细化过程,融合全局规划与局部优化能力。<br>
◆ 构建空间变化的凸侧向安全走廊,把离散避障约束转化为MPC的连续可行性约束,在保证安全的同时提升求解效率。<br>
◆ 在预测时域内通过惩罚侧向偏移的三阶空间导数(加加速度)保证路径平滑性,提升乘坐舒适性。<br>
CarMaker高保真仿真结果表明,在直道与弯道多种超车场景下,相比基于多项式拟合与二次规划的方法,所提方法在侧向加速度、曲率和加加速度方面均更低,且计算成本在直道降低28.08%、弯道降低29.52%,在路径平滑性与计算效率之间取得了有效平衡。</details></td></tr>
<tr><td>2026.07.04</td><td><a href="https://arxiv.org/pdf/2607.03781">Handover-Aware Trajectory Planning for Cellular-Connected UAVs under STL Specifications and URLLC Constraints</a><details><summary>摘要</summary>本文针对蜂窝连接无人机在超可靠低时延通信约束下执行任务导向飞行的轨迹规划问题,提出了一种兼顾切换感知的联合优化方法。论文将信号时序逻辑用于形式化表达有时间约束的任务语义,并结合有限块长URLLC可行性条件刻画与基站的可靠指令控制链路质量。<br>
◆ 创新点一:将STL任务规范、有限块长URLLC约束与基站切换行为纳入统一的混合整数二次约束规划框架,联合优化轨迹形状、任务满足度、服务基站关联与切换决策。<br>
◆ 创新点二:采用基于逻辑网络流的STL重写技术,将时序逻辑约束转化为可与运动参数耦合的混合整数结构,提升复杂任务的可求解性。<br>
◆ 创新点三:利用贝塞尔曲线参数化运动和圆盘状URLLC服务区域建模,实现连续轨迹与离散切换决策的紧耦合表达。<br>
◆ 创新点四:借助标准分支定界求解器即可处理所提混合离散连续问题,无需定制复杂算法,兼顾通用性与工程实用性。仿真验证表明,所提规划器能在同一蜂窝地图下执行多样化STL任务,同时保持URLLC可行性,并揭示了任务时序、切换关联与有限块长严格性对轨迹形态、链路裕度和计算复杂度的联合影响规律。</details></td></tr>
<tr><td>2026.07.04</td><td><a href="https://arxiv.org/pdf/2607.03758">Occluding the Solution Space: Planner-Agnostic Adversarial Attacks on Tolerance-Aware Manipulation</a><details><summary>摘要</summary>该论文针对机器人运动规划中的对抗攻击问题，提出了一种规划器无关的容错感知攻击框架，解决了传统方法依赖精确位姿目标和规划器在线查询的局限。<br>
◆ 创新点之一：将评估范式从精确位姿转向任务级可达性，基于目标区域内是否仍存在可行解进行攻击评估。<br>
◆ 创新点之二：离线阶段构建运动学占据热力图，刻画机器人工作空间能力并编码可行轨迹密度与鲁棒性先验，全程无需调用具体规划器。<br>
◆ 创新点之三：在线阶段将攻击建模为预算约束下的最大覆盖优化问题，在显式几何约束下部署障碍物以最大化遮挡解空间。<br>
大量仿真和真实场景实验表明，该方法能够可靠诱导规划失败，在计算效率和攻击有效性上均显著优于现有基线方法。</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03407">Optimal mean-time path planning for unmanned underwater vehicles: a Hamilton-Jacobi approach</a><details><summary>摘要</summary>本文针对无人水下航行器(UUV)在海洋预报存在不确定性情况下的路径规划问题展开研究。传统方法通常假设单一确定性海洋预报可用，而实际中不同预报模型可能存在差异，导致基于单一预报的最优路径并非真正最优。为此，论文将确定性最优路径规划问题扩展到预报集合（ensemble）情形，旨在寻找使平均航行时间最优的路径。<br>
核心贡献在于提出了一套时间无关的Hamilton-Jacobi偏微分方程组系统，该系统能够融入预报不确定性，同时求解最优平均可达航行时间及对应的最优控制策略。数值求解方面，作者对快速扫描法（Fast Sweeping Method）进行了扩展，实现了该PDE系统的高效数值解算。通过验证与基准测试证明了方法的正确性，并通过数值算例揭示了预报不确定性对最优路径的显著影响。<br>
◆ 将确定性Hamilton-Jacobi路径规划框架推广至预报集合情形，引入预报不确定性，提出求解最优平均航行时间的PDE方程组。<br>
◆ 扩展快速扫描法以高效求解该PDE系统，保证数值计算的可扩展性。<br>
◆ 通过数值实验证明，考虑集合不确定性得到的最优路径可能显著偏离基于任何单一预报的确定性最优路径，凸显了不确定性建模的必要性。</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03155">Hope for the Best, Prepare for the Worst: Occlusion-Aware Contingency Planning for Autonomous Vehicles</a><details><summary>摘要</summary>该论文针对城市自动驾驶中因遮挡导致交通参与者不可见的安全难题，提出了一种形式化的遮挡感知轨迹规划框架。核心思路是结合最坏情况与最好情况的应急规划策略，假设其他交通参与者可能从遮挡区域出现，同时考虑未来可能获得的观测信息来优化决策。研究者利用可达性分析顺序推算被遮挡交通参与者的可能状态，并将其与基于树的运动规划器集成，使车辆能够推理未来有观测和无观测两种情形下的行为。<br>
◆ 提出了一种形式化的遮挡感知应急规划框架，理论上保证在存在潜在隐藏交通参与者情况下的碰撞避免安全性。<br>
◆ 将可达性分析与基于树的运动规划相结合，能够同时推理&quot;有观测&quot;和&quot;无观测&quot;两种未来场景。<br>
◆ 在保持安全保证的前提下显著降低了规划的保守性，提升了自动驾驶车辆在遮挡场景中的通行效率。</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.02977">Function-Space Diffusion for Motion Planning</a><details><summary>摘要</summary>扩散运动规划虽能生成多样化高质量轨迹，但现有方法依赖固定长度路径点序列，导致模型与分辨率耦合，难以跨分辨率泛化。该论文提出函数空间扩散运动规划方法FSD-MP，将轨迹建模为连续函数，在函数空间直接进行扩散，实现与离散化无关的轨迹生成。<br>
◆在频谱域中设计基于Matérn型协方差高斯噪声的模式前向过程，使扩散过程摆脱对固定离散粒度的依赖。<br>
◆采用与起终点边界条件兼容的基于离散正弦变换的傅里叶神经算子DST-FNO参数化反向过程，确保起终点约束在不同分辨率下的一致保持。<br>
◆在2D点机器人和7自由度Franka机械臂规划基准上的实验表明，该方法在训练分辨率下取得竞争性规划性能，并能零样本泛化至高16倍分辨率而无需重新训练，证明函数空间扩散是实现离散无关运动规划的有效框架。</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.02884">Continuous-Time Gaussian Belief Trees for Motion Planning</a><details><summary>摘要</summary>本文针对连续时间随机系统（线性SDE建模、测量离散到达）下的采样运动规划问题，提出在过程与测量不确定性下兼顾安全与性能的概率规划方法。作者构建离线混合信念传播模型，测量间隔内信念按常微分方程连续演化，测量时刻发生离散卡尔曼滤波更新跳跃，并基于信念屏障函数设计分段级安全检验器以检测样本间机会约束违例。该方法与RRT和SST规划器集成，在多个基准尤其是窄通道场景中取得高成功率和稳健的机会约束满足效果，显著优于离散时间方法。<br>
◆ 连续-离散混合信念传播机制：测量间隔内以ODE连续传播不确定性，测量时刻以卡尔曼滤波做离散更新。<br>
◆ 基于信念屏障函数的分段级概率安全检验：覆盖整条连续轨迹段，可捕获节点式检查漏掉的样本间机会约束违例。</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.00591">From Real-Time Planning to Reliable Execution:Scalable Coordination for Heterogeneous Multi-Robot Fleets in Industrial Environments</a><details><summary>摘要</summary>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.07.02</td><td><a href="https://arxiv.org/pdf/2607.01631">Path planning for unmanned naval surface vehicles</a><details><summary>摘要</summary>本文针对无人水面艇(USV)的路径规划问题，提出了一种结合全局与局部规划器的混合框架，同时处理固定障碍物和移动障碍物的避障任务。<br>
◆ 全局规划器创新性地融合了三种方法：经典Grassfire算法、其新改进版本，以及一种更直观的新型概率路图法(PRM)。<br>
◆ 局部规划器基于对障碍物运动方向相对于全局路径的观察，采用高层决策逻辑，系统性地引导USV从障碍物后方绕行，而非沿其平行行驶等待通过机会。<br>
◆ 与传统D*算法相比，该方法在动态避障中表现出更优的策略选择能力。<br>
仿真实验验证了所提方法的有效性，并通过与D*算法及其他动态规划系统的对比分析，凸显了其在移动障碍物避障场景中的独特优势。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.01454">SE(2) Navigation Mesh</a><details><summary>摘要</summary>针对复杂多层环境中地面机器人的全局导航问题，本文提出SE(2)导航网格（SE(2) NavMesh），一种编码偏航角相关可通行性的多边形表示方法。现有方法存在点云缺乏显式表面结构、稠密三角网格路径规划计算昂贵、传统导航网格假设偏航不变等局限，SE(2) NavMesh有效解决了上述难题。<br>
◆创新点一：基于足迹掩码评估可通行性，突破传统NavMesh偏航不变假设，使非圆形机器人在狭窄空间的导航成为可能。<br>
◆创新点二：构建偏航角特定层级的图结构，显式表示平移与旋转连通性。<br>
◆创新点三：提出A*-路径拉直-A*（ASA）分层路径规划策略，分别优化机器人位置和朝向。<br>
◆创新点四：提出从流式点云在线增量更新SE(2) NavMesh的方法，支持与几何重建并发进行。<br>
仿真显示该方法比传统NavMesh多捕获50%以上可通行区域，并优于基于采样的方法，真实机器人实验验证了其实时性与跨环境导航的有效性。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.01382">CommonRoad-Game: A Human-in-the-Loop Simulation Framework for Autonomous Driving</a> · <a href="https://github.com/Yunfei-Bi8/CommonRoad-Game">代码</a><details><summary>摘要</summary>CommonRoad-Game是一个轻量级的人在环仿真框架，专注于自动驾驶运动规划算法在交互场景中的系统化测试与人类驾驶行为分析，旨在解决现有平台依赖录制数据集、缺乏实时交互接口、与自动驾驶生态集成度弱及计算开销大等问题。<br>
◆ 提出基于多线程架构的时间同步机制，将仿真时间与墙钟时间对齐，确保人车交互的确定性与时间一致性。<br>
◆ 设计了场景生成模块，可记录人类驾驶日志，进而构建多样化且可复现的测试用例。<br>
◆ 与CommonRoad平台深度集成，支持无缝接入兼容的运动规划器，实现可扩展的多智能体仿真。<br>
◆ 整体架构轻量化，适合早期自动驾驶研究中的快速原型开发与灵活实验。<br>
实验结果表明，该框架在时间同步稳定性、多智能体可扩展性及交互场景生成方面均表现良好。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.00776">From Prediction Uncertainty to Conformalized Distance Fields for Safe Motion Planning</a><details><summary>摘要</summary>该论文针对动态环境中的安全运动规划问题,提出了一种基于函数型共形预测(FCP)的距离场不确定性量化与安全保障框架。核心思路是将整个预测距离场而非标量聚合分数进行共形化,从而获得分布无关、场级别的距离下界,保证任何满足该约束的轨迹都是安全可行的。<br>
主要创新点如下:<br>
◆ 提出函数型共形预测(FCP)框架,对整个预测距离场进行共形化,保留空间相干性,克服了传统标量共形方法在密集场景中过度保守和扩展性差的缺点。<br>
◆ 揭示残差距离场具有经验低秩且近似时间不变的特性,使共形界可在系数空间分解,大幅降低计算复杂度,使每步成本几乎与障碍物数量无关。<br>
◆ 离线通过函数型主成分分析和基于高斯混合模型的归纳共形过程拟合包络,在线通过轻量级自适应函数共形(AFCP)更新在低维向量上完成修正,能够在分布漂移下保持长期场覆盖率。<br>
◆ 将包络作为收紧的安全约束嵌入采样型模型预测控制器FCP-MPC,在ETH-UCY行人基准和包含多达280个动态障碍物的密集3D四旋翼任务中,实现了安全性、可行性与效率的优良平衡,且计算开销远低于在线不确定性推理基线。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.00673">Path Planning in Physically Viable World Models</a><details><summary>摘要</summary>本文提出了一种物理可行的世界模型，用于在非结构化户外环境中对机器人导航进行假设性查询评估。系统通过将三维高斯溅射重建场景与基于物理的仿真相结合，无需重新采集传感器数据即可生成物理修改后的环境版本，从而解决了机器人在使用陈旧地图时因环境物理变化而面临的长时域规划难题。<br>
◆ 提出物理可行的世界模型，将3D高斯溅射场景与物理仿真结合，可生成未来地形变化下的多种环境版本<br>
◆ 设计地形感知规划器，能够考虑模拟的物理事件、障碍物和形变，评估预规划路线在条件恶化后的可行性<br>
◆ 在德州中部真实户外场地进行实验，通过多等级洪水模拟验证系统能暴露原始规划中不可见的长时域路径失败和必要的重路由行为<br>
该方法使机器人和操作员能够在部署前评估未来地形变化对路径可行性的影响，特别适用于撤退或恢复困难等受限环境。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.00444">Search-Based Spatiotemporal and Multi-Robot Motion Planning on Graphs of Space-Time Convex Sets</a><details><summary>摘要</summary>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2607.00326">NeHMO: Neural Hamilton-Jacobi Reachability Learning for Decentralized Safe Multi-Arm Motion Planning</a><details><summary>摘要</summary>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 109 篇</h2>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2607.00215">ELMP: Efficient Learning for Motion Planning via Analytical Policy Gradients</a><details><summary>摘要</summary>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2607.00065">Optimal any-angle path planning in static and dynamic environments</a><details><summary>摘要</summary>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2607.00064">Solution space path planning for supporting en-route air traffic control</a><details><summary>摘要</summary>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31948">RRT-Rope: A deterministic shortening approach for fast near-optimal path planning in large-scale uncluttered 3D environments</a><details><summary>摘要</summary>◆本文提出RRT-Rope，面向大型、较少障碍的三维环境，实现快速近最优路径规划。<br>
◆方法先用改进的RRT-connect快速生成可行路径，再进行高效后处理缩短。<br>
◆其核心创新是确定性shortcutting策略，利用树枝中加入的中间节点更系统地拉直路径。<br>
◆相比依赖随机收敛的Informed RRT*、RRT#等方法，RRT-Rope显著降低计算时间和路径代价。<br>
◆实验显示该方法在多种仿真环境中均优于常见RRT变体和缩短技术，在代表性采场中最快可比次优算法快70%。</details></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31487">Energy-Optimal Spatial Iterative Learning within a Virtual Tube</a><details><summary>摘要</summary>◆提出一种面向无人机的无模型在线空间迭代学习框架，在虚拟管道约束内逐次优化路径以降低能耗。<br>
◆方法不依赖显式的无人机动力学模型或能耗模型，降低了建模误差和工程部署门槛。<br>
◆相比传统基于模型的轨迹优化，该方法每次迭代计算复杂度仅为O(n)，适合实时或在线应用。<br>
◆在测试案例中，其计算速度比IPOPT基准方法快约50至60倍，显著提升优化效率。<br>
◆仿真和多平台真实飞行实验验证了该方法在节能效果、计算效率和实际适用性方面的有效性。</details></td></tr>
<tr><td>2026.06.30</td><td><a href="https://arxiv.org/pdf/2606.31101">Efficient Sim-to-Real Transfer of World-Action Models from Synthetic Priors</a><details><summary>摘要</summary>◆论文首次验证了世界-动作模型可仅依赖合成先验实现真实机器人操作的零样本迁移。<br>
◆方法基于Cosmos Policy，将视频扩散模型适配为视觉-运动控制策略，用于生成和执行动作。<br>
◆作者构建了带大规模域随机化的仿真环境，并利用AnyTask运动规划流水线自动生成示范数据。<br>
◆在物体举升、开抽屉和抓取放置任务中，每个任务仅使用约800条合成示范，完全不依赖真实示范。<br>
◆真实Franka机器人零样本部署平均成功率达到35%，表明该路线可显著降低真实数据采集成本。</details></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30940">Motion Planning in Compressed Representation Spaces</a><details><summary>摘要</summary>◆论文提出了一种生成式运动规划框架，将深度学习的数据先验与基于搜索/优化的模型规划方法统一起来。<br>
◆其核心是训练高压缩率自编码器，把轨迹表示为具有层级粗到细结构的离散潜空间token。<br>
◆规划阶段不直接在原始轨迹空间搜索，而是在压缩后的token空间中搜索，从而显著降低维度并提升效率。<br>
◆该方法支持在测试时优化任意目标函数，无需针对特定任务重新训练，兼具灵活性和泛化能力。<br>
◆实验在nuPlan和Waymo Open Motion Dataset上验证了其在闭环运动规划与多智能体场景生成中的有效性，能生成真实且高质量的行为。</details></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30817">TAPE: Tether-Aware Path Planning for Autonomous Exploration of Unknown 3D Cavities Using a Tangle-Compatible Tethered Aerial Robot</a><details><summary>摘要</summary>◆提出TAPE，首个面向未知三维洞穴自主探索的系绳感知路径规划方法，同时优化飞行距离与放绳长度。<br>
◆采用两级层次架构，基于“缠绕主要受局部路径影响”的观察，将全局探索与局部系绳管理解耦。<br>
◆全局层使用前沿点规划并求解TSP，以尽量缩短整体探索路径。<br>
◆局部层通过可调决策函数在路径代价和系绳长度之间权衡，提升对最大系绳长度约束的满足能力。<br>
◆仿真与实地测试表明，该方法仅比纯TSP路径平均多4.1%距离，却将系绳超限问题从47%案例降至0%。</details></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30694">DSIP: A Dynamic Coordination Planner for Signal-Free Intersections using Diffusion-Model-Based Multi-Agent Motion Planning</a><details><summary>摘要</summary>◆论文提出DSIP，一种基于扩散模型的无信号交叉口多智能体运动规划框架，将路口控制从传统相位切换转向连续车辆轨迹协同优化。<br>
◆DSIP利用生成式扩散过程同时规划多车轨迹，在理想通信与执行条件下评估该策略的理论性能上限。<br>
◆该方法面向联网自动驾驶车辆，通过软件定义的轨迹级协调减少停车等待和启停行为，释放路口潜在通行能力。<br>
◆作者在SUMO中针对多种四岔路口场景进行实验，验证了DSIP在不同交通密度下的适用性。<br>
◆结果表明，DSIP相比固定配时信号和先进强化学习控制器显著降低平均延误、提高平均速度，尤其在中高流量下优势更明显。</details></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30575">MOAR Planner: Multi-Objective and Adaptive Risk-Aware Path Planning for Infrastructure Inspection with a UAV</a><details><summary>摘要</summary>◆提出MOAR路径规划器，面向基础设施巡检中无人机近距离避障与动态风险并存的自主导航问题。<br>
◆构建多目标风险感知框架，可在任务过程中实时权衡安全性、飞行时间与能耗。<br>
◆设计融合预计算代价地图、损伤代价和插入代价的风险感知代价函数，以刻画天气、通信、电池等变化风险。<br>
◆引入自适应速度规划机制，使轨迹不仅调整空间路径，也能根据风险和资源状态动态调整飞行速度。<br>
◆通过离散化状态与动作空间进行图搜索，并在仿真和真实飞行测试中验证其可实时生成性能覆盖约90%主流算法指标范围的轨迹。</details></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.30362">ReactiveBFM: Reactive Closed-Loop Motion Planning Towards Universal Humanoid Whole-Body Control</a><details><summary>摘要</summary>◆提出ReactiveBFM，将生成式运动规划与行为基础模型控制先验整合为实时闭环规划-控制框架，使人形机器人不再局限于预定义参考动作。<br>
◆通过“调度式前缀采样”课程训练，让规划器从带误差的物理状态中学习恢复策略，有效缓解级联开环方法的累积暴露偏差。<br>
◆设计异步重规划机制，解决自回归规划低频与全身控制高频之间的严重延迟不匹配问题。<br>
◆结合轨迹分块与时序集成，生成更连续稳定的空间参考，减少执行抖动，实现流畅的全身协调运动。<br>
◆在Unitree G1上实现大规模文本条件闭环动作，并支持零样本移动目标触达；仿真扰动测试中成功率达93.1%，较开环基线提升28.6%。</details></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.29755">Multi-UAV Formation Cooperative Obstacle Avoidance and Adaptive Shape Deformation Control in Complex Environments Based on BI-APF-RRT and Affine Transformation</a><details><summary>摘要</summary>◆论文提出一种融合BI-APF-RRT与仿射变换的多无人机编队协同避障框架，兼顾复杂环境中的避障灵活性与编队完整性。<br>
◆以目标偏置的双向APF-RRT替代传统APF质心规划，提升全局路径搜索能力并缓解局部最优问题。<br>
◆通过改进人工势场和三次B样条插值，提高质心路径的平滑性、收敛速度和可飞行性。<br>
◆利用包含非均匀缩放与旋转的仿射变换矩阵，使编队可根据障碍物距离自适应变形。<br>
◆结合分布式跟踪控制律，使跟随者稳定跟踪领导者，实现编队不解散地安全穿越复杂障碍区域。</details></td></tr>
<tr><td>2026.06.28</td><td><a href="https://arxiv.org/pdf/2606.29566">Analyzing Uncertainty in the Spatial Representation of the Kinematic Bicycle Model</a><details><summary>摘要</summary>◆本文聚焦后轮驱动自行车运动学模型在轮位移和转向角不确定性下的协方差演化问题，服务于自动驾驶定位与路径规划。<br>
◆作者利用泰勒展开线性化非线性三角项，并推导了相关随机变量期望的闭式表达。<br>
◆论文给出了离散随机运动学模型协方差矩阵各组成项的较完整解析形式，弥补了以往结果不完整或不准确的问题。<br>
◆解析结果与蒙特卡洛仿真高度一致，验证了方法在实时不确定性传播中的近似精度。<br>
◆该研究有助于评估离散运动学模型的适用边界，并可用于移动机器人和自动驾驶车辆的SLAM与里程计自标定。</details></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.29065">A Unified Framework for Multi-Contact Path Planning in the Rolling Robot Systems</a><details><summary>摘要</summary>◆论文提出了一个面向球形滚动机器人多接触无滑移路径规划的统一框架，针对多物体接触状态耦合与非完整约束难题。<br>
◆基于Montana接触坐标公式，推导了紧凑的多球滚动运动学模型，将每个接触表示为五维堆叠状态。<br>
◆在球面接触流形上直接构建Voronoi路线图，并支持球冠障碍物和互斥区域的流形内碰撞检测。<br>
◆提出符合流形几何的log-exp平滑方法，将离散图路径优化为连续、平滑的表面路径。<br>
◆通过运动学提升与前向仿真验证路径的可行性，并系统评估平滑性、采样密度、计算时间与路径质量的关系。</details></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.28813">Human2Any: Human-to-Robot Transfer via Constraint-Aware Compositional Planning</a> · <a href="https://human2any.github.io/">代码</a><details><summary>摘要</summary>◆ Human2Any提出一种从人类视频向机器人操作迁移的框架，无需目标任务场景中的真实机器人示教数据。<br>
◆ 其核心表示是“物体-物体交互运动”，聚焦任务相关的场景变化，弱化人手与机器人形态差异带来的影响。<br>
◆ 方法学习可复用的物体中心交互先验，并将其与机器人端的可行性约束、运动规划进行组合。<br>
◆ 该组合式规划使同一人类经验可适配不同机器人本体、场景几何和任务上下文。<br>
◆ 实验在Franka桌面平台和RBY-1人形移动机器人上验证了其鲁棒的交互式操作能力。</details></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.28760">Vision-Language Models for Deployable Social Robot Navigation: Bridging Semantic Reasoning and Low-Level Control</a><details><summary>摘要</summary>◆本文系统梳理了视觉语言模型在社会机器人导航中的作用，强调其可为机器人提供语义理解、常识推理和自然语言交互能力。<br>
◆论文提出一个统一视角，将现有方法划分为高层VLM推理、低层规划控制以及连接两者的中间机制三部分。<br>
◆其核心创新在于提出结构化路线图，说明如何将VLM的高层语义判断可靠转化为空间接地、行为评估和可执行控制指令。<br>
◆论文突出混合架构的重要性，指出可部署系统不能仅依赖VLM，而需结合传统导航的实时性、安全性和稳定性。<br>
◆此外，文章综述了相关数据集与评估平台，并总结开放挑战，为构建可靠、合规、可落地的VLM社会导航系统提供参考框架。</details></td></tr>
<tr><td>2026.06.27</td><td><a href="https://arxiv.org/pdf/2606.28751">A Path-Space Formulation of Prediction in World Models: From a Single Action to Prediction, Planning, and Irreversibility</a><details><summary>摘要</summary>◆ 提出世界模型预测的“路径空间”表述，认为模型核心对象不是单步状态转移，而是未来轨迹上的概率测度。<br>
◆ 在潜在动力学近似马尔可夫的局部情形下，将该路径测度写成Onsager-Machlup作用量形式。<br>
◆ 统一解释预测、规划与不确定性：最可能轨迹、约束优化和涨落都可视为同一作用泛函上的操作。<br>
◆ 将潜在动力学分解为可逆与不可逆部分，并基于模型rollout给出熵产生的操作性度量。<br>
◆ 实验证明注意力不对称会随数据不可逆性而学习形成；强制对称化会抑制熵产生并损害不可逆长程预测，说明不可逆性可能是世界模型的计算资源。</details></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27644">CascadeOcc: Rethinking 3D Occupancy World Models with Cascaded VQ Representations</a><details><summary>摘要</summary>◆提出CascadeOcc，将3D占用世界模型的重点从依赖外部模态或大语言模型，转向挖掘占用表示自身的结构层次潜力。<br>
◆在自回归框架中引入级联VQ表示，以粗到细的方式从全局结构逐步恢复细粒度3D场景细节。<br>
◆设计多尺度空间架构，增强复杂驾驶场景中占用表示的表达能力和生成精度。<br>
◆加入TimeMixer建模多尺度时间依赖，形成空间与时间上的双重层次建模机制。<br>
◆在4D占用预测和运动规划基准上取得视觉中心方法中的领先性能，证明优化内在表示可替代对外部基础模型的依赖。</details></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27625">P-ARC: Exploiting Subproblem Independence for Parallel Multi-Robot Motion Planning</a><details><summary>摘要</summary>◆论文提出P-ARC，将自适应机器人协调方法ARC扩展为并行多机器人运动规划框架。<br>
◆其核心创新是利用ARC问题分解后形成的子问题独立性，并行化个体初始规划、冲突检测和冲突解决三个阶段。<br>
◆作者进一步引入OR并行多启动策略，结合ARC与P-ARC形成混合并行方法OR-P-ARC，以提升搜索效率和鲁棒性。<br>
◆实验覆盖最多128个机器人的2D移动机器人与平面机械臂场景，系统分析冲突规模和任务分布对并行性能的影响。<br>
◆在真实启发的多Panda机械臂场景中，P-ARC使用16个CPU核心相较顺序ARC获得接近4倍的规划时间加速。</details></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.27624">Physics-Guided Robotic Radiation Source Localization along Arbitrary Measurement Paths in Unstructured Environments</a><details><summary>摘要</summary>◆提出一种面向机器人辐射源定位的自动化框架，可在任意测量路径和未知非结构化环境中估计辐射源位置，无需专门规划接近辐射源的轨迹。<br>
◆核心创新是引入物理信息机器学习模型，将伽马射线传播、衰减等物理规律融入数据驱动定位过程，提升泛化能力与可信度。<br>
◆设计了物理启发的模型张量，用于处理由未知障碍物造成的衰减通量信号，并通过并行多模型计算增强定位精度和鲁棒性。<br>
◆该方法在高保真蒙特卡洛粒子输运仿真中，覆盖不同空间尺度、源类型、障碍材料与几何形状、机器人轨迹，验证了广泛适用性。<br>
◆论文还通过未纳入仿真的真实实验配置进行验证，并在实机部署中引入持续学习，推动机器人辐射感知从点式探测迈向空间智能。</details></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.27495">AO-ARC: Almost-Surely Asymptotically Optimal Multi-Robot Motion Planning with ARC</a><details><summary>摘要</summary>◆提出AO-ARC，一种anytime多机器人运动规划方法，兼具快速获得初始可行解和持续优化解质量的能力。<br>
◆将AO-x元算法适配到ARC，通过反复求解带makespan代价界的MRMP实例，把可行性求解器转化为渐近优化算法。<br>
◆利用ARC的自适应耦合/解耦机制，同时保持不同机器人组合下的一致代价界，从而提升扩展性与稳定性。<br>
◆给出理论证明，表明AO-ARC具备几乎必然的渐近最优性保证。<br>
◆实验覆盖不同协同复杂度的2D场景和真实应用相关的3D机械臂场景，显示其随机器人数量增加时比现有anytime方法收敛更快、更可靠。</details></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.27292">BOWConnect: Parallel Bayesian Optimization over Windows with Learned Local Cost Maps for Sample-Efficient Kinodynamic Motion Planning</a> · <a href="https://bow-connect.github.io/">代码</a><details><summary>摘要</summary>◆提出BOWConnect，一种面向动力学约束运动规划的双向并行采样框架，针对高维状态空间样本效率低、启发式代价不可靠和窄通道困难三大问题。<br>
◆将“窗口贝叶斯优化”作为学习型转向函数，使各并行工作线程在线学习局部代价地图与约束，引导采样到可行、无碰撞控制。<br>
◆采用从起点和目标区域同时扩展的双向树结构，显著提升复杂环境中的探索与连接效率。<br>
◆引入空间哈希进行快速连接查询，并结合边值问题求解器生成满足运动学/动力学约束的桥接轨迹。<br>
◆实验显示其在10个基准环境中达到100%成功率，并在窄通道、非凸空间及真实地面车和四旋翼部署中实现快速、无碰撞规划。</details></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.26858">PlanRL: A Trajectory Planning Architecture for Reinforcement Learning-based Driving Experts</a><details><summary>摘要</summary>◆论文提出PlanRL，将强化学习驾驶策略从直接输出油门/转向改为生成可规划的轨迹，提升了可解释性和与端到端规划架构的兼容性。<br>
◆方法将RL策略与基于多项式的轨迹规划器结合，使驾驶专家能够在更高层次的轨迹空间中决策。<br>
◆通过引入Frenet坐标系，复杂道路几何被转化为结构化的曲线坐标表示，降低了策略学习的空间复杂度。<br>
◆规划阶段加入运动学可行性检查，确保轨迹满足车辆物理约束，并缓解规划跟踪中的累积误差。<br>
◆在CARLA Offline Leaderboard v1和NoCrash基准上，PlanRL相比现有控制型RL专家显著提升驾驶分数和成功率，验证了其有效性。</details></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.26700">Learning Motion Feasibility from Point Clouds in Cluttered Environments</a><details><summary>摘要</summary>◆本文研究从原始RGB-D点云直接预测7自由度机械臂在杂乱场景中的抓取运动可行性，减少传统采样式运动规划器在不可行情形下的高计算开销。<br>
◆作者提出首个面向真实杂乱桌面环境的大规模基准，包含88个扫描物体、190个场景和270万条抓取可行性标签。<br>
◆论文系统比较了MLP、体素CNN和点云Transformer三类代表性模型，并在统一训练条件下评估其泛化能力。<br>
◆最佳模型GRASPFC-PTX利用点云Transformer建模复杂几何关系，在新物体测试上达到0.996 AUROC。<br>
◆该方法在保持高精度的同时显著快于SBMP，为任务与运动规划中的快速可行性筛选提供了实用学习方案。</details></td></tr>
<tr><td>2026.06.25</td><td><a href="https://arxiv.org/pdf/2606.26017">G2DP: Diffusion Planning with Spatio-Temporal Grid Guidance</a><details><summary>摘要</summary>◆ G2DP提出一种网格引导的扩散式自动驾驶规划器，解决现有扩散规划在去噪过程中缺乏密集环境约束、闭环执行不稳定的问题。<br>
◆ 其核心创新是构建可微的时空代价体，将未来占用概率分布与路线进度图融合，形成统一的安全与导航约束表示。<br>
◆ 该方法把代价体转化为连续安全能量函数，在推理阶段直接向扩散去噪过程注入密集梯度，引导轨迹避碰并沿路线高效前进。<br>
◆ 相比依赖稀疏实体几何查询或事后优化的引导方式，G2DP具备更强的场景感知能力，尤其适合密集交互交通。<br>
◆ 实验表明，G2DP在nuPlan闭环评测达到领先性能，并在interPlan和DeepScenario零样本迁移中保持高分，显著提升碰撞避免能力。</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.26413">PRISM: Efficient and Locally Optimal Probabilistic Planning with Reachability Guarantees</a><details><summary>摘要</summary>◆ PRISM提出了一种面向受运动不确定性、状态与控制约束影响的信念空间多查询规划算法，兼顾高覆盖率与低轨迹成本。<br>
◆ 论文给出了约束条件下状态协方差可控性的新理论结果，使信念空间规划可分解为确定性均值规划与协方差收缩。<br>
◆ PRISM避免依赖低效的采样连通验证或高代价鲁棒控制，从而提升受限信念空间中的可达性覆盖。<br>
◆ 算法引入在线局部优化机制，在保持可行性的同时降低信念空间轨迹的平均成本和成本方差。<br>
◆ 在温和假设下，PRISM证明了即使存在执行器和障碍物约束也能实现完整覆盖，并在仿真实验中显著优于现有方法。</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.26341">Scaling Nonlinear Optimization: Many Problems One GPU</a> · <a href="https://github.com/johnviljoen/jaxipm">代码</a><details><summary>摘要</summary>◆提出jaxipm：首个基于IPOPT思想、用JAX实现的GPU批量非线性规划求解器，可同时求解大量机器人NLP问题。<br>
◆面向GPU并行框架重构传统CPU串行NLP求解流程，使其能融入强化学习、MPC和仿真批处理管线。<br>
◆引入“异构迭代融合”以消除IPOPT中的复杂控制流，提升GPU可编译与并行执行效率。<br>
◆提出“迭代级批处理”以减少GPU空闲时间，提高多问题并发求解吞吐量。<br>
◆在多种四旋翼NMPC任务中验证，包括避障跟踪、多机无碰导航和杂乱环境导航，较IPOPT最高实现32.85倍吞吐提升。</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.25629">Event-Adaptive Motion Planning with Distilled Vision-Language Model in Safety-Critical Situations</a><details><summary>摘要</summary>◆论文提出EAMP框架，面向安全关键场景中由动态智能体异常行为引发的碰撞风险，实现事件自适应导航。<br>
◆其核心思想是避免在控制闭环中频繁调用大型VLM，从而降低推理延迟并保证实时执行稳定性。<br>
◆设计了提示可配置的语义事件触发器PC-SET，通过短时序视觉片段持续监测行为异常并按需触发语义干预。<br>
◆提出蒸馏版SemNav-VLM，利用物理验证的语义蒸馏将异常事件映射为离散策略级决策。<br>
◆进一步通过SMPC把高层语义策略转化为优化目标和几何参考的动态重配置。<br>
◆实验表明，该方法在物流安全关键场景中显著提升动态安全裕度，同时保持较高实时效率。</details></td></tr>
<tr><td>2026.06.24</td><td><a href="https://arxiv.org/pdf/2606.25503">AISPO: Enhancing Depth Reliability for Robotic Manipulation of Non-Lambertian Objects via Affine-Invariant Shape Prior</a><details><summary>摘要</summary>AISPO面向透明、高反光等非朗伯物体的机器人操作，解决原始深度缺失或畸变导致抓取规划失败的问题。<br>
◆提出一种深度补全框架，将多尺度RGB-D特征融合用于在复杂感知条件下恢复更可靠的深度。<br>
◆引入仿射不变形状先验，约束预测深度的几何一致性，减少灾难性深度错误。<br>
◆相比仅追求平均深度精度的方法，AISPO更强调物理可行性和结构完整性，使深度结果更适合抓取与运动规划。<br>
◆通过基准测试和真实抓取实验验证了其对未见物体、新场景的泛化能力，并显著提升透明物体操作成功率。</details></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24979">CKM-Driven Communication-Aware UAV Intelligent Trajectory Optimization for Urban Inspection</a><details><summary>摘要</summary>◆提出面向城市巡检多无人机任务的CKM驱动通信感知轨迹规划框架，将信道建模与路径决策统一起来。<br>
◆利用扩散模型构建时间累积信道知识地图，仅依靠稀疏观测即可重建高保真全局信道质量分布，降低飞行探测开销。<br>
◆设计全局到局部的图注意力网络-软演员评论家算法，实现巡检目标排序与连续轨迹控制的协同优化。<br>
◆图注意力网络解决复杂组合节点排序问题，生成兼顾任务效率和通信质量的巡检目标访问序列。<br>
◆软演员评论家算法进一步优化平滑飞行动作，并动态避开通信衰减区域，使无人机无需依赖实时信道反馈也能提升轨迹效率和通信可靠性。</details></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24631">Optimization-based Safe Trajectory Planning for Autonomous Ground Vehicle in Multi-Floor Scenarios</a><details><summary>摘要</summary>该论文面向多楼层场景下自主地面车辆的安全轨迹规划问题，提出了一个由任务规划和轨迹规划组成的整体框架。<br>
◆提出基于广义Voronoi图和多目标算法的任务规划策略，用于在各楼层中合理选择出口。<br>
◆采用优化方法生成高质量、安全可行的车辆轨迹，适应多楼层环境中的复杂约束。<br>
◆设计了热启动的分层规划框架，以提升优化求解速度并保证快速收敛。<br>
◆提出相关约束计算方法，减少复杂障碍物带来的约束数量，降低轨迹规划计算负担。<br>
◆通过仿真实验验证了该框架在多楼层场景中的可行性、效率和安全性。</details></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24483">Adaptive Machine Learning Framework for UAV Trajectory Optimization in O-RAN</a><details><summary>摘要</summary>◆论文提出面向O-RAN架构的无人机轨迹优化框架，将UAV作为开放无线单元用于6G动态覆盖增强。<br>
◆核心创新是引入增强型持续迁移学习，避免每个新环境都从零训练，提升跨场景适应效率。<br>
◆框架维护预训练模型库，并通过模型选择机制匹配最相似环境，实现更精准的知识迁移。<br>
◆当缺乏相似模型时，系统使用可持续优化的备用模型，保证新场景下的基本轨迹规划性能。<br>
◆论文结合真实城市地图和射线追踪提升训练可靠性，仿真显示其收敛时间较从零训练降低44%至56%，较传统迁移学习最多降低40%。</details></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24462">Varying Bundle Size Reactive Multi-Task Assignment using Selective Cost Estimation for Multi-Agent Systems</a><details><summary>摘要</summary>◆提出一种面向多机器人系统的可扩展反应式多任务分配框架，解决高精度任务执行成本估计昂贵导致实时性不足的问题。<br>
◆设计分布式两阶段、多保真度的任务束生成方法，先用低保真启发式快速搜索候选任务束，再对最有前景者进行高保真路径规划验证。<br>
◆支持动态变化的任务束大小，缓解传统组合拍卖中任务束枚举带来的指数复杂度。<br>
◆通过中央协调器求解集合打包问题，在保证全局可行性的同时最大化整体效用。<br>
◆仿真结果表明，该方法在多种环境中提升了反应式拍卖分配性能，并且无需暴露智能体状态和内部成本模型。</details></td></tr>
<tr><td>2026.06.23</td><td><a href="https://arxiv.org/pdf/2606.24051">DriveStack-VLA: Render-Teacher Alignment for BEV-Based DeepStack Vision-Language-Action Model</a><details><summary>摘要</summary>◆ DriveStack-VLA面向VLA自动驾驶模型空间智能不足的问题，将BEV表征引入大语言模型解码器，使策略具备更强的度量几何和俯视场景理解能力。<br>
◆ 其DeepStack式连接把顶视结构信息与视觉语言推理深度融合，弥补仅依赖透视图像token和语言先验的缺陷。<br>
◆ 论文提出Render-Teacher Alignment，通过栅格化图像教师对齐真实图像的感知关注，提升对安全关键线索的覆盖与利用。<br>
◆ 为解决多模态轨迹选择难题，作者设计head-based self-critique模块，对采样轨迹排序并按需细化最优轨迹。<br>
◆ 实验显示该方法在NAVSIMv1、NAVSIMv2和闭环Bench2Drive上取得强性能，验证了BEV空间 grounding、感知对齐与自我评估规划的有效性。</details></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23585">Decentralized Autonomous Traffic Management through Corridor Networks</a><details><summary>摘要</summary>◆论文提出一种面向高级空中交通走廊网络的去中心化自治交通管理方法，以应对高密度载人/无人航空器协同难题。<br>
◆其核心创新是将多智能体强化学习从单走廊场景扩展到包含汇入、分流等结构的多走廊网络。<br>
◆训练策略可在更复杂网络中零样本迁移，无需集中式协调或重新训练。<br>
◆实验表明，该方法对交通密度变化、网络几何差异和异构飞行器性能具有良好泛化能力。<br>
◆仅依赖局部的进入、穿越和退出协同行为，系统仍能实现较好的边界遵循、完成率、速度、路径效率和安全间隔保持。</details></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.23557">Dense Reward for Multi-View 3D Reasoning with Global Maps and Local Views</a><details><summary>摘要</summary>◆提出DR-MV3D，一个面向多视角3D视觉问答的地图驱动学习框架，用密集、可验证奖励缓解仅靠答案级监督导致的跨视角推理不一致问题。<br>
◆将任务分解为全局3D地图构建、问题条件下的视角轨迹规划，以及基于局部视图的自我中心 grounding 与答案预测。<br>
◆设计全局一致性奖励，利用冻结的3D视觉基础模型生成几何一致伪标签，监督模型学习可靠的场景地图。<br>
◆设计局部轨迹奖励，直接约束有序视角选择过程，提升多步空间推理中的视角规划能力。<br>
◆通过GRPO进行轨迹级策略优化，并在MindCube、VSI-Bench和BLINK(MV)上优于强多图像基线，证明过程级密集监督对MV3D-VQA有效。</details></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.22838">FPAS: Frontier-Based Path Planning with Adaptive Sampling for Large-Scale Unknown Environments</a><details><summary>摘要</summary>◆ FPAS提出了一种面向大规模未知环境的前沿驱动路径规划框架，专注于提升长距离目标到达任务的效率。<br>
◆ 该方法重新定义并利用frontier概念，不仅用于探索未知区域，还用于引导机器人朝目标方向持续推进。<br>
◆ 在遇到死胡同或低效路径时，FPAS可基于frontier选择更有潜力的子目标，从而实现有效回退与重规划。<br>
◆ 论文引入基于frontier开放度指标的自适应采样机制，在开阔区域稀疏建图以降低计算开销，在狭窄通道保持较高采样密度以保证连通性。<br>
◆ 实验表明，FPAS在保持较强目标到达能力的同时，相比基线方法显著提升了计算效率，适合大规模未知环境导航。</details></td></tr>
<tr><td>2026.06.21</td><td><a href="https://arxiv.org/pdf/2606.22671">Interpolations: a linear algebra approach</a><details><summary>摘要</summary>◆本文提出一个统一的线性代数插值框架，将拉格朗日插值、Hermite样条和三角插值等问题表述为有限维函数空间对偶空间中的线性泛函条件。<br>
◆论文建立了通用的存在唯一性定理，使插值问题可通过维数匹配与泛函线性无关性来判定。<br>
◆作者推导了与给定插值条件对偶的基函数显式公式，从而可高效构造插值函数。<br>
◆该框架扩展到三角插值，给出闭式对偶基并分析退化条件。<br>
◆论文还处理异构传感器场景，即不同位置给定函数值与导数，并展示其在轨迹规划和信号处理中的应用潜力。</details></td></tr>
<tr><td>2026.06.21</td><td><a href="https://arxiv.org/pdf/2606.22670">Semantic-Aware Autonomous Exploration for UAVs in Unknown Indoor Environments</a><details><summary>摘要</summary>◆提出一种面向未知室内环境的语义感知无人机自主探索框架，将语义信息融入传统基于几何的探索流程。<br>
◆在Dynamic Exploration Planner基础上，增量构建PRM并增加语义层，使路线图同时表达空间连通性与场景语义价值。<br>
◆设计语义奖励函数，优先引导无人机探索包含关键物体或结构的高信息量区域，从而提升探索效率。<br>
◆通过持续更新路线图，实现更高效的前沿选择与路径规划，适应探索过程中不断变化的环境认知。<br>
◆在ROS Noetic与Gazebo中基于RGB-D传感器验证，实验表明该方法达到90%至94%的覆盖率，并相比几何方法减少探索时间和飞行距离。</details></td></tr>
<tr><td>2026.06.21</td><td><a href="https://arxiv.org/pdf/2606.22534">LAWNs Meet SWIPT: Beamforming and Power Splitting Optimization for Predictive Control</a><details><summary>摘要</summary>◆论文首次面向SWIPT赋能的低空无线网络，研究多天线基站同时向多架UAS传输控制信息与无线能量的联合设计问题。<br>
◆针对存在多个移动禁飞区的场景，引入流函数理论构造平滑且安全的参考轨迹，实现无碰撞路径规划。<br>
◆建立实时联合优化框架，同时优化控制输入、发射波束成形向量和功率分割比例，以兼顾轨迹跟踪精度与能量可持续性。<br>
◆提出两阶段求解方法：先基于MPC生成预测控制输入，再结合SDR与SCA高效优化通信与能量传输变量。<br>
◆论文证明了所用SDR在该问题中的紧性，并通过仿真表明该方案在跟踪精度和能量收集方面显著优于基准方法。</details></td></tr>
<tr><td>2026.06.19</td><td><a href="https://arxiv.org/pdf/2606.21792">THREAD: Trajectory Planning for Hybrid Rigid-Soft Manipulators with Environment-Aware Diffusion</a><details><summary>摘要</summary>◆提出THREAD，首个面向刚柔混合机械臂的扩散式轨迹规划器，专门解决狭窄孔洞穿越等受限环境操作难题。<br>
◆方法学习在局部环境几何条件下物理可实现的骨架轨迹生成先验，而非仅在自由空间规划。<br>
◆将刚性段与软体段联合建模，避免独立规划带来的运动学耦合失配问题。<br>
◆引入受物理启发的损失函数，同时约束曲率、轨迹平滑性和碰撞风险，提升可行性与安全性。<br>
◆仿真结果显示THREAD达到92.4%任务成功率，碰撞次数比最强基线少5倍。<br>
◆系统还能以少量在线更新实现跨本体真实迁移，并成功穿过仅为软体段直径1.3倍的小孔。</details></td></tr>
<tr><td>2026.06.19</td><td><a href="https://arxiv.org/pdf/2606.21438">Temporal logics and formal synthesis for robot planning and control</a><details><summary>摘要</summary>◆论文系统阐述了时序逻辑，尤其是线性时序逻辑和信号时序逻辑，如何用于精确描述机器人随时间变化的复杂行为需求。<br>
◆其核心贡献是将机器人规划与控制问题统一到“形式化规约—自动合成—可证明保证”的框架中。<br>
◆论文梳理了多类形式化合成方法，包括离散图搜索、博弈模型、采样式运动规划、轨迹优化和基于控制证书的方法。<br>
◆创新点在于强调从高层逻辑任务到低层连续控制之间的衔接，使机器人行为不仅可执行，而且可验证。<br>
◆论文还指出真实机器人部署中的关键挑战：模型精度、计算复杂度与可获得的严格保证之间需要权衡。</details></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20495">Increasing Resilience of Continuum Robots via Motion Planning Algorithms</a><details><summary>摘要</summary>◆ 本文面向连续体机器人韧性提升问题，系统研究了运动规划算法在多准则决策下对路径质量与执行时间的影响。<br>
◆ 作者将层次分析法AHP引入遗传算法和A星算法，用距离、电机损伤、机械臂损伤和精度四项指标综合评估路径优劣。<br>
◆ 论文的核心创新在于把“减少维护需求、延长运行时间”的韧性目标转化为可量化的路径规划评价准则。<br>
◆ 实验在两个模拟环境中进行，并结合真实机器人原型特征设计单路径点和多路径点场景，提高了验证的针对性。<br>
◆ 结果表明，遗传算法的运行时间对环境规模不敏感，且能生成更多样化路径，相比A星更有利于提升连续体机器人的韧性。</details></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20336">Autonomous Driving with Priority-Ordered STL Specifications Under Multimodal Uncertainty</a><details><summary>摘要</summary>◆提出一种面向自动驾驶的轨迹规划框架，将多项Signal Temporal Logic规范按词典序优先级组织，用于处理安全、舒适性和交通规则之间的冲突。<br>
◆该方法在规划中显式考虑周围交通参与者轨迹预测的多模态不确定性，使规范满足性在不确定环境下仍具有意义。<br>
◆框架能够在无法同时满足所有要求时，优先保证更高优先级规范，例如安全约束，再尽量优化低优先级目标。<br>
◆作者将该优先级STL formulation与Model Predictive Path Integral控制结合，实现可用于在线轨迹生成的求解方案。<br>
◆仿真实验表明，该方法能在现实多模态不确定场景中高效处理冲突目标，并生成更符合安全关键需求的驾驶行为。</details></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.16780">DIFF-IPPO: Diffusion-Based Informative Path Planning with Open-Vocabulary Belief Maps</a><details><summary>摘要</summary>本文提出了DIFF-IPPO框架，将开放词汇信念图生成器与基于扩散的规划器相结合用于信息性路径规划。<br>
◆提出将基于扩散模型的规划器引入信息性路径规划，突破了现有方法难以直接基于非高斯多模态信念图生成全局轨迹的局限。<br>
◆构建了结合开放词汇感知与扩散规划的流水线，使生成的轨迹能将传感器覆盖集中于高信念区域。<br>
该方法在多场景中取得了81.49%至86.55%的归一化检测得分。<br>
在模拟搜救任务中，五架无人机利用批处理条件轨迹生成，仅3.5分钟即可首次定位目标。</details></td></tr>
<tr><td>2026.06.17</td><td><a href="https://arxiv.org/pdf/2606.18601">Admittance-Based Surface Alignment for Human-in-the-Loop Robotic Visual Inspection</a><details><summary>摘要</summary>◆提出一种面向人机协同机器人视觉检测的实时闭环姿态控制流程，解决感知噪声、表面不规则和人工遥操作共同作用下的表面对齐问题。<br>
◆将操作员输入与视觉感知得到的表面法向对齐目标统一到导纳控制框架中，实现共享自治下的柔顺响应。<br>
◆创新性地把末端执行器建模为在黏性介质中运动的虚拟球体，用可解释的质量-阻尼系统生成同步、平滑的姿态调整。<br>
◆相比纯离线规划，该方法能够根据实时表面几何误差和人工指令动态修正运动，更适合工业在线检测场景。<br>
◆在6自由度机械臂上验证了系统的稳定法向跟踪能力，最终平均姿态误差达到0.4°，体现出较高精度。</details></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.18516">Task Allocation and Motion Planning in Dynamic, Cluttered Environments via CBBA and Graphs of Convex Sets</a><details><summary>摘要</summary>◆论文提出一种面向动态、杂乱环境的多智能体任务分配与运动规划联合框架，将CBBA分布式任务分配与GCS轨迹优化相结合。<br>
◆利用时间扩展的3D+time配置空间，GCS能够在存在静态和动态障碍的场景中生成安全且时间高效的最优轨迹。<br>
◆方法将任务分配与轨迹规划紧密耦合，使CBBA在决策时不仅考虑任务归属，还考虑智能体到达动态任务的时间和位置可行性。<br>
◆该框架支持动态任务如会合目标的分配，能够提供更准确的任务完成时间估计，从而提升分配质量。<br>
◆通过在3D+time空间中协调路径，系统可降低多智能体间碰撞风险，并在仿真杂乱环境中验证了有效性。</details></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.17982">LAGO Policy: Latency-Aware Asynchronous Diffusion Policies with Goal-Directed Collision-Free Planning for Smooth Manipulation</a> · <a href="https://lago-policy.github.io/">代码</a><details><summary>摘要</summary>LAGO Policy针对异步扩散视觉运动策略在真实机器人中易出现动作块间不连续、运动抖动和碰撞的问题，提出了一个兼顾平滑性、安全性与实时执行的统一框架。<br>
◆ 通过延迟感知的classifier-free guidance，将未来动作作为条件引入扩散策略，显著提升异步推理下的动作块间一致性。<br>
◆ 从示范数据中预测任务相关交互目标，使策略具备面向目标的避障与无碰撞轨迹规划能力。<br>
◆ 引入时空轨迹优化，对即将执行的动作进行低加加速度、可行性和安全性约束下的细化。<br>
◆ 将扩散策略生成、目标推断与轨迹优化整合到同一异步动作生成流程中，提升真实场景部署可靠性。<br>
实验表明，LAGO Policy在多种复杂操作任务中实现了更平滑、更安全的执行，并保持较高任务成功率。</details></td></tr>
<tr><td>2026.06.16</td><td><a href="https://arxiv.org/pdf/2606.17630">FLAP: FOV-Constrained Active Perception Planning for Prior-Map-Free 3D Navigation</a><details><summary>摘要</summary>◆本文提出FLAP框架，将主动感知直接融入未知复杂3D环境中的无人机轨迹优化，以兼顾安全性与飞行效率。<br>
◆其感知约束由无人机动力学推导，并在传感器坐标系中建模，从而更精确处理有限视场和探测距离。<br>
◆论文设计了速度触发的感知约束激活机制，使规划器能根据运动状态动态权衡避障感知与轨迹效率。<br>
◆方法引入带参数化起始时间优化的主动感知子轨迹段，降低因障碍物发现过晚导致的碰撞风险。<br>
◆该框架支持任意3D机动中的主动感知，无需依赖昂贵的感知感知前端路径生成器，并在仿真和真实实验中验证了对不同环境与传感器配置的鲁棒性。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.17216">Intermittent Strategic Cooperation of Two Selfish Agents on Graphs</a><details><summary>摘要</summary>◆该论文提出IC2PP问题，刻画两个自利智能体在图上追求各自目标时，如何在特定节点进行间歇性合作以降低自身路径成本。<br>
◆它将该问题建模为双人最短路径博弈，突出合作虽可互利但因任一时刻可偏离而具有战略脆弱性。<br>
◆论文系统刻画了纯纳什均衡联合策略的结构，证明稳定合作必须满足高度受限的形式。<br>
◆作者证明任意IC2PP实例至少存在一个纯纳什均衡，并给出多项式时间算法枚举所有相关均衡。<br>
◆在存在多个均衡时，论文引入基于讨价还价理论的均衡选择机制，并通过实验比较个体旅行时间与社会福利表现。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16600">WaveSync: Constrained Wavefront Optimization for Synchronized Co-Speech Gestures in Humanoid Robots</a> · <a href="https://github.com/pairs-lab/WaveSync}{WaveSync}">代码</a><details><summary>摘要</summary>本文提出了WaveSync混合框架，解决了人形机器人生成共语手势时难以兼顾语音同步与硬件运动约束的耦合难题。<br>
◆利用大语言模型将对话分解为结构化语义模式并分配逐词重要性权重，创新性地构建出连续的语义重要性波形。<br>
◆采用动态运动基元塑造手势轨迹，在增强手势表现力的同时严格保证了运动的运动学可行性。<br>
◆引入波前优化阶段，通过手势时长压缩与前向传播机制，实现手势与语音的峰值对齐并解决残余的运动学违规问题。<br>
实验表明该方法实现了高同步精度，在客观与主观评估中均超越基线，且各组件对生成富有表现力且符合运动学规范的手势均不可或缺。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16481">Steering Emotional Dynamics for Art Therapy: Controllable Narrative Script Generation through Hierarchically Guided LLM Agents</a><details><summary>摘要</summary>本文提出了EC-Script框架，一种基于大语言模型智能体的分层控制框架，解决了现有文本生成方法无法遵循指定情感轨迹以满足艺术治疗需求的问题。<br>
◆通过情感轨迹规划建立整体叙事方向，确保叙事的宏观情感走向受控。<br>
◆采用角色驱动的场景生成推进场景级情节发展，使情节逻辑与角色状态契合。<br>
◆利用情感控制的剧本编写调节角色局部情感变化，精细管理微观情感波动。<br>
实验表明，该框架生成的逐场景剧本与预设轨迹高度一致，在情感轨迹遵循度上显著优于基线方法。<br>
该研究实现了叙事生成中情感动态的有效导向，为AI辅助情感疗愈提供了可靠技术支持。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16480">HOLO-MPPI: Multi-Scenario Motion Planning via Hierarchical Policy Optimization</a><details><summary>摘要</summary>◆ 提出HOLO-MPPI框架，将离线高层策略学习与在线低层MPPI随机最优控制结合，用于无需逐场景调参的多场景运动规划。<br>
◆ 离线阶段学习一个在抽象动作空间中生成鲁棒计划的高层策略，并配合学习到的世界模型支持在线预测与评估。<br>
◆ 在线阶段让高层策略作为数据驱动的先验生成器，根据当前观测和目标动态参数化MPPI的采样分布，避免手工设计先验难以扩展的问题。<br>
◆ 通过MPPI在高层先验附近实时优化低层控制序列，使系统既具备跨场景泛化能力，又能适应局部扰动和随机交互。<br>
◆ 在自动驾驶任务中，论文设计了有效的高层动作空间和针对性的模型结构，并在多种驾驶场景中验证其优于传统MPPI和端到端RL基线，同时保持实时控制性能。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16386">Game-Theoretic Multi-Agent Reinforcement Learning for Swarm Trajectory Planning in Low-Altitude Wireless Networks</a><details><summary>摘要</summary>本文针对低空无线网络中多小区场景下无人机群轨迹规划存在资源块分配引发强战略耦合的问题进行研究。为了在通信吞吐量和任务完成效率之间取得平衡并解决多小区资源拥塞问题，作者提出了一种基于博弈论的多智能体强化学习框架。<br>
◆将多小区拥塞感知的无人机轨迹规划问题构建为具有通信与任务感知效用函数的合作随机拥塞博弈。<br>
◆提出一种集中训练分布式执行的多智能体近端策略优化算法，以在多小区资源拥塞下最大化社会效益。<br>
仿真结果表明，该方法在总体效用和任务成功率上优于多种基线算法，且能在实际训练预算内实现稳定收敛。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16274">GraphWorld: Long-Horizon Planning with World Models for End-to-End Autonomous Driving</a><details><summary>摘要</summary>针对现有端到端自动驾驶方法局限于短期规划且缺乏长期时序依赖建模的问题，本文提出了GraphWorld框架，通过隐式世界模型显式增强长视距规划能力。<br>
◆提出以自车为中心的交互图，基于空间距离自适应建模关键相邻智能体，并通过跨节点交叉注意力将关系上下文传播至规划查询。<br>
◆提出世界状态条件规划，通过建模自车与周围智能体的交互来学习以自车为中心的隐式世界表征。<br>
该表征捕捉了关键的交互动态与安全语义，并作为条件信号引导具有安全意识的长视距轨迹规划。<br>
实验表明，GraphWorld显著降低了碰撞率并提升了长视距规划性能，验证了其在复杂驾驶环境中的有效性。</details></td></tr>
<tr><td>2026.06.15</td><td><a href="https://arxiv.org/pdf/2606.16232">PolyMerge: Compressing 3D Gaussian Splats with Polytope Coverings for Provably Safe Resource-Constrained Navigation</a> · <a href="https://athlon76.github.io/PolyMerge-website/">代码</a><details><summary>摘要</summary>◆ PolyMerge将高保真的3D Gaussian Splatting场景压缩为轻量级凸多面体集合，显著降低导航所需的存储与计算开销。<br>
◆ 其核心创新是用凸多面体并集对3DGS中的障碍物进行可证明的保守外包络，从而保证不会低估碰撞风险。<br>
◆ 方法允许调节多面体数量，在表示保守性、路径可行性和实时计算成本之间灵活权衡。<br>
◆ PolyMerge进一步与控制屏障函数（CBF）结合，使无人机能够基于压缩场景模型规划可证明安全的无碰撞轨迹。<br>
◆ 论文通过仿真和Crazyflie无人机硬件实验验证了该方法在严苛机载算力限制下仍能实时运行，并在速度上优于基线方法。</details></td></tr>
<tr><td>2026.06.14</td><td><a href="https://arxiv.org/pdf/2606.15915">Identification of a Physics-Based Electrical Power Consumption Model for the Unitree G1 Humanoid Arm</a><details><summary>摘要</summary>本文针对Unitree G1仿人机器人的七自由度左臂，提出了一种基于物理的参数线性电功耗预测模型。<br>
◆该模型结合了执行器损耗项与基线扭矩校正，有效捕捉了重力补偿负载变化，并能准确预测负净功率轨迹。<br>
◆引入了成对交互项，成功建模了多关节同时运动时的功率耦合效应。<br>
模型参数通过机器人机载功率测量数据进行辨识，在897条多速度轨迹测试中R平方达0.933，且在未见速度轨迹上R平方达0.965，展现了出色的泛化能力。<br>
此外，对辨识参数的分析揭示了手臂各异的功耗特征，即粘性摩擦主导肩俯仰与腕关节，铜损主导肩偏航与肘部，库仑摩擦则主导肩横滚。</details></td></tr>
<tr><td>2026.06.14</td><td><a href="https://arxiv.org/pdf/2606.15594">Pixels to Proofs: Probabilistically-Safe Latent World Model Control via Parallel Conformal Robust MPC</a><details><summary>摘要</summary>◆ 提出SLS²框架，实现从像素输入到安全反馈运动规划的端到端控制，将学习型潜在世界模型与鲁棒MPC结合。<br>
◆ 训练动作条件联合嵌入世界模型，获得紧凑且近似马尔可夫的潜在状态，使梯度轨迹优化更高效。<br>
◆ 引入保形预测校准潜在动力学误差，为真实系统的不确定性构造概率有效的鲁棒误差界。<br>
◆ 结合GPU加速的系统级综合鲁棒MPC，在潜在空间中施加鲁棒约束以提升闭环安全性。<br>
◆ 进一步学习并保形化潜在约束检查器，使规划器能处理概率安全约束；实验显示其在视觉控制任务中同时提升到达目标能力和安全性。</details></td></tr>
<tr><td>2026.06.13</td><td><a href="https://arxiv.org/pdf/2606.15154">Task-Aware Environment Augmentation for Reliable Navigation via Shielded Conditional Diffusion</a> · <a href="https://scoda-diffusion.github.io/}">代码</a><details><summary>摘要</summary>本文提出了任务感知环境增强这一全新问题，即在给定地图和规划轨迹下，通过在环境中布置有限数量的视觉标记来保障机器人在不确定性下的可靠执行，并提出了SCoDA方法予以解决。<br>
◆翻转了传统研究视角，不再让机器人去适应缺乏观测的固定环境，而是通过优化标记布局让环境主动支持机器人的任务执行。<br>
◆利用条件扩散模型学习高性能标记布局的条件分布，并以环境、轨迹、扰动上下文和期望执行特征为条件进行生成。<br>
◆提出屏蔽采样器，通过推理执行过程中需要姿态纠正的关键位置，将扩散分布引导至任务相关且符合有限预算的增强方案。<br>
仿真和硬件实验表明，该方法显著提升了轨迹执行的可靠性并缩短了完成时间。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.17082">ParkingTransformer: LLM-Enhanced End-to-End Trajectory Planning for Autonomous Parking</a><details><summary>摘要</summary>◆ 提出ParkingTransformer，用大语言模型增强端到端自主泊车规划，提升长距离从道路到车位泊车的语义理解与可解释性。<br>
◆ 方法将轨迹查询与LLM隐式状态特征结合，直接利用历史信息和原始多视角传感器数据生成轨迹，避免依赖稠密BEV表示。<br>
◆ 引入3D位置编码，显式注入空间几何信息，弥补LLM在空间推理方面的不足。<br>
◆ 设计固定窗口流式历史处理机制，提高长时序信息建模效率和推理速度。<br>
◆ 采用粗到细解码策略逐步优化轨迹精度，并在CARLA和真实车辆实验中验证了较高的驾驶得分与泊车成功率。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14216">Short-Horizon Position Accuracy of Single-Track Models: Implications for Motion Planning of Autonomous Vehicles</a><details><summary>摘要</summary>自动驾驶运动规划依赖计算高效且准确的车辆模型，但目前缺乏针对模型短时域位置精度的系统性实车评估。本文通过实车专用实验识别参数，在多种驾驶工况下将三种单轨模型的短时域位置预测与实车测量数据进行了系统比较。<br>
◆首次系统性地评估了单轨车辆模型在短时域内的位置精度，填补了模型预测与真实测量数据对比的空白。<br>
◆揭示了模型复杂度、参数化质量与位置精度之间的权衡关系，打破了寻找单一最优模型的局限。<br>
◆为模型预测控制等运动规划应用中的车辆模型选择，提供了基于实际精度权衡的指导性见解。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.14063">Semidefinite Relaxations for Collision-Free Motion Planning</a><details><summary>摘要</summary>本文研究了无碰撞运动规划的半定松弛方法，将点机器人穿越球形障碍物的问题精确建模为多项式曲线上的非凸问题，并提出自然半定松弛。<br>
◆首次从理论证明，求解该凸松弛等价于在更高维空间中全局求解相关的运动规划问题，给出了松弛紧致性的充要条件与直观解释。<br>
◆提出对称性约简方法，使半定正定锥的规模仅与多项式阶数线性相关且独立于环境维度，显著缩小了问题规模。<br>
实验表明，该方法比直接使用SNOPT和IPOPT求解非线性规划快十至百倍，方差更低，能可靠找到原问题的局部最优路径。<br>
最后，该方法被成功用作RRT规划器中的凸转向函数，实现了具有C4连续轨迹的四旋翼最小抖动规划。</details></td></tr>
<tr><td>2026.06.12</td><td><a href="https://arxiv.org/pdf/2606.12910">Bounding Boxes as Goals: Language-Conditioned Grasping via Neuro-Symbolic Planning</a><details><summary>摘要</summary>论文核心贡献总结:<br>
该论文提出了GRASP(Grounded Reasoning and Symbolic Planning)框架,旨在实现开放词汇的桌面机器人操作任务。该方法利用预训练的视觉-语言模型(VLM)将自然语言指令转换为神经符号目标状态,并通过边界框检测管道将其与物理世界相对应,从而使机器人能够实时响应自然语言提示。在90次真实机器人实验中,该框架在三个难度等级上实现了73.3%的总体成功率,且无需任何任务特定的训练或微调。<br>
主要创新点如下:<br>
◆ 提出神经符号规划框架,将VLM的语言理解能力与符号化目标表示相结合,把自然语言查询转化为可执行的符号目标状态。<br>
◆ 采用边界框作为目标表示形式,通过检测管道将抽象语言概念与物理空间精准对接,避免了传统方法对固定颜色列表或硬编码坐标的依赖。<br>
◆ 实现真正的零样本开放词汇操作能力,无需数千次演示数据训练,即可解释&quot;顶层货架&quot;等抽象空间概念。<br>
◆ 相比于当前计算密集型的SOTA方法,该框架更加轻量化,降低了计算开销,更适合实时部署。<br>
◆ 在真实机器人平台上完成了多难度等级的系统性验证,证明了方法在实际场景中的可行性与泛化性。</details></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.14794">Computing Smooth Geodesics under Two-Sided Curvature Bounds with Applications to Robotics and Image Analysis</a><details><summary>摘要</summary>本文致力于解决计算物理与几何中极具挑战性的问题，即追踪受任意上下界曲率约束的极小路径。<br>
◆提出了一种基于哈密顿-雅可比-贝尔曼偏微分方程框架的新型曲率有界测地线模型，通过强制曲率范围约束对极小路径实现强几何控制，保证路径平滑且曲率受限。<br>
◆设计了针对哈密顿量及结合曲率边界的HJB PDE的离散化方案，为模型数值解的估计提供了高效求解器。<br>
该模型在机器人路径规划和图像曲线结构追踪等应用中展现出强大的能力。<br>
数值实验证明该曲率有界测地线模型是寻找满意路径的强大且鲁棒的工具。</details></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.13677">Mana: Dexterous Manipulation of Articulated Tools</a><details><summary>摘要</summary>论文核心贡献总结:<br>
该论文提出了Mana(Manipulation Animator),一个面向铰接式工具灵巧操作的通用sim-to-real框架,旨在解决灵巧机器人领域中协调内部自由度与接触丰富交互的难题。作者将灵巧操作重新诠释为动画生成问题,借鉴计算机动画的思想,采用由粗到细的流程,将程序化生成的抓取关键帧通过运动规划与强化学习转化为完整的操作轨迹。该方法在四种不同尺度和关节类型的铰接工具上均实现了抓取与手内操作的零样本sim-to-real迁移,为可扩展的铰接工具灵巧操作提供了新思路。<br>
主要创新点:<br>
◆ 首次将铰接式工具的灵巧操作问题重新表述为动画生成问题,借鉴计算机动画中的关键帧思想构建操作轨迹生成范式。<br>
◆ 提出由粗到细的Mana流程,将程序化生成的抓取关键帧通过运动规划和强化学习相结合,转化为高质量的操作轨迹。<br>
◆ 数据生成过程高度自动化,用户仅需几次鼠标点击即可指定功能性可供性,每个工具配置耗时不到一分钟,大幅降低人工成本。<br>
◆ 在四种不同尺度与关节类型的铰接工具上验证了零样本sim-to-real迁移能力,包括抓取与手内操作两类任务。<br>
◆ 填补了以往研究主要聚焦于刚性物体的空白,首次系统地解决铰接式工具功能性抓取与操作策略的学习难题,具有良好的可扩展性。</details></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.13605">Distribution-Agnostic Robust Trajectory Optimization via Chance-Constrained Reinforcement Learning</a><details><summary>摘要</summary>本文提出了一种基于机会约束强化学习的分布无关鲁棒轨迹优化框架,通过对不确定性仅要求可采样的方式,突破了传统方法对高斯分布等特定假设的依赖。该框架先离线计算确定性标称轨迹,再利用强化学习对其进行鲁棒化增强,并通过两个差异显著的航天轨迹问题(三维多脉冲地火转移与大气层精确定点火箭着陆)验证了方法的通用性与有效性,在保持概率可行性的同时,在上尾燃料成本上仍具竞争力。<br>
◆ 提出分布无关的鲁棒轨迹优化框架,初始条件与过程噪声仅需可采样,无需已知概率分布形式。<br>
◆ 采用&quot;标称轨迹+鲁棒化增强&quot;的两阶段设计,强化学习仅用于在确定性基线上施加结构化的仿射闭环修正律,包含前馈控制调整与时变反馈增益。<br>
◆ 通过基于轨迹采样的上尾分位数经验性地强制概率可行性,并利用协方差可行性惩罚约束终端散布。<br>
◆ 同一鲁棒化架构无需重新设计核心随机控制结构,即可跨异构航天轨迹规划问题(脉冲深空转移与连续推力大气着陆)迁移使用。<br>
◆ 在训练中未见的过程扰动以及有界均匀不确定性等非高斯场景下,验证了方法的泛化与鲁棒能力。</details></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.13497">SPARC: Reliable Spatial Annotations from Robot Demonstrations at Scale</a> · <a href="https://intuitive-robots.github.io/sparc-labeling">代码</a><details><summary>摘要</summary>本文提出了SPARC(带可靠性校准的机器人演示空间标注框架),这是一个风险感知的自动化标注系统,能够为机器人演示数据生成结构化空间标注(如边界框、物体轨迹、操作阶段标签)并为每条标注分配可靠性评分。针对现有自动化标注流程缺乏可靠质量信号、检测器置信度无法准确反映标注正确性的问题,SPARC利用机器人任务固有的时空结构生成可靠性信号,在减少噪声标签的同时保留更多有用样本。在涵盖多种机器人形态和场景的1.7k人工标注演示上,SPARC显著优于仅依赖检测的基线方法,且在高精度工作点下保留了三倍以上的样本。<br>
◆ 提出了首个面向机器人演示的风险感知空间标注框架SPARC,首次将可靠性校准引入自动化标注流程。<br>
◆ 创新性地利用机器人任务的时空结构作为可靠性信号来源,突破了传统检测器置信度校准不准确的瓶颈。<br>
◆ 提出Interaction-Aware Bench(IA-Bench)新基准,专门评估模型对机器人演示中被交互物体位置的定位能力。<br>
◆ 验证了无需人工标注或验证数据,基于SPARC标注微调的模型即可在物体定位和指向基准上达到同规模模型的SOTA水平。<br>
◆ 证明了基于SPARC标注训练的策略在杂乱、视觉模糊的真实场景中显著超越基线方法,具备实际落地价值。</details></td></tr>
<tr><td>2026.06.11</td><td><a href="https://arxiv.org/pdf/2606.13222">Proprioceptive-visual correspondence enables self-other distinction in humanoid robots</a> · <a href="https://euron-zc.github.io/humanoid-self-model/">代码</a><details><summary>摘要</summary>这篇论文研究了人形机器人如何在共享工作空间中实现自我与他者的区分,这是社交智能的基础前提。作者提出通过本体感觉与视觉的对应关系,使机器人无需身份标签或运动学模型即可自主学习自我识别能力。一旦建立自我区分,系统便能引导构建预测性自我模型,将关节配置映射到三维身体占据空间,从而捕捉身体随动作的变化。该方法在涉及人类或形态相同机器人的多智能体场景中均能可靠识别自身,并支持目标到达、避碰运动规划以及人机动作重定向等下游任务,为机器人在共享物理环境中与他者协同行动提供了具身自我表征的可行路径。<br>
核心创新点如下:<br>
◆ 首次提出基于本体感觉与视觉对应关系的自我-他者区分机制,完全摆脱对身份标签和预设运动学模型的依赖,实现真正自监督的自我识别。<br>
◆ 构建了从关节配置到三维身体占据空间的预测性自我模型,使机器人能够动态捕捉身体随动作变化的空间形态。<br>
◆ 验证了该方法在多智能体复杂场景下的鲁棒性,即使面对形态完全相同的同类机器人,系统仍能准确识别自身。<br>
◆ 将自我模型成功应用于目标到达、碰撞感知运动规划和人到机器人动作重定向等多种下游任务,展现了具身自我表征的实用价值与通用性。</details></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2606.12579">G-MAPP: GPU-accelerated Multi-Agent Planning and Perception for Reactive Motion Generation</a><details><summary>摘要</summary>该论文提出了G-MAPP,一个基于GPU加速的多智能体规划与感知框架,旨在解决非结构化动态环境中实时反应式运动生成的挑战。论文指出现有方法的主要瓶颈在于高保真环境下规划模块的运行时性能,以及感知与规划模块之间的时序集成问题。作者通过GPU并行化加速世界建模和基于向量场的规划过程,实现了在保持高质量世界表征的前提下的高效运算。该框架在7自由度Franka Emika机器人上进行了真实世界实验验证,GPU版本相比CPU版本达到最高5倍加速,并能在复杂杂乱场景下成功避障。<br>
核心创新点如下:<br>
◆ 提出了GPU加速的世界建模方法,在不牺牲环境表征精度的情况下显著提升运算效率,解决了高保真感知与实时规划之间的矛盾。<br>
◆ 设计了基于GPU并行化的向量场规划算法,通过并行状态探索实现准全局轨迹规划,相比CPU版本实现最高5倍的加速。<br>
◆ 实现了感知-动作环路的紧耦合时序集成,使用现成的深度传感器即可在动态杂乱环境中完成实时反应式运动生成。<br>
◆ 在真实7自由度Franka Emika机械臂上进行了定量与定性实验验证,证明该框架在简单和复杂物理场景下均能稳定避障。</details></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2606.12550">Foresight: Iterative Reasoning About Clues that Matter for Navigation</a><details><summary>摘要</summary>论文《Foresight: Iterative Reasoning About Clues that Matter for Navigation》针对开放世界中基于稀疏语言指令的无地图导航问题,提出了一种测试时迭代推理框架。该方法利用预训练视觉语言模型(VLM)发现与指令相关的新型环境线索(如坡道、标识、绕行路径等),并通过&quot;提议-批判&quot;循环不断优化运动规划,在6个真实环境中相较最先进基线平均任务成功率提升37%,每次任务干预次数减少52%,并能在Jetson AGX Orin上实时运行。<br>
◆ 提出Foresight测试时推理框架,让微调后的VLM在图像空间中交替执行运动规划提议与基于语言目标和视觉上下文的批判,实现执行前的迭代式规划精炼。<br>
◆ 突破以往方法依赖已知导航因素和闭集类别的局限,利用VLM发现开放集的、与指令相关的新颖线索。<br>
◆ 将线索识别与运动规划深度耦合,捕获依赖于具体规划的线索,而非传统方法中规划前一次性识别线索。<br>
◆ 通过人类反馈学习奖励模型,并在&quot;规划-批判&quot;循环中使用强化学习对VLM进行后训练,使批判与精炼过程对齐开放集的行为偏好。<br>
◆ 在离线评估与6个真实世界环境中验证了方法的有效性,且具备实时部署能力。</details></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2606.12070">Fibration Trees: A Unified Approach to Multi-Robot Motion Planning</a><details><summary>摘要</summary>本文针对多机器人运动规划中投影与分解缺乏统一框架的问题，提出了纤维化树这一全新方法。纤维化树由状态空间节点和表示高维到低维投影的纤维化边构成，为高维规划提供了统一的拓扑结构。<br>
◆通过将投影建模为纤维化，首次将顺序优先化、并行分解和任务空间投影统一在一个连贯的形式化框架中。<br>
◆提出基于快速探索随机纤维化树的Fibration-RRT规划器，该算法不仅推广了商空间RRT和离散RRT的策略并支持任务空间投影，还被严格证明具有概率完备性。<br>
在高达96自由度的32个场景中的实验表明，该算法能高效解决高维问题，确立了纤维化树作为多机器人运动规划统一框架的地位。</details></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2606.12027">Learning Unions of Convex Sets via Invertible Latent Decomposition for Path Planning</a><details><summary>摘要</summary>本文提出ILD框架，弥合了显式表示扩展性差与隐式表示缺乏硬保证之间的鸿沟。<br>
◆联合学习可逆映射与潜空间中显式凸多面体的组合，在潜空间规划后将路径解码回原空间，兼顾了复杂几何的扩展性与显式约束的安全可行性。<br>
◆提出能见度引导采样策略，有效保持凸集间的连通性以满足路径规划需求。<br>
实验表明，该方法在2D至14自由度环境中实现了更广覆盖、更好连通性与更高规划成功率，且测试细化后零假阳性。<br>
在14自由度双臂机械臂上，该方法实现了实时无碰撞规划，并能在真实部署中适应场景几何变化。</details></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2606.12019">MPPI-based Informative Trajectory Planning for Search and Capture of Drifting Targets with ASVs</a><details><summary>摘要</summary>本文针对自主水面航行器(ASV)在开放水域中搜索与捕获多个漂移目标(如海洋垃圾)的问题,提出了一种混合规划框架,通过结合长时域信息性轨迹规划与纯追踪制导控制,有效平衡了未知区域探索与已知目标跟踪之间的矛盾。该方法在动态环境下兼顾了搜索效率与捕获精度,并通过仿真实验和实船现场试验验证了其相较基线方法的优越性。<br>
核心贡献与创新点如下:<br>
◆ 提出了一种基于模型预测路径积分(MPPI)控制的时空信息性规划方法,利用采样式模型预测控制在长时域内直接优化连续轨迹,生成运动学层级的控制指令,克服了传统方法仅依赖简单制导行为和短期预测的局限。<br>
◆ 设计了一种多目标代价函数,融合搜索、跟踪以及安全可行性约束,使规划器能够在漂移目标动态变化的环境中自适应地权衡探索与跟踪。<br>
◆ 构建了搜索与捕获两阶段的混合规划框架,在拦截阶段切换至纯追踪制导控制器,实现对运动目标的物理捕获,提高了系统在实际任务中的完整性与实用性。<br>
◆ 在仿真和真实ASV的现场试验中均验证了该方法的有效性,证明其性能优于所选基线规划方法,具备工程应用价值。</details></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.11419">A Modular Dual-Camera Pipeline for Micro-Inspection Using Aerial Robots</a> · <a href="https://github.com/SaxionMechatronics/aerial_micro_inspection">代码</a><details><summary>摘要</summary>本文提出了一种名为aerial_micro_inspection的模块化双摄像头无人机微检管道，解决了传统巡检需近距离飞行、依赖先验几何信息及易受干扰丢失目标的问题。<br>
◆提出了双摄像头协同架构，利用广角立体导航相机获取目标表面、估计距离并分区，结合变焦云台检查相机在安全距离外捕捉微小细节。<br>
◆设计了基于视觉的反馈回路，在检查相机对大表面进行分区扫描时，有效补偿无人机运动带来的干扰，提升了窄视角下的覆盖鲁棒性。<br>
◆构建了基于ROS 2的开源模块化系统，无需目标先验信息，只需替换表面分割和微目标检测的模型权重即可快速适配不同应用场景。<br>
仿真与真实实验表明，该管道在干扰下具有鲁棒的覆盖率，并在树木害虫检测和温室昆虫高精度成像中表现出色。</details></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.11019">Diffusion Forcing Planner: History-Annealed Planning with Time-Dependent Guidance for Autonomous Driving</a><details><summary>摘要</summary>该论文提出Diffusion Forcing Planner框架，旨在解决基于学习的运动规划器在自动驾驶中因帧间扰动累积导致的时间不一致与轨迹不稳定问题。现有方法将历史作为静态条件易使模型盲目复制历史而无法适应新环境，DFP则通过历史引导控制来解决此局限。<br>
◆提出异构联合扩散过程，将轨迹分解为历史、当前与未来段并赋予独立噪声水平，对历史与未来段进行联合去噪。<br>
◆引入时间依赖的引导机制，在推理时应用无分类器引导，利用退火历史以可控方式引导未来轨迹采样。<br>
在nuPlan数据集上的闭环评估与消融实验表明，DFP在复杂驾驶场景中不仅取得了极具竞争力的性能，还能生成连续、稳定且可控的运动规划。</details></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.10986">Multi-UAV Active Sensing with Information Gain-based Planning and Belief Fusion</a><details><summary>摘要</summary>本文在真实精准农业场景中验证了一个多无人机主动感知框架，用于概率二元地形映射。<br>
◆提出基于因子图构建概率信念地图以有效表征空间依赖关系。<br>
◆引入基于信息增益的启发式路径规划引导无人机决策，其性能优于随机游走和扫描覆盖基线。<br>
◆系统评估了多无人机信息共享的空间权重与融合规则，发现简单权重比自适应权重更鲁棒，且贝叶斯等融合规则性能最优。<br>
实验表明该规划方法能更有效降低地图熵与误差，同时更宽视野提升了真实环境的覆盖与精度。</details></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.10579">LieIPM: Lie Group Interior Point Method for Direct Trajectory Optimization of Rigid Bodies</a><details><summary>摘要</summary>本文提出了一种直接在矩阵李群上进行刚体约束轨迹优化的结构感知框架，解决了传统欧式空间优化器忽略流形结构而导致的奇异性与病态问题。<br>
◆基于李群结构的二阶刚体模型，实现了高效的牛顿型更新并保留了底层几何特性。<br>
◆提出线搜索李群内点法以直接处理流形上的约束问题。<br>
◆利用李群变分积分器实例化该框架，并推导出利用群对称性的闭式内蕴导数。<br>
该方法从根本上保留了旋转运动的拓扑结构并避免了奇异性，数值实验证明其比现有方法具备更强的鲁棒性与更快的收敛速度。</details></td></tr>
<tr><td>2026.06.09</td><td><a href="https://arxiv.org/pdf/2606.07920">Combining Reinforcement Learning with Arc-search Interior-Point Method for Path Planning</a><details><summary>摘要</summary>本文针对含障碍物环境下的非线性和非凸路径规划问题，提出了一种结合强化学习与弧搜索内点法的新框架。该框架的核心贡献在于有效克服了单一方法的局限性，实现了两者的优势互补。<br>
◆创新性地将强化学习的实时决策能力与弧搜索内点法的寻优性能相融合，解决了机器学习路径非最优与优化方法实时性差的问题。<br>
◆利用强化学习在无需高保真模型的情况下快速生成可行路径，满足系统的实时性要求。<br>
◆引入弧搜索内点法对生成的路径进行进一步优化，确保路径在长度或时间等性能指标上达到最优或近最优。<br>
仿真结果表明，该方法显著提升了路径规划的综合性能。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.10192">Submodular Optimization with Applications to Decision and Control</a><details><summary>摘要</summary>本文综述了次模优化在决策与控制领域的理论、算法及应用，为子集选择问题提供了统一的组合框架。<br>
◆系统梳理了次模函数的结构特性、实际约束条件及单调与非单调最大化的最新近似算法与理论界限。<br>
◆强调实用且具近似保证的贪心算法，并通过曲率和次模比实现了依赖实例的算法精细化改进。<br>
◆明确了典型控制目标的次模性，指出可控性格拉姆矩阵的对数行列式等具有次模性，而稳态卡尔曼滤波误差等则不具备。<br>
此外，文章还探讨了传感器调度与多智能体协调等应用，并指出了跨领域的未来开放研究方向。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.10167">FlexPath: Learned Semantic Path Priors for Image-Based Planning</a> · <a href="https://github.com/FraunhoferIVI/FlexPath">代码</a><details><summary>摘要</summary>该论文提出了FlexPath，一个两阶段的路径规划框架，将路径的可行性与偏好解耦，解决了现有学习型规划器局限于最短路径目标的问题。<br>
◆提出两阶段解耦架构，第一阶段利用模仿学习从视觉地图中获取与任务无关的可行路径空间先验。<br>
◆引入可微路径形状目标，在第二阶段仅需在目标层面进行高效适应，无需重新学习路径结构，单一预训练模型即可适配多种规划标准。<br>
实验表明，在最短路径规划上，该方法比现有最优方法减少14.3%的搜索量并找到更低成本路径，同时在三个未见领域展现出强零样本泛化能力。<br>
在障碍物间隙任务中实现96.8%完全避障与低搜索成本，还可扩展至语义避障和航路点引导，且推理时与经典规划器兼容。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09958">Uncertainty-Aware Motion Planning for Autonomous Driving in Mixed Traffic Environment</a><details><summary>摘要</summary>这篇论文针对混合交通环境下自动驾驶运动规划问题,提出了一种考虑人类意图预测不确定性的强化学习方法UAMP。现有基于强化学习的方法通常将预测的人类意图作为确定性状态直接纳入观测,忽略了由行为多样性、感知噪声和部分可观测性带来的固有不确定性,容易导致不安全的决策。UAMP通过量化交互条件下的意图不确定性,并在价值学习中校正由此引发的偏差,从而在保持交通效率的同时显著提升了行驶安全性和舒适性。<br>
◆ 提出了面向混合交通的不确定性感知运动规划框架UAMP,首次将人类意图预测的不确定性显式建模并融入自动驾驶决策。<br>
◆ 设计了邻近感知的不确定性估计器,量化交互条件下的意图不确定性,并构建周围人驾车辆的联合意图分布。<br>
◆ 提出不确定性校准价值学习方法UCVL,针对将不确定意图直接纳入观测所导致的价值函数学习偏差进行修正。<br>
◆ 在多种混合交通场景下的大量实验表明,该方法相比现有方法在安全性和舒适性上有显著提升,同时保持了通行效率。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09719">Safe Polytope-in-Polytope Motion Planning and Control with Control Barrier Functions</a><details><summary>摘要</summary>本文提出了一种针对多面体外形机器人的安全局部运动规划与控制方法，确保机器人始终位于持续更新的凸自由空间区域内，避免了将机器人简化为点或圆的保守性。<br>
◆将包含条件表述为模型预测控制器中的离散时间控制障碍函数约束。<br>
◆安全约束的数量仅取决于局部自由空间几何与机器人形状，而非障碍物数量，且无需进行障碍物检测或分割。<br>
◆与传统基于多面体的避障方法相比，该方法的计算时间大幅缩减，最高可达91倍。<br>
该方法在仿真和硬件实验中均得到验证，在嵌入式计算机上实现了10赫兹的安全实时运动规划与控制，并能有效应对动态障碍物。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09620">Motion planning for hundreds of floating robots</a><details><summary>摘要</summary>本文针对大规模机器人舰队防碰撞运动规划中因智能体强耦合导致的计算困难，提出了一种面向水面全向漂浮机器人的可扩展规划框架。该框架能够在分钟级过渡和数千时间步下，根据稀疏关键帧在数秒内快速生成轨迹。<br>
◆基于初始化构建碰撞图，将强耦合问题分解为交互簇，并对其进行独立且并行的求解，有效提升了计算扩展性。<br>
◆引入鲁棒性机制处理常见的解耦病理问题，确保了复杂情况下的规划成功率。<br>
该方法在多达500个机器人的仿真中得到了验证，并成功应用于苏黎世湖24艘船只及2025年威尼斯双年展的真实世界演示。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09198">MASS: Deep Research for Social Sciences with Memory-Augmented Social Simulation</a><details><summary>摘要</summary>本文提出名为MASS的记忆增强型社会模拟新范式，解决了现有大模型深度研究智能体在社会科学领域缺乏洞察力与创造力的问题。该范式通过高真实度且面向研究的社会模拟，增强了智能体生成研究的创造力与实证基础。<br>
◆引入带有多层次社会规范约束的动态目标-路径规划，以有效引导模拟过程。<br>
◆构建多学科行为数据集，用于实现智能体记忆的冷启动。<br>
◆提出受艾宾浩斯曲线启发的结构化遗忘机制，确保模拟真实性。<br>
实验结果证明该方法有效，其整体生成质量较基础大模型提升6.81%，洞察力较强基线提升17.19%。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09188">Trajectory Optimization in Single and Dual-UAV Bearing-Only Target Localization</a><details><summary>摘要</summary>本文提出一种针对单和双无人机仅测角目标定位的轨迹优化方法，利用费舍尔信息矩阵将几何构型与飞行器机动性动态融合到优化框架中。<br>
◆提出谱加权FIM目标函数，在退化构型附近提供更优的梯度动态，使规划器能迅速脱离不良观测条件。<br>
◆在双无人机场景中引入交角正弦项，通过改善视线交角来优化三角测量几何，从而有效防止轨迹聚合。<br>
◆提出结合运动模型约束与粒子归一化的改进粒子群优化算法，确保轨迹的物理可行性并提升与目标函数的兼容性。<br>
仿真结果表明，该方法在单和双无人机场景下分别将中位定位误差降低了99.21%和69.70%，在远距离机动目标的长时定位中表现卓越。</details></td></tr>
<tr><td>2026.06.08</td><td><a href="https://arxiv.org/pdf/2606.09014">Deterministic versus Stochastic Optimization for Joint Path Planning and Dynamic Time Splitting in Multiple-UAV-Cached IoT Networks</a><details><summary>摘要</summary>本文研究了配备反向散射与缓存技术的多无人机无线供电物联网网络，旨在联合优化动态时间分割比、轨迹和发射功率以最大化总吞吐量。针对该非凸优化问题的挑战，论文的核心创新点如下：<br>
◆提出基于块坐标下降法的交替优化算法，并利用KKT条件推导出最优动态时间分割比的闭式表达式，大幅减少了计算时间。<br>
◆引入采用单点交叉、值变异和排序选择的遗传算法，全面评估并提供了该问题的随机优化求解方案。<br>
数值结果表明，这两种算法较基准方法实现了至少31%的吞吐量提升且计算时间更短。这充分验证了所提方案在缓存使能的无人机辅助物联网网络中的性能增益与实际可行性。</details></td></tr>
<tr><td>2026.06.07</td><td><a href="https://arxiv.org/pdf/2606.08828">Video2Sim2Real: Full-Stack Autonomous Dexterous Skill Acquisition from a Single Human Video</a><details><summary>摘要</summary>本文提出了Video2Sim2Real全栈框架，实现了从单个人类视频中自主获取机器人灵巧操作技能，克服了感知误差与具身鸿沟的挑战。<br>
◆提出以物体为中心的关键帧优化策略，在模拟器中利用物体信息优化机器人配置作为锚点来细化运动轨迹，确保操作对环境产生预期影响。<br>
◆设计了解耦的虚实迁移策略，通过模仿学习从含噪点云重校准配置以应对感知误差，并结合残差强化学习进行局部手指适应以克服交互动态变化。<br>
◆引入碰撞感知的运动规划模块，使习得的技能能够空间泛化至未见过的物体配置。<br>
实验表明该框架在多项任务中显著提升了模拟与真实环境下的成功率、安全性与轨迹连贯性。</details></td></tr>
<tr><td>2026.06.07</td><td><a href="https://arxiv.org/pdf/2606.08725">Real-Time and Accurate Collision-Free Teleoperation via Differentiable Constraint-Based Trajectory Planning</a><details><summary>摘要</summary>遥操作中仅控制末端执行器易导致机械臂自碰撞与环境碰撞，而现有的最优控制轨迹规划方法常采用球体近似降低几何精度，或近似导数导致收敛慢及计算耗时增加。本文提出了一种基于可微约束轨迹规划的实时无碰撞遥操作方法来解决上述问题。<br>
◆将基于凸优化对偶性的可微避碰约束新公式引入遥操作场景。<br>
◆采用胶囊体近似机械臂并用多面体表示环境，在保持可微性的同时显著提升了障碍物建模的几何精度。<br>
仿真和真实UR5e机械臂实验表明，该方法计算时间更短，实现了更平滑准确的无碰撞遥操作。</details></td></tr>
<tr><td>2026.06.07</td><td><a href="https://arxiv.org/pdf/2606.08513">Towards End to End Motion Planning and Execution for Autonomous Underwater Vehicles Using Reinforcement Learning</a><details><summary>摘要</summary>该论文提出一种端到端深度强化学习方法，直接将原始传感器数据映射为水下自主航行器的推进器指令，以替代传统复杂的工程流水线。<br>
◆提出分层强化学习架构，将任务分解为两个马尔可夫决策过程，即处理视觉声纳数据生成子目标的高层策略与将子目标转为推进器指令的低层策略。<br>
◆在训练框架上进行针对性设计，高层策略采用基于先验演示的强化学习与改进的SERL框架，低层策略结合软演员评论家算法与事后经验回放。<br>
在高保真模拟器中，该方法实现了成功避障，且轨迹长度与RRT星基线仅相差百分之四至百分之六。<br>
此外，该策略对模拟传感器噪声和低能见度展现出强鲁棒性，尽管在未见过的复杂障碍物形状上存在泛化局限。<br>
该研究最终证明了在极低计算硬件下，样本高效的端到端强化学习在水下导航任务中的巨大潜力。</details></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.08278">SIMPLE: Simulation-Based Policy Learning and Evaluation for Humanoid Loco-manipulation</a><details><summary>摘要</summary>本文提出了SIMPLE，一个用于人形机器人全身移动操作策略学习与评估的统一仿真试验台，解决了该领域缺乏可扩展和可复现基准的问题。<br>
◆该框架将MuJoCo的精确接触动力学与IsaacSim的照片级真实渲染相结合，构建了包含60项任务、50个室内场景和超千种物体的大规模环境。<br>
◆集成了基于运动规划的自动化轨迹生成和低延迟VR遥操作两条数据采集流水线，实现了高效且可扩展的数据收集。<br>
◆大规模集成并基准测试了包括轻量级模仿网络、视觉语言动作模型和世界动作模型在内的主流人形策略。<br>
实验证明仿真与真实世界性能高度相关，且在SIMPLE中训练的策略可零样本迁移至物理人形机器人，为人形机器人研究提供了坚实基础。</details></td></tr>
<tr><td>2026.06.06</td><td><a href="https://arxiv.org/pdf/2606.08136">Learning Predictive Control with Deep Koopman Operators for Autonomous Vehicle Motion Planning</a><details><summary>摘要</summary>本文针对自动驾驶运动规划中传统模型预测控制实时性差及强化学习缺乏控制理论结构的问题，提出了基于深度Koopman算子的学习预测控制框架。<br>
◆提出深度Koopman预测器，以数据驱动方式将非线性不确定车辆动力学提升至可解释的线性可观空间。<br>
◆通过滚动时域Actor-Critic学习，在每个预测区间生成闭环状态反馈策略，突破了传统MPC仅计算开环序列的局限。<br>
◆针对非凸环境约束，构建障碍物凸局部代理表示并定义势场函数，将其与梯度直接嵌入Actor-Critic结构实现安全感知策略学习。<br>
仿真与实车实验表明，该框架在多样避障场景中的安全性、计算效率和舒适性均优于基准方法。</details></td></tr>
<tr><td>2026.06.05</td><td><a href="https://arxiv.org/pdf/2606.07855">Path Planning Using Deep Deterministic Policy Gradient: A Reinforcement Learning Approach</a><details><summary>摘要</summary>本文针对威胁环境下自动驾驶车辆路径规划计算慢的问题，提出了一种基于深度确定性策略梯度的强化学习方法。该方法将威胁建模为圆形禁区，通过试错训练使智能体学习从当前状态到可行动作的直接映射以安全抵达目标。<br>
◆设计了包含终点吸引场、障碍物排斥场和控制能量惩罚的三部分奖励函数，有效引导智能体规划出倾向直线的安全路径。<br>
◆通过训练寻找能保证安全到达目的地的最大起始点集合，从而为任务规划提供关键的事前可行性评估信息。<br>
◆与传统伪谱最优控制方法对比表明，该方法在生成有效路径的同时计算速度显著更快，更适合实时应用场景。</details></td></tr>
<tr><td>2026.06.05</td><td><a href="https://arxiv.org/pdf/2606.06805">Lane Change Trajectory Planning for Personalized Driving Comfort and Mobility Efficiency</a><details><summary>摘要</summary>该论文针对换道轨迹规划中纵横向运动耦合及驾驶员个性化差异显著的问题,提出了一种神经网络驱动的轨迹规划方法,将三阶多项式轨迹生成器与学习模块相结合,能够在多样化驾驶条件下推断最优轨迹参数,从而同时兼顾驾驶舒适性与通行效率。通过代表性案例和蒙特卡洛仿真验证,该规划器在个性化数据充足时可实现个性化的舒适性与机动效率,在数据不足或不可获取的条件下也能保证轨迹的可行性。<br>
核心贡献与创新点如下:<br>
◆ 提出了融合三阶多项式轨迹生成器与神经网络学习模块的换道轨迹规划框架,实现了纵横向耦合运动的个性化参数推断。<br>
◆ 设计了共享主干加双分支头部的网络结构,一个分支负责保证全工况下的基础可行性,另一个分支负责捕获驾驶员对舒适性或通行效率的个性化偏好。<br>
◆ 引入基于误差胜出逻辑回归的统计门控机制,实现头部之间的自适应切换,使规划器能够根据驾驶情境上下文动态选择合适的输出分支。<br>
◆ 构建了在个性化数据稀缺或不可访问时仍能保证轨迹可行性的兜底机制,提升了方法在真实场景中的鲁棒性与适用性。<br>
◆ 通过代表性案例与蒙特卡洛仿真系统验证了该方法在个性化舒适性、机动效率和工况适应性方面的综合优势。</details></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06727">IDDMBSE: Integrating Data-Driven and Model-Based Systems Engineering for Trusted Autonomous Cyber-Physical Systems</a><details><summary>摘要</summary>该论文针对自主信息物理系统(CPS)开发中基于模型的系统工程(MBSE)与数据驱动的机器学习/人工智能方法长期割裂的问题,提出了一种名为IDDMBSE的集成方法论。该方法在传统MBSE的V型流程每一步骤中嵌入数据驱动闭环,以SysML、自主性栈以及混合式架构为支撑,并通过一套开源工具链加以实现,最后在受争议地形的Isaac Sim测试场中以可信自主地面机器人为案例验证了全生命周期的有效性。<br>
核心贡献与创新点如下:<br>
◆ 首次提出IDDMBSE方法论,在严谨的MBSE V型流程的每个环节原生融入数据驱动循环,填补了MBSE与ML/AI在系统工程层面缺乏统一方法的空白。<br>
◆ 开发了PERFECT工具,可将SysML系统架构自动映射为可执行的ROS自主性栈,实现大规模性能评估。<br>
◆ 提出TRADES-X工具,将设计空间探索分解为&quot;基于模型的优化&quot;与&quot;数据驱动评估&quot;两阶段,实现混合式权衡分析。<br>
◆ 构建了VERITAS统一保证工作流,将形式化验证、数据驱动验证与运行时验证整合到单一框架中。<br>
◆ 以可信自主地面机器人为完整案例,涵盖传感器选型、风险敏感路径规划、行为树任务验证、基于共形预测的鲁棒感知及多机器人协同保证等环节,并开源了配套的Isaac Sim测试场。<br>
◆ 展望了基于SysML v2/KerML重构IDDMBSE的路径,以实现语言原生的可组合性与更紧密的ML/AI集成。</details></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06366">Waypoints Matter: A Systematic Study for Sampling-Based Trajectory Planning</a><details><summary>摘要</summary>本文首次将采样式轨迹规划中的路标点放置视为一等设计变量，系统研究了其对规划器性能的直接影响。在固定轨迹基元和候选预算的条件下，研究跨越449种配置和五种地图，对比了三种路标点放置策略。<br>
◆揭示了路标点标称间距是驱动规划性能的核心因素，仅放置方式的差异就会导致规划可靠性产生巨大变化。<br>
◆发现调优后的均匀采样性能优于RDP*变体，且本文提出的曲率条件分配策略在复杂道路下具有稳定优势。<br>
研究结论指出间距应作为首要调优参数，几何感知策略仅适用于曲率密集且可行性受限的特殊走廊区域。</details></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06077">3D Underwater Path Planning via Generative Flow Field Surrogates</a><details><summary>摘要</summary>该论文针对自主水下航行器(AUV)在前进母船尾部进行发射与回收时需穿越复杂三维螺旋桨尾流的路径规划难题,提出用条件生成对抗网络(cGAN)替代高保真RANS CFD仿真,从而在保证流场精度的同时满足机载实时计算需求。作者将生成式流场代理模型嵌入三维能量加权A*路径规划框架,并在四种环境感知层级(均匀流、真实CFD、PatchGAN、2D3DGAN-SA)下对550种流况、共19800条轨迹进行了系统性基准测试,验证了生成模型在能量节省与高速尾流核心规避方面的实用价值。<br>
◆ 首次将两种cGAN架构(正则化PatchGAN和带自注意力的2D3DGAN)作为RANS CFD的即插即用代理,集成进三维水下路径规划框架。<br>
◆ 提出分层生成管线,仅依靠标量工况输入即可合成完整的128³体素三维流场,推理时间仅28-146微秒,相较RANS的数小时计算实现数量级加速。<br>
◆ 设计三维能量加权A*规划器,可直接利用生成的流场体积进行能量最优路径搜索,适配边缘计算设备部署。<br>
◆ 首次系统量化了cGAN预测流场在三维海事机器人路径规划下游任务中的实际价值:完整CFD感知可降低5.7-12.5%能耗、减少最高77.8%的高速尾流核心穿越,而cGAN代理可恢复其中约45-60%的收益。<br>
◆ 建立了覆盖550种流况、19800条独立轨迹的大规模对比评测基准,为生成式流场模型在水下机器人规划中的应用提供了量化证据。</details></td></tr>
<tr><td>2026.06.04</td><td><a href="https://arxiv.org/pdf/2606.06041">Sample-efficient Low-level Motion Planning for Robotic Manipulation Tasks via Zero-shot Transfer Learning</a><details><summary>摘要</summary>本文针对复杂机器人操作任务中样本高效的交叉熵方法性能受限的问题，提出了一种结合零样本迁移学习的iCEM+TL框架。<br>
◆提出iCEM+TL框架，通过将简单上游任务的关键iCEM参数迁移至复杂下游任务，实现知识的高效重用与零样本引导规划。<br>
◆引入奖励重设计机制，针对堆叠和货架放置等复杂操作进行任务分解，优化了特定任务的奖励函数以提升规划性能。<br>
仿真实验表明，该框架在复杂场景下的任务成功率最高提升了23%。<br>
在真实Franka Emika机器人堆叠任务上的进一步验证，证明了该方法的实际部署可行性。</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.05247">DiffSlack: Learning under Nonlinear Inequality Constraints via Learnable Slack Variables</a><details><summary>摘要</summary>本文提出DiffSlack可微投影层，解决神经网络中非线性不等式约束难以强制执行的问题。<br>
◆将不等式转化为带可学习松弛变量的等式，并作为网络输出预测，为阻尼高斯-牛顿投影提供数据驱动的热启动。<br>
◆设计可微投影层，将原始预测映射至增广可行流形，同时保持端到端可微性。<br>
◆引入两阶段课程学习策略，稳定训练并提升约束满足能力。<br>
在含200个非线性约束的路径规划中，该方法在同等预算下取得更高成功率与约束满足度，并降低对监督质量的敏感性。<br>
实车实验进一步验证了其生成轨迹的可执行性与工程实用价值。</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04600">Joint 3D Trajectory and Power Allocation for HAPs-UAV Bistatic ISARAC in Low-Altitude Networks</a><details><summary>摘要</summary>本论文提出了一种高海拔平台与无人机协同的双基地集成合成孔径雷达与通信系统架构，其中HAPs负责广域通信与波形发射，UAV利用机动性近距离接收回波以实现高分辨率SAR成像。核心贡献在于联合优化了UAV的三维飞行轨迹与系统的功率分配，以最大化地面用户的总通信速率，同时满足SAR成像的信噪比与分辨率约束、总能量预算以及无人机动力学限制。为解决这一非凸问题，作者开发了交替优化框架：功率分配子问题可得到闭式水填充解，而轨迹优化子问题则通过逐次凸近似和凸差规划高效求解。仿真结果证实了该方法在低空网络中同时保障连续通信覆盖与高精度感知的有效性。<br>
◆ 创新性地将HAPs与UAV结合构成双基地ISARAC系统，兼顾广域覆盖与近距离高分辨率感知优势。<br>
◆ 首次联合考虑通信速率最大化与SAR成像质量约束，建立了三维轨迹与功率分配的协同优化模型。<br>
◆ 提出基于交替优化、逐次凸近似和凸差规划的求解算法，功率分配获得闭式解，显著降低了计算复杂度。</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04515">Discussion on the Physics Problem of a Boat Crossing a River</a><details><summary>摘要</summary>该论文研究了非均匀流速下的船只过河问题，构建了恒定水流、线性分布和偶次幂函数分布三种流速模型。<br>
◆构建了包含偶次幂可调参数的多模型分析框架，有效模拟真实河流复杂的流速分布场景。<br>
◆结合矢量叠加与微积分方法，推导出固定航向角下船只空间轨迹的解析表达式。<br>
◆引入拉格朗日乘数法构建约束优化模型，求得了满足到达正对岸边界条件的最短时间最优航向角解析解。<br>
这些研究成果为内河船舶智能导航系统的路径规划提供了重要的理论支持。</details></td></tr>
<tr><td>2026.06.03</td><td><a href="https://arxiv.org/pdf/2606.04355">Think Fast and Far: Long-Horizon Online POMDP Planning via Rapid State Sampling</a> · <a href="https://github.com/RDLLab/ROPRAS3}">代码</a><details><summary>摘要</summary>本文提出了一种名为ROP-RAS3的新型近似在线POMDP求解器，旨在解决长视野部分可观察马尔可夫决策过程难以求解的问题。<br>
◆引入极快的基于采样的运动规划技术来采样状态空间并在线生成多样化的宏动作，利用这些宏动作引导信念空间采样并推断高质量策略，免去了现代求解器必须穷举动作空间的根本限制。<br>
◆在理论收敛性上，该方法收敛到近优参考解的速率取决于采样动作的数量而非动作空间的大小，从而大幅提升了规划效率。<br>
实验表明，在长达3000步前瞻和35维状态空间的复杂混合空间长视野POMDP中，该方法的成功率成倍超越其他最先进方法。<br>
此外，该方法的实用性也在真实物理机器人演示中得到了成功验证。</details></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.04158">Multi-Agent Next-Best-View Optimization for Risk-Averse Planning</a><details><summary>摘要</summary>本文提出了一种分布式风险感知多智能体下一最佳视角框架，用于未知环境下的安全路径规划，克服了集中式方法通信开销大与可扩展性差的缺陷。<br>
◆构建了基于局部三维高斯溅射地图的分布式协作机制，通过共识ADMM求解器联合最大化轨迹遮罩区域的预期信息增益。<br>
◆设计了极低通信开销的交互策略，各机器人仅需交换候选视角、轨迹描述符与标量信息增益值，无需共享原始传感器数据。<br>
◆提出了基于平均风险价值的碰撞风险建模方法，利用局部地图评估风险并动态调整遮罩半径与路径评分，确保轨迹安全性。<br>
◆多规模团队实验表明，该分布式方案在地图质量与安全性能上逼近集中式基线，同时将通信量降低了数个数量级。</details></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.04111">AgenticDiffusion: Agentic Diffusion-based Path Planning for Vision-Based UAV Navigation</a><details><summary>摘要</summary>本文提出AgenticDiffusion框架，解决了室内无人机导航中单视角观察导致的遮挡和全局场景推理受限问题。<br>
◆提出了多视角无人机导航框架，将语言引导推理、开放词汇目标定位、视觉扩散规划与NMPC控制整合于统一管线。<br>
◆设计了基于第一人称视角和俯视图的自适应视角选择机制，在轨迹执行前确定最具信息量的视角并生成任务计划。<br>
◆开发了视角特异性的扩散规划器，利用互补视角生成轨迹，减少了重复目标探索并提升了复杂室内环境下的导航效率。<br>
实验表明，该框架在四类真实场景的四十次试验中，实现了百分之八十的整体任务成功率和百分之百的轨迹生成成功率。</details></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03756">Neural Navigation Functions for Zero-Shot Generalizable Motion Planning</a><details><summary>摘要</summary>本文提出了神经导航函数，这是一种能够在未知环境几何中实现零样本迁移的学习型反应式导航函数。<br>
◆将数据驱动的适应性与结构化椭圆规划器结合，在学习目标的同时通过构造保留规划器结构。<br>
◆将内在拉普拉斯特征映射为局部偏微分方程系数，通过求解边界值问题生成全局一致的值函数。<br>
◆通过构造保证生成的策略无碰撞、具有单调下降性，且在目标处具有全局最小值。<br>
◆在任何参数设置下，该方法都具有线性可解的最优控制解释。<br>
实验表明，该方法实现了强大的零样本迁移，性能比直接预测值函数的规划器提升了高达五倍。</details></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03512">SPADE: Sketch-guided Path Planning Augmented with Diffusion Experts</a><details><summary>摘要</summary>针对现有模仿学习路径规划方法在未见环境中泛化能力有限及演示收集鲁棒性低的问题，本文提出了SPADE框架。<br>
◆基于ROS 2构建了一款全面改进的标注工具，提升了专家演示数据收集的鲁棒性。<br>
◆提出了一种新颖的训练策略，将基于扩散模型的增强技术集成到基线行为克隆模型中。<br>
实验表明，该方法的绝对位姿误差和弗雷歇特起始距离分别降低了39.1%和33.5%，且可训练参数减少了93.8%。<br>
此外，该框架在实现扩散级别泛化能力的同时，成功保留了最先进模型的实时边缘计算特性。</details></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03385">Grasp-Then-Plan with Failure Attribution: A Closed Two-Stage Framework for Precise and Generalizable Robotic Manipulation</a><details><summary>摘要</summary>本文针对机器人操作中抓取与运动规划耦合导致失败源模糊和低效试错的问题，提出了GTP-FA闭环两阶段操作框架。<br>
◆创新点一是学习失败归因模型，能泛化至未见抓取并生成稳定的失败模式分布以指导诊断优化。<br>
◆创新点二是在抓取模块注入任务级先验和风险惩罚，抑制不稳定或任务不兼容的抓取候选。<br>
◆创新点三是在规划模块针对高风险初始状态进行定向数据收集和微调，解决真正的规划瓶颈。<br>
仿真与真实实验表明，该框架在强化学习、模仿学习、扩散策略和VLA等多种基线设置下均显著提升了任务成功率。</details></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03296">Bridging Predictive Uncertainty and Safe Action: Sample-Conditioned Differentiable Planning for Autonomous Driving</a><details><summary>摘要</summary>本文提出一种新颖的样本条件可微分规划框架，成功弥合了高表达不确定性建模与可解释安全运动规划之间的脱节。<br>
◆提出基于条件扩散模型的样本条件规划机制，将生成的多样化未来轨迹样本直接输入可微分规划器，避免压缩为单一结果或依赖黑盒架构。<br>
◆引入经验条件风险价值尾风险约束显式缓解预测不确定性，使规划器能优化出对罕见且安全关键交互具有鲁棒性的物理可解释轨迹。<br>
◆提出场景上下文的有向图表示方法，显著提升了预测效果与计算效率。<br>
在Waymo和Argoverse 2数据集上的广泛开闭环评估表明，该框架在安全性、效率和舒适度上均显著超越现有基线。</details></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.02677">Motion Planning in Dynamic Environments: A Survey from Classical to Modern Methods</a><details><summary>摘要</summary>本文对2015至2025年间138篇动态环境运动规划文献进行了全面综述，弥补了现有研究多关注静态环境的不足。<br>
◆系统梳理了从经典到学习的各类方法，将其划分为采样、图搜索、模型预测控制、学习及传统局部规划五大类别。<br>
◆深入探讨了动态感知在运动规划中的关键作用，涵盖了利用相机、激光雷达和事件传感器检测与建模移动障碍物的技术。<br>
◆重点剖析了动态环境特有的挑战，如预测不确定性、人机交互和机器人冻结问题，并详细评估了各方法的原理与优劣。<br>
该综述为研究人员构建了理解动态环境下运动规划方法的结构化参考框架。</details></td></tr>
<tr><td>2026.06.01</td><td><a href="https://arxiv.org/pdf/2606.02016">Evaluating Real-World Generalizability of Algorithm Selection Models</a><details><summary>摘要</summary>本文系统性地研究了算法选择模型在合成与真实世界优化景观之间的泛化能力。研究跨越了学术基准与实际应用场景，揭示了现有模型在跨域迁移时的真实表现。<br>
◆构建了涵盖BBOB和CEC学术基准以及机器人轨迹优化和无人机路径规划等真实问题集的综合评估框架。<br>
◆通过系统的跨基准评估，深入分析了AS模型的跨域迁移表现，明确识别出泛化成功与失效的具体场景。<br>
◆揭示了当前AS方法在现实特定领域应用中面临的挑战，为开发更可靠且广泛适用的真实世界优化AS系统提供了重要指导。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-05">2026-05 · 47 篇</h2>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.31</td><td><a href="https://arxiv.org/pdf/2606.01425">Learning-based Directed Graph Abstraction of Combinatorial Spaces for Order-Preserving Search in Mixed-Combinatorial Nonlinear Optimization</a><details><summary>摘要</summary>针对混合组合非线性规划问题中传统编码方式引入伪关系、增加维度且需额外约束的缺陷，本文提出了一种基于学习的组合空间抽象方法。<br>
◆首次提出使用边场图网络对组合空间进行结构化抽象，将无向全连接组合图映射为指示改进方向的有向图。<br>
◆将该方向感知的抽象模型作为推荐系统，在仅搜索连续变量的优化框架中检索最适组合，提升了检索的可扩展性与可解释性。<br>
实验将该方法与粒子群和遗传算法求解器结合，在三个基准非线性问题上进行了测试。<br>
结果表明，相比使用索引组合的基线求解器，基于图神经网络的推荐系统在平均最优值和鲁棒性上均取得更优表现。</details></td></tr>
<tr><td>2026.05.31</td><td><a href="https://arxiv.org/pdf/2606.01367">ActMVS: Active Scene Reconstruction with Monocular Multi-View Stereo</a> · <a href="https://github.com/TrickyGo/ActMVS">代码</a><details><summary>摘要</summary>该论文提出了ActMVS，这是首个仅依赖单目视觉的主动场景重建框架，解决了传统方法依赖深度传感器增加成本，以及现有单目方法无法实时提供全局一致稠密深度的问题。<br>
◆提出视图因子图构建方法，用于指导多视图立体的深度预测。<br>
◆引入全局深度优化机制，实现在线生成高质量且全局一致的稠密深度图。<br>
这些创新使单目机器人或无人机能够实时维护高置信度的占据地图，实现安全的无碰撞轨迹规划与自主重建。<br>
实验证明该方法性能可媲美基于RGB-D的方案，极大提升了单目视觉的空间智能与实用性。</details></td></tr>
<tr><td>2026.05.31</td><td><a href="https://arxiv.org/pdf/2606.00985">Make Your VLA More Robust Without More Data By Interleaving Motion Planning</a><details><summary>摘要</summary>视觉-语言-动作模型在长视距任务中因目标难以维持和误差累积导致表现不佳，单纯增加微调数据无法解决此问题。为此，本文提出无需额外训练的运动规划与VLA交织框架MPVI。<br>
◆将基于模型的运动规划与VLA结合，利用开放词汇目标检测、前沿探索与运动规划，实现在杂乱场景中对远处或遮挡目标的定位与导航。<br>
◆设计了基于视觉语言模型的完成度检查与本体感受触发机制，有效解决模块间可靠切换的难题。<br>
实验表明，该方法在BEHAVIOR-1K基准上，任务进度相比顶级端到端基线提升了113%。这充分证明了MPVI框架在不增加数据前提下提升VLA鲁棒性的显著效果。</details></td></tr>
<tr><td>2026.05.31</td><td><a href="https://arxiv.org/pdf/2605.30190">Mean-Field Diffuser: Scaling Offline MARL to Thousands of Agents</a><details><summary>摘要</summary>这篇论文针对扩散式规划在多智能体离线强化学习中因联合轨迹空间维度爆炸而难以扩展的问题,提出了MF-Diffuser框架,将轨迹规划提升至轨迹分布的Wasserstein空间,利用混沌传播性质,仅用少量代表性智能体即可刻画整个种群的动态,从而支撑千级以上规模的离线多智能体强化学习。论文同时建立了端到端的次优性理论界,并通过三个均值场基准实验验证了方法在大规模和次优数据场景下的显著优势。<br>
核心贡献和创新点如下:<br>
◆ 首次将扩散规划提升至轨迹分布的Wasserstein空间,借助混沌传播性质用小规模代表性智能体子集刻画全种群动态,突破联合空间维度灾难,使离线MARL可扩展至上千智能体。<br>
◆ 提出价值加权的混沌熵目标函数,在保证生成保真度的同时实现回报最大化,协调了扩散模型的生成质量与策略优化目标。<br>
◆ 设计了分层的由粗到细策略,在去噪过程中渐进式扩展智能体种群规模,提升大规模场景下的生成效率与稳定性。<br>
◆ 给出包含四个可解释项的端到端次优性理论界,证明均值场近似误差以O(H²/√N)规模下降,且离线分布偏移不随种群规模N增长,理论上保证生成策略为近似均值场纳什均衡并给出显式收敛保证。<br>
◆ 在涵盖阶段博弈、序列动态与对抗团队竞争的三类均值场基准上取得多数最优表现,在次优离线数据和N≥10³的极端规模下增益最为显著。</details></td></tr>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00933">Generative Multi-Robot Motion Planning via Diffusion Modeling with Multi-Agent Reinforcement Learning Guidance</a><details><summary>摘要</summary>本文提出了一种结合去中心化生成式轨迹规划与多智能体强化学习引导的协调框架，用于解决多机器人运动规划中的交互与可扩展性难题。<br>
◆利用仅在单智能体数据上训练的扩散模型为每个机器人独立生成可行且多样的候选轨迹，保留了去中心化规划的可扩展性。<br>
◆通过多智能体强化学习训练的集中式价值函数引导反向扩散过程，采用基于梯度的策略和指数倾斜公式，将去噪分布偏向具有更高多智能体期望回报的轨迹。<br>
◆无需进行集中式联合规划或重新训练生成模型，即可实现具备交互意识的轨迹生成，有效减少智能体间冲突。<br>
实验表明，该价值引导规划将四机器人环境中的智能体干扰率从55.4%降至41.8%，成功在保持去中心化扩展性的同时实现了有效协调。</details></td></tr>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00857">From Cues to Horizons: Dynamic Risk Horizon Profiling for Trajectory Prediction</a> · <a href="https://github.com/bilab-nyu/RHP">代码</a><details><summary>摘要</summary>本文提出了一种名为风险水平剖面（RHP）的模块，通过连续可学习的势场模型来动态刻画未来时空的风险分布，从而将风险演化与不确定性引入轨迹预测任务，显著提升了预测精度与泛化能力。该方法在highD高速公路和SHRP2城市道路两个不同场景的数据集上进行了评估，相较基线实现了5秒RMSE降低25.0%和5秒minFDE降低29.1%的显著效果，证明了其对短时和长时预测的有效性以及跨场景的鲁棒性。该工作为自动驾驶车辆路径规划和战略选择提供了更贴近人类驾驶认知的风险感知支持。<br>
◆ 首次提出将未来风险水平剖面作为动态可学习的特征，而不仅仅将过去风险作为辅助信号，实现了对风险时空演化的显式建模。<br>
◆ 采用连续可学习的势场模型来量化车辆间时空接近度，避免了传统离散风险度量的局限性，支持自适应识别关键风险时刻。<br>
◆ 在highD和SHRP2两个不同驾驶环境数据集上验证了方法的通用性，并在近碰撞、碰撞等多样化风险场景中均取得显著性能提升。</details></td></tr>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00842">A Framework for Motion Planning with Temporal Logic Precedence Specifications via Augmented Graphs of Convex Sets</a><details><summary>摘要</summary>本文提出了一种运动规划框架，能够在避障的同时满足由信号时序逻辑片段表达的逻辑先后约束。该框架对包含障碍物、钥匙和门的环境进行建模，其中获取钥匙可解锁对应门并可能开辟通往目标的更短路径。<br>
◆基于对自由空间的精确凸分割，构建了增广凸集图，其分层结构精确编码了钥匙与门的先后逻辑。<br>
◆通过在增广凸集图中寻找最短路径，实现了同时选择最优钥匙收集序列与计算最优连续轨迹。<br>
该方法在有限的贝塞尔曲线参数化下提供了精确解，有效解决了具有时序先决条件的复杂运动规划问题。</details></td></tr>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00449">ROG-Grasp: Root-Oriented Geometry for Robotic Grasping and Placement</a><details><summary>摘要</summary>本文提出了ROG-Grasp框架，这是一种基于几何的机器人抓取与放置方法，通过RGB-D感知从农产品根部表面几何形状估计其朝向，解决了农业加工中的朝向感知操作问题。<br>
◆提出结合YOLO根部检测器与点云平面拟合推断根部法线，从而实现稳定的抓取姿态生成。<br>
◆设计了受朝向约束的笛卡尔运动规划，确保农产品能以一致的构型被放置。<br>
◆与视觉语言动作策略相比，该方法在抓取可靠性和准确性上更优，且执行速度更快。<br>
在番茄和洋葱的实验中，该框架在孤立与杂乱场景下均展现出高成功率和稳定的执行时间。<br>
这些结果证明了几何驱动感知在实际朝向控制操作任务中的有效性和实用性。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2606.00315">Coupling Language Models with Physics-based Simulation for Synthesis of Inorganic Materials</a><details><summary>摘要</summary>机器学习虽能提出新型无机材料，但复杂的物理过程和计算工具的缺乏使得合成规划极具挑战。本文提出了一个新型混合框架，通过结合热力学数据库与简化动力学模型来评估大语言模型在无机合成规划中的表现。<br>
◆将大语言模型与基于物理的模拟相耦合，构建了能够近似真实合成条件的评估框架。<br>
◆通过对比经典路径规划算法，揭示了大语言模型的隐式先验知识能够生成更具可行性的合成策略。<br>
该研究以铌氧系统为案例，突显了在复杂合成问题中大语言模型隐式先验的独特价值，为无机材料合成规划提供了新思路。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31376">LiftNav: Path Planning via Semantic Lifting in TSDF-Guided Gaussian Splatting</a><details><summary>摘要</summary>本文提出了LiftNav混合导航框架，解决了传统TSDF缺乏语义和高斯溅射几何软导致避障不精确的问题。该框架基于TSDF与高斯溅射双地图构建，实现了可靠的碰撞避障与物体级理解。<br>
◆设计了基于YOLO检测与TSDF三维提升的实时管线，无需密集三维嵌入即可实现灵活的语义导航。<br>
◆引入了基于铰链损失的碰撞惩罚机制，有效提升了轨迹的平滑度与安全性。<br>
◆结合B样条轨迹优化，在仿真实验中相比现有基线实现了百分之百的轨迹可行率和更短的路径。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31352">Haptic Sorter: A Unified Planning Framework for Online Shape Estimation and Real-Time Pose Inference</a><details><summary>摘要</summary>本文针对机器人操作中物体形状与姿态先验未知及传感器遮挡问题，提出了一个融合触觉感知、建模与操作规划的统一几何框架。<br>
◆引入贝叶斯优化指导触觉探索以推断物体形状，并利用超椭圆近似几何边界。<br>
◆自适应地构建编码物体几何的操作势函数，用于准静态机器人与物体交互。<br>
◆提出基于模型预测和触觉反馈的在线常微分方程，实现物体实时姿态推断。<br>
该框架在二维机器人分拣任务的仿真与真实多臂平台上进行了验证，证明了其在不同几何形状下的鲁棒性与泛化能力。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31314">AR Forcing: Towards Long-Horizon Robot Navigation World Model</a><details><summary>摘要</summary>该论文指出了基于扩散的机器人导航世界模型中，并行监督训练与自回归推理间的分布偏移导致长程预测不稳定的问题。为此，论文提出了AR Forcing自回归训练策略来消除这一偏差。<br>
◆将标准扩散损失整合进自回归训练循环，模型每步利用自身预测更新上下文并优化单步噪声预测，使其在训练时显式暴露于推理状态分布。<br>
◆无需引入额外判别器或分布匹配损失，完全保留原始扩散框架与采样器，方法简单且极易集成。<br>
◆在多个导航数据集上的实验表明，该方法显著提升了长程导航中图像生成的一致性与轨迹预测精度，增强了模型在复杂及未知环境下的鲁棒性。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.31271">DriveMA: Driving Vision-Language-Action Models with verifiable Meta-Actions</a><details><summary>摘要</summary>本文提出DriveMA框架，旨在解决驾驶视觉语言动作模型中语言与动作间的鸿沟问题，并在Waymo等数据集上取得了最先进的端到端规划性能。<br>
◆提出可验证的元动作，将未来自车运动转化为紧凑的语言域意图，并可通过轨迹标注管线构建以及基于规则的投影进行验证。<br>
◆引入动作中心的监督训练，有效利用元动作的可验证性来指导模型学习。<br>
◆设计数据高效的回合级信用分配强化学习框架，通过密集奖励与精确信用分配，显式对齐高级决策与低级轨迹规划。<br>
实验结果表明，即使是简单的元动作接口，只要具备可验证性并针对语言动作对齐进行优化，即可实现卓越的自动驾驶规划效果。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2605.30906">Trajectory Planning for Non-Communicating Mobile Robots using Inverse Optimal Control</a><details><summary>摘要</summary>该论文提出了一种新颖的轨迹规划与预测组合算法，以解决非通信移动机器人避障场景下的高效交互问题。<br>
◆利用逆最优控制方法，基于观测到的历史轨迹来估计所有机器人的未知目标状态。<br>
◆引入视角转换机制，每个机器人从其他机器人视角出发进行自我预测，并结合估计目标状态求解联合预测问题。<br>
◆将联合预测结果直接融入自身的轨迹规划中，实现预测与规划的深度耦合。<br>
仿真实验表明，在2至8个机器人的场景下，该方法使所有机器人到达目标的中位耗时缩短了9.8%。<br>
同时，该算法确保求解器始终能成功找到规划或预测问题的解，彻底避免了无解情况的发生。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.30053">A Radius-Sensitive Approximation Algorithm for Connected Submodular Maximization</a><details><summary>摘要</summary>本文研究连通子模最大化问题(CSM)及其有向版本(DCSM)和有向有根版本(DRCSM)。该问题在无线网络部署、路径规划、疫情传播和癌症基因组研究等领域具有重要应用。论文针对以最优解半径r为参数的近似比进行了显著改进,突破了此前最优的Ω(1/r)和Ω(1/√k)近似界。作者提出了一个多项式时间框架,对于(有向)CSM达到Ω(ε³/r^ε)的近似比,对于DRCSM达到Ω(δε³/r^ε)的双准则近似,其中规模约束最多被违反1+δ倍。<br>
◆ 首次将CSM的近似比从Ω(1/r)改进到Ω(ε³/r^ε),由于r≤k,该结果同时优于以k为参数的现有最优界Ω(1/√k)。<br>
◆ 提出核心算法GreedyRadius,可将任意以k为参数的双准则近似算法转化为以r为参数的同等近似比算法(至多相差常数因子),具有良好的通用性和可扩展性。<br>
◆ 为DRCSM设计了灵活的双准则近似框架,允许在近似比与规模约束违反程度之间进行可调节的权衡(δ可在[1/k,1]之间取值)。<br>
◆ 将算法框架统一推广到无向、有向以及有向有根三种CSM变体,扩展了问题的适用范围。<br>
◆ 引入参数ε实现近似比的精细调控,为不同应用场景下的算法性能优化提供了理论基础。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.29704">FLIP: Real-Time and Resilient Formation Planning for Large-Scale DIstributed Swarms via Point Cloud Registration</a><details><summary>摘要</summary>该论文提出了FLIP,一种面向大规模分布式无人机集群的实时、弹性编队规划方法,通过将编队位置分配问题转化为时空点云配准问题,实现了高性能且大规模的协同轨迹规划。核心思路是让每个智能体分布式地计算自身当前位置与所有其他智能体期望编队位置之间的匹配结果,从而获得最优编队位置序列(OFPS),并基于此优化协同编队轨迹。论文采用带有外点剔除机制的点云配准方法,有效阻止次优轨迹和失效智能体在协同网络中的传播扩散。最终通过120架无人机的大规模仿真验证了方法的有效性,并与SOTA方法进行了严格对比基准测试,展示了其优越性。<br>
◆ 首次将最优编队位置序列(OFPS)计算问题创新性地转化为时空点云配准(PCR)问题,为大规模编队分配提供了全新求解范式。<br>
◆ 提出基于带外点剔除的点云配准方法,可快速完成大规模编队位置匹配,显著降低计算复杂度。<br>
◆ 设计了具有弹性的分布式协同机制,通过外点剔除阻断次优轨迹和失败智能体在协作网络中的扩散影响,提升集群鲁棒性。<br>
◆ 实现了弹性、高效与分布式三者统一的轨迹规划框架,突破了传统方法在表示简化与全协作计算负担之间的权衡难题。<br>
◆ 在120架无人机规模的仿真场景中验证了方法的可扩展性,并通过严格基准测试证明其相较于SOTA方法的显著优势。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.29301">The Open Motion Planning Library 2.0</a><details><summary>摘要</summary>本文介绍了开放运动规划库(OMPL)的重大升级版本OMPL 2.0。OMPL自2008年首次发布以来,已成为运动规划领域的基石,提供了广泛的基于采样的最先进算法实现。经过近二十年的持续开发,该库不断扩展新的规划器、状态空间和问题表述,涵盖从渐近最优规划、惰性规划到约束运动规划及时序逻辑目标规划等多种功能。OMPL 2.0在此基础上进行了重大演进,旨在通过硬件加速实现实时运动规划,并与现代AI研究工作流无缝集成。论文同时回顾了OMPL与运动规划领域共同成长的历程,并讨论了该库对研究界的广泛影响。<br>
核心创新点如下:<br>
◆ 推出OMPL 2.0版本,作为运动规划库的重大演进,标志着该领域工具链的全新升级。<br>
◆ 通过硬件加速技术实现实时运动规划能力,显著提升了规划效率与响应速度。<br>
◆ 与现代AI研究工作流无缝集成,促进了传统运动规划方法与人工智能技术的深度融合。<br>
◆ 持续扩展多样化的规划器与状态空间,涵盖渐近最优、惰性规划、约束运动规划以及基于时序逻辑目标的规划等前沿方向。<br>
◆ 系统性回顾了OMPL与运动规划领域协同发展的历程,为后续研究提供了重要的参考与反思视角。</details></td></tr>
<tr><td>2026.05.28</td><td><a href="https://arxiv.org/pdf/2605.26430">Multi-Robot Box Transport over Different Surfaces with Decentralized Role-based Proportional Control</a><details><summary>摘要</summary>该论文提出了一种名为R2P2的异步分散式任务与运动规划方法，解决多机器人在不同倾斜度与摩擦力表面上协同运输箱子的挑战。<br>
◆提出去中心化架构，免除机器人间的通信同步与共识需求，有效规避单点故障。<br>
◆设计基于操作模式动态分配角色的机制，根据旋转或平移需求赋予机器人推、支撑或阻止等角色。<br>
◆融合基于规则的控制与比例速度控制，机器人仅需观测自身与箱子的位置及朝向即可执行动作。<br>
◆方法在多变的地形摩擦、倾斜度及箱子质量场景中展现强泛化能力，成功率优于传统虚拟领导者跟随者方法。<br>
◆通过六台机器人的仿真测试与四台Turtlebot的实物实验，充分验证了该策略的有效性与实用性。</details></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28654">Integrated Exploration-Aware UAV Route Optimization and Path Planning</a><details><summary>摘要</summary>本文提出了一个集成探索感知的无人机路线优化与路径规划框架，用于解决先验信息不确定且动态变化下的危险环境监测问题。核心贡献在于将有限的飞行续航合理分配于检查已知危险区域和探索未知信息区域之间。<br>
◆将报告的危险源建模为不确定的感兴趣区域而非确认目标，要求无人机在检查报告区域的同时探索信息量大的区域。<br>
◆通过在路线中增加辅助伪节点来提升空间覆盖率，并优化动态可行的B样条轨迹以进行局部探索。<br>
◆引入在线重规划机制，根据无人机实时测量更新网格信念图，并在新信息和剩余预算允许时自适应调整后续轨迹。<br>
实验表明，该方法在四十八种场景配置下表现优异，在线重规划比离线优化和直线遍历的平均KL散度降低效果分别提升了15.9%和48.6%。</details></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28362">Accelerating Robot Path Planning via Connectivity-Preserving Region Proposal Network</a><details><summary>摘要</summary>本文提出连接性保持区域提议网络CP-RPN，通过预测紧凑且拓扑连通的候选区域，有效解决了传统采样算法延迟高和学习方法区域碎片化的问题，显著压缩了搜索空间。<br>
◆设计了结合可变形注意力Transformer与反卷积解码器的分割模型，前者捕捉长距离依赖以获取全局连通性，后者保留细粒度空间细节。<br>
◆提出融合交叉熵损失、连通性感知损失和基于持久同调的拓扑连续性损失的复合损失函数，从局部到全局严格保证预测掩膜的连通性。<br>
◆构建基于高连通走廊区域的Voronoi图规划与局部A*回退相结合的机制，兼顾了路径规划的高效性与鲁棒性。<br>
实验表明，该方法将候选区域缩减超60.13%，实现平均0.11秒的低延迟规划及99.60%的高成功率，表现优于传统算法。</details></td></tr>
<tr><td>2026.05.27</td><td><a href="https://arxiv.org/pdf/2605.28144">Deconstructing Spatial Complexity: Hierarchical Decomposition for LLM Spatial Reasoning</a><details><summary>摘要</summary>本文针对大语言模型空间推理能力不足的问题，提出了一种受分层强化学习启发的分层任务分解方法，引导模型通过识别关键中间状态和生成简化子环境来处理复杂任务。<br>
然而，由于模型缺乏充足的空间先验，往往难以推导出最优中间状态从而导致次优分解。<br>
◆提出MCTS引导的群组相对策略优化算法，通过将模型的先验预测概率与认知不确定性结合来改进UCT公式，从而优化中间状态生成并增强规划能力。<br>
◆设计了更细粒度的优势函数，使模型能够有效学习并生成最优路径规划策略。<br>
实验表明，该方法在导航、规划和策略游戏等空间任务上大幅提升了模型性能并达到业界最优，为具身智能等现实应用铺平了道路。</details></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.27699">AURA: Asymptotically Optimal Uncertainty-Robust Replanning Algorithm for Kinodynamic Systems</a><details><summary>摘要</summary>本文提出了AURA框架，这是一个针对运动学动态系统的渐近最优元规划器，解决了传统离线规划无法即时执行以及运动不确定性导致跟踪偏差的两大局限。<br>
◆提出一种重规划方法，在执行过程中持续探索状态空间并优化轨迹，实现了渐近最优的在线规划。<br>
◆引入优化过程，通过细化未来控制输入来减少跟踪误差，有效提升了运动不确定性下的执行精度。<br>
该框架将重规划与控制优化相统一，使系统能够在发挥在线渐近最优规划优势的同时提高执行准确性。<br>
仿真和真实世界的多系统实验表明，AURA在轨迹质量、跟踪精度和整体性能上均显著优于基线方法。</details></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.27697">Simulation-Informed Diffusion for Decentralized Multi-robot Motion Planning</a><details><summary>摘要</summary>本文针对去中心化多机器人运动规划中现有方法无法预测邻居未来行为的局限，提出了仿真信息扩散框架。该框架基于约束感知扩散模型，有效提升了对未来动态的预判与安全规划能力。<br>
◆提出仿真与规划双阶段机制，先模拟邻居机器人的未来轨迹，再依据仿真结果与安全约束规划自身轨迹。<br>
◆设计了一种最小通信方案，借助精确的邻居仿真，仅在高度拥挤时才触发必要的通信协调。<br>
◆在扩展性与规划性能上取得突破，在108台机器人和160个障碍物的大规模场景中，其规划有效性与约束满足度显著优于基线方法。</details></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.27167">TCBiRRT: Rapid Motion Planning for Tightly Coupled Dual-arm Space Manipulator Using Task-space Random Expansion</a><details><summary>摘要</summary>本文针对紧密耦合双臂空间机械臂在闭链约束下难以高效规划运动的问题，提出了任务空间约束双向快速扩展随机树算法TCBiRRT。<br>
◆不同于传统高维构型空间方法，该算法直接在由操作物体位姿定义的任务空间内进行随机采样与节点扩展。<br>
◆开发了任务空间节点扩展策略生成候选物体运动，并利用路径逆运动学算法将其映射为连续的关节路径。<br>
◆将上述方法与双向RRT框架及重抓取机制相结合，高效实现了两棵随机树的连接。<br>
实验表明，TCBiRRT在复杂轨道装配场景中不仅成功率显著更高，且规划时间相比现有算法提升了数个数量级。</details></td></tr>
<tr><td>2026.05.26</td><td><a href="https://arxiv.org/pdf/2605.26625">Provably Safe Motion Planning Under Unknown Disturbances</a><details><summary>摘要</summary>本文提出了一种针对受未知分布随机扰动影响的机器人系统的可证明安全的运动规划算法，将安全性要求表述为机会约束。该方法利用系统轨迹数据学习Wasserstein模糊管，以高置信度包含状态分布轨迹，并将其应用于生成满足约束的概率完备采样规划树。<br>
◆通过学习多个低维模糊管代替单一高维模糊管，有效降低了规划保守性并提升了算法可扩展性。<br>
◆设计了高效的基于强盗的有效性检查器，在不牺牲概率完备性的前提下显著提升了经验性能。<br>
实验表明该算法能在严格安全阈值与杂乱环境中规划出有效路径，性能优于现有方法。</details></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.26323">Totoro$^+$: An Adaptive and Scalable Edge Federated Learning System</a><details><summary>摘要</summary>Totoro+ 是一个新型可扩展的边缘联邦学习系统,旨在支持大规模联邦学习应用在边缘网络上同时运行。其核心思路是利用基于分布式哈希表(DHT)的点对点(P2P)模型,将传统集中式联邦学习架构重构为完全去中心化的架构,为每个应用分配专属参数服务器,任何边缘节点都可担任协调者、聚合者、客户端选择器或工作节点等任意角色,从而显著提升系统的可扩展性与适应性。在500台Amazon EC2服务器上的真实实验表明,该系统能够随应用数量优雅扩展,将训练总时间加速1.2至14倍,在百万节点规模下实现O(log N)跳的模型分发与梯度聚合,并能高效适应实际边缘网络与节点动态变化。<br>
核心创新点如下:<br>
◆ 提出基于DHT的P2P去中心化架构,摒弃传统单一集中式参数服务器,为每个联邦学习应用配置独立参数服务器,从根本上突破了可扩展性瓶颈。<br>
◆ 设计了具备位置感知能力的P2P多环结构,使节点组织能够感知网络拓扑,有效降低跨区域通信开销。<br>
◆ 提出基于发布/订阅机制的森林抽象模型,用于高效支持模型分发与梯度聚合,实现对数级通信复杂度。<br>
◆ 引入基于博弈论的路径规划模型,并理论上证明可达到ε近似纳什均衡,实现节点间通信路径的优化决策。<br>
◆ 实现任意边缘节点可灵活承担多种角色的统一调度机制,使系统能够动态适应实际边缘网络环境与节点频繁加入退出的churn现象。</details></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.25741">Collaborative Threat-Aware Autonomy (CTAA)</a><details><summary>摘要</summary>本文提出协作威胁感知自主框架，解决无人机群在动态对抗武器交战区中单机易失效的根本挑战。<br>
◆提出角色分化的多智能体协同轨迹规划框架，为机群分配主拦截、护航和诱饵三种角色，以提高团队任务成功率并管理个体威胁暴露。<br>
◆基于碰撞球边界逃避零集推导出反应式引导律，该引导律考虑了最小转弯半径带来的机动性约束，引导车辆驶向兼顾安全与目标推进的最优航向。<br>
◆通过角色分配与空间路线分离，引入概率冗余效应，即利用多条独立路径提升团队整体成功概率。<br>
◆同时实现威胁饱和效应，即利用低优先级的护航和诱饵吸引敌方注意力，保障主车辆不受阻碍地通行。</details></td></tr>
<tr><td>2026.05.25</td><td><a href="https://arxiv.org/pdf/2605.23163">Fast-dDrive: Efficient Block-Diffusion VLM for Autonomous Driving</a><details><summary>摘要</summary>本文提出Fast-dDrive，一种用于自动驾驶的块扩散视觉语言动作模型，解决了自回归模型内存受限和全序列扩散模型逻辑泄漏的问题，实现了轨迹规划与高效推理的平衡。<br>
◆提出块扩散机制，在语义单元内进行双向细化，同时跨单元保持严格的因果顺序。<br>
◆针对结构化输出冻结结构标记为段落支架，并采用优先安全关键规划的段落感知训练策略。<br>
◆引入支架投机解码，在保证自回归相当质量的同时显著提升推理吞吐量。<br>
◆提出低开销测试时扩展方案，通过共享前缀KV缓存分叉并平均N个随机轨迹来抑制预测方差。<br>
实验表明该模型在WOD-E2E和nuScenes上取得SOTA精度，结合SGLang实现12倍吞吐量提升，满足实时车载部署需求。</details></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25010">Performance Comparison of Classical and Neural Sampling Algorithms for Robotic Navigation</a><details><summary>摘要</summary>本文的核心贡献是在包含不同密度凸凹障碍物的环境中，系统评估并对比了RRT*、Neural RRT*和Neural Informed RRT*三种经典与神经采样算法的性能。<br>
◆证明了神经引导规划器能显著提升路径质量，使路径缩短达14%，轨迹平滑度提升55%至75%。<br>
◆明确了Neural Informed RRT*算法在路径长度和轨迹平滑度上具备最优的综合表现。<br>
◆验证了AI引导采样策略对提升机器人和无人机导航可靠性与轨迹效率的有效性，即便存在计算时间的轻微增加。<br>
该研究突显了AI在实时机器人路径规划应用中日益重要的作用。</details></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.25006">Convex-Neural RRT*: Fast and Reliable Learning-Guided Sampling for High-Quality Robot Path Planning</a><details><summary>摘要</summary>传统基于采样的机器人路径规划算法往往需要大量迭代才能获得高质量解，计算效率较低。本文提出了Convex-Neural RRT*算法，通过引入神经引导来预测高质量路径附近的有用航点区域。<br>
◆从神经网络的预测结果中提取凸候选区域，使规划器能够集中探索几何相关区域。<br>
◆在聚焦局部高价值区域探索的同时，保留了算法的全局探索能力，确保了寻路成功率。<br>
实验表明，该算法相比神经引导变体和LTA*分别减少30%至75%和88%至98%的计算时间，且路径长度平均缩短约5%，在复杂环境中改善更大。该算法在计算效率和路径质量间取得了有效平衡，整体成功率超99%，非常适合对时间敏感的机器人导航任务。</details></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.24992">Scaling up Energy-Aware Multi-Agent Reinforcement Learning for Mission-Oriented Drone Networks with Individual Reward</a><details><summary>摘要</summary>本文针对无人机网络中动态环境和有限电池容量限制下的协同任务挑战，提出了一种能量感知的多智能体强化学习模型。该模型基于深度Q网络，有效提升了无人机群协作执行任务的效率。<br>
◆设计了由任务执行进度和无人机剩余电量共同驱动的个体奖励函数，解决了传统共享奖励中信用分配不清的问题。<br>
◆在环境规模扩展时表现出显著优势，对环境大小和智能体数量的变化具备更强的鲁棒性。<br>
◆通过明确个体目标减少了任务执行步数，在保持高成功率的同时进一步提升了能量效率。</details></td></tr>
<tr><td>2026.05.24</td><td><a href="https://arxiv.org/pdf/2605.24881">Learning Transferable Motor Skills for Geometry-Aware Robotic Surface Tasks</a><details><summary>摘要</summary>本文针对机器人表面交互任务中几何规划与运动执行耦合导致可迁移性差的问题，提出了一种将几何运动规划与执行级专业知识解耦的模块化框架。<br>
◆提出将专家行为表示为可解释的原子运动规则词汇表，如速度缩放和姿态偏移，从而系统性地修改几何规划的参考路径。<br>
◆训练了多模态神经网络，能够从运动轨迹数据和CAD模型几何形状中联合推断出运动规则的参数。<br>
◆通过解耦规划与执行并引入几何感知的规则推断机制，打破了传统模仿学习对特定训练几何形状的依赖。<br>
在L形和窗形物体上的仿真实验表明，该模型能成功跨越不同拓扑结构提取速度和姿态规则，实现了运动技能的有效迁移。</details></td></tr>
<tr><td>2026.05.23</td><td><a href="https://arxiv.org/pdf/2605.24690">Sum of Costs Diffusion with Dynamic Guidance for Motion Planning</a><details><summary>摘要</summary>该论文针对机器人操作中的运动规划问题,提出了一种基于扩散模型的高泛化能力轨迹生成方法。该方法通过总碰撞代价的梯度引导去噪过程,从而生成无碰撞轨迹,并设计了动态选择梯度引导起始步骤的策略,以提升模型在多样化场景下的鲁棒性。实验在Mπnets数据集的多种测试设置中验证了方法的有效性,结果表明该方法相比现有竞争方法具有更强的泛化性能,取得了最佳表现,有效克服了传统方法和已有深度学习方法在跨场景适应性方面的不足。<br>
核心创新点如下:<br>
◆ 提出基于扩散模型的运动规划框架,利用总碰撞代价(Sum of Costs)的梯度对去噪过程进行引导,从而生成无碰撞的可行轨迹。<br>
◆ 设计了一种动态确定梯度引导起始步骤的机制,而非采用固定起始点,使引导过程更加灵活并适应不同场景。<br>
◆ 通过将碰撞代价信息融入扩散模型的采样过程,显著提升了模型在多样化环境下的泛化能力,克服了现有方法在跨场景适应性方面的局限。<br>
◆ 在Mπnets数据集的多种测试设置中达到了同类方法中的最优性能,验证了该方法在复杂操作任务中的鲁棒性与有效性。</details></td></tr>
<tr><td>2026.05.23</td><td><a href="https://arxiv.org/pdf/2605.24354">SparseWorld: Enhancing End-to-End Autonomous Driving via World Models with Sparse Scene Representation</a> · <a href="https://wryzju.github.io/SparseWorld/">代码</a><details><summary>摘要</summary>本文提出了SparseWorld，一个轻量级的自动驾驶世界模型，通过稀疏场景表示仅预测关键场景布局，解决了现有稠密表示计算成本高和信息冗余的问题。<br>
◆提出Sparse Dreamer模块，通过联合时间与空间注意力机制在潜空间中预测未来实例。<br>
◆采用自回归展开方式预测未来地图元素和周围智能体，使模型学习驾驶场景的时间演变规律。<br>
◆使运动规划器与预测的未来实例进行交互，从而捕捉更准确的运动模式并生成更具安全意识的轨迹。<br>
实验表明，该方法大幅降低了碰撞风险，在nuScenes开环规划中达到0.05%碰撞率的领先水平，并在Bench2Drive闭环基准上显著超越基线方法。</details></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.24111">MASt3R-Nav: WayPixel Navigation in Relative 3D Maps</a><details><summary>摘要</summary>本文提出了一种新型导航系统MASt3R-Nav，旨在解决传统3D地图依赖全局一致性而拓扑图缺乏几何理解导致导航能力受限的问题。<br>
◆提出像素相对连通性的新型地图表示方法，在保证几何精度的同时免去了对全局几何一致性的需求。<br>
◆通过图像对相对3D坐标系中的像素对应关系构建图像间连通性，并稀疏化图像内连通性进行全局路径规划，推导出WayPixel Costmap。<br>
◆基于该密集像素级代价图训练条件控制器以预测轨迹，证明了相对几何的像素级条件变量比图像或对象级更准确。<br>
该系统在四种仿真导航任务及真实世界演示中得到验证，展现了卓越的导航能力。</details></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23583">How Many Training Samples Are Needed for the Inverse Kinematics Solutions by Artificial Neural Networks</a><details><summary>摘要</summary>本文研究了人工神经网络求解逆运动学问题时训练样本数量与预测精度之间的关系。研究通过关节型机械臂生成不同数量的关节位置数据对来训练前馈神经网络，并评估了其精度、收敛性与泛化能力。<br>
◆建立了关联训练数据集大小与神经网络逆运动学求解器精度的数学框架。<br>
◆揭示了数据效率的临界点，发现当训练样本超过125个时，继续增加数据量不再提升模型的近似精度与整体效率。<br>
该研究为优化神经网络求解逆运动学的数据规模提供了实用指导，有效平衡了实际机器人应用中的计算成本与模型精度。</details></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.23240">Signal Temporal Logic Motion Planning via Graphs of Convex Sets</a><details><summary>摘要</summary>本文提出了一种结合定时自动机推理与凸集图的高效框架，用于解决信号时序逻辑规范下的连续时间运动规划问题。<br>
◆将STL运动规划问题转化为凸集图上的最短路径问题，通过联合定时自动机与构型空间凸分解构建转移系统，从而生成满足逻辑时序规范、平滑性及速度约束的贝塞尔样条轨迹。<br>
◆证明了该方法的可靠性并分析了计算复杂度，表明在自动机和凸分解固定时，其凸松弛随构型空间维度和贝塞尔度数呈多项式级扩展。<br>
◆针对富有表现力的STL片段，利用专用模板和布尔组合开发了一种紧凑的定时自动机构造方法。<br>
多场景数值实验与硬件测试验证了该方法能高效解决复杂STL运动规划问题并生成平滑可执行轨迹。</details></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22997">Scene Reconstruction as Mapping Priors for 3D Detection</a><details><summary>摘要</summary>本文提出了一种可扩展的解决方案，通过利用场景重建的地图先验来提升3D目标检测性能，克服了传统高精地图维护成本高的局限。<br>
◆提出一种自动构建密集地图先验的流程，通过聚合传感器数据生成先验，消除了人工标注的需求。<br>
◆设计了新颖的地图先验增强3D检测框架MPA3D，能够有效将地图先验与不同传感器模态进行融合。<br>
在Waymo开放数据集上的广泛实验表明，该方法取得了全新的最优结果。<br>
这证明了可扩展的重建场景先验对于增强3D检测的有效性。</details></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22991">Verified Task-Space Motion Planning Under Joint-Space Constraints</a><details><summary>摘要</summary>针对反应式任务空间规划器因固定笛卡尔步长和忽略关节极限而导致跟踪漂移及目标不可达的问题，本文提出一种在关节位移边界下计算经认证可达的最大笛卡尔超长方体的方法。<br>
◆利用逆运动学的二阶多项式近似和S-procedure，构建了求解认证步长半宽的小型半定规划问题。<br>
◆提出一种利用二次结构的等效二分法，将认证求解时间缩短至亚毫秒级以适应实时需求。<br>
将此认证机制与Bug2结合，使规划器步长能根据局部运动学条件自适应调整。<br>
在94个对抗场景测试中，该SOS验证规划器实现了零关节极限违反和百分之百的目标到达率，彻底解决了标准Bug2算法的违规与失败问题。</details></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22722">N3P: Accelerated Automated Parking via a Learning-Based Naturalistic Three-Stage Scheme</a><details><summary>摘要</summary>本文提出了N3P，一种基于学习的自然三阶段自动泊车框架，旨在解决传统Hybrid A*算法计算昂贵以及强化学习方法可靠性差和轨迹次优的问题。<br>
◆引入中间准备姿态并利用学习模块进行预测，将复杂的泊车操作分解为简单的子问题，从而有效降低了计算复杂度。<br>
◆将学习预测模块与Hybrid A*算法深度集成，大幅加速了路径的生成过程。<br>
◆实验验证N3P增强的Hybrid A*规划速度提升超过80%，显著优于传统方法。<br>
◆相比强化学习基线，该方法具有更高的成功率，且生成的轨迹更短、换挡次数更少，同时保持了相近或更低的规划时间。</details></td></tr>
<tr><td>2026.05.21</td><td><a href="https://arxiv.org/pdf/2605.22600">Branch-Stochastic Model Predictive Control for Motion Planning under Multi-Modal Uncertainty with Scenario Clustering</a><details><summary>摘要</summary>该论文针对自动驾驶运动规划中多模态不确定性导致传统方法过于保守的问题，提出了一种结合随机模型预测控制与分支结构的新方法。<br>
◆将SMPC与分支结构相结合，为不同意图生成专属轨迹，在保证轨迹安全的同时克服了意图层面的保守性。<br>
◆提出基于高级决策相似度的场景聚类方法，通过合并预测场景确保了算法的实时计算可行性。<br>
◆引入自适应分支时间计算机制，将分离规划的时机推迟到意图不确定性充分降低之后。<br>
仿真结果表明，该方法有效提升了安全性，减少了保守性，并实现了实时计算。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21406">MC-Risk: Multi-Component Risk Fields for Risk Identification and Motion Planning</a><details><summary>摘要</summary>本文提出了MC-Risk，一种与规划器对齐的鸟瞰图多组件风险场，能够实现早期校准且类别感知的风险定位。<br>
◆提出机动车辆风险场，融合多模态轨迹预测与高斯环面结构，使横向宽度随速度和曲率增加，高度随前视距离衰减。<br>
◆设计弱势道路使用者风险场，采用与航向和速度对齐的各向异性前偏核，替代了传统的各向同性行人斑块。<br>
◆构建道路惩罚场，利用高精地图拓扑施加偏离道路惩罚及车道感知风险暴露，区分同向与反向车道风险。<br>
本研究首次在RiskBench碰撞子集上进行风险场的标准化定量评估，取得了最佳风险定位与最早危险指示效果。<br>
最后，将该风险场作为模型预测控制的代价密度，无需额外训练即可实现风险感知轨迹生成的插拔式规划接口。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.21111">Benchmarking Empirical and Learning-Based Approaches for Feedforward Steering Control in Autonomous Racing</a> · <a href="https://github.com/TUMRT/steering_ff_control">代码</a><details><summary>摘要</summary>本文系统性地基准测试了两种基于学习和两种基于经验的前馈转向控制器，以评估其在自动驾驶赛车中减少反馈转向修正的能力。研究在基于真实阿布扎比自动驾驶赛车联赛的高保真双轨车辆动力学模拟器中，对这些控制器进行了开环与闭环测试。<br>
◆提出了一种基于多项式曲面拟合的新型EHD公式，该公式能以最少的参数化捕捉依赖速度的非线性转向行为。<br>
◆揭示了学习型控制器在开环评估中虽预测误差最低，但此优势无法转化为闭环路径跟踪性能或圈速的提升。<br>
◆提出的新型EHD方法取得了最佳的闭环鲁棒性和圈速，突显了必须在完整的轨迹规划与控制软件栈中评估前馈策略的必要性。</details></td></tr>
<tr><td>2026.05.20</td><td><a href="https://arxiv.org/pdf/2605.20917">SubTGraph: Large-Scale Subterranean Environment Synthesis with Controllable Topological Variability for Robotic Autonomy Validation</a> · <a href="https://github.com/LTU-RAI/SubTGraph.git">代码</a><details><summary>摘要</summary>本文提出了SubTGraph框架，填补了地下环境缺乏大规模仿真基准以进行机器人自主性严格统计评估的空白。<br>
◆创新性地基于用户结构约束构建代价矩阵，结合Dijkstra算法与拓扑度量瓦片程序化生成多层次地下环境。<br>
◆支持高变异性与可控参数合成，用户可根据拓扑、维度和纹理等规范生成矿井、自然洞穴和熔岩管道等不同场景。<br>
◆通过语义分割真值验证、多智能体路径规划趋势识别和LIO SLAM极限压力测试三个案例，全面验证了框架对自主栈各层级的评估能力。<br>
◆开源了环境生成代码库并发布了包含150个高变异性地下世界的数据库，为该领域提供了关键的基准测试资源。</details></td></tr>
<tr><td>2026.05.19</td><td><a href="https://arxiv.org/pdf/2605.19881">Trajectory Planning and Control near the Limits: an Open Experimental Benchmark on the RoboRacer Platform</a> · <a href="https://roboracer-benchmark.github.io/planning_control_benchmark/">代码</a><details><summary>摘要</summary>本文提出了一个模块化框架，用于在极限高加速机动下对自动驾驶轨迹规划和控制方法进行基准测试，并基于1比10比例的RoboRacer平台进行了实验验证。<br>
◆提出一种新型模型结构化神经网络来学习转向控制的逆动力学，显著提高了跟踪精度，减少了转向振荡，且具备物理可解释性。<br>
◆引入在线时间最优速度重规划机制，通过补偿执行误差有效缩短圈速，使车辆能安全达到更高的速度和加速度。<br>
研究通过谨慎与激进赛车线的消融实验，深入分析了各独立模块及其组合的性能表现。<br>
为支持未来研究，作者公开了代码与数据集等资源，为该领域建立了一个开放的实验基准。</details></td></tr>
<tr><td>2026.05.18</td><td><a href="https://arxiv.org/pdf/2605.18441">REACT: Environment-Adaptive Architecture for Continuous Formation Navigation of Wheeled Mobile Robots</a> · <a href="https://dongjh20.github.io/REACT-website">代码</a><details><summary>摘要</summary>针对轮式移动机器人现有编队控制难以适应复杂环境的问题，本文提出了REACT分层架构，集成了集中式编队生成与分布式编队维持。<br>
◆在上层，该架构按需生成环境自适应新编队，并提出TCF-R2T算法在多项式时间内计算无轨迹冲突的机器人目标分配，实现无冲突的及时编队转换。<br>
◆在下层，各机器人执行提出的JSTP方法，通过同时优化空间位置与时间持续时间来维持编队，显著增强了多机器人间的协调性。<br>
这种联合时空轨迹规划使机器人能够在密集静态和动态障碍物场景中实现连续导航。<br>
仿真与真实世界实验充分验证了该架构的有效性与实际应用价值。</details></td></tr>
<tr><td>2026.05.15</td><td><a href="https://arxiv.org/pdf/2605.15999">Constrained MPC-Based Motion Planning for Morphing Quadrotors in Ultra-Narrow Passages under Limited Perception</a> · <a href="https://github.com/harshjmodi1996/morphocopter_mpc}{Github">代码</a><details><summary>摘要</summary>本文提出了一种针对可变形四旋翼在极受限环境和有限感知条件下的形态与轨迹运动规划框架。<br>
◆提出了一种用于非线性模型预测控制的平滑指数障碍物代价函数，通过引入代价降低因子且无硬激活阈值，在保持强避碰能力的同时，解决了传统人工势场在狭窄通道中代价过高阻断路径的问题。<br>
◆将二维激光雷达测量值直接应用于模型预测控制中，使机器人能够有效绕过任意形状的障碍物。<br>
该方法基于acados框架实现，计算高效且实用，实验和仿真结果均验证了其在典型排斥代价函数失效的狭窄走廊中成功穿越的能力。<br>
此外，该代价函数具有通用性，不仅限于可变形四旋翼，还可广泛应用于任何移动机器人。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
