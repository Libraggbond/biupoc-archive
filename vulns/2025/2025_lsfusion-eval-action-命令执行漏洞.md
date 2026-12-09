---
title: lsfusion /eval/action 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: lsfusion
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TMkMA7lG8pvE-Jlf2kJBWBAhrXuRnU-GmsPQ1iBW0kpmvcaO0fWkdIrTXVgY-1yOUFzHoikNG5rdWfEdeFC7
references:
- https://github.com/lsfusion/platform/issues/1545
- https://nvd.nist.gov/vuln/detail/CVE-2025-13265
- https://www.sentinelone.com/vulnerability-database/cve-2025-13262/
- https://github.com/lsfusion/platform/issues/1543
- https://github.com/lsfusion/platform/issues/1544
- https://advisories.gitlab.com/pkg/maven/lsfusion.platform/web-client/CVE-2025-13261/
- https://cve.imfht.com/vendor/lsfusion?lang=en
---

# lsfusion /eval/action 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TMkMA7lG8pvE-Jlf2kJBWBAhrXuRnU-GmsPQ1iBW0kpmvcaO0fWkdIrTXVgY-1yOUFzHoikNG5rdWfEdeFC7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：lsfusion
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

lsFusion 是一种用于快速开发企业信息系统的开源平台。该漏洞存在于 /eval/action 接口，攻击者可以通过构造恶意请求执行任意命令，可能导致服务器被完全控制，进而造成数据泄露、系统崩溃等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/lsfusion/platform/issues/1545
- https://nvd.nist.gov/vuln/detail/CVE-2025-13265
- https://www.sentinelone.com/vulnerability-database/cve-2025-13262/
- https://github.com/lsfusion/platform/issues/1543
- https://github.com/lsfusion/platform/issues/1544
- https://advisories.gitlab.com/pkg/maven/lsfusion.platform/web-client/CVE-2025-13261/
- https://cve.imfht.com/vendor/lsfusion?lang=en
