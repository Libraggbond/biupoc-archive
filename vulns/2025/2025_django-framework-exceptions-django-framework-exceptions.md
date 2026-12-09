---
title: 'django-framework-exceptions: Django Framework Exceptions'
cve: ''
severity: 中危
type: ''
vendor: django
product: Django Framework Exceptions
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/django-framework-exceptions.yaml
biupoc_url: https://poc.biu.life/ti/F2St2FffxL8s98zqbd13XXfJeq3tHhNkWxoFJK-HJdO_rUHD2Dgo248xImoFgOFSd7_Cn8SKMUtzmAcC_cdy
references:
- https://docs.djangoproject.com/en/6.0/ref/exceptions/
- https://www.django-rest-framework.org/api-guide/exceptions/
- https://github.com/encode/django-rest-framework/blob/master/rest_framework/exceptions.py
- https://detection.fyi/sigmahq/sigma/application/django/appframework_django_exceptions/
- https://www.revsys.com/tidbits/custom-exceptions-django-rest-framework/
- https://data-flair.training/blogs/django-exceptions-and-error-handling/
- https://www.geeksforgeeks.org/python/exception-handing-in-django/
- https://stackoverflow.com/questions/38847441/django-exception-handling-best-practice-and-sending-customized-error-message
- https://sigma.nasbench.dev/rules/fd435618-981e-4a7c-81f8-f78ce480d616
---

# django-framework-exceptions: Django Framework Exceptions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F2St2FffxL8s98zqbd13XXfJeq3tHhNkWxoFJK-HJdO_rUHD2Dgo248xImoFgOFSd7_Cn8SKMUtzmAcC_cdy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Django Framework Exceptions
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects suspicious Django web application framework exceptions that could indicate exploitation attempts

## PoC

```yaml
id: django-framework-exceptions

info:
  name: Django Framework Exceptions
  author: geeknik
  severity: medium
  description: Detects suspicious Django web application framework exceptions that could indicate exploitation attempts
  reference:
    - https://docs.djangoproject.com/en/1.11/ref/exceptions/
    - https://docs.djangoproject.com/en/1.11/topics/logging/#django-security
  tags: file,logs,django
file:
  - extensions:
      - all

    extractors:
      - type: regex
        name: exception
        part: body
        regex:
          - 'SuspiciousOperation'
          - 'DisallowedHost'
          - 'DisallowedModelAdminLookup'
          - 'DisallowedModelAdminToField'
          - 'DisallowedRedirect'
          - 'InvalidSessionKey'
          - 'RequestDataTooBig'
          - 'SuspiciousFileOperation'
          - 'SuspiciousMultipartForm'
          - 'SuspiciousSession'
          - 'TooManyFieldsSent'
          - 'PermissionDenied'
# digest: 4b0a004830460221008b0efbd4b09919107b3842e04485ea44c08a79ac676184f4bd173ac01f1a018a0221008ed8c0ecff57cae7f6575ef15c16aed3d44585ebdce04bb45e5344b3901f90a2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_django-framework-exceptions-django-framework-exceptions.yaml`](../../pocs/2025/2025_django-framework-exceptions-django-framework-exceptions.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/logs/django-framework-exceptions.yaml
- https://docs.djangoproject.com/en/6.0/ref/exceptions/
- https://www.django-rest-framework.org/api-guide/exceptions/
- https://github.com/encode/django-rest-framework/blob/master/rest_framework/exceptions.py
- https://detection.fyi/sigmahq/sigma/application/django/appframework_django_exceptions/
- https://www.revsys.com/tidbits/custom-exceptions-django-rest-framework/
- https://data-flair.training/blogs/django-exceptions-and-error-handling/
- https://www.geeksforgeeks.org/python/exception-handing-in-django/
- https://stackoverflow.com/questions/38847441/django-exception-handling-best-practice-and-sending-customized-error-message
- https://sigma.nasbench.dev/rules/fd435618-981e-4a7c-81f8-f78ce480d616
