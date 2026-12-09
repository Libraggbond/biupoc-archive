---
title: 'gcloud-gke-sandbox-disabled: GKE Cluster Not Using Sandbox with gVisor'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke sandbox disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-sandbox-disabled.yaml
biupoc_url: https://poc.biu.life/ti/cLvEZfcyiuGUzW-lEQ0WLk8WhRE_F3aNSyBEmL9xfuOt0zLDDKs9DSW8B_5xyh0nza0NdHwZFjpwUq9Spdh2xjc0LOdzFVqlnIJu6dXIuCy8ldqldF4PzqK_
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/sandbox-pods
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/enable-gke-sandbox-with-gvisor.html
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/sandbox-pods
- https://oneuptime.com/blog/post/2026-02-09-gke-sandbox-gvisor-workload-isolation/view
- https://www.reddit.com/r/kubernetes/comments/10wfw7u/why_gvisor_greyed_out_in_default_pool_in_gke/
- https://gkesecurity.guide/cluster_configuration/
- https://oneuptime.com/blog/post/2026-02-17-how-to-use-gke-sandbox-gvisor-to-isolate-untrusted-workloads-at-the-container-level/view
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.6.1_L2.audit:ff06dddce14c11a074e5438517b590dd
- https://github.com/terraform-google-modules/terraform-google-kubernetes-engine/issues/363
- https://cloud.google.com/kubernetes-engine/docs/how-to/sandbox-pods
---

# gcloud-gke-sandbox-disabled: GKE Cluster Not Using Sandbox with gVisor

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cLvEZfcyiuGUzW-lEQ0WLk8WhRE_F3aNSyBEmL9xfuOt0zLDDKs9DSW8B_5xyh0nza0NdHwZFjpwUq9Spdh2xjc0LOdzFVqlnIJu6dXIuCy8ldqldF4PzqK_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke sandbox disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Kubernetes Engine (GKE) clusters are configured to use GKE Sandbox with gVisor to provide an additional layer of security isolation for containers. GKE Sandbox uses gVisor, a container runtime sandbox, to help isolate containers and protect the underlying host kernel.

## PoC

```yaml
id: gcloud-gke-sandbox-disabled

info:
  name: GKE Cluster Not Using Sandbox with gVisor
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Kubernetes Engine (GKE) clusters are configured to use GKE Sandbox with gVisor to provide an additional layer of security isolation for containers. GKE Sandbox uses gVisor, a container runtime sandbox, to help isolate containers and protect the underlying host kernel.
  impact: |
    Without GKE Sandbox enabled, containers may have direct access to host kernel system calls, potentially increasing security risks and vulnerability to container escape attacks.
  remediation: |
    Enable GKE Sandbox for your clusters using the 'gcloud container clusters create' command with --sandbox=type=gvisor flag or modify existing node pools to use gVisor sandbox.
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/sandbox-pods
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-gke-sandbox-with-gvisor.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,sandbox,gvisor,gcp-cloud-config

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
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(nodePools[].config.sandboxConfig.type)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " does not have Sandbox with gVisor enabled"'
# digest: 4a0a0047304502203b8ac0ab6fd9ee42b6a61e47efc33d2b6e5631da71b2d2f8f7d9b8fe2011449d022100b0a23f1e7015bcc891d4717b1cdbf0e053307914a7fabab9b0c16edf485ebae6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-sandbox-disabled-gke-cluster-not-using-sandbox-with-gvisor.yaml`](../../pocs/2025/2025_gcloud-gke-sandbox-disabled-gke-cluster-not-using-sandbox-with-gvisor.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-sandbox-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/sandbox-pods
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/enable-gke-sandbox-with-gvisor.html
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/sandbox-pods
- https://oneuptime.com/blog/post/2026-02-09-gke-sandbox-gvisor-workload-isolation/view
- https://www.reddit.com/r/kubernetes/comments/10wfw7u/why_gvisor_greyed_out_in_default_pool_in_gke/
- https://gkesecurity.guide/cluster_configuration/
- https://oneuptime.com/blog/post/2026-02-17-how-to-use-gke-sandbox-gvisor-to-isolate-untrusted-workloads-at-the-container-level/view
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.6.1_L2.audit:ff06dddce14c11a074e5438517b590dd
- https://github.com/terraform-google-modules/terraform-google-kubernetes-engine/issues/363
- https://cloud.google.com/kubernetes-engine/docs/how-to/sandbox-pods
