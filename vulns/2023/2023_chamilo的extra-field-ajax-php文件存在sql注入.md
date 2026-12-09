---
title: chamilo的extra_field.ajax.php文件存在sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: chamilo
product: Chamilo
published: '2023-10-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vyCcLcZLhEobCzoVwXOhSzEZN-GA8Y0n4enyumikf20MHYkie5YvNlA4NX1ron2lavMCBJCumrGd_teyZ10UuOWcIxkw_FBUJ6Fvbgdy
references:
- https://www.ddpoc.com/DVB-2023-5231.html
---

# chamilo的extra_field.ajax.php文件存在sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vyCcLcZLhEobCzoVwXOhSzEZN-GA8Y0n4enyumikf20MHYkie5YvNlA4NX1ron2lavMCBJCumrGd_teyZ10UuOWcIxkw_FBUJ6Fvbgdy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Chamilo
- **收录日期**：2023-10-09
- **PoC 状态**：Not yet public

## 描述

Chamilo是一个开源的在线学习管理系统（LMS），用于创建和管理在线课程、培训和考试。它提供了一个完整的学习环境，包括课程管理、学生管理、学习资料的上传和共享、在线测验和考试等功能。chamilo的extra_field.ajax.php文件存在sql注入，攻击者可以构造恶意sql语句获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5231.html
