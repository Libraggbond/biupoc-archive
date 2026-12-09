---
title: PHPG Upload "form_upload.php" 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: php
product: PHP
published: '2009-02-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_O__gOQIbfv9wKBPnDSVWz7s4PPXU4XnZKxV6G8HCqVzEKPgnRP9fI8KIZAoDrSSRwnbl74hgNQuTBQ-837dPg5AtKZrORBdj9RJScU
references:
- https://cve.imfht.com/detail/CVE-2008-6207
- https://cve.imfht.com/detail/CVE-2008-6207?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2008-6207
- https://cve.yack.one/vendors/phpg-upload
- https://www.wafai.cn/vulnerabilities/CVE-2008-6207
---

# PHPG Upload "form_upload.php" 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_O__gOQIbfv9wKBPnDSVWz7s4PPXU4XnZKxV6G8HCqVzEKPgnRP9fI8KIZAoDrSSRwnbl74hgNQuTBQ-837dPg5AtKZrORBdj9RJScU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2009-02-20
- **PoC 状态**：Not yet public

## 描述

PHPG Upload 1.0版本的form_upload.php中存在无限制文件上传漏洞。远程验证用户通过上传一个具有可执行扩展名的文件，并借助对该文件提交一个直接的请求来访问，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2008-6207
- https://cve.imfht.com/detail/CVE-2008-6207?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2008-6207
- https://cve.yack.one/vendors/phpg-upload
- https://www.wafai.cn/vulnerabilities/CVE-2008-6207
