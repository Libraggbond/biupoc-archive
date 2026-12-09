---
title: WordPress plugin WPVN 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-04-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xB5eKil5i7wmNTiS5v1xpH5TEkEjSOA9yfCpYxp1znKy63bS64m-oNDaqxqMXWqrhSOMP-7cTSAlN3_2lOAOXmgjsekfL7hL2g
references:
- https://patchstack.com/database/wordpress/plugin/wpvn-username-changer/vulnerability/wordpress-wpvn-0-7-8-cross-site-request-forgery-csrf-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wpvn-username-changer/wpvn-078-cross-site-request-forgery
- https://nvd.nist.gov/vuln/detail/CVE-2025-46462
- https://cve.imfht.com/product/WPVN?lang=en
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wpvn-username-changer
- https://seguridadwp.es/vulnerabilidades-wp/2025/04/wpvn-username-changer-wpvn-0-7-8-cross-site-request-forgery-cve-2025-46462-78fd2-78fd2280
---

# WordPress plugin WPVN 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xB5eKil5i7wmNTiS5v1xpH5TEkEjSOA9yfCpYxp1znKy63bS64m-oNDaqxqMXWqrhSOMP-7cTSAlN3_2lOAOXmgjsekfL7hL2g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-04-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WPVN 0.7.8及之前版本存在跨站请求伪造漏洞，该漏洞源于容易受到跨站请求伪造攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/wpvn-username-changer/vulnerability/wordpress-wpvn-0-7-8-cross-site-request-forgery-csrf-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wpvn-username-changer/wpvn-078-cross-site-request-forgery
- https://nvd.nist.gov/vuln/detail/CVE-2025-46462
- https://cve.imfht.com/product/WPVN?lang=en
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wpvn-username-changer
- https://seguridadwp.es/vulnerabilidades-wp/2025/04/wpvn-username-changer-wpvn-0-7-8-cross-site-request-forgery-cve-2025-46462-78fd2-78fd2280
