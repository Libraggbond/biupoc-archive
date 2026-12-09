---
title: Microsoft Office Excel数组索引远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: microsoft
product: Microsoft Office Excel
published: '2011-09-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ug6k0qR1tqyh5Gkpz9QD2-KCIqzlTJH6usRqUNT_jXimh3cD0zNS8h2B77K2yz9xG9-gX2EsH1zKOroskpqkSlRigo3xuUHI006Kw1OnBfuf9WaajQ
references:
- https://cve.imfht.com/detail/CVE-2011-1987
- https://avd.aliyun.com/detail?id=AVD-2011-1987
- https://cve.imfht.com/detail/CVE-2011-1990
- https://www.nsfocus.net/vulndb/17732
- https://www.cnvd.org.cn/flaw/show/CNVD-2011-1417
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-072
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2008/ms08-043
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=23077
- https://nvd.nist.gov/vuln/detail/cve-2008-4266
- https://cvedetails.com/cve/CVE-2011-1990
---

# Microsoft Office Excel数组索引远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ug6k0qR1tqyh5Gkpz9QD2-KCIqzlTJH6usRqUNT_jXimh3cD0zNS8h2B77K2yz9xG9-gX2EsH1zKOroskpqkSlRigo3xuUHI006Kw1OnBfuf9WaajQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft Office Excel
- **收录日期**：2011-09-15
- **PoC 状态**：Not yet public

## 描述

Microsoft Office Excel是Office套件中的电子表格工具。 Microsoft Excel在处理特制Excel文件时存在远程代码执行漏洞。此漏洞属于整数签名问题，可导致无效数组索引，可由带负iax字段的某些记录触发。传递的负16位值稍后符号扩展到32位，然后用作堆数组的索引。由于对iax字段验证不全，可能在数组之外索引，这会导致以用户数据覆盖任意内存位置，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2011-1987
- https://avd.aliyun.com/detail?id=AVD-2011-1987
- https://cve.imfht.com/detail/CVE-2011-1990
- https://www.nsfocus.net/vulndb/17732
- https://www.cnvd.org.cn/flaw/show/CNVD-2011-1417
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-072
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2008/ms08-043
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=23077
- https://nvd.nist.gov/vuln/detail/cve-2008-4266
- https://cvedetails.com/cve/CVE-2011-1990
