---
title: WordPress plugin QR Code Generator 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4Apzn9IOlpkEtlcBy-aM_bBa-qytBcVUrQUBpyENZzmfp8SxrcckEgZfF3qn1NOFEbBVZxTnlzcYHrKLz36RuVKZVBxNvnVoIQjIDPJqwtQ
references:
- https://cve.imfht.com/detail/CVE-2025-23831
- https://patchstack.com/database/wordpress/plugin/qrcode-wprhe/vulnerability/wordpress-qr-code-generator-plugin-1-2-6-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/3c365d0b-abd4-4e75-b803-9d84fd22cb88/
- https://cve.imfht.com/detail/CVE-2025-23864
- https://avd.aliyun.com/detail?id=AVD-2025-23864
- https://patchstack.com/database/Wordpress/Plugin/flex-qr-code-generator/vulnerability/wordpress-flex-qr-code-generator-plugin-1-2-8-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wcs-qr-code-generator/wcs-qr-code-generator-10-authenticated-contributor-stored-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2025-23831
---

# WordPress plugin QR Code Generator 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4Apzn9IOlpkEtlcBy-aM_bBa-qytBcVUrQUBpyENZzmfp8SxrcckEgZfF3qn1NOFEbBVZxTnlzcYHrKLz36RuVKZVBxNvnVoIQjIDPJqwtQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin QR Code Generator 1.2.6版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-23831
- https://patchstack.com/database/wordpress/plugin/qrcode-wprhe/vulnerability/wordpress-qr-code-generator-plugin-1-2-6-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/3c365d0b-abd4-4e75-b803-9d84fd22cb88/
- https://cve.imfht.com/detail/CVE-2025-23864
- https://avd.aliyun.com/detail?id=AVD-2025-23864
- https://patchstack.com/database/Wordpress/Plugin/flex-qr-code-generator/vulnerability/wordpress-flex-qr-code-generator-plugin-1-2-8-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wcs-qr-code-generator/wcs-qr-code-generator-10-authenticated-contributor-stored-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2025-23831
