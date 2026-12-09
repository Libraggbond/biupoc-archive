---
title: 'rails-history-exposure: Rails/Ruby Console History - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: rails history exposure
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/rails-history-exposure.yaml
biupoc_url: https://poc.biu.life/ti/k83Uqngq-FA_-F4V5DbdttnF6a6Gt8mv5hOAcfy51L3IBIbu7r6KFSGIqdaf-R-mRaSjNNTW48KCE_q-3buFj-r4jrXPTzc-Aa4
references:
- https://pentest-tools.com/vulnerabilities-exploits/rails-ruby-console-history-exposure_28465
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://cve.imfht.com/poc_detail/22db8bd3d1e34f7208d2b8f43703de1b59f094d6
---

# rails-history-exposure: Rails/Ruby Console History - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k83Uqngq-FA_-F4V5DbdttnF6a6Gt8mv5hOAcfy51L3IBIbu7r6KFSGIqdaf-R-mRaSjNNTW48KCE_q-3buFj-r4jrXPTzc-Aa4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：rails history exposure
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detects exposure of Ruby/Rails console history files (.irb_history and .pry_history) via HTTP. Leakage of these files may disclose sensitive code, credentials, or insight into application logic, increasing the risk of unauthorized access or exploitation.

## PoC

```yaml
id: rails-history-exposure

info:
  name: Rails/Ruby Console History - Exposure
  author: theamanrawat
  severity: medium
  description: |
    Detects exposure of Ruby/Rails console history files (.irb_history and .pry_history) via HTTP. Leakage of these files may disclose sensitive code, credentials, or insight into application logic, increasing the risk of unauthorized access or exploitation.
  reference:
    - https://pry.github.io
    - https://docs.ruby-lang.org/en/2.6.0/IRB.html
  tags: exposure,rails,ruby,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.irb_history"
      - "{{BaseURL}}/.pry_history"

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "User.find", "Rails.application")'
          - '!contains_any(body,"<!DOCTYPE","<html","<script>")'
        condition: and
# digest: 4a0a00473045022100d70a5c0916488b52452dd4ea398283e4987c08d8f30fa502c5a7a30ce16e54a602202319f1a719d17bd19fbf5f84f44b9ef9fa3fc26027755fbe92317207f5a560a1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_rails-history-exposure-rails-ruby-console-history-exposure.yaml`](../../pocs/2026/2026_rails-history-exposure-rails-ruby-console-history-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/rails-history-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/rails-ruby-console-history-exposure_28465
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://cve.imfht.com/poc_detail/22db8bd3d1e34f7208d2b8f43703de1b59f094d6
