---
title: 'appspec-yml-disclosure: Appspec YML/YAML - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Appspec YML/YAML
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/appspec-yml-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/T1j3K6ziGrpdVyefMSj41CYfneStBhC2LH71YPk5u3m-qZf6pQvozx2zHZ8C1RrOtJhsrSfRxni8W0SnM5LUEWTI51ew
references:
- https://www.akto.io/test/appspec-yml-disclosure
- https://www.tenable.com/plugins/was/115126
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/appspec-yml-disclosure-1.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/appspec-yml-disclosure-2.yaml
- https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file.html
- https://towardsaws.com/anatomy-of-the-appspec-file-abadf06186ef
---

# appspec-yml-disclosure: Appspec YML/YAML - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T1j3K6ziGrpdVyefMSj41CYfneStBhC2LH71YPk5u3m-qZf6pQvozx2zHZ8C1RrOtJhsrSfRxni8W0SnM5LUEWTI51ew) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Appspec YML/YAML
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Appspec YML and YAML files are susceptible to information disclosure.

## PoC

```yaml
id: appspec-yml-disclosure

info:
  name: Appspec YML/YAML - Detect
  author: dhiyaneshDk
  severity: medium
  description: Appspec YML and YAML files are susceptible to information disclosure.
  reference:
    - https://github.com/detectify/ugly-duckling/blob/master/modules/crowdsourced/appsec-yml-disclosure.json
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 2
  tags: exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/appspec.yml"
      - "{{BaseURL}}/appspec.yaml"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "version:"
          - "os:"
          - "files:"
        part: body
        condition: and

      - type: word
        part: header
        words:
          - "text/html"
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022070202f1c1cc0354db60a0e53722e22ed46b324d722917ab8203752a2228d80ba022100bec2a76bcbbf9277d6dfedf6013668e0794655892ce95b8f1878eae40f46de1e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_appspec-yml-disclosure-appspec-yml-yaml-detect.yaml`](../../pocs/2025/2025_appspec-yml-disclosure-appspec-yml-yaml-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/appspec-yml-disclosure.yaml
- https://www.akto.io/test/appspec-yml-disclosure
- https://www.tenable.com/plugins/was/115126
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/appspec-yml-disclosure-1.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/appspec-yml-disclosure-2.yaml
- https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file.html
- https://towardsaws.com/anatomy-of-the-appspec-file-abadf06186ef
