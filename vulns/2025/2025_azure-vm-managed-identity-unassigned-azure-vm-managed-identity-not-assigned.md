---
title: 'azure-vm-managed-identity-unassigned: Azure VM Managed Identity Not Assigned'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure VM Managed Identity
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-managed-identity-unassigned.yaml
biupoc_url: https://poc.biu.life/ti/Fx2QYB9tjyDq6ZAiPxWJgufObXoPVsiWY86lGgl95DzEi6ae1MDM7bfDS56PwbhxpAQDDfzwcIDGo5TUgkc2jQmFimdmvYfNLvVAq1knF2h6X79o
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-managed-identity-unassigned.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/known-issues
- https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/how-to-configure-managed-identities
- https://stackoverflow.com/questions/76073973/managed-identity-not-assigned-to-the-resource
- https://github.com/Azure/azure-policy/issues/1311
- https://learn.microsoft.com/en-us/azure/automation/troubleshoot/managed-identity
---

# azure-vm-managed-identity-unassigned: Azure VM Managed Identity Not Assigned

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fx2QYB9tjyDq6ZAiPxWJgufObXoPVsiWY86lGgl95DzEi6ae1MDM7bfDS56PwbhxpAQDDfzwcIDGo5TUgkc2jQmFimdmvYfNLvVAq1knF2h6X79o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure VM Managed Identity
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure virtual machines (VMs) have system-assigned managed identities enabled in order to allow secure virtual machine access to Azure resources such as key vaults and storage accounts.

## PoC

```yaml
id: azure-vm-managed-identity-unassigned
info:
  name: Azure VM Managed Identity Not Assigned
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure virtual machines (VMs) have system-assigned managed identities enabled in order to allow secure virtual machine access to Azure resources such as key vaults and storage accounts.
  impact: |
    VMs without system-assigned managed identities may have inadequate security configurations, increasing the risk of unauthorized access to Azure resources.
  remediation: |
    Enable system-assigned managed identities on all Azure VMs to ensure secure access to other Azure services.
  reference:
    - https://docs.microsoft.com/en-us/azure/active-directory/managed-identities-azure-resources/overview
  tags: cloud,devops,azure,microsoft,vm,azure-cloud-config

flow: |
  code(1);
  for (let VMData of iterate(template.vmList)) {
    VMData = JSON.parse(VMData);
    set("ids", VMData.id);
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
      az vm show --ids "$ids" --query '{"IdentityConfig": identity}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"IdentityConfig": null'

    extractors:
      - type: dsl
        dsl:
          - 'ids + " does not have a system-assigned managed identity enabled"'
# digest: 490a0046304402206cf13972d1b593fa49201ffeec556d2bbb0100d7a95324a8a7c2ea57a2197218022065dc0cd8afc9d336adedefa0108d79aa1e7df89e78cb6725273ddf1ab248701f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-managed-identity-unassigned-azure-vm-managed-identity-not-assigned.yaml`](../../pocs/2025/2025_azure-vm-managed-identity-unassigned-azure-vm-managed-identity-not-assigned.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-managed-identity-unassigned.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/known-issues
- https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/how-to-configure-managed-identities
- https://stackoverflow.com/questions/76073973/managed-identity-not-assigned-to-the-resource
- https://github.com/Azure/azure-policy/issues/1311
- https://learn.microsoft.com/en-us/azure/automation/troubleshoot/managed-identity
