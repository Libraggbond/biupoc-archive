---
title: Yehe 'envoyer' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Yehe
published: '2009-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cXKiFzibyWc4cwfT03Zovx0rUtUcMGOPc-HNbxASL5LfVOXpkkuzCb-qiPfwDDWrGeGBlaX8sx1ho0adUncb_Jxn
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6568
- https://cve.imfht.com/detail/CVE-2008-6568
- https://strobes.co/vi/cve/CVE-2008-6568
- https://intel.enki-guard.com/?mode=vulnerabilities&q=CVE-2008-6568
- http://www.securityfocus.com/bid/28355
- https://exchange.xforce.ibmcloud.com/vulnerabilities/42279
---

# Yehe 'envoyer' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cXKiFzibyWc4cwfT03Zovx0rUtUcMGOPc-HNbxASL5LfVOXpkkuzCb-qiPfwDDWrGeGBlaX8sx1ho0adUncb_Jxn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Yehe
- **收录日期**：2009-04-01
- **PoC 状态**：Not yet public

## 描述

Yehe实际上是一个在线编辑器，允许在线编辑网站的源内容。通过浏览器你可以在任何地方编辑网站的内容。 Yehe 2.0版本存在未限制文件上传漏洞。远程攻击者可以通过先上传一个带有可执行性扩展名的文件，再借助一个对代理人特性中的文件的直接请求来访问它，从而实现任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6568
- https://cve.imfht.com/detail/CVE-2008-6568
- https://strobes.co/vi/cve/CVE-2008-6568
- https://intel.enki-guard.com/?mode=vulnerabilities&q=CVE-2008-6568
- http://www.securityfocus.com/bid/28355
- https://exchange.xforce.ibmcloud.com/vulnerabilities/42279
