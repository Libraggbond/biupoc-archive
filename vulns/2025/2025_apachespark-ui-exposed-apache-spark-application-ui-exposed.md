---
title: 'apachespark-ui-exposed: Apache Spark Application UI - Exposed'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Spark
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apachespark-ui-exposed.yaml
biupoc_url: https://poc.biu.life/ti/nqu9YsMppCqdvBVCfFo6di0WKY1785bJlhXSNnFQvVVxD9OrIjFOzU4oUbP7Tu9TCFn6vEMwsWJrKm1_MV_ilWzQ5lGFwjO6Iis
references:
- https://pentest-tools.com/vulnerabilities-exploits/apache-spark-application-ui-exposed_27199
- https://www.acunetix.com/vulnerabilities/web/apache-spark-web-ui-unauthorized-access-vulnerability/
- https://spark.apache.org/docs/latest/web-ui.html
- https://spark.apache.org/docs/latest/monitoring.html
---

# apachespark-ui-exposed: Apache Spark Application UI - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nqu9YsMppCqdvBVCfFo6di0WKY1785bJlhXSNnFQvVVxD9OrIjFOzU4oUbP7Tu9TCFn6vEMwsWJrKm1_MV_ilWzQ5lGFwjO6Iis) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Spark
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed PySparkShell Application UI by Apache Spark on port 4040. The UI should not be exposed to the internet as it may leak sensitive job and cluster information.

## PoC

```yaml
id: apachespark-ui-exposed

info:
  name: Apache Spark Application UI - Exposed
  author: ritikchaddha
  severity: medium
  description: |
    Detects exposed PySparkShell Application UI by Apache Spark on port 4040. The UI should not be exposed to the internet as it may leak sensitive job and cluster information.
  reference:
    - https://spark.apache.org/docs/latest/web-ui.html
  metadata:
    verified: true
    max-request: 1
    vendor: apache
    product: spark
    shodan-query: title:"spark master at"
    fofa-query: title="spark master at"
  tags: spark,pyspark,ui,exposed,panel,apache,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/jobs/"
      - "{{BaseURL}}:4040/jobs/"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Spark Jobs"
          - "application UI"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022033965f5fadacf9c51b712986e19b1282c3eae2bc67ba1f46eddc380e60b5175c022100e92c975a0736a5c165ed64f2ffa2d6470220d496972763d5ffecc6506c1bfcc9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apachespark-ui-exposed-apache-spark-application-ui-exposed.yaml`](../../pocs/2025/2025_apachespark-ui-exposed-apache-spark-application-ui-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apachespark-ui-exposed.yaml
- https://pentest-tools.com/vulnerabilities-exploits/apache-spark-application-ui-exposed_27199
- https://www.acunetix.com/vulnerabilities/web/apache-spark-web-ui-unauthorized-access-vulnerability/
- https://spark.apache.org/docs/latest/web-ui.html
- https://spark.apache.org/docs/latest/monitoring.html
