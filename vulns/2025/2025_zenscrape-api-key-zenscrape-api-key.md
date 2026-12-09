---
title: 'zenscrape-api-key: Zenscrape API Key'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Zenscrape API
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/zenserp/zenscrape-api-key.yaml
biupoc_url: https://poc.biu.life/ti/xqzR68YAJIHHDwDrNBSNcm5ryzmdW3ZimltrUqg4XrHwmKMcst-JF5zxbd2rZI1P7GOOz3qR
references:
- https://zenscrape.com/
- https://zenscrape.com/how-to-use-a-web-scraping-api-for-free/
- https://github.com/saasindustries/zenscrape
- https://davidwalsh.name/simple-scraping-api-with-zenscrape
- https://medium.com/@victorsoze33/data-extraction-in-python-with-zenscrape-da12bb9f20dd
- https://publicapis.io/zenscrape-api
- https://webdamn.com/simple-web-scraping-with-zenscrape-api-using-php/
- https://zenscrape.com/build-web-scraper-python-guide/
---

# zenscrape-api-key: Zenscrape API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xqzR68YAJIHHDwDrNBSNcm5ryzmdW3ZimltrUqg4XrHwmKMcst-JF5zxbd2rZI1P7GOOz3qR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Zenscrape API
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: zenscrape-api-key

info:
  name: Zenscrape API Key
  author: ritikchaddha
  severity: high
  reference:
    - https://github.com/trufflesecurity/trufflehog/blob/main/pkg/detectors/zenscrape/zenscrape.go
  metadata:
    max-request: 2
    verified: true
  tags: exposure,token,zenscrape,apikey,vuln,third-party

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
          - '([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})'
        internal: true

  - raw:
      - |
        @Host: https://app.zenscrape.com:443
        GET /api/v1/status HTTP/1.1
        Host: app.zenscrape.com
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
# digest: 4a0a00473045022043d6a8343fc16fba04ae9a0e9f62d4858bd83eb4b690a58b566363f5b92ccf4e022100ff5d14831fa2d38517237339a7a99a96ecfb866ab88ec5ce57ab060df50bc07d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zenscrape-api-key-zenscrape-api-key.yaml`](../../pocs/2025/2025_zenscrape-api-key-zenscrape-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/zenserp/zenscrape-api-key.yaml
- https://zenscrape.com/
- https://zenscrape.com/how-to-use-a-web-scraping-api-for-free/
- https://github.com/saasindustries/zenscrape
- https://davidwalsh.name/simple-scraping-api-with-zenscrape
- https://medium.com/@victorsoze33/data-extraction-in-python-with-zenscrape-da12bb9f20dd
- https://publicapis.io/zenscrape-api
- https://webdamn.com/simple-web-scraping-with-zenscrape-api-using-php/
- https://zenscrape.com/build-web-scraper-python-guide/
