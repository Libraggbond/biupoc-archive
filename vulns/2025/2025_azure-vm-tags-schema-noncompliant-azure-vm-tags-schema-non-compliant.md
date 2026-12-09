---
title: 'azure-vm-tags-schema-noncompliant: Azure VM Tags Schema Non-compliant'
cve: ''
severity: 低危
type: ''
vendor: microsoft
product: azure vm tags schema noncompliant
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/tags/azure-vm-tags-schema-noncompliant.yaml
biupoc_url: https://poc.biu.life/ti/eJwcQXSKpCqn1g79terNg_ElkHJkzPwwUOvbZg74RKGTYp4IbAJySNo9QJzWNy2IME9OML-9XSNmgoWbi_Lhn8HdRVHQIEGRL9asI20ec50
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/tags/azure-vm-tags-schema-noncompliant.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-vm-tags-schema-noncompliant: Azure VM Tags Schema Non-compliant

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eJwcQXSKpCqn1g79terNg_ElkHJkzPwwUOvbZg74RKGTYp4IbAJySNo9QJzWNy2IME9OML-9XSNmgoWbi_Lhn8HdRVHQIEGRL9asI20ec50) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：azure vm tags schema noncompliant
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that user-defined tags are being used for labeling, collecting, and organizing cloud resources within your Microsoft Azure account. User-defined tags are name/value pairs that enable you to categorize resources and view consolidated billing by applying the same tag to multiple cloud resources. Trend Micro Cloud One™ – Conformity recommends the following tagging schema to help you identify and manage your Azure resources: Name, Role, Environment, and Owner.

## PoC

```yaml
id: azure-vm-tags-schema-noncompliant
info:
  name: Azure VM Tags Schema Non-compliant
  author: princechaddha
  severity: low
  description: |
    Ensure that user-defined tags are being used for labeling, collecting, and organizing cloud resources within your Microsoft Azure account. User-defined tags are name/value pairs that enable you to categorize resources and view consolidated billing by applying the same tag to multiple cloud resources. Trend Micro Cloud One™ – Conformity recommends the following tagging schema to help you identify and manage your Azure resources: Name, Role, Environment, and Owner.
  impact: |
    Not using the recommended tagging schema can lead to difficulties in managing and organizing cloud resources effectively, potentially leading to operational inefficiencies and increased costs.
  remediation: |
    Update the tagging schema of your Azure virtual machines to include the recommended tags: Name, Role, Environment, and Owner to ensure effective resource management and billing.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machines/tagging
  tags: cloud,devops,azure,microsoft,azure-vm,azure-cloud-config

flow: |
  code(1);
  for (let VMData of iterate(template.vmList)) {
    VMData = JSON.parse(VMData);
    set("resourceId", VMData.id);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az vm list --query '[*].{"id":id}'

    extractors:
      - type: json
        name: vmList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az tag list --resource-id "$resourceId" --output json --query 'properties.tags'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - ''

      - type: word
        words:
          - "Name"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'resourceId + " does not use the recommended tagging schema"'
# digest: 4b0a0048304602210094f218b17723a92855744f1f39f2a274210cd20d8a689b073196fc77d3095074022100f86132973c7efe501ae65424b2aa6828892bcaeef18072dd57efe1f448774adb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-tags-schema-noncompliant-azure-vm-tags-schema-non-compliant.yaml`](../../pocs/2025/2025_azure-vm-tags-schema-noncompliant-azure-vm-tags-schema-non-compliant.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/tags/azure-vm-tags-schema-noncompliant.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
