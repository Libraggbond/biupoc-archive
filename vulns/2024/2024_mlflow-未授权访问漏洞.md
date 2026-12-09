---
title: MLflow 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: mlflow
product: MLflow
published: '2024-12-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bwfvFYnlfpp6cixvDpPEXdh7lFvnfwdoeSYZ-B5wXi94MxyYocvB4jLvpRpNh6SyQ4cct-o8zg
references:
- https://www.tenablecloud.cn/plugins/was/114324
- https://www.secevery.com/toBugInfo?id=1864254543611346945
- https://security.zone.ci/aliyun/ali_highrisk/11430.html
- https://www.tenable.com/plugins/was/114324
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-mlflow/
- https://github.com/advisories/GHSA-75cm-x2w3-8mgf
- https://nvd.nist.gov/vuln/detail/CVE-2025-11200
- https://www.sentinelone.com/vulnerability-database/cve-2026-2635/
---

# MLflow 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bwfvFYnlfpp6cixvDpPEXdh7lFvnfwdoeSYZ-B5wXi94MxyYocvB4jLvpRpNh6SyQ4cct-o8zg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：MLflow
- **收录日期**：2024-12-04
- **PoC 状态**：Not yet public

## 描述

未授权访问漏洞是指攻击者未经过身份验证或绕过身份验证机制，就能够访问系统资源或执行敏感操作的安全漏洞。这种漏洞可能导致敏感信息泄露、数据篡改、服务中断等严重后果，给系统安全性带来极大威胁。MLflow 默认没有认证功能，导致任意用户都可以进入系统进行操作，详情参考：https://avd.aliyun.com/detail?id=AVD-2023-1660217&timestamp__1384=n4%2BxnDBDRDyDgDGOxBqtoQ0QkYwDTWYUeD

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/was/114324
- https://www.secevery.com/toBugInfo?id=1864254543611346945
- https://security.zone.ci/aliyun/ali_highrisk/11430.html
- https://www.tenable.com/plugins/was/114324
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-mlflow/
- https://github.com/advisories/GHSA-75cm-x2w3-8mgf
- https://nvd.nist.gov/vuln/detail/CVE-2025-11200
- https://www.sentinelone.com/vulnerability-database/cve-2026-2635/
