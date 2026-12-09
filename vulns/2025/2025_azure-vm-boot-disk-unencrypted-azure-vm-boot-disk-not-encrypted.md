---
title: 'azure-vm-boot-disk-unencrypted: Azure VM Boot Disk Not Encrypted'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure VM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-boot-disk-unencrypted.yaml
biupoc_url: https://poc.biu.life/ti/lmWpszkiK8T6IrRc7PhrZV4-MMIkq_g9oQpoFrIeurClRczjZAvho19MhEmBNOyw9JztWwGG7p35jl_uhATTOda8r0a9Ca8wHnhgPA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-boot-disk-unencrypted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-troubleshooting
- https://learn.microsoft.com/en-us/azure/virtual-machines/disk-encryption
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-encryption-for-non-boot-disk-volumes.html
---

# azure-vm-boot-disk-unencrypted: Azure VM Boot Disk Not Encrypted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lmWpszkiK8T6IrRc7PhrZV4-MMIkq_g9oQpoFrIeurClRczjZAvho19MhEmBNOyw9JztWwGG7p35jl_uhATTOda8r0a9Ca8wHnhgPA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure VM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure virtual machine (VM) boot volumes are encrypted using Azure Disk Encryption in order to meet security and compliance requirements. ADE encrypts the OS and data disks of Azure virtual machines (VMs) using the CPU via the DM-Crypt feature for Linux or the BitLocker feature for Windows. ADE is integrated with Azure Key Vault to help you control and manage the disk encryption keys and secrets. The boot (OS) volumes encryption and decryption is handled transparently and does not require any additional action from you, your Azure virtual machine, or your cloud application.

## PoC

```yaml
id: azure-vm-boot-disk-unencrypted
info:
  name: Azure VM Boot Disk Not Encrypted
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure virtual machine (VM) boot volumes are encrypted using Azure Disk Encryption in order to meet security and compliance requirements. ADE encrypts the OS and data disks of Azure virtual machines (VMs) using the CPU via the DM-Crypt feature for Linux or the BitLocker feature for Windows. ADE is integrated with Azure Key Vault to help you control and manage the disk encryption keys and secrets. The boot (OS) volumes encryption and decryption is handled transparently and does not require any additional action from you, your Azure virtual machine, or your cloud application.
  impact: |
    Unencrypted VM boot volumes may expose sensitive data to unauthorized access, violating security and compliance mandates.
  remediation: |
    Enable Azure Disk Encryption for VM boot volumes using Azure Key Vault to manage encryption keys and ensure data security.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machines/linux/encrypt-disks
  tags: cloud,devops,azure,microsoft,vm-disk-encryption,azure-cloud-config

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
      az vm encryption show --ids "$ids" --query 'osDisk'

    matchers-condition: and
    matchers:
      - type: word
        part: stderr
        words:
          - 'Azure Disk Encryption is not enabled'

    extractors:
      - type: dsl
        dsl:
          - 'ids + " VM Boot Disk is not encrypted"'
# digest: 4a0a0047304502206cc48425dedcdf3c07d8d4be6c3c97d6c825b177497fe5b80940416e1a010233022100d3931cb6f80582dc0f49d17134d2f603c96492f656b747d2f2e1b4d29e2ead44:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-boot-disk-unencrypted-azure-vm-boot-disk-not-encrypted.yaml`](../../pocs/2025/2025_azure-vm-boot-disk-unencrypted-azure-vm-boot-disk-not-encrypted.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-boot-disk-unencrypted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-troubleshooting
- https://learn.microsoft.com/en-us/azure/virtual-machines/disk-encryption
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-encryption-for-non-boot-disk-volumes.html
