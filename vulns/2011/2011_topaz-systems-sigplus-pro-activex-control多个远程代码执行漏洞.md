---
title: Topaz Systems SigPlus Pro ActiveX Control多个远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: SigPlus Pro
published: '2011-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CSZg1mfsViPIksq0yT_roTTPABzRyDs4EYsmmZZxmd5C1EDVFjh5x19MMGYteGUkKakxDVyUmBDTP03ZibHaNtPzdPefRrBzgii6bo5kw2EovyQaegaPHj-pzq4WuUNY5TM
references:
- https://nvd.nist.gov/vuln/detail/CVE-2011-0323
- https://nvd.nist.gov/vuln/detail/CVE-2011-0324
- https://amaghelp.zendesk.com/hc/en-us/articles/6658780402452-Multiple-Vulnerabilities-for-SigPlus-Pro-ActiveX-Control-4-29
- https://cve.imfht.com/detail/CVE-2011-0323
- https://www.tenable.com/plugins/nessus/51895
- https://nvd.nist.gov/vuln/detail/CVE-2010-2931
- https://exchange.xforce.ibmcloud.com/vulnerabilities/65114
- https://www.cvedetails.com/version/1513370/Topazsystems-Sigplus-Pro-Activex-Control--.html
- https://cve.imfht.com/detail/CVE-2011-0324
- https://exchange.xforce.ibmcloud.com/vulnerabilities/60839
---

# Topaz Systems SigPlus Pro ActiveX Control多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CSZg1mfsViPIksq0yT_roTTPABzRyDs4EYsmmZZxmd5C1EDVFjh5x19MMGYteGUkKakxDVyUmBDTP03ZibHaNtPzdPefRrBzgii6bo5kw2EovyQaegaPHj-pzq4WuUNY5TM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：SigPlus Pro
- **收录日期**：2011-02-08
- **PoC 状态**：Not yet public

## 描述

Topaz Systems SigPlus Pro ActiveX Control 3.95版本，也可能在4.29之前的其他版本中存在设计错误漏洞。远程攻击者可以通过调用暴露的不安全(1)SetLogFilePath和(2)SigMessage方法创建带有任意内容的任意文件，并借此执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2011-0323
- https://nvd.nist.gov/vuln/detail/CVE-2011-0324
- https://amaghelp.zendesk.com/hc/en-us/articles/6658780402452-Multiple-Vulnerabilities-for-SigPlus-Pro-ActiveX-Control-4-29
- https://cve.imfht.com/detail/CVE-2011-0323
- https://www.tenable.com/plugins/nessus/51895
- https://nvd.nist.gov/vuln/detail/CVE-2010-2931
- https://exchange.xforce.ibmcloud.com/vulnerabilities/65114
- https://www.cvedetails.com/version/1513370/Topazsystems-Sigplus-Pro-Activex-Control--.html
- https://cve.imfht.com/detail/CVE-2011-0324
- https://exchange.xforce.ibmcloud.com/vulnerabilities/60839
