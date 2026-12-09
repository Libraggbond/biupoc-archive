---
title: 'cockroachdb-unauth-exposure: CockroachDB Unauthenticated Console Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: CockroachDB
published: '2025-11-11'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cockroachdb-unauth-exposure.yaml
biupoc_url: https://poc.biu.life/ti/eNfpgRmFachTx0vcHbkbB9agkN7QW_H17aoh3s1QkWi5Ndf2kXV6hXs4XSmYPwHr6U8AS5mJUgTyLVT5ho5oUNiFJHhRXyDRw5OhcU2wHLuz
references:
- https://cve.imfht.com/poc_detail/1ac90498186c649f45011b75a2a7566784d07608?lang=en
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.2
- https://cve.imfht.com/poc_detail/1ac90498186c649f45011b75a2a7566784d07608
---

# cockroachdb-unauth-exposure: CockroachDB Unauthenticated Console Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eNfpgRmFachTx0vcHbkbB9agkN7QW_H17aoh3s1QkWi5Ndf2kXV6hXs4XSmYPwHr6U8AS5mJUgTyLVT5ho5oUNiFJHhRXyDRw5OhcU2wHLuz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：CockroachDB
- **收录日期**：2025-11-11
- **PoC 状态**：Public

## 描述

Unauthenticated access to the CockroachDB console allows viewing the cluster nodes and server version.

## PoC

```yaml
id: cockroachdb-unauth-exposure

info:
  name: CockroachDB Unauthenticated Console Exposure
  author: pussycat0x
  severity: high
  description: |
    Unauthenticated access to the CockroachDB console allows viewing the cluster nodes and server version.
  metadata:
    verified: true
    shodan-query: product:cockroachdb
  tags: cockroachdb,exposure,misconfig,unauth,vuln

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}"
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(body, "<title>Cockroach Console")'
        condition: and
        internal: true

  - method: GET
    path:
      - "{{BaseURL}}/_status/nodes"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "nodes", "ServerVersion","buildInfo")'
          - 'status_code == 200'
        condition: and
# digest: 490a004630440220784c2fb68d91e577692fd30de0faad6d13b6008169d2d479ab12a94278490581022018deab06dc65fd8fdaa9a41628932d34d6025aab31e68ffbff61b5d37ec57123:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cockroachdb-unauth-exposure-cockroachdb-unauthenticated-console-exposure.yaml`](../../pocs/2025/2025_cockroachdb-unauth-exposure-cockroachdb-unauthenticated-console-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cockroachdb-unauth-exposure.yaml
- https://cve.imfht.com/poc_detail/1ac90498186c649f45011b75a2a7566784d07608?lang=en
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.2
- https://cve.imfht.com/poc_detail/1ac90498186c649f45011b75a2a7566784d07608
