---
title: 'privesc-agetty: agetty - Privilege Escalation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: agetty
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-agetty.yaml
biupoc_url: https://poc.biu.life/ti/FN-AGDO45lQMtGaWREieLi3BE0b_O3FRe3G9gtEVyRIePXQwqLLzpW2eAowDlUiNGxbK0FXG9-N76VnsfObS
references:
- https://gtfobins.github.io/gtfobins/agetty/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.2
- https://www.pixelstech.net/article/1763427860-kypo-crp-penetration-test-ctf-challenge-write-up-02%3A-the-secret-laboratory-cve-2014-6271
- https://github.com/bobAKAbill
---

# privesc-agetty: agetty - Privilege Escalation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FN-AGDO45lQMtGaWREieLi3BE0b_O3FRe3G9gtEVyRIePXQwqLLzpW2eAowDlUiNGxbK0FXG9-N76VnsfObS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：agetty
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The agetty command in Linux is used to invoke the /bin/login command for a given user. If the SUID bit is set, it can be used to gain a high-privilege s>

## PoC

```yaml
id: privesc-agetty

info:
  name: agetty - Privilege Escalation
  author: bobakabill
  severity: high
  description: |
    The agetty command in Linux is used to invoke the /bin/login command for a given user. If the SUID bit is set, it can be used to gain a high-privilege s>
  reference:
    - https://gtfobins.github.io/gtfobins/agetty/
  metadata:
    verified: true
    max-request: 2
  tags: code,linux,find,privesc,local

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
     find /bin /sbin /usr/bin /usr/sbin /usr/local/sbin -type f -name agetty 2>/dev/null -perm /4000
     find /bin /sbin /usr/bin /usr/sbin /usr/local/sbin -type f -name agetty 2>/dev/null -perm /6000

    matchers:
      - type: word
        words:
          - "agetty"
# digest: 4b0a00483046022100996929fcb6fe3e9d31e7a3166a54a1f08b2c301c1297b1be8b64c03439e0163e022100db37a14dc4a3b8d526219634231a408a6692216f32d2b4a2eba5a4a6f416de52:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_privesc-agetty-agetty-privilege-escalation.yaml`](../../pocs/2025/2025_privesc-agetty-agetty-privilege-escalation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/privilege-escalation/linux/binary/privesc-agetty.yaml
- https://gtfobins.github.io/gtfobins/agetty/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.2
- https://www.pixelstech.net/article/1763427860-kypo-crp-penetration-test-ctf-challenge-write-up-02%3A-the-secret-laboratory-cve-2014-6271
- https://github.com/bobAKAbill
