---
title: WordPress plugin Contest Gallery SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: wordpress
product: WordPress
published: '2024-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5Jw1YSOywegaykTijRrhjqXLt6gjPaVZM1QrXXhdWN3bCUn2TROtEo0gOwfDTEihs9xdL4_P_UqZ7IAy8QR9VUJArxpMkRZxmg
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/contest-gallery/contest-gallery-2816-unauthenticated-sql-injection
- https://patchstack.com/database/wordpress/plugin/contest-gallery/vulnerability/wordpress-contest-gallery-plugin-28-1-6-sql-injection-vulnerability
- https://github.com/advisories/GHSA-7v7x-p7vg-p2vc
- https://vulners.com/cve/CVE-2026-8912
- https://nvd.nist.gov/vuln/detail/CVE-2026-8912
- https://avd.aliyun.com/detail?id=AVD-2026-8912
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=5348
- https://vulners.com/patchstack/PATCHSTACK:09424B98F973AB8742A8C15B107F379B
- https://cve.imfht.com/detail/CVE-2022-36394
- https://cve.imfht.com/detail/CVE-2025-22693
---

# WordPress plugin Contest Gallery SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5Jw1YSOywegaykTijRrhjqXLt6gjPaVZM1QrXXhdWN3bCUn2TROtEo0gOwfDTEihs9xdL4_P_UqZ7IAy8QR9VUJArxpMkRZxmg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：WordPress
- **收录日期**：2024-11-07
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Contest Gallery 24.0.3版本及之前版本存在SQL注入漏洞，该漏洞源于通过$collectedIds参数可以进行基于时间的SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/contest-gallery/contest-gallery-2816-unauthenticated-sql-injection
- https://patchstack.com/database/wordpress/plugin/contest-gallery/vulnerability/wordpress-contest-gallery-plugin-28-1-6-sql-injection-vulnerability
- https://github.com/advisories/GHSA-7v7x-p7vg-p2vc
- https://vulners.com/cve/CVE-2026-8912
- https://nvd.nist.gov/vuln/detail/CVE-2026-8912
- https://avd.aliyun.com/detail?id=AVD-2026-8912
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=5348
- https://vulners.com/patchstack/PATCHSTACK:09424B98F973AB8742A8C15B107F379B
- https://cve.imfht.com/detail/CVE-2022-36394
- https://cve.imfht.com/detail/CVE-2025-22693
