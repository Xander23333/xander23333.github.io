<!--
  English copy for the homepage. Edit here, save, refresh — no need to touch index.html.
  Rule: write the text under each "# key"; do not change the keys (e.g. hero.lead).
  Markdown supported: **bold**, [text](url).
-->

# nav.about
About

# nav.news
News

# nav.work
Selected Work

# nav.contact
Contact

# hero.eyebrow
Researcher · Alibaba AIDATA

# about.heading
About

# about.p1
My current research interests are goal autonomy, embodied generality, continual learning, and recursive self-improvement (RSI). I specialize in turning open-ended research questions into operational definitions and designing evaluations to test them.

# about.interests
I’m most interested in **Beyond Scaling Problems**, fundamental questions that scaling alone cannot solve within the current paradigm. I focus on **Goal Autonomy**. Can agents, like humans, form their own goals out of intrinsic motivations such as curiosity? I believe this ability will profoundly shape the prospects for embodied generality, continual learning, and full recursive self-improvement (RSI).

# about.p2
At Alibaba, I was closely involved in developing Qwen from version 3.5 through 4, sharing responsibility for agentic coding evaluations and data. I also helped build Qoder’s early evaluation framework and am a core contributor to [ROME](https://arxiv.org/abs/2512.24873). I built several internal benchmarks and was responsible for generating and annotating a variety of reinforcement learning environments. Before joining Alibaba, I spent several years as a Java backend engineer. As a student, I competed in several programming contests.

# about.p3
I’m a big fan of single-player games. I’ve earned PlayStation Platinum Trophies in *Sekiro: Shadows Die Twice*, *Black Myth: Wukong*, and *Phantom Blade Zero*. I also enjoy *Dyson Sphere Program* and *Satisfactory*.

# news.heading
News & milestones

# news.sweci
[SWE-CI](https://arxiv.org/abs/2603.03823) was accepted to ICLR 2027.

# news.hinge
Our [Hinge](https://arxiv.org/abs/2612.23859) preprint studies credit assignment across context compaction boundaries in long-horizon software tasks.

# news.cua
Our preprint [Rethinking Vision in Computer-Use Agents](https://www.alphaxiv.org/abs/2612.computer-use-agents-perception-action) explores how to decouple perception from action.

# news.coevobench
Our [CoEvoBench](https://arxiv.org/abs/2611.27116) preprint asks whether agents can improve a model and its harness together.

# news.longchang
Our [LongChang](https://arxiv.org/abs/2610.37649) preprint asks whether agents can discover new physical laws through free exploration.

# news.streamma
[StreamMA](https://aclanthology.org/2026.emnlp-main.244/) was presented at EMNLP 2026 as an oral paper and received an award nomination.

# news.more
Show all updates

# news.less
Show recent entries only

# news.vibemem
We released [VibeMemBench](https://arxiv.org/abs/2609.23570) to test whether memory helps coding agents work in real repositories.

# news.swetest
Our [SWE-Test](https://arxiv.org/abs/2609.06229) report explores how input prediction tasks can measure a model’s ability to identify software vulnerabilities.

# news.qwenswe
The Qwen3.8 model card reports results on [QwenSWEBench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B#benchmark-results:~:text=QwenSWEBench). I shared responsibility for this private benchmark, which uses data from internal code repositories to evaluate models’ software engineering skills.

# news.cowork
The Qwen3.8 model card reports results on [CoWorkBench](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B#benchmark-results:~:text=CoWorkBench), a benchmark I co-led for long-horizon office tasks in fields such as finance, law, and medicine. The evaluation data is private.

# news.acl
[V-GameGym](https://aclanthology.org/2026.findings-acl.276/) and [Beyond Quantity](https://aclanthology.org/2026.findings-acl.768/) appeared in Findings of ACL 2026.

# news.streammapre
Our [StreamMA](https://arxiv.org/abs/2606.05158) preprint asks whether agents can spend less time waiting by sharing reasoning steps as they generate them.

# news.mas
We introduced [MAS-Algorithm](https://arxiv.org/abs/2605.05949), a workflow for agents to solve competitive programming problems together.

# news.claw
I co-led [QwenClawBench](https://github.com/SKYLENAGE-AI/QwenClawBench), a benchmark of 100 tasks that test how agents use tools.

# news.swecipre
We released [SWE-CI](https://arxiv.org/abs/2603.03823), a benchmark that uses real project histories to measure how maintainable agent-generated code is over many iterations.

# news.qwen
Alibaba released [Qwen 3.5](https://www.alibabacloud.com/blog/qwen-3-5-towards-native-multimodal-agents_602894). I shared responsibility for agentic coding evaluations and data from this release through [Qwen 4](https://www.alibabacloud.com/blog/alibaba-unveils-qwen4-max-new-ai-teammate-for-work-creativity-and-discovery_603783).

# news.hle
I worked on the computer science portion of [HLE-Verified](https://arxiv.org/abs/2602.13964), a review of the questions and answers in Humanity’s Last Exam.

# news.tbpro
We released [Terminal-Bench Pro v1.0](https://github.com/alibaba/terminal-bench-pro), a set of 400 tasks for evaluating agents in the terminal.

# news.rome
The [ROME technical report](https://arxiv.org/abs/2512.24873) was released. As a core contributor, I was responsible for evaluation and RL data for Terminal-Bench.

# news.vgame
Our [V-GameGym](https://arxiv.org/abs/2509.20136) preprint examines how well coding models generate visual games.

# news.qoder
[Qoder](https://blog.qoder.com/qoder-introduction) went live. I helped build its early evaluation framework.

# work.heading
Selected Work

# work.full
All papers ↗

# longchang.meta
AutoResearch

# longchang.d
We changed the laws of physics in simulated worlds and let agents explore without a task. Of 12 models, only GPT-6-Astra discovered any altered laws, with a discovery rate of 16.7%. Agents often noticed anomalies but rarely designed experiments to test their hypotheses.

# coevobench.meta
RSI

# coevobench.d
Can an agent use feedback to decide whether to change a model, its harness, or both? Across five domains, each run had a 24-hour budget. Models often improved the system in the first round but struggled to build on those gains.

# w1.meta
Long-Horizon Coding　 ICLR 2027

# w1.d
We used continuous integration to track regressions across 100 real-world repository tasks, averaging 71 consecutive commits and 233 days of development history. In the initial evaluation, 15 of 20 models had a zero-regression rate below 25%.

# w2.meta
Multi-Agent　 EMNLP 2026 Oral & Award Nomination

# w2.d
Our method streams individual reasoning steps so downstream agents can start working sooner. Across eight math, science, and programming benchmarks, the three models gained 1.5 to 7.3 percentage points in average accuracy over serial communication while reducing end-to-end latency.

# contact.heading
Contact

# contact.lede
I welcome research conversations and collaborations on agent evaluation, goal autonomy, embodied intelligence, continual learning, and RSI.

# contact.email
**Email**: [xanderxu1998@gmail.com](mailto:xanderxu1998@gmail.com)

# contact.scholar
[Google Scholar](https://scholar.google.com/citations?user=nfMgv-QAAAAJ)

# contact.github
[GitHub](https://github.com/Xander23333)

# contact.x
[X](https://x.com/XuXander24218)

# contact.zhihu
[Zhihu](https://www.zhihu.com/people/xander-78-4)

# contact.xhs
[Xiaohongshu](https://www.xiaohongshu.com/user/profile/6746d52f000000001c018764)

# footer.tag
Alibaba AIDATA · Agent Evaluation and Research
