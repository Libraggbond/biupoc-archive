---
title: 'gcloud-dns-logging-not-enabled: Enable Cloud DNS Logging for VPC Networks'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-dns-logging-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/LmUg9eFfrnep1cCdWrJ-EFuHF5CmWsgVGXdAoAdV4rSV5lbuhPDFsPDA83YT0El7erHm-raRvu5i4rFILaU4qarGYsI0uGRS-ZLO4Eci7Zz2M_sntNfP
references:
- https://docs.cloud.google.com/compute/docs/networking/monitor-dns-failures
- https://docs.datadoghq.com/security/default_rules/def-000-d8s/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:06890b3af5e24e4c1fb73d679fd76073
- https://www.youtube.com/watch?v=Nm663OwwRHc
- https://support.icompaas.com/support/solutions/articles/62000233000-2-12-ensure-cloud-dns-logging-is-enabled-for-all-vpc-networks-automated-
- https://github.com/prowler-cloud/prowler/issues/7287
- https://hub.prowler.com/check/compute_network_dns_logging_enabled
- https://stackoverflow.com/questions/67908101/how-to-generate-gcp-dns-logs
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:c8c4e9c5f60473c68716765614cbe132
---

# gcloud-dns-logging-not-enabled: Enable Cloud DNS Logging for VPC Networks

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LmUg9eFfrnep1cCdWrJ-EFuHF5CmWsgVGXdAoAdV4rSV5lbuhPDFsPDA83YT0El7erHm-raRvu5i4rFILaU4qarGYsI0uGRS-ZLO4Eci7Zz2M_sntNfP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Cloud DNS logging is enabled for all your Virtual Private Cloud (VPC) networks using DNS server policies. Cloud DNS logging records DNS queries resolved by name servers for VPC networks, as well as queries to public DNS zones from external entities.

## PoC

```yaml
id: gcloud-dns-logging-not-enabled

info:
  name: Enable Cloud DNS Logging for VPC Networks
  author: princechaddha
  severity: medium
  description: |
    Ensure that Cloud DNS logging is enabled for all your Virtual Private Cloud (VPC) networks using DNS server policies. Cloud DNS logging records DNS queries resolved by name servers for VPC networks, as well as queries to public DNS zones from external entities.
  impact: |
    Without Cloud DNS logging, you lose visibility into DNS queries, making it difficult to monitor, troubleshoot, and detect potential security threats or misconfigurations.
  remediation: |
    Enable Cloud DNS logging for your VPC networks to monitor and analyze DNS query activity for better security and compliance.
  reference:
    - https://cloud.google.com/dns/docs/policies
  tags: cloud,devops,gcp,gcloud,google-cloud-dns,logging,security,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let network of iterate(template.networks)){
      set("networkName", network)
      code(3)
      for(let dnsPolicy of iterate(template.dnsPolicies)){
        set("dnsPolicy", dnsPolicy.name)
        code(4)
      }
    }
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud projects list --format="json(projectId)"

    extractors:
      - type: json
        name: projectIds
        internal: true
        json:
          - '.[].projectId'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute networks list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: networks
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud dns policies list --project $projectId --format="json(name)" --filter="networks[].networkUrl:$networkName"

    extractors:
      - type: json
        name: dnsPolicies
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud dns policies describe $dnsPolicy --project $projectId --format="json(enableLogging)" | jq -r '.enableLogging // "null"'

    matchers:
      - type: word
        words:
          - 'False'

    extractors:
      - type: dsl
        dsl:
          - '"Cloud DNS logging is not enabled for the DNS policy " + dnsPolicy + " in network " + networkName + " in project " + projectId'
# digest: 4b0a00483046022100c3a532bde5c201a4c56719019d3b6a0988fb37e5b7e2409fec6359d37995555c022100c1f5d182ca692caf2a8a60c90ce15687ef9c1bbe07492f7b86db2275da2dd351:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-dns-logging-not-enabled-enable-cloud-dns-logging-for-vpc-networks.yaml`](../../pocs/2025/2025_gcloud-dns-logging-not-enabled-enable-cloud-dns-logging-for-vpc-networks.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-dns-logging-not-enabled.yaml
- https://docs.cloud.google.com/compute/docs/networking/monitor-dns-failures
- https://docs.datadoghq.com/security/default_rules/def-000-d8s/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:06890b3af5e24e4c1fb73d679fd76073
- https://www.youtube.com/watch?v=Nm663OwwRHc
- https://support.icompaas.com/support/solutions/articles/62000233000-2-12-ensure-cloud-dns-logging-is-enabled-for-all-vpc-networks-automated-
- https://github.com/prowler-cloud/prowler/issues/7287
- https://hub.prowler.com/check/compute_network_dns_logging_enabled
- https://stackoverflow.com/questions/67908101/how-to-generate-gcp-dns-logs
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:c8c4e9c5f60473c68716765614cbe132
