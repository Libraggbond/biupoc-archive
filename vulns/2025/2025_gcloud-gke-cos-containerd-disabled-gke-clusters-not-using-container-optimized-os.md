---
title: 'gcloud-gke-cos-containerd-disabled: GKE Clusters Not Using Container-Optimized OS'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke cos containerd disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-cos-containerd-disabled.yaml
biupoc_url: https://poc.biu.life/ti/HwcO0H4A71JhkrjYfF_jO3StbOU2m1Qlo49WiFaDoZEDQ-Ec2ySI4nOEvX-DI12pO6vSh40SXM1GuU949fMJYzJT8WzUh3UkJj-BuargIbZXxQUu0ryCJXxAJ6qUiGHZlg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-cos-containerd-disabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-14
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/node-images
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/gke/node-pool-uses-cos/
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.5.0_L2.audit:a891741b76a5c44f577a8a6c4a583232
- https://docs.datadoghq.com/security/default_rules/def-000-z1p/
---

# gcloud-gke-cos-containerd-disabled: GKE Clusters Not Using Container-Optimized OS

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HwcO0H4A71JhkrjYfF_jO3StbOU2m1Qlo49WiFaDoZEDQ-Ec2ySI4nOEvX-DI12pO6vSh40SXM1GuU949fMJYzJT8WzUh3UkJj-BuargIbZXxQUu0ryCJXxAJ6qUiGHZlg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke cos containerd disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Kubernetes Engine (GKE) cluster nodes use the Container-Optimized OS (cos_containerd), a managed, optimized, and hardened base OS provided by GKE to limit the host's attack surface. cos_containerd's layered architecture enables advanced GKE features like gVisor and Image Streaming, and offers improved resource efficiency and security.

## PoC

```yaml
id: gcloud-gke-cos-containerd-disabled

info:
  name: GKE Clusters Not Using Container-Optimized OS
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Kubernetes Engine (GKE) cluster nodes use the Container-Optimized OS (cos_containerd), a managed, optimized, and hardened base OS provided by GKE to limit the host's attack surface. cos_containerd's layered architecture enables advanced GKE features like gVisor and Image Streaming, and offers improved resource efficiency and security.
  impact: |
    Not using Container-Optimized OS with containerd can result in reduced security posture and inability to use advanced GKE features. Other OS images may have larger attack surfaces and lack the optimizations specific to container workloads.
  remediation: |
    Update your GKE node pools to use Container-Optimized OS with containerd using the command:
    gcloud container clusters upgrade CLUSTER_NAME --node-pool POOL_NAME --image-type cos_containerd
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/concepts/node-images
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/use-cos-containerd.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,containers,gcp-cloud-config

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
      gcloud container node-pools describe $nodePoolName --cluster $clusterName --location $location --project $projectId --format="json(config.imageType)"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "COS_CONTAINERD"
        negative: true

      - type: regex
        regex:
          - '(?m)^.*$'

    extractors:
      - type: dsl
        dsl:
          - '"Node pool " + nodePoolName + " in GKE cluster " + clusterName + " (" + location + ") of project " + projectId + " is not using Container-Optimized OS with containerd"'
# digest: 490a004630440220384831859cdde26777efea3694796ead3e70bcc77f3747cf9f912d33d823e06d022054ebbfa9e21bec19af80d2159e99b1d38b24a1d8c8679ff621572b4dc117e569:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-cos-containerd-disabled-gke-clusters-not-using-container-optimized-os.yaml`](../../pocs/2025/2025_gcloud-gke-cos-containerd-disabled-gke-clusters-not-using-container-optimized-os.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-cos-containerd-disabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-14
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/node-images
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/gke/node-pool-uses-cos/
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.5.0_L2.audit:a891741b76a5c44f577a8a6c4a583232
- https://docs.datadoghq.com/security/default_rules/def-000-z1p/
