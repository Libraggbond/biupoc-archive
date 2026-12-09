---
title: OpenAgents 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: OpenAgents
published: '2025-06-23 00:13:29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mQbFbwl8dwU6h4-DCLL1LBCNgwclSO76VuDapN-nUMvQpmc6DnyFnHMvApQx_fBWU4Uqvi4J
references:
- https://github.com/xlang-ai/OpenAgents/issues/141
- https://nvd.nist.gov/vuln/detail/CVE-2025-6282
- https://www.cvedetails.com/cve/CVE-2025-6282/
- https://vuldb.com/?id.313286
---

# OpenAgents 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mQbFbwl8dwU6h4-DCLL1LBCNgwclSO76VuDapN-nUMvQpmc6DnyFnHMvApQx_fBWU4Uqvi4J) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：OpenAgents
- **收录日期**：2025-06-23 00:13:29
- **PoC 状态**：Not yet public

## 描述

OpenAgents是xlang-ai开源的一个开放的语言代理平台。 OpenAgents存在路径遍历漏洞，该漏洞源于文件backend/api/file.py中的函数create_upload_file存在路径遍历问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/xlang-ai/OpenAgents/issues/141
- https://nvd.nist.gov/vuln/detail/CVE-2025-6282
- https://www.cvedetails.com/cve/CVE-2025-6282/
- https://vuldb.com/?id.313286
