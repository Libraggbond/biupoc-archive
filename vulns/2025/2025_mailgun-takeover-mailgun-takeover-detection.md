---
title: 'mailgun-takeover: Mailgun Takeover Detection'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Mailgun
published: '2025-11-07'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/mailgun-takeover.yaml
biupoc_url: https://poc.biu.life/ti/naGfytLd1x-FFe8oqpgyui9aVd2NQTyEOD8OTwzvv6sMhbnB-Np8eE5O1EnLoOwTARl_bJJihIO0CA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/mailgun-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/13900
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/451
- https://aimasterprompt.medium.com/subdomain-takeover-on-mailgun-org-7d52ee2165e0
- https://www.redpacketsecurity.com/hackerone-bugbounty-disclosure-mailgun-subdomain-takeover-zacian/
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.3.2
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/393
- https://www.reddit.com/r/bugbounty/comments/1rqhlpi/potential_subdomain_takeover_with_cname_pointing/
- https://hackerone.com/reports/2270082
- https://infosecwriteups.com/mx-takeovers-automated-subdomain-takeover-64e658fc4fb7
---

# mailgun-takeover: Mailgun Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/naGfytLd1x-FFe8oqpgyui9aVd2NQTyEOD8OTwzvv6sMhbnB-Np8eE5O1EnLoOwTARl_bJJihIO0CA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Mailgun
- **收录日期**：2025-11-07
- **PoC 状态**：Public

## 描述

Detects potential domain takeover vulnerabilities associated with Mailgun by checking for specific CNAME records.

## PoC

```yaml
id: mailgun-takeover

info:
  name: Mailgun Takeover Detection
  author: ProjectDiscoveryAI
  severity: medium
  description: |
    Detects potential domain takeover vulnerabilities associated with Mailgun by checking for specific CNAME records.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/451
    - https://aimasterprompt.medium.com/subdomain-takeover-on-mailgun-org-7d52ee2165e0
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:L/A:N
    cvss-score: 7.2
    cwe-id: CWE-404
  metadata:
    max-request: 1
  tags: dns,takeover,mailgun,discovery

http:
  - method: GET
    path:
      - "{{Hostname}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: status
        status:
          - 404

      - type: word
        part: cname
        words:
          - "mailgun.org"

    extractors:
      - type: dsl
        name: cname
        dsl:
          - resolve(Hostname, 'cname')
        internal: true
# digest: 4a0a00473045022100a8a9aa3b216d5b660485bf9564486f24ebefd9ec151ef1b2be45ad572f2892bd0220378893857c31bb30e0f05d44ac133b1b88dc28e3414b01a6a4fec9b3db226257:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mailgun-takeover-mailgun-takeover-detection.yaml`](../../pocs/2025/2025_mailgun-takeover-mailgun-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/mailgun-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/13900
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/451
- https://aimasterprompt.medium.com/subdomain-takeover-on-mailgun-org-7d52ee2165e0
- https://www.redpacketsecurity.com/hackerone-bugbounty-disclosure-mailgun-subdomain-takeover-zacian/
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.3.2
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/393
- https://www.reddit.com/r/bugbounty/comments/1rqhlpi/potential_subdomain_takeover_with_cname_pointing/
- https://hackerone.com/reports/2270082
- https://infosecwriteups.com/mx-takeovers-automated-subdomain-takeover-64e658fc4fb7
