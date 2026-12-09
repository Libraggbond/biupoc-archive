---
title: 'gcloud-gke-intranode-visibility-disabled: GKE Clusters Without Intranode Visibility Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-intranode-visibility-disabled.yaml
biupoc_url: https://poc.biu.life/ti/-mxsSR6b7JulTlvS8sO7P1J0_vLEfEJTrVUKKdUD1sweHk1n3DlpXp_DzI7atbmSXujwOhhPIeOTmy4Lll6oDEUaxmNTP4MXNiXuf-Em2pFlYrRYf6fwbBcSiL1GCDj6En06
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/intranode-visibility
- https://orca.security/resources/blog/gke-intra-node-visibility-is-disabled/
- https://www.reddit.com/r/googlecloud/comments/1jjoug5/gke_intranode_visibility_should_be_enabled/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/enable-vpc-flow-logs-and-intranode-visibility
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_Autopilot_v1.3.0_L1.audit:9c708b92bb8f7829600a778f91e57467
- https://gkesecurity.guide/cluster_configuration/
- https://price2meet.com/gcp/docs/kubernetes-engine_docs_how-to_intranode-visibility.pdf
---

# gcloud-gke-intranode-visibility-disabled: GKE Clusters Without Intranode Visibility Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-mxsSR6b7JulTlvS8sO7P1J0_vLEfEJTrVUKKdUD1sweHk1n3DlpXp_DzI7atbmSXujwOhhPIeOTmy4Lll6oDEUaxmNTP4MXNiXuf-Em2pFlYrRYf6fwbBcSiL1GCDj6En06) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that intranode visibility is enabled for your Google Kubernetes Engine (GKE) clusters. This allows you to monitor and troubleshoot network traffic between pods running on the same node, enhancing both visibility and security. When enabled, packets exchanged between Pods are always processed by the VPC network.

## PoC

```yaml
id: gcloud-gke-intranode-visibility-disabled

info:
  name: GKE Clusters Without Intranode Visibility Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that intranode visibility is enabled for your Google Kubernetes Engine (GKE) clusters. This allows you to monitor and troubleshoot network traffic between pods running on the same node, enhancing both visibility and security. When enabled, packets exchanged between Pods are always processed by the VPC network.
  impact: |
    Without intranode visibility enabled, you cannot capture flow logs, enforce firewall rules, or use packet mirroring for traffic between pods on the same node, limiting your ability to monitor and secure intra-node communications.
  remediation: |
    Enable intranode visibility for your GKE clusters using:
    gcloud container clusters update CLUSTER_NAME --region=REGION --enable-intra-node-visibility
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/intranode-visibility
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-intranode-visibility.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,networking,visibility,gcp-cloud-config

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
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(networkConfig.enableIntraNodeVisibility)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " does not have intranode visibility enabled"'
# digest: 4b0a004830460221008899b36800ba2b1293816df2d2f2f4b054b412d5a45f2c8aa6fa0abb79408248022100930a25b265acb2988e89345e9ab7d51d7a9423a094aad1bf3c169d8bb63c6f26:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-intranode-visibility-disabled-gke-clusters-without-intranode-visibility-enabled.yaml`](../../pocs/2025/2025_gcloud-gke-intranode-visibility-disabled-gke-clusters-without-intranode-visibility-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-intranode-visibility-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/intranode-visibility
- https://orca.security/resources/blog/gke-intra-node-visibility-is-disabled/
- https://www.reddit.com/r/googlecloud/comments/1jjoug5/gke_intranode_visibility_should_be_enabled/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/enable-vpc-flow-logs-and-intranode-visibility
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_Autopilot_v1.3.0_L1.audit:9c708b92bb8f7829600a778f91e57467
- https://gkesecurity.guide/cluster_configuration/
- https://price2meet.com/gcp/docs/kubernetes-engine_docs_how-to_intranode-visibility.pdf
