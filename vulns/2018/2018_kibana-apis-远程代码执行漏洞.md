---
title: Kibana apis 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: elastic
product: Kibana
published: '2018-12-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IUBBkw1nsEnbQS-W7htovjwgiQ1TQ1s9n03oX4SdLuUhSnVAd2KlLni1LJ34WFSaBkvMK-WzoDEgwL4jilV8
references:
- https://nvd.nist.gov/vuln/detail/CVE-2019-7609
- https://github.com/vulhub/vulhub/blob/master/kibana/CVE-2019-7609/README.zh-cn.md
- https://cloud.tencent.com/developer/article/1553976
- https://kudelskisecurity.com/research/critical-kibana-vulnerability-enabling-remote-code-execution
- https://thehackernews.com/2025/03/elastic-releases-urgent-fix-for.html
- https://www.sentinelone.com/vulnerability-database/cve-2024-37287/
- https://nvd.nist.gov/vuln/detail/CVE-2025-25015
- https://discuss.elastic.co/t/kibana-8-17-3-security-update-esa-2025-06/375441
- https://blog.takake.com/posts/42518/
- https://zhuanlan.zhihu.com/p/310202753
---

# Kibana apis 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IUBBkw1nsEnbQS-W7htovjwgiQ1TQ1s9n03oX4SdLuUhSnVAd2KlLni1LJ34WFSaBkvMK-WzoDEgwL4jilV8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Kibana
- **收录日期**：2018-12-21
- **PoC 状态**：Not yet public

## 描述

Elasticsearch Kibana（前称elasticsearch-dashboard）是荷兰Elasticsearch公司的一套开源的、基于浏览器的分析和搜索Elasticsearch仪表板工具。Console是其中的一个控制台插件。 Elasticsearch Kibana 6.4.3之前版本和5.6.13之前版本中的Console插件存在安全漏洞。攻击者可通过发送请求利用该漏洞在主机操作系统上以Kibana进程权限执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2019-7609
- https://github.com/vulhub/vulhub/blob/master/kibana/CVE-2019-7609/README.zh-cn.md
- https://cloud.tencent.com/developer/article/1553976
- https://kudelskisecurity.com/research/critical-kibana-vulnerability-enabling-remote-code-execution
- https://thehackernews.com/2025/03/elastic-releases-urgent-fix-for.html
- https://www.sentinelone.com/vulnerability-database/cve-2024-37287/
- https://nvd.nist.gov/vuln/detail/CVE-2025-25015
- https://discuss.elastic.co/t/kibana-8-17-3-security-update-esa-2025-06/375441
- https://blog.takake.com/posts/42518/
- https://zhuanlan.zhihu.com/p/310202753
