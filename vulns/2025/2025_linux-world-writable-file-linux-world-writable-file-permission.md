---
title: 'linux-world-writable-file: Linux World-Writable File Permission'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Linux
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-world-writable-file.yaml
biupoc_url: https://poc.biu.life/ti/WBLwhG9JVNTtc0Dej_aeTJ-lc1JB_5AGo7ZTZDxQ__nD1HMWK9Q2BuKtKabQuH-0Wso7YCOu8jlJRukV7RKMUJXjkNgcZnnUKI5v
references:
- https://unix.stackexchange.com/questions/723205/what-is-world-writable-file
- https://askubuntu.com/questions/679344/how-can-i-find-world-writable-files-and-folders-and-set-the-sticky-bit
- https://www.oreilly.com/library/view/linux-security-cookbook/0596003919/ch09s11.html
- https://oneuptime.com/blog/post/2026-03-04-find-remediate-world-writable-files-rhel-9/view
- https://www.baeldung.com/linux/fully-open-directories
- https://stackoverflow.com/questions/53848467/risk-about-world-writable-file
- https://access.redhat.com/solutions/7074615
- https://wafatech.sa/blog/linux/linux-security/securing-your-linux-server-preventing-execution-in-world-writable-directories/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://unix.stackexchange.com/questions/490300/risk-about-world-writable-file
---

# linux-world-writable-file: Linux World-Writable File Permission

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WBLwhG9JVNTtc0Dej_aeTJ-lc1JB_5AGo7ZTZDxQ__nD1HMWK9Q2BuKtKabQuH-0Wso7YCOu8jlJRukV7RKMUJXjkNgcZnnUKI5v) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Linux
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

System files were configured with world-writable (chmod o+w) permissions.Malicious users could modify them, leading to privilege escalation, backdoors, or service disruption.

## PoC

```yaml
id: linux-world-writable-file

info:
  name: Linux World-Writable File Permission
  author: songyaeji
  severity: high
  description: |
    System files were configured with world-writable (chmod o+w) permissions.Malicious users could modify them, leading to privilege escalation, backdoors, or service disruption.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,audit,compliance,kisa

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      find / -type f -perm -0002 ! -path "/tmp/*" -exec ls -l {} \; 2>/dev/null

    matchers:
      - type: regex
        name: world-writable-files
        part: response
        regex:
          - "^-........w.*"
# digest: 4b0a00483046022100cb4eeed99539ca94bafeaaa60912f67fcac73a5d2c5a4f77d1f5085271959995022100e8df18d9e16d1dd7a187b6bde457f4706e1863500ba810dae15f383f8942bace:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linux-world-writable-file-linux-world-writable-file-permission.yaml`](../../pocs/2025/2025_linux-world-writable-file-linux-world-writable-file-permission.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/linux-world-writable-file.yaml
- https://unix.stackexchange.com/questions/723205/what-is-world-writable-file
- https://askubuntu.com/questions/679344/how-can-i-find-world-writable-files-and-folders-and-set-the-sticky-bit
- https://www.oreilly.com/library/view/linux-security-cookbook/0596003919/ch09s11.html
- https://oneuptime.com/blog/post/2026-03-04-find-remediate-world-writable-files-rhel-9/view
- https://www.baeldung.com/linux/fully-open-directories
- https://stackoverflow.com/questions/53848467/risk-about-world-writable-file
- https://access.redhat.com/solutions/7074615
- https://wafatech.sa/blog/linux/linux-security/securing-your-linux-server-preventing-execution-in-world-writable-directories/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://unix.stackexchange.com/questions/490300/risk-about-world-writable-file
