---
title: 'gcloud-default-vpc-in-use: Default VPC Network In Use'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud default vpc in use
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-default-vpc-in-use.yaml
biupoc_url: https://poc.biu.life/ti/2efagcqN0S_R_b8yDD4QakiA4zIpNZABLXQcHkSr-2qnNvTwIu0Tp4Z03iptEbD65pxI1-5Cp42lpgzq9CHDf9gbvTWiqyHAfw
references:
- https://www.binadox.com/blog/binadox-article-default-vpc-in-use/
- https://docs.trendmicro.com/en-us/documentation/article/trend-micro-cloud-one-main-new-rule-enforces-avoidance-of-def
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/default-vpc-in-use.html
- https://www.linkedin.com/pulse/best-practice-rules-gcp-vertex-ai-atul-yadav-9to1e
- https://docs.cloud.google.com/vpc/docs/vpc
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/
- https://gricha07.medium.com/not-so-secure-default-setup-of-google-cloud-platform-60e0b1044e0d
- https://discuss.google.dev/t/unable-to-delete-default-vpc/192890
- https://cloud.google.com/vpc/docs/create-modify-vpc-networks
---

# gcloud-default-vpc-in-use: Default VPC Network In Use

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2efagcqN0S_R_b8yDD4QakiA4zIpNZABLXQcHkSr-2qnNvTwIu0Tp4Z03iptEbD65pxI1-5Cp42lpgzq9CHDf9gbvTWiqyHAfw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud default vpc in use
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Platform (GCP) projects are not using the default Virtual Private Cloud (VPC) network. Using the default VPC network does not adhere to security best practices and may not meet specific networking requirements.

## PoC

```yaml
id: gcloud-default-vpc-in-use

info:
  name: Default VPC Network In Use
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Cloud Platform (GCP) projects are not using the default Virtual Private Cloud (VPC) network. Using the default VPC network does not adhere to security best practices and may not meet specific networking requirements.
  impact: |
    Using the default VPC network can expose your infrastructure to security risks due to overly permissive rules and configurations.
  remediation: |
    Delete the default VPC network and create custom VPC networks with tailored configurations to meet your organization's security and networking requirements.
  reference:
    - https://cloud.google.com/vpc/docs/vpc
  tags: cloud,devops,gcp,gcloud,google-cloud-vpc,networking,security,gcp-cloud-config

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
          - ".[].projectId"

  - engine:
      - sh
      - bash
    source: |
      gcloud compute networks list --project $projectId --format="json(name)"

    matchers:
      - type: word
        part: body
        words:
          - '"name": "default"'

    extractors:
      - type: dsl
        dsl:
          - '"The default VPC network is in use in project " + projectId'
# digest: 4a0a00473045022100dac56d5c0cf82c13d6b7d4b2556aea94ece44bd1ee3fa9dea355cfee33296539022035233a06905e636e15a23dae37054a6eef797b37db6da1a9f716fd119562de7c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-default-vpc-in-use-default-vpc-network-in-use.yaml`](../../pocs/2025/2025_gcloud-default-vpc-in-use-default-vpc-network-in-use.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-default-vpc-in-use.yaml
- https://www.binadox.com/blog/binadox-article-default-vpc-in-use/
- https://docs.trendmicro.com/en-us/documentation/article/trend-micro-cloud-one-main-new-rule-enforces-avoidance-of-def
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/default-vpc-in-use.html
- https://www.linkedin.com/pulse/best-practice-rules-gcp-vertex-ai-atul-yadav-9to1e
- https://docs.cloud.google.com/vpc/docs/vpc
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/
- https://gricha07.medium.com/not-so-secure-default-setup-of-google-cloud-platform-60e0b1044e0d
- https://discuss.google.dev/t/unable-to-delete-default-vpc/192890
- https://cloud.google.com/vpc/docs/create-modify-vpc-networks
