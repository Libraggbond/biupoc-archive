---
title: Microsoft Word OneTableDocumentStream 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Word
published: '2015-02-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LD8s-Lmzd4hBIipgKQMbwFFRP6dkjurAtOe36AnGWUQeDhXxREaL3I7vFEZPqmpqgvDogC8ur_Jymf9bP08OgIggdgNQosMFU_kAJRMZL93WrqbPu9AU68g
references:
- https://nvd.nist.gov/vuln/detail/CVE-2015-0065
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-012
- https://srcincite.io/blog/2016/12/13/word-up-microsoft-word-onetabledocumentstream-underflow.html
- https://www.cve.org/CVERecord?id=CVE-2015-0065
- https://advisories.checkpoint.com/defense/advisories/public/2015/cpai-2015-0128.html/
- https://strobes.co/vi/cve/CVE-2015-0065/
---

# Microsoft Word OneTableDocumentStream 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LD8s-Lmzd4hBIipgKQMbwFFRP6dkjurAtOe36AnGWUQeDhXxREaL3I7vFEZPqmpqgvDogC8ur_Jymf9bP08OgIggdgNQosMFU_kAJRMZL93WrqbPu9AU68g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Word
- **收录日期**：2015-02-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Word是美国微软（Microsoft）公司Office套件中的一款文字处理软件。 由于Microsoft Word 2007 SP3在分析经特殊设计的Office文件时没有正确处理内存对象，导致Word中存在一个远程代码执行漏洞。此漏洞可能会允许攻击者执行任意代码，从而损坏系统内存。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2015-0065
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-012
- https://srcincite.io/blog/2016/12/13/word-up-microsoft-word-onetabledocumentstream-underflow.html
- https://www.cve.org/CVERecord?id=CVE-2015-0065
- https://advisories.checkpoint.com/defense/advisories/public/2015/cpai-2015-0128.html/
- https://strobes.co/vi/cve/CVE-2015-0065/
