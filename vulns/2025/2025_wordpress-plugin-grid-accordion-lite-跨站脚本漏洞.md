---
title: WordPress plugin Grid Accordion Lite 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_Z0kXeQETqCd7JloVh6KgX4aZuVgvQfp7_GIuXJBmWTRq3JT6rlo1-3tH-icgIccWURu12qp_yKiZ57D_IygNZIyi66w-DwxHxvveZtGcYY
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-11874
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/grid-accordion-lite/grid-accordion-lite-151-authenticated-contributor-stored-cross-site-scripting
- https://github.com/advisories/GHSA-m9cf-rg66-wjf3
- https://darkeye.org/vuln/cve/CVE-2024-11874
- https://hackhalt.com/threat/cve-2024-11874/
- https://really-simple-ssl.com/vulnerability/8a379012-b23d-41ba-be3d-e5ef4b3e197c/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/grid-accordion-lite
- https://solidwp.com/blog/wordpress-vulnerability-report-january-15-2025/
---

# WordPress plugin Grid Accordion Lite 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_Z0kXeQETqCd7JloVh6KgX4aZuVgvQfp7_GIuXJBmWTRq3JT6rlo1-3tH-icgIccWURu12qp_yKiZ57D_IygNZIyi66w-DwxHxvveZtGcYY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-13
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Grid Accordion Lite 1.5.1版本及之前版本存在跨站脚本漏洞，该漏洞源于grid_accordion函数对用户提供的属性的输入清理和输出转义不足，导致存储型跨站脚本问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-11874
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/grid-accordion-lite/grid-accordion-lite-151-authenticated-contributor-stored-cross-site-scripting
- https://github.com/advisories/GHSA-m9cf-rg66-wjf3
- https://darkeye.org/vuln/cve/CVE-2024-11874
- https://hackhalt.com/threat/cve-2024-11874/
- https://really-simple-ssl.com/vulnerability/8a379012-b23d-41ba-be3d-e5ef4b3e197c/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/grid-accordion-lite
- https://solidwp.com/blog/wordpress-vulnerability-report-january-15-2025/
