---
title: Kubernetes Dashboard 认证绕过信息泄露漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: kubernetes
product: Kubernetes Dashboard
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PTD898M9MRQCmUmOtBEO4HRiJDQWhFdiR2OLYCeqkEbPFewaXsffOz4XZHSZ3MgbVRu8pNz5z_Gv0TVBxvF0Oqsj3LpyBmfgl22Vdk1h
references:
- https://nvd.nist.gov/vuln/detail/CVE-2018-18264
- https://www.fortiguard.com/encyclopedia/ips/47377
- https://pentest-tools.com/vulnerabilities-exploits/kubernetes-dashboard-1101-authentication-bypass_2815
- https://support.huaweicloud.com/bulletin-cce/cce_bulletin_0017.html
- https://cloud.tencent.com/developer/article/2285270
- https://www.alibabacloud.com/help/tc/ack/product-overview/vulnerability-fixed-cve-2018-18264-in-kubernetes-dashboard
- https://help.aliyun.com/zh/ack/product-overview/vulnerability-fixed-cve-2018-18264-in-kubernetes-dashboard
- https://www.sysdig.com/blog/privilege-escalation-kubernetes-dashboard
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/exposed-kubernetes-dashboard/
- https://www.upwind.io/feed/kubernetes-dashboard-features-security-concerns-and-best-practices
---

# Kubernetes Dashboard 认证绕过信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PTD898M9MRQCmUmOtBEO4HRiJDQWhFdiR2OLYCeqkEbPFewaXsffOz4XZHSZ3MgbVRu8pNz5z_Gv0TVBxvF0Oqsj3LpyBmfgl22Vdk1h) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：Kubernetes Dashboard
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

Kubernetes Dashboard存在信息泄露漏洞. 该漏洞是由于存在设计缺陷，允许用户查看私有对象导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2018-18264
- https://www.fortiguard.com/encyclopedia/ips/47377
- https://pentest-tools.com/vulnerabilities-exploits/kubernetes-dashboard-1101-authentication-bypass_2815
- https://support.huaweicloud.com/bulletin-cce/cce_bulletin_0017.html
- https://cloud.tencent.com/developer/article/2285270
- https://www.alibabacloud.com/help/tc/ack/product-overview/vulnerability-fixed-cve-2018-18264-in-kubernetes-dashboard
- https://help.aliyun.com/zh/ack/product-overview/vulnerability-fixed-cve-2018-18264-in-kubernetes-dashboard
- https://www.sysdig.com/blog/privilege-escalation-kubernetes-dashboard
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/exposed-kubernetes-dashboard/
- https://www.upwind.io/feed/kubernetes-dashboard-features-security-concerns-and-best-practices
