---
title: 'azure-vm-endpoint-protection-missing: Azure VM Endpoint Protection Not Installed'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure VM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-endpoint-protection-missing.yaml
biupoc_url: https://poc.biu.life/ti/SyO2n2fwrGENgIQM1oDFtb6OZ9lPFf84Hft-qcFIBjXOv-6UVBFx6I0nVf1cHpmoeKeut2hDdYDmpkfXqTnv2TubOvmQmwqM6-yODw6V4lCNAiyNHEP6O9TG
references:
- https://learn.microsoft.com/en-us/answers/questions/1444579/why-does-endpoint-protection-not-installed-on-azur
- https://support.icompaas.com/support/solutions/articles/62000234791-ensure-that-endpoint-protection-for-all-virtual-machines-is-installed
- https://www.azadvertizer.net/azpolicyadvertizer/af6cd1bd-1635-48cb-bde7-5b15693900b9.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/install-endpoint-protection.html
- https://techcommunity.microsoft.com/discussions/microsoftdefendercloud/endpoint-protection-not-installed-on-azure-vms/4102214
- https://www.binadox.com/blog/binadox-article-install-endpoint-protection/
- https://serverfault.com/questions/814838/azure-security-center-recommandation-issues-installing-endpoint-protection
- https://dev.to/cheahengsoon/manage-endpoint-protection-issues-with-azure-security-center-33f6
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/endpoint-detection-response-solution-recommendations
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/enable-defender-for-endpoint
---

# azure-vm-endpoint-protection-missing: Azure VM Endpoint Protection Not Installed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SyO2n2fwrGENgIQM1oDFtb6OZ9lPFf84Hft-qcFIBjXOv-6UVBFx6I0nVf1cHpmoeKeut2hDdYDmpkfXqTnv2TubOvmQmwqM6-yODw6V4lCNAiyNHEP6O9TG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure VM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all your Microsoft Azure virtual machines (VMs) have endpoint protection installed in order to help you identify and remove viruses, spyware, and other malicious software. The Azure Security Center service monitors the status of anti-malware protection for Azure virtual machines (VMs) and highlights if there is insufficient protection, marking the virtual machines without endpoint protection as vulnerable to malware threats.

## PoC

```yaml
id: azure-vm-endpoint-protection-missing
info:
  name: Azure VM Endpoint Protection Not Installed
  author: princechaddha
  severity: high
  description: |
    Ensure that all your Microsoft Azure virtual machines (VMs) have endpoint protection installed in order to help you identify and remove viruses, spyware, and other malicious software. The Azure Security Center service monitors the status of anti-malware protection for Azure virtual machines (VMs) and highlights if there is insufficient protection, marking the virtual machines without endpoint protection as vulnerable to malware threats.
  impact: |
    Virtual machines without endpoint protection are exposed to a higher risk of being compromised by viruses, spyware, and other malicious software.
  remediation: |
    Install an approved endpoint protection solution on your Azure VMs to mitigate the risk of malware and maintain compliance with organizational security policies.
  reference:
    - https://docs.microsoft.com/en-us/azure/security-center/security-center-intro
  tags: cloud,devops,azure,microsoft,endpoint-protection,azure-cloud-config

flow: |
  code(1);
  for (let VMData of iterate(template.vmList)) {
    VMData = JSON.parse(VMData);
    set("name", VMData.name);
    set("resourceGroup", VMData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az vm list --output json --query '[*].{"name":name,"resourceGroup":resourceGroup}'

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
      az vm extension list --vm-name "$name" --resource-group "$resourceGroup" --query '[*].name'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '['

      - type: word
        part: body
        words:
          - "EndpointSecurity"
          - "TrendMicroDSA"
          - "Antimalware"
          - "EndpointProtection"
          - "SCWPAgent"
          - "PortalProtectExtension"
          - "FileSecurity"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " is missing endpoint protection"'
# digest: 4a0a00473045022078dd7373e2170083af0c4792f40ff933f0bf92cb8102ce0ab26351c304c9b61a022100e42691044e3cfa4ffb64c3279fbdb8729bd8a2b7a65e4249f0ca21f35dc277aa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-endpoint-protection-missing-azure-vm-endpoint-protection-not-installed.yaml`](../../pocs/2025/2025_azure-vm-endpoint-protection-missing-azure-vm-endpoint-protection-not-installed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-endpoint-protection-missing.yaml
- https://learn.microsoft.com/en-us/answers/questions/1444579/why-does-endpoint-protection-not-installed-on-azur
- https://support.icompaas.com/support/solutions/articles/62000234791-ensure-that-endpoint-protection-for-all-virtual-machines-is-installed
- https://www.azadvertizer.net/azpolicyadvertizer/af6cd1bd-1635-48cb-bde7-5b15693900b9.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/install-endpoint-protection.html
- https://techcommunity.microsoft.com/discussions/microsoftdefendercloud/endpoint-protection-not-installed-on-azure-vms/4102214
- https://www.binadox.com/blog/binadox-article-install-endpoint-protection/
- https://serverfault.com/questions/814838/azure-security-center-recommandation-issues-installing-endpoint-protection
- https://dev.to/cheahengsoon/manage-endpoint-protection-issues-with-azure-security-center-33f6
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/endpoint-detection-response-solution-recommendations
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/enable-defender-for-endpoint
