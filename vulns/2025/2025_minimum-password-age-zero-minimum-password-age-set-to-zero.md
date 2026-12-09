---
title: 'minimum-password-age-zero: Minimum Password Age Set to Zero'
cve: ''
severity: 中危
type: ''
vendor: ''
product: minimum password age zero
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/minimum-password-age-zero.yaml
biupoc_url: https://poc.biu.life/ti/aseVlH2-LjT8qm04bxzlG4seukyrardkMUC2-oRl9CuhnA3PVH7TIGHNM3TlM2rn3_KVFoMcrjvPi7N0hs8MAX0Qi3-h_kPH
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/minimum-password-age
- https://github.com/projectdiscovery/nuclei-templates/blob/main/.review-bot
- https://www.tenable.com/audits/items/CIS_MS_Windows_7_v3.2.0_Level_1.audit:85fcf2ee90357584b00cb2fced9c7947
- https://www.stigviewer.com/stigs/microsoft_windows_server_2019/2025-02-25/finding/V-205656
- https://security.stackexchange.com/questions/78758/what-is-the-purpose-of-the-password-minimum-age-setting
- https://www.reddit.com/r/sysadmin/comments/104omj1/what_is_your_minimum_password_age_it_is_really/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh994570(v=ws.11)
- https://www.ninjaone.com/blog/configure-password-age-for-local-accounts/
- https://serverfault.com/questions/493134/what-is-the-rationale-for-a-minimum-password-age
- https://www.experts-exchange.com/questions/23794505/Group-Policy-Setting-for-Minimum-Password-Age-0-not-working.html
---

# minimum-password-age-zero: Minimum Password Age Set to Zero

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aseVlH2-LjT8qm04bxzlG4seukyrardkMUC2-oRl9CuhnA3PVH7TIGHNM3TlM2rn3_KVFoMcrjvPi7N0hs8MAX0Qi3-h_kPH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：minimum password age zero
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the minimum password age is set to zero, allowing immediate password changes and potential reuse.

## PoC

```yaml
id: minimum-password-age-zero

info:
  name: Minimum Password Age Set to Zero
  author: princechaddha
  severity: medium
  description: Checks if the minimum password age is set to zero, allowing immediate password changes and potential reuse.
  impact: |
    Allowing a password age of zero may lead to the rapid reuse of weak passwords, reducing account security.
  remediation: |
    Set a reasonable minimum password age to prevent users from reusing old passwords frequently.
  tags: windows, password, policy, code, windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - cmd
    args:
      - /c
    pattern: "*.cmd"
    source: |
      net accounts

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Minimum password age (days):                          0"
        negative: true

      - type: word
        words:
          - "Minimum password age"
# digest: 4a0a004730450220290c173453310c97a4cf343b2305a0dda63b10bab7b977502b2e9b8ceb74c74c022100e01f81b587d051cca84137419943af7eccbb4fb82b4e009e97399d44f355ab0f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_minimum-password-age-zero-minimum-password-age-set-to-zero.yaml`](../../pocs/2025/2025_minimum-password-age-zero-minimum-password-age-set-to-zero.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/minimum-password-age-zero.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/minimum-password-age
- https://github.com/projectdiscovery/nuclei-templates/blob/main/.review-bot
- https://www.tenable.com/audits/items/CIS_MS_Windows_7_v3.2.0_Level_1.audit:85fcf2ee90357584b00cb2fced9c7947
- https://www.stigviewer.com/stigs/microsoft_windows_server_2019/2025-02-25/finding/V-205656
- https://security.stackexchange.com/questions/78758/what-is-the-purpose-of-the-password-minimum-age-setting
- https://www.reddit.com/r/sysadmin/comments/104omj1/what_is_your_minimum_password_age_it_is_really/
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh994570(v=ws.11)
- https://www.ninjaone.com/blog/configure-password-age-for-local-accounts/
- https://serverfault.com/questions/493134/what-is-the-rationale-for-a-minimum-password-age
- https://www.experts-exchange.com/questions/23794505/Group-Policy-Setting-for-Minimum-Password-Age-0-not-working.html
