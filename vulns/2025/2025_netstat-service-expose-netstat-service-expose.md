---
title: 'netstat-service-expose: Netstat Service - Expose'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Netstat Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/netstat-service-expose.yaml
biupoc_url: https://poc.biu.life/ti/k8_lJhdj91ZUtj86myZ7sBFB3wmvC17YWqix6xTwkZ1lFX9mpUFhhtrmIPPYHVIX2WX6SRwpaAH-v4I-
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
- https://github.com/projectdiscovery/nuclei-templates/tree/main/network/exposures
- https://github.com/projectdiscovery/nuclei-templates/tree/main/network
---

# netstat-service-expose: Netstat Service - Expose

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k8_lJhdj91ZUtj86myZ7sBFB3wmvC17YWqix6xTwkZ1lFX9mpUFhhtrmIPPYHVIX2WX6SRwpaAH-v4I-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Netstat Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Port 15 (Netstat) was found exposed, which could have disclosed sensitive network and system information to unauthorized users.

## PoC

```yaml
id: netstat-service-expose

info:
  name: Netstat Service - Expose
  author: pussycat0x
  severity: low
  description: |
    Port 15 (Netstat) was found exposed, which could have disclosed sensitive network and system information to unauthorized users.
  impact: |
    This exposure increased the risk of information gathering and potential exploitation by attackers.
  metadata:
    verified: true
    max-request: 1
    zoomeye-query: port="15" && "netstat"
  tags: netsat,network,js,tcp,vuln

javascript:
  - pre-condition: |
      isPortOpen(Host,Port);
    code: |
      let packet = bytes.NewBuffer();
      const c = require("nuclei/net");
      const cmd = "00000000"
      packet.WriteString(cmd)
      let conn = c.Open('tcp', `${Host}:${Port}`);
      conn.SendHex(packet.Hex());
      const result = conn.RecvString();
      result;

    args:
      Host: "{{Host}}"
      Port: 15

    matchers:
      - type: dsl
        dsl:
          - "success == true"
          - contains(response, "Active Internet connections")
        condition: and

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a004730450220617db7763b1a47534cbddab3996a2240df6a56489da59b87237ec8a237b94add022100a57654ead4016baaa3a314bab0cb6d87d9f57e96ceba331e4bc2e1cf2f33da7e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_netstat-service-expose-netstat-service-expose.yaml`](../../pocs/2025/2025_netstat-service-expose-netstat-service-expose.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/netstat-service-expose.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
- https://github.com/projectdiscovery/nuclei-templates/tree/main/network/exposures
- https://github.com/projectdiscovery/nuclei-templates/tree/main/network
