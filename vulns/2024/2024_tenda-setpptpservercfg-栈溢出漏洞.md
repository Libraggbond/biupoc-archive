---
title: Tenda SetPptpServerCfg 栈溢出漏洞
cve: ''
severity: 高危
type: Overflow
vendor: ''
product: PPTP
published: '2024-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uUIkSEihijo9-cItG2XrQefHWCxkMKqq-zBOBEyUfTwm5t-7D_hDUDSL6D1Hkv5APnhPIOyex8766QTK6PhV
references: []
---

# Tenda SetPptpServerCfg 栈溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uUIkSEihijo9-cItG2XrQefHWCxkMKqq-zBOBEyUfTwm5t-7D_hDUDSL6D1Hkv5APnhPIOyex8766QTK6PhV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Overflow
- **影响产品**：PPTP
- **收录日期**：2024-06-28
- **PoC 状态**：Not yet public

## 描述

Tenda中存在栈溢出漏洞。该漏洞是由于对发送到服务器的startIp参数验证不当造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
