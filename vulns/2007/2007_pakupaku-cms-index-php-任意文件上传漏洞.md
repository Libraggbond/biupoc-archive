---
title: Pakupaku CMS 'index.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Pakupaku CMS
published: '2007-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_d5FpfHYxmlvrEMTObzAG__9d6nlG-0KwmFRldUz1hQu0nO4yPzlSN7naSEzk_WaFvUDelBns4dR6fcSxSnpw-e7dxd90r0crg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2007-4640
- https://www.exploit-db.com/exploits/4341
- https://exchange.xforce.ibmcloud.com/vulnerabilities/36357
- https://cve.imfht.com/detail/CVE-2007-4640
- https://cve.yack.one/vendors/pakupaku
- https://vulmon.com/searchpage?q=Pakupaku%20Pakupaku%20Cms&scoretype=cvssv2
- https://www.cve.org/CVERecord?id=CVE-2007-4640
- https://cve.imfht.com/detail/CVE-2007-4640?lang=en
---

# Pakupaku CMS 'index.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_d5FpfHYxmlvrEMTObzAG__9d6nlG-0KwmFRldUz1hQu0nO4yPzlSN7naSEzk_WaFvUDelBns4dR6fcSxSnpw-e7dxd90r0crg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Pakupaku CMS
- **收录日期**：2007-09-01
- **PoC 状态**：Not yet public

## 描述

Pakupaku CMS 0.4版本及其早期版本的index.php中存在不限制文件上传漏洞。远程攻击者可以借助一个上传操作，上传并执行uploads/的任意PHP文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2007-4640
- https://www.exploit-db.com/exploits/4341
- https://exchange.xforce.ibmcloud.com/vulnerabilities/36357
- https://cve.imfht.com/detail/CVE-2007-4640
- https://cve.yack.one/vendors/pakupaku
- https://vulmon.com/searchpage?q=Pakupaku%20Pakupaku%20Cms&scoretype=cvssv2
- https://www.cve.org/CVERecord?id=CVE-2007-4640
- https://cve.imfht.com/detail/CVE-2007-4640?lang=en
