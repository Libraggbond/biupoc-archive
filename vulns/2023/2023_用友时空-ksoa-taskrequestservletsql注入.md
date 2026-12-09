---
title: 用友时空 KSOA TaskRequestServletSQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友时空KSOA
published: '2023-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HXnadAD2XdVUHoPg5k5U49cL7vRIXXVk10QeCAZtt2-qgEJJXe5Af_5wlfaXVvlNFINZqSGbDT8sVT3CwkCEMMxBZJ-SF_oN
references:
- https://www.ddpoc.com/DVB-2023-4910.html
---

# 用友时空 KSOA TaskRequestServletSQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HXnadAD2XdVUHoPg5k5U49cL7vRIXXVk10QeCAZtt2-qgEJJXe5Af_5wlfaXVvlNFINZqSGbDT8sVT3CwkCEMMxBZJ-SF_oN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友时空KSOA
- **收录日期**：2023-08-11
- **PoC 状态**：Not yet public

## 描述

用友时空KSOA是建立在SOA理念指导下研发的新一代产品，该漏洞是因为参数unitid缺少对外部输入SQL语句的验证，攻击者可利用该漏洞执行非法SQL命令窃取数据库敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4910.html
