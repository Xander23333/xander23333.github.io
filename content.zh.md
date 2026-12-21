<!--
  主页中文文案。改这里就行，保存后刷新页面即可生效，不用动 index.html。
  规则：每个「# 键名」下面写对应文案；键名（hero.lead 这种）请勿改动。
  支持 Markdown：**加粗**、[文字](链接)。
-->

# nav.about
关于

# nav.research
研究

# nav.work
代表工作

# nav.contact
联系

# hero.eyebrow
研究员 (Researcher) · Alibaba AIDATA　|　提问者 · 探索者 · 构建者

# hero.lead
我对目标自主性、具身通用性、持续学习与 RSI 感兴趣，擅长将开放式研究问题具体化，提出可操作的定义并设计相应的评测方法。

# hero.summary
在阿里巴巴，我深度参与了 Qwen 3.5 至 Qwen 4 的迭代，负责 Agentic Coding 方向的评测与数据工作。

# about.heading
关于

# about.lede
没有人告诉智能体该研究什么，它能自己提出一个好问题吗？

# about.p1
假如在一个虚拟世界里，重物反而落得更慢，智能体会注意到吗？它会改变物体的质量，重复实验，试着找出规律吗？在 [LongChang](#w-longchang) 中，我们把这些行为分开考察，看看从察觉异常到自主发现，智能体在哪一步停了下来。

# about.p2
我也关心评测结果能否反映用户的真实体验。为此，我和团队访谈了开发者，分析问卷和用户反馈，并把真实软件开发中的长程任务引入评测。

# research.heading
研究

# r1.h
智能体能自主发现问题并持续改进吗？

# r1.p
我关注智能体如何在开放环境中形成自己的目标、设计实验，以及能否根据实验反馈，持续改进模型和智能体运行框架（Harness）。

# r1.related
[LongChang](#w-longchang) · [CoEvoBench](#w-coevobench)

# r2.h
智能体能长期维护真实代码库吗？

# r2.p
在真实项目中，需求不断变化。智能体实现新功能时，能否保留之前的功能？我研究如何用持续集成追踪每次变更，并通过执行轨迹定位回归的原因。

# r2.related
[SWE-CI](#w-sweci) · [Terminal-Bench Pro](#w-tbpro) · [QwenQoderBench](#w-qoderbench)

# r3.h
多个智能体应该在何时交换信息？

# r3.p
下游智能体需要等待上游完成全部推理吗？我关注通信时机对推理准确率、端到端延迟和错误传播的影响。

# r3.related
[StreamMA](#w-streamma)

# work.heading
代表性研究与项目

# work.full
全部论文 ↗

# longchang.meta
AutoResearch · 共同通讯

# longchang.d
我们改变虚拟世界的物理规律，让智能体在没有任务指引的情况下自由探索。12 个模型中，仅 GPT-6-Astra 发现了新规律，发现率为 16.7%。即使察觉异常，模型也很少主动设计实验验证猜想。

# coevobench.meta
RSI · 共同通讯

# coevobench.d
当 Model 和 Harness 都可以修改时，智能体能否根据评测反馈自主驱动两者协同进化？在 5 个领域、每次限时 24 小时的实验中，模型往往在首轮取得显著进展，之后却很难持续提升。

# w1.meta
ICLR 2027 · 共同一作

# w1.d
我们用持续集成（CI）追踪多轮开发中的功能回归。100 项真实代码库任务平均覆盖 71 次连续提交和 233 天开发历史。首次评测的 20 个模型中，15 个模型的零回归率低于 25%。

# w2.meta
EMNLP 2026 Oral & Award Nomination · 共同通讯

# w2.d
我们提出推理步骤级的流式通信机制，让上下游智能体并行推理。在数学、科学和编程领域的 8 项评测中，3 个模型的平均准确率较串行通信提升了 1.5 至 7.3 个百分点，端到端延迟也有所降低。

# w4.meta
Benchmark · 项目负责人

# w4.d
在真实终端环境中评测智能体执行复杂任务的能力，重点解决任务规模与数据污染问题。

# w5.meta
Benchmark · 项目负责人

# w5.d
面向 Qwen 系列模型的工具调用评测，覆盖跨领域、多轮次的任务。

# w3.meta
技术报告 · 核心贡献者

# w3.d
在开放的智能体学习生态中构建 ROME 模型。我负责 Terminal-Bench 方向的评测与 RL 数据。

# w6.meta
Benchmark · 核心贡献者

# w6.d
我们对 Humanity’s Last Exam 的题目进行系统校验和修订。我负责计算机科学方向的数据工作。

# vgame.meta
Findings of ACL 2026 · 共同作者

# vgame.d
代码模型生成的游戏能运行，画面和交互是否也符合预期？我们从真实代码仓库中构建任务，在可交互的沙盒中评测视觉效果和交互功能。

# w7.meta
Benchmark · 参与建设

# w7.d
我参与了 QwenQoderBench 的建设，用于评测 Coding Agent 在软件开发任务中的表现。

# work.note
更多论文可在 [Google Scholar](https://scholar.google.com/citations?user=nfMgv-QAAAAJ) 查看。我的论文署名为 Xander Xu 或 Xiang Xu。

# contact.heading
联系

# contact.lede
欢迎交流目标自主性、具身通用性、持续学习、RSI 和智能体评测方面的研究与合作。

# contact.email
**邮箱**：[xanderxu1998@gmail.com](mailto:xanderxu1998@gmail.com)

# contact.scholar
**Google Scholar**：[nfMgv-QAAAAJ](https://scholar.google.com/citations?user=nfMgv-QAAAAJ)

# contact.github
**GitHub**：[@Xander23333](https://github.com/Xander23333)

# contact.x
**X / Twitter**：[@XuXander24218](https://x.com/XuXander24218)

# contact.zhihu
**知乎**：[xander-78-4](https://www.zhihu.com/people/xander-78-4)

# contact.xhs
**小红书**：[个人主页](https://www.xiaohongshu.com/user/profile/6746d52f000000001c018764)

# footer.tag
阿里巴巴 AIDATA · 智能体评测与研究
