---
title: WordPress plugin Daily Proverb 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Daily Proverb
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r9sdVcQedzDY4o8PhPZ_ot0fUBPxeO489oVLOCHt-4GfMG0gyMBC8Wxr91vs-4igiW2zcuVHg5FyhQtXfoMjCw_HD_wBtXjOHNhYGg
references:
- https://cve.imfht.com/detail/CVE-2025-23859
- https://wpscan.com/vulnerability/3afe2e3a-3226-433d-bb11-8be06a5ef29f/
- https://patchstack.com/database/wordpress/plugin/daily-proverb/vulnerability/wordpress-daily-proverb-plugin-2-0-3-cross-site-scripting-xss-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2025-23859
- https://github.com/advisories/GHSA-gwxv-ffg2-v2v7
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/daily-proverb/daily-proverb-203-authenticated-contributor-stored-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2025-23859?lang=en
---

# WordPress plugin Daily Proverb 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r9sdVcQedzDY4o8PhPZ_ot0fUBPxeO489oVLOCHt-4GfMG0gyMBC8Wxr91vs-4igiW2zcuVHg5FyhQtXfoMjCw_HD_wBtXjOHNhYGg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Daily Proverb
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Daily Proverb 2.0.3版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-23859
- https://wpscan.com/vulnerability/3afe2e3a-3226-433d-bb11-8be06a5ef29f/
- https://patchstack.com/database/wordpress/plugin/daily-proverb/vulnerability/wordpress-daily-proverb-plugin-2-0-3-cross-site-scripting-xss-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2025-23859
- https://github.com/advisories/GHSA-gwxv-ffg2-v2v7
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/daily-proverb/daily-proverb-203-authenticated-contributor-stored-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2025-23859?lang=en
