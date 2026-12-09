---
title: 帆软FineReport /ReportServer 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行,SQL注入,HW-2024
vendor: 帆软
product: 帆软FineReport
published: '2024-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wyDAzfYlrpAR_06lz_QxREkCTZb_AaMCexUXGd3gEgP8moDhkojE-9Z009ovCwm1ZXvvVytHFly0-Pik8rjYBPDq2H3ipoc
references:
- https://gobysec.net/updates#FineReport
---

# 帆软FineReport /ReportServer 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wyDAzfYlrpAR_06lz_QxREkCTZb_AaMCexUXGd3gEgP8moDhkojE-9Z009ovCwm1ZXvvVytHFly0-Pik8rjYBPDq2H3ipoc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,SQL注入,HW-2024
- **影响产品**：帆软FineReport
- **收录日期**：2024-07-24
- **PoC 状态**：Not yet public

## 描述

FineReport是帆软软件开发的企业级报表设计和数据分析工具与商业智能平台。FineReport /ReportServer存在SQL注入导致远程命令执行漏洞,攻击者可通过该漏洞在服务器端写入后门，执行任意代码，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#FineReport
