---
title: Maran PHP Forum Forum_write.PHP 任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: php
product: PHP
published: '2007-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VYrNHPZD3IFPqzE9eXl_OhCcabrrd1xHjM97Yu5zD3vU0A0uyYUvpFA2JFHP_3G0T19HhINiCZR2ZpVMJgFchW_n6hqX9J6Kqn2jTQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2007-2182
- https://cve.imfht.com/detail/CVE-2007-2182?lang=en
- https://www.exploit-db.com/exploits/3775
- https://zone.ci/aliyun/ali_nvd/226817.html
- https://cve.imfht.com/detail/CVE-2007-2184?lang=en
---

# Maran PHP Forum Forum_write.PHP 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VYrNHPZD3IFPqzE9eXl_OhCcabrrd1xHjM97Yu5zD3vU0A0uyYUvpFA2JFHP_3G0T19HhINiCZR2ZpVMJgFchW_n6hqX9J6Kqn2jTQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2007-04-25
- **PoC 状态**：Not yet public

## 描述

Maran PHP Forum的forum_write.php文件中存在未限制文件上传漏洞。远程攻击者可以借助页参数中的文件名里的拖动的%00，上传和运行任意的PHP文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2007-2182
- https://cve.imfht.com/detail/CVE-2007-2182?lang=en
- https://www.exploit-db.com/exploits/3775
- https://zone.ci/aliyun/ali_nvd/226817.html
- https://cve.imfht.com/detail/CVE-2007-2184?lang=en
