---
title: 'codekit-config-exposure: CodeKit Configuration Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: CodeKit
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/codekit-config-exposure.yaml
biupoc_url: https://poc.biu.life/ti/H1X7wauvJ805PyAGLjee93g3pfFfW3tqENDQmNLHJNdMa61BRkFl_m_Roa900bwF4MwBQx0Pob3kaxz2yFh-8XoKHd6W
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/codekit-config-exposure.yaml
- https://s4e.io/tools/codekit-configuration-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/codekit-configuration-exposure_28364
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20326854953
---

# codekit-config-exposure: CodeKit Configuration Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H1X7wauvJ805PyAGLjee93g3pfFfW3tqENDQmNLHJNdMa61BRkFl_m_Roa900bwF4MwBQx0Pob3kaxz2yFh-8XoKHd6W) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：CodeKit
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected exposed CodeKit configuration files that may have revealed sensitive project information, including file paths, build settings, hooks, and project structure.

## PoC

```yaml
id: codekit-config-exposure

info:
  name: CodeKit Configuration Exposure
  author: pussycat0x
  severity: low
  description: |
    Detected exposed CodeKit configuration files that may have revealed sensitive project information, including file paths, build settings, hooks, and project structure.
  reference:
    - https://codekitapp.com/
    - https://owasp.org/www-project-web-security-testing-guide/
  metadata:
    max-request: 3
    verified: true
  tags: codekit,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config.codekit3"
      - "{{BaseURL}}/config.codekit"
      - "{{BaseURL}}/assets/js/config.codekit3"

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "This is a CodeKit 3 project config file","creatorBuild","uuidString")'
        condition: and
# digest: 4a0a0047304502210092bad36f68613b5a47f52914c8aba77bcc2135481702180bd794d10ef0b32c6f022024d93c256639e61960fdd8985d8c7cba4472624d7c802652153a35256184c3fc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_codekit-config-exposure-codekit-configuration-exposure.yaml`](../../pocs/2026/2026_codekit-config-exposure-codekit-configuration-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/codekit-config-exposure.yaml
- https://s4e.io/tools/codekit-configuration-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/codekit-configuration-exposure_28364
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20326854953
