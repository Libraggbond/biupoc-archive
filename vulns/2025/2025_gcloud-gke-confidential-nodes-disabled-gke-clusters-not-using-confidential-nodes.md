---
title: 'gcloud-gke-confidential-nodes-disabled: GKE Clusters Not Using Confidential Nodes'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-confidential-nodes-disabled.yaml
biupoc_url: https://poc.biu.life/ti/bQC1EuVPfwLnIlQMbc-kLR5DT00j6BH_9KyatTVM3IHeL-q_KiQPkl9koi-9ft6dEomv22tOZuuuthwq1ypy2ofm8-64s8CR0Q30LeV33HAkFGBUw-Ix004E4zZJBQ
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/confidential-gke-nodes
- https://cloud.google.com/blog/products/identity-security/announcing-general-availability-of-confidential-gke-nodes
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/enable-confidential-gke-nodes.html
- https://discuss.google.dev/t/gke-confidential-nodes-with-cluster-autoscaler/170076
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-confidential-gke-nodes-for-processing-encrypted-data-in-kubernetes/view
- https://github.com/hashicorp/terraform-provider-google/issues/13871
- https://medium.com/google-cloud/hardening-your-google-kubernetes-engine-deployment-part-1-acff4b671e43
- https://www.bionconsulting.com/blog/confidential-nodes-and-computing-in-gke
- https://cloud.google.com/blog/products/identity-security/expanding-google-clouds-confidential-computing-portfolio
---

# gcloud-gke-confidential-nodes-disabled: GKE Clusters Not Using Confidential Nodes

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bQC1EuVPfwLnIlQMbc-kLR5DT00j6BH_9KyatTVM3IHeL-q_KiQPkl9koi-9ft6dEomv22tOZuuuthwq1ypy2ofm8-64s8CR0Q30LeV33HAkFGBUw-Ix004E4zZJBQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Kubernetes Engine (GKE) cluster node pools use confidential GKE nodes to encrypt all running workloads. Confidential GKE nodes employ hardware-based memory encryption to safeguard your data and applications from unauthorized access or modification while in use.

## PoC

```yaml
id: gcloud-gke-confidential-nodes-disabled

info:
  name: GKE Clusters Not Using Confidential Nodes
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Kubernetes Engine (GKE) cluster node pools use confidential GKE nodes to encrypt all running workloads. Confidential GKE nodes employ hardware-based memory encryption to safeguard your data and applications from unauthorized access or modification while in use.
  impact: |
    Without confidential GKE nodes enabled, workload data may be vulnerable to unauthorized access or modification while in use, even if the underlying hardware is compromised.
  remediation: |
    Enable confidential GKE nodes for your cluster node pools using:
    gcloud container node-pools update POOL_NAME --cluster=CLUSTER_NAME --region=REGION --enable-confidential-nodes
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/confidential-gke-nodes
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-confidential-gke-nodes.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,encryption,gcp-cloud-config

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
      gcloud container node-pools describe $nodePoolName --cluster $clusterName --location $location --project $projectId --format="json(confidentialNodes.enabled)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Node pool " + nodePoolName + " in GKE cluster " + clusterName + " (" + location + ") of project " + projectId + " does not have confidential nodes enabled"'
# digest: 4b0a00483046022100b0e6356da4fd4cbd884550060526a32197cdb3a4a613b2f9f671a91c0a79bd48022100ff425b92399cdfc3d5e1a8452cb0e95012edc64f1f48ef740819bb56eb85ea00:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-confidential-nodes-disabled-gke-clusters-not-using-confidential-nodes.yaml`](../../pocs/2025/2025_gcloud-gke-confidential-nodes-disabled-gke-clusters-not-using-confidential-nodes.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-confidential-nodes-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/confidential-gke-nodes
- https://cloud.google.com/blog/products/identity-security/announcing-general-availability-of-confidential-gke-nodes
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/enable-confidential-gke-nodes.html
- https://discuss.google.dev/t/gke-confidential-nodes-with-cluster-autoscaler/170076
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-confidential-gke-nodes-for-processing-encrypted-data-in-kubernetes/view
- https://github.com/hashicorp/terraform-provider-google/issues/13871
- https://medium.com/google-cloud/hardening-your-google-kubernetes-engine-deployment-part-1-acff4b671e43
- https://www.bionconsulting.com/blog/confidential-nodes-and-computing-in-gke
- https://cloud.google.com/blog/products/identity-security/expanding-google-clouds-confidential-computing-portfolio
