---
title: GitLab gitlab-shell ‘SSH key upload’功能远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: gitlab
product: GitLab
published: '2014-05-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EZjIaWhLC0WN0r0vHuQrFpeT5om5bl0-ntQmgfRMRINgfN1LAIBms9TpVUb43Wy_MpOstml5R_N794sRejcoWnzyUa_2CduyjbmUjL0RA2ZhJHZkqdmYG4vBzgE82UWk9g
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-4490
- https://about.gitlab.com/releases/2013/11/04/gitlab-ce-6-2-and-5-4-security-release/
- https://www.netentsec.com/support/show-loopholeupgrade-1260.html
- https://db.gcve.eu/vuln/cve-2013-4490
- https://www.threatquarters.com/cves/CVE-2013-4490
- http://opencve.cisoteria.com/cve/CVE-2013-4490
- https://cve.imfht.com/detail/CVE-2013-4490?lang=en
- https://opencve.ameos.net/cve/?vendor=gitlab&product=gitlab-shell
---

# GitLab gitlab-shell ‘SSH key upload’功能远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EZjIaWhLC0WN0r0vHuQrFpeT5om5bl0-ntQmgfRMRINgfN1LAIBms9TpVUb43Wy_MpOstml5R_N794sRejcoWnzyUa_2CduyjbmUjL0RA2ZhJHZkqdmYG4vBzgE82UWk9g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：GitLab
- **收录日期**：2014-05-13
- **PoC 状态**：Not yet public

## 描述

GitLab是一套利用Ruby on Rails开发的一套开源的可实现自托管的Git（版本控制系统）项目仓库的应用程序。gitlab-shell是其中的一套用于SSH访问和存储库管理的应用程序。 GitLab 5.4.1之前的5.0版本和6.2.3之前的6.x版本使用的gitlab-shell 1.7.3之前版本的SSH密钥上传功能(lib/gitlab_keys.rb)中存在安全漏洞。远程攻击者可借助公钥中的shell元字符利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-4490
- https://about.gitlab.com/releases/2013/11/04/gitlab-ce-6-2-and-5-4-security-release/
- https://www.netentsec.com/support/show-loopholeupgrade-1260.html
- https://db.gcve.eu/vuln/cve-2013-4490
- https://www.threatquarters.com/cves/CVE-2013-4490
- http://opencve.cisoteria.com/cve/CVE-2013-4490
- https://cve.imfht.com/detail/CVE-2013-4490?lang=en
- https://opencve.ameos.net/cve/?vendor=gitlab&product=gitlab-shell
