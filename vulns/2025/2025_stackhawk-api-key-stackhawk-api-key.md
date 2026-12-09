---
title: 'stackhawk-api-key: StackHawk API Key'
cve: ''
severity: 中危
type: ''
vendor: ''
product: StackHawk API Key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/stackhawk-api-key.yaml
biupoc_url: https://poc.biu.life/ti/y_IOC4l5ULNC5DVzYz6rE6hFC_measoqaqfiZToT-r3EJGuj26Tx4G0LWVy4IRmGZ0_uW3wmmho
references:
- https://docs.stackhawk.com/apidocs/
- https://help.stackhawk.com/en/articles/6194713-authenticating-hawkscan-to-applications-using-an-api-key
- https://docs.stackhawk.com/platform/service-keys/
- https://github.com/marketplace/actions/stackhawk-hawkscan-action
- https://docs.stackhawk.com/getting-started/install-and-run/
- https://docs.stackhawk.com/stackhawk-cli/
- https://docs.stackhawk.com/hawkscan/running-hawkscan/
- https://www.stackhawk.com/
- https://docs.stackhawk.com/ai-security/agentic-stackhawk-guide/
- https://docs.stackhawk.com/integrations/
---

# stackhawk-api-key: StackHawk API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y_IOC4l5ULNC5DVzYz6rE6hFC_measoqaqfiZToT-r3EJGuj26Tx4G0LWVy4IRmGZ0_uW3wmmho) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：StackHawk API Key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: stackhawk-api-key

info:
  name: StackHawk API Key
  author: hazana
  severity: medium
  reference:
    - https://docs.stackhawk.com/apidocs.html
  metadata:
    verified: true
  tags: file,keys,token
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "hawk\\.[0-9A-Za-z\\-_]{20}\\.[0-9A-Za-z\\-_]{20}"
# digest: 4a0a004730450220297d107d0c827409fd554ec8e76b0ad34a267639a803ea3084ddbf4722600d11022100c77296c021e944b229f3d0da74d8811dca14b047780ec3886e7feb4e73451532:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_stackhawk-api-key-stackhawk-api-key.yaml`](../../pocs/2025/2025_stackhawk-api-key-stackhawk-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/stackhawk-api-key.yaml
- https://docs.stackhawk.com/apidocs/
- https://help.stackhawk.com/en/articles/6194713-authenticating-hawkscan-to-applications-using-an-api-key
- https://docs.stackhawk.com/platform/service-keys/
- https://github.com/marketplace/actions/stackhawk-hawkscan-action
- https://docs.stackhawk.com/getting-started/install-and-run/
- https://docs.stackhawk.com/stackhawk-cli/
- https://docs.stackhawk.com/hawkscan/running-hawkscan/
- https://www.stackhawk.com/
- https://docs.stackhawk.com/ai-security/agentic-stackhawk-guide/
- https://docs.stackhawk.com/integrations/
