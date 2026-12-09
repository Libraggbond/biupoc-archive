---
title: WordPress plugin Herd Effects 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oUCef0YoYZfyY0psVw9xpdnK_8nX8JPbZky66ltSiYJnBs_x3byHoyi411l6sakNYAga38kBERsQnvOyKvlNcyvIfYEUm8uegzRAc4hQBQsA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-3478
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mwp-herd-effect/herd-effects-621-cross-site-request-forgery-to-settings-update
- https://wpscan.com/vulnerability/09f1a696-86ee-47cc-99de-57cfd2a3219d/
- https://patchstack.com/database/wordpress/plugin/mwp-herd-effect/vulnerability/wordpress-herd-effects-plugin-6-2-1-cross-site-request-forgery-csrf-to-settings-change-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-24716
- https://www.nsfocus.net/vulndb/86054
- https://cve.imfht.com/detail/CVE-2023-4318
- https://wpscan.com/plugin/mwp-herd-effect/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mwp-herd-effect
- https://patchstack.com/database/wordpress/plugin/mwp-herd-effect/vulnerability/wordpress-herd-effects-plugin-5-2-4-effect-deletion-via-csrf-vulnerability
---

# WordPress plugin Herd Effects 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oUCef0YoYZfyY0psVw9xpdnK_8nX8JPbZky66ltSiYJnBs_x3byHoyi411l6sakNYAga38kBERsQnvOyKvlNcyvIfYEUm8uegzRAc4hQBQsA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Herd Effects 6.2.1版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造 (CSRF) 漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-3478
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mwp-herd-effect/herd-effects-621-cross-site-request-forgery-to-settings-update
- https://wpscan.com/vulnerability/09f1a696-86ee-47cc-99de-57cfd2a3219d/
- https://patchstack.com/database/wordpress/plugin/mwp-herd-effect/vulnerability/wordpress-herd-effects-plugin-6-2-1-cross-site-request-forgery-csrf-to-settings-change-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-24716
- https://www.nsfocus.net/vulndb/86054
- https://cve.imfht.com/detail/CVE-2023-4318
- https://wpscan.com/plugin/mwp-herd-effect/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mwp-herd-effect
- https://patchstack.com/database/wordpress/plugin/mwp-herd-effect/vulnerability/wordpress-herd-effects-plugin-5-2-4-effect-deletion-via-csrf-vulnerability
