---
title: GitLab 远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: gitlab
product: GitLab
published: '2014-05-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f8yrpEaY8TZMia7FZcnmrNfPVJaH-o7MUq5lfspICgc8O7rTTqwYbdyOIQ_0aVkj5FiAxbhPQjyAxg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2021-22205
- https://about.gitlab.com/releases/2021/04/14/security-release-gitlab-13-10-3-released/
- https://github.com/ZZ-SOCMAP/CVE-2021-22205
- https://cloud.tencent.com/developer/article/2035967
- https://www.rapid7.com/blog/post/2021/11/01/gitlab-unauthenticated-remote-code-execution-cve-2021-22205-exploited-in-the-wild/
- https://www.anquanke.com/post/id/259862
- https://gitlab.com/gitlab-org/cves/-/blob/master/2021/CVE-2021-22205.json
- https://nvd.nist.gov/vuln/detail/CVE-2022-2884
- https://www.exploit-db.com/exploits/51181
- https://www.sentinelone.com/vulnerability-database/cve-2025-13761/
---

# GitLab 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f8yrpEaY8TZMia7FZcnmrNfPVJaH-o7MUq5lfspICgc8O7rTTqwYbdyOIQ_0aVkj5FiAxbhPQjyAxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：GitLab
- **收录日期**：2014-05-12
- **PoC 状态**：Not yet public

## 描述

GitLab是一套利用Ruby on Rails开发的开源应用程序，可实现一个自托管的Git（版本控制系统）项目仓库，它拥有与Github类似的功能，可查阅项目的文件内容、提交历史、Bug列表等。 GitLab产品的多个版本存在漏洞。远程攻击者可借助Git SSH访问权限利用该漏洞执行任意代码。以下版本受到影响：GitLab 5.0至5.4.1版本，Community Edition 6.2.3及之前的版本，Enterprise Edition 6.2.0及之前的版本，gitlab-shell 1.7.7及之前的版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2021-22205
- https://about.gitlab.com/releases/2021/04/14/security-release-gitlab-13-10-3-released/
- https://github.com/ZZ-SOCMAP/CVE-2021-22205
- https://cloud.tencent.com/developer/article/2035967
- https://www.rapid7.com/blog/post/2021/11/01/gitlab-unauthenticated-remote-code-execution-cve-2021-22205-exploited-in-the-wild/
- https://www.anquanke.com/post/id/259862
- https://gitlab.com/gitlab-org/cves/-/blob/master/2021/CVE-2021-22205.json
- https://nvd.nist.gov/vuln/detail/CVE-2022-2884
- https://www.exploit-db.com/exploits/51181
- https://www.sentinelone.com/vulnerability-database/cve-2025-13761/
