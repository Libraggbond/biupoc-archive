---
title: 'roundcube-webmail: Roundcube webmail'
cve: ''
severity: 低危
type: ''
vendor: ''
product: roundcube-webmail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/roundcube-webmail.yaml
biupoc_url: https://poc.biu.life/ti/U8JCJ9lpn8rXBPDjSUet69WsDr2RWUzBCaWnOQh_clrlLLLTZZiPyWWsQg40owwe
references:
- https://roundcube.net/
- https://roundcube.net/download/
- https://roundcube.net/about/
- https://roundcube.net/contact/
- https://docs.roundcube.net/
- https://roundcube-webmail.en.softonic.com/
- https://github.com/roundcube/roundcubemail
- https://emailmg.ipage.com/roundcube/
- https://mail.imdea.org/
- https://roundcube.serversure.net/
---

# roundcube-webmail: Roundcube webmail

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U8JCJ9lpn8rXBPDjSUet69WsDr2RWUzBCaWnOQh_clrlLLLTZZiPyWWsQg40owwe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：roundcube-webmail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Roundcube webmail was detected.shodan: http.component:"RoundCube"

## PoC

```yaml
id: roundcube-webmail

info:
  name: Roundcube webmail
  author: ritikchaddha
  severity: info
  description: |-
    Roundcube webmail was detected.
    shodan: http.component:"RoundCube"
  tags: roundcube,portal,tech
  created: 2025/06/16

rules:
  r0:
    request:
      method: GET
      path: /webmail/
    expression: |
      response.status == 200 &&
      response.body.ibcontains(b'<title>Roundcube Webmail') &&
      response.body.bcontains(b'"rcversion":')
    extractors:
      - type: regex
        extractor:
          ext1: '"\"rcversion\":(?P<webmail>[0-9]{5}),".bsubmatch(response.body)'
          webmail: ext1["webmail"]
expression: r0()
```

独立文件：[`pocs/2025/2025_roundcube-webmail-roundcube-webmail.yaml`](../../pocs/2025/2025_roundcube-webmail-roundcube-webmail.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/roundcube-webmail.yaml
- https://roundcube.net/
- https://roundcube.net/download/
- https://roundcube.net/about/
- https://roundcube.net/contact/
- https://docs.roundcube.net/
- https://roundcube-webmail.en.softonic.com/
- https://github.com/roundcube/roundcubemail
- https://emailmg.ipage.com/roundcube/
- https://mail.imdea.org/
- https://roundcube.serversure.net/
