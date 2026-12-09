---
title: WordPress plugin Password Protect Plugin for WordPress 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5uBxoeZhvbQcg3t29bYgweHq-RpSFJOXSBQDhYfTqrucJkMrxkm364GgDrN2fvkYNOo9yduQa25lll7pWcwZHTvXva44aNIEZcE14wIwR1WIX49LbpOJuoD8k4Dl
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/password-protect-plugin-for-wordpress/password-protect-plugin-for-wordpress-0810-cross-site-request-forgery-to-stored-cross-site-scripting
- https://www.sentinelone.com/vulnerability-database/cve-2025-23435/
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-4878
- https://patchstack.com/database/wordpress/plugin/password-protect-plugin-for-wordpress/vulnerability/wordpress-password-protect-plugin-for-wordpress-plugin-0-8-1-0-csrf-to-stored-xss-vulnerability
- https://hackhalt.com/threat/cve-2025-23435/
- https://devhub.checkmarx.com/cve-details/cve-2025-23435/
- https://access.redhat.com/security/cve/cve-2025-23435
---

# WordPress plugin Password Protect Plugin for WordPress 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5uBxoeZhvbQcg3t29bYgweHq-RpSFJOXSBQDhYfTqrucJkMrxkm364GgDrN2fvkYNOo9yduQa25lll7pWcwZHTvXva44aNIEZcE14wIwR1WIX49LbpOJuoD8k4Dl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Password Protect Plugin for WordPress 0.8.1.0版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/password-protect-plugin-for-wordpress/password-protect-plugin-for-wordpress-0810-cross-site-request-forgery-to-stored-cross-site-scripting
- https://www.sentinelone.com/vulnerability-database/cve-2025-23435/
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-4878
- https://patchstack.com/database/wordpress/plugin/password-protect-plugin-for-wordpress/vulnerability/wordpress-password-protect-plugin-for-wordpress-plugin-0-8-1-0-csrf-to-stored-xss-vulnerability
- https://hackhalt.com/threat/cve-2025-23435/
- https://devhub.checkmarx.com/cve-details/cve-2025-23435/
- https://access.redhat.com/security/cve/cve-2025-23435
