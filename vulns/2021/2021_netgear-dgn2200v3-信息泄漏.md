---
title: Netgear DGN2200v3-信息泄漏
cve: ''
severity: 严重
type: 信息泄漏
vendor: netgear
product: Netgear DGN2200v3
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MICRjkgWD4Tj5vv1iNTKyLIkOigvVi0ooncdQlbeNGOBI21jcObKX097SIEFC2BKdd24bXH4cA
references:
- https://www.ddpoc.com/DVB-2021-447.html
---

# Netgear DGN2200v3-信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MICRjkgWD4Tj5vv1iNTKyLIkOigvVi0ooncdQlbeNGOBI21jcObKX097SIEFC2BKdd24bXH4cA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：信息泄漏
- **影响产品**：Netgear DGN2200v3
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Netgear 【涉及版本】Netgear DGN2200v3 【漏洞描述】通过GET访问/401_recovery.htm页面获取到id,id泄漏导致了鉴权绕过，远程命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-447.html
