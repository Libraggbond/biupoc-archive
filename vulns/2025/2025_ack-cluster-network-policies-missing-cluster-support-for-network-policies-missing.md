---
title: 'ack-cluster-network-policies-missing: Cluster Support for Network Policies - Missing'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ack-cluster-network-policies
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-network-policies-missing.yaml
biupoc_url: https://poc.biu.life/ti/rOzpqgBIoEJlGa_dkQrc0tyKMXTA4jlqMZW9BzEf2DvpkXmCDn7h-evKp39hGn0jRm8IMLrvcU5Y_WGmIRyPJl8Kvuv6ooHMvD2MtetFuW9QHyIW5jXqC9IN3g
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://www.alibabacloud.com/help/en/ack/ack-managed-and-ack-dedicated/user-guide/use-network-policies
- https://orca.security/resources/blog/ack-cluster-without-network-policy-enabled/
- https://tencentcloud.csdn.net/69ea890d54b52172bc6e7e5f.html
---

# ack-cluster-network-policies-missing: Cluster Support for Network Policies - Missing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rOzpqgBIoEJlGa_dkQrc0tyKMXTA4jlqMZW9BzEf2DvpkXmCDn7h-evKp39hGn0jRm8IMLrvcU5Y_WGmIRyPJl8Kvuv6ooHMvD2MtetFuW9QHyIW5jXqC9IN3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ack-cluster-network-policies
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your ACK clusters are using Kubernetes network policies to implement secure policy-based access control. Container Service for Kubernetes (ACK) employs the Terway network plugin to enforce network policies at the cluster level.

## PoC

```yaml
id: ack-cluster-network-policies-missing

info:
  name: Cluster Support for Network Policies - Missing
  author: ritikchaddha
  severity: medium
  description: |
    Ensure that your ACK clusters are using Kubernetes network policies to implement secure policy-based access control. Container Service for Kubernetes (ACK) employs the Terway network plugin to enforce network policies at the cluster level.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/enable-network-policy-support.html
  metadata:
    max-request: 2
    verified: true
  tags: cloud,devops,aliyun,alibaba,aliyun-cloud-config,ack

variables:
  region: "cn-hangzhou"

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun cs GET /clusters --header "Content-Type=application/json;" --body "{}"

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - '"Network"\s*:\s*"'

      - type: word
        words:
          - '"Network": "terway-eniip"'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"Cluster is not using the plugin to enforce network policies"'
# digest: 490a004630440220131fa00233007ecfe8f70fc500b4efa66999ba6f1eb7d2987484c56ef13075dc02203e74e8da876a147c37d6de2a89c5995d52ca2933f9ec2eb473122fe32656a198:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ack-cluster-network-policies-missing-cluster-support-for-network-policies-missing.yaml`](../../pocs/2025/2025_ack-cluster-network-policies-missing-cluster-support-for-network-policies-missing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-network-policies-missing.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://www.alibabacloud.com/help/en/ack/ack-managed-and-ack-dedicated/user-guide/use-network-policies
- https://orca.security/resources/blog/ack-cluster-without-network-policy-enabled/
- https://tencentcloud.csdn.net/69ea890d54b52172bc6e7e5f.html
