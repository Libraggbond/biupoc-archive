---
title: 'ctcms-detect: 赤兔CMS'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ctcms赤兔CMS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/ctcms-detect.yaml
biupoc_url: https://poc.biu.life/ti/Q-j7OHLl19QQoC8xTInMl6_xWRWuXcEemY0VSSIXIov0DTHS4iznPR0T3pWb80g
references:
- https://www.ctcms.cn/
- https://www.niuniubbs.com/thread-291-1-1.html
- https://www.knowsafe.com/ti/info/0/996240
- https://www.dkewl.com/code/detail1563.html
- https://www.yszzq.com/yuanma/55.html
- https://www.knowsafe.com/ti/info/0/982040
- https://avd.aliyun.com/detail?id=AVD-2025-14729
- https://www.ctcms.cn/doc.html
---

# ctcms-detect: 赤兔CMS

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q-j7OHLl19QQoC8xTInMl6_xWRWuXcEemY0VSSIXIov0DTHS4iznPR0T3pWb80g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ctcms赤兔CMS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

app="ctcms"

## PoC

```yaml
id: ctcms-detect

info:
  name: 赤兔CMS
  author: jijue
  severity: info
  verified: true
  description: |-
    app="ctcms"
  tags: ctcms,detect
  created: 2025/05/15

rules:
  r0:
    request:
      method: GET
      path: /index.php?c=index&m=short
    expression: response.status == 200 && response.body.bcontains(b'[InternetShortcut]') && response.body.bcontains(b'IDList=')
  r1:
    request:
      method: GET
      path: /index.php/index/short
    expression: response.status == 200 && response.body.bcontains(b'[InternetShortcut]') && response.body.bcontains(b'IDList=')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_ctcms-detect-赤兔cms.yaml`](../../pocs/2025/2025_ctcms-detect-赤兔cms.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/ctcms-detect.yaml
- https://www.ctcms.cn/
- https://www.niuniubbs.com/thread-291-1-1.html
- https://www.knowsafe.com/ti/info/0/996240
- https://www.dkewl.com/code/detail1563.html
- https://www.yszzq.com/yuanma/55.html
- https://www.knowsafe.com/ti/info/0/982040
- https://avd.aliyun.com/detail?id=AVD-2025-14729
- https://www.ctcms.cn/doc.html
