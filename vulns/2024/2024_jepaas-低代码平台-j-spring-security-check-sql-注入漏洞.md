---
title: JEPaaS 低代码平台 /j_spring_security_check SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: spring
product: JEPaaS
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pSEhm-vMB2Nhuz7sECbE56kHKtkxB-IZTtlIB0fidsBQQxqdNtY_DGPDwdDnAnqqj7mH0C48MFQmWHYRMHSw6ujkFbpq1yllOIGfK4rTHsYQ11MUxAMfcPtS4w
references: []
---

# JEPaaS 低代码平台 /j_spring_security_check SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pSEhm-vMB2Nhuz7sECbE56kHKtkxB-IZTtlIB0fidsBQQxqdNtY_DGPDwdDnAnqqj7mH0C48MFQmWHYRMHSw6ujkFbpq1yllOIGfK4rTHsYQ11MUxAMfcPtS4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：JEPaaS
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

JEPaaS是一款优秀的软件平台产品，可视化开发环境，低代码拖拽式配置开发，操作极其简单，可以帮助解决Java项目80%的重复工作，让开发更多关注业务逻辑，大大提高开发效率，能帮助公司大幅节省人力成本和时间成本，同时又不失灵活性。适用于搭建 OA、ERP、CRM、HR、HIS等所有的企业信息管理系统（且适用于集团公司部署）。JEPaaS 低代码平台 j_spring_security_check 接口处存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用&nbsp;SQL&nbsp;注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
