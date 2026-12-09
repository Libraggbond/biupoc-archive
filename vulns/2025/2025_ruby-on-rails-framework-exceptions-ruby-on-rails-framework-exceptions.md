---
title: 'ruby-on-rails-framework-exceptions: Ruby on Rails Framework Exceptions'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Ruby on Rails Framework
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/ruby-on-rails-framework-exceptions.yaml
biupoc_url: https://poc.biu.life/ti/4xNHjypcxp010arZu6QMG-MB7nMHiHiYuiqw0qJPZAGJH-MY4Z00hQxUy4ZPrRw5n1G6zmL1wR7oGXuNu3cZlmPki3mRV7paugofCpgc
references:
- https://sigma.nasbench.dev/rules/0d2c3d4c-4b48-4ac3-8f23-ea845746bb1a
- https://github.com/ControlCompass/ControlCompass.github.io/blob/main/resources/T1190.md
- https://detection.fyi/tags/attack.t1190/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/ruby-on-rails-framework-exceptions.yaml
- https://misp-galaxy.org/sigma-rules/
- https://explore.ontolocy.com/mitre-attack/techniques/attack-pattern--3f886f2a-874f-4333-b794-aa6075009b1c/
- https://github.com/dstaulcu/TA-Sigma-Searches/blob/master/default/savedsearches.conf
---

# ruby-on-rails-framework-exceptions: Ruby on Rails Framework Exceptions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4xNHjypcxp010arZu6QMG-MB7nMHiHiYuiqw0qJPZAGJH-MY4Z00hQxUy4ZPrRw5n1G6zmL1wR7oGXuNu3cZlmPki3mRV7paugofCpgc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Ruby on Rails Framework
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects suspicious Ruby on Rails exceptions that could indicate exploitation attempts

## PoC

```yaml
id: ruby-on-rails-framework-exceptions

info:
  name: Ruby on Rails Framework Exceptions
  author: geeknik
  severity: medium
  description: Detects suspicious Ruby on Rails exceptions that could indicate exploitation attempts
  reference:
    - http://edgeguides.rubyonrails.org/security.html
    - http://guides.rubyonrails.org/action_controller_overview.html
    - https://stackoverflow.com/questions/25892194/does-rails-come-with-a-not-authorized-exception
    - https://github.com/rails/rails/blob/master/actionpack/lib/action_dispatch/middleware/exception_wrapper.rb
  tags: file,logs,ruby,rails
file:
  - extensions:
      - all

    extractors:
      - type: regex
        name: exception
        part: body
        regex:
          - 'ActionController\:\:InvalidAuthenticityToken'
          - 'ActionController::InvalidCrossOriginRequest'
          - 'ActionController::MethodNotAllowed'
          - 'ActionController::BadRequest'
          - 'ActionController::ParameterMissing'
# digest: 4b0a00483046022100bb9e711f4d48a398212ba981e7fab0c7de159c515ebdb47d22230c562ef2fd140221008a433ebea90c2bed4fefb630f620a0feb1c037b5e68892b3acf19bcb9763c307:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ruby-on-rails-framework-exceptions-ruby-on-rails-framework-exceptions.yaml`](../../pocs/2025/2025_ruby-on-rails-framework-exceptions-ruby-on-rails-framework-exceptions.yaml)


## 参考链接

- https://sigma.nasbench.dev/rules/0d2c3d4c-4b48-4ac3-8f23-ea845746bb1a
- https://github.com/ControlCompass/ControlCompass.github.io/blob/main/resources/T1190.md
- https://detection.fyi/tags/attack.t1190/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/ruby-on-rails-framework-exceptions.yaml
- https://misp-galaxy.org/sigma-rules/
- https://explore.ontolocy.com/mitre-attack/techniques/attack-pattern--3f886f2a-874f-4333-b794-aa6075009b1c/
- https://github.com/dstaulcu/TA-Sigma-Searches/blob/master/default/savedsearches.conf
