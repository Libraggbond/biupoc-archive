---
title: Django-helpdesk跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: djangoproject
product: Django
published: '2021-11-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fYlBtOrKWEJMrbtCDKiOtbFMXZXZHAVbdj0a0pkzSO5xc8pSZHWAXr62AM18De3I3QHvIPp79LD2-H_A
references:
- https://nvd.nist.gov/vuln/detail/CVE-2021-3994
- https://github.com/advisories/GHSA-2v5j-q74q-r53f
- https://security.snyk.io/vuln/SNYK-PYTHON-DJANGOHELPDESK-1922967
- https://www.h3c.com/cn/d_202112/1519649_30003_0.htm
- https://cve.imfht.com/detail/CVE-2021-3994
- https://access.redhat.com/security/cve/cve-2021-3994
- https://vulert.com/vuln-db/pypi-django-helpdesk-16507
- http://zone.ci/vulns/ys/351974.html
---

# Django-helpdesk跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fYlBtOrKWEJMrbtCDKiOtbFMXZXZHAVbdj0a0pkzSO5xc8pSZHWAXr62AM18De3I3QHvIPp79LD2-H_A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Django
- **收录日期**：2021-11-19
- **PoC 状态**：Not yet public

## 描述

Django-Helpdesk是一个 Django 应用程序。。用于管理内部服务台票证。 Django-helpdesk 中存在跨站脚本漏洞，该漏洞源于产品的web生成页面未对输入数据做有效验证。攻击者可通过该漏洞导致客户端代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2021-3994
- https://github.com/advisories/GHSA-2v5j-q74q-r53f
- https://security.snyk.io/vuln/SNYK-PYTHON-DJANGOHELPDESK-1922967
- https://www.h3c.com/cn/d_202112/1519649_30003_0.htm
- https://cve.imfht.com/detail/CVE-2021-3994
- https://access.redhat.com/security/cve/cve-2021-3994
- https://vulert.com/vuln-db/pypi-django-helpdesk-16507
- http://zone.ci/vulns/ys/351974.html
