---
layout: default
title: "Horizon Summary: 2026-12-24 (ZH)"
date: 2026-12-24
lang: zh
---

{% raw %}
> 从 37 条内容中筛选出 11 条重要资讯。

---

**科技新闻**
1. [逆向解析 1980 年代圣诞乐曲芯片](#item-tech-news-1) ⭐️ 8.0/10
2. [Shellvetica：在 TrueType 字体中实现响应式类 Shell 界面](#item-tech-news-2) ⭐️ 8.0/10
3. [荷兰法官立即禁止 Meta 眼镜销售](#item-tech-news-3) ⭐️ 7.0/10
4. [黄仁勋称英伟达将转型为前沿 AI 模型公司并出租芯片](#item-tech-news-4) ⭐️ 7.0/10
5. [Neutrino-2：26B 推理模型宣称压缩至 4.8 GB](#item-tech-news-5) ⭐️ 7.0/10
6. [Paged Out 第 10 期：Windows 路径与 PRNG 缺陷](#item-tech-news-6) ⭐️ 7.0/10
7. [VectorWare 称普通 Rust 基准快过优化 CUDA](#item-tech-news-7) ⭐️ 7.0/10
8. [美国国会通过 S. 6088，收紧对华芯片出口管制](#item-tech-news-8) ⭐️ 7.0/10
9. [腾讯混元开源 Hy4.1 flash，电脑操作能力提升](#item-tech-news-9) ⭐️ 7.0/10

**财经新闻**
1. [路透社：追觅搁置赴港 IPO，转向京东纾困](#item-finance-news-1) ⭐️ 8.0/10
2. [美方宣布中美贸易休战延长六个月至 2027 年 7 月](#item-finance-news-2) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [逆向解析 1980 年代圣诞乐曲芯片](http://www.righto.com/2021/12/reverse-engineering-tiny-1980s-chip.html) ⭐️ 8.0/10

这篇 2021 年的技术长文对一颗 1980 年代能播放圣诞曲调的微型芯片进行逆向工程，内容覆盖其裸片结构与电路设计。文章面向硬件和低层系统读者，重点是展示这类极简芯片如何实现乐曲播放，而非发布新产品或报告行业级突破。

hackernews · hasheddan · 12月23日 20:02 · [社区讨论](https://news.ycombinator.com/item?id=51028154)

**「背景」** 据 Ken Shirriff 的博客，文中的对象是 1980 年代的 UM66T 旋律芯片，原本面向贺卡和玩具等应用，可播放三首圣诞旋律；他在 2021 年 12 月将其开盖后进行了分析。

**「社区讨论」** 评论者惊叹这类低成本芯片用移位寄存器节省晶体管，却仍留有测试触点，并追问当年需要多少工程师、设计投入为何与预期售价不相称。也有人报告这些贺卡音频芯片常被改用于控制电子茶灯的闪烁频率。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.righto.com/2021/12/?m=1">Ken Shirriff &#x27;s blog: December 2021</a></li>

</ul>
</details>

**标签**: `#reverse engineering`, `#hardware`, `#integrated circuits`, `#retrocomputing`, `#die analysis`

---

<a id="item-tech-news-2"></a>
### [Shellvetica：在 TrueType 字体中实现响应式类 Shell 界面](https://eieio.games/shellvetica/) ⭐️ 8.0/10

实验性项目 Shellvetica 将类 shell 的命令交互放进 TrueType 字体，供开发者在浏览器演示中体验这一非传统实现。输入以 \`$\` 开头，示例 \`$ ls \\echo foo &gt; bla.txt \\ls \\cat bla.txt\` 的最后一行输出 \`foo\`；修改前面命令的参数或重定向目标后，后续输出会立即更新。有评论者将其概括为伪装成 shell 的函数式、响应式数据模型。

hackernews · samwho · 12月23日 17:13 · [社区讨论](https://news.ycombinator.com/item?id=51025885)

**「背景」** TrueType 字体本来就允许通过指令脚本进行字形微调（hinting），因此把计算逻辑放进字体并非全无先例。Shellvetica 则利用 TrueType shaping 承载命令环境，项目页面将其描述为运行在字体中的现代、可移植、类 Unix 操作系统。

**「影响」** 对尝试浏览器演示的用户，关键限制在输入方式：普通 Enter 不会提交命令，必须用空格加反斜杠代替回车，按常规换行分多行也会失败；单行或分号连接的命令则能正常工作。

**「社区讨论」** 评论者最看重其响应式模型：修改先前命令会即时改变后续输出，而不只是静态演示。有人称赞它在不使用 HarfBuzz 或 WebAssembly 的情况下实现这一点，并提到同样把计算放进字体的 llama.ttf 作为参照。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://eieio.games/shellvetica/">The Shellvetica Font Operating System</a></li>
<li><a href="https://news.ycombinator.com/item?id=51025885">Shellvetica | Hacker News</a></li>

</ul>
</details>

**标签**: `#TrueType fonts`, `#shell emulation`, `#font shaping`, `#reactive programming`, `#experimental software`

---

<a id="item-tech-news-3"></a>
### [荷兰法官立即禁止 Meta 眼镜销售](https://www.thefirewall.eu/en/articles/offlimits-en-the-firewall-winnen-kort-geding-rechter-verbiedt-meta-bril-per-direct) ⭐️ 7.0/10

据 The Firewall 报道，荷兰一名法官以隐私为由裁定立即禁止 Meta 智能眼镜在荷兰销售。社区中的一份译文称，该禁令仅针对 Meta、仍可上诉，法院还认定 Meta 未妥善保护被录制者的隐私，违反荷兰隐私法规 AVG（GDPR 的荷兰实施法）。报道没有给出完整判决范围，也未说明已售设备是否会被禁用；就现有信息看，最明确的是销售层面的即时禁令。

hackernews · Vinnl · 12月24日 11:35 · [社区讨论](https://news.ycombinator.com/item?id=51036197)

**「背景」** 在裁决前，阿姆斯特丹简易法院于 11 月 26 日听取辩论，并计划最迟于 12 月 24 日宣判（tool-1-1）。荷兰消费者组织 Consumentenbond 曾要求 Meta 在两周内调整眼镜及其默认设置，否则将面临销售禁令，并为盲人和视障用户设置豁免（tool-1-2）；2026 年 10 月，连锁零售商 Hans Anders 已因隐私担忧在荷兰和比利时停售 Ray-Ban Meta（tool-1-3）。

**「影响」** 据社区译文，禁令针对销售且仅列 Meta 为对象，因此直接影响集中在销售端；Meta 可上诉，但报道未说明上诉是否会暂停执行，也未说明已售设备能否继续使用。

**「社区讨论」** 评论区的焦点之一是为何禁 Meta 眼镜却不禁行车记录仪或门铃摄像头：有用户认为后两者通常持续录制、不依赖指示灯，另一名用户则援引荷兰刑法相关条款（第 139a–b、441b 条）称隐蔽拍摄陌生人和录制音频本已构成犯罪。也有评论引用法官的说明，认为 Meta 眼镜普及后，旁观者将不得不判断普通外观的眼镜是否为拍摄设备，并把这一判断负担视为禁令理由。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://promptednews.com/en/regulation/dutch-court-weighs-meta-smart-glasses-ban-ruling-december-24">Meta smart glasses face Dutch ban ruling December 24</a></li>
<li><a href="https://tokenstrom.com/posts/meta-s-ai-glasses-in-court-why-the-wearer-not-meta-usually-takes-the-b/">Meta &#x27;s AI glasses in court : why the wearer, not Meta , usually takes...</a></li>
<li><a href="https://unn.ua/en/news/in-the-netherlands-and-belgium-one-of-the-chains-has-suspended-sales-of-meta-smart-glasses-what-it-fears">In the Netherlands and Belgium, one of the chains suspended sales of...</a></li>

</ul>
</details>

**标签**: `#Meta smart glasses`, `#privacy law`, `#EU regulation`, `#wearable AI`, `#Netherlands court ruling`

---

<a id="item-tech-news-4"></a>
### [黄仁勋称英伟达将转型为前沿 AI 模型公司并出租芯片](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda) ⭐️ 7.0/10

据 vectorwire 的报道（依据标题与访谈片段，无完整公告正文），黄仁勋表示英伟达将把自己定位为前沿 AI 模型公司，并点名 Perplexity、Mistral、Cognition 等公司在 Nemotron 基础上构建模型，还称 Nemotron-4「将让我们非常接近前沿」。在芯片管控上，他进一步表示，凡是有疑问的地方，英伟达都会在整条供应链上保留技术所有权，从「出售产品」转向「出租产品」，并在整个生命周期内监控，希望以此建立「全球最大的经常性收入业务之一」。目前没有正式声明给出时间表、产品形态或定价，且这些表态来自转述的访谈引语。

hackernews · theanonymousone · 12月24日 11:33 · [社区讨论](https://news.ycombinator.com/item?id=51036170)

**「背景」** Nemotron 是英伟达自有的前沿模型家族；据 CNBC 报道，英伟达今月初发布了开放权重的 Nemotron 4，此前的 Nemotron 3 于 2025 年 12 月发布。推动这一转向的竞争压力也已被公开指出：英伟达最大的客户正与 Alphabet、Broadcom 合作自研芯片，AI 实验室则在把代码迁移到 AMD 的芯片上。

**「影响」** 根据《金融时报》和《The Register》本月报道，黄仁勋提出「重大」商业模式变更：对引发出口疑虑的客户，英伟达将不直接出售 GPU，而是由自己保有产权、以出租或交付整套受监控系统的方式提供算力，目标是堵住硬件流向中国的漏洞。对依赖外部 GPU 的区域云服务商与海外客户而言，这意味着从买断算力变为长期租约，对芯片的可移植性、使用限制和长期成本都需要重新评估。

**「社区讨论」** 评论区意见分歧明显：有人欢迎 OpenAI 和 Anthropic 多一个竞争者，但质疑英伟达与自身客户直接竞争（并以 3dfx 的结局作类比），同时猜测这是在客户自研 GPU 与 ASIC 之下的被迫之举。另有评论反驳「前沿」说法，援引 Artificial Analysis 排行榜称被引作例子的 Mistral 5 即便能力再强也不属于前沿模型、落后于 DeepSeek 4.1 Flash；还有人质疑「全生命周期监控」能否阻止空壳公司在美国租芯片再转运中国的做法。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/01/nvidia-nemotron-4-open-models.html">Nvidia announces Nemotron 4 open models with Huang back as CEO</a></li>
<li><a href="https://finance.yahoo.com/markets/stocks/articles/nvidia-must-become-frontier-lab-123525803.html">Nvidia Must Become a Frontier Lab “Faster Than Frontier Labs Are...”</a></li>
<li><a href="https://www.ft.com/content/bf8e3cbe-e96a-4705-a0e2-2f7e47912252?syn-25a6b1a6=1">Nvidia proposes renting its chips to foreign customers to ...</a></li>
<li><a href="https://www.theregister.com/systems/2026/12/11/nvidia-wont-sell-gpus-to-regional-cloud-providers-will-ship-entire-systems-it-owns-instead/5315995">Nvidia won’t sell GPUs to ‘regional cloud providers’ - will ...</a></li>
<li><a href="https://economictimes.indiatimes.com/tech/technology/nvidia-to-retain-ownership-of-ai-chips-where-export-questions-arise-jensen-huang/articleshow/136957499.cms">Nvidia to retain ownership of AI chips where export questions ...</a></li>

</ul>
</details>

**标签**: `#NVIDIA`, `#AI industry`, `#frontier models`, `#business strategy`, `#chip licensing`

---

<a id="item-tech-news-5"></a>
### [Neutrino-2：26B 推理模型宣称压缩至 4.8 GB](https://www.fermionresearch.com/research/neutrino-2/) ⭐️ 7.0/10

Fermion Research 展示了 Neutrino-2，声称这个 26B 参数推理模型可在 4.8 GB 内存中运行，面向内存受限的本地部署场景。相关讨论集中在本地推理吞吐和专有服务引擎上；由于目前缺少可供核查的技术细节，这一效率主张应视为厂商声明，而非独立验证结果。

hackernews · thrtythreeforty · 12月24日 06:01 · [社区讨论](https://news.ycombinator.com/item?id=51033885)

**「背景」** 据 Fermion Research 的介绍页面和 Hugging Face 模型页，Neutrino-2 是 26.4B 参数的循环架构（looped architecture）推理模型，经约 10.87 倍压缩后为 4.80 GB；厂商还宣称其在九项基准上保留官方版本 98.8% 的准确率。该页面称，模型在无风扇 16 GB MacBook Air 上可达 100 tok/s 以上、单张 H100 上达 2,073 tok/s，并可用 Fermion-KV 以 6.3 GB 内存支持 131K 上下文。上述性能与精度数字均为 Fermion Research 的声明，尚非独立验证结果。

**「影响」** 对希望在本地运行大模型的开发者而言，这一宣称若能在真实工作负载中复现，内存受限的消费级设备将多出一个 26B 级推理模型选项；但采用前需确认专有推理引擎的许可与可审计性，并验证宣传吞吐在并发和上下文长度增加时是否仍成立。

**「社区讨论」** 有评论者质疑其引擎似乎是专有的、未找到 Python 包的公开仓库，并表示仍倾向使用 llama.cpp；也有测试者称在 RTX 3090 上吞吐表现不错，但模型会反复检查代码、陷入循环。另一位评论者提供的公开演示在租用的 RTX 3090 上以最多 8 个并发请求运行，并因模型限制在并发时无法启用 MTP head。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.fermionresearch.com/research/neutrino-2/">Neutrino - 2 : Frontier 26 B Reasoning in 4 . 8 GB · Fermion Research</a></li>
<li><a href="https://huggingface.co/FermionResearch/Neutrino-2">FermionResearch/ Neutrino - 2 · Hugging Face</a></li>

</ul>
</details>

**标签**: `#local AI`, `#LLM inference`, `#model compression`, `#reasoning models`, `#proprietary tooling`

---

<a id="item-tech-news-6"></a>
### [Paged Out 第 10 期：Windows 路径与 PRNG 缺陷](https://pagedout.institute/download/PagedOut_010.pdf) ⭐️ 7.0/10

Paged Out 第 10 期已以 PDF 形式发布，收录多篇一页式技术短文。读者讨论显示，本期涉及 Windows 命名空间与路径处理、Sega Genesis《Monopoly》中的 PRNG 缺陷，以及跨语言命令行解析等主题。

hackernews · todsacerdoti · 12月23日 20:57 · [社区讨论](https://news.ycombinator.com/item?id=51028780)

**「背景」** Paged Out\! 是由社区制作的免费实验性技术杂志，采用“一篇文章一页”的形式，主题覆盖编程技巧、安全、复古计算等。

**「社区讨论」** 有读者称，读几篇一页短文收获超过上个月在 HN 浏览的内容；另一名读者报告了 Windows 扩展长度前缀 \`\\\\?\\\` 的实际兼容性问题：多数文件 API 支持它，但并非全部，MoveFile 可移动带该前缀的 DLL，LoadLibrary 却未必接受。还有读者指出，Sega Genesis《Monopoly》的 PRNG 缺陷使 \(2,2\) 和 \(3,3\) 无法掷出，但对子总体比例仍正确，因此进出监狱的概率不受影响，并称赞“Command Line Parsing as a Cross-Language Idiom”一文。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://pagedout.institute/">Paged Out!</a></li>

</ul>
</details>

**标签**: `#technical zine`, `#Windows internals`, `#PRNG`, `#command-line parsing`, `#software engineering`

---

<a id="item-tech-news-7"></a>
### [VectorWare 称普通 Rust 基准快过优化 CUDA](https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/) ⭐️ 7.0/10

VectorWare 发布博客，声称一份用普通 Rust 写成的序列比对实现击败了优化过的 CUDA 代码。由于作者代码未公开，Hacker News 评论者只能自行复现；他们报告 CUDA 基线仍有约 30% 的优化空间，且 C++26 std::simd 版本可达到相近速度，因此该结果应视为有争议的厂商基准声明。

hackernews · solaarphunk · 12月23日 16:29 · [社区讨论](https://news.ycombinator.com/item?id=51025260)

**「背景」** Smith–Waterman 是蛋白质序列数据库搜索常用的动态规划算法，NVIDIA 在 Hopper 架构中为其加入了专门的 DPX 指令，CUDASW++ 4.0 则是这一负载常用的 CUDA 基准库。VectorWare 的测试把原本面向 CPU 的开源 Rust 库 hyalite 用标准线程和可移植 SIMD 适配到该基准；其核心论点是，按 CPU 向量单元方式编写的 Rust 代码也能在 GPU 上高效运行。

**「社区讨论」** 一位评论者称，在无法查看作者代码的情况下，用自动化工具花 2–3 小时优化 CUDASW++，就把该基准性能提高了约 30%，足以覆盖 Rust 实现声称的优势；另一位把实现移植到 C++26 std::simd 后得到相同的校验和与相近耗时（C++ 约 5.0–5.2 秒，Rust 约 5.2–5.8 秒），并指出 Rust 版本仍需 nightly 的 portable\_simd，而 std::simd 已进入 C++26 标准。也有评论者认为，这项工作的可取之处在于把 GPU warp 当作 CPU 向量单元来理解，而不是沿用 CUDA 的 SIMT 线程心智模型。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/">Beating optimized CUDA by 18% with ordinary Rust - VectorWare</a></li>
<li><a href="https://daily.steinslab.io/en/events/2026-12-24-rust-beating-cuda/">Ordinary Rust Beating Optimized CUDA? Inside VectorWare&#x27;s ...</a></li>

</ul>
</details>

**标签**: `#Rust`, `#CUDA`, `#SIMD`, `#GPU programming`, `#performance optimization`

---

<a id="item-tech-news-8"></a>
### [美国国会通过 S. 6088，收紧对华芯片出口管制](https://newsletter.semianalysis.com/p/congress-is-sleepwalking-into-war) ⭐️ 7.0/10

美国参议院在《国防授权法案》折中文本未达到终止辩论门槛（56 比 42）后，于 12 月 20 日以一致同意方式通过独立法案 S. 6088，众议院次日以 331 比 0 通过并送交总统特朗普；该法案将 MATCH、BLADE、强化版远程访问安全法案（Super RASA）、AI OVERWATCH、Chip Security Act 及 4 倍 ECRA 处罚等打包，要求美国商务部工业与安全局（BIS）在 60 天内就远程访问管制发布最终规则。此前，BIS 已于 11 月 19 日发布远程访问临时最终规则（合规截止 2 月 17 日），对马来西亚、新加坡、泰国、印尼和巴西的芯片出货增加许可要求，并在 12 月 18 日将 47 家实体列入实体清单。国会还于 12 月 16 日完成对 Chip EQUIP 的通过，禁止 CHIPS 法案受资助者采购由受关注外国实体制造的晶圆厂设备。SemiAnalysis 的评论认为，这些行动是对华施压的升级，并警告国会推进过度，且 BIS 缺乏执行新权力的预算和技术人员。

rss · Semianalysis · 12月23日 14:03

**「背景」** 该法案的核心是要求 BIS 对特定集成电路的出口、再出口和境内转移实施许可。S. 6088 把此前分别推进的 AI Overwatch Act、Remote Access Security Act（RASA）、MATCH Act、Chip Security Act 和 BLADE Act 等提案合并为一揽子立法；在参议院通过前，这些条款原本被纳入《国防授权法案》的折中文本。

**「影响」** 若法案签署，BIS 须在 60 天内发布远程访问最终规则，芯片企业和云服务商需就受控芯片的出口、再出口、境内转移及远程访问安排申请许可或调整业务。据 CNBC 报道，对芯片制造设备的限制可能促使中国在 2027 年将报复扩大到科技以外领域；Forbes 报道称，中国正考虑稀土出口禁令并威胁反制，荷兰政府也将被迫实施更严格的出口限制。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.congress.gov/119/bills/s6088/BILLS-119s6088es.pdf">S. 6088</a></li>
<li><a href="https://www.steptoe.com/en/news-publications/international-compliance-blog/congress-passes-sweeping-export-controls-package-with-key-details-to-follow-in-bis-rulemaking.html">Congress Passes Sweeping Export Controls Package, with Key ...</a></li>
<li><a href="https://thenextweb.com/news/senate-passes-chip-export-controls-overwatch-match-chip-security-act">US Senate passes AI chip export curbs, and the House ... - TNW</a></li>
<li><a href="https://www.cnbc.com/2026/12/22/chip-export-controls-china.html">AI chip export bill: Why, when, and how China may choose to ...</a></li>
<li><a href="https://www.forbes.com/sites/siladityaray/2026/12/23/china-reportedly-weighs-rare-earth-export-ban-as-trump-expresses-doubts-about-ai-chip-bill/">China Considers Rare Earth Export Ban As Trump Declines To ...</a></li>
<li><a href="https://www.forbes.com/sites/siladityaray/2026/12/22/china-threatens-retaliation-after-congress-passes-sweeping-ai-chip-export-curbs/">China Threatens Retaliation After Congress Passes Sweeping AI ...</a></li>

</ul>
</details>

**标签**: `#semiconductor export controls`, `#AI hardware`, `#China policy`, `#chip supply chain`, `#regulation`

---

<a id="item-tech-news-9"></a>
### [腾讯混元开源 Hy4.1 flash，电脑操作能力提升](https://mp.weixin.qq.com/s?src=11&amp;amp;timestamp=1798096080&amp;amp;ver=7167&amp;amp;signature=MaeB1Lm*NsHIONrjx0odosrgFnXSCctkWTL68FPNWgX2w*ZB6aSSiBAEoshe8fzK-BGJpYN90u2r3bWixE25RqcUQiHplk2peY3hsnK6*pIZ7USzto7ei6sFSIaDIsH4&amp;amp;new=1&amp;amp;poc_token=HN3ELGujhgsgIcDa4snq06FfJnSwH8w_cgv5Ho_c) ⭐️ 7.0/10

腾讯混元于 12 月 24 日发布并开源 Hy4.1 flash，重点提升日常办公、前端开发和电脑操作能力。该模型采用 2200 亿总参数、每 token 激活 120 亿参数的稀疏 MoE 架构，支持图文输入和 100 万 token 上下文。腾讯称其在 OSWorld 2.1 上的任务成功率为 74.9%，较 Hy4 flash 提升 6.8 个百分点，且定价与 Hy4 flash 持平。旗舰 Hy4 同步更新，官方称减少了过度思考并更节省 token，价格保持不变。

telegram · zaihuapd · 12月24日 07:34

**「背景」** 此次升级的直接前代是 Hy4 flash。腾讯混元在 Hugging Face 与 GitHub 的 Hy4 flash 模型卡中将其定位为当时最具性价比的 Hy 模型；Hy4.1 flash 的模型卡沿用其 2200 亿总参数（含 640 亿 Engram 参数）、120 亿激活参数和 100 万 token 上下文的规格。

**「影响」** 对评估电脑操作智能体的团队而言，74.9% 的 OSWorld 2.1 成绩可作为筛选候选模型的信号：该基准在真实 Ubuntu 桌面上覆盖 LibreOffice、Chrome、Thunderbird、VS Code 和 GIMP 等应用的 369 项任务。但这一数字是腾讯自报、尚未独立复现，而且腾讯此前 Hy4 的同类成绩也属于企业自报结果；因此，团队在将模型部署到自有桌面任务前，仍需自行验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/Tencent-Hunyuan/Hy4.1-flash">GitHub - Tencent-Hunyuan/Hy4.1-flash</a></li>
<li><a href="https://github.com/Tencent-Hunyuan/Hy4-flash">GitHub - Tencent-Hunyuan/Hy4-flash</a></li>
<li><a href="https://huggingface.co/tencent/Hy4-flash">tencent/Hy4-flash · Hugging Face</a></li>
<li><a href="https://zandigital.in/computer-use-agents-osworld-readiness">Computer Use Agents : OSWorld Says Which Tasks Are Ready</a></li>
<li><a href="https://startupfortune.com/tencent-launches-hunyuan-hy4-with-vision-and-the-ability-to-click-through-apps/">Tencent launches Hunyuan Hy4 with vision and the... - Startup Fortune</a></li>

</ul>
</details>

**标签**: `#open-source models`, `#mixture-of-experts`, `#computer-use agents`, `#Tencent Hunyuan`, `#long-context LLM`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [路透社：追觅搁置赴港 IPO，转向京东纾困](https://www.reuters.com/business/retail-consumer/how-chinas-dreame-went-2-billion-state-pledges-bailout-2026-12-24) ⭐️ 8.0/10

路透社援引约 20 名知情人士报道，追觅科技已搁置原定 2027 年的赴港 IPO 计划（前轮估值约 700 亿元），并在融资受阻后转向京东纾困。报道称，追觅旗下 Sky Factory 关联的 29 只基金中有 23 只获地方政府参投、累计承诺出资 142 亿元，内部软件显示其员工四个月内减少约 1 万人至 1.3 万人。

telegram · zaihuapd · 12月24日 10:17

**「背景」** 追觅以扫地机器人起家，不到十年成长为全球性品牌，曾投入 1000 万美元投放超级碗广告并聘请球星 C 罗代言。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.reuters.com/business/retail-consumer/how-chinas-dreame-went-2-billion-state-pledges-bailout-2026-12-24/">How China&#x27;s Dreame went from $2 billion in state pledges to ...</a></li>

</ul>
</details>

**标签**: `#追觅科技`, `#地方国资`, `#IPO搁置`, `#裁员`, `#京东纾困`

---

<a id="item-finance-news-2"></a>
### [美方宣布中美贸易休战延长六个月至 2027 年 7 月](https://www.zaobao.com.sg/news/world/story20261224-10199781) ⭐️ 7.0/10

美国财政部长贝森特 12 月 23 日宣布，美中同意将釜山贸易协议延长六个月至 2027 年 7 月 10 日，继续维持较低关税并放宽稀土等出口限制；中方尚未证实这一安排。

telegram · zaihuapd · 12月24日 01:32

**「背景」** 釜山协议于 2025 年 10 月达成，此前一次延期原定至 2027 年 1 月。此次延期之际，特朗普正权衡是否签署国会通过的对华人工智能芯片出口限制法案，中方称若签署将采取坚决措施。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.reuters.com/world/china/us-china-agree-6-month-extension-busan-trade-pact-2026-12-23/">US and China agree on 6-month extension of Busan trade pact</a></li>
<li><a href="https://www.cnbc.com/2026/12/23/trump-china-trade-truce-extension-bessent-greer.html">Trump’s U.S.-China trade truce extended by six months ...</a></li>
<li><a href="https://www.nytimes.com/2026/12/21/us/politics/ai-chips-exports-bill.html">House Unanimously Votes to Tighten Chip Export Restrictions</a></li>

</ul>
</details>

**标签**: `#US-China trade`, `#tariffs`, `#trade policy`, `#rare earths`, `#chip export controls`

---
{% endraw %}
