---
title: 'ack-cluster-health-disable: ACK Clusters Check - Disable'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ACK Clusters
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-health-disable.yaml
biupoc_url: https://poc.biu.life/ti/TyVFoyI-LoHWiNsGEhztBCPBMoMWA_2sQMbhyoIVOu2CrEoxf4Kla0crbdSvQmSfei-Vy_f97Au7bnl2iSVELNeKsGYlfcw
references:
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://www.alibabacloud.com/help/en/ack/ack-managed-and-ack-dedicated/user-guide/cluster-abnormal-states
- https://tencentcloud.csdn.net/69ea890d54b52172bc6e7e5f.html
---

# ack-cluster-health-disable: ACK Clusters Check - Disable

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TyVFoyI-LoHWiNsGEhztBCPBMoMWA_2sQMbhyoIVOu2CrEoxf4Kla0crbdSvQmSfei-Vy_f97Au7bnl2iSVELNeKsGYlfcw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ACK Clusters
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Cluster Check feature is triggered at least once per week to guarantee proactive health monitoring for your ACK clusters, minimizing downtime and optimizing the reliability of your containerized applications. By default, Cluster Check is not automatically triggered, the cluster inspection can be started using the Container Service for Kubernetes (ACK) console.

## PoC

```yaml
id: ack-cluster-health-disable

info:
  name: ACK Clusters Check - Disable
  author: ritikchaddha
  severity: medium
  description: |
    Ensure that the Cluster Check feature is triggered at least once per week to guarantee proactive health monitoring for your ACK clusters, minimizing downtime and optimizing the reliability of your containerized applications. By default, Cluster Check is not automatically triggered, the cluster inspection can be started using the Container Service for Kubernetes (ACK) console.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/cluster-check.html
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
      aliyun cs GET /clusters/$cluster/checks --header "Content-Type=application/json;" --body "{}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'check_id":'
          - 'status":'

      - type: word
        words:
          - '"status": "Succeeded'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'cluster + " Cluster Health Check is Disabled"'
# digest: 4a0a00473045022100ea949f6a65a4168fdcd3d79fea251acf2f4459e93dfade94b797f1c102c5396802204af0738eaf3419762f4832983c36e39a459e21ef1551b0b17a3a15c81e404d0c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ack-cluster-health-disable-ack-clusters-check-disable.yaml`](../../pocs/2025/2025_ack-cluster-health-disable-ack-clusters-check-disable.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-health-disable.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://www.alibabacloud.com/help/en/ack/ack-managed-and-ack-dedicated/user-guide/cluster-abnormal-states
- https://tencentcloud.csdn.net/69ea890d54b52172bc6e7e5f.html
