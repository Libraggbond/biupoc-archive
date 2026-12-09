---
title: WordPress plugin Bilingual Linker 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Bilingual Linker
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kQjtx97VOUWFpr-F1zxr3WWg5nksE338CfLrhleJYxcTarxe0t0tQPUyYtAzxgCi3qBekLvrtu7HPEzRyLQJgqhyfMVywlGklRe8LDxy9g
references:
- https://cve.imfht.com/detail/CVE-2024-13441
- https://47.101.61.67/detail?id=AVD-2024-13441
- https://wpscan.com/vulnerability/d6378cda-5c0b-454a-af43-16737ee3cbe7/
- https://nvd.nist.gov/vuln/detail/CVE-2024-13441
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/bilingual-linker/bilingual-linker-24-authenticated-contributor-stored-cross-site-scripting
- https://github.com/advisories/GHSA-gq72-6w68-xpqg
- https://hackhalt.com/threat/cve-2024-13441/
- https://cve.imfht.com/detail/CVE-2024-13441?lang=en
- https://really-simple-ssl.com/vulnerability/ba9d7ba0-7090-47b7-b002-f46abfb55c5f/
- https://wordpress.org/plugins/bilingual-linker/
---

# WordPress plugin Bilingual Linker 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kQjtx97VOUWFpr-F1zxr3WWg5nksE338CfLrhleJYxcTarxe0t0tQPUyYtAzxgCi3qBekLvrtu7HPEzRyLQJgqhyfMVywlGklRe8LDxy9g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Bilingual Linker
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Bilingual Linker 2.4版本及之前版本存在跨站脚本漏洞，该漏洞源于bl_otherlang_link_1参数包含一个存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2024-13441
- https://47.101.61.67/detail?id=AVD-2024-13441
- https://wpscan.com/vulnerability/d6378cda-5c0b-454a-af43-16737ee3cbe7/
- https://nvd.nist.gov/vuln/detail/CVE-2024-13441
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/bilingual-linker/bilingual-linker-24-authenticated-contributor-stored-cross-site-scripting
- https://github.com/advisories/GHSA-gq72-6w68-xpqg
- https://hackhalt.com/threat/cve-2024-13441/
- https://cve.imfht.com/detail/CVE-2024-13441?lang=en
- https://really-simple-ssl.com/vulnerability/ba9d7ba0-7090-47b7-b002-f46abfb55c5f/
- https://wordpress.org/plugins/bilingual-linker/
