---
title: 'jira-setup: Atlassian JIRA Setup - Installer'
cve: ''
severity: 高危
type: ''
vendor: atlassian
product: Atlassian JIRA Setup
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/jira-setup.yaml
biupoc_url: https://poc.biu.life/ti/4vx9DzQs8TfojSuaEltXwnvz5M2shCNqDDFcOEDrOUWv4ZqAjJLXOT7sMZBaTZqXOx5YfKNW8xYcuvzkouP5JzaN
references:
- https://confluence.atlassian.com/jirasoftwareserver/installing-jira-software-938845212.html
- https://confluence.atlassian.com/adminjiraserver/installing-jira-applications-938846823.html
- https://www.atlassian.com/software/jira/download/data-center
- https://www.atlassian.com/software/jira/download-journey
- https://www.atlassian.com/software/jira/download-archives
- https://community.atlassian.com/t5/Jira-articles/How-to-Install-Jira-on-Windows/ba-p/2643967
- https://thejiraguy.com/2022/05/19/jira-on-windows/
- https://confluence.atlassian.com/adminjiraserver/installing-jira-applications-on-linux-938846841.html
- https://www.geeksforgeeks.org/how-to-download-and-install-jira-on-windows/
---

# jira-setup: Atlassian JIRA Setup - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4vx9DzQs8TfojSuaEltXwnvz5M2shCNqDDFcOEDrOUWv4ZqAjJLXOT7sMZBaTZqXOx5YfKNW8xYcuvzkouP5JzaN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Atlassian JIRA Setup
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Atlassian JIRA is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: jira-setup

info:
  name: Atlassian JIRA Setup - Installer
  author: ritikchaddha
  severity: high
  description: Atlassian JIRA is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:atlassian:jira:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: atlassian
    product: jira
    shodan-query: title:"JIRA - JIRA setup"
  tags: misconfig,jira,atlassian,installer,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - '{{BaseURL}}/secure/SetupMode!default.jspa'

    stop-at-first-match: true
    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'JIRA - JIRA setup'
          - 'jira.webresources:jira-setup"'
        case-insensitive: true
        condition: or

      - type: status
        status:
          - 200
# digest: 490a0046304402204ac4ee6fed7732c94e2d610822d322aca0faaef89d4916c933f7bb6d320d9cbf02201b35f355ee5df029ebd92e139ec31073499e30fa20d1b5825d9b4cdd81c04401:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jira-setup-atlassian-jira-setup-installer.yaml`](../../pocs/2025/2025_jira-setup-atlassian-jira-setup-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/jira-setup.yaml
- https://confluence.atlassian.com/jirasoftwareserver/installing-jira-software-938845212.html
- https://confluence.atlassian.com/adminjiraserver/installing-jira-applications-938846823.html
- https://www.atlassian.com/software/jira/download/data-center
- https://www.atlassian.com/software/jira/download-journey
- https://www.atlassian.com/software/jira/download-archives
- https://community.atlassian.com/t5/Jira-articles/How-to-Install-Jira-on-Windows/ba-p/2643967
- https://thejiraguy.com/2022/05/19/jira-on-windows/
- https://confluence.atlassian.com/adminjiraserver/installing-jira-applications-on-linux-938846841.html
- https://www.geeksforgeeks.org/how-to-download-and-install-jira-on-windows/
