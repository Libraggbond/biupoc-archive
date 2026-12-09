---
title: 'openvpn-monitor-disclosure: OpenVPN Monitor Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: OpenVPN Monitor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/disclosure/openvpn-monitor-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/MatDwCpq0IznLARkjPn9M2H1YtmhTcfdOe591a8b2DgCofCMK0lGmaxbrzcbvDG4Nt6DXBd0JyeTZOU9SiZesJc
references:
- https://github.com/SleepingBag945/dddd/releases
- https://www.ddosi.org/afrog/
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://seclists.org/fulldisclosure/2021/Sep/46
- https://seclists.org/fulldisclosure/2021/Sep/47
- https://github.com/furlongm/openvpn-monitor
- https://www.compass-security.com/fileadmin/Research/Advisories/2021-16_CSNC-2021-011_openvpn-monitor_CSRF.txt
---

# openvpn-monitor-disclosure: OpenVPN Monitor Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MatDwCpq0IznLARkjPn9M2H1YtmhTcfdOe591a8b2DgCofCMK0lGmaxbrzcbvDG4Nt6DXBd0JyeTZOU9SiZesJc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：OpenVPN Monitor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

openvpn-monitor is a simple python program to generate html that displays the status of an OpenVPN server, including all current connections.

## PoC

```yaml
id: openvpn-monitor-disclosure

info:
  name: OpenVPN Monitor Disclosure
  author: geeknik
  severity: medium
  verified: true
  description: |-
    openvpn-monitor is a simple python program to generate html that displays the status of an OpenVPN server, including all current connections.
  reference:
    - https://openvpn-monitor.openbytes.ie/
  tags: openvpn,disclosure
  created: 2023/10/29

rules:
  r0:
    request:
      method: GET
      path: /openvpn-monitor/
    expression: response.status==200 && response.body.bcontains(b'OpenVPN Status Monitor') && response.body.bcontains(b'Username') && response.body.bcontains(b'VPN IP')  && response.body.bcontains(b'Remote IP')
expression: r0()
```

独立文件：[`pocs/2025/2025_openvpn-monitor-disclosure-openvpn-monitor-disclosure.yaml`](../../pocs/2025/2025_openvpn-monitor-disclosure-openvpn-monitor-disclosure.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/disclosure/openvpn-monitor-disclosure.yaml
- https://github.com/SleepingBag945/dddd/releases
- https://www.ddosi.org/afrog/
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://seclists.org/fulldisclosure/2021/Sep/46
- https://seclists.org/fulldisclosure/2021/Sep/47
- https://github.com/furlongm/openvpn-monitor
- https://www.compass-security.com/fileadmin/Research/Advisories/2021-16_CSNC-2021-011_openvpn-monitor_CSRF.txt
