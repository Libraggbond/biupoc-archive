---
title: 'git-web-interface: Git web interface'
cve: ''
severity: 低危
type: ''
vendor: git-scm
product: git-web-interface
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/git-web-interface.yaml
biupoc_url: https://poc.biu.life/ti/74dPgDqLkxPjcEWVCrJQwuPz5z1RHDXA-WcxrLc28vqPkGy0gIXUSnsBOAs_tuySlmBb
references:
- https://git-scm.com/docs/gitweb
- https://git-scm.com/book/en/v2/Git-on-the-Server-GitWeb
- https://github.com/alberthier/git-webui
- https://henryleach.com/2025/06/setting-up-a-simple-git-server-gitweb-the-unexpected-part-2/
- https://wiki.archlinux.org/title/Gitweb
- https://hub.docker.com/r/mlan/gitweb
- https://stackoverflow.com/questions/1627643/setting-up-git-server-with-web-interface
- https://jhale.dev/posts/gitweb-on-ubuntu-wsl/
- https://www.linux.com/training-tutorials/give-your-git-repository-open-source-web-interface/
---

# git-web-interface: Git web interface

> 数据来源：[BiuPoC](https://poc.biu.life/ti/74dPgDqLkxPjcEWVCrJQwuPz5z1RHDXA-WcxrLc28vqPkGy0gIXUSnsBOAs_tuySlmBb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：git-web-interface
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Git Web Interface is exposed.

## PoC

```yaml
id: git-web-interface

info:
  name: Git web interface
  author: dhiyaneshDK
  severity: low
  description: Git Web Interface is exposed.
  classification:
    cpe: cpe:2.3:a:git-scm:git:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: git-scm
    product: git
    shodan-query: html:"git web interface version"
  tags: git,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'git web interface version'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100bfb054a06f78a52a146c4b16b00cb8e791f70d9aff5e049b6bbe671aa256debb022022bf902c491f0dd23f9e0e8e4dadc0461d5f0e948fc9f653885f5ff1d5bf01d6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_git-web-interface-git-web-interface.yaml`](../../pocs/2025/2025_git-web-interface-git-web-interface.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/git-web-interface.yaml
- https://git-scm.com/docs/gitweb
- https://git-scm.com/book/en/v2/Git-on-the-Server-GitWeb
- https://github.com/alberthier/git-webui
- https://henryleach.com/2025/06/setting-up-a-simple-git-server-gitweb-the-unexpected-part-2/
- https://wiki.archlinux.org/title/Gitweb
- https://hub.docker.com/r/mlan/gitweb
- https://stackoverflow.com/questions/1627643/setting-up-git-server-with-web-interface
- https://jhale.dev/posts/gitweb-on-ubuntu-wsl/
- https://www.linux.com/training-tutorials/give-your-git-repository-open-source-web-interface/
