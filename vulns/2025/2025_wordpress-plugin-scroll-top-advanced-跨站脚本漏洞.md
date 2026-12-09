---
title: WordPress plugin Scroll Top Advanced 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LGPSAFNabMiaLtKc_jaSGOXUEAFoc1pvz6DhhBRoUqMguylxx7GMe1qp26PBafvekcSJM54JLcqy4VdoV9yjJbeEhPurQNFaMj1qB4Xm1Uc58w
references:
- https://wpscan.com/vulnerability/ff3edf96-a9ae-4ae3-b678-9987eb1974ab/
- https://patchstack.com/database/Wordpress/Plugin/scroll-top-advanced/vulnerability/wordpress-scroll-top-advanced-plugin-2-5-stored-cross-site-scripting-xss-vulnerability
- https://cve.imfht.com/detail/CVE-2025-23444
- https://www.nsfocus.net/vulndb/128623
- https://cve.imfht.com/product/Scroll%20Top%20Advanced
- https://github.com/advisories/GHSA-59g4-gqx2-3vjx
- https://cve.akaoma.com/cve-2025-23444
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2025-23444
- https://patchstack.com/database/wordpress/plugin/scroll-top-advanced/vulnerabilities
---

# WordPress plugin Scroll Top Advanced 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LGPSAFNabMiaLtKc_jaSGOXUEAFoc1pvz6DhhBRoUqMguylxx7GMe1qp26PBafvekcSJM54JLcqy4VdoV9yjJbeEhPurQNFaMj1qB4Xm1Uc58w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Scroll Top Advanced 2.5版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/ff3edf96-a9ae-4ae3-b678-9987eb1974ab/
- https://patchstack.com/database/Wordpress/Plugin/scroll-top-advanced/vulnerability/wordpress-scroll-top-advanced-plugin-2-5-stored-cross-site-scripting-xss-vulnerability
- https://cve.imfht.com/detail/CVE-2025-23444
- https://www.nsfocus.net/vulndb/128623
- https://cve.imfht.com/product/Scroll%20Top%20Advanced
- https://github.com/advisories/GHSA-59g4-gqx2-3vjx
- https://cve.akaoma.com/cve-2025-23444
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2025-23444
- https://patchstack.com/database/wordpress/plugin/scroll-top-advanced/vulnerabilities
