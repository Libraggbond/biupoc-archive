---
title: WordPress plugin Easy YouTube Gallery 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jCUER2pP0CAbnUfrGCrFqdeNxGWPooD1vXoX5RXXsSnID2EX60JI_kDMCp72snIwWRODfWeK-SmBp5IxPmSBSMIX8cWjmo2-h2BcjNWx0ZSC4mk
references:
- https://patchstack.com/database/wordpress/plugin/easy-youtube-gallery/vulnerability/wordpress-easy-youtube-gallery-plugin-1-0-4-stored-cross-site-scripting-xss-vulnerability
- https://cve.imfht.com/detail/CVE-2025-24721
- https://www.cve.org/CVERecord?id=CVE-2025-24721
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-youtube-gallery/easy-youtube-gallery-104-authenticated-contributor-stored-cross-site-scripting
- https://urosevic.net/wordpress/plugins/easy-youtube-gallery/
- https://cve.imfht.com/product/Easy%20YouTube%20Gallery?lang=en
---

# WordPress plugin Easy YouTube Gallery 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jCUER2pP0CAbnUfrGCrFqdeNxGWPooD1vXoX5RXXsSnID2EX60JI_kDMCp72snIwWRODfWeK-SmBp5IxPmSBSMIX8cWjmo2-h2BcjNWx0ZSC4mk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Easy YouTube Gallery 1.0.4版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/easy-youtube-gallery/vulnerability/wordpress-easy-youtube-gallery-plugin-1-0-4-stored-cross-site-scripting-xss-vulnerability
- https://cve.imfht.com/detail/CVE-2025-24721
- https://www.cve.org/CVERecord?id=CVE-2025-24721
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-youtube-gallery/easy-youtube-gallery-104-authenticated-contributor-stored-cross-site-scripting
- https://urosevic.net/wordpress/plugins/easy-youtube-gallery/
- https://cve.imfht.com/product/Easy%20YouTube%20Gallery?lang=en
