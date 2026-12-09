---
title: 'mobsf-framework-exposure: MobSF Framework - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: MobSF Framework
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mobsf-framework-exposure.yaml
biupoc_url: https://poc.biu.life/ti/nKQs_gHy32sgHKoSeFT_NFVfmMsgou7A_1vEqdaBn354RpZMlhH27BdtxN4FeLp3G6kF4LpdiOp-Bi23rWlv3Q
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mobsf-framework-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/MobSF/Mobile-Security-Framework-MobSF
---

# mobsf-framework-exposure: MobSF Framework - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nKQs_gHy32sgHKoSeFT_NFVfmMsgou7A_1vEqdaBn354RpZMlhH27BdtxN4FeLp3G6kF4LpdiOp-Bi23rWlv3Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：MobSF Framework
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MobSF Framework is exposed.

## PoC

```yaml
id: mobsf-framework-exposure

info:
  name: MobSF Framework - Exposure
  author: Shine
  severity: high
  description: MobSF Framework is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"MobSF"
  tags: misconfig,exposure,mobsf,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/recent_scans/'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Recent Scans'
          - 'Mobile Security Framework - MobSF'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220333fff412ae39bfe77a3ab8e183e7815d1bc63f112aec630e93d96bafa23e549022100e512681a110d91c4fc7c5172f2bb195b347463b13d59e10aef1cb2a9daf6b8e5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mobsf-framework-exposure-mobsf-framework-exposure.yaml`](../../pocs/2025/2025_mobsf-framework-exposure-mobsf-framework-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mobsf-framework-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/MobSF/Mobile-Security-Framework-MobSF
