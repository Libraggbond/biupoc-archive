---
title: 'zenserp-api-key: Zenserp Api Key'
cve: ''
severity: 高危
type: ''
vendor: ''
product: zenserapik
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/zenserp/zenserp-api-key.yaml
biupoc_url: https://poc.biu.life/ti/pRn6Uq9FqOvEuusKk4igyKHv4H-B7dgMh0lQCjENdKHRugq2YPcr2ZsoBlguiLX87Plumg
references:
- https://zenserp.com/
- https://zenserp.com/using-google-search-api-for-keyword-research-and-analysis/
- https://zenserp.com/google-news-api/
- https://zenserp.com/integrating-zenserp-with-python-for-google-image-search/
- https://zenserp.com/pricing-plans/
- https://app.zenserp.com/register
- https://www.sitepoint.com/zenserp-advanced-search-engine-parsing/
- https://github.com/saasindustries/zenserp
- https://rapidapi.com/christophleitner/api/zenserp
- https://zenserp.com/google-image-reverse-search-api/
- https://www.postman.com/apilayer/apilayer/request/10131015-e1192dc7-9247-404c-ad26-179b7989e804
- https://marketplace.apilayer.com/zenserp-api
---

# zenserp-api-key: Zenserp Api Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pRn6Uq9FqOvEuusKk4igyKHv4H-B7dgMh0lQCjENdKHRugq2YPcr2ZsoBlguiLX87Plumg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：zenserapik
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: zenserp-api-key

info:
  name: Zenserp Api Key
  author: ritikchaddha
  severity: high
  reference:
    - https://github.com/trufflesecurity/trufflehog/blob/main/pkg/detectors/zenserp/zenserp.go
  metadata:
    max-request: 2
  tags: exposure,token,zenserp,apikey,vuln,third-party

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: regex
        part: body
        name: token
        regex:
          - '([0-9a-z-]{36})'
        internal: true

  - raw:
      - |
        @Host: https://app.zenserp.com:443
        GET /api/v2/status HTTP/1.1
        Host: app.zenserp.com
        Apikey: {{token}}

    disable-path-automerge: true
    matchers:
      - type: dsl
        dsl:
          - status_code == 200
          - contains(content_type, 'application/json')
          - contains(body, 'remaining_requests')
        condition: and

    extractors:
      - type: dsl
        dsl:
          - token
# digest: 4b0a004830460221008bc88345c7e088b04c1c54a2ce54752753a7193f231e125d545ab2cbc284fe79022100eda67ff6f375693a71f439dab1a889792475559732bdf5b905907b9c4abc6475:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zenserp-api-key-zenserp-api-key.yaml`](../../pocs/2025/2025_zenserp-api-key-zenserp-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/zenserp/zenserp-api-key.yaml
- https://zenserp.com/
- https://zenserp.com/using-google-search-api-for-keyword-research-and-analysis/
- https://zenserp.com/google-news-api/
- https://zenserp.com/integrating-zenserp-with-python-for-google-image-search/
- https://zenserp.com/pricing-plans/
- https://app.zenserp.com/register
- https://www.sitepoint.com/zenserp-advanced-search-engine-parsing/
- https://github.com/saasindustries/zenserp
- https://rapidapi.com/christophleitner/api/zenserp
- https://zenserp.com/google-image-reverse-search-api/
- https://www.postman.com/apilayer/apilayer/request/10131015-e1192dc7-9247-404c-ad26-179b7989e804
- https://marketplace.apilayer.com/zenserp-api
