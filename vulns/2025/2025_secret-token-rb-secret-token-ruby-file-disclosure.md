---
title: 'secret-token-rb: Secret Token Ruby - File Disclosure'
cve: ''
severity: 中危
type: ''
vendor: rubyonrails
product: secret token rb
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/secret-token-rb.yaml
biupoc_url: https://poc.biu.life/ti/0vK9ML7mw5xE7M6zJlZ3ygIzi4kFBAPj2o3voeebZajQgeVjF2S0vcmCY8S5LH79OWR3imr3NbTb7a2xZWqj9JKe1kqewQ
references:
- https://www.acunetix.com/vulnerabilities/web/ruby-on-rails-weak-known-secret-token/
- https://www.scribd.com/document/750003702/nykaa
- https://lists.fedoraproject.org/archives/list/aeolus-devel@lists.fedorahosted.org/thread/5YXV33ZXTVC2URI2UWQGLAYL7RYT5JXM/
- https://community.theforeman.org/t/katello-devel-activerecord-sql-injection-and-secret-token-rb/824
- https://hackerone.com/reports/262620
- https://advisories.gitlab.com/gem/fat_free_crm/CVE-2013-7222/
---

# secret-token-rb: Secret Token Ruby - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0vK9ML7mw5xE7M6zJlZ3ygIzi4kFBAPj2o3voeebZajQgeVjF2S0vcmCY8S5LH79OWR3imr3NbTb7a2xZWqj9JKe1kqewQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：secret token rb
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ruby Secret token is exposed.

## PoC

```yaml
id: secret-token-rb

info:
  name: Secret Token Ruby - File Disclosure
  author: DhiyaneshDK
  severity: medium
  description: Ruby Secret token is exposed.
  classification:
    cpe: cpe:2.3:a:rubyonrails:rails:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 3
    vendor: rubyonrails
    product: rails
    google-query: intitle:"index of" "secret_token.rb"
  tags: redmine,devops,exposure,ruby,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/secret_token.rb"
      - "{{BaseURL}}/config/initializers/secret_token.rb"
      - "{{BaseURL}}/redmine/config/initializers/secret_token.rb"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '::Application.config.secret'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c58084ffb0d8a6cd8845df62e19efddc6328dea0f9ae732d2ea0a3abafe8caa60220117988f1fbd47d26788232646f290ced5b83af199b398127b18ab7af0b778b56:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_secret-token-rb-secret-token-ruby-file-disclosure.yaml`](../../pocs/2025/2025_secret-token-rb-secret-token-ruby-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/secret-token-rb.yaml
- https://www.acunetix.com/vulnerabilities/web/ruby-on-rails-weak-known-secret-token/
- https://www.scribd.com/document/750003702/nykaa
- https://lists.fedoraproject.org/archives/list/aeolus-devel@lists.fedorahosted.org/thread/5YXV33ZXTVC2URI2UWQGLAYL7RYT5JXM/
- https://community.theforeman.org/t/katello-devel-activerecord-sql-injection-and-secret-token-rb/824
- https://hackerone.com/reports/262620
- https://advisories.gitlab.com/gem/fat_free_crm/CVE-2013-7222/
