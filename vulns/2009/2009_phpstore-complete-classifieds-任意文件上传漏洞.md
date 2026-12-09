---
title: phpstore complete_classifieds 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: php
product: PHP
published: '2009-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wGr3WLzNkl0sTzOTj6h93B1LzF_OZ_96gCSy6327pMgifXY_fbTIPOcfpKWWu5HKHiUi5LMqPRdHOtgpd2R-By9geDOFUr7YYKzRhfGHzRhl
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6928
- https://cve.imfht.com/detail/CVE-2008-6928
- https://www.exploit-db.com/exploits/7084
- https://www.threatquarters.com/cves/CVE-2008-6928
---

# phpstore complete_classifieds 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wGr3WLzNkl0sTzOTj6h93B1LzF_OZ_96gCSy6327pMgifXY_fbTIPOcfpKWWu5HKHiUi5LMqPRdHOtgpd2R-By9geDOFUr7YYKzRhfGHzRhl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2009-08-12
- **PoC 状态**：Not yet public

## 描述

PHPStore Complete Classifieds中的任意文件上传漏洞。 远程认证用户通过上传一个具有例如logo那样的可执行扩展名的一个文件并向classifieds1/yellow_images/的文件提交一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6928
- https://cve.imfht.com/detail/CVE-2008-6928
- https://www.exploit-db.com/exploits/7084
- https://www.threatquarters.com/cves/CVE-2008-6928
