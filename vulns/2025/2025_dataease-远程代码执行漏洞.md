---
title: DataEase 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: dataease
product: DataEase
published: '2025-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZCEJoDcZvKJlykdXHB-ROuRstZRyrPWPijouLtEZGNZAI1KdaI6cBDQAtz6XS_ornZJBipM-EDONEZWv
references:
- https://www.cnblogs.com/cwkiller/p/18957721
- https://github.com/Feng-Huang-0520/DataEase_Postgresql_JDBC_Bypass-CVE-2025-49002
- https://cloud.tencent.com/developer/article/2616178
- https://www.sentinelone.com/vulnerability-database/cve-2025-62420/
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=5621
- https://github.com/dataease/dataease/security/advisories/GHSA-hxw4-vpfp-frgv
- https://cloud.tencent.com/developer/article/2570282
- https://github.com/dataease/dataease/security/advisories/GHSA-h7hj-4j78-cvc7
- https://www.sentinelone.com/vulnerability-database/cve-2025-58748/
- https://github.com/dataease/dataease/security/advisories/GHSA-v37q-vh67-9rqv
- https://nvd.nist.gov/vuln/detail/CVE-2025-57772
- https://github.com/dataease/dataease/security/advisories/GHSA-h7mj-m72h-qm8w
---

# DataEase 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZCEJoDcZvKJlykdXHB-ROuRstZRyrPWPijouLtEZGNZAI1KdaI6cBDQAtz6XS_ornZJBipM-EDONEZWv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：DataEase
- **收录日期**：2025-06-05
- **PoC 状态**：Not yet public

## 描述

DataEase是DataEase开源的一个开源的数据可视化分析工具。用于帮助用户快速分析数据并洞察业务趋势，从而实现业务的改进与优化。 DataEase 2.10.10之前版本存在安全漏洞，该漏洞源于INIT和RUNSCRIPT禁止但可通过大小写不敏感绕过补丁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/cwkiller/p/18957721
- https://github.com/Feng-Huang-0520/DataEase_Postgresql_JDBC_Bypass-CVE-2025-49002
- https://cloud.tencent.com/developer/article/2616178
- https://www.sentinelone.com/vulnerability-database/cve-2025-62420/
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=5621
- https://github.com/dataease/dataease/security/advisories/GHSA-hxw4-vpfp-frgv
- https://cloud.tencent.com/developer/article/2570282
- https://github.com/dataease/dataease/security/advisories/GHSA-h7hj-4j78-cvc7
- https://www.sentinelone.com/vulnerability-database/cve-2025-58748/
- https://github.com/dataease/dataease/security/advisories/GHSA-v37q-vh67-9rqv
- https://nvd.nist.gov/vuln/detail/CVE-2025-57772
- https://github.com/dataease/dataease/security/advisories/GHSA-h7mj-m72h-qm8w
