---
title: DataEase 权限绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: dataease
product: DataEase
published: '2025-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YESjZzV6zTx8_lJGuHDkeSEicTDCQOmY6bh6ZSaW2nGtX3aJkmOvyKdmDHubccnVjMuVgJjr
references:
- https://github.com/dataease/dataease/issues/5446
- https://blog.csdn.net/weixin_45519417/article/details/151222774
- https://www.cnblogs.com/cwkiller/p/18957721
- https://cloud.tencent.com/developer/article/2565137
- https://blog.fit2cloud.com/?p=174fbd80-0570-4965-9c9a-4f69bc379caa
- https://github.com/dataease/dataease/security/advisories/GHSA-c2r2-68p6-73xv
- https://github.com/dataease/dataease/issues/5450
- https://github.com/dataease/dataease/security/advisories/GHSA-grxm-fc3h-3qgj
- https://www.sentinelone.com/vulnerability-database/cve-2025-62420/
- https://github.com/dataease/dataease/security/advisories/GHSA-xx2m-gmwg-mf3r
---

# DataEase 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YESjZzV6zTx8_lJGuHDkeSEicTDCQOmY6bh6ZSaW2nGtX3aJkmOvyKdmDHubccnVjMuVgJjr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：DataEase
- **收录日期**：2025-06-05
- **PoC 状态**：Not yet public

## 描述

DataEase是DataEase开源的一个开源的数据可视化分析工具。用于帮助用户快速分析数据并洞察业务趋势，从而实现业务的改进与优化。 DataEase 2.10.10之前版本存在授权问题漏洞，该漏洞源于密钥验证未成功生效，可能导致用户使用任意密钥伪造JWT令牌。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/dataease/dataease/issues/5446
- https://blog.csdn.net/weixin_45519417/article/details/151222774
- https://www.cnblogs.com/cwkiller/p/18957721
- https://cloud.tencent.com/developer/article/2565137
- https://blog.fit2cloud.com/?p=174fbd80-0570-4965-9c9a-4f69bc379caa
- https://github.com/dataease/dataease/security/advisories/GHSA-c2r2-68p6-73xv
- https://github.com/dataease/dataease/issues/5450
- https://github.com/dataease/dataease/security/advisories/GHSA-grxm-fc3h-3qgj
- https://www.sentinelone.com/vulnerability-database/cve-2025-62420/
- https://github.com/dataease/dataease/security/advisories/GHSA-xx2m-gmwg-mf3r
