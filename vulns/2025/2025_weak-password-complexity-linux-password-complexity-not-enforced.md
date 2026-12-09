---
title: 'weak-password-complexity: Linux Password Complexity Not Enforced'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Linux
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/weak-password-complexity.yaml
biupoc_url: https://poc.biu.life/ti/IuPcG3ENe-QbAqDQBFTw1fAbZpxy4XVCQUzQ4akq6A9F3QcD20NAY4aYlacBU1usOnuncJcWZvYRuyGWkfL4Hy46fVQ_yBAq9LG1
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/aa03ba6e0d379c9aa9ba5030f8ede1b57b0adc58
- https://github.com/projectdiscovery/nuclei-templates
- https://askubuntu.com/questions/113682/how-to-change-disable-password-complexity-test-when-changing-password
- https://oneuptime.com/blog/post/2026-03-02-how-to-configure-password-complexity-rules-with-pam-on-ubuntu/view
- https://access.redhat.com/solutions/5027331
- https://serverfault.com/questions/496125/how-to-enforce-password-complexity-in-redhat
- https://www.networkworld.com/article/930846/how-to-enforce-password-complexity-on-linux.html
- https://www.baeldung.com/linux/password-complexity
- https://linux-audit.com/authentication/configure-the-minimum-password-length-on-linux-systems/
---

# weak-password-complexity: Linux Password Complexity Not Enforced

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IuPcG3ENe-QbAqDQBFTw1fAbZpxy4XVCQUzQ4akq6A9F3QcD20NAY4aYlacBU1usOnuncJcWZvYRuyGWkfL4Hy46fVQ_yBAq9LG1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Linux
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The system did not enforce password complexity policies. This allowed weak passwords to be used, increasing the risk of unauthorized access through brute-force or dictionary attacks.

## PoC

```yaml
id: weak-password-complexity

info:
  name: Linux Password Complexity Not Enforced
  author: songyaeji
  severity: high
  description: |
    The system did not enforce password complexity policies. This allowed weak passwords to be used, increasing the risk of unauthorized access through brute-force or dictionary attacks.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/
  metadata:
    verified: true
  tags: linux,local,audit,kisa,compliance,local

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      cat /etc/security/pwquality.conf 2>/dev/null || true

  - engine:
      - sh
      - bash
    source: |
      grep pam_pwquality.so /etc/pam.d/system-auth /etc/pam.d/common-password 2>/dev/null || true

    matchers:
      - type: regex
        part: code_1_response
        name: password-quality
        regex:
          - 'minlen\s*=\s*[0-7]'           # Password length < 8 characters
          - 'dcredit\s*=\s*0'              # No digit requirement
          - 'ucredit\s*=\s*0'              # No uppercase requirement
          - 'lcredit\s*=\s*0'              # No lowercase requirement
          - 'ocredit\s*=\s*0'              # No special character requirement
        condition: or

      - type: word
        part: code_2_response
        name: pam
        words:
          - "pam_pwquality.so"

      - type: word
        part: code_2_response
        words:
          - "enforce_for_root"
        negative: true
# digest: 4a0a00473045022100c590d02bcda1018fc91528e71c3697ea8aa7d605e1b2980e9c67a4f1e0ed51fb0220494670f4487078a52c1fae89b39bdca73a6055d5bae5f7049afce07cda8c6ff8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_weak-password-complexity-linux-password-complexity-not-enforced.yaml`](../../pocs/2025/2025_weak-password-complexity-linux-password-complexity-not-enforced.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/weak-password-complexity.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/aa03ba6e0d379c9aa9ba5030f8ede1b57b0adc58
- https://github.com/projectdiscovery/nuclei-templates
- https://askubuntu.com/questions/113682/how-to-change-disable-password-complexity-test-when-changing-password
- https://oneuptime.com/blog/post/2026-03-02-how-to-configure-password-complexity-rules-with-pam-on-ubuntu/view
- https://access.redhat.com/solutions/5027331
- https://serverfault.com/questions/496125/how-to-enforce-password-complexity-in-redhat
- https://www.networkworld.com/article/930846/how-to-enforce-password-complexity-on-linux.html
- https://www.baeldung.com/linux/password-complexity
- https://linux-audit.com/authentication/configure-the-minimum-password-length-on-linux-systems/
