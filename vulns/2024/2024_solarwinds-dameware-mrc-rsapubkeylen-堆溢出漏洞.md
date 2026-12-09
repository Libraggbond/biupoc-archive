---
title: SolarWinds DameWare MRC RsaPubKeyLen 堆溢出漏洞
cve: ''
severity: 中危
type: Overflow
vendor: ''
product: SolarWinds DameWare MRC
published: '2024-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KHD0oUgStnCvc0sey7gTkyjozHQx-BjsyfXSN0WOjR5mEK3XtzWcFaFbke9PLBIyzqrkdbHUkNFV8ZlaE6mDDSydzRAC3Sss5OchfrM
references: []
---

# SolarWinds DameWare MRC RsaPubKeyLen 堆溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KHD0oUgStnCvc0sey7gTkyjozHQx-BjsyfXSN0WOjR5mEK3XtzWcFaFbke9PLBIyzqrkdbHUkNFV8ZlaE6mDDSydzRAC3Sss5OchfrM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Overflow
- **影响产品**：SolarWinds DameWare MRC
- **收录日期**：2024-04-26
- **PoC 状态**：Not yet public

## 描述

SolarWinds DameWare Mini Remote Control中存在堆溢出漏洞。该漏洞是由于用户可以控制RsaPubKeyLen参数的长度，导致memcpy大小分配错误引起的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
