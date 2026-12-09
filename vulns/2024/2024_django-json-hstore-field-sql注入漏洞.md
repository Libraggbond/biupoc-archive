---
title: Django Json/Hstore Field SQL注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: djangoproject
product: Django
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D8aRhawo3h4bfwVQTN6iIkuy8mWncqLnWCbA07XK8yXyr_TFVA9kOEYf4NjP_fXiEr6aQ2wi761CG3XWjbcBeRg
references:
- https://github.com/django/django/commit/4f5b58f5cd3c57fee9972ab074f8dc6895d8f387
- https://www.sentinelone.com/vulnerability-database/cve-2024-42005/
- https://nosec.org/home/detail/2831.html
- https://github.com/advisories/GHSA-6r97-cj55-9hrq
- https://github.com/django/django/commit/7deeabc7c7526786df6894429ce89a9c4b614086
- https://hackerone.com/reports/2588426
- https://github.com/advisories/GHSA-pv4p-cwwg-4rph
- https://cloud.tencent.com/developer/article/1718051
- https://github.com/django/django/commit/f4af67b9b41e0f4c117a8741da3abbd1c869ab28
- https://github.com/django/django/commit/32ebcbf2e1fe3e5ba79a6554a167efce81f7422d
- https://bugzilla.redhat.com/show_bug.cgi?id=1734417
- https://docs.djangoproject.com/zh-hans/releases/security/
- https://github.com/django/django/commit/f74b3ae3628c26e1b4f8db3d13a91d52a833a975
- https://bugzilla.suse.com/show_bug.cgi?id=1142883
- https://www.sherlockforensics.com/security/pypi/django.html
---

# Django Json/Hstore Field SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D8aRhawo3h4bfwVQTN6iIkuy8mWncqLnWCbA07XK8yXyr_TFVA9kOEYf4NjP_fXiEr6aQ2wi761CG3XWjbcBeRg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：Django
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

NA

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/django/django/commit/4f5b58f5cd3c57fee9972ab074f8dc6895d8f387
- https://www.sentinelone.com/vulnerability-database/cve-2024-42005/
- https://nosec.org/home/detail/2831.html
- https://github.com/advisories/GHSA-6r97-cj55-9hrq
- https://github.com/django/django/commit/7deeabc7c7526786df6894429ce89a9c4b614086
- https://hackerone.com/reports/2588426
- https://github.com/advisories/GHSA-pv4p-cwwg-4rph
- https://cloud.tencent.com/developer/article/1718051
- https://github.com/django/django/commit/f4af67b9b41e0f4c117a8741da3abbd1c869ab28
- https://github.com/django/django/commit/32ebcbf2e1fe3e5ba79a6554a167efce81f7422d
- https://bugzilla.redhat.com/show_bug.cgi?id=1734417
- https://docs.djangoproject.com/zh-hans/releases/security/
- https://github.com/django/django/commit/f74b3ae3628c26e1b4f8db3d13a91d52a833a975
- https://bugzilla.suse.com/show_bug.cgi?id=1142883
- https://www.sherlockforensics.com/security/pypi/django.html
