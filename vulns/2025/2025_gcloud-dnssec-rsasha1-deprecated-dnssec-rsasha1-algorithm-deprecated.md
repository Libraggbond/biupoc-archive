---
title: 'gcloud-dnssec-rsasha1-deprecated: DNSSEC RSASHA1 Algorithm Deprecated'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-dnssec-rsasha1-deprecated
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dns/gcloud-dnssec-zonesigning-rsasha1.yaml
biupoc_url: https://poc.biu.life/ti/kSYfteKQsm5jYgXhpD7qUjPP47COhBMy3Ze_WqLI45NcZlM15X-wcQ2uTEtkKEopb4PMo6PQ4cX2itj3Zl5b_BM0w_4_Gg7xqVrWyDT1uCO-VPPBDxo
references:
- https://datatracker.ietf.org/doc/rfc9905/
- https://www.binadox.com/blog/binadox-article-dns-sec-zone-signing-algorithm-in-use/
- https://www.rfc-editor.org/rfc/rfc9905.pdf
- https://research.google/pubs/rfc-9905-deprecating-the-use-of-sha-1-in-dnssec-signature-algorithms/
- https://cloud-kb.sentinelone.com/migration/dns-security-rsa-sha1-enabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudDNS/dns-sec-zone-signing-algorithm-in-use.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:c5e1e41b22ed9c816c0ed1ca2e991b73
- https://support.icompaas.com/support/solutions/articles/62000233009-3-5-ensure-that-rsasha1-is-not-used-for-the-zone-signing-key-in-cloud-dns-dnssec-automated-
- https://docs.cloud.google.com/security-command-center/docs/compliance-manager-cloud-controls
- https://cloud.google.com/dns/docs/dnssec-advanced
---

# gcloud-dnssec-rsasha1-deprecated: DNSSEC RSASHA1 Algorithm Deprecated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kSYfteKQsm5jYgXhpD7qUjPP47COhBMy3Ze_WqLI45NcZlM15X-wcQ2uTEtkKEopb4PMo6PQ4cX2itj3Zl5b_BM0w_4_Gg7xqVrWyDT1uCO-VPPBDxo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-dnssec-rsasha1-deprecated
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Domain Name System Security Extensions (DNSSEC) feature is not using the deprecated RSASHA1 algorithm for the Zone-Signing Key (ZSK) associated with your public DNS managed zone.

## PoC

```yaml
id: gcloud-dnssec-rsasha1-deprecated

info:
  name: DNSSEC RSASHA1 Algorithm Deprecated
  author: princechaddha
  severity: medium
  description: |
    Ensure that Domain Name System Security Extensions (DNSSEC) feature is not using the deprecated RSASHA1 algorithm for the Zone-Signing Key (ZSK) associated with your public DNS managed zone.
  impact: |
    Using RSASHA1 as the zone-signing algorithm in DNSSEC can expose DNS data to increased risks of being compromised due to weaker cryptographic strength.
  remediation: |
    Update the DNSSEC configuration to use a stronger, more secure signing algorithm like RSASHA256 or ECDSAP256SHA256 for your DNS managed zones.
  reference:
    - https://cloud.google.com/dns/docs/dnssec-configuring
  tags: cloud,devops,gcp,gcloud,dns,dnssec,gcp-cloud-config,discovery

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let managedZone of iterate(template.managedZones)){
      set("managedZoneName", managedZone)
      code(3)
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
      gcloud dns managed-zones list --project $projectId --format="json(name,visibility)"

    extractors:
      - type: json
        name: managedZones
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud dns managed-zones describe $managedZoneName --project $projectId --format="json(dnssecConfig)"

    matchers:
      - type: word
        words:
          - 'rsasha1'
          - 'zoneSigning'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - '"Deprecated RSASHA1 Algorithm used in DNSSEC for Managed Zone: " + managedZoneName + " in Project: " + projectId'
# digest: 4a0a00473045022100b162de9f0763eea4bcf9aa7277cb7298115a69682615a41e7680619b3f5e6a7d022070379ac61ebd9acdcdc3b5a15333969a2b443bd656f0dde2d86cefb9a38155c1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-dnssec-rsasha1-deprecated-dnssec-rsasha1-algorithm-deprecated.yaml`](../../pocs/2025/2025_gcloud-dnssec-rsasha1-deprecated-dnssec-rsasha1-algorithm-deprecated.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dns/gcloud-dnssec-zonesigning-rsasha1.yaml
- https://datatracker.ietf.org/doc/rfc9905/
- https://www.binadox.com/blog/binadox-article-dns-sec-zone-signing-algorithm-in-use/
- https://www.rfc-editor.org/rfc/rfc9905.pdf
- https://research.google/pubs/rfc-9905-deprecating-the-use-of-sha-1-in-dnssec-signature-algorithms/
- https://cloud-kb.sentinelone.com/migration/dns-security-rsa-sha1-enabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudDNS/dns-sec-zone-signing-algorithm-in-use.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:c5e1e41b22ed9c816c0ed1ca2e991b73
- https://support.icompaas.com/support/solutions/articles/62000233009-3-5-ensure-that-rsasha1-is-not-used-for-the-zone-signing-key-in-cloud-dns-dnssec-automated-
- https://docs.cloud.google.com/security-command-center/docs/compliance-manager-cloud-controls
- https://cloud.google.com/dns/docs/dnssec-advanced
