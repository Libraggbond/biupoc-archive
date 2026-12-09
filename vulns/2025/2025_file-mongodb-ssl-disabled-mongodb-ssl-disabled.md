---
title: 'file-mongodb-ssl-disabled: MongoDB SSL Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: MongoDB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/mongodb/file-mongodb-ssl-disabled.yaml
biupoc_url: https://poc.biu.life/ti/zI8D0gV7wLMUIZyz27b5kcOJLw8wkhqjudD_ml23l5f32Lg1K8stwDgHxgbEoQ6GCKT_orfkPz1uwLc_Sxj_
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://www.mongodb.com/docs/manual/tutorial/configure-ssl/
- https://forums.thinkboxsoftware.com/t/disabling-ssl-tls-on-mongodb/13134
- https://www.mongodb.com/community/forums/t/disabling-tls-for-testing/245016
---

# file-mongodb-ssl-disabled: MongoDB SSL Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zI8D0gV7wLMUIZyz27b5kcOJLw8wkhqjudD_ml23l5f32Lg1K8stwDgHxgbEoQ6GCKT_orfkPz1uwLc_Sxj_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：MongoDB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures MongoDB uses SSL/TLS for secure connections.

## PoC

```yaml
id: file-mongodb-ssl-disabled

info:
  name: MongoDB SSL Disabled
  author: pussycat0x
  severity: high
  description: |
    Ensures MongoDB uses SSL/TLS for secure connections.
  remediation: |
    Set 'net.ssl.mode: requireSSL' and define 'PEMKeyFile' in /etc/mongod.conf.
  reference:
    - https://wiki.devsecopsguides.com/docs/checklists/mongodb/
    - https://www.mongodb.com/docs/manual/tutorial/configure-ssl/
  metadata:
    verified: true
  tags: mongodb,audit,file,hardening

file:
  - extensions:
      - conf

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "storage"
          - "operationProfiling"
          - "ssl:"
          - "mode: requireSSL"
        condition: and

      - type: word
        words:
          - "mode: disabled"
        negative: true
# digest: 4a0a00473045022100853694c5ca0f6143d21ff5b5205174c7cfe1f8ad92e5f876e53ff92f0c5c91ba022010eceff863de281025bf39514ce6305610b7d063064e0870f8d8ced2889d3a41:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-mongodb-ssl-disabled-mongodb-ssl-disabled.yaml`](../../pocs/2025/2025_file-mongodb-ssl-disabled-mongodb-ssl-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/mongodb/file-mongodb-ssl-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://www.mongodb.com/docs/manual/tutorial/configure-ssl/
- https://forums.thinkboxsoftware.com/t/disabling-ssl-tls-on-mongodb/13134
- https://www.mongodb.com/community/forums/t/disabling-tls-for-testing/245016
