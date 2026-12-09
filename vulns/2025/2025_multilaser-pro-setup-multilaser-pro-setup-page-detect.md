---
title: 'multilaser-pro-setup: Multilaser Pro Setup Page - Detect'
cve: ''
severity: 高危
type: ''
vendor: multilaser
product: multilaser pro setup
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/multilaser-pro-setup.yaml
biupoc_url: https://poc.biu.life/ti/k-dP-YdRJjxQZxW66YXJzOOW1ZJFNivZlS9C__JVLX_D_1xORP0fYoDe8oY2EeuN4BMUjgIgnw5EzkQwVwUd8KDHUdP8QQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/multilaser-pro-setup.yaml
---

# multilaser-pro-setup: Multilaser Pro Setup Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k-dP-YdRJjxQZxW66YXJzOOW1ZJFNivZlS9C__JVLX_D_1xORP0fYoDe8oY2EeuN4BMUjgIgnw5EzkQwVwUd8KDHUdP8QQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：multilaser pro setup
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This allows the user to access quick setup settings and configuration page through /wizard.htm.

## PoC

```yaml
id: multilaser-pro-setup

info:
  name: Multilaser Pro Setup Page - Detect
  author: ritikchaddha
  severity: high
  description: This allows the user to access quick setup settings and configuration page through /wizard.htm.
  classification:
    cpe: cpe:2.3:o:multilaser:ac1200_re018_firmware:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: multilaser
    product: ac1200_re018_firmware
    shodan-query: title:"Setup Wizard" http.favicon.hash:2055322029
  tags: misconfig,multilaser,setup,config,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/wizard.htm'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Setup Wizard'
          - 'multilaser.png'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502202deed98ccc1c210c6789abab32eded9c3b9b8c6445db0f41e5157cee07d8f848022100fd9ba5f19f3e01f8ae1980cb805c56f6c686b7af9d9fc30bccac143b121559ea:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_multilaser-pro-setup-multilaser-pro-setup-page-detect.yaml`](../../pocs/2025/2025_multilaser-pro-setup-multilaser-pro-setup-page-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/multilaser-pro-setup.yaml
