---
title: WordPress plugin WC Marketplace 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4oEdXsqgP2BGRSWtZvzmZecrwYtw-__pppBN073zlQ3LGV-jp72v4AUZAnUkH1ZEb5zB_hotqr3G3RRjPQyXRz-2dxnSuidlco1PWtw
references:
- https://avd.aliyun.com/detail?id=AVD-2025-24706
- https://cve.imfht.com/detail/CVE-2025-24706
- https://nvd.nist.gov/vuln/detail/CVE-2025-24706
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/dc-woocommerce-multi-vendor/wc-marketplace-4117-reflected-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2024-43213
- https://www.cve.org/CVERecord?id=CVE-2024-43213
- https://nvd.nist.gov/vuln/detail/CVE-2024-44009
- https://avd.aliyun.com/detail?id=AVD-2024-44009
- https://wpscan.com/vulnerability/825d1154-1588-4653-b6dc-9db2843ab7d4/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/dc-woocommerce-multi-vendor/multivendor-marketplace-solution-for-woocommerce-wc-marketplace-38118-reflected-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2024-43213
---

# WordPress plugin WC Marketplace 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4oEdXsqgP2BGRSWtZvzmZecrwYtw-__pppBN073zlQ3LGV-jp72v4AUZAnUkH1ZEb5zB_hotqr3G3RRjPQyXRz-2dxnSuidlco1PWtw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WC Marketplace 4.2.13版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-24706
- https://cve.imfht.com/detail/CVE-2025-24706
- https://nvd.nist.gov/vuln/detail/CVE-2025-24706
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/dc-woocommerce-multi-vendor/wc-marketplace-4117-reflected-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2024-43213
- https://www.cve.org/CVERecord?id=CVE-2024-43213
- https://nvd.nist.gov/vuln/detail/CVE-2024-44009
- https://avd.aliyun.com/detail?id=AVD-2024-44009
- https://wpscan.com/vulnerability/825d1154-1588-4653-b6dc-9db2843ab7d4/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/dc-woocommerce-multi-vendor/multivendor-marketplace-solution-for-woocommerce-wc-marketplace-38118-reflected-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2024-43213
