---
title: 'leantime-install-page-exposed: Leantime - Unfinished Installation'
cve: ''
severity: 高危
type: ''
vendor: leantime
product: Leantime
published: '2026-04-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/leantime-install-page-exposed.yaml
biupoc_url: https://poc.biu.life/ti/k8soDKVcuBS7eibYqZHfRTFAlYBcBaMSccYX4vJk9IWBIv8_7US9gXTI6cU1DwvKSZfAkgKfCK80BkaD8Jj-_bHLETQdSq-iCICHgAU_7jE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/leantime-install-page-exposed.yaml
- https://pentest-tools.com/vulnerabilities-exploits/leantime-unfinished-installation_29173
- https://s4e.io/tools/leantime-unfinished-installation-detection-scanner
- https://docs.leantime.io/installation/common-issues
- https://github.com/Leantime/leantime/issues/3029
- https://docs.leantime.io/installation/package-installation
- https://community.opalstack.com/d/1323-leantime-installation
- https://github.com/Leantime/leantime/issues/3006
- https://docs.leantime.io/installation/installation-types
---

# leantime-install-page-exposed: Leantime - Unfinished Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k8soDKVcuBS7eibYqZHfRTFAlYBcBaMSccYX4vJk9IWBIv8_7US9gXTI6cU1DwvKSZfAkgKfCK80BkaD8Jj-_bHLETQdSq-iCICHgAU_7jE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Leantime
- **收录日期**：2026-04-16
- **PoC 状态**：Public

## 描述

Detected a Leantime instance identified with the setup installation page accessible at /install, enabling unauthenticated users to create the first administrator account and configure the database.

## PoC

```yaml
id: leantime-install-page-exposed

info:
  name: Leantime - Unfinished Installation
  author: 0x_Akoko
  severity: high
  description: |
   Detected a Leantime instance identified with the setup installation page accessible at /install, enabling unauthenticated users to create the first administrator account and configure the database.
  reference:
    - https://github.com/leantime/leantime
    - https://docs.leantime.io/installation/package-installation
  metadata:
    verified: true
    max-request: 1
    vendor: leantime
    product: leantime
    shodan-query: html:"Leantime" http.title:"Leantime"
    fofa-query: title="Leantime" && body="leantime-version"
  tags: misconfig,install,exposure,leantime

http:
  - method: GET
    path:
      - "{{BaseURL}}/install"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "leantime-version", "create an administrator account")'
          - 'contains(content_type, "text/html")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a00473045022014480baafee16dc7853cecccce4dd40dee23648a9434d6a3bdba7875bad27134022100a0b71a1b7667ae7e6bc4eca35e07f1bbdb315c784be2b7ee156f65906b3170f1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_leantime-install-page-exposed-leantime-unfinished-installation.yaml`](../../pocs/2026/2026_leantime-install-page-exposed-leantime-unfinished-installation.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/leantime-install-page-exposed.yaml
- https://pentest-tools.com/vulnerabilities-exploits/leantime-unfinished-installation_29173
- https://s4e.io/tools/leantime-unfinished-installation-detection-scanner
- https://docs.leantime.io/installation/common-issues
- https://github.com/Leantime/leantime/issues/3029
- https://docs.leantime.io/installation/package-installation
- https://community.opalstack.com/d/1323-leantime-installation
- https://github.com/Leantime/leantime/issues/3006
- https://docs.leantime.io/installation/installation-types
