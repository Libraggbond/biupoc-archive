---
title: 'esmtprc-config: eSMTP - Config Discovery'
cve: ''
severity: 高危
type: ''
vendor: ''
product: eSMTP
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/esmtprc-config.yaml
biupoc_url: https://poc.biu.life/ti/H0XyycVsue7JbCLUhHxrcR14wqvM6qABi5yghDCGCqmqRtDqmYpKoq7UP2b5-DpgzzZ3448xhgExt7Bj
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/esmtprc-config.yaml
- https://linux.die.net/man/5/esmtprc
- https://github.com/wingo/esmtp/blob/master/sample.esmtprc
- https://esmtp.sourceforge.net/manual.html
- https://github.com/projectdiscovery/nuclei-templates
---

# esmtprc-config: eSMTP - Config Discovery

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H0XyycVsue7JbCLUhHxrcR14wqvM6qABi5yghDCGCqmqRtDqmYpKoq7UP2b5-DpgzzZ3448xhgExt7Bj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：eSMTP
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

eSMTP configuration was discovered.

## PoC

```yaml
id: esmtprc-config

info:
  name: eSMTP - Config Discovery
  author: geeknik
  severity: high
  description: eSMTP configuration was discovered.
  reference:
    - https://linux.die.net/man/5/esmtprc
  metadata:
    max-request: 1
  tags: esmtp,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.esmtprc"

    matchers-condition: and
    matchers:
      - type: word
        part: header
        words:
          - "text/plain"

      - type: word
        part: body
        words:
          - "hostname"
          - "username"
          - "password"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a0048304602210099146b994d9f7d73ab873e726e69f7fe6f1b17b6b9efc049995c7072ce93e206022100ca5d0f046eef90d57cd2537444a53974d31fa30a48085bc7dba70631c91c8e90:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_esmtprc-config-esmtp-config-discovery.yaml`](../../pocs/2025/2025_esmtprc-config-esmtp-config-discovery.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/esmtprc-config.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/esmtprc-config.yaml
- https://linux.die.net/man/5/esmtprc
- https://github.com/wingo/esmtp/blob/master/sample.esmtprc
- https://esmtp.sourceforge.net/manual.html
- https://github.com/projectdiscovery/nuclei-templates
