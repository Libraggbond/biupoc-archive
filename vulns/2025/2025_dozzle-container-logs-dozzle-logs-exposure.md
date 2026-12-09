---
title: 'dozzle-container-logs: Dozzle - Logs Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Dozzle
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/dozzle-container-logs.yaml
biupoc_url: https://poc.biu.life/ti/iun-sVC4ZOjtBTmtHbyA9ZUNn3GH1um-Gv1YGLCA04NPdN0Sm_qZQw9cRVMnm7C5USX2ZGL28apFnd53BCv6GQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/dozzle-container-logs.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.8
- https://s4e.io/tools/dozzle-exposure-scanner
- https://dozzle.dev/
- https://github.com/amir20/dozzle
- https://www.sentinelone.com/vulnerability-database/cve-2026-24740/
- https://github.com/advisories/GHSA-m855-r557-5rc5
- https://cve.org/CVERecord?id=CVE-2026-24740
---

# dozzle-container-logs: Dozzle - Logs Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iun-sVC4ZOjtBTmtHbyA9ZUNn3GH1um-Gv1YGLCA04NPdN0Sm_qZQw9cRVMnm7C5USX2ZGL28apFnd53BCv6GQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Dozzle
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Dozzle is a small lightweight application with a web based interface to monitor Docker logs. It doesn’t store any log files. It is for live monitoring of your container logs only.

## PoC

```yaml
id: dozzle-container-logs

info:
  name: Dozzle - Logs Exposure
  author: theabhinavgaur
  severity: medium
  description: Dozzle is a small lightweight application with a web based interface to monitor Docker logs. It doesn’t store any log files. It is for live monitoring of your container logs only.
  reference:
    - https://github.com/amir20/dozzle
    - https://dozzle.dev/
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Dozzle"
  tags: exposure,logs,dozzle,docker,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"authorizationNeeded": "false"'
          - 'Dozzle'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402203031c72cac76fa07ad45d1a63d00621c37f034ea88f5c02bfffb4f9d63094c310220473bd7c16fb7d258b5b8e68f3f696d3cee91529035e7d4669725bed7b1063f15:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dozzle-container-logs-dozzle-logs-exposure.yaml`](../../pocs/2025/2025_dozzle-container-logs-dozzle-logs-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/dozzle-container-logs.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/logs/dozzle-container-logs.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.8
- https://s4e.io/tools/dozzle-exposure-scanner
- https://dozzle.dev/
- https://github.com/amir20/dozzle
- https://www.sentinelone.com/vulnerability-database/cve-2026-24740/
- https://github.com/advisories/GHSA-m855-r557-5rc5
- https://cve.org/CVERecord?id=CVE-2026-24740
