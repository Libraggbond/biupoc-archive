---
title: WordPress plugin Starter Templates 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ih160dSCSxV6h2SQ6OA7C75VdMy_7IYjCjYTWuz7LsoWofj-ogqrGeJj8C4zjsYPPP35XBZNBk-ZuIsywfiixBVo7eGrFjC-5_FL4efmCkQLDwLRiCs
references:
- https://wpscan.com/vulnerability/fb4cede3-576f-4d70-b486-cf072337bf44/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/astra-sites/starter-templates-449-cross-site-request-forgery
- https://cve.imfht.com/detail/CVE-2025-24568
- https://patchstack.com/database/wordpress/plugin/astra-sites/vulnerability/wordpress-starter-templates-plugin-4-4-9-cross-site-request-forgery-csrf-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-25106
- https://www.cve.org/CVERecord?id=CVE-2025-24568
- https://patchstack.com/database/wordpress/plugin/starter-templates/vulnerability/wordpress-starter-templates-by-fancywp-plugin-2-0-0-csrf-to-arbitrary-plugin-installation-vulnerability
- https://cve.imfht.com/detail/CVE-2022-46851
- https://www.nsfocus.net/vulndb/116962
- https://wpscan.com/vulnerability/9e06baec-abf5-4032-a1fe-f7a0f9b19187/
---

# WordPress plugin Starter Templates 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ih160dSCSxV6h2SQ6OA7C75VdMy_7IYjCjYTWuz7LsoWofj-ogqrGeJj8C4zjsYPPP35XBZNBk-ZuIsywfiixBVo7eGrFjC-5_FL4efmCkQLDwLRiCs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Starter Templates 4.4.9版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造 (CSRF) 漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/fb4cede3-576f-4d70-b486-cf072337bf44/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/astra-sites/starter-templates-449-cross-site-request-forgery
- https://cve.imfht.com/detail/CVE-2025-24568
- https://patchstack.com/database/wordpress/plugin/astra-sites/vulnerability/wordpress-starter-templates-plugin-4-4-9-cross-site-request-forgery-csrf-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-25106
- https://www.cve.org/CVERecord?id=CVE-2025-24568
- https://patchstack.com/database/wordpress/plugin/starter-templates/vulnerability/wordpress-starter-templates-by-fancywp-plugin-2-0-0-csrf-to-arbitrary-plugin-installation-vulnerability
- https://cve.imfht.com/detail/CVE-2022-46851
- https://www.nsfocus.net/vulndb/116962
- https://wpscan.com/vulnerability/9e06baec-abf5-4032-a1fe-f7a0f9b19187/
