---
title: 'wayos-panel: WAYOS-智能路由管理系统'
cve: ''
severity: 低危
type: ''
vendor: ''
product: wayos panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/wayos-panel.yaml
biupoc_url: https://poc.biu.life/ti/oFC8dt5Ji3_LFWr5pcrgJFamcRxB7Sht3EqGS_6cNQ4LgYQ8AS6XwkIwdJwgVRMmcxfLyfi7YX0V7bK-xsZ-TYjctazv9A
references:
- https://www.wayos.com/
- https://www.wayos.com/product/ruanjianxitong/ruanluyou463/wayosruanluyouxitong/3041.html
- https://www.wayos.com/manager/
- https://www.wayos.com/product/ruanjianxitong/ruanluyou463/
- https://www.iotsec-zone.com/article/144
- https://www.wayos.com/chenggonganli/zhongxiaoqi914/566.html
- https://www.wayos.com/fuwuzhici/fuwuzhichi/weimengzhidao/769.html
- https://avd.aliyun.com/detail?id=AVD-2021-897253
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-00876
- https://www.wayos.com/product/wangluoanquan313/
---

# wayos-panel: WAYOS-智能路由管理系统

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oFC8dt5Ji3_LFWr5pcrgJFamcRxB7Sht3EqGS_6cNQ4LgYQ8AS6XwkIwdJwgVRMmcxfLyfi7YX0V7bK-xsZ-TYjctazv9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：wayos panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: app="WAYOS-智能路由管理系统"

## PoC

```yaml
id: wayos-panel

info:
  name: WAYOS-智能路由管理系统
  author: zan8in
  severity: info
  verified: true
  description: |-
    fofa: app="WAYOS-智能路由管理系统"
  tags: wayos,panel
  created: 2023/11/13

rules:
  r0:
    request:
      method: GET
      path: /login.html
      follow_redirects: true
    expression: |
      response.status == 200 && response.body.bcontains(b'维盟（WayOS）')  && response.body.bcontains(b'www.wayos.cn')

expression: r0()
```

独立文件：[`pocs/2025/2025_wayos-panel-wayos-智能路由管理系统.yaml`](../../pocs/2025/2025_wayos-panel-wayos-智能路由管理系统.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/wayos-panel.yaml
- https://www.wayos.com/
- https://www.wayos.com/product/ruanjianxitong/ruanluyou463/wayosruanluyouxitong/3041.html
- https://www.wayos.com/manager/
- https://www.wayos.com/product/ruanjianxitong/ruanluyou463/
- https://www.iotsec-zone.com/article/144
- https://www.wayos.com/chenggonganli/zhongxiaoqi914/566.html
- https://www.wayos.com/fuwuzhici/fuwuzhichi/weimengzhidao/769.html
- https://avd.aliyun.com/detail?id=AVD-2021-897253
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-00876
- https://www.wayos.com/product/wangluoanquan313/
