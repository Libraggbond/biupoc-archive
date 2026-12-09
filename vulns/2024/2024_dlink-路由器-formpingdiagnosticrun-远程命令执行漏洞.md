---
title: DLink-路由器 formPingDiagnosticRun 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: d-link
product: DLink路由器
published: '2024-12-02 17:31:16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/N4CfMA3BMPQa398Cu4CWLq58HpLEn1jq5MzOGV6WolQq-JsD-sdQw2fFjpVAhe6BbgHkguKuZ2YlWqMvbUyAxObQuy0HtibONnTjfUTRWQxSleCQ-0lQ130
references:
- https://www.secevery.com/toBugInfo?id=1863522221542916097
- https://nvd.nist.gov/vuln/detail/CVE-2025-13304
- https://zeropath.com/blog/cve-2025-13304-dlink-buffer-overflow-summary
- https://github.com/advisories/GHSA-7q5f-665m-ch4q
- https://vuldb.com/?id.332644
- https://app.opencve.io/cve/CVE-2025-13304
- https://access.redhat.com/security/cve/cve-2025-13304
- https://stack.watch/vuln/CVE-2025-13304/
---

# DLink-路由器 formPingDiagnosticRun 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N4CfMA3BMPQa398Cu4CWLq58HpLEn1jq5MzOGV6WolQq-JsD-sdQw2fFjpVAhe6BbgHkguKuZ2YlWqMvbUyAxObQuy0HtibONnTjfUTRWQxSleCQ-0lQ130) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：DLink路由器
- **收录日期**：2024-12-02 17:31:16
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1863522221542916097
- https://nvd.nist.gov/vuln/detail/CVE-2025-13304
- https://zeropath.com/blog/cve-2025-13304-dlink-buffer-overflow-summary
- https://github.com/advisories/GHSA-7q5f-665m-ch4q
- https://vuldb.com/?id.332644
- https://app.opencve.io/cve/CVE-2025-13304
- https://access.redhat.com/security/cve/cve-2025-13304
- https://stack.watch/vuln/CVE-2025-13304/
