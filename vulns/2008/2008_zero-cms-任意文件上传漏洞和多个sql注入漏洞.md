---
title: Zero CMS 任意文件上传漏洞和多个SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Zero CMS
published: '2008-01-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NxFm9ahUQxVaYPUBz8uH4KjPlrS0m5vH4jD-VdOvyf8uUw5JFJjj0It6R-Jlz3m6UbIxl2bjM0Zzo-6zJO4YCYcr-AOu2TXDJiCxI0n4wIFV
references:
- https://www.exploit-db.com/exploits/4864
- https://nvd.nist.gov/vuln/detail/CVE-2008-0233
- https://nvd.nist.gov/vuln/detail/CVE-2008-0232
- https://www.cvedetails.com/product/12990/Zero-Cms-Zero-Cms.html?vendor_id=7665
- https://vuldb.com/vuln/40493
- https://cve.yack.one/products/zero-cms:zero-cms
---

# Zero CMS 任意文件上传漏洞和多个SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NxFm9ahUQxVaYPUBz8uH4KjPlrS0m5vH4jD-VdOvyf8uUw5JFJjj0It6R-Jlz3m6UbIxl2bjM0Zzo-6zJO4YCYcr-AOu2TXDJiCxI0n4wIFV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Zero CMS
- **收录日期**：2008-01-11
- **PoC 状态**：Not yet public

## 描述

Zero CMS 1.0 Alpha版本中存在多个SQL注入漏洞。远程攻击者借助：(1)到index.php的ID参数,或者(2)到forums/index.php的F或者T参数来执行任意的SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/4864
- https://nvd.nist.gov/vuln/detail/CVE-2008-0233
- https://nvd.nist.gov/vuln/detail/CVE-2008-0232
- https://www.cvedetails.com/product/12990/Zero-Cms-Zero-Cms.html?vendor_id=7665
- https://vuldb.com/vuln/40493
- https://cve.yack.one/products/zero-cms:zero-cms
