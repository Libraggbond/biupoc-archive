---
title: 'dokploy-installer: Dokploy Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: dokploy-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dokploy-installer.yaml
biupoc_url: https://poc.biu.life/ti/13OcRUoDhpNS1pHJo5oEB1Ai0oqWNdSOCme6JcI4bOU03cPwfVVEsGAPjsLY89UxqRkqMi-RravQvQ
references:
- https://github.com/Dokploy/dokploy/issues/1752
- https://pentest-tools.com/vulnerabilities-exploits/dokploy-installer-exposure_27000
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dokploy-installer.yaml
---

# dokploy-installer: Dokploy Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/13OcRUoDhpNS1pHJo5oEB1Ai0oqWNdSOCme6JcI4bOU03cPwfVVEsGAPjsLY89UxqRkqMi-RravQvQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：dokploy-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Dokploy is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: dokploy-installer

info:
  name: Dokploy Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Dokploy is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="Dokploy" && body="setup the server"
  tags: misconfig,dokploy,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/register'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Setup the server'
          - 'Dokploy'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100ca47874bb8fce053a412c36a732d88e930ace06519da437090e15ad1d9cb099a0220545214d6c6bf63e415da68077dd9984e0c36451903a0c682481e8f028cefc905:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dokploy-installer-dokploy-installer-exposure.yaml`](../../pocs/2025/2025_dokploy-installer-dokploy-installer-exposure.yaml)


## 参考链接

- https://github.com/Dokploy/dokploy/issues/1752
- https://pentest-tools.com/vulnerabilities-exploits/dokploy-installer-exposure_27000
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dokploy-installer.yaml
