---
title: WordPress plugin Personizely 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Personizely
published: '2025-05-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SXHtW8kt-8hqxIOLxRq4YDuaX8sX6iCjghIfG7OOXxd-n9KAxk-Ozreus2Gslr2ixxoowLilfEwBINPIiy06HJTqPITlAv-GGiQ
references:
- https://github.com/advisories/GHSA-372f-fc65-m555
- https://cve.imfht.com/detail/CVE-2025-3779?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2025-3779
- https://wpscan.com/vulnerability/db1f6ba5-cf2c-4ed7-a5e6-7ed911c5b1b1/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/personizely/personizely-010-authenticated-contributor-stored-cross-site-scripting-via-widgetid-parameter
- https://www.cve.org/CVERecord?id=CVE-2025-3779
- https://solidwp.com/blog/wordpress-vulnerability-report-may-7-2025/
- https://cve.imfht.com/product/Personizely%20%E2%80%94%20A/B%20Testing,%20Personalization,%20Popups%20&%20CRO
---

# WordPress plugin Personizely 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SXHtW8kt-8hqxIOLxRq4YDuaX8sX6iCjghIfG7OOXxd-n9KAxk-Ozreus2Gslr2ixxoowLilfEwBINPIiy06HJTqPITlAv-GGiQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Personizely
- **收录日期**：2025-05-05
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Personizely 0.10及之前版本存在跨站脚本漏洞，该漏洞源于对参数widgetId的输入清理和输出转义不足，可能导致存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-372f-fc65-m555
- https://cve.imfht.com/detail/CVE-2025-3779?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2025-3779
- https://wpscan.com/vulnerability/db1f6ba5-cf2c-4ed7-a5e6-7ed911c5b1b1/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/personizely/personizely-010-authenticated-contributor-stored-cross-site-scripting-via-widgetid-parameter
- https://www.cve.org/CVERecord?id=CVE-2025-3779
- https://solidwp.com/blog/wordpress-vulnerability-report-may-7-2025/
- https://cve.imfht.com/product/Personizely%20%E2%80%94%20A/B%20Testing,%20Personalization,%20Popups%20&%20CRO
