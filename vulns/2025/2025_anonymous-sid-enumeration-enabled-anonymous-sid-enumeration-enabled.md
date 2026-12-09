---
title: 'anonymous-sid-enumeration-enabled: Anonymous SID Enumeration Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: anonymous-sid-enumeration-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/anonymous-sid-enumeration-enabled.yaml
biupoc_url: https://poc.biu.life/ti/1X_SQoeRtZ48OcfwXQjTOzn26xBsgrthBlfLGxuTbAIvCFWbTO2I62xOpAsO1xQYt2oOxdxcR6XmsMTkOeQnyCcDF9Zpho6k
references:
- https://learn.microsoft.com/en-us/answers/questions/850814/disable-anonymous-sid-enumeration-group-policy-set
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NAanon
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-anonymous-enumeration-of-sam-accounts-and-shares
- https://calcomsoftware.com/allow-anonymous-sid-name-translation-in-windows/
- https://www.stigviewer.com/stigs/microsoft_windows_server_2019/2025-05-23/MAC-1_Public
- https://community.spiceworks.com/t/anonymous-enumeration-of-sam-accounts/783145
- https://www.windows-active-directory.com/how-to-deny-anonymous-enumeration-of-sam-accounts-using-gpo.html
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NANoAnonShares
- https://nuclei-templates.com/vulnerability/dast/
- https://www.blumira.com/integration/how-to-disable-null-session-in-windows/
---

# anonymous-sid-enumeration-enabled: Anonymous SID Enumeration Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1X_SQoeRtZ48OcfwXQjTOzn26xBsgrthBlfLGxuTbAIvCFWbTO2I62xOpAsO1xQYt2oOxdxcR6XmsMTkOeQnyCcDF9Zpho6k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：anonymous-sid-enumeration-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if anonymous users can enumerate Security Identifiers (SIDs).

## PoC

```yaml
id: anonymous-sid-enumeration-enabled

info:
  name: Anonymous SID Enumeration Enabled
  author: princechaddha
  severity: medium
  description: Checks if anonymous users can enumerate Security Identifiers (SIDs).
  impact: |
    Allowing anonymous SID enumeration can expose user account details and increase the risk of unauthorized access.
  remediation: |
    Restrict anonymous access to SID enumeration to enhance security.
  tags: windows,code,windows-audit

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
      Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name 'EveryoneIncludesAnonymous'

    matchers:
      - type: word
        words:
          - "everyoneincludesanonymous : 1"
# digest: 490a004630440220341001bfbb00ae63b5f2edca540804bc4223a9782ebbd486299b97f2f07d517c0220638db550db92324c1cbbae53e979fad320c171dd260623483d31b2346d08050c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_anonymous-sid-enumeration-enabled-anonymous-sid-enumeration-enabled.yaml`](../../pocs/2025/2025_anonymous-sid-enumeration-enabled-anonymous-sid-enumeration-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/anonymous-sid-enumeration-enabled.yaml
- https://learn.microsoft.com/en-us/answers/questions/850814/disable-anonymous-sid-enumeration-group-policy-set
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NAanon
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-access-do-not-allow-anonymous-enumeration-of-sam-accounts-and-shares
- https://calcomsoftware.com/allow-anonymous-sid-name-translation-in-windows/
- https://www.stigviewer.com/stigs/microsoft_windows_server_2019/2025-05-23/MAC-1_Public
- https://community.spiceworks.com/t/anonymous-enumeration-of-sam-accounts/783145
- https://www.windows-active-directory.com/how-to-deny-anonymous-enumeration-of-sam-accounts-using-gpo.html
- https://www.ultimatewindowssecurity.com/wiki/page.aspx?spid=NANoAnonShares
- https://nuclei-templates.com/vulnerability/dast/
- https://www.blumira.com/integration/how-to-disable-null-session-in-windows/
