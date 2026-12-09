---
title: 'gcloud-check-legacy-networks: Check for Legacy Networks'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-check-legacy-networks
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-check-legacy-networks.yaml
biupoc_url: https://poc.biu.life/ti/KRFP60yatcV5IYblZhgLEqwoeEF1xjdPxf_0AfRC4YUp56hhweYm7wgIEkpHZ-wK9ediSxWpZfiIkMl-aSpFTQ8m0GM
references:
- https://docs.cloud.google.com/vpc/docs/legacy
- https://docs.cloud.google.com/vpc/docs/using-legacy
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/ensure-legacy-networks-do-not-exist-for-a-project
- https://oneuptime.com/blog/post/2026-02-17-how-to-migrate-from-legacy-networks-to-custom-mode-vpc-in-gcp/view
- https://support.icompaas.com/support/solutions/articles/62000233006-3-2-ensure-legacy-networks-do-not-exist-for-older-projects-automated-
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:b536b3976fbe88290e7c35fe26783f46
- https://stackoverflow.com/questions/47716433/migrate-from-legacy-network-in-gce
---

# gcloud-check-legacy-networks: Check for Legacy Networks

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KRFP60yatcV5IYblZhgLEqwoeEF1xjdPxf_0AfRC4YUp56hhweYm7wgIEkpHZ-wK9ediSxWpZfiIkMl-aSpFTQ8m0GM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-check-legacy-networks
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Platform (GCP) projects are not using legacy networks. Legacy networks are no longer recommended for production environments as they do not support advanced networking features. It is strongly advised to use Virtual Private Cloud (VPC) networks instead.

## PoC

```yaml
id: gcloud-check-legacy-networks

info:
  name: Check for Legacy Networks
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Cloud Platform (GCP) projects are not using legacy networks. Legacy networks are no longer recommended for production environments as they do not support advanced networking features. It is strongly advised to use Virtual Private Cloud (VPC) networks instead.
  impact: |
    Using legacy networks limits access to advanced networking features and can hinder scalability and security.
  remediation: |
    Migrate your GCP project from legacy networks to Virtual Private Cloud (VPC) networks to utilize the latest networking capabilities.
  reference:
    - https://cloud.google.com/vpc/docs/vpc
  tags: cloud,devops,gcp,gcloud,vpc,networking,security,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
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
      gcloud compute networks list --project $projectId --format="json(name,subnetMode)"

    matchers:
      - type: word
        words:
          - LEGACY

    extractors:
      - type: dsl
        dsl:
          - '"Legacy network found in project " + projectId + ": " + name'
# digest: 4a0a0047304502205b37ed7fb934be0633b43d63aaf0e30ea40f72b80dbcb5a2a0399b673ed07bc7022100a8c6be38dfb9247f6bdb8b97999ece56031d6b72fee83866949bd9d020b58b86:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-check-legacy-networks-check-for-legacy-networks.yaml`](../../pocs/2025/2025_gcloud-check-legacy-networks-check-for-legacy-networks.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-check-legacy-networks.yaml
- https://docs.cloud.google.com/vpc/docs/legacy
- https://docs.cloud.google.com/vpc/docs/using-legacy
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/ensure-legacy-networks-do-not-exist-for-a-project
- https://oneuptime.com/blog/post/2026-02-17-how-to-migrate-from-legacy-networks-to-custom-mode-vpc-in-gcp/view
- https://support.icompaas.com/support/solutions/articles/62000233006-3-2-ensure-legacy-networks-do-not-exist-for-older-projects-automated-
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:b536b3976fbe88290e7c35fe26783f46
- https://stackoverflow.com/questions/47716433/migrate-from-legacy-network-in-gce
