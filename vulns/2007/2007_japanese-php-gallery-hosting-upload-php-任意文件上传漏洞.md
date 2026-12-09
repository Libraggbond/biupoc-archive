---
title: Japanese PHP Gallery Hosting 'upload.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: php
product: PHP
published: '2007-10-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ofGBpjTJn9UmbAih3oUHhOFuAKmfkfYdSVhvmg98vI7emSNqAxofou_BuuRmXFqild5fcDlujhAqbBn_drV1Syav5lO1XP0CRj0TOAXrgrY9DKUFnmH4LwulA0rw
references:
- https://www.cve.org/CVERecord?id=CVE-2007-5733
- https://cve.imfht.com/detail/CVE-2007-5733?lang=en
- https://cxsecurity.com/issue/WLB-2007100143
- https://neosense.com/exploits/show/30703
- https://app.opencve.io/cve/?cwe=CWE-518&page=53
- https://www.threatquarters.com/cves/CVE-2007-5733
---

# Japanese PHP Gallery Hosting 'upload.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ofGBpjTJn9UmbAih3oUHhOFuAKmfkfYdSVhvmg98vI7emSNqAxofou_BuuRmXFqild5fcDlujhAqbBn_drV1Syav5lO1XP0CRj0TOAXrgrY9DKUFnmH4LwulA0rw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2007-10-31
- **PoC 状态**：Not yet public

## 描述

Japanese PHP Gallery Hosting的upload/upload.php中存在不限制文件上传漏洞,当Open directory mode被激活时, 远程攻击者可以借助指明一个具有双重扩展名的文件名的ServerPath参数，上传并执行任意PHP指令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cve.org/CVERecord?id=CVE-2007-5733
- https://cve.imfht.com/detail/CVE-2007-5733?lang=en
- https://cxsecurity.com/issue/WLB-2007100143
- https://neosense.com/exploits/show/30703
- https://app.opencve.io/cve/?cwe=CWE-518&page=53
- https://www.threatquarters.com/cves/CVE-2007-5733
