---
title: 'privesc-posh: posh - Privilege Escalation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: posh
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-posh.yaml
biupoc_url: https://poc.biu.life/ti/L6lZDaE4OccE6ll081Mv9UFVB7400rGibWE6e3a4P-Ania0k33LQlzUipOLLqQPPp05XUj0iOUIfoB0wKg
references:
- https://mygit.osfipin.com/release/139076779
- https://www.piwheels.org/logs/0000/1146/3624.txt
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-posh.yaml
---

# privesc-posh: posh - Privilege Escalation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/L6lZDaE4OccE6ll081Mv9UFVB7400rGibWE6e3a4P-Ania0k33LQlzUipOLLqQPPp05XUj0iOUIfoB0wKg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：posh
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

"posh" typically refers to the "Policy-compliant Ordinary SHell," which is a restricted shell designed to provide a limited set of commands and features for users with restricted access. It is often used in environments where users require limited functionality and access to system resources.

## PoC

```yaml
id: privesc-posh

info:
  name: posh - Privilege Escalation
  author: daffainfo
  severity: high
  description: |
    "posh" typically refers to the "Policy-compliant Ordinary SHell," which is a restricted shell designed to provide a limited set of commands and features for users with restricted access. It is often used in environments where users require limited functionality and access to system resources.
  reference:
    - https://gtfobins.github.io/gtfobins/posh/
  metadata:
    verified: true
    max-request: 3
  tags: code,linux,posh,privesc,local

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
      posh -c 'whoami'

  - engine:
      - sh
      - bash
    source: |
      sudo posh -c 'whoami'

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
# digest: 4a0a00473045022053dcbba4e8bc519b14494fa52bb34baa730307a45385ecee29a10a964332a8600221009fe4b7f7f371976cf914c7a294ec410e21a51d0191fd8ff5e225061020e8165a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_privesc-posh-posh-privilege-escalation.yaml`](../../pocs/2025/2025_privesc-posh-posh-privilege-escalation.yaml)


## 参考链接

- https://mygit.osfipin.com/release/139076779
- https://www.piwheels.org/logs/0000/1146/3624.txt
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-posh.yaml
