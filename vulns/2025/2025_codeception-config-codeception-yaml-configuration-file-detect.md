---
title: 'codeception-config: Codeception YAML Configuration File - Detect'
cve: ''
severity: 低危
type: ''
vendor: codeception
product: Codeception
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/codeception-config.yaml
biupoc_url: https://poc.biu.life/ti/rX0I2dn_LXT-MJmfkEG_Z4cR1roFmz6wIN6_q6jolRDCdbGc28nKYBWBI-184uW8inklS7GKrb_C2Pbl2dHhoh2nnhFVrk6jAA
references:
- https://codeception.com/docs/reference/Configuration
- https://github.com/Codeception/Codeception/issues/158
- https://codeception.com/docs/reference/Commands
- https://stackoverflow.com/questions/59994637/how-do-i-pass-environment-variable-to-codeception-yml-file-from-command-line
- https://codeception.com/docs/GettingStarted
- https://www.scribd.com/document/750003702/nykaa
- https://codeception.com/docs/ModulesAndHelpers
- https://barryvanveen.nl/articles/36-environment-configuration-in-codeception-with-dotenv/
- https://codeception.com/docs/Customization
- https://docs.altis-dxp.com/dev-tools/testing-with-codeception/
- https://www.docs4dev.com/docs/codeception/latest/reference/configuration.html
- https://forum.yiiframework.com/t/local-module-configuration-in-codeception-tests/84123
- https://www.jetbrains.com/help/phpstorm/using-codeception-framework.html
---

# codeception-config: Codeception YAML Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rX0I2dn_LXT-MJmfkEG_Z4cR1roFmz6wIN6_q6jolRDCdbGc28nKYBWBI-184uW8inklS7GKrb_C2Pbl2dHhoh2nnhFVrk6jAA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Codeception
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Codeception YAML configuration file was detected.

## PoC

```yaml
id: codeception-config

info:
  name: Codeception YAML Configuration File - Detect
  author: DhiyaneshDk
  severity: low
  description: Codeception YAML configuration file was detected.
  classification:
    cpe: cpe:2.3:a:codeception:codeception:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"codeception.yml"
    product: codeception
    vendor: codeception
  tags: exposure,devops,codeception,config,cicd,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/codeception.yml"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "paths:"
          - "settings:"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a004630440220780c48769e6df0f21ca163ff2e9239cce262da47ff819a20aaeef8f69d7e4b6f0220618ecfa0ed1c282d335fd7a43ba3c232cb55aba828f57df84df1c6c7404fbd60:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_codeception-config-codeception-yaml-configuration-file-detect.yaml`](../../pocs/2025/2025_codeception-config-codeception-yaml-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/codeception-config.yaml
- https://codeception.com/docs/reference/Configuration
- https://github.com/Codeception/Codeception/issues/158
- https://codeception.com/docs/reference/Commands
- https://stackoverflow.com/questions/59994637/how-do-i-pass-environment-variable-to-codeception-yml-file-from-command-line
- https://codeception.com/docs/GettingStarted
- https://www.scribd.com/document/750003702/nykaa
- https://codeception.com/docs/ModulesAndHelpers
- https://barryvanveen.nl/articles/36-environment-configuration-in-codeception-with-dotenv/
- https://codeception.com/docs/Customization
- https://docs.altis-dxp.com/dev-tools/testing-with-codeception/
- https://www.docs4dev.com/docs/codeception/latest/reference/configuration.html
- https://forum.yiiframework.com/t/local-module-configuration-in-codeception-tests/84123
- https://www.jetbrains.com/help/phpstorm/using-codeception-framework.html
