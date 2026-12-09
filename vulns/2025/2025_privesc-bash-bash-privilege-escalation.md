---
title: 'privesc-bash: Bash - Privilege Escalation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Bash
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-bash.yaml
biupoc_url: https://poc.biu.life/ti/uv-SR_IAM8p7csPuU_1JbUDdfybR5mGvuWE4L11PlurPi-g479a5DgUAm2ncWIAdfA2sua7RS41YB9smn6M
references:
- https://github.com/RoqueNight/Linux-Privilege-Escalation-Basics
- https://delinea.com/blog/linux-privilege-escalation
- https://security.stackexchange.com/questions/263323/abusing-shell-feature-for-privilege-escalation
- https://sinhaamrit.medium.com/linux-privesc-stop-looking-for-kernel-exploits-and-check-your-permissions-dcbdc0df236e
- https://reboare.gitbooks.io/booj-security/content/general-linux/privilege-escalation.html
- https://www.thezdi.com/blog/2023/4/5/bash-privileged-mode-vulnerabilities-in-parallels-desktop-and-cdpath-handling-in-macos
- https://www.strongdm.com/blog/linux-privilege-escalation
- https://notes.cavementech.com/pentesting-quick-reference/privilege-escalation/linux-priv-esc
- https://github.com/peass-ng/PEASS-ng
- https://kalilinuxtutorials.com/v9-7-5-local-privilege-escalation/
---

# privesc-bash: Bash - Privilege Escalation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uv-SR_IAM8p7csPuU_1JbUDdfybR5mGvuWE4L11PlurPi-g479a5DgUAm2ncWIAdfA2sua7RS41YB9smn6M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Bash
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Bash is a Unix shell and command language written by Brian Fox for the GNU Project as a free software replacement for the Bourne shell. The shell's name is an acronym for Bourne Again Shell, a pun on the name of the Bourne shell that it replaces and the notion of being born again.

## PoC

```yaml
id: privesc-bash

info:
  name: Bash - Privilege Escalation
  author: daffainfo
  severity: high
  description: |
    Bash is a Unix shell and command language written by Brian Fox for the GNU Project as a free software replacement for the Bourne shell. The shell's name is an acronym for Bourne Again Shell, a pun on the name of the Bourne shell that it replaces and the notion of being born again.
  reference:
    - https://gtfobins.github.io/gtfobins/bash/
  metadata:
    verified: true
    max-request: 3
  tags: code,linux,bash,privesc,local

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      whoami

  - engine:
      - sh
      - bash
    source: |
      bash -c 'whoami'

  - engine:
      - sh
      - bash
    source: |
      sudo bash -c 'whoami'

    matchers-condition: and
    matchers:
      - type: word
        part: code_1_response
        words:
          - "root"
        negative: true

      - type: dsl
        dsl:
          - 'contains(code_2_response, "root")'
          - 'contains(code_3_response, "root")'
        condition: or
# digest: 490a0046304402203a44708a03e25f2e08a676db45844be884224bf30910c57e1e236ad0bb93469202200eaf50837ac2d6dc23bc15b505fdfb7009286edabf66067d95e8865dfaa06a08:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_privesc-bash-bash-privilege-escalation.yaml`](../../pocs/2025/2025_privesc-bash-bash-privilege-escalation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-bash.yaml
- https://github.com/RoqueNight/Linux-Privilege-Escalation-Basics
- https://delinea.com/blog/linux-privilege-escalation
- https://security.stackexchange.com/questions/263323/abusing-shell-feature-for-privilege-escalation
- https://sinhaamrit.medium.com/linux-privesc-stop-looking-for-kernel-exploits-and-check-your-permissions-dcbdc0df236e
- https://reboare.gitbooks.io/booj-security/content/general-linux/privilege-escalation.html
- https://www.thezdi.com/blog/2023/4/5/bash-privileged-mode-vulnerabilities-in-parallels-desktop-and-cdpath-handling-in-macos
- https://www.strongdm.com/blog/linux-privilege-escalation
- https://notes.cavementech.com/pentesting-quick-reference/privilege-escalation/linux-priv-esc
- https://github.com/peass-ng/PEASS-ng
- https://kalilinuxtutorials.com/v9-7-5-local-privilege-escalation/
