---
title: 'file-limit-max-auth-attempts: Limit Maximum SSH Authentication Attempts'
cve: ''
severity: ''
type: ''
vendor: ''
product: file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-limit-max-auth-attempts.yaml
biupoc_url: https://poc.biu.life/ti/lQyH6XzKZ1NH7el5U-KbNt0NTHrCqxCLKg2R9pDY6GJiBmqF3BQJk-a-yGaf8z6gjyvPGKymLA085a7Aaj5goHGf765YNeR0cHJu_TMo4C5sejUtEETh
references:
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://nuclei-templates.com/vulnerability/dast/
- https://serverfault.com/questions/275669/ssh-sshd-how-do-i-set-max-login-attempts
- https://unix.stackexchange.com/questions/418582/in-sshd-config-maxauthtries-limits-the-number-of-auth-failures-per-connection
- https://www.manageengine.com/vulnerability-management/misconfiguration/linux-secure-shell/limit-the-number-of-ssh-login-attempts.html
- https://docs.datadoghq.com/security/default_rules/def-000-3tb/
- https://support.osnexus.com/hc/en-us/articles/214392043-How-to-set-the-maximum-SSH-authentication-attempts
---

# file-limit-max-auth-attempts: Limit Maximum SSH Authentication Attempts

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lQyH6XzKZ1NH7el5U-KbNt0NTHrCqxCLKg2R9pDY6GJiBmqF3BQJk-a-yGaf8z6gjyvPGKymLA085a7Aaj5goHGf765YNeR0cHJu_TMo4C5sejUtEETh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Limiting maximum SSH authentication attempts reduces the risk of brute-force attacks by restricting failed login attempts, enhancing security against unauthorized access

## PoC

```yaml
id: file-limit-max-auth-attempts

info:
  name: Limit Maximum SSH Authentication Attempts
  author: pussycat0x
  severity: unknown
  description: |
    Limiting maximum SSH authentication attempts reduces the risk of brute-force attacks by restricting failed login attempts, enhancing security against unauthorized access
  remediation: |
    Set MaxAuthTries 3 in /etc/ssh/sshd_config to limit SSH authentication attempts and restart the SSH service.
  reference:
    - https://vishalraj82.medium.com/hardening-openssh-security-37f5d634015f
    - https://www.tenable.com/audits/items/CIS_Amazon_Linux_2_v3.0.0_L1.audit:82ddb0bcc7ddfddaae3ec0b408ffb225
  metadata:
    verified: true
  tags: audit,config,file,ssh

file:
  - extensions:
      - all

    matchers:
      - type: word
        words:
          - "#MaxAuthTries"
# digest: 4a0a0047304502206f0493702f8043cb02ad1472a60f137ef35f1bfc7bd62a34e35cdda982b7584c02210083005bde958818ce51bcf1bdbaa526cab0bef5ca48821a501d3851e9156db1b4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-limit-max-auth-attempts-limit-maximum-ssh-authentication-attempts.yaml`](../../pocs/2025/2025_file-limit-max-auth-attempts-limit-maximum-ssh-authentication-attempts.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/ssh/file-limit-max-auth-attempts.yaml
- https://github.com/projectdiscovery/nuclei-templates/pull/15366/files
- https://nuclei-templates.com/vulnerability/dast/
- https://serverfault.com/questions/275669/ssh-sshd-how-do-i-set-max-login-attempts
- https://unix.stackexchange.com/questions/418582/in-sshd-config-maxauthtries-limits-the-number-of-auth-failures-per-connection
- https://www.manageengine.com/vulnerability-management/misconfiguration/linux-secure-shell/limit-the-number-of-ssh-login-attempts.html
- https://docs.datadoghq.com/security/default_rules/def-000-3tb/
- https://support.osnexus.com/hc/en-us/articles/214392043-How-to-set-the-maximum-SSH-authentication-attempts
