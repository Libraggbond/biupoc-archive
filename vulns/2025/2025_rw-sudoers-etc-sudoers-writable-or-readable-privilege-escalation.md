---
title: 'rw-sudoers: /etc/sudoers writable or readable - Privilege Escalation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: rw sudoers
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/rw-sudoers.yaml
biupoc_url: https://poc.biu.life/ti/vXmmJcmWlZWuh3anlbkX2ml4U_qaErZ8U68yCqFvrQYRxJBuo6LprDAuOgSUvgeL5OZF5-G2sgtVa4s26q6v8ZnVd2weSG1YwB_MznTYvkgP3Vg
references:
- https://github.com/projectdiscovery/nuclei-templates/issues/13703
- https://mygit.osfipin.com/release/139076779
- https://medium.com/schkn/linux-privilege-escalation-using-text-editors-and-files-part-1-a8373396708d
- https://www.hackingarticles.in/linux-privilege-escalation-using-exploiting-sudo-rights/
- https://juggernaut-sec.com/sudo-part-1-lpe/
- https://x3m1sec.gitbook.io/notes/my-certifications/cpts/notes/linux-privilege-escalation/3.permissions-based-privilege-escalation/8.sudo-rights-abuse
- https://askubuntu.com/questions/1480369/etc-sudoers-is-world-writable-in-linux-ssh
- https://unix.stackexchange.com/questions/673584/sudo-etc-sudoers-is-world-writable
- https://serverfault.com/questions/1144762/is-etc-sudoers-writable-or-not
- https://www.scribd.com/document/616098547/Abusing-Sudo
---

# rw-sudoers: /etc/sudoers writable or readable - Privilege Escalation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vXmmJcmWlZWuh3anlbkX2ml4U_qaErZ8U68yCqFvrQYRxJBuo6LprDAuOgSUvgeL5OZF5-G2sgtVa4s26q6v8ZnVd2weSG1YwB_MznTYvkgP3Vg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：rw sudoers
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: rw-sudoers

info:
  name: /etc/sudoers writable or readable - Privilege Escalation
  author: daffainfo
  severity: high
  reference:
    - https://book.hacktricks.wiki/en/linux-hardening/privilege-escalation/index.html?highlight=%2Fetc%2Fsudoers#etcsudoers-etcsudoersd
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
        [ -r "/etc/sudoers" ] || [ -w "/etc/sudoers" ] && echo "Either readable or writable" || echo "Not readable and not writable"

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
# digest: 4a0a0047304502204b486f9634aee66597295d7afdc3039538318a8c75cc91e4995945afc621e91f022100bd4700f836ab41d9fa788d3608ec37a8b4df3acd1984170a14b15438eaa1ef60:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rw-sudoers-etc-sudoers-writable-or-readable-privilege-escalation.yaml`](../../pocs/2025/2025_rw-sudoers-etc-sudoers-writable-or-readable-privilege-escalation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/rw-sudoers.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/13703
- https://mygit.osfipin.com/release/139076779
- https://medium.com/schkn/linux-privilege-escalation-using-text-editors-and-files-part-1-a8373396708d
- https://www.hackingarticles.in/linux-privilege-escalation-using-exploiting-sudo-rights/
- https://juggernaut-sec.com/sudo-part-1-lpe/
- https://x3m1sec.gitbook.io/notes/my-certifications/cpts/notes/linux-privilege-escalation/3.permissions-based-privilege-escalation/8.sudo-rights-abuse
- https://askubuntu.com/questions/1480369/etc-sudoers-is-world-writable-in-linux-ssh
- https://unix.stackexchange.com/questions/673584/sudo-etc-sudoers-is-world-writable
- https://serverfault.com/questions/1144762/is-etc-sudoers-writable-or-not
- https://www.scribd.com/document/616098547/Abusing-Sudo
