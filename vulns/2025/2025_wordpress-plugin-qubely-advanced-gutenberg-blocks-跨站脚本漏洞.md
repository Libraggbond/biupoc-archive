---
title: WordPress plugin Qubely – Advanced Gutenberg Blocks 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Qubely Advanced Gutenberg Blocks
published: '2025-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jT2XaYyXhUv-nhdCe4yfQRYGrfCAgmlF-w6uQIiG1f-z54W56SnNX7qCj2MDRKzEYIq0f5sQmPJ4cXj3uQsB9o6daaosAt1AuF0Ik3Jf4XT5rgy-2CRhnhC-BUfWSlzXLq5y
references:
- https://patchstack.com/database/wordpress/plugin/qubely/vulnerability/wordpress-qubely-advanced-gutenberg-blocks-plugin-1-8-12-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-26767
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/qubely/qubely-advanced-gutenberg-blocks-1812-authenticated-contributor-stored-cross-site-scripting-via-align-and-uniqueid
- https://cve.imfht.com/detail/CVE-2025-26767
- https://github.com/advisories/GHSA-m8hc-hmrj-mf93
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/qubely
- https://wpscan.com/plugin/qubely/
- https://avd.aliyun.com/detail?id=AVD-2023-22713
---

# WordPress plugin Qubely – Advanced Gutenberg Blocks 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jT2XaYyXhUv-nhdCe4yfQRYGrfCAgmlF-w6uQIiG1f-z54W56SnNX7qCj2MDRKzEYIq0f5sQmPJ4cXj3uQsB9o6daaosAt1AuF0Ik3Jf4XT5rgy-2CRhnhC-BUfWSlzXLq5y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Qubely Advanced Gutenberg Blocks
- **收录日期**：2025-02-19
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Qubely – Advanced Gutenberg Blocks 1.8.12版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/qubely/vulnerability/wordpress-qubely-advanced-gutenberg-blocks-plugin-1-8-12-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-26767
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/qubely/qubely-advanced-gutenberg-blocks-1812-authenticated-contributor-stored-cross-site-scripting-via-align-and-uniqueid
- https://cve.imfht.com/detail/CVE-2025-26767
- https://github.com/advisories/GHSA-m8hc-hmrj-mf93
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/qubely
- https://wpscan.com/plugin/qubely/
- https://avd.aliyun.com/detail?id=AVD-2023-22713
