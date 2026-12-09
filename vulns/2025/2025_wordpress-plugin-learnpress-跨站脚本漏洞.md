---
title: WordPress plugin LearnPress 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: thimpress
product: LearnPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wMyPMh_3180tixVbYWf8zQqAtSFcGGW1I8uiQBJN4s8GFoIP_vjONFoxFoeI1KlL4A8vZnEGO8gI40i1JU3Kc-WOwmE
references:
- https://avd.aliyun.com/detail?id=AVD-2024-32588
- https://www.sxxdckj.com/cms/a/WordPress-LearnPress-plugin-kua-zhan-jue-ben-lou-dong.html
- https://cloud.tencent.com/developer/article/2606281
- https://avd.aliyun.com/detail?id=AVD-2024-1463
- https://cve.circl.lu/vuln/cnvd-2022-44711
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-learnpress-wordpress-lms-multiple-cross-site-scripting-vulnerabilities-4-1-3/
- https://wpscan.com/vulnerability/003ac248-74db-4b83-af0b-aa37ffb9b3d3/
- https://patchstack.com/database/wordpress/plugin/learnpress/vulnerability/wordpress-learnpress-plugin-4-3-3-authenticated-contributor-stored-cross-site-scripting-via-skin-shortcode-attribute-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-14387
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/learnpress/learnpress-4253-reflected-cross-site-scripting-via-add-internal-scripts-to-head
- https://research.cleantalk.org/cve-2024-10010/
- https://www.sentinelone.com/vulnerability-database/cve-2026-4333/
---

# WordPress plugin LearnPress 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wMyPMh_3180tixVbYWf8zQqAtSFcGGW1I8uiQBJN4s8GFoIP_vjONFoxFoeI1KlL4A8vZnEGO8gI40i1JU3Kc-WOwmE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：LearnPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin LearnPress 4.2.7版本及之前版本存在跨站脚本漏洞，该漏洞源于包含一个存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-32588
- https://www.sxxdckj.com/cms/a/WordPress-LearnPress-plugin-kua-zhan-jue-ben-lou-dong.html
- https://cloud.tencent.com/developer/article/2606281
- https://avd.aliyun.com/detail?id=AVD-2024-1463
- https://cve.circl.lu/vuln/cnvd-2022-44711
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-learnpress-wordpress-lms-multiple-cross-site-scripting-vulnerabilities-4-1-3/
- https://wpscan.com/vulnerability/003ac248-74db-4b83-af0b-aa37ffb9b3d3/
- https://patchstack.com/database/wordpress/plugin/learnpress/vulnerability/wordpress-learnpress-plugin-4-3-3-authenticated-contributor-stored-cross-site-scripting-via-skin-shortcode-attribute-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-14387
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/learnpress/learnpress-4253-reflected-cross-site-scripting-via-add-internal-scripts-to-head
- https://research.cleantalk.org/cve-2024-10010/
- https://www.sentinelone.com/vulnerability-database/cve-2026-4333/
