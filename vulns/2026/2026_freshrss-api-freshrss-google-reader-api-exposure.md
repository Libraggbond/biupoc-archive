---
title: 'freshrss-api: FreshRSS Google Reader API Exposure'
cve: ''
severity: 低危
type: ''
vendor: freshrss
product: FreshRSS
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/freshrss-api.yaml
biupoc_url: https://poc.biu.life/ti/7-7Dit6tDjPOJpTAXMgp9VyQYetRoNJw8ZdHuoxjqs7r7HfK9lxYMiJNMlkTBNk471c5A005c5a0DQx-fHg4clY_cC90Tg
references:
- https://freshrss.github.io/FreshRSS/en/developers/06_GoogleReader_API.html
- https://s4e.io/tools/freshrss-google-reader-api-exposure-detection-scanner
- https://github.com/eric-pierce/freshapi
- https://github.com/FreshRSS/FreshRSS/issues/5856
- https://www.zylstra.org/blog/2023/03/connected-my-feed-reader-to-the-freshrss-api/
- https://github.com/jocmp/capyreader/discussions/492
- https://www.davd.io/posts/2025-02-05-reimplementing-google-reader-api-in-2025/
- https://freshrss.github.io/FreshRSS/en/users/06_Mobile_access.html
---

# freshrss-api: FreshRSS Google Reader API Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7-7Dit6tDjPOJpTAXMgp9VyQYetRoNJw8ZdHuoxjqs7r7HfK9lxYMiJNMlkTBNk471c5A005c5a0DQx-fHg4clY_cC90Tg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：FreshRSS
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected an exposed FreshRSS instance with the Google Reader API enabled, which could have allowed unauthorized access to RSS feeds and user-related data via accessible API endpoints.

## PoC

```yaml
id: freshrss-api

info:
  name: FreshRSS Google Reader API Exposure
  author: DhiyaneshDk
  severity: low
  description: |
    Detected an exposed FreshRSS instance with the Google Reader API enabled, which could have allowed unauthorized access to RSS feeds and user-related data via accessible API endpoints.
  reference:
    - https://freshrss.github.io/FreshRSS/en/developers/06_GoogleReader_API.html
  metadata:
    max-request: 1
    verified: true
    shodan-query: http.html:"FreshRSS"
  tags: exposure,freshrss,google,api,vuln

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
          - "Google Reader compatible API"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f5069a6b30103024746552c6d625fa4cc40064336453ee0b165776dc6c7c40550220506c9920b56c6780fab9a220624b95e87b4147dd45136d98bdd1cbbc10c19f64:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_freshrss-api-freshrss-google-reader-api-exposure.yaml`](../../pocs/2026/2026_freshrss-api-freshrss-google-reader-api-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/freshrss-api.yaml
- https://freshrss.github.io/FreshRSS/en/developers/06_GoogleReader_API.html
- https://s4e.io/tools/freshrss-google-reader-api-exposure-detection-scanner
- https://github.com/eric-pierce/freshapi
- https://github.com/FreshRSS/FreshRSS/issues/5856
- https://www.zylstra.org/blog/2023/03/connected-my-feed-reader-to-the-freshrss-api/
- https://github.com/jocmp/capyreader/discussions/492
- https://www.davd.io/posts/2025-02-05-reimplementing-google-reader-api-in-2025/
- https://freshrss.github.io/FreshRSS/en/users/06_Mobile_access.html
