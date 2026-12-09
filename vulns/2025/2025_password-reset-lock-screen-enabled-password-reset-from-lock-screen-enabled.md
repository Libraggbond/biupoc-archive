---
title: 'password-reset-lock-screen-enabled: Password Reset from Lock Screen Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: password reset lock screen enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/password-reset-lock-screen-enabled.yaml
biupoc_url: https://poc.biu.life/ti/L_Sb9sI09MIes-VDOxWyeSGCCB8PSCoOb7H5PNIPCPRpUV35DCq6lXEVQfA1-G773Np0qTRa1_AoGFjSvEoG8_0Rc3oqj-roMJdCPuoChRntZ6vA
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://learn.microsoft.com/en-us/entra/identity/authentication/howto-sspr-windows
- https://petervanderwoude.nl/post/enable-password-reset-from-the-login-screen/
- https://www.akinsit.com/self-service-password-reset-via-lockscreen
- https://community.spiceworks.com/t/ability-to-adjust-password-reset-link-on-the-windows-10-sign-in-screen/796604
---

# password-reset-lock-screen-enabled: Password Reset from Lock Screen Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/L_Sb9sI09MIes-VDOxWyeSGCCB8PSCoOb7H5PNIPCPRpUV35DCq6lXEVQfA1-G773Np0qTRa1_AoGFjSvEoG8_0Rc3oqj-roMJdCPuoChRntZ6vA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：password reset lock screen enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if password reset options are available on the lock screen, which can lead to unauthorized access.

## PoC

```yaml
id: password-reset-lock-screen-enabled

info:
  name: Password Reset from Lock Screen Enabled
  author: princechaddha
  severity: medium
  description: Checks if password reset options are available on the lock screen, which can lead to unauthorized access.
  impact: |
    Allowing password resets from the lock screen could permit attackers to reset passwords without authorization.
  remediation: |
    Disable password reset options on the lock screen.
  tags: password,code,windows-audit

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
      if ((Get-ItemProperty -Path 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\System' -Name 'DisablePasswordReset' -ErrorAction SilentlyContinue).DisablePasswordReset -eq 0) { "Password reset from lock screen is enabled." }

    matchers:
      - type: word
        words:
          - "Password reset from lock screen is enabled."
# digest: 490a00463044022048ae19ac14907b95659c4736329c0a31383aff9a2e604eb0039e2b05c345fabb02207655766cc4c233815e7a8a8af66ca1f166886dc9a999cc22bac2ffdd8d176f87:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-reset-lock-screen-enabled-password-reset-from-lock-screen-enabled.yaml`](../../pocs/2025/2025_password-reset-lock-screen-enabled-password-reset-from-lock-screen-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/password-reset-lock-screen-enabled.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://learn.microsoft.com/en-us/entra/identity/authentication/howto-sspr-windows
- https://petervanderwoude.nl/post/enable-password-reset-from-the-login-screen/
- https://www.akinsit.com/self-service-password-reset-via-lockscreen
- https://community.spiceworks.com/t/ability-to-adjust-password-reset-link-on-the-windows-10-sign-in-screen/796604
