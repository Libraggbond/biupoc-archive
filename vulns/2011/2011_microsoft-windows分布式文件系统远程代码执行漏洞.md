---
title: Microsoft Windows分布式文件系统远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: microsoft
product: Windows
published: '2011-06-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OqQdSAc8GXGF0eCGZhR9RrSRX0OkbEQNJZHQSB1sPnhiZnS4_vf0NNGThlb7b99ol53WMDqs2yEcbBfDf_5xUS50G0zuLdlFUOuy_GHkjVzh_UXYBJ4HlDg
references:
- https://cve.imfht.com/detail/CVE-2011-1868
- https://avd.aliyun.com/detail?id=AVD-2023-36425
- https://nvd.nist.gov/vuln/detail/CVE-2024-30063
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-30063
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2024-30063/
- https://nvd.nist.gov/vuln/detail/CVE-2023-36425
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-042
- https://github.com/advisories/GHSA-qpgp-vpmr-g2q2
- https://cve.imfht.com/detail/CVE-2024-30063
- https://www.sentinelone.com/vulnerability-database/cve-2023-36425/
---

# Microsoft Windows分布式文件系统远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OqQdSAc8GXGF0eCGZhR9RrSRX0OkbEQNJZHQSB1sPnhiZnS4_vf0NNGThlb7b99ol53WMDqs2yEcbBfDf_5xUS50G0zuLdlFUOuy_GHkjVzh_UXYBJ4HlDg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Windows
- **收录日期**：2011-06-17
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。Microsoft Windows XP SP2和SP3，以及Server 2003 SP2的分布式文件系统(DFS)客户端在分析特制DFS响应时存在远程代码执行漏洞。远程攻击者可以通过将特制的DFS响应发送到客户端发起的DFS请求，导致执行任意代码，并可完全控制受影响的系统。攻击者可随后安装程序；查看、更改或删除数据；或者创建拥有完全用户权限的新帐户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2011-1868
- https://avd.aliyun.com/detail?id=AVD-2023-36425
- https://nvd.nist.gov/vuln/detail/CVE-2024-30063
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-30063
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2024-30063/
- https://nvd.nist.gov/vuln/detail/CVE-2023-36425
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-042
- https://github.com/advisories/GHSA-qpgp-vpmr-g2q2
- https://cve.imfht.com/detail/CVE-2024-30063
- https://www.sentinelone.com/vulnerability-database/cve-2023-36425/
