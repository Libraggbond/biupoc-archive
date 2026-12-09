---
title: 'gcloud-gke-private-nodes-disabled: GKE Clusters Without Private Nodes Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke private nodes disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-private-nodes-disabled.yaml
biupoc_url: https://poc.biu.life/ti/9_CkP6dVVw-SbHifOBivCXrBLZsclnysGzymhye3cAAcKAEcc7VsmvglMxD3HQ4OmH1iQkaHvtSqllcrxGrjFBMt_C7fJEplNRUIKPocRk5wtTsa3QAQ0qXAnX8
references:
- https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-private-nodes.html
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/legacy/network-isolation
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-6
- https://oneuptime.com/blog/post/2026-02-17-how-to-fix-gke-private-cluster-nodes-unable-to-pull-images-from-container-registry/view
- https://www.binadox.com/blog/binadox-article-enable-private-nodes/
- https://dev.to/monarene/hardening-cluster-security-in-google-kubernetes-engine-3n30
- https://cloud.google.com/blog/products/containers-kubernetes/simplifying-gke-cluster-and-control-plane-networking/
- https://medium.com/google-cloud/completely-private-gke-clusters-with-no-internet-connectivity-945fffae1ccd
- https://gkesecurity.guide/cluster_configuration/
- https://nuclei-templates.com/vulnerability/dast/
---

# gcloud-gke-private-nodes-disabled: GKE Clusters Without Private Nodes Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9_CkP6dVVw-SbHifOBivCXrBLZsclnysGzymhye3cAAcKAEcc7VsmvglMxD3HQ4OmH1iQkaHvtSqllcrxGrjFBMt_C7fJEplNRUIKPocRk5wtTsa3QAQ0qXAnX8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke private nodes disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Kubernetes Engine (GKE) clusters are configured to provision all nodes with only internal IP addresses (private nodes). This prevents external clients from accessing the nodes and prevents the nodes from having direct access to the Internet, reducing the attack surface.

## PoC

```yaml
id: gcloud-gke-private-nodes-disabled

info:
  name: GKE Clusters Without Private Nodes Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Kubernetes Engine (GKE) clusters are configured to provision all nodes with only internal IP addresses (private nodes). This prevents external clients from accessing the nodes and prevents the nodes from having direct access to the Internet, reducing the attack surface.
  impact: |
    Without private nodes enabled, cluster nodes are assigned public IP addresses, making them potentially accessible from the internet and increasing the risk of unauthorized access or attacks.
  remediation: |
    Enable private nodes for your GKE clusters using:
    gcloud container clusters update CLUSTER_NAME --enable-private-nodes --enable-ip-alias
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/private-clusters
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-private-nodes.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,networking,gcp-cloud-config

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
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(networkConfig.defaultEnablePrivateNodes)"

    matchers:
      - type: word
        words:
          - '"defaultEnablePrivateNodes": false'

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " does not have private nodes enabled"'
# digest: 4a0a004730450220056578bdd56ec7a99d04bb349ebb707f293b5cb711eb8b7179508552fda848b0022100b2a55e757d2ecf30526ddad67056f170f0551023a64122ef57294aa4d10f0984:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-private-nodes-disabled-gke-clusters-without-private-nodes-enabled.yaml`](../../pocs/2025/2025_gcloud-gke-private-nodes-disabled-gke-clusters-without-private-nodes-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-private-nodes-disabled.yaml
- https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-private-nodes.html
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/legacy/network-isolation
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-6
- https://oneuptime.com/blog/post/2026-02-17-how-to-fix-gke-private-cluster-nodes-unable-to-pull-images-from-container-registry/view
- https://www.binadox.com/blog/binadox-article-enable-private-nodes/
- https://dev.to/monarene/hardening-cluster-security-in-google-kubernetes-engine-3n30
- https://cloud.google.com/blog/products/containers-kubernetes/simplifying-gke-cluster-and-control-plane-networking/
- https://medium.com/google-cloud/completely-private-gke-clusters-with-no-internet-connectivity-945fffae1ccd
- https://gkesecurity.guide/cluster_configuration/
- https://nuclei-templates.com/vulnerability/dast/
