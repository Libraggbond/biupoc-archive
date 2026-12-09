---
title: Kibana 弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: elastic
product: Kibana
published: '2023-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b53PhZCqnVGKjDRd5GOT2UzRxUNie2JQQt6Vaf0h5cNsezcyCo6VwfWO25L0VRQ
references:
- https://www.aliyun.com/product/news/15035
- https://hackviser.com/tactics/pentesting/services/kibana
- https://blog.csdn.net/2301_76631050/article/details/140938669
- https://www.gm7.org/archives/24339
- https://cloud.tencent.com/developer/article/1535121
- https://discuss.elastic.co/t/kibana-vulnerability/98854
- https://devops.stackexchange.com/questions/21357/default-kibana-password
---

# Kibana 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b53PhZCqnVGKjDRd5GOT2UzRxUNie2JQQt6Vaf0h5cNsezcyCo6VwfWO25L0VRQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：Kibana
- **收录日期**：2023-12-20
- **PoC 状态**：Not yet public

## 描述

Kibana是Elastic Stack的一部分，主要用于搜索、查看和与存储在Elasticsearch索引中的数据进行交互。如果Kibana使用的是默认或过于简单的弱口令，就可能存在弱口令漏洞，这可能使Kibana服务器对未经授权的访问和潜在攻击者暴露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.aliyun.com/product/news/15035
- https://hackviser.com/tactics/pentesting/services/kibana
- https://blog.csdn.net/2301_76631050/article/details/140938669
- https://www.gm7.org/archives/24339
- https://cloud.tencent.com/developer/article/1535121
- https://discuss.elastic.co/t/kibana-vulnerability/98854
- https://devops.stackexchange.com/questions/21357/default-kibana-password
