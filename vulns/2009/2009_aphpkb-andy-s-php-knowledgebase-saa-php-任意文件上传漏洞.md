---
title: Aphpkb Andy's PHP Knowledgebase 'saa.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: php
product: PHP
published: '2009-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/R58_X7YFMxucHNtZnvwowN6y-c33JpHZAYcijezBErGOeCrVIbqXEONgGAI0DJqbuTtfGJllipvgjA8leDDkEQBuM_Yx6Z92ay44PG9dhi0T5Yk2wHJEwCqT
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6513
- https://www.exploit-db.com/exploits/7312
- https://www.cve.org/CVERecord?id=CVE-2008-6513
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46977
- https://cxsecurity.com/cveproduct/14971/aphpkb/
- https://cxsecurity.com/issue/WLB-2009030218
---

# Aphpkb Andy's PHP Knowledgebase 'saa.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R58_X7YFMxucHNtZnvwowN6y-c33JpHZAYcijezBErGOeCrVIbqXEONgGAI0DJqbuTtfGJllipvgjA8leDDkEQBuM_Yx6Z92ay44PG9dhi0T5Yk2wHJEwCqT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2009-03-24
- **PoC 状态**：Not yet public

## 描述

Andy's PHP Knowledgebas是一款使用MySQL驱动的知识库管理系统。Andy's PHP Knowledgebase (aphpkb) 0.92.9版本的saa.php中存在无限制文件上传漏洞。远程攻击者通过上传一个具有可执行扩展名的一个文件，并通过由authors.php所列出的一个链接来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6513
- https://www.exploit-db.com/exploits/7312
- https://www.cve.org/CVERecord?id=CVE-2008-6513
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46977
- https://cxsecurity.com/cveproduct/14971/aphpkb/
- https://cxsecurity.com/issue/WLB-2009030218
