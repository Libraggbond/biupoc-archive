---
title: WordPress plugin Import any XML or CSV File to WordPress PRO 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/q-sVLFxOymhE68-ajfIcrIu-4lhgZUQNEaKQ7HzyipJyhgv_k6YyyqlyyRA5Ji8KZT-TfszXX19pQbCJ8nlRGqyuvcgpo4D52Lig43cbFRS5CMjiKK8QNAZJ1jF5n2l3Cbo
references:
- https://wpscan.com/vulnerability/9e10d12a-5a70-4e67-b27e-2763377758a3/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-all-import/import-any-xml-or-csv-file-to-wordpress-345-cross-site-scripting
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-import-any-xml-or-csv-file-to-wordpress-cross-site-scripting-3-4-6/
- https://cve.imfht.com/detail/CVE-2021-24714?lang=en
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-import-any-xml-or-csv-file-to-wordpress-cross-site-scripting-3-6-2/
- https://cve.imfht.com/product/Import%20any%20XML%20or%20CSV%20File%20to%20WordPress
- https://wpscan.com/vulnerability/99484315-4bf9-4324-b6b0-e02a4bef1f7f/
- https://www.cve.org/CVERecord?id=CVE-2021-24714
---

# WordPress plugin Import any XML or CSV File to WordPress PRO 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q-sVLFxOymhE68-ajfIcrIu-4lhgZUQNEaKQ7HzyipJyhgv_k6YyyqlyyRA5Ji8KZT-TfszXX19pQbCJ8nlRGqyuvcgpo4D52Lig43cbFRS5CMjiKK8QNAZJ1jF5n2l3Cbo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-21
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Import any XML or CSV File to WordPress PRO 4.9.7版本及之前版本存在跨站脚本漏洞，该漏洞源于对用户的输入清理和输出转义不足。攻击者利用该漏洞可以在页面中注入任意 Web 脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/9e10d12a-5a70-4e67-b27e-2763377758a3/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-all-import/import-any-xml-or-csv-file-to-wordpress-345-cross-site-scripting
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-import-any-xml-or-csv-file-to-wordpress-cross-site-scripting-3-4-6/
- https://cve.imfht.com/detail/CVE-2021-24714?lang=en
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-import-any-xml-or-csv-file-to-wordpress-cross-site-scripting-3-6-2/
- https://cve.imfht.com/product/Import%20any%20XML%20or%20CSV%20File%20to%20WordPress
- https://wpscan.com/vulnerability/99484315-4bf9-4324-b6b0-e02a4bef1f7f/
- https://www.cve.org/CVERecord?id=CVE-2021-24714
