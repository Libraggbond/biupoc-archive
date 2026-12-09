---
title: 'winrm-enabled: Windows Remote Management (WinRM) Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Windows Remote Management
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/winrm-enabled.yaml
biupoc_url: https://poc.biu.life/ti/x8jEGQhVTd0EVzLUCFgsSrd8Fvs9c0z5v9qiy4FVhRioN9E2ffcIYyjAl7F4YcsvwtQ3-YtgNphKLbYUPjn4DJ0sCJt5WcLWlZsX
references:
- https://learn.microsoft.com/en-us/windows/win32/winrm/installation-and-configuration-for-windows-remote-management
- https://www.pdq.com/blog/how-to-enable-winrm-window-remote-management/
- https://en.wikipedia.org/wiki/Windows_Remote_Management
- https://www.alkanesolutions.co.uk/2021/08/04/enable-windows-remote-management-winrm-on-remote-devices/
- https://sid-500.com/2018/08/16/enabling-winrm-for-windows-client-operating-systems-windows-10-windows-8-windows-7/
- https://www.comparitech.com/net-admin/winrm-guide/
- https://support.block64.com/how-to-enable-winrm
- https://learn.microsoft.com/en-us/powershell/scripting/security/remoting/winrm-security?view=powershell-7.6
- https://www.reddit.com/r/msp/comments/1ok2dhb/are_any_of_you_enabling_windows_remote_management/
- https://www.ninjaone.com/blog/how-to-enable-remote-administration-in-windows-safely/
---

# winrm-enabled: Windows Remote Management (WinRM) Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x8jEGQhVTd0EVzLUCFgsSrd8Fvs9c0z5v9qiy4FVhRioN9E2ffcIYyjAl7F4YcsvwtQ3-YtgNphKLbYUPjn4DJ0sCJt5WcLWlZsX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Windows Remote Management
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if WinRM is enabled when not required.

## PoC

```yaml
id: winrm-enabled

info:
  name: Windows Remote Management (WinRM) Enabled
  author: princechaddha
  severity: medium
  description: Checks if WinRM is enabled when not required.
  impact: |
    Enabling WinRM unnecessarily can expose the system to remote command execution attacks.
  remediation: |
    Disable WinRM if it is not being used to reduce the attack surface.
  tags: windows,winrm,code,windows-audit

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
      Get-Service -Name WinRM | Select-Object -ExpandProperty Status

    matchers:
      - type: word
        words:
          - "Running"
# digest: 4a0a0047304502203485c6c17e6ed0907bbecbc5051fc337ba8938d679cde6acc0d8f85dfeda909702210090b61d8ecd6e9586a647ecfe389bf4efe05d1b09085bd4ec85a9522093cace24:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_winrm-enabled-windows-remote-management-winrm-enabled.yaml`](../../pocs/2025/2025_winrm-enabled-windows-remote-management-winrm-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/winrm-enabled.yaml
- https://learn.microsoft.com/en-us/windows/win32/winrm/installation-and-configuration-for-windows-remote-management
- https://www.pdq.com/blog/how-to-enable-winrm-window-remote-management/
- https://en.wikipedia.org/wiki/Windows_Remote_Management
- https://www.alkanesolutions.co.uk/2021/08/04/enable-windows-remote-management-winrm-on-remote-devices/
- https://sid-500.com/2018/08/16/enabling-winrm-for-windows-client-operating-systems-windows-10-windows-8-windows-7/
- https://www.comparitech.com/net-admin/winrm-guide/
- https://support.block64.com/how-to-enable-winrm
- https://learn.microsoft.com/en-us/powershell/scripting/security/remoting/winrm-security?view=powershell-7.6
- https://www.reddit.com/r/msp/comments/1ok2dhb/are_any_of_you_enabling_windows_remote_management/
- https://www.ninjaone.com/blog/how-to-enable-remote-administration-in-windows-safely/
