---
title: 'azure-nic-ip-forwarding-check: Review Network Interfaces with IP Forwarding Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure nic ip forwarding check
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nic-ip-forwarding-check.yaml
biupoc_url: https://poc.biu.life/ti/hZTb96aZ74vgD9tM-Ldr9afubsJPB8jsVxgjE77Bdj-sqRiKd-LQHy1jy0IT1l5OvU0qhcqo_DKAdnwns38Qx-W0_Uj7nqrla-6o44dJlEoFbbsGkjZ2b92J8ARr09jIIRPE
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/disable-ip-forwarding.html
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-network-interface
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/ensure-that-network-interfaces-disable-ip-forwarding
- https://learn.microsoft.com/en-us/answers/questions/595126/question-on-enabling-ip-forwarding-at-nic-level-of
- https://www.azadvertizer.net/azpolicyadvertizer/88c0b9da-ce96-4b03-9635-f29a937e2900.html
- https://support.versa-networks.com/support/solutions/articles/23000009335-enabling-ip-forwarding-and-user-defined-routes-for-sd-wan-deployment-on-azure
- https://learn.microsoft.com/en-us/cli/azure/network/nic
- https://heranonazure.wordpress.com/2016/12/21/virtual-machine-ip-forwarding/
- https://www.reddit.com/r/AZURE/comments/lnsx00/check_ip_forwarding_on_vmss_nic/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/
---

# azure-nic-ip-forwarding-check: Review Network Interfaces with IP Forwarding Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hZTb96aZ74vgD9tM-Ldr9afubsJPB8jsVxgjE77Bdj-sqRiKd-LQHy1jy0IT1l5OvU0qhcqo_DKAdnwns38Qx-W0_Uj7nqrla-6o44dJlEoFbbsGkjZ2b92J8ARr09jIIRPE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure nic ip forwarding check
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all Microsoft Azure network interfaces (NICs) with IP forwarding enabled are regularly reviewed for security and compliance reasons. IP forwarding allows a virtual machine (VM) to receive and send network traffic not intended for its own IP, used primarily by network virtual appliances.

## PoC

```yaml
id: azure-nic-ip-forwarding-check
info:
  name: Review Network Interfaces with IP Forwarding Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that all Microsoft Azure network interfaces (NICs) with IP forwarding enabled are regularly reviewed for security and compliance reasons. IP forwarding allows a virtual machine (VM) to receive and send network traffic not intended for its own IP, used primarily by network virtual appliances.
  impact: |
    If improperly managed, IP forwarding can expose Azure environments to security risks, potentially allowing traffic redirection or eavesdropping.
  remediation: |
    Regularly review and validate the necessity of IP forwarding settings on Azure NICs. Ensure that only authorized and secure virtual appliances use this feature.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-network/ip-forwarding
  tags: cloud,devops,azure,microsoft,nic,azure-cloud-config

flow: |
  code(1);
  for (let NicData of iterate(template.nicdata)) {
    NicData = JSON.parse(NicData)
    set("name", NicData.name)
    set("resourcegroup", NicData.resourceGroup)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az network nic list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

    extractors:
      - type: json
        name: nicdata
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az network nic show --name $name --resource-group $resourcegroup --query 'enableIpForwarding'

    matchers:
      - type: word
        words:
          - "true"

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has IP forwarding enabled"'
# digest: 4a0a00473045022021768b135f06b2e0d87a21813b342d9810fcaff64413d343ca0b87eb526431be022100e9d988d5904aac0d77876658244eb44191ed5946e1dba3e4e59d4ba36fd72ca1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nic-ip-forwarding-check-review-network-interfaces-with-ip-forwarding-enabled.yaml`](../../pocs/2025/2025_azure-nic-ip-forwarding-check-review-network-interfaces-with-ip-forwarding-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nic-ip-forwarding-check.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/disable-ip-forwarding.html
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-network-interface
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/ensure-that-network-interfaces-disable-ip-forwarding
- https://learn.microsoft.com/en-us/answers/questions/595126/question-on-enabling-ip-forwarding-at-nic-level-of
- https://www.azadvertizer.net/azpolicyadvertizer/88c0b9da-ce96-4b03-9635-f29a937e2900.html
- https://support.versa-networks.com/support/solutions/articles/23000009335-enabling-ip-forwarding-and-user-defined-routes-for-sd-wan-deployment-on-azure
- https://learn.microsoft.com/en-us/cli/azure/network/nic
- https://heranonazure.wordpress.com/2016/12/21/virtual-machine-ip-forwarding/
- https://www.reddit.com/r/AZURE/comments/lnsx00/check_ip_forwarding_on_vmss_nic/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/
