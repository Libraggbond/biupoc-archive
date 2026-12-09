---
title: 'gcloud-dataproc-public-access: Dataproc Cluster Publicly Accessible'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud dataproc
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dataproc/gcloud-dataproc-public-access.yaml
biupoc_url: https://poc.biu.life/ti/wmf1McgLzN8NNZ2kQR_Ny1cTsQVw9QzSQZIcxAguoM0Ul1ehVJyBhGLrWSAcUqJ32p1Xh0_aLV9jaX0_Br_KPxCXzbrLyBMl-2gDkfZ6SQ
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-public-policies/ensure-gcp-dataproc-cluster-is-not-anonymously-or-publicly-accessible
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/gcp/dataproc_clusters_is_public/
- https://cve.imfht.com/poc_detail/ef0ef142b8828046fc8d1aac4d9b30b5427e51f8
- https://orca.security/resources/blog/unauthenticated-access-to-google-cloud-dataproc/
- https://blog.qualys.com/vulnerabilities-threat-research/2024/05/22/totalcloud-insights-uncovering-the-hidden-dangers-in-google-cloud-dataproc
- https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/clusters/create
- https://cloud.google.com/blog/products/data-analytics/announcing-dataproc-multi-tenant-clusters
- https://stackoverflow.com/questions/79038651/creating-dataproc-cluster-with-public-ip-address-using-dataproccreateclusteroper
---

# gcloud-dataproc-public-access: Dataproc Cluster Publicly Accessible

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wmf1McgLzN8NNZ2kQR_Ny1cTsQVw9QzSQZIcxAguoM0Ul1ehVJyBhGLrWSAcUqJ32p1Xh0_aLV9jaX0_Br_KPxCXzbrLyBMl-2gDkfZ6SQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud dataproc
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Dataproc clusters are not configured with external IP addresses to minimize exposure to the Internet. When external IP addresses are assigned to Dataproc clusters, the cluster instances are exposed directly to the Internet. This increases the attack surface and risks accidental data exposure if firewall rules are misconfigured.

## PoC

```yaml
id: gcloud-dataproc-public-access

info:
  name: Dataproc Cluster Publicly Accessible
  author: princechaddha
  severity: high
  description: |
    Ensure that your Google Cloud Dataproc clusters are not configured with external IP addresses to minimize exposure to the Internet. When external IP addresses are assigned to Dataproc clusters, the cluster instances are exposed directly to the Internet. This increases the attack surface and risks accidental data exposure if firewall rules are misconfigured.
  impact: |
    Publicly accessible Dataproc clusters increase the attack surface and risk of data exposure, as cluster instances can be directly accessed from the internet.
  remediation: |
    Re-create your Dataproc clusters with internal IP addresses only by using the '--no-address' flag or enabling 'Internal IP only' in the console. This ensures cluster instances use private IP addresses and communicate over internal networks only.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/Dataproc/publicly-accessible-dataproc-clusters.html
    - https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/network
  tags: cloud,devops,gcp,gcloud,dataproc,security,networking,public-access,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let cluster of iterate(template.clusters)){
      cluster = JSON.parse(cluster)
      set("clusterName", cluster.clusterName)
      set("region", cluster.region)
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
      gcloud dataproc clusters list --project $projectId --format="json"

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
      gcloud dataproc clusters describe $clusterName --region $region --project $projectId --format=json

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"Dataproc cluster " + clusterName + " in region " + region + " of project " + projectId + " is configured with external IP addresses and is publicly accessible"'
# digest: 4a0a0047304502207ce3d64926d4554201d0410b7dbf479087627c27507152255ff64ad60efe92f70221008746467395042dffd6adf74451c93122a948fbe6805d97c1c05c0ea8951bacc5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-dataproc-public-access-dataproc-cluster-publicly-accessible.yaml`](../../pocs/2025/2025_gcloud-dataproc-public-access-dataproc-cluster-publicly-accessible.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dataproc/gcloud-dataproc-public-access.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-public-policies/ensure-gcp-dataproc-cluster-is-not-anonymously-or-publicly-accessible
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/gcp/dataproc_clusters_is_public/
- https://cve.imfht.com/poc_detail/ef0ef142b8828046fc8d1aac4d9b30b5427e51f8
- https://orca.security/resources/blog/unauthenticated-access-to-google-cloud-dataproc/
- https://blog.qualys.com/vulnerabilities-threat-research/2024/05/22/totalcloud-insights-uncovering-the-hidden-dangers-in-google-cloud-dataproc
- https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/clusters/create
- https://cloud.google.com/blog/products/data-analytics/announcing-dataproc-multi-tenant-clusters
- https://stackoverflow.com/questions/79038651/creating-dataproc-cluster-with-public-ip-address-using-dataproccreateclusteroper
