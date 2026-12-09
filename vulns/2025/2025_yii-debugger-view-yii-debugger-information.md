---
title: 'yii-debugger: View Yii Debugger Information'
cve: ''
severity: 低危
type: ''
vendor: yii_software
product: yii-debugger
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/yii-debugger.yaml
biupoc_url: https://poc.biu.life/ti/_bCYtGPgNUTuFadU6CXCplfkX2JYiS566rn1deQ4845BB0AsS-XGverpoSplgKFIW6dyAHZym9UHQyVoIHc
references:
- https://www.yiiframework.com/extension/yiisoft/yii2-debug
- https://github.com/yiisoft/yii2-debug
- https://yii2-framework.readthedocs.io/en/stable/guide/tool-debugger/
- https://forum.yiiframework.com/t/yii2-debugger-in-action/62617
- https://code.tutsplus.com/programming-with-yii2-using-the-debugger--cms-26910t
- https://www.yiiframework.com/extension/yiisoft/yii2-debug/doc/api
- https://github.com/yiisoft/yii2-debug/blob/master/docs/guide/README.md
---

# yii-debugger: View Yii Debugger Information

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_bCYtGPgNUTuFadU6CXCplfkX2JYiS566rn1deQ4845BB0AsS-XGverpoSplgKFIW6dyAHZym9UHQyVoIHc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：yii-debugger
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects potential exposure to Yii Debugger information.

## PoC

```yaml
id: yii-debugger

info:
  name: View Yii Debugger Information
  author: geeknik,rumble773
  severity: low
  description: Detects potential exposure to Yii Debugger information.
  reference:
    - https://yii2-framework.readthedocs.io/en/stable/guide/tool-debugger/
  classification:
    cpe: cpe:2.3:a:yii_software:yii:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 6
    vendor: yii_software
    product: yii
    shodan-query: title:"Yii Debugger"
  tags: yii,debug,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/debug/default/view.html"
      - "{{BaseURL}}/debug/default/view"
      - "{{BaseURL}}/frontend/web/debug/default/view"
      - "{{BaseURL}}/web/debug/default/view"
      - "{{BaseURL}}/sapi/debug/default/view"
      - "{{BaseURL}}/debug/default"

    host-redirects: true
    max-redirects: 2
    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>Yii Debugger</title>"
          - "Status"
          - "Route"
          - "Log"
          - "Time"
          - "Memory"
          - "DB"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c082ac0ad508525aa3bf08a3af2e618f6709a7c566191670620a02805d4a79310220730e0942a92f740ddfac448682adcc5b743621649d6fd190b28b7067b985f6ca:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_yii-debugger-view-yii-debugger-information.yaml`](../../pocs/2025/2025_yii-debugger-view-yii-debugger-information.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/yii-debugger.yaml
- https://www.yiiframework.com/extension/yiisoft/yii2-debug
- https://github.com/yiisoft/yii2-debug
- https://yii2-framework.readthedocs.io/en/stable/guide/tool-debugger/
- https://forum.yiiframework.com/t/yii2-debugger-in-action/62617
- https://code.tutsplus.com/programming-with-yii2-using-the-debugger--cms-26910t
- https://www.yiiframework.com/extension/yiisoft/yii2-debug/doc/api
- https://github.com/yiisoft/yii2-debug/blob/master/docs/guide/README.md
