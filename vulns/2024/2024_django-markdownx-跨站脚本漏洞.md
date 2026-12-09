---
title: Django MarkdownX 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: djangoproject
product: Django
published: '2024-03-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NSJxdH-TL2BL4AI9N6doO02zAt56JSBb0DAvMiH31P82BxRW_YBZFdzmrHjz-Ft6ZfTXgt_RVvVoXA3i2hI
references:
- https://github.com/advisories/GHSA-fvx8-79hx-x82f
- https://security.snyk.io/vuln/SNYK-PYTHON-DJANGOMARKDOWNX-6420590
- https://www.incibe.es/index.php/incibe-cert/alerta-temprana/avisos/vulnerabilidad-cross-site-scripting-en-django-markdownx
- https://www.incibe.es/en/incibe-cert/notices/aviso/cross-site-scripting-vulnerability-django-markdownx
- https://ogma.in/blog/addressing-the-cross-site-scripting-vulnerability-in-django-markdownx-cve-2024-2319
- https://nvd.nist.gov/vuln/detail/CVE-2024-2319
- https://getsafety.com/vulnerabilities/66965
- https://advisories.gitlab.com/pkg/pypi/django-markdownx/
- https://advisories.gitlab.com/pkg/pypi/django-markdownx/CVE-2024-2319/
- https://github.com/neutronX/django-markdownx/issues/255
---

# Django MarkdownX 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NSJxdH-TL2BL4AI9N6doO02zAt56JSBb0DAvMiH31P82BxRW_YBZFdzmrHjz-Ft6ZfTXgt_RVvVoXA3i2hI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Django
- **收录日期**：2024-03-19
- **PoC 状态**：Not yet public

## 描述

Django MarkdownX是一个为 Django 构建的综合 Markdown 插件，其核心是灵活性、可扩展性和易用性。 Django MarkdownX 4.0.2版本存在跨站脚本漏洞，该漏洞源于缺乏对 JavaScript 元素的适当清理。攻击者利用该漏洞可以在上传功能中存储特制的 JavaScript 有效载荷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-fvx8-79hx-x82f
- https://security.snyk.io/vuln/SNYK-PYTHON-DJANGOMARKDOWNX-6420590
- https://www.incibe.es/index.php/incibe-cert/alerta-temprana/avisos/vulnerabilidad-cross-site-scripting-en-django-markdownx
- https://www.incibe.es/en/incibe-cert/notices/aviso/cross-site-scripting-vulnerability-django-markdownx
- https://ogma.in/blog/addressing-the-cross-site-scripting-vulnerability-in-django-markdownx-cve-2024-2319
- https://nvd.nist.gov/vuln/detail/CVE-2024-2319
- https://getsafety.com/vulnerabilities/66965
- https://advisories.gitlab.com/pkg/pypi/django-markdownx/
- https://advisories.gitlab.com/pkg/pypi/django-markdownx/CVE-2024-2319/
- https://github.com/neutronX/django-markdownx/issues/255
