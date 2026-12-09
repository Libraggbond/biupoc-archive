---
title: Foreman 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: Foreman
published: '2024-11-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KFJFJAPbsW_7mqY6OG3WP6SUCOfjnH5EvAR_yZ6sJYO5LDaYSSk1ZGoC2ERAa6hRB5up204
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-05519
- https://cve.circl.lu/vuln/cnvd-2017-30867
- https://avd.aliyun.com/detail?id=AVD-2017-2672
- https://db.gcve.eu/vuln/cnvd-2016-11088
- https://vulners.com/cve/CVE-2025-9572
- https://theforeman.org/security.html
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=1614
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-10574
- https://cve.imfht.com/product/foreman
- https://www.nsfocus.net/vulndb/107581
- https://cve.imfht.com/detail/CVE-2019-3893
- https://projects.theforeman.org/issues/26450
- https://bugzilla.redhat.com/show_bug.cgi?id=2351092
- https://www.sentinelone.com/vulnerability-database/cve-2026-1531/
- https://vuldb.com/vuln/206971
- https://cert.kenet.or.ke/cve-2024-6861-foreman-graphql-api-information-disclosure-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-9572
- https://access.redhat.com/security/cve/CVE-2025-9572
- https://nvd.nist.gov/vuln/detail/CVE-2026-1531
- https://app.opencve.io/cve/?vendor=theforeman
- https://avd.aliyun.com/product?prod=satellite
---

# Foreman 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KFJFJAPbsW_7mqY6OG3WP6SUCOfjnH5EvAR_yZ6sJYO5LDaYSSk1ZGoC2ERAa6hRB5up204) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Foreman
- **收录日期**：2024-11-02
- **PoC 状态**：Not yet public

## 描述

Foreman是Foreman开源的一套用于物理和虚拟服务器中的生命周期管理工具。该工具提供服务开通、配置管理以及报告状态等功能。 Foreman存在信息泄露漏洞，该漏洞源于可能允许经过身份验证的用户查看和创建模板，以读取数据库中的任何字段。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2017-05519
- https://cve.circl.lu/vuln/cnvd-2017-30867
- https://avd.aliyun.com/detail?id=AVD-2017-2672
- https://db.gcve.eu/vuln/cnvd-2016-11088
- https://vulners.com/cve/CVE-2025-9572
- https://theforeman.org/security.html
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=1614
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-10574
- https://cve.imfht.com/product/foreman
- https://www.nsfocus.net/vulndb/107581
- https://cve.imfht.com/detail/CVE-2019-3893
- https://projects.theforeman.org/issues/26450
- https://bugzilla.redhat.com/show_bug.cgi?id=2351092
- https://www.sentinelone.com/vulnerability-database/cve-2026-1531/
- https://vuldb.com/vuln/206971
- https://cert.kenet.or.ke/cve-2024-6861-foreman-graphql-api-information-disclosure-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-9572
- https://access.redhat.com/security/cve/CVE-2025-9572
- https://nvd.nist.gov/vuln/detail/CVE-2026-1531
- https://app.opencve.io/cve/?vendor=theforeman
- https://avd.aliyun.com/product?prod=satellite
