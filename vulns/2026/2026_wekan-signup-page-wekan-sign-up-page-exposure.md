---
title: 'wekan-signup-page: Wekan Sign Up Page - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: wekan
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wekan-signup-page.yaml
biupoc_url: https://poc.biu.life/ti/4RAU7fJ-zA4XM44dc4jWGM486D0LlPsdmp8mZid6I8sw1W13k-0dy-E9PiFefPNyEMndZYbZj-LfPxOEugh8pbx8Tg
references:
- https://pentest-tools.com/vulnerabilities-exploits/wekan-sign-up-page-exposure_28684
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/wekan-signup-page.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
---

# wekan-signup-page: Wekan Sign Up Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4RAU7fJ-zA4XM44dc4jWGM486D0LlPsdmp8mZid6I8sw1W13k-0dy-E9PiFefPNyEMndZYbZj-LfPxOEugh8pbx8Tg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：wekan
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected exposed Wekan sign-up functionality, indicating that unauthenticated users could access the registration page and potentially create new accounts.

## PoC

```yaml
id: wekan-signup-page

info:
  name: Wekan Sign Up Page - Exposure
  author: DhiyaneshDK
  severity: medium
  description: |
    Detected exposed Wekan sign-up functionality, indicating that unauthenticated users could access the registration page and potentially create new accounts.
  reference:
    - https://wekan.fi/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Wekan"
  tags: wekan,sign-up,register,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/sign-up"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "__meteor_runtime_config__"
          - "Wekan"
        condition: and

      - type: regex
        part: body
        regex:
          - "<link rel=\"stylesheet\".*meteor_css_resource=true"
# digest: 4a0a0047304502202c007421141eff0ac70f1d480b86dbc3a7bf1ec6feb8a2ae3fa3b6fcc391e33a022100c1f80867d71f0ccb92b359971adbc75a33b612288a57a03fb05d4a71964e4524:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_wekan-signup-page-wekan-sign-up-page-exposure.yaml`](../../pocs/2026/2026_wekan-signup-page-wekan-sign-up-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wekan-signup-page.yaml
- https://pentest-tools.com/vulnerabilities-exploits/wekan-sign-up-page-exposure_28684
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/wekan-signup-page.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
