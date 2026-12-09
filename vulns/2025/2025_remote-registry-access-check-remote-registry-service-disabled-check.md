---
title: 'remote-registry-access-check: Remote Registry Service Disabled Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: remote registry access check
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/remote-registry-access-check.yaml
biupoc_url: https://poc.biu.life/ti/DqdD6-Na8JBPZd-8Wvvw5ze8O0Gm99C_e--FFu-013QZRQp4pA4fgz5ygzJvfgWpyaBdfpi7Hcob8teZRfGJXbKt8PLYHY_faVJgdRWg0PZP
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://www.reddit.com/r/Veeam/comments/xlwwwk/remote_registry_service_is_disabled_check/
- https://docs.recastsoftware.com/help/enable-remote-registry
- https://superuser.com/questions/1630614/enable-registry-editing-on-remote-machine
- https://success.trendmicro.com/en-US/solution/KA-0010077
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_11_Stand-alone_v5.0.0_L2.audit:09378e9c7ee97e4c677a54f0514a3b5b
- https://solarwindscore.my.site.com/SuccessCenter/s/article/Remote-registry-service-is-disabled-or-not-running-on-the-machine
- https://stackoverflow.com/questions/27375012/check-remote-wmi-and-remote-registry
- https://learn.microsoft.com/en-us/answers/questions/3270425/something-keeps-enabling-remote-registry
- https://help.splunk.com/en/appdynamics-saas/database-visibility/25.4.0/add-database-collectors/configure-the-database-agent-to-monitor-server-hardware/configure-wmi-permissions-and-security/enable-remote-registry-access
- https://docs.biztalk360.com/docs/remote-registry-access-permission
- https://support.languard.gfi.com/article/122361-why-do-i-need-to-enable-remote-registry-service
- https://forum.greenbone.net/t/could-not-start-remote-registry-service-on-eol-windows/14803
- https://www.ibm.com/docs/en/qsip/7.4.0?topic=swba-enabling-remote-registry-access-assets-windows-operating-system
- https://www.lifewire.com/how-to-connect-to-a-remote-registry-2625147
- https://www.tenable.com/audits/items/CIS_Microsoft_Intune_for_Windows_11_v4.0.0_L2.audit:710994480378a46328daf1069b00e6c4
- https://community.spiceworks.com/t/should-remote-registry-service-be-enabled-or-disabled-on-a-domain-network/588907
- https://serverfault.com/questions/533201/is-it-safe-to-enable-remote-registry-service-in-lan-windows-7
---

# remote-registry-access-check: Remote Registry Service Disabled Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DqdD6-Na8JBPZd-8Wvvw5ze8O0Gm99C_e--FFu-013QZRQp4pA4fgz5ygzJvfgWpyaBdfpi7Hcob8teZRfGJXbKt8PLYHY_faVJgdRWg0PZP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：remote registry access check
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure the Remote Registry Service is disabled to block remote access to the Windows registry. Allowing remote registry access can lead to unauthorized changes and pose a serious security risk.

## PoC

```yaml
id: remote-registry-access-check

info:
  name: Remote Registry Service Disabled Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description: |
    Ensure the Remote Registry Service is disabled to block remote access to the Windows registry. Allowing remote registry access can lead to unauthorized changes and pose a serious security risk.
  impact: |
    If the Remote Registry Service is enabled, attackers with administrative privileges could remotely access and modify registry settings, heightening the risk of system compromise.
  remediation: |
    Disable the Remote Registry Service by setting its startup type to "Disabled" (Start value = 4) using one of the following methods:
    - Registry Editor: Navigate to
       - HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\RemoteRegistry and set the Start value to 4.
        - Services Console: Locate the Remote Registry service, set its startup type to "Disabled", and stop the service.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: code,windows-audit,kisa,registry,remote-access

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
      $remoteRegistry = Get-Service -Name RemoteRegistry -ErrorAction SilentlyContinue
      if ($remoteRegistry -and $remoteRegistry.Status -eq "Running") {
          "REMOTE_REGISTRY_ENABLED"
      } else {
          "REMOTE_REGISTRY_DISABLED"
      }

    matchers:
      - type: word
        words:
          - "REMOTE_REGISTRY_ENABLED"
# digest: 490a0046304402203fb235c6a7ca71c6858e31c863effedd845cf40e384b97b22051a206c0bbcc08022020ec6be858126ba85edc925c32e91882a68c38aadf86a1793bcd5670c54fde24:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_remote-registry-access-check-remote-registry-service-disabled-check.yaml`](../../pocs/2025/2025_remote-registry-access-check-remote-registry-service-disabled-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/remote-registry-access-check.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://www.reddit.com/r/Veeam/comments/xlwwwk/remote_registry_service_is_disabled_check/
- https://docs.recastsoftware.com/help/enable-remote-registry
- https://superuser.com/questions/1630614/enable-registry-editing-on-remote-machine
- https://success.trendmicro.com/en-US/solution/KA-0010077
- https://www.tenable.com/audits/items/CIS_Microsoft_Windows_11_Stand-alone_v5.0.0_L2.audit:09378e9c7ee97e4c677a54f0514a3b5b
- https://solarwindscore.my.site.com/SuccessCenter/s/article/Remote-registry-service-is-disabled-or-not-running-on-the-machine
- https://stackoverflow.com/questions/27375012/check-remote-wmi-and-remote-registry
- https://learn.microsoft.com/en-us/answers/questions/3270425/something-keeps-enabling-remote-registry
- https://help.splunk.com/en/appdynamics-saas/database-visibility/25.4.0/add-database-collectors/configure-the-database-agent-to-monitor-server-hardware/configure-wmi-permissions-and-security/enable-remote-registry-access
- https://docs.biztalk360.com/docs/remote-registry-access-permission
- https://support.languard.gfi.com/article/122361-why-do-i-need-to-enable-remote-registry-service
- https://forum.greenbone.net/t/could-not-start-remote-registry-service-on-eol-windows/14803
- https://www.ibm.com/docs/en/qsip/7.4.0?topic=swba-enabling-remote-registry-access-assets-windows-operating-system
- https://www.lifewire.com/how-to-connect-to-a-remote-registry-2625147
- https://www.tenable.com/audits/items/CIS_Microsoft_Intune_for_Windows_11_v4.0.0_L2.audit:710994480378a46328daf1069b00e6c4
- https://community.spiceworks.com/t/should-remote-registry-service-be-enabled-or-disabled-on-a-domain-network/588907
- https://serverfault.com/questions/533201/is-it-safe-to-enable-remote-registry-service-in-lan-windows-7
