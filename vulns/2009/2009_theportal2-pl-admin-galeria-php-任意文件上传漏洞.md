---
title: Theportal2.Pl '/admin/galeria.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Theportal2
published: '2009-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Mt-mC5oP5lx9S9F2-tqlDq-v8S7z2dFnpkH5SChrOCikVIQMTaZzCrhBpL2VpXinhzEnr1-T_ZN0zmD990Yznmb-RTYeyNgW7vo4ZgKJjDE9f8XyzQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6918
- https://cve.imfht.com/detail/CVE-2008-6918
- https://www.exploit-db.com/exploits/7620
- https://cve.imfht.com/detail/CVE-2008-6918?lang=en
- https://devhub.checkmarx.com/cve-details/cve-2008-6918/
---

# Theportal2.Pl '/admin/galeria.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mt-mC5oP5lx9S9F2-tqlDq-v8S7z2dFnpkH5SChrOCikVIQMTaZzCrhBpL2VpXinhzEnr1-T_ZN0zmD990Yznmb-RTYeyNgW7vo4ZgKJjDE9f8XyzQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Theportal2
- **收录日期**：2009-08-11
- **PoC 状态**：Not yet public

## 描述

ThePortal2 2.2的admin/galeria.php中存在任意文件上传漏洞。远程攻击者可以通过上传一个具有可执行扩展名的文件，然后通过对galeria/的文件的一个直接请求来访问该文件，以执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6918
- https://cve.imfht.com/detail/CVE-2008-6918
- https://www.exploit-db.com/exploits/7620
- https://cve.imfht.com/detail/CVE-2008-6918?lang=en
- https://devhub.checkmarx.com/cve-details/cve-2008-6918/
