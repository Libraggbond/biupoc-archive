---
title: WordPress plugin Page Builder Features 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fFtnUNgw5FERWX6MAIB6OYO-OSnTprgT-GCOKq_e-gmk-EsxehxCv4lcTqy0pSnxNVkeGmenCaYP56IFLPhWaXZhIbjAzoW0LAHbAQ1WVCvh1g
references:
- https://wpscan.com/vulnerability/deba8aa7-d2e1-4934-87ec-4b59d50f9d26/
- https://cve.imfht.com/detail/CVE-2024-2273?lang=en
- https://www.cvedetails.com/cve/CVE-2024-2919/
- https://patchstack.com/database/wordpress/plugin/kadence-blocks/vulnerability/wordpress-gutenberg-blocks-by-kadence-blocks-page-builder-features-plugin-3-2-34-authenticated-contributor-stored-cross-site-scripting-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/kadence-blocks/kadence-blocks-gutenberg-blocks-for-page-builder-features-3510-authenticated-contributor-stored-cross-site-scripting-via-redirecturl-parameter
- https://wpscan.com/vulnerability/0d0df733-5bcb-40a6-8a04-24c5133dc3e9/
- https://nvd.nist.gov/vuln/detail/cve-2024-2919
- https://cve.imfht.com/detail/CVE-2024-5289?lang=en
- https://wpscan.com/vulnerability/431600ea-a5b9-4b4f-97bd-7c7aede2893d/
- https://www.knowsafe.com/ti/info/0/993977
- https://cve.imfht.com/detail/CVE-2025-1291
---

# WordPress plugin Page Builder Features 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fFtnUNgw5FERWX6MAIB6OYO-OSnTprgT-GCOKq_e-gmk-EsxehxCv4lcTqy0pSnxNVkeGmenCaYP56IFLPhWaXZhIbjAzoW0LAHbAQ1WVCvh1g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-13
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Page Builder Features 3.4.2版本及之前版本存在跨站脚本漏洞，该漏洞源于输入清理和输出转义不足，导致存储型跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/deba8aa7-d2e1-4934-87ec-4b59d50f9d26/
- https://cve.imfht.com/detail/CVE-2024-2273?lang=en
- https://www.cvedetails.com/cve/CVE-2024-2919/
- https://patchstack.com/database/wordpress/plugin/kadence-blocks/vulnerability/wordpress-gutenberg-blocks-by-kadence-blocks-page-builder-features-plugin-3-2-34-authenticated-contributor-stored-cross-site-scripting-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/kadence-blocks/kadence-blocks-gutenberg-blocks-for-page-builder-features-3510-authenticated-contributor-stored-cross-site-scripting-via-redirecturl-parameter
- https://wpscan.com/vulnerability/0d0df733-5bcb-40a6-8a04-24c5133dc3e9/
- https://nvd.nist.gov/vuln/detail/cve-2024-2919
- https://cve.imfht.com/detail/CVE-2024-5289?lang=en
- https://wpscan.com/vulnerability/431600ea-a5b9-4b4f-97bd-7c7aede2893d/
- https://www.knowsafe.com/ti/info/0/993977
- https://cve.imfht.com/detail/CVE-2025-1291
