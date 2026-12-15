# Image Matching

[← 全部分组](../archive.md) · 共 **89** 篇

<details>
<summary><strong>展开本组摘要</strong> · 89 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14912">Match Ambiguity as a Pre-Render Warning of Panorama Stitching Failure on Retail Shelves</a><p>论文针对零售货架重复商品和细粒度细节导致全景拼接出现无缝但错位、且无参考难检测的问题，提出以渲染前信号预警拼接失败。<br>
◆构建五项置信启发式并逐一评估，发现固定组合对失败检测贡献有限。<br>
◆提出匹配歧义信号，度量每幅图是否只有一个明显最佳邻居还是有两个相近好邻居，其单独AUC达0.829。<br>
在RemRetail100 v2域偏移下拼接失败率达53-76%，并用207个序列的盲人判断验证上述信号。<br>
◆用开发集训练简单逻辑回归失败检测器，在留出测试集一次评估取得AUC 0.855，显示可泛化预警能力。<br>
◆与三种现有失败检查对比，揭示依赖匹配强度的检查会把错误全景判得更可信，而学习图像对分类器性能接近但需像素和GPU。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14485">A Spatially Composable Visual Magnitude Direction Enables Causal Control of Quantity Decisions in Vision-Language Models</a><p>◆论文识别出视觉语言模型早期多模态层中的一维视觉数量纤维VMF，它组织带符号的区域数量差异，构成可复用的近似数量坐标。<br>
◆VMF由500个合成点阵估计，无需重拟合即可迁移到渲染图像、自然图像和新空间比较，显示其跨场景可组合性。<br>
◆在计数与紧凑性最强冲突下，VMF有98.7%跟随真实计数，而直接回答仅51.3%，推理提示也只恢复到68.8%，揭示内部数量表征与输出决策的分离。<br>
◆空间平衡的激活添加能因果控制模型判断哪个区域数量更多，自然图像目标成功率达92.3%，随机或正交方向接近随机。<br>
◆移除VMF使CountBench-Hard准确率下降16.8点且基本保留非数量行为，效果跨模型复现，并提供无需训练的数量决策因果控制接口。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.13496">Sample&amp;Fuse: Enhancing Feed-Forward 3D Gaussian Splatting Renders with Per-Ray Depth Distributions</a><p>本文提出Sample&amp;Fuse，一种单次前馈的渲染增强器，用于提升前馈3D高斯泼溅的新视角渲染细节。其核心洞察是：即使重建不准确，每条目标射线上的高斯合成权重仍定义了候选深度的分布，比单一深度包含更多信息。<br>
◆利用该逐射线深度分布，在多个深度处采样输入视图，而非依赖图像匹配或单一深度定位。<br>
◆针对每个目标像素学习如何融合采样颜色与原始渲染，从而避免生成先验可能带来的幻觉。<br>
在相同渲染上，该方法取得所评估增强器中最高的PSNR。单个网络在一种前馈模型渲染上训练后，无需重训即可改进未见骨干，在六输入视图下平均降低LPIPS 38%，并零样本迁移到新数据集和4K渲染。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12536">CLORB: Augmenting ORB with Self-Generated Global Context</a><p>本文提出CLORB，通过自生成全局上下文增强ORB描述子以提升关键点匹配。方法先用初始ORB匹配连接关键点生成虚拟线对应，再计算CLAD二值描述子并与ORB拼接成增强描述子，从而同时捕获局部与全局信息。实验在HPatches和TUM RGB-D上显示，CLORB能在少量迭代内提升匹配性能并保持实时效率。<br>
◆ 创新性地从初始匹配自生成线对应，无需外部全局信息即可构造上下文。<br>
◆ 设计CLAD二值描述子并与ORB拼接，实现局部与全局信息的融合表达。<br>
◆ 采用增强描述子迭代更新关键点对应，渐进提升匹配且兼顾计算效率。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.05684">Punctum: Selective Token Extraction and Evidence Adaptation for AI-Generated Video Detection</a><p>Punctum针对AI生成视频检测中稠密读出处理全token网格会混入冗余场景内容、抬高下游成本并稀释判别证据的问题，提出可接入多种预训练图像/视频骨干的选择性token提取与证据适配框架。<br>
◆设计时空token选择模块，利用相邻时间片局部特征匹配后的大残差定位并优先选取信息量高的token，以缓解空间位移影响。<br>
◆设计上下文引导证据适应模块，精炼被选特征并借助全局视频上下文指导其跨编码层融合，从而强化时序线索。<br>
◆在融合特征空间中用标注源视频学习视频表示并引入真实参考评分，将相对真实训练表示的局部偏差视为生成证据。<br>
实验表明Punctum仅用1.4%的token进行下游读出，即可超过全token读出和同预算均匀采样，并在多种预训练视觉编码器上稳定提升检测性能。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2611.19884">Mock Observations: Morphological Analysis of Galactic Bars in IllustrisTNG Simulations</a><p>论文利用IllustrisTNG的TNG100/TNG50生成匹配SDSS观测条件的合成r波段图像，并以统一的源分割、形态分类和等相椭圆拟合流程比较z~0.1星系棒的统计与性质。结果显示SDSS、TNG100、TNG50全局棒分数约为26.68%、24.96%、13.42%，TNG100在约10^10至10^11.2太阳质量与SDSS较一致但更高质量偏高，TNG50多数质量段偏低。<br>
◆构建了从模拟图像、观测条件匹配到统一形态测量的可比框架，系统比较模拟与SDSS的星系棒。<br>
◆揭示棒分数差异与核球集中度和盘尺度相关：TNG100高n核球偏少且大质量盘更延展，TNG50高n核球偏多。<br>
◆量化了棒长定义的系统偏差，发现外椭圆率下降估计R0.85max系统大于椭圆率峰值估计。<br>
◆强调观测条件、样本选择和棒识别方法对棒分数与棒长推断的影响，并指出SDSS分辨率可能低估棒分数。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03910">MicroGlue: Local Feature Matching and Translation Estimation for Stitching Materials Micrographs</a><p>针对材料显微图像拼接中通用匹配器不适配、重复或弱纹理及光度差异易导致误匹配的问题，论文提出MicroGlue框架，用于相邻图块局部特征匹配与相对平移估计，以支撑大视野拼接和后续三维重建与定量表征。<br>
◆ 将SuperPoint特征提取、经监督微调的LightGlue匹配器与位移分箱估计相结合，专门面向以平移为主的材料显微图块配准。<br>
◆ 构建由普通COCO图像和材料显微图像生成的平移图像对，并用dark增强引入光度退化、用micro增强模拟显微成像暗角，提升训练数据对真实退化的适应性。<br>
◆ 采用候选位移分箱而非直接回归来估计相邻图块间相对平移，增强平移配准的稳健性。<br>
在600对独立采集的真实材料显微图块测试集上，MicroGlue较原始SuperPoint+LightGlue基线将SR@8和SR@13分别提升31.17和31.33个百分点。<br>
结果表明该方法在材料显微图像平移配准上优于基线，为宽场显微拼接及后续分析提供了可行方案。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01372">Accurate and robust 3D reconstruction of wind turbine blade leading edges from high-resolution images</a><p>本文面向风电叶片前缘侵蚀监测，提出一种基于高分辨率图像的三维重建方法，以应对无纹理表面、背景运动和图像重叠有限等导致现有方法失效的挑战。该方法将单目深度估计与稠密图像匹配融入稀疏重建框架，显著提升了前缘三维重建的精度与鲁棒性。实验表明，其重投影误差较商业和开源稀疏三维重建软件至少降低38%。<br>
◆ 提出融合单目深度估计与稠密图像匹配的稀疏重建框架，提升无纹理、低重叠条件下的重建鲁棒性。<br>
◆ 实现优于商业和开源稀疏重建软件的精度，重投影误差至少降低38%。<br>
◆ 提出面向高斯泼溅的损失项，实现无缺失块的稠密重建并保留精细表面细节。<br>
总体而言，该工作为风电叶片前缘侵蚀监测提供了更准确、稳健且细节完整的三维重建手段。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01161">Booster++: Structured Context Learning for Local Descriptor Enhancement</a><p>针对局部描述子在大视角与光照变化、重复纹理下区分性下降，且现有描述子增强方法上下文聚合过于简化的问题，论文提出轻量级增强器Booster++。<br>
◆ 将局部特征组织为紧凑且图像自适应的上下文原语，并显式建模原语间交互，从而为描述子提供更丰富的结构化上下文。<br>
◆ 利用特征到原语的关联，为每个描述子选择性检索最相关上下文，在不改变下游匹配流程的前提下提升描述子区分性。<br>
◆ 在多种局部描述子上实现一致性能提升，并支持资源受限设备上的实时增强，精度和计算效率优于现有描述子增强方法。<br>
实验表明Booster++可作为一种轻量插件增强现有局部描述子，兼顾鲁棒性、实时性与集成便利性。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01001">UniMedMICS: Generalizing Training-free Universal Multimodal In-Context 3D Medical Image Segmentation</a> · <a href="https://github.com/ucsdbiag/UniMedMICS">代码</a><p>UniMedMICS提出一个无需训练的通用多模态三维医学图像上下文分割框架，核心是将上下文先验生成与最终掩码预测解耦。<br>
◆ 它先聚合互补上下文线索，再将其转化为稠密提示，交给现成交互式分割模型，而非直接迁移支持-查询对应关系。<br>
◆ 它融合测试时优化配准的结构先验、局部特征匹配的域不变语义对应，以及视觉语言与空间上下文模型的解剖感知全局先验。<br>
◆ 它引入轻量质量控制机制，在融合前对不可靠上下文分支打分并过滤，以提升严重分布偏移下的鲁棒性。<br>
◆ 它将融合上下文转为多轴正负涂鸦和边界框提示，用nnInteractive完成全分辨率三维推理。<br>
在CT、MRI及腹部、心脏、盆腔等七个数据集上，该方法在域内、跨域和跨模态（含CT-MRI）分割中达到最先进性能，提供了可扩展的标注高效方案。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.39121">Keystone: Proper Refinement Matters More Than Accurate SfM Initialization</a> · <a href="https://keystone-refine.github.io/">代码</a><p>论文提出Keystone，从任意方法获得的初始相机位姿出发，利用局部特征匹配进行多轮三角化和光束法平差迭代精化，核心观点是“正确精化比准确SfM初始化更重要”。<br>
◆ 以通用的“初始位姿加多轮三角化与BA精化”替代日益复杂的经典SfM与前馈网络混合管线。<br>
◆ 对大场景采用两个交错重叠分块预测，并通过共享图像估计的相似变换平均统一坐标系后整体精化。<br>
◆ 同一简单框架可显著提升前馈、经典和混合初始化，并使三者精度趋于接近。<br>
◆ 即使从前馈网络含噪位姿出发，Keystone在镜头畸变和长视频等挑战场景中也超过经典SfM及更复杂的混合管线。<br>
因此，Keystone以简单且强性能成为精确3D重建和实用SfM系统的重要基线。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.10241">OfficeTwin: Realizing 3D Reconstruction of Redundant Scenes through Partial Viewpoint Perception</a><p>OfficeTwin提出一种面向机器人原生采集的部分视角感知框架，可将不完整单目观测转化为可用于仿真的数字孪生。<br>
◆它先施加度量与结构约束，为重建提供稳定的物理尺度与场景结构先验。<br>
◆它利用办公室重复隔间的结构冗余，将重复实例配准到共享规范帧，并通过互补观测恢复单视角中被遮挡的几何，避免生成式幻觉。<br>
◆它面向仿真就绪资产，输出每个隔间独立、水密且具有度量尺度的实体模型。<br>
在真实办公室扫描中，该方法成功恢复每个隔间，优于前馈重建和生成式基线。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36688">BRIEF Parameter Analysis and the Colour Extension for Texture Classification</a><p>本文系统分析并将BRIEF适配于纹理分类，指出BRIEF可视为局部二值模式（LBP）的泛化形式，并据此研究其在纹理分类中的行为。<br>
◆ 发现固定图像块尺寸下，当强度测试过载时BRIEF能取得更好的分类结果。<br>
◆ 提出颜色扩展描述子C-BRIEF，可同时捕获纹理与颜色信息，且直方图长度短于其他描述子。<br>
◆ 在RoTeB上与FV-CNN结果相当，并在CUReT、KTH-TIPS2-b和Outex_TC12数据集上取得最佳分类分数。<br>
◆ C-BRIEF兼具快速、轻量特点，适合纹理分类应用。<br>
总体而言，论文为BRIEF用于纹理分类提供了参数分析依据和颜色扩展新方法。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36112">HotSpotter to HardSpotter: Animal Re-Identification from Local Matches Above Chance</a><p>HardSpotter提出一种无需个体标签、且内在可解释的局部特征动物重识别方法，在精度上缩小了与传统监督端到端模型的差距。<br>
◆ 使用通用HesAffNet特征与HardNet8描述子，避免依赖大量已标注个体数据。<br>
◆ 通过为每个物种构建描述子库并拟合可逆归一化流，将描述子映射到近似正态分布，从而计算匹配的偶然水平以区分真实匹配与巧合。<br>
◆ 引入DINOv3局部token校验匹配特征是否来自同一身体部位，提升匹配可靠性。<br>
◆ 图像对聚合分数为所有被接受匹配的简单求和，保持方法可解释且易于可视化。<br>
在WildlifeDatasets的29个动物重识别数据集上，HardSpotter无需个体标签即取得显著更高的平均Top-1准确率，超过所有测试的监督与无监督方法，仅比监督方法WildFusion低不到1%。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2610.39857">Automated open-set multi-view seahorse re-identification from underwater photograph sequences</a><p>论文提出面向水下照片序列的自动化开放集多视角海马重识别方法，并在35914张照片、474只野生海马的数据集上训练与评估。<br>
◆ 构建大规模野生海马照片序列数据集，并统一处理物种分类、性别判定和开放集重识别任务。<br>
◆ 将一次观察中的多张照片聚合起来，显著提升物种、性别和重识别性能。<br>
◆ 物种与性别分类采用DINOv3嵌入的线性探针逐图分类，再对观察内照片的logits取平均。<br>
◆ 重识别先用微调MiewID描述子检索候选，并用学习到的相关性分数对照片加权，再以ALIKED与LightGlue局部匹配和RANSAC几何校验重排候选。<br>
◆ 用逻辑模型估计个体是否已在图库，并通过最大后验规则在最佳匹配身份与新个体之间决策。<br>
观察级物种和性别平衡准确率分别达0.97和0.90；开放集重识别归一化准确率在图库含全部历史观察时为0.90，仅含一次观察时为0.83。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32017">Learning Agent States for Latent Action Modeling</a> · <a href="https://github.com/Mid-Push/Agent-State-LAM">代码</a><p>本文针对潜在动作模型易将智能体物理状态与背景、持久外观等视觉上下文纠缠的问题，提出Agent-State LAM。<br>
◆联合学习紧凑的智能体状态表示与建模其转移的潜在动作，使状态同时服务于动作推断和前向预测。<br>
◆将稠密视觉特征聚合到共享紧凑空间，以减少无关视觉上下文对潜在动作的干扰。<br>
◆提出空间匹配时序判别SMTD，利用冻结局部视觉特征进行空间灵活匹配，通过强调最强局部匹配区分源帧与邻近帧，使背景和持久外观因跨帧仍可匹配而降低判别性，引导表示捕捉智能体不断变化的物理状态。<br>
在干扰控制任务和六个真实机器人视频数据集上，方法在动作恢复、下游控制与世界模型预测上均取得提升。</p></td></tr>
<tr><td>2026.11.22</td><td><a href="https://arxiv.org/pdf/2611.29477">Separating Action Allocation from Image Matching in Visual Token Routing</a><p>本文提出将视觉token路由中的“动作分配”与“图像匹配”解耦，以判断自适应路由器的高分究竟来自更优的图像—动作匹配，还是来自更频繁使用高分辨率等动作。<br>
◆通过在每个任务内固定动作计数，并将路由器的动作—图像配对与同动作同图像的随机配对比较，论文分离了匹配收益与动作频率收益。<br>
◆在等权ChartQA和TextVQA上发现，Qwen2.5-VL-3B/7B均能从匹配中获益，但相对任务表会因动作频率选择而受损，7B上匹配增益1.71分、动作频率损失3.95分。<br>
◆进一步交换CARES选择的连续分辨率会降低7B质量，说明连续分辨率选择本身并非稳定增益来源。<br>
◆当请求携带任务标签时，任务表比离散路由器高1.92分，并在完整7B请求上平均节省31.76 ms。<br>
总体表明，视觉token路由应优先保证任务级动作分配合理，再优化具体图像匹配。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27490">Which Dwarf Is This? Doppeldwarf-306 and Near-Identical Instance Retrieval</a><p>论文提出Doppeldwarf-306，一个面向视觉相似系列小雕像的近同实例检索基准，包含波兰弗罗茨瓦夫306座青铜矮人雕像的1691张开放许可照片，并记录每张照片的摄影师。<br>
◆ 构建无需训练的强基线：冻结DINOv2特征的最近邻检索在留一查询中首选正确率达93.1%，13个骨干中最佳达94.7%。<br>
◆ 揭示候选库扩大时性能缓降规律：DINOv2的候选数每翻倍，准确率约下降0.8个百分点。<br>
◆ 发现手机向导中仅按附近雕像过滤虽有帮助但不及等量随机子采样，置换检验将惩罚与真实空间布局关联（p=0.005）；将位置作权重时，25米模拟用户使DINOv2从93.4%升至98.7%。<br>
◆ 在隐藏查询摄影师条件下，学习局部特征匹配将DINOv2从81.8%提至85.5%，并提升DINOv3。<br>
◆ 比较最佳两候选可在90%已知接受率下，把未知雕像误接受率从38.3%降至19.6%。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25548">LBW-NPS: A Local Band-Weighted Noise Power Spectrum Loss for Texture-Preserving Low-Dose CT Denoising</a><p>本文提出一种面向低剂量CT去噪的局部频带加权噪声功率谱损失LBW-NPS，在抑制噪声的同时更好地保留参考图像局部纹理。<br>
◆ 以重叠Hann窗局部patch内谱能量比较替代全局池化谱匹配，缓解区域纹理差异被平均忽略的问题。<br>
◆ 每个有效patch对三个频带的加权平方对数能量差进行约束，并与L1重建项联合训练。<br>
◆ 该方法无需组织特异性损失条件，且不改变原有U-Net去噪架构。<br>
◆ 通过patch尺度消融及肺、软组织、骨区域评估，验证局部频带功率匹配的有效性。<br>
实验表明，在220张测试切片上，LBW-NPS使64×64评估窗内相关局部谱差距较池化频带加权NPS降低31.9%，PSNR无统计显著变化，并在未参与损失的平均NPS频率和GLCM指标上降低均匀软组织误差。<br>
因此，其核心贡献是提升区域纹理一致性而不牺牲去噪架构与整体保真度。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08771">Federated training performs as well as centralized for 3D Latent Diffusion for Diagnosis-Conditioned Brain MRI Synthesis</a><p>本文验证了在数据保留于各站点的情况下，使用联邦学习训练面向诊断条件脑MRI合成的3D条件潜在扩散模型，其性能可与集中式训练相当。研究采用条件保真度、生成多样性和真实性三类指标，分别评估生成MRI的分类表现、MultiScale-SSIM分布匹配和FID真实性。结果表明，联邦训练是开发多站点脑MRI生成模型的可行路线，可缓解数据共享困难以及数据稀缺和不平衡问题。<br>
◆ 在联邦学习框架下训练3D条件潜在扩散模型，实现诊断条件脑MRI合成且无需共享原始数据<br>
◆ 系统比较联邦与集中式训练，并从条件保真度、多样性和真实性三个维度验证两者性能相近<br>
◆ 证明联邦训练可作为多站点脑MRI生成模型的可行路径，为隐私受限场景下的数据增强和多中心研究提供依据...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08352">USB Gym: A Gymnasium Testbed for Closed-Loop Ultrasound View Matching</a><p>论文提出USB Gym，用于闭环超声视图匹配的标准化测试平台，旨在检验将已发表方法组合成完整引导流程后是否足够有效。<br>
◆ 构建基于公开患者CT及标签驱动纹理网络的超声仿真引擎，统一模拟并评估探头移动到目标视图的闭环引导。<br>
◆ 将引导流程拆分为器官分割器、控制器和奖励三个可替换槽位，在同一60个episode、6名留出患者上公平接入20种已发表方法，仅在可检测更优时替换原方法。<br>
◆ 以20个新CT上“组合方法对比原始引导”的较优者作为基准，并用仅仿真可得的位姿oracle设定参考上限。<br>
实验显示探头初始平均距目标16.0 mm，oracle可达1.5 mm；仅SSIM奖励略有可检测优势，最终基准停在13.7 mm，仅为oracle进展的16%。<br>
结论是未调优的已发表方法组合仍无法将探头引导至目标附近，该任务仍待探索，平台可接纳新方法但尚未进行硬件验证。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05084">Sparse Anchors for Visual Multi-Session Registration in Changing Environments</a><p>论文面向环境变化下的视觉多会话配准，提出用稀疏可靠绝对锚点结合会话内相对位姿约束，将新查询会话的完整轨迹配准到已有参考地图。<br>
◆ 构建了“稀疏绝对锚点+会话内相对位姿”的鲁棒轨迹配准框架，可在跨会话可靠对应仅覆盖部分轨迹时仍恢复完整轨迹。<br>
◆ 通过视觉位置识别、局部特征匹配和几何验证生成绝对对齐假设，并用序列一致性剔除不一致假设，保留可靠绝对锚点。<br>
◆ 对锚点采用高斯特征场上的特征度量对齐进行精化，再与相对位姿约束联合进行鲁棒位姿图优化。<br>
在HILTI26建筑工地数据集的15组跨会话实验中，该方法1米内召回94.4%、5米内100.0%，显著优于独立图像定位和直接配准独立SfM几何。<br>
结果表明，稀疏而可靠的绝对锚点能够在剧烈场景变化和部分可匹配条件下实现准确且完整的轨迹配准。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05083">Manifold Embedding of Deep Image Features for Image Matching via Neural Adjoint Maps</a> · <a href="https://github.com/NafieAmrani/NAMI">代码</a><p>本文针对真实图像中同类不同实例间的语义对应问题，指出现有基础模型特征常因正则不足导致最近邻匹配噪声大，尤其密集对应更明显。作者将3D形状匹配中的功能映射引入图像匹配，但需为规则图像网格构造有信息量的非平凡几何。<br>
◆提出基于深度图像特征流形嵌入，并用Galerkin有限元方法推导离散Laplace-Beltrami算子，从而赋予图像网格有意义的流形结构。<br>
◆引入神经伴随映射以表示功能映射中的非线性映射，突破传统线性表示限制。<br>
◆在多个真实图像密集对应基准上实现零样本图像对应新SOTA，并公开代码。<br>
该方法核心贡献是构建了面向图像匹配的流形功能映射框架，将特征流形几何与神经非线性映射结合，提升了对应正则化和密集匹配质量。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.01601">Accurate automated photo-identification of Near Eastern and European fire salamanders</a><p>论文提出一套面向近东火蝾螈、可跨物种迁移的自动照片识别与数据库审计流程，以零样本局部特征匹配解决人工识别慢且易错的问题。<br>
◆ 创新点：采用SuperPoint与LightGlue进行零样本局部特征匹配，无需物种特异性训练即可完成个体重识别。<br>
◆ 创新点：先分离黄色斑点图案，再以高置信关键点匹配数评分，降低多斑点个体累积虚假匹配的混杂，并用两级聚类分配身份。<br>
◆ 创新点：将流程与专家复核结合，可纠正误识别并审计既有数据库，使身份数减少近四分之一。<br>
在留出个体上正确个体排名第一达95.2%、ARI为0.958，未修改迁移至欧洲火蝾螈时两个数据集top-1为95.1%和91.7%，一个数据集重捕识别93.7%（优于五种现有程序的38%–77%，接近人工目检的93.9%）。<br>
这表明该方法无需训练数据、能跨相关物种迁移、可扩展至千个体级数据库，并可在捕获-重捕分析前用于数据库审计。</p></td></tr>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2611.00159">A Generalized Sparse Fuzzy Clustering Framework with Automated Cluster Cardinality Estimation Ability</a><p>本文提出广义稀疏模糊聚类GSFC框架，通过在模糊目标函数中引入连续稀疏惩罚，克服传统模糊聚类隶属度全稠密、抗噪性弱且难以估计真实簇数的问题。<br>
◆ 构建统一的连续稀疏惩罚模糊聚类目标，并针对模糊指数与稀疏指数并存导致无闭式解的问题，设计原始-对偶二分搜索与专用解析路径，严格满足划分约束并将迹隶属度精确驱动为零。<br>
◆ 利用数学强制稀疏性，在初始簇数大于真实簇数时动态剪枝冗余簇，从而自动估计真实簇数。<br>
◆ 引入虚拟噪声汇，将离群点与正常数据隔离，提高高噪声场景下的鲁棒性。<br>
◆ 将框架扩展至线段检测任务，并通过合成数据、高噪声几何压力测试、UCI wine和高光谱图像等实验验证其优于传统模糊基准及现有稀疏可能性与概率软聚类方法。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.40643">Luggage re-identification: A study of strategies towards a real-world application</a><p>本文面向真实视频监控场景，研究从多路视频流到行李检测与重识别的端到端行李ReID流程，弥补现有方法多依赖干净裁剪图像外观匹配、忽视多镜头多视角互补的不足。作者在真实环境基准数据集上系统评估不同流程变体，分析同一行李多视角与多镜头观测的选择和融合方式，并考察跨环境数据集训练对整体ReID性能的影响。核心贡献在于将多视频流互补信息纳入实际行李ReID应用，并给出可操作的策略评估。<br>
◆ 提出面向真实应用的端到端多视频流行李检测与重识别流程。<br>
◆ 系统研究并利用同一行李的多镜头、多视角和多观测互补信息进行选择与融合。<br>
◆ 在真实环境基准上评估跨环境数据集训练等策略，为提升实际场景行李ReID性能提供依据。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39551">Comprehensive empirical evaluation of feature extractors in computer vision</a><p>本文对传统特征检测与描述子进行系统实证评估，覆盖SIFT、SURF、BRIEF、ORB、BRISK、KAZE、AKAZE、FREAK、DAISY、FAST和STAR，并从架构设计与复杂度分析其计算效率和鲁棒性。研究基于Image Matching Challenge Photo Tourism 2020中超过150万张图像，完成超过200万次比较，系统考察旋转、缩放、模糊、亮度变化、仿射、透视、鱼眼和椒盐噪声等条件。结果表明FAST检测器配合ORB描述子和BF匹配器速度最快，ORB在仿射变换和亮度增强图像上表现突出，AKAZE在模糊、鱼眼畸变、旋转和透视畸变下更优。<br>
◆ 构建了覆盖多类传统特征提取器与多种图像变换的大规模统一实证基准。<br>
◆ 揭示了检测器、描述子与匹配器组合对效率和鲁棒性的综合影响。<br>
◆ 给出了面向不同退化与几何变换场景的特征提取方案选型依据。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38349">Aligning Misaligned Benchmarks for Single-View Novel View Synthesis</a><p>论文针对单视图新视角合成评测中参考系与真值位姿对齐这一关键但未标准化的问题，系统分析了现有测试时位姿优化和依赖全场景重建对齐策略的缺陷。<br>
◆提出用传统2D-to-2D与2D-to-3D图像匹配技术对齐三维重建，避免病态的测试时位姿优化和不可行的全场景重建。<br>
◆提出仅在视图间共视区域进行评估，因为只有该区域能够定义正确的真值。<br>
◆发现正确坐标对齐后，显式3D高斯方法达到当前最优，纠正了其此前被纯图像2D方法超越的结论。<br>
◆给出直接利用现成视频生成器和前馈几何估计器的简单基线，无需任务特定训练即可与专门方法相当。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.30799">WovenAnchor Matcher: Specialized Intra- and Inter-Image Context Modeling for Feature Matching</a> · <a href="https://github.com/mmaiLab/WovenAnchorMatcher">代码</a><p>本文提出WovenAnchor Matcher（WAM）半稠密匹配框架，核心是按图像内与图像间上下文的不同角色进行专门化聚合。<br>
◆ 设计角色分工的WAM框架，将图像内空间证据传播与图像间对应区域信息检索解耦。<br>
◆ 提出WovenMamba，以先水平后垂直的状态空间传播实现图像内聚合，形成结构化二维感受野偏置。<br>
◆ 提出AnchorCrossAttention，在局部代表锚点上进行跨注意力，从可能对应区域聚集信息并抑制无关噪声。<br>
在MegaDepth上，WAM取得66.1 pose AUC@5°，较JamMa基线提升2.0个AUC点。<br>
消融实验表明移除或替换任一专用组件都会降低精度，验证了角色专门化聚合设计的有效性。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32058">ACVA-Bench: Beyond Prompt Following in Abstract Concept Visualization Ability for Text-to-Image Models</a><p>本文定义抽象概念可视化能力（ACVA），即T2I模型在无固定视觉参照下将“忠诚”等抽象概念转化为准确、多样且可区分视觉表征的能力，并构建类别平衡的ACVA-Bench进行系统评测。<br>
◆ 提出基于心理语言学规范的ACVA-Bench，在低干预设置下不提供具体物体、场景或视觉隐喻，从语义充分性、表征多样性、概念区分性三个维度评估ACVA。<br>
◆ 针对抽象概念缺乏唯一参考图，提出受概念语义约束的细粒度视觉语义评估方法，将概念语义分解为可独立验证的视觉语义问题，并经人工评估验证有效性。<br>
◆ 系统基准主流T2I模型，揭示其依赖少量原型视觉模式，在表征多样性和概念区分性上仍有明显提升空间。<br>
◆ 提供可解释、可复现的抽象概念可视化评测基础，推动T2I从提示跟随走向更深层的概念理解。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31321">MVLoMa: Multi-View Local Feature Matching with Any Geometry Foundation Model</a><p>MVLoMa提出一种稀疏星图多视角局部特征匹配器，将LoMa从图像对推广到一中心图对多邻居图的匹配场景，避免逐边独立匹配的重复计算并利用多视角几何证据。<br>
◆利用冻结的多视角几何基础模型联合描述星图内所有图像，并把跨视角几何上下文注入局部描述子。<br>
◆通过逐视角自注意力与双向中心—邻居交叉注意力，在单次前向中完成中心图对所有邻居的匹配。<br>
◆仅从深度有效且互可见的稠密warp生成正对应，并显式惩罚违反对极几何的高置信匹配。<br>
◆在HyperSim、ScanNet++、Mip-NeRF 360和Tanks and Temples的25视角星图上，三个阈值均取得最佳macro-average相对位姿AUC，匹配器比顺序评估24条中心—邻居边快2.20倍。<br>
◆同一设计兼容DA3、π3、VGGT和VGGT-Ω等冻结几何编码器，并通过消融验证几何感知描述子、可见性过滤、几何负监督和联合多视角推理的作用。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30875">HimmBO: High-Dimensional Interactive Model-Merging Bayesian Optimization for Image Generation</a><p>HimmBO提出一种两阶段高维交互式模型合并贝叶斯优化方法，将偏好驱动的适配器合并从数十个预选适配器扩展到上千个适配器，并显著降低图像生成开销。<br>
◆筛选阶段通过预生成图像上的水平集估计恢复活跃适配器集合，无需额外图像生成。<br>
◆细化阶段在恢复的低维子空间内优化合并系数，避免直接在高维空间搜索。<br>
◆两阶段均采用风格感知核，使偏好信息能在视觉相似的适配器之间迁移。<br>
在模拟用户图像匹配实验中，HimmBO最终相似度高于所有对比方法，达到给定相似度所需图像生成次数不足先前方法的十分之一。<br>
当适配器集合扩展到1080个时其性能仍稳定，而竞争方法显著退化。</p></td></tr>
<tr><td>2026.10.18</td><td><a href="https://arxiv.org/pdf/2610.25358">LateMatch: Breaking the Interaction Bottleneck via Cacheable Matching for Efficient Visual Localization</a><p>论文针对现有深度特征匹配器在每层紧耦合图像内上下文与跨图匹配、对K张库图需重复执行完整网络且无法缓存的问题，指出严重交互瓶颈。<br>
◆提出可缓存图像匹配新范式，将跨图交互推迟到网络末层，使图像内处理可离线缓存、在线仅执行少量交互计算。<br>
◆提出LateMatch，通过Context Blocks与Interaction Blocks解耦重构现有匹配器，实现通用且高效的视觉定位部署。<br>
◆提出E-SToRE，利用晚期交互块香农熵下降，在跨图交互前动态进行空间token缩减与扩展。<br>
在HPatches、ScanNet、MegaDepth、ETH-3D和Aachen上验证，LateMatch相较标准深度匹配器降低有效计算成本2倍以上。<br>
E-SToRE进一步带来10%至14%额外节省且精度几乎不退化。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.24020">DinoMUSE: A DINOv2-guided Framework for Unsupervised Lateral Motion Estimation in Ultrasound Elastography</a><p>论文提出DinoMUSE，一种DINOv2引导的混合专家无监督框架，用于超声弹性成像中的横向运动估计。针对横向分辨率低、采样频率低且缺乏相位信息，现有局部匹配与物理约束方法上下文不足的问题，该方法引入DINOv2高层视觉表征为运动估计提供全局上下文引导。<br>
◆ 将DINOv2学习到的可迁移高层视觉表示融入运动估计网络，以全局上下文弥补局部匹配信息不足。<br>
◆ 设计基于混合专家的特征融合模块，自适应变换并整合DINOv2特征与局部匹配特征，促进两类表示有效交互。<br>
◆ 构建无监督横向位移与应变估计框架，在仿真和活体乳腺数据上验证其横向精度显著优于NCC、GLUE、RAFT和sPICTURE等方法。<br>
实验表明，DinoMUSE在仿真数据上将横向位移和应变估计的MSE分别降低60%和65%，并在活体乳腺数据中提升应变SNR、CNR及病灶可视化效果，同时保持有竞争力的轴向性能。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21409">CLAD: Keypoint Matching Using Global Line Correspondences</a><p>论文提出CLAD，用全局线对应为关键点匹配提供几何上下文，以克服SIFT、ORB等局部描述子在重复纹理或弱纹理下不稳定的问题。<br>
◆ 将关键点表示成到匹配线邻近度的向量，编码其与场景线性结构的空间关系。<br>
◆ 使用HOME检测清晰和弱线性结构，建立足够线-关键点关联以形成全局上下文。<br>
◆ 把全局几何一致性引入匹配，补充传统局部描述子，提高重复场景的匹配可靠性。<br>
◆ 方法计算轻量、易于实现，并在TUM RGB-D SLAM和户外视频上验证有效性。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16977">The Value of Being Wrong: Self-Mined Visual In-Context Learning from Errors</a> · <a href="https://tree-shu-zhao.github.io/SMILE/">代码</a><p>本文提出 SMILE，一种利用模型自身错误进行自挖掘视觉上下文学习的方法，以更简单方式提升视觉语言模型的 ICL 效果。<br>
◆利用目标 VLM 自身预测错误作为天然反事实示例，直接编码其失败模式，避免属性提取、描述工程和组合图像匹配等多阶段管线。<br>
◆离线构建模型特定的困难负例池，记录该模型过去的错误，使示例选择与具体模型能力绑定。<br>
◆测试时将当前预测作为方向信号，在语义嵌入空间中检索最可能复发的历史错误，形成预测条件化的示例识别机制。<br>
◆该机制统一支持闭集分类和开放式视觉问答，无需任务特定设计。<br>
在四个基准和四个 VLM 上，SMILE 相比 SOTA 基线平均任务得分提升 3.09 分，同时延迟降低 5 倍。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13541">Efficient Confidence-Aware Densification for 3DGS</a><p>本文针对3DGS-MCMC按透明度采样致新图元偏向前景、背景欠重建的问题，提出面向固定预算MCMC的置信度感知误差驱动致密化。它在保持固定预算与渐进增长的前提下，用图像误差而非透明度决定图元放置。<br>
◆ 以屏幕空间梯度大且学习置信度低的区域作为新图元采样位置，优先重建当前解释较差的区域。<br>
◆ 将对渲染贡献最小的图元重定位到高误差区域，实现误差驱动而非透明度驱动的密度控制。<br>
◆ 无需先验或单独初始化，在100k至2M各预算下平均PSNR、SSIM、LPIPS均超3DGS-MCMC；100k恢复ConeGS领先PSNR的0.84dB，500k起PSNR/SSIM在固定预算方法中领先。<br>
◆ 可兼容先验：从ConeGS或EDGS初始化后，100k匹配ConeGS，500k三项指标最佳。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07384">WildMatch: Weakly Supervised Image Matcher Adaptation for Wildlife Re-Identification</a><p>WildMatch研究仅用身份标签对预训练关键点匹配器进行弱监督适配，以提升野生动物个体重识别。<br>
现有方法要么依赖大量标注学习全局嵌入且忽略局部证据，要么直接使用领域无关的现成匹配器。<br>
该方法利用预训练匹配器挖掘信息图像对，从身份一致性生成弱正负监督，并对比微调匹配网络，强化同身份对应、抑制异身份对应。<br>
◆ 首次提出匹配器层面的身份监督适配框架，用于动物重识别。<br>
◆ 无需关键点级或几何对应标注，仅凭监测数据中已有的身份标签实现数据高效领域特化。<br>
◆ 在多个开源数据集上超越现成匹配器和先进局部-全局融合方法，并在开放世界协议下展现对未见个体的可迁移对应先验。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.03167">Geometry-Aligned Semantic Matching for Cross-Modal Planar Image Registration</a> · <a href="https://warren-wzw.github.io/CDPM/">代码</a><p>本文提出CDPM，用于跨模态平面图像配准，解决语义相似未必几何对应、CNN细节缺乏全局跨模态语义引导的问题。该方法先建立几何一致的语义表示，并在细粒度定位中保持其在对应估计中的主导作用。<br>
◆ 采用几何一致的跨模态图像块对渐进适配DINOv3，使语义特征相似度更真实反映跨模态空间对应关系。<br>
◆ 构建DINO为中心的跨模态特征金字塔，用多尺度DINO表示维持稳定跨模态对应，并用轻量CNN分支补充结构细节以精化局部定位。<br>
在三个跨模态数据集上，CDPM均取得更优性能。在VIS-IR上，相比RoMa，其AUC@3/5/10/20分别提升7.36、13.40、13.75和10.42个百分点，mACE从5.83像素降至2.78像素。它还在所有指标上超过RoMa v2，并减少45.6%的FLOPs。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38689">EPIC: Epipolar-Consistent 360° Immersive Stereo Video Generation</a><p>论文针对现有视频扩散模型只面向传统显示、无法生成高分辨率立体360°内容，且时间与立体不一致在沉浸式头显中更突兀的问题，提出EPIC零样本生成管线。<br>
其核心贡献是把现有视频扩散模型扩展为4K立体360°视频生成，用于按需沉浸式内容。<br>
◆ 提出受双目视觉与深度感知启发的极线感知360°图像匹配度量，可捕捉跨视图的时序与立体几何不一致。<br>
◆ 将该度量作为偏好信号，在有限训练数据下进行直接偏好优化，提升时空与立体一致性。<br>
◆ 构建零样本管线，无需从头训练即可生成4K立体360°视频，并提供可扩展的沉浸式生成路径。<br>
该工作实现了360°立体视频生成，并为混合现实等沉浸式显示带来多样化按需体验。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.37015">RBF-GNN: Rational Basis Functions for Pseudo-Coordinate based Graph Convolutions</a> · <a href="https://github.com/pawelswoboda/RationalBasisCNN">代码</a><p>论文提出RBF-GNN，一种基于伪坐标的图神经网络，可利用欧氏、球面或角度坐标形成更强的空间归纳偏置。它在SplineCNN架构基础上，用有理Padé基函数替代稀疏激活B样条，并设计样条子空间初始化和保持方差的权重重缩放来改善训练。<br>
◆ 用有理Padé基函数替代B样条，避免基函数数量随维度指数增长。<br>
◆ 支持欧氏、球面或角度伪坐标，增强空间归纳偏置。<br>
◆ 提出样条子空间初始化与保持方差权重重缩放，提升训练效果。<br>
◆ 在多种采用SplineCNN的架构上仅替换该模块，即在语义关键点匹配、形状匹配和事件相机视觉任务上取得更优结果。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36980">UltraMatch: Transport Path Routing for Ultra-Fast and Memory-Efficient Image Matching</a> · <a href="https://github.com/JiajunLe/UltraMatch">代码</a><p>UltraMatch是一种超高效、可扩展的半稠密图像匹配框架，旨在解决现有方法中密集token级匹配带来的二次计算与内存开销。<br>
◆提出轻量Transport Path Router，在粗块表示上为每个源块排序并仅保留少量候选目标块，将后续token级匹配限制在选定路径，避免构建完整token-to-token匹配矩阵。<br>
◆设计稀疏全局Dual-Softmax，仅在路由后的块候选上执行匹配，同时保留稀疏匹配空间中的全局竞争。<br>
◆采用面向部署的结构重参数化特征提取与共享参数的微小精匹配头，进一步降低推理成本和内存占用。<br>
◆该路由策略可迁移至EDM和ELoFTR，带来约2倍端到端加速且无精度损失。<br>
实验表明UltraMatch在精度上有竞争力，比SuperPoint+LightGlue快1.67倍且峰值内存仅0.44 GiB，并可在单张RTX 3090上支持最高6K分辨率推理。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31915">Facial classification Using Hybrid Quantum Machine Learning</a><p>本文提出一种可在标准计算硬件上运行的混合量子-经典人脸识别流水线，以解决资源受限场景下混合量子方法研究不足的问题。<br>
◆ 设计gamma校正、对比度增强与PCA预处理，并将特征编码进8量子比特变分量子分类器，再结合经典图像匹配完成识别。<br>
◆ 在含5万张图像（CelebA人脸与CIFAR-10非人脸）的实验中，准确率和训练效率超过已报道的CPU训练FaceNet基线。<br>
◆ 在GPU和量子硬件上评估，并在Mahindra大学与Lloyds Technology Centre合作部署出勤监控，CPU推理每人0.2至0.5秒且对戴眼镜鲁棒。<br>
◆ 证明混合量子方法可在现有CPU硬件上用于人脸识别，具备实际部署可行性。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17905">Co-occurrence-Aware Quadratic Assignment for Local Feature Matching in Simultaneous Localization and Mapping</a><p>论文针对Visual SLAM中最近邻匹配在多个相似代价候选下难以选出正确关键点对的问题，提出一种考虑两个关键点对之间成对共现关系的局部特征匹配方法。<br>
◆ 创新点一：将关键点匹配建模为二次分配问题，利用关键点对之间的共现约束提升匹配判别能力。<br>
◆ 创新点二：针对该NP-hard组合优化问题，采用基于模拟分岔的Ising机进行求解，实现快速近似优化。<br>
◆ 创新点三：在HPatches数据集上将匹配精度较传统方法提升约8个百分点，并成功集成到ORB-SLAM3中。<br>
在KITTI中多个同形状物体重复排列的困难场景下，该方法使绝对位姿误差改善3.78倍、相对位姿误差改善2.85倍。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.09507">RoMa-$Ω$: What Feed-Forward 3D Models Know About Image Matching</a><p>本文探究前馈3D重建模型对图像匹配的知识，并分析零样本patch特征匹配、3D点预测直接匹配和基于学习表示训练完整匹配器三种场景。<br>
◆系统评估VGGT等前馈3D模型在图像匹配中的零样本、线性探测和端到端训练表现。<br>
◆发现其零样本匹配较弱且深层更差，但学习表示对线性探测和完整匹配流程具有强迁移价值。<br>
◆证明无需训练，其原始3D点预测在中等视角变化和模态差异下也能取得有竞争力的匹配结果。<br>
◆提出RoMa-Ω，用VGGT-Ω替换RoMa v2的DINO骨干，在多个基准上超越现有匹配器，WxBS较RoMa v2提升8.1 mAA。</p></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06726">Back to the Feature: Zero-Shot 6DoF Pose Estimation via Dense Local Features</a><p>B2TFPose是一种无需训练的零样本6DoF位姿估计方法，仅利用单个冻结的DINOv3视觉Transformer提取密集局部特征，即可跨越合成到真实的领域差异，无需任何任务微调。该方法重新审视经典局部特征匹配范式，并借助大规模自监督基础模型实现对新物体的位姿估计。在BOP基准的七个核心数据集上，B2TFPose无需精修即达到40.7平均AR，加入精修后达到56.4，超越现有无训练方法，并优于部分有监督方法，且推理速度具有竞争力。其核心贡献包含以下三点：<br>
◆ 提出测地线非极大值抑制策略，用于选取视角多样化的模板集，支撑由粗到精的对应匹配。<br>
◆ 提出渲染引导的重新对应机制，在估计位姿处合成物体特定视图并重建密集2D-3D对应，无需额外参数即可锐化初始位姿。<br>
◆ 设计多掩膜假设选择策略，联合评分多个分割候选，有效解决分割模糊问题。</p></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06343">Radiation, Rotation and Scale Invariant Feature Descriptor for Multimodal Image Matching</a> · <a href="https://github.com/yeyuanxin110/RRSI">代码</a><p>本文提出一种面向多模态图像匹配的辐射、旋转与尺度不变特征描述子RRSI，有效应对几何形变和非线性辐射差异的挑战。其核心贡献在于设计了一个端到端的深度学习框架，能够联合编码模态间的几何与辐射关系。<br>
◆ 提出双头区域采样模块，同时进行笛卡尔和对数极坐标采样，兼顾空间结构并增强对旋转和尺度的鲁棒性。<br>
◆ 在统一深度特征空间中实现模态内、双头采样和模态间区域的联合特征编码、交互与融合，提升匹配精度。<br>
◆ 引入双向跨模态生成式重建约束，通过解码隐特征生成对应模态的结构块，锚定模态不变的几何拓扑，且推理时无额外开销。实验表明该方法在光学红外与光学SAR数据集上性能优越，支持0到360度全旋转及最高四倍尺度变化，并在计算机视觉、遥感和医学图像上展现良好泛化性。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.04965">ARC-Loc: Leveraging Azimuthal Ray Convergence as a Geometric Cue for Direct Cross-View Localization</a><p>ARC-Loc提出一种全新的跨视角定位范式，无需BEV变换或外部深度模型，即可直接匹配地面图像与卫星图像。其核心思想借鉴人类“后方交会”定位技巧，将地面关键点转为卫星地图上的方位射线，并通过射线汇聚于用户位置这一几何约束完成定位。该方法设计了最小方位射线汇聚求解器确定交点，同时引入ARC损失来优化匹配网络，实现了显式的线到点对应。<br>
◆ 创新性地将地面到卫星匹配简化为二维方位射线求交，绕开病态的2D到3D提升过程，避免几何畸变与计算开销。<br>
◆ 提出轻量级ARC求解器和配套ARC损失，使网络训练可直接优化定位目标，且无需外部深度先验。<br>
◆ 在保持竞争精度的前提下，推理更快、内存更省，并能轻松嵌入现有跨视角定位框架，工程实用性突出。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2608.29733">XDG: Accelerated Visual Disambiguation</a> · <a href="https://github.com/xtcpete/xdg">代码</a><p>该论文针对三维重建中视觉混淆（doppelganger问题）导致错误匹配的难题，提出了一种高效的可扩展视觉消歧模型XDG。其核心洞察是3D基础模型已具备跨视角几何推理能力，因此消歧任务应直接适配骨干网络的表征，而非额外训练庞大的解码器重新学习配对关系。<br>
◆ 创新点一：XDG采用轻量化的LoRA适配器对Depth Anything 3进行微调，避免了传统方法在骨干网络之上叠加重型Transformer分类器带来的巨大计算开销。<br>
◆ 创新点二：创造性地将Depth Anything 3中的相机令牌重新用作紧凑的配对级分类令牌，再通过小型MLP头预测候选图像对是否观测到同一三维表面。<br>
实验结果表明，XDG在保持与当前最优消歧方法相当精度的同时，实现了超过3倍的推理加速，在包含数千张图像的LaMAR场景中可节省十余小时处理时间，展现了出色的精度-效率权衡。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02126">Scalable Bayesian Optimization of Composite Functions for Image-Based Inverse Problems in Materials Characterization</a><p>本文针对材料表征中从图像反演物理参数依赖昂贵模拟的问题，提出可扩展的复合函数贝叶斯优化方法SBOCF，用于通过PACBED图像匹配估计样品厚度和晶体倾角。<br>
◆ 利用图像匹配目标的已知复合结构及模拟图像中的中间信息，将PACBED图像表示为分块级摘要和两个校正项，在保持原始逐像素目标的同时把建模输出从24649降至11。<br>
◆ 在仅50次模拟器评估预算下，SBOCF在厚、薄样品合成基准上优于标准期望改进贝叶斯优化，厚样品中位最终SSE最多降低290倍。<br>
◆ 在实验数据上无需任务特定预训练即可获得与已有报道一致的参数估计，并在模拟倾角样品中利用其估计改善下游叠层重建的原子清晰度。<br>
这些结果表明SBOCF是面向昂贵模拟器和高维结构化输出反问题的一种有前景方法。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02012">GeoStore: Finding Small Storefronts in Large Scenes -- A Fine-Grained POI Localization Benchmark with Global-to-Local Asymmetric Matching</a><p>该论文针对POI本地化任务,指出其与视觉位置识别(VPR)的本质差异:查询图像是目标占据画面主体的近景特写,而参考图像是目标仅占小区域且周围有大量视觉相似店铺的远景街景,呈现显著的非对称细粒度匹配特性。现有面向VPR的全局描述子方法因单一向量难以突出小目标而表现受限。<br>
◆ 提出了首个面向该非对称细粒度开放集设定的基准GeoStore,填补了POI本地化系统化评测的空白。<br>
◆ 提出了GLAM全局到局部非对称匹配框架,结合检索锚定的全局描述子与局部非对称通路,将参考图像编码为压缩的区域token集合,通过可学习的软晚期交互与单查询探针进行匹配。<br>
◆ 推理阶段复用同一组token实现轻量的互最近邻重排序,在Recall@1/5/10和mAP上超越强基线,同时重排序特征量减少约5倍、每对匹配成本降低约两个数量级。</p></td></tr>
<tr><td>2026.08.30</td><td><a href="https://arxiv.org/pdf/2608.03423">SGFormer: Structure-Guided Transformer for Robust Local Feature Matching</a><p>该论文针对局部特征匹配中现有无检测器方法(如LoFTR)在大幅视角变化场景下出现的注意力发散问题,提出了一种新颖的结构引导Transformer网络SGFormer。研究发现,标准Transformer的无约束全局注意力机制会使部分高置信度匹配落在重叠区域之外,降低匹配可靠性。<br>
◆提出Triple-Structure-Attention(TSA)模块,利用网络浅层局部特征强化显著结构区域的特征表达,引导后续Transformer阶段将注意力聚焦于具有显著结构的重叠区域。<br>
◆采用半稠密的由粗到精匹配流水线,自适应地更新显著结构附近的注意力,在提升全局建模能力的同时抑制非重叠区域的干扰。<br>
◆在多个具有挑战性的摄影测量基准数据集上的实验表明,SGFormer有效缓解了注意力发散现象,显著提升了匹配精度与鲁棒性。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27181">SSMB: Self-Supervised Local Feature Detection under Motion Blur</a><p>针对运动模糊破坏局部结构、降低关键点重复性的问题，现有去模糊再检测流程昂贵且易引入复原伪影，回归手工关键点的方法又受限于手工检测器假设。<br>
本文提出SSMB，一种无需去模糊、无需手工检测器和外部伪标签的自监督运动模糊关键点检测器。<br>
◆ 提出局部判别增强LDE模块，在全局特征混合后恢复细粒度局部判别能力。<br>
◆ 设计两阶段训练：先在合成形状上做几何预训练以无外部检测器地获得空间判别能力，再在真实清晰-模糊图像对上做模糊感知训练。<br>
◆ 构建多组件自监督目标，联合跨域一致性、几何对齐与空间覆盖，学习模糊不变检测。<br>
在关键点检测、图像匹配、相对位姿估计和视觉定位等任务上，SSMB均达到稀疏关键点检测器的新最优，持续优于监督和自监督基线。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23012">Misanthrope: A Privacy-Preserving Keypoint Detector</a> · <a href="https://github.com/fratopa/misanthrope">代码</a><p>本文针对图像匹配中局部特征易受反转攻击、尤其边缘设备特征传到远程服务器时泄露隐私的问题，提出隐私保护关键点检测器Misanthrope。它通过自蒸馏训练避免在人物上检测关键点，从源头缓解反转攻击，而非事后混淆，并证明传统特征反转可用于人物检测与重识别而Misanthrope能有效缓解。<br>
◆ 提出通过自蒸馏避开人物关键点的隐私保护关键点检测器。<br>
◆ 从源头而非后处理角度缓解特征反转导致的人物隐私泄露。<br>
◆ 在被人物干扰的照片旅游与野外里程计场景中匹配性能不降反超现有最优。<br>
◆ 在IMC2021 Phototourism测试集9个场景中7个成为最佳稀疏特征提取器，并开源模型与评估脚本。</p></td></tr>
<tr><td>2026.08.23</td><td><a href="https://arxiv.org/pdf/2608.22577">CausalCache: Conditional High-Fidelity Restoration for Long-Horizon GUI Agents</a><p>CausalCache 针对长程 GUI 智能体在视觉上下文预算受限时难以兼顾历史保真度的问题，提出了条件保真度恢复框架：每个事件以摘要形式存储并链接归档截图，预算 B 决定哪些事件被提升为&quot;摘要+图像&quot;形式。与 Recent-B 将所有槽位分配给最近事件不同，CausalCache 跨完整轨迹重新分配预算，仅当远距事件的条件边际效用更高时才替换近期图像。方法在 OSWorld-Verified 上比纯摘要记忆提升约 13 个成功率点；在跨应用移动基准上整体提升 3.7 分，记忆关键子集提升 8.6 分，匹配对照组无显著差异。<br>
核心创新点：<br>
◆ 提出条件保真度恢复机制，根据条件边际效用跨完整轨迹动态分配视觉预算，使高保真图像资源从机械偏向近期事件转向任务相关的关键事件。<br>
◆ 设计历史门控键值适配器（HGKV），仅修改被恢复的历史图像令牌，无历史图像时完全旁路，对冻结策略影响最小。<br>
◆ 引入匹配预算对照组与按臂锚定的双重差分监督，确保预算开销相同情况下，仅真正的选择性恢复才获得增益。<br>
◆ 构建预算感知选择器，在摘要事件中自动挑选最值得恢复为高保真的目标，提升决策可解释性与效率。</p></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18624">Evaluation of Image Matching Methods for Visual Odometry on UAVs</a><p>本文针对无人机在GNSS失效时的导航需求，评估图像匹配方法在视觉里程计中的表现。作者在自建合成数据集上，用向下相机搭建完整VO流程，测试近期先进图像匹配方法。结果表明，RoMa匹配器整体效果最佳，但SIFT也能超过部分近期先进方法。<br>
◆ 将多种最新图像匹配方法放入面向无人机的完整视觉里程计系统中统一评估。<br>
◆ 采用向下相机视角的自建合成数据集，聚焦GNSS拒止下的UAV位置跟踪。<br>
◆ 实证发现RoMa最优而SIFT仍具竞争力，为VO匹配器选择提供依据。</p></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2609.25022">NPLSD: Accelerating Line-Segment Detection on NPU Microcontrollers</a><p>NPLSD针对STM32N6 Neural-ART NPU与Transformer线段...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2609.26168">TRACE: Transparent Retrieval for Abstract Concept Evaluation</a><p>论文在十二个七巧板剪影的单轮指称任务上，比较六个现成视觉语言模型与一个不使用学习视觉表征的透明基线，追问该任务是否真需大型预训练VLM。<br>
◆ 提出透明检索基线：仅用经典SIFT关键点匹配与检索图像信号质量指数，无需学习视觉表示且可检查。<br>
◆ 在相同试次上，该基线匹配最强VLM SigLIP-large并显著优于其余五个CLIP/OpenCLIP变体，即便它额外检索了外部图像。<br>
◆ 结果表明学习到的视觉表征不是该任务瓶颈，给定检索图像后形状适配的经典相似度已足够。<br>
◆ 发现抽象落地能力在VLM间差异大，从15%到39%，说明弱点模型特定而非对比预训练固有，并在KiloGram上对CLIP泛化且逐形状难度与人类可命名性相关。<br>
最后提出以显式可检查的听者侧约定状态表示，将方法拓展至交互式多轮指称，作为未来工作。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.11037">Multi-Level Evidence Aggregation for Robust Facial Phenotype Retrieval in Rare Genetic Disorder Prioritization</a><p>针对现有GestaltMatcher逐点比对未充分利用同一患者多图和疾病多患者证据的问题，本文提出一种推理时多级证据聚合框架，且无需修改底层GestaltMatcher-Arc编码器。<br>
◆ 在嵌入层面聚合同一患者的多张图像，形成更稳健的患者表征。<br>
◆ 构建患者加权疾病质心，以疾病级证据增强检索。<br>
◆ 采用混合个体-质心评分，融合测试患者观察、疾病级gallery证据和局部最近邻证据。<br>
在GMDB v1.1.4上对GMDB-Freq、GMDB-Rare及多图患者子集统一评估，Top-1准确率分别从38.52%升至48.82%、从19.38%升至23.79%、从46.12%升至60.94%、从18.54%升至26.71%。<br>
结果表明，推理时聚合可提升罕见遗传病面部表型检索，推动从孤立单图匹配转向多级患者和疾病证据聚合。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09519">XFeat Revisited: Reproducibility and Evaluation of a Lightweight Image Matcher</a><p>本文对轻量图像匹配器XFeat开展可复现性研究，基于论文与补充材料重新实现架构，并对比重评估官方检查点与复现模型。<br>
◆ 系统揭示论文、补充材料和公开代码在主干布局、融合模块与训练损失上的实现差异，并区分重评估与复现。<br>
◆ 在MegaDepth-1500和ScanNet-1500上验证复现模型可接近甚至部分超越原检查点，支持其精度与效率权衡主张。<br>
◆ 通过架构消融发现并行关键点分支对半稠密匹配重要但增益被夸大，单跳连接具体位置证据仍不充分。<br>
◆ 复现下游任务显示单应估计结果接近，但Aachen视觉定位低于报告值，提示对未充分说明的评估细节敏感。<br>
◆ 扩展至零样本分布外与跨模态匹配，发现XFeat在部分视网膜、热红外语遥感场景有效，但严重模态偏移下性能急剧下降。</p></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06439">A Low-Latency ASIC Architecture for Real-Time Line Segment Detection</a><p>本文提出一种基于步长算法的低延迟ASIC架构，用于嵌入式视觉中的实时线段检测，实现全流水线、每周期处理一像素且延迟确定。<br>
◆ 采用寄存器行缓存与数据复用，降低访存开销和功耗。<br>
◆ 采用无乘法器MCM滤波，减少乘法资源与硬件成本。<br>
◆ 采用8类角度量化并结合类CAM关联存储器，实现单周期匹配。<br>
◆ 优化重复线段去除机制，提升检测输出质量。<br>
45nm CMOS下VGA达325 FPS、Full HD达48 FPS，功耗25.54 mW、面积0.412 mm²，125MHz时VGA达406...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.04106">LoRetta: A Foundation Model and Extensive Dataset for Global-Scale Remote Sensing Dense Image Matching</a><p>◆ 将全球尺度遥感密集匹配重构为“定位-配准”：先定位可匹配重叠与仿射几何，再在对齐框架内细化密集残差。<br>
◆ 提出LoRetta基础模型，耦合可匹配性感知的仿射定位与引导式密集配准。<br>
◆ 构建LEVIR-GM全球多时相光学匹配基准，含103K对齐和827K增强图像对，覆盖六大洲、五年、0.5至1024米分辨率，并提供原生可匹配性标签。<br>
◆ 建立兼容稀疏、半稠密和稠密匹配器的统一评估协议。<br>
◆ 在LEVIR-GM上，LoRetta的AUC达83.3%，比最强基线RoMa v2高1.6点，1和2像素PCK分别提升6.5和8.2点，推理延迟降低47.8%。<br>
◆ 宇航员到卫星、无人机到卫星地理定位实验表明其可作为可复用几何对齐器，具备良好迁移能力。</p></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.03101">Double Down on Defense: Strengthening Deep Perceptual Hashes against Evasion Attacks without Retraining</a><p>本文针对深度感知哈希在对抗扰动下易被规避匹配的问题，提出了DualShield防御框架。核心思路是在不重训练、不修改原有模型的前提下，通过匹配流程和参考图预处理两个环节增强鲁棒性。<br>
◆ 匹配时引入随机平滑机制，对扰动后的参考-查询图像对聚合决策，理论上可获得约0.3的ℓ2认证鲁棒半径，保证该范围内的查询扰动无法规避匹配。<br>
◆ 发布前对参考图像添加优化得到的、肉眼难以察觉的扰动进行&quot;硬化&quot;预处理，使后续匹配对对抗攻击天然更具抵抗力。<br>
◆ 采用即插即用设计，可与八种主流深度感知哈希及多种数据集兼容，无需访问或修改底层模型结构，显著降低各类自适应白盒、黑盒及图像变换攻击的成功率，同时保持低碰撞率。<br>
该工作表明，通过改进匹配策略和发布前图像硬化，可在不付出重训练代价的前提下有效提升深度感知哈希系统的安全性。</p></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.28796">Can Synthetic Data Overcome the Generalization Limits of AI-Based Flower and Pod Detection Across Cowpea Breeding Genotypes and Environments?</a><p>该研究针对豇豆育种中AI视觉模型在不同基因型与环境（G×E）组合下泛化能力下降的问题，系统量化了跨地点、跨季节的花朵和豆荚检测性能衰减，发现花朵检测mAP@50从76.3%降至最低50.6%，豆荚检测对分布漂移更为敏感。为规避逐一标注真实图像的高昂成本，作者提出利用程序化3D模型渲染合成图像替代人工标注的思路，但发现纯合成监督因相机成像差异存在域鸿沟。<br>
◆ 创新点一：提出域鸿沟感知的相机真实感增强策略，通过Wasserstein距离对齐真实图像统计量来度量并优化合成数据与真实域之间的分布差异。<br>
◆ 创新点二：引入线性HDR表示方法，在相同域鸿沟下比8位表示获得更大的检测性能提升，揭示了位深对域迁移增益的关键影响。<br>
◆ 创新点三：证明优化后的HDR合成数据仅需配合少量真实图像即可匹配或超越全真实数据基线的空间泛化效果，并在极低样本量下对豆荚检测收益最大。</p></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.27779">CXR-Retrieve: Compositional Text-to-Image Retrieval in Chest Radiography</a><p>本文针对胸部X光影像检索中短文本查询与现有模型目标不匹配的问题，提出CXR-Retrieve结构化基准，包含MIMIC-CXR-JPG官方测试集的5159张图像和145条文本查询，覆盖单一及联合发现、阳性与阴性表述，并以是否满足全部病理约束作为相关性标准。<br>
◆创新性地定义了组合式临床检索任务，强调查询中的连词和否定语义必须被完整满足，而非简单匹配报告措辞。<br>
◆揭示了现有视觉语言模型存在客观偏差，即只关联词面却无法处理“有肺不张且无肺炎”这类复合约束。<br>
◆提出了标签感知对比微调目标，通过吸引具有一致病理断言（含共同确认的阴性）的图像文本对，并显式排斥矛盾对，来建模临床断言方式。<br>
◆在CXR-CLIP基础上，该方法将双病理联合查询的Precision@5提升8.5个百分点，否定查询提升22.0个百分点，证明检索训练必须区分发现是否被临床断言。</p></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27194">VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion</a> · <a href="https://github.com/cvg/vidmap">代码</a><p>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.26973">Robust RPC Bundle Adjustment for Multi-Date Satellite Imagery with Season-Invariant Correspondences</a><p>针对多日期卫星影像中季节、照度等地表变化导致的跨时相匹配难题，传统基于手工特征的RPC光束法平差方法难以获得稳健的同名点。本文提出一种感知外观的RPC精修流水线，将学习驱动的局部特征匹配与全局图像描述子筛选相结合，以提升无GCP条件下多视图相对RPC精修的精度与效率。该流水线在匹配前对图像对进行兼容性筛选，再以学习特征完成对应构建，从而在异时相集合上兼顾了连接的完整性与匹配的可靠性。<br>
◆ 采用学习型局部特征匹配获取对季节变化稳健的同名点对应，解决异时相图像间传统手工特征匹配易失效的问题。<br>
◆ 引入全局图像描述子选择视觉兼容的图像对，剔除冗余和易错匹配，同时保持匹配图的整体连通性。<br>
◆ 在39至42视图的季节多样WorldView-3影像集上验证，方法在几何一致性误差和匹配耗时两方面均优于现有开源基线，使多日期卫星影像的RPC精修更加鲁棒高效。</p></td></tr>
<tr><td>2026.07.26</td><td><a href="https://arxiv.org/pdf/2607.23468">Robust 6-DoF Object Pose Tracking with Built-In Recovery under Occlusions and Rapid Object Motions</a><p>本文针对RGB-D数据下6自由度物体位姿跟踪在遮挡和快速运动场景中易失败的问题，提出了一种具有内置恢复机制的鲁棒跟踪方法。<br>
◆融合了基于学习的关键点匹配与基于优化的对齐策略，实现高效准确的位姿估计。<br>
◆设计了新颖的失败检测与恢复模块，可实时监控位姿可靠性，自动识别跟踪发散或遮挡状态。<br>
◆跟踪失败时执行全局重检测与位姿估计，并通过严格的候选验证机制确保恢复的可靠性。<br>
◆还构建了一个包含遮挡与快速运动场景的新数据集用于评估。<br>
实验结果表明，该方法在常规序列上达到state-of-the-art精度，运行时速达57.6 FPS，并在挑战性条件下展现出最鲁棒的跟踪性能。</p></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.18936">NGPS: GPS-Denied Aerial Geo-Localization and 2.5D Reconstruction via Deep Satellite Image Matching and Multi-Rate Sensor Fusion</a> · <a href="https://github.com/snktshrma/ngps_flight">代码</a><p>NGPS是一种面向高空无人机的视觉地理定位框架,无需GPS即可通过将下视图像与地理参考卫星影像进行深度特征匹配,实现绝对定位,并支持实时2.5D地理参考正射影像重建。系统在五个60至150米高度的飞行序列上达到2.94米的定位均方根误差,最差情况绝对轨迹误差为6.04米,相比单目视觉惯性里程计提升了3.5倍,且可在NVIDIA Jetson Orin NX上实时运行。<br>
主要创新点如下:<br>
◆ 提出自适应置信度加权无迹卡尔曼滤波融合机制,以RANSAC内点比率、重投影误差和匹配置信度共同调制NGPS协方差,实现可靠的传感器融合。<br>
◆ 设计基于VIO速度的预测性核提取方法,利用视觉惯性里程计速度预测卫星影像搜索区域,显著提升匹配效率与精度。<br>
◆ 构建异步多速率时间优先级队列,按时间顺序交织融合绝对位置(1-2 Hz)、VIO(10-20 Hz)和IMU(100-200 Hz)三种更新,实现高频稳定的位姿估计。<br>
◆ 结合VINS位姿图全局优化,以NGPS绝对校正作为锚点,进一步生成2.5D地理参考正射影像,拓展了系统的应用价值。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.12818">Breaking Déjà Vu: Independent Auditing of Visual Place Recognition through Vision-Language Reasoning</a><p>该论文针对视觉位置识别(VPR)中阈值固定、依赖标注数据、难以应对环境变化的核心痛点，提出了视觉位置识别审计(VPR Auditing)这一新任务范式，将VPR的可靠性验证从模型内部置信度转向外部独立推理，从而避免错误闭环污染SLAM轨迹与地图。<br>
◆ 提出基于视觉语言模型(VLM)的检索后独立审计框架，对查询图像与候选图像进行联合推理验证，实现实例级判断，无需依赖特定架构的置信度、部署环境的先验知识或数据集相关的阈值。<br>
◆ 突破传统阈值调参对标注验证集的依赖，使VPR系统在缺乏地面真值的真实场景中仍能保持鲁棒，对安全关键机器人应用具有重要意义。<br>
◆ 在六个基准数据集、五种SOTA VPR方法与四种VLM上进行了系统实验，验证了方法的通用性与可迁移性。<br>
实验结果表明，该方法将召回率@1平均提升13.6%，同时将错误接受率降至12%，精度保持在95%以上，覆盖率超过75%，显著优于现有最优验证方法。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06600">MiLSD: A Micro Line-Segment Detector for Resource-Constrained Devices</a><p>针对MCU级资源受限设备上线段检测的挑战，本文提出MiLSD系统，在亚兆字节内存预算内最大化检测精度，并系统研究表征方式、量化位宽与后处理策略之间的权衡关系。<br>
◆提出F-Clip线段表示方法，将线段建模为中心点结合长度与角度参数，在紧凑全卷积骨干下学习效率优于其他表示形式。<br>
◆系统对比三种输出表示与不同位宽量化方案，发现8位量化基本保持全精度性能，4位量化在角度回归上退化严重，量化感知训练仅能部分恢复。<br>
◆融合子像素解码、测试时增强与轻量级验证器等推理增强技术，将ShanghaiTech Wireframe数据集sAP10从0.25MB模型下的10.6提升至1MB预算下的24.1。<br>
◆首次绘制了嵌入式视觉系统中表征方式、量化位宽、模型容量与后处理策略多维度的精度-内存权衡全景图，为后续微小型线段检测器设计提供参考。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04811">Hybrid Deep Learning for Traceability and Classification of Industrial Slate Tiles</a><p>这篇论文针对板岩瓦片工业生产中的实例重识别与产地分类问题,提出了一种轻量级混合深度学习框架,将图像匹配与分类任务统一在单一架构中。研究者构建了一个包含2610张图像、涵盖6个开采场地的板岩瓦片工业数据集,填补了该领域公开数据的空白。在实例匹配分支中,采用XFeat特征提取与LightGlue匹配头相结合,使匹配性能AUC提升15.4%。在分类分支中,通过共享并融合两个骨干网络的特征,相较标准MobileNetV3准确率提升10.9%。实验结果验证了所提方法在工业场景下对自然材料视觉变异的鲁棒性和实用性。<br>
◆ 提出统一的混合深度学习框架,将特征匹配与分类任务融合于单一架构<br>
◆ 利用XFeat与LightGlue组合实现工业级实例重识别<br>
◆ 设计双骨干特征共享与融合机制以提升分类精度<br>
◆ 构建首个板岩瓦片工业数据集(2610张图像,6个产地)</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03621">A Vision Based System for Guided and Collaborative Reconstruction of Fragmented Documents</a><p>本论文提出了一种基于视觉的协作式碎片文档实时重建系统,用于文化遗产保护中的破损纸质文档复原。系统采用协作机器人配合专门设计的真空吸附装置,能够轻柔精准地定位纸片,对8平方厘米的碎片实现0.57毫米的定位重复精度,有效避免对脆弱文物的损伤。该系统支持两种工作模式:人工操作结合视觉引导,以及机器人全自动定位,为使用者提供灵活的交互选择。研究者系统评估了多种局部特征匹配方法在不同文档类型、旋转缩放及破损程度下的表现,发现无检测器的SE2-LoFTR方法在受损及光学变异的档案材料上表现出最强的鲁棒性。论文的主要创新点可概括如下:<br>
◆ 设计了专用真空吸附末端执行器,使协作机器人能够安全处理易碎的纸质文物碎片,实现毫米级精确定位。<br>
◆ 构建了人机协作的双模式重建框架,支持视觉辅助手动操作与全自动重建灵活切换。<br>
◆ 系统比较了多种特征匹配算法在碎片拼接任务中的性能,验证了SE2-LoFTR对受损和光学退化文档的优越鲁棒性,为实际应用提供了方法选择依据。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2606.31077">AnyMatch: Supercharging Universal Multi-Modal Image Matching with Large-Scale Single-View Images</a><p>◆论文提出AnyMatch框架，用低成本、易获取的单视图图像生成多视角、多模态图像匹配训练数据，缓解真实大规模标注数据稀缺问题。<br>
◆方法结合单目深度估计、显式3D重投影、扩散式修复和跨模态图像翻译，同时保证外观多样性与几何一致性。<br>
◆其标注由3D重投影直接产生，避免了传统SfM-MVS流程中的误差累积，更适合训练精确匹配模型。<br>
◆AnyMatch具备强可扩展性，可通过输入图像、相机参数和视角设置控制场景多样性与匹配难度。<br>
◆基于该框架构建的Any-syn数据集显著提升LoFTR、EDM、RoMa等模型在多模态匹配基准上的泛化性和鲁棒性。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2605.31597">SOCO: Benchmarking Semantic Object Correspondence in Vision Foundation Models</a><p>本文提出SOCO基准，旨在解决视觉基础模型中结构化对象理解评估协议不一致和部件级监督有限的问题。<br>
◆构建了包含对应类型分类法的语义对象对应基准，在100个类别和超百万对应对上提供一致且具功能意义的关键点标注。<br>
◆引入关键点语言描述，支持对大型视觉语言模型细粒度部件级理解能力的系统评估。<br>
◆揭示视觉骨干网络虽编码强语义结构，但跨类别迁移对应能力差且仅部分捕获部件位置。<br>
◆发现大视觉语言模型擅长文本提示定位但视觉参考跨图匹配较弱，暴露语言接地与视觉对应间的鸿沟。<br>
◆证明对应性能比ImageNet分类性能更能强有力地预测分割、跟踪及3D检测等密集下游任务的表现。</p></td></tr>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.29697">MF-UAVPose6D: A Model-Free Monocular 6-DoF Pose Estimation Framework for Fixed-Wing UAVs</a><p>◆ 提出MF-UAVPose6D，一个面向固定翼无人机的无模型单目6-DoF位姿估计框架，推理时仅需RGB图像和相机内参，无需CAD模型或关键点先验。<br>
◆ 通过热图引导的中心定位获得稳定目标锚点，提升非合作目标在复杂视角和远距离条件下的检测与定位可靠性。<br>
◆ 设计Perspective-Aware Module建模观测射线先验，使网络更好理解单目成像中的透视几何关系。<br>
◆ 引入Dynamic Topological Sampling，补充机翼、机身、尾翼等弱结构线索，增强对固定翼外形拓扑的利用。<br>
◆ 采用平移与旋转解耦的位姿解码机制，并构建FW-UAV6DPose合成数据集；实验表明该方法在旋转估计、深度恢复和整体位姿评估上兼具精度、效率与鲁棒性。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28568">KM-Speaker: Keypoint-Based Style Control for High-Quality Speech-Driven 3D Facial Animation and Dialogue Localization</a><p>◆ KM-Speaker提出一种基于关键点条件的流式生成框架，用参考表演同时实现全局风格引导和逐帧级表情控制。<br>
◆ 该方法面向高质量语音驱动3D面部动画，解决现有可控模型依赖低质量野外数据而损害真实感的问题。<br>
◆ 论文设计了解耦策略，将音频驱动的唇部运动与关键点驱动的上半脸动态分离，提升唇同步与表情控制精度。<br>
◆ 通过全局风格上下文保持机制，模型能在细粒度控制下维持完整面部表现的一致性和连贯性。<br>
◆ 实验表明，KM-Speaker在数据受限场景下仍优于现有方法，尤其在唇同步、风格遵循和对话本地化的时序表情匹配方面表现突出。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.22856">G-MASt3R-SfM: Graph-based View Pruning and Multi-stage Optimization for Robust SfM</a><p>G-MASt3R-SfM是针对多视图三维重建中运动恢复结构（SfM）任务提出的新型鲁棒性增强方法。该工作指出了现有MASt3R-SfM的关键缺陷：MASt3R匹配在非重叠图像对之间容易产生错误对应关系，直接用于优化会显著降低位姿估计精度。为此，论文提出了两个核心创新模块。<br>
◆ 图视角剪枝（GVP）模块：基于匹配置信度构建场景图，通过几何一致性对外视（outlier view）进行剪枝，有效过滤不可靠的图像对。<br>
◆ 多阶段优化（MSO）模块：采用由局部一致性逐步扩展到全局一致性的渐进式策略，对相机参数进行分层细化优化。<br>
在ETH3D数据集上的实验表明，该方法在相机位姿估计和三维重建两项任务上均达到了当前最优精度，能够有效抑制异常匹配带来的噪声干扰。整体而言，该工作通过图结构剪枝与多阶段优化的结合，显著提升了基于深度匹配的SfM管线在复杂场景下的鲁棒性。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20199">Evaluation of Image Matching for Art Skills Assessment</a><p>◆本文提出一种基于图像匹配的绘画技能评估方法，通过比较手绘作品与原始模板的相似度来量化绘画水平。<br>
◆研究将计算机视觉用于替代传统人工评估，降低了评估过程的复杂性和主观性。<br>
◆论文实现并对比了SIFT特征匹配与孪生网络两类图像相似度方法。<br>
◆实验结果表明，利用图像相似度评估艺术技能是可行的，能够反映绘画与模板之间的差异。<br>
◆关键发现是SIFT关键点匹配在该任务中表现更有效，更适合用于检测和衡量绘画技能。</p></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2606.12671">SalArt-VQA: Diagnosing Whether VLMs Understand Salient Artifacts in Generated Images</a><p>这篇论文针对视觉语言模型(VLMs)在AI生成图像伪影检测中的细粒度理解能力进行了诊断性研究。作者指出,尽管VLMs在图像级伪影检测上表现良好,但其判断可能依赖错误的视觉线索或区域,导致正确结论背后隐藏着推理失败。为此,论文构建了SalArt-VQA基准,包含950张图像和3681道人工标注的多项选择题,覆盖伪影图像、真实参考图像和配对生成参考图像,从存在性检测、语义定位、空间定位和证据支撑的缺陷识别四个维度系统评估模型。对20个VLMs的测试揭示,最强模型虽达到99.37%的检测召回率,但仅在53.26%的图像上同时答对四类问题,且模型存在敏感性与校准之间的权衡。<br>
◆ 提出首个面向AI生成图像显著伪影细粒度理解的诊断性基准SalArt-VQA,填补了仅依赖图像级检测准确率所掩盖的评估盲区。<br>
◆ 设计四类对齐问题(存在性检测、语义定位、空间定位、证据支撑的缺陷识别),系统检验VLMs的伪影判断是否建立在局部视觉证据之上。<br>
◆ 引入伪影图像、真实参考图像和配对生成参考图像三类对照划分,可定量评估模型在无伪影场景下的校准能力与拒答行为。<br>
◆ 揭示了VLMs普遍存在的敏感性-校准权衡现象:敏感模型易做出无依据的伪影声明,保守模型则通过漏检来规避误报。<br>
◆ 实验证明高检测准确率并不等同于具备扎实的伪影理解能力,为后续模型改进指明方向。</p></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03406">SAMatcher: Co-Visibility Modeling with Segment Anything for Robust Feature Matching</a><p>SAMatcher提出了一种将特征匹配问题重新建模为共可见性建模的框架,旨在解决传统方法在像素或图像块层面缺乏对跨视图共可见区域显式建模的不足。该方法利用Segment Anything Model作为骨干网络,首先预测跨视图共可见区域的掩码和边界框作为结构化先验,在此基础上进行对应关系估计。<br>
◆ 首次将特征匹配重新定义为共可见性建模任务,通过预测共可见掩码和边界框提供结构化先验。<br>
◆ 在SAM基础上设计对称跨视图交互机制,实现双向特征交换与跨视图语义对齐。<br>
◆ 提出统一的监督方案,联合优化掩码预测、边界框回归以及掩码-框一致性约束。<br>
◆ 在大视角和大尺度变化等挑战性场景下显著优于现有匹配流水线。<br>
◆ 证明原本面向单图分割的基础模型可有效扩展到多视图对应推理,为图像匹配的结构化表示学习提供了新视角。</p></td></tr>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00709">BEVIO: Efficient Bird&#x27;s-Eye-View based Sparse-Update Visual-Inertial Odometry for Lunar Day-Night Navigation</a><p>本文针对月球漫游车计算资源受限及昼夜自带光源下特征关联困难的挑战，提出了基于鸟瞰图的稀疏更新视觉惯性里程计BEVIO。<br>
◆提出基于鸟瞰图的图像匹配方案，有效增强了对更大帧间运动的鲁棒性。<br>
◆在显著视觉外观变化下实现了更可靠的特征匹配，克服了夜间自带光源照明的干扰。<br>
◆支持在极稀疏视觉更新率下进行可靠的里程计估计，大幅降低了对计算资源和功耗的依赖。<br>
通过高保真月球仿真和半比例漫游车在真实环境中的长期昼夜部署实验，验证了该方法在低至0.25赫兹更新频率下仍能实现可靠的昼夜导航。</p></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2604.20650">MAPRPose: Mask-Aware Proposal and Amodal Refinement for Multi-Object 6D Pose Estimation</a><p>本文针对杂乱场景中严重遮挡和噪声导致的6D姿态估计难题，提出了MAPRPose两阶段框架。<br>
◆在姿态提案阶段，将2D对应关系提升至3D空间建立可靠关键点匹配，基于对应级评分生成几何一致的姿态假设选出Top-K候选。<br>
◆在细化阶段引入AMPR模块，通过重建完整物体几何与动态调整ROI，有效缓解重度遮挡下的定位误差和空间错位。<br>
◆设计GPU加速的RGB-XYZ重投影机制，在张量化渲染比较管线中实现单次前向传播同步细化所有姿态假设。<br>
该方法在BOP基准上取得76.5%的最优平均召回率，精度超越FoundationPose 3.1%，且多目标推理速度提升43倍。</p></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.24111">MASt3R-Nav: WayPixel Navigation in Relative 3D Maps</a><p>该论文提出了一种用于视觉导航的新型地图表示方法MASt3R-Nav，核心思想是在像素相对连通性的基础上构建地图，既保留了几何精度，又无需全局几何一致性。地图由图像序列通过像素对应关系在相对3D坐标系中构建，并将其转化为像素级图结构用于全局路径规划。<br>
◆ 提出像素相对连通性的新型地图表示，融合了几何精度与拓扑灵活性，摆脱了全局一致性约束<br>
◆ 构建WayPixel Costmap代价地图，通过对图像内像素连通性的近似与稀疏化实现高效全局规划<br>
◆ 设计基于该密集代价地图条件化的控制器，预测轨迹推演，实验证明优于图像级和物体级条件变量<br>
◆ 在四类仿真导航任务及真实场景中验证，展示了高度通用的导航能力...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.10204">3DReflecNet: A Large-Scale Dataset for 3D Reconstruction of Reflective, Transparent, and Low-Texture Objects</a><p>3DReflecNet是一个针对反射、透明和低纹理物体三维重建的大规模混合数据集，总数据量超过22 TB，旨在解决现有数据集主要关注漫反射物体而无法评估真实复杂材质性能的局限。该数据集包含超过12万条基于物理渲染生成的合成实例（涵盖12,000多个形状）以及超过1,000个使用消费级设备采集的真实物体，合计超过700万帧多视角图像，涵盖多样材质、复杂光照和丰富几何形态。<br>
◆ 提出首个大规模面向反射、透明和低纹理物体的3D重建数据集，系统弥补了现有基准在非漫反射材质评估上的空白。<br>
◆ 形状来源兼具真实物体与基于扩散模型从LLM合成2D图像生成的虚拟物体，显著扩展了几何多样性。<br>
◆ 设计了涵盖图像匹配、运动恢复结构、新视角合成、反射去除和重光照五大核心任务的统一评测基准。<br>
◆ 通过大量实验证明当前最先进方法在上述任务中精度显著下降，揭示了3D视觉模型在复杂材质下的鲁棒性不足。</p></td></tr>
<tr><td>2026.05.06</td><td><a href="https://arxiv.org/pdf/2605.05411">Creative Robot Tool Use by Counterfactual Reasoning</a><p>◆ We propose a causal reasoning framework for creative robot tool use where a suitable tool for a task is correctly identified for use beyond its primary objectives.<br>
◆ The proposed framework first discovers the causal relationships between the tool and the task by conducting simulated experiments in a dynamics model.<br>
◆ We decouple the causal discovery problem into two complementary components: VLM-based feature suggestion and counterfactual tool generation via targeted geometric and physical feature perturbations.</p></td></tr>
<tr><td>2026.05.02</td><td><a href="https://arxiv.org/pdf/2605.01296">SIFT-VTON: Geometric Correspondence Supervision on Cross-Attention for Virtual Try-On</a> · <a href="https://github.com/takesukeDS/SIFT-VTON">代码</a><p>◆ Diffusion-based virtual try-on methods achieve photorealistic synthesis through cross-attention mechanisms that transfer garment features to target body regions.<br>
◆ However, these approaches rely on implicit learning of spatial correspondences, struggling to preserve fine details such as text and illustrations.<br>
◆ We propose a novel approach, which we call SIFT-VTON, that utilizes SIFT keypoint matching to provide explicit geometric guidance for diffusion-based virtual try-on.</p></td></tr>
<tr><td>2026.05.01</td><td><a href="https://arxiv.org/pdf/2605.00703">TrueEBSD in MTEX: automatic image matching for correlative microscopy applications</a><p>TrueEBSD是一款开源的MATLAB程序，用于实现EBSD图与其他图像之间的自动空间对齐与畸变校正。本文将TrueEBSD重新实现为成熟的EBSD分析工具箱MTEX的附加模块，实现了两种工具的无缝集成。该方法使EBSD取向图能够与SEM等其他成像模式的数据进行关联分析，并借助MTEX的强大功能进行后续处理。论文通过两个应用案例验证了其价值：一是在WC-Co复合材料中实现Co相分数和WC连续性的定量测量，二是在铜多晶体中评估不同晶界对孔洞形成的相对敏感性。结果表明，EBSD与SEM数据的融合分析能够获得单独处理任何一方数据都无法实现的定量晶体学结果。<br>
创新点：<br>
◆ 将TrueEBSD重新封装为MTEX附加组件，提供自动图像匹配与空间畸变校正功能<br>
◆ 构建EBSD与多模态成像数据的关联分析框架，显著拓展了定量晶体学测量能力<br>
◆ 在WC-Co复合材料中精确测定Co相含量与WC连续性<br>
◆ 在铜多晶体中定量评估不同晶界对孔洞形成的相对敏感性...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.05.01</td><td><a href="https://arxiv.org/pdf/2604.10217">Are Pretrained Image Matchers Good Enough for SAR-Optical Satellite Registration?</a><p>◆ Cross-modal optical-SAR (Synthetic Aperture Radar) registration is a bottleneck for disaster-response via remote sensing, yet modern image matchers are developed and benchmarked almost exclusively on natural-image domains.<br>
◆ We evaluate twenty-four pretrained matcher families--in a zero-shot setting with no fine-tuning or domain adaptation on satellite or SAR data--on SpaceNet9 and two additional cross-modal benchmarks under a deterministic protocol with tiled large-image inference, robust geometric filtering, and tie-point-grounded metrics.<br>
◆ Our results reveal asymmetric transfer--matchers with explicit cross-modal training do not uniformly outperform those without it.</p></td></tr>
</tbody>
</table>

