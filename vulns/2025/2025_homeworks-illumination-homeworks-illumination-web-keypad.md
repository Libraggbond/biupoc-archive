---
title: 'homeworks-illumination: HomeWorks Illumination Web Keypad'
cve: ''
severity: 低危
type: ''
vendor: ''
product: HomeWorks Illumination Web Keypad
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/homeworks-illumination.yaml
biupoc_url: https://poc.biu.life/ti/MblQfSoZVDD2U0ewH510s4txbKxXLp5perFRH_Jj_jg8t8XmzcLHbwwO37dYtKKl4X3my4ygv4h89VvqRJ-yuRTn5lA
references:
- http://cedar.britton.ca/
- http://24.37.24.246/
- http://lutron.leyweg27.nl/
- https://support.lutron.com/us/en/product/homeworks/article/legacy-upgrades/What-is-Homeworks-Illumination
- https://github.com/ping-0day/templates/blob/main/homeworks-illumination-web-keypad.yaml
- https://www.ebay.com/itm/394670649948
- http://www.elanportal.com/supportdocs/catalog/Lutron_HomeWorks_Illuminations.pdf
- https://community.smartthings.com/t/obsolete-i-created-a-lutron-homeworks-integration/114379
- https://assets.lutron.com/a/documents/048840_eng.pdf
- https://obotelectric.com/blog/lighting/faq-upgrading-your-lutron-homeworks-illumination-system-to-qs
---

# homeworks-illumination: HomeWorks Illumination Web Keypad

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MblQfSoZVDD2U0ewH510s4txbKxXLp5perFRH_Jj_jg8t8XmzcLHbwwO37dYtKKl4X3my4ygv4h89VvqRJ-yuRTn5lA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：HomeWorks Illumination Web Keypad
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

HomeWorks Illumination Web Keypad panel was detected.

## PoC

```yaml
id: homeworks-illumination

info:
  name: HomeWorks Illumination Web Keypad
  author: geeknik
  severity: low
  description: HomeWorks Illumination Web Keypad panel was detected.
  reference:
    - https://www.lutron.com
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"HomeWorks Illumination Web Keypad"
  tags: misconfig,iot,homeworks,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "HomeWorks Illumination Web Keypad"
          - "Lutron HomeWorks"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a004630440220259a9f170af44e4844e34f9187a3ad26313c0821d5609dc1bba23c5571e341d7022044d19e3d786e330441dd97682415efb5081a7e6a3d2e55d6fe5ba50223eee7a1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_homeworks-illumination-homeworks-illumination-web-keypad.yaml`](../../pocs/2025/2025_homeworks-illumination-homeworks-illumination-web-keypad.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/homeworks-illumination.yaml
- http://cedar.britton.ca/
- http://24.37.24.246/
- http://lutron.leyweg27.nl/
- https://support.lutron.com/us/en/product/homeworks/article/legacy-upgrades/What-is-Homeworks-Illumination
- https://github.com/ping-0day/templates/blob/main/homeworks-illumination-web-keypad.yaml
- https://www.ebay.com/itm/394670649948
- http://www.elanportal.com/supportdocs/catalog/Lutron_HomeWorks_Illuminations.pdf
- https://community.smartthings.com/t/obsolete-i-created-a-lutron-homeworks-integration/114379
- https://assets.lutron.com/a/documents/048840_eng.pdf
- https://obotelectric.com/blog/lighting/faq-upgrading-your-lutron-homeworks-illumination-system-to-qs
