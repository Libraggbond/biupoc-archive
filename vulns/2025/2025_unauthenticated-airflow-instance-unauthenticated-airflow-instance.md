---
title: 'unauthenticated-airflow-instance: Unauthenticated Airflow Instance'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Airflow
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/airflow/unauthenticated-airflow.yaml
biupoc_url: https://poc.biu.life/ti/z128pLq0tIA-sxrOGQc5f0slU7RBsYodJ5nmwTvrNXEoQ3TFRV1DT0PT-nxgQUSw_F8GSYKXSZIjGBlzvqg-gvAJs8jR
references:
- https://projectdiscovery.io/blog/writing-security-templates-for-apache-airflow
- https://github.com/projectdiscovery/nuclei-templates/blob/master/misconfiguration/airflow/unauthenticated-airflow.yaml
- https://ian.sh/airflow
- https://www.sentinelone.com/vulnerability-database/cve-2020-13927/
- https://logicbomb.medium.com/a-misconfigured-apache-airflow-to-aws-account-compromise-c905dc49998d
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2022/CVE-2022-24288.yaml
---

# unauthenticated-airflow-instance: Unauthenticated Airflow Instance

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z128pLq0tIA-sxrOGQc5f0slU7RBsYodJ5nmwTvrNXEoQ3TFRV1DT0PT-nxgQUSw_F8GSYKXSZIjGBlzvqg-gvAJs8jR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Airflow
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Airflow Instance is exposed.

## PoC

```yaml
id: unauthenticated-airflow-instance

info:
  name: Unauthenticated Airflow Instance
  author: dhiyaneshDK
  severity: high
  description: Airflow Instance is exposed.
  classification:
    cpe: cpe:2.3:a:apache:airflow:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    vendor: apache
    product: airflow
    shodan-query: title:"Airflow - DAGs"
  tags: apache,airflow,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/admin/"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Airflow - DAGs</title>"

      - type: status
        status:
          - 200
# digest: 490a0046304402200e91fe02abd2813b23272561272e70214ac2b810e427b66896b4264a619a86ed0220472a8d3b3d23f1cef6226f2c2d85fb6b3c60cc94d4c44152d7b9494f74a8f40d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthenticated-airflow-instance-unauthenticated-airflow-instance.yaml`](../../pocs/2025/2025_unauthenticated-airflow-instance-unauthenticated-airflow-instance.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/airflow/unauthenticated-airflow.yaml
- https://projectdiscovery.io/blog/writing-security-templates-for-apache-airflow
- https://github.com/projectdiscovery/nuclei-templates/blob/master/misconfiguration/airflow/unauthenticated-airflow.yaml
- https://ian.sh/airflow
- https://www.sentinelone.com/vulnerability-database/cve-2020-13927/
- https://logicbomb.medium.com/a-misconfigured-apache-airflow-to-aws-account-compromise-c905dc49998d
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2022/CVE-2022-24288.yaml
