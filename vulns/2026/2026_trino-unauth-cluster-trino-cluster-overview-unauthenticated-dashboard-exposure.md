---
title: 'trino-unauth-cluster: Trino Cluster Overview - Unauthenticated Dashboard Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Trino
published: '2026-07-31'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/trino-unauth-cluster.yaml
biupoc_url: https://poc.biu.life/ti/g384n3aL3DKgPsMQjRNLud0_4FgR4cypIds5UrGc_bqN-oHo_CySaHnxANETrBlpmhbrSgoBRgNjR00qLYtfXSeD0ALuLXk97UuCd13nqij5RcoAzD36f6-vWaKFYX4
references: []
---

# trino-unauth-cluster: Trino Cluster Overview - Unauthenticated Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g384n3aL3DKgPsMQjRNLud0_4FgR4cypIds5UrGc_bqN-oHo_CySaHnxANETrBlpmhbrSgoBRgNjR00qLYtfXSeD0ALuLXk97UuCd13nqij5RcoAzD36f6-vWaKFYX4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Trino
- **收录日期**：2026-07-31
- **PoC 状态**：Public

## 描述

Cluster Overview dashboard is exposed.

## PoC

```yaml
id: trino-unauth-cluster

info:
  name: Trino Cluster Overview - Unauthenticated Dashboard Exposure
  author: tess
  severity: medium
  description: Cluster Overview dashboard is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Cluster Overview - Trino"
  tags: cluster,unauth,trino,misconfig,vuln

http:
  - method: POST
    path:
      - "{{BaseURL}}/ui/login"

    headers:
      Content-Type: application/x-www-form-urlencoded

    body: |
      username={{randstr}}&password=&redirectPath=
    redirects: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Cluster Overview'
          - 'Query Details'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100a11c6152b7cac316f27fb8745ecf811956a64035d77118dcffdcf3f08fea2f56022100f510a1118049e26f56ba2e17f9845680491e2ba6867426c189560a8a4d698c9e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_trino-unauth-cluster-trino-cluster-overview-unauthenticated-dashboard-exposure.yaml`](../../pocs/2026/2026_trino-unauth-cluster-trino-cluster-overview-unauthenticated-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/trino-unauth-cluster.yaml
- 无