</details>

[2026-12](#m-2026-12) · [2026-11](#m-2026-11) · [2026-10](#m-2026-10) · [2026-09](#m-2026-09) · [2026-08](#m-2026-08) · [2026-07](#m-2026-07) · [2026-06](#m-2026-06) · [2026-05](#m-2026-05)

<h2 id="m-2026-12">2026-12 · 10 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 10 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14912">Match Ambiguity as a Pre-Render Warning of Panorama Stitching Failure on Retail Shelves</a><p>论文针对零售货架重复商品和细粒度细节导致全景拼接出现无缝但错位、且无参考难检测的问题，提出以渲染前信号预警拼接失败。<br>
◆构建五项置信启发式并逐一评估，发现固定组合对失败检测贡献有限。<br>
◆提出匹配歧义信号，度量每幅图是否只有一个明显最佳邻居还是有两个相近好邻居，其单独AUC达0.829。<br>
在RemRetail100 v2域偏移下拼接失败率达53-76%，并用207个序列的盲人判断验证上述信号。<br>
◆用开发集训练简单逻辑回归失败检测器，在留出测试集一次评估取得AUC 0.855，显示可泛化预警能力。<br>
◆与三种现有失败检查对比，揭示依赖匹配强度的检查会把错误全景判得更可信，而学习图像对分类器性能接近但需像素和GPU。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14485">A Spatially Composable Visual Magnitude Direction Enables Causal Control of Quantity Decisions in Vision-Language Models</a><p>◆论文识别出视觉语言模型早期多模态层中的一维视觉数量纤维VMF，它组织带符号的区域数量差异，构成可复用的近似数量坐标。<br>
◆VMF由500个合成点阵估计，无需重拟合即可迁移到渲染图像、自然图像和新空间比较，显示其跨场景可组合性。<br>
◆在计数与紧凑性最强冲突下，VMF有98.7%跟随真实计数，而直接回答仅51.3%，推理提示也只恢复到68.8%，揭示内部数量表征与输出决策的分离。<br>
◆空间平衡的激活添加能因果控制模型判断哪个区域数量更多，自然图像目标成功率达92.3%，随机或正交方向接近随机。<br>
◆移除VMF使CountBench-Hard准确率下降16.8点且基本保留非数量行为，效果跨模型复现，并提供无需训练的数量决策因果控制接口。</p></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.13496">Sample&amp;Fuse: Enhancing Feed-Forward 3D Gaussian Splatting Renders with Per-Ray Depth Distributions</a><p>本文提出Sample&amp;Fuse，一种单次前馈的渲染增强器，用于提升前馈3D高斯泼溅的新视角渲染细节。其核心洞察是：即使重建不准确，每条目标射线上的高斯合成权重仍定义了候选深度的分布，比单一深度包含更多信息。<br>
◆利用该逐射线深度分布，在多个深度处采样输入视图，而非依赖图像匹配或单一深度定位。<br>
◆针对每个目标像素学习如何融合采样颜色与原始渲染，从而避免生成先验可能带来的幻觉。<br>
在相同渲染上，该方法取得所评估增强器中最高的PSNR。单个网络在一种前馈模型渲染上训练后，无需重训即可改进未见骨干，在六输入视图下平均降低LPIPS 38%，并零样本迁移到新数据集和4K渲染。</p></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12536">CLORB: Augmenting ORB with Self-Generated Global Context</a><p>本文提出CLORB，通过自生成全局上下文增强ORB描述子以提升关键点匹配。方法先用初始ORB匹配连接关键点生成虚拟线对应，再计算CLAD二值描述子并与ORB拼接成增强描述子，从而同时捕获局部与全局信息。实验在HPatches和TUM RGB-D上显示，CLORB能在少量迭代内提升匹配性能并保持实时效率。<br>
◆ 创新性地从初始匹配自生成线对应，无需外部全局信息即可构造上下文。<br>
◆ 设计CLAD二值描述子并与ORB拼接，实现局部与全局信息的融合表达。<br>
◆ 采用增强描述子迭代更新关键点对应，渐进提升匹配且兼顾计算效率。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.05684">Punctum: Selective Token Extraction and Evidence Adaptation for AI-Generated Video Detection</a><p>Punctum针对AI生成视频检测中稠密读出处理全token网格会混入冗余场景内容、抬高下游成本并稀释判别证据的问题，提出可接入多种预训练图像/视频骨干的选择性token提取与证据适配框架。<br>
◆设计时空token选择模块，利用相邻时间片局部特征匹配后的大残差定位并优先选取信息量高的token，以缓解空间位移影响。<br>
◆设计上下文引导证据适应模块，精炼被选特征并借助全局视频上下文指导其跨编码层融合，从而强化时序线索。<br>
◆在融合特征空间中用标注源视频学习视频表示并引入真实参考评分，将相对真实训练表示的局部偏差视为生成证据。<br>
实验表明Punctum仅用1.4%的token进行下游读出，即可超过全token读出和同预算均匀采样，并在多种预训练视觉编码器上稳定提升检测性能。</p></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2611.19884">Mock Observations: Morphological Analysis of Galactic Bars in IllustrisTNG Simulations</a><p>论文利用IllustrisTNG的TNG100/TNG50生成匹配SDSS观测条件的合成r波段图像，并以统一的源分割、形态分类和等相椭圆拟合流程比较z~0.1星系棒的统计与性质。结果显示SDSS、TNG100、TNG50全局棒分数约为26.68%、24.96%、13.42%，TNG100在约10^10至10^11.2太阳质量与SDSS较一致但更高质量偏高，TNG50多数质量段偏低。<br>
◆构建了从模拟图像、观测条件匹配到统一形态测量的可比框架，系统比较模拟与SDSS的星系棒。<br>
◆揭示棒分数差异与核球集中度和盘尺度相关：TNG100高n核球偏少且大质量盘更延展，TNG50高n核球偏多。<br>
◆量化了棒长定义的系统偏差，发现外椭圆率下降估计R0.85max系统大于椭圆率峰值估计。<br>
◆强调观测条件、样本选择和棒识别方法对棒分数与棒长推断的影响，并指出SDSS分辨率可能低估棒分数。</p></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03910">MicroGlue: Local Feature Matching and Translation Estimation for Stitching Materials Micrographs</a><p>针对材料显微图像拼接中通用匹配器不适配、重复或弱纹理及光度差异易导致误匹配的问题，论文提出MicroGlue框架，用于相邻图块局部特征匹配与相对平移估计，以支撑大视野拼接和后续三维重建与定量表征。<br>
◆ 将SuperPoint特征提取、经监督微调的LightGlue匹配器与位移分箱估计相结合，专门面向以平移为主的材料显微图块配准。<br>
◆ 构建由普通COCO图像和材料显微图像生成的平移图像对，并用dark增强引入光度退化、用micro增强模拟显微成像暗角，提升训练数据对真实退化的适应性。<br>
◆ 采用候选位移分箱而非直接回归来估计相邻图块间相对平移，增强平移配准的稳健性。<br>
在600对独立采集的真实材料显微图块测试集上，MicroGlue较原始SuperPoint+LightGlue基线将SR@8和SR@13分别提升31.17和31.33个百分点。<br>
结果表明该方法在材料显微图像平移配准上优于基线，为宽场显微拼接及后续分析提供了可行方案。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01372">Accurate and robust 3D reconstruction of wind turbine blade leading edges from high-resolution images</a><p>本文面向风电叶片前缘侵蚀监测，提出一种基于高分辨率图像的三维重建方法，以应对无纹理表面、背景运动和图像重叠有限等导致现有方法失效的挑战。该方法将单目深度估计与稠密图像匹配融入稀疏重建框架，显著提升了前缘三维重建的精度与鲁棒性。实验表明，其重投影误差较商业和开源稀疏三维重建软件至少降低38%。<br>
◆ 提出融合单目深度估计与稠密图像匹配的稀疏重建框架，提升无纹理、低重叠条件下的重建鲁棒性。<br>
◆ 实现优于商业和开源稀疏重建软件的精度，重投影误差至少降低38%。<br>
◆ 提出面向高斯泼溅的损失项，实现无缺失块的稠密重建并保留精细表面细节。<br>
总体而言，该工作为风电叶片前缘侵蚀监测提供了更准确、稳健且细节完整的三维重建手段。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01161">Booster++: Structured Context Learning for Local Descriptor Enhancement</a><p>针对局部描述子在大视角与光照变化、重复纹理下区分性下降，且现有描述子增强方法上下文聚合过于简化的问题，论文提出轻量级增强器Booster++。<br>
◆ 将局部特征组织为紧凑且图像自适应的上下文原语，并显式建模原语间交互，从而为描述子提供更丰富的结构化上下文。<br>
◆ 利用特征到原语的关联，为每个描述子选择性检索最相关上下文，在不改变下游匹配流程的前提下提升描述子区分性。<br>
◆ 在多种局部描述子上实现一致性能提升，并支持资源受限设备上的实时增强，精度和计算效率优于现有描述子增强方法。<br>
实验表明Booster++可作为一种轻量插件增强现有局部描述子，兼顾鲁棒性、实时性与集成便利性。</p></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01001">UniMedMICS: Generalizing Training-free Universal Multimodal In-Context 3D Medical Image Segmentation</a> · <a href="https://github.com/ucsdbiag/UniMedMICS">代码</a><p>UniMedMICS提出一个无需训练的通用多模态三维医学图像上下文分割框架，核心是将上下文先验生成与最终掩码预测解耦。<br>
◆ 它先聚合互补上下文线索，再将其转化为稠密提示，交给现成交互式分割模型，而非直接迁移支持-查询对应关系。<br>
◆ 它融合测试时优化配准的结构先验、局部特征匹配的域不变语义对应，以及视觉语言与空间上下文模型的解剖感知全局先验。<br>
◆ 它引入轻量质量控制机制，在融合前对不可靠上下文分支打分并过滤，以提升严重分布偏移下的鲁棒性。<br>
◆ 它将融合上下文转为多轴正负涂鸦和边界框提示，用nnInteractive完成全分辨率三维推理。<br>
在CT、MRI及腹部、心脏、盆腔等七个数据集上，该方法在域内、跨域和跨模态（含CT-MRI）分割中达到最先进性能，提供了可扩展的标注高效方案。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14912">Match Ambiguity as a Pre-Render Warning of Panorama Stitching Failure on Retail Shelves</a><details><summary>摘要</summary>论文针对零售货架重复商品和细粒度细节导致全景拼接出现无缝但错位、且无参考难检测的问题，提出以渲染前信号预警拼接失败。<br>
◆构建五项置信启发式并逐一评估，发现固定组合对失败检测贡献有限。<br>
◆提出匹配歧义信号，度量每幅图是否只有一个明显最佳邻居还是有两个相近好邻居，其单独AUC达0.829。<br>
在RemRetail100 v2域偏移下拼接失败率达53-76%，并用207个序列的盲人判断验证上述信号。<br>
◆用开发集训练简单逻辑回归失败检测器，在留出测试集一次评估取得AUC 0.855，显示可泛化预警能力。<br>
◆与三种现有失败检查对比，揭示依赖匹配强度的检查会把错误全景判得更可信，而学习图像对分类器性能接近但需像素和GPU。</details></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.14485">A Spatially Composable Visual Magnitude Direction Enables Causal Control of Quantity Decisions in Vision-Language Models</a><details><summary>摘要</summary>◆论文识别出视觉语言模型早期多模态层中的一维视觉数量纤维VMF，它组织带符号的区域数量差异，构成可复用的近似数量坐标。<br>
◆VMF由500个合成点阵估计，无需重拟合即可迁移到渲染图像、自然图像和新空间比较，显示其跨场景可组合性。<br>
◆在计数与紧凑性最强冲突下，VMF有98.7%跟随真实计数，而直接回答仅51.3%，推理提示也只恢复到68.8%，揭示内部数量表征与输出决策的分离。<br>
◆空间平衡的激活添加能因果控制模型判断哪个区域数量更多，自然图像目标成功率达92.3%，随机或正交方向接近随机。<br>
◆移除VMF使CountBench-Hard准确率下降16.8点且基本保留非数量行为，效果跨模型复现，并提供无需训练的数量决策因果控制接口。</details></td></tr>
<tr><td>2026.12.09</td><td><a href="https://arxiv.org/pdf/2612.13496">Sample&amp;Fuse: Enhancing Feed-Forward 3D Gaussian Splatting Renders with Per-Ray Depth Distributions</a><details><summary>摘要</summary>本文提出Sample&amp;Fuse，一种单次前馈的渲染增强器，用于提升前馈3D高斯泼溅的新视角渲染细节。其核心洞察是：即使重建不准确，每条目标射线上的高斯合成权重仍定义了候选深度的分布，比单一深度包含更多信息。<br>
◆利用该逐射线深度分布，在多个深度处采样输入视图，而非依赖图像匹配或单一深度定位。<br>
◆针对每个目标像素学习如何融合采样颜色与原始渲染，从而避免生成先验可能带来的幻觉。<br>
在相同渲染上，该方法取得所评估增强器中最高的PSNR。单个网络在一种前馈模型渲染上训练后，无需重训即可改进未见骨干，在六输入视图下平均降低LPIPS 38%，并零样本迁移到新数据集和4K渲染。</details></td></tr>
<tr><td>2026.12.08</td><td><a href="https://arxiv.org/pdf/2612.12536">CLORB: Augmenting ORB with Self-Generated Global Context</a><details><summary>摘要</summary>本文提出CLORB，通过自生成全局上下文增强ORB描述子以提升关键点匹配。方法先用初始ORB匹配连接关键点生成虚拟线对应，再计算CLAD二值描述子并与ORB拼接成增强描述子，从而同时捕获局部与全局信息。实验在HPatches和TUM RGB-D上显示，CLORB能在少量迭代内提升匹配性能并保持实时效率。<br>
◆ 创新性地从初始匹配自生成线对应，无需外部全局信息即可构造上下文。<br>
◆ 设计CLAD二值描述子并与ORB拼接，实现局部与全局信息的融合表达。<br>
◆ 采用增强描述子迭代更新关键点对应，渐进提升匹配且兼顾计算效率。</details></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2612.05684">Punctum: Selective Token Extraction and Evidence Adaptation for AI-Generated Video Detection</a><details><summary>摘要</summary>Punctum针对AI生成视频检测中稠密读出处理全token网格会混入冗余场景内容、抬高下游成本并稀释判别证据的问题，提出可接入多种预训练图像/视频骨干的选择性token提取与证据适配框架。<br>
◆设计时空token选择模块，利用相邻时间片局部特征匹配后的大残差定位并优先选取信息量高的token，以缓解空间位移影响。<br>
◆设计上下文引导证据适应模块，精炼被选特征并借助全局视频上下文指导其跨编码层融合，从而强化时序线索。<br>
◆在融合特征空间中用标注源视频学习视频表示并引入真实参考评分，将相对真实训练表示的局部偏差视为生成证据。<br>
实验表明Punctum仅用1.4%的token进行下游读出，即可超过全token读出和同预算均匀采样，并在多种预训练视觉编码器上稳定提升检测性能。</details></td></tr>
<tr><td>2026.12.07</td><td><a href="https://arxiv.org/pdf/2611.19884">Mock Observations: Morphological Analysis of Galactic Bars in IllustrisTNG Simulations</a><details><summary>摘要</summary>论文利用IllustrisTNG的TNG100/TNG50生成匹配SDSS观测条件的合成r波段图像，并以统一的源分割、形态分类和等相椭圆拟合流程比较z~0.1星系棒的统计与性质。结果显示SDSS、TNG100、TNG50全局棒分数约为26.68%、24.96%、13.42%，TNG100在约10^10至10^11.2太阳质量与SDSS较一致但更高质量偏高，TNG50多数质量段偏低。<br>
◆构建了从模拟图像、观测条件匹配到统一形态测量的可比框架，系统比较模拟与SDSS的星系棒。<br>
◆揭示棒分数差异与核球集中度和盘尺度相关：TNG100高n核球偏少且大质量盘更延展，TNG50高n核球偏多。<br>
◆量化了棒长定义的系统偏差，发现外椭圆率下降估计R0.85max系统大于椭圆率峰值估计。<br>
◆强调观测条件、样本选择和棒识别方法对棒分数与棒长推断的影响，并指出SDSS分辨率可能低估棒分数。</details></td></tr>
<tr><td>2026.12.02</td><td><a href="https://arxiv.org/pdf/2612.03910">MicroGlue: Local Feature Matching and Translation Estimation for Stitching Materials Micrographs</a><details><summary>摘要</summary>针对材料显微图像拼接中通用匹配器不适配、重复或弱纹理及光度差异易导致误匹配的问题，论文提出MicroGlue框架，用于相邻图块局部特征匹配与相对平移估计，以支撑大视野拼接和后续三维重建与定量表征。<br>
◆ 将SuperPoint特征提取、经监督微调的LightGlue匹配器与位移分箱估计相结合，专门面向以平移为主的材料显微图块配准。<br>
◆ 构建由普通COCO图像和材料显微图像生成的平移图像对，并用dark增强引入光度退化、用micro增强模拟显微成像暗角，提升训练数据对真实退化的适应性。<br>
◆ 采用候选位移分箱而非直接回归来估计相邻图块间相对平移，增强平移配准的稳健性。<br>
在600对独立采集的真实材料显微图块测试集上，MicroGlue较原始SuperPoint+LightGlue基线将SR@8和SR@13分别提升31.17和31.33个百分点。<br>
结果表明该方法在材料显微图像平移配准上优于基线，为宽场显微拼接及后续分析提供了可行方案。</details></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01372">Accurate and robust 3D reconstruction of wind turbine blade leading edges from high-resolution images</a><details><summary>摘要</summary>本文面向风电叶片前缘侵蚀监测，提出一种基于高分辨率图像的三维重建方法，以应对无纹理表面、背景运动和图像重叠有限等导致现有方法失效的挑战。该方法将单目深度估计与稠密图像匹配融入稀疏重建框架，显著提升了前缘三维重建的精度与鲁棒性。实验表明，其重投影误差较商业和开源稀疏三维重建软件至少降低38%。<br>
◆ 提出融合单目深度估计与稠密图像匹配的稀疏重建框架，提升无纹理、低重叠条件下的重建鲁棒性。<br>
◆ 实现优于商业和开源稀疏重建软件的精度，重投影误差至少降低38%。<br>
◆ 提出面向高斯泼溅的损失项，实现无缺失块的稠密重建并保留精细表面细节。<br>
总体而言，该工作为风电叶片前缘侵蚀监测提供了更准确、稳健且细节完整的三维重建手段。</details></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01161">Booster++: Structured Context Learning for Local Descriptor Enhancement</a><details><summary>摘要</summary>针对局部描述子在大视角与光照变化、重复纹理下区分性下降，且现有描述子增强方法上下文聚合过于简化的问题，论文提出轻量级增强器Booster++。<br>
◆ 将局部特征组织为紧凑且图像自适应的上下文原语，并显式建模原语间交互，从而为描述子提供更丰富的结构化上下文。<br>
◆ 利用特征到原语的关联，为每个描述子选择性检索最相关上下文，在不改变下游匹配流程的前提下提升描述子区分性。<br>
◆ 在多种局部描述子上实现一致性能提升，并支持资源受限设备上的实时增强，精度和计算效率优于现有描述子增强方法。<br>
实验表明Booster++可作为一种轻量插件增强现有局部描述子，兼顾鲁棒性、实时性与集成便利性。</details></td></tr>
<tr><td>2026.12.01</td><td><a href="https://arxiv.org/pdf/2612.01001">UniMedMICS: Generalizing Training-free Universal Multimodal In-Context 3D Medical Image Segmentation</a> · <a href="https://github.com/ucsdbiag/UniMedMICS">代码</a><details><summary>摘要</summary>UniMedMICS提出一个无需训练的通用多模态三维医学图像上下文分割框架，核心是将上下文先验生成与最终掩码预测解耦。<br>
◆ 它先聚合互补上下文线索，再将其转化为稠密提示，交给现成交互式分割模型，而非直接迁移支持-查询对应关系。<br>
◆ 它融合测试时优化配准的结构先验、局部特征匹配的域不变语义对应，以及视觉语言与空间上下文模型的解剖感知全局先验。<br>
◆ 它引入轻量质量控制机制，在融合前对不可靠上下文分支打分并过滤，以提升严重分布偏移下的鲁棒性。<br>
◆ 它将融合上下文转为多轴正负涂鸦和边界框提示，用nnInteractive完成全分辨率三维推理。<br>
在CT、MRI及腹部、心脏、盆腔等七个数据集上，该方法在域内、跨域和跨模态（含CT-MRI）分割中达到最先进性能，提供了可扩展的标注高效方案。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-11">2026-11 · 14 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 14 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.39121">Keystone: Proper Refinement Matters More Than Accurate SfM Initialization</a> · <a href="https://keystone-refine.github.io/">代码</a><p>论文提出Keystone，从任意方法获得的初始相机位姿出发，利用局部特征匹配进行多轮三角化和光束法平差迭代精化，核心观点是“正确精化比准确SfM初始化更重要”。<br>
◆ 以通用的“初始位姿加多轮三角化与BA精化”替代日益复杂的经典SfM与前馈网络混合管线。<br>
◆ 对大场景采用两个交错重叠分块预测，并通过共享图像估计的相似变换平均统一坐标系后整体精化。<br>
◆ 同一简单框架可显著提升前馈、经典和混合初始化，并使三者精度趋于接近。<br>
◆ 即使从前馈网络含噪位姿出发，Keystone在镜头畸变和长视频等挑战场景中也超过经典SfM及更复杂的混合管线。<br>
因此，Keystone以简单且强性能成为精确3D重建和实用SfM系统的重要基线。</p></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.10241">OfficeTwin: Realizing 3D Reconstruction of Redundant Scenes through Partial Viewpoint Perception</a><p>OfficeTwin提出一种面向机器人原生采集的部分视角感知框架，可将不完整单目观测转化为可用于仿真的数字孪生。<br>
◆它先施加度量与结构约束，为重建提供稳定的物理尺度与场景结构先验。<br>
◆它利用办公室重复隔间的结构冗余，将重复实例配准到共享规范帧，并通过互补观测恢复单视角中被遮挡的几何，避免生成式幻觉。<br>
◆它面向仿真就绪资产，输出每个隔间独立、水密且具有度量尺度的实体模型。<br>
在真实办公室扫描中，该方法成功恢复每个隔间，优于前馈重建和生成式基线。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36688">BRIEF Parameter Analysis and the Colour Extension for Texture Classification</a><p>本文系统分析并将BRIEF适配于纹理分类，指出BRIEF可视为局部二值模式（LBP）的泛化形式，并据此研究其在纹理分类中的行为。<br>
◆ 发现固定图像块尺寸下，当强度测试过载时BRIEF能取得更好的分类结果。<br>
◆ 提出颜色扩展描述子C-BRIEF，可同时捕获纹理与颜色信息，且直方图长度短于其他描述子。<br>
◆ 在RoTeB上与FV-CNN结果相当，并在CUReT、KTH-TIPS2-b和Outex_TC12数据集上取得最佳分类分数。<br>
◆ C-BRIEF兼具快速、轻量特点，适合纹理分类应用。<br>
总体而言，论文为BRIEF用于纹理分类提供了参数分析依据和颜色扩展新方法。</p></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36112">HotSpotter to HardSpotter: Animal Re-Identification from Local Matches Above Chance</a><p>HardSpotter提出一种无需个体标签、且内在可解释的局部特征动物重识别方法，在精度上缩小了与传统监督端到端模型的差距。<br>
◆ 使用通用HesAffNet特征与HardNet8描述子，避免依赖大量已标注个体数据。<br>
◆ 通过为每个物种构建描述子库并拟合可逆归一化流，将描述子映射到近似正态分布，从而计算匹配的偶然水平以区分真实匹配与巧合。<br>
◆ 引入DINOv3局部token校验匹配特征是否来自同一身体部位，提升匹配可靠性。<br>
◆ 图像对聚合分数为所有被接受匹配的简单求和，保持方法可解释且易于可视化。<br>
在WildlifeDatasets的29个动物重识别数据集上，HardSpotter无需个体标签即取得显著更高的平均Top-1准确率，超过所有测试的监督与无监督方法，仅比监督方法WildFusion低不到1%。</p></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2610.39857">Automated open-set multi-view seahorse re-identification from underwater photograph sequences</a><p>论文提出面向水下照片序列的自动化开放集多视角海马重识别方法，并在35914张照片、474只野生海马的数据集上训练与评估。<br>
◆ 构建大规模野生海马照片序列数据集，并统一处理物种分类、性别判定和开放集重识别任务。<br>
◆ 将一次观察中的多张照片聚合起来，显著提升物种、性别和重识别性能。<br>
◆ 物种与性别分类采用DINOv3嵌入的线性探针逐图分类，再对观察内照片的logits取平均。<br>
◆ 重识别先用微调MiewID描述子检索候选，并用学习到的相关性分数对照片加权，再以ALIKED与LightGlue局部匹配和RANSAC几何校验重排候选。<br>
◆ 用逻辑模型估计个体是否已在图库，并通过最大后验规则在最佳匹配身份与新个体之间决策。<br>
观察级物种和性别平衡准确率分别达0.97和0.90；开放集重识别归一化准确率在图库含全部历史观察时为0.90，仅含一次观察时为0.83。</p></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32017">Learning Agent States for Latent Action Modeling</a> · <a href="https://github.com/Mid-Push/Agent-State-LAM">代码</a><p>本文针对潜在动作模型易将智能体物理状态与背景、持久外观等视觉上下文纠缠的问题，提出Agent-State LAM。<br>
◆联合学习紧凑的智能体状态表示与建模其转移的潜在动作，使状态同时服务于动作推断和前向预测。<br>
◆将稠密视觉特征聚合到共享紧凑空间，以减少无关视觉上下文对潜在动作的干扰。<br>
◆提出空间匹配时序判别SMTD，利用冻结局部视觉特征进行空间灵活匹配，通过强调最强局部匹配区分源帧与邻近帧，使背景和持久外观因跨帧仍可匹配而降低判别性，引导表示捕捉智能体不断变化的物理状态。<br>
在干扰控制任务和六个真实机器人视频数据集上，方法在动作恢复、下游控制与世界模型预测上均取得提升。</p></td></tr>
<tr><td>2026.11.22</td><td><a href="https://arxiv.org/pdf/2611.29477">Separating Action Allocation from Image Matching in Visual Token Routing</a><p>本文提出将视觉token路由中的“动作分配”与“图像匹配”解耦，以判断自适应路由器的高分究竟来自更优的图像—动作匹配，还是来自更频繁使用高分辨率等动作。<br>
◆通过在每个任务内固定动作计数，并将路由器的动作—图像配对与同动作同图像的随机配对比较，论文分离了匹配收益与动作频率收益。<br>
◆在等权ChartQA和TextVQA上发现，Qwen2.5-VL-3B/7B均能从匹配中获益，但相对任务表会因动作频率选择而受损，7B上匹配增益1.71分、动作频率损失3.95分。<br>
◆进一步交换CARES选择的连续分辨率会降低7B质量，说明连续分辨率选择本身并非稳定增益来源。<br>
◆当请求携带任务标签时，任务表比离散路由器高1.92分，并在完整7B请求上平均节省31.76 ms。<br>
总体表明，视觉token路由应优先保证任务级动作分配合理，再优化具体图像匹配。</p></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27490">Which Dwarf Is This? Doppeldwarf-306 and Near-Identical Instance Retrieval</a><p>论文提出Doppeldwarf-306，一个面向视觉相似系列小雕像的近同实例检索基准，包含波兰弗罗茨瓦夫306座青铜矮人雕像的1691张开放许可照片，并记录每张照片的摄影师。<br>
◆ 构建无需训练的强基线：冻结DINOv2特征的最近邻检索在留一查询中首选正确率达93.1%，13个骨干中最佳达94.7%。<br>
◆ 揭示候选库扩大时性能缓降规律：DINOv2的候选数每翻倍，准确率约下降0.8个百分点。<br>
◆ 发现手机向导中仅按附近雕像过滤虽有帮助但不及等量随机子采样，置换检验将惩罚与真实空间布局关联（p=0.005）；将位置作权重时，25米模拟用户使DINOv2从93.4%升至98.7%。<br>
◆ 在隐藏查询摄影师条件下，学习局部特征匹配将DINOv2从81.8%提至85.5%，并提升DINOv3。<br>
◆ 比较最佳两候选可在90%已知接受率下，把未知雕像误接受率从38.3%降至19.6%。</p></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25548">LBW-NPS: A Local Band-Weighted Noise Power Spectrum Loss for Texture-Preserving Low-Dose CT Denoising</a><p>本文提出一种面向低剂量CT去噪的局部频带加权噪声功率谱损失LBW-NPS，在抑制噪声的同时更好地保留参考图像局部纹理。<br>
◆ 以重叠Hann窗局部patch内谱能量比较替代全局池化谱匹配，缓解区域纹理差异被平均忽略的问题。<br>
◆ 每个有效patch对三个频带的加权平方对数能量差进行约束，并与L1重建项联合训练。<br>
◆ 该方法无需组织特异性损失条件，且不改变原有U-Net去噪架构。<br>
◆ 通过patch尺度消融及肺、软组织、骨区域评估，验证局部频带功率匹配的有效性。<br>
实验表明，在220张测试切片上，LBW-NPS使64×64评估窗内相关局部谱差距较池化频带加权NPS降低31.9%，PSNR无统计显著变化，并在未参与损失的平均NPS频率和GLCM指标上降低均匀软组织误差。<br>
因此，其核心贡献是提升区域纹理一致性而不牺牲去噪架构与整体保真度。</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08771">Federated training performs as well as centralized for 3D Latent Diffusion for Diagnosis-Conditioned Brain MRI Synthesis</a><p>本文验证了在数据保留于各站点的情况下，使用联邦学习训练面向诊断条件脑MRI合成的3D条件潜在扩散模型，其性能可与集中式训练相当。研究采用条件保真度、生成多样性和真实性三类指标，分别评估生成MRI的分类表现、MultiScale-SSIM分布匹配和FID真实性。结果表明，联邦训练是开发多站点脑MRI生成模型的可行路线，可缓解数据共享困难以及数据稀缺和不平衡问题。<br>
◆ 在联邦学习框架下训练3D条件潜在扩散模型，实现诊断条件脑MRI合成且无需共享原始数据<br>
◆ 系统比较联邦与集中式训练，并从条件保真度、多样性和真实性三个维度验证两者性能相近<br>
◆ 证明联邦训练可作为多站点脑MRI生成模型的可行路径，为隐私受限场景下的数据增强和多中心研究提供依据...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08352">USB Gym: A Gymnasium Testbed for Closed-Loop Ultrasound View Matching</a><p>论文提出USB Gym，用于闭环超声视图匹配的标准化测试平台，旨在检验将已发表方法组合成完整引导流程后是否足够有效。<br>
◆ 构建基于公开患者CT及标签驱动纹理网络的超声仿真引擎，统一模拟并评估探头移动到目标视图的闭环引导。<br>
◆ 将引导流程拆分为器官分割器、控制器和奖励三个可替换槽位，在同一60个episode、6名留出患者上公平接入20种已发表方法，仅在可检测更优时替换原方法。<br>
◆ 以20个新CT上“组合方法对比原始引导”的较优者作为基准，并用仅仿真可得的位姿oracle设定参考上限。<br>
实验显示探头初始平均距目标16.0 mm，oracle可达1.5 mm；仅SSIM奖励略有可检测优势，最终基准停在13.7 mm，仅为oracle进展的16%。<br>
结论是未调优的已发表方法组合仍无法将探头引导至目标附近，该任务仍待探索，平台可接纳新方法但尚未进行硬件验证。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05084">Sparse Anchors for Visual Multi-Session Registration in Changing Environments</a><p>论文面向环境变化下的视觉多会话配准，提出用稀疏可靠绝对锚点结合会话内相对位姿约束，将新查询会话的完整轨迹配准到已有参考地图。<br>
◆ 构建了“稀疏绝对锚点+会话内相对位姿”的鲁棒轨迹配准框架，可在跨会话可靠对应仅覆盖部分轨迹时仍恢复完整轨迹。<br>
◆ 通过视觉位置识别、局部特征匹配和几何验证生成绝对对齐假设，并用序列一致性剔除不一致假设，保留可靠绝对锚点。<br>
◆ 对锚点采用高斯特征场上的特征度量对齐进行精化，再与相对位姿约束联合进行鲁棒位姿图优化。<br>
在HILTI26建筑工地数据集的15组跨会话实验中，该方法1米内召回94.4%、5米内100.0%，显著优于独立图像定位和直接配准独立SfM几何。<br>
结果表明，稀疏而可靠的绝对锚点能够在剧烈场景变化和部分可匹配条件下实现准确且完整的轨迹配准。</p></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05083">Manifold Embedding of Deep Image Features for Image Matching via Neural Adjoint Maps</a> · <a href="https://github.com/NafieAmrani/NAMI">代码</a><p>本文针对真实图像中同类不同实例间的语义对应问题，指出现有基础模型特征常因正则不足导致最近邻匹配噪声大，尤其密集对应更明显。作者将3D形状匹配中的功能映射引入图像匹配，但需为规则图像网格构造有信息量的非平凡几何。<br>
◆提出基于深度图像特征流形嵌入，并用Galerkin有限元方法推导离散Laplace-Beltrami算子，从而赋予图像网格有意义的流形结构。<br>
◆引入神经伴随映射以表示功能映射中的非线性映射，突破传统线性表示限制。<br>
◆在多个真实图像密集对应基准上实现零样本图像对应新SOTA，并公开代码。<br>
该方法核心贡献是构建了面向图像匹配的流形功能映射框架，将特征流形几何与神经非线性映射结合，提升了对应正则化和密集匹配质量。</p></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.01601">Accurate automated photo-identification of Near Eastern and European fire salamanders</a><p>论文提出一套面向近东火蝾螈、可跨物种迁移的自动照片识别与数据库审计流程，以零样本局部特征匹配解决人工识别慢且易错的问题。<br>
◆ 创新点：采用SuperPoint与LightGlue进行零样本局部特征匹配，无需物种特异性训练即可完成个体重识别。<br>
◆ 创新点：先分离黄色斑点图案，再以高置信关键点匹配数评分，降低多斑点个体累积虚假匹配的混杂，并用两级聚类分配身份。<br>
◆ 创新点：将流程与专家复核结合，可纠正误识别并审计既有数据库，使身份数减少近四分之一。<br>
在留出个体上正确个体排名第一达95.2%、ARI为0.958，未修改迁移至欧洲火蝾螈时两个数据集top-1为95.1%和91.7%，一个数据集重捕识别93.7%（优于五种现有程序的38%–77%，接近人工目检的93.9%）。<br>
这表明该方法无需训练数据、能跨相关物种迁移、可扩展至千个体级数据库，并可在捕获-重捕分析前用于数据库审计。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.39121">Keystone: Proper Refinement Matters More Than Accurate SfM Initialization</a> · <a href="https://keystone-refine.github.io/">代码</a><details><summary>摘要</summary>论文提出Keystone，从任意方法获得的初始相机位姿出发，利用局部特征匹配进行多轮三角化和光束法平差迭代精化，核心观点是“正确精化比准确SfM初始化更重要”。<br>
◆ 以通用的“初始位姿加多轮三角化与BA精化”替代日益复杂的经典SfM与前馈网络混合管线。<br>
◆ 对大场景采用两个交错重叠分块预测，并通过共享图像估计的相似变换平均统一坐标系后整体精化。<br>
◆ 同一简单框架可显著提升前馈、经典和混合初始化，并使三者精度趋于接近。<br>
◆ 即使从前馈网络含噪位姿出发，Keystone在镜头畸变和长视频等挑战场景中也超过经典SfM及更复杂的混合管线。<br>
因此，Keystone以简单且强性能成为精确3D重建和实用SfM系统的重要基线。</details></td></tr>
<tr><td>2026.11.28</td><td><a href="https://arxiv.org/pdf/2611.10241">OfficeTwin: Realizing 3D Reconstruction of Redundant Scenes through Partial Viewpoint Perception</a><details><summary>摘要</summary>OfficeTwin提出一种面向机器人原生采集的部分视角感知框架，可将不完整单目观测转化为可用于仿真的数字孪生。<br>
◆它先施加度量与结构约束，为重建提供稳定的物理尺度与场景结构先验。<br>
◆它利用办公室重复隔间的结构冗余，将重复实例配准到共享规范帧，并通过互补观测恢复单视角中被遮挡的几何，避免生成式幻觉。<br>
◆它面向仿真就绪资产，输出每个隔间独立、水密且具有度量尺度的实体模型。<br>
在真实办公室扫描中，该方法成功恢复每个隔间，优于前馈重建和生成式基线。</details></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36688">BRIEF Parameter Analysis and the Colour Extension for Texture Classification</a><details><summary>摘要</summary>本文系统分析并将BRIEF适配于纹理分类，指出BRIEF可视为局部二值模式（LBP）的泛化形式，并据此研究其在纹理分类中的行为。<br>
◆ 发现固定图像块尺寸下，当强度测试过载时BRIEF能取得更好的分类结果。<br>
◆ 提出颜色扩展描述子C-BRIEF，可同时捕获纹理与颜色信息，且直方图长度短于其他描述子。<br>
◆ 在RoTeB上与FV-CNN结果相当，并在CUReT、KTH-TIPS2-b和Outex_TC12数据集上取得最佳分类分数。<br>
◆ C-BRIEF兼具快速、轻量特点，适合纹理分类应用。<br>
总体而言，论文为BRIEF用于纹理分类提供了参数分析依据和颜色扩展新方法。</details></td></tr>
<tr><td>2026.11.26</td><td><a href="https://arxiv.org/pdf/2611.36112">HotSpotter to HardSpotter: Animal Re-Identification from Local Matches Above Chance</a><details><summary>摘要</summary>HardSpotter提出一种无需个体标签、且内在可解释的局部特征动物重识别方法，在精度上缩小了与传统监督端到端模型的差距。<br>
◆ 使用通用HesAffNet特征与HardNet8描述子，避免依赖大量已标注个体数据。<br>
◆ 通过为每个物种构建描述子库并拟合可逆归一化流，将描述子映射到近似正态分布，从而计算匹配的偶然水平以区分真实匹配与巧合。<br>
◆ 引入DINOv3局部token校验匹配特征是否来自同一身体部位，提升匹配可靠性。<br>
◆ 图像对聚合分数为所有被接受匹配的简单求和，保持方法可解释且易于可视化。<br>
在WildlifeDatasets的29个动物重识别数据集上，HardSpotter无需个体标签即取得显著更高的平均Top-1准确率，超过所有测试的监督与无监督方法，仅比监督方法WildFusion低不到1%。</details></td></tr>
<tr><td>2026.11.25</td><td><a href="https://arxiv.org/pdf/2610.39857">Automated open-set multi-view seahorse re-identification from underwater photograph sequences</a><details><summary>摘要</summary>论文提出面向水下照片序列的自动化开放集多视角海马重识别方法，并在35914张照片、474只野生海马的数据集上训练与评估。<br>
◆ 构建大规模野生海马照片序列数据集，并统一处理物种分类、性别判定和开放集重识别任务。<br>
◆ 将一次观察中的多张照片聚合起来，显著提升物种、性别和重识别性能。<br>
◆ 物种与性别分类采用DINOv3嵌入的线性探针逐图分类，再对观察内照片的logits取平均。<br>
◆ 重识别先用微调MiewID描述子检索候选，并用学习到的相关性分数对照片加权，再以ALIKED与LightGlue局部匹配和RANSAC几何校验重排候选。<br>
◆ 用逻辑模型估计个体是否已在图库，并通过最大后验规则在最佳匹配身份与新个体之间决策。<br>
观察级物种和性别平衡准确率分别达0.97和0.90；开放集重识别归一化准确率在图库含全部历史观察时为0.90，仅含一次观察时为0.83。</details></td></tr>
<tr><td>2026.11.24</td><td><a href="https://arxiv.org/pdf/2611.32017">Learning Agent States for Latent Action Modeling</a> · <a href="https://github.com/Mid-Push/Agent-State-LAM">代码</a><details><summary>摘要</summary>本文针对潜在动作模型易将智能体物理状态与背景、持久外观等视觉上下文纠缠的问题，提出Agent-State LAM。<br>
◆联合学习紧凑的智能体状态表示与建模其转移的潜在动作，使状态同时服务于动作推断和前向预测。<br>
◆将稠密视觉特征聚合到共享紧凑空间，以减少无关视觉上下文对潜在动作的干扰。<br>
◆提出空间匹配时序判别SMTD，利用冻结局部视觉特征进行空间灵活匹配，通过强调最强局部匹配区分源帧与邻近帧，使背景和持久外观因跨帧仍可匹配而降低判别性，引导表示捕捉智能体不断变化的物理状态。<br>
在干扰控制任务和六个真实机器人视频数据集上，方法在动作恢复、下游控制与世界模型预测上均取得提升。</details></td></tr>
<tr><td>2026.11.22</td><td><a href="https://arxiv.org/pdf/2611.29477">Separating Action Allocation from Image Matching in Visual Token Routing</a><details><summary>摘要</summary>本文提出将视觉token路由中的“动作分配”与“图像匹配”解耦，以判断自适应路由器的高分究竟来自更优的图像—动作匹配，还是来自更频繁使用高分辨率等动作。<br>
◆通过在每个任务内固定动作计数，并将路由器的动作—图像配对与同动作同图像的随机配对比较，论文分离了匹配收益与动作频率收益。<br>
◆在等权ChartQA和TextVQA上发现，Qwen2.5-VL-3B/7B均能从匹配中获益，但相对任务表会因动作频率选择而受损，7B上匹配增益1.71分、动作频率损失3.95分。<br>
◆进一步交换CARES选择的连续分辨率会降低7B质量，说明连续分辨率选择本身并非稳定增益来源。<br>
◆当请求携带任务标签时，任务表比离散路由器高1.92分，并在完整7B请求上平均节省31.76 ms。<br>
总体表明，视觉token路由应优先保证任务级动作分配合理，再优化具体图像匹配。</details></td></tr>
<tr><td>2026.11.20</td><td><a href="https://arxiv.org/pdf/2611.27490">Which Dwarf Is This? Doppeldwarf-306 and Near-Identical Instance Retrieval</a><details><summary>摘要</summary>论文提出Doppeldwarf-306，一个面向视觉相似系列小雕像的近同实例检索基准，包含波兰弗罗茨瓦夫306座青铜矮人雕像的1691张开放许可照片，并记录每张照片的摄影师。<br>
◆ 构建无需训练的强基线：冻结DINOv2特征的最近邻检索在留一查询中首选正确率达93.1%，13个骨干中最佳达94.7%。<br>
◆ 揭示候选库扩大时性能缓降规律：DINOv2的候选数每翻倍，准确率约下降0.8个百分点。<br>
◆ 发现手机向导中仅按附近雕像过滤虽有帮助但不及等量随机子采样，置换检验将惩罚与真实空间布局关联（p=0.005）；将位置作权重时，25米模拟用户使DINOv2从93.4%升至98.7%。<br>
◆ 在隐藏查询摄影师条件下，学习局部特征匹配将DINOv2从81.8%提至85.5%，并提升DINOv3。<br>
◆ 比较最佳两候选可在90%已知接受率下，把未知雕像误接受率从38.3%降至19.6%。</details></td></tr>
<tr><td>2026.11.19</td><td><a href="https://arxiv.org/pdf/2611.25548">LBW-NPS: A Local Band-Weighted Noise Power Spectrum Loss for Texture-Preserving Low-Dose CT Denoising</a><details><summary>摘要</summary>本文提出一种面向低剂量CT去噪的局部频带加权噪声功率谱损失LBW-NPS，在抑制噪声的同时更好地保留参考图像局部纹理。<br>
◆ 以重叠Hann窗局部patch内谱能量比较替代全局池化谱匹配，缓解区域纹理差异被平均忽略的问题。<br>
◆ 每个有效patch对三个频带的加权平方对数能量差进行约束，并与L1重建项联合训练。<br>
◆ 该方法无需组织特异性损失条件，且不改变原有U-Net去噪架构。<br>
◆ 通过patch尺度消融及肺、软组织、骨区域评估，验证局部频带功率匹配的有效性。<br>
实验表明，在220张测试切片上，LBW-NPS使64×64评估窗内相关局部谱差距较池化频带加权NPS降低31.9%，PSNR无统计显著变化，并在未参与损失的平均NPS频率和GLCM指标上降低均匀软组织误差。<br>
因此，其核心贡献是提升区域纹理一致性而不牺牲去噪架构与整体保真度。</details></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08771">Federated training performs as well as centralized for 3D Latent Diffusion for Diagnosis-Conditioned Brain MRI Synthesis</a><details><summary>摘要</summary>本文验证了在数据保留于各站点的情况下，使用联邦学习训练面向诊断条件脑MRI合成的3D条件潜在扩散模型，其性能可与集中式训练相当。研究采用条件保真度、生成多样性和真实性三类指标，分别评估生成MRI的分类表现、MultiScale-SSIM分布匹配和FID真实性。结果表明，联邦训练是开发多站点脑MRI生成模型的可行路线，可缓解数据共享困难以及数据稀缺和不平衡问题。<br>
◆ 在联邦学习框架下训练3D条件潜在扩散模型，实现诊断条件脑MRI合成且无需共享原始数据<br>
◆ 系统比较联邦与集中式训练，并从条件保真度、多样性和真实性三个维度验证两者性能相近<br>
◆ 证明联邦训练可作为多站点脑MRI生成模型的可行路径，为隐私受限场景下的数据增强和多中心研究提供依据...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.11.05</td><td><a href="https://arxiv.org/pdf/2611.08352">USB Gym: A Gymnasium Testbed for Closed-Loop Ultrasound View Matching</a><details><summary>摘要</summary>论文提出USB Gym，用于闭环超声视图匹配的标准化测试平台，旨在检验将已发表方法组合成完整引导流程后是否足够有效。<br>
◆ 构建基于公开患者CT及标签驱动纹理网络的超声仿真引擎，统一模拟并评估探头移动到目标视图的闭环引导。<br>
◆ 将引导流程拆分为器官分割器、控制器和奖励三个可替换槽位，在同一60个episode、6名留出患者上公平接入20种已发表方法，仅在可检测更优时替换原方法。<br>
◆ 以20个新CT上“组合方法对比原始引导”的较优者作为基准，并用仅仿真可得的位姿oracle设定参考上限。<br>
实验显示探头初始平均距目标16.0 mm，oracle可达1.5 mm；仅SSIM奖励略有可检测优势，最终基准停在13.7 mm，仅为oracle进展的16%。<br>
结论是未调优的已发表方法组合仍无法将探头引导至目标附近，该任务仍待探索，平台可接纳新方法但尚未进行硬件验证。</details></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05084">Sparse Anchors for Visual Multi-Session Registration in Changing Environments</a><details><summary>摘要</summary>论文面向环境变化下的视觉多会话配准，提出用稀疏可靠绝对锚点结合会话内相对位姿约束，将新查询会话的完整轨迹配准到已有参考地图。<br>
◆ 构建了“稀疏绝对锚点+会话内相对位姿”的鲁棒轨迹配准框架，可在跨会话可靠对应仅覆盖部分轨迹时仍恢复完整轨迹。<br>
◆ 通过视觉位置识别、局部特征匹配和几何验证生成绝对对齐假设，并用序列一致性剔除不一致假设，保留可靠绝对锚点。<br>
◆ 对锚点采用高斯特征场上的特征度量对齐进行精化，再与相对位姿约束联合进行鲁棒位姿图优化。<br>
在HILTI26建筑工地数据集的15组跨会话实验中，该方法1米内召回94.4%、5米内100.0%，显著优于独立图像定位和直接配准独立SfM几何。<br>
结果表明，稀疏而可靠的绝对锚点能够在剧烈场景变化和部分可匹配条件下实现准确且完整的轨迹配准。</details></td></tr>
<tr><td>2026.11.03</td><td><a href="https://arxiv.org/pdf/2611.05083">Manifold Embedding of Deep Image Features for Image Matching via Neural Adjoint Maps</a> · <a href="https://github.com/NafieAmrani/NAMI">代码</a><details><summary>摘要</summary>本文针对真实图像中同类不同实例间的语义对应问题，指出现有基础模型特征常因正则不足导致最近邻匹配噪声大，尤其密集对应更明显。作者将3D形状匹配中的功能映射引入图像匹配，但需为规则图像网格构造有信息量的非平凡几何。<br>
◆提出基于深度图像特征流形嵌入，并用Galerkin有限元方法推导离散Laplace-Beltrami算子，从而赋予图像网格有意义的流形结构。<br>
◆引入神经伴随映射以表示功能映射中的非线性映射，突破传统线性表示限制。<br>
◆在多个真实图像密集对应基准上实现零样本图像对应新SOTA，并公开代码。<br>
该方法核心贡献是构建了面向图像匹配的流形功能映射框架，将特征流形几何与神经非线性映射结合，提升了对应正则化和密集匹配质量。</details></td></tr>
<tr><td>2026.11.01</td><td><a href="https://arxiv.org/pdf/2611.01601">Accurate automated photo-identification of Near Eastern and European fire salamanders</a><details><summary>摘要</summary>论文提出一套面向近东火蝾螈、可跨物种迁移的自动照片识别与数据库审计流程，以零样本局部特征匹配解决人工识别慢且易错的问题。<br>
◆ 创新点：采用SuperPoint与LightGlue进行零样本局部特征匹配，无需物种特异性训练即可完成个体重识别。<br>
◆ 创新点：先分离黄色斑点图案，再以高置信关键点匹配数评分，降低多斑点个体累积虚假匹配的混杂，并用两级聚类分配身份。<br>
◆ 创新点：将流程与专家复核结合，可纠正误识别并审计既有数据库，使身份数减少近四分之一。<br>
在留出个体上正确个体排名第一达95.2%、ARI为0.958，未修改迁移至欧洲火蝾螈时两个数据集top-1为95.1%和91.7%，一个数据集重捕识别93.7%（优于五种现有程序的38%–77%，接近人工目检的93.9%）。<br>
这表明该方法无需训练数据、能跨相关物种迁移、可扩展至千个体级数据库，并可在捕获-重捕分析前用于数据库审计。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-10">2026-10 · 15 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 15 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2611.00159">A Generalized Sparse Fuzzy Clustering Framework with Automated Cluster Cardinality Estimation Ability</a><p>本文提出广义稀疏模糊聚类GSFC框架，通过在模糊目标函数中引入连续稀疏惩罚，克服传统模糊聚类隶属度全稠密、抗噪性弱且难以估计真实簇数的问题。<br>
◆ 构建统一的连续稀疏惩罚模糊聚类目标，并针对模糊指数与稀疏指数并存导致无闭式解的问题，设计原始-对偶二分搜索与专用解析路径，严格满足划分约束并将迹隶属度精确驱动为零。<br>
◆ 利用数学强制稀疏性，在初始簇数大于真实簇数时动态剪枝冗余簇，从而自动估计真实簇数。<br>
◆ 引入虚拟噪声汇，将离群点与正常数据隔离，提高高噪声场景下的鲁棒性。<br>
◆ 将框架扩展至线段检测任务，并通过合成数据、高噪声几何压力测试、UCI wine和高光谱图像等实验验证其优于传统模糊基准及现有稀疏可能性与概率软聚类方法。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.40643">Luggage re-identification: A study of strategies towards a real-world application</a><p>本文面向真实视频监控场景，研究从多路视频流到行李检测与重识别的端到端行李ReID流程，弥补现有方法多依赖干净裁剪图像外观匹配、忽视多镜头多视角互补的不足。作者在真实环境基准数据集上系统评估不同流程变体，分析同一行李多视角与多镜头观测的选择和融合方式，并考察跨环境数据集训练对整体ReID性能的影响。核心贡献在于将多视频流互补信息纳入实际行李ReID应用，并给出可操作的策略评估。<br>
◆ 提出面向真实应用的端到端多视频流行李检测与重识别流程。<br>
◆ 系统研究并利用同一行李的多镜头、多视角和多观测互补信息进行选择与融合。<br>
◆ 在真实环境基准上评估跨环境数据集训练等策略，为提升实际场景行李ReID性能提供依据。</p></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39551">Comprehensive empirical evaluation of feature extractors in computer vision</a><p>本文对传统特征检测与描述子进行系统实证评估，覆盖SIFT、SURF、BRIEF、ORB、BRISK、KAZE、AKAZE、FREAK、DAISY、FAST和STAR，并从架构设计与复杂度分析其计算效率和鲁棒性。研究基于Image Matching Challenge Photo Tourism 2020中超过150万张图像，完成超过200万次比较，系统考察旋转、缩放、模糊、亮度变化、仿射、透视、鱼眼和椒盐噪声等条件。结果表明FAST检测器配合ORB描述子和BF匹配器速度最快，ORB在仿射变换和亮度增强图像上表现突出，AKAZE在模糊、鱼眼畸变、旋转和透视畸变下更优。<br>
◆ 构建了覆盖多类传统特征提取器与多种图像变换的大规模统一实证基准。<br>
◆ 揭示了检测器、描述子与匹配器组合对效率和鲁棒性的综合影响。<br>
◆ 给出了面向不同退化与几何变换场景的特征提取方案选型依据。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38349">Aligning Misaligned Benchmarks for Single-View Novel View Synthesis</a><p>论文针对单视图新视角合成评测中参考系与真值位姿对齐这一关键但未标准化的问题，系统分析了现有测试时位姿优化和依赖全场景重建对齐策略的缺陷。<br>
◆提出用传统2D-to-2D与2D-to-3D图像匹配技术对齐三维重建，避免病态的测试时位姿优化和不可行的全场景重建。<br>
◆提出仅在视图间共视区域进行评估，因为只有该区域能够定义正确的真值。<br>
◆发现正确坐标对齐后，显式3D高斯方法达到当前最优，纠正了其此前被纯图像2D方法超越的结论。<br>
◆给出直接利用现成视频生成器和前馈几何估计器的简单基线，无需任务特定训练即可与专门方法相当。</p></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.30799">WovenAnchor Matcher: Specialized Intra- and Inter-Image Context Modeling for Feature Matching</a> · <a href="https://github.com/mmaiLab/WovenAnchorMatcher">代码</a><p>本文提出WovenAnchor Matcher（WAM）半稠密匹配框架，核心是按图像内与图像间上下文的不同角色进行专门化聚合。<br>
◆ 设计角色分工的WAM框架，将图像内空间证据传播与图像间对应区域信息检索解耦。<br>
◆ 提出WovenMamba，以先水平后垂直的状态空间传播实现图像内聚合，形成结构化二维感受野偏置。<br>
◆ 提出AnchorCrossAttention，在局部代表锚点上进行跨注意力，从可能对应区域聚集信息并抑制无关噪声。<br>
在MegaDepth上，WAM取得66.1 pose AUC@5°，较JamMa基线提升2.0个AUC点。<br>
消融实验表明移除或替换任一专用组件都会降低精度，验证了角色专门化聚合设计的有效性。</p></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32058">ACVA-Bench: Beyond Prompt Following in Abstract Concept Visualization Ability for Text-to-Image Models</a><p>本文定义抽象概念可视化能力（ACVA），即T2I模型在无固定视觉参照下将“忠诚”等抽象概念转化为准确、多样且可区分视觉表征的能力，并构建类别平衡的ACVA-Bench进行系统评测。<br>
◆ 提出基于心理语言学规范的ACVA-Bench，在低干预设置下不提供具体物体、场景或视觉隐喻，从语义充分性、表征多样性、概念区分性三个维度评估ACVA。<br>
◆ 针对抽象概念缺乏唯一参考图，提出受概念语义约束的细粒度视觉语义评估方法，将概念语义分解为可独立验证的视觉语义问题，并经人工评估验证有效性。<br>
◆ 系统基准主流T2I模型，揭示其依赖少量原型视觉模式，在表征多样性和概念区分性上仍有明显提升空间。<br>
◆ 提供可解释、可复现的抽象概念可视化评测基础，推动T2I从提示跟随走向更深层的概念理解。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31321">MVLoMa: Multi-View Local Feature Matching with Any Geometry Foundation Model</a><p>MVLoMa提出一种稀疏星图多视角局部特征匹配器，将LoMa从图像对推广到一中心图对多邻居图的匹配场景，避免逐边独立匹配的重复计算并利用多视角几何证据。<br>
◆利用冻结的多视角几何基础模型联合描述星图内所有图像，并把跨视角几何上下文注入局部描述子。<br>
◆通过逐视角自注意力与双向中心—邻居交叉注意力，在单次前向中完成中心图对所有邻居的匹配。<br>
◆仅从深度有效且互可见的稠密warp生成正对应，并显式惩罚违反对极几何的高置信匹配。<br>
◆在HyperSim、ScanNet++、Mip-NeRF 360和Tanks and Temples的25视角星图上，三个阈值均取得最佳macro-average相对位姿AUC，匹配器比顺序评估24条中心—邻居边快2.20倍。<br>
◆同一设计兼容DA3、π3、VGGT和VGGT-Ω等冻结几何编码器，并通过消融验证几何感知描述子、可见性过滤、几何负监督和联合多视角推理的作用。</p></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30875">HimmBO: High-Dimensional Interactive Model-Merging Bayesian Optimization for Image Generation</a><p>HimmBO提出一种两阶段高维交互式模型合并贝叶斯优化方法，将偏好驱动的适配器合并从数十个预选适配器扩展到上千个适配器，并显著降低图像生成开销。<br>
◆筛选阶段通过预生成图像上的水平集估计恢复活跃适配器集合，无需额外图像生成。<br>
◆细化阶段在恢复的低维子空间内优化合并系数，避免直接在高维空间搜索。<br>
◆两阶段均采用风格感知核，使偏好信息能在视觉相似的适配器之间迁移。<br>
在模拟用户图像匹配实验中，HimmBO最终相似度高于所有对比方法，达到给定相似度所需图像生成次数不足先前方法的十分之一。<br>
当适配器集合扩展到1080个时其性能仍稳定，而竞争方法显著退化。</p></td></tr>
<tr><td>2026.10.18</td><td><a href="https://arxiv.org/pdf/2610.25358">LateMatch: Breaking the Interaction Bottleneck via Cacheable Matching for Efficient Visual Localization</a><p>论文针对现有深度特征匹配器在每层紧耦合图像内上下文与跨图匹配、对K张库图需重复执行完整网络且无法缓存的问题，指出严重交互瓶颈。<br>
◆提出可缓存图像匹配新范式，将跨图交互推迟到网络末层，使图像内处理可离线缓存、在线仅执行少量交互计算。<br>
◆提出LateMatch，通过Context Blocks与Interaction Blocks解耦重构现有匹配器，实现通用且高效的视觉定位部署。<br>
◆提出E-SToRE，利用晚期交互块香农熵下降，在跨图交互前动态进行空间token缩减与扩展。<br>
在HPatches、ScanNet、MegaDepth、ETH-3D和Aachen上验证，LateMatch相较标准深度匹配器降低有效计算成本2倍以上。<br>
E-SToRE进一步带来10%至14%额外节省且精度几乎不退化。</p></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.24020">DinoMUSE: A DINOv2-guided Framework for Unsupervised Lateral Motion Estimation in Ultrasound Elastography</a><p>论文提出DinoMUSE，一种DINOv2引导的混合专家无监督框架，用于超声弹性成像中的横向运动估计。针对横向分辨率低、采样频率低且缺乏相位信息，现有局部匹配与物理约束方法上下文不足的问题，该方法引入DINOv2高层视觉表征为运动估计提供全局上下文引导。<br>
◆ 将DINOv2学习到的可迁移高层视觉表示融入运动估计网络，以全局上下文弥补局部匹配信息不足。<br>
◆ 设计基于混合专家的特征融合模块，自适应变换并整合DINOv2特征与局部匹配特征，促进两类表示有效交互。<br>
◆ 构建无监督横向位移与应变估计框架，在仿真和活体乳腺数据上验证其横向精度显著优于NCC、GLUE、RAFT和sPICTURE等方法。<br>
实验表明，DinoMUSE在仿真数据上将横向位移和应变估计的MSE分别降低60%和65%，并在活体乳腺数据中提升应变SNR、CNR及病灶可视化效果，同时保持有竞争力的轴向性能。</p></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21409">CLAD: Keypoint Matching Using Global Line Correspondences</a><p>论文提出CLAD，用全局线对应为关键点匹配提供几何上下文，以克服SIFT、ORB等局部描述子在重复纹理或弱纹理下不稳定的问题。<br>
◆ 将关键点表示成到匹配线邻近度的向量，编码其与场景线性结构的空间关系。<br>
◆ 使用HOME检测清晰和弱线性结构，建立足够线-关键点关联以形成全局上下文。<br>
◆ 把全局几何一致性引入匹配，补充传统局部描述子，提高重复场景的匹配可靠性。<br>
◆ 方法计算轻量、易于实现，并在TUM RGB-D SLAM和户外视频上验证有效性。</p></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16977">The Value of Being Wrong: Self-Mined Visual In-Context Learning from Errors</a> · <a href="https://tree-shu-zhao.github.io/SMILE/">代码</a><p>本文提出 SMILE，一种利用模型自身错误进行自挖掘视觉上下文学习的方法，以更简单方式提升视觉语言模型的 ICL 效果。<br>
◆利用目标 VLM 自身预测错误作为天然反事实示例，直接编码其失败模式，避免属性提取、描述工程和组合图像匹配等多阶段管线。<br>
◆离线构建模型特定的困难负例池，记录该模型过去的错误，使示例选择与具体模型能力绑定。<br>
◆测试时将当前预测作为方向信号，在语义嵌入空间中检索最可能复发的历史错误，形成预测条件化的示例识别机制。<br>
◆该机制统一支持闭集分类和开放式视觉问答，无需任务特定设计。<br>
在四个基准和四个 VLM 上，SMILE 相比 SOTA 基线平均任务得分提升 3.09 分，同时延迟降低 5 倍。</p></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13541">Efficient Confidence-Aware Densification for 3DGS</a><p>本文针对3DGS-MCMC按透明度采样致新图元偏向前景、背景欠重建的问题，提出面向固定预算MCMC的置信度感知误差驱动致密化。它在保持固定预算与渐进增长的前提下，用图像误差而非透明度决定图元放置。<br>
◆ 以屏幕空间梯度大且学习置信度低的区域作为新图元采样位置，优先重建当前解释较差的区域。<br>
◆ 将对渲染贡献最小的图元重定位到高误差区域，实现误差驱动而非透明度驱动的密度控制。<br>
◆ 无需先验或单独初始化，在100k至2M各预算下平均PSNR、SSIM、LPIPS均超3DGS-MCMC；100k恢复ConeGS领先PSNR的0.84dB，500k起PSNR/SSIM在固定预算方法中领先。<br>
◆ 可兼容先验：从ConeGS或EDGS初始化后，100k匹配ConeGS，500k三项指标最佳。</p></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07384">WildMatch: Weakly Supervised Image Matcher Adaptation for Wildlife Re-Identification</a><p>WildMatch研究仅用身份标签对预训练关键点匹配器进行弱监督适配，以提升野生动物个体重识别。<br>
现有方法要么依赖大量标注学习全局嵌入且忽略局部证据，要么直接使用领域无关的现成匹配器。<br>
该方法利用预训练匹配器挖掘信息图像对，从身份一致性生成弱正负监督，并对比微调匹配网络，强化同身份对应、抑制异身份对应。<br>
◆ 首次提出匹配器层面的身份监督适配框架，用于动物重识别。<br>
◆ 无需关键点级或几何对应标注，仅凭监测数据中已有的身份标签实现数据高效领域特化。<br>
◆ 在多个开源数据集上超越现成匹配器和先进局部-全局融合方法，并在开放世界协议下展现对未见个体的可迁移对应先验。</p></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.03167">Geometry-Aligned Semantic Matching for Cross-Modal Planar Image Registration</a> · <a href="https://warren-wzw.github.io/CDPM/">代码</a><p>本文提出CDPM，用于跨模态平面图像配准，解决语义相似未必几何对应、CNN细节缺乏全局跨模态语义引导的问题。该方法先建立几何一致的语义表示，并在细粒度定位中保持其在对应估计中的主导作用。<br>
◆ 采用几何一致的跨模态图像块对渐进适配DINOv3，使语义特征相似度更真实反映跨模态空间对应关系。<br>
◆ 构建DINO为中心的跨模态特征金字塔，用多尺度DINO表示维持稳定跨模态对应，并用轻量CNN分支补充结构细节以精化局部定位。<br>
在三个跨模态数据集上，CDPM均取得更优性能。在VIS-IR上，相比RoMa，其AUC@3/5/10/20分别提升7.36、13.40、13.75和10.42个百分点，mACE从5.83像素降至2.78像素。它还在所有指标上超过RoMa v2，并减少45.6%的FLOPs。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.10.30</td><td><a href="https://arxiv.org/pdf/2611.00159">A Generalized Sparse Fuzzy Clustering Framework with Automated Cluster Cardinality Estimation Ability</a><details><summary>摘要</summary>本文提出广义稀疏模糊聚类GSFC框架，通过在模糊目标函数中引入连续稀疏惩罚，克服传统模糊聚类隶属度全稠密、抗噪性弱且难以估计真实簇数的问题。<br>
◆ 构建统一的连续稀疏惩罚模糊聚类目标，并针对模糊指数与稀疏指数并存导致无闭式解的问题，设计原始-对偶二分搜索与专用解析路径，严格满足划分约束并将迹隶属度精确驱动为零。<br>
◆ 利用数学强制稀疏性，在初始簇数大于真实簇数时动态剪枝冗余簇，从而自动估计真实簇数。<br>
◆ 引入虚拟噪声汇，将离群点与正常数据隔离，提高高噪声场景下的鲁棒性。<br>
◆ 将框架扩展至线段检测任务，并通过合成数据、高噪声几何压力测试、UCI wine和高光谱图像等实验验证其优于传统模糊基准及现有稀疏可能性与概率软聚类方法。</details></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.40643">Luggage re-identification: A study of strategies towards a real-world application</a><details><summary>摘要</summary>本文面向真实视频监控场景，研究从多路视频流到行李检测与重识别的端到端行李ReID流程，弥补现有方法多依赖干净裁剪图像外观匹配、忽视多镜头多视角互补的不足。作者在真实环境基准数据集上系统评估不同流程变体，分析同一行李多视角与多镜头观测的选择和融合方式，并考察跨环境数据集训练对整体ReID性能的影响。核心贡献在于将多视频流互补信息纳入实际行李ReID应用，并给出可操作的策略评估。<br>
◆ 提出面向真实应用的端到端多视频流行李检测与重识别流程。<br>
◆ 系统研究并利用同一行李的多镜头、多视角和多观测互补信息进行选择与融合。<br>
◆ 在真实环境基准上评估跨环境数据集训练等策略，为提升实际场景行李ReID性能提供依据。</details></td></tr>
<tr><td>2026.10.29</td><td><a href="https://arxiv.org/pdf/2610.39551">Comprehensive empirical evaluation of feature extractors in computer vision</a><details><summary>摘要</summary>本文对传统特征检测与描述子进行系统实证评估，覆盖SIFT、SURF、BRIEF、ORB、BRISK、KAZE、AKAZE、FREAK、DAISY、FAST和STAR，并从架构设计与复杂度分析其计算效率和鲁棒性。研究基于Image Matching Challenge Photo Tourism 2020中超过150万张图像，完成超过200万次比较，系统考察旋转、缩放、模糊、亮度变化、仿射、透视、鱼眼和椒盐噪声等条件。结果表明FAST检测器配合ORB描述子和BF匹配器速度最快，ORB在仿射变换和亮度增强图像上表现突出，AKAZE在模糊、鱼眼畸变、旋转和透视畸变下更优。<br>
◆ 构建了覆盖多类传统特征提取器与多种图像变换的大规模统一实证基准。<br>
◆ 揭示了检测器、描述子与匹配器组合对效率和鲁棒性的综合影响。<br>
◆ 给出了面向不同退化与几何变换场景的特征提取方案选型依据。</details></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.38349">Aligning Misaligned Benchmarks for Single-View Novel View Synthesis</a><details><summary>摘要</summary>论文针对单视图新视角合成评测中参考系与真值位姿对齐这一关键但未标准化的问题，系统分析了现有测试时位姿优化和依赖全场景重建对齐策略的缺陷。<br>
◆提出用传统2D-to-2D与2D-to-3D图像匹配技术对齐三维重建，避免病态的测试时位姿优化和不可行的全场景重建。<br>
◆提出仅在视图间共视区域进行评估，因为只有该区域能够定义正确的真值。<br>
◆发现正确坐标对齐后，显式3D高斯方法达到当前最优，纠正了其此前被纯图像2D方法超越的结论。<br>
◆给出直接利用现成视频生成器和前馈几何估计器的简单基线，无需任务特定训练即可与专门方法相当。</details></td></tr>
<tr><td>2026.10.28</td><td><a href="https://arxiv.org/pdf/2610.30799">WovenAnchor Matcher: Specialized Intra- and Inter-Image Context Modeling for Feature Matching</a> · <a href="https://github.com/mmaiLab/WovenAnchorMatcher">代码</a><details><summary>摘要</summary>本文提出WovenAnchor Matcher（WAM）半稠密匹配框架，核心是按图像内与图像间上下文的不同角色进行专门化聚合。<br>
◆ 设计角色分工的WAM框架，将图像内空间证据传播与图像间对应区域信息检索解耦。<br>
◆ 提出WovenMamba，以先水平后垂直的状态空间传播实现图像内聚合，形成结构化二维感受野偏置。<br>
◆ 提出AnchorCrossAttention，在局部代表锚点上进行跨注意力，从可能对应区域聚集信息并抑制无关噪声。<br>
在MegaDepth上，WAM取得66.1 pose AUC@5°，较JamMa基线提升2.0个AUC点。<br>
消融实验表明移除或替换任一专用组件都会降低精度，验证了角色专门化聚合设计的有效性。</details></td></tr>
<tr><td>2026.10.23</td><td><a href="https://arxiv.org/pdf/2610.32058">ACVA-Bench: Beyond Prompt Following in Abstract Concept Visualization Ability for Text-to-Image Models</a><details><summary>摘要</summary>本文定义抽象概念可视化能力（ACVA），即T2I模型在无固定视觉参照下将“忠诚”等抽象概念转化为准确、多样且可区分视觉表征的能力，并构建类别平衡的ACVA-Bench进行系统评测。<br>
◆ 提出基于心理语言学规范的ACVA-Bench，在低干预设置下不提供具体物体、场景或视觉隐喻，从语义充分性、表征多样性、概念区分性三个维度评估ACVA。<br>
◆ 针对抽象概念缺乏唯一参考图，提出受概念语义约束的细粒度视觉语义评估方法，将概念语义分解为可独立验证的视觉语义问题，并经人工评估验证有效性。<br>
◆ 系统基准主流T2I模型，揭示其依赖少量原型视觉模式，在表征多样性和概念区分性上仍有明显提升空间。<br>
◆ 提供可解释、可复现的抽象概念可视化评测基础，推动T2I从提示跟随走向更深层的概念理解。</details></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.31321">MVLoMa: Multi-View Local Feature Matching with Any Geometry Foundation Model</a><details><summary>摘要</summary>MVLoMa提出一种稀疏星图多视角局部特征匹配器，将LoMa从图像对推广到一中心图对多邻居图的匹配场景，避免逐边独立匹配的重复计算并利用多视角几何证据。<br>
◆利用冻结的多视角几何基础模型联合描述星图内所有图像，并把跨视角几何上下文注入局部描述子。<br>
◆通过逐视角自注意力与双向中心—邻居交叉注意力，在单次前向中完成中心图对所有邻居的匹配。<br>
◆仅从深度有效且互可见的稠密warp生成正对应，并显式惩罚违反对极几何的高置信匹配。<br>
◆在HyperSim、ScanNet++、Mip-NeRF 360和Tanks and Temples的25视角星图上，三个阈值均取得最佳macro-average相对位姿AUC，匹配器比顺序评估24条中心—邻居边快2.20倍。<br>
◆同一设计兼容DA3、π3、VGGT和VGGT-Ω等冻结几何编码器，并通过消融验证几何感知描述子、可见性过滤、几何负监督和联合多视角推理的作用。</details></td></tr>
<tr><td>2026.10.22</td><td><a href="https://arxiv.org/pdf/2610.30875">HimmBO: High-Dimensional Interactive Model-Merging Bayesian Optimization for Image Generation</a><details><summary>摘要</summary>HimmBO提出一种两阶段高维交互式模型合并贝叶斯优化方法，将偏好驱动的适配器合并从数十个预选适配器扩展到上千个适配器，并显著降低图像生成开销。<br>
◆筛选阶段通过预生成图像上的水平集估计恢复活跃适配器集合，无需额外图像生成。<br>
◆细化阶段在恢复的低维子空间内优化合并系数，避免直接在高维空间搜索。<br>
◆两阶段均采用风格感知核，使偏好信息能在视觉相似的适配器之间迁移。<br>
在模拟用户图像匹配实验中，HimmBO最终相似度高于所有对比方法，达到给定相似度所需图像生成次数不足先前方法的十分之一。<br>
当适配器集合扩展到1080个时其性能仍稳定，而竞争方法显著退化。</details></td></tr>
<tr><td>2026.10.18</td><td><a href="https://arxiv.org/pdf/2610.25358">LateMatch: Breaking the Interaction Bottleneck via Cacheable Matching for Efficient Visual Localization</a><details><summary>摘要</summary>论文针对现有深度特征匹配器在每层紧耦合图像内上下文与跨图匹配、对K张库图需重复执行完整网络且无法缓存的问题，指出严重交互瓶颈。<br>
◆提出可缓存图像匹配新范式，将跨图交互推迟到网络末层，使图像内处理可离线缓存、在线仅执行少量交互计算。<br>
◆提出LateMatch，通过Context Blocks与Interaction Blocks解耦重构现有匹配器，实现通用且高效的视觉定位部署。<br>
◆提出E-SToRE，利用晚期交互块香农熵下降，在跨图交互前动态进行空间token缩减与扩展。<br>
在HPatches、ScanNet、MegaDepth、ETH-3D和Aachen上验证，LateMatch相较标准深度匹配器降低有效计算成本2倍以上。<br>
E-SToRE进一步带来10%至14%额外节省且精度几乎不退化。</details></td></tr>
<tr><td>2026.10.16</td><td><a href="https://arxiv.org/pdf/2610.24020">DinoMUSE: A DINOv2-guided Framework for Unsupervised Lateral Motion Estimation in Ultrasound Elastography</a><details><summary>摘要</summary>论文提出DinoMUSE，一种DINOv2引导的混合专家无监督框架，用于超声弹性成像中的横向运动估计。针对横向分辨率低、采样频率低且缺乏相位信息，现有局部匹配与物理约束方法上下文不足的问题，该方法引入DINOv2高层视觉表征为运动估计提供全局上下文引导。<br>
◆ 将DINOv2学习到的可迁移高层视觉表示融入运动估计网络，以全局上下文弥补局部匹配信息不足。<br>
◆ 设计基于混合专家的特征融合模块，自适应变换并整合DINOv2特征与局部匹配特征，促进两类表示有效交互。<br>
◆ 构建无监督横向位移与应变估计框架，在仿真和活体乳腺数据上验证其横向精度显著优于NCC、GLUE、RAFT和sPICTURE等方法。<br>
实验表明，DinoMUSE在仿真数据上将横向位移和应变估计的MSE分别降低60%和65%，并在活体乳腺数据中提升应变SNR、CNR及病灶可视化效果，同时保持有竞争力的轴向性能。</details></td></tr>
<tr><td>2026.10.15</td><td><a href="https://arxiv.org/pdf/2610.21409">CLAD: Keypoint Matching Using Global Line Correspondences</a><details><summary>摘要</summary>论文提出CLAD，用全局线对应为关键点匹配提供几何上下文，以克服SIFT、ORB等局部描述子在重复纹理或弱纹理下不稳定的问题。<br>
◆ 将关键点表示成到匹配线邻近度的向量，编码其与场景线性结构的空间关系。<br>
◆ 使用HOME检测清晰和弱线性结构，建立足够线-关键点关联以形成全局上下文。<br>
◆ 把全局几何一致性引入匹配，补充传统局部描述子，提高重复场景的匹配可靠性。<br>
◆ 方法计算轻量、易于实现，并在TUM RGB-D SLAM和户外视频上验证有效性。</details></td></tr>
<tr><td>2026.10.12</td><td><a href="https://arxiv.org/pdf/2610.16977">The Value of Being Wrong: Self-Mined Visual In-Context Learning from Errors</a> · <a href="https://tree-shu-zhao.github.io/SMILE/">代码</a><details><summary>摘要</summary>本文提出 SMILE，一种利用模型自身错误进行自挖掘视觉上下文学习的方法，以更简单方式提升视觉语言模型的 ICL 效果。<br>
◆利用目标 VLM 自身预测错误作为天然反事实示例，直接编码其失败模式，避免属性提取、描述工程和组合图像匹配等多阶段管线。<br>
◆离线构建模型特定的困难负例池，记录该模型过去的错误，使示例选择与具体模型能力绑定。<br>
◆测试时将当前预测作为方向信号，在语义嵌入空间中检索最可能复发的历史错误，形成预测条件化的示例识别机制。<br>
◆该机制统一支持闭集分类和开放式视觉问答，无需任务特定设计。<br>
在四个基准和四个 VLM 上，SMILE 相比 SOTA 基线平均任务得分提升 3.09 分，同时延迟降低 5 倍。</details></td></tr>
<tr><td>2026.10.09</td><td><a href="https://arxiv.org/pdf/2610.13541">Efficient Confidence-Aware Densification for 3DGS</a><details><summary>摘要</summary>本文针对3DGS-MCMC按透明度采样致新图元偏向前景、背景欠重建的问题，提出面向固定预算MCMC的置信度感知误差驱动致密化。它在保持固定预算与渐进增长的前提下，用图像误差而非透明度决定图元放置。<br>
◆ 以屏幕空间梯度大且学习置信度低的区域作为新图元采样位置，优先重建当前解释较差的区域。<br>
◆ 将对渲染贡献最小的图元重定位到高误差区域，实现误差驱动而非透明度驱动的密度控制。<br>
◆ 无需先验或单独初始化，在100k至2M各预算下平均PSNR、SSIM、LPIPS均超3DGS-MCMC；100k恢复ConeGS领先PSNR的0.84dB，500k起PSNR/SSIM在固定预算方法中领先。<br>
◆ 可兼容先验：从ConeGS或EDGS初始化后，100k匹配ConeGS，500k三项指标最佳。</details></td></tr>
<tr><td>2026.10.05</td><td><a href="https://arxiv.org/pdf/2610.07384">WildMatch: Weakly Supervised Image Matcher Adaptation for Wildlife Re-Identification</a><details><summary>摘要</summary>WildMatch研究仅用身份标签对预训练关键点匹配器进行弱监督适配，以提升野生动物个体重识别。<br>
现有方法要么依赖大量标注学习全局嵌入且忽略局部证据，要么直接使用领域无关的现成匹配器。<br>
该方法利用预训练匹配器挖掘信息图像对，从身份一致性生成弱正负监督，并对比微调匹配网络，强化同身份对应、抑制异身份对应。<br>
◆ 首次提出匹配器层面的身份监督适配框架，用于动物重识别。<br>
◆ 无需关键点级或几何对应标注，仅凭监测数据中已有的身份标签实现数据高效领域特化。<br>
◆ 在多个开源数据集上超越现成匹配器和先进局部-全局融合方法，并在开放世界协议下展现对未见个体的可迁移对应先验。</details></td></tr>
<tr><td>2026.10.02</td><td><a href="https://arxiv.org/pdf/2610.03167">Geometry-Aligned Semantic Matching for Cross-Modal Planar Image Registration</a> · <a href="https://warren-wzw.github.io/CDPM/">代码</a><details><summary>摘要</summary>本文提出CDPM，用于跨模态平面图像配准，解决语义相似未必几何对应、CNN细节缺乏全局跨模态语义引导的问题。该方法先建立几何一致的语义表示，并在细粒度定位中保持其在对应估计中的主导作用。<br>
◆ 采用几何一致的跨模态图像块对渐进适配DINOv3，使语义特征相似度更真实反映跨模态空间对应关系。<br>
◆ 构建DINO为中心的跨模态特征金字塔，用多尺度DINO表示维持稳定跨模态对应，并用轻量CNN分支补充结构细节以精化局部定位。<br>
在三个跨模态数据集上，CDPM均取得更优性能。在VIS-IR上，相比RoMa，其AUC@3/5/10/20分别提升7.36、13.40、13.75和10.42个百分点，mACE从5.83像素降至2.78像素。它还在所有指标上超过RoMa v2，并减少45.6%的FLOPs。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-09">2026-09 · 12 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 12 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38689">EPIC: Epipolar-Consistent 360° Immersive Stereo Video Generation</a><p>论文针对现有视频扩散模型只面向传统显示、无法生成高分辨率立体360°内容，且时间与立体不一致在沉浸式头显中更突兀的问题，提出EPIC零样本生成管线。<br>
其核心贡献是把现有视频扩散模型扩展为4K立体360°视频生成，用于按需沉浸式内容。<br>
◆ 提出受双目视觉与深度感知启发的极线感知360°图像匹配度量，可捕捉跨视图的时序与立体几何不一致。<br>
◆ 将该度量作为偏好信号，在有限训练数据下进行直接偏好优化，提升时空与立体一致性。<br>
◆ 构建零样本管线，无需从头训练即可生成4K立体360°视频，并提供可扩展的沉浸式生成路径。<br>
该工作实现了360°立体视频生成，并为混合现实等沉浸式显示带来多样化按需体验。</p></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.37015">RBF-GNN: Rational Basis Functions for Pseudo-Coordinate based Graph Convolutions</a> · <a href="https://github.com/pawelswoboda/RationalBasisCNN">代码</a><p>论文提出RBF-GNN，一种基于伪坐标的图神经网络，可利用欧氏、球面或角度坐标形成更强的空间归纳偏置。它在SplineCNN架构基础上，用有理Padé基函数替代稀疏激活B样条，并设计样条子空间初始化和保持方差的权重重缩放来改善训练。<br>
◆ 用有理Padé基函数替代B样条，避免基函数数量随维度指数增长。<br>
◆ 支持欧氏、球面或角度伪坐标，增强空间归纳偏置。<br>
◆ 提出样条子空间初始化与保持方差权重重缩放，提升训练效果。<br>
◆ 在多种采用SplineCNN的架构上仅替换该模块，即在语义关键点匹配、形状匹配和事件相机视觉任务上取得更优结果。</p></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36980">UltraMatch: Transport Path Routing for Ultra-Fast and Memory-Efficient Image Matching</a> · <a href="https://github.com/JiajunLe/UltraMatch">代码</a><p>UltraMatch是一种超高效、可扩展的半稠密图像匹配框架，旨在解决现有方法中密集token级匹配带来的二次计算与内存开销。<br>
◆提出轻量Transport Path Router，在粗块表示上为每个源块排序并仅保留少量候选目标块，将后续token级匹配限制在选定路径，避免构建完整token-to-token匹配矩阵。<br>
◆设计稀疏全局Dual-Softmax，仅在路由后的块候选上执行匹配，同时保留稀疏匹配空间中的全局竞争。<br>
◆采用面向部署的结构重参数化特征提取与共享参数的微小精匹配头，进一步降低推理成本和内存占用。<br>
◆该路由策略可迁移至EDM和ELoFTR，带来约2倍端到端加速且无精度损失。<br>
实验表明UltraMatch在精度上有竞争力，比SuperPoint+LightGlue快1.67倍且峰值内存仅0.44 GiB，并可在单张RTX 3090上支持最高6K分辨率推理。</p></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31915">Facial classification Using Hybrid Quantum Machine Learning</a><p>本文提出一种可在标准计算硬件上运行的混合量子-经典人脸识别流水线，以解决资源受限场景下混合量子方法研究不足的问题。<br>
◆ 设计gamma校正、对比度增强与PCA预处理，并将特征编码进8量子比特变分量子分类器，再结合经典图像匹配完成识别。<br>
◆ 在含5万张图像（CelebA人脸与CIFAR-10非人脸）的实验中，准确率和训练效率超过已报道的CPU训练FaceNet基线。<br>
◆ 在GPU和量子硬件上评估，并在Mahindra大学与Lloyds Technology Centre合作部署出勤监控，CPU推理每人0.2至0.5秒且对戴眼镜鲁棒。<br>
◆ 证明混合量子方法可在现有CPU硬件上用于人脸识别，具备实际部署可行性。</p></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17905">Co-occurrence-Aware Quadratic Assignment for Local Feature Matching in Simultaneous Localization and Mapping</a><p>论文针对Visual SLAM中最近邻匹配在多个相似代价候选下难以选出正确关键点对的问题，提出一种考虑两个关键点对之间成对共现关系的局部特征匹配方法。<br>
◆ 创新点一：将关键点匹配建模为二次分配问题，利用关键点对之间的共现约束提升匹配判别能力。<br>
◆ 创新点二：针对该NP-hard组合优化问题，采用基于模拟分岔的Ising机进行求解，实现快速近似优化。<br>
◆ 创新点三：在HPatches数据集上将匹配精度较传统方法提升约8个百分点，并成功集成到ORB-SLAM3中。<br>
在KITTI中多个同形状物体重复排列的困难场景下，该方法使绝对位姿误差改善3.78倍、相对位姿误差改善2.85倍。</p></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.09507">RoMa-$Ω$: What Feed-Forward 3D Models Know About Image Matching</a><p>本文探究前馈3D重建模型对图像匹配的知识，并分析零样本patch特征匹配、3D点预测直接匹配和基于学习表示训练完整匹配器三种场景。<br>
◆系统评估VGGT等前馈3D模型在图像匹配中的零样本、线性探测和端到端训练表现。<br>
◆发现其零样本匹配较弱且深层更差，但学习表示对线性探测和完整匹配流程具有强迁移价值。<br>
◆证明无需训练，其原始3D点预测在中等视角变化和模态差异下也能取得有竞争力的匹配结果。<br>
◆提出RoMa-Ω，用VGGT-Ω替换RoMa v2的DINO骨干，在多个基准上超越现有匹配器，WxBS较RoMa v2提升8.1 mAA。</p></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06726">Back to the Feature: Zero-Shot 6DoF Pose Estimation via Dense Local Features</a><p>B2TFPose是一种无需训练的零样本6DoF位姿估计方法，仅利用单个冻结的DINOv3视觉Transformer提取密集局部特征，即可跨越合成到真实的领域差异，无需任何任务微调。该方法重新审视经典局部特征匹配范式，并借助大规模自监督基础模型实现对新物体的位姿估计。在BOP基准的七个核心数据集上，B2TFPose无需精修即达到40.7平均AR，加入精修后达到56.4，超越现有无训练方法，并优于部分有监督方法，且推理速度具有竞争力。其核心贡献包含以下三点：<br>
◆ 提出测地线非极大值抑制策略，用于选取视角多样化的模板集，支撑由粗到精的对应匹配。<br>
◆ 提出渲染引导的重新对应机制，在估计位姿处合成物体特定视图并重建密集2D-3D对应，无需额外参数即可锐化初始位姿。<br>
◆ 设计多掩膜假设选择策略，联合评分多个分割候选，有效解决分割模糊问题。</p></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06343">Radiation, Rotation and Scale Invariant Feature Descriptor for Multimodal Image Matching</a> · <a href="https://github.com/yeyuanxin110/RRSI">代码</a><p>本文提出一种面向多模态图像匹配的辐射、旋转与尺度不变特征描述子RRSI，有效应对几何形变和非线性辐射差异的挑战。其核心贡献在于设计了一个端到端的深度学习框架，能够联合编码模态间的几何与辐射关系。<br>
◆ 提出双头区域采样模块，同时进行笛卡尔和对数极坐标采样，兼顾空间结构并增强对旋转和尺度的鲁棒性。<br>
◆ 在统一深度特征空间中实现模态内、双头采样和模态间区域的联合特征编码、交互与融合，提升匹配精度。<br>
◆ 引入双向跨模态生成式重建约束，通过解码隐特征生成对应模态的结构块，锚定模态不变的几何拓扑，且推理时无额外开销。实验表明该方法在光学红外与光学SAR数据集上性能优越，支持0到360度全旋转及最高四倍尺度变化，并在计算机视觉、遥感和医学图像上展现良好泛化性。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.04965">ARC-Loc: Leveraging Azimuthal Ray Convergence as a Geometric Cue for Direct Cross-View Localization</a><p>ARC-Loc提出一种全新的跨视角定位范式，无需BEV变换或外部深度模型，即可直接匹配地面图像与卫星图像。其核心思想借鉴人类“后方交会”定位技巧，将地面关键点转为卫星地图上的方位射线，并通过射线汇聚于用户位置这一几何约束完成定位。该方法设计了最小方位射线汇聚求解器确定交点，同时引入ARC损失来优化匹配网络，实现了显式的线到点对应。<br>
◆ 创新性地将地面到卫星匹配简化为二维方位射线求交，绕开病态的2D到3D提升过程，避免几何畸变与计算开销。<br>
◆ 提出轻量级ARC求解器和配套ARC损失，使网络训练可直接优化定位目标，且无需外部深度先验。<br>
◆ 在保持竞争精度的前提下，推理更快、内存更省，并能轻松嵌入现有跨视角定位框架，工程实用性突出。</p></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2608.29733">XDG: Accelerated Visual Disambiguation</a> · <a href="https://github.com/xtcpete/xdg">代码</a><p>该论文针对三维重建中视觉混淆（doppelganger问题）导致错误匹配的难题，提出了一种高效的可扩展视觉消歧模型XDG。其核心洞察是3D基础模型已具备跨视角几何推理能力，因此消歧任务应直接适配骨干网络的表征，而非额外训练庞大的解码器重新学习配对关系。<br>
◆ 创新点一：XDG采用轻量化的LoRA适配器对Depth Anything 3进行微调，避免了传统方法在骨干网络之上叠加重型Transformer分类器带来的巨大计算开销。<br>
◆ 创新点二：创造性地将Depth Anything 3中的相机令牌重新用作紧凑的配对级分类令牌，再通过小型MLP头预测候选图像对是否观测到同一三维表面。<br>
实验结果表明，XDG在保持与当前最优消歧方法相当精度的同时，实现了超过3倍的推理加速，在包含数千张图像的LaMAR场景中可节省十余小时处理时间，展现了出色的精度-效率权衡。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02126">Scalable Bayesian Optimization of Composite Functions for Image-Based Inverse Problems in Materials Characterization</a><p>本文针对材料表征中从图像反演物理参数依赖昂贵模拟的问题，提出可扩展的复合函数贝叶斯优化方法SBOCF，用于通过PACBED图像匹配估计样品厚度和晶体倾角。<br>
◆ 利用图像匹配目标的已知复合结构及模拟图像中的中间信息，将PACBED图像表示为分块级摘要和两个校正项，在保持原始逐像素目标的同时把建模输出从24649降至11。<br>
◆ 在仅50次模拟器评估预算下，SBOCF在厚、薄样品合成基准上优于标准期望改进贝叶斯优化，厚样品中位最终SSE最多降低290倍。<br>
◆ 在实验数据上无需任务特定预训练即可获得与已有报道一致的参数估计，并在模拟倾角样品中利用其估计改善下游叠层重建的原子清晰度。<br>
这些结果表明SBOCF是面向昂贵模拟器和高维结构化输出反问题的一种有前景方法。</p></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02012">GeoStore: Finding Small Storefronts in Large Scenes -- A Fine-Grained POI Localization Benchmark with Global-to-Local Asymmetric Matching</a><p>该论文针对POI本地化任务,指出其与视觉位置识别(VPR)的本质差异:查询图像是目标占据画面主体的近景特写,而参考图像是目标仅占小区域且周围有大量视觉相似店铺的远景街景,呈现显著的非对称细粒度匹配特性。现有面向VPR的全局描述子方法因单一向量难以突出小目标而表现受限。<br>
◆ 提出了首个面向该非对称细粒度开放集设定的基准GeoStore,填补了POI本地化系统化评测的空白。<br>
◆ 提出了GLAM全局到局部非对称匹配框架,结合检索锚定的全局描述子与局部非对称通路,将参考图像编码为压缩的区域token集合,通过可学习的软晚期交互与单查询探针进行匹配。<br>
◆ 推理阶段复用同一组token实现轻量的互最近邻重排序,在Recall@1/5/10和mAP上超越强基线,同时重排序特征量减少约5倍、每对匹配成本降低约两个数量级。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.38689">EPIC: Epipolar-Consistent 360° Immersive Stereo Video Generation</a><details><summary>摘要</summary>论文针对现有视频扩散模型只面向传统显示、无法生成高分辨率立体360°内容，且时间与立体不一致在沉浸式头显中更突兀的问题，提出EPIC零样本生成管线。<br>
其核心贡献是把现有视频扩散模型扩展为4K立体360°视频生成，用于按需沉浸式内容。<br>
◆ 提出受双目视觉与深度感知启发的极线感知360°图像匹配度量，可捕捉跨视图的时序与立体几何不一致。<br>
◆ 将该度量作为偏好信号，在有限训练数据下进行直接偏好优化，提升时空与立体一致性。<br>
◆ 构建零样本管线，无需从头训练即可生成4K立体360°视频，并提供可扩展的沉浸式生成路径。<br>
该工作实现了360°立体视频生成，并为混合现实等沉浸式显示带来多样化按需体验。</details></td></tr>
<tr><td>2026.09.30</td><td><a href="https://arxiv.org/pdf/2609.37015">RBF-GNN: Rational Basis Functions for Pseudo-Coordinate based Graph Convolutions</a> · <a href="https://github.com/pawelswoboda/RationalBasisCNN">代码</a><details><summary>摘要</summary>论文提出RBF-GNN，一种基于伪坐标的图神经网络，可利用欧氏、球面或角度坐标形成更强的空间归纳偏置。它在SplineCNN架构基础上，用有理Padé基函数替代稀疏激活B样条，并设计样条子空间初始化和保持方差的权重重缩放来改善训练。<br>
◆ 用有理Padé基函数替代B样条，避免基函数数量随维度指数增长。<br>
◆ 支持欧氏、球面或角度伪坐标，增强空间归纳偏置。<br>
◆ 提出样条子空间初始化与保持方差权重重缩放，提升训练效果。<br>
◆ 在多种采用SplineCNN的架构上仅替换该模块，即在语义关键点匹配、形状匹配和事件相机视觉任务上取得更优结果。</details></td></tr>
<tr><td>2026.09.29</td><td><a href="https://arxiv.org/pdf/2609.36980">UltraMatch: Transport Path Routing for Ultra-Fast and Memory-Efficient Image Matching</a> · <a href="https://github.com/JiajunLe/UltraMatch">代码</a><details><summary>摘要</summary>UltraMatch是一种超高效、可扩展的半稠密图像匹配框架，旨在解决现有方法中密集token级匹配带来的二次计算与内存开销。<br>
◆提出轻量Transport Path Router，在粗块表示上为每个源块排序并仅保留少量候选目标块，将后续token级匹配限制在选定路径，避免构建完整token-to-token匹配矩阵。<br>
◆设计稀疏全局Dual-Softmax，仅在路由后的块候选上执行匹配，同时保留稀疏匹配空间中的全局竞争。<br>
◆采用面向部署的结构重参数化特征提取与共享参数的微小精匹配头，进一步降低推理成本和内存占用。<br>
◆该路由策略可迁移至EDM和ELoFTR，带来约2倍端到端加速且无精度损失。<br>
实验表明UltraMatch在精度上有竞争力，比SuperPoint+LightGlue快1.67倍且峰值内存仅0.44 GiB，并可在单张RTX 3090上支持最高6K分辨率推理。</details></td></tr>
<tr><td>2026.09.25</td><td><a href="https://arxiv.org/pdf/2609.31915">Facial classification Using Hybrid Quantum Machine Learning</a><details><summary>摘要</summary>本文提出一种可在标准计算硬件上运行的混合量子-经典人脸识别流水线，以解决资源受限场景下混合量子方法研究不足的问题。<br>
◆ 设计gamma校正、对比度增强与PCA预处理，并将特征编码进8量子比特变分量子分类器，再结合经典图像匹配完成识别。<br>
◆ 在含5万张图像（CelebA人脸与CIFAR-10非人脸）的实验中，准确率和训练效率超过已报道的CPU训练FaceNet基线。<br>
◆ 在GPU和量子硬件上评估，并在Mahindra大学与Lloyds Technology Centre合作部署出勤监控，CPU推理每人0.2至0.5秒且对戴眼镜鲁棒。<br>
◆ 证明混合量子方法可在现有CPU硬件上用于人脸识别，具备实际部署可行性。</details></td></tr>
<tr><td>2026.09.15</td><td><a href="https://arxiv.org/pdf/2609.17905">Co-occurrence-Aware Quadratic Assignment for Local Feature Matching in Simultaneous Localization and Mapping</a><details><summary>摘要</summary>论文针对Visual SLAM中最近邻匹配在多个相似代价候选下难以选出正确关键点对的问题，提出一种考虑两个关键点对之间成对共现关系的局部特征匹配方法。<br>
◆ 创新点一：将关键点匹配建模为二次分配问题，利用关键点对之间的共现约束提升匹配判别能力。<br>
◆ 创新点二：针对该NP-hard组合优化问题，采用基于模拟分岔的Ising机进行求解，实现快速近似优化。<br>
◆ 创新点三：在HPatches数据集上将匹配精度较传统方法提升约8个百分点，并成功集成到ORB-SLAM3中。<br>
在KITTI中多个同形状物体重复排列的困难场景下，该方法使绝对位姿误差改善3.78倍、相对位姿误差改善2.85倍。</details></td></tr>
<tr><td>2026.09.08</td><td><a href="https://arxiv.org/pdf/2609.09507">RoMa-$Ω$: What Feed-Forward 3D Models Know About Image Matching</a><details><summary>摘要</summary>本文探究前馈3D重建模型对图像匹配的知识，并分析零样本patch特征匹配、3D点预测直接匹配和基于学习表示训练完整匹配器三种场景。<br>
◆系统评估VGGT等前馈3D模型在图像匹配中的零样本、线性探测和端到端训练表现。<br>
◆发现其零样本匹配较弱且深层更差，但学习表示对线性探测和完整匹配流程具有强迁移价值。<br>
◆证明无需训练，其原始3D点预测在中等视角变化和模态差异下也能取得有竞争力的匹配结果。<br>
◆提出RoMa-Ω，用VGGT-Ω替换RoMa v2的DINO骨干，在多个基准上超越现有匹配器，WxBS较RoMa v2提升8.1 mAA。</details></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06726">Back to the Feature: Zero-Shot 6DoF Pose Estimation via Dense Local Features</a><details><summary>摘要</summary>B2TFPose是一种无需训练的零样本6DoF位姿估计方法，仅利用单个冻结的DINOv3视觉Transformer提取密集局部特征，即可跨越合成到真实的领域差异，无需任何任务微调。该方法重新审视经典局部特征匹配范式，并借助大规模自监督基础模型实现对新物体的位姿估计。在BOP基准的七个核心数据集上，B2TFPose无需精修即达到40.7平均AR，加入精修后达到56.4，超越现有无训练方法，并优于部分有监督方法，且推理速度具有竞争力。其核心贡献包含以下三点：<br>
◆ 提出测地线非极大值抑制策略，用于选取视角多样化的模板集，支撑由粗到精的对应匹配。<br>
◆ 提出渲染引导的重新对应机制，在估计位姿处合成物体特定视图并重建密集2D-3D对应，无需额外参数即可锐化初始位姿。<br>
◆ 设计多掩膜假设选择策略，联合评分多个分割候选，有效解决分割模糊问题。</details></td></tr>
<tr><td>2026.09.06</td><td><a href="https://arxiv.org/pdf/2609.06343">Radiation, Rotation and Scale Invariant Feature Descriptor for Multimodal Image Matching</a> · <a href="https://github.com/yeyuanxin110/RRSI">代码</a><details><summary>摘要</summary>本文提出一种面向多模态图像匹配的辐射、旋转与尺度不变特征描述子RRSI，有效应对几何形变和非线性辐射差异的挑战。其核心贡献在于设计了一个端到端的深度学习框架，能够联合编码模态间的几何与辐射关系。<br>
◆ 提出双头区域采样模块，同时进行笛卡尔和对数极坐标采样，兼顾空间结构并增强对旋转和尺度的鲁棒性。<br>
◆ 在统一深度特征空间中实现模态内、双头采样和模态间区域的联合特征编码、交互与融合，提升匹配精度。<br>
◆ 引入双向跨模态生成式重建约束，通过解码隐特征生成对应模态的结构块，锚定模态不变的几何拓扑，且推理时无额外开销。实验表明该方法在光学红外与光学SAR数据集上性能优越，支持0到360度全旋转及最高四倍尺度变化，并在计算机视觉、遥感和医学图像上展现良好泛化性。</details></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2609.04965">ARC-Loc: Leveraging Azimuthal Ray Convergence as a Geometric Cue for Direct Cross-View Localization</a><details><summary>摘要</summary>ARC-Loc提出一种全新的跨视角定位范式，无需BEV变换或外部深度模型，即可直接匹配地面图像与卫星图像。其核心思想借鉴人类“后方交会”定位技巧，将地面关键点转为卫星地图上的方位射线，并通过射线汇聚于用户位置这一几何约束完成定位。该方法设计了最小方位射线汇聚求解器确定交点，同时引入ARC损失来优化匹配网络，实现了显式的线到点对应。<br>
◆ 创新性地将地面到卫星匹配简化为二维方位射线求交，绕开病态的2D到3D提升过程，避免几何畸变与计算开销。<br>
◆ 提出轻量级ARC求解器和配套ARC损失，使网络训练可直接优化定位目标，且无需外部深度先验。<br>
◆ 在保持竞争精度的前提下，推理更快、内存更省，并能轻松嵌入现有跨视角定位框架，工程实用性突出。</details></td></tr>
<tr><td>2026.09.04</td><td><a href="https://arxiv.org/pdf/2608.29733">XDG: Accelerated Visual Disambiguation</a> · <a href="https://github.com/xtcpete/xdg">代码</a><details><summary>摘要</summary>该论文针对三维重建中视觉混淆（doppelganger问题）导致错误匹配的难题，提出了一种高效的可扩展视觉消歧模型XDG。其核心洞察是3D基础模型已具备跨视角几何推理能力，因此消歧任务应直接适配骨干网络的表征，而非额外训练庞大的解码器重新学习配对关系。<br>
◆ 创新点一：XDG采用轻量化的LoRA适配器对Depth Anything 3进行微调，避免了传统方法在骨干网络之上叠加重型Transformer分类器带来的巨大计算开销。<br>
◆ 创新点二：创造性地将Depth Anything 3中的相机令牌重新用作紧凑的配对级分类令牌，再通过小型MLP头预测候选图像对是否观测到同一三维表面。<br>
实验结果表明，XDG在保持与当前最优消歧方法相当精度的同时，实现了超过3倍的推理加速，在包含数千张图像的LaMAR场景中可节省十余小时处理时间，展现了出色的精度-效率权衡。</details></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02126">Scalable Bayesian Optimization of Composite Functions for Image-Based Inverse Problems in Materials Characterization</a><details><summary>摘要</summary>本文针对材料表征中从图像反演物理参数依赖昂贵模拟的问题，提出可扩展的复合函数贝叶斯优化方法SBOCF，用于通过PACBED图像匹配估计样品厚度和晶体倾角。<br>
◆ 利用图像匹配目标的已知复合结构及模拟图像中的中间信息，将PACBED图像表示为分块级摘要和两个校正项，在保持原始逐像素目标的同时把建模输出从24649降至11。<br>
◆ 在仅50次模拟器评估预算下，SBOCF在厚、薄样品合成基准上优于标准期望改进贝叶斯优化，厚样品中位最终SSE最多降低290倍。<br>
◆ 在实验数据上无需任务特定预训练即可获得与已有报道一致的参数估计，并在模拟倾角样品中利用其估计改善下游叠层重建的原子清晰度。<br>
这些结果表明SBOCF是面向昂贵模拟器和高维结构化输出反问题的一种有前景方法。</details></td></tr>
<tr><td>2026.09.02</td><td><a href="https://arxiv.org/pdf/2609.02012">GeoStore: Finding Small Storefronts in Large Scenes -- A Fine-Grained POI Localization Benchmark with Global-to-Local Asymmetric Matching</a><details><summary>摘要</summary>该论文针对POI本地化任务,指出其与视觉位置识别(VPR)的本质差异:查询图像是目标占据画面主体的近景特写,而参考图像是目标仅占小区域且周围有大量视觉相似店铺的远景街景,呈现显著的非对称细粒度匹配特性。现有面向VPR的全局描述子方法因单一向量难以突出小目标而表现受限。<br>
◆ 提出了首个面向该非对称细粒度开放集设定的基准GeoStore,填补了POI本地化系统化评测的空白。<br>
◆ 提出了GLAM全局到局部非对称匹配框架,结合检索锚定的全局描述子与局部非对称通路,将参考图像编码为压缩的区域token集合,通过可学习的软晚期交互与单查询探针进行匹配。<br>
◆ 推理阶段复用同一组token实现轻量的互最近邻重排序,在Recall@1/5/10和mAP上超越强基线,同时重排序特征量减少约5倍、每对匹配成本降低约两个数量级。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-08">2026-08 · 12 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 12 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.30</td><td><a href="https://arxiv.org/pdf/2608.03423">SGFormer: Structure-Guided Transformer for Robust Local Feature Matching</a><p>该论文针对局部特征匹配中现有无检测器方法(如LoFTR)在大幅视角变化场景下出现的注意力发散问题,提出了一种新颖的结构引导Transformer网络SGFormer。研究发现,标准Transformer的无约束全局注意力机制会使部分高置信度匹配落在重叠区域之外,降低匹配可靠性。<br>
◆提出Triple-Structure-Attention(TSA)模块,利用网络浅层局部特征强化显著结构区域的特征表达,引导后续Transformer阶段将注意力聚焦于具有显著结构的重叠区域。<br>
◆采用半稠密的由粗到精匹配流水线,自适应地更新显著结构附近的注意力,在提升全局建模能力的同时抑制非重叠区域的干扰。<br>
◆在多个具有挑战性的摄影测量基准数据集上的实验表明,SGFormer有效缓解了注意力发散现象,显著提升了匹配精度与鲁棒性。</p></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27181">SSMB: Self-Supervised Local Feature Detection under Motion Blur</a><p>针对运动模糊破坏局部结构、降低关键点重复性的问题，现有去模糊再检测流程昂贵且易引入复原伪影，回归手工关键点的方法又受限于手工检测器假设。<br>
本文提出SSMB，一种无需去模糊、无需手工检测器和外部伪标签的自监督运动模糊关键点检测器。<br>
◆ 提出局部判别增强LDE模块，在全局特征混合后恢复细粒度局部判别能力。<br>
◆ 设计两阶段训练：先在合成形状上做几何预训练以无外部检测器地获得空间判别能力，再在真实清晰-模糊图像对上做模糊感知训练。<br>
◆ 构建多组件自监督目标，联合跨域一致性、几何对齐与空间覆盖，学习模糊不变检测。<br>
在关键点检测、图像匹配、相对位姿估计和视觉定位等任务上，SSMB均达到稀疏关键点检测器的新最优，持续优于监督和自监督基线。</p></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23012">Misanthrope: A Privacy-Preserving Keypoint Detector</a> · <a href="https://github.com/fratopa/misanthrope">代码</a><p>本文针对图像匹配中局部特征易受反转攻击、尤其边缘设备特征传到远程服务器时泄露隐私的问题，提出隐私保护关键点检测器Misanthrope。它通过自蒸馏训练避免在人物上检测关键点，从源头缓解反转攻击，而非事后混淆，并证明传统特征反转可用于人物检测与重识别而Misanthrope能有效缓解。<br>
◆ 提出通过自蒸馏避开人物关键点的隐私保护关键点检测器。<br>
◆ 从源头而非后处理角度缓解特征反转导致的人物隐私泄露。<br>
◆ 在被人物干扰的照片旅游与野外里程计场景中匹配性能不降反超现有最优。<br>
◆ 在IMC2021 Phototourism测试集9个场景中7个成为最佳稀疏特征提取器，并开源模型与评估脚本。</p></td></tr>
<tr><td>2026.08.23</td><td><a href="https://arxiv.org/pdf/2608.22577">CausalCache: Conditional High-Fidelity Restoration for Long-Horizon GUI Agents</a><p>CausalCache 针对长程 GUI 智能体在视觉上下文预算受限时难以兼顾历史保真度的问题，提出了条件保真度恢复框架：每个事件以摘要形式存储并链接归档截图，预算 B 决定哪些事件被提升为&quot;摘要+图像&quot;形式。与 Recent-B 将所有槽位分配给最近事件不同，CausalCache 跨完整轨迹重新分配预算，仅当远距事件的条件边际效用更高时才替换近期图像。方法在 OSWorld-Verified 上比纯摘要记忆提升约 13 个成功率点；在跨应用移动基准上整体提升 3.7 分，记忆关键子集提升 8.6 分，匹配对照组无显著差异。<br>
核心创新点：<br>
◆ 提出条件保真度恢复机制，根据条件边际效用跨完整轨迹动态分配视觉预算，使高保真图像资源从机械偏向近期事件转向任务相关的关键事件。<br>
◆ 设计历史门控键值适配器（HGKV），仅修改被恢复的历史图像令牌，无历史图像时完全旁路，对冻结策略影响最小。<br>
◆ 引入匹配预算对照组与按臂锚定的双重差分监督，确保预算开销相同情况下，仅真正的选择性恢复才获得增益。<br>
◆ 构建预算感知选择器，在摘要事件中自动挑选最值得恢复为高保真的目标，提升决策可解释性与效率。</p></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18624">Evaluation of Image Matching Methods for Visual Odometry on UAVs</a><p>本文针对无人机在GNSS失效时的导航需求，评估图像匹配方法在视觉里程计中的表现。作者在自建合成数据集上，用向下相机搭建完整VO流程，测试近期先进图像匹配方法。结果表明，RoMa匹配器整体效果最佳，但SIFT也能超过部分近期先进方法。<br>
◆ 将多种最新图像匹配方法放入面向无人机的完整视觉里程计系统中统一评估。<br>
◆ 采用向下相机视角的自建合成数据集，聚焦GNSS拒止下的UAV位置跟踪。<br>
◆ 实证发现RoMa最优而SIFT仍具竞争力，为VO匹配器选择提供依据。</p></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2609.25022">NPLSD: Accelerating Line-Segment Detection on NPU Microcontrollers</a><p>NPLSD针对STM32N6 Neural-ART NPU与Transformer线段...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2609.26168">TRACE: Transparent Retrieval for Abstract Concept Evaluation</a><p>论文在十二个七巧板剪影的单轮指称任务上，比较六个现成视觉语言模型与一个不使用学习视觉表征的透明基线，追问该任务是否真需大型预训练VLM。<br>
◆ 提出透明检索基线：仅用经典SIFT关键点匹配与检索图像信号质量指数，无需学习视觉表示且可检查。<br>
◆ 在相同试次上，该基线匹配最强VLM SigLIP-large并显著优于其余五个CLIP/OpenCLIP变体，即便它额外检索了外部图像。<br>
◆ 结果表明学习到的视觉表征不是该任务瓶颈，给定检索图像后形状适配的经典相似度已足够。<br>
◆ 发现抽象落地能力在VLM间差异大，从15%到39%，说明弱点模型特定而非对比预训练固有，并在KiloGram上对CLIP泛化且逐形状难度与人类可命名性相关。<br>
最后提出以显式可检查的听者侧约定状态表示，将方法拓展至交互式多轮指称，作为未来工作。</p></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.11037">Multi-Level Evidence Aggregation for Robust Facial Phenotype Retrieval in Rare Genetic Disorder Prioritization</a><p>针对现有GestaltMatcher逐点比对未充分利用同一患者多图和疾病多患者证据的问题，本文提出一种推理时多级证据聚合框架，且无需修改底层GestaltMatcher-Arc编码器。<br>
◆ 在嵌入层面聚合同一患者的多张图像，形成更稳健的患者表征。<br>
◆ 构建患者加权疾病质心，以疾病级证据增强检索。<br>
◆ 采用混合个体-质心评分，融合测试患者观察、疾病级gallery证据和局部最近邻证据。<br>
在GMDB v1.1.4上对GMDB-Freq、GMDB-Rare及多图患者子集统一评估，Top-1准确率分别从38.52%升至48.82%、从19.38%升至23.79%、从46.12%升至60.94%、从18.54%升至26.71%。<br>
结果表明，推理时聚合可提升罕见遗传病面部表型检索，推动从孤立单图匹配转向多级患者和疾病证据聚合。</p></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09519">XFeat Revisited: Reproducibility and Evaluation of a Lightweight Image Matcher</a><p>本文对轻量图像匹配器XFeat开展可复现性研究，基于论文与补充材料重新实现架构，并对比重评估官方检查点与复现模型。<br>
◆ 系统揭示论文、补充材料和公开代码在主干布局、融合模块与训练损失上的实现差异，并区分重评估与复现。<br>
◆ 在MegaDepth-1500和ScanNet-1500上验证复现模型可接近甚至部分超越原检查点，支持其精度与效率权衡主张。<br>
◆ 通过架构消融发现并行关键点分支对半稠密匹配重要但增益被夸大，单跳连接具体位置证据仍不充分。<br>
◆ 复现下游任务显示单应估计结果接近，但Aachen视觉定位低于报告值，提示对未充分说明的评估细节敏感。<br>
◆ 扩展至零样本分布外与跨模态匹配，发现XFeat在部分视网膜、热红外语遥感场景有效，但严重模态偏移下性能急剧下降。</p></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06439">A Low-Latency ASIC Architecture for Real-Time Line Segment Detection</a><p>本文提出一种基于步长算法的低延迟ASIC架构，用于嵌入式视觉中的实时线段检测，实现全流水线、每周期处理一像素且延迟确定。<br>
◆ 采用寄存器行缓存与数据复用，降低访存开销和功耗。<br>
◆ 采用无乘法器MCM滤波，减少乘法资源与硬件成本。<br>
◆ 采用8类角度量化并结合类CAM关联存储器，实现单周期匹配。<br>
◆ 优化重复线段去除机制，提升检测输出质量。<br>
45nm CMOS下VGA达325 FPS、Full HD达48 FPS，功耗25.54 mW、面积0.412 mm²，125MHz时VGA达406...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.04106">LoRetta: A Foundation Model and Extensive Dataset for Global-Scale Remote Sensing Dense Image Matching</a><p>◆ 将全球尺度遥感密集匹配重构为“定位-配准”：先定位可匹配重叠与仿射几何，再在对齐框架内细化密集残差。<br>
◆ 提出LoRetta基础模型，耦合可匹配性感知的仿射定位与引导式密集配准。<br>
◆ 构建LEVIR-GM全球多时相光学匹配基准，含103K对齐和827K增强图像对，覆盖六大洲、五年、0.5至1024米分辨率，并提供原生可匹配性标签。<br>
◆ 建立兼容稀疏、半稠密和稠密匹配器的统一评估协议。<br>
◆ 在LEVIR-GM上，LoRetta的AUC达83.3%，比最强基线RoMa v2高1.6点，1和2像素PCK分别提升6.5和8.2点，推理延迟降低47.8%。<br>
◆ 宇航员到卫星、无人机到卫星地理定位实验表明其可作为可复用几何对齐器，具备良好迁移能力。</p></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.03101">Double Down on Defense: Strengthening Deep Perceptual Hashes against Evasion Attacks without Retraining</a><p>本文针对深度感知哈希在对抗扰动下易被规避匹配的问题，提出了DualShield防御框架。核心思路是在不重训练、不修改原有模型的前提下，通过匹配流程和参考图预处理两个环节增强鲁棒性。<br>
◆ 匹配时引入随机平滑机制，对扰动后的参考-查询图像对聚合决策，理论上可获得约0.3的ℓ2认证鲁棒半径，保证该范围内的查询扰动无法规避匹配。<br>
◆ 发布前对参考图像添加优化得到的、肉眼难以察觉的扰动进行&quot;硬化&quot;预处理，使后续匹配对对抗攻击天然更具抵抗力。<br>
◆ 采用即插即用设计，可与八种主流深度感知哈希及多种数据集兼容，无需访问或修改底层模型结构，显著降低各类自适应白盒、黑盒及图像变换攻击的成功率，同时保持低碰撞率。<br>
该工作表明，通过改进匹配策略和发布前图像硬化，可在不付出重训练代价的前提下有效提升深度感知哈希系统的安全性。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.08.30</td><td><a href="https://arxiv.org/pdf/2608.03423">SGFormer: Structure-Guided Transformer for Robust Local Feature Matching</a><details><summary>摘要</summary>该论文针对局部特征匹配中现有无检测器方法(如LoFTR)在大幅视角变化场景下出现的注意力发散问题,提出了一种新颖的结构引导Transformer网络SGFormer。研究发现,标准Transformer的无约束全局注意力机制会使部分高置信度匹配落在重叠区域之外,降低匹配可靠性。<br>
◆提出Triple-Structure-Attention(TSA)模块,利用网络浅层局部特征强化显著结构区域的特征表达,引导后续Transformer阶段将注意力聚焦于具有显著结构的重叠区域。<br>
◆采用半稠密的由粗到精匹配流水线,自适应地更新显著结构附近的注意力,在提升全局建模能力的同时抑制非重叠区域的干扰。<br>
◆在多个具有挑战性的摄影测量基准数据集上的实验表明,SGFormer有效缓解了注意力发散现象,显著提升了匹配精度与鲁棒性。</details></td></tr>
<tr><td>2026.08.27</td><td><a href="https://arxiv.org/pdf/2608.27181">SSMB: Self-Supervised Local Feature Detection under Motion Blur</a><details><summary>摘要</summary>针对运动模糊破坏局部结构、降低关键点重复性的问题，现有去模糊再检测流程昂贵且易引入复原伪影，回归手工关键点的方法又受限于手工检测器假设。<br>
本文提出SSMB，一种无需去模糊、无需手工检测器和外部伪标签的自监督运动模糊关键点检测器。<br>
◆ 提出局部判别增强LDE模块，在全局特征混合后恢复细粒度局部判别能力。<br>
◆ 设计两阶段训练：先在合成形状上做几何预训练以无外部检测器地获得空间判别能力，再在真实清晰-模糊图像对上做模糊感知训练。<br>
◆ 构建多组件自监督目标，联合跨域一致性、几何对齐与空间覆盖，学习模糊不变检测。<br>
在关键点检测、图像匹配、相对位姿估计和视觉定位等任务上，SSMB均达到稀疏关键点检测器的新最优，持续优于监督和自监督基线。</details></td></tr>
<tr><td>2026.08.24</td><td><a href="https://arxiv.org/pdf/2608.23012">Misanthrope: A Privacy-Preserving Keypoint Detector</a> · <a href="https://github.com/fratopa/misanthrope">代码</a><details><summary>摘要</summary>本文针对图像匹配中局部特征易受反转攻击、尤其边缘设备特征传到远程服务器时泄露隐私的问题，提出隐私保护关键点检测器Misanthrope。它通过自蒸馏训练避免在人物上检测关键点，从源头缓解反转攻击，而非事后混淆，并证明传统特征反转可用于人物检测与重识别而Misanthrope能有效缓解。<br>
◆ 提出通过自蒸馏避开人物关键点的隐私保护关键点检测器。<br>
◆ 从源头而非后处理角度缓解特征反转导致的人物隐私泄露。<br>
◆ 在被人物干扰的照片旅游与野外里程计场景中匹配性能不降反超现有最优。<br>
◆ 在IMC2021 Phototourism测试集9个场景中7个成为最佳稀疏特征提取器，并开源模型与评估脚本。</details></td></tr>
<tr><td>2026.08.23</td><td><a href="https://arxiv.org/pdf/2608.22577">CausalCache: Conditional High-Fidelity Restoration for Long-Horizon GUI Agents</a><details><summary>摘要</summary>CausalCache 针对长程 GUI 智能体在视觉上下文预算受限时难以兼顾历史保真度的问题，提出了条件保真度恢复框架：每个事件以摘要形式存储并链接归档截图，预算 B 决定哪些事件被提升为&quot;摘要+图像&quot;形式。与 Recent-B 将所有槽位分配给最近事件不同，CausalCache 跨完整轨迹重新分配预算，仅当远距事件的条件边际效用更高时才替换近期图像。方法在 OSWorld-Verified 上比纯摘要记忆提升约 13 个成功率点；在跨应用移动基准上整体提升 3.7 分，记忆关键子集提升 8.6 分，匹配对照组无显著差异。<br>
核心创新点：<br>
◆ 提出条件保真度恢复机制，根据条件边际效用跨完整轨迹动态分配视觉预算，使高保真图像资源从机械偏向近期事件转向任务相关的关键事件。<br>
◆ 设计历史门控键值适配器（HGKV），仅修改被恢复的历史图像令牌，无历史图像时完全旁路，对冻结策略影响最小。<br>
◆ 引入匹配预算对照组与按臂锚定的双重差分监督，确保预算开销相同情况下，仅真正的选择性恢复才获得增益。<br>
◆ 构建预算感知选择器，在摘要事件中自动挑选最值得恢复为高保真的目标，提升决策可解释性与效率。</details></td></tr>
<tr><td>2026.08.19</td><td><a href="https://arxiv.org/pdf/2608.18624">Evaluation of Image Matching Methods for Visual Odometry on UAVs</a><details><summary>摘要</summary>本文针对无人机在GNSS失效时的导航需求，评估图像匹配方法在视觉里程计中的表现。作者在自建合成数据集上，用向下相机搭建完整VO流程，测试近期先进图像匹配方法。结果表明，RoMa匹配器整体效果最佳，但SIFT也能超过部分近期先进方法。<br>
◆ 将多种最新图像匹配方法放入面向无人机的完整视觉里程计系统中统一评估。<br>
◆ 采用向下相机视角的自建合成数据集，聚焦GNSS拒止下的UAV位置跟踪。<br>
◆ 实证发现RoMa最优而SIFT仍具竞争力，为VO匹配器选择提供依据。</details></td></tr>
<tr><td>2026.08.12</td><td><a href="https://arxiv.org/pdf/2609.25022">NPLSD: Accelerating Line-Segment Detection on NPU Microcontrollers</a><details><summary>摘要</summary>NPLSD针对STM32N6 Neural-ART NPU与Transformer线段...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2609.26168">TRACE: Transparent Retrieval for Abstract Concept Evaluation</a><details><summary>摘要</summary>论文在十二个七巧板剪影的单轮指称任务上，比较六个现成视觉语言模型与一个不使用学习视觉表征的透明基线，追问该任务是否真需大型预训练VLM。<br>
◆ 提出透明检索基线：仅用经典SIFT关键点匹配与检索图像信号质量指数，无需学习视觉表示且可检查。<br>
◆ 在相同试次上，该基线匹配最强VLM SigLIP-large并显著优于其余五个CLIP/OpenCLIP变体，即便它额外检索了外部图像。<br>
◆ 结果表明学习到的视觉表征不是该任务瓶颈，给定检索图像后形状适配的经典相似度已足够。<br>
◆ 发现抽象落地能力在VLM间差异大，从15%到39%，说明弱点模型特定而非对比预训练固有，并在KiloGram上对CLIP泛化且逐形状难度与人类可命名性相关。<br>
最后提出以显式可检查的听者侧约定状态表示，将方法拓展至交互式多轮指称，作为未来工作。</details></td></tr>
<tr><td>2026.08.11</td><td><a href="https://arxiv.org/pdf/2608.11037">Multi-Level Evidence Aggregation for Robust Facial Phenotype Retrieval in Rare Genetic Disorder Prioritization</a><details><summary>摘要</summary>针对现有GestaltMatcher逐点比对未充分利用同一患者多图和疾病多患者证据的问题，本文提出一种推理时多级证据聚合框架，且无需修改底层GestaltMatcher-Arc编码器。<br>
◆ 在嵌入层面聚合同一患者的多张图像，形成更稳健的患者表征。<br>
◆ 构建患者加权疾病质心，以疾病级证据增强检索。<br>
◆ 采用混合个体-质心评分，融合测试患者观察、疾病级gallery证据和局部最近邻证据。<br>
在GMDB v1.1.4上对GMDB-Freq、GMDB-Rare及多图患者子集统一评估，Top-1准确率分别从38.52%升至48.82%、从19.38%升至23.79%、从46.12%升至60.94%、从18.54%升至26.71%。<br>
结果表明，推理时聚合可提升罕见遗传病面部表型检索，推动从孤立单图匹配转向多级患者和疾病证据聚合。</details></td></tr>
<tr><td>2026.08.10</td><td><a href="https://arxiv.org/pdf/2608.09519">XFeat Revisited: Reproducibility and Evaluation of a Lightweight Image Matcher</a><details><summary>摘要</summary>本文对轻量图像匹配器XFeat开展可复现性研究，基于论文与补充材料重新实现架构，并对比重评估官方检查点与复现模型。<br>
◆ 系统揭示论文、补充材料和公开代码在主干布局、融合模块与训练损失上的实现差异，并区分重评估与复现。<br>
◆ 在MegaDepth-1500和ScanNet-1500上验证复现模型可接近甚至部分超越原检查点，支持其精度与效率权衡主张。<br>
◆ 通过架构消融发现并行关键点分支对半稠密匹配重要但增益被夸大，单跳连接具体位置证据仍不充分。<br>
◆ 复现下游任务显示单应估计结果接近，但Aachen视觉定位低于报告值，提示对未充分说明的评估细节敏感。<br>
◆ 扩展至零样本分布外与跨模态匹配，发现XFeat在部分视网膜、热红外语遥感场景有效，但严重模态偏移下性能急剧下降。</details></td></tr>
<tr><td>2026.08.06</td><td><a href="https://arxiv.org/pdf/2608.06439">A Low-Latency ASIC Architecture for Real-Time Line Segment Detection</a><details><summary>摘要</summary>本文提出一种基于步长算法的低延迟ASIC架构，用于嵌入式视觉中的实时线段检测，实现全流水线、每周期处理一像素且延迟确定。<br>
◆ 采用寄存器行缓存与数据复用，降低访存开销和功耗。<br>
◆ 采用无乘法器MCM滤波，减少乘法资源与硬件成本。<br>
◆ 采用8类角度量化并结合类CAM关联存储器，实现单周期匹配。<br>
◆ 优化重复线段去除机制，提升检测输出质量。<br>
45nm CMOS下VGA达325 FPS、Full HD达48 FPS，功耗25.54 mW、面积0.412 mm²，125MHz时VGA达406...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.04106">LoRetta: A Foundation Model and Extensive Dataset for Global-Scale Remote Sensing Dense Image Matching</a><details><summary>摘要</summary>◆ 将全球尺度遥感密集匹配重构为“定位-配准”：先定位可匹配重叠与仿射几何，再在对齐框架内细化密集残差。<br>
◆ 提出LoRetta基础模型，耦合可匹配性感知的仿射定位与引导式密集配准。<br>
◆ 构建LEVIR-GM全球多时相光学匹配基准，含103K对齐和827K增强图像对，覆盖六大洲、五年、0.5至1024米分辨率，并提供原生可匹配性标签。<br>
◆ 建立兼容稀疏、半稠密和稠密匹配器的统一评估协议。<br>
◆ 在LEVIR-GM上，LoRetta的AUC达83.3%，比最强基线RoMa v2高1.6点，1和2像素PCK分别提升6.5和8.2点，推理延迟降低47.8%。<br>
◆ 宇航员到卫星、无人机到卫星地理定位实验表明其可作为可复用几何对齐器，具备良好迁移能力。</details></td></tr>
<tr><td>2026.08.04</td><td><a href="https://arxiv.org/pdf/2608.03101">Double Down on Defense: Strengthening Deep Perceptual Hashes against Evasion Attacks without Retraining</a><details><summary>摘要</summary>本文针对深度感知哈希在对抗扰动下易被规避匹配的问题，提出了DualShield防御框架。核心思路是在不重训练、不修改原有模型的前提下，通过匹配流程和参考图预处理两个环节增强鲁棒性。<br>
◆ 匹配时引入随机平滑机制，对扰动后的参考-查询图像对聚合决策，理论上可获得约0.3的ℓ2认证鲁棒半径，保证该范围内的查询扰动无法规避匹配。<br>
◆ 发布前对参考图像添加优化得到的、肉眼难以察觉的扰动进行&quot;硬化&quot;预处理，使后续匹配对对抗攻击天然更具抵抗力。<br>
◆ 采用即插即用设计，可与八种主流深度感知哈希及多种数据集兼容，无需访问或修改底层模型结构，显著降低各类自适应白盒、黑盒及图像变换攻击的成功率，同时保持低碰撞率。<br>
该工作表明，通过改进匹配策略和发布前图像硬化，可在不付出重训练代价的前提下有效提升深度感知哈希系统的安全性。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-07">2026-07 · 12 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 12 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.28796">Can Synthetic Data Overcome the Generalization Limits of AI-Based Flower and Pod Detection Across Cowpea Breeding Genotypes and Environments?</a><p>该研究针对豇豆育种中AI视觉模型在不同基因型与环境（G×E）组合下泛化能力下降的问题，系统量化了跨地点、跨季节的花朵和豆荚检测性能衰减，发现花朵检测mAP@50从76.3%降至最低50.6%，豆荚检测对分布漂移更为敏感。为规避逐一标注真实图像的高昂成本，作者提出利用程序化3D模型渲染合成图像替代人工标注的思路，但发现纯合成监督因相机成像差异存在域鸿沟。<br>
◆ 创新点一：提出域鸿沟感知的相机真实感增强策略，通过Wasserstein距离对齐真实图像统计量来度量并优化合成数据与真实域之间的分布差异。<br>
◆ 创新点二：引入线性HDR表示方法，在相同域鸿沟下比8位表示获得更大的检测性能提升，揭示了位深对域迁移增益的关键影响。<br>
◆ 创新点三：证明优化后的HDR合成数据仅需配合少量真实图像即可匹配或超越全真实数据基线的空间泛化效果，并在极低样本量下对豆荚检测收益最大。</p></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.27779">CXR-Retrieve: Compositional Text-to-Image Retrieval in Chest Radiography</a><p>本文针对胸部X光影像检索中短文本查询与现有模型目标不匹配的问题，提出CXR-Retrieve结构化基准，包含MIMIC-CXR-JPG官方测试集的5159张图像和145条文本查询，覆盖单一及联合发现、阳性与阴性表述，并以是否满足全部病理约束作为相关性标准。<br>
◆创新性地定义了组合式临床检索任务，强调查询中的连词和否定语义必须被完整满足，而非简单匹配报告措辞。<br>
◆揭示了现有视觉语言模型存在客观偏差，即只关联词面却无法处理“有肺不张且无肺炎”这类复合约束。<br>
◆提出了标签感知对比微调目标，通过吸引具有一致病理断言（含共同确认的阴性）的图像文本对，并显式排斥矛盾对，来建模临床断言方式。<br>
◆在CXR-CLIP基础上，该方法将双病理联合查询的Precision@5提升8.5个百分点，否定查询提升22.0个百分点，证明检索训练必须区分发现是否被临床断言。</p></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27194">VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion</a> · <a href="https://github.com/cvg/vidmap">代码</a><p>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.26973">Robust RPC Bundle Adjustment for Multi-Date Satellite Imagery with Season-Invariant Correspondences</a><p>针对多日期卫星影像中季节、照度等地表变化导致的跨时相匹配难题，传统基于手工特征的RPC光束法平差方法难以获得稳健的同名点。本文提出一种感知外观的RPC精修流水线，将学习驱动的局部特征匹配与全局图像描述子筛选相结合，以提升无GCP条件下多视图相对RPC精修的精度与效率。该流水线在匹配前对图像对进行兼容性筛选，再以学习特征完成对应构建，从而在异时相集合上兼顾了连接的完整性与匹配的可靠性。<br>
◆ 采用学习型局部特征匹配获取对季节变化稳健的同名点对应，解决异时相图像间传统手工特征匹配易失效的问题。<br>
◆ 引入全局图像描述子选择视觉兼容的图像对，剔除冗余和易错匹配，同时保持匹配图的整体连通性。<br>
◆ 在39至42视图的季节多样WorldView-3影像集上验证，方法在几何一致性误差和匹配耗时两方面均优于现有开源基线，使多日期卫星影像的RPC精修更加鲁棒高效。</p></td></tr>
<tr><td>2026.07.26</td><td><a href="https://arxiv.org/pdf/2607.23468">Robust 6-DoF Object Pose Tracking with Built-In Recovery under Occlusions and Rapid Object Motions</a><p>本文针对RGB-D数据下6自由度物体位姿跟踪在遮挡和快速运动场景中易失败的问题，提出了一种具有内置恢复机制的鲁棒跟踪方法。<br>
◆融合了基于学习的关键点匹配与基于优化的对齐策略，实现高效准确的位姿估计。<br>
◆设计了新颖的失败检测与恢复模块，可实时监控位姿可靠性，自动识别跟踪发散或遮挡状态。<br>
◆跟踪失败时执行全局重检测与位姿估计，并通过严格的候选验证机制确保恢复的可靠性。<br>
◆还构建了一个包含遮挡与快速运动场景的新数据集用于评估。<br>
实验结果表明，该方法在常规序列上达到state-of-the-art精度，运行时速达57.6 FPS，并在挑战性条件下展现出最鲁棒的跟踪性能。</p></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.18936">NGPS: GPS-Denied Aerial Geo-Localization and 2.5D Reconstruction via Deep Satellite Image Matching and Multi-Rate Sensor Fusion</a> · <a href="https://github.com/snktshrma/ngps_flight">代码</a><p>NGPS是一种面向高空无人机的视觉地理定位框架,无需GPS即可通过将下视图像与地理参考卫星影像进行深度特征匹配,实现绝对定位,并支持实时2.5D地理参考正射影像重建。系统在五个60至150米高度的飞行序列上达到2.94米的定位均方根误差,最差情况绝对轨迹误差为6.04米,相比单目视觉惯性里程计提升了3.5倍,且可在NVIDIA Jetson Orin NX上实时运行。<br>
主要创新点如下:<br>
◆ 提出自适应置信度加权无迹卡尔曼滤波融合机制,以RANSAC内点比率、重投影误差和匹配置信度共同调制NGPS协方差,实现可靠的传感器融合。<br>
◆ 设计基于VIO速度的预测性核提取方法,利用视觉惯性里程计速度预测卫星影像搜索区域,显著提升匹配效率与精度。<br>
◆ 构建异步多速率时间优先级队列,按时间顺序交织融合绝对位置(1-2 Hz)、VIO(10-20 Hz)和IMU(100-200 Hz)三种更新,实现高频稳定的位姿估计。<br>
◆ 结合VINS位姿图全局优化,以NGPS绝对校正作为锚点,进一步生成2.5D地理参考正射影像,拓展了系统的应用价值。</p></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.12818">Breaking Déjà Vu: Independent Auditing of Visual Place Recognition through Vision-Language Reasoning</a><p>该论文针对视觉位置识别(VPR)中阈值固定、依赖标注数据、难以应对环境变化的核心痛点，提出了视觉位置识别审计(VPR Auditing)这一新任务范式，将VPR的可靠性验证从模型内部置信度转向外部独立推理，从而避免错误闭环污染SLAM轨迹与地图。<br>
◆ 提出基于视觉语言模型(VLM)的检索后独立审计框架，对查询图像与候选图像进行联合推理验证，实现实例级判断，无需依赖特定架构的置信度、部署环境的先验知识或数据集相关的阈值。<br>
◆ 突破传统阈值调参对标注验证集的依赖，使VPR系统在缺乏地面真值的真实场景中仍能保持鲁棒，对安全关键机器人应用具有重要意义。<br>
◆ 在六个基准数据集、五种SOTA VPR方法与四种VLM上进行了系统实验，验证了方法的通用性与可迁移性。<br>
实验结果表明，该方法将召回率@1平均提升13.6%，同时将错误接受率降至12%，精度保持在95%以上，覆盖率超过75%，显著优于现有最优验证方法。</p></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06600">MiLSD: A Micro Line-Segment Detector for Resource-Constrained Devices</a><p>针对MCU级资源受限设备上线段检测的挑战，本文提出MiLSD系统，在亚兆字节内存预算内最大化检测精度，并系统研究表征方式、量化位宽与后处理策略之间的权衡关系。<br>
◆提出F-Clip线段表示方法，将线段建模为中心点结合长度与角度参数，在紧凑全卷积骨干下学习效率优于其他表示形式。<br>
◆系统对比三种输出表示与不同位宽量化方案，发现8位量化基本保持全精度性能，4位量化在角度回归上退化严重，量化感知训练仅能部分恢复。<br>
◆融合子像素解码、测试时增强与轻量级验证器等推理增强技术，将ShanghaiTech Wireframe数据集sAP10从0.25MB模型下的10.6提升至1MB预算下的24.1。<br>
◆首次绘制了嵌入式视觉系统中表征方式、量化位宽、模型容量与后处理策略多维度的精度-内存权衡全景图，为后续微小型线段检测器设计提供参考。</p></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04811">Hybrid Deep Learning for Traceability and Classification of Industrial Slate Tiles</a><p>这篇论文针对板岩瓦片工业生产中的实例重识别与产地分类问题,提出了一种轻量级混合深度学习框架,将图像匹配与分类任务统一在单一架构中。研究者构建了一个包含2610张图像、涵盖6个开采场地的板岩瓦片工业数据集,填补了该领域公开数据的空白。在实例匹配分支中,采用XFeat特征提取与LightGlue匹配头相结合,使匹配性能AUC提升15.4%。在分类分支中,通过共享并融合两个骨干网络的特征,相较标准MobileNetV3准确率提升10.9%。实验结果验证了所提方法在工业场景下对自然材料视觉变异的鲁棒性和实用性。<br>
◆ 提出统一的混合深度学习框架,将特征匹配与分类任务融合于单一架构<br>
◆ 利用XFeat与LightGlue组合实现工业级实例重识别<br>
◆ 设计双骨干特征共享与融合机制以提升分类精度<br>
◆ 构建首个板岩瓦片工业数据集(2610张图像,6个产地)</p></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03621">A Vision Based System for Guided and Collaborative Reconstruction of Fragmented Documents</a><p>本论文提出了一种基于视觉的协作式碎片文档实时重建系统,用于文化遗产保护中的破损纸质文档复原。系统采用协作机器人配合专门设计的真空吸附装置,能够轻柔精准地定位纸片,对8平方厘米的碎片实现0.57毫米的定位重复精度,有效避免对脆弱文物的损伤。该系统支持两种工作模式:人工操作结合视觉引导,以及机器人全自动定位,为使用者提供灵活的交互选择。研究者系统评估了多种局部特征匹配方法在不同文档类型、旋转缩放及破损程度下的表现,发现无检测器的SE2-LoFTR方法在受损及光学变异的档案材料上表现出最强的鲁棒性。论文的主要创新点可概括如下:<br>
◆ 设计了专用真空吸附末端执行器,使协作机器人能够安全处理易碎的纸质文物碎片,实现毫米级精确定位。<br>
◆ 构建了人机协作的双模式重建框架,支持视觉辅助手动操作与全自动重建灵活切换。<br>
◆ 系统比较了多种特征匹配算法在碎片拼接任务中的性能,验证了SE2-LoFTR对受损和光学退化文档的优越鲁棒性,为实际应用提供了方法选择依据。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2606.31077">AnyMatch: Supercharging Universal Multi-Modal Image Matching with Large-Scale Single-View Images</a><p>◆论文提出AnyMatch框架，用低成本、易获取的单视图图像生成多视角、多模态图像匹配训练数据，缓解真实大规模标注数据稀缺问题。<br>
◆方法结合单目深度估计、显式3D重投影、扩散式修复和跨模态图像翻译，同时保证外观多样性与几何一致性。<br>
◆其标注由3D重投影直接产生，避免了传统SfM-MVS流程中的误差累积，更适合训练精确匹配模型。<br>
◆AnyMatch具备强可扩展性，可通过输入图像、相机参数和视角设置控制场景多样性与匹配难度。<br>
◆基于该框架构建的Any-syn数据集显著提升LoFTR、EDM、RoMa等模型在多模态匹配基准上的泛化性和鲁棒性。</p></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2605.31597">SOCO: Benchmarking Semantic Object Correspondence in Vision Foundation Models</a><p>本文提出SOCO基准，旨在解决视觉基础模型中结构化对象理解评估协议不一致和部件级监督有限的问题。<br>
◆构建了包含对应类型分类法的语义对象对应基准，在100个类别和超百万对应对上提供一致且具功能意义的关键点标注。<br>
◆引入关键点语言描述，支持对大型视觉语言模型细粒度部件级理解能力的系统评估。<br>
◆揭示视觉骨干网络虽编码强语义结构，但跨类别迁移对应能力差且仅部分捕获部件位置。<br>
◆发现大视觉语言模型擅长文本提示定位但视觉参考跨图匹配较弱，暴露语言接地与视觉对应间的鸿沟。<br>
◆证明对应性能比ImageNet分类性能更能强有力地预测分割、跟踪及3D检测等密集下游任务的表现。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.28796">Can Synthetic Data Overcome the Generalization Limits of AI-Based Flower and Pod Detection Across Cowpea Breeding Genotypes and Environments?</a><details><summary>摘要</summary>该研究针对豇豆育种中AI视觉模型在不同基因型与环境（G×E）组合下泛化能力下降的问题，系统量化了跨地点、跨季节的花朵和豆荚检测性能衰减，发现花朵检测mAP@50从76.3%降至最低50.6%，豆荚检测对分布漂移更为敏感。为规避逐一标注真实图像的高昂成本，作者提出利用程序化3D模型渲染合成图像替代人工标注的思路，但发现纯合成监督因相机成像差异存在域鸿沟。<br>
◆ 创新点一：提出域鸿沟感知的相机真实感增强策略，通过Wasserstein距离对齐真实图像统计量来度量并优化合成数据与真实域之间的分布差异。<br>
◆ 创新点二：引入线性HDR表示方法，在相同域鸿沟下比8位表示获得更大的检测性能提升，揭示了位深对域迁移增益的关键影响。<br>
◆ 创新点三：证明优化后的HDR合成数据仅需配合少量真实图像即可匹配或超越全真实数据基线的空间泛化效果，并在极低样本量下对豆荚检测收益最大。</details></td></tr>
<tr><td>2026.07.30</td><td><a href="https://arxiv.org/pdf/2607.27779">CXR-Retrieve: Compositional Text-to-Image Retrieval in Chest Radiography</a><details><summary>摘要</summary>本文针对胸部X光影像检索中短文本查询与现有模型目标不匹配的问题，提出CXR-Retrieve结构化基准，包含MIMIC-CXR-JPG官方测试集的5159张图像和145条文本查询，覆盖单一及联合发现、阳性与阴性表述，并以是否满足全部病理约束作为相关性标准。<br>
◆创新性地定义了组合式临床检索任务，强调查询中的连词和否定语义必须被完整满足，而非简单匹配报告措辞。<br>
◆揭示了现有视觉语言模型存在客观偏差，即只关联词面却无法处理“有肺不张且无肺炎”这类复合约束。<br>
◆提出了标签感知对比微调目标，通过吸引具有一致病理断言（含共同确认的阴性）的图像文本对，并显式排斥矛盾对，来建模临床断言方式。<br>
◆在CXR-CLIP基础上，该方法将双病理联合查询的Precision@5提升8.5个百分点，否定查询提升22.0个百分点，证明检索训练必须区分发现是否被临床断言。</details></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.27194">VidMap: Exploiting Temporal Structure for Video-Based Structure-from-Motion</a> · <a href="https://github.com/cvg/vidmap">代码</a><details><summary>摘要</summary>◆ 中文摘要生成失败，请检查 API 配置后重新运行...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.07.29</td><td><a href="https://arxiv.org/pdf/2607.26973">Robust RPC Bundle Adjustment for Multi-Date Satellite Imagery with Season-Invariant Correspondences</a><details><summary>摘要</summary>针对多日期卫星影像中季节、照度等地表变化导致的跨时相匹配难题，传统基于手工特征的RPC光束法平差方法难以获得稳健的同名点。本文提出一种感知外观的RPC精修流水线，将学习驱动的局部特征匹配与全局图像描述子筛选相结合，以提升无GCP条件下多视图相对RPC精修的精度与效率。该流水线在匹配前对图像对进行兼容性筛选，再以学习特征完成对应构建，从而在异时相集合上兼顾了连接的完整性与匹配的可靠性。<br>
◆ 采用学习型局部特征匹配获取对季节变化稳健的同名点对应，解决异时相图像间传统手工特征匹配易失效的问题。<br>
◆ 引入全局图像描述子选择视觉兼容的图像对，剔除冗余和易错匹配，同时保持匹配图的整体连通性。<br>
◆ 在39至42视图的季节多样WorldView-3影像集上验证，方法在几何一致性误差和匹配耗时两方面均优于现有开源基线，使多日期卫星影像的RPC精修更加鲁棒高效。</details></td></tr>
<tr><td>2026.07.26</td><td><a href="https://arxiv.org/pdf/2607.23468">Robust 6-DoF Object Pose Tracking with Built-In Recovery under Occlusions and Rapid Object Motions</a><details><summary>摘要</summary>本文针对RGB-D数据下6自由度物体位姿跟踪在遮挡和快速运动场景中易失败的问题，提出了一种具有内置恢复机制的鲁棒跟踪方法。<br>
◆融合了基于学习的关键点匹配与基于优化的对齐策略，实现高效准确的位姿估计。<br>
◆设计了新颖的失败检测与恢复模块，可实时监控位姿可靠性，自动识别跟踪发散或遮挡状态。<br>
◆跟踪失败时执行全局重检测与位姿估计，并通过严格的候选验证机制确保恢复的可靠性。<br>
◆还构建了一个包含遮挡与快速运动场景的新数据集用于评估。<br>
实验结果表明，该方法在常规序列上达到state-of-the-art精度，运行时速达57.6 FPS，并在挑战性条件下展现出最鲁棒的跟踪性能。</details></td></tr>
<tr><td>2026.07.21</td><td><a href="https://arxiv.org/pdf/2607.18936">NGPS: GPS-Denied Aerial Geo-Localization and 2.5D Reconstruction via Deep Satellite Image Matching and Multi-Rate Sensor Fusion</a> · <a href="https://github.com/snktshrma/ngps_flight">代码</a><details><summary>摘要</summary>NGPS是一种面向高空无人机的视觉地理定位框架,无需GPS即可通过将下视图像与地理参考卫星影像进行深度特征匹配,实现绝对定位,并支持实时2.5D地理参考正射影像重建。系统在五个60至150米高度的飞行序列上达到2.94米的定位均方根误差,最差情况绝对轨迹误差为6.04米,相比单目视觉惯性里程计提升了3.5倍,且可在NVIDIA Jetson Orin NX上实时运行。<br>
主要创新点如下:<br>
◆ 提出自适应置信度加权无迹卡尔曼滤波融合机制,以RANSAC内点比率、重投影误差和匹配置信度共同调制NGPS协方差,实现可靠的传感器融合。<br>
◆ 设计基于VIO速度的预测性核提取方法,利用视觉惯性里程计速度预测卫星影像搜索区域,显著提升匹配效率与精度。<br>
◆ 构建异步多速率时间优先级队列,按时间顺序交织融合绝对位置(1-2 Hz)、VIO(10-20 Hz)和IMU(100-200 Hz)三种更新,实现高频稳定的位姿估计。<br>
◆ 结合VINS位姿图全局优化,以NGPS绝对校正作为锚点,进一步生成2.5D地理参考正射影像,拓展了系统的应用价值。</details></td></tr>
<tr><td>2026.07.15</td><td><a href="https://arxiv.org/pdf/2607.12818">Breaking Déjà Vu: Independent Auditing of Visual Place Recognition through Vision-Language Reasoning</a><details><summary>摘要</summary>该论文针对视觉位置识别(VPR)中阈值固定、依赖标注数据、难以应对环境变化的核心痛点，提出了视觉位置识别审计(VPR Auditing)这一新任务范式，将VPR的可靠性验证从模型内部置信度转向外部独立推理，从而避免错误闭环污染SLAM轨迹与地图。<br>
◆ 提出基于视觉语言模型(VLM)的检索后独立审计框架，对查询图像与候选图像进行联合推理验证，实现实例级判断，无需依赖特定架构的置信度、部署环境的先验知识或数据集相关的阈值。<br>
◆ 突破传统阈值调参对标注验证集的依赖，使VPR系统在缺乏地面真值的真实场景中仍能保持鲁棒，对安全关键机器人应用具有重要意义。<br>
◆ 在六个基准数据集、五种SOTA VPR方法与四种VLM上进行了系统实验，验证了方法的通用性与可迁移性。<br>
实验结果表明，该方法将召回率@1平均提升13.6%，同时将错误接受率降至12%，精度保持在95%以上，覆盖率超过75%，显著优于现有最优验证方法。</details></td></tr>
<tr><td>2026.07.07</td><td><a href="https://arxiv.org/pdf/2607.06600">MiLSD: A Micro Line-Segment Detector for Resource-Constrained Devices</a><details><summary>摘要</summary>针对MCU级资源受限设备上线段检测的挑战，本文提出MiLSD系统，在亚兆字节内存预算内最大化检测精度，并系统研究表征方式、量化位宽与后处理策略之间的权衡关系。<br>
◆提出F-Clip线段表示方法，将线段建模为中心点结合长度与角度参数，在紧凑全卷积骨干下学习效率优于其他表示形式。<br>
◆系统对比三种输出表示与不同位宽量化方案，发现8位量化基本保持全精度性能，4位量化在角度回归上退化严重，量化感知训练仅能部分恢复。<br>
◆融合子像素解码、测试时增强与轻量级验证器等推理增强技术，将ShanghaiTech Wireframe数据集sAP10从0.25MB模型下的10.6提升至1MB预算下的24.1。<br>
◆首次绘制了嵌入式视觉系统中表征方式、量化位宽、模型容量与后处理策略多维度的精度-内存权衡全景图，为后续微小型线段检测器设计提供参考。</details></td></tr>
<tr><td>2026.07.06</td><td><a href="https://arxiv.org/pdf/2607.04811">Hybrid Deep Learning for Traceability and Classification of Industrial Slate Tiles</a><details><summary>摘要</summary>这篇论文针对板岩瓦片工业生产中的实例重识别与产地分类问题,提出了一种轻量级混合深度学习框架,将图像匹配与分类任务统一在单一架构中。研究者构建了一个包含2610张图像、涵盖6个开采场地的板岩瓦片工业数据集,填补了该领域公开数据的空白。在实例匹配分支中,采用XFeat特征提取与LightGlue匹配头相结合,使匹配性能AUC提升15.4%。在分类分支中,通过共享并融合两个骨干网络的特征,相较标准MobileNetV3准确率提升10.9%。实验结果验证了所提方法在工业场景下对自然材料视觉变异的鲁棒性和实用性。<br>
◆ 提出统一的混合深度学习框架,将特征匹配与分类任务融合于单一架构<br>
◆ 利用XFeat与LightGlue组合实现工业级实例重识别<br>
◆ 设计双骨干特征共享与融合机制以提升分类精度<br>
◆ 构建首个板岩瓦片工业数据集(2610张图像,6个产地)</details></td></tr>
<tr><td>2026.07.03</td><td><a href="https://arxiv.org/pdf/2607.03621">A Vision Based System for Guided and Collaborative Reconstruction of Fragmented Documents</a><details><summary>摘要</summary>本论文提出了一种基于视觉的协作式碎片文档实时重建系统,用于文化遗产保护中的破损纸质文档复原。系统采用协作机器人配合专门设计的真空吸附装置,能够轻柔精准地定位纸片,对8平方厘米的碎片实现0.57毫米的定位重复精度,有效避免对脆弱文物的损伤。该系统支持两种工作模式:人工操作结合视觉引导,以及机器人全自动定位,为使用者提供灵活的交互选择。研究者系统评估了多种局部特征匹配方法在不同文档类型、旋转缩放及破损程度下的表现,发现无检测器的SE2-LoFTR方法在受损及光学变异的档案材料上表现出最强的鲁棒性。论文的主要创新点可概括如下:<br>
◆ 设计了专用真空吸附末端执行器,使协作机器人能够安全处理易碎的纸质文物碎片,实现毫米级精确定位。<br>
◆ 构建了人机协作的双模式重建框架,支持视觉辅助手动操作与全自动重建灵活切换。<br>
◆ 系统比较了多种特征匹配算法在碎片拼接任务中的性能,验证了SE2-LoFTR对受损和光学退化文档的优越鲁棒性,为实际应用提供了方法选择依据。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2606.31077">AnyMatch: Supercharging Universal Multi-Modal Image Matching with Large-Scale Single-View Images</a><details><summary>摘要</summary>◆论文提出AnyMatch框架，用低成本、易获取的单视图图像生成多视角、多模态图像匹配训练数据，缓解真实大规模标注数据稀缺问题。<br>
◆方法结合单目深度估计、显式3D重投影、扩散式修复和跨模态图像翻译，同时保证外观多样性与几何一致性。<br>
◆其标注由3D重投影直接产生，避免了传统SfM-MVS流程中的误差累积，更适合训练精确匹配模型。<br>
◆AnyMatch具备强可扩展性，可通过输入图像、相机参数和视角设置控制场景多样性与匹配难度。<br>
◆基于该框架构建的Any-syn数据集显著提升LoFTR、EDM、RoMa等模型在多模态匹配基准上的泛化性和鲁棒性。</details></td></tr>
<tr><td>2026.07.01</td><td><a href="https://arxiv.org/pdf/2605.31597">SOCO: Benchmarking Semantic Object Correspondence in Vision Foundation Models</a><details><summary>摘要</summary>本文提出SOCO基准，旨在解决视觉基础模型中结构化对象理解评估协议不一致和部件级监督有限的问题。<br>
◆构建了包含对应类型分类法的语义对象对应基准，在100个类别和超百万对应对上提供一致且具功能意义的关键点标注。<br>
◆引入关键点语言描述，支持对大型视觉语言模型细粒度部件级理解能力的系统评估。<br>
◆揭示视觉骨干网络虽编码强语义结构，但跨类别迁移对应能力差且仅部分捕获部件位置。<br>
◆发现大视觉语言模型擅长文本提示定位但视觉参考跨图匹配较弱，暴露语言接地与视觉对应间的鸿沟。<br>
◆证明对应性能比ImageNet分类性能更能强有力地预测分割、跟踪及3D检测等密集下游任务的表现。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-06">2026-06 · 6 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 6 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.29697">MF-UAVPose6D: A Model-Free Monocular 6-DoF Pose Estimation Framework for Fixed-Wing UAVs</a><p>◆ 提出MF-UAVPose6D，一个面向固定翼无人机的无模型单目6-DoF位姿估计框架，推理时仅需RGB图像和相机内参，无需CAD模型或关键点先验。<br>
◆ 通过热图引导的中心定位获得稳定目标锚点，提升非合作目标在复杂视角和远距离条件下的检测与定位可靠性。<br>
◆ 设计Perspective-Aware Module建模观测射线先验，使网络更好理解单目成像中的透视几何关系。<br>
◆ 引入Dynamic Topological Sampling，补充机翼、机身、尾翼等弱结构线索，增强对固定翼外形拓扑的利用。<br>
◆ 采用平移与旋转解耦的位姿解码机制，并构建FW-UAV6DPose合成数据集；实验表明该方法在旋转估计、深度恢复和整体位姿评估上兼具精度、效率与鲁棒性。</p></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28568">KM-Speaker: Keypoint-Based Style Control for High-Quality Speech-Driven 3D Facial Animation and Dialogue Localization</a><p>◆ KM-Speaker提出一种基于关键点条件的流式生成框架，用参考表演同时实现全局风格引导和逐帧级表情控制。<br>
◆ 该方法面向高质量语音驱动3D面部动画，解决现有可控模型依赖低质量野外数据而损害真实感的问题。<br>
◆ 论文设计了解耦策略，将音频驱动的唇部运动与关键点驱动的上半脸动态分离，提升唇同步与表情控制精度。<br>
◆ 通过全局风格上下文保持机制，模型能在细粒度控制下维持完整面部表现的一致性和连贯性。<br>
◆ 实验表明，KM-Speaker在数据受限场景下仍优于现有方法，尤其在唇同步、风格遵循和对话本地化的时序表情匹配方面表现突出。</p></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.22856">G-MASt3R-SfM: Graph-based View Pruning and Multi-stage Optimization for Robust SfM</a><p>G-MASt3R-SfM是针对多视图三维重建中运动恢复结构（SfM）任务提出的新型鲁棒性增强方法。该工作指出了现有MASt3R-SfM的关键缺陷：MASt3R匹配在非重叠图像对之间容易产生错误对应关系，直接用于优化会显著降低位姿估计精度。为此，论文提出了两个核心创新模块。<br>
◆ 图视角剪枝（GVP）模块：基于匹配置信度构建场景图，通过几何一致性对外视（outlier view）进行剪枝，有效过滤不可靠的图像对。<br>
◆ 多阶段优化（MSO）模块：采用由局部一致性逐步扩展到全局一致性的渐进式策略，对相机参数进行分层细化优化。<br>
在ETH3D数据集上的实验表明，该方法在相机位姿估计和三维重建两项任务上均达到了当前最优精度，能够有效抑制异常匹配带来的噪声干扰。整体而言，该工作通过图结构剪枝与多阶段优化的结合，显著提升了基于深度匹配的SfM管线在复杂场景下的鲁棒性。</p></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20199">Evaluation of Image Matching for Art Skills Assessment</a><p>◆本文提出一种基于图像匹配的绘画技能评估方法，通过比较手绘作品与原始模板的相似度来量化绘画水平。<br>
◆研究将计算机视觉用于替代传统人工评估，降低了评估过程的复杂性和主观性。<br>
◆论文实现并对比了SIFT特征匹配与孪生网络两类图像相似度方法。<br>
◆实验结果表明，利用图像相似度评估艺术技能是可行的，能够反映绘画与模板之间的差异。<br>
◆关键发现是SIFT关键点匹配在该任务中表现更有效，更适合用于检测和衡量绘画技能。</p></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2606.12671">SalArt-VQA: Diagnosing Whether VLMs Understand Salient Artifacts in Generated Images</a><p>这篇论文针对视觉语言模型(VLMs)在AI生成图像伪影检测中的细粒度理解能力进行了诊断性研究。作者指出,尽管VLMs在图像级伪影检测上表现良好,但其判断可能依赖错误的视觉线索或区域,导致正确结论背后隐藏着推理失败。为此,论文构建了SalArt-VQA基准,包含950张图像和3681道人工标注的多项选择题,覆盖伪影图像、真实参考图像和配对生成参考图像,从存在性检测、语义定位、空间定位和证据支撑的缺陷识别四个维度系统评估模型。对20个VLMs的测试揭示,最强模型虽达到99.37%的检测召回率,但仅在53.26%的图像上同时答对四类问题,且模型存在敏感性与校准之间的权衡。<br>
◆ 提出首个面向AI生成图像显著伪影细粒度理解的诊断性基准SalArt-VQA,填补了仅依赖图像级检测准确率所掩盖的评估盲区。<br>
◆ 设计四类对齐问题(存在性检测、语义定位、空间定位、证据支撑的缺陷识别),系统检验VLMs的伪影判断是否建立在局部视觉证据之上。<br>
◆ 引入伪影图像、真实参考图像和配对生成参考图像三类对照划分,可定量评估模型在无伪影场景下的校准能力与拒答行为。<br>
◆ 揭示了VLMs普遍存在的敏感性-校准权衡现象:敏感模型易做出无依据的伪影声明,保守模型则通过漏检来规避误报。<br>
◆ 实验证明高检测准确率并不等同于具备扎实的伪影理解能力,为后续模型改进指明方向。</p></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03406">SAMatcher: Co-Visibility Modeling with Segment Anything for Robust Feature Matching</a><p>SAMatcher提出了一种将特征匹配问题重新建模为共可见性建模的框架,旨在解决传统方法在像素或图像块层面缺乏对跨视图共可见区域显式建模的不足。该方法利用Segment Anything Model作为骨干网络,首先预测跨视图共可见区域的掩码和边界框作为结构化先验,在此基础上进行对应关系估计。<br>
◆ 首次将特征匹配重新定义为共可见性建模任务,通过预测共可见掩码和边界框提供结构化先验。<br>
◆ 在SAM基础上设计对称跨视图交互机制,实现双向特征交换与跨视图语义对齐。<br>
◆ 提出统一的监督方案,联合优化掩码预测、边界框回归以及掩码-框一致性约束。<br>
◆ 在大视角和大尺度变化等挑战性场景下显著优于现有匹配流水线。<br>
◆ 证明原本面向单图分割的基础模型可有效扩展到多视图对应推理,为图像匹配的结构化表示学习提供了新视角。</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.06.29</td><td><a href="https://arxiv.org/pdf/2606.29697">MF-UAVPose6D: A Model-Free Monocular 6-DoF Pose Estimation Framework for Fixed-Wing UAVs</a><details><summary>摘要</summary>◆ 提出MF-UAVPose6D，一个面向固定翼无人机的无模型单目6-DoF位姿估计框架，推理时仅需RGB图像和相机内参，无需CAD模型或关键点先验。<br>
◆ 通过热图引导的中心定位获得稳定目标锚点，提升非合作目标在复杂视角和远距离条件下的检测与定位可靠性。<br>
◆ 设计Perspective-Aware Module建模观测射线先验，使网络更好理解单目成像中的透视几何关系。<br>
◆ 引入Dynamic Topological Sampling，补充机翼、机身、尾翼等弱结构线索，增强对固定翼外形拓扑的利用。<br>
◆ 采用平移与旋转解耦的位姿解码机制，并构建FW-UAV6DPose合成数据集；实验表明该方法在旋转估计、深度恢复和整体位姿评估上兼具精度、效率与鲁棒性。</details></td></tr>
<tr><td>2026.06.26</td><td><a href="https://arxiv.org/pdf/2606.28568">KM-Speaker: Keypoint-Based Style Control for High-Quality Speech-Driven 3D Facial Animation and Dialogue Localization</a><details><summary>摘要</summary>◆ KM-Speaker提出一种基于关键点条件的流式生成框架，用参考表演同时实现全局风格引导和逐帧级表情控制。<br>
◆ 该方法面向高质量语音驱动3D面部动画，解决现有可控模型依赖低质量野外数据而损害真实感的问题。<br>
◆ 论文设计了解耦策略，将音频驱动的唇部运动与关键点驱动的上半脸动态分离，提升唇同步与表情控制精度。<br>
◆ 通过全局风格上下文保持机制，模型能在细粒度控制下维持完整面部表现的一致性和连贯性。<br>
◆ 实验表明，KM-Speaker在数据受限场景下仍优于现有方法，尤其在唇同步、风格遵循和对话本地化的时序表情匹配方面表现突出。</details></td></tr>
<tr><td>2026.06.22</td><td><a href="https://arxiv.org/pdf/2606.22856">G-MASt3R-SfM: Graph-based View Pruning and Multi-stage Optimization for Robust SfM</a><details><summary>摘要</summary>G-MASt3R-SfM是针对多视图三维重建中运动恢复结构（SfM）任务提出的新型鲁棒性增强方法。该工作指出了现有MASt3R-SfM的关键缺陷：MASt3R匹配在非重叠图像对之间容易产生错误对应关系，直接用于优化会显著降低位姿估计精度。为此，论文提出了两个核心创新模块。<br>
◆ 图视角剪枝（GVP）模块：基于匹配置信度构建场景图，通过几何一致性对外视（outlier view）进行剪枝，有效过滤不可靠的图像对。<br>
◆ 多阶段优化（MSO）模块：采用由局部一致性逐步扩展到全局一致性的渐进式策略，对相机参数进行分层细化优化。<br>
在ETH3D数据集上的实验表明，该方法在相机位姿估计和三维重建两项任务上均达到了当前最优精度，能够有效抑制异常匹配带来的噪声干扰。整体而言，该工作通过图结构剪枝与多阶段优化的结合，显著提升了基于深度匹配的SfM管线在复杂场景下的鲁棒性。</details></td></tr>
<tr><td>2026.06.18</td><td><a href="https://arxiv.org/pdf/2606.20199">Evaluation of Image Matching for Art Skills Assessment</a><details><summary>摘要</summary>◆本文提出一种基于图像匹配的绘画技能评估方法，通过比较手绘作品与原始模板的相似度来量化绘画水平。<br>
◆研究将计算机视觉用于替代传统人工评估，降低了评估过程的复杂性和主观性。<br>
◆论文实现并对比了SIFT特征匹配与孪生网络两类图像相似度方法。<br>
◆实验结果表明，利用图像相似度评估艺术技能是可行的，能够反映绘画与模板之间的差异。<br>
◆关键发现是SIFT关键点匹配在该任务中表现更有效，更适合用于检测和衡量绘画技能。</details></td></tr>
<tr><td>2026.06.10</td><td><a href="https://arxiv.org/pdf/2606.12671">SalArt-VQA: Diagnosing Whether VLMs Understand Salient Artifacts in Generated Images</a><details><summary>摘要</summary>这篇论文针对视觉语言模型(VLMs)在AI生成图像伪影检测中的细粒度理解能力进行了诊断性研究。作者指出,尽管VLMs在图像级伪影检测上表现良好,但其判断可能依赖错误的视觉线索或区域,导致正确结论背后隐藏着推理失败。为此,论文构建了SalArt-VQA基准,包含950张图像和3681道人工标注的多项选择题,覆盖伪影图像、真实参考图像和配对生成参考图像,从存在性检测、语义定位、空间定位和证据支撑的缺陷识别四个维度系统评估模型。对20个VLMs的测试揭示,最强模型虽达到99.37%的检测召回率,但仅在53.26%的图像上同时答对四类问题,且模型存在敏感性与校准之间的权衡。<br>
◆ 提出首个面向AI生成图像显著伪影细粒度理解的诊断性基准SalArt-VQA,填补了仅依赖图像级检测准确率所掩盖的评估盲区。<br>
◆ 设计四类对齐问题(存在性检测、语义定位、空间定位、证据支撑的缺陷识别),系统检验VLMs的伪影判断是否建立在局部视觉证据之上。<br>
◆ 引入伪影图像、真实参考图像和配对生成参考图像三类对照划分,可定量评估模型在无伪影场景下的校准能力与拒答行为。<br>
◆ 揭示了VLMs普遍存在的敏感性-校准权衡现象:敏感模型易做出无依据的伪影声明,保守模型则通过漏检来规避误报。<br>
◆ 实验证明高检测准确率并不等同于具备扎实的伪影理解能力,为后续模型改进指明方向。</details></td></tr>
<tr><td>2026.06.02</td><td><a href="https://arxiv.org/pdf/2606.03406">SAMatcher: Co-Visibility Modeling with Segment Anything for Robust Feature Matching</a><details><summary>摘要</summary>SAMatcher提出了一种将特征匹配问题重新建模为共可见性建模的框架,旨在解决传统方法在像素或图像块层面缺乏对跨视图共可见区域显式建模的不足。该方法利用Segment Anything Model作为骨干网络,首先预测跨视图共可见区域的掩码和边界框作为结构化先验,在此基础上进行对应关系估计。<br>
◆ 首次将特征匹配重新定义为共可见性建模任务,通过预测共可见掩码和边界框提供结构化先验。<br>
◆ 在SAM基础上设计对称跨视图交互机制,实现双向特征交换与跨视图语义对齐。<br>
◆ 提出统一的监督方案,联合优化掩码预测、边界框回归以及掩码-框一致性约束。<br>
◆ 在大视角和大尺度变化等挑战性场景下显著优于现有匹配流水线。<br>
◆ 证明原本面向单图分割的基础模型可有效扩展到多视图对应推理,为图像匹配的结构化表示学习提供了新视角。</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)

