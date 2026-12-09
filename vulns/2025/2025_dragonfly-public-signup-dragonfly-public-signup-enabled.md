---
title: 'dragonfly-public-signup: DragonFly Public - Signup Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: dragonfly-public-signup
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dragonfly-public-signup.yaml
biupoc_url: https://poc.biu.life/ti/ririWIOMxmhtC4T7b8bn8-RMfQmHeqy9fqNoFFLaDoM0Z5UDZu7pP2PRiVq7mYkHE6VAjgYfq7eE8R2VHugrB_knFBzeBXMR
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dragonfly-public-signup.yaml
---

# dragonfly-public-signup: DragonFly Public - Signup Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ririWIOMxmhtC4T7b8bn8-RMfQmHeqy9fqNoFFLaDoM0Z5UDZu7pP2PRiVq7mYkHE6VAjgYfq7eE8R2VHugrB_knFBzeBXMR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：dragonfly-public-signup
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Dragonfly public registration is enabled was discovered.

## PoC

```yaml
id: dragonfly-public-signup

info:
  name: DragonFly Public - Signup Enabled
  author: DhiyaneshDK
  severity: high
  description: |
    Dragonfly public registration is enabled was discovered.
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="logo-dragonfly.png"
  tags: dragonfly,misconfig,register,signup,vuln

variables:
  username: "{{rand_base(6)}}"
  password: "{{rand_base(8)}}"
  email: "{{randstr}}@{{rand_base(5)}}.com"

http:
  - raw:
      - |
        POST /api/v1/users/signup HTTP/1.1
        Host: {{Hostname}}
        Content-Type: application/json;charset=UTF-8

        {"name":"{{username}}","password":"{{password}}","email":"{{email}}","passwordT":"{{password}}"}

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"id":'
          - '"created_at":'
          - '"updated_at":'
          - '"state":'
        condition: and

      - type: word
        part: content_type
        words:
          - "application/json"

      - type: status
        status:
          - 200

    extractors:
      - type: dsl
        dsl:
          - '"username: "+ username'
          - '"password: "+ password'
# digest: 4a0a004730450221008ac1d151786ebb35f4aeddc59e720624d377b6baf46a9beba057df783be6aae702206d387f1f267a082df0a3cc7e28028a4e5100c85fb3032e2b3624503cad7774f7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dragonfly-public-signup-dragonfly-public-signup-enabled.yaml`](../../pocs/2025/2025_dragonfly-public-signup-dragonfly-public-signup-enabled.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dragonfly-public-signup.yaml
