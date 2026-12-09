---
title: 'behat-config: Behat Configuration File - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: behat config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/behat-config.yaml
biupoc_url: https://poc.biu.life/ti/zimegIPqA5DUhnvdeKupVaovkE3fFlwGIvCNPj_2eONOuTCX_ipmX3GOe1U8dhC8GmwhWy7ZDUil3ukj7FtPQCs
references:
- https://docs.behat.org/en/latest/user_guide/configuration.html
- https://www.tenable.com/plugins/was/115092
- https://docs.behat.org/en/v2.5/guides/7.config.html
- https://behat-docs.readthedocs.io/en/v3.0/user_guide/configuration.html
- https://github.com/Cappricio-Securities/behat-config-leaks
- https://blogs.cappriciosec.com/application/181/behat-config-leaks%20-%20A%20Silent%20Threat%20to%20Your%20Automated%20Tests
- https://behat.cc/en/stable/configuration.html
- https://docs.behat.org/en/latest/user_guide/context.html
- https://www.jetbrains.com/help/phpstorm/run-debug-configuration-behat.html
- https://marketplace.visualstudio.com/items?itemName=beeblebrox3.behat-checker
---

# behat-config: Behat Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zimegIPqA5DUhnvdeKupVaovkE3fFlwGIvCNPj_2eONOuTCX_ipmX3GOe1U8dhC8GmwhWy7ZDUil3ukj7FtPQCs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：behat config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Behat configuration file was detected.

## PoC

```yaml
id: behat-config

info:
  name: Behat Configuration File - Detect
  author: DhiyaneshDK
  severity: medium
  description: Behat configuration file was detected.
  reference:
    - https://docs.behat.org/en/v2.5/guides/7.config.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"behat.yml"
  tags: exposure,behat,devops,cicd,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/behat.yml"
      - "{{BaseURL}}/behat.yml.dist"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'default:'
          - 'paths:'
          - 'suites:'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a3a0fdcbfc550b0cf51a8d575b8e13099923f650b94c2117942bb829454da5850220199243138f6e1fd010c89487398cf98fbe56b5c94f020a7a3fcc7627c9ab0756:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_behat-config-behat-configuration-file-detect.yaml`](../../pocs/2025/2025_behat-config-behat-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/behat-config.yaml
- https://docs.behat.org/en/latest/user_guide/configuration.html
- https://www.tenable.com/plugins/was/115092
- https://docs.behat.org/en/v2.5/guides/7.config.html
- https://behat-docs.readthedocs.io/en/v3.0/user_guide/configuration.html
- https://github.com/Cappricio-Securities/behat-config-leaks
- https://blogs.cappriciosec.com/application/181/behat-config-leaks%20-%20A%20Silent%20Threat%20to%20Your%20Automated%20Tests
- https://behat.cc/en/stable/configuration.html
- https://docs.behat.org/en/latest/user_guide/context.html
- https://www.jetbrains.com/help/phpstorm/run-debug-configuration-behat.html
- https://marketplace.visualstudio.com/items?itemName=beeblebrox3.behat-checker
