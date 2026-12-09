---
title: WordPress plugin Post Status Notifier Lite and Premium 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-10-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a3jZ6dCE5z4CkBVZqOoxdXTnhE61a438MTTM4Rj9_5_6f6JqgrCidaS4j8HPHq547hlLZePSnSA-m-WbVl3a8Kwe4GakcH2wxLJlhXKH-00uTPkjq13JfFeP8xKXayVwz0A
references:
- https://www.nsfocus.net/vulndb/104758
- https://cve.imfht.com/detail/CVE-2024-10048
- https://nvd.nist.gov/vuln/detail/cve-2024-10048
- https://patchstack.com/database/vulnerability/post-status-notifier-lite/wordpress-post-status-notifier-lite-plugin-1-11-6-reflected-cross-site-scripting-via-page-vulnerability
- https://wpscan.com/vulnerability/5567b8dc-8a1b-41b4-8b7d-3e48410eb2ae/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/post-status-notifier-lite/post-status-notifier-lite-1110-reflected-cross-site-scripting
- https://www.cve.org/CVERecord?id=CVE-2023-47766
- https://www.wordfence.com/threat-intel/vulnerabilities/researchers/colin-xu?sortby=cvss_score&sort=asc&page=3
- https://solidwp.com/blog/wordpress-vulnerability-report-november-15-2023/
- https://www.wordfence.com/blog/2024/11/wordfence-intelligence-weekly-wordpress-vulnerability-report-october-28-2024-to-november-3-2024/
---

# WordPress plugin Post Status Notifier Lite and Premium 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a3jZ6dCE5z4CkBVZqOoxdXTnhE61a438MTTM4Rj9_5_6f6JqgrCidaS4j8HPHq547hlLZePSnSA-m-WbVl3a8Kwe4GakcH2wxLJlhXKH-00uTPkjq13JfFeP8xKXayVwz0A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-10-31
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Post Status Notifier Lite and Premium 1.11.6版本及之前版本存在跨站脚本漏洞，该漏洞源于对用户的输入清理和输出转义不足。攻击者利用该漏洞可以在页面中注入任意 Web 脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/104758
- https://cve.imfht.com/detail/CVE-2024-10048
- https://nvd.nist.gov/vuln/detail/cve-2024-10048
- https://patchstack.com/database/vulnerability/post-status-notifier-lite/wordpress-post-status-notifier-lite-plugin-1-11-6-reflected-cross-site-scripting-via-page-vulnerability
- https://wpscan.com/vulnerability/5567b8dc-8a1b-41b4-8b7d-3e48410eb2ae/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/post-status-notifier-lite/post-status-notifier-lite-1110-reflected-cross-site-scripting
- https://www.cve.org/CVERecord?id=CVE-2023-47766
- https://www.wordfence.com/threat-intel/vulnerabilities/researchers/colin-xu?sortby=cvss_score&sort=asc&page=3
- https://solidwp.com/blog/wordpress-vulnerability-report-november-15-2023/
- https://www.wordfence.com/blog/2024/11/wordfence-intelligence-weekly-wordpress-vulnerability-report-october-28-2024-to-november-3-2024/
