---
title: 'gcloud-exclude-metadata-from-firewall-logging: Exclude Metadata from Firewall Logging'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-exclude-metadata-from-firewall-logging.yaml
biupoc_url: https://poc.biu.life/ti/gQ9HslQrYw7SQgV9EHZ44f2OSZcfYlhJ_lqNif2tC39YL4OBfg6yzv9qqNLVaie94RJ4-zCvFgBFgeiqzw_4O9DILyNwfgyeOHVW7eJIneYzKXSTzACnHmA
references:
- https://www.binadox.com/blog/binadox-article-exclude-firewall-logging-metadata/
- https://docs.cloud.google.com/firewall/docs/manage-firewall-policy-rules-logging
- https://cloud.google.com/blog/products/identity-security/eliminate-firewall-misconfigurations-with-firewall-insights
- https://docs.cloud.google.com/firewall/docs/firewall-policy-log-format
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/
- https://oneuptime.com/blog/post/2026-02-17-how-to-correlate-vpc-flow-logs-with-firewall-rules-logging-for-security-analysis-on-google-cloud/view
---

# gcloud-exclude-metadata-from-firewall-logging: Exclude Metadata from Firewall Logging

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gQ9HslQrYw7SQgV9EHZ44f2OSZcfYlhJ_lqNif2tC39YL4OBfg6yzv9qqNLVaie94RJ4-zCvFgBFgeiqzw_4O9DILyNwfgyeOHVW7eJIneYzKXSTzACnHmA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Virtual Private Cloud (VPC) firewall logging is not configured to include logging metadata to reduce log file size and optimize cloud storage costs. Including metadata in firewall logs can lead to unnecessary storage costs without significant benefits.

## PoC

```yaml
id: gcloud-exclude-metadata-from-firewall-logging

info:
  name: Exclude Metadata from Firewall Logging
  author: princechaddha
  severity: medium
  description: |
    Ensure that Virtual Private Cloud (VPC) firewall logging is not configured to include logging metadata to reduce log file size and optimize cloud storage costs. Including metadata in firewall logs can lead to unnecessary storage costs without significant benefits.
  impact: |
    Including metadata in firewall logging increases log file sizes, leading to higher storage costs and potential inefficiencies in log analysis.
  remediation: |
    Update the VPC firewall logging configuration to exclude metadata from the logs and reduce storage costs while maintaining logging efficiency.
  reference:
    - https://cloud.google.com/vpc/docs/using-firewall-rules-logging
  tags: cloud,devops,gcp,gcloud,google-cloud-vpc,firewall-logging,security,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let network of iterate(template.networks)){
      set("networkName", network)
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
      gcloud compute firewall-rules list --filter="network=$networkName" --sort-by="priority" --format="json(name,disabled,logConfig)"

    matchers:
      - type: word
        words:
          - "enable': True"
          - "INCLUDE_ALL_METADATA"
        condition: and

    extractors:
      - type: dsl
        dsl:
          - '"The firewall rule in network " + networkName + " in project " + projectId + " has logging metadata set to INCLUDE_ALL_METADATA."'
# digest: 4b0a00483046022100c74b93f6dba2a32c541ab110c7f36c696f2abf584d388faf57831ba0bd8d27ad02210091e2c4b608989e3d533446513f85fcbe95955ac8a51be1754136ee5834473ab6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-exclude-metadata-from-firewall-logging-exclude-metadata-from-firewall-logging.yaml`](../../pocs/2025/2025_gcloud-exclude-metadata-from-firewall-logging-exclude-metadata-from-firewall-logging.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-exclude-metadata-from-firewall-logging.yaml
- https://www.binadox.com/blog/binadox-article-exclude-firewall-logging-metadata/
- https://docs.cloud.google.com/firewall/docs/manage-firewall-policy-rules-logging
- https://cloud.google.com/blog/products/identity-security/eliminate-firewall-misconfigurations-with-firewall-insights
- https://docs.cloud.google.com/firewall/docs/firewall-policy-log-format
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/
- https://oneuptime.com/blog/post/2026-02-17-how-to-correlate-vpc-flow-logs-with-firewall-rules-logging-for-security-analysis-on-google-cloud/view
