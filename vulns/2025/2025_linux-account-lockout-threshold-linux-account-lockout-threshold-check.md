---
title: 'linux-account-lockout-threshold: Linux Account Lockout Threshold Check'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Linux
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-account-lockout-threshold.yaml
biupoc_url: https://poc.biu.life/ti/N72EKC9XQpTdZAiz0yvyWev7yV0RLFy-FEQzSnrvtburL7kEVePNl8ynAGBxE0LBumqDp2eLYhmjaNLRKqXJ0pVBj9jYLcbFQTKt7s6K
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/6/html/identity_management_guide/setting_account-lockout_policies
- https://wafatech.sa/blog/linux/linux-security/configuring-account-lockout-thresholds-on-linux-servers-for-enhanced-security/
- https://medium.com/@saklaniaman2001/strengthening-security-implementing-account-lockout-after-failed-password-attempts-in-linux-e44fa5becfbb
- https://www.linuxquestions.org/questions/linux-security-4/account-lockout-policy-in-linux-295293/
- https://www.pluralsight.com/labs/aws/working-with-linux-accounts-and-password-policies
- https://docs.sisense.com/main/SisenseLinux/account-lockout-thresholds.htm
- https://serverfault.com/questions/485754/how-to-find-all-ways-in-which-a-unix-user-account-is-locked
- https://oneuptime.com/blog/post/2026-03-02-how-to-set-up-account-lockout-policies-on-ubuntu/view
- https://superuser.com/questions/1597162/how-to-unlock-a-linux-user-after-too-many-failed-login-attempts
- https://unix.stackexchange.com/questions/78182/how-to-lock-users-after-5-unsuccessful-login-tries
- https://askubuntu.com/questions/59459/how-do-i-enable-account-lockout-using-pam-tally
- https://www.tecmint.com/lock-failed-ssh-login-attempts-linux/
- https://linuxconfig.org/lock-account-after-failed-logins-on-debian-ubuntu
---

# linux-account-lockout-threshold: Linux Account Lockout Threshold Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N72EKC9XQpTdZAiz0yvyWev7yV0RLFy-FEQzSnrvtburL7kEVePNl8ynAGBxE0LBumqDp2eLYhmjaNLRKqXJ0pVBj9jYLcbFQTKt7s6K) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Linux
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The system did not enforce an account lockout threshold, leaving it exposed to brute-force attacks through unrestricted login attempts.

## PoC

```yaml
id: linux-account-lockout-threshold

info:
  name: Linux Account Lockout Threshold Check
  author: songyaeji
  severity: high
  description: |
    The system did not enforce an account lockout threshold, leaving it exposed to brute-force attacks through unrestricted login attempts.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/
  metadata:
    verified: true
  tags: local,linux,kisa,audit,compliance

self-contained: true

code:
  - engine:
      - bash
    source: |
      grep -E 'pam_tally2.so|pam_faillock.so' \
        /etc/pam.d/system-auth /etc/pam.d/password-auth /etc/pam.d/common-auth \
        2>/dev/null || echo "no-lockout-config"

    matchers:
      - type: word
        name: no-config
        part: response
        words:
          - "no-lockout-config"
# digest: 4b0a00483046022100ddbb8ad3614b22b608c14fd9c974fd7024e21bda73426b584045cf5f7270303d022100cd10a4cc0e4cf5302c7760c004a52a3ef979541703ca6130a740ec39dcb99c43:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-account-lockout-threshold-linux-account-lockout-threshold-check.yaml`](../../pocs/2025/2025_linux-account-lockout-threshold-linux-account-lockout-threshold-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-account-lockout-threshold.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/6/html/identity_management_guide/setting_account-lockout_policies
- https://wafatech.sa/blog/linux/linux-security/configuring-account-lockout-thresholds-on-linux-servers-for-enhanced-security/
- https://medium.com/@saklaniaman2001/strengthening-security-implementing-account-lockout-after-failed-password-attempts-in-linux-e44fa5becfbb
- https://www.linuxquestions.org/questions/linux-security-4/account-lockout-policy-in-linux-295293/
- https://www.pluralsight.com/labs/aws/working-with-linux-accounts-and-password-policies
- https://docs.sisense.com/main/SisenseLinux/account-lockout-thresholds.htm
- https://serverfault.com/questions/485754/how-to-find-all-ways-in-which-a-unix-user-account-is-locked
- https://oneuptime.com/blog/post/2026-03-02-how-to-set-up-account-lockout-policies-on-ubuntu/view
- https://superuser.com/questions/1597162/how-to-unlock-a-linux-user-after-too-many-failed-login-attempts
- https://unix.stackexchange.com/questions/78182/how-to-lock-users-after-5-unsuccessful-login-tries
- https://askubuntu.com/questions/59459/how-do-i-enable-account-lockout-using-pam-tally
- https://www.tecmint.com/lock-failed-ssh-login-attempts-linux/
- https://linuxconfig.org/lock-account-after-failed-logins-on-debian-ubuntu
