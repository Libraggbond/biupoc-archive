---
title: 'windows-anonymous-sid-enumeration-allowed: Windows Allows Anonymous SID Enumeration'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: windows
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-anonymous-sid-enumeration-allowed.yaml
biupoc_url: https://poc.biu.life/ti/B3PISh1rpfTB7SiYF5fWiUcqa7J-9vk1PHqtZKgk1MXaLktbUewNY82HCRtv_fkkHt0xCEk4xMGqXfDN-qgKGLXciT2dRscj07L1GSiMGOLcrm6dZA
references:
- https://learn.microsoft.com/en-us/answers/questions/850814/disable-anonymous-sid-enumeration-group-policy-set
- https://calcomsoftware.com/allow-anonymous-sid-name-translation-in-windows/
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NANoAnonSAM
- https://www.stigviewer.com/stigs/microsoft_windows_server_2019/2025-02-25/finding/V-205913
- https://www.reddit.com/r/activedirectory/comments/1idpo8a/enabling_nullanonymous_enumeration/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-anonymous-enumeration-of-sam-accounts-and-shares
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NAanon
- https://www.windows-active-directory.com/how-to-deny-anonymous-enumeration-of-sam-accounts-using-gpo.html
- https://calcomsoftware.com/anonymous-user-setting/
- https://www.windows-security.org/29b748db9bba1ed9af530a6449032c36/network-access-allow-anonymous-sidname-translation
---

# windows-anonymous-sid-enumeration-allowed: Windows Allows Anonymous SID Enumeration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B3PISh1rpfTB7SiYF5fWiUcqa7J-9vk1PHqtZKgk1MXaLktbUewNY82HCRtv_fkkHt0xCEk4xMGqXfDN-qgKGLXciT2dRscj07L1GSiMGOLcrm6dZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：windows
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if anonymous users can enumerate Security Identifiers (SIDs), which can expose user information.

## PoC

```yaml
id: windows-anonymous-sid-enumeration-allowed

info:
  name: Windows Allows Anonymous SID Enumeration
  author: princechaddha
  severity: medium
  description: Checks if anonymous users can enumerate Security Identifiers (SIDs), which can expose user information.
  impact: |
    Allowing anonymous SID enumeration can provide attackers with information to target specific users.
  remediation: |
    Disable anonymous SID enumeration to protect sensitive user information.
  tags: windows,anonymous,sid,security,code,windows-audit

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
      if ((Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name 'AnonymousSidNameTranslation' -ErrorAction SilentlyContinue).AnonymousSidNameTranslation -eq 1) { Write-Output 'Anonymous SID Enumeration Allowed'; }

    matchers:
      - type: word
        words:
          - "Anonymous SID Enumeration Allowed"
# digest: 4a0a004730450220381d7514da49979121faf59dc0a82e1638922d2223ccf9db2475b3bc836e6ef3022100d328f72d23ecf88abf4c52393f7c91acd950ad1809a179244c5ad5c9a669d161:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-anonymous-sid-enumeration-allowed-windows-allows-anonymous-sid-enumeration.yaml`](../../pocs/2025/2025_windows-anonymous-sid-enumeration-allowed-windows-allows-anonymous-sid-enumeration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-anonymous-sid-enumeration-allowed.yaml
- https://learn.microsoft.com/en-us/answers/questions/850814/disable-anonymous-sid-enumeration-group-policy-set
- https://calcomsoftware.com/allow-anonymous-sid-name-translation-in-windows/
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NANoAnonSAM
- https://www.stigviewer.com/stigs/microsoft_windows_server_2019/2025-02-25/finding/V-205913
- https://www.reddit.com/r/activedirectory/comments/1idpo8a/enabling_nullanonymous_enumeration/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-anonymous-enumeration-of-sam-accounts-and-shares
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NAanon
- https://www.windows-active-directory.com/how-to-deny-anonymous-enumeration-of-sam-accounts-using-gpo.html
- https://calcomsoftware.com/anonymous-user-setting/
- https://www.windows-security.org/29b748db9bba1ed9af530a6449032c36/network-access-allow-anonymous-sidname-translation
