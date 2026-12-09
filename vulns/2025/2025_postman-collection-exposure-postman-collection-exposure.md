---
title: 'postman-collection-exposure: Postman Collection Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Postman
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/postman-collection-exposure.yaml
biupoc_url: https://poc.biu.life/ti/w_EQp9luCHNU2BasNN6J3q2XYCYL3bjqFZNFkYROhLXkaMlDrDNhO9_NkFMI2XE6bTOx6KJP6UEkFEJHDwzN
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/postman-collection-exposure.yaml
- https://medium.com/@utkarshporwal24/exposed-postman-collections-ed6086b96ba5
- https://s4e.io/tools/postman-collection-exposure-detection-scanner
- https://infosecwriteups.com/postman-secret-scanning-a-practical-guide-to-finding-exposed-apis-47feabde6843
- https://redhuntlabs.com/blog/leaky-postman-collections-reveal-thousands-of-secrets-wave14-project-resonance/
- https://www.cloudsek.com/blog/postman-data-leaks-the-hidden-risks-lurking-in-your-workspaces
- https://blog.postman.com/engineering/postmans-handling-of-secrets/
- https://trufflesecurity.com/blog/postman-carries-lots-of-secrets
- https://hackread.com/postman-workspaces-leak-api-keys-sensitive-tokens/
---

# postman-collection-exposure: Postman Collection Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w_EQp9luCHNU2BasNN6J3q2XYCYL3bjqFZNFkYROhLXkaMlDrDNhO9_NkFMI2XE6bTOx6KJP6UEkFEJHDwzN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Postman
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detected exposed Postman collection JSON files that contained API endpoints and environment details. These files were publicly accessible and disclosed authentication headers and other sensitive information.

## PoC

```yaml
id: postman-collection-exposure

info:
  name: Postman Collection Exposure
  author: Hamza Sahin
  severity: low
  description: |
    Detected exposed Postman collection JSON files that contained API endpoints and environment details. These files were publicly accessible and disclosed authentication headers and other sensitive information.
  reference:
    - https://medium.com/@utkarshporwal24/exposed-postman-collections-ed6086b96ba5
  classification:
    cwe-id: CWE-538
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.html:"postman.json"
  tags: api,postman,exposure,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/postman.json"
      - "{{BaseURL}}/docs/postman.json"
      - "{{BaseURL}}/api/postman.json"
      - "{{BaseURL}}/postman_collection.json"
      - "{{BaseURL}}/collections/postman.json"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: regex
        part: header
        regex:
          - '(?i)content-type:\s*application/(json|vnd\.postman\.[^;\s]+)'

      - type: regex
        part: body
        regex:
          - '(?i)"info"\s*:\s*\{\s*"name"\s*:\s*".+?"'

      - type: regex
        part: body
        regex:
          - '(?i)"item"\s*:\s*\['

      - type: status
        status:
          - 200
# digest: 490a00463044022004bd3403a9540a9a2816831fdddf3aab459099794b75b547b7b3d2dfb85adfc7022059f1f7d6449337b043f46c0f870dbb102b1b20754992723c88666a415fa5b61a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_postman-collection-exposure-postman-collection-exposure.yaml`](../../pocs/2025/2025_postman-collection-exposure-postman-collection-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/postman-collection-exposure.yaml
- https://medium.com/@utkarshporwal24/exposed-postman-collections-ed6086b96ba5
- https://s4e.io/tools/postman-collection-exposure-detection-scanner
- https://infosecwriteups.com/postman-secret-scanning-a-practical-guide-to-finding-exposed-apis-47feabde6843
- https://redhuntlabs.com/blog/leaky-postman-collections-reveal-thousands-of-secrets-wave14-project-resonance/
- https://www.cloudsek.com/blog/postman-data-leaks-the-hidden-risks-lurking-in-your-workspaces
- https://blog.postman.com/engineering/postmans-handling-of-secrets/
- https://trufflesecurity.com/blog/postman-carries-lots-of-secrets
- https://hackread.com/postman-workspaces-leak-api-keys-sensitive-tokens/
