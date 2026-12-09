---
title: Seagate Media Server应用程序-任意文件下载
cve: ''
severity: 低危
type: 任意文件下载
vendor: ''
product: Seagate Media Server
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BIIY7gwe-PbWugTCJILRG_0vbkil51vNZsEurx6eGGSb1rglkBSfhu6Yw3fqpHlyH2qJWy4BhinfpI0oXUs_iqbWfeF3Y3EF5gLqfzdY
references:
- https://www.ddpoc.com/DVB-2021-1416.html
---

# Seagate Media Server应用程序-任意文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BIIY7gwe-PbWugTCJILRG_0vbkil51vNZsEurx6eGGSb1rglkBSfhu6Yw3fqpHlyH2qJWy4BhinfpI0oXUs_iqbWfeF3Y3EF5gLqfzdY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：任意文件下载
- **影响产品**：Seagate Media Server
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Seagate Media Server应用程序 【漏洞描述】 Seagate PersonalCloud是一种消费级网络连接存储设备（NAS）。Personal Cloud与Seagate MediaServer应用程序一起部署，允许用户轻松访问他们的电影，音乐和照片。无需身份验证即可访问Seagate MediaServer，默认情况下，匿名用户可以将文件上载到的公用文件夹。目前发现Seagate MediaServer容易受到路径遍历的影响，允许未经身份验证的攻击者从NAS下载任意文件。由于Seagate MediaServer以root权限运行，因此可以利用此问题从NAS检索敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1416.html
