---
title: 'windows-dep-disabled: Data Execution Prevention (DEP) Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: windows
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-dep-disabled.yaml
biupoc_url: https://poc.biu.life/ti/ekUV1G3h3j7rg-q7mHvYLX7wxeuxaAzt0Zt3oQIXliAVhJqvrp35U6ZsEo1TIlqRANSOemIahA-Qxfy7rGy7rTBt-VGAgU6wAlD5_Gq2TL-xVg
references:
- https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/determine-hardware-dep-available
- https://calcomsoftware.com/disable-data-execution-prevention/
- https://www.manageengine.com/vulnerability-management/misconfiguration/os-security-hardening/how-to-enable-dep-in-windows.html
- https://productdocuments.mitel.com/AEM/Applications/Contact%20Center/MiCC-B/9.3%20SP5/SIP/HTML5/content/admin-install/disabling_data_execution_prevention.html
- https://www.vistax64.com/threads/dep-turn-on-or-off-for-programs.65790/
- https://superuser.com/questions/356125/data-execution-prevention-dep-still-disabling-programs-after-it-has-been-disab
- https://forum.parallels.com/threads/can-not-enable-data-execution-prevention-dep.5336/
---

# windows-dep-disabled: Data Execution Prevention (DEP) Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ekUV1G3h3j7rg-q7mHvYLX7wxeuxaAzt0Zt3oQIXliAVhJqvrp35U6ZsEo1TIlqRANSOemIahA-Qxfy7rGy7rTBt-VGAgU6wAlD5_Gq2TL-xVg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：windows
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Data Execution Prevention (DEP) is not fully enabled for all programs.

## PoC

```yaml
id: windows-dep-disabled

info:
  name: Data Execution Prevention (DEP) Not Enabled
  author: princechaddha
  severity: high
  description: Checks if Data Execution Prevention (DEP) is not fully enabled for all programs.
  impact: |
    Disabling DEP allows certain types of memory-based attacks, such as buffer overflows.
  remediation: |
    Enable DEP for all programs to enhance memory protection.
  tags: windows,security,dep,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell.exe
    args:
      - -ExecutionPolicy
      - Bypass
    pattern: "*.ps1"
    source: |
      $EnableDEP = (Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management' -Name 'EnableDEP' -ErrorAction SilentlyContinue).EnableDEP
      if ($EnableDEP -ne 2) {
        Write-Output 'DEP not fully enabled'
      }

    matchers:
      - type: word
        words:
          - "DEP not fully enabled"
# digest: 490a0046304402200442e48a693e4ac8d598d48bc73db2e9fd3316570b77e2ab6d4fca68fcc19a67022030f9564b0744d513e383d781317d3d185e5f730b6b8ac4169108a7f8c40e9844:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-dep-disabled-data-execution-prevention-dep-not-enabled.yaml`](../../pocs/2025/2025_windows-dep-disabled-data-execution-prevention-dep-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-dep-disabled.yaml
- https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/determine-hardware-dep-available
- https://calcomsoftware.com/disable-data-execution-prevention/
- https://www.manageengine.com/vulnerability-management/misconfiguration/os-security-hardening/how-to-enable-dep-in-windows.html
- https://productdocuments.mitel.com/AEM/Applications/Contact%20Center/MiCC-B/9.3%20SP5/SIP/HTML5/content/admin-install/disabling_data_execution_prevention.html
- https://www.vistax64.com/threads/dep-turn-on-or-off-for-programs.65790/
- https://superuser.com/questions/356125/data-execution-prevention-dep-still-disabling-programs-after-it-has-been-disab
- https://forum.parallels.com/threads/can-not-enable-data-execution-prevention-dep.5336/
