---
title: Jeeplus快速开发平台 validateMobileExist SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: jeeplus
product: JeePlus
published: '2024-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8-HKvIDUjUQ4YhjCcPRxAXCPhGUJcx37d323jeNmcxSOW_fZ6-XQimMGTmK-VzBEPcYr4poYIac5IC09sgZTU3EpoLOUn9R-Z1gHY2zKfXRnwNnfDDnOJQ
references:
- https://www.ddpoc.com/DVB-2024-6157.html
---

# Jeeplus快速开发平台 validateMobileExist SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8-HKvIDUjUQ4YhjCcPRxAXCPhGUJcx37d323jeNmcxSOW_fZ6-XQimMGTmK-VzBEPcYr4poYIac5IC09sgZTU3EpoLOUn9R-Z1gHY2zKfXRnwNnfDDnOJQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：JeePlus
- **收录日期**：2024-02-19
- **PoC 状态**：Not yet public

## 描述

Jeeplus快速开发平台 validateMobileExist接口存在SQL注入漏洞，未经授权的攻击者可利用此漏洞获取数据库权限，进一步利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6157.html
