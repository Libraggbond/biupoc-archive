---
title: 'buildpath-file-disclosure: .buildpath - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: buildpath
published: '2025-12-12'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/buildpath-file-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/F0Zc_5ZX_YhWLJX4oJEQwXDybxYZWBzWI8qOoDFqhbOXxeFp5xeSXySLX7c83GdyP6isVaRJ3cR7oMa7NeJVAw
references:
- https://pentest-tools.com/vulnerabilities-exploits/buildpath-file-disclosure_28306
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/buildpath-file-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20141526078
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
---

# buildpath-file-disclosure: .buildpath - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F0Zc_5ZX_YhWLJX4oJEQwXDybxYZWBzWI8qOoDFqhbOXxeFp5xeSXySLX7c83GdyP6isVaRJ3cR7oMa7NeJVAw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：buildpath
- **收录日期**：2025-12-12
- **PoC 状态**：Public

## 描述

Publicly accessible /.buildpath configuration file was detected, which may expose project structure or sensitive information.

## PoC

```yaml
id: buildpath-file-disclosure

info:
  name: .buildpath - File Disclosure
  author: ritikchaddha
  severity: low
  description: |
    Publicly accessible /.buildpath configuration file was detected, which may expose project structure or sensitive information.
  tags: exposure,files,buildpath,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.buildpath"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "</buildpath>"
          - "<?xml"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009e12df07ebbe508dc91e615cddeba3e299f3b6788af2b812bf91095b2e1e752c02202633b257ad7f8a4f20c47bbb4a27ec1a901ae239e31564668a66ff44866399f4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_buildpath-file-disclosure-buildpath-file-disclosure.yaml`](../../pocs/2025/2025_buildpath-file-disclosure-buildpath-file-disclosure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/buildpath-file-disclosure_28306
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/buildpath-file-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20141526078
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
