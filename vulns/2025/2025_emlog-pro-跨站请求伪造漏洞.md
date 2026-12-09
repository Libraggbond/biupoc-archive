---
title: Emlog Pro 跨站请求伪造漏洞
cve: ''
severity: 高危
type: CSRF
vendor: emlog
product: Emlog Pro
published: '2025-10-14 01:03:23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oEw3-qz7AAwABRhgAZdjsq8j1KC_dt65DVfpl9rjdGgXjYTl6FHdQhr-Yth1-4aPs7nBBpnw0PyGs84Mdw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-61930
- https://github.com/emlog/emlog/security/advisories/GHSA-m2qw-9wjx-qxm2
- https://access.redhat.com/security/cve/cve-2025-61930
- https://www.sentinelone.com/vulnerability-database/cve-2025-61930/
- https://app.opencve.io/cve/CVE-2025-61930
- https://cve.imfht.com/detail/CVE-2025-61930?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2026-31954
- https://osv.dev/vulnerability/CVE-2026-31954
- https://www.cvedetails.com/cve/CVE-2026-21430/
- https://emlog.vip/thread-6-1-1.html
- https://blog.csdn.net/weixin_28932617/article/details/116433134
- https://avd.aliyun.com/detail?id=AVD-2020-21321
---

# Emlog Pro 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oEw3-qz7AAwABRhgAZdjsq8j1KC_dt65DVfpl9rjdGgXjYTl6FHdQhr-Yth1-4aPs7nBBpnw0PyGs84Mdw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：CSRF
- **影响产品**：Emlog Pro
- **收录日期**：2025-10-14 01:03:23
- **PoC 状态**：Not yet public

## 描述

Emlog Pro是Emlog开源的一个博客系统。 Emlog Pro 2.5.19版本和更早版本存在跨站请求伪造漏洞，该漏洞源于密码更改端点存在跨站请求伪造，可能导致特权用户账户接管。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-61930
- https://github.com/emlog/emlog/security/advisories/GHSA-m2qw-9wjx-qxm2
- https://access.redhat.com/security/cve/cve-2025-61930
- https://www.sentinelone.com/vulnerability-database/cve-2025-61930/
- https://app.opencve.io/cve/CVE-2025-61930
- https://cve.imfht.com/detail/CVE-2025-61930?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2026-31954
- https://osv.dev/vulnerability/CVE-2026-31954
- https://www.cvedetails.com/cve/CVE-2026-21430/
- https://emlog.vip/thread-6-1-1.html
- https://blog.csdn.net/weixin_28932617/article/details/116433134
- https://avd.aliyun.com/detail?id=AVD-2020-21321
