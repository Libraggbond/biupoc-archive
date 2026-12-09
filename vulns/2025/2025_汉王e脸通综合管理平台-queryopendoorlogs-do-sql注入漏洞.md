---
title: 汉王e脸通综合管理平台 queryOpenDoorLogs.do SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lMnbchNogBQqXduZ5PfcqXwi-AKBYRxdD6qWOARDSs-NnZjVV_wBr73kXttyDtCPmp7i4LeMjgepYzukDO0V0peZi-p_O131meCOzGnyG032c3hqdElf7T6Stb6USsU
references:
- https://mrxn.net/jswz/hanvon-efacego-queryOpenDoorLogs-sqli.html
- https://ddpoc.com/DVB-2025-9761.html
- https://github.com/bigblackhat/oFx/blob/main/docs/CHANGELOG.md
- https://cn-sec.com/archives/4303051.html
- https://mrxn.net/jswz/page/15
- https://ddpoc.com/news.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.secevery.com/toBugInfo?id=1917125480136097794
---

# 汉王e脸通综合管理平台 queryOpenDoorLogs.do SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lMnbchNogBQqXduZ5PfcqXwi-AKBYRxdD6qWOARDSs-NnZjVV_wBr73kXttyDtCPmp7i4LeMjgepYzukDO0V0peZi-p_O131meCOzGnyG032c3hqdElf7T6Stb6USsU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-26
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台 queryOpenDoorLogs.do SQL注入漏洞。攻击者可在无需认证的情况下，通过构造恶意请求参数注入恶意 SQL语句，导致数据库信息泄露、数据篡改甚至系统权限提升，影响系统数据安全和完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-queryOpenDoorLogs-sqli.html
- https://ddpoc.com/DVB-2025-9761.html
- https://github.com/bigblackhat/oFx/blob/main/docs/CHANGELOG.md
- https://cn-sec.com/archives/4303051.html
- https://mrxn.net/jswz/page/15
- https://ddpoc.com/news.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.secevery.com/toBugInfo?id=1917125480136097794
