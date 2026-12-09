---
title: 'auto-logon-enabled: AutoLogon Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: AutoLogon
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/auto-logon-enabled.yaml
biupoc_url: https://poc.biu.life/ti/AbHV6AUhMwX93dKx4GTumYI6d8JilXtLzid6iXGgjyuKPyK_xY2gSGSSGc_eQVmTy-zueHM
references:
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/user-profiles-and-logon/turn-on-automatic-logon
- https://learn.microsoft.com/en-us/sysinternals/downloads/autologon
- https://www.coretechnologies.com/blog/windows/is-auto-logon-safe/
- https://calcomsoftware.com/autoadminlogon-worth-the-extra-risk/
- https://support.ashampoo.com/hc/en-us/articles/360016282173-How-to-enable-Auto-Login-in-Windows-10
- https://serverfault.com/questions/9102/how-to-enable-automatic-logon-for-a-computer-in-windows-domain
- https://support.logmein.com/remotelyanywhere/help/enabling-windows-automatic-logon-autologon
- https://keithga.wordpress.com/2013/12/19/sysinternals-autologon-and-securely-encrypting-passwords/
- https://community.spiceworks.com/t/how-to-enable-auto-login-on-windows-11-23h2/1068140
- https://hartiga.de/windows-server/windows-server-2025-autologon/
---

# auto-logon-enabled: AutoLogon Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AbHV6AUhMwX93dKx4GTumYI6d8JilXtLzid6iXGgjyuKPyK_xY2gSGSSGc_eQVmTy-zueHM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：AutoLogon
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if automatic logon is enabled, allowing users to bypass login prompts.

## PoC

```yaml
id: auto-logon-enabled

info:
  name: AutoLogon Enabled
  author: princechaddha
  severity: medium
  description: Checks if automatic logon is enabled, allowing users to bypass login prompts.
  impact: |
    AutoLogon can allow unauthorized users to access the system without authentication.
  remediation: |
    Disable AutoLogon to ensure users are prompted for credentials.
  tags: autologon,login,code,windows-audit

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
      (Get-ItemProperty -Path 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon' -Name 'AutoAdminLogon' -ErrorAction SilentlyContinue).AutoAdminLogon -eq '1'

    matchers:
      - type: word
        words:
          - "True"
# digest: 4b0a004830460221009d777ec93475e84cd0be934d2fd26fbc6098cc97b17a39e0e12c7159e7b0c210022100cf2d9c35201666ef87feebc3ff5f075d24b17342bebf6fd0970cfe7fc2d6336d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_auto-logon-enabled-autologon-enabled.yaml`](../../pocs/2025/2025_auto-logon-enabled-autologon-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/auto-logon-enabled.yaml
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/user-profiles-and-logon/turn-on-automatic-logon
- https://learn.microsoft.com/en-us/sysinternals/downloads/autologon
- https://www.coretechnologies.com/blog/windows/is-auto-logon-safe/
- https://calcomsoftware.com/autoadminlogon-worth-the-extra-risk/
- https://support.ashampoo.com/hc/en-us/articles/360016282173-How-to-enable-Auto-Login-in-Windows-10
- https://serverfault.com/questions/9102/how-to-enable-automatic-logon-for-a-computer-in-windows-domain
- https://support.logmein.com/remotelyanywhere/help/enabling-windows-automatic-logon-autologon
- https://keithga.wordpress.com/2013/12/19/sysinternals-autologon-and-securely-encrypting-passwords/
- https://community.spiceworks.com/t/how-to-enable-auto-login-on-windows-11-23h2/1068140
- https://hartiga.de/windows-server/windows-server-2025-autologon/
