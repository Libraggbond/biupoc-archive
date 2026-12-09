---
title: 'azure-vm-entra-id-unenabled: Azure VM Microsoft Entra ID Authentication Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Microsoft Entra ID
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-entra-id-unenabled.yaml
biupoc_url: https://poc.biu.life/ti/7HowLpaaEj6Nn52RJrjK7STsfM09f22gQNobs50AXSLOEDYVAuygg9JIZ6K78Gz0xAsfIdrCS4Ebbjx-SAP3PFuZk9z2eJigukL6hdKyWG9d1pwoSPb4ISsedY2YAtzr
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-entra-id-unenabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/entra/identity/devices/howto-vm-sign-in-azure-ad-windows
- https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/windows/configure-azure-ad-authentication-for-sql-vm
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-microsoft-entra-id-authentication.html
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-desktop/troubleshoot-azure-ad-connections
- https://techcommunity.microsoft.com/blog/azureinfrastructureblog/entra-id-login-via-azure-bastion-fails-after-vm-recreation/4509337
- https://virtual-dba.com/blog/securely-accessing-azure-virtual-machines-with-entra-login/
- https://duo-infernale.ch/enhancing-security-for-azure-vms-with-entra-id-based-authentication/
---

# azure-vm-entra-id-unenabled: Azure VM Microsoft Entra ID Authentication Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7HowLpaaEj6Nn52RJrjK7STsfM09f22gQNobs50AXSLOEDYVAuygg9JIZ6K78Gz0xAsfIdrCS4Ebbjx-SAP3PFuZk9z2eJigukL6hdKyWG9d1pwoSPb4ISsedY2YAtzr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Microsoft Entra ID
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure virtual machines (VMs) are configured to use Microsoft Entra ID credentials for secure SSH/RDP access. Once enabled, you can use your corporate Microsoft Entra ID credentials to log in to your virtual machines, enforce Multi-Factor Authentication (MFA), or enable access via RBAC roles.

## PoC

```yaml
id: azure-vm-entra-id-unenabled
info:
  name: Azure VM Microsoft Entra ID Authentication Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure virtual machines (VMs) are configured to use Microsoft Entra ID credentials for secure SSH/RDP access. Once enabled, you can use your corporate Microsoft Entra ID credentials to log in to your virtual machines, enforce Multi-Factor Authentication (MFA), or enable access via RBAC roles.
  impact: |
    Not configuring VMs with Microsoft Entra ID authentication could expose them to unauthorized access and security breaches.
  remediation: |
    Ensure the Microsoft Entra ID authentication extensions, "AADLoginForWindows" or "AADLoginForLinux", are installed and enabled on your Azure VMs for secure access management.
  reference:
    - https://docs.microsoft.com/en-us/azure/active-directory/develop/
  tags: cloud,devops,azure,microsoft,entra-id,azure-cloud-config

flow: |
  code(1);
  for (let VmData of iterate(template.vmList)) {
    VmData = JSON.parse(VmData);
    set("name", VmData.name);
    set("resourceGroup", VmData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az vm list --output json --query '[*].{"name":name,"resourceGroup":resourceGroup}'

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
      az vm extension list --vm-name "$name" --resource-group "$resourceGroup" --query '[*].name'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'AADLoginForWindows'
          - 'AADLoginForLinux'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have Microsoft Entra ID authentication enabled"'
# digest: 4b0a00483046022100e9377e4b50b0268d777d0f9f30a71dc2467b19530d1bcd818979243b111104fc022100fb443e02de8089109c30278e5c1684866aee8d9307f4d91e694864069c38e9e0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-entra-id-unenabled-azure-vm-microsoft-entra-id-authentication-not-enabled.yaml`](../../pocs/2025/2025_azure-vm-entra-id-unenabled-azure-vm-microsoft-entra-id-authentication-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-entra-id-unenabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/entra/identity/devices/howto-vm-sign-in-azure-ad-windows
- https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/windows/configure-azure-ad-authentication-for-sql-vm
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-microsoft-entra-id-authentication.html
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-desktop/troubleshoot-azure-ad-connections
- https://techcommunity.microsoft.com/blog/azureinfrastructureblog/entra-id-login-via-azure-bastion-fails-after-vm-recreation/4509337
- https://virtual-dba.com/blog/securely-accessing-azure-virtual-machines-with-entra-login/
- https://duo-infernale.ch/enhancing-security-for-azure-vms-with-entra-id-based-authentication/
