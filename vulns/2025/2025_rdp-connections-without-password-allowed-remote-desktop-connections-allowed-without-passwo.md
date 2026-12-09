---
title: 'rdp-connections-without-password-allowed: Remote Desktop Connections Allowed Without Password'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Remote Desktop Connections
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/rdp-connections-without-password-allowed.yaml
biupoc_url: https://poc.biu.life/ti/TfD7eJWM_buJpLPaKaCh3rSt8_RGXnCoP3Hstub0g2WlsDHw9VxTVii5Q9yeG-OKJO3AuamgaDombHMMnPwb9n0JL_D5lKRaNIVXz6lI5KwpgzPwv1viPpbm_b30f0kl
references:
- https://learn.microsoft.com/en-us/answers/questions/3858247/win-11-remote-desktop-login-to-a-computer-without
- https://support.dewesoft.com/en/support/solutions/articles/14000149582-allow-remote-desktop-access-with-blank-passwords
- https://superuser.com/questions/106917/remote-desktop-without-a-password
- https://tsplus.net/remote-support/blog/how-to-log-in-to-remote-desktop-without-a-password/
- https://serverfault.com/questions/877238/remote-desktop-to-windows-machine-without-password-no-domain
- https://www.makeuseof.com/connect-remote-desktop-without-password-windows-11/
- https://www.thewindowsclub.com/how-to-enable-remote-desktop-without-password-in-windows-11-10
- https://rds-tools.com/how-to-log-in-to-remote-desktop-without-a-password/
- https://www.anyviewer.com/how-to/connect-remote-desktop-without-password-0007.html
- https://techjourney.net/enable-allow-remote-desktop-login-without-password-use-blank-null-password-in-windows-10-8-7-vista-xp/
---

# rdp-connections-without-password-allowed: Remote Desktop Connections Allowed Without Password

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TfD7eJWM_buJpLPaKaCh3rSt8_RGXnCoP3Hstub0g2WlsDHw9VxTVii5Q9yeG-OKJO3AuamgaDombHMMnPwb9n0JL_D5lKRaNIVXz6lI5KwpgzPwv1viPpbm_b30f0kl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Remote Desktop Connections
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Remote Desktop Protocol connections are allowed without requiring a password.

## PoC

```yaml
id: rdp-connections-without-password-allowed

info:
  name: Remote Desktop Connections Allowed Without Password
  author: princechaddha
  severity: high
  description: Checks if Remote Desktop Protocol connections are allowed without requiring a password.
  impact: |
    Allowing RDP connections without a password increases the risk of unauthorized access to the system.
  remediation: |
    Require passwords for all RDP connections to secure access.
  tags: windows,rdp,code,windows-audit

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
      if ((Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server' -Name 'fPromptForPassword' -ErrorAction SilentlyContinue).fPromptForPassword -eq 0) { "RDP connections allowed without password." }

    matchers:
      - type: word
        words:
          - "RDP connections allowed without password."
# digest: 490a00463044022033b1611d57694572f195da6b3838e3d61149682dedc4fb7e6f6b42ce14f87fca02205617c1da4157b99364b002c292a5a1a281e07831bb39e8019b9dff678e7cdb3d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rdp-connections-without-password-allowed-remote-desktop-connections-allowed-without-passwo.yaml`](../../pocs/2025/2025_rdp-connections-without-password-allowed-remote-desktop-connections-allowed-without-passwo.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/rdp-connections-without-password-allowed.yaml
- https://learn.microsoft.com/en-us/answers/questions/3858247/win-11-remote-desktop-login-to-a-computer-without
- https://support.dewesoft.com/en/support/solutions/articles/14000149582-allow-remote-desktop-access-with-blank-passwords
- https://superuser.com/questions/106917/remote-desktop-without-a-password
- https://tsplus.net/remote-support/blog/how-to-log-in-to-remote-desktop-without-a-password/
- https://serverfault.com/questions/877238/remote-desktop-to-windows-machine-without-password-no-domain
- https://www.makeuseof.com/connect-remote-desktop-without-password-windows-11/
- https://www.thewindowsclub.com/how-to-enable-remote-desktop-without-password-in-windows-11-10
- https://rds-tools.com/how-to-log-in-to-remote-desktop-without-a-password/
- https://www.anyviewer.com/how-to/connect-remote-desktop-without-password-0007.html
- https://techjourney.net/enable-allow-remote-desktop-login-without-password-use-blank-null-password-in-windows-10-8-7-vista-xp/
