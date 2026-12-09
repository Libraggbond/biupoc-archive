---
title: WordPress plugin Import WP – Export and Import CSV and XML files to WordPress 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8wzfIp1GyaLeC0EJb4esrYH76dGAZqEnTaaU0l4irCwj9bv1ozZB_9q0ENJ9v8mFQkVeW5p35eKzUGc2qy-hXNeRgeif-0jh_Sxln3IGjmwuzifmQeEn2QWzzi3UZ4zvKQXluOKg6EM
references:
- https://www.knowsafe.com/ti/info/0/993139
- https://cve.imfht.com/product/Import%20WP%20%E2%80%93%20Export%20and%20Import%20CSV%20and%20XML%20files%20to%20WordPress
- https://www.nsfocus.net/vulndb/114675
- https://wpscan.com/vulnerability/f8c41704-7196-4e7b-b895-182021fc95ea/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/jc-importer/import-wp-export-and-import-csv-and-xml-files-to-wordpress-2145-unauthenticated-sensitive-information-exposure-through-unprotected-directory
- https://nvd.nist.gov/vuln/detail/CVE-2025-12894
- https://patchstack.com/database/wordpress/plugin/jc-importer/vulnerability/wordpress-import-wp-export-and-import-csv-and-xml-files-to-wordpress-plugin-2-14-5-unauthenticated-sensitive-information-exposure-through-unprotected-directory-vulnerability
- https://github.com/advisories/GHSA-895g-f6m8-v3j8
---

# WordPress plugin Import WP – Export and Import CSV and XML files to WordPress 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8wzfIp1GyaLeC0EJb4esrYH76dGAZqEnTaaU0l4irCwj9bv1ozZB_9q0ENJ9v8mFQkVeW5p35eKzUGc2qy-hXNeRgeif-0jh_Sxln3IGjmwuzifmQeEn2QWzzi3UZ4zvKQXluOKg6EM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Import WP – Export and Import CSV and XML files to WordPress 2.14.5版本及之前版本存在信息泄露漏洞，该漏洞源于包含一个敏感信息暴露漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/993139
- https://cve.imfht.com/product/Import%20WP%20%E2%80%93%20Export%20and%20Import%20CSV%20and%20XML%20files%20to%20WordPress
- https://www.nsfocus.net/vulndb/114675
- https://wpscan.com/vulnerability/f8c41704-7196-4e7b-b895-182021fc95ea/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/jc-importer/import-wp-export-and-import-csv-and-xml-files-to-wordpress-2145-unauthenticated-sensitive-information-exposure-through-unprotected-directory
- https://nvd.nist.gov/vuln/detail/CVE-2025-12894
- https://patchstack.com/database/wordpress/plugin/jc-importer/vulnerability/wordpress-import-wp-export-and-import-csv-and-xml-files-to-wordpress-plugin-2-14-5-unauthenticated-sensitive-information-exposure-through-unprotected-directory-vulnerability
- https://github.com/advisories/GHSA-895g-f6m8-v3j8
