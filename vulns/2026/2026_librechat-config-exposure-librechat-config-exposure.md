---
title: 'librechat-config-exposure: librechat - Config Exposure'
cve: ''
severity: 低危
type: ''
vendor: librechat
product: librechat-config-exposure
published: '2026-06-17'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/librechat-config-exposure.yaml
biupoc_url: https://poc.biu.life/ti/WbbC-dtmm-7QLLzdptB3wCCAORe4ObdOv5qe988shHuSmF0qWSXCCb4mcYoJaIJgZFZ3NPFMhZ6PKy_qEDcF
references: []
---

# librechat-config-exposure: librechat - Config Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WbbC-dtmm-7QLLzdptB3wCCAORe4ObdOv5qe988shHuSmF0qWSXCCb4mcYoJaIJgZFZ3NPFMhZ6PKy_qEDcF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：librechat-config-exposure
- **收录日期**：2026-06-17
- **PoC 状态**：Public

## 描述

Detected the `/api/config` endpoint of the LibreChat web application was publicly accessible, potentially exposing internal configuration details.

## PoC

```yaml
id: librechat-config-exposure

info:
  name: librechat - Config Exposure
  author: icarot
  severity: low
  description: |
    Detected the `/api/config` endpoint of the LibreChat web application was publicly accessible, potentially exposing internal configuration details.
  classification:
    cpe: cpe:2.3:a:librechat:librechat:-:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: librechat
    product: librechat
    shodan-query: title:"librechat"
  tags: librechat,config,exposure

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/config"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'LibreChat'
          - 'serverDomain'
          - 'registrationEnabled'
          - 'passwordResetEnabled'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f2270bd4291d977af75794138156fc1cb4983064f1038138df224b0d16293e2e022100c84e7a17f0e906f3455f1069a49716b9a75b62c3fbfea52998edc0d5bd4fac6c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_librechat-config-exposure-librechat-config-exposure.yaml`](../../pocs/2026/2026_librechat-config-exposure-librechat-config-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/librechat-config-exposure.yaml
- 无
