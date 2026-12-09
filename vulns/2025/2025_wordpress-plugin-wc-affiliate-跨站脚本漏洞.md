---
title: WordPress plugin WC Affiliate 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IpTY7gSjM8TTyDo46mqMDuYSowBW49MZoPiT_UWd4x_zP6hGCODl2Bz6i_kpP0-rE5_zqgrju4-uwfrJsbuOSdFtD2Mfqf8SPmXh
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-12321
- https://wpscan.com/vulnerability/d4c55d30-1c15-41ee-95e0-670891d67684/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wc-affiliate/wc-affiliate-a-complete-woocommerce-affiliate-plugin-24-reflected-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2024-12321
- https://patchstack.com/database/wordpress/plugin/wc-affiliate/vulnerability/wordpress-wc-affiliate-plugin-2-4-reflected-xss-vulnerability
- https://www.knowsafe.com/ti/info/0/993166
- https://nvd.nist.gov/vuln/detail/CVE-2024-12334
- https://cve.imfht.com/detail/CVE-2024-12334
---

# WordPress plugin WC Affiliate 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IpTY7gSjM8TTyDo46mqMDuYSowBW49MZoPiT_UWd4x_zP6hGCODl2Bz6i_kpP0-rE5_zqgrju4-uwfrJsbuOSdFtD2Mfqf8SPmXh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WC Affiliate 2.4及之前版本存在跨站脚本漏洞，该漏洞源于输入清理和输出转义不足，容易受到跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-12321
- https://wpscan.com/vulnerability/d4c55d30-1c15-41ee-95e0-670891d67684/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wc-affiliate/wc-affiliate-a-complete-woocommerce-affiliate-plugin-24-reflected-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2024-12321
- https://patchstack.com/database/wordpress/plugin/wc-affiliate/vulnerability/wordpress-wc-affiliate-plugin-2-4-reflected-xss-vulnerability
- https://www.knowsafe.com/ti/info/0/993166
- https://nvd.nist.gov/vuln/detail/CVE-2024-12334
- https://cve.imfht.com/detail/CVE-2024-12334
