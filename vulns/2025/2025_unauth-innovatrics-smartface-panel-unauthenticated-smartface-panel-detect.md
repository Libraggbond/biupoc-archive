---
title: 'unauth-innovatrics-smartface-panel: Unauthenticated SmartFace Panel - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: innovatrics smartface panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/innovatrics-smartface-panel.yaml
biupoc_url: https://poc.biu.life/ti/Mzv9W0Vzf2YSDsB4ELGN_Ls9GoETFSX2xTifyeQ0bhaqpSbKdnID26s_sVy2tQlpx86PvRE7CiAdNINoEwdkVfkND0C_wUmJL4Yokc0hzquQI1ho4j4G0EDkO8U
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/unauth-innovatrics-smartface-panel.yaml
- https://cve.imfht.com/poc_detail/878a0005cb2391094cb6a5c1de2f63e1356e5e8b
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://cve.imfht.com/poc_detail/878a0005cb2391094cb6a5c1de2f63e1356e5e8b?lang=en
---

# unauth-innovatrics-smartface-panel: Unauthenticated SmartFace Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mzv9W0Vzf2YSDsB4ELGN_Ls9GoETFSX2xTifyeQ0bhaqpSbKdnID26s_sVy2tQlpx86PvRE7CiAdNINoEwdkVfkND0C_wUmJL4Yokc0hzquQI1ho4j4G0EDkO8U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：innovatrics smartface panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An unauthenticated SmartFace login was detected. The panel, used for facial recognition from video streams, allowed attackers to extract camera connection strings and other sensitive information

## PoC

```yaml
id: unauth-innovatrics-smartface-panel

info:
  name: Unauthenticated SmartFace Panel - Detect
  author: matejsmycka
  severity: medium
  description: |
    An unauthenticated SmartFace login was detected. The panel, used for facial recognition from video streams, allowed attackers to extract camera connection strings and other sensitive information
  reference:
    - https://www.innovatrics.com/face-recognition-solutions/
  metadata:
    max-request: 1
    shodan-query: http.favicon.hash:-1410437493
  tags: panel,smartface,login,detect,vuln

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - "contains_all(body, '<title>Smartface')"
          - "contains(header, 'X-Powered-By: Express')"
          - "status_code == 200"
        condition: and

  - raw:
      - |
        POST /-/graphql HTTP/1.1
        Host: {{Hostname}}
        Content-Type: application/json

        {"query":"query getIsCollectingData {\n  isCollectingData\n}","operationName":"getIsCollectingData","variables":{}}

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains_all(body, 'version', 'isCollectingData')"
        condition: and
        internal: true
# digest: 490a0046304402202939a98ee9fed9c60553ed236082a71c89bac3b5643b4677a0cc1315b139f77d022063395bb95faa96b5d1f5fe901ec924fddfcc15ecdba09c5925175abba9300dfa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-innovatrics-smartface-panel-unauthenticated-smartface-panel-detect.yaml`](../../pocs/2025/2025_unauth-innovatrics-smartface-panel-unauthenticated-smartface-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/innovatrics-smartface-panel.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/unauth-innovatrics-smartface-panel.yaml
- https://cve.imfht.com/poc_detail/878a0005cb2391094cb6a5c1de2f63e1356e5e8b
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://cve.imfht.com/poc_detail/878a0005cb2391094cb6a5c1de2f63e1356e5e8b?lang=en
