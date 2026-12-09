---
title: 'seeyon-a8-management-monitor: A8 Management Monitor'
cve: ''
severity: 低危
type: ''
vendor: 致远
product: seeyon a8 management monitor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/seeyon-a8-management-monitor.yaml
biupoc_url: https://poc.biu.life/ti/cPJe88hKU5C13ujCN9jS5oyhirtUm0x-dh_TqIx-67WBfmDRIk-HW24hfdGsOhSAfUg0kUXmZuEiDCK5oYWM
references:
- https://s4e.io/tools/seeyon-a8-management-monitor-default-login-scanner
- https://www.cnblogs.com/AtesetEnginner/p/12106741.html
- https://www.hackjie.com/docs/3291.html
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9COA%20A8%20%E7%8A%B6%E6%80%81%E7%9B%91%E6%8E%A7%E9%A1%B5%E9%9D%A2%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.md
- https://www.cnblogs.com/pursue-security/p/17677094.html
- https://blog.csdn.net/weixin_53009585/article/details/129688697
- https://qkl.seebug.org/vuldb/ssvid-89641
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E8%87%B4%E8%BF%9Coa/%E8%87%B4%E8%BF%9COA%20A8%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE/
---

# seeyon-a8-management-monitor: A8 Management Monitor

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cPJe88hKU5C13ujCN9jS5oyhirtUm0x-dh_TqIx-67WBfmDRIk-HW24hfdGsOhSAfUg0kUXmZuEiDCK5oYWM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：seeyon a8 management monitor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A8 Management Monitorfofa: app="致远互联-OA"

## PoC

```yaml
id: seeyon-a8-management-monitor

info:
  name: A8 Management Monitor
  author: zan8in
  severity: info
  verified: true
  description: |-
    A8 Management Monitor 
    fofa: app="致远互联-OA"
  tags: seeyon,a8,monitor
  created: 2024/04/16

rules:
  r0:
    request:
      method: GET
      path: /seeyon/management/index.jsp
    expression: response.status == 200 && response.body.ibcontains(b'<title>A8 Management Monitor</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_seeyon-a8-management-monitor-a8-management-monitor.yaml`](../../pocs/2025/2025_seeyon-a8-management-monitor-a8-management-monitor.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/seeyon-a8-management-monitor.yaml
- https://s4e.io/tools/seeyon-a8-management-monitor-default-login-scanner
- https://www.cnblogs.com/AtesetEnginner/p/12106741.html
- https://www.hackjie.com/docs/3291.html
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9COA%20A8%20%E7%8A%B6%E6%80%81%E7%9B%91%E6%8E%A7%E9%A1%B5%E9%9D%A2%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.md
- https://www.cnblogs.com/pursue-security/p/17677094.html
- https://blog.csdn.net/weixin_53009585/article/details/129688697
- https://qkl.seebug.org/vuldb/ssvid-89641
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E8%87%B4%E8%BF%9Coa/%E8%87%B4%E8%BF%9COA%20A8%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE/
