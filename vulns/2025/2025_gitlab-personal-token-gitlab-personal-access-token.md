---
title: 'gitlab-personal-token: GitLab Personal Access Token'
cve: ''
severity: 高危
type: ''
vendor: gitlab
product: GitLab
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/gitlab/gitlab-personal-token.yaml
biupoc_url: https://poc.biu.life/ti/lx90eL-va6i0iaXg_T1XUHmP23rHqFy8pIjYPimuX-5PVwZurhjtwsj2lt9ZOeG2lRbj2tfw0O32mO23orBPKlkKtw
references:
- https://docs.gitlab.com/user/profile/personal_access_tokens/
- https://gitlab.com/gitlab-org/gitlab/-/blob/v17.6.2-ee/doc/user/profile/personal_access_tokens.md
- https://python-gitlab.readthedocs.io/en/stable/gl_objects/personal_access_tokens.html
- https://www.merge.dev/blog/gitlab-access-token
- https://docs.gitlab.com/auth/tokens/fine_grained_access_tokens/
- https://www.geeksforgeeks.org/git/how-to-create-a-personal-access-token-in-gitlab/
- https://forum.gitlab.com/t/how-to-view-personal-access-token/68546
- https://icinga.com/blog/a-short-overview-gitlab-tokens/
- https://hpc.llnl.gov/services/web-services/lc-gitlab/getting-started-lc-gitlab/using-personal-access-token-git-over
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/gitlab/gitlab-personal-token.yaml
---

# gitlab-personal-token: GitLab Personal Access Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lx90eL-va6i0iaXg_T1XUHmP23rHqFy8pIjYPimuX-5PVwZurhjtwsj2lt9ZOeG2lRbj2tfw0O32mO23orBPKlkKtw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：GitLab
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: gitlab-personal-token

info:
  name: GitLab Personal Access Token
  author: DhiyaneshDK
  severity: high
  reference:
    - https://github.com/praetorian-inc/noseyparker/blob/main/crates/noseyparker/data/default/builtin/rules/gitlab.yml
    - https://docs.gitlab.com/ee/user/profile/personal_access_tokens.html
  metadata:
    verified: true
    max-request: 1
    vendor: gitlab
    product: gitlab
  tags: gitlab,token,exposure,vuln,third-party

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: regex
        part: body
        name: token
        regex:
          - '\b(glpat-[0-9a-zA-Z_-]{20})(?:\b|$)'
        internal: true

  - raw:
      - |
        @Host: https://gitlab.com:443
        GET /api/v4/personal_access_tokens HTTP/1.1
        Host: gitlab.com
        PRIVATE-TOKEN: {{token}}

    disable-path-automerge: true
    matchers:
      - type: word
        part: body
        words:
          - '"id":'
          - '"created_at":'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - token
# digest: 490a00463044022030e5e88bd361795d37e138de574f5bcd03833a70d553d123d7129c7b43a4d59e02203feb7925dcf01aa9aba69bd40e11af9224a287bd5975e339ea2696a5d145fa7d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gitlab-personal-token-gitlab-personal-access-token.yaml`](../../pocs/2025/2025_gitlab-personal-token-gitlab-personal-access-token.yaml)


## 参考链接

- https://docs.gitlab.com/user/profile/personal_access_tokens/
- https://gitlab.com/gitlab-org/gitlab/-/blob/v17.6.2-ee/doc/user/profile/personal_access_tokens.md
- https://python-gitlab.readthedocs.io/en/stable/gl_objects/personal_access_tokens.html
- https://www.merge.dev/blog/gitlab-access-token
- https://docs.gitlab.com/auth/tokens/fine_grained_access_tokens/
- https://www.geeksforgeeks.org/git/how-to-create-a-personal-access-token-in-gitlab/
- https://forum.gitlab.com/t/how-to-view-personal-access-token/68546
- https://icinga.com/blog/a-short-overview-gitlab-tokens/
- https://hpc.llnl.gov/services/web-services/lc-gitlab/getting-started-lc-gitlab/using-personal-access-token-git-over
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/gitlab/gitlab-personal-token.yaml
