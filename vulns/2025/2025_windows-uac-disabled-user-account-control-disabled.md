---
title: 'windows-uac-disabled: User Account Control Disabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: windows
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-uac-disabled.yaml
biupoc_url: https://poc.biu.life/ti/eXxB5mfnsPgHp96mqej6MYVPZqCXXTQgqTzpeStwoqHiWq662mqiubx1IoD3wMNo-PA1aMEwd9A_FxnUn6jVECelpzar6g
references:
- https://support.microsoft.com/en-us/windows/user-account-control-settings-d5b2046b-dcb8-54eb-f732-059f321afe18
- https://www.tenforums.com/tutorials/112488-enable-disable-user-account-control-uac-windows.html
- https://superuser.com/questions/1013702/completely-disable-uac-in-windows-10
- https://manuals.gfi.com/en/esm2013administrator/content/acm/topics/config/disabling_user_account_control__uac_.htm
- https://www.lifewire.com/disable-uac-in-windows-10-8764194
- https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/How-to-turn-off-User-Account-Control-in-Windows.html
- https://www.youtube.com/watch?v=9Fu24-PjZ7I
- https://www.reddit.com/r/WindowsHelp/comments/1kw5azi/disable_uac_when_in_a_domain_it_asks_for_admin/
---

# windows-uac-disabled: User Account Control Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eXxB5mfnsPgHp96mqej6MYVPZqCXXTQgqTzpeStwoqHiWq662mqiubx1IoD3wMNo-PA1aMEwd9A_FxnUn6jVECelpzar6g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：windows
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if User Account Control (UAC) is disabled on the system.

## PoC

```yaml
id: windows-uac-disabled

info:
  name: User Account Control Disabled
  author: princechaddha
  severity: high
  description: Checks if User Account Control (UAC) is disabled on the system.
  impact: |
    Disabling UAC can allow unauthorized changes to system settings, leading to security vulnerabilities.
  remediation: |
    Enable User Account Control to ensure that administrative actions require confirmation, enhancing security.
  tags: windows,uac,code,windows-audit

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
      Get-ItemProperty -Path 'HKLM:\Software\Microsoft\Windows\CurrentVersion\Policies\System' -Name 'EnableLUA'

    matchers:
      - type: word
        words:
          - "EnableLUA    : 0"
# digest: 4a0a00473045022100b1184af307f5f45092fe66007fd4e98fbf74d2164fe56f8037230b3891c0213002203748e3a23afcfe927746429e9ca70c5363c15ea3134b7df5cf0d573c1bcd0803:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-uac-disabled-user-account-control-disabled.yaml`](../../pocs/2025/2025_windows-uac-disabled-user-account-control-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-uac-disabled.yaml
- https://support.microsoft.com/en-us/windows/user-account-control-settings-d5b2046b-dcb8-54eb-f732-059f321afe18
- https://www.tenforums.com/tutorials/112488-enable-disable-user-account-control-uac-windows.html
- https://superuser.com/questions/1013702/completely-disable-uac-in-windows-10
- https://manuals.gfi.com/en/esm2013administrator/content/acm/topics/config/disabling_user_account_control__uac_.htm
- https://www.lifewire.com/disable-uac-in-windows-10-8764194
- https://www.autodesk.com/support/technical/article/caas/sfdcarticles/sfdcarticles/How-to-turn-off-User-Account-Control-in-Windows.html
- https://www.youtube.com/watch?v=9Fu24-PjZ7I
- https://www.reddit.com/r/WindowsHelp/comments/1kw5azi/disable_uac_when_in_a_domain_it_asks_for_admin/
