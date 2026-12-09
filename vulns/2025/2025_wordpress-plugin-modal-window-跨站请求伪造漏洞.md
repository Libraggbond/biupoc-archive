---
title: WordPress plugin Modal Window 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dK0nvB4zadLHQ2EYmbArfbuefvC5Bw0YWjkEswR9b8y87_H_z0yGnbN39Dz8C5f04zEf0XhZfGCGMR-ZXPu2Ay_ROIy5CJbGDDcp_LFcuk4L
references:
- https://patchstack.com/database/wordpress/plugin/modal-window/vulnerability/wordpress-modal-window-plugin-6-1-4-cross-site-request-forgery-csrf-to-settings-change-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/modal-window/modal-window-614-cross-site-request-forgery-to-settings-ipdate
- https://nvd.nist.gov/vuln/detail/CVE-2025-24717
- https://wpscan.com/vulnerability/d42f74dd-520f-40aa-9cf0-3544db9562c7/
- https://nvd.nist.gov/vuln/detail/CVE-2024-3472
- https://www.sentinelone.com/vulnerability-database/cve-2025-24717/
- https://cve.imfht.com/detail/CVE-2025-24717
- https://cvelogic.com/cve/CVE-2025-24717
---

# WordPress plugin Modal Window 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dK0nvB4zadLHQ2EYmbArfbuefvC5Bw0YWjkEswR9b8y87_H_z0yGnbN39Dz8C5f04zEf0XhZfGCGMR-ZXPu2Ay_ROIy5CJbGDDcp_LFcuk4L) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Modal Window 6.1.4版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造 (CSRF) 漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/modal-window/vulnerability/wordpress-modal-window-plugin-6-1-4-cross-site-request-forgery-csrf-to-settings-change-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/modal-window/modal-window-614-cross-site-request-forgery-to-settings-ipdate
- https://nvd.nist.gov/vuln/detail/CVE-2025-24717
- https://wpscan.com/vulnerability/d42f74dd-520f-40aa-9cf0-3544db9562c7/
- https://nvd.nist.gov/vuln/detail/CVE-2024-3472
- https://www.sentinelone.com/vulnerability-database/cve-2025-24717/
- https://cve.imfht.com/detail/CVE-2025-24717
- https://cvelogic.com/cve/CVE-2025-24717
