---
title: 'django-debug-config-enabled: Django Debug Configuration Enabled'
cve: ''
severity: 中危
type: ''
vendor: django
product: django-debug-config-enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/django-debug-config-enabled.yaml
biupoc_url: https://poc.biu.life/ti/Ss6JTDJeo4FsMxoYxfGZ40MFVndrdcf71s1qU1JACFDr_xL4kugaU36nPie6AEAttumkUy0is6gIKMOBPzQNmH0kqEk5mLor77E
references:
- https://pentest-tools.com/vulnerabilities-exploits/django-debug-configuration-enabled_27439
- https://www.acunetix.com/vulnerabilities/web/django-debug-mode-enabled/
- https://blog.vidocsecurity.com/blog/escalation-of-debug-mode-in-django
- https://www.tenable.com/plugins/was/114269
- https://docs.djangoproject.com/en/6.0/ref/settings/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/django-debug-mode-enabled
- https://hackerone.com/reports/1561377
- https://deepsource.com/directory/python/issues/PY-S0900
- https://medium.verylazytech.com/why-djangos-debug-true-is-a-goldmine-for-hackers-01486289607d
- https://cve.imfht.com/poc_detail/337d6fe89a73e65e9b0f8e01855d5804a22865b0
---

# django-debug-config-enabled: Django Debug Configuration Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ss6JTDJeo4FsMxoYxfGZ40MFVndrdcf71s1qU1JACFDr_xL4kugaU36nPie6AEAttumkUy0is6gIKMOBPzQNmH0kqEk5mLor77E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：django-debug-config-enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Django debug configuration is enabled, which allows an attacker to obtain system configuration information such as paths or settings.

## PoC

```yaml
id: django-debug-config-enabled

info:
  name: Django Debug Configuration Enabled
  author: dhiyaneshDK,hackergautam
  severity: medium
  description: Django debug configuration is enabled, which allows an attacker to obtain system configuration information such as paths or settings.
  metadata:
    max-request: 1
  tags: django,debug,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/NON_EXISTING_PATH/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - URLconf defined
          - Page not found
          - Django tried these URL patterns, in this order
        condition: and

      - type: status
        status:
          - 404
# digest: 4a0a00473045022100d3a1338b264fa33cf83c813f1fd827524d2bdf8ed60312f76931e99c278667d602202a38a503c3ded2455526e30ec587617c2a96e5633950832ff32b8444c9f976d8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_django-debug-config-enabled-django-debug-configuration-enabled.yaml`](../../pocs/2025/2025_django-debug-config-enabled-django-debug-configuration-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/django-debug-config-enabled.yaml
- https://pentest-tools.com/vulnerabilities-exploits/django-debug-configuration-enabled_27439
- https://www.acunetix.com/vulnerabilities/web/django-debug-mode-enabled/
- https://blog.vidocsecurity.com/blog/escalation-of-debug-mode-in-django
- https://www.tenable.com/plugins/was/114269
- https://docs.djangoproject.com/en/6.0/ref/settings/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/django-debug-mode-enabled
- https://hackerone.com/reports/1561377
- https://deepsource.com/directory/python/issues/PY-S0900
- https://medium.verylazytech.com/why-djangos-debug-true-is-a-goldmine-for-hackers-01486289607d
- https://cve.imfht.com/poc_detail/337d6fe89a73e65e9b0f8e01855d5804a22865b0
