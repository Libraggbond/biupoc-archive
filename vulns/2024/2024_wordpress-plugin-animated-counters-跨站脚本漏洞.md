---
title: WordPress plugin Animated Counters 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XlIqRTiOyJ5xQaCXqXUwNHiHzHFgLuOBs_l47pH4cXyep3yA5hBElxTgAx0ACbyEyAWGyvc1MTH0Du6XU4PzUZohDivDfeA0x8eif15X4c8
references:
- https://cve.imfht.com/detail/CVE-2024-11905
- https://www.knowsafe.com/ti/info/0/991794
- https://www.nsfocus.net/vulndb/113795
- https://cve.imfht.com/detail/CVE-2023-5774
- https://nvd.nist.gov/vuln/detail/CVE-2024-11905
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/animated-counters/animated-counters-17-authenticated-contributor-stored-cross-site-scripting-via-shortcode
- https://research.cleantalk.org/cve-2023-5774-animated-counters-stored-xss-via-shortcode-author-poc/
- https://hackhalt.com/threat/cve-2024-11905/
- https://nvd.nist.gov/vuln/detail/CVE-2023-5774
- https://wpscan.com/vulnerability/2f3a16b9-b8d8-4638-a578-3b8632e518ab/
---

# WordPress plugin Animated Counters 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XlIqRTiOyJ5xQaCXqXUwNHiHzHFgLuOBs_l47pH4cXyep3yA5hBElxTgAx0ACbyEyAWGyvc1MTH0Du6XU4PzUZohDivDfeA0x8eif15X4c8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-12-19
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Animated Counters 2.0版本及之前版本存在跨站脚本漏洞，该漏洞源于animatedcounte函数包含一个存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2024-11905
- https://www.knowsafe.com/ti/info/0/991794
- https://www.nsfocus.net/vulndb/113795
- https://cve.imfht.com/detail/CVE-2023-5774
- https://nvd.nist.gov/vuln/detail/CVE-2024-11905
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/animated-counters/animated-counters-17-authenticated-contributor-stored-cross-site-scripting-via-shortcode
- https://research.cleantalk.org/cve-2023-5774-animated-counters-stored-xss-via-shortcode-author-poc/
- https://hackhalt.com/threat/cve-2024-11905/
- https://nvd.nist.gov/vuln/detail/CVE-2023-5774
- https://wpscan.com/vulnerability/2f3a16b9-b8d8-4638-a578-3b8632e518ab/
