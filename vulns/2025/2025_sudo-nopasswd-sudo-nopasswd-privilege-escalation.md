---
title: 'sudo-nopasswd: Sudo NOPASSWD - Privilege Escalation'
cve: ''
severity: 高危
type: ''
vendor: sudo_project
product: sudo
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/sudo-nopasswd.yaml
biupoc_url: https://poc.biu.life/ti/_OQ_JolyhPxhL9wZEabJm9cNachvGJAT0cQ-lxwy4PAnMv2DGyCPEMZSL_bV_rhfGX3LZSdBWYIkhowTo8IcG8CkqN8Wq_A-aQ
references:
- https://medium.com/schkn/linux-privilege-escalation-using-text-editors-and-files-part-1-a8373396708d
- https://github.com/gurkylee/Linux-Privilege-Escalation-Basics
- https://askubuntu.com/questions/334318/sudoers-file-enable-nopasswd-for-user-all-commands
- https://x3m1sec.gitbook.io/notes/my-certifications/cpts/notes/linux-privilege-escalation/3.permissions-based-privilege-escalation/8.sudo-rights-abuse
- https://medium.com/@rebaleos0/privilege-escalation-all-all-nopasswd-usr-bin-php-241a2c43e58d
- https://systemweakness.com/privilege-escalation-with-fail2ban-nopasswd-d3a6ee69db49
- https://github.coventry.ac.uk/pages/CUEH/245CT/4_Privesc/Sudo/
- https://swisskyrepo.github.io/InternalAllTheThings/redteam/escalation/linux-privilege-escalation/
- https://andreafortuna.org/2018/05/16/exploiting-sudo-for-linux-privilege-escalation/
- https://www.bordergate.co.uk/linux-privilege-escalation/
- https://www.elastic.co/guide/en/security/8.19/potential-privilege-escalation-via-sudoers-file-modification.html
- https://attack.mitre.org/techniques/T1548/003/
---

# sudo-nopasswd: Sudo NOPASSWD - Privilege Escalation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_OQ_JolyhPxhL9wZEabJm9cNachvGJAT0cQ-lxwy4PAnMv2DGyCPEMZSL_bV_rhfGX3LZSdBWYIkhowTo8IcG8CkqN8Wq_A-aQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：sudo
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Sudo configuration might allow a user to execute some command with another user's privileges without knowing the password.

## PoC

```yaml
id: sudo-nopasswd

info:
  name: Sudo NOPASSWD - Privilege Escalation
  author: daffainfo
  severity: high
  description: Sudo configuration might allow a user to execute some command with another user's privileges without knowing the password.
  reference:
    - https://book.hacktricks.wiki/en/linux-hardening/privilege-escalation/index.html#nopasswd
  metadata:
    verified: true
  tags: code,linux,sudo,privesc,local

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
        sudo -l

    matchers:
      - type: word
        part: code_1_response
        words:
          - "(root) NOPASSWD:"
# digest: 4b0a00483046022100fc332830334e18132f3b3ba33a57c0d646f7b4ec9fb6a83849c70aa877efffe2022100c780fc0fccad8542da4cca4eaa21c354115cb95d6c3fa910fb5ce6c55821d829:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sudo-nopasswd-sudo-nopasswd-privilege-escalation.yaml`](../../pocs/2025/2025_sudo-nopasswd-sudo-nopasswd-privilege-escalation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/sudo-nopasswd.yaml
- https://medium.com/schkn/linux-privilege-escalation-using-text-editors-and-files-part-1-a8373396708d
- https://github.com/gurkylee/Linux-Privilege-Escalation-Basics
- https://askubuntu.com/questions/334318/sudoers-file-enable-nopasswd-for-user-all-commands
- https://x3m1sec.gitbook.io/notes/my-certifications/cpts/notes/linux-privilege-escalation/3.permissions-based-privilege-escalation/8.sudo-rights-abuse
- https://medium.com/@rebaleos0/privilege-escalation-all-all-nopasswd-usr-bin-php-241a2c43e58d
- https://systemweakness.com/privilege-escalation-with-fail2ban-nopasswd-d3a6ee69db49
- https://github.coventry.ac.uk/pages/CUEH/245CT/4_Privesc/Sudo/
- https://swisskyrepo.github.io/InternalAllTheThings/redteam/escalation/linux-privilege-escalation/
- https://andreafortuna.org/2018/05/16/exploiting-sudo-for-linux-privilege-escalation/
- https://www.bordergate.co.uk/linux-privilege-escalation/
- https://www.elastic.co/guide/en/security/8.19/potential-privilege-escalation-via-sudoers-file-modification.html
- https://attack.mitre.org/techniques/T1548/003/
