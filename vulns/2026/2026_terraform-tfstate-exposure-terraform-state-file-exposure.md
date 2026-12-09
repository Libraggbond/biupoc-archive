---
title: 'terraform-tfstate-exposure: Terraform State - File Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ''
published: '2026-10-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/terraform-tfstate-exposure.yaml
biupoc_url: https://poc.biu.life/ti/H_42L1LpC5oabgCwXb93kGRV--wUJ5v55zzdWbeiaSiLvXfCckceHQUloxF9OSMG6RISqHZY3SuZIF7QJi7uXxSU2-4y
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/terraform-tfstate-exposure.yaml
---

# terraform-tfstate-exposure: Terraform State - File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H_42L1LpC5oabgCwXb93kGRV--wUJ5v55zzdWbeiaSiLvXfCckceHQUloxF9OSMG6RISqHZY3SuZIF7QJi7uXxSU2-4y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **收录日期**：2026-10-08
- **PoC 状态**：Public

## 描述

A Terraform state file was found exposed on the web server. State files map real world infrastructure to configuration and frequently store resource attributes such as passwords, private keys, database connection strings and access tokens in clear text, so public exposure can leak sensitive credentials for the managed infrastructure.

## PoC

```yaml
id: terraform-tfstate-exposure

info:
  name: Terraform State - File Exposure
  author: ChrisJr404
  severity: high
  description: |
    A Terraform state file was found exposed on the web server. State files map real world infrastructure to configuration and frequently store resource attributes such as passwords, private keys, database connection strings and access tokens in clear text, so public exposure can leak sensitive credentials for the managed infrastructure.
  reference:
    - https://developer.hashicorp.com/terraform/language/state
    - https://developer.hashicorp.com/terraform/language/state/sensitive-data
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-538
  metadata:
    max-request: 2
    google-query: intitle:"index of" "terraform.tfstate"
  tags: exposure,config,terraform,iac,files

http:
  - method: GET
    path:
      - "{{BaseURL}}/terraform.tfstate"
      - "{{BaseURL}}/terraform.tfstate.backup"
    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"outputs"'
          - '"version"'
          - '"resources"'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"
        negative: true

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '"terraform_version"\s*:\s*"([0-9.]+)"'
# digest: 4a0a004730450221009511dc6c44714502fd142fda5a3636e7711e17c58f5326c16060e1080aea7169022034dc42b08bc2f0f581ad87239a5e78121871695f56e1d0444319991eab376349:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_terraform-tfstate-exposure-terraform-state-file-exposure.yaml`](../../pocs/2026/2026_terraform-tfstate-exposure-terraform-state-file-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/terraform-tfstate-exposure.yaml
