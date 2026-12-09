---
title: 'python-metrics: Detect Python Exposed Metrics'
cve: ''
severity: 低危
type: ''
vendor: python
product: python-metrics
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/python-metrics.yaml
biupoc_url: https://poc.biu.life/ti/SjZIOA6UNJf_Bpc8i2e0mmXvlSgP2GsXWrHNHRhjC141SWQDwGqSA3jrlYfE8OxzSIJanQdrstkNOgYedg
references:
- https://s4e.io/tools/detect-python-exposed-metrics-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
---

# python-metrics: Detect Python Exposed Metrics

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SjZIOA6UNJf_Bpc8i2e0mmXvlSgP2GsXWrHNHRhjC141SWQDwGqSA3jrlYfE8OxzSIJanQdrstkNOgYedg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：python-metrics
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Information Disclosure of Garbage Collection

## PoC

```yaml
id: python-metrics

info:
  name: Detect Python Exposed Metrics
  author: dhiyaneshDK
  severity: low
  description: Information Disclosure of Garbage Collection
  reference:
    - https://gist.github.com/ruanbekker/e5b1e7895f62b020ff29b5f40767190c
  classification:
    cpe: cpe:2.3:a:python:python:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: python
    product: python
    shodan-query: html:"python_gc_objects_collected_total"
  tags: exposure,devops,python,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "python_gc_objects_collected_total"
          - "python_info"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022065a4c4ee1705da2ed4a71515f64b89adb57bb1f3c2fb685110f227c14b6a671602202b39b5ea1cb1edb2b08407d89e54c16dd7ddd067fac7d77478daa7ae7a7fcf54:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_python-metrics-detect-python-exposed-metrics.yaml`](../../pocs/2025/2025_python-metrics-detect-python-exposed-metrics.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/python-metrics.yaml
- https://s4e.io/tools/detect-python-exposed-metrics-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
