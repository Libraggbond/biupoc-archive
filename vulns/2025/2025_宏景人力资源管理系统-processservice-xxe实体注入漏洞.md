---
title: 宏景人力资源管理系统 ProcessService XXE实体注入漏洞
cve: ''
severity: 中危
type: XXE
vendor: 宏景
product: 宏景人力资源管理系统
published: '2025-06-09 15:26:36'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/G1EawRPg2jCwXM0BSk8vCh4JQqoKMaAdA2ymFLFlxb6Qy-UsR3YcsyhsHFPD2UXEUR59xLLAlTtJIxWKX4tGI9A4bbcJpLdNduJYoAr7vYL_HzTqFIEsEelnzLMMNA
references:
- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
- https://cn-sec.com/archives/1001030.html
- https://mrxn.net/jswz/hjsoft-HrChangeInfoService-sqli.html
- https://www.ddpoc.com/DVB-2023-5108.html
- https://deded.de/archives/ad55d75f-ae74-4fa5-8a21-aafce7cce9ad
---

# 宏景人力资源管理系统 ProcessService XXE实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G1EawRPg2jCwXM0BSk8vCh4JQqoKMaAdA2ymFLFlxb6Qy-UsR3YcsyhsHFPD2UXEUR59xLLAlTtJIxWKX4tGI9A4bbcJpLdNduJYoAr7vYL_HzTqFIEsEelnzLMMNA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：宏景人力资源管理系统
- **收录日期**：2025-06-09 15:26:36
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
- https://cn-sec.com/archives/1001030.html
- https://mrxn.net/jswz/hjsoft-HrChangeInfoService-sqli.html
- https://www.ddpoc.com/DVB-2023-5108.html
- https://deded.de/archives/ad55d75f-ae74-4fa5-8a21-aafce7cce9ad
