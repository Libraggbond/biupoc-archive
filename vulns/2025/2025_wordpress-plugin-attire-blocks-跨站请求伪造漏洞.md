---
title: WordPress plugin Attire Blocks 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-cdFFqHSJYhpbu-dRLSgfeA9VkOEe8WoS-L2Hy3TZjkjzzIldue_9lYd76l4NWxtOp1e32AuTQ9ed78R9tMeZVVokovH30afXKs-cOXr6G1EZQ
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/attire-blocks/attire-blocks-196-cross-site-request-forgery
- https://patchstack.com/database/Wordpress/Plugin/attire-blocks/vulnerability/wordpress-gutenberg-blocks-and-page-layouts-plugin-1-9-6-cross-site-request-forgery-csrf-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-24696
- https://www.cve.org/CVERecord?id=CVE-2025-24696
- https://vulners.com/nvd/NVD:CVE-2025-24696
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/attire-blocks
---

# WordPress plugin Attire Blocks 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-cdFFqHSJYhpbu-dRLSgfeA9VkOEe8WoS-L2Hy3TZjkjzzIldue_9lYd76l4NWxtOp1e32AuTQ9ed78R9tMeZVVokovH30afXKs-cOXr6G1EZQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Attire Blocks 1.9.6版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造 (CSRF) 漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/attire-blocks/attire-blocks-196-cross-site-request-forgery
- https://patchstack.com/database/Wordpress/Plugin/attire-blocks/vulnerability/wordpress-gutenberg-blocks-and-page-layouts-plugin-1-9-6-cross-site-request-forgery-csrf-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-24696
- https://www.cve.org/CVERecord?id=CVE-2025-24696
- https://vulners.com/nvd/NVD:CVE-2025-24696
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/attire-blocks
