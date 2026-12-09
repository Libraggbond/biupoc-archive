---
title: 'gcloud-org-default-network: Default Network Creation Not Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-org-default-network
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-default-network.yaml
biupoc_url: https://poc.biu.life/ti/zwz2eUpTRJT41Q9R9kPk9DDMNkEmpdl3N4fldeLSD6_HHckaKvbppOO8jHQ0XfyWinBG3OGy10lTFuQA8b7KHMa7rpSseFHgspEvUxctaPw
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/disable-default-network-creation.html
- https://www.binadox.com/blog/binadox-article-disable-default-network-creation/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-27
- https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints
- https://cloud.google.com/blog/products/identity-security/introducing-stronger-default-org-policies-for-our-customers
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/iam/no-default-network/
- https://support.icompaas.com/support/solutions/articles/62000233005-3-1-ensure-that-the-default-network-does-not-exist-in-a-project-automated-
---

# gcloud-org-default-network: Default Network Creation Not Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zwz2eUpTRJT41Q9R9kPk9DDMNkEmpdl3N4fldeLSD6_HHckaKvbppOO8jHQ0XfyWinBG3OGy10lTFuQA8b7KHMa7rpSseFHgspEvUxctaPw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-org-default-network
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "Skip Default Network Creation" constraint policy is enforced for your Google Cloud Platform (GCP) organizations in order to follow security best practices and meet networking requirements. Once enabled, this constraint skips the creation of the default Virtual Private Cloud (VPC) network and related resources during Google Cloud project creation.

## PoC

```yaml
id: gcloud-org-default-network

info:
  name: Default Network Creation Not Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that "Skip Default Network Creation" constraint policy is enforced for your Google Cloud Platform (GCP) organizations in order to follow security best practices and meet networking requirements. Once enabled, this constraint skips the creation of the default Virtual Private Cloud (VPC) network and related resources during Google Cloud project creation.
  impact: |
    By default, a default network and supporting resources are automatically created when you launch a new Google Cloud project. The default VPC comes with predefined, over-permissive firewall rules that are not included in audit logging, potentially creating security risks.
  remediation: |
    Enable the "Skip Default Network Creation" policy at the organization level using the 'gcloud alpha resource-manager org-policies enable-enforce' command with the compute.skipDefaultNetworkCreation constraint.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/disable-default-network-creation.html
    - https://cloud.google.com/vpc/docs/vpc-network-overview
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
      gcloud alpha resource-manager org-policies describe compute.skipDefaultNetworkCreation --organization=$orgId --effective --format="json(booleanPolicy)"

    matchers:
      - type: word
        words:
          - "{}"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not disabled automatic default network creation, allowing potential insecure network configurations"'
# digest: 4a0a00473045022050bfd0e14b5b45f261701f4c845561b97ed1b42dc2497ae5851a551946515d0d022100adea38d026251a8b5e9d667a48470ad3a7c566d078e3f349a45cd98b25122081:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-default-network-default-network-creation-not-disabled.yaml`](../../pocs/2025/2025_gcloud-org-default-network-default-network-creation-not-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-default-network.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/disable-default-network-creation.html
- https://www.binadox.com/blog/binadox-article-disable-default-network-creation/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-27
- https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints
- https://cloud.google.com/blog/products/identity-security/introducing-stronger-default-org-policies-for-our-customers
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/iam/no-default-network/
- https://support.icompaas.com/support/solutions/articles/62000233005-3-1-ensure-that-the-default-network-does-not-exist-in-a-project-automated-
