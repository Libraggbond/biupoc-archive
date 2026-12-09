---
title: 'azure-vm-jit-access-not-enabled: Azure VM Just-In-Time Access Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure VM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-jit-access-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/CGz_O9sceSlKhSiqbxFk4NCTZpR8BHICuhePaEYD3MPxsMtYO6QLez9c7x9WDMx1mGklCOIVblS3gEjW3A5jRxfbUcM5CLG8isAto2xOLKyHvVJ8Resibw
references:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/enable-just-in-time-access
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-jit-access.html
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-just-in-time-vm-access-in-azure-security-center/view
- https://zure.com/blog/securing-azure-virtual-machines-using-azure-bastion-and-just-in-time-jit-access
- https://petri.com/azure-just-time-virtual-machine-access/
- https://www.thomasmaurer.ch/2018/07/azure-just-in-time-vm-access/
- https://cloudanix.com/docs/azure/audit/azurecomputeaudit/rules/just_in_time_access_virtual_machines
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/answers/questions/5576456/authorizationfailed-when-enabling-jit-for-vm-(azur
---

# azure-vm-jit-access-not-enabled: Azure VM Just-In-Time Access Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CGz_O9sceSlKhSiqbxFk4NCTZpR8BHICuhePaEYD3MPxsMtYO6QLez9c7x9WDMx1mGklCOIVblS3gEjW3A5jRxfbUcM5CLG8isAto2xOLKyHvVJ8Resibw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure VM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Just-in-Time (JIT) access is enabled for your Azure virtual machines (VMs) in order to allow you to lock down inbound traffic to your VMs and reduce exposure to attacks while providing easy SSH/RDP access when needed.

## PoC

```yaml
id: azure-vm-jit-access-not-enabled
info:
  name: Azure VM Just-In-Time Access Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that Just-in-Time (JIT) access is enabled for your Azure virtual machines (VMs) in order to allow you to lock down inbound traffic to your VMs and reduce exposure to attacks while providing easy SSH/RDP access when needed.
  impact: |
    Not having JIT access enabled on Azure VMs can lead to increased exposure to attacks due to unrestricted inbound traffic.
  remediation: |
    Enable Just-in-Time access for your Azure VMs to control inbound traffic and improve security.
  reference:
    - https://docs.microsoft.com/en-us/azure/security-center/security-center-just-in-time
  tags: cloud,devops,azure,microsoft,security-center,azure-cloud-config

flow: |
  code(1);
  for (let VMData of iterate(template.vmList)) {
    VMData = JSON.parse(VMData);
    set("vmId", VMData.id);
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
      az security jit-policy list --query '[*].virtualMachines[*].{"id":id} | []'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'vmId + " does not have Just-in-Time access enabled."'
# digest: 4a0a00473045022100b0c146bf23aa3c6ab2ddfe4bc128e4599120c98030e8487e9488212ee480b8a3022070afc8fa78e484dbf6fe75ff6d1a6d5c27b32d257f90c8cad3a24ce82e5765f4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-jit-access-not-enabled-azure-vm-just-in-time-access-not-enabled.yaml`](../../pocs/2025/2025_azure-vm-jit-access-not-enabled-azure-vm-just-in-time-access-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-jit-access-not-enabled.yaml
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/enable-just-in-time-access
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-jit-access.html
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-just-in-time-vm-access-in-azure-security-center/view
- https://zure.com/blog/securing-azure-virtual-machines-using-azure-bastion-and-just-in-time-jit-access
- https://petri.com/azure-just-time-virtual-machine-access/
- https://www.thomasmaurer.ch/2018/07/azure-just-in-time-vm-access/
- https://cloudanix.com/docs/azure/audit/azurecomputeaudit/rules/just_in_time_access_virtual_machines
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/answers/questions/5576456/authorizationfailed-when-enabling-jit-for-vm-(azur
