---
title: 'laravel-clockwork-exposure: Laravel Clockwork - Sensitive Information Exposure'
cve: ''
severity: 中危
type: ''
vendor: laravel
product: laravel
published: '2026-06-17'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-clockwork-exposure.yaml
biupoc_url: https://poc.biu.life/ti/ZFRvWlTj8TO7TECVh4BUutF4LmFmgpSyNmmPh6nefNHImhNP9vRdZf8RzDizumCMmuMGXrmCNshEYlz1sm0-5U3G8KOuaRcoGoLPWSADpWm1iulhsNE
references: []
---

# laravel-clockwork-exposure: Laravel Clockwork - Sensitive Information Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZFRvWlTj8TO7TECVh4BUutF4LmFmgpSyNmmPh6nefNHImhNP9vRdZf8RzDizumCMmuMGXrmCNshEYlz1sm0-5U3G8KOuaRcoGoLPWSADpWm1iulhsNE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：laravel
- **收录日期**：2026-06-17
- **PoC 状态**：Public

## 描述

Laravel Clockwork (itsgoingd/clockwork) was detected as enabled and publicly accessible. When left active in production, it exposes SQL queries, request data, session variables, mail logs, and application internals to any visitor.

## PoC

```yaml
id: laravel-clockwork-exposure

info:
  name: Laravel Clockwork - Sensitive Information Exposure
  author: moamenbasel
  severity: medium
  description: |
    Laravel Clockwork (itsgoingd/clockwork) was detected as enabled and publicly accessible. When left active in production, it exposes SQL queries, request data, session variables, mail logs, and application internals to any visitor.
  remediation: |
    Disable Clockwork in production by setting CLOCKWORK_ENABLE=false in the .env file or removing the package from production dependencies.
  reference:
    - https://github.com/itsgoingd/clockwork
    - https://underground.works/clockwork/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"clockwork" html:"laravel"
  tags: laravel,clockwork,misconfig,exposure

http:
  - method: GET
    path:
      - "{{BaseURL}}/__clockwork"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"__meta":'
          - '"toolbar":'
        condition: and

      - type: word
        part: content_type
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100cba28f870252adc8e83b5c0377b1bbee01ab59062955b36bf5f9800c6adf0d17022100b17237c059c3831329cae6949531a1aef32b9a978d1796a9625373d2e94eb171:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_laravel-clockwork-exposure-laravel-clockwork-sensitive-information-exposure.yaml`](../../pocs/2026/2026_laravel-clockwork-exposure-laravel-clockwork-sensitive-information-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-clockwork-exposure.yaml
- 无
