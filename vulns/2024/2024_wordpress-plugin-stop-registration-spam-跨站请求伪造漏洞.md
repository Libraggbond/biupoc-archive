---
title: WordPress plugin Stop Registration Spam 跨站请求伪造漏洞
cve: ''
severity: 高危
type: CSRF
vendor: wordpress
product: Stop Registration Spam
published: '2024-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bxH7WXGR5kEpAyNQfpnZEetZ8vii6ENExqhkmAYf7bijRoBFp-PGMLuV9fei0RsBCPPbqLbHOflFAVv4dgFI17yX4DDD-P8QPVYxe_cXpvwDVyoW_BI5bn0
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/stop-registration-spam/stop-registration-spam-123-cross-site-request-forgery-to-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/stop-registration-spam/vulnerability/wordpress-stop-registration-spam-plugin-1-23-csrf-to-stored-xss-vulnerability
- https://github.com/advisories/GHSA-7p6w-859w-82fp
- https://cve.imfht.com/detail/CVE-2024-12219
- https://www.nsfocus.net/vulndb/113801
- https://cve.imfht.com/detail/CVE-2024-56017
- https://nvd.nist.gov/vuln/detail/CVE-2024-56017
- https://github.com/advisories/ghsa-8w8w-88r2-6w5q
- https://www.cve.org/CVERecord?id=CVE-2024-12219
---

# WordPress plugin Stop Registration Spam 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bxH7WXGR5kEpAyNQfpnZEetZ8vii6ENExqhkmAYf7bijRoBFp-PGMLuV9fei0RsBCPPbqLbHOflFAVv4dgFI17yX4DDD-P8QPVYxe_cXpvwDVyoW_BI5bn0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：CSRF
- **影响产品**：Stop Registration Spam
- **收录日期**：2024-12-19
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Stop Registration Spam 1.23版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/stop-registration-spam/stop-registration-spam-123-cross-site-request-forgery-to-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/stop-registration-spam/vulnerability/wordpress-stop-registration-spam-plugin-1-23-csrf-to-stored-xss-vulnerability
- https://github.com/advisories/GHSA-7p6w-859w-82fp
- https://cve.imfht.com/detail/CVE-2024-12219
- https://www.nsfocus.net/vulndb/113801
- https://cve.imfht.com/detail/CVE-2024-56017
- https://nvd.nist.gov/vuln/detail/CVE-2024-56017
- https://github.com/advisories/ghsa-8w8w-88r2-6w5q
- https://www.cve.org/CVERecord?id=CVE-2024-12219
