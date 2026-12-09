---
title: Apache Pinot / 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: apache
product: Apache Pinot
published: '2025-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1xDJhc2vA9cCCh9r0Nf32fFB7TTaZo5-HimLRm_W7peNbplIpnNBwdXb-iofgsIq-lrgQpfn4FOqbP33VrQc
references:
- https://zone.ci/aliyun/ali_nonvd/243448.html
- https://github.com/advisories/GHSA-6jwp-4wvj-6597
- https://www.secevery.com/toBugInfo?id=1911698310119079938
- https://gbhackers.com/apache-pinot-vulnerability-2/
- https://www.nsfocus.net/vulndb/102438
- https://github.com/advisories/GHSA-8gj9-r4hv-3jjw
- https://nvd.nist.gov/vuln/detail/CVE-2024-56325
- https://nvd.nist.gov/vuln/detail/CVE-2024-39676
- https://lists.apache.org/thread/ksf8qsndr1h66otkbjz2wrzsbw992r8v
- https://www.ddpoc.com/DVB-2025-9464.html
---

# Apache Pinot / 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1xDJhc2vA9cCCh9r0Nf32fFB7TTaZo5-HimLRm_W7peNbplIpnNBwdXb-iofgsIq-lrgQpfn4FOqbP33VrQc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Apache Pinot
- **收录日期**：2025-04-25
- **PoC 状态**：Not yet public

## 描述

Apache Pinot 是一个实时分布式的 OLAP 数据存储和分析系统。使用它实现低延迟可伸缩的实时分析。Pinot 从离线数据源（包括 Hadoop 和各类文件）和在线数据源（如 Kafka）中攫取数据进行分析。 由于配置不当，Apache Pinot 存在未授权访问漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nonvd/243448.html
- https://github.com/advisories/GHSA-6jwp-4wvj-6597
- https://www.secevery.com/toBugInfo?id=1911698310119079938
- https://gbhackers.com/apache-pinot-vulnerability-2/
- https://www.nsfocus.net/vulndb/102438
- https://github.com/advisories/GHSA-8gj9-r4hv-3jjw
- https://nvd.nist.gov/vuln/detail/CVE-2024-56325
- https://nvd.nist.gov/vuln/detail/CVE-2024-39676
- https://lists.apache.org/thread/ksf8qsndr1h66otkbjz2wrzsbw992r8v
- https://www.ddpoc.com/DVB-2025-9464.html
