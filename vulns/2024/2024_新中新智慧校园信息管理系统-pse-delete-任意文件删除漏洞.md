---
title: 新中新智慧校园信息管理系统 /PSE/Delete 任意文件删除漏洞
cve: ''
severity: 高危
type: 文件删除
vendor: ''
product: 新中新智慧校园信息管理系统
published: '2024-11-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PsqPyVkZgeYkmVJcBfwK8XU3qqhonEwKpcU_tJzL8r6fv_ohoe2A8xMwZyWYh-cDE2zgvuzqMGhoee81ymsd5WmMUXUqeoMv3MTixhONh-BmYZYYXjL4Rc0zONoylseUobDdeDUiNw
references:
- https://stack.chaitin.com/vuldb/detail/150c0598-3ac8-4483-ab3a-e63de46a0d59
---

# 新中新智慧校园信息管理系统 /PSE/Delete 任意文件删除漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PsqPyVkZgeYkmVJcBfwK8XU3qqhonEwKpcU_tJzL8r6fv_ohoe2A8xMwZyWYh-cDE2zgvuzqMGhoee81ymsd5WmMUXUqeoMv3MTixhONh-BmYZYYXjL4Rc0zONoylseUobDdeDUiNw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件删除
- **影响产品**：新中新智慧校园信息管理系统
- **收录日期**：2024-11-13
- **PoC 状态**：Not yet public

## 描述

文件删除漏洞通常发生在应用程序未能正确验证用户请求的合法性时，攻击者可以通过构造特定的请求，诱导应用程序删除关键的数据文件，例如数据库文件、备份文件或配置文件等。这种漏洞可能导致数据永久丢失、系统不稳定或无法正常运行，严重时甚至可能导致整个服务的中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/150c0598-3ac8-4483-ab3a-e63de46a0d59
