---
title: 'python-history-disclosure: Python History File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Python
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/python-history-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/E5ER2gIX2OsWb3EZ3IOLjssXz1iBWkg6BZaFLcnL1oux3iFs0_14TrIbaIfZARVYAUYQEoC4sxjjyWtYVTdU0wNs
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/python-history-disclosure.yaml
- https://s4e.io/tools/python-history-file-disclosure-detection-scanner
- https://insiderthreatmatrix.org/detections/DT134
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://nvd.nist.gov/vuln/detail/CVE-2025-50817
---

# python-history-disclosure: Python History File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E5ER2gIX2OsWb3EZ3IOLjssXz1iBWkg6BZaFLcnL1oux3iFs0_14TrIbaIfZARVYAUYQEoC4sxjjyWtYVTdU0wNs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Python
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected exposed .python_history files on web servers.These files contained Python REPL command history that could have leaked sensitive information such as credentials, API keys, internal paths, database queries, and system commands.

## PoC

```yaml
id: python-history-disclosure

info:
  name: Python History File Disclosure
  author: pussycat0x
  severity: low
  description: |
    Detected exposed .python_history files on web servers.These files contained Python REPL command history that could have leaked sensitive information such as credentials, API keys, internal paths, database queries, and system commands.
  classification:
    cwe-id: CWE-538
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
  metadata:
    max-request: 1
    verified: true
  tags: exposure,python,config,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.python_history"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(body, "import ", "from ", "print(", "def ", "class ", ">>>", "exit()", "quit()", "pip install", "python -")'
          - 'contains_all(header, "application/octet-stream", "Server: SimpleHTTP")'
        condition: and
# digest: 490a0046304402200d580a47263cf2edf2ee2d18791a571f99fdcaee3c865f44c0a0cbe5ec7109750220143a8c1b1a03a676c9fe6121d37509a0e9a28894f9832a87cd4553231b9e4cea:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_python-history-disclosure-python-history-file-disclosure.yaml`](../../pocs/2026/2026_python-history-disclosure-python-history-file-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/python-history-disclosure.yaml
- https://s4e.io/tools/python-history-file-disclosure-detection-scanner
- https://insiderthreatmatrix.org/detections/DT134
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://nvd.nist.gov/vuln/detail/CVE-2025-50817
