---
title: 'http-etcd-unauthenticated-api-v3: etcd v3 Unauthenticated API'
cve: ''
severity: 高危
type: ''
vendor: etcd
product: etcd
published: '2026-09-21'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/etcd-unauthenticated-api-v3.yaml
biupoc_url: https://poc.biu.life/ti/kFBDulzHlg2ClUmHKtDbG4NHGR_7fItiifJbmvfKTSLHcfeqrN0lNoz0nWtwdXYsTSbtlAhpoAMnFvwuTPRO1jfw9y3h5dc
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/etcd-unauthenticated-api-v3.yaml
---

# http-etcd-unauthenticated-api-v3: etcd v3 Unauthenticated API

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kFBDulzHlg2ClUmHKtDbG4NHGR_7fItiifJbmvfKTSLHcfeqrN0lNoz0nWtwdXYsTSbtlAhpoAMnFvwuTPRO1jfw9y3h5dc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：etcd
- **收录日期**：2026-09-21
- **PoC 状态**：Public

## 描述

etcd's v3 API is reachable and authentication is disabled or not configured. With auth disabled, the v3 API grants full read and write access to every key in the store to anyone who can reach it.

## PoC

```yaml
id: http-etcd-unauthenticated-api-v3

info:
  name: etcd v3 Unauthenticated API
  author: x3lfyn
  severity: high
  description: |
    etcd's v3 API is reachable and authentication is disabled or not configured. With auth disabled, the v3 API grants full read and write access to every key in the store to anyone who can reach it.
  impact: |
    An unauthenticated attacker can read and write arbitrary keys in the etcd store.
  remediation: |
    Enable etcd client authentication and RBAC (`--client-cert-auth=true` plus `etcdctl auth enable`), and restrict network access to the etcd.
  reference:
    - https://etcd.io/docs/v3.5/op-guide/authentication/
    - https://etcd.io/docs/v3.5/op-guide/security/
  classification:
    cwe-id: CWE-306
  metadata:
    max-request: 1
    vendor: etcd
    product: etcd
    shodan-query: product:"etcd"
  tags: misconfig,unauth,etcd,exposure

http:
  - id: check-auth-status
    method: POST
    path:
      - "{{BaseURL}}/v3/auth/status"
    headers:
      Content-Type: application/json
    body: "{}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"enabled":true'
        negative: true

      - type: word
        part: body
        words:
          - "authRevision"

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008be66c17948f6e3da949dffb294f6b9764f576f705d472be62f8807660f462f4022100cee6068b2ea1bd9f6fee932d845a0ef687257ced6b1ab5629bf085cdb3e8732c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_http-etcd-unauthenticated-api-v3-etcd-v3-unauthenticated-api.yaml`](../../pocs/2026/2026_http-etcd-unauthenticated-api-v3-etcd-v3-unauthenticated-api.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/etcd-unauthenticated-api-v3.yaml
