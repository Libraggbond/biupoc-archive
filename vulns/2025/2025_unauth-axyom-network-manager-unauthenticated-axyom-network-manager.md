---
title: 'unauth-axyom-network-manager: Unauthenticated Axyom Network Manager'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Axyom Network Manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-axyom-network-manager.yaml
biupoc_url: https://poc.biu.life/ti/iX1QgO9F4CiVZMhw42LZMdGDLer2FA6RBmW1a0SEEMerGLrgFn99jz9YvmW_gUwSd_9CDI4szw0i_GmCLGXH5P5zbuG2TDlj4Fx82zvN
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauth-axyom-network-manager.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=664db2c449b5ab8b0cbeb93d3be406274b2a92d8+69
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.7
---

# unauth-axyom-network-manager: Unauthenticated Axyom Network Manager

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iX1QgO9F4CiVZMhw42LZMdGDLer2FA6RBmW1a0SEEMerGLrgFn99jz9YvmW_gUwSd_9CDI4szw0i_GmCLGXH5P5zbuG2TDlj4Fx82zvN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Axyom Network Manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Axyom Network Manager exposed.

## PoC

```yaml
id: unauth-axyom-network-manager

info:
  name: Unauthenticated Axyom Network Manager
  author: pussycat0x
  severity: high
  description: Axyom Network Manager exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Axyom Network Manager"
  tags: misconfig,axyom,exposure,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/home"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Axyom Network Manager'

      - type: status
        status:
          - 200
# digest: 4a0a004730450220492d7f8ba2042180ec8e2f93a33b3089cb927f8f5ccd828f732c50c474dccc0b022100cca987be8d648aa64317554da0babc55c1ca59147e8e8b603ebd77bc17372f99:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-axyom-network-manager-unauthenticated-axyom-network-manager.yaml`](../../pocs/2025/2025_unauth-axyom-network-manager-unauthenticated-axyom-network-manager.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-axyom-network-manager.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauth-axyom-network-manager.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=664db2c449b5ab8b0cbeb93d3be406274b2a92d8+69
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.7
