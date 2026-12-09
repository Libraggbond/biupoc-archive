---
title: 'rw-hosts-file: /etc/hosts File Read/Write Check'
cve: ''
severity: 高危
type: ''
vendor: ''
product: rw-hosts-file
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/rw-hosts-file.yaml
biupoc_url: https://poc.biu.life/ti/f_51zDEfIjLDQpnAVLa19GWmq7_U2nMNF-sOzqdEeljNE5ALgl2WSTDlPH7KLFi4-UN9RsBU0ecHkKakUSPyqBqo
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/c7bfcf3d8ed6468d3cc89d870d3bef970a9e0282?lang=en
- https://cve.imfht.com/poc_detail/c7bfcf3d8ed6468d3cc89d870d3bef970a9e0282
- https://github.com/projectdiscovery/nuclei-templates
- https://www.baeldung.com/linux/check-etc-hosts-file-entries
- https://www.linuxquestions.org/questions/linux-server-73/etc-hosts-file-is-read-only-for-root-in-ubuntu-server-but-rw-is-for-root-934236/
- https://man7.org/linux/man-pages/man5/hosts.5.html
---

# rw-hosts-file: /etc/hosts File Read/Write Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f_51zDEfIjLDQpnAVLa19GWmq7_U2nMNF-sOzqdEeljNE5ALgl2WSTDlPH7KLFi4-UN9RsBU0ecHkKakUSPyqBqo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：rw-hosts-file
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The /etc/hosts file was writable by non-root users, allowing attackers to register malicious DNS mappings and redirect legitimate domains (pharming attacks). This check verified that /etc/hosts was owned by root and had appropriate permissions.

## PoC

```yaml
id: rw-hosts-file

info:
  name: /etc/hosts File Read/Write Check
  author: songyaeji
  severity: high
  description: |
    The /etc/hosts file was writable by non-root users, allowing attackers to register malicious DNS mappings and redirect legitimate domains (pharming attacks). This check verified that /etc/hosts was owned by root and had appropriate permissions.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/
  metadata:
    verified: true
  tags: local,linux,hosts,file,audit,kisa

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      stat -c "%U %G %a" /etc/hosts 2>/dev/null || echo "not-found"

    matchers:
      - type: regex
        part: response
        regex:
          - '^root\s+root\s+(600|644)$'
# digest: 4a0a00473045022017a5a0e8603f419052c28b1a4247cf2ad1427ed06e840c85cb976599aba89ac50221009d55c0bde34158f8e63bfd6c2a090e801dd4271f75947ef4ad2d9baa133294ab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rw-hosts-file-etc-hosts-file-read-write-check.yaml`](../../pocs/2025/2025_rw-hosts-file-etc-hosts-file-read-write-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/rw-hosts-file.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/c7bfcf3d8ed6468d3cc89d870d3bef970a9e0282?lang=en
- https://cve.imfht.com/poc_detail/c7bfcf3d8ed6468d3cc89d870d3bef970a9e0282
- https://github.com/projectdiscovery/nuclei-templates
- https://www.baeldung.com/linux/check-etc-hosts-file-entries
- https://www.linuxquestions.org/questions/linux-server-73/etc-hosts-file-is-read-only-for-root-in-ubuntu-server-but-rw-is-for-root-934236/
- https://man7.org/linux/man-pages/man5/hosts.5.html
