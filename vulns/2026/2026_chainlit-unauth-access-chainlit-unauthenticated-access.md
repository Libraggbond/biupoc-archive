---
title: 'chainlit-unauth-access: Chainlit - Unauthenticated Access'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Chainlit
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/chainlit-unauth-access.yaml
biupoc_url: https://poc.biu.life/ti/5TNEl-pPBK36B3Vx-R96KnqvephL2AiUBtpAQWDChf3_k5GjpPCB-1guS1qBTptq1tRXlIBh8SS3Li44gmpqBbwaUQQE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/chainlit-unauth-access.yaml
- https://pentest-tools.com/vulnerabilities-exploits/chainlit-unauthenticated-access_29198
- https://docs.chainlit.io/authentication/overview
- https://github.com/projectdiscovery/nuclei-templates
- https://cloud.projectdiscovery.io/?template=chainlit-unauth-access
---

# chainlit-unauth-access: Chainlit - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5TNEl-pPBK36B3Vx-R96KnqvephL2AiUBtpAQWDChf3_k5GjpPCB-1guS1qBTptq1tRXlIBh8SS3Li44gmpqBbwaUQQE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Chainlit
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

Detects Chainlit AI chatbot instances with no authentication, leaving the entire app publicly accessible by default.

## PoC

```yaml
id: chainlit-unauth-access

info:
  name: Chainlit - Unauthenticated Access
  author: pussycat0x
  severity: low
  description: |
    Detects Chainlit AI chatbot instances with no authentication, leaving the entire app publicly accessible by default.
  reference:
    - https://github.com/chainlit/chainlit
    - https://docs.chainlit.io/authentication/overview
  metadata:
    verified: true
    max-request: 3
    shodan-query: title:"Chainlit"
  tags: chainlit,unauth,misconfig,ai,llm,exposure

flow: http(1) && http(2)

http:
  - raw:
      - |
        GET / HTTP/1.1
        Host: {{Hostname}}
        Accept: application/json

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains(body, 'Chainlit/chainlit')"
        condition: and
        internal: true

  - raw:
      - |
        GET /project/settings HTTP/1.1
        Host: {{Hostname}}
        Accept: application/json

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains_all(body, 'userEnv','ui','mcp')"
        condition: and
# digest: 4a0a0047304502202a787796e0a7ff4d0386cd8f930d98062d4d940c69ed9623e9e8f96a719de057022100cd650f86e7291af4fd2690b424180c910202878a49c2faf87cffcd1b2badaeaf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_chainlit-unauth-access-chainlit-unauthenticated-access.yaml`](../../pocs/2026/2026_chainlit-unauth-access-chainlit-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/chainlit-unauth-access.yaml
- https://pentest-tools.com/vulnerabilities-exploits/chainlit-unauthenticated-access_29198
- https://docs.chainlit.io/authentication/overview
- https://github.com/projectdiscovery/nuclei-templates
- https://cloud.projectdiscovery.io/?template=chainlit-unauth-access
