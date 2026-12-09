---
title: 'weglot-api-key-exposure: Weglot API Key - Exposed'
cve: ''
severity: 中危
type: ''
vendor: ''
product: weglot
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/weglot-api-key-exposure.yaml
biupoc_url: https://poc.biu.life/ti/G7_3i9BpXkWIDMFKiR_xbUdb6ZV7Za3d-VeOKRM4FwqncFgqxarlBXkQO80pHTMheR9aNTUiBFtzUEOu84KNLzqW1w
references:
- https://medium.com/@zx10a/my-first-accepted-hackerone-report-finding-exposed-weglot-api-keys-across-5-targets-fb14ecda869b
- https://www.linkedin.com/posts/om-prakash-op_websecurity-apis-frontend-activity-7420050623066210305--J7D
- https://s4e.io/tools/weglot-api-key-exposed-3259
- https://developers.weglot.com/api/reference
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/25021299517
- https://pentest-tools.com/vulnerabilities-exploits
- https://cve.imfht.com/poc_detail/9a86cfc31a875464c34407c07583d0d502d17c60
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.3
- https://github.com/streaak/keyhacks
- https://developers.weglot.com/javascript/options
---

# weglot-api-key-exposure: Weglot API Key - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G7_3i9BpXkWIDMFKiR_xbUdb6ZV7Za3d-VeOKRM4FwqncFgqxarlBXkQO80pHTMheR9aNTUiBFtzUEOu84KNLzqW1w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：weglot
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

Detected Weglot API key was found exposed in a publicly accessible JavaScript file.

## PoC

```yaml
id: weglot-api-key-exposure

info:
  name: Weglot API Key - Exposed
  author: 0x_Akoko
  severity: medium
  description: |
   Detected Weglot API key was found exposed in a publicly accessible JavaScript file.
  reference:
    - https://developers.weglot.com/api/authentication
    - https://medium.com/@zx10a/my-first-accepted-hackerone-report-finding-exposed-weglot-api-keys-across-5-targets-fb14ecda869b
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="/scripts/weglot.js" || body="/js/weglot.js" || body="Weglot.initialize" && body="api_key"
  tags: exposure,weglot,api-key,secret,js,misconfig

http:
  - method: GET
    path:
      - "{{BaseURL}}/scripts/weglot.js"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "javascript")'
          - 'regex("wg_[a-f0-9]{32,40}", body)'
          - 'contains(body, "Weglot.initialize")'
        condition: and

    extractors:
      - type: regex
        part: body
        regex:
          - 'wg_[a-f0-9]{32,40}'
# digest: 490a004630440220427d36f556eec2129a56bd5ad24c987dbbfa291e5b73d01c33521875838ebb0e022036050f88b4aa0b84fe611d86945d2025e04059e76845d9ec33b9b585fd56c641:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_weglot-api-key-exposure-weglot-api-key-exposed.yaml`](../../pocs/2026/2026_weglot-api-key-exposure-weglot-api-key-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/weglot-api-key-exposure.yaml
- https://medium.com/@zx10a/my-first-accepted-hackerone-report-finding-exposed-weglot-api-keys-across-5-targets-fb14ecda869b
- https://www.linkedin.com/posts/om-prakash-op_websecurity-apis-frontend-activity-7420050623066210305--J7D
- https://s4e.io/tools/weglot-api-key-exposed-3259
- https://developers.weglot.com/api/reference
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/25021299517
- https://pentest-tools.com/vulnerabilities-exploits
- https://cve.imfht.com/poc_detail/9a86cfc31a875464c34407c07583d0d502d17c60
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.3
- https://github.com/streaak/keyhacks
- https://developers.weglot.com/javascript/options
