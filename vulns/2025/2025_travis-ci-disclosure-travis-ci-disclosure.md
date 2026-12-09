---
title: 'travis-ci-disclosure: Travis CI Disclosure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: travis-ci-disclosure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/travis-ci-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/40bXk6ynsloCEARFW3S6LrhUKEnUVHchxS-HLumAC72NRSyfHngCuqgURY-dL2AxtOtByVwOQg
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://www.aquasec.com/blog/travis-ci-security/
- https://cloudsecurityalliance.org/articles/analyzing-the-travis-ci-attack-and-exposure-of-developer-secrets
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
- https://www.darkreading.com/threat-intelligence/exposed-travis-ci-api-leaves-all-free-tier-users-open-to-attack
- https://thehackernews.com/2021/09/travis-ci-flaw-exposes-secrets-of.html
- https://docs.travis-ci.com/legal/security/
- https://travis-ci.community/t/security-disclosure-process/11994
---

# travis-ci-disclosure: Travis CI Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/40bXk6ynsloCEARFW3S6LrhUKEnUVHchxS-HLumAC72NRSyfHngCuqgURY-dL2AxtOtByVwOQg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：travis-ci-disclosure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Travis CI is a Software as a Service (SaaS) based continuous integration service used to build and test software projects. By defining a configuration file named `.travis.yml` in their source code repositories, developers can customize their applications build workflows.

## PoC

```yaml
id: travis-ci-disclosure

info:
  name: Travis CI Disclosure
  author: DhiyaneshDK,AmirHossein Raeisi
  severity: high
  description: |
    Travis CI is a Software as a Service (SaaS) based continuous integration service used to build and test software projects. By defining a configuration file named `.travis.yml` in their source code repositories, developers can customize their applications build workflows.
  remediation: |
    Ensure that the `.travis.yml` file is not deployed with the application or, at least, is not exposed in a web server directory by setting proper permissions on it. If sensitive information like credentials are leaked in the exposed file, they should be revoked and reset on the affected assets.
  reference:
    - https://github.com/maurosoria/dirsearch/blob/master/db/dicc.txt
    - https://arstechnica.com/information-technology/2021/09/travis-ci-flaw-exposed-secrets-for-thousands-of-open-source-projects/
    - https://www.tenable.com/plugins/was/113156
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"travis.yml"
  tags: exposure,file,config,tenable,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/.travis.yml'
      - '{{BaseURL}}/matomo/.travis.yml'
      - '{{BaseURL}}/ckeditor/.travis.yml'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'before_script:'
          - 'jobs:'
          - 'language:'
        condition: and

      - type: word
        part: header
        words:
          - "application/octet-stream"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207f69740f33c5496f4b7d76cebba08ca1768ed805382160fcb299dfdc02891c2c022100b758a1bf48018dccb182a0b007c56c86de4a9ae255d22bdbcf5bb43a70a40b56:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_travis-ci-disclosure-travis-ci-disclosure.yaml`](../../pocs/2025/2025_travis-ci-disclosure-travis-ci-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/travis-ci-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://www.aquasec.com/blog/travis-ci-security/
- https://cloudsecurityalliance.org/articles/analyzing-the-travis-ci-attack-and-exposure-of-developer-secrets
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
- https://www.darkreading.com/threat-intelligence/exposed-travis-ci-api-leaves-all-free-tier-users-open-to-attack
- https://thehackernews.com/2021/09/travis-ci-flaw-exposes-secrets-of.html
- https://docs.travis-ci.com/legal/security/
- https://travis-ci.community/t/security-disclosure-process/11994
