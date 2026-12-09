---
title: WordPress plugin Board Election 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0z-yLjqt8RoglPH881gI3XzEgdp5zEbFLYrJ7oh9b7fk8pxaOZzdGDW6TG65uvhIhRCkEB_rxq73THGNlh5hu0NMBI8a09GLn73QzRa3hU4DmCg
references:
- https://www.nsfocus.net/vulndb/128626
- https://cve.imfht.com/product/Board%20Election
- https://cve.imfht.com/detail/CVE-2025-23499?lang=en
- https://patchstack.com/database/Wordpress/Plugin/board-election/vulnerability/wordpress-board-election-plugin-1-0-1-csrf-to-stored-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/board-election/board-election-101-cross-site-request-forgery-to-stored-cross-site-scripting
- https://www.sentinelone.com/vulnerability-database/cve-2025-23499/
- https://www.tenable.com/cve/CVE-2025-23499
- https://solidwp.com/blog/wordpress-vulnerability-report-january-22-2025/
---

# WordPress plugin Board Election 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0z-yLjqt8RoglPH881gI3XzEgdp5zEbFLYrJ7oh9b7fk8pxaOZzdGDW6TG65uvhIhRCkEB_rxq73THGNlh5hu0NMBI8a09GLn73QzRa3hU4DmCg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Board Election 1.0.1版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/128626
- https://cve.imfht.com/product/Board%20Election
- https://cve.imfht.com/detail/CVE-2025-23499?lang=en
- https://patchstack.com/database/Wordpress/Plugin/board-election/vulnerability/wordpress-board-election-plugin-1-0-1-csrf-to-stored-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/board-election/board-election-101-cross-site-request-forgery-to-stored-cross-site-scripting
- https://www.sentinelone.com/vulnerability-database/cve-2025-23499/
- https://www.tenable.com/cve/CVE-2025-23499
- https://solidwp.com/blog/wordpress-vulnerability-report-january-22-2025/
