---
title: WordPress plugin WP ALL Export Pro 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: wordpress
product: WordPress
published: '2025-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EY_iuADmHGbGUkO1EyljtGIvxm37Y7HLU7yGIV812iupGFPeTsu84Ye6p4PxBDVXIddUmLDB20vOvA1mJRiAAULp2rur0dbN4XPT-wDuTws
references:
- https://cve.imfht.com/detail/CVE-2024-7419
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-all-export-pro/wp-all-export-pro-191-unauthenticated-remote-code-execution-via-custom-export-fields
- https://github.com/advisories/GHSA-q366-9pf7-w4g2
- https://wpscan.com/plugin/wp-all-export-pro/
- https://www.wpallimport.com/wp-all-import-wp-all-export-important-security-updates/
- https://payatu.com/blog/wp-all-export-pro/
- https://wpscan.com/vulnerability/3266eb59-a8b2-4a5a-ab48-01a9af631b2c/
- https://nvd.nist.gov/vuln/detail/CVE-2024-7419
- https://cve.imfht.com/detail/CVE-2023-5886
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-all-export-pro/wp-all-export-pro-178-authenticated-remote-code-execution
---

# WordPress plugin WP ALL Export Pro 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EY_iuADmHGbGUkO1EyljtGIvxm37Y7HLU7yGIV812iupGFPeTsu84Ye6p4PxBDVXIddUmLDB20vOvA1mJRiAAULp2rur0dbN4XPT-wDuTws) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：WordPress
- **收录日期**：2025-02-09
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP ALL Export Pro 1.9.1版本及之前版本存在代码注入漏洞，该漏洞源于对用户输入验证和清理不当。攻击者利用该漏洞可以提升权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2024-7419
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-all-export-pro/wp-all-export-pro-191-unauthenticated-remote-code-execution-via-custom-export-fields
- https://github.com/advisories/GHSA-q366-9pf7-w4g2
- https://wpscan.com/plugin/wp-all-export-pro/
- https://www.wpallimport.com/wp-all-import-wp-all-export-important-security-updates/
- https://payatu.com/blog/wp-all-export-pro/
- https://wpscan.com/vulnerability/3266eb59-a8b2-4a5a-ab48-01a9af631b2c/
- https://nvd.nist.gov/vuln/detail/CVE-2024-7419
- https://cve.imfht.com/detail/CVE-2023-5886
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-all-export-pro/wp-all-export-pro-178-authenticated-remote-code-execution
