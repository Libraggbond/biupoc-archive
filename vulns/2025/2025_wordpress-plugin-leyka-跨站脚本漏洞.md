---
title: WordPress plugin Leyka 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nLOq2iXYo-nBLQl5rVMCgEGhdLFj1Nk_DCCA9VOdYbJo3w73RnSLwyhoYHWlLI1qlIDGkjM37s9M95SkdyrSdSsQcFc
references:
- https://patchstack.com/database/wordpress/plugin/leyka/vulnerability/wordpress-leyka-plugin-3-31-8-cross-site-scripting-xss-vulnerability
- https://www.knowsafe.com/ti/info/0/993507
- https://wpscan.com/plugin/leyka/
- https://nvd.nist.gov/vuln/detail/CVE-2025-26766
- https://wpscan.com/vulnerability/de8a4e99-0a9e-4cd1-933f-c58463e0f388/
- https://cve.imfht.com/detail/CVE-2025-26766?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2023-27450
- https://patchstack.com/database/wordpress/plugin/leyka/vulnerability/wordpress-leyka-plugin-3-31-9-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/leyka/leyka-3302-reflected-cross-site-scripting
- https://wordpress.org/plugins/leyka/
---

# WordPress plugin Leyka 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nLOq2iXYo-nBLQl5rVMCgEGhdLFj1Nk_DCCA9VOdYbJo3w73RnSLwyhoYHWlLI1qlIDGkjM37s9M95SkdyrSdSsQcFc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-02-19
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Leyka 3.31.8版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/leyka/vulnerability/wordpress-leyka-plugin-3-31-8-cross-site-scripting-xss-vulnerability
- https://www.knowsafe.com/ti/info/0/993507
- https://wpscan.com/plugin/leyka/
- https://nvd.nist.gov/vuln/detail/CVE-2025-26766
- https://wpscan.com/vulnerability/de8a4e99-0a9e-4cd1-933f-c58463e0f388/
- https://cve.imfht.com/detail/CVE-2025-26766?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2023-27450
- https://patchstack.com/database/wordpress/plugin/leyka/vulnerability/wordpress-leyka-plugin-3-31-9-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/leyka/leyka-3302-reflected-cross-site-scripting
- https://wordpress.org/plugins/leyka/
