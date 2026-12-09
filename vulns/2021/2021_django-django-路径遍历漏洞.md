---
title: Django Django 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: djangoproject
product: Django
published: '2021-04-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e0jPFppo5ykYEyHs_Ktm8cu04PCeBatJdxWlhJF_jTHyCL4G3RIJYR-0tcnIv9iOnLcNsdU
references:
- https://avd.aliyun.com/detail?id=AVD-2021-45452
- https://blog.nsfocus.net/django/
- https://www.lijiejie.com/python-django-directory-traversal/
- https://www.secevery.com/toBugInfo?id=1811613372538593282
- https://www.yisu.com/cve/21820.html
- https://docs.djangoproject.com/zh-hans/6.0/releases/security/
- https://security.zone.ci/vulns/ys/337706.html
- https://avd.aliyun.com/detail?id=AVD-2024-39330
- https://advisories.gitlab.com/pypi/django/CVE-2024-39330/
- https://github.com/advisories/GHSA-9jmf-237g-qf46
- https://www.sentinelone.com/vulnerability-database/cve-2021-45452/
- https://docs.djangoproject.com/en/6.0/releases/security/
- https://cve.imfht.com/poc_detail/9eacce9f23245ab9e1a33caed457794dbf9bbc94
---

# Django Django 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e0jPFppo5ykYEyHs_Ktm8cu04PCeBatJdxWlhJF_jTHyCL4G3RIJYR-0tcnIv9iOnLcNsdU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Django
- **收录日期**：2021-04-06
- **PoC 状态**：Not yet public

## 描述

Django是Django基金会的一套基于Python语言的开源Web应用框架。该框架包括面向对象的映射器、视图系统、模板系统等。 Django 2.2至2.2.20, 3.0至3.0.14, 3.1至3.1.8 存在路径遍历漏洞，该漏洞允许通过上传的具有合适文件名的文件来遍历目录。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2021-45452
- https://blog.nsfocus.net/django/
- https://www.lijiejie.com/python-django-directory-traversal/
- https://www.secevery.com/toBugInfo?id=1811613372538593282
- https://www.yisu.com/cve/21820.html
- https://docs.djangoproject.com/zh-hans/6.0/releases/security/
- https://security.zone.ci/vulns/ys/337706.html
- https://avd.aliyun.com/detail?id=AVD-2024-39330
- https://advisories.gitlab.com/pypi/django/CVE-2024-39330/
- https://github.com/advisories/GHSA-9jmf-237g-qf46
- https://www.sentinelone.com/vulnerability-database/cve-2021-45452/
- https://docs.djangoproject.com/en/6.0/releases/security/
- https://cve.imfht.com/poc_detail/9eacce9f23245ab9e1a33caed457794dbf9bbc94
