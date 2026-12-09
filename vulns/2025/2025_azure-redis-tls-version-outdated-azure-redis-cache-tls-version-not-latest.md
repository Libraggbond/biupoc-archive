---
title: 'azure-redis-tls-version-outdated: Azure Redis Cache TLS Version Not Latest'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Redis Cache
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/redis/azure-redis-tls-version-outdated.yaml
biupoc_url: https://poc.biu.life/ti/DPKBLXh4tdQEIXQEKHdtbJeZq7e3m0c_DOV0m-rBbSdrR46qryOePIhvtqimNtJefYr7D5Ew8vRuYm-MOov3LU_0kjpq3D_WdP-ETHlwoMXVDCV_SnRa4Nk
references:
- https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/cache-remove-tls-10-11
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/ensure-azure-redis-cache-uses-the-latest-version-of-tls-encryption
- https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/cache-tls-configuration
- https://techcommunity.microsoft.com/blog/azurepaasblog/azure-cache-for-redis-tls-versions/1549630
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.Redis.MinTLS/
- https://www.drware.com/azure-cache-for-redis-tls-versions/
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
---

# azure-redis-tls-version-outdated: Azure Redis Cache TLS Version Not Latest

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DPKBLXh4tdQEIXQEKHdtbJeZq7e3m0c_DOV0m-rBbSdrR46qryOePIhvtqimNtJefYr7D5Ew8vRuYm-MOov3LU_0kjpq3D_WdP-ETHlwoMXVDCV_SnRa4Nk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Redis Cache
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all your Microsoft Azure Redis Cache servers are using the latest available version of TLS encryption protocol in order to enhance the security of the SSL/TLS connection between the cache servers and their web applications, and comply with the industry standards.

## PoC

```yaml
id: azure-redis-tls-version-outdated
info:
  name: Azure Redis Cache TLS Version Not Latest
  author: princechaddha
  severity: medium
  description: |
    Ensure that all your Microsoft Azure Redis Cache servers are using the latest available version of TLS encryption protocol in order to enhance the security of the SSL/TLS connection between the cache servers and their web applications, and comply with the industry standards.
  impact: |
    Using an outdated version of TLS can reduce the security level of communications between clients and servers, potentially exposing data to interception or manipulation.
  remediation: |
    Upgrade the TLS version of your Azure Redis Cache servers to the latest version supported by Microsoft Azure to enhance security and compliance with industry standards.
  reference:
    - https://docs.microsoft.com/en-us/azure/redis-cache/
  tags: cloud,devops,azure,microsoft,redis,azure-cloud-config

flow: |
  code(1);
  for (let RedisData of iterate(template.redisIdList)) {
    set("name", RedisData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az redis list --query '[*].{"id":id}'

    extractors:
      - type: json
        name: redisIdList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az redis show --ids "$name" --query '{"MinimumTLSVersion":minimumTlsVersion}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '1.0'
          - '1.1'
        negative: true

      - type: word
        part: body
        words:
          - '.'

    extractors:
      - type: dsl
        dsl:
          - 'name + " is using outdated TLS version"'
# digest: 4b0a00483046022100ae3d6dbc8c5fe133c85f11277eb81e846edba86454f050572d88eddaa27a7e70022100b132e3241b5e4e8e4c739a709ed340cff8b8b7ae251d4e5a5b352219083debd9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-redis-tls-version-outdated-azure-redis-cache-tls-version-not-latest.yaml`](../../pocs/2025/2025_azure-redis-tls-version-outdated-azure-redis-cache-tls-version-not-latest.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/redis/azure-redis-tls-version-outdated.yaml
- https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/cache-remove-tls-10-11
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/ensure-azure-redis-cache-uses-the-latest-version-of-tls-encryption
- https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/cache-tls-configuration
- https://techcommunity.microsoft.com/blog/azurepaasblog/azure-cache-for-redis-tls-versions/1549630
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.Redis.MinTLS/
- https://www.drware.com/azure-cache-for-redis-tls-versions/
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
