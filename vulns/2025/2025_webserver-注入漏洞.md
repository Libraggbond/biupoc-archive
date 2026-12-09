---
title: WebServer 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: WebServer
published: '2025-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YIcNxRJImR07bnkQdFpHkXSRoS9IjQOF1LIQFUzFHUYgl7Cw88vMgZ2kZMiNygE
references:
- https://www.knowsafe.com/ti/info/0/995685
- https://zhuanlan.zhihu.com/p/602375292
- https://help.aliyun.com/zh/waf/common-web-vulnerabilities
- https://developer.volcengine.com/articles/7381532255128289318
- https://c4pr1c3.github.io/cuc-ns/chap0x07/main.html
- https://portswigger.net/web-security/server-side-template-injection
- https://portswigger.net/web-security/sql-injection
- https://owasp.org/www-community/attacks/SQL_Injection
- https://www.acunetix.com/websitesecurity/sql-injection/
- https://stack.chaitin.com/vuldb/detail/fc1fbd8e-4888-445c-94d2-ce6833c38076
- https://www.oscs1024.com/hd/MPS-rzmf-ky6v
- https://www.leavesongs.com/PENETRATION/goahead-en-injection-cve-2021-42342.html
---

# WebServer 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YIcNxRJImR07bnkQdFpHkXSRoS9IjQOF1LIQFUzFHUYgl7Cw88vMgZ2kZMiNygE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：WebServer
- **收录日期**：2025-04-25
- **PoC 状态**：Not yet public

## 描述

WebServer是MARK个人开发者的一个C++ Linux WebServer服务器。 WebServer 1.0版本存在注入漏洞，该漏洞源于文件code/http/httprequest.cpp中Login组件对username/password参数的操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/995685
- https://zhuanlan.zhihu.com/p/602375292
- https://help.aliyun.com/zh/waf/common-web-vulnerabilities
- https://developer.volcengine.com/articles/7381532255128289318
- https://c4pr1c3.github.io/cuc-ns/chap0x07/main.html
- https://portswigger.net/web-security/server-side-template-injection
- https://portswigger.net/web-security/sql-injection
- https://owasp.org/www-community/attacks/SQL_Injection
- https://www.acunetix.com/websitesecurity/sql-injection/
- https://stack.chaitin.com/vuldb/detail/fc1fbd8e-4888-445c-94d2-ce6833c38076
- https://www.oscs1024.com/hd/MPS-rzmf-ky6v
- https://www.leavesongs.com/PENETRATION/goahead-en-injection-cve-2021-42342.html
