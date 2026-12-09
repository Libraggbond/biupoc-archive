---
title: WordPress plugin Contact Form Email 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Contact Form Email
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4mJqHU-upwltDTVdfAFcvCRgshqCdJBVUFVrvkHrI1jfsxIJx-FxEg3DBXFO0G-i3We4l8E423vXk2sku-3ma6jfovoTohNcxR7fhSyAbPxP
references:
- https://avd.aliyun.com/detail?id=AVD-2025-24727
- https://www.exploit-db.com/exploits/50524
- https://patchstack.com/database/Wordpress/Plugin/contact-form-to-email/vulnerability/wordpress-contact-form-to-email-plugin-1-3-52-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/8ad824a6-2d49-4f02-8252-393c59aa9705/
- https://security.zone.ci/aliyun/ali_nonvd/243625.html
- https://www.vulncheck.com/advisories/wordpress-contact-form-to-email-stored-xss
- https://security-consulting.icu/blog/2019/02/wordpress-contact-form-email-xss-csrf/
- https://www.securify.nl/advisory/cross-site-scripting-in-contact-form-to-email-wordpress-plugin/
- https://www.cve.org/CVERecord?id=CVE-2025-24727
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-contact-form-email-cross-site-scripting-1-1-87/
---

# WordPress plugin Contact Form Email 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4mJqHU-upwltDTVdfAFcvCRgshqCdJBVUFVrvkHrI1jfsxIJx-FxEg3DBXFO0G-i3We4l8E423vXk2sku-3ma6jfovoTohNcxR7fhSyAbPxP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Contact Form Email
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Contact Form Email 1.3.52版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-24727
- https://www.exploit-db.com/exploits/50524
- https://patchstack.com/database/Wordpress/Plugin/contact-form-to-email/vulnerability/wordpress-contact-form-to-email-plugin-1-3-52-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/8ad824a6-2d49-4f02-8252-393c59aa9705/
- https://security.zone.ci/aliyun/ali_nonvd/243625.html
- https://www.vulncheck.com/advisories/wordpress-contact-form-to-email-stored-xss
- https://security-consulting.icu/blog/2019/02/wordpress-contact-form-email-xss-csrf/
- https://www.securify.nl/advisory/cross-site-scripting-in-contact-form-to-email-wordpress-plugin/
- https://www.cve.org/CVERecord?id=CVE-2025-24727
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-contact-form-email-cross-site-scripting-1-1-87/
