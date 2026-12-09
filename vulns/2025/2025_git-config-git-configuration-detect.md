---
title: 'git-config: Git Configuration - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: git config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/git-config.yaml
biupoc_url: https://poc.biu.life/ti/5k_X3quNXkbMGxBSkGeLWQSGOHpyUSVXaIbNcv3D2LrI9cd5Povfz7-KHho7Tbxby8Xf_bqyDraKvQ
references:
- https://git-scm.com/docs/git-config
- https://git-scm.com/book/en/v2/Customizing-Git-Git-Configuration
- https://www.kernel.org/pub/software/scm/git/docs/git-config.html
- https://stackoverflow.com/questions/12254076/how-do-i-show-my-global-git-configuration
- https://www.theserverside.com/blog/Coffee-Talk-Java-News-Stories-and-Opinions/Use-Git-config-list-to-inspect-gitconfig-variable-settings
- https://www.git-tower.com/blog/the-ultimate-guide-to-git-config
- https://www.atlassian.com/git/tutorials/setting-up-a-repository/git-config
- https://www.w3schools.com/git/git_config.asp
- https://batsov.com/articles/2021/11/14/display-git-configuration/
---

# git-config: Git Configuration - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5k_X3quNXkbMGxBSkGeLWQSGOHpyUSVXaIbNcv3D2LrI9cd5Povfz7-KHho7Tbxby8Xf_bqyDraKvQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：git config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Git configuration was detected via the pattern /.git/config and log file on passed URLs.

## PoC

```yaml
id: git-config

info:
  name: Git Configuration - Detect
  author: pdteam,pikpikcu,Mah3Sec_,m4lwhere
  severity: medium
  description: Git configuration was detected via the pattern /.git/config and log file on passed URLs.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,git,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.git/config"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "[credentials]"
          - "[core]"
        condition: or

      - type: dsl
        dsl:
          - "!contains(tolower(body), '<html')"
          - "!contains(tolower(body), '<body')"
        condition: and

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - "url ?= ?https?://(.*:.*)@"
          - "AUTHORIZATION: basic (.*)"
          - "pass = (.*)"
# digest: 4b0a00483046022100f216ebf8c81edf0fccca9a99f59a60686b67c7ccb1a1cff8ac40197d65981e33022100c4c5baa63fabbad6abbc581e520958131692c7463e185200725a52ebe2ee153c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_git-config-git-configuration-detect.yaml`](../../pocs/2025/2025_git-config-git-configuration-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/git-config.yaml
- https://git-scm.com/docs/git-config
- https://git-scm.com/book/en/v2/Customizing-Git-Git-Configuration
- https://www.kernel.org/pub/software/scm/git/docs/git-config.html
- https://stackoverflow.com/questions/12254076/how-do-i-show-my-global-git-configuration
- https://www.theserverside.com/blog/Coffee-Talk-Java-News-Stories-and-Opinions/Use-Git-config-list-to-inspect-gitconfig-variable-settings
- https://www.git-tower.com/blog/the-ultimate-guide-to-git-config
- https://www.atlassian.com/git/tutorials/setting-up-a-repository/git-config
- https://www.w3schools.com/git/git_config.asp
- https://batsov.com/articles/2021/11/14/display-git-configuration/
