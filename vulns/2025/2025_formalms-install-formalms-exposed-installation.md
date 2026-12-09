---
title: 'formalms-install: Formalms Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Formalms
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/formalms-install.yaml
biupoc_url: https://poc.biu.life/ti/_dSrKYCTgrGrA_WewW-HZfZmEN30lpi-LOYP5ga_rLslMyUaogWp4_2yD-EhKBhyLPULg81h6mvzEC-zjA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.7.3
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://gist.github.com/rakibulinux/0fb1b9a8012e0feee84fff86bfedaeb4
- https://docs2.formalms.org/books/reference-guide/page/installation-and-upgrade
- https://sourceforge.net/projects/forma/
- https://www.exploit-db.com/exploits/49197
- https://gist.github.com/RazgulTraka/42aa46a3a49a7a75ec41c575bfa4e4b6
- https://hub.docker.com/r/nicholaswilde/formalms
- https://www.formalms.org/
- https://docs2.formalms.org/books/reference-guide/chapter/forma-lms-basics
---

# formalms-install: Formalms Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_dSrKYCTgrGrA_WewW-HZfZmEN30lpi-LOYP5ga_rLslMyUaogWp4_2yD-EhKBhyLPULg81h6mvzEC-zjA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Formalms
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Formalms Installation is exposed.

## PoC

```yaml
id: formalms-install

info:
  name: Formalms Exposed Installation
  author: princechaddha
  severity: high
  description: Formalms Installation is exposed.
  metadata:
    max-request: 1
  tags: misconfig,formalms,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>forma.lms installer</title>'
          - '<h1>forma.lms - Installation</h1>'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502203c0ad478cbe67ce9a6be5926d82f52ed547a36572b83ab8097f94be6a8d330560221009be61b2ecc9191ce7c1f856e4d375f7e84c22a1f89f0ae98c979d6ada1519685:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_formalms-install-formalms-exposed-installation.yaml`](../../pocs/2025/2025_formalms-install-formalms-exposed-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/formalms-install.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.7.3
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://gist.github.com/rakibulinux/0fb1b9a8012e0feee84fff86bfedaeb4
- https://docs2.formalms.org/books/reference-guide/page/installation-and-upgrade
- https://sourceforge.net/projects/forma/
- https://www.exploit-db.com/exploits/49197
- https://gist.github.com/RazgulTraka/42aa46a3a49a7a75ec41c575bfa4e4b6
- https://hub.docker.com/r/nicholaswilde/formalms
- https://www.formalms.org/
- https://docs2.formalms.org/books/reference-guide/chapter/forma-lms-basics
