---
title: elecV2P /store 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: elecV2P
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z7Tef6k13JxxNN43xSFTe7sFkSeZvPYhBXl6pOO5XqmH5aF8nzMJoOxKEGXDPMq4MpJgTcu81_e8lImr
references:
- https://github.com/elecV2/elecV2P/issues/199
- https://github.com/elecV2/elecV2P/issues/200
- https://nvd.nist.gov/vuln/detail/CVE-2026-5013
- https://nvd.nist.gov/vuln/detail/CVE-2026-5014
- https://www.sentinelone.com/vulnerability-database/cve-2026-5013/
- https://vuldb.com/vuln/353899
- https://www.cve.org/CVERecord?id=CVE-2026-5013
- https://github.com/advisories/GHSA-72rh-qqpc-g693
---

# elecV2P /store 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z7Tef6k13JxxNN43xSFTe7sFkSeZvPYhBXl6pOO5XqmH5aF8nzMJoOxKEGXDPMq4MpJgTcu81_e8lImr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：elecV2P
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

elecV2P 是一个基于 Node.js 的可视化网络工具和服务管理平台，提供脚本管理、网络请求、定时任务等功能，主要用于网络自动化和开发测试场景。elecV2P 的 /store 接口存在文件读取漏洞，攻击者可通过构造包含路径穿越字符（%2F URL编码的 /）的请求，读取服务器上的任意文件，获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/elecV2/elecV2P/issues/199
- https://github.com/elecV2/elecV2P/issues/200
- https://nvd.nist.gov/vuln/detail/CVE-2026-5013
- https://nvd.nist.gov/vuln/detail/CVE-2026-5014
- https://www.sentinelone.com/vulnerability-database/cve-2026-5013/
- https://vuldb.com/vuln/353899
- https://www.cve.org/CVERecord?id=CVE-2026-5013
- https://github.com/advisories/GHSA-72rh-qqpc-g693
