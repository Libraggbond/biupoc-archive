---
title: WordPress plugin WP Datepicker 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fR_R0425aO_BzB3EIqiAEzlnXCXlthfXagRpiVjPH9oZ_lSuzvbf-Hs-pTA9kK9jokITNpSvGmQUPWUja1skz6g1y-4V149Qco2wxg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-44042
- https://wpscan.com/vulnerability/59fb95bd-d7b9-4c08-b826-ca5fe70897b3/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-datepicker/wp-datepicker-214-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/wp-datepicker/vulnerability/wordpress-wp-datepicker-plugin-2-1-4-reflected-cross-site-scripting-vulnerability
- https://avd.aliyun.com/detail?id=AVD-2024-3895
- https://wpscan.com/vulnerability/42ffff1a-3c46-4f04-8da6-bed509727001/
- https://nvd.nist.gov/vuln/detail/CVE-2024-12468
- https://www.nsfocus.net/vulndb/114154
- https://patchstack.com/database/wordpress/plugin/wp-datepicker/vulnerability/wordpress-wp-datepicker-plugin-2-1-1-cross-site-scripting-xss-vulnerability
- https://github.com/advisories/GHSA-c8mf-72f6-38g5
---

# WordPress plugin WP Datepicker 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fR_R0425aO_BzB3EIqiAEzlnXCXlthfXagRpiVjPH9oZ_lSuzvbf-Hs-pTA9kK9jokITNpSvGmQUPWUja1skz6g1y-4V149Qco2wxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP Datepicker 2.1.4版本及之前版本存在跨站脚本漏洞，该漏洞源于wpdp_get_selected_datepicker参数包含一个反射型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-44042
- https://wpscan.com/vulnerability/59fb95bd-d7b9-4c08-b826-ca5fe70897b3/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-datepicker/wp-datepicker-214-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/wp-datepicker/vulnerability/wordpress-wp-datepicker-plugin-2-1-4-reflected-cross-site-scripting-vulnerability
- https://avd.aliyun.com/detail?id=AVD-2024-3895
- https://wpscan.com/vulnerability/42ffff1a-3c46-4f04-8da6-bed509727001/
- https://nvd.nist.gov/vuln/detail/CVE-2024-12468
- https://www.nsfocus.net/vulndb/114154
- https://patchstack.com/database/wordpress/plugin/wp-datepicker/vulnerability/wordpress-wp-datepicker-plugin-2-1-1-cross-site-scripting-xss-vulnerability
- https://github.com/advisories/GHSA-c8mf-72f6-38g5
