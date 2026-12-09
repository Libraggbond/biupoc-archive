---
title: 汉王e脸通综合管理平台 /manage/intercom/..;/..;/manage/meetingRoom/queryMeetingRoom.do SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4hVI-vT4cZqs4RMBS1O3PFifLnbhSoDl08mCYj9TEZDn9WdeVqxPJKu5FPorzqIMzmmcPlQUp4y2_M7ZZtbldAbuuPnVFXDPj9VFJ5A__ehyOqfnAGQZNX2vRxuhaieCc5ve9s6I5fvXdPN0GHgz4QMhYTEyqGq17ME
references:
- https://ddpoc.com/DVB-2025-9682.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://nosec.org/m/share/5898.html
- https://cn-sec.com/archives/4288365.html
- https://blog.csdn.net/murphysec/article/details/149058449
---

# 汉王e脸通综合管理平台 /manage/intercom/..;/..;/manage/meetingRoom/queryMeetingRoom.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4hVI-vT4cZqs4RMBS1O3PFifLnbhSoDl08mCYj9TEZDn9WdeVqxPJKu5FPorzqIMzmmcPlQUp4y2_M7ZZtbldAbuuPnVFXDPj9VFJ5A__ehyOqfnAGQZNX2vRxuhaieCc5ve9s6I5fvXdPN0GHgz4QMhYTEyqGq17ME) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-17
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是一款用于智慧园区管理的综合性平台，提供多种功能以提升园区管理效率。该平台的 queryMeetingRoom.do 接口存在SQL注入漏洞，攻击者可能通过该漏洞获取数据库中的敏感信息，甚至可能完全控制数据库，造成严重的安全威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9682.html
- https://mrxn.net/jswz/hanvon-efacego-Meeting-sqli.html
- https://nosec.org/m/share/5898.html
- https://cn-sec.com/archives/4288365.html
- https://blog.csdn.net/murphysec/article/details/149058449
