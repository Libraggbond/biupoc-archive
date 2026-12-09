---
title: 'apache-polaris-metrics-exposure: Apache Polaris - Information Disclosure'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Polaris
published: '2026-03-25'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-polaris-metrics-exposure.yaml
biupoc_url: https://poc.biu.life/ti/fYHHW_D8DFClkAJB9D-Oar5exTB54zpRmHL9e70okPK-dzqgswOW0tpLYv3HuCTZngduqNReCVYLF01s7Kpyx3tNIdG1PbbPiSdkbMdnTLy_yCxhRUk
references:
- https://pentest-tools.com/vulnerabilities-exploits/apache-polaris-information-disclosure_29041
- https://cloud.projectdiscovery.io/?template=apache-polaris-metrics-exposure
- https://s4e.io/tools/apache-polaris-metrics-disclosure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.1
- https://github.com/projectdiscovery/nuclei-templates/pull/15629
- https://polaris.apache.org/
- https://www.snowflake.com/en/engineering-blog/apache-polaris-1-4-release/
- https://nvd.nist.gov/vuln/detail/CVE-2026-42812
---

# apache-polaris-metrics-exposure: Apache Polaris - Information Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fYHHW_D8DFClkAJB9D-Oar5exTB54zpRmHL9e70okPK-dzqgswOW0tpLYv3HuCTZngduqNReCVYLF01s7Kpyx3tNIdG1PbbPiSdkbMdnTLy_yCxhRUk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Polaris
- **收录日期**：2026-03-25
- **PoC 状态**：Public

## 描述

Detects a Apache Polaris server, the interoperable, open source catalog for Apache Iceberg.

## PoC

```yaml
id: apache-polaris-metrics-exposure

info:
  name: Apache Polaris - Information Disclosure
  author: icarot
  severity: medium
  description: |
    Detects a Apache Polaris server, the interoperable, open source catalog for Apache Iceberg.
  reference:
    - https://github.com/apache/polaris
  classification:
    cpe: cpe:2.3:a:apache:polaris:*:*:*:*:*:*:*:*
  metadata:
    vendor: apache
    product: polaris
    shodan-query: http.html:"org.apache.polaris"
  tags: apache,polaris,exposure,metrics,misconfig

http:
  - method: GET
    path:
      - "{{BaseURL}}/q/metrics"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'application="Polaris"'
          - 'org.apache.polaris'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022074c941d033f9cbf5e5ebba07d25bb218550e52fd4b1eb24652ed9104ff712eeb022100b92347606766bfb23869f97befe082f2c07ad1ee341afca91598a23a9a38544f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_apache-polaris-metrics-exposure-apache-polaris-information-disclosure.yaml`](../../pocs/2026/2026_apache-polaris-metrics-exposure-apache-polaris-information-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-polaris-metrics-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/apache-polaris-information-disclosure_29041
- https://cloud.projectdiscovery.io/?template=apache-polaris-metrics-exposure
- https://s4e.io/tools/apache-polaris-metrics-disclosure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.1
- https://github.com/projectdiscovery/nuclei-templates/pull/15629
- https://polaris.apache.org/
- https://www.snowflake.com/en/engineering-blog/apache-polaris-1-4-release/
- https://nvd.nist.gov/vuln/detail/CVE-2026-42812
