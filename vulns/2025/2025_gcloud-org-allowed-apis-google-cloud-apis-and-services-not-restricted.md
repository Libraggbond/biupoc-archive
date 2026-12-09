---
title: 'gcloud-org-allowed-apis: Google Cloud APIs and Services Not Restricted'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Google Cloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-allowed-apis.yaml
biupoc_url: https://poc.biu.life/ti/3nvbmVpurB6nqCYOqvnR8YTTNF7Y-RaBJrW7mJrlHnSz07few1YRZwzzewm4a-f9anJpKnyI5Hj6pbhL3g93X_FkvFZv3tOdAAwSFv_eZpn10AnFivyBrfNZIRU
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/allowed-apis-and-services.html
- https://docs.cloud.google.com/organization-policy/restrict-services
- https://hub.guardrails.turbot.com/mods/gcp/policies/gcp-orgpolicy/serviceuserServices
- https://www.binadox.com/blog/binadox-article-allowed-apis-and-services/
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/13018474480
- https://cve.imfht.com/poc_detail/9398278af4f34f226bcc1881dc999f345ab2daea
- https://docs.cloud.google.com/resource-manager/docs/organization-restrictions/supported-services
---

# gcloud-org-allowed-apis: Google Cloud APIs and Services Not Restricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3nvbmVpurB6nqCYOqvnR8YTTNF7Y-RaBJrW7mJrlHnSz07few1YRZwzzewm4a-f9anJpKnyI5Hj6pbhL3g93X_FkvFZv3tOdAAwSFv_eZpn10AnFivyBrfNZIRU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Google Cloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all the Google Cloud APIs and services restricted within your organization are defined using the "Restrict allowed Google Cloud APIs and services" organization policy. This constraint policy helps you achieve regulatory compliance by defining the set of cloud services and APIs that cannot be used within your GCP organization.

## PoC

```yaml
id: gcloud-org-allowed-apis

info:
  name: Google Cloud APIs and Services Not Restricted
  author: princechaddha
  severity: medium
  description: |
    Ensure that all the Google Cloud APIs and services restricted within your organization are defined using the "Restrict allowed Google Cloud APIs and services" organization policy. This constraint policy helps you achieve regulatory compliance by defining the set of cloud services and APIs that cannot be used within your GCP organization.
  impact: |
    By default, all Google Cloud APIs and services are allowed. Without restrictions, users can enable any API or service, potentially leading to increased attack surface and compliance violations.
  remediation: |
    Configure the "Restrict allowed Google Cloud APIs and services" policy at the organization level to explicitly deny specific APIs. Note that only certain APIs can be restricted: compute.googleapis.com, deploymentmanager.googleapis.com, dns.googleapis.com, doubleclicksearch.googleapis.com, replicapool.googleapis.com, replicapoolupdater.googleapis.com, and resourceviews.googleapis.com.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/allowed-apis-and-services.html
    - https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,api,services,gcp-cloud-config

flow: |
  code(1)
  for(let orgId of iterate(template.orgIds)){
    set("orgId", orgId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud organizations list --format="json(name)"

    extractors:
      - type: json
        name: orgIds
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud alpha resource-manager org-policies describe serviceuser.services --organization=$orgId --effective --format="json(listPolicy.allValues)"

    matchers:
      - type: word
        words:
          - "ALLOW"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not restricted Google Cloud APIs and services, allowing all services to be enabled"'
# digest: 4a0a0047304502204301cc345b5570e9c06b6798a008a0383886448490b1641da4816ed0204138a1022100c27cf86fd2bf84612bacace341b9fd0c5e9c49dd06818cfe4e2bc817ab50d4c0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-allowed-apis-google-cloud-apis-and-services-not-restricted.yaml`](../../pocs/2025/2025_gcloud-org-allowed-apis-google-cloud-apis-and-services-not-restricted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-allowed-apis.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/allowed-apis-and-services.html
- https://docs.cloud.google.com/organization-policy/restrict-services
- https://hub.guardrails.turbot.com/mods/gcp/policies/gcp-orgpolicy/serviceuserServices
- https://www.binadox.com/blog/binadox-article-allowed-apis-and-services/
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/13018474480
- https://cve.imfht.com/poc_detail/9398278af4f34f226bcc1881dc999f345ab2daea
- https://docs.cloud.google.com/resource-manager/docs/organization-restrictions/supported-services
