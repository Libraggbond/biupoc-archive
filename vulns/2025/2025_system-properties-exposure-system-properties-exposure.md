---
title: 'system-properties-exposure: System Properties Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: system properties exposure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/system-properties-exposure.yaml
biupoc_url: https://poc.biu.life/ti/HFzNl86HEy-XhgjcljAyQI6XYRaPbUCZl17Scn6DCWDDTGQYD59hZTS3uRcYrRXuUqUG73WLU-MvZEEcJ6I
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/system-properties-exposure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.8
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
---

# system-properties-exposure: System Properties Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HFzNl86HEy-XhgjcljAyQI6XYRaPbUCZl17Scn6DCWDDTGQYD59hZTS3uRcYrRXuUqUG73WLU-MvZEEcJ6I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：system properties exposure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

System Properties is exposed.

## PoC

```yaml
id: system-properties-exposure

info:
  name: System Properties Exposure
  author: DhiyaneshDk
  severity: low
  description: System Properties is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"System Properties"
  tags: misconfig,system,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "System Properties:"
          - "Environment Variables:"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220715e7fc08a20693b0fcc3cbfd1f579418ff8c83ab0a548fb4c7d1a88297b1813022100f24a51fc5c2a11cfaf4594c771504f2410448b45c0d9331adf5bd3ad49501f83:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_system-properties-exposure-system-properties-exposure.yaml`](../../pocs/2025/2025_system-properties-exposure-system-properties-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/system-properties-exposure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.8
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
