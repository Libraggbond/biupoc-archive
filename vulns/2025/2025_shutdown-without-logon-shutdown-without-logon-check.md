---
title: 'shutdown-without-logon: Shutdown Without Logon Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Shutdown Without Logon
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/shutdown-without-logon.yaml
biupoc_url: https://poc.biu.life/ti/xAkFvd688rVbS6QdzsV-hAp3GDzCP_SPy2oUPJLgKuDczuqUvUR958XdA2hLfahMe7mHNBaGzus6NjFF0LRgEw
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/shutdown-allow-system-to-be-shut-down-without-having-to-log-on
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=ShutAllow
- https://www.tenable.com/audits/items/CIS_MS_SERVER_2012_Level_1_v2.2.0.audit:9399b80ae145c4b42157c8dd5c290697
- https://www2.isye.gatech.edu/~mgoetsch/cali/Windows%20Configuration/Windows%20Configuration%20Html/ShutdownwithoutLogon_NTOnly_.htm
- https://www.elevenforum.com/t/shutdown-without-logon-button-the-saga-continues.37028/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/jj852274(v=ws.11)
- https://www.manageengine.com/products/active-directory-audit/kb/security-policy-settings/shutdown-allow-system-to-be-shut-down-without-having-to-log-on.html
- http://smallvoid.com/article/winnt-logon-shutdown.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://www.top-password.com/blog/remove-shutdown-button-from-windows-login-screen/
---

# shutdown-without-logon: Shutdown Without Logon Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xAkFvd688rVbS6QdzsV-hAp3GDzCP_SPy2oUPJLgKuDczuqUvUR958XdA2hLfahMe7mHNBaGzus6NjFF0LRgEw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Shutdown Without Logon
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure the "Shutdown Without Logon" policy is disabled by confirming that the ShutdownWithoutLogon registry value is set to 0. If enabled, the system permits shutdown from the logon screen, increasing the risk of unauthorized shutdowns.

## PoC

```yaml
id: shutdown-without-logon

info:
  name: Shutdown Without Logon Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description: |
    Ensure the "Shutdown Without Logon" policy is disabled by confirming that the ShutdownWithoutLogon registry value is set to 0. If enabled, the system permits shutdown from the logon screen, increasing the risk of unauthorized shutdowns.
  impact: |
    When enabled, this setting permits unauthorized users to shut down the system without logging in, which can lead to service interruptions.
  remediation: |
    Disable this policy by setting the ShutdownWithoutLogon registry value to 0 at:
    - HKLM:\Software\Microsoft\Windows\CurrentVersion\Policies\System
    - Alternatively, configure the setting through the Local Security Policy.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: code,windows-audit,kisa,registry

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
      $regPath = "HKLM:\Software\Microsoft\Windows\CurrentVersion\policies\system"
      $shutdownValue = (Get-ItemProperty -Path $regPath -Name ShutdownWithoutLogon -ErrorAction SilentlyContinue).ShutdownWithoutLogon
      if ($shutdownValue -eq 0) {
          "SHUTDOWN_WITHOUT_LOGON_DISABLED"
      } else {
          "SHUTDOWN_WITHOUT_LOGON_ENABLED"
      }

    matchers:
      - type: word
        words:
          - "SHUTDOWN_WITHOUT_LOGON_ENABLED"
# digest: 4a0a00473045022018857656947f47ed923eb8d6a88640c2ac9b97657ddfe5469fa3bba48425626f022100e6f589dadc2638398601e3c32538720e816c66f368ae54cbfc6f52dccd2a0de6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shutdown-without-logon-shutdown-without-logon-check.yaml`](../../pocs/2025/2025_shutdown-without-logon-shutdown-without-logon-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/shutdown-without-logon.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/shutdown-allow-system-to-be-shut-down-without-having-to-log-on
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=ShutAllow
- https://www.tenable.com/audits/items/CIS_MS_SERVER_2012_Level_1_v2.2.0.audit:9399b80ae145c4b42157c8dd5c290697
- https://www2.isye.gatech.edu/~mgoetsch/cali/Windows%20Configuration/Windows%20Configuration%20Html/ShutdownwithoutLogon_NTOnly_.htm
- https://www.elevenforum.com/t/shutdown-without-logon-button-the-saga-continues.37028/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/jj852274(v=ws.11)
- https://www.manageengine.com/products/active-directory-audit/kb/security-policy-settings/shutdown-allow-system-to-be-shut-down-without-having-to-log-on.html
- http://smallvoid.com/article/winnt-logon-shutdown.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://www.top-password.com/blog/remove-shutdown-button-from-windows-login-screen/
