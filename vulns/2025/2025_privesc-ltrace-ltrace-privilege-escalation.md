---
title: 'privesc-ltrace: ltrace - Privilege Escalation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ltrace
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-ltrace.yaml
biupoc_url: https://poc.biu.life/ti/t4pWT5N41W6yMF7HRT6J6NzRXLPD_qwdYZXw3yFhNUX5MEp1s9loEDukgmWfpIIih-bpKzs-DiXm9sa_X2Jx
references:
- https://ihsansencan.github.io/privilege-escalation/linux/binaries/ltrace.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-ltrace.yaml
- https://man7.org/linux/man-pages/man1/ltrace.1.html
- https://ltrace.org/
- https://github.com/swisskyrepo/InternalAllTheThings/blob/main/docs/redteam/escalation/linux-privilege-escalation.md
---

# privesc-ltrace: ltrace - Privilege Escalation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t4pWT5N41W6yMF7HRT6J6NzRXLPD_qwdYZXw3yFhNUX5MEp1s9loEDukgmWfpIIih-bpKzs-DiXm9sa_X2Jx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ltrace
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ltrace is a debugging utility in Linux that is used to intercept and record dynamic library calls made by a process. It can be used to trace the library calls made by a program, which is helpful for debugging and understanding its behavior.

## PoC

```yaml
id: privesc-ltrace

info:
  name: ltrace - Privilege Escalation
  author: daffainfo
  severity: high
  description: |
    ltrace is a debugging utility in Linux that is used to intercept and record dynamic library calls made by a process. It can be used to trace the library calls made by a program, which is helpful for debugging and understanding its behavior.
  reference:
    - https://gtfobins.github.io/gtfobins/ltrace/
  metadata:
    verified: true
    max-request: 3
  tags: code,linux,ltrace,privesc,local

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
      ltrace -b -L whoami

  - engine:
      - sh
      - bash
    source: |
      sudo ltrace -b -L whoami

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
# digest: 4a0a00473045022077922ad21616e3942ba716a7c2bd2c9f3c6f483be29af7f0b76110b3955dd7e7022100b599bf979ea509d5ac2ad3fe5f7c42da158fbd094da97ff1a9c532ad116aefd6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_privesc-ltrace-ltrace-privilege-escalation.yaml`](../../pocs/2025/2025_privesc-ltrace-ltrace-privilege-escalation.yaml)


## 参考链接

- https://ihsansencan.github.io/privilege-escalation/linux/binaries/ltrace.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-ltrace.yaml
- https://man7.org/linux/man-pages/man1/ltrace.1.html
- https://ltrace.org/
- https://github.com/swisskyrepo/InternalAllTheThings/blob/main/docs/redteam/escalation/linux-privilege-escalation.md
