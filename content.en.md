<!--
  English copy for the homepage. Edit here, save, refresh — no need to touch index.html.
  Rule: write the text under each "# key"; do not change the keys (e.g. hero.lead).
  Markdown supported: **bold**, [text](url).
-->

# nav.about
About

# nav.research
Research

# nav.work
Selected Work

# nav.contact
Contact

# hero.eyebrow
Researcher · Alibaba AIDATA　|　Asker · Voyager · Builder

# hero.lead
I’m interested in goal autonomy, embodied generality, continual learning, and recursive self-improvement (RSI). I turn open-ended research questions into operational definitions and design evaluations to test them.

# hero.summary
At Alibaba, I worked on Agentic Coding evaluations and data for every Qwen release from Qwen 3.5 through Qwen 4.

# about.heading
About

# about.lede
Can an agent ask a good research question when no one tells it what to investigate?

# about.p1
Imagine a world where heavier objects fall more slowly. Would an agent notice? Would it vary the mass, repeat the experiment, and try to infer a law? In [LongChang](#w-longchang), we examine where agents stop between noticing an anomaly and making a discovery.

# about.p2
I also study how well benchmark results reflect what developers experience. My colleagues and I have interviewed developers, analyzed surveys and user feedback, and built evaluations around long-running tasks in real codebases.

# research.heading
Research

# r1.h
Can agents discover problems and keep improving?

# r1.p
I study how agents form goals and design experiments in open-ended environments. Can they use experimental feedback to keep improving both the model and its harness?

# r1.related
[LongChang](#w-longchang) · [CoEvoBench](#w-coevobench)

# r2.h
Can agents maintain a codebase over time?

# r2.p
Requirements change. Can an agent add a feature without breaking the ones it built earlier? I use continuous integration to track changes across iterations and study execution traces to understand regressions.

# r2.related
[SWE-CI](#w-sweci) · [Terminal-Bench Pro](#w-tbpro) · [QwenQoderBench](#w-qoderbench)

# r3.h
When should agents share information?

# r3.p
Does one agent need to finish reasoning before the next can begin? I study how the timing of communication affects accuracy, end-to-end latency, and the spread of errors.

# r3.related
[StreamMA](#w-streamma)

# work.heading
Selected Research and Projects

# work.full
All papers ↗

# longchang.meta
AutoResearch · Co-corresponding author

# longchang.d
We changed the laws of physics in simulated worlds and let agents explore without a task. Of 12 models, only GPT-6-Astra discovered any altered laws, with a discovery rate of 16.7%. Agents often noticed anomalies but rarely designed experiments to test their hypotheses.

# coevobench.meta
RSI · Co-corresponding author

# coevobench.d
Can an agent use feedback to decide whether to change a model, its harness, or both? Across five domains, each run had a 24-hour budget. Models often improved the system in the first round but struggled to build on those gains.

# w1.meta
ICLR 2027 · Co-first author

# w1.d
We used continuous integration to track regressions across 100 real-world repository tasks, averaging 71 consecutive commits and 233 days of development history. In the initial evaluation, 15 of 20 models had a zero-regression rate below 25%.

# w2.meta
EMNLP 2026 Oral & Award Nomination · Co-corresponding author

# w2.d
Our method streams individual reasoning steps so downstream agents can start working sooner. Across eight math, science, and programming benchmarks, the three models gained 1.5 to 7.3 percentage points in average accuracy over serial communication while reducing end-to-end latency.

# w4.meta
Benchmark · Project lead

# w4.d
A benchmark for agents working in real terminal environments, with a focus on scaling task coverage and limiting data contamination.

# w5.meta
Benchmark · Project lead

# w5.d
A benchmark for evaluating how Qwen models use tools across domains and multiple turns.

# w3.meta
Technical report · Core contributor

# w3.d
We built ROME in an open agentic learning ecosystem. I was responsible for Terminal-Bench evaluations and RL data.

# w6.meta
Benchmark · Core contributor

# w6.d
We verified and revised questions from Humanity’s Last Exam. I was responsible for the computer science data.

# vgame.meta
Findings of ACL 2026 · Co-author

# vgame.d
A generated game runs, but does it look and respond as intended? We built tasks from real repositories and evaluated visual output and interactions in a sandbox.

# w7.meta
Benchmark · Contributor

# w7.d
I contributed to QwenQoderBench, which evaluates coding agents on software development tasks.

# work.note
I publish as Xander Xu and Xiang Xu. See [Google Scholar](https://scholar.google.com/citations?user=nfMgv-QAAAAJ) for the full list.

# contact.heading
Contact

# contact.lede
I welcome research conversations and collaborations on agent evaluation, goal autonomy, embodied intelligence, continual learning, and RSI.

# contact.email
**Email**: [xanderxu1998@gmail.com](mailto:xanderxu1998@gmail.com)

# contact.scholar
**Google Scholar**: [nfMgv-QAAAAJ](https://scholar.google.com/citations?user=nfMgv-QAAAAJ)

# contact.github
**GitHub**: [@Xander23333](https://github.com/Xander23333)

# contact.x
**X / Twitter**: [@XuXander24218](https://x.com/XuXander24218)

# contact.zhihu
**Zhihu**: [xander-78-4](https://www.zhihu.com/people/xander-78-4)

# contact.xhs
**Xiaohongshu**: [profile](https://www.xiaohongshu.com/user/profile/6746d52f000000001c018764)

# footer.tag
Alibaba AIDATA · Agent Evaluation and Research
