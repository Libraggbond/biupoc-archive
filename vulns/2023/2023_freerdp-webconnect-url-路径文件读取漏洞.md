---
title: FreeRDP WebConnect Url 路径文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: FreeRDP WebConnect
published: '2023-10-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M6HmI3lJZU0Qx7tv0b6kKZFS1Om3cTauK1HWKDRXuvlhWs6gG3e2U12hGR0blSMmJIckTk8K8YmNiSOuBvtVXCfxvjARlaXXW0o
references:
- https://gobysec.net/updates#FreeRDP
---

# FreeRDP WebConnect Url 路径文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M6HmI3lJZU0Qx7tv0b6kKZFS1Om3cTauK1HWKDRXuvlhWs6gG3e2U12hGR0blSMmJIckTk8K8YmNiSOuBvtVXCfxvjARlaXXW0o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：FreeRDP WebConnect
- **收录日期**：2023-10-20
- **PoC 状态**：Not yet public

## 描述

FreeRDP-WebConnect 是一个开源HTML5代理，它提供对使用RDP的任何Windows服务器和工作站的Web访问。攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#FreeRDP
