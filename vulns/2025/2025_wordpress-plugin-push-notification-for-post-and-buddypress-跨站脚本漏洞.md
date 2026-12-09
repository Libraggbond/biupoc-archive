---
title: WordPress plugin Push Notification for Post and BuddyPress 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DQ6ORFGFJd-Y5nTPQSESD1w0EinhgceJ65rcCBJcPirEnKpkzEkMrzIQkOG6_J5QkKNXQXcEz_CcvYPamHQABnmQgb586n6xZF1sf8A6w298479sIpiayLqWxADKCfs9-7Ne
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-12407
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/push-notification-for-post-and-buddypress/push-notification-for-post-and-buddypress-206-reflected-cross-site-scripting
- https://github.com/advisories/GHSA-4h4f-68fp-73hw
- https://cve.imfht.com/detail/CVE-2024-12407
- https://wpsecurity.jp/11518/
- https://patchstack.com/database/wordpress/plugin/push-notification-for-post-and-buddypress/vulnerability/wordpress-push-notification-for-post-and-buddypress-plugin-2-10-settings-change-vulnerability
- https://wpscan.com/plugin/push-notification-for-post-and-buddypress/
- https://cve.imfht.com/product/Push%20Notification%20for%20Post%20and%20BuddyPress
---

# WordPress plugin Push Notification for Post and BuddyPress 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DQ6ORFGFJd-Y5nTPQSESD1w0EinhgceJ65rcCBJcPirEnKpkzEkMrzIQkOG6_J5QkKNXQXcEz_CcvYPamHQABnmQgb586n6xZF1sf8A6w298479sIpiayLqWxADKCfs9-7Ne) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-13
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Push Notification for Post and BuddyPress 2.06版本及之前版本存在跨站脚本漏洞，该漏洞源于pushnotificationid函数对用户提供的属性的输入清理和输出转义不足，导致反射型跨站脚本问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-12407
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/push-notification-for-post-and-buddypress/push-notification-for-post-and-buddypress-206-reflected-cross-site-scripting
- https://github.com/advisories/GHSA-4h4f-68fp-73hw
- https://cve.imfht.com/detail/CVE-2024-12407
- https://wpsecurity.jp/11518/
- https://patchstack.com/database/wordpress/plugin/push-notification-for-post-and-buddypress/vulnerability/wordpress-push-notification-for-post-and-buddypress-plugin-2-10-settings-change-vulnerability
- https://wpscan.com/plugin/push-notification-for-post-and-buddypress/
- https://cve.imfht.com/product/Push%20Notification%20for%20Post%20and%20BuddyPress
