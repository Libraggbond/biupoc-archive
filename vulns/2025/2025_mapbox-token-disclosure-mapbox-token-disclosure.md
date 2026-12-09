---
title: 'mapbox-token-disclosure: Mapbox Token Disclosure'
cve: ''
severity: 中危
type: ''
vendor: mapbox_project
product: Mapbox
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/mapbox/mapbox-token-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/vwwXS7wXjTD1quayzM77HTsXju5ESpGqk3JERvYOT9rxB6IKtgAoUjE4MG8ArQMFG3Iy5MnpNxzPFcc
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/tokens/mapbox/mapbox-token-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=a0e542ce5882dfcbd1a00966058fc2ad8b25061b+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.8
- https://docs.mapbox.com/help/dive-deeper/access-tokens/
- https://docs.mapbox.com/accounts/guides/tokens/
- https://medium.com/@abinjohn1238901/how-i-find-api-disclosure-6a1247c28f24
- https://docs.mapbox.com/api/accounts/tokens/
- https://hackerone.com/reports/74933
- https://docs.mapbox.com/help/glossary/access-token/
- https://docs.mapbox.com/help/dive-deeper/how-to-use-mapbox-securely/
---

# mapbox-token-disclosure: Mapbox Token Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vwwXS7wXjTD1quayzM77HTsXju5ESpGqk3JERvYOT9rxB6IKtgAoUjE4MG8ArQMFG3Iy5MnpNxzPFcc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Mapbox
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Mapbox secret token is exposed to external users.

## PoC

```yaml
id: mapbox-token-disclosure

info:
  name: Mapbox Token Disclosure
  author: Devang-Solanki
  severity: medium
  description: Mapbox secret token is exposed to external users.
  reference:
    - https://docs.gitguardian.com/secrets-detection/detectors/specifics/mapbox_token
    - https://github.com/zricethezav/gitleaks/blob/master/cmd/generate/config/rules/mapbox.go
    - https://docs.mapbox.com/api/accounts/tokens/#token-format
    - https://docs.mapbox.com/help/getting-started/access-tokens/
  metadata:
    verified: true
    max-request: 2
    vendor: mapbox_project
    product: mapbox
  tags: token,exposure,mapbox,vuln,third-party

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
          - 'sk\.eyJ1Ijoi\w+\.[\w-]*'
        internal: true

  - raw:
      - |
        @Host: https://api.mapbox.com:443
        GET /geocoding/v5/mapbox.places/Los%20Angeles.json?access_token={{token}} HTTP/1.1
        Host: api.mapbox.com

    disable-path-automerge: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "type","query","features")'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - token
# digest: 490a00463044022039c78614a55de3bdbc156c2ce287150b6cdc536dc39b38243b83523bcbd55be30220534776cc08037a6ecdffc3c70a62a557f14ef76f6a46ad996d101afc088ad0d7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mapbox-token-disclosure-mapbox-token-disclosure.yaml`](../../pocs/2025/2025_mapbox-token-disclosure-mapbox-token-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/mapbox/mapbox-token-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/tokens/mapbox/mapbox-token-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=a0e542ce5882dfcbd1a00966058fc2ad8b25061b+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.8
- https://docs.mapbox.com/help/dive-deeper/access-tokens/
- https://docs.mapbox.com/accounts/guides/tokens/
- https://medium.com/@abinjohn1238901/how-i-find-api-disclosure-6a1247c28f24
- https://docs.mapbox.com/api/accounts/tokens/
- https://hackerone.com/reports/74933
- https://docs.mapbox.com/help/glossary/access-token/
- https://docs.mapbox.com/help/dive-deeper/how-to-use-mapbox-securely/
