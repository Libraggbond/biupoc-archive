---
title: Apache Ambari < 2.7.8 XXE漏洞
cve: ''
severity: 中危
type: 逻辑漏洞
vendor: apache
product: Apache Ambari
published: '2024-02-29 10:54:57'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tmtyitdicO78B3Bqd8_yr8i-GF2XIACVrcSzXP79mpnG6HHf7XWbJAkgnXU_I3txPpQSFx1dYw
references:
- https://access.redhat.com/security/cve/cve-2023-50380
- https://cve.imfht.com/detail/CVE-2023-50380?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2023-50380
- https://github.com/advisories/GHSA-qrp9-23p7-g5mf
- https://app.opencve.io/cve/CVE-2023-50380
- https://lists.apache.org/thread/qrt7mq7v7zyrh1qsh1gkg1m7clysvy32
- https://security.zone.ci/aliyun/ali_highrisk/362673.html
- https://vulert.com/vuln-db/CVE-2023-50380
---

# Apache Ambari < 2.7.8 XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tmtyitdicO78B3Bqd8_yr8i-GF2XIACVrcSzXP79mpnG6HHf7XWbJAkgnXU_I3txPpQSFx1dYw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：逻辑漏洞
- **影响产品**：Apache Ambari
- **收录日期**：2024-02-29 10:54:57
- **PoC 状态**：Not yet public

## 描述

Apache Ambari是美国阿帕奇（Apache）基金会的一个应用软件。提供开发用于配置，管理和监视Apache Hadoop集群的软件来简化Hadoop管理。 Apache Ambari 2.7.0至2.7.7版本存在代码问题漏洞，该漏洞源于缺乏正确的用户输入验证，导致低权限用户可以读取root级别的文件并进行权限升级。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://access.redhat.com/security/cve/cve-2023-50380
- https://cve.imfht.com/detail/CVE-2023-50380?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2023-50380
- https://github.com/advisories/GHSA-qrp9-23p7-g5mf
- https://app.opencve.io/cve/CVE-2023-50380
- https://lists.apache.org/thread/qrt7mq7v7zyrh1qsh1gkg1m7clysvy32
- https://security.zone.ci/aliyun/ali_highrisk/362673.html
- https://vulert.com/vuln-db/CVE-2023-50380
