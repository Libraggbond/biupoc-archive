---
title: 'brother-printer-detect: Brother Printer'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Brother Printer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/brother-printer-detect.yaml
biupoc_url: https://poc.biu.life/ti/XwosygyUx66jInEOn56PHIJPj-_Ct5DrcQQWbj_xLusRDtTI2346j2YSR1_Eq7Eo_UEQ0LQ
references:
- https://gist.github.com/siberkampus/8f640eaeb1cebdc1ffeec85bc40e3754
- https://www.brother-usa.com/brother-support/driver-downloads
- https://support.brother.com/g/b/faqend.aspx?c=us&lang=en&prod=hl3070cw_all&faqid=faq00002977_005
- https://help.brother-usa.com/app/answers/detail/a_id/85406/~/cannot-detect
- https://www.brother-usa.com/home/printers-fax/all-in-one
- https://support.brother.com/g/b/countrytop.aspx?c=us&lang=en
- https://www.compandsave.com/blog/posts/brother-printer-cannot-detect-cartridge-real-fixes-not-fluff.html
- https://help.brother-usa.com/app/answers/detail/a_id/153598/~/cannot-detect
---

# brother-printer-detect: Brother Printer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XwosygyUx66jInEOn56PHIJPj-_Ct5DrcQQWbj_xLusRDtTI2346j2YSR1_Eq7Eo_UEQ0LQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Brother Printer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Brother Printer panel was detected.

## PoC

```yaml
id: brother-printer-detect

info:
  name: Brother Printer
  author: pussycat0x
  severity: low
  description: Brother Printer panel was detected.
  reference:
    - https://www.exploit-db.com/ghdb/6889
  metadata:
    max-request: 1
  tags: iot,printer,tech,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/general/status.html"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Brother Industries"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b47e0e9f9e07f36d12280ee4791aca71218a2f63df98dfa5e90605b8b139f632022100826155a4b3853e3334dcefa7033925489a5e24423ce7949e9dcdce0db2a2d443:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_brother-printer-detect-brother-printer.yaml`](../../pocs/2025/2025_brother-printer-detect-brother-printer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/brother-printer-detect.yaml
- https://gist.github.com/siberkampus/8f640eaeb1cebdc1ffeec85bc40e3754
- https://www.brother-usa.com/brother-support/driver-downloads
- https://support.brother.com/g/b/faqend.aspx?c=us&lang=en&prod=hl3070cw_all&faqid=faq00002977_005
- https://help.brother-usa.com/app/answers/detail/a_id/85406/~/cannot-detect
- https://www.brother-usa.com/home/printers-fax/all-in-one
- https://support.brother.com/g/b/countrytop.aspx?c=us&lang=en
- https://www.compandsave.com/blog/posts/brother-printer-cannot-detect-cartridge-real-fixes-not-fluff.html
- https://help.brother-usa.com/app/answers/detail/a_id/153598/~/cannot-detect
