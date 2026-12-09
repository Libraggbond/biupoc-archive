---
title: 'rw-shadow: /etc/shadow writable or readabel - Privilege Escalation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: rw-shadow
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/rw-shadow.yaml
biupoc_url: https://poc.biu.life/ti/9QOxVooN8OpuizGfZIwUSR-zc4-MvVILHJVvZM30RoUZpsHSQHZFq_QCsrg0Oyu0Ql7lADT_1foOAeC3wz4WfLU7EkgZe69sRyHRoc6RNo6zzgPnRQ
references:
- https://seckio.medium.com/linux-privilege-escalation-weak-file-permission-etc-shadow-readable-and-writable-63709563fcdd
- https://cyberkhalid.github.io/posts/linprivshadoww/
- https://blog.geoda-security.com/2019/02/privilege-escalation-exploiting-write.html
- https://vk9-sec.com/privilege-escalation-weak-file-permissions-etc-shadow/
- https://juggernaut-sec.com/weak-file-permissions/
- https://labex.io/tutorials/escalate-privileges-using-etc-shadow-file-in-linux-416142
- https://www.youtube.com/watch?v=jdb1m_pUKNY
- https://infinitelogins.com/2021/02/24/linux-privilege-escalation-weak-file-permissions-writable-etc-passwd/
- https://snehbavarva.medium.com/privilege-escalation-techniques-series-linux-weak-file-permissions-da151f28dda7
- https://medium.com/@KrowHammer/linux-privilege-escalation-permissions-matter-696420dd5fd5
---

# rw-shadow: /etc/shadow writable or readabel - Privilege Escalation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9QOxVooN8OpuizGfZIwUSR-zc4-MvVILHJVvZM30RoUZpsHSQHZFq_QCsrg0Oyu0Ql7lADT_1foOAeC3wz4WfLU7EkgZe69sRyHRoc6RNo6zzgPnRQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：rw-shadow
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: rw-shadow

info:
  name: /etc/shadow writable or readabel - Privilege Escalation
  author: daffainfo
  severity: high
  reference:
    - https://book.hacktricks.wiki/en/linux-hardening/privilege-escalation/index.html#passwdshadow-files
    - https://man7.org/linux/man-pages/man5/shadow.5.html
  metadata:
    verified: true
    max-request: 2
  tags: code,linux,privesc,local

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
        [ -r "/etc/shadow" ] || [ -w "/etc/shadow" ] && echo "Either readable or writable" || echo "Not readable and not writable"

    matchers:
      - type: word
        part: code_1_response
        words:
          - "root"
        negative: true

      - type: word
        part: code_2_response
        words:
          - "Either readable or writable"

      - type: word
        part: code_2_response
        words:
          - "Not readable and not writable"
        negative: true
# digest: 490a0046304402207974e0cc03df2c2f1939ed4abd700a9662e8ff35d9b5cad24208b6df3171a25402206d0c24abe4e2825e256bea8295182d242d4c39417906c01b9e000ba724250801:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rw-shadow-etc-shadow-writable-or-readabel-privilege-escalation.yaml`](../../pocs/2025/2025_rw-shadow-etc-shadow-writable-or-readabel-privilege-escalation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/rw-shadow.yaml
- https://seckio.medium.com/linux-privilege-escalation-weak-file-permission-etc-shadow-readable-and-writable-63709563fcdd
- https://cyberkhalid.github.io/posts/linprivshadoww/
- https://blog.geoda-security.com/2019/02/privilege-escalation-exploiting-write.html
- https://vk9-sec.com/privilege-escalation-weak-file-permissions-etc-shadow/
- https://juggernaut-sec.com/weak-file-permissions/
- https://labex.io/tutorials/escalate-privileges-using-etc-shadow-file-in-linux-416142
- https://www.youtube.com/watch?v=jdb1m_pUKNY
- https://infinitelogins.com/2021/02/24/linux-privilege-escalation-weak-file-permissions-writable-etc-passwd/
- https://snehbavarva.medium.com/privilege-escalation-techniques-series-linux-weak-file-permissions-da151f28dda7
- https://medium.com/@KrowHammer/linux-privilege-escalation-permissions-matter-696420dd5fd5
