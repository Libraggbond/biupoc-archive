---
title: Full Revolution aspWebAlbum任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: aspWebAlbum
published: '2009-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TpD3Zdq3OJTDuj1cKy4xK31aIQOHUYoWz4gCf_YNjZ-Q26nlxcrKeBAN5d47_n4jTivcaOltteWk5p59ZqAnIbEJ3FMOHLFrHF78LGg-
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6978
- https://vulnerability.circl.lu/vuln/CVE-2008-6978
- https://cxsecurity.com/cveproduct/3925/aspwebalbum/
- https://www.cve.org/CVERecord?id=CVE-2008-6978
- https://www.cvedetails.com/version-list/2333/4092/1/Fullrevolution-Aspwebalbum.html
- https://nvd.nist.gov/vuln/detail/CVE-2008-6977
- https://seclists.org/bugtraq/2004/Sep/324
---

# Full Revolution aspWebAlbum任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TpD3Zdq3OJTDuj1cKy4xK31aIQOHUYoWz4gCf_YNjZ-Q26nlxcrKeBAN5d47_n4jTivcaOltteWk5p59ZqAnIbEJ3FMOHLFrHF78LGg-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：aspWebAlbum
- **收录日期**：2009-08-19
- **PoC 状态**：Not yet public

## 描述

Full Revolution aspWebAlbum 3.2版本存在任意文件上传漏洞。远程攻击者可以通过先上传一个带有可执行性扩展名的文件，然后再借助对pics/中的文件的一个直接请求访问它，从而实现任意代码执行。它与album.asp中的uploadmedia操作有关。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6978
- https://vulnerability.circl.lu/vuln/CVE-2008-6978
- https://cxsecurity.com/cveproduct/3925/aspwebalbum/
- https://www.cve.org/CVERecord?id=CVE-2008-6978
- https://www.cvedetails.com/version-list/2333/4092/1/Fullrevolution-Aspwebalbum.html
- https://nvd.nist.gov/vuln/detail/CVE-2008-6977
- https://seclists.org/bugtraq/2004/Sep/324
