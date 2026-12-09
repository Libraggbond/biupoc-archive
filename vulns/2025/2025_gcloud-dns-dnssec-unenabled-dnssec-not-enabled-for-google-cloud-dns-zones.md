---
title: 'gcloud-dns-dnssec-unenabled: DNSSEC Not Enabled for Google Cloud DNS Zones'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Google Cloud DNS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dns/gcloud-dns-dnssec-unenabled.yaml
biupoc_url: https://poc.biu.life/ti/SuOjspwixy4ymGI8H6HkbHnCA8X6M9y6-O2lj-WkW7qsRSE2mQput2fd8auzJ4dJtbnGhraMJhSBmkzCP5H_gRJ1Lk_lqPDpr9LiFH-r2IfUGDoRy4vn
references:
- https://docs.cloud.google.com/dns/docs/dnssec-config
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudDNS/enable-dns-sec.html
- https://oneuptime.com/blog/post/2026-01-15-dnssec-google-cloud-dns/view
- https://docs.cloud.google.com/dns/docs/dnssec
- https://orca.security/resources/blog/dnssec-is-disabled-for-cloud-dns/
- https://www.binadox.com/blog/binadox-article-enable-dns-sec/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-5
---

# gcloud-dns-dnssec-unenabled: DNSSEC Not Enabled for Google Cloud DNS Zones

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SuOjspwixy4ymGI8H6HkbHnCA8X6M9y6-O2lj-WkW7qsRSE2mQput2fd8auzJ4dJtbnGhraMJhSBmkzCP5H_gRJ1Lk_lqPDpr9LiFH-r2IfUGDoRy4vn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Google Cloud DNS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that DNSSEC security feature is enabled for all your Google Cloud DNS managed zones in order to protect your domains against spoofing and cache poisoning attacks. By default, DNSSEC is not enabled for Google Cloud public DNS managed zones.

## PoC

```yaml
id: gcloud-dns-dnssec-unenabled

info:
  name: DNSSEC Not Enabled for Google Cloud DNS Zones
  author: princechaddha
  severity: medium
  description: |
    Ensure that DNSSEC security feature is enabled for all your Google Cloud DNS managed zones in order to protect your domains against spoofing and cache poisoning attacks. By default, DNSSEC is not enabled for Google Cloud public DNS managed zones.
  impact: |
    Not enabling DNSSEC for DNS zones can increase the risk of DNS spoofing and cache poisoning, compromising the security of domain resolutions.
  remediation: |
    Enable DNSSEC for each Google Cloud DNS managed zone through the Google Cloud Console or using the `gcloud dns managed-zones update` command with the `--dnssec-state=on` flag.
  reference:
    - https://cloud.google.com/dns/docs/dnssec
  tags: cloud,devops,gcp,gcloud,dns,gcp-cloud-config,discovery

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
      gcloud dns managed-zones describe $managedZoneName --project $projectId --format="json(dnssecConfig.state)"

    matchers:
      - type: word
        words:
          - 'off'

    extractors:
      - type: dsl
        dsl:
          - '"DNSSEC not enabled for Managed Zone: " + managedZoneName + " in Project: " + projectId'
# digest: 4a0a004730450220216452864fd498a37ca7126a7ac05c8ed4ef12e0ac61c64859e224448acedd6e022100a55e457f728bd9ecc9c5827ef7ae05c82e881f7b30df22fb18edd2b3c231a9d6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-dns-dnssec-unenabled-dnssec-not-enabled-for-google-cloud-dns-zones.yaml`](../../pocs/2025/2025_gcloud-dns-dnssec-unenabled-dnssec-not-enabled-for-google-cloud-dns-zones.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dns/gcloud-dns-dnssec-unenabled.yaml
- https://docs.cloud.google.com/dns/docs/dnssec-config
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudDNS/enable-dns-sec.html
- https://oneuptime.com/blog/post/2026-01-15-dnssec-google-cloud-dns/view
- https://docs.cloud.google.com/dns/docs/dnssec
- https://orca.security/resources/blog/dnssec-is-disabled-for-cloud-dns/
- https://www.binadox.com/blog/binadox-article-enable-dns-sec/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-5
