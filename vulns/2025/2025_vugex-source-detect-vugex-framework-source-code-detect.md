---
title: 'vugex-source-detect: Vugex Framework Source Code - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: vugex-source-detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/vugex-source-detect.yaml
biupoc_url: https://poc.biu.life/ti/qm_H23WafBYQ50ylpUTtPuWQCL-X3D-Tau8-GoCu9K3WiXa03BptE3X1PndvhuNqyOnZqiKduSogzkSLFvjl336Q510TBEVI
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/vugex-source-detect.yaml
- https://pentest-tools.com/vulnerabilities-exploits/vugex-framework-source-code_26880
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
---

# vugex-source-detect: Vugex Framework Source Code - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qm_H23WafBYQ50ylpUTtPuWQCL-X3D-Tau8-GoCu9K3WiXa03BptE3X1PndvhuNqyOnZqiKduSogzkSLFvjl336Q510TBEVI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：vugex-source-detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the presence of exposed Vugex Framework source code by identifying common files and directories associated with the framework.

## PoC

```yaml
id: vugex-source-detect

info:
  name: Vugex Framework Source Code - Detect
  author: ProjectDiscoveryAI,pdteam
  severity: medium
  description: |
    Detects the presence of exposed Vugex Framework source code by identifying common files and directories associated with the framework.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Vugex Framework"
  tags: vugex,framework,disclosure,info-leak,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/"

    matchers:
      - type: regex
        regex:
          - "@framework\\s+Vugex Framework"
          - "require_once\\s+'?/var/www/scripts/help.php'?"
        condition: and
# digest: 4b0a004830460221009601382589d1463e4a9043747bc79b391af17e95ff8bab5313757a74a5f16735022100a572312331c700962567794bfc21d2b3262788673ffd1dc8d8da03f69cf3a1ec:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vugex-source-detect-vugex-framework-source-code-detect.yaml`](../../pocs/2025/2025_vugex-source-detect-vugex-framework-source-code-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/vugex-source-detect.yaml
- https://pentest-tools.com/vulnerabilities-exploits/vugex-framework-source-code_26880
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
