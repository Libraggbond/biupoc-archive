---
title: 'gcloud-gke-cost-allocation-disabled: GKE Clusters Without Cost Allocation Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-gke-cost-allocation-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-cost-allocation-disabled.yaml
biupoc_url: https://poc.biu.life/ti/wn0mzBFfw9jGRQZKD1qfirN5tL7IBYIfsEGisHiXU6Y2XyYnnJuPsd2qGFfm69UHWO40AfTls82swThpbIZMo_jUr7yWhaw9jvZOL_3xQlwVjhaHVj-VmNSG4W0ZIQ
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cost-allocations
- https://medium.com/google-cloud/understanding-unallocated-costs-in-gke-b14cd57f7210
- https://www.cloudzero.com/blog/gke-cost-allocation/
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-gke-cost-allocation-labels-to-track-kubernetes-spending-by-team/view
- https://hodovi.cc/blog/gke-on-a-budget-disabling-expensive-defaults-for-leaner-clusters/
- https://cloud.google.com/kubernetes-engine/docs/how-to/cost-allocations
- https://www.doit.com/blog/how-to-use-gke-cost-allocation-data-for-detailed-insight-into-cloud-spend
- https://inventivehq.com/knowledge-base/google-cloud/how-to-enable-gke-cost-allocation
---

# gcloud-gke-cost-allocation-disabled: GKE Clusters Without Cost Allocation Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wn0mzBFfw9jGRQZKD1qfirN5tL7IBYIfsEGisHiXU6Y2XyYnnJuPsd2qGFfm69UHWO40AfTls82swThpbIZMo_jUr7yWhaw9jvZOL_3xQlwVjhaHVj-VmNSG4W0ZIQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-gke-cost-allocation-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that cost allocation is enabled for your Google Kubernetes Engine (GKE) clusters to gain detailed insights into resource usage. This feature allows you to break down resource consumption by Kubernetes namespaces and labels, making it easier to associate costs with specific entities and access detailed cost reports through billing data exported to BigQuery.

## PoC

```yaml
id: gcloud-gke-cost-allocation-disabled

info:
  name: GKE Clusters Without Cost Allocation Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that cost allocation is enabled for your Google Kubernetes Engine (GKE) clusters to gain detailed insights into resource usage. This feature allows you to break down resource consumption by Kubernetes namespaces and labels, making it easier to associate costs with specific entities and access detailed cost reports through billing data exported to BigQuery.
  impact: |
    Without cost allocation enabled, you lack detailed visibility into resource consumption and cost distribution across Kubernetes components, making it difficult to make informed decisions for cost optimization, budgeting, and chargeback allocation.
  remediation: |
    Enable cost allocation for your GKE clusters using:
    gcloud container clusters update CLUSTER_NAME --region=REGION --enable-cost-allocation
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/cluster-usage-metering
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-cost-allocation.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,cost,monitoring,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let cluster of iterate(template.clusters)){
      cluster = JSON.parse(cluster)
      set("clusterName", cluster.name)
      set("location", cluster.location)
      code(3)
    }
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud projects list --format="json(projectId)"

    extractors:
      - type: json
        name: projectIds
        internal: true
        json:
          - '.[].projectId'

  - engine:
      - sh
      - bash
    source: |
      gcloud container clusters list --project $projectId --format="json(name,location)"

    extractors:
      - type: json
        name: clusters
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(costManagementConfig.enabled)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " does not have cost allocation enabled"'
# digest: 4b0a00483046022100a335e96ed39d59f29bf4c52683a4c46f13abcf1306f72e9f3081377983e32e9e022100930b95594fc5920f5f39e0c5de255f78c0c0b5e7021e32e18a4f7385845a1975:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-cost-allocation-disabled-gke-clusters-without-cost-allocation-enabled.yaml`](../../pocs/2025/2025_gcloud-gke-cost-allocation-disabled-gke-clusters-without-cost-allocation-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-cost-allocation-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cost-allocations
- https://medium.com/google-cloud/understanding-unallocated-costs-in-gke-b14cd57f7210
- https://www.cloudzero.com/blog/gke-cost-allocation/
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-gke-cost-allocation-labels-to-track-kubernetes-spending-by-team/view
- https://hodovi.cc/blog/gke-on-a-budget-disabling-expensive-defaults-for-leaner-clusters/
- https://cloud.google.com/kubernetes-engine/docs/how-to/cost-allocations
- https://www.doit.com/blog/how-to-use-gke-cost-allocation-data-for-detailed-insight-into-cloud-spend
- https://inventivehq.com/knowledge-base/google-cloud/how-to-enable-gke-cost-allocation
