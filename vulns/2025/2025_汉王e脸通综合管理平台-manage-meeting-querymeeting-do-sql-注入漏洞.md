---
title: 汉王e脸通综合管理平台 /manage/meeting/queryMeeting.do SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: 汉王
product: 汉王e脸通
published: '2025-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/44vCZbzd0OIFuXCfsw9UWrmnJ7EDMQg8NokbI6-zq7_BvkhMGwnMLY-5qK6FErFEX2iTyuRcsMLQKjbi0VWC412yNjDQM8aDvwBsKUAKGA23ku9OQBoT5FY1BIVvAvAcf7YSVwUBGg
references:
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://nosec.org/m/share/5895.html
- https://blog.csdn.net/murphysec/article/details/149058449
- https://www.secevery.com/toBugInfo?id=1917125480136097794
---

# 汉王e脸通综合管理平台 /manage/meeting/queryMeeting.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/44vCZbzd0OIFuXCfsw9UWrmnJ7EDMQg8NokbI6-zq7_BvkhMGwnMLY-5qK6FErFEX2iTyuRcsMLQKjbi0VWC412yNjDQM8aDvwBsKUAKGA23ku9OQBoT5FY1BIVvAvAcf7YSVwUBGg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：汉王e脸通
- **收录日期**：2025-07-14
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是一款用于智慧园区管理的综合管理系统。该系统的 /manage/meeting/queryMeeting.do 接口存在SQL注入漏洞，攻击者可以通过构造恶意SQL查询来利用此漏洞。SQL注入漏洞可能导致敏感数据泄露、数据篡改或删除，甚至可能被用于执行恶意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://nosec.org/m/share/5895.html
- https://blog.csdn.net/murphysec/article/details/149058449
- https://www.secevery.com/toBugInfo?id=1917125480136097794
