---
layout: default
title: "Horizon Summary: 2026-12-26 (ZH)"
date: 2026-12-26
lang: zh
---

{% raw %}
> 从 89 条内容中筛选出 7 条重要资讯。

---

**AI 进展**
1. [vLLM v0.36.0 发布：扩展模型支持与 NVIDIA/AMD 推理优化](#item-ai-news-1) ⭐️ 8.0/10
2. [豆包工作升级多款行业工作台并支持对话定制](#item-ai-news-2) ⭐️ 6.0/10
3. [京东 PC 端上线面向 AI 操作场景的语音支付](#item-ai-news-3) ⭐️ 6.0/10

**美股动态**
1. [Lam Research 12 月 24 日收跌 1.23%：9 月季度营收创 82.2 亿美元纪录，12 月季度指引 86 亿美元](#item-us-stocks-1) ⭐️ 6.0/10
2. [VIX 五周下跌 59%，标普 500 与 SPY 于 12 月 24 日收涨](#item-us-stocks-2) ⭐️ 6.0/10
3. [IBT 测算：截至 2026 年 12 月 21 日，1 万美元储蓄账户约赚 37 美元，跑赢比特币、黄金和部分大型科技股](#item-us-stocks-3) ⭐️ 5.0/10

**国际科技**
1. [中国警告美国芯片法或引发全球经济混乱](#item-world-tech-1) ⭐️ 8.0/10

---

## AI 进展

<a id="item-ai-news-1"></a>
### [vLLM v0.36.0 发布：扩展模型支持与 NVIDIA/AMD 推理优化](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 8.0/10

vLLM 项目发布 v0.36.0，包含 1,055 个提交、427 名贡献者（其中 107 名为新贡献者），重点扩展 Qwen4 MoE、Amazon-FMR Ergo、Molmo3 等模型与多模态支持，并更新注意力/KV 缓存、投机解码及 NVIDIA、AMD ROCm 后端优化。该版本已提供 PyPI（CUDA 13.2）、ROCm 10.1 和 XPU 安装方式，以及 CUDA、ROCm、CPU、XPU Docker 镜像，同时包含 Rust 前端 API 与打包构建更新。

github · khluu · 12月25日 10:21

**「背景」** vLLM 是面向大语言模型的高吞吐、内存高效推理与 serving 引擎，最初由加州大学伯克利分校 Sky Computing Lab 开发（tool-1-1、tool-1-2）。本次发布说明未提供与上一版本的整体对比，主要按模型支持、引擎核心、后端性能和打包等维度列出变更。

**「影响」** 对部署方而言，新版本提供可直接安装的 CUDA、ROCm、XPU 与 CPU 制品，并带来多项后端与解码优化，但发布说明未交代性能数据的基准条件。项目报告的提升包括 Hopper 上 GLM-5.3-Flash 专用解码端到端吞吐提升 11.8–12.0%，以及 Humming WNA16 线性层带来 1.1–3.4 倍端到端吞吐提升，这些应视为项目方声明而非独立验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/vllm-project/vllm">GitHub - vllm-project/vllm: A high-throughput and memory ...</a></li>
<li><a href="https://vllm.ai/">vLLM — Fast, Memory-Efficient LLM Inference &amp; Serving</a></li>

</ul>
</details>

**标签**: `#本地 AI`, `#vLLM`, `#推理引擎`, `#KV Cache`, `#ROCm`

---

<a id="item-ai-news-2"></a>
### [豆包工作升级多款行业工作台并支持对话定制](https://mp.weixin.qq.com/s/C8I7AblJuHYmY-_JVxUagw) ⭐️ 6.0/10

12 月 24 日，豆包工作宣布升级营销、游戏、金融、短剧等多款工作台，新增可视化操作面板，并支持通过对话定制专属工作台，无需选择技能或配置插件。其中，即梦短剧工作台可在一个窗口完成剧本、分镜和成片，营销工作台接入抖音热榜、蝉妈妈，金融工作台可免费查看 Wind 市场和个股数据，游戏工作台新增灵感库试玩区。

telegram · zaihuapd · 12月25日 09:55

**「背景」** 豆包工作此前被定位为字节跳动的 AI 智能体办公客户端，接入豆包 2.1 系列大模型，可授权操作本地文件、软件与浏览器，并搭配技能与连接器实现自动化办公。此次升级将高频任务和常用工具集中到可视化面板，并允许通过对话定制工作台，官方称无需再手动选技能、配插件。

**「影响」** 据报道，此次工作台升级旨在简化操作流程；对营销、金融和短剧用户而言，外部数据查询与创作流程可集中在同一工作台，例如免费查看 Wind 财经数据，或在短剧工作台的单窗口中完成从剧本、分镜到成片，从而减少跨工具切换。

<details><summary>参考链接</summary>
<ul>
<li>豆包工作 - 字节跳动AI智能体办公客户端</li>
<li><a href="https://www.sohu.com/a/1119368689_122066678">豆包工作升级“工作台”功能，新增短剧、营销等工具_用户_数据服务_创意</a></li>
<li><a href="https://news.17173.com/content/12242026/173436403.shtml">豆包工作升级“工作台”：营销、游戏、金融、短剧等上新</a></li>

</ul>
</details>

**标签**: `#AI Agent`, `#豆包`, `#即梦`, `#AI 生成`

---

<a id="item-ai-news-3"></a>
### [京东 PC 端上线面向 AI 操作场景的语音支付](https://mp.weixin.qq.com/s/LokrzRzdj9IaZ1dzYF0oAw) ⭐️ 6.0/10

京东于 12 月 25 日在 PC 端上线语音支付功能，称其为行业首个面向 AI 操作电脑（Computer Use）场景的同类功能：AI 协助选好商品并进入收银台后，用户语音确认，经声纹核验和风控检查即可付款，无需手输密码。已接入京东收银台的商家可一键升级开通，新商家和开发者可由 AI 协助完成配置上线，京东称该功能不绑定特定硬件或 AI 软件。

telegram · zaihuapd · 12月26日 04:02

**「背景」** 此次上线将语音支付置于 AI 协助选品后的收银环节，并面向已接入收银台的商家提供一键升级。京东未披露该功能与此前支付方式或同类方案在安全性、成功率等方面的对比数据，因此“行业首个”仅为京东自述。

**「影响」** 对愿意使用该功能的用户而言，AI 完成选品后可直接语音确认付款，减少手动输入密码的步骤，为 Computer Use 购物提供了支付闭环。京东未公布覆盖规模、交易成功率或声纹核验的安全指标，实际效果和风险控制能力仍待验证。

**标签**: `#AI Agent`, `#Computer Use`, `#语音支付`, `#电商`, `#AI 应用落地`

---

## 美股动态

<a id="item-us-stocks-1"></a>
### [Lam Research 12 月 24 日收跌 1.23%：9 月季度营收创 82.2 亿美元纪录，12 月季度指引 86 亿美元](https://247wallst.com/investing/2026/12/25/buy-the-dip-lam-research-is-59-off-its-high-at-15-times-forward-earnings/?.tsrc=rss) ⭐️ 6.0/10

12 月 24 日（周四）美股收盘，Lam Research（NASDAQ:LRCX）报 179.05 美元，跌 1.23%，较 6 月 30 日 433.33 美元的纪录收盘价低 58.7%，市值 2236.6 亿美元。公司已披露的 9 月 27 日止季度营收创 82.2 亿美元纪录（同比增 54%，上年同期 53.2 亿美元）、GAAP 每股收益 2.19 美元，而 12 月季度指引为营收 86 亿美元±4 亿美元、每股收益 2.33 美元±0.15 美元，董事会另于 11 月授权 250 亿美元回购。

rss · Yahoo Finance US Index ETFs · 12月25日 13:36

**「背景与比较基准」** 从更长区间看，该股较 2024 年 12 月 24 日 73.83 美元的收盘价上涨 142.5%，但较 2025 年 12 月 24 日 177.33 美元仅涨约 1.0%，同期 SPY 涨约 7%；文章称其 trailing 市盈率为 27 倍，高于过去 13 年 21 倍的中位数，远期市盈率为 15 倍。管理层同时预计 2027 年行业设备支出将超过 2000 亿美元，高于 2026 年 1500 亿美元中段区间。

**「业务与监管影响」** 中国在 9 月季度贡献 35%的营收（约 29 亿美元，6 月季度为 26%），并约占 15 亿美元环比增量的四分之三，公司将其归因于成熟制程支出时点；管理层已预计本季度中国营收显著下降，同时仍给出环比走高的总营收指引。美国国会一致通过收紧芯片及芯片制造设备出口管制的法案，特朗普周四表示将签署，法案成为法律后华盛顿有 150 天（可延长最多 90 天）制定含维修服务在内的国别许可清单，但哪些 Lam 产品会被列入尚不清楚，公司也未披露其 24.9 亿美元客户支持业务中来自中国的比例。

**标签**: `#Lam Research`, `#semiconductor equipment`, `#quarterly results`, `#export controls`, `#AI capex`

---

<a id="item-us-stocks-2"></a>
### [VIX 五周下跌 59%，标普 500 与 SPY 于 12 月 24 日收涨](https://247wallst.com/investing/2026/12/25/the-vix-just-fell-59-in-five-weeks-the-biggest-five-week-drop-on-weekly-closes-since-1990/?.tsrc=rss) ⭐️ 6.0/10

据文章，Cboe 波动率指数（VIX）在 2026 年 12 月 24 日美国市场收盘报 14.82，较 11 月 20 日周五收盘的 35.89 下跌 59%，为 Cboe 自 1990 年 1 月以来数据中最大的五周周收盘跌幅；同日 SPY 收涨 0.79%至 740.23 美元，标普 500 指数收涨 0.71%至 7430.93 点。由于 12 月 25 日休市，12 月 24 日为当周最后一个收盘日。

rss · Yahoo Finance US Index ETFs · 12月25日 20:32

**「背景」** VIX 基于标普 500 期权价格编制，用于反映交易员对未来 30 天市场波动的预期。文章列出的前一五周周收盘纪录为 2025 年 4 月 11 日的 37.56 降至 5 月 16 日的 17.24，跌幅 54.1%；若以日收盘计算，2025 年 4 月 8 日的 52.33 降至 5 月 13 日的 18.22，跌幅 65.2%，幅度更大。

**「市场反应」** 文章称，追踪 VIX 本身预期波动的 VVIX 收于 79.12，为 2024 年 7 月以来最低；市场分析师 Neil Sethi 将其解读为交易员为防范波动率再次飙升所支付的成本下降。

**标签**: `#VIX`, `#S&amp;P 500`, `#SPY`, `#volatility`, `#US equities`

---

<a id="item-us-stocks-3"></a>
### [IBT 测算：截至 2026 年 12 月 21 日，1 万美元储蓄账户约赚 37 美元，跑赢比特币、黄金和部分大型科技股](https://www.ibtimes.com/savings-account-outperformed-bitcoin-gold-nvidia-2026-3811217?.tsrc=rss) ⭐️ 5.0/10

国际商业时报（IBT）的一项假设性配置测算显示，若在 2025 年底将 1 万美元分别投入不同资产，按截至 2026 年 12 月 21 日收盘的历史价格计算，美国平均储蓄账户约增值 37 美元（+0.4%）。同一测算中，苹果（AAPL）以+26.2%表现最佳，QQQ 和 SPY 分别上涨 10.9%和 8.5%，而英伟达（NVDA）、微软（MSFT）、特斯拉（TSLA）、黄金 ETF（GLD）和比特币（BTC）等录得负回报，以太坊（ETH）以-49.9%表现最差。

rss · Yahoo Finance US Index ETFs · 12月25日 11:11

**「背景」** 该比较独立计算 13 种储蓄和投资选项的 1 万美元期末价值，市场回报采用 2025 年 12 月 31 日与 2026 年 12 月 21 日的调整后收盘价，并假设股息和分派再投资、无追加投入或赎回。IBT 指出，储蓄和存单回报按 FDIC 全国平均利率估算，所有回报均为名义值且不含税和交易费，覆盖期不足一年，也未计入波动率、投资风险或通胀对购买力的影响。

**标签**: `#S&amp;P 500`, `#Nasdaq-100`, `#Apple`, `#Nvidia`, `#personal finance`

---

## 国际科技

<a id="item-world-tech-1"></a>
### [中国警告美国芯片法或引发全球经济混乱](https://www.bbc.co.uk/news/articles/c9x22ny8pjpno?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

2026 年 12 月 25 日，中国就美国一项芯片立法发出警告，称其可能引发全球经济混乱。特朗普承认，该立法“很可能引发大规模贸易战，甚至更糟”。

rss · BBC Technology · 12月25日 14:01

**「背景」** 据《每日电讯报》报道，美国总统特朗普确认将于周四签署该法，尽管他公开警告该法若引发贸易战可能损害全球经济。另一报道指出，该法收紧了先进半导体芯片出口。

**「影响」** 据 BBC 报道，中国警告称，这些芯片出口管制若成为法律，将导致国际供应链出现“大规模中断和混乱”，并威胁采取“坚决反制措施”。另一报道称，中方认为相关立法违反了特朗普与习近平此前达成的贸易共识。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.telegraph.co.uk/us/politics/2026/12/25/china-warns-us-chip-law-will-cause-global-economic-chaos/">China warns US chip law will cause ‘global economic chaos’</a></li>
<li><a href="https://www.vanguardngr.com/2026/12/china-warns-trumps-chip-export-law-could-trigger-global-economic-chaos/">China warns Trump’s chip export law could trigger global ...</a></li>
<li><a href="https://www.bbc.co.uk/news/articles/c9x22ny8pjpno">China warns of global economic chaos over US chip law - BBC News</a></li>
<li><a href="https://www.bbc.com/news/articles/c9x22ny8pjpno">China threatens reprisals as Trump says he&#x27;ll sign chip controls law</a></li>
<li><a href="https://www.indiandefensenews.in/2026/12/china-warns-of-fresh-trade-retaliation.html">China Warns of Fresh Trade Retaliation As US Chip Bill Threatens...</a></li>

</ul>
</details>

**标签**: `#国际科技`, `#半导体`, `#出口管制`, `#中美关系`, `#产业政策`

---
{% endraw %}
