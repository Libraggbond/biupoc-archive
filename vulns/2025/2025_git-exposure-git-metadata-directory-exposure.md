---
title: 'git-exposure: Git Metadata Directory Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Git
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/git-exposure.yaml
biupoc_url: https://poc.biu.life/ti/gtd4Bah4H2Iuf8_YV5tiBPvMppXoNyr27whR4k17nsLMNafVzS7gBIJxar_IcgK0jhxbLhcr2Iq_gH2Fff2wtw
references:
- https://docs.escape.tech/documentation/reference/vulnerabilities/git_exposure/
- https://redsentry.com/resources/blog/the-dangers-of-exposed-git-metadata-directories
- https://medium.com/@srisowmya.nemani/exposed-git-directory-leads-to-source-code-disclosure-and-authentication-logic-exposure-beea828ba777
- https://www.greynoise.io/blog/spike-git-configuration-crawling-risk-codebase-exposure
- https://github.com/v4resk/red-book/blob/main/web/web-vulnerabilities/server-side/exposed-git-repositories.md
- https://infosecwriteups.com/exposed-git-directory-exploitation-3e30481e8d75
- https://dev.to/k1ven/how-to-explore-an-exposed-git-57m3
- https://www.linkedin.com/posts/bkhanops_git-information-leak-how-to-exploit-an-exposed-activity-7273695015380398080-_8rh
- https://medium.com/stolabs/git-exposed-how-to-identify-and-exploit-62df3c165c37
- https://iosentrix.com/blog/git-source-code-disclosure-vulnerability
---

# git-exposure: Git Metadata Directory Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gtd4Bah4H2Iuf8_YV5tiBPvMppXoNyr27whR4k17nsLMNafVzS7gBIJxar_IcgK0jhxbLhcr2Iq_gH2Fff2wtw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Git
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Git Metadata Directory exposed.

## PoC

```yaml
id: git-exposure

info:
  name: Git Metadata Directory Exposure
  author: tess
  severity: medium
  description: Git Metadata Directory exposed.
  metadata:
    verified: true
    max-request: 1
  tags: logs,git,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.git/"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "403 Forbidden"
          - "You do not have permission to access /.git/"
        condition: and

      - type: status
        status:
          - 403
# digest: 4b0a00483046022100c7da8eef9748f7d32f083ee532db64b41ad65d1a8cb51774a87a972162263954022100ee5a31d6a40def1b3e6923d758105101f8c81e0b425003649d1be2bed52e3c06:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_git-exposure-git-metadata-directory-exposure.yaml`](../../pocs/2025/2025_git-exposure-git-metadata-directory-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/git-exposure.yaml
- https://docs.escape.tech/documentation/reference/vulnerabilities/git_exposure/
- https://redsentry.com/resources/blog/the-dangers-of-exposed-git-metadata-directories
- https://medium.com/@srisowmya.nemani/exposed-git-directory-leads-to-source-code-disclosure-and-authentication-logic-exposure-beea828ba777
- https://www.greynoise.io/blog/spike-git-configuration-crawling-risk-codebase-exposure
- https://github.com/v4resk/red-book/blob/main/web/web-vulnerabilities/server-side/exposed-git-repositories.md
- https://infosecwriteups.com/exposed-git-directory-exploitation-3e30481e8d75
- https://dev.to/k1ven/how-to-explore-an-exposed-git-57m3
- https://www.linkedin.com/posts/bkhanops_git-information-leak-how-to-exploit-an-exposed-activity-7273695015380398080-_8rh
- https://medium.com/stolabs/git-exposed-how-to-identify-and-exploit-62df3c165c37
- https://iosentrix.com/blog/git-source-code-disclosure-vulnerability
