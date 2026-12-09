---
title: Mailcow syncjob 命令注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: mailcow
product: Mailcow
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ikHqkEJKqDg6dfiEXJo9Tkwgvu30Ix1SwINjuDElzBU3cQJATJCiqMk8RhpfiQa6uNNleeWC-52KhMBE-w
references:
- https://www.nsfocus.net/vulndb/67411
- https://app.opencve.io/cve/?product=mailcow&vendor=mailcow
- https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-3j2f-wf52-cjg7
- https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-vx9w-h33p-5vhc
- https://dbugs.ptsecurity.com/vulnerability/PT-2022-20557
- https://access.redhat.com/security/cve/cve-2023-26490
- https://cve.imfht.com/vendor/mailcow
- https://avd.aliyun.com/detail?id=AVD-2022-31138
- https://cn.t00ls.com/articles-71900.html
- https://www.sonarsource.com/blog/remote-code-execution-in-mailcow-always-sanitize-error-messages
- https://github.com/ly1g3/Mailcow-CVE-2022-31245
---

# Mailcow syncjob 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ikHqkEJKqDg6dfiEXJo9Tkwgvu30Ix1SwINjuDElzBU3cQJATJCiqMk8RhpfiQa6uNNleeWC-52KhMBE-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：Mailcow
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Mailcow存在OS命令注入漏洞，此漏洞是由于对发送给syncjob接口的请求验证不当造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/67411
- https://app.opencve.io/cve/?product=mailcow&vendor=mailcow
- https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-3j2f-wf52-cjg7
- https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-vx9w-h33p-5vhc
- https://dbugs.ptsecurity.com/vulnerability/PT-2022-20557
- https://access.redhat.com/security/cve/cve-2023-26490
- https://cve.imfht.com/vendor/mailcow
- https://avd.aliyun.com/detail?id=AVD-2022-31138
- https://cn.t00ls.com/articles-71900.html
- https://www.sonarsource.com/blog/remote-code-execution-in-mailcow-always-sanitize-error-messages
- https://github.com/ly1g3/Mailcow-CVE-2022-31245
