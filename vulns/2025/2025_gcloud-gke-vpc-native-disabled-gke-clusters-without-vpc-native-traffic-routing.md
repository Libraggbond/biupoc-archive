---
title: 'gcloud-gke-vpc-native-disabled: GKE Clusters Without VPC-Native Traffic Routing'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-vpc-native-disabled.yaml
biupoc_url: https://poc.biu.life/ti/sOZ28p213ikGFKM-IWutwJezBRIYfPzCABzXORlzT82voeA-AYIaKeMKtyOsaX8DII-5dF7L-_mC5KxXrqm6-HeV3FJQZN7GGx5oWHtTRQtUoU1bLReakRS_zeiQHPFOR8zx
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/alias-ips
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/alias-ips
- https://oneuptime.com/blog/post/2026-02-17-how-to-choose-between-vpc-native-and-routes-based-gke-clusters/view
- https://www.binadox.com/blog/binadox-article-enable-vpc-native-traffic-routing/
- https://cloud.google.com/blog/products/gcp/introducing-vpc-native-clusters-for-google-kubernetes-engine
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-15
- https://stackoverflow.com/questions/62994977/gke-vpc-native-cluster-and-connectivity-to-cloud-sql
- https://serverfault.com/questions/927365/enable-vpc-native-alias-ip-on-an-existing-gke-cluster
- https://medium.com/google-cloud/vpc-native-clusters-on-google-kubernetes-engine-b7c022c07510
- https://docs.cloud.google.com/kubernetes-engine/docs/best-practices/networking
---

# gcloud-gke-vpc-native-disabled: GKE Clusters Without VPC-Native Traffic Routing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sOZ28p213ikGFKM-IWutwJezBRIYfPzCABzXORlzT82voeA-AYIaKeMKtyOsaX8DII-5dF7L-_mC5KxXrqm6-HeV3FJQZN7GGx5oWHtTRQtUoU1bLReakRS_zeiQHPFOR8zx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that VPC-native traffic routing is enabled for your Google Kubernetes Engine (GKE) clusters. This feature enhances integration with Google Cloud's VPC, improving network performance, scalability, and security through the use of alias IP address ranges.

## PoC

```yaml
id: gcloud-gke-vpc-native-disabled

info:
  name: GKE Clusters Without VPC-Native Traffic Routing
  author: princechaddha
  severity: medium
  description: |
    Ensure that VPC-native traffic routing is enabled for your Google Kubernetes Engine (GKE) clusters. This feature enhances integration with Google Cloud's VPC, improving network performance, scalability, and security through the use of alias IP address ranges.
  impact: |
    Without VPC-native traffic routing enabled, clusters lack enhanced network-level anti-spoofing checks, granular firewall controls for pods, and efficient direct access to hosted services. This can lead to reduced network performance and security capabilities.
  remediation: |
    Re-create your GKE clusters with VPC-native traffic routing using:
    gcloud container clusters create CLUSTER_NAME --enable-ip-alias
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/alias-ips
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/enable-vpc-native-traffic-routing.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,networking,vpc,gcp-cloud-config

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
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="json(ipAllocationPolicy.useIpAliases)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " does not have VPC-native traffic routing enabled"'
# digest: 490a0046304402205241159cc4be909f69168ee2dc573e09c1bc00d54a7001effc121a2b7df45c65022058dcaa215c6bf0509b0c691af32cd8e382773ecac82d02f22cc5cd1c3fa59e64:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-vpc-native-disabled-gke-clusters-without-vpc-native-traffic-routing.yaml`](../../pocs/2025/2025_gcloud-gke-vpc-native-disabled-gke-clusters-without-vpc-native-traffic-routing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-vpc-native-disabled.yaml
- https://docs.cloud.google.com/kubernetes-engine/docs/concepts/alias-ips
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/alias-ips
- https://oneuptime.com/blog/post/2026-02-17-how-to-choose-between-vpc-native-and-routes-based-gke-clusters/view
- https://www.binadox.com/blog/binadox-article-enable-vpc-native-traffic-routing/
- https://cloud.google.com/blog/products/gcp/introducing-vpc-native-clusters-for-google-kubernetes-engine
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-15
- https://stackoverflow.com/questions/62994977/gke-vpc-native-cluster-and-connectivity-to-cloud-sql
- https://serverfault.com/questions/927365/enable-vpc-native-alias-ip-on-an-existing-gke-cluster
- https://medium.com/google-cloud/vpc-native-clusters-on-google-kubernetes-engine-b7c022c07510
- https://docs.cloud.google.com/kubernetes-engine/docs/best-practices/networking
