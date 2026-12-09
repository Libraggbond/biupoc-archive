---
title: WordPress plugin MyAnime Widget 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: MyAnime Widget
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/81SwI011YWB5eQZmg1KEr2I083-kv6sw2-J1tjAxcgEBc5rm_VaYbvr_QeT8cZvVWqFDlJ6WxhEEXWVfBOOEcEkwob4sPdiH0B0Ghk0A5H2hO-I
references:
- https://patchstack.com/database/wordpress/plugin/myanime-widget/vulnerability/wordpress-myanime-widget-plugin-1-0-csrf-to-privilege-escalation-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-23532
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/myanime-widget/myanime-widget-10-cross-site-request-forgery-to-privilege-escalation
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/myanime-widget
- https://solidwp.com/blog/wordpress-vulnerability-report-january-22-2025/
- https://seguridadwp.es/vulnerabilidades-wp/2025/01/cve-2025-23532-myanime-widget-csrf-67e1afc4
---

# WordPress plugin MyAnime Widget 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/81SwI011YWB5eQZmg1KEr2I083-kv6sw2-J1tjAxcgEBc5rm_VaYbvr_QeT8cZvVWqFDlJ6WxhEEXWVfBOOEcEkwob4sPdiH0B0Ghk0A5H2hO-I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：MyAnime Widget
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin MyAnime Widget 1.0版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/myanime-widget/vulnerability/wordpress-myanime-widget-plugin-1-0-csrf-to-privilege-escalation-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-23532
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/myanime-widget/myanime-widget-10-cross-site-request-forgery-to-privilege-escalation
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/myanime-widget
- https://solidwp.com/blog/wordpress-vulnerability-report-january-22-2025/
- https://seguridadwp.es/vulnerabilidades-wp/2025/01/cve-2025-23532-myanime-widget-csrf-67e1afc4
