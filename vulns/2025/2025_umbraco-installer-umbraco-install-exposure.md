---
title: 'umbraco-installer: Umbraco Install - Exposure'
cve: ''
severity: 高危
type: ''
vendor: umbraco
product: umbraco-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/umbraco-installer.yaml
biupoc_url: https://poc.biu.life/ti/duse6uq_qHi4788z-6uBMlYrRk_7KFnfb3vWvO6vMze-Cy3TZDWbL2TvPC3QZu4-6Hjaf1hfmY7Mk5Fz
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/umbraco-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/umbraco/HacktoberfestActivityLog
- https://blog.detectify.com/product-updates/3x-more-subdomain-takeovers-now-discovered/
- https://security.snyk.io/vuln/SNYK-DOTNET-UMBRACOCMSCORE-8656574
---

# umbraco-installer: Umbraco Install - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/duse6uq_qHi4788z-6uBMlYrRk_7KFnfb3vWvO6vMze-Cy3TZDWbL2TvPC3QZu4-6Hjaf1hfmY7Mk5Fz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：umbraco-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Umbraco is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: umbraco-installer

info:
  name: Umbraco Install - Exposure
  author: DhiyaneshDk,stvnhrlnd
  severity: high
  description: Umbraco is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:umbraco:umbraco_cms:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: umbraco
    product: umbraco_cms
    shodan-query: title:"Install Umbraco"
  tags: misconfig,umbraco,install,oss,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install'
      - "{{BaseURL}}/umbraco/management/api/v1/server/status"


    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "Install Umbraco", "umbracoInstallPageBody")'
          - 'contains_all(body, "serverStatus", "Install")'
        condition: or

      - type: dsl
        dsl:
          - 'contains_any(header, "text/html", "application/json")'
          - 'status_code == 200 || status_code == 503'
        condition: and
# digest: 4b0a00483046022100aaf2548be45eb9da36cbc769e549487662bcd5dae1d264099e00748f6538f7bb022100e77ba7c82307677055920ee37ab0199d1ad6400c15034c67a4763f3499da8f2f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_umbraco-installer-umbraco-install-exposure.yaml`](../../pocs/2025/2025_umbraco-installer-umbraco-install-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/umbraco-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/umbraco-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/umbraco/HacktoberfestActivityLog
- https://blog.detectify.com/product-updates/3x-more-subdomain-takeovers-now-discovered/
- https://security.snyk.io/vuln/SNYK-DOTNET-UMBRACOCMSCORE-8656574
