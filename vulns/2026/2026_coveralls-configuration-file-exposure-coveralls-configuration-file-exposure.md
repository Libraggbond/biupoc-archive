---
title: 'coveralls-configuration-file-exposure: Coveralls Configuration File Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: coveralls
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/coveralls-configuration-file-exposure.yaml
biupoc_url: https://poc.biu.life/ti/kQzrqQClP2FHzTimroEnpWAeMohkfat_WEnVwtCsqApE1xWsoVTQMD6AFJbBBB1CDCligyx2WsFLJ6StcqejBfhpukSlmNrXMjfXnq6n
references:
- https://pentest-tools.com/vulnerabilities-exploits/coveralls-configuration-file-exposure_29282
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/25352961302
- https://s4e.io/tools/coveralls-configuration-file-exposure-6757
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/25352961111
- https://cve.imfht.com/poc_detail/222b9129b3d89127789563932235925839d218ae
- https://github.com/projectdiscovery/nuclei-templates/blob/main/.new-additions
- https://pentest-tools.com/vulnerabilities-exploits
- https://fullhunt.io/
---

# coveralls-configuration-file-exposure: Coveralls Configuration File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kQzrqQClP2FHzTimroEnpWAeMohkfat_WEnVwtCsqApE1xWsoVTQMD6AFJbBBB1CDCligyx2WsFLJ6StcqejBfhpukSlmNrXMjfXnq6n) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：coveralls
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

Detected a Coveralls configuration file (.coveralls.yml) on the target. This file could have exposed a sensitive repo_token, allowing an attacker to submit fake data, view private coverage details, or impersonate the project.

## PoC

```yaml
id: coveralls-configuration-file-exposure

info:
  name: Coveralls Configuration File Exposure
  author: 0x_Akoko
  severity: medium
  description: |
   Detected a Coveralls configuration file (.coveralls.yml) on the target. This file could have exposed a sensitive repo_token, allowing an attacker to submit fake data, view private coverage details, or impersonate the project.
  reference:
    - https://docs.coveralls.io/ci-services
    - https://coveralls-python.readthedocs.io/en/latest/usage/configuration.html
  classification:
    cwe-id: CWE-538
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:".coveralls.yml"
  tags: exposure,config,coveralls,token,misconfig

http:
  - method: GET
    path:
      - "{{BaseURL}}/.coveralls.yml"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "len(body) > 30"
          - "contains_any(content_type, 'application/octet-stream', 'text/plain')"
        condition: and

      - type: word
        part: body
        words:
          - "repo_token"
          - "service_name"
        condition: or

      - type: word
        part: response
        words:
          - "MongoDB over HTTP on the native"
          - "application/javascript"
          - "application/x-javascript"
          - "application/json"
          - "application/xml"
          - "text/xml"
          - "<html"
          - "<!doctype"
          - "<script"
          - "<meta"
          - "image/"
          - "Response xmlns"
        negative: true
# digest: 490a0046304402201311ebe9d74b819eb829078585ada0a0c51360d45a73b240c2215a4baba0142d02205bda2a8ff291c59f602d1b044e732eda9bc6a471b5bfa3ef43a2b11436bf257f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_coveralls-configuration-file-exposure-coveralls-configuration-file-exposure.yaml`](../../pocs/2026/2026_coveralls-configuration-file-exposure-coveralls-configuration-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/coveralls-configuration-file-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/coveralls-configuration-file-exposure_29282
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/25352961302
- https://s4e.io/tools/coveralls-configuration-file-exposure-6757
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/25352961111
- https://cve.imfht.com/poc_detail/222b9129b3d89127789563932235925839d218ae
- https://github.com/projectdiscovery/nuclei-templates/blob/main/.new-additions
- https://pentest-tools.com/vulnerabilities-exploits
- https://fullhunt.io/
