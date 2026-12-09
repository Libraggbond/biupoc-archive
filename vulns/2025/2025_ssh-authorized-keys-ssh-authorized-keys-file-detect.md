---
title: 'ssh-authorized-keys: SSH Authorized Keys File - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ssh-authorized-keys
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ssh-authorized-keys.yaml
biupoc_url: https://poc.biu.life/ti/t0YqF716XFLagaP0TZHykzRFpeNj_U5WicWmi4tCCFF0Fj5dgyrJ2o12DI5RBrSGKJwNJfjVOsWmC5o3btLrKwRmWqRG
references:
- https://detection.fyi/elastic/detection-rules/cross-platform/persistence_ssh_authorized_keys_modification/
- https://research.splunk.com/endpoint/f5ab595e-28e5-4327-8077-5008ba97c850/
- https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/cross-platform/persistence_ssh_authorized_keys_modification
- https://www.ssh.com/academy/ssh/authorized-keys-file
- https://www.scribd.com/document/750003702/nykaa
---

# ssh-authorized-keys: SSH Authorized Keys File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t0YqF716XFLagaP0TZHykzRFpeNj_U5WicWmi4tCCFF0Fj5dgyrJ2o12DI5RBrSGKJwNJfjVOsWmC5o3btLrKwRmWqRG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ssh-authorized-keys
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SSH authorized keys file was detected.

## PoC

```yaml
id: ssh-authorized-keys

info:
  name: SSH Authorized Keys File - Detect
  author: geeknik,0x_Akoko
  severity: medium
  description: |
    SSH authorized keys file was detected.
  reference:
    - https://www.ssh.com/academy/ssh/authorized-key
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 2
  tags: config,exposure,ssh,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.ssh/authorized_keys"
      - "{{BaseURL}}/_/.ssh/authorized_keys"
      - "{{BaseURL}}/authorized_keys"
      - "{{BaseURL}}/.authorized_keys"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "ssh-dss"
          - "ssh-ed25519"
          - "ssh-rsa"
          - "ecdsa-sha2-nistp256"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207b9f1ef8cdb5f962f5de5ca68fd2718be191051a1d68f47d4672d3bfddaae141022100b8a985d894550280d0d09f3f88e5f0a21e3228da1e1a046034eefd5c5b624b4b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ssh-authorized-keys-ssh-authorized-keys-file-detect.yaml`](../../pocs/2025/2025_ssh-authorized-keys-ssh-authorized-keys-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ssh-authorized-keys.yaml
- https://detection.fyi/elastic/detection-rules/cross-platform/persistence_ssh_authorized_keys_modification/
- https://research.splunk.com/endpoint/f5ab595e-28e5-4327-8077-5008ba97c850/
- https://www.elastic.co/docs/reference/security/prebuilt-rules/rules/cross-platform/persistence_ssh_authorized_keys_modification
- https://www.ssh.com/academy/ssh/authorized-keys-file
- https://www.scribd.com/document/750003702/nykaa
