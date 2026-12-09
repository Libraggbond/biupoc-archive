---
title: 'sprintful-takeover: Sprintful Takeover'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Sprintful Takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/sprintful-takeover.yaml
biupoc_url: https://poc.biu.life/ti/lNQ73KKwCv2PO9P5AxMoUkWGfkVwhymLLk1qjgIi4hvMw409f7lUqEh09IFAXG1J4a0
references:
- https://github.com/projectdiscovery/nuclei-templates/issues/1768
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/sprintful-takeover.yaml
- https://sprintful.com/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.7
- https://github.com/ping-0day/templates/blob/main/sprintful-takeover.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/Stratus-Security/Subdominator
- https://sprintful.com/blog
---

# sprintful-takeover: Sprintful Takeover

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lNQ73KKwCv2PO9P5AxMoUkWGfkVwhymLLk1qjgIi4hvMw409f7lUqEh09IFAXG1J4a0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Sprintful Takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Sprintful takeover was detected.

## PoC

```yaml
id: sprintful-takeover

info:
  name: Sprintful Takeover
  author: Mhdsamx
  severity: high
  description: Sprintful takeover was detected.
  metadata:
    max-request: 1
  tags: takeover,sprintful,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        words:
          - 'The user account associated with this calendar has been deactivated.'
          - 'Please contact the owner of this calendar directly in order to book a meeting.'
          - 'This domain name does not have a default page configured.'
        condition: or

      - type: word
        words:
          - "Sprintful"

      - type: status
        status:
          - 200

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100b70cc7139ba795d5ce4361d6b0e5ebaa6245ef9a57f426a7ddbe2b65fbe6f882022021f4189dc942145a2cf27f16f14c41b960ed46ed60d54b0d68c9b4fcb0a2c771:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sprintful-takeover-sprintful-takeover.yaml`](../../pocs/2025/2025_sprintful-takeover-sprintful-takeover.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/issues/1768
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/sprintful-takeover.yaml
- https://sprintful.com/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.7
- https://github.com/ping-0day/templates/blob/main/sprintful-takeover.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/Stratus-Security/Subdominator
- https://sprintful.com/blog
