---
title: 'javascript-env: JavaScript Environment Configuration - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: javascript-env
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/javascript-env.yaml
biupoc_url: https://poc.biu.life/ti/5xr_aSjO_rugrt-O7--X3JF80gOH5gTxg-H1YzNiTpl8_Bnk70xdw_ODEbo06xeYhZ3lZ6upbREa7gWPD-l2eFrbsMVPdSUkHixp46cry2U
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/javascript-env.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.2
- https://nuclei-templates.com/vulnerability/dast/
- https://pentest-tools.com/vulnerabilities-exploits/javascript-environment-configuration_26082
---

# javascript-env: JavaScript Environment Configuration - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5xr_aSjO_rugrt-O7--X3JF80gOH5gTxg-H1YzNiTpl8_Bnk70xdw_ODEbo06xeYhZ3lZ6upbREa7gWPD-l2eFrbsMVPdSUkHixp46cry2U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：javascript-env
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Multiple common JavaScript environment configuration files were detected.

## PoC

```yaml
id: javascript-env

info:
  name: JavaScript Environment Configuration - Detect
  author: pdp,geeknik,hetyh,s4e-io
  severity: low
  description: Multiple common JavaScript environment configuration files were detected.
  metadata:
    max-request: 8
  tags: javascript,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/env.js"
      - "{{BaseURL}}/env.development.js"
      - "{{BaseURL}}/env.production.js"
      - "{{BaseURL}}/env.test.js"
      - "{{BaseURL}}/env.dev.js"
      - "{{BaseURL}}/env.prod.js"
      - "{{BaseURL}}/__ENV.js"
      - "{{BaseURL}}/env-config.js"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: dsl
        dsl:
          - "contains(tolower(content_type), 'application/javascript')"

      - type: word
        part: body
        words:
          - "module.exports"
          - "const audience"
          - "const domain"
          - "NODE_ENV"
          - "LOG_LEVEL"
          - "TOKEN"
          - "KEY"
          - "PASSWORD"
          - "VERSION"
          - "window.__ENV ="
        condition: or

      - type: word
        part: body
        words:
          - "Bootstrap"
          - "jQuery"
          - "CSS TRANSITION SUPPORT"
          - "is_ad_blocked"
        condition: or
        negative: true
# digest: 4b0a00483046022100a40edadbd8c815a585aba9c8fc84b4f1f23d4ae9f89924af8fbdfcb090b49032022100e670cc4c4f817c067cb5f9138363402318da960cabfb0b962dcd6fcb6f8408ff:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_javascript-env-javascript-environment-configuration-detect.yaml`](../../pocs/2025/2025_javascript-env-javascript-environment-configuration-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/javascript-env.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/javascript-env.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.2
- https://nuclei-templates.com/vulnerability/dast/
- https://pentest-tools.com/vulnerabilities-exploits/javascript-environment-configuration_26082
