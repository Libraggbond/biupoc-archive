---
title: 'vscode-slnx-sqlite-disclosure: Visual Studio Code - Slnx.SQLite File Disclosure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Visual Studio Code
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/vscode-slnx-sqlite-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/pnLIXSLYQzfvl2XVGlJW7FH6rheZEIh_kv-bdng9iWsT5ncv9ZrHP0IOQJ8glzC5AC-YeZ48gPHO1vT41yQWEXRKjIJ9b_enqR4zf80iZA8VASB-BLo9Ctjd2bsv
references:
- https://pentest-tools.com/vulnerabilities-exploits/visual-studio-code-slnxsqlite-file-disclosure_28411
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/vscode-slnx-sqlite-disclosure.yaml
- https://s4e.io/tools/visual-studio-code-slnxsqlite-file-disclosure-detection-scanner
- https://cve.imfht.com/poc_detail/d936d65b6a9edaf1c48ea3400e2ac5266b88ded3?lang=en
---

# vscode-slnx-sqlite-disclosure: Visual Studio Code - Slnx.SQLite File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pnLIXSLYQzfvl2XVGlJW7FH6rheZEIh_kv-bdng9iWsT5ncv9ZrHP0IOQJ8glzC5AC-YeZ48gPHO1vT41yQWEXRKjIJ9b_enqR4zf80iZA8VASB-BLo9Ctjd2bsv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Visual Studio Code
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Visual Studio Code and Visual Studio may create slnx.sqlite database files that contain solution metadata, project information, and potentially sensitive configuration data. If these files are accessible on a web server, they can expose internal project structure and development environment details.

## PoC

```yaml
id: vscode-slnx-sqlite-disclosure

info:
  name: Visual Studio Code - Slnx.SQLite File Disclosure
  author: ritikchaddha
  severity: high
  description: |
    Visual Studio Code and Visual Studio may create slnx.sqlite database files that contain solution metadata, project information, and potentially sensitive configuration data. If these files are accessible on a web server, they can expose internal project structure and development environment details.
  metadata:
    max-request: 2
    verified: true
    fofa-query: title="Visual Studio Code"
  tags: vscode,visual-studio,sqlite,disclosure,exposure,file,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/slnx.sqlite"
      - "{{BaseURL}}/.vs/slnx.sqlite"

    redirects: true
    stop-at-first-match: false

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "SQLite format", "TABLE", "UPDATE")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a00473045022005a3ef8f586cb786c202b7c656dbd985cf36148677b34d7cc2705017fc1ae46c0221008eb29cc969075ee70ab1f82c13904c6683a311ee90235dfdf0a6ed4db6ef9229:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_vscode-slnx-sqlite-disclosure-visual-studio-code-slnx-sqlite-file-disclosure.yaml`](../../pocs/2026/2026_vscode-slnx-sqlite-disclosure-visual-studio-code-slnx-sqlite-file-disclosure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/visual-studio-code-slnxsqlite-file-disclosure_28411
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/vscode-slnx-sqlite-disclosure.yaml
- https://s4e.io/tools/visual-studio-code-slnxsqlite-file-disclosure-detection-scanner
- https://cve.imfht.com/poc_detail/d936d65b6a9edaf1c48ea3400e2ac5266b88ded3?lang=en
