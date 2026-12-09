---
title: Django 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: djangoproject
product: Django
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hOC7rGT99jpJAj3WOeb63h9gbcL3wAM4yNz-Cm6x9aFKb249UWqOgzmOByTS3kvu5o4
references:
- https://www.stackhawk.com/blog/django-path-traversal-guide-examples-and-prevention/
- https://security.snyk.io/vuln/SNYK-PYTHON-DJANGO-7436514
- https://www.sentinelone.com/vulnerability-database/cve-2021-45452/
- https://www.acunetix.com/vulnerabilities/web/django-improper-limitation-of-a-pathname-to-a-restricted-directory-path-traversal-vulnerability-cve-2021-33203/
- https://advisories.gitlab.com/pypi/django/CVE-2024-39330/
- https://github.com/appsecengineer/django-path-traversal
- https://avd.aliyun.com/detail?id=AVD-2021-45452
- https://blog.nsfocus.net/django/
- https://www.lijiejie.com/python-django-directory-traversal/
- https://docs.djangoproject.com/zh-hans/6.0/releases/security/
- https://avd.aliyun.com/detail?id=AVD-2024-39330
- https://www.secevery.com/toBugInfo?id=1811613372538593282
- https://www.yisu.com/cve/21820.html
- https://security.zone.ci/vulns/ys/337706.html
---

# Django 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hOC7rGT99jpJAj3WOeb63h9gbcL3wAM4yNz-Cm6x9aFKb249UWqOgzmOByTS3kvu5o4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Django
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Django是Django基金会的一套基于Python语言的开源Web应用框架。该框架包括面向对象的映射器、视图系统、模板系统等。 Django 2.2.26之前的2.2版本, 3.2.11之前的3.2版本, 和4.0.1之前的4.0版本存在路径遍历漏洞，攻击者可利用该漏洞通过精心编制的文件名，执行目录遍历攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.stackhawk.com/blog/django-path-traversal-guide-examples-and-prevention/
- https://security.snyk.io/vuln/SNYK-PYTHON-DJANGO-7436514
- https://www.sentinelone.com/vulnerability-database/cve-2021-45452/
- https://www.acunetix.com/vulnerabilities/web/django-improper-limitation-of-a-pathname-to-a-restricted-directory-path-traversal-vulnerability-cve-2021-33203/
- https://advisories.gitlab.com/pypi/django/CVE-2024-39330/
- https://github.com/appsecengineer/django-path-traversal
- https://avd.aliyun.com/detail?id=AVD-2021-45452
- https://blog.nsfocus.net/django/
- https://www.lijiejie.com/python-django-directory-traversal/
- https://docs.djangoproject.com/zh-hans/6.0/releases/security/
- https://avd.aliyun.com/detail?id=AVD-2024-39330
- https://www.secevery.com/toBugInfo?id=1811613372538593282
- https://www.yisu.com/cve/21820.html
- https://security.zone.ci/vulns/ys/337706.html
