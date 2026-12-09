---
title: 'rails-database-config: Ruby on Rails Database Configuration File - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Ruby on Rails
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/rails-database-config.yaml
biupoc_url: https://poc.biu.life/ti/5Ud15KNsRmK08gmCweaqNSUK3UpIVUwkgUgM960vLf7BDJuZxk6LFehaWpR1SjuVecet1zcbt_1H2C_SxdRUPy7T37hi5FSfJXfJ33aEVK2uVVg7Kw
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/rails-database-config.yaml
- https://github.com/rix4uni/custom-nuclei-templates/blob/main/rails-database-config.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/sobinge/nuclei-templates
- https://github.com/Elsfa7-110/kenzer-templates
---

# rails-database-config: Ruby on Rails Database Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5Ud15KNsRmK08gmCweaqNSUK3UpIVUwkgUgM960vLf7BDJuZxk6LFehaWpR1SjuVecet1zcbt_1H2C_SxdRUPy7T37hi5FSfJXfJ33aEVK2uVVg7Kw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Ruby on Rails
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ruby on Rails database configuration file was detected, which may contain database credentials.

## PoC

```yaml
id: rails-database-config

info:
  name: Ruby on Rails Database Configuration File - Detect
  author: pdteam,geeknik
  severity: high
  description: Ruby on Rails database configuration file was detected, which may contain database credentials.
  reference:
    - https://guides.rubyonrails.org/configuring.html#configuring-a-database
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,rails,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config/database.yml"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "adapter:"
          - "database:"
          - "production:"
        condition: and
        part: body

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fbaa561ab277ef35aa798fb0cdd54744bf1045205ab5a559b8563565065e8a50022070f550eb733603a90fc24b3a0a0659ae2fcfa032c94edea0eb27469ea9a2731a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rails-database-config-ruby-on-rails-database-configuration-file-detect.yaml`](../../pocs/2025/2025_rails-database-config-ruby-on-rails-database-configuration-file-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/rails-database-config.yaml
- https://github.com/rix4uni/custom-nuclei-templates/blob/main/rails-database-config.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/sobinge/nuclei-templates
- https://github.com/Elsfa7-110/kenzer-templates
