---
title: 'github-takeover: Github Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Github Takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/github-takeover.yaml
biupoc_url: https://poc.biu.life/ti/G1Sepfgma-HZGug6yN0ztdAKYiGGXW93K91xiNiMljn9bonYHkUSlKPSXhqTBAXk-Og_TirRjB2m
references:
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/github-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/github-takeover.yaml
- https://github.com/topics/subdomain-takeover
- https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/10-Test_for_Subdomain_Takeover
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://filipmikina.com/blog/stolen-github-page
- https://labs.detectify.com/writeups/hostile-subdomain-takeover-using-heroku-github-desk-more/
- https://github.com/orgs/community/discussions/145339
- https://www.reddit.com/r/bugbounty/comments/1mjdt20/subdomain_takeover_github/
---

# github-takeover: Github Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G1Sepfgma-HZGug6yN0ztdAKYiGGXW93K91xiNiMljn9bonYHkUSlKPSXhqTBAXk-Og_TirRjB2m) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Github Takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Github takeover was detected.

## PoC

```yaml
id: github-takeover

info:
  name: Github Takeover Detection
  author: pdteam,th3r4id
  severity: high
  description: Github takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz
  metadata:
    max-request: 1
  tags: takeover,github,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        words:
          - "There isn't a GitHub Pages site here."
          - "For root URLs (like http://example.com/) you must provide an index.html file"
          - "The site configured at this address does not contain the requested file."
          - "For root URLs (like <code>http://example.com/</code>)"
        condition: or

      - type: dsl
        dsl:
          - '!contains(host,"githubapp.com")'
          - '!contains(host,"github.com")'
          - '!contains(host,"github.io")'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a0046304402205c3279945a443431a576c93c47eb72337fd305d4626108139f47d1b234ba4cc402202cafff4a169252400436017b9dfcf9d1e5e24cbca031ae0cb9e32bf80672b389:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_github-takeover-github-takeover-detection.yaml`](../../pocs/2025/2025_github-takeover-github-takeover-detection.yaml)


## 参考链接

- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/github-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/github-takeover.yaml
- https://github.com/topics/subdomain-takeover
- https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/10-Test_for_Subdomain_Takeover
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://filipmikina.com/blog/stolen-github-page
- https://labs.detectify.com/writeups/hostile-subdomain-takeover-using-heroku-github-desk-more/
- https://github.com/orgs/community/discussions/145339
- https://www.reddit.com/r/bugbounty/comments/1mjdt20/subdomain_takeover_github/
