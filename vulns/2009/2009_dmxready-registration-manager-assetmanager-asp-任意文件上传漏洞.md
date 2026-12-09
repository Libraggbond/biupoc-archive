---
title: DMXReady Registration Manager 'assetmanager.asp'任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: DMXReady Registration Manager
published: '2009-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/n8tcDPcdNt_noADmL9iRNDwHK4ztwfP9jOenbxyLlrV2wZ44J0o3JKohQ_drgZVfG8TipE4K2KcKdVxz2Z_-7NlFAyGP0OltxRcPF3ydFSaSn1VylEfMIbs5bn9xbg
references:
- https://www.exploit-db.com/exploits/8749
- https://nvd.nist.gov/vuln/detail/CVE-2009-2238
- https://www.threatquarters.com/cves/CVE-2009-2238
- https://cve.imfht.com/detail/CVE-2009-2238?lang=en
- https://www.exploit-db.com/exploits/12693
---

# DMXReady Registration Manager 'assetmanager.asp'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n8tcDPcdNt_noADmL9iRNDwHK4ztwfP9jOenbxyLlrV2wZ44J0o3JKohQ_drgZVfG8TipE4K2KcKdVxz2Z_-7NlFAyGP0OltxRcPF3ydFSaSn1VylEfMIbs5bn9xbg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：DMXReady Registration Manager
- **收录日期**：2009-06-28
- **PoC 状态**：Not yet public

## 描述

DMXReady Registration Manager 1.1版本的includes/shared_scripts/wysiwyg_editor/assetmanager/assetmanager.asp中存在无限制文件上传漏洞。远程攻击者通过上传一个具有可执行扩展名的文件并通过向assets/webblogmanager的文件提交一个直接的请求来对其进行访问，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/8749
- https://nvd.nist.gov/vuln/detail/CVE-2009-2238
- https://www.threatquarters.com/cves/CVE-2009-2238
- https://cve.imfht.com/detail/CVE-2009-2238?lang=en
- https://www.exploit-db.com/exploits/12693
