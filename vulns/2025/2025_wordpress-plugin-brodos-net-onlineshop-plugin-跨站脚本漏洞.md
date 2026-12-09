---
title: WordPress plugin brodos.net Onlineshop Plugin 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: SHOP++
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-PTTe9N8GKw-KZvRRs273-UYAKM8AoqinZWwegMMYv7fCuyW86xuqSAJE2GbfPHxsH0rVYDQXoNfMGOks8yYos-s_t4q8d49lGc8PnpGXjDVxCBTZGE
references:
- https://wpscan.com/vulnerability/fcfb74cc-6e27-4c2b-aa3e-26f8077b705b/
- https://nvd.nist.gov/vuln/detail/CVE-2024-12529
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/brodos-net-onlineshop/brodosnet-onlineshop-plugin-202-authenticated-contributor-stored-cross-site-scripting
- https://www.knowsafe.com/ti/info/0/993149
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2024-12529
- https://vulnerability.circl.lu/search?vendor=brodosnet&product=brodos.net+Onlineshop+Plugin
- https://solidwp.com/blog/wordpress-vulnerability-report-january-29-2025/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/brodos-net-onlineshop
---

# WordPress plugin brodos.net Onlineshop Plugin 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-PTTe9N8GKw-KZvRRs273-UYAKM8AoqinZWwegMMYv7fCuyW86xuqSAJE2GbfPHxsH0rVYDQXoNfMGOks8yYos-s_t4q8d49lGc8PnpGXjDVxCBTZGE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：SHOP++
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin brodos.net Onlineshop Plugin 2.0.2版本及之前版本存在跨站脚本漏洞，该漏洞源于BrodosCategory函数包含一个存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/fcfb74cc-6e27-4c2b-aa3e-26f8077b705b/
- https://nvd.nist.gov/vuln/detail/CVE-2024-12529
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/brodos-net-onlineshop/brodosnet-onlineshop-plugin-202-authenticated-contributor-stored-cross-site-scripting
- https://www.knowsafe.com/ti/info/0/993149
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2024-12529
- https://vulnerability.circl.lu/search?vendor=brodosnet&product=brodos.net+Onlineshop+Plugin
- https://solidwp.com/blog/wordpress-vulnerability-report-january-29-2025/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/brodos-net-onlineshop
