---
title: 'retool-postmessage-xss: Retool Self-Hosted - postMessage XSS via Custom Component Collections'
cve: ''
severity: 高危
type: ''
vendor: retool
product: Retool Self-Hosted
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/retool/retool-postmessage-xss.yaml
biupoc_url: https://poc.biu.life/ti/MzE1DjJm041pyEo0AMVUYZ9LGXa2PGPiyvE9gNj1Ar-EBt2s-RzcdNbSd3OcM21A2z-NVFALBW0MHFTFNxyi_OJ9Hbq0zkT6M-r5WySXTCsVxHGhPpc6gi3eFSdZX7Xn94LcHFz4PQ
references:
- https://docs.retool.com/changelog/disclosures/custom-component-xss
- https://cloud.projectdiscovery.io/?template=retool-postmessage-xss
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/24553786240
- https://s4e.io/tools/retool-self-hosted-postmessage-xss-via-custom-component-collections-1204
- https://cve.imfht.com/poc_detail/da9e7ae220339198546485baad7e781df31b439c?lang=en
- https://pentest-tools.com/vulnerabilities-exploits/retool-self-hosted-postmessage-xss-via-custom-component-collections_29203
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://cve.imfht.com/poc_detail/da9e7ae220339198546485baad7e781df31b439c
---

# retool-postmessage-xss: Retool Self-Hosted - postMessage XSS via Custom Component Collections

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MzE1DjJm041pyEo0AMVUYZ9LGXa2PGPiyvE9gNj1Ar-EBt2s-RzcdNbSd3OcM21A2z-NVFALBW0MHFTFNxyi_OJ9Hbq0zkT6M-r5WySXTCsVxHGhPpc6gi3eFSdZX7Xn94LcHFz4PQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Retool Self-Hosted
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

Retool Self-Hosted versions 3.284.0 through 3.284.11 contain a cross-site scripting (XSS) vulnerability in the custom component collections iframe handler. The postMessage event listener in custom-component-collections.html accepts messages from any origin without validation and dynamically imports the received code via data:text/javascript URLs, allowing arbitrary JavaScript execution in the Retool instance origin context.

## PoC

```yaml
id: retool-postmessage-xss

info:
  name: Retool Self-Hosted - postMessage XSS via Custom Component Collections
  author: DhiyaneshDk
  severity: high
  description: |
    Retool Self-Hosted versions 3.284.0 through 3.284.11 contain a cross-site scripting (XSS) vulnerability in the custom component collections iframe handler. The postMessage event listener in custom-component-collections.html accepts messages from any origin without validation and dynamically imports the received code via data:text/javascript URLs, allowing arbitrary JavaScript execution in the Retool instance origin context.
  reference:
    - https://docs.retool.com/releases
    - https://docs.retool.com/changelog/disclosures/custom-component-xss
  metadata:
    max-request: 2
    vendor: retool
    product: retool
    shodan-query: title:"Retool"
    fofa-query: title="Retool"
  tags: retool,xss,postmessage,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/custom-component-collections.html"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Custom Component", "custom-component-collections")'
        condition: and
        internal: true

    extractors:
      - type: regex
        name: js-bundle
        part: body
        group: 1
        regex:
          - '["'']/?(libs/custom-component-collections[^"'']+\.js)["'']'
        internal: true

  - method: GET
    path:
      - "{{BaseURL}}/{{js-bundle}}"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "customComponentCode", "data:text/javascript", "addEventListener(\"message\"")'
        condition: and
# digest: 4a0a004730450220229db5e3c267581dc3fa00456d7b49def7b8f882a4bed0fb625ec4cbf77bb4d4022100e764b2c995b5008a97503eea80aae799a5a3ee2efbd2bb8ec68993c143aa1b01:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_retool-postmessage-xss-retool-self-hosted-postmessage-xss-via-custom-component-collections.yaml`](../../pocs/2026/2026_retool-postmessage-xss-retool-self-hosted-postmessage-xss-via-custom-component-collections.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/retool/retool-postmessage-xss.yaml
- https://docs.retool.com/changelog/disclosures/custom-component-xss
- https://cloud.projectdiscovery.io/?template=retool-postmessage-xss
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/24553786240
- https://s4e.io/tools/retool-self-hosted-postmessage-xss-via-custom-component-collections-1204
- https://cve.imfht.com/poc_detail/da9e7ae220339198546485baad7e781df31b439c?lang=en
- https://pentest-tools.com/vulnerabilities-exploits/retool-self-hosted-postmessage-xss-via-custom-component-collections_29203
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://cve.imfht.com/poc_detail/da9e7ae220339198546485baad7e781df31b439c
