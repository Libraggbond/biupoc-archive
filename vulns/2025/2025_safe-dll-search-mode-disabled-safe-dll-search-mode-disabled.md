---
title: 'safe-dll-search-mode-disabled: Safe DLL Search Mode Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Safe DLL Search Mode Disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/safe-dll-search-mode-disabled.yaml
biupoc_url: https://poc.biu.life/ti/w1ZzGdudQo4nQc47NCKnwE_Gsi4nxtgP565AOatccgiSlNWO3SJO4ZOmPcG71omvFLHh0wBQ0gcK2oGISTXb4zaaVuuQdhZi
references:
- https://learn.microsoft.com/en-us/windows/win32/dlls/dynamic-link-library-search-order
- https://www.akshayjain.blog/post/understanding-the-windows-dll-search-order-a-deep-dive-into-internals-and-security-implications
- https://attack.mitre.org/mitigations/M1044/
- https://techexpert.tips/windows/gpo-enable-safe-dll-search-mode/
- https://www.reddit.com/r/cybersecurity/comments/1cg0fvb/windows_10_safedllsearchmode_not_enabled_by/
- https://support.microsoft.com/en-us/topic/secure-loading-of-libraries-to-prevent-dll-preloading-attacks-d41303ec-0748-9211-f317-2edc819682e1
- https://www.tenable.com/audits/items/CIS_MS_Windows_10_Enterprise_Level_1_v1.9.1.audit:46310bd1e9a676286b04615b34d3bd32
- https://www.100daysofredteam.com/p/what-is-dll-search-order-and-how
- https://gpsearch.azurewebsites.net/default.aspx?policyid=16466&lang=en-US
- https://ish.com.br/en/seguranca/dll-hijacking/
---

# safe-dll-search-mode-disabled: Safe DLL Search Mode Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w1ZzGdudQo4nQc47NCKnwE_Gsi4nxtgP565AOatccgiSlNWO3SJO4ZOmPcG71omvFLHh0wBQ0gcK2oGISTXb4zaaVuuQdhZi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Safe DLL Search Mode Disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Determines if Safe DLL search mode is disabled.

## PoC

```yaml
id: safe-dll-search-mode-disabled

info:
  name: Safe DLL Search Mode Disabled
  author: princechaddha
  severity: high
  description: Determines if Safe DLL search mode is disabled.
  impact: |
    Disabling Safe DLL search mode may allow attackers to load malicious DLLs from untrusted locations.
  remediation: |
    Enable Safe DLL search mode by setting the SafeDllSearchMode registry key to 1.
  tags: windows,dll,code,windows-audit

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
      $dllSearchMode = Get-ItemProperty -Path 'HKLM:\System\CurrentControlSet\Control\Session Manager' -Name 'SafeDllSearchMode'
      Write-Host "SafeDllSearchMode: $($dllSearchMode.SafeDllSearchMode)"

    matchers:
      - type: word
        words:
          - "SafeDllSearchMode: 0"
# digest: 4a0a0047304502202657d8ed33cd0bec531ba2330e27bda71b63f0e97f5f39087bbcf8fb330073ff022100b19b8c90623fd7e6d3cff204727641ce78be478d6b1489f482a41fe73bca530d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_safe-dll-search-mode-disabled-safe-dll-search-mode-disabled.yaml`](../../pocs/2025/2025_safe-dll-search-mode-disabled-safe-dll-search-mode-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/safe-dll-search-mode-disabled.yaml
- https://learn.microsoft.com/en-us/windows/win32/dlls/dynamic-link-library-search-order
- https://www.akshayjain.blog/post/understanding-the-windows-dll-search-order-a-deep-dive-into-internals-and-security-implications
- https://attack.mitre.org/mitigations/M1044/
- https://techexpert.tips/windows/gpo-enable-safe-dll-search-mode/
- https://www.reddit.com/r/cybersecurity/comments/1cg0fvb/windows_10_safedllsearchmode_not_enabled_by/
- https://support.microsoft.com/en-us/topic/secure-loading-of-libraries-to-prevent-dll-preloading-attacks-d41303ec-0748-9211-f317-2edc819682e1
- https://www.tenable.com/audits/items/CIS_MS_Windows_10_Enterprise_Level_1_v1.9.1.audit:46310bd1e9a676286b04615b34d3bd32
- https://www.100daysofredteam.com/p/what-is-dll-search-order-and-how
- https://gpsearch.azurewebsites.net/default.aspx?policyid=16466&lang=en-US
- https://ish.com.br/en/seguranca/dll-hijacking/
