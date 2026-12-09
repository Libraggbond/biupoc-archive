---
title: ScriptsFeed Recipes Listing Portal 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: ScriptsFeed Recipes Listing Portal
published: '2009-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z3HOYry_OsBsn5-OvzpyTzDY9XntxjXPaId_tq-m1Nvpj-cU0z0Vg9ganZBo7ue6P5npWvaSrATktnuAtGbzAuljqTUnYq9h9mVtFPtcszik5aKOFnc
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6943
- https://www.exploit-db.com/exploits/7112
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46607
- https://cve.imfht.com/detail/CVE-2008-6943?lang=en
- https://www.threatquarters.com/cves/CVE-2008-6943
---

# ScriptsFeed Recipes Listing Portal 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z3HOYry_OsBsn5-OvzpyTzDY9XntxjXPaId_tq-m1Nvpj-cU0z0Vg9ganZBo7ue6P5npWvaSrATktnuAtGbzAuljqTUnYq9h9mVtFPtcszik5aKOFnc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：ScriptsFeed Recipes Listing Portal
- **收录日期**：2009-08-12
- **PoC 状态**：Not yet public

## 描述

ScriptsFeed Recipes Listing Portal的任意文件上传漏洞。远程认证用户通过上传一个具有例如recipe photo那样的可执行扩展名的一个文件并向pictures/的文件提交一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6943
- https://www.exploit-db.com/exploits/7112
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46607
- https://cve.imfht.com/detail/CVE-2008-6943?lang=en
- https://www.threatquarters.com/cves/CVE-2008-6943
