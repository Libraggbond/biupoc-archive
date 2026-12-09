---
title: 'pear-registry-exposed: PEAR Registry Files Exposed'
cve: ''
severity: 低危
type: ''
vendor: ''
product: PEAR Registry
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/pear-registry-exposed.yaml
biupoc_url: https://poc.biu.life/ti/OTk7M3CTnKYnbQSFT3UwUe_xxMYA7V89npJ31UCIRLEwv8vXeDLu0YbUS7Qsy_4lUw1FjcZ5icuDJdLF9n4JvQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/pear-registry-files-exposed_28651
- https://s4e.io/tools/pear-registry-files-exposed-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/pear-registry-exposed.yaml
- https://cve.imfht.com/poc_detail/8b6e3e06f36ca233bf1449c8675972ac21e8ce58
---

# pear-registry-exposed: PEAR Registry Files Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OTk7M3CTnKYnbQSFT3UwUe_xxMYA7V89npJ31UCIRLEwv8vXeDLu0YbUS7Qsy_4lUw1FjcZ5icuDJdLF9n4JvQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：PEAR Registry
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected exposed PEAR registry files (.reg) containing serialized PHP metadata, including package versions and local paths. This exposure facilitated supply-chain reconnaissance by revealing installed dependencies and system mappings.

## PoC

```yaml
id: pear-registry-exposed

info:
  name: PEAR Registry Files Exposed
  author: pussycat0x
  severity: low
  description: |
    Detected exposed PEAR registry files (.reg) containing serialized PHP metadata, including package versions and local paths. This exposure facilitated supply-chain reconnaissance by revealing installed dependencies and system mappings.
  reference:
    - https://pear.php.net/manual/en/core.pear.pear-registry.php
    - https://github.com/pear/pear-core/blob/master/PEAR/Registry.php
    - https://blog.sonarsource.com/php-supply-chain-attack-on-pear/
  metadata:
    max-request: 4
    verified: false
  tags: misconfig,pear,php,registry,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.registry/pear.reg.ber"
      - "{{BaseURL}}/.registry/pear.reg"
      - "{{BaseURL}}/PEAR/.registry/pear.reg.ber"
      - "{{BaseURL}}/PEAR/.registry/pear.reg"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains_all(body, 'install-pear.php','PEAR_ErrorStack','install-pear-nozlib.phar')"
        condition: and
# digest: 4a0a00473045022100a0e2d8e72cd07bada0456d962fc4d8ad5f5236f2ed9f9736031313f6359472990220454c495b3d327474f4ccc613f63975f66f3bb2d0ea70e887644d55915d24fd90:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_pear-registry-exposed-pear-registry-files-exposed.yaml`](../../pocs/2026/2026_pear-registry-exposed-pear-registry-files-exposed.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/pear-registry-files-exposed_28651
- https://s4e.io/tools/pear-registry-files-exposed-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/pear-registry-exposed.yaml
- https://cve.imfht.com/poc_detail/8b6e3e06f36ca233bf1449c8675972ac21e8ce58
