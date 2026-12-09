---
title: SNIProxy new_address 堆溢出漏洞
cve: ''
severity: 中危
type: Overflow
vendor: ''
product: SNIProxy
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b20zoOKCoQls1oDHc-L8lMROJzPl21NqJNTPlpj6gaF2PExXbFnxATjhVcJkZPtzt3fHrOgfkCj7Fjx_Jw
references: []
---

# SNIProxy new_address 堆溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b20zoOKCoQls1oDHc-L8lMROJzPl21NqJNTPlpj6gaF2PExXbFnxATjhVcJkZPtzt3fHrOgfkCj7Fjx_Jw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Overflow
- **影响产品**：SNIProxy
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

SNIProxy 中存在堆溢出漏洞。该漏洞是由于未正确验证 Host header 或者 SNI data 的长度，就将其复制进入一个固定长度的栈堆所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
