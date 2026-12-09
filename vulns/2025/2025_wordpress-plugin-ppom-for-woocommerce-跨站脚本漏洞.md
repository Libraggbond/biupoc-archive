---
title: WordPress plugin PPOM for WooCommerce 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/u8SvR2nt032RI-cMqqk4Gfq0_1lFnXqua7H-CgJBlyRQplzMsHsFfPnjnkUVLDFeAiRTuA9KBQCQhHAxJoPNaw_qYCJDazW7hctWA1mzIXo0v9w
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/woocommerce-product-addon/ppom-for-woocommerce-3206-reflected-cross-site-scripting
- https://patchstack.com/database/Wordpress/Plugin/woocommerce-product-addon/vulnerability/wordpress-ppom-for-woocommerce-plugin-33-0-8-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/woocommerce-product-addon/ppom-for-woocommerce-3308-authenticated-administrator-stored-cross-site-scripting
- https://www.pluginvulnerabilities.com/2019/08/08/this-authenticated-persistent-xss-vulnerability-might-be-what-hackers-are-targeting-ppom-for-woocommerce-for/
- https://wpscan.com/vulnerability/9e092aad-0b36-45a9-8987-8d904b34fbb2/
- https://www.sxxdckj.com/cms/a/WordPress-PPOM-for-WooCommerce-plugin-kua-zhan-jue-ben-lou-dong.html
- https://www.cve.org/CVERecord?id=CVE-2025-24668
- https://patchstack.com/database/wordpress/plugin/woocommerce-product-addon/vulnerability/wordpress-ppom-for-woocommerce-plugin-33-0-8-cross-site-scripting-xss-vulnerability
---

# WordPress plugin PPOM for WooCommerce 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u8SvR2nt032RI-cMqqk4Gfq0_1lFnXqua7H-CgJBlyRQplzMsHsFfPnjnkUVLDFeAiRTuA9KBQCQhHAxJoPNaw_qYCJDazW7hctWA1mzIXo0v9w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin PPOM for WooCommerce 33.0.8版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/woocommerce-product-addon/ppom-for-woocommerce-3206-reflected-cross-site-scripting
- https://patchstack.com/database/Wordpress/Plugin/woocommerce-product-addon/vulnerability/wordpress-ppom-for-woocommerce-plugin-33-0-8-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/woocommerce-product-addon/ppom-for-woocommerce-3308-authenticated-administrator-stored-cross-site-scripting
- https://www.pluginvulnerabilities.com/2019/08/08/this-authenticated-persistent-xss-vulnerability-might-be-what-hackers-are-targeting-ppom-for-woocommerce-for/
- https://wpscan.com/vulnerability/9e092aad-0b36-45a9-8987-8d904b34fbb2/
- https://www.sxxdckj.com/cms/a/WordPress-PPOM-for-WooCommerce-plugin-kua-zhan-jue-ben-lou-dong.html
- https://www.cve.org/CVERecord?id=CVE-2025-24668
- https://patchstack.com/database/wordpress/plugin/woocommerce-product-addon/vulnerability/wordpress-ppom-for-woocommerce-plugin-33-0-8-cross-site-scripting-xss-vulnerability
