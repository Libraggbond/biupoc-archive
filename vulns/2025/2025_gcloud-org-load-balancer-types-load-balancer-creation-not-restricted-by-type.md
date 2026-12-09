---
title: 'gcloud-org-load-balancer-types: Load Balancer Creation Not Restricted by Type'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud org
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-load-balancer-types.yaml
biupoc_url: https://poc.biu.life/ti/DCAZfjUT0H5p8E-H4ez3Jnl2Pk09e4oWwrWpa11cF264YtAtS6ZO5hYkAzuqWXSTND7PPQUioicCJliYdVKr9vYdCBxtd1tKqsAJkz3AAjhpVEBNcuc9Axe-lp7H
references:
- https://docs.cloud.google.com/load-balancing/docs/org-policy-constraints
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/restrict-load-balancer-creation-based-on-type.html
- https://www.binadox.com/blog/binadox-article-restrict-load-balancer-creation-based-on-type/
- https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints
- https://cloud.google.com/blog/topics/developers-practitioners/limiting-public-ips-google-cloud
- https://eitca.org/cloud-computing/eitc-cl-gcp-google-cloud-platform/gcp-networking/limiting-public-ips/examination-review-limiting-public-ips/how-can-the-constraints-compute-restrict-load-balancer-creation-for-types-organization-policy-constraint-be-used-to-prevent-the-creation-of-external-load-balancer-types-in-google-cloud/
---

# gcloud-org-load-balancer-types: Load Balancer Creation Not Restricted by Type

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DCAZfjUT0H5p8E-H4ez3Jnl2Pk09e4oWwrWpa11cF264YtAtS6ZO5hYkAzuqWXSTND7PPQUioicCJliYdVKr9vYdCBxtd1tKqsAJkz3AAjhpVEBNcuc9Axe-lp7H) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud org
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that only compliant load balancer types can be used to create Google Cloud load balancers for the GCP projects and folders within your organization. The list of allowed load balancer types can only include values from the following list: INTERNAL_TCP_UDP, INTERNAL_HTTP_HTTPS, EXTERNAL_NETWORK_TCP_UDP, EXTERNAL_TCP_PROXY, EXTERNAL_SSL_PROXY, EXTERNAL_HTTP_HTTPS.

## PoC

```yaml
id: gcloud-org-load-balancer-types

info:
  name: Load Balancer Creation Not Restricted by Type
  author: princechaddha
  severity: medium
  description: |
    Ensure that only compliant load balancer types can be used to create Google Cloud load balancers for the GCP projects and folders within your organization. The list of allowed load balancer types can only include values from the following list: INTERNAL_TCP_UDP, INTERNAL_HTTP_HTTPS, EXTERNAL_NETWORK_TCP_UDP, EXTERNAL_TCP_PROXY, EXTERNAL_SSL_PROXY, EXTERNAL_HTTP_HTTPS.
  impact: |
    By default, creation of all types of Google Cloud load balancers is allowed. Without restrictions, users can create any type of load balancer, potentially violating internal compliance requirements.
  remediation: |
    Configure the "Restrict Load Balancer Creation Based on Load Balancer Types" policy at the organization level to explicitly specify which load balancer types are allowed. Use the 'in:' prefix followed by INTERNAL or EXTERNAL to include all internal or external types.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/restrict-load-balancer-creation-based-on-type.html
    - https://cloud.google.com/load-balancing/docs/load-balancer-types
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,load-balancer,networking,gcp-cloud-config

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
      gcloud alpha resource-manager org-policies describe compute.restrictLoadBalancerCreationForTypes --organization=$orgId --effective --format="json(listPolicy.allValues)"

    matchers:
      - type: word
        words:
          - "ALLOW"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not restricted load balancer creation by type, allowing all load balancer types to be created"'
# digest: 4a0a00473045022100c744a781d9477502bcd8d351b530d5b85f5731193189946b08cd93966f819e2102200653db9f3af7d5dc2ae3a2a114c63524e54626e45609aa6902100289cb327c04:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-load-balancer-types-load-balancer-creation-not-restricted-by-type.yaml`](../../pocs/2025/2025_gcloud-org-load-balancer-types-load-balancer-creation-not-restricted-by-type.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-load-balancer-types.yaml
- https://docs.cloud.google.com/load-balancing/docs/org-policy-constraints
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/restrict-load-balancer-creation-based-on-type.html
- https://www.binadox.com/blog/binadox-article-restrict-load-balancer-creation-based-on-type/
- https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints
- https://cloud.google.com/blog/topics/developers-practitioners/limiting-public-ips-google-cloud
- https://eitca.org/cloud-computing/eitc-cl-gcp-google-cloud-platform/gcp-networking/limiting-public-ips/examination-review-limiting-public-ips/how-can-the-constraints-compute-restrict-load-balancer-creation-for-types-organization-policy-constraint-be-used-to-prevent-the-creation-of-external-load-balancer-types-in-google-cloud/
