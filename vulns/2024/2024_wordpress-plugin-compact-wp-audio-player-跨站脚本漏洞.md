---
title: WordPress plugin Compact WP Audio Player 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Pu0EDqJVVxcR3uM1tA1gT_q2I4FN5y09KhdxzSMZTZ9yVVwokSpgVx0h6AQmO4H7AHE9CaJ-Tw1E2ZCRoXzWlsf3i-OfbIQecxACRh-MBnR4i2VzfkQ
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/compact-wp-audio-player/compact-wp-audio-player-1913-authenticated-contributor-stored-cross-site-scripting-via-sc-embed-player-shortcode
- https://cve.imfht.com/detail/CVE-2024-29917
- https://wpscan.com/plugin/compact-wp-audio-player/
- https://www.nsfocus.net/vulndb/106362
- https://pe.wordpress.org/plugins/compact-wp-audio-player/
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-compact-wp-audio-player-multiple-vulnerabilities-1-9-6
- https://github.com/advisories/GHSA-rq8p-xx66-39vm
- https://vulnerability.circl.lu/vuln/CVE-2021-24734
- https://vulners.com/cve/CVE-2021-24734
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/compact-wp-audio-player/compact-wp-audio-player-199-authenticated-contributor-stored-cross-site-scripting-via-fileurl
- https://wpscan.com/vulnerability/2e8afe94-0b44-41d1-bccb-8515ff74bddc/
- https://patchstack.com/database/Wordpress/Plugin/compact-wp-audio-player/vulnerability/wordpress-compact-wp-audio-player-plugin-1-9-14-server-side-request-forgery-ssrf-vulnerability
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-compact-wp-audio-player-cross-site-scripting-1-9-7/
- https://wpscan.com/vulnerability/27cd4482-509d-4b24-a607-84cf6ce8505d/
- https://nvd.nist.gov/vuln/detail/CVE-2024-10176
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/compact-wp-audio-player/compact-wp-audio-player-196-contributor-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/compact-wp-audio-player/vulnerability/wordpress-compact-wp-audio-player-plugin-1-9-13-authenticated-contributor-stored-cross-site-scripting-via-sc-embed-player-shortcode-vulnerability
- https://scanrepeat.com/vulnerability-database/compact-wp-audio-player-cross-site-scripting
- http://zone.ci/vulns/ys/349859.html
---

# WordPress plugin Compact WP Audio Player 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Pu0EDqJVVxcR3uM1tA1gT_q2I4FN5y09KhdxzSMZTZ9yVVwokSpgVx0h6AQmO4H7AHE9CaJ-Tw1E2ZCRoXzWlsf3i-OfbIQecxACRh-MBnR4i2VzfkQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-10-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Compact WP Audio Player 1.9.13版本及之前版本存在跨站脚本漏洞，该漏洞源于通过插件的sc_embed_player函数可以进行存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/compact-wp-audio-player/compact-wp-audio-player-1913-authenticated-contributor-stored-cross-site-scripting-via-sc-embed-player-shortcode
- https://cve.imfht.com/detail/CVE-2024-29917
- https://wpscan.com/plugin/compact-wp-audio-player/
- https://www.nsfocus.net/vulndb/106362
- https://pe.wordpress.org/plugins/compact-wp-audio-player/
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-compact-wp-audio-player-multiple-vulnerabilities-1-9-6
- https://github.com/advisories/GHSA-rq8p-xx66-39vm
- https://vulnerability.circl.lu/vuln/CVE-2021-24734
- https://vulners.com/cve/CVE-2021-24734
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/compact-wp-audio-player/compact-wp-audio-player-199-authenticated-contributor-stored-cross-site-scripting-via-fileurl
- https://wpscan.com/vulnerability/2e8afe94-0b44-41d1-bccb-8515ff74bddc/
- https://patchstack.com/database/Wordpress/Plugin/compact-wp-audio-player/vulnerability/wordpress-compact-wp-audio-player-plugin-1-9-14-server-side-request-forgery-ssrf-vulnerability
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-compact-wp-audio-player-cross-site-scripting-1-9-7/
- https://wpscan.com/vulnerability/27cd4482-509d-4b24-a607-84cf6ce8505d/
- https://nvd.nist.gov/vuln/detail/CVE-2024-10176
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/compact-wp-audio-player/compact-wp-audio-player-196-contributor-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/compact-wp-audio-player/vulnerability/wordpress-compact-wp-audio-player-plugin-1-9-13-authenticated-contributor-stored-cross-site-scripting-via-sc-embed-player-shortcode-vulnerability
- https://scanrepeat.com/vulnerability-database/compact-wp-audio-player-cross-site-scripting
- http://zone.ci/vulns/ys/349859.html
