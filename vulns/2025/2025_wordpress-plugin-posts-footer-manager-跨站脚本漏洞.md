---
title: WordPress plugin Posts Footer Manager 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RYt1myKm4TqI5tmMBvnTN7pULE3FEYQ845XhGiarllGiOC43arblsZ-tI2a1808rF_y4bzyKJte2HyBLYjMgd4qdsOaWiCA1o6uyoAewaLY
references:
- https://cve.imfht.com/detail/CVE-2025-22734
- https://patchstack.com/database/wordpress/plugin/intelly-posts-footer-manager/vulnerability/wordpress-posts-footer-manager-plugin-2-1-0-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-22734
- https://patchstack.com/database/wordpress/plugin/intelly-posts-footer-manager/vulnerability/wordpress-posts-footer-manager-plugin-2-2-0-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-32130
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/intelly-posts-footer-manager/posts-footer-manager-210-authenticated-administrator-stored-cross-site-scripting
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/intelly-posts-footer-manager/posts-footer-manager-220-authenticated-administrator-stored-cross-site-scripting
- https://www.cve.org/CVERecord?id=CVE-2025-22734
---

# WordPress plugin Posts Footer Manager 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RYt1myKm4TqI5tmMBvnTN7pULE3FEYQ845XhGiarllGiOC43arblsZ-tI2a1808rF_y4bzyKJte2HyBLYjMgd4qdsOaWiCA1o6uyoAewaLY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Posts Footer Manager 2.1.0版本及之前版本存在跨站脚本漏洞，该漏洞源于在网页生成期间输入中和不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-22734
- https://patchstack.com/database/wordpress/plugin/intelly-posts-footer-manager/vulnerability/wordpress-posts-footer-manager-plugin-2-1-0-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-22734
- https://patchstack.com/database/wordpress/plugin/intelly-posts-footer-manager/vulnerability/wordpress-posts-footer-manager-plugin-2-2-0-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-32130
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/intelly-posts-footer-manager/posts-footer-manager-210-authenticated-administrator-stored-cross-site-scripting
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/intelly-posts-footer-manager/posts-footer-manager-220-authenticated-administrator-stored-cross-site-scripting
- https://www.cve.org/CVERecord?id=CVE-2025-22734
