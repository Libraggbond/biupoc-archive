---
title: WordPress plugin WP Crowdfunding 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1jQIBypx_xTUH2BKyJA3ty-HPONix3xTMhiGYJZ7fzUBAyEhfedXxrJaBCWnAe33Whv08dR9rs2rh-h5jP6QCDsk6-_sgJbdbL70T4Rt
references:
- https://www.nsfocus.net/vulndb/105905
- https://cve.imfht.com/detail/CVE-2025-31892
- https://www.nsfocus.net/vulndb/117150
- https://cve.imfht.com/detail/CVE-2024-43937
- https://patchstack.com/database/wordpress/plugin/wp-crowdfunding/vulnerability/wordpress-wp-crowdfunding-plugin-2-1-13-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-crowdfunding/wp-crowdfunding-2112-authenticated-contributor-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/wp-crowdfunding/vulnerability/wordpress-wp-crowdfunding-plugin-2-1-12-authenticated-contributor-stored-cross-site-scripting-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-31892
- https://wpscan.com/vulnerability/ca7b6a39-a910-4b4f-b9cc-be444ec44942/
- https://github.com/advisories/GHSA-7p29-xxfq-35jf
- https://vuldb.com/vuln/302892
- https://radicalnotion.ai/vendor/themeum/wp-crowdfunding
- https://www.cisa.gov/news-events/bulletins/sb25-097
- https://github.com/themeum/wp-crowdfunding/blob/master/readme.txt
---

# WordPress plugin WP Crowdfunding 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1jQIBypx_xTUH2BKyJA3ty-HPONix3xTMhiGYJZ7fzUBAyEhfedXxrJaBCWnAe33Whv08dR9rs2rh-h5jP6QCDsk6-_sgJbdbL70T4Rt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-10-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP Crowdfunding 2.1.11版本及之前版本存在跨站脚本漏洞，该漏洞源于对用户提供的属性的输入清理和输出转义不足。攻击者利用该漏洞可以在页面中注入任意Web脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/105905
- https://cve.imfht.com/detail/CVE-2025-31892
- https://www.nsfocus.net/vulndb/117150
- https://cve.imfht.com/detail/CVE-2024-43937
- https://patchstack.com/database/wordpress/plugin/wp-crowdfunding/vulnerability/wordpress-wp-crowdfunding-plugin-2-1-13-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-crowdfunding/wp-crowdfunding-2112-authenticated-contributor-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/wp-crowdfunding/vulnerability/wordpress-wp-crowdfunding-plugin-2-1-12-authenticated-contributor-stored-cross-site-scripting-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-31892
- https://wpscan.com/vulnerability/ca7b6a39-a910-4b4f-b9cc-be444ec44942/
- https://github.com/advisories/GHSA-7p29-xxfq-35jf
- https://vuldb.com/vuln/302892
- https://radicalnotion.ai/vendor/themeum/wp-crowdfunding
- https://www.cisa.gov/news-events/bulletins/sb25-097
- https://github.com/themeum/wp-crowdfunding/blob/master/readme.txt
