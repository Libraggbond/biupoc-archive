---
title: WordPress plugin WP Headmaster 跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IxSIUbFXNVJCRMlQZrz7sI8yncPTJkZkvCxucytTaOkbSHBsVoZO9XNUN3UdQa-KRiSqubQTQdU9_JOoYvZsK0Fm_PHjH1qmJ68HHw
references:
- https://patchstack.com/database/wordpress/plugin/wp-headmaster/vulnerability/wordpress-wp-headmaster-plugin-0-3-reflected-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/687c15e7-51f6-4287-aa86-090507a26ce7/
- https://nvd.nist.gov/vuln/detail/CVE-2025-22755
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-headmaster/wp-headmaster-03-reflected-cross-site-scripting
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-4676
- https://www.cve.org/CVERecord?id=CVE-2025-22755
- https://patchstack.com/database/Wordpress/Plugin/wp-headmaster/vulnerabilities
---

# WordPress plugin WP Headmaster 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IxSIUbFXNVJCRMlQZrz7sI8yncPTJkZkvCxucytTaOkbSHBsVoZO9XNUN3UdQa-KRiSqubQTQdU9_JOoYvZsK0Fm_PHjH1qmJ68HHw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP Headmaster 0.3版本及之前版本存在跨站脚本漏洞，该漏洞源于在网页生成期间输入中和不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/wp-headmaster/vulnerability/wordpress-wp-headmaster-plugin-0-3-reflected-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/687c15e7-51f6-4287-aa86-090507a26ce7/
- https://nvd.nist.gov/vuln/detail/CVE-2025-22755
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-headmaster/wp-headmaster-03-reflected-cross-site-scripting
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-4676
- https://www.cve.org/CVERecord?id=CVE-2025-22755
- https://patchstack.com/database/Wordpress/Plugin/wp-headmaster/vulnerabilities
