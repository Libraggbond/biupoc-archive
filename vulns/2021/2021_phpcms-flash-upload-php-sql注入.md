---
title: phpcms flash_upload.php-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bKKNSe4r-36fthlMBzHqmnv51XRZKQQq1bqslBz_fqqnwX-JKGbOhFB-R1fsViUDvWtmf2e7HGqS
references:
- https://www.ddpoc.com/DVB-2021-1337.html
---

# phpcms flash_upload.php-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bKKNSe4r-36fthlMBzHqmnv51XRZKQQq1bqslBz_fqqnwX-JKGbOhFB-R1fsViUDvWtmf2e7HGqS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】phpcms 【涉及版本】2008 V2 【漏洞描述】该应用include/admin/model_field.class.php中存在SQL注入漏洞。远程攻击者可以借助向flash_upload.php传递的modelid参数执行任意SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1337.html
