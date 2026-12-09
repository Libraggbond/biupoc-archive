---
title: WordPress plugin Membership Plugin – Restrict Content 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: wordpress
product: Gin
published: '2025-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/E5Wu2FpkgXdQYxdNdyhMfrF1X3-fwmUuaXyNTLN6K1IJXsiDCf_TmABDWTxP9OwwSNB3xc4aCTtZQjD82cp2DcGovZA0706AB6UbgZ8So3qKI6wfcmBFZMVt2yC5sU2X
references:
- https://www.knowsafe.com/ti/info/0/993174
- https://wpscan.com/vulnerability/2d109725-887d-4db5-ab84-bc0d974b4671/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/restrict-content/membership-plugin-restrict-content-3213-unauthenticated-content-restriction-bypass-to-sensitive-information-exposure
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/restrict-content/membership-plugin-restrict-content-3216-missing-authentication-to-insecure-direct-object-reference-and-sensitive-information-exposure
- https://almcorp.com/blog/wordpress-membership-plugin-stripe-vulnerability-2026/
- https://www.searchenginejournal.com/wordpress-membership-plugin-flaw-exposes-sensitive-stripe-data/565124/
- https://stack.chaitin.com/poc/detail/4280
---

# WordPress plugin Membership Plugin – Restrict Content 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E5Wu2FpkgXdQYxdNdyhMfrF1X3-fwmUuaXyNTLN6K1IJXsiDCf_TmABDWTxP9OwwSNB3xc4aCTtZQjD82cp2DcGovZA0706AB6UbgZ8So3qKI6wfcmBFZMVt2yC5sU2X) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Gin
- **收录日期**：2025-01-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Membership Plugin – Restrict Content 3.2.13及之前版本存在信息泄露漏洞，该漏洞源于核心搜索功能未对搜索结果中的内容访问权限进行严格限制，导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/993174
- https://wpscan.com/vulnerability/2d109725-887d-4db5-ab84-bc0d974b4671/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/restrict-content/membership-plugin-restrict-content-3213-unauthenticated-content-restriction-bypass-to-sensitive-information-exposure
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/restrict-content/membership-plugin-restrict-content-3216-missing-authentication-to-insecure-direct-object-reference-and-sensitive-information-exposure
- https://almcorp.com/blog/wordpress-membership-plugin-stripe-vulnerability-2026/
- https://www.searchenginejournal.com/wordpress-membership-plugin-flaw-exposes-sensitive-stripe-data/565124/
- https://stack.chaitin.com/poc/detail/4280
