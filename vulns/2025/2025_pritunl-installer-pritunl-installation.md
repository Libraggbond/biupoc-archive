---
title: 'pritunl-installer: Pritunl - Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Pritunl
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/pritunl-installer.yaml
biupoc_url: https://poc.biu.life/ti/re2uuVUhF8_GVExifJXtKGlAOdLi1P1TypQfA-h9eJ6cr8p9hjs9FWQ_Rb7vbXhpLlSvIBmFayM
references:
- https://docs.pritunl.com/docs/installation
- https://docs.pritunl.com/kb/vpn/getting-started/installation
- https://client.pritunl.com/
- https://pritunl.com/
- https://docs.pritunl.com/kb/vpn/client/installation
- https://github.com/pritunl/pritunl-client
- https://forum.pritunl.com/t/install-pritunl-on-a-vps-with-ubuntu-24-04/2936
- https://devopscube.com/setup-pritunl-vpn-on-ec2/
- https://docs.vultr.com/how-to-install-and-setup-pritunl-vpn-server-on-ubuntu-2404
---

# pritunl-installer: Pritunl - Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/re2uuVUhF8_GVExifJXtKGlAOdLi1P1TypQfA-h9eJ6cr8p9hjs9FWQ_Rb7vbXhpLlSvIBmFayM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Pritunl
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Pritunl is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: pritunl-installer

info:
  name: Pritunl - Installation
  author: DhiyaneshDk
  severity: high
  description: |
    Pritunl is susceptible to the Installation page exposure due to misconfiguration.
  reference:
    - https://pritunl.com/
    - https://docs.pritunl.com/docs/installation
  metadata:
    verified: true
    max-request: 1
    fofa-query: title="Pritunl Database Setup"
  tags: pritunl,misconfig,installer,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup"

    matchers:
      - type: dsl
        dsl:
          - "contains(body, '<title>Pritunl Database Setup</title>')"
          - "status_code == 200"
        condition: and
# digest: 4a0a00473045022100cf46f4d5dc05ecefc1d249316b5a6717af122b813c8391dcf031e671d42a6db502206402462e0900a15a17afb814a96143641d24ddf85acd2b9798c0a6af78bfa74b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pritunl-installer-pritunl-installation.yaml`](../../pocs/2025/2025_pritunl-installer-pritunl-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/pritunl-installer.yaml
- https://docs.pritunl.com/docs/installation
- https://docs.pritunl.com/kb/vpn/getting-started/installation
- https://client.pritunl.com/
- https://pritunl.com/
- https://docs.pritunl.com/kb/vpn/client/installation
- https://github.com/pritunl/pritunl-client
- https://forum.pritunl.com/t/install-pritunl-on-a-vps-with-ubuntu-24-04/2936
- https://devopscube.com/setup-pritunl-vpn-on-ec2/
- https://docs.vultr.com/how-to-install-and-setup-pritunl-vpn-server-on-ubuntu-2404
