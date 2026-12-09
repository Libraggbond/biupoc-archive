---
title: WordPress plugin WP All Import Pro 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WP All Import Pro
published: '2025-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VF-6gqdjBe9ta8raAJ9dBT6GBtzWJUf5Md1LYQMP_cwEM1VD1cMaikaM0aDDWF-y_T1IvtBkhyPjoVvMB2X0EIfPHEj8h_AbPgoSGVDzHS1scWPwgzE
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-all-import-pro/wp-all-import-pro-497-cross-site-request-forgery-to-imported-content-deletion
- https://patchstack.com/database/wordpress/plugin/wp-all-import-pro/vulnerability/wordpress-wp-all-import-pro-4-9-8-cross-site-request-forgery-to-imported-content-deletion-vulnerability
- https://www.wpallimport.com/wp-all-import-wp-all-export-important-security-updates/
- https://nvd.nist.gov/vuln/detail/CVE-2024-9661
- https://cve.imfht.com/detail/CVE-2024-9661
- https://wpscan.com/plugin/wp-all-import-pro/
- https://www.nsfocus.net/vulndb/117692
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-all-import-pro
---

# WordPress plugin WP All Import Pro 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VF-6gqdjBe9ta8raAJ9dBT6GBtzWJUf5Md1LYQMP_cwEM1VD1cMaikaM0aDDWF-y_T1IvtBkhyPjoVvMB2X0EIfPHEj8h_AbPgoSGVDzHS1scWPwgzE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WP All Import Pro
- **收录日期**：2025-02-09
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP All Import Pro 4.9.7版本及之前版本存在跨站请求伪造漏洞，该漏洞源于delete_and_edit函数缺少随机数验证。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-all-import-pro/wp-all-import-pro-497-cross-site-request-forgery-to-imported-content-deletion
- https://patchstack.com/database/wordpress/plugin/wp-all-import-pro/vulnerability/wordpress-wp-all-import-pro-4-9-8-cross-site-request-forgery-to-imported-content-deletion-vulnerability
- https://www.wpallimport.com/wp-all-import-wp-all-export-important-security-updates/
- https://nvd.nist.gov/vuln/detail/CVE-2024-9661
- https://cve.imfht.com/detail/CVE-2024-9661
- https://wpscan.com/plugin/wp-all-import-pro/
- https://www.nsfocus.net/vulndb/117692
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-all-import-pro
