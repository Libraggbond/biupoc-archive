---
title: WordPress plugin MapPress Maps for WordPress 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eFEBGgjGVrmZGotEbtKKpaXD4Xjx_bOzU0dpsE6DSZ_Em0e0tUhT3emxMdeGHZI5lrETtjkMAUdLd1EU7Csv1Z4iUKUPh1xwzJNm-A
references:
- https://wpscan.com/vulnerability/a8bfdbbf-6963-4fab-826a-6be770ac72c3/
- https://www.wordfence.com/blog/2020/04/critical-vulnerabilities-patched-in-mappress-maps-plugin/
- https://patchstack.com/database/wordpress/plugin/mappress-google-maps-for-wordpress/vulnerability/wordpress-mappress-maps-for-wordpress-plugin-2-94-10-admin-stored-xss-vulnerability
- https://www.nsfocus.net/vulndb/118735
- https://cve.imfht.com/product/MapPress%20Maps%20for%20WordPress
- https://wordpress.org/plugins/mappress-google-maps-for-wordpress/
- https://www.cnvd.org.cn/patchInfo/show/350066
- https://www.sxxdckj.com/cms/a/WordPress-MapPress-Maps-plugin-kua-zhan-jue-ben-lou-dong.html
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mappress-google-maps-for-wordpress/mappress-maps-for-wordpress-2941-authenticated-contributor-stored-cross-site-scripting-via-map-block
- https://patchstack.com/database/wordpress/plugin/mappress-google-maps-for-wordpress/vulnerability/wordpress-mappress-maps-for-wordpress-plugin-2-94-1-authenticated-contributor-stored-cross-site-scripting-via-map-block-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-2055
- https://www.cvedetails.com/cve/CVE-2023-6524/
- https://access.redhat.com/security/cve/cve-2023-4840
---

# WordPress plugin MapPress Maps for WordPress 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eFEBGgjGVrmZGotEbtKKpaXD4Xjx_bOzU0dpsE6DSZ_Em0e0tUhT3emxMdeGHZI5lrETtjkMAUdLd1EU7Csv1Z4iUKUPh1xwzJNm-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin MapPress Maps for WordPress 2.94.1版本及之前版本存在跨站脚本漏洞，该漏洞源于通过插件的Map块可以进行存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/a8bfdbbf-6963-4fab-826a-6be770ac72c3/
- https://www.wordfence.com/blog/2020/04/critical-vulnerabilities-patched-in-mappress-maps-plugin/
- https://patchstack.com/database/wordpress/plugin/mappress-google-maps-for-wordpress/vulnerability/wordpress-mappress-maps-for-wordpress-plugin-2-94-10-admin-stored-xss-vulnerability
- https://www.nsfocus.net/vulndb/118735
- https://cve.imfht.com/product/MapPress%20Maps%20for%20WordPress
- https://wordpress.org/plugins/mappress-google-maps-for-wordpress/
- https://www.cnvd.org.cn/patchInfo/show/350066
- https://www.sxxdckj.com/cms/a/WordPress-MapPress-Maps-plugin-kua-zhan-jue-ben-lou-dong.html
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mappress-google-maps-for-wordpress/mappress-maps-for-wordpress-2941-authenticated-contributor-stored-cross-site-scripting-via-map-block
- https://patchstack.com/database/wordpress/plugin/mappress-google-maps-for-wordpress/vulnerability/wordpress-mappress-maps-for-wordpress-plugin-2-94-1-authenticated-contributor-stored-cross-site-scripting-via-map-block-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-2055
- https://www.cvedetails.com/cve/CVE-2023-6524/
- https://access.redhat.com/security/cve/cve-2023-4840
