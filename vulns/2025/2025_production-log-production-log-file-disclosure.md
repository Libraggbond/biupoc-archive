---
title: 'production-log: Production Log File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: production-log
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/production-log.yaml
biupoc_url: https://poc.biu.life/ti/VkhvyT3Zb8HVeVk0tjEYosLxANK60zK8vK5fGoAhPdOD9RhjFNwV2KeW1JC-CqBOXzTbwDn-PYpHrm9TcO0
references:
- https://www.scribd.com/document/750003702/nykaa
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://probely.com/vulnerabilities/log-file-disclosure/
- https://cwe.mitre.org/data/definitions/532.html
- https://portswigger.net/web-security/information-disclosure
---

# production-log: Production Log File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VkhvyT3Zb8HVeVk0tjEYosLxANK60zK8vK5fGoAhPdOD9RhjFNwV2KeW1JC-CqBOXzTbwDn-PYpHrm9TcO0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：production-log
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Production log file was exposed.

## PoC

```yaml
id: production-log

info:
  name: Production Log File Disclosure
  author: geeknik
  severity: low
  description: Production log file was exposed.
  metadata:
    verified: true
    max-request: 3
    github-query: filename:production.log Connecting to database specified by database.yml
  tags: exposure,files,logs,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/log/production.log'
      - '{{BaseURL}}/logs/production.log'
      - '{{BaseURL}}/production.log'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Connecting to database specified by database.yml'

      - type: word
        part: header
        words:
          - 'text/html'
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a09bf73323056de07390be1e34a353b40a86b2a03a86f2799a40ae0fe5e9cf350220412dab6d06a8521fa14aa6531ca92ba4a6fcc6b84434c89bda9424ffe66d3a91:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_production-log-production-log-file-disclosure.yaml`](../../pocs/2025/2025_production-log-production-log-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/production-log.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://probely.com/vulnerabilities/log-file-disclosure/
- https://cwe.mitre.org/data/definitions/532.html
- https://portswigger.net/web-security/information-disclosure
