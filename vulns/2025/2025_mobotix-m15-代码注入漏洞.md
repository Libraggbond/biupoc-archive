---
title: Mobotix M15 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: Mobotix M15
published: '2025-01-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yOw9CryQl1ZkoBV8rv6V2JbGTBV5nuFZY6S8nNNdJITkV4P8kqXZvkzjBViiX7crHGSXS6G0ja6C
references:
- https://www.knowsafe.com/ti/info/0/992877
- https://github.com/advisories/GHSA-mqqf-j8c5-fh79
- https://nvd.nist.gov/vuln/detail/CVE-2025-0576
- https://www.cve.org/CVERecord?id=CVE-2025-0576
- https://vuldb.com/?submit.475602
- https://feedly.com/cve/vendors/mobotix
- https://www.cvelogic.com/cve/CVE-2025-0576
---

# Mobotix M15 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yOw9CryQl1ZkoBV8rv6V2JbGTBV5nuFZY6S8nNNdJITkV4P8kqXZvkzjBViiX7crHGSXS6G0ja6C) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Mobotix M15
- **收录日期**：2025-01-22
- **PoC 状态**：Not yet public

## 描述

Mobotix M15是Mobotix公司的一个专业户外双镜头摄像机。 Mobotix M15 4.3.4.83版本存在代码注入漏洞，该漏洞源于文件/control/player?center&eventlist&pda&dummy_for_reload=1736177631&p_evt的参数p_qual会导致跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/992877
- https://github.com/advisories/GHSA-mqqf-j8c5-fh79
- https://nvd.nist.gov/vuln/detail/CVE-2025-0576
- https://www.cve.org/CVERecord?id=CVE-2025-0576
- https://vuldb.com/?submit.475602
- https://feedly.com/cve/vendors/mobotix
- https://www.cvelogic.com/cve/CVE-2025-0576
