---
title: 'vscode-settings: Visual Studio Code Settings - Credential Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: vscode-settings
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vscode-settings.yaml
biupoc_url: https://poc.biu.life/ti/fqwJgXy3QEiPQqI4XIDBU5QwSZ7HdbEKZ7t5Fg2w2_KiamLfeFK1En5lHDIpO7S2d1Jlqt9Pixp-IU0VcawKFoDZ8eRb6FrGHa7RXiUWIVKU7w
references:
- https://pentest-tools.com/vulnerabilities-exploits/visual-studio-code-settings-credential-exposure_28710
- https://s4e.io/tools/visual-studio-code-settings-credential-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://arxiv.org/html/2412.00707v2
- https://cycode.com/blog/exposing-vscode-secrets/
- https://www.reddit.com/r/LeakIX/comments/1hvsepz/vscode_configuration_exposure/
---

# vscode-settings: Visual Studio Code Settings - Credential Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fqwJgXy3QEiPQqI4XIDBU5QwSZ7HdbEKZ7t5Fg2w2_KiamLfeFK1En5lHDIpO7S2d1Jlqt9Pixp-IU0VcawKFoDZ8eRb6FrGHa7RXiUWIVKU7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：vscode-settings
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected exposed Visual Studio Code configuration files that were accessible over HTTP, which could have led to credential leakage or sensitive workspace disclosure.

## PoC

```yaml
id: vscode-settings

info:
  name: Visual Studio Code Settings - Credential Exposure
  author: DhiyaneshDk
  severity: low
  description: |
    Detected exposed Visual Studio Code configuration files that were accessible over HTTP, which could have led to credential leakage or sensitive workspace disclosure.
  metadata:
    max-request: 3
    verified: true
    shodan-query: html:".vscode" html:"Directory listing for /"
  tags: exposure,config,vscode,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.vscode/settings.json"
      - "{{BaseURL}}/settings.json"
      - "{{BaseURL}}/.vscode/launch.json"
      - "{{BaseURL}}/.vscode/tasks.json"
      - "{{BaseURL}}/.vscode-server/data/Machine/settings.json"

    stop-at-first-match: true

    matchers:
      - type: dsl
        name: launch
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains_all(body, "launch", "configurations")'
        condition: and

      - type: dsl
        name: settings
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains_any(body, "ignoreLimitWarning", "yaml.schemas", "search.exclude", "sqltools.connections", "python", "livePreview", "multipliers", "matchCommandLine", "errorSquiggles", "editor")'
        condition: and

      - type: dsl
        name: task
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains_all(body, "version", "tasks")'
        condition: and
# digest: 4a0a00473045022100e74564a02e31bf10d20d3dd2fae643e5b97496a0d6cc821cf8c90324bc6d5ba1022051cccbd8eedfb613a09df8551c6dd01768d681f807fa944abc473aa8c61c1c03:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_vscode-settings-visual-studio-code-settings-credential-exposure.yaml`](../../pocs/2026/2026_vscode-settings-visual-studio-code-settings-credential-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vscode-settings.yaml
- https://pentest-tools.com/vulnerabilities-exploits/visual-studio-code-settings-credential-exposure_28710
- https://s4e.io/tools/visual-studio-code-settings-credential-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://arxiv.org/html/2412.00707v2
- https://cycode.com/blog/exposing-vscode-secrets/
- https://www.reddit.com/r/LeakIX/comments/1hvsepz/vscode_configuration_exposure/
