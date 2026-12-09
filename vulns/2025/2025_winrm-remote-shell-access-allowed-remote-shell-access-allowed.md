---
title: 'winrm-remote-shell-access-allowed: Remote Shell Access Allowed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: winrm
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/winrm-remote-shell-access-allowed.yaml
biupoc_url: https://poc.biu.life/ti/UKeJCuxOb0ZTeDA0wPlt7_kZ4hntW-MBDovH0-IUsWJ57VwRE5aKCCYz-lPk6ud3N0SSczQOebFCNauXRk8WRVbC1dzQ6CdZgQ
references:
- https://www.tenable.com/audits/items/CIS_MS_Windows_8.1_v2.4.0_Level_2.audit:56a54d5671c2058f0bea7e955e91bb20
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/remote/how-to-enable-windows-remote-shell
- https://superuser.com/questions/1051813/how-to-properly-set-the-allow-remote-shell-access-setting-in-group-policy-so-a
- https://www.ibm.com/docs/en/tarm/8.19.5?topic=ewrm-enabling-windows-remote-management-through-global-policy-objects
- https://gpsearch.azurewebsites.net/default.aspx?policyid=2779&lang=en-US
- https://serverfault.com/questions/590515/how-to-allow-access-to-winrs-for-non-admin-user
- https://attack.mitre.org/techniques/T1021/006/
- https://www.elastic.co/guide/en/security/8.19/incoming-execution-via-winrm-remote-shell.html
- https://learn.microsoft.com/en-us/windows/win32/winrm/installation-and-configuration-for-windows-remote-management
- https://nuclei-templates.com/vulnerability/dast/
---

# winrm-remote-shell-access-allowed: Remote Shell Access Allowed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UKeJCuxOb0ZTeDA0wPlt7_kZ4hntW-MBDovH0-IUsWJ57VwRE5aKCCYz-lPk6ud3N0SSczQOebFCNauXRk8WRVbC1dzQ6CdZgQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：winrm
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if remote shell access via WinRM is allowed, which can be exploited.

## PoC

```yaml
id: winrm-remote-shell-access-allowed

info:
  name: Remote Shell Access Allowed
  author: princechaddha
  severity: high
  description: Checks if remote shell access via WinRM is allowed, which can be exploited.
  impact: |
    Remote shell access could allow unauthorized access to critical system components.
  remediation: |
    Disable remote shell access in WinRM.
  tags: winrm,remote-shell,code,windows-audit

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
      (Get-Item WSMan:\localhost\Shell).AllowRemoteShellAccess

    matchers:
      - type: word
        words:
          - "True"
# digest: 4a0a00473045022100cb8c2397af57a78add94b8be79fd44450acb658ac755ea63dbc4b705a098f8d90220467aa5193885ff95a20ffb87f6944b404071159462e60e8d67d939c6243103e9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_winrm-remote-shell-access-allowed-remote-shell-access-allowed.yaml`](../../pocs/2025/2025_winrm-remote-shell-access-allowed-remote-shell-access-allowed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/winrm-remote-shell-access-allowed.yaml
- https://www.tenable.com/audits/items/CIS_MS_Windows_8.1_v2.4.0_Level_2.audit:56a54d5671c2058f0bea7e955e91bb20
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/remote/how-to-enable-windows-remote-shell
- https://superuser.com/questions/1051813/how-to-properly-set-the-allow-remote-shell-access-setting-in-group-policy-so-a
- https://www.ibm.com/docs/en/tarm/8.19.5?topic=ewrm-enabling-windows-remote-management-through-global-policy-objects
- https://gpsearch.azurewebsites.net/default.aspx?policyid=2779&lang=en-US
- https://serverfault.com/questions/590515/how-to-allow-access-to-winrs-for-non-admin-user
- https://attack.mitre.org/techniques/T1021/006/
- https://www.elastic.co/guide/en/security/8.19/incoming-execution-via-winrm-remote-shell.html
- https://learn.microsoft.com/en-us/windows/win32/winrm/installation-and-configuration-for-windows-remote-management
- https://nuclei-templates.com/vulnerability/dast/
