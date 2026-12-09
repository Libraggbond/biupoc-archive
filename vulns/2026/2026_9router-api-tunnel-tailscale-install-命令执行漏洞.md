---
title: 9router /api/tunnel/tailscale-install 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: decolua
product: 9router
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o-79MbvRthh7Mw9Rrh400AAmTJFG4Kb5n0LoUuHVfzytN4dsykxpB3nWYKAeKVpb_4iNacJNr5aOSz067TzrQWUVRsF3yWvv6Ek5fLd8--wGOgU
references:
- https://nvd.nist.gov/vuln/detail/CVE-2026-59800
- https://www.cve.org/CVERecord?id=CVE-2026-59800
- https://www.sentinelone.com/vulnerability-database/cve-2026-59800/
- https://github.com/advisories/GHSA-g6g7-pvmx-m74p
- https://vuldb.com/zh/cve/CVE-2026-59800
- https://vuldb.com/zh/vuln/376673
- https://dbugs.ptsecurity.com/vulnerability/PT-2026-56234
---

# 9router /api/tunnel/tailscale-install 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o-79MbvRthh7Mw9Rrh400AAmTJFG4Kb5n0LoUuHVfzytN4dsykxpB3nWYKAeKVpb_4iNacJNr5aOSz067TzrQWUVRsF3yWvv6Ek5fLd8--wGOgU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：9router
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

9router 是一款用于网络隧道管理的 Node.js Web 应用，提供路由、隧道、节点与相关基础设施的管理能力，常用于自托管网络连接和 AI 基础设施运维场景。9router /api/tunnel/tailscale-install 接口存在命令执行漏洞，攻击者可在未授权的情况下执行系统命令，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2026-59800
- https://www.cve.org/CVERecord?id=CVE-2026-59800
- https://www.sentinelone.com/vulnerability-database/cve-2026-59800/
- https://github.com/advisories/GHSA-g6g7-pvmx-m74p
- https://vuldb.com/zh/cve/CVE-2026-59800
- https://vuldb.com/zh/vuln/376673
- https://dbugs.ptsecurity.com/vulnerability/PT-2026-56234
