---
title: 'rails-debug-mode: Rails Debug Mode'
cve: ''
severity: 中危
type: ''
vendor: ''
product: rails-debug-mode
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/rails-debug-mode.yaml
biupoc_url: https://poc.biu.life/ti/dLqfWJzywoLVVI-CAsdFZRN-MTyyNS4a_LGEybGEod5YAsf-sZENLn81CWxG4oCNoWcnHA
references:
- https://guides.rubyonrails.org/debugging_rails_applications.html
- https://beaglesecurity.com/blog/vulnerability/rails-debug-mode-enabled.html
- https://stackoverflow.com/questions/26711173/how-to-debug-using-rails-console-and-puts-in-application
- https://rahul-arora.medium.com/debugging-ruby-on-rails-server-in-vs-code-819b45113e78
- https://github.com/ruby/debug
- https://hackerone.com/reports/1874836
- https://www.akto.io/test/rails-debug-mode-enabled
- https://dev.to/joshdevhub/connecting-debugger-to-rails-applications-2p4p
---

# rails-debug-mode: Rails Debug Mode

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dLqfWJzywoLVVI-CAsdFZRN-MTyyNS4a_LGEybGEod5YAsf-sZENLn81CWxG4oCNoWcnHA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：rails-debug-mode
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Rails debug mode is enabled.

## PoC

```yaml
id: rails-debug-mode

info:
  name: Rails Debug Mode
  author: pdteam
  severity: medium
  description: Rails debug mode is enabled.
  metadata:
    max-request: 1
  tags: debug,rails,exposure,intrusive,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/{{randstr}}"

    matchers:
      - type: word
        part: body
        words:
          - "Rails.root:"
          - "Action Controller: Exception caught"
        condition: and
# digest: 490a0046304402207358911b14acd235da4e13049cee3dca4a467632204115665ecb6d2b12a65eb10220434d86d1f2be6c13f93f50ad8f8715019b1c95b763d33102395bcacf9564e8cf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rails-debug-mode-rails-debug-mode.yaml`](../../pocs/2025/2025_rails-debug-mode-rails-debug-mode.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/rails-debug-mode.yaml
- https://guides.rubyonrails.org/debugging_rails_applications.html
- https://beaglesecurity.com/blog/vulnerability/rails-debug-mode-enabled.html
- https://stackoverflow.com/questions/26711173/how-to-debug-using-rails-console-and-puts-in-application
- https://rahul-arora.medium.com/debugging-ruby-on-rails-server-in-vs-code-819b45113e78
- https://github.com/ruby/debug
- https://hackerone.com/reports/1874836
- https://www.akto.io/test/rails-debug-mode-enabled
- https://dev.to/joshdevhub/connecting-debugger-to-rails-applications-2p4p
