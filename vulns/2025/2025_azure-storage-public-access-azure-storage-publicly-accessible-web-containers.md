---
title: 'azure-storage-public-access: Azure Storage Publicly Accessible Web Containers'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: azure-storage-public-access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-public-access.yaml
biupoc_url: https://poc.biu.life/ti/TBdpMajpErwiI-fXu5Nri8YYHZ3qvjSR8g1jDV1_AKzGDDHYg8btztOAEW33rjDpSdI5qyABPCHTniHB-pcx5VaalDoLzftvOLgCevryE3AmZkluqXJIwg
references:
- https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-configure
- https://orca.security/resources/blog/data-risk-azure-blob-container-publicly-accessible/
- https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blob-static-website
- https://turbot.com/guardrails/guardrails/blog/2021/04/azure-storage-public-access-controls
- https://www.jorgebernhardt.com/azure-storage-public-access/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/set-public-access-level-to-private-for-blob-containers
- https://www.elastic.co/guide/en/security/8.19/azure-storage-account-blob-public-access-enabled.html
- https://stackoverflow.com/questions/76276450/storage-account-that-holds-static-web-site-has-anonymous-public-access-enabled
---

# azure-storage-public-access: Azure Storage Publicly Accessible Web Containers

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TBdpMajpErwiI-fXu5Nri8YYHZ3qvjSR8g1jDV1_AKzGDDHYg8btztOAEW33rjDpSdI5qyABPCHTniHB-pcx5VaalDoLzftvOLgCevryE3AmZkluqXJIwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：azure-storage-public-access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Microsoft Azure storage container where the exported activity log files are saved is not publicly accessible from the Internet, in order to avoid exposing sensitive data and minimize security risks.

## PoC

```yaml
id: azure-storage-public-access
info:
  name: Azure Storage Publicly Accessible Web Containers
  author: princechaddha
  severity: high
  description: |
    Ensure that the Microsoft Azure storage container where the exported activity log files are saved is not publicly accessible from the Internet, in order to avoid exposing sensitive data and minimize security risks.
  impact: |
    If the storage container is publicly accessible, sensitive data contained within the activity log files can be accessed by anyone, thus increasing the risk of data breaches and unauthorized access.
  remediation: |
    Ensure that the Azure storage containers storing activity log files are configured to deny public access. Review and modify the public access settings of your storage accounts to protect sensitive data.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-account-overview
  tags: cloud,devops,azure,microsoft,storage,azure-cloud-config

flow: |
  code(1);
  for (let subName of iterate(template.subscriptionNames)) {
    set("subName", subName);
    code(2);
    for (let containerDetails of iterate(template.containerDetails)) {
      set("containerDetails", containerDetails);
      code(3);
    }
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az monitor diagnostic-settings subscription list --query 'value[*].name'

    extractors:
      - type: json
        name: subscriptionNames
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az monitor diagnostic-settings subscription show --name "$subName" --query 'storageAccountId'

    extractors:
      - type: json
        name: containerDetails
        internal: true
        json:
          - '.'

  - engine:
      - sh
      - bash
    source: |
      az storage container show --account-name $containerDetails --name insights-operational-logs --query 'properties.publicAccess'

    matchers:
      - type: word
        words:
          - 'container'

    extractors:
      - type: dsl
        dsl:
          - 'subName + " storage container insights-operational-logs is publicly accessible"'
# digest: 4a0a00473045022100b3f568a23f1ad0b86badce71051ebc1098405921346e0d7972df8ad1d8b31395022062b246e7e0341958e4bd97250a7aef17d07ff7021792783ef95c1ef5f458cff3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-public-access-azure-storage-publicly-accessible-web-containers.yaml`](../../pocs/2025/2025_azure-storage-public-access-azure-storage-publicly-accessible-web-containers.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-public-access.yaml
- https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-configure
- https://orca.security/resources/blog/data-risk-azure-blob-container-publicly-accessible/
- https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blob-static-website
- https://turbot.com/guardrails/guardrails/blog/2021/04/azure-storage-public-access-controls
- https://www.jorgebernhardt.com/azure-storage-public-access/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/set-public-access-level-to-private-for-blob-containers
- https://www.elastic.co/guide/en/security/8.19/azure-storage-account-blob-public-access-enabled.html
- https://stackoverflow.com/questions/76276450/storage-account-that-holds-static-web-site-has-anonymous-public-access-enabled
