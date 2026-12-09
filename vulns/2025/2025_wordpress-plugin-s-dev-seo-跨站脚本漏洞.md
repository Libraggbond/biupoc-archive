---
title: WordPress plugin S-DEV SEO 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: S-DEV SEO
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HK2ylv67z1bZdeCDpAT6rXCUrkNjwjFTXe6kbAJXDZJOpqvb78EYPPMo1KjtfBhVibF-n7lW7VuiKkyzPWFVn9Zm_pMRG6pt
references:
- https://patchstack.com/database/wordpress/plugin/s-dev-seo/vulnerability/wordpress-s-dev-seo-plugin-1-88-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/s-dev-seo/s-dev-seo-188-authenticated-contributor-stored-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2025-22744
- https://cve.imfht.com/detail/CVE-2025-22744
- https://security-tracker.debian.org/tracker/CVE-2025-22744
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/s-dev-seo
- https://www.liquidweb.com/blog/wordpress-vulnerability-report-january-22-2025/
---

# WordPress plugin S-DEV SEO 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HK2ylv67z1bZdeCDpAT6rXCUrkNjwjFTXe6kbAJXDZJOpqvb78EYPPMo1KjtfBhVibF-n7lW7VuiKkyzPWFVn9Zm_pMRG6pt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：S-DEV SEO
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin S-DEV SEO 1.88版本及之前版本存在跨站脚本漏洞，该漏洞源于在网页生成期间输入中和不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/s-dev-seo/vulnerability/wordpress-s-dev-seo-plugin-1-88-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/s-dev-seo/s-dev-seo-188-authenticated-contributor-stored-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2025-22744
- https://cve.imfht.com/detail/CVE-2025-22744
- https://security-tracker.debian.org/tracker/CVE-2025-22744
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/s-dev-seo
- https://www.liquidweb.com/blog/wordpress-vulnerability-report-january-22-2025/
