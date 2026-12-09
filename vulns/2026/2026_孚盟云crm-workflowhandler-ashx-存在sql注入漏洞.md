---
title: 孚盟云CRM WorkFlowHandler.ashx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2026-04-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/13aRDB0iCEmQcoQjPC32d_PUhN0MhrhkvliazM3h7s32ch_gQxsCGhX4HohZblAlLuz_gARZgDf8LbPjEESiwbdMU-85S6gDf-ODBPZjfr9ZIA
references:
- https://mrxn.net/jswz/fumacrm-Dingding-WorkFlowHandler-sqli.html
- https://www.ddpoc.com/DVB-2026-11071.html
- https://www.gm7.org/archives/91285
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://blog.csdn.net/qq_41904294/article/details/135708887
---

# 孚盟云CRM WorkFlowHandler.ashx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/13aRDB0iCEmQcoQjPC32d_PUhN0MhrhkvliazM3h7s32ch_gQxsCGhX4HohZblAlLuz_gARZgDf8LbPjEESiwbdMU-85S6gDf-ODBPZjfr9ZIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2026-04-09
- **PoC 状态**：Not yet public

## 描述

孚盟云CRM WorkFlowHandler.ashx 存在SQL注入漏洞，攻击者可通过构造恶意请求获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-Dingding-WorkFlowHandler-sqli.html
- https://www.ddpoc.com/DVB-2026-11071.html
- https://www.gm7.org/archives/91285
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5
- https://blog.csdn.net/qq_41904294/article/details/135708887
