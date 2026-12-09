---
title: 'airflow-debug: Airflow Debug Trace'
cve: ''
severity: 低危
type: ''
vendor: apache
product: airflow-debug
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/airflow/airflow-debug.yaml
biupoc_url: https://poc.biu.life/ti/akfaFHqyOQWiMOd-MhJL5JeHe6BK_ahuM2C7IAIUZTRWwhTBkAkyocvERGREdgQhiX6E
references:
- https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/debug.html
- https://medium.com/@firmanbrilian/%EF%B8%8F-testing-and-debugging-your-apache-airflow-dags-like-a-pro-d89dab6e6a10
- https://stackoverflow.com/questions/65059259/debugging-airflow-tasks-using-airflow-test-vs-using-debugexecutor
- https://www.astronomer.io/blog/debugging-airflow-made-easy/
- https://www.youtube.com/watch?v=tQcnTfu6Izs
- https://xebia.com/blog/testing-and-debugging-apache-airflow/
- https://oneuptime.com/blog/post/2026-02-06-trace-apache-airflow-dags-opentelemetry/view
- https://airflowsummit.org/sessions/2023/to-debug-a-dag-the-airflow-local-dev-story/
- https://github.com/apache/airflow/discussions/14621
- https://www.dataexpert.io/blog/debug-airflow-dag-failures-guide
- https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/logging-monitoring/logging-tasks.html
- https://www.youtube.com/watch?v=5QxqqeOxJhI
- https://fizzylogic.nl/2022/09/10/how-to-debug-airflow-dags-in-vscode
- https://github.com/apache/airflow/issues/40975
- https://www.astronomer.io/docs/learn/debugging-dags
---

# airflow-debug: Airflow Debug Trace

> 数据来源：[BiuPoC](https://poc.biu.life/ti/akfaFHqyOQWiMOd-MhJL5JeHe6BK_ahuM2C7IAIUZTRWwhTBkAkyocvERGREdgQhiX6E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：airflow-debug
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Airflow Debug Trace enabled.

## PoC

```yaml
id: airflow-debug

info:
  name: Airflow Debug Trace
  author: pdteam
  severity: low
  description: Airflow Debug Trace enabled.
  classification:
    cpe: cpe:2.3:a:apache:airflow:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: apache
    product: airflow
    shodan-query: title:"Airflow - DAGs"
  tags: apache,airflow,fpd,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin/airflow/login"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<h1> Ooops. </h1>"
          - "Traceback (most recent call last)"
        condition: and

      - type: status
        status:
          - 500
# digest: 4a0a00473045022100e2b7549f95afb2753aeec2dba41f9abe4c30912b9bffd27c87c25c55b8663b4b022063696102ef2d7ef23d19a21eca868bd80460db888c49b87e9219d212324132e1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_airflow-debug-airflow-debug-trace.yaml`](../../pocs/2025/2025_airflow-debug-airflow-debug-trace.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/airflow/airflow-debug.yaml
- https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/debug.html
- https://medium.com/@firmanbrilian/%EF%B8%8F-testing-and-debugging-your-apache-airflow-dags-like-a-pro-d89dab6e6a10
- https://stackoverflow.com/questions/65059259/debugging-airflow-tasks-using-airflow-test-vs-using-debugexecutor
- https://www.astronomer.io/blog/debugging-airflow-made-easy/
- https://www.youtube.com/watch?v=tQcnTfu6Izs
- https://xebia.com/blog/testing-and-debugging-apache-airflow/
- https://oneuptime.com/blog/post/2026-02-06-trace-apache-airflow-dags-opentelemetry/view
- https://airflowsummit.org/sessions/2023/to-debug-a-dag-the-airflow-local-dev-story/
- https://github.com/apache/airflow/discussions/14621
- https://www.dataexpert.io/blog/debug-airflow-dag-failures-guide
- https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/logging-monitoring/logging-tasks.html
- https://www.youtube.com/watch?v=5QxqqeOxJhI
- https://fizzylogic.nl/2022/09/10/how-to-debug-airflow-dags-in-vscode
- https://github.com/apache/airflow/issues/40975
- https://www.astronomer.io/docs/learn/debugging-dags
