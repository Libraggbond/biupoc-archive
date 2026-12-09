---
title: 'apache-livy-logs: Apache Livy - Logs Exposed'
cve: ''
severity: 中危
type: ''
vendor: apache
product: livy
published: '2026-09-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/apache-livy-logs.yaml
biupoc_url: https://poc.biu.life/ti/lbITEMa9LC9qoLB4YZgYlAt9Zfr-Ajm_7lVQPGRz8hLSntYO-lazr0_3jonsQfmZs3OFZ9CjPZXgxzACpRk
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/apache-livy-logs.yaml
---

# apache-livy-logs: Apache Livy - Logs Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lbITEMa9LC9qoLB4YZgYlAt9Zfr-Ajm_7lVQPGRz8hLSntYO-lazr0_3jonsQfmZs3OFZ9CjPZXgxzACpRk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：livy
- **收录日期**：2026-09-16
- **PoC 状态**：Public

## 描述

Detects if the logs/metrics page of the Apache Livy server is exposed.

## PoC

```yaml
id: apache-livy-logs

info:
  name: Apache Livy - Logs Exposed
  author: icarot
  severity: medium
  description: |
    Detects if the logs/metrics page of the Apache Livy server is exposed.
  reference:
    - https://github.com/apache/livy
  metadata:
    max-request: 3
    vendor: apache
    product: livy
    shodan-query: title:"Livy - Sessions"
  tags: apache,livy,logs,exposure

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics/healthcheck"
      - "{{BaseURL}}/metrics/metrics"
      - "{{BaseURL}}/metrics/threads"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'livy.sessions'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022064b172b60ff0bca4cb04499a05d0fc4f1284e94f118ac20f2a0a208a822998fa022058b845a803600ea4683df874c167300516fcaf2a98bad7d9678fae903dfb2b41:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_apache-livy-logs-apache-livy-logs-exposed.yaml`](../../pocs/2026/2026_apache-livy-logs-apache-livy-logs-exposed.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/apache-livy-logs.yaml
