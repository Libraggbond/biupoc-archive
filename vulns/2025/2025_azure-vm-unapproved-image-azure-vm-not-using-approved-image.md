---
title: 'azure-vm-unapproved-image: Azure VM Not Using Approved Image'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure-vm
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-unapproved-image.yaml
biupoc_url: https://poc.biu.life/ti/_VWmwp52r43GXhjdvPkOTr4KP-NtQpXAjTD2qk3AKuld2lqEGCkZfuYAaSeAA2-Hym2wcLYe36QxywKa5eRabT6yFL4eXQiIVg85
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-unapproved-image.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://hub.prowler.com/check/vm_ensure_using_approved_images
- https://www.azadvertizer.com/azpolicyadvertizer/compute_vm-use-allowed-images.html
- https://github.com/Azure/azure-policy/blob/master/samples/Compute/allowed-custom-images/README.md
---

# azure-vm-unapproved-image: Azure VM Not Using Approved Image

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_VWmwp52r43GXhjdvPkOTr4KP-NtQpXAjTD2qk3AKuld2lqEGCkZfuYAaSeAA2-Hym2wcLYe36QxywKa5eRabT6yFL4eXQiIVg85) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure-vm
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all the Azure virtual machine (VM) instances necessary for your application stack are launched from an approved base Azure machine image, known as golden machine image, in order to enforce application security best practices, consistency, and save time when scaling your application.

## PoC

```yaml
id: azure-vm-unapproved-image
info:
  name: Azure VM Not Using Approved Image
  author: princechaddha
  severity: medium
  description: |
    Ensure that all the Azure virtual machine (VM) instances necessary for your application stack are launched from an approved base Azure machine image, known as golden machine image, in order to enforce application security best practices, consistency, and save time when scaling your application.
  impact: |
    Using unapproved machine images can lead to inconsistencies and potential security vulnerabilities in your application stack.
  remediation: |
    Ensure all Azure VM instances are launched from approved machine images. Update any instances that are not using the approved images.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machines/windows/overview
  tags: cloud,devops,azure,microsoft,virtual-machine,azure-cloud-config

flow: |
  code(1);
  for (let VMData of iterate(template.vmList)) {
    VMData = JSON.parse(VMData);
    set("name", VMData.Name);
    set("resourceGroup", VMData.ResourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az vm list --output json --query '[*].{"Name":name,"ResourceGroup":resourceGroup}'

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
      az vm show --name "$name" --resource-group "$resourceGroup" --query '{"ImageId": storageProfile.imageReference.id}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"ImageId": null'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " is using an unapproved Azure machine image"'
# digest: 4a0a00473045022100a3fc1be6cd987d15f2b11480c2a5e5a9c97468035d43410e82b47bf0ec03bff102203036568b7b68a6eeeff07a587cb937f6482bb18bf0ea7c8e52314c21471803ba:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-unapproved-image-azure-vm-not-using-approved-image.yaml`](../../pocs/2025/2025_azure-vm-unapproved-image-azure-vm-not-using-approved-image.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-unapproved-image.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://hub.prowler.com/check/vm_ensure_using_approved_images
- https://www.azadvertizer.com/azpolicyadvertizer/compute_vm-use-allowed-images.html
- https://github.com/Azure/azure-policy/blob/master/samples/Compute/allowed-custom-images/README.md
