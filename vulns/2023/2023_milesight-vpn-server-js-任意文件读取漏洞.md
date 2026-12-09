---
title: Milesight VPN server.js 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: Milesight VPN
published: '2023-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VQ3V7IQATPQJ6MGQudnfjvWbhw3SgGQXHQzSmVAXEAGn2Ub1sCe4KfH1vbG_MbBDoJ3y2o2UDD6VkyoI48W5UPJqkbTfO29MR4qE
references:
- https://gobysec.net/updates#Milesight
---

# Milesight VPN server.js 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VQ3V7IQATPQJ6MGQudnfjvWbhw3SgGQXHQzSmVAXEAGn2Ub1sCe4KfH1vbG_MbBDoJ3y2o2UDD6VkyoI48W5UPJqkbTfO29MR4qE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Milesight VPN
- **收录日期**：2023-08-14
- **PoC 状态**：Not yet public

## 描述

MilesightVPN 是一款软件，一个 Milesight 产品的 VPN 通道设置过程更加完善，并可通过网络服务器界面连接状态。攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Milesight
