---
title: WordPress plugin Image Switcher 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Image Switcher
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/h-b4TDZaq6Hr4hCwpBP3vOqdu6cb_lw6DZfBvMcud6TdP5VOzg7RH6KmyNVIeOzFT59ddN8Xlip67vG7dcf_GpTzqFhYjGAVV4udITU
references:
- https://patchstack.com/database/wordpress/plugin/image-switcher/vulnerability/wordpress-image-switcher-plugin-1-1-cross-site-scripting-xss-vulnerability
- https://cve.imfht.com/detail/CVE-2025-23940
- https://cve.imfht.com/detail/CVE-2025-23939
- https://nvd.nist.gov/vuln/detail/CVE-2025-23940
- https://wpscan.com/vulnerability/58f6fccb-43df-4842-848c-b5dcb4d2130f/
- https://www.cve.org/CVERecord?id=CVE-2025-23939
- https://github.com/advisories/GHSA-44rg-p4pp-q3fw
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/image-switcher/image-switcher-011-authenticated-contributor-stored-cross-site-scripting
---

# WordPress plugin Image Switcher 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h-b4TDZaq6Hr4hCwpBP3vOqdu6cb_lw6DZfBvMcud6TdP5VOzg7RH6KmyNVIeOzFT59ddN8Xlip67vG7dcf_GpTzqFhYjGAVV4udITU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Image Switcher
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Image Switcher 0.1.1版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/image-switcher/vulnerability/wordpress-image-switcher-plugin-1-1-cross-site-scripting-xss-vulnerability
- https://cve.imfht.com/detail/CVE-2025-23940
- https://cve.imfht.com/detail/CVE-2025-23939
- https://nvd.nist.gov/vuln/detail/CVE-2025-23940
- https://wpscan.com/vulnerability/58f6fccb-43df-4842-848c-b5dcb4d2130f/
- https://www.cve.org/CVERecord?id=CVE-2025-23939
- https://github.com/advisories/GHSA-44rg-p4pp-q3fw
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/image-switcher/image-switcher-011-authenticated-contributor-stored-cross-site-scripting
