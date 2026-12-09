---
title: 'azure-vm-boot-diagnostics-not-enabled: Azure VM Boot Diagnostics Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure VM Boot Diagnostics Not Enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-boot-diagnostics-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/NRpjgrRmlPnFO_XfOUOKwwu6RF91_oijw8AIhkiw-9_4_yIoYXSn2lYthWevMvP6I84uDPAsxtusoZRgSoFcD1CUCusRkogcWs0Ry12PivvQuw
references:
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/boot-diagnostics
- https://learn.microsoft.com/en-us/azure/virtual-machines/boot-diagnostics
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-boot-diagnostics-on-an-azure-virtual-machine/view
- https://www.shankuehn.io/post/turning-on-boot-diagnostics-for-every-vm-in-your-azure-tenant
- https://yungchou.wordpress.com/2020/05/28/disabling-enabling-azure-vm-bootdiagnostic-using-powershell/
- https://cloudanix.com/docs/azure/audit/azurecomputeaudit/rules/enable_virtual_machine_boot_diagnostics
- https://woivre.com/blog/2026/01/azure-vm-update-your-boot-diagnostics
- https://learn.microsoft.com/en-us/cli/azure/vm/boot-diagnostics?view=azure-cli-latest
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-vm-boot-diagnostics-not-enabled: Azure VM Boot Diagnostics Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NRpjgrRmlPnFO_XfOUOKwwu6RF91_oijw8AIhkiw-9_4_yIoYXSn2lYthWevMvP6I84uDPAsxtusoZRgSoFcD1CUCusRkogcWs0Ry12PivvQuw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure VM Boot Diagnostics Not Enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Boot Diagnostics feature is enabled for your Azure virtual machines (VMs) in order to capture server serial console output and the operating system screenshots, required for diagnosing and troubleshooting VM startup issues.

## PoC

```yaml
id: azure-vm-boot-diagnostics-not-enabled
info:
  name: Azure VM Boot Diagnostics Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Boot Diagnostics feature is enabled for your Azure virtual machines (VMs) in order to capture server serial console output and the operating system screenshots, required for diagnosing and troubleshooting VM startup issues.
  impact: |
    Disabling Boot Diagnostics may hinder effective troubleshooting and diagnosis of VM startup issues, potentially increasing the downtime of critical services.
  remediation: |
    Enable Boot Diagnostics for all your Azure VMs to facilitate effective troubleshooting and ensure quick recovery from startup-related issues.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machines/troubleshooting/boot-diagnostics
  tags: cloud,devops,azure,microsoft,virtual-machines,azure-cloud-config

flow: |
  code(1);
  for (let VmData of iterate(template.vmList)) {
    set("ids", VmData);
    code(2);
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
        name: vmList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az vm show --ids "$ids" --query '{"BootDiagnosticsStatus": diagnosticsProfile.bootDiagnostics.enabled}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"BootDiagnosticsStatus": false'

    extractors:
      - type: dsl
        dsl:
          - 'ids + " does not have Boot Diagnostics enabled."'
# digest: 4a0a00473045022100e9ced3625fdb6c4c6d73fe35aa74e0e680583f98e83d4445f0dc0617605b6a8702203cbb30feb0d59a2f694ee34691d885d18443cfc0d8cd88c1abcdd8c253a2cbce:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-boot-diagnostics-not-enabled-azure-vm-boot-diagnostics-not-enabled.yaml`](../../pocs/2025/2025_azure-vm-boot-diagnostics-not-enabled-azure-vm-boot-diagnostics-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-boot-diagnostics-not-enabled.yaml
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/boot-diagnostics
- https://learn.microsoft.com/en-us/azure/virtual-machines/boot-diagnostics
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-boot-diagnostics-on-an-azure-virtual-machine/view
- https://www.shankuehn.io/post/turning-on-boot-diagnostics-for-every-vm-in-your-azure-tenant
- https://yungchou.wordpress.com/2020/05/28/disabling-enabling-azure-vm-bootdiagnostic-using-powershell/
- https://cloudanix.com/docs/azure/audit/azurecomputeaudit/rules/enable_virtual_machine_boot_diagnostics
- https://woivre.com/blog/2026/01/azure-vm-update-your-boot-diagnostics
- https://learn.microsoft.com/en-us/cli/azure/vm/boot-diagnostics?view=azure-cli-latest
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
