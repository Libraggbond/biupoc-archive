---
title: 'unauth-apache-kafka-ui: Apache Kafka - Unauthorized UI Exposure'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Kafka UI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-apache-kafka-ui.yaml
biupoc_url: https://poc.biu.life/ti/wg2KtWWinIwOPX0DJYgwZerRskVtsXdlxBml75SGmaf8px_wc-bkTaMBi5qDFnkxzjlijdl5DPRh0E7J-74xqAbLj4L5HwcG5tmplT8G
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.4.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauth-apache-kafka-ui.yaml
- https://github.blog/security/vulnerability-research/3-ways-to-get-remote-code-execution-in-kafka-ui/
- https://securitylab.github.com/advisories/GHSL-2023-229_GHSL-2023-230_kafka-ui/
- https://nvd.nist.gov/vuln/detail/CVE-2024-32030
- https://www.sentinelone.com/vulnerability-database/cve-2024-32030/
- https://firecompass.com/critical-cves-and-active-threats-apache-kafka-ui-ivanti-multiple-product-j-web-of-juniper-networks-junos-os-and-more/
- https://www.acunetix.com/vulnerabilities/web/apache-kafka-unauthorized-access-vulnerability/
---

# unauth-apache-kafka-ui: Apache Kafka - Unauthorized UI Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wg2KtWWinIwOPX0DJYgwZerRskVtsXdlxBml75SGmaf8px_wc-bkTaMBi5qDFnkxzjlijdl5DPRh0E7J-74xqAbLj4L5HwcG5tmplT8G) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Kafka UI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthorized access to apache kakfa UI.

## PoC

```yaml
id: unauth-apache-kafka-ui

info:
  name: Apache Kafka - Unauthorized UI Exposure
  author: theamanrawat
  severity: medium
  description: Unauthorized access to apache kakfa UI.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/apache-kafka-unauthorized-access-vulnerability
    - https://github.com/provectus/kafka-ui
  classification:
    cpe: cpe:2.3:a:apache:kafka:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: apache
    product: kafka
    shodan-query: http.title:"UI for Apache Kafka"
  tags: misconfig,apache,kafka,unauth,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - '{{BaseURL}}/ui/clusters/kafka-ui/brokers'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>UI for Apache Kafka</title>'

      - type: status
        status:
          - 200
# digest: 490a0046304402207d6ae93a220c96ed5e41901a841d853eaadfb2234352278f7bccec8f92b443a7022016bc240b195dd1256f38694872e7eb7e0b7297b2667efeddd5eaee674575d257:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-apache-kafka-ui-apache-kafka-unauthorized-ui-exposure.yaml`](../../pocs/2025/2025_unauth-apache-kafka-ui-apache-kafka-unauthorized-ui-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-apache-kafka-ui.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.4.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauth-apache-kafka-ui.yaml
- https://github.blog/security/vulnerability-research/3-ways-to-get-remote-code-execution-in-kafka-ui/
- https://securitylab.github.com/advisories/GHSL-2023-229_GHSL-2023-230_kafka-ui/
- https://nvd.nist.gov/vuln/detail/CVE-2024-32030
- https://www.sentinelone.com/vulnerability-database/cve-2024-32030/
- https://firecompass.com/critical-cves-and-active-threats-apache-kafka-ui-ivanti-multiple-product-j-web-of-juniper-networks-junos-os-and-more/
- https://www.acunetix.com/vulnerabilities/web/apache-kafka-unauthorized-access-vulnerability/
