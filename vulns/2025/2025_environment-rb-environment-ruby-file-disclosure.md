---
title: 'environment-rb: Environment Ruby File Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ruby-lang
product: Environment Ruby
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/environment-rb.yaml
biupoc_url: https://poc.biu.life/ti/OtrDFnvWJOuFF63Y3ziL1WCRHWdwZBHH-7jmFoebObdBmVmYgmQzgYKFSLfpcEOaSAA-7HCdswNX4-GNQEyY
references:
- https://www.akto.io/test/config-ruby-file-disclosure
- https://deepsource.com/directory/ruby/issues/RB-A1003
- https://github.com/mpgn/CVE-2019-5418
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/ruby-on-rails-file-content-disclosure-cve-2019-5418
- https://zhuzhuuu.com/pentesting-lab/2019-04/ruby-on-rail-arbitrary-file-content-disclosure-CVE-2019-5418
- https://www.thezdi.com/blog/2019/6/20/remote-code-execution-via-ruby-on-rails-active-storage-insecure-deserialization
---

# environment-rb: Environment Ruby File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OtrDFnvWJOuFF63Y3ziL1WCRHWdwZBHH-7jmFoebObdBmVmYgmQzgYKFSLfpcEOaSAA-7HCdswNX4-GNQEyY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Environment Ruby
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ruby environment file is exposed.

## PoC

```yaml
id: environment-rb

info:
  name: Environment Ruby File Disclosure
  author: DhiyaneshDK
  severity: medium
  description: Ruby environment file is exposed.
  classification:
    cpe: cpe:2.3:a:ruby-lang:ruby:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 3
    vendor: ruby-lang
    product: ruby
    google-query: intitle:"index of" "environment.rb"
  tags: ruby,devops,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/environment.rb"
      - "{{BaseURL}}/config/environment.rb"
      - "{{BaseURL}}/redmine/config/environment.rb"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '# Load the Rails application.'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f834bd7279d1f96d6f3f34e96d510c21f722a0fc172c58ac992bb1e01ea917b5022100cfa53db538cdefbd353b8dab25ed21ff6cedff7e8dbb47587518578b3cda78a2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_environment-rb-environment-ruby-file-disclosure.yaml`](../../pocs/2025/2025_environment-rb-environment-ruby-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/environment-rb.yaml
- https://www.akto.io/test/config-ruby-file-disclosure
- https://deepsource.com/directory/ruby/issues/RB-A1003
- https://github.com/mpgn/CVE-2019-5418
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/ruby-on-rails-file-content-disclosure-cve-2019-5418
- https://zhuzhuuu.com/pentesting-lab/2019-04/ruby-on-rail-arbitrary-file-content-disclosure-CVE-2019-5418
- https://www.thezdi.com/blog/2019/6/20/remote-code-execution-via-ruby-on-rails-active-storage-insecure-deserialization
