---
title: 'unauthorized-hp-printer: Unauthorized HP Printer'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Unauthorized HP Printer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hp/unauthorized-hp-printer.yaml
biupoc_url: https://poc.biu.life/ti/njYcqmKPeOxDpBlZZz0RATXdTjj-0CUdyi1vqDhhtkjuTlDcJGTvLui1YUd2x7RTAoxtGI_CCr_4ZhA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthorized-hp-printer.yaml
- https://support.hp.com/hr-en/document/ish_10300935-10300960-16
- https://h30434.www3.hp.com/t5/LaserJet-Printing/Genuine-HP-Cartridges-coming-up-Unauthorized-Supplies/td-p/6848942
- https://www.reddit.com/r/fuckHPprinters/comments/1lhqlct/hp_printer_blocked_me_from_printing_because_of_an/
- https://www.youtube.com/watch?v=nk0qAyZiRbA
- https://www.tonergiant.co.uk/blog/2017/02/how-to-fix-hp-cartridges-locked-to-another-printer/
- https://printerrefillers.com/solving-the-unauthorized-black-cartridge-error-message-with-hp-cf226a-compatible-cartridges/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.1
---

# unauthorized-hp-printer: Unauthorized HP Printer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/njYcqmKPeOxDpBlZZz0RATXdTjj-0CUdyi1vqDhhtkjuTlDcJGTvLui1YUd2x7RTAoxtGI_CCr_4ZhA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Unauthorized HP Printer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

HP Printer is exposed.

## PoC

```yaml
id: unauthorized-hp-printer

info:
  name: Unauthorized HP Printer
  author: pussycat0x
  severity: high
  description: HP Printer is exposed.
  metadata:
    max-request: 1
  tags: hp,iot,unauth,misconfig,intrusive,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/SSI/Auth/ip_snmp.htm"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "HP"
          - "<h1>SNMP</h1>"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022067077f41bb43a578e7c3310d15cac3ed60f7e295ad9a9d576bf3e1db7733a727022100d0edc28d35b98a6ed60ecd2115182fde94cabe3af14c48c42797ad5253a3acc8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthorized-hp-printer-unauthorized-hp-printer.yaml`](../../pocs/2025/2025_unauthorized-hp-printer-unauthorized-hp-printer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hp/unauthorized-hp-printer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthorized-hp-printer.yaml
- https://support.hp.com/hr-en/document/ish_10300935-10300960-16
- https://h30434.www3.hp.com/t5/LaserJet-Printing/Genuine-HP-Cartridges-coming-up-Unauthorized-Supplies/td-p/6848942
- https://www.reddit.com/r/fuckHPprinters/comments/1lhqlct/hp_printer_blocked_me_from_printing_because_of_an/
- https://www.youtube.com/watch?v=nk0qAyZiRbA
- https://www.tonergiant.co.uk/blog/2017/02/how-to-fix-hp-cartridges-locked-to-another-printer/
- https://printerrefillers.com/solving-the-unauthorized-black-cartridge-error-message-with-hp-cf226a-compatible-cartridges/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.1
