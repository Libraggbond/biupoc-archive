---
title: 'projectsend-installer: ProjectSend Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: projectsend
product: projectsend-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/projectsend-installer.yaml
biupoc_url: https://poc.biu.life/ti/21S-dc-Cn4pcYmTMsEvJWYkbFaH24Pnf9F5aR163XcM1GlXmrSX3Msk7A5-aFdY7XE15364VYnV4xF82iRn0dubeMjLSNwOQi5HrxNo
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/projectsend-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://www.projectsend.org/
- https://github.com/projectsend/projectsend
---

# projectsend-installer: ProjectSend Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/21S-dc-Cn4pcYmTMsEvJWYkbFaH24Pnf9F5aR163XcM1GlXmrSX3Msk7A5-aFdY7XE15364VYnV4xF82iRn0dubeMjLSNwOQi5HrxNo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：projectsend-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed ProjectSend installation page.

## PoC

```yaml
id: projectsend-installer

info:
  name: ProjectSend Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed ProjectSend installation page.
  reference:
    - https://www.projectsend.org/
  classification:
    cpe: cpe:2.3:a:projectsend:projectsend:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: projectsend
    product: projectsend
    shodan-query: html:"ProjectSend setup"
  tags: misconfig,install,exposure,projectsend,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/index.php"
      - "{{BaseURL}}/install/make-config.php"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Install &raquo; ProjectSend"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100fbae1b85534945f6598e7a9d3bd33bfbfe2a2a0bf28c8d478ed0670e07b74515022100e28093d085de9e1c79b89b598e19553b4965776995b271bd77e86ed83201ba52:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_projectsend-installer-projectsend-installation-page-exposure.yaml`](../../pocs/2025/2025_projectsend-installer-projectsend-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/projectsend-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/projectsend-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://www.projectsend.org/
- https://github.com/projectsend/projectsend
