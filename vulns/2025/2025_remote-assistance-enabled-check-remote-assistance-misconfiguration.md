---
title: 'remote-assistance-enabled: Check Remote Assistance Misconfiguration'
cve: ''
severity: 中危
type: ''
vendor: ''
product: remote-assistance-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/remote-assistance-enabled.yaml
biupoc_url: https://poc.biu.life/ti/H_Ur8oq-y_PyYnt7BDOp8aGP9lyxFvRjll9BunezxuHAez3K8HMeuqsp-9oqKAj5y8b5FLdK-ej6J3_Y12qvVE6YKtJi-jAF55rTJptPjGJb
references:
- https://support.microsoft.com/en-us/windows/solve-pc-problems-remotely-with-remote-assistance-cf384ff4-6269-d86e-bcfe-92d72ed55922
- https://www.reddit.com/r/sysadmin/comments/5obocy/how_to_enable_microsoft_remote_assistance/
- https://www.ninjaone.com/blog/enable-or-disable-remote-assistance-connections/
- https://www.youtube.com/watch?v=LMp3WXpmWP0
- https://community.spiceworks.com/t/windows-remote-assistance-request-control-issue-windows-10/526070
- https://hammersoftware.com/how-to-enable-remote-assistance-and-allow-access-through-the-windows-firewall-with-advanced-security-using-group-policy/
- https://superuser.com/questions/33289/how-to-diagnose-remote-assistance-issue
- https://www.syxsense.com/securityarticles/cis_benchmarks/syx-1033-12411.html
- https://www.youtube.com/watch?v=InII6cu5Wtw
- https://www.helpwire.app/blog/windows-10-remote-assistance-not-working/
- https://www.prajwaldesai.com/enable-remote-assistance-using-group-policy/
- https://windowsforum.com/threads/cve-2026-20824-windows-remote-assistance-security-feature-bypass-explained.396722/
- https://askleo.com/disabling-remote-access-doesnt-disable-all-remote-access/
---

# remote-assistance-enabled: Check Remote Assistance Misconfiguration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H_Ur8oq-y_PyYnt7BDOp8aGP9lyxFvRjll9BunezxuHAez3K8HMeuqsp-9oqKAj5y8b5FLdK-ej6J3_Y12qvVE6YKtJi-jAF55rTJptPjGJb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：remote-assistance-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Remote Assistance is enabled contrary to security policies.

## PoC

```yaml
id: remote-assistance-enabled

info:
  name: Check Remote Assistance Misconfiguration
  author: princechaddha
  severity: medium
  description: Checks if Remote Assistance is enabled contrary to security policies.
  impact: |
    Enabling Remote Assistance can lead to unauthorized access.
  remediation: |
    Disable Remote Assistance to comply with security policy.
  tags: remote-assistance, misconfiguration, windows-audit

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
      Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Remote Assistance' -Name 'fAllowToGetHelp' -ErrorAction SilentlyContinue | Where-Object { $_.fAllowToGetHelp -eq 1 } | Select-Object -ExpandProperty fAllowToGetHelp

    matchers:
      - type: word
        words:
          - "1"
# digest: 4a0a0047304502205608231536f1bd79ab84afeb2d36ed63a17b46b11695ff183630728b80f6778e022100daf049a73e0a6cba85286b45c22cf8e4f854f972742e79e7a0edd087e18575fa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_remote-assistance-enabled-check-remote-assistance-misconfiguration.yaml`](../../pocs/2025/2025_remote-assistance-enabled-check-remote-assistance-misconfiguration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/remote-assistance-enabled.yaml
- https://support.microsoft.com/en-us/windows/solve-pc-problems-remotely-with-remote-assistance-cf384ff4-6269-d86e-bcfe-92d72ed55922
- https://www.reddit.com/r/sysadmin/comments/5obocy/how_to_enable_microsoft_remote_assistance/
- https://www.ninjaone.com/blog/enable-or-disable-remote-assistance-connections/
- https://www.youtube.com/watch?v=LMp3WXpmWP0
- https://community.spiceworks.com/t/windows-remote-assistance-request-control-issue-windows-10/526070
- https://hammersoftware.com/how-to-enable-remote-assistance-and-allow-access-through-the-windows-firewall-with-advanced-security-using-group-policy/
- https://superuser.com/questions/33289/how-to-diagnose-remote-assistance-issue
- https://www.syxsense.com/securityarticles/cis_benchmarks/syx-1033-12411.html
- https://www.youtube.com/watch?v=InII6cu5Wtw
- https://www.helpwire.app/blog/windows-10-remote-assistance-not-working/
- https://www.prajwaldesai.com/enable-remote-assistance-using-group-policy/
- https://windowsforum.com/threads/cve-2026-20824-windows-remote-assistance-security-feature-bypass-explained.396722/
- https://askleo.com/disabling-remote-access-doesnt-disable-all-remote-access/
