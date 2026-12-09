---
title: 'windows-administrative-shares-enabled: Administrative Shares Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: windows
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-administrative-shares-enabled.yaml
biupoc_url: https://poc.biu.life/ti/OqcI7obTbzaMXdTjB4JaGZIArI8aRlHvrez88vrV68BCv1NHlX9OrJxhTpN7AHeTzwZWdKpWgdtebtlm7bmTh6M12SLjeXU16Q
references: []
---

# windows-administrative-shares-enabled: Administrative Shares Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OqcI7obTbzaMXdTjB4JaGZIArI8aRlHvrez88vrV68BCv1NHlX9OrJxhTpN7AHeTzwZWdKpWgdtebtlm7bmTh6M12SLjeXU16Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：windows
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if administrative shares (C$, D$, etc.) are enabled, which can pose a security risk.

## PoC

```yaml
id: windows-administrative-shares-enabled

info:
  name: Administrative Shares Enabled
  author: princechaddha
  severity: high
  description: Checks if administrative shares (C$, D$, etc.) are enabled, which can pose a security risk.
  impact: |
    Enabling administrative shares can provide attackers with remote access to the system drives.
  remediation: |
    Disable administrative shares to minimize exposure to remote attacks.
  tags: windows,shares,administrative,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell
      - powershell.exe
    args:
      - -ExecutionPolicy
      - Bypass
    pattern: "*.ps1"
    source: |
      $Share = Get-SmbShare -Name C$
      Write-Host "Administrative Share Found: $($Share.Name)"

    matchers:
      - type: word
        words:
          - "Administrative Share Found: C$"
# digest: 4b0a00483046022100f1dbb7ab0ef7ff97bc57411ac7ecb79736e6d972c57bf4f7f0ff37e65be212ec0221009cd94ed2f21da4f7ddb5ff120eab8ff9ef6b20c1de07f0a04e27bb97b41740d0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-administrative-shares-enabled-administrative-shares-enabled.yaml`](../../pocs/2025/2025_windows-administrative-shares-enabled-administrative-shares-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-administrative-shares-enabled.yaml
- 无
