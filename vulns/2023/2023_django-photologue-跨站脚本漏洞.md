---
title: Django-photologue 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: djangoproject
product: Django
published: '2023-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZqXriF2yOYTNoROf6yMRb6k0tVTN5bCx9bW4aV50Fds5jax7srf6z68w4a8-Y-yZ_VrsRv7Yicc3pczzR8vO
references:
- https://security.snyk.io/vuln/SNYK-PYTHON-DJANGOPHOTOLOGUE-3173589
- https://osv.dev/vulnerability/GHSA-287q-jfcp-9vhv
- https://www.cve.org/CVERecord?id=CVE-2022-4526
- https://vulnerability.circl.lu/vuln/cve-2022-4526
- https://advisories.gitlab.com/pkg/pypi/django-photologue/
---

# Django-photologue 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZqXriF2yOYTNoROf6yMRb6k0tVTN5bCx9bW4aV50Fds5jax7srf6z68w4a8-Y-yZ_VrsRv7Yicc3pczzR8vO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Django
- **收录日期**：2023-02-12
- **PoC 状态**：Not yet public

## 描述

Django-photologue是Richard Barran个人开发者的一个 Django web 框架的强大图像管理和图库应用程序。 Django-photologue 3.15.1之前版本存在安全漏洞，该漏洞源于Default Template Handler的文件 photologue/templates/photologue/photo_detail.html 的一些未知功能，参数 object.caption 的操作导致跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.snyk.io/vuln/SNYK-PYTHON-DJANGOPHOTOLOGUE-3173589
- https://osv.dev/vulnerability/GHSA-287q-jfcp-9vhv
- https://www.cve.org/CVERecord?id=CVE-2022-4526
- https://vulnerability.circl.lu/vuln/cve-2022-4526
- https://advisories.gitlab.com/pkg/pypi/django-photologue/