<h2 id="m-2026-05">2026-05 · 8 篇</h2>

<details>
<summary><strong>展开本月摘要</strong> · 8 篇</summary>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00709">BEVIO: Efficient Bird&#x27;s-Eye-View based Sparse-Update Visual-Inertial Odometry for Lunar Day-Night Navigation</a><p>本文针对月球漫游车计算资源受限及昼夜自带光源下特征关联困难的挑战，提出了基于鸟瞰图的稀疏更新视觉惯性里程计BEVIO。<br>
◆提出基于鸟瞰图的图像匹配方案，有效增强了对更大帧间运动的鲁棒性。<br>
◆在显著视觉外观变化下实现了更可靠的特征匹配，克服了夜间自带光源照明的干扰。<br>
◆支持在极稀疏视觉更新率下进行可靠的里程计估计，大幅降低了对计算资源和功耗的依赖。<br>
通过高保真月球仿真和半比例漫游车在真实环境中的长期昼夜部署实验，验证了该方法在低至0.25赫兹更新频率下仍能实现可靠的昼夜导航。</p></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2604.20650">MAPRPose: Mask-Aware Proposal and Amodal Refinement for Multi-Object 6D Pose Estimation</a><p>本文针对杂乱场景中严重遮挡和噪声导致的6D姿态估计难题，提出了MAPRPose两阶段框架。<br>
◆在姿态提案阶段，将2D对应关系提升至3D空间建立可靠关键点匹配，基于对应级评分生成几何一致的姿态假设选出Top-K候选。<br>
◆在细化阶段引入AMPR模块，通过重建完整物体几何与动态调整ROI，有效缓解重度遮挡下的定位误差和空间错位。<br>
◆设计GPU加速的RGB-XYZ重投影机制，在张量化渲染比较管线中实现单次前向传播同步细化所有姿态假设。<br>
该方法在BOP基准上取得76.5%的最优平均召回率，精度超越FoundationPose 3.1%，且多目标推理速度提升43倍。</p></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.24111">MASt3R-Nav: WayPixel Navigation in Relative 3D Maps</a><p>该论文提出了一种用于视觉导航的新型地图表示方法MASt3R-Nav，核心思想是在像素相对连通性的基础上构建地图，既保留了几何精度，又无需全局几何一致性。地图由图像序列通过像素对应关系在相对3D坐标系中构建，并将其转化为像素级图结构用于全局路径规划。<br>
◆ 提出像素相对连通性的新型地图表示，融合了几何精度与拓扑灵活性，摆脱了全局一致性约束<br>
◆ 构建WayPixel Costmap代价地图，通过对图像内像素连通性的近似与稀疏化实现高效全局规划<br>
◆ 设计基于该密集代价地图条件化的控制器，预测轨迹推演，实验证明优于图像级和物体级条件变量<br>
◆ 在四类仿真导航任务及真实场景中验证，展示了高度通用的导航能力...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.10204">3DReflecNet: A Large-Scale Dataset for 3D Reconstruction of Reflective, Transparent, and Low-Texture Objects</a><p>3DReflecNet是一个针对反射、透明和低纹理物体三维重建的大规模混合数据集，总数据量超过22 TB，旨在解决现有数据集主要关注漫反射物体而无法评估真实复杂材质性能的局限。该数据集包含超过12万条基于物理渲染生成的合成实例（涵盖12,000多个形状）以及超过1,000个使用消费级设备采集的真实物体，合计超过700万帧多视角图像，涵盖多样材质、复杂光照和丰富几何形态。<br>
◆ 提出首个大规模面向反射、透明和低纹理物体的3D重建数据集，系统弥补了现有基准在非漫反射材质评估上的空白。<br>
◆ 形状来源兼具真实物体与基于扩散模型从LLM合成2D图像生成的虚拟物体，显著扩展了几何多样性。<br>
◆ 设计了涵盖图像匹配、运动恢复结构、新视角合成、反射去除和重光照五大核心任务的统一评测基准。<br>
◆ 通过大量实验证明当前最先进方法在上述任务中精度显著下降，揭示了3D视觉模型在复杂材质下的鲁棒性不足。</p></td></tr>
<tr><td>2026.05.06</td><td><a href="https://arxiv.org/pdf/2605.05411">Creative Robot Tool Use by Counterfactual Reasoning</a><p>◆ We propose a causal reasoning framework for creative robot tool use where a suitable tool for a task is correctly identified for use beyond its primary objectives.<br>
◆ The proposed framework first discovers the causal relationships between the tool and the task by conducting simulated experiments in a dynamics model.<br>
◆ We decouple the causal discovery problem into two complementary components: VLM-based feature suggestion and counterfactual tool generation via targeted geometric and physical feature perturbations.</p></td></tr>
<tr><td>2026.05.02</td><td><a href="https://arxiv.org/pdf/2605.01296">SIFT-VTON: Geometric Correspondence Supervision on Cross-Attention for Virtual Try-On</a> · <a href="https://github.com/takesukeDS/SIFT-VTON">代码</a><p>◆ Diffusion-based virtual try-on methods achieve photorealistic synthesis through cross-attention mechanisms that transfer garment features to target body regions.<br>
◆ However, these approaches rely on implicit learning of spatial correspondences, struggling to preserve fine details such as text and illustrations.<br>
◆ We propose a novel approach, which we call SIFT-VTON, that utilizes SIFT keypoint matching to provide explicit geometric guidance for diffusion-based virtual try-on.</p></td></tr>
<tr><td>2026.05.01</td><td><a href="https://arxiv.org/pdf/2605.00703">TrueEBSD in MTEX: automatic image matching for correlative microscopy applications</a><p>TrueEBSD是一款开源的MATLAB程序，用于实现EBSD图与其他图像之间的自动空间对齐与畸变校正。本文将TrueEBSD重新实现为成熟的EBSD分析工具箱MTEX的附加模块，实现了两种工具的无缝集成。该方法使EBSD取向图能够与SEM等其他成像模式的数据进行关联分析，并借助MTEX的强大功能进行后续处理。论文通过两个应用案例验证了其价值：一是在WC-Co复合材料中实现Co相分数和WC连续性的定量测量，二是在铜多晶体中评估不同晶界对孔洞形成的相对敏感性。结果表明，EBSD与SEM数据的融合分析能够获得单独处理任何一方数据都无法实现的定量晶体学结果。<br>
创新点：<br>
◆ 将TrueEBSD重新封装为MTEX附加组件，提供自动图像匹配与空间畸变校正功能<br>
◆ 构建EBSD与多模态成像数据的关联分析框架，显著拓展了定量晶体学测量能力<br>
◆ 在WC-Co复合材料中精确测定Co相含量与WC连续性<br>
◆ 在铜多晶体中定量评估不同晶界对孔洞形成的相对敏感性...[摘要不完整，待更新]</p></td></tr>
<tr><td>2026.05.01</td><td><a href="https://arxiv.org/pdf/2604.10217">Are Pretrained Image Matchers Good Enough for SAR-Optical Satellite Registration?</a><p>◆ Cross-modal optical-SAR (Synthetic Aperture Radar) registration is a bottleneck for disaster-response via remote sensing, yet modern image matchers are developed and benchmarked almost exclusively on natural-image domains.<br>
◆ We evaluate twenty-four pretrained matcher families--in a zero-shot setting with no fine-tuning or domain adaptation on satellite or SAR data--on SpaceNet9 and two additional cross-modal benchmarks under a deterministic protocol with tiled large-image inference, robust geometric filtering, and tie-point-grounded metrics.<br>
◆ Our results reveal asymmetric transfer--matchers with explicit cross-modal training do not uniformly outperform those without it.</p></td></tr>
</tbody>
</table>

