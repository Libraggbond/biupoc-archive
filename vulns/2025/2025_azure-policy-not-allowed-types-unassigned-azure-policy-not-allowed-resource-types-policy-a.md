---
title: 'azure-policy-not-allowed-types-unassigned: Azure Policy - Not Allowed Resource Types Policy Assignment Not in Use'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Policy
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/subscriptions/azure-policy-not-allowed-types-unassigned.yaml
biupoc_url: https://poc.biu.life/ti/arf-7CMGURqgh0xcv-D2A25n8dfW9T8b-lG5cPLAQ_06P6a3edlTyBU-AHnCSI860WxsLKqIyoRKDMdTO5s6oqiV230VBWTUzoahSQt4xQfav7E55ZTDP-whod97Q3ZGFNEevH4il1J8ced1bA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/subscriptions/azure-policy-not-allowed-types-unassigned.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/governance/policy/tutorials/disallowed-resources
- https://www.azadvertizer.net/azpolicyadvertizer/6c112d4e-5bc7-47ae-a041-ea2d9dccd749.html
---

# azure-policy-not-allowed-types-unassigned: Azure Policy - Not Allowed Resource Types Policy Assignment Not in Use

> 数据来源：[BiuPoC](https://poc.biu.life/ti/arf-7CMGURqgh0xcv-D2A25n8dfW9T8b-lG5cPLAQ_06P6a3edlTyBU-AHnCSI860WxsLKqIyoRKDMdTO5s6oqiV230VBWTUzoahSQt4xQfav7E55ZTDP-whod97Q3ZGFNEevH4il1J8ced1bA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Policy
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that a "Not Allowed Resource Types" policy is assigned to your Azure subscriptions in order to deny deploying restricted resources within your Azure cloud account for security and compliance purposes. Microsoft Azure Policy service allows you to enforce organizational standards and assess cloud compliance at-scale. The "Not Allowed Resource Types" policy assignment must use the built-in policy definition which enables you to specify the cloud resource types that your organization cannot deploy.

## PoC

```yaml
id: azure-policy-not-allowed-types-unassigned
info:
  name: Azure Policy - Not Allowed Resource Types Policy Assignment Not in Use
  author: princechaddha
  severity: medium
  description: |
    Ensure that a "Not Allowed Resource Types" policy is assigned to your Azure subscriptions in order to deny deploying restricted resources within your Azure cloud account for security and compliance purposes. Microsoft Azure Policy service allows you to enforce organizational standards and assess cloud compliance at-scale. The "Not Allowed Resource Types" policy assignment must use the built-in policy definition which enables you to specify the cloud resource types that your organization cannot deploy.
  impact: |
    Failure to assign the "Not Allowed Resource Types" policy can result in unauthorized resource deployment, potentially violating compliance and security policies.
  remediation: |
    Assign the "Not Allowed Resource Types" policy to your Azure subscriptions to ensure compliance with corporate standards and prevent unauthorized resource deployment.
  reference:
    - https://docs.microsoft.com/en-us/azure/governance/policy/concepts/definition-structure
  tags: cloud,devops,azure,microsoft,azure-policy,azure-cloud-config

flow: |
  code(1);
  for (let AssignmentData of iterate(template.policyAssignmentList)) {
    AssignmentData = JSON.parse(AssignmentData);
    set("name", AssignmentData.name);
    set("policyDefinitionId", AssignmentData.policyDefinitionId);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az policy assignment list --output json --query '[*].{"name":displayName,"policyDefinitionId":policyDefinitionId}'

    extractors:
      - type: json
        name: policyAssignmentList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az policy definition show --name "$name" --query 'displayName' --output json

    matchers-condition: and
    matchers:
      - type: word
        part: stderr
        words:
          - 'Audit virtual machines without disaster recovery configured'

    extractors:
      - type: dsl
        dsl:
          - '"Policy " + name + " not enforcing allowed resource types"'
# digest: 4a0a0047304502203b548ddd498f74f432291fc22dd75a8f8067e721cf7245cfb1c81d48a25f5da5022100c14cf3c3d86160d84e3f27be562fd8852c0a08da6779361682cd2dda1f4cfed0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-policy-not-allowed-types-unassigned-azure-policy-not-allowed-resource-types-policy-a.yaml`](../../pocs/2025/2025_azure-policy-not-allowed-types-unassigned-azure-policy-not-allowed-resource-types-policy-a.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/subscriptions/azure-policy-not-allowed-types-unassigned.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/governance/policy/tutorials/disallowed-resources
- https://www.azadvertizer.net/azpolicyadvertizer/6c112d4e-5bc7-47ae-a041-ea2d9dccd749.html
