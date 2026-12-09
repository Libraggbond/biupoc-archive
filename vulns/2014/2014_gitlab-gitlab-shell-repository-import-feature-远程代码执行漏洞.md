---
title: GitLab gitlab-shell Repository Import Feature 远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: gitlab
product: GitLab
published: '2014-05-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DrQx4qY6psVHsMgNiSqs5kLrmPrjfVeIKabiZPiafMuMcGPyLZ2FF-x61IFk6Gxsn-KpGJ6gLjDIeAsmTRL86oDR_59KXxLP1Xp0tqQiuhkdvwlY0wxkSnFeoTD2luFR-g
references:
- https://www.cvedetails.com/cve/CVE-2013-4546/
- https://gitlab.com/gitlab-org/gitlab-ce/-/issues/35212
- https://github.com/gitlabhq/gitlab-shell/blob/main/CHANGELOG
- https://mergebase.com/vulnerability/CVE-2013-4546
- https://db.gcve.eu/vuln/cve-2013-4546
- https://www.exploit-db.com/exploits/49334
- https://gitlab.com/gitlab-org/gitlab/-/issues/371884
- https://hackerone.com/reports/1679624
- https://about.gitlab.com/releases/2022/08/22/critical-security-release-gitlab-15-3-1-released/
- https://github.com/m3ssap0/gitlab_rce_cve-2022-2884
---

# GitLab gitlab-shell Repository Import Feature 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DrQx4qY6psVHsMgNiSqs5kLrmPrjfVeIKabiZPiafMuMcGPyLZ2FF-x61IFk6Gxsn-KpGJ6gLjDIeAsmTRL86oDR_59KXxLP1Xp0tqQiuhkdvwlY0wxkSnFeoTD2luFR-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：GitLab
- **收录日期**：2014-05-13
- **PoC 状态**：Not yet public

## 描述

GitLab是一套利用Ruby on Rails开发的一套开源的可实现自托管的Git（版本控制系统）项目仓库的应用程序。gitlab-shell是其中的一套用于SSH访问和存储库管理的应用程序。 GitLab中使用的gitlab-shell 1.7.4之前版本的repository import功能中存在安全漏洞。远程攻击者可通过导入URL利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cvedetails.com/cve/CVE-2013-4546/
- https://gitlab.com/gitlab-org/gitlab-ce/-/issues/35212
- https://github.com/gitlabhq/gitlab-shell/blob/main/CHANGELOG
- https://mergebase.com/vulnerability/CVE-2013-4546
- https://db.gcve.eu/vuln/cve-2013-4546
- https://www.exploit-db.com/exploits/49334
- https://gitlab.com/gitlab-org/gitlab/-/issues/371884
- https://hackerone.com/reports/1679624
- https://about.gitlab.com/releases/2022/08/22/critical-security-release-gitlab-15-3-1-released/
- https://github.com/m3ssap0/gitlab_rce_cve-2022-2884
