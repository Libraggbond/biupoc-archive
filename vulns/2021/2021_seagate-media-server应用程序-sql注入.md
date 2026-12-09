---
title: Seagate Media Server应用程序-SQL注入
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: Seagate Media Server
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7zmNPl7y3rdCn1WV1UysdO5K4PDrg6lRNM0fV4OblJp11fNxR2M406FAClexo7jZ6cohD9E95yfol3iNKaJxSwQDlpZo
references:
- https://www.ddpoc.com/DVB-2021-573.html
---

# Seagate Media Server应用程序-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7zmNPl7y3rdCn1WV1UysdO5K4PDrg6lRNM0fV4OblJp11fNxR2M406FAClexo7jZ6cohD9E95yfol3iNKaJxSwQDlpZo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Seagate Media Server
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Seagate Media Server应用程序 【漏洞描述】 Seagate PersonalCloud是一种消费级网络连接存储设备（NAS）。Personal Cloud与Seagate MediaServer应用程序一起部署，允许用户轻松访问他们的电影，音乐和照片。无需身份验证即可访问Seagate Media Server。目前发现SeagateMedia Server受到多个SQL注入漏洞的影响。未经身份验证的攻击者可以利用此漏洞来检索或修改Seagate MediaServer使用的数据库中的任意数据。Seagate Media Server使用单独的SQLite3数据库，该数据库限制了攻击者可以对此漏洞执行的操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-573.html
