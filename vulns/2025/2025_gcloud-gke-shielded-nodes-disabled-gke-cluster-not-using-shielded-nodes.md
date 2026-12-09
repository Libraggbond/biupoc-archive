---
title: 'gcloud-gke-shielded-nodes-disabled: GKE Cluster Not Using Shielded Nodes'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-shielded-nodes-disabled.yaml
biupoc_url: https://poc.biu.life/ti/TbTZaJvR1dIMYerth1ZWyNcOUXf56ffg67rX9VHnDydHnQKvQK2ZhMYKTWt_JdlyMKwwnWqpL-pEZFhtSglq3tEl5qCXNTNPH_K5g-U7cp9WVQjRR7sxaKU
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/shielded-gke-nodes
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-shielded-gke-nodes-are-enabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/use-shielded-cluster-nodes.html
- https://cloud-kb.sentinelone.com/shielded-nodes-disabled
- https://aquasecurity.github.io/tfsec/v1.28.11/checks/google/gke/node-shielding-enabled/
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/hardening-your-cluster
- https://cloud.google.com/blog/products/identity-security/exploring-container-security-bringing-shielded-vms-to-gke-with-shielded-gke-nodes
- https://stackoverflow.com/questions/67231528/gke-shielded-nodes-enabled-by-default-when-disabled-in-terraform
- https://docs.kics.io/2.1.9/queries/terraform-queries/gcp/579a0727-9c29-4d58-8195-fc5802a8bdb4/
---

# gcloud-gke-shielded-nodes-disabled: GKE Cluster Not Using Shielded Nodes

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TbTZaJvR1dIMYerth1ZWyNcOUXf56ffg67rX9VHnDydHnQKvQK2ZhMYKTWt_JdlyMKwwnWqpL-pEZFhtSglq3tEl5qCXNTNPH_K5g-U7cp9WVQjRR7sxaKU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Kubernetes Engine (GKE) clusters are configured to use Shielded GKE Nodes to protect against rootkits and bootkits. Shielded GKE Nodes provide verifiable node identity and integrity through the use of Secure Boot, virtual trusted platform module (vTPM)-enabled measured boot, and integrity monitoring.

## PoC

```yaml
id: gcloud-gke-shielded-nodes-disabled

info:
  name: GKE Cluster Not Using Shielded Nodes
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Kubernetes Engine (GKE) clusters are configured to use Shielded GKE Nodes to protect against rootkits and bootkits. Shielded GKE Nodes provide verifiable node identity and integrity through the use of Secure Boot, virtual trusted platform module (vTPM)-enabled measured boot, and integrity monitoring.
  impact: |
    Without Shielded GKE Nodes, cluster nodes are more vulnerable to boot-level and kernel-level malware, rootkits, and other advanced threats that can compromise node integrity.
  remediation: |
    Enable Shielded GKE Nodes for your clusters using the 'gcloud container clusters update' command with --enable-shielded-nodes flag or through the console. For new clusters, use --enable-shielded-nodes flag during cluster creation.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/use-shielded-cluster-nodes.html
    - https://cloud.google.com/kubernetes-engine/docs/how-to/shielded-gke-nodes
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,shielded-nodes,gcp-cloud-config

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
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(shieldedNodes.enabled)"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "shieldedNodes"

      - type: word
        words:
          - '"enabled": true'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " does not have Shielded Nodes enabled"'
# digest: 4b0a00483046022100b416836a56fbba80089a75e0f43936078213377af87fda46e14361eac9a15de002210090d4be65c1cdc8775a7688cfee11f71506396b1087ff9acb3a714d5aa74866ed:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-shielded-nodes-disabled-gke-cluster-not-using-shielded-nodes.yaml`](../../pocs/2025/2025_gcloud-gke-shielded-nodes-disabled-gke-cluster-not-using-shielded-nodes.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-shielded-nodes-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/shielded-gke-nodes
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/ensure-shielded-gke-nodes-are-enabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/use-shielded-cluster-nodes.html
- https://cloud-kb.sentinelone.com/shielded-nodes-disabled
- https://aquasecurity.github.io/tfsec/v1.28.11/checks/google/gke/node-shielding-enabled/
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/hardening-your-cluster
- https://cloud.google.com/blog/products/identity-security/exploring-container-security-bringing-shielded-vms-to-gke-with-shielded-gke-nodes
- https://stackoverflow.com/questions/67231528/gke-shielded-nodes-enabled-by-default-when-disabled-in-terraform
- https://docs.kics.io/2.1.9/queries/terraform-queries/gcp/579a0727-9c29-4d58-8195-fc5802a8bdb4/
