---
title: 'utt-panel: UTT 艾泰网络管理系统'
cve: ''
severity: 低危
type: ''
vendor: ''
product: utt-panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/utt-panel.yaml
biupoc_url: https://poc.biu.life/ti/nLZ6qLP_sBUoDPe_VjwJUuLUB_kIR2U9ZgLROZt_mgyC1gJzpsg5MN-vk3qy0v3r9MJbpcpVi2rFZplgQMR5DPnB
references:
- https://www.utt.com.cn/
- https://www.uttat.com/
- https://utt.com.cn/downloadcenter.php
- https://www.utt.com.cn/products.php?typeid=21
- https://192-168-1-1.com.cn/howto/1062.html
- https://www.uttat.com/es/h-col-114.html
- http://utt.com.cn/download/manual/20170828094711.pdf
- https://www.jd.com/brand/67001669908678b4619.html
- https://utt.com.cn/download/manual/%CE%DE%CF%DFAP%C5%E4%D6%C3%CA%D6%B2%E1.pdf
- https://www.uttat.com/h-col-105.html
---

# utt-panel: UTT 艾泰网络管理系统

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nLZ6qLP_sBUoDPe_VjwJUuLUB_kIR2U9ZgLROZt_mgyC1gJzpsg5MN-vk3qy0v3r9MJbpcpVi2rFZplgQMR5DPnB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：utt-panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: app="UTT-安全网络管理系统"

## PoC

```yaml
id: utt-panel

info:
  name: UTT 艾泰网络管理系统
  author: zan8in
  severity: info
  verified: true
  description: |-
    fofa: app="UTT-安全网络管理系统"
  tags: utt,panel
  created: 2023/07/20

rules:
  r0:
    request:
      method: GET
      path: /noAuth/login.html
      follow_redirects: true
    expression: |
      response.status == 200 && response.body.bcontains(b"noAuth/noAuthAspOut.asp?optType=lang") && response.body.bcontains(b"company_msg")
expression: r0()
```

独立文件：[`pocs/2025/2025_utt-panel-utt-艾泰网络管理系统.yaml`](../../pocs/2025/2025_utt-panel-utt-艾泰网络管理系统.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/utt-panel.yaml
- https://www.utt.com.cn/
- https://www.uttat.com/
- https://utt.com.cn/downloadcenter.php
- https://www.utt.com.cn/products.php?typeid=21
- https://192-168-1-1.com.cn/howto/1062.html
- https://www.uttat.com/es/h-col-114.html
- http://utt.com.cn/download/manual/20170828094711.pdf
- https://www.jd.com/brand/67001669908678b4619.html
- https://utt.com.cn/download/manual/%CE%DE%CF%DFAP%C5%E4%D6%C3%CA%D6%B2%E1.pdf
- https://www.uttat.com/h-col-105.html
