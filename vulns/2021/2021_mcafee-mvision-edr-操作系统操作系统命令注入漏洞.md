---
title: McAfee MVISION EDR 操作系统操作系统命令注入漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: McAfee MVISION EDR
published: '2021-06-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TlYrncpxePrt0OioPurRePtf4VwLFQ0jNYksMbOk_c8cC6kmAuqJxH2JdDOgoIt3Bumb6PXgscmw1T478FxmnogQCCTri8e18jEyZ-Nj
references:
- https://stack.chaitin.com/vuldb/detail/d8983d50-cc62-44e7-8944-23df14904a82
---

# McAfee MVISION EDR 操作系统操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TlYrncpxePrt0OioPurRePtf4VwLFQ0jNYksMbOk_c8cC6kmAuqJxH2JdDOgoIt3Bumb6PXgscmw1T478FxmnogQCCTri8e18jEyZ-Nj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：McAfee MVISION EDR
- **收录日期**：2021-06-29
- **PoC 状态**：Not yet public

## 描述

McAfee MVISION EDR是美国迈克菲（McAfee）公司的一款EDR产品，它收集终端操作日志并通过AI对其进行分析，以检测恶意操作并采取对策。 McAfee MVISION EDR 存在操作系统命令注入漏洞，该漏洞允许经过身份验证的 MVEDR 管理员触发 EDR 客户端使用 EDR 功能“执行反应”通过 PowerShell 执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/d8983d50-cc62-44e7-8944-23df14904a82
