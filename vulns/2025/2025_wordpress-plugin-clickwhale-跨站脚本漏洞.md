---
title: WordPress plugin ClickWhale 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ql2b6ODxW4W4to3BVPdQK0MxAMEC0LfeKowCFv_MjEBamVVzSgmZUs3exy14wT6G5mOHclbdO7uuMFKpZxRH4z4SbUX5As8LXg
references:
- https://avd.aliyun.com/detail?id=AVD-2025-0804
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/clickwhale/clickwhale-link-manager-link-shortener-and-click-tracker-for-affiliate-links-link-pages-241-authenticated-contributor-stored-cross-site-scripting
- https://cert.kenet.or.ke/cve-2025-0804-wordpress-clickwhale-link-manager-stored-xss
- https://patchstack.com/database/wordpress/plugin/clickwhale/vulnerability/wordpress-clickwhale-link-manager-link-shortener-and-click-tracker-for-affiliate-links-link-pages-plugin-2-4-1-authenticated-contributor-stored-cross-site-scripting-vulnerability
- https://www.tenable.com/cve/CVE-2025-0804
- https://cert.kenet.or.ke/index.php/cve-2024-11327-wordpress-clickwhale-link-manager-reflected-cross-site-scripting
- https://wpscan.com/vulnerability/644d1c2c-93d1-47c0-8409-a050c62e8f5e/
---

# WordPress plugin ClickWhale 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ql2b6ODxW4W4to3BVPdQK0MxAMEC0LfeKowCFv_MjEBamVVzSgmZUs3exy14wT6G5mOHclbdO7uuMFKpZxRH4z4SbUX5As8LXg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-13
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin ClickWhale 2.4.1版本及之前版本存在跨站脚本漏洞，该漏洞源于使用 add_query_arg 和 remove_query_arg 时没有对 URL 进行适当的转义，这使得未经身份验证的攻击者可以在页面中注入任意 Web 脚本，导致反射型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-0804
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/clickwhale/clickwhale-link-manager-link-shortener-and-click-tracker-for-affiliate-links-link-pages-241-authenticated-contributor-stored-cross-site-scripting
- https://cert.kenet.or.ke/cve-2025-0804-wordpress-clickwhale-link-manager-stored-xss
- https://patchstack.com/database/wordpress/plugin/clickwhale/vulnerability/wordpress-clickwhale-link-manager-link-shortener-and-click-tracker-for-affiliate-links-link-pages-plugin-2-4-1-authenticated-contributor-stored-cross-site-scripting-vulnerability
- https://www.tenable.com/cve/CVE-2025-0804
- https://cert.kenet.or.ke/index.php/cve-2024-11327-wordpress-clickwhale-link-manager-reflected-cross-site-scripting
- https://wpscan.com/vulnerability/644d1c2c-93d1-47c0-8409-a050c62e8f5e/
