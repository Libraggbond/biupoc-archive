---
title: WordPress plugin Restrict Anonymous Access 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I_e80A7JS8omAk55k-aUbQ17HfpQIPGir728AXRfA5VGrGpcRZu90SlEL5vxfxu8LIfXTzxqZKZQuHegO-mGDPSB7lKJ8zghVoKjzpUbI0U4KkDIFg
references:
- https://patchstack.com/database/wordpress/plugin/restrict-anonymous-access/vulnerability/wordpress-restrict-anonymous-access-plugin-1-2-cross-site-scripting-xss-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2025-24610
- https://www.cvedetails.com/cve/CVE-2025-24610/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/restrict-anonymous-access/restrict-anonymous-access-12-authenticated-contributor-stored-cross-site-scripting
- https://wordpress.org/plugins/restrict-anonymous-access/
- https://wpscan.com/vulnerability/613ce198-0d51-4494-8eb4-d3c7857a1b1a/
- https://pt-ao.wordpress.org/plugins/restrict-anonymous-access/
- https://solidwp.com/blog/wordpress-vulnerability-report-january-29-2025/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/restrict-anonymous-access
---

# WordPress plugin Restrict Anonymous Access 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I_e80A7JS8omAk55k-aUbQ17HfpQIPGir728AXRfA5VGrGpcRZu90SlEL5vxfxu8LIfXTzxqZKZQuHegO-mGDPSB7lKJ8zghVoKjzpUbI0U4KkDIFg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Restrict Anonymous Access 1.2版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/restrict-anonymous-access/vulnerability/wordpress-restrict-anonymous-access-plugin-1-2-cross-site-scripting-xss-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2025-24610
- https://www.cvedetails.com/cve/CVE-2025-24610/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/restrict-anonymous-access/restrict-anonymous-access-12-authenticated-contributor-stored-cross-site-scripting
- https://wordpress.org/plugins/restrict-anonymous-access/
- https://wpscan.com/vulnerability/613ce198-0d51-4494-8eb4-d3c7857a1b1a/
- https://pt-ao.wordpress.org/plugins/restrict-anonymous-access/
- https://solidwp.com/blog/wordpress-vulnerability-report-january-29-2025/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/restrict-anonymous-access
