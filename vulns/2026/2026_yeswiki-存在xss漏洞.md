---
title: Yeswiki 存在XSS漏洞
cve: ''
severity: 中危
type: XSS
vendor: yeswiki
product: Yeswiki
published: '2026-06-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3qvrHv88975JZrQrHSeNHLffZhQPAaDwwytW3TV0RAuLh1RqlxMDXr6o40BPJJqD
references:
- https://github.com/advisories/GHSA-w59h-3x3q-3p6j
- https://nvd.nist.gov/vuln/detail/cve-2025-46346
- https://avd.aliyun.com/product?prod=yeswiki
- https://www.miggo.io/vulnerability-database/cve/CVE-2026-34598
- https://z0enix.medium.com/cve-2025-24017-unauthenticated-dom-based-xss-in-yeswiki-4-4-5-cbe478e45119
- https://pentest-tools.com/vulnerabilities-exploits/yeswiki-reflected-xss-via-file-upload_28562
- https://security.snyk.io/vuln/SNYK-PHP-YESWIKIYESWIKI-8651592
- https://www.hws.com/help/tech/1875.html
- https://github.com/advisories/GHSA-59x8-cvxh-3mm4
- https://github.com/YesWiki/yeswiki/security/advisories/GHSA-2f8p-qqx2-gwr2
- https://nvd.nist.gov/vuln/detail/cve-2025-46349
- https://app.opencve.io/cve/?vendor=yeswiki
---

# Yeswiki 存在XSS漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3qvrHv88975JZrQrHSeNHLffZhQPAaDwwytW3TV0RAuLh1RqlxMDXr6o40BPJJqD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Yeswiki
- **收录日期**：2026-06-02
- **PoC 状态**：Not yet public

## 描述

YesWiki是一个用PHP编写的wiki系统。系统存在XSS漏洞，攻击者可以利用漏洞获取用户敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-w59h-3x3q-3p6j
- https://nvd.nist.gov/vuln/detail/cve-2025-46346
- https://avd.aliyun.com/product?prod=yeswiki
- https://www.miggo.io/vulnerability-database/cve/CVE-2026-34598
- https://z0enix.medium.com/cve-2025-24017-unauthenticated-dom-based-xss-in-yeswiki-4-4-5-cbe478e45119
- https://pentest-tools.com/vulnerabilities-exploits/yeswiki-reflected-xss-via-file-upload_28562
- https://security.snyk.io/vuln/SNYK-PHP-YESWIKIYESWIKI-8651592
- https://www.hws.com/help/tech/1875.html
- https://github.com/advisories/GHSA-59x8-cvxh-3mm4
- https://github.com/YesWiki/yeswiki/security/advisories/GHSA-2f8p-qqx2-gwr2
- https://nvd.nist.gov/vuln/detail/cve-2025-46349
- https://app.opencve.io/cve/?vendor=yeswiki
