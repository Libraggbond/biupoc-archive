---
title: 'freshrss-fever-api: FreshRSS Fever API - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: fresh rss fever api
published: '2026-02-03'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/freshrss-fever-api.yaml
biupoc_url: https://poc.biu.life/ti/Xriuwt6Yq94WyzdTeqXjthPTjDrJ9PIHLQFCX96Cxzijfc3M12PmDn9Tb2hRZeLn0jUAZO2lQc7MRblbft4XLncHHv4
references:
- https://freshrss.github.io/FreshRSS/en/developers/06_Fever_API.html
- https://pentest-tools.com/vulnerabilities-exploits/freshrss-fever-api-exposure_28741
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposures/apis/freshrss-fever-api.yaml
- https://github.com/kevinpapst/freshrss-fever-api
- https://github.com/thiswillbeyourgithub/freshrss_python_api
- https://nvd.nist.gov/vuln/detail/CVE-2022-23497
- https://devhub.checkmarx.com/cve-details/cve-2022-23497/
---

# freshrss-fever-api: FreshRSS Fever API - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Xriuwt6Yq94WyzdTeqXjthPTjDrJ9PIHLQFCX96Cxzijfc3M12PmDn9Tb2hRZeLn0jUAZO2lQc7MRblbft4XLncHHv4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：fresh rss fever api
- **收录日期**：2026-02-03
- **PoC 状态**：Public

## 描述

Detected an exposed FreshRSS instance with the Fever API enabled, which could allow unauthorized access to RSS feed data and user-related information via accessible Fever-compatible API endpoints.

## PoC

```yaml
id: freshrss-fever-api

info:
  name: FreshRSS Fever API - Exposure
  author: ritikchaddha
  severity: low
  description: |
    Detected an exposed FreshRSS instance with the Fever API enabled, which could allow unauthorized access to RSS feed data and user-related information via accessible Fever-compatible API endpoints.
  reference:
    - https://freshrss.github.io/FreshRSS/en/developers/06_Fever_API.html
  metadata:
    max-request: 1
    verified: true
    shodan-query: http.html:"FreshRSS"
  tags: exposure,freshrss,fever,api,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "FreshRSS API endpoints"
          - "Fever compatible API"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402207587e017b5ca79338be5140324d89663a09a12d2ac244f86b9eaecceddd1735f02207e8bd0fe75cf262812cc94ceced6984f0aa68ddb209b2b216872a5986f40a817:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_freshrss-fever-api-freshrss-fever-api-exposure.yaml`](../../pocs/2026/2026_freshrss-fever-api-freshrss-fever-api-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/freshrss-fever-api.yaml
- https://freshrss.github.io/FreshRSS/en/developers/06_Fever_API.html
- https://pentest-tools.com/vulnerabilities-exploits/freshrss-fever-api-exposure_28741
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposures/apis/freshrss-fever-api.yaml
- https://github.com/kevinpapst/freshrss-fever-api
- https://github.com/thiswillbeyourgithub/freshrss_python_api
- https://nvd.nist.gov/vuln/detail/CVE-2022-23497
- https://devhub.checkmarx.com/cve-details/cve-2022-23497/
