---
title: 宏景人力资源信息管理系统 HrSoapService 存在XML实体注入漏洞
cve: ''
severity: 严重
type: XXE
vendor: 宏景
product: 宏景人力资源信息管理系统
published: '2023-01-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jvZH6jHMkbdl45s8vG4CW30MScgiezbzXC52tvqQePK93xZ4_hwoeoVyb6kqQ8nf0n-oJ_KCtMN8mXeaYCt7dK6u0QgA9DLwuBpk9qtWIBeLF-HAnbcfxfqkx9ZFnav8oWOJrSkU8Rqp
references: []
---

# 宏景人力资源信息管理系统 HrSoapService 存在XML实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jvZH6jHMkbdl45s8vG4CW30MScgiezbzXC52tvqQePK93xZ4_hwoeoVyb6kqQ8nf0n-oJ_KCtMN8mXeaYCt7dK6u0QgA9DLwuBpk9qtWIBeLF-HAnbcfxfqkx9ZFnav8oWOJrSkU8Rqp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：XXE
- **影响产品**：宏景人力资源信息管理系统
- **收录日期**：2023-01-12
- **PoC 状态**：Not yet public

## 描述

宏景HCM的Xfire webservice存在xxe漏洞，xxe可以当作ssrf使用，可以探测本地开放端口，可以读文件列目录，结合%2e%2e权限绕过以及Axis 本地AdminService可以部署恶意服务造成远程代码执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
