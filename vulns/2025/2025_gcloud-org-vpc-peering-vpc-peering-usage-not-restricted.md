---
title: 'gcloud-org-vpc-peering: VPC Peering Usage Not Restricted'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-org-vpc-peering
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-vpc-peering.yaml
biupoc_url: https://poc.biu.life/ti/QONfRVj02ACvExfIUeCDrBx9gCqJk1We5uiZkW68klxPaJMsXTNZAf4cKv-w0fXXXEbdWND7GuvR9v3FwfhARXTf3HDFNwI4YaL6
references:
- https://www.binadox.com/blog/binadox-article-restrict-vpc-peering-usage/
- https://autonomousthingz-life.medium.com/google-cloud-organisation-policies-get-the-restrict-vpc-peering-usage-organisation-policy-d87dce84a5e7
- https://docs.cloud.google.com/vpc/docs/vpc-peering
- https://cloud.google.com/resource-manager/docs/organization-policy/overview
- https://oneuptime.com/blog/post/2026-02-17-how-to-choose-between-shared-vpc-and-vpc-peering-for-multi-project-networking-on-gcp/view
---

# gcloud-org-vpc-peering: VPC Peering Usage Not Restricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QONfRVj02ACvExfIUeCDrBx9gCqJk1We5uiZkW68klxPaJMsXTNZAf4cKv-w0fXXXEbdWND7GuvR9v3FwfhARXTf3HDFNwI4YaL6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-org-vpc-peering
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the VPC networks that are allowed to be peered with the networks created for your project, folder, or organization, are defined using the "Restrict VPC Peering Usage" constraint policy. This constraint helps you achieve regulatory compliance by explicitly defining the resource name of each Virtual Private Cloud (VPC) network allowed for VPC peering.

## PoC

```yaml
id: gcloud-org-vpc-peering

info:
  name: VPC Peering Usage Not Restricted
  author: princechaddha
  severity: medium
  description: |
    Ensure that the VPC networks that are allowed to be peered with the networks created for your project, folder, or organization, are defined using the "Restrict VPC Peering Usage" constraint policy. This constraint helps you achieve regulatory compliance by explicitly defining the resource name of each Virtual Private Cloud (VPC) network allowed for VPC peering.
  impact: |
    By default, anyone with the right permissions can peer your VPC network with any other network within your organization. Without restrictions, this can pose a major security risk when peering development and production networks or if someone peers your VPC with a malicious entity.
  remediation: |
    Configure the "Restrict VPC Peering Usage" policy at the organization level to explicitly specify which VPC networks can be peered. Use the format projects/<project-id>/global/networks/<vpc-network-name> or under: prefix for broader scopes.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/restrict-vpc-peering-usage.html
    - https://cloud.google.com/vpc/docs/vpc-peering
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
      gcloud alpha resource-manager org-policies describe compute.restrictVpcPeering --organization=$orgId --effective --format="json(listPolicy.allValues)"

    matchers:
      - type: word
        words:
          - "ALLOW"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not restricted VPC peering usage, allowing networks to be peered with any other network"'
# digest: 490a00463044022020cddf58ff543559487290d3a0cf329ef711b1f34b55880cf3c1cbd401d76e1e0220308e6a2b480f13ae9a93e64ccd575ec3439944dc7de24616be033751a2bbb7ab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-vpc-peering-vpc-peering-usage-not-restricted.yaml`](../../pocs/2025/2025_gcloud-org-vpc-peering-vpc-peering-usage-not-restricted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-vpc-peering.yaml
- https://www.binadox.com/blog/binadox-article-restrict-vpc-peering-usage/
- https://autonomousthingz-life.medium.com/google-cloud-organisation-policies-get-the-restrict-vpc-peering-usage-organisation-policy-d87dce84a5e7
- https://docs.cloud.google.com/vpc/docs/vpc-peering
- https://cloud.google.com/resource-manager/docs/organization-policy/overview
- https://oneuptime.com/blog/post/2026-02-17-how-to-choose-between-shared-vpc-and-vpc-peering-for-multi-project-networking-on-gcp/view
