---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 从 137 条内容中筛选出 12 条重要资讯。

---

**AI 进展**
1. [vLLM-Omni 为 Sand.ai MAGI-2 提供 Day-0 支持](#item-ai-news-1) ⭐️ 8.0/10
2. [vime v0.4.0：多硬件平台上的高性能异步 RL 训练](#item-ai-news-2) ⭐️ 7.0/10
3. [OpenAI Codex Cloud 支持在 iPhone 上构建并预览 iOS 应用](#item-ai-news-3) ⭐️ 7.0/10
4. [Anthropic 移除 Claude Desktop 欺诈预防测试并删除所收集数据](#item-ai-news-4) ⭐️ 6.0/10
5. [摩尔线程发布夸娥 3.0 十万卡液冷智算集群](#item-ai-news-5) ⭐️ 6.0/10

**美股动态**
1. [美股早盘走低：纳指跌 0.8%，芯片股承压](#item-us-stocks-1) ⭐️ 7.0/10
2. [Nvidia 收盘持平，新美国 AI 芯片对华出口法或影响其近 10%销售额](#item-us-stocks-2) ⭐️ 6.0/10
3. [Comfort Systems 五年价格回报达 1,105%，居 S&amp;P 500 当前成分股之首](#item-us-stocks-3) ⭐️ 6.0/10
4. [艾斯曼警告：押对 AI 技术仍可能亏损，QQQ 集中度受关注](#item-us-stocks-4) ⭐️ 5.0/10

**财经新闻**
1. [2026 年市场回顾：标普 500 创新高后回落，美联储重启加息](#item-finance-news-1) ⭐️ 7.0/10
2. [蚂蚁集团孵化的 RobbyAnt 完成 60 亿元 A 轮融资](#item-finance-news-2) ⭐️ 7.0/10

**国际科技**
1. [美国国防部将长鑫存储移出 1260H“中国军事企业”名单](#item-world-tech-1) ⭐️ 8.0/10

---

## AI 进展

<a id="item-ai-news-1"></a>
### [vLLM-Omni 为 Sand.ai MAGI-2 提供 Day-0 支持](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 8.0/10

vLLM-Omni 现已支持 Sand.ai 的 MAGI-2——一个可联合生成视频与立体声音频的 482B 参数 MoE 扩散模型。在八块 B300 上，将 FlashInfer 路由专家从 BF16 改为 NVFP4 使峰值 GPU 显存减少 84.01 GiB（173.42 降至 89.41 GiB，48.4%），生成时间为 113.36 秒对 111.58 秒；但每种配置仅计时一次，作者提醒不应期待可复现的 1.78 秒加速。

rss · vLLM Blog · 12月29日 00:00

**「背景」** Sand.ai 的 MAGI-2 Preview 已验证将文本、视频与音频 token 置于单一连续序列并结合 Multi-Head Latent MoE 的路线，使运动、口型与声学共同演化；vLLM-Omni 则是扩展 vLLM 以支持多模态模型推理与服务的框架。本次发布为 MAGI-2 增加 day-0 推理支持，并在同一套 café 提示上比较原生 BF16、FlashInfer BF16、MXFP8 与 NVFP4 路由专家。

**「影响」** 对部署者而言，NVFP4 路由专家显著降低了八卡 B300 部署的最高 PyTorch 显存分配，但相对原生 BF16，其原始帧平均绝对 RGB 误差从 FlashInfer BF16 的 1.44 升至 7.23（0–255 尺度），且该测试未评估音频质量或口型同步。上述结果来自离线单次测量，计时不含加载、专家转换、文件写入与 MP4 编码。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://sand.ai/blog/magi-2/">MAGI - 2 : A 480B Frontier Video Generation Model</a></li>
<li><a href="https://docs.vllm.ai/projects/vllm-omni/en/latest/">vLLM-Omni</a></li>

</ul>
</details>

**标签**: `#AI 生成`, `#vLLM-Omni`, `#MAGI-2`, `#NVFP4`, `#MoE 推理`

---

<a id="item-ai-news-2"></a>
### [vime v0.4.0：多硬件平台上的高性能异步 RL 训练](https://vllm.ai/blog/2026-12-29-vime-v0-4-0) ⭐️ 7.0/10

vime v0.4.0 将全异步 rollout 扩展至多节点，集成 vLLM 原生权重传输与稀疏增量同步，支持在线投机解码，并新增 Ascend NPU 原生支持及 ROCm 改进。官方报告在 2×16 NPU、Qwen3.5-35B-A3B 配置下 rollout 时间下降 15.15%、端到端吞吐提升 19.22%；在 8×GPU、Qwen3-30B-A3B 上，DSpark 使 rollout 提速 2.02 倍、完整训练步提速 1.21 倍。

rss · vLLM Blog · 12月29日 00:00

**「背景」** vime 最初发布时被介绍为基于 slime 训练循环、由 vLLM 承担 rollout 的 RL 后训练框架，v0.4.0 是在此基础上的更新。此次版本把此前单 worker 的完全异步 rollout 扩展到跨节点调度，并继续加强与 vLLM 的集成。

**「影响」** 在分离式部署中，稀疏增量同步将 Qwen3-30B-A3B 每次更新的平均载荷从 56.87 GiB 降至 0.38 GiB（含索引），三次更新后的平均同步时间从 31.63 秒降至 12.58 秒，有助于缓解策略权重同步瓶颈。不过官方说明当前稀疏同步使用未打包传输，且上述收益来自特定模型与配置的自报基准。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://hysenlabs.com/projects/vllm-project-vime">Vime is slime&#x27;s loop with vLLM rollout | Hysen Labs</a></li>
<li><a href="https://alphasignal.ai/news/vllm-launches-vime-to-fix-rl-fine-tuning-s-worst-numerical-drift-problem">vLLM Launches vime to Fix RL Fine-Tuning&#x27;s Worst Numerical Drift...</a></li>

</ul>
</details>

**标签**: `#AI 大模型`, `#vLLM`, `#RL 训练`, `#异步推理`, `#投机解码`

---

<a id="item-ai-news-3"></a>
### [OpenAI Codex Cloud 支持在 iPhone 上构建并预览 iOS 应用](https://x.com/OpenAIDevs/status/2137619257206976604) ⭐️ 7.0/10

OpenAI Developers 于 12 月 28 日称，用户现可在 iPhone 上通过 Codex Cloud 构建并预览 iOS 应用，无需配置 Xcode。官方演示中，输入“给 iOS 游戏加上后空翻”后，模型修改了 Tricks.swift 并新增可在半空中点按的 Flip 按钮。该消息来自对官方帖的转述，未说明开放范围或使用限制。

telegram · zaihuapd · 12月29日 02:35

**「背景」** 此前构建和预览 iPhone 应用通常需要安装 Xcode 或配置本地开发工具，而 Codex Cloud 在 OpenAI 管理的计算机上运行编码任务。OpenAI 社区帖称，ChatGPT Plus、Pro 或 Business 用户可选择 Codex 云环境进行 iPhone 和 iPad 应用开发。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.macobserver.com/news/openai-codex-lets-you-build-iphone-apps-without-setting-up-xcode/">OpenAI Codex Lets You Build iPhone Apps Without Setting Up Xcode</a></li>
<li><a href="https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/">Codex Cloud lets you preview iPhone apps without a Mac</a></li>
<li><a href="https://community.openai.com/t/build-and-preview-iphone-apps-from-your-iphone/1450446">Build and preview iPhone apps from your iPhone - Codex - OpenAI ...</a></li>

</ul>
</details>

**标签**: `#AI 编程`, `#Codex`, `#Codex Cloud`, `#iOS 开发`, `#AI Agent`

---

<a id="item-ai-news-4"></a>
### [Anthropic 移除 Claude Desktop 欺诈预防测试并删除所收集数据](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) ⭐️ 6.0/10

Anthropic 已从 Claude Desktop 中移除一项欺诈预防测试，并称正在删除测试期间收集的数据；该测试在 12 月 15 日至 27 日覆盖少于 10% 的 Free、Pro、Max 和 Ultra 账户，采集了设备标识符、硬件序列号和 TPM 公钥等信息。Anthropic 表示测试未读取聊天、文档或用户输入内容。

hackernews · matthieu\_bl · 12月29日 01:18 · [社区讨论](https://news.ycombinator.com/item?id=51097445)

**「背景」** Anthropic 将此次测试描述为针对账号农场和转售商的隐藏设备检查，现已关闭；帮助中心列出的采集项包括经本机哈希处理的机器 ID、硬件序列号和 TPM 公钥。外部报道则称该模块还检查了杀毒软件与 Windows Defender 状态、BitLocker、监听端口、虚拟机、代理和软件钩子。

**「影响」** 对用户而言，更新 Claude Desktop 即可移除该测试，且官方称测试未读取聊天、文档或输入内容；影响范围限于少于 10% 的个人账户，Team 和 Enterprise 账户未参与。Anthropic 表示正在删除已收集的数据。

**「社区讨论」** 有评论者（stsch）认为用户自己也在通过高权限工具向 AI 实验室提交源代码、IP 和私密信息，不能只责怪 Anthropic；shlewis 批评官方 FAQ 提出“我的账户是否被包含”却没有给出明确回答。foo-bar-baz529 指出官方只说采集项“包括”这些内容，未说明是否穷尽；cmpxchg8b 则以该事件为由主张闭源 harness 有风险，表示会继续使用 Pi。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude">Removing a fraud prevention test from Claude | Claude Help Center</a></li>
<li><a href="https://interestingengineering.com/ai-robotics/anthropic-removes-hidden-claude-desktop-module-privacy-backlash">Anthropic removes hidden Claude Desktop module after privacy...</a></li>
<li><a href="https://news.sulat.com/2026/12/28/claude-desktop-device-check/">Anthropic turns off Claude Desktop ’s hidden device check</a></li>
<li><a href="https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude">Removing a fraud prevention test from Claude</a></li>
<li><a href="https://www.macobserver.com/news/anthropic-confirms-claude-device-check-affected-fewer-than-10-of-personal-desktop-accounts/">Anthropic Confirms Claude Device Check Affected Fewer Than 10 ...</a></li>

</ul>
</details>

**标签**: `#AI 大模型`, `#隐私`, `#Claude Desktop`, `#数据收集`, `#AI 安全`

---

<a id="item-ai-news-5"></a>
### [摩尔线程发布夸娥 3.0 十万卡液冷智算集群](https://tech.ifeng.com/c/8zFKuWqdsfW) ⭐️ 6.0/10

12 月 29 日，摩尔线程在 MUSA 开发者大会·2026 上发布夸娥 3.0 十万卡超级智算集群，称其支持 10 万亿参数以上 AI 训练，AI 算力 240 EFLOPS、系统内存 25PB、存储 350PB，并采用十万卡单体液冷超节点设计，官方称稳定性 95%以上、系统功率 185MW。摩尔线程同时发布包含训练诊断工具 KUAE Insight、性能仿真工具 SimuMax 等并支持强化学习常用框架的 AI 训练套件；全部指标均为厂商自述，且未公布价格或上市时间。

telegram · zaihuapd · 12月29日 04:22

**「背景」** 作为对照，摩尔线程 2024 年推出的夸娥万卡智算集群解决方案单集群算力可达万 P 级（10E 级浮点运算），MFU 最高可达 60%；此次夸娥 3.0 将规模扩展至十万卡，厂商称 AI 算力达 240 EFLOPS。

**「影响」** 开发者和企业若考虑以夸娥 3.0 承载超大规模训练，需将其与同步发布的 S6000 服务器、C256 超节点及配套工具链作为整体评估。由于所有性能指标均为厂商自述，且没有价格和上市时间，实际部署可行性仍待独立验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.163.com/dy/article/K2O60NPD0556ECNV.html">前英伟达中国一把手打造， 摩 尔 线 程 冲刺 IPO |显卡|gpu|amd...</a></li>
<li><a href="https://www.ithome.com/1/048/908.htm">定位驱动 AI 基础设施核心算力的旗舰级 GPU， 摩 尔 线 程 MTT S6000...</a></li>

</ul>
</details>

**标签**: `#AI 大模型`, `#本地 AI`, `#摩尔线程`, `#算力集群`, `#训练基础设施`

---

## 美股动态

<a id="item-us-stocks-1"></a>
### [美股早盘走低：纳指跌 0.8%，芯片股承压](https://finance.yahoo.com/markets/stocks/articles/nasdaq-p-500-falls-cuba-165709158.html?.tsrc=rss) ⭐️ 7.0/10

2026 年 12 月 28 日周一早盘交易时段，美国三大股指走低：纳斯达克综合指数跌 0.8%，标普 500 指数跌 0.3%，道琼斯工业平均指数跌 91 点、跌幅 0.2%。投资者评估华盛顿对古巴军事行动的影响，同时芯片股延续承压；英伟达（NVDA）和超威半导体（AMD）各跌逾 1%，美光科技（MU）跌约 2%。文章称，特朗普周日表示将允许《2026 年出口管制现代化法案》在不经其签署的情况下生效，并称华尔街进入 2026 年最后一个交易周。

rss · Yahoo Finance US Index ETFs · 12月28日 16:57

**「背景」** 据 Anadolu Agency 报道，该出口管制法案旨在加强国会对先进半导体出口的监督，并收紧敏感芯片技术流向中国的限制。同期，美国对古巴的军事行动在国会引发两党反弹，显示相关地缘政治举措仍伴随政策争议。

**「影响」** 文章将早盘股指和芯片股走弱置于投资者评估古巴军事行动后果及半导体出口管制压力的背景下，并称自国会通过收紧对华先进半导体出口管制的立法以来，芯片制造商持续承压。文章还援引 Yorkville Ives 合伙人 Dan Ives 的观点称，投资者可能对拟议限制反应过度。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.latimes.com/politics/story/2026-12-28/trumps-military-action-cuba-congress">Cuba attack deepens congressional clash over Trump’s war powers</a></li>
<li><a href="https://www.aa.com.tr/en/americas/trump-says-he-will-let-us-chip-export-controls-bill-become-law-without-his-signature/4172806">Trump says he will let US chip export controls bill become law ...</a></li>

</ul>
</details>

**标签**: `#us-equities`, `#nasdaq`, `#semiconductors`, `#export-controls`, `#market-session`

---

<a id="item-us-stocks-2"></a>
### [Nvidia 收盘持平，新美国 AI 芯片对华出口法或影响其近 10%销售额](https://www.trefis.com/stock/nvda/articles/639217/nvidia-stock-fell-after-the-cuba-strike-the-bigger-risk-is-china-10-of-its-sales/2026-12-28?.tsrc=rss) ⭐️ 6.0/10

2026 年 12 月 28 日（周一）美股交易中，Nvidia 午盘下跌 0.7%，收盘报 141.85 美元、较前收盘高 2 美分；SPY 收跌 0.2%。在古巴遭军事打击的同时，Trefis 文章称，一项限制 AI 芯片对华销售的新美国法律即将于 1 月 1 日生效，并称 Nvidia 截至 10 月财季中国客户销售额为 111 亿美元、占 9.5%，其中对华获许可 AI 芯片为 24 亿美元、占 2.1%，而公司 11 月预测已假设本季度不向中国销售数据中心 AI 芯片。

rss · Yahoo Finance US Index ETFs · 12月28日 17:45

**「背景」** 公开报道显示，这项法案针对最先进 AI 芯片：NPR 于 12 月 21 日报道称，法案禁止向中国及其他受关注国家出口最先进 AI 芯片，较弱芯片的销售则由商务部审批；路透社同日称，法案要求华盛顿拒绝向在中国运营的企业出售最强大 AI 芯片的出口许可。半岛电视台 12 月 28 日报道称，美国当天对古巴哈瓦那的一处军事设施和海军船厂发动打击，并称已摧毁无人机和导弹设施。

**「影响」** 按该文引用的 Nvidia 截至 10 月财季申报，中国客户销售额为 111 亿美元、占 9.5%，其中对华获许可 AI 芯片为 24 亿美元、占 2.1%；其余 87 亿美元（7.5%）来自其他中国客户，公司未细分其用途，是该法下更需观察的敞口。该文还称，法律要求 60 天内就中国企业通过云服务远程使用美国芯片制定规则，适用范围可能延伸至实体芯片出口之外。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/28/world-reacts-to-us-military-attack-on-cuba">World reacts to US military attack on Cuba | Donald... | Al Jazeera</a></li>
<li><a href="https://www.npr.org/2026/12/21/nx-s1-6087207/congress-nvidia-china-export-control-bill">Here’s what’s in the new bill limiting Nvidia chip sales to ...</a></li>
<li><a href="https://www.reuters.com/business/retail-consumer/how-new-us-bill-aims-limit-chip-access-chinas-ai-giants-2026-12-21/">How a new US bill aims to limit chip access for China&#x27;s AI ...</a></li>

</ul>
</details>

**标签**: `#Nvidia`, `#semiconductors`, `#China export controls`, `#AI chips`, `#SPY`

---

<a id="item-us-stocks-3"></a>
### [Comfort Systems 五年价格回报达 1,105%，居 S&amp;P 500 当前成分股之首](https://247wallst.com/investing/2026/12/28/forget-palantir-and-nvidia-comfort-systems-beat-every-sp-500-stock-over-5-years/?.tsrc=rss) ⭐️ 6.0/10

截至 2026 年 12 月 24 日，Comfort Systems USA（FIX）五年价格回报为 1,105%，在该文统计的 S&amp;P 500 当前成分股中居首，超过 Palantir 和英伟达。文章列出的当日价格为 1,191.33 美元，较 6 月纪录高点低 42.4%，而积压订单同比增长 90%。

rss · Yahoo Finance US Index ETFs · 12月28日 16:12

**「背景」** 该排名覆盖 491 只拥有五年价格数据的 S&amp;P 500 当前成分股，仅计算价格回报、不含股息，统计区间为 2021 年 12 月 23 日至 2026 年 12 月 24 日，并排除已退出指数的公司；FIX 于 2025 年 12 月 22 日才加入指数。同期 Palantir 以 1,000%排名第二，英伟达以 379%排名第 27，SPDR S&amp;P 500 ETF（SPY）上涨 57%。

**「影响」** 文章称，科技客户（包括数据中心等）占 2026 年前九个月收入的 59%，高于上年同期的 42%；截至 9 月 30 日积压订单为 178.1 亿美元，高于 6 月的 140.6 亿美元。2026 年第三季度收入为 37.7 亿美元（上年同期 24.5 亿美元），每股收益为 13.91 美元（上年同期 8.25 美元），但毛利率从第一季度的 26.3%和第二季度的 25.9%降至 24.8%，管理层称设备与材料占比上升拖累毛利率。

**标签**: `#Comfort Systems`, `#AI infrastructure`, `#data centers`, `#earnings and guidance`, `#S&amp;P 500`

---

<a id="item-us-stocks-4"></a>
### [艾斯曼警告：押对 AI 技术仍可能亏损，QQQ 集中度受关注](https://247wallst.com/investing/2026/12/28/the-big-short-investor-steve-eisman-warns-you-can-be-right-about-ai-and-still-lose-a-lot-of-money/?.tsrc=rss) ⭐️ 5.0/10

史蒂夫·艾斯曼在 2026 年 12 月 23 日播出的节目中警告，投资者即便判断正确 AI 技术方向，仍可能在股票上大幅亏损，并将当前 AI 行情与互联网泡沫时期相比。文章称，QQQ 年内迄今上涨 10.33%，同期 VOO 回报为 9.54%，但强调这是投资者观点，而非公司事件或交易时段报告。

rss · Yahoo Finance US Index ETFs · 12月29日 00:07

**「背景」** 文章称，截至 2026 年 12 月 24 日，QQQ 前十大持仓约占净资产的 44%，信息技术占 54.45%；相比之下，VOO 持有 516 只股票、科技敞口为 38.25%，但前十大持仓仍约占 37%。文章还称，QQQ 和 VOO 的市盈率分别约为 27 倍和 25 倍，并指出 QQQ 的季度再平衡规则仅对单一发行人设 24%上限。

**标签**: `#AI stocks`, `#Nasdaq-100`, `#QQQ`, `#market concentration`, `#US ETFs`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [2026 年市场回顾：标普 500 创新高后回落，美联储重启加息](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 7.0/10

CNBC 在 2026 年末回顾中称，标普 500 从 3 月低点上涨逾 20%，于 10 月 6 日创下 7,818.93 点的收盘纪录，随后在 11 月从高位回落；美联储则在 9 月和 12 月各加息一次，将基准利率区间提高至 4.00%至 4.25%。

rss · CNBC Finance · 12月28日 17:31

**「背景」** 霍尔木兹海峡是全球能源贸易的重要咽喉要道，2026 年 2 月底爆发的伊朗战争使该海峡航运基本受阻，推高油价并重燃通胀担忧，而通胀持续高于美联储 2%的目标。

**「影响」** 据 AAA 数据，美国汽油价格在 3 月底升至每加仑 3.98 美元，圣诞前夕回落至 3.35 美元，仍比一年前高 50 美分，驾车家庭面临更高油费。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Strait_of_Hormuz_crisis">2026 Strait of Hormuz crisis - Wikipedia</a></li>

</ul>
</details>

**标签**: `#markets`, `#artificial intelligence`, `#Federal Reserve`, `#oil`, `#Nvidia`

---

<a id="item-finance-news-2"></a>
### [蚂蚁集团孵化的 RobbyAnt 完成 60 亿元 A 轮融资](https://www.reuters.com/world/asia-pacific/ant-group-founded-ai-firm-robbyant-raises-840-million-funding-round-2026-12-29/) ⭐️ 7.0/10

蚂蚁集团孵化的 AI 公司 RobbyAnt 于 12 月 29 日宣布完成 60 亿元人民币（约 8.4 亿美元）A 轮融资，20 多家战略和财务投资方参与，估值未披露。公司称，资金将主要用于开发具身原生基础模型和加快商业化部署。

telegram · zaihuapd · 12月29日 05:18

**「背景」** RobbyAnt（蚂蚁灵波科技）于 2024 年 12 月成立，由蚂蚁集团全资孵化，专注于让 AI 模型通过机器人身体感知并操作物理世界的“具身智能”。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://wangjunjian.com/posts/2026-08-05-robbyant-embodied-intelligence-research/">蚂 蚁 灵波（ Robbyant ） 具 身 智 能 深度研究报告 - 军舰的日志</a></li>

</ul>
</details>

**标签**: `#AI financing`, `#robotics`, `#venture capital`, `#China tech`, `#Ant Group`

---

## 国际科技

<a id="item-world-tech-1"></a>
### [美国国防部将长鑫存储移出 1260H“中国军事企业”名单](https://public-inspection.federalregister.gov/2026-26493.pdf) ⭐️ 8.0/10

美国国防部副部长决定将长鑫存储（CXMT）从 1260H 条款“中国军事企业”名单中移除，相关通知将于 12 月 29 日刊登于《联邦公报》。通知称，此举系遵循美国哥伦比亚特区联邦巡回上诉法院 8 月 18 日在禾赛科技诉国防部案中的判决，并称不妨碍国防部以其他或补充理由将长鑫存储重新列入名单。

telegram · zaihuapd · 12月29日 01:50

**「背景」** 第 1260H 条要求美国国防部长每年公布在美运营的“中国军事企业”名单，国防部设有该名单专页\[tool-1-2\]\[tool-1-3\]。据公开报道，长鑫存储曾于 2026 年 8 月 28 日向美国法院起诉国防部，称其与中国军方没有关联、其 DRAM 芯片用于民用和商业用途；禾赛科技及其美国子公司则于 2024 年被列入该名单，相关联邦上诉法院判决日期为 2026 年 8 月 18 日\[tool-2-2\]\[tool-1-2\]\[tool-1-1\]。

**「影响」** 按通知，长鑫存储将从 1260H 名单中移除，但通知明确不排除国防部以其他或补充理由将其重新列入。有报道提醒，不能把此次名单调整简单理解为美国对华芯片管制全面放松\[tool-3-2\]。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://law.justia.com/cases/federal/appellate-courts/cadc/25-5256/25-5256-2026-08-18.html">Hesai Technology Co., Ltd v. DOD, 25-5256 (D.C. Cir. 2026)</a></li>
<li><a href="https://caselaw.findlaw.com/court/us-dc-circuit/324152.html">HESAI TECHNOLOGY CO LTD v. UNITED STATES DEPARTMENT OF ...</a></li>
<li><a href="https://business.defense.gov/Resources/CLEAR/1260H-List/">1260H List - business.defense.gov</a></li>
<li><a href="https://swt.sc.gov.cn/sccom/c25030606/2026/8/29/48444bd43d8d42d5b1f5240c99e379c8.shtml">重磅！长鑫存储CXMT起诉美国国防部，挑战1260H清单（附原文） - 涉外...</a></li>
<li><a href="https://www.sohu.com/a/1121215779_122573192">长鑫存储被美国移出黑名单，但全球存储芯片圈为什么这么紧张</a></li>

</ul>
</details>

**标签**: `#国际科技`, `#半导体`, `#长鑫存储`, `#美国国防部`, `#监管政策`

---
{% endraw %}
