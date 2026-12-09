---
title: WordPress plugin Geotagged Media 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lnPVGbP4kqpi0kxnFUYhuajQ-3az7D59zktkUX5Mx9JrIM6pK5b9Ge84KlHHC6ID3_GYXz9E6CCVMoKfpqsY0p9jx53l0hhX0dE9a_PIysSZ2LDb
references:
- https://wpscan.com/vulnerability/cfca335e-3038-4fe6-9298-1e773c15c499/
- https://patchstack.com/database/wordpress/plugin/geotagged-media/vulnerability/wordpress-geotagged-media-plugin-0-3-0-csrf-to-stored-xss-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2025-23558
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/geotagged-media/geotagged-media-030-cross-site-request-forgery-to-stored-cross-site-scripting
- https://www.nsfocus.net/index.php?act=sec_bug&type_id=&os=&keyword=&page=497
---

# WordPress plugin Geotagged Media 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lnPVGbP4kqpi0kxnFUYhuajQ-3az7D59zktkUX5Mx9JrIM6pK5b9Ge84KlHHC6ID3_GYXz9E6CCVMoKfpqsY0p9jx53l0hhX0dE9a_PIysSZ2LDb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Geotagged Media 0.3.0版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/cfca335e-3038-4fe6-9298-1e773c15c499/
- https://patchstack.com/database/wordpress/plugin/geotagged-media/vulnerability/wordpress-geotagged-media-plugin-0-3-0-csrf-to-stored-xss-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2025-23558
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/geotagged-media/geotagged-media-030-cross-site-request-forgery-to-stored-cross-site-scripting
- https://www.nsfocus.net/index.php?act=sec_bug&type_id=&os=&keyword=&page=497
