---
title: WordPress plugin Forms for Mailchimp by Optin Cat 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Forms for Mailchimp
published: '2024-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BeZfYaE46mLvxCxbffGyTsNC7TcYZDGXm01t9nhF1CeYElgsaFDnamfgZoXdEwnyNY0jpZzEl6E4yDHk9oaPlHA2JWn8utegR8kl-9sqGo218CPf_nmXoh3v9yA-
references:
- https://www.nsfocus.net/vulndb/105963
- https://cve.imfht.com/detail/CVE-2024-8870
- https://github.com/advisories/GHSA-pvw2-j6v9-6pwg
- https://www.nsfocus.net/vulndb/108280
- https://cve.imfht.com/detail/CVE-2023-47545
- https://nvd.nist.gov/vuln/detail/CVE-2024-8870
- https://wpscan.com/vulnerability/a62d45a7-f9d7-4846-a56f-5abc1d0ee2b6/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mailchimp-wp/forms-for-mailchimp-by-optin-cat-256-authenticated-editor-stored-cross-site-scripting-via-form-color-parameters
- https://vulners.com/search/tags/version%202.5.6?skip=60
- https://plugins.trac.wordpress.org/browser/mailchimp-wp/trunk/includes/eoi-subscribers.php#L353
---

# WordPress plugin Forms for Mailchimp by Optin Cat 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BeZfYaE46mLvxCxbffGyTsNC7TcYZDGXm01t9nhF1CeYElgsaFDnamfgZoXdEwnyNY0jpZzEl6E4yDHk9oaPlHA2JWn8utegR8kl-9sqGo218CPf_nmXoh3v9yA-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Forms for Mailchimp
- **收录日期**：2024-10-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Forms for Mailchimp by Optin Cat 2.5.6版本及之前版本存在跨站脚本漏洞，该漏洞源于使用add_query_arg而未对URL进行适当转义，导致反射型跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/105963
- https://cve.imfht.com/detail/CVE-2024-8870
- https://github.com/advisories/GHSA-pvw2-j6v9-6pwg
- https://www.nsfocus.net/vulndb/108280
- https://cve.imfht.com/detail/CVE-2023-47545
- https://nvd.nist.gov/vuln/detail/CVE-2024-8870
- https://wpscan.com/vulnerability/a62d45a7-f9d7-4846-a56f-5abc1d0ee2b6/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mailchimp-wp/forms-for-mailchimp-by-optin-cat-256-authenticated-editor-stored-cross-site-scripting-via-form-color-parameters
- https://vulners.com/search/tags/version%202.5.6?skip=60
- https://plugins.trac.wordpress.org/browser/mailchimp-wp/trunk/includes/eoi-subscribers.php#L353
