---
title: 'loqate-api-key: Loqate API Key'
cve: ''
severity: 低危
type: ''
vendor: ''
product: loqate-api-key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/loqate/loqate-api-key.yaml
biupoc_url: https://poc.biu.life/ti/cV_J6-qR39xDAViL5iZpGGDKnR-3fcEn4YjbZWXyiWnvfiIjTDvHswNseCrIGPCOwzs
references:
- https://docs.loqate.com/loqate-basics/create-an-api-key
- https://www.loqate.com/developers/api/
- https://docs.loqate.com/loqate-basics/api-security
- https://docs.loqate.com/loqate-basics/get-started
- https://docs.loqate.com/api-reference/address-verify/quickstart
- https://github.com/wilsonsilva/loqate
- https://stephan-bester.medium.com/address-lookups-with-loqate-ea5e9dfd6a99
- https://apps.make.com/loqate
- https://docs.tibco.com/pub/tdq/5.2.2/doc/html/user-guide/loqate_api_access_keys.htm
- https://s4e.io/tools/loqate-api-key-token-exposure-scanner
---

# loqate-api-key: Loqate API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cV_J6-qR39xDAViL5iZpGGDKnR-3fcEn4YjbZWXyiWnvfiIjTDvHswNseCrIGPCOwzs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：loqate-api-key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Loqate API Key is leaked.

## PoC

```yaml
id: loqate-api-key

info:
  name: Loqate API Key
  author: realexp3rt
  severity: low
  description: Loqate API Key is leaked.
  reference:
    - https://www.loqate.com/en-gb/home/
  classification:
    cwe-id: CWE-522,CWE-540
  metadata:
    max-request: 1
  tags: exposure,token,loqate,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    extractors:
      - type: regex
        part: body
        regex:
          - "[A-Z]{2}[0-9]{2}-[A-Z]{2}[0-9]{2}-[A-Z]{2}[0-9]{2}-[A-Z]{2}[0-9]{2}"
# digest: 490a0046304402203cf853ed783faeb562d1f24d5d9622436a1c33bef97ef281b0e24ddc0040f30902201ff7486f70b33144977385ab4312a2ce0a728eb8fdf5b6943bbaf179c4da2dff:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_loqate-api-key-loqate-api-key.yaml`](../../pocs/2025/2025_loqate-api-key-loqate-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/loqate/loqate-api-key.yaml
- https://docs.loqate.com/loqate-basics/create-an-api-key
- https://www.loqate.com/developers/api/
- https://docs.loqate.com/loqate-basics/api-security
- https://docs.loqate.com/loqate-basics/get-started
- https://docs.loqate.com/api-reference/address-verify/quickstart
- https://github.com/wilsonsilva/loqate
- https://stephan-bester.medium.com/address-lookups-with-loqate-ea5e9dfd6a99
- https://apps.make.com/loqate
- https://docs.tibco.com/pub/tdq/5.2.2/doc/html/user-guide/loqate_api_access_keys.htm
- https://s4e.io/tools/loqate-api-key-token-exposure-scanner
