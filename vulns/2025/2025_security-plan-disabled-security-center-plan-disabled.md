---
title: 'security-plan-disabled: Security Center Plan - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: security plan disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/security-center/security-plan-disabled.yaml
biupoc_url: https://poc.biu.life/ti/VcRnILwLv22muEMH6fiY0RwQFmR_OjOnIHXEc27j0Jg2TMLaPonEFFW6bnOgGKWJ0Yxpa6I6FwxDMHF_6NqcUdMLgQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/security-plan-disabled.yaml
- https://www.malwarebytes.com/blog/detections/pum-optional-disabledsecuritycenter
- https://learn.microsoft.com/en-us/answers/questions/2109012/windows-security-center-service-is-turned-off-and
- https://www.tenforums.com/antivirus-firewalls-system-security/186858-security-centre-disabled-i-cannot-turn.html
- https://www.reddit.com/r/pchelp/comments/1ly1an6/windows_security_center_disabled/
- https://www.bleepingcomputer.com/forums/t/91775/i-run-spybot-and-get-security-center-disabled-why/
---

# security-plan-disabled: Security Center Plan - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VcRnILwLv22muEMH6fiY0RwQFmR_OjOnIHXEc27j0Jg2TMLaPonEFFW6bnOgGKWJ0Yxpa6I6FwxDMHF_6NqcUdMLgQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：security plan disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure your Alibaba Cloud Security Center is on the Advanced or Enterprise Edition for enhanced security features like malware detection, webshell identification, and anomaly recognition. Upgrading provides critical protection against undetected threats.

## PoC

```yaml
id: security-plan-disabled

info:
  name: Security Center Plan - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure your Alibaba Cloud Security Center is on the Advanced or Enterprise Edition for enhanced security features like malware detection, webshell identification, and anomaly recognition. Upgrading provides critical protection against undetected threats.
  reference:
    - https://www.alibabacloud.com/help/en/security-center/product-overview/upgrade-and-downgrade-security-center
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-SecurityCenter/security-center-plan.html
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,security-center

variables:
  region: "cn-hangzhou"

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun sas DescribeVersionConfig --region $region

    matchers:
      - type: word
        words:
          - '"IsPaidUser": false'
          - '"Version": 1'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - '" Security Center Plan is Not Configured to Enterprise or Advance Edition "'
# digest: 4a0a00473045022100ddf5ad89ed8b0bec452536604f4644db143949178d1a3c98a9e50a1b3b0c0d1c02207ad46afe86a5e613808f1d73c1bb5411e803b114cb49423d6f14d1034de91d25:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_security-plan-disabled-security-center-plan-disabled.yaml`](../../pocs/2025/2025_security-plan-disabled-security-center-plan-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/security-center/security-plan-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/security-plan-disabled.yaml
- https://www.malwarebytes.com/blog/detections/pum-optional-disabledsecuritycenter
- https://learn.microsoft.com/en-us/answers/questions/2109012/windows-security-center-service-is-turned-off-and
- https://www.tenforums.com/antivirus-firewalls-system-security/186858-security-centre-disabled-i-cannot-turn.html
- https://www.reddit.com/r/pchelp/comments/1ly1an6/windows_security_center_disabled/
- https://www.bleepingcomputer.com/forums/t/91775/i-run-spybot-and-get-security-center-disabled-why/
