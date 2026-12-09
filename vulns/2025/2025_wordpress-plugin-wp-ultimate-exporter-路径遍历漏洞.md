---
title: WordPress plugin WP Ultimate Exporter 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ojUN8G6P1yFpyfObW6Kj0XZsHtNcDxJlJ-vb3cId5IT3trni5SaBNp_vCbYN1jtMfIp2e9vYs3VJqYKOgppFC3kdgQQfIXnWzehIJdC43tpM
references:
- https://www.cve.org/CVERecord?id=CVE-2025-24611
- https://cve.imfht.com/detail/CVE-2025-24611
- https://cve.imfht.com/detail/CVE-2025-24611?lang=en
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-ultimate-exporter/wp-ultimate-exporter-29-authenticated-admin-arbitrary-file-read
- https://cve.imfht.com/product/WP%20Ultimate%20Exporter
---

# WordPress plugin WP Ultimate Exporter 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ojUN8G6P1yFpyfObW6Kj0XZsHtNcDxJlJ-vb3cId5IT3trni5SaBNp_vCbYN1jtMfIp2e9vYs3VJqYKOgppFC3kdgQQfIXnWzehIJdC43tpM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP Ultimate Exporter 2.9版本及之前版本存在路径遍历漏洞，该漏洞源于将路径名不正确地限制在受限目录中，导致路径遍历漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cve.org/CVERecord?id=CVE-2025-24611
- https://cve.imfht.com/detail/CVE-2025-24611
- https://cve.imfht.com/detail/CVE-2025-24611?lang=en
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-ultimate-exporter/wp-ultimate-exporter-29-authenticated-admin-arbitrary-file-read
- https://cve.imfht.com/product/WP%20Ultimate%20Exporter
