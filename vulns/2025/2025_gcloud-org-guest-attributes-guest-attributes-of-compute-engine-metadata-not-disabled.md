---
title: 'gcloud-org-guest-attributes: Guest Attributes of Compute Engine Metadata Not Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-org-guest-attributes
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-guest-attributes.yaml
biupoc_url: https://poc.biu.life/ti/x5wpwi6bO7aMW3lReoX-Wk0neCx6dBpwuZM7gifOzPUhZsP2EYwAfE6dbpjeyZoKbJLgvPDhuFoljSxE27HsL3gC5OWk0ojLMMcukXcAVcwXpAKuoCWIHu0s3ipcK-qlGg
references:
- https://docs.cloud.google.com/compute/docs/metadata/manage-guest-attributes
- https://www.binadox.com/blog/binadox-article-disable-using-guest-attributes/
- https://cloudanix.com/docs/gcp/audit/gcpiamcompliance/rules/disable_guest_attributes_compute_metadata
- https://docs.cloud.google.com/compute/docs/access/organization-policies
- https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints
- https://docs.cloud.google.com/compute/docs/access/managed-constraints
- https://github.com/hashicorp/terraform-provider-google/issues/11756
- https://cloud.google.com/compute/docs/storing-retrieving-metadata#guest_attributes
---

# gcloud-org-guest-attributes: Guest Attributes of Compute Engine Metadata Not Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x5wpwi6bO7aMW3lReoX-Wk0neCx6dBpwuZM7gifOzPUhZsP2EYwAfE6dbpjeyZoKbJLgvPDhuFoljSxE27HsL3gC5OWk0ojLMMcukXcAVcwXpAKuoCWIHu0s3ipcK-qlGg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-org-guest-attributes
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "Disable Guest Attributes of Compute Engine Metadata" organization policy is enforced in order to disable Compute Engine API access to the guest attributes configured for the virtual machines instances that belong to your project, folder, or organization. Guest attributes are a specific type of custom metadata that your cloud applications can write to while running on your virtual machine (VM) instance.

## PoC

```yaml
id: gcloud-org-guest-attributes

info:
  name: Guest Attributes of Compute Engine Metadata Not Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that "Disable Guest Attributes of Compute Engine Metadata" organization policy is enforced in order to disable Compute Engine API access to the guest attributes configured for the virtual machines instances that belong to your project, folder, or organization. Guest attributes are a specific type of custom metadata that your cloud applications can write to while running on your virtual machine (VM) instance.
  impact: |
    By default, any application or user on your VM instance can both read and write data to the guest attribute metadata values, which could lead to unauthorized access or data exposure.
  remediation: |
    Enable the "Disable Guest Attributes of Compute Engine Metadata" policy at the organization level using the 'gcloud alpha resource-manager org-policies enable-enforce' command with the compute.disableGuestAttributesAccess constraint.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/disable-using-guest-attributes.html
    - https://cloud.google.com/compute/docs/metadata/guest-attributes
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,compute,metadata,gcp-cloud-config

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
      gcloud alpha resource-manager org-policies describe compute.disableGuestAttributesAccess --organization=$orgId --effective --format="json(booleanPolicy)"

    matchers:
      - type: word
        words:
          - "{}"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not disabled guest attributes for Compute Engine metadata"'
# digest: 4a0a0047304502201e9afae3b95f5be5f12ab8eaa7e6c916380294ea0e5eea008764e314a36b0f93022100955a3ea3dd8d64ab7a0f9ecc7ecee6e73573558b143867869b4631dca2ae81b4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-guest-attributes-guest-attributes-of-compute-engine-metadata-not-disabled.yaml`](../../pocs/2025/2025_gcloud-org-guest-attributes-guest-attributes-of-compute-engine-metadata-not-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-guest-attributes.yaml
- https://docs.cloud.google.com/compute/docs/metadata/manage-guest-attributes
- https://www.binadox.com/blog/binadox-article-disable-using-guest-attributes/
- https://cloudanix.com/docs/gcp/audit/gcpiamcompliance/rules/disable_guest_attributes_compute_metadata
- https://docs.cloud.google.com/compute/docs/access/organization-policies
- https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints
- https://docs.cloud.google.com/compute/docs/access/managed-constraints
- https://github.com/hashicorp/terraform-provider-google/issues/11756
- https://cloud.google.com/compute/docs/storing-retrieving-metadata#guest_attributes
