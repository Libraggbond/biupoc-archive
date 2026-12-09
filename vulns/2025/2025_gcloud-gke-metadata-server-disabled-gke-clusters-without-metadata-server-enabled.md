---
title: 'gcloud-gke-metadata-server-disabled: GKE Clusters Without Metadata Server Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-gke-metadata-server-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-metadata-server-disabled.yaml
biupoc_url: https://poc.biu.life/ti/QDUzf-1Qr6mflnmH61Cjw6aAIx0mwuW-gShlGxxX9osjHmnVtZiafIom6PtAmxF1JSpUu2VD_HZCtFH1oF8ZwUDuX5d2vmH5LJBgh3MGJbkYq4x6DmlpWDwXJYBF4w
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-the-gke-metadata-server-is-enabled
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.3.0_L2.audit:015de0b95e1a250255457a3831030b5f
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/protecting-cluster-metadata
- https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/authentication
- https://stackoverflow.com/questions/58665255/how-does-the-gke-metadata-server-work-in-workload-identity
- https://www.binadox.com/blog/binadox-article-enable-metadata-server/
- https://medium.com/airwallex-engineering/how-we-deal-with-a-google-kubernetes-engine-gke-metadata-server-outage-b627958ee7ad
- https://gkesecurity.guide/cluster_configuration/
- https://www.cloudbabble.co.uk/2023-02-17-GKE-Workload-Identity/
- https://github.com/matheuscscp/gke-metadata-server
---

# gcloud-gke-metadata-server-disabled: GKE Clusters Without Metadata Server Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QDUzf-1Qr6mflnmH61Cjw6aAIx0mwuW-gShlGxxX9osjHmnVtZiafIom6PtAmxF1JSpUu2VD_HZCtFH1oF8ZwUDuX5d2vmH5LJBgh3MGJbkYq4x6DmlpWDwXJYBF4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-gke-metadata-server-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that GKE Metadata Server is enabled for your Google Kubernetes Engine (GKE) cluster nodes to enhance security by restricting workload access to sensitive instance information. The GKE Metadata Server feature requires Workload Identity for improved authentication and authorization.

## PoC

```yaml
id: gcloud-gke-metadata-server-disabled

info:
  name: GKE Clusters Without Metadata Server Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that GKE Metadata Server is enabled for your Google Kubernetes Engine (GKE) cluster nodes to enhance security by restricting workload access to sensitive instance information. The GKE Metadata Server feature requires Workload Identity for improved authentication and authorization.
  impact: |
    Without GKE Metadata Server enabled, pods have unrestricted access to the node's underlying metadata server, which contains sensitive information including kubelet credentials and VM instance identity tokens.
  remediation: |
    Enable GKE Metadata Server for your cluster node pools using:
    gcloud container node-pools update POOL_NAME --cluster=CLUSTER_NAME --workload-metadata-from-node=GKE_METADATA
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/protecting-cluster-metadata
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-metadata-server.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,metadata,gcp-cloud-config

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
      gcloud container node-pools describe $nodePoolName --cluster $clusterName --location $location --project $projectId --format="value(config.workloadMetadataConfig)"

    matchers:
      - type: word
        words:
          - "GCE_METADATA"

    extractors:
      - type: dsl
        dsl:
          - '"Node pool " + nodePoolName + " in GKE cluster " + clusterName + " (" + location + ") of project " + projectId + " does not have GKE Metadata Server enabled"'
# digest: 4a0a004730450220032973e1d5cfb3eca87da458a87738a9748b47831c57c591fb6536e4fbd9ec2a022100ce340afdf94700b4d0ec9782cc9a4bb462793479ed15dee0bdc4b1e2027b5d32:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-metadata-server-disabled-gke-clusters-without-metadata-server-enabled.yaml`](../../pocs/2025/2025_gcloud-gke-metadata-server-disabled-gke-clusters-without-metadata-server-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-metadata-server-disabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-the-gke-metadata-server-is-enabled
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.3.0_L2.audit:015de0b95e1a250255457a3831030b5f
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/protecting-cluster-metadata
- https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/authentication
- https://stackoverflow.com/questions/58665255/how-does-the-gke-metadata-server-work-in-workload-identity
- https://www.binadox.com/blog/binadox-article-enable-metadata-server/
- https://medium.com/airwallex-engineering/how-we-deal-with-a-google-kubernetes-engine-gke-metadata-server-outage-b627958ee7ad
- https://gkesecurity.guide/cluster_configuration/
- https://www.cloudbabble.co.uk/2023-02-17-GKE-Workload-Identity/
- https://github.com/matheuscscp/gke-metadata-server
