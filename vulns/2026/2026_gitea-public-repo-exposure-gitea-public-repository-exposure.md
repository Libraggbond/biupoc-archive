---
title: 'gitea-public-repo-exposure: Gitea Public Repository - Exposure'
cve: ''
severity: 低危
type: ''
vendor: gitea
product: Gitea Public Repository
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitea-public-repo-exposure.yaml
biupoc_url: https://poc.biu.life/ti/KxpIzBrqVc6k4m0uW--NxQ44pszNKZafyjlI_SnTD5l3mze_oUKf4tyxta7kwPkKrtXVRZEe3Z0EWFWxiOM8R8EC1EGWF8fM2jE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitea-public-repo-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/gitea-public-repository-exposure_28693
---

# gitea-public-repo-exposure: Gitea Public Repository - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KxpIzBrqVc6k4m0uW--NxQ44pszNKZafyjlI_SnTD5l3mze_oUKf4tyxta7kwPkKrtXVRZEe3Z0EWFWxiOM8R8EC1EGWF8fM2jE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Gitea Public Repository
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected publicly accessible Gitea instances exposing repository listings and user information without authentication.

## PoC

```yaml
id: gitea-public-repo-exposure

info:
  name: Gitea Public Repository - Exposure
  author: theamanrawat
  severity: low
  description: |
    Detected publicly accessible Gitea instances exposing repository listings and user information without authentication.
  reference:
    - https://gitea.io/
    - https://docs.gitea.io/en-us/
  metadata:
    shodan-query: http.title:"Gitea"
    fofa-query: title="Gitea"
  tags: gitea,exposure,misconfig,git,vuln

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}/explore/repos"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(to_lower(body), "explore repositories", "gitea")'
        condition: and
        internal: true

  - method: GET
    path:
      - "{{BaseURL}}/api/v1/repos/search?q=&limit=50"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "\"data\":", "\"clone_url\":", "\"full_name\":")'
        condition: and
# digest: 490a004630440220389ba91c8854022c6a49fd092b913cd833639222fc5642192592cead199c194f022038baf73097cb43ae6b4faa5fd22422355a515eab90aa8be877d10db5d940e8ee:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_gitea-public-repo-exposure-gitea-public-repository-exposure.yaml`](../../pocs/2026/2026_gitea-public-repo-exposure-gitea-public-repository-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitea-public-repo-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/gitea-public-repository-exposure_28693
