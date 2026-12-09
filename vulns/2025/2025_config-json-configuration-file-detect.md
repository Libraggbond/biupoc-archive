---
title: 'config-json: Configuration File - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: config-json
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-json.yaml
biupoc_url: https://poc.biu.life/ti/CrLgUBoaEUKpVMhmqeurHinPBZBOnMYt1npDkBubs9v_MImx7N-RC5WeKA35vH1xjv-of4iYjUpiVhqY
references:
- https://www.scribd.com/document/750003702/nykaa
---

# config-json: Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CrLgUBoaEUKpVMhmqeurHinPBZBOnMYt1npDkBubs9v_MImx7N-RC5WeKA35vH1xjv-of4iYjUpiVhqY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：config-json
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Multiple configuration files were detected.

## PoC

```yaml
id: config-json

info:
  name: Configuration File - Detect
  author: geeknik
  severity: medium
  description: Multiple configuration files were detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 4
    github-query: filename:config.json
  tags: config,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config/default.json"
      - "{{BaseURL}}/config.json"
      - "{{BaseURL}}/config/config.json"
      - "{{BaseURL}}/credentials/config.json"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"api_keys":'
          - '"aws":'
          - '"server":'
          - '"users":'
          - '"password":'
          - '"user"'
          - '"path":'
        condition: or

      - type: word
        part: content_type
        words:
          - "text/html"
          - "text/javascript"
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022068e0abaa65b733cc45599ff5dbeeb95002afe718061ad4e6d5cc78eeb45216070221008aa5a4294adf5f7e123cf804faae5a64c34ea0ae8dafa113dcc44c876cfa7abf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_config-json-configuration-file-detect.yaml`](../../pocs/2025/2025_config-json-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-json.yaml
- https://www.scribd.com/document/750003702/nykaa
