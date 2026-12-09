---
title: WordPress plugin Tracking Code Manager 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AbRUx5OlY6kpOeLXwobkhiQIi05_ucWlWBM9R3int6eV7RgOY6Pqev1HhyqS-ZQgCzYHzggzPfWx2IPFwR9knB9FDKqsQ3DjdMtbm3NRJx2TkHHx
references:
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-tracking-code-manager-multiple-vulnerabilities-1-11-1/
- https://wpscan.com/vulnerability/e94b5f47-249d-41cc-9753-d6fc55e31f67/
- https://patchstack.com/database/wordpress/plugin/tracking-code-manager/vulnerability/wordpress-tracking-code-manager-plugin-2-4-0-contributor-stored-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tracking-code-manager/tracking-code-manager-1115-cross-site-scripting
- https://research.cleantalk.org/cve-2024-6335/
- https://magikh0e.pl/exploits/2017/May/DC-2017-01-020_WordPress_Tracking_Code_Manager_Plugin_Advisory.pdf
- https://wpscan.com/vulnerability/3bfb6b3f-8642-4807-b6b3-f214b26e96c2/
- https://github.com/advisories/GHSA-w455-65cp-cghc
- https://cve.imfht.com/detail/CVE-2024-6335?lang=en
- https://www.cve.org/CVERecord?id=CVE-2024-8721
---

# WordPress plugin Tracking Code Manager 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AbRUx5OlY6kpOeLXwobkhiQIi05_ucWlWBM9R3int6eV7RgOY6Pqev1HhyqS-ZQgCzYHzggzPfWx2IPFwR9knB9FDKqsQ3DjdMtbm3NRJx2TkHHx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Tracking Code Manager 2.3.0版本及之前版本存在跨站脚本漏洞，该漏洞源于对用户的输入清理和输出转义不足。攻击者利用该漏洞可以在页面中注入任意 Web 脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-tracking-code-manager-multiple-vulnerabilities-1-11-1/
- https://wpscan.com/vulnerability/e94b5f47-249d-41cc-9753-d6fc55e31f67/
- https://patchstack.com/database/wordpress/plugin/tracking-code-manager/vulnerability/wordpress-tracking-code-manager-plugin-2-4-0-contributor-stored-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tracking-code-manager/tracking-code-manager-1115-cross-site-scripting
- https://research.cleantalk.org/cve-2024-6335/
- https://magikh0e.pl/exploits/2017/May/DC-2017-01-020_WordPress_Tracking_Code_Manager_Plugin_Advisory.pdf
- https://wpscan.com/vulnerability/3bfb6b3f-8642-4807-b6b3-f214b26e96c2/
- https://github.com/advisories/GHSA-w455-65cp-cghc
- https://cve.imfht.com/detail/CVE-2024-6335?lang=en
- https://www.cve.org/CVERecord?id=CVE-2024-8721
