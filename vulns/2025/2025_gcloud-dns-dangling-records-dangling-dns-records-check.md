---
title: 'gcloud-dns-dangling-records: Dangling DNS Records Check'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud dns dangling records
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dns/gcloud-dns-dangling-records.yaml
biupoc_url: https://poc.biu.life/ti/xoTSMmkOc5JtxtqYixWZ_QnmIgW9Jd9lyF4SpNCk7yT4b2_8tJqiLSaIeAH-3G-lwq8G_1DPY9o-nDMn3f7rzjqDGwEE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dns/gcloud-dns-dangling-records.yaml
- https://cve.imfht.com/poc_detail/616f649f83894bda61764baf95e1813adb4769f4
- https://trendmicro.com/cloudoneconformity/knowledge-base/gcp/CloudDNS/dangling-dns-records.html
---

# gcloud-dns-dangling-records: Dangling DNS Records Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xoTSMmkOc5JtxtqYixWZ_QnmIgW9Jd9lyF4SpNCk7yT4b2_8tJqiLSaIeAH-3G-lwq8G_1DPY9o-nDMn3f7rzjqDGwEE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud dns dangling records
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that dangling DNS records are removed from your public Cloud DNS zones in order to maintain the integrity and authenticity of your domains/subdomains and to protect against domain hijacking.

## PoC

```yaml
id: gcloud-dns-dangling-records

info:
  name: Dangling DNS Records Check
  author: princechaddha
  severity: high
  description: |
    Ensure that dangling DNS records are removed from your public Cloud DNS zones in order to maintain the integrity and authenticity of your domains/subdomains and to protect against domain hijacking.
  impact: |
    Dangling DNS records can lead to domain hijacking and misrouting of traffic, compromising the security and reliability of your domain infrastructure.
  remediation: |
    Regularly audit your DNS records and associated IP addresses. Remove any DNS records that point to IP addresses no longer reserved under your Google Cloud account.
  reference:
    - https://cloud.google.com/dns/docs
  tags: cloud,devops,gcp,gcloud,dns,gcp-cloud-config,discovery

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let managedZone of iterate(template.managedZones)){
      set("managedZone", managedZone)
      code(3)
      for(let recordSet of iterate(template.recordSets)){
        recordSet = JSON.parse(recordSet)
        set("recordType", recordSet.type)
        set("recordData", recordSet.rrdatas)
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
      gcloud dns record-sets list --zone=$managedZone --format="json(type,rrdatas)"

    extractors:
      - type: json
        name: recordSets
        internal: true
        json:
          - '{type: .type, rrdatas: .rrdatas[]}'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute addresses list --filter "addressType~EXTERNAL" --format="json(name,status,address)"

    matchers:
      - type: word
        words:
          - 'RESERVED'

    extractors:
      - type: dsl
        dsl:
          - '"Dangling DNS Record: Type: " + recordType + " Data: " + recordData + " in Zone: " + managedZone + " of Project: " + projectId'
# digest: 4a0a0047304502204272ac41efa35729e016879c17d50d03f4b6ac55bfb4f8f44988453124e52510022100fa6369224c1eeb6551e2601a926be5495112c2ec965403dd2f0303907a37bfcd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-dns-dangling-records-dangling-dns-records-check.yaml`](../../pocs/2025/2025_gcloud-dns-dangling-records-dangling-dns-records-check.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/dns/gcloud-dns-dangling-records.yaml
- https://cve.imfht.com/poc_detail/616f649f83894bda61764baf95e1813adb4769f4
- https://trendmicro.com/cloudoneconformity/knowledge-base/gcp/CloudDNS/dangling-dns-records.html
