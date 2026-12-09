---
title: 'writable-etc-passwd: /etc/passwd writable - Privilege Escalation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: writable-etc-passwd
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/writable-etc-passwd.yaml
biupoc_url: https://poc.biu.life/ti/OanZYfQl-0iMUuNNobo-DVd1w4oCW3nn6K4prhAIVRgrfgEfsXafii-VWC_cmu2TllkzSt0pE7pEOMmQ2xCtf5-2ZRKcKQ4Bhj53CoA
references:
- https://security.stackexchange.com/questions/151700/privilege-escalation-using-passwd-file
- https://seckio.medium.com/linux-privilege-escalation-weak-file-permission-etc-passwd-writable-dc1e0727f7f7
- https://steflan-security.com/linux-privilege-escalation-writable-passwd-file/
- https://www.hackingarticles.in/editing-etc-passwd-file-for-privilege-escalation/
- https://medium.com/@Fanicia/oscp-quick-hacktricks-linux-writeable-etc-passwd-cdcb9eaf2c15
- https://github.com/Ignitetechnologies/Privilege-Escalation/blob/master/Writable%20etc%20passwd%20file.md
- https://vk9-sec.com/privilege-escalation-weak-file-permissions-writable-etc-passwd/
- https://infinitelogins.com/2021/02/24/linux-privilege-escalation-weak-file-permissions-writable-etc-passwd/
- https://www.youtube.com/watch?v=SLFznSxwxXE
- https://www.youtube.com/watch?v=OlUArUDkHk0
---

# writable-etc-passwd: /etc/passwd writable - Privilege Escalation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OanZYfQl-0iMUuNNobo-DVd1w4oCW3nn6K4prhAIVRgrfgEfsXafii-VWC_cmu2TllkzSt0pE7pEOMmQ2xCtf5-2ZRKcKQ4Bhj53CoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：writable-etc-passwd
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: writable-etc-passwd

info:
  name: /etc/passwd writable - Privilege Escalation
  author: daffainfo
  severity: high
  reference:
    - https://book.hacktricks.wiki/en/linux-hardening/privilege-escalation/index.html#writable-etcpasswd
  metadata:
    verified: true
  tags: code,linux,privesc,local

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
        [ -w "/etc/passwd" ] && echo "Writable" || echo "Not writable"

    matchers:
      - type: word
        part: code_1_response
        words:
          - "Writable"

      - type: word
        part: code_1_response
        words:
          - "Not writable"
        negative: true
# digest: 490a0046304402200a2dcfb2eaea839565816d82dd85b66ba2456dbbe04b3f5571d026c605a94f9c02202f0547ac07c1d33f571cbde87705304d77846d67c120b2b983502fa275396a5f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_writable-etc-passwd-etc-passwd-writable-privilege-escalation.yaml`](../../pocs/2025/2025_writable-etc-passwd-etc-passwd-writable-privilege-escalation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/writable-etc-passwd.yaml
- https://security.stackexchange.com/questions/151700/privilege-escalation-using-passwd-file
- https://seckio.medium.com/linux-privilege-escalation-weak-file-permission-etc-passwd-writable-dc1e0727f7f7
- https://steflan-security.com/linux-privilege-escalation-writable-passwd-file/
- https://www.hackingarticles.in/editing-etc-passwd-file-for-privilege-escalation/
- https://medium.com/@Fanicia/oscp-quick-hacktricks-linux-writeable-etc-passwd-cdcb9eaf2c15
- https://github.com/Ignitetechnologies/Privilege-Escalation/blob/master/Writable%20etc%20passwd%20file.md
- https://vk9-sec.com/privilege-escalation-weak-file-permissions-writable-etc-passwd/
- https://infinitelogins.com/2021/02/24/linux-privilege-escalation-weak-file-permissions-writable-etc-passwd/
- https://www.youtube.com/watch?v=SLFznSxwxXE
- https://www.youtube.com/watch?v=OlUArUDkHk0
