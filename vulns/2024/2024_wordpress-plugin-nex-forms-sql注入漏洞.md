---
title: WordPress plugin NEX-Forms SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: wordpress
product: NEX-Forms
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cdFaiS47b3cUqN1KduGPF3zUJXpx-sv1KZsTV0qy6H5D8Lo3vni85h4ZNB2jwLKMtSnllz_Ecx_yegrSWXej3onx3A
references:
- https://nvd.nist.gov/vuln/detail/CVE-2026-7046
- https://patchstack.com/database/wordpress/plugin/nex-forms-express-wp-form-builder/vulnerability/wordpress-nex-forms-ultimate-forms-plugin-for-wordpress-plugin-9-1-12-authenticated-administrator-sql-injection-vulnerability
- https://wpscan.com/vulnerability/8acc0fc6-efe6-4662-b9ac-6342a7823328
- https://github.com/ehtec/nex-forms-exploit
- https://www.exploit-db.com/exploits/36800
- https://nvd.nist.gov/vuln/detail/CVE-2022-3142
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/nex-forms-express-wp-form-builder/nex-forms-ultimate-forms-plugin-for-wordpress-9112-authenticated-administrator-sql-injection-via-table-parameter
- https://cve.imfht.com/poc_detail/fc881a90ea288c438d37d2d02a962cb350feba60?lang=en
- https://zone.ci/aliyun/ali_nvd/32237.html
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/nex-forms-express-wp-form-builder/nex-forms-ultimate-forms-plugin-for-wordpress-916-authenticated-admin-sql-injection
---

# WordPress plugin NEX-Forms SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cdFaiS47b3cUqN1KduGPF3zUJXpx-sv1KZsTV0qy6H5D8Lo3vni85h4ZNB2jwLKMtSnllz_Ecx_yegrSWXej3onx3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：NEX-Forms
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin NEX-Forms 8.7.13版本及之前版本存在SQL注入漏洞，该漏洞源于对用户提供的参数转义不足，以及对现有 SQL 查询准备不足。攻击者利用该漏洞可以从数据库中提取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2026-7046
- https://patchstack.com/database/wordpress/plugin/nex-forms-express-wp-form-builder/vulnerability/wordpress-nex-forms-ultimate-forms-plugin-for-wordpress-plugin-9-1-12-authenticated-administrator-sql-injection-vulnerability
- https://wpscan.com/vulnerability/8acc0fc6-efe6-4662-b9ac-6342a7823328
- https://github.com/ehtec/nex-forms-exploit
- https://www.exploit-db.com/exploits/36800
- https://nvd.nist.gov/vuln/detail/CVE-2022-3142
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/nex-forms-express-wp-form-builder/nex-forms-ultimate-forms-plugin-for-wordpress-9112-authenticated-administrator-sql-injection-via-table-parameter
- https://cve.imfht.com/poc_detail/fc881a90ea288c438d37d2d02a962cb350feba60?lang=en
- https://zone.ci/aliyun/ali_nvd/32237.html
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/nex-forms-express-wp-form-builder/nex-forms-ultimate-forms-plugin-for-wordpress-916-authenticated-admin-sql-injection
