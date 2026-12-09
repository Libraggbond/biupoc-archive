---
title: 'polycom-hdx-web-exposure: Polycom HDX - Web Interface Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Polycom HDX
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/polycom-hdx-web-exposure.yaml
biupoc_url: https://poc.biu.life/ti/Jckdc3y0ffXovw06Q-y0ZpK4nc9ubnwiWMukeIpl-FS0k6rj1OGA2wqvtPonSjrcyHYptDkg-EfEXvkuOOii5SAwxHuGBRreVUFAWwY
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/polycom-hdx-web-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/polycom-hdx-web-interface-exposure_28697
- https://cve.imfht.com/poc_detail/6c7f7cc6bedd38308cf626b5b3f125af4fd4f476?lang=en
- https://staaldraad.github.io/2017/11/12/polycom-hdx-rce/
- https://vigilance.fr/vulnerability/Polycom-HDX-two-vulnerabilities-20608
- https://www.tenable.com/plugins/nessus/70068
- https://nvd.nist.gov/vuln/detail/CVE-2025-34093
---

# polycom-hdx-web-exposure: Polycom HDX - Web Interface Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Jckdc3y0ffXovw06Q-y0ZpK4nc9ubnwiWMukeIpl-FS0k6rj1OGA2wqvtPonSjrcyHYptDkg-EfEXvkuOOii5SAwxHuGBRreVUFAWwY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Polycom HDX
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detecetd Polycom HDX video conferencing system web interface, potentially allowing unauthorized access to device configuration and video calls.

## PoC

```yaml
id: polycom-hdx-web-exposure

info:
  name: Polycom HDX - Web Interface Exposure
  author: 0x_Akoko
  severity: low
  description: |
    Detecetd Polycom HDX video conferencing system web interface, potentially allowing unauthorized access to device configuration and video calls.
  reference:
    - https://www.polycom.com/products-services/hd-telepresence-video-conferencing.html
    - https://support.polycom.com/content/support/north-america/usa/en/support/video.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N
    cvss-score: 6.5
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Polycom HDX"
    fofa-query: title="Polycom" && body="HDX"
  tags: polycom,hdx,iot,exposure,video-conferencing,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(body, "Polycom", "u_keepalive.htm", "u_status.xml")'
        condition: and
# digest: 4b0a00483046022100ed53135d22ab4209750fdc291869b0bb216316fea6b751fe1cd2c8fb0998b865022100c371f1ddd7ee3a712a19cb50d6630ef7853e314f1c6887d9cc8ea897544a7929:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_polycom-hdx-web-exposure-polycom-hdx-web-interface-exposure.yaml`](../../pocs/2026/2026_polycom-hdx-web-exposure-polycom-hdx-web-interface-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/polycom-hdx-web-exposure.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/polycom-hdx-web-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/polycom-hdx-web-interface-exposure_28697
- https://cve.imfht.com/poc_detail/6c7f7cc6bedd38308cf626b5b3f125af4fd4f476?lang=en
- https://staaldraad.github.io/2017/11/12/polycom-hdx-rce/
- https://vigilance.fr/vulnerability/Polycom-HDX-two-vulnerabilities-20608
- https://www.tenable.com/plugins/nessus/70068
- https://nvd.nist.gov/vuln/detail/CVE-2025-34093
