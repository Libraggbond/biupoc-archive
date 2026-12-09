---
title: Hashcash hashcash.c array_push函数 远程数据堆缓冲区溢出漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Hashcash
published: '2006-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/j3vQuu1u7bDmKuC3vmYKI7UQGZ3SRmYbP-MJaaEpX_i1DA_4g8on3yuCeUWSt_9-MWn7Pg8tttN-CnqPfVElNHNL_aeDu68y5P6_prePQR_eJ38J7WDm-jDGTXUe
references:
- https://stack.chaitin.com/vuldb/detail/7ce65c8f-bcef-420b-816f-e62f8674ca85
---

# Hashcash hashcash.c array_push函数 远程数据堆缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/j3vQuu1u7bDmKuC3vmYKI7UQGZ3SRmYbP-MJaaEpX_i1DA_4g8on3yuCeUWSt_9-MWn7Pg8tttN-CnqPfVElNHNL_aeDu68y5P6_prePQR_eJ38J7WDm-jDGTXUe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Hashcash
- **收录日期**：2006-06-28
- **PoC 状态**：Not yet public

## 描述

Hashcash 1.21之前版本的hashcash.c中array_push函数内基于数据堆的缓冲区溢出，可能让远程攻击者通过特制的条目执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/7ce65c8f-bcef-420b-816f-e62f8674ca85
