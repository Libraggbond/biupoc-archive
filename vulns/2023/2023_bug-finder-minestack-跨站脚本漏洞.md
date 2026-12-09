---
title: Bug Finder MineStack 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: MineStack
published: '2023-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sSg_1ptc-zvxqQXWoE5b2Jy31F-OWjuxEStOtvp09HcSsHW48ZG7pCnri8xiPrGPElaWX2tRPxRNQxf-x8ZyI7be
references: []
---

# Bug Finder MineStack 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sSg_1ptc-zvxqQXWoE5b2Jy31F-OWjuxEStOtvp09HcSsHW48ZG7pCnri8xiPrGPElaWX2tRPxRNQxf-x8ZyI7be) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：MineStack
- **收录日期**：2023-07-24
- **PoC 状态**：Not yet public

## 描述

Bug Finder MineStack是Bug Finder公司的一个数字采矿平台。 Bug Finder MineStack 1.0版本存在跨站脚本漏洞，该漏洞源于组件 Ticket Handler 中的文件 /user/ticket/create 存在一些未知处理，通过参数message 导致跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
