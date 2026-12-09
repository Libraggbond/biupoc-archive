---
title: 'azure-vm-poweroff-unalerted: Azure Virtual Machine Power Off Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Virtual Machine
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-vm-poweroff-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/YVX5X4OXx2usU4KTEPH9rE2C6SN-xCDNMof50I_xIH--6tB76Dz_7x83lXedskhn9bqRoQy_fJ9Yl_WmpZF_QEtgRKE906k_N7TyOgHSNfVyqSnC1J6R9OO_SE3xEwimQ9U
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-vm-poweroff-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.binadox.com/blog/binadox-article-power-off-virtual-machine/
- https://learn.microsoft.com/en-us/answers/questions/767498/how-do-i-create-an-alert-for-when-a-vm-is-stopped
- https://stackoverflow.com/questions/74200229/azure-alert-to-notify-when-a-vm-is-stopped
- https://community.spiceworks.com/t/azure-how-to-configure-alert-for-vm-down-or-offline/657396
---

# azure-vm-poweroff-unalerted: Azure Virtual Machine Power Off Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YVX5X4OXx2usU4KTEPH9rE2C6SN-xCDNMof50I_xIH--6tB76Dz_7x83lXedskhn9bqRoQy_fJ9Yl_WmpZF_QEtgRKE906k_N7TyOgHSNfVyqSnC1J6R9OO_SE3xEwimQ9U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Virtual Machine
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that a Microsoft Azure activity log alert is fired whenever a "Power Off Virtual Machine" event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition defined in the alert configuration is triggered. The alert condition that this conformity rule checks for is `Whenever the Administrative Activity Log "Power Off Virtual Machine (Microsoft.Compute/virtualMachines)" has "any" Event level, with "any" Status and Event initiated by "any"`

## PoC

```yaml
id: azure-vm-poweroff-unalerted
info:
  name: Azure Virtual Machine Power Off Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that a Microsoft Azure activity log alert is fired whenever a "Power Off Virtual Machine" event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition defined in the alert configuration is triggered. The alert condition that this conformity rule checks for is `Whenever the Administrative Activity Log "Power Off Virtual Machine (Microsoft.Compute/virtualMachines)" has "any" Event level, with "any" Status and Event initiated by "any"`
  impact: |
    Failure to monitor "Power Off Virtual Machine" events can result in missed critical alerts when virtual machines are powered off, potentially leading to operational disruptions and unauthorized actions going unnoticed.
  remediation: |
    Configure the activity log alert to trigger on the event "Microsoft.Compute/virtualMachines/powerOff/action". Ensure the alert condition includes any event level, status, and initiator to capture all related events.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,virtual-machines,azure-cloud-config

flow: |
  code(1);
  for (let AlertData of iterate(template.alertList)) {
    set("id", AlertData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az monitor activity-log alert list --output json --query '[?(enabled==`true`)].id'

    extractors:
      - type: json
        name: alertList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az monitor activity-log alert show --ids "$id" --query 'condition'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"field": "operationName"'

      - type: word
        words:
          - "Microsoft.Compute/virtualMachines/powerOff/action"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Power Off Virtual Machine events"'
# digest: 4a0a00473045022052617da754da5c5cd93d84e8617c9d28fa36aa99ea81916e4ce702d4e9eb514d02210089a4c0b84cf8607ba37b7da5bd498a1fd8cac7d50fc7c69767060cd85ad92b81:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-poweroff-unalerted-azure-virtual-machine-power-off-alert-not-configured.yaml`](../../pocs/2025/2025_azure-vm-poweroff-unalerted-azure-virtual-machine-power-off-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-vm-poweroff-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.binadox.com/blog/binadox-article-power-off-virtual-machine/
- https://learn.microsoft.com/en-us/answers/questions/767498/how-do-i-create-an-alert-for-when-a-vm-is-stopped
- https://stackoverflow.com/questions/74200229/azure-alert-to-notify-when-a-vm-is-stopped
- https://community.spiceworks.com/t/azure-how-to-configure-alert-for-vm-down-or-offline/657396
