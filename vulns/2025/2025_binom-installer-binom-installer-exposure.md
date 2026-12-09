---
title: 'binom-installer: Binom Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Binom Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/binom-installer.yaml
biupoc_url: https://poc.biu.life/ti/RQN7kzuznVPgmEk-r7iX3gSh8cU4C517ujRNWSVtOjN5FO1TFVyNeUbC9L5F623tvqducam8c3A
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/binom-installer.yaml
- https://docs.binom.org/install.php
- https://www.scribd.com/document/750003702/nykaa
---

# binom-installer: Binom Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RQN7kzuznVPgmEk-r7iX3gSh8cU4C517ujRNWSVtOjN5FO1TFVyNeUbC9L5F623tvqducam8c3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Binom Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Binom is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: binom-installer

info:
  name: Binom Installer Exposure
  author: tess
  severity: high
  description: Binom is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 2
    shodan-query: title:"Install Binom"
  tags: misconfig,binom,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/'
      - '{{BaseURL}}/?page=step_1'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Install Binom</title>'
          - 'System check'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402202a26cc978d829ffbbcd1af82693696d88b73fbed2daab2df6065cbf25a27ff7002206277553c9c94e1af1d4994d3ae3e3a97860c1dac6e50fa9b34d551c0932a92a0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_binom-installer-binom-installer-exposure.yaml`](../../pocs/2025/2025_binom-installer-binom-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/binom-installer.yaml
- https://docs.binom.org/install.php
- https://www.scribd.com/document/750003702/nykaa
