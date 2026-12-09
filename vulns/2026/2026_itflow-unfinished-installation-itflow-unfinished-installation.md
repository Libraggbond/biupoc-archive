---
title: 'itflow-unfinished-installation: ITFlow Unfinished Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ITFlow Unfinished Installation
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/itflow-unfinished-installation.yaml
biupoc_url: https://poc.biu.life/ti/eqkMKoQWaZDn_C3adSGwTFsxgo3uOWLrx-tLqFz194ChfMNOofa77ULpeRAbGP9wi3GKgS5lVLjEucI1pSlbwTsNmVQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/itflow-unfinished-installation.yaml
- https://pentest-tools.com/vulnerabilities-exploits/itflow-unfinished-installation_28712
- https://docs.itflow.org/installation
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
---

# itflow-unfinished-installation: ITFlow Unfinished Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eqkMKoQWaZDn_C3adSGwTFsxgo3uOWLrx-tLqFz194ChfMNOofa77ULpeRAbGP9wi3GKgS5lVLjEucI1pSlbwTsNmVQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ITFlow Unfinished Installation
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected ITFlow setup wizard was exposed with an unfinished installation, allowing attackers to configure the database and create an admin account.

## PoC

```yaml
id: itflow-unfinished-installation

info:
  name: ITFlow Unfinished Installation
  author: 0x_Akoko
  severity: high
  description: |
    Detected ITFlow setup wizard was exposed with an unfinished installation, allowing attackers to configure the database and create an admin account.
  reference:
    - https://github.com/itflow-org/itflow
    - https://docs.itflow.org/installation
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"ITFlow"
    fofa-query: title="ITFlow"
  tags: itflow,misconfig,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup/index.php"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "<title>ITFlow Setup</title>", "for choosing to try ITFlow", "Begin Setup", "Database")'
        condition: and
# digest: 490a004630440220471aa8db13b745a8bfadadf968819b89dcaea79881ab19b808ead4507e09e052022074f568dba787be097b56c42165cc89022a70ba2f839941648cac92c89ecbf597:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_itflow-unfinished-installation-itflow-unfinished-installation.yaml`](../../pocs/2026/2026_itflow-unfinished-installation-itflow-unfinished-installation.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/itflow-unfinished-installation.yaml
- https://pentest-tools.com/vulnerabilities-exploits/itflow-unfinished-installation_28712
- https://docs.itflow.org/installation
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
