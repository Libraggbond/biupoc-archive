---
title: 'azure-vm-accelerated-networking-disabled: Azure VM Accelerated Networking Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure VM Accelerated Networking Disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-accelerated-networking-disabled.yaml
biupoc_url: https://poc.biu.life/ti/v2gfhXMYEvnOrXmWwVKcIHV2K5RL7OOTJPS9qqx0UpFQRID68BkAGk-2Yces5EaQckI-7X2xYDzlNAvvre1taFhV47LBcye7ds9-XnWsNxx35V4r0Nzjl6w
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-accelerated-networking-disabled.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://learn.microsoft.com/en-us/azure/virtual-network/accelerated-networking-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/manage-accelerated-networking
- https://learn.microsoft.com/en-us/answers/questions/1161498/accelerated-networking-seems-disabled-when-creatin
- https://www.reddit.com/r/AZURE/comments/198cvfc/cant_enable_accelerated_networking_on_nics/
- https://stackoverflow.com/questions/51648654/how-to-disable-accelerated-networking-on-azure-vm
- https://thesleepyadmins.com/2022/03/05/enable-accelerated-networking-on-existing-azure-vms/
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-vm-accelerated-networking-disabled: Azure VM Accelerated Networking Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v2gfhXMYEvnOrXmWwVKcIHV2K5RL7OOTJPS9qqx0UpFQRID68BkAGk-2Yces5EaQckI-7X2xYDzlNAvvre1taFhV47LBcye7ds9-XnWsNxx35V4r0Nzjl6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure VM Accelerated Networking Disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Accelerated Networking feature is enabled for your Azure virtual machines (VMs) in order to provide low latency and high throughput for the network interfaces (NICs) attached to the VMs. Accelerated networking enables single root input/output virtualization (SR-IOV) for virtual machines, vastly improving its networking performance. This high-performance pathway bypasses the host from the datapath, reducing latency, jitter and CPU utilization, so it can be used with the most demanding network workloads that can be installed on the supported VM types.

## PoC

```yaml
id: azure-vm-accelerated-networking-disabled
info:
  name: Azure VM Accelerated Networking Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Accelerated Networking feature is enabled for your Azure virtual machines (VMs) in order to provide low latency and high throughput for the network interfaces (NICs) attached to the VMs. Accelerated networking enables single root input/output virtualization (SR-IOV) for virtual machines, vastly improving its networking performance. This high-performance pathway bypasses the host from the datapath, reducing latency, jitter and CPU utilization, so it can be used with the most demanding network workloads that can be installed on the supported VM types.
  impact: |
    Disabling Accelerated Networking may result in higher latency and lower throughput on network interfaces attached to VMs, leading to potential performance bottlenecks.
  remediation: |
    Enable Accelerated Networking on all compatible Azure VMs to ensure optimal network performance. This can be done through the Azure portal or using Azure CLI commands.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-network/virtual-network-accelerated-networking-cli
  tags: cloud,devops,azure,microsoft,virtual-machines,azure-cloud-config

flow: |
  code(1);
  for(let InstanceDetails of iterate(template.vmIDs)) {
    set("vmId", InstanceDetails);
    code(2);
    for(let NicId of iterate(template.nicIDs)) {
      set("nicId", NicId);
      code(3);
    }
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az vm list --query '[*].id'

    extractors:
      - type: json
        name: vmIDs
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az vm show --ids "$vmId" --query 'networkProfile.networkInterfaces[*].id'

    extractors:
      - type: json
        name: nicIDs
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az network nic show --ids "$nicId" --query 'enableAcceleratedNetworking'

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - 'vmId + " with NIC " + nicId + " has Accelerated Networking disabled"'
# digest: 490a0046304402202bf4ce3bafa78a9a8292ea0f78305330e2b76fe93683025fad1658189fc1324402203c14577f9d5de19fa913c7322f44e9ecdb16238c4e21100b079be01b9eda4a19:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-accelerated-networking-disabled-azure-vm-accelerated-networking-not-enabled.yaml`](../../pocs/2025/2025_azure-vm-accelerated-networking-disabled-azure-vm-accelerated-networking-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-accelerated-networking-disabled.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://learn.microsoft.com/en-us/azure/virtual-network/accelerated-networking-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/manage-accelerated-networking
- https://learn.microsoft.com/en-us/answers/questions/1161498/accelerated-networking-seems-disabled-when-creatin
- https://www.reddit.com/r/AZURE/comments/198cvfc/cant_enable_accelerated_networking_on_nics/
- https://stackoverflow.com/questions/51648654/how-to-disable-accelerated-networking-on-azure-vm
- https://thesleepyadmins.com/2022/03/05/enable-accelerated-networking-on-existing-azure-vms/
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
