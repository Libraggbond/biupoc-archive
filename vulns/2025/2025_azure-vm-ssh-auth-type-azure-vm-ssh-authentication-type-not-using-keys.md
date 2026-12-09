---
title: 'azure-vm-ssh-auth-type: Azure VM SSH Authentication Type Not Using Keys'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure VM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-ssh-auth-type.yaml
biupoc_url: https://poc.biu.life/ti/tgXn5cRMZX4_5Lt9w5TnElJoLU38LwWT4unIxz-fgtrRyvCCQXkQZFfo7dxw41ch9aED7RXnXYj-MdUNF6X2L0xPv8pEoVn2lLq7AggrCFMTVdKR3tv2aTOb
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-ssh-auth-type.yaml
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/linux/troubleshoot-ssh-connection
- https://learn.microsoft.com/en-us/azure/virtual-machines/linux/ssh-from-windows
- https://stackoverflow.com/questions/74871601/change-azure-vm-authentication-to-ssh-key
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-1
- https://www.azadvertizer.net/azpolicyadvertizer/630c64f9-8b6b-4c64-b511-6544ceff6fd6.html
- https://blog.ryanbetts.co.uk/2020/05/understanding-azure-linux-vm-with-ssh.html
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-vm-ssh-auth-type: Azure VM SSH Authentication Type Not Using Keys

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tgXn5cRMZX4_5Lt9w5TnElJoLU38LwWT4unIxz-fgtrRyvCCQXkQZFfo7dxw41ch9aED7RXnXYj-MdUNF6X2L0xPv8pEoVn2lLq7AggrCFMTVdKR3tv2aTOb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure VM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your production Microsoft Azure virtual machines are configured to use SSH keys instead of username/password credentials for SSH authentication. Using SSH keys enhances security by eliminating the risks associated with password-based authentication.

## PoC

```yaml
id: azure-vm-ssh-auth-type
info:
  name: Azure VM SSH Authentication Type Not Using Keys
  author: princechaddha
  severity: high
  description: |
    Ensure that your production Microsoft Azure virtual machines are configured to use SSH keys instead of username/password credentials for SSH authentication. Using SSH keys enhances security by eliminating the risks associated with password-based authentication.
  impact: |
    Using password-based SSH authentication can expose virtual machines to unauthorized access if the passwords are weak or compromised.
  remediation: |
    Configure all Azure virtual machines to use SSH keys for authentication. Disable password authentication to enhance the security of your virtual machines.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machines/linux/ssh-from-windows
  tags: cloud,devops,azure,microsoft,vm,azure-cloud-config

flow: |
  code(1);
  for (let vmData of iterate(template.vmList)) {
    set("ids", vmData);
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
      az vm show --ids "$ids" --query 'osProfile.linuxConfiguration.disablePasswordAuthentication'

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - 'ids + " is configured with password-based SSH authentication, which is insecure"'
# digest: 490a00463044022017e36206b7ec3f96ffd139db9b56bc8df0aaa1e96bbf7f67bd00454f0e0acde60220011594d97fff91043336d82ef7eef4315bddccdb72b371ad12b54a5bcb257841:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-ssh-auth-type-azure-vm-ssh-authentication-type-not-using-keys.yaml`](../../pocs/2025/2025_azure-vm-ssh-auth-type-azure-vm-ssh-authentication-type-not-using-keys.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vm-ssh-auth-type.yaml
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/linux/troubleshoot-ssh-connection
- https://learn.microsoft.com/en-us/azure/virtual-machines/linux/ssh-from-windows
- https://stackoverflow.com/questions/74871601/change-azure-vm-authentication-to-ssh-key
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-1
- https://www.azadvertizer.net/azpolicyadvertizer/630c64f9-8b6b-4c64-b511-6544ceff6fd6.html
- https://blog.ryanbetts.co.uk/2020/05/understanding-azure-linux-vm-with-ssh.html
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
