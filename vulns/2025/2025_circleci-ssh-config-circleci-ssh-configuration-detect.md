---
title: 'circleci-ssh-config: CircleCI SSH Configuration - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CircleCI SSH
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/circleci-ssh-config.yaml
biupoc_url: https://poc.biu.life/ti/oDsC_jKoynVIThrcR3Zv1NOCej1kM35nIwL3Y0STkJk_lWSLcTaryaQiWsnYkq0C_sgdsp8Z8vClAaVQYP5yo29usygwHFgNhA
references:
- https://github.com/geeknik/the-nuclei-templates/blob/main/circleci-ssh-config.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/circleci-ssh-config.yaml
- https://github.com/damon-sec/Nuclei-templates-Collection/blob/main/circleci-ssh-config.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/circleci-ssh-config.yaml
- https://circleci.com/docs/guides/integration/add-ssh-key/
- https://discuss.circleci.com/t/cant-connect-with-ssh/37156
- https://kettanaito.com/blog/efficient-circleci-debugging-with-ssh
---

# circleci-ssh-config: CircleCI SSH Configuration - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oDsC_jKoynVIThrcR3Zv1NOCej1kM35nIwL3Y0STkJk_lWSLcTaryaQiWsnYkq0C_sgdsp8Z8vClAaVQYP5yo29usygwHFgNhA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CircleCI SSH
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

CircleCI ssh-config file was detected.

## PoC

```yaml
id: circleci-ssh-config

info:
  name: CircleCI SSH Configuration - Detect
  author: geeknik
  severity: medium
  description: CircleCI ssh-config file was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,circleci,vuln

http:
  - method: GET
    host-redirects: true
    max-redirects: 3
    path:
      - "{{BaseURL}}/.circleci/ssh-config"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Host"
          - "HostName"
          - "IdentityFile"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220224b1c6a202fdc83e732a8150fbd02d96c127133f30009061d87273148080b4d022100fef1f0685fc197b156c44e0aa2392c6f65cfb674043b785a8b48babc0843cbe3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_circleci-ssh-config-circleci-ssh-configuration-detect.yaml`](../../pocs/2025/2025_circleci-ssh-config-circleci-ssh-configuration-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/circleci-ssh-config.yaml
- https://github.com/geeknik/the-nuclei-templates/blob/main/circleci-ssh-config.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/circleci-ssh-config.yaml
- https://github.com/damon-sec/Nuclei-templates-Collection/blob/main/circleci-ssh-config.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/circleci-ssh-config.yaml
- https://circleci.com/docs/guides/integration/add-ssh-key/
- https://discuss.circleci.com/t/cant-connect-with-ssh/37156
- https://kettanaito.com/blog/efficient-circleci-debugging-with-ssh
