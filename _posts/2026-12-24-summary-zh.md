---
layout: default
title: "Horizon Summary: 2026-12-24 (ZH)"
date: 2026-12-24
lang: zh
---

{% raw %}
> 从 38 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [Shellvetica：把可交互 Shell 塞进 OpenType 字体](#item-tech-news-1) ⭐️ 8.0/10
2. [普通 Rust SIMD 胜过优化 CUDA 的宣称遭质疑](#item-tech-news-2) ⭐️ 8.0/10
3. [Neutrino-2：26B 推理模型压缩至 4.8 GB](#item-tech-news-3) ⭐️ 7.0/10
4. [荷兰法院命令 Meta 停止在荷兰销售智能眼镜](#item-tech-news-4) ⭐️ 7.0/10
5. [Paged Out 第 10 期发布，收录多篇单页技术文章](#item-tech-news-5) ⭐️ 7.0/10
6. [Ken Shirriff 拆解 1980 年代圣诞旋律芯片](#item-tech-news-6) ⭐️ 7.0/10
7. [美国会通过 S.6088，收紧芯片出口管制](#item-tech-news-7) ⭐️ 7.0/10
8. [腾讯混元开源 Hy4.1 flash，增强办公与电脑操作](#item-tech-news-8) ⭐️ 7.0/10

**财经新闻**
1. [美方称中美贸易休战再延长六个月至 2027 年 7 月 10 日](#item-finance-news-1) ⭐️ 8.0/10
2. [路透社：追觅依赖 142 亿元地方国资扩张，IPO 搁置后转向京东纾困](#item-finance-news-2) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Shellvetica：把可交互 Shell 塞进 OpenType 字体](https://eieio.games/shellvetica/) ⭐️ 8.0/10

Shellvetica 是一个实验性项目，它把一个能响应编辑操作的 shell 环境实现在 TrueType/OpenType 字体文件内部：用户在渲染出的文字里直接改写命令，模拟的 shell 输出会随之实时更新，其中包含文件系统模拟和响应式的数据模型。项目同时提供浏览器内的交互式演示，据其介绍与社区讨论，演示未使用 WebAssembly，也没有依赖 HarfBuzz。目前的互动演示有明确限制：状态示例只能在单行命令中成立；有评论者按常规换行写 \`echo hi &gt; example.txt\` 后再 \`cat example.txt\` 时收到“文件不存在”，改写成 \`echo hi &gt; art/example.txt; cd art; cat example.txt\` 这样的单行命令后才正常。

hackernews · samwho · 12月23日 17:13 · [社区讨论](https://news.ycombinator.com/item?id=51025885)

**「背景」** 传统上字体文件只负责字形与其排布，而 OpenType 提供了 GSUB（字形替换）和 GPOS（字形定位）等特性，使排版引擎可以根据上下文替换和摆放字形——Shellvetica 正是仅用这两类特性来承载逻辑，不依赖 JavaScript 或 WebAssembly。其官方页面称，下载并安装该字体后，在任意文本编辑器里选择 Shellvetica，即可把该编辑器变成 shell 环境，且字体使用了 Wei Huang 的 Fragment Mono 的字形。

**「影响」** 这种做法意味着运行时完全依赖宿主编辑器或排版引擎对 OpenType 上下文字形替换的应用，因此想复现或使用它的开发者受制于所选编辑器的排布行为；从评论者的实测看，浏览器演示要求把命令写成单行（用分号串联），跨行输入的示例并不会产生持久化文件。

**「社区讨论」** 评论者 xg15 演示了其“假装是 shell 的响应式数据模型”特性：用反斜杠分隔的多行命令写入 \`bla.txt\` 后，回头把 \`echo foo\` 改成 \`echo foooo\`，或把重定向文件名改成 \`blaaaa.txt\`，下方输出都会立即更新，并称这一点“挺酷”。ilaksh 表示，在不使用 HarfBuzz 和 WebAssembly 的情况下做到这一点令人印象深刻，并提到 llama.ttf 作为在字体里运行 WebAssembly、甚至运行 LLM 的相关例子；datagreed 则提问其实现原理，称此前不知道 TrueType 字体支持任何脚本式逻辑。

<details><summary>参考链接</summary>
<ul>
<li>フォントファイルの中でUnixが动く？JSゼロ・4.3MBの「Shellvetica」をバイナリ解析して仕组みを暴く #Python - Qiita</li>
<li>The Shellvetica Font Operating System</li>
<li>フォントファイルの中にUnix OSを丸ごと実装した「Shellvetica」— JavaScriptゼロ、テキストエディタがシェルになる</li>

</ul>
</details>

**标签**: `#fonts`, `#OpenType`, `#shell`, `#creative coding`, `#browser demo`

---

<a id="item-tech-news-2"></a>
### [普通 Rust SIMD 胜过优化 CUDA 的宣称遭质疑](https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/) ⭐️ 8.0/10

VectorWare 的一篇技术博客向系统与性能工程师提出宣称：普通 Rust SIMD 代码在特定基准上能击败经过优化的 CUDA 实现。评论者 shihab 报告，他对 CUDASW++ 基线的进一步优化使性能提高约 30%，足以抵消并超过文中宣称的 Rust 优势，因此认为比较可能并非最佳 CUDA 实现。另一位评论者 npalli 将方案移植到 C++26 std::simd，得到相同校验和与相近耗时（C++ 5.0–5.2 秒，Rust 5.2–5.8 秒），并指出 Rust 的便携 SIMD 仍需 nightly 的 \#\!\[feature\(portable\_simd\)\]，而 C++ 的 std::simd 已进入 C++26 标准。

hackernews · solaarphunk · 12月23日 16:29 · [社区讨论](https://news.ycombinator.com/item?id=51025260)

**「背景」** 据对这项演示的报道，这里的“普通 Rust”是指仅使用标准库的 std::thread 和 std::simd，而非手写 GPU 内核；比较对象是手写 CUDA 库 CUDASW++ 4.0，所报优势约为 18%。

**「影响」** 若要采用或复现这一便携 SIMD 写法，Rust 端仍须依赖 nightly 的 \#\!\[feature\(portable\_simd\)\]；已有评论者展示同类实现可用 C++26 标准的 std::simd 表达，因此团队在工具链稳定性与标准兼容性之间需要额外取舍。

**「社区讨论」** 有评论者认为，关键洞见是把 GPU warp 视为 CPU 的向量单元，这比 CUDA 的“线程即 SIMT lane”模型更自然。另有评论者反驳“线程越多越好”的优化建议，指出线程过多会引入上下文切换抖动。

<details><summary>参考链接</summary>
<ul>
<li>VectorWare Claims Safe Rust Beats Optimized CUDA Library by 18% | LDS</li>

</ul>
</details>

**标签**: `#Rust`, `#CUDA`, `#SIMD`, `#performance optimization`, `#GPU computing`

---

<a id="item-tech-news-3"></a>
### [Neutrino-2：26B 推理模型压缩至 4.8 GB](https://www.fermionresearch.com/research/neutrino-2/) ⭐️ 7.0/10

Fermion Research 的 Neutrino-2 声称可将一个 26B 推理模型压缩到 4.8 GB 运行，面向显存受限的本地推理场景。该方案依赖其专有引擎，目前缺少独立复现；社区讨论中既有在租用 RTX 3090 上运行的公开演示，也有关于循环和质量问题的反馈。

hackernews · thrtythreeforty · 12月24日 06:01 · [社区讨论](https://news.ycombinator.com/item?id=51033885)

**「背景」** 据 Fermion Research 公布的信息，Neutrino-2 将一个 26.4B 参数的循环架构模型压缩 10.87 倍至 4.80 GB，并称保留官方版本 98.8% 的准确率。该结果在九项推理、数学、代码、指令遵循、工具使用和多语言基准上测得。

**「影响」** 对开发者而言，官方提供 pip 安装包和 OpenAI 兼容服务端（fermion serve neutrino-2），并称单张 H100 在 batch 288 下可达 2,073 tok/s、支持 131K 上下文；这使显存受限环境可以接入本地推理，但部署仍绑定 Fermion 的专有引擎。

**「社区讨论」** freakynit 分享了基于租用 RTX 3090 的公开 OpenAI 兼容演示，称在关闭 MTP 头、最多 8 并发时测得 201.7 tok/s；mobilemidget 则报告用 opencode 测试时速度不错，但会反复检查同一段代码。sbinnee 称找不到 Python 包的公开仓库，因而怀疑引擎专有并表示会继续使用 llama.cpp；1dom 对与低于 2 bit 量化的比较持怀疑态度。

<details><summary>参考链接</summary>
<ul>
<li>Neutrino-2: Frontier 26B Reasoning in 4.8 GB · Fermion Research</li>
<li>FermionResearch/Neutrino-2 · Hugging Face</li>
<li>Neutrino-2: A 26B Reasoning Model Squeezed to 4.8GB, Explained | MindStudio</li>
<li><a href="https://huggingface.co/FermionResearch/Neutrino-2">FermionResearch/ Neutrino - 2 · Hugging Face</a></li>

</ul>
</details>

**标签**: `#LLM inference`, `#model compression`, `#local AI`, `#reasoning models`, `#proprietary engine`

---

<a id="item-tech-news-4"></a>
### [荷兰法院命令 Meta 停止在荷兰销售智能眼镜](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/) ⭐️ 7.0/10

荷兰法院周四下令 Meta 立即停止在荷兰销售其智能眼镜，并禁止该公司处理荷兰居民的录音，或将这些录音用于训练人工智能模型。该裁定在两起针对 Meta 的案件中作出，涉及销售和录音数据处理两个方面。这一禁令直接针对 Meta 的销售和数据处理活动，影响荷兰境内的智能眼镜销售，以及相关录音在 AI 训练中的使用。

hackernews · jacquesm · 12月24日 11:23 · [社区讨论](https://news.ycombinator.com/item?id=51036098)

**「背景」** 此案由荷兰消费者组织 Consumentenbond 与数字权利机构 Offlimits 提起，两家组织请求阿姆斯特丹地区法院叫停 Meta 智能眼镜的销售，理由是这类设备容易被用于隐蔽拍摄，且拍摄内容可能被用于训练 AI。两家组织要求对每名被告处以每日 10 万欧元的罚款，罚款总额上限为 1 亿欧元。Meta 则否认相关隐私指控，案件裁决此前预计在 12 月中旬作出。

**「影响」** 路透社报道称，该命令要求 Meta 立即停止在荷兰的销售，并认定这些设备对隐私构成不可接受的威胁。同时，Meta 被禁止使用荷兰居民的录音训练 AI 模型，这意味着来自荷兰用户的录音被排除在 Meta 的 AI 训练数据之外。对荷兰消费者而言，通过 Meta 购买该产品的渠道现在已被切断。

**「社区讨论」** 评论者 rapnie 认为，多数反对“偷拍眼镜”的行动只针对 Meta，却忽略了雷朋（Ray-Ban）品牌母公司 Luxottica 也是本案被告之一，并指出雷朋在男性中作为身份象征很受欢迎，有助于该产品普及。评论者 irdc 提供的翻译称，法院认定 Meta 违反荷兰《通用数据保护法》（AVG，即 GDPR 的本地实施），并指出该禁令目前仅针对 Meta、仍可上诉。另有评论者 bluescrn 质疑，在智能手机、监控摄像头和无人机已无处不在的情况下，为何唯独眼镜上的摄像头引发如此强烈的反弹。这些观点均为评论者个人看法。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://chipdispatch.com/articles/dutch-groups-seek-court-order-halting-meta-smart-glasses-sales">Dutch groups seek halt to Meta smart - glasses sales — Chip Dispatch</a></li>
<li><a href="https://www.reputation-insider.com/dutch-consumer-groups-seek-court-order-halting-meta-smart-glasses-sales-over-privacy-concerns/">Dutch consumer groups seek court order halting Meta smart ...</a></li>
<li><a href="https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/">Dutch court orders Meta to halt sales of smart glasses in the ...</a></li>
<li><a href="https://nltimes.nl/2026/12/24/meta-barred-selling-smart-glasses-netherlands-privacy-risks">Meta barred from selling smart glasses in Netherlands over ...</a></li>

</ul>
</details>

**标签**: `#privacy`, `#regulation`, `#smart glasses`, `#Meta`, `#AI training`

---

<a id="item-tech-news-5"></a>
### [Paged Out 第 10 期发布，收录多篇单页技术文章](https://pagedout.institute/download/PagedOut_010.pdf) ⭐️ 7.0/10

技术杂志 Paged Out 已发布第 10 期，以 PDF 文件形式提供，内容由多篇单页技术文章组成。该期文章涉及 Windows 命名空间、世嘉 Genesis 版《Monopoly》的伪随机数生成器以及命令行解析等主题，适合关注系统编程和实现细节的读者。

hackernews · todsacerdoti · 12月23日 20:57 · [社区讨论](https://news.ycombinator.com/item?id=51028780)

**「背景」** Paged Out\! 采用按期发布 PDF 的公开形式，其下载页面列有第 4 期、第 7 期等过往期刊；第 1 期页面还明确说明这份杂志免费、可自由分享。第 10 期延续的正是这一已运行多期的分发方式。

**「社区讨论」** 评论区以具体阅读收获为主：有读者表示，读完这期几篇一页文章学到的计算知识比过去一个月刷 Hacker News 还多，也有人称命令行解析一文是佳作。另有读者讨论文章细节，指出 \`\\\\?\\\` 长路径前缀在 Windows 的 MoveFile 与 LoadLibrary 等 API 间并不一致，并提到 Genesis 版《Monopoly》的伪随机数生成器无法掷出 \(2,2\) 和 \(3,3\)，但双骰比例仍符合预期。

<details><summary>参考链接</summary>
<ul>
<li>Paged Out!</li>
<li>Pagedout</li>
<li>Paged Out!</li>

</ul>
</details>

**标签**: `#technical zine`, `#systems programming`, `#Windows internals`, `#PRNG`, `#command-line parsing`

---

<a id="item-tech-news-6"></a>
### [Ken Shirriff 拆解 1980 年代圣诞旋律芯片](http://www.righto.com/2021/12/reverse-engineering-tiny-1980s-chip.html) ⭐️ 7.0/10

Hacker News 重新分享了 Ken Shirriff 对一颗 1980 年代圣诞旋律芯片的逆向工程分析。文章从裸片层面拆解芯片，说明其移位寄存器设计，并检视测试结构等细节。此次是 2021 年旧文的重提，而非新的芯片发布或新研究。

hackernews · hasheddan · 12月23日 20:02 · [社区讨论](https://news.ycombinator.com/item?id=51028154)

**「背景」** 这篇分析最初发表于 2021 年 12 月，拆解对象是一颗能播放三首圣诞旋律的芯片；作者在文中展示了其移位寄存器存储的一部分。

**「社区讨论」** 评论者围绕这类芯片的工程投入和再利用展开讨论：有人推测其为手工版图设计，并惊讶于为低售价芯片投入的复杂度，追问需要多少工程师；也有人报告这些音频贺卡芯片常被改用于电子茶蜡的闪烁控制，或用于自制音乐门铃。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.righto.com/2021/12/?m=1">Ken Shirriff &#x27;s blog: December 2021</a></li>

</ul>
</details>

**标签**: `#reverse-engineering`, `#hardware`, `#chip-design`, `#retro-computing`, `#embedded-systems`

---

<a id="item-tech-news-7"></a>
### [美国会通过 S.6088，收紧芯片出口管制](https://newsletter.semianalysis.com/p/congress-is-sleepwalking-into-war) ⭐️ 7.0/10

美国参议院 12 月 20 日以一致同意方式、众议院 12 月 21 日以 331 比 0 通过 S.6088，并将其送交特朗普总统签署；该法案将 Super RASA、AI OVERWATCH、MATCH、Chip Security、BLADE 及 4 倍 ECRA 处罚等条款合并为单独立法。法案将远程访问管制写入法律，并要求 BIS 在 60 天内发布最终规则；此前 11 月 19 日的临时最终规则已关闭远程访问漏洞，合规截止日为 2 月 17 日，并对马来西亚、新加坡、泰国、印度尼西亚和巴西的芯片出货新增许可要求。BIS 还在 11 月 23 日和 12 月 18 日分两轮扩大 Entity List，后者新增 47 家实体、覆盖 12 个国家，包括多家东南亚 GPU 云服务商。SemiAnalysis 认为国会可能低估了对华升级风险，并指出 BIS 缺乏预算和技术人员来执行这些新权力。

rss · Semianalysis · 12月23日 14:03

**「背景」** 此前，对华芯片限制主要依赖可谈判、可调整的行政行动和 BIS 规则；S.6088 则把远程访问、AI 芯片出口和半导体设备多边对齐等要求写入成文法，且其 Super RASA 版本比原始 RASA 更严格。该法案是在国防授权法案受阻后，将原本捆绑其中的多项出口管制条款拆出并单独推进的。

**「影响」** 对于向受关注国家出口受控集成电路、半导体制造设备或提供远程访问服务的企业，S.6088（《2026 年出口管制现代化法案》）要求把原先可调整的行政限制固化为法定许可要求，BIS 须在 60 天内发布最终规则，企业还需在 2 月 17 日前满足 11 月 19 日规则的远程访问合规要求。法案同时推动半导体设备管制的多边对齐并提高处罚，合规审查范围将覆盖东南亚转运和 GPU 云服务环节。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.govinfo.gov/content/pkg/CREC-2026-12-21/html/CREC-2026-12-21-pt1-PgH8119.htm">Congressional Record, Volume 172 Issue 196 (Monday, December ...</a></li>
<li><a href="https://ai.intlaws.com/en/compliance/us/export-controls-modernization-act-2026-s6088/">Export Controls Modernization Act of 2026 (S.6088, Enrolled ...</a></li>
<li><a href="https://www.steptoe.com/en/news-publications/international-compliance-blog/congress-passes-sweeping-export-controls-package-with-key-details-to-follow-in-bis-rulemaking.html">Congress Passes Sweeping Export Controls Package, with Key ...</a></li>

</ul>
</details>

**标签**: `#semiconductor export controls`, `#US-China tech policy`, `#AI hardware`, `#supply chain`, `#Entity List`

---

<a id="item-tech-news-8"></a>
### [腾讯混元开源 Hy4.1 flash，增强办公与电脑操作](https://mp.weixin.qq.com/s?src=11&amp;amp;timestamp=1798096080&amp;amp;ver=7167&amp;amp;signature=MaeB1Lm*NsHIONrjx0odosrgFnXSCctkWTL68FPNWgX2w*ZB6aSSiBAEoshe8fzK-BGJpYN90u2r3bWixE25RqcUQiHplk2peY3hsnK6*pIZ7USzto7ei6sFSIaDIsH4&amp;amp;new=1&amp;amp;poc_token=HN3ELGujhgsgIcDa4snq06FfJnSwH8w_cgv5Ho_c) ⭐️ 7.0/10

腾讯混元发布并开源 Hy4.1 flash，官方主要提升日常办公、前端开发和电脑操作能力。模型总参数 2200 亿、每个 token 激活 120 亿，支持图文输入和 100 万 token 上下文；腾讯称其在 OSWorld 2.1 上的任务成功率为 74.9%，比 Hy4 flash 高 6.8 个百分点。新模型定价与 Hy4 flash 持平，旗舰版 Hy4 也同步更新，减少过度思考并节省 token，价格不变。

telegram · zaihuapd · 12月24日 07:34

**「背景」** 混合专家（MoE）架构将模型参数划分到多个专家中，每个 token 只激活其中一部分；Hy4.1 flash 的 2200 亿总参数对应每个 token 激活 120 亿参数，属于这一设计。它是腾讯混元 Hy 系列轻量模型 Hy4 flash 的更新版本，本次以 OSWorld 2.1 成绩对比上一代。

**「影响」** 对需要长上下文或电脑操作代理的开发者，100 万 token 上下文与图文输入可在单次请求中容纳更长的任务历史和界面截图；由于定价与 Hy4 flash 相同，现有调用预算可继续参考，但实际费用仍受输出 token 数影响。74.9% 的 OSWorld 2.1 成绩来自厂商公布，部署前应在自身任务环境中复测。

**标签**: `#Tencent Hunyuan`, `#open-source models`, `#multimodal LLM`, `#computer-use agents`, `#Mixture-of-Experts`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美方称中美贸易休战再延长六个月至 2027 年 7 月 10 日](https://www.zaobao.com.sg/news/world/story20261224-10199781) ⭐️ 8.0/10

美国财政部长贝森特 12 月 23 日宣布，美中已同意将釜山贸易协议再延长六个月，至 2027 年 7 月 10 日，双方继续维持较低关税并放宽稀土等出口限制；中方暂未证实这一延期。

telegram · zaihuapd · 12月24日 01:32

**「背景」** 釜山协议于 2025 年 10 月达成：美方降低部分对华关税并暂停若干限制措施，中方暂停部分稀土出口管制，并恢复采购美国大豆；该协议今年 9 月已延期至 2027 年 1 月。据媒体报道，北京希望更长期延长以稳定企业预期，华盛顿则倾向逐年续期，以保留谈判筹码。

**「影响」** 美方称此举可避免对经济造成不必要的干扰，但特朗普正权衡是否签署国会已通过的对华芯片出口限制法案，中方表示若签署将采取坚决措施，因此芯片相关企业的供应链仍面临政策变数。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.sohu.com/a/1071736240_122415045">025年10月30日，中美在韩国釜山达成一年期安排：美国降低部分对华关税...</a></li>
<li><a href="https://www.foxbusiness.com/politics/trump-extends-china-trade-truce-chip-export-curbs">US extends China trade truce six months as Trump weighs chip bill</a></li>

</ul>
</details>

**标签**: `#US-China trade`, `#trade policy`, `#tariffs`, `#rare earths`, `#export controls`

---

<a id="item-finance-news-2"></a>
### [路透社：追觅依赖 142 亿元地方国资扩张，IPO 搁置后转向京东纾困](https://www.reuters.com/business/retail-consumer/how-chinas-dreame-went-2-billion-state-pledges-bailout-2026-12-24) ⭐️ 8.0/10

路透社援引约 20 名知情人士报道，追觅（Dreame）的扩张高度依赖地方国资：与其 Sky Factory 关联的 29 只基金中，有 23 只获地方政府参投，累计承诺出资 142 亿元，投向 80 余家初创企业。今年 6 月地方基金审批收紧后，追觅遭遇追债，并陆续关停卫星、造车和航空业务；其员工在四个月内减少约 1 万人至 1.3 万人，原定 2027 年的赴港 IPO 计划（前轮估值约 700 亿元）被搁置，最终转向京东纾困。

telegram · zaihuapd · 12月24日 10:17

**「背景」** 追觅与地方国资的合作并非由国资直接入股母公司，而是双方联合设立产业基金：地方政府的产业引导基金出资，企业则把研发和制造项目落到当地。

**「影响」** 直接受影响的是员工和供应商：据国内媒体报道，2026 年 6 月至 8 月底，追觅离职及被裁员工约 1 万人，赔偿标准为 0.5N 至 N+1；公司否认“供应商累计欠款达 200 亿”的说法，但称货款支付方案正逐步落实。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.sohu.com/a/1034124855_424404">一文读懂：追觅科技与地方国资深度关系_基金_资本_机器人</a></li>
<li><a href="https://news.sina.cn/bignews/insight/2026-12-24/detail-inkffnem7537130.d.html?vt=4">被裁员工微信无人回应、供应商账款优先保障小微主体——追觅纾困现场，...</a></li>
<li><a href="https://finance.sina.cn/tech/2026-12-21/detail-inkewzhs3023984.d.html?vt=4">追觅回应供应商欠款、员工工资传言：“200 亿欠款”消息不实，将依法依...</a></li>

</ul>
</details>

**标签**: `#公司融资`, `#地方国资`, `#裁员`, `#IPO`, `#京东纾困`

---
{% endraw %}
