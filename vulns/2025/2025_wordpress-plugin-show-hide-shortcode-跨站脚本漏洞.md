---
title: WordPress plugin Show/Hide Shortcode 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Dcgo1Ut64vHHLsGb4HK7UWms3ACtR0a_vVXN9kOxYIA0e5y_1JXJq1c7IB1Iq7ApZbNsUWAot5d53EdwidAOAwnOcR8bp-MyrHfUJPw
references:
- https://patchstack.com/database/wordpress/plugin/showhide-shortcode/vulnerability/wordpress-show-hide-shortcode-plugin-1-0-0-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/a2758983-d3a7-4718-b5b8-30169df6780a/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/showhide-shortcode
- https://cve.imfht.com/detail/CVE-2025-24687?lang=en
- https://www.cve.org/CVERecord?id=CVE-2025-24687
- https://wordpress.org/plugins/showhide-shortcode/
- https://github.com/larsborn/show-hide-shortcode
- https://wpscan.com/vulnerability/3236a7e6-5ad8-40fa-a9c3-102c28a17baf/
- https://really-simple-ssl.com/vulnerability/dca2d57e-4746-41c8-aacc-11b1fea0f905/
---

# WordPress plugin Show/Hide Shortcode 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Dcgo1Ut64vHHLsGb4HK7UWms3ACtR0a_vVXN9kOxYIA0e5y_1JXJq1c7IB1Iq7ApZbNsUWAot5d53EdwidAOAwnOcR8bp-MyrHfUJPw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Show/Hide Shortcode 1.0.0版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/showhide-shortcode/vulnerability/wordpress-show-hide-shortcode-plugin-1-0-0-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/a2758983-d3a7-4718-b5b8-30169df6780a/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/showhide-shortcode
- https://cve.imfht.com/detail/CVE-2025-24687?lang=en
- https://www.cve.org/CVERecord?id=CVE-2025-24687
- https://wordpress.org/plugins/showhide-shortcode/
- https://github.com/larsborn/show-hide-shortcode
- https://wpscan.com/vulnerability/3236a7e6-5ad8-40fa-a9c3-102c28a17baf/
- https://really-simple-ssl.com/vulnerability/dca2d57e-4746-41c8-aacc-11b1fea0f905/
