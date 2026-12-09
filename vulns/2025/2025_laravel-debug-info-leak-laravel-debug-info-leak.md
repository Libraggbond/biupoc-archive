---
title: 'laravel-debug-info-leak: Laravel Debug Info Leak'
cve: ''
severity: 高危
type: ''
vendor: laravel
product: Laravel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/disclosure/laravel-debug-info-leak.yaml
biupoc_url: https://poc.biu.life/ti/gsvi1gSPWtBUVbig0SH3CfZVVTUNA0cMZTDWLn9V0lWjVyhyOyiGdFObQh7f84Xb28WZFEHsUAh5OY-CJ5aK
references:
- https://github.com/chaitin/xray/blob/master/pocs/laravel-debug-info-leak.yml
- https://s4e.io/tools/laravel-debug-info-leak-configuration-disclosure-scanner
- https://thedfirreport.com/2021/02/28/laravel-debug-leaking-secrets/
- https://www.exploit-db.com/exploits/49424
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-debug-infoleak.yaml
- https://hacken.io/discover/dangers-of-laravel-debug-mode-enabled/
- https://blogs.jsmon.sh/what-is-laravel-debug-mode-exposure-ways-to-exploit-examples-and-impact/
- https://www.synacktiv.com/en/publications/laravel-appkey-leakage-analysis
- https://nvd.nist.gov/vuln/detail/CVE-2024-29291
- https://www.ambionics.io/blog/laravel-debug-rce
---

# laravel-debug-info-leak: Laravel Debug Info Leak

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gsvi1gSPWtBUVbig0SH3CfZVVTUNA0cMZTDWLn9V0lWjVyhyOyiGdFObQh7f84Xb28WZFEHsUAh5OY-CJ5aK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Laravel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Laravel 开启 Debug mode，可能泄露web路径、数据库账号密码等敏感信息

## PoC

```yaml
id: laravel-debug-info-leak

info:
  name: Laravel Debug Info Leak
  author: Dem0ns
  severity: high
  verified: true
  description: |-
    Laravel 开启 Debug mode，可能泄露web路径、数据库账号密码等敏感信息
  tags: laravel,disclosure
  created: 2023/10/29

rules:
  r0:
    request:
      method: POST
      path: /
    expression: response.status == 405 && response.body.bcontains(b"MethodNotAllowedHttpException") && response.body.bcontains(b"Environment &amp; details") && (response.body.bcontains(b"vendor\\laravel\\framework\\src\\Illuminate\\Routing\\RouteCollection.php") || response.body.bcontains(b"vendor/laravel/framework/src/Illuminate/Routing/RouteCollection.php"))
expression: r0()
```

独立文件：[`pocs/2025/2025_laravel-debug-info-leak-laravel-debug-info-leak.yaml`](../../pocs/2025/2025_laravel-debug-info-leak-laravel-debug-info-leak.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/disclosure/laravel-debug-info-leak.yaml
- https://github.com/chaitin/xray/blob/master/pocs/laravel-debug-info-leak.yml
- https://s4e.io/tools/laravel-debug-info-leak-configuration-disclosure-scanner
- https://thedfirreport.com/2021/02/28/laravel-debug-leaking-secrets/
- https://www.exploit-db.com/exploits/49424
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-debug-infoleak.yaml
- https://hacken.io/discover/dangers-of-laravel-debug-mode-enabled/
- https://blogs.jsmon.sh/what-is-laravel-debug-mode-exposure-ways-to-exploit-examples-and-impact/
- https://www.synacktiv.com/en/publications/laravel-appkey-leakage-analysis
- https://nvd.nist.gov/vuln/detail/CVE-2024-29291
- https://www.ambionics.io/blog/laravel-debug-rce
