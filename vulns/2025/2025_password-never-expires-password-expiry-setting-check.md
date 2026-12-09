---
title: 'password-never-expires: Password Expiry Setting Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: password never expires
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/password-never-expires.yaml
biupoc_url: https://poc.biu.life/ti/qN4_8rHCblBm17iyt4fYoMca6F760WZXAMVD3W_wRpF2a6BXD-7yMi17RwIIsB3dmYkCy2-rq-pj_VaVn3YdM9oU4QH8
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://specopssoft.com/blog/finding-active-directory-passwords-set-to-never-expire/
- https://admindroid.com/how-to-get-all-password-never-expire-users-report-in-active-directory
- https://www.manageengine.com/products/self-service-password/powershell/how-to-change-password-never-expires-attribute-and-expiration-date.html
- https://learn.microsoft.com/en-us/microsoft-365/admin/manage/set-password-expiration-policy?view=o365-worldwide
- https://www.ravenswoodtechnology.com/password-never-expires-attribute/
---

# password-never-expires: Password Expiry Setting Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qN4_8rHCblBm17iyt4fYoMca6F760WZXAMVD3W_wRpF2a6BXD-7yMi17RwIIsB3dmYkCy2-rq-pj_VaVn3YdM9oU4QH8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：password never expires
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure the "Password never expires" setting is disabled for all active user accounts so that password expiration policies can be enforced effectively.

## PoC

```yaml
id: password-never-expires

info:
  name: Password Expiry Setting Check
  author: nukunga[SungHyunJeon]
  severity: medium
  description:
    Ensure the "Password never expires" setting is disabled for all active user accounts so that password expiration policies can be enforced effectively.
  impact: |
    Enabling the "Password never expires" setting overrides the maximum password age policy, preventing its enforcement and increasing the likelihood of credential compromise.
  remediation: |
    Disable the "Password never expires" setting using one of the following methods:
    - Command Line: > wmic useraccount where name="USERNAME" set passwordexpires=true
    - GUI: Use Local Security Policy to modify the user account settings accordingly.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/?boardId=bbs_0000000000000004&mode=view&cntId=85
  tags: code,windows-audit,kisa,account-management,password-policy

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
      # Check all local, active user accounts for the password expiry setting
      $users = Get-WmiObject -Class Win32_UserAccount -Filter "LocalAccount=True and Disabled=False"
      $vulnerable = $users | Where-Object { $_.PasswordExpires -eq $false }
      if ($vulnerable) {
          "PASSWORD_NEVER_EXPIRES_ENABLED"
      } else {
          "PASSWORD_NEVER_EXPIRES_DISABLED"
      }

    matchers:
      - type: word
        words:
          - "PASSWORD_NEVER_EXPIRES_ENABLED"
# digest: 4a0a0047304502203a4e9f5693235c56c670435681254344148b0278f6a6eca57a8b7f5efd5391ff022100e4ea776f07c36b837213a54e95d5e4f3bcc8344ef8b382bf3875c45303b56a3d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_password-never-expires-password-expiry-setting-check.yaml`](../../pocs/2025/2025_password-never-expires-password-expiry-setting-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/kisa/password-never-expires.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://specopssoft.com/blog/finding-active-directory-passwords-set-to-never-expire/
- https://admindroid.com/how-to-get-all-password-never-expire-users-report-in-active-directory
- https://www.manageengine.com/products/self-service-password/powershell/how-to-change-password-never-expires-attribute-and-expiration-date.html
- https://learn.microsoft.com/en-us/microsoft-365/admin/manage/set-password-expiration-policy?view=o365-worldwide
- https://www.ravenswoodtechnology.com/password-never-expires-attribute/
