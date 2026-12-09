---
title: AvailScript Article Script "Add Pen/Author Name" 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: AvailScript Article Script
published: '2009-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P-WVH4BpcWaVu1wsoH65pcxCbME9BT5IdoiLrn_tXgky3LsbV-CWZ54CXSmMzjwmjBhk_lNmRCc7pZp7K8ULAoXV2GaeNpswTcMNax1q5kN6Sy4R4HgKil8WU0mcfA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6900
- https://www.exploit-db.com/exploits/7456
- https://www.cve.org/CVERecord?id=CVE-2008-6900
- https://cxsecurity.com/cveproduct/13901/availscript_article_script/
- https://cve.yack.one/vendors/availscript
---

# AvailScript Article Script "Add Pen/Author Name" 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P-WVH4BpcWaVu1wsoH65pcxCbME9BT5IdoiLrn_tXgky3LsbV-CWZ54CXSmMzjwmjBhk_lNmRCc7pZp7K8ULAoXV2GaeNpswTcMNax1q5kN6Sy4R4HgKil8WU0mcfA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：AvailScript Article Script
- **收录日期**：2009-08-06
- **PoC 状态**：Not yet public

## 描述

AvailScript Article Script 的"Add Pen/Author Name"功能中存在任意文件上传漏洞。远程认证用户可以在上传一个可执行文件后，借助对photos/中文件的直接请求执行任意的代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6900
- https://www.exploit-db.com/exploits/7456
- https://www.cve.org/CVERecord?id=CVE-2008-6900
- https://cxsecurity.com/cveproduct/13901/availscript_article_script/
- https://cve.yack.one/vendors/availscript
