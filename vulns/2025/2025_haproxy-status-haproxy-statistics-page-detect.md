---
title: 'haproxy-status: HAProxy Statistics Page - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: HAProxy
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/haproxy-status.yaml
biupoc_url: https://poc.biu.life/ti/lYIV_yuxGL4QyB7qMnpmM3rMIj65Yut2t8dCSRGORd5UlKpBqisxRd-i7gGKelniTcV3Ydl2O6njwMVOZqUWqrhe8So
references:
- https://www.tenable.com/plugins/nessus/59797
- https://www.haproxy.com/blog/exploring-the-haproxy-stats-page
- https://www.datadoghq.com/blog/how-to-collect-haproxy-metrics/
- https://www.haproxy.com/documentation/haproxy-configuration-tutorials/alerts-and-monitoring/statistics/
- https://www.scribd.com/document/750003702/nykaa
---

# haproxy-status: HAProxy Statistics Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lYIV_yuxGL4QyB7qMnpmM3rMIj65Yut2t8dCSRGORd5UlKpBqisxRd-i7gGKelniTcV3Ydl2O6njwMVOZqUWqrhe8So) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：HAProxy
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

HAProxy statistics page was detected.

## PoC

```yaml
id: haproxy-status

info:
  name: HAProxy Statistics Page - Detect
  author: dhiyaneshDK
  severity: medium
  description: HAProxy statistics page was detected.
  reference:
    - https://www.exploit-db.com/ghdb/4191
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 2
  tags: logs,haproxy,edb,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/haproxy-status"
      - "{{BaseURL}}/haproxy?stats"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Statistics Report for HAProxy'

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - 'HAProxy version ([^<]+)'
# digest: 4b0a00483046022100e9a354e98e71d1e2ff583781aa80944b31f82aac37834c997b7d54a34fbdacbf022100afbe07bd6a48f5d669e4ed79b67f0b414c0c4fc66f5e0e209f8373b413b39f68:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_haproxy-status-haproxy-statistics-page-detect.yaml`](../../pocs/2025/2025_haproxy-status-haproxy-statistics-page-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/haproxy-status.yaml
- https://www.tenable.com/plugins/nessus/59797
- https://www.haproxy.com/blog/exploring-the-haproxy-stats-page
- https://www.datadoghq.com/blog/how-to-collect-haproxy-metrics/
- https://www.haproxy.com/documentation/haproxy-configuration-tutorials/alerts-and-monitoring/statistics/
- https://www.scribd.com/document/750003702/nykaa
