---
title: WordPress plugin Easy Elementor Addons 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EqD71sCMCOxNh0PYPnY1s4NNywxjS1Rl8KtBbXQ0HzrTdHqFVqNatdBIY-k5FrYouOym7w7aKr0CAsU9hGRnWQD6CxDRuuYx1ESlgpBSxEleLlYK
references:
- https://patchstack.com/database/vulnerability/easy-elementor-addons/wordpress-easy-elementor-addons-plugin-2-1-6-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-26912
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-elementor-addons/easy-elementor-addons-228-authenticated-contributor-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/easy-elementor-addons/vulnerability/wordpress-easy-elementor-addons-plugin-2-2-6-cross-site-scripting-xss-vulnerability
- https://www.knowsafe.com/ti/info/0/989778
- https://wpscan.com/vulnerability/febfe73c-4946-4274-83c5-cf4268f74054/
- https://patchstack.com/database/wordpress/plugin/easy-elementor-addons/vulnerability/wordpress-easy-elementor-addons-plugin-2-1-5-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-elementor-addons/easy-elementor-addons-226-authenticated-contributor-stored-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2024-49631
- https://vuldb.com/vuln/318805
---

# WordPress plugin Easy Elementor Addons 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EqD71sCMCOxNh0PYPnY1s4NNywxjS1Rl8KtBbXQ0HzrTdHqFVqNatdBIY-k5FrYouOym7w7aKr0CAsU9hGRnWQD6CxDRuuYx1ESlgpBSxEleLlYK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-02-19
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Easy Elementor Addons 2.1.5版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/vulnerability/easy-elementor-addons/wordpress-easy-elementor-addons-plugin-2-1-6-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-26912
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-elementor-addons/easy-elementor-addons-228-authenticated-contributor-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/easy-elementor-addons/vulnerability/wordpress-easy-elementor-addons-plugin-2-2-6-cross-site-scripting-xss-vulnerability
- https://www.knowsafe.com/ti/info/0/989778
- https://wpscan.com/vulnerability/febfe73c-4946-4274-83c5-cf4268f74054/
- https://patchstack.com/database/wordpress/plugin/easy-elementor-addons/vulnerability/wordpress-easy-elementor-addons-plugin-2-1-5-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/easy-elementor-addons/easy-elementor-addons-226-authenticated-contributor-stored-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2024-49631
- https://vuldb.com/vuln/318805
