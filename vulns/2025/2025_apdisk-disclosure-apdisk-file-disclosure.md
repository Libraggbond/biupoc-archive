---
title: 'apdisk-disclosure: Apdisk - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Apdisk
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/apdisk-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/de_6LzoPODUrGG12Wu2U4kihbUQurNkWDzmGQicenxLHLxlRUEhXBOh7wKQ2kc0BWl40Xw1L-Q
references:
- https://s4e.io/tools/apdisk-file-disclosure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
---

# apdisk-disclosure: Apdisk - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/de_6LzoPODUrGG12Wu2U4kihbUQurNkWDzmGQicenxLHLxlRUEhXBOh7wKQ2kc0BWl40Xw1L-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Apdisk
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apdisk internal file is exposed.

## PoC

```yaml
id: apdisk-disclosure

info:
  name: Apdisk - File Disclosure
  author: DhiyaneshDk
  severity: low
  description: Apdisk internal file is exposed.
  reference:
    - https://discussions.apple.com/thread/250354761
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Apdisk"
  tags: exposure,files,apdisk,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.apdisk"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<plist version="
          - "<key>"
          - "<string>"
        condition: and

      - type: word
        part: header
        words:
          - "text/xml"
# digest: 4a0a0047304502204e6ee29e6fe6d09a5077b1deab456d7595a7d705a19384230b8918f079c280f3022100c1412c1ad588a87e1f31f7b77959a60fca9b192781f47613074f355810eede3e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apdisk-disclosure-apdisk-file-disclosure.yaml`](../../pocs/2025/2025_apdisk-disclosure-apdisk-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/apdisk-disclosure.yaml
- https://s4e.io/tools/apdisk-file-disclosure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
