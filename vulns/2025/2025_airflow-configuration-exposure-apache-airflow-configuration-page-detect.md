---
title: 'airflow-configuration-exposure: Apache Airflow Configuration Page - Detect'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Airflow
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/airflow-configuration-exposure.yaml
biupoc_url: https://poc.biu.life/ti/-D1jQVhEj1kB1IoqHsY9XEFinBoF0sHi6wpXrZugab7IBxQqNiiPqy_Da6uwBMhL_DvhOAk_Jr_-FcX_oQZrRh_ST9EG9bmCdw6F9iujzxFOM2tc
references:
- https://beaglesecurity.com/blog/vulnerability/apache-airflow-configuration-exposure.html
- https://www.acunetix.com/vulnerabilities/web/apache-airflow-exposed-configuration/
- https://www.invicti.com/web-application-vulnerabilities/apache-airflow-exposed-configuration
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/airflow-configuration-exposure.yaml
- https://www.akto.io/test/apache-airflow-configuration-exposure
- https://projectdiscovery.io/blog/writing-security-templates-for-apache-airflow
- https://s4e.io/tools/apache-airflow-config-exposure-scanner
- https://www.securityweek.com/misconfigured-apache-airflow-instances-expose-sensitive-information/
- https://thehackernews.com/2021/10/poorly-configured-apache-airflow.html
- https://ian.sh/airflow
---

# airflow-configuration-exposure: Apache Airflow Configuration Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-D1jQVhEj1kB1IoqHsY9XEFinBoF0sHi6wpXrZugab7IBxQqNiiPqy_Da6uwBMhL_DvhOAk_Jr_-FcX_oQZrRh_ST9EG9bmCdw6F9iujzxFOM2tc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Airflow
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Airflow configuration page was detected.

## PoC

```yaml
id: airflow-configuration-exposure

info:
  name: Apache Airflow Configuration Page - Detect
  author: pdteam
  severity: medium
  description: Apache Airflow configuration page was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: exposure,config,airflow,apache,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/airflow.cfg'

    matchers:
      - type: word
        words:
          - '[core]'
          - '[api]'
        condition: and
# digest: 4a0a0047304502204d8cccb580841c6014222971057f9398bf577ab8add4879fdb32d0bc8c23a824022100d2cdfea832ef8859f90bbc372a7548bc4ab37c833c7b55d6b8133ca95f8f2b5d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_airflow-configuration-exposure-apache-airflow-configuration-page-detect.yaml`](../../pocs/2025/2025_airflow-configuration-exposure-apache-airflow-configuration-page-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/airflow-configuration-exposure.yaml
- https://beaglesecurity.com/blog/vulnerability/apache-airflow-configuration-exposure.html
- https://www.acunetix.com/vulnerabilities/web/apache-airflow-exposed-configuration/
- https://www.invicti.com/web-application-vulnerabilities/apache-airflow-exposed-configuration
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/airflow-configuration-exposure.yaml
- https://www.akto.io/test/apache-airflow-configuration-exposure
- https://projectdiscovery.io/blog/writing-security-templates-for-apache-airflow
- https://s4e.io/tools/apache-airflow-config-exposure-scanner
- https://www.securityweek.com/misconfigured-apache-airflow-instances-expose-sensitive-information/
- https://thehackernews.com/2021/10/poorly-configured-apache-airflow.html
- https://ian.sh/airflow
