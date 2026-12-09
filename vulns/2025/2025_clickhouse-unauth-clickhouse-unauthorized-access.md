---
title: 'clickhouse-unauth: ClickHouse - Unauthorized Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ClickHouse
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/clickhouse-unauth.yaml
biupoc_url: https://poc.biu.life/ti/HLiLzBksAPQTnJ88fluFNsrObY-xlYF9_wCeeb9Getdzv68nhM7cEHcbBOubmYzyqYDpZTGKeNxEUG055PxUk7zpMg
references:
- https://cloud.projectdiscovery.io/public/clickhouse-unauth
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/clickhouse-unauth-api.yaml
- https://s4e.io/tools/clickhouse-unauthenticated-access-scanner
- https://projectdiscovery.io/blog/deepseeks-data-breach-could-projectdiscoverys-cloud-have-prevented-the-hack-2
- https://github.com/projectdiscovery/nuclei-templates/issues/5648
- https://clickhouse.com/docs/whats-new/security-changelog
---

# clickhouse-unauth: ClickHouse - Unauthorized Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HLiLzBksAPQTnJ88fluFNsrObY-xlYF9_wCeeb9Getdzv68nhM7cEHcbBOubmYzyqYDpZTGKeNxEUG055PxUk7zpMg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ClickHouse
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ClickHouse was able to be accessed with no required authentication in place.

## PoC

```yaml
id: clickhouse-unauth

info:
  name: ClickHouse - Unauthorized Access
  author: lu4nx
  severity: high
  description: ClickHouse was able to be accessed with no required authentication in place.
  metadata:
    max-request: 1
  tags: network,clickhouse,unauth,misconfig,tcp,vuln

tcp:
  - inputs:
      # 0011436c69636b486f75736520636c69656e741508b1a9030007 is header
      # 64656661756c74 = default
      - data: 0011436c69636b486f75736520636c69656e741508b1a903000764656661756c7400
        type: hex

    host:
      - "{{Hostname}}"
    port: 9000

    read-size: 100
    matchers:
      - type: word
        words:
          - "ClickHouse"
          - "UTC"
        condition: and
# digest: 480a00453043021f4236d9c3471c4370e1f6edfb9897b008f84d589616b8660efea989e38e680102206b2bdc3a6262c766a2adf2e87fb49a1a2ae75e5222db31abf13a81592ec553c8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_clickhouse-unauth-clickhouse-unauthorized-access.yaml`](../../pocs/2025/2025_clickhouse-unauth-clickhouse-unauthorized-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/clickhouse-unauth.yaml
- https://cloud.projectdiscovery.io/public/clickhouse-unauth
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/clickhouse-unauth-api.yaml
- https://s4e.io/tools/clickhouse-unauthenticated-access-scanner
- https://projectdiscovery.io/blog/deepseeks-data-breach-could-projectdiscoverys-cloud-have-prevented-the-hack-2
- https://github.com/projectdiscovery/nuclei-templates/issues/5648
- https://clickhouse.com/docs/whats-new/security-changelog
