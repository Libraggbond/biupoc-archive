---
title: WordPress plugin MachForm Shortcode 跨站请求伪造漏洞
cve: ''
severity: 高危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dRpgMmeQwqBgbShnpnKbmfczQoRKDLTyAkW0pWWA1oESFkBT9GRGRPfJnpA1PkfM-Ghz_BIplKdwQjr2xemOrYeCyt61d5CfEes4ZDxMlOks5YsmaOaX
references:
- https://cve.imfht.com/detail/CVE-2025-24636
- https://avd.aliyun.com/detail?id=AVD-2025-24636
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/machform-shortcode/machform-shortcode-141-cross-site-request-forgery-to-stored-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2025-24636
- https://patchstack.com/database/wordpress/plugin/machform-shortcode/vulnerability/wordpress-machform-shortcode-plugin-1-4-1-csrf-to-stored-xss-vulnerability
- https://www.cvedetails.com/cve/cve-2025-24636
- https://www.tenable.com/cve/CVE-2025-24636
- https://www.sentinelone.com/vulnerability-database/cve-2025-24636/
- https://www.cve.org/CVERecord?id=CVE-2025-24636
---

# WordPress plugin MachForm Shortcode 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dRpgMmeQwqBgbShnpnKbmfczQoRKDLTyAkW0pWWA1oESFkBT9GRGRPfJnpA1PkfM-Ghz_BIplKdwQjr2xemOrYeCyt61d5CfEes4ZDxMlOks5YsmaOaX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin MachForm Shortcode 1.4.1版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造 (CSRF) 漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-24636
- https://avd.aliyun.com/detail?id=AVD-2025-24636
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/machform-shortcode/machform-shortcode-141-cross-site-request-forgery-to-stored-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2025-24636
- https://patchstack.com/database/wordpress/plugin/machform-shortcode/vulnerability/wordpress-machform-shortcode-plugin-1-4-1-csrf-to-stored-xss-vulnerability
- https://www.cvedetails.com/cve/cve-2025-24636
- https://www.tenable.com/cve/CVE-2025-24636
- https://www.sentinelone.com/vulnerability-database/cve-2025-24636/
- https://www.cve.org/CVERecord?id=CVE-2025-24636
