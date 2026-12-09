---
title: Gitlab SAML 身份认证绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: gitlab
product: GitLab
published: '2024-09-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/R22x9zUaYrkleO1yrGvi3yW-wM1UJnnGjIB6AJQW-Xhz_qzHjUNUW6enKIJdGJ2-06C7fHueXolrdKZBUKqp
references:
- https://zhuanlan.zhihu.com/p/1889006830346301662
- https://nic.seu.edu.cn/info/1047/1225.htm
- https://projectdiscovery.io/blog/ruby-saml-gitlab-auth-bypass
- https://blog.am4zing.com/cve-2024-45409/
- https://blog.csdn.net/modaner/article/details/142814226
- https://www.secrss.com/articles/70388
- https://cloud.tencent.com/developer/article/2549690
- https://github.com/synacktiv/CVE-2024-45409
- https://about.gitlab.com/releases/2024/09/17/patch-release-gitlab-17-3-3-released/
- https://cert.europa.eu/publications/security-advisories/2024-101/
- https://gitlab.com/gitlab-org/gitlab/-/issues/486565
- https://advisories.gitlab.com/pkg/gem/ruby-saml/CVE-2024-45409/
---

# Gitlab SAML 身份认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R22x9zUaYrkleO1yrGvi3yW-wM1UJnnGjIB6AJQW-Xhz_qzHjUNUW6enKIJdGJ2-06C7fHueXolrdKZBUKqp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：GitLab
- **收录日期**：2024-09-19
- **PoC 状态**：Not yet public

## 描述

鉴权绕过漏洞是指攻击者通过某些手段绕过系统的正常权限验证机制，获取未授权的访问或执行权限。这种漏洞通常存在于身份验证、授权检查、权限控制等环节的不足或缺陷中，使得未经授权的用户能够访问或操作敏感数据、执行关键操作，甚至获取系统控制权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/1889006830346301662
- https://nic.seu.edu.cn/info/1047/1225.htm
- https://projectdiscovery.io/blog/ruby-saml-gitlab-auth-bypass
- https://blog.am4zing.com/cve-2024-45409/
- https://blog.csdn.net/modaner/article/details/142814226
- https://www.secrss.com/articles/70388
- https://cloud.tencent.com/developer/article/2549690
- https://github.com/synacktiv/CVE-2024-45409
- https://about.gitlab.com/releases/2024/09/17/patch-release-gitlab-17-3-3-released/
- https://cert.europa.eu/publications/security-advisories/2024-101/
- https://gitlab.com/gitlab-org/gitlab/-/issues/486565
- https://advisories.gitlab.com/pkg/gem/ruby-saml/CVE-2024-45409/
