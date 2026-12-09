---
title: 'azure-vm-byok-disk-volumes-not-enabled: Azure VM Disk Volumes BYOK Encryption Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure VM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-byok-disk-volumes-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/J6kbF8y39jCxYwXZIEn-6fdkTCJ0GVRSirSA5vG9nwSFpXZOczLJ1GCB9vP2RM4nwi3yiv90VliY6iQSGuN3WjzA4MXC7lBKE_MfXmm_q62YB9XUO9s9MhK8Os94chriUTZ-WBc
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-byok-disk-volumes-not-enabled.yaml
- https://cloud-kb.sentinelone.com/disk-volumes-byok-encryption-disabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-encryption-for-non-boot-disk-volumes.html
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-overview
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-troubleshooting
- https://www.binadox.com/blog/binadox-article-disk-encrypted-with-byok/
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-vm-byok-disk-volumes-not-enabled: Azure VM Disk Volumes BYOK Encryption Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J6kbF8y39jCxYwXZIEn-6fdkTCJ0GVRSirSA5vG9nwSFpXZOczLJ1GCB9vP2RM4nwi3yiv90VliY6iQSGuN3WjzA4MXC7lBKE_MfXmm_q62YB9XUO9s9MhK8Os94chriUTZ-WBc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure VM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure virtual machine disk volumes are using customer-managed keys (also known as Bring Your Own Keys - BYOKs) instead of service-managed keys (default keys used by Microsoft Azure for disk encryption), in order to have a more granular control over your VM data encryption/decryption process.

## PoC

```yaml
id: azure-vm-byok-disk-volumes-not-enabled
info:
  name: Azure VM Disk Volumes BYOK Encryption Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that your Azure virtual machine disk volumes are using customer-managed keys (also known as Bring Your Own Keys - BYOKs) instead of service-managed keys (default keys used by Microsoft Azure for disk encryption), in order to have a more granular control over your VM data encryption/decryption process.
  impact: |
    Using service-managed keys for disk encryption could limit your control over encryption keys and the security of your data.
  remediation: |
    Configure your VM disk volumes to use customer-managed keys (BYOK) to ensure better security and control over your data encryption and decryption processes.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machines/disks-enable-customer-managed-keys
  tags: cloud,devops,azure,microsoft,virtual-machine,azure-cloud-config

flow: |
  code(1);
  for (let VmData of iterate(template.vmList)) {
    VmData = JSON.parse(VmData);
    set("ids", VmData.id);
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
      az vm encryption show --ids "$ids" --query 'disks[*].encryptionSettings[*].keyEncryptionKey.keyUrl'

    matchers:
      - type: word
        part: stderr
        words:
          - "Azure Disk Encryption is not enabled"

    extractors:
      - type: dsl
        dsl:
          - 'ids + " is not using BYOK for disk encryption"'
# digest: 4a0a0047304502201e3e3f2ef89cc5446cdb6216b43dce53420b938647afb4782b4810e1ce84ad81022100de1b06e236b835b4567e41a29255f78b68c1ab99db53810c5d7471fd79e56247:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-byok-disk-volumes-not-enabled-azure-vm-disk-volumes-byok-encryption-not-enabled.yaml`](../../pocs/2025/2025_azure-vm-byok-disk-volumes-not-enabled-azure-vm-disk-volumes-byok-encryption-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-byok-disk-volumes-not-enabled.yaml
- https://cloud-kb.sentinelone.com/disk-volumes-byok-encryption-disabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-encryption-for-non-boot-disk-volumes.html
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-overview
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-troubleshooting
- https://www.binadox.com/blog/binadox-article-disk-encrypted-with-byok/
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
