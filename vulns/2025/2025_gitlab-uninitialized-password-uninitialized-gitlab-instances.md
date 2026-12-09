---
title: 'gitlab-uninitialized-password: Uninitialized GitLab instances'
cve: ''
severity: 高危
type: ''
vendor: gitlab
product: gitlab
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitlab/gitlab-uninitialized-password.yaml
biupoc_url: https://poc.biu.life/ti/-pLtmmYlOkd-nw7tj4qXon8sZofiS0kIlkAAvyImPD2Ire_9r58wfs5B9UN62O8HsI-7E0G5cRFpj7gPQtOIuhyo9HFf-8lbxyb4
references:
- https://www.youtube.com/watch?v=qlt-kFFmO2o
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.8.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/gitlab/gitlab-uninitialized-password.yaml
- https://www.ddosi.org/afrog/
- https://www.ddosi.org/one-fox-v5/
---

# gitlab-uninitialized-password: Uninitialized GitLab instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-pLtmmYlOkd-nw7tj4qXon8sZofiS0kIlkAAvyImPD2Ire_9r58wfs5B9UN62O8HsI-7E0G5cRFpj7gPQtOIuhyo9HFf-8lbxyb4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gitlab
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Prior to version 14, GitLab installations required a root password to beset via the web UI. If the administrator skipped this step, any visitorcould set a password and control the instance.

## PoC

```yaml
id: gitlab-uninitialized-password

info:
  name: Uninitialized GitLab instances
  author: GitLab Red Team
  severity: high
  description: |
    Prior to version 14, GitLab installations required a root password to be
    set via the web UI. If the administrator skipped this step, any visitor
    could set a password and control the instance.
  reference:
    - https://gitlab.com/gitlab-org/gitlab/-/issues/211328
    - https://gitlab.com/gitlab-org/omnibus-gitlab/-/merge_requests/5331
    - https://docs.gitlab.com/omnibus/installation/#set-up-the-initial-password
  metadata:
    max-request: 1
    shodan-query: http.title:"GitLab"
  tags: gitlab,misconfig,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/users/sign_in"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Change your password'
          - 'New password'
          - 'Confirm new password'
        condition: and

      - type: word
        part: header
        words:
          - 'gitlab_session'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502210099e3db92b871a832b898cf43f23f6fde88e6f8b43f4d02f3445f397b30fcc20602206d0e806b4d54131e7ad3a97a3353da893b7cc4653ff33609ec7f01122b4247bd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gitlab-uninitialized-password-uninitialized-gitlab-instances.yaml`](../../pocs/2025/2025_gitlab-uninitialized-password-uninitialized-gitlab-instances.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitlab/gitlab-uninitialized-password.yaml
- https://www.youtube.com/watch?v=qlt-kFFmO2o
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.8.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/gitlab/gitlab-uninitialized-password.yaml
- https://www.ddosi.org/afrog/
- https://www.ddosi.org/one-fox-v5/
