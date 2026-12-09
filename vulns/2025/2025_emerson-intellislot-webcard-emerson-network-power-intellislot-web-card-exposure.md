---
title: 'emerson-intellislot-webcard: Emerson Network Power IntelliSlot Web Card - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Emerson Intellislot Webcard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/emerson-intellislot-webcard.yaml
biupoc_url: https://poc.biu.life/ti/wlDeXzBikUK2dZXeQUuyj4qy55akk0uWlxzix7QXMSgSP5NFU-cRlc_MqPNWi3GHMCruw-ZhR_H2xm4S7W6YvteMMFbNujcG9wn34GSyMDXAV93EbgQAANZ8vDj6o1NQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/emerson-network-power-intellislot-web-card-exposure_27059
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/emerson-power-panel.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2018-12922
- https://github.com/advisories/GHSA-4wpj-2gqj-72c8
- https://www.vertiv.com/en-us/support/software-download/monitoring/liebert-intellislot-communications-interface-cards/
- http://cdn.cnetcontent.com/b2/20/b220d18d-6b88-460e-a978-8a8adfd80ddd.pdf
- https://popo.jpl.nasa.gov/pub/docs/Liebert/SL-52615.pdf
- https://emerson.manymanuals.com/hardware/liebert-intellislot-is-webcard/user-manual-29358
---

# emerson-intellislot-webcard: Emerson Network Power IntelliSlot Web Card - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wlDeXzBikUK2dZXeQUuyj4qy55akk0uWlxzix7QXMSgSP5NFU-cRlc_MqPNWi3GHMCruw-ZhR_H2xm4S7W6YvteMMFbNujcG9wn34GSyMDXAV93EbgQAANZ8vDj6o1NQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Emerson Intellislot Webcard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Emerson IntelliSlot Web Card interface panel was discovered. This web interface provides remote monitoring and management capabilities for Emerson Network Power devices. Unauthorized access to this interface could potentially allow attackers to view sensitive information or control critical infrastructure equipment. Proper authentication and access controls should be implemented to secure this interface.

## PoC

```yaml
id: emerson-intellislot-webcard

info:
  name: Emerson Network Power IntelliSlot Web Card - Exposure
  author: Th3l0newolf
  severity: medium
  description: |
    Emerson IntelliSlot Web Card interface panel was discovered. This web interface provides remote monitoring and management capabilities for Emerson Network Power devices. Unauthorized access to this interface could potentially allow attackers to view sensitive information or control critical infrastructure equipment. Proper authentication and access controls should be implemented to secure this interface.
  reference:
    - https://www.vertiv.com
  metadata:
    verified: true
    max-request: 1
    shodan-query: 'http.title:"Emerson Network Power IntelliSlot Web Card"'
  tags: emerson,intellislot,iot,misconfig,exposure,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Emerson Network Power IntelliSlot Web Card</title>"

      - type: status
        status:
          - 200
# digest: 490a0046304402204ff52a12bfc87d5a6413359fc55821da29dc041eab2092dd4ce969845883f90d02204dedfdb41134965e7d42b5d9f13616d58380d9fa9153586c3b01114cba67ad75:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_emerson-intellislot-webcard-emerson-network-power-intellislot-web-card-exposure.yaml`](../../pocs/2025/2025_emerson-intellislot-webcard-emerson-network-power-intellislot-web-card-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/emerson-intellislot-webcard.yaml
- https://pentest-tools.com/vulnerabilities-exploits/emerson-network-power-intellislot-web-card-exposure_27059
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/emerson-power-panel.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2018-12922
- https://github.com/advisories/GHSA-4wpj-2gqj-72c8
- https://www.vertiv.com/en-us/support/software-download/monitoring/liebert-intellislot-communications-interface-cards/
- http://cdn.cnetcontent.com/b2/20/b220d18d-6b88-460e-a978-8a8adfd80ddd.pdf
- https://popo.jpl.nasa.gov/pub/docs/Liebert/SL-52615.pdf
- https://emerson.manymanuals.com/hardware/liebert-intellislot-is-webcard/user-manual-29358
