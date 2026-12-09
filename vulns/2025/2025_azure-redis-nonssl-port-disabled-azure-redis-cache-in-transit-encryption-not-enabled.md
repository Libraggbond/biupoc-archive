---
title: 'azure-redis-nonssl-port-disabled: Azure Redis Cache In-Transit Encryption Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Redis Cache
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/redis/azure-redis-nonssl-port-disabled.yaml
biupoc_url: https://poc.biu.life/ti/0KtYXlbP3R8SWZ4yX0lCnFy6-f7HsxR3yxzkcrGRiuuCDZKZVHPPeTj_ma8lY0tjbwBd3pXIz32IBsUeu0tMhDqj97sbfMf-dU21bvOQsTxVLwqd_zDj4PoZfqQf0PNdY5k
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/RedisCache/enable-in-transit-encryption.html
- https://www.cloudanix.com/docs/azure/audit/azuresqlaudit/rules/azure_audit_redis_in_transit_encryption
- https://www.azadvertizer.net/azpolicyadvertizer/766f5de3-c6c0-4327-9f4d-042ab8ae846c.html
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.Redis.NonSslPort/
- https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/cache-tls-configuration
- https://techcommunity.microsoft.com/blog/azurepaasblog/encryption-on-azure-cache-for-redis/1800449
- https://www.azadvertizer.net/azpolicyadvertizer/22bee202-a82f-4305-9a2a-6d7f44d4dedb.html
- https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/policy-reference
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-redis-nonssl-port-disabled: Azure Redis Cache In-Transit Encryption Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0KtYXlbP3R8SWZ4yX0lCnFy6-f7HsxR3yxzkcrGRiuuCDZKZVHPPeTj_ma8lY0tjbwBd3pXIz32IBsUeu0tMhDqj97sbfMf-dU21bvOQsTxVLwqd_zDj4PoZfqQf0PNdY5k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Redis Cache
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the SSL connection to your Azure Redis Cache servers is enabled in order to meet cloud security and compliance requirements. Enforcing an SSL connection helps prevent unauthorized users from reading sensitive data that is intercepted as it travels through the network, between clients/applications and cache servers, known as data in transit.

## PoC

```yaml
id: azure-redis-nonssl-port-disabled
info:
  name: Azure Redis Cache In-Transit Encryption Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that the SSL connection to your Azure Redis Cache servers is enabled in order to meet cloud security and compliance requirements. Enforcing an SSL connection helps prevent unauthorized users from reading sensitive data that is intercepted as it travels through the network, between clients/applications and cache servers, known as data in transit.
  impact: |
    Not enabling SSL connections on Redis Cache servers allows sensitive data to be intercepted during transmission, increasing the risk of data breaches and non-compliance with regulatory standards.
  remediation: |
    Enable SSL on your Azure Redis Cache servers and ensure the non-SSL port (6379) is disabled to enforce encryption in transit.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-cache-for-redis/cache-configure#ssl-ports
  tags: cloud,devops,azure,microsoft,redis,azure-cloud-config

flow: |
  code(1);
  for (let CacheData of iterate(template.redisList)) {
    set("name", CacheData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az redis list --query '[*].id'

    extractors:
      - type: json
        name: redisList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az redis show --ids "$name" --query 'enableNonSslPort'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'true'

    extractors:
      - type: dsl
        dsl:
          - 'name + " has non-SSL port enabled, therefore encryption in transit is not enforced."'
# digest: 4a0a0047304502202ff82996f5d0e4e131be37183610837e3b567fa2234c8f736fce2026656c134d022100bd889738a6c8a8499523b9a8deab5dbdfda568a2172763d200c02f6a8da22d30:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-redis-nonssl-port-disabled-azure-redis-cache-in-transit-encryption-not-enabled.yaml`](../../pocs/2025/2025_azure-redis-nonssl-port-disabled-azure-redis-cache-in-transit-encryption-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/redis/azure-redis-nonssl-port-disabled.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/RedisCache/enable-in-transit-encryption.html
- https://www.cloudanix.com/docs/azure/audit/azuresqlaudit/rules/azure_audit_redis_in_transit_encryption
- https://www.azadvertizer.net/azpolicyadvertizer/766f5de3-c6c0-4327-9f4d-042ab8ae846c.html
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.Redis.NonSslPort/
- https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/cache-tls-configuration
- https://techcommunity.microsoft.com/blog/azurepaasblog/encryption-on-azure-cache-for-redis/1800449
- https://www.azadvertizer.net/azpolicyadvertizer/22bee202-a82f-4305-9a2a-6d7f44d4dedb.html
- https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/policy-reference
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
