---
title: 'azure-servicebus-public-access-disabled: Azure Service Bus Public Network Access Disabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Service Bus
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/servicebus/azure-servicebus-public-access-disabled.yaml
biupoc_url: https://poc.biu.life/ti/vg2-r2mFFeYg8eIVzLdJEn84OCUyFyj8DAtMlswsQ4W1JAHNna1CywE5OLYBGJTntNiz-IfqVaskpPYPImMfQLSb10mvBPpvG-9Phtk3AGNYQOYCjvKe7NDzbjLPJp4G
references:
- https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-ip-filtering
- https://www.azadvertizer.net/azpolicyadvertizer/cbd11fd3-3002-4907-b6c8-579f0e700e13.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ServiceBus/service-bus-topic-exposed.html
- https://learn.microsoft.com/en-us/azure/service-bus-messaging/private-link-service
- https://github.com/Azure/azure-service-bus/issues/733
- https://learn.microsoft.com/en-in/answers/questions/5696871/how-to-connect-to-service-bus-explorer-with-public
---

# azure-servicebus-public-access-disabled: Azure Service Bus Public Network Access Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vg2-r2mFFeYg8eIVzLdJEn84OCUyFyj8DAtMlswsQ4W1JAHNna1CywE5OLYBGJTntNiz-IfqVaskpPYPImMfQLSb10mvBPpvG-9Phtk3AGNYQOYCjvKe7NDzbjLPJp4G) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Service Bus
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that public network access (i.e., all network access) to Microsoft Azure Service Bus namespaces is disabled in order to enhance security by preventing unauthorized access.

## PoC

```yaml
id: azure-servicebus-public-access-disabled
info:
  name: Azure Service Bus Public Network Access Disabled
  author: princechaddha
  severity: high
  description: |
    Ensure that public network access (i.e., all network access) to Microsoft Azure Service Bus namespaces is disabled in order to enhance security by preventing unauthorized access.
  impact: |
    Enabling public network access to Service Bus namespaces can allow unauthorized access, potentially leading to data leakage or unauthorized operations.
  remediation: |
    Disable public network access to all your Azure Service Bus namespaces to ensure that they are only accessible through authorized private networks.
  reference:
    - https://docs.microsoft.com/en-us/azure/service-bus-messaging/service-bus-networking
  tags: cloud,devops,azure,microsoft,service-bus,azure-cloud-config

flow: |
  code(1);
  for (let NamespaceData of iterate(template.namespaceList)) {
    NamespaceData = JSON.parse(NamespaceData);
    set("name", NamespaceData.name);
    set("resourceGroup", NamespaceData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az servicebus namespace list --output json --query '[*].{"name":name,"resourceGroup":resourceGroup}'

    extractors:
      - type: json
        name: namespaceList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az servicebus namespace network-rule-set show --namespace-name "$name" --resource-group "$resourceGroup" --query '{publicNetworkAccess:publicNetworkAccess,ipRules:ipRules}'

    matchers:
      - type: word
        words:
          - '"ipRules": []'
          - '"publicNetworkAccess": "Enabled"'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " has public network access enabled with no IP rules set"'
# digest: 4a0a0047304502210090215128fbd39cf5d9964572e55fe8c85fd3ea7594bf654c6328ae8cd5ac0a7702204509b7acd9b5d7e1b37f1ad656e13f2127e78624fd3cdefb5c917cce1ba245bc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-servicebus-public-access-disabled-azure-service-bus-public-network-access-disabled.yaml`](../../pocs/2025/2025_azure-servicebus-public-access-disabled-azure-service-bus-public-network-access-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/servicebus/azure-servicebus-public-access-disabled.yaml
- https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-ip-filtering
- https://www.azadvertizer.net/azpolicyadvertizer/cbd11fd3-3002-4907-b6c8-579f0e700e13.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ServiceBus/service-bus-topic-exposed.html
- https://learn.microsoft.com/en-us/azure/service-bus-messaging/private-link-service
- https://github.com/Azure/azure-service-bus/issues/733
- https://learn.microsoft.com/en-in/answers/questions/5696871/how-to-connect-to-service-bus-explorer-with-public
