---
title: WordPress plugin Divi Carousel Maker 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Qv1vu8pKe2qZ9v7vpCa4zgdor0TOtFXJ8bFPtK8weFQ0Lf8QPNyOf3yY3Nwbg9CfMXdesOEu0XoaNG5tuZgK_6dmJmRqdzlUwmmWEUAjXtEVwQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-0350
- https://cve.imfht.com/detail/CVE-2025-0350
- https://www.knowsafe.com/ti/info/0/993136
- https://github.com/advisories/GHSA-6vjp-j762-h2vc
- https://patchstack.com/database/wordpress/plugin/wow-carousel-for-divi-lite/vulnerability/wordpress-divi-carousel-lite-plugin-2-0-4-authenticated-contributor-stored-cross-site-scripting-via-image-carousel-and-logo-carousel-widgets-vulnerability
- https://avd.aliyun.com/detail?id=AVD-2025-0350
- https://www.nsfocus.net/vulndb/114681
- https://www.rapid7.com/db/vulnerabilities/wow-carousel-for-divi-lite-plugin-cve-2025-0350/
- https://hackhalt.com/threat/cve-2025-0350/
---

# WordPress plugin Divi Carousel Maker 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qv1vu8pKe2qZ9v7vpCa4zgdor0TOtFXJ8bFPtK8weFQ0Lf8QPNyOf3yY3Nwbg9CfMXdesOEu0XoaNG5tuZgK_6dmJmRqdzlUwmmWEUAjXtEVwQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Divi Carousel Maker 2.0.4版本及之前版本存在跨站脚本漏洞，该漏洞源于Image Carousel和Logo Carousel功能包含存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-0350
- https://cve.imfht.com/detail/CVE-2025-0350
- https://www.knowsafe.com/ti/info/0/993136
- https://github.com/advisories/GHSA-6vjp-j762-h2vc
- https://patchstack.com/database/wordpress/plugin/wow-carousel-for-divi-lite/vulnerability/wordpress-divi-carousel-lite-plugin-2-0-4-authenticated-contributor-stored-cross-site-scripting-via-image-carousel-and-logo-carousel-widgets-vulnerability
- https://avd.aliyun.com/detail?id=AVD-2025-0350
- https://www.nsfocus.net/vulndb/114681
- https://www.rapid7.com/db/vulnerabilities/wow-carousel-for-divi-lite-plugin-cve-2025-0350/
- https://hackhalt.com/threat/cve-2025-0350/
