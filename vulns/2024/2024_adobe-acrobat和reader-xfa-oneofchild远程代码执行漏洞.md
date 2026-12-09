---
title: Adobe Acrobat和Reader XFA oneOfChild远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: adobe
product: Reader
published: '2024-02-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KD6kj7EPni6TV0Jyosh_IdkTWxxCvoq3xJ7JcCzCjFPOE8YrOeQIMmSQrfxwuNMoqDeGKJE-IlA2IfD7FCEBfjrnFHBPFMz60IOofRKHXzwgjg7Ft4Er4g
references:
- https://labs.portcullis.co.uk/blog/cve-2013-0640-adobe-reader-xfa-oneofchild-un-initialized-memory-vulnerability-part-1/
- https://nvd.nist.gov/vuln/detail/cve-2013-0640
- https://www.adobe.com/support/security/advisories/apsa13-02.html
- https://helpx.adobe.com/security/products/acrobat/apsb19-41.html
- https://www.zerodayinitiative.com/advisories/ZDI-18-745/
---

# Adobe Acrobat和Reader XFA oneOfChild远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KD6kj7EPni6TV0Jyosh_IdkTWxxCvoq3xJ7JcCzCjFPOE8YrOeQIMmSQrfxwuNMoqDeGKJE-IlA2IfD7FCEBfjrnFHBPFMz60IOofRKHXzwgjg7Ft4Er4g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Reader
- **收录日期**：2024-02-29
- **PoC 状态**：Not yet public

## 描述

Adobe Acrobat和Reader中存在远程代码执行漏洞。该漏洞是在处理PDF文件中包含的XFA元素的oneOfChild属性时发生错误引起的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://labs.portcullis.co.uk/blog/cve-2013-0640-adobe-reader-xfa-oneofchild-un-initialized-memory-vulnerability-part-1/
- https://nvd.nist.gov/vuln/detail/cve-2013-0640
- https://www.adobe.com/support/security/advisories/apsa13-02.html
- https://helpx.adobe.com/security/products/acrobat/apsb19-41.html
- https://www.zerodayinitiative.com/advisories/ZDI-18-745/
