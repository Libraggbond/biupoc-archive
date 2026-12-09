---
title: 'config-rb: Ruby Configuration File - Detect'
cve: ''
severity: ''
type: ''
vendor: ''
product: config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-rb.yaml
biupoc_url: https://poc.biu.life/ti/pVEoRz6vreE0lWb8aHYG4sz13oYJpEHDY6ZZ01xi4HMg0-naMfeky6_9tU-pWHLNoMSlgH6zS9hedYorM4eZ
references:
- https://github.com/rubyconfig/config
- https://guides.rubyonrails.org/configuring.html
- https://stackoverflow.com/questions/16990126/where-is-the-file-that-generates-the-config-rb-file
- https://docs.appsignal.com/ruby/configuration.html
- https://evilmartians.com/chronicles/anyway-config-keep-your-ruby-configuration-sane
- https://joyofrails.com/articles/mastering-custom-configuration-in-rails
- https://api.rubyonrails.org/classes/Rails/Application/Configuration.html
- https://dev.to/vvo/secrets-environment-variables-config-files-the-ruby-on-rails-case-433f
- https://docs.ruby-lang.org/en/master/Gem/ConfigFile.html
- https://bundler.io/man/bundle-config.1.html
---

# config-rb: Ruby Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pVEoRz6vreE0lWb8aHYG4sz13oYJpEHDY6ZZ01xi4HMg0-naMfeky6_9tU-pWHLNoMSlgH6zS9hedYorM4eZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Multiple Ruby configuration files were detected.

## PoC

```yaml
id: config-rb

info:
  name: Ruby Configuration File - Detect
  author: DhiyaneshDK
  severity: unknown
  description: Multiple Ruby configuration files were detected.
  metadata:
    verified: true
    max-request: 3
    shodan-query: html:"config.rb"
  tags: ruby,devops,exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config.rb"
      - "{{BaseURL}}/.chef/config.rb"
      - "{{BaseURL}}/assets/config.rb"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'images_dir'
          - 'css_dir'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402207358f896e208480399e21a8f0f86d8078a2705dc43b27cae05469c345f6adfa502206cc9319d987e385a7b94794b8fe3b1b908c9d27df6dca10576b126f0cd109401:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_config-rb-ruby-configuration-file-detect.yaml`](../../pocs/2025/2025_config-rb-ruby-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-rb.yaml
- https://github.com/rubyconfig/config
- https://guides.rubyonrails.org/configuring.html
- https://stackoverflow.com/questions/16990126/where-is-the-file-that-generates-the-config-rb-file
- https://docs.appsignal.com/ruby/configuration.html
- https://evilmartians.com/chronicles/anyway-config-keep-your-ruby-configuration-sane
- https://joyofrails.com/articles/mastering-custom-configuration-in-rails
- https://api.rubyonrails.org/classes/Rails/Application/Configuration.html
- https://dev.to/vvo/secrets-environment-variables-config-files-the-ruby-on-rails-case-433f
- https://docs.ruby-lang.org/en/master/Gem/ConfigFile.html
- https://bundler.io/man/bundle-config.1.html
