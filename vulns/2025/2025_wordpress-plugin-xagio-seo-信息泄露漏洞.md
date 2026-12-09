---
title: WordPress plugin Xagio SEO 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: wordpress
product: WordPress
published: '2025-08-29 21:24:11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bLumRDe494zwDSKYGXL7IMq8Dt5d-mBw8uGtZmDi_AwBeh-gVF4HBmM0txW9aTiqVje5_bQdYUHzPvSltZ5_X9fIWiop9ZMO
references:
- https://www.knowsafe.com/ti/info/0/1000156
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/xagio-seo/xagio-seo-7105-unauthenticated-sensitive-information-exposure-via-unprotected-back-up-files
- https://managed-wp.com/zh_cn/blogs/xagio-seo-backup-files-expose-sensitive-data-cve202413807-2025-08-28/
- https://cve.imfht.com/detail/CVE-2024-13807?lang=en
- https://cert.kenet.or.ke/cve-2024-13807-xagio-seo-plugin-wordpress-sensitive-information-exposure
- https://cve.imfht.com/product/Xagio%20SEO%20%E2%80%93%20AI%20Powered%20SEO
---

# WordPress plugin Xagio SEO 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bLumRDe494zwDSKYGXL7IMq8Dt5d-mBw8uGtZmDi_AwBeh-gVF4HBmM0txW9aTiqVje5_bQdYUHzPvSltZ5_X9fIWiop9ZMO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：WordPress
- **收录日期**：2025-08-29 21:24:11
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Xagio SEO 7.1.0.5及之前版本存在信息泄露漏洞，该漏洞源于备份功能文件名结构弱和目录保护不足，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/1000156
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/xagio-seo/xagio-seo-7105-unauthenticated-sensitive-information-exposure-via-unprotected-back-up-files
- https://managed-wp.com/zh_cn/blogs/xagio-seo-backup-files-expose-sensitive-data-cve202413807-2025-08-28/
- https://cve.imfht.com/detail/CVE-2024-13807?lang=en
- https://cert.kenet.or.ke/cve-2024-13807-xagio-seo-plugin-wordpress-sensitive-information-exposure
- https://cve.imfht.com/product/Xagio%20SEO%20%E2%80%93%20AI%20Powered%20SEO
