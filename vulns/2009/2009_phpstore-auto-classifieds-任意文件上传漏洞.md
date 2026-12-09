---
title: phpstore auto_classifieds 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: php
product: PHP
published: '2009-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OubuJkQsy_yXFjWP1pfPZTeMQOc91VBKvaKmmM7r3A57eADeItqykxLnF2BlG5M4AIZv3psBl_2qcUS8MZ7YbUf-9HANqnfpMgLev88
references:
- https://cve.imfht.com/detail/CVE-2008-6929
- https://nvd.nist.gov/vuln/detail/CVE-2008-6929
- https://www.secualive.jp/en/feed/vulnerability/?search_display_number=10&page_jvn=24168&page_nvd=28385
---

# phpstore auto_classifieds 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OubuJkQsy_yXFjWP1pfPZTeMQOc91VBKvaKmmM7r3A57eADeItqykxLnF2BlG5M4AIZv3psBl_2qcUS8MZ7YbUf-9HANqnfpMgLev88) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2009-08-12
- **PoC 状态**：Not yet public

## 描述

PHPStore Auto Classifieds的任意文件上传漏洞。 远程认证用户通过上传一个具有例如logo那样的可执行扩展名的一个文件并向cars/cars_images/的文件提交一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2008-6929
- https://nvd.nist.gov/vuln/detail/CVE-2008-6929
- https://www.secualive.jp/en/feed/vulnerability/?search_display_number=10&page_jvn=24168&page_nvd=28385
