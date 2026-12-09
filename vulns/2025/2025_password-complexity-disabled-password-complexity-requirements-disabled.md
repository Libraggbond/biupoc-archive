---
title: 'password-complexity-disabled: Password Complexity Requirements Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: password complexity disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/password-complexity-disabled.yaml
biupoc_url: https://poc.biu.life/ti/SAKN9VdIB-5m8GgYpUml-rDKIky_FlvyHnyWwlCEOJ4v0hSlSM7XGal1fEM7pCbj0kDcy5z0We5vU1Y5B5kQ5l7xqnqrja1pLq7aCjg
references:
- https://serverfault.com/questions/19611/disable-password-complexity-rule-in-active-directory
- https://learn.microsoft.com/en-us/answers/questions/4150804/im-trying-to-disable-password-requirements-and-can
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/password-must-meet-complexity-requirements
- https://knowledge.insourcess.com/supporting-technologies-ie-windows-sql-server-vmware-etc/turn-off-complex-password-requirement-in-windows
- https://hub.ivanti.com/s/article/How-to-disable-the-complex-password-requirement-in-Windows-Server-Operating-Systems
- https://community.infosecinstitute.com/discussion/26610/password-complexity-requirements-disabled
- https://blog.tiga.tech/posts/disable-the-password-complexity-for-active-directory-on-a-domain-controller/
- https://netwrix.com/en/resources/blog/active-directory-password-policy/
- https://www.youtube.com/watch?v=KiZ_qBSoN0o
- https://www.youtube.com/watch?v=YSguTPtiWx4
---

# password-complexity-disabled: Password Complexity Requirements Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SAKN9VdIB-5m8GgYpUml-rDKIky_FlvyHnyWwlCEOJ4v0hSlSM7XGal1fEM7pCbj0kDcy5z0We5vU1Y5B5kQ5l7xqnqrja1pLq7aCjg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：password complexity disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if password complexity requirements are disabled.

## PoC

```yaml
id: password-complexity-disabled

info:
  name: Password Complexity Requirements Disabled
  author: princechaddha
  severity: high
  description: Checks if password complexity requirements are disabled.
  impact: |
    Disabling password complexity can lead to the use of weak, easily guessable passwords, increasing the risk of unauthorized access.
  remediation: |
    Enable password complexity requirements to enforce the use of strong, hard-to-guess passwords.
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
      if ((Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name 'LimitBlankPasswordUse').LimitBlankPasswordUse -eq 0) { "Password complexity is disabled" }

    matchers:
      - type: word
        words:
          - "Password complexity is disabled"
# digest: 490a004630440220440bdc1b013ac0c60358a624de84dab4b1350123922ac26a4f1bd773ea25605b02204383724a3fb14cb231d4235952e3c5fd3252b781cc38f122b061488e014239e9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-complexity-disabled-password-complexity-requirements-disabled.yaml`](../../pocs/2025/2025_password-complexity-disabled-password-complexity-requirements-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/password-complexity-disabled.yaml
- https://serverfault.com/questions/19611/disable-password-complexity-rule-in-active-directory
- https://learn.microsoft.com/en-us/answers/questions/4150804/im-trying-to-disable-password-requirements-and-can
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/password-must-meet-complexity-requirements
- https://knowledge.insourcess.com/supporting-technologies-ie-windows-sql-server-vmware-etc/turn-off-complex-password-requirement-in-windows
- https://hub.ivanti.com/s/article/How-to-disable-the-complex-password-requirement-in-Windows-Server-Operating-Systems
- https://community.infosecinstitute.com/discussion/26610/password-complexity-requirements-disabled
- https://blog.tiga.tech/posts/disable-the-password-complexity-for-active-directory-on-a-domain-controller/
- https://netwrix.com/en/resources/blog/active-directory-password-policy/
- https://www.youtube.com/watch?v=KiZ_qBSoN0o
- https://www.youtube.com/watch?v=YSguTPtiWx4
