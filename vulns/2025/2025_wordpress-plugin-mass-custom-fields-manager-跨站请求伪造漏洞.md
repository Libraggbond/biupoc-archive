---
title: WordPress plugin Mass Custom Fields Manager 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0ovnbp_22ku6rQnEW3LBjngjRAZtCqvANtThYa1RPfMbbzgUvSvthxNT3q5PKvSJAt-Ie-QHEXAdguVNp7JcXSyYOOv1M9F8d9TJl2tepxqyACPtEffOw2FD8U8
references:
- https://cve.imfht.com/detail/CVE-2025-23430
- https://www.nsfocus.net/vulndb/128613
- https://cve.imfht.com/product/Mass%20Custom%20Fields%20Manager
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mass-custom-fields-manager/mass-custom-fields-manager-15-cross-site-request-forgery-to-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/mass-custom-fields-manager/vulnerability/wordpress-mass-custom-fields-manager-plugin-1-5-csrf-to-cross-site-scripting-xss-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2025-23430
- https://avd.aquasec.com/nvd/2025/cve-2025-23430/
- https://wpscan.com/vulnerability/98878bba-fd0d-41dc-a10e-4d7279b0a678/
- https://cve.imfht.com/detail/CVE-2025-23430?lang=en
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mass-custom-fields-manager
---

# WordPress plugin Mass Custom Fields Manager 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0ovnbp_22ku6rQnEW3LBjngjRAZtCqvANtThYa1RPfMbbzgUvSvthxNT3q5PKvSJAt-Ie-QHEXAdguVNp7JcXSyYOOv1M9F8d9TJl2tepxqyACPtEffOw2FD8U8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Mass Custom Fields Manager 1.5版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-23430
- https://www.nsfocus.net/vulndb/128613
- https://cve.imfht.com/product/Mass%20Custom%20Fields%20Manager
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mass-custom-fields-manager/mass-custom-fields-manager-15-cross-site-request-forgery-to-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/mass-custom-fields-manager/vulnerability/wordpress-mass-custom-fields-manager-plugin-1-5-csrf-to-cross-site-scripting-xss-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2025-23430
- https://avd.aquasec.com/nvd/2025/cve-2025-23430/
- https://wpscan.com/vulnerability/98878bba-fd0d-41dc-a10e-4d7279b0a678/
- https://cve.imfht.com/detail/CVE-2025-23430?lang=en
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mass-custom-fields-manager
