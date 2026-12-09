---
title: 'rethinkdb-admin-console: RethinkDB Administration Console - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: RethinkDB Administration Console
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/rethinkdb-admin-console.yaml
biupoc_url: https://poc.biu.life/ti/8MTNOwQLZsmKFe6nBAcXwzYsZPU1cYMnBxxIaCrzg0Ksr5Bwwr5TOQxRic_rCzeZmN8t_R6lAWlu-KJ8bPf6YQyNDavLv1eSurnvd_gWPQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/rethinkdb-admin-console.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/8909
- https://rethinkdb.com/docs/administration-tools/
- https://rethinkdb.com/docs/cli-options/
- https://www.scribd.com/document/750003702/nykaa
- https://rethinkdb.com/docs/permissions-and-accounts/
- https://github.com/projectdiscovery/nuclei-templates
---

# rethinkdb-admin-console: RethinkDB Administration Console - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8MTNOwQLZsmKFe6nBAcXwzYsZPU1cYMnBxxIaCrzg0Ksr5Bwwr5TOQxRic_rCzeZmN8t_R6lAWlu-KJ8bPf6YQyNDavLv1eSurnvd_gWPQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：RethinkDB Administration Console
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

RethinkDB Administration Console was detected.

## PoC

```yaml
id: rethinkdb-admin-console

info:
  name: RethinkDB Administration Console - Detect
  author: tess
  severity: medium
  description: RethinkDB Administration Console was detected.
  reference:
    - https://rethinkdb.com/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.favicon.hash:969374472
  tags: misconfig,rethinkdb,console,dashboard,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/#dashboard'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'RethinkDB Administration Console'

      - type: status
        status:
          - 200
# digest: 490a00463044022008bee8257de471c86c12cfd8340f16d07c510ff2503b59b96de7816db1463d0c0220763644e436821f2f652108613ff1e889ff301ed6cc739bea2a93958d0bfa34cf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rethinkdb-admin-console-rethinkdb-administration-console-detect.yaml`](../../pocs/2025/2025_rethinkdb-admin-console-rethinkdb-administration-console-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/rethinkdb-admin-console.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/8909
- https://rethinkdb.com/docs/administration-tools/
- https://rethinkdb.com/docs/cli-options/
- https://www.scribd.com/document/750003702/nykaa
- https://rethinkdb.com/docs/permissions-and-accounts/
- https://github.com/projectdiscovery/nuclei-templates
