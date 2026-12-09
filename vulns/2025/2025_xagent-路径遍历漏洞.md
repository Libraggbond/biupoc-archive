---
title: XAgent 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: XAgent
published: '2025-06-23 00:13:29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DHRZiF0-pGvjlaOvOsscsBJYboY36yTeknn3-UnowLZM2gKsghIDR2gC4ijaRbFXj0A
references:
- https://nvd.nist.gov/vuln/detail/CVE-2026-3954
- https://github.com/OpenBMB/XAgent/issues/420
- https://www.sentinelone.com/vulnerability-database/cve-2026-3954/
- https://github.com/OpenBMB/XAgent/issues/415
- https://cve.imfht.com/intel/417313?lang=en
- https://vuldb.com/?submit.767236
- https://access.redhat.com/security/cve/cve-2026-3954
- https://www.cve.org/CVERecord?id=CVE-2026-3954
---

# XAgent 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DHRZiF0-pGvjlaOvOsscsBJYboY36yTeknn3-UnowLZM2gKsghIDR2gC4ijaRbFXj0A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：XAgent
- **收录日期**：2025-06-23 00:13:29
- **PoC 状态**：Not yet public

## 描述

XAgent是OpenBMB开源的一个开源的实验性大型语言模型（LLM）驱动的自治代理。 XAgent 1.0.0及之前版本存在路径遍历漏洞，该漏洞源于文件/conv/community存在路径遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2026-3954
- https://github.com/OpenBMB/XAgent/issues/420
- https://www.sentinelone.com/vulnerability-database/cve-2026-3954/
- https://github.com/OpenBMB/XAgent/issues/415
- https://cve.imfht.com/intel/417313?lang=en
- https://vuldb.com/?submit.767236
- https://access.redhat.com/security/cve/cve-2026-3954
- https://www.cve.org/CVERecord?id=CVE-2026-3954
