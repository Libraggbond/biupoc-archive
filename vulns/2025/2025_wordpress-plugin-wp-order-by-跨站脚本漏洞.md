---
title: WordPress plugin WP Order By 跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pJ5s-4gAlaGLgdNwN8Qot5em05AQpK7fM3YDYYxJBpgtHbHfjl8eZ_9m8aC222vtWKC90OHH8kL-1N28z-W_Lm7lUk0cqaahh8c
references:
- https://patchstack.com/database/wordpress/plugin/wp-order-by/vulnerability/wordpress-wp-order-by-plugin-1-4-2-reflected-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/a50c2da4-ca33-49d7-b3fe-948bb113c377/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-order-by/wp-order-by-142-reflected-cross-site-scripting
- https://www.cve.org/CVERecord?id=CVE-2025-22765
---

# WordPress plugin WP Order By 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pJ5s-4gAlaGLgdNwN8Qot5em05AQpK7fM3YDYYxJBpgtHbHfjl8eZ_9m8aC222vtWKC90OHH8kL-1N28z-W_Lm7lUk0cqaahh8c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP Order By 1.4.2版本及之前版本存在跨站脚本漏洞，该漏洞源于在网页生成期间输入中和不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/wp-order-by/vulnerability/wordpress-wp-order-by-plugin-1-4-2-reflected-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/a50c2da4-ca33-49d7-b3fe-948bb113c377/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-order-by/wp-order-by-142-reflected-cross-site-scripting
- https://www.cve.org/CVERecord?id=CVE-2025-22765
