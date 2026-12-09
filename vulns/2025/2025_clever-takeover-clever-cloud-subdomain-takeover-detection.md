---
title: 'clever-takeover: Clever Cloud - Subdomain Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Clever Cloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/clever-takeover.yaml
biupoc_url: https://poc.biu.life/ti/kXl1myJUl9XwmfYqLANkKFufAR7I4utwUZC5nYbgYSlEE4HepbZNLW0wEkXxHy8MbA6q9wBUPvKKpsHQDNVQgaf_015CRUZbow
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/clever-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/8697
- https://supras.io/new-subdomain-takeover-case-clever-cloud/
---

# clever-takeover: Clever Cloud - Subdomain Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kXl1myJUl9XwmfYqLANkKFufAR7I4utwUZC5nYbgYSlEE4HepbZNLW0wEkXxHy8MbA6q9wBUPvKKpsHQDNVQgaf_015CRUZbow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Clever Cloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Clever Cloud subdomain takeover was detected.

## PoC

```yaml
id: clever-takeover

info:
  name: Clever Cloud - Subdomain Takeover Detection
  author: supr4s
  severity: high
  description: Clever Cloud subdomain takeover was detected.
  reference:
    - https://supras.io/new-subdomain-takeover-case-clever-cloud/
  metadata:
    max-request: 1
  tags: takeover,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        part: body
        words:
          - "The application you're trying to access doesn't seem to exist"
          - "support@clever-cloud.com"
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a0046304402200404100de2f54bdb59eddba2228c1a081bad673deb878839e2df165ac7ba30a402200d32301b5c8faa13849df2096f6568f6267f43270da3e912c54be4111a3771e1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_clever-takeover-clever-cloud-subdomain-takeover-detection.yaml`](../../pocs/2025/2025_clever-takeover-clever-cloud-subdomain-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/clever-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/8697
- https://supras.io/new-subdomain-takeover-case-clever-cloud/
