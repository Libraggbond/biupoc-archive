---
title: 'guest-account-enabled: Guest Account Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Guest Account Enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/guest-account-enabled.yaml
biupoc_url: https://poc.biu.life/ti/a5tx3FKCKs7TFbM1yEMxPpt71HfD4PO-RzhrmxoxjM79OJ4DMVICeWHAXXLIdR1NB09iKJqH4Dr5
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/accounts-guest-account-status
- https://www.tenable.com/indicators/ioe/ad/C-GUEST-ACCOUNT
- https://superuser.com/questions/1526554/whats-up-with-guest-accounts-in-windows-10-and-11-can-i-have-one
- https://www.beyondtrust.com/resources/glossary/guest-account
- https://documentation.decisions.com/docs/enabling-a-guest-account
- https://www.elevenforum.com/t/should-i-enable-the-built-in-guest-account.16699/
- https://www.hakatemia.fi/en/courses/windows-information-security-basics/disabling-the-guest-account
- https://www.digitalcitizen.life/you-cant-enable-guest-account-windows-10-stop-trying/
- https://www.cayosoft.com/threat-directory/ad-domain-with-built-in-domain-guest-account-enabled/
- https://research.splunk.com/endpoint/4f8cd681-7583-47a0-9f38-6337b7adf48a/
---

# guest-account-enabled: Guest Account Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a5tx3FKCKs7TFbM1yEMxPpt71HfD4PO-RzhrmxoxjM79OJ4DMVICeWHAXXLIdR1NB09iKJqH4Dr5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Guest Account Enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the Guest account is enabled.

## PoC

```yaml
id: guest-account-enabled

info:
  name: Guest Account Enabled
  author: princechaddha
  severity: high
  description: Checks if the Guest account is enabled.
  impact: |
    Enabling the Guest account can allow unauthorized users to access the system with minimal restrictions.
  remediation: |
    Disable the Guest account to reduce the risk of unauthorized access.
  tags: windows,user,account,guest,code,windows-audit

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
      (Get-WmiObject -Class Win32_UserAccount -Filter "Name='Guest' and LocalAccount=True").Disabled

    matchers:
      - type: word
        words:
          - "False"
# digest: 4b0a0048304602210093e2da47777fb5bacd1e11ee44e508fcd2e0b8527889c159c7cd3c4a64e2f167022100a23bb59c3525976e99ead643adab4f61fd978ed1c0e9544981b2ed12aa8f3734:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_guest-account-enabled-guest-account-enabled.yaml`](../../pocs/2025/2025_guest-account-enabled-guest-account-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/guest-account-enabled.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/accounts-guest-account-status
- https://www.tenable.com/indicators/ioe/ad/C-GUEST-ACCOUNT
- https://superuser.com/questions/1526554/whats-up-with-guest-accounts-in-windows-10-and-11-can-i-have-one
- https://www.beyondtrust.com/resources/glossary/guest-account
- https://documentation.decisions.com/docs/enabling-a-guest-account
- https://www.elevenforum.com/t/should-i-enable-the-built-in-guest-account.16699/
- https://www.hakatemia.fi/en/courses/windows-information-security-basics/disabling-the-guest-account
- https://www.digitalcitizen.life/you-cant-enable-guest-account-windows-10-stop-trying/
- https://www.cayosoft.com/threat-directory/ad-domain-with-built-in-domain-guest-account-enabled/
- https://research.splunk.com/endpoint/4f8cd681-7583-47a0-9f38-6337b7adf48a/
