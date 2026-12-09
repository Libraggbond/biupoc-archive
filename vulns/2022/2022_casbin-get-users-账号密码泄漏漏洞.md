---
title: Casbin get-users 账号密码泄漏漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: Casbin
published: '2022-04-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jpssFqD0JJpVqVSc7fQSMhe_J4TirIJe3XzDYpqrYnrQV8y_vWuP7tCy8q5sx1MTDUCyobrTwGpQoyE602JN1A
references:
- https://www.ddpoc.com/DVB-2022-3536.html
---

# Casbin get-users 账号密码泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jpssFqD0JJpVqVSc7fQSMhe_J4TirIJe3XzDYpqrYnrQV8y_vWuP7tCy8q5sx1MTDUCyobrTwGpQoyE602JN1A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Casbin
- **收录日期**：2022-04-06
- **PoC 状态**：Not yet public

## 描述

Casbin 是一个强大的、高效的开源访问控制框架，其权限管理机制支持多种访问控制模型。Casbin get-usersapi接口存在账号密码泄漏漏洞，攻击者通过漏洞可以获取用户敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3536.html
