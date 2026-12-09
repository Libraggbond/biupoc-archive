---
title: WordPress Wp Downloads Manager Module 'upload.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: wordpress
product: WordPress
published: '2008-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/x5TNUl_x-1IhgslkBCJTQFz0SgDxII3to64FuRR0f7Qqkeg2ZVSmEDpWfcycvX93YOcY3XA-KDfquc1vetZvoigfczGojuJ-LjUavb3ZszoR4C24zt85lJDOq7bAhrQKnaP3
references:
- https://vulners.com/seebug/SSV:3722
- https://nvd.nist.gov/vuln/detail/CVE-2008-3362
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-downloads-manager-upload-php-arbitrary-file-upload-0-2
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-downloads-manager-upload-php-arbitrary-file-upload-0-2/
- https://github.com/advisories/GHSA-35hv-q2xv-q24x
- https://vulmon.com/searchpage?q=wordpress+wp+downloads+manager+0.2
---

# WordPress Wp Downloads Manager Module 'upload.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x5TNUl_x-1IhgslkBCJTQFz0SgDxII3to64FuRR0f7Qqkeg2ZVSmEDpWfcycvX93YOcY3XA-KDfquc1vetZvoigfczGojuJ-LjUavb3ZszoR4C24zt85lJDOq7bAhrQKnaP3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：WordPress
- **收录日期**：2008-07-31
- **PoC 状态**：Not yet public

## 描述

WordPress是一种使用PHP语言开发的博客平台，用户可以在支持PHP和MySQL 数据库的服务器上架设自己的网志。 WordPress Giulio Ganci Wp Downloads Manager模块0.2版本存在未限制文件上传漏洞。远程攻击者可以借助upfile参数先上传一个文件执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vulners.com/seebug/SSV:3722
- https://nvd.nist.gov/vuln/detail/CVE-2008-3362
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-downloads-manager-upload-php-arbitrary-file-upload-0-2
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-downloads-manager-upload-php-arbitrary-file-upload-0-2/
- https://github.com/advisories/GHSA-35hv-q2xv-q24x
- https://vulmon.com/searchpage?q=wordpress+wp+downloads+manager+0.2
