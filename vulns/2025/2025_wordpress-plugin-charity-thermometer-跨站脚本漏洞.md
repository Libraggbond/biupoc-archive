---
title: WordPress plugin Charity-thermometer 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/neS7-RA0nDSrhU-xbgx4_Rpye-pvG7WxD5waFjA7whnKUF-UuAvQjJFgex5gPkaVwMXCTUfY39uON30DxYrp_mw955ZAVE1nBjon9LfT74We7g
references:
- https://cve.imfht.com/detail/CVE-2025-23860
- https://www.nsfocus.net/vulndb/128742
- https://patchstack.com/database/wordpress/plugin/charitydonation-thermometer/vulnerability/wordpress-charity-thermometer-plugin-1-1-2-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/773ed174-6b4d-4ff9-9c57-8bbccd14e9ba/
- https://www.cve.org/CVERecord?id=CVE-2025-23860
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/charitydonation-thermometer/charity-thermometer-112-authenticated-contributor-stored-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2025-23860?lang=en
- https://www.cvelogic.com/cve/CVE-2025-23860
---

# WordPress plugin Charity-thermometer 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/neS7-RA0nDSrhU-xbgx4_Rpye-pvG7WxD5waFjA7whnKUF-UuAvQjJFgex5gPkaVwMXCTUfY39uON30DxYrp_mw955ZAVE1nBjon9LfT74We7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Charity-thermometer 1.1.2版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-23860
- https://www.nsfocus.net/vulndb/128742
- https://patchstack.com/database/wordpress/plugin/charitydonation-thermometer/vulnerability/wordpress-charity-thermometer-plugin-1-1-2-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/773ed174-6b4d-4ff9-9c57-8bbccd14e9ba/
- https://www.cve.org/CVERecord?id=CVE-2025-23860
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/charitydonation-thermometer/charity-thermometer-112-authenticated-contributor-stored-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2025-23860?lang=en
- https://www.cvelogic.com/cve/CVE-2025-23860
