---
title: 'writable-xinetdconf: /etc/(x)inetd.conf Permission Check'
cve: ''
severity: 高危
type: ''
vendor: ''
product: xinetdconf
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/writable-xinetdconf.yaml
biupoc_url: https://poc.biu.life/ti/MYMw4LhpcZwcoI1TabRc_pmVUuKjdMcFSK-TfJw_kXXCZ_t3U2cRjulFl7zG--0IV49N5CRXKQu-gHIxNlLERFEfKT-HTfnEBs0
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/writable-xinetdconf.yaml
---

# writable-xinetdconf: /etc/(x)inetd.conf Permission Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MYMw4LhpcZwcoI1TabRc_pmVUuKjdMcFSK-TfJw_kXXCZ_t3U2cRjulFl7zG--0IV49N5CRXKQu-gHIxNlLERFEfKT-HTfnEBs0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：xinetdconf
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The /etc/xinetd.conf or /etc/inetd.conf file was writable by non-root users, allowing them to register malicious services that executed with root privileges. This check verified that the file was owned by root and had secure permissions.

## PoC

```yaml
id: writable-xinetdconf

info:
  name: /etc/(x)inetd.conf Permission Check
  author: songyaeji
  severity: high
  description: |
    The /etc/xinetd.conf or /etc/inetd.conf file was writable by non-root users, allowing them to register malicious services that executed with root privileges. This check verified that the file was owned by root and had secure permissions.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/
  tags: linux,code,audit,compliance,local

self-contained: true

code:
  - engine:
      - bash

    source: |
      stat -c "%U %G %a" /etc/xinetd.conf 2>/dev/null || echo "not-found"

  - engine:
      - bash

    source: |
      stat -c "%U %G %a" /etc/inetd.conf 2>/dev/null || echo "not-found"

    matchers:
      - type: regex
        part: code_1_response
        regex:
          - '^root\s+root\s+(600|640|644)$'

      - type: regex
        part: code_2_response
        regex:
          - '^root\s+root\s+(600|640|644)$'
# digest: 4b0a00483046022100f9e2b4d4854c4faed398fd6c5e299a7c6d5dd3a8dcdd9f23628da4e55d6b46ea022100b6e27004a72fa0636b953155d65962851a0385ecd48edcf978aaea25541f5c84:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_writable-xinetdconf-etc-x-inetd-conf-permission-check.yaml`](../../pocs/2025/2025_writable-xinetdconf-etc-x-inetd-conf-permission-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/writable-xinetdconf.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/writable-xinetdconf.yaml
