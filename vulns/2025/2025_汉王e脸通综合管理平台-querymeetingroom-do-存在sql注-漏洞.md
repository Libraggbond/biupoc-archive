---
title: 汉王e脸通综合管理平台 queryMeetingRoom.do 存在SQL注⼊漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RpSDtao5aX9tNFQBEa8KyKT_yoAvanbK_4VYfVCh6ba97Hodh_Z8Gn17b1McTwVem7Z4VuZMzyXh3fZ4kfnq8F7yn2Tupfr1qehmgYzX3q5I9Yjcs0EdI_RhqfLhPkmz0wK7uA
references:
- https://ddpoc.com/DVB-2025-9682.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://cn-sec.com/archives/4288365.html
- https://nosec.org/m/share/5898.html
- https://mrxn.net/jswz/hanvon-efacego-queryMeetingFile-sqli.html
---

# 汉王e脸通综合管理平台 queryMeetingRoom.do 存在SQL注⼊漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RpSDtao5aX9tNFQBEa8KyKT_yoAvanbK_4VYfVCh6ba97Hodh_Z8Gn17b1McTwVem7Z4VuZMzyXh3fZ4kfnq8F7yn2Tupfr1qehmgYzX3q5I9Yjcs0EdI_RhqfLhPkmz0wK7uA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-18
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台 queryMeetingRoom.do 存在SQL注⼊漏洞。攻击者可在无需认证的情况下，通过构造恶意请求参数注入恶意 SQL语句，导致数据库信息泄露、数据篡改甚至系统权限提升，影响系统数据安全和完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9682.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://cn-sec.com/archives/4288365.html
- https://nosec.org/m/share/5898.html
- https://mrxn.net/jswz/hanvon-efacego-queryMeetingFile-sqli.html
