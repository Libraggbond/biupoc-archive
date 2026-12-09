---
title: 'null-session-allowed: Null Session Allowed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Null Session Allowed
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/null-session-allowed.yaml
biupoc_url: https://poc.biu.life/ti/a0drczRBysfwLrSeG3Uyzhp1h48s530kNhd7MQQXrsAMfeGo_a2GHFsvKizhsWwMYqOvvRpq4zY
references:
- https://www.blumira.com/integration/how-to-disable-null-session-in-windows/
- https://techcommunity.microsoft.com/blog/filecab/smb-and-null-sessions-why-your-pen-test-is-probably-wrong/1185365
- https://www.paloaltonetworks.com/cyberpedia/what-are-smb-null-sessions
- https://www.fortra.com/resources/vulnerabilities/null-session-availablesmb
- https://sensepost.com/blog/2024/guest-vs-null-session-on-windows/
- https://docs.horizon3.ai/knowledge_base/weaknesses/H3-2020-0007/
- https://www.blumira.com/glossary/null-session
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-security-allow-localsystem-null-session-fallback
- https://www.netexec.wiki/smb-protocol/enumeration/enumerate-null-sessions
- https://www.twingate.com/blog/glossary/null-session
---

# null-session-allowed: Null Session Allowed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a0drczRBysfwLrSeG3Uyzhp1h48s530kNhd7MQQXrsAMfeGo_a2GHFsvKizhsWwMYqOvvRpq4zY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Null Session Allowed
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if null sessions are allowed via any entry in the NullSessionPipes registry key, posing a security risk.

## PoC

```yaml
id: null-session-allowed

info:
  name: Null Session Allowed
  author: princechaddha
  severity: high
  description: Checks if null sessions are allowed via any entry in the NullSessionPipes registry key, posing a security risk.
  impact: |
    Allowing null sessions can lead to unauthorized access to network resources, increasing vulnerability to attacks.
  remediation: |
    Disable null sessions by ensuring no entries are allowed in the NullSessionPipes registry key.
  tags: windows,null-session,code,windows-audit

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
      if ((Get-ItemProperty -Path 'HKLM:\SYSTEM\CurrentControlSet\Services\LanmanServer\Parameters' -Name 'NullSessionPipes').NullSessionPipes.Count -gt 0) { "Null sessions are allowed" }

    matchers:
      - type: word
        words:
          - "Null sessions are allowed"
# digest: 490a0046304402200857b8cbdd89ddbe3d1e2c0002b8a422f90a68413fc8983053bf4833254d07a902202627156eeabfa4cba4dbee4703258acf9c1429d617e6be517b508d4a257fc70c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_null-session-allowed-null-session-allowed.yaml`](../../pocs/2025/2025_null-session-allowed-null-session-allowed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/null-session-allowed.yaml
- https://www.blumira.com/integration/how-to-disable-null-session-in-windows/
- https://techcommunity.microsoft.com/blog/filecab/smb-and-null-sessions-why-your-pen-test-is-probably-wrong/1185365
- https://www.paloaltonetworks.com/cyberpedia/what-are-smb-null-sessions
- https://www.fortra.com/resources/vulnerabilities/null-session-availablesmb
- https://sensepost.com/blog/2024/guest-vs-null-session-on-windows/
- https://docs.horizon3.ai/knowledge_base/weaknesses/H3-2020-0007/
- https://www.blumira.com/glossary/null-session
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/network-security-allow-localsystem-null-session-fallback
- https://www.netexec.wiki/smb-protocol/enumeration/enumerate-null-sessions
- https://www.twingate.com/blog/glossary/null-session
