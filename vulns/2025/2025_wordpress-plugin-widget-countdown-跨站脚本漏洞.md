---
title: WordPress plugin Widget Countdown 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gq2o_P7QRg_h7NE_wBn5-EAB7yO90znNVZChdxsqgfO6hKfR8HD0VTZ9ldkKO75NVh8dMPq9C1J5wBYoCnCrswhz7cy9lPYGzaCEUAoARw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-47443
- https://patchstack.com/database/wordpress/plugin/widget-countdown/vulnerability/wordpress-widget-countdown-2-7-4-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-14555
- https://wpscan.com/vulnerability/311c2e73-ec1b-463a-b044-26fef2d3e1b1/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/widget-countdown/countdown-timer-widget-countdown-277-authenticated-contributor-stored-cross-site-scripting-via-shortcode
- https://cve.imfht.com/detail/CVE-2025-24719
- https://atomicedge.io/cve-proof/cve-2025-14555-widget-countdown-version-2-7-7-medium-vulnerability-proof-of-concept/
- https://freshysites.com/security-bulletins/wordpress-security-bulletin-countdown-timer-6-widget-countdown-plugin-vulnerability-cve-2025-14555/
---

# WordPress plugin Widget Countdown 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gq2o_P7QRg_h7NE_wBn5-EAB7yO90znNVZChdxsqgfO6hKfR8HD0VTZ9ldkKO75NVh8dMPq9C1J5wBYoCnCrswhz7cy9lPYGzaCEUAoARw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Widget Countdown 2.7.1版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-47443
- https://patchstack.com/database/wordpress/plugin/widget-countdown/vulnerability/wordpress-widget-countdown-2-7-4-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-14555
- https://wpscan.com/vulnerability/311c2e73-ec1b-463a-b044-26fef2d3e1b1/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/widget-countdown/countdown-timer-widget-countdown-277-authenticated-contributor-stored-cross-site-scripting-via-shortcode
- https://cve.imfht.com/detail/CVE-2025-24719
- https://atomicedge.io/cve-proof/cve-2025-14555-widget-countdown-version-2-7-7-medium-vulnerability-proof-of-concept/
- https://freshysites.com/security-bulletins/wordpress-security-bulletin-countdown-timer-6-widget-countdown-plugin-vulnerability-cve-2025-14555/
