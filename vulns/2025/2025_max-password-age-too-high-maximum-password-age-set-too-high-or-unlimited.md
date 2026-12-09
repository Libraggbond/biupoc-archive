---
title: 'max-password-age-too-high: Maximum Password Age Set Too High or Unlimited'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Max Password Age
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/max-password-age-too-high.yaml
biupoc_url: https://poc.biu.life/ti/CpVOGFhsy2xbEBeeAtx8gmQvtJ8ysasQO0k4aRq3rtK-D7tanIRIMEJ-BkbpSAThCBUML5uBM76iOacmIE1mDTxHoZcTIfz9EtPtFv523gWQO6uUnEXKDV4cJQ
references:
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-password-age
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh994573(v=ws.11)
- https://netwrix.com/en/resources/blog/active-directory-password-policy/
- https://www.tenable.com/audits/items/CIS_MS_Windows_8.1_v2.4.1_Level_1.audit:6e2d843f583c2ff992296f470b007d71
- https://nuclei-templates.com/vulnerability/dast/
- https://www.manageengine.com/vulnerability-management/misconfiguration/password-policy/maximum-password-age-to-45-days-windows-password-security.html
- https://thehackernews.com/2020/12/how-to-use-password-length-to-set-best.html
- https://serverfault.com/questions/588579/group-policy-maximum-password-age-fails-to-apply
- https://www.tenable.com/audits/items/CIS_MS_InTune_for_Windows_11_Level_1_v1.0.0.audit:e2c4e89102aa70d29a275de43563c022
---

# max-password-age-too-high: Maximum Password Age Set Too High or Unlimited

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CpVOGFhsy2xbEBeeAtx8gmQvtJ8ysasQO0k4aRq3rtK-D7tanIRIMEJ-BkbpSAThCBUML5uBM76iOacmIE1mDTxHoZcTIfz9EtPtFv523gWQO6uUnEXKDV4cJQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Max Password Age
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the maximum password age allows passwords to be used indefinitely.

## PoC

```yaml
id: max-password-age-too-high

info:
  name: Maximum Password Age Set Too High or Unlimited
  author: princechaddha
  severity: medium
  description: Checks if the maximum password age allows passwords to be used indefinitely.
  impact: |
    Allowing long or unlimited password lifetimes increases the risk of compromised credentials.
  remediation: |
    Set a reasonable maximum password age to force regular password changes.
  tags: policy,code,windows-audit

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

    matchers:
      - type: word
        words:
          - "Maximum password age (days):                          0"
# digest: 4b0a004830460221009dd39474124d2a7b9d6be0e092610f8fe4d3f62fab7496062dff69edf290a984022100afdbcc717b11761d91ef8e9edfdfa22b31ee564cffcf2e1c237655f3c2abca5f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_max-password-age-too-high-maximum-password-age-set-too-high-or-unlimited.yaml`](../../pocs/2025/2025_max-password-age-too-high-maximum-password-age-set-too-high-or-unlimited.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/max-password-age-too-high.yaml
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-password-age
- https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh994573(v=ws.11)
- https://netwrix.com/en/resources/blog/active-directory-password-policy/
- https://www.tenable.com/audits/items/CIS_MS_Windows_8.1_v2.4.1_Level_1.audit:6e2d843f583c2ff992296f470b007d71
- https://nuclei-templates.com/vulnerability/dast/
- https://www.manageengine.com/vulnerability-management/misconfiguration/password-policy/maximum-password-age-to-45-days-windows-password-security.html
- https://thehackernews.com/2020/12/how-to-use-password-length-to-set-best.html
- https://serverfault.com/questions/588579/group-policy-maximum-password-age-fails-to-apply
- https://www.tenable.com/audits/items/CIS_MS_InTune_for_Windows_11_Level_1_v1.0.0.audit:e2c4e89102aa70d29a275de43563c022
