---
title: 'iam-access-analyzer: IAM Access Analyzer is not Used'
cve: ''
severity: 中危
type: ''
vendor: ''
product: iam-access-analyzer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-access-analyzer.yaml
biupoc_url: https://poc.biu.life/ti/wbK0tjxGE4bHXH6SAIiXt_m0Q1j59Xg8Hs57H9RK6gCJRXdyrAAbLiyMaQTuQNHgJbY3YrI8g0Z-2nK-dZUIPzy5yQ
references:
- https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-create-unused.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-manage-unused.html
- https://aws.amazon.com/blogs/security/iam-access-analyzer-simplifies-inspection-of-unused-access-in-your-organization/
- https://orca.security/resources/blog/iam-access-analyzer-is-not-enabled/
- https://aws.amazon.com/iam/access-analyzer/
- https://www.tenable.com/blog/unused-access-analyzer-a-leap-toward-least-privilege-not-the-end-of-the-journey
- https://aws.amazon.com/blogs/security/customize-the-scope-of-iam-access-analyzer-unused-access-analysis/
- https://docs.aws.amazon.com/access-analyzer/latest/APIReference/Welcome.html
---

# iam-access-analyzer: IAM Access Analyzer is not Used

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wbK0tjxGE4bHXH6SAIiXt_m0Q1j59Xg8Hs57H9RK6gCJRXdyrAAbLiyMaQTuQNHgJbY3YrI8g0Z-2nK-dZUIPzy5yQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：iam-access-analyzer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Amazon IAM Access Analyzer is active for identifying unsolicited access risks in AWS resources

## PoC

```yaml
id: iam-access-analyzer
info:
  name: IAM Access Analyzer is not Used
  author: princechaddha
  severity: medium
  description: |
    Checks if Amazon IAM Access Analyzer is active for identifying unsolicited access risks in AWS resources
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/accessanalyzer/list-analyzers.html
  tags: cloud,devops,aws,amazon,iam,aws-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws accessanalyzer list-analyzers --query 'analyzers[*].arn'

    matchers:
      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - '"IAM Access Analyzer is not Used in your AWS account"'
# digest: 490a0046304402205548643793bb1c98150ed51f736af1d7cfa1896b5559a065d3478fb7d2c0970d02207708d8a87d7b61b9cde80ed19617a952a1dba2f70343dfb553b09cfc0e1652ed:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iam-access-analyzer-iam-access-analyzer-is-not-used.yaml`](../../pocs/2025/2025_iam-access-analyzer-iam-access-analyzer-is-not-used.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-access-analyzer.yaml
- https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-create-unused.html
- https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-manage-unused.html
- https://aws.amazon.com/blogs/security/iam-access-analyzer-simplifies-inspection-of-unused-access-in-your-organization/
- https://orca.security/resources/blog/iam-access-analyzer-is-not-enabled/
- https://aws.amazon.com/iam/access-analyzer/
- https://www.tenable.com/blog/unused-access-analyzer-a-leap-toward-least-privilege-not-the-end-of-the-journey
- https://aws.amazon.com/blogs/security/customize-the-scope-of-iam-access-analyzer-unused-access-analysis/
- https://docs.aws.amazon.com/access-analyzer/latest/APIReference/Welcome.html
