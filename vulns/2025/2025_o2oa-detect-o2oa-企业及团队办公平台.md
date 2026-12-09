---
title: 'o2oa-detect: O2OA 企业及团队办公平台'
cve: ''
severity: 低危
type: ''
vendor: ''
product: O2OA企业及团队办公平台
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/o2oa-detect.yaml
biupoc_url: https://poc.biu.life/ti/9SF65zY7MwcgWjlbyaAE0T05gIAWBfP0AlDL2AtCiqUcTar17BFw6nhf29SMs3BAx_eXPSCcvZ3n4n1QxWmTlFE2Q9DCJoYp
references:
- https://www.o2oa.net/
- https://gitee.com/o2oa/O2OA
- https://github.com/o2oa/o2oa
- https://www.o2oa.net/download.html
- https://www.o2oa.net/experience.html
- https://hub.docker.com/r/o2oa/o2server
- https://github.com/o2oa/o2oa-android
- https://o2oa.cn/
- https://git.o2oa.net/
- https://forum.o2oa.net/
---

# o2oa-detect: O2OA 企业及团队办公平台

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9SF65zY7MwcgWjlbyaAE0T05gIAWBfP0AlDL2AtCiqUcTar17BFw6nhf29SMs3BAx_eXPSCcvZ3n4n1QxWmTlFE2Q9DCJoYp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：O2OA企业及团队办公平台
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

O2OA是一款开源免费的企业及团队办公平台，提供门户管理、流程管理、信息管理、数据管理四大平台,集工作汇报、项目协作、移动OA、文档分享、流程审批、数据协作等众多功能，满足企业各类管理和协作需求。 O2OA系统 open 接口存在任意文件读取漏洞。攻击者可利用漏洞读取任意文件。

## PoC

```yaml
id: o2oa-detect

info:
  name: O2OA 企业及团队办公平台
  author: zan8in
  severity: info
  verified: true
  description: |-
    O2OA是一款开源免费的企业及团队办公平台，提供门户管理、流程管理、信息管理、数据管理四大平台,集工作汇报、项目协作、移动OA、文档分享、流程审批、数据协作等众多功能，满足企业各类管理和协作需求。 O2OA系统 open 接口存在任意文件读取漏洞。攻击者可利用漏洞读取任意文件。
  tags: o2oa,fingerprint
  created: 2023/07/27

rules:
  r0:
    request:
      method: GET
      path: /x_desktop/index.html
    expression: response.status == 200 && response.body.ibcontains(b'<title>O2OA</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_o2oa-detect-o2oa-企业及团队办公平台.yaml`](../../pocs/2025/2025_o2oa-detect-o2oa-企业及团队办公平台.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/o2oa-detect.yaml
- https://www.o2oa.net/
- https://gitee.com/o2oa/O2OA
- https://github.com/o2oa/o2oa
- https://www.o2oa.net/download.html
- https://www.o2oa.net/experience.html
- https://hub.docker.com/r/o2oa/o2server
- https://github.com/o2oa/o2oa-android
- https://o2oa.cn/
- https://git.o2oa.net/
- https://forum.o2oa.net/
