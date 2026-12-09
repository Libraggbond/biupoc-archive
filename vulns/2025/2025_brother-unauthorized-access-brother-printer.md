---
title: 'brother-unauthorized-access: Brother Printer'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Brother Printer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/brother-unauthorized-access.yaml
biupoc_url: https://poc.biu.life/ti/TApH7-w9tnkjPUknvt4nKAmixvcCN_BYvJccfe1FCgqUuZIreEifhZ2uCspCO8fVopuSwj3au7CgC1-JXvpx3g
references:
- https://gist.github.com/siberkampus/8f640eaeb1cebdc1ffeec85bc40e3754
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/c-unauthorized/brother-unauthorized-access.yaml
- https://support.brother.com/g/b/faqend.aspx?c=us&lang=en&prod=mfcj285dw_us&faqid=faq00003195_003
- https://www.rapid7.com/blog/post/multiple-brother-devices-multiple-vulnerabilities-fixed/
- https://www.zdnet.com/article/your-brother-printer-might-have-a-critical-security-flaw-how-to-check-and-what-to-do-next/
- https://www.securityweek.com/new-vulnerabilities-expose-millions-of-brother-printers-to-hacking/
- https://support.brother.ca/app/answers/detail/a_id/140980/~/can-i-prevent-unauthorized-access-to-my-brother-machine%3F
---

# brother-unauthorized-access: Brother Printer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TApH7-w9tnkjPUknvt4nKAmixvcCN_BYvJccfe1FCgqUuZIreEifhZ2uCspCO8fVopuSwj3au7CgC1-JXvpx3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Brother Printer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Brother Printer unauthorized access was detected.

## PoC

```yaml
id: brother-unauthorized-access

info:
  name: Brother Printer
  author: pussycat0x
  severity: medium
  description: Brother Printer unauthorized access was detected.
  reference:
    - https://www.exploit-db.com/ghdb/6889
  metadata:
    max-request: 1
  tags: iot,printer,unauth,intrusive,vuln,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/net/net/net.html"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Brother Industries"
          - "Network Status"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100c1547ef15f0e9a77bbc7305bdb599125573ebd4f4188140b76bf898914a4cca90221008ce7d0cffefbc1a86af34b5be34fd0ce2b9efd1c498fd4daba70f06aa17eacac:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_brother-unauthorized-access-brother-printer.yaml`](../../pocs/2025/2025_brother-unauthorized-access-brother-printer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/brother-unauthorized-access.yaml
- https://gist.github.com/siberkampus/8f640eaeb1cebdc1ffeec85bc40e3754
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/c-unauthorized/brother-unauthorized-access.yaml
- https://support.brother.com/g/b/faqend.aspx?c=us&lang=en&prod=mfcj285dw_us&faqid=faq00003195_003
- https://www.rapid7.com/blog/post/multiple-brother-devices-multiple-vulnerabilities-fixed/
- https://www.zdnet.com/article/your-brother-printer-might-have-a-critical-security-flaw-how-to-check-and-what-to-do-next/
- https://www.securityweek.com/new-vulnerabilities-expose-millions-of-brother-printers-to-hacking/
- https://support.brother.ca/app/answers/detail/a_id/140980/~/can-i-prevent-unauthorized-access-to-my-brother-machine%3F
