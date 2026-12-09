---
title: Django Admin 弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: djangoproject
product: Django
published: '2023-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CIzqJRYg-m3k7KCd1FnsiZLOT5WZbmPda9VKIEFJPDRStRxFnPtW-FxFNdfdlDPHtxe_0uo
references:
- https://stack.chaitin.com/vuldb/detail/c66d860c-275e-40cb-8458-64429601f1de
---

# Django Admin 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CIzqJRYg-m3k7KCd1FnsiZLOT5WZbmPda9VKIEFJPDRStRxFnPtW-FxFNdfdlDPHtxe_0uo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：Django
- **收录日期**：2023-12-20
- **PoC 状态**：Not yet public

## 描述

Django是一款被广泛使用的Python Web开发框架。其中，Django Admin是一款强大的内置应用，用于架构网站的管理部分。如果Django Admin使用了默认或过于简单的弱口令，就可能存在弱口令漏洞，从而使其暴露在未经授权的访问和潜在攻击者面前。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/c66d860c-275e-40cb-8458-64429601f1de
