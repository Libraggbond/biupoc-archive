---
title: 'setup-github-enterprise: Setup GitHub Enterprise - Detect'
cve: ''
severity: ''
type: ''
vendor: github
product: Setup GitHub Enterprise
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/setup-github-enterprise.yaml
biupoc_url: https://poc.biu.life/ti/7l-bzPsireB_UiJK1lWY7sbRcra43hLH-Ua-7jDeJuoQoZLbeaUCTo3sJZ53R86uKp3X6z_wyLdsBTx9kOs7sZ9giF_npwk
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/commits?after=020a63005af58a389fec3af0d5c55ef987da8af9+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.7
- https://docs.github.com/en/enterprise-server@3.15/get-started/onboarding/getting-started-with-github-enterprise-server
- https://docs.github.com/en/enterprise-server@3.16/admin/installing-your-enterprise-server
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/misconfiguration
---

# setup-github-enterprise: Setup GitHub Enterprise - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7l-bzPsireB_UiJK1lWY7sbRcra43hLH-Ua-7jDeJuoQoZLbeaUCTo3sJZ53R86uKp3X6z_wyLdsBTx9kOs7sZ9giF_npwk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Setup GitHub Enterprise
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: setup-github-enterprise

info:
  name: Setup GitHub Enterprise - Detect
  author: tess
  severity: unknown
  classification:
    cpe: cpe:2.3:a:github:enterprise_server:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: github
    product: enterprise_server
    shodan-query: http.favicon.hash:-1373456171
  tags: misconfig,installer,github,setup,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/setup/start'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Setup GitHub Enterprise"
          - "Install GitHub Enterprise"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a0048304602210093dab6c9eb94d9d4ccb0d152b18f74f61b4e6b5dee0cc23e4fe65a7cdc105303022100b56127c6e6572afb5cd8c1a1fbd19b0861410f232ee9d96ece1d215306331580:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_setup-github-enterprise-setup-github-enterprise-detect.yaml`](../../pocs/2025/2025_setup-github-enterprise-setup-github-enterprise-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/setup-github-enterprise.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/commits?after=020a63005af58a389fec3af0d5c55ef987da8af9+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.7
- https://docs.github.com/en/enterprise-server@3.15/get-started/onboarding/getting-started-with-github-enterprise-server
- https://docs.github.com/en/enterprise-server@3.16/admin/installing-your-enterprise-server
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/misconfiguration
