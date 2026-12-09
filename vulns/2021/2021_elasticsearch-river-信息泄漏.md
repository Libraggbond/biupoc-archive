---
title: ElasticSearch River-信息泄漏
cve: ''
severity: 低危
type: 信息泄漏
vendor: elasticsearch
product: Elasticsearch
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Oo8-Fn76QmIeJz2hWVSUAtzkOkqa887n4n7NBdHpXsFGewiiIHkMo7M12PblJjSa1iJA6DL5ikxS
references:
- https://www.ddpoc.com/DVB-2021-950.html
---

# ElasticSearch River-信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Oo8-Fn76QmIeJz2hWVSUAtzkOkqa887n4n7NBdHpXsFGewiiIHkMo7M12PblJjSa1iJA6DL5ikxS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：Elasticsearch
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ElasticSearch 【漏洞描述】该系统安装river后/_river/_search文件可能导致敏感信息泄露，攻击者利用泄漏的敏感信息，获取网站服务器敏感信息，为进一步攻击提供帮助。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-950.html
