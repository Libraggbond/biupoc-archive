---
title: WordPress plugin LSD Google Maps Embedder 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: Google Maps Embedder
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V7AziYp209ZV-8lGdD6sSizTSpLcR2mBztQZ7uV_VcGLzz4cpwc9iIyMZyMxIffGx3ZvxnQOifTkkMAFPriSoNR6kCI70xE76Og1XkpDUlh9OI_9WhX6lW3r8cqu
references:
- https://wpscan.com/vulnerability/03b21932-3635-4662-8449-3f9662ae2d06/
- https://patchstack.com/database/Wordpress/Plugin/lsd-google-maps-embedder/vulnerability/wordpress-lsd-google-maps-embedder-plugin-1-1-csrf-to-stored-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-23871
- https://cve.imfht.com/product/LSD%20Google%20Maps%20Embedder
- https://www.sentinelone.com/vulnerability-database/cve-2025-23871/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/lsd-google-maps-embedder
---

# WordPress plugin LSD Google Maps Embedder 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V7AziYp209ZV-8lGdD6sSizTSpLcR2mBztQZ7uV_VcGLzz4cpwc9iIyMZyMxIffGx3ZvxnQOifTkkMAFPriSoNR6kCI70xE76Og1XkpDUlh9OI_9WhX6lW3r8cqu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：Google Maps Embedder
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin LSD Google Maps Embedder 1.1版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/03b21932-3635-4662-8449-3f9662ae2d06/
- https://patchstack.com/database/Wordpress/Plugin/lsd-google-maps-embedder/vulnerability/wordpress-lsd-google-maps-embedder-plugin-1-1-csrf-to-stored-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-23871
- https://cve.imfht.com/product/LSD%20Google%20Maps%20Embedder
- https://www.sentinelone.com/vulnerability-database/cve-2025-23871/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/lsd-google-maps-embedder
