---
title: 'gcloud-gke-auto-repair-disabled: GKE Node Pools Without Auto-Repair Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke auto repair disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-auto-repair-disabled.yaml
biupoc_url: https://poc.biu.life/ti/NXrklkPHQ_M_EjXz7igp_pBA4f6ssTMzx372ZU5iSRLHhkTQvgP82YFZwVTeAqnDisKpZMZVTSsK0VDWtg-K8MZ3q-2PURFiZVDK3Ue6mB97keA3Z_FDKbYjeg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-auto-repair-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/node-auto-repair
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/enable-auto-repair.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-4
- https://cloud-kb.sentinelone.com/migration/automatic-node-repair-disabled
- https://www.binadox.com/blog/binadox-article-enable-auto-repair/
- https://docs.cloud.google.com/kubernetes-engine/multi-cloud/docs/aws/how-to/auto-repair-nodes
---

# gcloud-gke-auto-repair-disabled: GKE Node Pools Without Auto-Repair Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NXrklkPHQ_M_EjXz7igp_pBA4f6ssTMzx372ZU5iSRLHhkTQvgP82YFZwVTeAqnDisKpZMZVTSsK0VDWtg-K8MZ3q-2PURFiZVDK3Ue6mB97keA3Z_FDKbYjeg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke auto repair disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Auto-Repair feature is enabled for all your GKE cluster nodes to help maintain node health. Google Kubernetes Engine (GKE) triggers a repair action if a node reports consecutive unhealthy status reports for a given time threshold, such as when a node broadcasts a "NotReady" status, fails to broadcast any status, or runs out of disk space.

## PoC

```yaml
id: gcloud-gke-auto-repair-disabled

info:
  name: GKE Node Pools Without Auto-Repair Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Auto-Repair feature is enabled for all your GKE cluster nodes to help maintain node health. Google Kubernetes Engine (GKE) triggers a repair action if a node reports consecutive unhealthy status reports for a given time threshold, such as when a node broadcasts a "NotReady" status, fails to broadcast any status, or runs out of disk space.
  impact: |
    Without auto-repair enabled, unhealthy nodes may remain in a degraded state indefinitely, potentially affecting the availability and reliability of your workloads running on those nodes.
  remediation: |
    Enable auto-repair for your GKE cluster node pools using:
    gcloud container node-pools update POOL_NAME --cluster=CLUSTER_NAME --region=REGION --enable-autorepair
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/node-auto-repair
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-auto-repair.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,reliability,maintenance,gcp-cloud-config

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
      for(let nodePool of iterate(template.nodePools)){
        nodePool = JSON.parse(nodePool)
        set("nodePoolName", nodePool.name)
        code(4)
      }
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
      gcloud container node-pools list --cluster $clusterName --location $location --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: nodePools
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud container node-pools describe $nodePoolName --cluster $clusterName --location $location --project $projectId --format="yaml(management.autoRepair)"

    matchers:
      - type: word
        words:
          - "management: {}"
          - "null"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Node pool " + nodePoolName + " in GKE cluster " + clusterName + " (" + location + ") of project " + projectId + " does not have auto-repair enabled"'
# digest: 4a0a004730450220650dfbe4698de5fd0774f8caaada58ef598cf8c58b89fb2bbbc4ac82e9f6c0c902210096aaf12a7d2fdab29352f5ef9d832c8fb67a20a2b9308c668307b5d13e6130bb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-auto-repair-disabled-gke-node-pools-without-auto-repair-enabled.yaml`](../../pocs/2025/2025_gcloud-gke-auto-repair-disabled-gke-node-pools-without-auto-repair-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-auto-repair-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/node-auto-repair
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/enable-auto-repair.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-4
- https://cloud-kb.sentinelone.com/migration/automatic-node-repair-disabled
- https://www.binadox.com/blog/binadox-article-enable-auto-repair/
- https://docs.cloud.google.com/kubernetes-engine/multi-cloud/docs/aws/how-to/auto-repair-nodes
