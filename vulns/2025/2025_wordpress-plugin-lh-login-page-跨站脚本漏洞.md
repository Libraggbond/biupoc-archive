---
title: WordPress plugin LH Login Page 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Gin
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kREl5WFcMpIPFT8g27d-q3itOSDxrNB9FA7aZDIc2_vb9goMXzIX-dnWBnHfdXYuWxNLm4BLWgQLg-QL3pz_BFJ0lvWL-TH1
references:
- https://patchstack.com/database/wordpress/plugin/lh-login-page/vulnerability/wordpress-lh-login-page-plugin-2-14-reflected-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-23547
- https://www.sentinelone.com/vulnerability-database/cve-2025-23547/
- https://cve.imfht.com/detail/CVE-2025-23547
- https://www.nsfocus.net/vulndb/128655
- https://vuldb.com/vuln/292195
- https://cve.org/CVERecord?id=CVE-2025-23547
- https://really-simple-ssl.com/vulnerability/4280d3d2-8201-49ec-95e7-2f9171e99191/
---

# WordPress plugin LH Login Page 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kREl5WFcMpIPFT8g27d-q3itOSDxrNB9FA7aZDIc2_vb9goMXzIX-dnWBnHfdXYuWxNLm4BLWgQLg-QL3pz_BFJ0lvWL-TH1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Gin
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin LH Login Page 2.14版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/lh-login-page/vulnerability/wordpress-lh-login-page-plugin-2-14-reflected-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-23547
- https://www.sentinelone.com/vulnerability-database/cve-2025-23547/
- https://cve.imfht.com/detail/CVE-2025-23547
- https://www.nsfocus.net/vulndb/128655
- https://vuldb.com/vuln/292195
- https://cve.org/CVERecord?id=CVE-2025-23547
- https://really-simple-ssl.com/vulnerability/4280d3d2-8201-49ec-95e7-2f9171e99191/
