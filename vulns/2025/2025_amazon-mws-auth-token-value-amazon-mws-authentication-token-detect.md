---
title: 'amazon-mws-auth-token-value: Amazon MWS Authentication Token - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: amazon mws
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/amazon/amazon-mws-auth-token.yaml
biupoc_url: https://poc.biu.life/ti/A3dN8uHebNWuSWPC4eT7ufO1dwIM3qmuVn8JW20HWOcAZjRKJxvKYccvi1UxHI9qnpdYILK32xAAks0TDRtb76r1Sis2ccCHk0ueQqn1QBuKbj65IQ
references:
- https://github.com/Odayex/Random-Nuclei-Templates/blob/main/amazon-mws-auth-token-value.yaml
- https://github.com/KeepHowling/all_freaking_nuclei_templates/blob/main/Amazon-mws-auth-token.yaml
- https://github.com/projectdiscovery/nuclei/issues/215
- https://github.com/projectdiscovery/nuclei/issues/18
- https://github.com/projectdiscovery/nuclei/issues/214
- https://github.com/projectdiscovery/nuclei/issues/197
- https://github.com/sobinge/nuclei-templates
- https://github.com/projectdiscovery/nuclei/issues/299
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://www.gitguardian.com/remediation/amazon-mws-auth-token
- https://www.sarasanalytics.com/blog/how-to-find-amazon-mws-merchant-auth-token
---

# amazon-mws-auth-token-value: Amazon MWS Authentication Token - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A3dN8uHebNWuSWPC4eT7ufO1dwIM3qmuVn8JW20HWOcAZjRKJxvKYccvi1UxHI9qnpdYILK32xAAks0TDRtb76r1Sis2ccCHk0ueQqn1QBuKbj65IQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：amazon mws
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Amazon MWS authentication token was detected.

## PoC

```yaml
id: amazon-mws-auth-token-value

info:
  name: Amazon MWS Authentication Token - Detect
  author: gaurang
  severity: medium
  description: Amazon MWS authentication token was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  tags: file,keys,token,amazon,auth,mws

file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "amzn\\.mws\\.[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
# digest: 4a0a0047304502202ab7e89b4201e6c6fcfefc2b6b7e31eb804f5df0d21b57006f919e13a37087b6022100f8075330a95d8a5ced6286d387b8c1e44dfc70a5f8dac9b1b65f5fad6171b4df:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_amazon-mws-auth-token-value-amazon-mws-authentication-token-detect.yaml`](../../pocs/2025/2025_amazon-mws-auth-token-value-amazon-mws-authentication-token-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/amazon/amazon-mws-auth-token.yaml
- https://github.com/Odayex/Random-Nuclei-Templates/blob/main/amazon-mws-auth-token-value.yaml
- https://github.com/KeepHowling/all_freaking_nuclei_templates/blob/main/Amazon-mws-auth-token.yaml
- https://github.com/projectdiscovery/nuclei/issues/215
- https://github.com/projectdiscovery/nuclei/issues/18
- https://github.com/projectdiscovery/nuclei/issues/214
- https://github.com/projectdiscovery/nuclei/issues/197
- https://github.com/sobinge/nuclei-templates
- https://github.com/projectdiscovery/nuclei/issues/299
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://www.gitguardian.com/remediation/amazon-mws-auth-token
- https://www.sarasanalytics.com/blog/how-to-find-amazon-mws-merchant-auth-token
