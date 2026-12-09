---
title: WordPress plugin Post Carousel & Slider 跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: wordpress
product: Post Carousel & Slider
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C1Zo-GGHyyQ3nilFtQjV2lXKrbXdTVtY_5BGg-xOfVfR2fJpBnabjYFzraBC316jyXXiYQVaSNLt4kR3NdaKnEiiTMazi8zx4erP-kGdaazjggh6QQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-22750
- https://wpscan.com/vulnerability/67be110d-684b-4d00-9dcb-370ba9fe715f/
- https://patchstack.com/database/wordpress/plugin/post-types-carousel-slider/vulnerability/wordpress-post-carousel-slider-plugin-1-0-4-reflected-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2025-22750/
- https://cve.imfht.com/detail/CVE-2024-11770
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/post-types-carousel-slider/post-carousel-slider-104-authenticated-contributor-stored-cross-site-scripting
- https://avd.aliyun.com/detail?id=AVD-2024-53749
---

# WordPress plugin Post Carousel & Slider 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C1Zo-GGHyyQ3nilFtQjV2lXKrbXdTVtY_5BGg-xOfVfR2fJpBnabjYFzraBC316jyXXiYQVaSNLt4kR3NdaKnEiiTMazi8zx4erP-kGdaazjggh6QQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：Post Carousel & Slider
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Post Carousel & Slider 1.0.4版本及之前版本存在跨站脚本漏洞，该漏洞源于在网页生成期间输入中和不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-22750
- https://wpscan.com/vulnerability/67be110d-684b-4d00-9dcb-370ba9fe715f/
- https://patchstack.com/database/wordpress/plugin/post-types-carousel-slider/vulnerability/wordpress-post-carousel-slider-plugin-1-0-4-reflected-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2025-22750/
- https://cve.imfht.com/detail/CVE-2024-11770
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/post-types-carousel-slider/post-carousel-slider-104-authenticated-contributor-stored-cross-site-scripting
- https://avd.aliyun.com/detail?id=AVD-2024-53749
