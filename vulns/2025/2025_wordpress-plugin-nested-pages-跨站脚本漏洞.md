---
title: WordPress plugin Nested Pages 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dQ_RxXWVX0mChzRSCfRYXoq32t2pILK4k0FuueHoY0MQGdU5AVrjQwgZ_19-UQemcAdyyV5KSMZsxcTaHQNjyMog7Xz8JccdZm62
references:
- https://cve.imfht.com/detail/CVE-2025-24579
- https://zone.ci/aliyun/ali_nvd/303621.html
- https://www.knowsafe.com/ti/info/0/994713
- https://wpscan.com/vulnerability/68e3cd1d-e2f1-433e-9762-68f4cc923be0/
- https://patchstack.com/database/wordpress/plugin/wp-nested-pages/vulnerability/wordpress-nested-pages-plugin-3-2-9-cross-site-scripting-xss-vulnerability
- https://wpscan.com/plugin/wp-nested-pages/
- https://nvd.nist.gov/vuln/detail/CVE-2025-24579
- https://research.cleantalk.org/cve-2025-0718/
- https://wpscan.com/vulnerability/3dd41ecb-d0dc-4c23-9e5b-b1f7fbaaddfd/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-nested-pages/nested-pages-326-authenticated-administrator-stored-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2025-0718?lang=en
- https://www.cvedetails.com/cve/CVE-2025-0718/
- https://wordpress.org/support/topic/the-plugin-nested-pages-has-a-security-vulnerability/
---

# WordPress plugin Nested Pages 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dQ_RxXWVX0mChzRSCfRYXoq32t2pILK4k0FuueHoY0MQGdU5AVrjQwgZ_19-UQemcAdyyV5KSMZsxcTaHQNjyMog7Xz8JccdZm62) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Nested Pages 3.2.9版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-24579
- https://zone.ci/aliyun/ali_nvd/303621.html
- https://www.knowsafe.com/ti/info/0/994713
- https://wpscan.com/vulnerability/68e3cd1d-e2f1-433e-9762-68f4cc923be0/
- https://patchstack.com/database/wordpress/plugin/wp-nested-pages/vulnerability/wordpress-nested-pages-plugin-3-2-9-cross-site-scripting-xss-vulnerability
- https://wpscan.com/plugin/wp-nested-pages/
- https://nvd.nist.gov/vuln/detail/CVE-2025-24579
- https://research.cleantalk.org/cve-2025-0718/
- https://wpscan.com/vulnerability/3dd41ecb-d0dc-4c23-9e5b-b1f7fbaaddfd/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-nested-pages/nested-pages-326-authenticated-administrator-stored-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2025-0718?lang=en
- https://www.cvedetails.com/cve/CVE-2025-0718/
- https://wordpress.org/support/topic/the-plugin-nested-pages-has-a-security-vulnerability/
