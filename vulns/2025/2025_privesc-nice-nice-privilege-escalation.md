---
title: 'privesc-nice: Nice - Privilege Escalation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Nice
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-nice.yaml
biupoc_url: https://poc.biu.life/ti/TojMaiSFO697YX40lUkmTv_L5292SXWnC75228gzaf1SdtTYATT-56peVqjt02WOgA5WC7scMJv7SX-OwWY
references:
- https://gtfobins.org/gtfobins/nice/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-nice.yaml
- https://senseixenus.github.io/
- https://davidtancredi.gitbook.io/pentesting-notes/r3dcl1ff/privesc/sudo-+-gtfobins/usr-bin-nice
---

# privesc-nice: Nice - Privilege Escalation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TojMaiSFO697YX40lUkmTv_L5292SXWnC75228gzaf1SdtTYATT-56peVqjt02WOgA5WC7scMJv7SX-OwWY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Nice
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

In Unix-like operating systems, the nice command is used to execute a program with a modified scheduling priority. It allows users to start a process with a specified priority level, which can influence the allocation of CPU resources. This can be useful for managing system resources and controlling the impact of a process on system performance.

## PoC

```yaml
id: privesc-nice

info:
  name: Nice - Privilege Escalation
  author: daffainfo
  severity: high
  description: |
    In Unix-like operating systems, the nice command is used to execute a program with a modified scheduling priority. It allows users to start a process with a specified priority level, which can influence the allocation of CPU resources. This can be useful for managing system resources and controlling the impact of a process on system performance.
  reference:
    - https://gtfobins.github.io/gtfobins/nice/
  metadata:
    verified: true
    max-request: 3
  tags: code,linux,nice,privesc,local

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
      nice whoami

  - engine:
      - sh
      - bash
    source: |
      sudo nice whoami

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
# digest: 4b0a00483046022100d0b325de2c76d16b5c3097eca32a28f5b5056267a3e48c8e0689d07dcd4c5ee9022100ac3fd1a6f22bc6dc1eefcca2cb9791eec87c4222451f9f434c4ba5e144db4a77:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_privesc-nice-nice-privilege-escalation.yaml`](../../pocs/2025/2025_privesc-nice-nice-privilege-escalation.yaml)


## 参考链接

- https://gtfobins.org/gtfobins/nice/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-nice.yaml
- https://senseixenus.github.io/
- https://davidtancredi.gitbook.io/pentesting-notes/r3dcl1ff/privesc/sudo-+-gtfobins/usr-bin-nice
