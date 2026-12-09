---
title: 'unauthenticated-opencode-web: OpenCode Web - Unauthenticated Access'
cve: ''
severity: 中危
type: ''
vendor: opencode
product: OpenCode Web
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-opencode-web.yaml
biupoc_url: https://poc.biu.life/ti/4nqLqGFuAlCHpN5zXqHWn1U7r5pQe4tWwySb525Sbazngu5UW6tqqcXRsJFx58i1abMWRqaEuaO5MjNeMaNQHvOwed-8GbSR4qBj0A
references:
- https://github.com/anomalyco/opencode/security/advisories/GHSA-vxw4-wv6m-9hhh
- https://cy.md/opencode-rce/
- https://pentest-tools.com/vulnerabilities-exploits/opencode-web-unauthenticated-access_29279
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-opencode-web.yaml
- https://news.ycombinator.com/item?id=46581095
- https://www.thehackerwire.com/opencode-agent-rce-via-unauthenticated-local-server/
- https://opencode.ai/docs/web/
- https://pentest-tools.com/vulnerabilities-exploits/opencode-10216-unauthenticated-remote-code-execution_28762
---

# unauthenticated-opencode-web: OpenCode Web - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4nqLqGFuAlCHpN5zXqHWn1U7r5pQe4tWwySb525Sbazngu5UW6tqqcXRsJFx58i1abMWRqaEuaO5MjNeMaNQHvOwed-8GbSR4qBj0A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：OpenCode Web
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

Unauthenticated network access to the OpenCode web interface was detected. When the OpenCode web server is started without setting the OPENCODE_SERVER_PASSWORD environment variable, the server is completely unsecured.

## PoC

```yaml
id: unauthenticated-opencode-web

info:
  name: OpenCode Web - Unauthenticated Access
  author: Kazgangap
  severity: medium
  description: |
    Unauthenticated network access to the OpenCode web interface was detected. When the OpenCode web server is started without setting the OPENCODE_SERVER_PASSWORD environment variable, the server is completely unsecured.
  reference:
    - https://opencode.ai/docs/tr/web/
  metadata:
    verified: true
    max-request: 1
    vendor: opencode
    product: opencode
    shodan-query: http.html:"opencode"
    fofa-query: body="opencode"
  tags: config,unauth,opencode,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/Lw/session/"

    redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "<title>OpenCode</title>", "opencode-theme-id")'
          - 'status_code == 200'
        condition: and
# digest: 490a00463044022005f252aac448612ba8ef206eb62d56214998c348e009255c589bd2c80f079bb502207d728ba61f68b7de922f7d8cfbf41a8649de64ac9196a6d512d5bbe7ebf210f2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_unauthenticated-opencode-web-opencode-web-unauthenticated-access.yaml`](../../pocs/2026/2026_unauthenticated-opencode-web-opencode-web-unauthenticated-access.yaml)


## 参考链接

- https://github.com/anomalyco/opencode/security/advisories/GHSA-vxw4-wv6m-9hhh
- https://cy.md/opencode-rce/
- https://pentest-tools.com/vulnerabilities-exploits/opencode-web-unauthenticated-access_29279
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-opencode-web.yaml
- https://news.ycombinator.com/item?id=46581095
- https://www.thehackerwire.com/opencode-agent-rce-via-unauthenticated-local-server/
- https://opencode.ai/docs/web/
- https://pentest-tools.com/vulnerabilities-exploits/opencode-10216-unauthenticated-remote-code-execution_28762
