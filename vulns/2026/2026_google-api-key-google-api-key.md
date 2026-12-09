---
title: 'google-api-key: Google API Key'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Google API Key
published: '2026-08-18'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/google/google-api-key.yaml
biupoc_url: https://poc.biu.life/ti/1vF9xwRtKvYLojW0LmvC7T7YcOmY2JaEE5Bre5-iGoFsDLBeXg0fjoVwVKQZWKYLdxE
references:
- https://googleapis.dev/google-auth-library/latest/providers/google.json
- https://www.googleapis.com/auth/cloud-platform
- https://cloud.google.com/docs/authentication
- https://developers.google.com/identity/protocols/google-auth-protocol
---

# google-api-key: Google API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1vF9xwRtKvYLojW0LmvC7T7YcOmY2JaEE5Bre5-iGoFsDLBeXg0fjoVwVKQZWKYLdxE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Google API Key
- **收录日期**：2026-08-18
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: google-api-key

info:
  name: Google API Key
  author: Swissky
  severity: low
  reference:
    - https://cloud.google.com/docs/authentication/api-keys#securing
    - https://support.google.com/googleapi/answer/6310037
  metadata:
    max-request: 2
  tags: exposure,token,google,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/hopfully404"

    extractors:
      - type: regex
        part: body
        regex:
          - "AIza[0-9A-Za-z\\-_]{35}"
# digest: 4a0a0047304502200964013ba1aabd988fb02bc8be6867545ad4eafb321b3a1e1c19a6d78f42df02022100ff3f6daf6842ed15d341c22a519af5dca27ddb2d7d994f68f8e69676f118a77d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_google-api-key-google-api-key.yaml`](../../pocs/2026/2026_google-api-key-google-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/google/google-api-key.yaml
- https://googleapis.dev/google-auth-library/latest/providers/google.json
- https://www.googleapis.com/auth/cloud-platform
- https://cloud.google.com/docs/authentication
- https://developers.google.com/identity/protocols/google-auth-protocol
