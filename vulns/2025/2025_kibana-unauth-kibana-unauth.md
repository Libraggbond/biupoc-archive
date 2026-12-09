---
title: 'kibana-unauth: Kibana Unauth'
cve: ''
severity: 高危
type: ''
vendor: elastic
product: kibana
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/kibana-unauth.yaml
biupoc_url: https://poc.biu.life/ti/2CAH9p6j5KrHax_w9ClXOVCvNNt4fZC0SXxS99D9W5_zfZ_fk6sG0HW9Ex5N
references:
- https://infosecwriteups.com/unauthenticated-kibana-dashboard-access-a-serious-security-risk-you-cant-ignore-002d4d0e24b9
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-kibana.yaml
- https://binsec.nl/bug-bounty-unauthenticated-kibana-log-server/
- https://discuss.elastic.co/t/kibana-unauthenticated-session/182483
- https://kudelskisecurity.com/research/critical-kibana-vulnerability-enabling-remote-code-execution
- https://www.centripetal.ai/threat-research/arbitrary-command-execution-in-kibana
- https://discuss.elastic.co/t/kibana-8-17-3-security-update-esa-2025-06/375441
---

# kibana-unauth: Kibana Unauth

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2CAH9p6j5KrHax_w9ClXOVCvNNt4fZC0SXxS99D9W5_zfZ_fk6sG0HW9Ex5N) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：kibana
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Kibana Unauth

## PoC

```yaml
id: kibana-unauth

info:
  name: Kibana Unauth
  author: Isaac
  severity: high
  verified: true
  description: |-
    Kibana Unauth
  tags: kibana,unauth
  created: 2023/07/07

rules:
  r0:
    request:
      method: GET
      path: /app/kibana
    expression: response.status == 200 && response.body.bcontains(b".kibanaWelcomeView")
expression: r0()
```

独立文件：[`pocs/2025/2025_kibana-unauth-kibana-unauth.yaml`](../../pocs/2025/2025_kibana-unauth-kibana-unauth.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/kibana-unauth.yaml
- https://infosecwriteups.com/unauthenticated-kibana-dashboard-access-a-serious-security-risk-you-cant-ignore-002d4d0e24b9
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-kibana.yaml
- https://binsec.nl/bug-bounty-unauthenticated-kibana-log-server/
- https://discuss.elastic.co/t/kibana-unauthenticated-session/182483
- https://kudelskisecurity.com/research/critical-kibana-vulnerability-enabling-remote-code-execution
- https://www.centripetal.ai/threat-research/arbitrary-command-execution-in-kibana
- https://discuss.elastic.co/t/kibana-8-17-3-security-update-esa-2025-06/375441
