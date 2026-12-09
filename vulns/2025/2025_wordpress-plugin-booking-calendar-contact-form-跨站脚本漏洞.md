---
title: WordPress plugin Booking Calendar Contact Form 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Booking Calendar Contact Form
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NpPQaS-yVs4giyfDBcydJbKnXK26K0zSUc813hWXPfeZ80p2_5tRFGsaRZgNLo6DqFFAfU02FYEjQRiX8SvxWDArOEzGMhkEBSYkOBsakoQDgc-cVoDySuhb304
references:
- https://patchstack.com/database/wordpress/plugin/booking-calendar-contact-form/vulnerability/wordpress-booking-calendar-contact-form-1-2-58-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-48231
- https://patchstack.com/database/wordpress/plugin/booking-calendar-contact-form/vulnerability/wordpress-booking-calendar-contact-form-plugin-1-2-55-stored-cross-site-scripting-xss-vulnerability
- https://www.exploit-db.com/exploits/39341
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-booking-calendar-contact-form-multiple-vulnerabilities-1-0-23/
- https://www.exploit-db.com/exploits/39423
- https://wpscan.com/vulnerability/e970a9aa-4202-463c-92ae-6e20562d9d0a/
- https://www.knowsafe.com/ti/info/0/1000154
- https://cve.imfht.com/detail/CVE-2026-25435
- https://www.cve.org/CVERecord?id=CVE-2025-48231
---

# WordPress plugin Booking Calendar Contact Form 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NpPQaS-yVs4giyfDBcydJbKnXK26K0zSUc813hWXPfeZ80p2_5tRFGsaRZgNLo6DqFFAfU02FYEjQRiX8SvxWDArOEzGMhkEBSYkOBsakoQDgc-cVoDySuhb304) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Booking Calendar Contact Form
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Booking Calendar Contact Form 1.2.55版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/booking-calendar-contact-form/vulnerability/wordpress-booking-calendar-contact-form-1-2-58-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-48231
- https://patchstack.com/database/wordpress/plugin/booking-calendar-contact-form/vulnerability/wordpress-booking-calendar-contact-form-plugin-1-2-55-stored-cross-site-scripting-xss-vulnerability
- https://www.exploit-db.com/exploits/39341
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-booking-calendar-contact-form-multiple-vulnerabilities-1-0-23/
- https://www.exploit-db.com/exploits/39423
- https://wpscan.com/vulnerability/e970a9aa-4202-463c-92ae-6e20562d9d0a/
- https://www.knowsafe.com/ti/info/0/1000154
- https://cve.imfht.com/detail/CVE-2026-25435
- https://www.cve.org/CVERecord?id=CVE-2025-48231
