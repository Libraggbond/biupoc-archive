---
title: WordPress plugin Active Products Tables for WooCommerce 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NEBUwsxX_jOMNgpmsb7Jt8fXFrwtJ5QHvqSmg-JZkPIT4KGIvR83ahEE5PHVmPcomoKLx9GbwQP_hdl2j4_T4H2qsjxgwpAPhHl3gmhx4fv8H4BMKnKry7OW-cwhQhORijX0t6Y
references:
- https://patchstack.com/database/Wordpress/Plugin/profit-products-tables-for-woocommerce/vulnerability/wordpress-active-products-tables-for-woocommerce-plugin-1-0-7-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2026-32450
- https://www.sentinelone.com/vulnerability-database/cve-2026-32450/
- https://vulners.com/cnvd/CNVD-2026-14384
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/profit-products-tables-for-woocommerce/active-products-tables-for-woocommerce-use-constructor-to-create-tables-1066-reflected-cross-site-scripting
- https://wpscan.com/vulnerability/c2c7b1e8-8f44-481a-bd7c-ed1ed2e2fd39/
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-active-products-tables-for-woocommerce-best-and-professional-products-tables-for-woocommerce-store-cross-site-scripting-1-0-3-1/
- https://hackhalt.com/threat/cve-2025-0864-active-products-tables-for-woocommerce/
---

# WordPress plugin Active Products Tables for WooCommerce 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NEBUwsxX_jOMNgpmsb7Jt8fXFrwtJ5QHvqSmg-JZkPIT4KGIvR83ahEE5PHVmPcomoKLx9GbwQP_hdl2j4_T4H2qsjxgwpAPhHl3gmhx4fv8H4BMKnKry7OW-cwhQhORijX0t6Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Active Products Tables for WooCommerce 1.0.6.4版本及之前版本存在跨站脚本漏洞，该漏洞源于通过插件的woot_button函数存储型可以进行跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/Wordpress/Plugin/profit-products-tables-for-woocommerce/vulnerability/wordpress-active-products-tables-for-woocommerce-plugin-1-0-7-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2026-32450
- https://www.sentinelone.com/vulnerability-database/cve-2026-32450/
- https://vulners.com/cnvd/CNVD-2026-14384
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/profit-products-tables-for-woocommerce/active-products-tables-for-woocommerce-use-constructor-to-create-tables-1066-reflected-cross-site-scripting
- https://wpscan.com/vulnerability/c2c7b1e8-8f44-481a-bd7c-ed1ed2e2fd39/
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-active-products-tables-for-woocommerce-best-and-professional-products-tables-for-woocommerce-store-cross-site-scripting-1-0-3-1/
- https://hackhalt.com/threat/cve-2025-0864-active-products-tables-for-woocommerce/
