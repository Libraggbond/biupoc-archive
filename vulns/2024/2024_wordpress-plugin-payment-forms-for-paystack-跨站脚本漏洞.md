---
title: WordPress Plugin Payment Forms for Paystack 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HDLuzzP3DCyGYEPImlRONnefaKzut_vip6tBCniiPeCV61Ap0VldzG5wzYUX-S69ZheWn75OJqm7urpkCVoHG2Rt-FBVUEY4wLpLZx0HZU9SRrZawbE
references:
- https://wpscan.com/vulnerability/54a72339-0ff6-41b5-87d9-61a186d18282/
- https://nvd.nist.gov/vuln/detail/CVE-2024-10894
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/payment-forms-for-paystack/payment-forms-for-paystack-402-authenticated-contributor-stored-cross-site-scripting
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2024-10894
- https://patchstack.com/database/wordpress/plugin/payment-forms-for-paystack/vulnerability/wordpress-payment-forms-for-paystack-plugin-3-4-1-cross-site-scripting-xss-vulnerability
- https://github.com/advisories/GHSA-5mvj-hh4x-ppmx
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/payment-forms-for-paystack/payment-forms-for-paystack-401-authenticated-administrator-sql-injection
- https://cn.wordpress.org/plugins/payment-forms-for-paystack/
- https://wpscan.com/plugin/payment-forms-for-paystack/
- https://cve.imfht.com/detail/CVE-2024-10894
---

# WordPress Plugin Payment Forms for Paystack 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HDLuzzP3DCyGYEPImlRONnefaKzut_vip6tBCniiPeCV61Ap0VldzG5wzYUX-S69ZheWn75OJqm7urpkCVoHG2Rt-FBVUEY4wLpLZx0HZU9SRrZawbE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-02-09
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress Plugin Payment Forms for Paystack 3.4.1 版本及之前版本存在跨站脚本漏洞，该漏洞源于对用户提供的属性的输入清理和输出转义不足，导致可以通过插件的某些属性进行存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/54a72339-0ff6-41b5-87d9-61a186d18282/
- https://nvd.nist.gov/vuln/detail/CVE-2024-10894
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/payment-forms-for-paystack/payment-forms-for-paystack-402-authenticated-contributor-stored-cross-site-scripting
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2024-10894
- https://patchstack.com/database/wordpress/plugin/payment-forms-for-paystack/vulnerability/wordpress-payment-forms-for-paystack-plugin-3-4-1-cross-site-scripting-xss-vulnerability
- https://github.com/advisories/GHSA-5mvj-hh4x-ppmx
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/payment-forms-for-paystack/payment-forms-for-paystack-401-authenticated-administrator-sql-injection
- https://cn.wordpress.org/plugins/payment-forms-for-paystack/
- https://wpscan.com/plugin/payment-forms-for-paystack/
- https://cve.imfht.com/detail/CVE-2024-10894
