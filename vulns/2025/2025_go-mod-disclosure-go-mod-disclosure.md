---
title: 'go-mod-disclosure: Go.mod Disclosure'
cve: ''
severity: 低危
type: ''
vendor: golang
product: go-mod-disclosure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/go-mod-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/0oWODq9crxry63qLvaYOcxYj2LsUFalyGcJW3lzcEtd2H6rBj4I50nK_wUFnaWQmjArS
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/disclose/diosts/blob/master/go.mod
- https://go.dev/doc/modules/gomod-ref
- https://github.com/golang/mod
- https://vulncheck.com/blog/go-repojacking
- https://www.mend.io/blog/go-modules-vulnerability-disclosure/
- https://github.com/mercedes-benz/disclosure-cli
---

# go-mod-disclosure: Go.mod Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0oWODq9crxry63qLvaYOcxYj2LsUFalyGcJW3lzcEtd2H6rBj4I50nK_wUFnaWQmjArS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：go-mod-disclosure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

go.mod internal file is exposed.

## PoC

```yaml
id: go-mod-disclosure

info:
  name: Go.mod Disclosure
  author: DhiyaneshDk
  severity: low
  description: go.mod internal file is exposed.
  classification:
    cpe: cpe:2.3:a:golang:go:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: golang
    product: go
    shodan-query: html:"go.mod"
  tags: exposure,files,go,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/go.mod"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'module'
          - 'go'
          - 'require ('
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100905dd38067b1e0d7eca52245a0284105dc3551cabe87b74cee3870b73f553284022100dd59b771a4d520faf12f69683384566beac47a6ab253e6b9664c7274b764a3fe:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_go-mod-disclosure-go-mod-disclosure.yaml`](../../pocs/2025/2025_go-mod-disclosure-go-mod-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/go-mod-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/disclose/diosts/blob/master/go.mod
- https://go.dev/doc/modules/gomod-ref
- https://github.com/golang/mod
- https://vulncheck.com/blog/go-repojacking
- https://www.mend.io/blog/go-modules-vulnerability-disclosure/
- https://github.com/mercedes-benz/disclosure-cli
