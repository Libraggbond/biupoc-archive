---
title: 'event-debug-server-status: Event Debug Server Status'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Event Debug
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/event-debug-server-status.yaml
biupoc_url: https://poc.biu.life/ti/zYXV6SAqNMor0ZqN6Gz88jrGhVj9DgOUBe7Od4JALakteHD2svSs4TUBra7EngjPPOYNAMlRJd_-Dh_D3R4s9mI
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/event-debug-server-status.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/event-debug-server-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.1.1
---

# event-debug-server-status: Event Debug Server Status

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zYXV6SAqNMor0ZqN6Gz88jrGhVj9DgOUBe7Od4JALakteHD2svSs4TUBra7EngjPPOYNAMlRJd_-Dh_D3R4s9mI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Event Debug
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposes server status,logs and internal information.

## PoC

```yaml
id: event-debug-server-status

info:
  name: Event Debug Server Status
  author: pussycat0x
  severity: low
  description: Exposes server status,logs and internal information.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Event Debug Server"
  tags: event,exposure,debug,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<h1>Event Debug Server Status</h1>'

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - 'Version: <tt>([0-9.]+)'
# digest: 490a0046304402202c3c88f8910c4f1566596076f75cc636879ffb6e0b2fc5181be0904584e4706602204efd4c08274332870a5ac054b0ae5f8998377c2fba145bcd538f98740de04448:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_event-debug-server-status-event-debug-server-status.yaml`](../../pocs/2025/2025_event-debug-server-status-event-debug-server-status.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/event-debug-server-status.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/event-debug-server-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.1.1
