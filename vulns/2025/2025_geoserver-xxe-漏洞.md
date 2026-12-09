---
title: GeoServer XXE 漏洞
cve: ''
severity: 高危
type: XXE
vendor: geoserver
product: GeoServer
published: '2025-06-12 18:54:19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FjTFZ6h3V8YK6o_hmsiAL8n6zruBClIBFm-ozFKNlRZxbpWHfs7TrbfIoxQ
references:
- https://github.com/geoserver/geoserver/security/advisories/GHSA-fjf5-xgmq-5525
- https://nvd.nist.gov/vuln/detail/CVE-2025-58360
- https://cloud.tencent.com/developer/article/2601739
- https://thehackernews.com/2025/12/cisa-flags-actively-exploited-geoserver.html
- https://zhuanlan.zhihu.com/p/1977408813893195757
- https://kudelskisecurity.com/research/xml-external-entity-xxe-processing-vulnerability-in-geoserver-wfs-service-cve-2025-30220
- https://nvd.nist.gov/vuln/detail/CVE-2025-30220
- https://www.exploit-db.com/exploits/37757
- https://github.com/geoserver/geoserver/security/advisories/GHSA-jj54-8f66-c5pc
- https://motasemhamdan.medium.com/geoservers-2025-xxe-vulnerability-explained-e82caff3a661
- https://tryhackme.com/room/geoservercve202558360
- https://cloud.tencent.com/developer/article/2632016
---

# GeoServer XXE 漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FjTFZ6h3V8YK6o_hmsiAL8n6zruBClIBFm-ozFKNlRZxbpWHfs7TrbfIoxQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：GeoServer
- **收录日期**：2025-06-12 18:54:19
- **PoC 状态**：Not yet public

## 描述

GeoServer是GeoServer开源的一个用 Java 编写的开源软件服务器。允许用户共享和编辑地理空间数据。 GeoServer存在代码问题漏洞，该漏洞源于XML外部实体处理不当，可能导致信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/geoserver/geoserver/security/advisories/GHSA-fjf5-xgmq-5525
- https://nvd.nist.gov/vuln/detail/CVE-2025-58360
- https://cloud.tencent.com/developer/article/2601739
- https://thehackernews.com/2025/12/cisa-flags-actively-exploited-geoserver.html
- https://zhuanlan.zhihu.com/p/1977408813893195757
- https://kudelskisecurity.com/research/xml-external-entity-xxe-processing-vulnerability-in-geoserver-wfs-service-cve-2025-30220
- https://nvd.nist.gov/vuln/detail/CVE-2025-30220
- https://www.exploit-db.com/exploits/37757
- https://github.com/geoserver/geoserver/security/advisories/GHSA-jj54-8f66-c5pc
- https://motasemhamdan.medium.com/geoservers-2025-xxe-vulnerability-explained-e82caff3a661
- https://tryhackme.com/room/geoservercve202558360
- https://cloud.tencent.com/developer/article/2632016
