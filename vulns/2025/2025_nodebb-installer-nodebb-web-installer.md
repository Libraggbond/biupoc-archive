---
title: 'nodebb-installer: NodeBB Web Installer'
cve: ''
severity: 高危
type: ''
vendor: nodebb
product: nodebb-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/nodebb-installer.yaml
biupoc_url: https://poc.biu.life/ti/BYEqe5_p3eBCwiaVViAzvSriCvP9jIWxjEq9iNs9cfN2bC6QvRr2gGyl-9BraJYgKj4s2ZDY
references:
- https://wooa.dev/
- https://community.nodebb.org/topic/4332/web-installer-for-nodebb
- https://github.com/NodeBB/NodeBB/issues/3082
- https://docs.nodebb.org/faq/
- https://community.nodebb.org/topic/8350/installing-nodebb-on-ubuntu
- https://nodebb.org/
- https://github.com/NodeBB/NodeBB
- https://docs.nodebb.org/installing/os/
---

# nodebb-installer: NodeBB Web Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BYEqe5_p3eBCwiaVViAzvSriCvP9jIWxjEq9iNs9cfN2bC6QvRr2gGyl-9BraJYgKj4s2ZDY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：nodebb-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

NodeBB Web is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: nodebb-installer

info:
  name: NodeBB Web Installer
  author: DhiyaneshDk
  severity: high
  description: NodeBB Web is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:nodebb:nodebb:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: nodebb
    product: nodebb
    shodan-query: title:"NodeBB Web Installer"
  tags: misconfig,nodebb,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'NodeBB Web Installer'
          - 'Create an Administrator account'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022065bbdbf4e3e1df22292ea0485fbb1c3a2f52ef76127795de6671e0e5c2b96cde022100acd44b9f3e55bb831d85c7ce29d2754b80170aedd37aca84e4358a4528ca3a90:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nodebb-installer-nodebb-web-installer.yaml`](../../pocs/2025/2025_nodebb-installer-nodebb-web-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/nodebb-installer.yaml
- https://wooa.dev/
- https://community.nodebb.org/topic/4332/web-installer-for-nodebb
- https://github.com/NodeBB/NodeBB/issues/3082
- https://docs.nodebb.org/faq/
- https://community.nodebb.org/topic/8350/installing-nodebb-on-ubuntu
- https://nodebb.org/
- https://github.com/NodeBB/NodeBB
- https://docs.nodebb.org/installing/os/
