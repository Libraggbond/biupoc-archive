---
title: PHPGurukul Small CRM 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: php
product: PHP
published: '2024-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b64Y3ZffaxR0QKDYftdvbmW7_agvZ9VMXGRP28i26C-jWle5f3ptNgTig0LjpP0Sf2_J6YNVkxjRHA
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-02451
- https://avd.aliyun.com/detail?id=AVD-2024-12999
- https://cve.imfht.com/detail/CVE-2024-3690
- https://lennon.work/2021/04/11/cve/CVE-2020-5511/
- https://security.zone.ci/vulns/ys/319809.html
- https://www.sentinelone.com/vulnerability-database/cve-2025-5227/
- https://github.com/advisories/GHSA-vq3f-wjq8-v437
- https://www.cvedetails.com/cve/CVE-2025-10664/
- https://www.exploit-db.com/exploits/49995
- https://www.sentinelone.com/vulnerability-database/cve-2025-5226/
- https://cvefeed.io/vuln/detail/CVE-2025-5227
- https://vuldb.com/?submit.312975
- https://nvd.nist.gov/vuln/detail/CVE-2024-12999
- https://www.cvedetails.com/cve/CVE-2024-12999/
- https://vuldb.com/vuln/324785
---

# PHPGurukul Small CRM 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b64Y3ZffaxR0QKDYftdvbmW7_agvZ9VMXGRP28i26C-jWle5f3ptNgTig0LjpP0Sf2_J6YNVkxjRHA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：PHP
- **收录日期**：2024-12-31
- **PoC 状态**：Not yet public

## 描述

PHPGurukul Small CRM是一套客户关系管理系统。 PHPGurukul Small CRM 1.0版本存在注入漏洞，该漏洞源于/admin/index.php文件的email参数包含一个SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2020-02451
- https://avd.aliyun.com/detail?id=AVD-2024-12999
- https://cve.imfht.com/detail/CVE-2024-3690
- https://lennon.work/2021/04/11/cve/CVE-2020-5511/
- https://security.zone.ci/vulns/ys/319809.html
- https://www.sentinelone.com/vulnerability-database/cve-2025-5227/
- https://github.com/advisories/GHSA-vq3f-wjq8-v437
- https://www.cvedetails.com/cve/CVE-2025-10664/
- https://www.exploit-db.com/exploits/49995
- https://www.sentinelone.com/vulnerability-database/cve-2025-5226/
- https://cvefeed.io/vuln/detail/CVE-2025-5227
- https://vuldb.com/?submit.312975
- https://nvd.nist.gov/vuln/detail/CVE-2024-12999
- https://www.cvedetails.com/cve/CVE-2024-12999/
- https://vuldb.com/vuln/324785
