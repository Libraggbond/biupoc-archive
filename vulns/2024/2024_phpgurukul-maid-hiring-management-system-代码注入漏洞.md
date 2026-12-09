---
title: PHPGurukul Maid Hiring Management System 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: php
product: PHP
published: '2024-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_ynTFrf5_2EHQCiHAIpx4p_7GJ4A44nRTK3GTKKgVgw1PHGjPxr0FtxU6yD-MZzFFEaUlFmyVmQTixg5jGy2zF0r3_9pOEcwXhPEPKu8Epzm4JY
references:
- https://www.knowsafe.com/ti/info/0/992188
- https://avd.aliyun.com/detail?id=AVD-2024-13017
- https://vuldb.com/?id.289705
- https://nvd.nist.gov/vuln/detail/CVE-2024-13014
- https://www.knowsafe.com/ti/info/0/992187
- https://vuldb.com/?id.289708
- https://nvd.nist.gov/vuln/detail/CVE-2025-5860
- https://github.com/advisories/GHSA-gcwv-79mg-6g85
- https://cvefeed.io/vuln/detail/CVE-2024-13014
- https://vuldb.com/?submit.470468
---

# PHPGurukul Maid Hiring Management System 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_ynTFrf5_2EHQCiHAIpx4p_7GJ4A44nRTK3GTKKgVgw1PHGjPxr0FtxU6yD-MZzFFEaUlFmyVmQTixg5jGy2zF0r3_9pOEcwXhPEPKu8Epzm4JY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2024-12-31
- **PoC 状态**：Not yet public

## 描述

PHPGurukul Maid Hiring Management System是美国PHPGurukul公司的一个女佣雇佣管理系统。 PHPGurukul Maid Hiring Management System 1.0版本存在代码注入漏洞，该漏洞源于/admin/search-maid.php文件的searchdata参数包含一个跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/992188
- https://avd.aliyun.com/detail?id=AVD-2024-13017
- https://vuldb.com/?id.289705
- https://nvd.nist.gov/vuln/detail/CVE-2024-13014
- https://www.knowsafe.com/ti/info/0/992187
- https://vuldb.com/?id.289708
- https://nvd.nist.gov/vuln/detail/CVE-2025-5860
- https://github.com/advisories/GHSA-gcwv-79mg-6g85
- https://cvefeed.io/vuln/detail/CVE-2024-13014
- https://vuldb.com/?submit.470468
