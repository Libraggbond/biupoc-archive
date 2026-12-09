---
title: 'next-js-config-file: Next JS Config - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Next JS Config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/next-js-config-file.yaml
biupoc_url: https://poc.biu.life/ti/2GytpU9nEhf9E02dV4YrDjKI3JXiBkPTM57ECYDUW1L72j3K2lNXYVUDd8KxsnQjAO0zg0ObpaUrKhdisrAEvHZuH5Bb1vc
references:
- https://pentest-tools.com/vulnerabilities-exploits/next-js-config-file-disclosure_26899
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
---

# next-js-config-file: Next JS Config - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2GytpU9nEhf9E02dV4YrDjKI3JXiBkPTM57ECYDUW1L72j3K2lNXYVUDd8KxsnQjAO0zg0ObpaUrKhdisrAEvHZuH5Bb1vc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Next JS Config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Next JS Config file is exposed.

## PoC

```yaml
id: next-js-config-file

info:
  name: Next JS Config - File Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    Next JS Config file is exposed.
  reference:
    - https://nextjs.org/docs/app/api-reference/config/next-config-js
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"next.config.js"
  tags: exposure,files,nextjs,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/next.config.js'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'nextConfig'
          - 'module.exports ='
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 4a0a0047304502205c4508bd68905d224dd1a9f1af0dbc6bb2501d38b6ebc23fe93c2e344b4fc9550221008ddb77dfba216bfea4ab6dd019d5bb1c01fe300cb1e70552cfaf71c407fa3f6f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_next-js-config-file-next-js-config-file-disclosure.yaml`](../../pocs/2025/2025_next-js-config-file-next-js-config-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/next-js-config-file.yaml
- https://pentest-tools.com/vulnerabilities-exploits/next-js-config-file-disclosure_26899
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
