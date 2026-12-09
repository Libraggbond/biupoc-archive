---
title: WordPress plugin Events Addon for Elementor 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress plugin Events Addon for Elementor
published: '2025-09-02 00:04:49'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GeI8tcI_qPEfp6m00_wEF2aqqueBsDbgHBxNz8OYJiMV-KRYKPHQ1R2YLAKtEzSHws3gOfB-s6y_aq-CJ8rV7ffAX8o1ktTP666B1gZB_Sh_VVFRmA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-49264
- https://patchstack.com/database/wordpress/plugin/events-addon-for-elementor/vulnerability/wordpress-events-addon-for-elementor-plugin-2-2-2-cross-site-scripting-xss-vulnerability
- https://wpscan.com/plugin/events-addon-for-elementor/
- https://cvefeed.io/vuln/detail/CVE-2025-8150
- https://www.cve.org/CVERecord?id=CVE-2024-54315
- https://cve.imfht.com/detail/CVE-2024-49264
---

# WordPress plugin Events Addon for Elementor 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GeI8tcI_qPEfp6m00_wEF2aqqueBsDbgHBxNz8OYJiMV-KRYKPHQ1R2YLAKtEzSHws3gOfB-s6y_aq-CJ8rV7ffAX8o1ktTP666B1gZB_Sh_VVFRmA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress plugin Events Addon for Elementor
- **收录日期**：2025-09-02 00:04:49
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Events Addon for Elementor 2.2.9及之前版本存在跨站脚本漏洞，该漏洞源于输入清理和转义不足，可能导致存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-49264
- https://patchstack.com/database/wordpress/plugin/events-addon-for-elementor/vulnerability/wordpress-events-addon-for-elementor-plugin-2-2-2-cross-site-scripting-xss-vulnerability
- https://wpscan.com/plugin/events-addon-for-elementor/
- https://cvefeed.io/vuln/detail/CVE-2025-8150
- https://www.cve.org/CVERecord?id=CVE-2024-54315
- https://cve.imfht.com/detail/CVE-2024-49264
