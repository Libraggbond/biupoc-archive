---
title: WordPress plugin Background Control 跨站请求伪造漏洞
cve: ''
severity: 高危
type: CSRF
vendor: wordpress
product: Background Control
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1JsS1gyJ34TB9iE8vvhZpVKvhk24FF41NSK3UyFcW_LKQOUsZxMS-FxThVhTSK4_jxJiS5Cf9v3adWNRmdU3R_3UxHIkNyufAycpMfktszCM69tDshRo
references:
- https://cve.imfht.com/detail/CVE-2025-22784
- https://www.nsfocus.net/vulndb/128547
- https://cve.imfht.com/product/Background%20Control
- https://patchstack.com/database/wordpress/plugin/background-control/vulnerability/wordpress-background-control-plugin-1-0-5-csrf-to-arbitrary-file-deletion-vulnerability
- https://wpscan.com/vulnerability/d67b7f9b-3a6f-4605-be7a-0a448268cadf/
- https://www.cve.org/CVERecord?id=CVE-2025-22784
- https://www.sentinelone.com/vulnerability-database/cve-2025-22784/
- https://github.com/advisories/GHSA-396f-r23h-8cqv
---

# WordPress plugin Background Control 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1JsS1gyJ34TB9iE8vvhZpVKvhk24FF41NSK3UyFcW_LKQOUsZxMS-FxThVhTSK4_jxJiS5Cf9v3adWNRmdU3R_3UxHIkNyufAycpMfktszCM69tDshRo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：CSRF
- **影响产品**：Background Control
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Background Control 1.0.5版本及之前版本存在跨站请求伪造漏洞。攻击者利用该漏洞可以访问系统上的敏感文件或目录。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-22784
- https://www.nsfocus.net/vulndb/128547
- https://cve.imfht.com/product/Background%20Control
- https://patchstack.com/database/wordpress/plugin/background-control/vulnerability/wordpress-background-control-plugin-1-0-5-csrf-to-arbitrary-file-deletion-vulnerability
- https://wpscan.com/vulnerability/d67b7f9b-3a6f-4605-be7a-0a448268cadf/
- https://www.cve.org/CVERecord?id=CVE-2025-22784
- https://www.sentinelone.com/vulnerability-database/cve-2025-22784/
- https://github.com/advisories/GHSA-396f-r23h-8cqv
