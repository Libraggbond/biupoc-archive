---
title: 'readme-takeover: Readme.io Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Readme io
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/readme-takeover.yaml
biupoc_url: https://poc.biu.life/ti/QdW_Q5zn2l0UOV4irZlRG_Ow6Ch_5ytojGBr11gVbs8VdPMxU7oL4hRgC2IqBB1ayJSZqRT1Ntx66oUI
references:
- https://s4e.io/tools/readme-io-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/72
- https://infosecwriteups.com/subdomain-takeover-dew-to-missconfigured-project-settings-for-custom-domain-46e90e702969
- https://github.com/InfoSecWarrior/Subdomain-Takeovers/blob/main/README.md
- https://trufflesecurity.com/blog/credentials-leaking-with-subdomain-takeover
- https://www.subdomainchecker.com/subdomain-takeover/readme
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/41
- https://0xpatrik.com/takeover-proofs/
- https://exploit.linuxsec.org/readme-io-custom-domain-subdomain-takeover/
---

# readme-takeover: Readme.io Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QdW_Q5zn2l0UOV4irZlRG_Ow6Ch_5ytojGBr11gVbs8VdPMxU7oL4hRgC2IqBB1ayJSZqRT1Ntx66oUI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Readme io
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Readme.io takeover was detected.

## PoC

```yaml
id: readme-takeover

info:
  name: Readme.io Takeover Detection
  author: pdteam
  severity: high
  description: Readme.io takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/41
  metadata:
    max-request: 1
  tags: takeover,readme,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        words:
          - 'Project doesnt exist... yet!'

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100b6ee41c320903da131ffba910ea6e79d6e7ec1158a2b25fb82a9a09b911d290402206b289c03e6b770bdda74417f58db4192d5f958df938893d0104a3185e84c2acb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_readme-takeover-readme-io-takeover-detection.yaml`](../../pocs/2025/2025_readme-takeover-readme-io-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/readme-takeover.yaml
- https://s4e.io/tools/readme-io-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/72
- https://infosecwriteups.com/subdomain-takeover-dew-to-missconfigured-project-settings-for-custom-domain-46e90e702969
- https://github.com/InfoSecWarrior/Subdomain-Takeovers/blob/main/README.md
- https://trufflesecurity.com/blog/credentials-leaking-with-subdomain-takeover
- https://www.subdomainchecker.com/subdomain-takeover/readme
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/41
- https://0xpatrik.com/takeover-proofs/
- https://exploit.linuxsec.org/readme-io-custom-domain-subdomain-takeover/
