---
title: Zeeways ZEEPROPERTY 'viewprofile.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Zeeways ZEEPROPERTY
published: '2009-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TZqn4WOWrtDQGss1HPE0z19ZXvOqFoJFIV7S1J9XJkQy-yrXwAzPJ9Rc1_9Py2jRykW6Z9Y_p5L4bySJJMFGZ7p1hNIpcdf0IWEOcYt_SjZKKsGTELpsng
references:
- https://www.exploit-db.com/exploits/7058
- https://nvd.nist.gov/vuln/detail/CVE-2008-6914
- https://cve.imfht.com/detail/CVE-2008-6914
- https://cxsecurity.com/cveproduct/8422/14017/zeeproperty/
- https://cve.ics-csirt.io/cve/CVE-2008-6914
- https://intel.enki-guard.com/?mode=vulnerabilities&q=CVE-2008-6914
---

# Zeeways ZEEPROPERTY 'viewprofile.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TZqn4WOWrtDQGss1HPE0z19ZXvOqFoJFIV7S1J9XJkQy-yrXwAzPJ9Rc1_9Py2jRykW6Z9Y_p5L4bySJJMFGZ7p1hNIpcdf0IWEOcYt_SjZKKsGTELpsng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Zeeways ZEEPROPERTY
- **收录日期**：2009-08-08
- **PoC 状态**：Not yet public

## 描述

Zeeways ZEEPROPERTY 1.0的viewprofile.php中的任意文件上传漏洞。远程攻击者通过上传一个具有可执行的扩展名的文件(例如，一个剖面图编辑操作中的图片文件)，然后再通过一个直接的对companylogo/的文件的直接请求来访问相关文件，以执行任意代码 。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/7058
- https://nvd.nist.gov/vuln/detail/CVE-2008-6914
- https://cve.imfht.com/detail/CVE-2008-6914
- https://cxsecurity.com/cveproduct/8422/14017/zeeproperty/
- https://cve.ics-csirt.io/cve/CVE-2008-6914
- https://intel.enki-guard.com/?mode=vulnerabilities&q=CVE-2008-6914
