---
title: 'suid-sgid: Root SUID/SGID File Check'
cve: ''
severity: 高危
type: ''
vendor: ''
product: suid-sgid
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/suid-sgid.yaml
biupoc_url: https://poc.biu.life/ti/TsdErkadYp7FOe6uSu5SEwB45FpvPfBQytGz_qLFAC6o8cdMftlGWaJoA7ALikfyrlAi-OH1qAg2YVNi
references:
- https://cve.imfht.com/poc_detail/3011759dbd6e4ec07b1fdc60706993be4cac9a99?lang=en
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/3011759dbd6e4ec07b1fdc60706993be4cac9a99
- https://unix.stackexchange.com/questions/180867/how-to-search-for-all-suid-sgid-files
- https://www.redhat.com/en/blog/suid-sgid-sticky-bit
- https://www.tecmint.com/how-to-find-files-with-suid-and-sgid-permissions-in-linux/
- https://www.hackingarticles.in/linux-privilege-escalation-using-suid-binaries/
- https://www.thehacker.recipes/infra/privilege-escalation/unix/suid-sgid-binaries
---

# suid-sgid: Root SUID/SGID File Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TsdErkadYp7FOe6uSu5SEwB45FpvPfBQytGz_qLFAC6o8cdMftlGWaJoA7ALikfyrlAi-OH1qAg2YVNi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：suid-sgid
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Files owned by root with SUID or SGID permissions could have led to privilege escalation.if misconfigured. This template detected such files for further review.

## PoC

```yaml
id: suid-sgid

info:
  name: Root SUID/SGID File Check
  author: songyaeji
  severity: high
  description: |
    Files owned by root with SUID or SGID permissions could have led to privilege escalation.if misconfigured. This template detected such files for further review.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,audit,compliance,privesc,kisas

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      find / -user root -type f \( -perm -4000 -o -perm -2000 \) -exec ls -lg {} \; 2>/dev/null | head -n 10

    matchers:
      - regex:
          - "^-rws.*"   # SUID
          - "^-..s.*"   # SGID
# digest: 490a00463044022061acb684d2780baafc78c626e925de50807f037fe4b67af44437df254d16889a02204668b1b627f4944cbe222aa6ac9e513e65b2646214cfaa42353e5044ea9624aa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_suid-sgid-root-suid-sgid-file-check.yaml`](../../pocs/2025/2025_suid-sgid-root-suid-sgid-file-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/suid-sgid.yaml
- https://cve.imfht.com/poc_detail/3011759dbd6e4ec07b1fdc60706993be4cac9a99?lang=en
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/3011759dbd6e4ec07b1fdc60706993be4cac9a99
- https://unix.stackexchange.com/questions/180867/how-to-search-for-all-suid-sgid-files
- https://www.redhat.com/en/blog/suid-sgid-sticky-bit
- https://www.tecmint.com/how-to-find-files-with-suid-and-sgid-permissions-in-linux/
- https://www.hackingarticles.in/linux-privilege-escalation-using-suid-binaries/
- https://www.thehacker.recipes/infra/privilege-escalation/unix/suid-sgid-binaries
