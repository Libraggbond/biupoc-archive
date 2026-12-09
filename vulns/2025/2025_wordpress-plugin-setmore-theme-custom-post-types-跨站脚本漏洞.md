---
title: WordPress plugin SetMore Theme – Custom Post Types 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TQCOfkPKuQ-4_hdmuLbPQfMKiCiOxs5YnREZh_0Ks6depLgittGg6lBI1GUTrlRM539P3TAq20Oc3x1Y3GSi1LNql_sRxxyrAHUeBhJmqIejhd2Shkw2KdbHHPX9gvh2EU4
references:
- https://cve.imfht.com/detail/CVE-2025-22748
- https://patchstack.com/database/wordpress/plugin/service-provider-profile-cpt/vulnerability/wordpress-setmore-theme-custom-post-types-plugin-1-1-stored-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/cve-2025-22748
- https://wpscan.com/vulnerability/cbaae5cb-4a50-4dee-86b5-05e32075d016/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/service-provider-profile-cpt/setmore-theme-custom-post-types-11-authenticated-contributor-stored-cross-site-scripting
- https://cve.imfht.com/product/SetMore%20Theme%20%E2%80%93%20Custom%20Post%20Types
- https://solidwp.com/blog/wordpress-vulnerability-report-january-22-2025/
---

# WordPress plugin SetMore Theme – Custom Post Types 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TQCOfkPKuQ-4_hdmuLbPQfMKiCiOxs5YnREZh_0Ks6depLgittGg6lBI1GUTrlRM539P3TAq20Oc3x1Y3GSi1LNql_sRxxyrAHUeBhJmqIejhd2Shkw2KdbHHPX9gvh2EU4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin SetMore Theme – Custom Post Types 1.1版本及之前版本存在跨站脚本漏洞，该漏洞源于在网页生成期间输入中和不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-22748
- https://patchstack.com/database/wordpress/plugin/service-provider-profile-cpt/vulnerability/wordpress-setmore-theme-custom-post-types-plugin-1-1-stored-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/cve-2025-22748
- https://wpscan.com/vulnerability/cbaae5cb-4a50-4dee-86b5-05e32075d016/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/service-provider-profile-cpt/setmore-theme-custom-post-types-11-authenticated-contributor-stored-cross-site-scripting
- https://cve.imfht.com/product/SetMore%20Theme%20%E2%80%93%20Custom%20Post%20Types
- https://solidwp.com/blog/wordpress-vulnerability-report-january-22-2025/
