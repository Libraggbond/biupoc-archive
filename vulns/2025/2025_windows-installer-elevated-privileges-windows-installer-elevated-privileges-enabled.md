---
title: 'windows-installer-elevated-privileges: Windows Installer Elevated Privileges Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Windows Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-installer-elevated-privileges.yaml
biupoc_url: https://poc.biu.life/ti/R1VxxSGMxsHpa7UZB3peFBVSHDn_2Vlpfo-BxlxrHM6McapeJzO9qnRvxMysJP-DgnYDy-6JzBPEELDqX-1-NPK-J1MHKxTAbLBJSWypOA4rOw4gux0
references:
- https://learn.microsoft.com/en-us/windows/win32/msi/alwaysinstallelevated
- https://www.tenable.com/audits/items/CIS_MS_Windows_8.1_v2.4.0_Level_1.audit:84623d798849dde886dee1ca5ec8f79b
- https://www.manageengine.com/vulnerability-management/misconfiguration/account-privilege-management/windows-installer-configuration-disable-always-install-with-elevated-privileges.html
- https://github.com/nickvourd/Windows-Local-Privilege-Escalation-Cookbook/blob/master/Notes/AlwaysInstallElevated.md
- https://softwareengineering.stackexchange.com/questions/63650/why-does-every-installer-on-windows-have-to-be-run-with-elevated-privileges
- https://blog.cyberplural.com/leveraging-alwaysinstallelevated-for-windows-privilege-escalation/
- https://medium.com/@persecure/windows-privilege-escalation-alwaysinstallelevated-8e83f7d1bbc6
- https://systemweakness.com/understanding-registry-escalation-exploiting-the-alwaysinstallelevated-setting-for-windows-c9d137152849
- https://www.stigviewer.com/stigs/microsoft_windows_10/2025-02-25/finding/V-220857
- https://dmcxblue.gitbook.io/red-team-notes/privesc/unquoted-service-path
---

# windows-installer-elevated-privileges: Windows Installer Elevated Privileges Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R1VxxSGMxsHpa7UZB3peFBVSHDn_2Vlpfo-BxlxrHM6McapeJzO9qnRvxMysJP-DgnYDy-6JzBPEELDqX-1-NPK-J1MHKxTAbLBJSWypOA4rOw4gux0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Windows Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Windows Installer runs with elevated privileges for non-admin users, which could be exploited.

## PoC

```yaml
id: windows-installer-elevated-privileges

info:
  name: Windows Installer Elevated Privileges Enabled
  author: princechaddha
  severity: medium
  description: Checks if Windows Installer runs with elevated privileges for non-admin users, which could be exploited.
  impact: |
    Elevated privileges for the Windows Installer may allow non-administrative users to install unauthorized software.
  remediation: |
    Disable elevated privileges for non-admin users in Windows Installer settings.
  tags: installer,elevated-privileges,code,windows-audit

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
      if ((Get-ItemProperty -Path 'HKLM:\Software\Policies\Microsoft\Windows\Installer' -Name 'AlwaysInstallElevated' -ErrorAction SilentlyContinue).AlwaysInstallElevated -eq 1) {
        Write-Output 'Installer runs with elevated privileges';
      }

    matchers:
      - type: word
        words:
          - "Installer runs with elevated privileges"
# digest: 490a00463044022000e882e619467b4e9e70ade823fd198573b26fb72fc72ca11aad7b2163a01b6502207a4354d774a6755466da6189b49dda531a6beb5cda57d69bb0301d6383630878:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-installer-elevated-privileges-windows-installer-elevated-privileges-enabled.yaml`](../../pocs/2025/2025_windows-installer-elevated-privileges-windows-installer-elevated-privileges-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-installer-elevated-privileges.yaml
- https://learn.microsoft.com/en-us/windows/win32/msi/alwaysinstallelevated
- https://www.tenable.com/audits/items/CIS_MS_Windows_8.1_v2.4.0_Level_1.audit:84623d798849dde886dee1ca5ec8f79b
- https://www.manageengine.com/vulnerability-management/misconfiguration/account-privilege-management/windows-installer-configuration-disable-always-install-with-elevated-privileges.html
- https://github.com/nickvourd/Windows-Local-Privilege-Escalation-Cookbook/blob/master/Notes/AlwaysInstallElevated.md
- https://softwareengineering.stackexchange.com/questions/63650/why-does-every-installer-on-windows-have-to-be-run-with-elevated-privileges
- https://blog.cyberplural.com/leveraging-alwaysinstallelevated-for-windows-privilege-escalation/
- https://medium.com/@persecure/windows-privilege-escalation-alwaysinstallelevated-8e83f7d1bbc6
- https://systemweakness.com/understanding-registry-escalation-exploiting-the-alwaysinstallelevated-setting-for-windows-c9d137152849
- https://www.stigviewer.com/stigs/microsoft_windows_10/2025-02-25/finding/V-220857
- https://dmcxblue.gitbook.io/red-team-notes/privesc/unquoted-service-path
