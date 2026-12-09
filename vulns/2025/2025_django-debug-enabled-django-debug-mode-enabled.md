---
title: 'django-debug-enabled: Django Debug mode enabled'
cve: ''
severity: 低危
type: ''
vendor: django
product: django debug enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/django-debug-enabled.yaml
biupoc_url: https://poc.biu.life/ti/75l3tx-9OeA5EOIAC5Z362rtSuW3HB0fS-8JZSe73r8qRa7gQkXaZ5uiv6C97-T7UKLQMRbc9lybLkld
references:
- https://www.acunetix.com/vulnerabilities/web/django-debug-mode-enabled/
- https://blog.vidocsecurity.com/blog/escalation-of-debug-mode-in-django
- https://docs.djangoproject.com/en/6.0/ref/settings/
- https://www.tenable.com/plugins/was/114269
- https://stackoverflow.com/questions/14470601/debug-true-django
- https://medium.com/@ar_hawk/from-django-debug-mode-to-pii-data-leak-of-more-than-500-employees-due-broken-access-control-and-a3eb602a4207
- https://www.invicti.com/web-application-vulnerabilities/django-debug-mode-enabled
- https://docs.bearer.com/reference/rules/python_django_debug_mode_enabled/
- https://beaglesecurity.com/blog/vulnerability/django-debug-method-enabled.html
- https://hackerone.com/reports/1561377
---

# django-debug-enabled: Django Debug mode enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/75l3tx-9OeA5EOIAC5Z362rtSuW3HB0fS-8JZSe73r8qRa7gQkXaZ5uiv6C97-T7UKLQMRbc9lybLkld) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：django debug enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: body="because you have <code>DEBUG = True</code>"

## PoC

```yaml
id: django-debug-enabled

info:
  name: Django Debug mode enabled
  author: zan8in
  severity: info
  verified: true
  description: |-
    fofa: body="because you have <code>DEBUG = True</code>"
  tags: django,debug,debug-enabled
  created: 2023/08/09

rules:
  r0:
    request:
      method: GET
      path: /
      follow_redirects: true
    expression: |
      response.body.bcontains(b'<code>DEBUG = True</code>') &&
      response.body.bcontains(b'<code>False</code>') &&
      response.body.bcontains(b'your Django settings file')
expression: r0()
```

独立文件：[`pocs/2025/2025_django-debug-enabled-django-debug-mode-enabled.yaml`](../../pocs/2025/2025_django-debug-enabled-django-debug-mode-enabled.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/django-debug-enabled.yaml
- https://www.acunetix.com/vulnerabilities/web/django-debug-mode-enabled/
- https://blog.vidocsecurity.com/blog/escalation-of-debug-mode-in-django
- https://docs.djangoproject.com/en/6.0/ref/settings/
- https://www.tenable.com/plugins/was/114269
- https://stackoverflow.com/questions/14470601/debug-true-django
- https://medium.com/@ar_hawk/from-django-debug-mode-to-pii-data-leak-of-more-than-500-employees-due-broken-access-control-and-a3eb602a4207
- https://www.invicti.com/web-application-vulnerabilities/django-debug-mode-enabled
- https://docs.bearer.com/reference/rules/python_django_debug_mode_enabled/
- https://beaglesecurity.com/blog/vulnerability/django-debug-method-enabled.html
- https://hackerone.com/reports/1561377
