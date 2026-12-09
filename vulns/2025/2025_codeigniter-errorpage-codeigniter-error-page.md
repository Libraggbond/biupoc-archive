---
title: 'codeigniter-errorpage: CodeIgniter - Error Page'
cve: ''
severity: 低危
type: ''
vendor: codeigniter
product: CodeIgniter
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/codeigniter-errorpage.yaml
biupoc_url: https://poc.biu.life/ti/_b_wNA2HZJ5HMNScD6BzWSUJXblIrU1B-etdKrg68Jq8hSqBJMNc9Sq52prq5KaejUKJ6Gn_Rwh70IjBGDU
references:
- https://codeigniter.com/user_guide/general/errors.html
- https://stackoverflow.com/questions/76950803/how-to-add-a-custom-500-error-page-in-codeigniter-4
- https://forum.codeigniter.com/thread-81235.html
- https://davidsimpson.me/2016/09/27/custom-error-pages-in-codeingniter/
- https://www.codeigniter.com/userguide3/general/errors.html
- https://lucidar.me/en/codeigniter-3-1-9/how-to-create-a-custom-404-error-page-with-code-ignitor/
- https://www.geeksforgeeks.org/php/how-to-create-custom-404-page-in-codeigniter/
- https://www.cloudways.com/blog/custom-codeigniter-404-not-found-page/
---

# codeigniter-errorpage: CodeIgniter - Error Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_b_wNA2HZJ5HMNScD6BzWSUJXblIrU1B-etdKrg68Jq8hSqBJMNc9Sq52prq5KaejUKJ6Gn_Rwh70IjBGDU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：CodeIgniter
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

CodeIgniter error debug are enabled.

## PoC

```yaml
id: codeigniter-errorpage

info:
  name: CodeIgniter - Error Page
  author: j4vaovo
  severity: low
  description: CodeIgniter error debug are enabled.
  classification:
    cpe: cpe:2.3:a:codeigniter:codeigniter:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: codeigniter
    product: codeigniter
    shodan-query: title:"Error" html:"CodeIgniter"
    fofa-query: title="ErrorException"
  tags: codeigniter,misconfig,error,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Error</title>"
          - "<title>ErrorException</title>"
          - "<title>Database Error</title>"
        condition: or

      - type: word
        part: body
        words:
          - "CodeIgniter"
        case-insensitive: true

      - type: status
        status:
          - 200
          - 500
        condition: or
# digest: 4a0a00473045022100a73d51c1847c21eff491c6f132959656b436a4432cf05754c965f0dd12e22fe702206e87810e8078d067093a86ee30cb225f4ccf3204eefaea3909eccb01bcb10812:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_codeigniter-errorpage-codeigniter-error-page.yaml`](../../pocs/2025/2025_codeigniter-errorpage-codeigniter-error-page.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/codeigniter-errorpage.yaml
- https://codeigniter.com/user_guide/general/errors.html
- https://stackoverflow.com/questions/76950803/how-to-add-a-custom-500-error-page-in-codeigniter-4
- https://forum.codeigniter.com/thread-81235.html
- https://davidsimpson.me/2016/09/27/custom-error-pages-in-codeingniter/
- https://www.codeigniter.com/userguide3/general/errors.html
- https://lucidar.me/en/codeigniter-3-1-9/how-to-create-a-custom-404-error-page-with-code-ignitor/
- https://www.geeksforgeeks.org/php/how-to-create-custom-404-page-in-codeigniter/
- https://www.cloudways.com/blog/custom-codeigniter-404-not-found-page/
