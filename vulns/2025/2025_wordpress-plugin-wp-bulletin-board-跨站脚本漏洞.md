---
title: WordPress plugin WP Bulletin Board 跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pQIkQ7YmEWo2gE6yxfQk4eIyAoAHwbxMN17Zx56bg-zE4h0rPlvNF8seCJFSx9c3Fne2imQ0RBVrvnWJ_WGv0ueZQtLnytEbM_2mxk4
references:
- https://patchstack.com/database/wordpress/plugin/wp-bulletin-board/vulnerability/wordpress-wp-bulletin-board-plugin-1-1-4-reflected-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/215ed4c2-b503-4ab4-9a72-65f57f1bb45c/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-bulletin-board/wp-bulletin-board-114-reflected-cross-site-scripting
- https://www.cve.org/CVERecord?id=CVE-2025-22776
- https://www.sentinelone.com/vulnerability-database/cve-2025-22776/
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-4692
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-bulletin-board
---

# WordPress plugin WP Bulletin Board 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pQIkQ7YmEWo2gE6yxfQk4eIyAoAHwbxMN17Zx56bg-zE4h0rPlvNF8seCJFSx9c3Fne2imQ0RBVrvnWJ_WGv0ueZQtLnytEbM_2mxk4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP Bulletin Board 1.1.4版本及之前版本存在跨站脚本漏洞，该漏洞源于在网页生成期间输入中和不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/wp-bulletin-board/vulnerability/wordpress-wp-bulletin-board-plugin-1-1-4-reflected-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/215ed4c2-b503-4ab4-9a72-65f57f1bb45c/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-bulletin-board/wp-bulletin-board-114-reflected-cross-site-scripting
- https://www.cve.org/CVERecord?id=CVE-2025-22776
- https://www.sentinelone.com/vulnerability-database/cve-2025-22776/
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-4692
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-bulletin-board
