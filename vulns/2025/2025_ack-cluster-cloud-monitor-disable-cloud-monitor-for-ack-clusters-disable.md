---
title: 'ack-cluster-cloud-monitor-disable: Cloud Monitor for ACK Clusters - Disable'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ack cluster cloud monitor disable
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-cloud-monitor-disable.yaml
biupoc_url: https://poc.biu.life/ti/0Ewuag5aCDKWAZrLJR-jPhVs1JuJhES55wwvwa_g3IecewNCB2Eci-cffJGCQp7OcCVf4KI33uHnsvQ7mAVl-4Wlhmu_Fpd35wJBGxsT4zMK
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-cloud-monitor-disable.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.1.1
- https://github.com/projectdiscovery/nuclei/issues/6568
- https://www.alibabacloud.com/help/en/cms/cloudmonitor-1-0/user-guide/enable-cloud-monitoring-for-container-service-kubernetes-clusters
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/enable-cloud-monitor.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
---

# ack-cluster-cloud-monitor-disable: Cloud Monitor for ACK Clusters - Disable

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0Ewuag5aCDKWAZrLJR-jPhVs1JuJhES55wwvwa_g3IecewNCB2Eci-cffJGCQp7OcCVf4KI33uHnsvQ7mAVl-4Wlhmu_Fpd35wJBGxsT4zMK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ack cluster cloud monitor disable
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Cloud Monitor is enabled for your Container Service for Kubernetes (ACK) clusters. Cloud Monitor relies on a specialized agent for accessing extra system resources and application services within virtual machine instances. The agent allows monitoring of metrics such as CPU utilization, specific disk traffic metrics, network traffic, and disk IO information. These metrics play a crucial role in observing signals and facilitating operational activities within your Kubernetes Engine clusters.

## PoC

```yaml
id: ack-cluster-cloud-monitor-disable

info:
  name: Cloud Monitor for ACK Clusters - Disable
  author: ritikchaddha
  severity: medium
  description: |
    Ensure that Cloud Monitor is enabled for your Container Service for Kubernetes (ACK) clusters. Cloud Monitor relies on a specialized agent for accessing extra system resources and application services within virtual machine instances. The agent allows monitoring of metrics such as CPU utilization, specific disk traffic metrics, network traffic, and disk IO information. These metrics play a crucial role in observing signals and facilitating operational activities within your Kubernetes Engine clusters.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/enable-cloud-monitor.html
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
      aliyun cs GET /clusters/$cluster/nodepools --header "Content-Type=application/json;" --body "{}"

    matchers:
      - type: word
        words:
          - 'kubernetes_config":'
          - 'cms_enabled": false'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'cluster + " Cloud Monitor service is not enabled"'
# digest: 4a0a00473045022069baf44dc8c97e8026d54120e12b42a8b2b357a2dd490006b00d89291f18aebb022100e75b0f9abc1083ab553db314b51fba7ba3f51c66a2556c7f4a8d78b8270747dc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ack-cluster-cloud-monitor-disable-cloud-monitor-for-ack-clusters-disable.yaml`](../../pocs/2025/2025_ack-cluster-cloud-monitor-disable-cloud-monitor-for-ack-clusters-disable.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-cloud-monitor-disable.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.1.1
- https://github.com/projectdiscovery/nuclei/issues/6568
- https://www.alibabacloud.com/help/en/cms/cloudmonitor-1-0/user-guide/enable-cloud-monitoring-for-container-service-kubernetes-clusters
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/enable-cloud-monitor.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
