---
title: WordPress plugin Ocean Extra 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress plugin Ocean Extra
published: '2025-09-02 00:04:46'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SBlD7EMPvP0c7fOweUSOst2DPqlEZirc_w7NpiVD8V1K9OltpkIeIOf1ZIndk3hA-oMK1IvR6hGC0KqH4JKzlZSxY2RVl--qufg
references:
- https://avd.aliyun.com/detail?id=AVD-2023-0749
- https://avd.aliyun.com/detail?id=AVD-2024-1277
- https://avd.aliyun.com/detail?id=AVD-2024-3167
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-ocean-extra-cross-site-scripting-2-1-1/
- https://wpscan.com/plugin/ocean-extra/
- https://github.com/advisories/GHSA-8673-r45m-47g8
- https://www.searchenginejournal.com/wordpress-ocean-extra-vulnerability-affects-up-to-600000-sites/554900/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ocean-extra/ocean-extra-249-authenticated-contributor-stored-cross-site-scripting-via-oceanwp-library-shortcode
- https://nvd.nist.gov/vuln/detail/cve-2025-49068
- https://patchstack.com/database/wordpress/plugin/ocean-extra/vulnerability/wordpress-ocean-extra-plugin-2-4-8-cross-site-scripting-xss-vulnerability
---

# WordPress plugin Ocean Extra 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SBlD7EMPvP0c7fOweUSOst2DPqlEZirc_w7NpiVD8V1K9OltpkIeIOf1ZIndk3hA-oMK1IvR6hGC0KqH4JKzlZSxY2RVl--qufg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress plugin Ocean Extra
- **收录日期**：2025-09-02 00:04:46
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Ocean Extra 2.4.9及之前版本存在跨站脚本漏洞，该漏洞源于输入清理和输出转义不足，可能导致存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-0749
- https://avd.aliyun.com/detail?id=AVD-2024-1277
- https://avd.aliyun.com/detail?id=AVD-2024-3167
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-ocean-extra-cross-site-scripting-2-1-1/
- https://wpscan.com/plugin/ocean-extra/
- https://github.com/advisories/GHSA-8673-r45m-47g8
- https://www.searchenginejournal.com/wordpress-ocean-extra-vulnerability-affects-up-to-600000-sites/554900/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ocean-extra/ocean-extra-249-authenticated-contributor-stored-cross-site-scripting-via-oceanwp-library-shortcode
- https://nvd.nist.gov/vuln/detail/cve-2025-49068
- https://patchstack.com/database/wordpress/plugin/ocean-extra/vulnerability/wordpress-ocean-extra-plugin-2-4-8-cross-site-scripting-xss-vulnerability
