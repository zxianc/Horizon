---
layout: default
title: "Horizon Summary: 2026-12-24 (ZH)"
date: 2026-12-24
lang: zh
---

{% raw %}
> 从 76 条内容中筛选出 11 条重要资讯。

---

**AI 进展**
1. [荷兰法院命令 Meta 停止在荷兰销售智能眼镜并限制录音用于 AI 训练](#item-ai-news-1) ⭐️ 8.0/10
2. [腾讯混元发布并开源 Hy4.1 flash 模型](#item-ai-news-2) ⭐️ 8.0/10
3. [Fermion Research Neutrino-2：4.8 GB 内存中的 26B 推理模型](#item-ai-news-3) ⭐️ 7.0/10
4. [OpenAI 在 ChatGPT 与 Codex 推出声音生成](#item-ai-news-4) ⭐️ 7.0/10
5. [Datasette Edit 发布：浏览器内创建和编辑 SQLite，可选接入 Datasette Agent 与 OpenRouter](#item-ai-news-5) ⭐️ 6.0/10
6. [Fireworks AI 评测：DeepSeek V4.1 Flash 编程得分比肩 GPT-6.3 Astra，单次推理成本约 1/44](#item-ai-news-6) ⭐️ 6.0/10
7. [Claude Code Projects 新增项目间消息传递功能](#item-ai-news-7) ⭐️ 6.0/10

**财经新闻**
1. [特朗普签署农业法案，强化农业安全网并推迟 SNAP 削减](#item-finance-news-1) ⭐️ 8.0/10
2. [美国宣布中美贸易休战延长六个月至 2027 年 7 月 10 日](#item-finance-news-2) ⭐️ 8.0/10
3. [SK 海力士计划 2027 年通过基金向 AI 和半导体投资 100 亿美元](#item-finance-news-3) ⭐️ 7.0/10
4. [路透社：追觅搁置香港 IPO 并转向京东纾困](#item-finance-news-4) ⭐️ 7.0/10

---

## AI 进展

<a id="item-ai-news-1"></a>
### [荷兰法院命令 Meta 停止在荷兰销售智能眼镜并限制录音用于 AI 训练](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/) ⭐️ 8.0/10

荷兰法院已命令 Meta 停止在荷兰销售智能眼镜，并禁止其处理荷兰居民的录音或将其用于训练 AI 模型；该命令仅适用于荷兰，范围、期限与上诉状态在现有材料中未获核实。

hackernews · jacquesm · 12月24日 11:23 · [社区讨论](https://news.ycombinator.com/item?id=51036098)

**「背景」** 此前，荷兰团体已请求法院在更强隐私保障和明确录制指示落实前，立即叫停 Meta 智能眼镜销售。

**「影响」** 据 CNBC 与 AP 报道，法院以隐私风险为由要求立即停止销售（tool-2-1、tool-2-2）；实际影响限于荷兰市场，并同时禁止 Meta 处理荷兰居民录音或将其用于 AI 模型训练。

**「社区讨论」** rapnie 指出诉讼也涉及 Luxottica 和 Ray-Ban 品牌，并称后者的品牌压力鲜被提及；Vinnl 提到原告之一 The Firewall 提供了第一方报道。bluescrn 与 jjallen 质疑为何眼镜摄像头引发强烈反对而街头和商店摄像头已很普遍，BurnGpuBurn 则援引法官关于旁观者须自行判断是否被拍摄的论述。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://suryaanow.com/article/dutch-groups-launch-legal-battle-halt-sales-meta-smart-glasses">Dutch Groups Launch Legal Battle to Halt Sales of Meta Smart Glasses</a></li>
<li><a href="https://www.cnbc.com/2026/12/24/dutch-court-meta-halt-sales-smart-glasses-netherlands.html">Dutch court orders Meta to halt sales of smart glasses in ...</a></li>
<li><a href="https://apnews.com/article/netherlands-meta-glasses-ban-18dbbeb3bfd5f4401945d70ae9c43b5f">Dutch court bans sales of Meta glasses | AP News</a></li>

</ul>
</details>

**标签**: `#regulation`, `#privacy`, `#AI training data`, `#smart glasses`, `#Netherlands`

---

<a id="item-ai-news-2"></a>
### [腾讯混元发布并开源 Hy4.1 flash 模型](https://mp.weixin.qq.com/s?src=11&amp;amp;timestamp=1798096080&amp;amp;ver=7167&amp;amp;signature=MaeB1Lm*NsHIONrjx0odosrgFnXSCctkWTL68FPNWgX2w*ZB6aSSiBAEoshe8fzK-BGJpYN90u2r3bWixE25RqcUQiHplk2peY3hsnK6*pIZ7USzto7ei6sFSIaDIsH4&amp;amp;new=1&amp;amp;poc_token=HN3ELGujhgsgIcDa4snq06FfJnSwH8w_cgv5Ho_c) ⭐️ 8.0/10

12 月 24 日，腾讯混元发布并开源 Hy4.1 flash：总参数 2200 亿、每 token 激活 120 亿，支持图文输入和 100 万 token 上下文，厂商自报 OSWorld 2.1 任务成功率为 74.9%，较 Hy4 flash 提升 6.8 个百分点，定价与 Hy4 flash 持平。旗舰 Hy4 同步更新，声称减少过度思考、更省 token，价格不变。

telegram · zaihuapd · 12月24日 07:34

**「背景」** 此前的 Hy4 flash 同样为总参数 2200 亿（含 640 亿 Engram 参数）、每 token 激活 120 亿，并被腾讯称为当时最具性价比的 Hy 模型。Hy4.1 flash 延续了相同的总参数与激活参数规模，同时补充图文输入和 100 万 token 上下文，并主打办公、前端开发与电脑操作能力。

**「影响」** OSWorld 2.1 用于评估电脑操作代理在长程工作流中的表现，因此 74.9% 的分数若经独立验证，将关系到开源权重模型在办公自动化代理场景中的可用性。但该成绩目前为腾讯自报、尚无独立验证，开发者在选型时仍需在自有任务上复测。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://huggingface.co/tencent/Hy4.1-flash">tencent / Hy 4 . 1 - flash · Hugging Face</a></li>
<li><a href="https://github.com/Tencent-Hunyuan/Hy4-flash">GitHub - Tencent - Hunyuan / Hy 4 - flash · GitHub</a></li>
<li>OSWorld 2.1: Evaluating computer-use agents on long-horizon workflows</li>

</ul>
</details>

**标签**: `#open-weights`, `#model-release`, `#computer-use-agents`, `#mixture-of-experts`, `#Tencent-Hunyuan`

---

<a id="item-ai-news-3"></a>
### [Fermion Research Neutrino-2：4.8 GB 内存中的 26B 推理模型](https://www.fermionresearch.com/research/neutrino-2/) ⭐️ 7.0/10

Fermion Research 的 Neutrino-2 宣称可在 4.8 GB 内存中运行 26B 规模推理模型，定位为本地推理；目前可公开使用的仅是社区成员架设的 OpenAI 兼容演示端点，模型能力与基准尚未独立验证，推理引擎似乎为专有。

hackernews · thrtythreeforty · 12月24日 06:01 · [社区讨论](https://news.ycombinator.com/item?id=51033885)

**「背景」** 据 Fermion Research 页面，Neutrino-2 将 26.4B 参数的循环推理模型压缩约 11 倍到 4.8 GB，同时保留官方版本 98.8% 的准确率；该比较基线是官方发布版，而非其他厂商模型。页面还称，搭配 Fermion-KV 可在 6.3 GB 内存中支持 131K 上下文，并在无风扇 16 GB MacBook Air 上持续达到 102.1 tok/s。

**「影响」** 对本地开发者而言，若这些数据可复现，4.8 GB 的占用意味着中端 GPU 和笔记本也能承载 26B 级推理；但第三方整理指出，32K 上下文下依赖 Fermion-KV 时吞吐约 98.9 tok/s，去掉推测头后原始解码降至 44.4 tok/s，说明收益与特定运行时配置强相关。

**「社区讨论」** 开放性与基准可比性是主要保留意见：sbinnee 找不到该 Python 包的开源仓库，表示会继续使用 llama.cpp，并质疑其是否会明显强于 Gemma；1dom 则因对比对象是低于 2-bit 的量化版本而保持怀疑。freakynit 提供了租用 RTX 3090 上的 OpenAI 兼容公开端点，称在禁用 MTP 头、最多 8 并发下实测聚合吞吐 201.7 tok/s；mobilemidget 用 opencode 测试时速度良好，但出现反复检查代码和重复思考。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.fermionresearch.com/research/neutrino-2/">Neutrino-2: Frontier 26B Reasoning in 4.8 GB · Fermion Research</a></li>
<li>Run Neutrino-2 Locally: MacBook Air and NVIDIA GPU Setup Guide | MindStudio</li>

</ul>
</details>

**标签**: `#local inference`, `#reasoning models`, `#quantization`, `#memory efficiency`, `#proprietary engine`

---

<a id="item-ai-news-4"></a>
### [OpenAI 在 ChatGPT 与 Codex 推出声音生成](https://deploymentsafety.openai.com/sound) ⭐️ 7.0/10

OpenAI 在 ChatGPT 和 Codex 中推出声音生成，面向 Go 及以上付费方案，可按文字描述生成音效、环境声、器乐和语音；功能由新训练模型驱动，不支持编辑已有录音。系统在生成前后各设一道审查，并为音频嵌入 Google DeepMind 的 SynthID 水印；OpenAI 称自残和性内容类的综合拦截率最低，分别为 96.3% 和 96.6%。

telegram · zaihuapd · 12月24日 04:16

**「背景」** 据外部报道，该功能定位为专用文本生成音频模型，付费计划从 Go 档开始（报道称为每月 8 美元），覆盖 ChatGPT 网页与桌面端，提供立体声音效并设有用量限制。报道同时指出，目前尚无 API。

**「影响」** 对创作者和审核方而言，OpenAI 称其公开溯源验证工具可识别 OpenAI 生成内容中的 SynthID 水印或 C2PA 清单，并已支持验证受支持的音频文件。该功能本身不支持编辑已有录音。

<details><summary>参考链接</summary>
<ul>
<li>ChatGPT Sound Generation in Codex: Pricing, Limits and SynthID - i10X News</li>
<li>ChatGPT Sound Generation: Plans, Limits, Codex &amp; Rules</li>
<li>ChatGPT Sound Generation: What It Can and Can’t Make</li>
<li><a href="https://help.openai.com/en/articles/8912793-provenance-signals-in-openai-generated-content">Provenance signals in OpenAI-generated content</a></li>
<li><a href="https://openai.com/index/advancing-content-provenance/">Advancing content provenance for a safer, more ... - OpenAI</a></li>
<li><a href="https://help.openai.com/en/articles/8912793-c2pa-in-dall-e-3#.webm">Provenance signals (Content Credentials, SynthID) in OpenAI ...</a></li>

</ul>
</details>

**标签**: `#OpenAI`, `#audio generation`, `#multimodal AI`, `#SynthID`, `#content moderation`

---

<a id="item-ai-news-5"></a>
### [Datasette Edit 发布：浏览器内创建和编辑 SQLite，可选接入 Datasette Agent 与 OpenRouter](https://simonwillison.net/2026/Dec/23/datasette-edit/) ⭐️ 6.0/10

Datasette 推出浏览器工具 Datasette Edit（edit.datasette.io），用于创建、修改和清理 SQLite 数据库文件。其文件操作完全在浏览器内完成，并可选通过 Datasette Agent 后端，使用用户现有的 OpenRouter 账户进行 AI 探索和清理。

rss · Simon Willison · 12月23日 23:55

**「背景」** Datasette Edit 由 Datasette Lite 演化而来；后者通过 WebAssembly 和 Pyodide 在浏览器中运行完整的服务端 Datasette Python 应用 \[tool-1-1\]\[tool-1-2\]。新工具将目标转向完全在浏览器内运行的私有文件操作，其可选 AI 能力则依托 Datasette Agent，该项目被介绍为用于分析 SQLite 数据的 AI 助手 \[tool-2-2\]。

**「影响」** 用户可以通过浏览器直接处理 SQLite 文件；如需 AI 探索或清理，则要连接 Datasette Agent 并使用自己的 OpenRouter 账户。

<details><summary>参考链接</summary>
<ul>
<li>GitHub - simonw/datasette-lite: Datasette running in your browser using WebAssembly and Pyodide · GitHub</li>
<li>Running the full server-side Datasette Python app in the browser with service workers and Pyodide</li>
<li><a href="https://simonwillison.net/2026/Dec/5/datasette-agent/">Datasette Agent - an AI assistant for analyzing data in SQLite ...</a></li>

</ul>
</details>

**标签**: `#Datasette`, `#SQLite`, `#browser-based AI`, `#OpenRouter`, `#data cleaning`

---

<a id="item-ai-news-6"></a>
### [Fireworks AI 评测：DeepSeek V4.1 Flash 编程得分比肩 GPT-6.3 Astra，单次推理成本约 1/44](https://fireworks.ai/blog/open-models-are-rapidly-changing-the-economics-of-building-ai-agents) ⭐️ 6.0/10

Fireworks AI 于 12 月 23 日发布评测称，DeepSeek V4.1 Flash 在编程基准 DeepSWE 上得分 80%，GPT-6.3 Astra 为 77.8%，差距在统计误差内；两者的单次尝试成本分别为 0.16 美元和 6.98 美元，前者约为后者的 1/44。该结果来自厂商自发布的评测，现有证据仅为二手摘要：若仅统计每次尝试均解出的任务，Astra 领先，且成本仅包含推理费用、不含人工审核。

telegram · zaihuapd · 12月24日 03:00

**「基准背景」** DeepSWE 是 Datacurve 推出的长程软件工程基准，用原创任务考察编程代理的仓库探索和多文件修改能力。此次对比聚焦两个模型在该基准上的得分与单次尝试成本，而非同一机构的既有版本对比。

**「实际影响」** 若该结果成立，构建编程代理的团队可能以更低的单次推理成本获得接近前沿模型的基准表现，但需权衡稳定性差异，并把人工审核等未计入成本纳入总体评估。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://deepswe.datacurve.ai/">DeepSWE measures frontier coding agents on original, long-horizon...</a></li>
<li><a href="https://deepswe.net/">DeepSWE Benchmark : GPT vs Claude for Agentic Coding</a></li>

</ul>
</details>

**标签**: `#benchmark evaluation`, `#coding agents`, `#inference cost`, `#open models`, `#vendor-reported results`

---

<a id="item-ai-news-7"></a>
### [Claude Code Projects 新增项目间消息传递功能](https://x.com/ClaudeDevs/status/2135828462955081861) ⭐️ 6.0/10

据 Telegram 二手转述，Claude Code Projects 现已支持项目间互相发送消息：每个项目保持独立上下文，用户可让 Claude 向另一项目发消息并把结果带回当前对话。该功能面向 Pro、Max 和 Ultra 用户开放，但该条目未提供主公告链接、上线时间或性能细节。

telegram · zaihuapd · 12月24日 09:31

**「背景」** Claude Code 是 Anthropic 面向终端和 IDE 的智能体编程工具（tool-1-1）；第三方指南称 Projects 处于公开测试阶段，面向 Pro、Max 和 Ultra 用户，可在 claude.ai/code、桌面应用和 Claude 移动应用中使用（tool-1-3）。与此前仅在单一项目内工作的方式相比，此次更新让多个各自持有独立上下文的项目之间能够互相传递任务与结果。

**「影响」** 对开发者而言，这可能减少在多个项目之间手动复制上下文、搬运中间结果的需要，便于组织跨仓库的多项目智能体工作流。不过所给信息未说明消息如何回传、是否有调用限制或并发约束。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://claude.com/product/claude-code">Claude Code by Anthropic | AI coding agent and assistant</a></li>
<li><a href="https://omniscio.com/guides/claude-code-projects">Claude Code Projects : hand Claude a stream of work</a></li>

</ul>
</details>

**标签**: `#Claude Code`, `#AI agents`, `#developer tools`, `#multi-project workflows`, `#Anthropic`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [特朗普签署农业法案，强化农业安全网并推迟 SNAP 削减](https://www.cnbc.com/2026/12/23/trump-farm-bill.html) ⭐️ 8.0/10

特朗普签署了自 2018 年以来美国首部农业法案，为农业安全网提供支持，并推迟了对 SNAP（补充营养援助计划，即食品援助）的削减。报道称，这项法案的受益方包括乙醇行业、美国牛肉生产商和 SNAP 食品援助领取者，但报道未给出具体金额或削减规模。

rss · CNBC US · 12月23日 22:19

**「背景」** 上一部农业法案于 2018 年生效；据《纽约时报》报道，许多美国农民在 2026 年已是连续第三或第四年利润微薄，原因是化肥、燃料和农机等投入成本居高不下，而农作物价格低迷。另有报道提到，柴油和化肥价格在美伊战争期间大幅上涨，而此前特朗普与中国的贸易争端也扰乱了美国农作物出口，进一步压缩了种植者的收入。

**「影响」** 据多家媒体报道，这项为期五年的法案将原定的 SNAP 削减推迟两年，并推迟各州在 SNAP 费用分摊上的要求，从而在短期内维持对低收入家庭的食品援助；同时，法案扩大汽油中乙醇的掺混，使乙醇产业和牛肉生产商受益。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/23/us/politics/trump-farm-bill-signing.html">Trump Signs Sweeping Farm Bill Into Law With SNAP Cuts Delayed</a></li>
<li><a href="https://www.yahoo.com/news/politics/articles/trump-sign-first-farm-bill-110933073.html">Trump signs first US farm bill since 2018 as growers struggle with...</a></li>
<li>Trump signs farm bill into law, shoring up ag safety net and delaying SNAP cuts</li>
<li>A 5-year farm bill to expand ethanol in gasoline and delay SNAP changes becomes law - OPB</li>
<li>WATCH: House passes farm bill, delaying SNAP cost-sharing mandate for states | PBS News</li>

</ul>
</details>

**标签**: `#farm bill`, `#agriculture policy`, `#SNAP`, `#food assistance`, `#US policy`

---

<a id="item-finance-news-2"></a>
### [美国宣布中美贸易休战延长六个月至 2027 年 7 月 10 日](https://www.zaobao.com.sg/news/world/story20261224-10199781) ⭐️ 8.0/10

美国财政部长贝森特 12 月 23 日宣布，美中已同意将釜山贸易协议延长六个月，至 2027 年 7 月 10 日，双方将继续维持较低关税并放宽稀土等出口限制；中方尚未证实这一延期。特朗普正权衡是否签署国会通过的对华芯片出口限制法案，中方表示若签署将采取坚决措施。

telegram · zaihuapd · 12月24日 01:32

**「背景」** 釜山协议于 2025 年 10 月达成；此前特朗普政府从 2025 年初起对华加征关税，部分中国输美商品税率一度升至 145%。该协议此前已延期至 2027 年 1 月。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theguardian.com/us-news/2026/dec/23/us-china-extend-trade-truce">US and China agree to extend trade truce for another... | The Guardian</a></li>

</ul>
</details>

**标签**: `#US-China trade`, `#tariffs`, `#trade policy`, `#rare earths`, `#semiconductor export controls`

---

<a id="item-finance-news-3"></a>
### [SK 海力士计划 2027 年通过基金向 AI 和半导体投资 100 亿美元](https://www.cnbc.com/2026/12/24/sk-hynix-says-it-will-invest-10-billion-in-ai-semiconductors.html) ⭐️ 7.0/10

SK 海力士表示，将在 2027 年通过一只受管理的基金投资 100 亿美元，用于寻找核心芯片业务之外的 AI 和半导体机会。

rss · CNBC US · 12月24日 10:21

**「背景」** 该计划在监管披露文件中公布；SK 海力士主营存储芯片，此举意在核心业务之外寻找 AI 与半导体机会。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.finam.ru/publications/item/sk-hynix-investiruet-10-mlrd-v-ii-i-poluprovodniki-v-2027-godu-20261224-0952/">SK Hynix инвестирует $ 10 млрд в ИИ и полупроводники в 2027 году</a></li>

</ul>
</details>

**标签**: `#semiconductors`, `#AI investment`, `#SK Hynix`, `#corporate strategy`, `#capital allocation`

---

<a id="item-finance-news-4"></a>
### [路透社：追觅搁置香港 IPO 并转向京东纾困](https://www.reuters.com/business/retail-consumer/how-chinas-dreame-went-2-billion-state-pledges-bailout-2026-12-24) ⭐️ 7.0/10

路透社援引约 20 名知情人士报道，追觅科技在依赖地方政府基金累计承诺出资 142 亿元人民币后，已搁置 2027 年赴港 IPO 计划，并转向京东寻求纾困。

telegram · zaihuapd · 12月24日 10:17

**「背景」** 追觅科技 2017 年成立，主要生产吸尘器、吹风机等家用电器；京东集团 12 月 22 日发表声明称决定向其注资，但未披露注资金额、股权比例和投后估值。

**「影响」** 在地方基金审批收紧后，追觅员工四个月内减少约 1 万人至 1.3 万人，卫星、造车与航空业务已陆续关停。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://zh.wikipedia.org/wiki/%E8%BF%BD%E8%A7%85%E7%A7%91%E6%8A%80">追觅科技 - 维基百科，自由的百科全书</a></li>
<li><a href="https://www.sohu.com/a/1118538499_121124371">京东注资追觅能助力其走出困境吗？_公司_资金_声明</a></li>

</ul>
</details>

**标签**: `#Dreame`, `#China local government funds`, `#IPO`, `#layoffs`, `#JD.com bailout`

---
{% endraw %}
