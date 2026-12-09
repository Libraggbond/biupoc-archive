---
title: WordPress plugin WP ViewSTL 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RhKBfuk-s271evc5-gjRI-7Uh3rtDT9APUmKamREjLjS8IXDmm7wwmHRs9pjg-ydQVvouVxFi3VCCEMHgCdIVeVq8AyyDRMCWA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-22742
- https://patchstack.com/database/wordpress/plugin/wp-viewstl/vulnerability/wordpress-wp-viewstl-plugin-1-0-cross-site-scripting-xss-vulnerability
- https://cve.imfht.com/detail/CVE-2025-22742
- https://github.com/advisories/GHSA-72v7-2544-5j3g
- https://nvd.nist.gov/vuln/detail/CVE-2025-10135
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-viewstl/wp-viewstl-10-authenticated-contributor-stored-cross-site-scripting
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-viewstl
---

# WordPress plugin WP ViewSTL 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RhKBfuk-s271evc5-gjRI-7Uh3rtDT9APUmKamREjLjS8IXDmm7wwmHRs9pjg-ydQVvouVxFi3VCCEMHgCdIVeVq8AyyDRMCWA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP ViewSTL 1.0版本及之前版本存在跨站脚本漏洞，该漏洞源于在网页生成期间输入中和不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-22742
- https://patchstack.com/database/wordpress/plugin/wp-viewstl/vulnerability/wordpress-wp-viewstl-plugin-1-0-cross-site-scripting-xss-vulnerability
- https://cve.imfht.com/detail/CVE-2025-22742
- https://github.com/advisories/GHSA-72v7-2544-5j3g
- https://nvd.nist.gov/vuln/detail/CVE-2025-10135
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-viewstl/wp-viewstl-10-authenticated-contributor-stored-cross-site-scripting
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-viewstl
