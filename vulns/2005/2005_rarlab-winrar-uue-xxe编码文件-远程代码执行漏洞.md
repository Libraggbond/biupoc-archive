---
title: RARLAB WinRAR UUE/XXE编码文件 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: RARLAB WinRAR
published: '2005-10-20 18:02:00'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PDYW3-lslqCjkXr2XXCRLJJCY8_Jnrbkt7S0qdtepuzErNq9P91D_dRmOfYP99aKZqLcLAYnMAkVOGjBe9eprGKASMoHilzDJL0sr3xgtO_EepY
references:
- https://www.exploit-db.com/shellcodes/26342
- https://app.opencve.io/cve/?product=winrar&vendor=rarlab
- https://cve.scap.org.cn/vulnerabilities?page=17576
- https://cve.imfht.com/detail/CVE-2005-2469
---

# RARLAB WinRAR UUE/XXE编码文件 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PDYW3-lslqCjkXr2XXCRLJJCY8_Jnrbkt7S0qdtepuzErNq9P91D_dRmOfYP99aKZqLcLAYnMAkVOGjBe9eprGKASMoHilzDJL0sr3xgtO_EepY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：RARLAB WinRAR
- **收录日期**：2005-10-20 18:02:00
- **PoC 状态**：Not yet public

## 描述

WinRar是非常流行的压缩/解压工具。 在显示诊断错误消息通知用户UUE/XXE编码文件中存在无效的文件名时存在格式串漏洞，导致在解码恶意的UUE/XXE文件时会执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/shellcodes/26342
- https://app.opencve.io/cve/?product=winrar&vendor=rarlab
- https://cve.scap.org.cn/vulnerabilities?page=17576
- https://cve.imfht.com/detail/CVE-2005-2469
