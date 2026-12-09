---
title: 'azure-vmss-termination-notif-disabled: Azure VMSS Instance Termination Notifications Disabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure VMSS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-termination-notif-disabled.yaml
biupoc_url: https://poc.biu.life/ti/9SIqlKv07_qrWc3Y0UP7iOVkEBAQ3AxBHJ6T7RrHLFSmU1YIHT74WCU6WG-TZFiEXp-jFB_WdlIW7wYNgNbARYkvPM8DxS8m88dtJWzGtHiUKd2eYGAI3c0LhrRpOnYu
references:
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-terminate-notification
- https://www.binadox.com/blog/binadox-article-enable-instance-termination-notifications/
- https://github.com/projectdiscovery/nuclei-templates/blob/master/cloud/azure/virtualmachines/azure-vmss-termination-notif-disabled.yaml
- https://learn.microsoft.com/en-us/answers/questions/787316/issues-with-automatic-instance-repair-in-scale-set
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/Azure/azure-cli/issues/12692
- https://azure.microsoft.com/en-us/blog/azure-virtual-machine-scale-sets-now-provide-simpler-management-during-scalein/
- https://stackoverflow.com/questions/42432325/azure-vm-scale-set-auto-scale-scale-down-notifications
---

# azure-vmss-termination-notif-disabled: Azure VMSS Instance Termination Notifications Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9SIqlKv07_qrWc3Y0UP7iOVkEBAQ3AxBHJ6T7RrHLFSmU1YIHT74WCU6WG-TZFiEXp-jFB_WdlIW7wYNgNbARYkvPM8DxS8m88dtJWzGtHiUKd2eYGAI3c0LhrRpOnYu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure VMSS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure virtual machine scale sets are configured to receive instance termination notifications through the Azure Metadata service and have a predefined delay timeout configured for the "Terminate" operation (event). The termination notifications are delivered through Scheduled Events, an Azure Metadata feature which sends termination notifications, and can also be used to delay impactful operations such as reboots and redeployments. The delay associated with the "Terminate" event will depend on the delay limit specified in the VM scale set model configuration.

## PoC

```yaml
id: azure-vmss-termination-notif-disabled
info:
  name: Azure VMSS Instance Termination Notifications Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure virtual machine scale sets are configured to receive instance termination notifications through the Azure Metadata service and have a predefined delay timeout configured for the "Terminate" operation (event). The termination notifications are delivered through Scheduled Events, an Azure Metadata feature which sends termination notifications, and can also be used to delay impactful operations such as reboots and redeployments. The delay associated with the "Terminate" event will depend on the delay limit specified in the VM scale set model configuration.
  impact: |
    Failing to enable instance termination notifications can lead to insufficient preparation time for termination events, potentially disrupting operations and leading to data loss.
  remediation: |
    Configure the termination notification feature for all your Azure VM scale sets to receive proper alerts and set a reasonable delay for the termination events.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-terminate-notification
  tags: cloud,devops,azure,microsoft,vmss,azure-cloud-config

flow: |
  code(1);
  for (let ScaleSetData of iterate(template.scaleSetList)) {
    ScaleSetData = JSON.parse(ScaleSetData);
    set("name", ScaleSetData.name);
    set("resourceGroup", ScaleSetData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az vmss list --output json --query '[*].{"name":name,"resourceGroup":resourceGroup}'

    extractors:
      - type: json
        name: scaleSetList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az vmss show --name "$name" --resource-group "$resourceGroup" --query '{"TerminateNotificationProfileStatus": virtualMachineProfile.scheduledEventsProfile.terminateNotificationProfile.enable}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"TerminateNotificationProfileStatus": null'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have termination notifications enabled."'
# digest: 4b0a00483046022100927c281002aa7b9e2c00d00e63c8e074deddad50548b0ae15b7a46203529703f022100bc9c7a7b81bb4f84c5d3a802f02c72464998d77fd45e804c99cfa118a5733f23:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vmss-termination-notif-disabled-azure-vmss-instance-termination-notifications-disabl.yaml`](../../pocs/2025/2025_azure-vmss-termination-notif-disabled-azure-vmss-instance-termination-notifications-disabl.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-termination-notif-disabled.yaml
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-terminate-notification
- https://www.binadox.com/blog/binadox-article-enable-instance-termination-notifications/
- https://github.com/projectdiscovery/nuclei-templates/blob/master/cloud/azure/virtualmachines/azure-vmss-termination-notif-disabled.yaml
- https://learn.microsoft.com/en-us/answers/questions/787316/issues-with-automatic-instance-repair-in-scale-set
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/Azure/azure-cli/issues/12692
- https://azure.microsoft.com/en-us/blog/azure-virtual-machine-scale-sets-now-provide-simpler-management-during-scalein/
- https://stackoverflow.com/questions/42432325/azure-vm-scale-set-auto-scale-scale-down-notifications
