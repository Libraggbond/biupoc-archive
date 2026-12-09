---
title: WordPress plugin Sticky Buttons 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: Sticky Buttons
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oqtxq4JQw2HYHTMmyPNBgy7FOzdc5pfWnr-IhTsPHEDynC141J9u421AJVJ4d0vJxAxqK-8qVBoEALV6xsI4Wzz_PRBLZZT90-hbhJNbh5avGUo
references:
- https://wpscan.com/vulnerability/843bdcb1-b44d-4c38-b413-334831d8fda0/
- https://patchstack.com/database/Wordpress/Plugin/sticky-buttons/vulnerability/wordpress-sticky-buttons-plugin-4-1-1-cross-site-request-forgery-csrf-to-settings-change-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-24720
- https://wpscan.com/vulnerability/bf540242-5306-4c94-ad50-782d0d5b127f/
- https://cve.imfht.com/detail/CVE-2025-24720?lang=en
- https://www.cve.org/CVERecord?id=CVE-2025-24720
- https://atomicedge.io/cve-proof/cve-2025-14465-sticky-action-buttons-version-1-1-medium-vulnerability-proof-of-concept/
---

# WordPress plugin Sticky Buttons 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oqtxq4JQw2HYHTMmyPNBgy7FOzdc5pfWnr-IhTsPHEDynC141J9u421AJVJ4d0vJxAxqK-8qVBoEALV6xsI4Wzz_PRBLZZT90-hbhJNbh5avGUo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：Sticky Buttons
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Sticky Buttons 4.1.1版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造 (CSRF) 漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/843bdcb1-b44d-4c38-b413-334831d8fda0/
- https://patchstack.com/database/Wordpress/Plugin/sticky-buttons/vulnerability/wordpress-sticky-buttons-plugin-4-1-1-cross-site-request-forgery-csrf-to-settings-change-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-24720
- https://wpscan.com/vulnerability/bf540242-5306-4c94-ad50-782d0d5b127f/
- https://cve.imfht.com/detail/CVE-2025-24720?lang=en
- https://www.cve.org/CVERecord?id=CVE-2025-24720
- https://atomicedge.io/cve-proof/cve-2025-14465-sticky-action-buttons-version-1-1-medium-vulnerability-proof-of-concept/
