---
layout: default
title: "Horizon Summary: 2026-12-24 (ZH)"
date: 2026-12-24
lang: zh
---

{% raw %}
> 从 77 条内容中筛选出 14 条重要资讯。

---

**AI 进展**
1. [荷兰法院下令 Meta 停售智能眼镜](#item-ai-news-1) ⭐️ 9.0/10
2. [OpenAI 在 ChatGPT 和 Codex 推出声音生成功能](#item-ai-news-2) ⭐️ 7.0/10
3. [腾讯混元开源 Hy4.1 flash：220B MoE、1M 上下文与电脑操作能力提升](#item-ai-news-3) ⭐️ 7.0/10
4. [Fermion Research 发布 Neutrino-2：26B 推理模型压缩至 4.8 GB](#item-ai-news-4) ⭐️ 6.0/10
5. [Fireworks AI 评测：DeepSeek V4.1 Flash 编程基准接近 GPT-6.3 Astra，单次成本约为其 1/44](#item-ai-news-5) ⭐️ 6.0/10
6. [Claude Code Projects 支持项目间互发消息](#item-ai-news-6) ⭐️ 6.0/10

**美股动态**
1. [CNBC：美国 11 月核心 PCE 通胀升至三年高位](#item-us-stocks-1) ⭐️ 8.0/10
2. [美中同意将贸易休战延长六个月，特朗普权衡 AI 芯片出口法案](#item-us-stocks-2) ⭐️ 7.0/10
3. [特朗普签署 2026 年农业法案，推迟 SNAP 削减](#item-us-stocks-3) ⭐️ 6.0/10
4. [SK 海力士称 2027 年将通过管理基金投资 100 亿美元于 AI 和半导体](#item-us-stocks-4) ⭐️ 6.0/10
5. [ASML 拟就美国 AI 芯片相关法案展开游说，关注对华设备销售与服务限制](#item-us-stocks-5) ⭐️ 6.0/10

**财经新闻**
1. [美国称中美同意将釜山贸易协议再延长六个月至 2027 年 7 月 10 日](#item-finance-news-1) ⭐️ 8.0/10
2. [路透社：追觅搁置 2027 年赴港 IPO，员工四个月减少约 1 万人](#item-finance-news-2) ⭐️ 8.0/10
3. [美联储首选通胀指标核心 PCE 升至三年高位](#item-finance-news-3) ⭐️ 7.0/10

---

## AI 进展

<a id="item-ai-news-1"></a>
### [荷兰法院下令 Meta 停售智能眼镜](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/) ⭐️ 9.0/10

据路透社报道，荷兰一家法院下令 Meta 立即停止在荷兰销售其智能眼镜，并禁止其处理荷兰居民的录音或将这些录音用于训练 AI 模型。该评估基于标题、来源归属和评论摘录，尚未核实裁决范围、持续时间和上诉状态。

hackernews · jacquesm · 12月24日 11:23 · [社区讨论](https://news.ycombinator.com/item?id=51036098)

**「背景」** 雷朋 Meta 是 Meta 当前的带摄像头智能眼镜产品线，而更早的 Google Glass 和 Snap Spectacles 等轻量穿戴设备曾被视为失败案例（tool-2-3）；阿姆斯特丹地区法院此次认定 Meta 未提供足够有效的隐私保障（tool-1-2），ABC 称这是对带摄像头智能眼镜最广泛的限制之一（tool-1-3）。

**「影响」** 若该命令持续生效，Meta 将失去荷兰的智能眼镜销售渠道，且涉及荷兰居民的录制内容将无法用于其 AI 训练，这会对可穿戴摄像头产品的合规设计和数据管线产生直接约束。

**「社区讨论」** 评论中，rapnie 指出诉讼对象还包括眼镜巨头 Luxottica，且雷朋品牌因很少被提及而声誉受损有限；Vinnl 称原告之一 The Firewall 提供了一手来源；bluescrn 则质疑为何眼镜摄像头引发强烈反弹而其他摄像头被接受。BurnGpuBurn 引述裁决理由称，旁观者将不得不判断普通眼镜是否为 Meta 眼镜并检查 LED 灯，jjallen 也质疑这与商店摄像头普遍存在的区别。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.com/news/articles/cqdrrd642v36o">Sale of Meta smart glasses banned in Netherlands - BBC</a></li>
<li><a href="https://www.abc.net.au/news/2026-12-24/dutch-court-bans-sale-of-meta-glasses/107536098">Dutch court bans sale of Meta glasses, citing privacy concerns</a></li>
<li><a href="https://www.nytimes.com/2023/12/13/technology/personaltech/meta-ray-ban-glasses.html">How Meta ’s New Face Camera Heralds a New Age of Surveillance...</a></li>

</ul>
</details>

**标签**: `#AI regulation`, `#privacy`, `#Meta smart glasses`, `#AI training data`, `#Netherlands/EU law`

---

<a id="item-ai-news-2"></a>
### [OpenAI 在 ChatGPT 和 Codex 推出声音生成功能](https://deploymentsafety.openai.com/sound) ⭐️ 7.0/10

OpenAI 在 ChatGPT 和 Codex 中推出声音生成功能，Go 及以上付费用户可用，可按文字描述生成音效、环境声、器乐和语音。该功能由新训练模型驱动，不支持编辑已有录音；生成前后均设审查，并嵌入 Google DeepMind 的 SynthID 水印，OpenAI 称自残和性内容类的综合拦截率最低，分别为 96.3% 和 96.6%。

telegram · zaihuapd · 12月24日 04:16

**「背景」** 在 ChatGPT 已支持回答、写作、图像和代码等能力的基础上，OpenAI 宣布 ChatGPT 与 Codex 现可接入专门为声音生成构建的模型，用于为现有项目或新项目制作音频。此次采用的 SynthID 是 Google DeepMind 用于在 AI 生成图像、音频、文本和视频中嵌入数字水印的技术。

**「影响」** 对用户而言，Go 及以上付费订阅者可直接在 ChatGPT 和 Codex 中为游戏、视频和动画生成声音素材，但无法编辑已有录音，且该模型并未作为独立模型单独提供。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://deploymentsafety.openai.com/sound/sound.pdf">Sound System Card</a></li>
<li><a href="https://community.openai.com/t/sound-generation-in-chatgpt-and-codex/1447015">Sound generation in ChatGPT and Codex - Announcements ...</a></li>
<li><a href="https://chatgpt.com/">ChatGPT : Chat , Work, Create &amp; Code with AI</a></li>
<li><a href="https://deepmind.google/models/synthid/">Google SynthID — Google DeepMind</a></li>

</ul>
</details>

**标签**: `#OpenAI`, `#audio-generation`, `#ChatGPT`, `#Codex`, `#SynthID`

---

<a id="item-ai-news-3"></a>
### [腾讯混元开源 Hy4.1 flash：220B MoE、1M 上下文与电脑操作能力提升](https://mp.weixin.qq.com/s?src=11&amp;amp;timestamp=1798096080&amp;amp;ver=7167&amp;amp;signature=MaeB1Lm*NsHIONrjx0odosrgFnXSCctkWTL68FPNWgX2w*ZB6aSSiBAEoshe8fzK-BGJpYN90u2r3bWixE25RqcUQiHplk2peY3hsnK6*pIZ7USzto7ei6sFSIaDIsH4&amp;amp;new=1&amp;amp;poc_token=HN3ELGujhgsgIcDa4snq06FfJnSwH8w_cgv5Ho_c) ⭐️ 7.0/10

腾讯 Hy 团队于 12 月 24 日发布并开源 Hy4.1 flash，主打迄今最高性价比并重点补强办公、前端开发与电脑操作；该模型总参数 2200 亿、每 token 仅激活 120 亿，支持图文输入和 100 万 token 上下文，OSWorld 2.1 任务成功率为 74.9%，较 Hy4 flash 提升 6.8 个百分点，定价持平。旗舰 Hy4 同步更新，减少过度思考、更省 token，价格不变。

telegram · zaihuapd · 12月24日 07:34

**「与前代对比」** 根据 Hy4 flash 的 GitHub 仓库，前代同样为 220B 总参数（含 64B Engram 参数）、每 token 激活 12B，并支持最高 100 万 token 上下文，因此 Hy4.1 flash 的升级重点在任务成功率与办公、电脑操作表现，而非参数规模或上下文长度。

**「实际影响」** 据 Hy4.1 flash 的 Hugging Face 模型页，其与 INT4 版本已在 Hugging Face、ModelScope 和 AtomGit 开源权重，电脑操作能力也已接入 WorkBuddy。对开发者而言，这提供了在同一参数与上下文规模下增强电脑操作和办公代理能力、并选用量化权重部署的选项；相关 OSWorld 与可用性信息仍属发布方披露口径。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/Tencent-Hunyuan/Hy4-flash">GitHub - Tencent-Hunyuan/Hy4-flash</a></li>
<li><a href="https://huggingface.co/tencent/Hy4.1-flash">tencent/ Hy 4 . 1 - flash · Hugging Face</a></li>

</ul>
</details>

**标签**: `#open weights`, `#Tencent Hunyuan`, `#MoE`, `#computer-use agents`, `#long context`

---

<a id="item-ai-news-4"></a>
### [Fermion Research 发布 Neutrino-2：26B 推理模型压缩至 4.8 GB](https://www.fermionresearch.com/research/neutrino-2/) ⭐️ 6.0/10

Fermion Research 推出 Neutrino-2，宣称这是一个 26B 参数的推理模型，可在 4.8 GB 的占用下运行。根据现有信息，其推理引擎似乎为专有且独立验证有限，因此目前更适合视为一项压缩与推理效率声明，而非已获广泛验证的突破。

hackernews · thrtythreeforty · 12月24日 06:01 · [社区讨论](https://news.ycombinator.com/item?id=51033885)

**「背景」** 相较官方发布版本，Fermion Research 称 Neutrino-2 将 26.4B 参数的循环架构模型压缩约 11 倍至 4.80 GB，并在九项基准上保留 98.8% 的准确率。官方还报告该模型在无风扇 16 GB MacBook Air 上持续约 102 tok/s，并可通过 4-bit Fermion-KV 缓存在 8 GB GPU 上支持 32K 上下文。

**「影响」** 按官方流程，用户可通过 pip 安装 fermion-research，在 Apple Silicon Mac 或 Linux NVIDIA GPU 上本地聊天，或启动 OpenAI 兼容服务；默认配置包括最高 16,384 输出 token 和内置 loop breaker。若压缩与加速数据可复现，26B 级模型将更接近消费级显存，但专有引擎与有限的独立验证仍限制其可检查性和可移植性。

**「社区讨论」** 有评论者指出其推理引擎似乎闭源、找不到 Python 包的公开仓库，因此仍选择 llama.cpp；另有用户在 RTX 3090 上测到尚可的生成速度，但观察到模型反复检查同一段代码并陷入循环。也有人质疑将其与低于 2-bit 的量化模型比较是否公平，同时有用户用租用的 RTX 3090 搭建了 OpenAI 兼容公共端点，称在 8 并发下聚合速度为 201.7 tok/s，并因模型限制在并发时关闭 MTP head。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.fermionresearch.com/research/neutrino-2/">Neutrino - 2 : Frontier 26 B Reasoning in 4 . 8 GB · Fermion Research</a></li>
<li><a href="https://huggingface.co/FermionResearch/Neutrino-2">FermionResearch/ Neutrino - 2 · Hugging Face</a></li>
<li><a href="https://news.ycombinator.com/item?id=51033885">Neutrino - 2 : Frontier 26 B Reasoning in 4 . 8 GB | Hacker News</a></li>
<li><a href="https://huggingface.co/FermionResearch/Neutrino-2">FermionResearch/ Neutrino - 2 · Hugging Face</a></li>
<li><a href="https://www.fermionresearch.com/research/neutrino-2/">Neutrino - 2 : Frontier 26B Reasoning in 4.8 GB · Fermion Research</a></li>

</ul>
</details>

**标签**: `#model compression`, `#local inference`, `#reasoning models`, `#quantization`, `#proprietary inference`

---

<a id="item-ai-news-5"></a>
### [Fireworks AI 评测：DeepSeek V4.1 Flash 编程基准接近 GPT-6.3 Astra，单次成本约为其 1/44](https://fireworks.ai/blog/open-models-are-rapidly-changing-the-economics-of-building-ai-agents) ⭐️ 6.0/10

Fireworks AI 于 12 月 23 日发布评测称，DeepSeek V4.1 Flash 在编程基准 DeepSWE 上得分为 80%，GPT-6.3 Astra 为 77.8%，两者差距在统计误差内，而单次尝试成本分别为 0.16 美元与 6.98 美元，前者约为后者的 1/44。上述数据来自厂商自评，成本仅计推理费用、不含人工审核。

telegram · zaihuapd · 12月24日 03:00

**「背景」** Fireworks 在今年 9 月已发布过一版 DeepSeek V4.1 Flash 与 GPT-6 Astra 的编程基准对比，当时报告该模型在 DeepSWE 上以每任务 0.43 美元达到与 GPT-6 Astra 相当的准确率、成本约为其 1/15（tool-1-1）；同期其在 X 上的宣传也强调这是“新的成本性能基线”，并提到该模型 552B MoE 架构与 KV 缓存改进带来的经济性（tool-1-3）。本次评测换用了更新的 GPT-6.3 Astra 作为参照，并给出更低的单次尝试成本，但两轮口径与数值不同，无法直接换算。

**「影响」** 若数据成立，低成本开源模型可在编程类智能体场景中以远低于专有模型的推理开销获得接近的基准得分，有利于高频重试的代理工作流；但 Fireworks 指出在“每次尝试都解出”的严格稳定性口径下 GPT-6.3 Astra 仍领先，且 0.16 美元的单次成本未计入人工审核，实际部署总成本可能更高。由于二手摘要缺少样本量、评测方法与重复次数等细节，这一结论的置信度有限。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://fireworks.ai/blog/deepseek-v4-1-flash-vs-astra-benchmarks">DeepSeek-V4.1-Flash vs GPT-6 Astra: Coding Benchmarks | Fireworks</a></li>
<li><a href="https://x.com/FireworksAI_HQ/status/2099940744861720581">Fireworks on X: &quot;DeepSeek-V4.1-Flash on Fireworks: Astra ...</a></li>

</ul>
</details>

**标签**: `#benchmark-evaluation`, `#coding-benchmark`, `#inference-cost`, `#open-models`, `#vendor-benchmark`

---

<a id="item-ai-news-6"></a>
### [Claude Code Projects 支持项目间互发消息](https://x.com/ClaudeDevs/status/2135828462955081861) ⭐️ 6.0/10

Claude Code Projects 现已支持项目之间互发消息：每个项目保有独立上下文，用户可直接让 Claude 向另一项目发送消息，并把结果带回当前对话。该功能面向 Pro、Max 和 Ultra 用户开放；现有信息为对 X 公告的二手转述，未给出具体版本、上线时间或技术细节。

telegram · zaihuapd · 12月24日 09:31

**「背景」** 此前 Claude Code 以单个代码库为工作对象，由 agentic search 理解项目结构与依赖，而 Projects 按项目划分对话上下文，二者此前均未体现跨项目调用能力 \(tool-1-1, tool-2-1\)。Claude Code 本身已对 Pro、Max、Ultra 以及 Team、Enterprise 和 Console 账户开放 \(tool-1-1\)。

**「影响」** 对跨仓库或多项目协作的开发者而言，这一能力可让 Claude 在当前对话中直接取回另一项目的查询结果，减少手动切换和粘贴上下文的操作。来源未说明消息如何传递、权限边界或用量限制等细节。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://claude.com/product/claude-code">Claude Code by Anthropic | AI coding agent and assistant</a></li>
<li><a href="https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects">How can I create and manage projects ? | Claude Help Center</a></li>

</ul>
</details>

**标签**: `#Claude Code`, `#AI agents`, `#Anthropic`, `#developer tools`, `#agent workflows`

---

## 美股动态

<a id="item-us-stocks-1"></a>
### [CNBC：美国 11 月核心 PCE 通胀升至三年高位](https://www.cnbc.com/2026/12/23/pce-inflation-november.html) ⭐️ 8.0/10

CNBC 于 2026 年 12 月 23 日报道，美联储偏好的通胀指标——核心 PCE——加速至三年高位。报道同时称，接受道琼斯调查的经济学家预计 11 月 PCE 环比持平、同比上涨 3.7%。

rss · CNBC US · 12月23日 15:16

**「背景」** 作为比较，CNBC 页面称核心 PCE 同比达到 3.4%的三年高位，且相关数据高于道琼斯调查的共识；Forex Factory 列出的 11 月 PCE 价格指数为环比 0.1%、同比 3.8%，而 FXStreet 报道市场此前预计核心 PCE 环比上升 0.2%、同比升 3.3%。

**「影响」** 福克斯商业报道称，11 月 PCE 数据仍处高位，并引发有关加息的讨论；《华盛顿邮报》报道称核心 PCE 同比升至 3.4%，略高于许多经济学家的预期，汽油价格下跌带来一定缓解。所给材料未提供股票、行业或股指的价格反应数据，因此无法据此确认市场影响。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/23/pce-inflation-november.html">PCE inflation November</a></li>
<li><a href="https://www.forexfactory.com/news/1446443-us-personal-income-and-outlays-november-2026">US Personal Income and Outlays, November 2026 | Forex Factory</a></li>
<li><a href="https://www.fxstreet.com/news/us-core-pce-inflation-seen-easing-slightly-unlikely-to-shift-hawkish-federal-reserve-outlook-202612230830">Breaking: US core PCE inflation rises to 3 .4% YoY in November , as...</a></li>
<li><a href="https://www.foxbusiness.com/economy/november-2026-pce-inflation-report">November PCE: Fed&#x27;s preferred inflation gauge remained ...</a></li>
<li><a href="https://www.washingtonpost.com/business/2026/12/23/core-pce-inflation-hits-3-year-high-fed-weighs-more-rate-hikes/">Core PCE inflation hits 3-year high as Fed weighs more rate ...</a></li>

</ul>
</details>

**标签**: `#US inflation`, `#PCE`, `#Federal Reserve`, `#US equities`, `#macroeconomics`

---

<a id="item-us-stocks-2"></a>
### [美中同意将贸易休战延长六个月，特朗普权衡 AI 芯片出口法案](https://www.cnbc.com/2026/12/23/trump-china-trade-truce-extension-bessent-greer.html) ⭐️ 7.0/10

据 CNBC 12 月 23 日报道，美国与中国同意将贸易休战延长六个月，至 7 月 10 日。报道同时称，美国总统特朗普正在权衡一项收紧人工智能芯片出口管制的法案。

rss · CNBC US · 12月23日 22:12

**「背景」** 路透报道称，此次延长延续了釜山贸易安排并为关税设定上限，期限长于此前两个月的安排（tool-1-1）。福克斯商业频道报道称，该休战持续至 2027 年 7 月 10 日，并称若特朗普签署两党芯片法案，北京正考虑实施稀土出口禁令（tool-1-3）。

**「影响」** 彭博社报道称，延长休战暂时稳定了美中关系，但围绕芯片管制的严厉警告仍留下再度对峙的风险（tool-2-1）。Livemint 报道称，拟议中的美国 AI 芯片出口限制及中国据报考虑的相关限制，使围绕 AI 芯片和稀土供应的紧张局势持续（tool-2-2）。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.reuters.com/world/china/us-china-agree-6-month-extension-busan-trade-pact-2026-12-23/">US, China agree to extend trade truce for six months despite ...</a></li>
<li><a href="https://www.foxbusiness.com/politics/trump-extends-china-trade-truce-chip-export-curbs">US extends China trade truce six months as Trump weighs chip ...</a></li>
<li><a href="https://www.bloomberg.com/news/articles/2026-12-24/china-threatens-to-retaliate-against-us-over-latest-tech-curbs">China Extends US Trade Truce, Delaying Showdown Over Chips</a></li>
<li><a href="https://www.livemint.com/news/us-news/uschina-trade-truce-what-it-means-for-ai-chip-exports-rare-earth-supplies-and-tariffs-and-why-fresh-tensions-persist-11798077343543.html">US-China trade truce: What it means for AI chip exports, rare ...</a></li>

</ul>
</details>

**标签**: `#US-China trade`, `#tariffs`, `#AI chips`, `#export controls`, `#semiconductors`

---

<a id="item-us-stocks-3"></a>
### [特朗普签署 2026 年农业法案，推迟 SNAP 削减](https://www.cnbc.com/2026/12/23/trump-farm-bill.html) ⭐️ 6.0/10

美国总统特朗普于 2026 年 12 月 23 日（周三）签署自 2018 年以来首份农业法案，延续农业安全网，受益方包括乙醇、美国牛肉生产商及补充营养援助计划（SNAP）受助者，同时推迟 SNAP 削减。该条目未提供美股交易日行情、期货、盘前、盘中、收盘或盘后数据，也未给出法案金额或公司层面细节。

rss · CNBC US · 12月23日 22:19

**「背景」** 白宫称该法案为 2026 年《Farm, Food, and National Security Act》，是自 2018 年以来首份全面的五年期农业法案\[1-1\]。路透社称这一规模近 1.4 万亿美元的一揽子方案更新补贴、提高农场贷款上限、允许全年销售 E15 乙醇混合汽油，并推迟将食品券成本转移给各州\[1-3\]；《纽约时报》称法案在国会长时间僵持后签署，僵持涉及推迟共和党主导的食品券削减\[1-2\]。

**「影响」** 据雅虎财经相关报道，法案强化了对作物价格大幅下跌的保护、提高联邦农场贷款上限、扩大贸易促进资金，并允许 E15 在全国全年销售，乙醇生产商和农业生产者被视为受益方\[2-1\]。ZeroHedge 称法案第 12808 条授权 E15 永久性全国全年销售，并将市场准入计划的强制性资金翻倍至 4 亿美元\[2-2\]。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-donald-j-trump-signs-the-farm-bill-into-law/">Fact Sheet: President Donald J. Trump Signs the Farm Bill ...</a></li>
<li><a href="https://www.nytimes.com/2026/12/23/us/politics/trump-farm-bill-signing.html">Trump Signs Sweeping Farm Bill Into Law With SNAP Cuts ...</a></li>
<li><a href="https://www.reuters.com/legal/government/trump-sign-first-farm-bill-since-2018-mar-a-lago-2026-12-23/">Trump signs first US farm bill since 2018 as growers struggle ...</a></li>
<li><a href="https://www.yahoo.com/news/politics/articles/trump-sign-first-farm-bill-110933073.html">Trump signs first US farm bill since 2018 as growers struggle with...</a></li>
<li><a href="https://www.zerohedge.com/political/republicans-want-doordash-snap">Republicans Want DoorDash For SNAP | ZeroHedge</a></li>

</ul>
</details>

**标签**: `#farm bill`, `#agriculture`, `#US policy`, `#ethanol`, `#SNAP`

---

<a id="item-us-stocks-4"></a>
### [SK 海力士称 2027 年将通过管理基金投资 100 亿美元于 AI 和半导体](https://www.cnbc.com/2026/12/24/sk-hynix-says-it-will-invest-10-billion-in-ai-semiconductors.html) ⭐️ 6.0/10

CNBC 于 2026 年 12 月 24 日（美国交易日）报道，SK 海力士表示将于 2027 年通过一只管理基金投资 100 亿美元，以寻求核心存储芯片业务之外的 AI 和半导体机会。报道未披露该基金的结构、管理人或具体投资项目。

rss · CNBC US · 12月24日 10:21

**「背景」** 据 Finam 援引的监管文件，SK 海力士披露的 2027 年投资金额为 100 亿美元，方式为管理基金。该报道的分析摘要将 SK 海力士描述为 AI 基础设施的关键供应商之一，包括为 AI 加速器提供高带宽内存，并将此项承诺定位为核心存储芯片业务之外的资本配置。

**「影响」** 报道未提供该基金对美国上市公司、美股指数或特定交易时段的直接影响数据，也未说明资金是否投向美国资产。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.finam.ru/publications/item/sk-hynix-investiruet-10-mlrd-v-ii-i-poluprovodniki-v-2027-godu-20261224-0952/">SK Hynix инвестирует $ 10 млрд в ИИ и полупроводники в 2027 году</a></li>

</ul>
</details>

**标签**: `#AI infrastructure`, `#semiconductors`, `#SK Hynix`, `#capital investment`, `#memory chips`

---

<a id="item-us-stocks-5"></a>
### [ASML 拟就美国 AI 芯片相关法案展开游说，关注对华设备销售与服务限制](https://www.cnbc.com/2026/12/23/asml-ai-chip-export-bill-china.html) ⭐️ 6.0/10

据 CNBC 于 2026 年 12 月 23 日报道，ASML 正推动反对一项美国立法，该立法可能限制其向中国销售和维修保养某些芯片制造设备的能力。报道将这描述为游说计划，而非已生效的监管变更，且未提供财务数据或市场交易数据。

rss · CNBC US · 12月23日 17:10

**「背景」** 据 CNBC 12 月 14 日报道，荷兰首相耶滕计划在佛罗里达 G20 峰会上向美国总统特朗普提出拟议的美国芯片制造设备限制；该提案可能限制 ASML 可在中国销售和维修保养的工具，而众议院此前否决了推动包含相关限制的国防法案的规则，规则委员会原定周一再审。据英国广播公司报道，该法案整合了 AI Overwatch Act、Chip Security Act 和 Match Act 的部分内容；据《卫报》12 月 20 日报道，参议院已通过一项出口管制法案并送交众议院。

**「影响」** 据 Yahoo Finance 报道，拟议的 MATCH Act 将针对 ASML 的深紫外光刻系统，并在现有极紫外工具限制之外增加限制，且这将是自 2024 年以来影响 ASML 出口管制规则的首次重大变化。另一篇分析称，2026 年第一季度中国占 ASML 系统销售额的 19%，低于 2025 年第四季度的 36%，影响集中在利润率较低的 DUV 产品。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/14/asml-match-act-g20-nvidia.html">Dutch oppose proposed U . S . chip curbs on ASML at G20</a></li>
<li><a href="https://www.bbc.com/news/articles/ckq66r34m9z0o">China and EU criticise US move to restrict AI chip exports</a></li>
<li><a href="https://www.theguardian.com/us-news/2026/dec/20/senate-passes-chip-export-control-bill-nvidia">US Senate passes export-control bill amid Nvidia ... | The Guardian</a></li>
<li><a href="https://finance.yahoo.com/markets/stocks/articles/match-act-puts-asml-china-170806376.html">MATCH Act Puts ASML China Revenue And Service Exposure ...</a></li>
<li><a href="https://www.faf.ae/home/2026/7/6/the-silicon-chokepoint-asml-china-and-the-geopolitics-of-the-worlds-most-important-machine">The Silicon Chokepoint: ASML , China , and the Geopolitics of the...</a></li>

</ul>
</details>

**标签**: `#semiconductors`, `#export controls`, `#China`, `#ASML`, `#Nvidia`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美国称中美同意将釜山贸易协议再延长六个月至 2027 年 7 月 10 日](https://www.zaobao.com.sg/news/world/story20261224-10199781) ⭐️ 8.0/10

美国财政部长贝森特 12 月 23 日表示，美中已同意将 2025 年 10 月达成的釜山贸易协议再延长六个月，至 2027 年 7 月 10 日；中方尚未证实这一消息。

telegram · zaihuapd · 12月24日 01:32

**「背景」** 据美方公布的内容，该协议把美国对中国商品关税从 57%降至 47%，中方则承诺增加采购美国农产品并保障稀土供应；协议此前已延期至 2027 年 1 月。

**「影响」** 若延长生效，美国进口商以及依赖稀土等出口限制放宽的企业，在 2027 年 7 月 10 日前可继续按现有关税和出口安排经营，但中方尚未确认这一点，因此安排仍存在不确定性。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://sputniknews.cn/20261224/1074796805.html">美 国财政部长： 美 国和 中 国一致同意将 贸 易 协 议 延 长半 年</a></li>

</ul>
</details>

**标签**: `#US-China trade`, `#tariffs`, `#trade policy`, `#rare earths`, `#chip export controls`

---

<a id="item-finance-news-2"></a>
### [路透社：追觅搁置 2027 年赴港 IPO，员工四个月减少约 1 万人](https://www.reuters.com/business/retail-consumer/how-chinas-dreame-went-2-billion-state-pledges-bailout-2026-12-24) ⭐️ 8.0/10

路透社援引约 20 名知情人士报道，追觅科技已搁置原定 2027 年赴港上市的计划，该计划对应的前轮估值约 700 亿元；同时公司关停卫星、造车和航空业务，员工在四个月内从约 2.3 万人减至约 1.3 万人。报道称，其旗下 Sky Factory 关联的 29 只基金中有 23 只获地方政府参投、累计承诺出资 142 亿元，今年 6 月地方基金审批收紧后，公司资金链受阻，随后转向京东寻求纾困。

telegram · zaihuapd · 12月24日 10:17

**「背景」** 据多家媒体报道，京东于 2026 年 12 月 22 日宣布向陷入资金困境的追觅注资，拟按约 50 亿元的投前估值出资 20 亿至 30 亿元，形式包括可转债和折价采购库存；这一估值较半年前约 700 亿元的预期缩水逾九成。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://cj.sina.com.cn/articles/view/7095179294/1a6e7d81e06802wtio">京东拟20至30亿注资追觅科技，投前50亿较700亿预期缩水超九成</a></li>

</ul>
</details>

**标签**: `#追觅科技`, `#地方国资基金`, `#港股IPO`, `#企业纾困`, `#裁员`

---

<a id="item-finance-news-3"></a>
### [美联储首选通胀指标核心 PCE 升至三年高位](https://www.cnbc.com/2026/12/23/pce-inflation-november.html) ⭐️ 7.0/10

CNBC 报道，美联储偏好的通胀指标核心 PCE 在 11 月升至三年高位；道琼斯调查的经济学家此前预计，11 月 PCE 环比持平、同比上涨 3.7%。

rss · CNBC Economy · 12月23日 15:16

**「背景」** 个人消费支出（PCE）价格指数衡量美国消费者支出中的价格变化，是美联储判断通胀时最看重的指标。

**「影响」** 此前美联储已在 12 月加息，并表示不会就此止步，因此这一通胀读数关系到市场对后续利率路径的预期，以及家庭和企业借贷成本的可能走向。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/09/fed-rate-decision-december-2026-live-updates.html">Fed interest rate decision December 2026: Live updates - CNBC</a></li>

</ul>
</details>

**标签**: `#US inflation`, `#PCE`, `#Federal Reserve`, `#monetary policy`, `#economic data`

---
{% endraw %}
