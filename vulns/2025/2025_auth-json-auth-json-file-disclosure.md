---
title: 'auth-json: Auth.json File - Disclosure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: auth json
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/auth-json.yaml
biupoc_url: https://poc.biu.life/ti/XkXbfAGshvAc2lk_34fqMDSk70xXygVvESOPmkQeDgifsgrqQqAW00urSgsTxQjL-vZNSe21-8ec1w
references:
- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/a3623bb0037dd4ca99461f4ff13654f59237fd21/http/exposures/files/auth-json.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/auth-json.yaml
- https://s4e.io/tools/auth-json-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://www.acunetix.com/vulnerabilities/web/unprotected-json-file-leaking-secrets/
- https://www.invicti.com/web-application-vulnerabilities/unprotected-json-file-leaking-secrets
---

# auth-json: Auth.json File - Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XkXbfAGshvAc2lk_34fqMDSk70xXygVvESOPmkQeDgifsgrqQqAW00urSgsTxQjL-vZNSe21-8ec1w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：auth json
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

auth.json file is exposed.

## PoC

```yaml
id: auth-json

info:
  name: Auth.json File - Disclosure
  author: DhiyaneshDk
  severity: high
  description: auth.json file is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"auth.json"
  tags: devops,exposure,files,auth,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/auth.json"

    matchers-condition: or
    matchers:
      - type: word
        part: body
        words:
          - '"http-basic": {'
          - '"username":'
          - '"password":'
        condition: and

      - type: word
        part: body
        words:
          - '"github-oauth": {'
          - '"github.com":'
        condition: and

      - type: word
        part: body
        words:
          - '"bitbucket-oauth":'
          - '"consumer-key":'
          - '"consumer-secret":'
        condition: and
# digest: 4a0a0047304502200a78edc4bf6db34869337c785646dff584f09728075cbe10f54ee9a6f828dd26022100a3a9ae18fd5346c97315de76ca7536c2c7a1869b13c4eb0fed9bd9732c970620:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_auth-json-auth-json-file-disclosure.yaml`](../../pocs/2025/2025_auth-json-auth-json-file-disclosure.yaml)


## 参考链接

- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/a3623bb0037dd4ca99461f4ff13654f59237fd21/http/exposures/files/auth-json.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/auth-json.yaml
- https://s4e.io/tools/auth-json-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://www.acunetix.com/vulnerabilities/web/unprotected-json-file-leaking-secrets/
- https://www.invicti.com/web-application-vulnerabilities/unprotected-json-file-leaking-secrets
