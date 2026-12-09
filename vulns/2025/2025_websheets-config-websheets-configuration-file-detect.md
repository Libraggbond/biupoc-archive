---
title: 'websheets-config: Websheets Configuration File - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: websheets
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/websheets-config.yaml
biupoc_url: https://poc.biu.life/ti/sx64Ck3s2lypi5ZI-Xx2TQCYHI3ud-MBY62FFMmefTis5Fqe3xP9LjCUY8OcbReNbY4fh2-UQntTcIpdYuYxol-6kYCp
references:
- https://github.com/geeknik/the-nuclei-templates/blob/main/web-config.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
---

# websheets-config: Websheets Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sx64Ck3s2lypi5ZI-Xx2TQCYHI3ud-MBY62FFMmefTis5Fqe3xP9LjCUY8OcbReNbY4fh2-UQntTcIpdYuYxol-6kYCp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：websheets
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Websheets configuration file was detected.

## PoC

```yaml
id: websheets-config

info:
  name: Websheets Configuration File - Detect
  author: geeknik
  severity: high
  description: Websheets configuration file was detected.
  reference:
    - https://github.com/daveagp/websheets
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 2
  tags: websheets,config,exposure,files,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/ws-config.json'
      - '{{BaseURL}}/ws-config.example.json'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"db-password":'
          - '"db-database":'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204d68e5a05883979f97d0895957da9cd0aa8cd832bde34af46eeb233b9f195265022100b52eca26de44430abccc25b2169e0f87beb696280be9af8678f4c3e8233631e9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_websheets-config-websheets-configuration-file-detect.yaml`](../../pocs/2025/2025_websheets-config-websheets-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/websheets-config.yaml
- https://github.com/geeknik/the-nuclei-templates/blob/main/web-config.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
