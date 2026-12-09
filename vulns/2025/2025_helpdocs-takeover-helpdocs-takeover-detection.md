---
title: 'helpdocs-takeover: HelpDocs Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: HelpDocs
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/helpdocs-takeover.yaml
biupoc_url: https://poc.biu.life/ti/a4cVZ1x3_r2XZr_OJjUkQNkB1qc9dd7yQ53-fVQ9fc0CtR37VB7k3lDezfICfH5Xok8tW7_Hoa-pRGoNT-M
references:
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/402
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/helpdocs-takeover.yaml
- https://mygit.osfipin.com/release/152181209
- https://www.scribd.com/document/750003702/nykaa
- https://www.linkedin.com/posts/tahabarhaam_subdomain-takeover-via-helpdocsio-issue-activity-7170441522960617472-ur2E
---

# helpdocs-takeover: HelpDocs Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a4cVZ1x3_r2XZr_OJjUkQNkB1qc9dd7yQ53-fVQ9fc0CtR37VB7k3lDezfICfH5Xok8tW7_Hoa-pRGoNT-M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：HelpDocs
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: helpdocs-takeover

info:
  name: HelpDocs Takeover Detection
  author: philippedelteil
  severity: high
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/402
  metadata:
    max-request: 1
  tags: takeover,helpdocs,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        part: body
        words:
          - "You've tried to access an account/page that does not exist"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a0046304402205a458b6fa0f843805497bf44190cd9066f3e29475971f561014c03f26f70005302202ea4608bf8ef7655a948cc6c9963bd517190cb8e54137129a62096c0f8a93d6c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_helpdocs-takeover-helpdocs-takeover-detection.yaml`](../../pocs/2025/2025_helpdocs-takeover-helpdocs-takeover-detection.yaml)


## 参考链接

- https://github.com/EdOverflow/can-i-take-over-xyz/issues/402
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/helpdocs-takeover.yaml
- https://mygit.osfipin.com/release/152181209
- https://www.scribd.com/document/750003702/nykaa
- https://www.linkedin.com/posts/tahabarhaam_subdomain-takeover-via-helpdocsio-issue-activity-7170441522960617472-ur2E
