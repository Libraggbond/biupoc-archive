---
title: 'dede-cms-radminpass-disclosure: 织梦CMS radminpass.php文件暴露'
cve: ''
severity: 高危
type: ''
vendor: dedecms
product: dede cms
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/disclosure/dede-cms-radminpass-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/aPIC-470ZOU8xLvI8EKXLM1qfg41UqApX4T-FzwrwOyzMbQZyPfPtJleueHabRslW_M0isFUckCwz03kKjLLC1y1Ap0oGXhnEtbXNPjcmak3B3m97os
references:
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://github.com/bigblackhat/oFx/blob/main/docs/POCList.md
- https://cloud.tencent.com/developer/article/1903131
- https://www.dedesos.com/study/860.html
- https://github.com/openx-org/BLEN
- https://nvd.nist.gov/vuln/detail/cve-2024-4589
---

# dede-cms-radminpass-disclosure: 织梦CMS radminpass.php文件暴露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aPIC-470ZOU8xLvI8EKXLM1qfg41UqApX4T-FzwrwOyzMbQZyPfPtJleueHabRslW_M0isFUckCwz03kKjLLC1y1Ap0oGXhnEtbXNPjcmak3B3m97os) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：dede cms
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

radminpass.php文件是一个用于修改管理员密码的PHP脚本工具多出现在新手站长用过这个工具以后忘记删了fofa: app="DedeCMS"

## PoC

```yaml
id: dede-cms-radminpass-disclosure

info:
  name: 织梦CMS radminpass.php文件暴露
  author: jijue
  severity: high
  verified: true
  description: |-
    radminpass.php文件是一个用于修改管理员密码的PHP脚本工具
    多出现在新手站长用过这个工具以后忘记删了
    fofa: app="DedeCMS"
  tags: dede,disclosure
  created: 2023/10/29

rules:
  r0:
    request:
      method: GET
      path: /radminpass.php
    expression: response.body.bcontains(b'http://yousite/radminpass.php')
expression: r0()
```

独立文件：[`pocs/2025/2025_dede-cms-radminpass-disclosure-织梦cms-radminpass-php文件暴露.yaml`](../../pocs/2025/2025_dede-cms-radminpass-disclosure-织梦cms-radminpass-php文件暴露.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/disclosure/dede-cms-radminpass-disclosure.yaml
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://github.com/bigblackhat/oFx/blob/main/docs/POCList.md
- https://cloud.tencent.com/developer/article/1903131
- https://www.dedesos.com/study/860.html
- https://github.com/openx-org/BLEN
- https://nvd.nist.gov/vuln/detail/cve-2024-4589
