---
title: 'vscode-launch: Visual Studio Code launch.json Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Visual Studio Code
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vscode-launch.yaml
biupoc_url: https://poc.biu.life/ti/v5VeO-yqHQ8Gz4c-G_3n6yVXDwDTnV2WBXd6NRISm9ohP-0h3zwWirXXW3kVbL1u19gPod1jBeIe0C8ihcyQNRve-DGC2Dpk
references:
- https://hackerone.com/reports/2997774
- https://code.visualstudio.com/docs/debugtest/debugging-configuration
- https://code.visualstudio.com/docs/cpp/launch-json-reference
- https://code.visualstudio.com/docs/debugtest/debugging
---

# vscode-launch: Visual Studio Code launch.json Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v5VeO-yqHQ8Gz4c-G_3n6yVXDwDTnV2WBXd6NRISm9ohP-0h3zwWirXXW3kVbL1u19gPod1jBeIe0C8ihcyQNRve-DGC2Dpk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Visual Studio Code
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The .vscode/launch.json file, used by Visual Studio Code for debugging configurations, is publicly accessible. This file often contains sensitive information such as local file paths, runtime arguments, environment variables, and sometimes hardcoded credentials or access tokens.

## PoC

```yaml
id: vscode-launch

info:
  name: Visual Studio Code launch.json Exposure
  author: DhiyaneshDK
  severity: low
  description: |
    The .vscode/launch.json file, used by Visual Studio Code for debugging configurations, is publicly accessible. This file often contains sensitive information such as local file paths, runtime arguments, environment variables, and sometimes hardcoded credentials or access tokens.
  reference:
    - https://code.visualstudio.com/docs/editor/debugging
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"index" html:".vscode"
  tags: vscode,files,debug,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.vscode/launch.json"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"version":'
          - '"configurations":'
        condition: and

      - type: word
        part: content_type
        words:
          - 'application/json'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f049a6326098e27abe32606abf6b0bda16519b908588864e328bb9968fd0586002204e77327e18f8b11bcb1acaa7a05fedb663ea4a298410337f116f3b8b8f0bc784:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vscode-launch-visual-studio-code-launch-json-exposure.yaml`](../../pocs/2025/2025_vscode-launch-visual-studio-code-launch-json-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vscode-launch.yaml
- https://hackerone.com/reports/2997774
- https://code.visualstudio.com/docs/debugtest/debugging-configuration
- https://code.visualstudio.com/docs/cpp/launch-json-reference
- https://code.visualstudio.com/docs/debugtest/debugging
