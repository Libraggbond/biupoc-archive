---
title: WordPress plugin WP PT-Viewer 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WP PT-Viewer
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_qyasvCCOcbywtcHoa4bW9Xj-lq82FsXhD-B7gwd22ZQ6MDmvyooP1d4uH-9PCoUVuBEu17Xp3zFbhkXtW8IgI2UcYn9u0AeOYIe
references:
- https://patchstack.com/database/wordpress/plugin/wp-ptviewer/vulnerability/wordpress-wp-pt-viewer-plugin-2-0-2-reflected-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-ptviewer/wp-pt-viewer-202-reflected-cross-site-scripting
- https://www.sentinelone.com/vulnerability-database/cve-2025-23438/
- https://cve.imfht.com/detail/CVE-2025-23438
- https://www.cve.org/CVERecord?id=CVE-2025-23438
- https://cve.imfht.com/detail/CVE-2025-23438?lang=en
---

# WordPress plugin WP PT-Viewer 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_qyasvCCOcbywtcHoa4bW9Xj-lq82FsXhD-B7gwd22ZQ6MDmvyooP1d4uH-9PCoUVuBEu17Xp3zFbhkXtW8IgI2UcYn9u0AeOYIe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WP PT-Viewer
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP PT-Viewer 2.0.2版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/wp-ptviewer/vulnerability/wordpress-wp-pt-viewer-plugin-2-0-2-reflected-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-ptviewer/wp-pt-viewer-202-reflected-cross-site-scripting
- https://www.sentinelone.com/vulnerability-database/cve-2025-23438/
- https://cve.imfht.com/detail/CVE-2025-23438
- https://www.cve.org/CVERecord?id=CVE-2025-23438
- https://cve.imfht.com/detail/CVE-2025-23438?lang=en
