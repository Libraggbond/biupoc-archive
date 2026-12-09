---
title: 'gcloud-dnssec-keysigning-rsasha1: DNSSEC RSASHA1 Algorithm Deprecated Usage'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-dnssec-keysigning-rsasha1
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dns/gcloud-dnssec-keysigning-rsasha1.yaml
biupoc_url: https://poc.biu.life/ti/eYt7yFNV8AG7SDsr8Wj4rWEh5b-e5qBfsUdfdQzy-bDL3PH6BPWtEBCu9dXyexF7sXK7o9e43cLY1tIbb_PhagM4orBlG1TTEsFujLmAKuGcDnzM0EYR5MvFW5gLx_aOU8kB
references:
- https://www.binadox.com/blog/binadox-article-dns-sec-zone-signing-algorithm-in-use/
- https://datatracker.ietf.org/doc/rfc9905/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:5850a556c56593ee77e8f41828364db4
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudDNS/dns-sec-key-signing-algorithm-in-use.html
- https://datatracker.ietf.org/doc/draft-ietf-dnsop-must-not-sha1/09/
- https://docs.cloud.google.com/security-command-center/docs/compliance-manager-cloud-controls
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dns/gcloud-dnssec-keysigning-rsasha1.yaml
- https://www.binadox.com/blog/binadox-article-dns-sec-key-signing-algorithm-in-use/
- https://research.google/pubs/rfc-9905-deprecating-the-use-of-sha-1-in-dnssec-signature-algorithms/
---

# gcloud-dnssec-keysigning-rsasha1: DNSSEC RSASHA1 Algorithm Deprecated Usage

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eYt7yFNV8AG7SDsr8Wj4rWEh5b-e5qBfsUdfdQzy-bDL3PH6BPWtEBCu9dXyexF7sXK7o9e43cLY1tIbb_PhagM4orBlG1TTEsFujLmAKuGcDnzM0EYR5MvFW5gLx_aOU8kB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-dnssec-keysigning-rsasha1
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Domain Name System Security Extensions (DNSSEC) feature is not using the deprecated RSASHA1 algorithm for the Key-Signing Key (KSK) associated with your DNS managed zone file.

## PoC

```yaml
id: gcloud-dnssec-keysigning-rsasha1

info:
  name: DNSSEC RSASHA1 Algorithm Deprecated Usage
  author: princechaddha
  severity: medium
  description: |
    Ensure that Domain Name System Security Extensions (DNSSEC) feature is not using the deprecated RSASHA1 algorithm for the Key-Signing Key (KSK) associated with your DNS managed zone file.
  impact: |
    Using the deprecated RSASHA1 algorithm in DNSSEC configurations can expose DNS infrastructure to vulnerabilities and compromise the integrity and security of DNS data.
  remediation: |
    Update the DNSSEC configuration for each DNS managed zone to use more secure algorithms like RSASHA256 or ECDSAP256SHA256 for the Key-Signing Key (KSK).
  reference:
    - https://cloud.google.com/dns/docs/dnssec-config
  tags: cloud,devops,gcp,gcloud,dns,dnssec,gcp-cloud-config,discovery

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let managedZone of iterate(template.managedZones)){
      set("managedZone", managedZone)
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
      gcloud dns managed-zones list --project $projectId --format="json(name)"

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
      gcloud dns managed-zones describe $managedZone --project $projectId --format="json(dnssecConfig)"

    matchers:
      - type: word
        words:
          - 'rsasha1'

    extractors:
      - type: dsl
        dsl:
          - '"Deprecated RSASHA1 algorithm found in DNS managed zone: " + managedZone + " in Project: " + projectId'
# digest: 4a0a00473045022100f824e7dde9600cd968137f059bb4796dabfa7cc877e9f5de277b66e0312ec234022028c76505257d8f5ad46be0313ef6d52e7f02f5f3dbcc0feb1f2052d7bd6b7a90:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-dnssec-keysigning-rsasha1-dnssec-rsasha1-algorithm-deprecated-usage.yaml`](../../pocs/2025/2025_gcloud-dnssec-keysigning-rsasha1-dnssec-rsasha1-algorithm-deprecated-usage.yaml)


## 参考链接

- https://www.binadox.com/blog/binadox-article-dns-sec-zone-signing-algorithm-in-use/
- https://datatracker.ietf.org/doc/rfc9905/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:5850a556c56593ee77e8f41828364db4
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudDNS/dns-sec-key-signing-algorithm-in-use.html
- https://datatracker.ietf.org/doc/draft-ietf-dnsop-must-not-sha1/09/
- https://docs.cloud.google.com/security-command-center/docs/compliance-manager-cloud-controls
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dns/gcloud-dnssec-keysigning-rsasha1.yaml
- https://www.binadox.com/blog/binadox-article-dns-sec-key-signing-algorithm-in-use/
- https://research.google/pubs/rfc-9905-deprecating-the-use-of-sha-1-in-dnssec-signature-algorithms/
