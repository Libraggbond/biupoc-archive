---
title: WordPress plugin WP Legal Pages 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FGrF_RC1zVFxcjL4alhQi6c7NFWtX2ZfB7K5YsESzqR3AbgwpNVPqXuKal222WvmBkjf1fE3HZrgjoSbULL3ZJKOsMj_Iwhq2mHIEudNAt7r9yI
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wplegalpages/privacy-policy-generator-terms-conditions-generator-wordpress-plugin-wp-legal-pages-327-cross-site-request-forgery
- https://www.knowsafe.com/ti/info/0/992117
- https://wpscan.com/plugin/wplegalpages/
- http://cvedetails.com/cve/cve-2024-12636
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/legal-pages/legal-pages-142-cross-site-request-forgery
- https://patchstack.com/database/Wordpress/Plugin/wplegalpages/vulnerabilities
- https://nvd.nist.gov/vuln/detail/CVE-2024-12636
---

# WordPress plugin WP Legal Pages 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FGrF_RC1zVFxcjL4alhQi6c7NFWtX2ZfB7K5YsESzqR3AbgwpNVPqXuKal222WvmBkjf1fE3HZrgjoSbULL3ZJKOsMj_Iwhq2mHIEudNAt7r9yI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP Legal Pages 3.2.7及之前版本存在跨站请求伪造漏洞，该漏洞源于create_popup_delete_process功能上缺少或不正确的随机数验证，这使得未经身份验证的攻击者可以通过伪造的请求删除弹出窗口。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wplegalpages/privacy-policy-generator-terms-conditions-generator-wordpress-plugin-wp-legal-pages-327-cross-site-request-forgery
- https://www.knowsafe.com/ti/info/0/992117
- https://wpscan.com/plugin/wplegalpages/
- http://cvedetails.com/cve/cve-2024-12636
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/legal-pages/legal-pages-142-cross-site-request-forgery
- https://patchstack.com/database/Wordpress/Plugin/wplegalpages/vulnerabilities
- https://nvd.nist.gov/vuln/detail/CVE-2024-12636