</details>

<table>
<thead><tr><th>日期</th><th>论文</th></tr></thead>
<tbody>
<tr><td>2026.05.30</td><td><a href="https://arxiv.org/pdf/2606.00709">BEVIO: Efficient Bird&#x27;s-Eye-View based Sparse-Update Visual-Inertial Odometry for Lunar Day-Night Navigation</a><details><summary>摘要</summary>本文针对月球漫游车计算资源受限及昼夜自带光源下特征关联困难的挑战，提出了基于鸟瞰图的稀疏更新视觉惯性里程计BEVIO。<br>
◆提出基于鸟瞰图的图像匹配方案，有效增强了对更大帧间运动的鲁棒性。<br>
◆在显著视觉外观变化下实现了更可靠的特征匹配，克服了夜间自带光源照明的干扰。<br>
◆支持在极稀疏视觉更新率下进行可靠的里程计估计，大幅降低了对计算资源和功耗的依赖。<br>
通过高保真月球仿真和半比例漫游车在真实环境中的长期昼夜部署实验，验证了该方法在低至0.25赫兹更新频率下仍能实现可靠的昼夜导航。</details></td></tr>
<tr><td>2026.05.29</td><td><a href="https://arxiv.org/pdf/2604.20650">MAPRPose: Mask-Aware Proposal and Amodal Refinement for Multi-Object 6D Pose Estimation</a><details><summary>摘要</summary>本文针对杂乱场景中严重遮挡和噪声导致的6D姿态估计难题，提出了MAPRPose两阶段框架。<br>
◆在姿态提案阶段，将2D对应关系提升至3D空间建立可靠关键点匹配，基于对应级评分生成几何一致的姿态假设选出Top-K候选。<br>
◆在细化阶段引入AMPR模块，通过重建完整物体几何与动态调整ROI，有效缓解重度遮挡下的定位误差和空间错位。<br>
◆设计GPU加速的RGB-XYZ重投影机制，在张量化渲染比较管线中实现单次前向传播同步细化所有姿态假设。<br>
该方法在BOP基准上取得76.5%的最优平均召回率，精度超越FoundationPose 3.1%，且多目标推理速度提升43倍。</details></td></tr>
<tr><td>2026.05.22</td><td><a href="https://arxiv.org/pdf/2605.24111">MASt3R-Nav: WayPixel Navigation in Relative 3D Maps</a><details><summary>摘要</summary>该论文提出了一种用于视觉导航的新型地图表示方法MASt3R-Nav，核心思想是在像素相对连通性的基础上构建地图，既保留了几何精度，又无需全局几何一致性。地图由图像序列通过像素对应关系在相对3D坐标系中构建，并将其转化为像素级图结构用于全局路径规划。<br>
◆ 提出像素相对连通性的新型地图表示，融合了几何精度与拓扑灵活性，摆脱了全局一致性约束<br>
◆ 构建WayPixel Costmap代价地图，通过对图像内像素连通性的近似与稀疏化实现高效全局规划<br>
◆ 设计基于该密集代价地图条件化的控制器，预测轨迹推演，实验证明优于图像级和物体级条件变量<br>
◆ 在四类仿真导航任务及真实场景中验证，展示了高度通用的导航能力...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.05.11</td><td><a href="https://arxiv.org/pdf/2605.10204">3DReflecNet: A Large-Scale Dataset for 3D Reconstruction of Reflective, Transparent, and Low-Texture Objects</a><details><summary>摘要</summary>3DReflecNet是一个针对反射、透明和低纹理物体三维重建的大规模混合数据集，总数据量超过22 TB，旨在解决现有数据集主要关注漫反射物体而无法评估真实复杂材质性能的局限。该数据集包含超过12万条基于物理渲染生成的合成实例（涵盖12,000多个形状）以及超过1,000个使用消费级设备采集的真实物体，合计超过700万帧多视角图像，涵盖多样材质、复杂光照和丰富几何形态。<br>
◆ 提出首个大规模面向反射、透明和低纹理物体的3D重建数据集，系统弥补了现有基准在非漫反射材质评估上的空白。<br>
◆ 形状来源兼具真实物体与基于扩散模型从LLM合成2D图像生成的虚拟物体，显著扩展了几何多样性。<br>
◆ 设计了涵盖图像匹配、运动恢复结构、新视角合成、反射去除和重光照五大核心任务的统一评测基准。<br>
◆ 通过大量实验证明当前最先进方法在上述任务中精度显著下降，揭示了3D视觉模型在复杂材质下的鲁棒性不足。</details></td></tr>
<tr><td>2026.05.06</td><td><a href="https://arxiv.org/pdf/2605.05411">Creative Robot Tool Use by Counterfactual Reasoning</a><details><summary>摘要</summary>◆ We propose a causal reasoning framework for creative robot tool use where a suitable tool for a task is correctly identified for use beyond its primary objectives.<br>
◆ The proposed framework first discovers the causal relationships between the tool and the task by conducting simulated experiments in a dynamics model.<br>
◆ We decouple the causal discovery problem into two complementary components: VLM-based feature suggestion and counterfactual tool generation via targeted geometric and physical feature perturbations.</details></td></tr>
<tr><td>2026.05.02</td><td><a href="https://arxiv.org/pdf/2605.01296">SIFT-VTON: Geometric Correspondence Supervision on Cross-Attention for Virtual Try-On</a> · <a href="https://github.com/takesukeDS/SIFT-VTON">代码</a><details><summary>摘要</summary>◆ Diffusion-based virtual try-on methods achieve photorealistic synthesis through cross-attention mechanisms that transfer garment features to target body regions.<br>
◆ However, these approaches rely on implicit learning of spatial correspondences, struggling to preserve fine details such as text and illustrations.<br>
◆ We propose a novel approach, which we call SIFT-VTON, that utilizes SIFT keypoint matching to provide explicit geometric guidance for diffusion-based virtual try-on.</details></td></tr>
<tr><td>2026.05.01</td><td><a href="https://arxiv.org/pdf/2605.00703">TrueEBSD in MTEX: automatic image matching for correlative microscopy applications</a><details><summary>摘要</summary>TrueEBSD是一款开源的MATLAB程序，用于实现EBSD图与其他图像之间的自动空间对齐与畸变校正。本文将TrueEBSD重新实现为成熟的EBSD分析工具箱MTEX的附加模块，实现了两种工具的无缝集成。该方法使EBSD取向图能够与SEM等其他成像模式的数据进行关联分析，并借助MTEX的强大功能进行后续处理。论文通过两个应用案例验证了其价值：一是在WC-Co复合材料中实现Co相分数和WC连续性的定量测量，二是在铜多晶体中评估不同晶界对孔洞形成的相对敏感性。结果表明，EBSD与SEM数据的融合分析能够获得单独处理任何一方数据都无法实现的定量晶体学结果。<br>
创新点：<br>
◆ 将TrueEBSD重新封装为MTEX附加组件，提供自动图像匹配与空间畸变校正功能<br>
◆ 构建EBSD与多模态成像数据的关联分析框架，显著拓展了定量晶体学测量能力<br>
◆ 在WC-Co复合材料中精确测定Co相含量与WC连续性<br>
◆ 在铜多晶体中定量评估不同晶界对孔洞形成的相对敏感性...[摘要不完整，待更新]</details></td></tr>
<tr><td>2026.05.01</td><td><a href="https://arxiv.org/pdf/2604.10217">Are Pretrained Image Matchers Good Enough for SAR-Optical Satellite Registration?</a><details><summary>摘要</summary>◆ Cross-modal optical-SAR (Synthetic Aperture Radar) registration is a bottleneck for disaster-response via remote sensing, yet modern image matchers are developed and benchmarked almost exclusively on natural-image domains.<br>
◆ We evaluate twenty-four pretrained matcher families--in a zero-shot setting with no fine-tuning or domain adaptation on satellite or SAR data--on SpaceNet9 and two additional cross-modal benchmarks under a deterministic protocol with tiled large-image inference, robust geometric filtering, and tie-point-grounded metrics.<br>
◆ Our results reveal asymmetric transfer--matchers with explicit cross-modal training do not uniformly outperform those without it.</details></td></tr>
</tbody>
</table>

[↑ 返回顶部](#top)
