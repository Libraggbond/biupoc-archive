---
title: 'exposed-svn: SVN Configuration - Detect'
cve: ''
severity: 中危
type: ''
vendor: apache
product: SVN
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-svn.yaml
biupoc_url: https://poc.biu.life/ti/nTADsLueKqNTOH8UrEvc_w3pXeo2NEU46LK43ahBtuo1MoDATakZ70qjkKjMlfJFGQOBlEQIurZtApHpO1Me
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-svn.yaml
- https://www.acunetix.com/vulnerabilities/web/svn-detected/
- https://beaglesecurity.com/blog/vulnerability/exposed-svn-directory.html
- https://infosecwriteups.com/exposing-source-code-via-svn-a-400-discovery-9fc54b3f3f31
- https://josephkimiri.github.io/posts/svn/
- https://github.com/anantshri/svn-extractor
---

# exposed-svn: SVN Configuration - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nTADsLueKqNTOH8UrEvc_w3pXeo2NEU46LK43ahBtuo1MoDATakZ70qjkKjMlfJFGQOBlEQIurZtApHpO1Me) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：SVN
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SVN configuration was detected.

## PoC

```yaml
id: exposed-svn

info:
  name: SVN Configuration - Detect
  author: udit_thakkur,dwisiswant0
  severity: medium
  description: SVN configuration was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,svn,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.svn/entries"

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - "(^\\d\\s*dir|\\.svn-base|has-props|svn:\\/\\/|([\\da-f]{32}[\\S+\\r\\n\\s]+[\\d]{4}-[\\d]{2}-[\\d]{2}T[\\d]{2}:[\\d]{2}:[\\d]{2}.[\\d]{6}Z))"

      - type: status
        status:
          - 200

      - type: word
        part: header
        words:
          - "text/plain"
# digest: 4a0a0047304502206b8d68131d21b062cfc45470c19eba930ee5eda6c6605dabc23dd72fcc9689e3022100966d68a2360df5c9f46ffcf3e5b60b3380556657a3ca40ee61a31839b0fdcc85:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-svn-svn-configuration-detect.yaml`](../../pocs/2025/2025_exposed-svn-svn-configuration-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/exposed-svn.yaml
- https://www.acunetix.com/vulnerabilities/web/svn-detected/
- https://beaglesecurity.com/blog/vulnerability/exposed-svn-directory.html
- https://infosecwriteups.com/exposing-source-code-via-svn-a-400-discovery-9fc54b3f3f31
- https://josephkimiri.github.io/posts/svn/
- https://github.com/anantshri/svn-extractor
