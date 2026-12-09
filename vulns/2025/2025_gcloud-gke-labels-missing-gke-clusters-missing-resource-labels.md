---
title: 'gcloud-gke-labels-missing: GKE Clusters Missing Resource Labels'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcloud-gke
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-labels-missing.yaml
biupoc_url: https://poc.biu.life/ti/tfFSmQr4NuBfmECTsGN_8N3bcP8svs_6c9-5S4S0D7_4vW7DHvKNcfyrZ5pOJaHQgbadcmj_3jY9jjt40bQ_UCdlBHuNECYoMYwtt6Tf65E
references:
- https://cve.imfht.com/poc_detail/dc1d8602076db2ef4ca4531939d3c87571c0764e?lang=en
- https://cve.imfht.com/poc_detail/dc1d8602076db2ef4ca4531939d3c87571c0764e
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/creating-managing-labels
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/use-labels-for-resource-management.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/ensure-gcp-resources-that-suppot-labels-have-labels
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/gke/use-cluster-labels/
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/tags
---

# gcloud-gke-labels-missing: GKE Clusters Missing Resource Labels

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tfFSmQr4NuBfmECTsGN_8N3bcP8svs_6c9-5S4S0D7_4vW7DHvKNcfyrZ5pOJaHQgbadcmj_3jY9jjt40bQ_UCdlBHuNECYoMYwtt6Tf65E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcloud-gke
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that user-defined labels are being used to tag, collect, and organize GKE clusters within your Google Cloud Platform (GCP) projects. User-defined labels are a lightweight and efficient way to group together related or associated cloud resources. These are unrelated to Kubernetes labels.

## PoC

```yaml
id: gcloud-gke-labels-missing

info:
  name: GKE Clusters Missing Resource Labels
  author: princechaddha
  severity: low
  description: |
    Ensure that user-defined labels are being used to tag, collect, and organize GKE clusters within your Google Cloud Platform (GCP) projects. User-defined labels are a lightweight and efficient way to group together related or associated cloud resources. These are unrelated to Kubernetes labels.
  impact: |
    Without proper resource labels, it becomes difficult to organize, track, and manage GKE clusters effectively, leading to potential operational inefficiencies and cost management challenges.
  remediation: |
    Add user-defined labels to your GKE clusters using the 'gcloud container clusters update' command with --update-labels flag or through the Google Cloud Console. Use meaningful labels like environment, team, billing, version, or owner.
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/creating-managing-labels
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/use-labels-for-resource-management.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,labels,management,gcp-cloud-config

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
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(resourceLabels)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " does not have any resource labels configured"'
# digest: 4a0a00473045022100cec40c141ca784c0e611ded193b478d6674d4103b8a7c7f03b6cfe445c636eca022004ecea9e8e1482644003f09fcd28328c7edc3fc19f2c3b1d38850b949e746c24:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-labels-missing-gke-clusters-missing-resource-labels.yaml`](../../pocs/2025/2025_gcloud-gke-labels-missing-gke-clusters-missing-resource-labels.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-labels-missing.yaml
- https://cve.imfht.com/poc_detail/dc1d8602076db2ef4ca4531939d3c87571c0764e?lang=en
- https://cve.imfht.com/poc_detail/dc1d8602076db2ef4ca4531939d3c87571c0764e
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/creating-managing-labels
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/GKE/use-labels-for-resource-management.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/ensure-gcp-resources-that-suppot-labels-have-labels
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/gke/use-cluster-labels/
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/tags
