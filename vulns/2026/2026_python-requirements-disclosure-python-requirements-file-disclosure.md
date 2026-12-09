---
title: 'python-requirements-disclosure: Python Requirements File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Python Requirements
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/python-requirements-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/RNCJ7PBClwPcKzWCYp87fwoE0X4HXwELVSUJ2qBXSxbNsj8PgLhsU01LNUSrdadJulVNeAcOMCf3XPmpFIl4Rst3z7Nx2MSJ
references:
- https://pentest-tools.com/vulnerabilities-exploits/python-requirements-file-disclosure_28459
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposures/files/python-requirements-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/b49ef26400582401fd5f772af754a0bdaaf252bf
---

# python-requirements-disclosure: Python Requirements File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RNCJ7PBClwPcKzWCYp87fwoE0X4HXwELVSUJ2qBXSxbNsj8PgLhsU01LNUSrdadJulVNeAcOMCf3XPmpFIl4Rst3z7Nx2MSJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Python Requirements
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected Python requirements.txt file. This file contains Python package dependencies and versions that could reveal technology stack, vulnerable package versions, and internal dependencies.

## PoC

```yaml
id: python-requirements-disclosure

info:
  name: Python Requirements File Disclosure
  author: 0x_Akoko
  severity: low
  description: |
    Detected Python requirements.txt file. This file contains Python package dependencies and versions that could reveal technology stack, vulnerable package versions, and internal dependencies.
  reference:
    - https://pip.pypa.io/en/stable/reference/requirements-file-format/
  classification:
    cwe-id: CWE-538
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
  metadata:
    verified: true
    max-request: 4
    google-query: intitle:"index of" "requirements.txt"
  tags: exposure,python,config,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/requirements.txt"
      - "{{BaseURL}}/requirements/requirements.txt"
      - "{{BaseURL}}/app/requirements.txt"
      - "{{BaseURL}}/src/requirements.txt"

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "text/plain")'
          - 'contains_any(body, "==", ">=", "<=", "~=")'
          - '!contains(body, "<!DOCTYPE") && !contains(body, "<html") && !contains(body, "{\"props\"") && !contains(body, "<script")'
          - 'len(body) > 10 && len(body) < 20000'
        condition: and
# digest: 4a0a00473045022100d2eab22323081fbf625b890bbd61bc48778ac2fba972a6c97a5094f0470b4d4902201b43b7f60e9c20aa54c6db2af2e78b38665e526fc072d46330da141ae59d88fa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_python-requirements-disclosure-python-requirements-file-disclosure.yaml`](../../pocs/2026/2026_python-requirements-disclosure-python-requirements-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/python-requirements-disclosure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/python-requirements-file-disclosure_28459
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposures/files/python-requirements-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/b49ef26400582401fd5f772af754a0bdaaf252bf
