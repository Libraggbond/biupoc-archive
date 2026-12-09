---
title: 'laravel-telescope: Laravel Telescope Disclosure'
cve: ''
severity: 中危
type: ''
vendor: laravel
product: laravel-telescope
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/laravel-telescope.yaml
biupoc_url: https://poc.biu.life/ti/YN8SbR5JirqPFt-x44izy2hdt57OMQfvMhp4JVznBz5W8Cea7Gh8Pe6HCjM0-UbE9skCCe_nIxlLnz3r
references:
- https://beaglesecurity.com/blog/vulnerability/laravel-telescope-disclosure.html
- https://www.acunetix.com/vulnerabilities/web/laravel-telescope-open/
- https://laravel.com/docs/13.x/telescope
- https://github.com/laravel/telescope
- https://www.tenable.com/plugins/was/114405
- https://github.com/geeknik/the-nuclei-templates/blob/main/laravel-telescope.yaml
- https://s4e.io/tools/laravel-telescope-exposure-scanner
- https://laravel.com/docs/telescope
- https://www.linkedin.com/posts/mahbubhasan14_todayilearned-laravel-laraveltelescope-activity-7332851459467747328-Ndye
---

# laravel-telescope: Laravel Telescope Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YN8SbR5JirqPFt-x44izy2hdt57OMQfvMhp4JVznBz5W8Cea7Gh8Pe6HCjM0-UbE9skCCe_nIxlLnz3r) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：laravel-telescope
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Telescope provides insight into the requests coming into your application, exceptions, log entries, database queries, queued jobs, mail, notifications, cache operations, scheduled tasks, variable dumps, and more.

## PoC

```yaml
id: laravel-telescope

info:
  name: Laravel Telescope Disclosure
  author: geeknik
  severity: medium
  description: Telescope provides insight into the requests coming into your application, exceptions, log entries, database queries, queued jobs, mail, notifications, cache operations, scheduled tasks, variable dumps, and more.
  reference:
    - https://laravel.com/docs/8.x/telescope
  metadata:
    max-request: 1
  tags: laravel,disclosure,logs,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/telescope/requests"

    host-redirects: true
    matchers:
      - type: word
        words:
          - "<title>Telescope</title>"
          - "Requests"
          - "Commands"
          - "Schedule"
        condition: and
# digest: 4a0a00473045022062a245055b85872ebb61b45c6fb7539fb13ae414f464abf9e89d5a325135bf29022100b466f2dc860f39276ae691f618b5f18e4e582d8270869fada289a285e758b5a9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_laravel-telescope-laravel-telescope-disclosure.yaml`](../../pocs/2025/2025_laravel-telescope-laravel-telescope-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/laravel-telescope.yaml
- https://beaglesecurity.com/blog/vulnerability/laravel-telescope-disclosure.html
- https://www.acunetix.com/vulnerabilities/web/laravel-telescope-open/
- https://laravel.com/docs/13.x/telescope
- https://github.com/laravel/telescope
- https://www.tenable.com/plugins/was/114405
- https://github.com/geeknik/the-nuclei-templates/blob/main/laravel-telescope.yaml
- https://s4e.io/tools/laravel-telescope-exposure-scanner
- https://laravel.com/docs/telescope
- https://www.linkedin.com/posts/mahbubhasan14_todayilearned-laravel-laraveltelescope-activity-7332851459467747328-Ndye
