---
title: code-server 未授权命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: code-server
published: '2024-12-17 11:51:30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iCb7xrkvwkiY2LeNy5_bqJMv1h61-FQjsbmP1UMWPbAxwX6HM7temVd4JP6t5sOX7ecwZLx0pO49zvbYrIUV6v8y
references:
- https://www.secevery.com/toBugInfo?id=1868867436038373377
- https://github.com/coder/code-server/security/advisories/GHSA-p483-wpfp-42cj
- https://nvd.nist.gov/vuln/detail/cve-2025-47269
- https://github.com/coder/code-server/discussions/6930
- https://github.com/coder/code-server/commit/47d6d3ada5aadef6d221f3d612401eb3dad9299e
---

# code-server 未授权命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iCb7xrkvwkiY2LeNy5_bqJMv1h61-FQjsbmP1UMWPbAxwX6HM7temVd4JP6t5sOX7ecwZLx0pO49zvbYrIUV6v8y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：code-server
- **收录日期**：2024-12-17 11:51:30
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1868867436038373377
- https://github.com/coder/code-server/security/advisories/GHSA-p483-wpfp-42cj
- https://nvd.nist.gov/vuln/detail/cve-2025-47269
- https://github.com/coder/code-server/discussions/6930
- https://github.com/coder/code-server/commit/47d6d3ada5aadef6d221f3d612401eb3dad9299e
