---
title: 泛微 e-cology CheckServer.jsp 文件 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微e-cology
published: '2023-05-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z0fxevcZ6eGdRTb0g0uTvjuVbvher6HgYq_6cMqc42hsbtIORoYGtjQ3F-GD00xneAR8624NseyFF2Ib0jY0NN0JaUHbP3iJvkExQwQnY5Mo3Q
references:
- https://gobysec.net/updates#Weaver
---

# 泛微 e-cology CheckServer.jsp 文件 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z0fxevcZ6eGdRTb0g0uTvjuVbvher6HgYq_6cMqc42hsbtIORoYGtjQ3F-GD00xneAR8624NseyFF2Ib0jY0NN0JaUHbP3iJvkExQwQnY5Mo3Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微e-cology
- **收录日期**：2023-05-26
- **PoC 状态**：Not yet public

## 描述

泛微OA办公系统也称为泛微协同办公系统，是一款以简单、适用、高效为原则打造的优质OA办公系统，该软件内置流程、门户、知识、人事、沟通的20多个功能模块，并采用智能语音交互办公模式，能够完美贴合企业实际需求，为企业打通全程数字化管理。泛微OA办公系统存在SQL注入漏洞，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Weaver
