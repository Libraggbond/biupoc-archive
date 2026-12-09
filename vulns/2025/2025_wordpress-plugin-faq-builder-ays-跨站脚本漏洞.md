---
title: WordPress plugin FAQ Builder AYS 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: FAQ Builder AYS
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yRENxyDhpTw8xo2PV-Xt_G4yL7qLhjamwOu0ohq4OSmuQk3P54Gl5VW0OZgAQd8UV-SDfqTnVQbK0Z7LcYtxjS_q6wocfqtbKGAd-xHO
references:
- https://nvd.nist.gov/vuln/detail/CVE-2026-25346
- https://patchstack.com/database/wordpress/plugin/faq-builder-ays/vulnerability/wordpress-faq-builder-ays-plugin-1-8-2-cross-site-scripting-xss-vulnerability
- https://wp-firewall.com/zh_cn/securing-faq-builder-ays-against-xss-published-on-2026-03-22-cve-2026-25346/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/faq-builder-ays/faq-builder-ays-182-unauthenticated-stored-cross-site-scripting
- https://www.sentinelone.com/vulnerability-database/cve-2026-25346/
- https://www.rapid7.com/db/vulnerabilities/faq-builder-ays-plugin-cve-2026-25346/
- https://atomicedge.io/cve-proof/cve-2026-25346-faq-builder-ays-version-1-8-2-high-vulnerability-proof-of-concept/
- https://managed-wp.com/latest-wordpress-plugin-vulnerabilities/securing-faq-builder-ays-against-xss-cve202625346-2026-03-22/
---

# WordPress plugin FAQ Builder AYS 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yRENxyDhpTw8xo2PV-Xt_G4yL7qLhjamwOu0ohq4OSmuQk3P54Gl5VW0OZgAQd8UV-SDfqTnVQbK0Z7LcYtxjS_q6wocfqtbKGAd-xHO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：FAQ Builder AYS
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin FAQ Builder AYS 1.7.3版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2026-25346
- https://patchstack.com/database/wordpress/plugin/faq-builder-ays/vulnerability/wordpress-faq-builder-ays-plugin-1-8-2-cross-site-scripting-xss-vulnerability
- https://wp-firewall.com/zh_cn/securing-faq-builder-ays-against-xss-published-on-2026-03-22-cve-2026-25346/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/faq-builder-ays/faq-builder-ays-182-unauthenticated-stored-cross-site-scripting
- https://www.sentinelone.com/vulnerability-database/cve-2026-25346/
- https://www.rapid7.com/db/vulnerabilities/faq-builder-ays-plugin-cve-2026-25346/
- https://atomicedge.io/cve-proof/cve-2026-25346-faq-builder-ays-version-1-8-2-high-vulnerability-proof-of-concept/
- https://managed-wp.com/latest-wordpress-plugin-vulnerabilities/securing-faq-builder-ays-against-xss-cve202625346-2026-03-22/
