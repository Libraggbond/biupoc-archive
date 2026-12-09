---
title: 'editor-exposure: Editor Configuration File - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: editor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/editor-exposure.yaml
biupoc_url: https://poc.biu.life/ti/dk_R5EKpkE2ZpHN_QkdC8TEyOswq-8Y1yCyhiby5UQyiBvjNvAUzObN4JlfTX3LlHOTvnJuycwaIXn7e1ovrxuRnHly_buC4
references:
- https://github.com/projectdiscovery/nuclei-templates/issues/8669
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/editor-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates
---

# editor-exposure: Editor Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dk_R5EKpkE2ZpHN_QkdC8TEyOswq-8Y1yCyhiby5UQyiBvjNvAUzObN4JlfTX3LlHOTvnJuycwaIXn7e1ovrxuRnHly_buC4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：editor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Editor configuration file was detected.

## PoC

```yaml
id: editor-exposure

info:
  name: Editor Configuration File - Detect
  author: DhiyaneshDk,daffainfo
  severity: low
  description: Editor configuration file was detected.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"editorconfig"
  tags: config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.editorconfig"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "= true"
          - "indent_style"
        condition: and

      - type: word
        part: header
        words:
          - "application/json"
          - "text/html"
        negative: true
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022004397cbe61dc089cba520a670afe7777ddcdc97ef2fa38dbfdfe5ff9cae6d012022100a0fc42274bd5df6ec4ba2283b56fcf0eea469f73ebd6aa6c9fc9a023ad62ae57:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_editor-exposure-editor-configuration-file-detect.yaml`](../../pocs/2025/2025_editor-exposure-editor-configuration-file-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/issues/8669
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/editor-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates
