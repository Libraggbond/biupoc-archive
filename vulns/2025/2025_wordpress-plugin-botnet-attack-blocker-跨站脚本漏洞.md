---
title: WordPress plugin Botnet Attack Blocker 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uWQS7Ct1TJngAxFRO-3K08-3uUM70cetYf50YqBuPTQMwa6Qfd8whlGwZ6jP8D-buFEcKgDPDdJHIKJIsakXifKFaBIKSBSow-xBGbFnSrOwS1Ji
references:
- https://patchstack.com/database/wordpress/plugin/botnet-attack-blocker/vulnerability/wordpress-botnet-attack-blocker-plugin-2-0-0-stored-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-31893
- https://wpscan.com/vulnerability/14734bf3-efe6-469e-99bc-454bad291e91/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/botnet-attack-blocker/botnet-attack-blocker-200-authenticated-subscriber-stored-cross-site-scripting-1
- https://github.com/advisories/GHSA-j2xm-j8hg-jmh2
- https://cve.imfht.com/vendor/cheesefather
---

# WordPress plugin Botnet Attack Blocker 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uWQS7Ct1TJngAxFRO-3K08-3uUM70cetYf50YqBuPTQMwa6Qfd8whlGwZ6jP8D-buFEcKgDPDdJHIKJIsakXifKFaBIKSBSow-xBGbFnSrOwS1Ji) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-02-19
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Botnet Attack Blocker 2.0.0版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/botnet-attack-blocker/vulnerability/wordpress-botnet-attack-blocker-plugin-2-0-0-stored-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-31893
- https://wpscan.com/vulnerability/14734bf3-efe6-469e-99bc-454bad291e91/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/botnet-attack-blocker/botnet-attack-blocker-200-authenticated-subscriber-stored-cross-site-scripting-1
- https://github.com/advisories/GHSA-j2xm-j8hg-jmh2
- https://cve.imfht.com/vendor/cheesefather
