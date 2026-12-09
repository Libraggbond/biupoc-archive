---
title: 'baget-exposure: BaGet - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: BaGet
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/baget-exposure.yaml
biupoc_url: https://poc.biu.life/ti/zTYZ1fc6NPY2MkKY7MkxLKec-4eRDam8ht_JYmYPE-Hktrz-TTkrfSzk5IjxVZ8s5kEi
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/baget-exposure.yaml
- https://cloud.projectdiscovery.io/?template=baget-exposure
- https://s4e.io/tools/baget-exposure-detection-scanner
- https://loic-sharma.github.io/BaGet/
- https://cve.imfht.com/poc_detail/4b33c27562dc7907de6559124a4f041412ae6be9?lang=en
---

# baget-exposure: BaGet - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zTYZ1fc6NPY2MkKY7MkxLKec-4eRDam8ht_JYmYPE-Hktrz-TTkrfSzk5IjxVZ8s5kEi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：BaGet
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

BaGet Package Manager is being exposed.

## PoC

```yaml
id: baget-exposure

info:
  name: BaGet - Exposure
  author: DhiyaneshDk
  severity: medium
  description: |
    BaGet Package Manager is being exposed.
  reference:
    - https://loic-sharma.github.io/BaGet/
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"BaGet"
  tags: misconfig,glitchtip

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'content="BaGet"'
          - 'BaGet.Web'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d9e83771938701a2ad93222cd7067ba295b77f559b411881e8ea0e22366b992a02203356b28fcc43687d9e19e964141f928d51fe5ffd1d6170d5d475d0caf63db709:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_baget-exposure-baget-exposure.yaml`](../../pocs/2026/2026_baget-exposure-baget-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/baget-exposure.yaml
- https://cloud.projectdiscovery.io/?template=baget-exposure
- https://s4e.io/tools/baget-exposure-detection-scanner
- https://loic-sharma.github.io/BaGet/
- https://cve.imfht.com/poc_detail/4b33c27562dc7907de6559124a4f041412ae6be9?lang=en
