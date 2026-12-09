---
title: 'azure-disk-encryption-unattached-volumes: Azure Disk Encryption Not Enabled for Unattached Disk Volumes'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Disk Encryption
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-disk-encryption-unattached-volumes.yaml
biupoc_url: https://poc.biu.life/ti/4WkYrbMmGeQKiT-2R3B9fySEYG3948Wy-VrSnOwoZSa6RyLuwvRfouer9NlbZsWiJziXMkOOLcez36ard603Jlu6Eq3cfdng-Qy0UKBZiYsjUqt9KKWHfQjIFPRxeyc1VFQ9sQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-disk-encryption-unattached-volumes.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-troubleshooting
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-encryption-for-non-boot-disk-volumes.html
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.1.0_L2.audit:f202399a3603e20bcdf181929b388fea
- https://support.icompaas.com/support/solutions/articles/62000234784-ensure-that-unattached-disks-are-encrypted-with-customer-managed-key-cmk-
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-windows
---

# azure-disk-encryption-unattached-volumes: Azure Disk Encryption Not Enabled for Unattached Disk Volumes

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4WkYrbMmGeQKiT-2R3B9fySEYG3948Wy-VrSnOwoZSa6RyLuwvRfouer9NlbZsWiJziXMkOOLcez36ard603Jlu6Eq3cfdng-Qy0UKBZiYsjUqt9KKWHfQjIFPRxeyc1VFQ9sQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Disk Encryption
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your detached Microsoft Azure virtual machine (VM) disk volumes are encrypted using Azure Disk Encryption in order to meet security and compliance requirements. ADE encrypts the OS and data disks of Azure virtual machines (VMs) inside your VMs using the CPU via the DM-Crypt feature for Linux or the BitLocker feature for Windows. ADE is integrated with Azure Key Vault to help you control and manage the disk encryption keys and secrets. The unattached disk volumes encryption and decryption is handled transparently and does not require any additional action from you, your Azure virtual machine, or your application.

## PoC

```yaml
id: azure-disk-encryption-unattached-volumes
info:
  name: Azure Disk Encryption Not Enabled for Unattached Disk Volumes
  author: princechaddha
  severity: medium
  description: |
    Ensure that your detached Microsoft Azure virtual machine (VM) disk volumes are encrypted using Azure Disk Encryption in order to meet security and compliance requirements. ADE encrypts the OS and data disks of Azure virtual machines (VMs) inside your VMs using the CPU via the DM-Crypt feature for Linux or the BitLocker feature for Windows. ADE is integrated with Azure Key Vault to help you control and manage the disk encryption keys and secrets. The unattached disk volumes encryption and decryption is handled transparently and does not require any additional action from you, your Azure virtual machine, or your application.
  impact: |
    Unencrypted detached disk volumes can expose sensitive data and violate compliance and security policies.
  remediation: |
    Encrypt all unattached disk volumes using Azure Disk Encryption integrated with Azure Key Vault to ensure data is protected even when disks are detached.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machines/disks-enable-host-based-encryption-cli
  tags: cloud,devops,azure,microsoft,disk-encryption,azure-cloud-config

flow: |
  code(1);
  for (let DiskData of iterate(template.diskList)) {
    set("ids", DiskData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az disk list --query '[?diskState == `Unattached`].{"id":id}'

    extractors:
      - type: json
        name: diskList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az disk show --ids "$ids" --query '{encryptionSettingsCollection: encryptionSettingsCollection}'

    matchers:
      - type: word
        words:
          - '"encryptionSettingsCollection": null'

    extractors:
      - type: dsl
        dsl:
          - 'ids + " disk volume is not encrypted"'
# digest: 4b0a00483046022100f1ced400222be5688bbc32e9fc904905f52322353235d31f32302d42dac39e0e022100ff9eb213a4e322623d7895a123b5f2b643327880712ef9057d7a5eea79a08f3a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-disk-encryption-unattached-volumes-azure-disk-encryption-not-enabled-for-unattached.yaml`](../../pocs/2025/2025_azure-disk-encryption-unattached-volumes-azure-disk-encryption-not-enabled-for-unattached.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-disk-encryption-unattached-volumes.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-troubleshooting
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-encryption-for-non-boot-disk-volumes.html
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.1.0_L2.audit:f202399a3603e20bcdf181929b388fea
- https://support.icompaas.com/support/solutions/articles/62000234784-ensure-that-unattached-disks-are-encrypted-with-customer-managed-key-cmk-
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-windows
