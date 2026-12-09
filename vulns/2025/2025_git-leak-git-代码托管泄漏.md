---
title: 'git-leak: Git 代码托管泄漏'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Git
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/git-leak.yaml
biupoc_url: https://poc.biu.life/ti/Rgr0b6hqhzDLf6MWYdnsP-N8yPJmr7bm0aDhEJ5MOpdKil7H-3Pa0k45YThKj_RinJyMT3gCxnbO
references:
- https://github.com/lijiejie/githack
- https://cloud.tencent.com/developer/article/2216893
- https://zeroday.hitcon.org/vulnerability/ZD-2026-00427
- https://edu.51cto.com/article/note/38303.html
- https://redcursor.com.au/exploring-git-leaks/
- https://gitleaks.io/
- https://github.com/gitleaks/gitleaks
---

# git-leak: Git 代码托管泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rgr0b6hqhzDLf6MWYdnsP-N8yPJmr7bm0aDhEJ5MOpdKil7H-3Pa0k45YThKj_RinJyMT3gCxnbO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Git
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

如果泄露核心代码或敏感配置文件，该漏洞定为高危，否则是中危。

## PoC

```yaml
id: git-leak

info:
  name: Git 代码托管泄漏
  author: zan8in
  severity: high
  verified: true
  description: |-
    如果泄露核心代码或敏感配置文件，该漏洞定为高危，否则是中危。
  tags: git,leak
  created: 2023/07/20

rules:
  r0:
    request:
      method: GET
      path: /.git/
    expression: response.status == 403 && response.body.bcontains(b'403 Forbidden') && response.body.bcontains(b'You do not have permission to access /.git/')
  r1:
    request:
      method: GET
      path: /.git/config
    expression: response.status == 200 && response.body.bcontains(b'[core]') && response.body.bcontains(b'repositoryformatversion') && response.body.bcontains(b'[branch')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_git-leak-git-代码托管泄漏.yaml`](../../pocs/2025/2025_git-leak-git-代码托管泄漏.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/git-leak.yaml
- https://github.com/lijiejie/githack
- https://cloud.tencent.com/developer/article/2216893
- https://zeroday.hitcon.org/vulnerability/ZD-2026-00427
- https://edu.51cto.com/article/note/38303.html
- https://redcursor.com.au/exploring-git-leaks/
- https://gitleaks.io/
- https://github.com/gitleaks/gitleaks
