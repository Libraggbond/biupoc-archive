---
title: 'file-disable-empty-password: Disable SSH Empty Password'
cve: ''
severity: ''
type: ''
vendor: ''
product: file-disable-empty-password
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-disable-empty-password.yaml
biupoc_url: https://poc.biu.life/ti/71FYbKhpF6b3b3Zln0M15J7VQquxtVFLPfH_QRK39gBcWKBAUtj2XngBrQ0geJBEPMr7TkCR4TPlZBf618GHQaf9
references:
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://docs.datadoghq.com/security/default_rules/def-000-uig/
- https://docs.oracle.com/cd/F76575_01/docs.85/Security%20Guide/disabling-ssh-access-empty-passwords.html
- https://projects.c3l.lu/freifunk/Ansible-Configuration/files/5c17d88f3e113cf2d276810229be3ee216cf1bfa/initial_server_setup/initial_setup.yml
- https://nuclei-templates.com/vulnerability/dast/
- https://superuser.com/questions/383695/login-with-ssh-user-that-has-no-password-set
- https://superuser.com/questions/1489017/login-to-ssh-with-no-password-and-no-ssh-key
- https://bbs.archlinux.org/viewtopic.php?id=272482
---

# file-disable-empty-password: Disable SSH Empty Password

> 数据来源：[BiuPoC](https://poc.biu.life/ti/71FYbKhpF6b3b3Zln0M15J7VQquxtVFLPfH_QRK39gBcWKBAUtj2XngBrQ0geJBEPMr7TkCR4TPlZBf618GHQaf9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：file-disable-empty-password
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Allowing empty passwords in SSH poses a severe security risk, enabling unauthorized access, brute-force attacks, and potential system compromise. It should always be disabled to prevent unauthorized logins.

## PoC

```yaml
id: file-disable-empty-password

info:
  name: Disable SSH Empty Password
  author: pussycat0x
  severity: unknown
  description: |
    Allowing empty passwords in SSH poses a severe security risk, enabling unauthorized access, brute-force attacks, and potential system compromise. It should always be disabled to prevent unauthorized logins.
  remediation: |
    Set PermitEmptyPasswords no in /etc/ssh/sshd_config to disable empty password logins and restart the SSH service.
  reference:
    - https://vishalraj82.medium.com/hardening-openssh-security-37f5d634015f
    - https://docs.datadoghq.com/security/default_rules/xccdf-org-ssgproject-content-rule-sshd-disable-empty-passwords/
  metadata:
    verified: true
  tags: audit,config,file,ssh

file:
  - extensions:
      - all

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "# This is the sshd server system-wide configuration file"

      - type: word
        words:
          - "PermitEmptyPasswords no"
        negative: true
# digest: 4b0a00483046022100b68a6b67b0ed2869a552a177efc9f6f92048f5c724d25661e8d2166017121cbb022100fa9829590f091a29d2d8e8f8146958370f5fd2ed4dad9e57e6cf48f8dc6dc69b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-disable-empty-password-disable-ssh-empty-password.yaml`](../../pocs/2025/2025_file-disable-empty-password-disable-ssh-empty-password.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-disable-empty-password.yaml
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://docs.datadoghq.com/security/default_rules/def-000-uig/
- https://docs.oracle.com/cd/F76575_01/docs.85/Security%20Guide/disabling-ssh-access-empty-passwords.html
- https://projects.c3l.lu/freifunk/Ansible-Configuration/files/5c17d88f3e113cf2d276810229be3ee216cf1bfa/initial_server_setup/initial_setup.yml
- https://nuclei-templates.com/vulnerability/dast/
- https://superuser.com/questions/383695/login-with-ssh-user-that-has-no-password-set
- https://superuser.com/questions/1489017/login-to-ssh-with-no-password-and-no-ssh-key
- https://bbs.archlinux.org/viewtopic.php?id=272482
