---
title: 'uac-elevate-without-prompt: UAC Elevate Without Prompting Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: UAC Elevate Without Prompting Enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/uac-elevate-without-prompt.yaml
biupoc_url: https://poc.biu.life/ti/PIwGHN2Z4v6D0PL_hcsQ5p9sPJSAg8gtrt7lX0yLD7nadwb_PxwLThuN5EB1KOF6pnzuJRVO8wZUcABqzimXHHeaqLzgIyXdzdpfiTs
references:
- https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/settings-and-configuration
- https://security.stackexchange.com/questions/173533/is-uac-enabled-and-set-to-elevate-without-prompt-actually-a-security-protection
- https://serverfault.com/questions/1148724/best-practice-of-uac-behavior-of-the-elevation-prompt-for-administrators-in-adm
- https://support.cyberfox.com/settings/360048585292-UAC-Levels-Windows-User-Account-Control-Settings
- https://www.tenforums.com/tutorials/112621-change-uac-prompt-behavior-administrators-windows.html
- https://www.ninjaone.com/blog/change-uac-behavior-for-administrators-in-windows-11/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/user-account-control-behavior-of-the-elevation-prompt-for-administrators-in-admin-approval-mode
- https://superuser.com/questions/438646/how-to-elevate-a-program-without-the-uac-prompt
- https://www.reddit.com/r/sysadmin/comments/17upwif/irritating_uac_behavior_in_win11/
- https://calcomsoftware.com/user-account-control-hardening-guide/
---

# uac-elevate-without-prompt: UAC Elevate Without Prompting Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PIwGHN2Z4v6D0PL_hcsQ5p9sPJSAg8gtrt7lX0yLD7nadwb_PxwLThuN5EB1KOF6pnzuJRVO8wZUcABqzimXHHeaqLzgIyXdzdpfiTs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：UAC Elevate Without Prompting Enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if User Account Control (UAC) elevates privileges without prompting, reducing security.

## PoC

```yaml
id: uac-elevate-without-prompt

info:
  name: UAC Elevate Without Prompting Enabled
  author: princechaddha
  severity: high
  description: Checks if User Account Control (UAC) elevates privileges without prompting, reducing security.
  impact: |
    Elevating privileges without prompting can allow unauthorized changes to the system.
  remediation: |
    Configure UAC to prompt for administrative actions.
  tags: uac,privilege,code,windows-audit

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
      Get-ItemProperty -Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System' -Name 'ConsentPromptBehaviorAdmin'

    matchers:
      - type: word
        words:
          - "ConsentPromptBehaviorAdmin : 0"
# digest: 4a0a0047304502205a620eaea9e82c63fe6fbcb4df164cbe516d793c1f293f383cef5e1f3c77b7170221008795689222acfcd50652a54ffb3c2519475c6f670d8470844d2a4e19e3451ab0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_uac-elevate-without-prompt-uac-elevate-without-prompting-enabled.yaml`](../../pocs/2025/2025_uac-elevate-without-prompt-uac-elevate-without-prompting-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/uac-elevate-without-prompt.yaml
- https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/settings-and-configuration
- https://security.stackexchange.com/questions/173533/is-uac-enabled-and-set-to-elevate-without-prompt-actually-a-security-protection
- https://serverfault.com/questions/1148724/best-practice-of-uac-behavior-of-the-elevation-prompt-for-administrators-in-adm
- https://support.cyberfox.com/settings/360048585292-UAC-Levels-Windows-User-Account-Control-Settings
- https://www.tenforums.com/tutorials/112621-change-uac-prompt-behavior-administrators-windows.html
- https://www.ninjaone.com/blog/change-uac-behavior-for-administrators-in-windows-11/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/user-account-control-behavior-of-the-elevation-prompt-for-administrators-in-admin-approval-mode
- https://superuser.com/questions/438646/how-to-elevate-a-program-without-the-uac-prompt
- https://www.reddit.com/r/sysadmin/comments/17upwif/irritating_uac_behavior_in_win11/
- https://calcomsoftware.com/user-account-control-hardening-guide/
