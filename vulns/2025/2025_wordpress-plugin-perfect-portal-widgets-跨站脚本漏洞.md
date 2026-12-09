---
title: WordPress plugin Perfect Portal Widgets 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Perfect Portal Widgets
published: '2025-01-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D9-cYoEkR8DpLsw6vE8jewiAtB1xijjVlkKqyWFbAxGyF7Ov7azPl-0ZOLbLCO-GMxMJQw5H6Zn6WfbmHRn6CvkG2F2UI0NJahwHOq-dPGfmMdqPrg
references:
- https://cve.imfht.com/detail/CVE-2024-12527
- https://www.nsfocus.net/vulndb/112841
- https://cve.imfht.com/product/Perfect%20Portal%20Widgets
- https://nvd.nist.gov/vuln/detail/CVE-2024-12527
- https://github.com/advisories/GHSA-rf3w-f826-mq92
- https://www.cvelogic.com/cve/CVE-2024-12527
- https://cert.kenet.or.ke/cve-2024-12527-wordpress-perfect-portal-widgets-stored-cross-site-scripting
- https://hackhalt.com/threat/cve-2024-12527/
- https://really-simple-ssl.com/vulnerability/518ef25f-adb5-4b53-966f-2f60242af190/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/perfect-portal-widgets
---

# WordPress plugin Perfect Portal Widgets 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D9-cYoEkR8DpLsw6vE8jewiAtB1xijjVlkKqyWFbAxGyF7Ov7azPl-0ZOLbLCO-GMxMJQw5H6Zn6WfbmHRn6CvkG2F2UI0NJahwHOq-dPGfmMdqPrg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Perfect Portal Widgets
- **收录日期**：2025-01-13
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Perfect Portal Widgets 3.0.3版本及之前版本存在跨站脚本漏洞，该漏洞源于perfect_portal_intake_form函数对用户提供的属性的输入清理和输出转义不足，导致存储型跨站脚本问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2024-12527
- https://www.nsfocus.net/vulndb/112841
- https://cve.imfht.com/product/Perfect%20Portal%20Widgets
- https://nvd.nist.gov/vuln/detail/CVE-2024-12527
- https://github.com/advisories/GHSA-rf3w-f826-mq92
- https://www.cvelogic.com/cve/CVE-2024-12527
- https://cert.kenet.or.ke/cve-2024-12527-wordpress-perfect-portal-widgets-stored-cross-site-scripting
- https://hackhalt.com/threat/cve-2024-12527/
- https://really-simple-ssl.com/vulnerability/518ef25f-adb5-4b53-966f-2f60242af190/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/perfect-portal-widgets
