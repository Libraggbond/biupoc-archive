---
title: 'unauthorized-printer-hp: Unauthorized HP office pro printer'
cve: ''
severity: 高危
type: ''
vendor: hp
product: HP office pro printer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hp/unauthorized-printer-hp.yaml
biupoc_url: https://poc.biu.life/ti/rKR2lManeLbL3sRoTA-E22gfLNctkJrJIREpqNm1NDLm0Q9-vQz1cjhxaJ32g4YZvqS2WwmHyurbikd4pv0Ocwq5CXhL
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hp/unauthorized-printer-hp.yaml
- https://support.hp.com/us-en/document/ish_10321331-10321379-16
- https://h30434.www3.hp.com/t5/LaserJet-Printing/Genuine-HP-Cartridges-coming-up-Unauthorized-Supplies/td-p/6848942
- https://support.hp.com/us-en/document/ish_1771285-1502689-16
- https://www.pcworld.com/article/1656073/these-hp-printers-can-be-upgraded-to-allow-third-party-printer-ink.html
- https://support.hp.com/us-en/document/ish_7569532-7569576-16
- https://printerrefillers.com/solving-the-unauthorized-black-cartridge-error-message-with-hp-cf226a-compatible-cartridges/
---

# unauthorized-printer-hp: Unauthorized HP office pro printer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rKR2lManeLbL3sRoTA-E22gfLNctkJrJIREpqNm1NDLm0Q9-vQz1cjhxaJ32g4YZvqS2WwmHyurbikd4pv0Ocwq5CXhL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：HP office pro printer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

HP office pro printer web access is exposed.

## PoC

```yaml
id: unauthorized-printer-hp

info:
  name: Unauthorized HP office pro printer
  author: pussycat0x,r3naissance
  severity: high
  description: HP office pro printer web access is exposed.
  classification:
    cpe: cpe:2.3:h:hp:officejet_pro_8730_m9l80a:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    vendor: hp
    product: officejet_pro_8730_m9l80a
    shodan-query: http.title:"Hp Officejet pro"
  tags: hp,iot,unauth,misconfig,intrusive,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/hp/device/webAccess/index.htm?content=security"

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - '<title>(HP Officejet Pro([ 0-9A-Za-z]+)|HP Designjet([ 0-9A-Za-z]+).*)<\/title>'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f4f3d043bf799d480335bd622cf4c82150eda8a37711127daf245acf613c0759022100f1edd61b4f0a1ccf5778e0e9baf6f6118d96e427ab7720278a47799e101f7fc3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthorized-printer-hp-unauthorized-hp-office-pro-printer.yaml`](../../pocs/2025/2025_unauthorized-printer-hp-unauthorized-hp-office-pro-printer.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hp/unauthorized-printer-hp.yaml
- https://support.hp.com/us-en/document/ish_10321331-10321379-16
- https://h30434.www3.hp.com/t5/LaserJet-Printing/Genuine-HP-Cartridges-coming-up-Unauthorized-Supplies/td-p/6848942
- https://support.hp.com/us-en/document/ish_1771285-1502689-16
- https://www.pcworld.com/article/1656073/these-hp-printers-can-be-upgraded-to-allow-third-party-printer-ink.html
- https://support.hp.com/us-en/document/ish_7569532-7569576-16
- https://printerrefillers.com/solving-the-unauthorized-black-cartridge-error-message-with-hp-cf226a-compatible-cartridges/
