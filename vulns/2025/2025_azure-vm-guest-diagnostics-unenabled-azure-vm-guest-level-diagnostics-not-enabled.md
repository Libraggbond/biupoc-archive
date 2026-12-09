---
title: 'azure-vm-guest-diagnostics-unenabled: Azure VM Guest-Level Diagnostics Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure-vm-guest-diagnostics
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-guest-diagnostics-unenabled.yaml
biupoc_url: https://poc.biu.life/ti/SMhGSLusn2kcWtlv1EhXB9QEMHxcLX71epHtPzu7XYS_t532U7u8mvqyIO211ieo0wAH0T7fZsWs0lLcPu0hSK358bRJPOYGClJzmw53oAfQAClLhncskSk
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-guest-diagnostics-unenabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/azure-monitor/agents/diagnostics-extension-windows-install
- https://learn.microsoft.com/en-us/azure/azure-monitor/vm/monitor-vm
- https://github.com/Azure/azure-cli/issues/8108
- https://pitstop.manageengine.com/portal/en/kb/articles/microsoft-azure-enable-diagnostics-extension-windows-linux-vm
- https://cloud-kb.sentinelone.com/guest-level-diagnostics-disabled
---

# azure-vm-guest-diagnostics-unenabled: Azure VM Guest-Level Diagnostics Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SMhGSLusn2kcWtlv1EhXB9QEMHxcLX71epHtPzu7XYS_t532U7u8mvqyIO211ieo0wAH0T7fZsWs0lLcPu0hSK358bRJPOYGClJzmw53oAfQAClLhncskSk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure-vm-guest-diagnostics
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Guest-Level Diagnostics feature is enabled for your Azure virtual machines (VMs) in order to gather diagnostic data useful to create notification alerts and get vital information about the state of your VM applications using advanced metrics.

## PoC

```yaml
id: azure-vm-guest-diagnostics-unenabled
info:
  name: Azure VM Guest-Level Diagnostics Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Guest-Level Diagnostics feature is enabled for your Azure virtual machines (VMs) in order to gather diagnostic data useful to create notification alerts and get vital information about the state of your VM applications using advanced metrics.
  impact: |
    Not having Guest-Level Diagnostics enabled may lead to insufficient data collection for troubleshooting and lack of visibility into application performance and operational health.
  remediation: |
    Enable Guest-Level Diagnostics on your Azure virtual machines to ensure comprehensive data collection and enhance monitoring capabilities.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machines/windows/diagnostics
  tags: cloud,devops,azure,microsoft,virtual-machines,azure-cloud-config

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
      az vm show --ids "$ids" --query '{"GuestLevelDiagnosticsConfig": resources[*].settings.ladCfg.diagnosticMonitorConfiguration}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"GuestLevelDiagnosticsConfig": null'

    extractors:
      - type: dsl
        dsl:
          - 'ids + " does not have Guest-Level Diagnostics enabled"'
# digest: 4b0a00483046022100ca69e08c39a946404a3a75bcde2d557da1c5fc985b6b0c2674e53ba5a31236e1022100d4022772779470dccad5c30a8179007b05d446114887b8d9388859d5164f4976:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-guest-diagnostics-unenabled-azure-vm-guest-level-diagnostics-not-enabled.yaml`](../../pocs/2025/2025_azure-vm-guest-diagnostics-unenabled-azure-vm-guest-level-diagnostics-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-guest-diagnostics-unenabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/azure-monitor/agents/diagnostics-extension-windows-install
- https://learn.microsoft.com/en-us/azure/azure-monitor/vm/monitor-vm
- https://github.com/Azure/azure-cli/issues/8108
- https://pitstop.manageengine.com/portal/en/kb/articles/microsoft-azure-enable-diagnostics-extension-windows-linux-vm
- https://cloud-kb.sentinelone.com/guest-level-diagnostics-disabled
