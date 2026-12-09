---
title: WordPress plugin Comments Import & Export 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rsF8TtCWvOlS_JCC1Qxtoh7z1I1k1kh20iqkqCJ5HOgkIWve0aw3zZmektiZq663272d-s_I-H2i20qAb1r3fLh7N5XStglxegYNMoLZuTvifA
references:
- https://wpscan.com/vulnerability/37c9e796-d2c3-41b6-b6d3-c5ed9f07a294/
- https://solidwp.com/blog/wordpress-vulnerability-report-june-4-2025/
- https://hossted.com/knowledge-base/newsflash/business-and-enterprise-solutions/cms/wordpress-authenticated-xss-vulnerability-in-wordpress-comments-import-export-plugin/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/comments-import-export-woocommerce/wordpress-comments-import-export-235-cross-site-request-forgery
- https://nvd.nist.gov/vuln/detail/CVE-2025-3919
---

# WordPress plugin Comments Import & Export 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rsF8TtCWvOlS_JCC1Qxtoh7z1I1k1kh20iqkqCJ5HOgkIWve0aw3zZmektiZq663272d-s_I-H2i20qAb1r3fLh7N5XStglxegYNMoLZuTvifA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-06-06
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Comments Import & Export 2.4.3及之前版本存在跨站脚本漏洞，该漏洞源于能力检查缺失和清理转义不足，可能导致跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/37c9e796-d2c3-41b6-b6d3-c5ed9f07a294/
- https://solidwp.com/blog/wordpress-vulnerability-report-june-4-2025/
- https://hossted.com/knowledge-base/newsflash/business-and-enterprise-solutions/cms/wordpress-authenticated-xss-vulnerability-in-wordpress-comments-import-export-plugin/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/comments-import-export-woocommerce/wordpress-comments-import-export-235-cross-site-request-forgery
- https://nvd.nist.gov/vuln/detail/CVE-2025-3919
