---
title: WordPress plugin Ninja Forms 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ninjaforms
product: Ninja Forms
published: '2024-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ap8kP5stY4wHYgO4bSjPkCJhyIeOnUFQrqBRhnKykwNJtr3HBXBiLUfW8zEEvk1npMbsJNr23zvilP1hl0gLS53KKLy3TPijroE
references:
- https://nvd.nist.gov/vuln/detail/CVE-2026-0740
- https://www.wordfence.com/blog/2026/04/50000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-ninja-forms-file-upload-wordpress-plugin/
- https://www.wordfence.com/blog/2026/04/attackers-actively-exploiting-critical-vulnerability-in-ninja-forms-file-upload-plugin/
- https://www.securityweek.com/hackers-targeting-critical-ninja-forms-bug-that-exposes-wordpress-sites-to-takeover/
- https://www.sentinelone.com/vulnerability-database/cve-2026-0740/
- https://avd.aliyun.com/detail?id=AVD-2026-42741
- https://www.tenablecloud.cn/plugins/was/113261
- https://cve.imfht.com/detail/CVE-2026-0740
- https://www.truesec.com/hub/blog/critical-vulnerability-in-ninja-forms-file-upload-wordpress-plugin-cve-2026-07409
- https://www.cycognito.com/blog/emerging-threat-cve-2026-0740-ninja-forms-file-upload-unauthenticated-rce/
---

# WordPress plugin Ninja Forms 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ap8kP5stY4wHYgO4bSjPkCJhyIeOnUFQrqBRhnKykwNJtr3HBXBiLUfW8zEEvk1npMbsJNr23zvilP1hl0gLS53KKLy3TPijroE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Ninja Forms
- **收录日期**：2024-12-31
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Ninja Forms 3.8.22及之前版本存在代码注入漏洞，该漏洞源于软件在运行do_shortcode之前未正确验证值，允许具有Subscriber级别及以上访问权限的认证攻击者执行任意shortcode。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2026-0740
- https://www.wordfence.com/blog/2026/04/50000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-ninja-forms-file-upload-wordpress-plugin/
- https://www.wordfence.com/blog/2026/04/attackers-actively-exploiting-critical-vulnerability-in-ninja-forms-file-upload-plugin/
- https://www.securityweek.com/hackers-targeting-critical-ninja-forms-bug-that-exposes-wordpress-sites-to-takeover/
- https://www.sentinelone.com/vulnerability-database/cve-2026-0740/
- https://avd.aliyun.com/detail?id=AVD-2026-42741
- https://www.tenablecloud.cn/plugins/was/113261
- https://cve.imfht.com/detail/CVE-2026-0740
- https://www.truesec.com/hub/blog/critical-vulnerability-in-ninja-forms-file-upload-wordpress-plugin-cve-2026-07409
- https://www.cycognito.com/blog/emerging-threat-cve-2026-0740-ninja-forms-file-upload-unauthenticated-rce/
