---
title: WordPress plugin Broadstreet 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Broadstreet
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WgUtj4_yb7NHISj_DvO8VntAw1kEpiDJIIYT6cG8mAlS2yJ51tJ4J3H0PJezMpfDZ9G0WK1exblUDOP3rpKz7UlWmSS5ght6aeI
references:
- https://www.knowsafe.com/ti/info/0/993154
- https://vulnerability.circl.lu/vuln/cve-2025-4652
- https://patchstack.com/database/wordpress/plugin/broadstreet/vulnerability/wordpress-broadstreet-plugin-1-51-1-cross-site-scripting-xss-vulnerability
- https://pentest-tools.com/vulnerabilities-exploits/broadstreet-wordpress-plugin-reflected-xss_28856
- https://wpscan.com/vulnerability/2a18ab96-ba95-4599-824f-df12e4851e6d
- https://nvd.nist.gov/vuln/detail/CVE-2025-4652
- https://patchstack.com/database/wordpress/plugin/broadstreet/vulnerability/wordpress-broadstreet-plugin-1-53-1-authenticated-admin-stored-cross-site-scripting-vulnerability
- https://wpscan.com/vulnerability/85be1e69-5d40-4bee-9533-1bf6223a4dc4
- https://nvd.nist.gov/vuln/detail/CVE-2025-9989
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/broadstreet/broadstreet-1531-authenticated-admin-stored-cross-site-scripting
---

# WordPress plugin Broadstreet 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WgUtj4_yb7NHISj_DvO8VntAw1kEpiDJIIYT6cG8mAlS2yJ51tJ4J3H0PJezMpfDZ9G0WK1exblUDOP3rpKz7UlWmSS5ght6aeI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Broadstreet
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Broadstreet 1.51.2及之前版本存在跨站脚本漏洞，该漏洞源于未中和输入导致存储型跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/993154
- https://vulnerability.circl.lu/vuln/cve-2025-4652
- https://patchstack.com/database/wordpress/plugin/broadstreet/vulnerability/wordpress-broadstreet-plugin-1-51-1-cross-site-scripting-xss-vulnerability
- https://pentest-tools.com/vulnerabilities-exploits/broadstreet-wordpress-plugin-reflected-xss_28856
- https://wpscan.com/vulnerability/2a18ab96-ba95-4599-824f-df12e4851e6d
- https://nvd.nist.gov/vuln/detail/CVE-2025-4652
- https://patchstack.com/database/wordpress/plugin/broadstreet/vulnerability/wordpress-broadstreet-plugin-1-53-1-authenticated-admin-stored-cross-site-scripting-vulnerability
- https://wpscan.com/vulnerability/85be1e69-5d40-4bee-9533-1bf6223a4dc4
- https://nvd.nist.gov/vuln/detail/CVE-2025-9989
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/broadstreet/broadstreet-1531-authenticated-admin-stored-cross-site-scripting
