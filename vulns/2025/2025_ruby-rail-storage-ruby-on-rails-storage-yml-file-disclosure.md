---
title: 'ruby-rail-storage: Ruby on Rails storage.yml File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: rubyonrails
product: ruby rail storage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/ruby-rail-storage.yaml
biupoc_url: https://poc.biu.life/ti/pyJ4IPW728eypdM0d1KTLSrsdQrXx8LLnAW8GoS6W1DNK02OcXv3zCxT019dSjpK8zKI_B_LINzrQNA58DRGuYVScrbFmo_1J1o1VA
references:
- https://guides.rubyonrails.org/active_storage_overview.html
- https://www.thezdi.com/blog/2019/6/20/remote-code-execution-via-ruby-on-rails-active-storage-insecure-deserialization
- https://www.herodevs.com/vulnerability-directory/cve-2020-8162
- https://groups.google.com/g/rubyonrails-security/c/IsQKvDqZdKw
- https://groups.google.com/g/rubyonrails-security/c/pFRKI96Sm8Q
---

# ruby-rail-storage: Ruby on Rails storage.yml File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pyJ4IPW728eypdM0d1KTLSrsdQrXx8LLnAW8GoS6W1DNK02OcXv3zCxT019dSjpK8zKI_B_LINzrQNA58DRGuYVScrbFmo_1J1o1VA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ruby rail storage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ruby on Rails storage.yml file is disclosed.

## PoC

```yaml
id: ruby-rail-storage

info:
  name: Ruby on Rails storage.yml File Disclosure
  author: DhiyaneshDK
  severity: low
  description: Ruby on Rails storage.yml file is disclosed.
  classification:
    cpe: cpe:2.3:a:rubyonrails:rails:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 4
    vendor: rubyonrails
    product: rails
    google-query: intitle:"index of" storage.yml
  tags: exposure,ruby,devops,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/storage.yml"
      - "{{BaseURL}}/config/storage.yml"
      - "{{BaseURL}}/ruby/config/storage.yml"
      - "{{BaseURL}}/railsapp/config/storage.yml"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'service:'
          - 'local:'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"
          - "text/html"
        negative: true
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402201bda47f4b9206d98a038c0f823a990c8fa935a5bf25e014e145a5ef100e833e902202d8e7da1dcda64849a997ad422f783a1be00e9f24a9efb2f42744d0f48fa2dbb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ruby-rail-storage-ruby-on-rails-storage-yml-file-disclosure.yaml`](../../pocs/2025/2025_ruby-rail-storage-ruby-on-rails-storage-yml-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/ruby-rail-storage.yaml
- https://guides.rubyonrails.org/active_storage_overview.html
- https://www.thezdi.com/blog/2019/6/20/remote-code-execution-via-ruby-on-rails-active-storage-insecure-deserialization
- https://www.herodevs.com/vulnerability-directory/cve-2020-8162
- https://groups.google.com/g/rubyonrails-security/c/IsQKvDqZdKw
- https://groups.google.com/g/rubyonrails-security/c/pFRKI96Sm8Q
