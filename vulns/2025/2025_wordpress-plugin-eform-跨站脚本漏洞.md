---
title: WordPress plugin eForm 跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dtmUX1v_M5Bjnc_06LWwwLzHJrlwMc-ThCyilUfGNXHtFR0hHoaYxs3D8Liio5ZU0x6bVrDnDNmRpb2fhw-fJujMFdY
references:
- https://www.sentinelone.com/vulnerability-database/cve-2025-1294/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-fsqm-pro/eform-4180-unauthenticated-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/wp-fsqm-pro/vulnerability/wordpress-eform-wordpress-form-builder-4-19-1-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-1294
- https://wpscan.com/vulnerability/7b25fc0a-24b1-4c93-9fe5-52172df31de4/
- https://nvd.nist.gov/vuln/detail/CVE-2025-48333
- https://www.sentinelone.com/vulnerability-database/cve-2025-48333/
- https://www.cvedetails.com/cve/CVE-2025-1294/
---

# WordPress plugin eForm 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dtmUX1v_M5Bjnc_06LWwwLzHJrlwMc-ThCyilUfGNXHtFR0hHoaYxs3D8Liio5ZU0x6bVrDnDNmRpb2fhw-fJujMFdY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-04-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin eForm 4.18.0及之前版本存在跨站脚本漏洞，该漏洞源于输入清理和输出转义不足，可能导致未经验证的攻击者注入任意Web脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2025-1294/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-fsqm-pro/eform-4180-unauthenticated-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/wp-fsqm-pro/vulnerability/wordpress-eform-wordpress-form-builder-4-19-1-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-1294
- https://wpscan.com/vulnerability/7b25fc0a-24b1-4c93-9fe5-52172df31de4/
- https://nvd.nist.gov/vuln/detail/CVE-2025-48333
- https://www.sentinelone.com/vulnerability-database/cve-2025-48333/
- https://www.cvedetails.com/cve/CVE-2025-1294/
