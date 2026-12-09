---
title: WordPress plugin Avada Builder 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Avada Builder
published: '2025-01-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4HDHRdv02TkgGPX9EuEvOiou7N4vXSNbpGvAiu4clKrr0i1XcIHAFEj0AvKka42wztyW_HpZahY09VGpLiJOEFY74sWCMTbTvb5E3A
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/fusion-builder/avada-builder-31111-authenticated-contributor-stored-cross-site-scripting-in-multiple-widgets
- https://nvd.nist.gov/vuln/detail/CVE-2025-1665
- https://patchstack.com/database/wordpress/plugin/fusion-builder/vulnerability/wordpress-avada-builder-plugin-3-11-11-authenticated-contributor-stored-cross-site-scripting-in-multiple-widgets-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/fusion-builder/avada-fusion-builder-3150-reflected-cross-site-scripting
- https://wpscan.com/vulnerability/be8ebef2-f3c6-4260-8f0a-75c4b91e73f0/
- https://cve.imfht.com/detail/CVE-2024-13345
- https://zhuanlan.zhihu.com/p/649913882
- https://hadrian.io/blog/exploiting-cve-2024-13346-shortcode-abuse-data-leaks-and-xss-in-wordpress
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-themes/Avada/avada-741-stored-cross-site-scripting
- https://avada.com/blog/version-7-12-2-security-update/
---

# WordPress plugin Avada Builder 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4HDHRdv02TkgGPX9EuEvOiou7N4vXSNbpGvAiu4clKrr0i1XcIHAFEj0AvKka42wztyW_HpZahY09VGpLiJOEFY74sWCMTbTvb5E3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Avada Builder
- **收录日期**：2025-01-24
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Avada Builder 3.11.11及之前版本存在跨站脚本漏洞，该漏洞源于对用户提供的属性的输入清理和输出转义不足,容易受到存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/fusion-builder/avada-builder-31111-authenticated-contributor-stored-cross-site-scripting-in-multiple-widgets
- https://nvd.nist.gov/vuln/detail/CVE-2025-1665
- https://patchstack.com/database/wordpress/plugin/fusion-builder/vulnerability/wordpress-avada-builder-plugin-3-11-11-authenticated-contributor-stored-cross-site-scripting-in-multiple-widgets-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/fusion-builder/avada-fusion-builder-3150-reflected-cross-site-scripting
- https://wpscan.com/vulnerability/be8ebef2-f3c6-4260-8f0a-75c4b91e73f0/
- https://cve.imfht.com/detail/CVE-2024-13345
- https://zhuanlan.zhihu.com/p/649913882
- https://hadrian.io/blog/exploiting-cve-2024-13346-shortcode-abuse-data-leaks-and-xss-in-wordpress
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-themes/Avada/avada-741-stored-cross-site-scripting
- https://avada.com/blog/version-7-12-2-security-update/
