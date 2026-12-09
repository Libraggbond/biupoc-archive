---
title: WordPress plugin SERPed.net SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F8Drw_fykl678RLl64XXagy2-vZTi-UIiL3p0CqRseJChBuL1PFAFHe3zFAt6JRHmintwfy77JNdQRLGLGzGd1dt1yM
references:
- https://cve.imfht.com/detail/CVE-2025-24669
- https://nvd.nist.gov/vuln/detail/CVE-2025-24669
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/serped-net/serpednet-44-authenticated-contributor-sql-injection
- https://patchstack.com/database/Wordpress/Plugin/serped-net/vulnerability/wordpress-serped-net-plugin-4-4-sql-injection-vulnerability
- https://www.cvedetails.com/cve/cve-2025-24669
- https://avd.aquasec.com/nvd/2025/cve-2025-24669/
---

# WordPress plugin SERPed.net SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F8Drw_fykl678RLl64XXagy2-vZTi-UIiL3p0CqRseJChBuL1PFAFHe3zFAt6JRHmintwfy77JNdQRLGLGzGd1dt1yM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin SERPed.net 4.4版本及之前版本存在SQL注入漏洞，该漏洞源于SQL命令中所使用的特殊元素的中和不当，导致SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-24669
- https://nvd.nist.gov/vuln/detail/CVE-2025-24669
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/serped-net/serpednet-44-authenticated-contributor-sql-injection
- https://patchstack.com/database/Wordpress/Plugin/serped-net/vulnerability/wordpress-serped-net-plugin-4-4-sql-injection-vulnerability
- https://www.cvedetails.com/cve/cve-2025-24669
- https://avd.aquasec.com/nvd/2025/cve-2025-24669/
