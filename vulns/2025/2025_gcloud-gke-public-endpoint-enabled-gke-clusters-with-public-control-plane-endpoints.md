---
title: 'gcloud-gke-public-endpoint-enabled: GKE Clusters with Public Control Plane Endpoints'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-public-endpoint-enabled.yaml
biupoc_url: https://poc.biu.life/ti/qXFpe1xN94Tloc0tMn4SdKJyRp0sptQmhJKVrO2WX0GE_CfgD208u8kX_hmY48F9Znzl_bbAKr3V6XckGASKj9E3UKpTXhxdZWacOmsvTxKD4lZNjID4mcSZh4WllkzNbDI
references:
- https://cloud.google.com/blog/products/containers-kubernetes/new-dns-based-endpoint-for-the-gke-control-plane
- https://cloud.google.com/blog/products/containers-kubernetes/simplifying-gke-cluster-and-control-plane-networking/
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/network-isolation
- https://developer.cyberark.com/blog/using-gke-dns-based-endpoints-for-secure-cluster-access/
- https://medium.com/google-cloud/finally-a-secure-and-simple-way-to-let-your-external-ci-cd-pipeline-deploy-to-private-gke-clusters-ff5268c9602c
- https://cloud.google.com/kubernetes-engine/docs/concepts/private-service-connect
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-10
- https://googlecloudarchitect.us/gke-control-plane-and-public-ips/
---

# gcloud-gke-public-endpoint-enabled: GKE Clusters with Public Control Plane Endpoints

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qXFpe1xN94Tloc0tMn4SdKJyRp0sptQmhJKVrO2WX0GE_CfgD208u8kX_hmY48F9Znzl_bbAKr3V6XckGASKj9E3UKpTXhxdZWacOmsvTxKD4lZNjID4mcSZh4WllkzNbDI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Kubernetes Engine (GKE) clusters are configured to use private endpoints only for control plane access, effectively disabling external access to the Kubernetes API. This requires configuring the GKE cluster with private nodes, a private master IP range, and IP aliasing.

## PoC

```yaml
id: gcloud-gke-public-endpoint-enabled

info:
  name: GKE Clusters with Public Control Plane Endpoints
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Kubernetes Engine (GKE) clusters are configured to use private endpoints only for control plane access, effectively disabling external access to the Kubernetes API. This requires configuring the GKE cluster with private nodes, a private master IP range, and IP aliasing.
  impact: |
    While Kubernetes API requires authentication tokens for sensitive actions, a vulnerability could expose it with unrestricted access. Moreover, attackers could potentially identify the cluster and Kubernetes API version to check for known vulnerabilities.
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/private-clusters
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/clusters-with-private-endpoints.html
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
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(privateClusterConfig.enablePrivateEndpoint)"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "endpoint"

      - type: word
        words:
          - "enablePrivateEndpoint"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " has public endpoint access enabled"'
# digest: 4b0a00483046022100904df4c3745b03d1679b12a748ef030c57501584810a0f7df12beaa36cc2cbba022100cae9cdde8b792d1fcf21772a978e14154a375f0e793e8099291077918b5cb584:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-public-endpoint-enabled-gke-clusters-with-public-control-plane-endpoints.yaml`](../../pocs/2025/2025_gcloud-gke-public-endpoint-enabled-gke-clusters-with-public-control-plane-endpoints.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-public-endpoint-enabled.yaml
- https://cloud.google.com/blog/products/containers-kubernetes/new-dns-based-endpoint-for-the-gke-control-plane
- https://cloud.google.com/blog/products/containers-kubernetes/simplifying-gke-cluster-and-control-plane-networking/
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/network-isolation
- https://developer.cyberark.com/blog/using-gke-dns-based-endpoints-for-secure-cluster-access/
- https://medium.com/google-cloud/finally-a-secure-and-simple-way-to-let-your-external-ci-cd-pipeline-deploy-to-private-gke-clusters-ff5268c9602c
- https://cloud.google.com/kubernetes-engine/docs/concepts/private-service-connect
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-10
- https://googlecloudarchitect.us/gke-control-plane-and-public-ips/
