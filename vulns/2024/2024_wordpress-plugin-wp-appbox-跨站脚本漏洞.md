---
title: WordPress plugin WP-Appbox 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WP-Appbox
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MQTvRz_5b50uinLewRqluXgvcQeP7Q-n-mGuCv0I-twihyU7BZp6d6_tTjx040iN-occpidIFEVpRQiaL87PUioKNeE2cDI-
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-appbox/wp-appbox-453-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/wp-appbox/vulnerability/wordpress-wp-appbox-plugin-4-3-20-authenticated-stored-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2021-36910
- https://cve.imfht.com/detail/CVE-2024-12710?lang=en
- https://github.com/khaifunglee/reproducing-CVE-2025-1489
- https://nvd.nist.gov/vuln/detail/CVE-2025-1489
- https://wpscan.com/vulnerability/560f53a1-84da-440f-b322-fbf9aa252dff/
- https://47.101.61.67/detail?id=AVD-2025-1489
- https://patchstack.com/database/wordpress/plugin/wp-appbox/vulnerability/wordpress-wp-appbox-plugin-4-5-4-authenticated-contributor-stored-cross-site-scripting-via-appbox-shortcode-vulnerability
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-7515
---

# WordPress plugin WP-Appbox 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MQTvRz_5b50uinLewRqluXgvcQeP7Q-n-mGuCv0I-twihyU7BZp6d6_tTjx040iN-occpidIFEVpRQiaL87PUioKNeE2cDI-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WP-Appbox
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP-Appbox 4.5.3版本及之前版本存在跨站脚本漏洞，该漏洞源于page参数包含一个反射型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-appbox/wp-appbox-453-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/wp-appbox/vulnerability/wordpress-wp-appbox-plugin-4-3-20-authenticated-stored-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2021-36910
- https://cve.imfht.com/detail/CVE-2024-12710?lang=en
- https://github.com/khaifunglee/reproducing-CVE-2025-1489
- https://nvd.nist.gov/vuln/detail/CVE-2025-1489
- https://wpscan.com/vulnerability/560f53a1-84da-440f-b322-fbf9aa252dff/
- https://47.101.61.67/detail?id=AVD-2025-1489
- https://patchstack.com/database/wordpress/plugin/wp-appbox/vulnerability/wordpress-wp-appbox-plugin-4-5-4-authenticated-contributor-stored-cross-site-scripting-via-appbox-shortcode-vulnerability
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-7515
