---
title: WordPress plugin Advanced Reorder Image Text Slider 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: Advanced Reorder Image Text Slider
published: '2025-05-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nzggvl0rZOGnAmHt7rsBPpsYZMKftLg6B7nVQ-NTPDPsM1BfXH2wXdGXVfAh-yy3NDMkRwOYfExlaB9-cUBqxTMsfCIWJRfK-XBe0l7AwZqRL_QvqRCIUw80vpV6yJTh-5_2
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-4188
- https://github.com/advisories/GHSA-vjvx-x85f-gxjv
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/advanced-reorder-image-text-slider
- https://patchstack.com/database/wordpress/plugin/advanced-reorder-image-text-slider/vulnerability/wordpress-advanced-reorder-image-text-slider-plugin-1-0-cross-site-request-forgery-to-stored-cross-site-scripting-vulnerability
- https://cve.imfht.com/detail/CVE-2025-4188
- https://www.nsfocus.net/vulndb/124284
- https://wpscan.com/plugin/advanced-reorder-image-text-slider/
- https://devhub.checkmarx.com/cve-details/cve-2025-4188/
- https://access.redhat.com/security/cve/cve-2025-4188
---

# WordPress plugin Advanced Reorder Image Text Slider 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nzggvl0rZOGnAmHt7rsBPpsYZMKftLg6B7nVQ-NTPDPsM1BfXH2wXdGXVfAh-yy3NDMkRwOYfExlaB9-cUBqxTMsfCIWJRfK-XBe0l7AwZqRL_QvqRCIUw80vpV6yJTh-5_2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：Advanced Reorder Image Text Slider
- **收录日期**：2025-05-05
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Advanced Reorder Image Text Slider 1.0及之前版本存在跨站请求伪造漏洞，该漏洞源于缺少随机数验证，可能导致跨站请求伪造攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-4188
- https://github.com/advisories/GHSA-vjvx-x85f-gxjv
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/advanced-reorder-image-text-slider
- https://patchstack.com/database/wordpress/plugin/advanced-reorder-image-text-slider/vulnerability/wordpress-advanced-reorder-image-text-slider-plugin-1-0-cross-site-request-forgery-to-stored-cross-site-scripting-vulnerability
- https://cve.imfht.com/detail/CVE-2025-4188
- https://www.nsfocus.net/vulndb/124284
- https://wpscan.com/plugin/advanced-reorder-image-text-slider/
- https://devhub.checkmarx.com/cve-details/cve-2025-4188/
- https://access.redhat.com/security/cve/cve-2025-4188
