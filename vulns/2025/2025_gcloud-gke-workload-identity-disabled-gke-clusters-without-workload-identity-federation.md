---
title: 'gcloud-gke-workload-identity-disabled: GKE Clusters Without Workload Identity Federation'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke workload identity disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-workload-identity-disabled.yaml
biupoc_url: https://poc.biu.life/ti/vmwmI5VncoDqHKR8kU4wQtEsOuIBWoKBoh1eTe9rHZWsoqsL9Ae-VOG7YEbE2_xZ0U3ZcGcrYP5Wm8i1YA21OmMBkpO-DbgyjZ0SnPLZ6IQSWJt3p6Ui96epUprBzIZyT4fQzQ
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/workload-identity
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/workload-identity
- https://www.binadox.com/blog/binadox-article-disable-workload-identity-cluster-creation/
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/gke-no-workload-identity/
- https://www.cloudkeeper.com/insights/blog/gke-workload-identity-federation-explained-2026
- https://computingforgeeks.com/gke-workload-identity-federation-complete-guide/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/disable-workload-identity-cluster-creation.html
- https://oneuptime.com/blog/post/2026-02-17-how-to-troubleshoot-gke-workload-identity-federation-token-exchange-failures/view
---

# gcloud-gke-workload-identity-disabled: GKE Clusters Without Workload Identity Federation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vmwmI5VncoDqHKR8kU4wQtEsOuIBWoKBoh1eTe9rHZWsoqsL9Ae-VOG7YEbE2_xZ0U3ZcGcrYP5Wm8i1YA21OmMBkpO-DbgyjZ0SnPLZ6IQSWJt3p6Ui96epUprBzIZyT4fQzQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke workload identity disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Workload Identity Federation is enabled for your Google Kubernetes Engine (GKE) clusters to securely connect to Google Cloud APIs from Kubernetes workloads. Workload Identity Federation enhances security, simplifies access management, and eliminates the need for less secure methods like service account keys.

## PoC

```yaml
id: gcloud-gke-workload-identity-disabled

info:
  name: GKE Clusters Without Workload Identity Federation
  author: princechaddha
  severity: medium
  description: |
    Ensure that Workload Identity Federation is enabled for your Google Kubernetes Engine (GKE) clusters to securely connect to Google Cloud APIs from Kubernetes workloads. Workload Identity Federation enhances security, simplifies access management, and eliminates the need for less secure methods like service account keys.
  impact: |
    Without Workload Identity Federation enabled, applications may rely on less secure authentication methods like service account keys, increasing the risk of credential exposure and unauthorized access to Google Cloud resources.
  remediation: |
    Enable Workload Identity Federation for your GKE clusters using:
    gcloud container clusters update CLUSTER_NAME --region=REGION --workload-pool=PROJECT_ID.svc.id.goog
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/workload-identity
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-workload-identity.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,iam,gcp-cloud-config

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
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(workloadIdentityConfig)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " does not have Workload Identity Federation enabled"'
# digest: 4a0a0047304502202829d6a8a4046b6d34675689196cb8e942959f81f10b2cca31cd3e368a48544a022100e8fef52c590ae1a6898b26120bdda5a54ba565664339f096a34c6d6079579b60:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-workload-identity-disabled-gke-clusters-without-workload-identity-federation.yaml`](../../pocs/2025/2025_gcloud-gke-workload-identity-disabled-gke-clusters-without-workload-identity-federation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-workload-identity-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/workload-identity
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/workload-identity
- https://www.binadox.com/blog/binadox-article-disable-workload-identity-cluster-creation/
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/gke-no-workload-identity/
- https://www.cloudkeeper.com/insights/blog/gke-workload-identity-federation-explained-2026
- https://computingforgeeks.com/gke-workload-identity-federation-complete-guide/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/disable-workload-identity-cluster-creation.html
- https://oneuptime.com/blog/post/2026-02-17-how-to-troubleshoot-gke-workload-identity-federation-token-exchange-failures/view
