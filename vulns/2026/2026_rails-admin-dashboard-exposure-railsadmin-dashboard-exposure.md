---
title: 'rails-admin-dashboard-exposure: RailsAdmin Dashboard Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RailsAdmin
published: '2026-02-03'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/rails-admin-dashboard-exposure.yaml
biupoc_url: https://poc.biu.life/ti/ZXKlEKO3ihChtxGJ396dB5FLxZN_kuG1ackq2nsktgn2oh1aTJFTz1qXIe5BJ4VG4Bmcjnp7c7jimVcWpPzVd11ypanQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/rails-admin-dashboard-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/railsadmin-dashboard-exposure_28752
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.9
---

# rails-admin-dashboard-exposure: RailsAdmin Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZXKlEKO3ihChtxGJ396dB5FLxZN_kuG1ackq2nsktgn2oh1aTJFTz1qXIe5BJ4VG4Bmcjnp7c7jimVcWpPzVd11ypanQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RailsAdmin
- **收录日期**：2026-02-03
- **PoC 状态**：Public

## 描述

Detected RailsAdmin dashboard was exposed without proper authentication, allowing unauthorized access to data management interface.

## PoC

```yaml
id: rails-admin-dashboard-exposure

info:
  name: RailsAdmin Dashboard Exposure
  author: 0x_Akoko
  severity: high
  description: |
    Detected RailsAdmin dashboard was exposed without proper authentication, allowing unauthorized access to data management interface.
  reference:
    - https://github.com/railsadminteam/rails_admin
  metadata:
    max-request: 2
    verified: true
    shodan-query: http.html:"RailsAdmin"
    fofa-query: body="RailsAdmin"
  tags: rails,admin,exposure,misconfig,panel,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin"
      - "{{BaseURL}}/rails_admin"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Settings</a>", "rails_admin_sidebar", "rails_admin_content")'
          - '!contains_any(body, "Sign in", "Log in", "login_form", "devise")'
        condition: and
# digest: 4a0a00473045022100d4c89185e7016ca4ed319ef8b9b480950d76d2a32b70c46d0ee9cfcc52e5947e02202b336465d4f2750295216399458b2242556363c74f6387c5af2b8a5484c96e97:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_rails-admin-dashboard-exposure-railsadmin-dashboard-exposure.yaml`](../../pocs/2026/2026_rails-admin-dashboard-exposure-railsadmin-dashboard-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/rails-admin-dashboard-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/railsadmin-dashboard-exposure_28752
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.9
