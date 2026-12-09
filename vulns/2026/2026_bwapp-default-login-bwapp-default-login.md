---
title: 'bwapp-default-login: bWAPP Default Login'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ''
published: '2026-11-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/bwapp/bwapp-default-login.yaml
biupoc_url: https://poc.biu.life/ti/Mjg9wYzsx0O_pm5JaaSpwl-br-3TeI0XIohOsRXE7XzByG0M8FipzKUsp-U15Y4FkyL8utSefbEB
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/bwapp/bwapp-default-login.yaml
---

# bwapp-default-login: bWAPP Default Login

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mjg9wYzsx0O_pm5JaaSpwl-br-3TeI0XIohOsRXE7XzByG0M8FipzKUsp-U15Y4FkyL8utSefbEB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **收录日期**：2026-11-09
- **PoC 状态**：Public

## 描述

bWAPP (buggy Web Application) is a deliberately vulnerable test application for security training. The default credentials (bee:bug) are part of the intended security testing scenario and grant access to all vulnerable modules.

## PoC

```yaml
id: bwapp-default-login

info:
  name: bWAPP Default Login
  author: ayoubbuilds
  severity: critical
  description: bWAPP (buggy Web Application) is a deliberately vulnerable test application for security training. The default credentials (bee:bug) are part of the intended security testing scenario and grant access to all vulnerable modules.
  reference:
    - https://itsecgames.com/
  classification:
    cwe-id: CWE-798
  metadata:
    max-request: 1
  tags: bwapp,default-login,vuln

http:
  - raw:
      - |
        POST /login.php HTTP/1.1
        Host: {{Hostname}}
        Content-Type: application/x-www-form-urlencoded
        Connection: close

        login={{username}}&password={{password}}&form=login

    payloads:
      username:
        - bee
      password:
        - bug
    attack: pitchfork

    host-redirects: true
    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Welcome Bee"
          - "Change Password</a>"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502210083eb5cfc47fd4d1a3c127ace700e26e797c126d16961317429ac6c9c81ceb1fe02203ee581beeec28026534541f1d96fdf4e2d651fbcb64b8ade88a0cf9bba0c0ade:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_bwapp-default-login-bwapp-default-login.yaml`](../../pocs/2026/2026_bwapp-default-login-bwapp-default-login.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/bwapp/bwapp-default-login.yaml
