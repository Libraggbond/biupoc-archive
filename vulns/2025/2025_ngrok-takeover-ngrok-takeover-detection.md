---
title: 'ngrok-takeover: Ngrok Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Ngrok Takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/ngrok-takeover.yaml
biupoc_url: https://poc.biu.life/ti/08lWEW3jc6K5jPaT1LlFU8IZClbmplVAIGmqritgQj21nnGXhJZmPzhUQeJWezEwB7i2aEWYags
references:
- https://github.com/ping-0day/templates/blob/main/ngrok-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/ngrok-takeover.yaml
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://pare.sh/blog/subdomain-takeover-on-ngrok-now-fixed-by-ngrok/
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/92
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/85
- https://smaranchand.com.np/2021/04/subdomain-takeover-via-dangling-ngrok-dns-record/
---

# ngrok-takeover: Ngrok Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/08lWEW3jc6K5jPaT1LlFU8IZClbmplVAIGmqritgQj21nnGXhJZmPzhUQeJWezEwB7i2aEWYags) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Ngrok Takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ngrok takeover was detected.

## PoC

```yaml
id: ngrok-takeover

info:
  name: Ngrok Takeover Detection
  author: pdteam
  severity: high
  description: Ngrok takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/92
  metadata:
    max-request: 1
  tags: takeover,ngrok,vuln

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
        words:
          - ngrok.io not found
          - Tunnel *.ngrok.io not found

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100af7e211c623e78f99a965349bc02aa60eef0c7418f72debd7c3cffda3aff0ee30220349c1503f89c6626b6e87f9cede476e5cd7403219f4dc2f43777a6f731734e12:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ngrok-takeover-ngrok-takeover-detection.yaml`](../../pocs/2025/2025_ngrok-takeover-ngrok-takeover-detection.yaml)


## 参考链接

- https://github.com/ping-0day/templates/blob/main/ngrok-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/ngrok-takeover.yaml
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://pare.sh/blog/subdomain-takeover-on-ngrok-now-fixed-by-ngrok/
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/92
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/85
- https://smaranchand.com.np/2021/04/subdomain-takeover-via-dangling-ngrok-dns-record/
