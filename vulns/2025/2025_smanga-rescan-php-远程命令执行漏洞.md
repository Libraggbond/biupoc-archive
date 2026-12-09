---
title: smanga rescan.php 远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: lkw199711
product: smanga
published: '2025-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oyVUiJqHV-wC-Xijpz9wM8n3S_aYMQ4nlUVTxvuBy1g_5m--6BfrIDA1F2AAy8eXWVkM-UXJs9nBMn2Ko09pytIv9r8V
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-70831
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-70831
- https://cn-sec.com/archives/4335504.html
- https://www.sentinelone.com/vulnerability-database/cve-2025-70831/
- https://vuldb.com/vuln/347131
- https://github.com/advisories/GHSA-pfgm-6983-f589
- https://access.redhat.com/security/cve/cve-2025-70831
- https://cn-sec.com/archives/tag/smanga
- https://github.com/LX-66-LX/cve/issues/5
---

# smanga rescan.php 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oyVUiJqHV-wC-Xijpz9wM8n3S_aYMQ4nlUVTxvuBy1g_5m--6BfrIDA1F2AAy8eXWVkM-UXJs9nBMn2Ko09pytIv9r8V) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：smanga
- **收录日期**：2025-08-06
- **PoC 状态**：Not yet public

## 描述

rescan.php 接口存在远程命令执行,原因是rescan.php接口中 mediaId参数没有过滤`` 导致rce

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-70831
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-70831
- https://cn-sec.com/archives/4335504.html
- https://www.sentinelone.com/vulnerability-database/cve-2025-70831/
- https://vuldb.com/vuln/347131
- https://github.com/advisories/GHSA-pfgm-6983-f589
- https://access.redhat.com/security/cve/cve-2025-70831
- https://cn-sec.com/archives/tag/smanga
- https://github.com/LX-66-LX/cve/issues/5
