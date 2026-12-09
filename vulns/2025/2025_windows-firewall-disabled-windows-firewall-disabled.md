---
title: 'windows-firewall-disabled: Windows Firewall Disabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Windows Firewall
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-firewall-disabled.yaml
biupoc_url: https://poc.biu.life/ti/24XuaHYoIM-IchHuVVMAypqH_IbGnyZ-9MRpOxGm9PazwH-JBHZcfaNwhH1Uu9KzSQ7DJpvIUE0qGb3pfw
references:
- https://support.microsoft.com/en-us/windows/firewall-and-network-protection-in-the-windows-security-app-ec0844f7-aebd-0583-67fe-601ecf5d774f
- https://superuser.com/questions/1509066/windows-10-firewall-warns-about-being-disabled-on-every-login
- https://www.elastic.co/guide/en/security/8.19/windows-firewall-disabled-via-powershell.html
- https://www.computerhope.com/issues/ch000551.htm
- https://www.alitajran.com/disable-windows-firewall-with-powershell/
- https://support.hp.com/us-en/document/ish_10658617-10658669-16
- https://www.reddit.com/r/techsupport/comments/18v79h5/windows_defender_firewall_is_disabled_and_i_cant/
- https://techdocs.broadcom.com/us/en/symantec-security-software/endpoint-security-and-management/endpoint-protection/all/Using-policies-to-manage-security/managing-firewall-protection-v15703943-d53e474/disabling-the-windows-firewall-v53744617-d53e4348.html
- https://www.manageengine.com/vulnerability-management/misconfiguration/windows-firewall/how-to-enable-windows-firewall.html
---

# windows-firewall-disabled: Windows Firewall Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/24XuaHYoIM-IchHuVVMAypqH_IbGnyZ-9MRpOxGm9PazwH-JBHZcfaNwhH1Uu9KzSQ7DJpvIUE0qGb3pfw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Windows Firewall
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Windows Firewall is disabled on any network profile.

## PoC

```yaml
id: windows-firewall-disabled

info:
  name: Windows Firewall Disabled
  author: princechaddha
  severity: high
  description: Checks if Windows Firewall is disabled on any network profile.
  impact: |
    Disabling the firewall may leave the system vulnerable to external attacks.
  remediation: |
    Ensure that the Windows Firewall is enabled for all network profiles.
  tags: windows,firewall,code,windows-audit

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
      Get-NetFirewallProfile | Where-Object { $_.Enabled -eq "False" }

    matchers:
      - type: word
        words:
          - "False"
# digest: 490a00463044022042b6032d7d469db4fdcb19cf56642c84546d36fe7866c6e614527b67b255db5802201512b59259ec05ecc2fa56d311a3585e8315dcf393730371a559102ed19c829c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_windows-firewall-disabled-windows-firewall-disabled.yaml`](../../pocs/2025/2025_windows-firewall-disabled-windows-firewall-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/windows-firewall-disabled.yaml
- https://support.microsoft.com/en-us/windows/firewall-and-network-protection-in-the-windows-security-app-ec0844f7-aebd-0583-67fe-601ecf5d774f
- https://superuser.com/questions/1509066/windows-10-firewall-warns-about-being-disabled-on-every-login
- https://www.elastic.co/guide/en/security/8.19/windows-firewall-disabled-via-powershell.html
- https://www.computerhope.com/issues/ch000551.htm
- https://www.alitajran.com/disable-windows-firewall-with-powershell/
- https://support.hp.com/us-en/document/ish_10658617-10658669-16
- https://www.reddit.com/r/techsupport/comments/18v79h5/windows_defender_firewall_is_disabled_and_i_cant/
- https://techdocs.broadcom.com/us/en/symantec-security-software/endpoint-security-and-management/endpoint-protection/all/Using-policies-to-manage-security/managing-firewall-protection-v15703943-d53e474/disabling-the-windows-firewall-v53744617-d53e4348.html
- https://www.manageengine.com/vulnerability-management/misconfiguration/windows-firewall/how-to-enable-windows-firewall.html
