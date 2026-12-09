---
title: WordPress plugin Ad Inserter Pro 跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: wordpress
product: Ad Inserter Pro
published: '2025-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pn0-nOtJRvF3mPFZxyPiu_oBiBlDyBKI-dJZU_Wk_JDjd1c1rlGYLqJvGiBwDgzdVWdd57GnUVEAwp7a8TA_epG35tA2DZAMz7OVfgvQ
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ad-inserter-pro/ad-inserter-pro-2739-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/ad-inserter-pro/vulnerability/wordpress-ad-inserter-pro-plugin-2-7-39-reflected-cross-site-scripting-xss-vulnerability
- https://www.knowsafe.com/ti/info/0/993504
- https://avd.aliyun.com/detail?id=AVD-2025-22680
- https://www.sentinelone.com/vulnerability-database/cve-2025-22680/
- https://cve.imfht.com/detail/CVE-2025-22680?lang=en
- https://patchstack.com/database/wordpress/plugin/ad-inserter-pro/vulnerability/wordpress-ad-inserter-pro-premium-plugin-2-7-8-reflected-cross-site-scripting-xss-vulnerability
- https://wpscan.com/plugin/ad-inserter-pro/
---

# WordPress plugin Ad Inserter Pro 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pn0-nOtJRvF3mPFZxyPiu_oBiBlDyBKI-dJZU_Wk_JDjd1c1rlGYLqJvGiBwDgzdVWdd57GnUVEAwp7a8TA_epG35tA2DZAMz7OVfgvQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：Ad Inserter Pro
- **收录日期**：2025-02-19
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Ad Inserter Pro 2.7.39版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ad-inserter-pro/ad-inserter-pro-2739-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/ad-inserter-pro/vulnerability/wordpress-ad-inserter-pro-plugin-2-7-39-reflected-cross-site-scripting-xss-vulnerability
- https://www.knowsafe.com/ti/info/0/993504
- https://avd.aliyun.com/detail?id=AVD-2025-22680
- https://www.sentinelone.com/vulnerability-database/cve-2025-22680/
- https://cve.imfht.com/detail/CVE-2025-22680?lang=en
- https://patchstack.com/database/wordpress/plugin/ad-inserter-pro/vulnerability/wordpress-ad-inserter-pro-premium-plugin-2-7-8-reflected-cross-site-scripting-xss-vulnerability
- https://wpscan.com/plugin/ad-inserter-pro/
