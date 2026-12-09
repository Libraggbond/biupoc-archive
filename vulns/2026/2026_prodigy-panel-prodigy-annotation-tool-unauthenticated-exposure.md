---
title: 'prodigy-panel: Prodigy Annotation Tool - Unauthenticated Exposure'
cve: ''
severity: 中危
type: ''
vendor: explosion
product: Prodigy Annotation Tool
published: '2026-07-31'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/prodigy-panel.yaml
biupoc_url: https://poc.biu.life/ti/glPWNrTvpAcSAP8rY1JhZzDMvU0xHaOfOqyPONqY6DaeFvWP0dW2Ieww-cmicUHdXqUSZnLWltDCDQTFKCg3ZvQ1IlsTCBFYgkfIN05kTul2KtME
references:
- https://pentest-tools.com/vulnerabilities-exploits/prodigy-annotation-tool-unauthenticated-exposure_29469
- https://s4e.io/tools/prodigy-annotation-tool-unauthenticated-exposure-6838
---

# prodigy-panel: Prodigy Annotation Tool - Unauthenticated Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/glPWNrTvpAcSAP8rY1JhZzDMvU0xHaOfOqyPONqY6DaeFvWP0dW2Ieww-cmicUHdXqUSZnLWltDCDQTFKCg3ZvQ1IlsTCBFYgkfIN05kTul2KtME) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Prodigy Annotation Tool
- **收录日期**：2026-07-31
- **PoC 状态**：Public

## 描述

Prodigy, a commercial scriptable annotation tool by Explosion AI used to label training data for machine learning and NLP models, was detected. Its local web server (default port 8080, built on uvicorn/FastAPI) ships with no built-in authentication or user accounts by default and is designed to run on localhost or a trusted network. The annotation UI was found directly reachable to unauthenticated visitors.

## PoC

```yaml
id: prodigy-panel

info:
  name: Prodigy Annotation Tool - Unauthenticated Exposure
  author: rxerium
  severity: medium
  description: |
    Prodigy, a commercial scriptable annotation tool by Explosion AI used to label training data for machine learning and NLP models, was detected. Its local web server (default port 8080, built on uvicorn/FastAPI) ships with no built-in authentication or user accounts by default and is designed to run on localhost or a trusted network. The annotation UI was found directly reachable to unauthenticated visitors.
  reference:
    - https://prodi.gy
    - https://prodi.gy/docs
  metadata:
    verified: true
    max-request: 1
    vendor: explosion
    product: prodigy
    shodan-query: 'http.title:"Prodigy" http.favicon.hash:-953245195'
  tags: panel,prodigy,ai,data-annotation,misconfig,exposure,detect,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Prodigy</title>"
          - 'id="root"'
          - 'src="bundle.js"'
        condition: and

      - type: word
        part: header
        words:
          - "uvicorn"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fe2569e530d905a8e6c5ac4b147fb11717971628c802c14af2cc40d2f5722be802203c4c802cb9e63cbcdd18844c75ec077b56437ada50de7dd47f7dc5d6de4126ec:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_prodigy-panel-prodigy-annotation-tool-unauthenticated-exposure.yaml`](../../pocs/2026/2026_prodigy-panel-prodigy-annotation-tool-unauthenticated-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/prodigy-panel.yaml
- https://pentest-tools.com/vulnerabilities-exploits/prodigy-annotation-tool-unauthenticated-exposure_29469
- https://s4e.io/tools/prodigy-annotation-tool-unauthenticated-exposure-6838
