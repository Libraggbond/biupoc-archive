---
title: 'azure-functions-hostjson-exposure: Azure Functions host.json Configuration Exposure'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Functions host.json
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/azure-functions-hostjson-exposure.yaml
biupoc_url: https://poc.biu.life/ti/sy8gTOaojR_5S-xe_PNKMbGOBdncU4utjV7Ir63Ylke4sl3Yl_ERbI8UeFu44RtLTDQ35dz7YU9Xf6Y8q35039MhY7Z2B1X5I1_wi2n2Pw-v27vYgYQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/azure-functions-hostjson-configuration-exposure_28683
- https://s4e.io/tools/azure-functions-hostjson-configuration-exposure-scanner
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-host-json
- https://github.com/Azure/azure-functions-host/wiki/host.json
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-host-json-v1
- https://dev.to/massimobonanni/azure-functions-tips-override-the-hostjson-settings-21mi
---

# azure-functions-hostjson-exposure: Azure Functions host.json Configuration Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sy8gTOaojR_5S-xe_PNKMbGOBdncU4utjV7Ir63Ylke4sl3Yl_ERbI8UeFu44RtLTDQ35dz7YU9Xf6Y8q35039MhY7Z2B1X5I1_wi2n2Pw-v27vYgYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Functions host.json
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected exposed Azure Functions host.json configuration files. The exposed metadata revealed sensitive runtime, logging, extension, and infrastructure settings that could aid attackers in understanding the application architecture.

## PoC

```yaml
id: azure-functions-hostjson-exposure

info:
  name: Azure Functions host.json Configuration Exposure
  author: pussycat0x
  severity: medium
  description: |
    Detected exposed Azure Functions host.json configuration files. The exposed metadata revealed sensitive runtime, logging, extension, and infrastructure settings that could aid attackers in understanding the application architecture.
  metadata:
    max-request: 1
    verified: false
  tags: azure,config,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/host.json"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"version"'

      - type: word
        part: body
        words:
          - '"extensionBundle"'
          - '"functionTimeout"'
          - '"logging"'
          - '"extensions"'
          - '"healthMonitor"'
          - '"singleton"'
          - '"concurrency"'
          - '"Microsoft.Azure.Functions.ExtensionBundle"'
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d03a8629bdfde9c7302dd3ff5d96b1bd728ecb22686ad4174c8998271bc02e34022100a2ad5a1d6d3330e8a03caea4957c2bb4f361ee9518b05881ff9a431ab0a2d361:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_azure-functions-hostjson-exposure-azure-functions-host-json-configuration-exposure.yaml`](../../pocs/2026/2026_azure-functions-hostjson-exposure-azure-functions-host-json-configuration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/azure-functions-hostjson-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/azure-functions-hostjson-configuration-exposure_28683
- https://s4e.io/tools/azure-functions-hostjson-configuration-exposure-scanner
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-host-json
- https://github.com/Azure/azure-functions-host/wiki/host.json
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-host-json-v1
- https://dev.to/massimobonanni/azure-functions-tips-override-the-hostjson-settings-21mi
