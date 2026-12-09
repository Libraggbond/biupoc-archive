---
title: 'shutdown-without-logon-allowed: System Allows Shutdown Without Logging On'
cve: ''
severity: 中危
type: ''
vendor: ''
product: shutdown-without-logon-allowed
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/shutdown-without-logon-allowed.yaml
biupoc_url: https://poc.biu.life/ti/tqHlp9jHLIfOg0QD9skP5zMWoNgPfm9kA_I9Xq8w4W8OFnmhIrhqy_PFIIgKyZN3WEaTRr-xsCSyaA9mvCLtGxt19dNqBFoBKGNedjwN1XjswFS0rQ
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/shutdown-allow-system-to-be-shut-down-without-having-to-log-on
- https://www.tenable.com/audits/items/CIS_MS_SERVER_2012_Level_1_v2.2.0.audit:9399b80ae145c4b42157c8dd5c290697
- https://security.stackexchange.com/questions/199246/win-10-hardening-importance-of-allow-system-to-be-shut-down-without-having-to
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=ShutAllow
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/jj852274(v=ws.11)
- http://smallvoid.com/article/winnt-logon-shutdown.html
- https://www.manageengine.com/products/active-directory-audit/kb/security-policy-settings/shutdown-allow-system-to-be-shut-down-without-having-to-log-on.html
- https://www.elevenforum.com/t/shutdown-without-logon-button-the-saga-continues.37028/
---

# shutdown-without-logon-allowed: System Allows Shutdown Without Logging On

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tqHlp9jHLIfOg0QD9skP5zMWoNgPfm9kA_I9Xq8w4W8OFnmhIrhqy_PFIIgKyZN3WEaTRr-xsCSyaA9mvCLtGxt19dNqBFoBKGNedjwN1XjswFS0rQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：shutdown-without-logon-allowed
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the system allows shutdown without logging on, which could lead to denial-of-service attacks.

## PoC

```yaml
id: shutdown-without-logon-allowed

info:
  name: System Allows Shutdown Without Logging On
  author: princechaddha
  severity: medium
  description: Checks if the system allows shutdown without logging on, which could lead to denial-of-service attacks.
  impact: |
    Allowing shutdown without logging on can result in denial-of-service or unauthorized shutdown of the system.
  remediation: |
    Restrict system shutdown to logged-in users to prevent unauthorized access.
  tags: windows,shutdown,logon,code,windows-audit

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
      Get-ItemProperty -Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System' -Name 'ShutdownWithoutLogon'

    matchers:
      - type: word
        words:
          - "shutdownwithoutlogon : 1"
# digest: 4a0a0047304502203dc0310df6f3f545cf9d6f636bb208cbba9063e77a4cf923c6f42d8d0ec65487022100e7d0ad69baa36f21564db18a402cc7101512821e2dc27fbf23503bae8c8ae369:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shutdown-without-logon-allowed-system-allows-shutdown-without-logging-on.yaml`](../../pocs/2025/2025_shutdown-without-logon-allowed-system-allows-shutdown-without-logging-on.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/shutdown-without-logon-allowed.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/shutdown-allow-system-to-be-shut-down-without-having-to-log-on
- https://www.tenable.com/audits/items/CIS_MS_SERVER_2012_Level_1_v2.2.0.audit:9399b80ae145c4b42157c8dd5c290697
- https://security.stackexchange.com/questions/199246/win-10-hardening-importance-of-allow-system-to-be-shut-down-without-having-to
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=ShutAllow
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/jj852274(v=ws.11)
- http://smallvoid.com/article/winnt-logon-shutdown.html
- https://www.manageengine.com/products/active-directory-audit/kb/security-policy-settings/shutdown-allow-system-to-be-shut-down-without-having-to-log-on.html
- https://www.elevenforum.com/t/shutdown-without-logon-button-the-saga-continues.37028/
