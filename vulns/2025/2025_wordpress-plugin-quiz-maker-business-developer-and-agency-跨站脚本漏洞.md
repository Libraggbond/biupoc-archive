---
title: WordPress plugin Quiz Maker Business, Developer, and Agency 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Quiz Maker Business
published: '2025-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RoUK7ZWTvzwoxNqO1di6OkEb8isinWGTcK8r5QJpBbbDXIsoNJhy8TyvtL8s6llLrIEOEzTf1mOpgpeJgYUciRYZ6V2m3rUPn5onmhXBm8jy4oGcxxyd4IUTXP6l1Q0CjTaUiI9fYw
references:
- https://avd.aliyun.com/detail?id=AVD-2025-14579
- https://www.wordfence.com/threat-intel/vulnerabilities/detail/quiz-maker-business-developer-and-agency-multiple-versions-missing-authorization-to-google-sheets-integration-credentials-modification-and-stored-cross-site-scripting
- https://www.sentinelone.com/vulnerability-database/cve-2026-6817/
- https://patchstack.com/database/wordpress/plugin/quiz-maker/vulnerability/wordpress-quiz-maker-by-ays-plugin-6-7-1-29-unauthenticated-stored-cross-site-scripting-vulnerability
- https://wpscan.com/plugin/quiz-maker/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/quiz-maker/quiz-maker-by-ays-67129-unauthenticated-stored-cross-site-scripting-via-rate-reason
- https://cve.imfht.com/detail/CVE-2025-14579
- https://managed-wp.com/zh_hk/blogs/securing-quiz-maker-against-cross-site-scripting-cve20266817-2026-05-06/
---

# WordPress plugin Quiz Maker Business, Developer, and Agency 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RoUK7ZWTvzwoxNqO1di6OkEb8isinWGTcK8r5QJpBbbDXIsoNJhy8TyvtL8s6llLrIEOEzTf1mOpgpeJgYUciRYZ6V2m3rUPn5onmhXBm8jy4oGcxxyd4IUTXP6l1Q0CjTaUiI9fYw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Quiz Maker Business
- **收录日期**：2025-01-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Quiz Maker Business, Developer, and Agency存在跨站脚本漏洞，该漏洞源于输入清理和输出转义不足，导致容易受到反射型跨站脚本的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-14579
- https://www.wordfence.com/threat-intel/vulnerabilities/detail/quiz-maker-business-developer-and-agency-multiple-versions-missing-authorization-to-google-sheets-integration-credentials-modification-and-stored-cross-site-scripting
- https://www.sentinelone.com/vulnerability-database/cve-2026-6817/
- https://patchstack.com/database/wordpress/plugin/quiz-maker/vulnerability/wordpress-quiz-maker-by-ays-plugin-6-7-1-29-unauthenticated-stored-cross-site-scripting-vulnerability
- https://wpscan.com/plugin/quiz-maker/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/quiz-maker/quiz-maker-by-ays-67129-unauthenticated-stored-cross-site-scripting-via-rate-reason
- https://cve.imfht.com/detail/CVE-2025-14579
- https://managed-wp.com/zh_hk/blogs/securing-quiz-maker-against-cross-site-scripting-cve20266817-2026-05-06/
