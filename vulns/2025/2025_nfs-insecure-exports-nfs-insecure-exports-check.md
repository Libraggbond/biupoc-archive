---
title: 'nfs-insecure-exports: NFS Insecure Exports Check'
cve: ''
severity: 高危
type: ''
vendor: ''
product: nfs-insecure-exports
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/nfs-insecure-exports.yaml
biupoc_url: https://poc.biu.life/ti/k77x3oVhEcHzsRnTOE2bJxkP7Fa7RfzcfcxLP7q29jkupAwHdZ6PaWtXBKgtohtX9kULie1bszJnnftT_X0
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/nfs-insecure-exports.yaml
- https://security.stackexchange.com/questions/246527/what-is-insecure-about-the-insecure-option-of-nfs-exports
- https://linux.die.net/man/5/exports
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/6/html/security_guide/sect-security_guide-securing_nfs-mount_options
- https://www.reddit.com/r/HomeNetworking/comments/gsoib0/for_an_linux_nfs_share_just_how_insecure_is_the/
- https://juggernaut-sec.com/nfs-no_root_squash/
- https://www.netspi.com/blog/technical-blog/network-pentesting/linux-hacking-case-studies-part-2-nfs/
- https://cve.imfht.com/poc_detail/03730e7b5f3ac6f2e2b8d94a9da9aadfe646800c
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
---

# nfs-insecure-exports: NFS Insecure Exports Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k77x3oVhEcHzsRnTOE2bJxkP7Fa7RfzcfcxLP7q29jkupAwHdZ6PaWtXBKgtohtX9kULie1bszJnnftT_X0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：nfs-insecure-exports
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verified whether access control was properly configured on NFS.Highlighted possibilities such as allowing all hosts, no_root_squash, or unrestricted all_squash that could let unauthorized users access shared directories.

## PoC

```yaml
id: nfs-insecure-exports

info:
  name: NFS Insecure Exports Check
  author: songyaeji
  severity: high
  description: |
    Verified whether access control was properly configured on NFS.Highlighted possibilities such as allowing all hosts, no_root_squash, or unrestricted all_squash that could let unauthorized users access shared directories.
  reference:
    - https://isms.kisa.or.kr
  tags: linux,local,audit,kisa,compliance

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      if grep -Eq '^[^#].*\(.*no_root_squash.*\)' /etc/exports; then
        echo "[VULNERABLE] NFS allows root access with no_root_squash"
      elif grep -Eq '^[^#].*\*' /etc/exports; then
        echo "[VULNERABLE] NFS allows access to all (*) hosts"
      elif grep -Eq '^[^#].*\(.*all_squash.*\)' /etc/exports; then
        echo "[WARN] NFS uses all_squash (verify if access is restricted)"
      else
        echo "[SAFE] NFS access appears restricted"
      fi

    matchers:
      - type: word
        part: response
        words:
          - "[VULNERABLE]"
# digest: 4a0a00473045022044c9658bfe1ee89876d142333d465adc26d4ec93e6b1bc4f0cacfcac454672de02210093fab4dd0015863b7414c0f9b963424ee7063c05badd0b041209eb45ac875cbd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nfs-insecure-exports-nfs-insecure-exports-check.yaml`](../../pocs/2025/2025_nfs-insecure-exports-nfs-insecure-exports-check.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/nfs-insecure-exports.yaml
- https://security.stackexchange.com/questions/246527/what-is-insecure-about-the-insecure-option-of-nfs-exports
- https://linux.die.net/man/5/exports
- https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/6/html/security_guide/sect-security_guide-securing_nfs-mount_options
- https://www.reddit.com/r/HomeNetworking/comments/gsoib0/for_an_linux_nfs_share_just_how_insecure_is_the/
- https://juggernaut-sec.com/nfs-no_root_squash/
- https://www.netspi.com/blog/technical-blog/network-pentesting/linux-hacking-case-studies-part-2-nfs/
- https://cve.imfht.com/poc_detail/03730e7b5f3ac6f2e2b8d94a9da9aadfe646800c
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
