---
title: WordPress plugin Portfolio 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5NiC1ZWuIU05PIupj4II2-YUX5wopVxOmAM7puxCffNXLx3plqlHubngF4q72nhpEVcRm-TRm5wnNUlL88fEE4TqRYD4kz47
references:
- https://www.knowsafe.com/ti/info/0/988336
- https://avd.aliyun.com/detail?id=AVD-2024-29769
- https://patchstack.com/database/wordpress/plugin/portfolio-slideshow/vulnerability/wordpress-portfolio-slideshow-plugin-1-13-0-cross-site-scripting-xss-vulnerability
- https://www.vulncheck.com/advisories/wordpress-plugin-filterable-portfolio-gallery-stored-xss
- https://nvd.nist.gov/vuln/detail/CVE-2024-53788
- https://wpscan.com/vulnerability/d66475d3-89fe-429e-992e-6967c2f608c2/
- https://www.exploit-db.com/exploits/50458
- https://patchstack.com/database/Wordpress/Plugin/winning-portfolio/vulnerability/wordpress-winning-portfolio-plugin-1-1-stored-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2026-27385/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tlp-portfolio/portfolio-wordpress-portfolio-plugin-2810-authenticated-contributor-stored-cross-site-scripting-via-shortcode
---

# WordPress plugin Portfolio 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5NiC1ZWuIU05PIupj4II2-YUX5wopVxOmAM7puxCffNXLx3plqlHubngF4q72nhpEVcRm-TRm5wnNUlL88fEE4TqRYD4kz47) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-12-19
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Portfolio 1.2.2版本及之前版本存在跨站脚本漏洞，该漏洞源于portfolio-pro函数包含一个存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/988336
- https://avd.aliyun.com/detail?id=AVD-2024-29769
- https://patchstack.com/database/wordpress/plugin/portfolio-slideshow/vulnerability/wordpress-portfolio-slideshow-plugin-1-13-0-cross-site-scripting-xss-vulnerability
- https://www.vulncheck.com/advisories/wordpress-plugin-filterable-portfolio-gallery-stored-xss
- https://nvd.nist.gov/vuln/detail/CVE-2024-53788
- https://wpscan.com/vulnerability/d66475d3-89fe-429e-992e-6967c2f608c2/
- https://www.exploit-db.com/exploits/50458
- https://patchstack.com/database/Wordpress/Plugin/winning-portfolio/vulnerability/wordpress-winning-portfolio-plugin-1-1-stored-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2026-27385/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tlp-portfolio/portfolio-wordpress-portfolio-plugin-2810-authenticated-contributor-stored-cross-site-scripting-via-shortcode
