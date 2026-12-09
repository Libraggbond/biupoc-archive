---
title: WordPress plugin Cardealer 跨站请求伪造漏洞
cve: ''
severity: 高危
type: CSRF
vendor: wordpress
product: Cardealer
published: '2025-03-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fjRC4Zrp3k40sa8buwgsrJPzhjMn1fI6-uEcjRUEZoB2PAC5EEQTFr_3teDlK8qdij7m1vclh-HYAhta3kDcCJ4qkTlQO6jVzxGm5h4-
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-1687
- https://cve.imfht.com/detail/CVE-2025-1687
- https://www.cve.org/CVERecord?id=CVE-2025-1687
- https://cve.imfht.com/detail/CVE-2025-1681
- https://www.sentinelone.com/vulnerability-database/cve-2025-13764/
- https://nvd.nist.gov/vuln/detail/CVE-2025-13764
- https://cve.imfht.com/detail/CVE-2022-38716
- https://nvd.nist.gov/vuln/detail/CVE-2022-3879
- https://patchstack.com/database/wordpress/plugin/cardealer/vulnerability/wordpress-car-dealer-plugin-4-46-broken-access-control-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-cardealer
---

# WordPress plugin Cardealer 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fjRC4Zrp3k40sa8buwgsrJPzhjMn1fI6-uEcjRUEZoB2PAC5EEQTFr_3teDlK8qdij7m1vclh-HYAhta3kDcCJ4qkTlQO6jVzxGm5h4-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：CSRF
- **影响产品**：Cardealer
- **收录日期**：2025-03-03
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Cardealer 1.6.4及之前版本存在跨站请求伪造漏洞，该漏洞源于缺少nonce验证，可能导致跨站请求伪造。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-1687
- https://cve.imfht.com/detail/CVE-2025-1687
- https://www.cve.org/CVERecord?id=CVE-2025-1687
- https://cve.imfht.com/detail/CVE-2025-1681
- https://www.sentinelone.com/vulnerability-database/cve-2025-13764/
- https://nvd.nist.gov/vuln/detail/CVE-2025-13764
- https://cve.imfht.com/detail/CVE-2022-38716
- https://nvd.nist.gov/vuln/detail/CVE-2022-3879
- https://patchstack.com/database/wordpress/plugin/cardealer/vulnerability/wordpress-car-dealer-plugin-4-46-broken-access-control-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-cardealer
