---
title: TYPO3 Backend File Upload/FAL扩展任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: mmc
product: TYPO3
published: '2014-05-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-oeVRGPkl68dZbFfiotf4grq-MSV8_vtA9kMXJa7g1e9LL85USf9fnZxTszUvPB6TLSWi5qXGFPFN4k5Iw8F7YyJenGnF5J2g8gUUL-F9_V1GVdOjyU
references:
- https://typo3.org/security/advisory/typo3-core-sa-2025-014
- https://github.com/advisories/GHSA-9hq9-cr36-4wpj
- https://vulert.com/vuln-db/CVE-2025-47939
- https://cve.imfht.com/intel/401468?lang=en
- https://typo3.org/security/advisory/typo3-core-sa-2021-002
- https://www.acunetix.com/vulnerabilities/web/typo3-unrestricted-upload-of-file-with-dangerous-type-vulnerability-cve-2021-21357/
- https://nvd.nist.gov/vuln/detail/CVE-2025-47939
---

# TYPO3 Backend File Upload/FAL扩展任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-oeVRGPkl68dZbFfiotf4grq-MSV8_vtA9kMXJa7g1e9LL85USf9fnZxTszUvPB6TLSWi5qXGFPFN4k5Iw8F7YyJenGnF5J2g8gUUL-F9_V1GVdOjyU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：TYPO3
- **收录日期**：2014-05-20
- **PoC 状态**：Not yet public

## 描述

TYPO3是瑞士TYPO3协会维护的一套免费开源的内容管理系统(框架)(CMS/CMF)。 TYPO3 6.0.8之前的6.0.x版本和6.1.3之前的6.1.x版本中的文件上传组件和File Abstraction Layer (FAL)中存在安全漏洞，该漏洞源于程序没有正确检查文件扩展名。远程攻击者可通过上传PHP文件利用该漏洞执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://typo3.org/security/advisory/typo3-core-sa-2025-014
- https://github.com/advisories/GHSA-9hq9-cr36-4wpj
- https://vulert.com/vuln-db/CVE-2025-47939
- https://cve.imfht.com/intel/401468?lang=en
- https://typo3.org/security/advisory/typo3-core-sa-2021-002
- https://www.acunetix.com/vulnerabilities/web/typo3-unrestricted-upload-of-file-with-dangerous-type-vulnerability-cve-2021-21357/
- https://nvd.nist.gov/vuln/detail/CVE-2025-47939
