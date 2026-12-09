---
title: 'root-path-dot: Root PATH Contains Current Directory'
cve: ''
severity: 高危
type: ''
vendor: ''
product: root-path-dot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/root-path-dot.yaml
biupoc_url: https://poc.biu.life/ti/aNi3Z9C2MtI79AGCszV6WRCTgrUl7y2JqZERGR3jTObKgRcrBmt9sFoO7DB2TmF9vgFj7ki5zSj154C7mLQ997HeWg689Mmswg
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/dcaecb5519d5e8ebd31532dfa0b642034b4d1bf0
- https://www.linuxquestions.org/questions/linux-newbie-8/need-something-explained-root%27s-path-should-never-include-the-current-dir-4175498783/
- https://superuser.com/questions/156582/why-is-not-in-the-path-by-default
---

# root-path-dot: Root PATH Contains Current Directory

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aNi3Z9C2MtI79AGCszV6WRCTgrUl7y2JqZERGR3jTObKgRcrBmt9sFoO7DB2TmF9vgFj7ki5zSj154C7mLQ997HeWg689Mmswg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：root-path-dot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

root user’s PATH environment variable included the current directory (“.”).This allowed scripts or binaries in the working directory to be executed with root privileges. The misconfiguration resulted in potential privilege escalation and unsafe behavior.

## PoC

```yaml
id: root-path-dot

info:
  name: Root PATH Contains Current Directory
  author: songyaeji
  severity: high
  description: |
    root user’s PATH environment variable included the current directory (“.”).This allowed scripts or binaries in the working directory to be executed with root privileges. The misconfiguration resulted in potential privilege escalation and unsafe behavior.
  reference:
    - https://isms.kisa.or.kr/main/csap/notice/
    - https://www.hackingarticles.in/linux-privilege-escalation-using-path-variable/
  metadata:
    verified: true
  tags: local,linux,audit,privesc,kisa

self-contained: true

code:
  - engine:
      - sh
    source: |
      echo $PATH | grep -Eq '(^\.?:|:.:|:\.$|^\.$)' && echo "dot-in-path" || echo "safe-path"

    matchers:
      - type: word
        part: response
        words:
          - "dot-in-path"
# digest: 4b0a004830460221009bc443da27ba4a09097561e6237be8676c76bea133bb051901740f075e5ffe6d022100b56139ecfd6da3702a70cee28aba51fbdc9dde4be9ae7742a31c020ee5bccebb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_root-path-dot-root-path-contains-current-directory.yaml`](../../pocs/2025/2025_root-path-dot-root-path-contains-current-directory.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/linux/audit/root-path-dot.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
- https://cve.imfht.com/poc_detail/dcaecb5519d5e8ebd31532dfa0b642034b4d1bf0
- https://www.linuxquestions.org/questions/linux-newbie-8/need-something-explained-root%27s-path-should-never-include-the-current-dir-4175498783/
- https://superuser.com/questions/156582/why-is-not-in-the-path-by-default
