---
title: 'privesc-ash: Ash - Privilege Escalation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Ash
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-ash.yaml
biupoc_url: https://poc.biu.life/ti/v9GNB_URXBJkQug9lQb7fmmBf4GCsHrH7Tj6VA6q7VNtOgu6oBAFLrVDK5sBKNfSjqbkXR_Lh2RSbTX5LRM
references:
- https://gtfobins.org/gtfobins/ash/
- https://faisalfs10x.github.io/htb/htbTabby
- https://jacobriggs.io/blog/posts/ctf-htb-tabby-write-up-walkthrough-16
- https://zweilosec.gitbook.io/htb-writeups/linux-machines/easy/tabby-write-up
- https://trophyroom.thomaslaurenson.com/hackthebox/tabby/
- https://ivanitlearning.wordpress.com/2021/02/18/hackthebox-tabby/
- https://github.com/frizb/Linux-Privilege-Escalation
- https://www.hackingarticles.in/lxd-privilege-escalation/
---

# privesc-ash: Ash - Privilege Escalation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v9GNB_URXBJkQug9lQb7fmmBf4GCsHrH7Tj6VA6q7VNtOgu6oBAFLrVDK5sBKNfSjqbkXR_Lh2RSbTX5LRM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Ash
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ash allows the value of a variable to be set at the same time it is marked read only by writing readonly name=value With no arguments

## PoC

```yaml
id: privesc-ash

info:
  name: Ash - Privilege Escalation
  author: daffainfo
  severity: high
  description: |
    Ash allows the value of a variable to be set at the same time it is marked read only by writing readonly name=value With no arguments
  reference:
    - https://gtfobins.github.io/gtfobins/ash/
  metadata:
    verified: true
    max-request: 3
  tags: code,linux,ash,privesc,local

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
      ash -c 'whoami'

  - engine:
      - sh
      - bash
    source: |
      sudo ash -c 'whoami'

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
# digest: 4a0a004730450220358eca7b7d2e45755051a418f2d7a06d494a4fc086246f771cf673fc3b9be7ad022100e2a50d8b723046d133f1d59a942e39d4eecb448b94b2a1d383b9abf4974fff28:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_privesc-ash-ash-privilege-escalation.yaml`](../../pocs/2025/2025_privesc-ash-ash-privilege-escalation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-ash.yaml
- https://gtfobins.org/gtfobins/ash/
- https://faisalfs10x.github.io/htb/htbTabby
- https://jacobriggs.io/blog/posts/ctf-htb-tabby-write-up-walkthrough-16
- https://zweilosec.gitbook.io/htb-writeups/linux-machines/easy/tabby-write-up
- https://trophyroom.thomaslaurenson.com/hackthebox/tabby/
- https://ivanitlearning.wordpress.com/2021/02/18/hackthebox-tabby/
- https://github.com/frizb/Linux-Privilege-Escalation
- https://www.hackingarticles.in/lxd-privilege-escalation/
