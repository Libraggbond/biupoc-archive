---
title: 'eslint-ignore-exposure: Eslint Ignore File Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: eslint
published: '2025-12-12'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/eslint-ignore-exposure.yaml
biupoc_url: https://poc.biu.life/ti/NGH39Yz-FpaHiuFzVJvwnD-PHflGCgtLyT4Ggxrriuu4QHiq1rdldAtB5eAo3lmlsBvMZWaJ3n4cIZBuXfBy
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/eslint-ignore-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20088844947
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
- https://cve.imfht.com/poc_detail/d1d2ac66e364b1a08ae2ca451d0c956afa30fa8d
---

# eslint-ignore-exposure: Eslint Ignore File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NGH39Yz-FpaHiuFzVJvwnD-PHflGCgtLyT4Ggxrriuu4QHiq1rdldAtB5eAo3lmlsBvMZWaJ3n4cIZBuXfBy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：eslint
- **收录日期**：2025-12-12
- **PoC 状态**：Public

## 描述

Eslint Ignore File was exposed.

## PoC

```yaml
id: eslint-ignore-exposure

info:
  name: Eslint Ignore File Exposure
  author: DhiyaneshDk
  severity: low
  description: |
    Eslint Ignore File was exposed.
  reference:
    - https://eslint.org/docs/latest/use/configure/ignore
  metadata:
    max-request: 1
    shodan-query: html:"eslintignore"
  tags: eslintignore,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.eslintignore"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'xtscancodes.js'

      - type: word
        part: content_type
        words:
          - "application/octet-stream"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100fb6264d9a29d876aa4b6d05a750ea9632e2c9aa1993317f983a965a01d3b1805022100fc8ab7111eda8f549230a9e21624a16061ae2d3535cb8065f29372bfcd4346db:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eslint-ignore-exposure-eslint-ignore-file-exposure.yaml`](../../pocs/2025/2025_eslint-ignore-exposure-eslint-ignore-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/eslint-ignore-exposure.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/eslint-ignore-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20088844947
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
- https://cve.imfht.com/poc_detail/d1d2ac66e364b1a08ae2ca451d0c956afa30fa8d
