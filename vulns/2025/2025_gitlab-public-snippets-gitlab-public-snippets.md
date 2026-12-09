---
title: 'gitlab-public-snippets: GitLab public snippets'
cve: ''
severity: 高危
type: ''
vendor: gitlab
product: gitlab public snippets
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/gitlab-public-snippets.yaml
biupoc_url: https://poc.biu.life/ti/qQ-BPtWvHlPlpXFJUBFYrDkZtZ9vFTLHUXq3zdhZR95p3h0jh3DbMFOsBuiO6fLgUqN-V2P8oWLZR14
references:
- https://docs.gitlab.com/user/snippets/
- https://gitlab.com/explore/snippets
- https://docs.gitlab.com/api/project_snippets/
- https://gitlab.com/gitlab-org/gitlab/-/issues/520113
- https://forum.gitlab.com/t/using-public-snippets-in-multiple-projects/8023
- https://python-gitlab.readthedocs.io/en/stable/gl_objects/snippets.html
- https://www.tenable.com/plugins/was/114619
- https://gitlab.com/gitlab-org/gitlab/-/issues/15308
- https://stackoverflow.com/questions/59970106/how-to-get-the-public-snippets-of-a-project-without-authentication
- https://gitlab.com/gitlab-org/gitlab/-/blob/43ca2fa350827ee1ba162382fc204ae7a8690a27/doc/user/snippets.md
---

# gitlab-public-snippets: GitLab public snippets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qQ-BPtWvHlPlpXFJUBFYrDkZtZ9vFTLHUXq3zdhZR95p3h0jh3DbMFOsBuiO6fLgUqN-V2P8oWLZR14) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gitlab public snippets
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

2023/11/29 change info to high of severity level.

## PoC

```yaml
id: gitlab-public-snippets

info:
  name: GitLab public snippets
  author: pdteam
  severity: high
  description: |-
    2023/11/29 change info to high of severity level.
  reference:
    - https://gist.github.com/vysecurity/20311c29d879e0aba9dcffbe72a88b10
    - https://twitter.com/intigriti/status/1375078783338876929
  tags: gitlab
  created: 2023/11/29

rules:
  r0:
    request:
      method: GET
      path: /explore/snippets
    expression: response.status == 200 && (response.body.ibcontains(b'<title>Snippets · Explore · GitLab</title>') || response.body.bcontains(b'No snippets found')  || response.body.bcontains(b'No snippets found'))
  r1:
    request:
      method: GET
      path: /-/snippets
      follow_redirects: true
    expression: response.status == 200 && (response.body.ibcontains(b'<title>Snippets · Explore · GitLab</title>') || response.body.bcontains(b'No snippets found')  || response.body.bcontains(b'No snippets found'))
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_gitlab-public-snippets-gitlab-public-snippets.yaml`](../../pocs/2025/2025_gitlab-public-snippets-gitlab-public-snippets.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/gitlab-public-snippets.yaml
- https://docs.gitlab.com/user/snippets/
- https://gitlab.com/explore/snippets
- https://docs.gitlab.com/api/project_snippets/
- https://gitlab.com/gitlab-org/gitlab/-/issues/520113
- https://forum.gitlab.com/t/using-public-snippets-in-multiple-projects/8023
- https://python-gitlab.readthedocs.io/en/stable/gl_objects/snippets.html
- https://www.tenable.com/plugins/was/114619
- https://gitlab.com/gitlab-org/gitlab/-/issues/15308
- https://stackoverflow.com/questions/59970106/how-to-get-the-public-snippets-of-a-project-without-authentication
- https://gitlab.com/gitlab-org/gitlab/-/blob/43ca2fa350827ee1ba162382fc204ae7a8690a27/doc/user/snippets.md
