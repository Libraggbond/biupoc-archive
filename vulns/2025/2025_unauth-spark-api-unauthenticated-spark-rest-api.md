---
title: 'unauth-spark-api: Unauthenticated Spark REST API'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Spark
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/unauth-spark-api.yaml
biupoc_url: https://poc.biu.life/ti/TgXYkd7AOMOTTQteHA-qG0hOAQfq0TPKwQPTX7i4aR2sKhkwZM6TRKTCdPBBFTKzl4W5qyfRJ87C0gFLtbxYvnkV
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/vulnerabilities/other/unauth-spark-api.yaml
- https://github.com/WadQamar10/Templates/blob/main/unauth-spark-api.yaml
- https://www.exploit-db.com/exploits/45925
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/vulnscan/medium/unauth-spark-api.yaml
---

# unauth-spark-api: Unauthenticated Spark REST API

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TgXYkd7AOMOTTQteHA-qG0hOAQfq0TPKwQPTX7i4aR2sKhkwZM6TRKTCdPBBFTKzl4W5qyfRJ87C0gFLtbxYvnkV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Spark
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Spark product's REST API interface allows access to unauthenticated users.

## PoC

```yaml
id: unauth-spark-api

info:
  name: Unauthenticated Spark REST API
  author: princechaddha
  severity: critical
  description: The Spark product's REST API interface allows access to unauthenticated users.
  remediation: Restrict access the exposed API ports.
  reference:
    - https://xz.aliyun.com/t/2490
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H
    cvss-score: 10
    cwe-id: CWE-77
  metadata:
    max-request: 1
  tags: spark,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/v1/submissions"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 400

      - type: word
        words:
          - "Missing an action"
          - "serverSparkVersion"
        part: body
        condition: and
# digest: 4a0a00473045022100ad070edf2016fe56f99c72bab062e82b3d28d08f8af3a86eee69e2953f6af78102204b939f12a57df30728c36586e110498f705ab3ceee0704a01bd39dd32b92c5d7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-spark-api-unauthenticated-spark-rest-api.yaml`](../../pocs/2025/2025_unauth-spark-api-unauthenticated-spark-rest-api.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/unauth-spark-api.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/vulnerabilities/other/unauth-spark-api.yaml
- https://github.com/WadQamar10/Templates/blob/main/unauth-spark-api.yaml
- https://www.exploit-db.com/exploits/45925
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/vulnscan/medium/unauth-spark-api.yaml
