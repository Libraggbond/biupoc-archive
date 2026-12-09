---
title: GeoServer GetMap XML外部实体注入漏洞
cve: ''
severity: 高危
type: XML注入,任意文件读取,信息泄漏,SSRF
vendor: geoserver
product: GeoServer
published: '2025-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2SvB7W72YKoCnJ8gr4NnUrFi74FsP0mydjUAoo3ePHYUh76bsNkwaQPSFTPK4xUEs8D-qwLnairOhkhPOCQSbI1lIsHBFpU
references:
- https://zhuanlan.zhihu.com/p/1977091420239205424
- https://cloud.tencent.com/developer/article/2601739
- https://zhuanlan.zhihu.com/p/1977408813893195757
- https://cloud.tencent.com/developer/article/2617074
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-58360
- https://github.com/geoserver/geoserver/security/advisories/GHSA-fjf5-xgmq-5525
- https://www.sentinelone.com/vulnerability-database/cve-2025-58360/
- https://nvd.nist.gov/vuln/detail/CVE-2025-58360
- https://geoserver.org/announcements/vulnerability/2025/11/25/geoserver-2-28-1-released.html
- https://cloud.tencent.com/developer/article/2549776
---

# GeoServer GetMap XML外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2SvB7W72YKoCnJ8gr4NnUrFi74FsP0mydjUAoo3ePHYUh76bsNkwaQPSFTPK4xUEs8D-qwLnairOhkhPOCQSbI1lIsHBFpU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML注入,任意文件读取,信息泄漏,SSRF
- **影响产品**：GeoServer
- **收录日期**：2025-11-26
- **PoC 状态**：Not yet public

## 描述

GeoServer是一个开源服务器，允许用户共享和编辑地理空间数据。该漏洞源于 /geoserver/wms 端点的 GetMap 操作在接收 XML请求时未对外部实体引用进行充分限制。攻击者可以利用该漏洞，通过构造恶意的 XML 数据注入外部实体，从而读取服务器上的敏感信息或导致拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/1977091420239205424
- https://cloud.tencent.com/developer/article/2601739
- https://zhuanlan.zhihu.com/p/1977408813893195757
- https://cloud.tencent.com/developer/article/2617074
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-58360
- https://github.com/geoserver/geoserver/security/advisories/GHSA-fjf5-xgmq-5525
- https://www.sentinelone.com/vulnerability-database/cve-2025-58360/
- https://nvd.nist.gov/vuln/detail/CVE-2025-58360
- https://geoserver.org/announcements/vulnerability/2025/11/25/geoserver-2-28-1-released.html
- https://cloud.tencent.com/developer/article/2549776
