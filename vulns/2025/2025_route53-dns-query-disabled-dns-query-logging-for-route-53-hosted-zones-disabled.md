---
title: 'route53-dns-query-disabled: DNS Query Logging for Route 53 Hosted Zones - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Route 53
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/route53/route53-dns-query-disabled.yaml
biupoc_url: https://poc.biu.life/ti/zXqWN7cfyPQ8AAdx7cag6qd26WQrbyDmwHSKpr2AaLw2RJ1wEw4Q0KEYRVIVg0IwV9kqTfGuhyNuLekcs2jnHgm9PgzhuCI7u5YjCdgZ7nMh7llTZFNq6BuQ1yuxNYHDKQ
references:
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html
- https://docs.aws.amazon.com/config/latest/developerguide/route53-query-logging-enabled.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/bc-aws-2-39
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/Route53/enable-query-logging.html
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://docs.datadoghq.com/security/default_rules/aqn-nem-2ud/
---

# route53-dns-query-disabled: DNS Query Logging for Route 53 Hosted Zones - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zXqWN7cfyPQ8AAdx7cag6qd26WQrbyDmwHSKpr2AaLw2RJ1wEw4Q0KEYRVIVg0IwV9kqTfGuhyNuLekcs2jnHgm9PgzhuCI7u5YjCdgZ7nMh7llTZFNq6BuQ1yuxNYHDKQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Route 53
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Domain Name System Security Extensions (DNSSEC) represents a set of protocols that adds a layer of security to the Domain Name System (DNS) lookup and exchange processes by enabling DNS responses to be validated.

## PoC

```yaml
id: route53-dns-query-disabled

info:
  name: DNS Query Logging for Route 53 Hosted Zones - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Domain Name System Security Extensions (DNSSEC) represents a set of protocols that adds a layer of security to the Domain Name System (DNS) lookup and exchange processes by enabling DNS responses to be validated.
  impact: |
    Disabling DNS query logging for Route 53 hosted zones prevents visibility into DNS queries, making it difficult to detect suspicious activity, troubleshoot issues, or analyze traffic patterns.
  remediation: |
    Enable DNS query logging in the Route 53 console for the hosted zone to capture and store DNS queries, allowing for better monitoring and analysis of DNS traffic.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/Route53/enable-query-logging.html
    - https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/monitoring-overview.html
  tags: cloud,devops,aws,amazon,route53,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let HostedZones of iterate(template.hostedzones)){
    set("hostedzone", HostedZones)
    code(2) && code(3)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws route53 list-hosted-zones --region $region --query "HostedZones[*].Id" --output json

    extractors:
      - type: json
        name: hostedzones
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash

    source: |
        aws route53 get-hosted-zone --id $hostedzone --query "HostedZone.Config.PrivateZone" --region $region --output json

    matchers:
      - type: word
        words:
          - 'false'
        internal: true

  - engine:
      - sh
      - bash

    source: |
        aws route53 list-query-logging-configs --hosted-zone-id "$hostedzone" --query "QueryLoggingConfigs" --region $region --output json

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'hostedzone + " DNSSEC Signing for Route 53 Hosted Zones is Disabled"'
# digest: 4a0a00473045022100acce037500a2f8789b1e4f0d79346cc90a712d201a6a5b5e57d536a963db28e90220249ff6436c358712755976982a8217932081f3f5cf9c71a48e19bba148755039:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_route53-dns-query-disabled-dns-query-logging-for-route-53-hosted-zones-disabled.yaml`](../../pocs/2025/2025_route53-dns-query-disabled-dns-query-logging-for-route-53-hosted-zones-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/route53/route53-dns-query-disabled.yaml
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html
- https://docs.aws.amazon.com/config/latest/developerguide/route53-query-logging-enabled.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/bc-aws-2-39
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/Route53/enable-query-logging.html
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://docs.datadoghq.com/security/default_rules/aqn-nem-2ud/
