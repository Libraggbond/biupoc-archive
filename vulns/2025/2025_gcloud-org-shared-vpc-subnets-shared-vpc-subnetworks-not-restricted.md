---
title: 'gcloud-org-shared-vpc-subnets: Shared VPC Subnetworks Not Restricted'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud org shared vpc subnets
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-shared-vpc-subnets.yaml
biupoc_url: https://poc.biu.life/ti/eHD4HUVrMwcRdLcOd7J12avsG97U-3kztH4u0GMEBbfjLjo5CX8_WOl8kOsHKd8O2NbDf_hv6JE7eP5hpA9Z6mULzMwPNpFIOsm5BwzPc1Dh3qpboQ
references:
- https://cve.imfht.com/poc_detail/293a2413bf0be7156831d717a0426dd52345149f
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/restrict-shared-vps-subnetworks.html
- https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints#constraints-compute-restrictsharedvpcsubnetworks
- https://docs.cloud.google.com/vpc/docs/shared-vpc
- https://www.binadox.com/blog/binadox-article-restrict-shared-vps-subnetworks/
- https://hub.guardrails.turbot.com/mods/gcp/controls/gcp-orgpolicy/computeRestrictSharedVpcSubnetworks
- https://oneuptime.com/blog/post/2026-02-17-how-to-fix-shared-vpc-service-project-unable-to-create-resources-in-host-network/view
---

# gcloud-org-shared-vpc-subnets: Shared VPC Subnetworks Not Restricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eHD4HUVrMwcRdLcOd7J12avsG97U-3kztH4u0GMEBbfjLjo5CX8_WOl8kOsHKd8O2NbDf_hv6JE7eP5hpA9Z6mULzMwPNpFIOsm5BwzPc1Dh3qpboQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud org shared vpc subnets
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the set of shared VPC subnetworks that eligible Google Cloud resources can use, are defined using the "Restrict Shared VPC Subnetworks" constraint policy. The allowed list of VPC subnetworks must be specified in the following form: projects/<project-id>/regions/<subnetwork-region>/subnetworks/<subnetwork-name>. You can also define the list of allowed subnetworks in a project, folder, or organization.

## PoC

```yaml
id: gcloud-org-shared-vpc-subnets

info:
  name: Shared VPC Subnetworks Not Restricted
  author: princechaddha
  severity: medium
  description: |
    Ensure that the set of shared VPC subnetworks that eligible Google Cloud resources can use, are defined using the "Restrict Shared VPC Subnetworks" constraint policy. The allowed list of VPC subnetworks must be specified in the following form: projects/<project-id>/regions/<subnetwork-region>/subnetworks/<subnetwork-name>. You can also define the list of allowed subnetworks in a project, folder, or organization.
  impact: |
    By default, eligible Google Cloud resources can use any shared Virtual Private Cloud (VPC) subnetwork. Without restrictions, resources could be deployed in unauthorized or non-compliant network segments.
  remediation: |
    Configure the "Restrict Shared VPC Subnetworks" policy at the organization level to explicitly specify which VPC subnetworks can be used. Use the format projects/<project-id>/regions/<region>/subnetworks/<name> or under: prefix for broader scopes.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/restrict-shared-vps-subnetworks.html
    - https://cloud.google.com/vpc/docs/shared-vpc
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,networking,vpc,gcp-cloud-config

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
      gcloud alpha resource-manager org-policies describe compute.restrictSharedVpcSubnetworks --organization=$orgId --effective --format="json(listPolicy.allValues)"

    matchers:
      - type: word
        words:
          - "ALLOW"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not restricted shared VPC subnetworks, allowing resources to use any shared subnet"'
# digest: 4a0a00473045022023b4870dec7d2476333d09d65ec95e357a86ea0f833411bc44ffa837b5e27d75022100aa069130744e3ca9cdb261db3b9b31d2e2ffb83314a22c81e2fe8e1f40f35e77:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-shared-vpc-subnets-shared-vpc-subnetworks-not-restricted.yaml`](../../pocs/2025/2025_gcloud-org-shared-vpc-subnets-shared-vpc-subnetworks-not-restricted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-shared-vpc-subnets.yaml
- https://cve.imfht.com/poc_detail/293a2413bf0be7156831d717a0426dd52345149f
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/restrict-shared-vps-subnetworks.html
- https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints#constraints-compute-restrictsharedvpcsubnetworks
- https://docs.cloud.google.com/vpc/docs/shared-vpc
- https://www.binadox.com/blog/binadox-article-restrict-shared-vps-subnetworks/
- https://hub.guardrails.turbot.com/mods/gcp/controls/gcp-orgpolicy/computeRestrictSharedVpcSubnetworks
- https://oneuptime.com/blog/post/2026-02-17-how-to-fix-shared-vpc-service-project-unable-to-create-resources-in-host-network/view
