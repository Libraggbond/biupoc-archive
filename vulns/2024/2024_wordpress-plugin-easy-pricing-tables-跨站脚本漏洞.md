---
title: WordPress plugin Easy Pricing Tables 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pTLB6mwBk6DISlqJThes3HBAtYcUx_AAPH9eXU6aDkWkk374XEfjW2sN5IkejDYrjxcyqa1ogPNKxmK5CaNjpc7pYfVC1vWW3TgV5i08w1cZTQ
references:
- https://patchstack.com/database/wordpress/plugin/easy-pricing-tables/vulnerability/wordpress-pricing-tables-wordpress-plugin-easy-pricing-tables-plugin-3-2-5-reflected-cross-site-scripting-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-pricing-tables/pricing-tables-wordpress-plugin-easy-pricing-tables-325-reflected-cross-site-scripting
- https://wpscan.com/vulnerability/e78fcf41-20ae-4c3a-a722-c22295020ba2/
- https://nvd.nist.gov/vuln/detail/cve-2024-8323
- https://cert.kenet.or.ke/cve-2024-8323-wordpress-pricing-tables-stored-cross-site-scripting-xss
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-pricing-tables/easy-pricing-tables-320-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/easy-pricing-tables/vulnerability/wordpress-easy-pricing-tables-plugin-3-2-6-authenticated-contributor-stored-cross-site-scripting-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2024-8871
- https://vulners.com/attackerkb/AKB:2F4025A2-05AE-4F18-AEFD-A34DAFE26325
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-pricing-tables
- https://co.wordpress.org/plugins/easy-pricing-tables/
- https://wpscan.com/plugin/easy-pricing-tables/
---

# WordPress plugin Easy Pricing Tables 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pTLB6mwBk6DISlqJThes3HBAtYcUx_AAPH9eXU6aDkWkk374XEfjW2sN5IkejDYrjxcyqa1ogPNKxmK5CaNjpc7pYfVC1vWW3TgV5i08w1cZTQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Easy Pricing Tables 3.2.6版本及之前版本存在跨站脚本漏洞，该漏洞源于通过fontFamily属性可以进行存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/easy-pricing-tables/vulnerability/wordpress-pricing-tables-wordpress-plugin-easy-pricing-tables-plugin-3-2-5-reflected-cross-site-scripting-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-pricing-tables/pricing-tables-wordpress-plugin-easy-pricing-tables-325-reflected-cross-site-scripting
- https://wpscan.com/vulnerability/e78fcf41-20ae-4c3a-a722-c22295020ba2/
- https://nvd.nist.gov/vuln/detail/cve-2024-8323
- https://cert.kenet.or.ke/cve-2024-8323-wordpress-pricing-tables-stored-cross-site-scripting-xss
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-pricing-tables/easy-pricing-tables-320-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/easy-pricing-tables/vulnerability/wordpress-easy-pricing-tables-plugin-3-2-6-authenticated-contributor-stored-cross-site-scripting-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2024-8871
- https://vulners.com/attackerkb/AKB:2F4025A2-05AE-4F18-AEFD-A34DAFE26325
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-pricing-tables
- https://co.wordpress.org/plugins/easy-pricing-tables/
- https://wpscan.com/plugin/easy-pricing-tables/
