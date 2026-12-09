---
title: 'gitlab-panel: GitLab Panel'
cve: ''
severity: 低危
type: ''
vendor: gitlab
product: gitlab-panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/gitlab-panel.yaml
biupoc_url: https://poc.biu.life/ti/jyVYBopNUVdjTy-DJ8QQ_yHt40qBe2yFEfrqQUt2OWxZTRfx-_hVJh-svw2bKW8
references:
- https://docs.gitlab.com/development/fe_guide/page_layouts/
- https://docs.gitlab.com/administration/admin_area/
- https://docs.gitlab.com/integration/jira/development_panel/
- https://docs.gitlab.com/tutorials/left_sidebar/
- https://gitlab.com/gitlab-org/gitlab
- https://handbook.gitlab.com/handbook/hiring/interviewing/panel/
- https://www.youtube.com/watch?v=kYONpkJAZgI
- https://docs.gitlab.com/
- https://about.gitlab.com/pricing/
- https://forum.gitlab.com/t/gitlab-self-managed-admin-panel-statistics-question/91718
---

# gitlab-panel: GitLab Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jyVYBopNUVdjTy-DJ8QQ_yHt40qBe2yFEfrqQUt2OWxZTRfx-_hVJh-svw2bKW8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gitlab-panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

GitLab panel was detected.fofa app="GitLab"

## PoC

```yaml
id: gitlab-panel

info:
  name: GitLab Panel
  author: zan8in
  severity: info
  description: |-
    GitLab panel was detected.
    fofa app="GitLab"
  tags: gitlab,panel
  created: 2023/06/14

rules:
  r0:
    request:
      method: GET
      path: /explore
    expression: response.status == 200 && response.body.ibcontains(b"<title>Projects · Explore · GitLab</title>")
  r1:
    request:
      method: GET
      path: /users/sign_in
    expression: response.status == 200 && (resp.raw_header.ibcontains(b"_gitlab_session") || resp.body.bcontains(b"gon.default_issues_tracker") || resp.body.bcontains(b"GitLab Community Edition"))
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_gitlab-panel-gitlab-panel.yaml`](../../pocs/2025/2025_gitlab-panel-gitlab-panel.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/gitlab-panel.yaml
- https://docs.gitlab.com/development/fe_guide/page_layouts/
- https://docs.gitlab.com/administration/admin_area/
- https://docs.gitlab.com/integration/jira/development_panel/
- https://docs.gitlab.com/tutorials/left_sidebar/
- https://gitlab.com/gitlab-org/gitlab
- https://handbook.gitlab.com/handbook/hiring/interviewing/panel/
- https://www.youtube.com/watch?v=kYONpkJAZgI
- https://docs.gitlab.com/
- https://about.gitlab.com/pricing/
- https://forum.gitlab.com/t/gitlab-self-managed-admin-panel-statistics-question/91718
