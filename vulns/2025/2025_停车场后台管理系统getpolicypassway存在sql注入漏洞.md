---
title: 停车场后台管理系统GetPolicyPassway存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 停车场后台管理系统
published: '2025-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ITEs6ejk7vtvN2IaV4VS0h5NGGVkLMMqLc_7AdVu_Im-USZzCUkGlH_pyiaoR_Q01JIjODo6I92WjidBHvJ1HePaeT54iDcdtz7W9aMeN1E9A_rhe7wPGYp3Bg
references:
- https://www.ddpoc.com/DVB-2025-8751.html
- https://47.114.112.33/DVB-2025-8751.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%81%9C%E8%BD%A6%E5%9C%BA%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%81%9C%E8%BD%A6%E5%9C%BA%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetVideo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8069.html
- https://blog.csdn.net/qq_41904294/article/details/141557431
---

# 停车场后台管理系统GetPolicyPassway存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ITEs6ejk7vtvN2IaV4VS0h5NGGVkLMMqLc_7AdVu_Im-USZzCUkGlH_pyiaoR_Q01JIjODo6I92WjidBHvJ1HePaeT54iDcdtz7W9aMeN1E9A_rhe7wPGYp3Bg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：停车场后台管理系统
- **收录日期**：2025-02-09
- **PoC 状态**：Not yet public

## 描述

停车场后台管理系统GetPolicyPassway存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8751.html
- https://47.114.112.33/DVB-2025-8751.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%81%9C%E8%BD%A6%E5%9C%BA%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%81%9C%E8%BD%A6%E5%9C%BA%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FGetVideo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8069.html
- https://blog.csdn.net/qq_41904294/article/details/141557431
