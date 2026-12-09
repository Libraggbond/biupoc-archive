---
title: 'apache-spark-env: Apache Spark Environment - Exposure'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Spark Environment
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache-spark-env.yaml
biupoc_url: https://poc.biu.life/ti/flUUimB3agCWfC3Tu6QjVq7CTADg3FSKZBA2Wuw-IG6X-h05ZgHDtZfYrhSbqbG128Vdbzq3zpXw8pFyNYtXah3gH2SuhCA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-spark-env.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/85ee40aa5d2cfc0947a53dcc05ec08ff6890df84
---

# apache-spark-env: Apache Spark Environment - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/flUUimB3agCWfC3Tu6QjVq7CTADg3FSKZBA2Wuw-IG6X-h05ZgHDtZfYrhSbqbG128Vdbzq3zpXw8pFyNYtXah3gH2SuhCA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Spark Environment
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected Apache Spark Web UI exposed environment variables and application information without authentication, potentially revealing sensitive configuration details.

## PoC

```yaml
id: apache-spark-env

info:
  name: Apache Spark Environment - Exposure
  author: 0x_Akoko
  severity: medium
  description: |
    Detected Apache Spark Web UI exposed environment variables and application information without authentication, potentially revealing sensitive configuration details.
  reference:
    - https://spark.apache.org/docs/latest/monitoring.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 2
    shodan-query: http.title:"Spark" http.html:"Environment"
  tags: apache,spark,misconfig,environment,bigdata,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/v1/applications"
      - "{{BaseURL}}/environment/"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Spark", "Java")'
          - 'contains_any(body, "sparkProperties", "appSparkVersion", "Runtime Information", "Spark Properties", "spark.app.name", "sparkUser")'
        condition: and
# digest: 4a0a0047304502203591fa489c02387c5c6e76506842f413df3e32ff072b894dc7c8126271371eb6022100c6ebc1cda306854d06aaa4cd3e728e2ec8f69262b47d5eb80ea7ef8dbdc18734:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_apache-spark-env-apache-spark-environment-exposure.yaml`](../../pocs/2026/2026_apache-spark-env-apache-spark-environment-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache-spark-env.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-spark-env.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/85ee40aa5d2cfc0947a53dcc05ec08ff6890df84
