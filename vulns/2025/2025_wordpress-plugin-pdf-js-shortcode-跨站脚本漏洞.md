---
title: WordPress plugin PDF.js Shortcode 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SCPh7ieHhO5cgDXmeaFIEzGGNjQvRLjTiEUPOdfrFm9rEmTAUMMlC0kYWLnk_8QMpneby9mbdbEwh6LxihYGJf4_BPA3kZD1_4kbXtDd1A
references:
- https://patchstack.com/database/wordpress/plugin/pdfjs-shortcode/vulnerability/wordpress-pdf-js-shortcode-plugin-1-0-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-23943
- https://cve.imfht.com/detail/CVE-2025-23943
- https://wpscan.com/vulnerability/984a9685-48d9-4e67-9b88-af063325da42/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/pdfjs-shortcode/pdfjs-shortcode-10-authenticated-contributor-stored-cross-site-scripting
- https://github.com/advisories/GHSA-f6jp-xj87-7vqp
- https://euvd.enisa.europa.eu/vulnerability/CVE-2025-23943
- https://really-simple-ssl.com/vulnerability/0c8f7950-1b04-485b-8770-4c16edecea23/
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2025-23943
- https://solidwp.com/blog/wordpress-vulnerability-report-january-22-2025/
---

# WordPress plugin PDF.js Shortcode 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SCPh7ieHhO5cgDXmeaFIEzGGNjQvRLjTiEUPOdfrFm9rEmTAUMMlC0kYWLnk_8QMpneby9mbdbEwh6LxihYGJf4_BPA3kZD1_4kbXtDd1A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin PDF.js Shortcode 1.0版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/pdfjs-shortcode/vulnerability/wordpress-pdf-js-shortcode-plugin-1-0-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-23943
- https://cve.imfht.com/detail/CVE-2025-23943
- https://wpscan.com/vulnerability/984a9685-48d9-4e67-9b88-af063325da42/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/pdfjs-shortcode/pdfjs-shortcode-10-authenticated-contributor-stored-cross-site-scripting
- https://github.com/advisories/GHSA-f6jp-xj87-7vqp
- https://euvd.enisa.europa.eu/vulnerability/CVE-2025-23943
- https://really-simple-ssl.com/vulnerability/0c8f7950-1b04-485b-8770-4c16edecea23/
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2025-23943
- https://solidwp.com/blog/wordpress-vulnerability-report-january-22-2025/
