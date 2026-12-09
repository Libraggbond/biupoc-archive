---
title: 'yonyou-mobsm-detect: 用友移动系统管理'
cve: ''
severity: 低危
type: ''
vendor: 用友
product: yonyou mobsm
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/yonyou-mobsm-detect.yaml
biupoc_url: https://poc.biu.life/ti/wi7hDWr6ZSO1Jq2I_ToUcR9bq2PYz1_MGo-NKvvNxt4FGY_0mSVAzH2TpBLLkjyne13XRoVrzZT4IOebpTDS4k_FmgLbZ0KS
references:
- https://github.com/novysodope/fupo_for_yonyou
- https://www.cnblogs.com/pursue-security/p/17764766.html
- https://www.cnblogs.com/pursue-security/p/17764777.html
- https://cn-sec.com/archives/2088337.html
- https://zone.ci/vulns/msec/307883.html
- https://cn-sec.com/archives/2450842.html
- https://github.com/Chave0v0/YONYOU-TOOL
- https://github.com/qi4L/yongyouScan-go
- https://github.com/li8u99/yonyou_exp_plus
- https://qkl.seebug.org/appdir/YonYou
---

# yonyou-mobsm-detect: 用友移动系统管理

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wi7hDWr6ZSO1Jq2I_ToUcR9bq2PYz1_MGo-NKvvNxt4FGY_0mSVAzH2TpBLLkjyne13XRoVrzZT4IOebpTDS4k_FmgLbZ0KS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：yonyou mobsm
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: app="用友-移动系统管理"

## PoC

```yaml
id: yonyou-mobsm-detect

info:
  name: 用友移动系统管理
  author: lei_sec
  severity: info
  verified: true
  description: |-
    fofa: app="用友-移动系统管理"
  tags: yonyou,fingerprint
  created: 2023/07/07

rules:
  r0:
    request:
      method: GET
      path: /mobsm/html/login.jsp
    expression: |
      response.status == 200 &&
      response.body.bcontains(b'"/mobsm/login/home",') &&
      response.body.bcontains(b'"/mobsm/html/index.jsp";') &&
      response.body.bcontains(b'移动系统管理')
expression: r0()
```

独立文件：[`pocs/2025/2025_yonyou-mobsm-detect-用友移动系统管理.yaml`](../../pocs/2025/2025_yonyou-mobsm-detect-用友移动系统管理.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/yonyou-mobsm-detect.yaml
- https://github.com/novysodope/fupo_for_yonyou
- https://www.cnblogs.com/pursue-security/p/17764766.html
- https://www.cnblogs.com/pursue-security/p/17764777.html
- https://cn-sec.com/archives/2088337.html
- https://zone.ci/vulns/msec/307883.html
- https://cn-sec.com/archives/2450842.html
- https://github.com/Chave0v0/YONYOU-TOOL
- https://github.com/qi4L/yongyouScan-go
- https://github.com/li8u99/yonyou_exp_plus
- https://qkl.seebug.org/appdir/YonYou
