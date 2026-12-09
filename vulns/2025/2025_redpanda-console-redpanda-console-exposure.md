---
title: 'redpanda-console: Redpanda Console - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Redpanda Console
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/redpanda-console.yaml
biupoc_url: https://poc.biu.life/ti/eJTW2VKjgamuRuGoI6ZFVmcQnjK1y55hidTtuM7QqgTmxQXO__nNyQTXhZ3m2_OlHDF3YkOncNj2JF8
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/redpanda-console.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/projectdiscovery/nuclei-templates
---

# redpanda-console: Redpanda Console - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eJTW2VKjgamuRuGoI6ZFVmcQnjK1y55hidTtuM7QqgTmxQXO__nNyQTXhZ3m2_OlHDF3YkOncNj2JF8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Redpanda Console
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthorized access to the Redpanda Console could allow attackers to view or manipulate streaming data, monitor clusters, or access configuration information, leading to potential data leaks or service disruption.

## PoC

```yaml
id: redpanda-console

info:
  name: Redpanda Console - Exposure
  author: kh4sh3i
  severity: medium
  description: |
    Unauthorized access to the Redpanda Console could allow attackers to view or manipulate streaming data, monitor clusters, or access configuration information, leading to potential data leaks or service disruption.
  impact: |
    Exposing the Redpanda Console to the public can result in unauthorized access, leading to data leaks, misconfigurations, or even denial of service attacks on the streaming infrastructure.
  reference:
    - https://github.com/redpanda-data/console
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Redpanda Console"
  tags: misconfig,redpanda,console,streaming,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/overview"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Redpanda Console"

      - type: status
        status:
          - 200
# digest: 490a0046304402206a094103816ffb8689da80c22021ebf8174b5134bee55d6c2bebc31e134b5cd702207d54708388e86bc6706455fa0d180f5548aa1c9aee1aead8a219d43e2c3e8a6a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_redpanda-console-redpanda-console-exposure.yaml`](../../pocs/2025/2025_redpanda-console-redpanda-console-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/redpanda-console.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/projectdiscovery/nuclei-templates
