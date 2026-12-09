---
title: 'ack-cluster-network-policies-disable: Enforced Cluster Support for Network Policies - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ack cluster network policies disable
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-network-policies-disable.yaml
biupoc_url: https://poc.biu.life/ti/U4P_7Qe-LdU4dMpreH-zXAVqLeJlbsJsny04uNvtN0sj9xNKyxZ-qEMOyyA1heOlNtPtbY9KgwvI0FIizKVfVnmBnA5PuDw1EhTrxGiJnECLy0RLUrxUcES3xInA31h7SRex3A
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://orca.security/resources/blog/ack-cluster-without-network-policy-enabled/
- https://www.alibabacloud.com/help/en/ack/ack-managed-and-ack-dedicated/user-guide/use-network-policies
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-network-policies-disable.yaml
---

# ack-cluster-network-policies-disable: Enforced Cluster Support for Network Policies - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U4P_7Qe-LdU4dMpreH-zXAVqLeJlbsJsny04uNvtN0sj9xNKyxZ-qEMOyyA1heOlNtPtbY9KgwvI0FIizKVfVnmBnA5PuDw1EhTrxGiJnECLy0RLUrxUcES3xInA31h7SRex3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ack cluster network policies disable
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your ACK clusters are using Kubernetes network policies to implement secure policy-based access control. Container Service for Kubernetes (ACK) employs the Terway network plugin to enforce network policies at the cluster level.

## PoC

```yaml
id: ack-cluster-network-policies-disable

info:
  name: Enforced Cluster Support for Network Policies - Disabled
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

flow: |
  code(1)
  for (let cluster_id of iterate(template.cluster)) {
    set("cluster", cluster_id)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun cs GET /clusters --header "Content-Type=application/json;" --body "{}"

    matchers:
      - type: word
        words:
          - '"Network": "terway-eniip"'
        internal: true

    extractors:
      - type: json
        name: cluster
        internal: true
        json:
          - '.[].cluster_id'

  - engine:
      - sh
      - bash
    source: |
      aliyun cs GET /clusters/$cluster --header "Content-Type=application/json;" --body "{}" --output cols=meta_data

    matchers:
      - type: word
        words:
          - 'NetworkPolicy\":\"false'

    extractors:
      - type: dsl
        dsl:
          - 'cluster + " Cluster is not using the plugin to enforce network policies"'
# digest: 490a004630440220640da8dee3686d45b8d38d62d63cf5d7449b99340f644d1095463046e03db60602204eb932c45b8397a18c4562f067d09bd397bf4ddd06c5efeed9d66fc82f681f19:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ack-cluster-network-policies-disable-enforced-cluster-support-for-network-policies-disable.yaml`](../../pocs/2025/2025_ack-cluster-network-policies-disable-enforced-cluster-support-for-network-policies-disable.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://orca.security/resources/blog/ack-cluster-without-network-policy-enabled/
- https://www.alibabacloud.com/help/en/ack/ack-managed-and-ack-dedicated/user-guide/use-network-policies
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-network-policies-disable.yaml
