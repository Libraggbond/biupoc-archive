---
title: Silverstripe Framework 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Silverstripe Framework
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FwNFAuY8ClLfiwF0-COAGOH-wDQIqRFJsZQUIS_3XAo8PEm6Mas6LtHMmCHYSXT5gmFBi3YbniPJSKylrfu_S1amIS8
references:
- https://avd.aliyun.com/detail?id=AVD-2024-32981
- https://cve.imfht.com/detail/CVE-2024-53277
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-02294
- https://avd.aliyun.com/detail?id=AVD-2024-53277
- https://github.com/silverstripe/silverstripe-framework/security/advisories/GHSA-rhx4-hvx9-j387
- https://security.snyk.io/vuln/SNYK-PHP-SILVERSTRIPEFRAMEWORK-8625694
- https://www.silverstripe.org/blog/silverstripe-cms-security-patches-january-2025
- https://www.silverstripe.org/download/security-releases/ss-2024-002
- https://github.com/advisories/GHSA-rhx4-hvx9-j387
- https://advisories.gitlab.com/composer/silverstripe/framework/CVE-2025-30148/
- https://avd.aliyun.com/detail?id=AVD-2025-30148
- https://cve.imfht.com/detail/CVE-2022-25238
- https://www.bastionsecurity.co.nz/advisories/silverstripe-cve-2024-53277
- https://www.silverstripe.org/download/security-releases
---

# Silverstripe Framework 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FwNFAuY8ClLfiwF0-COAGOH-wDQIqRFJsZQUIS_3XAo8PEm6Mas6LtHMmCHYSXT5gmFBi3YbniPJSKylrfu_S1amIS8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Silverstripe Framework
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

Silverstripe Framework是Silverstripe开源的一个 CMS 网站框架。 Silverstripe Framework存在跨站脚本漏洞，该漏洞源于内容在包含在表单消息中之前没有得到正确的净化。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-32981
- https://cve.imfht.com/detail/CVE-2024-53277
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-02294
- https://avd.aliyun.com/detail?id=AVD-2024-53277
- https://github.com/silverstripe/silverstripe-framework/security/advisories/GHSA-rhx4-hvx9-j387
- https://security.snyk.io/vuln/SNYK-PHP-SILVERSTRIPEFRAMEWORK-8625694
- https://www.silverstripe.org/blog/silverstripe-cms-security-patches-january-2025
- https://www.silverstripe.org/download/security-releases/ss-2024-002
- https://github.com/advisories/GHSA-rhx4-hvx9-j387
- https://advisories.gitlab.com/composer/silverstripe/framework/CVE-2025-30148/
- https://avd.aliyun.com/detail?id=AVD-2025-30148
- https://cve.imfht.com/detail/CVE-2022-25238
- https://www.bastionsecurity.co.nz/advisories/silverstripe-cve-2024-53277
- https://www.silverstripe.org/download/security-releases
