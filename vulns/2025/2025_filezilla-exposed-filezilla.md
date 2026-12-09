---
title: 'filezilla-exposed: Filezilla'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Filezilla
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/filezilla.yaml
biupoc_url: https://poc.biu.life/ti/boFNJEg_lcVVMzzqmniypvkIABZtTVlMCKIu9vH2j8_cC6DP4sYG1uAjf1oj5g
references:
- https://github.com/projectdiscovery/nuclei/issues/299
- https://www.scribd.com/document/750003702/nykaa
- https://filezilla-project.org/
- https://en.wikipedia.org/wiki/FileZilla
- https://filezillapro.com/
- https://wiki.filezilla-project.org/FAQ
- https://forum.filezilla-project.org/
- https://www.reddit.com/r/sysadmin/comments/mdg1rq/filezilla_now_contains_adware_if_you_download/
- https://security.it.miami.edu/stay-safe/sec-articles/filezilla-issues/index.html
---

# filezilla-exposed: Filezilla

> 数据来源：[BiuPoC](https://poc.biu.life/ti/boFNJEg_lcVVMzzqmniypvkIABZtTVlMCKIu9vH2j8_cC6DP4sYG1uAjf1oj5g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Filezilla
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Filezilla internal file is exposed.

## PoC

```yaml
id: filezilla-exposed

info:
  name: Filezilla
  author: amsda
  severity: medium
  description: Filezilla internal file is exposed.
  metadata:
    max-request: 3
  tags: exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/filezilla.xml"
      - "{{BaseURL}}/sitemanager.xml"
      - "{{BaseURL}}/FileZilla.xml"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<FileZilla"
          - "<Servers>"
        condition: and

      - type: word
        words:
          - xml
        part: header

      - type: status
        status:
          - 200
# digest: 490a00463044022056b2979ba91c8afb922a2cf78bc787f48d0f896b4e2e4d45a9a9a268671634e002204d0210ef14fcc473ea91ef489821db105e45b6d0736fc5a540e0e0d52a0e6ad2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_filezilla-exposed-filezilla.yaml`](../../pocs/2025/2025_filezilla-exposed-filezilla.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/filezilla.yaml
- https://github.com/projectdiscovery/nuclei/issues/299
- https://www.scribd.com/document/750003702/nykaa
- https://filezilla-project.org/
- https://en.wikipedia.org/wiki/FileZilla
- https://filezillapro.com/
- https://wiki.filezilla-project.org/FAQ
- https://forum.filezilla-project.org/
- https://www.reddit.com/r/sysadmin/comments/mdg1rq/filezilla_now_contains_adware_if_you_download/
- https://security.it.miami.edu/stay-safe/sec-articles/filezilla-issues/index.html
