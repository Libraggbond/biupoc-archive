---
title: 'azure-vm-trusted-launch-disabled: Azure VM Trusted Launch Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure VM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-trusted-launch-disabled.yaml
biupoc_url: https://poc.biu.life/ti/xirXSuEGZuGHB8uPbDwrvWmDJNB25Dm_ec7SFcs1gF0NjdyJ62o1xd821xNrMjffa3U_o64civ0X7u4_BFdWf1BvggYsDRWqKk1zPShjit5a
references:
- https://learn.microsoft.com/en-us/azure/virtual-machines/trusted-launch
- https://learn.microsoft.com/en-us/azure/virtual-machines/trusted-launch-existing-vm
- https://www.azadvertizer.net/azpolicyadvertizer/c95b54ad-0614-4633-ab29-104b01235cbf.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-trusted-launch-disabled.yaml
- https://learn.microsoft.com/en-us/answers/questions/990463/disable-trusted-launch-azure-vm
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-machines/trusted-launch-existing-vm-gen-1
---

# azure-vm-trusted-launch-disabled: Azure VM Trusted Launch Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xirXSuEGZuGHB8uPbDwrvWmDJNB25Dm_ec7SFcs1gF0NjdyJ62o1xd821xNrMjffa3U_o64civ0X7u4_BFdWf1BvggYsDRWqKk1zPShjit5a) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure VM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Trusted Launch security feature is enabled for Gen 2 virtual machines (VMs) in order to protect against persistent and advanced attacks with configurable capabilities such as Secure Boot and virtual Trusted Platform Module (vTPM).

## PoC

```yaml
id: azure-vm-trusted-launch-disabled
info:
  name: Azure VM Trusted Launch Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Trusted Launch security feature is enabled for Gen 2 virtual machines (VMs) in order to protect against persistent and advanced attacks with configurable capabilities such as Secure Boot and virtual Trusted Platform Module (vTPM).
  impact: |
    Not enabling Trusted Launch for virtual machines can leave them susceptible to advanced persistent threats and compromise the integrity and security of your virtual environment.
  remediation: |
    Enable the Trusted Launch feature on your Azure VMs to utilize security enhancements such as Secure Boot and vTPM to protect against sophisticated attacks.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machines/trusted-launch
  tags: cloud,devops,azure,microsoft,virtual-machine,azure-cloud-config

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
      az vm show --ids "$ids" --query '{"securityProfile": securityProfile}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"securityProfile": null'
          - '"secureBootEnabled": false'

    extractors:
      - type: dsl
        dsl:
          - 'ids + " does not have Trusted Launch enabled"'
# digest: 4a0a0047304502203710ee9ca8678430eb403680487251b0e977214919690ac9a3c3b3deecf24a6a022100e735d66448a96de3581fb76e2a6e1102cb02218e324eb0450f239de29c2f3888:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-trusted-launch-disabled-azure-vm-trusted-launch-not-enabled.yaml`](../../pocs/2025/2025_azure-vm-trusted-launch-disabled-azure-vm-trusted-launch-not-enabled.yaml)


## 参考链接

- https://learn.microsoft.com/en-us/azure/virtual-machines/trusted-launch
- https://learn.microsoft.com/en-us/azure/virtual-machines/trusted-launch-existing-vm
- https://www.azadvertizer.net/azpolicyadvertizer/c95b54ad-0614-4633-ab29-104b01235cbf.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-trusted-launch-disabled.yaml
- https://learn.microsoft.com/en-us/answers/questions/990463/disable-trusted-launch-azure-vm
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-machines/trusted-launch-existing-vm-gen-1
