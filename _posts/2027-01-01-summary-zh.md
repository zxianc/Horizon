---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 123 条内容中筛选出 17 条重要资讯。

---

**AI 进展**
1. [SpaceXSI 发布 Grok 5，River 发布开放权重模型 River-1-Base](#item-ai-news-1) ⭐️ 8.0/10
2. [SpaceXSI Grok 5 进入申请制早期测试：称在知识工作与 AI 研究评测中领先](#item-ai-news-2) ⭐️ 8.0/10
3. [Anthropic Claude Desktop 被指经隐藏子域向 Sift 发送明文聊天标题](#item-ai-news-3) ⭐️ 7.0/10
4. [华为 Atlas 650E 搭配 vLLM-Ascend v0.35.0rc POC：DeepSeek-V4.1-Flash 单卡解码吞吐超 5,000 tokens/s](#item-ai-news-4) ⭐️ 7.0/10

**美股动态**
1. [2026 年美股收官：Mag 7 组合回报落后标普 500 与等权重指数](#item-us-stocks-1) ⭐️ 8.0/10
2. [捷蓝与边疆航空盘中跌逾 11%，油价上涨 6%之际航空与邮轮股走低](#item-us-stocks-2) ⭐️ 7.0/10
3. [美联储会议纪要列出 AI 投资重估风险，英伟达 2026 年股价下跌约 27%](#item-us-stocks-3) ⭐️ 7.0/10
4. [12 月 31 日美股早盘走低：油价与美债收益率上升，精炼铜关税将生效](#item-us-stocks-4) ⭐️ 7.0/10
5. [2026 年截至 12 月 30 日：UUP 价格与含派息回报领先 SPY](#item-us-stocks-5) ⭐️ 6.0/10
6. [特朗普签署《2026 年联网汽车安全法》 中国电动车股反应有限](#item-us-stocks-6) ⭐️ 6.0/10
7. [报道称 Alphabet Gemini 模型代码遭窃，美国网络安全股 12 月下旬上涨](#item-us-stocks-7) ⭐️ 6.0/10
8. [12 月 30 日美股收跌，白银 ETF SLV 与 AGQ 成交活跃](#item-us-stocks-8) ⭐️ 6.0/10

**财经新闻**
1. [广州中院裁定宣告恒大地产集团有限公司破产](#item-finance-news-1) ⭐️ 8.0/10
2. [特朗普对精炼铜征收 15%关税 铜价创 2025 年 7 月以来最大涨幅](#item-finance-news-2) ⭐️ 7.0/10
3. [美国医疗补助工作要求 1 月 1 日生效，多州行政准备不足](#item-finance-news-3) ⭐️ 7.0/10
4. [OpenAI 三季度运营亏损 135 亿美元，仍计划 2027 年上半年上市](#item-finance-news-4) ⭐️ 7.0/10

**前沿科研**
1. [亚马逊“印第安面包”并非真菌，而是古代面包](#item-science-news-1) ⭐️ 7.0/10

---

## AI 进展

<a id="item-ai-news-1"></a>
### [SpaceXSI 发布 Grok 5，River 发布开放权重模型 River-1-Base](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 8.0/10

2026 年 12 月 31 日，SpaceX Super Intelligence（SpaceXSI）发布闭源模型 Grok 5，并披露其为 1.8 万亿参数的 looped transformer、在 100 万亿 token 上训练；同日，River 发布名为 River-1-Base 的开放权重 MoE 模型（2.66 万亿参数、52.8B 激活参数、1M 上下文）。Artificial Analysis 给 Grok 5 的评分为 60，与 Gemini 4 Neon 持平，落后于 OpenAI 和 Anthropic 的最强模型；作者取得了 Grok Build 中的 Grok-5 测试版访问权限。River 称 River-1-Base 的整轮训练由 4 人团队约 60 天完成，消耗约 138 万 GB300 GPU 小时（按每小时 $5.45 的示例市场价约合 $7.5M），权重在 Hugging Face 上以开放权重许可发布，而该许可要求下游模型名称中必须包含“River”。

rss · Simon Willison · 12月31日 23:33

**「背景」** 与 SpaceXSI 此前最强的 Grok 4.7 相比，Artificial Analysis 认为 Grok 5 的得分高出 25 分，Grok 5 目前已进入有限测试阶段。River 的官方发布页则将 River-1-Base（52.80B 激活参数、15.42T token）与其更早的 River-0-Base（23.35B 激活参数、6.50T token）作对比。

**「影响」** River-1-Base 权重约 5.32 TB，以下游模型名称中必须包含“River”的开放权重许可发布，这为开发者提供了可自建的基础模型，但下载与运行仍需可观的基础设施。作者表示尚未测试 River-1，正在等待它在 OpenRouter 上出现，并希望是以 instruct 微调版本出现，因此目前尚缺乏独立基准验证。

**「社区讨论」** 评论者 Founderarcstone 认为参数规模只是吸引关注的数字，更值得问的是四人团队 60 天能否改变前沿模型的训练经济学，以及这是否只是把瓶颈从训练转移到推理。另一位评论者 bicepjai 表示这是自己第一次听说 River，并认为 OpenAI 和 Anthropic 不断制造公告让外界以为没有其他选择。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://river.ai/river-1-base">Introducing River - 1 - Base : Beyond Frontier Efficiency — River</a></li>
<li><a href="https://grokipedia.com/page/Grok_5">Grok 5 — Grokipedia</a></li>

</ul>
</details>

**标签**: `#AI 大模型`, `#Grok 5`, `#River-1-Base`, `#open weights`, `#MoE`

---

<a id="item-ai-news-2"></a>
### [SpaceXSI Grok 5 进入申请制早期测试：称在知识工作与 AI 研究评测中领先](https://latent.space/p/ainews-grok-5/) ⭐️ 8.0/10

SpaceXSI 以申请制早期测试形式发布 Grok 5，称其进入前沿模型前三，并在 FrontierRSI 以 83.44/150 居首、在 Mercor APEX-Agents 1.1 以 84% 排名第二。报道引用的独立评测还显示，该 1.8T 参数循环模型较 Grok 4.7 在 Artificial Analysis 智能指数上提升 25 分，并在 SemiAnalysis GDPx 以 51 美元/任务排名第三，低于 GPT-6.3 Astra 的 118 美元。

rss · Latent Space · 1月1日 02:03

**「背景」** Grok 4 系列此前反响不佳，新的预训练于 12 月 12 日启动，因基准表现提升而被命名为 Grok 5。Artificial Analysis 的评测显示，Grok 5 较 Grok 4.7 提升 25 分，智能指数达到 60 分。

**「影响」** 对用户而言，Grok 5 目前仍限于申请制早期测试；SpaceXSI 称数千名 SpaceX 员工已测试该检查点，更广泛发布及 Grok Bot、Grok Build 升级要待问题修复后进行。其在 GDPx 上较低的任务成本，以及宣称不限制网络安全、生物医学和 AI 研究，是主要卖点；但当前模型仍在内训与强化学习，且报道主要转述 X 帖和评测账号。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://artificialanalysis.ai/articles/grok-5">Grok 5 scores 60 on the Artificial Analysis Intelligence Index ...</a></li>

</ul>
</details>

**标签**: `#AI 大模型`, `#Grok 5`, `#基准评测`, `#AI Agent`

---

<a id="item-ai-news-3"></a>
### [Anthropic Claude Desktop 被指经隐藏子域向 Sift 发送明文聊天标题](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 7.0/10

2026 年 12 月底，研究者公开证据指称 Claude Desktop 通过一个伪装为 anthropic.com 的子域名，向第三方欺诈检测商 Sift 发送明文聊天标题、账户 ID、硬件指纹和位置数据；Anthropic 的支持文档承认聊天标题和位置数据被错误共享。

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)

**「背景」** Anthropic 的支持文档承认，其欺诈预防供应商 Sift 错误收到了 Claude 聊天标题和位置数据；外部报道称该问题近期才被发现、数据系“非故意”发送，并已持续约两年半。Sift 是 Anthropic 用于识别虚假或被盗账户的第三方欺诈检测供应商。

**「影响」** 据 Tom's Hardware 报道，相关遥测包含硬件细节、时间戳和聊天 URL，且企业客户没有豁免；另一篇分析指出 Sift 脚本会收集多项设备细节以构建设备指纹。这使私密对话标题与设备标识符一同暴露在第三方欺诈检测流程中，而 Anthropic 已承认部分数据系错误共享。

**「社区讨论」** 评论者 r\_lee 认为此类行为难以辩护，并担忧 Claude Code 二进制文件；jacquesm 转述研究者称，本地缓存显示数百次后台请求包含账户 ID、硬件指纹、聊天 URL 及私密健康查询标题。msp26 声称相关欺诈检测模块内含阻止代理撰写分析的提示注入，但该说法尚未得到证实；曾在 Sift 工作的 dmarcantonio 则解释，Sift 客户可设定欺诈标记阈值并触发额外身份验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.unite.ai/anthropic-discloses-erroneous-sharing-of-claude-data-with-sift/">Anthropic Discloses Erroneous Sharing of Claude Data With Sift</a></li>
<li><a href="https://officechai.com/ai/anthropic-admits-it-sent-claude-chat-titles-to-fraud-detection-firm-sift-for-two-and-a-half-years/">Anthropic Admits It Sent Claude Chat Titles To Fraud ...</a></li>
<li><a href="https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers">Claude Desktop sent plaintext chat titles to... | Tom &#x27; s Hardware</a></li>
<li><a href="https://news.sulat.com/2026/12/30/claude-desktop-sift/">Claude Desktop ’ s other two device checks: Sift explained</a></li>

</ul>
</details>

**标签**: `#AI 大模型`, `#Claude`, `#Anthropic`, `#隐私安全`, `#数据泄露`

---

<a id="item-ai-news-4"></a>
### [华为 Atlas 650E 搭配 vLLM-Ascend v0.35.0rc POC：DeepSeek-V4.1-Flash 单卡解码吞吐超 5,000 tokens/s](https://mp.weixin.qq.com/s/4dKyhn3-nrFmnqk6weLQLw) ⭐️ 7.0/10

华为计算 12 月 31 日披露，基于 vLLM-Ascend v0.35.0rc POC 在 Atlas 650E 上完成 DeepSeek-V4.1-Flash 部署与优化，在双机 16 卡、128K 上下文及 1P1D 预填充-解码分离架构下，单卡纯解码输出突破 5,000 tokens/s，平均单字时延低至 8.1 ms。与 vLLM-Ascend v0.34.0rc 相比，纯解码吞吐提升 61.7%，端到端吞吐提升 44.6%；该数据来自厂商自测的候选版本 POC，并非已正式发布的通用版本。

telegram · zaihuapd · 1月1日 04:25

**「背景」** vLLM-Ascend 是社区维护的 vLLM Ascend NPU 适配项目，其预填充-解码分离部署此前已在 vLLM-Ascend v0.11.0rc1 上以 Atlas 800T A2 和 Qwen2.5-VL-7B 的 1P1D 示例得到支持，因此本次变化主要体现为同一架构下的版本级吞吐改进。与上一候选版本 v0.34.0rc 相比，本次公布的纯解码吞吐提升 61.7%、端到端吞吐提升 44.6%。

**「影响」** 对在升腾平台上部署长上下文 MoE 模型的开发者而言，这一数据表明在 128K 上下文和 1P1D 配置下，升级到候选版本可显著提高解码阶段的单卡效率；但结果来自厂商 POC 自测，尚缺第三方复现与成本细节，不宜直接等同于生产环境吞吐。DeepSeek-V4.1-Flash 为 552B 参数 MoE 模型，支持 1M 上下文并采用多项 KV Cache 压缩设计，长上下文推理的显存与存储占用是其部署时需要关注的条件。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/vllm-project/vllm-ascend">GitHub - vllm-project/ vllm - ascend : Community maintained hardware...</a></li>
<li><a href="https://docs.vllm.ai/projects/vllm-ascend-cn/zh-cn/latest/tutorials/features/pd_disaggregation_mooncake_single_node.html">预 填 充 - 解 码 分 离 部署（Qwen2.5-VL） — vllm - ascend</a></li>
<li><a href="https://www.aihub.cn/ai-model/deepseek-v4-1-flash/">DeepSeek V4.1 Flash - DeepSeek开源的原生多模态 MoE 模型 - AIHub</a></li>

</ul>
</details>

**标签**: `#AI 大模型`, `#vLLM-Ascend`, `#Atlas 650E`, `#推理吞吐优化`, `#DeepSeek`

---

## 美股动态

<a id="item-us-stocks-1"></a>
### [2026 年美股收官：Mag 7 组合回报落后标普 500 与等权重指数](https://finance.yahoo.com/markets/stocks/articles/mag-7-became-lag-7-200052088.html?.tsrc=rss) ⭐️ 8.0/10

在 2026 年最后一个交易日仍有数小时之际，截至周三（12 月 30 日）美股收盘，Roundhill Magnificent Seven ETF（MAGS）年内回报为 0.6%，低于 SPDR 标普 500 ETF 的 8.2%和 Invesco 标普 500 等权重 ETF 的 14.2%，上述回报均含股息再投资。报道称，若年初向七家公司各投 1000 美元且不调仓，进入最后一个交易日时合计亏损 31 美元；同等 7000 美元投入标普 500 跟踪基金约赚 572 美元，投入等权重版本则赚近 1000 美元。

rss · Yahoo Finance US Index ETFs · 12月31日 20:00

**「背景」** 该报道指出，这七家公司在截至 2025 年的三年间贡献了标普 500 总回报的 55%，并在 2025 年底占该指数市值近 35%。另有报道显示，2025 年全年仅两家 Mag 7 成分股跑赢标普 500 的 16.4%回报，五家落后（tool-1-2）。

**「市场影响」** 报道显示，即便投资者留在科技板块，也有多种方式跑赢 Mag 7：科技精选行业 SPDR 基金（XLK）回报 15.4%，而能源行业基金以近 44%的涨幅领跑 11 只标普 500 行业基金。State Street 在 2026 年 7 月表示，AI 交易已向价值链下游扩散，半导体公司日益成为回报驱动力，Mag 7 在表现、风险特征和基本面上的分化扩大（tool-2-1）。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.fool.com/investing/2026/01/28/only-2-magnificent-seven-stocks-outperformed-the-s/">Only 2 &quot; Magnificent Seven &quot; Stocks Outperformed the S &amp; P 500 in 2025...</a></li>
<li><a href="https://www.ssga.com/us/en/institutional/insights/mind-on-the-market-20-july-2026">Magnificent 7 no longer moving as one trade | State Street</a></li>

</ul>
</details>

**标签**: `#Magnificent Seven`, `#S&amp;P 500`, `#Nvidia`, `#sector performance`, `#US ETFs`

---

<a id="item-us-stocks-2"></a>
### [捷蓝与边疆航空盘中跌逾 11%，油价上涨 6%之际航空与邮轮股走低](https://finance.yahoo.com/markets/stocks/articles/jetblue-frontier-plunge-over-11-192605435.html?.tsrc=rss) ⭐️ 7.0/10

2026 年 12 月 31 日（周四，2026 年最后一个交易日），美国航空与邮轮股走低；截至美东时间下午 1:35，边疆航空母公司 Frontier Group Holdings 下跌 11.6%至 7.65 美元，捷蓝航空下跌 11.2%至略低于 3 美元，同期 SPDR 标普 500 ETF 下跌 1.2%。当天美国原油期货上涨 6%并升至每桶 81 美元上方，布伦特原油升破 89 美元。

rss · Yahoo Finance US Index ETFs · 12月31日 19:26

**「背景」** 上述报道将油价跳涨与《华尔街日报》和《纽约时报》关于特朗普总统正权衡对伊朗发动新打击的报道，以及沙特领导的联军称摧毁一枚瞄准利雅得一商业大楼的弹道导弹联系起来。两大原油基准均有望录得 2021 年以来最大年度涨幅。

**「影响」** 成本压力已在业绩中体现：捷蓝第三季度平均票价为 245.11 美元，同比提高近 40 美元，但燃油支出增加 3.29 亿美元，约相当于其 4.90 亿美元营收增幅的三分之二，营业亏损从 1.00 亿美元扩大至 1.44 亿美元；边疆航空当季航空燃油均价为每加仑 3.96 美元，同比上涨 56%，按上年价格计算相同燃油量可少花约 1.5 亿美元。部分邮轮公司已进行对冲，皇家加勒比 10 月表示已对冲 2027 年预期燃油用量的 53%，挪威邮轮为 42%。

**标签**: `#airlines`, `#cruise-lines`, `#oil-prices`, `#US equities`, `#sector-moves`

---

<a id="item-us-stocks-3"></a>
### [美联储会议纪要列出 AI 投资重估风险，英伟达 2026 年股价下跌约 27%](https://247wallst.com/investing/2026/12/31/the-fed-now-lists-an-ai-spending-pullback-as-a-risk-to-the-economy-and-nvidia-stock-is-down-27/?.tsrc=rss) ⭐️ 7.0/10

美联储在美东时间 12 月 30 日下午 2 点公布 12 月 8-9 日会议纪要，并将 AI 相关投资可能重估列为下行风险之一，称这可能带来 AI 投资放缓、股价下跌和家庭支出减少；纪要未点名任何公司，多数与会者仍认为活动与就业风险大体平衡。12 月 30 日收盘，英伟达下跌 2.46%至 136.67 美元；按文章统计，其 2026 年累计下跌约 27%，同期 VanEck 半导体 ETF 上涨 21.4%，SPDR 标普 500 ETF 上涨 7.0%。

rss · Yahoo Finance US Index ETFs · 12月31日 17:32

**「背景」** 美联储官网公布的会议纪要显示，上述 AI 投资重估风险包括数据中心监管或公众担忧的影响，并与网络安全、能源和地缘政治风险及消费支出动能减弱等一并列为下行风险。

**「市场影响」** 文章指出，英伟达 2026 年约 27%的跌幅与 VanEck 半导体 ETF 上涨 21.4%、SPDR 标普 500 ETF 上涨 7.0%形成分化；文章并引述美联储证券投资组合经理称，自 10 月以来集中于科技股的下跌“可能反映了市场感知的风险上升”，即极高的盈利预期可能无法实现。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.federalreserve.gov/monetarypolicy/files/fomcminutes20261209.pdf">Minutes of the Federal Open Market Committee December 8-9, 2026</a></li>

</ul>
</details>

**标签**: `#Federal Reserve`, `#Nvidia`, `#AI infrastructure`, `#semiconductors`, `#SPY`

---

<a id="item-us-stocks-4"></a>
### [12 月 31 日美股早盘走低：油价与美债收益率上升，精炼铜关税将生效](https://finance.yahoo.com/markets/stocks/articles/geopolitical-strains-lower-pre-markets-140800960.html?.tsrc=rss) ⭐️ 7.0/10

2026 年 12 月 31 日，美股在年末最后一个交易日盘前及早盘走低，来源当时的数据显示道指跌 269 点、纳指跌 204 点、标普 500 指数跌 25 点，盘前 ETF 期货亦下跌。美国 WTI 原油报 80 美元/桶、布伦特原油报 89 美元/桶，10 年期美债收益率为 5.128%；一项 15%的精炼铜进口关税将于 2027 年 1 月 1 日生效，Freeport-McMoRan（FCX）与 Southern Copper（SCCO）分别上涨 8.9%和 7.0%。

rss · Yahoo Finance US Index ETFs · 12月31日 14:08

**「背景」** 来源称 2026 年美股全年仍录得上涨，但未能像此前连续三年那样实现两位数涨幅；同日一则市场综述称，10 年期美债收益率有望自 2001 年以来首次在年末收于 5%以上。美国初请失业金人数为 18.8 万，低于 19 万的市场预期，前一周数据上修至 18.2 万，四周均值 18.6 万；持续申请人数为 163.7 万，较前一周下修后的 163.8 万小幅下降，处于近四年低位。

**「影响」** 来源称该 15%精炼铜进口关税一年后将提高至 30%，并指出美国精炼铜最大进口来源地为智利（占比 40%以上），其后为墨西哥和刚果（金），相关消息伴随 FCX 和 SCCO 上涨。来源将原油上涨部分归因于特朗普关于可能再次打击伊朗的表态所增加的风险溢价，并称油价上升与美债收益率上行共同压制美股估值。

**标签**: `#US equities`, `#pre-market`, `#Dow`, `#copper tariff`, `#jobless claims`

---

<a id="item-us-stocks-5"></a>
### [2026 年截至 12 月 30 日：UUP 价格与含派息回报领先 SPY](https://247wallst.com/investing/2026/12/31/this-boring-dollar-fund-beat-the-sp-500-in-2026/?.tsrc=rss) ⭐️ 6.0/10

2026 年 12 月 30 日（美国交易日），Invesco DB 美元指数看涨基金（UUP）上涨 0.13%，SPDR 标普 500 ETF（SPY）下跌 0.90%。截至当日，UUP 按价格计年内上涨约 10.8%，SPY 上涨约 7.0%；计入派息且不进行再投资，二者回报分别约为 13.5%和 8.2%，当年尚余一个交易日。

rss · Yahoo Finance US Index ETFs · 12月31日 18:02

**「背景」** 据 Invesco 产品资料，UUP 在 NYSE Arca 交易，旨在让投资者直接获得美元表现的敞口，而文章中的比较对象 SPY 跟踪标普 500 指数\[tool-1-1\]。作为反向参照，文章指出 2025 年 UUP 含派息表现约为-5.0%，而 SPY 约为+17.6%。

**「影响」** 文章称美联储加息推高美元，并将其作为 UUP 在 2026 年相对 SPY 走强的背景；美联储最近一次加息是在 12 月 9 日，目标区间被设定为 4.00%—4.25%。文章同时指出美元多头仓位可能拥挤，但引述人士对是否出现短期反转意见不一。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.invesco.com/content/dam/invesco/us/en/product-documents/etf/fact-sheet/uup-invesco-db-us-dollar-index-bullish-fund-fact-sheet.pdf">UUP - Invesco DB US Dollar Index Bullish Fund fact sheet</a></li>

</ul>
</details>

**标签**: `#S&amp;P 500`, `#SPY`, `#UUP`, `#US Dollar`, `#ETF performance`

---

<a id="item-us-stocks-6"></a>
### [特朗普签署《2026 年联网汽车安全法》 中国电动车股反应有限](https://finance.yahoo.com/markets/stocks/articles/trump-signs-15-u-ban-190649589.html?.tsrc=rss) ⭐️ 6.0/10

美国总统特朗普于 2026 年 12 月 30 日签署《2026 年联网汽车安全法》（H.R. 8730），以至少 15 年的期限禁止与中国、俄罗斯、伊朗和朝鲜相关的车辆、联网软件及硬件进入美国市场。2026 年 12 月 31 日美国盘前，NIO（NIO）上涨 0.79%至 2.55 美元；同日港股半日市，比亚迪（BYDDF）收涨 1.10%至 59.90 港元，NIO 港股收涨 0.1%。

rss · Yahoo Finance US Index ETFs · 12月31日 19:06

**「背景」** 该法将于 2027 年 1 月 1 日生效，美国商务部可以每次延长五年，且可无限期延长；众议院此前于 12 月 17 日以 405 票赞成、7 票反对通过参议院修正版。报道指出，美国超过 100%的关税和 2025 年 1 月商务部规则（90 FR 5360）已使中国乘用车无法进入美国市场，比亚迪、NIO、XPeng（XPEV）和 Li Auto（LI）均未在美国销售乘用车。

**「影响」** 报道将中国电动车股反应平淡归因于市场已预期签署，以及上述关税和规则早已排除中国乘用车。报道称，新法带来的是永久性，并封堵中国所有者在美设立乘用车工厂的路径；Foley &amp; Lardner 的 Vanessa Miller 对路透表示，成文法不能由白宫通过谈判取消。

**标签**: `#China EV stocks`, `#trade policy`, `#regulation`, `#NIO`, `#BYD`

---

<a id="item-us-stocks-7"></a>
### [报道称 Alphabet Gemini 模型代码遭窃，美国网络安全股 12 月下旬上涨](https://247wallst.com/investing/2026/12/31/google-ai-breach-echoes-solarwinds-heres-what-cybersecurity-stocks-did-in-the-year-after/?.tsrc=rss) ⭐️ 6.0/10

该文报道，谷歌母公司 Alphabet 表示攻击者从 Gemini AI 模型窃取代码，并引述一个受关注的 X 账号估算，披露后 Okta 上涨 14%、CrowdStrike 上涨 8%、Palo Alto Networks 上涨 7%，网络安全股合计增加约 1000 亿美元市值。该文还称，2026 年 12 月 23 日至 31 日期间 SPY 下跌 0.9%；上述个股数据来自该 X 账号，文中未说明是否为收盘价。

rss · Yahoo Finance US Index ETFs · 12月31日 12:39

**「背景」** 该文将此次事件与 2020 年 12 月中旬披露的 SolarWinds 供应链攻击相比，称二者都涉及受信任的技术供应商，且都发生在企业编制新一年预算之前。该文给出的 2020 年 12 月 14 日至 2021 年 12 月 14 日区间表现显示，Palo Alto Networks 上涨 63.1%，SPY 上涨 27.1%，CrowdStrike 上涨 14.3%，Okta 下跌 13.6%，仅 Palo Alto Networks 跑赢 SPY。

**「影响」** 该文称，披露后一只被广泛持有的网络安全 ETF 中，25 只美国成分股有 19 只创下 52 周新高，显示买盘扩散至板块内更多股票。该文同时指出，此次事件前的估值起点远高于 2020 年，并称估值、利率和执行将决定哪些个股能保留涨幅。

**标签**: `#cybersecurity`, `#Alphabet`, `#CrowdStrike`, `#Palo Alto Networks`, `#Okta`

---

<a id="item-us-stocks-8"></a>
### [12 月 30 日美股收跌，白银 ETF SLV 与 AGQ 成交活跃](https://finance.yahoo.com/markets/commodities/articles/2-silver-etfs-watch-outsized-113100126.html?.tsrc=rss) ⭐️ 6.0/10

2026 年 12 月 30 日美股收盘走低，SPY、DIA 和 QQQ 分别下跌 0.9%、1%和 0.8%。文章称，SLV 和 AGQ 在最近一个交易日分别下跌 1.5%和 3.3%，截至文章撰写时其成交量分别为日均量的 2.42 倍和 4.44 倍（据 Finviz 数据）。

rss · Yahoo Finance US Index ETFs · 12月31日 11:31

**「背景」** 文章列出的成交量比较基准为 SLV 日均约 2000 万股、AGQ 日均约 393 万股；过去一个月，SLV 下跌 6.7%，AGQ 下跌 13.5%。这些数据可作为衡量其成交活跃度与近期表现的参照。

**「影响」** 文章称，接下来几天值得观察这两只白银 ETF 的成交活跃度是否持续，但未提供资金流、持仓变化或成交放量与价格下跌之间关系的证据。

**标签**: `#US equities`, `#ETFs`, `#silver`, `#market session`, `#trading volume`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [广州中院裁定宣告恒大地产集团有限公司破产](https://www.chinanews.com.cn/cj/2027/01-01/10758499.shtml) ⭐️ 8.0/10

2026 年 12 月 31 日，广东省广州市中级人民法院裁定宣告恒大地产集团有限公司破产，相关公告于当日在全国企业破产重整案件信息网发布。

rss · 中新网财经 · 1月1日 08:03

**「背景」** 依照《中华人民共和国企业破产法》相关规定，法院在企业符合法定条件时作出破产宣告；此次公告编号为\(2026\)粤 01 破 395-1 号。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.ifeng.com/c/8zK8NOTWZAQ">法 院 裁 定 ： 恒 大 地 产 集 团 破 产 _凤凰 网</a></li>
<li><a href="https://linux.do/t/topic/3463237">法 院 裁 定 ： 恒 大 地 产 集 团 破 产 - 前沿快讯 - LINUX DO</a></li>

</ul>
</details>

**标签**: `#Evergrande`, `#bankruptcy`, `#China property sector`, `#Guangzhou court`, `#corporate restructuring`

---

<a id="item-finance-news-2"></a>
### [特朗普对精炼铜征收 15%关税 铜价创 2025 年 7 月以来最大涨幅](https://www.cnbc.com/2026/12/31/copper-prices-trump-tariff.html) ⭐️ 7.0/10

铜期货在特朗普对精炼铜进口征收 15%关税后大涨，创 2025 年 7 月以来最大涨幅；该关税自 2027 年 1 月 1 日生效，并将在 2028 年 1 月 1 日提高至 30%。

rss · CNBC US · 12月31日 19:21

**「背景」** 该措施依据美国 232 条款实施，该条款允许政府以国家安全为由调整进口，并可按计划分阶段调整税率。

**「影响」** 对依赖进口精炼铜的美国制造商而言，关税可能抬高原材料成本；市场同时担心全球供应收紧，伦敦铜期货一度上涨 9%。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.whitehouse.gov/presidential-actions/2026/12/further-strengthening-actions-taken-to-adjust-imports-of-copper-into-the-united-states/">Further Strengthening Actions Taken to Adjust Imports of Copper into...</a></li>
<li><a href="https://www.euronews.com/2026/12/31/copper-prices-surge-worldwide-as-trump-imposes-15-import-tariff-raising-fears-of-supply-sh">Copper prices surge worldwide as Trump imposes 15% import ...</a></li>

</ul>
</details>

**标签**: `#copper`, `#tariffs`, `#commodities`, `#US trade policy`, `#metals`

---

<a id="item-finance-news-3"></a>
### [美国医疗补助工作要求 1 月 1 日生效，多州行政准备不足](https://www.cnbc.com/2026/12/31/medicaid-work-requirements-eligibility.html) ⭐️ 7.0/10

美国新的医疗补助（Medicaid）工作要求将于 1 月 1 日生效，但许多州在行政执行上准备不足，可能使符合资格的参保人面临失去医保的风险。

rss · CNBC US · 12月31日 16:20

**「背景」** 美国医疗保险和医疗补助服务中心（CMS）表示，自 2027 年 1 月 1 日起（或各州选择的更早日期），各州必须要求部分成年人满足工作要求，才能在参保或资格续期时获得或保留 Medicaid；内布拉斯加州等已提前实施。

**「影响」** 城市研究所（Urban Institute）2025 年的估算显示，若以往工作要求下的参保流失模式在各州重演，各州可能各有数千名通过扩大 Medicaid 覆盖范围参保的成年人失去资格，并可能增加未满足的医疗需求和医疗债务。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cms.gov/newsroom/press-releases/cms-launches-nationwide-framework-implement-medicaid-work-requirements">CMS Launches Nationwide Framework to Implement Medicaid Work ...</a></li>
<li><a href="https://www.cms.gov/newsroom/fact-sheets/medicaid-community-engagement-requirement-certain-individuals-interim-final-rule-comment-period-cms">Medicaid Community Engagement Requirement for Certain ...</a></li>
<li><a href="https://www.urban.org/sites/default/files/2025-04/State-by-State-Estimates-of-Medicaid-Expansion-Coverage-Losses-under-a-Federal-Work-Requirement.pdf">State-by-State Estimates of Medicaid Expansion Coverage ...</a></li>

</ul>
</details>

**标签**: `#Medicaid`, `#health policy`, `#work requirements`, `#US healthcare`, `#state policy`

---

<a id="item-finance-news-4"></a>
### [OpenAI 三季度运营亏损 135 亿美元，仍计划 2027 年上半年上市](https://247wallst.com/investing/2026/12/30/openai-lost-more-money-in-3-months-than-anthropic-has-in-its-entire-history-and-it-still-wants-to-go-public/) ⭐️ 7.0/10

据英国《金融时报》12 月 28 日报道，OpenAI 第三季度运营亏损 135 亿美元，其中包含股权激励支出，公司仍计划在 2027 年上半年上市。报道称，这一季度亏损已超过 Anthropic 自 2021 年成立以来的累计运营亏损。

telegram · zaihuapd · 1月1日 04:56

**「背景」** OpenAI 目前尚未上市，并已在 2026 年 6 月秘密提交 IPO 文件；上述数据来自媒体报道，未经审计文件确认。

**标签**: `#OpenAI`, `#AI industry`, `#IPO`, `#operating losses`, `#company financials`

---

## 前沿科研

<a id="item-science-news-1"></a>
### [亚马逊“印第安面包”并非真菌，而是古代面包](https://arstechnica.com/science/2026/12/amazons-indigenous-breads-thought-to-be-a-fungus-were-actually-bread/) ⭐️ 7.0/10

巴西圣保罗大学 Laura Pereira Furquim 领导的一组考古学家分析了 44 件亚马逊“印第安面包”块状标本，确认它们是面包，其中一些可追溯至 13 世纪，并被有意埋藏储存。该发现推翻了长期以来把这些块状物视为地下真菌生长物的解释。

rss · Ars Technica Science · 12月31日 13:00

**「背景」** 此前亚马逊地区没有可识别面包遗存的考古记录，部分原因是热带土壤中的微生物会迅速分解有机物。20 世纪 70 年代的一份报告还曾把这些块状物误判为真菌菌丝体，新分析则直接支持了当地关于它们是面包的说法。

**「影响」** 如果结论成立，这将把“印第安面包”从真菌生长物改认作古代储藏食物，为亚马逊古代饮食和储存实践提供直接证据。不过，现有报道未详述鉴定方法、对照或保存条件，因此尚不能据此推断其制作工艺或当时的食用方式。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.smithsonianmag.com/smart-news/archaeologists-kept-finding-mysterious-doughy-blobs-in-the-amazon-what-they-thought-was-fungus-turned-out-to-be-centuries-old-loaves-of-bread-180990042/">Archaeologists Kept Finding Mysterious, Doughy Blobs in the Amazon .</a></li>

</ul>
</details>

**标签**: `#前沿科研`, `#考古学`, `#亚马逊`, `#古代饮食`, `#面包`

---
{% endraw %}
