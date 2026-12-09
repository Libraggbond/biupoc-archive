---
title: 'vagrantfile-exposure: Vagrantfile Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Vagrantfile
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vagrantfile-exposure.yaml
biupoc_url: https://poc.biu.life/ti/FZBnkDzlyqHFue8UCPwwIjjNM-xzKP_lO2NO1_sN3ODbMOFXt-s1uuyosJSbOcCNuuR58w
references:
- https://github.com/advisories/GHSA-hqp6-mjw3-f586
- https://www.rapid7.com/db/modules/exploit/multi/local/vagrant_synced_folder_vagrantfile_breakout/
- https://vulners.com/search/tags/virtual%20machine%20escape
- https://dorkfinder.com/
- https://advisories.gitlab.com/pkg/gem/vagrant/CVE-2025-34075/
- https://blog.devsecopsguides.com/p/attacking-vagrant
---

# vagrantfile-exposure: Vagrantfile Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FZBnkDzlyqHFue8UCPwwIjjNM-xzKP_lO2NO1_sN3ODbMOFXt-s1uuyosJSbOcCNuuR58w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Vagrantfile
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Vagrantfile is exposed to external users.

## PoC

```yaml
id: vagrantfile-exposure

info:
  name: Vagrantfile Exposure
  author: DhiyaneshDk
  severity: low
  description: Vagrantfile is exposed to external users.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Vagrantfile"
  tags: config,exposure,vagrant,oss,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/Vagrantfile"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "./vagrant/config/vagrant-local.yml"
          - "./vagrant/config/vagrant-local.example.yml"

      - type: word
        part: header
        words:
          - "application/json"
          - "text/html"
        negative: true
        condition: or

      - type: status
        status:
          - 200
# digest: 490a004630440220354c2f4fde8f4619fe9aaa86c798ff699108287dd5ceb70cfdb5e31571779e4f02203702e787c274163081428510debdf5fd4444ef74c4277d03cca430b9794547c6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vagrantfile-exposure-vagrantfile-exposure.yaml`](../../pocs/2025/2025_vagrantfile-exposure-vagrantfile-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vagrantfile-exposure.yaml
- https://github.com/advisories/GHSA-hqp6-mjw3-f586
- https://www.rapid7.com/db/modules/exploit/multi/local/vagrant_synced_folder_vagrantfile_breakout/
- https://vulners.com/search/tags/virtual%20machine%20escape
- https://dorkfinder.com/
- https://advisories.gitlab.com/pkg/gem/vagrant/CVE-2025-34075/
- https://blog.devsecopsguides.com/p/attacking-vagrant
