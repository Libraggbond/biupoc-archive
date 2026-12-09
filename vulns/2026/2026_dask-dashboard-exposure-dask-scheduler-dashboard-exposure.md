---
title: 'dask-dashboard-exposure: Dask Scheduler Dashboard - Exposure'
cve: ''
severity: 中危
type: ''
vendor: dask
product: distributed
published: '2026-12-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dask-dashboard-exposure.yaml
biupoc_url: https://poc.biu.life/ti/aAipjlcfEQR92BQhbL04Hd5IcBEJ40xXLVVtIdhMC9H5oTYtWnc8QGvnPJfwdra8U6EWee9nglh0-gj9qNPGWoQeGY-Xpjs
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dask-dashboard-exposure.yaml
---

# dask-dashboard-exposure: Dask Scheduler Dashboard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aAipjlcfEQR92BQhbL04Hd5IcBEJ40xXLVVtIdhMC9H5oTYtWnc8QGvnPJfwdra8U6EWee9nglh0-gj9qNPGWoQeGY-Xpjs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：distributed
- **收录日期**：2026-12-08
- **PoC 状态**：Public

## 描述

The Dask distributed scheduler dashboard is exposed without authentication. It discloses the scheduler address, worker hosts, resources, task details and logs, and usually indicates that the Dask scheduler itself is reachable, which accepts tasks from any client by design.

## PoC

```yaml
id: dask-dashboard-exposure

info:
  name: Dask Scheduler Dashboard - Exposure
  author: franco944796
  severity: medium
  description: |
    The Dask distributed scheduler dashboard is exposed without authentication. It discloses the scheduler address, worker hosts, resources, task details and logs, and usually indicates that the Dask scheduler itself is reachable, which accepts tasks from any client by design.
  reference:
    - https://distributed.dask.org/en/stable/http_services.html
    - https://distributed.dask.org/en/latest/limitations.html
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    vendor: dask
    product: distributed
    fofa-query: title="Dask Diagnostic UI"
  tags: dask,dashboard,exposure,misconfig,unauth

http:
  - raw:
      - |
        GET /json/identity.json HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "json")'
          - 'contains_all(body, "\"type\": \"Scheduler\"", "\"id\": \"Scheduler-", "\"services\"")'
        condition: and

    extractors:
      - type: json
        part: body
        json:
          - '.address'
# digest: 4a0a004730450220765a05c7f05585fba58ff1b0bed5cde17dc31afcbe388d0344f7db7657a90932022100cc4ee840f949ff53fd0fddaff5c3b362c8beda723136753ded0b0942930c83b7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_dask-dashboard-exposure-dask-scheduler-dashboard-exposure.yaml`](../../pocs/2026/2026_dask-dashboard-exposure-dask-scheduler-dashboard-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dask-dashboard-exposure.yaml
