---
title: WordPress plugin Power Ups for Elementor 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wGERHEWYGTZzBXsuUDsX-V7okq4PQyHLIfkiWM3tKxU2MpT4NsvWBL9_IWm3ioij2a25K4UNm4YWAwKgevhnqwsWGuyFS9sp0_kywRhPJw5YA-w
references:
- https://cve.imfht.com/detail/CVE-2024-13548
- https://nvd.nist.gov/vuln/detail/CVE-2024-13548
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/power-ups-for-elementor/power-ups-for-elementor-122-authenticated-contributor-stored-cross-site-scripting
- https://cve.imfht.com/intel/551880?lang=en
- https://hackhalt.com/threat/cve-2024-13548/
- https://access.redhat.com/security/cve/cve-2024-13548
- https://wpscan.com/plugin/power-ups-for-elementor/
- https://cert.kenet.or.ke/cve-2024-13548-elementor-power-ups-stored-cross-site-scripting
- https://solidwp.com/blog/wordpress-vulnerability-report-january-29-2025/
- https://www.liquidweb.com/blog/wordpress-vulnerability-report-january-29-2025/
---

# WordPress plugin Power Ups for Elementor 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wGERHEWYGTZzBXsuUDsX-V7okq4PQyHLIfkiWM3tKxU2MpT4NsvWBL9_IWm3ioij2a25K4UNm4YWAwKgevhnqwsWGuyFS9sp0_kywRhPJw5YA-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Power Ups for Elementor 1.2.2版本及之前版本存在跨站脚本漏洞，该漏洞源于magic-button函数包含一个存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2024-13548
- https://nvd.nist.gov/vuln/detail/CVE-2024-13548
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/power-ups-for-elementor/power-ups-for-elementor-122-authenticated-contributor-stored-cross-site-scripting
- https://cve.imfht.com/intel/551880?lang=en
- https://hackhalt.com/threat/cve-2024-13548/
- https://access.redhat.com/security/cve/cve-2024-13548
- https://wpscan.com/plugin/power-ups-for-elementor/
- https://cert.kenet.or.ke/cve-2024-13548-elementor-power-ups-stored-cross-site-scripting
- https://solidwp.com/blog/wordpress-vulnerability-report-january-29-2025/
- https://www.liquidweb.com/blog/wordpress-vulnerability-report-january-29-2025/
