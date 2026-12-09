---
title: 'solr-admin-query: Solr Admin Query Page'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Solr
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/solr-admin-query.yaml
biupoc_url: https://poc.biu.life/ti/-a2xXLj9wHMZoNLi7V8M7au4gfaoa-AV_wnqJCcf3GH-yly708MbjbCRgfYYWDLQVfdgEKBessgs
references:
- https://solr.apache.org/guide/solr/latest/query-guide/query-screen.html
- https://solr.apache.org/guide/solr/latest/getting-started/solr-admin-ui.html
- https://blog.kiprosh.com/solr-query-language-and-testing-search-results-using-solr-admin-page/
- https://2022.training.plone.org/solr/solr-gui.html
- https://solr.apache.org/guide/solr/latest/query-guide/standard-query-parser.html
- https://stackoverflow.com/questions/77596121/how-can-i-do-a-simple-query-to-solr
- https://yonik.com/solr/query-syntax/
- https://solr.apache.org/guide/solr/latest/query-guide/common-query-parameters.html
- https://issues.apache.org/jira/browse/SOLR-3820
- https://solr-replica.sparefoot.com/
---

# solr-admin-query: Solr Admin Query Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-a2xXLj9wHMZoNLi7V8M7au4gfaoa-AV_wnqJCcf3GH-yly708MbjbCRgfYYWDLQVfdgEKBessgs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Solr
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

app="APACHE-Solr"

## PoC

```yaml
id: solr-admin-query

info:
  name: Solr Admin Query Page
  author: dhiyaneshDK
  severity: high
  description: |
    app="APACHE-Solr"
  reference: 
    - https://www.exploit-db.com/ghdb/5856

rules:
    r0:
        request:
            method: GET
            path: /admin/
        expression: response.status == 200 && response.body.bcontains(b'<title>Solr admin page</title>')
    r1:
        request:
            method: GET
            path: /solr/admin/
        expression: response.status == 200 && response.body.bcontains(b'<title>Solr admin page</title>')
expression: r0() && r1()
```

独立文件：[`pocs/2025/2025_solr-admin-query-solr-admin-query-page.yaml`](../../pocs/2025/2025_solr-admin-query-solr-admin-query-page.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/solr-admin-query.yaml
- https://solr.apache.org/guide/solr/latest/query-guide/query-screen.html
- https://solr.apache.org/guide/solr/latest/getting-started/solr-admin-ui.html
- https://blog.kiprosh.com/solr-query-language-and-testing-search-results-using-solr-admin-page/
- https://2022.training.plone.org/solr/solr-gui.html
- https://solr.apache.org/guide/solr/latest/query-guide/standard-query-parser.html
- https://stackoverflow.com/questions/77596121/how-can-i-do-a-simple-query-to-solr
- https://yonik.com/solr/query-syntax/
- https://solr.apache.org/guide/solr/latest/query-guide/common-query-parameters.html
- https://issues.apache.org/jira/browse/SOLR-3820
- https://solr-replica.sparefoot.com/
