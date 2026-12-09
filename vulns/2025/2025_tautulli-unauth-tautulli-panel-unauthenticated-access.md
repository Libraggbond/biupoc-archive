---
title: 'tautulli-unauth: Tautulli Panel - Unauthenticated Access'
cve: ''
severity: 中危
type: ''
vendor: tautulli
product: tautulli
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/unauth/tautulli-unauth.yaml
biupoc_url: https://poc.biu.life/ti/44YVJpHGl8h1OcBahSAW1kZI0UvmGjuu-0EAHzZqa7eXIb8V9iorV__AFJMv_bwWa_9UKKvlr3YquOcpx4PtuFdW9wMlFA
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/unauth/tautulli-unauth.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://nvd.nist.gov/vuln/detail/CVE-2025-58760
- https://github.com/Tautulli/Tautulli/security/advisories/GHSA-8g4r-8f3f-hghp
- https://www.reddit.com/r/PleX/comments/1sarp7b/serious_vulnerabilities_just_fixed_in_tautulli/
---

# tautulli-unauth: Tautulli Panel - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/44YVJpHGl8h1OcBahSAW1kZI0UvmGjuu-0EAHzZqa7eXIb8V9iorV__AFJMv_bwWa_9UKKvlr3YquOcpx4PtuFdW9wMlFA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：tautulli
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: tautulli-unauth

info:
  name: Tautulli Panel - Unauthenticated Access
  author: ritikchaddha
  severity: medium
  classification:
    cpe: cpe:2.3:a:tautulli:tautulli:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: tautulli
    product: tautulli
    shodan-query:
      - title:"Tautulli - Home"
      - http.title:"tautulli"
      - http.title:"tautulli - home"
    fofa-query:
      - title="tautulli - home"
      - title="tautulli"
    google-query:
      - intitle:"tautulli"
      - intitle:"tautulli - home"
  tags: panel,misconfig,tautulli,unauth,exposure,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/home"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Tautulli - Home'
          - 'Libraries</a>'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450221008e8401a6dd45298572834589d7d20a58c944114365bac0c9d73f5d526f8511a602201597be0fd4ce7a0b94b8e363c166b756a4dc5001ceb2eb83852877d97aeaf196:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tautulli-unauth-tautulli-panel-unauthenticated-access.yaml`](../../pocs/2025/2025_tautulli-unauth-tautulli-panel-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/unauth/tautulli-unauth.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/unauth/tautulli-unauth.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://nvd.nist.gov/vuln/detail/CVE-2025-58760
- https://github.com/Tautulli/Tautulli/security/advisories/GHSA-8g4r-8f3f-hghp
- https://www.reddit.com/r/PleX/comments/1sarp7b/serious_vulnerabilities_just_fixed_in_tautulli/
