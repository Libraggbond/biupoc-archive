---
title: WordPress plugin WP VR 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yDUjtHXYhHCHIMiW9f_nGHTdVoeuEB46ubOrS5OGCXnII7feuWrvvLCSvDK3N3BoqHUEOjWeJNQ_E2FtVliOU0_3AL0
references:
- https://zone.ci/aliyun/ali_nvd/33856.html
- https://patchstack.com/database/wordpress/plugin/wpvr/vulnerability/wordpress-wp-vr-plugin-8-5-14-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-62885
- https://wpscan.com/vulnerability/0efe2ddc-3098-4f6d-81ee-1c9702cc7b43/
- https://www.cve.org/CVERecord?id=CVE-2025-62885
- https://www.rapid7.com/db/vulnerabilities/wpvr-plugin-cve-2025-24730/
- https://www.cvedetails.com/cve/CVE-2023-1413/
- https://wordpress.org/support/topic/wordfence-alert-potential-vulnerability-wp-vr-versions-up-to-8-5-43/
---

# WordPress plugin WP VR 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yDUjtHXYhHCHIMiW9f_nGHTdVoeuEB46ubOrS5OGCXnII7feuWrvvLCSvDK3N3BoqHUEOjWeJNQ_E2FtVliOU0_3AL0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP VR 8.5.14版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/33856.html
- https://patchstack.com/database/wordpress/plugin/wpvr/vulnerability/wordpress-wp-vr-plugin-8-5-14-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-62885
- https://wpscan.com/vulnerability/0efe2ddc-3098-4f6d-81ee-1c9702cc7b43/
- https://www.cve.org/CVERecord?id=CVE-2025-62885
- https://www.rapid7.com/db/vulnerabilities/wpvr-plugin-cve-2025-24730/
- https://www.cvedetails.com/cve/CVE-2023-1413/
- https://wordpress.org/support/topic/wordfence-alert-potential-vulnerability-wp-vr-versions-up-to-8-5-43/
