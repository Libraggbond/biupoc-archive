---
title: WordPress plugin GravatarLocalCache 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: GravatarLocalCache
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O6y9EDd_yHaXFb3v8d3nqQgpYihyl_gYElpOSM11EWtdH68S1flVivYunj2VENj_5BnYulNEKTvKsBFkvx3PTvKNIOiy79mmJMpV1QgnwcYAYGIBiyq1
references:
- https://cve.imfht.com/detail/CVE-2025-23901?lang=en
- https://avd.aliyun.com/detail?id=AVD-2025-23901
- https://cve.imfht.com/product/GravatarLocalCache
- https://nvd.nist.gov/vuln/detail/CVE-2025-23901
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/gravatarlocalcache/gravatarlocalcache-112-cross-site-request-forgery-to-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/gravatarlocalcache/vulnerability/wordpress-gravatarlocalcache-plugin-1-1-2-csrf-to-stored-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2025-23901/
- https://cve.imfht.com/ti_screenshot/2025-01-25/webpage-2025-01-25T19-57-08.899Z-e50515603e1840f7d746.pdf
---

# WordPress plugin GravatarLocalCache 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O6y9EDd_yHaXFb3v8d3nqQgpYihyl_gYElpOSM11EWtdH68S1flVivYunj2VENj_5BnYulNEKTvKsBFkvx3PTvKNIOiy79mmJMpV1QgnwcYAYGIBiyq1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：GravatarLocalCache
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin GravatarLocalCache 1.1.2版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-23901?lang=en
- https://avd.aliyun.com/detail?id=AVD-2025-23901
- https://cve.imfht.com/product/GravatarLocalCache
- https://nvd.nist.gov/vuln/detail/CVE-2025-23901
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/gravatarlocalcache/gravatarlocalcache-112-cross-site-request-forgery-to-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/gravatarlocalcache/vulnerability/wordpress-gravatarlocalcache-plugin-1-1-2-csrf-to-stored-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2025-23901/
- https://cve.imfht.com/ti_screenshot/2025-01-25/webpage-2025-01-25T19-57-08.899Z-e50515603e1840f7d746.pdf
