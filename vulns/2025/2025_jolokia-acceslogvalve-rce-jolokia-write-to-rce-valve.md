---
title: 'jolokia-acceslogvalve-rce: Jolokia write to RCE valve'
cve: ''
severity: 高危
type: ''
vendor: ''
product: jolokia
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/jolokia/jolokia-acceslogvalve-rce.yaml
biupoc_url: https://poc.biu.life/ti/VurJpXhiQV7MabM1-WMedeWJh1Go_q1VCcALHf2-gXqkFEW3Biatj7bcSN_t_0BeXQCPeCFgZOQL7iJAfLP17EN6XQo9
references:
- https://github.com/laluka/jolokia-exploitation-toolkit/blob/main/exploits/file-write-to-rce-valve.md
- https://github.com/laluka/jolokia-exploitation-toolkit
- https://pentest-tools.com/vulnerabilities-exploits/jolokia-file-write-to-rce-jfr_26028
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.2
- https://hashnode.com/posts/from-tomcat-jmx-proxy-to-rce-via-accesslogvalve-injection/69de6e9a91716f3cfb565f07
- https://hackt.us/from-tomcat-jmx-proxy-to-rce-via-accesslogvalve-injection
- https://github.com/therealcoiffeur/therealcoiffeur.github.io/blob/master/tools/Jolokia/rce_1.7.1.py
---

# jolokia-acceslogvalve-rce: Jolokia write to RCE valve

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VurJpXhiQV7MabM1-WMedeWJh1Go_q1VCcALHf2-gXqkFEW3Biatj7bcSN_t_0BeXQCPeCFgZOQL7iJAfLP17EN6XQo9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：jolokia
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

RCE in Jolokia < 1.7.1 using AccesLogValve

## PoC

```yaml
id: jolokia-acceslogvalve-rce

info:
  name: Jolokia write to RCE valve
  author: pathtaga
  severity: critical
  description: RCE in Jolokia < 1.7.1 using AccesLogValve
  tags: jolokia,rce,vuln
  reference:
    - https://github.com/laluka/jolokia-exploitation-toolkit
    - https://therealcoiffeur.github.io/c11011

http:
  - method: GET
    path:
      - "{{BaseURL}}/jolokia/list"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        part: body
        words:
          - "\"host=localhost,name=AccessLogValve,type=Valve\""
# digest: 4a0a004730450221009b01a9f238075fe1ecbea57bb185a7a84605840acbc6bf34695b86dbed7c91db022065a20421ef4b689ea8bc3ccbde1f4a9d36ffe4d72976da670bb195321145e680:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jolokia-acceslogvalve-rce-jolokia-write-to-rce-valve.yaml`](../../pocs/2025/2025_jolokia-acceslogvalve-rce-jolokia-write-to-rce-valve.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/jolokia/jolokia-acceslogvalve-rce.yaml
- https://github.com/laluka/jolokia-exploitation-toolkit/blob/main/exploits/file-write-to-rce-valve.md
- https://github.com/laluka/jolokia-exploitation-toolkit
- https://pentest-tools.com/vulnerabilities-exploits/jolokia-file-write-to-rce-jfr_26028
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.2
- https://hashnode.com/posts/from-tomcat-jmx-proxy-to-rce-via-accesslogvalve-injection/69de6e9a91716f3cfb565f07
- https://hackt.us/from-tomcat-jmx-proxy-to-rce-via-accesslogvalve-injection
- https://github.com/therealcoiffeur/therealcoiffeur.github.io/blob/master/tools/Jolokia/rce_1.7.1.py
