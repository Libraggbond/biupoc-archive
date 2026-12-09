---
title: 'azure-app-tier-vm-disk-unencrypted: Azure App-Tier VM Disk Encryption Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-app-tier-vm-disk-unencrypted.yaml
biupoc_url: https://poc.biu.life/ti/pbx3JPH9UiDFrLCg8h6geb0jlvRgbSRUxV3oVVKLJ41fgT-RacIO8jW9YxgCg8sa9GCNxWdP1mQyZVmmMWCb1nRaIpj57dNYWwm82CaNYUwfJgwTsug70gYpPPDULw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-app-tier-vm-disk-unencrypted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-overview
- https://learn.microsoft.com/en-us/azure/virtual-machines/disks-enable-host-based-encryption-portal
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/web-tier-disk-volumes-encrypted.html
---

# azure-app-tier-vm-disk-unencrypted: Azure App-Tier VM Disk Encryption Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pbx3JPH9UiDFrLCg8h6geb0jlvRgbSRUxV3oVVKLJ41fgT-RacIO8jW9YxgCg8sa9GCNxWdP1mQyZVmmMWCb1nRaIpj57dNYWwm82CaNYUwfJgwTsug70gYpPPDULw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all the disk volumes attached to the Microsoft Azure virtual machines (VMs) provisioned within the application tier are encrypted to meet security and compliance requirements. The Azure cloud resources in the app tier should be tagged with `<app_tier_tag>:<app_tier_tag_value>`.

## PoC

```yaml
id: azure-app-tier-vm-disk-unencrypted
info:
  name: Azure App-Tier VM Disk Encryption Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that all the disk volumes attached to the Microsoft Azure virtual machines (VMs) provisioned within the application tier are encrypted to meet security and compliance requirements. The Azure cloud resources in the app tier should be tagged with `<app_tier_tag>:<app_tier_tag_value>`.
  impact: |
    Unencrypted disk volumes can expose sensitive data and potentially lead to data breaches and non-compliance with regulatory requirements.
  remediation: |
    Enable disk encryption on all Azure virtual machine disk volumes within the application tier by using Azure Disk Encryption.
  reference:
    - https://docs.microsoft.com/en-us/azure/security/fundamentals/encryption-atrest
  tags: cloud,devops,azure,microsoft,vm-disk,azure-cloud-config

flow: |
  code(1);
  for (let vmData of iterate(template.vmList)) {
    set("ids", vmData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az vm list --query '[?(tags==`{"app_tier_tag":"app_tier_tag_value"}`)].{"id":id}'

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
      az vm encryption show --ids "$ids" --query 'disks'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Disk is not encrypted'

    extractors:
      - type: dsl
        dsl:
          - 'ids + " disk volume is not encrypted"'
# digest: 4b0a00483046022100e5b8dab05ac49fb242f0c9262ec4e1db236f8674463b0821380a4909beddb6940221008398c2c0ccf2321002ed6233c10670032eadcd8c86693e954c7f328bb6fab19c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-app-tier-vm-disk-unencrypted-azure-app-tier-vm-disk-encryption-not-enabled.yaml`](../../pocs/2025/2025_azure-app-tier-vm-disk-unencrypted-azure-app-tier-vm-disk-encryption-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-app-tier-vm-disk-unencrypted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/disk-encryption-overview
- https://learn.microsoft.com/en-us/azure/virtual-machines/disks-enable-host-based-encryption-portal
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/web-tier-disk-volumes-encrypted.html
