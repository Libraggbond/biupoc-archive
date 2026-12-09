---
title: ThinkPHP lang文件包含漏洞
cve: ''
severity: 中危
type: 本地文件包含
vendor: php
product: PHP
published: '2024-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZIrHoYijlNJd4dR-DMNp8Bz-RNtNxDF-7ddUCYMIdfb3t1SBHv5DtWwdC-xPEJbPZ6anzl5wZSs
references:
- https://www.ddpoc.com/DVB-2024-5922.html
---

# ThinkPHP lang文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZIrHoYijlNJd4dR-DMNp8Bz-RNtNxDF-7ddUCYMIdfb3t1SBHv5DtWwdC-xPEJbPZ6anzl5wZSs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：本地文件包含
- **影响产品**：PHP
- **收录日期**：2024-01-09
- **PoC 状态**：Not yet public

## 描述

ThinkPHP是一个在中国使用较多的PHP框架。在其6.0.13版本及以前，存在一处本地文件包含漏洞。当多语言特性被开启时，攻击者可以使用lang参数来包含任意PHP文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-5922.html
