---
title: 'gcloud-gke-integrity-monitoring-disabled: GKE Node Pools Without Integrity Monitoring'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-gke-integrity-monitoring-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-integrity-monitoring-disabled.yaml
biupoc_url: https://poc.biu.life/ti/a5AMDmu4eR2y8p2F3UT-qtbaoUHhN6EkOxkyGyqNe5zrpOJlGQflmsmrZeLc_o4xZGiBMKXAhMWlime9sguEQ8UPj9D6hMw0M_0iLGDmqOMwxXsG2YPSzqEWLizlLugP
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/shielded-gke-nodes
- https://cloud-kb.sentinelone.com/integrity-monitoring-disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-shielded-gke-nodes-are-enabled
- http://docs.kics.io/latest/queries/terraform-queries/gcp/4b5ee6a4-5682-4725-8a7a-d9e9a51986c8/
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.4.0_L1.audit:398d6e285594568012b3a9c7378f96cb
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-integrity-monitoring-for-shielded-gke-nodes-is-enabled
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/hardening-your-cluster
---

# gcloud-gke-integrity-monitoring-disabled: GKE Node Pools Without Integrity Monitoring

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a5AMDmu4eR2y8p2F3UT-qtbaoUHhN6EkOxkyGyqNe5zrpOJlGQflmsmrZeLc_o4xZGiBMKXAhMWlime9sguEQ8UPj9D6hMw0M_0iLGDmqOMwxXsG2YPSzqEWLizlLugP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-gke-integrity-monitoring-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Integrity Monitoring is enabled for your Google Kubernetes Engine (GKE) cluster nodes to monitor and automatically check the runtime boot integrity using Google Cloud Monitoring service. This feature helps verify that the boot loader and other measured components remain untampered.

## PoC

```yaml
id: gcloud-gke-integrity-monitoring-disabled

info:
  name: GKE Node Pools Without Integrity Monitoring
  author: princechaddha
  severity: medium
  description: |
    Ensure that Integrity Monitoring is enabled for your Google Kubernetes Engine (GKE) cluster nodes to monitor and automatically check the runtime boot integrity using Google Cloud Monitoring service. This feature helps verify that the boot loader and other measured components remain untampered.
  impact: |
    Without Integrity Monitoring enabled, there is no automated verification of boot integrity for cluster nodes, making it harder to detect potential tampering or compromises of the boot components.
  remediation: |
    Re-create your node pools with Integrity Monitoring enabled using:
    gcloud container node-pools create POOL_NAME --cluster=CLUSTER_NAME --shielded-integrity-monitoring
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/shielded-gke-nodes
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-integrity-monitoring.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,monitoring,gcp-cloud-config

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
      gcloud container node-pools describe $nodePoolName --cluster $clusterName --location $location --project $projectId --format="yaml(config.shieldedInstanceConfig.enableIntegrityMonitoring)"

    matchers:
      - type: word
        words:
          - "shieldedInstanceConfig: {}"
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Node pool " + nodePoolName + " in GKE cluster " + clusterName + " (" + location + ") of project " + projectId + " does not have Integrity Monitoring enabled"'
# digest: 4b0a00483046022100e0450daa83613fb6bb5b9c14ebe08dbf94f072ae5b4ef68f0fa29996e7000921022100eb217161ae34a9d85c7b14d6e35b8eccece9f313377b60b544eda7dde99f7c18:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-integrity-monitoring-disabled-gke-node-pools-without-integrity-monitoring.yaml`](../../pocs/2025/2025_gcloud-gke-integrity-monitoring-disabled-gke-node-pools-without-integrity-monitoring.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-integrity-monitoring-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/shielded-gke-nodes
- https://cloud-kb.sentinelone.com/integrity-monitoring-disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-shielded-gke-nodes-are-enabled
- http://docs.kics.io/latest/queries/terraform-queries/gcp/4b5ee6a4-5682-4725-8a7a-d9e9a51986c8/
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.4.0_L1.audit:398d6e285594568012b3a9c7378f96cb
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-integrity-monitoring-for-shielded-gke-nodes-is-enabled
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/hardening-your-cluster
