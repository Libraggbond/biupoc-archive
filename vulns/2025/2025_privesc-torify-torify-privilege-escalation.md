---
title: 'privesc-torify: Torify - Privilege Escalation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Torify
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-torify.yaml
biupoc_url: https://poc.biu.life/ti/19O6khBHC_lhILQ2z5-U9bZMCls4Aj8HqUi31ZbcFM43UOD5reofTIv3vS256PJYao9lgYpKoLL7o_XMHtnioQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-torify.yaml
- https://gtfobins.org/gtfobins/torify/
- https://medium.com/@dax_dev/privilege-escalation-using-the-tor-control-protocol-b90ff8ef5d62
- https://mygit.osfipin.com/release/139076779
- https://www.piwheels.org/logs/0000/1146/3624.txt
---

# privesc-torify: Torify - Privilege Escalation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/19O6khBHC_lhILQ2z5-U9bZMCls4Aj8HqUi31ZbcFM43UOD5reofTIv3vS256PJYao9lgYpKoLL7o_XMHtnioQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Torify
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

torify is a command-line utility that is used to transparently route network traffic through the Tor network. It is commonly used to anonymize the network connections of other command-line programs, allowing them to communicate over the Tor network for enhanced privacy and security.

## PoC

```yaml
id: privesc-torify

info:
  name: Torify - Privilege Escalation
  author: daffainfo
  severity: high
  description: |
    torify is a command-line utility that is used to transparently route network traffic through the Tor network. It is commonly used to anonymize the network connections of other command-line programs, allowing them to communicate over the Tor network for enhanced privacy and security.
  reference:
    - https://gtfobins.github.io/gtfobins/torify/
  metadata:
    verified: true
    max-request: 3
  tags: code,linux,torify,privesc,local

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
      torify whoami

  - engine:
      - sh
      - bash
    source: |
      sudo torify whoami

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
# digest: 4a0a00473045022058d52998ed3d4349910adb977ee99f5313aa81d095c6bcb6239cdc6a9398396d022100ed8e456183be3aba802002e63490e0fd13552c63afd744573f4d52d152f9416c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_privesc-torify-torify-privilege-escalation.yaml`](../../pocs/2025/2025_privesc-torify-torify-privilege-escalation.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-torify.yaml
- https://gtfobins.org/gtfobins/torify/
- https://medium.com/@dax_dev/privilege-escalation-using-the-tor-control-protocol-b90ff8ef5d62
- https://mygit.osfipin.com/release/139076779
- https://www.piwheels.org/logs/0000/1146/3624.txt
