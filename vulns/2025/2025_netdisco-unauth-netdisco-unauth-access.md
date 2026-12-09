---
title: 'netdisco-unauth: Netdisco - Unauth Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Netdisco
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/netdisco/netdisco-unauth.yaml
biupoc_url: https://poc.biu.life/ti/C3VlSUwZc-hImq1nUOTSonNAHufv-IxajkR6adcrLaOdwU4px-7R4goSN7HfaDQ_DfIHXXvtXBM
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.2
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/netdisco-default-login-scanner
- https://hub.docker.com/r/netdisco/netdisco
- https://github.com/netdisco/netdisco/issues/615
- https://metacpan.org/release/OLIVER/App-Netdisco-2.033004/view/lib/App/Netdisco/Manual/Configuration.pod
- https://github.com/netdisco/netdisco/issues/990
---

# netdisco-unauth: Netdisco - Unauth Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C3VlSUwZc-hImq1nUOTSonNAHufv-IxajkR6adcrLaOdwU4px-7R4goSN7HfaDQ_DfIHXXvtXBM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Netdisco
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects an unauth dashboard access of Netdisco.

## PoC

```yaml
id: netdisco-unauth

info:
  name: Netdisco - Unauth Access
  author: ritikchaddha
  severity: critical
  description: |
    Detects an unauth dashboard access of Netdisco.
  impact: |
    Attackers can potentially exploit this vulnerability to gain unauthorized access to sensitive information.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Netdisco"
    fofa-query: title="Netdisco"
  tags: netdisco,misconfig,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/inventory"

    host-redirects: true
    max-redirects: 2
    matchers:
      - type: dsl
        dsl:
          - contains_all(body, "User Management", "/admin/discoverall", "Logged in as")
          - status_code == 200
        condition: and
# digest: 4a0a0047304502206b92465851ca03a61244bf7cd6bd3066e58c547c8425d1661826febc1ddbb53b0221009d2ef0f96c1409aff0530159e64b317552fcbc4e74477bbf706c604552d9a594:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_netdisco-unauth-netdisco-unauth-access.yaml`](../../pocs/2025/2025_netdisco-unauth-netdisco-unauth-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/netdisco/netdisco-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.2
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/netdisco-default-login-scanner
- https://hub.docker.com/r/netdisco/netdisco
- https://github.com/netdisco/netdisco/issues/615
- https://metacpan.org/release/OLIVER/App-Netdisco-2.033004/view/lib/App/Netdisco/Manual/Configuration.pod
- https://github.com/netdisco/netdisco/issues/990
