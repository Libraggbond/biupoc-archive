---
title: 'cloudtrail-dup-logs: CloudTrail Duplicate Log Avoidance'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudTrail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-dup-logs.yaml
biupoc_url: https://poc.biu.life/ti/aEFgTFinEqksZrStGYwFbKDDg-aRYMjEsTwJaLnRTPbl39z-jLnRBS6r6WdAQC5AIyeq-qjwPh5XPKhG5MNRmHwnrZL8zAlBpbA
references:
- https://kaloscloud.io/knowledgebase/aws/Avoid_Duplicate_Entries_in_Amazon_CloudTrail_Logs
- https://www.binadox.com/blog/binadox-article-avoid-duplicate-entries-in-amazon-cloudtrail-logs/
- https://repost.aws/knowledge-center/remove-duplicate-cloudtrail-events
- https://cloudfix.com/blog/reduce-aws-cloudtrail-costs-by-de-duplicating-trails/
- https://cloudfix.com/blog/feature-cloudtrail-delete-duplicate-trail/
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-copy-trail-to-lake.html
- https://aws.amazon.com/cloudtrail/faqs/
- https://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
- https://mygit.osfipin.com/release/152181209
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
---

# cloudtrail-dup-logs: CloudTrail Duplicate Log Avoidance

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aEFgTFinEqksZrStGYwFbKDDg-aRYMjEsTwJaLnRTPbl39z-jLnRBS6r6WdAQC5AIyeq-qjwPh5XPKhG5MNRmHwnrZL8zAlBpbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudTrail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure CloudTrail logging is configured to prevent duplicate recording of global service events across multiple trails.

## PoC

```yaml
id: cloudtrail-dup-logs
info:
  name: CloudTrail Duplicate Log Avoidance
  author: princechaddha
  severity: medium
  description: |
    Ensure CloudTrail logging is configured to prevent duplicate recording of global service events across multiple trails.
  impact: |
    Duplicate log entries can lead to increased storage costs and complicate log analysis and anomaly detection efforts.
  remediation: |
    Configure only one multi-region trail to log global service events and disable global service logging for all other trails.
  reference:
    - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-find-log-files.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,cloudtrail,aws-cloud-config
variables:
  region: "ap-south-1"

flow: |
  code(1)
  for(let CloudTrail of iterate(template.cloudtrailname)){
    set("trail", CloudTrail)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws cloudtrail list-trails --region $region --query 'Trails[*].Name' --output json

    extractors:
      - type: json
        name: cloudtrailname
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws cloudtrail describe-trails --region $region --trail-name-list $trail --query 'trailList[*].IncludeGlobalServiceEvents' --output json

    matchers:
      - type: word
        words:
          - "true"

    extractors:
      - type: dsl
        dsl:
          - '"Ensure only one trail in Amazon CloudTrail is configured for global service events to avoid duplicates: " + trail'
# digest: 4b0a00483046022100d1139235f7eab3bb93560b30c88ceda4eb8fa8c658cc821693198e7640bea17902210086106d9e04a589f3e46bbfa41593f4a8979c3af2fe342e2842e20a6ee03a35aa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudtrail-dup-logs-cloudtrail-duplicate-log-avoidance.yaml`](../../pocs/2025/2025_cloudtrail-dup-logs-cloudtrail-duplicate-log-avoidance.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-dup-logs.yaml
- https://kaloscloud.io/knowledgebase/aws/Avoid_Duplicate_Entries_in_Amazon_CloudTrail_Logs
- https://www.binadox.com/blog/binadox-article-avoid-duplicate-entries-in-amazon-cloudtrail-logs/
- https://repost.aws/knowledge-center/remove-duplicate-cloudtrail-events
- https://cloudfix.com/blog/reduce-aws-cloudtrail-costs-by-de-duplicating-trails/
- https://cloudfix.com/blog/feature-cloudtrail-delete-duplicate-trail/
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-copy-trail-to-lake.html
- https://aws.amazon.com/cloudtrail/faqs/
- https://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
- https://mygit.osfipin.com/release/152181209
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
