---
title: Kafka 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Kafka
published: '2024-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WyurvkHY8cjLL02_IfywjYSF6ONux03Iv2NfdmnlxEAkLjem7i2Xg_0NxlLCvtiFWGYP1oyS
references:
- https://www.cnblogs.com/Domren/articles/19362419
- https://www.gm7.org/archives/19250
- https://www.acunetix.com/vulnerabilities/web/apache-kafka-unauthorized-access-vulnerability/
- https://kafka.apache.org/community/cve-list/
- https://github.com/iSee857/CVE-2025-27817
- https://nvd.nist.gov/vuln/detail/CVE-2025-27817
- https://www.ucloud.cn/site/ucsafe/6631.html
---

# Kafka 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WyurvkHY8cjLL02_IfywjYSF6ONux03Iv2NfdmnlxEAkLjem7i2Xg_0NxlLCvtiFWGYP1oyS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Kafka
- **收录日期**：2024-09-26
- **PoC 状态**：Not yet public

## 描述

Kafka 未授权访问漏洞是指由于缺乏适当的访问控制配置，任何用户无需认证就可以连接到 Kafka 集群。这通常是由于未配置 SASL（Simple Authentication and Security Layer）或 SSL/TLS，而是运行在默认设置下，从而导致 Kafka 实例对所有网络访问开放。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/Domren/articles/19362419
- https://www.gm7.org/archives/19250
- https://www.acunetix.com/vulnerabilities/web/apache-kafka-unauthorized-access-vulnerability/
- https://kafka.apache.org/community/cve-list/
- https://github.com/iSee857/CVE-2025-27817
- https://nvd.nist.gov/vuln/detail/CVE-2025-27817
- https://www.ucloud.cn/site/ucsafe/6631.html
