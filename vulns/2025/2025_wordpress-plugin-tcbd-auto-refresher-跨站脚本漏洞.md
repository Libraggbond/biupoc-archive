---
title: WordPress plugin TCBD Auto Refresher 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: TCBD Auto Refresher
published: '2025-01-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kH5kWKLNXSritr04X7ULQWlxmeajYmxtcR9KOKJOCl3Ea0gsDhOxZQ0AZq6j4SAluudesK_j18cmKPQbzcywiArsWKebqkQT7P4mRMzAoU8
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-12519
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tcbd-auto-refresher/tcbd-auto-refresher-20-authenticated-contributor-stored-cross-site-scripting
- https://cert.kenet.or.ke/cve-2024-12519-wordpress-tcbd-auto-refresher-stored-xss
- https://solidwp.com/blog/wordpress-vulnerability-report-january-15-2025/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tcbd-auto-refresher
---

# WordPress plugin TCBD Auto Refresher 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kH5kWKLNXSritr04X7ULQWlxmeajYmxtcR9KOKJOCl3Ea0gsDhOxZQ0AZq6j4SAluudesK_j18cmKPQbzcywiArsWKebqkQT7P4mRMzAoU8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：TCBD Auto Refresher
- **收录日期**：2025-01-13
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin TCBD Auto Refresher 2.0版本及之前版本存在跨站脚本漏洞，该漏洞源于tcbd_auto_refresh参数对用户提供的属性的输入清理和输出转义不足，导致存储型跨站脚本问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-12519
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tcbd-auto-refresher/tcbd-auto-refresher-20-authenticated-contributor-stored-cross-site-scripting
- https://cert.kenet.or.ke/cve-2024-12519-wordpress-tcbd-auto-refresher-stored-xss
- https://solidwp.com/blog/wordpress-vulnerability-report-january-15-2025/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tcbd-auto-refresher
