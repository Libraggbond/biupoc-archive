---
title: 'azure-vm-accelerated-networking-not-enabled: Azure VM Accelerated Networking Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure VM Accelerated Networking
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-accelerated-networking-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/XYaoaUw4Y-B2mepc6cVqUteKIPe_j9gB_uF6JvL6TJ30z93vztAduNDPYeamUCpn74_XbxCMCMfUfYUO-1ZOrvsHVNExBPnydlywLS7aN27eW1uBMEv37RLYoA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/azure/azure-vm-accelerated-networking-not-enabled.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-network/manage-accelerated-networking
- https://learn.microsoft.com/en-us/azure/virtual-network/accelerated-networking-overview
- https://thesleepyadmins.com/2022/03/05/enable-accelerated-networking-on-existing-azure-vms/
- https://stackoverflow.com/questions/51648654/how-to-disable-accelerated-networking-on-azure-vm
- https://github.com/Azure/bicep/discussions/10748
- https://www.controlup.com/script-library-posts/az-show-enable-or-disable-accelerated-networking/
---

# azure-vm-accelerated-networking-not-enabled: Azure VM Accelerated Networking Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XYaoaUw4Y-B2mepc6cVqUteKIPe_j9gB_uF6JvL6TJ30z93vztAduNDPYeamUCpn74_XbxCMCMfUfYUO-1ZOrvsHVNExBPnydlywLS7aN27eW1uBMEv37RLYoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure VM Accelerated Networking
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Accelerated Networking feature is enabled for your Azure virtual machines (VMs) in order to provide low latency and high throughput for the network interfaces (NICs) attached to the VMs. Accelerated networking enables single root input/output virtualization (SR-IOV) for virtual machines, vastly improving its networking performance. This high-performance pathway bypasses the host from the datapath, reducing latency, jitter, and CPU utilization, so it can be used with the most demanding network workloads that can be installed on the supported VM types.

## PoC

```yaml
id: azure-vm-accelerated-networking-not-enabled
info:
  name: Azure VM Accelerated Networking Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Accelerated Networking feature is enabled for your Azure virtual machines (VMs) in order to provide low latency and high throughput for the network interfaces (NICs) attached to the VMs. Accelerated networking enables single root input/output virtualization (SR-IOV) for virtual machines, vastly improving its networking performance. This high-performance pathway bypasses the host from the datapath, reducing latency, jitter, and CPU utilization, so it can be used with the most demanding network workloads that can be installed on the supported VM types.
  impact: |
    If Accelerated Networking is not enabled, the VM may experience higher latency and lower throughput, leading to suboptimal performance, especially in demanding network scenarios.
  remediation: |
    Enable Accelerated Networking on all Azure VMs that support this feature to ensure optimal networking performance.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-network/create-vm-accelerated-networking-cli
  tags: cloud,devops,azure,microsoft,vm,azure-cloud-config

flow: |
  code(1);
  for (let VM of iterate(template.vmList)) {
    set("id", VM);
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
      az network nic show --ids "$id" --query 'enableAcceleratedNetworking'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - 'enabled: "false"'
# digest: 4b0a004830460221009f2009ee1029a8822c35428af8474ecae7f07df1855d59e95843b1edadbebdbe022100fe098336089b4fdb49306ec04916248d668d5f59a6d1e62a214117f3bc0548c2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-accelerated-networking-not-enabled-azure-vm-accelerated-networking-not-enabled.yaml`](../../pocs/2025/2025_azure-vm-accelerated-networking-not-enabled-azure-vm-accelerated-networking-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-accelerated-networking-not-enabled.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/azure/azure-vm-accelerated-networking-not-enabled.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-network/manage-accelerated-networking
- https://learn.microsoft.com/en-us/azure/virtual-network/accelerated-networking-overview
- https://thesleepyadmins.com/2022/03/05/enable-accelerated-networking-on-existing-azure-vms/
- https://stackoverflow.com/questions/51648654/how-to-disable-accelerated-networking-on-azure-vm
- https://github.com/Azure/bicep/discussions/10748
- https://www.controlup.com/script-library-posts/az-show-enable-or-disable-accelerated-networking/
