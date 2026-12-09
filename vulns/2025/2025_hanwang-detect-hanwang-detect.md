---
title: 'hanwang-detect: hanwang-detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: hanwangdetect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/hanwang-detect.yaml
biupoc_url: https://poc.biu.life/ti/XPAMjEK_dP-OB0N0uGlDTF3ELc0opJ6zd1TPtBPBqMiCU60P8yhOGxtabQ
references:
- https://github.com/ffffffff0x
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://www.hanvon.com/
- https://ka.hanwang.com.cn/
---

# hanwang-detect: hanwang-detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XPAMjEK_dP-OB0N0uGlDTF3ELc0opJ6zd1TPtBPBqMiCU60P8yhOGxtabQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：hanwangdetect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: 汉王人脸考勤管理系统

## PoC

```yaml
id: hanwang-detect

info:
  name: hanwang-detect
  author: ffffffff0x
  severity: info
  verified: true
  description: |-
    fofa: 汉王人脸考勤管理系统
  tags: hanwang,tech
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /
    expression: response.status == 200 && response.body.bcontains(b'汉王人脸考勤管理系统')
expression: r0()
```

独立文件：[`pocs/2025/2025_hanwang-detect-hanwang-detect.yaml`](../../pocs/2025/2025_hanwang-detect-hanwang-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/hanwang-detect.yaml
- https://github.com/ffffffff0x
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://www.hanvon.com/
- https://ka.hanwang.com.cn/
